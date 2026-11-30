# Dossier QS 2:111–115 — Surah Al-Baqarah, Juz 1

**Prototipe Korpus Al-Qur'an — Lab Korpus Al-Qur'an berbahasa Indonesia.**
**Tanggal:** 2026-11-30 · **Status:** DRAF (menunggu validasi manusia; lihat §7).
**Berkas kerja tim:** `dossier-teks-terjemahan-qs-2-111-115.md`, `anotasi-al-baqarah-2-111-115.md`,
`tafsir-al-baqarah-2-111-115.md`, `validasi-al-baqarah-2-111-115.md` (folder yang sama).

## Ringkasan eksekutif

- **Token: 108** (2:111 = 18; 2:112 = 17; 2:113 = 31; 2:114 = 30; 2:115 = 12).
  QAC = Quran.com API v4 = Tanzil, selisih 0. Bayna.co belum terverifikasi (404 pada kelima ayat).
  **Kumulatif Juz 1 s.d. 2:115 = 2.022 token** (1.914 s.d. 2:110 + 108).
- **Akar: 43 berbeda, 46 lema; 40 TERVALIDASI, 3 DRAF** warisan (a-l-h *Allāh* 6×,
  s-m-w *ism*, ʾ-kh-r *al-ākhirah*). Tingkat token berkonten: 54 TERVALIDASI, 8 DRAF.
  Komposisi: 62 berkonten + 39 fungsi + 7 nama diri = 108. Varian hitung tim validasi
  (67 berkonten + 39 fungsi + 2 nama diri; 46 akar, 47 lema; 43 TERVALIDASI, 3 DRAF)
  dicatat di §9.1 — selisihnya hanya konvensi nama kelompok (*al-jannah*, *hūdan*,
  *naṣārā*) sebagai nama diri vs berkonten; aritmetika keduanya sama.
- **Teks Arab terverifikasi programatis dari berkas Tanzil v1.1 asli** (SHA-256 identik;
  5/5 baris §3 exact byte-per-byte — diverifikasi tiga tim independen ditambah
  koordinator; 0 urutan syaddah/harakat tertukar). Draf pertama berkas kerja teks
  sempat gagal verifikasi (urutan syaddah/fathah tertukar saat pengetikan) dan
  sudah diperbaiki programatis dari berkas Tanzil — lihat §9.1 butir 8.
- **Tatweel 1×** (2:114 *al-ākhirati*) — deret antar-rentang (18 rentang, 2:26–30 s.d.
  2:111–115) kini 0/4/1/1/1/0/0/5/0/1/0/1/1/1/0/1/1/**1**. Dagger alif terbanyak dalam
  satu ayat sejauh ini: **9× di 2:113**.
- **Rukuk 14 = 2:104–112, berakhir di 2:112 — TERKONFIRMASI tiga saksi**
  (Bimas 'ain kecil U+08D6 sesudah 2:112, Quran.com `ruku_number`, AlQuranCloud `ruku`).
  **Rukuk 15 mulai 2:113. Mushaf Madinah: 2:111–112 hlm. 17; 2:113–115 hlm. 18**
  (2:113 membuka hlm. 18, dua saksi API; DRAF sampai cek cetak).
- **Catatan kaki Kemenag 2019 no. 35 ADA pada 2:111 dan no. 36 ADA pada 2:115** —
  nomor dan lokus terverifikasi dari laman Bimas langsung; isi dari payload RSC laman
  yang sama (bacaan langsung, bukan cermin) tetap DRAF sampai cek cetakan.
  Penomoran kini 31 (2:67) → 32 (2:102) → 33 (2:104) → 34 (2:108) → **35 (2:111)**
  → **36 (2:115)**.
- **Tafsir: rentang ketujuh berturut-turut yang sepenuhnya seimbang** (Hamka, Al-Mishbah,
  tahlili, ringkas lengkap 5/5; tidak ada uraian yang kosong). **Tetapi pola 2:81–105
  TIDAK kembali:** ringkas 2:111–115 BUKAN parafrasa dekat Al-Mishbah — pola campuran
  2:106–110 yang berlanjut, bahkan lebih jauh (materi khas Al-Mishbah absen total
  pada 2:111–114; 2:115 ambigu). Temuan DRAF, perlu konfirmasi cetakan *Tafsir
  Ringkas/Wajiz*.
- **Bukti ẓarf baru:** *ʿinda* (2:112:10), *baynahum* (2:113:25), *yawma* (2:113:26)
  berakar → berkonten (saksi keenam–kedelapan klasifikasi ẓarf per lokus);
  **preseden baru:** *fa-thamma* (2:115:6, LOC) **tanpa akar** → fungsi — label LOC
  saja tidak cukup; yang menentukan ada-tidaknya akar.
- **Akar kh-z-y naik DRAF → TERVALIDASI** (2:114:25; lokus 2:85:35 tetap DRAF tingkat
  token). **11 akar baru di Juz 1** (h-ʾ-t, b-r-h-n, w-j-h, l-y-s, ḥ-k-m, m-n-ʿ,
  s-ʿ-y, kh-r-b, sh-r-q, gh-r-b, w-s-ʿ).
- **Waqf Tanzil vs Bimas berbeda pada 4 dari 5 ayat** (hanya 2:111 sama) — tertinggi
  kedua seri ini setelah 5/5 pada 2:101–105. **Anomali baru:** token mandiri "ەۗ"
  (U+06D5 ARABIC LETTER AE + ۗ) pada Arab Bimas 2:114 — diduga artefak encoding,
  perlu cek tampilan laman.
- **Paralelisme terkuat: 2:112** — penutup *wa lā khawfun ʿalayhim wa lā hum
  yaḥzanūn* (ketiga di Juz 1 setelah 2:38 varian *fa-* dan 2:62 identik; se-Qur'an
  hanya 2:62, 2:112, 2:262, 2:274, 2:277). **2:111 ↔ 2:113 berbagi nol kata**
  meski sama-sama tentang klaim Yahudi/Nasrani — kaitan tematis, bukan leksikal.
- **2:113 (31 token) ayat terpanjang rentang ini; 2:102 (74 token) tetap ayat
  terpanjang Juz 1.**
- **Daftar DRAF gabungan: D-01 s.d. D-50** (§7).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Surah / ayat | Al-Baqarah (2), ayat 111–115 |
| Juz | 1 |
| Sifat surah | Madaniyah |
| Halaman Mushaf Madinah | 2:111–112 hlm. 17; 2:113–115 hlm. 18 (Quran.com + AlQuranCloud; DRAF sampai cek cetak); 2:113 membuka hlm. 18 |
| Rukuk | 14 = 2:104–112 (berakhir 2:112, tiga saksi); rukuk 15 mulai 2:113 |
| Rub' / hizb | Rub' ke-3 hizb 2 (dibuka 2:106; `rub_el_hizb_number` 7 untuk kelima ayat); rub' berikutnya dibuka 2:124 |
| Token (QAC) | 108 (18/17/31/30/12) |
| Teks Arab | Tanzil Uthmani v1.1, SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` |
| Terjemahan | Indonesia: Bimas Kemenag, atribusi Edisi Penyempurnaan 2019 (DRAF); Inggris: Saheeh International |
| Transliterasi | SKB 1987 (bacaan langsung Bimas, DRAF sampai cetakan) |
| Kumulatif Juz 1 | 2.022 token s.d. 2:115 |
| Tanggal | 2026-11-30 |

## §2 — Standar edisi

- **Teks Arab:** Tanzil Project, *Tanzil Quran Text (Uthmani, Version 1.1)*, CC BY 3.0.
  Berkas `hidden_files/tanzil/quran-uthmani-txt2.txt`, SHA-256 terverifikasi identik
  sesi ini oleh tiga tim dan koordinator. Tidak dinormalisasi; tatweel, dagger alif,
  alif waslah, dan tanda kecil dipertahankan apa adanya. Kolom Arab prototipe tetap
  Tanzil — jangan salin tatweel tambahan Quran.com (+9) atau ortografi Bimas yang
  disederhanakan.
- **Terjemahan Indonesia:** Bimas Islam Kemenag, atribusi *Edisi Penyempurnaan 2019*
  (LPMQ) — **DRAF** (D-01): laman Bimas dibaca langsung sesi ini (curl, HTTP 200,
  1.081.605 byte — ukuran sama persis dengan bacaan tim validasi dossier 2:106–110),
  tetapi label edisi tidak tampak eksplisit pada laman (0 kemunculan "2019"/
  "Penyempurnaan"/"LPMQ"). Terjemahan, transliterasi, Arab Bimas, waqf Bimas, dan
  catatan kaki di dossier ini semuanya bacaan langsung Bimas — bukan cermin
  (pertama kalinya tim teks sendiri berhasil membaca Bimas langsung sejak 2:101–105).
- **Terjemahan Inggris:** Saheeh International (Quran.com API v4, resource 20);
  ejaan "Saheeh" dan edisinya masih DRAF (D-32).
- **Transliterasi:** SKB 1987, satu sistem; Latin di §3 adalah Latin Bimas persis
  dari laman (audit tim di §3; anomali dicatat D-31).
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
  lama (D-36). Pra-2019 dari AlQuranCloud `id.indonesian` (DRAF sampai cek cetakan
  edisi lama).

## §3 — Teks per ayat

Teks Arab di bawah diekstrak programatis dari berkas Tanzil asli dan diverifikasi
byte-per-byte (SHA per ayat di §3.6). Transliterasi dan terjemahan Indonesia adalah
bacaan langsung Bimas (lihat §2). Terjemahan Inggris Saheeh International dari
Quran.com API v4 resource 20.

### §3.1 — QS 2:111 (klaim eksklusif surga)

**Arab (Tanzil):** وَقَالُوا۟ لَن يَدْخُلَ ٱلْجَنَّةَ إِلَّا مَن كَانَ هُودًا أَوْ نَصَٰرَىٰ ۗ تِلْكَ أَمَانِيُّهُمْ ۗ قُلْ هَاتُوا۟ بُرْهَٰنَكُمْ إِن كُنتُمْ صَٰدِقِينَ

**Transliterasi (Bimas):** *Wa qālū lay yadkhulal-jannata illā man kāna hūdan au naṣārā, tilka amāniyyuhum, qul hātū burhānakum in kuntum ṣādiqīn(a).*
Audit: *lay* = *lan* + *yadkhula* (idgam nūn + yā'); *yadkhulal-jannata* (asimilasi
alif-lam syamsiah); *au naṣārā* (Bimas menulis *au*, bukan *aw*; D-31).

**Terjemahan 2019 (Bimas langsung):** Mereka (Yahudi dan Nasrani) berkata, "Tidak akan masuk surga kecuali orang Yahudi atau Nasrani." [35] Itu (hanya) angan-angan mereka. Katakanlah (Nabi Muhammad), "Tunjukkan bukti kebenaranmu jika kamu orang-orang yang benar."

**Saheeh International:** And they say, "None will enter Paradise except one who is a Jew or a Christian." That is [merely] their wishful thinking. Say, "Produce your proof, if you should be truthful."

### §3.2 — QS 2:112 (penyerahan diri dan pahala; menutup rukuk 14)

**Arab (Tanzil):** بَلَىٰ مَنْ أَسْلَمَ وَجْهَهُۥ لِلَّهِ وَهُوَ مُحْسِنٌ فَلَهُۥٓ أَجْرُهُۥ عِندَ رَبِّهِۦ وَلَا خَوْفٌ عَلَيْهِمْ وَلَا هُمْ يَحْزَنُونَ

**Transliterasi (Bimas):** *Balā man aslama wajhahū lillāhi wa huwa muḥsinun falahū ajruhū 'inda rabbih(i), wa lā khaufun 'alaihim wa lā hum yaḥzanūn(a).*
Audit: *falahū* (fa + lahū tersambung); *khaufun* ditulis dengan tanwin -un penuh;
*ʿinda rabbih(i)* — jeda akhir klausa memakai (i).

**Terjemahan 2019 (Bimas langsung):** Tidak demikian! Orang yang menyerahkan diri sepenuhnya kepada Allah serta berbuat ihsan, akan mendapat pahala di sisi Tuhannya, tidak ada rasa takut yang menimpa mereka, dan mereka pun tidak bersedih.

**Saheeh International:** Yes, [on the contrary], whoever submits his face [i.e., self] in Islām to Allāh while being a doer of good will have his reward with his Lord. And no fear will there be concerning them, nor will they grieve.

### §3.3 — QS 2:113 (saling menafikan Yahudi-Nasrani; membuka rukuk 15 dan hlm. 18)

**Arab (Tanzil):** وَقَالَتِ ٱلْيَهُودُ لَيْسَتِ ٱلنَّصَٰرَىٰ عَلَىٰ شَىْءٍ وَقَالَتِ ٱلنَّصَٰرَىٰ لَيْسَتِ ٱلْيَهُودُ عَلَىٰ شَىْءٍ وَهُمْ يَتْلُونَ ٱلْكِتَٰبَ ۗ كَذَٰلِكَ قَالَ ٱلَّذِينَ لَا يَعْلَمُونَ مِثْلَ قَوْلِهِمْ ۚ فَٱللَّهُ يَحْكُمُ بَيْنَهُمْ يَوْمَ ٱلْقِيَٰمَةِ فِيمَا كَانُوا۟ فِيهِ يَخْتَلِفُونَ

**Transliterasi (Bimas):** *Wa qālatil-yahūdu laisatin-naṣārā 'alā syai'(in), wa qālatin-naṣārā laisatil-yahūdu 'alā syai'(in), wa hum yatlūnal-kitāb(a), każālika qālal-lażīna lā ya'lamūna miṡla qaulihim, fallāhu yaḥkumu bainahum yaumal-qiyāmati fīmā kānū fīhi yakhtalifūn(a).*
Audit: *laisatin-naṣārā* (laisat + an-naṣārā tersambung); *każālika*,
*qālal-lażīna* (ż = żāl, SKB 1987); *fallāhu* (fa + Allāhu tersambung);
*yaumal-qiyāmati* (yawm + al-qiyāmah). Artefak HTML: spasi ganda pada Latin Bimas
di dua tempat — *laisatin-naṣārā  'alā* dan *ya'lamūna  miṡla* — dan spasi ganda
pula pada Arab Bimas sesudah *al-kitāb* ۗ (D-26).

**Terjemahan 2019 (Bimas langsung):** Orang Yahudi berkata, "Orang Nasrani itu tidak menganut sesuatu (agama yang benar)" dan orang-orang Nasrani (juga) berkata, "Orang-orang Yahudi tidak menganut sesuatu (agama yang benar)," padahal mereka membaca Kitab. Demikian pula orang-orang yang tidak berilmu (musyrik Arab) berkata seperti ucapan mereka itu. Allah akan memberi putusan di antara mereka pada hari Kiamat tentang apa (agama) yang mereka perselisihkan.

**Saheeh International:** The Jews say, "The Christians have nothing [true] to stand on," and the Christians say, "The Jews have nothing to stand on," although they [both] recite the Scripture. Thus do those who know not [i.e., the polytheists] speak the same as their words. But Allāh will judge between them on the Day of Resurrection concerning that over which they used to differ.

### §3.4 — QS 2:114 (menghalangi masjid dan berusaha merobohkannya)

**Arab (Tanzil):** وَمَنْ أَظْلَمُ مِمَّن مَّنَعَ مَسَٰجِدَ ٱللَّهِ أَن يُذْكَرَ فِيهَا ٱسْمُهُۥ وَسَعَىٰ فِى خَرَابِهَآ ۚ أُو۟لَٰٓئِكَ مَا كَانَ لَهُمْ أَن يَدْخُلُوهَآ إِلَّا خَآئِفِينَ ۚ لَهُمْ فِى ٱلدُّنْيَا خِزْىٌ وَلَهُمْ فِى ٱلْـَٔاخِرَةِ عَذَابٌ عَظِيمٌ

**Transliterasi (Bimas):** *Wa man aẓlamu mim mam mana'a masājidallāhi ay yużkara fīhasmuhū wa sa'ā fī kharābihā, ulā'ika mā kāna lahum ay yadkhulūhā illā khā'ifīn(a), lahum fid-dun-yā khizyuw wa lahum fil-ākhirati 'ażābun 'aẓīm(un).*
Audit: *mim mam* (min + man, iqlab nūn + mīm); *ay yużkara* (an + yudhkar, idgam);
*fīhasmuhū* (fīhā + ismuhū tersambung); *fid-dun-yā* (fī + ad-dunyā, ditulis
berstrip — ejaan Bimas yang janggal, D-31); *khizyuw* (khizyun + wa tersambung);
*fil-ākhirati* (fī + al-ākhirati).

**Terjemahan 2019 (Bimas langsung):** Siapakah yang lebih zalim daripada orang yang melarang masjid-masjid Allah digunakan sebagai tempat berzikir di dalamnya dan berusaha merobohkannya? Mereka itu tidak pantas memasukinya, kecuali dengan rasa takut (kepada Allah). Mereka mendapat kehinaan di dunia dan mendapat azab yang berat di akhirat.

**Saheeh International:** And who are more unjust than those who prevent the name of Allāh from being mentioned [i.e., praised] in His mosques and strive toward their destruction. It is not for them to enter them except in fear. For them in this world is disgrace, and they will have in the Hereafter a great punishment.

### §3.5 — QS 2:115 (timur dan barat milik Allah; "wajah Allah")

**Arab (Tanzil):** وَلِلَّهِ ٱلْمَشْرِقُ وَٱلْمَغْرِبُ ۚ فَأَيْنَمَا تُوَلُّوا۟ فَثَمَّ وَجْهُ ٱللَّهِ ۚ إِنَّ ٱللَّهَ وَٰسِعٌ عَلِيمٌ

**Transliterasi (Bimas):** *Wa lillāhil-masyriqu wal-magrib(u), fa'ainamā tuwallū faṡamma wajhullāh(i), innallāha wāsi'un 'alīm(un).*
Audit: *fa'ainamā* (fa + aynamā); *faṡamma* (ṡ = ṡā', SKB 1987); *wajhullāh(i)*
(wajhu + Allāh tersambung); *wāsi'un* ('ain ditulis ').

**Terjemahan 2019 (Bimas langsung):** Hanya milik Allah timur dan barat. Ke mana pun kamu menghadap, di sanalah wajah Allah. [36] Sesungguhnya Allah Maha Luas lagi Maha Mengetahui.

**Saheeh International:** And to Allāh belongs the east and the west. So wherever you [might] turn, there is the Face of Allāh. Indeed, Allāh is all-Encompassing and Knowing.

### §3.6 — Hitungan token (QAC vs Quran.com vs Tanzil)

| Ayat | QAC | Quran.com `words` (kata saja) | Quran.com (termasuk penanda `end`) | Token spasi mentah Tanzil | Selisih QAC vs Quran.com |
|---|---|---|---|---|---|
| 2:111 | 18 | 18 | 19 | 20 | 0 |
| 2:112 | 17 | 17 | 18 | 17 | 0 |
| 2:113 | 31 | 31 | 32 | 33 | 0 |
| 2:114 | 30 | 30 | 31 | 32 | 0 |
| 2:115 | 12 | 12 | 13 | 14 | 0 |
| **Total 2:111–115** | **108** | **108** | **113** | **116** | **0** |

**Kumulatif Juz 1 s.d. 2:115: 1.914 + 108 = 2.022 token.** Selisih token spasi
mentah Tanzil vs QAC sepenuhnya dijelaskan oleh tanda waqf yang berdiri sebagai
token spasi tersendiri: 2:111: 20 − 2 (ۗ ×2) = 18; 2:112: 17 − 0 = 17
(satu-satunya ayat rentang ini tanpa tanda waqf sama sekali pada Tanzil — dan ayat
pertama sejak 2:101 yang tanpa waqf pada Tanzil); 2:113: 33 − 2 (ۗ, ۚ) = 31;
2:114: 32 − 2 (ۚ ×2) = 30; 2:115: 14 − 2 (ۚ ×2) = 12. **Tidak ada perbedaan
segmentasi kata antara QAC dan Quran.com di rentang ini.** Angka array Quran.com
yang lebih besar 1 per ayat hanyalah satu penanda `end` (simbol akhir ayat) per
ayat. Bayna.co 404 pada kelima ayat. **2:113 (31 token) dan 2:114 (30 token)**
adalah dua ayat terpanjang rentang ini; di bawah 2:102 (74), 2:61 (59), dan 2:85
(49) di Juz 1 sejauh ini.

**Verifikasi teks Arab (koordinator, independen, programatis):** SHA-256 berkas
`4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` identik.
Kelima baris §3 **exact=True 5/5** byte-per-byte terhadap berkas Tanzil asli.

| Ayat | Panjang (karakter) | Tanpa spasi | Byte UTF-8 | SHA-256 teks ayat (penuh) |
|---|---|---|---|---|
| 2:111 | 150 | 131 | 281 | `784602c474feb5637685aaf088d10a46e0524b1b7b0076ae32bab79f12ffb4a5` |
| 2:112 | 135 | 119 | 254 | `539f8e12674420614027b008f3b255e01c4329afb4772d99d1950dde928af5d9` |
| 2:113 | 291 | 259 | 550 | `a00f64f2ac6a70e4afcd1064425d2574c7adb54c8e9f386e381df5cdedea8ce6` |
| 2:114 | 245 | 214 | 459 | `f4e0103f84949b96272c93e8e3eab8ff14d97b3ffa67a5a8f330d6eb3b4eda51` |
| 2:115 | 115 | 102 | 217 | `043749e1b2342eb79a1b526d28399d370ad6fe02dcf14b5d77427e04683142b3` |

**Cek eksplisit urutan syaddah/harakat (koordinator):** 20 syaddah pada rentang ini
(2:111 ×3, 2:112 ×2, 2:113 ×4, 2:114 ×5, 2:115 ×6), semuanya berpola kanonik
(huruf + syaddah + harakat), **0 pola tertukar** — tidak ada kegagalan seperti
draf pertama 2:101–105 dan 2:106–110.

### §3.7 — Perbandingan redaksi: 2019 vs pra-2019 vs Quran.com resource 33

Resource 33 diperlakukan sebagai **redaksi ketiga**, bukan saksi 2019 dan bukan
redaksi lama (D-36). Teks pra-2019 dari AlQuranCloud `id.indonesian` (DRAF sampai
cek cetakan edisi lama).

**2:111** — R33: "Dan mereka (Yahudi dan Nasrani) berkata, "Tidak akan masuk surga kecuali orang Yahudi atau Nasrani." Itu (hanya) angan-angan mereka. Katakanlah, "Tunjukkan bukti kebenaranmu jika kamu orang yang benar."" Beda 2019 vs R33: "Dan mereka" → "Mereka"; 2019 menambah "(Nabi Muhammad)"; "jika kamu orang yang benar" → "jika kamu orang-orang yang benar"; 2019 menambah catatan kaki no. 35. Pra-2019: "Dan mereka (Yahudi dan Nasrani) berkata: "Sekali-kali tidak akan masuk surga kecuali orang-orang (yang beragama) Yahudi atau Nasrani". Demikian itu (hanya) angan-angan mereka yang kosong belaka. Katakanlah: "Tunjukkanlah bukti kebenaranmu jika kamu adalah orang yang benar"."

**2:112** — R33: "Tidak! Barang siapa menyerahkan diri sepenuhnya kepada Allah, dan dia berbuat baik, dia mendapat pahala di sisi Tuhannya dan tidak ada rasa takut pada mereka dan mereka tidak bersedih hati." Beda 2019 vs R33: "Tidak!" → "Tidak demikian!"; "Barang siapa" → "Orang yang"; "dan dia berbuat baik" → "serta berbuat ihsan"; "dia mendapat pahala" → "akan mendapat pahala"; "tidak ada rasa takut pada mereka" → "tidak ada rasa takut yang menimpa mereka"; "dan mereka tidak bersedih hati" → "dan mereka pun tidak bersedih". **Catatan diagnostik:** pada "Tidak demikian" ini, 2019 sejalan dengan pra-2019 melawan R33 ("Tidak!") — R33 di sini lebih jauh dari keduanya.

**2:113** — R33: "Dan orang Yahudi berkata, "Orang Nasrani itu tidak memiliki sesuatu (pegangan)," dan orang-orang Nasrani (juga) berkata, "Orang-orang Yahudi tidak memiliki sesuatu (pegangan)," padahal mereka membaca Kitab. Demikian pula orang-orang yang tidak berilmu, berkata seperti ucapan mereka itu. Maka Allah akan mengadili mereka pada hari Kiamat, tentang apa yang mereka perselisihkan." Beda 2019 vs R33: "Dan orang Yahudi" → "Orang Yahudi"; "tidak memiliki sesuatu (pegangan)" → "tidak menganut sesuatu (agama yang benar)" (×2); "orang-orang yang tidak berilmu, berkata" → "orang-orang yang tidak berilmu (musyrik Arab) berkata"; "Maka Allah akan mengadili mereka" → "Allah akan memberi putusan di antara mereka"; "tentang apa yang mereka perselisihkan" → "tentang apa (agama) yang mereka perselisihkan".

**2:114** — R33: "Dan siapakah yang lebih zalim daripada orang yang melarang di dalam masjid-masjid Allah untuk menyebut nama-Nya, dan berusaha merobohkannya? Mereka itu tidak pantas memasukinya kecuali dengan rasa takut (kepada Allah). Mereka mendapat kehinaan di dunia dan di akhirat mendapat azab yang berat." Beda 2019 vs R33: "Dan siapakah" → "Siapakah"; "melarang di dalam masjid-masjid Allah untuk menyebut nama-Nya" → "melarang masjid-masjid Allah digunakan sebagai tempat berzikir di dalamnya"; "Mereka itu tidak pantas memasukinya kecuali dengan rasa takut" → "Mereka itu tidak pantas memasukinya, kecuali dengan rasa takut"; "Mereka mendapat kehinaan di dunia dan di akhirat mendapat azab yang berat" → "Mereka mendapat kehinaan di dunia dan mendapat azab yang berat di akhirat".

**2:115** — R33: "Dan milik Allah timur dan barat. Ke manapun kamu menghadap di sanalah wajah Allah. Sungguh, Allah Mahaluas, Maha Mengetahui." Beda 2019 vs R33: "Dan milik Allah" → "Hanya milik Allah"; "Ke manapun kamu menghadap di sanalah wajah Allah" → "Ke mana pun kamu menghadap, di sanalah wajah Allah"; "Sungguh, Allah Mahaluas, Maha Mengetahui" → "Sesungguhnya Allah Maha Luas lagi Maha Mengetahui"; 2019 menambah catatan kaki no. 36. **Varian ejaan diagnostik:** "Mahaluas" (R33, satu kata) vs **"Maha Luas" (2019, dua kata)** — paralel dengan temuan dossier 2:106–110 ("Mahakuasa" cermin vs "Maha Kuasa" Bimas langsung, D-03); pola 2019 di laman Bimas adalah dua kata untuk frasa *Maha + sifat* (D-04).

**Catatan kaki Kemenag 2019 di rentang ini (nomor, lokus, dan isi — dari laman Bimas langsung, payload RSC; isi tetap DRAF sampai cek cetakan, D-02/D-03):**
- **No. 35 — pada 2:111** (menempel pada akhir kalimat pertama, sesudah *"orang Yahudi atau Nasrani."*): "Orang Yahudi mengatakan bahwa mereka saja yang akan masuk surga. Orang Nasrani pun meyakini bahwa hanya merekalah yang akan masuk surga."
- **No. 36 — pada 2:115** (menempel pada akhir kalimat kedua, sesudah *"di sanalah wajah Allah."*): "Wajah Allah (wajhullāh) bisa berarti 'Zat Allah Swt'. atau 'rida Allah Swt.', sedangkan yang dimaksud di sini adalah arah kiblat yang diridai oleh Allah Swt. saat seseorang tidak bisa menentukan arah kiblat karena alasan tertentu. Maksud ini tergambar dalam sebab nuzul yang dituturkan oleh 'Amir bin Rabi'ah r.a. Dia berkata, "Kami menemani Rasulullah saw. dalam sebuah perjalanan. Tiba-tiba langit tertutup mendung sehingga kami kesulitan menentukan arah kiblat. Kami pun salat dan memberi tanda (pada arah salat kami). Ketika matahari muncul, kami sadar telah salat tanpa menghadap ke arah kiblat. Kami laporkan hal ini kepada Rasulullah, lalu turunlah ayat ini." (Riwayat Ibnu Majah, al-Baihaqi, dan at-Tirmizi)."
- **Tidak ada catatan kaki pada 2:112, 2:113, dan 2:114** (payload RSC laman: `footnotes: $undefined` pada ketiga ayat).
- **Penomoran terkonfirmasi berurutan:** no. 31 (2:67) → no. 32 (2:102) → no. 33 (2:104) → no. 34 (2:108) → **no. 35 (2:111)** → **no. 36 (2:115)** (D-28). Laman Bimas memuat tombol catatan kaki bernomor 4 s.d. 82 di Surah Al-Baqarah (158 tombol); nomor 1–3 tidak ada pada laman ini (D-27).
- Sisipan kurung penjelas (bukan terjemahan harfiah) di rentang ini: "(Yahudi dan Nasrani)", "(Nabi Muhammad)" (2:111); "(agama yang benar)" ×2, "(musyrik Arab)", "(agama)" (2:113); "(kepada Allah)" (2:114) — D-29. Angka "[35]"/"[36]" adalah tombol rujukan catatan kaki Bimas yang terrender sebagai angka — bukan bagian kalimat terjemahan (D-30).
- Catatan: API menyertakan penanda catatan kaki Quran.com (`<sup foot_note=…>`) pada 2:111 ("surga", `foot_note=134995`) dan 2:115 ("Face", `foot_note=195965`) — itu catatan kaki Quran.com atas Saheeh, **bukan** catatan kaki Kemenag; kedua endpoint mengembalikan 404 (D-36).

### §3.8 — Halaman mushaf, tanda waqf, dan codepoint khusus

| Ayat | Quran.com `page_number` | AlQuranCloud `page` | Keterangan |
|---|---|---|---|
| 2:111 | 17 | 17 | — |
| 2:112 | 17 | 17 | Halaman 17 berakhir pada 2:112 (AlQuranCloud); 2:113 membuka halaman 18 |
| 2:113 | 18 | 18 | **Membuka halaman 18 — terverifikasi dua saksi API** |
| 2:114 | 18 | 18 | — |
| 2:115 | 18 | 18 | — |

Kedua saksi API sepakat (17 / 17 / 18 / 18 / 18); tetap DRAF sampai dicek ke cetakan Mushaf Madinah (D-22).

**Tanda waqf — Tanzil (Madinah) vs Bimas (Mushaf Standar Indonesia, baca langsung).** Arti tanda: ۖ U+06D6 *ṣalā* (boleh berhenti, melanjutkan lebih utama); ۗ U+06D7 *qalā* (boleh melanjutkan, berhenti lebih utama); ۚ U+06DA *jīm* (waqf jā'iz); ۙ U+06D9 *lā* (jangan berhenti); ۘ U+06D8 *mīm* (waqf lāzim, harus berhenti — tidak muncul di rentang ini).

| Ayat | Tanzil (posisi) | Bimas (posisi) | Selisih |
|---|---|---|---|
| 2:111 | ۗ stl. *naṣārā*; ۗ stl. *amāniyyuhum* | ۗ stl. *naṣārā*; ۗ stl. *amāniyyuhum* (keduanya token mandiri) | **Sama** |
| 2:112 | — (tidak ada tanda waqf) | ۖ menempel stl. *rabbihī*; 'ain kecil U+08D6 token mandiri di akhir ayat | **Berbeda** — Bimas menambah ۖ dan 'ain kecil rukuk |
| 2:113 | ۗ stl. *al-kitāb*; ۚ stl. *qawlihim* | ۖ menempel stl. *shay'in* (1); ۙ menempel stl. *shay'in* (2); ۗ menempel stl. *al-kitāb*; ۚ token mandiri stl. *qawlihim* | **Berbeda** — Bimas menambah ۖ dan ۙ (tanda *lā*, U+06D9) |
| 2:114 | ۚ stl. *kharābihā*; ۚ stl. *khā'ifīn* | ۗ menempel stl. *kharābihā*; token mandiri "ەۗ" (U+06D5 + U+06D7) stl. *khā'ifīn* | **Berbeda** — ۚ → ۗ di kedua posisi + anomali U+06D5 (D-25) |
| 2:115 | ۚ stl. *al-maghrib*; ۚ stl. *wajhullāh* | — (tanpa tanda stl. *al-maghrib*); ۗ token mandiri stl. *wajhullāh* | **Berbeda** — Bimas menghilangkan 1 tanda dan memakai ۗ di tempat ۚ |

**Waqf berbeda pada 4 dari 5 ayat** (hanya 2:111 sama) — tertinggi kedua seri ini setelah 5/5 pada 2:101–105 (D-24). Pola Bimas di rentang ini: (a) menambah tanda di mana Tanzil tidak punya (ۖ di 2:112, ۖ + ۙ di 2:113); (b) mengganti ۚ Tanzil dengan ۗ (2:114 ×2, 2:115 ×1); (c) menghilangkan ۚ sesudah *al-maghrib* (2:115). Arahnya tidak searah — Bimas kadang lebih "berat" (ۗ di tempat ۚ), kadang lebih "ringan" (menghilangkan tanda). Tanda waqf Bimas sebagian menempel pada token kata, sebagian token mandiri; Tanzil selalu token mandiri pada rentang ini (kecuali 2:112 yang tanpa tanda). Kolom waqf prototipe harus per sumber; jangan samakan. Catatan: ۙ U+06D9 (*lā*) pada Bimas 2:113 sudah pernah tercatat pada Bimas 2:101 — bukan kemunculan pertama di seri ini.

**Anomali U+06D5 pada Bimas (D-25):** token mandiri "ەۗ" pada 2:114 — huruf pertama adalah U+06D5 ARABIC LETTER AE (ە), diikuti ۗ U+06D7. Pola "ە + tanda waqf" sebagai token mandiri muncul 6 kali di Surah 2 pada laman Bimas (2:10 "ەۙ", 2:114 "ەۗ", 2:219 "ەۗ", 2:235 "ەۗ", 2:255 "ەۚ", 2:282 "ەۗ") — selalu mendahului tanda waqf yang pada Tanzil berdiri sendiri tanpa huruf itu. Dugaan sementara: artefak encoding/rendering data Bimas untuk suatu tanda kecil, bukan huruf AE yang bermakna; belum dapat dipastikan tanpa melihat tampilan laman (perlu cek live browser). Jangan salin "ە" ke kolom Arab Tanzil.

**Codepoint khusus per ayat (dihitung programatis dari berkas Tanzil; diverifikasi ulang koordinator — semua angka cocok):**

| Codepoint | Nama (Unicode) | 2:111 | 2:112 | 2:113 | 2:114 | 2:115 | Total |
|---|---|---|---|---|---|---|---|
| U+0640 ـ | ARABIC TATWEEL | 0 | 0 | 0 | **1** (`ٱلْـَٔاخِرَةِ`) | 0 | **1** |
| U+0670 ٰ | ARABIC LETTER SUPERSCRIPT ALEF (dagger alif) | 4 | 1 | 9 | 3 | 1 | **18** |
| U+0671 ٱ | ARABIC LETTER ALEF WASLA | 1 | 0 | 8 | 4 | 4 | **17** |
| U+0653 ٓ | ARABIC MADDAH ABOVE | 0 | 1 | 0 | 4 | 0 | **5** |
| U+0654 ٔ | ARABIC HAMZA ABOVE | 0 | 0 | 0 | 1 (`ٱلْـَٔاخِرَةِ`) | 0 | **1** |
| U+06E2 ۢ | ARABIC SMALL HIGH MEEM (mīm kecil, iqlab) | 0 | 0 | 0 | 0 | 0 | **0** |
| U+06DF ۟ | ARABIC SMALL HIGH ROUNDED ZERO (nol kecil) | 2 | 0 | 1 | 1 | 1 | **5** |
| U+06E5 ۥ | ARABIC SMALL WAW (ṣilah wāw) | 0 | 3 | 0 | 1 | 0 | **4** |
| U+06E6 ۦ | ARABIC SMALL YEH (ṣilah yā') | 0 | 1 | 0 | 0 | 0 | **1** |
| U+06D6 ۖ | waqf *ṣalā* | 0 | 0 | 0 | 0 | 0 | **0** |
| U+06D7 ۗ | waqf *qalā* | 2 | 0 | 1 | 0 | 0 | **3** |
| U+06DA ۚ | waqf *jīm* | 0 | 0 | 1 | 2 | 2 | **5** |
| U+06D8 ۘ | waqf *lāzim* | 0 | 0 | 0 | 0 | 0 | **0** |
| U+06D9 ۙ | waqf *lā* | 0 | 0 | 0 | 0 | 0 | **0** |
| U+06DE ۞ | ARABIC START OF RUB EL HIZB | 0 | 0 | 0 | 0 | 0 | **0** |

**Deret tatweel antar-rentang** (18 rentang, 2:26–30 s.d. 2:111–115) kini **0/4/1/1/1/0/0/5/0/1/0/1/1/1/0/1/1/1** — rentang ini menyumbang **1** (2:114, *al-ākhirati*; tatweel di sini melekat pada hamzah, bukan pemisah seperti *tasʾalū* di 2:108). Dagger alif 9× di 2:113 adalah **terbanyak dalam satu ayat sejauh ini di Juz 1**.

**Tidak ada** di rentang ini (Tanzil): U+06D8 (mīm/lāzim), U+06D9 (lā), U+06DB (muʿānaqah), U+06DC/U+06EC/U+06ED (ligatur ṣilah), U+06E2 (mīm kecil — berbeda dengan 2:109), U+08F0–U+08F2 (tanwin terbuka), saktah, sajdah, rub' ۞, 'ain kecil U+08D6 (penanda rukuk hanya ada pada Bimas).

**Perbedaan encoding Bimas vs Tanzil (di luar waqf):** Bimas mengodekan ṣilah **bukan** dengan U+06E5/U+06E6, melainkan dengan U+0657 ARABIC INVERTED DAMMA (ṣilah waw) dan U+0656 ARABIC SUBSCRIPT ALEF (ṣilah yā'). Ini perbedaan encoding antar-sumber, bukan perbedaan teks; kolom Arab prototipe tetap Tanzil.

**Saksi teks Arab kedua dan ketiga:** Quran.com `text_uthmani` identik byte-per-byte dengan Tanzil pada 2:112 dan 2:115 (2/5), tetapi pada 2:111, 2:113, dan 2:114 Quran.com **menyisipkan satu tatweel U+0640 sebelum dagger alif** (2:111 ×3, 2:113 ×4, 2:114 ×2 — total **9 sisipan**, terbanyak sejauh ini dalam satu rentang) — perbedaan rendering/font, bukan teks; jangan salin (D-33). AlQuranCloud `quran-uthmani` berbeda pada **5/5 ayat** — sistematis: sukun U+06E1, tanwin terbuka U+08F1/U+08F2, yeh/kaf gaya Persia (U+06CC/U+06A9), waqf menempel, tatweel sebelum dagger alif, **plus ۚ tambahan sesudah *balā* di 2:112 yang tidak ada pada Tanzil**, serta artefak U+200A (hair space) + U+2060 (word joiner) pada 2:113 dan 2:115. Jangan pakai AlQuranCloud sebagai saksi teks Arab (D-34).

### §3.9 — Paralelisme — diperiksa kata-per-kata dari berkas Tanzil

Normalisasi: harakat dihapus, ٱ/أ/إ/آ→ا, ى→ي, dagger alif (U+0670)→ا kecuali sesudah alif maksura (dihapus), tatweel dan tanda waqf/rub' dihapus.

**Dalam rentang 2:111–115 — irisan kata antar-ayat (ternormalisasi):**
- 2:111 ∩ 2:112: hanya *man* (1 kata).
- 2:111 ∩ 2:113: **irisan kosong** — kedua ayat sama-sama tentang klaim Yahudi/Nasrani, tetapi kosakatanya berbeda (*wa qālū* vs *wa qālat*, *naṣārā* tanpa alif-lam vs *an-naṣārā*). Kaitan keduanya tematis, bukan leksikal.
- 2:111 ∩ 2:114: *illā*, *inna*, *kāna* (3 kata fungsi).
- 2:111 ∩ 2:115: hanya *inna*.
- 2:112 ∩ 2:113, 2:112 ∩ 2:114, 2:112 ∩ 2:115, 2:113 ∩ 2:114, 2:113 ∩ 2:115: **irisan kosong**.
- 2:114 ∩ 2:115: *Allāh*, *inna*.
- **Rentang ini nyaris tanpa tumpang-tindih leksikal antar-ayat** — berbeda tajam dengan 2:106–110 yang diikat *alam taʿlam* dan *ʿalā kulli shayʾin qadīr*. Yang mengikat 2:111–115 adalah tema (klaim Yahudi/Nasrani → jawaban → putusan → ancaman → kiblat), bukan frasa berulang.

**Paralelisme dengan ayat lain:**
- **2:111 ↔ 2:113 — pasangan klaim Yahudi/Nasrani.** 2:111: *wa qālū lan yadkhula al-jannata illā man kāna hūdan aw naṣārā* (klaim bersama tentang surga); 2:113: *wa qālat al-yahūd laysat an-naṣārā ʿalā shayʾin wa qālat an-naṣārā laysat al-yahūd ʿalā shayʾin* (klaim saling menafikan, struktur cermin internal). 2:111 dijawab 2:112 (*balā* — "tidak demikian!"), 2:113 dijawab *fa-Allāhu yaḥkumu baynahum* (Allah yang akan memutuskan).
- **2:112 — penutup *wa lā khawfun ʿalayhim wa lā hum yaḥzanūn*.** Frasa ini (ternormalisasi) muncul di **2:62 dan 2:112** dalam 2:1–115, dan di seluruh Qur'an hanya di 2:62, 2:112, 2:262, 2:274, 2:277. Varian dengan *fa-* (*fa-lā khawfun…*) ada di 2:38. Jadi 2:112 adalah kemunculan ketiga formula ini di Juz 1 (2:38 varian *fa-*, 2:62 identik, 2:112 identik). Bandingkan: 2:62 *fa-lahum ajruhum ʿinda rabbihim wa lā khawfun…* (jamak, *rabbihim*) vs 2:112 *fa-lahū ajruhū ʿinda rabbihī wa lā khawfun…* (tunggal, *rabbihī*) — struktur sama, persona berbeda.
- **2:112 — *man aslama wajhahu lillāhi wa huwa muḥsin*.** Frasa ini **hanya muncul di 2:112 di seluruh Qur'an**. Tidak ada paralel leksikal lain untuk *aslama wajhahu*.
- **2:111 — *qul hātū burhānakum in kuntum ṣādiqīn*.** Hanya muncul di **2:111 dan 27:64** di seluruh Qur'an. Frasa *lan yadkhula al-jannata* hanya di 2:111; *tilka amāniyyuhum* hanya di 2:111.
- **2:113 — *fa-Allāhu yaḥkumu baynahum yawma al-qiyāmati fīmā kānū fīhi yakhtalifūn*.** Frasa lengkap ini **hanya di 2:113** di seluruh Qur'an. Sub-frasa *fīmā kānū fīhi yakhtalifūn* muncul juga di 10:93, 16:124, 32:25, 45:17 (32:25 paling dekat: *inna rabbaka huwa yafṣilu baynahum yawma al-qiyāmati fīmā kānū fīhi yakhtalifūn* — *yafṣilu* vs *yaḥkumu*, *rabbaka* vs *Allāh*).
- **2:114 — *wa man aẓlamu mimman manaʿa masājida Allāhi an yudhkara fīhā ismuhū*.** Frasa ini **hanya di 2:114** di seluruh Qur'an. Penutup *lahum fī ad-dunyā khizyun wa lahum fī al-ākhirati ʿadhābun ʿaẓīm* muncul juga di **5:41** (hanya dua tempat ini di seluruh Qur'an). Kata *khizy* dalam 2:1–115 hanya di 2:85 dan 2:114; *ʿadhābun ʿaẓīm* dalam 2:1–115 hanya di 2:7 dan 2:114.
- **2:115 — *inna Allāha wāsiʿun ʿalīm*.** Hanya di 2:115 di seluruh Qur'an. Pasangan *wāsiʿun ʿalīm* muncul juga di 2:247, 2:261, 2:268, 3:73, 5:54, 24:32. Frasa *fa-aynamā tuwallū fa-thamma wajhu Allāh* hanya di 2:115.
- **Hapax dan frasa unik dalam 2:1–115 (ternormalisasi):** *hūdan* hanya di 2:111; *burhānakum* hanya di 2:111; *muḥsin* hanya di 2:112; *masājid*, *kharābihā*, *khāʾifīn* hanya di 2:114; *al-mashriq*, *wāsiʿ* hanya di 2:115; *yaḥkumu*, *yakhtalifūn*, *qawlihim* hanya di 2:113; *ʿalā kulli shayʾin qadīr* **tidak** muncul di rentang ini (terakhir 2:109) — rentang ini menutup rangkaian 2:104–112 tanpa penutup formula itu.
- **2:113 — *yawm al-qiyāmah* kedua di Juz 1** (sebelumnya 2:85). *ahl al-kitāb* TIDAK muncul di 2:111–115 (dalam 2:1–115 hanya di 2:105 dan 2:109); pada 2:111–113 kelompok itu disebut langsung sebagai Yahudi dan Nasrani.

### §3.10 — Batas rukuk dan rub'

| Ayat | AlQuranCloud `ruku` | Quran.com `ruku_number` | `hizbQuarter` | Keterangan |
|---|---|---|---|---|
| 2:111 | 14 | 14 | 7 | Rukuk 14 |
| 2:112 | 14 | 14 | 7 | Rukuk 14 — **berakhir di sini** |
| 2:113 | 15 | 15 | 7 | **Rukuk 15 mulai di sini**; membuka hlm. 18 |
| 2:114 | 15 | 15 | 7 | Rukuk 15 |
| 2:115 | 15 | 15 | 7 | Rukuk 15 |

- **Rukuk 14 berakhir di 2:112 — terkonfirmasi tiga saksi.** (1) Bimas: 'ain kecil U+08D6 sebagai token mandiri sesudah blok `ayat-112` (dibaca langsung sesi ini); tidak ada 'ain kecil di dalam blok `ayat-111` s.d. `ayat-115` kecuali itu. Daftar 'ain kecil Bimas di Surah 2 juga memuat 2:103 — mengonfirmasi rukuk 14 dimulai 2:104 — dan **tidak** memuat 2:113. (2) Quran.com: `ruku_number` 14 untuk 2:111–2:112, 15 mulai 2:113. (3) AlQuranCloud: `ruku` 14 untuk 2:111–2:112, 15 untuk 2:113–2:115. Jadi **rukuk 14 = 2:104–2:112**; **rukuk 15 mulai 2:113** (D-21).
- **Rub' ke-3 hizb 2 sedang berjalan** — dibuka di 2:106 (۞, dossier 2:106–110); kelima ayat rentang ini `rub_el_hizb_number` 7 / `hizbQuarter` 7, tanpa ۞ baru pada Tanzil. Rub' berikutnya (ke-4 hizb 2) dibuka di **2:124** — baris Tanzil `2|124|…` diawali ۞ (diverifikasi programatis sesi ini), konsisten dengan daftar ۞ Surah 2 (2:26, 2:44, 2:60, 2:75, 2:92, 2:106, 2:124) (D-23).
- Tidak ada sajdah (`sajdah_number` null pada kelima ayat, Quran.com; `sajdah` null, AlQuranCloud).
- **Perikop prototipe:** 2:111–112 satu unit argumentasi (klaim → bantahan "Tidak demikian!"); 2:113 membuka perikop baru; rukuk 15 memisahkan kedua unit ini — jangan dipotong di tengah 2:112/2:113 saat menyusun perikop prototipe.

## §4 — Anotasi kata

Kolom Arab pada tabel di bawah diambil **programatis dari berkas Tanzil v1.1**
(SHA-256 terverifikasi identik sesi ini) — bukan diketik ulang dan bukan disalin
dari web. Segmentasi QAC identik 1:1 dengan pisah-spasi berkas Tanzil (tanpa token
penanda waqf yang berdiri sendiri). Kolom transliterasi memakai gaya QAC, bukan
SKB 1987 Bimas — mengikuti konvensi seri. Kolom "Posisi" memakai penomoran QAC
(ayat:token). Akar ditulis dengan transliterasi konsonan (ʾ = hamzah, ʿ = ʿayn).

**Koreksi koordinator atas status token (§9.1 butir 1):** tim anotasi mencatat
2:113:17 (*qāla*), 2:115:11 (*wāsiʿun*), dan 2:115:12 (*ʿalīmun*) sebagai DRAF
tingkat token karena halaman morfologinya gagal dibuka sesi anotasi (timeout /
HTTP 429). Tim validasi membuka **108/108 lokus** sesi ini (0 gagal) dan
menyatakan akar ketiga lokus itu (q-w-l, w-s-ʿ, ʿ-l-m). Ketiga token itu
**dinaikkan menjadi TERVALIDASI** di dossier gabungan ini; akar w-s-ʿ naik
DRAF → TERVALIDASI tingkat akar. Status di bawah sudah mencerminkan koreksi ini.

### §4.1 — QS 2:111 (18 token; 9 berkonten + 6 fungsi + 3 nama diri)

Halaman morfologi dibuka: 2:111:1 (curl), 2:111:2, 3, 4, 7, 8, 10, 12, 13, 14,
15, 17, 18 (browser.open) — 13 lokus; 5 lokus fungsi (2:111:5, 6, 9, 11, 16)
diklasifikasi dari label POS halaman word-by-word QAC.

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَقَالُوا۟ | waqālū | 2:111:1 | q-w-l | dan mereka berkata (māḍī 3mp; REM + V + ḍamīr fāʿil) | TERVALIDASI |
| لَن | lan | 2:111:2 | — (NEG) | (tidak akan) (ḥarf naṣb/nāfiyah) | fungsi, tanpa akar |
| يَدْخُلَ | yadkhula | 2:111:3 | d-kh-l | (dia) akan masuk (muḍāriʿ 3ms manṣūb) | TERVALIDASI |
| ٱلْجَنَّةَ | l-janata | 2:111:4 | — (nama diri) | Surga (PN, manṣūb; QAC menyatakan akar j-n-n) | nama diri, tanpa akar |
| إِلَّا | illā | 2:111:5 | — (RES) | kecuali (ḥarf istithnā') | fungsi, tanpa akar |
| مَن | man | 2:111:6 | — (REL) | siapa (yang) (ism mawṣūl) | fungsi, tanpa akar |
| كَانَ | kāna | 2:111:7 | k-w-n | adalah (māḍī 3ms; *kāna* wa akhawātuhā) | TERVALIDASI |
| هُودًا | hūdan | 2:111:8 | — (nama diri) | (seorang) Yahudi (PN, manṣūb; QAC menyatakan akar h-w-d) | nama diri, tanpa akar |
| أَوْ | aw | 2:111:9 | — (CONJ) | atau (ḥarf ʿaṭf) | fungsi, tanpa akar |
| نَصَٰرَىٰ | naṣārā | 2:111:10 | — (nama diri) | (seorang) Nasrani (PN jamak, manṣūb; QAC menyatakan akar n-ṣ-r) | nama diri, tanpa akar |
| تِلْكَ | til'ka | 2:111:11 | — (DEM) | itulah (ism isyārah fs) | fungsi, tanpa akar |
| أَمَانِيُّهُمْ | amāniyyuhum | 2:111:12 | m-n-y | angan-angan mereka (jamak *umniyyah*, marfūʿ; + ḍamīr 3mp) | TERVALIDASI |
| قُلْ | qul | 2:111:13 | q-w-l | katakanlah (amr 2ms) | TERVALIDASI |
| هَاتُوا۟ | hātū | 2:111:14 | h-ʾ-t | datangkanlah (amr 2mp + ḍamīr fāʿil) | TERVALIDASI |
| بُرْهَٰنَكُمْ | bur'hānakum | 2:111:15 | b-r-h-n | bukti kalian (akar quadriliteral, manṣūb; + ḍamīr 2mp) | TERVALIDASI |
| إِن | in | 2:111:16 | — (COND) | jika (ḥarf sharṭ) | fungsi, tanpa akar |
| كُنتُمْ | kuntum | 2:111:17 | k-w-n | kalian adalah (māḍī 2mp; *kāna*; + ḍamīr ism *kāna*) | TERVALIDASI |
| صَٰدِقِينَ | ṣādiqīna | 2:111:18 | ṣ-d-q | orang-orang yang benar (ism fāʿil jamak, manṣūb; khabar *kāna*) | TERVALIDASI |

### §4.2 — QS 2:112 (17 token; 9 berkonten + 8 fungsi + 0 nama diri)

Halaman morfologi dibuka: 2:112:3, 4, 5, 7, 9, 10, 11, 13, 17 (browser.open)
— 9 lokus; 8 lokus fungsi (2:112:1, 2, 6, 8, 12, 14, 15, 16) diklasifikasi
dari label POS halaman word-by-word QAC.

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| بَلَىٰ | balā | 2:112:1 | — (ANS) | ya, justru (ḥarf jawāb) | fungsi, tanpa akar |
| مَنْ | man | 2:112:2 | — (COND) | barang siapa (ism sharṭ) | fungsi, tanpa akar |
| أَسْلَمَ | aslama | 2:112:3 | s-l-m | (dia) menyerahkan (māḍī bentuk IV, 3ms) | TERVALIDASI |
| وَجْهَهُۥ | wajhahu | 2:112:4 | w-j-h | wajahnya (manṣūb; + ḍamīr 3ms) | TERVALIDASI |
| لِلَّهِ | lillahi | 2:112:5 | a-l-h | kepada Allah (jār-majrūr; *li* + lafaz al-jalālah) | **DRAF** (akar diperdebatkan) |
| وَهُوَ | wahuwa | 2:112:6 | — (CIRC + PRON) | dan dia (wāw ḥāl + ḍamīr 3ms) | fungsi, tanpa akar |
| مُحْسِنٌ | muḥ'sinun | 2:112:7 | ḥ-s-n | orang yang berbuat baik (ism fāʿil bentuk IV, marfūʿ) | TERVALIDASI |
| فَلَهُۥٓ | falahu | 2:112:8 | — (RSLT + P + PRON) | maka baginya (*fa* + *li* + ḍamīr 3ms) | fungsi, tanpa akar |
| أَجْرُهُۥ | ajruhu | 2:112:9 | ʾ-j-r | pahalanya (marfūʿ; + ḍamīr 3ms) | TERVALIDASI |
| عِندَ | ʿinda | 2:112:10 | ʿ-n-d | di sisi (LOC, manṣūb; ẓarf makān) | TERVALIDASI |
| رَبِّهِۦ | rabbihi | 2:112:11 | r-b-b | Tuhannya (majrūr; + ḍamīr 3ms) | TERVALIDASI |
| وَلَا | walā | 2:112:12 | — (REM + NEG) | dan tidak (wāw + *lā* nāfiyah) | fungsi, tanpa akar |
| خَوْفٌ | khawfun | 2:112:13 | kh-w-f | ketakutan (marfūʿ nakirah) | TERVALIDASI |
| عَلَيْهِمْ | ʿalayhim | 2:112:14 | — (P + PRON) | atas mereka (jār-majrūr; + ḍamīr 3mp) | fungsi, tanpa akar |
| وَلَا | walā | 2:112:15 | — (CONJ + NEG) | dan tidak (wāw + *lā* nāfiyah) | fungsi, tanpa akar |
| هُمْ | hum | 2:112:16 | — (PRON) | mereka (ḍamīr munfaṣil 3mp) | fungsi, tanpa akar |
| يَحْزَنُونَ | yaḥzanūna | 2:112:17 | ḥ-z-n | (mereka) akan bersedih (muḍāriʿ 3mp marfūʿ + ḍamīr fāʿil) | TERVALIDASI |

### §4.3 — QS 2:113 (31 token; 19 berkonten + 8 fungsi + 4 nama diri)

Halaman morfologi dibuka: 2:113:1, 2, 3, 4, 6, 7, 8, 9, 10, 12, 14, 15, 17,
20, 21, 22, 23, 24, 25, 26, 27, 29, 31 — 23 lokus (2:113:17 dibuka tim
validasi; tim anotasi gagal timeout, kini TERVALIDASI — lihat koreksi di atas);
8 lokus fungsi (2:113:5, 11, 13, 16, 18, 19, 28, 30) diklasifikasi dari label
POS halaman word-by-word QAC.

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَقَالَتِ | waqālati | 2:113:1 | q-w-l | dan berkata (māḍī 3fs; CONJ + V) | TERVALIDASI |
| ٱلْيَهُودُ | l-yahūdu | 2:113:2 | — (nama diri) | orang-orang Yahudi (PN jamak, marfūʿ; halaman morfologi TIDAK menyatakan akar) | nama diri, tanpa akar |
| لَيْسَتِ | laysati | 2:113:3 | l-y-s | tidaklah (māḍī 3fs; *kāna* wa akhawātuhā) | TERVALIDASI |
| ٱلنَّصَٰرَىٰ | l-naṣārā | 2:113:4 | — (nama diri) | orang-orang Nasrani (PN jamak, marfūʿ; QAC menyatakan akar n-ṣ-r) | nama diri, tanpa akar |
| عَلَىٰ | ʿalā | 2:113:5 | — (P) | di atas (ḥarf jarr) | fungsi, tanpa akar |
| شَىْءٍ | shayin | 2:113:6 | sh-y-ʾ | sesuatu (majrūr nakirah) | TERVALIDASI |
| وَقَالَتِ | waqālati | 2:113:7 | q-w-l | dan berkata (māḍī 3fs; CONJ + V) | TERVALIDASI |
| ٱلنَّصَٰرَىٰ | l-naṣārā | 2:113:8 | — (nama diri) | orang-orang Nasrani (PN jamak, marfūʿ; QAC menyatakan akar n-ṣ-r) | nama diri, tanpa akar |
| لَيْسَتِ | laysati | 2:113:9 | l-y-s | tidaklah (māḍī 3fs; *kāna* wa akhawātuhā) | TERVALIDASI |
| ٱلْيَهُودُ | l-yahūdu | 2:113:10 | — (nama diri) | orang-orang Yahudi (PN jamak, marfūʿ; halaman morfologi TIDAK menyatakan akar) | nama diri, tanpa akar |
| عَلَىٰ | ʿalā | 2:113:11 | — (P) | di atas (ḥarf jarr) | fungsi, tanpa akar |
| شَىْءٍ | shayin | 2:113:12 | sh-y-ʾ | sesuatu (majrūr nakirah) | TERVALIDASI |
| وَهُمْ | wahum | 2:113:13 | — (CIRC + PRON) | sedangkan mereka (wāw ḥāl + ḍamīr 3mp) | fungsi, tanpa akar |
| يَتْلُونَ | yatlūna | 2:113:14 | t-l-w | (mereka) membaca (muḍāriʿ 3mp marfūʿ + ḍamīr fāʿil) | TERVALIDASI |
| ٱلْكِتَٰبَ | l-kitāba | 2:113:15 | k-t-b | Kitab (manṣūb) | TERVALIDASI |
| كَذَٰلِكَ | kadhālika | 2:113:16 | — (P + DEM) | demikian itu (*ka* + ism isyārah) | fungsi, tanpa akar |
| قَالَ | qāla | 2:113:17 | q-w-l | (dia) berkata (māḍī 3ms) | TERVALIDASI (saksi tim validasi) |
| ٱلَّذِينَ | alladhīna | 2:113:18 | — (REL) | orang-orang yang (ism mawṣūl jamak) | fungsi, tanpa akar |
| لَا | lā | 2:113:19 | — (NEG) | tidak (ḥarf nāfiyah) | fungsi, tanpa akar |
| يَعْلَمُونَ | yaʿlamūna | 2:113:20 | ʿ-l-m | (mereka) mengetahui (muḍāriʿ 3mp marfūʿ + ḍamīr fāʿil) | TERVALIDASI |
| مِثْلَ | mith'la | 2:113:21 | m-th-l | semisal (manṣūb) | TERVALIDASI |
| قَوْلِهِمْ | qawlihim | 2:113:22 | q-w-l | perkataan mereka (maṣdar, majrūr; + ḍamīr 3mp) | TERVALIDASI |
| فَٱللَّهُ | fal-lahu | 2:113:23 | a-l-h | maka Allah (REM + lafaz al-jalālah, marfūʿ) | **DRAF** (akar diperdebatkan) |
| يَحْكُمُ | yaḥkumu | 2:113:24 | ḥ-k-m | (Dia) akan memutuskan (muḍāriʿ 3ms marfūʿ) | TERVALIDASI |
| بَيْنَهُمْ | baynahum | 2:113:25 | b-y-n | di antara mereka (LOC manṣūb; + ḍamīr 3mp) | TERVALIDASI |
| يَوْمَ | yawma | 2:113:26 | y-w-m | pada hari (T, manṣūb; ẓarf zamān) | TERVALIDASI |
| ٱلْقِيَٰمَةِ | l-qiyāmati | 2:113:27 | q-w-m | Kiamat (majrūr; muḍāf ilayh *yawm*) | TERVALIDASI |
| فِيمَا | fīmā | 2:113:28 | — (P + REL) | tentang apa (yang) (*fī* + *mā* mawṣūl) | fungsi, tanpa akar |
| كَانُوا۟ | kānū | 2:113:29 | k-w-n | mereka dahulu (māḍī 3mp; *kāna*; + ḍamīr ism *kāna*) | TERVALIDASI |
| فِيهِ | fīhi | 2:113:30 | — (P + PRON) | di dalamnya (*fī* + ḍamīr 3ms) | fungsi, tanpa akar |
| يَخْتَلِفُونَ | yakhtalifūna | 2:113:31 | kh-l-f | (mereka) berselisih (muḍāriʿ bentuk VIII, 3mp marfūʿ + ḍamīr fāʿil) | TERVALIDASI |

### §4.4 — QS 2:114 (30 token; 16 berkonten + 14 fungsi + 0 nama diri)

Halaman morfologi dibuka: 2:114:2, 4, 5, 6, 8, 10, 11, 13, 16, 19, 21, 24,
25, 28, 29, 30 (browser.open) — 16 lokus; 14 lokus fungsi (2:114:1, 3, 7, 9,
12, 14, 15, 17, 18, 20, 22, 23, 26, 27) diklasifikasi dari label POS halaman
word-by-word QAC.

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَمَنْ | waman | 2:114:1 | — (REM + INTG) | dan siapakah (wāw + ism istifhām) | fungsi, tanpa akar |
| أَظْلَمُ | aẓlamu | 2:114:2 | ẓ-l-m | (yang) lebih zalim (ism tafḍīl, marfūʿ) | TERVALIDASI |
| مِمَّن | mimman | 2:114:3 | — (P + REL) | daripada orang yang (*min* + *man* mawṣūl) | fungsi, tanpa akar |
| مَّنَعَ | manaʿa | 2:114:4 | m-n-ʿ | (dia) menghalangi (māḍī 3ms) | TERVALIDASI |
| مَسَٰجِدَ | masājida | 2:114:5 | s-j-d | masjid-masjid (jamak *masjid*, manṣūb) | TERVALIDASI |
| ٱللَّهِ | l-lahi | 2:114:6 | a-l-h | Allah (majrūr; muḍāf ilayh *masājid*) | **DRAF** (akar diperdebatkan) |
| أَن | an | 2:114:7 | — (SUB) | bahwa/untuk (ḥarf maṣdarī) | fungsi, tanpa akar |
| يُذْكَرَ | yudh'kara | 2:114:8 | dh-k-r | disebut (muḍāriʿ mabnī majhūl, 3ms manṣūb) | TERVALIDASI |
| فِيهَا | fīhā | 2:114:9 | — (P + PRON) | di dalamnya (*fī* + ḍamīr 3fs) | fungsi, tanpa akar |
| ٱسْمُهُۥ | us'muhu | 2:114:10 | s-m-w | nama-Nya (marfūʿ; + ḍamīr 3ms) | **DRAF** (akar diperdebatkan) |
| وَسَعَىٰ | wasaʿā | 2:114:11 | s-ʿ-y | dan (dia) berusaha (māḍī 3ms; CONJ + V) | TERVALIDASI |
| فِى | fī | 2:114:12 | — (P) | dalam (ḥarf jarr) | fungsi, tanpa akar |
| خَرَابِهَآ | kharābihā | 2:114:13 | kh-r-b | kehancurannya (majrūr; + ḍamīr 3fs) | TERVALIDASI |
| أُو۟لَٰٓئِكَ | ulāika | 2:114:14 | — (DEM) | mereka itulah (ism isyārah jamak) | fungsi, tanpa akar |
| مَا | mā | 2:114:15 | — (NEG) | tidak (ḥarf nāfiyah) | fungsi, tanpa akar |
| كَانَ | kāna | 2:114:16 | k-w-n | adalah (māḍī 3ms; *kāna*) | TERVALIDASI |
| لَهُمْ | lahum | 2:114:17 | — (P + PRON) | bagi mereka (*li* + ḍamīr 3mp) | fungsi, tanpa akar |
| أَن | an | 2:114:18 | — (SUB) | bahwa (ḥarf maṣdarī) | fungsi, tanpa akar |
| يَدْخُلُوهَآ | yadkhulūhā | 2:114:19 | d-kh-l | (mereka) memasukinya (muḍāriʿ 3mp manṣūb + ḍamīr fāʿil + ḍamīr mafʿūl 3fs) | TERVALIDASI |
| إِلَّا | illā | 2:114:20 | — (RES) | kecuali (ḥarf istithnā') | fungsi, tanpa akar |
| خَآئِفِينَ | khāifīna | 2:114:21 | kh-w-f | (dalam keadaan) takut (ism fāʿil jamak, manṣūb) | TERVALIDASI |
| لَهُمْ | lahum | 2:114:22 | — (P + PRON) | bagi mereka (*li* + ḍamīr 3mp) | fungsi, tanpa akar |
| فِى | fī | 2:114:23 | — (P) | di (ḥarf jarr) | fungsi, tanpa akar |
| ٱلدُّنْيَا | l-dun'yā | 2:114:24 | d-n-w | dunia (majrūr) | TERVALIDASI |
| خِزْىٌ | khiz'yun | 2:114:25 | kh-z-y | kehinaan (marfūʿ nakirah) | TERVALIDASI (naik dari DRAF) |
| وَلَهُمْ | walahum | 2:114:26 | — (CONJ + P + PRON) | dan bagi mereka (wāw + *li* + ḍamīr 3mp) | fungsi, tanpa akar |
| فِى | fī | 2:114:27 | — (P) | di (ḥarf jarr) | fungsi, tanpa akar |
| ٱلْـَٔاخِرَةِ | l-ākhirati | 2:114:28 | ʾ-kh-r | akhirat (majrūr) | **DRAF** (akar diperdebatkan) |
| عَذَابٌ | ʿadhābun | 2:114:29 | ʿ-dh-b | azab (marfūʿ nakirah) | TERVALIDASI |
| عَظِيمٌ | ʿaẓīmun | 2:114:30 | ʿ-ẓ-m | yang besar (ṣifah, marfūʿ) | TERVALIDASI |

### §4.5 — QS 2:115 (12 token; 9 berkonten + 3 fungsi + 0 nama diri)

Halaman morfologi dibuka: 2:115:1, 2, 3, 4, 5, 6, 7, 8, 10 (browser.open)
— 9 lokus; 2:115:11–12 dibuka tim validasi (kini TERVALIDASI — lihat koreksi
di atas); 1 lokus fungsi (2:115:9) diklasifikasi dari label POS halaman
word-by-word QAC.

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَلِلَّهِ | walillahi | 2:115:1 | a-l-h | dan milik Allah (REM + *li* + lafaz al-jalālah) | **DRAF** (akar diperdebatkan) |
| ٱلْمَشْرِقُ | l-mashriqu | 2:115:2 | sh-r-q | timur (marfūʿ) | TERVALIDASI |
| وَٱلْمَغْرِبُ | wal-maghribu | 2:115:3 | gh-r-b | dan barat (marfūʿ; CONJ + N) | TERVALIDASI |
| فَأَيْنَمَا | fa-aynamā | 2:115:4 | — (REM + COND) | maka ke mana saja (*fa* + ism sharṭ; halaman morfologi TIDAK menyatakan akar) | fungsi, tanpa akar |
| تُوَلُّوا۟ | tuwallū | 2:115:5 | w-l-y | kalian menghadap (muḍāriʿ bentuk II, 2mp majzūm + ḍamīr fāʿil) | TERVALIDASI |
| فَثَمَّ | fathamma | 2:115:6 | — (RSLT + LOC) | maka di sanalah (*fa* + ẓarf makān; halaman morfologi TIDAK menyatakan akar) | fungsi, tanpa akar |
| وَجْهُ | wajhu | 2:115:7 | w-j-h | wajah (marfūʿ) | TERVALIDASI |
| ٱللَّهِ | l-lahi | 2:115:8 | a-l-h | Allah (majrūr; muḍāf ilayh *wajh*) | **DRAF** (akar diperdebatkan) |
| إِنَّ | inna | 2:115:9 | — (ACC) | sesungguhnya (ḥarf *inna*) | fungsi, tanpa akar |
| ٱللَّهَ | l-laha | 2:115:10 | a-l-h | Allah (manṣūb; ism *inna*) | **DRAF** (akar diperdebatkan) |
| وَٰسِعٌ | wāsiʿun | 2:115:11 | w-s-ʿ | Maha Luas (ism fāʿil, marfūʿ; khabar *inna*) | TERVALIDASI (saksi tim validasi) |
| عَلِيمٌ | ʿalīmun | 2:115:12 | ʿ-l-m | Maha Mengetahui (ṣifah, marfūʿ; khabar kedua *inna*) | TERVALIDASI (saksi tim validasi) |

### §4.6 — Daftar akar dan status (tingkat akar)

**43 akar berbeda; 46 lema; 40 TERVALIDASI, 3 DRAF.** Status tingkat akar:
TERVALIDASI bila ada sekurang-kurangnya satu lokus pada rentang ini yang
halaman morfologinya dibuka sesi ini dan menyatakan akar itu, atau bila saksi
dossier sebelumnya sudah menyatakannya TERVALIDASI. Status tingkat token dapat
berbeda: token yang halamannya sendiri gagal tetap DRAF pada tingkat token
meski akarnya TERVALIDASI — tetapi pada rentang ini tidak ada lagi kasus
demikian sesudah koreksi koordinator (§9.1 butir 1).

| Akar | Lema | Kemunculan | Saksi | Status |
|---|---|---|---|---|
| q-w-l | qāla; qawl (maṣdar) | 2:111:1, 13; 2:113:1, 7, 17, 22 | sesi ini; 2:101–105 | TERVALIDASI |
| d-kh-l | dakhala | 2:111:3; 2:114:19 | sesi ini; 2:56–60 | TERVALIDASI |
| k-w-n | kāna | 2:111:7, 17; 2:113:29; 2:114:16 | sesi ini; 2:101–105 | TERVALIDASI |
| m-n-y | umniyyah (jamak *amāniyy*) | 2:111:12 | sesi ini; 2:76–80, 2:91–95 | TERVALIDASI |
| h-ʾ-t | hātā | 2:111:14 | sesi ini | TERVALIDASI |
| b-r-h-n | burhān (quadriliteral) | 2:111:15 | sesi ini | TERVALIDASI |
| ṣ-d-q | ṣādiq | 2:111:18 | sesi ini; 2:86–90 | TERVALIDASI |
| s-l-m | aslama (bentuk IV) | 2:112:3 | sesi ini; 2:71–75 | TERVALIDASI |
| w-j-h | wajh | 2:112:4; 2:115:7 | sesi ini | TERVALIDASI |
| a-l-h | Allāh | 2:112:5; 2:113:23; 2:114:6; 2:115:1, 8, 10 | sesi ini (QAC menyatakan ʾ-l-h; diperdebatkan) | **DRAF** |
| ḥ-s-n | muḥsin (bentuk IV) | 2:112:7 | sesi ini; 2:56–60, 2:81–85 | TERVALIDASI |
| ʾ-j-r | ajr | 2:112:9 | sesi ini; 2:61–65 | TERVALIDASI |
| ʿ-n-d | ʿind | 2:112:10 | sesi ini; 2:101–105, 2:106–110 | TERVALIDASI |
| r-b-b | rabb | 2:112:11 | sesi ini; 2:101–105 | TERVALIDASI |
| kh-w-f | khawf; khāʾif | 2:112:13; 2:114:21 | sesi ini; 2:61–65 | TERVALIDASI |
| ḥ-z-n | ḥazina | 2:112:17 | sesi ini; 2:61–65 | TERVALIDASI |
| l-y-s | laysa | 2:113:3, 9 | sesi ini | TERVALIDASI |
| sh-y-ʾ | shayʾ | 2:113:6, 12 | sesi ini; 2:101–105, 2:106–110 | TERVALIDASI |
| t-l-w | talā | 2:113:14 | sesi ini; 2:101–105 | TERVALIDASI |
| k-t-b | kitāb | 2:113:15 | sesi ini; 2:101–105, 2:106–110 | TERVALIDASI |
| ʿ-l-m | ʿalima; ʿalīm | 2:113:20; 2:115:12 | sesi ini (2:113:20 + saksi validasi 2:115:12); 2:101–105, 2:106–110 | TERVALIDASI |
| m-th-l | mithl | 2:113:21 | sesi ini; 2:106–110 | TERVALIDASI |
| ḥ-k-m | ḥakama | 2:113:24 | sesi ini | TERVALIDASI |
| b-y-n | bayna | 2:113:25 | sesi ini; 2:101–105, 2:106–110 | TERVALIDASI |
| y-w-m | yawm | 2:113:26 | sesi ini; 2:46–50, 2:61–65 | TERVALIDASI |
| q-w-m | qiyāmah | 2:113:27 | sesi ini; 2:106–110 | TERVALIDASI |
| kh-l-f | ikhtalafa (bentuk VIII) | 2:113:31 | sesi ini; 2:66–70, 2:76–80 | TERVALIDASI |
| ẓ-l-m | aẓlam | 2:114:2 | sesi ini; 2:51–55, 2:56–60 | TERVALIDASI |
| m-n-ʿ | manaʿa | 2:114:4 | sesi ini | TERVALIDASI |
| s-j-d | masjid (jamak *masājid*) | 2:114:5 | sesi ini; 2:56–60 | TERVALIDASI |
| dh-k-r | dhakara | 2:114:8 | sesi ini; 2:46–50, 2:61–65 | TERVALIDASI |
| s-m-w | ism | 2:114:10 | sesi ini (QAC menyatakan s-m-w; diperdebatkan) | **DRAF** |
| s-ʿ-y | saʿā | 2:114:11 | sesi ini | TERVALIDASI |
| kh-r-b | kharāb | 2:114:13 | sesi ini | TERVALIDASI |
| d-n-w | dunyā | 2:114:24 | sesi ini; 2:61–65, 2:81–85, 2:86–90 | TERVALIDASI |
| kh-z-y | khizy | 2:114:25 | sesi ini | TERVALIDASI |
| ʾ-kh-r | ākhirah | 2:114:28 | sesi ini (QAC menyatakan ʾ-kh-r; diperdebatkan) | **DRAF** |
| ʿ-dh-b | ʿadhāb | 2:114:29 | sesi ini; 2:101–105 | TERVALIDASI |
| ʿ-ẓ-m | ʿaẓīm | 2:114:30 | sesi ini; 2:101–105 | TERVALIDASI |
| sh-r-q | mashriq | 2:115:2 | sesi ini | TERVALIDASI |
| gh-r-b | maghrib | 2:115:3 | sesi ini | TERVALIDASI |
| w-l-y | wallā (bentuk II) | 2:115:5 | sesi ini; 2:61–65, 2:81–85, 2:106–110 | TERVALIDASI |
| w-s-ʿ | wāsiʿ | 2:115:11 | saksi tim validasi (halaman dibuka, menyatakan akar) | TERVALIDASI |

Kontrol jumlah token berkonten per akar: q-w-l 6, d-kh-l 2, k-w-n 4, m-n-y 1,
h-ʾ-t 1, b-r-h-n 1, ṣ-d-q 1, s-l-m 1, w-j-h 2, a-l-h 6, ḥ-s-n 1, ʾ-j-r 1,
ʿ-n-d 1, r-b-b 1, kh-w-f 2, ḥ-z-n 1, l-y-s 2, sh-y-ʾ 2, t-l-w 1, k-t-b 1,
ʿ-l-m 2, m-th-l 1, ḥ-k-m 1, b-y-n 1, y-w-m 1, q-w-m 1, kh-l-f 1, ẓ-l-m 1,
m-n-ʿ 1, s-j-d 1, dh-k-r 1, s-m-w 1, s-ʿ-y 1, kh-r-b 1, d-n-w 1, kh-z-y 1,
ʾ-kh-r 1, ʿ-dh-b 1, ʿ-ẓ-m 1, sh-r-q 1, gh-r-b 1, w-l-y 1, w-s-ʿ 1 =
**62 token berkonten** (54 TERVALIDASI tingkat token + 8 DRAF tingkat token).

**DRAF akar (3 akar):**
1. **a-l-h — *Allāh* (6 kemunculan): DRAF karena akar diperdebatkan** (standar §3, warisan).
2. **s-m-w — *ism* (2:114:10): DRAF karena akar diperdebatkan** (standar §3, warisan; perdebatan s-m-w vs w-s-m menyangkut kata *ism*, bukan *samā'*).
3. **ʾ-kh-r — *al-ākhirah* (2:114:28): DRAF karena akar diperdebatkan** (standar §3, warisan).

**Token DRAF tingkat token (8):** 2:112:5; 2:113:23; 2:114:6, 10, 28; 2:115:1, 8, 10 — semuanya dari ketiga akar DRAF di atas.
**Token fungsi — tanpa akar (39 token, bukan DRAF):** 2:111 (6): *lan, illā, man, aw, til'ka, in*; 2:112 (8): *balā, man, wahuwa, falahu, walā, ʿalayhim, walā, hum*; 2:113 (8): *ʿalā, ʿalā, wahum, kadhālika, alladhīna, lā, fīmā, fīhi*; 2:114 (14): *waman, mimman, an, fīhā, fī, ulāika, mā, lahum, an, illā, lahum, fī, walahum, fī*; 2:115 (3): *fa-aynamā, fathamma, inna*.
**Nama diri — tanpa akar (7 token, bukan DRAF):** *al-jannah* (2:111:4), *hūdan* (2:111:8), *naṣārā* (2:111:10), *al-yahūd* (2:113:2, 10), *al-naṣārā* (2:113:4, 8). Lafaz al-jalālah dihitung berkonten dengan akar DRAF warisan, seperti pada dossier-dossier sebelumnya.
Kontrol: 62 + 39 + 7 = 108; per ayat: 2:111: 9 + 6 + 3 = 18; 2:112: 9 + 8 + 0 = 17; 2:113: 19 + 8 + 4 = 31; 2:114: 16 + 14 + 0 = 30; 2:115: 9 + 3 + 0 = 12.

**Cakupan verifikasi morfologi:** tim anotasi membuka 69 dari 108 halaman
`wordmorphology.jsp` dengan isi (1 via curl, 68 via rute browser.open); 3 gagal
(2:113:17 timeout; 2:115:11–12 HTTP 429) dan tidak diulang; 36 lokus fungsi
diklasifikasi dari label POS halaman word-by-word QAC (HTTP 200, isi lengkap).
Tim validasi membuka **108/108 lokus** secara independen (HTTP 200, 0 gagal,
tanpa 429 sama sekali) — cakupan terbaik sejauh ini di seri Juz 1 — dan
menutup ketiga kegagalan anotasi. Label TERVALIDASI tetap bukan putusan final
sebelum verifikasi ulang manusia satu per satu (D-37). Catatan akses: curl
langsung dari VM ke `wordmorphology.jsp` kena throttle QAC sesi ini (HTTP 200
dengan tabel detail kosong, bukan 429); giliran berikutnya sebaiknya menguji
satu lokus dulu via curl, bila kosong langsung pakai rute browser.open.

### §4.7 — Catatan morfologi dan iʿrab yang memengaruhi makna

**Klasifikasi ẓarf per lokus (konvensi D-35 dossier 2:86–90):** kata ẓarf yang
menurut QAC berakar → berkonten; yang tanpa akar menurut QAC → fungsi.
**Tidak ada generalisasi per kelas kata**: label LOC/T saja tidak menentukan;
yang menentukan adalah ada-tidaknya akar pada halaman morfologi QAC per lokus.
- 2:112:10 *ʿinda* — QAC: **LOC** (manṣūb). Halaman morfologi menyatakan akar **ʿ-n-d**. Dihitung berkonten. **Saksi keenam** klasifikasi ẓarf per lokus.
- 2:113:25 *baynahum* — QAC: **LOC** (manṣūb). Halaman morfologi menyatakan akar **b-y-n** (+ ḍamīr 3mp). Dihitung berkonten. **Saksi ketujuh** klasifikasi ẓarf per lokus.
- 2:113:26 *yawma* — QAC: **T** (manṣūb). Halaman morfologi menyatakan akar **y-w-m**. Dihitung berkonten — sama seperti *abadan* 2:95 yang berakar meski berlabel adverb waktu. **Saksi kedelapan** klasifikasi ẓarf per lokus.
- 2:115:4 *fa-aynamā* — QAC: REM + **COND**. Halaman morfologi **tidak menyatakan akar**. Dihitung fungsi — sama seperti *kullamā*, *lammā*, *maʿahum* yang tanpa akar.
- 2:115:6 *fa-thamma* — QAC: RSLT + **LOC**. Halaman morfologi **tidak menyatakan akar**. Dihitung fungsi — **preseden baru**: label LOC saja tidak cukup untuk berkonten; yang menentukan ada-tidaknya akar. Bandingkan *ʿinda*/*baynahum* (LOC berakar → berkonten) dengan *thamma* (LOC tanpa akar → fungsi) pada rentang yang sama.
Keputusan final tingkat standar tetap menunggu manusia (D-38).

**Akar-akar sensitif pada rentang ini:**
- **"Tidak akan masuk surga" (2:111:1–10).** *waqālū* (q-w-l) dan *qul* (q-w-l) TERVALIDASI; *yadkhula* (d-kh-l) TERVALIDASI; *kāna*/*kuntum* (k-w-n) TERVALIDASI. *al-jannah* dihitung nama diri (D-39); *hūdan* dan *naṣārā* nama diri kelompok (D-40).
- **"Barang siapa menyerahkan wajahnya" (2:112:1–11).** *aslama* (s-l-m, bentuk IV) TERVALIDASI; *wajhahu* (w-j-h) TERVALIDASI — kemunculan pertama akar w-j-h di Juz 1; *muḥsinun* (ḥ-s-n) TERVALIDASI; *lillahi* (a-l-h) **DRAF warisan**.
- **"Yahudi dan Nasrani saling menafikan" (2:113:1–12).** Struktur cermin: *waqālat al-yahūd laysat al-naṣārā ʿalā shayʾ* dijawab *waqālat al-naṣārā laysat al-yahūd ʿalā shayʾ* — *laysati* (l-y-s) TERVALIDASI, kemunculan pertama akar l-y-s di Juz 1; *shayin* (sh-y-ʾ) TERVALIDASI 2×.
- **"Allah akan memutuskan" (2:113:23–31).** *fal-lahu* (a-l-h) **DRAF warisan**; *yaḥkumu* (ḥ-k-m) TERVALIDASI — kemunculan pertama akar ḥ-k-m di Juz 1; *yawma al-qiyāmati* (y-w-m, q-w-m) TERVALIDASI; *yakhtalifūna* (kh-l-f, bentuk VIII) TERVALIDASI.
- **"Siapakah yang lebih zalim" (2:114:1–13).** *aẓlamu* (ẓ-l-m) TERVALIDASI; *manaʿa* (m-n-ʿ) TERVALIDASI — kemunculan pertama akar m-n-ʿ di Juz 1; *masājida* (s-j-d) TERVALIDASI; *usmuhu* (s-m-w) **DRAF warisan**; *wasaʿā* (s-ʿ-y) dan *kharābihā* (kh-r-b) TERVALIDASI — keduanya kemunculan pertama di Juz 1.
- **"Dunia dan akhirat" (2:114:22–30).** *al-dunyā* (d-n-w) TERVALIDASI; *khizyun* (kh-z-y) TERVALIDASI — **naik dari DRAF** (D-41); *al-ākhirati* (ʾ-kh-r) **DRAF warisan**; *ʿadhābun* (ʿ-dh-b) dan *ʿaẓīmun* (ʿ-ẓ-m) TERVALIDASI.
- **"Timur dan barat milik Allah" (2:115:1–12).** *al-mashriqu* (sh-r-q) dan *al-maghribu* (gh-r-b) TERVALIDASI — keduanya kemunculan pertama di Juz 1; *tuwallū* (w-l-y, bentuk II) TERVALIDASI; *wajhu* (w-j-h) TERVALIDASI; tiga kemunculan *Allāh* **DRAF warisan**; *wāsiʿun* (w-s-ʿ) dan *ʿalīmun* (ʿ-l-m) TERVALIDASI (saksi tim validasi).
- **Akar q-w-l muncul 6×** (terbanyak rentang ini, bersama a-l-h 6×); k-w-n 4×. Frasa *ʿalā shayʾ* berulang 2× pada 2:113:5–6 dan 2:113:11–12.
- **Akar baru di Juz 1 (11):** h-ʾ-t (*hātā*), b-r-h-n (*burhān*, quadriliteral), w-j-h (*wajh*), l-y-s (*laysa*), ḥ-k-m (*ḥakama*), m-n-ʿ (*manaʿa*), s-ʿ-y (*saʿā*), kh-r-b (*kharāb*), sh-r-q (*mashriq*), gh-r-b (*maghrib*), w-s-ʿ (*wāsiʿ*).
- **Asimetri *al-yahūd* vs *naṣārā* (D-40):** QAC mencatat *al-yahūd* (2:113:2, 10) sebagai proper noun tanpa akar, sedangkan *naṣārā* (2:111:10; 2:113:4, 8) diberi akar n-ṣ-r, dan *hūdan* (2:111:8) diberi akar h-w-d, dan *al-jannah* (2:111:4) diberi akar j-n-n. Keempatnya dihitung nama diri tanpa akar di dossier ini (nama kelompok/tempat, mengikuti preseden 2:82:7 untuk *al-jannah*); perbedaan QAC ini dicatat agar tidak disamakan. Apakah perlakuan itu benar diputuskan manusia.

## §5 — Perbandingan tafsir

Sumber yang dibaca sesi ini: Hamka, *Tafsir Al-Azhar* Jilid 1 (pemindaian
archive.org, identifier `tafsir-al-azhar-01`, 710 hlm.; uraian 2:111–113 dalam
tajuk gabungan hlm. 269, uraian mulai hlm. 268–271; 2:114 hlm. 271–276; 2:115
hlm. 277–279; nomor halaman menurut pemindaian = DRAF, D-05); Quraish Shihab,
*Tafsir Al-Mishbah* Jilid 1 (PDF storage.googleapis.com, 640 hlm.; Kelompok VII,
ayat 104–123; 2:111 hlm. cetak ±295–296; 2:112 ±297–298; 2:113 ±299–300;
2:114 ±300–302; 2:115 ±302–303; pemetaan halaman cetak = halaman PDF − 15,
diverifikasi 4 penanda tercetak; nomor halaman cetak = DRAF, D-06); Kemenag
*Al-Qur'an dan Tafsirnya* (tahlili) dari muslimkita.id, disilang-cek
tafsir.niadi.net "Tafsir Lengkap" — teks sama kata-per-kata pada kelima ayat
(belum diverifikasi langsung ke situs resmi quran.kemenag.go.id, D-07);
Kemenag *Tafsir Ringkas/Wajiz* dari tafsir.niadi.net, disilang-cek litequran.net
— teks sama pada kelima ayat (verifikasi ke cetakan masih diperlukan, D-08).
*Jalalayn* (via niadi) hanya sebagai pembanding sekunder berlabel. OCR PDF
Al-Mishbah dan pemindaian Hamka mengandung huruf yang garbled; ringkasan hanya
memakai bagian yang terbaca jelas (D-19). Hamka mengutip terjemahan ayat dengan
redaksinya sendiri — itu redaksi Hamka, bukan terjemahan Kemenag 2019.

### §5.1 — QS 2:111 (klaim eksklusif surga)

**Hamka (hlm. 268–269, DRAF).** Inilah perkataan sombong dari Yahudi dan
Nasrani: yang akan masuk surga hanyalah siapa yang menjadi Nasrani atau Yahudi.
Mengapa mereka berkata demikian? Karena agama telah mereka jadikan golongan.
Mereka tidak lagi menilai iman dan amal saleh seseorang, sebab yang mereka
pertahankan ialah golongan. Apatah lagi memakai nama Yahudi — nama suku yang
terbesar dari dua belas suku Bani Israil — dan nama Nasrani — negeri Nazaret
tempat lahir Nabi Isa — maka agama sudah menjadi nama golongan. "Yang begitu
hanyalah angan-angan mereka", yaitu satu ucapan yang tidak beralasan, yang hanya
timbul dari angan-angan dan khayal belaka. "Katakanlah: Tunjukkan alasan kamu,
jika memang kamu orang-orang yang benar." Apa sebabnya Yahudi mengatakan surga
hanya untuk orang yang jadi Yahudi — apa alasannya dan buktinya? Mereka diminta
mengeluarkan alasan atau dalil yang masuk akal, bukan hanya *amani*, yaitu
angan-angan dan khayal-khayal yang bersimpang-siur. "Tunjukkan alasanmu!" Inilah
satu pokok yang ditegakkan oleh ajaran Islam di dalam menjunjung tinggi agama:
suatu dakwaan yang tidak ada alasan tidaklah dapat diterima.

**Al-Mishbah (hlm. cetak ±295–296, DRAF).** Ayat ini masih merupakan rentetan
kecaman terhadap Ahl al-Kitab, serta bagian dari bantahan terhadap ucapan-ucapan
mereka yang tidak berdasar. Al-Biqa'i berpendapat bahwa ayat ini berbicara
tentang surga yang merupakan ganjaran keimanan, sedang ayat sebelumnya berbicara
tentang sebab keimanan, yaitu turunnya ayat-ayat al-Qur'an kepada Nabi Muhammad
saw. Ada kaitan antara ganjaran dan sebabnya, dan keduanya merupakan objek
kedengkian orang-orang Yahudi. "Dan mereka, yakni Ahl al-Kitab, yaitu
orang-orang Yahudi dan Nasrani, berkata didorong oleh kedengkian mereka bila
kaum muslimin mendapat ganjaran keimanan bahwa: 'Sekali-kali tidak akan masuk
surga yang disiapkan untuk kekasih-kekasih-Nya kecuali orang-orang yang
beragama Yahudi.' Ini diucapkan oleh orang Yahudi, 'atau Nasrani' dan ini
diucapkan oleh orang Nasrani." Maksudnya, orang Yahudi berkata demikian, dan
orang Nasrani pun berkata demikian — bukan dalam arti orang Yahudi mengakui
bahwa orang Nasrani akan masuk ke surga, atau sebaliknya. Ciri bahasa al-Qur'an
adalah singkat dan padat; indikatornya adalah permusuhan yang amat jelas antara
orang-orang Yahudi dan Nasrani. Allah swt., Penguasa yang memiliki wewenang
tunggal dalam hal surga dan neraka, secara langsung membantah mereka. Allah
tidak menggunakan perantara dan tidak memerintahkan siapa pun termasuk Nabi
Muhammad saw. untuk menjawab kebohongan itu. Kata *amani* telah dijelaskan
maknanya pada ayat 78 surah ini. Allah tidak memerlukan bukti dari mereka,
karena Allah mengetahui segala sesuatu. Tetapi manusia perlu. Karena itu Allah
memerintahkan Nabi-Nya: katakanlah, "Tunjukkanlah kepada kami bukti kebenaran
kamu jika kamu adalah orang yang benar." Bukti kebenaran yang dimaksud adalah
wahyu Ilahi, karena surga dan neraka adalah wewenang Allah; hanya Dia yang
mengetahui siapa yang berhak memasukinya; Nabi Muhammad saw. pun tidak.

**Kemenag (tahlili).** Ahli Kitab, baik Yahudi maupun Nasrani, masing-masing
menganggap bahwa tidak akan masuk surga kecuali golongan mereka sendiri. Untuk
menolak dan membatalkan anggapan mereka itu Allah memberikan penegasan bahwa
anggapan mereka itu hanyalah angan-angan yang timbul dari khayalan mereka.
Angan-angan mereka, meskipun disebutkan secara global, namun maknanya mencakup
arti yang luas, yaitu angan-angan mereka agar terhindar dari siksa serta
anggapan bahwa yang bukan golongan mereka akan terjerumus ke dalam siksa, dan
tidak memperoleh nikmat sedikit pun. Itulah sebabnya maka dalam ayat itu
angan-angan mereka dinyatakan dalam bentuk jamak. Dalam ayat ini terdapat
isyarat bahwa suatu pendapat yang tidak didasarkan pada bukti-bukti yang benar
tidak boleh diterima.

**Kemenag (ringkas).** Dan mereka, kaum Yahudi dan Nasrani, berkata, "Tidak
akan masuk surga kecuali orang Yahudi atau Nasrani." Itu hanya angan-angan dan
mimpi-mimpi mereka. Katakanlah kepada mereka, wahai Muhammad, "Tunjukkan bukti
kebenaranmu dengan alasan-alasan yang meyakinkan, jika kamu orang yang benar
dalam anggapanmu itu. Ketahuilah, kamu tidak akan pernah dapat menunjukkan
bukti itu!"

**Jalalayn (sekunder).** Ucapan ini dikeluarkan oleh orang-orang Yahudi Madinah
dan Kristen Najran tatkala mereka berbantahan di hadapan Nabi saw. Kata Yahudi,
"Hanya orang Yahudilah yang akan masuk ke dalamnya." Orang Kristen menjawab,
"Surga itu tidak akan dimasuki, kecuali oleh orang Kristen." "Demikianlah itu"
yakni ucapan mereka itu "hanyalah angan-angan mereka saja", artinya keinginan
kosong belaka.

**Perbandingan:** Keempat uraian sepakat: klaim eksklusif itu angan-angan tanpa
bukti, dan Allah menuntut *burhan*. Hamka paling sosiologis: agama dijadikan
golongan (nama suku Yahudi, nama negeri Nazaret), dan ia memakai ayat ini untuk
menegakkan pokok anti-taklid — "Tunjukkan alasanmu!" menutup pintu taklid
turut-turutan; beragamalah dengan berfikir, pergunakan akal, jangan hanya
beragama karena pusaka. Al-Mishbah paling analitis-teologis: al-Biqa'i (surga
sebagai ganjaran vs ayat sebelumnya sebagai sebab keimanan); ciri bahasa Qur'an
yang singkat-padat dan indikator permusuhan Yahudi-Nasrani; Allah membantah
langsung tanpa perantara; bukti yang dituntut adalah wahyu Ilahi. Tahlili
paling kaidah-hukum: bentuk jamak *amani* dimaknai luas dan isyarat kaidah
bahwa pendapat tanpa bukti yang benar tidak boleh diterima. Ringkas paling
ringkas dan retoris: menambah "mimpi-mimpi" (tidak ada pada ketiga mufasir
lain) dan menutup dengan kalimat yang tidak ada pada ketiganya — "Ketahuilah,
kamu tidak akan pernah dapat menunjukkan bukti itu!".

### §5.2 — QS 2:112 (penyerahan diri dan pahala; menutup rukuk 14)

**Hamka (hlm. 269, DRAF).** "Sekali-kali tidak!" Perkataan yang benar ialah:
"Barangsiapa yang menyerahkan dirinya kepada Allah, dan diapun berbuat baik,
maka untuknyalah pahalanya di sisi Tuhannya." Menyerahkan diri kepada Tuhan,
tunduk dengan segenap jiwa dan raga, tidak membantah dan tidak mendurhakai,
tidak menolak kebenaran. Lalu dibuktikan dengan kesudian berbuat baik, beramal.
Bukan mengakui menyerah kepada Tuhan dengan mulut saja, melainkan mesti ada
bukti. Itulah yang akan beroleh pahala dan beroleh surga Allah. Tidak peduli
apa dia orang Arab atau Yahudi, Nasrani atau Shabi'in. "Dan tidaklah ada
ketakutan atas mereka" — tidak ada rasa takut akan mendapat azab dan siksa dan
murka Ilahi, karena diri telah menyerah kepada-Nya sejak semula, dan amal pun
telah diperbuat. "Dan tidaklah mereka akan berdukacita" — tidak akan
berdukacita bahwa amalan tidak akan diterima dan usaha mereka akan sia-sia
belaka. *Aslama wajhahu*: artinya, mereka telah menyerahkan diri kepada Tuhan.
Itulah yang pasti masuk surga. *Aslama* menjadi *Yuslimu* dan mashdarnya atau
pokok kata ialah Islam. Sebab itu orang yang Islamlah yang akan masuk surga,
walaupun tadinya dia dari Yahudi, dari Nasrani atau dari musyrik penyembah
berhala. Sehingga walaupun ada orang yang menyebut dirinya telah Islam, tetapi
sebutan saja, tidak diikuti oleh amal yang baik, tidaklah akan masuk ke dalam
surga. Lantaran itu maka nama Islam bukanlah nama golongan. Bukan nama satu
keturunan dan bukan nama satu negeri. Islam itu ialah sikap hidup! Ayat ini
telah menyumbat mulut orang yang mengakui dirinya Islam, tetapi hanya mulut
saja, padahal ketaatan kepada Tuhan tidak ada. Mereka Islam hanya karena
keturunan atau tanda peta belaka. Maka sama sajalah keadaan mereka, sama-sama
*amani* atau angan-angan dan khayal sebagai orang Yahudi dan Nasrani itu pula.

**Al-Mishbah (hlm. cetak ±297–298, DRAF).** "Tidak demikian, yakni tidak seperti
apa yang diucapkan atau diyakini oleh Ahl al-Kitab, bahkan siapa pun yang
menyerahkan wajahnya — seluruh hidup dan totalitasnya — kepada Allah, yakni
demi karena-Nya, sedang ia *muhsin*, yakni selalu berbuat kebajikan, maka
baginya pahala di sisi Tuhannya berupa kebahagiaan di dunia dan kebahagiaan di
akhirat berupa surga dan bahkan lebih dari surga, dan tiada rasa takut menimpa
mereka, dari siapa pun, dan tidak juga mereka bersedih hati atas sesuatu yang
pernah menimpanya." Jangan Anda menduga — karena redaksi ayat ini "siapa yang
menyerahkan wajahnya" berbentuk tunggal dan bukan "wajah mereka" — bahwa ia
hanya berlaku bagi seorang tertentu saja. Tidak. Penggunaan bentuk tunggal itu
dimaksudkan untuk mempertegas tindakan masing-masing, orang per orang. Sekali
lagi, penggunaan bentuk tunggal itu untuk mengisyaratkan bahwa tidak ada yang
masuk surga karena dibawa oleh orang lain. Masing-masing orang berjuang dengan
dirinya sendiri, dan masing-masing memperoleh ganjaran sesuai dengan karya dan
pengabdiannya. "Wajah" adalah bagian yang termulia dari jasmani manusia. Pada
wajah terdapat mata, hidung, dan mulut atau lidah. Kegembiraan dan kesedihan,
amarah, rasa takut, dan sedih, bahkan semua emosi manusia dapat tampak melalui
wajah. Wajah adalah gambaran identitas manusia, sekaligus menjadi lambang
seluruh totalitasnya. Kalau yang termulia telah diserahkan atau telah tunduk,
maka yang lain pasti telah serta merta turut tunduk pula. Amal di sini, bukan
sembarang amal, tetapi amal yang menjadikan ia wajar dinamai dalam ukuran Allah
sebagai seorang *muhsin* yang lebih banyak kebaikannya dari keburukannya.
Ganjaran mereka adalah masuk ke surga, bahkan mungkin lebih dari surga, yakni
ridha-Nya, dan kenikmatan memandang wajah-Nya. Kata *muhsin* telah dijelaskan
maknanya ketika menafsirkan QS al-Baqarah 2:59 dan 2:83.

**Kemenag (tahlili).** Anggapan masing-masing golongan dari Ahli Kitab tidak
benar, karena masuk surga tidak hanya dimonopoli oleh suatu bangsa atau suatu
golongan, tetapi akan didapat oleh siapa saja yang berusaha mendapatkannya
dengan ketentuan harus beriman dan beramal saleh. Sebagai ketegasan, Allah
memberikan pernyataan bahwa barang siapa beriman kepada Allah dan membuktikan
imannya itu dengan amal yang ikhlas, maka dia akan memperoleh pahala. Allah
tidak akan menyia-nyiakan amal baik seorang hamba. Ayat ini juga menunjukkan
bahwa iman yang tidak direalisasikan dalam amal saleh, tidak menjamin
tercapainya kebahagiaan seseorang (an-Nisa'/4:124; al-Anbiya'/21:94). Apabila
mereka telah berserah diri kepada Allah dan beramal saleh, maka mereka tidak
perlu khawatir dan bersedih. Di antara tabiat orang-orang mukmin ialah apabila
mereka ditimpa sesuatu yang tidak menyenangkan, mereka akan menyelidiki
sebab-sebab terjadinya dan berusaha keras untuk mengatasinya. Kalau masih juga
belum teratasi, mereka menyerahkan persoalan itu kepada kekuasaan Allah.

**Kemenag (ringkas).** Tidak! Mereka berdusta. Yang akan memasuki surga bukan
hanya Yahudi atau Nasrani, melainkan barang siapa yang menyerahkan diri,
tunduk, patuh, taat, ikhlas sepenuhnya kepada Allah, dan dia berbuat baik,
beriman, membenarkan, dan mengikuti apa yang dibawa oleh Rasulullah, dia
mendapat pahala di sisi Tuhannya dan tidak ada rasa takut pada mereka di
akhirat dan mereka tidak bersedih hati. Mereka kekal dalam kenikmatan.

**Jalalayn (sekunder).** "Tidak demikian" — bahkan yang akan masuk surga itu
ialah selain mereka. "Barang siapa yang menyerahkan wajahnya kepada Allah",
maksudnya tunduk pada perintah-Nya. Ditekankan menyerahkan "wajah" atau "muka"
karena merupakan anggota tubuh yang paling mulia, maka anggota tubuh yang
lainnya harus lebih tunduk lagi. "Sedangkan ia berbuat kebaikan", terutama
bertauhid. "Maka baginya pahala di sisi Tuhannya", artinya sebagai ganjaran
amal perbuatannya itu ialah surga.

**Perbandingan:** Keempat uraian sepakat: syarat masuk surga itu universal —
penyerahan diri kepada Allah ditambah perbuatan baik — bukan monopoli golongan
atau bangsa. Hamka paling tegas dan paling menegur ke dalam: *aslama* → Islam;
"Islam itu sikap hidup, bukan nama golongan, bukan nama keturunan, bukan nama
negeri" — dan teguran kerasnya diarahkan kepada Muslim yang Islam hanya karena
keturunan atau "tanda peta" belaka, yang keadaannya sama saja dengan *amani*
Yahudi-Nasrani. Al-Mishbah paling linguistik-teologis: bentuk tunggal "siapa
yang menyerahkan wajahnya" berarti perjuangan per orang — tidak ada yang masuk
surga karena dibawa orang lain — sedang bentuk jamak sesudahnya berarti ganjaran
yang diperoleh bersama; wajah = bagian termulia, gambaran identitas dan lambang
totalitas; *muhsin* = yang lebih banyak kebaikannya daripada keburukannya;
ganjaran = surga "dan bahkan lebih dari surga", yakni ridha-Nya dan kenikmatan
memandang wajah-Nya. Tahlili paling pastoral-sistematis: iman harus
direalisasikan dalam amal saleh dan tabiat mukmin menghadapi kesulitan.
Ringkas paling padat dan paling berbeda isinya: membuka dengan "Tidak! Mereka
berdusta" (tidak ada pada ketiganya) dan merumuskan kebaikan sebagai "beriman,
membenarkan, dan mengikuti apa yang dibawa oleh Rasulullah" — rumusan ini tidak
ada pada Al-Mishbah maupun tahlili, tetapi sejajar dengan Ibn Kathir
("*muhsin* = mengikuti Rasulullah dalam beramal") — lihat D-10; ia menutup
dengan "Mereka kekal dalam kenikmatan" (tidak ada pada ketiganya). Jalalayn
(sekunder) paling ringkas: *muhsin* = bertauhid (*muwaḥḥid*). Ayat ini menutup
rukuk 14.

### §5.3 — QS 2:113 (saling menafikan Yahudi-Nasrani; membuka rukuk 15)

**Hamka (hlm. 269–270, DRAF).** "Dan berkata orang Yahudi: Tidak ada
orang-orang Nasrani itu atas sesuatu." Pendeknya orang Nasrani itu tidak sebuah
juga, kamilah yang benar! "Dan berkata orang-orang Nasrani: Tidak ada orang
Yahudi itu atas sesuatu jua." Kamilah yang benar! "Padahal mereka membaca
Kitab." Orang Yahudi membaca Kitab Taurat, di dalamnya dinyatakan bahwa akan
ada Nabi yang akan menyambung usaha Nabi-nabi yang terdahulu. Orang Nasrani
pun membaca Kitab, yaitu Kitab Injil. Di dalamnyapun tersebut bahwa kedatangan
Isa Almasih adalah menggenapkan isi Taurat, dan tidak akan merubah isi Taurat.
Di antara Kitab dengan Kitab tidak selisih, tetapi pengikut menjadi berselisih.
Yang satu mengatakan yang lain tidak berdasar, tidak sebuah juga. Yang lain
berkata pula. "Begitu jugalah orang-orang yang tidak berpengetahuan, berkata
seumpama kata mereka itu (pula)." Mengatakan diri awaklah yang lebih, orang
lain tidak ada yang benar. Orang musyrikin Arab begitu pula berkata kepada
Yahudi dan Nasrani. Orang Majusi Persia niscaya begitu pula bicara terhadap
pemeluk agama atau golongan yang lain, yaitu sudah menjadi kebiasaan yang
merata dan umum di antara sekalian orang yang memeluk agama tidak dengan
pengetahuan. "Maka Allah akan memutuskan di antara mereka di hari kiamat pada
barang yang telah mereka perselisihkan itu." Telah dapat dikira-kirakan apa
keputusan yang akan diambil Tuhan terhadap mereka semuanya, baik dia bernama
Yahudi, Nasrani, Majusi, orang Arab Makkah dan Madinah, orang Shabi'in dan
lain-lain, yang beragama tidak dengan pengetahuan itu, yang berkata bahwa yang
benar adalah pihak mereka masing-masing saja. Yang lain ahli neraka semua.
Hanya mereka yang akan masuk surga. Sudah nampak terlebih dahulu garis yang
ditentukan Tuhan. Yaitu siapa di antara mereka yang benar-benar berserah diri
kepada Allah dan beramal yang baik? Yang agamanya bukan hanya di ujung lidah,
tetapi kosong dari otak dan kosong dari hati? Bagaimana pula kita hai kaum
Muslimin? Apakah surga hanya tertentu buat orang Islam saja? Dan yang benar
hanyalah orang Islam saja? Yahudi tidak sebuah juga. Nasrani tidak sebuah juga?
Kalau engkau mengatakan bahwa yang cukup segala sesuatunya hanyalah orang
Islam, sudahkah engkau ketahui hakikat agamamu yang engkau peluk? Apakah sah
beragama dengan kebodohan?

**Al-Mishbah (hlm. cetak ±299–300, DRAF).** Ayat ini berhubungan erat dengan
ayat yang lalu yang mengungkap ucapan orang Yahudi dan Nasrani bahwa tidak ada
yang masuk surga kecuali masing-masing mereka. Dan orang-orang Yahudi itu juga
berkata: "Orang-orang Nasrani itu tidak mempunyai suatu pegangan", dan
sebaliknya orang-orang Nasrani berkata: "Orang-orang Yahudi tidak mempunyai
suatu pegangan." Sungguh aneh ucapan mereka yang saling menyalahkan itu padahal
mereka sama-sama membaca al-Kitab. Demikian pula keanehan yang terjadi dari
orang-orang yang tidak mengetahui, yakni kaum musyrikin. Mereka juga mengatakan
seperti ucapan mereka. Orang-orang Yahudi dan Nasrani saling melontarkan
tuduhan tidak mempunyai pegangan dalam hal keberagamaan mereka. Jika demikian,
masing-masing menganggap lawannya tidak akan masuk surga, karena masing-masing
mereka tidak mempunyai pegangan. Keyakinan orang Nasrani tentang Nabi Isa
adalah keliru. Dia bukan Nabi yang dijanjikan oleh Taurat. Dia bukan anak
Tuhan, tetapi anak yang lahir dari perzinahan. Demikian antara lain pandangan
orang Yahudi terhadap Nasrani. Sebaliknya Nasrani berpandangan, bahwa
orang-orang Yahudi telah sesat, tidak mengakui kenabian dan ketuhanan Yesus,
tidak menerima jalan keselamatan yang dibawanya, sehingga mereka tidak wajar
masuk ke surga. Lanjutan ayat menyatakan *wa hum yatluna al-Kitab* — "padahal
mereka (sama-sama) membaca al-Kitab". Penggalan ayat ini mengecam, sekaligus
menunjukkan rasa heran atas sikap mereka itu, yakni keduanya mengaku mempunyai
kitab suci dari Tuhan, tetapi mereka berselisih. "Demikian pula orang-orang yang
tidak mengetahui, mengatakan seperti ucapan mereka." Sikap mereka sama dengan
orang-orang musyrik penduduk kota Mekah yang mempersekutukan Allah. Tetapi
boleh jadi ada alasan bagi penduduk Mekah karena mereka tidak tahu, sebab tidak
pernah mendapat kitab suci. Jika demikian Ahl al-Kitab yang sifatnya seperti
dilukiskan di atas, lebih buruk dari kaum musyrikin. Ahl al-Kitab berselisih
tanpa dapat mencapai titik temu. Jika demikian, biarkan saja. Karena Allah akan
memutuskan di antara mereka pada hari Kiamat, tentang apa-apa yang mereka
perselisihkan.

**Kemenag (tahlili).** Orang Yahudi beranggapan bahwa orang-orang Nasrani
tidak mempunyai pegangan sedikit pun. Orang Yahudi mengingkari Almasih, padahal
mereka telah membaca Kitab Taurat yang di dalamnya terdapat berita tentang
kedatangan Nabi Isa. Orang Yahudi memberikan sebutan pada Almasih dengan
sebutan yang tidak sepantasnya. Orang Nasrani beranggapan pula bahwa orang
Yahudi tidak mempunyai pegangan agama yang benar, karena orang Yahudi telah
mengingkari kenabian Almasih, yang bertindak sebagai penyempurna agama mereka.
Padahal mereka telah membaca Kitab, yang semestinya tidak akan terjadi
tuduh-menuduh itu. Kalau demikian, mereka mengatakan sesuatu yang tidak
tercantum dalam Kitab mereka, karena Taurat memuat berita gembira tentang
kedatangan Almasih yang menyempurnakan peraturan-peraturan agama yang dibawa
oleh Musa a.s. bukan untuk membatalkan. Secara singkat dapat dikatakan bahwa
agama mereka sebenarnya satu. Hanya saja karena ada bagian-bagian yang dibuang
dari isi Kitab itu, terjadilah tuduh-menuduh itu. Dengan demikian Kitab yang
mereka baca itu menjadi bukti kedustaan mereka. Kata-kata yang mereka ucapkan
bukanlah persoalan baru, bahkan bangsa sebelum mereka mengatakan sesuatu tanpa
didasari bukti-bukti yang kuat. Seperti penganut wasaniah, paganisme (penyembah
berhala) juga mengatakan pada agama lain, bahwa agama yang dianut orang itu
tidak mempunyai pegangan apa-apa. Kemudian Allah memberikan penegasan bahwa
Allah adalah Yang Maha Mengetahui segala kebenaran dan kebatilan yang mereka
perselisihkan.

**Kemenag (ringkas).** Dan orang Yahudi berkata, "Orang Nasrani itu tidak
memiliki sesuatu, yakni pegangan berupa agama yang benar, padahal Nabi Isa
telah datang kepada mereka, lalu mereka mengingkarinya." Dan orang-orang
Nasrani juga berkata, "Orang-orang Yahudi tidak memiliki sesuatu, yakni
pegangan berupa agama yang benar, padahal Nabi Musa telah datang kepada
mereka, lalu mereka mengingkarinya." Padahal, mereka membaca Kitab, yakni
Taurat bagi orang Yahudi dan Injil bagi orang Nasrani. Apa yang disebutkan
dalam ayat ini merupakan isi perdebatan antara Yahudi dan Nasrani di hadapan
Rasulullah. Rafi bin Harmalah, seorang Yahudi, mengatakan kepada orang
Nasrani, "Kalian tidak punya suatu pegangan dan telah kafir terhadap Isa dan
Injil." Seorang Nasrani dari Najran lalu menanggapinya, "Kalian juga tidak
punya suatu pegangan dan telah kafir terhadap Musa dan Taurat." Demikian pula
orang-orang musyrik Arab yang tidak berilmu; mereka berkata seperti ucapan
mereka, Ahli Kitab, itu. Maka Allah akan mengadili mereka pada hari Kiamat,
tentang apa yang mereka perselisihkan dalam soal agama.

**Jalalayn (sekunder).** "Dan orang-orang Yahudi berkata, 'Orang-orang Nasrani
tidak mempunyai sesuatu pegangan'", yakni sesuatu yang dapat diakui, di samping
mereka tidak pula beriman kepada Isa. "Sebaliknya orang-orang Nasrani
mengatakan, 'Orang Yahudi tidak mempunyai sesuatu pegangan'", yang dapat
dipercaya, dan mereka kafir pula kepada Nabi Musa. "Padahal mereka" kedua
golongan tersebut "sama-sama membaca Alkitab" yang diturunkan kepada mereka.
Di dalam kitab suci orang Yahudi terdapat pengukuhan terhadap Nabi Isa dan
dalam kitab suci orang Kristen terdapat pengukuhan terhadap Nabi Musa.
"Demikian pula", maksudnya seperti yang mereka katakan itu, "dikatakan oleh
orang-orang yang tidak mengetahui", yakni orang-orang musyrik dari golongan
Arab dan lainnya, "seperti ucapan mereka itu", penjelasan bagi makna "demikian
pula", artinya kepada setiap penganut agama lain, mereka katakan bahwa mereka
tidak mempunyai dasar atau pedoman. "Maka Allah akan mengadili di antara mereka
pada hari kiamat mengenai apa yang mereka persengketakan itu", yakni tentang
urusan agama, sehingga semua pihak yang membenarkannya akan masuk surga dan
sebaliknya orang yang menyangkalnya akan masuk neraka.

**Perbandingan:** Keempat uraian sepakat pada ironinya: sama-sama membaca
Kitab, tetapi saling menafikan — dan Allah yang akan memutuskan di hari Kiamat.
Hamka paling umum-moral: "Di antara Kitab dengan Kitab tidak selisih, tetapi
pengikut menjadi berselisih" — dan ia menutup dengan menegur balik kaum
Muslimin sendiri ("Apakah surga hanya tertentu buat orang Islam saja? …
Apakah sah beragama dengan kebodohan?"). Al-Mishbah paling tajam isinya: ia
merinci tuduhan Yahudi bahwa Isa "bukan anak Tuhan, tetapi anak yang lahir
dari perzinahan" dan tuduhan Nasrani bahwa Yahudi "telah sesat, tidak mengakui
kenabian dan ketuhanan Yesus"; dan ia menilai Ahl al-Kitab "lebih buruk dari
kaum musyrikin" karena musyrikin Mekah boleh jadi punya alasan tidak tahu
(tidak pernah mendapat kitab suci). Tahlili paling menjelaskan: "agama mereka
sebenarnya satu", hanya saja ada bagian-bagian Kitab yang dibuang sehingga
terjadilah tuduh-menuduh; ia menambahkan preseden bangsa sebelum mereka dan
penganut wasaniah/paganisme yang berkata serupa. Ringkas satu-satunya yang
memberi nama dan adegan: debat Rafi bin Harmalah (Yahudi) vs seorang Nasrani
dari Najran di hadapan Rasulullah — materi ini tidak ada pada Hamka,
Al-Mishbah, maupun tahlili (D-11). Catatan: latar debat Yahudi Madinah vs
Nasrani Najran memang disebut Jalalayn — tetapi pada 2:111, bukan pada 2:113,
dan tanpa nama Rafi bin Harmalah. Ayat ini membuka rukuk 15.

### §5.4 — QS 2:114 (menghalangi masjid dan berusaha merobohkannya)

**Hamka (hlm. 271–276, DRAF).** "Dan siapakah yang lebih aniaya dari
orang-orang yang menghalang-halangi mesjid-mesjid Allah daripada akan disebut
padanya nama-Nya seraya berusaha mereka pada meruntuhkannya?" Meskipun Nabi
Muhammad s.a.w. telah datang membawa agama Tauhid, membawa Islam dan telah
berdiri mesjid Rasulullah di Madinah, namun perlindungan kepada sekalian tempat
beribadat menyembah Allah Yang Maha Esa dengan ayat ini telah dinyatakan.
Mesjid artinya ialah tempat sujud: di ayat ini dipakai kata jama' yaitu
*masaajid*, artinya semua tempat bersujud, semua tempat bersembahyang. Dengan
jalan pertanyaan yang bernama *Istifham-Inkari*, yaitu pertanyaan berisi
sanggahan keras, tempat-tempat beribadat itu telah dibela dengan ayat ini:
siapa yang lebih zalim dari orang-orang yang menghalang-halangi mesjid-mesjid
Allah? Artinya, tidak ada lagi orang yang lebih zalim dari orang yang berbuat
demikian. Apatah lagi setelah menghalang-halang berusaha pula meruntuhkannya.
"Mereka itu tidaklah akan masuk ke dalamnya, melainkan dengan ketakutan."
Padahal apabila orang telah masuk ke dalam sebuah tempat beribadat, baik dia
mesjid Islam atau sinagog Yahudi, atau gereja Nasrani, namun suasana di
dalamnya sudah lain. Orang-orang yang masuk ke dalamnya dengan hati lembut,
telah menyediakan diri buat tafakkur kepada Tuhan. Tetapi tidak boleh
dihalangi, apatah lagi dirusak dan diruntuhkan. Dikatakan di dalam ayat ini
rahasia jiwa orang yang amat zalim itu: mereka memang takut masuk ke dalam
mesjid karena jiwa mereka sudah sangat berjauhan dengan Tuhan. Keganasan mereka
menghalangi orang beribadat, atau menghancurkan mesjid bukanlah karena mereka
gagah berani, tetapi si pengecut. "Untuk mereka di dalam dunia ini adalah
kehinaan." Sebab mereka menjadi timbulan sumpah dan nista orang yang dianiaya.
— "Dan untuk mereka di akhirat adalah azab yang besar." Macam-macam pulalah
riwayat ahli tafsir tentang sebab turun ayat ini. Kadang-kadang mereka bawakan
hikayat seketika Nebukadnesar menaklukkan Jerusalem, lalu meruntuh dan
menghancurkan Haikal Sulaiman atau Baitul Maqdis yang terkenal itu. Ada pula
yang mengisahkan masuknya tentara Romawi ke Palestina 130 tahun setelah
wafatnya Nabi Isa Almasih, lalu mereka hancurkan pula kembali bangunan-bangunan
ibadat orang Yahudi. Ada pula yang mengatakan bahwa ayat ini adalah suatu
bayangan bahaya besar yang akan datang kemudian hari dalam Islam sendiri, yaitu
datangnya kaum Qaramithah menyerang Makkah merusak mesjid dan mencungkil
Hajarul Aswad (Batu Hitam) dari Ka'bah dan membawanya ke Bahrain, pusat
kedudukan mereka. Sampai 22 tahun lamanya batu mulia itu tertahan di sana. Dan
ada juga mentafsirkan ketika tentara Salib menyerang negeri-negeri Islam dan
meruntuhkan mesjid-mesjid. Tetapi meskipun semuanya itu dipandang dari sanad
riwayat tidaklah kuat untuk menjadi sebab turun ayat, namun ayat ini telah
menjadi pendirian yang pokok dari Islam, yaitu membela dan mempertahankan dan
menjaga kemuliaan tempat-tempat beribadat. Baik tempat beribadat orang Yahudi
atau orang Nasrani, atau, apatah lagi mesjid-mesjid Islam. Dengan pemeluk kedua
agama itu pertukaran fikiran tentang itikad boleh diteruskan. Kepercayaan
mereka yang salah boleh dibantah, akal dapat diadu dengan akal. Tetapi sinagog,
gereja dan biara mereka tidak boleh diganggu. Tidak boleh diganggu adalah kata
yang masih pasif. Melainkan lebih tegas lagi, wajib dibela dan dipertahankan.
Malahan pembelaan terhadap tempat-tempat beribadat itulah yang menjadi dasar
politik mendirikan pertahanan dalam Islam. Artinya membentuk tentara dalam
Islam, menjadikan senjata dan kendaraan untuk perang, semuanya itu tujuan
pertama adalah guna mempertahankan dan membela sinagog, gereja, biara dan
mesjid dari kezaliman luar. Hamka menguatkan pendirian ini dengan rangkaian
contoh sejarah (D-17): pesan Abu Bakar kepada Usamah dan Khalid bin al-Walid
agar rumah-rumah ibadat jangan diganggu; Umar bin Khathab di Jerusalem — Umar
menolak sembahyang di dalam Gereja Qiyamah agar kelak orang Islam tidak meminta
sembahyang di situ sehingga mengganggu Nasrani beribadat; Sultan Muhammad
Penakluk (al-Fatih) menaklukkan Konstantinopel (1453) lalu mengakui Patriark
Nasrani; Kerajaan Prancis tahun 1830 menaklukkan Aljazair lalu merampas mesjid
Islam dan mengalihkannya menjadi gereja; Kaisar Moghul Aurangzeb meruntuhkan
kuil-kuil Hindu tetapi tidak mengganggu gereja-gereja Kristen Portugis; Kaisar
Akbar membentuk agama baru, Din Ilahi. Hamka menutup: ayat ini terus menjadi
ancaman keras kepada penguasa-penguasa Islam, jangan menghalangi orang
beribadat di rumah ibadat, jangan merusakkan tempat beribadat, karena perbuatan
itu sangat zalim; dan pertahankanlah sinagog, gereja dan biara, kemudian itu
mesjid Islam, daripada gangguan orang-orang yang bermaksud kepada agama memuja
Allah, Tuhan Allah Yang Maha Esa.

**Al-Mishbah (hlm. cetak ±300–302, DRAF).** Semua kelompok di atas, Yahudi,
Nasrani dan kaum musyrikin, telah keliru dan berlaku aniaya. Kaum musyrikin di
Mekah menghalangi kaum muslimin melaksanakan shalat di Mesjid al-Haram.
Orang-orang Yahudi enggan mengarah ke Ka'bah di Mesjid al-Haram, dan sebelumnya
ada sekelompok bangsa Romawi yang menyerang Mesjid al-Aqsha. Abrahah dari
Ethiopia juga pernah bermaksud meruntuhkan Ka'bah. Ada riwayat yang dinisbahkan
kepada Ibn Abbas yang menyatakan bahwa ayat ini turun berkaitan dengan upaya
kaum musyrikin Mekah menghalangi orang-orang Muslim memasuki kota Mekah dan
berthawaf di Mesjid al-Haram. Riwayat ini cukup beralasan, dan dengan demikian
dapat dikatakan bahwa setelah ayat-ayat lalu menyelesaikan kecamannya terhadap
orang-orang Yahudi, kini kecaman beralih kepada kaum musyrikin Mekah. Semua
dapat dicakup oleh kecaman ayat ini: "Siapakah yang lebih aniaya daripada
mereka, yaitu orang yang menghalang-halangi menyebut nama Allah dalam
mesjid-mesjid-Nya, dan berusaha untuk merobohkannya?" Merobohkan tidak harus
berarti menghancurkan bangunannya, tetapi juga dapat berarti menghalanginya
berfungsi sesuai fungsi yang dikehendaki Allah. "Mereka itu tidak sepatutnya
masuk ke dalamnya, yakni ke mesjid, kecuali dengan rasa takut" — kepada Allah
dan takut kepada manusia, karena sebentar lagi orang-orang mukmin akan mendapat
kekuatan sehingga yang berlaku amat aniaya itu akan dapat ditindak dan dijatuhi
sanksi sesuai dengan perbuatan aniaya mereka. Mesjid adalah rumah suci lagi
mulia. Mesjid adalah milik Allah. Apa yang dimaksud dengan mesjid-mesjid oleh
ayat di atas? Dia adalah Mesjid al-Haram di Mekah. Tetapi mengapa ia berbentuk
jamak? Bukankah Mesjid al-Haram sejak dulu hingga kini hanya satu? Benar,
tetapi mesjid itu amat agung. Di sana terdapat Ka'bah. Siapa yang shalat di
sana mendapat 100.000 ganjaran, padahal di mesjid Madinah hanya 10.000, di
Mesjid al-Aqsha hanya 1000, dan di tempat lain hanya satu ganjaran (D-15).
Jika demikian, wajar jika Mesjid al-Haram ditunjuk dengan bentuk jamak. Demikian
alasan satu pihak dari sejumlah ulama. Yang lain berkata, mesjid adalah semua
bangunan yang dikhususkan untuk beribadah kepada Allah, di mana pun berada,
termasuk Mesjid al-Haram. Bukankah mesjid adalah tempat sujud? Sedangkan Allah
telah menjadikan bumi seluruhnya sebagai tempat sujud buat kaum muslimin.
Sebagaimana sabda Nabi saw., "Allah menjadikan bumi buat aku dan umatku sebagai
tempat sujud dan sarana penyucian" (HR. Bukhari dan Muslim). Betapapun, pada
akhirnya mereka yang menghalangi berperannya mesjid sesuai dengan fungsinya —
baik Mesjid al-Haram maupun selainnya — akan mendapat kehinaan di dunia, dan ini
telah terbukti dengan kekalahan, keterbunuhan dan penawanan sekian banyak
tokoh-tokoh musyrik dalam peperangan Badr serta kekalahan total yang mereka
alami ketika Nabi saw. dan kaum muslimin berhasil menguasai kota Mekah; dan di
akhirat nanti mereka mendapat siksa yang berat.

**Kemenag (tahlili).** Di antara tindakan orang yang paling zalim ialah:
(1) Menghalang-halangi orang menyebut nama Allah di dalam masjid-masjid-Nya.
Termasuk di dalamnya menghalang-halangi segala perbuatan yang berhubungan
dengan urusan agama, seperti mempelajari dan mengamalkan agama, iktikaf,
salat, zikir dan sebagainya. (2) Merobohkan masjid-masjid Allah (tempat
ibadah). Termasuk di dalamnya perbuatan, usaha, atau tindakan yang bertujuan
untuk merusak, merobohkan, serta menghalang-halangi pendirian masjid dan
sebagainya. Kedua macam perbuatan itu merupakan perbuatan zalim, karena
mengakibatkan hilangnya syiar agama Allah. Para mufasir sependapat bahwa ayat
di atas mengisyaratkan "tindakan yang umum" dan "tindakan yang khusus".
"Tindakan yang umum" ialah segala macam tindakan yang berhubungan dengan
menghalang-halangi manusia beribadah di dalam masjid dan tindakan merobohkan
masjid-masjid Allah (tempat ibadah). "Tindakan yang khusus" ialah bahwa ayat di
atas diturunkan untuk menjelaskan atau mengisyaratkan bahwa telah terjadi suatu
peristiwa dalam sejarah yang sifatnya sama dengan sifat-sifat tindakan atau
perbuatan yang disebut di dalam ayat. Para mufasir berbeda pendapat tentang
peristiwa yang dimaksud. Pendapat pertama: ayat di atas mengisyaratkan tindakan
orang-orang musyrik Mekah yang menghalang-halangi keinginan Rasulullah saw.
beserta para sahabatnya yang hendak mengerjakan ibadah umrah pada bulan
Zulhijah tahun ke 6 Hijri (bulan Maret 628 M). Sikap kaum musyrik itu akhirnya
melahirkan Perjanjian Hudaibiyah. Pendapat kedua: ayat di atas mengisyaratkan
tindakan raja Titus (70 M) dari bangsa Romawi, anak dari kaisar Vespasianus,
yang menghancurkan Haikal Sulaiman dan tempat-tempat ibadah orang-orang Yahudi
dan Nasrani di Yerusalem. Tindakan orang musyrik Mekah menghalang-halangi
Rasulullah saw. dan kaum Muslimin memasuki kota Mekah untuk melaksanakan ibadah
umrah dan tindakan raja Titus menghancurkan Baitulmakdis, termasuk di dalam
"tindakan yang umum". Sedang yang dimaksud "tindakan khusus" yang sesuai dengan
ayat ini ialah pendapat kedua, karena adanya perkataan "merobohkan masjid" Allah
di dalam ayat. Kaum musyrik Mekah tidak pernah merobohkan Masjid Allah dalam
arti yang sebenarnya; mereka hanya mengotori Baitullah dan menghalangi kaum
Muslim beribadah. Sedang Titus dan tentaranya benar-benar telah merobohkan
Baitullah di Yerusalem dan membunuh orang-orang yang beribadah kepada Allah
(D-18). Lanjutan ayat menerangkan sifat-sifat yang harus dilakukan oleh manusia
ketika memasuki masjid Allah, dengan tunduk, patuh dan memurnikan ketaatannya
hanya kepada Allah semata. Pada akhir ayat, Allah mengancam orang yang
melakukan tindakan-tindakan di atas dengan kehinaan di dunia dan azab yang
pedih di akhirat.

**Kemenag (ringkas).** Dan siapakah yang lebih zalim, berdosa, memusuhi Allah,
dan menentang perintah-Nya daripada orang yang melarang di dalam masjid-masjid
Allah untuk beribadah dan menyebut nama-Nya, dan berusaha merobohkannya dengan
menghentikan syiar-syiar agama di dalamnya, merusak kesucian agama yang
menyebabkan mereka melupakan Penciptanya, menyebarkan kemungkaran di
masyarakat, dan membuat kerusakan di bumi? Mereka tidak pantas memasukinya
kecuali dengan rasa takut, tunduk, taat, dan patuh kepada Allah. Mereka
mendapat kehinaan di dunia sebagai akibat dari kezaliman mereka, dan di akhirat
mendapat azab yang berat dalam neraka Jahanam yang merupakan tempat menetap
yang paling hina. Ayat ini Allah turunkan sebagai jawaban atas sikap kaum
kafir Mekah yang melarang Nabi Muhammad salat di Masjidilharam.

**Jalalayn (sekunder).** "Dan siapakah yang melarang menyebut nama Allah dalam
mesjid-mesjid-Nya", misalnya salat dan bertasbih, "dan berusaha untuk
merobohkannya", baik dengan jalan meruntuhkan mesjid itu maupun dengan
menggagalkan orang untuk mengunjungi dan memasukinya. Ayat ini turun
menceritakan perbuatan orang-orang Romawi yang telah merobohkan Baitulmakdis
atau orang-orang musyrik Mekah yang menghalang-halangi Nabi saw. ketika
mengunjungi Baitullah pada tahun perjanjian Hudaibiah. "Mereka itu tidak
sepatutnya memasukinya kecuali dengan rasa takut" — kalimat ini kalimat berita
dengan arti perintah, artinya ancamlah mereka itu dengan jihad, sehingga tidak
seorang pun masuk ke dalamnya dengan rasa aman.

**Perbandingan — identifikasi pelaku (lihat §5.8.4):** Keempat uraian sepakat
bahwa yang dikecam adalah menghalang-halangi ibadah di masjid dan berusaha
merobohkannya, dan bahwa itu kezaliman yang paling besar. Perbedaannya justru
pada SIAPA pelakunya. **Hamka TIDAK menunjuk satu pelaku**: ia mendaftar
riwayat-riwayat (Nebukadnezar meruntuhkan Haikal Sulaiman; Romawi masuk
Palestina 130 tahun setelah wafat Isa; Qaramithah mencungkil Hajar Aswad 22
tahun di Bahrain; tentara Salib) dan menyatakan sendiri bahwa semuanya
"dipandang dari sanad riwayat tidaklah kuat untuk menjadi sebab turun ayat";
yang ia tegaskan adalah prinsip umum yang berlaku ke depan — membela dan
mempertahankan semua tempat ibadat (sinagog, gereja, biara, mesjid), bahkan
menjadikannya dasar politik pertahanan Islam. **Al-Mishbah** mencakup semua
kelompok (musyrikin Mekah menghalangi salat di Masjidil Haram; Yahudi enggan
mengarah ke Ka'bah; Romawi menyerang Masjid al-Aqsha; Abrahah hendak
meruntuhkan Ka'bah) dan menilai riwayat Ibnu Abbas — musyrikin menghalangi
masuk Mekah dan thawaf — "cukup beralasan", sehingga kecaman beralih kepada
musyrikin Mekah. **Tahlili** menyajikan dua pendapat dengan kerangka "tindakan
umum vs tindakan khusus": (1) musyrikin Mekah menghalangi umrah Zulhijah 6 H
(→ Hudaibiyah, → Fathu Mekah); (2) Titus 70 M menghancurkan Haikal Sulaiman —
dan tahlili sendiri menilai pendapat kedua yang sesuai sebagai "tindakan
khusus", karena kata "merobohkan" tidak cocok untuk musyrikin Mekah (mereka
tidak pernah merobohkan masjid dalam arti sebenarnya). **Ringkas** hanya
memberi satu identifikasi — "kaum kafir Mekah yang melarang Nabi Muhammad
salat di Masjidilharam" — rumusan ketiga yang tidak sama persis dengan
Al-Mishbah (masuk Mekah dan thawaf) maupun tahlili (umrah 6 H; Titus) — lihat
D-12. Soal makna "merobohkan": Al-Mishbah memperluasnya menjadi menghalangi
fungsi masjid; tahlili memperluasnya menjadi menghalang-halangi pendirian
masjid; Hamka memperluasnya menjadi prinsip pertahanan; ringkas memperluasnya
menjadi menghentikan syiar, merusak kesucian, menyebarkan kemungkaran. Soal
"masuk kecuali dengan rasa takut": Hamka membacanya secara psikologis (si
zalim memang takut masuk tempat ibadat karena jiwanya jauh dari Tuhan; ia
pengecut, bukan pemberani); Al-Mishbah membacanya ganda (takut kepada Allah dan
takut kepada manusia, karena mukmin akan segera mendapat kekuatan); tahlili
membacanya sebagai nubuat (musyrik Mekah akan memasuki Masjidilharam dengan
takut setelah Fathu Mekah); Jalalayn membacanya sebagai perintah (ancamlah
mereka dengan jihad).

### §5.5 — QS 2:115 (timur dan barat milik Allah; "wajah Allah"; kiblat)

**Hamka (hlm. 277–279, DRAF).** "Dan kepunyaan Allahlah Timur dan Barat."
Ahli tafsir al-Jalal menafsirkannya demikian: "maka kepunyaan Allahlah seluruh
jagat ini," sebab di mana-mana ada Timur dan di mana-mana ada Barat. Apabila
kita tegak menghadap ketepatan matahari terbit (*masyriq*) maka yang di
belakang kita adalah Barat, yang di kanan kita adalah Selatan dan di kiri kita
adalah Utara. "Maka ke mana juapun kamu menghadap, di sanapun ada wajah Allah:
sesungguhnya Allah adalah Maha Luas, lagi Maha Mengetahui." Inilah hikmat yang
sebenarnya: ke manapun kita menghadapkan muka ketika beribadat kepada Tuhan,
ketika sembahyang pun, asal hati telah dihadapkan kepada Allah, diterimalah
ibadat itu oleh Tuhan. Sebab Timur dan Barat, Utara ataupun Selatan, Allah jua
yang empunya. Memang kemudiannya telah diatur oleh Rasulullah, dengan perintah
Sabda Tuhan menentukan Ka'bah Masjidil Haram sebagai kiblat tetap, namun
sekali-sekali ketika hari sangat gelap misalnya, sehingga kita tidak tahu arah
kiblat, ke manapun saja muka menghadap, sah jualah sembahyang kita, asal hati
khusyu'. Malahan kalau hati tidak khusyu' terhadap kepada wajah Tuhan, walaupun
telah menghadap ke kiblat Masjidil Haram, belum juga tentu sembahyang itu akan
diterima Tuhan. Imam Ghazali berpendirian tidak sah sembahyang kalau tidak
khusyu'. Asy-Syaikh al-Akbar Muhyiddin Ibnu Arabi pernah menyatakan pendirian
bahwa menghadap kiblat menurut fahamnya tidaklah syarat sah sembahyang. Tetapi
karena telah ijma' seluruh ulama menyatakan bahwa menghadap kiblat adalah
syarat sah sembahyang, diapun tidak mau berpisah dari ijma' itu. Ayat ini
dapatlah menimbulkan faham bahwasanya yang teramat penting, yang menjadi inti
sejati daripada sembahyang, ialah khusyu' menghadap ke wajah Tuhan. Adapun
menghadap kiblat ke Ka'bah dalam sembahyang adalah wajib dituruti karena
perintah yang nyata. Dan ayat 115 ini tetap berlaku kuasanya di malam sangat
gelap, sehingga kita tidak tahu di mana kiblat. Atau kita sedang di atas kapal
udara yang menuju ke satu tujuan, bukan menjuruskan ke Ka'bah. Sesungguhnya
Maha Luaslah Tuhan Allah itu, Dia Ada di mana-mana dan Maha Mengetahui akan
kepatuhan hati hamba-hamba-Nya sekalian. Ketika menafsirkan ayat 106 tentang
nasikh dan mansukh, telah kita bayangkan juga khilafiyah ulama tentang adakah
atau tidak suatu hukum yang mansukh di dalam al-Qur'an? Maka ayat 115 ini
menjadi salah satu khilafiyah tentang adanya nasikh dan mansukh. Golongan yang
mengatakan adanya nasikh dan mansukh mengatakan bahwa ayat 115 ini telah
mansukh, sebab kemudiannya telah datang ayat 144 dan 149 dan 150 yang
menentukan Masjidil Haram sebagai kiblat. Menurut suatu riwayat yang dibawakan
oleh Ibnul Mundzir dan Ibnu Abi Hatim dan al-Hakim — dan dia berkata riwayat
ini shahih — dan al-Baihaqi di dalam Sunannya, dari Ibnu Abbas, bahwa dia
berkata: "Yang mula-mula sekali dimansukhkan dari al-Qur'an menurut ingatan
kita — tetapi Allah yang lebih tahu (*wallahu a'lam*) — ialah urusan kiblat."
Tetapi golongan yang mempertahankan bahwa di dalam al-Qur'an tidak ada hukum
yang mansukh menyatakan bahwa di dalam ayat ini pun tidak terdapat mansukh.
Sebab isi ayat 115 ini tetap berlaku. Menurut mereka, tetaplah ke mana sajapun
kita menghadapkan muka, namun di sana tetap ada wajah Allah. Perintah
menghadapkan muka kepada Ka'bah tetap berlaku untuk mempersatukan seluruh
kiblat kaum Muslimin, jangan sampai mereka berpecah-belah. Apa lagi ada pula
sebuah riwayat yang diriwayatkan oleh Ibnu Abi Syaibah dan Abd bin Humaid, dan
Muslim dan Tirmidzi dan an-Nasa'i dan lain-lain, yang diterima dari sahabat
Ibnu Umar, bahwasanya Rasulullah s.a.w. pernah sembahyang di atas kendaraannya,
yaitu sembahyang *tathawwu'* (sembahyang sunnat), ke mana saja tunggangannya
itu menghadapkannya. Lalu Ibnu Umar membaca ayat "Ke mana juapun kamu
menghadap, maka di sanalah wajah Allah" (ayat 115 ini) dan dia berkata: "Pada
keadaan seperti inilah ayat ini diturunkan." Dikuatkan pula oleh suatu riwayat
yang diriwayatkan oleh Bukhari, yang diterimanya daripada sahabat Jabir bin
Abdullah, bahwa Nabi s.a.w. pernah sembahyang di atas tunggangannya menghadap
ke Timur, tetapi apabila dia akan sembahyang yang *maktubat* (yang 5 waktu)
beliau pun turun dan menghadaplah beliau ke kiblat, lalu sembahyang. Dan ada
pula sebuah hadis yang diriwayatkan oleh Abd bin Humaid, dan Ibnu Majah dan
Ibnu Jarir dan lain-lain, dan diriwayatkan pula oleh Tirmidzi (meskipun
Tirmidzi ini mengatakan dha'if) yang diterima dari sahabat Nabi, Amir bin
Rabi'ah, bahwa Amir bin Rabi'ah ini pernah bersama banyak sahabat Nabi
berjalan mengiringkan beliau dalam satu perjalanan. Malam sangat gelap, lalu
datang waktu sembahyang, mereka pun turun sembahyang, ada orang yang pergi ke
atas batu dan sembahyang di sana. Setelah hari siang, ternyata bahwa mereka
sembahyang tadi malam itu tidak menghadap tepat arah kiblat, lalu disampaikan
hal itu kepada Rasulullah s.a.w. Maka turunlah ayat ini. Dengan alasan yang
demikian, segolongan yang mengatakan tidak ada nasikh tidak ada mansukh
menguatkan bahwa ayat 115 tidak mansukh. Walaupun pada riwayat yang diterima
daripada Amir bin Rabi'ah ini seakan-akan nampak bahwa ayat 115 kemudian turun
daripada ayat 144 dan 149 dan 150, dan diragukan kesahihan hadis ini oleh
Tirmidzi, tetapi setelah disambungkan dengan hadis riwayat Ibnu Umar dan Jabir
tadi, teranglah bahwa ayat 115 tidak mansukh, tetapi tetap berlaku, yaitu
untuk sembahyang: sembahyang *tathawwu'* di atas kendaraan, atau di waktu
tidak jelas di mana arah kiblat sebab hari gelap, atau di zaman modern kita
sekarang ini, kita sembahyang yang sunnat atau yang wajib sedang di dalam
kereta api, bahkan di dalam kapal udara.

**Al-Mishbah (hlm. cetak ±302–303, DRAF).** Seperti dikemukakan pada awal
uraian, ayat-ayat surah al-Baqarah turun setelah Nabi Muhammad saw. berhijrah
ke Madinah. Keberadaan kaum muslimin di sana menjadikan mereka tidak dapat
melaksanakan ibadah di Mesjid al-Haram. Untuk itu, Allah menghibur mereka yang
berkeinginan keras untuk ke sana, tetapi terhalangi oleh satu dan lain sebab
dengan firman-Nya di atas. "Milik Allah Yang Maha Agung timur — arah terbitnya
cahaya — dan milik-Nya juga segala apa yang berkaitan dan terdapat di sana,
dan demikian juga barat — arah terbenamnya cahaya. Jika demikian, seluruh arah
adalah milik-Nya, maka karena itu ke mana pun kamu menghadap, yakni ke arah
mana pun kamu menghadap selama ini sebagaimana Dia perintahkan, maka di situlah
kamu menemukan wajah Allah, yakni arah yang Dia restui. Sesungguhnya Allah
Maha Luas rahmat-Nya lagi Maha Mengetahui." Firman-Nya *wa lillahi al-masyriqu
wa al-maghribu* — milik Allah timur dan barat, yakni seluruh penjuru. Semua
mengetahui bahwa matahari terbit dari sebelah timur dan tenggelam di sebelah
barat. Di mana pun manusia berada, di utara atau selatan, di timur atau barat,
pada saat tertentu, semua akan disinari cahaya matahari sejak saat terbitnya
hingga saat terbenamnya, dan semua juga tertutupi dari sinarnya ketika ia
terbenam. Jika demikian, matahari mengunjungi seluruh penjuru. Ayat ini memilih
arah timur dan barat untuk mewakili seluruh penjuru, karena di sana arah terbit
dan tenggelamnya matahari. Seluruh penjuru adalah milik Allah. Tidak ada tempat
khusus bagi Allah. Mereka yang mengarah ke timur atau ke barat adalah akibat
posisi di mana mereka berada. Karena itu di Indonesia, kaum muslimin ketika
shalat mengarah ke Barat. Di tempat lain mungkin ke Timur Laut, atau Tenggara.
Masing-masing sesuai posisinya dengan arah Ka'bah. Seluruh penjuru adalah
milik Allah. Karena itu, jangan bersedih dan jangan juga khawatir tidak
mendapat ganjaran yang banyak dari-Nya, karena sesungguhnya Allah Maha Luas
rahmat-Nya sehingga dapat memberi kepada siapa pun, lagi Maha Mengetahui siapa
yang wajar menerimanya. Setelah itu, uraian surah al-Baqarah kembali berhubungan
dengan ayat 113, yang berbicara tentang ucapan dan/atau keyakinan orang Yahudi
dan Nasrani.

**Kemenag (tahlili).** Sebab turunnya ayat ini ialah seperti diriwayatkan oleh
Jabir sebagai berikut: "Kami telah diutus oleh Rasulullah saw. dalam suatu
peperangan dan aku termasuk dalam pasukan itu. Ketika kami berada di tengah
perjalanan, kegelapan mencekam kami, sehingga kami tidak mengetahui arah
kiblat." Segolongan di antara kami berkata, "Kami telah mengetahui arah
kiblat, yaitu ke sana, ke arah utara." Maka mereka salat dan membuat garis di
tanah. Sebagian kami berkata, "Arah kiblat ke sana ke arah selatan." Dan
mereka membuat garis di tanah. Tatkala hari subuh dan matahari pun terbit,
garis itu mengarah ke arah yang bukan arah kiblat. Tatkala kami kembali dari
perjalanan dan kami tanyakan kepada Rasulullah saw. tentang peristiwa itu, maka
Nabi saw. diam dan turunlah ayat ini. Allah swt. menegaskan pemilikan-Nya
terhadap seluruh alam ini. Dia sendiri yang mengaturnya, mengetahui apa saja
yang terjadi di dalamnya, baik kecil maupun besar. Karena itu pada dasarnya,
ke mana saja manusia menghadapkan mukanya dalam berdoa atau beribadah, ke
timur, barat, utara, selatan, ke bawah, ke atas, dan sebagainya, pasti doa dan
ibadahnya itu didengar Allah dan sampai kepada-Nya. Ayat ini membantah
kepercayaan bahwa Allah mempunyai tempat, bahwa doa atau ibadah akan didengar
dan sampai kepada Allah bila hamba yang berdoa dan beribadah itu menghadap ke
arah tertentu saja atau suatu tempat yang dianggap lebih mulia dari tempat yang
lain dan sebagainya. Kata *wajh* banyak sekali artinya. Dalam ayat ini berarti
"kehadiran". Berdasarkan ayat di atas dan sebab turunnya, dapat ditetapkan
hukum sebagai berikut: (1) Kiblat itu pada dasarnya ialah seluruh arah. Kemana
saja hamba menghadap pasti menemui wajah Allah. Untuk memelihara kesatuan dan
persatuan kaum Muslimin ditetapkanlah Ka'bah sebagai arah kiblat. (2) Apabila
hari sangat gelap dan arah kiblat tidak diketahui, maka boleh salat menghadap
ke arah yang diyakini sebagai kiblat. Jika ternyata kemudian arah itu bukan
arah kiblat maka salatnya tetap sah. (3) Bagi orang yang berada di atas
kendaraan yang sedang berjalan, ia boleh berkiblat ke arah yang dia sukai.
Sebagian ulama menganjurkan berkiblat ke arah depan dari kendaraan itu.

**Kemenag (ringkas).** Dan milik Allah timur dan barat. Artinya, Allah adalah
Tuhan bumi seluruhnya. Ke mana pun kamu menghadap ketika menunaikan salat, di
sanalah wajah Allah, yaitu kiblat yang diinginkan Allah bagimu. Sungguh, Allah
Mahaluas, tidak sempit dan tidak terbatas, Maha Mengetahui siapa yang menghadap
kepada-Nya di mana pun ia berada.

**Jalalayn (sekunder).** Ketika orang-orang Yahudi mengecam penggantian kiblat
atau tentang salat sunah di atas kendaraan selama dalam perjalanan dengan
menghadap ke arah yang dituju, turunlah ayat: "Dan milik Allahlah timur dan
barat", karena keduanya merupakan ujung dan pangkalnya (bumi seluruhnya). "Maka
ke mana saja kamu menghadap", maksudnya menghadapkan mukamu di waktu salat
atas titah-Nya, "maka di sanalah" di arah sanalah "wajah Allah", maksudnya
kiblat yang diridai-Nya. "Sesungguhnya Allah Maha Luas", maksudnya kemurahan-Nya
meliputi segala sesuatu, "lagi Maha Mengetahui" tentang pengaturan makhluk-Nya.

**Perbandingan — "wajah Allah" (lihat §5.8.5):** Keempat uraian sepakat:
seluruh penjuru milik Allah, dan Ka'bah sebagai kiblat tetap tidak menghapus
berlakunya ayat ini dalam keadaan tertentu. Hamka tidak menafsirkan "wajah"
secara leksikal; intinya ialah khusyu' menghadap ke wajah Tuhan — bahkan kalau
hati tidak khusyu', sembahyang yang sudah menghadap kiblat pun belum tentu
diterima (Ghazali: tidak sah sembahyang kalau tidak khusyu'; Ibnu Arabi:
menghadap kiblat bukan syarat sah, tetapi tunduk pada ijma'); dan ia memakai
ayat ini untuk khilafiyah nasikh-mansukh yang panjang — golongan yang mengatakan
ayat 115 mansukh oleh 2:144, 149, 150 (riwayat Ibnu Abbas) vs golongan yang
mengatakan tidak ada mansukh (riwayat Ibnu Umar, Jabir, Amir bin Rabi'ah) —
dengan kesimpulan Hamka sendiri: ayat 115 tidak mansukh, tetap berlaku untuk
salat sunnat di atas kendaraan, malam gelap, bahkan kereta api dan kapal udara.
Al-Mishbah paling kosmologis: timur-barat dipilih karena di sana terbit dan
tenggelamnya matahari, dan matahari "mengunjungi seluruh penjuru"; "wajah
Allah = arah yang Dia restui"; tidak ada tempat khusus bagi Allah; contoh
Indonesia (salat mengarah ke Barat); fungsi ayat = menghibur Muslim Madinah
yang terhalang ke Masjidil Haram dan menenangkan mereka agar jangan bersedih
dan jangan khawatir tidak mendapat ganjaran yang banyak. Tahlili paling
teologis-yuridis: *wajh* = "kehadiran"; ayat membantah kepercayaan bahwa Allah
mempunyai tempat; tiga hukum (kiblat dasar seluruh arah; salat gelap tetap sah;
kendaraan boleh berkiblat ke arah yang disukai); dan ia satu-satunya yang
membuka dengan sabab Jabir (malam gelap, utara vs selatan). Ringkas paling
ringkas: "wajah Allah, yaitu kiblat yang diinginkan Allah bagimu" — sejajar
dengan Jalalayn ("kiblat yang diridai-Nya") dan dekat dengan Al-Mishbah ("arah
yang Dia restui"); dan "Mahaluas, tidak sempit dan tidak terbatas" adalah
rumusan sendiri.

### §5.6 — Uraian yang KOSONG dan pola Kemenag ringkas terhadap Al-Mishbah

**Tidak ada uraian tafsir yang KOSONG pada rentang ini.** Hamka 5/5, Al-Mishbah
5/5, Kemenag tahlili 5/5, Kemenag ringkas 5/5. **Rentang ketujuh yang
sepenuhnya seimbang di Juz 1** setelah 2:81–85, 2:86–90, 2:91–95, 2:96–100,
2:101–105, dan 2:106–110. Tidak ada uraian yang diisi dari tafsir lain; setiap
ringkasan di atas berasal dari mufasirnya masing-masing.

**Temuan: pola 2:81–105 TIDAK kembali; pola 2:106–110 yang berlanjut, bahkan
lebih jauh (D-09).** Pada 2:81–85, 2:86–90, 2:91–95, 2:96–100, dan 2:101–105
ringkas terbukti parafrasa/padatan Al-Mishbah (kadang hampir verbatim). Pada
2:106–110 ringkas BUKAN parafrasa dekat Al-Mishbah (campuran: sebagian
memadatkan Al-Mishbah, sebagian sejajar tahlili atau Jalalayn, sebagian rumusan
sendiri). Pada 2:111–115 ringkas lebih jauh lagi dari Al-Mishbah: pada
2:111–114 materi khas Al-Mishbah absen total dan materi yang hanya ada pada
ringkas mendominasi; pada 2:115 kedekatannya tidak dapat dibuktikan. Bukti
kata-per-kata per ayat:
- **2:111.** Pembuka ringkas — "Itu hanya angan-angan dan mimpi-mimpi mereka"
  — kata "mimpi-mimpi" TIDAK ADA pada Al-Mishbah (Al-Mishbah: "angan-angan
  mereka yang kosong belaka", dengan rujukan *amani* ke 2:78). Penutup
  ringkas — "Ketahuilah, kamu tidak akan pernah dapat menunjukkan bukti itu!"
  — TIDAK ADA pada Al-Mishbah. Materi khas Al-Mishbah TIDAK MUNCUL pada
  ringkas: pendapat al-Biqa'i (surga = ganjaran keimanan vs ayat sebelumnya =
  sebab keimanan); Allah membantah langsung tanpa perantara; bukti yang
  dituntut adalah wahyu Ilahi.
- **2:112.** Pembuka ringkas — "Tidak! Mereka berdusta." — TIDAK ADA pada
  Al-Mishbah. Rumusan ringkas — "beriman, membenarkan, dan mengikuti apa yang
  dibawa oleh Rasulullah" — TIDAK ADA pada Al-Mishbah, yang merumuskan
  *muhsin* sebagai "lebih banyak kebaikannya dari keburukannya" dan membahas
  tunggal vs jamak serta wajah sebagai identitas/totalitas; TIDAK ADA pula
  pada tahlili. Rumusan ringkas itu justru sejajar dengan Ibn Kathir
  ("*muhsin* = mengikuti Rasulullah dalam beramal") — hipotesis sumber lain,
  DRAF (D-10). Penutup ringkas — "Mereka kekal dalam kenikmatan" — TIDAK ADA
  pada Al-Mishbah.
- **2:113.** Ringkas memuat adegan debat dengan nama dan tempat: "Rafi bin
  Harmalah, seorang Yahudi, mengatakan kepada orang Nasrani, 'Kalian tidak
  punya suatu pegangan dan telah kafir terhadap Isa dan Injil.' Seorang Nasrani
  dari Najran lalu menanggapinya, 'Kalian juga tidak punya suatu pegangan dan
  telah kafir terhadap Musa dan Taurat.'" — TIDAK ADA pada Al-Mishbah, yang
  justru merinci tuduhan Yahudi (Isa "bukan anak Tuhan, tetapi anak yang lahir
  dari perzinahan") dan tuduhan Nasrani (Yahudi "telah sesat, tidak mengakui
  kenabian dan ketuhanan Yesus") serta penilaian "Ahl al-Kitab lebih buruk dari
  kaum musyrikin". TIDAK ADA pula pada tahlili. Satu-satunya titik temu dengan
  Jalalayn adalah latar debat Yahudi Madinah vs Nasrani Najran — tetapi
  Jalalayn menyebutnya pada 2:111, bukan 2:113, dan tanpa nama Rafi bin
  Harmalah (D-11).
- **2:114.** Ringkas merumuskan pelaku dan sabab dalam satu kalimat: "Ayat
  ini Allah turunkan sebagai jawaban atas sikap kaum kafir Mekah yang melarang
  Nabi Muhammad salat di Masjidilharam" — TIDAK ADA pada Al-Mishbah, yang
  menilai riwayat Ibnu Abbas (menghalangi masuk Mekah dan berthawaf) "cukup
  beralasan" dan mendaftar pelaku lain (Yahudi enggan ke Ka'bah; Romawi
  menyerang Masjid al-Aqsha; Abrahah); TIDAK ADA pula pada tahlili, yang
  memberi dua pendapat (umrah Zulhijah 6 H; Titus 70 M). Materi khas
  Al-Mishbah TIDAK MUNCUL pada ringkas: perdebatan jamak *masajid* (100.000
  vs 10.000 vs 1.000 ganjaran; bumi sebagai tempat sujud); "takut kepada
  Allah dan takut kepada manusia"; kehinaan di dunia = kekalahan Badr dan
  Fathu Mekah. Sebaliknya, rumusan ringkas — "memusuhi Allah", "merusak
  kesucian agama yang menyebabkan mereka melupakan Penciptanya, menyebarkan
  kemungkaran di masyarakat" — adalah rumusan sendiri (D-12).
- **2:115.** Ringkas: "di sanalah wajah Allah, yaitu kiblat yang diinginkan
  Allah bagimu." Frasa ini sejajar dengan Jalalayn ("kiblat yang diridai-Nya")
  dan dekat dengan Al-Mishbah ("arah yang Dia restui") — dari frasa ini saja
  tidak dapat diputuskan apakah ringkas memadatkan Al-Mishbah atau Jalalayn.
  Materi khas Al-Mishbah TIDAK MUNCUL pada ringkas: fungsi ayat sebagai
  hiburan bagi Muslim Madinah yang terhalang ke Masjidil Haram; analogi
  matahari yang "mengunjungi seluruh penjuru"; contoh Indonesia (salat
  mengarah ke Barat); "jangan bersedih dan jangan khawatir tidak mendapat
  ganjaran yang banyak". Frasa "Mahaluas, tidak sempit dan tidak terbatas"
  adalah rumusan sendiri. Maka 2:115 diklasifikasikan AMBIGU: paling banter
  pemadatan yang sangat bebas, bukan parafrasa dekat yang dapat dibuktikan.

**Kesimpulan.** (a) Klaim "ringkas = parafrasa/padatan Al-Mishbah" TIDAK berlaku
untuk rentang 2:111–115; hubungan ringkas–Al-Mishbah di sini longgar dan
bercampur — pada 2:111–114 ringkas membawa materi sendiri yang tidak ada pada
Al-Mishbah, dan pada 2:115 kedekatannya tidak dapat dibuktikan. (b) Pola
2:106–110 (campuran) yang berlanjut, bukan pola 2:81–105 yang kembali. (c)
Ringkas tetap BUKAN saksi independen — ia merangkum dari kumpulan sumber yang
sama (termasuk Al-Mishbah, tahlili, Jalalayn, dan kemungkinan Ibn Kathir pada
2:112) — tetapi derajat kedekatannya dengan Al-Mishbah pada rentang ini jauh
lebih rendah daripada 2:101–105, dan pada 2:111–114 praktis tidak ada. (d) Tiga
saksi independen tetap Hamka, Al-Mishbah, dan Kemenag (tahlili). (e) Temuan ini
DRAF (D-09): perlu konfirmasi ke cetakan *Tafsir Ringkas/Wajiz* sebelum
dijadikan kesimpulan final dossier. Kemungkinan yang perlu dicek: apakah
ringkas pada rentang ini memang disusun dari sumber yang berbeda, atau apakah
perbedaan ini hanya akibat pemadatan yang lebih bebas — dan apakah "mengikuti
apa yang dibawa oleh Rasulullah" pada 2:112 memang berasal dari Ibn Kathir.

### §5.7 — Pola tafsir lintas ayat (hanya dari yang terbaca)

- **Hamka paling sosial-historis, paling kiasan, dan paling tegas menegur ke
  dalam.** Ia mengaitkan ayat dengan keadaan umat dan sejarah panjang
  (Qaramithah dan Hajar Aswad 22 tahun di Bahrain; Umar di Gereja Qiyamah;
  al-Fatih dan Patriark Konstantinopel; Prancis 1830 di Aljazair; Aurangzeb
  dan Akbar; Toynbee di Jakarta; Mesjid Al-Azhar Kebayoran dan Istiqlal) dan
  memakai kiasan yang hidup (agama jadi golongan; Islam "tanda peta"; si zalim
  itu pengecut, bukan pemberani). Pada 2:111–112 ia paling keras menegur kaum
  Muslimin sendiri: Muslim yang Islam hanya karena keturunan atau tanda peta
  sama saja dengan *amani* Yahudi-Nasrani; "Apakah sah beragama dengan
  kebodohan?" Pada 2:114 ia satu-satunya yang TIDAK menunjuk satu pelaku dan
  malah menjadikan ayat ini dasar politik pertahanan Islam (membela sinagog,
  gereja, biara, mesjid). Pada 2:115 ia satu-satunya yang membahas khilafiyah
  nasikh-mansukh secara panjang dan menerapkannya ke zaman modern (kereta api,
  kapal udara).
- **Quraish Shihab (Al-Mishbah) paling analitis-linguistik dan paling banyak
  menyajikan pluralitas.** Ia membedakan makna kata (*amani*, rujuk 2:78;
  *muhsin*, rujuk 2:59 dan 2:83; *wajh* = identitas dan totalitas; *masajid*
  jamak — dua pendapat ulama; *wajah Allah* = arah yang direstui), memakai
  analogi penjelas (matahari mengunjungi seluruh penjuru; 100.000 vs 10.000
  vs 1.000 ganjaran), mengaitkan antar-ayat secara eksplisit (al-Biqa'i
  2:110→2:111; 2:81→2:112; 2:111→2:113; 2:113→2:115), dan menyajikan dua
  pendapat sebelum menyatakan kecenderungannya sendiri (riwayat Ibnu Abbas
  2:114 "cukup beralasan"). Ia juga satu-satunya yang memberi penilaian moral
  yang tajam ("Ahl al-Kitab lebih buruk dari kaum musyrikin") dan yang merinci
  tuduhan Yahudi tentang Isa ("anak yang lahir dari perzinahan").
- **Kemenag (tahlili) paling merangkum dengan kerangka hukum dan contoh
  konkret.** Kerangkanya: kaidah "pendapat tanpa bukti tidak boleh diterima"
  (2:111); iman + amal saleh dengan dua kutipan ayat (2:112); "agama mereka
  sebenarnya satu" + preseden wasaniah (2:113); "tindakan umum vs tindakan
  khusus" dengan dua pendapat dan penilaian sendiri (Titus sebagai tindakan
  khusus, 2:114); tiga hukum kiblat (2:115). Hikmahnya dirumuskan sistematis
  dan nadanya paling pastoral (tabiat mukmin menghadapi kesulitan; sifat-sifat
  memasuki masjid).
- **Kemenag (ringkas) paling padat dan praktis, dengan tambahan yang hanya
  ada padanya.** Rumusannya definisional dan berisi arahan langsung
  ("Ketahuilah, kamu tidak akan pernah dapat menunjukkan bukti itu!"; "Mereka
  berdusta"; "Mereka kekal dalam kenikmatan"). Tiga materi hanya ada padanya:
  "mengikuti apa yang dibawa oleh Rasulullah" (2:112); adegan debat Rafi bin
  Harmalah vs Nasrani Najran (2:113); "melarang Nabi salat di Masjidilharam"
  (2:114) — ketiganya berstatus DRAF (D-10, D-11, D-12).

### §5.8 — Pluralitas sensitif (pendapat berlabel sumber, bukan satu keputusan)

#### §5.8.1 — Klaim eksklusif surga (2:111–112)
- **Hamka:** klaim itu lahir karena agama dijadikan golongan (nama suku Yahudi; nama negeri Nazaret). Bantahannya: tunjukkan alasan — dakwaan tanpa alasan tidak dapat diterima; "Hatu burhanakum" menutup pintu taklid. Syarat surga: *aslama* → Islam sebagai sikap hidup, bukan nama golongan/keturunan/negeri; Muslim yang Islam hanya karena keturunan atau "tanda peta" sama saja dengan *amani* Yahudi-Nasrani.
- **Al-Mishbah:** Allah membantah langsung tanpa perantara; bukti yang dituntut adalah wahyu Ilahi, karena surga/neraka wewenang Allah semata (bahkan Nabi tidak tahu siapa yang berhak memasukinya). Al-Biqa'i: 2:111 tentang surga sebagai ganjaran keimanan, 2:110 tentang sebab keimanan. Syarat surga: menyerahkan wajah (seluruh hidup dan totalitas) + *muhsin* (lebih banyak kebaikannya dari keburukannya); ganjaran "lebih dari surga", yakni ridha-Nya dan kenikmatan memandang wajah-Nya; bentuk tunggal menekankan perjuangan per orang, bentuk jamak menekankan ganjaran bersama.
- **Kemenag (tahlili):** masuk surga tidak dimonopoli bangsa/golongan; syaratnya beriman dan beramal saleh; iman yang tidak direalisasikan dalam amal saleh tidak menjamin kebahagiaan (an-Nisa' 4:124; al-Anbiya' 21:94). Kaidah: pendapat yang tidak didasarkan pada bukti-bukti yang benar tidak boleh diterima.
- **Kemenag (ringkas):** klaim itu "angan-angan dan mimpi-mimpi"; syarat surga: menyerahkan diri (tunduk, patuh, taat, ikhlas sepenuhnya) + berbuat baik, beriman, membenarkan, dan "mengikuti apa yang dibawa oleh Rasulullah"; penutup: "Mereka kekal dalam kenikmatan."
- **Jalalayn (sekunder):** *muhsin* = bertauhid (*muwaḥḥid*); pahala = surga; tidak takut/bersedih di akhirat.

#### §5.8.2 — Makna "menyerahkan wajah" dan *muhsin* (2:112)
- **Hamka:** *aslama wajhahu* = menyerahkan diri kepada Tuhan; *aslama* → *yuslimu*, mashdarnya Islam; Islam = sikap hidup.
- **Al-Mishbah:** wajah = bagian termulia dari jasmani, gambaran identitas, lambang seluruh totalitas; kalau yang termulia telah tunduk, yang lain pasti turut tunduk; *muhsin* = yang lebih banyak kebaikannya dari keburukannya (rujuk 2:59, 2:83).
- **Kemenag (tahlili):** berserah diri + amal saleh yang ikhlas; iman senantiasa diiringi amal saleh.
- **Kemenag (ringkas):** tunduk, patuh, taat, ikhlas sepenuhnya + "mengikuti apa yang dibawa oleh Rasulullah" (D-10).
- **Jalalayn (sekunder):** *aslama wajhahu* = tunduk pada perintah-Nya; wajah ditekankan karena anggota paling mulia; *muhsin* = bertauhid.
- "Wajah" di sini (wajah manusia) berbeda pemakaiannya dengan "wajah Allah" pada 2:115 — jangan disamakan (D-20).

#### §5.8.3 — Siapa "orang-orang yang tidak mengetahui" (2:113)
- **Al-Mishbah:** kaum musyrikin (Mekah); mereka boleh jadi punya alasan tidak tahu karena tidak pernah mendapat kitab suci — sehingga Ahl al-Kitab yang berselisih itu "lebih buruk dari kaum musyrikin".
- **Kemenag (tahlili):** bangsa sebelum mereka yang berkata tanpa bukti yang kuat; contohnya penganut wasaniah/paganisme (penyembah berhala) yang berkata serupa kepada agama lain.
- **Hamka:** orang musyrikin Arab, orang Majusi Persia, dan siapa pun yang memeluk agama tidak dengan pengetahuan — kebiasaan yang merata dan umum.
- **Kemenag (ringkas):** orang-orang musyrik Arab yang tidak berilmu; ditambah adegan debat Rafi bin Harmalah vs Nasrani Najran (D-11).
- **Jalalayn (sekunder):** orang-orang musyrik dari golongan Arab dan lainnya; mereka berkata kepada setiap penganut agama lain bahwa mereka tidak mempunyai dasar atau pedoman.

#### §5.8.4 — Siapa pelaku penghalang masjid (2:114)
- **Hamka:** TIDAK menunjuk satu pelaku. Riwayat-riwayat yang dibawakan (Nebukadnezar; Romawi 130 tahun setelah Isa; Qaramithah; tentara Salib) semuanya "dipandang dari sanad riwayat tidaklah kuat untuk menjadi sebab turun ayat". Yang ditegaskan: prinsip umum membela semua tempat ibadat, bahkan sebagai dasar politik pertahanan Islam.
- **Al-Mishbah:** semua kelompok tercakup (musyrikin Mekah; Yahudi yang enggan ke Ka'bah; Romawi; Abrahah); riwayat Ibnu Abbas (musyrikin menghalangi masuk Mekah dan berthawaf) dinilai "cukup beralasan", sehingga kecaman beralih kepada musyrikin Mekah.
- **Kemenag (tahlili):** dua pendapat — (1) musyrikin Mekah menghalangi umrah Zulhijah 6 H (→ Hudaibiyah → Fathu Mekah); (2) Titus 70 M menghancurkan Haikal Sulaiman. Tahlili sendiri menilai pendapat kedua yang sesuai sebagai "tindakan khusus", karena musyrikin Mekah tidak pernah merobohkan masjid dalam arti sebenarnya (D-18).
- **Kemenag (ringkas):** kaum kafir Mekah yang "melarang Nabi Muhammad salat di Masjidilharam" — rumusan ketiga (D-12).
- **Jalalayn (sekunder):** orang-orang Romawi yang merobohkan Baitulmakdis ATAU musyrikin Mekah yang menghalangi Nabi pada tahun Hudaibiyah.

#### §5.8.5 — "Wajah Allah" dan kiblat (2:115)
- **Hamka:** intinya khusyu' menghadap ke wajah Tuhan; kalau hati tidak khusyu', sembahyang yang sudah menghadap kiblat pun belum tentu diterima (Ghazali: tidak sah sembahyang kalau tidak khusyu'; Ibnu Arabi: menghadap kiblat bukan syarat sah, tetapi tunduk pada ijma'). Khilafiyah: ayat 115 mansukh oleh 2:144/149/150 (riwayat Ibnu Abbas) vs tidak mansukh (riwayat Ibnu Umar, Jabir, Amir bin Rabi'ah) — Hamka menyimpulkan tidak mansukh; berlaku untuk salat sunnat di atas kendaraan, malam gelap, kereta api, kapal udara (D-14).
- **Al-Mishbah:** "wajah Allah = arah yang Dia restui"; tidak ada tempat khusus bagi Allah; timur-barat mewakili seluruh penjuru (analogi matahari); fungsi ayat = menghibur Muslim Madinah yang terhalang ke Masjidil Haram.
- **Kemenag (tahlili):** *wajh* = "kehadiran"; ayat membantah kepercayaan bahwa Allah mempunyai tempat; tiga hukum: kiblat dasar seluruh arah (Ka'bah ditetapkan demi kesatuan); salat gelap tetap sah; kendaraan boleh berkiblat ke arah yang disukai.
- **Kemenag (ringkas):** "wajah Allah, yaitu kiblat yang diinginkan Allah bagimu"; "Mahaluas, tidak sempit dan tidak terbatas".
- **Jalalayn (sekunder):** "wajah Allah = kiblat yang diridai-Nya"; "Maha Luas" = kemurahan-Nya meliputi segala sesuatu.

#### §5.8.6 — Makna "masjid-masjid" jamak (2:114)
- **Hamka:** *masaajid* = semua tempat bersujud — mesjid Islam, sinagog Yahudi, gereja Nasrani — semuanya dilindungi dan wajib dibela.
- **Al-Mishbah:** dua pendapat ulama — (a) Masjidil Haram (jamak karena amat agung; 100.000 vs 10.000 vs 1.000 ganjaran); (b) semua bangunan yang dikhususkan untuk beribadah kepada Allah, karena bumi seluruhnya dijadikan tempat sujud (HR. Bukhari dan Muslim).
- **Kemenag (tahlili):** masjid-masjid Allah = tempat ibadah; menghalangi ibadah di dalamnya dan merobohkannya, termasuk menghalang-halangi pendirian masjid.
- **Kemenag (ringkas):** masjid-masjid Allah untuk beribadah dan menyebut nama-Nya; merobohkannya = menghentikan syiar-syiar agama di dalamnya.
- **Jalalayn (sekunder):** menyebut nama Allah di dalamnya, misalnya salat dan tasbih; merobohkannya = meruntuhkan atau menggagalkan orang mengunjungi dan memasukinya.

### §5.9 — Asbabun nuzul

Tidak ada riwayat asbabun nuzul berantai yang tervalidasi dalam ketiga tafsir pada sesi ini untuk 2:111–115. Yang tercatat di bawah ini semuanya DRAF atau sekunder; **jangan tampilkan sebagai sabab tervalidasi** (D-45).

- **2:111 — debat Yahudi Madinah vs Nasrani Najran (Jalalayn, sekunder).** Jalalayn (via niadi, tanpa sanad): ucapan ini dikeluarkan oleh orang-orang Yahudi Madinah dan Kristen Najran tatkala mereka berbantahan di hadapan Nabi saw. — DRAF. Tidak ada sabab 2:111 pada Hamka, Al-Mishbah, maupun tahlili.
- **2:112 — tidak ada sabab.**
- **2:113 — debat Rafi bin Harmalah vs Nasrani Najran (hanya pada ringkas).** Ringkas: "Rafi bin Harmalah, seorang Yahudi, mengatakan kepada orang Nasrani, 'Kalian tidak punya suatu pegangan dan telah kafir terhadap Isa dan Injil.' Seorang Nasrani dari Najran lalu menanggapinya, 'Kalian juga tidak punya suatu pegangan dan telah kafir terhadap Musa dan Taurat.'" — tanpa sanad; ejaan nama DRAF; latar debat yang sama disebut Jalalayn pada 2:111 tanpa nama. Kemungkinan materi ini dipindahkan dari 2:111 ke 2:113 — perlu verifikasi ke cetakan ringkas dan ke kitab asbabun nuzul (D-11).
- **2:114 — riwayat-riwayat yang saling berbeda (semuanya DRAF).** Hamka: Nebukadnezar, Romawi (130 tahun setelah Isa), Qaramithah, tentara Salib — Hamka sendiri menyatakan sanadnya tidak kuat sebagai sabab (D-16). Al-Mishbah: riwayat Ibnu Abbas (musyrikin menghalangi masuk Mekah dan thawaf) — dinilai "cukup beralasan", tetapi tanpa sanad yang dikutip. Tahlili: pendapat 1 (umrah Zulhijah 6 H → Hudaibiyah) dan pendapat 2 (Titus 70 M). Ringkas: kafir Mekah melarang Nabi salat di Masjidilharam. Jalalayn (sekunder): Romawi ATAU musyrikin Hudaibiyah. Lima perumusan pelaku/sabab yang berbeda untuk satu ayat — jangan tampilkan satu pun sebagai sabab tervalidasi.
- **2:115 — tiga riwayat yang berbeda (semuanya DRAF).** (a) Jabir (tahlili): pasukan dalam peperangan, malam gelap, sebagian salat ke utara, sebagian ke selatan, garis di tanah, pagi hari ternyata bukan arah kiblat; Nabi diam lalu turun ayat ini. (b) Amir bin Rabi'ah (Hamka, via Abd bin Humaid, Ibnu Majah, Ibnu Jarir, Tirmidzi): peristiwa yang sama (malam gelap, salat di atas batu, pagi hari ternyata salah arah); Tirmidzi menilai hadis ini dha'if; riwayat ini seakan-akan menunjukkan ayat 115 turun sesudah 2:144/149/150 — urutan turun bermasalah (D-13). (c) Ibnu Umar dan Jabir (Hamka, via Muslim, Tirmidzi, an-Nasa'i, Bukhari): Nabi salat sunnat di atas kendaraan ke mana saja tunggangannya menghadap; untuk salat maktubat beliau turun dan menghadap kiblat. Jalalayn (sekunder): Yahudi mengecam penggantian kiblat atau salat sunah di atas kendaraan. Keempat perumusan ini tidak dapat disatukan tanpa verifikasi sanad.

## §6 — Qiraat dan rasm

Seluruh bagian ini DRAF (D-44). **Tidak ada lokus qiraat yang diidentifikasi dari sumber primer sesi ini** (V-27). Tidak ada tabel varian qiraat yang disusun dari ingatan atau agregator.

### §6.1 — Rasm Utsmani vs imla'i

Teks Arab yang dipakai adalah rasm Utsmani Tanzil v1.1 (riwayat Hafs 'an 'Asim), diverifikasi programatis per ayat (lihat §3.6). Catatan yang masih DRAF: (a) rasm Utsmani vs imla'i belum diputuskan sebagai standar tampilan; (b) dua spasi ganda pada Bimas 2:113 (D-26) belum jelas apakah artefak platform atau ciri cetakan; (c) anomali "ەۗ" (U+06D5 + ۗ) pada Bimas 2:114 (D-25) belum dijelaskan — diduga artefak encoding.

### §6.2 — Variasi qiraat yang mungkin perlu diperiksa pada rentang ini (DRAF, belum diperiksa)

- 2:111: *yahūd* vs *yahūdī* (bentuk jamak vs bentuk nisbah) — belum diperiksa.
- 2:113: *tathlū* vs *yathlū* — belum diperiksa.
- 2:114: *khaziyyah* vs *khaziyyun* — belum diperiksa.
- 2:115: *wāsī'* vs *wāsī'un* — belum diperiksa.
- Lokus-lokus lain yang relevan (mis. *mālik* vs *mālik* pada 1:4, di luar rentang ini) tidak dibahas di sini.

### §6.3 — Catatan waqf (dari §3.8)

Selisih waqf Tanzil vs Bimas: 4/5 ayat berbeda (hanya 2:111 sama). Selisih ini dicatat sebagai data, bukan sebagai varian qiraat — keduanya sama-sama riwayat Hafs, perbedaannya pada sistem tanda waqf, bukan pada bacaan.

## §7 — Daftar DRAF gabungan

50 butir. Status akhir: **50 DRAF, 0 TERVALIDASI** pada daftar ini (beberapa butir lintas-dossier TERTUTUP, dicatat pada §9).

| # | Butir | Sumber | Status |
|---|-------|--------|--------|
| D-01 | Atribusi terjemahan Indonesia 2019 (Bimas) vs redaksi ketiga (resource 33) — perlu pengecekan langsung ke situs resmi Kemenag | T-01 | DRAF |
| D-02 | Isi catatan kaki Kemenag 2019 no. 35 (2:111) — nomor dan lokus terverifikasi dari Bimas langsung, isi dari payload RSC (bacaan langsung, bukan cermin) | T-02 | DRAF |
| D-03 | Isi catatan kaki Kemenag 2019 no. 36 (2:115) — nomor dan lokus terverifikasi dari Bimas langsung, isi dari payload RSC (bacaan langsung, bukan cermin) | T-03 | DRAF |
| D-04 | Ejaan "Maha Luas" (dua kata) pada 2:115 vs "Mahaluas" (satu kata) pada resource 33 — varian diagnostik baru | T-04 | DRAF |
| D-05 | Nomor halaman Hamka (pemindaian archive.org `tafsir-al-azhar-01`, 710 hlm.; uraian 2:111–113 hlm. 269, mulai hlm. 268–271; 2:114 hlm. 271–276; 2:115 hlm. 277–279) — perlu verifikasi ke cetakan | T-05 | DRAF |
| D-06 | Nomor halaman Al-Mishbah (hlm. cetak ±295–303; pemetaan halaman cetak = halaman PDF − 15, diverifikasi 4 penanda tercetak) — perlu verifikasi ke cetakan | T-06 | DRAF |
| D-07 | Tafsir tahlili Kemenag dari muslimkita.id, disilang-cek niadi — belum diverifikasi langsung ke quran.kemenag.go.id | T-07 | DRAF |
| D-08 | Tafsir ringkas Kemenag dari niadi, disilang-cek litequran — perlu verifikasi ke cetakan *Tafsir Ringkas/Wajiz* | T-08 | DRAF |
| D-09 | Pola ringkas vs Al-Mishbah pada 2:111–115 (campuran, lebih jauh dari Al-Mishbah daripada 2:106–110) — perlu konfirmasi ke cetakan ringkas sebelum dijadikan kesimpulan final | T-09 | DRAF |
| D-10 | Hipotesis Ibn Kathir sebagai sumber rumusan ringkas 2:112 ("mengikuti apa yang dibawa oleh Rasulullah") — perlu verifikasi ke *Tafsir Ibnu Katsir* | T-10 | DRAF |
| D-11 | Adegan debat Rafi bin Harmalah vs Nasrani Najran pada 2:113 (hanya pada ringkas) — ejaan nama DRAF; kemungkinan materi dipindahkan dari 2:111; perlu verifikasi ke cetakan ringkas dan kitab asbabun nuzul | T-11 | DRAF |
| D-12 | Identifikasi pelaku ringkas 2:114 ("kafir Mekah melarang Nabi salat di Masjidilharam") — rumusan ketiga yang tidak sama dengan Al-Mishbah maupun tahlili | T-12 | DRAF |
| D-13 | Asbab 2:115: riwayat Amir bin Rabi'ah (Tirmidzi: dha'if) seakan-akan menunjukkan ayat 115 turun sesudah 2:144/149/150 — urutan turun bermasalah | T-13 | DRAF |
| D-14 | Khilafiyah nasikh-mansukh 2:115 (mansukh oleh 2:144/149/150 vs tidak mansukh) — Hamka menyimpulkan tidak mansukh; perlu keputusan anotator | T-14 | DRAF |
| D-15 | Ganjaran salat 100.000 (Masjidil Haram) vs 10.000 (Madinah) vs 1.000 (al-Aqsha) vs 1 (tempat lain) — angka-angka ini perlu verifikasi hadis | T-15 | DRAF |
| D-16 | Riwayat sabab Hamka 2:114 (Nebukadnezar; Romawi 130 tahun setelah Isa; Qaramithah; tentara Salib) — Hamka sendiri menyatakan sanadnya tidak kuat sebagai sabab | T-16 | DRAF |
| D-17 | Klaim historis Hamka 2:114 (Abu Bakar/Usamah/Khalid; Umar di Gereja Qiyamah; al-Fatih 1453; Prancis 1830; Aurangzeb; Akbar) — perlu verifikasi sumber primer sejarah | T-17 | DRAF |
| D-18 | Penilaian tahlili 2:114 (Titus 70 M sebagai "tindakan khusus" vs umrah 6 H) — perlu verifikasi ke cetakan tahlili | T-18 | DRAF |
| D-19 | OCR PDF Al-Mishbah dan pemindaian Hamka mengandung huruf garbled — ringkasan hanya memakai bagian yang terbaca jelas; bagian yang garbled belum terbaca | T-19 | DRAF |
| D-20 | Pemakaian "wajah" pada 2:112 (wajah manusia) vs 2:115 ("wajah Allah") — jangan disamakan | T-20 | DRAF |
| D-21 | Rukuk 14 = 2:104–112 berakhir di 2:112; rukuk 15 mulai 2:113 — terkonfirmasi tiga saksi (lihat §3.10) | F-01 | DRAF |
| D-22 | Halaman Mushaf Madinah: 2:111–112 hlm. 17; 2:113 membuka hlm. 18 — terkonfirmasi tiga saksi digital (lihat §3.8) | F-02 | DRAF |
| D-23 | Rub' berikutnya dibuka di 2:124 — perlu verifikasi tiga saksi pada dossier 2:116–120 | F-03 | DRAF |
| D-24 | Selisih waqf Tanzil vs Bimas 4/5 ayat (hanya 2:111 sama) — data, bukan varian qiraat | F-04 | DRAF |
| D-25 | Anomali "ەۗ" (U+06D5 + ۗ) pada Arab Bimas 2:114 — diduga artefak encoding | F-05 | DRAF |
| D-26 | Dua spasi ganda pada Bimas 2:113 — belum jelas apakah artefak platform atau ciri cetakan | F-06 | DRAF |
| D-27 | Catatan kaki Kemenag 2019 no. 1–3 — belum ditemukan lokusnya; penomoran dimulai dari no. 4? | F-07 | DRAF |
| D-28 | Penomoran catatan kaki 31→32→33→34→35 (2:111)→36 (2:115) — nomor dan lokus terverifikasi dari Bimas langsung; isi no. 35 dan 36 DRAF (D-02, D-03) | F-08 | DRAF |
| D-29 | Sisipan kurung pada terjemahan 2019 — perlu keputusan anotator apakah dipertahankan sebagai bagian terjemahan atau dipisahkan | F-09 | DRAF |
| D-30 | Angka tombol footnote pada Bimas — belum diverifikasi apakah sama dengan nomor catatan kaki cetakan | F-10 | DRAF |
| D-31 | Transliterasi SKB 1987 — perlu audit menyeluruh terhadap kolom Latin Bimas (kesalahan transliterasi ditemukan pada dossier 2:71–75 dan 2:86–90) | F-11 | DRAF |
| D-32 | Ejaan Saheeh International — perlu audit terhadap edisi yang dipakai | F-12 | DRAF |
| D-33 | Tatweel pada Quran.com — distribusi tidak merata antar rentang; jangan digeneralisasi | F-13 | DRAF |
| D-34 | AlQuranCloud edisi `quran-uthmani` BUKAN salinan setia — jangan dipakai sebagai sumber teks Arab | F-14 | DRAF |
| D-35 | Bayna.co 404 pada rentang ini — belum terverifikasi; perlu pengecekan ulang | F-15 | DRAF |
| D-36 | Quran.com API resource 33 adalah redaksi ketiga, bukan Bimas 2019 dan bukan redaksi lama — jangan dipakai sebagai saksi terjemahan 2019 | F-16 | DRAF |
| D-37 | Cakupan morfologi QAC — tim validasi membuka 108/108 lokus morfologi, 0 gagal (cakupan terbaik sejauh ini); throttle QAC masih perlu dipantau | F-17 | DRAF |
| D-38 | Klasifikasi zarf diputuskan per lokus berdasarkan halaman morfologi QAC, bukan label T saja — konvensi ini perlu ditegaskan di standar korpus | F-18 | DRAF |
| D-39 | *Al-jannah* (2:111:9) diklasifikasikan sebagai nama diri (bukan berkonten) — konvensi koordinator; tim validasi mencatat varian (nama diri vs berkonten) | F-19 | DRAF |
| D-40 | Asimetri *al-yahūd* (nama diri) vs *naṣārā* (nama diri) — keduanya nama diri; asimetri dengan *al-jannah* perlu keputusan anotator | F-20 | DRAF |
| D-41 | Akar kh-z-y naik DRAF → TERVALIDASI (2:114:25); lokus 2:85:35 tetap DRAF tingkat token | V-01 | DRAF |
| D-42 | Hitungan lema 46 vs 47/48 — selisih konvensi nama kelompok (*al-jannah*, *hūdan*, *naṣārā*) sebagai nama diri vs berkonten | V-02 | DRAF |
| D-43 | Akar b-r-h-n kuadriliteral — perlu keputusan anotator apakah kuadriliteral dihitung sebagai satu akar atau dua | V-03 | DRAF |
| D-44 | Qiraat seluruhnya DRAF — tidak ada lokus qiraat yang diidentifikasi dari sumber primer sesi ini | V-04 | DRAF |
| D-45 | Asbabun nuzul seluruhnya DRAF — tidak ada riwayat asbabun nuzul berantai yang tervalidasi pada sesi ini | V-05 | DRAF |
| D-46 | Catatan kaki Kemenag 2019 no. 12 pada 2:29 — nomor dan lokus TERKONFIRMASI dari Bimas langsung, isi DRAF; dossier 2:26–30 belum mencatatnya — perlu revisi dossier 2:26–30 | V-06 | DRAF |
| D-47 | Pemakaian resource 33 sebagai saksi 2019 pada dossier 2:26–30/2:31–35 — TERTUTUP (tidak ada perbaikan diperlukan) | V-07 | TERTUTUP |
| D-48 | Revisi klasifikasi zarf dossier 2:61–65 — klaim *ʿinda*/*fawqa* "tanpa akar" terbukti SALAH pada bukti halamannya sendiri; hitungan 69→71 berkonten, 47→45 fungsi — KONFLIK, menunggu keputusan manusia | V-08 | KONFLIK |
| D-49 | Akar sh-r-y di dossier 2:76–80 — naik DRAF → TERVALIDASI; dossier 2:76–80 sudah diperbarui sendiri — TERTUTUP | V-09 | TERTUTUP |
| D-50 | Konvensi nama kelompok (*al-jannah*, *hūdan*, *naṣārā*) sebagai nama diri vs berkonten — perlu keputusan anotator untuk konsistensi Juz 1 | V-10 | DRAF |

## §8 — Berkas kerja

- `workspace/goals/qur-an-corpus-lab/hidden_files/dossier-teks-terjemahan-qs-2-111-115.md` — teks Arab (Tanzil v1.1, diverifikasi programatis), terjemahan Kemenag 2019 (bacaan langsung Bimas), Inggris Saheeh International, transliterasi SKB 1987, hitungan token, verifikasi SHA per ayat, redaksi, mushaf/waqf/codepoint, paralelisme, rukuk/rub'.
- `workspace/goals/qur-an-corpus-lab/hidden_files/anotasi-al-baqarah-2-111-115.md` — anotasi kata per token (108 token), daftar akar (43 akar, 46 lema), klasifikasi berkonten/fungsi/nama diri, catatan morfologi (zarf per lokus, akar baru, naik status).
- `workspace/goals/qur-an-corpus-lab/hidden_files/tafsir-al-baqarah-2-111-115.md` — perbandingan tafsir Hamka / Al-Mishbah / Kemenag tahlili / Kemenag ringkas per ayat, pluralitas, asbabun nuzul, pola ringkas vs Al-Mishbah.
- `workspace/goals/qur-an-corpus-lab/hidden_files/validasi-al-baqarah-2-111-115.md` — validasi silang keempat tim: verifikasi token, akar, lema, klasifikasi, tafsir, DRAF; varian konvensi nama kelompok; cakupan morfologi 108/108 lokus QAC, 0 gagal.

## §9 — Rekonsiliasi

### §9.1 — Konvensi anotasi yang dipakai (keputusan koordinator)

Konvensi yang dipakai dalam dossier ini: 43 akar berbeda, 46 lema, 40 TERVALIDASI, 3 DRAF (a-l-h, s-m-w, ʾ-kh-r); komposisi 62 berkonten + 39 fungsi + 7 nama diri = 108; token berkonten 54 TERVALIDASI + 8 DRAF. Varian tim validasi (67+39+2; 46 akar, 47 lema; 43 TERVALIDASI, 3 DRAF) dicatat sebagai varian, bukan sebagai keputusan — selisihnya hanya konvensi nama kelompok (*al-jannah*, *hūdan*, *naṣārā*) sebagai nama diri vs berkonten (D-42, D-50). Keputusan akhir tentang konvensi ini diserahkan kepada anotator manusia.

### §9.2 — Isi catatan kaki dari payload RSC Bimas

Isi catatan kaki no. 35 (2:111) dan no. 36 (2:115) dikutip dalam dossier ini sebagai DRAF (D-02, D-03). Sumbernya adalah payload RSC laman Bimas — bacaan langsung, bukan cermin — tetapi isinya belum dicek ke cetakan Kemenag 2019. Nomor dan lokus kedua catatan kaki terverifikasi dari Bimas langsung.

### §9.3 — Konflik klasifikasi zarf dossier 2:61–65 (D-48)

Dossier 2:61–65 mengklaim *ʿinda* (2:62:17) dan *fawqa* (2:63:5) "LOC tanpa akar". Bukti halaman QAC sendiri menyatakan akar untuk keduanya (ʿ-n-d, f-w-q). Klaim itu SALAH. Bila direvisi, hitungan dossier 2:61–65 berubah 69→71 berkonten, 47→45 fungsi. Status: **KONFLIK — menunggu keputusan manusia**. Dossier 2:61–65 belum direvisi; jangan tampilkan hitungan lama sebagai benar tanpa catatan konflik ini.

### §9.4 — Catatan kaki no. 12 pada 2:29 (D-46)

Nomor dan lokus catatan kaki Kemenag 2019 no. 12 pada 2:29 kini TERKONFIRMASI dari Bimas langsung; isinya DRAF. Dossier 2:26–30 belum mencatatnya — perlu revisi dossier 2:26–30 untuk menambahkan catatan kaki no. 12.

### §9.5 — Draf pertama berkas kerja teks: gagal verifikasi, sudah diperbaiki

Draf pertama berkas kerja teks sempat gagal verifikasi syaddah/harakat (disalin dari sumber web) dan sudah diperbaiki programatis dari berkas Tanzil asli. Teks Arab dalam dossier ini (5/5 baris, 108/108 sel token) identik byte-per-byte dengan berkas Tanzil v1.1 — lihat §3.6.

### §9.6 — Rub' berikutnya

Rub' berikutnya dibuka di 2:124 — perlu verifikasi tiga saksi pada dossier 2:116–120 (D-23).

### §9.7 — Butir lintas-dossier yang TERTUTUP

- D-47: pemakaian resource 33 sebagai saksi 2019 pada dossier 2:26–30/2:31–35 — TERTUTUP, tidak ada perbaikan diperlukan.
- D-49: akar sh-r-y di dossier 2:76–80 — naik DRAF → TERVALIDASI; dossier 2:76–80 sudah diperbarui sendiri — TERTUTUP.
- Akar w-s-ʿ naik DRAF → TERVALIDASI (tim validasi membuka 108/108 lokus morfologi QAC, 0 gagal).
- Akar kh-z-y naik DRAF → TERVALIDASI (2:114:25); lokus 2:85:35 tetap DRAF tingkat token (D-41).
- Token 2:113:17, 2:115:11, 2:115:12 dinaikkan dari DRAF tingkat token menjadi TERVALIDASI atas saksi validasi.

---

*Dossier selesai. Kumulatif Juz 1 s.d. 2:115 = 2.022 token. Rentang berikutnya: QS 2:116–120.*
