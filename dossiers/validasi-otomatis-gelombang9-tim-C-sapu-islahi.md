# Validasi Otomatis Gelombang 9 — Tim C: Sapu Pola Islahi "Analysis (of the Discourse / of the Meanings / —)" Jilid 6/7 (2026-12-02)

**Selesai — proposal-only.** Tidak ada berkas lain yang diubah, tidak ada edit
prototipe, tanpa push GitHub, tanpa email, tanpa Agent37, tanpa penambahan
daftar ILL, tanpa live browser. Mandat koordinator Gelombang 9 (2026-12-02).

**Hasil utama: 11 usulan putusan sementara (C1–C11) — semuanya model
sekuensial Islahi baru, dari PDF lokal yang dibaca penuh ronde ini — plus
0 surah terblokir (§5).** Bila ke-11 usulan disetujui apa adanya: hero 165 →
**176** (11 model baru, semuanya sekuensial, tanpa pusat); hijau 100 → **111**
(semuanya TERVALIDASI atribusi; `validatedAttr` 50 → 61); DRAF tetap 63;
SEBAGIAN TERVALIDASI tetap 2. Tidak ada model DRAF lama yang naik status;
tidak ada model yang dihapus; tidak ada putusan yang dibalikkan. Tiga dari
sebelas usulan membawa putusan-dalam-putusan (koreksi label cetak, §6):
QS 31 (C2), QS 36 (C4), dan QS 38 (C6).

| Usulan | Objek | Rekomendasi |
|---|---|---|
| **C1** | QS 30 ar-Rum — Islahi (5 bagian) | **MASUK model baru** `rumIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **C2** | QS 31 Luqman — Islahi (5 bagian) | **MASUK model baru** `luqmanIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat — dengan koreksi label "(9-12)" → 12–19 |
| **C3** | QS 35 Fatir — Islahi (8 bagian) | **MASUK model baru** `fatirIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **C4** | QS 36 Yasin — Islahi (7 bagian) | **MASUK model baru** `yasinIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat — dengan koreksi label "(23-44)" → 33–44 |
| **C5** | QS 37 as-Saffat — Islahi (6 bagian) | **MASUK model baru** `saffatIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **C6** | QS 38 Sad — Islahi (8 bagian) | **MASUK model baru** `sadIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat — TAMBAHAN (bukan pengganti model utama Neuwirth), dengan koreksi label "(17-29)" → 27–29 |
| **C7** | QS 39 az-Zumar — Islahi (7 bagian) | **MASUK model baru** `zumarIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **C8** | QS 40 Ghafir — Islahi (7 bagian) | **MASUK model baru** `ghafirIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **C9** | QS 41 Fussilat — Islahi (12 bagian) | **MASUK model baru** `fussilatIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **C10** | QS 42 asy-Syura — Islahi (6 bagian) | **MASUK model baru** `shuraIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **C11** | QS 50 Qaf — Islahi (7 bagian) | **MASUK model baru** `qafIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat — TAMBAHAN (bukan pengganti model utama Farrin App. A) |
| — | Terblokir | **0 surah** (§5) |

Penomoran: §9A berakhir di butir 187 (Gelombang 8, disetujui dan diterapkan
2026-12-02 13:50 PST); usulan di sini memakai nomor SEMENTARA C1–C11 sesuai
brief koordinator (koordinator menetapkan nomor §9A akhir, mulai 188). Kunci
model (`*Islahi`) adalah usulan — builder wajib memverifikasi terhadap
artefak live sebelum menerapkan; bila kunci sudah terpakai, pakai kunci lain
dan catat. Kesebelas kunci diperiksa ronde ini terhadap `standar-korpus.md`
DAN `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` dengan
batas kata: **0× di kedua berkas**. Catatan pemeriksaan: hit mentah `qafIslahi`
6× di `index.html` semuanya adalah substring dari `ahqafIslahi` (QS 46,
Gelombang 7); `fathIslahi` memang sudah terpakai untuk QS 48 (§9A 152) dan
TIDAK dipakai untuk QS 50 — sesuai brief, QS 50 memakai `qafIslahi`.

## 0. Cara membaca laporan ini

- **"Dibaca penuh"** di sini berarti: berkas PDF jilid dibuka lewat
  `pdftotext -layout` lokal dan bagian "Analysis (of the Discourse / of the
  Meanings / —)"-nya dibaca sampai rentang tiap bagian terverifikasi terhadap
  jumlah ayat Tanzil (bukan hanya cuplikan pencarian). Kesebelas surah
  dibaca dengan cara ini; tiap entri §3 mencatat jilid, halaman PDF, halaman
  cetak, dan jumlah baris ekstrak bagian Analysis yang dibaca.
- **Model sekuensial ≠ model cincin.** Ke-11 usulan adalah pembagian
  bagian-bagian berurutan menurut Islahi (*Tadabbur-i Qur'an*, terj. Inggris
  Saleem, edisi yang sama dengan Gelombang 6–8 — item archive.org
  `islahi_tadabbur_al_quran`). Tidak ada klaim pusat, tidak ada pasangan
  cermin; `pivotIndex: -1`.
- **Preseden label TERVALIDASI (atribusi) untuk model sekuensial:** Farahi QS 51
  (tujuh bagian, TERVALIDASI atribusi); Neuwirth QS 38 (tripartit,
  TERVALIDASI atribusi); kerangka tujuh kelompok + 41 pasangan Islahi
  (TERVALIDASI atribusi edisi Inggris); empat model Islahi Gelombang 6
  (§9A 142–145); 34 model Islahi Gelombang 7 (§9A 146–179); 7 model Islahi
  Gelombang 8 (§9A 180–186). "TERVALIDASI" di sini berarti atribusi
  terverifikasi dari primer yang dibaca langsung, BUKAN kebenaran skema.
  Bila pengguna menilai satu saksi tafsir belum cukup untuk entri model
  baru, tiap usulan yang sama dapat masuk sebagai DRAF — alternatif itu
  dicatat di tiap usulan.
- **K4 dijaga:** tidak ada satu pun usulan yang bersandar pada Heavenly Order /
  AyahGuide / QuranClub saja. Tidak ada usulan yang memakai TafsirLab.
  Arab yang dikutip untuk bukti koreksi (§6) hanya dari Tanzil
  (`hidden_files/tanzil/quran-uthmani-txt2.txt`); semua kutipan lain adalah
  terjemahan Inggris Islahi (Saleem).
- **Caveat tombol UI Islahi (wajib di tiap usulan, lihat §9A 142):** data +
  MODEL_NAMES model Islahi Gelombang 6–8 masuk, TETAPI tombol pemilih model +
  kunci i18n `btn*Islahi` belum ditambahkan sehingga model-model itu belum
  dapat dipilih di UI. Penambahan tombol adalah perbaikan terpisah yang
  memerlukan persetujuan pengguna dan TIDAK dilakukan dalam gelombang ini.
  Ke-11 usulan di sini membawa caveat yang sama: **bila disetujui, yang masuk
  adalah lapisan data saja; tombol = perbaikan terpisah.**
- **Metode baca (dicatat jujur):** PDF lokal di
  `hidden_files/islahi-pdfs/` diekstrak dengan `pdftotext -layout` (tanpa
  unduhan baru, tanpa browser). Satu halaman PDF = satu chunk yang
  dipisahkan `\f` dalam hasil ekstraksi (jumlah `\f` = jumlah halaman PDF
  persis: vol. 6 = 536, vol. 7 = 524), sehingga halaman PDF tiap bagian
  Analysis dapat dipetakan secara eksak. Ubin tiap usulan diverifikasi secara
  programatik terhadap
  `hidden_files/tanzil/quran-uthmani-txt2.txt` (11/11 OK, §7). Silang
  tambahan: judul-judul bagian tafsir ("Section …: Verses (…)" di bawah
  Analysis) dicocokkan dengan label Analysis — hasilnya per surah di §3 (§7).
- **Status kini per surah (§1) diverifikasi dari artefak live ronde ini**
  (pencarian kunci di `RING_MODELS`, `MODEL_NAMES`, tombol, dan
  `RING_FOR_SURAH` pada `index.html`), BUKAN hanya dari standar-korpus —
  pelajaran dari koreksi Gelombang 8 (§9A 185–186: laporan sintesis
  Gelombang 8 sempat menyatakan QS 32/34 belum punya model, padahal model
  live `sajdah`/`saba` sudah ada).
- **Terjemahan:** status terjemahan tiap usulan TIDAK diverifikasi ronde ini
  (tidak dibaca dari live). Builder yang menerapkan wajib menyatakan jujur di
  `modelNote`: iris dari terjemahan DRAF model yang ada bila tersedia
  (partisi tanpa kehilangan; tetap DRAF Kemenag 2019/Saheeh), atau kosongkan
  (`trans` kosong) bila tidak ada — seperti Gelombang 7 (14 diiris, 20 kosong)
  dan Gelombang 8. QS 30, 31, 35, 36, 37, 39, 40, 41, 42 tidak tercatat punya
  model apa pun, jadi hampir pasti terjemahannya kosong; QS 38 dan QS 50
  punya model yang terjemahannya mungkin dapat diiris (keputusan builder,
  diverifikasi live).

## 1. Penetapan kandidat — status kini per surah

Dasar: `standar-korpus.md` §9A 142–187 (Gelombang 6–8: hero 165, hijau 100 =
50 `validated` + 50 `validatedAttr`, DRAF 63, SEBAGIAN 2) dan pembacaan live
artefak ronde ini (§0).

| Surah | Status kini di prototipe (verifikasi live ronde ini) | Usulan |
|---|---|---|
| QS 30 ar-Rum | Belum punya model apa pun (tidak ada kunci, MODEL_NAMES, tombol, atau RING_FOR_SURAH) | C1 — model baru |
| QS 31 Luqman | Belum punya model apa pun | C2 — model baru |
| QS 35 Fatir | Belum punya model apa pun | C3 — model baru |
| QS 36 Yasin | Belum punya model apa pun | C4 — model baru |
| QS 37 as-Saffat | Belum punya model apa pun | C5 — model baru |
| QS 38 Sad | Model utama tripartit Neuwirth TERVALIDASI (atribusi), kunci `sad`, tombol `btnSad` ada; RING_FOR_SURAH[38] tidak terisi | C6 — model baru (tambahan) |
| QS 39 az-Zumar | Belum punya model apa pun | C7 — model baru |
| QS 40 Ghafir | Belum punya model apa pun | C8 — model baru |
| QS 41 Fussilat | Belum punya model apa pun | C9 — model baru |
| QS 42 asy-Syura | Belum punya model apa pun; Lapisan 7 (19↔42) tetap DRAF — tidak disentuh | C10 — model baru |
| QS 50 Qaf | Model `qaf` live (tripartit Farrin App. A, TERVALIDASI; RING_FOR_SURAH[50] = `qaf`) | C11 — model baru (tambahan) |

## 2. Daftar berkas (PDF lokal, dibaca ronde ini)

Edisi: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem) —
jilid-jilid dari item archive.org `islahi_tadabbur_al_quran`, sama dengan yang
dipakai Gelombang 6–8. Semua berkas sudah ada lokal; tidak ada unduhan baru.

| Jilid | Berkas lokal | Hal. PDF | md5 | Surah yang dibaca |
|---|---|---|---|---|
| Vol. 6 (QS 30–39) | `_vol_6_sura_30_through_39.pdf` | 536 | `200b3ca986bef58cd60619e68da93b20` | QS 30, 31, 35, 36, 37, 38, 39 |
| Vol. 7 (QS 40–51) | `_vol_7_sura_40_through_51.pdf` | 524 | `5b6c1d1663fb6f2952f956c4a48ce9e3` | QS 40, 41, 42, 50 |

Judul bagian Analysis bervariasi menurut surah ("Analysis of the Discourse" /
"Analysis of the Sūrah" untuk QS 31) — semuanya bagian yang sama fungsinya
(pembagian wacana Islahi) dan semuanya dikutip apa adanya di tiap entri.
Tema tiap bagian diringkas dalam bahasa Indonesia dari teks Islahi langsung;
kutipan Inggris kunci dicantumkan bila menjadi bukti rentang. Penomoran
halaman cetak: Vol. 6 memakai penomoran per-surah (tiap surah mulai dari
hlm. 1); Vol. 7 memakai penomoran kontinu sejilid (hlm. cetak = hlm. PDF).

## 3. Usulan per surah (C1–C11) — temuan + bukti + teks usulan putusan

### C1. QS 30 ar-Rum — 5 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah al-Rūm —
  Vol. 6, PDF hlm. 2, cetak hlm. 2. "Analysis of the Discourse". Dibaca
  penuh: 88 baris ekstrak bagian Analysis (baris 6–93 berkas `qs30.txt`).
- Lima bagian: (1) **1–7** kemenangan Romawi atas Majusi — naik-turun bangsa
  menurut sunnah Allah yang adil, bukan kejadian kebetulan; (2) **8–18**
  dunia bukan tempat senda gurau — penciptanya pasti mendatangkan Hari
  Pembalasan; mukmin berhasil, kafir merugi; tasbih siang-malam; (3) **19–29**
  argumen dari dunia dalam dan luar manusia untuk tauhid dan akhirat;
  (4) **30–45** teguh pada agama fitrah (salat, zakat); peringatan bagi yang
  menyeleweng; Nabi sabar menanti keputusan Allah; (5) **46–60** argumen
  historis janji pertolongan Allah; Qur'an cukup bagi yang berakal; yang
  keras kepala takkan yakin walau dengan mukjizat.
- Ubin: 7+11+11+16+15 = 60 = total Tanzil QS 30. **OK.**
- Silang tafsir: Section II: 19–29 (= Analysis 3, persis); Section III:
  30–39 dan Section IV: 40–60 — keduanya memotong batas Analysis 4/5
  (39/40 vs 45/46). Judul "Section I" tidak ditemukan dalam ekstraksi
  (tafsir 1–18 dimulai langsung dengan teks Arab/terjemahan). Silang ini
  SEBAGIAN: label Analysis mengubin persis dan eksplisit, dicatat jujur —
  bukan cacat rentang, melainkan pengelompokan tafsir yang berbeda satu
  batas.
- Catatan pasangan: "This sūrah is the counterpart of the previous sūrah:
  al-‘Ankabūt" — mendukung lapisan pasangan 29↔30 yang sudah dikenal,
  bukan usulan baru.
- Status kini: QS 30 belum punya model apa pun di prototipe (verifikasi live
  ronde ini).

> **C1. QS 30 ar-Rum — model sekuensial Islahi (5 bagian) MASUK sebagai model
> baru `rumIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 9 Tim C — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah al-Rūm — "Analysis of the Discourse": lima bagian — **dibaca penuh
> 2026-12-02** dari PDF lokal Vol. 6
> (`hidden_files/islahi-pdfs/_vol_6_sura_30_through_39.pdf`, PDF hlm. 2;
> md5 `200b3ca986bef58cd60619e68da93b20`). Lima bagian: (1) 1–7 kemenangan
> Romawi — naik-turun bangsa menurut sunnah Allah; (2) 8–18 dunia bukan
> tempat senda gurau, Hari Pembalasan pasti; (3) 19–29 argumen tauhid dan
> akhirat dari dalam/luar manusia; (4) 30–45 teguh pada agama fitrah;
> (5) 46–60 argumen historis janji pertolongan Allah. Model ini
> **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI
> (atribusi) mengikuti preseden model sekuensial: Farahi QS 51, Neuwirth
> QS 38, kerangka/pasangan Islahi, §9A 142–145, 146–179, dan 180–186 —
> atribusi terverifikasi dari primer yang dibaca langsung, bukan kebenaran
> skema. Catatan pasangan: Islahi menyatakan QS 30 pasangan QS 29.
> **Tidak berubah:** tidak ada model QS 30 sebelumnya. **Alternatif:** masuk
> sebagai DRAF bila pengguna menilai satu saksi belum cukup. **Caveat
> tombol/UI:** lihat §0 — lapisan data saja; tombol = perbaikan terpisah
> (§9A 142). **Verifikasi pasca-penerapan (wajib):** kunci `rumIslahi` 1×;
> 5 segmen dengan rentang di atas; hero 165 → 166 (bila hanya butir ini) /
> 176 (bila C1–C11 semua). **Status penerapan: BELUM DITERAPKAN —
> proposal-only.**

### C2. QS 31 Luqman — 5 bagian, DIBACA PENUH → usulan (dengan koreksi label)

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah Luqmān —
  Vol. 6, PDF hlm. 43–45, cetak hlm. 2–4. Judul bagian "Analysis of the
  Sūrah". Dibaca penuh: 73 baris ekstrak bagian Analysis (baris 29–101
  berkas `qs31.txt`).
- Lima bagian: (1) **1–11** Kitab penuh hikmah — yang mengambil manfaat vs
  yang berpaling pada omong kosong; (2) **12–19** nasihat Luqman — akal
  sehat selaras dengan Qur'an — lihat koreksi di bawah; (3) **20–24** nikmat
  lahir-batin dari Allah; bantahan atas yang mendebat tauhid tanpa ilmu;
  (4) **25–30** bantahan atas penentang — mereka mengakui Allah Pencipta,
  mengapa menyembah selain-Nya; tanda kekuasaan tak terhitung; (5) **31–34**
  peringatan — sabar dalam kesulitan, syukur dalam kelapangan; ilmu Hari
  Kiamat hanya pada Allah.
- **Koreksi yang didokumentasikan (bukan tebakan) — putusan-dalam-putusan:**
  label bagian 2 tertulis *"Verses (9-12)"*, padahal bagian 1 adalah 1–11 —
  ay. 9–11 tercakup dua kali dan ay. 13–19 tidak tercakup (11+4+5+6+4 = 30
  ≠ 34). Satu-satunya bacaan yang mengubin: **12–19**. Bukti ganda:
  (a) isi — ay. 11 ("tunjukkan apa yang diciptakan tuhan-tuhanmu") adalah
  penutup bagian 1, sedangkan ay. 12 ("Kami beri Luqman hikmah") membuka
  nasihat Luqman, dan ay. 19 ("lunakkan suaramu") adalah akhir nasihat itu;
  (b) judul bagian tafsir di bawah Analysis sendiri: "Section I: Verses
  (1-11)" lalu **"Section II: Verses (12-19)"** (PDF hlm. 51). Ini pola
  yang sama dengan koreksi Gelombang 7 B2 ("(34-67)" → 34–57) dan
  Gelombang 8 A4/A5.
- Ubin (dengan koreksi): 11+8+5+6+4 = 34 = total Tanzil QS 31. **OK.**
- Silang tafsir: Section 1: 1–11; II: 12–19; III: 20–34 (= 20–24 + 25–30 +
  31–34). Konsisten penuh.
- Catatan hubungan: tema sentral sama dengan dua surah sebelumnya
  ('Ankabūt, Rūm — ketiganya bernama Alif Lām Mīm); nasihat Luqman
  dihadirkan sebagai bukti akal sehat selaras dengan Qur'an. Tidak ada
  kalimat pasangan eksplisit di bagian yang dibaca.
- Status kini: QS 31 belum punya model apa pun di prototipe (verifikasi live
  ronde ini).

> **C2. QS 31 Luqman — model sekuensial Islahi (5 bagian) MASUK sebagai model
> baru `luqmanIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 9 Tim C — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah Luqmān — "Analysis of the Sūrah": lima bagian — **dibaca penuh
> 2026-12-02** dari PDF lokal Vol. 6 (PDF hlm. 43–45; md5
> `200b3ca986bef58cd60619e68da93b20`). Lima bagian: (1) 1–11 Kitab penuh
> hikmah; (2) 12–19 nasihat Luqman; (3) 20–24 nikmat lahir-batin dari
> Allah; (4) 25–30 bantahan atas penentang; (5) 31–34 peringatan (sabar,
> syukur, ilmu Kiamat hanya pada Allah). **Koreksi:** label bagian 2
> tertulis "(9-12)" — tumpang tindih 9–11 dengan bagian 1 dan melewatkan
> 13–19; dibaca 12–19, satu-satunya bacaan yang mengubin surah penuh,
> dikonfirmasi isi (31:12 awal nasihat; 31:19 akhir nasihat) dan judul
> tafsir "Section II: Verses (12-19)". Model ini **sekuensial**:
> `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI (atribusi)
> mengikuti preseden yang sama dengan C1. **Tidak berubah:** tidak ada
> model QS 31 sebelumnya. **Alternatif:** masuk sebagai DRAF bila pengguna
> menilai satu saksi belum cukup — atau tunda butir ini bila pengguna
> menolak koreksi 12–19 (maka QS 31 tetap tanpa model Islahi). **Caveat
> tombol/UI:** lihat §0. **Verifikasi pasca-penerapan (wajib):** kunci
> `luqmanIslahi` 1×; 5 segmen dengan rentang di atas; hero 165 → 166 /
> 176. **Status penerapan: BELUM DITERAPKAN — proposal-only.**

### C3. QS 35 Fatir — 8 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah Fāt@ir —
  Vol. 6, PDF hlm. 278–280, cetak hlm. 1–3. "Analysis of the Discourse".
  Dibaca penuh: 93 baris ekstrak bagian Analysis (baris 16–108 berkas
  `qs35.txt`).
- Delapan bagian: (1) **1–3** hanya Allah layak disyukuri/disembah; malaikat
  tanpa kuasa mandiri; (2) **4–8** hiburan bagi Nabi; peringatan Quraisy —
  jangan tertipu dunia dan setan; (3) **9–10** kesaksian Hari Kiamat; hanya
  kalimat tauhid + amal saleh yang bermanfaat; (4) **11–18** nikmat dunia
  dari Allah; keserasian alam bukti Allah mengatur; Nabi hanya memengaruhi
  hati yang hidup; (5) **19–28** mukmin vs kafir; hikmah pertentangan
  iman-kufur seperti terang-gelap; (6) **29–38** pujian bagi Ahli Kitab yang
  berpegang pada Kitab; Qur'an nikmat bagi Arab yang ummi; (7) **39–41**
  peringatan Quraisy — keadilan Allah sama untuk semua umat; penangguhan
  karena rahmat; (8) **42–45** mereka dulu berjanji akan jadi umat paling
  terpimpin bila nabi datang, kini justru berkomplot; Allah menetapkan
  waktu keputusan tiap umat.
- Ubin: 3+5+2+8+10+10+3+4 = 45 = total Tanzil QS 35. **OK.**
- Silang tafsir: Section I: 1–8 (= 1–3 + 4–8); II: 9–18 (= 9–10 + 11–18);
  III: 19–28; IV: 29–38; V: 39–45 (= 39–41 + 42–45). Konsisten penuh.
- Catatan pasangan: "This sūrah forms a pair with Sūrah Sabā’, the previous
  sūrah" — mendukung lapisan pasangan 34↔35 yang sudah dikenal, bukan
  usulan baru.
- Status kini: QS 35 belum punya model apa pun di prototipe (verifikasi live
  ronde ini).

> **C3. QS 35 Fatir — model sekuensial Islahi (8 bagian) MASUK sebagai model
> baru `fatirIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 9 Tim C — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah Fāt@ir — "Analysis of the Discourse": delapan bagian — **dibaca
> penuh 2026-12-02** dari PDF lokal Vol. 6 (PDF hlm. 278–280; md5
> `200b3ca986bef58cd60619e68da93b20`). Delapan bagian: (1) 1–3 hanya Allah
> layak disyukuri/disembah; (2) 4–8 hiburan bagi Nabi, peringatan Quraisy;
> (3) 9–10 kesaksian Hari Kiamat; (4) 11–18 nikmat dunia dari Allah;
> (5) 19–28 mukmin vs kafir; (6) 29–38 pujian bagi Ahli Kitab yang
> berpegang pada Kitab; (7) 39–41 peringatan Quraisy; (8) 42–45 janji yang
> dikhianati, waktu keputusan tiap umat. Model ini **sekuensial**:
> `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI (atribusi)
> mengikuti preseden yang sama dengan C1. Catatan pasangan: Islahi
> menyatakan QS 35 pasangan QS 34. **Tidak berubah:** tidak ada model
> QS 35 sebelumnya. **Alternatif:** masuk sebagai DRAF bila pengguna
> menilai satu saksi belum cukup. **Caveat tombol/UI:** lihat §0.
> **Verifikasi pasca-penerapan (wajib):** kunci `fatirIslahi` 1×; 8 segmen
> dengan rentang di atas; hero 165 → 166 / 176. **Status penerapan: BELUM
> DITERAPKAN — proposal-only.**

### C4. QS 36 Yasin — 7 bagian, DIBACA PENUH → usulan (dengan koreksi label)

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah Yāsīn —
  Vol. 6, PDF hlm. 323–324, cetak hlm. 1–2. "Analysis of the Discourse".
  Dibaca penuh: 50 baris ekstrak bagian Analysis (baris 19–68 berkas
  `qs36.txt`).
- Tujuh bagian: (1) **1–12** kenabian Muhammad diteguhkan; Qur'an bukti
  terbesar; peringatan bagi yang sombong; (2) **13–32** perumpamaan penduduk
  kota — tiga utusan didustakan, kota dihancurkan; (3) **33–44** tanda
  kekuasaan Allah di alam — tauhid dan Hari Pembalasan — lihat koreksi di
  bawah; (4) **45–50** penentang menuntut azab disegerakan; azab datang
  sekejap tanpa persiapan; (5) **51–65** gambaran Hari Kiamat — nasib
  mukmin dan pendusta; (6) **66–68** peringatan bagi penuntut azab —
  gunakan penglihatan, pendengaran, akal; (7) **69–83** penutup — kembali
  ke tema pembuka dengan gaya lain; tugas Nabi membangunkan yang hidup.
- **Koreksi yang didokumentasikan (bukan tebakan) — putusan-dalam-putusan:**
  label bagian 3 tertulis *"Verses (23-44)"*, padahal bagian 2 adalah
  13–32 — ay. 23–32 tercakup dua kali dan ay. 33–44 hanya tercakup
  sebagian dalam label itu (12+20+22+6+15+3+15 = 93 ≠ 83). Satu-satunya
  bacaan yang mengubin: **33–44**. Bukti ganda: (a) isi — ay. 23–32 masih
  kisah penduduk kota (orang beriman dari ujung kota; ay. 32 "semua akan
  dihadapkan kepada Kami" menutup kisah itu), sedangkan ay. 33 ("tanda
  bagi mereka: bumi yang mati Kami hidupkan") membuka tema tanda-tanda
  alam yang menjadi isi bagian 3; (b) judul bagian tafsir di bawah Analysis:
  "Section II: Verses (13-32)" lalu **"Section III: Verses (33-50)"**
  (PDF hlm. 345). Ini pola yang sama dengan koreksi Gelombang 7 B2 dan
  Gelombang 8 A4/A5.
- Ubin (dengan koreksi): 12+20+12+6+15+3+15 = 83 = total Tanzil QS 36.
  **OK.**
- Silang tafsir: Section I: 1–12; II: 13–32; III: 33–50 (= 33–44 + 45–50);
  IV: 51–68 (= 51–65 + 66–68); V: 69–83. Konsisten penuh.
- Catatan hubungan: tema sama dengan dua surah sebelumnya dalam kelompok
  (tauhid, kenabian, akhirat); tanpa kalimat pasangan eksplisit.
- Status kini: QS 36 belum punya model apa pun di prototipe (verifikasi live
  ronde ini).

> **C4. QS 36 Yasin — model sekuensial Islahi (7 bagian) MASUK sebagai model
> baru `yasinIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 9 Tim C — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah Yāsīn — "Analysis of the Discourse": tujuh bagian — **dibaca penuh
> 2026-12-02** dari PDF lokal Vol. 6 (PDF hlm. 323–324; md5
> `200b3ca986bef58cd60619e68da93b20`). Tujuh bagian: (1) 1–12 kenabian
> diteguhkan; (2) 13–32 perumpamaan penduduk kota; (3) 33–44 tanda
> kekuasaan Allah di alam; (4) 45–50 penentang menuntut azab disegerakan;
> (5) 51–65 gambaran Hari Kiamat; (6) 66–68 peringatan bagi penuntut
> azab; (7) 69–83 penutup. **Koreksi:** label bagian 3 tertulis "(23-44)"
> — tumpang tindih 23–32 dengan bagian 2; dibaca 33–44, satu-satunya
> bacaan yang mengubin surah penuh, dikonfirmasi isi (36:32 penutup kisah
> kota; 36:33 awal tanda alam) dan judul tafsir "Section III: Verses
> (33-50)". Model ini **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat.
> Label TERVALIDASI (atribusi) mengikuti preseden yang sama dengan C1.
> **Tidak berubah:** tidak ada model QS 36 sebelumnya. **Alternatif:**
> masuk sebagai DRAF bila pengguna menilai satu saksi belum cukup — atau
> tunda butir ini bila pengguna menolak koreksi 33–44 (maka QS 36 tetap
> tanpa model Islahi). **Caveat tombol/UI:** lihat §0. **Verifikasi
> pasca-penerapan (wajib):** kunci `yasinIslahi` 1×; 7 segmen dengan
> rentang di atas; hero 165 → 166 / 176. **Status penerapan: BELUM
> DITERAPKAN — proposal-only.**

### C5. QS 37 as-Saffat — 6 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah S@āffāt —
  Vol. 6, PDF hlm. 372–373, cetak hlm. 1–2. "Analysis of the Discourse".
  Dibaca penuh: 47 baris ekstrak bagian Analysis (baris 19–65 berkas
  `qs37.txt`).
- Enam bagian: (1) **1–10** malaikat taat dan bertasbih; jin/setan tak dapat
  menguping alam tinggi; (2) **11–39** celaan bagi pengejek akhirat;
  gambaran Hari Kiamat — massa mengutuk pemimpin mereka; (3) **40–61**
  balasan mukmin — nikmat surga; (4) **62–70** nasib pengikut buta nenek
  moyang; (5) **71–148** bukti historis — umat pendusta rasul dihancurkan;
  hanya rasul dan pengikutnya selamat; (6) **149–182** penutup — kembali ke
  tema pembuka: malaikat hamba taat, bukan sekutu Allah; janji pertolongan
  bagi Muhammad.
- Ubin: 10+29+22+9+78+34 = 182 = total Tanzil QS 37. **OK.**
- Silang tafsir: Section I: 1–10; II: 11–74 (= 11–39 + 40–61 + 62–70 +
  71–74); III: 75–148; "Section V": 149–182 — "Section IV" terlewat dalam
  penomoran (III lalu V). Rentang konsisten penuh; hanya penomoran bagian
  tafsir yang tergelincir. Dicatat sebagai cacat penomoran, bukan cacat
  rentang.
- Catatan pasangan: "This sūrah forms a pair with Sūrah Yāsīn, the previous
  sūrah" — mendukung lapisan pasangan 36↔37 yang sudah dikenal, bukan
  usulan baru.
- Status kini: QS 37 belum punya model apa pun di prototipe (verifikasi live
  ronde ini).

> **C5. QS 37 as-Saffat — model sekuensial Islahi (6 bagian) MASUK sebagai
> model baru `saffatIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa
> pusat (DIAJUKAN 2026-12-02; Gelombang 9 Tim C — menunggu putusan
> pengguna; nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah S@āffāt — "Analysis of the Discourse": enam bagian — **dibaca
> penuh 2026-12-02** dari PDF lokal Vol. 6 (PDF hlm. 372–373; md5
> `200b3ca986bef58cd60619e68da93b20`). Enam bagian: (1) 1–10 malaikat taat
> dan bertasbih; (2) 11–39 celaan bagi pengejek akhirat; (3) 40–61 balasan
> mukmin; (4) 62–70 nasib pengikut buta nenek moyang; (5) 71–148 bukti
> historis (umat pendusta dihancurkan); (6) 149–182 penutup (malaikat
> hamba taat; janji pertolongan). Model ini **sekuensial**:
> `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI (atribusi)
> mengikuti preseden yang sama dengan C1. Catatan pasangan: Islahi
> menyatakan QS 37 pasangan QS 36. **Tidak berubah:** tidak ada model
> QS 37 sebelumnya. **Alternatif:** masuk sebagai DRAF bila pengguna
> menilai satu saksi belum cukup. **Caveat tombol/UI:** lihat §0.
> **Verifikasi pasca-penerapan (wajib):** kunci `saffatIslahi` 1×; 6 segmen
> dengan rentang di atas; hero 165 → 166 / 176. **Status penerapan: BELUM
> DITERAPKAN — proposal-only.**

### C6. QS 38 Sad — 8 bagian, DIBACA PENUH → usulan (dengan koreksi label)

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah S@u‘ād —
  Vol. 6, PDF hlm. 429–430, cetak hlm. 1–2. "Analysis of the Discourse".
  Dibaca penuh: 61 baris ekstrak bagian Analysis (baris 12–72 berkas
  `qs38.txt`).
- Delapan bagian: (1) **1–11** Qur'an peringatan; kesombongan Quraisy
  menolak rasul dari kalangan mereka; (2) **12–16** umat-umat sombong
  sebelumnya dihancurkan; peringatan jangan mengundang murka; (3) **17–26**
  Dawud — kuasa besar tanpa sombong; syukur dan taubat; pemerintahan
  adil; (4) **27–29** dunia bukan tempat senda gurau — tanpa akhirat, saleh
  dan durjana sama, mustahil bagi Pencipta yang bijak; Kitab diturunkan
  untuk ditadabburi — lihat koreksi di bawah; (5) **30–40** Sulaiman —
  kekayaan dan keagungan dengan syukur dan taubat (tujuan sama seperti
  Dawud); (6) **41–49** nabi-nabi lain — sabar menghadapi kesulitan, sukses
  dunia-akhirat; (7) **50–64** Hari Pembalasan pasti — balasan saleh dan
  durjana; (8) **65–88** penutup — Nabi hanya pemberi peringatan; tiada
  tuhan selain Allah Yang Esa; penentang mengikuti setan.
- **Koreksi yang didokumentasikan (bukan tebakan) — putusan-dalam-putusan:**
  label bagian 4 tertulis *"Verses (17-29)"* — duplikat awal label bagian 3
  (17–26); ay. 17–26 tercakup dua kali (11+5+10+13+11+9+15+24 = 98 ≠ 88).
  Satu-satunya bacaan yang mengubin: **27–29**. Bukti ganda: (a) isi —
  ay. 27 ("Kami tidak menciptakan langit dan bumi dengan sia-sia") membuka
  peringatan bahwa dunia bukan tempat senda gurau, dan ay. 29 ("Kitab yang
  Kami turunkan, penuh berkah, agar ditadabburi ayat-ayatnya") menutup
  bagian itu; ay. 26 ("wahai Dawud, Kami jadikan engkau khalifah… jangan
  ikuti hawa nafsu") adalah penutup bagian Dawud; (b) judul bagian tafsir
  di bawah Analysis: "Section 1: Verses (1-16)" lalu **"Section II:
  Verses (17-29)"** (PDF hlm. 440) — yakni 17–26 + 27–29. Ini pola yang
  sama dengan koreksi Gelombang 7 B2 dan Gelombang 8 A4/A5.
- Ubin (dengan koreksi): 11+5+10+3+11+9+15+24 = 88 = total Tanzil QS 38.
  **OK.**
- Silang tafsir: Section 1: 1–16 (= 1–11 + 12–16); II: 17–29 (= 17–26 +
  27–29); III: 30–40; IV: 41–64 (= 41–49 + 50–64); V: 65–88. Konsisten
  penuh.
- Catatan hubungan: tanpa kalimat pasangan eksplisit di bagian yang dibaca.
- Status kini: QS 38 punya model utama tripartit Neuwirth TERVALIDASI
  (atribusi), kunci `sad`, tombol `btnSad` ada. **Usulan ini HANYA tambahan**
  (bukan pengganti model yang ada), sesuai batas brief.
- Observasi (bukan perubahan status): bagian 4 Islahi (27–29) mencakup
  persis ayat-ayat yang dicatat DRAF pada model Neuwirth (§9A 57: "QS 38
  ay. 27–29: TETAP DRAF"). Kedua pencatatan itu independen — yang satu
  soal segmen model Neuwirth, yang satu soal pembagian Islahi — dan tidak
  ada satu pun yang berubah oleh usulan ini.

> **C6. QS 38 Sad — model sekuensial Islahi (8 bagian) MASUK sebagai model
> baru `sadIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 9 Tim C — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah S@u‘ād — "Analysis of the Discourse": delapan bagian — **dibaca
> penuh 2026-12-02** dari PDF lokal Vol. 6 (PDF hlm. 429–430; md5
> `200b3ca986bef58cd60619e68da93b20`). Delapan bagian: (1) 1–11 Qur'an
> peringatan, kesombongan Quraisy; (2) 12–16 umat sombong sebelumnya
> dihancurkan; (3) 17–26 Dawud; (4) 27–29 dunia bukan tempat senda gurau;
> (5) 30–40 Sulaiman; (6) 41–49 nabi-nabi lain; (7) 50–64 Hari Pembalasan
> pasti; (8) 65–88 penutup. **Koreksi:** label bagian 4 tertulis
> "(17-29)" — duplikat awal label bagian 3; dibaca 27–29, satu-satunya
> bacaan yang mengubin surah penuh, dikonfirmasi isi (38:27 dunia tidak
> sia-sia; 38:29 Kitab untuk ditadabburi) dan judul tafsir "Section II:
> Verses (17-29)". Model ini **sekuensial**: `pivotIndex: -1`, tanpa klaim
> pusat — **HANYA tambahan**, bukan pengganti model tripartit Neuwirth
> yang ada. Label TERVALIDASI (atribusi) mengikuti preseden yang sama
> dengan C1. **Tidak berubah:** model utama `sad` (Neuwirth tripartit,
> TERVALIDASI atribusi) tidak berubah; ay. 27–29 pada model itu tetap DRAF
> (§9A 57). **Alternatif:** masuk sebagai DRAF bila pengguna menilai satu
> saksi belum cukup — atau tunda butir ini bila pengguna menolak koreksi
> 27–29 (maka QS 38 tetap tanpa model Islahi). **Caveat tombol/UI:** lihat
> §0. **Verifikasi pasca-penerapan (wajib):** kunci `sadIslahi` 1×;
> 8 segmen dengan rentang di atas; hero 165 → 166 / 176. **Status
> penerapan: BELUM DITERAPKAN — proposal-only.**

### C7. QS 39 az-Zumar — 7 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Surah Zumar —
  Vol. 6, PDF hlm. 476–478, cetak hlm. 1–3. "Analysis of the Discourse".
  Dibaca penuh: 92 baris ekstrak bagian Analysis (baris 25–116 berkas
  `qs39.txt`).
- Tujuh bagian: (1) **1–4** Kitab sebagai keputusan akhir debat
  tauhid-syirik; Allah jauh dari beranak; (2) **5–8** dunia diciptakan
  bertujuan; pergantian malam-siang, matahari-bulan; manusia kembali
  kepada Allah; (3) **9–21** kabar gembira bagi hamba yang teraniaya karena
  tauhid; hijrah bila sulit; berlepas dari syirik; (4) **22–35** hanya hati
  yang hidup yang beriman; Qur'an menjelaskan tauhid-syirik; neraka bagi
  yang keras kepala; (5) **36–52** Allah cukup sebagai pelindung; hidup-mati
  dalam kuasa-Nya; syafaat pun dalam kuasa Allah; kekayaan adalah ujian;
  (6) **53–61** jangan putus asa dari rahmat Allah; kembalilah sebelum
  penyesalan yang tak berguna; (7) **62–75** penutup — hanya Allah layak
  disembah, Pencipta segala; sangkakala, pengadilan adil, penghuni neraka
  dan surga.
- Ubin: 4+4+13+14+17+9+14 = 75 = total Tanzil QS 39. **OK.**
- Silang tafsir: Section I: 1–8 (= 1–4 + 5–8); II: 9–20; III: 21–35;
  IV: 36–52 (= Analysis 5, persis); V: 53–63; VI: 64–75. Silang SEBAGIAN:
  tafsir memotong batas Analysis di 20/21 (Analysis 9–21 vs tafsir II 9–20)
  dan di 63/64 (Analysis 62–75 vs tafsir VI 64–75). Label Analysis mengubin
  persis dan eksplisit, dicatat jujur — bukan cacat rentang, melainkan
  pengelompokan tafsir yang berbeda dua batas satu ayat.
- Catatan pasangan: "This sūrah is the counterpart of the preceding Sūrah
  S@u‘ād" — mendukung lapisan pasangan 38↔39 yang sudah dikenal, bukan
  usulan baru.
- Status kini: QS 39 belum punya model apa pun di prototipe (verifikasi live
  ronde ini).

> **C7. QS 39 az-Zumar — model sekuensial Islahi (7 bagian) MASUK sebagai
> model baru `zumarIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa
> pusat (DIAJUKAN 2026-12-02; Gelombang 9 Tim C — menunggu putusan
> pengguna; nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Surah Zumar — "Analysis of the Discourse": tujuh bagian — **dibaca penuh
> 2026-12-02** dari PDF lokal Vol. 6 (PDF hlm. 476–478; md5
> `200b3ca986bef58cd60619e68da93b20`). Tujuh bagian: (1) 1–4 Kitab keputusan
> akhir debat tauhid-syirik; (2) 5–8 dunia diciptakan bertujuan;
> (3) 9–21 kabar gembira bagi hamba teraniaya, hijrah; (4) 22–35 hanya
> hati yang hidup yang beriman; (5) 36–52 Allah cukup sebagai pelindung;
> (6) 53–61 jangan putus asa dari rahmat Allah; (7) 62–75 penutup
> (sangkakala, pengadilan adil, neraka dan surga). Model ini **sekuensial**:
> `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI (atribusi)
> mengikuti preseden yang sama dengan C1. Catatan pasangan: Islahi
> menyatakan QS 39 pasangan QS 38. **Tidak berubah:** tidak ada model
> QS 39 sebelumnya. **Alternatif:** masuk sebagai DRAF bila pengguna
> menilai satu saksi belum cukup. **Caveat tombol/UI:** lihat §0.
> **Verifikasi pasca-penerapan (wajib):** kunci `zumarIslahi` 1×; 7 segmen
> dengan rentang di atas; hero 165 → 166 / 176. **Status penerapan: BELUM
> DITERAPKAN — proposal-only.**

### C8. QS 40 Ghafir — 7 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah al-Mu’min —
  Vol. 7, PDF hlm. 11–12, cetak hlm. 11–12. "Analysis of the Discourse".
  Dibaca penuh: 65 baris ekstrak bagian Analysis (baris 22–86 berkas
  `qs40.txt`).
- Tujuh bagian: (1) **1–6** Kitab dari Allah Yang Perkasa, Maha Mengetahui,
  Pengampun, keras siksa-Nya; hanya penentang yang mendebat; (2) **7–9**
  malaikat pemikul Arsy tidak memberi syafaat bagi pendurhaka; mereka
  memohon ampun bagi mukmin yang bertaubat; (3) **10–12** pengakuan musyrik
  di Hari Kiamat dan laknat Allah atas mereka; (4) **13–20** segala rahmat
  dan musibah dalam kuasa Allah; hanya Dia layak disembah; Hari Pembalasan
  milik-Nya; (5) **21–22** bukti historis — umat pendusta rasul diazab;
  tuhan-tuhan mereka tak menolong; (6) **23–55** kisah Musa dan Fir'aun —
  peringatan bagi Quraisy, keteguhan bagi Nabi dan sahabat, teladan mukmin
  dari keluarga Fir'aun; (7) **56–85** argumen tauhid dan akhirat dari dalam
  dan sekitar manusia; peringatan tegas; janji pertolongan yang pasti.
- Ubin: 6+3+3+8+2+33+30 = 85 = total Tanzil QS 40. **OK.**
- Silang tafsir: Section I: 1–22 (= 1–6 + 7–9 + 10–12 + 13–20 + 21–22);
  II: 23–55; III: 56–85. Konsisten penuh.
- Catatan hubungan: tanpa kalimat pasangan eksplisit; ketujuh surah Hawamim
  (40–46) berbagi nama Ḥā Mīm dan tema; isyarat hijrah makin jelas
  ("a slight hint of migration can be seen in the previous sūrahs …
  gradually become very clear in this and the succeeding sūrahs").
- Status kini: QS 40 belum punya model apa pun di prototipe (verifikasi live
  ronde ini).

> **C8. QS 40 Ghafir — model sekuensial Islahi (7 bagian) MASUK sebagai model
> baru `ghafirIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 9 Tim C — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah al-Mu’min — "Analysis of the Discourse": tujuh bagian — **dibaca
> penuh 2026-12-02** dari PDF lokal Vol. 7
> (`hidden_files/islahi-pdfs/_vol_7_sura_40_through_51.pdf`, PDF hlm.
> 11–12; md5 `5b6c1d1663fb6f2952f956c4a48ce9e3`). Tujuh bagian: (1) 1–6
> Kitab dari Allah Yang Perkasa; (2) 7–9 malaikat pemikul Arsy;
> (3) 10–12 pengakuan musyrik di Hari Kiamat; (4) 13–20 segala rahmat dan
> musibah dalam kuasa Allah; (5) 21–22 bukti historis; (6) 23–55 kisah
> Musa dan Fir'aun; (7) 56–85 argumen tauhid dan akhirat, janji
> pertolongan. Model ini **sekuensial**: `pivotIndex: -1`, tanpa klaim
> pusat. Label TERVALIDASI (atribusi) mengikuti preseden yang sama dengan
> C1. **Tidak berubah:** tidak ada model QS 40 sebelumnya. **Alternatif:**
> masuk sebagai DRAF bila pengguna menilai satu saksi belum cukup. **Caveat
> tombol/UI:** lihat §0. **Verifikasi pasca-penerapan (wajib):** kunci
> `ghafirIslahi` 1×; 7 segmen dengan rentang di atas; hero 165 → 166 /
> 176. **Status penerapan: BELUM DITERAPKAN — proposal-only.**

### C9. QS 41 Fussilat — 12 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah Ḥā Mīm
  al-Sajdah — Vol. 7, PDF hlm. 61–63, cetak hlm. 61–63. "Analysis of the
  Discourse". Dibaca penuh: 91 baris ekstrak bagian Analysis (baris 11–101
  berkas `qs41.txt`).
- Dua belas bagian: (1) **1–8** Qur'an Arab sebagai nikmat — pemberi kabar
  gembira dan peringatan; penolakan sombong; Nabi hanya manusia; (2) **9–12**
  penciptaan dunia bukti Allah Yang Mahakuasa dan Maha Mengetahui; bukan
  hasil main-main; (3) **13–18** peringatan Quraisy — nasib 'Ad dan Tsamud;
  (4) **19–24** anggota badan bersaksi di akhirat; syafaat tak berguna;
  prasangka buruk terhadap ilmu Allah; (5) **25–29** pemimpin dan pengikut
  sesat berkumpul di neraka; saling mengutuk; (6) **30–32** kabar gembira
  malaikat bagi yang teguh; (7) **33–36** balas kebodohan dengan kesantunan
  dan ampunan; hikmah besar bagi yang sabar; mohon perlindungan dari
  setan; (8) **37–40** argumen tauhid dan akhirat dari alam sekitar;
  kebencian terhadap penentang; (9) **41–44** keagungan Qur'an; jawaban atas
  keberatan yang ditanam Ahli Kitab; (10) **45–46** jawaban atas keberatan
  Yahudi — mengapa perlu kitab baru bila Taurat diakui; (11) **47–51**
  jawaban atas olok-olok tentang akhirat; semua berlepas dari tuhan-tuhan
  di Hari Kiamat; (12) **52–54** penutup — tanda kebenaran Qur'an akan
  tampak di dalam dan sekitar manusia; Allah menyaksikan segalanya.
- Ubin: 8+4+6+6+5+3+4+4+4+2+5+3 = 54 = total Tanzil QS 41. **OK.**
- Silang tafsir: "Section II: Verses (1-12)" (PDF hlm. 63) — seharusnya
  Section I — lalu "Section II: Verses (13-24)" (PDF hlm. 74); III: 25–36
  (= 25–29 + 30–32 + 33–36); IV: 37–46 (= 37–40 + 41–44 + 45–46);
  V: 47–54 (= 47–51 + 52–54). Rentang konsisten penuh; hanya penomoran
  bagian tafsir yang tergelincir ("Section II" tertulis dua kali). Dicatat
  sebagai cacat penomoran, bukan cacat rentang.
- Catatan hubungan: "Like the previous sūrah, the primary subject of this
  sūrah also is tawḥīd" — kesinambungan tematik dengan QS 40; tanpa kalimat
  pasangan eksplisit.
- Status kini: QS 41 belum punya model apa pun di prototipe (verifikasi live
  ronde ini).

> **C9. QS 41 Fussilat — model sekuensial Islahi (12 bagian) MASUK sebagai
> model baru `fussilatIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa
> pusat (DIAJUKAN 2026-12-02; Gelombang 9 Tim C — menunggu putusan
> pengguna; nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah Ḥā Mīm al-Sajdah — "Analysis of the Discourse": dua belas bagian —
> **dibaca penuh 2026-12-02** dari PDF lokal Vol. 7 (PDF hlm. 61–63; md5
> `5b6c1d1663fb6f2952f956c4a48ce9e3`). Dua belas bagian: (1) 1–8 Qur'an Arab
> sebagai nikmat; (2) 9–12 penciptaan dunia bukti Allah; (3) 13–18 nasib
> 'Ad dan Tsamud; (4) 19–24 anggota badan bersaksi; (5) 25–29 pemimpin dan
> pengikut sesat di neraka; (6) 30–32 kabar gembira malaikat;
> (7) 33–36 balas kebodohan dengan kesantunan; (8) 37–40 argumen tauhid
> dari alam; (9) 41–44 keagungan Qur'an; (10) 45–46 jawaban atas keberatan
> Yahudi; (11) 47–51 jawaban atas olok-olok tentang akhirat; (12) 52–54
> penutup. Model ini **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat.
> Label TERVALIDASI (atribusi) mengikuti preseden yang sama dengan C1.
> **Tidak berubah:** tidak ada model QS 41 sebelumnya. **Alternatif:**
> masuk sebagai DRAF bila pengguna menilai satu saksi belum cukup. **Caveat
> tombol/UI:** lihat §0. **Verifikasi pasca-penerapan (wajib):** kunci
> `fussilatIslahi` 1×; 12 segmen dengan rentang di atas; hero 165 → 166 /
> 176. **Status penerapan: BELUM DITERAPKAN — proposal-only.**

### C10. QS 42 asy-Syura — 6 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah Shūrā —
  Vol. 7, PDF hlm. 114–116, cetak hlm. 114–116. "Analysis of the
  Discourse". Dibaca penuh: 99 baris ekstrak bagian Analysis (baris 4–102
  berkas `qs42.txt`).
- Enam bagian: (1) **1–10** agama tauhid yang sama diwahyukan kepada semua
  rasul; malaikat bertasbih dan memohon ampun bagi penduduk bumi; Nabi
  hanya pemberi peringatan; (2) **11–20** Allah Pencipta langit-bumi,
  Pemilik kunci, Pemberi anak dan rezeki; semua nabi menyerukan agama yang
  sama; perselisihan karena dengki setelah ilmu datang; (3) **21–26**
  sekutu-sekutu buatan takkan menolong; penyesalan musyrik; Nabi tidak
  meminta upah; (4) **27–36** kekayaan dunia tak berarti dibanding akhirat;
  semua dalam kuasa Allah; penangguhan jangan disalahpahami; (5) **37–43**
  sifat-sifat mukmin dan petunjuk khusus bagi jamaah yang mulai
  terorganisasi; (6) **44–53** penutup — peringatan, undangan, perintah
  sabar; wahyu datang dengan cara-cara tertentu; Nabi sebelumnya tak
  mengenal Kitab.
- Ubin: 10+10+6+10+7+10 = 53 = total Tanzil QS 42. **OK.**
- Silang tafsir: Section II: 11–20 (= Analysis 2, persis); III: 21–36
  (= 21–26 + 27–36); IV: 37–43 (= Analysis 5, persis); V: 44–50 dan
  VI: 51–53 (= Analysis 6 dipecah dua). Judul "Section I" (1–10) tidak
  ditemukan dalam ekstraksi (tafsir 1–10 dimulai langsung dengan teks
  Arab/terjemahan). Rentang II–VI cocok persis dengan Analysis 2–6.
- Catatan hubungan: tanpa kalimat pasangan eksplisit di bagian yang dibaca
  (pendahuluan membahas tema sentral + masa turun: akhir Makki menjelang
  hijrah; "the Prophet … had fulfilled his obligation towards them").
  Lapisan 7 (19↔42, DRAF) TIDAK disentuh oleh usulan ini.
- Status kini: QS 42 belum punya model apa pun di prototipe (verifikasi live
  ronde ini).

> **C10. QS 42 asy-Syura — model sekuensial Islahi (6 bagian) MASUK sebagai
> model baru `shuraIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa
> pusat (DIAJUKAN 2026-12-02; Gelombang 9 Tim C — menunggu putusan
> pengguna; nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah Shūrā — "Analysis of the Discourse": enam bagian — **dibaca penuh
> 2026-12-02** dari PDF lokal Vol. 7 (PDF hlm. 114–116; md5
> `5b6c1d1663fb6f2952f956c4a48ce9e3`). Enam bagian: (1) 1–10 agama tauhid
> yang sama untuk semua rasul; (2) 11–20 Allah Pencipta dan Pemilik kunci;
> (3) 21–26 sekutu buatan takkan menolong; (4) 27–36 kekayaan dunia tak
> berarti; (5) 37–43 sifat mukmin dan petunjuk bagi jamaah; (6) 44–53
> penutup (peringatan, sabar, cara wahyu). Model ini **sekuensial**:
> `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI (atribusi)
> mengikuti preseden yang sama dengan C1. **Tidak berubah:** tidak ada
> model QS 42 sebelumnya; Lapisan 7 (19↔42) tetap DRAF. **Alternatif:**
> masuk sebagai DRAF bila pengguna menilai satu saksi belum cukup. **Caveat
> tombol/UI:** lihat §0. **Verifikasi pasca-penerapan (wajib):** kunci
> `shuraIslahi` 1×; 6 segmen dengan rentang di atas; hero 165 → 166 /
> 176. **Status penerapan: BELUM DITERAPKAN — proposal-only.**

### C11. QS 50 Qaf — 7 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah Qāf —
  Vol. 7, PDF hlm. 434–435, cetak hlm. 434–435. "Analysis of the
  Discourse". Dibaca penuh: 53 baris ekstrak bagian Analysis (baris 9–61
  berkas `qs50.txt`).
- Tujuh bagian: (1) **1–5** keagungan Qur'an bukti ia firman Allah; penolakan
  karena sombong dan tak percaya kebangkitan; catatan amal terjaga;
  (2) **6–11** tanda langit-bumi bukti kebangkitan, balasan, dan tauhid;
  pengingat bagi yang tunduk; (3) **12–14** peringatan Quraisy — umat-umat
  sombong sebelumnya dihancurkan; (4) **15–18** sifat Ilmu dan Penciptaan
  Allah bukti kepastian Kiamat; pencatatan amal; (5) **19–35** gambaran
  hidup Hari Kiamat — nasib celaka pendusta dan nasib baik mukmin;
  (6) **36–37** peringatan — jangan bangga pada kekuasaan; umat yang lebih
  kuat pun dihancurkan; (7) **38–45** penutup — Nabi diperintah sabar,
  teguh, salat; tugasnya hanya memberi peringatan lewat Qur'an.
- Ubin: 5+6+3+4+17+2+8 = 45 = total Tanzil QS 50. **OK.**
- Silang tafsir: Section I: 1–15 (= 1–5 + 6–11 + 12–14 + 15); II: 16–35
  (= 16–18 + 19–35); III: 36–45 (= 36–37 + 38–45). Konsisten (pengelompokan
  kasar; satu potong di 15/16 dalam Analysis 4).
- Catatan kelompok: surah pertama kelompok keenam Islahi (17 surah; tema
  menyeluruh kelompok: kebangkitan di Hari Kiamat). Tanpa kalimat pasangan
  eksplisit di bagian yang dibaca.
- Kunci model: `qafIslahi` — diperiksa ronde ini dengan batas kata: 0× di
  `standar-korpus.md` dan 0× di `index.html` (6 hit mentah di `index.html`
  semuanya substring `ahqafIslahi`, QS 46). `fathIslahi` TIDAK dipakai —
  sudah terpakai untuk QS 48 (§9A 152).
- Status kini: QS 50 punya model `qaf` live (tripartit Farrin App. A,
  TERVALIDASI; RING_FOR_SURAH[50] = `qaf`). **Usulan ini HANYA tambahan**
  (bukan pengganti model yang ada), sesuai batas brief — model Farrin
  App. A QS 50/51/52/53/56 tetap seperti semula.

> **C11. QS 50 Qaf — model sekuensial Islahi (7 bagian) MASUK sebagai model
> baru `qafIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 9 Tim C — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah Qāf — "Analysis of the Discourse": tujuh bagian — **dibaca penuh
> 2026-12-02** dari PDF lokal Vol. 7 (PDF hlm. 434–435; md5
> `5b6c1d1663fb6f2952f956c4a48ce9e3`). Tujuh bagian: (1) 1–5 keagungan
> Qur'an bukti ia firman Allah; (2) 6–11 tanda langit-bumi bukti
> kebangkitan; (3) 12–14 peringatan Quraisy; (4) 15–18 Ilmu dan Penciptaan
> Allah bukti Kiamat; (5) 19–35 gambaran Hari Kiamat; (6) 36–37 peringatan
> jangan bangga pada kekuasaan; (7) 38–45 penutup (sabar, salat,
> peringatan lewat Qur'an). Model ini **sekuensial**: `pivotIndex: -1`,
> tanpa klaim pusat — **HANYA tambahan**, bukan pengganti model tripartit
> Farrin App. A yang ada. Label TERVALIDASI (atribusi) mengikuti preseden
> yang sama dengan C1. **Tidak berubah:** model `qaf` tetap TERVALIDASI;
> RING_FOR_SURAH[50] tetap `qaf`. **Alternatif:** masuk sebagai DRAF bila
> pengguna menilai satu saksi belum cukup. **Caveat tombol/UI:** lihat §0.
> **Verifikasi pasca-penerapan (wajib):** kunci `qafIslahi` 1×; 7 segmen
> dengan rentang di atas; hero 165 → 166 / 176. **Status penerapan: BELUM
> DITERAPKAN — proposal-only.**

## 4. Catatan lain

- **Kalimat pasangan Islahi (dukungan L1, bukan usulan perubahan pasangan):**
  QS 30 pasangan QS 29 ("counterpart of the previous sūrah: al-‘Ankabūt");
  QS 35 pasangan QS 34 ("forms a pair with Sūrah Sabā’"); QS 37 pasangan
  QS 36 ("forms a pair with Sūrah Yāsīn"); QS 39 pasangan QS 38
  ("counterpart of the preceding Sūrah S@u‘ād"). QS 40, 41, 42, 50 tidak
  membawa kalimat pasangan eksplisit di bagian yang dibaca (QS 40–42 hanya
  kesinambungan tematik Hawamim; QS 50 hanya penanda awal kelompok keenam).
  QS 31 dan QS 36 juga tanpa kalimat pasangan eksplisit. Tidak ada satu pun
  kalimat pasangan baru yang diusulkan sebagai perubahan lapisan pasangan.
- **Cacat penomoran judul tafsir (tidak memengaruhi ubin, tidak butuh
  putusan):** QS 37 — "Section IV" terlewat (III lalu V); QS 41 — "Section
  II" tertulis dua kali (untuk 1–12 dan 13–24); QS 30 — judul "Section I"
  tidak ditemukan dalam ekstraksi; QS 42 — judul "Section I" tidak ditemukan
  dalam ekstraksi. Semua rentang judul tafsir yang ada konsisten dengan
  label Analysis.
- **Silang tafsir SEBAGIAN (bukan cacat rentang):** QS 30 (tafsir III/IV
  memotong batas Analysis 4/5 di 39/40 vs 45/46) dan QS 39 (tafsir memotong
  batas Analysis di 20/21 dan 63/64). Label Analysis di kedua surah
  mengubin persis dan eksplisit; perbedaan ini dicatat jujur di §3.
- **QS 38, observasi ay. 27–29:** bagian 4 Islahi (27–29) mencakup persis
  ayat-ayat yang dicatat DRAF pada model Neuwirth (§9A 57). Dicatat sebagai
  observasi di C6; tidak ada perubahan status yang diusulkan.
- **QS 42:** tubuh tengah QS 42 (42:10–50) sudah dibaca penuh dari primer
  al-Biqa'i (A-02, gelombang 1) dan Lapisan 7 (19↔42) tetap DRAF — keduanya
  tidak disentuh ronde ini.
- **QS 50:** model Farrin App. A (tripartit A 1–15, B 16–35, A′ 36–45)
  menarik dicatat: batas-batasnya (15/16, 35/36) sama persis dengan batas
  tafsir Section I/II/III Islahi — tetapi pembagian Analysis Islahi (7
  bagian) berbeda dari tripartit itu. Tidak ada klaim kesesuaian skema
  yang dibuat; hanya dicatat sebagai observasi arsip.
- **Yang TIDAK disentuh (sesuai brief):** QS 32, 34 (sudah punya model
  Islahi, Gelombang 8); QS 33 (Kiradoh TERVALIDASI); QS 43–49 (sudah punya
  model Islahi, Gelombang 7); QS 51 (Farahi TERVALIDASI). QS 38 Neuwirth
  tripartit tetap model utama; QS 50/51/52/53/56 Farrin App. A tetap seperti
  semula.

## 5. Terblokir — 0 surah

Tidak ada surah yang terblokir ronde ini. Kesebelas surah tugas (QS 30, 31,
35, 36, 37, 38, 39, 40, 41, 42, 50) semuanya punya bagian Analysis bernomor
ayat di jilidnya masing-masing dan semuanya dibaca penuh dari PDF lokal
(`pdftotext -layout`; rute yang sama untuk semua — tidak perlu rute
alternatif archive.org, karena berkas lokal sudah memadai dan teksnya
terbaca).

## 6. Putusan-dalam-putusan (bagian dari persetujuan batch)

Tiga koreksi label cetak — semuanya didokumentasikan dengan dua bukti
independen (isi ayat + judul bagian tafsir Islahi sendiri), pola yang sama
dengan koreksi Gelombang 7 B2 ("(34-67)" → 34–57), B17, B20, putusan
§9A 148/159/163/166/169, dan Gelombang 8 A4/A5:

| # | Surah | Label tertulis | Dibaca | Bukti |
|---|---|---|---|---|
| 1 | QS 31 (C2) | "(9-12)" — tumpang tindih 9–11 dengan bagian 1 (1–11); ay. 13–19 tak tercakup | **12–19** | Isi (31:11 penutup bagian 1; 31:12 "Kami beri Luqman hikmah" awal nasihat; 31:19 akhir nasihat) + tafsir "Section II: Verses (12-19)" (PDF hlm. 51) |
| 2 | QS 36 (C4) | "(23-44)" — tumpang tindih 23–32 dengan bagian 2 (13–32) | **33–44** | Isi (36:32 penutup kisah kota; 36:33 "tanda bagi mereka: bumi yang mati Kami hidupkan" awal tanda alam) + tafsir "Section III: Verses (33-50)" (PDF hlm. 345) |
| 3 | QS 38 (C6) | "(17-29)" — duplikat awal label bagian 3 (17–26); ay. 17–26 tercakup dua kali | **27–29** | Isi (38:26 penutup bagian Dawud; 38:27 "Kami tidak menciptakan langit dan bumi dengan sia-sia" awal peringatan; 38:29 Kitab untuk ditadabburi) + tafsir "Section II: Verses (17-29)" (PDF hlm. 440) |

Bila pengguna menolak koreksi #1, butir C2 gugur (QS 31 tetap tanpa model
Islahi). Bila menolak koreksi #2, butir C4 gugur. Bila menolak koreksi #3,
butir C6 gugur (QS 38 tetap hanya dengan model Neuwirth).

## 7. Verifikasi pengubinan (§7)

Dihitung programatik dari `hidden_files/tanzil/quran-uthmani-txt2.txt`
(jumlah ayat per surah) dan rentang tiap usulan (dengan koreksi §6):

| Surah | Segmen | Jumlah ayat (ubin) | Tanzil | Kontigu (tanpa celah/tumpang) |
|---|---|---|---|---|
| QS 30 | 5 | 60 | 60 | OK |
| QS 31 | 5 | 34 | 34 | OK (dengan koreksi 12–19) |
| QS 35 | 8 | 45 | 45 | OK |
| QS 36 | 7 | 83 | 83 | OK (dengan koreksi 33–44) |
| QS 37 | 6 | 182 | 182 | OK |
| QS 38 | 8 | 88 | 88 | OK (dengan koreksi 27–29) |
| QS 39 | 7 | 75 | 75 | OK |
| QS 40 | 7 | 85 | 85 | OK |
| QS 41 | 12 | 54 | 54 | OK |
| QS 42 | 6 | 53 | 53 | OK |
| QS 50 | 7 | 45 | 45 | OK |
| **Total** | **78** | **804** | **804** | **11/11 OK** |

Silang judul bagian tafsir (di bawah tiap Analysis): konsisten penuh di
QS 31, 35, 36, 38, 40, 41, 42 (pengelompokan yang lebih kasar — beberapa
bagian Analysis digabung dalam satu judul tafsir); konsisten dengan satu
catatan di QS 37 (penomoran "Section IV" terlewat) dan QS 41 (penomoran
"Section II" dua kali); SEBAGIAN di QS 30 (potong batas 39/40 vs 45/46),
QS 39 (potong batas 20/21 dan 63/64), dan QS 50 (potong di 15/16 dalam
Analysis 4); QS 30 dan QS 42 tidak ditemukan judul "Section I" dalam
ekstraksi — rincian per surah di §3–§4.

## 8. Dampak angka bila C1–C11 disetujui semua apa adanya

- Hero: 165 → **176 model** (+11, semuanya sekuensial Islahi baru).
- Hijau: 100 → **111** (50 `validated` + 61 `validatedAttr`).
- DRAF: tetap 63. SEBAGIAN TERVALIDASI: tetap 2 (Nur 6/8, Mu'minun 5/8).
- RING_FOR_SURAH: tidak berubah (76 kunci) — tidak ada model cincin baru.
- Model Islahi tanpa tombol UI menjadi 56 (45 dari Gelombang 6–8 + 11 dari
  gelombang ini) — caveat §0 tetap berlaku sampai perbaikan tombol
  disetujui terpisah.
- Tidak ada model lama yang berubah status; tidak ada model yang dihapus.

## 9. Batasan dan yang tidak dilakukan

- Proposal-only: tidak ada edit prototipe, tanpa push GitHub, tanpa email,
  tanpa Agent37, tanpa penambahan daftar ILL, tanpa live browser, tanpa
  akses ulang berkas lain.
- QS 38 dan QS 50 hanya sebagai tambahan (batas brief) — bukan pengganti
  model utama yang ada (Neuwirth tripartit QS 38; Farrin App. A QS 50).
- Tidak dipakai: AlQuranCloud/quran-uthmani; tidak ada salinan tatweel dari
  Quran.com; Arab (bila dikutip di laporan ini) hanya dari Tanzil —
  semua kutipan lain adalah terjemahan Inggris Islahi (Saleem).
- Sumber gratis/legal saja: PDF lokal dari item archive.org yang sama dengan
  Gelombang 6–8; tidak ada unduhan baru ronde ini.
- Keterbatasan yang dicatat jujur: (a) status terjemahan tiap usulan tidak
  diverifikasi dari live (§0); (b) koreksi label §6 bertumpu pada isi +
  judul tafsir Islahi sendiri — bila pengguna menolak satu koreksi, butir
  terkait gugur (alternatif dicatat di teks usulan); (c) berkas ekstrak
  per-surah (`qs30.txt` … `qs50.txt`) dibuat di `/tmp/w9c/` yang bersifat
  ephemeral dan sudah tidak dipertahankan — sumber primernya tetap PDF
  lokal di `hidden_files/islahi-pdfs/` dengan md5 dan halaman PDF yang
  tercatat di §2–§3, sehingga seluruh pembacaan dapat diulang persis;
  (d) silang tafsir SEBAGIAN pada QS 30 dan QS 39 (§4) dicatat apa adanya.
