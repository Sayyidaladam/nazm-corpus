# Dossier Terverifikasi — Prototipe Korpus Al-Baqarah, QS 2:1–5

Disusun oleh koordinator tim riset dari 4 subagen: (1) teks & terjemahan, (2) anotasi kata, (3) perbandingan tafsir, (4) validasi. Bahasa Indonesia. Standar sama seperti dossier Al-Fatihah.

## 1. Metadata surah

- Surah ke-2, Al-Baqarah ("Sapi Betina"), **Madaniyah**, **286 ayat** total, Juz 1–3.
- QS 2:1–5 berada di **Juz 1, halaman 2 Mushaf Madinah**.
- Penomoran Mushaf Madinah, riwayat Hafs 'an 'Asim.
- **Basmalah bukan ayat bernomor di Al-Baqarah** (berbeda dengan Al-Fatihah, di mana basmalah dihitung ayat 1). Pada Tanzil v1.1 basmalah tercatat sebagai atribut `bismillah` pada ayat 1. Pola Al-Fatihah tidak boleh disalin mentah-mentah.
- Tidak ada klaim "pertama" atau urutan turun dalam dossier ini. Satu sumber sekunder (tartil.app) mencantumkan Al-Baqarah sebagai "revelation order 87" — angka dari satu daftar tartib nuzul, daftar lain bisa berbeda; klaim "surah pertama yang diturunkan di Madinah" juga beredar tanpa rujukan spesifik. Keduanya DRAF (lihat D-08).

## 2. Standar edisi yang dipakai

- **Teks Arab Utsmani:** Tanzil Project, *Tanzil Quran Text (Uthmani, Version 1.1)*, CC BY 3.0 — https://tanzil.net/download/
- **Transliterasi & terjemahan Indonesia:** Bimas Islam Kemenag RI, *Al-Qur'an dan Terjemahannya: Edisi Penyempurnaan 2019* (LPMQ; kajian 2016–2019), standar transliterasi SKB 1987 (SKB No. 158/1987 dan No. 0543b/U/1987). Tanda (i)/(a)/(u) adalah penanda waqaf Kemenag.
- **Terjemahan Inggris:** Saheeh International.
- **Sumber morfologi:** Quranic Arabic Corpus Leeds (QAC), disilang-cek dengan QuranBench dan hitungan kata Bayna.co.

## 3. Teks per ayat

### QS 2:1
- **Arab (Tanzil Utsmani v1.1):** الٓمٓ
- **Transliterasi (Kemenag):** Alif lām mīm.
- **Terjemahan Indonesia (Kemenag 2019):** Alif Lām Mīm.
- **Terjemahan Inggris (Saheeh International):** Alif, Lam, Meem.
- **Catatan:** Huruf-huruf muqatta'ah — statusnya huruf, bukan kata biasa. Penafsirannya beragam (ikhtilaf); dossier ini tidak memberi satu tafsir pasti. Tafsir Kemenag mencatat makna huruf-huruf pembuka seperti ini hanya Allah yang tahu; ada pendapat bahwa huruf-huruf itu nama surah, ada pula yang berpendapat gunanya untuk menarik perhatian atau menunjukkan mukjizat Al-Qur'an.

### QS 2:2
- **Arab:** ذَٰلِكَ ٱلْكِتَـٰبُ لَا رَيْبَ ۛ فِيهِ ۛ هُدًۭى لِّلْمُتَّقِينَ
- **Transliterasi:** Żālikal-kitābu lā raiba fīh(i), hudal lil-muttaqīn(a).
- **Terjemahan Indonesia:** Kitab (Al-Qur'an) ini tidak ada keraguan di dalamnya; (ia merupakan) petunjuk bagi orang-orang yang bertakwa,
- **Terjemahan Inggris:** This is the Book about which there is no doubt, a guidance for those conscious of Allah -

### QS 2:3
- **Arab:** ٱلَّذِينَ يُؤْمِنُونَ بِٱلْغَيْبِ وَيُقِيمُونَ ٱلصَّلَوٰةَ وَمِمَّا رَزَقْنَـٰهُمْ يُنفِقُونَ
- **Transliterasi:** Al-lażīna yu'minūna bil-gaibi wa yuqīmūnaṣ-ṣalāta wa mimmā razaqnāhum yunfiqūn(a).
- **Terjemahan Indonesia:** (yaitu) orang-orang yang beriman pada yang gaib, menegakkan salat, dan menginfakkan sebagian rezeki yang Kami anugerahkan kepada mereka,
- **Terjemahan Inggris:** Who believe in the unseen, establish prayer, and spend out of what We have provided for them,

### QS 2:4
- **Arab:** وَٱلَّذِينَ يُؤْمِنُونَ بِمَآ أُنزِلَ إِلَيْكَ وَمَآ أُنزِلَ مِن قَبْلِكَ وَبِٱلْـَٔاخِرَةِ هُمْ يُوقِنُونَ
- **Transliterasi:** Wal-lażīna yu'minūna bimā unzila ilaika wa mā unzila min qablik(a), wabil-ākhirati hum yūqinūn(a).
- **Terjemahan Indonesia:** dan mereka yang beriman pada (Al-Qur'an) yang diturunkan kepadamu (Nabi Muhammad) dan (kitab-kitab suci) yang telah diturunkan sebelum engkau dan mereka yakin akan adanya akhirat.
- **Terjemahan Inggris:** And who believe in what has been revealed to you, [O Muhammad], and what was revealed before you, and of the Hereafter they are certain [in faith].

### QS 2:5
- **Arab:** أُو۟لَـٰٓئِكَ عَلَىٰ هُدًۭى مِّن رَّبِّهِمْ ۖ وَأُو۟لَـٰٓئِكَ هُمُ ٱلْمُفْلِحُونَ
- **Transliterasi:** Ulā'ika 'alā hudam mir rabbihim wa ulā'ika humul-mufliḥūn(a).
- **Terjemahan Indonesia:** Merekalah yang mendapat petunjuk dari Tuhannya dan mereka itulah orang-orang yang beruntung.
- **Terjemahan Inggris:** Those are upon [right] guidance from their Lord, and it is those who are the successful.

### Catatan encoding Arab (jangan dinormalisasi sembarangan)
1. Tanzil v1.1 memakai tatweel (U+0640) + dagger alif (U+0670), mis. ٱلْكِتَـٰبُ, رَزَقْنَـٰهُمْ, أُو۟لَـٰٓئِكَ. Tampilan lain (Tartil, quran.com) memakai dagger alif tanpa tatweel — tampak sama di sebagian besar font, tetapi codepoint-nya berbeda.
2. Tanzil v1.1 mempertahankan tanda waqaf/tanda kecil yang dihilangkan tampilan yang disederhanakan: ۛ sesudah رَيْبَ dan فِيهِ (2:2), tanda kecil pada هُدًۭى (2:2 dan 2:5), serta ۖ sesudah رَّبِّهِمْ (2:5).
3. Tampilan Arab di situs Bimas Islam memakai ortografi yang disederhanakan/standar Indonesia (mis. ذٰلِكَ الْكِتٰبُ, اُولٰۤىِٕكَ) — bukan teks Utsmani Tanzil; teks Arab Bimas tidak boleh disalin ke kolom Arab dossier.
4. Pada 2:4, Tanzil menulis وَبِٱلْـَٔاخِرَةِ (dengan tatweel sebelum hamzah); Bimas menulis وَبِالْاٰخِرَةِ — perbedaan ortografis/encoding, bukan perbedaan bacaan.

## 4. Anotasi kata

### Hitungan token (tokenisasi QAC; sama persis dengan hitungan Bayna.co)

| Ayat | Token | Jumlah |
|---|---|---|
| 2:1 | 2:1:1 | **1** — Alif Lām Mīm |
| 2:2 | 2:2:1–2:2:7 | **7** |
| 2:3 | 2:3:1–2:3:8 | **8** |
| 2:4 | 2:4:1–2:4:12 | **12** |
| 2:5 | 2:5:1–2:5:8 | **8** |
| **Total** | | **36 token** |

Rekap: 36 token = 19 kemunculan kata penting teranotasi (16 lema) + 16 token fungsi tanpa akar + 1 token khusus (Alif Lām Mīm, QAC: INL — Quranic initials, bukan kata biasa, tidak diberi akar).

### Kata penting teranotasi (16 lema, 19 kemunculan)

| No | Arab | Transliterasi (Kemenag) | Posisi | Akar | Arti | Status |
|---|---|---|---|---|---|---|
| 1 | الْكِتَابُ | al-kitāb | 2:2:2 | ك ت ب (k-t-b) | kitab; Al-Qur'an | TERVALIDASI |
| 2 | رَيْبَ | raiba | 2:2:4 | ر ي ب (r-y-b) | keraguan, kebimbangan | TERVALIDASI |
| 3 | هُدًى | hudan | 2:2:6; 2:5:3 | ه د ي (h-d-y) | petunjuk | TERVALIDASI |
| 4 | الْمُتَّقِينَ | al-muttaqīn | 2:2:7 | و ق ي (w-q-y) | orang-orang yang bertakwa | TERVALIDASI |
| 5 | يُؤْمِنُونَ | yu'minūn | 2:3:2; 2:4:2 | ء م ن (a-m-n) | mereka beriman | TERVALIDASI |
| 6 | الْغَيْبِ | al-gaib | 2:3:3 | غ ي ب (gh-y-b) | yang gaib, tidak tampak | TERVALIDASI |
| 7 | يُقِيمُونَ | yuqīmūn | 2:3:4 | ق و م (q-w-m) | mereka mendirikan (salat) | TERVALIDASI |
| 8 | الصَّلَاةَ | aṣ-ṣalāh | 2:3:5 | ص ل و (ṣ-l-w) menurut QAC | salat | **DRAF** |
| 9 | رَزَقْنَاهُمْ | razaqnāhum | 2:3:7 | ر ز ق (r-z-q) | Kami telah memberi rezeki kepada mereka | TERVALIDASI |
| 10 | يُنفِقُونَ | yunfiqūn | 2:3:8 | ن ف ق (n-f-q) | mereka menafkahkan | TERVALIDASI |
| 11 | أُنزِلَ | unzila | 2:4:4; 2:4:7 | ن ز ل (n-z-l) | diturunkan (pasif bentuk IV) | TERVALIDASI |
| 12 | قَبْلِكَ | qablika | 2:4:9 | ق ب ل (q-b-l) — kandidat | sebelummu | **DRAF** |
| 13 | الْآخِرَةِ | al-ākhirah | 2:4:10 | ء خ ر (a-kh-r) — kandidat | akhirat | **DRAF** |
| 14 | يُوقِنُونَ | yūqinūn | 2:4:12 | ي ق ن (y-q-n) — kandidat | mereka yakin | **DRAF** |
| 15 | رَبِّهِمْ | rabbihim | 2:5:5 | ر ب ب (r-b-b) | Tuhan mereka | TERVALIDASI |
| 16 | الْمُفْلِحُونَ | al-mufliḥūn | 2:5:8 | ف ل ح (f-l-ḥ) | orang-orang yang beruntung | TERVALIDASI |

**Status: 12 TERVALIDASI, 4 DRAF** (dari 16 lema).

Catatan morfologi: al-muttaqīn ism fā'il jamak bentuk VIII (dari ittaqā); yu'minūn dan yuqīmūn fi'il muḍāri' bentuk IV; unzila fi'il māḍī mabnī majhūl bentuk IV (lema aktif: anzala); al-mufliḥūn ism fā'il jamak bentuk IV (dari aflaḥa); hudan muncul 2 kali dengan i'rab berbeda (marfū' di 2:2:6, majrūr di 2:5:3); yu'minūn dan unzila masing-masing muncul 2 kali. Bentuk dalam ayat adalah **unzila** (pasif), bukan "anzala".

DRAF akar:
1. **aṣ-ṣalāh (2:3:5)** — akar DIPERDEBATKAN. QAC menetapkan ṣ-l-w (99 kemunculan), tetapi asal-usul kata ṣalāh diperdebatkan: ada yang mengusulkan akar w-ṣ-l ("menghubungkan") dan makna ṣ-l-w sendiri "tidak disepakati" dalam literatur.
2. **qablika (2:4:9)** — belum verifikasi per-token QAC. Kandidat q-b-l standar menurut leksikon. Perlu cek `corpus.quran.com/wordmorphology.jsp?location=(2:4:9)`.
3. **al-ākhirah (2:4:10)** — belum verifikasi per-token QAC. Kandidat a-kh-r didukung leksikon Lane dan keterangan tafsir. Perlu cek location=(2:4:10).
4. **yūqinūn (2:4:12)** — belum verifikasi per-token QAC. Kandidat y-q-n akar standar. Perlu cek location=(2:4:12).

### Token fungsi — tanpa akar (16 token, bukan DRAF)
QAC menyatakan kata-kata ini memang tidak memiliki akar triliteral (mis. ulā'ika: "none — this word has no triliteral root"): żālika (2:2:1), lā (2:2:3), fīhi (2:2:5), allażīna (2:3:1), wa mimmā (2:3:6), wa allażīna (2:4:1), bimā (2:4:3), ilaika (2:4:5), wa mā (2:4:6), min (2:4:8), hum (2:4:11), ulā'ika (2:5:1), 'alā (2:5:2), min (2:5:4), wa ulā'ika (2:5:6), humu (2:5:7).

### Catatan transliterasi Kemenag 1987
غ = **g** (bukan "gh") → **al-gaib**; ذ = **ż** → **żālika, allażīna**; ص = **ṣ**, ح = **ḥ**, ع = **'**, ء = **'** → **aṣ-ṣalāh, al-mufliḥūn, 'alā, ulā'ika**; vokal panjang ā ī ū → **al-kitāb, al-muttaqīn, yu'minūn, yuqīmūn, razaqnāhum, yunfiqūn, al-ākhirah, yūqinūn**.

## 5. Perbandingan tafsir per ayat (ringkasan kata-kata sendiri, bukan kutipan panjang)

Sumber: Hamka, *Tafsir Al-Azhar* (reproduksi blogspot tafsir-al-azhar.blogspot.com/2014/03/albaqarah-1-5.html — bukan cetakan langsung); M. Quraish Shihab, *Tafsir Al-Mishbah* Jilid 1 (salinan pindaian/OCR di rezaervani.com, halaman digital 110–118; halaman 109 dan 117 tidak terbaca; teks OCR mengandung salah ketik); Kemenag, *Al-Qur'an dan Tafsirnya* (tafsir tahlili, melalui cermin aplikita.com/quran/al-baqarah/1–5; situs resmi quran.kemenag.go.id tidak berhasil dibuka/verifikasi langsung). **Semua nomor jilid/halaman = DRAF** sampai dicek ke edisi cetak.

### QS 2:1 — Alif Lām Mīm
- **Hamka:** Memetakan ikhtilaf menjadi dua golongan besar — (1) yang memberi arti pada huruf-huruf itu, (2) yang menyerahkannya sebagai rahasia Allah / ayat mutasyabih, dibaca menurut bunyi hurufnya dan diimani tanpa dipaksakan artinya. Meriwayatkan banyak contoh golongan pertama, terutama dari Ibnu Abbas (mis. Alif untuk Allah, Lam untuk Jibril, Mim untuk Muhammad; juga Alif–Lam–Ra sebagai "Ana–Allah–Ara"); mencatat riwayat Ibnu Mas'ud tentang *ismullāhi al-a'ẓam*, dan Rabi' bin Anas tentang tiga kunci nama Allah: Allah, Lathif, Majid. Untuk golongan kedua menyandarkan pada Abu Bakar, Ali, Umar, Usman, dan Ibnu Mas'ud: tidak diketahui apa yang dikehendaki Allah dengan huruf-huruf itu. Sikap Hamka: tidak ada hadis sahih dari Nabi tentang arti huruf-huruf ini; huruf-huruf itu bukan kalimat bahasa yang bisa diartikan seperti biasa, sehingga lebih baik diterima apa adanya. Mendalami Al-Qur'an tidak bergantung pada mencari-cari arti huruf itu — apalagi bila dibawa ke ramalan angka/tahun atau ilmu tenung.
- **Quraish Shihab:** Penekanan linguistik dan keserasian. Huruf pembuka yang terpilih berjumlah 14 huruf, terdapat dalam 29 surah, yaitu setengah huruf hijaiyah. *Makhārij al-ḥurūf*: alif dari tenggorokan, lam dari lidah/langit-langit, mim dari pertemuan bibir — Alif–Lam–Mim melambangkan awal, tengah, dan akhir; sering setelah huruf-huruf itu disebut Al-Qur'an. Al-Qur'an tidak dapat dibaca tanpa pengajar: tulisan Alif–Lam–Mim pada Al-Baqarah dibaca per huruf, sedangkan tulisan yang sama pada surah Quraisy dibaca *alam*. Analogi Sayyid Qutb: huruf-huruf yang sama dipakai manusia untuk prosa/puisi, tetapi dari huruf yang sama Allah menjadikan Al-Qur'an; bedanya seperti jasad tanpa ruh dengan manusia hidup. Pendapat Rasyad Khalifa bahwa huruf-huruf itu isyarat huruf terbanyak dalam surahnya dinilainya **sangat kontroversial dan perlu penelitian saksama sebelum dibenarkan**. Kesimpulan: jawaban "Allah lebih mengetahui" masih relevan sampai kini.
- **Kemenag:** Paling sistematis dan inventaris: daftar 29 surah yang dimulai huruf muqatta'ah beserta hurufnya, huruf yang terpakai berjumlah 14 (setengah huruf hijaiyah). Membagi pendapat menjadi: (1) menyerahkan kepada Allah sebagai mutasyabihat; (2) menafsirkannya, dengan varian: (a) singkatan kata — Alif = Allah, Lam = Jibril, Mim = Muhammad; (b) nama surah; (c) huruf itu sendiri yang dimaksud; (d) untuk menarik perhatian; (e) tantangan — Al-Qur'an tersusun dari huruf Arab yang mereka kenal, maka silakan buat yang semisal bila mereka menganggapnya buatan Muhammad.
- **Pola ayat 1:** Ketiganya mencatat ikhtilaf yang sama pada intinya dan tidak satu pun menyajikan satu arti pasti. Hamka paling panjang mengurai riwayat sahabat dan tabiin; Quraish Shihab paling analitis-bahasa; Kemenag paling ensiklopedis-ringkas.

### QS 2:2 — "Kitab ini tidak ada keraguan di dalamnya; petunjuk bagi orang-orang yang bertakwa"
- **Hamka:** Kesinambungan dengan Al-Fatihah — kita baru memohon jalan yang lurus; ayat ini adalah jawaban/pemberian pedoman itu. Al-Qur'an disebut "Kitab" meski saat ayat turun belum berbentuk mushaf buku. "Tidak ada keraguan" = wahyu Tuhan yang dibawa Jibril, bukan karangan Rasul yang ummi. Takwa dari akar *wiqāyah* (memelihara): memelihara hubungan baik dengan Tuhan; perumpamaan Abu Hurairah tentang jalan berduri. Takwa **bukan sekadar takut** — di dalamnya ada cinta, kasih, harap, cemas, tawakal, rida, sabar, bahkan keberanian. Mencatat kesepakatan Konferensi Kebudayaan Islam akhir Desember 1962 di Jakarta bahwa kebudayaan Islam adalah kebudayaan takwa — rincian tanggal/kesimpulan itu **DRAF** untuk verifikasi ke sumber konferensi. Petunjuk paling berfaedah bagi yang hatinya bersih (dikaitkan QS 56:79).
- **Quraish Shihab:** Analisis kata demi kata. *Żālika* (isyarat jauh) memberi kesan kedudukan kitab ini amat tinggi dan jauh dari jangkauan makhluk karena bersumber dari Allah Yang Maha Tinggi — **DRAF:** kelanjutan kalimat tentang "sedang…" terpotong dalam OCR. *Al-Kitāb* dengan *al-* dipahami sebagai kitab yang sempurna. *Lā raiba fīh*: bukan hanya keraguan (*syakk*), tetapi juga sangka buruk dan kegelisahan jiwa; *raib* dipahami sebagian ulama sebagai tingkat di bawah *syakk*. Ada pula bacaan dengan berhenti pada *raib* sehingga bermakna larangan: jangan ragu. *Hudan* bentuk mashdar: Al-Qur'an bukan sekadar memberi petunjuk, melainkan perwujudan petunjuk itu sendiri. Takwa = "menghindar", dengan **tiga tingkat**: (1) menghindar dari kekufuran dengan beriman; (2) melaksanakan perintah dan menjauhi larangan sesuai kemampuan; (3) tertinggi, menghindar dari segala aktivitas yang menjauhkan pikiran dari Allah. Petunjuk ditujukan untuk seluruh manusia, tetapi yang mengambil manfaatnya hanyalah orang bertakwa.
- **Kemenag:** Ringkas dan definisional. Al-Qur'an tidak dapat diragukan karena wahyu Allah kepada Nabi Muhammad, nabi terakhir, melalui Jibril (dikuatkan QS 26:192–193). *Al-Kitāb* disebut demikian sebagai isyarat bahwa Al-Qur'an harus ditulis; Nabi memerintahkan sahabat menulis ayat-ayatnya. Takwa = memelihara/menjaga diri dari azab Allah dengan melaksanakan perintah dan menjauhi larangan; ciri-cirinya dirinci pada ayat-ayat berikut.
- **Pola ayat 2:** Ketiganya sepakat "tidak ada keraguan" menyangkut sumber wahyu dan kandungan Al-Qur'an, dan Al-Qur'an adalah petunjuk yang manfaatnya diraih orang bertakwa. Takwa dipahami ketiganya sebagai menjaga diri, bukan semata rasa takut. Hamka paling pastoral-kontekstual; Quraish Shihab paling filologis; Kemenag paling padat.

### QS 2:3 — ciri pertama muttaqin: iman kepada gaib, mendirikan salat, menafkahkan rezeki
- **Hamka:** Tiga tanda pada taraf pertama yang saling membuktikan. *Gaib* adalah yang tidak disaksikan pancaindra tetapi dapat dirasa adanya oleh akal; yang pertama iman kepada Allah, lalu kepada hari kemudian. Membedakan dua corak manusia: yang hanya percaya pada yang nyata dan yang percaya ada yang gaib di balik yang tampak. Memperluas "gaib" sampai ke iman kepada Rasul yang tidak pernah dilihat; meriwayatkan hadis-hadis tentang kaum yang datang sesudah sahabat dan ucapan "berbahagialah yang beriman kepadaku padahal tidak melihat aku" — verifikasi takhrij hadis **DRAF**. Salat adalah ujian iman; yang diperintah bukan sekadar "mengerjakan" salat, melainkan **mendirikan** salat — dengan kesadaran, bukan seperti mesin; salat berjamaah disebut 27 kali lipat pahalanya. Infak adalah bukti iman kepada masyarakat: mukmin tidak hidup nafsi-nafsi dan tidak menjadi budak benda; ia hanya saluran Tuhan untuk membantu hamba yang lemah.
- **Quraish Shihab:** Filsafat gaib dan ketepatan bahasa. Gaib yang dimaksud adalah yang diinformasikan Al-Qur'an dan Sunnah. Ada gaib mutlak (tidak dapat terungkap sama sekali) dan gaib relatif (gaib selama hakikatnya belum diketahui). Puncaknya percaya kepada wujud dan keesaan Allah; ada yang memahami *bil-gaib* sebagai Allah sendiri. Mengutip Sayyid Qutb: iman kepada gaib adalah tangga dari tingkat binatang menuju tingkat kemanusiaan. Mencatat pendapat minor (gaib dikaitkan dengan subjek atau objek yang tidak hadir) tetapi menurutnya tidak mendapat banyak dukungan pakar. Untuk *yuqīmūn*: menolak terjemahan populer "mendirikan" bila dipahami dari akar *qāma* (berdiri) semata; salat yang dimaksud dilaksanakan secara benar, berkesinambungan, sempurna rukun/syaratnya, dan khusyuk — **DRAF:** uraian asal kata *yuqīmūn* dalam OCR halaman 116 terpotong. Infak: sebagian rezeki — harta maupun selainnya, wajib maupun sunnah. Ayat 3–5 dibahas sebagai satu kelompok sifat orang bertakwa.
- **Kemenag:** Sistematis bernomor (pertama–ketiga). (1) Beriman kepada yang gaib: Allah, malaikat, hari kiamat, surga, neraka, mahsyar; pangkalnya iman kepada Allah sebagai dasar pembentukan watak manusia; iman dapat bertambah dan berkurang. (2) Melaksanakan salat: mengerjakan dan menunaikan salat dengan menyempurnakan rukun dan syarat, terus-menerus, lahir (sesuai ketentuan sunah Rasul) maupun batin (khusyuk, tunduk, patuh); asal kata salat adalah "doa". (3) Menginfakkan sebagian rezeki: rezeki adalah segala yang dapat diambil manfaatnya; infak meliputi belanja untuk jihad, pembangunan perguruan, rumah sakit, penelitian ilmiah, dan kepentingan umum dengan niat *fī sabīlillāh*; hanya sebagian, bukan seluruh harta; Allah melarang kikir dan boros (QS 17:29; QS 25:67), dan "kelebihan" dijelaskan lewat QS 2:219 serta hadis "sebaik-baik sedekah adalah kelebihan dari kebutuhan pokok" (riwayat Al-Bukhari dan Muslim, menurut teks Kemenag yang dibaca).
- **Pola ayat 3:** Ketiganya membaca ayat ini sebagai tiga ciri pertama muttaqin dan menegaskan salat bukan sekadar dikerjakan, melainkan ditegakkan dengan sempurna/khusyuk/berkesinambungan, serta infak sebagai bukti sosial iman. Hamka paling naratif-emosional; Quraish Shihab paling konseptual; Kemenag paling operasional.

### QS 2:4 — iman kepada wahyu yang diturunkan kepadamu dan sebelummu, yakin akan akhirat
- **Hamka:** Iman yang menyempurna dan universal. Iman baru sempurna bila percaya kepada apa yang diturunkan kepada Nabi Muhammad — termasuk wahyu dan sunah sebagai pedoman. Percaya kepada kitab-kitab sebelumnya berarti tidak membedakan pandangan terhadap Nuh, Ibrahim, Musa, Isa, dan nabi-nabi lain: "semua adalah Nabi kita." Dari situ lahir pandangan kemanusiaan yang satu dan pencarian titik pertemuan dengan pemeluk agama lain; ia bahkan menyebut Taurat, Injil, Upanishad, dan Reg Veda sebagai kitab yang dibaca mukmin sejati untuk menemukan kebenaran yang satu — perluasan ini khas Hamka dan dilaporkan apa adanya dari teksnya. Ujung ayat, *wa bil-ākhirati hum yūqinūn*, disebut kunci penyempurna iman, diuraikan dalam **lima butir**: (1) hidup di dunia penuh tanggung jawab kepada Tuhan yang selalu melihat; (2) tatanan dunia tidak kekal, yang kekal hanya peraturan Allah; (3) setelah dunia hancur, Allah menciptakan alam lain dan manusia dibangkitkan untuk perhitungan amal; (4) surga bagi yang lebih berat amal baiknya, neraka bagi yang lebih berat amal jahatnya, dengan adil; (5) ukuran bahagia/celaka bukan kemewahan atau penderitaan duniawi, melainkan iman dan takwa di sisi Allah.
- **Quraish Shihab:** Mereka beriman kepada Al-Qur'an dengan membenarkan semua kandungannya dan meyakini Allah yang menurunkannya; demikian pula wahyu Ilahi yang diturunkan kepada para nabi dan rasul sebelum Nabi Muhammad. *Yaqīn* tentang akhirat dijelaskan sebagai keyakinan yang sampai pada tahap yakin sehingga keraguan yang tadinya ada langsung sirna — **DRAF:** uraian *yaqīn* berada di perbatasan halaman 117–118 dalam salinan OCR, dan halaman 117 tidak terbaca, jadi uraian lengkapnya belum terverifikasi. Ia mencatat pendapat sebagian ulama bahwa ayat 4 berbicara tentang **kelompok lain** dari orang beriman, berbeda dengan kelompok ayat 3 — **DRAF:** kelanjutan pendapat ini (siapa kelompok kedua itu) tidak terbaca lengkap, jadi identifikasi kelompoknya tidak ditetapkan.
- **Kemenag:** Klasifikasi iman kepada kitab. Ciri keempat: beriman kepada kitab-kitab yang diturunkan — Al-Qur'an, Taurat, Zabur, Injil, dan sahifah-sahifah kepada nabi-nabi sebelum Nabi Muhammad. Iman kepada kitab selain Al-Qur'an bersifat *ijmali* (global), sedangkan iman kepada Al-Qur'an harus *tafsili* (rinci). Beriman kepada kitab berarti pula beriman kepada para rasul tanpa membedakan satu dengan yang lain. Dampaknya: rasa umat yang satu dan agama yang satu (Islam), serta menghilangkan eksklusivisme. **Catatan penomoran Kemenag:** dalam reproduksi yang dibaca, pembahasan "Kelima: Beriman kepada adanya hari akhirat" diletakkan di bawah ayat 5, bukan ayat 4.
- **Pola ayat 4:** Ketiganya sepakat muttaqin beriman kepada Al-Qur'an dan wahyu/kitab sebelumnya tanpa membeda-bedakan rasul, serta yakin akan akhirat. Tidak ada pertentangan pokok akidah. Hamka paling luas dan menekankan dimensi universal-kemanusiaan dan optimisme akhirat; Quraish Shihab paling ringkas dan menambahkan catatan ikhtilaf tentang kelompok lain; Kemenag paling taksonomis (ijmali vs tafsili) dan paling eksplisit menarik konsekuensi sosial anti-eksklusivisme.

### QS 2:5 — "Merekalah yang mendapat petunjuk dari Tuhannya dan mereka itulah orang-orang yang beruntung"
- **Hamka:** Penutup yang singkat dan puitis. Mereka berjalan di atas *Shirāṭal Mustaqīm*, dibimbing selalu oleh Tuhan karena mereka sendiri memohonnya; taufik bertemu dengan hidayah; pelita iman terpasang dalam hati dan tidak pernah padam. Ia menutup rangkaian ayat 1–5 sebagai pengabulan permohonan Al-Fatihah: asal pedoman ini dipegang, petunjuk jalan yang lurus pasti tercapai.
- **Quraish Shihab:** Makna *'alā* dan dua hidayah. *Ulā'ika* menunjuk orang yang jauh dan tinggi kedudukannya; *'alā hudan* ("di atas petunjuk") memberi kesan mereka selalu berada pada posisi tinggi berkat konsistensi menjalankan petunjuk Allah. Karena sebelumnya Al-Qur'an disebut *hudan*, mereka diliputi **dua macam hidayah**: hidayah pertama menjadikan mereka masuk kelompok bertakwa, hidayah kedua melebihi yang pertama — Allah menambah hidayah bagi yang telah mendapat hidayah. Hidayah pertama dijelaskan sebagai kesucian jiwa dan kesediaan menampung kebenaran, yang mengantar kesadaran akan kelemahan diri dan kebutuhan akan bimbingan dari luar jasmani, rasa, dan akal — lalu lahir kepercayaan akan wujud gaib yang membantu, berakhir pada keyakinan akan wujud Allah dan bimbingan-Nya. Ia menyejajarkan ini dengan ayat berikutnya tentang orang kafir yang juga berada dalam dua macam kesesatan — **DRAF:** perbandingan itu dijanjikan "sebagaimana akan terbaca nanti", di luar QS 2:1–5, jadi tidak diuraikan.
- **Kemenag:** Penutup enumeratif. Di bawah ayat 5 ini dibahas ciri kelima: beriman kepada hari akhirat — akhirat lawan dunia, tempat manusia setelah dunia lenyap; beriman akan akhirat berarti benar-benar percaya adanya hidup kedua setelah dunia berakhir. Orang yang memiliki lima sifat di atas adalah yang mendapat petunjuk dan bimbingan Allah; mereka akan merasakan hasil iman dan amal di akhirat, memperoleh rida Allah, dan tempat tinggalnya surga.
- **Pola ayat 5:** Ketiganya membaca ayat 5 sebagai penegasan hasil: muttaqin berada di atas petunjuk dari Tuhan mereka dan merekalah orang-orang yang beruntung/berjaya. Hamka paling ringkas dan reflektif; Quraish Shihab paling analitis (semantik *'alā*, dua lapis hidayah); Kemenag paling merangkum.

### Pola umum perbandingan
| Aspek | Hamka | Quraish Shihab | Kemenag |
|---|---|---|---|
| Gaya dominan | Naratif, riwayat sahabat/tabiin, dakwah kontekstual | Filologis, konseptual, keserasian antarayat | Sistematis, definisional, enumeratif |
| Takwa | *Wiqāyah*: memelihara; bukan sekadar takut; ada cinta, harap, tawakal, rida, sabar, berani | Menghindar; tiga tingkat penghindaran | Menjaga diri dari azab dengan taat perintah dan jauhi larangan |
| Gaib | Yang tak disaksikan indra, dirasa akal; termasuk iman kepada Rasul yang tak dilihat | Gaib mutlak vs relatif; yang diinformasikan Qur'an–Sunnah; puncaknya Allah | Yang tak dicapai pancaindra; berdasar petunjuk Allah; contoh: Allah, malaikat, kiamat, surga, neraka, mahsyar |
| Salat | Mendirikan, bukan sekadar mengerjakan; ujian iman saat azan; berjamaah dan dampak sosial | Dilaksanakan benar, berkesinambungan, sempurna, khusyuk; kritik terjemahan *yuqīmūn* | Lahir (rukun/syarat sesuai sunah) dan batin (khusyuk); asal kata "doa" |
| Infak | Bukti iman kepada masyarakat; mukmin saluran rezeki, bukan budak benda | Sebagian rezeki, harta maupun selainnya, wajib maupun sunah | Sebagian saja; cakupan luas (jihad, pendidikan, kesehatan, riset, kepentingan umum); larangan kikir dan boros |
| Kitab sebelumnya | Semua nabi sama; kemanusiaan satu; titik temu antaragama | Membenarkan kandungan Al-Qur'an dan wahyu sebelumnya | Ijmali untuk kitab terdahulu, tafsili untuk Al-Qur'an; anti-eksklusivisme |
| Akhirat | Kunci penyempurna iman; lima butir; optimisme | Yakin yang menyirnakan ragu; hidayah berlapis | Hidup kedua setelah dunia; buahnya rida Allah dan surga |

**Kesimpulan pola:** tidak ditemukan pertentangan pokok akidah di antara ketiganya pada QS 2:1–5. Perbedaannya adalah **penekanan dan keluasan uraian**: Hamka pada riwayat dan relevansi hidup, Quraish Shihab pada ketelitian bahasa dan struktur makna, Kemenag pada kejelasan definisi dan klasifikasi. Pada ayat 1, ketiganya sama-sama menjaga ikhtilaf tentang huruf muqatta'ah dan tidak menetapkan satu arti pasti.

## 6. Catatan qiraat — SELURUHNYA DRAF

**Status: DRAF — belum diperiksa.** Tidak satu pun varian bacaan, nama imam, atau atribusi riwayat di bagian ini terverifikasi. Bagian ini hanya berisi daftar lokus yang wajib diperiksa ke sumber qiraat primer sebelum tabel varian apa pun dibuat. **Jangan dikutip, jangan dijadikan tabel publikasi.**

Sumber yang harus diperiksa: *Kitāb al-Sab'ah* (Ibnu Mujāhid), *al-Taysīr* (al-Dānī), *al-Syāṭibiyyah* (al-Syāṭibī), *al-Nasyr fī al-Qirā'āt al-'Asyr* (Ibnu al-Jazarī), *al-Ṭayyibah*, beserta mushaf riwayat yang bersangkutan (mis. mushaf Warsy, Qālūn). Bila satu varian tidak ditemukan di sumber-sumber itu, ia tidak dicantumkan.

| Lokus | Yang harus diperiksa | Status |
|---|---|---|
| 2:1 — الٓمٓ | Khilaf tentang panjang madd pada nama huruf Lām dan Mīm, cara membaca huruf-huruf itu terpisah, dan waṣl-nya ke ayat 2? | DRAF |
| 2:2 — ذَٰلِكَ ٱلْكِتَـٰبُ … فِيهِ … هُدًۭى لِّلْمُتَّقِينَ | Khilaf pada *fīhi* (ṣilah/tanpa ṣilah), pada *hudā* (imālah/tanpa imālah), dan pada rasm *al-kitāb* yang menampung bacaan berbeda? | DRAF |
| 2:3 — … يُؤْمِنُونَ بِٱلْغَيْبِ وَيُقِيمُونَ ٱلصَّلَوٰةَ | Khilaf pada hamzah *yu'minūn*, pada *yuqīmūn*, dan pada bacaan/rasm *aṣ-ṣalāh*? | DRAF |
| 2:4 — بِمَآ أُنزِلَ إِلَيْكَ … وَبِٱلْـَٔاخِرَةِ … يُوقِنُونَ | Khilaf pada hamzah *unzila / ilayka / al-ākhirah* (taḥqīq, tas-hīl, ibdāl, naql) dan pada *qablika*? | DRAF |
| 2:5 — أُو۟لَـٰٓئِكَ عَلَىٰ هُدًۭى مِّن رَّبِّهِمْ | Khilaf pada *ūlā'ika*, pada *hudā*, dan pada ḍamīr *rabbihim*? | DRAF |

Yang secara sadar TIDAK dilakukan: tidak ada tabel "varian — dibaca oleh — catatan makna" seperti pada dossier Al-Fatihah (di sana pun tabel itu berlabel DRAF). Menyusun tabel semacam itu dari ingatan atau agregator web berarti menebak atribusi imam per imam — dan itu dilarang. Pernyataan umum bahwa rasm 'Utsmānī (mis. ٱلصَّلَوٰةَ dengan waw) dapat menampung lebih dari satu bacaan bukan bukti adanya varian tertentu pada lokus tertentu.

## 7. Daftar butir DRAF untuk validasi manusia (13 butir)

- **D-01 — Encoding Arab: dagger alif, maddah, tanda kecil berbeda antar sumber.** Tanzil menulis ذَٰلِكَ, ٱلْكِتَـٰبُ, ٱلصَّلَوٰةَ, رَزَقْنَـٰهُمْ, أُو۟لَـٰٓئِكَ, هُدًۭى; Bimas Islam menulis ذٰلِكَ, الْكِتٰبُ, الصَّلٰوةَ, رَزَقْنٰهُمْ, اُولٰۤىِٕكَ, هُدًى; agregator ringkas menghilangkan ۛ/ۖ. Tindakan: bandingkan berkas Tanzil asli dengan Mushaf Madinah cetak dan Bimas Islam; tetapkan satu teks sumber.
- **D-02 — Rasm 'Utsmānī vs imla'i: standar tampilan belum diputuskan.** Perbedaannya nyata di 2:1–5 (ٱلصَّلَوٰةَ dengan waw vs الصَّلَاةَ; kata-kata ber-dagger alif). Tindakan: putuskan satu standar (atau dua lapisan berlabel); daftar semua kata yang ejaannya berbeda.
- **D-03 — Tanda waqf antar mushaf berbeda; mana yang ditampilkan belum diputuskan.** Tanzil menaruh ۛ (2×) pada 2:2 dan ۖ pada 2:5; Bimas Islam menaruh tanda berbeda pada ayat yang sama (ۙ, ۚ, ۗ); sebagian agregator tidak menampilkan tanda waqf sama sekali. Waqf memengaruhi cara berhenti dan kadang pemenggalan makna (mis. waqf pada *fīhi* di 2:2). Tindakan: inventarisasi per mushaf; putuskan lapisan tampilan; keterangan waqf harus merujuk kitab waqf.
- **D-04 — Konsistensi transliterasi: satu sistem Kemenag SKB 1987, jangan campur.** Pencampuran nyata: "Żālikal-kitābu" (Bimas) vs "Dhālikal-kitābu" / "Thalika alkitabu" / "Zaalikal Kitaabu"; "Alif Lām Mīm" vs "Alif Laam Miim" vs "Alif-Lam-Meem". Tindakan: audit tiap kata terhadap tabel SKB 1987; tetapkan bentuk baku (*żālika, aṣ-ṣalāta, yūqinūn, ulā'ika*, asimilasi *hudam mir rabbihim*).
- **D-05 — Edisi terjemahan: Kemenag 2019 vs edisi lama, dan Saheeh International.** Ditemukan dua redaksi Indonesia berbeda: redaksi lama (agregator) 2:2 "Kitab (Al Quran) ini tidak ada keraguan padanya; petunjuk bagi mereka yang bertakwa," dan 2:3 "…yang mendirikan shalat, dan menafkahkan sebahagian rezeki…"; redaksi di situs Bimas saat ini 2:2 "Kitab (Al-Qur'an) ini tidak ada keraguan di dalamnya; (ia merupakan) petunjuk bagi orang-orang yang bertakwa," dan 2:3 "…menegakkan salat, dan menginfakkan sebagian rezeki…". Atribusi edisi 2019 pada halaman Bimas: halaman yang dibaca tidak menampilkan label edisi "Edisi Penyempurnaan 2019" secara eksplisit — atribusi didasarkan pada situs resmi Kemenag, ciri revisi 2019, dan Pengantar PDF LPMQ 2019; **disarankan pemeriksaan akhir terhadap PDF LPMQ 2019 cetak**. Redaksi Saheeh International 2:2–2:5 terkonfirmasi bunyinya, tetapi ejaan nama ("Saheeh" vs "Sahih") berbeda antar situs dan edisi/revisinya belum terverifikasi. Tindakan: verifikasi tiap ayat ke cetakan/PDF resmi Kemenag 2019; tetapkan ejaan dan edisi Saheeh International; jangan salin dari agregator.
- **D-06 — Konvensi pencatatan akar DRAF; akar *ṣalāh* diperdebatkan.** Seperti tiga akar DRAF di Al-Fatihah, di 2:1–5 akar paling rawan adalah *ṣalāh* (2:3) — ṣ-l-w atau ṣ-l-y masih diperdebatkan; jangan diputuskan oleh draf AI. Akar lain harus dicek satu per satu ke kamus. Konvensi kata tanpa akar harus eksplisit: *ūlā'ika* (2:5), *allażīna* (2:3–4), *mā* (2:4) tidak boleh diberi akar buatan.
- **D-07 — Nomor jilid / juz / halaman tafsir belum terverifikasi.** Ringkasan Hamka/*Al-Azhar*, Quraish Shihab/*Al-Mishbah*, Kemenag/*Al-Qur'an dan Tafsirnya* boleh berupa parafrase, tetapi nomor jilid/halaman persis untuk 2:1–5 belum terverifikasi ke kitab fisik/edisi cetak. Tindakan: catat edisi, jilid/juz, halaman persis per ringkasan setelah memeriksa kitab fisik; bila belum, tampilkan label DRAF.
- **D-08 — Klaim urutan turun dan asbabun nuzul QS 2:1–5 hanya dari sumber sekunder.** "Revelation order 87" hanya dari satu daftar tartīb nuzūl (tartil.app); klaim "surah pertama yang diturunkan di Madinah" beredar tanpa rujukan spesifik. Untuk asbab, ada riwayat yang dinukil sekunder (laporan dari Mujahid — empat ayat pertama tentang orang mukmin, dst. — sebagaimana dinukil al-Wāḥidī) yang sanad dan statusnya belum diperiksa lab. Tindakan: tampilkan hanya dengan rujukan 'ulūm al-Qur'ān spesifik (*al-Itqān*, *al-Burhān*, *Asbāb al-Nuzūl* al-Wāḥidī dengan pemeriksaan sanad); bila hanya sumber sekunder, labeli DRAF atau jangan tampilkan.
- **D-09 — Huruf muqaṭṭa'ah QS 2:1 (الٓمٓ): tidak ada tafsir tunggal yang boleh disajikan sebagai pasti.** Ulama berbeda pendapat; tidak ada riwayat Nabi menafsirkannya. Sekelompok sahabat/tabi'in memilih tafwīḍ (menyerahkan maknanya kepada Allah), sebagaimana diringkas al-Qurṭubī dan Ibnu Katsir menurut sumber sekunder; sebagian mufasir lain mengajukan tafsir simbolik. Tafsir huruf-per-huruf yang populer (Alif = Allah, Lām = Jibril, Mīm = Muhammad) dinisbahkan kepada Ibnu 'Abbas melalui jalur al-Kalbī — jalurnya belum diperiksa lab dan tidak boleh tampil sebagai fakta. Tindakan: tampilkan sebagai tiga nama huruf yang dibaca terpisah; sajikan pluralitas pendapat berlabel sumber; cantumkan posisi tafwīḍ; tafsir huruf-per-huruf hanya boleh disebut dengan label DRAF dan pemeriksaan sanad.
- **D-10 — Qirā'āt selain Ḥafṣ belum diperiksa (seluruh lapisan DRAF).** Pencarian web untuk 2:1–5 tidak menghasilkan daftar varian yang dapat diverifikasi ke sumber primer. Lab tidak menyajikan tabel varian untuk 2:1–5 pada tahap ini (lihat bagian 6).
- **D-11 — Penomoran, basmalah, dan statistik prototipe belum terkunci.** Basmalah bukan ayat bernomor di Al-Baqarah. Angka-angka agregator (jumlah kata per ayat; halaman Mushaf Madinah) belum dihitung/diverifikasi dari teks final lab. Tindakan: nyatakan status basmalah; hitung token/akar/tema dari teks final; verifikasi halaman mushaf dari Mushaf Madinah cetak.
- **D-12 — Makna kata kunci yang sarat tafsir jangan disajikan sebagai makna leksikal.** *al-kitāb* (2:2), *al-ghaib* (2:3), *al-ākhirah* (2:4), *al-mufliḥūn* (2:5), dan *hudā lil-muttaqīn* (2:2) cakupannya diperselisihkan antar-tafsir. Satu identifikasi tafsir yang ditulis sebagai "makna kata" menyamarkan pendapat sebagai definisi. Tindakan: pisahkan makna leksikal (kamus) dari identifikasi tafsir berlabel nama tafsirnya.
- **D-13 — Glosarium Indonesia belum diputuskan (salat/shalat, gaib/ghaib, infak, takwa).** Sumber-sumber memakai ejaan berbeda untuk kata yang sama. Tindakan: tetapkan satu ejaan per istilah mengikuti Kemenag 2019 dan KBBI; audit seluruh string Indonesia di prototipe terhadap glosarium itu.

### DRAF tambahan dari subagen teks, anotasi, dan tafsir (terangkum dalam D-01–D-13, dirinci di sini)
- Transliterasi 2:5 "hudam mir rabbihim" dipertahankan persis seperti tampilan Bimas (tanwin + mim diwujudkan sebagai "-am"); bukan hasil normalisasi.
- Tiga akar DRAF yang hanya butuh cek cepat satu halaman QAC per token: qablika (2:4:9), al-ākhirah (2:4:10), yūqinūn (2:4:12).
- Kelanjutan pendapat Quraish Shihab tentang "kelompok lain" pada ayat 4 (halaman digital 119) dan uraian lengkap *yaqīn* (halaman 117) tidak terbaca dalam salinan OCR yang diakses.
- Takhrij hadis-hadis yang dikutip Hamka pada ayat 3 (kaum sesudah sahabat; "berbahagialah yang beriman padahal tidak melihat aku") — DRAF.
- Rincian Konferensi Kebudayaan Islam akhir Desember 1962 di Jakarta yang dikutip Hamka pada ayat 2 — DRAF untuk verifikasi ke sumber konferensi.
- Rujukan pendukung edisi *Tafsir Al-Mishbah* (Lentera Hati, 15 jilid, edisi revisi 2016/2017 menurut katalog FlipHTML5) — DRAF, belum diverifikasi ke cetakan.

## 8. Sumber yang dipakai

**Teks & terjemahan:** berkas `quran-uthmani.xml` Tanzil v1.1 (dibaca langsung); Bimas Islam Kemenag, halaman Surah Al-Baqarah (dibaca langsung 2026-11-30, https://bimasislam.kemenag.go.id/al-quran/al-baqarah); Saheeh International QS 2:1–5 terverifikasi identik di empat sumber independen (legacy.quran.com/02/1-5, tartil.app/llms-full.txt, quranpedia.net, searchtruth.com); Pengantar *Al-Qur'an dan Terjemahannya Edisi Penyempurnaan 2019* (LPMQ, Jakarta, 14 September 2019, Kepala LPMQ Dr. H. Muchlis Muhammad Hanafi); jurnal *Ṣuḥuf* Vol. 14 No. 2, Desember 2021; data surah (tartil.app/al-baqara).

**Anotasi:** Quranic Arabic Corpus Leeds (QAC) — halaman per-token dan tabel frekuensi/daftar akar; QuranBench (cerminan anotasi QAC); hitungan kata Bayna.co (cocok 1/7/8/12/8).

**Tafsir:** Hamka, *Tafsir Al-Azhar* (reproduksi blogspot, tafsir-al-azhar.blogspot.com/2014/03/albaqarah-1-5.html); M. Quraish Shihab, *Tafsir Al-Mishbah* Jilid 1 (salinan pindaian/OCR rezaervani.com, halaman digital 110–118); Kemenag, *Al-Qur'an dan Tafsirnya* (tafsir tahlili, cermin aplikita.com/quran/al-baqarah/1–5). Rujukan sekunder hanya sebagai pembanding: tesis UINSA tentang makna *al-kitāb* QS 2:2 menurut Al-Razi dan Quraish Shihab, dan kajian Kemenag Sulteng tentang QS 2:1–5.

**Validasi:** teks Tanzil v1.1 (cermin openquran); teks Arab + Saheeh International 2:1–5 (tartil.app); terjemahan Kemenag dua redaksi (quranpedia.app, bimasislam.kemenag.go.id, kitab.irnadizen.com); Saheeh International 2:2–2:5 (legacy.quran.com); pedoman transliterasi SKB 1987 (digilib.uin-suka.ac.id); pembahasan huruf muqaṭṭa'ah — tafwīḍ vs tafsir simbolik, ringkasan al-Qurṭubī/Ibnu Katsir (islamqa.info, quran.com tafsir Ma'arif al-Qur'an). Dossier pembanding: Prototipe Korpus Al-Fatihah (bagian Metode dan lapisan Qirā'āt & Rasm).

## 9. Berkas kerja subagen

- Teks & terjemahan: [dossier-teks-terjemahan-qs-2-1-5.md](sandbox://workspace/goals/qur-an-corpus-lab/hidden_files/dossier-teks-terjemahan-qs-2-1-5.md)
- Validasi: [validasi-al-baqarah-2-1-5.md](sandbox://workspace/goals/qur-an-corpus-lab/hidden_files/validasi-al-baqarah-2-1-5.md)
- Anotasi: [anotasi-al-baqarah-2-1-5.md](sandbox://workspace/quran-corpus/anotasi-al-baqarah-2-1-5.md)

## Prinsip penutup
Sama seperti Al-Fatihah — setiap klaim ada sumbernya; AI membantu, bukan menggantikan mufasir. Yang belum diputuskan dicatat sebagai belum diputuskan; yang belum diperiksa berlabel DRAF.
