# Dossier An-Nisa' QS 4:76–80

**Rentang:** QS 4:76–80 (5 ayat) · **Tanggal kerja:** 2 Desember 2026 · **Tim dossier:** rentang 4:76–80 (lanjutan Surah 4)
**Berkas sumber:** `hidden_files/tanzil/quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — COCOK) · QAC Leeds (`wordmorphology.jsp`, 134/134 halaman) · Quran.com API v4 · Bayna.co (MATI — 404) · `hamka02.txt` · `mishbah2.txt` + `mishbah2_pdftotext.txt` · surahquran/qurano (equran TIDAK TERSEDIA untuk Surah 4)
**Nomor D rentang ini:** D-6300–D-6369 · **Nomor D berikutnya:** D-6370 · **Saksi ẓarf bebas berikutnya:** 132 (TIGA saksi baru pada rentang ini: saksi 129 = *ʿindi* 4:78:16; saksi 130 = *ʿindika* 4:78:24; saksi 131 = *ʿindi* 4:78:28)

## §1. Pendahuluan

Dossier ini melanjutkan Surah An-Nisa' (QS 4:76–80) setelah dossier 4:71–75 DIKUNCI koordinator (D-6232–D-6299 + §9.1). Keadaan awal yang diwariskan: nomor D berikutnya D-6300; saksi ẓarf bebas berikutnya 129 (saksi 128 = *maʿahum* 4:73:15); Surah 4 s.d. 4:75 = 1.635 token; Juz 5 s.d. 4:75 = 1.033; total lab 11.232 + 29 kata Fatihah; total akar lab 616 (606 TERVALIDASI, 10 DRAF); D-1472 309/309 strong; D-1503 98/773, 97/772; E8 (ujaran malaikat 3:47 tanpa tutup) tetap TERBUKA; Bimas gagal ke-55, lubang 260 ayat (3:16–200 + 4:1–75); Bayna.co MATI (404); D-48 tetap KONFLIK; F-334 = 36 (metode terkunci TIDAK berubah, hasilnya berubah karena terjemahan Mishbah; TIDAK ada hitung ulang rentang lalu); **metode folio Mishbah: kalibrasi form-feed (ff) DIPAKAI sebagai angka kerja (DRAF)** — rantai ff memberi AYAT 71 → 498, tetapi jangkar "503" kini terkonfirmasi IN-TEKS di mishbah2.txt (blok AYAT 71, rel 1477, tepat sebelum running header "Kelompok X ayat 72-73") — seri jangkar 503/504/506/507 vs ff 498/499/501/502; folio 62–65 yang sudah dikonfirmasi (485/485/487/489) BERDIRI dan tidak direvisi (putusan koordinator §9.1 dossier 4:71–75); perumusan celah terjemahan Mishbah DIKUNCI: "TIDAK ADA di mishbah2.txt (tersedia di pdftotext, N kar)"; celah Mishbah 4:154–176 tidak ada di sumber lokal (D-5330); D-1509: *idh* per-lokus tetap fungsi (bukan saksi) mengikuti praktik 2:217–241/2:242–246; ketegangan saksi 29/30 tetap butir manusia.

**Pelajaran dari rentang lalu — diterapkan di sini.** NTOK dihitung sendiri dari Tanzil secara programatis (146 token spasi − 12 tanda waqf mandiri − 0 basmalah = 134), lalu disilang dengan jumlah kata QC v4 per ayat (20/48/36/18/12 kata murni — COCOK 5/5), BARU kemudian fetch QAC `wordmorphology.jsp` per lokus (134/134; lokus 4:78:5 sempat gagal — curl 000, 0 byte — lalu berhasil sesudah 3× ulang, 200, 10.054 byte). Nomor ayat di semua URL skrip fetch diperiksa SEBELUM dijalankan (insiden D-5567; berkas 4:71–75 diverifikasi tidak berubah lewat md5 sebelum/sesudah). Teks Arab ditulis programatis dari berkas Tanzil (SHA-256 per ayat diverifikasi ulang) — tidak ada transkripsi tangan. Semua rasio difflib dihitung kata demi kata dengan `autojunk=False` (D-5960). Normalisasi AQC U+0621→U+0654 hanya per-lokus (D-6039) — tidak pernah global. Perintah verifikasi exit-code-safe (`grep -c ... || true`, `diff ... || true`) dan dinilai dari hitungan/output, bukan exit code.

**Kekhususan rentang ini.** Ayat 76–80 adalah lanjutan blok perang dan kecaman atas sikap munafik: orang beriman berperang di jalan Allah, orang kafir di jalan ṭāghūt; perangilah wali-wali setan, karena tipu daya setan lemah (4:76); orang yang dulu diminta menahan tangan, mendirikan salat dan menunaikan zakat, lalu ketika diwajibkan berperang takut kepada manusia seperti takut kepada Allah atau lebih, dan meminta penangguhan (4:77); kematian pasti mendatangi di mana pun, walau di benteng yang kokoh; kebaikan dan keburukan sama-sama dari sisi Allah (4:78); kebaikan dari Allah, keburukan dari diri sendiri; Rasul diutus kepada manusia dan Allah cukup sebagai saksi (4:79); siapa menaati Rasul ia menaati Allah; siapa berpaling, Rasul tidak diutus sebagai pemelihara atas mereka (4:80). Ayat 4:77 terpanjang (48 token); ayat 4:80 terpendek (12 token). **SATU klaim asbab formal pada rentang ini (§5.8)** — Tahlili 4:80 via Muqatil (munafik menuduh Nabi mendekati syirik) — TAHAN DRAF.

**Kekhususan sumber pada rentang ini.** (1) **BATAS MUSHAF BARU: halaman 91** — ayat 4:80 halaman **91** (batas 90|91 di 4:80); **rukuk BARU 72** (batas 71|72 di 4:77); hizb **9**, rubʿ **36**, juz **5** berlanjut; QC + AQC sepakat 5/5. (2) **Tatweel Tanzil 1×** (4:77 #42 *wal-ākhiratu*) vs QC 13×; QC strict **0/5**, 5/5 setelah strip tatweel. (3) **Prosedur strip AQC: strict 1/5** (hanya 4:76); strip-U+06ED saja 2/5 (76, 80); strip-06ED+06E2 4/5 (76, 78, 79, 80); **4:77 BERGABUNG hanya lewat normalisasi U+0621→U+0654 per-lokus pada kata 42 (*wal-ākhiratu*) + strip** — AQC memakai U+0621 di tempat Tanzil memakai tatweel+U+0654 pada lokus itu, sehingga normalisasi per-lokus dibenarkan (aturan D-5839/D-6039); **ilustrasi baru yang bersih untuk aturan itu: normalisasi satu-arah sisi AQC saja MERUSAK kata 11 (*waātū*), yang kedua sumbernya sudah sepakat pada U+0621** — normalisasi kedua sisi juga memberi True, tetapi menormalisasi kata 11 yang sudah sepakat (bukan aturan per-lokus). (4) **EMPAT akar baru** (b-r-j, d-r-k, f-q-h, sh-y-d); total akar lab menjadi 620. (5) **TIGA saksi ẓarf baru** — saksi 129 = *ʿindi* 4:78:16, saksi 130 = *ʿindika* 4:78:24, saksi 131 = *ʿindi* 4:78:28 (LOC, berakar ʿ-n-d TERVALIDASI; nomor baru per lokus, preseden B2). (6) **D-1509 TIDAK TERPICU** — tidak ada *idh* pada rentang ini; *falammā* 4:77:13 (T), *idhā* 4:77:17 (SUR), *aynamā* 4:78:1 (COND), *walaw* 4:78:5, *famāli* 4:78:30 → fungsi. (7) **F-334 BERUBAH: 36 → 40** — 8-gram bersama Wajiz vs Mishbah = **4** pada 4:79, kali ini di dalam **KOMENTAR** Mishbah (satu larian 11-gram beruntun), bukan terjemahan seperti +1 pada 4:73; metode terkunci TIDAK berubah, hasilnya berubah — butir koordinator (§9). (8) **Folio Mishbah DRAF — konflik berlanjut, tanpa jangkar baru**: rantai ff memberi AYAT 76 → 506, AYAT 78 → 509, AYAT 79 → 512, AYAT 80 → 513; seri jangkar 511/514/517/518; "51x" 0× di mishbah2.txt blok 76–80 dan 0× di pdftotext baris 19565–20110; folio 62–65 BERDIRI, tidak direvisi. (9) **tr77 TIDAK ADA di kedua sumber** — terjemahan 4:77 + pembuka komentar 77 hilang dari mishbah2.txt DAN pdftotext (baris 19565–19689); perumusan dikunci diadaptasi: "TIDAK ADA di mishbah2.txt (TIDAK ADA pula di pdftotext, baris 19565–19689)". (10) **CELAH PRIMER BARU 3.097 kar** — pdftotext baris 19597–19642 (ekor kutipan Ibrahim 14:22 + uraian setan/khannas 114:4 + hadis Bukhari) hilang dari mishbah2.txt; txt melompat dari "Berkatalah setan tatkala perkara" (mentah 1102705) ke running header "Kelompok X ayat 77" (mentah 1102763); "khannas" 0× di mishbah2.txt vs 1× di pdftotext. Kategori sama dengan celah primer blok VIII (3.064 kar) — apakah digabung menjadi 6.161 kar diputuskan koordinator (§9); TIDAK digabung sendiri. (11) **Serah terima tafsir:** Hamka 5 segmen baru (satu per ayat); Mishbah 4 blok (76-77 GABUNGAN, 78, 79, 80); tag "AYAT 77" tidak ada di mishbah2.txt maupun pdftotext (blok gabungan asli); KELOMPOK X berlanjut. (12) **Bimas gagal ke-56** — API tetap 403 (34 byte, md5 identik dengan rentang lalu); ketiga endpoint situs/api-v1 mengembalikan shell 4.999 byte yang sama (md5 identik dengan rentang lalu). (13) **Bayna.co MATI** — 404, 5.418 byte, md5 **BERBEDA** dari rentang lalu (`10e7a6886e095fb70bda48a59f452615` vs `e759e8e491e1e143fe5108e62bd758db`) meski ukuran sama. (14) **R33 4:77 berakhir '."'**; 4:78 berakhir '?"'; 4:76 dan 4:79 berakhir titik; 4:80 berakhir tag `<sup>`; pra-2019 4:77 **tanpa kutip penutup**, 4:78 '?' tanpa kutip penutup. (15) **Derau Hamka = 0** — 2 bentang matn-maju garbled di tengah komentar (1.764 kar di segmen 76: matn 77–79; 1.043 kar di segmen 79: matn 80–82) tidak diukur sebagai derau (preseden 4:27/4:48; DIKONFIRMASI koordinator §9.1 dossier 4:61–65). (16) **Rujukan salah nomor (pola D-5958): 0 kejadian pada rentang ini** — satu-satunya rujukan lintas-surah Hamka, "al-Baqarah ayat 189" (bulan sabit), BENAR. (17) **Tahlili 4:79 pendek (313 kar) vs 4:80 panjang (2.902 kar**, memuat kutipan hadis Arab 292 kar); tidak ada teks duplikat/gabungan di surahquran pada rentang ini. (18) **Mokhtasar 4:80 redaksi "Kami mengutusmu semata-mata untuk mengawasinya dan menjaga amal perbuatannya" tampak bertentangan dengan matn** ("tidak mengutusmu untuk menjadi pemelihara") — dicatat apa adanya (§5.6), butir koordinator.

**Hitungan ayat surah.** Standar mushaf: An-Nisa' **176 ayat** (sudah dicatat di dossier 4:1–5; Hamka menulis "177 ayat" di muqaddimah — dicatat apa adanya, BUKAN putusan lab; pada rentang ini "177 ayat" 0× di wilayah; satu-satunya kemunculan di hamka02.txt ada di norm 925117, muqaddimah).

**Celah sumber yang diketahui.** `mishbah2.txt` BERAKHIR di tengah 4:153 — Mishbah 4:154–176 TIDAK ADA di sumber lokal (D-5330; bukan rentang ini, dicatat ulang untuk kelengkapan).

**Batas mushaf (QC + AQC sepakat 5/5):** 4:76–79 halaman **90**, 4:80 halaman **91** (BARU — batas 90|91 di 4:80); rukuk **71** (4:76), **72** (BARU — batas 71|72 di 4:77); hizb **9**; rubʿ **36**; juz **5**.

Rentang 4:76–80 adalah: ayat 76 menyatakan orang-orang yang beriman, mereka berperang di jalan Allah, dan orang-orang yang kafir berperang di jalan Tagut, maka perangilah kawan-kawan setan itu, (karena) sesungguhnya tipu daya setan itu lemah; ayat 77 menyatakan tidakkah engkau memperhatikan orang-orang yang dikatakan kepada mereka, "Tahanlah tanganmu (dari berperang), laksanakanlah salat dan tunaikanlah zakat!" Ketika mereka diwajibkan berperang, tiba-tiba sebagian mereka (golongan munafik) takut kepada manusia (musuh), seperti takutnya kepada Allah, bahkan lebih takut (dari itu). Mereka berkata, "Ya Tuhan kami, mengapa Engkau wajibkan berperang kepada kami? Mengapa tidak Engkau tunda (kewajiban berperang) kepada kami beberapa waktu lagi?" Katakanlah, "Kesenangan di dunia ini hanya sedikit dan di akhirat itu lebih baik bagi orang-orang yang bertakwa (mendapat pahala turut berperang) dan kamu tidak akan dizalimi sedikit pun"; ayat 78 menyatakan di mana pun kamu berada, kematian akan mendapatkan kamu, kendatipun kamu berada di dalam benteng yang tinggi dan kokoh. Jika mereka memperoleh kebaikan, mereka mengatakan, "Ini dari sisi Allah", dan jika mereka ditimpa suatu keburukan mereka mengatakan, "Ini dari engkau (Muhammad)." Katakanlah, "Semuanya (datang) dari sisi Allah." Maka mengapa orang-orang itu (orang-orang munafik) hampir-hampir tidak memahami pembicaraan (sedikit pun)?; ayat 79 menyatakan kebajikan apa pun yang kamu peroleh, adalah dari sisi Allah, dan keburukan apa pun yang menimpamu, itu dari (kesalahan) dirimu sendiri. Kami mengutusmu (Muhammad) menjadi Rasul kepada (seluruh) manusia. Dan cukuplah Allah yang menjadi saksi; ayat 80 menyatakan barang siapa menaati Rasul (Muhammad), maka sesungguhnya dia telah menaati Allah. Dan barang siapa berpaling (dari ketaatan itu), maka (ketahuilah) Kami tidak mengutusmu (Muhammad) untuk menjadi pemelihara mereka.

---

## §2. Ringkasan eksekutif

- **Token: 20/48/36/18/12 = 134 (dihitung sendiri dari Tanzil; tidak ada angka warisan).** Kumulatif: Surah 4 s.d. 4:80 = **1.769** (1.635 + 134); Juz 5 s.d. 4:80 = **1.167** (1.033 + 134); total lab = **11.366 + 29 kata Fatihah** (11.232 + 134). Ayat terpanjang 4:77 (48 token); terpendek 4:80 (12 token). Kar per ayat 197/438/314/160/104 = 1.213.
- **Akar baru: 4 — b-r-j (*burūjin* 4:78:8), d-r-k (*yud'rikkumu* 4:78:3), f-q-h (*yafqahūna* 4:78:35), sh-y-d (*mushayyadatin* 4:78:9)** (0-hit pola eksak `| akar |` atas 766 berkas `.md` di `hidden_files`). **Total akar lab menjadi 620 (610 TERVALIDASI, 10 DRAF).** BUKAN baru (hitungan hit mushaf pola eksak): ṭ-gh-y (7 hit), ʾ-l-h (909), q-w-l (508), k-w-n (410).
- **Komposisi: 90 berkonten (75 TERVALIDASI + 15 DRAF) + 44 fungsi = 134.** Per ayat: 4:76 — 15 (11 T + 4 D) + 5; 4:77 — 33 (28 T + 5 D) + 15; 4:78 — 23 (21 T + 2 D) + 13; 4:79 — 12 (9 T + 3 D) + 6; 4:80 — 7 (6 T + 1 D) + 5. Lokus DRAF 15: ʾ-l-h ×7 (4:76:6, 4:77:23, 4:78:17, 4:78:29, 4:79:6, 4:79:17, 4:80:6), ʾ-kh-r ×2 (4:77:34 *akhartanā*, 4:77:42 *wal-ākhiratu*), n-w-s ×2 (4:77:21 *l-nāsa*, 4:79:14 *lilnnāsi*), sh-ṭ-n ×2 (4:76:15, 4:76:18), ṣ-l-w ×1 (4:77:10 *l-ṣalata*, lema *aṣ-ṣalāh*), ṭ-gh-y ×1 (4:76:12 *l-ṭāghūti* — DITAHAN, preseden D-1610 untuk *ṭāghūt* 2:256:12/2:257:13; akar sudah dikenal sejak *ṭughyān* 2:15:6, BUKAN baru). **53 akar berbeda, 59 lema** (6 akar berlema ganda: q-t-l → *qitāl*/*qātala*; w-l-y → *tawallā*/*walī*; q-w-m → *aqāma*/*qawm*; kh-sh-y → *khashiya*/*khashyah*; ʾ-kh-r → *akhkara*/*ākhirah*; r-s-l → *arsala*/*rasūl*).
- **Ẓarf: TIGA saksi baru — saksi 129 = *ʿindi* 4:78:16, saksi 130 = *ʿindika* 4:78:24, saksi 131 = *ʿindi* 4:78:28** (LOC, berakar ʿ-n-d TERVALIDASI; nomor baru per lokus, preseden B2). **Saksi ẓarf bebas berikutnya 132.** *idh* tidak ada pada rentang ini — D-1509 TIDAK TERPICU; *falammā* 4:77:13 (T), *idhā* 4:77:17 (SUR), *aynamā* 4:78:1 (COND), *walaw* 4:78:5, *famāli* 4:78:30 → fungsi. Ketegangan saksi 29/30 tetap butir manusia (§9).
- **Batas mushaf: BARU — halaman 91** (batas 90|91 di 4:80); **rukuk BARU 72** (batas 71|72 di 4:77); hizb 9, rubʿ 36, juz 5 berlanjut; QC + AQC sepakat 5/5.
- **Bimas GAGAL ke-56** (API 403, 34 byte, md5 identik dengan rentang lalu; ketiga endpoint situs/api-v1 mengembalikan shell 4.999 byte yang sama, md5 identik dengan rentang lalu). Lubang kini **265 ayat (3:16–200 + 4:1–80)**. Terjemahan 2019 / Latin / catatan kaki / waqf 4:76–80 TIDAK TERSEDIA — tidak diisi dari R33.
- **Bayna.co MATI untuk rentang ini** — `bayna.co/quran/4/76` mengembalikan 404 (5.418 byte, md5 `10e7a6886e095fb70bda48a59f452615`, **BERBEDA** dari md5 rentang lalu `e759e8e491e1e143fe5108e62bd758db` meski ukuran sama); morfologi bersandar pada QAC + Quran.com API v4 saja; tidak ada klaim "Bayna sepakat" yang dapat dibuat.
- **Tafsir: Hamka 5 segmen baru** (proper 28.556 kar — segmen 4:76: 7.577 kar; 4:77: 3.308 kar; 4:78: 6.040 kar; 4:79: 4.104 kar; 4:80: 7.527 kar; derau 0; 2 bentang matn-maju garbled di tengah komentar — 1.764 kar di segmen 76, 1.043 kar di segmen 79 — tidak diukur sebagai derau, preseden 4:27/4:48; DIKONFIRMASI koordinator §9.1 dossier 4:61–65); **Mishbah 4 blok** (proper 20.650 kar, komentar 19.692 kar; KELOMPOK X berlanjut; **tr76 ADA (185 kar)**; **tr77 TIDAK ADA di mishbah2.txt maupun pdftotext**; **tr78 ADA (399 kar)**; **tr79 ADA (216 kar)**; **tr80 ADA (158 kar)**).
- **Asbab: SATU klaim formal pada rentang ini (§5.8)** — Tahlili 4:80 via Muqatil (munafik menuduh Nabi mendekati syirik) — TAHAN DRAF. Konteks lain (Wajiz 4:77 "pada waktu turunnya ayat ini"; Jalalayn 4:77 permintaan berperang di Makkah; Hamka 4:78 riwayat Ibnu Abbas tentang Abdurrahman bin Auf dan Sa'ad bin Abi Waqqas — DITOLAK Hamka mengikuti Rashid Rida) dicatat sebagai konteks, TAHAN DRAF. D-4646 (asbab 3:161) TIDAK DISENTUH.
- **F-334: BERUBAH 36 → 40** (8-gram bersama Wajiz vs Mishbah = **4** pada 4:79 — satu larian 11-gram beruntun "dari kesalahan dirimu sendiri, karena Kami mengutusmu tidak lain hanya menjadi" — di dalam **KOMENTAR** Mishbah blok 79 (rel 1164), bukan terjemahan seperti +1 pada 4:73; 0 pada 4:76/77/78/80; metode sensitif-tanda-baca yang dikunci, blok utuh termasuk terjemahan — metodenya TIDAK berubah, hasilnya berubah; butir koordinator §9). Ringkas vs Wajiz difflib kata autojunk=False 1,0000 / 0,9607 / 0,8870 / 0,9104 / 0,9697; selisih hanya tanda baca/spasi/artefak OCR.
- **D-1472 = 314/314 strong** (309+5; kelima ayat COCOK, verbatim False tiap ayat; Muntakhab +1 "." penutup pada 4:76/77/80, +1 "?" pada 4:78, +3 pada 4:79 — Muntakhab membungkus seluruh teks dengan tanda kutip, Shihab tidak). **Pola Shihab VARIAN LEMAH TIDAK berlanjut sebagai pembeda:** catatan "( 1)" 0× di kedua teks (Shihab dan Muntakhab); rasio Shihab vs R33 1,49–2,75×.
- **E8 tetap TERBUKA** s.d. 4:80 ("malaikat" di Hamka 78 ×2 "Malaikat-Maut", Hamka 80 ×1, Mishbah 78 ×1 — semuanya malaikat maut, BUKAN ujaran 3:47; "Jibril" ×2 di Hamka 80 — beratnya wahyu, bukan ujaran).
- **Rujukan salah nomor (pola D-5958): 0 kejadian** — Hamka "al-Baqarah ayat 189" BENAR (bulan sabit).
- **Celah primer baru 3.097 kar** (pdftotext 19597–19642 hilang dari mishbah2.txt) — butir koordinator §9: digabung ke total celah primer blok VIII (3.064 → 6.161 kar) atau dicatat terpisah?
- **Paralelisme: 179 frasa unik** (75 frasa 2-kata + 104 frasa 3-kata). Tautan terkuat: 4:77 ↔ 2:246 (*falammā kutiba ʿalayhimu l-qitālu*, 2 ayat); 4:77 ↔ 87:17 (*wal-ākhiratu khayrun*, 2 ayat); 4:78 ↔ 18:93 (*lā yakādūna yafqahūna*, 2 ayat); 4:78 ↔ 3:7 (*kullun min ʿindi*, 2 ayat); 4:79 ↔ 4:166/48:28 (*wakafā bil-lahi shahīdan*, 3 ayat); 4:80 ↔ 42:48 (*famā arsalnāka ʿalayhim ḥafīẓan*, 2 ayat); 4:76 ↔ 9:111/73:20 (*yuqātilūna fī sabīli*, 3 ayat). D-1503 TIDAK BERUBAH (98/773 strip-۞, 97/772 keep-۞; kelima ayat grup ukuran 1).


## §3. Teks dan terjemahan

### §3.1 Teks Arab (Tanzil, verbatim programatis)

| Ayat | Token | Kar | SHA-256 (teks ayat, bukan baris penuh) | Teks |
|---|---|---|---|---|
| 4:76 | 20 | 197 | `298f5d6d04b8ebddc4f2fd2dd02db5e575bb4a9ee2f7509e316d69f782342820` | ٱلَّذِينَ ءَامَنُوا۟ يُقَٰتِلُونَ فِى سَبِيلِ ٱللَّهِ ۖ وَٱلَّذِينَ كَفَرُوا۟ يُقَٰتِلُونَ فِى سَبِيلِ ٱلطَّٰغُوتِ فَقَٰتِلُوٓا۟ أَوْلِيَآءَ ٱلشَّيْطَٰنِ ۖ إِنَّ كَيْدَ ٱلشَّيْطَٰنِ كَانَ ضَعِيفًا |
| 4:77 | 48 | 438 | `b1af6935ee24042a414dfe88758515f3baecddc67b2a46041d4720db7a0ab2a5` | أَلَمْ تَرَ إِلَى ٱلَّذِينَ قِيلَ لَهُمْ كُفُّوٓا۟ أَيْدِيَكُمْ وَأَقِيمُوا۟ ٱلصَّلَوٰةَ وَءَاتُوا۟ ٱلزَّكَوٰةَ فَلَمَّا كُتِبَ عَلَيْهِمُ ٱلْقِتَالُ إِذَا فَرِيقٌ مِّنْهُمْ يَخْشَوْنَ ٱلنَّاسَ كَخَشْيَةِ ٱللَّهِ أَوْ أَشَدَّ خَشْيَةً ۚ وَقَالُوا۟ رَبَّنَا لِمَ كَتَبْتَ عَلَيْنَا ٱلْقِتَالَ لَوْلَآ أَخَّرْتَنَآ إِلَىٰٓ أَجَلٍ قَرِيبٍ ۗ قُلْ مَتَٰعُ ٱلدُّنْيَا قَلِيلٌ وَٱلْـَٔاخِرَةُ خَيْرٌ لِّمَنِ ٱتَّقَىٰ وَلَا تُظْلَمُونَ فَتِيلًا |
| 4:78 | 36 | 314 | `bee4473a42f7fb16a06f5c5676ab081ca48436e9c750da4d0bd039a8969103dd` | أَيْنَمَا تَكُونُوا۟ يُدْرِككُّمُ ٱلْمَوْتُ وَلَوْ كُنتُمْ فِى بُرُوجٍ مُّشَيَّدَةٍ ۗ وَإِن تُصِبْهُمْ حَسَنَةٌ يَقُولُوا۟ هَٰذِهِۦ مِنْ عِندِ ٱللَّهِ ۖ وَإِن تُصِبْهُمْ سَيِّئَةٌ يَقُولُوا۟ هَٰذِهِۦ مِنْ عِندِكَ ۚ قُلْ كُلٌّ مِّنْ عِندِ ٱللَّهِ ۖ فَمَالِ هَٰٓؤُلَآءِ ٱلْقَوْمِ لَا يَكَادُونَ يَفْقَهُونَ حَدِيثًا |
| 4:79 | 18 | 160 | `9e6e5f0d7f24eb6b0a723487a4bd4fc9b86021e0897326b7d63ffcc174bba56e` | مَّآ أَصَابَكَ مِنْ حَسَنَةٍ فَمِنَ ٱللَّهِ ۖ وَمَآ أَصَابَكَ مِن سَيِّئَةٍ فَمِن نَّفْسِكَ ۚ وَأَرْسَلْنَٰكَ لِلنَّاسِ رَسُولًا ۚ وَكَفَىٰ بِٱللَّهِ شَهِيدًا |
| 4:80 | 12 | 104 | `2f075614bb465cbfe4f4d6bae8444ff24e5d5505ed8416fd44704b2bec45e5c0` | مَّن يُطِعِ ٱلرَّسُولَ فَقَدْ أَطَاعَ ٱللَّهَ ۖ وَمَن تَوَلَّىٰ فَمَآ أَرْسَلْنَٰكَ عَلَيْهِمْ حَفِيظًا |
| **Total** | **134** | **1.213** | — | — |

**Pemeriksaan naif.** Token spasi: 146; tanda waqf mandiri 12 (ۖ 6, ۚ 4, ۗ 2 — per ayat: 4:76 ۖ×2; 4:77 ۚ×1, ۗ×1; 4:78 ۗ×1, ۖ×2, ۚ×1; 4:79 ۖ×1, ۚ×2; 4:80 ۖ×1); basmalah 0 → 146 − 12 − 0 = **134** ✓. Kumulatif tanda waqf mushaf s.d. 4:80 = **828** (ۛ 4 / ۖ 253 / ۗ 218 / ۚ 308 / ۙ 6 / ۞ 34 / ۘ 5); Surah 4 saja s.d. 4:80 = **122** (ۚ 68 / ۖ 29 / ۗ 20 / ۞ 5).

**Transliterasi SKB 1987** (`translit-4-76-80.py`, 134/134 kata, 0 apostrof tersisa): 4:76 "alladhīna āmanū yuqātilūna fī sabīli llāhi wa-alladhīna kafarū yuqātilūna fī sabīli l-ṭāghūti faqātilū awliyāʾ l-shayṭāni inna kayda l-shayṭāni kāna ḍaʿīfan."; 4:77 "alam tara ilā alladhīna qīla lahum kuffū aydiyakum wa-aqīmū l-ṣalata waātū l-zakata falammā kutiba ʿalayhimu l-qitālu idhā farīqun minhum yakhshawna l-nāsa kakhashyati llāhi aw ashadda khashyatan waqālū rabbanā lima katabta ʿalaynā l-qitāla lawlā akhartanā ilā ajalin qarībin qul matāʿu l-dunyā qalīlun wal-ākhiratu khayrun limani ittaqā walā tuẓlamūna fatīlan."; 4:78 "aynamā takūnū yudrikkumu l-mawtu walaw kuntum fī burūjin mushayyadatin wa-in tuṣibhum ḥasanatun yaqūlū hādhihi min ʿindi llāhi wa-in tuṣibhum sayyiʾatun yaqūlū hādhihi min ʿindika qul kullun min ʿindi llāhi famāli hāulāi l-qawmi lā yakādūna yafqahūna ḥadīthan."; 4:79 "mā aṣābaka min ḥasanatin famina llāhi wamā aṣābaka min sayyiʾatin famin nafsika wa-arsalnāka lilnnāsi rasūlan wakafā billāhi shahīdan."; 4:80 "man yuṭiʿi l-rasūla faqad aṭāʿa llāha waman tawallā famā arsalnāka ʿalayhim ḥafīẓan." Preseden diterapkan: l-lahi→llāhi, l-laha→llāha, bil-lahi→billāhi (preseden 4:6:36); waātū dipertahankan apa adanya (preseden 2:43:3, 2:110:3); awliyāa→awliyāʾ (preseden 2:257:12 *awliyāʾuhumu*); sayyi-atun/sayyi-atin→sayyiʾatun/sayyiʾatin (tanda hubung QAC pada posisi hamzah diganti ʾ, analogi nuʾtīhi 4:74:19); apostrof-sebagai-sukun digugurkan (minhum, tuẓlamūna, l-dunyā, yudrikkumu, tuṣibhum).

### §3.2 Posisi codepoint per kata (nomor lokus QAC)

**4:76.** #1 alladhīna syaddah×1 waslah×1; #2 āmanū U+06DF×1 U+0621×1; #3 yuqātilūna dagger-alif×1; #6 l-lahi syaddah×1 waslah×1; #7 wa-alladhīna syaddah×1 waslah×1; #8 kafarū U+06DF×1; #9 yuqātilūna dagger-alif×1; #12 l-ṭāghūti syaddah×1 dagger-alif×1 waslah×1; #13 faqātilū dagger-alif×1 maddah×1 U+06DF×1; #14 awliyāa maddah×1 sukun×1 U+0621×1; #15 l-shayṭāni syaddah×1 dagger-alif×1 waslah×1 sukun×1; #16 inna syaddah×1; #17 kayda sukun×1; #18 l-shayṭāni syaddah×1 dagger-alif×1 waslah×1 sukun×1; #20 ḍaʿīfan fathatan×1. Subtotal: syaddah 7, waslah 6, U+06DF 3, U+0621 2, dagger-alif 6, maddah 2, sukun 4, fathatan 1.

**4:77.** #1 alam sukun×1; #4 alladhīna syaddah×1 waslah×1; #6 lahum sukun×1; #7 kuffū syaddah×1 maddah×1 U+06DF×1; #8 aydiyakum sukun×2; #9 wa-aqīmū U+06DF×1; #10 l-ṣalata syaddah×1 dagger-alif×1 waslah×1; #11 waātū U+06DF×1 U+0621×1; #12 l-zakata syaddah×1 dagger-alif×1 waslah×1; #13 falammā syaddah×1; #15 ʿalayhimu sukun×1; #16 l-qitālu waslah×1 sukun×1; #18 farīqun dammatan×1; #19 min'hum syaddah×1 sukun×2; #20 yakhshawna sukun×2; #21 l-nāsa syaddah×1 waslah×1; #22 kakhashyati sukun×1; #23 l-lahi syaddah×1 waslah×1; #24 aw sukun×1; #25 ashadda syaddah×1; #26 khashyatan sukun×1 fathatan×1; #27 waqālū U+06DF×1; #28 rabbanā syaddah×1; #30 katabta sukun×1; #31 ʿalaynā sukun×1; #32 l-qitāla waslah×1 sukun×1; #33 lawlā maddah×1 sukun×1; #34 akhartanā syaddah×1 maddah×1 sukun×1; #35 ilā dagger-alif×1 maddah×1; #36 ajalin kasratan×1; #37 qarībin kasratan×1; #38 qul sukun×1; #39 matāʿu dagger-alif×1; #40 l-dun'yā syaddah×1 waslah×1 sukun×1; #41 qalīlun dammatan×1; #42 wal-ākhiratu waslah×1 sukun×1 U+0654×1 tatweel×1; #43 khayrun sukun×1 dammatan×1; #44 limani syaddah×1; #45 ittaqā syaddah×1 dagger-alif×1 waslah×1; #47 tuẓ'lamūna sukun×1; #48 fatīlan fathatan×1. Subtotal: sukun 23, syaddah 14, waslah 10, maddah 4, U+06DF 4, dagger-alif 5, U+0621 1, dammatan 3, fathatan 2, kasratan 2, U+0654 1, tatweel 1.

**4:78.** #1 aynamā sukun×1; #2 takūnū U+06DF×1; #3 yud'rikkumu syaddah×1 sukun×1; #4 l-mawtu waslah×1 sukun×2; #5 walaw sukun×1; #6 kuntum sukun×1; #8 burūjin kasratan×1; #9 mushayyadatin syaddah×2 kasratan×1; #11 tuṣib'hum sukun×2; #12 ḥasanatun dammatan×1; #13 yaqūlū U+06DF×1; #14 hādhihi dagger-alif×1 U+06E6×1; #15 min sukun×1; #17 l-lahi syaddah×1 waslah×1; #19 tuṣib'hum sukun×2; #20 sayyi-atun syaddah×1 dammatan×1; #21 yaqūlū U+06DF×1; #22 hādhihi dagger-alif×1 U+06E6×1; #23 min sukun×1; #25 qul sukun×1; #26 kullun syaddah×1 dammatan×1; #27 min syaddah×1 sukun×1; #29 l-lahi syaddah×1 waslah×1; #31 hāulāi dagger-alif×1 maddah×2 U+0621×1; #32 l-qawmi waslah×1 sukun×2; #35 yafqahūna sukun×1; #36 ḥadīthan fathatan×1. Subtotal: sukun 17, U+06DF 3, syaddah 8, waslah 4, kasratan 2, dammatan 3, dagger-alif 3, U+06E6 2, maddah 2, U+0621 1, fathatan 1.

**4:79.** #1 mā syaddah×1 maddah×1; #3 min sukun×1; #4 ḥasanatin kasratan×1; #6 l-lahi syaddah×1 waslah×1; #7 wamā maddah×1; #10 sayyi-atin syaddah×1 kasratan×1; #12 nafsika syaddah×1 sukun×1; #13 wa-arsalnāka dagger-alif×1 sukun×2; #14 lilnnāsi syaddah×1; #15 rasūlan fathatan×1; #16 wakafā dagger-alif×1; #17 bil-lahi syaddah×1 waslah×1; #18 shahīdan fathatan×1. Subtotal: syaddah 6, maddah 2, sukun 4, kasratan 2, waslah 2, dagger-alif 2, fathatan 2.

**4:80.** #1 man syaddah×1; #3 l-rasūla syaddah×1 waslah×1; #4 faqad sukun×1; #6 l-laha syaddah×1 waslah×1; #8 tawallā syaddah×1 dagger-alif×1; #9 famā maddah×1; #10 arsalnāka dagger-alif×1 sukun×2; #11 ʿalayhim sukun×2; #12 ḥafīẓan fathatan×1. Subtotal: syaddah 4, waslah 2, sukun 5, dagger-alif 2, maddah 1, fathatan 1.

**Total codepoint rentang ini:** syaddah 39, dagger-alif 18, waslah 24, maddah 11, sukun 53, U+06DF 10, fathatan 7, dammatan 6, kasratan 6, U+06E6 2, U+0654 1, tatweel 1, U+0621 4. **Tidak ada codepoint baru vs Surah 2** (diverifikasi skrip parse).

### §3.3 Bimas (Kemenag 2019)

**Bimas GAGAL ke-56** (skrip `fetch-4-76-80-web.py`, 2026-12-02). API 403, badan 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — identik dengan rentang lalu; ketiga endpoint situs/api-v1 mengembalikan shell 4.999 byte yang sama, md5 `1caa43f0912bba57f94bc772dec7c13a` — identik dengan rentang lalu. Lubang terjemahan Kemenag 2019 kini **265 ayat (3:16–200 + 4:1–80)**. Terjemahan 2019 / Latin / catatan kaki / waqf 4:76–80 TIDAK TERSEDIA — tidak diisi dari R33. (Sebelum eksekusi: nomor ayat di URL skrip fetch diperiksa; berkas 4:71–75 diverifikasi tidak berubah lewat md5 sebelum/sesudah.)

### §3.4 Saheeh (Quran.com API v4, translation 20)

Total **1.534 kar** (214/573/373/258/116), `<sup>` 5 (4:76 fn 196124; 4:77 fn 196125; 4:78 fn 196126; 4:79 fn 196128 + 196127 — urutan 196128 mendahului 196127 di dalam teks). 4:76: "Those who believe fight in the cause of Allāh, and those who disbelieve fight in the cause of ṭāghūt.<sup foot_note=196124>1</sup> So fight against the allies of Satan. Indeed, the plot of Satan has ever been weak." 4:77: "Have you not seen those who were told, \"Restrain your hands [from fighting]<sup foot_note=196125>1</sup> and establish prayer and give zakāh\"? But then when battle was ordained for them, at once a party of them feared men as they fear Allāh or with [even] greater fear. They said, \"Our Lord, why have You decreed upon us fighting? If only You had postponed [it for] us for a short time.\" Say, \"The enjoyment of this world is little, and the Hereafter is better for he who fears Allāh. And injustice will not be done to you, [even] as much as a thread [inside a date seed].\"" 4:78: "Wherever you may be, death will overtake you, even if you should be within towers of lofty construction. But if good comes to them, they say, \"This is from Allāh\"; and if evil befalls them, they say,<sup foot_note=196126>1</sup> \"This is from you.\" Say, \"All [things] are from Allāh.\" So what is [the matter] with those people that they can hardly understand any statement?" 4:79: "What comes to you of good is from Allāh, but what comes to you of evil, [O man], is from yourself.<sup foot_note=196128>1</sup> And We have sent you, [O Muḥammad], to the people as a messenger, and sufficient is Allāh as Witness.<sup foot_note=196127>2</sup>" 4:80: "He who obeys the Messenger has obeyed Allāh; but those who turn away - We have not sent you over them as a guardian."

### §3.5 Kemenag R33 vs pra-2019 (AlQuranCloud id.indonesian)

**R33 total 1.825 kar** (199/705/438/241/242), `<sup>` 2 (4:77 fn 135157; 4:80 fn 135158). **Pra-2019 total 1.744 kar** (207/679/452/215/191). R33 vs pra-2019, difflib kata demi kata, teks mentah termasuk `<sup>`, `autojunk=False` — rasio 0,7368 / 0,7191 / 0,6949 / 0,7164 / 0,5818. Selisih dicatat, bukan pembalikan makna (pola D-5560 tidak berulang):

- 4:76 — R33 "Orang-orang yang beriman, mereka berperang" vs pra-2019 "Orang-orang yang beriman berperang"; R33 "Tagut, maka" vs pra-2019 "thaghut, sebab itu"; R33 "setan" ×2 vs pra-2019 "syaitan" ×2; R33 "(karena)" vs pra-2019 "karena"; pra-2019 + "adalah" ("itu adalah lemah"). R33 berakhir titik.
- 4:77 — R33 "engkau memperhatikan" vs pra-2019 "kamu perhatikan"; R33 "mereka,<sup>1</sup>" vs pra-2019 "mereka:"; R33 "laksanakanlah salat" vs pra-2019 "dirikanlah sembahyang"; R33 "Ketika mereka diwajibkan" vs pra-2019 "Setelah diwajibkan kepada mereka"; R33 "sebagian" vs pra-2019 "sebahagian dari"; R33 "takut (dari itu)." vs pra-2019 "sangat dari itu takutnya."; R33 "berkata," vs pra-2019 "berkata:"; R33 "tunda" vs pra-2019 "tangguhkan"; pra-2019 + "sampai kepada"; R33 "Katakanlah," vs pra-2019 "Katakanlah:"; R33 "sedikit" vs pra-2019 "sebentar"; R33 "bagi" vs pra-2019 "untuk"; R33 "bertakwa (mendapat pahala turut berperang)" vs pra-2019 "bertakwa,"; R33 "dizalimi sedikit pun.\"" vs pra-2019 "dianiaya sedikitpun." **Pra-2019 tanpa kutip penutup.** R33 berakhir '."'.
- 4:78 — R33 "Dimanapun" vs pra-2019 "Di mana saja"; pra-2019 + "lagi kokoh,"; R33 "kokoh. Jika" vs pra-2019 "jika"; R33 "mengatakan," ×2 vs pra-2019 "mengatakan:" ×2; pra-2019 + "adalah" ("Ini adalah dari sisi Allah"); R33 "jika" vs pra-2019 "kalau"; R33 "suatu keburukan" vs pra-2019 "sesuatu bencana"; pra-2019 + "(datangnya)"; R33 "engkau (Muhammad).\" Katakanlah," vs pra-2019 "sisi kamu (Muhammad)\". Katakanlah:"; R33 "Allah.\"" vs pra-2019 "Allah\"."; R33 "(orang-orang" vs pra-2019 "(orang"; R33 "(sedikit pun)?\"" vs pra-2019 "sedikitpun?" **Pra-2019 '?' tanpa kutip penutup.** R33 berakhir '?"'.
- 4:79 — R33 "Kebajikan apa pun" vs pra-2019 "Apa saja nikmat"; R33 "peroleh," vs pra-2019 "peroleh"; pra-2019 − "sisi" dan − "keburukan" (R33 "itu dari (kesalahan) dirimu sendiri" vs pra-2019 "maka dari (kesalahan) dirimu sendiri" — R33 "pun" vs pra-2019 "saja bencana"); R33 "(Muhammad)" vs pra-2019 −; R33 "(seluruh)" vs pra-2019 "segenap"; pra-2019 − "yang". R33 berakhir titik.
- 4:80 — R33 "Barang siapa menaati" vs pra-2019 "Barangsiapa yang mentaati"; R33 "(Muhammad), maka" vs pra-2019 "itu,"; R33 "dia" vs pra-2019 "ia"; R33 "menaati" vs pra-2019 "mentaati"; R33 "barang siapa" vs pra-2019 "barangsiapa yang"; R33 − "(ketahuilah)" dan − "(Muhammad)"; R33 "mereka.<sup>1</sup>" vs pra-2019 "bagi mereka." R33 berakhir tag `<sup>`.

### §3.6 Quran.com v4 / AlQuranCloud / Bayna.co / batas mushaf

**Quran.com API v4 `text_uthmani`.** Kata murni 20/48/36/18/12 = 134 — COCOK 5/5 dengan Tanzil. Strict: **0/5**; **5/5 setelah strip tatweel**. Tatweel QC total 13: 4:76 #3 *yuqātilūna*, #9 *yuqātilūna*, #12 *l-ṭāghūti*, #13 *faqātilū*, #15 *l-shayṭāni*, #18 *l-shayṭāni* (×6); 4:77 #39 *matāʿu*, #42 *wal-ākhiratu* (×2); 4:78 #14 *hādhihi*, #22 *hādhihi*, #31 *hāulāi* (×3); 4:79 #13 *wa-arsalnāka* (×1); 4:80 #10 *arsalnāka* (×1) — vs tatweel Tanzil 1 (4:77 #42 ×1).

**AlQuranCloud `quran-uthmani`.** Strict: **1/5** (hanya 4:76). U+06ED total 11 (0/4/4/2/1) vs Tanzil 0; U+06E2 6 (0/2/2/2/0) vs Tanzil 0; U+06E6 2 = Tanzil 2; tatweel AQC 0 vs Tanzil 1; U+0621 AQC 5 vs Tanzil 4; U+0654 AQC 0 vs Tanzil 1; U+06DF AQC 10 = Tanzil 10. **Strip-U+06ED saja: 2/5** (76, 80); strip-06ED+06E2: **4/5** (76, 78, 79, 80). **Normalisasi U+0621→U+0654 per-lokus + strip: 5/5** — 4:77 BERGABUNG: AQC memakai U+0621 pada *wal-ākhiratu* kata 42 di tempat Tanzil memakai tatweel+U+0654; kedua sumber berbeda pada lokus itu, sehingga normalisasi per-lokus dibenarkan (aturan D-5839/D-6039). (Catatan penomoran: skrip AQC menghitung kata spasi termasuk token waqf, sehingga lokus ini tampil sebagai "kata 44" di keluaran skrip = lokus QAC 42.) **Ilustrasi baru aturan itu (D-6312):** normalisasi satu-arah sisi AQC saja pada kata 11 (*waātū*) MERUSAK kecocokan — kedua sumber sudah sepakat pada U+0621 di lokus itu; normalisasi kedua sisi juga memberi True, tetapi menormalisasi kata 11 yang sudah sepakat (bukan aturan per-lokus). Posisi AQC U+06ED: 4:77 ×4 (*farīqun, khashyatan, qalīlun, khayrun* — sesudah tanwin ḍammah/fatḥah), U+06E2 ×2 (*ajalin, qarībin* — sesudah tanwin kasrah); 4:78: 06ED ×4 (*ḥasanatun, sayyiʾatun, kullun, ḥadīthan*), 06E2 ×2 (*burūjin, mushayyadatin*); 4:79: 06ED ×2 (*rasūlan, shahīdan*), 06E2 ×2 (*ḥasanatin, sayyiʾatin*); 4:80: 06ED ×1 (*ḥafīẓan*). 4:80 AQC kata 6 (*l-laha*) identik codepoint dengan Tanzil (tampilan "��" di keluaran parse adalah artefak tampilan). Tidak ada aturan baru yang dibuat.

**Bayna.co MATI untuk rentang ini** — `bayna.co/quran/4/76` mengembalikan 404 (5.418 byte, md5 `10e7a6886e095fb70bda48a59f452615`, **BERBEDA** dari md5 rentang lalu `e759e8e491e1e143fe5108e62bd758db` meski ukuran sama); morfologi bersandar pada QAC + Quran.com API v4 saja; tidak ada klaim "Bayna sepakat" yang dapat dibuat.

**Batas mushaf (QC + AQC sepakat 5/5):** 4:76–79 halaman **90**, 4:80 halaman **91** (BARU — batas 90|91 di 4:80); rukuk **71** (4:76), **72** (BARU — batas 71|72 di 4:77); hizb **9**; rubʿ **36**; juz **5**.


## §4. Morfologi (QAC Leeds)

### §4.1 Tabel 134 lokus (penomoran kata QAC; lema mengikuti bentuk kata yang tertera, preseden D-4419)

| Lokus | Kata | Lema | Akar | Kelas | Status |
|---|---|---|---|---|---|
| 4:76:1 | alladhīna | — |  | REL | fungsi |
| 4:76:2 | āmanū | āmana | ʾ-m-n | V | TERVALIDASI |
| 4:76:3 | yuqātilūna | qātala | q-t-l | V | TERVALIDASI |
| 4:76:4 | fī | — |  | P | fungsi |
| 4:76:5 | sabīli | sabīl | s-b-l | N | TERVALIDASI |
| 4:76:6 | l-lahi | Allāh | ʾ-l-h | PN | DRAF |
| 4:76:7 | wa-alladhīna | — |  | CONJ | fungsi |
| 4:76:8 | kafarū | kafara | k-f-r | V | TERVALIDASI |
| 4:76:9 | yuqātilūna | qātala | q-t-l | V | TERVALIDASI |
| 4:76:10 | fī | — |  | P | fungsi |
| 4:76:11 | sabīli | sabīl | s-b-l | N | TERVALIDASI |
| 4:76:12 | l-ṭāghūti | ṭāghūt | ṭ-gh-y | N | DRAF |
| 4:76:13 | faqātilū | qātala | q-t-l | REM | TERVALIDASI |
| 4:76:14 | awliyāa | walī | w-l-y | N | TERVALIDASI |
| 4:76:15 | l-shayṭāni | shayṭān | sh-ṭ-n | PN | DRAF |
| 4:76:16 | inna | — |  | ACC | fungsi |
| 4:76:17 | kayda | kayd | k-y-d | N | TERVALIDASI |
| 4:76:18 | l-shayṭāni | shayṭān | sh-ṭ-n | PN | DRAF |
| 4:76:19 | kāna | kāna | k-w-n | V | TERVALIDASI |
| 4:76:20 | ḍaʿīfan | ḍaʿīf | ḍ-ʿ-f | N | TERVALIDASI |
| 4:77:1 | alam | — |  | INTG | fungsi |
| 4:77:2 | tara | raʾā | r-ʾ-y | V | TERVALIDASI |
| 4:77:3 | ilā | — |  | P | fungsi |
| 4:77:4 | alladhīna | — |  | REL | fungsi |
| 4:77:5 | qīla | qāla | q-w-l | V | TERVALIDASI |
| 4:77:6 | lahum | — |  | P | fungsi |
| 4:77:7 | kuffū | kaffa | k-f-f | V | TERVALIDASI |
| 4:77:8 | aydiyakum | yad | y-d-y | N | TERVALIDASI |
| 4:77:9 | wa-aqīmū | aqāma | q-w-m | CONJ | TERVALIDASI |
| 4:77:10 | l-ṣalata | ṣalāh | ṣ-l-w | N | DRAF |
| 4:77:11 | waātū | ātā | ʾ-t-y | CONJ | TERVALIDASI |
| 4:77:12 | l-zakata | zakāh | z-k-w | N | TERVALIDASI |
| 4:77:13 | falammā | — |  | REM | fungsi |
| 4:77:14 | kutiba | kataba | k-t-b | V | TERVALIDASI |
| 4:77:15 | ʿalayhimu | — |  | P | fungsi |
| 4:77:16 | l-qitālu | qitāl | q-t-l | N | TERVALIDASI |
| 4:77:17 | idhā | — |  | SUR | fungsi |
| 4:77:18 | farīqun | farīq | f-r-q | N | TERVALIDASI |
| 4:77:19 | min'hum | — |  | P | fungsi |
| 4:77:20 | yakhshawna | khashiya | kh-sh-y | V | TERVALIDASI |
| 4:77:21 | l-nāsa | nās | n-w-s | N | DRAF |
| 4:77:22 | kakhashyati | khashyah | kh-sh-y | P | TERVALIDASI |
| 4:77:23 | l-lahi | Allāh | ʾ-l-h | PN | DRAF |
| 4:77:24 | aw | — |  | CONJ | fungsi |
| 4:77:25 | ashadda | ashadd | sh-d-d | N | TERVALIDASI |
| 4:77:26 | khashyatan | khashyah | kh-sh-y | N | TERVALIDASI |
| 4:77:27 | waqālū | qāla | q-w-l | REM | TERVALIDASI |
| 4:77:28 | rabbanā | rabb | r-b-b | N | TERVALIDASI |
| 4:77:29 | lima | — |  | P | fungsi |
| 4:77:30 | katabta | kataba | k-t-b | V | TERVALIDASI |
| 4:77:31 | ʿalaynā | — |  | P | fungsi |
| 4:77:32 | l-qitāla | qitāl | q-t-l | N | TERVALIDASI |
| 4:77:33 | lawlā | — |  | EXH | fungsi |
| 4:77:34 | akhartanā | akhkara | ʾ-kh-r | V | DRAF |
| 4:77:35 | ilā | — |  | P | fungsi |
| 4:77:36 | ajalin | ajal | ʾ-j-l | N | TERVALIDASI |
| 4:77:37 | qarībin | qarīb | q-r-b | ADJ | TERVALIDASI |
| 4:77:38 | qul | qāla | q-w-l | V | TERVALIDASI |
| 4:77:39 | matāʿu | matāʿ | m-t-ʿ | N | TERVALIDASI |
| 4:77:40 | l-dun'yā | dunyā | d-n-w | N | TERVALIDASI |
| 4:77:41 | qalīlun | qalīl | q-l-l | N | TERVALIDASI |
| 4:77:42 | wal-ākhiratu | ākhirah | ʾ-kh-r | CONJ | DRAF |
| 4:77:43 | khayrun | khayr | kh-y-r | N | TERVALIDASI |
| 4:77:44 | limani | — |  | P | fungsi |
| 4:77:45 | ittaqā | ittaqā | w-q-y | V | TERVALIDASI |
| 4:77:46 | walā | — |  | REM | fungsi |
| 4:77:47 | tuẓ'lamūna | ẓalama | ẓ-l-m | V | TERVALIDASI |
| 4:77:48 | fatīlan | fatīl | f-t-l | N | TERVALIDASI |
| 4:78:1 | aynamā | — |  | COND | fungsi |
| 4:78:2 | takūnū | kāna | k-w-n | V | TERVALIDASI |
| 4:78:3 | yud'rikkumu | adraka | d-r-k | V | TERVALIDASI |
| 4:78:4 | l-mawtu | mawt | m-w-t | N | TERVALIDASI |
| 4:78:5 | walaw | — |  | CONJ | fungsi |
| 4:78:6 | kuntum | kāna | k-w-n | V | TERVALIDASI |
| 4:78:7 | fī | — |  | P | fungsi |
| 4:78:8 | burūjin | burj | b-r-j | N | TERVALIDASI |
| 4:78:9 | mushayyadatin | mushayyad | sh-y-d | N | TERVALIDASI |
| 4:78:10 | wa-in | — |  | REM | fungsi |
| 4:78:11 | tuṣib'hum | aṣāba | ṣ-w-b | V | TERVALIDASI |
| 4:78:12 | ḥasanatun | ḥasanah | ḥ-s-n | N | TERVALIDASI |
| 4:78:13 | yaqūlū | qāla | q-w-l | V | TERVALIDASI |
| 4:78:14 | hādhihi | — |  | DEM | fungsi |
| 4:78:15 | min | — |  | P | fungsi |
| 4:78:16 | ʿindi | ʿinda | ʿ-n-d | N | TERVALIDASI |
| 4:78:17 | l-lahi | Allāh | ʾ-l-h | PN | DRAF |
| 4:78:18 | wa-in | — |  | CONJ | fungsi |
| 4:78:19 | tuṣib'hum | aṣāba | ṣ-w-b | V | TERVALIDASI |
| 4:78:20 | sayyi-atun | sayyiʾah | s-w-ʾ | N | TERVALIDASI |
| 4:78:21 | yaqūlū | qāla | q-w-l | V | TERVALIDASI |
| 4:78:22 | hādhihi | — |  | DEM | fungsi |
| 4:78:23 | min | — |  | P | fungsi |
| 4:78:24 | ʿindika | ʿinda | ʿ-n-d | N | TERVALIDASI |
| 4:78:25 | qul | qāla | q-w-l | V | TERVALIDASI |
| 4:78:26 | kullun | kull | k-l-l | N | TERVALIDASI |
| 4:78:27 | min | — |  | P | fungsi |
| 4:78:28 | ʿindi | ʿinda | ʿ-n-d | N | TERVALIDASI |
| 4:78:29 | l-lahi | Allāh | ʾ-l-h | PN | DRAF |
| 4:78:30 | famāli | — |  | REM | fungsi |
| 4:78:31 | hāulāi | — |  | DEM | fungsi |
| 4:78:32 | l-qawmi | qawm | q-w-m | N | TERVALIDASI |
| 4:78:33 | lā | — |  | NEG | fungsi |
| 4:78:34 | yakādūna | kāda | k-w-d | V | TERVALIDASI |
| 4:78:35 | yafqahūna | faqaha | f-q-h | V | TERVALIDASI |
| 4:78:36 | ḥadīthan | ḥadīth | ḥ-d-th | N | TERVALIDASI |
| 4:79:1 | mā | — |  | COND | fungsi |
| 4:79:2 | aṣābaka | aṣāba | ṣ-w-b | V | TERVALIDASI |
| 4:79:3 | min | — |  | P | fungsi |
| 4:79:4 | ḥasanatin | ḥasanah | ḥ-s-n | N | TERVALIDASI |
| 4:79:5 | famina | — |  | RSLT | fungsi |
| 4:79:6 | l-lahi | Allāh | ʾ-l-h | PN | DRAF |
| 4:79:7 | wamā | — |  | CONJ | fungsi |
| 4:79:8 | aṣābaka | aṣāba | ṣ-w-b | V | TERVALIDASI |
| 4:79:9 | min | — |  | P | fungsi |
| 4:79:10 | sayyi-atin | sayyiʾah | s-w-ʾ | N | TERVALIDASI |
| 4:79:11 | famin | — |  | RSLT | fungsi |
| 4:79:12 | nafsika | nafs | n-f-s | N | TERVALIDASI |
| 4:79:13 | wa-arsalnāka | arsala | r-s-l | REM | TERVALIDASI |
| 4:79:14 | lilnnāsi | nās | n-w-s | P | DRAF |
| 4:79:15 | rasūlan | rasūl | r-s-l | N | TERVALIDASI |
| 4:79:16 | wakafā | kafā | k-f-y | REM | TERVALIDASI |
| 4:79:17 | bil-lahi | Allāh | ʾ-l-h | P | DRAF |
| 4:79:18 | shahīdan | shahīd | sh-h-d | N | TERVALIDASI |
| 4:80:1 | man | — |  | COND | fungsi |
| 4:80:2 | yuṭiʿi | aṭāʿa | ṭ-w-ʿ | V | TERVALIDASI |
| 4:80:3 | l-rasūla | rasūl | r-s-l | N | TERVALIDASI |
| 4:80:4 | faqad | — |  | RSLT | fungsi |
| 4:80:5 | aṭāʿa | aṭāʿa | ṭ-w-ʿ | V | TERVALIDASI |
| 4:80:6 | l-laha | Allāh | ʾ-l-h | PN | DRAF |
| 4:80:7 | waman | — |  | CONJ | fungsi |
| 4:80:8 | tawallā | tawallā | w-l-y | V | TERVALIDASI |
| 4:80:9 | famā | — |  | RSLT | fungsi |
| 4:80:10 | arsalnāka | arsala | r-s-l | V | TERVALIDASI |
| 4:80:11 | ʿalayhim | — |  | P | fungsi |
| 4:80:12 | ḥafīẓan | ḥafīẓ | ḥ-f-ẓ | N | TERVALIDASI |

### §4.2 Komposisi

**90 berkonten (75 TERVALIDASI + 15 DRAF) + 44 fungsi = 134. 0 mismatch fungsi-vs-akar.** Per ayat: 4:76 — 15 (11 T + 4 D) + 5; 4:77 — 33 (28 T + 5 D) + 15; 4:78 — 23 (21 T + 2 D) + 13; 4:79 — 12 (9 T + 3 D) + 6; 4:80 — 7 (6 T + 1 D) + 5. Lokus DRAF 15: ʾ-l-h ×7 (4:76:6 *l-lahi* PN; 4:77:23 *l-lahi* PN; 4:78:17 *l-lahi* PN; 4:78:29 *l-lahi* PN; 4:79:6 *l-lahi* PN; 4:79:17 *bil-lahi* P; 4:80:6 *l-laha* PN, pola D-5332), ʾ-kh-r ×2 (4:77:34 *akhartanā* V; 4:77:42 *wal-ākhiratu* CONJ, §11 A4), n-w-s ×2 (4:77:21 *l-nāsa* N; 4:79:14 *lilnnāsi* P), sh-ṭ-n ×2 (4:76:15 *l-shayṭāni* N; 4:76:18 *l-shayṭāni* N), ṣ-l-w ×1 (4:77:10 *l-ṣalata* N, lema *aṣ-ṣalāh*), ṭ-gh-y ×1 (4:76:12 *l-ṭāghūti* N — DITAHAN, preseden D-1610). Kelas berkonten: N 40, V 31, PN 8, REM 4, CONJ 3, P 3, ADJ 1. Kelas fungsi: P 17, CONJ 6, REM 4, RSLT 4, COND 3, DEM 3, REL 2, ACC 1, INTG 1, SUR 1, EXH 1, NEG 1.

### §4.3 Akar baru (4)

**b-r-j — *burūjin* 4:78:8, lema *burj*, N, TERVALIDASI.** Verifikasi 0-hit pola eksak `| b-r-j |` atas 766 berkas `.md` di `hidden_files`. Kemunculan pertama b-r-j di urutan mushaf adalah 4:78:8.

**d-r-k — *yud'rikkumu* 4:78:3, lema *adraka*, V, TERVALIDASI.** Verifikasi 0-hit pola eksak `| d-r-k |` atas 766 berkas `.md` di `hidden_files`. Kemunculan pertama d-r-k di urutan mushaf adalah 4:78:3.

**f-q-h — *yafqahūna* 4:78:35, lema *faqaha*, V, TERVALIDASI.** Verifikasi 0-hit pola eksak `| f-q-h |` atas 766 berkas `.md` di `hidden_files`. Kemunculan pertama f-q-h di urutan mushaf adalah 4:78:35.

**sh-y-d — *mushayyadatin* 4:78:9, lema *mushayyad*, ADJ, TERVALIDASI.** Verifikasi 0-hit pola eksak `| sh-y-d |` atas 766 berkas `.md` di `hidden_files`. Kemunculan pertama sh-y-d di urutan mushaf adalah 4:78:9. **Total akar lab menjadi 620 (610 TERVALIDASI, 10 DRAF)** — 616 + 4 baru (b-r-j, d-r-k, f-q-h, sh-y-d, keempatnya TERVALIDASI).

### §4.4 Daftar akar (53 akar berbeda; hitungan lokus rentang ini)

| Akar | Lema | N | Akar | Lema | N |
|---|---|---|---|---|---|
| b-r-j | burj | 1 | q-w-l | qāla | 6 |
| d-n-w | dunyā | 1 | q-w-m | aqāma / qawm | 2 |
| d-r-k | adraka | 1 | r-b-b | rabb | 1 |
| f-q-h | faqaha | 1 | r-s-l | arsala / rasūl | 4 |
| f-r-q | farīq | 1 | r-ʾ-y | raʾā | 1 |
| f-t-l | fatīl | 1 | s-b-l | sabīl | 2 |
| k-f-f | kaffa | 1 | s-w-ʾ | sayyiʾah | 2 |
| k-f-r | kafara | 1 | sh-d-d | ashadd | 1 |
| k-f-y | kafā | 1 | sh-h-d | shahīd | 1 |
| k-l-l | kull | 1 | sh-y-d | mushayyad | 1 |
| k-t-b | kataba | 2 | sh-ṭ-n | shayṭān | 2 |
| k-w-d | kāda | 1 | w-l-y | tawallā / walī | 2 |
| k-w-n | kāna | 3 | w-q-y | ittaqā | 1 |
| k-y-d | kayd | 1 | y-d-y | yad | 1 |
| kh-sh-y | khashiya / khashyah | 3 | z-k-w | zakāh | 1 |
| kh-y-r | khayr | 1 | ʾ-j-l | ajal | 1 |
| m-t-ʿ | matāʿ | 1 | ʾ-kh-r | akhkara / ākhirah | 2 |
| m-w-t | mawt | 1 | ʾ-l-h | Allāh | 7 |
| n-f-s | nafs | 1 | ʾ-m-n | āmana | 1 |
| n-w-s | nās | 2 | ʾ-t-y | ātā | 1 |
| q-l-l | qalīl | 1 | ʿ-n-d | ʿinda | 3 |
| q-r-b | qarīb | 1 | ḍ-ʿ-f | ḍaʿīf | 1 |
| q-t-l | qitāl / qātala | 5 | ḥ-d-th | ḥadīth | 1 |
| ḥ-f-ẓ | ḥafīẓ | 1 | ḥ-s-n | ḥasanah | 2 |
| ṣ-l-w | ṣalāh | 1 | ṣ-w-b | aṣāba | 4 |
| ṭ-gh-y | ṭāghūt | 1 | ṭ-w-ʿ | aṭāʿa | 2 |
| ẓ-l-m | ẓalama | 1 | | | |

**53 akar, 59 lema; 6 akar berlema ganda** (q-t-l → *qitāl* 4:77:16/31, *qātala* 4:76:3/9/13; w-l-y → *tawallā* 4:80:8, *walī* 4:76:14; q-w-m → *aqāma* 4:77:9, *qawm* 4:78:31; kh-sh-y → *khashiya* 4:77:20, *khashyah* 4:77:22/26; ʾ-kh-r → *akhkara* 4:77:34, *ākhirah* 4:77:42; r-s-l → *arsala* 4:79:13, 4:80:10, *rasūl* 4:79:15, 4:80:3). BUKAN baru (hitungan hit mushaf pola eksak): ṭ-gh-y (7 hit, termasuk dossier-an-nisa-4-51-55.md ×4 dan 4-56-60 ×2), ʾ-l-h (909), q-w-l (508), k-w-n (410).

### §4.5 Ẓarf — TIGA saksi baru (saksi 129 = *ʿindi* 4:78:16; saksi 130 = *ʿindika* 4:78:24; saksi 131 = *ʿindi* 4:78:28; saksi bebas berikutnya 132)

- **Saksi 129 = *ʿindi* 4:78:16** (LOC, berakar ʿ-n-d TERVALIDASI; preseden B2 per-lokus: saksi 75 = *ʿindahu* 3:14:22, saksi 76 = *ʿinda* 3:15:8 — akar ʿ-n-d TERVALIDASI, dossier-ali-imran-3-11-15.md).
- **Saksi 130 = *ʿindika* 4:78:24** (LOC, berakar ʿ-n-d TERVALIDASI; lokus kedua bentuk yang sama, nomor baru per lokus — preseden B2).
- **Saksi 131 = *ʿindi* 4:78:28** (LOC, berakar ʿ-n-d TERVALIDASI; lokus ketiga bentuk yang sama, nomor baru per lokus). **Saksi ẓarf bebas berikutnya 132.**
- *idh* tidak ada pada rentang ini — D-1509 TIDAK TERPICU; ketegangan saksi 29/30 tetap butir manusia (§9).
- *falammā* 4:77:13 (T; preseden B4 *kullamā*), *idhā* 4:77:17 (SUR), *aynamā* 4:78:1 (COND), *walaw* 4:78:5, *famāli* 4:78:30 → fungsi, tanpa akar.
- Tidak ada mismatch fungsi-vs-akar pada rentang ini.

### §4.6 Catatan lema

Kelas = kelas segmen pertama per tokenline QAC (preseden 3:196–200). Lokus yang patut dicatat: (76,12) *l-ṭāghūti* N, lema *ṭāghūt*, DRAF (preseden D-1610); (76,14) *awliyāa* N, lema *walī* (bentuk jamak → lema tunggal); (77,8) *aydiyakum* N, lema *yad* (preseden 4:62:7; preseden 4:43:43 *aydī* tidak konsisten — dicatat); (77,10) *l-ṣalata* N, lema *aṣ-ṣalāh*, DRAF (§11); (77,25) *ashadda* ADJ, lema *ashadd* (preseden 4:66:26); (77,34) *akhartanā* V, lema *akhkara* (bentuk II perfektum, HEAD QAC terverifikasi); (77,42) *wal-ākhiratu* CONJ, lema *ākhirah*, DRAF (§11 A4); (78,8) *burūjin* N, lema *burj* (jamak → lema tunggal); (78,9) *mushayyadatin* ADJ, lema *mushayyad*; (78,16/24/28) *ʿindi*/*ʿindika* LOC, lema *ʿinda* (preseden dossier 3:11–15 §4.4); (78,35) *yafqahūna* V, lema *faqaha*; (79,13) *wa-arsalnāka* V, lema *arsala*; (79,17) *bil-lahi* P, lema *Allāh*, DRAF (seperti *bil-ākhirati* 4:74:9); (80,3) *l-rasūla* N, lema *rasūl*; (80,8) *tawallā* V, lema *tawallā*. Lema tanpa preseden langsung di lab mengikuti bentuk kata yang tertera (preseden D-4419). *ʿindi*/*ʿindika* dicatat sebagai berkonten di §4.1 (berakar ʿ-n-d); status saksi dicatat di §4.5.

### §4.7 Verifikasi

- NTOK dihitung sendiri dari Tanzil (146 spasi − 12 waqf − 0 basmalah = 134), lalu disilang QC v4 kata murni 20/48/36/18/12 — COCOK 5/5 — BARU fetch QAC (134/134; lokus 4:78:5 sempat gagal — curl 000, 0 byte — lalu berhasil sesudah 3× ulang).
- Komposisi 90 + 44 = 134; per-ayat 20/48/36/18/12 cocok dengan §3.1; 53 akar + 59 lema; 0 mismatch fungsi-vs-akar.
- Akar baru b-r-j, d-r-k, f-q-h, sh-y-d: 0-hit pola eksak `| akar |` atas 766 berkas `.md` di `hidden_files` (dihitung ulang skrip).
- Saksi baru 129/130/131: *ʿindi* 4:78:16, *ʿindika* 4:78:24, *ʿindi* 4:78:28, LOC berakar ʿ-n-d; preseden B2 (saksi 75/76) diverifikasi dari dossier 3:11–15.
- D-1503 TIDAK BERUBAH: 98/773 strip-۞, 97/772 keep-۞; kelima ayat grup ukuran 1 (§8).


## §5. Tafsir

### §5.1 Hamka (Tafsir Al-Azhar) — 5 segmen, proper 28.556 kar

**Segmen 76** (norm 1608638–1616311, 7.673 kar; header 0; ekor 96 kar — matn ayat 77 pembuka ("Tidakkah engkau lihat… 'Tahanlah tangan kamu.'"); **proper 7.577 kar**). Halaman ≈1311–1314 (DRAF; penanda "1312 Tafsir Al-Azhar (Juzu' 5)" rel 2006, "1313" rel 5928, "1314 Tafsir Al-Azhar (Juzu' 5)" rel 6298; header "(Ayat 76) 1311" ada di segmen 74–75). **Matn-maju 77–79 rel 4650–6414 (1.764 kar)** di tengah komentar — terjemahan R33 ayat 77–79 yang dimajukan, sebagian besar bersih, dengan bentang garbled: patch awal rel ~4677–4800, bentang 400 kar rel 5928–6328 (penanda halaman "1313" … "1314 Tafsir Al-Azhar (Juzu' 5)"), "se- CN da bagai Penyaksi" (rel 6389), serpih "| A" (rel 6359); fragmen header "Surat An-Nisa' (Ayat 77)" tanpa nomor halaman duduk di dalam matn-maju (bukan header terhitung). Bentang garbled ini **tidak diukur sebagai derau** (preseden 4:27/4:48; DIKONFIRMASI koordinator §9.1 dossier 4:61–65).

Ringkasan: *Ṭāghūt* dari *ṭughyān* — tirani, ambisi, gila kuasa, mengambil hak-hak Allah; perang orang beriman lawan perang setan; tipu daya setan lemah; kebenaran lawan kebatilan; perang mana yang terhitung jihad *fi-sabilillah* (Imam Bonjol, Diponegoro, Tengku Tjhik Di Tiro ya; perang Utsmani–Safawi, penaklukan Utsmani atas negeri-negeri Muslim, "Sabilillah" Turki era Perang Dunia I tidak); peringatan terhadap penguasa *ṭāghiyah* yang memakai fatwa ulama.

**Segmen 77** (norm 1616330–1619783, 3.453 kar; header 32 kar "(Ayat 77-78) 1315" (rel 1347); ekor 113 kar — matn ayat 78 pembuka; **proper 3.308 kar**). Halaman ≈1315 (DRAF). Catatan: header "(Ayat 77-78) 1315" duduk DI DALAM segmen 77, bukan 76 — judul cetak merentang 77–78 sementara tag OCR memisahnya; segmen lab mengikuti tag.

Ringkasan: "Tahanlah tangan" = hentikan perang antarsuku; dirikan salat dan tunaikan zakat; takut kepada manusia lebih besar daripada takut kepada Allah sebagai tanda iman lemah; keinginan berleha-leha padahal Quraisy, Yahudi, Romawi, Persia masih mengancam; harta dunia sedikit; mati syahid lawan kemenangan.

**Segmen 78** (norm 1619802–1626031, 6.229 kar; header 32 kar "(Ayat 78-79) 1317"; ekor 157 kar — matn ayat 79 pembuka; **proper 6.040 kar**). Halaman ≈1316–1317 (DRAF; penanda "1316 Tafsir Al-Azhar (Juzu' 5)" rel 791).

Ringkasan: Kematian pasti walau di puri yang teguh; kastil-kastil Eropa abad pertengahan; Malaikat-Maut; penyair Mesir Mustafa Sadiq al-Rafi'i; kisah Ibn Jarir/Ibn Abi Hatim via Mujahid tentang perempuan dan laba-laba (*ʿankabūt*); munafikun + Yahudi Madinah menyalahkan Muhammad atas kekalahan Uhud dan kesulitan Madinah; baik dan buruk sama-sama dari Allah.

**Segmen 79** (norm 1626050–1630266, 4.216 kar; header 29 kar "(Ayat 80) 1319"; ekor 83 kar — matn ayat 80 pembuka; **proper 4.104 kar**). Halaman ≈1318–1319 (DRAF; penanda "1318 Tafsir Al-Azhar (Juzu' 5)" rel 575). **Matn-maju 80–82 rel 2420–3463 (1.043 kar)** di tengah komentar, banyak garbled; header "(Ayat 80) 1319" duduk DI DALAM matn-maju (rel 2958) — preseden D-5921. Bentang garbled ini **tidak diukur sebagai derau**.

Ringkasan: "Engkau" ditujukan kepada Rasul tetapi berlaku bagi setiap mukallaf; semua kebaikan dari Allah, keburukan dari diri sendiri (kegagalan, kebodohan, tidak bersyukur); Rasul mengajarkan jalan; Allah cukup sebagai saksi bahwa ia menyampaikan amanah.

**Segmen 80** (norm 1630285–1637984, 7.699 kar; header 32 kar "(Ayat 80-82) 1321"; ekor 140 kar — matn ayat 81 pembuka; **proper 7.527 kar**). Halaman ≈1320–1322 (DRAF; penanda "1320 Tafsir Al-Azhar (Juzu'5)" rel 425, "1322 Tafsir Al-Azhar (Juzu'5)" rel 6646).

Ringkasan: Taat kepada Rasul = taat kepada Allah (bukan syirik; analogi sufi "barangsiapa mengenal dirinya mengenal Tuhannya"); beratnya wahyu atas Nabi (keringat, riwayat Zaid, Jibril pergi); pembagian tiga macam ketaatan oleh ulama: (1) wahyu Qur'an — tanpa syarat; (2) sunnah penafsirannya (aqwal/afʿal/taqrir) — wajib; (3) pendapat pribadi — bisa keliru (Uhud bertahan vs lapangan terbuka; markas Badar dekat air; penyerbukan kurma; bulan/Baqarah 189); peniruan Ibn Umar sebagai mandub/mustahab; madu, lalat dalam minuman, dhab (Khalid bin Walid) sebagai makruh; tugas hanya menyampaikan, bukan menjaga/memaksa.

**Total Hamka: proper 28.556 kar, derau 0.** Pangkal ayat dalam wilayah 1608638–1637984: 77: 1, 78: 1, 79: 1, 80: 1, 76: 0 (tag di 1608619 adalah batas segmen), 81: 0 (tag di 1637984 adalah batas segmen). **"(pangkal ayat 76)" 0× di wilayah** — satu-satunya kemunculan di hamka02.txt adalah tag batas itu sendiri. "177 ayat" 0× di wilayah; satu-satunya kemunculan di hamka02.txt ada di norm 925117 (muqaddimah).

**Temuan — rujukan salah nomor (pola D-5958): 0 kejadian pada rentang ini.** Satu-satunya rujukan lintas-surah Hamka, "Surat al-Baqarah ayat 189" (bulan sabit — pertanyaan tentang bulan, lalu perintah masuk rumah dari pintunya), BENAR: 2:189 memang tentang *al-ahillah* dan masuk rumah dari pintunya — diverifikasi dari Tanzil. Rujukan internal ke 4:59 (taat kepada Allah, Rasul, Ulil-Amri), 4:64 (Rasul diutus untuk ditaati), 4:65 (keputusan Rasul), 4:69 (janji) semuanya sesuai isi.

### §5.2 Mishbah (Tafsir Al-Mishbah) — 4 blok, proper 20.650 kar; KELOMPOK X (AYAT 71–84) berlanjut

| Blok | Mentah | Norm | Header | Derau awal | Proper | Terjemahan (kar, tanpa kutip) | Komentar (kar) |
|---|---|---|---|---|---|---|---|
| AYAT 76-77 | 1100422–1105362 | 4.821 | 74 kar (37 + 37: "Surah an-Nisd' (4) Kelompok X ayat 77" rel 2267; "Kelompok X ayat 78 Surah an-Nisd' (4)" rel 4782 — bocoran blok berikut) | 76 | **4.671** | tr76 **185**, satu kutip [76:263]; **tr77 TIDAK ADA** | 4.486 |
| AYAT 78 | 1105362–1113415 | 7.891 | 110 kar (36 + 37 + 37, termasuk "Kelompok X ayat 79" rel 7373 — bocoran blok berikut) | 8 | **7.773** | tr78 **399**, kutip [8:564] dengan awalan matn Arab garbled 156 kar (rel 9–165); kutip penutup hilang/OCR | 7.374 |
| AYAT 79 | 1113415–1117170 | 3.677 | 37 kar ("Kelompok X ayat 80 Surah an-Nisd' (4)" rel 1735) | 74 | **3.566** | tr79 **216**, satu kutip [74:292] | 3.350 |
| AYAT 80 | 1117170–1122050 | 4.763 | 74 kar (37 + 37: "Surah an-Nisd' (4) Kelompok X ayat 80" rel 278; "Kelompok X ayat 81" rel 2786 — bocoran blok berikut) | 49 | **4.640** | tr80 **158**, satu kutip [49:209] | 4.482 |
| **Total** | | **21.152** | | | **20.650** | **958** | **19.692** |

Catatan pengukuran: running header dieja "Nisd'" di teks — pola regex awal yang mensyaratkan "Nisa'" melewatkannya; header dihitung manual dengan pola terkoreksi. **"AYAT 77" TIDAK ADA di mishbah2.txt sesudah 1100400** (hitungan di seluruh berkas = 1, di tempat lain) maupun di pdftotext untuk wilayah ini (hanya kemunculan awal baris 5466, surah lain) — blok 76-77 adalah blok gabungan asli. **tr77 TIDAK ADA di mishbah2.txt (TIDAK ADA pula di pdftotext, baris 19565–19689):** "Tidakkah/Tahanlah/tanganmu/dirikanlah/salat/zakat" 0× di blok 76-77; pdftotext baris 19565–19689 juga 0× untuk kata-kata itu; pdftotext langsung dari komentar 76 (setan, kutipan Ibrahim 14:22, baris 19603–19642) ke EKOR komentar 77 (baris 19646–19683: ucapan munafik, al-Tabari tentang Yahudi, Sayyid Qutub tentang mukmin yang lemah, *fatīlā* dijelaskan, rujukan 2:246). Perumusan dikunci diadaptasi: tr77 "TIDAK ADA di mishbah2.txt (TIDAK ADA pula di pdftotext, baris 19565–19689)". Fragmen doa ayat 77 ADA sebagai kutipan di dalam komentar ([4284:4391] len 107: "Tuhan kami, mengapa Engkau wajibkan berperang kepada kami? Kiranya Engkau tangguhkan ke w…") — bukan terjemahan, tidak dihitung sebagai tr77. Blok 76-77 juga memuat kutipan-maju "Ini dari sisi engkau" ([3391:3413] len 22, dari ayat 78) dan kutipan setan ([1884:1989] len 105, Nahl 16:99). Blok 78 memuat kutipan komentar [1172:2120] len 948 (malaikat "yang bertugas mematikan kamu…"), kutipan [2133:2188] len 55 ("Semuanya bersumber dari sisi Allah…"), dan kutipan besar [5040:7091] len 2.051 (Ibn 'Ashur — txt: 'Muhammad Thihir Ibn "Asyar'). Blok 80 memuat kutipan-kutipan konsultasi Badar ("Apakah tempat ini tempat yang ditunjukkan Allah…", "Ini berdasarkan nalar, strategi perang…", "Apakah ini perintah darimu…", "Aku hanya perantara yang meminta.", "Aku tidak akan bersama dia lagi.", Umar tentang syarat Hudaibiyah, "merasa iba"). AYAT 81 dibuka mentah **1122050** (KELOMPOK X berlanjut, AYAT 71–84).

**Folio (DRAF, konflik D-6200 berlanjut).** Rantai ff (kalibrasi 18492→479): AYAT 76 → **506** (tag baris pdftotext 19565 = ff; sesuai prediksi dossier 4:71–75); AYAT 78 → **509** (tag baris 19689, halaman dibuka ff 19684); AYAT 79 → **512** (tag baris 19824, halaman dibuka ff 19813); AYAT 80 → **513** (tag baris 19887, halaman dibuka ff 19854); AYAT 81 → **515** (tag baris 19972). Seri jangkar keras (+5): 511/514/517/518. **Tidak ada jangkar baru pada rentang ini:** "51x" 0× di mishbah2.txt blok 76–80 dan 0× di pdftotext baris 19565–20110. Running header pdftotext: "Kelompok X ayat 76" baris 19603; "Kelompok X ayat 77" baris 19643 (ff); "Kelompok X ayat 78" baris 19731, 19772; "Kelompok X ayat 79" baris 19813; "Kelompok X ayat 80" baris 19855, 19897; "Kelompok X ayat 81" baris 19939, 19980, 20020, 20060. Tag AYAT pdftotext: 76 baris 19565, 78 baris 19689, 79 baris 19824 (hitungan 2 di seluruh berkas), 80 baris 19887, 81 baris 19972; tidak ada tag AYAT 77 di wilayah ini. **Angka kerja tetap rantai ff; konflik tidak dicoba diperbaiki** — butir metode/manusia (§9). Folio 62–65 (485/485/487/489) BERDIRI, tidak direvisi.

**Celah primer baru (D-6346).** pdftotext baris 19597–19642 (**3.097 kar**, norm tanpa header) hilang dari mishbah2.txt: ekor kutipan Ibrahim 14:22 + uraian setan (khannas 114:4, hadis Bukhari "setan bercokol di hati manusia…") + penutup "Sesungguhnya tipu daya setan itu adalah lemah…". Di mishbah2.txt, sesudah "Berkatalah setan tatkala perkara" (mentah 1102705) hanya ada baris kosong lalu running header "Surah an-Nisd' (4) Kelompok X ayat 77" (mentah 1102763); "khannas" 0× di mishbah2.txt vs 1× di pdftotext; "mencerca aku" 0× di mishbah2.txt; "hisab) telah diselesaikan" 0× di mishbah2.txt. Celah berakhir di tengah kalimat ("…dilindungi oleh") dan txt berlanjut di tengah kalimat ("i itu adalah ucapan yang mereka cetuskan…") — satu halaman cetak ("Kelompok X ayat 76") hilang dari OCR txt. Kategori sama dengan celah primer blok VIII (3.064 kar); penggabungan menjadi 6.161 kar diputuskan koordinator (§9).

**Ringkasan isi.** AYAT 76: setelah membakar semangat berjuang membela keluarga dan tanah air, diingatkan bahwa mukmin terus berperang di jalan Allah (koridor-Nya), kafir berperang di jalan ṭāghūt (setan dan nilai-nilai anti-Ilahiyah); perintah memerangi wali-wali setan (kawan/pengikutnya yang tampak), bukan setan itu sendiri; tipu daya setan lemah sejak dahulu; setan tak berkuasa atas mukmin yang bertawakal (16:99); di hari Kemudian setan akan mengakuinya (Ibrahim 14:22 — kutipan terpotong di txt, lengkap di pdftotext; lihat celah primer D-6346). AYAT 77: al-Tabari memahami kelompok yang dikecam = Yahudi (pelajaran bagi umat Islam; cf. Baqarah 2:246); banyak ulama: munafikun; Sayyid Qutub: mukmin yang lemah — yang paling bersemangat justru paling cepat takut saat krisis, karena semangat yang menggebu lahir dari kedangkalan pengetahuan tentang risiko; permintaan penangguhan = meminta perang tidak diwajibkan sama sekali; *fatīlā* dijelaskan (cf. 4:49). AYAT 78: kematian — malaikat "yang bertugas mematikan kamu" — mengejar semua yang hidup, bagaikan anak panah yang lepas dari busur; baik/buruk sama-sama dari Allah atas izin-Nya; asy-Sya'rawi: yang buruk dalam pandangan agama adalah yang tidak mendapat ganjaran; Ibn 'Ashur: setiap peristiwa pasti ada yang menjadikannya, sebab-sebab yang mengantarnya, dan tanda-tanda/dampak-dampaknya; peranan manusia dalam kejahatan tidak kecil (kebodohan, pandangan pendek, hawa nafsu); hadis at-Tirmidzi ("Tidak seorang pun ditimpa petaka, besar atau kecil, kecuali karena dosa yang dilakukannya…"); penutup "hampir-hampir tidak memahami" — penafian tertuju pada *yafqahūna* (memahami) atau pada *yakādūna* (hampir-hampir) sesuai gaya redaksi penekanan penafian. AYAT 79: hukum umum sebab-akibat; manusia diberi kemampuan memilah-memilih dan masing-masing mendapat hasil pilihannya; nikmat dari Allah, bencana dari kesalahan diri sendiri; Rasul hanya utusan penyampai tuntunan, bukan penentu baik-buruk; ayat ditujukan redaksional kepada Nabi tetapi kandungannya bantahan terhadap yang menisbatkan keburukan kepada Nabi; *ʿinda* dipakai dua kali di ayat 78 untuk menekankan keyakinan mereka, lalu tidak dipakai lagi di ayat 79 — awal kebajikan dari Allah, awal kejahatan dari manusia sendiri. AYAT 80: taat kepada Rasul = taat kepada Allah karena Allah yang mengutus dan memerintahkan; lima fungsi Nabi (rasul, mufti, hakim, pemimpin masyarakat, pribadi); selaku rasul dan mufti pasti benar; selaku hakim bisa keliru secara material (bukti palsu, dalih yang lebih pandai); selaku pemimpin benar untuk masyarakatnya tetapi boleh jadi tidak sesuai untuk masyarakat lain; selaku pribadi boleh tidak diikuti tanpa dosa, tetapi meneladani dengan niat mendatangkan ganjaran; sahabat membedakan: al-Khubbab ibn al-Mundhir di Badar (HR. al-Hakim), Burairah/Mughits, Umar di Hudaibiyah; "Kami tidak mengutusmu untuk menjadi pemelihara" meringankan beban Rasul; Kahf 18:6 (Allah "merasa iba").

**Rujukan silang Mishbah terverifikasi dari Tanzil:** 16:99 COCOK ("innahu laysa lahu sulṭānun ʿalā lladhīna āmanū wa-ʿalā rabbihim yatawakkalūn"); 14:22 COCOK ("wa-qāla l-shayṭānu lammā quḍiya l-amru inna llāha waʿadakum waʿda l-ḥaqqi…"); 2:246 COCOK (al-malaʾ bani Israil meminta raja); 4:49 COCOK (*fatīlan* — "wa-lā yuẓlamūna fatīlan"); 18:6 COCOK ("falaʿallaka bākhiʿun nafsaka ʿalā āthārihim in lam yuʾminū bihādhā l-ḥadīthi asafan").


### §5.3 Tahlili (surahquran, Kemenag) — 7.060 kar / 973 kata

| Ayat | Kar | Kata | Ringkasan |
|---|---|---|---|
| 4:76 | 733 | 99 | Orang mukmin berperang untuk menegakkan keadilan dan membela diri; orang musyrik berperang mengikuti hawa nafsu yang dikendalikan setan dan mengembangkan angkara murka; bila mukmin mengabaikan tugas berperang, kerusakan hawa nafsu merajalela; tipu daya setan lemah, tidak mampu mengalahkan orang yang benar-benar beriman. |
| 4:77 | 1.541 | 208 | Gambaran masyarakat jahiliah yang suka berperang walau karena sebab kecil; sesudah masuk Islam diperintah menghentikan perang, melaksanakan salat dan membayar zakat; sebagian mengharapkan perintah perang karena kepentingan duniawi; ketika diwajibkan berperang ternyata sebagian takut kepada musuh — sikap pengecut karena takut mati dan cinta harta dunia; kelezatan dunia sedikit dibanding kelezatan akhirat; Allah tidak menganiaya manusia, masing-masing dibalas sesuai amalnya walau sebesar zarrah. |
| 4:78 | 1.571 | 228 | Maut pasti datang; tidak seorang pun lepas darinya walau berlindung di benteng kokoh; kecaman atas kaum Muslimin yang tidak bersemangat juang karena takut mati — kelemahan iman dan piciknya pikiran; mereka menganggap sikap pengecut sebagai karunia Allah, sedang malapetaka (kemarau Madinah) dianggap musibah dari kedatangan Muhammad; orang beriman tetap berpendirian baik dan buruk datangnya dari Allah, erat dengan sebab-musabab yang menjadi sunnah Allah. |
| 4:79 | 313 | 41 | Dari segi kesopanan: kebaikan yang diperoleh hendaklah dikatakan datangnya dari Allah; malapetaka hendaklah dikatakan datangnya dari diri sendiri — mungkin karena kelalaiannya atau kelalaian orang lain (saudara, sahabat, tetangga). |
| 4:80 | 2.902 | 397 | Perintah/larangan Rasul yang tidak menyangkut urusan keagamaan (pertanian, pertahanan) — Rasul bersedia menerima pendapat sahabat yang lebih mengetahui; sahabat bertanya dahulu apakah hal itu dari Allah atau pendapat Rasul sendiri (Badar: tempat dekat mata air); **sebab turunnya ayat ini menurut Muqatil** (lihat §5.8); menaati Rasul bukan syirik karena Rasul penyampai perintah Allah; al-Maraghi: syirik ulūhiyah (kekuatan gaib selain Allah) dan syirik rubūbiyah (hak menetapkan haram-halal); Rasul tidak mengambil tindakan kekerasan/paksaan terhadap yang tidak menaatinya — keimanan tidak digantungkan pada paksaan, tetapi pada kesadaran setelah menggunakan pikiran. |

### §5.4 Wajiz (surahquran) — 3.871 kar / 542 kata; Ringkas vs Wajiz 1,0000 / 0,9607 / 0,8870 / 0,9104 / 0,9697

| Ayat | Kar | Kata | Ringkasan |
|---|---|---|---|
| 4:76 | 510 | 71 | Allah mengingatkan sekali lagi nilai orang beriman dan orang kafir: mukmin berperang di jalan Allah untuk menegakkan keadilan dan kebenaran; kafir berperang di jalan Tagut untuk menebarkan kejahatan dan berbuat kezaliman; perangilah kawan-kawan setan agar kejahatan tidak terus berkembang, karena tipu daya setan dan kawan-kawannya lemah dan rapuh. |
| 4:77 | 1.735 | 242 | Ayat-ayat lalu menggambarkan dua motivasi perang; ayat berikut menggambarkan fenomena sebagian kelompok orang beriman yang enggan diajak berperang — mereka yang menampakkan diri beriman dan minta izin berperang sebelum ada perintah; dikatakan kepada mereka "Tahanlah tanganmu… laksanakanlah salat… tunaikanlah zakat!"; ketika diwajibkan berperang, tiba-tiba sebagian mereka golongan munafik yang telah hidup nyaman pada waktu turunnya ayat ini takut kepada manusia seperti takut kepada Allah, bahkan lebih; mereka meminta penundaan agar dapat merasakan kesenangan lebih lama; kesenangan dunia sedikit, akhirat lebih baik bagi yang bertakwa, dan kamu tidak akan dizalimi sedikit pun. |
| 4:78 | 825 | 115 | Di mana pun kamu berada, wahai orang-orang yang enggan berperang di jalan Allah, kematian pasti mendapatkan kamu walau di benteng tinggi dan kukuh tanpa celah; jika memperoleh kebaikan mereka berkata "Ini dari sisi Allah", jika ditimpa keburukan mereka berkata "Ini dari engkau, yakni disebabkan olehmu, wahai Muhammad"; katakanlah semuanya dari sisi Allah dan karena izin-Nya; mengapa orang-orang munafik itu hampir-hampir tidak memahami pembicaraan sedikit pun? |
| 4:79 | 433 | 65 | Kebajikan apa pun yang kamu peroleh, wahai Nabi Muhammad dan semua umat manusia, adalah dari sisi Allah Yang Maha Pemurah, Maha Bijaksana; keburukan apa pun yang menimpamu, wahai Muhammad dan siapa pun selainmu, itu akibat kesalahan dirimu sendiri, karena Kami mengutusmu tidak lain hanya menjadi rasul untuk menyampaikan wahyu Allah kepada seluruh manusia; cukuplah Allah saja yang menjadi saksi atas kebenaranmu. |
| 4:80 | 368 | 49 | Barang siapa menaati Rasul dan mengikuti ajaran-ajarannya, sesungguhnya dia telah menaati Allah karena Allah yang mengutusnya; barang siapa berpaling dari ketaatan itu, ketahuilah Kami tidak mengutusmu, wahai Nabi Muhammad, untuk menjadi pemelihara mereka sebagai orang yang bertanggung jawab dan menjamin mereka untuk tidak berbuat kesalahan. |

**Ringkas (qurano) vs Wajiz** — difflib kata demi kata, `autojunk=False`: 1,0000 / 0,9607 / 0,8870 / 0,9104 / 0,9697; selisih hanya tanda baca/spasi/artefak OCR (4:76 verbatim True, 510=510; 4:77 '"' vs '”' dan spasi; 4:78 '?."' vs '?”' dan spasi; 4:79 qurano 437 vs Wajiz 433 — artefak OCR "menimpamu, wahai Muhammad dan sia…" dan "saks i"; 4:80 spasi "mengutusmu, wahai" vs "mengutusmu,"). Tidak ada selisih isi.

### §5.5 Jalalayn (surahquran) — 3.624 kar / 551 kata

| Ayat | Kar | Kata | Ringkasan |
|---|---|---|---|
| 4:76 | 412 | 60 | Orang-orang beriman berperang di jalan Allah, orang-orang kafir berperang di jalan tagut (setan); perangilah anak buah setan (penyokong-penyokong agamanya) niscaya kamu beroleh kemenangan karena kekuatanmu dengan Allah; tipu daya setan terhadap orang beriman lemah, tidak dapat mengatasi siasat Allah terhadap orang kafir. |
| 4:77 | 1.410 | 213 | "Tahanlah tanganmu" dari memerangi orang kafir tatkala mereka menuntutnya di Mekah disebabkan penganiayaan orang kafir — mereka ini segolongan sahabat; setelah diwajibkan berperang tiba-tiba sebagian takut kepada manusia (orang kafir) seperti menakuti siksa Allah bahkan lebih takut lagi; *asyadda* dibaca manshub karena menjadi hal, juga sebagai jawaban terhadap apa yang ditunjukkan oleh *idzaa*; "Wahai Tuhan kami! Kenapa Engkau wajibkan atas kami berperang? Kenapa tidak Engkau tangguhkan agak beberapa waktu lagi?"; kesenangan dunia hanya sebentar, akhirat lebih baik bagi orang yang takwa (menjaga diri dari siksa Allah); "kamu tidak akan dianiaya" dibaca dengan ta dan ya — tidak akan dikurangi amalmu sedikit pun, walau sebesar kulit padi. |
| 4:78 | 938 | 143 | Di mana pun kamu berada, pastilah dicapai oleh maut sekalipun di benteng tinggi lagi kokoh — jangan takut berperang lantaran cemas akan mati; jika ditimpa kebaikan (kesuburan, keluasan) mereka — yakni orang-orang Yahudi — berkata "Ini dari Allah"; jika ditimpa keburukan (kekeringan, bencana sewaktu kedatangan Nabi ke Madinah) mereka berkata "Ini dari sisimu, hai Muhammad — karena kesialanmu!"; katakanlah semuanya, baik kebaikan atau keburukan, dari sisi Allah; "hampir-hampir tidak memahami" lebih berat daripada "tidak memahaminya sama sekali". |
| 4:79 | 454 | 77 | Apa pun yang kamu peroleh, hai manusia, berupa kebaikan maka dari Allah (karunia dan kemurahan-Nya); apa pun yang menimpamu berupa keburukan/bencana maka dari dirimu sendiri (karena melakukan hal-hal yang mengundang datangnya bencana); "Kami utus kamu, hai Muhammad, kepada manusia sebagai rasul" menjadi hal yang diperkuat; cukuplah Allah sebagai saksi atas kerasulanmu. |
| 4:80 | 410 | 58 | Siapa menaati Rasul, sesungguhnya ia telah menaati Allah; siapa berpaling (tak mau menaatinya), bukan menjadi urusanmu — Kami tidak mengutusmu sebagai pemelihara/penjaga amal perbuatan mereka, tetapi hanya sebagai pemberi peringatan; urusan mereka terserah kepada Kami dan Kami beri ganjaran dan balasannya. Ini sebelum datangnya perintah berperang. |

### §5.6 Mokhtasar (surahquran) — 3.181 kar / 442 kata

| Ayat | Kar | Kata | Ringkasan |
|---|---|---|---|
| 4:76 | 414 | 56 | Kaum mukminin yang tulus berperang di jalan Allah untuk menjunjung tinggi kalimat Allah; orang-orang kafir berperang di jalan sesembahan mereka; perangilah kawan-kawan setan itu — apabila kalian memerangi mereka, niscaya kalian dapat mengalahkan mereka, sebab upaya setan sangat lemah sehingga tidak menimbulkan efek buruk bagi orang yang bertawakal kepada Allah -Ta'ālā-. |
| 4:77 | 1.029 | 144 | Tidakkah kamu, wahai Rasul, melihat perilaku sebagian sahabatmu yang meminta diperintahkan berjihad, lalu disampaikan kepada mereka "Tahanlah tanganmu dari perang, dirikanlah salat, dan tunaikanlah zakat" — hal itu sebelum ada perintah berjihad; sesudah hijrah ke Madinah dan Islam memiliki pertahanan kuat, lalu diwajibkan berperang, ternyata mereka merasa berat — sebagian takut kepada manusia sebagaimana takut kepada Allah atau lebih; mereka berkata "Ya Rabb kami, mengapa Engkau mewajibkan kami berperang? Mengapa tidak Engkau tunda sejenak sampai kami bisa menikmati (kesenangan) dunia?"; katakanlah kesenangan dunia sedikit dan sementara, akhirat lebih baik bagi yang bertakwa; amal saleh mereka tidak dikurangi sedikit pun, walau sebesar serat di biji kurma. |
| 4:78 | 753 | 108 | Kapan pun dan di mana pun kalian pasti dijemput maut apabila ajal telah tiba, walau di istana kokoh jauh dari medan perang; apabila orang-orang munafik mendapatkan yang menyenangkan (anak, rezeki banyak) mereka berkata "Ini dari Allah"; apabila ditimpa kesulitan (anak, rezeki) mereka menyalahkan Nabi dan berkata "Kesialan ini disebabkan oleh dirimu"; katakanlah kesenangan dan kesusahan semua terjadi berdasarkan kada dan kadar Allah; mengapa mereka nyaris tidak memahami apa yang kamu sampaikan? |
| 4:79 | 615 | 86 | Setiap kesenangan yang datang kepadamu, wahai anak Adam — seperti rezeki dan anak — berasal dari Allah; setiap kesialan yang menimpamu dalam urusan rezeki dan anak sesungguhnya berasal dari dirimu sendiri, akibat perbuatan maksiat (dosa-dosa) yang kamu lakukan; sungguh Kami mengutusmu, wahai Nabi, sebagai utusan Allah yang menyampaikan risalah Rabbmu kepada seluruh umat manusia; cukuplah Allah sebagai saksi atas kejujuranmu dalam menyampaikan risalah berdasarkan dalil dan bukti yang Dia berikan kepadamu. |
| 4:80 | 370 | 48 | Barang siapa taat kepada rasul dengan menjalankan perintahnya dan menjauhi larangannya, berarti ia telah taat kepada Allah; barang siapa menolak taat kepadamu, wahai Rasul, janganlah kamu sedih karenanya — **"Karena Kami mengutusmu semata-mata untuk mengawasinya dan menjaga amal perbuatannya. Dan Kami-lah yang akan menghitung serta menghisab amal perbuatannya."** Catatan: redaksi ini ("semata-mata untuk mengawasi…") tampak bertentangan dengan matn ("tidak mengutusmu untuk menjadi pemelihara"); dicatat apa adanya dari sumber, butir koordinator (§9). |

**Tidak ada teks gabungan/duplikat** di surahquran pada rentang ini — Tahlili, Wajiz, Mokhtasar, Jalalayn masing-masing berbeda di kelima ayat (diverifikasi pasangan demi pasangan; 0 duplikat).

### §5.7 "Terjemahan Shihab" vs Tafseer Muntakhab (D-1472 = 314/314 strong)

D-1472 **314/314 strong** (309+5); kelima ayat COCOK sesudah normaliser kuat; verbatim False tiap ayat. Panjang Shihab/Muntakhab (kar): 548/549, 1.052/1.053, 719/720, 613/616, 560/561 (kata: 71/71, 143/143, 101/101, 86/86, 72/72). Muntakhab +1 "." penutup pada 4:76/77/80, +1 "?" pada 4:78 (Shihab berakhir tanpa tanda itu), dan **+3 pada 4:79** (tanda kutip pembuka '"' + penutup '."' — Muntakhab membungkus seluruh teks dengan tanda kutip, Shihab tidak). **Pola Shihab VARIAN LEMAH TIDAK berlanjut sebagai pembeda:** "( 1)" 0× di kedua teks; rasio panjang Shihab vs R33 1,49–2,75× (2,75/1,49/1,64/2,54/2,31).

### §5.8 Asbab — SATU klaim formal (Tahlili 4:80 via Muqatil), TAHAN DRAF

- **Tahlili 4:80: klaim formal sebab turunnya ayat via Muqatil** — "Ketika menerangkan sebab turunnya ayat ini Muqatil meriwayatkan bahwa ketika Nabi bersabda: *man aḥabbanī faqad aḥabba llāh wa-man aṭāʿanī faqad aṭāʿa llāh*. *Qāla al-munāfiqūn: alā tasmaʿūna ilā mā yaqūlu hādhā al-rajul? Laqad qārafa al-shirk. Qad nahā an naʿbuda ghayra llāh wa-yurīdu an nattakhidhahu rabban kamā attakhadhati al-naṣārā ʿĪsā, fa-anzala llāhu hādhihi al-āyah* (riwayat Muqatil)" — "Barang siapa mencintai aku sesungguhnya ia mencintai Allah. Dan barang siapa yang menaati aku sesungguhnya ia menaati Allah. Orang munafik berkata, 'Tidakkah kamu mendengar kata laki-laki ini (Muhammad)? Sesungguhnya ia telah mendekati syirik. Sesungguhnya ia melarang kita menyembah selain Allah dan ia menghendaki kita menjadikannya tuhan sebagaimana orang-orang Nasrani menjadikan Isa tuhan. Maka Allah menurunkan ayat ini.'" (Riwayat Muqātil). Status: **TAHAN DRAF** (belum terverifikasi dari sumber primer asbab). Tahlili 4:80 juga menyebut konteks Badar (pemilihan markas dekat mata air).
- Wajiz 4:77 "pada waktu turunnya ayat ini" — konteks temporal (munafikun hidup nyaman pada waktu turunnya ayat) — bukan narasi sabab formal; TAHAN DRAF.
- Jalalayn 4:77 — permintaan berperang di Makkah karena penganiayaan Quraisy, "segolongan sahabat" — konteks, bukan sabab formal; TAHAN DRAF.
- Hamka 4:78 — riwayat Ibnu Abbas yang menamai Abdurrahman bin Auf dan Sa'ad bin Abi Waqqas, yang Hamka TOLAK mengikuti Rashid Rida (keduanya termasuk sepuluh yang dijanjikan surga; Sa'ad menaklukkan Qadisiyah) — catatan riwayat yang ditolak, bukan sabab; TAHAN DRAF.
- Hit 'sebab' di Hamka/Mishbah sebagian besar adalah "sebab" biasa (karena), bukan sabab — diperiksa tiap kemunculan di `analisis-tafsir-4-76-80.out`.
- D-4646 (asbab 3:161) TIDAK DISENTUH.

### §5.9 Qiraat — TIDAK ADA

Grep "qiraat"/"kiraah"/"dibaca"/"bacaan": 0 hit di Hamka dan Mishbah pada rentang ini; surahquran: 2 hit "dibaca", keduanya di Jalalayn 4:77 — catatan i'rab (*asyadda* dibaca manshub; *tuẓlamūna* dibaca dengan ta dan ya), BUKAN varian qiraat. Tidak ada data qiraat selain Hafs pada rentang ini; qiraat tetap DRAF.

**E8 tetap TERBUKA.** "Malaikat" pada rentang ini BUKAN ujaran 3:47: Hamka 78 ×2 ("Malaikat-Maut" — kematian tidak dapat dihindari dengan puri), Hamka 80 ×1 + "Jibril" ×2 (beratnya wahyu; Zaid; "Jibril telah pergi"), Mishbah 78 ×1 (malaikat "yang bertugas mematikan kamu").

## §6. Perbandingan tafsir dan temuan

- **Perbandingan umum.** Keempat tafsir surahquran sepakat pada isi: 4:76 dua jalan perang (Allah vs ṭāghūt) dan lemahnya tipu daya setan; 4:77 potret orang yang enggan berperang — dulu minta perang, kini takut dan minta ditunda; 4:78 kematian pasti dan baik/buruk dari Allah; 4:79 kebaikan dari Allah, keburukan dari diri sendiri; 4:80 taat kepada Rasul = taat kepada Allah, Rasul bukan pemelihara. Hamka dan Mishbah memperluas dengan sejarah dan analisis bahasa: Hamka menekankan jihad yang sah vs perang yang bukan jihad, tiga macam ketaatan, dan pendapat pribadi Nabi yang bisa keliru; Mishbah menekankan lima fungsi Nabi, makna *ʿinda* di 78 vs 79, dan sunnatullah sebab-akibat.
- **Hamka vs Mishbah.** Hamka lebih banyak memakai sejarah (Imam Bonjol, Diponegoro, Tengku Tjhik Di Tiro; perang Utsmani–Safawi; kastil Eropa; al-Rafi'i) dan analogi sufi; Mishbah lebih banyak memakai analisis bahasa (*ṭāghūt*, *fauz*, *fatīlā*, *ʿinda* dua kali di 78 lalu hilang di 79, *ladun*) dan rujukan ulama (al-Tabari, Sayyid Qutub, asy-Sya'rawi, Ibn 'Ashur). Keduanya sepakat bahwa 4:79 adalah bantahan terhadap penisbatan keburukan kepada Nabi.
- **Tahlili vs Wajiz vs Jalalayn vs Mokhtasar.** Tahlili paling panjang (7.060 kar) dengan tambahan penanggalan dan klaim asbab Muqatil di 4:80; Jalalayn paling banyak memberi catatan gramatikal (*asyadda* manshub, *tuẓlamūna* ta/ya, "hampir-hampir tidak memahami" lebih berat) dan identifikasi (Yahudi di 4:78; segolongan sahabat di 4:77); Wajiz dan Mokhtasar ringkas dan lugas; Ringkas vs Wajiz 1,0000/0,9607/0,8870/0,9104/0,9697 — selisih hanya tanda baca/spasi/OCR.
- **F-334 = 40 (BERUBAH, +4).** 8-gram bersama Wajiz vs Mishbah = **4** pada 4:79 — satu larian 11-gram beruntun "dari kesalahan dirimu sendiri, karena Kami mengutusmu tidak lain hanya menjadi" — di dalam **KOMENTAR** Mishbah blok 79 (rel 1164), bukan terjemahan; 0 pada 4:76/77/78/80. Metode terkunci TIDAK berubah (blok utuh termasuk terjemahan, sensitif-tanda-baca); hasilnya berubah — butir koordinator (§9).
- **Celah primer baru 3.097 kar** (pdftotext 19597–19642 hilang dari mishbah2.txt) — lihat §5.2; butir koordinator §9.
- **tr77 TIDAK ADA di kedua sumber** — lihat §5.2; butir koordinator §9.
- **Rujukan salah nomor (pola D-5958): 0 kejadian** (lihat §5.1).
- **Rujukan silang terverifikasi (16:99, 14:22, 2:246, 4:49, 18:6)** — lihat §5.2.
- **D-1472 = 314/314 strong** (lihat §5.7). **E8 tetap TERBUKA** ("malaikat" ×4 dan "Jibril" ×2 di semua teks rentang ini, semuanya bukan ujaran 3:47). **Qiraat: TIDAK ADA** (§5.9). **Asbab: SATU klaim formal, TAHAN DRAF** (§5.8).


## §7. Validasi dan status

| Butir | Status | Catatan |
|---|---|---|
| Teks Arab + SHA-256 per ayat | TERVALIDASI | Tanzil SHA-256 file COCOK; SHA-256 per ayat §3.1 |
| Token 20/48/36/18/12 = 134; kumulatif S4 1.769 / J5 1.167 / total 11.366+29 | TERVALIDASI | Hitung sendiri dari Tanzil; QC v4 kata murni COCOK 5/5 |
| Pemeriksaan naif 146 − 12 − 0 = 134 | TERVALIDASI | 12 waqf mandiri (ۖ 6, ۚ 4, ۗ 2) |
| Total codepoint rentang ini | TERVALIDASI | §3.2; tidak ada codepoint baru vs Surah 2 |
| Waqf 12; kumulatif 828; Surah 4 122 | TERVALIDASI | §3.1 |
| Bimas gagal ke-56, lubang 265 ayat | DRAF | API 403; terjemahan 2019 TIDAK TERSEDIA |
| Saheeh 1.534 kar, `<sup>` 5 | TERVALIDASI | §3.4 |
| R33 1.825 kar; akhiran '."' pada 4:77, '?\"' pada 4:78, `<sup>` pada 4:80 | TERVALIDASI | §3.5 |
| Pra-2019 1.744 kar; 4:77 tanpa kutip penutup; 4:78 '?' tanpa kutip penutup | TERVALIDASI | §3.5 |
| R33 vs pra-2019 rasio 0,7368/0,7191/0,6949/0,7164/0,5818 | TERVALIDASI | Selisih gaya saja |
| QC kata COCOK 5/5; strict 0/5; 5/5 setelah strip tatweel | TERVALIDASI | §3.6 |
| QC tatweel ×13 vs Tanzil ×1 | TERVALIDASI | §3.6 |
| AQC strip 4/5; normalisasi per-lokus 5/5; 4:77 bergabung | TERVALIDASI | §3.6; ilustrasi baru D-5839/D-6039 dicatat |
| Bayna.co MATI, md5 berbeda dari rentang lalu | DRAF | 404, 5.418 byte |
| Batas mushaf BARU: halaman 91 / rukuk 72 | TERVALIDASI | QC + AQC sepakat 5/5 |
| Transliterasi SKB 1987 134/134, 0 apostrof | TERVALIDASI | §3.1 |
| QAC 134/134, bad = [] | TERVALIDASI | §4.1; lokus 4:78:5 sempat gagal, berhasil sesudah 3× ulang |
| Komposisi 90 + 44 = 134; 0 mismatch | TERVALIDASI | §4.2 |
| Komposisi per ayat | TERVALIDASI | §4.2 |
| Lokus DRAF 15 (ʾ-l-h ×7, ʾ-kh-r ×2, n-w-s ×2, sh-ṭ-n ×2, ṣ-l-w ×1, ṭ-gh-y ×1) | DRAF | §4.2 |
| Empat akar baru; total 620 (610 T, 10 D) | TERVALIDASI | §4.3 |
| 53 akar, 59 lema, 6 akar berlema ganda | TERVALIDASI | §4.4 |
| Saksi 129 + 130 + 131; bebas berikutnya 132 | TERVALIDASI | §4.5 |
| *idh* tidak ada; D-1509 tidak terpicu; fungsi per-lokus | TERVALIDASI | §4.5; ketegangan saksi 29/30 butir manusia |
| Keputusan lema §4.6 | TERVALIDASI | §4.6 |
| D-1503 TIDAK BERUBAH (98/773, 97/772) | TERVALIDASI | §8 |
| Verifikasi §4.7 | TERVALIDASI | §4.7 |
| Hamka proper per segmen (7.577/3.308/6.040/4.104/7.527) | TERVALIDASI | §5.1 |
| Hamka total proper 28.556 kar | TERVALIDASI | §5.1 |
| Hamka halaman ≈1311–1322 (DRAF); "(pangkal ayat 76)" 0× di wilayah | DRAF | §5.1 |
| Hamka derau 0; matn-maju garbled 1.764 + 1.043 kar tidak diukur | TERVALIDASI | §5.1; preseden 4:27/4:48; dikonfirmasi koordinator §9.1 dossier 4:61–65 |
| Ringkasan Hamka 76 / 77 / 78 / 79 / 80 | TERVALIDASI | §5.1 |
| Mishbah proper per blok (4.671/7.773/3.566/4.640) | TERVALIDASI | §5.2 |
| Mishbah total proper 20.650; terjemahan 958; komentar 19.692 | TERVALIDASI | §5.2 |
| KELOMPOK X berlanjut; AYAT 81 dibuka mentah 1122050 | TERVALIDASI | §5.2 |
| Folio DRAF ff 506/509/512/513 vs jangkar 511/514/517/518; tanpa jangkar baru | DRAF | §5.2; konflik D-6200 berlanjut |
| Terjemahan Mishbah tr76 185 / tr77 TIDAK ADA / tr78 399 / tr79 216 / tr80 158 | TERVALIDASI | §5.2 |
| Mishbah derau awal 76/8/74/49; derau tengah 0 | TERVALIDASI | §5.2 |
| Ringkasan Mishbah 76-77 / 78 / 79 / 80 | TERVALIDASI | §5.2 |
| Celah primer baru 3.097 kar (pdftotext 19597–19642) | TERVALIDASI (temuan) | §5.2; penggabungan butir koordinator §9 |
| Tahlili 7.060 kar / 973 kata | TERVALIDASI | §5.3 |
| Ringkasan Tahlili | TERVALIDASI | §5.3 |
| Wajiz 3.871 kar; Ringkas vs Wajiz 1,0000/0,9607/0,8870/0,9104/0,9697 | TERVALIDASI | §5.4 |
| F-334 = 40, BERUBAH +4 pada 4:79 di dalam komentar | TERVALIDASI | §6; butir koordinator §9 |
| Ringkasan Wajiz | TERVALIDASI | §5.4 |
| Jalalayn 3.624 kar / Mokhtasar 3.181 kar | TERVALIDASI | §5.5–§5.6 |
| Mokhtasar 4:80 redaksi "semata-mata untuk mengawasi" dicatat apa adanya | DRAF | §5.6; butir koordinator §9 |
| Tidak ada qiraat (2 hit 'dibaca' Jalalayn 4:77 catatan i'rab) | TERVALIDASI | §5.9 |
| Ringkasan Jalalayn | TERVALIDASI | §5.5 |
| Ringkasan Mokhtasar | TERVALIDASI | §5.6 |
| D-1472 = 314/314 strong | TERVALIDASI | §5.7 |
| Pola varian lemah "( 1)" 0× | TERVALIDASI | §5.7 |
| E8 tetap TERBUKA | TERBUKA | §6 |
| Asbab: satu klaim formal (Tahlili 4:80 via Muqatil) TAHAN DRAF | TAHAN DRAF | §5.8 |
| Rujukan salah nomor (pola D-5958): 0 kejadian; 2:189 BENAR | TERVALIDASI (temuan) | §5.1 |
| Rujukan silang terverifikasi (16:99, 14:22, 2:246, 4:49, 18:6) | TERVALIDASI | §5.2 |
| Paralelisme §8 (179 frasa unik) | TERVALIDASI | §8 |
| D-48 tetap KONFLIK | KONFLIK | Warisan |
| D-3902/D-3903 tetap TERBUKA | TERBUKA | Warisan |
| D-4646 (asbab 3:161) tidak disentuh | TERBUKA | Warisan |
| Celah Mishbah 4:154–176 (D-5330) dikunci ulang | DRAF | Warisan |
| equran tidak tersedia untuk Surah 4 | TERVALIDASI | Warisan |
| Observasi terjemahan §3.5 | TERVALIDASI | §3.5 |
| D-1509: tidak terpicu; ketegangan saksi 29/30 butir manusia | TERBUKA | §4.5 |

## §8. Paralelisme

**Frasa unik: 2-kata 9/26/21/12/7 = 75; 3-kata 14/38/29/15/8 = 104; total 179.** Frasa unik maksimum = seluruh ayat (20/48/36/18/12 kata). **D-1503 TIDAK BERUBAH: 98/773 strip-۞, 97/772 keep-۞; kelima ayat grup ukuran 1** (`paralel-4-76-80.out`).

**Tautan terkuat.**

- 4:76 ↔ 9:111/73:20 — *yuqātilūna fī sabīli* (3 ayat)
- 4:76 ↔ 17:53/19:44 — *l-shayṭāni kāna* (3 ayat)
- 4:76 ↔ 4:60/5:91/18:63/19:44 — *l-shayṭāni inna* (5 ayat)
- 4:76 ↔ 8:72/8:74/9:34 — *sabīli l-lahi wa-alladhīna* (4 ayat)
- 4:77 ↔ 2:246 — *falammā kutiba ʿalayhimu l-qitālu* (2 ayat)
- 4:77 ↔ 87:17 — *wal-ākhiratu khayrun* (2 ayat)
- 4:77 ↔ 28:80 — *khayrun limani* (2 ayat)
- 4:77 ↔ 2:203 — *limani ittaqā* (2 ayat)
- 4:77 ↔ 2:279 — *walā tuẓlamūna* (2 ayat)
- 4:77 ↔ 2:74/2:200 — *aw ashadda* (3 ayat)
- 4:77 ↔ 14:44/63:10 — *ilā ajalin qarībin* (3 ayat)
- 4:77 ↔ 33:67/38:16 — *waqālū rabbanā* (3 ayat)
- 4:78 ↔ 18:93 — *lā yakādūna yafqahūna* (2 ayat)
- 4:78 ↔ 3:7 — *kullun min ʿindi* (2 ayat)
- 4:78 ↔ 4:81/8:32/47:16 — *min ʿindika* (4 ayat)
- 4:78 ↔ 7:131/30:36/42:48 — *wa-in tuṣibhum sayyi-atun* (4 ayat)
- 4:79 ↔ 4:166/48:28 — *wakafā bil-lahi shahīdan* (3 ayat)
- 4:79 ↔ 31:17 — *mā aṣābaka* (2 ayat)
- 4:79 ↔ 4:94/16:53/52:27 — *famina l-lahi* (4 ayat)
- 4:80 ↔ 42:48 — *famā arsalnāka ʿalayhim ḥafīẓan* (2 ayat)
- 4:80 ↔ 6:107/17:54/42:48 — *arsalnāka ʿalayhim* (3 ayat)
- 4:80 ↔ 6:107/42:48 — *ʿalayhim ḥafīẓan* (3 ayat)

Daftar frasa lengkap ada di `paralel-4-76-80.out`.


## §9. Tabel D dan pertanyaan terbuka

### §9.1 Tabel D rentang ini (D-6300–D-6369)

| D | Butir | Status |
|---|---|---|
| D-6300 | Teks Arab + SHA-256 per ayat (§3.1) | TERVALIDASI |
| D-6301 | Token 20/48/36/18/12 = 134; kumulatif S4 1.769 / J5 1.167 / total 11.366+29 | TERVALIDASI |
| D-6302 | Pemeriksaan naif 146 − 12 − 0 = 134 | TERVALIDASI |
| D-6303 | Total codepoint rentang ini (§3.2) | TERVALIDASI |
| D-6304 | Waqf 12; kumulatif 828; Surah 4 122 | TERVALIDASI |
| D-6305 | Bimas gagal ke-56; lubang 265 ayat | DRAF |
| D-6306 | Saheeh 1.534 kar; `<sup>` 5 | TERVALIDASI |
| D-6307 | R33 1.825 kar; akhiran '."' pada 4:77, '?\"' pada 4:78, `<sup>` pada 4:80 | TERVALIDASI |
| D-6308 | Pra-2019 1.744 kar; 4:77 tanpa kutip penutup; 4:78 '?' tanpa kutip penutup | TERVALIDASI |
| D-6309 | R33 vs pra-2019 rasio 0,7368/0,7191/0,6949/0,7164/0,5818 | TERVALIDASI |
| D-6310 | QC kata COCOK 5/5; strict 0/5; 5/5 setelah strip tatweel | TERVALIDASI |
| D-6311 | QC tatweel ×13 vs Tanzil ×1 | TERVALIDASI |
| D-6312 | AQC strip 4/5; normalisasi per-lokus 5/5; 4:77 bergabung; ilustrasi baru D-5839/D-6039 (kata 11 *waātū*) | TERVALIDASI |
| D-6313 | Bayna.co MATI; md5 berbeda dari rentang lalu | DRAF |
| D-6314 | Batas mushaf BARU: halaman 91 / rukuk 72 | TERVALIDASI |
| D-6315 | Transliterasi SKB 1987 134/134; 0 apostrof | TERVALIDASI |
| D-6316 | QAC 134/134; bad = [] (lokus 4:78:5 sempat gagal, berhasil sesudah 3× ulang) | TERVALIDASI |
| D-6317 | Komposisi 90 + 44 = 134; 0 mismatch | TERVALIDASI |
| D-6318 | Komposisi per ayat (§4.2) | TERVALIDASI |
| D-6319 | Lokus DRAF 15 (ʾ-l-h ×7, ʾ-kh-r ×2, n-w-s ×2, sh-ṭ-n ×2, ṣ-l-w ×1, ṭ-gh-y ×1) | DRAF |
| D-6320 | Empat akar baru; total 620 (610 T, 10 D) | TERVALIDASI |
| D-6321 | 53 akar, 59 lema, 6 akar berlema ganda | TERVALIDASI |
| D-6322 | Saksi 129 + 130 + 131; bebas berikutnya 132 | TERVALIDASI |
| D-6323 | Fungsi per-lokus (*falammā*/*idhā*/*aynamā*/*walaw*/*famāli*); D-1509 tidak terpicu; tidak ada *idh* | TERVALIDASI |
| D-6324 | Keputusan lema §4.6 | TERVALIDASI |
| D-6325 | D-1503 TIDAK BERUBAH (98/773, 97/772) | TERVALIDASI |
| D-6326 | Verifikasi §4.7 | TERVALIDASI |
| D-6327 | Hamka proper per segmen (7.577/3.308/6.040/4.104/7.527) | TERVALIDASI |
| D-6328 | Hamka total proper 28.556 kar | TERVALIDASI |
| D-6329 | Hamka halaman ≈1311–1322 (DRAF); "(pangkal ayat 76)" 0× di wilayah | DRAF |
| D-6330 | Hamka derau 0; matn-maju garbled 1.764 + 1.043 kar tidak diukur sebagai derau | TERVALIDASI |
| D-6331 | Ringkasan Hamka 76 | TERVALIDASI |
| D-6332 | Ringkasan Hamka 77 | TERVALIDASI |
| D-6333 | Ringkasan Hamka 78 | TERVALIDASI |
| D-6334 | Ringkasan Hamka 79 | TERVALIDASI |
| D-6335 | Ringkasan Hamka 80 | TERVALIDASI |
| D-6336 | Mishbah proper per blok (4.671/7.773/3.566/4.640) | TERVALIDASI |
| D-6337 | Mishbah total proper 20.650; terjemahan 958; komentar 19.692 | TERVALIDASI |
| D-6338 | KELOMPOK X berlanjut; AYAT 81 dibuka mentah 1122050 | TERVALIDASI |
| D-6339 | Folio DRAF ff 506/509/512/513 vs jangkar 511/514/517/518; tanpa jangkar baru | DRAF |
| D-6340 | Terjemahan Mishbah tr76 185 / tr77 TIDAK ADA / tr78 399 / tr79 216 / tr80 158 | TERVALIDASI |
| D-6341 | Mishbah derau awal 76/8/74/49; derau tengah 0 | TERVALIDASI |
| D-6342 | Ringkasan Mishbah 76-77 | TERVALIDASI |
| D-6343 | Ringkasan Mishbah 78 | TERVALIDASI |
| D-6344 | Ringkasan Mishbah 79 | TERVALIDASI |
| D-6345 | Ringkasan Mishbah 80 | TERVALIDASI |
| D-6346 | Celah primer baru 3.097 kar (pdftotext 19597–19642 hilang dari mishbah2.txt) | TERVALIDASI (temuan) |
| D-6347 | Tahlili 7.060 kar / 973 kata | TERVALIDASI |
| D-6348 | Ringkasan Tahlili | TERVALIDASI |
| D-6349 | Wajiz 3.871 kar; Ringkas vs Wajiz 1,0000/0,9607/0,8870/0,9104/0,9697 | TERVALIDASI |
| D-6350 | F-334 = 40, BERUBAH +4 pada 4:79 di dalam komentar | TERVALIDASI |
| D-6351 | Ringkasan Wajiz | TERVALIDASI |
| D-6352 | Jalalayn 3.624 kar / Mokhtasar 3.181 kar | TERVALIDASI |
| D-6353 | Tidak ada qiraat (2 hit 'dibaca' Jalalayn 4:77 catatan i'rab) | TERVALIDASI |
| D-6354 | Ringkasan Jalalayn | TERVALIDASI |
| D-6355 | Ringkasan Mokhtasar (catatan redaksi 4:80 "semata-mata untuk mengawasi") | DRAF |
| D-6356 | D-1472 = 314/314 strong | TERVALIDASI |
| D-6357 | Pola varian lemah "( 1)" 0× | TERVALIDASI |
| D-6358 | E8 tetap TERBUKA | TERBUKA |
| D-6359 | Asbab: klaim formal Tahlili 4:80 via Muqatil TAHAN DRAF | TAHAN DRAF |
| D-6360 | Rujukan salah nomor (pola D-5958): 0 kejadian; rujukan Hamka 2:189 BENAR | TERVALIDASI (temuan) |
| D-6361 | Rujukan silang terverifikasi (16:99, 14:22, 2:246, 4:49, 18:6) | TERVALIDASI |
| D-6362 | Paralelisme §8 (179 frasa unik) | TERVALIDASI |
| D-6363 | D-48 tetap KONFLIK | KONFLIK |
| D-6364 | D-3902/D-3903 tetap TERBUKA | TERBUKA |
| D-6365 | D-4646 (asbab 3:161) tidak disentuh | TERBUKA |
| D-6366 | Celah Mishbah 4:154–176 (D-5330) dikunci ulang | DRAF |
| D-6367 | equran tidak tersedia untuk Surah 4 | TERVALIDASI |
| D-6368 | Observasi terjemahan §3.5 | TERVALIDASI |
| D-6369 | D-1509: tidak terpicu; ketegangan saksi 29/30 butir manusia | TERBUKA |

### §9.2 Pertanyaan terbuka untuk koordinator

1. **F-334 = 40 (D-6350).** +4 pada 4:79, kali ini di dalam **KOMENTAR** Mishbah (satu larian 11-gram beruntun "dari kesalahan dirimu sendiri, karena Kami mengutusmu tidak lain hanya menjadi", rel 1164) — seperti +7 pada 4:66, bukan di terjemahan seperti +1 pada 4:73. Apakah 40 diterima sebagai nilai baru?
2. **Celah primer baru 3.097 kar (D-6346).** pdftotext baris 19597–19642 hilang dari mishbah2.txt (satu halaman cetak "Kelompok X ayat 76"). Apakah celah ini ditambahkan ke total celah primer blok VIII (3.064 → 6.161 kar), atau dicatat sebagai celah terpisah?
3. **tr77 TIDAK ADA di kedua sumber (D-6340).** Terjemahan 4:77 + pembuka komentar 77 hilang dari mishbah2.txt DAN pdftotext (baris 19565–19689); perumusan dikunci diadaptasi menjadi "TIDAK ADA di mishbah2.txt (TIDAK ADA pula di pdftotext, baris 19565–19689)". Apakah celah terjemahan ini dicatat sebagai kategori tersendiri (bukan celah primer)?
4. **Folio (D-6339).** Rantai ff 506/509/512/513 vs seri jangkar 511/514/517/518; tanpa jangkar baru pada rentang ini ("51x" 0× di kedua sumber). Apakah angka kerja tetap rantai ff?
5. **Asbab 4:80 Muqatil (D-6359).** Klaim formal Tahlili 4:80 (munafik menuduh Nabi mendekati syirik) TAHAN DRAF — mohon konfirmasi.
6. **AQC 4:77 (D-6312).** Bergabung lewat normalisasi U+0621→U+0654 per-lokus pada kata 42; normalisasi satu-arah sisi AQC saja merusak kata 11 (*waātū*) yang sudah sepakat — ilustrasi baru yang bersih untuk D-5839/D-6039. Dicatat; mohon konfirmasi tidak ada tindakan.
7. **Mokhtasar 4:80 (D-6355).** Redaksi "Kami mengutusmu semata-mata untuk mengawasinya dan menjaga amal perbuatannya" tampak bertentangan dengan matn ("tidak mengutusmu untuk menjadi pemelihara"); dicatat apa adanya dari sumber. Apakah perlu verifikasi ke sumber Mokhtasar lain?
8. **Ṭāghūt DRAF (D-6319).** *l-ṭāghūti* 4:76:12 DITAHAN mengikuti preseden D-1610 (2:256:12/2:257:13); akar sudah dikenal sejak *ṭughyān* 2:15:6. Mohon konfirmasi.

### §9.3 Serah terima ke 4:81–85

- **Hamka:** segmen 80 berakhir norm **1637984** di tag "(pangkal ayat 81)".
- **Mishbah:** **AYAT 81 dibuka mentah 1122050** (KELOMPOK X berlanjut, AYAT 71–84). Sondir batas: blok X-81 norm 2.491 untuk mentah 1122050–1124600.
- **Mushaf:** halaman **91**, rukuk **72**, hizb 9, rubʿ **36**, juz 5 berlanjut.
- Mishbah QS 4 tersedia di `mishbah2.txt` s.d. tengah 4:153 — rentang berikut aman.
- **Nomor D berikutnya: D-6370. Saksi ẓarf bebas berikutnya: 132.**

### §9.4 Keputusan koordinator atas pertanyaan terbuka (2026-12-02)

1. **F-334 = 40 DIKONFIRMASI (D-6350).** +4 pada 4:79 di dalam KOMENTAR Mishbah (satu larian 11-gram beruntun, rel 1164) — seperti +7 pada 4:66; metode terkunci tidak berubah, hasilnya berubah. Nilai 40 berlaku mulai rentang ini.
2. **Celah primer baru 3.097 kar dicatat TERPISAH, TIDAK digabung ke total blok VIII (D-6346).** Celah ini berada di KELOMPOK X (AYAT 76, pdftotext baris 19597–19642), sedangkan total 3.064 kar adalah celah primer **blok VIII** (KELOMPOK VIII) — menggabungkan dua blok berbeda akan merusak ketelusuran. Dicatat sebagai: "celah primer KELOMPOK X (AYAT 76): 3.097 kar". Total celah primer lintas blok kini 3.064 + 3.097 = 6.161 kar, dengan perincian per blok tetap terpisah.
3. **Perumusan celah terjemahan diadaptasi dan DIKONFIRMASI (D-6340).** tr77: "TIDAK ADA di mishbah2.txt (TIDAK ADA pula di pdftotext, baris 19565–19689)" — dicatat sebagai **celah terjemahan ganda** (hilang di kedua sumber), kategori tersendiri, bukan celah primer. Pembuka komentar 77 yang hilang berada di wilayah yang sama (baris 19597–19642) dan tercakup celah primer KELOMPOK X di atas.
4. **Folio: angka kerja tetap rantai ff (DRAF) (D-6339).** ff 506/509/512/513 vs seri jangkar 511/514/517/518; tanpa jangkar baru pada rentang ini ("51x" 0× di kedua sumber). Konflik D-6200 tetap butir metode/manusia terbuka.
5. **Asbab 4:80 Muqatil tetap TAHAN DRAF (D-6359).** Klaim formal Tahlili 4:80 (munafik menuduh Nabi mendekati syirik) TAHAN DRAF.
6. **AQC 4:77 dicatat; tidak ada tindakan (D-6312).** Normalisasi per-lokus pada kata 42 membenarkan aturan D-5839/D-6039; normalisasi satu-arah sisi AQC yang merusak kata 11 (*waātū*) adalah ilustrasi baru yang bersih untuk aturan itu — dicatat sebagai bukti pendukung, bukan butir baru.
7. **Mokhtasar 4:80 dicatat apa adanya; verifikasi silang dicatat sebagai butir mendatang (D-6355).** Redaksi "Kami mengutusmu semata-mata untuk mengawasinya dan menjaga amal perbuatannya" yang tampak bertentangan dengan matn dicatat dari sumber apa adanya; pengecekan ke sumber Mokhtasar lain adalah butir manusia mendatang, bukan pemblokir dossier.
8. **Ṭāghūt DRAF DIKONFIRMASI (D-6319).** *l-ṭāghūti* 4:76:12 DITAHAN mengikuti preseden D-1610 (2:256:12/2:257:13); akar sudah dikenal sejak *ṭughyān* 2:15:6.

### Catatan koreksi bertanggal (2026-12-02, dari §9.2 dossier 4:81–85, D-6409)
Klaim dossier ini "'51x' 0× di pdftotext baris 19565–20110" TIDAK LENGKAP: baris 19854/19896/19938 di wilayah itu memuat 521/522/523 dalam bentuk garbled ("*521,,", "\\\\522X", "1 523\"") — angka marginal seri +8 yang sama dengan seri marginal cetak (ff + 8) yang ditemukan pada 4:81–85. Pencarian pola bersih melewatkan bentuk garbled. Koreksi ini memperkuat bukti seri marginal dan dicatat di sini; tidak mengubah angka kerja folio (rantai ff, DRAF) maupun konflik D-6200 yang tetap terbuka.
