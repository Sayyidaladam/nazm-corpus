# Dossier — QS 2:66–70 (Surah Al-Baqarah)

Prototipe Korpus Al-Baqarah, Lab Korpus Al-Qur'an berbahasa Indonesia.
Disusun 2026-11-30 oleh koordinator dari empat berkas kerja tim (teks &
terjemahan, anotasi kata, perbandingan tafsir, validasi).
Standar: `workspace/goals/qur-an-corpus-lab/standar-korpus.md`.
Status dokumen ini: **DOSSIER DRAF** — seluruh butir DRAF (§7) menunggu
validasi manusia sebelum tampil sebagai rujukan. Draf AI tidak pernah tampil
sebagai data final.

## Ringkasan eksekutif

- **Perikop:** 2:66 adalah epilog hukuman Sabat (2:65) — hukuman itu
  dijadikan peringatan bagi masa itu dan sesudahnya serta pelajaran bagi
  orang bertakwa; 2:67 membuka kisah sapi betina (2:67–73) — tiga
  putaran pertanyaan yang makin spesifik (umur, 2:68; warna, 2:69;
  penegasan karena sapi-sapi masih samar, 2:70), dengan jawaban keempat
  di 2:71. Giliran dossier ini berakhir di tengah episode: jangan
  tampilkan 2:67–70 sebagai kisah yang selesai, dan jangan potong
  tampilan di antara 2:65 dan 2:66.
- **Token: 87** (2:66 = 9; 2:67 = 20; 2:68 = 23; 2:69 = 18; 2:70 = 17).
  QAC = Quran.com API v4 = Tanzil, selisih 0; Bayna.co belum
  terverifikasi (404). **2:61 (59 token) tetap ayat terpanjang sejauh
  ini** dalam pekerjaan dossier Juz 1. Kumulatif Juz 1 s.d. 2:70 =
  **1.085 token** (998 s.d. 2:65 + 87).
- **Akar: 32 akar berbeda, 33 lema; 31 TERVALIDASI, 1 DRAF warisan**
  (a-l-h *Allāh*, 3 kemunculan). Tidak ada akar DRAF baru pada rentang
  ini. Tiga lokus 2:69 berstatus DRAF-lokus karena 429 (M-02). Catatan
  cakupan verifikasi morfologi: lihat D-45 — anotasi mengklaim 53 dari
  56 lokus terbuka, validasi hanya membuka 8 lokus langsung; label
  TERVALIDASI tidak boleh dikutip sebagai putusan final sebelum
  verifikasi ulang manusia.
- **Teks Arab terverifikasi programatik dari berkas Tanzil v1.1 asli**
  (SHA-256 identik dengan dossier 2:26–30 s.d. 2:61–65). Tatweel **0×**
  — keempat kalinya 0 (deret antar-rentang 0/4/1/1/1/0/0/5/0).
  Quran.com `text_uthmani` tidak identik dengan Tanzil (+5 tatweel) —
  jangan salin — kecuali **2:68 identik byte-per-byte dengan Tanzil,
  pertama kalinya dalam pekerjaan dossier Juz 1**.
- **Mushaf Madinah: 2:66–69 hlm. 10; 2:70 hlm. 11** (DRAF sampai cek
  cetak). **Rukuk 9 = 2:62–71 kini terkonfirmasi tiga saksi independen**
  (naik dari dua saksi pada dossier 2:61–65 — lihat §9.2). Rub' ke-4
  hizb 1 (dibuka 2:60) berlanjut; rub' berikutnya di 2:75.
- **Waqf Tanzil vs Bimas berbeda pada 4 dari 5 ayat** (hanya 2:66 yang
  sepakat tanpa waqf): posisi berbeda pada 2:68 (Bimas +1) dan 2:70
  (Bimas +2); 2:67 dan 2:69 posisinya sama tetapi tandanya berbeda
  (ۖ/ۚ → ۗ). Tanzil 5 tanda vs Bimas 8. **Codepoint baru U+06D9 (ۙ,
  lām kecil) pertama kali muncul** di korpus (Bimas 2:70, diduga
  *lā taqif* — belum terverifikasi ke kitab waqf).
- **Tafsir: Hamka lengkap; Quraish Shihab (Al-Mishbah) teks langsung
  lengkap pada kelima ayat — pertama kalinya perbandingan seimbang
  sesudah rentang 2:61–65 yang timpang; Kemenag (tahlili) lengkap;
  Kemenag (ringkas/wajiz) lengkap kecuali 2:68 yang KOSONG/DRAF
  (dua upaya baca terhenti 429, jangan diisi dari tahlili).**
- **Paralelisme dalam rentang sudah diperiksa kata-per-kata dari berkas
  Tanzil:** pembuka 2:68/2:69/2:70 identik 7 token; 2:68 dan 2:70
  identik 8 token; formula jawaban *qāla innahū yaqūlu innahā
  baqaratun* muncul 3× (2:68, 2:69, 2:71). Ketiganya adalah satu
  rangkaian pengetatan, bukan jawaban yang saling menggantikan.
- **Tiga redaksi Indonesia terbukti beredar:** 2019 (Bimas, baca
  langsung), pra-2019 (AlQuranCloud `id.indonesian`), dan varian B
  (Quran.com resource 33 — redaksi ketiga, BUKAN 2019). 2019 vs
  resource 33 berbeda pada kelima ayat — tidak ada yang berimpit
  seperti 2:63. Tajam: 2019 menghapus "betina" (2:67–70); "kuning
  tua" (2019) vs "kuning cerah" (res 33) untuk *ṣafrā' fāqi'* (2:69).
  Catatan kaki Kemenag 2019 no. 31 (2:67, tentang *jahil*)
  terverifikasi dari JSON laman Bimas.
- **Koreksi lintas-dossier (lihat §9.2):** rukuk 9 naik dari dua saksi
  menjadi tiga saksi; catatan kaki no. 12 pada 2:29 **tetap belum
  dicatat** di dossier 2:26–30 (terbuka); tidak ada koreksi aritmetika
  atas kumulatif 998.
- **DRAF gabungan: D-01 s.d. D-45** (§7). Qiraat selain Ḥafṣ seluruhnya
  DRAF, tanpa tabel varian (§6). Kumulatif token Juz 1 s.d. 2:70 =
  **1.085 token**.

## §1 — Metadata

| Butir | Isi | Status |
|---|---|---|
| Surah | ke-2, Al-Baqarah (البقرة, "Sapi Betina") | Terverifikasi |
| Klasifikasi | Madaniyah | Terverifikasi |
| Jumlah ayat | 286 | Terverifikasi |
| Juz | Juz 1 (QS 2:66–70; Juz 1 = QS 1:1 s.d. QS 2:141) | Terverifikasi |
| Halaman Mushaf Madinah | 2:66–69 hlm. 10; 2:70 hlm. 11 | **DRAF** — Quran.com API `by_page/10` = 2:62–69 dan `by_page/11` = 2:70–76, dikonfirmasi per ayat lewat `by_key` (`page_number` 10 untuk 2:66–69, 11 untuk 2:70); AlQuranCloud sepakat (`page` 10 untuk 2:66–69, 11 untuk 2:70). Belum diverifikasi ke Mushaf Madinah cetak (T-04) |
| Penomoran | Mushaf Madinah, riwayat Ḥafṣ 'an 'Āṣim; basmalah pembuka surah BUKAN ayat bernomor | Terverifikasi (Tanzil txt-2) |
| Rub' / hizb | Tidak ada tanda rub' ۞ (U+06DE) pada 2:66–70; seluruh rentang dalam rub' ke-4 hizb 1 (dibuka 2:60); rub' berikutnya di 2:75 (rub' 1 hizb 2, Tanzil ۞ + AlQuranCloud `hizbQuarter` 4 untuk 2:66–70) | Terverifikasi (berkas Tanzil + AlQuranCloud); status penanda pada cetakan tetap DRAF (T-06) |
| Batas rukuk | Rukuk 9 = 2:62–71 (10 ayat); rentang ini seluruhnya di dalam rukuk 9; tidak ada penanda akhir rukuk ('ain kecil U+08D6) pada 2:66–70 | **DRAF sampai cek cetak** — Quran.com API `ruku_number` 9 untuk 2:66–70; AlQuranCloud `ruku` 9 untuk 2:71 dan 10 untuk 2:72, sehingga rukuk 9 berakhir di 2:71 (T-05) |
| Struktur perikop | 2:66 adalah epilog episode Sabat (2:65) — *fa-ja'alnāhā* (hā' merujuk pada hukuman 2:65); 2:67 membuka kisah sapi betina (2:67–73) yang berlanjut sampai 2:73, melampaui batas giliran dossier ini. Batas giliran dossier (2:61–65 \| 2:66–70) adalah batas kerja, bukan batas perikop — jangan potong tampilan di antara 2:65 dan 2:66, dan jangan tampilkan 2:67–70 sebagai kisah yang selesai (jawaban keempat ada di 2:71) | Terverifikasi (teks) |

## §2 — Standar edisi yang dipakai (eksplisit)

- **Teks Arab Utsmani:** Tanzil Project, *Tanzil Quran Text (Uthmani,
  Version 1.1)*, CC BY 3.0. Berkas `/tmp/tanzil-uthmani.txt` diunduh
  langsung dari
  `https://tanzil.net/pub/download/index.php?quranType=uthmani&outType=txt-2&marks=true&sajdah=true&rub=true&agree=true`
  — SHA-256
  `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`,
  **identik** dengan SHA-256 yang dicatat dossier 2:26–30 s.d. 2:61–65
  serta QuranBench untuk URL unduhan Tanzil yang sama
  (`quranbench.com/colophon`). Jumlah baris 6.266 (6.236 ayat +
  basmalah surah 2–114 menempel pada ayat 1 tiap surah, format txt-2).
  Ayat 2:66–70 dibaca dari berkas (baris `2|66` s.d. `2|70`). Kolom Arab
  Tanzil §3 disisipkan secara programatik dari berkas (bukan diketik
  ulang), lalu dicek ulang secara programatik setelah penulisan
  (lihat §8).
- **Transliterasi & terjemahan Indonesia:** Bimas Islam, Ditjen Bimbingan
  Masyarakat Islam, Kemenag RI — *Al-Qur'an dan Terjemahannya: Edisi
  Penyempurnaan 2019* (LPMQ). Transliterasi mengikuti standar SKB 1987.
  Tanda (a)/(un)/(u)/(n)/(tan) adalah penanda waqaf Kemenag.
  **Pembacaan langsung laman Bimas**
  (`bimasislam.kemenag.go.id/al-quran/al-baqarah`, diunduh ulang via
  curl 2026-11-30, 200 OK, 1.081.605 byte; ukuran sama persis dengan
  salinan yang dipakai dossier 2:31–35 s.d. 2:61–65) — kolom Arab
  Bimas, transliterasi, dan terjemahan Indonesia §3 adalah **hasil baca
  langsung Bimas**, bukan rekonstruksi dari sumber turunan; kolom Arab
  Bimas dan Latin dicocokkan ganda lewat ekstraksi teks laman DAN objek
  JSON terstruktur yang tertanam di laman (keduanya cocok kata-per-kata;
  tiap transliterasi dan terjemahan muncul 2× di laman — blok HTML
  render + payload RSC). **Label "Edisi Penyempurnaan 2019" tetap
  tidak tampak eksplisit pada laman yang dibaca** (0 kemunculan string
  "2019", 0 "Penyempurnaan", 0 "LPMQ") — atribusi edisi 2019 tetap DRAF
  (T-01, pemetaan D-05) sampai dicocokkan ke PDF/cetakan resmi LPMQ
  2019.
- **Terjemahan Inggris:** Saheeh International (ejaan "Saheeh"
  terverifikasi dari AlQuranCloud edisi `en.sahih`, kolom `name` dan
  `englishName`; tahun edisi masih DRAF). Terverifikasi identik
  kata-per-kata di dua sumber independen — AlQuranCloud API `en.sahih`
  dan Quran.com API resource 20 — kecuali "Allāh" bermacron pada
  Quran.com (T-12).
- **Terjemahan Indonesia pra-2019:** AlQuranCloud edisi `id.indonesian`
  (diambil langsung 2026-11-30, per ayat) — dipakai sebagai saksi
  redaksi lama, bukan sebagai 2019 (§3.7).
- **Varian B (redaksi ketiga):** Quran.com API resource 33 ("Indonesian
  Islamic Affairs Ministry", `author_name` "Unknown") — redaksi ketiga,
  BUKAN 2019 dan bukan redaksi lama; jangan sebut "2019" (T-11).
- **Morfologi (untuk tim lain):** Quranic Arabic Corpus Leeds (QAC),
  halaman word-by-word
  (`corpus.quran.com/wordbyword.jsp?chapter=2&verse=66` s.d. `verse=70`)
  — **tidak terverifikasi pada rentang ini**: laman mengembalikan
  halaman generik yang sama (40.928 byte) untuk 2:66 dan 2:67 tanpa
  konten ayat, bukan 429 (T-17). Hitungan token §6 disilang-cek Tanzil
  vs Quran.com API v4 (`by_key/2:66…70?words=true`) saja.
  **Bayna.co belum terverifikasi** pada rentang ini (pola dari dossier
  sebelumnya, D-33). Hitungan token Tanzil/Quran.com dipakai di §6;
  penetapan akar/lema diserahkan ke tim morfologi.
- **Qiraat:** bacaan acuan Ḥafṣ 'an 'Āṣim; seluruh lapisan qiraat selain
  Ḥafṣ berstatus DRAF; tidak ada tabel varian pada tahap ini (T-18,
  pemetaan D-10).
- **Asbabun nuzul / urutan turun:** tidak ada klaim dalam berkas ini.
  Kisah sapi di 2:67–70 adalah qiṣaṣ (kisah), bukan sebab turunnya ayat.

## §3 — Teks per ayat

Kolom Arab (Tanzil) adalah teks otoritatif berkas ini. Kolom Arab (Bimas)
ditampilkan berdampingan sebagai saksi ortografi kedua — **bukan teks
Utsmani Tanzil, tidak boleh disalin ke kolom Arab** (T-02, pemetaan D-02).
Transliterasi adalah bacaan langsung Bimas (SKB 1987, tetap DRAF sampai
cetakan — T-03, pemetaan D-04). Terjemahan Indonesia adalah bacaan langsung
Bimas (atribusi 2019 DRAF — T-01). Sisipan dalam kurung pada terjemahan 2019
adalah **tafsir/penjelas, bukan terjemahan harfiah**; catatan kaki no. 31
juga tafsir, bukan terjemahan (T-09, pemetaan D-31). Panjang karakter
dihitung dari string Arab Tanzil apa adanya (termasuk tanda waqf yang
berdiri sendiri dan seluruh diakritik).

### §3.1 — QS 2:66

- **Arab (Tanzil Utsmani v1.1):** فَجَعَلْنَٰهَا نَكَٰلًا لِّمَا بَيْنَ يَدَيْهَا وَمَا خَلْفَهَا وَمَوْعِظَةً لِّلْمُتَّقِينَ
- **Panjang karakter (Tanzil):** 92. **Arab (Bimas, baca langsung):** فَجَعَلْنٰهَا نَكَالًا لِّمَا بَيْنَ يَدَيْهَا وَمَا خَلْفَهَا وَمَوْعِظَةً لِّلْمُتَّقِيْنَ (92 karakter — sama panjangnya dengan Tanzil, meski 1 dagger alif hilang dan 1 sukūn/alif bertambah; lihat §4).
- **Transliterasi (Bimas, SKB 1987):** Faja‘alnāhā nakālal limā baina yadaihā wa mā khalfahā wa mau‘iẓatal lil-muttaqīn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Maka, Kami jadikan (yang demikian) itu sebagai peringatan bagi orang-orang pada masa itu dan bagi mereka yang datang kemudian, serta menjadi pelajaran bagi orang-orang yang bertakwa.
- **Terjemahan Inggris (Saheeh International):** And We made it a deterrent punishment for those who were present and those who succeeded [them] and a lesson for those who fear Allah.
- **Waqf:** tidak ada tanda waqf (Tanzil maupun Bimas) — sepakat.
- **Catatan:** ayat terpendek rentang ini (9 token) dan ayat penutup
  episode Sabat. Sisipan kurung 2019: "(yang demikian)". *Fa-ja'alnāhā*
  — hā' merujuk pada hukuman 2:65 (menjadi kera); *nakālan* hanya
  muncul 2× dalam Qur'an (di sini dan 5:38, hukuman pencuri — §3.6).
  Transliterasi Bimas "nakālal limā" (tanwin + lām berasimilasi) dan
  "mau‘iẓatal lil-muttaqīn(a)" (tanwin + lām berasimilasi) mengikuti
  bacaan, bukan ejaan kata-per-kata.

### §3.2 — QS 2:67

- **Arab (Tanzil Utsmani v1.1):** وَإِذْ قَالَ مُوسَىٰ لِقَوْمِهِۦٓ إِنَّ ٱللَّهَ يَأْمُرُكُمْ أَن تَذْبَحُوا۟ بَقَرَةً ۖ قَالُوٓا۟ أَتَتَّخِذُنَا هُزُوًا ۖ قَالَ أَعُوذُ بِٱللَّهِ أَنْ أَكُونَ مِنَ ٱلْجَٰهِلِينَ
- **Panjang karakter (Tanzil):** 178. **Arab (Bimas, baca langsung):** وَاِذْ قَالَ مُوْسٰى لِقَوْمِهٖٓ اِنَّ اللّٰهَ يَأْمُرُكُمْ اَنْ تَذْبَحُوْا بَقَرَةً ۗ قَالُوْٓا اَتَتَّخِذُنَا هُزُوًا ۗ قَالَ اَعُوْذُ بِاللّٰهِ اَنْ اَكُوْنَ مِنَ الْجٰهِلِيْنَ (180 karakter).
- **Transliterasi (Bimas, SKB 1987):** Wa iż qāla mūsā liqaumihī innallāha ya'murukum an tażbaḥū baqarah(tan), qālū atattakhiżunā huzuwā(n), qāla a‘ūżu billāhi an akūna minal-jāhilīn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** (Ingatlah) ketika Musa berkata kepada kaumnya, "Allah memerintahkan kamu agar menyembelih seekor sapi." Mereka bertanya, "Apakah engkau akan menjadikan kami sebagai ejekan?" Dia menjawab, "Aku berlindung kepada Allah agar tidak termasuk orang-orang yang jahil."³¹⁾
- **Terjemahan Inggris (Saheeh International):** And [recall] when Moses said to his people, "Indeed, Allah commands you to slaughter a cow." They said, "Do you take us in ridicule?" He said, "I seek refuge in Allah from being among the ignorant."
- **Waqf (Tanzil):** ۖ ×2 (sesudah *baqaratan*, sesudah *huzuwan*).
  Bimas: ۗ ×2 pada kedua posisi yang sama (tanda berbeda, posisi sama
  — T-08).
- **Catatan kaki Bimas (baca langsung dari JSON laman, teks penjelas —
  bukan terjemahan):** **no. 31** (penanda di akhir ayat): "Kata jahil
  bisa berarti 'bodoh', 'meyakini sesuatu yang tidak benar', atau
  'melakukan perbuatan yang tidak layak dikerjakan'." Penomoran
  melanjutkan no. 30 (2:62), sesuai prediksi dossier 2:61–65 (T-09).
  Sisipan kurung 2019: "(Ingatlah)". **2019 menulis "seekor sapi"
  tanpa "betina"**, padahal Arab *baqaratan* feminin dan pra-2019
  maupun res 33 menulis "sapi betina" (T-15). Saheeh "slaughter a cow"
  juga tidak menandai feminin secara eksplisit. *Huzuwan* muncul 11×
  dalam Qur'an; frasa *a-tattakhidhunā huzuwan* hanya di sini (§3.6).

### §3.3 — QS 2:68

- **Arab (Tanzil Utsmani v1.1):** قَالُوا۟ ٱدْعُ لَنَا رَبَّكَ يُبَيِّن لَّنَا مَا هِىَ ۚ قَالَ إِنَّهُۥ يَقُولُ إِنَّهَا بَقَرَةٌ لَّا فَارِضٌ وَلَا بِكْرٌ عَوَانٌۢ بَيْنَ ذَٰلِكَ ۖ فَٱفْعَلُوا۟ مَا تُؤْمَرُونَ
- **Panjang karakter (Tanzil):** 177. **Arab (Bimas, baca langsung):** قَالُوا ادْعُ لَنَا رَبَّكَ يُبَيِّنْ لَّنَا مَا هِيَ ۗ قَالَ اِنَّهٗ يَقُوْلُ اِنَّهَا بَقَرَةٌ لَّا فَارِضٌ وَّلَا بِكْرٌۗ عَوَانٌۢ بَيْنَ ذٰلِكَ ۗ فَافْعَلُوْا مَا تُؤْمَرُوْنَ (179 karakter).
- **Transliterasi (Bimas, SKB 1987):** Qālud‘u lanā rabbaka yubayyil lanā mā hiy(a), qāla innahū yaqūlu innahā baqaratul lā fāriḍuw wa lā bikr(un), ‘awānum baina żālik(a), faf‘alū mā tu'marūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Mereka berkata, "Mohonkanlah kepada Tuhanmu untuk kami agar Dia menjelaskan kepada kami tentang (sapi) itu." Dia (Musa) menjawab, "Dia (Allah) berfirman bahwa sapi itu tidak tua dan tidak muda, (tetapi) pertengahan antara itu. Maka, kerjakanlah apa yang diperintahkan kepadamu."
- **Terjemahan Inggris (Saheeh International):** They said, "Call upon your Lord to make clear to us what it is." [Moses] said, "[Allah] says, 'It is a cow which is neither old nor virgin, but median between that,' so do what you are commanded."
- **Waqf (Tanzil):** ۚ ×1 (sesudah *hiya*), ۖ ×1 (sesudah *dhālika*).
  Bimas: ۗ ×3 — kedua posisi Tanzil dinormalkan menjadi ۗ, **ditambah**
  ۗ sesudah *bikr* (T-08).
- **Catatan:** ayat terpanjang rentang ini (23 token). Sisipan kurung
  2019: "(sapi)", "(Musa)" (identifikasi pembicara), "(Allah)",
  "(tetapi)". **Artefak transliterasi Bimas (T-03):** "Qālud‘u" (tanpa
  spasi sesudah *qālū*), "yubayyil lanā" (huruf *l* untuk *n* —
  mestinya *yubayyin*; artefak ini berulang pada 2:69 dan 2:70),
  "baqaratul lā" (tanpa spasi/tanda hubung). "‘awānum baina" adalah
  asimilasi tanwin + bā' (*'awānun bayna*), bukan kesalahan.
  *Fāriḍ*, *'awān*, dan *tasurru* (2:69) masing-masing hapax (§3.6).
  Bimas menulis *yubayyin* sebagai يُبَيِّنْ (dengan sukūn eksplisit)
  dan *qālū ad'u* tanpa alif waslah (T-02).

### §3.4 — QS 2:69

- **Arab (Tanzil Utsmani v1.1):** قَالُوا۟ ٱدْعُ لَنَا رَبَّكَ يُبَيِّن لَّنَا مَا لَوْنُهَا ۚ قَالَ إِنَّهُۥ يَقُولُ إِنَّهَا بَقَرَةٌ صَفْرَآءُ فَاقِعٌ لَّوْنُهَا تَسُرُّ ٱلنَّٰظِرِينَ
- **Panjang karakter (Tanzil):** 153. **Arab (Bimas, baca langsung):** قَالُوا ادْعُ لَنَا رَبَّكَ يُبَيِّنْ لَّنَا مَا لَوْنُهَا ۗ قَالَ اِنَّهٗ يَقُوْلُ اِنَّهَا بَقَرَةٌ صَفْرَاۤءُ فَاقِعٌ لَّوْنُهَا تَسُرُّ النّٰظِرِيْنَ (153 karakter — sama panjangnya dengan Tanzil, meski komposisi codepoint berbeda; lihat §4).
- **Transliterasi (Bimas, SKB 1987):** Qālud‘u lanā rabbaka yubayyil lanā mā launuhā, qāla innahū yaqūlu innahā baqaratun ṣafrā'u fāqi‘ul launuhā tasurrun-nāẓirīn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Mereka berkata, "Mohonkanlah kepada Tuhanmu untuk kami agar Dia menjelaskan kepada kami apa warnanya." Dia (Musa) menjawab, "Dia (Allah) berfirman bahwa (sapi) itu adalah sapi yang warnanya kuning tua, yang menyenangkan orang-orang yang memandang(-nya)."
- **Terjemahan Inggris (Saheeh International):** They said, "Call upon your Lord to show us what is her color." He said, "He says, 'It is a yellow cow, bright in color - pleasing to the observers.'"
- **Waqf (Tanzil):** ۚ ×1 (sesudah *lawnuhā*). Bimas: ۗ ×1 pada posisi
  yang sama (tanda berbeda, posisi sama — T-08).
- **Catatan:** sisipan kurung 2019: "(sapi)", "(Allah)", "(-nya)".
  **"Kuning tua" (2019) vs "kuning cerah" (res 33)** untuk
  *ṣafrā' fāqi' lawnuhā* — pemetaan kata-per-kata diserahkan ke tim
  morfologi (T-16). *Ṣafrā'* hanya sekali dalam Qur'an (§3.6).
  Artefak transliterasi Bimas (T-03): "Qālud‘u" dan "yubayyil" (sama
  seperti 2:68); "fāqi‘ul launuhā" adalah elisi (*fāqi'un lawnuhā*).
  Bimas menulis *ṣafrā'* dengan maddah kecil U+06E4 (صَفْرَاۤءُ)
  sedangkan Tanzil memakai maddah U+0653 (صَفْرَآءُ) — T-02.

### §3.5 — QS 2:70

- **Arab (Tanzil Utsmani v1.1):** قَالُوا۟ ٱدْعُ لَنَا رَبَّكَ يُبَيِّن لَّنَا مَا هِىَ إِنَّ ٱلْبَقَرَ تَشَٰبَهَ عَلَيْنَا وَإِنَّآ إِن شَآءَ ٱللَّهُ لَمُهْتَدُونَ
- **Panjang karakter (Tanzil):** 132. **Arab (Bimas, baca langsung):** قَالُوا ادْعُ لَنَا رَبَّكَ يُبَيِّنْ لَّنَا مَا هِيَۙ اِنَّ الْبَقَرَ تَشٰبَهَ عَلَيْنَاۗ وَاِنَّآ اِنْ شَاۤءَ اللّٰهُ لَمُهْتَدُوْنَ (135 karakter).
- **Transliterasi (Bimas, SKB 1987):** Qālud‘u lanā rabbaka yubayyil lanā mā hiy(a), innal-baqara tasyābaha ‘alainā, wa innā in syā'allāhu lamuhtadūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Mereka berkata, "Mohonkanlah kepada Tuhanmu untuk kami agar Dia menjelaskan kepada kami tentang (sapi) itu. (Karena) sesungguhnya sapi itu belum jelas bagi kami, dan jika Allah menghendakinya, niscaya kami mendapat petunjuk."
- **Terjemahan Inggris (Saheeh International):** They said, "Call upon your Lord to make clear to us what it is. Indeed, [all] cows look alike to us. And indeed we, if Allah wills, will be guided."
- **Waqf:** tidak ada tanda waqf (Tanzil). Bimas menambah **dua** waqf:
  ۙ U+06D9 sesudah *hiya* dan ۗ sesudah *'alainā* (T-08).
- **Catatan:** sisipan kurung 2019: "(sapi)", "(Karena)". "syā'allāhu"
  pada transliterasi Bimas memakai *sy* untuk syīn (SKB 1987) —
  bukan artefak. *In shā'a Allāh* ditulis Tanzil إِن شَآءَ dengan
  maddah U+0653 pada *shā'a*; Bimas memakai maddah kecil U+06E4
  (شَاۤءَ) — T-02. Ayat ini menutup giliran dossier dengan janji
  bersyarat (*in shā'a Allāh lamuhtadūn*); jawabannya di 2:71.

### §3.6 — Paralelisme lintas-surah (sudah diperiksa kata-per-kata dari berkas Tanzil)

- **2:68 vs 2:69 vs 2:70 (paralel dalam surah — pertanyaan susulan).**
  Pembuka **identik 7 token**: *qālū ad'u lanā rabbaka yubayyin
  lanā mā* (قَالُوا۟ ٱدْعُ لَنَا رَبَّكَ يُبَيِّن لَّنَا مَا). 2:68 dan
  2:70 identik **8 token** (sampai *hiya* — مَا هِىَ), lalu 2:68
  melanjutkan *qāla innahū yaqūlu…* (jawaban tentang umur) sedangkan
  2:70 melanjutkan *inna al-baqara tashābaha 'alainā…* (alasan
  bertanya lagi: sapi-sapi masih samar). 2:69 menyimpang pada token
  ke-8 (*mā lawnuhā* — pertanyaan tentang warna). Pola ini adalah
  struktur tanya-jawab bertingkat, bukan tiga pertanyaan yang sama;
  jangan samakan jawaban 2:68 (umur) dengan jawaban 2:69 (warna).
- **Formula jawaban 2:68, 2:69, 2:71.** *Qāla innahū yaqūlu innahā
  baqaratun* (قَالَ إِنَّهُۥ يَقُولُ إِنَّهَا بَقَرَةٌ) muncul **3×**:
  2:68 (*lā fāriḍun wa-lā bikrun 'awānun bayna dhālika*), 2:69
  (*ṣafrā'u fāqi'un lawnuhā tasurru an-nāẓirīn*), 2:71 (*lā dhalūlun
  tuthīru al-arḍa wa-lā tasqī al-ḥartha musallamatun lā shiyata
  fīhā*). Ketiga jawaban memakai pembuka yang sama persis lalu
  spesifikasi yang berbeda — tim tafsir wajib menulis ketiganya
  sebagai satu rangkaian pengetatan, bukan jawaban yang saling
  menggantikan (T-14).
- **2:66 vs 5:46 dan 24:34 (*maw'iẓah lil-muttaqīn*).** Frasa
  *wa-maw'iẓatan lil-muttaqīn* muncul 3×: 2:66 (hukuman Sabat sebagai
  pelajaran), 5:46 (Injil sebagai *hudan wa-maw'iẓah lil-muttaqīn*),
  24:34 (ayat-ayat yang diturunkan + perumpamaan + *maw'iẓah
  lil-muttaqīn*). Ketiganya memakai frasa yang sama untuk objek yang
  berbeda (hukuman, Injil, ayat/perumpamaan) — jangan jadikan 5:46
  atau 24:34 sebagai "tafsir" 2:66 tanpa label perbandingan (T-13).
  **2:66 vs 5:38 (*nakālan*).** *Nakālan* hanya 2× dalam Qur'an:
  2:66 (*fa-ja'alnāhā nakālan limā bayna yadayhā wa-mā khalfahā*)
  dan 5:38 (potong tangan pencuri, *jazā'an bimā kasabā nakālan
  min Allāh*). Keduanya memakai *nakāl* sebagai hukuman yang
  bersifat membuat jera/contoh — tetapi konteks hukumnya berbeda
  (hukuman kolektif atas pelanggaran Sabat vs hukuman ḥadd pencurian).
- **2:67 — *huzuwan* (11×).** Frasa *a-tattakhidhunā huzuwan* hanya
  di 2:67. Paralel terdekat: 5:57–58 (*ittakhadhū dīnakum huzuwan
  wa-la'iban* — menjadikan agama sebagai ejekan dan permainan) dan
  21:36 / 25:41 (*in yattakhidhūnaka illā huzuwan* — menjadikan Nabi
  sebagai ejekan). Perbedaannya: di 2:67 yang dituduh mengejek adalah
  Musa atas perintah Allah sendiri; di ayat-ayat lain yang diejek
  adalah agama atau Nabi oleh orang kafir. Jangan samakan arah
  tuduhannya (T-13).
- **2:70 vs 43:49 (*ad'u lanā rabbaka* + *lamuhtadūn*).** *Lamuhtadūn*
  hanya 2× dalam Qur'an: 2:70 (*wa-innā in shā'a Allāh lamuhtadūn*)
  dan 43:49 (*wa-qālū yā ayyuhā as-sāḥir ad'u lanā rabbaka bimā
  'ahida 'indaka innanā lamuhtadūn*). Kedua ayat memakai pola yang
  sama — "mohonkanlah kepada Tuhanmu untuk kami … (niscaya) kami
  mendapat petunjuk" — tetapi 43:49 dialamatkan kepada Musa dengan
  sebutan *as-sāḥir* (hai tukang sihir) oleh kaum Fir'aun, tanpa
  *in shā'a Allāh*, dan dalam konteks azab yang menimpa Mesir.
  Persamaan polanya adalah paralel retoris, bukan kisah yang sama.
  *Tashābaha* (2:70) juga muncul di 2:118 (*tashābahat qulūbuhum* —
  hati mereka serupa) dan 3:7 (*mutashābihāt* — ayat-ayat yang
  samar/mirip), tetapi bentuk dan konteksnya berbeda.
- **Hapax dalam rentang ini.** *Ṣafrā'* (2:69), *fāriḍ* (2:68),
  *'awān* (2:68), *tasurru* (2:69) masing-masing hanya sekali dalam
  seluruh Qur'an — tim morfologi wajib mencatatnya sebagai hapax,
  bukan menggeneralisasi maknanya dari ayat lain.
- **Kata *baqarah* / *al-baqar* di luar kisah sapi (2:67–71).**
  Kata dasar b-q-r di luar kisah ini hanya muncul sebagai: *al-baqar*
  generik (hewan ternak) di 6:144 dan 6:146 (hukum halal-haram atas
  sapi dan kambing — konteks fikih, bukan kisah) dan *sab' baqarāt*
  (tujuh ekor sapi) di 12:43 dan 12:46 (mimpi raja Mesir dalam kisah
  Yusuf — tujuh sapi gemuk dimakan tujuh sapi kurus). Tidak ada
  penceritaan ulang kisah sapi Bani Israil di surah lain; surah ini
  adalah satu-satunya saksi kisah tersebut. Nama surah "Al-Baqarah"
  sendiri berasal dari kisah 2:67–73 ini (T-13).

### §3.7 — Perbedaan redaksi terjemahan Indonesia antar sumber

Tiga redaksi terbukti beredar untuk rentang ini (T-11, pemetaan D-05/D-36).
**Redaksi lama (pra-2019)** — AlQuranCloud `id.indonesian`, diambil langsung
2026-11-30 (per ayat):

- 2:66: "Maka Kami jadikan yang demikian itu peringatan bagi orang-orang dimasa itu, dan bagi mereka yang datang kemudian, serta menjadi pelajaran bagi orang-orang yang bertakwa."
- 2:67: "Dan (ingatlah), ketika Musa berkata kepada kaumnya: "Sesungguhnya Allah menyuruh kamu menyembelih seekor sapi betina". Mereka berkata: "Apakah kamu hendak menjadikan kami buah ejekan?" Musa menjawab: "Aku berlindung kepada Allah agar tidak menjadi salah seorang dari orang-orang yang jahil"."
- 2:68: "Mereka menjawab: "Mohonkanlah kepada Tuhanmu untuk kami, agar Dia menerangkan kepada kami; sapi betina apakah itu". Musa menjawab: "Sesungguhnya Allah berfirman bahwa sapi betina itu adalah sapi betina yang tidak tua dan tidak muda; pertengahan antara itu; maka kerjakanlah apa yang diperintahkan kepadamu"."
- 2:69: "Mereka berkata: "Mohonkanlah kepada Tuhanmu untuk kami agar Dia menerangkan kepada kami apa warnanya". Musa menjawab: "Sesungguhnya Allah berfirman bahwa sapi betina itu adalah sapi betina yang kuning, yang kuning tua warnanya, lagi menyenangkan orang-orang yang memandangnya"."
- 2:70: "Mereka berkata: "Mohonkanlah kepada Tuhanmu untuk kami agar Dia menerangkan kepada kami bagaimana hakikat sapi betina itu, karena sesungguhnya sapi itu (masih) samar bagi kami dan sesungguhnya kami insya Allah akan mendapat petunjuk (untuk memperoleh sapi itu)"."

**Redaksi 2019** (Bimas baca langsung, §3.1–§3.5) berbeda dari redaksi lama
pada kelima ayat, antara lain: "Maka Kami jadikan yang demikian itu
peringatan" → "Maka, Kami jadikan (yang demikian) itu sebagai
peringatan"; "dimasa" → "pada masa" (2:66); "menyuruh" → "memerintahkan";
"buah ejekan" → "sebagai ejekan"; "salah seorang dari orang-orang yang
jahil" → "termasuk orang-orang yang jahil" (2:67); "Mereka menjawab" →
"Mereka berkata"; "menerangkan" → "menjelaskan"; "sapi betina apakah
itu" (bentuk tanya) → "tentang (sapi) itu" (2:68); "sapi betina yang
kuning, yang kuning tua warnanya, lagi menyenangkan" → "sapi yang
warnanya kuning tua, yang menyenangkan"; "lagi" dihapus (2:69);
"bagaimana hakikat sapi betina itu" → "tentang (sapi) itu";
"(masih) samar" → "belum jelas"; "insya Allah akan mendapat petunjuk
(untuk memperoleh sapi itu)" → "jika Allah menghendakinya, niscaya
kami mendapat petunjuk" (2:70).

**Varian B — Quran.com API resource 33 (redaksi ketiga, BUKAN 2019 dan
bukan redaksi lama; jangan sebut "2019")** — berbeda dari 2019 pada
kelima ayat:

- 2:66 — 2019: "Maka, Kami jadikan (yang demikian) itu sebagai peringatan bagi orang-orang pada masa itu dan bagi mereka yang datang kemudian, serta menjadi pelajaran bagi orang-orang yang bertakwa." vs resource 33: "Maka Kami jadikan (yang demikian) itu peringatan bagi orang-orang pada masa itu, dan bagi mereka yang datang kemudian, serta menjadi pelajaran bagi orang-orang yang bertakwa." Perbedaan: "Maka," vs "Maka"; "sebagai peringatan" (2019) vs "peringatan" (res 33); koma sebelum "dan bagi mereka" hanya pada res 33 — redaksi 2:66 paling dekat antara 2019 dan res 33.
- 2:67 — 2019: "(Ingatlah) ketika Musa berkata kepada kaumnya, "Allah memerintahkan kamu agar menyembelih seekor sapi." Mereka bertanya, "Apakah engkau akan menjadikan kami sebagai ejekan?" Dia menjawab, "Aku berlindung kepada Allah agar tidak termasuk orang-orang yang jahil."³¹⁾" vs resource 33: "Dan (ingatlah) ketika Musa berkata kepada kaumnya, "Allah memerintahkan kamu agar menyembelih seekor sapi betina." Mereka bertanya, "Apakah engkau akan menjadikan kami sebagai ejekan?"¹ Dia (Musa) menjawab, "Aku berlindung kepada Allah agar tidak menjadi orang-orang yang bodoh."" Perbedaan: res 33 mempertahankan "Dan" pembuka (warisan lama) dan "sapi betina" (2019 menghapus "betina" — T-15); "Dia (Musa) menjawab" vs "Dia menjawab"; "agar tidak menjadi" vs "agar tidak termasuk"; "bodoh" vs "jahil" + catatan kaki 31 Bimas; plus catatan kaki ¹ res 33 yang isinya belum terambil (T-10).
- 2:68 — 2019: "Mereka berkata, "Mohonkanlah kepada Tuhanmu untuk kami agar Dia menjelaskan kepada kami tentang (sapi) itu." Dia (Musa) menjawab, "Dia (Allah) berfirman bahwa sapi itu tidak tua dan tidak muda, (tetapi) pertengahan antara itu. Maka, kerjakanlah apa yang diperintahkan kepadamu."" vs resource 33: "Mereka berkata, "Mohonkanlah kepada Tuhanmu untuk kami agar Dia menjelaskan kepada kami tentang (sapi betina) itu." Dia (Musa) menjawab, "Dia (Allah) berfirman, bahwa sapi betina itu tidak tua dan tidak muda, (tetapi) pertengahan antara itu. Maka kerjakanlah apa yang diperintahkan kepadamu!"" Perbedaan: "(sapi)" vs "(sapi betina)"; "berfirman bahwa" vs "berfirman, bahwa"; "Maka, kerjakanlah" vs "Maka kerjakanlah"; "kepadamu." vs "kepadamu!".
- 2:69 — 2019: "Mereka berkata, "Mohonkanlah kepada Tuhanmu untuk kami agar Dia menjelaskan kepada kami apa warnanya." Dia (Musa) menjawab, "Dia (Allah) berfirman bahwa (sapi) itu adalah sapi yang warnanya kuning tua, yang menyenangkan orang-orang yang memandang(-nya)."" vs resource 33: "Mereka berkata, "Mohonkanlah kepada Tuhanmu untuk kami agar Dia menjelaskan kepada kami apa warnanya." Dia (Musa) menjawab, "Dia Allah berfirman, bahwa (sapi) itu adalah sapi betina yang kuning cerah warnanya, yang menyenangkan orang-orang yang memandang(nya)."" Perbedaan: "Dia (Allah)" vs "Dia Allah" (tanpa kurung); "kuning tua" (2019) vs "kuning cerah" (res 33) — T-16; "memandang(-nya)" vs "memandang(nya)".
- 2:70 — 2019: "Mereka berkata, "Mohonkanlah kepada Tuhanmu untuk kami agar Dia menjelaskan kepada kami tentang (sapi) itu. (Karena) sesungguhnya sapi itu belum jelas bagi kami, dan jika Allah menghendakinya, niscaya kami mendapat petunjuk."" vs resource 33: "Mereka berkata, "Mohonkanlah kepada Tuhanmu untuk kami agar Dia menjelaskan kepada kami tentang (sapi betina) itu. (Karena) sesungguhnya sapi itu belum jelas bagi kami, dan jika Allah menghendaki, niscaya kami mendapat petunjuk."" Perbedaan: hanya "(sapi)" vs "(sapi betina)" dan "menghendakinya" vs "menghendaki" — redaksi 2:70 paling dekat kedua setelah 2:66.

**Saheeh International — AlQuranCloud `en.sahih` vs Quran.com resource 20:**
identik kata-per-kata pada kelima ayat kecuali: Quran.com memakai "Allāh"
bermacron (2:66 ×1, 2:67 ×2, 2:68 ×1, 2:69 ×1, 2:70 ×1) sedangkan
AlQuranCloud "Allah"; AlQuranCloud 2:69 memiliki spasi ekor sebelum tanda
kutip penutup ("…observers.' ") — kemungkinan artefak API, bukan bagian
terjemahan (T-12). Sisipan kurung Saheeh pada rentang ini: "[recall]",
"[them]", "[Moses]", "[Allah]", "[all]".

### §3.8 — Catatan encoding (dihitung programatik dari berkas Tanzil)

Dihitung dengan skrip Python langsung dari `/tmp/tanzil-uthmani.txt`
(baris `2|66` s.d. `2|70`); angka di bawah adalah hitungan codepoint,
bukan perkiraan.

| Tanda | 2:66 | 2:67 | 2:68 | 2:69 | 2:70 | Total |
|---|---|---|---|---|---|---|
| Tatweel U+0640 | 0 | 0 | 0 | 0 | 0 | **0** |
| Dagger alif U+0670 | 2 | 2 | 1 | 1 | 1 | **7** |
| Alif waslah U+0671 | 0 | 3 | 2 | 2 | 3 | **10** |
| Maddah U+0653 | 0 | 2 | 0 | 1 | 2 | **5** |
| Maddah kecil U+06E4 | 0 | 0 | 0 | 0 | 0 | 0 |
| Mīm kecil iqlab U+06E2 | 0 | 0 | 1 | 0 | 0 | **1** |
| Mīm kecil U+06ED | 0 | 0 | 0 | 0 | 0 | 0 |
| Nol kecil U+06DF | 0 | 2 | 2 | 1 | 1 | **6** |
| Ṣilah yā' kecil U+06E6 | 0 | 1 | 0 | 0 | 0 | **1** |
| Ṣilah wāw kecil U+06E5 | 0 | 0 | 1 | 1 | 0 | **2** |
| Hamzah atas U+0654 | 0 | 0 | 0 | 0 | 0 | 0 |
| Hamzah bawah U+0655 | 0 | 0 | 0 | 0 | 0 | 0 |
| Alif maqṣūrah U+0649 | 0 | 1 | 1 | 0 | 1 | **3** |
| Yā' kecil U+06E7 | 0 | 0 | 0 | 0 | 0 | 0 |
| Waqf ۖ U+06D6 | 0 | 2 | 1 | 0 | 0 | **3** |
| Waqf ۗ U+06D7 | 0 | 0 | 0 | 0 | 0 | **0** |
| Waqf ۚ U+06DA | 0 | 0 | 1 | 1 | 0 | **2** |
| Rub' ۞ U+06DE | 0 | 0 | 0 | 0 | 0 | 0 |
| Sajdah | 0 | 0 | 0 | 0 | 0 | 0 |

- **Tatweel 0×** — deret antar-rentang sejak 2:26–30 menjadi
  0/4/1/1/1/0/0/5/**0**; kedua kalinya 0 setelah 2:56–60 (dan 2:26–30).
  Seluruh rentang ini tanpa tatweel sama sekali — jangan tambahkan
  tatweel dari Quran.com (§4 bawah) ke kolom Arab.
- **Dagger alif 7** — lokus: 2:66 *fa-ja'alnāhā* (فَجَعَلْنَٰهَا),
  *nakālan* (نَكَٰلًا); 2:67 *Mūsā* (مُوسَىٰ), *al-jāhilīn*
  (ٱلْجَٰهِلِينَ); 2:68 *dhālika* (ذَٰلِكَ); 2:69 *an-nāẓirīn*
  (ٱلنَّٰظِرِينَ); 2:70 *tashābaha* (تَشَٰبَهَ).
- **Alif waslah U+0671 10×** — lokus: 2:67 *Allāha* (إِنَّ ٱللَّهَ),
  *bi-Allāhi* (بِٱللَّهِ), *al-jāhilīn* (ٱلْجَٰهِلِينَ); 2:68 *ad'u*
  (ٱدْعُ), *faf'alū* (فَٱفْعَلُوا۟); 2:69 *ad'u* (ٱدْعُ),
  *an-nāẓirīn* (ٱلنَّٰظِرِينَ); 2:70 *ad'u* (ٱدْعُ), *al-baqar*
  (ٱلْبَقَرَ), *Allāh* (ٱللَّهُ). **Bimas memakai 0 alif waslah pada
  kelima ayat** — seluruh posisi waslah diganti alif biasa U+0627
  (T-02).
- **Maddah U+0653 5×:** 2:67 *li-qaumihī* (لِقَوْمِهِۦٓ — maddah
  sesudah ṣilah yā' kecil), *qālū* (قَالُوٓا۟); 2:69 *ṣafrā'*
  (صَفْرَآءُ); 2:70 *innā* (وَإِنَّآ), *shā'a* (شَآءَ). Maddah
  kecil U+06E4 0× pada Tanzil — tetapi Bimas memakai U+06E4 pada
  2:69 *ṣafrā'* (صَفْرَاۤءُ) dan 2:70 *shā'a* (شَاۤءَ) (T-02).
- **Mīm kecil iqlab U+06E2 1×:** 2:68 *'awānun bayna* (عَوَانٌۢ
  بَيْنَ — tanwin sebelum bā'). U+06ED 0×.
- **Nol kecil U+06DF 6×:** 2:67 *tadhbaḥū, qālū*; 2:68 *qālū,
  faf'alū*; 2:69 *qālū*; 2:70 *qālū* — semuanya alif zaidah sesudah
  wāw jamak (alif fāriqah). **Bimas memakai 0 nol kecil pada kelima
  ayat** (T-02). 2:66 0× (tidak ada wāw jamak ber-alif pada ayat itu).
- **Ṣilah 3×:** yā' kecil U+06E6 1× (2:67 *li-qaumihī*); wāw kecil
  U+06E5 2× (2:68 dan 2:69 *innahū*). Bimas mengganti ketiganya
  dengan U+0656 (2:67, lokus yā') dan U+0657 (2:68, 2:69, lokus
  wāw) — pola yang sama dengan dossier 2:51–55 (T-02).
- **Hamzah atas U+0654 0× dan hamzah bawah U+0655 0×** — tidak ada
  hamzah di atas/bawah alif pada rentang ini (berbeda dengan 2:61–65
  yang memiliki 4 hamzah atas).
- **Alif maqṣūrah U+0649 3×:** 2:67 *Mūsā* (مُوسَىٰ), 2:68 *hiya*
  (هِىَ), 2:70 *hiya* (هِىَ) — preposisi/kata ganti *hiya* memakai
  ى akhir pada ortografi Utsmani; Bimas menulis *hiya* dengan yā'
  biasa U+064A (هِيَ) (T-02).
- **Yā' kecil U+06E7 0×** — tidak ada pada rentang ini.
- **Tidak ada rub' ۞ dan tidak ada sajdah** pada rentang ini.
- **Bimas vs Tanzil (perbedaan sistematis, T-02):** Bimas
  menghilangkan alif waslah (10× → 0), nol kecil (6× → 0), dan
  ṣilah kecil U+06E5/U+06E6 (3× → diganti U+0656/U+0657); memakai
  maddah kecil U+06E4 untuk *ṣafrā'* dan *shā'a* (Tanzil U+0653);
  memakai sukūn eksplisit U+0652 pada *yubayyin* (2:68–70) dan
  *Allāh* dengan dagger alif (2:67 *Allāha, bi-Allāhi*; 2:70
  *Allāhu*) sedangkan Tanzil menulis *Allāh* tanpa dagger alif pada
  ketiga lokus itu; Bimas 2:66 menghilangkan dagger alif pada
  *nakālan* (نَكَالًا) sedangkan Tanzil mempertahankannya (نَكَٰلًا).
  Panjang string Bimas vs Tanzil: 92/180/179/153/135 vs 92/178/177/
  153/132.
- **Quran.com `text_uthmani` vs Tanzil (T-07):** tidak identik pada
  4 dari 5 ayat — Quran.com menambah tatweel: 2:66 +2
  (*fa-ja'alnāhā*, *nakālan*), 2:67 +1 (*al-jāhilīn*), 2:69 +1
  (*an-nāẓirīn*), 2:70 +1 (*tashābaha*). Total +5 tatweel. Panjang
  string: Tanzil 92/178/177/153/132 vs Quran.com 94/179/177/154/133.
  **2:68 identik byte-per-byte** (177 = 177, selisih 0) — pertama
  kalinya satu ayat identik penuh dalam pekerjaan dossier Juz 1.
  Jangan salin tatweel Quran.com ke kolom Arab; kolom Arab otoritatif
  tetap Tanzil.

### §3.9 — Waqf dan penanda rukuk/rub'

| Ayat | Waqf Tanzil | Waqf Bimas | Keterangan |
|---|---|---|---|
| 2:66 | — (tidak ada) | — (tidak ada) | Sepakat tanpa waqf |
| 2:67 | ۖ ×2 (sesudah *baqaratan*, sesudah *huzuwan*) | ۗ ×2 (posisi sama) | Posisi sama, tanda berbeda (T-08) |
| 2:68 | ۚ ×1 (sesudah *hiya*), ۖ ×1 (sesudah *dhālika*) | ۗ ×3 (sesudah *hiya*, sesudah *bikr*, sesudah *dhālika*) | Bimas menambah 1 waqf + normalisasi ke ۗ (T-08) |
| 2:69 | ۚ ×1 (sesudah *lawnuhā*) | ۗ ×1 (posisi sama) | Posisi sama, tanda berbeda (T-08) |
| 2:70 | — (tidak ada) | ۙ U+06D9 ×1 (sesudah *hiya*) + ۗ ×1 (sesudah *'alainā*) | Bimas menambah 2 waqf (T-08) |

- **Total waqf Tanzil pada rentang ini: 5** (ۖ ×3, ۚ ×2, ۗ ×0) —
  satu-satunya rentang sejauh ini tanpa satu pun ۗ di Tanzil.
  **Total waqf Bimas: 8** (ۗ ×7, ۙ ×1).
- **Perbedaan Tanzil vs Bimas pada 4 dari 5 ayat** (T-08): hanya 2:66
  yang sepakat (tanpa waqf). Pola Bimas: (a) normalisasi ۖ/ۚ menjadi
  ۗ pada 2:67, 2:68, 2:69; (b) penambahan waqf pada 2:68 (sesudah
  *bikr*) dan 2:70 (dua waqf); (c) tanda ۙ U+06D9 hanya muncul di
  Bimas 2:70 — maknanya (waqf lāzim atau penanda lain) belum
  diverifikasi ke cetakan, jangan jadikan salah satu otoritatif tanpa
  saksi cetak.
- **Rukuk:** rukuk 9 = 2:62–71 (10 ayat); rentang ini seluruhnya di
  dalam rukuk 9 (T-05). Rukuk 9 lebih panjang dari rukuk 8 (2:60–61,
  hanya 2 ayat).
- **Rub':** tidak ada penanda rub' baru; rub' 4 hizb 1 berlanjut
  (2:60–2:74); rub' berikutnya (rub' 1 hizb 2) di 2:75 (T-06).

### §3.10 — Hitungan token

| Ayat | Quran.com API v4* | Tanzil (pisah-spasi minus penanda) | Selisih |
|---|---|---|---|
| 2:66 | 9 | 9 | 0 |
| 2:67 | 20 | 20 | 0 |
| 2:68 | 23 | 23 | 0 |
| 2:69 | 18 | 18 | 0 |
| 2:70 | 17 | 17 | 0 |
| **Total** | **87** | **87** | **0** |

\* API v4 mengembalikan 10/21/24/19/18 "words" mentah karena penanda
akhir ayat (٦٦…٧٠) ikut terhitung sebagai satu word; dikurangi penanda
itu = 9/20/23/18/17, cocok dengan Tanzil. Hitungan pisah-spasi mentah
dari berkas Tanzil (termasuk token penanda waqf yang berdiri sendiri):
2:66 = 9, 2:67 = 22, 2:68 = 25, 2:69 = 19, 2:70 = 17; total 92. Tanpa
token penanda (ۖ/ۚ): 2:66 = 9, 2:67 = 20, 2:68 = 23, 2:69 = 18,
2:70 = 17; **total 87** — sama persis dengan Quran.com. Tidak ada
selisih segmentasi jenis *yā ayyuhā* (2:21), *yā Ādamu* (2:33/2:35),
atau pemisahan prefiks (2:40) pada kelima ayat ini. **QAC belum
terverifikasi** pada rentang ini (T-17) — kolom QAC pada tabel
dossier sebelumnya tidak dapat diisi sesi ini. **Bayna.co belum
terverifikasi** (D-33). **Kumulatif Juz 1 s.d. 2:70 = 1.085 token**
(998 s.d. 2:65 + 87). Penetapan akar/lema per token diserahkan ke
tim morfologi berdasarkan hitungan ini.

## §4 — Anotasi kata (morfologi)

### Sumber dan metode

- **Sumber morfologi utama:** Quranic Arabic Corpus Leeds (QAC),
  `corpus.quran.com/wordbyword.jsp?chapter=2&verse=66` (memuat 2:66–2:67),
  `...?chapter=2&verse=68` (memuat 2:68–2:69), `...?chapter=2&verse=70`
  (memuat 2:70 saja) — dua ayat per halaman, lihat M-05. Ketiga halaman
  berhasil dibuka langsung dalam sesi ini.
- **Verifikasi akar per lokus:** halaman morfologi per kata QAC
  (`wordmorphology.jsp?location=(2:66:1)` dst.) dibuka langsung untuk
  **53 dari 56 token berkonten** pada rentang ini — semuanya mengembalikan
  HTTP 200 dan kalimat akarnya ("The … triliteral root is …") berhasil
  diekstrak dan dicocokkan, termasuk ketiga lokus *Allāh* (2:67:6, 2:67:16,
  2:70:16; a-l-h, DRAF warisan). **Tiga lokus tidak terverifikasi:**
  2:69:8, 2:69:11, 2:69:13 — halaman morfologinya mengembalikan 429 pada
  sesi ini dan tidak diulang; ketiganya dicatat DRAF-lokus (M-02). Tidak ada
  akar yang diklaim TERVALIDASI tanpa bukti lokus pada sesi ini, kecuali
  akar yang terverifikasi pada lokus lain dalam rentang yang sama (lihat
  M-02).
- **Silang-cek segmentasi:** Quran.com API v4
  (`/verses/by_key/2:66…70?words=true`) — kelima ayat cocok dengan QAC
  (lihat §2). **Bayna.co: tidak terverifikasi dalam sesi ini** —
  `bayna.co/2/66` mengembalikan HTTP 404, sama seperti `bayna.co/2/61`
  pada dossier 2:61–65 (M-04).
- **Teks Arab:** kolom Arab pada tabel di bawah mengikuti **teks Tanzil
  Utsmani v1.1**, disisipkan dari berkas Tanzil asli
  (`/tmp/tanzil-uthmani.txt`, SHA-256
  `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` —
  identik dengan yang dicatat dossier 2:26–30 s.d. 2:61–65), bukan dari
  tampilan QAC/Quran.com. Hitungan pisah-spasi berkas Tanzil tanpa token
  penanda waqf/rub' = 87, sama persis dengan QAC (§2). Tanda ortografi
  Tanzil pada rentang ini: tatweel U+0640 ×0 (seri tatweel Juz 1 sejauh
  ini: 0/4/1/1/1/0/0/5/0), dagger alif U+0670 ×7, alif waslah U+0671 ×10,
  maddah U+0653 ×5, waqf ۖ ×3 + ۚ ×2, wāw kecil U+06E5 ×2 (2:68:10 dan
  2:69:10 *innahū* — ṣilah), nūn kecil U+06E2 ×1 (2:68:18 *ʿawānun* —
  iqlab).
- **Standar:** `workspace/goals/qur-an-corpus-lab/standar-korpus.md` §3.
  Kata fungsi, pronomina menempel, dan nama diri tidak diberi akar buatan.
  Akar warisan DRAF yang muncul pada rentang ini: **Allāh (a-l-h)** pada
  2:67:6, 2:67:16, 2:70:16. Akar warisan DRAF lain (aṣ-ṣirāṭ, ism,
  aṣ-ṣalāh, qablika, al-ākhirah, yūqinūn, an-nās, shayāṭīn, ṭughyān,
  ʾ-w-l untuk āl) tidak muncul di sini. Akar q-w-l dan k-w-n sudah
  TERVALIDASI (dossier 2:36–40) — q-w-l muncul 10×, k-w-n 1× pada rentang
  ini.
- **Transliterasi:** tabel di bawah memakai **SKB 1987** sesuai tugas
  (bukan gaya QAC seperti pada dossier 2:61–65 — lihat M-06). Contoh:
  *tażbaḥū*, *tasyābaha*, *ṣafrā'u*. Kolom "Posisi" memakai penomoran
  QAC (ayat:token); penanda waqf yang berdiri sendiri pada teks Tanzil
  tidak dihitung sebagai token. Akar ditulis dengan transliterasi
  konsonan gaya dossier sebelumnya (ʾ = hamzah, ʿ = ʿayn).
- **Bukan bagian tugas ini:** nomor halaman tafsir (tidak ditebak) dan tabel
  qiraat (tidak dibuat).

### §4.1 — Hitungan token

| Ayat | QAC | Quran.com API v4* | Bayna.co | Selisih |
|---|---|---|---|---|
| 2:66 | 9 | 9 | — (M-04) | 0 |
| 2:67 | 20 | 20 | — (M-04) | 0 |
| 2:68 | 23 | 23 | — (M-04) | 0 |
| 2:69 | 18 | 18 | — (M-04) | 0 |
| 2:70 | 17 | 17 | — (M-04) | 0 |
| **Total** | **87** | **87** | — | **0** |

\* API v4 mengembalikan 10/21/24/19/18 "words" mentah karena penanda akhir
ayat (٦٦…٧٠) ikut terhitung sebagai satu word; dikurangi penanda itu =
9/20/23/18/17, cocok dengan QAC. Hitungan pisah-spasi dari berkas Tanzil
(termasuk token penanda waqf yang berdiri sendiri): 2:66 = 9, 2:67 = 22,
2:68 = 25, 2:69 = 19, 2:70 = 17; total 92. Tanpa token penanda (ۖ ×3,
ۚ ×2): 2:66 = 9, 2:67 = 20, 2:68 = 23, 2:69 = 18, 2:70 = 17;
**total 87** — sama persis dengan QAC. Tidak ada selisih segmentasi jenis
*yā ayyuhā* (2:21), *yā Ādamu* (2:33/2:35), atau pemisahan prefiks (2:40)
pada kelima ayat ini. *wa-idh* (2:67:1) satu token, seperti pada 2:58,
2:60, 2:61, 2:63. Tiga lompatan nomor id pada API Quran.com (M-10)
bersesuaian dengan token penanda waqf, bukan selisih segmentasi. API v4
juga mencatat: 2:66–2:69 pada mushaf halaman 10, **2:70 pada halaman 11**
(pindah halaman di tengah rentang); kelima ayat pada ruku 9 dan rub'
ke-4 hizb 1.

### Tabel anotasi per token

### §4.2 — QS 2:66 (9 token; 7 berkonten + 2 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| فَجَعَلْنَٰهَا | faja'alnāhā | 2:66:1 | j-ʿ-l | maka Kami jadikan itu (māḍī bentuk I, 1pl + hā mafʿūl bih; fā' ʿāṭifah) | TERVALIDASI |
| نَكَٰلًا | nakālan | 2:66:2 | n-k-l | (sebagai) peringatan / hukuman pencegah (nakirah, manṣūb; mafʿūl bih kedua *jaʿala*) | TERVALIDASI |
| لِّمَا | limā | 2:66:3 | — (lām + mā mawṣūl) | bagi (orang-orang) yang (jār-majrūr) | fungsi, tanpa akar |
| بَيْنَ | bayna | 2:66:4 | b-y-n | di hadapan / di depan (ẓarf makān, manṣūb; muḍāf — M-03) | TERVALIDASI |
| يَدَيْهَا | yadayhā | 2:66:5 | y-d-y | kedua tangan mereka — idiom "yang ada di hadapan mereka (pada masa itu)" (dual, majrūr; muḍāf ilayh *bayna*; + ḍamīr 3fs) | TERVALIDASI |
| وَمَا | wamā | 2:66:6 | — (wāw + mā mawṣūl) | dan (bagi orang-orang) yang (maʿṭūf pada *limā*) | fungsi, tanpa akar |
| خَلْفَهَا | khalfahā | 2:66:7 | kh-l-f | di belakang / sesudah mereka (ẓarf makān, manṣūb; + ḍamīr 3fs) | TERVALIDASI |
| وَمَوْعِظَةً | wamaw'iẓatan | 2:66:8 | w-ʿ-ẓ | dan (sebagai) pelajaran / nasihat (maʿṭūf pada *nakālan*, manṣūb) | TERVALIDASI |
| لِّلْمُتَّقِينَ | lilmuttaqīna | 2:66:9 | w-q-y | bagi orang-orang yang bertakwa (ism fāʿil bentuk VIII, jamak maskulin, majrūr) | TERVALIDASI |

### §4.3 — QS 2:67 (20 token; 14 berkonten + 5 fungsi + 1 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَإِذْ | wa-iż | 2:67:1 | — (wāw + ẓarf zamān) | dan (ingatlah) ketika (QAC: CONJ — M-09) | fungsi, tanpa akar |
| قَالَ | qāla | 2:67:2 | q-w-l | (Musa) berkata (māḍī bentuk I, 3ms) | TERVALIDASI |
| مُوسَىٰ | Mūsā | 2:67:3 | — (nama diri) | Musa (PN marfūʿ; mamnūʿ min aṣ-ṣarf) | nama diri, tanpa akar |
| لِقَوْمِهِۦٓ | liqawmihī | 2:67:4 | q-w-m | kepada kaumnya (jār-majrūr; + ḍamīr 3ms) | TERVALIDASI |
| إِنَّ | inna | 2:67:5 | — (ḥarf naṣb) | sesungguhnya (ism-nya *Allāh*) | fungsi, tanpa akar |
| ٱللَّهَ | Allāha | 2:67:6 | a-l-h | Allah (manṣūb; ism *inna*) | **DRAF** (akar diperdebatkan, §4) |
| يَأْمُرُكُمْ | ya'murukum | 2:67:7 | ʾ-m-r | Dia memerintahkan kamu (muḍāriʿ marfūʿ 3ms + kum mafʿūl; khabar *inna*) | TERVALIDASI |
| أَن | an | 2:67:8 | — (ḥarf maṣdarī) | agar / bahwa (menetapkan manṣūb pada *tażbaḥū*) | fungsi, tanpa akar |
| تَذْبَحُوا۟ | tażbaḥū | 2:67:9 | dh-b-ḥ | kamu menyembelih (muḍāriʿ manṣūb 2mp sesudah *an*) | TERVALIDASI |
| بَقَرَةً | baqaratan | 2:67:10 | b-q-r | seekor sapi betina (nakirah, manṣūb; mafʿūl bih *tażbaḥū*) | TERVALIDASI |
| قَالُوٓا۟ | qālū | 2:67:11 | q-w-l | mereka berkata (māḍī bentuk I, 3mp; akar sama dengan *qāla* 2:67:2) | TERVALIDASI |
| أَتَتَّخِذُنَا | atattakhiżunā | 2:67:12 | ʾ-kh-dh | apakah engkau menjadikan kami (muḍāriʿ bentuk VIII, marfūʿ 2ms + nā mafʿūl; hamzah istifhām) | TERVALIDASI |
| هُزُوًا | huzuwan | 2:67:13 | h-z-ʾ | (sebagai bahan) ejekan (nakirah, manṣūb; mafʿūl bih kedua *tattakhiżunā* — M-12) | TERVALIDASI |
| قَالَ | qāla | 2:67:14 | q-w-l | (Musa) berkata (māḍī bentuk I, 3ms) | TERVALIDASI |
| أَعُوذُ | a'ūżu | 2:67:15 | ʿ-w-dh | aku berlindung (muḍāriʿ marfūʿ 1s) | TERVALIDASI |
| بِٱللَّهِ | billāhi | 2:67:16 | a-l-h | kepada Allah (jār-majrūr; mutaʿalliq *aʿūżu*) | **DRAF** (akar diperdebatkan, §4) |
| أَنْ | an | 2:67:17 | — (ḥarf maṣdarī) | agar / bahwa (menetapkan manṣūb pada *akūna*) | fungsi, tanpa akar |
| أَكُونَ | akūna | 2:67:18 | k-w-n | aku menjadi (muḍāriʿ manṣūb 1s — *kāna* nāqiṣah; khabarnya *mina l-jāhilīn*) | TERVALIDASI |
| مِنَ | mina | 2:67:19 | — (ḥarf jarr) | dari / di antara (bagian dari *mina l-jāhilīn*) | fungsi, tanpa akar |
| ٱلْجَٰهِلِينَ | al-jāhilīna | 2:67:20 | j-h-l | orang-orang yang bodoh (ism fāʿil bentuk I, jamak maskulin, majrūr) | TERVALIDASI |

### §4.4 — QS 2:68 (23 token; 13 berkonten + 10 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| قَالُوا۟ | qālū | 2:68:1 | q-w-l | mereka berkata (māḍī bentuk I, 3mp) | TERVALIDASI |
| ٱدْعُ | ud'u | 2:68:2 | d-ʿ-w | mohonkanlah (perintah bentuk I, 2ms) | TERVALIDASI |
| لَنَا | lanā | 2:68:3 | — (lām + ḍamīr) | untuk kami (mutaʿalliq *udʿu*) | fungsi, tanpa akar |
| رَبَّكَ | rabbaka | 2:68:4 | r-b-b | Tuhanmu (manṣūb; mafʿūl bih *udʿu*; + ḍamīr 2ms) | TERVALIDASI |
| يُبَيِّن | yubayyin | 2:68:5 | b-y-n | (agar) Dia menjelaskan (muḍāriʿ bentuk II, majzūm 3ms; jawāb al-ṭalab sesudah perintah *udʿu*) | TERVALIDASI |
| لَّنَا | lanā | 2:68:6 | — (lām + ḍamīr) | kepada kami (mutaʿalliq *yubayyin*) | fungsi, tanpa akar |
| مَا | mā | 2:68:7 | — (ism istifhām) | apa (mafʿūl bih *yubayyin*) | fungsi, tanpa akar |
| هِىَ | hiya | 2:68:8 | — (ḍamīr munfaṣil) | ia (mubtada' — *hiya baqaratun*) | fungsi, tanpa akar |
| قَالَ | qāla | 2:68:9 | q-w-l | (Musa) berkata (māḍī bentuk I, 3ms) | TERVALIDASI |
| إِنَّهُۥ | innahū | 2:68:10 | — (inna + ḍamīr) | sesungguhnya Dia (ism *inna* = hū; khabarnya *yaqūlu*) | fungsi, tanpa akar |
| يَقُولُ | yaqūlu | 2:68:11 | q-w-l | (Dia) berfirman (muḍāriʿ marfūʿ 3ms; khabar *inna*) | TERVALIDASI |
| إِنَّهَا | innahā | 2:68:12 | — (inna + ḍamīr) | sesungguhnya ia (ism *inna* = hā) | fungsi, tanpa akar |
| بَقَرَةٌ | baqaratun | 2:68:13 | b-q-r | (adalah) sapi betina (nakirah, marfūʿ; khabar *inna*) | TERVALIDASI |
| لَّا | lā | 2:68:14 | — (ḥarf nafy) | tidak | fungsi, tanpa akar |
| فَارِضٌ | fāriḍun | 2:68:15 | f-r-ḍ | tua (ism fāʿil bentuk I, marfūʿ; ṣifah *baqaratun* — M-11) | TERVALIDASI |
| وَلَا | walā | 2:68:16 | — (wāw + lā nāfiyah) | dan tidak | fungsi, tanpa akar |
| بِكْرٌ | bikrun | 2:68:17 | b-k-r | muda (ṣifah, marfūʿ — M-11) | TERVALIDASI |
| عَوَانٌۢ | 'awānun | 2:68:18 | ʿ-w-n | pertengahan (marfūʿ; ṣifah ketiga *baqaratun*) | TERVALIDASI |
| بَيْنَ | bayna | 2:68:19 | b-y-n | di antara (ẓarf makān, manṣūb; mutaʿalliq *ʿawānun* — M-03) | TERVALIDASI |
| ذَٰلِكَ | żālika | 2:68:20 | — (ism isyārah) | itu (muḍāf ilayh *bayna*) | fungsi, tanpa akar |
| فَٱفْعَلُوا۟ | faf'alū | 2:68:21 | f-ʿ-l | maka kerjakanlah (perintah bentuk I, 2mp; fā' isti'nāfiyyah) | TERVALIDASI |
| مَا | mā | 2:68:22 | — (ism mawṣūl) | apa (yang) (mafʿūl bih *fafʿalū*) | fungsi, tanpa akar |
| تُؤْمَرُونَ | tu'marūna | 2:68:23 | ʾ-m-r | kamu diperintahkan (muḍāriʿ mabnī li-l-majhūl, marfūʿ 2mp; ṣilah *mā*; akar sama dengan *ya'murukum* 2:67:7) | TERVALIDASI |

### §4.5 — QS 2:69 (18 token; 13 berkonten + 5 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| قَالُوا۟ | qālū | 2:69:1 | q-w-l | mereka berkata (māḍī bentuk I, 3mp) | TERVALIDASI |
| ٱدْعُ | ud'u | 2:69:2 | d-ʿ-w | mohonkanlah (perintah bentuk I, 2ms) | TERVALIDASI |
| لَنَا | lanā | 2:69:3 | — (lām + ḍamīr) | untuk kami (mutaʿalliq *udʿu*) | fungsi, tanpa akar |
| رَبَّكَ | rabbaka | 2:69:4 | r-b-b | Tuhanmu (manṣūb; mafʿūl bih *udʿu*; + ḍamīr 2ms) | TERVALIDASI |
| يُبَيِّن | yubayyin | 2:69:5 | b-y-n | (agar) Dia menjelaskan (muḍāriʿ bentuk II, majzūm 3ms; jawāb al-ṭalab) | TERVALIDASI |
| لَّنَا | lanā | 2:69:6 | — (lām + ḍamīr) | kepada kami (mutaʿalliq *yubayyin*) | fungsi, tanpa akar |
| مَا | mā | 2:69:7 | — (ism istifhām) | apa (mafʿūl bih *yubayyin*) | fungsi, tanpa akar |
| لَوْنُهَا | lawnuhā | 2:69:8 | l-w-n | warnanya (marfūʿ; khabar *mā*; + ḍamīr 3fs) | **DRAF-lokus** (M-02; akar terverifikasi di 2:69:16) |
| قَالَ | qāla | 2:69:9 | q-w-l | (Musa) berkata (māḍī bentuk I, 3ms) | TERVALIDASI |
| إِنَّهُۥ | innahū | 2:69:10 | — (inna + ḍamīr) | sesungguhnya Dia (ism *inna* = hū; khabarnya *yaqūlu*) | fungsi, tanpa akar |
| يَقُولُ | yaqūlu | 2:69:11 | q-w-l | (Dia) berfirman (muḍāriʿ marfūʿ 3ms; khabar *inna*) | **DRAF-lokus** (M-02; akar terverifikasi di 2:67:2 dst.) |
| إِنَّهَا | innahā | 2:69:12 | — (inna + ḍamīr) | sesungguhnya ia (ism *inna* = hā) | fungsi, tanpa akar |
| بَقَرَةٌ | baqaratun | 2:69:13 | b-q-r | (adalah) sapi betina (nakirah, marfūʿ; khabar *inna*) | **DRAF-lokus** (M-02; akar terverifikasi di 2:67:10, 2:68:13, 2:70:10) |
| صَفْرَآءُ | ṣafrā'u | 2:69:14 | ṣ-f-r | kuning (tua) (ṣifah, marfūʿ) | TERVALIDASI |
| فَاقِعٌ | fāqi'un | 2:69:15 | f-q-ʿ | sangat (kuningnya) / cemerlang (ism fāʿil bentuk I, marfūʿ; ṣifah kedua *baqaratun*) | TERVALIDASI |
| لَّوْنُهَا | lawnuhā | 2:69:16 | l-w-n | warnanya (marfūʿ; fāʿil ism fāʿil *fāqiʿ*; + ḍamīr 3fs; akar sama dengan *lawnuhā* 2:69:8) | TERVALIDASI |
| تَسُرُّ | tasurru | 2:69:17 | s-r-r | menyenangkan (muḍāriʿ marfūʿ 3fs; jumlah fiʿliyyah ṣifah *baqaratun*, fāʿil ḍamīr mustatir kembali ke *baqarah*) | TERVALIDASI |
| ٱلنَّٰظِرِينَ | an-nāẓirīna | 2:69:18 | n-ẓ-r | orang-orang yang memandang (ism fāʿil bentuk I, jamak maskulin, manṣūb; mafʿūl bih *tasurru*) | TERVALIDASI |

### §4.6 — QS 2:70 (17 token; 9 berkonten + 8 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| قَالُوا۟ | qālū | 2:70:1 | q-w-l | mereka berkata (māḍī bentuk I, 3mp) | TERVALIDASI |
| ٱدْعُ | ud'u | 2:70:2 | d-ʿ-w | mohonkanlah (perintah bentuk I, 2ms) | TERVALIDASI |
| لَنَا | lanā | 2:70:3 | — (lām + ḍamīr) | untuk kami (mutaʿalliq *udʿu*) | fungsi, tanpa akar |
| رَبَّكَ | rabbaka | 2:70:4 | r-b-b | Tuhanmu (manṣūb; mafʿūl bih *udʿu*; + ḍamīr 2ms) | TERVALIDASI |
| يُبَيِّن | yubayyin | 2:70:5 | b-y-n | (agar) Dia menjelaskan (muḍāriʿ bentuk II, majzūm 3ms; jawāb al-ṭalab) | TERVALIDASI |
| لَّنَا | lanā | 2:70:6 | — (lām + ḍamīr) | kepada kami (mutaʿalliq *yubayyin*) | fungsi, tanpa akar |
| مَا | mā | 2:70:7 | — (ism istifhām) | apa (mafʿūl bih *yubayyin*) | fungsi, tanpa akar |
| هِىَ | hiya | 2:70:8 | — (ḍamīr munfaṣil) | ia (mubtada' — *hiya inna l-baqara…*) | fungsi, tanpa akar |
| إِنَّ | inna | 2:70:9 | — (ḥarf naṣb) | sesungguhnya (ism-nya *al-baqara*) | fungsi, tanpa akar |
| ٱلْبَقَرَ | al-baqara | 2:70:10 | b-q-r | sapi-sapi (betina) itu (maʿrifah, manṣūb; ism *inna*) | TERVALIDASI |
| تَشَٰبَهَ | tasyābaha | 2:70:11 | sh-b-h | samar / serupa (māḍī bentuk VI, 3ms; khabar *inna*) | TERVALIDASI |
| عَلَيْنَا | 'alaynā | 2:70:12 | — (ʿalā + ḍamīr) | bagi kami (mutaʿalliq *tasyābaha*) | fungsi, tanpa akar |
| وَإِنَّآ | wa-innā | 2:70:13 | — (wāw + inna + ḍamīr) | dan sesungguhnya kami (wāw isti'nāfiyyah; *nā* ism *inna*) | fungsi, tanpa akar |
| إِن | in | 2:70:14 | — (ḥarf syarṭ) | jika (syarat; fiʿl syarṭ *syā'a*) | fungsi, tanpa akar |
| شَآءَ | syā'a | 2:70:15 | sh-y-ʾ | (Allah) menghendaki (māḍī bentuk I, 3ms; fiʿl syarṭ) | TERVALIDASI |
| ٱللَّهُ | Allāhu | 2:70:16 | a-l-h | Allah (marfūʿ; fāʿil *syā'a*) | **DRAF** (akar diperdebatkan, §4) |
| لَمُهْتَدُونَ | lamuhtadūna | 2:70:17 | h-d-y | sungguh (kami) akan mendapat petunjuk (ism fāʿil bentuk VIII, jamak maskulin, marfūʿ; lām tawqīd + khabar *inna*; jawāb syarṭ) | TERVALIDASI |

### §4.7 — Daftar akar dan status

**32 akar berbeda, 33 lema; 31 TERVALIDASI, 1 DRAF.**

(Akar b-y-n mencakup dua lema: *bayna* (ẓarf) dan *bayyana* (bentuk II) —
lihat M-03. Akar lain masing-masing satu lema.)

| Akar | Lema | Kemunculan | Status |
|---|---|---|---|
| j-ʿ-l | jaʿala | 2:66:1 | TERVALIDASI |
| n-k-l | nakāl | 2:66:2 | TERVALIDASI |
| b-y-n | bayna / bayyana (bentuk II) | 2:66:4; 2:68:5, 19; 2:69:5; 2:70:5 | TERVALIDASI |
| y-d-y | yad (dual *yadayn*) | 2:66:5 | TERVALIDASI |
| kh-l-f | khalf | 2:66:7 | TERVALIDASI |
| w-ʿ-ẓ | mawʿiẓah | 2:66:8 | TERVALIDASI |
| w-q-y | ittaqā (bentuk VIII) | 2:66:9 | TERVALIDASI |
| q-w-l | qāla | 2:67:2, 11, 14; 2:68:1, 9, 11; 2:69:1, 9, 11; 2:70:1 | TERVALIDASI |
| q-w-m | qawm | 2:67:4 | TERVALIDASI |
| a-l-h | Allāh | 2:67:6, 16; 2:70:16 | **DRAF** |
| ʾ-m-r | amara | 2:67:7; 2:68:23 | TERVALIDASI |
| dh-b-ḥ | dhabaḥa | 2:67:9 | TERVALIDASI |
| b-q-r | baqarah | 2:67:10; 2:68:13; 2:69:13; 2:70:10 | TERVALIDASI |
| ʾ-kh-dh | ittakhadha (bentuk VIII) | 2:67:12 | TERVALIDASI |
| h-z-ʾ | huzū' | 2:67:13 | TERVALIDASI |
| ʿ-w-dh | ʿādha | 2:67:15 | TERVALIDASI |
| k-w-n | kāna | 2:67:18 | TERVALIDASI |
| j-h-l | jāhil (ism fāʿil) | 2:67:20 | TERVALIDASI |
| d-ʿ-w | daʿā | 2:68:2; 2:69:2; 2:70:2 | TERVALIDASI |
| r-b-b | rabb | 2:68:4; 2:69:4; 2:70:4 | TERVALIDASI |
| f-r-ḍ | fāriḍ (ism fāʿil) | 2:68:15 | TERVALIDASI |
| b-k-r | bikr | 2:68:17 | TERVALIDASI |
| ʿ-w-n | ʿawān | 2:68:18 | TERVALIDASI |
| f-ʿ-l | faʿala | 2:68:21 | TERVALIDASI |
| l-w-n | lawn | 2:69:8, 16 | TERVALIDASI |
| ṣ-f-r | ṣafrā' | 2:69:14 | TERVALIDASI |
| f-q-ʿ | fāqiʿ (ism fāʿil) | 2:69:15 | TERVALIDASI |
| s-r-r | sarra | 2:69:17 | TERVALIDASI |
| n-ẓ-r | nāẓir (ism fāʿil) | 2:69:18 | TERVALIDASI |
| sh-b-h | tashābaha (bentuk VI) | 2:70:11 | TERVALIDASI |
| sh-y-ʾ | shā'a | 2:70:15 | TERVALIDASI |
| h-d-y | ihtadā (bentuk VIII) | 2:70:17 | TERVALIDASI |

**DRAF akar (1 akar, warisan — bukan baru):**

1. **a-l-h — *Allāh* (2:67:6, 2:67:16, 2:70:16): DRAF karena akar
   diperdebatkan** (standar §3, warisan dari dossier Al-Fatihah/2:1–5).
   Halaman morfologi QAC untuk ketiga lokus menyatakan akar *ʾ-l-h*
   (hamza-lām-hā) — diverifikasi langsung sesi ini — tetapi asal-usul kata
   *Allāh* diperselisihkan. Karena perdebatan menyangkut akar itu sendiri,
   status DRAF wajib.

**DRAF-lokus (3 lokus, akar tetap TERVALIDASI — lihat M-02):** 2:69:8
(*lawnuhā*, l-w-n), 2:69:11 (*yaqūlu*, q-w-l), 2:69:13 (*baqaratun*,
b-q-r). Halaman morfologi ketiganya mengembalikan 429 dan tidak dibuka
ulang; akar masing-masing terverifikasi pada lokus lain dalam rentang ini.

**Token fungsi — tanpa akar (30 token, bukan DRAF):** 2:66 (2): *limā,
wamā*; 2:67 (5): *wa-idh, inna, an* ×2, *mina*; 2:68 (10): *lanā* ×2,
*mā* (istifhām), *hiya, innahū, innahā, lā, walā, żālika, mā* (mawṣūl);
2:69 (5): *lanā* ×2, *mā* (istifhām), *innahū, innahā*; 2:70 (8):
*lanā* ×2, *mā* (istifhām), *hiya, inna, ʿalaynā, wa-innā, in*.
**Nama diri — tanpa akar (1 token, bukan DRAF):** *Mūsā* (2:67:3).
Kontrol: 56 + 30 + 1 = 87 ✓; per ayat: 2:66: 7 + 2 + 0 = 9 ✓; 2:67:
14 + 5 + 1 = 20 ✓; 2:68: 13 + 10 + 0 = 23 ✓; 2:69: 13 + 5 + 0 = 18 ✓;
2:70: 9 + 8 + 0 = 17 ✓.

### §4.8 — Catatan morfologi dan iʿrab yang memengaruhi makna

- **Bentuk kata:** bentuk II — *yubayyin* ×3 (2:68:5, 2:69:5, 2:70:5),
  ketiganya majzūm sebagai **jawāb al-ṭalab** sesudah perintah *udʿu*;
  bentuk VI — *tasyābaha* (2:70:11, satu-satunya bentuk VI sejauh ini
  dalam pekerjaan Juz 1); bentuk VIII — *tattakhiżunā* (2:67:12),
  *lilmuttaqīna* (2:66:9), *lamuhtadūna* (2:70:17). Selebihnya bentuk I.
  **Tidak ada bentuk III, IV, V, VII, IX, atau X** pada rentang ini.
- **Perintah berulang — poros dialog 2:68–70:** frasa *qālū udʿu lanā
  rabbaka yubayyin lanā mā…* membuka ketiga ayat 2:68, 2:69, dan 2:70
  dengan kata yang hampir identik (hanya ujung pertanyaan yang berubah:
  *hiya* → *lawnuhā* → *hiya*). Perintah *udʿu* (2ms, kepada Musa)
  berulang 3×; perintah jamak penutup *fafʿalū* (2:68:21) hanya sekali,
  menutup rangkaian tanya-jawab pertama. Pola ini sejajar dengan perintah
  mufrad kepada Musa vs perintah jamak kepada kaum pada 2:60–2:61.
- **Tiga muḍāriʿ majzūm penentu makna:** *yubayyin* ×3 — penjelasan
  Allah dijanjikan sebagai balasan atas permohonan *udʿu*. **Dua muḍāriʿ
  manṣūb:** *tażbaḥū* (2:67:9) dan *akūna* (2:67:18), keduanya sesudah
  *an* maṣdariyyah. Selain kelimanya, semua muḍāriʿ pada rentang ini
  marfūʿ (*ya'murukum, yaqūlu* ×2, *tasurru*). **Tidak ada muḍāriʿ
  majzūm sesudah *lā* nāhiyah** pada rentang ini.
- **Pasif yang menyembunyikan pelaku (2:68:23):** *tu'marūna* (ʾ-m-r)
  mabnī li-l-majhūl — siapa yang memerintahkan tidak disebut dalam
  klausa itu; yang ditekankan adalah kewajiban melaksanakan (*fafʿalū mā
  tu'marūn*). Bandingkan *ḍuribat* (2:61:37) pada rentang sebelumnya.
- **Dual — satu-satunya pada rentang ini:** *yadayhā* (2:66:5, y-d-y),
  dual pertama yang tercatat dalam berkas anotasi 2:61–70 (dossier
  2:61–65 mencatat "tidak ada dual"). Bentuk dual di sini idiomatis:
  *bayna yadayhā* = "di hadapan mereka (pada masa itu)", bukan dua
  tangan harfiah. Ḍamīr *-hā* (3fs) merujuk pada (peristiwa) yang
  dijadikan *nakāl* — rujukannya adalah soal tafsir, bukan morfologi.
- ***nakāl* (2:66:2) dan *mawʿiẓah* (2:66:8):** *nakālan* mafʿūl bih
  kedua *jaʿalnāhā* (jaʿala bermafʿūl dua); *mawʿiẓatan* maʿṭūf
  padanya. Keduanya manṣūb nakirah — hukuman itu sendiri berfungsi
  ganda: pencegah bagi yang hadir dan yang datang kemudian, sekaligus
  pelajaran bagi orang bertakwa.
- ***ṣafrā' fāqiʿ lawnuhā* (2:69:14–16):** dua ṣifah berturut bagi
  *baqaratun* — *ṣafrā'* (ṣifat musyabbahah) dan *fāqiʿ* (ism fāʿil
  bentuk I) — lalu *lawnuhā* sebagai fāʿil ism fāʿil *fāqiʿ* ("kuningnya
  sangat / cemerlang warnanya"). Struktur ini yang mendasari glosa
  Kemenag 2019 "kuning tua warnanya" (M-07).
- ***fāriḍ* vs *bikr* vs *ʿawān* (2:68:15–18):** tiga ṣifah marfūʿ bagi
  *baqaratun* — *fāriḍ* ism fāʿil (QAC), *bikr* adjektiva (QAC),
  *ʿawān* ism — dengan *bayna żālika* sebagai penjelas *ʿawān*:
  sapi itu "pertengahan di antara itu (tua dan muda)". *ʿawān* adalah
  satu-satunya kemunculan akar ʿ-w-n dalam Al-Qur'an.
- ***tasyābaha* (2:70:11):** bentuk VI māḍī 3ms dengan makna resiprokal
  ("saling serupa"), fāʿilnya *al-baqaru* — sapi-sapi itu serupa satu
  sama lain sehingga samar bagi mereka. Bentuk VI pertama dalam
  pekerjaan Juz 1.
- **Syarat *in syā'a llāh* (2:70:14–17):** *in* syarṭ, *syā'a* fiʿl
  syarṭ (māḍī 3ms, fāʿil *Allāh*), jawābnya *lamuhtadūna* — lām tawqīd
  + ism fāʿil bentuk VIII jamak sebagai khabar *inna* (*wa-innā …
  lamuhtadūna*). Petunjuk dikaitkan dengan kehendak Allah, bukan
  kepastian dari mereka sendiri.
- **Rangkaian *inna* (2:68:10–13, 2:69:10–13, 2:70:9–11):** *innahū
  yaqūlu innahā baqaratun* berulang identik di 2:68 dan 2:69 — firman
  Allah dikutip berlapis (*qāla … innahū yaqūlu … innahā …*); di 2:70
  polanya berubah menjadi *inna l-baqara tasyābaha* (ism *inna*
  maʿrifah jamak, khabar fiʿlī).
- ***mā* tiga fungsi:** istifhām (2:68:7, 2:69:7, 2:70:7 — *mā hiya /
  mā lawnuhā*, mafʿūl bih *yubayyin*) vs mawṣūl (2:68:22 — *mā
  tu'marūn*, mafʿūl bih *fafʿalū*) vs mawṣūl sesudah *li-* (2:66:3,
  2:66:6 — *limā / wamā*). Ketiganya dibedakan oleh konteks, bukan
  bentuk.
- **Mamnūʿ min aṣ-ṣarf:** *Mūsā* (2:67:3) tanpa tanwīn. Ini memengaruhi
  iʿrab, bukan akar.
- **Ulangan dan gema kosakata dalam Juz 1:** *wa-idh qāla Mūsā
  liqawmihī* (2:67:1–4) mengulang pola pembuka *wa-idh* + māḍī dari
  2:47, 2:51, 2:54, 2:58, 2:60, 2:61, 2:63; *rabbaka* (2:68:4, 2:69:4,
  2:70:4) mengulang *rabbaka* 2:61:11; *k-w-n* muncul sebagai *akūna*
  (2:67:18) — kelanjutan rantai *kāna/kānū/kūnū* dari ayat-ayat
  sebelumnya, kini sebagai muḍāriʿ manṣūb *kāna* nāqiṣah.

### §4.9 — Kemunculan pertama dalam urutan mushaf (menurut konkordansi QAC; DRAF bila dipakai di prototipe)

*nakāl* (n-k-l) 2:66:2; *yad* (y-d-y) 2:66:5; *mawʿiẓah* (w-ʿ-ẓ) 2:66:8;
*baqarah* (b-q-r) 2:67:10; *ʿādha* (ʿ-w-dh) 2:67:15; *jāhil* (j-h-l)
2:67:20; *fāriḍ* (f-r-ḍ) 2:68:15; *bikr* (b-k-r) 2:68:17; *ʿawān*
(ʿ-w-n) 2:68:18 — satu-satunya kemunculan akar ini; *faʿala* (f-ʿ-l)
2:68:21; *lawn* (l-w-n) 2:69:8; *ṣafrā'* (ṣ-f-r) 2:69:14; *fāqiʿ*
(f-q-ʿ) 2:69:15 — satu-satunya kemunculan akar ini; *sarra* (s-r-r)
2:69:17; *nāẓir* (n-ẓ-r) 2:69:18; *tashābaha* (sh-b-h) 2:70:11.

Diperiksa dan **bukan** kemunculan pertama (kemunculan lebih awal):
*qawm* (q-w-m) — 2:54; *amara* (ʾ-m-r) — 2:27; *dhabaḥa* (dh-b-ḥ) —
2:49; *huzū'* (h-z-ʾ) — 2:15; *khalf* (kh-l-f) — 2:30 (*khalīfah*);
*shā'a* (sh-y-ʾ) — 2:20; *ihtadā* (h-d-y) — 2:2 (*hudā*).

## §5 — Perbandingan tafsir (Hamka / Quraish Shihab / Kemenag)

### Sumber yang dibaca pada sesi ini

- **Hamka, *Tafsir Al-Azhar*** (Pustaka Nasional PTE LTD, Singapura).
  2:66 dibaca dari blog Mutiara Zuhud ("Toleransi beragama", reproduksi
  Tafsir Al-Azhar atas QS 2:62–66); 2:67–70 dibaca dari tajdeed.id
  ("Tafsir Surah Al-Baqarah Ayat 67-74: Menyembelih Lembu Betina (1)",
  berlabel sumber Tafsir Al-Azhar). Belum diverifikasi ke edisi cetak;
  nomor jilid/halaman = DRAF (F-01). Reproduksi tajdeed.id mengandung
  galat OCR yang jelas (mis. "ya.,g , rdah", "itrp'un") — jangan jadikan
  teks reproduksi sebagai sumber terjemahan Hamka (F-13).
- **Quraish Shihab, *Tafsir Al-Mishbah* Jilid 1 (Lentera Hati).**
  Teks langsung **dibaca pada sesi ini** dari pemindaian PDF Jilid 1
  (storage.googleapis.com/kitab-laduni-id, "Tafsir Al-Mishbah Jilid 01 -
  Dr. M. Quraish Shihab"): 2:65–66 pada bagian "Kelompok IV ayat 65-66"
  dan 2:67–71 pada bagian "Kelompok IV ayat 67-71". OCR pemindaian
  berantakan pada bagian Arab dan nomor halaman cetak belum dapat
  dipastikan dari berkas ini (F-02). Isi uraian berbahasa Indonesia
  terbaca jelas dan diringkas di bawah ini.
  Jejak sekunder berlabel: terjemahan Quraish Shihab atas 2:66–70
  (surahquran.com, berlabel "Terjemahan – Muhammad Quraish Shihab";
  teks yang sama beredar sebagai "Tafsir Quraish Shihab dkk" di
  dquran.id/sodikin.id dan sebagai "Tafseer Muntakhab – Indonesian" —
  **bukan teks tafsir Al-Mishbah**, hanya terjemahan; F-05). Artikel
  queensha.id mengutip Quraish Shihab tentang kisah sapi ("Banyak
  bertanya bukan tanda kecerdasan bila tujuannya menghindari kewajiban")
  tanpa rujukan halaman — jejak sekunder, DRAF (F-16).
- **Kemenag, *Al-Qur'an dan Tafsirnya* (tahlili).** 2:66–70 dibaca dari
  aplikita.com (berlabel "Sumber: Tafsir Kementerian Agama RI (tafsir
  tahlili)"), disilang-cek dengan surahquran.com ("Tafsir Al-tahlili")
  untuk 2:66, 2:67, 2:69, dan 2:70 (teks identik). Belum diverifikasi
  langsung ke situs resmi quran.kemenag.go.id (F-03).
- **Kemenag, *Tafsir Ringkas/Wajiz*.** Terbaca untuk 2:66 (litequran.net
  dan surahquran.com, "Tafsir Al-wajiz"), 2:67, 2:69, dan 2:70
  (surahquran.com). 2:68 versi ringkas **tidak terbaca pada sesi ini**
  (batas laju 429 pada dua upaya baca; tidak diulang) — jangan diisi
  dari versi tahlili (F-04). Poin yang hanya ada di versi ringkas/wajiz
  dinyatakan terpisah sebagai "Kemenag (ringkas)".
- **Latar di luar ketiga tafsir** (dicatat hanya bila perlu, selalu
  berlabel "latar"): *Tafsir al-Jalalayn* dan *al-Mukhtaṣar fī Tafsīr
  al-Qur'ān* sebagaimana dikutip surahquran.com; Ibnu Katsir, aṭ-Ṭabarī,
  al-Baghawī, al-Ālūsī sebagaimana dikutip langit7.id tentang 2:66;
  Ibnu Ishak, Ibnu Jarir, Ibnu Abbas, Mujahid sebagaimana dikutip Hamka
  dan Al-Mishbah; aṭ-Ṭāhir Ibn 'Āsyūr, Sayyid Quthub, asy-Syihab
  al-Khaffājī/al-Jamal sebagaimana dikutip Al-Mishbah dan Hamka.
- Teks ayat dan terjemahan Kemenag 2019 diverifikasi dari aplikita.com
  dan surahquran.com; verifikasi byte-per-byte terhadap berkas Tanzil
  adalah tugas lapisan teks, bukan berkas ini.

### §5.1 — Makna leksikal kata kunci (dipisah dari identifikasi tafsir)

- **2:66** — *Fa-ja'alnāhā nakālan* (j-'-l; n-k-l): maka Kami jadikan
  dia (peristiwa/hukuman itu) sebagai *nakāl* — hukuman yang mencegah
  dan menjerakan; dari *nukūl* (berpaling dari sesuatu karena takut),
  sejenis balasan berat yang menghalangi pengulangan. *Li-mā bayna
  yadayhā* (y-d-y): bagi (orang-orang) yang ada di hadapannya, yakni
  yang hidup pada masa itu. *Wa mā khalfahā* (kh-l-f): dan (bagi)
  mereka yang ada di belakangnya, yakni generasi yang datang kemudian.
  *Wa maw'iẓatan li-l-muttaqīn* (w-'-ẓ; w-q-y): dan (sebagai)
  pelajaran/nasihat bagi orang-orang yang bertakwa.
- **2:67** — *An tażbaḥū baqaratan* (ż-b-ḥ; b-q-r): agar kamu
  menyembelih seekor sapi — *baqarah* secara bahasa menunjuk jenis
  sapi; lihat §9 butir 2 soal betina vs jenis. *A-tattakhiżunā
  huzuwan* (h-z-ʾ): apakah engkau menjadikan kami (sebagai bahan)
  ejekan/olok-olok — *huzu'* berarti ejekan, permainan, olok-olok.
  *A'ūżu billāh* ('-w-ż): aku berlindung kepada Allah. *An akūna
  min al-jāhilīn* (j-h-l): agar aku tidak menjadi salah seorang dari
  orang-orang yang jahil/bodoh.
- **2:68** — *Lā fāriḍun wa lā bikrun* (f-r-ḍ; b-k-r): tidak tua
  (*fāriḍ*: sapi yang sudah tua/lanjut usia) dan tidak muda
  (*bikr*: sapi muda, belum pernah beranak). *'Awānun bayna żālik*
  ('-w-n): pertengahan di antara keduanya — sapi berumur sedang.
  *Faf'alū mā tu'marūn* (f-'-l; ʾ-m-r): maka kerjakanlah apa yang
  diperintahkan kepadamu.
- **2:69** — *Baqaratun ṣafrā'u fāqi'un lawnuhā* (ṣ-f-r; f-q-'):
  sapi yang kuning (*ṣafrā'*), yang kuning tua/pekat warnanya
  (*fāqi'*: sangat kuning, kuning yang menyala/pekats). *Tasurru
  an-nāẓirīn* (s-r-r; n-ẓ-r): yang menyenangkan orang-orang yang
  memandangnya.
- **2:70** — *Inna al-baqara tasyābaha 'alaynā* (sh-b-h): sesungguhnya
  sapi itu (masih) samar/serupa-serupa bagi kami — *tasyābaha*
  berarti saling menyerupai sehingga sulit dibedakan. *Wa innā in
  syā'a Allāhu la-muhtadūn* (sh-y-ʾ; h-d-y): dan sesungguhnya kami,
  jika Allah menghendaki, niscaya mendapat petunjuk.

### §5.2 — QS 2:66 — Hukuman Sabat dijadikan peringatan

**Hamka** (blog Mutiara Zuhud; reproduksi Tafsir Al-Azhar): "Maka Kami
jadikanlah dianya sebagai suatu teladan bagi mereka yang semasa
dengannya dan bagi yang di belakangnya." Itulah orang-orang yang merasa
bangga karena telah banyak mendapat keuntungan, tetapi tidak insaf bahwa
mereka telah tersisih dari masyarakat manusia yang berbudi; yang mereka
ingat hanya keuntungan sebentar itu saja; budi mereka menjadi kasar;
semua orang yang berakal budi dan memegang agama dengan baik tidak mau
lagi mendekati mereka, sebab perangai orang yang demikian tidak ubahnya
dengan kera dan beruk — kawan sendiri pun kalau dapat dimakannya akan
dimakannya juga; diisinya lehernya banyak-banyak dengan persediaan
makanan walaupun bentuk hidupnya sudah menjemukan dan membencikan
orang. Ini menjadi pengajaran bagi umat yang hidup di zaman mereka dan
bagi umat yang datang di belakang, sebab di mana-mana jika ada orang
yang demikian, tidak ubahnya mereka dengan beruk dan kera, menjemukan
dan menimbulkan muak. "Dan pengajaran bagi orang-orang yang bertakwa"
— karena bagi orang yang bertakwa biarlah sedikit mendapat, asal halal;
asal jangan menghelah-helah agama dengan cerdik beruk. Uraian ini
lanjutan langsung dari pilihan Hamka pada 2:65 (maskh maknawi: hati,
bukan badan, yang dijadikan kera — lihat berkas 2:61–65 §7).

**Quraish Shihab (Al-Mishbah)** — teks langsung, Kelompok IV ayat
65–66: ayat ini merupakan bukti kekuasaan Allah menjatuhkan sanksi atas
mereka, sekaligus lanjutan kecaman tentang kedurhakaan Bani Israil.
Redaksinya sedikit berbeda dari ayat-ayat lalu: ayat-ayat lalu dimulai
dengan *wa iż* (dan ingatlah), sedangkan ayat ini tidak; di sini
digunakan "sesungguhnya telah kamu ketahui". Ṭāhir Ibn 'Āsyūr menilai
penggunaan redaksi ini sebagai salah satu bukti kemukjizatan al-Qur'an:
apa yang diberitakan di sini bukan uraian yang terdapat dalam kitab
Taurat sebagaimana uraian yang dimulai dengan *wa iż*; peristiwa ini
terjadi pada masa Daud, sehingga tidak tercantum dalam kitab-kitab
mereka, tetapi sangat populer dan diketahui oleh para pemuka agama
Yahudi — karena itu Allah menyampaikannya kepada Nabi Muhammad sebagai
mukjizat pemberitaan gaib, sambil mengisyaratkan bahwa pengetahuan
tentang hal ini, walaupun diketahui para pemuka agama Yahudi, tidak
sepopuler kisah-kisah lainnya. Ayat di atas menyatakan: Allah
menjadikan mereka kera sebagai penghalang melakukan pelanggaran yang
serupa bagi orang-orang di masa itu, yang melihat dan mengetahui
peristiwa ini, dan juga bagi mereka yang tidak melihatnya karena tidak
semasa dengan mereka, yakni bagi orang-orang yang datang kemudian,
serta menjadi pelajaran yang amat berguna bagi orang-orang yang
bertakwa. Tentang hari Sabtu: hari yang ditetapkan Allah bagi
orang-orang Yahudi — sesuai usul mereka — sebagai hari ibadah yang
bebas dari aktivitas duniawi; mereka dilarang mengail ikan pada hari
itu, tetapi sebagian melanggar dengan cara licik: mereka tidak mengail,
tetapi membendung ikan dengan menggali kolam sehingga air bersama ikan
masuk ke kolam itu; peristiwa ini — menurut sementara mufassir —
terjadi di salah satu desa kota Aylah yang kini dikenal dengan Teluk
Aqabah; kemudian setelah hari Sabtu berlalu, mereka mengailnya. Perintah
"Jadilah kamu kera yang hina terkutuk" bukan perintah kepada Bani Israil
untuk mereka laksanakan, tetapi perintah *takwīn* (perintah yang
menghasilkan terjadinya sesuatu) — sebagaimana firman-Nya: "Sesungguhnya
perintah-Nya apabila Dia menghendaki sesuatu hanyalah berkata kepadanya,
'Jadilah!', maka terjadilah ia" (Yasin 36:82). Tidak jelas, apakah
bentuk rupa mereka yang diubah menjadi kera atau hati dan pikiran mereka
saja; namun yang jelas, kisah ini dikenal di kalangan mereka — khususnya
para pemuka agama mereka — sebagaimana diisyaratkan kata "sesungguhnya
kalian telah mengetahui". Dalam ayat lain dijelaskan ada di antara mereka
yang dijadikan kera dan babi (al-Ma'idah 5:60). Salah satu yang perlu
digarisbawahi ialah binatang yang ditunjuk Allah itu: kera adalah
satu-satunya binatang yang selalu terlihat auratnya, karena auratnya
memiliki warna yang menonjol dan berbeda dengan seluruh warna kulitnya;
di sisi lain, kera harus dicambuk untuk mengikuti perintah — demikianlah
sementara orang-orang Yahudi yang dikecam al-Qur'an: mereka tidak tunduk
dan taat kecuali setelah dijatuhi sanksi atau diperingatkan dengan
ancaman. Babi adalah binatang yang tidak memiliki sedikit pun rasa
cemburu, sehingga walau betinanya "ditunggangi" babi lain ia tak acuh —
hal ini juga merupakan sifat sebagian orang Yahudi. Apa yang terjadi
terhadap para pembangkang itu merupakan peringatan yang sangat berharga
untuk dihindari oleh mereka yang tidak ditimpa sanksi tersebut, baik yang
hidup ketika itu maupun generasi selanjutnya; hal ini sekaligus merupakan
pelajaran bagi orang-orang bertakwa. Sekali lagi, apakah bentuk jasmani
mereka yang diubah atau bukan, dewasa ini tidaklah terlalu penting untuk
dibuktikan; yang pasti adalah akhlak dan cara berpikir mereka tidak
lurus.

**Kemenag (tahlili):** pada ayat ini Allah menerangkan maksud dari
hukuman yang dijatuhkan kepada Bani Israil, untuk menjadi pelajaran bagi
manusia agar mencegah perbuatan-perbuatan yang melampaui
ketentuan-ketentuan Allah, baik untuk orang yang hidup pada waktu itu
maupun yang hidup sesudahnya sampai hari kiamat. Hukuman itu juga
menjadi pelajaran yang baik bagi orang-orang yang bertakwa; mereka
senantiasa mengambil pelajaran dengan segala macam kejadian dan selalu
menjauhkan diri dari perbuatan-perbuatan yang melampaui batas.

**Kemenag (ringkas):** selanjutnya, untuk menimbulkan efek jera, maka
Kami jadikan yang demikian itu, yaitu hukuman atau kutukan menjadi kera,
sebagai peringatan bagi orang-orang pada masa itu, yaitu orang-orang
Yahudi, dan bagi mereka yang datang kemudian, termasuk juga umat Nabi
Muhammad, serta secara khusus menjadi pelajaran penting dan mesti
diperhatikan bagi orang-orang yang bertakwa. (Poin "termasuk juga umat
Nabi Muhammad" hanya ada di versi ringkas.)

**Pola (2:66):** ketiga mufasir sepakat pada fungsi ganda ayat ini:
*nakāl* sebagai pencegah bagi yang sezaman dan generasi sesudah, dan
*maw'iẓah* bagi orang-orang bertakwa. **Hamka** menekankan perangai:
kera-beruk sebagai watak rakus yang menimbun dan merusak, dan pelajaran
praktisnya — biar sedikit asal halal, jangan menghelah agama dengan
cerdik beruk; ia melanjutkan pilihan maskh maknawi dari 2:65.
**Al-Mishbah** paling luas dan paling berhati-hati: ia menguraikan
kekhususan redaksi ("sesungguhnya telah kamu ketahui", bukan *wa iż*),
tempat kejadian menurut sementara mufassir (desa kota Aylah/Teluk
Aqabah), hakikat perintah sebagai perintah *takwīn*, simbolisme kera
(aurat yang selalu terlihat; harus dicambuk baru taat) dan babi (tanpa
rasa cemburu), dan ia **tidak memutuskan** apakah rupa atau hati yang
diubah — menurutnya hal itu "dewasa ini tidaklah terlalu penting untuk
dibuktikan". **Kemenag (tahlili)** paling ringkas dan paling umum:
pelajaran bagi manusia sampai hari kiamat. **Kemenag (ringkas)**
satu-satunya yang menyebut umat Nabi Muhammad secara eksplisit sebagai
sasaran peringatan itu.

### §5.3 — QS 2:67 — Perintah menyembelih sapi; tuduhan ejekan

**Hamka** (tajdeed.id; reproduksi Tafsir Al-Azhar): setelah menerangkan
beberapa nikmat yang dikurniakan kepada Bani Israil, beberapa pelanggaran
mereka akan janji dengan Tuhan, beberapa kali mereka dihukum karena
pelanggaran janji, dan berapa kali pula Allah memberi kesempatan bagi
mereka untuk hidup memperbaiki diri, sekarang Tuhan mengemukakan lagi
suatu kisah yang terjadi pada mereka, yaitu urusan menyembelih lembu
betina. Asal-usul timbulnya perintah menyembelih lembu betina ialah
karena terjadi suatu pembunuhan gelap, tidak terang siapa pembunuhnya;
maka untuk menghabiskan perselisihan yang bisa menimbulkan huru-hara di
antara satu suku dengan suku yang lain, atau satu kampung dengan kampung
yang lain, Nabi Musa memerintahkan menyembelih seekor lembu betina.
Perintah itu sudah jelas menyembelih lembu betina; kalau mereka tidak
keras kepala, niscaya perintah itu dapat dilaksanakan sebentar itu juga,
sebab lembu betina itu banyak berkeliaran di padang rumput mereka.
Tetapi mereka ingin bertukar fikiran atau memandang enteng juga kepada
pemimpin dan Rasul mereka; perintah itu telah mereka pandang sebagai
mempermain-mainkan mereka saja — mungkin hati mereka yang kesat itu
berkata: kita sekarang tengah mencari penyelesaian pembunuhan,
tahu-tahu lembu betina yang disuruh sembelih. Musa menjawab: "berlindung
aku kepada Allah daripada jadi seorang di antara orang-orang yang
bodoh." Dengan jawaban demikian Musa menjelaskan bahwa dia tidak
memberikan perintah main-main; sebab menjatuhkan perintah hanya untuk
bersenda gurau bukanlah perbuatan orang yang berakal budi, melainkan
perbuatan orang yang bodoh — apatah lagi dia adalah seorang Rasul Allah;
aku berlindung kepada Tuhan daripada perangai demikian.

**Quraish Shihab (Al-Mishbah)** — teks langsung, Kelompok IV ayat
67–71: kisah ini bermula dari terbunuhnya seorang tua kaya yang tidak
jelas siapa pembunuhnya; mereka saling mencurigai bahkan tuduh-menuduh;
akhirnya mereka bermohon kepada Nabi Musa agar berdoa kepada Allah
supaya mereka diberitahu siapa pembunuh sebenarnya. Inilah awal kisah
al-Baqarah yang menjadi nama surah ini. Ayat-ayat berikut menggambarkan
kekerasan hati dan kedangkalan pengetahuan mereka tentang makna
keberagamaan serta bagaimana seharusnya sikap terhadap Allah dan
Nabi-Nya. Bani Israil diperintahkan merenungkan ketika Nabi Musa
menyampaikan kepada leluhur masyarakat Yahudi yang hidup semasa dengan
turunnya ayat-ayat ini bahwa "Sesungguhnya Allah menyuruh kamu
menyembelih seekor sapi" — apa pun sapi itu, jantan atau betina, karena
kata *baqarah* bukan dalam arti sapi betina tetapi menunjuk jenis sapi.
Mereka enggan melaksanakannya dengan berbagai dalih; mereka tidak
percaya walaupun Nabi Musa dengan tegas menyatakan bahwa yang memerintah
adalah Allah; mereka bahkan berkata, "Apakah kamu hendak menjadikan kami
buah ejekan atau bahan olok-olok? Bagaimana kami tidak berkata demikian:
kami bermohon kepadamu untuk berdoa agar Tuhan menjelaskan siapa
pembunuh sebenarnya, lalu engkau menyuruh kami menyembelih seekor sapi."
Demikian lebih kurang tanya mereka yang mengandung keraguan terhadap
kekuasaan Allah serta kenabian Musa. Musa sang Nabi mulia itu menjawab,
"Aku berlindung kepada Allah agar tidak menjadi salah seorang dari
orang-orang yang jahil." Maksudnya, tiada yang menjadikan orang lain
buah ejekan dan bahan olok-olok kecuali orang jahil, apalagi ini
berkaitan dengan nyawa manusia dan atas nama Allah pula. Bisa jadi,
alasan Allah memilih sapi untuk menjadi alat menjawab pertanyaan mereka
ialah dalam rangka menghilangkan bekas-bekas penghormatan mereka kepada
sapi, yang suatu ketika pernah mereka sembah (baca ayat 51), dan dalam
rangka menunjukkan kekuasaan Allah membangkitkan yang mati melalui
sesuatu yang mati, serta membuktikan betapa luas pengetahuan-Nya.
Sebenarnya jawaban Nabi Musa itu telah cukup; apalagi di celah-celah
jawaban beliau ada semacam sindiran bahwa bisa jadi merekalah
orang-orang yang jahil, karena menduga Nabi mereka berolok-olok atau
Allah berbuat tanpa alasan.

**Kemenag (tahlili):** ketika Nabi Musa memerintahkan Bani Israil untuk
menyembelih sapi, mereka berkata kepada Nabi Musa, "Apakah kamu
mempermainkan kami? Kami bertanya kepadamu tentang perkara pembunuhan,
lalu kamu menyuruh kami menyembelih seekor sapi. Ini ganjil sekali dan
jauh daripada yang kami maksudkan." Seharusnya Bani Israil menjalankan
perintah Nabi Musa itu dan menyambutnya dengan patuh dan taat, kemudian
mereka menunggu apa yang akan terjadi sesudah itu, tetapi mereka berbuat
sebaliknya. Perkataan mereka itu sebagai bukti bahwa mereka sangat kasar
tabiatnya dan tidak mengakui kekuasaan Allah. Nabi Musa menjawab, "Saya
berlindung kepada Allah dari memperolok-olokkan manusia karena perbuatan
itu termasuk perbuatan orang jahil, lebih-lebih bagi seorang rasul yang
akan menyampaikan risalah dan hukum-hukum Allah kepada manusia."

**Kemenag (ringkas):** pada ayat-ayat yang lalu dijelaskan tentang
keingkaran Bani Israil terhadap perintah Allah, sedang pada ayat-ayat
berikut diterangkan keingkaran mereka terhadap perintah Nabi Musa. Dan
ingatlah ketika Musa berkata kepada kaumnya yang meminta agar ia memohon
pada Tuhan agar memberi solusi dari masalah pembunuhan di kalangan
mereka, "Allah memerintahkan kamu agar menyembelih seekor sapi betina,"
yang dimaksudkan agar mereka menghapus sisa syirik karena pernah
menyembah anak sapi dan siap kembali pada akidah yang benar. Perintah
ini dinilai sebagai bentuk ketidakseriusan Musa, karena itu mereka
bertanya, "Apakah engkau akan menjadikan kami sebagai ejekan?"
Pertanyaan ini sungguh tidak pada tempatnya, karena mereka tahu sifat
Musa yang tidak pernah main-main. Dengan sikap prihatin, Musa menjawab,
"Aku berlindung kepada Allah agar tidak termasuk orang-orang yang bodoh
yang sering menjadikan ajaran agama sebagai permainan." (Poin "menghapus
sisa syirik karena pernah menyembah anak sapi" dan "Musa tidak pernah
main-main" hanya ada di versi ringkas.)

**Pola (2:67):** ketiga mufasir sepakat pada latar (pembunuhan misterius
yang tidak diketahui pelakunya) dan pada inti tuduhan (perintah itu
dipandang ejekan karena tidak nyambung dengan pertanyaan tentang
pembunuh) serta pada jawaban Musa (ejekan adalah perbuatan orang jahil,
apalagi bagi seorang rasul, apalagi atas nama Allah dan menyangkut nyawa
manusia). **Hamka** menekankan kemudahan perintah yang dipersulit oleh
keras kepala: lembu betina banyak berkeliaran, perintah dapat dilaksanakan
seketika. **Al-Mishbah** satu-satunya yang membahas makna *baqarah*
sebagai jenis sapi (bukan mesti betina) dan yang menguraikan hikmah
pemilihan sapi secara ganda — menghapus bekas penghormatan kepada sapi
yang pernah disembah, dan menunjukkan kuasa Allah menghidupkan yang
mati melalui yang mati; ia juga satu-satunya yang membaca sindiran dalam
jawaban Musa (bisa jadi merekalah yang jahil). **Kemenag (tahlili)**
menekankan kasar tabiat dan tidak mengakui kekuasaan Allah, serta
seharusnya mereka patuh dulu lalu menunggu apa yang terjadi.
**Kemenag (ringkas)** satu-satunya yang menyebut tujuan perintah itu
sebagai penghapusan sisa syirik anak sapi.

### §5.4 — QS 2:68 — Sapi yang tidak tua dan tidak muda; laksanakanlah

**Hamka** (tajdeed.id; reproduksi Tafsir Al-Azhar): "Mereka berkata:
Serukanlah untuk kami kepada Tuhan engkau, supaya diterangkan-Nya,
bagaimana lembu itu?" Lembu betina banyak berkeliaran di padang rumput;
kami mau jelas yang bagaimana macamnya lembu itu; menjatuhkan perintah
hendaklah yang terang; cobalah tanyakan kembali kepada Tuhanmu itu,
lembu betina yang macam mana dikehendaki. "Berkata dia: Sesungguhnya,
Dia bersabda, bahwa dia hendaklah lembu betina yang belum tua benar dan
tidak sangat muda, pertengahanlah di antara itu; maka kerjakanlah apa
yang diperintahkan kepadamu itu." Kesombongan mereka dan cara mereka
bertanya sebenarnya telah mempersulit mereka sendiri. Dengan jawaban Nabi
Musa yang demikian — menyuruh mencari lembu betina yang belum tua tetapi
tidak pula muda lagi, supaya dicari yang pertengahan di antara tua dan
muda — mereka telah mempersulit diri. Tadinya jika mereka tangkap saja
sembarang lembu betina, entah muda entah tua, perintah itu telah
terlaksana dengan baik; tetapi dengan perintah yang sekarang ini, mereka
sudah mesti menyaring benar terlebih dahulu dan menaksir umur lembu-lembu
betina yang hendak disembelih itu. Nabi Musa memerintahkan lekas-lekaslah
laksanakan perintah itu, dengan maksud supaya mereka jangan bertanya
lagi. Tetapi mereka tidak mau mengerti; mereka masih bertanya juga.

**Quraish Shihab (Al-Mishbah)** — teks langsung: pertama, ketika mereka
bertanya, "Sapi apakah itu?" Nabi Musa menjawab bahwa "Sesungguhnya
(demikian Nabi Musa menguatkan kalimatnya) Dia berfirman" — Nabi Musa
menegaskan bahwa ini adalah firman Allah, bukan ucapan berdasar kemauan
atau pendapatnya — bahwa sapi itu ialah sapi yang tidak tua dan tidak
pula muda, pertengahan antara itu. Perintah Allah seharusnya diterima
dan langsung dilaksanakan. Tetapi mereka masih belum beranjak
mengerjakannya walau penjelasan itu sudah cukup. Bahkan diisyaratkannya
agar tidak perlu lagi ada pertanyaan berikut dengan menyatakan, "maka
kerjakanlah apa yang diperintahkan kepada kamu." Ini sebagai kelonggaran
buat mereka, karena semakin banyak pertanyaan yang diajukan semakin
banyak pula jawaban yang memberi ciri dan syarat — dan ini pada
gilirannya semakin mempersulit.

**Kemenag (tahlili):** Bani Israil berkata lagi kepada Nabi Musa,
"Tanyakanlah kepada Tuhanmu agar diterangkan kepada kami tanda-tanda
sapi yang dimaksudkan itu." Nabi Musa menjawab, "Sapi yang harus
disembelih itu bukan yang tua dan bukan pula yang muda, tetapi yang
sedang umurnya. Turutilah perintah itu dan laksanakanlah segera." Mereka
disuruh segera menaati perintah itu dan dilarang berkeras kepala.
Sebenarnya mereka dapat melaksanakan penyembelihan sapi itu dengan
keterangan yang sudah diberikan, tetapi mereka membandel dan terus
melanjutkan dan memperbanyak pertanyaan.

**Kemenag (ringkas):** **tidak terbaca pada sesi ini** (F-04) — tidak
diisi dari versi tahlili.

**Pola (2:68):** ketiga mufasir yang terbaca sepakat: *'awān* ialah
pertengahan antara tua dan muda, dan perintah penutupnya ialah
laksanakan segera tanpa bertanya lagi. **Hamka** dan **Al-Mishbah**
sama-sama menekankan mekanisme mempersulit diri sendiri: tadinya
sembarang sapi sudah cukup; setiap pertanyaan baru menambah ciri dan
syarat. **Al-Mishbah** menekankan otoritas jawaban — Musa menguatkan
kalimatnya dengan "Sesungguhnya Dia berfirman", bukan pendapatnya
sendiri — dan membaca "maka kerjakanlah apa yang diperintahkan" sebagai
kelonggaran sekaligus isyarat agar tidak ada pertanyaan berikut.
**Kemenag (tahlili)** menekankan larangan berkeras kepala dan bahwa
mereka sebenarnya sudah dapat melaksanakan dengan keterangan yang ada.
**Kemenag (ringkas):** KOSONG/DRAF pada sesi ini.

### §5.5 — QS 2:69 — Sapi kuning tua yang menyenangkan yang memandang

**Hamka** (tajdeed.id; reproduksi Tafsir Al-Azhar): "Mereka berkata:
Serulah untuk kami kepada Tuhan engkau, supaya Dia tanyakan kepada kami:
bagaimana warnanya?" Sekarang warnanya pula yang mereka tanyakan kepada
beliau; padahal kalau tidak mereka tanyakan warna, sembarang warna pun
jadi. "Berkata dia: Sesungguhnya Dia bersabda, bahwa dianya ialah seekor
lembu betina yang kuning, berkilat warnanya, menyenangkan mereka yang
melihat." Jawaban Nabi Musa ini mempergandakan kesulitan mereka. Tadi
sudah diperintahkan agar segera perintah itu dilaksanakan; tetapi karena
ingin hendak menunjukkan bahwa mereka orang ahli bertanya semua,
sekarang mereka minta penjelasan warnanya. Dan telah dijawab oleh Nabi
Musa: hendaklah kuningnya bukan sembarang kuning, hendaklah kuning
kilau-kemilau senang mata memandangnya. Belum juga mereka insaf rupanya
bahwa mencari lembu betina yang demikian warnanya, demikian pula
umurnya, bukanlah perkara yang mudah lagi; sedang urusan pembunuhan
belum lagi diselesaikan. Dan itu pun belum juga memuaskan mereka; mereka
masih juga bertanya.

**Quraish Shihab (Al-Mishbah)** — teks langsung: pertanyaan baru mereka
tetap muncul, yakni "Mohonkanlah kepada Tuhanmu agar Dia menerangkan
kepada kami apa warnanya." Sekali lagi Nabi Musa menjawab: "Sesungguhnya
Allah berfirman bahwa sapi itu adalah sapi kuning, yang kuning tua warna
kuningnya. Maksudnya adalah warna yang lahir dari campuran antara hitam
dan putih, lagi menyenangkan orang-orang yang memandangnya." Konon ia
mengkilap bagaikan emas saat terkena sinar matahari.

**Kemenag (tahlili):** sesudah menanyakan umur sapi itu, mereka berkata,
"Terangkanlah kepada kami, bagaimana warna sapi itu." Mereka diberi
jawaban yang cukup jelas yang dapat membedakan sapi yang dimaksud. Musa
mengatakan bahwa warna sapi itu kuning tua dan menyenangkan orang yang
melihatnya. Tetapi mereka tidak puas dengan jawaban tersebut; mereka
terus bertanya dan menambah pertanyaan yang mempersulit diri mereka
sendiri.

**Kemenag (ringkas):** setelah dijawab, mereka mengajukan pertanyaan lain
yang berkaitan dengan warna sapi dengan berkata, "Mohonkanlah kepada
Tuhanmu untuk kami agar Dia menjelaskan kepada kami apa warnanya."
Dengan gemas dia, Musa, menjawab, "Dia berfirman bahwa sapi itu adalah
sapi betina yang kuning tua warnanya — padahal warna ini sangat sulit
ditemukan — dan sapi itu mesti yang menyenangkan orang-orang yang
memandangnya." Penjelasan ini sebenarnya semakin menyulitkan mereka,
tetapi mereka belum juga puas dengan keterangan tersebut, dan masih
mengajukan pertanyaan lain, seperti yang diungkap pada ayat berikutnya.
(Poin "dengan gemas" dan "warna ini sangat sulit ditemukan" hanya ada di
versi ringkas.)

**Pola (2:69):** ketiga mufasir sepakat: *ṣafrā' fāqi'* ialah kuning tua
yang menyenangkan orang yang memandang, dan jawaban itu justru
mempersulit mereka karena mereka terus bertanya. **Al-Mishbah**
satu-satunya yang menjelaskan *fāqi'* secara rinci — warna yang lahir
dari campuran antara hitam dan putih, mengkilap bagaikan emas saat
terkena sinar matahari (lihat §9 butir 5). **Kemenag (ringkas)**
satu-satunya yang mencatat nada Musa ("dengan gemas") dan kesulitan
praktis menemukan warna itu. **Hamka** menekankan jawaban itu
mempergandakan kesulitan dan bahwa urusan pembunuhan masih belum
diselesaikan sementara mereka sibuk bertanya. **Kemenag (tahlili)**
paling ringkas: jawaban sudah cukup jelas untuk membedakan sapi yang
dimaksud, tetapi mereka tidak puas.

### §5.6 — QS 2:70 — Sapi itu masih samar; insya Allah kami mendapat petunjuk

**Hamka** (tajdeed.id; reproduksi Tafsir Al-Azhar): "Mereka berkata:
serulah untuk kami kepada Tuhan engkau, supaya Dia jelaskan (lagi)
kepada kami, karena sesungguhnya lembu-lembu itu serupa-serupa atas
kami." Lembu itu banyak; lantaran banyaknya kami jadi ragu. "Dan
sesungguhnya kami, insya Allah, akan dapat petunjuk" — mudah-mudahan
kami kelak diberi petunjuk Allah mencarinya, sehingga dapat yang kita
cari itu.

**Quraish Shihab (Al-Mishbah)** — teks langsung: "Apakah mereka telah
puas? Belum! Mereka berkata, 'Mohonkanlah kepada Tuhanmu untuk kami
agar Dia menerangkan kepada kami apa adanya bagaimana hakikat sapi
itu.' Entah apa maksud mereka dengan pertanyaan tentang hakikat sapi
itu. Agaknya, jawaban-jawaban yang demikian jelas dan kemudahan yang
dianugerahkan kepada mereka belum juga memuaskan. Walaupun ketika
mengajukan pertanyaan ini mereka juga telah mulai sadar bahwa pertanyaan
mereka telah banyak dan membosankan. Karena itu, pertanyaan mereka kali
ini disertai dengan alasan dan harapan dan dengan redaksi yang dihiasi
dengan aneka penguatan: 'Sesungguhnya sapi itu masih samar bagi kami dan
sesungguhnya kami insya Allah akan mendapat petunjuk untuk memperoleh
sapi itu dan melaksanakan perintah ini.' Benar, bahwa pertanyaan telah
terlalu banyak. Dengan jawaban berikut, Allah memberi pelajaran kepada
mereka dan umat Islam agar jangan bertanya yang tidak pada tempatnya.
'Allah bukan lupa bila diam atau tidak menjelaskan, tetapi itu adalah
rahmat dan kemudahan.' Demikian Nabi saw. bersabda. Pertanyaan yang
bukan pada tempatnya bisa mengundang jawaban yang memberatkan hati atau
menyulitkan dalam pelaksanaannya."

**Kemenag (tahlili):** pada ayat ini mereka menanyakan lagi tentang apa
yang telah mereka tanyakan sebelumnya, "Sapi apakah itu, karena sapi itu
masih samar bagi kami." Semua itu sebenarnya sudah diterangkan. Tetapi
mereka merasa belum sempurna penjelasan yang telah diberikan, bahkan bagi
mereka masih samar-samar karena ciri-ciri sapi itu hampir serupa sehingga
tidak dapat menemukan mana yang akan disembelih. Dengan pertanyaan yang
terakhir, mereka mengharapkan mendapat petunjuk tentang sapi yang
dibutuhkan atau petunjuk kepada hikmah dan rahasia perintah penyembelihan
sapi itu.

**Kemenag (ringkas):** ketidakpuasan mereka atas jawaban Nabi Musa
diungkapkan dengan berkata, "Mohonkanlah kepada Tuhanmu untuk kami
keterangan lebih lengkap agar Dia menjelaskan kepada kami secara lebih
detail tentang keadaan sapi betina itu." Yang sedemikian ini karena
sesungguhnya sapi itu masih juga belum begitu jelas bagi kami, dan jika
Allah menghendaki dan berkenan memberikan keterangan selengkapnya,
niscaya kami mendapat petunjuk tentang sapi itu, sehingga kami dapat
menemukannya dan melaksanakan perintah dengan tepat seperti yang
dijelaskan.

**Pola (2:70):** **Hamka** paling ringkas: banyaknya lembu membuat
mereka ragu, dan *insya Allah* dibaca sebagai harapan akan diberi
petunjuk Allah dalam mencarinya. **Al-Mishbah** paling luas: ia membaca
pertanyaan keempat ini sebagai tanda mereka mulai sadar bahwa
pertanyaan mereka telah banyak dan membosankan — karena itu pertanyaan
ini disertai alasan, harapan, dan aneka penguatan (*inna*, *insya
Allah*); lalu ia menarik kaidah umum bagi umat Islam — jangan bertanya
yang bukan pada tempatnya, karena diamnya Allah bukan lupa melainkan
rahmat dan kemudahan, dan pertanyaan yang bukan pada tempatnya bisa
mengundang jawaban yang memberatkan (dengan hadis Nabi yang dikutipnya).
**Kemenag (tahlili)** menekankan alasan kesamaran itu — ciri-ciri sapi
hampir serupa sehingga sulit menemukan mana yang akan disembelih — dan
membaca pertanyaan terakhir sebagai harapan petunjuk kepada hikmah dan
rahasia perintah penyembelihan. **Kemenag (ringkas)** menekankan
ketidakpuasan dan harapan agar Allah berkenan memberi keterangan
selengkapnya supaya perintah dapat dilaksanakan dengan tepat.

### §5.7 — Pola umum kelima ayat dan perbedaan penekanan ketiga mufasir

**Pola umum 2:66–70.** Ayat 2:66 menutup rangkaian Sabat (2:65–66):
hukuman dijadikan *nakāl* bagi sezaman dan generasi sesudah serta
*maw'iẓah* bagi orang bertakwa. Ayat 2:67–70 membuka rangkaian baru,
kisah sapi betina, yang menjadi nama surah ini: satu perintah yang
sederhana (sembelihlah seekor sapi) berubah menjadi rumit karena empat
tahap pertanyaan — ejekan (2:67), umur (2:68), warna (2:69), hakikat
(2:70) — dan setiap jawaban menambah syarat sehingga sapi yang dicari
semakin sulit ditemukan. Ketiga mufasir sepakat pada pola itu: mereka
mempersulit diri mereka sendiri dengan pertanyaan-pertanyaan yang tidak
pada tempatnya, dan perintah itu sebenarnya sudah cukup jelas sejak
awal.

**Perbedaan penekanan ketiga mufasir.**

- **Hamka — jiwa, kesombongan, dan kemudahan yang dipersulit.**
  Paling retoris dan paling menekankan watak: pada 2:66 ia membaca
  hukuman Sabat sebagai cermin perangai rakus (kera-beruk yang menimbun
  dan merusak) dan pelajaran praktis — biar sedikit asal halal; pada
  2:67–70 ia menekankan keras kepala dan kesombongan cara bertanya,
  bahwa perintah itu dapat dilaksanakan seketika karena lembu banyak
  berkeliaran, tetapi setiap pertanyaan mempergandakan kesulitan. Ciri
  khasnya: ia menolak membawakan kisah-kisah tambahan tentang pencarian
  sapi (mis. harga sapi seberat emas sepuluh kulit lembu) karena tidak
  berdasar hadis yang sahih, dengan mengutip Imam asy-Syaukani dalam
  *Fathul Qadir* — "Hal ini telah diriwayatkan dengan kisah macam-macam,
  yang tidak ada hubungannya dengan pokok, dan tidak banyak faedahnya"
  (lihat §9 butir 7).
- **Quraish Shihab — pilihan kata, munāsabah, dan kehati-hatian.**
  Pada rentang ini teks langsungnya tersedia, sehingga kekhasannya
  tampak penuh: kekhususan redaksi ayat 2:66 (*la-qad 'alimtum*, bukan
  *wa iż* — menurut Ibn 'Āsyūr bukti kemukjizatan); perintah *takwīn*
  dan simbolisme kera dan babi; *baqarah* sebagai jenis sapi, bukan
  mesti betina; *fāqi'* sebagai campuran hitam-putih yang mengkilap
  seperti emas; dan kaidah umum tentang bertanya (2:70) — diamnya Allah
  adalah rahmat, pertanyaan yang bukan pada tempatnya mengundang jawaban
  yang memberatkan. Ia juga paling hati-hati: soal hakikat maskh ia
  **tidak memutuskan** (rupa atau hati), dan soal "hakikat sapi" ia
  menyatakan "entah apa maksud mereka" — kehati-hatian yang dicatat
  sebagai sikap, bukan kekosongan.
- **Kemenag (tahlili) — sistematis, faktual, dan ringkas.**
  Ia paling menekankan sebab-akibat yang lugas: maksud hukuman sebagai
  pelajaran sampai hari kiamat (2:66); kasar tabiat dan tidak mengakui
  kekuasaan Allah sebagai akar tuduhan ejekan (2:67); larangan berkeras
  kepala dan bahwa mereka sebenarnya sudah dapat melaksanakan (2:68);
  jawaban yang cukup jelas tetapi mereka tidak puas (2:69); kesamaran
  karena ciri-ciri hampir serupa dan harapan petunjuk kepada hikmah
  perintah (2:70). **Kemenag (ringkas)** menambahkan nada dan rincian
  yang hanya ada di versi ringkas: umat Nabi Muhammad termasuk sasaran
  peringatan 2:66; tujuan perintah sapi sebagai penghapusan sisa syirik
  anak sapi dan sifat Musa yang tidak pernah main-main (2:67); Musa
  menjawab "dengan gemas" dan warna kuning tua "sangat sulit ditemukan"
  (2:69).

### §5.8 — Topik sensitif: pluralitas pendapat berlabel sumber

**1. Makna *nakāl* dan siapa yang dijadikan peringatan (2:66).**
- *Makna bahasa:* *nakāl* — hukuman yang mencegah dan menjerakan,
  dari *nukūl* (berpaling karena takut); Hamka menerjemahkannya
  "teladan"; Kemenag 2019 "peringatan".
- *Hamka:* dijadikan teladan bagi mereka yang semasa dengannya dan
  bagi yang di belakangnya — pengajaran bagi umat sezaman dan generasi
  sesudah, sebab di mana-mana orang berwatak demikian sama dengan beruk
  dan kera.
- *Al-Mishbah:* dijadikan penghalang melakukan pelanggaran serupa bagi
  orang-orang di masa itu yang melihat dan mengetahui peristiwa ini,
  dan bagi mereka yang tidak melihatnya karena tidak semasa — generasi
  yang datang kemudian — serta pelajaran bagi orang-orang bertakwa.
- *Kemenag (tahlili):* pelajaran bagi manusia agar mencegah perbuatan
  melampaui ketentuan Allah, baik yang hidup pada waktu itu maupun yang
  hidup sesudahnya sampai hari kiamat. *Kemenag (ringkas):* termasuk
  juga umat Nabi Muhammad.
- *Latar (bukan ketiga tafsir):* rujukan dhamir *-hā* pada
  *fa-ja'alnāhā* diperselisihkan — kera, ikan, azab, atau desa beserta
  penduduknya (Ibnu Katsir menilai yang paling sahih ialah desa beserta
  penduduknya; aṭ-Ṭabarī mencatat dua riwayat dari Ibnu Abbas: maskh
  dan ikan; al-Baghawī: maskh; al-Ālūsī: perubahan kondisi, azab, atau
  tanda kekuasaan). Jangan diputuskan satu (F-06).

**2. Mengapa perintah menyembelih sapi, dan apakah *baqarah* berarti
betina (2:67).**
- *Hamka:* untuk menghabiskan perselisihan akibat pembunuhan gelap yang
  bisa menimbulkan huru-hara antar suku/kampung.
- *Al-Mishbah:* alasan Allah memilih sapi bisa jadi untuk menghilangkan
  bekas-bekas penghormatan mereka kepada sapi yang pernah mereka sembah
  (ayat 51), dan untuk menunjukkan kekuasaan Allah membangkitkan yang
  mati melalui sesuatu yang mati serta membuktikan luas pengetahuan-Nya.
  Kata *baqarah* bukan dalam arti sapi betina tetapi menunjuk jenis
  sapi — jantan atau betina.
- *Kemenag (ringkas):* agar mereka menghapus sisa syirik karena pernah
  menyembah anak sapi dan siap kembali pada akidah yang benar.
  *Kemenag (tahlili):* tidak membahas hikmah pemilihan sapi; ia
  menekankan seharusnya mereka patuh dulu lalu menunggu apa yang
  terjadi.
- *Terjemahan:* Kemenag 2019 "seekor sapi" (netral); Hamka "seekor
  lembu betina"; terjemahan Quraish Shihab "seekor sapi". Jangan
  diputuskan satu (F-08).

**3. Makna *huzu'* (ejekan) dan jawaban Musa tentang kebodohan (2:67).**
- *Hamka:* perintah main-main bukan perbuatan orang berakal budi
  melainkan orang bodoh, apalagi seorang Rasul Allah.
- *Al-Mishbah:* tiada yang menjadikan orang lain buah ejekan kecuali
  orang jahil, apalagi berkaitan dengan nyawa manusia dan atas nama
  Allah; ada sindiran bahwa bisa jadi merekalah yang jahil karena
  menduga Nabi berolok-olok atau Allah berbuat tanpa alasan.
- *Kemenag (tahlili):* Musa berlindung kepada Allah dari
  memperolok-olok manusia karena perbuatan orang jahil, lebih-lebih bagi
  seorang rasul. *Kemenag (ringkas):* orang bodoh yang menjadikan ajaran
  agama sebagai permainan; pertanyaan itu tidak pada tempatnya karena
  mereka tahu Musa tidak pernah main-main.
- Ketiganya sepakat ejekan = perbuatan jahil; perbedaan hanya pada
  penekanan (sindiran Al-Mishbah; akal budi Hamka; kerasulan Kemenag).

**4. Makna *'awān* (2:68) — pertengahan, tidak tua tidak muda.**
- *Hamka:* belum tua benar dan tidak sangat muda, pertengahan di antara
  itu; perintah lekas laksanakan supaya jangan bertanya lagi.
- *Al-Mishbah:* tidak tua dan tidak pula muda, pertengahan antara itu;
  "maka kerjakanlah apa yang diperintahkan" adalah kelonggaran dan
  isyarat agar tidak ada pertanyaan berikut.
- *Kemenag (tahlili):* bukan tua dan bukan muda, tetapi sedang umurnya;
  turutilah perintah dan laksanakan segera; dilarang berkeras kepala.
- Ketiganya sepakat pada makna pertengahan dan perintah segera
  melaksanakan; perbedaan hanya pada penekanan mekanisme mempersulit
  diri (Hamka dan Al-Mishbah) vs larangan berkeras kepala (Kemenag).

**5. Makna *ṣafrā' fāqi'* (2:69) — kuning tua.**
- *Hamka:* kuning, berkilat warnanya, menyenangkan mereka yang melihat;
  kuningnya bukan sembarang kuning, hendaklah kuning kilau-kemilau
  senang mata memandangnya.
- *Al-Mishbah:* kuning, yang kuning tua warna kuningnya; maksudnya
  warna yang lahir dari campuran antara hitam dan putih, lagi
  menyenangkan orang-orang yang memandangnya; konon mengkilap bagaikan
  emas saat terkena sinar matahari.
- *Kemenag (tahlili):* kuning tua dan menyenangkan orang yang
  melihatnya. *Kemenag (ringkas):* kuning tua — padahal warna ini sangat
  sulit ditemukan.
- *Latar:* *Tafsir al-Jalalayn* — kuning, yakni kuning tua warnanya,
  maksudnya kuning pekat, menarik hati karena keelokannya. Jangan
  diputuskan satu penjelasan *fāqi'* (F-09).

**6. Makna *tasyābaha* (samar) dan ucapan *insya Allah* sebagai adab
(2:70).**
- *Hamka:* lembu itu banyak, lantaran banyaknya kami jadi ragu;
  *insya Allah* dibaca sebagai harapan akan diberi petunjuk Allah dalam
  mencarinya.
- *Al-Mishbah:* pertanyaan tentang "hakikat sapi" diajukan setelah
  mereka mulai sadar pertanyaan mereka telah banyak dan membosankan —
  karena itu disertai alasan, harapan, dan aneka penguatan (*inna*,
  *insya Allah*); lalu kaidah umum: jangan bertanya yang bukan pada
  tempatnya; diamnya Allah bukan lupa melainkan rahmat dan kemudahan;
  pertanyaan yang bukan pada tempatnya bisa mengundang jawaban yang
  memberatkan.
- *Kemenag (tahlili):* ciri-ciri sapi hampir serupa sehingga tidak dapat
  menemukan mana yang akan disembelih; pertanyaan terakhir mengharapkan
  petunjuk tentang sapi yang dibutuhkan atau petunjuk kepada hikmah dan
  rahasia perintah penyembelihan.
- *Kemenag (ringkas):* jika Allah menghendaki dan berkenan memberi
  keterangan selengkapnya, niscaya kami mendapat petunjuk sehingga dapat
  menemukan sapi itu dan melaksanakan perintah dengan tepat.
- *Latar:* *Tafsir al-Jalalayn* mengutip hadis bahwa sekiranya mereka
  tidak mengucapkan *insya Allah*, tidaklah akan dijelaskan kepada
  mereka untuk selama-lamanya — sanad dan matan belum dicek, DRAF
  (F-10). Jangan diputuskan satu.

**7. Kisah-kisah tambahan tentang pencarian sapi (2:67–71).**
- *Hamka:* panjanglah keterangan ahli-ahli tafsir tentang cara mencari
  lembu betina itu, sehingga kisah asli dari al-Qur'an ditambahi bumbu
  di sana-sini sehingga menjadi semacam roman — sampai ada yang
  mengatakan sapi itu akhirnya ditemukan tetapi harus dibayar dengan
  uang emas sepuluh kulit lembu itu. Oleh karena tambahan itu tidak
  berdasar hadis yang sahih, Hamka menyatakan "maafkanlah kita jika
  tidak kita bawakan", dan mengutip Imam asy-Syaukani dalam *Fathul
  Qadir*: "Hal ini telah diriwayatkan dengan kisah macam-macam, yang
  tidak ada hubungannya dengan pokok, dan tidak banyak faedahnya."
- *Al-Mishbah* dan *Kemenag* pada rentang ini tidak membawakan kisah
  tambahan semacam itu. Jangan tampilkan kisah harga emas sepuluh kulit
  lembu sebagai kisah (F-11).

### §5.9 — Asbabun nuzul

- **2:66–70 — tidak ada asbabun nuzul.** Tidak satu pun dari ketiga
  tafsir yang dibaca menyebutkan sebab turun untuk kelima ayat ini.
  Kisah pelanggaran Sabat (2:65–66) dan kisah sapi betina (2:67–74)
  adalah qiṣaṣ (kisah umat terdahulu) — Al-Mishbah menegaskan peristiwa
  Sabat terjadi pada masa Daud dan kisah sapi terjadi pada masa Musa —
  bukan sebab turun. Tidak disajikan sebagai sebab turun (F-12).

## §6 — Qiraat (seluruh lapisan selain Ḥafṣ berstatus DRAF, tanpa tabel varian)

Seluruh lapisan qirā'āt selain Ḥafṣ berstatus **DRAF**. Daftar lokus wajib-periksa ke sumber primer (*Kitāb al-Sab'ah*, *al-Taysīr*, *al-Syāṭibiyyah*, *al-Nasyr*, *al-Ṭayyibah*, mushaf Warsy/Qālūn) — bukan klaim varian:

Seluruh lapisan qirā'āt selain Ḥafṣ berstatus **DRAF**. Daftar lokus
wajib-periksa ke sumber primer (*Kitāb al-Sab'ah*, *al-Taysīr*,
*al-Syāṭibiyyah*, *al-Nasyr*, *al-Ṭayyibah*, mushaf Warsy/Qālūn) — bukan
klaim varian:

- 2:66: *fajaʿalnāhā* (hamzah, madd); *nakālan* (madd); *bayna yadayhā*
  (yā', hā' — ṣilah?); *khalfahā* (hā' — ṣilah?); *mawʿiẓatan* (hamzah,
  madd); *lil-muttaqīn* (tasydīd, madd).
- 2:67: *wa-idh* (hamzah waṣl); *qāla* (madd); *mūsā* (madd, imālah?);
  *liqawmihī* (hā' — ṣilah, madd); *innallāha* (tasydīd); *ya'murukum*
  (hamzah); *an tadhbaḥū* (hamzah, madd); *baqaratan* (tanwīn);
  *atattakhidhunā* (bentuk VIII, hamzah); *huzuwan* (hamzah, wāw);
  *aʿūdhu* (hamzah, madd); *billāhi* (tasydīd); *akūna* (madd);
  *al-jāhilīn* (madd).
- 2:68: *qālū* (madd); *udʿu* (hamzah waṣl); *rabbaka* (tasydīd);
  *yubayyin* (bentuk II, tasydīd); *mā hiya* (alif maqṣūrah?);
  *innahū* (hā' — ṣilah, madd); *yaqūlu* (madd); *baqaratun* (tanwīn);
  *fāriḍun* (madd, ḍād); *bikrun* (tanwīn); *ʿawānun* (madd, tanwīn);
  *dhālika* (madd); *fafʿalū* (hamzah waṣl); *tu'marūna* (hamzah, pasif).
- 2:69: *lawnuhā* (wāw, hā' — ṣilah?); *ṣafrā'u* (hamzah, madd);
  *fāqiʿun* (hamzah); *tasurru* (tasydīd); *an-nāẓirīn* (madd, ẓā').
- 2:70: *al-baqara* (jamak); *tashābaha* (bentuk VI, madd); *ʿalaynā*
  (yā', madd); *wa-innā* (madd); *in shā'a* (hamzah, madd); *Allāhu*
  (tasydīd); *lamuhtadūna* (lām tawqīd, madd).

## §7 — Daftar butir DRAF bernomor (gabungan — validasi manusia sebelum publikasi)

### D-01 — Encoding Arab: tatweel 0× pada rentang ini; dagger alif dan alif waslah berbeda posisi dengan Bimas
Hitungan programatis dari berkas Tanzil asli: tatweel **0×** (0/0/0/0/0) —
deret antar-rentang kini 0× (2:26–30) / 4× (2:31–35) / 1× (2:36–40) /
1× (2:41–45) / 1× (2:46–50) / 0× (2:51–55) / 0× (2:56–60) / 5× (2:61–65) /
**0× (2:66–70)** — distribusi tidak merata, jangan digeneralisasi. Dagger alif 7,
alif waslah 10, maddah U+0653 5, mīm kecil iqlab U+06E2 ×1, nol kecil 6, ṣilah
yā' kecil U+06E6 ×1, ṣilah waw kecil U+06E5 ×2, alif maqṣūrah 3, hamzah di atas
U+0654 ×0, hamzah di bawah U+0655 ×0, tanda kecil U+06E7 ×0, rub' ×0,
waqf U+06D6 ×3 + U+06DA ×2 + U+06D7 ×0. Bimas berbeda: alif waslah **0** di
semua ayat (diganti alif biasa), nol kecil **0** (Bimas tidak memakai nol kecil),
dagger alif total 9 (2:67 Bimas 4 vs Tanzil 2 — Bimas menulis *Allāh* dengan
dagger alif dan *mūsā* dengan dagger alif), tatweel Bimas 0 (sepakat dengan
Tanzil pada rentang ini — pertama kalinya), maddah Bimas U+06E4 ×2 + U+0653 ×3
(lihat D-28). Lokus rawan: *fajaʿalnāhā / nakālan* (dagger alif, 2:66);
*liqawmihī* (ṣilah yā' kecil, 2:67); *innahū* (ṣilah waw kecil, 2:68 dan 2:69);
*ʿawānun* (mīm kecil iqlab, 2:68); *hiya* (alif maqṣūrah Tanzil vs yā' Bimas,
2:68 dan 2:70). **Yang harus dilakukan:** bandingkan hitungan ini dengan Mushaf
Madinah cetak; tetapkan satu teks sumber; larang normalisasi diam-diam (mis.
mengganti dagger alif menjadi alif biasa, menghapus nol kecil, atau menyalin
ortografi Bimas yang disederhanakan ke kolom Arab); catat hasil hitungan ini
berdampingan dengan hitungan rentang sebelumnya sebagai bukti ketidakmerataan,
bukan sebagai pola.

### D-02 — Rasm 'Utsmānī vs imla'i: pilihan standar tampilan belum diputuskan
Seperti pada 2:1–5 s.d. 2:61–65, pilihan ini belum diputuskan di lab — dan
keputusan 2:1–5 harus dipakai konsisten di sini. Pada 2:66–70 perbedaannya nyata:
Bimas menulis *mūsā* sebagai مُوْسٰى (2:67) vs Tanzil مُوسَىٰ; Bimas
menulis *Allāh* dengan dagger alif vs Tanzil tanpa; Bimas 0 alif waslah vs
Tanzil 10; Bimas 0 nol kecil vs Tanzil 6; Bimas memakai maddah U+06E4 (2:69,
2:70) dan ṣilah U+0656 (2:67) / U+0657 (2:68, 2:69) di tempat Tanzil memakai
U+0653, U+06E6, dan U+06E5; Bimas menulis *hiya* dengan yā' vs Tanzil alif
maqṣūrah (2:68, 2:70). Bila prototipe menampilkan rasm 'Utsmānī di kartu ayat
tetapi imla'i di keping kata / panel detail (atau sebaliknya), pengguna akan
mengira ada dua kata yang berbeda. Perhatian khusus: *hiya* (2:68, 2:70) adalah
kata yang sama dan harus dieja selaras; *baqarah* (2:67–2:70) adalah kata yang
sama dengan i'rāb berbeda (manṣūb 2:67, marfū' 2:68–2:69, majrūr-genitif
*al-baqar* 2:70) — jangan diseragamkan (lihat D-21). **Yang harus dilakukan:**
putuskan satu standar (atau dua lapisan berlabel) yang sama dengan 2:1–5; daftar
semua kata 2:66–70 yang ejaannya berbeda antara kedua rasm dari berkas Tanzil
dan laman Bimas, bukan dari ingatan.

### D-03 — Tanda waqf antar mushaf berbeda codepoint-nya; mana yang ditampilkan belum diputuskan
Inventarisasi sudah dilakukan pada giliran ini (lihat D-27): posisi waqf Tanzil
dan Bimas **sepakat pada 2:66 (0/0), 2:67 (2/2), dan 2:69 (1/1), tetapi BERBEDA
pada 2:68 (Bimas +1 sesudah *bikr*) dan 2:70 (Bimas +2: ۙ sesudah *hiya* dan ۗ
sesudah *ʿalaynā*)**. Codepoint-nya juga berbeda: Tanzil memakai ۖ (U+06D6) ×3
dan ۚ (U+06DA) ×2 — Tanzil sendiri memakai U+06D7 ×0 pada rentang ini (lihat
D-42); Bimas memakai ۗ (U+06D7) ×7 dan ۙ (U+06D9) ×1. Tanda waqf bukan hiasan —
ia memengaruhi pemenggalan perintah 2:67 dan 2:68 serta pemenggalan pertanyaan
2:70; lihat D-14. 'Ain kecil U+08D6 bukan tanda waqf — lihat D-35.
**Yang harus dilakukan:** putuskan lapisan tampilan; bila keterangan waqf
dicantumkan, rujuk kitab waqf; nyatakan status tiap tanda yang hanya ada di satu
mushaf (di sini: waqf Bimas 2:68 sesudah *bikr*, waqf Bimas 2:70 sesudah *hiya*
dan sesudah *ʿalaynā*); pisahkan penanda rub' dan penanda 'ain kecil dari tanda
waqf dalam tampilan.

### D-04 — Konsistensi transliterasi: satu sistem Kemenag SKB 1987, jangan campur — transliterasi Bimas sudah diambil, tetap DRAF sampai cetakan
Sistem Kemenag (SKB No. 158/1987 dan No. 0543b/U/1987) memakai Ṡ, Ż, Ṣ, Ḍ,
Ṭ, Ẓ, sy, kh, ', ', ā/ī/ū. Transliterasi Bimas 2:66–70 sudah diambil langsung
dari laman Bimas (lihat "Teks acuan") — tetapi tetap DRAF sampai dicocokkan ke
PDF LPMQ 2019. Titik rawan yang sudah terlihat: **"yubayyil" pada 2:68, 2:69,
dan 2:70** (tiga kali — Bimas menulis *yubayyin* sebagai "yubayyil"; nūn
ditulis *l*; kemungkinan artefak laman, belum diputuskan); **"Qālud‘u" tanpa
spasi** pada 2:68, 2:69, dan 2:70; "faf‘alū" (satu *f*) pada 2:68;
"syā'allāhu" (tanpa spasi) pada 2:70; "nakālal limā" dan "mau‘iẓatal" (asimilasi)
pada 2:66; "(a)"/"(tan)"/"(un)" akhir ayat ("baqarah(tan)", "huzuwā(n)",
"hiy(a)", "bikr(un)", "żālik(a)", "tu'marūn(a)", "tasurrun-nāẓirīn(a)",
"lamuhtadūn(a)"); penulisan *ż* untuk żāl (*tażbaḥū, atattakhiżunā,
żālik(a)*); penulisan *ṣ* untuk ṣād (*ṣafrā'u*); "innallāha" (2:67) vs
"innahū" (2:68, 2:69). **Yang harus dilakukan:** audit tiap kata 2:66–70
terhadap tabel SKB 1987 dan cetakan LPMQ 2019; tetapkan bentuk baku; putuskan
apakah "yubayyil" dan "Qālud‘u" adalah artefak laman atau bentuk baku Bimas;
periksa asimilasi antar-kata; jangan campur dengan sistem QAC/Quran.com
(termasuk *wa-idh* QAC untuk 2:67 vs *wa iż* Bimas).

### D-05 — Edisi terjemahan: Kemenag 2019 vs pra-2019 vs redaksi ketiga (Quran.com resource 33) — ketiganya terbukti beredar untuk rentang ini
Bacaan langsung Bimas (2019) berbeda dari Quran.com API resource 33 pada
**kelima ayat** (perbandingan lengkap di D-29 dan D-36) — tidak ada ayat yang
berimpit seperti 2:63 pada rentang sebelumnya. Perbedaan paling tajam: 2019
"seekor sapi" (2:67) vs resource 33 "seekor sapi betina"; 2019 "sapi yang
warnanya kuning tua" (2:69) vs resource 33 "sapi betina yang kuning cerah
warnanya"; 2019 "jika Allah menghendakinya" (2:70) vs resource 33 "jika Allah
menghendaki"; 2019 "Maka, kerjakanlah apa yang diperintahkan kepadamu." (2:68)
vs resource 33 "Maka kerjakanlah apa yang diperintahkan kepadamu!". Untuk bahasa
Inggris, Saheeh International (resource 20) diambil lengkap; ejaan nama
("Saheeh" vs "Sahih") dan edisi/revisinya belum terverifikasi; kurung siku
Saheeh pada 2:66–2:70 hanya ada di Quran.com — periksa ke cetakan Saheeh apakah
itu bagian dari terjemahan atau tambahan Quran.com. **Yang harus dilakukan:**
verifikasi tiap ayat terhadap cetakan/PDF resmi Kemenag 2019; verifikasi Saheeh
International langsung ke quran.com/cetakan; tetapkan ejaan dan edisi Saheeh
International; jangan salin terjemahan dari agregator; **jangan sebut Quran.com
resource 33 sebagai "2019"**; verifikasi nomor dan bunyi catatan kaki Kemenag
2019 no. 31 ke cetakan 2019 (sudah terverifikasi ke laman Bimas, lihat D-31).

### D-06 — Konvensi pencatatan akar: 32 akar kandidat + Allāh DRAF + Mūsā PN; 8 lokus morfologi terverifikasi langsung
Hitungan token final: 87 token = 56 berkonten berakar + 31 fungsi tanpa akar.
Daftar kandidat akar (§F): **32 akar berbeda; 31 kandidat + 1 DRAF (a-l-h)** —
tetapi status "TERVALIDASI" untuk 31 akar itu **belum diputuskan pada giliran
ini**: hanya 8 lokus yang dibuka langsung via `wordmorphology.jsp` (j-ʿ-l
2:66:1; n-k-l 2:66:2; dh-b-ḥ 2:67:9; ʾ-kh-dh 2:67:12; f-r-ḍ 2:68:15; ʿ-w-n
2:68:18; ṣ-f-r 2:69:14; sh-b-h 2:70:11). Selebihnya kandidat sampai dibuka satu
per satu oleh tim anotasi (lihat D-32/D-39 untuk rute yang benar). Perhatian:
*al-baqar* (2:70:10) QAC beri akar b-q-r sebagai isim jamak — mendukung bacaan
"sapi (secara umum)" pada 2:70, berbeda dengan *baqaratan/baqaratun* mufrad pada
2:67–2:69; status jamak vs mufrad harus dicatat bersama D-20. *Al-ṭūr* tidak ada
pada rentang ini; *aṭ-ṭūr* tidak relevan. *Fāriḍun* (f-r-ḍ terverifikasi) dan
*bikrun* (b-k-r kandidat) adalah dua kutub usia sapi — putuskan dengan
pemeriksaan kamus apakah *fāriḍ* memang "tua" (bukan "sudah beranak") dan *bikr*
memang "muda/perawan" (bukan "belum beranak"). **Yang harus dilakukan:**
tetapkan konvensi akar (sama dengan 2:1–5); catat *Mūsā* sebagai nama diri
tanpa akar dan *Allāh* sebagai DRAF warisan; verifikasi tiap akar kandidat ke
halaman morfologi QAC (`wordmorphology.jsp`, bukan `morphology.jsp` — lihat
D-39) dan kamus (*Lisān al-'Arab* dan sejenisnya) sebelum dinyatakan
TERVALIDASI; cantumkan dua pendapat untuk akar yang diperdebatkan bila ada;
putuskan status *b-q-r* (mufrad vs jamak *al-baqar*), *f-r-ḍ*, *b-k-r*,
*ʿ-w-n* (apakah *ʿawān* memang "pertengahan" secara leksikal atau istilah
tafsir).

### D-07 — Nomor jilid / juz / halaman tafsir belum terverifikasi
Seperti pada 2:1–5 s.d. 2:61–65, ringkasan perbandingan tafsir (Hamka *Al-Azhar*,
Quraish Shihab *Al-Mishbah*, Kemenag *Al-Qur'an dan Tafsirnya*) boleh disusun
sebagai parafrase, tetapi nomor jilid/halaman persis untuk 2:66–70 belum
terverifikasi ke kitab fisik/edisi cetak yang dirujuk. Tanpa itu, kutipan akademik
dari prototipe tidak dapat dilacak. Pada giliran validasi ini ketiga tafsir
**belum dibaca sama sekali** untuk 2:66–70 (lihat D-37). Selain itu Kemenag
beredar dalam dua bentuk — tahlili (uraian panjang, acuan utama) dan ringkas/wajiz
(uraian pendek) — dan bila suatu poin hanya ada di versi ringkas, hal itu harus
dinyatakan. Catatan: laman Bimas sendiri memuat muatan tafsir (*tafsirShort* dan
*tafsir_tahlili*) untuk ayat-ayat ini, tetapi isinya belum diekstrak pada giliran
ini (lihat D-24) — jangan jadikan itu pengganti pemeriksaan kitab cetak tanpa
verifikasi edisi. **Yang harus dilakukan:** untuk tiap ringkasan ayat 66–70,
catat edisi cetak, jilid/juz, dan halaman persis setelah memeriksa kitab fisik;
bila belum diperiksa, tampilkan label DRAF pada ringkasan itu; nyatakan tahlili
vs ringkas untuk tiap poin Kemenag; jangan isi kekosongan Hamka atau Quraish
Shihab dari tafsir lain bila kosong.

### D-08 — Klaim urutan turun dan asbabun nuzul QS 2:66–70 hanya dari sumber sekunder — dan tidak ditemukan riwayat asbab per-ayat yang terverifikasi
Klaim urutan turun yang sama seperti pada 2:1–5 s.d. 2:61–65 berlaku di sini:
angka "revelation order 87" untuk Al-Baqarah muncul di banyak daftar sekunder
yang saling bersesuaian — semuanya sekunder, dan angka itu berlaku per surah,
bukan per ayat; klaim "surah pertama yang diturunkan di Madinah" juga beredar
tanpa rujukan spesifik. Untuk asbabun nuzul, **tidak ditemukan riwayat asbab
per-ayat yang terverifikasi untuk 2:66–70 dalam pencarian giliran ini**. Yang
wajib dibedakan: 2:66–70 mengisahkan hukuman Sabat dijadikan peringatan dan
perintah menyembelih sapi betina — itu **qiṣaṣ (kisah) dan ketentuan**,
bukan sebab turunnya ayat; menyajikan kisah Sabat atau kisah sapi betina sebagai
"asbabun nuzul 2:66–70" adalah kesalahan kategori (lihat D-22).
**Yang harus dilakukan:** tampilkan klaim urutan turun / asbab hanya dengan
rujukan 'ulūm al-Qur'ān spesifik (mis. *al-Itqān*, *al-Burhān*, *Asbāb
al-Nuzūl* al-Wāḥidī dan *Lubāb al-Nuqūl* al-Suyūṭī, dengan pemeriksaan sanad
dan status riwayat); bila hanya ada sumber sekunder, labeli DRAF atau jangan
tampilkan. Jangan tempelkan asbab ayat lain ke 2:66–70; jangan sajikan kisah
sapi betina sebagai asbab.

### D-09 — Topik tafsir khusus perikop ini: nakālan dan peringatan (2:66), perintah menyembelih sapi (2:67), tiga putaran pertanyaan (2:68–2:70) — jangan diputuskan oleh draf AI
Lima simpul pada perikop ini rawan disajikan secara keliru bila hanya
diterjemahkan harfiah atau bila satu pendapat disajikan sebagai "makna ayat".
(1) *Fajaʿalnāhā nakālan limā bayna yadayhā wamā khalfahā wamawʿiẓatan
lil-muttaqīn* (2:66) — apa *nakālan* (peringatan yang membuat jera — dari akar
n-k-l); siapa "orang-orang pada masa itu" (*limā bayna yadayhā*) dan "mereka
yang datang kemudian" (*wamā khalfahā*); apa *mawʿiẓah lil-muttaqīn*
(pelajaran bagi orang bertakwa — mengapa orang bertakwa yang disebut, padahal
yang dihukum adalah pelanggar?). Lihat D-16. (2) *Wa-idh qāla mūsā liqawmihī
inna Allāha ya'murukum an tadhbaḥū baqaratan* (2:67) — mengapa perintah
menyembelih sapi (apa hubungannya dengan pembunuhan yang hendak diungkap —
lihat 2:72–73); apa *huzuwan* (ejekan — mengapa mereka menuduh Musa mengejek?);
apa *aʿūdhu billāhi an akūna mina al-jāhilīn* (berlindung dari menjadi orang
jahil — lihat catatan kaki no. 31). Lihat D-17. (3) *Qālū udʿu lanā rabbaka
yubayyin lanā mā hiya* (2:68) — mengapa mereka bertanya *mā hiya* padahal
perintahnya sudah jelas (sapi betina); apa *fāriḍ / bikr / ʿawān* (tua, muda,
pertengahan — kriteria usia apa?); apa *fafʿalū mā tu'marūn* (kerjakanlah apa
yang diperintahkan — teguran atas sikap mempersulit diri?). Lihat D-18.
(4) *Mā lawnuhā … baqaratun ṣafrā'u fāqiʿun lawnuhā tasurru an-nāẓirīn*
(2:69) — apa *ṣafrā' fāqiʿ* (kuning tua/kuning cerah — 2019 vs resource 33
berbeda, lihat D-05); apa *tasurru an-nāẓirīn* (menyenangkan orang yang
memandang — mengapa sifat ini disebut?). Lihat D-19. (5) *Mā hiya inna
al-baqara tashābaha ʿalaynā wa-innā in shā'a Allāhu lamuhtadūn* (2:70) — mengapa
pertanyaan *mā hiya* diulang (apa yang masih belum jelas sesudah jawaban
2:68–2:69); apa *tashābaha* (sapi itu serupa/samar bagi mereka — bentuk VI);
apa struktur *in shā'a Allāhu lamuhtadūn* (syarat dengan jawab ber-lām tawqīd).
Lihat D-20. **Yang harus dilakukan:** sajikan kelima simpul itu sebagai
pendapat-pendapat berlabel nama tafsirnya; pisahkan terjemahan harfiah dari
pembahasan tafsir; jangan tulis satu identifikasi sebagai "arti kata"; jangan
jadikan 2:66 dalil tunggal tentang *nakāl* atau 2:67–2:70 dalil tunggal tentang
sikap mempersulit perintah tanpa rujukan dan label sebagai topik lanjutan.

### D-10 — Qirā'āt selain Ḥafṣ belum diperiksa (seluruh lapisan DRAF)
Sama seperti pada 2:1–5 s.d. 2:61–65: seluruh lapisan qirā'āt selain Ḥafṣ
berstatus DRAF sampai ditelaah ke sumber qirā'āt primer. Pencarian giliran ini
tidak menghasilkan daftar varian yang dapat diverifikasi ke sumber primer — yang
ditemukan hanya teks Ḥafṣ (Tanzil, Quran.com API, Bimas) dan terjemahan. Karena
itu lab **tidak** menyajikan tabel varian untuk 2:66–70 pada tahap ini (lihat
bagian (3)). Lokus wajib-periksa (bukan klaim varian): hamzah *qāla / ya'murukum /
tadhbaḥū* (2:67); *mūsā* (madd, imālah?); *baqaratan* (tanwīn); *atattakhidhunā*
(bentuk VIII, hamzah); *huzuwan* (hamzah, wāw); *aʿūdhu* (hamzah, madd);
*al-jāhilīn* (madd); *udʿu* (hamzah waṣl, 2:68–2:70); *yubayyin* (bentuk II,
tasydīd); *hiya* (alif maqṣūrah?); *fāriḍun / bikrun / ʿawānun* (tanwīn, madd);
*fafʿalū / tu'marūna* (hamzah, pasif); *lawnuhā* (wāw, hā' — ṣilah?);
*ṣafrā'u* (hamzah, madd); *fāqiʿun* (hamzah); *tasurru* (tasydīd);
*an-nāẓirīn* (madd, ẓā'); *al-baqara* (jamak, 2:70); *tashābaha* (bentuk VI,
madd); *shā'a* (hamzah, madd); *lamuhtadūna* (lām tawqīd, madd).
**Yang harus dilakukan:** periksa tiap lokus ke kitab qirā'āt primer sebelum
tabel apa pun diterbitkan; sampai saat itu, tampilkan label DRAF pada seluruh
lapisan qirā'āt.

### D-11 — Penomoran, basmalah, dan statistik prototipe: sebagian terverifikasi, sebagian belum terkunci
Basmalah bukan ayat bernomor di Al-Baqarah — bila prototipe menyalin pola
Al-Fatihah tanpa penyesuaian, pengguna akan salah mengira basmalah adalah ayat 1
Al-Baqarah. Halaman Mushaf Madinah: **2:66–69 hlm. 10 dan 2:70 hlm. 11** menurut
dua saksi API yang sepakat (Quran.com API `page_number` per ayat dan `by_page/10`
= 2:62–2:69, `by_page/11` = 2:70–2:76; AlQuranCloud `page`) — tetapi status tetap
DRAF sampai diverifikasi ke Mushaf Madinah cetak; saksi digital kedua/ketiga
gagal diperoleh untuk rentang ini (D-41). Batas rukuk: **rukuk 9 = 2:62–2:71 —
TERKONFIRMASI tiga saksi independen** (Bimas 'ain kecil U+08D6 di akhir 2:71;
Quran.com API `ruku_number` 9 untuk 2:62–2:71, 10 mulai 2:72; AlQuranCloud
`ruku` 9 untuk 2:62–2:71, 10 mulai 2:72) — lihat D-35. Rub': **rub' ke-4 hizb 1
berlanjut** sepanjang rentang ini (Quran.com API `rub_el_hizb_number` = 4;
AlQuranCloud `hizbQuarter` = 4); rub' berikutnya dibuka di 2:75 (Tanzil ۞ +
AlQuranCloud) — di luar rentang. Statistik: token QAC 87 = Quran.com 87 =
Tanzil 87 (9+20+23+18+17), selisih 0; akar kandidat 32 + a-l-h DRAF (D-06);
tema belum dihitung — jangan tampilkan angka tema. Kumulatif token Juz 1 s.d.
2:70 = **1.085 token** (998 s.d. 2:65 + 87 pada rentang ini — DRAF sampai
dihitung ulang dari teks final). Catatan metodologis: Quran.com API menambahkan
satu "kata" penanda akhir ayat per ayat (transliterasi kosong, terjemahan
"(66)" dst.) sehingga hitungan mentah 10/21/24/19/18 harus dikurangi 1 per ayat
sebelum dibandingkan dengan QAC/Tanzil. **Yang harus dilakukan:** nyatakan
eksplisit status basmalah; verifikasi halaman mushaf (10 untuk 2:66–69, 11
untuk 2:70), batas rukuk 9 (2:62–2:71) dari Mushaf Madinah cetak sebelum
menampilkan angka apa pun; hitung tema dari teks final; pastikan tampilan
prototipe menaruh 2:66–70 sebagai satu kisah bersambung dengan penanda batas
rukuk yang benar (2:66–70 seluruhnya di dalam rukuk 9); catat konvensi
penghitungan kata Quran.com (kurangi penanda akhir ayat) agar tidak terulang
selisih +1 per ayat.

### D-12 — Makna kata kunci yang sarat tafsir jangan disajikan sebagai makna leksikal
Kata-kata *nakālan* (2:66), *mawʿiẓatan lil-muttaqīn* (2:66), *tadhbaḥū
baqaratan* (2:67), *huzuwan* (2:67), *aʿūdhu … mina al-jāhilīn* (2:67),
*mā hiya* (2:68, 2:70), *fāriḍ / bikr / ʿawān* (2:68), *fafʿalū mā tu'marūn*
(2:68), *mā lawnuhā* (2:69), *ṣafrā'u fāqiʿun* (2:69), *tasurru an-nāẓirīn*
(2:69), *al-baqara tashābaha ʿalaynā* (2:70), *in shā'a Allāhu lamuhtadūn*
(2:70) memiliki cakupan makna yang diperselisihkan antar-tafsir. Contoh:
apakah *nakālan* berarti hukuman yang membuat jera atau peringatan yang
mencegah (lihat D-16)? Apakah *fāriḍ* berarti "tua" atau "sudah beranak"
(lihat D-18)? Apakah *bikr* berarti "muda/perawan" atau "belum beranak"
(lihat D-18)? Apakah *ṣafrā' fāqiʿ* berarti "kuning tua" atau "kuning cerah"
(lihat D-05/D-19)? Apakah *tashābaha* berarti sapi-sapi itu serupa satu sama
lain atau perintah itu samar bagi mereka (lihat D-20)? Bila prototipe menuliskan
satu identifikasi tafsir sebagai "makna kata", ia menyamarkan pendapat sebagai
definisi. Hal yang sama berlaku untuk *fa-* pada 2:66 (penyambung kisah —
"maka", bukan awal peristiwa baru) dan *wa-idh* pada 2:67 (klausa waktu yang
merujuk pada pengingatan perintah — "dan (ingatlah) ketika…", bukan peristiwa
yang berdiri sendiri). **Yang harus dilakukan:** pisahkan makna leksikal (kamus)
dari identifikasi tafsir; identifikasi tafsir selalu berlabel nama tafsirnya;
frasa *fajaʿalnāhā nakālan…* (2:66), *inna Allāha ya'murukum an tadhbaḥū
baqaratan* (2:67), *qālū udʿu lanā rabbaka yubayyin lanā mā hiya* (2:68),
*mā lawnuhā… baqaratun ṣafrā'u* (2:69), dan *mā hiya inna al-baqara tashābaha*
(2:70) dibahas sebagai topik tafsir, bukan diterjemahkan dengan tambahan tafsir
di dalam teks terjemahan.

### D-13 — Glosarium Indonesia belum diputuskan (peringatan, sapi betina, ejekan, jahil, tua/muda, kuning, serupa)
Sumber-sumber yang ditemukan memakai ejaan dan pilihan kata berbeda untuk kata
yang sama: "peringatan" (2019, resource 33) vs "peringatan" (pra-2019, sama) —
tetapi 2019 menambah "sebagai" ("sebagai peringatan") yang tidak ada pada
resource 33 dan pra-2019; "seekor sapi" (2019, 2:67) vs "seekor sapi betina"
(resource 33, pra-2019); "sapi itu" (2019, 2:68–2:70) vs "sapi betina itu"
(resource 33, 2:68) vs "sapi betina" (pra-2019); "tidak tua dan tidak muda"
(2019, resource 33) vs "tidak tua dan tidak muda" (pra-2019, sama) — tetapi
"kerjakanlah" (2019, resource 33) vs "maka kerjakanlah" (pra-2019, "maka
kerjakanlah apa yang diperintahkan kepadamu"); "kuning tua" (2019) vs "kuning
cerah" (resource 33) vs "kuning, yang kuning tua warnanya" (pra-2019);
"menyenangkan orang-orang yang memandang(-nya)" (2019) vs "menyenangkan
orang-orang yang memandang(nya)" (resource 33) vs "lagi menyenangkan
orang-orang yang memandangnya" (pra-2019); "belum jelas bagi kami" (2019,
resource 33) vs "(masih) samar bagi kami" (pra-2019); "jika Allah
menghendakinya" (2019) vs "jika Allah menghendaki" (resource 33) vs "insya
Allah akan mendapat petunjuk" (pra-2019); "orang-orang yang jahil" (2019) vs
"orang-orang yang bodoh" (resource 33) vs "orang-orang yang jahil" (pra-2019,
"agar tidak menjadi salah seorang dari orang-orang yang jahil"). Tanpa
glosarium yang diputuskan (mengikuti Kemenag 2019 dan KBBI), prototipe akan
tidak konsisten antara kartu ayat, keping kata, ringkasan tafsir, dan peta
konsep. Istilah warisan tetap berlaku: salat (bukan shalat), gaib (bukan ghaib),
infak, takwa. Tambahan perikop ini (lihat D-23): *nakāl*/peringatan,
*mawʿiẓah*/pelajaran, *al-muttaqīn*/orang-orang yang bertakwa, *baqarah*/sapi
betina, *huzuw*/ejekan, *jāhil*/jahil (bodoh), *fāriḍ*/tua, *bikr*/muda,
*ʿawān*/pertengahan, *ṣafrā'*/kuning, *fāqiʿ*/tua (cerah), *tasurru*/menyenangkan,
*al-baqar*/sapi (jamak), *tashābaha*/serupa (samar), *muhtadūn*/mendapat
petunjuk. **Yang harus dilakukan:** putuskan glosarium mengikuti Kemenag 2019
dan KBBI; catat pilihan "seekor sapi" (2019, 2:67) vs "seekor sapi betina"
(resource 33, pra-2019); "kuning tua" (2019) vs "kuning cerah" (resource 33);
"jahil" (2019) vs "bodoh" (resource 33); "menghendakinya" (2019) vs
"menghendaki" (resource 33); pisahkan sisipan tafsir "(yang demikian)",
"(sapi)", "(Musa)", "(Allah)", "(tetapi)", "(Karena)" dari teks terjemahan
harfiah dalam tampilan.

### D-14 — Pemenggalan waqf yang memengaruhi makna
Tanda waqf pada rentang ini (Tanzil): 2:66 ×0; 2:67 ۖ ×2; 2:68 ۚ ×1 + ۖ ×1;
2:69 ۚ ×1; 2:70 ×0. Bimas berbeda posisi pada 2:68 (+1 sesudah *bikr*) dan 2:70
(+2 sesudah *hiya* dan sesudah *ʿalaynā*). Pemenggalan yang memengaruhi makna:
(a) waqf sesudah *baqaratan* (2:67) memisahkan perintah menyembelih sapi dari
tanggapan mereka (*qālū atattakhidhunā huzuwan*) — tanpa waqf, tuduhan ejekan
itu sambungan langsung dari perintah; (b) waqf sesudah *huzuwan* (2:67)
memisahkan tuduhan ejekan dari jawaban Musa (*qāla aʿūdhu billāh…*) — tanpa
waqf, jawaban itu sambungan langsung dari tuduhan; (c) waqf sesudah *hiya*
(2:68) memisahkan pertanyaan *mā hiya* dari jawaban (*qāla innahū yaqūlu…*) —
tanpa waqf, jawaban itu sambungan langsung dari pertanyaan; (d) waqf Bimas
sesudah *bikr* (2:68, tidak ada di Tanzil) memisahkan *lā fāriḍun walā bikrun*
dari *ʿawānun bayna dhālika* — bila dipakai, sifat "pertengahan" itu berdiri
sendiri sesudah jeda; bila tidak dipakai, ketiga sifat itu satu kesatuan;
(e) waqf sesudah *dhālika* (2:68) memisahkan uraian sifat sapi dari perintah
*fafʿalū mā tu'marūn* — tanpa waqf, perintah itu sambungan langsung dari
uraian; (f) waqf sesudah *lawnuhā* (2:69) memisahkan pertanyaan warna dari
jawaban — sama seperti (c); (g) waqf Bimas sesudah *hiya* (2:70, ۙ U+06D9,
tidak ada di Tanzil) memisahkan pertanyaan *mā hiya* dari alasan
(*inna al-baqara tashābaha ʿalaynā*) — bila tanda ini memang bermakna "jangan
berhenti" (lā taqif), pemenggalan di sini justru dilarang; makna tanda ini
belum diputuskan (lihat D-28); (h) waqf Bimas sesudah *ʿalaynā* (2:70, tidak
ada di Tanzil) memisahkan alasan *tashābaha* dari pengharapan
(*wa-innā in shā'a Allāhu lamuhtadūn*) — bila dipakai, pengharapan itu berdiri
sendiri; bila tidak dipakai, ketiganya satu kalimat bersambung. **Yang harus
dilakukan:** untuk tiap waqf, catat pemenggalan yang dihasilkannya dan apakah
ia mengubah pembacaan perintah/pertanyaan/jawaban; rujuk kitab waqf (mis.
*Manār al-Hudá* atau *al-Muqaddimah al-Jazariyyah* bab waqf) bila keterangan
dicantumkan — terutama untuk U+06D9; jangan jadikan posisi waqf Bimas sebagai
posisi Tanzil tanpa pemeriksaan — di sini keduanya BERBEDA posisi pada dua
ayat, dan itu harus dinyatakan sebagai hasil pemeriksaan, bukan asumsi.

### D-15 — I'rāb penentu makna belum diperiksa ke kitab i'rāb
Konstruksi yang menentukan makna pada rentang ini (bentuk/pola menurut halaman
word-by-word QAC — sudah terverifikasi; i'rāb rinci belum): (a) *wa-idh* (2:67)
— QAC melabel *wa* sebagai 'āṭifah (CONJ) tetapi *wa* 2:63:1 sebagai
isti'nāfiyyah (REM); keduanya berbentuk *wa-idh* — apakah perbedaan label ini
disengaja atau inkonsistensi anotasi QAC? Pola kini 2:61 CONJ, 2:63 REM, 2:67
CONJ. Muta'alliq *idh* pada ketiganya (muta'alliq *udhkur* yang maḥdhūf?);
(b) *an tadhbaḥū* (2:67) — *tadhbaḥū* manṣūb sesudah *an* (QAC: SUB);
(c) *atattakhidhunā huzuwan* (2:67) — QAC: INTG + bentuk VIII; *huzuwan*
manṣūb sebagai apa (mafʿūl bih kedua *tattakhidh*? ḥāl?); (d) *an akūna mina
al-jāhilīn* (2:67) — *akūna* manṣūb sesudah *an*; *mina al-jāhilīn*
muta'alliq *akūna*?; (e) *yubayyin lanā mā hiya* (2:68–2:70) — *mā* INTG
(QAC) sebagai mafʿūl bih *yubayyin*; *hiya* ḍamīr munfaṣil — mubtada' atau
khabar?; (f) *qāla innahū yaqūlu innahā baqaratun* (2:68–2:69) — *innahū*
dan *innahā* (QAC: ACC+PRON); *baqaratun* khabar *inna* kedua?; (g) *lā
fāriḍun walā bikrun ʿawānun* (2:68) — QAC: *fāriḍun* ADJ, *bikrun* ADJ,
*ʿawānun* N; apakah ketiganya ṣifah *baqaratun* atau khabar kedua/ketiga?;
(h) *fafʿalū mā tu'marūn* (2:68) — QAC: *fafʿalū* REM+V; *tu'marūna* pasif
mabnī li-l-majhūl; *mā* REL sebagai mafʿūl bih *ifʿalū*?; (i) *ṣafrā'u
fāqiʿun lawnuhā* (2:69) — QAC: *ṣafrā'u* ADJ, *fāqiʿun* ADJ, *lawnuhā* N;
apakah *fāqiʿun* ṣifah kedua *baqaratun* atau ṣifah *ṣafrā'*?; *lawnuhā*
fāʿil *fāqiʿ*?; (j) *inna al-baqara tashābaha ʿalaynā* (2:70) — QAC: *inna*
ACC, *al-baqara* N, *tashābaha* bentuk VI; apakah *tashābaha* khabar *inna*?;
(k) *wa-innā in shā'a Allāhu lamuhtadūn* (2:70) — QAC: *wa-innā* REM+ACC+PRON,
*in* COND, *shā'a* V, *lamuhtadūna* EMPH+N; apakah *lamuhtadūna* jawab
*syarṭ* dengan lām tawqīd? **Yang harus dilakukan:** periksa tiap konstruksi
ke kitab i'rāb (*I'rāb al-Qur'ān* karya al-Da'ās, *al-Jadwal fī I'rāb
al-Qur'ān* karya Ṣāfī, atau *I'rāb al-Qur'ān al-Karīm* karya Muḥyī al-Dīn
Darwīsy) sebelum tampil sebagai penjelasan; bila ada khilaf (terutama (a),
(c), (g), dan (k)), catat khilafnya dengan rujukan; jangan jadikan label QAC
(REM/CONJ/COND/INTG/EMPH) sebagai putusan i'rāb final tanpa rujukan kitab.
Tambahan: *bayna* (2:66:4, 2:68:19) dan *khalfa* (2:66:7) QAC label LOC (ẓarf
makān) — periksa ke dependency graph QAC (*treebank.jsp* 2:66 dan 2:68) oleh
reviewer i'rāb.

### D-16 — *Nakālan* dan peringatan (2:66): hukuman dijadikan peringatan bagi masa itu dan sesudahnya
*Fajaʿalnāhā nakālan limā bayna yadayhā wamā khalfahā wamawʿiẓatan
lil-muttaqīn* — ayat terpendek rentang ini (9 token) dan penutup episode Sabat.
Simpul tafsir: apa *nakālan* (peringatan yang membuat jera — dari akar n-k-l,
terverifikasi langsung 2:66:2); apa "yang demikian itu" (*-hā* pada
*fajaʿalnāhā* — hukuman menjadi kera 2:65, atau peristiwa pelanggaran Sabat
itu sendiri?); siapa "orang-orang pada masa itu" (*limā bayna yadayhā*) dan
"mereka yang datang kemudian" (*wamā khalfahā*) — *bayna yadayhā* dan *khalfahā*
di sini bermakna waktu (yang hadir dan yang kemudian) atau tempat (yang di
hadapan dan di belakang)?; apa *mawʿiẓatan lil-muttaqīn* (pelajaran bagi
orang-orang yang bertakwa — mengapa orang bertakwa yang disebut sebagai
penerima pelajaran, padahal yang dihukum adalah pelanggar?); mengapa ayat ini
dibuka *fa-* (bukan *wa-idh* seperti 2:65 dan 2:67) — *fa-* ʿāṭifah menyambung
langsung ke hukuman 2:65. Terjemahan 2019 vs resource 33 berbeda pada ayat ini
(lihat D-05/D-29): 2019 "sebagai peringatan" vs 33 "peringatan" (tanpa
"sebagai"); 2019 "Maka," vs 33 "Maka" (tanpa koma). **Yang harus dilakukan:**
tampilkan 2:66 sebagai penutup episode Sabat 2:65–2:66, bukan awal kisah baru;
sajikan simpul tafsir sebagai pendapat berlabel; jangan putuskan satu identifikasi
"masa itu / kemudian" sebagai "arti kata"; jangan potong tampilan di antara
2:65 dan 2:66.

### D-17 — Perintah menyembelih sapi (2:67): mengapa sapi, tuduhan ejekan, dan berlindung dari kejahilan
*Wa-idh qāla mūsā liqawmihī inna Allāha ya'murukum an tadhbaḥū baqaratan
qālū atattakhidhunā huzuwan qāla aʿūdhu billāhi an akūna mina al-jāhilīn* —
ayat pembuka episode sapi betina (20 token). Simpul tafsir: mengapa perintah
menyembelih sapi (apa hubungannya dengan pembunuhan yang hendak diungkap —
jawaban ada di 2:72–73, di luar rentang ini); mengapa mereka menuduh Musa
menjadikan mereka ejekan (*atattakhidhunā huzuwan* — bentuk VIII, hamzah
istifhām); apa *aʿūdhu billāhi an akūna mina al-jāhilīn* (berlindung kepada
Allah dari menjadi orang jahil — lihat catatan kaki no. 31: "jahil" bisa berarti
'bodoh', 'meyakini sesuatu yang tidak benar', atau 'melakukan perbuatan yang
tidak layak dikerjakan' — catatan kaki itu tafsir Kemenag, bukan definisi
leksikal); mengapa 2019 menerjemahkan "seekor sapi" tanpa "betina" sedangkan
resource 33 dan pra-2019 memakai "sapi betina" (lihat D-05) — apakah "betina"
itu sisipan tafsir atau bagian terjemahan? Terjemahan 2019 vs resource 33
berbeda besar pada ayat ini (lihat D-05/D-29): "Dia menjawab" (2019) vs "Dia
(Musa) menjawab" (33); "agar tidak termasuk orang-orang yang jahil" (2019) vs
"agar tidak menjadi orang-orang yang bodoh" (33). **Yang harus dilakukan:**
sajikan simpul tafsir sebagai pendapat berlabel; tampilkan catatan kaki no. 31
sebagai tafsir Kemenag (bukan terjemahan); tampilkan 2:67 sebagai pembuka
episode yang berlanjut sampai 2:71 (dan kisah pembunuhan sampai 2:73); jangan
jadikan ayat ini dalil tunggal tentang perintah menyembelih tanpa rujukan
2:72–73.

### D-18 — Pertanyaan pertama *mā hiya* (2:68): tua, muda, pertengahan — dan teguran "kerjakanlah apa yang diperintahkan"
*Qālū udʿu lanā rabbaka yubayyin lanā mā hiya qāla innahū yaqūlu innahā
baqaratun lā fāriḍun walā bikrun ʿawānun bayna dhālika fafʿalū mā tu'marūn* —
ayat terpanjang rentang ini (23 token). Simpul tafsir: mengapa mereka bertanya
*mā hiya* padahal perintahnya sudah jelas (sapi betina — apakah pertanyaan
pertama ini sungguh meminta penjelasan atau sikap mempersulit diri?); apa
*fāriḍ* (tua — atau "sudah beranak"? akar f-r-ḍ terverifikasi langsung
2:68:15); apa *bikr* (muda/perawan — atau "belum beranak"? akar b-k-r
kandidat); apa *ʿawān* (pertengahan — akar ʿ-w-n terverifikasi langsung
2:68:18); apa *bayna dhālika* (di antara keduanya — keduanya apa, *fāriḍ*
dan *bikr*?); apa *fafʿalū mā tu'marūn* (kerjakanlah apa yang diperintahkan —
teguran atas sikap mempersulit diri, atau sekadar penutup perintah?);
*tu'marūna* pasif (D-15 (h)) — siapa yang memerintahkan tidak disebut.
Terjemahan 2019 vs resource 33 berbeda pada ayat ini: 2019 "tentang (sapi)
itu" vs 33 "tentang (sapi betina) itu"; 2019 "Dia (Allah) berfirman bahwa sapi
itu tidak tua…" vs 33 "Dia (Allah) berfirman, bahwa sapi betina itu tidak tua
dan tidak muda, (tetapi) pertengahan antara itu. Maka kerjakanlah apa yang
diperintahkan kepadamu!" ("Maka," vs "Maka"; titik vs tanda seru).
**Yang harus dilakukan:** sajikan simpul tafsir sebagai pendapat berlabel;
tampilkan 2:68 sebagai putaran pertama dari tiga pertanyaan (lihat D-21);
jangan putuskan satu makna *fāriḍ / bikr / ʿawān* sebagai "arti kata" tanpa
rujukan kamus dan tafsir.

### D-19 — Pertanyaan warna (2:69): kuning tua atau kuning cerah, dan "menyenangkan orang yang memandang"
*Qālū udʿu lanā rabbaka yubayyin lanā mā lawnuhā qāla innahū yaqūlu innahā
baqaratun ṣafrā'u fāqiʿun lawnuhā tasurru an-nāẓirīn* (18 token). Simpul
tafsir: mengapa warna ditanyakan sesudah usia (apakah urutan pertanyaan ini
menunjukkan sikap mempersulit diri yang bertahap?); apa *ṣafrā' fāqiʿ*
(kuning tua — 2019 — atau kuning cerah — resource 33; akar ṣ-f-r terverifikasi
langsung 2:69:14, f-q-ʿ kandidat); apa *tasurru an-nāẓirīn* (menyenangkan
orang-orang yang memandang — mengapa sifat ini disebut sesudah warna; apakah
"menyenangkan" itu keindahan warna atau kesempurnaan sapi?); mengapa jawaban
di sini tidak lagi ditutup *fafʿalū mā tu'marūn* seperti 2:68. Terjemahan 2019
vs resource 33 berbeda besar pada ayat ini: 2019 "(sapi) itu adalah sapi yang
warnanya kuning tua, yang menyenangkan orang-orang yang memandang(-nya)" vs 33
"(sapi) itu adalah sapi betina yang kuning cerah warnanya, yang menyenangkan
orang-orang yang memandang(nya)". **Yang harus dilakukan:** sajikan simpul
tafsir sebagai pendapat berlabel; tampilkan 2:69 sebagai putaran kedua dari
tiga pertanyaan (lihat D-21); catat perbedaan "kuning tua" vs "kuning cerah"
sebagai perbedaan redaksi terjemahan, bukan perbedaan teks Arab (teks Arab
*ṣafrā'u fāqiʿun* sama pada semua sumber).

### D-20 — Pertanyaan ketiga dan *tashābaha* (2:70): mengapa *mā hiya* diulang, dan pengharapan *in shā'a Allāh*
*Qālū udʿu lanā rabbaka yubayyin lanā mā hiya inna al-baqara tashābaha
ʿalaynā wa-innā in shā'a Allāhu lamuhtadūn* (17 token). Simpul tafsir: mengapa
pertanyaan *mā hiya* diulang sesudah jawaban 2:68–2:69 (apa yang masih belum
jelas — apakah usia dan warna belum cukup membedakan?); apa *tashābaha*
(bentuk VI, akar sh-b-h terverifikasi langsung 2:70:11 — sapi-sapi itu serupa
satu sama lain, atau perintah itu samar bagi mereka?); mengapa di sini dipakai
*al-baqar* (jamak, akar b-q-r) sedangkan 2:67–2:69 memakai *baqaratan /
baqaratun* (mufrad); apa struktur *in shā'a Allāhu lamuhtadūn* (syarat dengan
jawab ber-lām tawqīd — lihat D-15 (k)); apa *lamuhtadūn* (niscaya mendapat
petunjuk — petunjuk apa: menemukan sapi yang dimaksud, atau petunjuk secara
umum?). Terjemahan 2019 vs resource 33 berbeda pada ayat ini: 2019 "tentang
(sapi) itu" vs 33 "tentang (sapi betina) itu"; 2019 "jika Allah menghendakinya"
vs 33 "jika Allah menghendaki". **Yang harus dilakukan:** sajikan simpul
tafsir sebagai pendapat berlabel; tampilkan 2:70 sebagai putaran ketiga yang
jawabannya ada di 2:71 — jangan potong tampilan di antara 2:70 dan 2:71;
jangan jadikan ayat ini dalil tunggal tentang *in shā'a Allāh* tanpa rujukan
kitab i'rāb (D-15).

### D-21 — Paralelisme dalam rentang 2:68 ≈ 2:69 ≈ 2:70 — SUDAH DIPERIKSA, tafsir wajib menulis ketiganya terpisah
Diperiksa kata-per-kata dari berkas Tanzil asli pada giliran ini:
(a) **2:68:1–8 identik byte-per-byte dengan 2:70:1–8** (8 token):
*qālū udʿu lanā rabbaka yubayyin lanā mā hiya* — lalu 2:68 melanjutkan *qāla
innahū yaqūlu innahā baqaratun lā fāriḍun…* sedangkan 2:70 melanjutkan *inna
al-baqara tashābaha ʿalaynā…*. (b) **2:68:1–7 identik dengan 2:69:1–7**
(*qālū udʿu lanā rabbaka yubayyin lanā mā*) — lalu 2:68 melanjutkan *hiya
qāla…* sedangkan 2:69 melanjutkan *lawnuhā qāla…*. (c) **2:68:9–13 identik
dengan 2:69:9–13** (*qāla innahū yaqūlu innahā baqaratun*) — lalu 2:68
melanjutkan *lā fāriḍun walā bikrun ʿawānun…* sedangkan 2:69 melanjutkan
*ṣafrā'u fāqiʿun lawnuhā…*. (d) **2:67 sebagai pembuka episode** tidak
memiliki paralel dalam rentang ini (dibuka *wa-idh*, bukan *qālū udʿu…*).
(e) Paralel lintas-surah untuk 2:66 (*nakālan*): **belum diperiksa** pada
giliran ini — kemunculan *n-k-l* lain dalam Al-Qur'an (mis. 79:25, 73:12)
belum dibandingkan kata-per-kata; jangan samakan tanpa pemeriksaan.
**Yang harus dilakukan:** tafsir perikop ini wajib merujuk 2:68, 2:69, dan
2:70 berdampingan dan menulis perbedaan di atas secara eksplisit; jangan
samakan ketiga pertanyaan itu (satu menanyakan *mā hiya* dan dijawab dengan
usia, satu menanyakan warna, satu mengulang *mā hiya* dengan alasan
*tashābaha*); jangan jadikan 2:68 sebagai "tafsir" 2:70 tanpa label
perbandingan dalam surah; periksa paralel *n-k-l* lintas-surah untuk 2:66
sebelum mengklaimnya.

### D-22 — Qiṣaṣ bukan asbabun nuzul
Sama seperti D-22 dossier 2:51–55 dan 2:56–60 serta D-22 dossier 2:61–65:
2:66–70 mengisahkan hukuman Sabat dijadikan peringatan dan perintah
menyembelih sapi betina dengan tiga putaran pertanyaan — itu **qiṣaṣ (kisah)**,
bukan sebab turunnya ayat. Menyajikan kisah Sabat, kisah sapi betina, atau
kisah pembunuhan yang diungkap lewat sapi itu (2:72–73) sebagai "asbabun nuzul
2:66–70" adalah kesalahan kategori. Paralel 2:68 ≈ 2:69 ≈ 2:70 adalah
perbandingan dalam surah, bukan asbab. **Yang harus dilakukan:** jangan
tampilkan label "asbabun nuzul" untuk perikop ini kecuali ada riwayat asbab
per-ayat yang terverifikasi ke kitab asbab primer (lihat D-08); tampilkan
perikop ini sebagai kisah (qiṣaṣ) dalam struktur surah.

### D-23 — Glosarium perikop ini
Istilah yang memerlukan keputusan glosarium (mengikuti Kemenag 2019 dan KBBI):
*nakāl*/peringatan, *mawʿiẓah*/pelajaran, *al-muttaqīn*/orang-orang yang
bertakwa, *baqarah*/sapi betina, *huzuw*/ejekan, *jāhil*/jahil (bodoh),
*fāriḍ*/tua, *bikr*/muda, *ʿawān*/pertengahan, *ṣafrā'*/kuning, *fāqiʿ*/tua
(cerah), *tasurru*/menyenangkan, *an-nāẓirīn*/orang-orang yang memandang,
*al-baqar*/sapi (jamak), *tashābaha*/serupa (samar), *muhtadūn*/mendapat
petunjuk. Pilihan yang belum diputuskan: "seekor sapi" vs "seekor sapi betina"
untuk *baqaratan* (2:67); "sapi" vs "sapi betina" untuk *baqaratun* (2:68–2:69);
"kuning tua" vs "kuning cerah" untuk *ṣafrā' fāqiʿ*; "jahil" vs "bodoh" untuk
*al-jāhilīn*; "menghendakinya" vs "menghendaki" untuk *shā'a*; "belum jelas"
vs "samar" untuk *tashābaha*; "sebagai peringatan" vs "peringatan" untuk
*nakālan*. **Yang harus dilakukan:** putuskan tiap istilah mengikuti Kemenag
2019 dan KBBI; catat pilihan "seekor sapi" (2019, 2:67), "kuning tua" (2019),
"jahil" (2019), "menghendakinya" (2019); pakai satu bentuk di kartu ayat,
keping kata, ringkasan tafsir, dan peta konsep.

### D-24 — Muatan tafsir di laman Bimas belum diekstrak (tafsirShort dan tafsir_tahlili)
Laman Bimas yang diunduh giliran ini memuat, untuk tiap ayat 2:66–70, medan
`tafsirShort` dan `tafsir_tahlili` di dalam muatan JSON-nya (tafsir tahlili
sebagai referensi malas `$...`, belum diurai). Isi tafsir itu belum dibaca pada
giliran ini — bukan tugas validasi — tetapi keberadaannya adalah temuan yang
relevan bagi subagen tafsir: ada sumber tafsir Kemenag yang dapat diakses langsung
dari laman yang sama dengan terjemahannya. Kepala `tafsirShort` yang sempat
terekam: 2:66 "Selanjutnya, untuk menimbulkan efek jera, maka Kami jadikan
yang demikian itu, yaitu hukuman atau kutukan menjadi kera, sebagai peringatan
bagi orang-orang pada masa itu, yaitu ora…"; 2:67 "Pada ayat-ayat yang lalu
dijelaskan tentang keingkaran Bani Israil terhadap perintah Allah, sedang pada
ayat-ayat berikut diterangkan keingkaran mereka terhadap perintah Nabi Musa.";
2:68 "Syarat untuk mengungkap pembunuhan hanya dengan menyembelih seekor sapi.
Akan tetapi, orang Yahudi justru mempersulit diri dengan mengajukan beragam
pertanyaan. Hal ini diawali ket…"; 2:69 "Setelah dijawab, mereka mengajukan
pertanyaan lain yang berkaitan dengan warna sapi dengan berkata, …"; 2:70
"Ketidakpuasan mereka atas jawaban Nabi Musa diungkapkan dengan berkata,
"Mohonkanlah kepada Tuhanmu untuk kami keterangan lebih lengkap agar Dia
menjelaskan kepada kami secara lebi…". Status edisi tafsir daring itu (apakah
sama dengan cetakan *Al-Qur'an dan Tafsirnya*?) belum diverifikasi.
**Yang harus dilakukan:** subagen tafsir mengekstrak `tafsirShort` dan
`tafsir_tahlili` untuk 2:66–70 dari laman Bimas dan memverifikasi edisinya
terhadap cetakan sebelum menggunakannya sebagai ringkasan; jangan salin nomor
halaman dari muatan daring tanpa pemeriksaan kitab fisik (lihat D-07). Catatan:
medan `arab` pada JSON yang sama TIDAK sama dengan teks Arab HTML yang dirender
(lihat D-44) — jangan pakai JSON sebagai saksi ortografi.

### D-25 — Nama diri dan lafaz al-jalālah: Mūsā 1× dan Allāh 3×
*Mūsā* muncul 1× di rentang ini (2:67:3, *qāla mūsā*) — pertama kalinya sejak
2:61, absen di 2:66 dan 2:68–2:70. Lafaz *Allāh* muncul 3× (2:67:6
*innallāha*, 2:67:16 *billāhi*, 2:70:16 *shā'a Allāhu*). Akar a-l-h tetap
**DRAF warisan** (diperdebatkan); *Mūsā* nama diri tanpa akar. QAC melabel
ketiganya PN (proper noun) — *l-laha* "لفظ الجلالة" (2:67:6, 2:70:16).
**Yang harus dilakukan:** catat *Mūsā* sebagai nama diri tanpa akar dan
*Allāh* sebagai DRAF warisan; jangan beri akar buatan; pastikan tampilan
prototipe tidak mengosongkan kolom akar untuk ketiganya tanpa penjelasan.

### D-26 — Quran.com menambah tatweel pada teks Utsmani (2:66–70); jangan salin
Quran.com API `text_uthmani` **tidak identik byte-per-byte** dengan berkas
Tanzil pada 4 dari 5 ayat — Quran.com menyisipkan tatweel (U+0640) tambahan:
2:66 +2 (tatweel 2 vs Tanzil 0 — pada *fajaʿalnāhā* dan *nakālan*), 2:67 +1
(1 vs 0 — pada *al-jāhilīn*), 2:69 +1 (1 vs 0 — pada *an-nāẓirīn*), 2:70 +1
(1 vs 0 — pada *tashābaha*). **2:68 identik byte-per-byte dengan Tanzil**
(177 karakter, tatweel 0 pada keduanya) — satu-satunya ayat pada rentang ini
yang identik, dan ayat pertama yang diperiksa pada rentang 2:61–70 yang
identik (pada 2:61–65 kelima ayat berbeda). Total tambahan Quran.com pada
rentang ini: +5 tatweel. Temuan ini mengulang pola yang sudah dicatat dossier
2:36–40, 2:56–60, dan 2:61–65 (Quran.com menambah tatweel) — dan kini terbukti
lagi untuk rentang ini, termasuk pada ayat yang tatweel Tanzil-nya 0.
**Yang harus dilakukan:** jangan salin teks Arab dari Quran.com API ke kolom
Arab prototipe; kolom Arab hanya dari berkas Tanzil asli; bila Quran.com dipakai
sebagai saksi, catat bahwa teksnya memakai tatweel tambahan; catat 2:68 sebagai
ayat yang identik (bukan sebagai pola — 4 ayat lainnya berbeda).

### D-27 — Posisi waqf Tanzil vs Bimas TIDAK sepakat 100% pada rentang ini (2:68 dan 2:70 berbeda)
Inventarisasi giliran ini: 2:66 posisi sepakat (0/0); 2:67 posisi sepakat (2/2,
Tanzil U+06D6 ×2 vs Bimas U+06D7 ×2); 2:68 Bimas menambah ۗ ×1 menempel pada
*bikr* (Tanzil ×0 di posisi itu) — dan codepoint dua tanda lainnya dinormalkan
menjadi ۗ; 2:69 posisi sepakat (1/1, Tanzil U+06DA ×1 vs Bimas U+06D7 ×1);
2:70 Bimas menambah **dua** tanda (ۙ U+06D9 menempel pada *hiya* dan ۗ
menempel pada *ʿalaynā*) pada ayat yang Tanzil-nya tanpa tanda sama sekali.
Ini pertama kalinya pola "Tanzil 0, Bimas +2" teramati pada giliran-giliran
validasi sebelumnya (2:51–65) (bandingkan 2:62 dan 2:63
pada dossier sebelumnya: Bimas +1 tiap ayat; 2:64 pada dossier sebelumnya:
Bimas −1). Perhatian: Bimas 2:68 menempelkan waqf pada *bikr* tanpa spasi
("بِكْرٌۗ") dan Bimas 2:70 menempelkan kedua waqf tanpa spasi ("هِيَۙ",
"عَلَيْنَاۗ"), sehingga hitungan pisah-spasi Bimas sama dengan Tanzil (23 dan
17) — bukan perbedaan kata. **Yang harus dilakukan:** catat selisih posisi ini
sebagai hasil pemeriksaan; putuskan codepoint tampilan (lihat D-03); jangan
jadikan kesepakatan posisi 2:56–60 sebagai pola umum — rentang ini terbukti
berbeda; untuk tiap waqf yang hanya ada di satu mushaf, nyatakan statusnya
(D-03, D-14).

### D-28 — Codepoint Bimas baru: U+06D9 (ۙ) pada 2:70 dan maddah U+06E4 (2:69, 2:70)
Codepoint Bimas yang sudah dicatat di dossier sebelumnya, kini dengan instans
baru: (a) Bimas menulis *hiya* (2:70:8) dengan tanda kecil **U+06D9** (ۙ,
ARABIC SMALL HIGH LAM ALEF — lām kecil) menempel sesudahnya — **pertama
kalinya codepoint ini muncul dalam pekerjaan dossier Juz 1**; Tanzil tidak
memuat U+06D9 sama sekali pada rentang ini. Makna tanda ini (lazim dibaca
sebagai *lā taqif* — "jangan berhenti" — dalam notasi waqf) **belum
diverifikasi ke kitab waqf** dan harus dinyatakan DRAF sampai dirujuk (lihat
D-14 (g)); (b) Bimas menulis *ṣafrā'u* (2:69) dan *shā'a* (2:70) dengan maddah
kecil **U+06E4** (ۤ), sedangkan Tanzil memakai maddah **U+0653** (ٓ) —
tetapi Bimas menulis *innā* (2:70) dengan maddah **U+0653**, jadi Bimas memakai
**kedua** codepoint maddah (U+0653 dan U+06E4) di dalam satu surah — jangan
diasumsikan satu codepoint per mushaf; (c) Bimas menulis *liqawmihī* (2:67)
dengan **U+0656** (ٖ, subscript alef) di tempat Tanzil memakai yā' kecil
**U+06E6**, dan menulis *innahū* (2:68, 2:69) dengan **U+0657** (ٗ) di tempat
Tanzil memakai waw kecil **U+06E5** (ۥ) — menguatkan pola yang sudah dicatat
(Bimas memakai U+0656/U+0657 untuk ṣilah, Tanzil U+06E6/U+06E5), kini dengan
instans baru di 2:67–2:69. **Yang harus dilakukan:** tambahkan U+06D9 (Bimas,
pada *hiya* 2:70) ke pemetaan codepoint Bimas vs Tanzil dan verifikasi maknanya
ke kitab waqf; jangan normalisasi codepoint maddah/ṣilah/waqf diam-diam saat
menyalin teks Bimas.

### D-29 — Saksi pra-2019 untuk 2:66–70: SUDAH dikumpulkan (AlQuranCloud `id.indonesian`), saksi kedua masih terbuka
Saksi pra-2019 untuk rentang ini sudah dikumpulkan pada giliran ini —
AlQuranCloud `id.indonesian`, diambil langsung 2026-11-30:

- 2:66: "Maka Kami jadikan yang demikian itu peringatan bagi orang-orang dimasa itu, dan bagi mereka yang datang kemudian, serta menjadi pelajaran bagi orang-orang yang bertakwa."
- 2:67: "Dan (ingatlah), ketika Musa berkata kepada kaumnya: "Sesungguhnya Allah menyuruh kamu menyembelih seekor sapi betina". Mereka berkata: "Apakah kamu hendak menjadikan kami buah ejekan?" Musa menjawab: "Aku berlindung kepada Allah agar tidak menjadi salah seorang dari orang-orang yang jahil"."
- 2:68: "Mereka menjawab: "Mohonkanlah kepada Tuhanmu untuk kami, agar Dia menerangkan kepada kami; sapi betina apakah itu". Musa menjawab: "Sesungguhnya Allah berfirman bahwa sapi betina itu adalah sapi betina yang tidak tua dan tidak muda; pertengahan antara itu; maka kerjakanlah apa yang diperintahkan kepadamu"."
- 2:69: "Mereka berkata: "Mohonkanlah kepada Tuhanmu untuk kami agar Dia menerangkan kepada kami apa warnanya". Musa menjawab: "Sesungguhnya Allah berfirman bahwa sapi betina itu adalah sapi betina yang kuning, yang kuning tua warnanya, lagi menyenangkan orang-orang yang memandangnya"."
- 2:70: "Mereka berkata: "Mohonkanlah kepada Tuhanmu untuk kami agar Dia menerangkan kepada kami bagaimana hakikat sapi betina itu, karena sesungguhnya sapi itu (masih) samar bagi kami dan sesungguhnya kami insya Allah akan mendapat petunjuk (untuk memperoleh sapi itu)"."

Perbedaan paling tajam terhadap 2019: "Maka Kami jadikan yang demikian itu
peringatan" vs "Maka, Kami jadikan (yang demikian) itu sebagai peringatan";
"Allah menyuruh kamu" vs "Allah memerintahkan kamu"; "buah ejekan" vs "sebagai
ejekan"; "Musa menjawab" vs "Dia menjawab"; "agar tidak menjadi salah seorang
dari orang-orang yang jahil" vs "agar tidak termasuk orang-orang yang jahil"
(2:67); "Mereka menjawab" vs "Mereka berkata"; "agar Dia menerangkan kepada
kami; sapi betina apakah itu" vs "agar Dia menjelaskan kepada kami tentang
(sapi) itu"; "sapi betina itu adalah sapi betina yang tidak tua dan tidak muda"
vs "sapi itu tidak tua dan tidak muda" (2:68); "sapi betina yang kuning, yang
kuning tua warnanya" vs "sapi yang warnanya kuning tua" (2:69); "bagaimana
hakikat sapi betina itu, karena sesungguhnya sapi itu (masih) samar bagi kami"
vs "tentang (sapi) itu. (Karena) sesungguhnya sapi itu belum jelas bagi kami"
dan "insya Allah akan mendapat petunjuk (untuk memperoleh sapi itu)" vs "jika
Allah menghendakinya, niscaya kami mendapat petunjuk" (2:70). Resource 33
tetap bukan saksi pra-2019 — ia redaksi ketiga (D-05). **Yang harus dilakukan:**
kumpulkan saksi pra-2019 kedua untuk 2:66–70 (alquranalhadi.com atau cetakan
Depag lama), bandingkan kata-per-kata dengan 2019 dan dengan `id.indonesian`;
jangan jadikan resource 33 sebagai pengganti saksi pra-2019.

### D-30 — abdihq.my.id / kamusbahasa.id / tartil.id / muslimkita.id untuk rentang ini belum terverifikasi
Upaya membuka abdihq.my.id dan kamusbahasa.id tidak dilakukan pada giliran ini
(bukan prioritas; dossier 2:56–60 mencatat abdihq 403 pada rentang sebelumnya,
dossier 2:61–65 mencatat tartil.id 404 dan muslimkita.id 308 pada rentang
sebelumnya). Karena itu tidak ada klaim baru tentang keempat situs itu untuk
rentang ini; klaim lama (abdihq memakai resource 33 verbatim sampai 2:55)
tetap berlaku untuk rentang yang sudah diperiksa, bukan untuk rentang ini.
**Yang harus dilakukan:** coba lagi keempat situs itu untuk 2:66–70 pada sesi
terpisah (mungkin lewat peramban, bukan curl); bila berhasil, bandingkan
kata-per-kata dengan resource 33 dan 2019; bila tetap diblokir, catat sebagai
tidak terverifikasi — jangan jadikan keempatnya saksi 2019.

### D-31 — Catatan kaki Kemenag 2019 no. 31 terverifikasi ke laman Bimas; status cetak tetap DRAF
Catatan kaki no. 31 (2:67: "Kata jahil bisa berarti 'bodoh', 'meyakini sesuatu
yang tidak benar', atau 'melakukan perbuatan yang tidak layak dikerjakan'.")
**terverifikasi dari JSON laman Bimas sendiri** (bukan hanya dari cermin) —
nomor dan bunyi cocok dengan penanda "31)" pada ayat 2:67 di laman. Penomoran
melanjutkan no. 29–30 (2:62) dengan benar — tidak ada catatan kaki no. 31
sebelum 2:67 dan tidak ada catatan kaki pada 2:66, 2:68, 2:69, 2:70. Yang belum
terverifikasi: bunyi dan nomor catatan kaki terhadap **cetakan** LPMQ 2019
(label edisi tidak tampak di laman). **Yang harus dilakukan:** verifikasi
no. 31 ke cetakan/PDF resmi Kemenag 2019; catat catatan kaki sebagai tafsir,
bukan terjemahan; jangan jadikan penomoran catatan Depag lama sebagai penomoran
2019 (peringatan dari dossier 2:51–55 tentang qurai.rhadzor.id).

### D-32 — Halaman morfologi QAC per kata: 8 lokus terverifikasi langsung; sisanya kandidat
Halaman word-by-word QAC untuk 2:66, 2:67, 2:68, 2:69, dan 2:70 **terbuka tanpa
429** pada sesi ini — bentuk kata, wazan, dan label sintaksis (CONJ/V/P/N/REL/
PN/DEM/COND/INTG/LOC/EMPH/dll.) sudah terverifikasi. Halaman morfologi per
kata **terverifikasi untuk 8 lokus** via `wordmorphology.jsp` (lihat D-39):
(2:66:1) j-ʿ-l — "The verb's triliteral root is jīm ʿayn lām (ج ع ل)";
(2:66:2) n-k-l — "The noun's triliteral root is nūn kāf lām (ن ك ل)";
(2:67:9) dh-b-ḥ — "The verb's triliteral root is dhāl bā ḥā (ذ ب ح)";
(2:67:12) ʾ-kh-dh — "The verb's triliteral root is hamza khā dhāl (أ خ ذ)";
(2:68:15) f-r-ḍ — "The active participle's triliteral root is fā rā ḍād
(ف ر ض)"; (2:68:18) ʿ-w-n — "The noun's triliteral root is ʿayn wāw nūn
(ع و ن)"; (2:69:14) ṣ-f-r — "The adjective's triliteral root is ṣād fā rā
(ص ف ر)"; (2:70:11) sh-b-h — "The verb's triliteral root is shīn bā hā
(ش ب ه)". **79 token lainnya belum dibuka halaman morfologinya satu per satu**
— daftar 32 akar kandidat (§F) adalah kandidat, bukan putusan.
**Yang harus dilakukan:** verifikasi tiap akar kandidat lewat
`wordmorphology.jsp?location=(2:…:…)` (pola yang benar — lihat D-39) atau lewat
tautan kata pada halaman word-by-word QAC (yang mengarah ke
`qurandictionary.jsp?q=<akar>#(lokasi)`), satu per satu dengan jeda (jangan
paralel banyak sekaligus — pelajaran dari 429 pada dossier 2:36–40); bila halaman
morfologi tetap tidak terbuka, catat sebagai tidak terverifikasi dan jangan
nyatakan akar apa pun TERVALIDASI dari word-by-word saja (word-by-word memastikan
bentuk/wazan, bukan akar leksikal). Catatan teknis: kode akar QAC pada tautan
kamus memakai huruf Buckwalter (`*` untuk dhāl/ṡā', `$` untuk syīn, `E` untuk
ʿayn, `A` untuk hamzah) — mis. `q=*bH` = dh-b-ḥ, `q=$bh` = sh-b-h,
`q=$yA` = sh-y-ʾ — jangan salah baca sebagai akar Latin.

### D-33 — Bayna.co belum terverifikasi
Upaya membuka Bayna.co untuk 2:66 (`bayna.co/2/66`) menghasilkan **404** (pola
URL itu salah; laman muka `bayna.co/` menghasilkan **302** pengalihan); pola
URL Bayna yang benar tidak diketahui pada giliran ini. Tidak ada hitungan token
Bayna untuk 2:66–70. Status sama dengan dossier 2:26–30 s.d. 2:61–65 (Bayna
belum terverifikasi di semua rentang itu). **Yang harus dilakukan:** cari pola
URL Bayna yang benar (mis. lewat pencarian web atau tautan dari situs Bayna
sendiri), lalu silang-cek hitungan token 2:66–70 (QAC 87 = Quran.com 87 =
Tanzil 87); bila Bayna tidak dapat dibuka, catat sebagai tidak terverifikasi —
jangan jadikan ketiadaan Bayna sebagai selisih.

### D-34 — Batas perikop: 2:66 menutup episode Sabat, 2:67 membuka episode sapi betina, 2:70 berakhir di tengah episode
2:66 dibuka *fa-* (bukan *wa-idh*) dan merujuk kembali ke hukuman menjadi kera
2:65 — ayat ini menutup episode Sabat 2:65–2:66. Bila prototipe memotong perikop
di antara 2:65 dan 2:66 (mis. karena giliran dossier berganti di 2:66),
pengguna akan kehilangan sambungan "hukuman menjadi kera → dijadikan
peringatan". 2:67 membuka episode sapi betina yang berlanjut sampai 2:71 (dan
kisah pembunuhan yang diungkap lewat sapi itu sampai 2:73); prototipe jangan
menampilkannya sebagai episode yang selesai di 2:67. 2:68–2:70 satu rangkaian
tiga putaran pertanyaan dengan pembuka yang sama — jangan tampilkan ketiganya
sebagai pertanyaan yang tidak berhubungan. 2:70 berakhir di tengah episode —
jawabannya ada di 2:71; jangan potong tampilan di antara 2:70 dan 2:71.
**Yang harus dilakukan:** tampilkan 2:65–2:66 sebagai satu sambungan narasi
(hukuman → peringatan); tampilkan 2:67–2:71 sebagai satu episode sapi betina;
tampilkan 2:68–2:70 sebagai satu rangkaian pertanyaan; jangan potong perikop di
antara 2:70 dan 2:71 dalam tampilan prototipe; catat bahwa batas giliran
dossier (2:61–65 | 2:66–70) adalah batas kerja, bukan batas perikop.

### D-35 — Rukuk 9 = 2:62–2:71 — TERKONFIRMASI tiga saksi independen (naik dari dua saksi)
Bacaan langsung laman Bimas pada giliran ini: ayat 2:71 ditutup dengan 'ain
kecil **U+08D6 (ࣖ)** sesudah *yafʿalūn* — **terkonfirmasi** (dari JSON laman
Bimas; teks Arab Bimas 2:71 berakhir "…وَمَا كَادُوْا يَفْعَلُوْنَ ࣖ"). Ini
menutup rukuk 9 (2:62–2:71) dengan **tiga saksi independen**: Bimas 'ain kecil
+ Quran.com API `ruku_number` (9 untuk 2:62–2:71, **10 mulai 2:72** — dicek
langsung pada giliran ini) + AlQuranCloud `ruku` (9 untuk 2:62–2:71, 10 mulai
2:72). **Ini menaikkan status penutup rukuk 9 dari "dua saksi" (dossier
2:61–65) menjadi tiga saksi** — lihat D-40. Bukti penguat tambahan dari giliran
ini: pemindaian seluruh laman Bimas Al-Baqarah menemukan 'ain kecil U+08D6 di
akhir tepat **40 ayat** — daftarnya **identik** dengan yang dicatat dossier
2:61–65 (7, 20, 29, 39, 46, 59, 61, 71, 82, 86, 96, 103, 112, 121, 129, 141,
147, 152, 163, 167, 176, 182, 188, 196, 210, 216, 221, 228, 231, 235, 242, 248,
253, 257, 260, 266, 273, 281, 283, 286) — **tepat 40 instans, cocok dengan 40
rukuk tradisional surah Al-Baqarah**; tidak satu pun dari 2:66–70 memuat 'ain
kecil (sebagaimana mestinya — tidak ada batas rukuk di dalam rentang ini).
Tanzil txt-2 tidak memuat U+08D6 sama sekali (0× di seluruh berkas) — penanda
ini hanya ada di Bimas. Status hipotesis umum (semua 40 instans adalah penanda
akhir rukuk) tetap DRAF sampai dicek ke Mushaf Madinah cetak; tetapi untuk
instans 2:61 dan 2:71, korespondensi 'ain-kecil ↔ akhir-rukuk kini
terverifikasi tiga saksi independen. **Yang harus dilakukan:** catat 2:71
sebagai akhir rukuk 9 yang terverifikasi tiga saksi; verifikasi instans lain
ke Mushaf Madinah cetak sebelum hipotesis umum dinyatakan TERVALIDASI; pisahkan
penanda ini dari tanda waqf dalam tampilan (ia penanda struktur, bukan tanda
baca).

### D-36 — Redaksi ketiga: berbeda pada kelima ayat; tidak ada ayat yang berimpit seperti 2:63
Berbeda dengan rentang sebelumnya (2:63 berimpit dengan 2019 — lihat koreksi
koordinator atas D-45 dossier 2:61–65), resource 33 pada 2:66–70 **berbeda
dari 2019 pada kelima ayat**. Bukti pemisah resource 33 dari 2019 pada rentang
ini tetap pola sistematisnya: pembuka "Dan" (2:67), "Maka" tanpa koma (2:66),
"sapi betina" di tempat 2019 memakai "(sapi)" (2:67–2:70), "kuning cerah"
(2:69) vs "kuning tua" (2019), "menghendaki" (2:70) vs "menghendakinya"
(2019), "Maka kerjakanlah … !" dengan tanda seru (2:68) vs "Maka, kerjakanlah
… ." (2019), catatan kaki 1 pada 2:67 (bukan no. 31), dan penghilangan
"sebagai" (2:66) serta "termasuk" (2:67: "agar tidak menjadi orang-orang yang
bodoh" vs 2019 "agar tidak termasuk orang-orang yang jahil"). **Yang harus
dilakukan:** catat pola ini sebagai alat uji redaksi ketiga untuk rentang ini;
jangan perbaiki diam-diam bila mengutip resource 33 (kutip apa adanya dengan
label); jangan jadikan redaksi yang memuat pola ini sebagai saksi 2019; ingat
bahwa pada rentang ini tidak ada pengecualian seperti 2:63 — kelima ayat
berbeda.

### D-37 — Status tafsir ketiga mufasir untuk 2:66–70: BELUM DIPERIKSA pada giliran validasi ini
Teks langsung Hamka (*Tafsir Al-Azhar*), Quraish Shihab (*Tafsir Al-Mishbah*),
dan Kemenag (*Al-Qur'an dan Tafsirnya* tahlili/ringkas) untuk 2:66–70 **tidak
dibaca pada sesi validasi ini** — bukan tugas validasi. Tim tafsir harus
membacanya langsung dan mencatat jilid/halaman cetak (D-07). Yang dapat dicatat
dari sisi validasi: (a) muatan `tafsirShort` untuk kelima ayat ada di JSON laman
Bimas (kepala teks terekam pada Log) — subagen tafsir dapat mengekstraknya
(D-24); (b) topik-topik yang wajib disajikan sebagai pluralitas berlabel ada di
D-16 s.d. D-20; (c) paralelisme dalam rentang yang wajib dirujuk ada di D-21;
(d) bila ada uraian tafsir yang kosong (seperti Al-Mishbah 2:61, 2:63–2:65 pada
dossier sebelumnya), TIDAK BOLEH diisi dari tafsir lain. **Yang harus
dilakukan:** tim tafsir membaca ketiga tafsir langsung untuk 2:66–70 dan
mencatat edisi cetak/jilid/halaman; sampai saat itu perbandingan tafsir pada
rentang ini dinyatakan BELUM ADA (bukan timpang, bukan lengkap) di prototipe.

### D-38 — Ayat terpanjang: 2:61 (59 token) tetap terpanjang; klaim dossier 2:61–65 tetap berlaku
2:68 = **23 token** adalah ayat terpanjang pada rentang ini — jauh di bawah
2:61 (59 token). Klaim dossier 2:61–65 ("2:61 (59 token) adalah ayat terpanjang
sejauh ini dalam pekerjaan dossier Juz 1") **tetap berlaku** sampai 2:70.
Kumulatif token Juz 1 s.d. 2:70 = 1.085 token
(36+56+60+78+101+119+80+70+51+66+67+91+123+87). **Yang harus dilakukan:**
koordinator tidak perlu memperbarui klaim "ayat terpanjang" pada giliran ini;
prototipe yang menampilkan statistik panjang ayat harus memakai angka 59 untuk
2:61 dan 23 untuk 2:68; jangan jadikan panjang 2:68 sebagai pola (ayat
berikutnya 2:69–2:70 hanya 18/17 token).

### D-39 — Rute `wordmorphology.jsp` dikonfirmasi ulang pada rentang ini (8 lokus, tanpa 429)
Putusan D-39 dossier 2:61–65 (`wordmorphology.jsp` benar, `morphology.jsp`
salah, `qurandictionary.jsp` rute ketiga yang sah) **dikonfirmasi ulang pada
giliran ini dengan uji langsung pada 8 lokus**: (2:66:1) j-ʿ-l, (2:66:2) n-k-l,
(2:67:9) dh-b-ḥ, (2:67:12) ʾ-kh-dh, (2:68:15) f-r-ḍ, (2:68:18) ʿ-w-n,
(2:69:14) ṣ-f-r, (2:70:11) sh-b-h — **kedelapannya terbuka tanpa 429 dan
menyatakan akarnya secara eksplisit** ("The verb's / noun's / adjective's /
active participle's triliteral root is …"); tidak satu pun mengembalikan halaman
muka QAC. **Yang harus dilakukan:** tim anotasi memakai `wordmorphology.jsp`
(atau tautan kata word-by-word → `qurandictionary.jsp`) untuk verifikasi akar;
jangan memakai `morphology.jsp` untuk lokus per kata; verifikasi 79 token
tersisa pada rentang ini tetap tugas anotasi (lihat D-32).

### D-40 — Koreksi lintas-dossier (dari validasi, bagian (4))
1. **Penutup rukuk 9 (2:71) naik dari dua saksi menjadi tiga saksi.**
   Dossier 2:61–65 mencatat rukuk 9 = 2:62–2:71 "terkonfirmasi dua saksi
   (Bimas 'ain kecil di akhir 2:71 + AlQuranCloud; Quran.com belum dicek untuk
   2:71)". Pada giliran ini Quran.com API dicek langsung: `ruku_number` 9
   untuk 2:71 dan 10 untuk 2:72 — maka penutup rukuk 9 kini **terkonfirmasi
   tiga saksi independen**. Koordinator: perbarui status rukuk 9 di dossier
   2:61–65 (dan di standar/prototipe bila ditampilkan) dari "dua saksi"
   menjadi "tiga saksi".
2. **Catatan kaki no. 12 pada 2:29 masih belum dicatat di dossier 2:26–30.**
   Butir ini dibawa dari D-40 dossier 2:61–65 dan **tetap terbuka** — tidak
   ada pemeriksaan baru pada giliran ini. Koordinator: tambahkan catatan kaki
   no. 12 (2:29) ke dossier 2:26–30 sebagai tafsir, bukan terjemahan;
   verifikasi ke cetakan 2019.
3. **Klaim "ayat terpanjang" dossier 2:61–65 tetap berlaku.** 2:61 (59 token)
   tetap ayat terpanjang sejauh ini sampai 2:70 (ayat terpanjang rentang ini
   2:68, 23 token). Tidak ada pembaruan cakupan yang diperlukan pada giliran
   ini (lihat D-38).
4. **Koreksi koordinator atas D-45 dossier 2:61–65 (2:63 resource 33 "identik")
   sudah dicatat dan tidak berubah.** Pada giliran ini tidak ada ayat yang
   berimpit antara resource 33 dan 2019 (kelima ayat berbeda — lihat D-36),
   sehingga tidak ada kasus baru yang memerlukan koreksi serupa. Koordinator:
   pastikan dossier 2:61–65 memuat koreksi "2:63 paling dekat, tetapi tidak
   identik" (bukan "identik").

### D-41 — Saksi halaman digital kedua/ketiga
Halaman Mushaf Madinah (2:66–69 hlm. 10; 2:70 hlm. 11) didukung dua saksi API
yang sepakat (Quran.com API dan AlQuranCloud). Saksi digital kedua/ketiga
(mis. mushaf digital lain atau situs tafsir dengan penomoran halaman) **gagal
diperoleh** untuk rentang ini — upaya membuka tartil.id dan muslimkita.id
tidak dilakukan pada giliran ini (lihat D-30). **Yang harus dilakukan:**
verifikasi halaman mushaf (10 untuk 2:66–69, 11 untuk 2:70) ke Mushaf Madinah
cetak sebelum menampilkan angka apa pun; bila saksi digital tambahan diperoleh,
catat kesepakatannya.

### D-42 — Waqf U+06D7 di dalam berkas Tanzil: 0× pada rentang ini (kebalikan dari 2:61)
Tanzil memakai U+06D7 (ۗ) **0×** pada 2:66–70 — bandingkan 2:61 yang memakai
U+06D7 ×3 di dalam berkas Tanzil sendiri (dossier 2:61–65, D-42). Tanzil pada
rentang ini hanya memakai U+06D6 ×3 dan U+06DA ×2. Ini menegaskan putusan
D-42: generalisasi "Tanzil memakai ۖ/ۚ, Bimas memakai ۗ" sudah batal — dan
generalisasi sebaliknya ("Tanzil memakai ۗ") juga salah. Pemetaan codepoint
waqf harus dinyatakan **per ayat**, bukan per mushaf. **Yang harus dilakukan:**
nyatakan codepoint waqf per ayat pada tiap rentang (di sini: 2:66 ×0, 2:67
U+06D6 ×2, 2:68 U+06DA ×1 + U+06D6 ×1, 2:69 U+06DA ×1, 2:70 ×0); jangan
generalisasi codepoint per mushaf.

### D-43 — Tatweel 0× pada rentang ini (deret antar-rentang kini 0/4/1/1/1/0/0/5/0)
Hitungan programatis dari berkas Tanzil asli: tatweel **0×** pada 2:66–70 —
rentang ketiga yang tatweel-nya 0 sesudah 2:51–55 dan 2:56–60, dan rentang
pertama yang 0 sesudah rentang 5× (2:61–65). Quran.com menambahkan tatweel
pada rentang ini (+5) meskipun Tanzil-nya 0 — jadi "tatweel 0" pada Tanzil
tidak berarti "tatweel 0" pada Quran.com (lihat D-26). **Yang harus dilakukan:**
catat deret tatweel antar-rentang sebagai bukti ketidakmerataan, bukan sebagai
pola; jangan jadikan "0 tatweel" sebagai ciri rentang ini tanpa menyebut
bahwa Quran.com menambahkan 5 tatweel pada ayat yang sama.

### D-44 — Medan `arab` JSON laman Bimas ≠ teks Arab HTML
Medan `arab` pada JSON yang tertanam di laman Bimas TIDAK sama dengan teks Arab
HTML yang dirender (pola yang sama seperti dossier 2:61–65, D-44) — pada
giliran ini ekstraksi dilakukan dari muatan JSON (RSC payload) dan hasilnya
dicocokkan dengan hitungan codepoint yang dilaporkan; perbedaan ortografi
Bimas vs Tanzil yang dilaporkan di sini berasal dari medan JSON itu. Bila
prototipe atau tim lain membaca laman Bimas, mereka harus menyatakan medan
mana yang dipakai (JSON atau HTML render) — keduanya dapat berbeda.
**Yang harus dilakukan:** tetapkan satu medan Bimas sebagai acuan ortografi
Bimas (disarankan: medan JSON yang terstruktur, dengan catatan bahwa ia bukan
teks Utsmani Tanzil); jangan pakai JSON Bimas sebagai saksi ortografi Tanzil.

### D-45 — Konflik cakupan verifikasi morfologi: anotasi mengklaim 53 dari 56 lokus terbuka, validasi hanya memverifikasi 8 lokus langsung (rekonsiliasi koordinator)

Tim anotasi melaporkan 53 dari 56 lokus berkonten berhasil dibuka lewat
`wordmorphology.jsp` (HTTP 200, kalimat akar diekstrak) — hanya 3 lokus
2:69 yang gagal karena 429 (M-02). Tim validasi, pada giliran yang sama,
hanya membuka 8 lokus secara langsung dan menyatakan kedelapannya
berhasil (2:66:1 j-ʿ-l; 2:66:2 n-k-l; 2:67:9 dh-b-ḥ; 2:67:12 ʾ-kh-dh;
2:68:15 f-r-ḍ; 2:68:18 ʿ-w-n; 2:69:14 ṣ-f-r; 2:70:11 sh-b-h) — 79 token
sisanya dicatat sebagai kandidat DRAF (D-32). Kedua tim
sepakat atas angka akhirnya (32 akar, 31 TERVALIDASI + a-l-h DRAF) dan
atas rute yang benar (`wordmorphology.jsp`, dikonfirmasi ulang sesi ini),
tetapi **cakupan bukti di balik label TERVALIDASI berbeda**. Ini butir
yang sama dengan D-47 dossier 2:61–65. **Yang harus dilakukan:** label
TERVALIDASI 31 akar pada rentang ini tidak boleh dikutip sebagai putusan
final sebelum verifikasi ulang manusia atas lokus-lokusnya lewat tautan
kata pada halaman word-by-word QAC; bila manusia hanya sempat memeriksa
sebagian, catat lokus mana yang sudah diperiksa dan mana yang belum.

## §8 — Berkas kerja

Berkas kerja keempat subagen tersimpan terpisah di folder yang sama
(`workspace/goals/qur-an-corpus-lab/hidden_files/`):

- `dossier-teks-terjemahan-qs-2-66-70.md` — teks & terjemahan (645 baris;
  ringkasan eksekutif, §1 metadata, §2 standar edisi, §3 teks per ayat,
  §4 encoding, §5 waqf, §6 hitungan token, §7 daftar T-01 s.d. T-18,
  §8 catatan untuk tim lain).
- `anotasi-al-baqarah-2-66-70.md` — anotasi kata (463 baris; sumber dan
  metode, hitungan token, tabel anotasi per token, daftar akar, catatan
  morfologi dan iʿrab, kemunculan pertama, daftar M-01 s.d. M-12, rekap).
- `tafsir-al-baqarah-2-66-70.md` — perbandingan tafsir (809 baris;
  ringkasan eksekutif, sumber yang dibaca, makna leksikal, perbandingan
  per ayat, pola umum, topik sensitif, asbabun nuzul, daftar F-01 s.d.
  F-16, catatan untuk koordinator).
- `validasi-al-baqarah-2-66-70.md` — validasi independen (1.379 baris;
  ringkasan eksekutif, teks acuan, daftar periksa per kategori (1),
  daftar V-01 s.d. V-44, (3) qiraat, (4) koreksi lintas-dossier, log).

### Pemetaan nomor lokal ke nomor D global

### Pemetaan T (teks & terjemahan)

| Nomor lokal | Pemetaan D |
|---|---|
| T-01 | D-05 |
| T-02 | D-02 |
| T-03 | D-04 |
| T-04 | D-11 |
| T-05 | D-35 |
| T-06 | D-11 |
| T-07 | D-26 |
| T-08 | D-03, D-27 |
| T-09 | D-31 |
| T-10 | D-31 (catatan kaki; isi catatan kaki res 33/20 tidak tercakup butir D khusus) |
| T-11 | D-36 |
| T-12 | D-05 |
| T-13 | D-21 |
| T-14 | D-21 |
| T-15 | D-05 |
| T-16 | D-19 |
| T-17 | D-32, D-33 |
| T-18 | D-10 |

### Pemetaan M (anotasi kata)

| Nomor lokal | Pemetaan D |
|---|---|
| M-01 | D-06 |
| M-02 | D-06/D-11 |
| M-03 | D-06/D-11 |
| M-04 | D-33 |
| M-05 | D-11 |
| M-06 | D-04 |
| M-07 | D-04/D-11 |
| M-08 | D-11 |
| M-09 | D-11 |
| M-10 | D-11 |
| M-11 | D-06 |
| M-12 | D-06 |

### Pemetaan F (perbandingan tafsir)

| Nomor lokal | Pemetaan D |
|---|---|
| F-01 | D-07 |
| F-02 | D-07 |
| F-03 | D-07, D-24 |
| F-04 | D-37 |
| F-05 | D-07 |
| F-06 | D-16 |
| F-07 | D-16 |
| F-08 | D-18 |
| F-09 | D-19 |
| F-10 | D-20 |
| F-11 | D-09 |
| F-12 | D-08 |
| F-13 | D-07 |
| F-14 | D-16 |
| F-15 | D-07 |
| F-16 | D-07 |

### Pemetaan V (validasi)

V-01 s.d. V-44 dipetakan 1:1 ke D-01 s.d. D-44 (lihat §7).

## §9 — Rekonsiliasi antar-berkas kerja + ringkasan eksekutif

### §9.1 — Konflik yang direkonsiliasi koordinator

1. **Token berkonten 56 vs 56 (konvensi nama diri).** Anotasi: 56
   berkonten + 30 fungsi + 1 nama diri (*Mūsā*, 2:67:3) = 87. Validasi:
   56 berkonten berakar + 31 fungsi = 87 — validasi memasukkan *Mūsā*
   ke hitungan berkonten, anotasi memisahkannya sebagai nama diri.
   Dipakai konvensi anotasi (56+30+1), konsisten dengan dossier
   2:61–65 (73+47+3); angka validasi dicatat sebagai varian penghitungan
   yang sama, bukan selisih substansi. Total token 87 tidak diperselisihkan
   (QAC = Quran.com = Tanzil, selisih 0).
2. **Akar 32 vs cakupan verifikasi (lihat D-45).** Anotasi dan validasi
   sepakat 32 akar berbeda / 33 lema / 31 TERVALIDASI + a-l-h DRAF.
   Yang diperselisihkan hanya cakupan bukti: anotasi 53/56 lokus
   terbuka, validasi 8 lokus dibuka langsung. Diputuskan: angka akar
   dipakai dengan caveat D-45 — label TERVALIDASI bukan putusan final
   sebelum verifikasi ulang manusia.
3. **Klasifikasi *bayna* dan *khalfa* (M-03).** Tim anotasi menemukan
   halaman morfologi QAC mengakar *bayna* (b-y-n, 2:66:4 dan 2:68:19)
   dan *khalfa* (kh-l-f, 2:66:7) sebagai adverb lokatif berakar,
   sehingga dihitung berkonten — menyimpang dari preseden M-05 dossier
   2:61–65 (*ʿinda*, *fawqa* sebagai fungsi). Preseden itu perlu
   diperiksa ulang dan diputuskan di tingkat standar. Bila *bayna*
   diputuskan fungsi, hitungan menjadi 54 berkonten / 32 fungsi, total
   tetap 87, dan jumlah akar berkurang 2 (b-y-n, kh-l-f). Sampai
   diputuskan, angka dossier ini memakai konvensi anotasi (56+30+1)
   dengan catatan ini.
4. **Waqf: "berbeda pada 4 dari 5 ayat" vs "posisi tidak sepakat pada
   2 ayat".** Tim teks mencatat waqf Tanzil vs Bimas berbeda pada 4
   dari 5 ayat; tim validasi (D-27) mencatat posisi tidak sepakat pada
   2:68 dan 2:70 saja, sepakat pada 2:66/2:67/2:69. Keduanya benar
   dengan ukuran berbeda: **posisi** berbeda pada 2 ayat (2:68 Bimas
   +1 sesudah *bikr*; 2:70 Bimas +2 sesudah *hiya* dan *ʿalainā*),
   sedangkan **codepoint** berbeda pada 4 ayat (2:67 dan 2:69
   posisinya sama tetapi Tanzil ۖ/ۚ dinormalkan Bimas menjadi ۗ; 2:66
   sepakat tanpa waqf). Dipakai rumusan ini di ringkasan eksekutif.
5. **QAC word-by-word: tim teks gagal, tim anotasi/validasi berhasil
   (T-17).** Tim teks melaporkan laman word-by-word QAC mengembalikan
   halaman generik yang sama (40.928 byte) tanpa konten ayat — bukan
   429. Tim anotasi dan tim validasi pada giliran yang sama berhasil
   membuka halaman word-by-word (verse=66 memuat 2:66+2:67, verse=68
   memuat 2:68+2:69, verse=70 memuat 2:70) dan tautan
   wordmorphology-nya tanpa 429. Diputuskan: T-17 **ditutup untuk
   keperluan hitungan token dan akar** (hitungan token sudah disilang-cek
   Tanzil vs Quran.com; akar diserahkan ke tim morfologi yang berhasil
   membuka halamannya). Perbedaan ini dicatat sebagai ketidakstabilan
   akses QAC antar-sesi, bukan sebagai sengketa sumber.
6. **Kemenag ringkas 2:68 kosong (F-04).** Dua upaya baca terhenti 429
   dan tidak diulang. Poin ringkas 2:68 tetap KOSONG/DRAF dan **tidak
   boleh diisi dari versi tahlili**. Tindak lanjut: baca ulang setelah
   batas laju reda (satu-satunya tindak lanjut tafsir yang tertinggal
   dari giliran ini).
7. **Kolom Arab otoritatif adalah §3 (Tanzil).** Tabel anotasi memakai
   gaya tampilan QAC/Quran.com; tatweel tambahan Quran.com (2:66 +2,
   2:67 +1, 2:69 +1, 2:70 +1) tidak boleh disalin. Pengecualian yang
   dicatat: 2:68 identik byte-per-byte antara Quran.com `text_uthmani`
   dan Tanzil — pertama kalinya dalam pekerjaan dossier Juz 1.
8. **Batas perikop (D-34).** 2:66 menutup episode Sabat (jangan
   dipisahkan dari 2:65 di prototipe); 2:67 membuka episode sapi
   betina yang berlanjut sampai 2:73; 2:70 berakhir di tengah episode
   (jawaban keempat di 2:71). Batas giliran dossier 2:61–65 | 2:66–70
   adalah batas kerja, bukan batas perikop.

### §9.2 — Koreksi lintas-dossier (dari validasi, bagian (4))

1. **Rukuk 9 = 2:62–2:71 naik dari dua saksi menjadi tiga saksi** (lihat D-35,
   D-40 butir 1): Quran.com API dicek langsung pada giliran ini —
   `ruku_number` 9 untuk 2:71 dan 10 mulai 2:72. Koordinator: perbarui status
   rukuk 9 di dossier 2:61–65 dari "dua saksi" menjadi "tiga saksi".
2. **Catatan kaki no. 12 pada 2:29 masih belum dicatat di dossier 2:26–30**
   (lihat D-40 butir 2) — tetap terbuka sejak dossier 2:61–65.
3. **Klaim "ayat terpanjang" dossier 2:61–65 tetap berlaku** (2:61, 59 token;
   lihat D-38) — tidak ada pembaruan cakupan pada giliran ini.
4. **Kumulatif token Juz 1 s.d. 2:70 = 1.085** (998 s.d. 2:65 + 87 pada
   rentang ini). Hitungan kumulatif 998 dari dossier 2:61–65 sudah diperiksa
   ulang dari angka-angka dossier 2:1–5 s.d. 2:56–60
   (36+56+60+78+101+119+80+70+51+66+67+91+123 = 998) — **cocok, tidak ada
   koreksi aritmetika**.
5. **Tidak ada koreksi lain atas dossier 2:61–65 yang ditemukan pada giliran
   ini.** Secara khusus: klaim "2:61 (59 token) ayat terpanjang" tetap benar;
   daftar 40 instans 'ain kecil Bimas identik dengan yang dicatat dossier
   2:61–65; klaim "rub' ke-4 hizb 1 berlanjut sampai 2:65; rub' berikutnya di
   2:75" konsisten dengan temuan rentang ini (rub' ۞ pada 2:75 di berkas
   Tanzil, `hizbQuarter` 4 untuk 2:66–70).

### §9.3 — Ringkasan angka akhir (terverifikasi giliran ini)

- **Token: 87** (2:66 = 9; 2:67 = 20; 2:68 = 23; 2:69 = 18; 2:70 = 17).
  QAC = Quran.com API v4 = Tanzil, selisih 0. Bayna.co belum
  terverifikasi (404). Kumulatif Juz 1 s.d. 2:70 = **1.085 token**
  (36+56+60+78+101+119+80+70+51+66+67+91+123+87 = 1.085; kumulatif 998
  s.d. 2:65 diperiksa ulang dan cocok, tidak ada koreksi aritmetika).
- **Akar: 32 akar berbeda, 33 lema; 31 TERVALIDASI, 1 DRAF warisan**
  (a-l-h *Allāh*, 3 kemunculan). Komposisi token: 56 berkonten + 30
  fungsi tanpa akar + 1 nama diri (*Mūsā*) = 87. Tidak ada akar DRAF
  baru; 3 lokus 2:69 DRAF-lokus karena 429 (M-02). Caveat cakupan: D-45.
  Klasifikasi *bayna*/*khalfa* menunggu keputusan standar (M-03).
- **Teks Arab:** kelima ayat exact byte-per-byte terhadap berkas Tanzil
  v1.1 asli (SHA-256 identik); panjang karakter 92/178/177/153/132.
  Tatweel 0× (deret 0/4/1/1/1/0/0/5/0); dagger alif 7; alif waslah 10;
  maddah U+0653 5; mīm kecil iqlab U+06E2 ×1; nol kecil 6; ṣilah
  U+06E6 ×1, U+06E5 ×2; alif maqṣūrah 3; waqf U+06D6 ×3 + U+06DA ×2 +
  U+06D7 ×0; rub' ۞ ×0 pada rentang ini.
- **Mushaf:** 2:66–69 hlm. 10; 2:70 hlm. 11 (DRAF sampai cek cetak).
  Rukuk 9 = 2:62–71 (tiga saksi). Rub' ke-4 hizb 1 berlanjut; rub'
  berikutnya di 2:75.
- **Tafsir:** Hamka lengkap; Al-Mishbah teks langsung lengkap (5/5);
  Kemenag tahlili lengkap (5/5); Kemenag ringkas lengkap kecuali 2:68
  (kosong, 429).
- **DRAF gabungan: D-01 s.d. D-45.** Qiraat selain Ḥafṣ seluruhnya DRAF.

### §9.4 — Log verifikasi sesi ini (2026-11-30, UTC)

- Berkas Tanzil `/tmp/tanzil-uthmani.txt` dicek: SHA-256
  `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`,
  6.266 baris — identik dengan dossier 2:26–30 s.d. 2:61–65.
- Ekstraksi programatis 2:66–70 dari berkas Tanzil (Python): panjang karakter
  92/178/177/153/132; token pisah-spasi minus penanda waqf berdiri sendiri
  9/20/23/18/17 = 87; hitungan codepoint per ayat (tatweel 0, dagger alif 7,
  alif waslah 10, maddah U+0653 5, mīm kecil iqlab 1, nol kecil 6, ṣilah
  U+06E6 1, ṣilah U+06E5 2, alif maqṣūrah 3, waqf U+06D6 3 + U+06DA 2 +
  U+06D7 0); rub' ۞ pada 2:60 dan 2:75 (bukan pada rentang ini).
- Quran.com API v4 (diambil langsung 2026-11-30): `by_key/2:66…70?words=true&
  translations=33,20&fields=text_uthmani` — kata mentah 10/21/24/19/18, minus
  penanda akhir ayat = 9/20/23/18/17; `page_number` 10/10/10/10/11;
  `ruku_number` 9 untuk kelimanya; `rub_el_hizb_number` 4 untuk kelimanya;
  `by_page/10` = 2:62–2:69, `by_page/11` = 2:70–2:76; `by_key/2:71`
  `ruku_number` 9 dan `by_key/2:72` `ruku_number` 10; `text_uthmani`
  dibandingkan codepoint-per-codepoint dengan Tanzil (2:68 identik; 2:66 +2,
  2:67 +1, 2:69 +1, 2:70 +1 tatweel).
- AlQuranCloud API (diambil langsung 2026-11-30): `surah/2` — `page` 10 untuk
  2:66–69, 11 untuk 2:70–71; `ruku` 9 untuk 2:66–71; `hizbQuarter` 4 untuk
  2:66–71; `id.indonesian` (pra-2019) dan `en.sahih` untuk 2:66–70 diambil
  lengkap.
- Laman Bimas `bimasislam.kemenag.go.id/al-quran/al-baqarah` (diunduh ulang via
  curl 2026-11-30, 200 OK, 1.081.605 byte; ukuran sama persis dengan salinan
  yang dipakai dossier 2:31–35 s.d. 2:61–65) — kolom Arab Bimas, transliterasi,
  terjemahan Indonesia, catatan kaki no. 31, dan kepala `tafsirShort` untuk
  2:66–70 diekstrak dari muatan JSON (RSC payload) laman; 0 kemunculan string
  "2019" / "Penyempurnaan" / "LPMQ" pada laman; pemindaian 'ain kecil U+08D6
  pada laman menghasilkan tepat 40 ayat (daftar identik dengan dossier
  2:61–65).
- QAC (diambil langsung 2026-11-30, tanpa 429): `wordbyword.jsp?chapter=2&
  verse=66` (memuat 2:66+2:67, 29 tautan wordmorphology), `verse=68` (memuat
  2:68+2:69, 41 tautan), `verse=70` (memuat 2:70, 17 tautan) — total 87 token,
  32 akar berbeda, 56 berkonten + 31 fungsi; `wordmorphology.jsp?location=(…)`
  dibuka langsung untuk 8 lokus (2:66:1, 2:66:2, 2:67:9, 2:67:12, 2:68:15,
  2:68:18, 2:69:14, 2:70:11) — kedelapannya terbuka dan menyatakan akarnya.
- Bayna.co: laman muka 302, `bayna.co/2/66` 404 — pola URL benar tidak
  diketahui, belum terverifikasi.
- Teks Arab (Tanzil) pada bagian "Teks acuan" dicek ulang secara programatik
  sesudah penulisan terhadap berkas Tanzil asli (lihat hasil di bawah).
