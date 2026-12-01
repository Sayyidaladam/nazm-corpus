# Dossier QS 2:131–135 — Surah Al-Baqarah, Juz 1

**Prototipe Korpus Al-Qur'an — Lab Korpus Al-Qur'an berbahasa Indonesia.**
**Tanggal:** 2026-11-30 · **Status:** DRAF (menunggu validasi manusia; lihat §7).
**Berkas kerja tim:** `dossier-teks-terjemahan-qs-2-131-135.md`, `anotasi-al-baqarah-2-131-135.md`,
`tafsir-al-baqarah-2-131-135.md`, `validasi-al-baqarah-2-131-135.md` (folder yang sama).

## Ringkasan eksekutif

- **Token: 82** (2:131 = 9; 2:132 = 16; 2:133 = 27; 2:134 = 15; 2:135 = 15).
  QAC = Quran.com API v4 = Tanzil, selisih 0. Bayna.co 404 pada kelima ayat.
  **Kumulatif Juz 1 s.d. 2:135 = 2.374 token** (2.292 s.d. 2:130 + 82).
- **Akar: 26 berbeda, 29 lema; 25 TERVALIDASI, 1 DRAF** (a-l-h *Allāh* 1×).
  Tingkat token berkonten: **45 TERVALIDASI, 1 DRAF** (2:132:8). Komposisi:
  46 berkonten + 27 fungsi + 9 nama diri = 82. Lema *ilāh* (3×, 2:133:17,
  18, 23) dicatat **TERVALIDASI lema-spesifik** — putusan koordinator (§9.1)
  mengikuti konvensi lema-spesifik seri ini (cf. n-w-r: TERVALIDASI untuk
  *nūr*, DRAF untuk *nār*); bila manusia memutuskan DRAF ʾ-l-h mencakup
  seluruh lema berakar ʾ-l-h, token DRAF menjadi 4 (lihat D-209).
- **5 akar baru di Juz 1, semuanya TERVALIDASI:** w-ṣ-y, d-y-n, ḥ-ḍ-r,
  ʾ-b-w, ḥ-n-f. **Tidak ada akar naik status** sesi ini.
- **Teks Arab terverifikasi programatis dari berkas Tanzil v1.1** (SHA-256
  identik; 5/5 baris byte-per-byte — koordinator mengecek ulang sendiri
  terhadap berkas Tanzil); 14 syaddah, 0 tertukar; tatweel 4; tidak ada
  codepoint baru vs 2:1–130. **2:133 tanpa syaddah** — hanya 2:50 dan
  2:133 di 2:1–135. **2:134 IDENTIK dengan `text_uthmani` Quran.com** —
  kedua kalinya dalam seri ini setelah 2:128.
- **Rukuk 17 = 2:130–141** (tiga saksi); **halaman 20 = 2:127–134,
  halaman 21 dibuka 2:135, halaman 22 dibuka 2:142** — KOREKSI PREMIS
  (DIPUTUSKAN, D-193): halaman 21 dibuka 2:135, bukan 2:142 seperti
  diasumsikan penugasan dan dossier 2:126–130; rentang 2:136–140 berada
  di halaman 21, bukan 20. **Rub' ke-4 hizb 2 berlanjut s.d. 2:141; rub'
  baru (rub' ke-1 hizb 3, rub 9) dibuka 2:142.**
  **Waqf berbeda 5/5 ayat** — kedua kalinya berturut-turut berbeda penuh;
  Bimas memakai ۙ (lā) ×2 — pertama kalinya pada seri ini.
- **Catatan kaki Kemenag 2019: TIDAK ADA pada 2:131–135. No. 39 di 2:138
  — isi TERBACA dari payload Bimas langsung** (mengikuti koreksi no. 37
  dan no. 38); penomoran 37 (2:125) → 38 (2:129) → **39 (2:138)** → 40
  (2:143).
- **Tafsir: rentang kesebelas berturut-turut yang sepenuhnya seimbang**
  (Hamka, Al-Mishbah, tahlili, ringkas lengkap 5/5; tidak ada uraian
  kosong). **Pola ringkas KEMBALI PENUH: 5/5 TURUNAN DEKAT (SEBAGIAN)**
  — pertama sejak 2:81–105 yang kelima ayatnya dekat; pembalikan penuh
  dari rentang sebelumnya (1 dari 5 → 5 dari 5). Tetap DRAF sampai
  konfirmasi cetakan *Tafsir Ringkas/Wajiz*.
- **Pluralitas terpenting 2:132:** siapa Ya'qub — penerima wasiat Ibrahim
  (Hamka: cucu yang hadir menerima wasiat di saat wafat Ibrahim) atau
  pemberi wasiat tersendiri kepada anak-anaknya (Al-Mishbah, ringkas,
  tahlili) — disajikan berlabel, tidak diputuskan; i'rab *wa-Ya'qūb*
  tidak dibahas eksplisit oleh keempat tafsir.
- **2:134 IDENTIK byte-per-byte dengan 2:141** — pasangan ayat identik
  utuh kedua dalam 2:1–135 (setelah 2:47 = 2:122). Hamka satu-satunya
  tafsir yang mencatat pengulangan ini.
- **R33 2:135 KESALAHAN NEGASI** — "dia termasuk golongan orang yang
  mempersekutukan Tuhan" tanpa "tidak/bukan", membalik makna; 2019 benar:
  "dia tidak termasuk orang-orang musyrik" — pembeda diagnostik terkuat
  rentang ini. **Pra-2019 kini tersedia** (tim validasi mencapai
  AlQuranCloud; tim teks gagal total sesi ini) dan **peringatan D-138
  terverifikasi ulang secara konklusif**: endpoint tanpa edisi masih
  mengembalikan `quran-uthmani-quran-academy`.
- **Koreksi lintas-dossier (V-213, DIPUTUSKAN): lokus lama ṣ-ḥ-b
  (2:39:6, 2:81:9, 2:82:6) naik ke TERVALIDASI tingkat token** (buka-ulang
  15/15 lokus, semua HTTP 200); **batch 2:102–2:103: 10 lokus naik ke
  TERVALIDASI** (2:102:13, 14, 16, 18, 20, 29, 67; 2:103:3, 4, 5),
  2 tetap DRAF karena akar diperdebatkan (2:102:12 sh-ṭ-n, 2:102:15
  n-w-s) — menutup butir terbuka validasi 2:126–130 §11 dan M-11/M-12/
  M-13 dossier 2:101–105. Berkas lama tidak diubah; koreksi dicatat di
  sini (§9.7).
- **Ẓarf saksi 15, 16, dan 17:** *idh* (2:131:1, 2:133:4, 2:133:8),
  ketiganya tanpa akar → fungsi. D-48 (revisi ẓarf 2:61–65) tetap
  KONFLIK, tidak diubah.
- **Daftar DRAF gabungan: 47 butir, D-190 s.d. D-236** (§7).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Surah / ayat | Al-Baqarah (2), ayat 131–135 |
| Juz | 1 |
| Sifat surah | Madaniyah |
| Halaman Mushaf Madinah | 2:131–134 hlm. 20; 2:135 hlm. 21 (Quran.com + AlQuranCloud; DRAF sampai cek cetak); hlm. 20 = 2:127–134, hlm. 21 = 2:135–141, hlm. 22 dibuka 2:142 |
| Rukuk | 17 = 2:130–141 (tiga saksi); rukuk 18 mulai 2:142 |
| Rub' / hizb | Rub' ke-4 hizb 2 dibuka 2:124 (`rub_el_hizb_number` 8), berlanjut s.d. 2:141; rub' ke-1 hizb 3 (rub 9) dibuka 2:142 |
| Token (QAC) | 82 (9/16/27/15/15) |
| Teks Arab | Tanzil Uthmani v1.1, SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` |
| Terjemahan | Indonesia: Bimas Kemenag, atribusi Edisi Penyempurnaan 2019 (DRAF); Inggris: Saheeh International |
| Transliterasi | SKB 1987 (bacaan langsung Bimas, DRAF sampai cetakan) |
| Kumulatif Juz 1 | 2.374 token s.d. 2:135 |
| Tanggal | 2026-11-30 |

## §2 — Standar edisi

- **Teks Arab:** Tanzil Project, *Tanzil Quran Text (Uthmani, Version 1.1)*, CC BY 3.0.
  Berkas `hidden_files/tanzil/quran-uthmani-txt2.txt`, SHA-256 terverifikasi identik
  sesi ini oleh keempat tim dan koordinator. Tidak dinormalisasi; tatweel, dagger alif,
  alif waslah, dan tanda kecil dipertahankan apa adanya. Kolom Arab prototipe tetap
  Tanzil — jangan salin tatweel tambahan Quran.com (+8) atau ortografi Bimas yang
  disederhanakan.
- **Terjemahan Indonesia:** Bimas Islam Kemenag, atribusi *Edisi Penyempurnaan 2019*
  (LPMQ) — **DRAF** (D-190): laman Bimas dibaca langsung sesi ini (curl, HTTP 200,
  1.081.605 byte — ukuran sama persis dengan bacaan dossier 2:111–115, 2:116–120,
  2:121–125, dan 2:126–130), tetapi label edisi tidak tampak eksplisit pada laman (0 kemunculan
  "2019"/"Penyempurnaan"/"LPMQ"). Terjemahan, transliterasi, Arab Bimas, waqf Bimas,
  dan catatan kaki di dossier ini semuanya bacaan langsung Bimas — bukan cermin.
- **Terjemahan Inggris:** Saheeh International (Quran.com API v4, resource 20);
  ejaan "Saheeh" dan edisinya masih DRAF (D-198). Penanda catatan kaki Quran.com atas
  Saheeh ada pada 2:131 (×1), 2:133 (×1), dan 2:135 (×1) — bukan catatan kaki Kemenag.
- **Transliterasi:** SKB 1987, satu sistem; Latin di §3 adalah Latin Bimas persis
  dari laman (audit tim di §3; anomali dicatat D-202).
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
  lama. **Pra-2019 tersedia sesi ini** (tim validasi mencapai AlQuranCloud;
  tim teks gagal total) — perbandingan tiga redaksi di §3.8 lengkap.

## §3 — Teks per ayat

Teks Arab di bawah diekstrak programatis dari berkas Tanzil asli dan diverifikasi
byte-per-byte (SHA-256 berkas identik; 5/5 ayat exact — koordinator mengecek ulang
sendiri). Transliterasi dan terjemahan Indonesia adalah bacaan langsung Bimas
(SKB 1987; atribusi 2019 DRAF — D-190). Terjemahan Inggris Saheeh International
dari Quran.com API v4 (resource 20).

### §3.1 — QS 2:131 (9 token)

إِذْ قَالَ لَهُۥ رَبُّهُۥٓ أَسْلِمْ ۖ قَالَ أَسْلَمْتُ لِرَبِّ ٱلْعَٰلَمِينَ

**Transliterasi (Bimas):** *Iż qāla lahū rabbuhū aslim, qāla aslamtu lirabbil-‘ālamīn(a).*
Audit: *aslim* dan *aslamtu* (hamzah waslah tidak ditandai — bandingkan *ij‘al* pada
2:126 yang ditandai `‘`); *lirabbil-‘ālamīn(a)* (li + rabb + al-‘ālamīn tersambung penuh).

**Terjemahan 2019 (Bimas):** "(Ingatlah) ketika Tuhan berfirman kepadanya (Ibrahim),
“Berserahdirilah!” Dia menjawab, “Aku berserah diri kepada Tuhan seluruh alam.”"

**Saheeh International:** When his Lord said to him, "Submit," he said, "I have submitted
[in Islām]¹ to the Lord of the worlds." (¹ penanda catatan kaki Quran.com atas Saheeh,
bukan catatan kaki Kemenag.)

### §3.2 — QS 2:132 (16 token)

وَوَصَّىٰ بِهَآ إِبْرَٰهِـۧمُ بَنِيهِ وَيَعْقُوبُ يَٰبَنِىَّ إِنَّ ٱللَّهَ ٱصْطَفَىٰ لَكُمُ ٱلدِّينَ فَلَا تَمُوتُنَّ إِلَّا وَأَنتُم مُّسْلِمُونَ

**Transliterasi (Bimas):** *Wa waṣṣā bihā ibrāhīmu banīhi wa ya‘qūb(u), yā baniyya
innallāhaṣṭafā lakumud-dīna falā tamūtunna illā wa antum muslimūn(a).*
Audit: *yā baniyya* (terpisah); *innallāhaṣṭafā* (inna + Allāh + iṣṭafā tersambung penuh);
*lakumud-dīna*; *falā tamūtunna* (tersambung).

**Terjemahan 2019 (Bimas):** "Ibrahim mewasiatkan (ucapan) itu kepada anak-anaknya dan
demikian pula Ya‘qub, “Wahai anak-anakku, sesungguhnya Allah telah memilih agama ini
untukmu. Janganlah kamu mati kecuali dalam keadaan muslim.”"

**Saheeh International:** And Abraham instructed his sons [to do the same] and [so did]
Jacob, [saying], "O my sons, indeed Allāh has chosen for you this religion, so do not die
except while you are Muslims."

### §3.3 — QS 2:133 (27 token)

أَمْ كُنتُمْ شُهَدَآءَ إِذْ حَضَرَ يَعْقُوبَ ٱلْمَوْتُ إِذْ قَالَ لِبَنِيهِ مَا تَعْبُدُونَ مِنۢ بَعْدِى قَالُوا۟ نَعْبُدُ إِلَٰهَكَ وَإِلَٰهَ ءَابَآئِكَ إِبْرَٰهِـۧمَ وَإِسْمَٰعِيلَ وَإِسْحَٰقَ إِلَٰهًا وَٰحِدًا وَنَحْنُ لَهُۥ مُسْلِمُونَ

**Transliterasi (Bimas):** *Am kuntum syuhadā'a iż ḥaḍara ya‘qūbal-maut(u), iż qāla
libanīhi mā ta‘budūna mim ba‘dī, qālū na‘budu ilāhaka wa ilāha ābā'ika ibrāhīma wa
ismā‘īla wa isḥāqa ilāhaw wāḥidā(n), wa naḥnu lahū muslimūn(a).*
Audit: *syuhadā'a* (hamzah ditulis `'` — apostrof lurus dari entitas HTML `&#x27;`);
*ya‘qūbal-maut(u)*; *libanīhi*; *mim ba‘dī* (nūn + bā' → *mim*); *ilāhaw wāḥidā(n)*
(tanwin + wāw → *-aw*).

**Terjemahan 2019 (Bimas):** "Apakah kamu (hadir) menjadi saksi menjelang kematian
Ya‘qub ketika dia berkata kepada anak-anaknya, “Apa yang kamu sembah sepeninggalku?”
Mereka menjawab, “Kami akan menyembah Tuhanmu dan Tuhan nenek moyangmu: Ibrahim,
Ismail, dan Ishaq, (yaitu) Tuhan Yang Maha Esa dan (hanya) kepada-Nya kami berserah diri.”"

**Saheeh International:** Or were you witnesses when death approached Jacob, when he said
to his sons, "What will you worship after me?" They said, "We will worship your God and
the God of your fathers, Abraham and Ishmael and Isaac - one God.¹ And we are Muslims
[in submission] to Him." (¹ penanda catatan kaki Quran.com atas Saheeh.)

### §3.4 — QS 2:134 (15 token)

تِلْكَ أُمَّةٌ قَدْ خَلَتْ ۖ لَهَا مَا كَسَبَتْ وَلَكُم مَّا كَسَبْتُمْ ۖ وَلَا تُسْـَٔلُونَ عَمَّا كَانُوا۟ يَعْمَلُونَ

**Transliterasi (Bimas):** *Tilka ummatun qad khalat, lahā mā kasabat wa lakum mā kasabtum,
wa lā tus'alūna ‘ammā kānū ya‘malūn(a).*
Audit: *tus'alūna* (hamzah ditulis `'`); *‘ammā* (‘an + mā tersambung, nūn + mīm → *‘ammā*).

**Terjemahan 2019 (Bimas):** "Itulah umat yang telah lalu. Baginya apa yang telah mereka
usahakan dan bagimu apa yang telah kamu usahakan. Kamu tidak akan diminta
pertanggungjawaban tentang apa yang telah mereka kerjakan."

**Saheeh International:** That was a nation which has passed on. It will have
[the consequence of] what it earned, and you will have what you have earned. And you will
not be asked about what they used to do.

### §3.5 — QS 2:135 (15 token)

وَقَالُوا۟ كُونُوا۟ هُودًا أَوْ نَصَٰرَىٰ تَهْتَدُوا۟ ۗ قُلْ بَلْ مِلَّةَ إِبْرَٰهِـۧمَ حَنِيفًا ۖ وَمَا كَانَ مِنَ ٱلْمُشْرِكِينَ

**Transliterasi (Bimas):** *Wa qālū kūnū hūdan au naṣārā tahtadū, qul bal millata ibrāhīma
ḥanīfā(n), wa mā kāna minal-musyrikīn(a).*
Audit: *au naṣārā* (aw + naṣārā: wāw + nūn → *au*); *minal-musyrikīn(a)* (min +
al-musyrikīn tersambung).

**Terjemahan 2019 (Bimas):** "Mereka berkata, “Jadilah kamu (penganut) Yahudi atau Nasrani,
niscaya kamu mendapat petunjuk.” Katakanlah, “(Tidak.) Akan tetapi, (kami mengikuti)
agama Ibrahim yang lurus dan dia tidak termasuk orang-orang musyrik.”"

**Saheeh International:** They say, "Be Jews or Christians [so] you will be guided." Say,
"Rather, [we follow] the religion of Abraham, inclining toward truth, and he was not of
the polytheists."¹ (¹ penanda catatan kaki Quran.com atas Saheeh.)

### §3.6 — Verifikasi teks Arab dan hitungan token

| Ayat | Panjang (karakter) | Tanpa spasi | Byte UTF-8 | SHA-256 teks ayat (penuh) |
|---|---|---|---|---|
| 2:131 | 76 | 67 | 143 | `3c449ecf7ddae231d0738e92c7180350596ffdd5b7a88eb8d8c0a7bb0d5ce994` |
| 2:132 | 147 | 132 | 279 | `9e90b3e5e044b506a015af971f4ac1de3db05b94d0fb3a240baaf727754d6e74` |
| 2:133 | 241 | 215 | 456 | `2b74b8ec492bd7cd651fa68a505f309dad715153032c071f78dd5c16983601f8` |
| 2:134 | 120 | 104 | 224 | `2f4846f4a06836744d14530d11dbbec9dc564647d18b90ff81fda26be5ce6ac5` |
| 2:135 | 130 | 114 | 244 | `853fe8d3cf7e9e9df662e809c061f9195b73f47958ad62a5789848ab4b2fddfd` |

- **SHA-256 berkas Tanzil:** `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`
  (identik dengan nilai yang dikunci; diverifikasi keempat tim dan koordinator).
- **5/5 ayat exact byte-per-byte** — koordinator mengecek ulang sendiri baris Arab di
  berkas tim teks dan tim validasi terhadap berkas Tanzil: 5/5 MATCH.
- **14 syaddah** (2:131 ×2, 2:132 ×8, 2:133 ×0, 2:134 ×3, 2:135 ×1), semuanya berpola
  kanonik (huruf + syaddah + harakat), **0 pola tertukar**. 2:133 (×0) adalah ayat kedua
  dalam 2:1–135 yang tanpa syaddah sama sekali — satu-satunya yang lain adalah 2:50.
  2:133 (241 karakter, 27 token) ayat terpanjang rentang ini; 2:131 (76 karakter, 9 token)
  terpendek.
- **Hitungan token (QAC = Quran.com `words`, selisih 0):**

| Ayat | QAC | Quran.com (kata saja) | Quran.com (termasuk `end`) | Token spasi mentah Tanzil | Selisih QAC vs Quran.com |
|---|---|---|---|---|---|
| 2:131 | 9 | 9 | 10 | 10 | 0 |
| 2:132 | 16 | 16 | 17 | 16 | 0 |
| 2:133 | 27 | 27 | 28 | 27 | 0 |
| 2:134 | 15 | 15 | 16 | 17 | 0 |
| 2:135 | 15 | 15 | 16 | 17 | 0 |
| **Total** | **82** | **82** | **87** | **87** | **0** |

Selisih token spasi mentah vs QAC sepenuhnya dijelaskan tanda waqf yang berdiri sebagai
token spasi tersendiri (5 tanda): 2:131: 10 − 1 (ۖ) = 9; 2:132: 16 − 0 = 16;
2:133: 27 − 0 = 27; 2:134: 17 − 2 (ۖ ×2) = 15; 2:135: 17 − 2 (ۗ + ۖ) = 15.
Tidak ada perbedaan segmentasi kata antara QAC dan Quran.com di rentang ini.
**Kumulatif Juz 1 s.d. 2:135 = 2.292 + 82 = 2.374 token.**
- **Bayna.co 404** pada kelima ayat (dicek satu per satu; pola 404 berlaku sejak 2:71).
  Bukan saksi token; hitungan bersandar pada QAC (HTTP 200, 49/49 halaman morfologi
  berisi — 0 lokus gagal sesi ini) + Quran.com.
- **Catatan perbaikan draf:** draf awal tim teks menyalin Arab dari tampilan dan 4 dari
  5 baris mengandung pertukaran urutan syaddah/harakat (modus kegagalan yang sama
  seperti dossier-dossier sebelumnya). Semua baris Arab sudah diganti programatis
  dari berkas Tanzil/Bimas dan diverifikasi ulang (§2 berkas tim teks cocok SHA Tanzil
  5/5; koordinator mengecek ulang 5/5 MATCH).

### §3.7 — Catatan kaki Kemenag 2019

- **Tidak ada catatan kaki pada 2:131–135.** Tidak ada tombol catatan kaki pada paragraf
  terjemahan kelima ayat. Pencarian seluruh tombol catatan kaki laman: no. 4 s.d. 82
  (79 tombol — sama seperti dossier sebelumnya).
- **Catatan kaki no. 39 ada di 2:138 (di luar rentang ini).** Tombol
  (`<button class="bi-footnote-ref" title="Catatan Kaki #39">39</button>`) tampak pada
  paragraf terjemahan 2:138. **Isi no. 39 ADA DI PAYLOAD BIMAS LANGSUNG** — daftar
  `footnotes` pada payload laman Bimas yang sama (79 entri, no. 4–82) memuat teks no. 39
  — mengikuti koreksi yang sama seperti no. 37 (dossier 2:121–125) dan no. 38
  (dossier 2:126–130). Teks isi, **DRAF sampai validasi manusia/cetakan** (belum
  disilang-cek ke litequran atau cetakan):
  > "Sibgah Allah berarti ‘celupan Allah Swt.’. Maksudnya adalah iman kepada Allah
  > Swt. yang tidak disertai dengan kemusyrikan. Istilah itu digunakan karena iman
  > menyatu dalam hati seperti menyatunya warna pada bahan yang dicelupkan dan
  > pengaruh celupan itu tampak pada pakaian sebagaimana pengaruh iman tampak pada
  > diri seorang mukmin."
- **Penomoran terkonfirmasi berurutan:** no. 37 (2:125) → no. 38 (2:129) →
  **tidak ada catatan kaki di 2:130–137** → **no. 39 (2:138)** → no. 40 (2:143).
  Jeda 2:129 → 2:138 (9 ayat).

### §3.8 — Perbandingan redaksi: 2019 vs Quran.com resource 33 vs pra-2019

Resource 33 (Quran.com API v4, "Indonesian Ministry of Religious Affairs") diperlakukan
sebagai **redaksi ketiga**, bukan saksi 2019 dan bukan redaksi lama. Teks R33 diambil
langsung dari API pada 2026-11-30. **Pra-2019 tersedia sesi ini** — tim validasi
mencapai AlQuranCloud (`id.indonesian`, HTTP 200); tim teks gagal total sesi ini
(curl balasan kosong, HTTP 000, 4×) sehingga berkas tim teks hanya membandingkan
2019 vs R33; perbandingan tiga redaksi di bawah melengkapi kekurangan itu (V-192).
Tidak ada artefak soft hyphen U+00AD pada R33 rentang ini (0/5 ayat).

**2:131**
- Pra-2019: "Ketika Tuhannya berfirman kepadanya: "Tunduk patuhlah!" Ibrahim menjawab:
  "Aku tunduk patuh kepada Tuhan semesta alam"."
- R33: "(Ingatlah) ketika Tuhan berfirman kepadanya (Ibrahim), "Berserah dirilah!" Dia
  menjawab, "Aku berserah diri kepada Tuhan seluruh alam.""
- 2019 (Bimas): "(Ingatlah) ketika Tuhan berfirman kepadanya (Ibrahim), "Berserahdirilah!"
  Dia menjawab, "Aku berserah diri kepada Tuhan seluruh alam.""
- Beda: "Berserah dirilah!" (R33) → **"Berserahdirilah!"** (2019, tersambung);
  pra-2019 memakai "Tunduk patuhlah!" / "Tuhan semesta alam".

**2:132**
- Pra-2019: "Dan Ibrahim telah mewasiatkan ucapan itu kepada anak-anaknya, demikian pula
  Ya'qub. (Ibrahim berkata): "Hai anak-anakku! Sesungguhnya Allah telah memilih agama ini
  bagimu, maka janganlah kamu mati kecuali dalam memeluk agama Islam"."
- R33: "Dan Ibrahim mewasiatkan (ucapan) itu kepada anak-anaknya, demikian pula Yakub.
  "Wahai anak-anakku! Sesungguhnya Allah telah memilih agama ini untukmu, maka janganlah
  kamu mati kecuali dalam keadaan muslim.""
- 2019 (Bimas): "Ibrahim mewasiatkan (ucapan) itu kepada anak-anaknya dan demikian pula
  Ya‘qub, "Wahai anak-anakku, sesungguhnya Allah telah memilih agama ini untukmu.
  Janganlah kamu mati kecuali dalam keadaan muslim.""
- Beda: "Dan Ibrahim…" → **"Ibrahim…"** ("Dan" awal dihapus); "demikian pula Yakub." →
  **"dan demikian pula Ya‘qub,"**; **"Yakub" → "Ya‘qub"** (dengan 'ain); "untukmu, maka
  janganlah kamu mati…" → **"untukmu. Janganlah kamu mati…"** ("maka" dihapus, kalimat
  dipisah). Catatan: unsur "(Ibrahim berkata)" pada pra-2019 muncul pula pada
  muslimkita.id (F-197) — lihat D-200.

**2:133**
- Pra-2019: "Adakah kamu hadir ketika Ya'qub kedatangan (tanda-tanda) maut, ketika ia
  berkata kepada anak-anaknya: "Apa yang kamu sembah sepeninggalku?" Mereka menjawab:
  "Kami akan menyembah Tuhanmu dan Tuhan nenek moyangmu, Ibrahim, Ismail dan Ishaq,
  (yaitu) Tuhan Yang Maha Esa dan kami hanya tunduk patuh kepada-Nya"."
- R33: "Apakah kamu menjadi saksi saat maut akan menjemput Yakub, ketika dia berkata kepada
  anak-anaknya, "Apa yang kamu sembah sepeninggalku?" Mereka menjawab, "Kami akan
  menyembah Tuhanmu dan Tuhan nenek moyangmu yaitu Ibrahim, Ismail dan Ishak, (yaitu)
  Tuhan Yang Mahaesa dan kami (hanya) berserah diri kepada-Nya.""
- 2019 (Bimas): "Apakah kamu (hadir) menjadi saksi menjelang kematian Ya‘qub ketika dia
  berkata kepada anak-anaknya, "Apa yang kamu sembah sepeninggalku?" Mereka menjawab,
  "Kami akan menyembah Tuhanmu dan Tuhan nenek moyangmu: Ibrahim, Ismail, dan Ishaq,
  (yaitu) Tuhan Yang Maha Esa dan (hanya) kepada-Nya kami berserah diri.""
- Beda: "Apakah kamu menjadi saksi" → **"Apakah kamu (hadir) menjadi saksi"**; "saat
  maut akan menjemput Yakub" → **"menjelang kematian Ya‘qub"**; "Tuhan nenek moyangmu
  yaitu Ibrahim, Ismail dan Ishak" → **"Tuhan nenek moyangmu: Ibrahim, Ismail, dan
  Ishaq"** (titik dua, koma Oxford, "Ishaq" bukan "Ishak"); "Tuhan Yang Mahaesa" →
  **"Tuhan Yang Maha Esa"**; "dan kami (hanya) berserah diri kepada-Nya" → **"dan
  (hanya) kepada-Nya kami berserah diri"** (urutan dibalik).
- Catatan: pra-2019 "Adakah kamu hadir ketika Ya'qub kedatangan (tanda-tanda) maut" —
  rumusan yang sama dipakai Al-Mishbah sebagai pembuka uraian 2:133.

**2:134**
- Pra-2019: "Itu adalah umat yang lalu; baginya apa yang telah diusahakannya dan bagimu
  apa yang sudah kamu usahakan, dan kamu tidak akan diminta pertanggungan jawab tentang
  apa yang telah mereka kerjakan."
- R33: "Itulah umat yang telah lalu. Baginya apa yang telah mereka usahakan dan bagimu apa
  yang telah kamu usahakan. Dan kamu tidak akan diminta (pertanggungjawaban) tentang apa
  yang dahulu mereka kerjakan."
- 2019 (Bimas): "Itulah umat yang telah lalu. Baginya apa yang telah mereka usahakan dan
  bagimu apa yang telah kamu usahakan. Kamu tidak akan diminta pertanggungjawaban tentang
  apa yang telah mereka kerjakan."
- Beda: "Dan kamu tidak akan diminta (pertanggungjawaban) tentang apa yang dahulu mereka
  kerjakan." → **"Kamu tidak akan diminta pertanggungjawaban tentang apa yang telah
  mereka kerjakan."** ("Dan" awal dihapus; "(pertanggungjawaban)" kehilangan kurung;
  "dahulu" → "telah"). Dua kalimat pertama **identik** antara 2019 dan R33 — seluruh
  beda terkonsentrasi pada kalimat ketiga.

**2:135**
- Pra-2019: "Dan mereka berkata: "Hendaklah kamu menjadi penganut agama Yahudi atau
  Nasrani, niscaya kamu mendapat petunjuk". Katakanlah: "Tidak, melainkan (kami
  mengikuti) agama Ibrahim yang lurus. Dan bukanlah dia (Ibrahim) dari golongan orang
  musyrik"."
- R33: "Dan mereka berkata, "Jadilah kamu (penganut) Yahudi atau Nasrani, niscaya kamu
  mendapat petunjuk." Katakanlah, "(Tidak!) Tetapi (kami mengikuti) agama Ibrahim yang
  lurus dan dia termasuk golongan orang yang mempersekutukan Tuhan.""
- 2019 (Bimas): "Mereka berkata, "Jadilah kamu (penganut) Yahudi atau Nasrani, niscaya
  kamu mendapat petunjuk." Katakanlah, "(Tidak.) Akan tetapi, (kami mengikuti) agama
  Ibrahim yang lurus dan dia tidak termasuk orang-orang musyrik.""
- Beda: "Dan mereka berkata" → **"Mereka berkata"** ("Dan" awal dihapus); "(Tidak!)
  Tetapi" → **"(Tidak.) Akan tetapi,"**; **"dan dia termasuk golongan orang yang
  mempersekutukan Tuhan" → "dan dia tidak termasuk orang-orang musyrik"**.
- **Catatan diagnostik (D-200): R33 2:135 KESALAHAN NEGASI — pembeda diagnostik terkuat
  rentang ini.** R33 menghilangkan negasi sehingga Ibrahim justru disebut termasuk
  golongan musyrik — membalik makna ayat. Pra-2019 mengandung negasi ("Dan bukanlah
  dia (Ibrahim) dari golongan orang musyrik"), jadi kesalahan negasi adalah ciri R33
  (dan muslimkita.id — lihat D-200), bukan ciri redaksi lama.

### §3.9 — Halaman mushaf, tanda waqf, dan codepoint khusus

**Halaman Mushaf Madinah (DRAF sampai cek cetak — D-193):**

| Ayat | Quran.com `page_number` | AlQuranCloud `page` | Keterangan |
|---|---|---|---|
| 2:131 | 20 | 20 | Halaman 20 berlanjut |
| 2:132 | 20 | 20 | — |
| 2:133 | 20 | 20 | — |
| 2:134 | 20 | 20 | **Halaman 20 berakhir pada 2:134** |
| 2:135 | 21 | 21 | **Halaman 21 dibuka 2:135** |

**KOREKSI PREMIS (D-193, DIPUTUSKAN): halaman 21 dibuka 2:135, bukan 2:142.**
Dua saksi API sepakat (Quran.com: `by_page/21` = 2:135–141, 7 ayat; 2:142 hlm. 22;
AlQuranCloud sama), diperkuat 8 saksi web independen (IslamTamil "Madinah Mushaf page
21" dibuka 2:135; surahbaqarah.org; quranpilot.com; the-ummah.com; enquran.com;
alketab.org; quranenc.com; legacy.quran.com [02:135-141]).
**Halaman 20 = 2:127–134; halaman 21 = 2:135–141; halaman 22 dibuka 2:142.**
Rentang 2:136–140 berada di halaman 21, bukan 20 — premis penugasan berikutnya wajib
diperbaiki.

**Tanda waqf — Tanzil (Madinah) vs Bimas (Mushaf Standar Indonesia, baca langsung):**

Arab Bimas (baca langsung — saksi ortografi kedua, **bukan teks Utsmani Tanzil, tidak
boleh disalin ke kolom Arab**):

- **2:131 Bimas:** اِذْ قَالَ لَهٗ رَبُّهٗٓ اَسْلِمْۙ  قَالَ اَسْلَمْتُ لِرَبِّ الْعٰلَمِيْنَ
- **2:132 Bimas:** وَوَصّٰى بِهَآ اِبْرٰهٖمُ بَنِيْهِ وَيَعْقُوْبُۗ يٰبَنِيَّ اِنَّ اللّٰهَ اصْطَفٰى لَكُمُ الدِّيْنَ فَلَا تَمُوْتُنَّ اِلَّا وَاَنْتُمْ مُّسْلِمُوْنَ ۗ
- **2:133 Bimas:** اَمْ كُنْتُمْ شُهَدَاۤءَ اِذْ حَضَرَ يَعْقُوْبَ الْمَوْتُۙ اِذْ قَالَ لِبَنِيْهِ مَا تَعْبُدُوْنَ مِنْۢ بَعْدِيْۗ قَالُوْا نَعْبُدُ اِلٰهَكَ وَاِلٰهَ اٰبَاۤىِٕكَ اِبْرٰهٖمَ وَاِسْمٰعِيْلَ وَاِسْحٰقَ اِلٰهًا وَّاحِدًاۚ وَنَحْنُ لَهٗ مُسْلِمُوْنَ
- **2:134 Bimas:** تِلْكَ اُمَّةٌ قَدْ خَلَتْ ۚ لَهَا مَا كَسَبَتْ وَلَكُمْ مَّا كَسَبْتُمْ ۚ وَلَا تُسْـَٔلُوْنَ عَمَّا كَانُوْا يَعْمَلُوْنَ
- **2:135 Bimas:** وَقَالُوْا كُوْنُوْا هُوْدًا اَوْ نَصٰرٰى تَهْتَدُوْا ۗ قُلْ بَلْ مِلَّةَ اِبْرٰهٖمَ حَنِيْفًا ۗوَمَا كَانَ مِنَ الْمُشْرِكِيْنَ

| Ayat | Tanzil (posisi) | Bimas (posisi) | Selisih |
|---|---|---|---|
| 2:131 | ۖ stl. *aslim* (mandiri) | ۙ menempel stl. *aslim* | **Berbeda** — ۖ→ۙ |
| 2:132 | (tanpa waqf) | ۗ menempel stl. *wa-Ya‘qūb*; ۗ mandiri di akhir ayat stl. *muslimūn* | **Berbeda** — Bimas menambah ۗ ×2 |
| 2:133 | (tanpa waqf) | ۙ menempel stl. *al-mawt*; ۗ menempel stl. *ba‘dī*; ۚ menempel stl. *wāḥidan* | **Berbeda** — Bimas menambah ۙ + ۗ + ۚ |
| 2:134 | ۖ stl. *khalat* (mandiri); ۖ stl. *kasabtum* (mandiri) | ۚ stl. *khalat* (mandiri); ۚ stl. *kasabtum* (mandiri) | **Berbeda** — ۖ→ۚ ×2 |
| 2:135 | ۗ stl. *tahtadū* (mandiri); ۖ stl. *ḥanīfan* (mandiri) | ۗ stl. *tahtadū* (mandiri); ۗ menempel pada *wa-mā* (tanpa spasi, "ۗوَمَا") | **Berbeda** — ۖ→ۗ, menempel tanpa spasi |

**Waqf berbeda pada 5 dari 5 ayat** (rentang kedua berturut-turut yang berbeda di semua
ayat, setelah 2:126–130). Pola Bimas di rentang ini: **Bimas memakai ۙ (lā) ×2** — stl.
*aslim* (2:131) dan stl. *al-mawt* (2:133) — **pertama kalinya Bimas memakai ۙ pada seri
ini** (D-194; pada 2:126–130 Bimas tanpa ۙ, dan Tanzil tanpa ۙ di seluruh rentang ini).
Bimas memakai ۗ ×5 (2:132 ×2, 2:133 ×1, 2:135 ×2) dan ۚ ×3 (2:133 ×1, 2:134 ×2);
Bimas **tanpa ۖ** di rentang ini (0 vs 4 Tanzil). Kolom waqf prototipe harus per sumber;
jangan samakan. Tanzil tanpa ۘ, ۙ di rentang ini; Bimas tanpa ۘ.
- **Anomali "ۗوَمَا" tanpa spasi (2:135, D-195):** tanda waqf menempel tanpa spasi —
  pola sama seperti "ۗوَلَقَدِ" dan "ۚوَاِنَّهٗ" di Bimas 2:130. Kemungkinan artefak
  sumber data Bimas; jangan salin ke prototipe tanpa cek tampilan laman.
- **Anomali "۔" (U+06D4) sesudah 'ain kecil pada Bimas 2:141 (D-195, di luar rentang):**
  blok display 2:141 berakhir "…يَعْمَلُوْنَ ࣖ   ۔" — pemeriksaan seluruh 40 blok Bimas
  Surah 2 yang berakhir 'ain kecil: **hanya 2:141 yang memakai "۔"**. Kemungkinan
  artefak data Bimas pada ayat yang berulang (2:141 = 2:134); jangan salin ke prototipe
  tanpa cek tampilan laman.
- **Tidak ada anomali U+06D5 di rentang ini:** Arab Bimas 2:131–135 tidak memuat U+06D5
  — pola "ە + tanda waqf" tetap 6 tempat di Surah 2 (2:10, 2:114, 2:219, 2:235, 2:255,
  2:282).

**Codepoint khusus per ayat (dihitung programatis dari berkas Tanzil):**

| Codepoint | Nama (Unicode) | 2:131 | 2:132 | 2:133 | 2:134 | 2:135 | Total |
|---|---|---|---|---|---|---|---|
| U+0640 ـ | ARABIC TATWEEL | 0 | 1 | 1 | 1 | 1 | **4** |
| U+0670 ٰ | ARABIC LETTER SUPERSCRIPT ALEF (dagger alif) | 1 | 4 | 7 | 0 | 3 | **15** |
| U+0671 ٱ | ARABIC LETTER ALEF WASLA | 1 | 3 | 1 | 0 | 1 | **6** |
| U+0653 ٓ | ARABIC MADDAH ABOVE | 1 | 1 | 2 | 0 | 0 | **4** |
| U+0654 ٔ | ARABIC HAMZA ABOVE | 0 | 0 | 0 | 1 | 0 | **1** |
| U+06DF ۟ | ARABIC SMALL HIGH ROUNDED ZERO (nol kecil) | 0 | 0 | 1 | 1 | 3 | **5** |
| U+06E5 ۥ | ARABIC SMALL WAW (ṣilah wāw) | 2 | 0 | 1 | 0 | 0 | **3** |
| U+06E6 ۦ | ARABIC SMALL YEH (ṣilah yā') | 0 | 0 | 0 | 0 | 0 | **0** |
| U+06E7 ۧ | ARABIC SMALL HIGH YEH | 0 | 1 | 1 | 0 | 1 | **3** |
| U+06E2 ۢ | ARABIC SMALL HIGH MEEM (mīm kecil) | 0 | 0 | 1 | 0 | 0 | **1** |
| U+06D6 ۖ | waqf *ṣalā* | 1 | 0 | 0 | 2 | 1 | **4** |
| U+06D7 ۗ | waqf *qalā* | 0 | 0 | 0 | 0 | 1 | **1** |
| U+06DA ۚ | waqf *jīm* | 0 | 0 | 0 | 0 | 0 | **0** |
| U+06D8 ۘ | waqf *lāzim* | 0 | 0 | 0 | 0 | 0 | **0** |
| U+06D9 ۙ | waqf *lā* | 0 | 0 | 0 | 0 | 0 | **0** |
| U+06DE ۞ | ARABIC START OF RUB EL HIZB | 0 | 0 | 0 | 0 | 0 | **0** |

**Deret tatweel antar-rentang** (22 rentang, 2:26–30 s.d. 2:131–135) kini
**0/4/1/1/1/0/0/5/0/1/0/1/1/1/0/1/1/1/2/4/5/4** — rentang ini menyumbang **4**.
Keempat tatweel melekat pada hamzah: *Ibrāhīm* (2:132, 2:133, 2:135) dan *tus'alūn*
(2:134). **Tidak ada codepoint baru di rentang ini** (perbandingan programatis himpunan
codepoint 2:131–135 terhadap 2:1–130 menghasilkan himpunan kosong).
- **Perbedaan encoding Bimas vs Tanzil (D-196):** Bimas memakai U+0656 ARABIC SUBSCRIPT
  ALEF (×3) dan U+0657 ARABIC INVERTED DAMMA (×3); dagger alif Bimas 16 vs Tanzil 15
  (tambahan pada *waṣṣā* di 2:132); tanpa waslah U+0671 (0 vs 6 Tanzil); maddah U+0653
  ×2 (vs 4 Tanzil); **hampir menghilangkan seluruh tatweel** (1 vs 4 Tanzil —
  dipertahankan hanya pada `تُسْـَٔلُوْنَ` di 2:134); tanpa U+0655 hamzah bawah dan tanpa
  U+06E4 madda kecil; memakai U+06E2 mīm kecil di 2:133 (sama seperti Tanzil).
  Ini perbedaan encoding antar-sumber, bukan perbedaan teks; kolom Arab prototipe tetap
  Tanzil.
- **Quran.com `text_uthmani` (D-197):** tidak identik dengan Tanzil pada 4/5 ayat;
  selisihnya satu pola: Quran.com **menyisipkan satu tatweel U+0640 sebelum dagger
  alif** — total **8 sisipan** (2:131 ×1, 2:132 ×1, 2:133 ×5, 2:135 ×1).
  **2:134 IDENTIK dengan Tanzil** (0 sisipan) — **kedua kalinya `text_uthmani`
  Quran.com identik dengan Tanzil pada satu ayat dalam seri ini** (setelah 2:128).
  Itu perbedaan rendering/font Quran.com, bukan perbedaan teks.
- **AlQuranCloud `quran-uthmani` eksplisit vs Tanzil (V-192):** tim validasi mencapai
  AQC sesi ini (HTTP 200): **2:131 IDENTIK dengan Tanzil** — pertama kalinya AQC
  `quran-uthmani` identik dengan Tanzil pada satu ayat dalam seri ini (pada 2:126–130:
  0/5). Selisih pada 4 ayat lain: *Ibrāhīm* (tatweel + U+06E7 → U+06E6) dan tanwin
  terbuka → tanwin + U+06ED (ۭ). **Waqf AQC sama persis dengan Tanzil pada 5/5 ayat.**
  Jangan pakai AlQuranCloud sebagai saksi teks Arab.
- **Peringatan D-138 DIVERIFIKASI ULANG SECARA KONKLUSIF sesi ini (D-192):** endpoint
  AlQuranCloud **tanpa edisi** masih mengembalikan edisi `quran-uthmani-quran-academy`
  (`GET /v1/ayah/2:131` → `edition.identifier = quran-uthmani-quran-academy`). Tim
  berikutnya wajib memakai edisi `quran-uthmani` **eksplisit**. Berbeda dengan dossier
  2:126–130 (D-142: "tidak dapat diverifikasi ulang secara konklusif sesi ini"),
  peringatan D-138 kini terverifikasi ulang secara konklusif.

### §3.10 — Paralelisme

Normalisasi: harakat dihapus, ٱ/أ/إ/آ→ا, ى→ي, dagger alif dihapus, tatweel dan tanda
waqf/rub' dihapus. Pencarian se-Qur'an dilakukan programatis atas berkas Tanzil yang
sama (bukan dari ingatan). Perhatian: ejaan *Ibrāhīm* ternormalisasi menjadi "ابرهم"
(yā' ditulis sebagai small high yeh U+06E7 yang terhapus) di ayat-ayat yang memakai
ejaan itu, sementara ayat lain memakai "ابراهيم" (yā' penuh) — kedua varian dicatat
terpisah.

**Dalam rentang 2:131–135 — irisan kata antar-ayat (ternormalisasi):**
- 2:131 ∩ 2:132: **irisan kosong**.
- 2:131 ∩ 2:133: *idh*, *qāla*, *lahu* (3 kata).
- 2:131 ∩ 2:134: **irisan kosong**.
- 2:131 ∩ 2:135: **irisan kosong**.
- 2:132 ∩ 2:133: *Ibrāhīm*, *muslimūn* (2 kata).
- 2:132 ∩ 2:134: **irisan kosong**.
- 2:133 ∩ 2:134: *mā* (1 kata).
- 2:133 ∩ 2:135: *Ibrāhīm*, *min* (2 kata).
- 2:134 ∩ 2:135: **irisan kosong**.
- **5 dari 10 pasangan beririsan kosong** (koreksi atas "4 dari 10" berkas tim anotasi
  dan tim teks — V-211f). **Rentang ini longgar ikatannya** — jembatan leksikal hanya
  *Ibrāhīm* (2:132, 2:133, 2:135) dan *muslimūn* (2:132, 2:133). Lebih longgar daripada
  rentang 2:126–130 yang diikat doa Ibrahim dan bingkai *rabbanā … innaka anta …*.
  Yang mengikat kelima ayat adalah kesinambungan wasiat Ibrahim–Ya'qub tentang agama
  yang satu (*millah, dīn, muslimūn, ilāh wāḥid*).

**Paralelisme dengan ayat lain:**

- **2:131 — *idh qāla lahu rabbuhu aslim*.** Frasa ini **hanya di 2:131** di seluruh
  Qur'an. *Aslamtu li-rabbi l-ʿālamīn* **hanya di 2:131**. Ayat ini dibuka *idh* tanpa
  wāw — berbeda dengan *wa-idh qāla* di 2:126/2:127.
- **2:132 — *wa-waṣṣā bihā Ibrāhīmu banīhi wa-Yaʿqūb*.** Frasa ini **hanya di 2:132**
  di seluruh Qur'an. *Yā baniyya inna Allāha iṣṭafā lakum ad-dīn* **hanya di 2:132**.
  *Fa-lā tamūtunna illā wa-antum muslimūn* **hanya di 2:132**. *Inna Allāha iṣṭafā*
  ada di **2:132, 2:247, 3:33, 3:42**.
- **2:133 — *am kuntum shuhadā' idh ḥaḍara Yaʿqūba l-mawt*.** Frasa ini **hanya di
  2:133** di seluruh Qur'an. *Qālū naʿbudu ilāhaka wa-ilāha ābā'ika* **hanya di
  2:133**. *Wa-naḥnu lahu muslimūn* ada di **2:133, 2:136, 3:84, 29:46**.
- **2:134 — *tilka ummatun qad khalat*.** Frasa ini ada di **2:134 dan 2:141 — ayat
  utuh yang IDENTIK** (pencarian programatis atas ayat ternormalisasi se-Qur'an;
  koordinator mengecek ulang sendiri: 2:134 == 2:141, True). **Pasangan ayat identik
  utuh kedua dalam 2:1–135** (setelah 2:47 = 2:122). Perhatian untuk tim Tafsir:
  2:141 di luar rentang ini.
- **2:135 — *wa-qālū kūnū hūdan aw naṣārā tahtadū*.** Frasa ini **hanya di 2:135**
  di seluruh Qur'an. *Millata Ibrāhīma ḥanīfan* **hanya di 2:135** (dengan *ḥanīfan*).
  *Wa-mā kāna min al-mushrikīn* ada di **2:135, 3:67, 3:95, 6:161, 16:123** — kelima
  tempat itu mengikat *millati Ibrāhīm* (3:67 tanpa *millah* dalam frasa yang sama;
  ejaan "ابراهم" di 2:130, 2:135; ejaan yā' penuh "ابراهيم" di 3:95, 6:161, 16:123).
- **Hapax dalam 2:1–135 (ternormalisasi, kata yang hanya muncul sekali):** 2:131:
  *aslamtu*, *li-rabb*; 2:132: *wa-waṣṣā*, *banīhi*, *wa-Yaʿqūb*, *iṣṭafā*, *ad-dīn*,
  *tamūtunna*; 2:133: *shuhadā'*, *ḥaḍara*, *Yaʿqūb*, *li-banīhi*, *baʿdī*, *naʿbudu*,
  *ilāhaka*, *wa-ilāha*, *ābā'ika*, *wa-Isḥāq*, *ilāhan*, *wāḥidan*; 2:134: *khalat*,
  *lahā*, *kasabat*, *kasabtum*, *tus'alūn*; 2:135: *tahtadū*, *ḥanīfan*. (Kata
  *Ibrāhīm* sudah muncul 2:124–127, 2:130 — bukan hapax di sini; *muslimūn* sudah
  muncul 2:132 sebelum 2:133.)

### §3.11 — Batas rukuk dan rub'

| Ayat | Quran.com `ruku_number` | AlQuranCloud `ruku` | `rub_el_hizb_number` | Keterangan |
|---|---|---|---|---|
| 2:131 | 17 | 17 | 8 | Rukuk 17 |
| 2:132 | 17 | 17 | 8 | Rukuk 17 |
| 2:133 | 17 | 17 | 8 | Rukuk 17 |
| 2:134 | 17 | 17 | 8 | Rukuk 17 |
| 2:135 | 17 | 17 | 8 | Rukuk 17 |

- **Rukuk 17 = 2:130–2:141, BERAKHIR di luar rentang ini (di 2:141).** Tiga saksi:
  (1) Bimas: 'ain kecil U+08D6 sebagai token mandiri sesudah blok `ayat-141` — 'ain
  kecil Bimas di Surah 2 sebelumnya ada di 2:129 (akhir rukuk 16), lalu berikutnya
  2:141; **tidak ada 'ain kecil pada 2:131–135**. (2) Quran.com: `ruku_number` 17
  untuk 2:131–135 dan 2:141, 18 mulai 2:142. (3) AlQuranCloud (sesi validasi):
  `ruku` 17. Cek ke cetakan Mushaf tetap DRAF (D-199).
- **Rukuk 18 mulai 2:142** (Quran.com `ruku_number` 18 untuk 2:142; Bimas 'ain kecil
  berikutnya sesudah 2:147).
- **Rub' ke-4 hizb 2 (dibuka 2:124) berlanjut s.d. 2:141** — Quran.com
  `rub_el_hizb_number` 8 untuk kelima ayat; tidak ada ۞ baru di rentang ini (Tanzil
  0 ۞ pada 2:131–135). **Rub' baru (rub' ke-1 hizb 3, `rub_el_hizb_number` 9)
  dibuka 2:142** — Quran.com rub 9 untuk 2:142; Arab Bimas 2:142 diawali ۞.
- Tidak ada sajdah (`sajdah_number` null pada kelima ayat, Quran.com).

## §4 — Anotasi kata

Sumber morfologi utama: QAC Leeds, halaman word-by-word dan `wordmorphology.jsp`
per lokus. **49/49 halaman morfologi dibuka dengan isi (HTTP 200)** — 46 berkonten
+ 3 ẓarf — lewat curl langsung ke QAC (bukan layanan browser), sehingga tidak ada
throttle 429 seperti pada dossier 2:126–130. **0 lokus gagal sesi ini.**
27 lokus kata fungsi lain diklasifikasi dari label POS halaman word-by-word QAC.
Kolom transliterasi memakai gaya QAC, bukan SKB 1987 Bimas.

### §4.1 — QS 2:131 (9 token; 7 berkonten + 2 fungsi + 0 nama diri)

Halaman morfologi dibuka: 2:131:1, 2, 4, 5, 6, 7, 8, 9 — 8 lokus (7 berkonten +
lokus ẓarf 2:131:1); 1 lokus fungsi lain (2:131:3) dari label POS. **Tidak ada lokus
gagal.**

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| إِذْ | idh | 2:131:1 | — (T) | ketika (ẓarf zamān; halaman morfologi TIDAK menyatakan akar) | fungsi, tanpa akar |
| قَالَ | qāla | 2:131:2 | q-w-l | (dia) berkata (māḍī 3ms) | TERVALIDASI (sesi ini) |
| لَهُۥ | lahu | 2:131:3 | — (P + PRON) | kepadanya (*li* + ḍamīr 3ms) | fungsi, tanpa akar |
| رَبُّهُۥٓ | rabbuhu | 2:131:4 | r-b-b | Tuhannya (marfūʿ; + ḍamīr 3ms) | TERVALIDASI (sesi ini) |
| أَسْلِمْ | aslim | 2:131:5 | s-l-m | berserah dirilah (amr bentuk IV, 2ms) | TERVALIDASI (sesi ini) |
| قَالَ | qāla | 2:131:6 | q-w-l | (dia) berkata (māḍī 3ms) | TERVALIDASI (sesi ini) |
| أَسْلَمْتُ | aslamtu | 2:131:7 | s-l-m | aku (telah) berserah diri (māḍī bentuk IV, 1ms) | TERVALIDASI (sesi ini) |
| لِرَبِّ | lirabbi | 2:131:8 | r-b-b | kepada Tuhan (majrūr; *li* + N) | TERVALIDASI (sesi ini) |
| ٱلْعَٰلَمِينَ | l-ʿālamīna | 2:131:9 | ʿ-l-m | semesta alam (jamak *ʿālam*, majrūr) | TERVALIDASI (sesi ini) |

### §4.2 — QS 2:132 (16 token; 8 berkonten + 6 fungsi + 2 nama diri)

Halaman morfologi dibuka: 2:132:1, 4, 6, 8, 9, 11, 13, 16 — 8 lokus; 6 lokus
fungsi (2:132:2, 7, 10, 12, 14, 15) dari label POS. Lokus 2:132:3, 5 nama diri,
tidak dibuka halamannya. **Tidak ada lokus gagal.**

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَوَصَّىٰ | wawaṣṣā | 2:132:1 | w-ṣ-y | dan (dia) berwasiat (māḍī bentuk II, 3ms) | TERVALIDASI (sesi ini) |
| بِهَآ | bihā | 2:132:2 | — (P + PRON) | dengannya (*bi* + ḍamīr 3fs) | fungsi, tanpa akar |
| إِبْرَٰهِـۧمُ | ib'rāhīmu | 2:132:3 | — (nama diri) | Ibrahim (PN, marfūʿ) | nama diri, tanpa akar |
| بَنِيهِ | banīhi | 2:132:4 | b-n-y | anak-anaknya (jamak *ibn*, manṣūb; + ḍamīr 3ms) | TERVALIDASI (sesi ini) |
| وَيَعْقُوبُ | wayaʿqūbu | 2:132:5 | — (nama diri) | dan Yaʿqūb (PN, marfūʿ) | nama diri, tanpa akar |
| يَٰبَنِىَّ | yābaniyya | 2:132:6 | b-n-y | wahai anak-anakku (nidā' *yā* + *banī* + ḍamīr 1ms; satu token) | TERVALIDASI (sesi ini) |
| إِنَّ | inna | 2:132:7 | — (ACC) | sesungguhnya (*inna*) | fungsi, tanpa akar |
| ٱللَّهَ | l-laha | 2:132:8 | a-l-h | Allah (PN, manṣūb) | **DRAF** (akar diperdebatkan, §4.6) |
| ٱصْطَفَىٰ | iṣ'ṭafā | 2:132:9 | ṣ-f-w | (telah) memilih (māḍī bentuk VIII, 3ms) | TERVALIDASI (sesi ini) |
| لَكُمُ | lakumu | 2:132:10 | — (P + PRON) | untuk kalian (*li* + ḍamīr 2mp) | fungsi, tanpa akar |
| ٱلدِّينَ | l-dīna | 2:132:11 | d-y-n | agama (itu) (manṣūb) | TERVALIDASI (sesi ini) |
| فَلَا | falā | 2:132:12 | — (REM + NEG) | maka janganlah (*fa* + *lā*) | fungsi, tanpa akar |
| تَمُوتُنَّ | tamūtunna | 2:132:13 | m-w-t | (hendaklah) kalian mati (muḍāriʿ majzūm 2mp + nūn ta'kīd) | TERVALIDASI (sesi ini) |
| إِلَّا | illā | 2:132:14 | — (RES) | kecuali (adawat ḥaṣr) | fungsi, tanpa akar |
| وَأَنتُم | wa-antum | 2:132:15 | — (CIRC + PRON) | sedangkan kalian (wāw ḥāl + ḍamīr 2mp) | fungsi, tanpa akar |
| مُّسْلِمُونَ | mus'limūna | 2:132:16 | s-l-m | (yang) berserah diri (ism fāʿil bentuk IV, jamak, marfūʿ) | TERVALIDASI (sesi ini) |

### §4.3 — QS 2:133 (27 token; 16 berkonten + 7 fungsi + 4 nama diri)

Halaman morfologi dibuka: 2:133:2, 3, 4, 5, 7, 8, 9, 10, 12, 14, 15, 16, 17, 18,
19, 23, 24, 27 — 18 lokus (16 berkonten + 2 lokus ẓarf 2:133:4, 8); 5 lokus fungsi
lain (2:133:1, 11, 13, 25, 26) dari label POS. Lokus 2:133:6, 20, 21, 22 nama diri.
**Tidak ada lokus gagal.**

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| أَمْ | am | 2:133:1 | — (CONJ) | ataukah (ḥarf ʿaṭf) | fungsi, tanpa akar |
| كُنتُمْ | kuntum | 2:133:2 | k-w-n | kalian ada (māḍī *kāna*, 2mp) | TERVALIDASI (sesi ini) |
| شُهَدَآءَ | shuhadāa | 2:133:3 | sh-h-d | (para) saksi (jamak *shāhid*, manṣūb) | TERVALIDASI (sesi ini) |
| إِذْ | idh | 2:133:4 | — (T) | ketika (ẓarf zamān; halaman morfologi TIDAK menyatakan akar) | fungsi, tanpa akar |
| حَضَرَ | ḥaḍara | 2:133:5 | ḥ-ḍ-r | (telah) datang (māḍī 3ms) | TERVALIDASI (sesi ini) |
| يَعْقُوبَ | yaʿqūba | 2:133:6 | — (nama diri) | Yaʿqūb (PN, manṣūb) | nama diri, tanpa akar |
| ٱلْمَوْتُ | l-mawtu | 2:133:7 | m-w-t | kematian (marfūʿ) | TERVALIDASI (sesi ini) |
| إِذْ | idh | 2:133:8 | — (T) | ketika (ẓarf zamān; halaman morfologi TIDAK menyatakan akar) | fungsi, tanpa akar |
| قَالَ | qāla | 2:133:9 | q-w-l | (dia) berkata (māḍī 3ms) | TERVALIDASI (sesi ini) |
| لِبَنِيهِ | libanīhi | 2:133:10 | b-n-y | kepada anak-anaknya (*li* + *banī* + ḍamīr 3ms, majrūr) | TERVALIDASI (sesi ini) |
| مَا | mā | 2:133:11 | — (INTG) | apa (ism istifhām) | fungsi, tanpa akar |
| تَعْبُدُونَ | taʿbudūna | 2:133:12 | ʿ-b-d | kalian menyembah (muḍāriʿ marfūʿ 2mp) | TERVALIDASI (sesi ini) |
| مِنۢ | min | 2:133:13 | — (P) | dari (ḥarf jarr) | fungsi, tanpa akar |
| بَعْدِى | baʿdī | 2:133:14 | b-ʿ-d | sesudahku (majrūr; + ḍamīr 1ms; QAC: N) | TERVALIDASI (sesi ini) |
| قَالُوا۟ | qālū | 2:133:15 | q-w-l | mereka berkata (māḍī 3mp) | TERVALIDASI (sesi ini) |
| نَعْبُدُ | naʿbudu | 2:133:16 | ʿ-b-d | kami menyembah (muḍāriʿ marfūʿ 1mp) | TERVALIDASI (sesi ini) |
| إِلَٰهَكَ | ilāhaka | 2:133:17 | ʾ-l-h | Tuhanmu (manṣūb; + ḍamīr 2ms) | TERVALIDASI (sesi ini; lihat D-209) |
| وَإِلَٰهَ | wa-ilāha | 2:133:18 | ʾ-l-h | dan Tuhan (manṣūb) | TERVALIDASI (sesi ini; lihat D-209) |
| ءَابَآئِكَ | ābāika | 2:133:19 | ʾ-b-w | nenek moyangmu (jamak *ab*, majrūr; + ḍamīr 2ms) | TERVALIDASI (sesi ini) |
| إِبْرَٰهِـۧمَ | ib'rāhīma | 2:133:20 | — (nama diri) | Ibrahim (PN, majrūr) | nama diri, tanpa akar |
| وَإِسْمَٰعِيلَ | wa-is'māʿīla | 2:133:21 | — (nama diri) | dan Ismāʿīl (PN, majrūr) | nama diri, tanpa akar |
| وَإِسْحَٰقَ | wa-is'ḥāqa | 2:133:22 | — (nama diri) | dan Isḥāq (PN) | nama diri, tanpa akar |
| إِلَٰهًا | ilāhan | 2:133:23 | ʾ-l-h | (sebagai) Tuhan (manṣūb nakirah) | TERVALIDASI (sesi ini; lihat D-209) |
| وَٰحِدًا | wāḥidan | 2:133:24 | w-ḥ-d | Yang Satu/Esa (ṣifah, manṣūb nakirah) | TERVALIDASI (sesi ini) |
| وَنَحْنُ | wanaḥnu | 2:133:25 | — (CIRC + PRON) | dan kami (wāw ḥāl + ḍamīr 1mp) | fungsi, tanpa akar |
| لَهُۥ | lahu | 2:133:26 | — (P + PRON) | kepada-Nya (*li* + ḍamīr 3ms) | fungsi, tanpa akar |
| مُّسْلِمُونَ | mus'limūna | 2:133:27 | s-l-m | (yang) berserah diri (ism fāʿil bentuk IV, jamak, marfūʿ) | TERVALIDASI (sesi ini) |

### §4.4 — QS 2:134 (15 token; 7 berkonten + 8 fungsi + 0 nama diri)

Halaman morfologi dibuka: 2:134:2, 4, 7, 10, 12, 14, 15 — 7 lokus; 8 lokus fungsi
(2:134:1, 3, 5, 6, 8, 9, 11, 13) dari label POS. **Tidak ada lokus gagal.**

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| تِلْكَ | til'ka | 2:134:1 | — (DEM) | itu (ism isyārah fs) | fungsi, tanpa akar |
| أُمَّةٌ | ummatun | 2:134:2 | ʾ-m-m | (suatu) umat (marfūʿ nakirah) | TERVALIDASI (sesi ini) |
| قَدْ | qad | 2:134:3 | — (CERT) | sungguh/telah (ḥarf taḥqīq) | fungsi, tanpa akar |
| خَلَتْ | khalat | 2:134:4 | kh-l-w | (telah) berlalu (māḍī 3fs) | TERVALIDASI (sesi ini) |
| لَهَا | lahā | 2:134:5 | — (P + PRON) | baginya (*li* + ḍamīr 3fs) | fungsi, tanpa akar |
| مَا | mā | 2:134:6 | — (REL) | apa yang (ism mawṣūl) | fungsi, tanpa akar |
| كَسَبَتْ | kasabat | 2:134:7 | k-s-b | (telah) ia peroleh (māḍī 3fs) | TERVALIDASI (sesi ini) |
| وَلَكُم | walakum | 2:134:8 | — (CONJ + P + PRON) | dan bagi kalian (wāw + *li* + ḍamīr 2mp) | fungsi, tanpa akar |
| مَّا | mā | 2:134:9 | — (REL) | apa yang (ism mawṣūl) | fungsi, tanpa akar |
| كَسَبْتُمْ | kasabtum | 2:134:10 | k-s-b | kalian peroleh (māḍī 2mp) | TERVALIDASI (sesi ini) |
| وَلَا | walā | 2:134:11 | — (REM + NEG) | dan tidak (wāw + *lā*) | fungsi, tanpa akar |
| تُسْـَٔلُونَ | tus'alūna | 2:134:12 | s-ʾ-l | kalian ditanya (muḍāriʿ mabnī majhūl 2mp) | TERVALIDASI (sesi ini) |
| عَمَّا | ʿammā | 2:134:13 | — (P + REL) | tentang apa yang (*ʿan* + *mā* mawṣūl) | fungsi, tanpa akar |
| كَانُوا۟ | kānū | 2:134:14 | k-w-n | mereka ada/dahulu (māḍī *kāna*, 3mp) | TERVALIDASI (sesi ini) |
| يَعْمَلُونَ | yaʿmalūna | 2:134:15 | ʿ-m-l | mereka kerjakan (muḍāriʿ marfūʿ 3mp) | TERVALIDASI (sesi ini) |

### §4.5 — QS 2:135 (15 token; 8 berkonten + 4 fungsi + 3 nama diri)

Halaman morfologi dibuka: 2:135:1, 2, 6, 7, 9, 11, 13, 15 — 8 lokus; 4 lokus
fungsi (2:135:4, 8, 12, 14) dari label POS. Lokus 2:135:3, 5, 10 nama diri.
**Tidak ada lokus gagal.**

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَقَالُوا۟ | waqālū | 2:135:1 | q-w-l | dan mereka berkata (māḍī 3mp) | TERVALIDASI (sesi ini) |
| كُونُوا۟ | kūnū | 2:135:2 | k-w-n | jadilah kalian (amr *kāna*, 2mp) | TERVALIDASI (sesi ini) |
| هُودًا | hūdan | 2:135:3 | — (nama diri) | (seorang) Yahudi (PN, manṣūb; QAC menyatakan akar h-w-d) | nama diri, tanpa akar |
| أَوْ | aw | 2:135:4 | — (CONJ) | atau (ḥarf ʿaṭf) | fungsi, tanpa akar |
| نَصَٰرَىٰ | naṣārā | 2:135:5 | — (nama diri) | (orang-orang) Nasrani (PN jamak, manṣūb; QAC menyatakan akar n-ṣ-r) | nama diri, tanpa akar |
| تَهْتَدُوا۟ | tahtadū | 2:135:6 | h-d-y | kalian mendapat petunjuk (muḍāriʿ bentuk VIII, majzūm 2mp) | TERVALIDASI (sesi ini) |
| قُلْ | qul | 2:135:7 | q-w-l | katakanlah (amr 2ms) | TERVALIDASI (sesi ini) |
| بَلْ | bal | 2:135:8 | — (RET) | bahkan/sebaliknya (ḥarf iḍrāb) | fungsi, tanpa akar |
| مِلَّةَ | millata | 2:135:9 | m-l-l | agama (manṣūb) | TERVALIDASI (sesi ini) |
| إِبْرَٰهِـۧمَ | ib'rāhīma | 2:135:10 | — (nama diri) | Ibrahim (PN, majrūr) | nama diri, tanpa akar |
| حَنِيفًا | ḥanīfan | 2:135:11 | ḥ-n-f | (yang) lurus/condong (kepada kebenaran) (manṣūb nakirah) | TERVALIDASI (sesi ini) |
| وَمَا | wamā | 2:135:12 | — (REM + NEG) | dan tidak (wāw + *mā* nāfiyah) | fungsi, tanpa akar |
| كَانَ | kāna | 2:135:13 | k-w-n | (dia) ada/dahulu (māḍī *kāna*, 3ms) | TERVALIDASI (sesi ini) |
| مِنَ | mina | 2:135:14 | — (P) | dari (ḥarf jarr) | fungsi, tanpa akar |
| ٱلْمُشْرِكِينَ | l-mush'rikīna | 2:135:15 | sh-r-k | orang-orang musyrik (ism fāʿil bentuk IV, jamak, majrūr) | TERVALIDASI (sesi ini) |

### §4.6 — Daftar akar dan status (tingkat akar)

**26 akar berbeda; 29 lema; 25 TERVALIDASI, 1 DRAF.** (Koreksi koordinator atas
"30 lema" berkas tim anotasi — V-218: tabel §7 berkas itu sendiri hanya memuat 29
lema; 3 akar berlema ganda, bukan 4.) Status tingkat akar: TERVALIDASI bila ada
sekurang-kurangnya satu lokus pada rentang ini yang halaman morfologinya dibuka
sesi ini dan menyatakan akar itu, atau bila saksi dossier sebelumnya sudah
menyatakannya TERVALIDASI.

| Akar | Lema | Kemunculan | Saksi | Status |
|---|---|---|---|---|
| q-w-l | qāla | 2:131:2, 6; 2:133:9, 15; 2:135:1, 7 | sesi ini; 2:101–105, 2:111–115, 2:126–130 | TERVALIDASI |
| r-b-b | rabb | 2:131:4, 8 | sesi ini; 2:105:16, 2:112:11, 2:124:4, 2:126–130 | TERVALIDASI |
| s-l-m | aslama (bentuk IV); muslim (ism fāʿil bentuk IV) | 2:131:5, 7; 2:132:16; 2:133:27 | sesi ini; 2:112:3, 2:128:3, 8 | TERVALIDASI |
| ʿ-l-m | ʿālam (jamak *ʿālamīn*) | 2:131:9 | sesi ini; 2:101–105 | TERVALIDASI |
| w-ṣ-y | waṣṣā (bentuk II) | 2:132:1 | sesi ini | TERVALIDASI |
| b-n-y | banī (jamak *ibn*) | 2:132:4, 6; 2:133:10 | sesi ini; 2:47:1, 2:49:10, 2:122:1 | TERVALIDASI |
| a-l-h | Allāh; ilāh | 2:132:8; 2:133:17, 18, 23 | sesi ini (QAC menyatakan ʾ-l-h; diperdebatkan) | **DRAF** (lema *Allāh*; lema *ilāh* lihat D-209) |
| ṣ-f-w | iṣṭafā (bentuk VIII) | 2:132:9 | sesi ini; 2:130:11 | TERVALIDASI |
| d-y-n | dīn | 2:132:11 | sesi ini | TERVALIDASI |
| m-w-t | māta; mawt | 2:132:13; 2:133:7 | sesi ini; 2:56:5 | TERVALIDASI |
| k-w-n | kāna | 2:133:2; 2:134:14; 2:135:2, 13 | sesi ini; 2:101–105 | TERVALIDASI |
| sh-h-d | shāhid (jamak *shuhadāʾ*) | 2:133:3 | sesi ini; 2:84:15 | TERVALIDASI |
| ḥ-ḍ-r | ḥaḍara | 2:133:5 | sesi ini | TERVALIDASI |
| ʿ-b-d | ʿabada | 2:133:12, 16 | sesi ini; 2:21:3, 2:23:8 | TERVALIDASI |
| b-ʿ-d | baʿd | 2:133:14 | sesi ini; 2:92:9, 2:109:9, 17 | TERVALIDASI |
| ʾ-b-w | ab (jamak *ābāʾ*) | 2:133:19 | sesi ini | TERVALIDASI |
| w-ḥ-d | wāḥid | 2:133:24 | sesi ini; 2:61:8 | TERVALIDASI |
| ʾ-m-m | ummah | 2:134:2 | sesi ini; 2:78:2, 2:124:11, 2:128:7 | TERVALIDASI |
| kh-l-w | khalā | 2:134:4 | sesi ini; 2:14:8 | TERVALIDASI |
| k-s-b | kasaba | 2:134:7, 10 | sesi ini; 2:79:24 | TERVALIDASI |
| s-ʾ-l | saʾala | 2:134:12 | sesi ini; 2:108:4, 7 | TERVALIDASI |
| ʿ-m-l | ʿamila | 2:134:15 | sesi ini; 2:101–105 | TERVALIDASI |
| h-d-y | ihtadā (bentuk VIII) | 2:135:6 | sesi ini; 2:2, 2:5 (*hudā*) | TERVALIDASI |
| m-l-l | millah | 2:135:9 | sesi ini; 2:120:9, 2:130:4 | TERVALIDASI |
| ḥ-n-f | ḥanīf | 2:135:11 | sesi ini | TERVALIDASI |
| sh-r-k | mushrik (ism fāʿil bentuk IV) | 2:135:15 | sesi ini; 2:96:8, 2:105:9 | TERVALIDASI |

Kontrol jumlah token berkonten per akar: q-w-l 6, r-b-b 2, s-l-m 4, ʿ-l-m 1,
w-ṣ-y 1, b-n-y 3, a-l-h 4, ṣ-f-w 1, d-y-n 1, m-w-t 2, k-w-n 4, sh-h-d 1,
ḥ-ḍ-r 1, ʿ-b-d 2, b-ʿ-d 1, ʾ-b-w 1, w-ḥ-d 1, ʾ-m-m 1, kh-l-w 1, k-s-b 2,
s-ʾ-l 1, ʿ-m-l 1, h-d-y 1, m-l-l 1, ḥ-n-f 1, sh-r-k 1 =
**46 token berkonten** (45 TERVALIDASI tingkat token + 1 DRAF tingkat token).

**DRAF akar (1 akar):**
1. **a-l-h — *Allāh* (1 kemunculan): DRAF karena akar diperdebatkan**
   (standar §3, warisan; preseden 2:101:6, 2:106:15, 2:126:16). Halaman
   morfologi 2:132:8 dibuka sesi ini dan menyatakan akar *hamza lām hā*,
   tetapi status tetap DRAF mengikuti standar — bukti halaman saja tidak
   menaikkan status tanpa keputusan manusia. **Lema *ilāh* dari akar yang
   sama (3 kemunculan, 2:133:17, 18, 23) dicatat TERVALIDASI** dengan
   catatan keputusan D-209 — mengikuti konvensi lema-spesifik seri ini
   (cf. n-w-r: TERVALIDASI untuk *nūr*, DRAF untuk *nār*, dossier 2:16–20).

**Token DRAF tingkat token (1):** 2:132:8.

**Token fungsi — tanpa akar (27 token, bukan DRAF):** 2:131 (2): *idh,
lahu*; 2:132 (6): *bihā, inna, lakumu, falā, illā, wa-antum*; 2:133 (7):
*am, idh, idh, mā, min, wanaḥnu, lahu*; 2:134 (8): *til'ka, qad, lahā,
mā, walakum, mā, walā, ʿammā*; 2:135 (4): *aw, bal, wamā, mina*.
**Nama diri — tanpa akar (9 token, bukan DRAF):** *Ibrāhīm* (2:132:3,
2:133:20, 2:135:10 — **3×, koreksi atas "2×" berkas tim anotasi, V-211a**),
*Yaʿqūb* (2:132:5, 2:133:6), *Ismāʿīl* (2:133:21), *Isḥāq* (2:133:22),
*hūdan* (2:135:3), *naṣārā* (2:135:5). *Yaʿqūb* dan *Isḥāq* pertama kali
muncul sebagai nama diri mandiri pada rentang ini.
Kontrol: 46 + 27 + 9 = 82; per ayat: 2:131: 7 + 2 + 0 = 9; 2:132:
8 + 6 + 2 = 16; 2:133: 16 + 7 + 4 = 27; 2:134: 7 + 8 + 0 = 15; 2:135:
8 + 4 + 3 = 15.

**Akar baru di Juz 1 (5, semuanya TERVALIDASI):** w-ṣ-y (*waṣṣā*,
2:132:1), d-y-n (*dīn*, 2:132:11), ḥ-ḍ-r (*ḥaḍara*, 2:133:5), ʾ-b-w
(*ābāʾ*, 2:133:19), ḥ-n-f (*ḥanīf*, 2:135:11). Verifikasi: pencarian ke
seluruh berkas anotasi dan dossier 2:1–130 tidak menemukan kelima akar
ini sebelumnya.
**Bukan akar baru (dicek):** b-n-y (2:47:1, 2:49:10, 2:122:1); m-w-t
(2:56:5); sh-h-d (2:84:15); ʿ-b-d (2:21:3, 2:23:8); w-ḥ-d (2:61:8);
kh-l-w (2:14:8); k-s-b (2:79:24); s-ʾ-l (2:108:4, 7); sh-r-k (2:96:8,
2:105:9); h-d-y (*hudā* 2:2, 2:5); ṣ-f-w (2:130:11); b-ʿ-d (2:92:9,
2:109:9, 17).

### §4.7 — Klasifikasi ẓarf per lokus (saksi 15, 16, dan 17)

**Klasifikasi ẓarf per lokus (konvensi D-35 dossier 2:86–90):** kata ẓarf yang
menurut QAC berakar → berkonten; yang tanpa akar menurut QAC → fungsi.
**Tidak ada generalisasi per kelas kata**: label LOC/T saja tidak
menentukan; yang menentukan adalah ada-tidaknya akar pada halaman
morfologi QAC per lokus.

- 2:131:1 *idh* — QAC: **T** (ẓarf zamān, tanpa prefiks *wa-*).
  Halaman morfologi berbunyi "The first word of verse (2:131) is a time
  adverb." — **tidak menyatakan akar**. Dihitung fungsi — sama seperti *idh*
  2:93:1 dan *wa-idh* 2:124:1, 2:125:1, 2:126:1, 2:127:1. **Saksi
  kelima belas** klasifikasi ẓarf per lokus. Catatan: ini *idh* telanjang
  (tanpa *wa-*), berbeda dengan *wa-idh* pada saksi-saksi sebelumnya —
  ketiadaan prefiks tidak mengubah klasifikasi: yang menentukan adalah
  ketiadaan akar pada segmen T.
- 2:133:4 *idh* — QAC: **T** (ẓarf zamān). Halaman morfologi **tidak
  menyatakan akar**. Dihitung fungsi. **Saksi keenam belas.**
- 2:133:8 *idh* — QAC: **T** (ẓarf zamān). Halaman morfologi **tidak
  menyatakan akar**. Dihitung fungsi. **Saksi ketujuh belas.**
- 2:133:14 *baʿdī* — QAC: **N** (bukan T), majrūr + ḍamīr 1ms. Halaman
  morfologi menyatakan akar *bā ʿayn dāl*. Dihitung **berkonten** —
  sama seperti *baʿdihi* 2:92:9 dan *baʿdi* 2:109:9, 17, serta *baʿda*
  2:120:19 (T, saksi kesepuluh). Label N vs T mengikuti iʿrab, bukan
  perbedaan kata.
- **Tidak ada lokus T/LOC lain pada rentang ini** (2:132, 2:134, 2:135
  tanpa label T pada halaman word-by-word QAC). Revisi ẓarf D-48
  (2:61–65) **tidak diubah** — masih KONFLIK dan menunggu keputusan
  manusia.

### §4.8 — Catatan morfologi dan paralelisme

- **"Aslim" — perintah dan jawaban (2:131:1–9).** *qāla* (q-w-l)
  TERVALIDASI dua kali dalam ayat ini (2:131:2 perintah Allah, 2:131:6
  jawaban Ibrahim); *aslim* / *aslamtu* (s-l-m, bentuk IV) — pasangan
  amr–māḍī dari akar yang sama dalam satu ayat; *rabbuhu* (r-b-b) dan
  *lirabbi* (r-b-b) — dua bentuk dari akar yang sama; penutup
  *l-ʿālamīna* (ʿ-l-m) TERVALIDASI.
- **Wasiat Ibrahim dan Yaʿqūb (2:132:1–16).** *wawaṣṣā* (w-ṣ-y) dan
  *l-dīna* (d-y-n) TERVALIDASI — dua akar baru dalam satu ayat;
  *yābaniyya* (b-n-y) satu token, mengikuti preseden *yābanī* 2:122:1;
  *iṣṭafā* (ṣ-f-w) TERVALIDASI mengikuti 2:130:11 — akar yang baru
  muncul pada rentang sebelumnya langsung muncul lagi di sini;
  *tamūtunna* (m-w-t) TERVALIDASI mengikuti 2:56:5 — lema baru *māta*
  dari akar lama; *mus'limūna* (s-l-m) menutup ayat, gema *aslamtu*
  2:131:7.
- **Wasiat Yaʿqūb menjelang wafat (2:133:1–27).** Ayat terpanjang
  rentang ini (27 token). *shuhadāa* (sh-h-d) TERVALIDASI mengikuti
  2:84:15; *ḥaḍara* (ḥ-ḍ-r) TERVALIDASI — akar baru; *l-mawtu* (m-w-t)
  — lema *mawt* dari akar yang sama dengan *tamūtunna* 2:132:13;
  *ilāhaka / wa-ilāha / ābāika / ilāhan* — rantai empat token berkonten
  berurutan (2:133:17–19, 23) dengan *ābāika* (ʾ-b-w) akar baru di
  tengahnya; *wāḥidan* (w-ḥ-d) TERVALIDASI mengikuti 2:61:8 — ṣifah
  penegas *ilāhan*; *mus'limūna* (s-l-m) menutup ayat.
  Nama diri terbanyak dalam satu ayat pada rentang ini: *Yaʿqūb,
  Ibrāhīm, Ismāʿīl, Isḥāq* (4 token).
- **Umat yang telah berlalu (2:134:1–15).** *ummatun* (ʾ-m-m)
  TERVALIDASI mengikuti 2:128:7; *khalat* (kh-l-w) TERVALIDASI mengikuti
  2:14:8; *kasabat / kasabtum* (k-s-b) — pasangan 3fs–2mp dari akar yang
  sama; *tus'alūna* (s-ʾ-l) TERVALIDASI mengikuti 2:108:4, 7; *kānū /
  yaʿmalūna* (k-w-n, ʿ-m-l) menutup ayat. Ayat ini identik penuh dengan 2:141
  (dicek byte-per-byte atas berkas Tanzil).
- **"Kūnū hūdan aw naṣārā" (2:135:1–15).** *waqālū / qul* (q-w-l)
  TERVALIDASI — bingkai dialog; *hūdan* dan *naṣārā* nama diri kelompok
  mengikuti M-06 dossier 2:111–115 (QAC menyatakan akar h-w-d dan n-ṣ-r,
  tetapi keduanya dihitung nama diri tanpa akar buatan); *tahtadū*
  (h-d-y, bentuk VIII) TERVALIDASI — **bukan** bentuk VIII pertama akar
  h-d-y di Juz 1 (koreksi V-211b: sudah ada 2:53:7 dan 2:70:17);
  *millata* (m-l-l) TERVALIDASI mengikuti 2:120:9, 2:130:4; *ḥanīfan*
  (ḥ-n-f) TERVALIDASI — akar baru; *l-mush'rikīna* (sh-r-k) TERVALIDASI
  mengikuti 2:105:9.
- **Akar q-w-l dan k-w-n paling sering** (masing-masing 6 dan 4
  kemunculan); s-l-m 4 kemunculan (2:131:5, 7; 2:132:16; 2:133:27).
  *Ibrāhīm* muncul **3×** (2:132:3, 2:133:20, 2:135:10 — koreksi V-211a);
  *Yaʿqūb* muncul 2× (2:132:5, 2:133:6) — kemunculan pertama nama ini di
  Juz 1; *Isḥāq* muncul 1× (2:133:22) — kemunculan pertama nama ini di
  Juz 1. *muslimūn* menutup ayat **pertama dan kedua kalinya** di Juz 1
  (2:132:16, 2:133:27 — koreksi atas "ketiga kalinya" berkas tim anotasi,
  V-211c: tidak ada ayat 2:1–130 yang berakhir *muslimūn/muslimīn*).
- **Paralelisme antar-ayat (dihitung programatis atas teks Tanzil
  ternormalisasi):** 2:131 ∩ 2:133 = *idh, qāla, lahu*; 2:132 ∩ 2:133 =
  *Ibrāhīm, mus'limūna*; 2:132 ∩ 2:135 = *Ibrāhīm*; 2:133 ∩ 2:134 = *mā*;
  2:133 ∩ 2:135 = *Ibrāhīm, min*; 2:131 ∩ 2:132, 2:131 ∩ 2:134,
  2:131 ∩ 2:135, 2:132 ∩ 2:134, dan 2:134 ∩ 2:135 = irisan kosong
  (**5 dari 10 pasangan beririsan kosong**, koreksi V-211f). Yang mengikat
  2:131–2:135 adalah kesinambungan wasiat Ibrahim–Ya'qub tentang agama
  yang satu (*millah, dīn, muslimūn, ilāh wāḥid*), dengan jembatan
  leksikal *Ibrāhīm* dan *Yaʿqūb*.

## §5 — Perbandingan tafsir

**Perikop:** penutup kisah Nabi Ibrahim dalam Kelompok VIII Al-Mishbah (ayat 124–141)
dan tajuk Hamka "Perjuangan Nabi Ibrahim". **Hamka LENGKAP 5/5** (dibaca langsung dari
pemindaian *Tafsir Al-Azhar* Jilid 1, archive.org, item `tafsiralazhar08_201912`:
2:131 hlm. 306–307; 2:132 hlm. 307–308; 2:133 hlm. 308–310; 2:134 hlm. 310–311;
2:135 hlm. 312–313 — nomor halaman penomoran pemindaian = DRAF, D-213).
**Al-Mishbah LENGKAP 5/5** (PDF Jilid 1, Lentera Hati cet. I–V 2000–2005: 2:131
±329–330; 2:132 ±330–331; 2:133 ±331–333; 2:134 ±333–334; 2:135 ±334–336 — nomor
halaman cetak interpolasi = DRAF, D-214). **Tahlili LENGKAP 5/5** (muslimkita.id,
disilang-cek surahquran.com 5/5 sama). **Ringkas LENGKAP 5/5** (litequran.net,
disilang-cek surahquran.com "Tafsir Al-wajiz" 5/5 sama). **Jalalayn sekunder 5/5**
via surahquran.com (tetap sekunder, D-217).
**Tidak ada uraian kosong — rentang kesebelas yang sepenuhnya seimbang di Juz 1.**
Tidak ada uraian yang diisi dari tafsir lain.

### §5.1 — QS 2:131 (perintah "berserah dirilah!" kepada Ibrahim; jawabannya yang segera)

**Hamka (hlm. 306–307).** "Tatkala berfirman kepadanya Tuhannya: Berserah dirilah
engkau! Dia menjawab: Aku serahkan diriku pada Tuhan bagi sekalian alam." Tuhan
bersabda: *Aslim!* Ibrahim menjawab: *Aslamtu li Rabbil 'Alamin!* — aku telah
menyerahkan diriku, jiwa dan ragaku kepada Allah Tuhan sarwa sekalian alam; aku
tidak berpaling sedikit jua pun kepada yang lain. "Dari sinilah asal kata ISLAM
itu." Dengan demikian, sejak semula sudahlah terang bahwa berhala, atau patung,
atau kayu, ataupun batu, atau manusia yang diagung-dewakan sudah tidak diakui sama
sekali. Lahirnya Islam, yang dipancangkan oleh Nabi Ibrahim dan puteranya Ismail
itu, sama dengan lahirnya bangsa Arab baru, gabungan keturunan Ibrahim dan
puteranya Ismail karena perkahwinannya dengan anak perempuan orang Jurhum (D-219).
Jurhum adalah sisa-sisa keturunan kaum Aad dan Tsamud, yang kepada mereka telah
diutus terlebih dahulu Nabi Hud dan Shalih. Penyembahan berhala tidaklah asli pada
bangsa Arab — ia penyakit yang kemasukan dari luar Arab, dibawa 'Amr bin Luhayi
dari Syarqil-Urdun dan negeri-negeri Kanaan, kira-kira 400 tahun sebelum Muhammad
diutus; hanya dalam masa 4 abad sajalah di Hejaz terdapat penyembahan berhala
(D-220; sudah dicatat D-175 pada dossier 2:126–130).

**Al-Mishbah (±329–330).** "Setelah ayat yang lalu menguraikan kedudukan beliau di
dunia dan di akhirat, maka ayat ini menguraikan faktor yang mengantarnya mencapai
kedudukan tersebut yakni kepatuhan kepada Allah, sambil menjelaskan bahwa ajaran
Nabi Ibrahim as. bersumber dari Allah, bukan hasil pemikiran atau renungannya."
Ingat dan renungkan ketika Allah, Tuhannya, memerintahkan kepadanya: "Tunduk
patuhlah!" Pada saat datangnya perintah itu, Ibrahim langsung menyambutnya dengan
ucapan dan tindakan: "Aku tunduk patuh kepada Tuhan semesta alam." Tidak ada yang
dipatuhi kecuali Allah; hanya kepada-Nya penyerahan diri ditujukan secara mutlak.
Kepatuhan kepada yang lain bersumber dari perintah-Nya; tidak boleh patuh kepada
makhluk jika itu bertentangan dengan kepatuhan kepada-Nya. Ibrahim mengutip (6:79):
"Sesungguhnya aku menghadapkan diriku kepada Tuhan yang menciptakan langit dan bumi
dengan cenderung menuju kepada agama yang benar, dan aku bukanlah termasuk
orang-orang yang mempersekutukan Tuhan." Jawaban *aslamtu li Rabb al-'ālamīn* bukan
saja menyatakan bahwa beliau yang patuh, tetapi seluruh alam tunduk dan patuh
kepada Allah, karena Allah adalah Tuhan semesta alam. Ketundukan mereka ada yang
dengan suka rela walau tanpa pilihan, ada yang dengan suka rela walau ada pilihan
lain — seperti Nabi Ibrahim dan pengikut ajaran beliau, yakni seluruh kaum muslimin
— dan ada juga yang untuk sementara memilih tidak patuh, yakni orang-orang kafir;
tetapi itu hanya sementara, selama mereka hidup beberapa tahun di dunia ini.
Sebentar lagi, ketika nyawanya akan meninggalkan dunia ini, dia pun akan tunduk
dan patuh. Karena Allah adalah Tuhan yang kepada-Nya semua wujud patuh, wajar jika
Ibrahim, tokoh yang amat patuh itu, mewasiatkan prinsip ajaran ini kepada anak
keturunannya, termasuk Bani Isra'il — yang pada masa Nabi Muhammad saw. hingga
kini, sebagian dari mereka tidak berserah diri dan patuh kepada Allah.

**Tahlili.** Kepada Ibrahim diperintahkan agar berserah diri, mengakui keesaan Allah
dan memurnikan ketaatan hanya kepada-Nya saja. Yang dimaksud dengan "berserah diri"
di sini ialah tunduk dan patuh kepada agama Allah, agama yang sesuai dengan akal
pikiran yang disertai dengan dalil-dalil atau bukti-bukti yang nyata. Agama tersebut
akan dilanjutkan penyampaiannya oleh rasul-rasul yang datang kemudian, termasuk Nabi
Muhammad saw. Karena itu Ibrahim langsung menjawab perintah Allah tanpa menanyakan
sesuatu pun: "Aku tunduk dan patuh kepada Tuhan seluruh alam" — maksudnya, "Aku
murnikan ketaatan dan ketundukan hanya kepada Allah saja. Aku hadapkan wajahku
kepada-Nya. Ibadahku, hidupku dan matiku untuk Tuhan seluruh alam" — mengutip 6:79.

**Ringkas.** Kalau pada ayat 130 diuraikan kedudukan Nabi Ibrahim di dunia maupun di
akhirat, maka pada ayat ini diuraikan faktor yang membawa beliau ke kedudukan
tersebut. Ingatlah, wahai Nabi Muhammad, ketika Tuhan Pemelihara Nabi Ibrahim
berfirman kepadanya, Ibrahim, "Berserahdirilah!" Dia segera menjawab, "Aku tunduk,
patuh, dan berserah diri kepada Tuhan seluruh alam."

**Perbandingan.** Keempat uraian sepakat: Allah memerintahkan Ibrahim *aslim*
(berserah diri/tunduk patuh), dan Ibrahim langsung menjawab *aslamtu li Rabb
al-'ālamīn* — penyerahan diri mutlak hanya kepada Allah, Tuhan semesta alam.
Perbedaannya pada APA yang ditekankan dari jawaban itu. Hamka satu-satunya yang
menjadikan ayat ini asal-usul kata ISLAM ("Dari sinilah asal kata ISLAM itu") dan
yang menyambungnya ke sejarah Arab: lahirnya Islam sama dengan lahirnya bangsa Arab
baru, dan berhala di Hejaz hanya 4 abad sebagai penyakit dari luar. Al-Mishbah
satu-satunya yang menegaskan ajaran Ibrahim bersumber dari Allah, bukan hasil
pemikiran atau renungannya, dan yang memperluas *Rabb al-'ālamīn*: seluruh alam
tunduk patuh kepada Allah — ada yang tanpa pilihan, ada yang suka rela dengan
pilihan (Ibrahim dan kaum muslimin), dan orang kafir pun hanya sementara tidak patuh
sampai nyawanya meninggalkan dunia. Tahlili satu-satunya yang merumuskan berserah
diri sebagai tunduk kepada agama Allah yang sesuai dengan akal pikiran disertai
dalil-dalil nyata, dan yang menegaskan agama itu dilanjutkan rasul-rasul kemudian
termasuk Muhammad saw. Ringkas paling dekat dengan Al-Mishbah pada ayat ini (lihat
§5.6): kalimat pembukanya adalah parafrasa dekat kalimat pembuka Al-Mishbah.

### §5.2 — QS 2:132 (wasiat Ibrahim — dan Ya'qub — kepada anak-anaknya: jangan mati kecuali dalam keadaan muslim)

**Hamka (hlm. 307–308).** "Dan telah memesankan (pula) Ibrahim dengan itu kepada
anak-anaknya dan Ya'kub." Tatkala Ibrahim telah dekat akan wafat, dipanggilnyalah
sekalian puteranya untuk menyampaikan wasiatnya. Putera beliau yang terkenal ialah
Ismail dan Ishak — ibu Ismail ialah Hajar, isteri muda beliau; ibu Ishak ialah
Sarah. Disebut juga ada lagi isteri beliau yang ketiga, bernama Katura; dari Katura
ini beliau beroleh putera Zimram, Yoksan, Medan dan Madyan, Isbak dan Suah. Di antara
cucu-cucunya yang telah besar di waktu beliau akan wafat itu ialah Ya'kub anak
Ishak. Ya'kub pun turut hadir di kala Ibrahim akan melepaskan nafasnya yang
penghabisan. Maka kepada anak-anak dan cucu itulah beliau pesankan wasiat terakhir,
yaitu supaya mereka semuanya menyerahkan diri kepada Allah (Muslimun), jangan
mempersekutukan yang lain dengan Dia, dan jangan menyembah berhala: "Wahai
anak-anakku, sesungguhnya Allah telah memilihkan untuk kamu suatu agama. Maka
janganlah kamu mati melainkan hendaklah kamu di dalam Muslimin." Artinya, sampai
akhir hayat dikandung badan, pegang-teguhlah agama yang satu ini, agama menyerahkan
diri sepenuh dan sebulatnya kepada Allah, tidak bercabang kepada yang lain, tidak
mempersekutukan, dan tidak mengatakan bahwa Dia beranak atau diperanakkan — bahkan
sampai kamu menutup mata, hendaklah tegas pegangan kamu, yaitu: "TIADA TUHAN,
MELAINKAN ALLAH." Itulah Islam yang sejati. Itu wasiat beliau kepada Ismail yang
diakui sebagai nenek-moyang bangsa Arab, dan itu juga wasiatnya kepada Ishak, dan
kepada Ya'kub anak Ishak, yang turut hadir bersama-sama ayahnya dan paman-pamannya
di waktu neneknya akan mati. Ya'kub adalah nenek-moyang dari Bani Israil; Israil
adalah nama dari Ya'kub sendiri. Dengan memahamkan ayat-ayat ini, nyatalah bahwa di
antara Arab dengan Yahudi, yang telah bergaul di bawah kekuasaan Rasul di Madinah
di waktu itu, pada hakikatnya tidak ada perbedaan agama: keduanya, baik Arab
keturunan Ismail atau Yahudi keturunan Ya'kub, diajak supaya kembali kepada agama
nenek mereka yang di atas sekali, ayah dari Ismail dan Ishak, yaitu Ibrahim.

**Al-Mishbah (±330–331).** "Faktor yang menjadikan beliau mendapat kedudukan tinggi
di sisi Allah itu, serta ajaran yang dianutnya beliau teruskan kepada generasi
sesudah beliau. Inilah yang diuraikan oleh ayat ini: Dan Ibrahim telah
mewasiatkannya yakni *millat*/agama, atau prinsip ajaran itu kepada anak-anaknya,
yakni Isma'il, Ishaq dan saudara-saudara mereka, demikian pula Ya'qub, yang
merupakan anak Nabi Ishaq putra Nabi Ibrahim. Dia juga mewasiatkannya kepada
anak-anaknya, yakni para leluhur Bani Isra'il yang hidup pada masa Nabi Muhammad
saw." Ayat ini menunjuk kepada anak-anak Nabi Ibrahim dalam bentuk jamak — itu
berarti beliau tidak hanya memiliki dua anak, yaitu Isma'il yang ibunya Hajar dan
Ishaq yang ibunya Sarah. Dalam Perjanjian Lama: Kejadian 25 disebutkan bahwa
setelah wafatnya Sarah, Ibrahim kawin lagi dengan seorang wanita bernama Ketura;
dari istri ini lahir Zimran, Yoksan, Medan, Midian, Isybak dan Suah (D-222). Wasiat
adalah pesan yang disampaikan kepada pihak lain secara tulus, menyangkut suatu
kebaikan; biasanya wasiat disampaikan pada saat-saat menjelang kematian, karena
ketika itu interes dan kepentingan duniawi sudah tidak menjadi perhatian si pemberi
wasiat. Ibrahim berkata: "Hai anak-anakku! Sesungguhnya Allah telah memilih agama
ini bagi kamu" — maksudnya, agama ini adalah tuntunan Allah, bukan ciptaanku.
Memang banyak agama yang dikenal manusia, tetapi yang ini, yakni yang intinya
adalah penyerahan diri secara mutlak kepada-Nya, itulah yang direstui dan dipilih
oleh-Nya. "Karena itu maka janganlah kamu mati kecuali kamu dalam keadaan berserah
diri kepada-Nya yakni memeluk agama Islam." Pesan ini berarti jangan kamu
meninggalkan agama itu walau sesaat pun: kapan pun kematian datang, kamu semua
tetap menganutnya. Kematian tidak dapat diduga datangnya; jika kamu melepaskan
ajaran ini dalam salah satu detik hidupmu, jangan sampai pada detik itu kematian
datang merenggut nyawamu sehingga kamu mati tidak dalam keadaan berserah diri.
Karena itu, jangan sampai ada saat dalam hidup kamu yang tidak disertai oleh ajaran
ini.

**Tahlili.** Ibrahim dan Yakub berwasiat kepada putra-putranya — demikian juga yang
dilakukan oleh cucunya Yakub kepada putra-putranya — bahwa Allah telah memilihkan
agama yang paling baik bagi mereka dan mengingatkan mereka agar menganut agama itu
selama-lamanya, dan jangan sampai mati kecuali dalam keadaan Muslim. Agama yang
dimaksud adalah agama Islam. Allah menegaskan bahwa agama yang hak di sisi-Nya
ialah agama Islam (3:19), dan barang siapa mencari agama selain Islam, dia tidak
akan diterima, dan di akhirat dia termasuk orang yang rugi (3:85). Agama yang
dibawa Ibrahim itu terdapat pula di dalam kitab Musa (Taurat) (87:18–19), dan
ditegaskan pula pada 2:136 bahwa kaum Muslimin beriman kepada Allah dan kepada apa
yang diturunkan kepada Ibrahim, Ismail, Ishak, Yakub dan anak cucunya, dan kepada
Musa dan Isa serta nabi-nabi — "Kami tidak membeda-bedakan seorang pun di antara
mereka, dan kami berserah diri kepada-Nya." Karena itu Allah memerintahkan Nabi
Muhammad dan kaum Muslimin beriman kepada para nabi dan rasul-Nya; iman kepada para
nabi dan rasul serta apa yang dibawanya termasuk rukun iman. Dari perkataan "Ibrahim
telah mewasiatkan ..." dapat dipahami: (1) yang diwariskan itu suatu hal yang sangat
penting — berbahaya bagi kehidupan bila wasiat itu tidak dilaksanakan; karena itu
dipakai perkataan "wasiat" bukan "memerintahkan" (wasiat menunjukkan sesuatu itu
sangat penting), dan "anak-anaknya" bukan "orang lain" (berwasiat kepada anak sendiri
diharapkan lebih mungkin terlaksana); (2) yang berwasiat itu disebut Ibrahim dan
Yakub seakan perkataan itu dipisahkan — hal ini memberi pengertian bahwa yang disuruh
melaksanakan wasiat itu bukan hanya keturunan Ibrahim dan cucunya Yakub (Bani Israil)
saja, tetapi wasiat itu mencakup seluruh anak cucu Ibrahim dan seluruh kaum Muslimin,
termasuk di dalamnya keturunan Ismail (D-228).

**Ringkas.** Salah satu faktor yang membuat kedudukan Nabi Ibrahim tinggi di dunia
dan akhirat adalah Islam, yaitu penyerahan diri sepenuhnya kepada Allah. Dan Ibrahim
pun mewasiatkan ajaran penyerahan diri itu kepada anak-anaknya, Ismail dan Ishak.
Demikian pula Yakub, ia berwasiat kepada anak-anaknya, "Wahai anak-anakku!
Sesungguhnya Allah telah memilih agama penyerahan diri ini untukmu, maka janganlah
kamu mati kecuali dalam keadaan muslim yang berserah diri."

**Perbandingan.** Keempat uraian sepakat: Ibrahim mewasiatkan ajaran penyerahan diri
(Islam) kepada anak-anaknya, dan Ya'qub pun berwasiat serupa kepada anak-anaknya:
Allah telah memilih agama ini, maka janganlah mati kecuali dalam keadaan muslim.
Perbedaannya justru pada SIAPA Ya'qub di sini dan pada APA isi wasiat itu — lihat
§5.7.1 (pluralitas terpenting). Hamka satu-satunya yang menempatkan Ya'qub sebagai
cucu yang HADIR menerima wasiat Ibrahim di saat wafatnya (bersama ayahnya Ishak dan
paman-pamannya), dan yang merinci istri ketiga Katura beserta keenam puteranya —
serta satu-satunya yang menegaskan Arab (keturunan Ismail) dan Yahudi (keturunan
Ya'qub) pada hakikatnya tidak berbeda agama karena sama-sama diajak kembali kepada
Ibrahim. Al-Mishbah satu-satunya yang mendefinisikan wasiat (pesan tulus tentang
kebaikan, biasanya menjelang kematian ketika kepentingan duniawi sudah tidak menjadi
perhatian), yang menegaskan agama itu tuntunan Allah "bukan ciptaanku", dan yang
memaknai larangan mati kecuali muslim sebagai: jangan tinggalkan agama itu walau
sesaat pun, karena kematian tidak dapat diduga. Tahlili satu-satunya yang membuktikan
agama yang dimaksud adalah Islam dengan rangkaian dalil (3:19, 3:85, 87:18–19,
2:136), yang menganalisis kata "wasiat" vs "memerintahkan" dan "anak-anaknya" vs
"orang lain", dan yang menegaskan cakupan wasiat itu seluruh kaum Muslimin termasuk
keturunan Ismail. Ringkas paling dekat dengan Al-Mishbah pada ayat ini (lihat §5.6):
kalimat pembuka tentang "faktor kedudukan tinggi" dan penyebutan Ismail dan Ishak
sebagai penerima wasiat.

### §5.3 — QS 2:133 (apakah kamu menyaksikan wasiat Ya'qub menjelang maut? jawaban anak-anaknya: kami menyembah Tuhan Yang Maha Esa)

**Hamka (hlm. 308–310).** "Atau apakah kamu menyaksikan, seketika telah dekat kepada
Ya'kub kematian, tatkala dia berkata kepada anak-anaknya: Apakah yang akan kamu
sembah sepeninggalku?" — suatu pertanyaan yang bersifat pengingkaran, dihadapkan
kepada orang Yahudi ataupun Nasrani, yang mengatakan bahwa Ismail atau Ya'kub
adalah pemeluk agama Yahudi ataupun agama Nasrani. Maksudnya: apakah kamu tahu benar
apa wasiat Ya'kub kepada anak-anaknya? Tidak lain wasiat itu menanyakan apakah atau
siapakah yang akan kamu sembah kalau aku telah meninggal dunia. Jawaban
anak-anaknya: "Mereka menjawab: Kami akan menyembah Tuhan engkau dan Tuhan
bapa-bapamu Ibrahim dan Ismail dan Ishak, yaitu Tuhan Yang Tunggal, dan kepadaNyalah
kami akan menyerah diri." Jawaban itu tidak berubah sedikit jua pun dari apa yang
mereka pegang teguh selama ini, yaitu agama ayah dan datuk-nenek mereka: tidak ada
Tuhan yang lain melainkan Allah, dan tempat menyerahkan diri hanya Allah itu pula —
dan itulah yang disebut dalam bahasa Arab: ISLAM. Hamka melanjutkan dengan
pertanyaan-pertanyaan retoris kepada Ahlul-Kitab, terutama Yahudi yang banyak
berdiam di Madinah ketika ayat turun (dan termasuk juga Nasrani): apakah mereka
menyaksikan ada kata lain dan wasiat yang lain daripada Ya'kub? Adakah jawaban
anak-anaknya, termasuk Nabi Yusuf, yang mengatakan mereka akan bertuhan kepada yang
selain Allah? Dapatkah mereka mengemukakan kesaksian bahwa Ya'kub meninggalkan
wasiat agar mereka menukar agama menjadi Yahudi atau Nasrani? Baik dari segi akal
budi, mereka tidak akan dapat mengemukakan kesaksian yang demikian. Di dalam Kitab
Perjanjian Lama, Kitab Kejadian, Fasal 48 dan 49 memang ada tertulis panjang-lebar
wasiat-wasiat Ya'kub kepada anak-anaknya ketika dia akan meninggalkan dunia — tetapi
di sana tidak bertemu bunyi wasiat seperti dalam al-Qur'an ini; di Fasal 49 hanya
bertemu wasiat tentang kedudukan anak-anak, cucu dan keturunannya di belakang hari.
Namun apabila dibaca sejak timbulnya Nabi Ibrahim (dahulunya Abraham) dalam Kitab
Kejadian Fasal 12, sampai lahirnya Ismail dan Ishak, dan kehidupan Ya'kub dan Yusuf,
tidak lain daripada agama datuk mereka Ibrahim. Maka kalau dalam ayat-ayat Kitab
yang terdahulu itu sebab aslinya tidak ada lagi, tidak begitu jelas dasar agama
Ibrahim itu, datanglah al-Qur'an menjelaskan bahwa agama itu Islam namanya, yaitu
penyerahan diri, dan Tuhan itu ialah Allah, yang tiada bersekutu dengan yang lain.
Hamka menambahkan penjelasan Hud 11:71: beberapa zending Kristen yang belum
mendalami bahasa Arab mencoba menyalahkan al-Qur'an karena memahamkan *min warā'i
Isḥāq Ya'qūb* sebagai Sarah akan beranak lagi sesudah Ishak, ialah Ya'qub — padahal
maksudnya Ishak kelak berputera Ya'qub sebagai turunan Ibrahim. Ayat 133 ini memberi
keterangan lebih jelas: jawaban anak-anak Ya'qub menyebut "Tuhan bapa-bapamu Ibrahim
dan Ismail dan Ishak" — Ishak bukanlah saudara Ya'qub, melainkan bapanya; sebagaimana
Ismail dan Ibrahim adalah bapa-bapanya juga. Kalau dalam ayat ini Ismail disebutkan
bapanya pula, sama sajalah dengan kebiasaan bahasa Melayu (Indonesia) sendiri yang
menyebutkan paman (saudara ayah) sebagai bapa juga: saudara ayah yang sulung disebut
bapa tua, yang bungsu bapa kecil (pak cik/pak bungsu); Ibrahim disebutnya juga
bapanya, sesuai bahasa Inggris *grandfather* atau Belanda *grootvader*; dalam bahasa
Arab, sejak ayah kandung, lalu nenek, lalu datuk-nenek yang di atas disebut bapa-bapa
(D-221).

**Al-Mishbah (±331–333).** "Adakah kamu hadir ketika Ya'qub kedatangan (tanda-tanda)
maut, ketika ia berkata kepada anak-anaknya?" Tentu saja tidak! Mengapa Allah
memerintahkan bertanya tentang kehadiran mereka, bukan bertanya tentang adakah pesan
yang tercantum dalam kitab suci mereka? Ini karena dalam Taurat maupun Injil — dalam
bentuknya yang sekarang pun — tidak ditemukan perintah mempersekutukan Allah,
sehingga tidak ada alasan lain yang dapat diajukan oleh mereka yang enggan menyembah
Allah Yang Maha Esa, kecuali bahwa mereka sendiri yang pernah mendengarnya langsung.
Mengapa yang ditanyakan adalah kehadiran mereka pada saat-saat kedatangan
tanda-tanda kematian? Karena ketika itulah saat-saat terakhir dalam hidup, saat
perpisahan, sehingga tidak ada wasiat lain sesudahnya, dan saat itulah biasanya dan
hendaknya wasiat penting disampaikan. Ya'qub adalah putra Nabi Ishaq; dia digelar
Isra'il dan dialah kakek Bani Isra'il. Beliau wafat tahun 989 SM dan dikuburkan
bersama kakeknya Ibrahim dan ayahnya Ishaq di al-Khalil, tepi barat sungai Yordan
(D-223). Selanjutnya ayat menjelaskan wasiat itu dalam bentuk yang sangat
meyakinkan: mereka ditanya oleh Ya'qub, lalu setelah mereka sendiri menjawab,
jawaban itulah yang merupakan wasiat Ya'qub: "Apa yang kamu sembah sepeninggalku?"
Mengapa redaksi pertanyaan itu berbunyi "apa" dan bukan "siapa" yang kamu sembah?
Karena kata "apa" dapat mencakup lebih banyak hal dari kata "siapa": bukankah ada
orang Yahudi dan selainnya yang menyembah makhluk tak berakal? Orang Yahudi pernah
menyembah anak sapi, yang lainnya menyembah berhala, ada lagi yang menyembah bintang,
matahari, dan lain-lain (D-224). Mereka menjawab: "Kami kini dan akan datang,
terus-menerus menyembah Tuhanmu dan Tuhan nenek moyangmu yaitu Ibrahim, dan putra
Nabi Ibrahim dan lagi pamanmu yang sepangkat dengan ayahmu yaitu Isma'il dan juga
ayah kandungmu wahai ayah kami Nabi Ya'qub, yaitu Ishaq." Anak-anak Ya'qub yang
dimaksud adalah yang digelar al-Qur'an dengan *al-asbath*, mereka ada dua belas suku
dari empat orang ibu; dalam Perjanjian Lama I Tawarikh 2 nama-nama mereka dan ibu
masing-masing disebutkan satu persatu. Jawaban mereka amat gamblang: untuk
menghilangkan kesan bahwa Tuhan yang mereka sembah itu dua atau banyak tuhan —
karena sebelumnya mereka berkata, Tuhanmu dan Tuhan nenek moyangmu — ucapan mereka
dilanjutkan dengan penjelasan bahwa (yaitu) Tuhan Yang Maha Esa dan kami hanya tunduk
patuh kepada-Nya, bukan kepada selain-Nya siapa pun dia.

**Tahlili.** Ayat ini diarahkan kepada orang Yahudi, ketika mereka bertanya kepada
Rasulullah saw, "Tidakkah engkau mengetahui bahwa Yakub di hari-hari menghadapi
kematiannya mewasiatkan kepada putra-putranya agar memeluk agama Yahudi? Maka
turunlah ayat ini yang membantah ucapan mereka itu." Ayat ini menentang kebenaran
ucapan orang-orang Yahudi: mengapa mereka berani mengucapkan yang demikian? Apakah
mereka hadir ketika Yakub berwasiat, sehingga mereka mengatakan Yakub beragama
Yahudi atau Nasrani? Tidak, mereka tidak menghadirinya; karena itu janganlah
mengada-ada, mengatakan sesuatu yang tidak ada, seperti mengatakan Ibrahim beragama
Yahudi atau Nasrani, dan sebagainya. Yang diwasiatkan Yakub kepada putranya ialah
agar mereka menyembah Allah, Tuhan Yang Maha Esa, agar mereka menganut agama Islam,
agama yang dianut Ibrahim, Ismail, Ishak, Yakub, Isa dan yang dianut para nabi.

**Ringkas.** Orang-orang Yahudi berkata kepada Rasulullah, "Tidakkah engkau tahu
bahwa Yakub — yang juga disebut Israil — menjelang kematiannya berwasiat kepada
anak-anaknya untuk memeluk agama Yahudi?" Untuk menjawab hal itu Allah menurunkan
ayat ini. Apakah kamu menjadi saksi saat maut akan menjemput Yakub, ketika dia
berkata kepada anak-anaknya, "Apa yang kamu sembah sepeninggalku?" Tentu
orang-orang Yahudi itu tidak menyaksikannya, sehingga ucapan mereka hanya dusta
belaka. Menjawab pertanyaan Nabi Yakub, mereka, yakni anak-anak Nabi Yakub,
menjawab, "Kami akan menyembah Tuhanmu dan Tuhan nenek moyangmu yaitu Ibrahim,
Ismail, dan Ishak, yaitu Tuhan Yang Maha Esa, dan kami hanya berserah diri
kepada-Nya." (Lihat: Surah Ali Imran/3:84) (D-230).

**Perbandingan.** Keempat uraian sepakat: ayat ini membantah klaim Yahudi bahwa
Ya'qub menjelang wafat mewasiatkan agama Yahudi — mereka tidak hadir menyaksikannya,
dan jawaban anak-anak Ya'qub justru sebaliknya: kami akan menyembah Tuhanmu dan
Tuhan nenek moyangmu (Ibrahim, Ismail, Ishaq), Tuhan Yang Maha Esa, dan kami hanya
berserah diri kepada-Nya. Perbedaannya pada ALASAN bantahan dan pada penjelasan
kata-katanya. Hamka satu-satunya yang memeriksa Kitab Kejadian 48–49 (wasiat Ya'qub
di sana hanya tentang kedudukan keturunan, bukan tentang agama seperti dalam
al-Qur'an) dan yang menjelaskan Hud 11:71 (*min warā'i Isḥāq Ya'qūb*) serta sebutan
"bapa" untuk Ismail lewat kebiasaan bahasa Melayu (paman = bapa) dan Inggris/Belanda
(*grandfather/grootvader*). Al-Mishbah satu-satunya yang menjelaskan MENGAPA yang
ditanyakan adalah kehadiran (karena Taurat/Injil sekarang pun tidak memerintahkan
syirik, sehingga satu-satunya alasan mereka hanyalah klaim mendengar langsung),
MENGAPA saat menjelang maut (saat terakhir, tidak ada wasiat sesudahnya), dan MENGAPA
pertanyaan memakai "apa" bukan "siapa" (cakupan "apa" lebih luas: anak sapi, berhala,
bintang, matahari); serta yang mencatat Ya'qub wafat 989 SM dan dikuburkan di
al-Khalil (D-223) dan anak-anaknya sebagai *al-asbath* dua belas suku dari empat ibu.
Tahlili satu-satunya yang menyebut turunnya ayat sebagai bantahan langsung atas
pertanyaan Yahudi kepada Rasulullah dan yang memperluas larangan mengada-ada sampai
kepada klaim Ibrahim beragama Yahudi/Nasrani. Ringkas paling dekat dengan Al-Mishbah
pada ayat ini (lihat §5.6): kalimat pembuka tentang pertanyaan Yahudi dan penegasan
"Tentu … tidak menyaksikannya".

### §5.4 — QS 2:134 (umat yang telah lalu; masing-masing dibalas menurut usahanya; nasab tidak menolong)

**Hamka (hlm. 310–311).** "Mereka itu adalah ummat yang telah lampau." Setelah
ayat-ayat di atas menguraikan panjang-lebar dari hal Nabi Ibrahim, Nabi Ismail dan
Nabi Ishak dan menurunkan Bani Israil, menjadi kebanggaanlah pada ummat keturunan
mereka yang mendengar ayat-ayat ini, apabila nenek-moyang mereka diperkatakan.
Memang nama-nama yang mulia itu telah meninggalkan bekas sejarah yang baik, tetapi
mereka sekarang sudah tak ada lagi. Memang keturunan Ibrahim, dari Bani Ismail dan
Bani Israil adalah pendukung ajaran Ketuhanan yang murni, yaitu pengakuan atas
keesaan Tuhan, tetapi hanya tinggal riwayat: "Mereka akan beroleh apa yang telah
mereka usahakan." Segala usaha mereka, perjuangan mereka, suka dan duka mereka
dalam menegakkan kepercayaan kepada Allah Yang Maha Esa itu, yang tidak bersekutu
yang lain dengan Dia, tidaklah lepas dari tilikan Tuhan Allah. "Dan kamupun akan
beroleh (pula) hasil dari apa yang kamu usahakan." Tidaklah kamu yang datang di
belakang ini akan mendapat pahala dari hasil usaha ummat yang telah lampau itu.
Tidak pada tempatnya kamu membanggakan hasil usaha ummat yang telah lampau itu, yang
telah istirahat di alam kubur, sedang kamu tidak berusaha melanjutkannya. Kamu baru
akan mendapat pahala kalau kamu membuat usaha sendiri pula. "Dan tidaklah kamu akan
diperiksa dari hal apa yang telah mereka kerjakan." Salah atau benar hasil usaha
orang yang telah terdahulu itu tidaklah ada sangkut-pautnya dengan kamu yang datang
di belakang; barulah mendapat pahala pula kalau kamu menghasilkan pekerjaan yang
baik. Dan kalau sisa peninggalan dari orang yang telah terdahulu itu salah, tidak
perlu kamu cela dan nista, sebab yang berdosa bukanlah kamu, melainkan mereka
sendiri. Kalau kamu pandang perbuatan mereka itu salah, jauhilah kesalahan semacam
itu dan jangan sampai terulang lagi — karena kalau kamu ulang lagi, kamu pula yang
akan berdosa karena salahmu. "Karena pentingnya peringatan ayat ini, kelak akan
diperingatkan lagi, dalam kata yang serupa, berupa ayat 141."

**Al-Mishbah (±333–334).** "Setelah kandungan ayat yang lalu menegaskan bahwa
sebenarnya Bani Isra'il telah melanggar wasiat para leluhur mereka dan telah
menyembah selain Tuhan mereka, karena jawaban yang pasti dari pertanyaan di atas
adalah: 'Kami tidak menyaksikan dan tidak juga mereka patuh', maka ayat ini
menjelaskan bahwa itu adalah umat yang telah berlalu lama sekali sebelum kamu.
Kalian tidak mungkin menyaksikannya. Selanjutnya karena amalan dan kepercayaan
mereka berbeda dengan kepercayaan leluhur mereka, ayat ini melanjutkan bahwa,
baginya yakni para leluhur itu apa yang telah diusahakannya yaitu keyakinan yang
tulus, kepatuhan kepada Allah dan keikhlasan menyembah-Nya dan bagi kamu apa yang
sudah kamu usahakan, dari aneka kedurhakaan kalian. Mereka tidak akan dimintai
pertanggungan jawab atas amalan-amalan kamu dan kamu pun tidak akan diminta
pertanggungan jawab tentang apa yang telah mereka kerjakan." Al-Mishbah melanjutkan:
"Itu adalah umat yang telah berlalu. Kalau pandangan kita tentang mereka berbeda,
maka biarlah demikian, karena bagi umat itu apa yang telah diusahakannya. Mereka
akan mendapatkan ganjaran dan balasan amal-amal mereka dan kamu pun demikian, bagi
kamu apa yang sudah kamu usahakan, dan atas dasarnya kamu akan memperoleh balasan,
dan kamu wahai Muhammad bahkan siapa pun selain mereka tidak akan diminta
pertanggungan jawab tentang apa yang telah mereka kerjakan." Kata *ummah*/umat
adalah semua kelompok yang diikat oleh satu persamaan — ikatan persamaan apa pun
yang menyatukan makhluk hidup, manusia atau binatang, seperti jenis, suku, bangsa,
ideologi, atau agama — maka ikatan itu telah menjadikan mereka satu umat. Bahkan
Nabi Ibrahim — sendirian — yang menyatu dalam dirinya sekian banyak sifat terpuji,
dinamai oleh al-Qur'an sebagai satu umat (16:120). Nabi Ibrahim, Isma'il, Ishaq dan
Ya'qub serta anak-anak mereka yang diikat oleh kesamaan akidah tauhid adalah satu
umat. Mereka telah meninggalkan pentas dunia ini; yang hidup dewasa ini dipersilakan
memilih masuk ke dalam kelompok mereka atau berada di luarnya — masing-masing akan
mempertanggungjawabkan pilihannya. "Ayat ini juga memberi isyarat bahwa garis
keturunan yang menghubungkan orang-orang Yahudi sampai kepada Ya'qub dan Ibrahim
tidak akan berguna buat mereka. Ini karena amal perbuatan mereka tidak sesuai dengan
amal perbuatan nabi-nabi itu dan masing-masing akan diberi balasan berdasar amal,
bukan berdasar garis keturunan." (D-225.)

**Tahlili.** Ayat ini mengisyaratkan umat-umat yang dahulu dan perbuatan mereka,
yaitu umat Nabi Ibrahim dan nabi-nabi yang didoakannya, yang telah diterangkan pada
ayat sebelum ini. Ayat ini menegaskan bahwa manusia itu dinilai dan dibalas
berdasarkan amalnya, tidak seorang pun yang dapat menolong mereka selain Allah.

**Ringkas.** Mereka itulah umat yang telah lalu, jauh sebelum kamu, yang tidak kamu
saksikan. Mereka berpegang teguh pada wasiat itu, sedangkan kamu, wahai kaum Yahudi,
tidak. Oleh karena itu, baginya, yakni para leluhurmu, apa yang telah mereka
usahakan berupa keyakinan yang tulus dan bagimu apa yang telah kamu usahakan dengan
mengikuti hawa nafsumu. Mereka tidak ditanya tentang apa yang kamu lakukan, dan kamu
pun tidak akan diminta (pertanggungjawaban) tentang apa yang dahulu mereka kerjakan.

**Perbandingan.** Keempat uraian sepakat: umat itu (Ibrahim, Ya'qub, dan keturunannya)
telah berlalu; mereka mendapat balasan atas usaha mereka, kamu mendapat balasan atas
usahamu, dan kamu tidak akan dimintai pertanggungjawaban atas perbuatan mereka.
Perbedaannya pada SIAPA "umat" itu dan APA konsekuensinya. Hamka satu-satunya yang
menekankan sisi kebanggaan keturunan yang sia-sia (tidak pada tempatnya membanggakan
hasil usaha umat yang telah lampau sedang kamu tidak berusaha melanjutkannya) dan
sisi yang sebaliknya: peninggalan mereka yang salah tidak perlu dicela — yang
berdosa mereka sendiri; jauhi saja kesalahannya agar tidak terulang — serta
satu-satunya yang mencatat ayat ini akan diulangi serupa pada ayat 141. Al-Mishbah
satu-satunya yang mendefinisikan *ummah* secara luas (kelompok apa pun yang diikat
satu persamaan, manusia atau binatang; Ibrahim sendirian pun dinamai satu umat,
16:120), yang menegaskan pilihan bagi yang hidup kini (masuk ke kelompok mereka
atau berada di luarnya), dan yang menarik isyarat bahwa garis keturunan Yahudi sampai
kepada Ya'qub dan Ibrahim tidak berguna karena amal mereka tidak sesuai dengan amal
para nabi itu. Tahlili paling ringkas: hanya menegaskan manusia dinilai dan dibalas
berdasarkan amalnya, tidak seorang pun dapat menolong mereka selain Allah. Ringkas
paling dekat dengan Al-Mishbah pada ayat ini (lihat §5.6): "jauh sebelum kamu, yang
tidak kamu saksikan" dan "keyakinan yang tulus" adalah gema dekat Al-Mishbah,
ditambah penegasan sendiri "mereka berpegang teguh pada wasiat itu, sedangkan kamu,
wahai kaum Yahudi, tidak".

### §5.5 — QS 2:135 (ajakan "jadilah Yahudi atau Nasrani"; jawaban: agama Ibrahim yang lurus)

**Hamka (hlm. 312–313).** "Dan mereka berkata: Menjadilah kamu Yahudi, atau Nasrani
supaya kamu dapat petunjuk." Orang Yahudi berkata, masuklah ke dalam agama Yahudi
supaya kamu mendapat petunjuk; orang Nasrani pun berkata begitu pula. Sekarang
setelah dijelaskan duduk perkara, yaitu bahwa yang ditegakkan oleh Muhammad adalah
agama Nabi Ibrahim, menyerah diri dengan segala tulus-ikhlas kepada Allah, dan agama
itu jauh terlebih dahulu daripada apa yang dinamakan agama Yahudi atau apa yang
dinamakan agama Nasrani, dapatlah disambut seruan mereka itu: "Katakanlah: Bahkan
agama Ibrahim yang lurus." Agama Ibrahim adalah agama yang lurus — demikian kita
artikan kalimat *Hanif*. Kadang-kadang diartikan orang juga *condong*, sebab kalimat
itu pun mengandung arti condong: maksudnya satu lurus menuju Tuhan, atau condong
hanya kepada Tuhan, tidak membelok kepada yang lain. Sebab itu di dalamnya terkandung
juga makna Tauhid. Itulah agama Nabi Ibrahim: "Dan bukanlah dia dari orang-orang
yang musyrik." Oleh sebab agama Nabi Ibrahim adalah lurus kepada Allah dan Ibrahim
itu sendiri bukanlah seorang yang mempersekutukan Allah dengan yang lain, dan itu
agama yang kami pegang, perlu apa lagi kami masuk ke dalam agama Yahudi atau agama
Nasrani. Sebab kalau kedua agama itu berasal lurus pula, tidak mempersekutukan Tuhan
dengan yang lain, perlu apa lagi masuk ke dalam agama yang dua itu, padahal dia pun
timbul jauh kemudian di belakang Nabi Ibrahim. Dan kalau pemuka kedua agama itu
mengatakan bahwa agama mereka memang agama Nabi Ibrahim juga — mengapa setengah
Yahudi mengatakan bahwa Uzair anak Allah? Atau mengapa Nasrani mengatakan Almasih
anak Allah? Bukankah itu telah musyrik? Atau dapatkah mereka mengemukakan
bukti-bukti bahwa agama Nabi Ibrahim itu memang agama musyrik? Di Kitab yang mana
terdapatnya? Orang Yahudi niscaya tidak akan dapat mengemukakan itu dari Taurat,
walaupun catatan yang kemudian yang mereka namai Taurat itu. Dan orang Nasrani pun
ketika mempertahankan pendirian bahwa Almasih anak Allah, bukanlah dari nash yang
terang dari Injil, melainkan dengan berbagai tafsiran yang sangat jauh di belakang.
Kalau pihak mereka mengatakan bahwa masuk Yahudi atau Nasranilah yang akan dapat
petunjuk dari Tuhan, timbullah pertanyaan: apakah mengikut Nabi Ibrahim tidak
mendapat petunjuk? Sebab itu mereka harus menjelaskan apa kelebihan agama mereka.
Kalau Yahudi mengatakan kelebihannya ialah karena selain dari Taurat mereka pun
telah mempunyai Kitab tambahan yang bernama Talmud, yaitu kumpulan peraturan-peraturan
yang telah dibuat jauh terkemudian daripada wafatnya Nabi Musa, teranglah bahwa
Yahudi bukan lagi suatu agama yang memberikan jaminan petunjuk Allah, melainkan
pindah daripada petunjuk Allah kepada peraturan-peraturan yang disusun oleh
Kahin-kahin dan Ahbar mereka (D-227).

**Al-Mishbah (±334–336).** "Ayat ini dapat dinilai berhubungan dengan ayat 130 surah
ini yaitu firman-Nya: 'Tidak ada yang benci kepada agama Ibrahim, melainkan orang
yang memperbodoh dirinya sendiri' yakni ketika al-Qur'an mencela mereka karena enggan
mengikuti ajaran Islam yang diwasiatkan oleh Nabi Ibrahim dan leluhur Bani Isra'il,
maka kecaman dilanjutkan oleh ayat ini dengan menjelaskan keangkuhan mereka ketika
masing-masing menyatakan bahwa hanya agama Yahudi atau agama Nasrani yang benar
sedang selainnya keliru dan sesat dan karena itu masing-masing dan dengan gaya
perintah menyatakan, 'jadilah penganut Yahudi.'" Al-Biqa'i berpendapat bahwa ayat ini
berhubungan dengan ucapan-ucapan mereka yang telah diungkap oleh ayat-ayat yang
lalu, antara lain ayat 111 yang menyatakan "Sekali-kali tidak akan masuk surga
kecuali orang-orang (yang beragama) Yahudi atau Nasrani" (D-226). Dari sini — menurut
al-Biqa'i — mereka, yakni orang Yahudi berkata, wahai umat Islam, jadilah penganut
agama atau cara dan pandangan hidup orang Yahudi, dan orang Nasrani juga berkata
jadilah penganut agama atau cara hidup orang Nasrani. "Menjadi Yahudi atau Nasrani
tidak harus dalam arti menganut agama mereka, tetapi cukup menganut pandangan hidup
atau mengikuti tata-cara kehidupan mereka, dalam bidang ekonomi, sosial budaya, dan
sebagainya. Dengan demikian, walaupun orang Yahudi tidak mengajak pihak lain untuk
memeluk agamanya, tetapi ajakan untuk mengikuti cara hidup mereka sungguh amat jelas.
Rasul saw. bersabda: 'Kamu akan mengikuti jalan hidup orang-orang sebelum kamu,
sejengkal demi sejengkal, sehasta demi sehasta, sampai jika mereka masuk ke lubang
biawak, kalian pun ikut masuk.' Yang beliau maksud dengan 'orang-orang sebelum kamu'
adalah orang Yahudi dan Nasrani." Menghadapi ajakan itu, Allah mengajarkan jawaban
kepada Nabi-Nya: Katakanlah "Tidak! Tetapi kami mengikuti agama Ibrahim yang
*hanif*." Kata *hanif* biasa diartikan lurus atau cenderung kepada sesuatu. Kata ini
pada mulanya digunakan untuk menggambarkan telapak kaki dan kemiringannya kepada
telapak pasangannya: yang kanan condong ke arah kiri, dan yang kiri condong ke arah
kanan. Ini menjadikan manusia dapat berjalan dengan lurus. Kelurusan itu menjadikan
si pejalan tidak mencong ke kiri, tidak pula ke kanan. Ajaran Nabi Ibrahim adalah
*hanif*, tidak bengkok, tidak memihak kepada pandangan hidup orang-orang Yahudi yang
mengajak umat Islam menganut pandangan mereka, dan tidak juga mengarah kepada agama
Nasrani yang penganutnya juga mengajak kaum muslimin. Para rasul diutus Allah untuk
meluruskan yang miring, atau yang bengkok, dalam pandangan manusia. Yang melakukan
pelurusan itu adalah Nabi Ibrahim yang dihormati oleh penganut agama Yahudi dan
Nasrani. Oleh karena itu, sangat pada tempatnya bahwa Allah menjadikan beliau sebagai
titik temu. Apalagi semua mengakui — paling tidak dengan lisan — tentang Keesaan
Allah, sedangkan Nabi Ibrahim bukanlah dari golongan orang musyrik. "Pernyataan
terakhir ini yang menafikan bahwa Nabi Ibrahim bukan orang musyrik, agaknya sengaja
ditekankan agar orang-orang musyrik Mekah yang juga mengaku pengikut Nabi Ibrahim
tidak menjadikan kandungan ayat ini sebagai pembenaran bagi mereka."

**Tahlili.** *Hanif* berarti "lurus," tidak cenderung kepada yang batil. "Agama yang
hanif ialah agama yang benar, agama yang dapat mencapai jalan yang benar, jalan untuk
kebahagiaan di dunia dan akhirat. Bahkan agama yang belum dicampuri oleh sesuatu pun
dan tidak bergeser sedikit pun dari asalnya." Ayat ini seolah-olah menyuruh
Rasulullah mengatakan: "Hai orang Yahudi, Nasrani dan musyrik Mekah, kami tidak
mengikuti agamamu. Di dalamnya tidak ada petunjuk ke jalan yang benar dan karena
agama itu telah banyak dicampuri oleh tangan-tangan manusia, tetapi kami akan
mengikuti agama Ibrahim yang kamu bangga-banggakan itu, karena di dalam agama itu
memurnikan ketaatan hanya kepada Allah saja, dan karena agama itu belum dicampuri
oleh tangan manusia sedikit pun." Disebut "kaum Muslimin mengikuti agama Ibrahim
yang hanif" adalah untuk menyadarkan orang-orang Yahudi dan Nasrani dari perbuatan
mereka: mereka menyatakan keturunan Ibrahim, tetapi mereka tidak bersikap, berbudi
pekerti dan berpikir seperti Ibrahim. Mereka menyatakan pengikut agama Ibrahim,
tetapi mereka telah mengubah-ubahnya, dan tidak memeliharanya seperti yang dilakukan
Ibrahim. Dari ayat ini dapat dipahami bahwa Allah mengingatkan umat Muhammad agar
selalu waspada terhadap agama mereka, dan selalu berpedoman kepada Al-Qur'an dan
sunah Nabi, jangan sekali-kali mengikuti hawa nafsu sehingga berani mengubah,
menambah dan mengurangi agama Allah. Dari perkataan "dan bukanlah dia (Ibrahim) dari
golongan orang-orang musyrik" dapat dipahami bahwa agama Ibrahim adalah agama
Tauhid, agama yang mengakui keesaan dan kekuasaan Allah (mengutip 22:26).

**Ringkas.** Ayat ini erat hubungannya dengan ayat 130 ketika Al-Qur'an mencela mereka
yang enggan memeluk Islam. Kecaman itu kini dilanjutkan. Dan mereka, orang-orang
Yahudi dan Nasrani, berkata, "Jadilah kamu penganut Yahudi atau penganut Nasrani,
niscaya kamu mendapat petunjuk." Ini artinya mereka tidak hanya berhenti pada
perbuatan sesat mereka, tetapi juga mengajak orang lain untuk sesat bersama mereka.
Katakanlah, wahai Muhammad, "Tidak! Kami tidak akan mengikutimu! Tetapi kami
mengikuti agama Nabi Ibrahim yang lurus dan dia tidak termasuk golongan orang yang
mempersekutukan Tuhan."

**Perbandingan.** Keempat uraian sepakat: Yahudi dan Nasrani masing-masing mengajak
kaum Muslimin masuk agama mereka dengan janji petunjuk; jawaban yang diajarkan Allah
adalah menolak dan mengikuti agama Ibrahim yang *hanif* (lurus), dan Ibrahim bukan
musyrik. Perbedaannya pada SIAPA yang berkata apa dan APA arti *hanif* serta "menjadi
Yahudi/Nasrani" itu. Hamka satu-satunya yang mengartikan *hanif* sebagai lurus
menuju Tuhan ATAU condong hanya kepada Tuhan (di dalamnya terkandung makna Tauhid),
dan yang membalas ajakan itu dengan pertanyaan balik yang panjang: kalau agama mereka
memang agama Ibrahim juga, mengapa Yahudi mengatakan Uzair anak Allah dan Nasrani
mengatakan Almasih anak Allah — bukankah itu musyrik? — serta satu-satunya yang
menyebut Talmud sebagai kitab tambahan Yahudi yang memindahkan mereka dari petunjuk
Allah kepada peraturan Kahin dan Ahbar (D-227). Al-Mishbah satu-satunya yang
mengaitkan ayat ini dengan 2:130 (kecaman dilanjutkan) dan — melalui al-Biqa'i —
dengan 2:111, yang menjelaskan *hanif* lewat gambaran telapak kaki (kanan condong
ke kiri, kiri condong ke kanan, sehingga pejalan berjalan lurus), dan yang memperluas
"menjadi Yahudi atau Nasrani" menjadi sekadar mengikuti cara dan pandangan hidup
mereka (ekonomi, sosial budaya) — disertai hadis "sejengkal demi sejengkal … lubang
biawak" — serta satu-satunya yang menjelaskan penekanan "Ibrahim bukan musyrik"
sebagai penangkal bagi musyrik Mekah yang juga mengaku pengikut Ibrahim. Tahlili
satu-satunya yang merumuskan *hanif* sebagai agama yang belum dicampuri oleh sesuatu
pun dan tidak bergeser sedikit pun dari asalnya, dan yang menarik peringatan agar umat
Muhammad waspada dan berpedoman kepada Al-Qur'an dan sunah, jangan mengubah,
menambah, dan mengurangi agama Allah. Ringkas paling dekat dengan Al-Mishbah pada
ayat ini (lihat §5.6): kalimat pembukanya adalah parafrasa dekat kalimat pembuka
Al-Mishbah, ditambah penegasan sendiri bahwa mereka "tidak hanya berhenti pada
perbuatan sesat mereka, tetapi juga mengajak orang lain untuk sesat bersama mereka".

### §5.6 — Pola Kemenag ringkas terhadap Al-Mishbah (D-216)

**Temuan: pola "ringkas = parafrasa dekat Al-Mishbah" KEMBALI PENUH pada rentang ini
— 5/5 TURUNAN DEKAT (SEBAGIAN).** Setelah KEMBALI SEBAGIAN hanya pada 2:129 dan
PUTUS LAGI pada 2:126, 2:127, 2:128, dan 2:130, pada 2:131–135 ringkas kembali dekat
dengan Al-Mishbah pada kelima ayat. Klasifikasi mengikuti skala dossier sebelumnya:
TURUNAN DEKAT (SEBAGIAN) = satu-dua unsur pokok Al-Mishbah dibawa hampir
verbatim/parafrasa dekat, tetapi materi khas Al-Mishbah yang lain mayoritas absen;
CAMPURAN = kerangka/frasa kunci sejajar tetapi materi khas Al-Mishbah mayoritas absen
tanpa unsur pokok yang dibawa dekat. Pada rentang ini tidak ada ayat yang CAMPURAN
dan tidak ada yang VERBATIM PENUH (tidak ada satu pun ayat yang ringkasnya menyalin
satu paragraf penuh Al-Mishbah seperti 2:122).

- **2:131 — TURUNAN DEKAT, SEBAGIAN (kembali).** Unsur pokok yang dibawa:
  Al-Mishbah: "Setelah ayat yang lalu menguraikan kedudukan beliau di dunia dan di
  akhirat, maka ayat ini menguraikan faktor yang mengantarnya mencapai kedudukan
  tersebut yakni kepatuhan kepada Allah" → ringkas: "Kalau pada ayat 130 diuraikan
  kedudukan Nabi Ibrahim di dunia maupun di akhirat, maka pada ayat ini diuraikan
  faktor yang membawa beliau ke kedudukan tersebut" — parafrasa dekat, struktur dan
  kata kunci ("kedudukan … di dunia … di akhirat … faktor … membawa/mengantar …
  ke kedudukan tersebut") sama. Juga "Dia segera menjawab" sejajar dengan Al-Mishbah
  "langsung menyambutnya". Materi khas Al-Mishbah yang absen pada ringkas: ajaran
  Ibrahim bersumber dari Allah, bukan hasil pemikiran/renungannya; seluruh alam
  tunduk patuh (tiga macam ketundukan); kutipan 6:79. Materi yang hanya ada pada
  ringkas: sapaan "wahai Nabi Muhammad" dan rumusan "Tuhan Pemelihara Nabi Ibrahim".
- **2:132 — TURUNAN DEKAT, SEBAGIAN (kembali).** Unsur pokok yang dibawa:
  Al-Mishbah: "Faktor yang menjadikan beliau mendapat kedudukan tinggi di sisi Allah
  itu, serta ajaran yang dianutnya beliau teruskan kepada generasi sesudah beliau" →
  ringkas: "Salah satu faktor yang membuat kedudukan Nabi Ibrahim tinggi di dunia
  dan akhirat adalah Islam, yaitu penyerahan diri sepenuhnya kepada Allah" —
  parafrasa dekat dengan kerangka yang sama ("faktor … kedudukan … tinggi …");
  penyebutan penerima wasiat "Ismail dan Ishak" sejajar dengan Al-Mishbah "yakni
  Isma'il, Ishaq dan saudara-saudara mereka". Materi khas Al-Mishbah yang absen pada
  ringkas: daftar anak Ketura dari Kejadian 25; definisi wasiat (pesan tulus
  menjelang kematian); agama itu tuntunan Allah "bukan ciptaanku"; larangan
  meninggalkan agama walau sesaat pun karena kematian tak dapat diduga. Materi yang
  hanya ada pada ringkas: penegasan "Demikian pula Yakub, ia berwasiat kepada
  anak-anaknya" sebagai kalimat sendiri.
- **2:133 — TURUNAN DEKAT, SEBAGIAN (kembali).** Unsur pokok yang dibawa:
  Al-Mishbah (penutup uraian 2:132): "sekaligus membantah orang-orang Yahudi yang
  pernah berkata kepada Nabi Muhammad saw.: Apakah engkau tidak mengetahui bahwa
  Ya'qub mewasiatkan kepada anak cucunya agar memeluk agama Yahudi?" → ringkas:
  "Orang-orang Yahudi berkata kepada Rasulullah, 'Tidakkah engkau tahu bahwa Yakub —
  yang juga disebut Israil — menjelang kematiannya berwasiat kepada anak-anaknya
  untuk memeluk agama Yahudi?' Untuk menjawab hal itu Allah menurunkan ayat ini" —
  hampir kata-per-kata; dan Al-Mishbah: "Adakah kamu hadir …? Tentu saja tidak!" →
  ringkas: "Tentu orang-orang Yahudi itu tidak menyaksikannya, sehingga ucapan mereka
  hanya dusta belaka." Catatan atribusi: pertanyaan Yahudi itu juga ada pada tahlili
  (dengan rumusan yang sama), sehingga unsur pertama tidak eksklusif milik
  Al-Mishbah; tetapi penegasan "Tentu … tidak menyaksikannya" dan rujukan "Lihat:
  Surah Ali Imran/3:84" adalah gema ringkas sendiri. Materi khas Al-Mishbah yang
  absen pada ringkas: alasan bertanya tentang kehadiran (Taurat/Injil sekarang pun
  tidak memerintahkan syirik); alasan saat menjelang maut; Ya'qub wafat 989 SM dan
  dikubur di al-Khalil; analisis "apa" vs "siapa"; *al-asbath* dua belas suku dari
  empat ibu. Materi yang hanya ada pada ringkas: "Yakub — yang juga disebut Israil"
  dan "ucapan mereka hanya dusta belaka".
- **2:134 — TURUNAN DEKAT, SEBAGIAN (kembali).** Unsur pokok yang dibawa:
  Al-Mishbah: "Itu adalah umat yang telah berlalu lama sekali sebelum kamu. Kalian
  tidak mungkin menyaksikannya" → ringkas: "Mereka itulah umat yang telah lalu, jauh
  sebelum kamu, yang tidak kamu saksikan" — parafrasa dekat; dan Al-Mishbah: "baginya
  yakni para leluhur itu apa yang telah diusahakannya yaitu keyakinan yang tulus,
  kepatuhan kepada Allah dan keikhlasan menyembah-Nya" → ringkas: "baginya, yakni para
  leluhurmu, apa yang telah mereka usahakan berupa keyakinan yang tulus" — frasa
  "keyakinan yang tulus" verbatim. Materi khas Al-Mishbah yang absen pada ringkas:
  definisi *ummah* (ikatan persamaan apa pun, manusia atau binatang; Ibrahim
  sendirian adalah satu umat, 16:120); pilihan bagi yang hidup kini untuk masuk ke
  kelompok mereka atau di luarnya; isyarat bahwa garis keturunan tidak berguna.
  Materi yang hanya ada pada ringkas: "Mereka berpegang teguh pada wasiat itu,
  sedangkan kamu, wahai kaum Yahudi, tidak" dan "dengan mengikuti hawa nafsumu".
- **2:135 — TURUNAN DEKAT, SEBAGIAN (kembali).** Unsur pokok yang dibawa:
  Al-Mishbah: "Ayat ini dapat dinilai berhubungan dengan ayat 130 surah ini yaitu
  firman-Nya: 'Tidak ada yang benci kepada agama Ibrahim, melainkan orang yang
  memperbodoh dirinya sendiri' yakni ketika al-Qur'an mencela mereka karena enggan
  mengikuti ajaran Islam yang diwasiatkan oleh Nabi Ibrahim dan leluhur Bani Isra'il,
  maka kecaman dilanjutkan oleh ayat ini" → ringkas: "Ayat ini erat hubungannya
  dengan ayat 130 ketika Al-Qur'an mencela mereka yang enggan memeluk Islam. Kecaman
  itu kini dilanjutkan" — parafrasa dekat, hampir kata-per-kata pada ("berhubungan
  dengan ayat 130 … mencela mereka yang enggan … kecaman … dilanjutkan"). Materi
  khas Al-Mishbah yang absen pada ringkas: pendapat al-Biqa'i (kaitan dengan 2:111);
  "menjadi Yahudi atau Nasrani" sebagai mengikuti cara hidup (ekonomi, sosial
  budaya); hadis "sejengkal demi sejengkal … lubang biawak"; gambaran telapak kaki
  untuk *hanif*; penekanan "Ibrahim bukan musyrik" sebagai penangkal bagi musyrik
  Mekah. Materi yang hanya ada pada ringkas: "mereka tidak hanya berhenti pada
  perbuatan sesat mereka, tetapi juga mengajak orang lain untuk sesat bersama mereka"
  dan "Tidak! Kami tidak akan mengikutimu!"

**Kesimpulan.** (a) Klaim "ringkas = parafrasa/padatan Al-Mishbah" yang hanya kembali
sebagian pada 2:129 dan putus lagi pada 2:126–128 dan 2:130 **kembali penuh pada
2:131–135 — 5/5 turunan dekat (sebagian)**. Ini rentang pertama sejak 2:81–105 yang
kelima ayatnya dekat, dan pembalikan penuh dari rentang sebelumnya (1 dari 5 → 5
dari 5). (b) Kedekatannya tetap SEBAGIAN pada semua ayat: tidak satu pun ayat yang
ringkasnya menyalin satu paragraf penuh Al-Mishbah seperti 2:122; materi khas
Al-Mishbah yang panjang (definisi, dalil, dan analisis redaksi) tetap absen. (c)
Sisi ringkas pola ini **TERKONFIRMASI secara independen** oleh tim validasi dari
payload Bimas (`tafsirShort` — teks cocok kata-per-kata dengan kutipan tim tafsir);
sisi Al-Mishbah tidak dibaca ulang sesi ini — kesimpulan pola tetap **DRAF** sampai
cek cetakan *Tafsir Ringkas/Wajiz*.

### §5.7 — Pluralitas sensitif (pendapat berlabel sumber, bukan satu keputusan)

- **§5.7.1 — Siapa Ya'qub pada 2:132: penerima wasiat Ibrahim atau pemberi wasiat
  tersendiri? PLURALITAS TERPENTING rentang ini.** Hamka: Ya'qub adalah cucu yang
  HADIR menerima wasiat Ibrahim di saat wafatnya — "Di antara cucu-cucunya yang
  telah besar di waktu beliau akan wafat itu ialah Ya'kub anak Ishak. Ya'kub pun
  turut hadir di kala Ibrahim akan melepaskan nafasnya yang penghabisan. Maka kepada
  anak-anak dan cucu itulah beliau pesankan wasiat terakhir" — dan wasiat itu juga
  wasiatnya "kepada Ya'kub anak Ishak, yang turut hadir bersama-sama ayahnya dan
  paman-pamannya, di waktu neneknya akan mati". Al-Mishbah: Ya'qub JUGA pemberi
  wasiat — "demikian pula Ya'qub, yang merupakan anak Nabi Ishaq putra Nabi Ibrahim.
  Dia juga mewasiatkannya kepada anak-anaknya, yakni para leluhur Bani Isra'il yang
  hidup pada masa Nabi Muhammad saw." Tahlili: keduanya berwasiat, dan penyebutan
  Ibrahim dan Yakub yang "seakan perkataan itu dipisahkan" memberi pengertian wasiat
  itu mencakup seluruh anak cucu Ibrahim dan seluruh kaum Muslimin, termasuk keturunan
  Ismail. Ringkas: "Demikian pula Yakub, ia berwasiat kepada anak-anaknya" — sejalan
  dengan Al-Mishbah/tahlili. Jalalayn (sekunder): "demikian pula Yakub (kepada
  anak-anaknya)" — dan menyebut qiraat *aushaa'* (dengan hamzah) sebagai varian
  bacaan *waṣṣā*. Disajikan berlabel; berkas ini tidak memutuskan. Catatan: perbedaan
  ini bersumber pada i'rab *wa-Ya'qūb* (marfū' sebagai fa'il kedua vs manṣūb sebagai
  ma'ṭūf kepada *banīhi*) — tidak satu pun dari keempat tafsir yang membahas i'rab
  itu secara eksplisit sesi ini; butir untuk manusia (D-231, lihat juga catatan
  Jalalayn tentang qiraat *aushaa'*).
- **§5.7.2 — Apa *aslim* dan dari mana asal kata ISLAM (2:131).** Hamka: "Dari sinilah
  asal kata ISLAM itu" — perintah *aslim* kepada Ibrahim adalah asal kata Islam;
  lahirnya Islam sama dengan lahirnya bangsa Arab baru. Al-Mishbah: ajaran Ibrahim
  bersumber dari Allah, bukan hasil pemikiran atau renungannya; jawaban Ibrahim
  menunjukkan seluruh alam tunduk patuh kepada Allah (tiga macam ketundukan).
  Tahlili: berserah diri = tunduk dan patuh kepada agama Allah yang sesuai dengan
  akal pikiran disertai dalil-dalil nyata; agama itu dilanjutkan rasul-rasul kemudian
  termasuk Muhammad saw. Ringkas: hanya menyampaikan perintah dan jawaban yang
  segera. Disajikan berlabel; berkas ini tidak memutuskan.
- **§5.7.3 — Mengapa Ismail disebut "bapa" Ya'qub, dan mengapa pertanyaan memakai
  "apa" bukan "siapa" (2:133).** Hamka: Ismail disebut bapa karena kebiasaan bahasa
  Melayu (paman = bapa; bapa tua/bapa kecil) dan Inggris/Belanda
  (*grandfather/grootvader*); dalam bahasa Arab, ayah, nenek, dan datuk-nenek yang
  di atas disebut bapa-bapa. Al-Mishbah: Isma'il adalah "pamanmu yang sepangkat
  dengan ayahmu". Jalalayn (sekunder): Ismail dianggap bapak berdasarkan *taghlib*
  (pukul rata), karena kedudukan paman sama dengan bapak. Al-Mishbah (satu-satunya
  yang membahas "apa" vs "siapa"): "apa" mencakup lebih banyak hal — anak sapi,
  berhala, bintang, matahari. Hamka, tahlili, dan ringkas tidak membahas "apa" vs
  "siapa". Disajikan berlabel; berkas ini tidak memutuskan.
- **§5.7.4 — Apa *ummah* dan apakah nasab menolong (2:134).** Al-Mishbah: *ummah*
  adalah semua kelompok yang diikat oleh satu persamaan — jenis, suku, bangsa,
  ideologi, atau agama, manusia atau binatang; bahkan Ibrahim sendirian dinamai satu
  umat (16:120); garis keturunan Yahudi sampai kepada Ya'qub dan Ibrahim tidak akan
  berguna karena amal mereka tidak sesuai dengan amal para nabi itu. Hamka: umat itu
  adalah Ibrahim, Ismail, Ishak, dan Bani Israil; tidak pada tempatnya membanggakan
  hasil usaha umat yang telah lampau sedang kamu tidak berusaha melanjutkannya;
  peninggalan mereka yang salah tidak perlu dicela — jauhi saja kesalahannya. Tahlili:
  manusia dinilai dan dibalas berdasarkan amalnya, tidak seorang pun dapat menolong
  mereka selain Allah. Ringkas: mereka berpegang teguh pada wasiat itu, sedangkan
  kamu, wahai kaum Yahudi, tidak. Jalalayn (sekunder): *tilka* merujuk Ibrahim dan
  Yakub serta anak cucu mereka; dipakai kata muannats karena predikatnya muannats.
  Disajikan berlabel; berkas ini tidak memutuskan.
- **§5.7.5 — Apa *hanif* dan apa arti "menjadi Yahudi atau Nasrani" (2:135).**
  Hamka: *hanif* = lurus menuju Tuhan, atau condong hanya kepada Tuhan (mengandung
  makna Tauhid). Al-Mishbah: *hanif* = lurus atau cenderung; pada mulanya
  menggambarkan telapak kaki (kanan condong ke kiri, kiri condong ke kanan) sehingga
  manusia berjalan lurus, tidak mencong ke kiri atau ke kanan. Tahlili: *hanif* =
  lurus, tidak cenderung kepada yang batil; agama yang hanif belum dicampuri oleh
  sesuatu pun dan tidak bergeser sedikit pun dari asalnya. Jalalayn (sekunder):
  *hanifa* menjadi *hal* dari Ibrahim. Tentang "menjadi Yahudi atau Nasrani":
  Al-Mishbah (satu-satunya): tidak harus menganut agama mereka, cukup menganut
  pandangan hidup/cara hidup mereka (ekonomi, sosial budaya) — disertai hadis
  "sejengkal demi sejengkal … lubang biawak". Hamka, tahlili, dan ringkas membacanya
  sebagai ajakan pindah agama. Jalalayn (sekunder): yang pertama diucapkan Yahudi
  Madinah, yang kedua Kristen Najran. Disajikan berlabel; berkas ini tidak
  memutuskan.
- **§5.7.6 — Siapa yang berkata "jadilah Yahudi atau Nasrani" (2:135).** Hamka:
  orang Yahudi berkata masuklah ke agama Yahudi; orang Nasrani pun berkata begitu
  pula. Al-Mishbah: masing-masing kelompok menyatakan hanya agamanya yang benar,
  sedang selainnya keliru dan sesat. Tahlili: "Hai orang Yahudi, Nasrani dan musyrik
  Mekah, kami tidak mengikuti agamamu." Ringkas: "orang-orang Yahudi dan Nasrani"
  berkata demikian. Jalalayn (sekunder): yang pertama (Yahudi) diucapkan orang-orang
  Yahudi Madinah, yang kedua (Nasrani) oleh kaum Kristen Najran. Disajikan berlabel;
  berkas ini tidak memutuskan.

### §5.8 — Asbabun nuzul

- **2:133 — satu sabab yang dicatat ketiga tafsir.** Tahlili: ayat ini diarahkan
  kepada orang Yahudi ketika mereka bertanya kepada Rasulullah saw, "Tidakkah engkau
  mengetahui bahwa Yakub di hari-hari menghadapi kematiannya mewasiatkan kepada
  putra-putranya agar memeluk agama Yahudi? Maka turunlah ayat ini yang membantah
  ucapan mereka itu." Ringkas: "Untuk menjawab hal itu Allah menurunkan ayat ini."
  Al-Mishbah: "sekaligus membantah orang-orang Yahudi yang pernah berkata kepada Nabi
  Muhammad saw.: Apakah engkau tidak mengetahui bahwa Ya'qub mewasiatkan kepada anak
  cucunya agar memeluk agama Yahudi?" Jalalayn (sekunder) merumuskan sabab yang sama.
  **Status: disajikan sebagai riwayat tafsir (sabab yang dicatat tafsir), bukan
  sebagai sabab tervalidasi** — sanad dan sumber primer riwayat ini tidak dicek sesi
  ini (D-229).
- **2:131, 2:132, 2:134, 2:135 — tidak ada riwayat asbabun nuzul berantai yang
  dicatat dalam ketiga tafsir pada sesi ini.** Yang ada hanya keterangan kontekstual:
  Hamka pada 2:133 menempatkan ayat itu di Madinah ("terutama Yahudi, yang banyak
  berdiam di Madinah seketika ayat turun") dan pada 2:132 mencatat Arab dan Yahudi
  "telah bergaul di bawah kekuasaan Rasul di Madinah di waktu itu" — keterangan
  kontekstual, bukan sabab berantai. **Jangan tampilkan apa pun sebagai sabab
  tervalidasi untuk 2:131, 2:132, 2:134, dan 2:135.**

## §6 — Qiraat dan rasm

### §6.1 — Rasm Utsmani vs imla'i

Belum diputuskan satu standar (standar §6). Kolom Arab dossier ini memakai rasm
Tanzil Uthmani v1.1 apa adanya. Varian ortografi yang tercatat sesi ini (bukan
putusan): ejaan *Ibrāhīm* dengan small high yeh U+06E7 (2:132, 2:133, 2:135 —
ternormalisasi "ابرهم") vs ejaan yā' penuh "ابراهيم" pada 3:95, 6:161, 16:123
(lihat §3.10).

### §6.2 — Variasi qiraat yang mungkin perlu diperiksa pada rentang ini (DRAF, belum diperiksa)

Seluruh lapisan qiraat selain Hafs DRAF; tidak dibuat tabel varian (sesuai standar
§6 dan instruksi tugas). Catatan dari tim tafsir (sekunder, belum dicek ke sumber
primer qiraat — D-231): Jalalayn menyebut qiraat *aushaa'* (dengan hamzah) sebagai
varian bacaan *waṣṣā* pada 2:132.

### §6.3 — Catatan waqf (dari §3.9)

Waqf berbeda 5/5 ayat antara Tanzil dan Bimas (D-194). Bimas memakai ۙ ×2
(pertama kalinya pada seri ini); Bimas tanpa ۖ di rentang ini. Kolom waqf prototipe
harus per sumber; jangan samakan.

## §7 — Daftar DRAF gabungan

Penomoran D-190 s.d. D-236 — rekonsiliasi koordinator atas nomor lokal keempat tim
(T-190 s.d. T-207, A-190 s.d. A-200, F-190 s.d. F-212, V-190 s.d. V-218) yang
tumpang tindih; pemetaan lengkap ada di berkas validasi §2 dan berkas kerja
masing-masing tim. Status: **DRAF** = menunggu keputusan manusia/validasi cetakan;
**DIPUTUSKAN** = koreksi/fakta yang sudah diputus berdasarkan bukti sesi ini;
**TERVALIDASI** = terverifikasi dari sumber primer sesi ini; **TERBACA** = terbaca
dari sumber digital, belum disilang-cek ke cetakan.

- **D-190 — Atribusi "Edisi Penyempurnaan 2019" tetap DRAF.** Terjemahan §3 dibaca
  langsung dari laman Bimas sesi ini (bukan cermin), tetapi label edisi tidak tampak
  eksplisit pada laman (0 kemunculan "2019"/"Penyempurnaan"/"LPMQ"). Wajib verifikasi
  akhir ke PDF/cetakan resmi 2019 sebelum masuk prototipe.
- **D-191 — Catatan kaki Kemenag 2019 no. 39 di 2:138: lokus terverifikasi, ISI
  TERBACA DARI PAYLOAD BIMAS.** Tidak ada catatan kaki pada 2:131–135. Tombol no. 39
  ada pada paragraf terjemahan 2:138; daftar `footnotes` pada payload laman Bimas
  yang sama (79 entri, no. 4–82) memuat teks: "Sibgah Allah berarti ‘celupan Allah
  Swt.’…" (teks lengkap di §3.7). Isi dicatat sebagai bacaan langsung Bimas
  (mengikuti koreksi no. 37 dan no. 38), tetapi tetap DRAF sampai validasi
  manusia/cetakan; belum disilang-cek ke litequran. Penomoran kini 37 (2:125) → 38
  (2:129) → **39 (2:138)** → 40 (2:143). Status: **TERBACA**.
- **D-192 — AlQuranCloud: tim teks gagal total, tim validasi berhasil; peringatan
  D-138 terverifikasi ulang secara konklusif.** Tim teks: curl ke
  `api.alqurancloud.com/v1/ayah/2:131/quran-uthmani`, `2:131/id.indonesian`,
  `2:135/quran-uthmani`, `2:135/id.indonesian` — TLS selesai lalu server
  mengembalikan balasan kosong (empty reply, exit 000, 4×). Tim validasi: HTTP 200
  untuk semua endpoint yang dicoba — pra-2019 dan perbandingan `quran-uthmani` kini
  tersedia (§3.8, §3.9). **Peringatan D-138 DIPUTUSKAN: endpoint tanpa edisi masih
  mengembalikan `quran-uthmani-quran-academy`** (`GET /v1/ayah/2:131` →
  `edition.identifier = quran-uthmani-quran-academy`). Tim berikutnya wajib memakai
  edisi `quran-uthmani` eksplisit bila memakai AlQuranCloud, dan jangan jadikan
  AlQuranCloud saksi utama.
- **D-193 — KOREKSI PREMIS: halaman 21 Mushaf Madinah dibuka 2:135, bukan 2:142
  (DIPUTUSKAN).** Dua saksi API sepakat (Quran.com + AlQuranCloud): hlm. 20 =
  2:127–134; hlm. 21 = 2:135–141; hlm. 22 dibuka 2:142. Diperkuat 8 saksi web
  independen. Premis penugasan ("halaman 20 berlanjut s.d. 2:141, halaman 21 dibuka
  2:142") dan prediksi penutup dossier 2:126–130 **salah**. Rentang 2:136–140 berada
  di halaman 21, bukan 20.
- **D-194 — Tanda waqf Bimas vs Tanzil berbeda pada 5/5 ayat** (rentang kedua
  berturut-turut yang berbeda di semua ayat, setelah 2:126–130). Bimas: ۖ→ۙ di
  2:131; penambahan ۗ ×2 di 2:132; penambahan ۙ + ۗ + ۚ di 2:133 (Tanzil tanpa
  waqf); ۖ→ۚ ×2 di 2:134; ۖ→ۗ di 2:135. **Bimas memakai ۙ (lā) ×2 — pertama
  kalinya pada seri ini.** Bimas tanpa ۖ di rentang ini (0 vs 4 Tanzil). Kolom waqf
  prototipe harus per sumber; jangan samakan.
- **D-195 — Anomali Arab Bimas:** tanda waqf menempel tanpa spasi "ۗوَمَا" (2:135)
  — pola sama seperti 2:130; "۔" (U+06D4) sesudah 'ain kecil pada blok 2:141 —
  **unik**: pemeriksaan 40 blok Bimas Surah 2 yang berakhir 'ain kecil menunjukkan
  hanya 2:141 yang memakai "۔". Kemungkinan artefak sumber data Bimas; jangan salin
  ke prototipe tanpa cek tampilan laman.
- **D-196 — Perbedaan encoding Bimas vs Tanzil:** Bimas memakai U+0656 (×3) dan
  U+0657 (×3); dagger alif Bimas 16 vs Tanzil 15 (tambahan pada *waṣṣā* 2:132);
  Bimas tanpa waslah U+0671 (0 vs 6), hampir tanpa tatweel (1 vs 4 — dipertahankan
  hanya pada `تُسْـَٔلُوْنَ` 2:134), tanpa U+0655/U+06E4. Jangan salin encoding
  Bimas ke kolom Arab Tanzil.
- **D-197 — Quran.com `text_uthmani` menyisipkan tatweel U+0640 sebelum dagger
  alif** (8 tempat: 2:131 ×1, 2:132 ×1, 2:133 ×5, 2:135 ×1) — perbedaan rendering,
  bukan teks; kolom Arab prototipe tetap Tanzil. **2:134 IDENTIK dengan Tanzil** —
  kedua kalinya `text_uthmani` Quran.com identik dengan Tanzil pada satu ayat dalam
  seri ini (setelah 2:128).
- **D-198 — Ejaan "Saheeh" dan edisi Saheeh International masih DRAF** (standar
  §2). Penanda catatan kaki Quran.com atas Saheeh ada pada 2:131 (×1, foot_note
  195973), 2:133 (×1, 195974), dan 2:135 (×1, 195975) — bukan catatan kaki Kemenag.
  Tidak ada penanda pada 2:132 dan 2:134.
- **D-199 — Rukuk 17 = 2:130–2:141** — tiga saksi sepakat (Bimas 'ain kecil
  sesudah 2:141, Quran.com ruku 17 s.d. 2:141, ruku 18 mulai 2:142; AlQuranCloud
  sesi validasi); tetap DRAF sampai cek cetakan Mushaf. **Rub' ke-4 hizb 2 (dibuka
  2:124) berlanjut s.d. 2:141** (`rub_el_hizb_number` 8 untuk kelima ayat);
  **rub' baru (rub 9) dibuka 2:142** (Quran.com rub 9; Bimas Arab 2:142 diawali ۞).
- **D-200 — R33 2:135 KESALAHAN NEGASI (pembeda diagnostik terkuat rentang ini).**
  R33: "…dan dia termasuk golongan orang yang mempersekutukan Tuhan." — tanpa
  "tidak/bukan", sehingga Ibrahim justru disebut termasuk golongan musyrik —
  **membalik makna ayat**. 2019 benar: "dan dia tidak termasuk orang-orang
  musyrik." Pra-2019 mengandung negasi ("Dan bukanlah dia (Ibrahim) dari golongan
  orang musyrik"), jadi kesalahan ini ciri R33, bukan ciri redaksi lama. **Koreksi
  atas F-196 (V-212c, DIPUTUSKAN):** kehilangan "tidak" pada muslimkita.id 2:135
  **bukan** sekadar kesalahan salin situs itu — R33 (API Quran.com) memuat omisi
  yang sama; muslimkita 2:132 "(Ibrahim berkata)" justru ciri pra-2019 — muslimkita
  tampak hibrida (R33 + unsur pra-2019). Jangan pakai R33 sebagai saksi 2019.
- **D-201 — Pembeda diagnostik 2019 vs R33 lainnya:** 2:131 "Berserahdirilah!"
  (2019, tersambung) vs "Berserah dirilah!" (R33); 2:132 "Ya‘qub" vs "Yakub", "dan
  demikian pula Ya‘qub," vs "demikian pula Yakub.", "untukmu. Janganlah" vs
  "untukmu, maka janganlah"; 2:133 "(hadir)" + "menjelang kematian Ya‘qub" vs "saat
  maut akan menjemput Yakub", "Tuhan Yang Maha Esa" vs "Tuhan Yang Mahaesa", "nenek
  moyangmu: Ibrahim, Ismail, dan Ishaq" vs "nenek moyangmu yaitu Ibrahim, Ismail dan
  Ishak"; 2:134 "Kamu tidak akan diminta pertanggungjawaban tentang apa yang telah
  mereka kerjakan." vs "Dan kamu tidak akan diminta (pertanggungjawaban) tentang apa
  yang dahulu mereka kerjakan."; 2:135 "(Tidak.) Akan tetapi," vs "(Tidak!) Tetapi".
  Pembeda tiga redaksi (V-202): 2:131 pra-2019 "Tunduk patuhlah!" / "Tuhan semesta
  alam"; 2:132 pra-2019 "(Ibrahim berkata): 'Hai anak-anakku! … dalam memeluk agama
  Islam'" vs 2019/R33 "…kecuali dalam keadaan muslim"; 2:133 pra-2019 "Adakah kamu
  hadir ketika Ya'qub kedatangan (tanda-tanda) maut" (rumusan yang sama dipakai
  Al-Mishbah sebagai pembuka uraian 2:133).
- **D-202 — Anomali Latin Bimas:** *aslim* / *aslamtu* (2:131, hamzah waslah tidak
  ditandai); *innallāhaṣṭafā* tersambung penuh (2:132); *syuhadā'a*, *ābā'ika*
  (2:133), *tus'alūna* (2:134) — hamzah ditulis `'` (apostrof lurus, dari entitas
  HTML `&#x27;` pada laman — artefak encoding HTML, bukan isi); *mim ba‘dī*,
  *ilāhaw wāḥidā(n)* (2:133); *au naṣārā* (2:135, aw → au). Jangan salin anomali
  ke prototipe tanpa cek tampilan laman.
- **D-203 — Sisipan kurung penjelas dalam terjemahan 2019** ("(Ibrahim)" 2:131;
  "(ucapan)" 2:132; "(hadir)", "(yaitu)", "(hanya)" 2:133; "(penganut)", "(Tidak.)",
  "(kami mengikuti)" 2:135; 2:134 tanpa sisipan kurung) dicatat sebagai sisipan
  penjelas/tafsir, bukan terjemahan harfiah.
- **D-204 — Paralelisme: 2:134 = 2:141 identik byte-per-byte (TERVALIDASI).**
  Pasangan ayat identik utuh kedua dalam 2:1–135 (setelah 2:47 = 2:122);
  diverifikasi programatis sesi ini dari berkas Tanzil (koordinator mengecek ulang
  sendiri: True). Hamka mencatat pengulangan ini; tiga tafsir lain tidak membahasnya
  pada 2:134. Frasa lain: *inna Allāha iṣṭafā* (2:132, 2:247, 3:33, 3:42);
  *wa-naḥnu lahu muslimūn* (2:133, 2:136, 3:84, 29:46); *wa-mā kāna min
  al-mushrikīn* (2:135, 3:67, 3:95, 6:161, 16:123); *millati Ibrāhīm* (6 tempat,
  dua varian ortografi). Rentang ini longgar ikatannya (5 dari 10 pasangan antar-ayat
  beririsan kosong).
- **D-205 — Bayna.co 404 pada kelima ayat** (dicek satu per satu, dua pola URL —
  pola 404 sejak 2:71 berlanjut). Bukan saksi token; hitungan token bersandar pada
  QAC (HTTP 200) + Quran.com (selisih 0).
- **D-206 — Nol lokus gagal sesi ini (cakupan penuh).** 49/49 halaman
  `wordmorphology.jsp` dibuka dengan isi (HTTP 200): 46 berkonten + 3 ẓarf. Tidak
  ada 429 dan tidak ada halaman tanpa isi. Perbedaan dengan dossier 2:126–130
  (4 lokus gagal 429 lewat layanan browser): sesi ini memakai curl langsung ke
  corpus.quran.com dengan jeda ±1,2 detik. Pelajaran untuk sesi berikut: rute curl
  langsung lebih stabil daripada browser untuk pengambilan massal halaman QAC.
  Status: **TERVALIDASI** (cakupan).
- **D-207 — Satu akar DRAF warisan pada rentang ini.** a-l-h (*Allāh*, 2:132:8,
  1×). Halaman morfologi dibuka sesi ini dan menyatakan akar *hamza lām hā*, tetapi
  status tetap DRAF mengikuti standar §3 — bukti halaman saja tidak menaikkan status
  tanpa keputusan manusia.
- **D-208 — *ṣ-l-w* tidak muncul; butir keputusan manusia tetap terbuka.** Tidak
  ada lokus berakar ṣ-l-w pada 2:131–135. Pertanyaan terbuka D-93 dossier 2:121–125
  (apakah DRAF "aṣ-ṣalāh" hanya mencakup lema *aṣ-ṣalāh* atau seluruh lema berakar
  ṣ-l-w, dengan *muṣallan* 2:125:11 sebagai lema pertama di luar *aṣ-ṣalāh*)
  **tidak diputuskan sesi ini**. *n-w-s* (*an-nās*), *n-w-r*, dan *ʾ-kh-r* juga
  tidak muncul pada rentang ini.
- **D-209 — Lema *ilāh* TERVALIDASI lema-spesifik (putusan koordinator, §9.1).**
  *ilāhaka* (2:133:17), *wa-ilāha* (2:133:18), *ilāhan* (2:133:23): ketiga halaman
  morfologi dibuka sesi ini dan menyatakan akar *hamza lām hā*. Lema ini belum pernah
  muncul sebagai token di 2:1–130 (hanya disebut sebagai mafʿūl kedua yang terbuang
  pada 2:51:7). Preseden DRAF ʾ-l-h (standar §3) dirumuskan untuk lafaz al-jalālah
  *Allāh* — asal-usul kata *Allāh* yang diperselisihkan — bukan untuk kata benda umum
  *ilāh*. Mengikuti konvensi lema-spesifik seri ini (n-w-r: TERVALIDASI untuk *nūr*,
  DRAF untuk *nār*), lema *ilāh* dicatat TERVALIDASI dan akar ʾ-l-h tetap DRAF pada
  tingkat akar karena lema *Allāh*. **Bila manusia memutuskan DRAF ʾ-l-h mencakup
  seluruh lema berakar ʾ-l-h (bukan hanya *Allāh*), ketiga token *ilāh* ini menjadi
  DRAF tingkat token dan token DRAF rentang ini menjadi 4 (bukan 1).** Status:
  **DIPUTUSKAN (koordinator)** — dapat diubah manusia.
- **D-210 — Akar baru di Juz 1 (5 TERVALIDASI).** w-ṣ-y, d-y-n, ḥ-ḍ-r, ʾ-b-w,
  ḥ-n-f. Verifikasi: pencarian ke seluruh berkas anotasi dan dossier 2:1–130 tidak
  menemukan kelima akar ini sebelumnya. **Tidak ada akar naik status sesi ini.**
  Status: **TERVALIDASI**.
- **D-211 — Klasifikasi ẓarf per lokus, saksi 15, 16, dan 17.** *idh* (2:131:1, T,
  tanpa prefiks) → fungsi (saksi kelima belas); *idh* (2:133:4, T) → fungsi (saksi
  keenam belas); *idh* (2:133:8, T) → fungsi (saksi ketujuh belas). Ketiganya
  konsisten dengan *idh* 2:93:1, *idhā* 2:76:1, 2:91:1, 2:117:4, dan
  *wa-idhi/wa-idh* 2:124:1, 2:125:1, 2:126:1, 2:127:1. *baʿdī* (2:133:14, N,
  b-ʿ-d) → berkonten (bukan saksi ẓarf tanpa akar; label N mengikuti iʿrab).
  Revisi ẓarf D-48 (2:61–65) **tidak diubah** — masih KONFLIK dan menunggu keputusan
  manusia.
- **D-212 — Tatweel U+0640 ×4 rentang ini.** 2:132:3 *Ibrāhīm*, 2:133:20
  *Ibrāhīm*, 2:134:12 *tus'alūna*, 2:135:10 *Ibrāhīm*. Deret tatweel antar-rentang
  (22 rentang, 2:26–30 s.d. 2:131–135) kini 0/4/1/1/1/0/0/5/0/1/0/1/1/1/0/1/1/1/
  2/4/5/**4**. Keempat tatweel melekat pada hamzah: *Ibrāhīm* ×3 dan *tus'alūn* ×1.
  Waqf *qalā* ۗ muncul 1× (2:135:6, sesudah *tahtadū*). Syaddah total 14 (2:131 ×2,
  2:132 ×8, 2:133 ×0, 2:134 ×3, 2:135 ×1). Tidak ada codepoint baru vs 2:1–130.
  Status: **TERVALIDASI**.
- **D-213 — Nomor halaman Hamka Jilid 1: 2:131 hlm. 306–307; 2:132 hlm. 307–308;
  2:133 hlm. 308–310; 2:134 hlm. 310–311; 2:135 hlm. 312–313** (ayat 130–134
  dikutip berkelompok hlm. 305–306; ayat 135–136 dikutip hlm. 311–312) — penomoran
  pemindaian archive.org, perlu cek cetakan.
- **D-214 — Nomor halaman cetak Al-Mishbah Jilid 1: 2:131 ±329–330; 2:132 ±330–331;
  2:133 ±331–333; 2:134 ±333–334; 2:135 ±334–336** (interpolasi rumus halaman cetak
  = halaman PDF − 15; dikuatkan penanda cetak "333" pada PDF 348 dan "335" pada PDF
  350) — perlu cek cetakan.
- **D-215 — Tahlili dan ringkas belum diverifikasi langsung ke sumber resmi.**
  Tahlili dibaca via muslimkita.id (silang-cek surahquran.com 5/5 sama); ringkas
  dibaca via litequran.net (silang-cek surahquran.com "Tafsir Al-wajiz" 5/5 sama).
  Silang-cek niadi langsung tidak dilakukan sesi ini (tidak dicoba); tafsir
  Kemenag belum diverifikasi ke quran.kemenag.go.id.
- **D-216 — Pola ringkas vs Al-Mishbah: KEMBALI PENUH — 5/5 TURUNAN DEKAT
  (SEBAGIAN)** pada 2:131, 2:132, 2:133, 2:134, 2:135 — perlu konfirmasi cetakan
  *Tafsir Ringkas/Wajiz*. Sisi ringkas **TERKONFIRMASI** secara independen dari
  payload Bimas (`tafsirShort` — teks cocok kata-per-kata dengan kutipan tim
  tafsir); sisi Al-Mishbah tidak dibaca ulang sesi ini — kesimpulan pola tetap
  **DRAF**.
- **D-217 — Jalalayn sekunder 2:131–135 terbaca via surahquran.com, bukan via
  niadi — tetap sekunder; Mukhtasar (As-Sa'di) dan Muntakhab (terjemahan Quraish
  Shihab) yang tampil pada situs yang sama TIDAK dipakai (di luar tiga tafsir
  standar).**
- **D-218 — Varian terjemahan muslimkita.id vs litequran.net pada rentang ini:**
  2:132 muslimkita "Dan Ibrahim mewasiatkan (ucapan) itu kepada anak-anaknya,
  demikian pula Yakub. (Ibrahim berkata): 'Wahai anak-anakku! …'" vs litequran
  "Ibrahim mewasiatkan (ucapan) itu kepada anak-anaknya dan demikian pula Ya'qub,
  'Wahai anak-anakku, …'"; 2:133 muslimkita "Apakah kamu menjadi saksi saat maut
  akan menjemput Yakub" vs litequran "Apakah kamu (hadir) menjadi saksi menjelang
  kematian Ya'qub"; 2:135 lihat D-200 — untuk tim teks.
- **D-219 — Hamka 2:131: lahirnya Islam sama dengan lahirnya bangsa Arab baru**
  (keturunan Ibrahim–Ismail lewat perkawinan dengan anak perempuan Jurhum); Jurhum
  sisa Aad dan Tsamud, kepada mereka diutus Hud dan Shalih — klaim sejarah, perlu
  cek.
- **D-220 — Hamka 2:131–132 (lanjutan dari 2:130): penyembahan berhala di Hejaz
  hanya 4 abad, dibawa 'Amr bin Luhayi dari Syarqil-Urdun dan negeri-negeri Kanaan,
  kira-kira 400 tahun sebelum Muhammad diutus** — sudah dicatat D-175 pada dossier
  2:126–130; dicatat lagi di sini karena uraian 2:131–132 menyambungnya.
- **D-221 — Hamka 2:133: Kitab Kejadian Fasal 48–49 (wasiat Ya'qub hanya tentang
  kedudukan keturunan); Hud 11:71 (*min warā'i Isḥāq Ya'qūb* — bantahan terhadap
  zending Kristen); Ismail disebut "bapa" lewat kebiasaan bahasa Melayu (paman =
  bapa) dan Inggris/Belanda (*grandfather/grootvader*) — perlu cek.**
- **D-222 — Al-Mishbah 2:132: anak-anak Ketura (Zimran, Yoksan, Medan, Midian,
  Isybak, Suah) dari Perjanjian Lama Kejadian 25** — atribusi sekunder, belum dicek
  ke Kejadian 25 langsung; ejaan "Midian" (Al-Mishbah) vs "Madyan" (Hamka).
- **D-223 — Al-Mishbah 2:133: Ya'qub wafat tahun 989 SM dan dikuburkan bersama
  Ibrahim dan Ishaq di al-Khalil, tepi barat sungai Yordan** — klaim sejarah/tahun,
  perlu cek.
- **D-224 — Al-Mishbah 2:133: pertanyaan memakai "apa" bukan "siapa" karena "apa"
  mencakup lebih banyak (anak sapi, berhala, bintang, matahari)** — analisis
  redaksi, perlu cek.
- **D-225 — Al-Mishbah 2:134: definisi *ummah* (ikatan persamaan apa pun, manusia
  atau binatang; Ibrahim sendirian adalah satu umat, 16:120) dan isyarat garis
  keturunan tidak berguna** — perlu cek.
- **D-226 — Al-Mishbah 2:135: pendapat al-Biqa'i (kaitan 2:135 dengan 2:111);
  hadis "Kamu akan mengikuti jalan hidup orang-orang sebelum kamu, sejengkal demi
  sejengkal … lubang biawak"** — sanad dan atribusi al-Biqa'i belum dicek sesi ini.
- **D-227 — Hamka 2:135: Talmud sebagai kitab tambahan Yahudi (peraturan Kahin dan
  Ahbar); klaim Yahudi tidak dapat mengemukakan bukti dari Taurat dan Nasrani bukan
  dari nash Injil yang terang bahwa Almasih anak Allah** — klaim polemik/sejarah,
  perlu cek.
- **D-228 — Tahlili 2:132: analisis "wasiat" vs "memerintahkan" dan "anak-anaknya"
  vs "orang lain"; cakupan wasiat seluruh kaum Muslimin termasuk keturunan Ismail**
  — penafsiran tahlili, dicatat apa adanya.
- **D-229 — Tahlili 2:133: sabab (klaim Yahudi tentang wasiat Ya'qub) — sanad/
  sumber primer tidak dicek sesi ini; salinan surahquran.com memuat tanda ")"
  menggantung dan penanda "[ 26 ]" pada akhir kalimat pertama** — artefak
  penyalinan, perlu cek ke sumber tahlili.
- **D-230 — Ringkas 2:133: rujukan "(Lihat: Surah Ali Imran/3:84)"** — relevansi
  dan ketepatan rujukan perlu cek (3:84 tentang beriman kepada apa yang diturunkan
  kepada Ibrahim, Ismail, Ishaq, Ya'qub, dan anak cucunya).
- **D-231 — Silang-cek niadi langsung untuk tahlili dan ringkas 2:131–135 TIDAK
  dilakukan sesi ini (tidak dicoba); Jalalayn sekunder hanya via surahquran.com.
  I'rab *wa-Ya'qūb* pada 2:132 (marfū' vs manṣūb) tidak dibahas eksplisit oleh
  keempat tafsir sesi ini — butir untuk manusia; qiraat *aushaa'* pada 2:132 hanya
  dicatat Jalalayn sekunder, belum dicek ke sumber primer qiraat.**
- **D-232 — Koreksi terhadap tim anotasi (DIPUTUSKAN, V-211):** (a) *Ibrāhīm* muncul
  **3×**, bukan 2× (2:132:3, 2:133:20, 2:135:10); (b) *tahtadū* (2:135:6)
  **bukan** bentuk VIII pertama akar h-d-y di Juz 1 (sudah ada 2:53:7 dan 2:70:17);
  (c) *muslimūn* menutup ayat **pertama dan kedua kalinya**, bukan ketiga (tidak ada
  ayat 2:1–130 yang berakhir *muslimūn/muslimīn*); (d) kalimat "tidak ada ayat utuh
  yang identik" di §8 berkas tim anotasi **salah** — 2:134 = 2:141; (e) "30 lema" →
  **29 lema** (lihat D-233); (f) **5 dari 10** pasangan antar-ayat beririsan kosong,
  bukan 4.
- **D-233 — Koreksi hitungan lema (DIPUTUSKAN, V-218):** berkas anotasi menulis
  "30 lema" (Ringkasan dan §7); tabel §7 berkas itu sendiri hanya memuat **29 lema**
  (3 akar berlema ganda, bukan 4). Angka yang benar: **29 lema** (26 akar + 3 akar
  berlema ganda: s-l-m, a-l-h, m-w-t).
- **D-234 — Koreksi terhadap tim tafsir (DIPUTUSKAN, V-212):** (a) jembatan leksikal
  *Ibrāhīm* §9 berkas tim tafsir salah untuk 2:131 (tidak ada token *Ibrāhīm* di
  2:131); (b) "2:131 merujuk 6:79 pada ketiga tafsir" — hanya Al-Mishbah dan tahlili
  mengutip 6:79 eksplisit; Hamka belum terverifikasi (**DRAF**); (c) F-196:
  kehilangan "tidak" pada muslimkita.id 2:135 **bukan** sekadar kesalahan salin situs
  itu — R33 (API Quran.com) memuat omisi yang sama; muslimkita 2:132 "(Ibrahim
  berkata)" justru ciri pra-2019 — muslimkita tampak hibrida (R33 + unsur
  pra-2019).
- **D-235 — Buka-ulang lokus lama (DIPUTUSKAN, V-213): 15/15 berisi — 10 lokus naik
  ke TERVALIDASI tingkat token** (2:102:13, 14, 16, 18, 20, 29, 67; 2:103:3, 4, 5);
  **2 lokus tetap DRAF karena akar diperdebatkan** (2:102:12 sh-ṭ-n, 2:102:15 n-w-s);
  **3 lokus ṣ-ḥ-b (2:39:6, 2:81:9, 2:82:6) naik ke TERVALIDASI tingkat token** —
  menutup butir lintas-dossier (§9.7). Berkas lama tidak diubah; koreksi dicatat di
  sini.
- **D-236 — Tafsir seimbang 5/5 × 4 (Hamka, Al-Mishbah, tahlili, ringkas lengkap;
  Jalalayn sekunder 5/5) — rentang kesebelas yang sepenuhnya seimbang di Juz 1**;
  nomor halaman Hamka (D-213) dan Al-Mishbah (D-214) tetap DRAF (penomoran
  pemindaian/interpolasi) — tidak diverifikasi ulang ke cetakan sesi ini. **Koreksi
  -diri tim validasi (TERVALIDASI):** U+06E2 mīm kecil ×1 (2:133, `مِنۢ`) sempat
  luput dari draf awal hitungan codepoint tim validasi; berkas tim teks benar —
  bukan codepoint baru (ada sejak 2:10).

**Rekap status §7 (47 butir):** DRAF 35 (D-190, 194, 195, 196, 197, 198, 199, 200,
201, 202, 203, 205, 207, 208, 211, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222,
223, 224, 225, 226, 227, 228, 229, 230, 231, 236); DIPUTUSKAN 7 (D-192, 193, 209,
232, 233, 234, 235); TERVALIDASI 4 (D-204, 206, 210, 212); TERBACA 1 (D-191).

## §8 — Berkas kerja

| Berkas | Isi |
|---|---|
| `dossier-teks-terjemahan-qs-2-131-135.md` | Teks Arab, transliterasi, terjemahan 2019 + Saheeh, hitungan token, halaman/waqf/codepoint, paralelisme, rukuk/rub' (T-190 s.d. T-207) |
| `anotasi-al-baqarah-2-131-135.md` | Anotasi per token, daftar akar, ẓarf, catatan morfologi (A-190 s.d. A-200) |
| `tafsir-al-baqarah-2-131-135.md` | Perbandingan tafsir per ayat, pola ringkas, pluralitas, asbabun nuzul (F-190 s.d. F-212) |
| `validasi-al-baqarah-2-131-135.md` | Verifikasi independen, buka-ulang lokus lama, koreksi antar-tim (V-190 s.d. V-218) |

## §9 — Putusan koordinator (rekonsiliasi antar-tim)

1. **Lema *ilāh* TERVALIDASI lema-spesifik (D-209).** Tim anotasi mencatat
   *ilāh* (2:133:17, 18, 23) TERVALIDASI; tim validasi memverifikasi faktanya
   (halaman morfologi menyatakan akar ʾ-l-h; lema *ilāh* belum pernah muncul sebagai
   token di 2:1–130) tetapi menyerahkan statusnya. Saya memutuskan mengikuti
   konvensi lema-spesifik seri ini: preseden DRAF ʾ-l-h dirumuskan untuk lafaz
   al-jalālah *Allāh* (asal-usul kata yang diperselisihkan), bukan untuk kata benda
   umum *ilāh* — sama seperti n-w-r yang diputus koordinator dossier 2:126–130
   §9.1 (TERVALIDASI untuk *nūr*, DRAF untuk *nār*). Angka final: 25/1 akar,
   45/1 token berkonten. **Bila manusia memutuskan sebaliknya** (DRAF ʾ-l-h mencakup
   seluruh lema berakar ʾ-l-h), ketiga token *ilāh* menjadi DRAF dan token DRAF
   rentang ini menjadi 4.
2. **Lema = 29, bukan 30 (D-233).** Koreksi validasi yang saya terima: tabel §7
   berkas anotasi sendiri hanya memuat 29 lema (3 akar berlema ganda: s-l-m, a-l-h,
   m-w-t).
3. **Koreksi atas berkas tim anotasi (D-232).** *Ibrāhīm* muncul 3× (2:132:3,
   2:133:20, 2:135:10), bukan 2×; *tahtadū* bukan bentuk VIII pertama akar h-d-y
   (sudah ada 2:53:7, 2:70:17); *muslimūn* menutup ayat pertama dan kedua kalinya,
   bukan ketiga; 5 dari 10 pasangan antar-ayat beririsan kosong, bukan 4; kalimat
   "tidak ada ayat utuh yang identik" salah — 2:134 = 2:141.
4. **Koreksi atas berkas tim tafsir (D-234).** Jembatan leksikal *Ibrāhīm* salah
   untuk 2:131 (tidak ada token itu); "2:131 merujuk 6:79 pada ketiga tafsir" hanya
   terverifikasi untuk Al-Mishbah dan tahlili — Hamka tetap DRAF; kehilangan "tidak"
   pada muslimkita.id 2:135 bukan sekadar kesalahan salin situs itu (R33 memuat
   omisi yang sama; muslimkita tampak hibrida).
5. **Halaman 21 dibuka 2:135 (D-193, DIPUTUSKAN).** Dua saksi API sepakat (Quran.com
   + AlQuranCloud) ditambah 8 saksi web independen. Premis penugasan dan prediksi
   penutup dossier 2:126–130 salah; rentang 2:136–140 berada di halaman 21.
6. **AlQuranCloud: T-192 kedaluwarsa untuk sesi ini (D-192).** Tim teks gagal total
   (HTTP 000, 4×); tim validasi mencapai semua endpoint (HTTP 200). Perbandingan
   tiga redaksi §3.8 dan perbandingan `quran-uthmani` §3.9 memakai hasil tim
   validasi. **Peringatan D-138 terverifikasi ulang secara konklusif** (endpoint
   tanpa edisi masih mengembalikan `quran-uthmani-quran-academy`).
7. **Butir lintas-dossier TERTUTUP (D-235).** Buka-ulang 15/15 lokus, semua HTTP 200
   dan berisi: (a) lokus lama ṣ-ḥ-b (2:39:6, 2:81:9, 2:82:6) naik ke TERVALIDASI
   tingkat token — **TERTUTUP PENUH pada tingkat token** (akar sudah TERVALIDASI
   sejak 2:119:9); (b) batch 2:102–2:103: 10 lokus naik ke TERVALIDASI tingkat token
   (2:102:13, 14, 16, 18, 20, 29, 67; 2:103:3, 4, 5), 2 tetap DRAF karena akar
   diperdebatkan (2:102:12 sh-ṭ-n, 2:102:15 n-w-s) — **menutup butir terbuka
   validasi 2:126–130 §11 (lokus 2:103:5 th-w-b) dan M-11/M-12/M-13 dossier
   2:101–105**. Berkas dossier lama tidak diubah; koreksi dicatat di sini.
8. **Teks Arab diverifikasi koordinator sendiri.** SHA-256 berkas Tanzil identik
   dengan nilai terkunci; baris Arab 5/5 MATCH dengan berkas Tanzil; 2:134 ==
   2:141 dikonfirmasi programatis (True). Syaddah total 14 dan tatweel 4
   dikonfirmasi dari berkas Tanzil.
9. **Butir lintas-dossier yang tetap terbuka:** D-48 (revisi ẓarf 2:61–65 —
   KONFLIK, tidak diubah); D-43 (ʾ-w-l untuk *āl*); D-46 (catatan kaki no. 12 pada
   2:29 — revisi dossier 2:26–30 masih tertunda; pindaian validasi sesi ini
   mengonfirmasi tombol #12 memang pada paragraf 2:29 dan isi no. 12 ada di payload
   Bimas); sengketa 7 vs 40 hari pada 2:80; **ṣ-l-w tetap DRAF sebagai butir
   keputusan manusia terbuka** (tidak muncul di rentang ini; 2:135:15
   *al-mushrikīn* adalah sh-r-k, akar berbeda).
10. **Catatan untuk dossier berikutnya (2:136–140):** rukuk 17 = 2:130–141 berakhir
    di 2:141, rukuk 18 mulai 2:142; catatan kaki Kemenag no. 40 ada di 2:143;
    **halaman 21 = 2:135–141 (bukan halaman 20)**; rub' ke-1 hizb 3 (rub 9) dibuka
    2:142; 2:141 identik dengan 2:134 (pasangan ayat identik utuh kedua).
