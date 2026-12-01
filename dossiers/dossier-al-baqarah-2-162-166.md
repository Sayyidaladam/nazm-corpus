# Dossier Al-Baqarah — QS 2:162–166 (Juz 2)

**Prototipe Korpus Al-Qur'an — Lab Korpus Al-Qur'an berbahasa Indonesia.**
**Tanggal:** 2026-12-01 · **Status:** DRAF (menunggu validasi manusia; lihat §7).
**Tim:** teks/terjemahan, anotasi, tafsir, validasi (empat subagen paralel) + koordinator rantai Juz 2.

## Ringkasan eksekutif

- **Token: 104** (2:162 = 9; 2:163 = 9; 2:164 = 43; 2:165 = 31; 2:166 = 12). QAC = Quran.com API v4 (kata saja) = Tanzil (dikurangi tanda mandiri), selisih 0. Bayna.co 404 pada kelima ayat (pola sejak 2:71; tim validasi mencatat beranda 302 dan `wordbyword.jsp` 403 — kode berubah, tetap tidak dapat dipakai). **Kumulatif s.d. 2:166 = 2.962 token** (2.858 s.d. 2:161 + 104); **Juz 2 berjalan = 469 token** (146 + 91 + 51 + 77 + 104).
- **Teks Arab terverifikasi programatis dari berkas Tanzil v1.1** (SHA-256 berkas identik dengan nilai yang dikunci; koordinator memverifikasi ulang 5/5 SHA-256 per ayat — MATCH); **45 syaddah, 0 tertukar; tatweel 1** (2:164, *la-āyātin*) — **rantai empat rentang berturut-turut tanpa tatweel (2:142–146, 2:147–151, 2:152–156, 2:157–161) PUTUS di sini**; total tatweel 2:1–166 menjadi 40. **Tidak ada codepoint baru** vs 2:1–141 maupun vs 2:1–161.
- **Akar Baqarah kini 274 (265 TERVALIDASI, 9 DRAF)** — 8 akar baru sesi ini, semuanya TERVALIDASI: f-l-k, b-th-th, d-b-b, ṣ-r-f, s-ḥ-b, s-kh-r, ḥ-b-b, s-b-b. Tingkat akar rentang: 46 TERVALIDASI / 2 DRAF (ʾ-l-h lema *Allāh*, n-w-s); tingkat token berkonten: 63 TERVALIDASI / 8 DRAF. Komposisi: **71 berkonten + 33 fungsi + 0 nama diri = 104** — rentang pertama tanpa nama diri sejak 2:152–156 (2:157–161 memakai 2 nama diri: aṣ-Ṣafā, al-Marwah).
- **Ẓarf: 4 saksi baru, saksi 27–30** (*baʿda* 2:164:27, *bayna* 2:164:38, *idh* 2:165:21, *idh* 2:166:1); saksi bebas berikutnya 31. *dūni* 2:165:6 (N, berakar) bukan saksi. D-48 (2:61–65) tidak diubah, tetap KONFLIK.
- **2:165 dan 2:166 IDENTIK dengan `text_uthmani` Quran.com** — ayat identik kesebelas dan kedua belas dalam seri (setelah 2:128, 2:134, 2:137, 2:141, 2:142, 2:147, 2:148, 2:150, 2:152, 2:158). Selisih lain hanya sisipan tatweel Quran.com (9).
- **2:162 ternormalisasi identik dengan 3:88** (mentah berbeda hanya waqf ۖ) — pasangan identik utuh KETIGA dalam seri (setelah 2:47 = 2:122 dan 2:134 = 2:141; yang terakhir ini identik hanya setelah normalisasi — konvensi terbuka, lihat §9.2 butir 3).
- **Satu catatan kaki Kemenag pada rentang ini: no. 47 di 2:164** (pergantian malam dan siang — rotasi bumi, angin, layar, awan, hujan) — nomor DAN isi dari payload Bimas. Rantai penomoran: 46 (2:160) → **47 (2:164)**; no. 48 berikutnya di 2:178.
- **Rukuk 20 (= 2:153–163) berakhir di 2:163; rukuk 21 (= 2:164–167) dibuka 2:164** (Quran.com, AlQuranCloud, ʿain kecil U+08D6 di akhir Arab Bimas 2:163). **Halaman 24 (= 2:154–163, 10 ayat) berakhir; halaman 25 (= 2:164–169, 6 ayat) dibuka 2:164.** Rubʿ 10 berlanjut.
- **Waqf sama penuh 1/5 ayat (2:166); berbeda 4/5 (2:162, 2:163, 2:164, 2:165).** Bimas menambah ۖ ×1 (2:164 sesudah *dābbatin*) dan ۙ ×3 (2:165, menempel), serta mengganti ۖ→ۚ pada 2:162–163 dan ۖ→ۗ/ۗ→ۙ pada 2:165.
- **Tafsir: rentang seimbang ke-17 berturut-turut** (Hamka 5/5, Al-Mishbah 5/5, tahlili 5/5, ringkas 5/5; tidak ada uraian kosong). **Pola ringkas BERLANJUT PENUH 5/5 TURUNAN DEKAT (SEBAGIAN)** — rentang penuh ketiga berturut-turut dalam rantai baru (2:152–156, 2:157–161, 2:162–166). Duplikasi blok terverifikasi programatis (md5): ringkas 2:162 = ringkas 2:161 (blok 159–161 kini menjadi blok 159–162); tahlili 2:162 = tahlili 2:161; tahlili 2:166 = tahlili 2:167 (berlabel "(166, 167)"); ringkas 2:166 ≠ ringkas 2:167. Pluralitas kunci: Ar-Rahman vs Ar-Rahim (2:163); andad dan cinta yang membagi tauhid (2:165); makna *asbāb* (2:166).
- **D-138 terverifikasi ulang, ketujuh kalinya.** AlQuranCloud `quran-uthmani` eksplisit 2/5 identik dengan Tanzil (2:162, 2:166); waqf AQC = Tanzil 5/5.
- **Dua koreksi lintas-dossier diputuskan koordinator (§9.2):** (1) klaim D-496 (array `footnotes` Bimas bergeser satu ayat) **DIPERTANYAKAN** — dua parse per-objek independen (validasi + teks) menunjukkan footnotes sejajar persis dengan tombol display; (2) daftar 'ain kecil Bimas Surah 2 **dikoreksi dari 21 menjadi 40 entri** (= 40 rukuk Al-Baqarah).
- **Daftar DRAF final: D-505 s.d. D-562 (58 butir)** (§7). Nomor D- final rentang berikutnya dari D-563.

## §1 — Metadata

| Butir | Nilai |
|---|---|
| Rentang | QS 2:162–166 (5 ayat, Juz 2, hizb 3) |
| Token rentang | 104 (QAC; selisih 0 vs Quran.com kata saja) |
| Kumulatif s.d. 2:166 | 2.962 token (Juz 1 final 2.493 + Juz 2 berjalan 469) |
| Juz 2 berjalan | 469 token (146 + 91 + 51 + 77 + 104) |
| Akar Baqarah | 274 (265 TERVALIDASI, 9 DRAF) — 8 akar baru sesi ini |
| Lema rentang | 50 (konvensi D-320; D-288 tetap terbuka) |
| Teks Arab | Tanzil Uthmani v1.1, SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (identik dengan nilai yang dikunci) |
| Morfologi | QAC Leeds `wordmorphology.jsp`, 104/104 halaman dibuka, 0 gagal, tanpa 429 |
| Terjemahan | Kemenag Edisi Penyempurnaan 2019 (bacaan langsung Bimas; atribusi DRAF) + Saheeh International (Quran.com API v4 resource 20) |
| Tafsir | Hamka, Quraish Shihab (Al-Mishbah), Kemenag tahlili + ringkas — semua dibaca langsung sesi ini, 5/5 |
| Tanggal | 2026-12-01 |
| Status | DRAF (menunggu validasi manusia) |

## §2 — Standar edisi

Mengikuti `standar-korpus.md` §3 (teks Tanzil programatis, verifikasi byte-per-byte; morfologi QAC lewat `wordmorphology.jsp`, disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas, JANGAN pakai Quran.com API resource 33 sebagai saksi 2019; Inggris Saheeh International; transliterasi SKB 1987 satu sistem; status TERVALIDASI/DRAF per akar; uraian tafsir kosong TIDAK BOLEH diisi dari tafsir lain; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani vs imla'i belum diputuskan).

- **Definisi token = token QAC**; tanda waqf mandiri dan penanda rubʿ bukan token (keputusan D-62). Selisih token spasi mentah Tanzil (108) vs QAC (104) sepenuhnya dijelaskan 4 tanda waqf mandiri: ۖ 2:162; ۖ 2:163; ۖ + ۗ 2:165.
- **Klasifikasi ẓarf per lokus** berdasarkan halaman morfologi QAC, bukan label T/LOC saja (keputusan D-35). D-48 (revisi ẓarf 2:61–65) tetap KONFLIK, tidak diubah.
- **Peringatan D-138:** AlQuranCloud tidak stabil; bila dipakai, pakai edisi `quran-uthmani` EKSPLISIT, jangan jadikan saksi utama; host `api.alquran.cloud` berhasil, `api.alqurancloud.com` gagal.
- **Peringatan D-328:** kepala ayat Al-Mishbah wajib diperiksa langsung pada PDF/cetakan; pertukaran terjemahan 147/148 TERKONFIRMASI ada di dalam buku, bukan artefak ekstraksi. Pada rentang ini kepala ayat diperiksa langsung pada PDF — tidak ada pertukaran (D-558).
- **F-334:** atribusi "ringkas Kemenag" dipertanyakan; teks ringkas litequran.net verbatim sama dengan "Tafsir Al-wajiz" Zuhaili; perlu konfirmasi cetakan; JANGAN ubah label retroaktif.

## §3 — Teks per ayat

### §3.1 — Verifikasi teks Arab Tanzil (byte-per-byte)

- SHA-256 berkas Tanzil: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — identik dengan nilai yang dikunci.
- **5/5 baris Arab di bawah diekstrak programatis dari berkas Tanzil dan diverifikasi byte-per-byte** (SHA-256 per ayat di §3.2 cocok dengan baris berkas — koordinator memverifikasi ulang 5/5 MATCH; tidak ada penyalinan dari tampilan/web).
- **45 syaddah** (2:162 ×1, 2:163 ×4, 2:164 ×17, 2:165 ×17, 2:166 ×6), semuanya berpola kanonik (huruf + syaddah), **0 pola tertukar** — diperiksa programatis per posisi syaddah.
- **Tatweel 1** di seluruh rentang — hanya di 2:164, pada kata *la-āyātin* ("لَـَٔايَٰتٍ": lām + fathah + tatweel + hamzah-atas U+0654 + fathah + alif) (D-528). Total tatweel 2:1–161 = 39; 2:1–166 = **40**.
- **Tidak ada codepoint baru** vs 2:1–141 maupun vs 2:1–161 (D-529) (perbandingan programatis himpunan codepoint 2:162–166 terhadap 2:1–141 dan 2:1–161 menghasilkan himpunan kosong). Tanzil rentang ini memuat hamzah-atas U+0654 (2:164 ×1, pada tatweel di atas) dan waqf qalā U+06D7 (2:165 ×1) — keduanya tidak ada pada rentang 2:157–161.

### §3.2 — Teks Arab (Tanzil v1.1, salinan persis dari berkas)

#### QS 2:162

خَٰلِدِينَ فِيهَا ۖ لَا يُخَفَّفُ عَنْهُمُ ٱلْعَذَابُ وَلَا هُمْ يُنظَرُونَ

#### QS 2:163

وَإِلَٰهُكُمْ إِلَٰهٌ وَٰحِدٌ ۖ لَّآ إِلَٰهَ إِلَّا هُوَ ٱلرَّحْمَٰنُ ٱلرَّحِيمُ

#### QS 2:164

إِنَّ فِى خَلْقِ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضِ وَٱخْتِلَٰفِ ٱلَّيْلِ وَٱلنَّهَارِ وَٱلْفُلْكِ ٱلَّتِى تَجْرِى فِى ٱلْبَحْرِ بِمَا يَنفَعُ ٱلنَّاسَ وَمَآ أَنزَلَ ٱللَّهُ مِنَ ٱلسَّمَآءِ مِن مَّآءٍ فَأَحْيَا بِهِ ٱلْأَرْضَ بَعْدَ مَوْتِهَا وَبَثَّ فِيهَا مِن كُلِّ دَآبَّةٍ وَتَصْرِيفِ ٱلرِّيَٰحِ وَٱلسَّحَابِ ٱلْمُسَخَّرِ بَيْنَ ٱلسَّمَآءِ وَٱلْأَرْضِ لَـَٔايَٰتٍ لِّقَوْمٍ يَعْقِلُونَ

#### QS 2:165

وَمِنَ ٱلنَّاسِ مَن يَتَّخِذُ مِن دُونِ ٱللَّهِ أَندَادًا يُحِبُّونَهُمْ كَحُبِّ ٱللَّهِ ۖ وَٱلَّذِينَ ءَامَنُوٓا۟ أَشَدُّ حُبًّا لِّلَّهِ ۗ وَلَوْ يَرَى ٱلَّذِينَ ظَلَمُوٓا۟ إِذْ يَرَوْنَ ٱلْعَذَابَ أَنَّ ٱلْقُوَّةَ لِلَّهِ جَمِيعًا وَأَنَّ ٱللَّهَ شَدِيدُ ٱلْعَذَابِ

#### QS 2:166

إِذْ تَبَرَّأَ ٱلَّذِينَ ٱتُّبِعُوا۟ مِنَ ٱلَّذِينَ ٱتَّبَعُوا۟ وَرَأَوُا۟ ٱلْعَذَابَ وَتَقَطَّعَتْ بِهِمُ ٱلْأَسْبَابُ

| Ayat | Panjang (karakter) | Tanpa spasi | Byte UTF-8 | SHA-256 teks ayat (penuh) |
|---|---|---|---|---|
| 2:162 | 75 | 66 | 141 | `d7b72d45b25b0d5e098973f29b2352b139738a2d03d8191d7d20a137eaf1355d` |
| 2:163 | 81 | 72 | 153 | `57fcae8ca13649c59cdd020875d5b3a0b2c875466dcd3715446566ffd5828bd0` |
| 2:164 | 385 | 343 | 728 | `275a812bafb5d3c0d749c015989816e8c8ee28abd183fc8be7f617d154548433` |
| 2:165 | 268 | 236 | 504 | `4df801b60dfb40fb522ecbef83ea5fa27349e31af70118458358d2e3f586cedb` |
| 2:166 | 119 | 108 | 227 | `edb11f038fa60f83d27983886f40c4c5eb7c0eb709588d6bf6de12e6c13924bd` |

### §3.3 — Hitungan token (segmentasi QAC vs Quran.com API v4)

| Ayat | QAC | Quran.com (kata saja) | Quran.com (termasuk `end`) | Token spasi mentah Tanzil | Selisih QAC vs Quran.com |
|---|---|---|---|---|---|
| 2:162 | 9 | 9 | 10 | 10 | 0 |
| 2:163 | 9 | 9 | 10 | 10 | 0 |
| 2:164 | 43 | 43 | 44 | 43 | 0 |
| 2:165 | 31 | 31 | 32 | 33 | 0 |
| 2:166 | 12 | 12 | 13 | 12 | 0 |
| **Total** | **104** | **104** | **109** | **108** | **0** |

**Kumulatif:** s.d. 2:161 = 2.858 token; rentang ini = **104 token**; total **s.d. 2:166 = 2.962 token**; Juz 2 berjalan = **469 token** (146 + 91 + 51 + 77 + 104).

Selisih token spasi mentah vs QAC sepenuhnya dijelaskan tanda waqf yang berdiri sebagai token spasi tersendiri (4 tanda): 2:162: 10 − 1 (ۖ ×1) = 9; 2:163: 10 − 1 (ۖ ×1) = 9; 2:164: 43 − 0 = 43; 2:165: 33 − 2 (ۖ ×1, ۗ ×1) = 31; 2:166: 12 − 0 = 12. Tidak ada perbedaan segmentasi kata antara QAC dan Quran.com di rentang ini.

QAC: halaman word-by-word HTTP 200 via curl langsung (jeda ±1 detik, tanpa 429). **Anomali halaman bersama (D-507):** `wordbyword.jsp` untuk 2:162 dan 2:163 mengembalikan halaman yang **byte-identik** (35.013 byte) berisi tautan morfologi kedua ayat sekaligus (2:162 ×9 + 2:163 ×9 = 18 tautan); 2:165 dan 2:166 juga berbagi halaman byte-identik (46.405 byte; 31 + 12 = 43 tautan); 2:164 berdiri sendiri (45.928 byte; 43 tautan). **2:162 TIDAK berbagi halaman dengan 2:161** — halaman 2:161 (38.402 byte, 11 + 13 = 24 tautan) sama persis ukurannya dengan halaman bersama 2:160/2:161 pada dossier lalu, dan berbeda byte dari halaman 2:162/2:163. **Hitungan 2:162 (9) diverifikasi secara khusus** sesuai peringatan dossier lalu: pemeriksaan langsung `wordmorphology.jsp` (HTTP 200) pada lokus (2:162:1) dan (2:162:9) — keduanya HTTP 200 dengan lokasi yang benar — serta Quran.com (kata saja = 9) dan hitungan tautan halaman bersama (18 − 9 = 9). Pemeriksaan langsung `wordmorphology.jsp` juga dilakukan untuk (2:163:1), (2:163:9), (2:164:1), (2:164:43), (2:165:1), (2:165:31), (2:166:1), (2:166:12) — semuanya HTTP 200 (total 10 lokus). Tim anotasi mengukur ukuran byte yang berbeda untuk halaman bersama yang sama (35.374 / 46.766 / 46.289 / 38.763 byte; lihat §9.1 butir 3) — fakta berbagi halaman dan hitungan tautan disepakati; selisih ukuran dicatat apa adanya.

### §3.4 — Transliterasi (SKB 1987) — bacaan langsung Bimas

Transliterasi di bawah adalah **Latin Bimas persis dari laman** (`bimasislam.kemenag.go.id/al-quran/al-baqarah`, dibaca langsung 2026-12-01), bukan produksi tim. Audit tim atas Latin Bimas ada di bawah tiap ayat.

#### QS 2:162

*Khālidīna fīhā, lā yukhaffafu ‘anhumul-‘ażābu wa lā hum yunẓarūn(a).*

Audit: *fīhā,* memakai koma sesudah *fīhā* (D-517); *‘anhumul-‘ażābu* (ʿan + hum + al-ʿadhāb → *‘anhumul-*, D-517); *wa lā hum* (wa + lā + hum berspasi).

#### QS 2:163

*Wa ilāhukum ilāhuw wāḥid(un), lā ilāha illā huwar-raḥmānur-raḥīm(u).*

Audit: *ilāhuw wāḥid(un)* (ilāhun + wāḥidun → *ilāhuw*, D-518); *huwar-raḥmānur-raḥīm(u)* (huwa + ar-raḥmān + ar-raḥīm → *huwar-…-r-*, D-518); *wa ilāhukum* (wa + ilāhukum berspasi).

#### QS 2:164

*Inna fī khalqis-samāwāti wal-arḍi wakhtilāfil-laili wan-nahāri wal-fulkil-latī tajrī fil-baḥri bimā yanfa‘un-nāsa wa mā anzalallāhu minas-samā'i mim mā'in fa aḥyā bihil-arḍa ba‘da mautihā wa baṡṡa fīhā min kulli dābbah(tin), wa taṣrīfir-riyāḥi was-saḥābil-musakhkhari bainas-samā'i wal-arḍi la'āyātil liqaumiy ya‘qilūn(a).*

Audit: *khalqis-samāwāti* (khalqi + s-samāwāt); *wakhtilāfil-laili* (wa + khtilāfi + l-layl); *wal-fulkil-latī* (wa + l-fulk + al-latī); *fil-baḥri* (fī + l-baḥr); *wa mā anzalallāhu* (wa + mā berspasi — bandingkan *fa aḥyā* yang juga berspasi; D-519); *minas-samā'i mim mā'in* (min + s-samāʾ; min + māʾ → *mim*, D-519); *bihil-arḍa* (bihi + al-arḍ); *dābbah(tin),* memakai koma; *wa taṣrīfir-riyāḥi* (wa + taṣrīfi + r-riyāḥ); *was-saḥābil-musakhkhari* (wa + s-saḥāb + al-musakhkhar); *bainas-samā'i wal-arḍi* (bayna + s-samāʾ; wa + l-arḍ); *la'āyātil liqaumiy* (la-āyātin + li-qawmin → *liqaumiy*, D-519).

#### QS 2:165

*Wa minan-nāsi may yattakhiżu min dūnillāhi andāday yuḥibbūnahum kaḥubbillāh(i), wal-lażīna āmanū asyaddu ḥubbal lillāh(i), wa lau yaral-lażīna ẓalamū iż yaraunal-‘ażāb(a), annal-quwwata lillāhi jamī‘ā(n), wa annallāha syadīdul-‘ażāb(i).*

Audit: *minan-nāsi* (min + n-nās); *may yattakhiżu* (man + yattakhidhu → *may*, D-520); *min dūnillāhi* (min + dūni + llāh); *andāday yuḥibbūnahum* (andādan + yuḥibbūnahum → *andāday*); *kaḥubbillāh(i)* (ka-ḥubbi + llāh); *wal-lażīna* (wa + l-ladhīna); *ḥubbal lillāh(i)* (ḥubban + lillāh → *ḥubbal*, spasi dipertahankan); *wa lau yaral-lażīna* (wa + law berspasi — bandingkan *wal-lażīna* yang tersambung; D-520); *iż yaraunal-‘ażāb(a)* (idh + yarawna → *iż yarauna-*); *annal-quwwata* (anna + al-quwwah); *wa annallāha* (wa + anna + Allāh → *wa annallāha*, D-520).

#### QS 2:166

*Iż tabarra'al-lażīnattubi‘ū minal-lażīnattaba‘ū wa ra'awul-‘ażāba wa taqaṭṭa‘at bihimul-asbāb(u).*

Audit: *tabarra'al-lażīnattubi‘ū* (tabarraʾa + al-ladhīna + uttubiʿū → rantai tiga kata tersambung, D-521); *minal-lażīnattaba‘ū* (min + al-ladhīna + uttabaʿū); *ra'awul-‘ażāba* (raʾaw + al-ʿadhāb); *bihimul-asbāb(u)* (bihim + al-asbāb).

### §3.5 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — bacaan langsung Bimas

Terjemahan di bawah adalah **bacaan langsung laman Bimas** (dibaca 2026-12-01), atribusi Edisi Penyempurnaan 2019 **DRAF** (D-505). Catatan kaki pada rentang ini: no. 47 (2:164) — lihat §3.5.1.

#### QS 2:162

Mereka kekal di dalamnya (laknat). Tidak akan diringankan azab dari mereka, dan mereka tidak diberi penangguhan.

#### QS 2:163

Tuhan kamu adalah Tuhan Yang Maha Esa. Tidak ada tuhan selain Dia Yang Maha Pengasih lagi Maha Penyayang.

#### QS 2:164

Sesungguhnya pada penciptaan langit dan bumi, pergantian malam dan siang, bahtera yang berlayar di laut dengan (muatan) yang bermanfaat bagi manusia, apa yang Allah turunkan dari langit berupa air, lalu dengannya Dia menghidupkan bumi setelah mati (kering), dan Dia menebarkan di dalamnya semua jenis hewan, dan pengisaran angin dan awan yang dikendalikan antara langit dan bumi, (semua itu) sungguh merupakan tanda-tanda (kebesaran Allah) bagi kaum yang mengerti.

#### QS 2:165

Di antara manusia ada yang menjadikan (sesuatu) selain Allah sebagai tandingan-tandingan (bagi-Nya) yang mereka cintai seperti mencintai Allah. Adapun orang-orang yang beriman sangat kuat cinta mereka kepada Allah. Sekiranya orang-orang yang berbuat zalim itu melihat, ketika mereka melihat azab (pada hari Kiamat), bahwa kekuatan itu semuanya milik Allah dan bahwa Allah sangat keras azab-Nya, (niscaya mereka menyesal).

#### QS 2:166

(Yaitu) ketika orang-orang yang diikuti berlepas tangan dari orang-orang yang mengikuti saat mereka (orang-orang yang diikuti) melihat azab, dan (ketika) segala hubungan antara mereka terputus.

#### §3.5.1 — Catatan kaki Kemenag 2019 di rentang ini — ADA 1 (D-506)

- **No. 47 — 2:164**, tombol menempel sesudah "pergantian malam dan siang,". Isi (dibaca dari payload Bimas): *"Pergantian malam dan siang akibat rotasi bumi menggerakkan udara secara global berupa angin. Dengan angin, kapal dapat bergerak menggunakan layar. Angin pula yang menggerakkan uap air dari lautan hingga membentuk awan lalu mendorongnya ke daratan hingga tercurah sebagai hujan. Dengan hujan itu, tumbuhlah tumbuhan yang menghidupi beragam jenis hewan."*
- **Tidak ada tombol catatan kaki pada paragraf terjemahan 2:162, 2:163, 2:165, maupun 2:166** (pemeriksaan programatis atas blok `bi-ayat-trans` masing-masing ayat; 0 tombol).
- Rantai penomoran: … 43, 44, 45 (2:158) → 46 (2:160) → **47 (2:164)**. Daftar `footnotes` pada laman Bimas memuat no. 4–82 (79 entri); isi no. 47 di atas dibaca dari payload (`"no":47,"text":"…"`) — isi tetap DRAF sampai verifikasi PDF/cetakan resmi 2019 (D-505, D-506). Catatan kaki berikutnya, no. 48, berada di 2:178 (di luar rentang; isinya terbaca dari payload yang sama).
- **Pergeseran array payload (peringatan dossier 2:157–161, D-496):** pada ayat ini TIDAK teramati pergeseran — array `footnotes` no. 47 menempel pada record yang sama dengan `translationId` 2:164 (diperiksa programatis; hal yang sama berlaku untuk no. 46 pada record 2:160 dan no. 48 pada record 2:178). Tombol display tetap dipakai sebagai jangkar yang benar, bukan array payload mentah (D-536; putusan koordinator §9.2 butir 1).

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

Ejaan "Saheeh" dan edisinya masih DRAF. **Teks terjemahan Saheeh dari API memuat penanda `<sup>` catatan kaki pada 0/5 ayat** (D-527) — berbeda dengan rentang lalu (×3 pada 2:158, ×1 pada 2:159, ×1 pada 2:160).

#### QS 2:162

Abiding eternally therein. The punishment will not be lightened for them, nor will they be reprieved.

#### QS 2:163

And your god is one God. There is no deity [worthy of worship] except Him, the Entirely Merciful, the Especially Merciful.

#### QS 2:164

Indeed, in the creation of the heavens and the earth, and the alternation of the night and the day, and the [great] ships which sail through the sea with that which benefits people, and what Allāh has sent down from the heavens of rain, giving life thereby to the earth after its lifelessness and dispersing therein every [kind of] moving creature, and [His] directing of the winds and the clouds controlled between the heaven and earth are signs for a people who use reason.

#### QS 2:165

And [yet], among the people are those who take other than Allāh as equals [to Him]. They love them as they [should] love Allāh. But those who believe are stronger in love for Allāh. And if only they who have wronged would consider [that] when they see the punishment, [they will be certain] that all power belongs to Allāh and that Allāh is severe in punishment.

#### QS 2:166

[And they should consider that] when those who have been followed disassociate themselves from those who followed [them], and they [all] see the punishment, and cut off from them are the ties [of relationship],

**Catatan terjemahan (D-534):** Saheeh 2:162 ("Abiding eternally therein.") dan 2:166 ("[And they should consider that] when…") adalah kalimat lanjutan dari ayat sebelumnya (2:161 dan 2:165) — 2:162 tanpa subjek eksplisit, 2:166 dibuka kurung siku dan berakhir koma (bersambung ke 2:167). Saheeh 2:164 memakai sisipan kurung siku ×3 ("[great] ships", "every [kind of] moving creature", "[His] directing"); Saheeh 2:165 memakai kurung siku ×5 ("[yet]", "[to Him]", "[should]", "[that]", "[they will be certain]"). Perbedaan pilihan terjemahan dicatat, tidak diputuskan.

### §3.7 — Perbandingan redaksi: 2019 vs Quran.com resource 33 vs pra-2019

Resource 33 (Quran.com API v4, "Indonesian Ministry of Religious Affairs") diperlakukan sebagai **redaksi ketiga**, bukan saksi 2019 dan bukan redaksi lama. Teks R33 diambil langsung dari API pada 2026-12-01. **Pra-2019 tersedia sesi ini** — AlQuranCloud `id.indonesian`, HTTP 200 kelima ayat (via host `.cloud`). Tidak ada artefak soft hyphen U+00AD pada R33 rentang ini (0/5 ayat) maupun pada Saheeh (0/5 ayat). **Tidak ada kesalahan negasi seperti R33 2:135 pada rentang ini.** Tidak ada varian redaksi pada 2:162–166 yang membalik makna ayat.

#### 2:162

- **2019:** "Mereka kekal di dalamnya (laknat). Tidak akan diringankan azab dari mereka, dan mereka tidak diberi penangguhan."
- **R33:** "mereka kekal di dalamnya (laknat), tidak akan diringankan azabnya, dan mereka tidak diberi penangguhan."
- **Pra-2019:** "Mereka kekal di dalam laknat itu; tidak akan diringankan siksa dari mereka dan tidak (pula) mereka diberi tangguh."
- **Beda diagnostik (D-522):** **dua kalimat** (2019 — titik sesudah "(laknat)") vs **satu kalimat berkoma** (R33 — koma sesudah "(laknat)"); **"azab dari mereka"** (2019) vs **"azabnya"** (R33) vs **"siksa dari mereka"** (pra); **"di dalamnya (laknat)"** (2019/R33) vs **"di dalam laknat itu"** (pra); "tidak diberi penangguhan" (2019/R33) vs "tidak (pula) mereka diberi tangguh" (pra); 2019 dibuka huruf besar "Mereka", R33 dibuka huruf kecil "mereka" (lanjutan kalimat 2:161).

#### 2:163

- **2019:** "Tuhan kamu adalah Tuhan Yang Maha Esa. Tidak ada tuhan selain Dia Yang Maha Pengasih lagi Maha Penyayang."
- **R33:** "Dan Tuhan kamu adalah Tuhan Yang Maha Esa, tidak ada tuhan selain Dia, Yang Maha Pengasih, Maha Penyayang."
- **Pra-2019:** "Dan Tuhanmu adalah Tuhan Yang Maha Esa; tidak ada Tuhan melainkan Dia Yang Maha Pemurah lagi Maha Penyayang."
- **Beda diagnostik (D-523):** **"Tuhan kamu adalah"** (2019, tanpa "Dan" pembuka) vs **"Dan Tuhan kamu adalah"** (R33) vs **"Dan Tuhanmu adalah"** (pra); **dua kalimat** (2019 — titik sesudah "Maha Esa") vs **satu kalimat berkoma** (R33 — koma) vs **dua klausa bertitik-koma** (pra — ";"); **"Tidak ada tuhan selain Dia"** (2019/R33) vs **"tidak ada Tuhan melainkan Dia"** (pra); **"Yang Maha Pengasih lagi Maha Penyayang"** (2019) vs **"Yang Maha Pengasih, Maha Penyayang"** (R33) vs **"Yang Maha Pemurah lagi Maha Penyayang"** (pra); "tuhan" (2019/R33) vs "Tuhan" (pra).

#### 2:164

- **2019:** "Sesungguhnya pada penciptaan langit dan bumi, pergantian malam dan siang, bahtera yang berlayar di laut dengan (muatan) yang bermanfaat bagi manusia, apa yang Allah turunkan dari langit berupa air, lalu dengannya Dia menghidupkan bumi setelah mati (kering), dan Dia menebarkan di dalamnya semua jenis hewan, dan pengisaran angin dan awan yang dikendalikan antara langit dan bumi, (semua itu) sungguh merupakan tanda-tanda (kebesaran Allah) bagi kaum yang mengerti."
- **R33:** "Sesungguhnya pada penciptaan langit dan bumi, pergantian malam dan siang, kapal yang berlayar di laut dengan (muatan) yang bermanfaat bagi manusia, apa yang diturunkan Allah dari langit berupa air, lalu dengan itu dihidupkan-Nya bumi setelah mati (kering), dan Dia tebarkan di dalamnya bermacam-macam binatang, dan perkisaran angin dan awan yang dikendalikan antara langit dan bumi, (semua itu) sungguh, merupakan tanda-tanda (kebesaran Allah) bagi orang-orang yang mengerti."
- **Pra-2019:** "Sesungguhnya dalam penciptaan langit dan bumi, silih bergantinya malam dan siang, bahtera yang berlayar di laut membawa apa yang berguna bagi manusia, dan apa yang Allah turunkan dari langit berupa air, lalu dengan air itu Dia hidupkan bumi sesudah mati (kering)-nya dan Dia sebarkan di bumi itu segala jenis hewan, dan pengisaran angin dan awan yang dikendalikan antara langit dan bumi; sungguh (terdapat) tanda-tanda (keesaan dan kebesaran Allah) bagi kaum yang memikirkan."
- **Beda diagnostik (D-524):** **"bahtera"** (2019/pra) vs **"kapal"** (R33); **"apa yang Allah turunkan"** (2019/pra) vs **"apa yang diturunkan Allah"** (R33); **"lalu dengannya Dia menghidupkan bumi"** (2019) vs **"lalu dengan itu dihidupkan-Nya bumi"** (R33) vs **"lalu dengan air itu Dia hidupkan bumi"** (pra); **"Dia menebarkan di dalamnya semua jenis hewan"** (2019) vs **"Dia tebarkan di dalamnya bermacam-macam binatang"** (R33) vs **"Dia sebarkan di bumi itu segala jenis hewan"** (pra); **"pengisaran angin"** (2019/pra) vs **"perkisaran angin"** (R33); **"(semua itu) sungguh merupakan"** (2019) vs **"(semua itu) sungguh, merupakan"** (R33) vs **"sungguh (terdapat) tanda-tanda (keesaan dan kebesaran Allah)"** (pra); **"bagi kaum yang mengerti"** (2019) vs **"bagi orang-orang yang mengerti"** (R33) vs **"bagi kaum yang memikirkan"** (pra); "pada penciptaan" (2019/R33) vs "dalam penciptaan" (pra); "pergantian malam dan siang" (2019/R33) vs "silih bergantinya malam dan siang" (pra).

#### 2:165

- **2019:** "Di antara manusia ada yang menjadikan (sesuatu) selain Allah sebagai tandingan-tandingan (bagi-Nya) yang mereka cintai seperti mencintai Allah. Adapun orang-orang yang beriman sangat kuat cinta mereka kepada Allah. Sekiranya orang-orang yang berbuat zalim itu melihat, ketika mereka melihat azab (pada hari Kiamat), bahwa kekuatan itu semuanya milik Allah dan bahwa Allah sangat keras azab-Nya, (niscaya mereka menyesal)."
- **R33:** "Dan di antara manusia ada orang yang menyembah tuhan selain Allah sebagai tandingan, yang mereka cintai seperti mencintai Allah. Adapun orang-orang yang beriman sangat besar cintanya kepada Allah. Sekiranya orang-orang yang berbuat zalim itu melihat, ketika mereka melihat azab (pada hari Kiamat), bahwa kekuatan itu semuanya milik Allah dan bahwa Allah sangat berat azab-Nya (niscaya mereka menyesal)."
- **Pra-2019:** "Dan diantara manusia ada orang-orang yang menyembah tandingan-tandingan selain Allah; mereka mencintainya sebagaimana mereka mencintai Allah. Adapun orang-orang yang beriman amat sangat cintanya kepada Allah. Dan jika seandainya orang-orang yang berbuat zalim itu mengetahui ketika mereka melihat siksa (pada hari kiamat), bahwa kekuatan itu kepunyaan Allah semuanya, dan bahwa Allah amat berat siksaan-Nya (niscaya mereka menyesal)."
- **Beda diagnostik (D-525):** **"Di antara manusia ada yang menjadikan (sesuatu) selain Allah sebagai tandingan-tandingan (bagi-Nya)"** (2019) vs **"Dan di antara manusia ada orang yang menyembah tuhan selain Allah sebagai tandingan"** (R33 — "tandingan" tunggal, tanpa "(bagi-Nya)") vs **"Dan diantara manusia ada orang-orang yang menyembah tandingan-tandingan selain Allah"** (pra); **"sangat kuat cinta mereka kepada Allah"** (2019) vs **"sangat besar cintanya kepada Allah"** (R33) vs **"amat sangat cintanya kepada Allah"** (pra); **"Sekiranya orang-orang yang berbuat zalim itu melihat"** (2019/R33) vs **"Dan jika seandainya orang-orang yang berbuat zalim itu mengetahui"** (pra); **"sangat keras azab-Nya"** (2019) vs **"sangat berat azab-Nya"** (R33/pra); "mereka cintai seperti mencintai Allah" (2019/R33) vs "mereka mencintainya sebagaimana mereka mencintai Allah" (pra); "azab (pada hari Kiamat)" (2019/R33) vs "siksa (pada hari kiamat)" (pra); "kekuatan itu semuanya milik Allah" (2019/R33) vs "kekuatan itu kepunyaan Allah semuanya" (pra). R33 memakai penanda catatan kaki Quran.com ×1 pada "berbuat zalim itu" (bukan catatan kaki Kemenag, D-527).

#### 2:166

- **2019:** "(Yaitu) ketika orang-orang yang diikuti berlepas tangan dari orang-orang yang mengikuti saat mereka (orang-orang yang diikuti) melihat azab, dan (ketika) segala hubungan antara mereka terputus."
- **R33:** "(Yaitu) ketika orang-orang yang diikuti berlepas tangan dari orang-orang yang mengikuti, dan mereka melihat azab, dan (ketika) segala hubungan antara mereka terputus."
- **Pra-2019:** "(Yaitu) ketika orang-orang yang diikuti itu berlepas diri dari orang-orang yang mengikutinya, dan mereka melihat siksa; dan (ketika) segala hubungan antara mereka terputus sama sekali."
- **Beda diagnostik (D-526):** **"saat mereka (orang-orang yang diikuti) melihat azab"** (2019 — glosa "(orang-orang yang diikuti)" eksplisit) vs **"dan mereka melihat azab"** (R33) vs **"dan mereka melihat siksa"** (pra); **"berlepas tangan"** (2019/R33) vs **"berlepas diri"** (pra); "orang-orang yang mengikuti" (2019/R33) vs "orang-orang yang mengikutinya" (pra); "segala hubungan antara mereka terputus" (2019/R33) vs "segala hubungan antara mereka terputus sama sekali" (pra); "azab" (2019/R33) vs "siksa" (pra). Ketiga redaksi berakhir titik.

### §3.8 — Halaman mushaf, tanda waqf, dan codepoint khusus

#### §3.8.1 — Halaman Mushaf Madinah (DRAF sampai cek cetak — mengikuti konvensi seri)

| Ayat | Quran.com `page_number` | AlQuranCloud `page` | Keterangan |
|---|---|---|---|
| 2:162 | 24 | 24 | Halaman 24 berlanjut; halaman 24 berakhir 2:163 |
| 2:163 | 24 | 24 | Halaman 24 berakhir |
| 2:164 | 25 | 25 | **Halaman 25 dibuka** |
| 2:165 | 25 | 25 | Halaman 25 berlanjut |
| 2:166 | 25 | 25 | Halaman 25 berlanjut |

**Halaman 24 = 2:154–163 (10 ayat)** — Quran.com `by_page/24` = 10 ayat: 2:154, 2:155, 2:156, 2:157, 2:158, 2:159, 2:160, 2:161, 2:162, 2:163; AlQuranCloud sama.
**Halaman 25 = 2:164–169 (6 ayat)** — Quran.com `by_page/25` = 6 ayat: 2:164, 2:165, 2:166, 2:167, 2:168, 2:169; AlQuranCloud sama (D-515).

#### §3.8.2 — Tanda waqf — Tanzil (Madinah) vs Bimas (Mushaf Standar Indonesia, baca langsung)

Arti tanda: ۖ U+06D6 *ṣalā*; ۗ U+06D7 *qalā*; ۚ U+06DA *jīm*; ۙ U+06D9 *lā* (jangan berhenti); ۘ U+06D8 *mīm* (waqf lāzim).

| Ayat | Tanzil (posisi) | Bimas (posisi) | Selisih |
|---|---|---|---|
| 2:162 | ۖ stl. *fīhā* (mandiri) | ۚ stl. *fīhā* (mandiri) | **Berbeda** — ۖ→ۚ |
| 2:163 | ۖ stl. *wāḥidun* (mandiri) | ۚ menempel stl. *wāḥidun* (spasi ganda sesudahnya); ࣖ (U+08D6, ʿain kecil) di akhir ayat | **Berbeda** — ۖ→ۚ + menempel + ʿain kecil |
| 2:164 | — (tanpa waqf) | ۖ stl. *dābbatin* (mandiri) | **Berbeda** — Bimas menambah ۖ ×1 |
| 2:165 | ۖ stl. *Allāh* (mandiri); ۗ stl. *lillāh* (mandiri) | ۗ stl. *Allāh* (mandiri); ۙ menempel stl. *lillāh*; ۙ menempel stl. *al-ʿadhāb*; ۙ menempel stl. *jamīʿān* | **Berbeda** — ۖ→ۗ, ۗ→ۙ, Bimas menambah ۙ ×2 |
| 2:166 | — (tanpa waqf) | — (tanpa waqf) | **Sama** |

**Waqf sama penuh 1/5 ayat (2:166); berbeda 4/5 (2:162, 2:163, 2:164, 2:165)** (D-512). Pola Bimas di rentang ini: ۖ ×1, ۗ ×1, ۚ ×2, ۙ ×3, tanpa ۘ. Tanzil di rentang ini: ۖ ×3, ۗ ×1; Tanzil tanpa ۚ/ۙ/ۘ.
- **Bimas menambah ۖ ×1 pada rentang ini (D-513):** sesudah *dābbatin* (2:164) — Tanzil tanpa waqf pada posisi itu (satu-satunya penambahan waqf Bimas di rentang ini; bandingkan Bimas menambah ۙ ×3 pada rentang lalu).
- **Bimas menambah ۙ ×3 pada 2:165 (D-513):** sesudah *lillāh* (menggantikan ۗ Tanzil), sesudah *al-ʿadhāb*, dan sesudah *jamīʿān* — ketiganya menempel pada kata sebelumnya; Tanzil tanpa waqf pada dua posisi terakhir.
- **Bimas mengganti ۖ dengan ۚ pada 2:162–163 (D-532):** ۖ Tanzil sesudah *fīhā* (2:162) dan sesudah *wāḥidun* (2:163) menjadi ۚ pada Bimas; di 2:163 ۚ itu menempel pada kata sebelumnya. Pola yang sama (ۖ→ۚ/ۗ) sudah tercatat pada 2:157–158 (dossier lalu).
- **ʿAin kecil Bimas (U+08D6) muncul di akhir 2:163 (D-514)** — satu-satunya ʿain kecil pada rentang ini; menandai berakhirnya rukuk 20. Jumlah U+08D6 di seluruh laman Bimas Surah 2 = 80 (termasuk blok display dan payload) — konsisten dengan 40 entri berbeda × 2 salinan (lihat §9.2 butir 2).
- **Spasi ganda pada Arab Bimas 2:163 (D-531):** dua spasi sesudah ۚ ("وَّاحِدٌۚ  لَآاِلٰهَ") — satu-satunya spasi ganda pada rentang ini (0/5 ayat lain); perlu cek cetakan. Pola yang sama (spasi ganda di sekitar waqf) sudah tercatat pada 2:157 (dossier lalu).
- **Tidak ada anomali U+06D4 di rentang ini.** (U+06D4 di seluruh laman Bimas Surah 2 tetap 4×: blok display 2:141 dan 2:252 + 2× di payload RSC — tidak berubah dari dossier 2:136–141 s.d. 2:157–161.)
- **Tidak ada waqf menempel tanpa spasi kecuali** ۚ pada 2:163 dan ۙ ×3 pada 2:165 (lihat tabel di atas).

#### §3.8.3 — Codepoint khusus per ayat (dihitung programatis dari berkas Tanzil)

| Codepoint | Nama (Unicode) | 2:162 | 2:163 | 2:164 | 2:165 | 2:166 | Total |
|---|---|---|---|---|---|---|---|
| U+0640 | ARABIC TATWEEL | 0 | 0 | 1 | 0 | 0 | **1** |
| U+0670 | ARABIC LETTER SUPERSCRIPT ALEF | 1 | 5 | 5 | 0 | 0 | 11 |
| U+0671 | ARABIC LETTER ALEF WASLA | 1 | 2 | 17 | 9 | 6 | 35 |
| U+0653 | ARABIC MADDAH ABOVE | 0 | 1 | 5 | 2 | 0 | 8 |
| U+0654 | ARABIC HAMZA ABOVE | 0 | 0 | 1 | 0 | 0 | 1 |
| U+06DF | ARABIC SMALL HIGH ROUNDED ZERO | 0 | 0 | 0 | 2 | 3 | 5 |
| U+06E5 | ARABIC SMALL WAW | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06E6 | ARABIC SMALL YEH | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06E7 | ARABIC SMALL HIGH YEH | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06E2 | ARABIC SMALL HIGH MEEM | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06ED | ARABIC SMALL LOW MEEM | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06D6 ۖ | waqf ṣalā | 1 | 1 | 0 | 1 | 0 | 3 |
| U+06D7 ۗ | waqf qalā | 0 | 0 | 0 | 1 | 0 | 1 |
| U+06DA ۚ | waqf jīm | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06D8 ۘ | waqf lāzim | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06D9 ۙ | waqf lā | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06DE ۞ | ARABIC START OF RUB EL HIZB | 0 | 0 | 0 | 0 | 0 | 0 |
| U+0651 | ARABIC SHADDA | 1 | 4 | 17 | 17 | 6 | **45** |

**Perbedaan encoding Bimas vs Tanzil (D-516):** syaddah Bimas 50 vs Tanzil 45 — **2:162 sama (1 = 1); 2:163 sama jumlah (4 = 4) tetapi beda kata** (Bimas menambah syaddah idghām pada *wāḥidun* — "وَّاحِدٌ" — dan tidak memakai syaddah pada *lā* — "لَآ" — yang pada Tanzil bersyaddah "لَّآ"); **2:164 +2** (Bimas menambah syaddah idghām pada *wa-taṣrīf* — "وَّتَصْرِيْفِ" — dan pada *yaʿqilūn* — "يَّعْقِلُوْنَ"); **2:165 +3** (Bimas menambah syaddah idghām pada *yattakhidhu* — "يَّتَّخِذُ" — pada *yuḥibbūnahum* — "يُّحِبُّوْنَهُمْ", dua syaddah — dan pada *wa-anna* — "ۙوَّاَنَّ"); **2:166 sama (6 = 6)**. Dagger alif Bimas 17 vs Tanzil 11 (2:162 sama 1 = 1; 2:163 −1: 4 vs 5; 2:164 +1: 6 vs 5; 2:165 +6: 6 vs 0 — Bimas memakai dagger alif pada *Allāh* ×2, *āmānū*, *lillāh* ×2, dan *Allāh* akhir; 2:166 sama 0 = 0). Maddah U+0653 Bimas 4 vs Tanzil 8 (Bimas memakai madda kecil U+06E4 ×4 sebagai pengganti, semuanya di 2:164: *as-samāʾ* ×2, *māʾ*, *dābbah*). Tanpa waslah U+0671 (0 vs 35 Tanzil); tanpa nol kecil U+06DF (0 vs 5 Tanzil); **tanpa tatweel** (0 vs 1 Tanzil — Bimas tidak menulis tatweel pada *la-āyātin* 2:164). Ini perbedaan encoding antar-sumber, bukan perbedaan teks; kolom Arab prototipe tetap Tanzil.

**Quran.com `text_uthmani` (D-509):** **2:165 dan 2:166 IDENTIK dengan Tanzil** — ayat identik kesebelas dan kedua belas `text_uthmani` Quran.com dalam seri ini (setelah 2:128, 2:134, 2:137, 2:141, 2:142, 2:147, 2:148, 2:150, 2:152, 2:158). Selisih pada 3 ayat lain: satu pola — Quran.com **menyisipkan satu tatweel U+0640 sebelum dagger alif** — total **9 sisipan** (2:162 ×1: *khālidīn*; 2:163 ×4: *ilāhukum*, *ilāhun*, *ilāha*, *ar-raḥmān*; 2:164 ×4: *as-samāwāt*, *ikhtilāf*, *ar-riyāḥ*, *la-āyāt*). Pada 2:164 Quran.com memuat 5 tatweel (4 sisipan + 1 tatweel Tanzil sendiri pada *la-āyātin* yang dipertahankan). Itu perbedaan rendering/font Quran.com, bukan perbedaan teks.

**AlQuranCloud `quran-uthmani` eksplisit vs Tanzil (D-510):** **2/5 ayat identik dengan Tanzil (2:162, 2:166)**. Selisih pada 3 ayat lain: 2:163 **+2 U+06ED (mīm rendah kecil) sesudah tanwin** (*ilāhun*, *wāḥidun*); 2:164 **+4 U+06E2 (mīm kecil) sesudah tanwin** (*māʾin*, *dābbatin*, *la-āyātin*, *li-qawmin*) **dan tatweel + hamzah-atas Tanzil pada *la-āyātin* diganti hamzah mandiri U+0621** ("لَـَٔايَٰتٍ" → "لَءَايَٰتٍۢ"); 2:165 **+3 U+06ED sesudah tanwin** (*andādan*, *ḥubban*, *jamīʿan*). **Waqf AQC sama persis dengan Tanzil pada 5/5 ayat.** Jangan pakai AlQuranCloud sebagai saksi teks Arab.

**Peringatan D-138 DIVERIFIKASI ULANG (D-511):** endpoint AlQuranCloud **tanpa edisi** masih mengembalikan edisi `quran-uthmani-quran-academy` (`GET /v1/ayah/2:162` → `edition.identifier = quran-uthmani-quran-academy`, "Modified Quran Uthmani Text from the Quran Academy to work with the Kitab font") — verifikasi **ketujuh kalinya** (rantai: 2:142–146 ketiga, 2:147–151 keempat, 2:152–156 kelima, 2:157–161 keenam, sesi ini ketujuh). **Catatan host:** `api.alqurancloud.com` gagal total sesi ini (HTTP 000), sementara `api.alquran.cloud` berhasil (HTTP 200) — sama seperti sesi 2:136–141, 2:142–146, 2:152–156, dan 2:157–161; tim berikutnya: coba `.cloud` bila `.com` gagal; selalu edisi eksplisit.

Tanzil ۙ (U+06D9) di Surah 2 s.d. 2:166 tetap **4** (2:25, 2:120, 2:145, 2:159 — tidak ada yang baru sesi ini). Tanzil ۘ (U+06D8) di Surah 2 s.d. 2:166 tetap 2 (2:26, 2:118). Tanzil ۖ (U+06D6) di Surah 2 s.d. 2:166 ada pada **61 ayat** (58 s.d. 2:161 + 3 baru: 2:162, 2:163, 2:165). Penanda rubʿ ۞ (U+06DE) di Surah 2 s.d. 2:166 tetap pada 9 ayat (2:26, 2:44, 2:60, 2:75, 2:92, 2:106, 2:124, 2:142, 2:158 — tidak ada yang baru sesi ini).

### §3.9 — Paralelisme / redaksi — diperiksa kata-per-kata dari berkas Tanzil

Normalisasi: harakat dihapus, ٱ/أ/إ/آ→ا, ى→ي, dagger alif dihapus, tatweel dan tanda waqf/rubʿ dihapus, hamzah (ء) dipertahankan kecuali pada kata *āmanū* (lihat catatan hitungan *yā-ayyuhā* di bawah). Pencarian se-Qur'an dilakukan programatis atas berkas Tanzil yang sama (bukan dari ingatan). Perhatian: ejaan Utsmani ternormalisasi berbeda dari ejaan imla'i — mis. *ūlā'ika* → "اولئك", *khālidīn* → "خلدين", *as-samāwāt* → "السموت", *ar-riyāḥ* → "الريح", *yā-ayyuhā* → "يايها" (dagger alif terhapus sehingga "يَٰٓ" menjadi "ي").

- **2:162 — *khālidīna fīhā lā yukhaffafu ʿanhumu l-ʿadhābu wa-lā hum yunẓarūn* ternormalisasi IDENTIK dengan 3:88** (D-530). Mentahnya berbeda hanya oleh waqf ۖ sesudah *fīhā* pada 2:162 (3:88 tanpa waqf) — verifikasi programatis: 2:162 dengan ۖ dihapus sama persis dengan 3:88. Ini **pasangan identik utuh KETIGA dalam seri** (setelah 2:47 = 2:122 dan 2:134 = 2:141; pasangan 2:47 = 2:122 berada di luar cakupan hitungan ulang dossier 2:157–161 yang hanya membandingkan dengan 2:1–156). Frasa *khālidīna fīhā* sendiri ada di **40 tempat** se-Qur'an. *Lā yukhaffafu ʿanhumu l-ʿadhāb* ada di **3 tempat: 2:86, 2:162, 3:88**. *Wa-lā hum yunẓarūn* ada di **5 tempat: 2:162, 3:88, 16:85, 21:40, 32:29**.
- **2:163 — *wa-ilāhukum ilāhun wāḥidun lā ilāha illā huwa r-raḥmānu r-raḥīm* hanya di 2:163.** Tidak ada paralel frasa panjang di luar ayat ini.
- **2:164 — *inna fī khalqi s-samāwāti wa-l-arḍi wa-khtilāfi l-layli wa-n-nahār* ada di 2:164 dan 3:190** (D-530). *La-āyātin li-qawmin yaʿqilūn* ada di **5 tempat: 2:164, 13:4, 16:12, 30:24, 30:28**. *Wa-taṣrīfi r-riyāḥi wa-s-saḥābi l-musakhkhari* **hanya di 2:164**.
- **2:165 — *wa-mina n-nāsi man yattakhidhu min dūni llāhi andādan yuḥibbūnahum ka-ḥubbi llāh* hanya di 2:165.** *Wa-lladhīna āmanū ashaddu ḥubban lillāh* **hanya di 2:165**. *Wa-law yarā lladhīna ẓalamū idh yarawna l-ʿadhāba anna l-quwwata lillāhi jamīʿan* **hanya di 2:165**.
- **2:166 — *idh tabarraʾa lladhīna uttubiʿū mina lladhīna uttabaʿū wa-raʾawu l-ʿadhāba wa-taqaṭṭaʿat bihimu l-asbāb* hanya di 2:166.**
- **Pembuka *yā-ayyuhā lladhīna āmanū* (bukan di rentang ini):** hitungan ulang programatis sesi ini mengonfirmasi **89 kemunculan se-Qur'an** (di Al-Baqarah: 2:104, 2:153, 2:172, 2:178, 2:183, 2:208, 2:254, 2:264, 2:267, 2:278, 2:282) — sama dengan dossier 2:152–156 dan 2:157–161 (D-535). Catatan metode: frasa tertulis dalam Tanzil sebagai "يايها الذين ءامنوا" (dengan hamzah awal pada *āmanū*); hitungan 89 diperoleh bila hamzah awal itu dihapus dalam normalisasi, seperti pada dossier-dossier lalu — tanpa penghapusan itu, pencarian harfiah "يايها الذين امنوا" menghasilkan 0.
- **Tidak ada ayat 2:163–166 yang identik utuh** (mentah maupun ternormalisasi) dengan ayat mana pun di Qur'an; **2:162 identik ternormalisasi dengan 3:88** (lihat di atas) — pasangan identik utuh dalam seri kini menjadi tiga: 2:47 = 2:122, 2:134 = 2:141, dan 2:162 = 3:88 (yang terakhir ini identik hanya setelah normalisasi, mentahnya berbeda oleh waqf ۖ).

### §3.10 — Batas rukuk dan rub'

| Ayat | Quran.com `ruku_number` | AlQuranCloud `ruku` | `rub_el_hizb_number` | Keterangan |
|---|---|---|---|---|
| 2:162 | 20 | 20 | 10 | Rukuk 20; rubʿ ke-2 hizb 3 |
| 2:163 | 20 | 20 | 10 | Rukuk 20; rubʿ ke-2 hizb 3; **rukuk 20 berakhir** |
| 2:164 | 21 | 21 | 10 | **Rukuk 21 dibuka**; rubʿ ke-2 hizb 3; halaman 25 dibuka |
| 2:165 | 21 | 21 | 10 | Rukuk 21; rubʿ ke-2 hizb 3 |
| 2:166 | 21 | 21 | 10 | Rukuk 21; rubʿ ke-2 hizb 3 |

- **Rukuk 20 BERAKHIR di 2:163** (= 2:153–163, 11 ayat). Tiga saksi: (1) Quran.com: `ruku_number` 20 untuk 2:162–163, 21 mulai 2:164 (dan 21 untuk 2:164–167 — dicek langsung via `by_page/25` dan `by_key/2:167`). (2) AlQuranCloud: `ruku` 20 untuk 2:162–163, 21 untuk 2:164–166 (dan 21 untuk 2:167). (3) Bimas: **ʿain kecil (U+08D6) di akhir Arab 2:163** — satu-satunya ʿain kecil pada rentang ini (D-514). Cek ke cetakan Mushaf tetap DRAF.
- **Rukuk 21 DIBUKA 2:164** (= 2:164–167; berakhir 2:167, di luar rentang — 2:168 sudah rukuk 22 menurut Quran.com `by_page/25`). Tiga saksi di atas (Quran.com, AlQuranCloud, tidak adanya ʿain kecil pada 2:164–166).
- **Rubʿ ke-2 hizb 3 (rub 10) BERLANJUT** (Quran.com `rub_el_hizb_number` 10 untuk 2:162–166; AlQuranCloud `hizbQuarter` 10). Rub 10 dibuka 2:158.
- **Juz 2 berlanjut** (Quran.com `juz_number` 2 untuk 2:162–166; AlQuranCloud `juz` 2). Hizb 3 berlanjut (Quran.com `hizb_number` 3).
- **Halaman 24 berakhir di 2:163; halaman 25 dibuka 2:164** (= 2:164–169, 6 ayat) (lihat §3.8.1).
- Tidak ada sajdah (`sajdah_number` null pada kelima ayat, Quran.com; AlQuranCloud `sajda` false).

## §4 — Anotasi kata

**104/104 halaman `wordmorphology.jsp` QAC dibuka via curl langsung, 0 gagal, 0 429** (71 berisi kalimat akar, 33 tanpa kalimat akar). Halaman bersama: 2:162 = 2:163 byte-identik, 2:164 sendiri, 2:165 = 2:166 byte-identik. **2:162 tidak berbagi halaman dengan 2:161** — halaman 161 dibaca ulang dan sama seperti bacaan lalu. Bayna.co 404 pada kelima ayat (pola sejak 2:71).

### §4.1 — Daftar akar dan status (tingkat akar)

**48 akar berbeda; 50 lema; 46 TERVALIDASI, 2 DRAF.** Status tingkat akar: TERVALIDASI bila ada sekurang-kurangnya satu lokus pada rentang ini yang halaman morfologinya dibuka sesi ini dan menyatakan akar itu, atau bila saksi dossier sebelumnya sudah menyatakannya TERVALIDASI. Konvensi lema (lihat D-544): nomina vs fiʿil dipisah; bentuk fiʿil turunan yang berbeda (bentuk I vs VIII) dihitung lema terpisah mengikuti preseden seri; ism fāʿil/ṣifah digabung ke lema dasarnya; nomina ṣīghat mubālaghah dihitung lema tersendiri mengikuti preseden *laʿnah* vs *laʿana* (dossier 2:86–90). Pengecualian lema-spesifik yang sudah diputuskan: ʾ-l-h DRAF hanya untuk lema *Allāh* (lema *ilāh* TERVALIDASI, D-209); s-m-w DRAF hanya untuk lema *ism* (lema *samāʾ* TERVALIDASI, M-06).

| Akar | Lema | Kemunculan | Saksi | Status |
|---|---|---|---|---|
| kh-l-d | khalada | 2:162:1 | sesi ini; 2:81:13 | TERVALIDASI |
| kh-f-f | khaffafa | 2:162:4 | sesi ini; 2:86:8 | TERVALIDASI |
| n-ẓ-r | anẓara | 2:162:9 | sesi ini; 2:50:10, 2:104:6, 8 | TERVALIDASI |
| ʿ-dh-b | ʿadhāb | 2:162:6; 2:165:23, 31; 2:166:9 | sesi ini; 2:104:11, 2:114:29 | TERVALIDASI |
| ʾ-l-h | ilāh; Allāh | 2:163:1, 2, 5; 2:164:19; 2:165:7, 11, 16, 26, 29 | sesi ini (QAC menyatakan ʾ-l-h; diperdebatkan) | **DRAF** (lema *Allāh*; lema *ilāh* TERVALIDASI, D-209) |
| w-ḥ-d | wāḥid | 2:163:3 | sesi ini; 2:61:8, 2:133:24 | TERVALIDASI |
| r-ḥ-m | raḥmah | 2:163:8, 9 | sesi ini; 2:105:19 | TERVALIDASI |
| kh-l-q | khalq | 2:164:3 | sesi ini; 2:102:66 | TERVALIDASI |
| s-m-w | samāʾ | 2:164:4, 21, 39 | sesi ini; 2:59:15, 2:107:7, 2:116:10, 2:144:6 | TERVALIDASI |
| ʾ-r-ḍ | arḍ | 2:164:5, 26, 40 | sesi ini; 2:107:8, 2:116:11 | TERVALIDASI |
| kh-l-f | ikhtilāf | 2:164:6 | sesi ini; 2:66:7, 2:113:31 | TERVALIDASI |
| l-y-l | layl | 2:164:7 | sesi ini; 2:51:5 | TERVALIDASI |
| n-h-r | nahār | 2:164:8 | sesi ini; 2:74:18 | TERVALIDASI |
| f-l-k | fulk | 2:164:9 | sesi ini | TERVALIDASI |
| j-r-y | jarā | 2:164:11 | sesi ini; dossier 2:21–25 (*tajrī* 2:25) | TERVALIDASI |
| b-ḥ-r | baḥr | 2:164:13 | sesi ini; 2:50:4 | TERVALIDASI |
| n-f-ʿ | nafaʿa | 2:164:15 | sesi ini; 2:102:56, 2:123:14 | TERVALIDASI |
| n-w-s | nās | 2:164:16; 2:165:2 | sesi ini (QAC menyatakan n-w-s; diperdebatkan) | **DRAF** (lema *an-nās*) |
| n-z-l | anzala | 2:164:18 | sesi ini; 2:102:18, 2:136:5 | TERVALIDASI |
| m-w-h | māʾ | 2:164:23 | sesi ini; 2:74:25 | TERVALIDASI |
| ḥ-y-y | aḥyā | 2:164:24 | sesi ini; 2:49:11, 2:154:10 | TERVALIDASI |
| b-ʿ-d | baʿd | 2:164:27 | sesi ini; 2:109:9, 17 | TERVALIDASI |
| m-w-t | mawt | 2:164:28 | sesi ini; 2:132:13, 2:154:8 | TERVALIDASI |
| b-th-th | baththa | 2:164:29 | sesi ini | TERVALIDASI |
| k-l-l | kull | 2:164:32 | sesi ini; 2:106:17, 2:116:12 | TERVALIDASI |
| d-b-b | dābbah | 2:164:33 | sesi ini | TERVALIDASI |
| ṣ-r-f | taṣrīf | 2:164:34 | sesi ini | TERVALIDASI |
| r-w-ḥ | rīḥ | 2:164:35 | sesi ini; 2:86–90 | TERVALIDASI |
| s-ḥ-b | saḥāb | 2:164:36 | sesi ini | TERVALIDASI |
| s-kh-r | sakhkhara | 2:164:37 | sesi ini | TERVALIDASI |
| b-y-n | bayna | 2:164:38 | sesi ini; 2:102:40, 2:109:19 | TERVALIDASI |
| ʾ-y-y | āyah | 2:164:41 | sesi ini; 2:106:4, 2:118:10 | TERVALIDASI |
| q-w-m | qawm | 2:164:42 | sesi ini; 2:110:1, 2:113:27 | TERVALIDASI |
| ʿ-q-l | ʿaqala | 2:164:43 | sesi ini; 2:73:11, 2:76:23 | TERVALIDASI |
| ʾ-kh-dh | ittakhadha | 2:165:4 | sesi ini; 2:116:2, 2:125:7 | TERVALIDASI |
| d-w-n | dūn | 2:165:6 | sesi ini; 2:94:11, 2:107:12 | TERVALIDASI |
| n-d-d | nidd | 2:165:8 | sesi ini; 2:22:21 | TERVALIDASI |
| ʾ-m-n | āmana | 2:165:13 | sesi ini; 2:103:3, 2:104:3 | TERVALIDASI |
| ḥ-b-b | aḥabba; ḥubb | 2:165:9, 10, 15 | sesi ini | TERVALIDASI |
| ẓ-l-m | ẓalama | 2:165:20 | sesi ini; 2:114:2, 2:124:19 | TERVALIDASI |
| r-ʾ-y | raʾā | 2:165:18, 22; 2:166:8 | sesi ini; 2:128:10, 2:144:2 | TERVALIDASI |
| q-w-y | quwwah | 2:165:25 | sesi ini; 2:63:10, 2:93:10 | TERVALIDASI |
| j-m-ʿ | jamīʿ | 2:165:27 | sesi ini; 2:29:8, 2:38:4, 2:148:13 | TERVALIDASI |
| sh-d-d | shadīd | 2:165:14, 30 | sesi ini; 2:74:10, 2:85:43 | TERVALIDASI |
| b-r-ʾ | tabarraʾa | 2:166:2 | sesi ini; 2:54:13 | TERVALIDASI |
| t-b-ʿ | ittabaʿa | 2:166:4, 7 | sesi ini; 2:102:1, 2:120:8 | TERVALIDASI |
| q-ṭ-ʿ | taqaṭṭaʿa | 2:166:10 | sesi ini; 2:27:8 | TERVALIDASI |
| s-b-b | sabab | 2:166:12 | sesi ini | TERVALIDASI |

Kontrol jumlah token berkonten per akar: kh-l-d 1, kh-f-f 1, n-ẓ-r 1, ʿ-dh-b 4, ʾ-l-h 9, w-ḥ-d 1, r-ḥ-m 2, kh-l-q 1, s-m-w 3, ʾ-r-ḍ 3, kh-l-f 1, l-y-l 1, n-h-r 1, f-l-k 1, j-r-y 1, b-ḥ-r 1, n-f-ʿ 1, n-w-s 2, n-z-l 1, m-w-h 1, ḥ-y-y 1, b-ʿ-d 1, m-w-t 1, b-th-th 1, k-l-l 1, d-b-b 1, ṣ-r-f 1, r-w-ḥ 1, s-ḥ-b 1, s-kh-r 1, b-y-n 1, ʾ-y-y 1, q-w-m 1, ʿ-q-l 1, ʾ-kh-dh 1, d-w-n 1, n-d-d 1, ʾ-m-n 1, ḥ-b-b 3, ẓ-l-m 1, r-ʾ-y 3, q-w-y 1, j-m-ʿ 1, sh-d-d 2, b-r-ʾ 1, t-b-ʿ 2, q-ṭ-ʿ 1, s-b-b 1 = **71 token berkonten** (63 TERVALIDASI tingkat token + 8 DRAF tingkat token).

**DRAF akar (2 akar):**
1. **ʾ-l-h — *Allāh* (6 kemunculan): DRAF karena akar diperdebatkan** (standar §3, warisan; DRAF hanya untuk lema *Allāh*). Keenam halaman morfologi dibuka sesi ini dan menyatakan akar *hamza lām hā*, tetapi status tetap DRAF mengikuti standar — bukti halaman saja tidak menaikkan status tanpa keputusan manusia (D-537). Lema *ilāh* (3 kemunculan: 2:163:1, 2, 5) TERVALIDASI lema-spesifik per D-209 dan TIDAK dihitung DRAF.
2. **n-w-s — *an-nās* (2 kemunculan): DRAF karena akar diperdebatkan** (standar §3, warisan). Kedua halaman morfologi dibuka sesi ini dan menyatakan akar *nūn wāw sīn*; status tetap DRAF (D-538).

**Token DRAF tingkat token (8):** 2:164:16, 2:164:19, 2:165:2, 2:165:7, 2:165:11, 2:165:16, 2:165:26, 2:165:29.

**Token fungsi — tanpa akar (33 token, bukan DRAF):** 2:162 (5): *fīhā, lā, ʿanhumu, walā, hum*; 2:163 (3): *lā, illā, huwa*; 2:164 (11): *inna, fī* ×2, *allatī, bimā, wamā, mina, min, bihi, fīhā, min*; 2:165 (9): *wamina, man, min, wa-alladhīna, walaw, alladhīna, idh, anna, wa-anna*; 2:166 (5): *idh, alladhīna* ×2, *mina, bihimu*. **Nama diri — tanpa akar (0 token, bukan DRAF):** tidak ada nama diri pada rentang ini. Kontrol: 71 + 33 + 0 = 104; per ayat: 2:162: 4 + 5 + 0 = 9; 2:163: 6 + 3 + 0 = 9; 2:164: 32 + 11 + 0 = 43; 2:165: 22 + 9 + 0 = 31; 2:166: 7 + 5 + 0 = 12.

**Akar baru di Al-Baqarah (8, semuanya TERVALIDASI):** f-l-k (*fulk*, 2:164:9), b-th-th (*baththa*, 2:164:29), d-b-b (*dābbah*, 2:164:33), ṣ-r-f (*taṣrīf*, 2:164:34), s-ḥ-b (*saḥāb*, 2:164:36), s-kh-r (*musakhkhar*, 2:164:37), ḥ-b-b (*aḥabba/ḥubb*, 2:165:9, 10, 15), s-b-b (*asbāb*, 2:166:12). Verifikasi: pencarian ke seluruh berkas anotasi dan dossier 2:1–161 tidak menemukan kedelapan akar ini sebelumnya sebagai akar token Al-Baqarah (0 hit pada tabel akar §7 berkas anotasi; cek varian ejaan dan kata Arab juga 0 hit token — lihat D-543). **Bukan akar baru (dicek):** n-d-d — sudah 2:22:21 *andādan* (TERVALIDASI; kata yang sama persis dengan 2:165:8); q-ṭ-ʿ — sudah 2:27:8 *wayaqṭaʿūna* (TERVALIDASI); j-r-y — sudah *tajrī* 2:25 (dossier 2:21–25); sh-d-d — sudah 2:74:10 *ashaddu* (TERVALIDASI) dan 2:85:43; kh-f-f — sudah 2:86:8 *yukhaffafu* (TERVALIDASI; frasa yang sama dengan 2:162:4–6); b-r-ʾ — sudah 2:54:13 (TERVALIDASI); d-w-n — sudah 2:94:11 dan 2:107:12 *dūni* (TERVALIDASI); b-y-n — sudah 2:102:40 *bayna* (LOC, berakar) dan 2:109:19 *tabayyana* (TERVALIDASI); r-w-ḥ — sudah 2:86–90 (TERVALIDASI). **Bukan akar naik status:** tidak ada akar DRAF sebelumnya yang muncul kembali dengan halaman terbuka sesi ini kecuali a-l-h (lema *Allāh* tetap DRAF; lema *ilāh* sudah TERVALIDASI per D-209) dan n-w-s yang tetap DRAF.

**Akar ʾ-l-h paling sering** (9 kemunculan: 3 *ilāh* TERVALIDASI + 6 *Allāh* DRAF); ʿ-dh-b 4 kemunculan; s-m-w, ʾ-r-ḍ, ḥ-b-b, r-ʾ-y masing-masing 3 kemunculan; *Allāh* muncul 6× (semuanya DRAF); *an-nās* muncul 2× (semuanya DRAF).

### §4.2 — Klasifikasi ẓarf per lokus

**Klasifikasi ẓarf per lokus (konvensi D-35 dossier 2:86–90):** kata ẓarf yang menurut QAC berakar → berkonten; yang tanpa akar menurut QAC → fungsi. **Tidak ada generalisasi per kelas kata**: label LOC/T saja tidak menentukan; yang menentukan adalah ada-tidaknya akar pada halaman morfologi QAC per lokus.

- **Saksi 27 — *baʿda* (2:164:27, T).** QAC: "time adverb in the accusative case. The time adverb's triliteral root is *bā ʿayn dāl*". Berakar → **berkonten, TERVALIDASI**. Saksi ẓarf baru pertama rentang ini (D-540).
- **Saksi 28 — *bayna* (2:164:38, LOC).** QAC: "location adverb in the accusative case. The location adverb's triliteral root is *bā yā nūn*". Berakar → **berkonten, TERVALIDASI**. Saksi ẓarf baru kedua rentang ini (D-540). Preseden: *bayna* (2:102:40, LOC) berakar b-y-n → berkonten (dossier 2:101–105).
- **Saksi 29 — *idh* (2:165:21, T).** QAC: "is a time adverb" — **tanpa kalimat akar**. Tanpa akar → **fungsi**. Saksi ẓarf baru ketiga rentang ini (D-540). Preseden: *idhā* (2:156:2, T, tanpa akar) = saksi 26.
- **Saksi 30 — *idh* (2:166:1, T).** QAC: "is a time adverb" — **tanpa kalimat akar**. Tanpa akar → **fungsi**. Saksi ẓarf baru keempat rentang ini (D-540).
- **Bukan saksi ẓarf — *dūni* (2:165:6).** QAC: **N** (genitive noun), **bukan** T/LOC, dan halaman morfologi menyatakan akar *dāl wāw nūn*. Dihitung **berkonten, TERVALIDASI** — mengikuti label QAC per lokus, bukan fungsi ẓarfnya secara makna. Preseden: *dūni* (2:94:11; 2:107:12, N) berakar d-w-n → berkonten (D-540).
- **Revisi ẓarf D-48 (2:61–65) tidak diubah** — tetap KONFLIK dan menunggu keputusan manusia.
- **Saksi bebas berikutnya: saksi 31.**

### §4.3 — Catatan morfologi per ayat

- **Kekal dalam azab (2:162:1–9).** *khālidīna fīhā* (kh-l-d) membuka ayat; *lā yukhaffafu ʿanhumu l-ʿadhāb* (kh-f-f, ʿ-dh-b) mengulang frasa 2:86:8–10; *walā hum yunẓarūn* (n-ẓ-r, bentuk IV mabnī majhūl) menutup ayat — seluruh ayat tanpa DRAF.
- **Tuhan Yang Satu (2:163:1–9).** *wa-ilāhukum ilāhun wāḥid* (ʾ-l-h lema *ilāh* TERVALIDASI, w-ḥ-d) — satu-satunya kemunculan *wāḥid* sebagai ṣifah *ilāh* di Baqarah sejauh ini; *lā ilāha illā huwa* (ʾ-l-h lema *ilāh*, EXP + PRON); *al-raḥmān / al-raḥīm* (r-ḥ-m ×2) menutup ayat — seluruh ayat tanpa DRAF.
- **Tanda-tanda bagi kaum yang berakal (2:164:1–43).** Ayat terpanjang Juz 2 sejauh ini (43 token): rantai *inna fī khalqi l-samāwāti wal-arḍ* (kh-l-q, s-m-w, ʾ-r-ḍ) + *wa-ikhtilāfi l-layli wal-nahār* (kh-l-f, l-y-l, n-h-r) + *wal-fulki llatī tajrī fī l-baḥr* (f-l-k BARU, j-r-y, b-ḥ-r) + *bimā yanfaʿu l-nās* (n-f-ʿ, n-w-s DRAF) + *wamā anzala llāhu mina l-samāʾi min māʾ* (n-z-l, ʾ-l-h DRAF, s-m-w, m-w-h) + *fa-aḥyā bihi l-arḍa baʿda mawtihā* (ḥ-y-y, ʾ-r-ḍ, b-ʿ-d saksi 27, m-w-t) + *wabatha fīhā min kulli dābbah* (b-th-th BARU, k-l-l, d-b-b BARU) + *wataṣrīfi l-riyāḥi wal-saḥābi l-musakhkhari bayna l-samāʾi wal-arḍ* (ṣ-r-f BARU, r-w-ḥ, s-ḥ-b BARU, s-kh-r BARU, b-y-n saksi 28, s-m-w, ʾ-r-ḍ) + *la-āyātin liqawmin yaʿqilūn* (ʾ-y-y, q-w-m, ʿ-q-l) menutup ayat. *samāʾ* muncul 3×, *arḍ* 3× dalam satu ayat.
- **Tandingan-tandingan dan cinta (2:165:1–31).** *wamina l-nāsi mani yattakhidhu min dūni llāhi andādan* (n-w-s DRAF, ʾ-kh-dh, d-w-n, ʾ-l-h DRAF, n-d-d) — *andādan* mengulang 2:22:21; *yuḥibbūnahum kaḥubbi llāh* (ḥ-b-b BARU ×2, ʾ-l-h DRAF); *wa-alladhīna āmanū ashaddu ḥubban lillāh* (ʾ-m-n, sh-d-d, ḥ-b-b, ʾ-l-h DRAF); *walaw yarā lladhīna ẓalamū idh yarawna l-ʿadhāb* (r-ʾ-y, ẓ-l-m, *idh* saksi 29, r-ʾ-y, ʿ-dh-b); *anna l-quwwata lillāhi jamīʿan wa-anna llāha shadīdu l-ʿadhāb* (q-w-y, ʾ-l-h DRAF, j-m-ʿ, sh-d-d, ʿ-dh-b) menutup ayat.
- **Berlepas diri (2:166:1–12).** *idh tabarraʾa lladhīna uttubiʿū mina lladhīna ittabaʿū* (*idh* saksi 30, b-r-ʾ, t-b-ʿ ×2) — pasangan bentuk VIII pasif/aktif; *waraʾawu l-ʿadhāb* (r-ʾ-y, ʿ-dh-b); *wataqaṭṭaʿat bihimu l-asbāb* (q-ṭ-ʿ, s-b-b BARU) menutup ayat — seluruh ayat tanpa DRAF.
- **Lokus tanpa kalimat akar: 33/104** (D-541): 2:162:2 *fīhā*, 2:162:3 *lā*, 2:162:5 *ʿanhumu*, 2:162:7 *walā*, 2:162:8 *hum*; 2:163:4 *lā*, 2:163:6 *illā*, 2:163:7 *huwa*; 2:164:1 *inna*, 2:164:2 *fī*, 2:164:10 *allatī*, 2:164:12 *fī*, 2:164:14 *bimā*, 2:164:17 *wamā*, 2:164:20 *mina*, 2:164:22 *min*, 2:164:25 *bihi*, 2:164:30 *fīhā*, 2:164:31 *min*; 2:165:1 *wamina*, 2:165:3 *man*, 2:165:5 *min*, 2:165:12 *wa-alladhīna*, 2:165:17 *walaw*, 2:165:19 *alladhīna*, 2:165:21 *idh*, 2:165:24 *anna*, 2:165:28 *wa-anna*; 2:166:1 *idh*, 2:166:3 *alladhīna*, 2:166:5 *mina*, 2:166:6 *alladhīna*, 2:166:11 *bihimu*. Ke-33 ini semuanya fungsi tanpa akar (termasuk kedua *idh* T, saksi 29–30) — semuanya bukan DRAF. 71 halaman berisi kalimat akar + 33 tanpa kalimat akar = 104 halaman dibuka, 0 gagal, 0 429.
- **ṣ-l-w, n-w-r, y-q-n, ʾ-w-l, ṣ-w-b tidak muncul** pada rentang ini (D-539, D-545); D-93/D-109 (ṣ-l-w) dan D-419 (ṣ-w-b) tetap menunggu manusia.
- **Konvensi lema 50 (D-544):** dua akar menyumbang 2 lema: ʾ-l-h (*ilāh*; *Allāh* — dipisah mengikuti D-209) dan ḥ-b-b (*aḥabba*; *ḥubb* — nomina vs fiʿil dipisah). **Varian hitungan:** bila *ilāh*/*Allāh* digabung, lema menjadi 49; bila *ḥubb* digabung ke *aḥabba*, lema menjadi 49; bila keduanya digabung, lema menjadi 48; bila *ashaddu* dipisah dari *shadīd*, lema menjadi 51. Konvensi tetap terbuka (D-288).

## §5 — Perbandingan tafsir

**Perikop:** penutup laknat/kekal bagi yang mati dalam kekufuran (2:162); pokok tauhid — Tuhan Yang Maha Esa (2:163); tanda-tanda kebesaran Allah di alam (2:164); tandingan-tandingan yang dicintai seperti Allah (2:165); para pemimpin berlepas diri dari para pengikut di hari kiamat (2:166). Kelompok X Al-Mishbah (151–162) ditutup pada 2:162; **AYAT 163 membuka Kelompok XI** (163–…; "Demikian kelompok ayat ini dimulai. Itulah inti dari seluruh ajaran Islam"). **2:163 masih di seksi C' Farrin 2014 (153–177). Rukuk 20 berakhir di 2:163; rukuk 21 = 2:164–167.**

**Sumber yang dibaca sesi ini:** Hamka dibaca langsung dari pemindaian *Tafsir Al-Azhar* Jilid 1 (archive.org, teks penuh `Tafsir Al-Azhar 01_djvu.txt`, item `tafsiralazhar08_201912` — Jilid 1 yang sama dengan Juz 1). Quraish Shihab (Al-Mishbah) dibaca dari PDF *Tafsir Al-Mishbah* Jilid 1 (storage.googleapis.com, "Tafsir Al-Mishbah Jilid 01 -Dr. M. Quraish Shihab.pdf", 653 hlm. PDF; Lentera Hati cet. I–V 2000–2005). Kemenag tahlili dan ringkas dibaca dari litequran.net, disilang-cek surahquran.com ("Tafsir Al-tahlili" 5/5 isi sama; "Tafsir Al-wajiz" 5/5 teks sama). Jalalayn terbaca 5/5 via surahquran.com "Tafsir al-Jalalain" — tetap sekunder, hanya dicatat singkat di "Silang-cek sekunder" tiap ayat. Blok "Tafseer Muntakhab - Indonesian" pada situs yang sama adalah tafsir modern terpisah, bukan Jalalayn klasik — dicatat terpisah dan tidak dipakai. "Terjemahan – Muhammad Quraish Shihab" (Tafsir Muntakhab) pada situs yang sama TIDAK dipakai sebagai sumber (di luar tiga tafsir yang ditetapkan standar).

### §5.1 — QS 2:162 (mereka kekal di dalamnya; tidak diringankan azab; tidak diberi penangguhan)

- **Hamka (hlm. 362–363, lanjutan ayat 161).** "Kekal mereka di dalamnya" (pangkal ayat 162). Kekal dalam kutukan, walaupun telah hancur tulangnya dalam kubur — Fir'aun, Karun, Haman dan Abu Lahab, walaupun telah beribu tahun mereka mati, kutuk Allah dan kutuk Malaikat serta kutuk manusia masih mereka terima; bila timbul manusia lain membawakan kekufuran sebagai mereka, terkenang lagi orang akan mereka dan mengutuk lagi. "Tidak akan diringankan azab atas mereka" — yaitu azab akhirat di samping kutukan di dunia. "Dan tidaklah mereka akan diperdulikan" (ujung ayat 162) — akan dibiarkan mereka berlarut-larut dalam siksaan akhirat. Puncak kekafiran: mengingkari adanya Allah, atau mempersekutukan-Nya dengan yang lain, atau tidak mau percaya kepada adanya hari kemudian (Kiamat) atau tidak mau mengakui wahyu, atau berkata tentang Allah dengan tidak ada pengetahuan. (Catatan: Hamka menerjemahkan *yunẓarūn* sebagai "tidak akan diperdulikan", berbeda dengan terjemahan Kemenag 2019 "tidak diberi penangguhan" — lihat §5.6.6.)
- **Al-Mishbah (AYAT 161-162, hlm. 372–373).** Kutipan ayat 162 di dalam kepala AYAT 161-162 — "Mereka kekal di dalamnya. Tidak akan diringankan siksa dari mereka dan tidak (pula) mereka diberi tangguh (istilah)." Yang dimaksud dengan kekal adalah tinggal dalam waktu yang sangat lama di dalamnya, yakni di dalam laknat itu atau dalam neraka. Mereka juga tidak diberi tangguh dalam siksaan yang diterimanya sebagaimana penangguhan yang mereka dapatkan ketika hidup di dunia, atau mereka tidak akan dilihat oleh Allah dan malaikat-malaikat dengan pandangan kasih sayang. (Pemisahan materi 161 vs 162 di sini editorial tim — D-551. **Kepatuhan D-328:** kepala "AYAT 161-162" dan kutipan ayatnya diperiksa langsung pada PDF sesi ini; kutipan ayat 162 sesuai nomornya, tidak ada pertukaran — D-558.)
- **Tahlili.** (161, 162) — teks IDENTIK dengan tahlili 2:161 (D-548): "Orang-orang kafir, termasuk para Ahli Kitab yang tidak bertobat, kemudian mati dalam kekafiran, mereka tetap mendapat laknat Allah, malaikat dan manusia seluruhnya. Mereka kekal di dalam neraka, tidak akan diringankan siksaan mereka dan tidak akan ditangguhkan. Demikian nasib mereka kelak pada hari kiamat, tidak ada kesempatan lagi untuk bertobat dan mengerjakan amal saleh, dan andaikata mereka sanggup memberikan emas sebesar bumi untuk menebus kesalahan mereka, pasti tidak akan diterima Allah sebagaimana disebutkan dalam firman-Nya: 'Sungguh, orang-orang yang kafir dan mati dalam kekafiran, tidak akan diterima (tebusan) dari seseorang di antara mereka sekalipun (berupa) emas sepenuh bumi, sekiranya dia hendak menebus diri dengannya. Mereka itulah orang-orang yang mendapat azab yang pedih dan tidak memperoleh penolong. (Āli 'Imrān/3: 91)'."
- **Ringkas.** Teks SAMA dengan ringkas 2:161 (D-548): "Sungguh, orang-orang yang kafir dan mati dalam keadaan kafir akan mendapat empat macam pembalasan. Pertama, mereka itu mendapat laknat Allah, para malaikat dan manusia seluruhnya; kedua, mereka kekal di dalamnya, di dalam laknat itu, dan karenanya mereka akan masuk neraka untuk selamanya; ketiga, mereka tidak akan diringankan azabnya; dan keempat, mereka tidak diberi penangguhan sebagaimana pada saat mereka di dunia." (Verifikasi programatis sesi ini: md5 ringkas 162 = md5 ringkas 161; md5 tahlili 162 = md5 tahlili 161.)
- **Perbandingan.** Keempat uraian sepakat: yang kufur dan mati dalam kekufuran kekal di dalam laknat/neraka, tanpa keringanan azab dan tanpa penangguhan. Tidak ada materi baru untuk ayat 162 pada tahlili maupun ringkas — keduanya menduplikasi uraian 161 secara utuh, sehingga untuk ayat ini keduanya tidak menambah materi baru di luar yang sudah ada pada 2:161. Hamka satu-satunya yang memberi uraian khusus 162 (kekal dalam kutukan walau tulang telah hancur; rumusan puncak kekafiran). Al-Mishbah satu-satunya yang merumuskan "kekal" sebagai "tinggal dalam waktu yang sangat lama" dan memberi dua tafsir "tidak diberi tangguh" — lihat §5.3.6.
- **Silang-cek sekunder (Jalalayn):** "(Mereka kekal di dalamnya) maksudnya dalam kutukan atau dalam neraka sebagaimana diisyaratkan dalam kutukan itu. (Tidak diringankan siksa dari mereka) walaupun sekejap mata (dan tidak pula mereka diberi tenggang waktu) untuk mengajukan tobat atau memohon ampun."

### §5.2 — QS 2:163 (Tuhan kamu adalah Tuhan Yang Maha Esa)

- **Hamka ("Mengenal Allah Dengan Memperhatikan Alam", hlm. 363–365; ayat 163–164 dikutip hlm. 363).** Sesudah peringatan keras tentang kutuk laknat bagi yang mati dalam kufur, Tuhan mengemukakan pokok ajaran agama tentang Tuhan. "Dan Tuhan kamu itu, adalah Tuhan Yang Maha Esa" (pangkal ayat 163). Dialah Ilah, Tuhan Pencipta — berdiri sendiri dalam kekuasaan dan penciptaan-Nya, tidak bersekutu dengan yang lain; mustahil berbilang Tuhan itu, sebab kalau Dia berbilang, pecahlah kekuasaan. Dia Esa dalam sifat-Nya sebagai Ilah, sebagai Tuhan Pencipta, dan Esa dalam sifat-Nya sebagai Pemelihara, sebagai Rabb. "Tidak ada Tuhan melainkan Dia. Apabila telah diakui Tunggal-Nya dalam penciptaan-Nya, maka hanya Dialah yang wajib disembah dan dipuja. Itulah yang bernama Tauhid Rububiyah. Dan setelah diakui bahwa Tunggal Dia dalam pemeliharaan-Nya atas alam, maka hanya kepada-Nya sajalah tempat memohon pertolongan. Inilah yang disebut Tauhid Uluhiyah. Tersimpul keduanya di dalam ucapan: 'Hanya kepada Engkau saja Kami menyembah; dan hanya kepada Engkau saja kami memohon pertolongan.'" "Yang Maha Murah, Yang Maha Penyayang" (ujung ayat 163) — Ar-Rahman adalah sifat tetap pada diri-Nya sebagai Ilah, sebagai Tuhan Pencipta, selalu dimulai dengan memakai Alif/lam (Al); Ar-Rahim ialah sifat-Nya dalam keadaan-Nya sebagai Rabb, sebagai Tuhan Pemelihara — membekaslah Ar-Rahim Tuhan pada pemeliharaan. Ayat ini selain menanamkan rasa Tauhid, adalah pula menanamkan rasa cinta; Tuhan Allah bukanlah diakui oleh akal saja adanya, bahkan juga dirasakan dan diresapkan dalam batin.
- **Al-Mishbah (AYAT 163, hlm. 373).** "Tuhanmu adalah Tuhan Yang Maha Esa; tiada Tuhan (yang berhak disembah) melainkan Dia, Yang Maha Pemurah lagi Maha Penyayang." Allah adalah Tuhan kamu semua, hai manusia yang mukmin, kafir atau munafik. Hanya Dia yang berhak kamu sembah. Dia Yang Maha Esa dalam Dzat, sifat dan perbuatan-Nya. Tiada Tuhan yang berhak disembah, tiada juga Penguasa yang menguasai dan mengatur seluruh alam raya melainkan Dia. Dia Yang Maha Pemurah yang melimpahkan rahmat di dunia untuk seluruh makhluk tanpa pilih kasih, serta lagi Maha Penyayang melimpahkan rahmat khusus untuk yang taat kepada-Nya di hari Kemudian nanti. Demikian kelompok ayat ini dimulai. Itulah inti dari seluruh ajaran Islam. Ayat selanjutnya menggambarkan kekuasaan-Nya.
- **Tahlili.** Allah Tuhan yang Maha Esa, yang Maha Pemurah, Maha Penyayang. Dialah yang berhak disembah dan tidak boleh mempersekutukan-Nya dengan menyembah berhala-berhala dan lain sebagainya, seperti yang dilakukan oleh sebagian Ahli Kitab, sebagaimana tersebut dalam firman-Nya: "Mereka menjadikan orang-orang alim (Yahudi), dan rahib-rahibnya (Nasrani) sebagai tuhan selain Allah dan (juga) Al-Masih putra Maryam; padahal mereka hanya disuruh menyembah Tuhan Yang Maha Esa; tidak ada tuhan selain Dia. Mahasuci Dia dari apa yang mereka persekutukan. (at-Taubah/9: 31)." Dialah yang Maha Pengasih lagi Maha Pemurah, yang sangat luas dan banyak rahmat-Nya dan tidak boleh meminta pertolongan (dalam hal-hal yang di luar kesanggupan kodrat manusia) kecuali kepada-Nya, karena meminta rahmat dan pertolongan kepada selain-Nya adalah syirik.
- **Ringkas.** "Dan Tuhan kamu adalah Tuhan Yang Maha Esa, tidak berbilang; tidak ada tuhan yang disembah dengan hak selain Dia, Yang Maha Pengasih, Maha Penyayang." (Hanya satu kalimat — D-552.)
- **Perbandingan.** Keempat uraian sepakat: Tuhan kamu adalah Tuhan Yang Maha Esa; tidak ada tuhan yang berhak disembah selain Dia, Yang Maha Pengasih lagi Maha Penyayang. Hamka paling sistematis (keesaan dalam penciptaan dan pemeliharaan; Tauhid Rububiyah dan Uluhiyah tersimpul dalam Al-Fatihah 1:5; pembedaan Ar-Rahman vs Ar-Rahim — lihat §5.6.1–§5.6.2). Al-Mishbah satu-satunya yang merumuskan keesaan dalam Dzat, sifat, dan perbuatan, tiada Penguasa yang menguasai dan mengatur alam selain Dia, dan pembedaan rahmat (Rahman: rahmat dunia untuk seluruh makhluk tanpa pilih kasih; Rahim: rahmat khusus untuk yang taat di hari Kemudian), serta menegaskan ayat ini sebagai inti seluruh ajaran Islam dan pembuka Kelompok XI. Tahlili satu-satunya yang membawa at-Taubah 9:31 dan larangan meminta pertolongan dalam hal-hal di luar kesanggupan kodrat manusia kepada selain Allah. Ringkas paling ringkas — satu kalimat yang memadatkan terjemahan ayat (D-552).
- **Silang-cek sekunder (Jalalayn):** "(Dan Tuhanmu) yang patut menjadi sembahanmu, (adalah Tuhan Yang Maha Esa) yang tiada bandingan-Nya, baik dalam zat maupun sifat, (tiada Tuhan melainkan Dia) (Dialah Yang Maha Pengasih lagi Maha Penyayang)."

### §5.3 — QS 2:164 (tanda-tanda kebesaran Allah bagi kaum yang berakal) — diringkas dari berkas kerja tafsir

- **Hamka (hlm. 365–370; ayat dikutip hlm. 363).** Tujuh perhatian (langit; bumi; malam dan siang; kapal; air hujan; angin; awan) — angin dan awan dipisah karena angin dekat kepada manusia setiap hari dan awan beredar pada cakrawala yang lebih tinggi; kuncinya "tanda-tanda bagi kaum yang berakal" — mencari Tuhan setelah mempelajari alam (Fathir 35:28). Refleksi ilmu falak, perkapalan modern (kapal besar, kapal selam atom, penerbangan), irigasi dan bendungan Saba', dan kutipan panjang dari buku sarjana Barat tentang Tuhan dan ilmu pengetahuan — kesimpulannya: mencari Tuhan dengan mempelajari alam adalah sistem yang dimulai al-Quran sejak 14 abad lalu; ilmu modern yang menjauh dari kepercayaan kepada Allah "sudah terhitung kolot". (D-554: "tidak kurang dari 23 kali sebutan kapal" dalam al-Quran dan "bendungan besar … negeri Saba' 1.000 tahun sebelum Nabi Muhammad s.a.w." — angka/tahun belum diverifikasi. D-555: ejaan nama dan atribusi buku sarjana Barat belum disilang-cek.)
- **Al-Mishbah (AYAT 164, hlm. 374–375).** Lima poin renungan dengan rumusan khas *khalq* = penciptaan / pengukuran yang teliti / pengaturan — pengaturan sistem kerjanya yang sangat teliti; langit adalah benda-benda angkasa seperti matahari, bulan, dan jutaan gugusan bintang-bintang yang beredar dengan sangat teliti dan teratur; perputaran bumi dan porosnya yang melahirkan malam dan siang serta perbedaannya; bahtera-bahtera yang berlayar di laut membawa apa yang berguna bagi manusia (mengisyaratkan sarana transportasi); air yang Allah turunkan dari langit — siklus yang berulang-ulang, bermula dari air laut yang menguap dan berkumpul menjadi awan, menebal, menjadi dingin, dan akhirnya turun menjadi hujan; aneka binatang yang diciptakan Allah, baik binatang berakal (manusia) atau pun tidak, menyusui, bertelur, melata; angin dan fungsinya; penutup: "tanda-tanda keesaan dan kebesaran Allah bagi kaum yang berakal" (lihat §5.6.3).
- **Tahlili.** Uraian terpanjang pada rentang ini: tujuh butir yang harus diperhatikan dan diselidiki (bumi dan kekayaannya; langit dan orbit; malam dan siang; bahtera; hujan; angin; awan) dengan uraian ilmiah modern — galaksi Bima Sakti (100 milyar bintang) dan 500 milyar galaksi, orbit (Żāriyāt 51:7), unsur kimia bumi, hukum Archimedes, ilmu falak dan cuaca, daftar panjang ayat-ayat hujan.
- **Ringkas.** "Ketahuilah, sesungguhnya pada penciptaan langit dengan ketinggian dan keluasannya serta benda-benda angkasa di lingkupnya…" — enumerasi delapan unsur yang mengikuti urutan lima poin Al-Mishbah, dengan tambahan "bumi yang terhampar luas", rincian "angin, baik yang semilir maupun yang kencang" serta "awan yang menggumpal dan dikendalikan untuk bergelantungan antara langit dan bumi" — bukti turunan terkuat pada rentang ini (§5.7).
- **Perbandingan.** Keempat uraian sepakat: penciptaan langit dan bumi, pergantian malam dan siang, bahtera di laut, air hujan yang menghidupkan bumi yang mati, penyebaran hewan, pengisaran angin dan awan yang dikendalikan — semuanya tanda-tanda kebesaran dan keesaan Allah bagi kaum yang berakal. Hamka paling panjang dan paling modern; Al-Mishbah paling terstruktur; tahlili paling ensiklopedis-ilmiah; ringkas paling dekat dengan Al-Mishbah pada ayat ini (§5.7).
- **Silang-cek sekunder (Jalalayn):** "(Sesungguhnya pada penciptaan langit dan bumi) yakni keajaiban-keajaiban yang terdapat pada keduanya (serta pergantian malam dan siang) dengan datang dan pergi, bertambah serta berkurang, (serta perahu-perahu) atau kapal-kapal (yang berlayar di lautan) tidak tenggelam atau terpaku di dasar laut (dengan membawa apa yang berguna bagi manusia) berupa barang-barang perdagangan dan angkutan, (dan apa yang diturunkan Allah dari langit berupa air) hujan, (lalu dihidupkan-Nya bumi dengannya) yakni dengan tumbuhnya tanam-tanaman (setelah matinya) maksudnya setelah keringnya (dan disebarkan di bumi itu segala jenis hewan) karena mereka berkembang biak dengan rumput-rumputan yang terdapat di atasnya, (serta pengisaran angin) memindahkannya ke utara atau ke selatan dan mengubahnya menjadi panas atau dingin (dan awan yang dikendalikan) atas perintah Allah Taala, sehingga ia bertiup ke mana dikehendaki-Nya (antara langit dan bumi) tanpa ada hubungan dan yang mempertalikan (sungguh merupakan tanda-tanda) yang menunjukkan keesaan Allah Taala (bagi kaum yang memikirkan) serta merenungkan."

### §5.4 — QS 2:165 (manusia yang menjadikan tandingan-tandingan bagi Allah) — diringkas dari berkas kerja tafsir

- **Hamka ("Di Antara Pengikut Dengan Yang Diikut", hlm. 371–373; ayat dikutip hlm. 370).** Andad amat luas — bukan saja memuja dan menyembah, melainkan juga perintah lain atau undang-undang lain yang lebih dipentingkan daripada perintah atau undang-undang Allah; cinta mereka telah terbagi — kalau cinta telah terbagi, bukanlah Tauhid lagi namanya, dan iman telah retak pula; cinta orang beriman satu, tidak terbagi — cinta kepada tanah air, anak isteri, harta-benda hanya karena didorong cintanya kepada Allah dan dipandang sebagai amanat Allah; kebanyakan orang menjadi zalim kepada dirinya sendiri karena taqlid, menuruti ajakan orang lain tanpa memakai pertimbangan diri sendiri; dan ekskursus tentang kerusakan agama umat dahulu oleh pemuka agama yang menentukan halal-haram dan mengucilkan — jembatan ke 2:166.
- **Al-Mishbah (AYAT 165, hlm. 375–376).** Andad berupa berhala, bintang, maupun manusia biasa yang telah tiada, atau pemimpin-pemimpin mereka; mencintai yakni taat kepadanya serta bersedia berkorban untuknya; cinta orang beriman tanpa pamrih, lahir dari bukti-bukti yang mereka yakini serta pengetahuan tentang sifat-sifat-Nya Yang Maha Indah; mukmin taat dan tetap cinta serta memohon bantuan-Nya baik sulit maupun senang, sedang musyrik tidak lagi mengarah kepada berhala-berhala jika menghadapi kesulitan, atau baru mengingat Allah ketika mengalami kesulitan lalu kembali lupa setelah kesulitan teratasi (lihat §5.6.4).
- **Tahlili.** Andad seperti berhala, pemimpin-pemimpin, arwah nenek moyang; pola ganda musyrik — bersyukur dan memuji sesembahan saat mendapat nikmat, berdoa kepada Allah saat ditimpa kesusahan.
- **Ringkas.** "Dan di antara manusia, meski telah menyaksikan tanda kebesaran dan kekuasaan Allah yang demikian banyak dan jelas…" — paling dekat dengan Al-Mishbah pada ayat ini (§5.7), ditambah kalimat pembuka transisi dari 2:164 yang tidak ada padanannya pada Al-Mishbah 165 sebagaimana dibaca (D-557).
- **Perbandingan.** Keempat uraian sepakat: sebagian manusia menjadikan tandingan-tandingan selain Allah yang mereka cintai seperti mencintai Allah; orang-orang beriman jauh lebih kuat cintanya kepada Allah; orang zalim kelak melihat azab dan menyadari bahwa segala kekuatan milik Allah dan azab-Nya sangat berat — penyesalan yang tidak berguna.
- **Silang-cek sekunder (Jalalayn):** orang-orang kafir cintanya kepada Allah itu hanyalah dalam keadaan terdesak atau terpaksa; orang beriman tak hendak berpaling daripada-Nya dalam keadaan bagaimana pun.

### §5.5 — QS 2:166 (orang-orang yang diikuti berlepas diri dari orang-orang yang mengikuti) — diringkas dari berkas kerja tafsir

- **Hamka (hlm. 373–374; ayat 166–167 dikutip hlm. 371).** Dialog pengikut ("Sebab kami mengikut kepada si fulan dan kepada guru anu. Dialah yang telah menyesatkan kami!") dan jawaban implisit pemimpin yang berlepas diri karena masing-masing menghadapi perkaranya sendiri dengan Tuhan; yang mengikut salah pula karena tidak memakai akal sendiri (taqlid, turut-turutan); yang diikut memang salah dan akan mempertanggungjawabkannya, tetapi yang mengikut pun salah; penutup: pemuka yang membuat peraturan halal-haram lain dari peraturan Allah lalu diutamakan peraturannya adalah tandingan Allah — mempersekutukan bukan semata-mata menyembah dan memuja.
- **Al-Mishbah (AYAT 166, hlm. 376–377).** Hubungan pemimpin dengan yang dipimpin dalam kedurhakaan kepada Allah; pemimpin berlepas diri karena enggan bertanggung jawab; harapan yang sirna ketika siksa terlihat di hadapan mata; perumpamaan tali pemanjat yang putus satu demi satu dari kata *taqaththa'at*.
- **Tahlili.** (166, 167) — uraian gabungan dua ayat; teksnya IDENTIK dengan tahlili 2:167 (D-549): yang berlepas diri adalah sesembahan yang mereka sembah selagi di dunia (berhala serta pemimpin-pemimpin); pengikut mengharap kembali ke dunia agar dapat menyembah Allah saja — harapan sia-sia ("nasi telah menjadi bubur"); pintu surga tertutup bagi orang-orang musyrik.
- **Ringkas.** "Itulah hari kiamat, hari ketika orang-orang yang diikuti, yakni para pemimpin, berlepas tangan dari orang-orang yang mengikuti atau orang yang mereka pimpin; dan mereka melihat azab pedih yang tidak bisa mereka hindari, dan pada hari itu segala hubungan antara mereka terputus" — paling dekat dengan Al-Mishbah pada ayat ini (§5.7), ditambah rincian hubungan yang terputus ("baik hubungan nasab, persahabatan, percintaan, maupun pekerjaan") dan rujukan Abasa 80:34-37 yang tidak ada padanannya pada Al-Mishbah 166 maupun tahlili 166 sebagaimana dibaca (D-556). Ringkas 2:166 TIDAK identik dengan ringkas 2:167 (D-549).
- **Perbandingan.** Keempat uraian sepakat: di hari kiamat orang-orang yang diikuti (para pemimpin/sesembahan) berlepas diri dari orang-orang yang mengikuti, ketika azab terlihat di hadapan mata dan segala hubungan di antara mereka terputus.
- **Silang-cek sekunder (Jalalayn):** "(Yakni ketika) orang-orang yang diikuti maksudnya para pemimpin; yang mengikuti maksudnya mereka menyalahkan kekeliruannya."

**Perbandingan seimbang: TIDAK ADA uraian tafsir yang KOSONG pada rentang ini.** Hamka 5/5, Al-Mishbah 5/5, tahlili 5/5, ringkas 5/5. Dengan penomoran tugas ini, ini adalah **rentang seimbang ke-17 berturut-turut** (setelah ke-16 pada 2:157–161). Tidak ada uraian yang diisi dari tafsir lain. Satu uraian dicatat singkat tetapi BUKAN kosong: ringkas 2:163 hanya satu kalimat (D-552).

### §5.6 — Pluralitas sensitif (pendapat berlabel sumber, bukan satu keputusan)

- **§5.6.1 — Apa beda Ar-Rahman dan Ar-Rahim (2:163). PLURALITAS TERPENTING #1 rentang ini.** Hamka: Ar-Rahman adalah sifat tetap pada diri-Nya sebagai Ilah, sebagai Tuhan Pencipta (selalu memakai Alif/lam); Ar-Rahim ialah sifat-Nya dalam keadaan-Nya sebagai Rabb, sebagai Tuhan Pemelihara — membekaslah Ar-Rahim Tuhan pada pemeliharaan. Al-Mishbah: Yang Maha Pemurah (Ar-Rahman) melimpahkan rahmat di dunia untuk seluruh makhluk tanpa pilih kasih; lagi Maha Penyayang (Ar-Rahim) melimpahkan rahmat khusus untuk yang taat kepada-Nya di hari Kemudian nanti. Tahlili: "Dialah yang Maha Pengasih lagi Maha Pemurah, yang sangat luas dan banyak rahmat-Nya" — tanpa pembedaan Rahman/Rahim sebagaimana dibaca. Ringkas: hanya menyebut "Yang Maha Pengasih, Maha Penyayang". Disajikan berlabel; berkas ini tidak memutuskan.
- **§5.6.2 — Tauhid Rububiyah vs Tauhid Uluhiyah (2:163).** Hamka: apabila telah diakui Tunggal-Nya dalam penciptaan-Nya, maka hanya Dialah yang wajib disembah dan dipuja — itulah Tauhid Rububiyah; dan setelah diakui bahwa Tunggal Dia dalam pemeliharaan-Nya atas alam, maka hanya kepada-Nya sajalah tempat memohon pertolongan — inilah Tauhid Uluhiyah; tersimpul keduanya dalam Al-Fatihah 1:5 ("Hanya kepada Engkau saja Kami menyembah; dan hanya kepada Engkau saja kami memohon pertolongan"). Al-Mishbah: Dia Yang Maha Esa dalam Dzat, sifat dan perbuatan-Nya; tiada Tuhan yang berhak disembah, tiada juga Penguasa yang menguasai dan mengatur seluruh alam raya melainkan Dia — tanpa memakai istilah Rububiyah/Uluhiyah sebagaimana dibaca. Tahlili: Dialah yang berhak disembah; tidak boleh meminta pertolongan (dalam hal-hal yang di luar kesanggupan kodrat manusia) kecuali kepada-Nya, karena meminta rahmat dan pertolongan kepada selain-Nya adalah syirik. Jalalayn (sekunder): Tuhan Yang Maha Esa "yang tiada bandingan-Nya, baik dalam zat maupun sifat". Disajikan berlabel; berkas ini tidak memutuskan.
- **§5.6.3 — Apa makna *khalq* dan bagaimana struktur tanda-tanda itu (2:164).** Al-Mishbah: kata *khalq* dapat berarti penciptaan, dapat juga berarti pengukuran yang teliti atau pengaturan — pengaturan sistem kerjanya yang sangat teliti; langit adalah benda-benda angkasa yang beredar dengan sangat teliti dan teratur; lima poin renungan (langit dan bumi; malam dan siang; bahtera; air; binatang). Hamka: tujuh perhatian (langit; bumi; malam dan siang; kapal; air hujan; angin; awan) — angin dan awan dipisah karena angin dekat kepada manusia setiap hari dan awan beredar pada cakrawala yang lebih tinggi; kuncinya "tanda-tanda bagi kaum yang berakal" — mencari Tuhan setelah mempelajari alam (Fathir 35:28). Tahlili: tujuh butir yang harus diperhatikan dan diselidiki (bumi dan kekayaannya; langit dan orbit; malam dan siang; bahtera; hujan; angin; awan) dengan uraian ilmiah modern (galaksi, orbit, Archimedes, siklus hujan). Jalalayn (sekunder): tanda-tanda "yang menunjukkan keesaan Allah Taala" bagi kaum yang memikirkan serta merenungkan. Disajikan berlabel; berkas ini tidak memutuskan.
- **§5.6.4 — Apa itu cinta yang membagi tauhid, dan siapa andad itu (2:165). PLURALITAS TERPENTING #2 rentang ini.** Hamka: andad amat luas — bukan saja memuja dan menyembah, melainkan juga perintah lain atau undang-undang lain yang lebih dipentingkan daripada perintah atau undang-undang Allah; cinta mereka telah terbagi — kalau cinta telah terbagi, bukanlah Tauhid lagi namanya, dan iman telah retak pula; cinta orang beriman satu, tidak terbagi — cinta kepada tanah air, anak isteri, harta-benda hanya karena didorong cintanya kepada Allah dan dipandang sebagai amanat Allah. Al-Mishbah: andad berupa berhala, bintang, manusia biasa yang telah tiada, pemimpin-pemimpin; mencintai yakni taat kepadanya serta bersedia berkorban untuknya; cinta orang beriman tanpa pamrih, lahir dari bukti-bukti yang mereka yakini serta pengetahuan tentang sifat-sifat-Nya Yang Maha Indah; mukmin taat dan tetap cinta serta memohon bantuan-Nya baik sulit maupun senang, sedang musyrik tidak lagi mengarah kepada berhala-berhala jika menghadapi kesulitan, atau baru mengingat Allah ketika mengalami kesulitan lalu kembali lupa setelah kesulitan teratasi. Tahlili: andad seperti berhala, pemimpin-pemimpin, arwah nenek moyang; pola ganda musyrik — bersyukur dan memuji sesembahan saat mendapat nikmat, berdoa kepada Allah saat ditimpa kesusahan. Ringkas: cinta mukmin "sangat besar … melebihi cinta orang musyrik kepada sesembahan dan berhala mereka". Jalalayn (sekunder): orang-orang kafir cintanya kepada Allah itu hanyalah dalam keadaan terdesak atau terpaksa; orang beriman tak hendak berpaling daripada-Nya dalam keadaan bagaimana pun. Disajikan berlabel; berkas ini tidak memutuskan.
- **§5.6.5 — Siapa yang diikuti dan siapa yang mengikuti, dan siapa yang salah (2:166).** Hamka: yang diikut adalah pimpinan atau pemuka-pemuka yang menentukan pula peraturan halal dan haram, lain dari peraturan Allah — mengikut peraturan itu sama dengan mempersekutukan pemuka itu dengan Allah; yang mengikut salah pula sebab tidak memakai akal sendiri (taqlid, turut-turutan); yang diikut memang salah dan akan mempertanggungjawabkannya, tetapi yang mengikut pun salah. Al-Mishbah: hubungan pemimpin dengan yang dipimpin dalam kedurhakaan kepada Allah; pemimpin berlepas diri karena enggan bertanggung jawab; perumpamaan tali pemanjat yang putus satu demi satu (*taqaththa'at*). Tahlili: yang berlepas diri adalah sesembahan yang mereka sembah selagi di dunia (berhala serta pemimpin-pemimpin); pengikut mengharap kembali ke dunia agar dapat menyembah Allah saja — harapan sia-sia ("nasi telah menjadi bubur"); pintu surga tertutup bagi orang-orang musyrik. Ringkas: yang diikuti yakni para pemimpin; hubungan yang terputus meliputi nasab, persahabatan, percintaan, maupun pekerjaan; setiap manusia mempertanggungjawabkan perbuatan masing-masing (Abasa 80:34-37). Jalalayn (sekunder): yang diikuti maksudnya para pemimpin; yang mengikuti maksudnya mereka menyalahkan kekeliruannya. Disajikan berlabel; berkas ini tidak memutuskan.
- **§5.6.6 — Apa makna "kekal" (*khālidīn*) dan "tidak diberi tangguh" (*yunẓarūn*) (2:162).** Al-Mishbah: kekal = tinggal dalam waktu yang sangat lama di dalamnya, yakni di dalam laknat itu atau dalam neraka; tidak diberi tangguh = tidak ada penangguhan seperti yang mereka dapatkan ketika hidup di dunia, atau mereka tidak akan dilihat oleh Allah dan malaikat-malaikat dengan pandangan kasih sayang. Hamka: kekal dalam kutukan, walaupun telah hancur tulangnya dalam kubur (Fir'aun, Karun, Haman, Abu Lahab); "tidak akan diringankan azab atas mereka" yaitu azab akhirat di samping kutukan di dunia; dan Hamka menerjemahkan *yunẓarūn* sebagai "tidaklah mereka akan diperdulikan" — akan dibiarkan mereka berlarut-larut dalam siksaan akhirat (berbeda dengan terjemahan Kemenag 2019 "tidak diberi penangguhan"). Ringkas: empat macam pembalasan — laknat; kekal di dalam laknat itu, karenanya masuk neraka untuk selamanya; tidak diringankan azabnya; tidak diberi penangguhan sebagaimana pada saat mereka di dunia. Tahlili: kekal di dalam neraka, tidak akan diringankan siksaan mereka dan tidak akan ditangguhkan; tebusan emas sebesar bumi pun tidak diterima (Ali Imran 3:91). Jalalayn (sekunder): kekal "dalam kutukan atau dalam neraka"; tidak diringankan "walaupun sekejap mata"; tidak diberi tenggang waktu "untuk mengajukan tobat atau memohon ampun". Disajikan berlabel; berkas ini tidak memutuskan.
- **§5.6.7 — Apa makna *asbāb* (2:166). PLURALITAS TERPENTING #3 rentang ini.** Hamka: "putuslah dengan mereka segala harapan" — *asbāb* diterjemahkan sebagai harapan; azab berdiri di hadapan mata, segala harapan telah putus, hukuman mesti dijalani. Kemenag 2019 (terjemahan): "segala hubungan antara mereka terputus". Al-Mishbah: "segala hubungan antara mereka terputus sama sekali" — hubungan pemimpin dengan yang dipimpin, yang tadinya penuh harapan. Ringkas: "segala hubungan antara mereka terputus, baik hubungan nasab, persahabatan, percintaan, maupun pekerjaan". Jalalayn (sekunder): "segala hubungan" yang terdapat di dunia selama ini "berupa kekeluargaan dan kasih sayang". Disajikan berlabel; berkas ini tidak memutuskan.

### §5.7 — Pola Kemenag ringkas terhadap Al-Mishbah (D-550)

**Temuan: pola "ringkas = parafrasa dekat Al-Mishbah" BERLANJUT PENUH pada rentang ini — 5/5 TURUNAN DEKAT (SEBAGIAN).** Setelah 5/5 pada 2:152–156 (awal rantai penuh baru, setelah rantai lama PUTUS di 2:147–151) dan 5/5 pada 2:157–161 (rentang penuh kedua), pada 2:162–166 ringkas kembali dekat dengan Al-Mishbah pada **kelima ayat** — masing-masing dengan satu-dua unsur pokok Al-Mishbah yang dibawa hampir verbatim/parafrasa dekat — walau materi khas Al-Mishbah yang lain mayoritas absen, sehingga klasifikasinya tetap **sebagian**, bukan penuh. Ini adalah **rentang penuh ketiga berturut-turut dalam rantai baru** yang dibuka 2:152–156. Klasifikasi mengikuti skala dossier sebelumnya: TURUNAN DEKAT (SEBAGIAN) = satu-dua unsur pokok Al-Mishbah dibawa hampir verbatim/parafrasa dekat, tetapi materi khas Al-Mishbah yang lain mayoritas absen; CAMPURAN = kerangka/frasa kunci sejajar tetapi materi khas Al-Mishbah mayoritas absen tanpa unsur pokok yang dibawa dekat. Pada rentang ini tidak ada ayat yang CAMPURAN dan tidak ada yang VERBATIM PENUH (tidak ada satu pun ayat yang ringkasnya menyalin satu paragraf penuh Al-Mishbah).

**Catatan atribusi (F-334, dossier 2:147–151):** teks "ringkas" litequran.net ditemukan identik verbatim 5/5 dengan "Tafsir Al-wajiz" (Zuhaili) pada surahquran.com — atribusi label "ringkas Kemenag" dipertanyakan dan menunggu konfirmasi cetakan; TIDAK ada perubahan label retroaktif. Temuan ini TIDAK mengubah klasifikasi pola dalam berkas ini: yang dibandingkan adalah teks ringkas/wajiz sebagaimana dibaca terhadap Al-Mishbah, dan kedekatan tekstual itu berdiri apa adanya; yang masih DRAF adalah label atribusinya, bukan kedekatannya. Koordinator yang menetapkan label final.

- **2:162 — TURUNAN DEKAT, SEBAGIAN (berlanjut; BLOK BERULANG).** Ringkas 2:162 adalah teks yang SAMA dengan ringkas 2:161 (D-548) — satu paragraf "empat macam pembalasan" yang diduplikasi pada halaman 2:161 dan 2:162 (md5 identik, verifikasi programatis sesi ini); tahlili 2:162 pun identik dengan tahlili 2:161. Karena itu klasifikasinya mewarisi klasifikasi 2:161: unsur pokok Al-Mishbah 161–162 yang dibawa dalam blok itu ("mereka itu mendapat laknat Allah, para malaikat dan manusia semuanya. Mereka kekal di dalamnya. Tidak akan diringankan siksa dari mereka dan tidak (pula) mereka diberi tangguh" → "akan mendapat empat macam pembalasan. Pertama, mereka itu mendapat laknat Allah, para malaikat dan manusia seluruhnya; kedua, mereka kekal di dalamnya, di dalam laknat itu, dan karenanya mereka akan masuk neraka untuk selamanya; ketiga, mereka tidak akan diringankan azabnya; dan keempat, mereka tidak diberi penangguhan sebagaimana pada saat mereka di dunia") — parafrasa dekat; rumusan "empat macam pembalasan" adalah padatan atas keempat unsur Al-Mishbah itu. Materi khas Al-Mishbah 161–162 yang absen pada ringkas: nuansa "manusia semuanya" + dua pendapat (manusia yang taat vs kutuk-mengutuk di akhirat, Ankabut 29:25); kata "kafir" untuk mencap penyembunyi kebenaran; "kekal" sebagai waktu yang sangat lama; dua tafsir "tidak diberi tangguh"; bingkai penutup Bani Isra'il 40–42. **Catatan klasifikasi:** karena teksnya duplikat, 2:162 tidak menambah bukti kedekatan yang independen dari 2:161; bila cetakan *Tafsir Ringkas/Wajiz* ternyata membedakan uraian 161 dan 162, klasifikasi ini harus direvisi (D-548).
- **2:163 — TURUNAN DEKAT, SEBAGIAN (berlanjut; BUKTI LEMAH).** Unsur pokok yang dibawa: Al-Mishbah: "Tuhanmu adalah Tuhan Yang Maha Esa; tiada Tuhan (yang berhak disembah) melainkan Dia, Yang Maha Pemurah lagi Maha Penyayang" → ringkas: "Dan Tuhan kamu adalah Tuhan Yang Maha Esa, tidak berbilang; tidak ada tuhan yang disembah dengan hak selain Dia, Yang Maha Pengasih, Maha Penyayang" — parafrasa dekat; frasa khas Al-Mishbah "(yang berhak disembah)" hadir sebagai "yang disembah dengan hak". Materi khas Al-Mishbah 163 yang absen pada ringkas: "Allah adalah Tuhan kamu semua, hai manusia yang mukmin, kafir atau munafik"; Esa dalam Dzat, sifat, dan perbuatan; tiada Penguasa yang menguasai dan mengatur seluruh alam raya; pembedaan Rahman (rahmat dunia untuk seluruh makhluk tanpa pilih kasih) vs Rahim (rahmat khusus untuk yang taat di hari Kemudian); "Itulah inti dari seluruh ajaran Islam". **Catatan klasifikasi:** ayat ini pendek dan ringkasnya hanya satu kalimat (D-552), sehingga kedekatan ini sebagian besar bertumpu pada rumusan terjemahan ayat itu sendiri — bukti turunan yang paling lemah pada rentang ini; klasifikasinya tetap TURUNAN DEKAT (SEBAGIAN) atas dasar frasa "yang disembah dengan hak" yang sejajar dengan parenthetical Al-Mishbah, tetapi harus dibaca dengan catatan kelemahan ini.
- **2:164 — TURUNAN DEKAT, SEBAGIAN (berlanjut; PALING KUAT PADA RENTANG INI).** Unsur pokok yang dibawa: Al-Mishbah lima poin renungan → ringkas delapan unsur dalam urutan yang sama: (1) Al-Mishbah: "Yang dimaksud dengan langit adalah benda-benda angkasa seperti matahari, bulan, dan jutaan gugusan bintang-bintang" → ringkas: "penciptaan langit dengan ketinggian dan keluasannya serta benda-benda angkasa di lingkupnya" — parafrasa dekat; (2) Al-Mishbah: "perputaran bumi dan porosnya yang melahirkan malam dan siang serta perbedaannya, baik dalam masa maupun dalam panjang serta pendek siang dan malam" → ringkas: "pergantian malam dan siang dengan perubahan panjang-pendeknya dan kemanfaatan masing-masing" — parafrasa dekat; (3) Al-Mishbah: "bahtera-bahtera yang berlayar di laut, membawa apa yang berguna bagi manusia. Ini mengisyaratkan sarana transportasi" → ringkas: "kapal dan perahu yang berlayar di laut dengan membawa muatan berupa manusia dan aneka ragam barang yang bermanfaat bagi manusia" — parafrasa dekat; (4) Al-Mishbah: "apa yang Allah turunkan dari langit berupa air … siklus yang berulang-ulang, bermula dari air laut yang menguap dan berkumpul menjadi awan, menebal, menjadi dingin, dan akhirnya turun menjadi hujan" → ringkas: "apa yang diturunkan Allah dari langit berupa air, lalu dengan air itu dihidupkan-Nya bumi dengan berbagai macam tumbuhan setelah tanaman tersebut mati atau kering" — parafrasa dekat (dengan penekanan pada penghidupan bumi, bukan siklus hujan); (5) Al-Mishbah: "aneka binatang yang diciptakan Allah, baik binatang berakal (manusia) atau pun tidak, menyusui, bertelur, melata" → ringkas: "apa yang Dia tebarkan di dalam dan di permukaan-nya berupa bermacam-macam binatang" — parafrasa dekat; ditambah angin dan awan yang pada Al-Mishbah disebut dalam poin keempat ("memperhatikan pula angin dan fungsinya") dan dalam kutipan ayat → ringkas: "perkisaran angin, baik yang semilir maupun yang kencang; dan awan yang menggumpal dan dikendalikan untuk bergelantungan antara langit dan bumi" — parafrasa dekat; dan penutup Al-Mishbah: "tanda-tanda keesaan dan kebesaran Allah bagi kaum yang berakal" → ringkas: "tanda-tanda kebesaran Allah bagi orang-orang yang mengerti, menggunakan akalnya untuk mengambil pelajaran" — parafrasa dekat. Materi khas Al-Mishbah yang absen pada ringkas: *khalq* sebagai pengukuran yang teliti / pengaturan sistem kerja yang sangat teliti; langit yang beredar dengan sangat teliti dan teratur; air "baik yang cair maupun yang membeku"; siklus hujan yang berulang (menguap → awan → menebal → dingin → hujan); klasifikasi binatang; angin dan fungsinya sebagai kebutuhan kelangsungan hidup. Materi yang hanya ada pada ringkas: "bumi yang terhampar luas" dan rincian "angin, baik yang semilir maupun yang kencang" serta "awan yang menggumpal".
- **2:165 — TURUNAN DEKAT, SEBAGIAN (berlanjut).** Unsur pokok yang dibawa: Al-Mishbah: "Di antara manusia ada orang-orang yang menyembah tandingan-tandingan selain Allah; mereka mencintainya sebagaimana mereka mencintai Allah. Adapun orang-orang yang beriman cinta mereka kepada Allah sangat kuat" → ringkas: "masih ada saja orang yang menyembah tuhan selain Allah. Mereka menjadikannya sebagai tandingan Allah, yang mereka cintai seperti mereka mencintai Allah. … Adapun orang-orang yang beriman sangat besar cintanya kepada Allah melebihi cinta orang musyrik kepada sesembahan dan berhala mereka" — parafrasa dekat; dan Al-Mishbah: "jika seandainya orang-orang yang berbuat zalim itu mengetahui ketika mereka melihat siksa pada hari Kiamat, bahwa semua kekuatan adalah kepunyaan Allah dan bahwa Allah amat pedih siksaan-Nya, niscaya mereka menyesal" → ringkas: "Sekiranya orang-orang yang berbuat zalim itu melihat dan mengetahui, ketika mereka melihat, menerima, dan merasakan azab pada hari kiamat, sedang mereka dan sesembahan mereka tidak mampu berbuat apa-apa, maka mereka baru menyadari bahwa kekuatan itu semuanya milik Allah dan bahwa Allah sangat berat azab-Nya. Ketika itulah mereka baru menyesali kezaliman yang telah mereka lakukan, penyesalan yang tidak berguna sedikit pun" — parafrasa dekat. Materi khas Al-Mishbah yang absen pada ringkas: daftar andad (berhala, bintang, manusia biasa yang telah tiada, pemimpin-pemimpin); mencintai sebagai taat dan bersedia berkorban; cinta mukmin tanpa pamrih, lahir dari bukti dan pengetahuan tentang sifat-sifat-Nya; kontras sulit/senang (mukmin tetap cinta dan memohon bantuan; musyrik tidak mengarah ke berhala saat sulit, baru ingat Allah saat sulit lalu lupa). Materi yang hanya ada pada ringkas: kalimat pembuka "meski telah menyaksikan tanda kebesaran dan kekuasaan Allah yang demikian banyak dan jelas" (D-557) dan seruan "Mahasuci Allah dari segala tandingan dan sekutu".
- **2:166 — TURUNAN DEKAT, SEBAGIAN (berlanjut).** Unsur pokok yang dibawa: Al-Mishbah: "(Yaitu) ketika orang-orang yang diikuti itu berlepas diri dari orang-orang yang mengikutinya, dan mereka melihat siksa; dan (ketika) segala hubungan antara mereka terputus sama sekali" → ringkas: "hari ketika orang-orang yang diikuti, yakni para pemimpin, berlepas tangan dari orang-orang yang mengikuti atau orang yang mereka pimpin; dan mereka melihat azab pedih yang tidak bisa mereka hindari, dan pada hari itu segala hubungan antara mereka terputus" — parafrasa dekat; dan Al-Mishbah: "hubungan antara pemimpin dengan yang dipimpin, kepemimpinan dan keikutan dalam kedurhakaan kepada Allah" → ringkas: "orang-orang yang diikuti, yakni para pemimpin" — parafrasa dekat. Materi khas Al-Mishbah yang absen pada ringkas: harapan yang sirna ketika siksa terlihat di hadapan mata; pemimpin berlepas diri karena enggan bertanggung jawab; perumpamaan tali pemanjat yang putus satu demi satu dari kata *taqaththa'at*. Materi yang hanya ada pada ringkas: rincian hubungan yang terputus ("baik hubungan nasab, persahabatan, percintaan, maupun pekerjaan") dan rujukan Abasa 80:34-37 (D-556).

**Kesimpulan.** (a) Pola "ringkas = parafrasa/padatan Al-Mishbah" yang kembali penuh pada 2:152–156 (5/5) dan berlanjut pada 2:157–161 (5/5) **berlanjut penuh pada 2:162–166 — 5/5 turunan dekat (sebagian)** — rentang penuh ketiga berturut-turut dalam rantai baru. (b) Kedekatannya tetap SEBAGIAN pada semua ayat: tidak satu pun ayat yang ringkasnya menyalin satu paragraf penuh Al-Mishbah; materi khas Al-Mishbah yang panjang (nuansa "manusia semuanya", bingkai 40–42, *khalq* sebagai pengukuran teliti, cinta tanpa pamrih, perumpamaan tali) tetap absen. (c) Dua ciri pada rentang ini: ringkas 2:162 menduplikasi blok 161 pada halaman kedua (D-548) — blok 159–161 kini menjadi blok 159–162 — dan 2:164 adalah bukti turunan terkuat pada rentang ini (enumerasi delapan unsur mengikuti lima poin Al-Mishbah), sedangkan 2:163 adalah bukti terlemah (satu kalimat, sebagian besar bertumpu pada rumusan ayat). (d) Sisi ringkas pola ini TERKONFIRMASI secara independen lewat dua situs (litequran.net dan surahquran.com "Tafsir Al-wajiz", teks sama 5/5); sisi Al-Mishbah dibaca langsung dari PDF sesi ini — kesimpulan pola tetap **DRAF** sampai cek cetakan *Tafsir Ringkas/Wajiz* (D-550); label atribusi "ringkas Kemenag" sendiri dipertanyakan per F-334 (lihat catatan di atas) dan menunggu konfirmasi cetakan.

### §5.8 — Asbabun nuzul (hanya dari sumber sekunder = DRAF)

Standar §7: urutan turun dan asbabun nuzul hanya dari sumber sekunder = DRAF; tampilkan hanya dengan rujukan 'ulūm al-Qur'ān spesifik atau jangan tampilkan. **Klaim asbab pada rentang ini (semuanya DRAF, D-553):** (a) Jalalayn 2:162 (sekunder, jembatan ke ayat berikut): "Ayat berikut diturunkan ketika mereka berkata, 'Gambarkanlah kepadaku tentang Tuhanmu!'" — klaim asbab untuk 2:163, DRAF. (b) Jalalayn 2:163 (sekunder, jembatan ke ayat berikut): "Ketika mereka menuntut buktinya, turunlah ayat," — klaim asbab untuk 2:164, DRAF. **Penyeimbang:** Hamka 2:160 (rentang lalu) menegaskan jangan terlalu berpegang kepada Asbabun-Nuzul — ayat 159–160 menjadi hasungan bagi umat Islam sendiri; peringatan yang sama berlaku untuk rentang ini. Tidak ada klaim asbab pada rentang ini dari Hamka, Al-Mishbah, maupun tahlili sebagaimana dibaca sesi ini.

### §5.9 — Catatan kaki Kemenag 2019 pada rentang ini

Satu catatan kaki: no. 47 di 2:164 — nomor DAN isi dari payload Bimas; isi dibaca juga dari litequran.net oleh tim tafsir (tersupersi oleh bacaan payload Bimas tim teks). Lihat §3.5.1. Rantai penomoran: … 43, 44, 45 (2:158) → 46 (2:160) → **47 (2:164)**. Tidak ada catatan kaki lain pada 2:162–166.

## §6 — Qiraat dan rasm

Seluruh lapisan qiraat selain Hafs DRAF, tanpa tabel varian dari ingatan/agregator (standar §6; D-562). Rasm Utsmani vs imla'i belum diputuskan. Tidak ada varian qiraat yang dicatat pada rentang ini.

## §7 — Daftar DRAF gabungan

Nomor D- final: **D-505 s.d. D-562 (58 butir)**. Penomoran melanjutkan dossier 2:157–161 (D-444 s.d. D-504). Daftar sementara tim (teks 32, tafsir 14, validasi 26, anotasi 13 = 85 butir) digabung dan dideduplikasi koordinator menjadi 58 butir di bawah ini.

| No. | Butir | Status |
|---|---|---|
| D-505 | Atribusi terjemahan Bimas "Edisi Penyempurnaan 2019" (LPMQ): label edisi tidak tampak eksplisit pada laman Bimas (0 kemunculan "2019"/"Penyempurnaan"/"LPMQ"). Verifikasi akhir ke PDF/cetakan resmi 2019 masih diperlukan. | DRAF |
| D-506 | Catatan kaki Kemenag: 1 pada rentang ini — no. 47 di 2:164. Nomor/lokus dari tampilan Bimas (tombol sesudah "pergantian malam dan siang,"); isi dibaca dari payload Bimas (lihat §3.5.1). Rantai penomoran: 46 (2:160) → **47 (2:164)**; no. 48 berikutnya di 2:178. Isi tetap DRAF sampai verifikasi PDF/cetakan resmi 2019. | DRAF |
| D-507 | QAC `wordbyword.jsp` halaman bersama: 2:162/2:163 byte-identik (35.013 byte; 18 tautan: 9+9); 2:165/2:166 byte-identik (46.405 byte; 43 tautan: 31+12); 2:164 berdiri sendiri (45.928 byte; 43 tautan). 2:162 TIDAK berbagi halaman dengan 2:161 (halaman 2:161 = 38.402 byte, pasangan 2:160/2:161, konsisten dengan dossier lalu). Hitungan diverifikasi lewat `wordmorphology.jsp` langsung (10 lokus, HTTP 200) + Quran.com. Tim anotasi mengukur ukuran byte berbeda (35.374 / 46.766 / 46.289 / 38.763 byte; MD5 `21243ea6…` dan `7da8d696…`) — lihat §9.1 butir 3. | DRAF (catatan) |
| D-508 | Bayna.co 404 pada kelima ayat (2:162–166) — pola 404 sejak 2:71 berlanjut; bukan saksi token; hitungan token bersandar pada QAC + Quran.com. Tim validasi mencatat beranda HTTP 302 dan `wordbyword.jsp` 2:162 HTTP 403 — kode berubah, tetap tidak dapat diakses (lihat §9.1 butir 4). | DRAF (catatan) |
| D-509 | Quran.com `text_uthmani`: 2:165 dan 2:166 identik dengan Tanzil (ayat identik kesebelas dan kedua belas dalam seri; setelah 2:128, 2:134, 2:137, 2:141, 2:142, 2:147, 2:148, 2:150, 2:152, 2:158); 2:162, 2:163, 2:164 masing-masing +tatweel sebelum dagger alif (total 9 sisipan). | DRAF (catatan) |
| D-510 | AlQuranCloud `quran-uthmani` eksplisit vs Tanzil: 2/5 identik (2:162, 2:166); 2:163 +2 U+06ED, 2:164 +4 U+06E2 dan tatweel+hamzah-atas → hamzah mandiri, 2:165 +3 U+06ED; waqf AQC sama persis dengan Tanzil 5/5. Jangan pakai AlQuranCloud sebagai saksi teks Arab. | DRAF (catatan) |
| D-511 | Peringatan D-138 terverifikasi ulang (ketujuh kalinya): endpoint AlQuranCloud tanpa edisi masih mengembalikan `quran-uthmani-quran-academy`; host `api.alqurancloud.com` gagal total (HTTP 000), host `api.alquran.cloud` berhasil (HTTP 200). | DRAF (peringatan berdiri) |
| D-512 | Waqf berbeda 4/5 ayat; sama penuh 1/5 (2:166). Pola Bimas: ۖ ×1, ۗ ×1, ۚ ×2, ۙ ×3; Tanzil: ۖ ×3, ۗ ×1. | DRAF |
| D-513 | Bimas menambah ۖ ×1 (sesudah *dābbatin* 2:164) dan ۙ ×3 pada 2:165 (sesudah *lillāh* — menggantikan ۗ Tanzil — sesudah *al-ʿadhāb*, dan sesudah *jamīʿān*), ketiganya menempel pada kata sebelumnya, padahal Tanzil tanpa waqf pada posisi-posisi itu (kecuali *lillāh* yang pada Tanzil berwaqf ۗ). | DRAF |
| D-514 | Rukuk 20 = 2:153–163 berakhir di 2:163; rukuk 21 = 2:164–167 dibuka (Quran.com ruku 20 untuk 2:162–163, 21 mulai 2:164 s.d. 2:167; AlQuranCloud sama; ʿain kecil U+08D6 di akhir Arab Bimas 2:163). DRAF sampai cek cetakan Mushaf. | DRAF |
| D-515 | Halaman 24 = 2:154–163 (10 ayat) berakhir; halaman 25 = 2:164–169 (6 ayat) dibuka 2:164 (Quran.com `by_page/24` dan `by_page/25`; AlQuranCloud sama). DRAF sampai cek cetakan Mushaf. | DRAF |
| D-516 | Perbedaan encoding Bimas vs Tanzil: syaddah 50 vs 45 (2:163 sama jumlah tetapi beda kata: +*wāḥidun* −*lā*; 2:164 +2: *wa-taṣrīf*, *yaʿqilūn*; 2:165 +3: *yattakhidhu*, *yuḥibbūnahum*, *wa-anna*); dagger alif 17 vs 11 (2:165 +6); maddah U+0653 4 vs 8 (Bimas memakai madda kecil U+06E4 ×4 di 2:164); waslah 0 vs 35; nol kecil U+06DF 0 vs 5; tatweel 0 vs 1 (2:164). | DRAF (catatan) |
| D-517 | Latin Bimas 2:162: *fīhā,* memakai koma; *‘anhumul-‘ażābu* (ʿan + hum + al-ʿadhāb). | DRAF |
| D-518 | Latin Bimas 2:163: *ilāhuw wāḥid(un)* (ilāhun + wāḥidun), *huwar-raḥmānur-raḥīm(u)* (huwa + ar-raḥmān + ar-raḥīm). | DRAF |
| D-519 | Latin Bimas 2:164: *wa mā anzalallāhu* (wa + mā berspasi), *mim mā'in* (min + māʾ), *la'āyātil liqaumiy* (la-āyātin + li-qawmin). | DRAF |
| D-520 | Latin Bimas 2:165: *may yattakhiżu* (man + yattakhidhu), *wa lau yaral-lażīna* (wa + law berspasi vs *wal-lażīna*), *wa annallāha* (wa + anna + Allāh). | DRAF |
| D-521 | Latin Bimas 2:166: *tabarra'al-lażīnattubi‘ū* (tabarraʾa + al-ladhīna + uttubiʿū, rantai tiga kata), *minal-lażīnattaba‘ū*, *ra'awul-‘ażāba*. | DRAF |
| D-522 | Diagnostik redaksi 2:162: dua kalimat (2019) vs satu kalimat berkoma (R33); "azab dari mereka" (2019) vs "azabnya" (R33) vs "siksa dari mereka" (pra); "di dalamnya (laknat)" (2019/R33) vs "di dalam laknat itu" (pra). | DRAF |
| D-523 | Diagnostik redaksi 2:163: "Tuhan kamu adalah" (2019, tanpa "Dan") vs "Dan Tuhan kamu adalah" (R33) vs "Dan Tuhanmu adalah" (pra); dua kalimat (2019) vs satu kalimat berkoma (R33) vs dua klausa bertitik-koma (pra); "Yang Maha Pengasih lagi Maha Penyayang" (2019) vs "Yang Maha Pengasih, Maha Penyayang" (R33) vs "Yang Maha Pemurah lagi Maha Penyayang" (pra). | DRAF |
| D-524 | Diagnostik redaksi 2:164: "bahtera" (2019/pra) vs "kapal" (R33); "lalu dengannya Dia menghidupkan bumi" (2019) vs "lalu dengan itu dihidupkan-Nya bumi" (R33) vs "lalu dengan air itu Dia hidupkan bumi" (pra); "Dia menebarkan di dalamnya semua jenis hewan" (2019) vs "Dia tebarkan di dalamnya bermacam-macam binatang" (R33) vs "Dia sebarkan di bumi itu segala jenis hewan" (pra); "pengisaran angin" (2019/pra) vs "perkisaran angin" (R33); "bagi kaum yang mengerti" (2019) vs "bagi orang-orang yang mengerti" (R33) vs "bagi kaum yang memikirkan" (pra). | DRAF |
| D-525 | Diagnostik redaksi 2:165: "menjadikan (sesuatu) selain Allah sebagai tandingan-tandingan (bagi-Nya)" (2019) vs "menyembah tuhan selain Allah sebagai tandingan" (R33) vs "menyembah tandingan-tandingan selain Allah" (pra); "sangat kuat cinta mereka kepada Allah" (2019) vs "sangat besar cintanya kepada Allah" (R33) vs "amat sangat cintanya kepada Allah" (pra); "sangat keras azab-Nya" (2019) vs "sangat berat azab-Nya" (R33/pra). | DRAF |
| D-526 | Diagnostik redaksi 2:166: "saat mereka (orang-orang yang diikuti) melihat azab" (2019, glosa eksplisit) vs "dan mereka melihat azab" (R33) vs "dan mereka melihat siksa" (pra); "berlepas tangan" (2019/R33) vs "berlepas diri" (pra); "segala hubungan antara mereka terputus" (2019/R33) vs "…terputus sama sekali" (pra). | DRAF |
| D-527 | Penanda catatan kaki Quran.com (bukan Kemenag): R33 ×1 pada 2:165 (0 pada 2:162, 2:163, 2:164, 2:166); Saheeh International: 0 pada kelima ayat. Ejaan "Saheeh" dan edisinya masih DRAF. | DRAF |
| D-528 | Tatweel 1 di seluruh rentang (Tanzil, 2:164 *la-āyātin*). Total tatweel 2:1–161 = 39; 2:1–166 = 40. Rantai empat rentang berturut-turut tanpa tatweel PUTUS di sini — dicatat agar tim berikutnya tidak mengklaim lima rentang berturut-turut. | DRAF (catatan) |
| D-529 | Tidak ada codepoint baru vs 2:1–141 maupun vs 2:1–161. | DRAF (catatan) |
| D-530 | Paralelisme: 2:162 ternormalisasi identik dengan 3:88 (mentah berbeda hanya ۖ) — pasangan identik utuh KETIGA dalam seri; *inna fī khalqi s-samāwāti…* ada di 2:164 dan 3:190; *la-āyātin li-qawmin yaʿqilūn* ada di 2:164, 13:4, 16:12, 30:24, 30:28; *lā yukhaffafu ʿanhumu l-ʿadhāb* ada di 2:86, 2:162, 3:88; frasa kunci lain hanya di ayatnya sendiri. Konvensi penghitungan pasangan ternormalisasi tetap terbuka — lihat §9.2 butir 3. | DRAF |
| D-531 | Spasi ganda pada Arab Bimas 2:163 (dua spasi sesudah ۚ, sebelum *lā*) — satu-satunya spasi ganda pada rentang ini; perlu cek cetakan. | DRAF |
| D-532 | Bimas mengganti ۖ Tanzil dengan ۚ pada 2:162–163 (ۖ→ۚ; menempel di 2:163) dan ۖ→ۗ lalu ۗ→ۙ pada 2:165 — dicatat sebagai pola, bukan klaim sistematis. | DRAF (catatan) |
| D-533 | Kumulatif: s.d. 2:161 = 2.858 token; rentang ini = 104 token; total s.d. 2:166 = 2.962 token; Juz 2 berjalan = 469 token. | TERKONFIRMASI (aritmetika) |
| D-534 | Saheeh 2:162 dan 2:166 adalah kalimat lanjutan dari ayat sebelumnya (2:162 tanpa subjek; 2:166 dibuka kurung siku, berakhir koma); Saheeh 2:164 memakai sisipan kurung siku ×3, 2:165 ×5 — perbedaan pilihan terjemahan; dicatat, tidak diputuskan. | DRAF |
| D-535 | Hitungan ulang *yā-ayyuhā lladhīna āmanū*: 89 se-Qur'an (terkonfirmasi; di Al-Baqarah 11 tempat). Catatan metode: hitungan ini menghapus hamzah awal "ءامنوا" dalam normalisasi, seperti dossier-dossier lalu. | DRAF (catatan) |
| D-536 | Array `footnotes` payload Bimas pada 2:164 TIDAK teramati bergeser (no. 47 menempel pada record yang sama dengan `translationId` 2:164; sama untuk no. 46/2:160 dan no. 48/2:178) — berbeda dengan temuan dossier 2:157–161 (D-496). Lihat putusan koordinator §9.2 butir 1: klaim D-496 DIPERTANYAKAN. | DRAF (koreksi, menunggu koordinator — diputuskan §9.2) |
| D-537 | ʾ-l-h: *Allāh* (6 kemunculan: 2:164:19, 2:165:7, 11, 16, 26, 29) DRAF warisan; lema *ilāh* (3 kemunculan: 2:163:1, 2, 5) TERVALIDASI lema-spesifik per D-209. Tingkat akar ʾ-l-h tetap DRAF mengikuti konvensi seri (akar dicatat DRAF selama lema *Allāh* DRAF). | DRAF |
| D-538 | n-w-s: *an-nās* (2 kemunculan: 2:164:16, 2:165:2) DRAF warisan. | DRAF |
| D-539 | ṣ-l-w, n-w-r, y-q-n, ʾ-w-l TIDAK muncul; tidak ada putusan baru. D-93/D-109 (ṣ-l-w) tetap terbuka; tim ini TIDAK memutuskan soal keempat akar itu. | DRAF (menunggu manusia) |
| D-540 | Ẓarf: EMPAT saksi baru (27–30); *dūni* bukan saksi; D-48 tidak diubah. Saksi 27 *baʿda* (2:164:27, T, berakar b-ʿ-d → berkonten); saksi 28 *bayna* (2:164:38, LOC, berakar b-y-n → berkonten); saksi 29 *idh* (2:165:21, T, tanpa akar → fungsi); saksi 30 *idh* (2:166:1, T, tanpa akar → fungsi). Saksi bebas berikutnya adalah saksi 31. *dūni* (2:165:6) QAC: N, bukan T/LOC — berkonten biasa, bukan saksi ẓarf (preseden 2:94:11, 2:107:12). Revisi ẓarf D-48 (2:61–65) tetap KONFLIK — tidak diubah, menunggu keputusan manusia. | DRAF (catatan; D-48 menunggu manusia) |
| D-541 | Lokus tanpa kalimat akar: 33/104 (lihat §4.3) — semuanya fungsi tanpa akar, bukan DRAF. | DRAF (catatan) |
| D-542 | Nama diri: 0 token pada rentang ini. Tidak ada lokus PN (proper noun) selain *Allāh* (PN menurut QAC, tetapi dihitung berkonten DRAF mengikuti konvensi seri — bukan nama diri). | DRAF (catatan) |
| D-543 | Akar baru di Al-Baqarah (8, semuanya TERVALIDASI): f-l-k, b-th-th, d-b-b, ṣ-r-f, s-ḥ-b, s-kh-r, ḥ-b-b, s-b-b. **Akar Baqarah kini 274** (266 + 8): **265 TERVALIDASI, 9 DRAF** (a-l-h, n-w-s, y-q-n, ʾ-kh-r, ʾ-w-l, dh-w-y, w-y-l, ʿ-l-n, ṣ-r-ṭ). Verifikasi 0-hit atas seluruh berkas anotasi/dossier 2:1–161, termasuk cek varian ("sahab" lama = *sahabat*, "asbab" lama = *asbāb al-nuzūl*, "yuḥibb" lama = kutipan hadis — bukan saksi token). | TERVALIDASI (8 akar baru) |
| D-544 | Konvensi lema 50 (D-288 tetap terbuka). Lema dihitung 50 dengan konvensi D-320; dua akar menyumbang 2 lema (ʾ-l-h: *ilāh*/*Allāh*; ḥ-b-b: *aḥabba*/*ḥubb*). **Varian hitungan:** bila *ilāh*/*Allāh* digabung, lema menjadi 49; bila *ḥubb* digabung ke *aḥabba*, lema menjadi 49; bila keduanya digabung, lema menjadi 48; bila *ashaddu* dipisah dari *shadīd*, lema menjadi 51. | DRAF (menunggu manusia) |
| D-545 | ṣ-w-b tidak muncul; cakupan DRAF ṣ-w-b tetap menunggu manusia. Pertanyaan D-419 dossier 2:152–156 (lema *ṣayyib* vs seluruh akar ṣ-w-b) tetap terbuka dan TIDAK diputuskan di sini. | DRAF (menunggu manusia) |
| D-546 | Nomor halaman Hamka (2:162 hlm. 362–363; 2:163 dikutip hlm. 363, diuraikan hlm. 363–365; 2:164 dikutip hlm. 363, diuraikan hlm. 365–370; 2:165 dikutip hlm. 370, diuraikan hlm. 371–373; 2:166 dikutip hlm. 371, diuraikan hlm. 373–374) menurut penomoran pada pemindaian archive.org = DRAF; belum disilang-cek ke edisi cetak Pustaka Nasional Singapura 1990. | DRAF |
| D-547 | Nomor halaman Al-Mishbah (AYAT 161-162 hlm. 372–373; AYAT 163 hlm. 373; AYAT 164 hlm. 374–375; AYAT 165 hlm. 375–376; AYAT 166 hlm. 376–377) = DRAF; OCR PDF garbled; belum disilang-cek ke edisi cetak Lentera Hati. | DRAF |
| D-548 | Ringkas 2:162 adalah teks yang SAMA dengan ringkas 2:161 — satu paragraf "empat macam pembalasan" yang diduplikasi pada halaman 2:161 dan 2:162 (md5 identik, verifikasi programatis sesi ini); tahlili 2:162 pun identik dengan tahlili 2:161 (md5 identik). Blok 159–161 kini menjadi blok 159–162. Perlu konfirmasi cetakan Tafsir Ringkas/Wajiz dan tahlili apakah memang demikian; klasifikasi 2:162 mewarisi 2:161 dan harus direvisi bila cetakan membedakan. | DRAF |
| D-549 | Tahlili 2:166 berlabel "(166, 167)" — uraian gabungan dua ayat; teksnya IDENTIK dengan tahlili 2:167 (md5 identik, verifikasi programatis sesi ini; halaman 2:167 diunduh untuk verifikasi). Ringkas 2:166 TIDAK identik dengan ringkas 2:167. Pemisahan materi 166 vs 167 dalam berkas ini editorial tim. | DRAF |
| D-550 | Pola ringkas BERLANJUT PENUH 5/5 TURUNAN DEKAT (SEBAGIAN) — rentang penuh ketiga berturut-turut dalam rantai baru (2:152–156, 2:157–161, 2:162–166); tetap DRAF sampai konfirmasi cetakan Tafsir Ringkas/Wajiz; label atribusi "ringkas Kemenag" sendiri dipertanyakan per F-334 (dossier 2:147–151) dan menunggu konfirmasi cetakan. | DRAF |
| D-551 | Al-Mishbah menggabungkan 161–162 dalam satu kepala uraian; pemisahan materi 162 dalam berkas ini adalah pemisahan editorial tim, bukan pemisahan penulis. AYAT 163, 164, 165, 166 masing-masing berdiri sendiri. | DRAF |
| D-552 | Ringkas 2:163 hanya satu kalimat pada litequran.net dan surahquran.com — belum disilang-cek ke sumber Kemenag lain bahwa uraian ringkas memang sesingkat itu; dicatat apa adanya, BUKAN kosong. | DRAF |
| D-553 | Klaim asbabun nuzul (Jalalayn 2:163 "Gambarkanlah kepadaku tentang Tuhanmu!"; Jalalayn 2:164 "Ketika mereka menuntut buktinya, turunlah ayat") = DRAF per standar §7; keduanya dari sumber sekunder. | DRAF |
| D-554 | Hamka 2:164: "tidak kurang dari 23 kali sebutan kapal" dalam al-Quran dan "bendungan besar … negeri Saba' 1.000 tahun sebelum Nabi Muhammad s.a.w." — angka/tahun belum diverifikasi; dicatat sebagai isi tafsir, bukan fakta tervalidasi. | DRAF |
| D-555 | Hamka 2:164: kutipan buku sarjana Barat (Manusia Tidak Hidup Sendirian; Telah Jelas Allah Di Zaman Ilmu Pengetahuan) beserta nama-nama penulis sebagaimana terbaca pada OCR pemindaian (Prof. Cresson; Dr. Frank Allan; Dr. George Earl David; Dr. Wolter Oscar Lindberg; Dr. George Herbert Blunt; Dr. John Adolf Bohler) — ejaan nama dan atribusi buku belum disilang-cek; dicatat sebagai isi tafsir. | DRAF |
| D-556 | Frasa ringkas 2:166 "baik hubungan nasab, persahabatan, percintaan, maupun pekerjaan" beserta rujukan Abasa 80:34-37 — tidak ditemukan padanannya pada Al-Mishbah 166 maupun tahlili 166 sebagaimana dibaca; sumber rumusan ini belum teridentifikasi. | DRAF |
| D-557 | Frasa ringkas 2:165 "meski telah menyaksikan tanda kebesaran dan kekuasaan Allah yang demikian banyak dan jelas" — tidak ditemukan padanannya pada Al-Mishbah 165 maupun tahlili 165 sebagaimana dibaca; sumber rumusan ini belum teridentifikasi. | DRAF |
| D-558 | Kepatuhan D-328: kepala ayat Al-Mishbah diperiksa langsung pada PDF sesi ini — "AYAT 161-162" mengutip ayat 161 dan 162 dengan benar, "AYAT 163", "AYAT 164", "AYAT 165", "AYAT 166" masing-masing mengutip ayat yang sesuai nomornya; tidak ditemukan pertukaran kepala ayat maupun kutipan ayat pada rentang ini. | DRAF |
| D-559 | Terjemahan 2:162: sisipan "(laknat)" sesudah "di dalamnya" — tafsir di dalam terjemahan; perlu catatan tim teks. | DRAF |
| D-560 | Terjemahan 2:165: sisipan "(pada hari Kiamat)" dan "(niscaya mereka menyesal)" — tafsir di dalam terjemahan; perlu catatan tim teks/tafsir. | DRAF |
| D-561 | **Koreksi daftar 'ain kecil (temuan lintas-dossier, untuk koordinator):** daftar 'ain kecil Bimas di Surah 2 yang dicatat dossier 2:157–161 (21 entri) ternyata **tidak lengkap**; hitungan programatis sesi ini atas Arab display seluruh 286 blok ayat menemukan **40 entri** — tepat 40 rukuk Surah Al-Baqarah — masing-masing di akhir paragraf Arab ayatnya: 7, 20, 29, 39, 46, 59, 61, 71, 82, 86, 96, 103, 112, 121, 129, 141, 147, 152, 163, 167, 176, 182, 188, 196, 210, 216, 221, 228, 231, 235, 242, 248, 253, 257, 260, 266, 273, 281, 283, 286. Daftar lama melewatkan 19 entri (20, 46, 82, 86, 96, 112, 152, 176, 182, 188, 196, 210, 216, 228, 242, 248, 260, 266, 286). Lihat putusan koordinator §9.2 butir 2: daftar 40 entri DITERIMA sebagai acuan. | DRAF (koreksi penomoran — diputuskan §9.2) |
| D-562 | Qiraat dan rasm: seluruh lapisan DRAF (standar §6). | DRAF |

## §8 — Berkas kerja

- `dossier-teks-terjemahan-qs-2-162-166.md` — tim teks & terjemahan (535 baris; 32 butir DRAF sementara D-P01–D-P32).
- `anotasi-al-baqarah-2-162-166.md` — tim anotasi (711 baris; 13 butir DRAF sementara D-P01–D-P13).
- `tafsir-al-baqarah-2-162-166.md` — tim tafsir (1.507 baris; 14 butir DRAF sementara D-P01–D-P14).
- `validasi-al-baqarah-2-162-166.md` — tim validasi (492 baris; 26 butir DRAF sementara D-P01–D-P26).

## §9 — Putusan koordinator

### §9.1 — Rekonsiliasi antar-tim

1. **Token, Arab, kumulatif — SEPAKAT.** Keempat tim: 104 token (9/9/43/31/12); Arab 5/5 byte-identik; 45 syaddah; tatweel 1; kumulatif 2.962; Juz 2 = 469. Koordinator memverifikasi ulang SHA-256 per ayat terhadap berkas Tanzil: **5/5 MATCH** (2:162 `d7b72d45…`, 2:163 `57fcae8c…`, 2:164 `275a812b…`, 2:165 `4df801b6…`, 2:166 `edb11f03…`); syaddah 1/4/17/17/6; tatweel 1 (2:164); dagger alif 11 (1/5/5/0/0). Tidak ada selisih.
2. **D-138 "ketujuh kalinya" — BENAR, tanpa koreksi.** Tim teks dan tim validasi sama-sama menulis "ketujuh kalinya". Rantai verifikasi: 2:142–146 = ketiga kalinya; 2:147–151 = keempat; 2:152–156 = kelima; 2:157–161 = keenam; sesi ini = **ketujuh kalinya**. Kedua tim memakai rantai yang sudah dikoreksi kali ini.
3. **Ukuran byte halaman bersama QAC — dicatat apa adanya.** Tim teks dan validasi: 2:162/2:163 = 35.013 byte; 2:165/2:166 = 46.405 byte; 2:164 = 45.928 byte; 2:161 = 38.402 byte. Tim anotasi: 35.374 byte (MD5 `21243ea6bb0b97a4ae5eddf72e3007f5`), 46.766 byte (MD5 `7da8d6965c76c3f5c129fa2cef6a85ed`), 46.289 byte (MD5 `4e2974b7f46481a33ed518b37afe49f7`), 38.763 byte (MD5 `7d684fbf95dc30fe1ef38d5ac4beca4b`). Fakta byte-identik disepakati ketiga tim; hitungan tautan sepakat (18 / 43 / 43); selisih ukuran konsisten ±361 byte, kemungkinan karena parameter unduhan/sesi yang berbeda. Dossier ini mencatat kedua ukuran (D-507). Fakta identitas tidak terpengaruh. Pola yang sama tercatat pada dossier 2:157–161 (D-446 di sana).
4. **Kode Bayna — dicatat kedua versi.** Tim teks: 404 pada kelima ayat. Tim validasi: beranda HTTP 302, `wordbyword.jsp` 2:162 HTTP 403 ("kode berubah, tetap tidak dapat diakses"). Kedua versi sepakat pada intinya: Bayna tetap tidak dapat dipakai sebagai saksi (D-508).
5. **Dagger alif Tanzil — SEPAKAT 11.** Tim teks (§3.8.3), tim anotasi, dan koordinator (verifikasi programatis): 11 (1+5+5+0+0). Bimas 17 vs Tanzil 11. Tidak ada koreksi.
6. **Waqf — SEPAKAT berbeda 4/5.** Keempat tim: berbeda 4/5, sama penuh 1/5 (2:166). Tidak ada koreksi.
7. **Rantai catatan kaki — SEPAKAT.** Semua tim: no. 47 di 2:164; berikutnya no. 48 di 2:178.
8. **Total akar — SEPAKAT.** Tim anotasi menghitung dari basis 266 yang sudah dikoreksi koordinator pada dossier 2:157–161; 266 + 8 akar baru = **274 (265 TERVALIDASI, 9 DRAF)** (D-543). Kontrol token berkonten 63 T / 8 D dan komposisi 71 + 33 + 0 = 104 terverifikasi. Tidak ada koreksi.
9. **Saksi ẓarf — SEPAKAT.** Saksi 27–30 sesuai penomoran ulang koordinator (22–24 = *shaṭra* ×3 pada 2:147–151; 25 = *maʿa*, 26 = *idhā* pada 2:152–156); saksi bebas berikutnya 31 (D-540).
10. **"Ayat identik kesebelas/keduabelas" — SEPAKAT.** Semua tim: 2:165 dan 2:166 identik dengan `text_uthmani` Quran.com; sepuluh pendahulu dalam seri: 2:128, 2:134, 2:137, 2:141, 2:142, 2:147, 2:148, 2:150, 2:152, 2:158 (D-509).

### §9.2 — Putusan koordinator atas butir terbuka dari tim

1. **D-496 (array `footnotes` Bimas bergeser satu ayat) — DIPERTANYAKAN.** Dua parse per-objek independen sesi ini — tim validasi (§5.2, kunci `number.inSurah`) dan tim teks (§3.5.1) — menunjukkan footnotes sejajar persis dengan tombol display: 2:164 → 47, 2:160 → 46, 2:178 → 48. Klaim geser pada dossier 2:157–161 (D-496) tampaknya artefak regex atas aliran RSC yang terduplikasi, bukan kesalahan data Bimas. **Putusan:** D-496 diturunkan menjadi "dipertanyakan — tidak terkonfirmasi"; tombol display tetap jangkar yang benar; tidak ada perubahan nomor/lokus catatan kaki yang sudah dicatat pada dossier mana pun. Entri D-496 pada dossier 2:157–161 dibaca dengan koreksi ini (koreksi dicatat di sini; dossier yang sudah final tidak diedit retroaktif). (D-536)
2. **Daftar 'ain kecil 21 → 40 entri — DIKOREKSI dan DITERIMA.** Hitungan programatis tim validasi atas Arab display seluruh 286 blok ayat Bimas menemukan **40 entri** — tepat 40 rukuk Surah Al-Baqarah — di akhir paragraf Arab ayat: 7, 20, 29, 39, 46, 59, 61, 71, 82, 86, 96, 103, 112, 121, 129, 141, 147, 152, 163, 167, 176, 182, 188, 196, 210, 216, 221, 228, 231, 235, 242, 248, 253, 257, 260, 266, 273, 281, 283, 286. Daftar ini konsisten dengan batas rukuk yang sudah terverifikasi di seri ini (7, 141, 147, 152, 163, 167). Daftar lama 21 entri melewatkan 19 entri. Total U+08D6 di seluruh laman Bimas Surah 2 = 80 (D-514) terrekonsiliasi: 40 entri berbeda × 2 salinan (blok display + payload). **Daftar 40 entri inilah acuan mulai dossier ini.** (D-561)
3. **2:162 = 3:88 sebagai pasangan identik-utuh ketiga — DICATAT sebagai pasangan ketiga dengan kriteria ternormalisasi; konvensi terbuka.** Fakta: 2:162 ternormalisasi identik dengan 3:88 (mentah berbeda hanya waqf ۖ) — verifikasi programatis tim teks dan tim validasi. Dua pasangan sebelumnya (2:47 = 2:122; 2:134 = 2:141) identik mentah. Koordinator TIDAK mengubah sepihak konvensi seri: pasangan ini dicatat sebagai **"pasangan identik-utuh ketiga (kriteria ternormalisasi)"** dan pertanyaan — apakah pasangan yang hanya identik setelah normalisasi dihitung dalam talian seri — tetap terbuka untuk keputusan manusia/seri. (D-530)
4. **Konvensi lema 50 (D-544) — tetap terbuka (D-288).** Koordinator tidak memutuskan; tim anotasi diminta memakai konvensi yang sama pada rentang berikutnya dan mencatat varian hitungan (48/49/51).
5. **Cakupan DRAF ṣ-w-b (D-545) — tetap menunggu manusia (D-419).** ṣ-w-b tidak muncul pada rentang ini; pertanyaan lema *ṣayyib* vs seluruh akar tetap terbuka.
6. **Pola ringkas (D-550) — tetap DRAF sampai konfirmasi cetakan.** Klasifikasi 5/5 TURUNAN DEKAT (SEBAGIAN) berdiri atas teks sebagaimana dibaca; label atribusi "ringkas Kemenag" dipertanyakan per F-334.
7. **Butir sementara tim validasi yang sudah tertutup sesi ini:** transliterasi sudah diaudit tim teks (D-517–D-521); Saheeh sudah dibaca tim teks (§3.6); tafsir sudah dibaca tim tafsir (§5); anotasi sudah dikerjakan (§4); isi catatan kaki 47 sudah dibaca dari payload Bimas (bacaan litequran tim tafsir tersupersi oleh bacaan payload tim teks).

### §9.3 — Butir lintas-dossier

- **D-48 tetap KONFLIK** (revisi ẓarf 2:61–65) — tidak diubah, menunggu keputusan manusia.
- **D-43** (akar ʾ-w-l untuk *āl*), **D-46** (revisi terjemahan 2:28–2:29 + catatan kaki no. 12), **sengketa 7 vs 40 hari (2:80)**, **ṣ-l-w (D-93/D-109)**, **n-w-r**, **y-q-n**, **ʾ-w-l**, **ṣ-w-b (D-419)**, **konvensi lema (D-288)** — tetap terbuka, menunggu keputusan manusia.
- **D-138 terverifikasi ulang, ketujuh kalinya** (D-511) — peringatan tetap berlaku.
- **D-328: tidak ada pertukaran pada rentang ini** (D-558); peringatan tetap berlaku — tim tafsir wajib memeriksa kepala ayat Al-Mishbah langsung pada PDF/cetakan dan memeriksa kutipan ayatnya, bukan hanya kepala ayatnya.
- **F-334 (dossier 2:147–151, paling consequential): atribusi "ringkas Kemenag" dipertanyakan** — teks ringkas litequran.net verbatim 5/5 sama dengan "Tafsir Al-wajiz" Zuhaili di surahquran.com; perlu konfirmasi cetakan; JANGAN ubah label retroaktif. Label "ringkas Kemenag" pada dossier ini dipertahankan sebagaimana adanya sampai ada konfirmasi cetakan.
- **Dua koreksi lintas-dossier diputuskan sesi ini:** D-496 DIPERTANYAKAN (bukan lagi anomali terkonfirmasi); daftar 'ain kecil Bimas Surah 2 dikoreksi menjadi 40 entri.
- **Tidak ada butir lintas-dossier lain yang tertutup sesi ini.**

### §9.4 — Catatan untuk dossier berikutnya (QS 2:167–171)

- Rukuk 21 = 2:164–167 (berakhir 2:167); rukuk 22 dibuka 2:168; halaman 25 = 2:164–169 (6 ayat); rub' ke-2 hizb 3 (rub 10) berlanjut.
- Catatan kaki Kemenag berikutnya no. 48 ada di 2:178 — di luar rentang 2:167–171; rentang berikut diperkirakan tanpa catatan kaki.
- Konteks tafsir: tahlili 2:166 berlabel "(166, 167)" dan teksnya IDENTIK dengan tahlili 2:167 (sudah diunduh untuk verifikasi sesi ini); ringkas 2:166 TIDAK identik dengan ringkas 2:167 — tim tafsir berikut wajib memperhatikan batas 166/167 dengan cermat. Al-Mishbah Kelompok XI (dibuka 2:163) berlanjut.
- QAC halaman bersama: periksa apakah 2:167 berbagi halaman dengan 2:166 (2:165/2:166 berbagi; 2:164 berdiri sendiri) — hitungan 2:167 wajib diverifikasi lewat `wordmorphology.jsp` langsung + Quran.com bila berbagi halaman.
- Penomoran D-: dossier ini memakai D-505 s.d. D-562 (final); rentang berikutnya (2:167–171) melanjutkan dari D-563.
- Perhatian tim validasi berikutnya: hitung ordinal verifikasi D-138 dari rantai yang benar (sesi ini = ketujuh; berikutnya = kedelapan); hitung total akar Baqarah dari 274 (265 TERVALIDASI, 9 DRAF); saksi ẓarf bebas berikutnya 31; rantai tanpa tatweel PUTUS di 2:164 — jangan klaim rantai baru tanpa menghitung dari 2:165.
- Konteks geometri: rentang ini seluruhnya di dalam seksi C' Farrin 2014 (153–177); rentang berikut juga masih di C'.
