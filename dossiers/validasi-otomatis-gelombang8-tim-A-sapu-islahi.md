# Validasi Otomatis Gelombang 8 — Tim A: Sapu Pola Islahi "Analysis of the Discourse" Jilid 2/4/5/6 (2026-12-02)

**Selesai — proposal-only.** Tidak ada berkas lain yang diubah, tidak ada edit
prototipe, tanpa push GitHub, tanpa email, tanpa Agent37, tanpa penambahan
daftar ILL. Mandat pengguna 2026-12-01 22:03 PST (Gelombang 8 validasi
otomatis).

**Hasil utama: 7 usulan putusan sementara (A1–A7) — semuanya model sekuensial
Islahi baru, dari PDF lokal yang dibaca penuh ronde ini — plus 1 surah yang
dicatat saja (QS 33, §4) dan 0 surah terblokir (§5).** Bila ke-7 usulan
disetujui apa adanya: hero 157 → **164** (7 model baru, semuanya sekuensial,
tanpa pusat); hijau 92 → **99** (semuanya TERVALIDASI atribusi;
`validatedAttr` 42 → 49); DRAF tetap 63; SEBAGIAN TERVALIDASI tetap 2.
Tidak ada model DRAF lama yang naik status; tidak ada model yang dihapus;
tidak ada putusan yang dibalikkan. Dua dari tujuh usulan membawa
putusan-dalam-putusan (koreksi label cetak, §6): QS 23 (A4) dan QS 28 (A5).
QS 33 membawa satu temuan koreksi label yang sama jenisnya (§4) — dicatat
saja, bukan usulan model.

| Usulan | Objek | Rekomendasi |
|---|---|---|
| **A1** | QS 5 al-Ma'idah — Islahi (24 bagian) | **MASUK model baru** `maidahIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **A2** | QS 15 al-Hijr — Islahi (6 bagian) | **MASUK model baru** `hijrIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **A3** | QS 18 al-Kahf — Islahi (8 bagian) | **MASUK model baru** `kahfIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **A4** | QS 23 al-Mu'minun — Islahi (7 bagian) | **MASUK model baru** `muminunIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat — TAMBAHAN (bukan pengganti model yang ada), dengan koreksi label "(11-22)" → 12–22 |
| **A5** | QS 28 al-Qasas — Islahi (7 bagian) | **MASUK model baru** `qasasIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat, dengan koreksi label duplikat "(44-46)" kedua → 47–55 |
| **A6** | QS 32 as-Sajdah — Islahi (6 bagian) | **MASUK model baru** `sajdahIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **A7** | QS 34 Saba' — Islahi (8 bagian) | **MASUK model baru** `sabaIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| — | QS 33 al-Ahzab — Islahi (10 bagian) | **TIDAK diusulkan** (model utama Kiradoh sudah TERVALIDASI); isi Analysis dicatat di §4, termasuk temuan koreksi label "(43-62)" → 53–62 |
| — | Terblokir | **0 surah** (§5) |

Penomoran: §9A berakhir di butir 179 (Gelombang 7); usulan di sini memakai
nomor SEMENTARA A1–A7 sesuai brief koordinator (koordinator menetapkan nomor
§9A akhir, mulai 180). Kunci model (`*Islahi`) adalah usulan — builder wajib
memverifikasi terhadap artefak live sebelum menerapkan; bila kunci sudah
terpakai, pakai kunci lain dan catat. Ketujuh kunci diperiksa ronde ini
terhadap `standar-korpus.md`: tidak satu pun sudah dipakai (grep
`maidahIslahi|hijrIslahi|kahfIslahi|muminunIslahi|qasasIslahi|sajdahIslahi|sabaIslahi`
0 hasil).

## 0. Cara membaca laporan ini

- **"Dibaca penuh"** di sini berarti: berkas PDF jilid dibuka lewat
  `pdftotext -layout` lokal dan bagian "Analysis (of the Discourse / of the
  Meanings / —)"-nya dibaca sampai rentang tiap bagian terverifikasi terhadap
  jumlah ayat Tanzil (bukan hanya cuplikan pencarian). Kedelapan surah
  dibaca dengan cara ini; tiap entri §3–§4 mencatat jilid, halaman PDF,
  halaman cetak, dan jumlah baris ekstrak yang dibaca.
- **Model sekuensial ≠ model cincin.** Ke-7 usulan adalah pembagian
  bagian-bagian berurutan menurut Islahi (*Tadabbur-i Qur'an*, terj. Inggris
  Saleem, edisi yang sama dengan Gelombang 6–7 — item archive.org
  `tadabbur_eng` / `islahi_tadabbur_al_quran`). Tidak ada klaim pusat, tidak
  ada pasangan cermin; `pivotIndex: -1`.
- **Preseden label TERVALIDASI (atribusi) untuk model sekuensial:** Farahi QS 51
  (tujuh bagian, TERVALIDASI atribusi); Neuwirth QS 38 (tripartit,
  TERVALIDASI atribusi); kerangka tujuh kelompok + 41 pasangan Islahi
  (TERVALIDASI atribusi edisi Inggris); empat model Islahi Gelombang 6
  (§9A 142–145); 34 model Islahi Gelombang 7 (§9A 146–179). "TERVALIDASI" di
  sini berarti atribusi terverifikasi dari primer yang dibaca langsung, BUKAN
  kebenaran skema. Bila pengguna menilai satu saksi tafsir belum cukup untuk
  entri model baru, tiap usulan yang sama dapat masuk sebagai DRAF — alternatif
  itu dicatat di tiap usulan.
- **K4 dijaga:** tidak ada satu pun usulan yang bersandar pada Heavenly Order /
  AyahGuide / QuranClub saja. Tidak ada usulan yang memakai TafsirLab.
- **Caveat tombol UI Islahi (wajib di tiap usulan, lihat §9A 142):** data +
  MODEL_NAMES model Islahi Gelombang 6–7 masuk, TETAPI tombol pemilih model +
  kunci i18n `btn*Islahi` belum ditambahkan sehingga model-model itu belum
  dapat dipilih di UI. Penambahan tombol adalah perbaikan terpisah yang
  memerlukan persetujuan pengguna dan TIDAK dilakukan dalam gelombang ini.
  Ke-7 usulan di sini membawa caveat yang sama: **bila disetujui, yang masuk
  adalah lapisan data saja; tombol = perbaikan terpisah.**
- **Metode baca (dicatat jujur):** PDF lokal di
  `hidden_files/islahi-pdfs/` diekstrak dengan `pdftotext -layout` (tanpa
  unduhan baru, tanpa browser). Satu halaman PDF = satu chunk yang
  dipisahkan `\f` dalam hasil ekstraksi (jumlah `\f` = jumlah halaman PDF
  persis: vol. 2 = 524, vol. 4 = 546, vol. 5 = 580, vol. 6 = 536), sehingga
  halaman PDF tiap bagian Analysis dapat dipetakan secara eksak. Ubin tiap
  usulan diverifikasi secara programatik terhadap
  `hidden_files/tanzil/quran-uthmani-txt2.txt` (8/8 OK, §7). Silang tambahan:
  judul-judul bagian tafsir ("Section …: Verses (…)" di bawah Analysis)
  dicocokkan dengan label Analysis — hasilnya per surah di §3 (§7).
- **Terjemahan:** status terjemahan tiap usulan TIDAK diverifikasi ronde ini
  (tidak dibaca dari live). Builder yang menerapkan wajib menyatakan jujur di
  `modelNote`: iris dari terjemahan DRAF model yang ada bila tersedia
  (partisi tanpa kehilangan; tetap DRAF Kemenag 2019/Saheeh), atau kosongkan
  (`trans` kosong) bila tidak ada — seperti Gelombang 7 (14 diiris, 20 kosong).
  QS 5, 32, 34 tidak tercatat punya model apa pun, jadi hampir pasti
  terjemahannya kosong; QS 15, 18, 23, 28 punya model yang terjemahannya
  mungkin dapat diiris (keputusan builder, diverifikasi live).

## 1. Penetapan kandidat — status kini per surah

Dasar: `standar-korpus.md` §9A 142–179 (Gelombang 6–7: hero 157, hijau 92 =
50 `validated` + 42 `validatedAttr`, DRAF 63, SEBAGIAN 2) dan laporan
Gelombang 7 Tim B (§1, §3).

| Surah | Status kini di prototipe (per standar-korpus) | Usulan |
|---|---|---|
| QS 5 al-Ma'idah | Belum punya model apa pun (tidak tercatat di §9A) | A1 — model baru |
| QS 15 al-Hijr | Model `hijr` live, 13 segmen, pusat Section 8 43–50, `pivotIndex: 7`; skema DRAF, atribusi TERVALIDASI (§9A 50, Asnawi dkk. 2022) | A2 — model baru (tambahan) |
| QS 18 al-Kahf | Model cincin DRAF (pasangan D↔D′/B↔B′/C↔C′ DRAF, §9A 42); kaitan 18:1↔18:109–110 TERVALIDASI (§9A 2) | A3 — model baru (tambahan) |
| QS 23 al-Mu'minun | Model cincin Robinson DRAF; SEBAGIAN TERVALIDASI 5/8 segmen | A4 — model baru, **hanya tambahan** (bukan pengganti) |
| QS 28 al-Qasas | Model Y/P DRAF (§9A 38) | A5 — model baru (tambahan) |
| QS 32 as-Sajdah | Belum punya model apa pun (tidak tercatat di §9A) | A6 — model baru |
| QS 33 al-Ahzab | Model utama Skema 2 Kiradoh TERVALIDASI (§9A 17); Skema 1 + varian W–AK DRAF | — TIDAK disentuh (§4) |
| QS 34 Saba' | Belum punya model apa pun (tidak tercatat di §9A) | A7 — model baru |

## 2. Daftar berkas (PDF lokal, dibaca ronde ini)

Edisi: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem) —
jilid-jilid dari item archive.org `islahi_tadabbur_al_quran`, sama dengan yang
dipakai Gelombang 6–7. Semua berkas sudah ada lokal; tidak ada unduhan baru.

| Jilid | Berkas lokal | Hal. PDF | md5 | Surah yang dibaca |
|---|---|---|---|---|
| Vol. 2 (QS 3–5) | `_vol_2_sura_03_through_05.pdf` | 524 | `bd3d772bdaded8197e2eddde2ef758f9` | QS 5 |
| Vol. 4 (QS 10–19) | `_vol_4_sura_10_through_19.pdf` | 546 | `569e8ab44c6a43c315a85c74df3a0365` | QS 15, 18 |
| Vol. 5 (QS 20–29) | `_vol_5_sura_20_through_29.pdf` | 580 | `0cbbeca51da37a710331fb93d02ec4aa` | QS 23, 28 |
| Vol. 6 (QS 30–39) | `_vol_6_sura_30_through_39.pdf` | 536 | `200b3ca986bef58cd60619e68da93b20` | QS 32, 33, 34 |

Judul bagian Analysis bervariasi menurut jilid/surah ("Analysis of Meanings" /
"Analysis of the Discourse" / "Analysis" saja untuk QS 18) — semuanya bagian
yang sama fungsinya (pembagian wacana Islahi) dan semuanya dikutip apa adanya
di tiap entri. Tema tiap bagian diringkas dalam bahasa Indonesia dari teks
Islahi langsung; kutipan Inggris kunci dicantumkan bila menjadi bukti rentang.

## 3. Usulan per surah (A1–A7) — temuan + bukti + teks usulan putusan

### A1. QS 5 al-Ma'idah — 24 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah al-Mā’idah —
  Vol. 2, PDF hlm. 385–389, cetak hlm. 1–6. Dua tajuk "Analysis of Meanings":
  pendahuluan tematik 5 poin ("A perfunctory look at the contents of the
  sūrah reveals a few things") lalu analisis per ayat. Dibaca penuh: 266
  baris ekstrak (baris 23–288 berkas `qs05.txt`).
- 24 bagian (rentang + tema): (1) **1–5** penuhi perjanjian + syi'ar + makanan
  halal/haram + kesempurnaan agama; (2) **6–7** wudu dan tayamum; (3) **8–11**
  adil dan benar terhadap musuh; (4) **12–13** perjanjian Bani Israil;
  (5) **14** perjanjian Nasrani; (6) **15–16** cahaya dan kitab bagi Ahli Kitab;
  (7) **17–19** bantahan ketuhanan Isa; (8) **20–26** Bani Israil (tanah suci,
  penolakan masuk); (9) **27–31** dua putra Adam; (10) **32** kesucian satu jiwa;
  (11) **33–34** hukuman pemberontak/perampok; (12) **35–37** takwa dan balasan;
  (13) **38–40** hukuman pencuri; (14) **41–45** tipu daya Yahudi dan munafik +
  hukum Taurat; (15) **46–47** peringatan Nasrani (Injil); (16) **48–50** Qur'an
  sebagai hakim atas kitab sebelumnya; (17) **51–56** larangan berteman dengan
  Yahudi/Nasrani + terbongkarnya munafik; (18) **57–66** celaan munafik dan
  Yahudi (olok-olok, "tangan Allah terbelenggu", api perang); (19) **67–71**
  sampaikan kebenaran kepada Ahli Kitab + sejarah Yahudi; (20) **72–77**
  kekafiran Nasrani (trinitas); (21) **78–86** laknat Dawud dan Isa atas Bani
  Israil + pujian Nasrani yang jujur; (22) **87–105** hukum halal/haram, sumpah,
  khamr/judi, berburu saat ihram, Ka'bah, pertanyaan yang tak perlu;
  (23) **106–108** wasiat saat safar + saksi; (24) **109–120** penutup:
  kesaksian para rasul di Hari Kiamat + kesaksian Isa.
- Ubin: 5+2+4+2+1+2+3+7+5+1+2+3+3+5+2+3+6+10+5+6+9+19+3+12 = 120 = total
  Tanzil QS 5. **OK.**
- Silang tafsir: judul bagian tafsir mengelompokkan bagian-bagian Analysis
  secara konsisten (Section 1: 1–5; Section II: 6–11 = 6–7 + 8–11; Section
  III: 12–14 = 12–13 + 14; Section IV: 15–19 = 15–16 + 17–19).
- Catatan kelompok: "This is the last sūrah of the first chapter" — tidak ada
  kalimat pasangan eksplisit di bagian yang dibaca (pasangan 4↔5 sudah
  DITOLAK di dossier pasangan Islahi; tidak diklaim di sini).
- Status kini: QS 5 belum punya model apa pun di prototipe.

> **A1. QS 5 al-Ma'idah — model sekuensial Islahi (24 bagian) MASUK sebagai
> model baru `maidahIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 8 Tim A — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 180).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah al-Mā’idah — "Analysis of Meanings": 24 bagian — **dibaca penuh
> 2026-12-02** dari PDF lokal Vol. 2
> (`hidden_files/islahi-pdfs/_vol_2_sura_03_through_05.pdf`, PDF hlm.
> 385–389; md5 `bd3d772bdaded8197e2eddde2ef758f9`). 24 bagian: (1) 1–5 penuhi
> perjanjian + syi'ar + kesempurnaan agama; (2) 6–7 wudu/tayamum; (3) 8–11
> adil terhadap musuh; (4) 12–13 perjanjian Bani Israil; (5) 14 perjanjian
> Nasrani; (6) 15–16 cahaya bagi Ahli Kitab; (7) 17–19 bantahan ketuhanan Isa;
> (8) 20–26 Bani Israil; (9) 27–31 dua putra Adam; (10) 32 kesucian jiwa;
> (11) 33–34 hukuman pemberontak; (12) 35–37 takwa; (13) 38–40 hukuman
> pencuri; (14) 41–45 tipu Yahudi/munafik; (15) 46–47 peringatan Nasrani;
> (16) 48–50 Qur'an sebagai hakim; (17) 51–56 larangan berteman dengan
> Yahudi/Nasrani; (18) 57–66 celaan munafik dan Yahudi; (19) 67–71 sampaikan
> kebenaran kepada Ahli Kitab; (20) 72–77 kekafiran Nasrani; (21) 78–86
> laknat Dawud/Isa + pujian Nasrani yang jujur; (22) 87–105 hukum halal/haram,
> sumpah, khamr/judi, berburu saat ihram; (23) 106–108 wasiat saat safar;
> (24) 109–120 penutup (kesaksian para rasul + Isa). Model ini
> **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI
> (atribusi) mengikuti preseden model sekuensial: Farahi QS 51, Neuwirth
> QS 38, kerangka/pasangan Islahi, §9A 142–145 dan 146–179 — atribusi
> terverifikasi dari primer yang dibaca langsung, bukan kebenaran skema.
> **Tidak berubah:** tidak ada model QS 5 sebelumnya. **Alternatif:** masuk
> sebagai DRAF bila pengguna menilai satu saksi belum cukup. **Caveat
> tombol/UI:** lihat §0 — lapisan data saja; tombol = perbaikan terpisah
> (§9A 142). **Verifikasi pasca-penerapan (wajib):** kunci `maidahIslahi`
> 1×; 24 segmen dengan rentang di atas; hero 157 → 158 (bila hanya butir
> ini) / 164 (bila A1–A7 semua). **Status penerapan: BELUM DITERAPKAN —
> proposal-only.**

### A2. QS 15 al-Hijr — 6 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah al-Ḥijr —
  Vol. 4, PDF hlm. 267–268, cetak hlm. 3–4. "Analysis of Meanings". Dibaca
  penuh: 52 baris ekstrak (baris 31–82 berkas `qs15.txt`).
- Enam bagian: (1) **1–15** Qur'an bukti bagi dirinya sendiri; penolakan
  Quraisy, tuntutan malaikat (= keputusan azab), mukjizat pun takkan
  meyakinkan; (2) **16–25** tanda di alam (langit dan bintang, bumi dan
  hasilnya, angin dan hujan); (3) **26–48** penciptaan Adam + sikap Iblis,
  sebab kesesatan + nasib pengikut setan vs orang bertakwa; (4) **49–77**
  malaikat kepada Ibrahim + kehancuran kaum Lut (pelajaran dari permukiman
  yang terbalik); (5) **78–84** nasib kaum Syu'aib dan Salih; (6) **85–99**
  hiburan bagi Nabi: abaikan mereka, Qur'an cukup, sibukkan diri dengan
  tasbih dan salat.
- Ubin: 15+10+23+29+7+15 = 99 = total Tanzil QS 15. **OK.**
- Silang tafsir: Section I: 1–15; II: 16–25; III: 26–48; IV: 49–77;
  "Section IV" (sic — seharusnya V): 78–99 = 78–84 + 85–99. Rentang cocok
  persis; hanya penomoran bagian tafsir yang tergelincir (IV tertulis dua
  kali). Dicatat sebagai cacat penomoran, bukan cacat rentang.
- Catatan hubungan: tema = peringatan di akhir QS 14 yang "dilated upon in
  this sūrah"; tidak ada kalimat pasangan eksplisit.
- Status kini: QS 15 punya model `hijr` (13 segmen, pusat 43–50, skema DRAF,
  atribusi TERVALIDASI, §9A 50). Usulan ini model tambahan, tidak mengubah
  model itu.

> **A2. QS 15 al-Hijr — model sekuensial Islahi (6 bagian) MASUK sebagai model
> baru `hijrIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 8 Tim A — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 180).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah al-Ḥijr — "Analysis of Meanings": enam bagian — **dibaca penuh
> 2026-12-02** dari PDF lokal Vol. 4
> (`hidden_files/islahi-pdfs/_vol_4_sura_10_through_19.pdf`, PDF hlm.
> 267–268; md5 `569e8ab44c6a43c315a85c74df3a0365`). Enam bagian: (1) 1–15
> Qur'an bukti bagi dirinya sendiri; (2) 16–25 tanda di alam; (3) 26–48
> penciptaan Adam + sikap Iblis; (4) 49–77 malaikat kepada Ibrahim +
> kehancuran kaum Lut; (5) 78–84 nasib kaum Syu'aib dan Salih; (6) 85–99
> hiburan bagi Nabi (abaikan mereka, Qur'an cukup). Model ini
> **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI
> (atribusi) mengikuti preseden yang sama dengan A1. **Tidak berubah:**
> model `hijr` yang ada (pusat 43–50, skema DRAF) tidak berubah.
> **Alternatif:** masuk sebagai DRAF bila pengguna menilai satu saksi belum
> cukup. **Caveat tombol/UI:** lihat §0. **Verifikasi pasca-penerapan
> (wajib):** kunci `hijrIslahi` 1×; 6 segmen dengan rentang di atas; hero
> 157 → 158 / 164. **Status penerapan: BELUM DITERAPKAN — proposal-only.**

### A3. QS 18 al-Kahf — 8 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah al-Kahf —
  Vol. 4, PDF hlm. 435–438, cetak hlm. 1–4. Judul bagian hanya "Analysis"
  (tanpa "of the Meanings/Discourse" — ciri cetakan jilid ini). Dibaca penuh:
  124 baris ekstrak (baris 29–152 berkas `qs18.txt`).
- Delapan bagian: (1) **1–8** sabar — tugas Nabi hanya memberi peringatan dan
  kabar gembira; dunia akan tersingkap kepalsuannya; (2) **9–26** Ashabul Kahf
  sebagai teladan sabar bagi Nabi dan sahabat; (3) **27–31** perhatikan sahabat
  miskin yang beriman, abaikan pengejar dunia; (4) **32–49** perumpamaan dua
  pemilik kebun — dunia fana, hanya amal saleh yang kekal; (5) **50–59** kisah
  Adam–Iblis + peringatan bagi Quraisy yang sombong; (6) **60–82** perjalanan
  Musa — sabar atas hikmah Allah yang tak terjangkau ilmu terbatas;
  (7) **83–101** Zulkarnain sebagai pelajaran bagi penguasa yang mabuk
  kekuasaan; (8) **102–110** penutup: peringatan + tanda Allah tak terhitung
  (lautan jadi tinta pun tak cukup) + Nabi hanya manusia penerima wahyu.
- Ubin: 8+18+5+18+10+23+19+9 = 110 = total Tanzil QS 18. **OK.**
- Silang tafsir: Section 1: 1–8; II: 9–26; III: 27–31; IV: 32–44 dan 45–49
  (Analysis 32–49 dipecah dua di tafsir); V: 50–59. Konsisten.
- Catatan hubungan: seperti QS 17, Yahudi disingkap; "in this sūrah and in
  the next one – Sūrah Maryam – the Christians are exposed."
- Status kini: QS 18 punya model cincin DRAF; kaitan 18:1↔18:109–110
  TERVALIDASI. Usulan ini model tambahan; tidak mengubah model cincin dan
  tidak merembet ke pasangan D↔D′/B↔B′/C↔C′ yang tetap DRAF (§9A 42).

> **A3. QS 18 al-Kahf — model sekuensial Islahi (8 bagian) MASUK sebagai model
> baru `kahfIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 8 Tim A — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 180).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah al-Kahf — "Analysis": delapan bagian — **dibaca penuh 2026-12-02**
> dari PDF lokal Vol. 4 (PDF hlm. 435–438; md5
> `569e8ab44c6a43c315a85c74df3a0365`). Delapan bagian: (1) 1–8 sabar,
> peringatan + kabar gembira; (2) 9–26 Ashabul Kahf; (3) 27–31 perhatikan
> sahabat miskin; (4) 32–49 perumpamaan dua pemilik kebun; (5) 50–59 kisah
> Adam–Iblis; (6) 60–82 perjalanan Musa; (7) 83–101 Zulkarnain;
> (8) 102–110 penutup (peringatan + tanda tak terhitung). Model ini
> **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI
> (atribusi) mengikuti preseden yang sama dengan A1. **Tidak berubah:**
> model cincin QS 18 tetap DRAF; kaitan 18:1↔18:109–110 tetap TERVALIDASI;
> pasangan D↔D′/B↔B′/C↔C′ tetap DRAF. **Alternatif:** masuk sebagai DRAF
> bila pengguna menilai satu saksi belum cukup. **Caveat tombol/UI:** lihat
> §0. **Verifikasi pasca-penerapan (wajib):** kunci `kahfIslahi` 1×;
> 8 segmen dengan rentang di atas; hero 157 → 158 / 164. **Status penerapan:
> BELUM DITERAPKAN — proposal-only.**

### A4. QS 23 al-Mu'minun — 7 bagian, DIBACA PENUH → usulan (dengan koreksi label)

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah al-Mu’minūn —
  Vol. 5, PDF hlm. 236–237, cetak hlm. 1–2. "Analysis of Meanings". Dibaca
  penuh: 96 baris ekstrak (baris 54–149 berkas `qs23.txt`).
- Tujuh bagian: (1) **1–11** kabar gembira bagi mukmin + syarat-syaratnya
  (khusyuk, zakat, jaga kemaluan, amanah); (2) **12–22** kebangkitan
  dibuktikan lewat penciptaan manusia dan rezeki — lihat koreksi di bawah;
  (3) **23–50** kisah para nabi (Nuh, Musa, Harun, Isa) — pendustaan yang
  berulang, kemenangan rasul; (4) **51–67** agama para nabi satu, pengikut
  terpecah; nikmat dunia menipu; (5) **68–77** bantahan atas penentang +
  tuntutan azab; (6) **78–92** gunakan pendengaran/penglihatan/hati +
  bantahan atas pandangan yang bertentangan; (7) **93–118** penutup:
  berlindung dari azab, penyesalan di akhirat, timbangan amal, singkatnya
  dunia.
- **Koreksi yang didokumentasikan (bukan tebakan) — putusan-dalam-putusan:**
  label bagian 2 tertulis *"Verses (11-22)"*, padahal bagian 1 adalah 1–11 —
  ay. 11 tercakup dua kali (11+12+28+17+10+15+26 = 119 ≠ 118). Satu-satunya
  bacaan yang mengubin: **12–22**. Bukti ganda: (a) isi — ay. 11 ("mereka
  mewarisi Firdaus") adalah penutup rangkaian sifat mukmin 1–11, sedangkan
  ay. 12 ("Kami ciptakan manusia dari tanah") membuka tema penciptaan yang
  menjadi isi bagian 2; (b) judul bagian tafsir di bawah Analysis sendiri:
  "Section I: Verses (1-11)" lalu **"Section II: Verses (12-22)"**
  (PDF hlm. 243). Ini pola yang sama dengan koreksi Gelombang 7 B2
  ("(34-67)" → 34–57).
- Ubin (dengan koreksi): 11+11+28+17+10+15+26 = 118 = total Tanzil QS 23.
  **OK.**
- Silang tafsir: Section I: 1–11; II: 12–22; III: 33–50 (bagian 23–32,
  kisah Nuh, tidak punya judul bagian tersendiri — tercakup dalam
  Analysis 23–50); IV: 51–67; V: 69–92 (judul tertulis 69, bukan 68 —
  ay. 68 tidak tercakup judul tafsir; Analysis (68-77) sendiri eksplisit,
  dicatat sebagai cacat kecil judul tafsir, tidak mengubah ubin Analysis);
  "Section V" (sic — seharusnya VI): 93–118.
- Catatan pasangan: "This sūrah is the counterpart of the previous one:
  Sūrah al-Ḥajj" — mendukung lapisan pasangan 22↔23 yang sudah dikenal,
  bukan usulan baru.
- Status kini: QS 23 punya model cincin Robinson DRAF; SEBAGIAN TERVALIDASI
  5/8 segmen. **Usulan ini HANYA tambahan** (bukan pengganti model yang ada),
  sesuai batas brief.

> **A4. QS 23 al-Mu'minun — model sekuensial Islahi (7 bagian) MASUK sebagai
> model baru `muminunIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa
> pusat (DIAJUKAN 2026-12-02; Gelombang 8 Tim A — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 180).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah al-Mu’minūn — "Analysis of Meanings": tujuh bagian — **dibaca penuh
> 2026-12-02** dari PDF lokal Vol. 5
> (`hidden_files/islahi-pdfs/_vol_5_sura_20_through_29.pdf`, PDF hlm.
> 236–237; md5 `0cbbeca51da37a710331fb93d02ec4aa`). Tujuh bagian:
> (1) 1–11 kabar gembira bagi mukmin + syaratnya; (2) 12–22 kebangkitan
> lewat penciptaan manusia; (3) 23–50 kisah para nabi; (4) 51–67 agama para
> nabi satu, pengikut terpecah; (5) 68–77 bantahan atas penentang;
> (6) 78–92 gunakan fakultas + bantahan syirik; (7) 93–118 penutup
> (penyesalan, timbangan amal). **Koreksi:** label bagian 2 tertulis
> "(11-22)" — tumpang tindih dengan bagian 1 (1–11); dibaca 12–22,
> satu-satunya bacaan yang mengubin surah penuh, dikonfirmasi judul tafsir
> "Section II: Verses (12-22)". Model ini **sekuensial**: `pivotIndex: -1`,
> tanpa klaim pusat — **HANYA tambahan**, bukan pengganti model cincin
> Robinson yang ada. Label TERVALIDASI (atribusi) mengikuti preseden yang
> sama dengan A1. Catatan pasangan: Islahi menyatakan QS 23 pasangan QS 22.
> **Tidak berubah:** model cincin QS 23 tetap DRAF; SEBAGIAN TERVALIDASI 5/8
> tetap. **Alternatif:** masuk sebagai DRAF bila pengguna menilai satu saksi
> belum cukup — atau tunda butir ini bila pengguna menolak koreksi 12–22
> (maka QS 23 tetap tanpa model Islahi). **Caveat tombol/UI:** lihat §0.
> **Verifikasi pasca-penerapan (wajib):** kunci `muminunIslahi` 1×; 7 segmen
> dengan rentang di atas; hero 157 → 158 / 164. **Status penerapan: BELUM
> DITERAPKAN — proposal-only.**

### A5. QS 28 al-Qasas — 7 bagian, DIBACA PENUH → usulan (dengan koreksi label)

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Surah al-Qaṣaṣ —
  Vol. 5, PDF hlm. 515–516, cetak hlm. 1–2. "Analysis of the Discourse".
  Dibaca penuh: 32 baris ekstrak (baris 41–72 berkas `qs28.txt`) — Analysis
  QS 28 pendek dan padat (7 paragraf).
- Tujuh bagian: (1) **1–43** kisah Musa dari lahir hingga diberi Taurat;
  (2) **44–46** Nabi tidak menyaksikan kisah itu — wahyu sebagai nikmat dan
  kebangkitan syariat; (3) **47–55** tuntutan mukjizat Quraisy + pujian Ahli
  Kitab yang beriman — lihat koreksi di bawah; (4) **56–61** hiburan bagi Nabi
  + jawaban atas ketakutan kehilangan pengaruh politik/ekonomi bila menerima
  seruan; (5) **62–75** batilnya berhala dan pemberi syafaat; (6) **76–84**
  nasib Qarun (kapitalis Yahudi) — nikmat dikira hasil kemampuan sendiri;
  (7) **85–88** penutup: teguh, Allah penolong di setiap kesulitan.
- **Koreksi yang didokumentasikan (bukan tebakan) — putusan-dalam-putusan:**
  label bagian 3 tertulis *"Verses (44-46)"* — duplikat persis label bagian
  2. Tanpa koreksi, ayat 47–55 (9 ayat) tidak tercakup (43+3+3+6+14+9+4 = 82
  ≠ 88). Satu-satunya bacaan yang mengubin: **47–55**. Bukti ganda:
  (a) isi — bagian itu membahas tuntutan mukjizat "seperti yang ditunjukkan
  Musa" (QS 28:47–48) dan pujian bagi Ahli Kitab yang beriman (QS 28:52–55);
  (b) judul bagian tafsir di bawah Analysis: "Section 1: Verses (1-46)"
  (= 1–43 + 44–46) lalu **"Section II: Verses (47-61)"** (= 47–55 + 56–61)
  (PDF hlm. 547). Ini pola yang sama dengan koreksi Gelombang 7 B2.
- Ubin (dengan koreksi): 43+3+9+6+14+9+4 = 88 = total Tanzil QS 28. **OK.**
- Silang tafsir: Section 1: 1–46; II: 47–61; III: 62–75; IV: 76–84;
  V: 85–88. Konsisten penuh.
- Catatan pasangan: "This sūrah is the counterpart of Sūrah al-Naml, the
  previous sūrah" — mendukung lapisan pasangan 27↔28 yang sudah dikenal.
- Status kini: QS 28 punya model Y/P DRAF (§9A 38). Usulan ini model
  tambahan, tidak mengubah model itu.

> **A5. QS 28 al-Qasas — model sekuensial Islahi (7 bagian) MASUK sebagai
> model baru `qasasIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 8 Tim A — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 180).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Surah al-Qaṣaṣ — "Analysis of the Discourse": tujuh bagian — **dibaca
> penuh 2026-12-02** dari PDF lokal Vol. 5 (PDF hlm. 515–516; md5
> `0cbbeca51da37a710331fb93d02ec4aa`). Tujuh bagian: (1) 1–43 kisah Musa
> (lahir–Taurat); (2) 44–46 Nabi tidak menyaksikan kisah itu; (3) 47–55
> tuntutan mukjizat Quraisy + pujian Ahli Kitab yang beriman; (4) 56–61
> hiburan + jawaban ketakutan kehilangan pengaruh; (5) 62–75 batilnya
> berhala/syafaat; (6) 76–84 nasib Qarun; (7) 85–88 penutup (teguh, Allah
> penolong). **Koreksi:** label bagian 3 tertulis "(44-46)" — duplikat label
> bagian 2; dibaca 47–55, satu-satunya bacaan yang mengubin surah penuh,
> dikonfirmasi isi (28:47–48, 28:52–55) dan judul tafsir "Section II: Verses
> (47-61)". Model ini **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat.
> Label TERVALIDASI (atribusi) mengikuti preseden yang sama dengan A1.
> Catatan pasangan: Islahi menyatakan QS 28 pasangan QS 27. **Tidak
> berubah:** model Y/P QS 28 tetap DRAF. **Alternatif:** masuk sebagai DRAF
> bila pengguna menilai satu saksi belum cukup — atau tunda butir ini bila
> pengguna menolak koreksi 47–55 (maka QS 28 tetap tanpa model Islahi).
> **Caveat tombol/UI:** lihat §0. **Verifikasi pasca-penerapan (wajib):**
> kunci `qasasIslahi` 1×; 7 segmen dengan rentang di atas; hero 157 → 158 /
> 164. **Status penerapan: BELUM DITERAPKAN — proposal-only.**

### A6. QS 32 as-Sajdah — 6 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah Sajdah —
  Vol. 6, PDF hlm. 78–80, cetak hlm. 1–3. "Analysis of the Discourse".
  Dibaca penuh: 66 baris ekstrak (baris 34–99 berkas `qs32.txt`).
- Enam bagian: (1) **1–3** Qur'an adalah Kitab Allah, tanpa keraguan, untuk
  memberi peringatan; (2) **4–9** dunia bukan tempat senda gurau — Allah
  mengatur segalanya, menciptakan manusia dengan sebaik-baik sifat;
  (3) **10–14** bantahan atas pengingkar Hari Kiamat + pengakuan yang tak
  berguna; (4) **15–22** sifat orang beriman (sujud, tahajud, infak) vs
  pendurhaka (azab dunia sebagai peringatan); (5) **23–26** Musa dan Taurat
  sebagai teladan — kepemimpinan bagi yang sabar; (6) **27–30** ancaman bagi
  yang mengolok janji kemenangan ("kapan kemenangan itu?") — Nabi
  diperintah mengabaikan mereka dan menunggu.
- Ubin: 3+6+5+8+4+4 = 30 = total Tanzil QS 32. **OK.**
- Silang tafsir: Section I: 1–14 (= 1–3 + 4–9 + 10–14); II: 15–22;
  III: 23–30 (= 23–26 + 27–30). Konsisten.
- Catatan pasangan: "This sūrah is the counterpart of Sūrah Luqmān, the
  previous sūrah" — mendukung lapisan pasangan 31↔32 yang sudah dikenal.
- Status kini: QS 32 belum punya model apa pun di prototipe.

> **A6. QS 32 as-Sajdah — model sekuensial Islahi (6 bagian) MASUK sebagai
> model baru `sajdahIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa
> pusat (DIAJUKAN 2026-12-02; Gelombang 8 Tim A — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 180).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah Sajdah — "Analysis of the Discourse": enam bagian — **dibaca penuh
> 2026-12-02** dari PDF lokal Vol. 6
> (`hidden_files/islahi-pdfs/_vol_6_sura_30_through_39.pdf`, PDF hlm.
> 78–80; md5 `200b3ca986bef58cd60619e68da93b20`). Enam bagian: (1) 1–3
> Qur'an Kitab Allah tanpa keraguan; (2) 4–9 dunia diatur Allah, penciptaan
> manusia; (3) 10–14 bantahan pengingkar Hari Kiamat; (4) 15–22 sifat orang
> beriman vs pendurhaka; (5) 23–26 Musa dan Taurat sebagai teladan;
> (6) 27–30 ancaman bagi yang mengolok janji kemenangan. Model ini
> **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI
> (atribusi) mengikuti preseden yang sama dengan A1. Catatan pasangan:
> Islahi menyatakan QS 32 pasangan QS 31. **Tidak berubah:** tidak ada
> model QS 32 sebelumnya. **Alternatif:** masuk sebagai DRAF bila pengguna
> menilai satu saksi belum cukup. **Caveat tombol/UI:** lihat §0.
> **Verifikasi pasca-penerapan (wajib):** kunci `sajdahIslahi` 1×; 6 segmen
> dengan rentang di atas; hero 157 → 158 / 164. **Status penerapan: BELUM
> DITERAPKAN — proposal-only.**

### A7. QS 34 Saba' — 8 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah Sabā’ —
  Vol. 6, PDF hlm. 218–220, cetak hlm. 1–3. "Analysis of the Discourse"
  (didahului kalimat: "In the following paragraphs, the meanings encompassed
  by the discourse are concisely stated so that the sequence between all the
  parts of the sūrah and its central theme becomes evident"). Dibaca penuh:
  73 baris ekstrak (baris 26–98 berkas `qs34-actual.txt`).
- Delapan bagian: (1) **1–9** syukur hanya bagi Allah + kepastian akhirat;
  (2) **10–14** Dawud dan Sulaiman sebagai teladan syukur (nikmat tanpa
  sombong; setan tunduk pada yang taat); (3) **15–21** kaum Saba' — nikmat
  lalu kufur lalu azab; ramalan setan terpenuhi; (4) **22–27** bantahan syirik
  dan syafaat; serahkan urusan pada Allah; (5) **28–33** jawaban atas tuntutan
  melihat azab; (6) **34–39** kemewahan bukan bukti kemuliaan — nikmat adalah
  ujian syukur; (7) **40–43** malaikat berlepas dari penyembah di Hari
  Kiamat; (8) **44–54** penutup: nikmat Qur'an bagi yang belum mengenal
  kitab, ajakan merenung, ancaman penyesalan yang tak berpeluang.
- Ubin: 9+5+7+6+6+6+4+11 = 54 = total Tanzil QS 34. **OK.**
- Silang tafsir: Section I: 1–9; II: 10–21 (= 10–14 + 15–21); III: 22–27;
  IV: 28–39 (= 28–33 + 34–39). Konsisten.
- Catatan kelompok/pasangan: surah pertama kelompok kelima Islahi (Sabā’
  s.d. Ḥujurāt; 13 pertama Makki, 3 terakhir Madani); pendahuluan QS 35
  menyatakan "This sūrah forms a pair with Sūrah Sabā’, the previous sūrah"
  — mendukung lapisan pasangan 34↔35 yang sudah dikenal.
- Status kini: QS 34 belum punya model apa pun di prototipe.

> **A7. QS 34 Saba' — model sekuensial Islahi (8 bagian) MASUK sebagai model
> baru `sabaIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 8 Tim A — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 180).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah Sabā’ — "Analysis of the Discourse": delapan bagian — **dibaca
> penuh 2026-12-02** dari PDF lokal Vol. 6 (PDF hlm. 218–220; md5
> `200b3ca986bef58cd60619e68da93b20`). Delapan bagian: (1) 1–9 syukur hanya
> bagi Allah + kepastian akhirat; (2) 10–14 Dawud dan Sulaiman teladan
> syukur; (3) 15–21 kaum Saba' (nikmat–kufur–azab); (4) 22–27 bantahan
> syirik/syafaat; (5) 28–33 jawaban atas tuntutan melihat azab; (6) 34–39
> kemewahan bukan bukti kemuliaan; (7) 40–43 malaikat berlepas dari
> penyembah; (8) 44–54 penutup (nikmat Qur'an, ajakan merenung). Model ini
> **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI
> (atribusi) mengikuti preseden yang sama dengan A1. Catatan pasangan:
> Islahi menyatakan QS 35 pasangan QS 34 (dari sisi QS 35). **Tidak
> berubah:** tidak ada model QS 34 sebelumnya. **Alternatif:** masuk sebagai
> DRAF bila pengguna menilai satu saksi belum cukup. **Caveat tombol/UI:**
> lihat §0. **Verifikasi pasca-penerapan (wajib):** kunci `sabaIslahi` 1×;
> 8 segmen dengan rentang di atas; hero 157 → 158 / 164. **Status penerapan:
> BELUM DITERAPKAN — proposal-only.**

## 4. QS 33 al-Ahzab — DICATAT SAJA (tidak diusulkan)

Batas brief: model utama QS 33 (Skema 2 Kiradoh) sudah TERVALIDASI — jangan
usulkan model baru. Yang berikut ini hanya catatan atas apa yang dikatakan
Islahi, untuk arsip lab.

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah al-Aḥzāb —
  Vol. 6, PDF hlm. 106–110, cetak hlm. 1–5. "Analysis of the Discourse".
  Dibaca penuh: 156 baris ekstrak (baris 41–196 berkas `qs33.txt`).
- Sepuluh bagian menurut label: (1) **1–3** sampaikan wahyu tanpa peduli
  celaan munafik; (2) **4–6** reformasi zihar dan anak angkat; istri Nabi
  adalah ibu orang beriman; (3) **7–8** janji para nabi; (4) **9–27** Perang
  Khandaq — pertolongan Allah atas Madinah; (5) **28–35** istri-istri Nabi
  dan tanggung jawab status mereka; (6) **36–40** pernikahan Zaid–Zainab;
  (7) **41–48** zikir + Nabi sebagai saksi dan pelita; (8) **49–52** hukum
  istri-istri Nabi; (9) **53–62** adab rumah Nabi, hijab, peringatan munafik
  — lihat koreksi di bawah; (10) **63–73** penutup: Hari Kiamat + amanah
  manusia.
- **Temuan koreksi label (dicatat, bukan usulan):** label bagian 9 tertulis
  *"Verses (43-62)"* — mustahil, karena bagian 8 sudah 49–52 (tumpang tindih
  43–52). Isi bagian itu memastikan 53–62: "People are stopped from
  entering the house of the Prophet (sws) without asking permission"
  (= 33:53), istri menutup diri saat keluar (= 33:59), peringatan terakhir
  bagi munafik + pengusiran (= 33:60–62). Judul bagian tafsir mengonfirmasi:
  "Section V: Verses (49-52)" lalu **"Section VI: Verses (53-62)"**
  (PDF hlm. 192). Dengan koreksi: 3+3+2+19+8+5+8+4+10+11 = 73 = total
  Tanzil QS 33. **OK (dengan koreksi).** Bila suatu saat lab memutuskan
  mencatat model Islahi QS 33 sebagai varian tambahan, koreksi ini adalah
  putusan-dalam-putusan yang harus diputuskan pengguna terlebih dahulu —
  ronde ini TIDAK mengusulkannya.
- Silang tafsir: Section I: 1–8 (= 1–3 + 4–6 + 7–8); II: 9–27; III: 28–35;
  IV: 36–48 (= 36–40 + 41–48); V: 49–52; VI: 53–62; "Section VI" (sic —
  seharusnya VII): 63–73. Rentang konsisten; hanya penomoran bagian tafsir
  yang tergelincir (VI tertulis dua kali).
- Catatan kelompok: surah terakhir kelompok yang bermula dari al-Furqan
  (kelompok yang memvalidasi kenabian dan Qur'an); tidak ada kalimat
  pasangan eksplisit di bagian yang dibaca.
- **Tidak ada usulan model untuk QS 33. Tidak ada perubahan status.**

## 5. Terblokir — 0 surah

Tidak ada surah yang terblokir ronde ini. Kedelapan surah tugas (QS 5, 15,
18, 23, 28, 32, 33, 34) semuanya punya bagian Analysis bernomor ayat di
jilidnya masing-masing dan semuanya dibaca penuh dari PDF lokal
(`pdftotext -layout`; rute yang sama untuk semua — tidak perlu rute
alternatif archive.org, karena berkas lokal sudah memadai dan teksnya
terbaca). QS 33 bukan "terblokir" — ia dikecualikan oleh desain (batas
brief), bukan karena sumbernya tidak memberi pembagian.

## 6. Putusan-dalam-putusan (bagian dari persetujuan batch)

Tiga koreksi label cetak — semuanya didokumentasikan dengan dua bukti
independen (isi ayat + judul bagian tafsir Islahi sendiri), pola yang sama
dengan koreksi Gelombang 7 B2 ("(34-67)" → 34–57), B17 (gabung ay. 24),
B20, dan putusan §9A 148/159/163/166/169:

| # | Surah | Label tertulis | Dibaca | Bukti |
|---|---|---|---|---|
| 1 | QS 23 (A4) | "(11-22)" — tumpang tindih ay. 11 dengan bagian 1 (1–11) | **12–22** | Isi (ay. 11 penutup sifat mukmin; ay. 12 buka tema penciptaan) + tafsir "Section II: Verses (12-22)" (PDF hlm. 243) |
| 2 | QS 28 (A5) | "(44-46)" kedua — duplikat label bagian 2; ay. 47–55 tak tercakup | **47–55** | Isi (28:47–48 tuntutan mukjizat; 28:52–55 Ahli Kitab beriman) + tafsir "Section II: Verses (47-61)" (PDF hlm. 547) |
| 3 | QS 33 (§4, temuan saja) | "(43-62)" — tumpang tindih 43–52 dengan bagian 8 (49–52) | **53–62** | Isi (33:53 adab rumah Nabi; 33:59 hijab; 33:60–62 munafik) + tafsir "Section VI: Verses (53-62)" (PDF hlm. 192) |

Bila pengguna menolak koreksi #1, butir A4 gugur (QS 23 tetap tanpa model
Islahi). Bila menolak koreksi #2, butir A5 gugur. Koreksi #3 tidak
menggugurkan apa pun karena QS 33 tidak diusulkan — ia hanya temuan arsip.

Cacat kecil lain yang dicatat jujur (tidak memengaruhi ubin, tidak butuh
putusan): judul tafsir QS 23 "Section V: Verses (69-92)" — ay. 68 tidak
tercakup judul itu (Analysis (68-77) sendiri eksplisit); penomoran bagian
tafsir tergelincir di QS 15 ("Section IV" dua kali), QS 23 ("Section V" dua
kali), QS 33 ("Section VI" dua kali); judul Analysis QS 18 hanya "Analysis".

## 7. Verifikasi pengubinan (§7)

Dihitung programatik dari `hidden_files/tanzil/quran-uthmani-txt2.txt`
(jumlah ayat per surah) dan rentang tiap usulan (dengan koreksi §6):

| Surah | Segmen | Jumlah ayat (ubin) | Tanzil | Kontigu (tanpa celah/tumpang) |
|---|---|---|---|---|
| QS 5 | 24 | 120 | 120 | OK |
| QS 15 | 6 | 99 | 99 | OK |
| QS 18 | 8 | 110 | 110 | OK |
| QS 23 | 7 | 118 | 118 | OK (dengan koreksi 12–22) |
| QS 28 | 7 | 88 | 88 | OK (dengan koreksi 47–55) |
| QS 32 | 6 | 30 | 30 | OK |
| QS 33 | 10 | 73 | 73 | OK (dengan koreksi 53–62; temuan saja) |
| QS 34 | 8 | 54 | 54 | OK |
| **Total** | **76** | **692** | **692** | **8/8 OK** |

Silang judul bagian tafsir (di bawah tiap Analysis) cocok dengan label
Analysis di semua surah — pengelompokan yang lebih kasar (beberapa bagian
Analysis digabung dalam satu judul tafsir) konsisten di QS 5, 15, 18, 23,
28, 32, 33, 34; rincian per surah di §3–§4.

## 8. Dampak angka bila A1–A7 disetujui semua apa adanya

- Hero: 157 → **164 model** (+7, semuanya sekuensial Islahi baru).
- Hijau: 92 → **99** (50 `validated` + 49 `validatedAttr`).
- DRAF: tetap 63. SEBAGIAN TERVALIDASI: tetap 2 (Nur 6/8, Mu'minun 5/8).
- RING_FOR_SURAH: tidak berubah (76 kunci) — tidak ada model cincin baru.
- Model Islahi tanpa tombol UI menjadi 45 (38 dari Gelombang 6–7 + 7 dari
  gelombang ini) — caveat §0 tetap berlaku sampai perbaikan tombol
  disetujui terpisah.
- Tidak ada model lama yang berubah status; tidak ada model yang dihapus.

## 9. Batasan dan yang tidak dilakukan

- Proposal-only: tidak ada edit prototipe, tanpa push GitHub, tanpa email,
  tanpa Agent37, tanpa penambahan daftar ILL, tanpa akses ulang berkas lain.
- QS 33 tidak diusulkan (batas brief) — hanya §4.
- QS 23 hanya sebagai tambahan (batas brief) — bukan pengganti model
  Robinson yang ada.
- Tidak dipakai: AlQuranCloud/quran-uthmani; tidak ada salinan tatweel dari
  Quran.com; Arab (bila dikutip di laporan ini) tidak dikutip dari sumber
  Arab — semua kutipan di atas adalah terjemahan Inggris Islahi (Saleem).
- Sumber gratis/legal saja: PDF lokal dari item archive.org yang sama dengan
  Gelombang 6–7; tidak ada unduhan baru ronde ini.
- Keterbatasan yang dicatat jujur: (a) status terjemahan tiap usulan tidak
  diverifikasi dari live (§0); (b) koreksi label §6 bertumpu pada isi +
  judul tafsir Islahi sendiri — bila pengguna menolak satu koreksi, butir
  terkait gugur (alternatif dicatat di teks usulan); (c) "status kini"
  per surah (§1) diambil dari standar-korpus §9A, bukan dari pembacaan live
  artefak ronde ini — builder wajib memverifikasi kunci dan jangkar live
  sebelum menerapkan.
