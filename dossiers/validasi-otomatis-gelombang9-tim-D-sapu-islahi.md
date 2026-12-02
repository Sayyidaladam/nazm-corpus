# Validasi Otomatis Gelombang 9 — Tim D: Sapu Pola Islahi "Analysis (of the Discourse / of the Meanings / —)" Jilid 8/9 (2026-12-02)

**Selesai — proposal-only.** Tidak ada berkas lain yang diubah, tidak ada edit
prototipe, tanpa push GitHub, tanpa email, tanpa Agent37, tanpa penambahan
daftar ILL, tanpa live browser. Mandat Gelombang 9 (Tim D).

**Hasil utama: 7 usulan putusan sementara (D1–D7) — semuanya model sekuensial
Islahi baru, dari PDF lokal yang dibaca penuh ronde ini — plus 2 surah yang
dicatat saja (QS 55 dan QS 101, §4) dan 23 surah terblokir yang statusnya
DIVERIFIKASI ULANG dari PDF jilid (§5, 0 temuan pembagian yang terlewat).**
Bila ke-7 usulan disetujui apa adanya: hero 165 → **172** (7 model baru,
semuanya sekuensial, tanpa pusat); hijau 100 → **107** (semuanya TERVALIDASI
atribusi; `validatedAttr` 50 → 57); DRAF tetap 63; SEBAGIAN TERVALIDASI tetap 2.
Tidak ada model DRAF lama yang naik status; tidak ada model yang dihapus;
tidak ada putusan yang dibalikkan. **Tidak ada putusan-dalam-putusan ronde
ini (§6: 0)** — ketujuh label Analysis mengubin persis seperti tercetak.

| Usulan | Objek | Rekomendasi |
|---|---|---|
| **D1** | QS 52 aṭ-Ṭūr — Islahi (3 bagian) | **MASUK model baru** `turIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **D2** | QS 53 an-Najm — Islahi (5 bagian) | **MASUK model baru** `najmIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **D3** | QS 54 al-Qamar — Islahi (3 bagian) | **MASUK model baru** `qamarIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **D4** | QS 56 al-Wāqi'ah — Islahi (6 bagian) | **MASUK model baru** `waqiahIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **D5** | QS 70 al-Ma'ārij — Islahi (4 bagian) | **MASUK model baru** `maarijIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat — TAMBAHAN (rentang identik dengan model linear DRAF `maarij` yang ada; lihat caveat §3/D5) |
| **D6** | QS 87 al-A'lā — Islahi (5 bagian) | **MASUK model baru** `alaIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **D7** | QS 88 al-Ghāshiyah — Islahi (4 bagian) | **MASUK model baru** `ghashiyahIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| — | QS 55 ar-Raḥmān | **TIDAK diusulkan** — tanpa bagian Analysis (§4); tiga bagian tafsir (1–30 / 31–45 / 46–78) dicatat sebagai LEAD, bukan usulan |
| — | QS 101 al-Qāri'ah | **TIDAK diusulkan** — tanpa bagian Analysis (§4); hanya Central Theme + Explanation per ayat |
| — | Terblokir (23 surah) | **Status terblokir DIVERIFIKASI** dari PDF jilid (§5); 0 pembagian bernomor ayat yang terlewat Gelombang 7 |

Penomoran: §9A berakhir di butir 187 (Gelombang 8; hero 165, hijau 100);
usulan di sini memakai nomor SEMENTARA D1–D7 sesuai brief koordinator
(koordinator menetapkan nomor §9A akhir, mulai 188). Kunci model (`*Islahi`)
adalah usulan — builder wajib memverifikasi terhadap artefak live sebelum
menerapkan; bila kunci sudah terpakai, pakai kunci lain dan catat. Kesembilan
kunci yang diperiksa ronde ini (`turIslahi`, `najmIslahi`, `qamarIslahi`,
`rahmanIslahi`, `waqiahIslahi`, `maarijIslahi`, `alaIslahi`,
`ghashiyahIslahi`, `qariahIslahi`) diperiksa terhadap `standar-korpus.md` DAN
`~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`: **0× di
keduanya** (grep, 2026-12-02). `alaCuypers` sudah dipakai QS 87 (1× standar,
6× prototipe) — berbeda dari `alaIslahi`, tidak bentrok.

## 0. Cara membaca laporan ini

- **"Dibaca penuh"** di sini berarti: berkas PDF jilid dibuka lewat
  `pdftotext -layout` lokal dan bagian "Analysis (of the Discourse / of the
  Meanings / —)"-nya dibaca sampai rentang tiap bagian terverifikasi terhadap
  jumlah ayat Tanzil (bukan hanya cuplikan pencarian). Ketujuh surah usulan
  dibaca dengan cara ini; tiap entri §3 mencatat jilid, halaman PDF, halaman
  cetak, dan jumlah baris ekstrak Analysis yang dibaca ("baris ekstrak
  Analysis" = baris dari judul "Analysis…" sampai sebelum "Text and
  Translation").
- **Model sekuensial ≠ model cincin.** Ke-7 usulan adalah pembagian
  bagian-bagian berurutan menurut Islahi (*Tadabbur-i Qur'an*, terj. Inggris
  Saleem, edisi yang sama dengan Gelombang 6–8 — item archive.org
  `islahi_tadabbur_al_quran`). Tidak ada klaim pusat, tidak ada pasangan
  cermin; `pivotIndex: -1`.
- **Preseden label TERVALIDASI (atribusi) untuk model sekuensial:** Farahi QS 51
  (TERVALIDASI atribusi); Neuwirth QS 38 (tripartit, TERVALIDASI atribusi);
  kerangka tujuh kelompok + 41 pasangan Islahi (TERVALIDASI atribusi edisi
  Inggris); empat model Islahi Gelombang 6 (§9A 142–145); 34 model Islahi
  Gelombang 7 (§9A 146–179); tujuh model Islahi Gelombang 8 (§9A 180–186).
  "TERVALIDASI" di sini berarti atribusi terverifikasi dari primer yang dibaca
  langsung, BUKAN kebenaran skema. Bila pengguna menilai satu saksi tafsir
  belum cukup untuk entri model baru, tiap usulan yang sama dapat masuk
  sebagai DRAF — alternatif itu dicatat di tiap usulan.
- **K4 dijaga:** tidak ada satu pun usulan yang bersandar pada Heavenly Order /
  AyahGuide / QuranClub saja. Tidak ada usulan yang memakai TafsirLab.
  (Catatan: model linear DRAF `maarij` yang sudah ada di live memang
  bersandar pada konvergensi Quran Architecture + AyahGuide + Corpus
  Coranicum — tetapi usulan D5 TIDAK bersandar pada ketiganya; ia bersandar
  pada Analysis Islahi yang dibaca langsung ronde ini.)
- **Caveat tombol UI Islahi (wajib di tiap usulan, lihat §9A 142):** data +
  MODEL_NAMES model Islahi Gelombang 6–8 masuk, TETAPI tombol pemilih model +
  kunci i18n `btn*Islahi` belum ditambahkan sehingga model-model itu belum
  dapat dipilih di UI. Penambahan tombol adalah perbaikan terpisah yang
  memerlukan persetujuan pengguna dan TIDAK dilakukan dalam gelombang ini.
  Ke-7 usulan di sini membawa caveat yang sama: **bila disetujui, yang masuk
  adalah lapisan data saja; tombol = perbaikan terpisah.**
- **Metode baca (dicatat jujur):** PDF lokal di
  `hidden_files/islahi-pdfs/` diekstrak dengan `pdftotext -layout` (tanpa
  unduhan baru, tanpa browser). Satu halaman PDF = satu chunk yang
  dipisahkan `\f` dalam hasil ekstraksi (jumlah `\f` = jumlah halaman PDF
  persis: vol. 8 = 522, vol. 9 = 504), sehingga halaman PDF tiap bagian
  Analysis dapat dipetakan secara eksak. Ubin tiap usulan diverifikasi secara
  programatik terhadap
  `hidden_files/tanzil/quran-uthmani-txt2.txt` (7/7 OK, §7). Silang tambahan:
  judul-judul bagian tafsir ("Section …: Verses (…)" di bawah Analysis, atau
  kelompok terjemahan "(x-y)" bila surah itu tanpa judul Section)
  dicocokkan dengan label Analysis — hasilnya per surah di §3 (§7).
  Ekstraksi ronde ini tersimpan di `hidden_files/w9d-scratch/vol8.txt` dan
  `vol9.txt` (plus berkas per-surah `qs52/53/54/55/56/70/87/88/101.txt` dan
  `blk-qs*.txt` untuk §5).
- **Terjemahan:** status terjemahan tiap usulan TIDAK diverifikasi ronde ini
  (tidak dibaca dari live). Builder yang menerapkan wajib menyatakan jujur di
  `modelNote`: iris dari terjemahan DRAF model yang ada bila tersedia
  (partisi tanpa kehilangan; tetap DRAF Kemenag 2019/Saheeh), atau kosongkan
  (`trans` kosong) bila tidak ada — seperti Gelombang 7 (14 diiris, 20 kosong)
  dan Gelombang 8. QS 70 hampir pasti dapat diiris persis (rentang identik
  dengan `maarij`); QS 52, 53, 54, 56, 87, 88 mungkin dapat diiris dari model
  tripartit Farrin yang ada (keputusan builder, diverifikasi live).
- **Dua surah TIDAK diusulkan meski masuk daftar tugas (§4):** QS 55 dan
  QS 101 ternyata TIDAK punya bagian Analysis sama sekali di jilid ini —
  bukan karena terlewat baca, melainkan karena strukturnya memang demikian
  (QS 55: pendahuluan "Tone of the Sūrah…" + prosa koherensi tanpa nomor
  ayat; QS 101: hanya Central Theme + Explanation per ayat). Keduanya
  dilaporkan jujur dengan bukti, bukan dipaksakan menjadi usulan.

## 1. Penetapan kandidat — status kini per surah

Dasar: `standar-korpus.md` §9A 187 (Gelombang 8: hero 165, hijau 100 = 50
`validated` + 50 `validatedAttr`, DRAF 63, SEBAGIAN 2) dan pembacaan live
`~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` ronde ini
(judul + `mapStatus` tiap kunci, diverifikasi 2026-12-02).

| Surah | Status kini di prototipe (per standar-korpus + live) | Usulan |
|---|---|---|
| QS 52 aṭ-Ṭūr | Model `tur` live: tripartit Farrin 2014 App. A (A 1–28 / B 29–43 / A′ 44–49), `mapStatus: "validated"` | D1 — model baru (tambahan) |
| QS 53 an-Najm | Model `najm` live: tripartit Farrin 2014 App. A, `mapStatus: "validated"` | D2 — model baru (tambahan) |
| QS 54 al-Qamar | Model `qamar` live: tripartit Farrin 2014, `mapStatus: "validated"` | D3 — model baru (tambahan) |
| QS 55 ar-Raḥmān | Model `rahman` live: tripartit Farrin 2014, `mapStatus: "validated"` | — TIDAK diusulkan (§4) |
| QS 56 al-Wāqi'ah | Model `waqiah` live: tripartit Farrin 2014 App. A, `mapStatus: "validated"` | D4 — model baru (tambahan) |
| QS 70 al-Ma'ārij | Model `maarij` live: linear 4 tahap 1–7 / 8–18 / 19–35 / 36–44, DRAF (tanpa `mapStatus`), `pivotIndex: -1`; + `maarijHO` cincin DRAF | D5 — model baru (tambahan; rentang identik dengan `maarij`) |
| QS 87 al-A'lā | Model `ala` live: tripartit Farrin 2020 (A 1–5 / B 6–8 / A′ 9–19), `mapStatus: "validated"`; + varian `alaCuypers` (atribusi TERVALIDASI, skema DRAF, §9A 91) | D6 — model baru (tambahan) |
| QS 88 al-Ghāshiyah | Model `ghashiyah` live: tripartit Farrin 2020 (A 1–16 / B 17–20 / A′ 21–26), `mapStatus: "validated"` | D7 — model baru (tambahan) |
| QS 101 al-Qāri'ah | Model `qariah` live: cermin Cuypers 2011, TERVALIDASI (atribusi, `validatedAttr`, §9A 1) — model utama, tetap | — TIDAK diusulkan (§4) |

Semua usulan D1–D7 adalah model TAMBAHAN; tidak satu pun mengganti atau
mengubah model yang ada — termasuk tripartit Farrin App. A QS 50/51/52/53/56
yang tetap seperti semula, dan model utama QS 101 (§9A 1) yang tetap.

## 2. Daftar berkas (PDF lokal, dibaca ronde ini)

Edisi: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem) —
jilid-jilid dari item archive.org `islahi_tadabbur_al_quran`, sama dengan yang
dipakai Gelombang 6–8. Semua berkas sudah ada lokal; tidak ada unduhan baru.

| Jilid | Berkas lokal | Hal. PDF | md5 | Surah yang dibaca |
|---|---|---|---|---|
| Vol. 8 (QS 52–72) | `_vol_8_sura_52_through_72.pdf` | 522 | `c300d118d626a48b5a6f5fda1ff5106b` | QS 52, 53, 54, 55, 56, 68, 70, 71, 72 |
| Vol. 9 (QS 73–114) | `_vol_9_sura_73_through_114.pdf` | 504 | `dc94c332da8d014c504c12f290c05e12` | QS 87, 88, 91, 93, 94, 95, 97, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114 |

Konvensi penomoran cetak berbeda antar jilid (terverifikasi dari header
berjalan): **Vol. 8 memakai paginasi kontinu** (halaman cetak = halaman PDF;
mis. QS 53 PDF hlm. 40 = cetak 40), sedangkan **Vol. 9 memakai paginasi
per-surah** (halaman cetak 1, 2, 3… di dalam tiap surah; mis. QS 87 PDF
hlm. 244 = cetak 2). Keduanya dicatat per entri di §3–§5.

Judul bagian Analysis bervariasi ("Analysis of the Discourse" untuk QS 52,
53, 54, 56, 70, 87, 88; "Analysis of the Sūrah" / "Analysis of the Sūrah's
Meanings" untuk QS 93, 94, 106 yang terblokir) — semuanya bagian yang sama
fungsinya dan semuanya dikutip apa adanya. Tema tiap bagian diringkas dalam
bahasa Indonesia dari teks Islahi langsung; kutipan Inggris kunci dicantumkan
bila menjadi bukti rentang atau pasangan.

## 3. Usulan per surah (D1–D7) — temuan + bukti + teks usulan putusan

### D1. QS 52 aṭ-Ṭūr — 3 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah al-Ṭūr —
  Vol. 8, PDF hlm. 9–10, cetak hlm. 9–10. "Analysis of the Discourse".
  Dibaca penuh: 40 baris ekstrak Analysis.
- Tiga bagian: (1) **1–16** pendahuluan: ancaman keras bagi Quraisy yang
  keras kepala — azab yang dijanjikan pasti datang, tak dapat ditolak; lalu
  gambaran Hari Kiamat dan nasib pendusta; (2) **17–28** gambaran nikmat
  hidup bahagia bagi mukmin, berbanding terbalik dengan pendusta; nikmat
  khusus: Allah menyatukan orang tua dengan anak-anak mereka yang dibesarkan
  dalam ketaatan akhirat (yang rendah diangkat, yang tinggi tidak diturunkan);
  (3) **29–49** penutup: hiburan bagi Nabi — abaikan alasan-alasan yang
  dibuat-buat kaum kafir untuk menolak kenabian; terus mengingatkan; skema
  mereka akan hancur; ada azab dunia sebelum azab Akhirat; sabar menanti
  keputusan Tuhan dalam lindungan-Nya, perkuat dengan salat malam dan
  subuh.
- Ubin: 16+12+21 = 49 = total Tanzil QS 52. **OK.**
- Silang tafsir: Section I: Verses (1-28) (= bagian 1 + 2); Section II:
  (Verses 29-49) (= bagian 3). Konsisten penuh.
- Catatan kelompok/pasangan: "This is the third sūrah of this group" —
  kelompok yang bermula dari Qāf (QS 50); QS 56 menyebut kelompok ini
  berakhir di QS 56 (lihat D4). Tidak ada kalimat "counterpart" di QS 52
  sendiri; dukungan pasangan 52↔53 datang dari sisi QS 53 (lihat D2:
  "counterpart of Sūrah al-Ṭūr").
- Status kini: QS 52 punya model `tur` (tripartit Farrin 2014 App. A,
  TERVALIDASI). Usulan ini model tambahan, tidak mengubah model itu.

> **D1. QS 52 aṭ-Ṭūr — model sekuensial Islahi (3 bagian) MASUK sebagai
> model baru `turIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 9 Tim D — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah al-Ṭūr — "Analysis of the Discourse": tiga bagian — **dibaca penuh
> 2026-12-02** dari PDF lokal Vol. 8
> (`hidden_files/islahi-pdfs/_vol_8_sura_52_through_72.pdf`, PDF hlm. 9–10;
> md5 `c300d118d626a48b5a6f5fda1ff5106b`). Tiga bagian: (1) 1–16 ancaman
> azab pasti datang + gambaran Hari Kiamat; (2) 17–28 nikmat surga bagi
> mukmin + penyatuan dengan anak keturunan; (3) 29–49 penutup (hiburan bagi
> Nabi, abaikan alasan kafir, sabar + salat malam/subuh). Model ini
> **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI
> (atribusi) mengikuti preseden model sekuensial: Farahi QS 51, Neuwirth
> QS 38, kerangka/pasangan Islahi, §9A 142–145, 146–179 dan 180–186 —
> atribusi terverifikasi dari primer yang dibaca langsung, bukan kebenaran
> skema. **Tidak berubah:** model `tur` yang ada (tripartit Farrin 2014
> App. A, TERVALIDASI) tidak berubah. **Alternatif:** masuk sebagai DRAF
> bila pengguna menilai satu saksi belum cukup. **Caveat tombol/UI:** lihat
> §0 — lapisan data saja; tombol = perbaikan terpisah (§9A 142).
> **Verifikasi pasca-penerapan (wajib):** kunci `turIslahi` 1×; 3 segmen
> dengan rentang di atas; hero 165 → 166 (bila hanya butir ini) / 172
> (bila D1–D7 semua). **Status penerapan: BELUM DITERAPKAN —
> proposal-only.**

### D2. QS 53 an-Najm — 5 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah al-Najm —
  Vol. 8, PDF hlm. 39–41, cetak hlm. 39–41. "Analysis of the Discourse".
  Dibaca penuh: 84 baris ekstrak Analysis.
- Lima bagian: (1) **1–18** pendahuluan: Qur'an yang dibacakan bukanlah
  karya dukun atau peramal — Allah sendiri mewahyukannya kepada Nabi
  melalui malaikat-Nya yang paling tepercaya; penglihatan Nabi tentang
  wahyu dan Jibril benar-benar nyata, bukan ilusi; (2) **19–28** peringatan
  bagi musyrik Makkah: berhala-berhala palsu itu hanya nama rekaan tanpa
  realitas; dugaan tak menggantikan kebenaran; syafaat malaikat tak berguna
  tanpa izin Allah; (3) **29–32** hiburan bagi Nabi: berpalinglah dari
  pengejar dunia yang acuh pada pesan Allah; Allah paling tahu siapa yang
  tersesat dan siapa yang lurus; hanya yang menjauhi dosa besar dan
  kekejian yang diberi balasan, Allah Maha Pengampun; (4) **33–55** celaan
  keras atas orang yang kikir berinfak dan mengandalkan nasab Ibrahim dan
  Musa untuk masuk surga — derajat kedua nabi itu karena pengorbanan,
  bukan nasab; tiap orang hanya mendapat amalnya sendiri; Allah semata
  pemberi lapang/sempit, hidup/mati, kaya/miskin; nasib 'Ād dan Thamūd
  sebagai pelajaran; (5) **56–62** penutup: kembali ke awal — Qur'an bukan
  karya peramal, melainkan Peringatan seperti kitab-kitab sebelumnya; saat
  yang dijanjikan sudah dekat; jangan tertawa, sujudlah kepada Allah.
- Ubin: 18+10+4+23+7 = 62 = total Tanzil QS 53. **OK.**
- Silang tafsir: Section I: (Verses 1-18) (= bagian 1); Section II: Verses
  (19-30) (= bagian 2 + awal bagian 3, ay. 29–30); Section III: (Verses
  31-53) (= sisa bagian 3, ay. 31–32 + sebagian bagian 4, ay. 33–53);
  Section IV: (Verses 56-62) (= bagian 5). **Cacat kecil judul tafsir
  (dicatat jujur, tidak memengaruhi ubin Analysis):** ay. 54–55 tidak
  tercakup judul bagian tafsir mana pun — dibahas di akhir teks Section III
  (PDF hlm. 71, pembahasan 'Ād dan Thamūd, ay. 50–53 berlanjut ke 54–55);
  Analysis (33-55) sendiri eksplisit.
- Catatan pasangan: "This sūrah is the counterpart of Sūrah al-Ṭūr, the
  previous sūrah. The central theme of both sūrahs is the same:
  substantiation of reward and punishment" — mendukung lapisan pasangan
  52↔53 yang sudah dikenal, bukan usulan baru. Tambahan: ayat terakhir
  QS 52 ("wa min al-layl fa-sabbiḥhu wa adbār al-nujūm") "very aptly
  dovetails into" ayat pembuka QS 53 ("wa al-najm idhā hawā").
- Status kini: QS 53 punya model `najm` (tripartit Farrin 2014 App. A,
  TERVALIDASI). Usulan ini model tambahan, tidak mengubah model itu.

> **D2. QS 53 an-Najm — model sekuensial Islahi (5 bagian) MASUK sebagai
> model baru `najmIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 9 Tim D — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah al-Najm — "Analysis of the Discourse": lima bagian — **dibaca penuh
> 2026-12-02** dari PDF lokal Vol. 8 (PDF hlm. 39–41; md5
> `c300d118d626a48b5a6f5fda1ff5106b`). Lima bagian: (1) 1–18 Qur'an bukan
> karya dukun/peramal, wahyu via Jibril; (2) 19–28 berhala hanya nama
> rekaan, syafaat tanpa izin tak berguna; (3) 29–32 berpaling dari pengejar
> dunia; (4) 33–55 celaan atas yang kikir + mengandalkan nasab Ibrahim/Musa;
> nasib 'Ād dan Thamūd; (5) 56–62 penutup (saat sudah dekat, sujudlah).
> Model ini **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat. Label
> TERVALIDASI (atribusi) mengikuti preseden yang sama dengan D1. Catatan
> pasangan: Islahi menyatakan QS 53 pasangan QS 52. **Tidak berubah:**
> model `najm` yang ada (tripartit Farrin 2014 App. A, TERVALIDASI) tidak
> berubah. **Alternatif:** masuk sebagai DRAF bila pengguna menilai satu
> saksi belum cukup. **Caveat tombol/UI:** lihat §0. **Verifikasi
> pasca-penerapan (wajib):** kunci `najmIslahi` 1×; 5 segmen dengan rentang
> di atas; hero 165 → 166 / 172. **Status penerapan: BELUM DITERAPKAN —
> proposal-only.**

### D3. QS 54 al-Qamar — 3 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Surah al-Qamar —
  Vol. 8, PDF hlm. 77–78, cetak hlm. 77–78. "Analysis of the Discourse".
  Dibaca penuh: 40 baris ekstrak Analysis.
- Tiga bagian: (1) **1–8** Nabi diyakinkan: jangan peduli orang keras
  kepala yang menuntut melihat azab yang dijanjikan — tanda terbesar pun
  takkan membuat mereka beriman karena mereka mengikuti hawa nafsu; kisah
  umat terdahulu mestinya jadi pelajaran; Nabi diperintah meninggalkan
  mereka sampai hari penyeru memanggil mereka ke neraka, mereka bangkit
  dari kubur seperti belalang yang berserakan; (2) **9–42** Quraisy
  diperintah mengambil pelajaran dari nasib kaum Nuh, 'Ād, Thamūd, Lut dan
  Fir'aun — semuanya mendustakan rasul masing-masing; besar nikmat Allah
  bahwa Dia menurunkan Qur'an untuk memperingatkan dan memudahkannya
  sebagai pengingat ("fa-hal min muddakir" berulang); (3) **43–55**
  peringatan Quraisy: Allah tak pernah membiarkan kafir lolos — apakah
  mereka mengira punya surat pembebasan atau dapat membela diri di akhirat?
  Allah takkan menyamakan kafir dan orang saleh; kafir dilempar ke neraka,
  orang bertakwa diberi surga.
- Ubin: 8+34+13 = 55 = total Tanzil QS 54. **OK.**
- Silang tafsir: Section I: Verses (1-8) (= bagian 1); Section II: Verses
  (9-17); Section III: Verses (18-42); "Section III" (sic — seharusnya IV):
  Verses (49-55). **Cacat kecil judul tafsir (dicatat jujur, tidak
  memengaruhi ubin Analysis):** ay. 43–48 tidak punya judul bagian tafsir
  tersendiri — dibahas dalam teks bagian terakhir (kelompok terjemahan
  (43-45) dan (47-48) di PDF hlm. 99); penomoran bagian tafsir tergelincir
  ("Section III" tertulis dua kali). Analysis (43-55) sendiri eksplisit.
- Catatan hubungan: "This sūrah begins with the topic the previous sūrah
  ended on" — QS 53 berakhir "azifat al-āzifah" (53:57), QS 54 dibuka
  "iqtarabat al-sā'ah wa inshaqqa al-qamar"; kesamaan lain: bintang
  terbit/terbenam sebagai bukti di QS 53, bulan terbelah sebagai bukti di
  QS 54. Bukan kalimat pasangan eksplisit.
- Status kini: QS 54 punya model `qamar` (tripartit Farrin 2014,
  TERVALIDASI). Usulan ini model tambahan, tidak mengubah model itu.

> **D3. QS 54 al-Qamar — model sekuensial Islahi (3 bagian) MASUK sebagai
> model baru `qamarIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 9 Tim D — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Surah al-Qamar — "Analysis of the Discourse": tiga bagian — **dibaca
> penuh 2026-12-02** dari PDF lokal Vol. 8 (PDF hlm. 77–78; md5
> `c300d118d626a48b5a6f5fda1ff5106b`). Tiga bagian: (1) 1–8 Nabi dihibur
> (penuntut tanda azab takkan beriman); (2) 9–42 pelajaran dari kaum Nuh,
> 'Ād, Thamūd, Lut, Fir'aun + Qur'an dimudahkan; (3) 43–55 peringatan
> Quraisy (tak ada pengecualian; neraka vs surga). Model ini
> **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI
> (atribusi) mengikuti preseden yang sama dengan D1. **Tidak berubah:**
> model `qamar` yang ada (tripartit Farrin 2014, TERVALIDASI) tidak
> berubah. **Alternatif:** masuk sebagai DRAF bila pengguna menilai satu
> saksi belum cukup. **Caveat tombol/UI:** lihat §0. **Verifikasi
> pasca-penerapan (wajib):** kunci `qamarIslahi` 1×; 3 segmen dengan rentang
> di atas; hero 165 → 166 / 172. **Status penerapan: BELUM DITERAPKAN —
> proposal-only.**

### D4. QS 56 al-Wāqi'ah — 6 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah al-Wāqi‘ah —
  Vol. 8, PDF hlm. 135–136, cetak hlm. 135–136. "Analysis of the Discourse".
  Dibaca penuh: 72 baris ekstrak Analysis.
- Enam bagian: (1) **1–10** surah dibuka dengan penegasan Hari Kiamat
  pasti datang, tanpa keraguan; hari itu menilai manusia menurut iman dan
  amal — mengangkat banyak orang dan merendahkan banyak orang; manusia
  terbagi tiga golongan: aṣḥāb al-yamīn, aṣḥāb al-shimāl, sābiqūn
  al-awwalūn; (2) **11–26** sābiqūn al-awwalūn yang paling dekat dengan
  Allah — rincian nikmat surga mereka dan sifat-sifat yang membuat mereka
  layak; (3) **27–40** aṣḥāb al-yamīn di tempat kedua — nikmat surga dan
  karakter luhur mereka; (4) **41–48** nasib aṣḥāb al-shimāl dan beberapa
  dosa besar mereka; (5) **49–74** peringatan bagi Quraisy yang sombong:
  mereka akan berakhir seperti aṣḥāb al-shimāl bila terus menyimpang dan
  mendustakan Nabi — dengan bukti-bukti yang gamblang tentang Hari
  Pembalasan yang hanya dapat ditolak orang keras kepala; (6) **75–96**
  penutup: kedudukan Qur'an yang agung, jauh dari jangkauan setan; peringatan
  terakhir bagi Quraisy; berbahagialah yang hari ini berjuang menjadi
  aṣḥāb al-yamīn dan sābiqūn, yang lain berakhir di kalangan aṣḥāb
  al-shimāl.
- Ubin: 10+16+14+8+26+22 = 96 = total Tanzil QS 56. **OK.**
- Silang tafsir: Section I (Verses 1-56) (= bagian 1–4 + bagian 5 s.d.
  ay. 56); Section II (Verses 57-74) (= sisa bagian 5); Section III
  (Verses 75-96) (= bagian 6). Pengelompokan kasar yang memotong bagian 5
  di 56/57 — konsisten sebagai silang, bukan cacat rentang.
- Catatan kelompok: "This is the seventh sūrah of this group and on it ends
  its Makkan sūrahs. It summarizes the entire discussion regarding reward
  and punishment mentioned from Sūrah Qāf till Sūrah al-Raḥmān" — kelompok
  QS 50–56; QS 56 merangkum seluruh pembahasan balasan dari QS 50 s.d. 55.
  (QS 57 menyatakan QS 56 pasangannya, §9A 142 — dari sisi QS 57, sudah
  dikenal.)
- Status kini: QS 56 punya model `waqiah` (tripartit Farrin 2014 App. A,
  TERVALIDASI). Usulan ini model tambahan, tidak mengubah model itu.

> **D4. QS 56 al-Wāqi'ah — model sekuensial Islahi (6 bagian) MASUK sebagai
> model baru `waqiahIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa
> pusat (DIAJUKAN 2026-12-02; Gelombang 9 Tim D — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah al-Wāqi‘ah — "Analysis of the Discourse": enam bagian — **dibaca
> penuh 2026-12-02** dari PDF lokal Vol. 8 (PDF hlm. 135–136; md5
> `c300d118d626a48b5a6f5fda1ff5106b`). Enam bagian: (1) 1–10 Hari Kiamat
> pasti, tiga golongan; (2) 11–26 sābiqūn (nikmat + sifat); (3) 27–40
> aṣḥāb al-yamīn (nikmat + sifat); (4) 41–48 aṣḥāb al-shimāl (nasib +
> dosa); (5) 49–74 peringatan bagi Quraisy yang sombong + bukti Hari
> Pembalasan; (6) 75–96 penutup (kedudukan Qur'an, peringatan terakhir).
> Model ini **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat. Label
> TERVALIDASI (atribusi) mengikuti preseden yang sama dengan D1. **Tidak
> berubah:** model `waqiah` yang ada (tripartit Farrin 2014 App. A,
> TERVALIDASI) tidak berubah. **Alternatif:** masuk sebagai DRAF bila
> pengguna menilai satu saksi belum cukup. **Caveat tombol/UI:** lihat §0.
> **Verifikasi pasca-penerapan (wajib):** kunci `waqiahIslahi` 1×; 6 segmen
> dengan rentang di atas; hero 165 → 166 / 172. **Status penerapan: BELUM
> DITERAPKAN — proposal-only.**

### D5. QS 70 al-Ma'ārij — 4 bagian, DIBACA PENUH → usulan (tambahan; rentang identik dengan model linear DRAF yang ada)

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah al-Ma‘ārij —
  Vol. 8, PDF hlm. 463–464, cetak hlm. 463–464. "Analysis of the Discourse".
  Dibaca penuh: 46 baris ekstrak Analysis.
- Empat bagian: (1) **1–7** teguran bagi orang-orang yang mengganggu Nabi
  dengan meminta disegerakan azab — azab itu pasti datang atas kafir dan
  tak seorang pun dapat menolaknya; jangan ukur jangka waktu Allah dengan
  ukuran manusia (malaikat dan Jibril menempuh sehari yang sama dengan
  50.000 tahun); Nabi diperintah sabar — yang mereka anggap jauh, dekat di
  sisi Allah; (2) **8–18** gambaran Hari Kiamat: langit seperti minyak
  mendidih, gunung seperti bulu yang disisir; tak ada lagi kelompok kuat;
  tiap orang ingin menebus diri dengan kerabat, keluarga dan sukunya;
  api neraka menarik orang yang berpaling dari seruan dan menimbun harta;
  (3) **19–35** tabiat manusia: gelisah dan mengeluh bila ditimpa
  kesusahan, sombong dan kikir bila diberi kelapangan — kecuali orang-orang
  salat: yang menyisihkan hak fakir-miskin dari hartanya, takut pada Hari
  Kiamat, menjaga kesucian, amanah dan janji, teguh dalam kesaksian, tekun
  salat — merekalah yang dimuliakan di surga; (4) **36–44** keheranan atas
  orang-orang yang berkerumun mendesak Nabi untuk diam saat mendengar
  tentang azab — dengan klaim palsu bahwa mereka akan mendapat lebih banyak
  nikmat di akhirat; mereka diingatkan penciptaan mereka dan kemudahan
  Allah menciptakan kedua kali; Nabi diperintah membiarkan mereka
  tenggelam dalam omong kosong sampai hari yang dijanjikan, saat mereka
  keluar dari kubur dengan mata tertunduk dan kehinaan meliputi mereka.
- Ubin: 7+11+17+9 = 44 = total Tanzil QS 70. **OK.**
- Silang tafsir: surah ini tanpa judul "Section"; kelompok terjemahan
  (1-7), (8-14), (15-18), (19-35), (36-39), (40-44) memurnikan bagian
  Analysis: (8-14)+(15-18) = bagian 2; (36-39)+(40-44) = bagian 4.
  Konsisten penuh.
- **Caveat kejujuran (wajib dibaca sebelum memutuskan):** keempat rentang
  ini IDENTIK dengan model linear DRAF `maarij` yang sudah ada di live
  ("Struktur linear — Al-Ma'arij (QS 70): 4 tahap 1–7 / 8–18 / 19–35 /
  36–44 — BUKAN cincin tingkat surah (DRAF)", tanpa `mapStatus`,
  `pivotIndex: -1`; sumbernya konvergensi tiga sumber yang dibaca langsung
  2026-12-01: Quran Architecture + AyahGuide + Corpus Coranicum). Usulan
  D5 TIDAK menambah segmentasi baru — nilai tambahnya adalah ATRIBUSI:
  untuk pertama kalinya pembagian empat tahap ini bersandar pada SATU
  sumber primer (Analysis Islahi, dibaca langsung ronde ini) dengan label
  TERVALIDASI (atribusi), bukan pada konvergensi tiga sumber yang dua di
  antaranya di bawah ambang K4. Bila pengguna menilai model kedua dengan
  segmen identik itu mubazir, butir ini dapat DITOLAK tanpa merugikan apa
  pun (model `maarij` DRAF tetap ada). Alternatif lain — menganotasi model
  `maarij` yang ada dengan saksi Islahi — adalah keputusan TERPISAH yang
  tidak diusulkan di sini (mengubah model yang ada, bukan menambah model).
- Catatan pasangan: "This sūrah is the counterpart of Sūrah al-Ḥāqqah, the
  previous sūrah. There is no basic difference in the central themes of the
  two" — mendukung lapisan pasangan 69↔70 yang sudah dikenal, bukan usulan
  baru.
- Status kini: QS 70 punya model `maarij` (linear DRAF, rentang identik)
  dan `maarijHO` (cincin DRAF). Usulan ini model tambahan; tidak mengubah
  keduanya.

> **D5. QS 70 al-Ma'ārij — model sekuensial Islahi (4 bagian) MASUK sebagai
> model baru `maarijIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa
> pusat (DIAJUKAN 2026-12-02; Gelombang 9 Tim D — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah al-Ma‘ārij — "Analysis of the Discourse": empat bagian — **dibaca
> penuh 2026-12-02** dari PDF lokal Vol. 8 (PDF hlm. 463–464; md5
> `c300d118d626a48b5a6f5fda1ff5106b`). Empat bagian: (1) 1–7 teguran bagi
> yang minta disegerakan azab, sabar; (2) 8–18 gambaran Hari Kiamat
> (langit seperti minyak, gunung seperti bulu, tebusan tak berguna);
> (3) 19–35 tabiat manusia gelisah/kikir kecuali orang salat; (4) 36–44
> keheranan atas pendesak Nabi + ancaman Hari yang dijanjikan. Model ini
> **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI
> (atribusi) mengikuti preseden yang sama dengan D1. Catatan pasangan:
> Islahi menyatakan QS 70 pasangan QS 69. **Caveat identitas segmen:**
> keempat rentang ini IDENTIK dengan model linear DRAF `maarij` yang sudah
> ada — usulan ini menambah atribusi primer TERVALIDASI, bukan segmentasi
> baru; bila pengguna menilai duplikasi segmen itu mubazir, tolak butir ini
> (model `maarij` tetap DRAF). **Tidak berubah:** model `maarij` (linear
> DRAF) dan `maarijHO` (cincin DRAF) tetap seperti semula. **Alternatif:**
> masuk sebagai DRAF bila pengguna menilai satu saksi belum cukup.
> **Caveat tombol/UI:** lihat §0. **Verifikasi pasca-penerapan (wajib):**
> kunci `maarijIslahi` 1×; 4 segmen dengan rentang di atas; hero 165 → 166
> / 172. **Status penerapan: BELUM DITERAPKAN — proposal-only.**

### D6. QS 87 al-A'lā — 5 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah A‘lā —
  Vol. 9, PDF hlm. 243–244, cetak hlm. 1–2 (paginasi per-surah). "Analysis
  of the Discourse" ("Following is the sequence of the discourse of the
  sūrah:"). Dibaca penuh: 29 baris ekstrak Analysis.
- Lima bagian: (1) **1–5** Nabi diperintah terus-menerus bertasbih kepada
  Allah dan diingatkan sifat-sifat Allah yang menunjukkan segala
  pekerjaan-Nya tampil bertahap dan berurutan menurut hikmah-Nya — seperti
  tumbuhan yang perlahan menjadi hijau lebat, kemampuan fisik dan intelektual
  manusia pun mencapai puncaknya secara bertahap; (2) **6–8** kabar gembira:
  Nabi pun akan diperlakukan menurut hukum itu — nikmat wahyu akan
  mencapai puncaknya dan diajarkan sedemikian rupa hingga ia takkan lupa
  satu kata pun (kecuali yang Allah kehendaki); Allah tahu yang lahir dan
  yang tersembunyi; dari kesulitan Dia ciptakan kemudahan; (3) **9–13**
  Nabi diperintah tidak mengejar orang keras kepala — ia tidak bertanggung
  jawab membuat mendengar orang yang tak mau mendengar; hanya yang takut
  pada Allah dan akhirat yang akan mendengar; yang celaka akan menghindar
  lalu melihat nasibnya; (4) **14–15** kabar gembira bagi yang beruntung:
  yang menyucikan diri, mengingat nama Tuhannya, lalu salat; (5) **16–19**
  teguran bagi kafir: kesalahan nyata mereka adalah mendahulukan dunia atas
  akhirat — padahal akhirat lebih baik dan kekal; ajaran ini juga ada dalam
  suhuf Ibrahim dan Musa.
- Ubin: 5+3+5+2+4 = 19 = total Tanzil QS 87. **OK.**
- Silang tafsir: surah ini tanpa judul "Section"; kelompok terjemahan
  (1-5), (6-8), (9-13), (14-15), (16-19) cocok PERSIS dengan kelima bagian
  Analysis. Konsisten penuh.
- Catatan hubungan: Sūrah Ṭāriq (QS 86) berakhir dengan perintah bersabar
  menanti keputusan Allah; QS 87 beralih menyapa Nabi langsung dengan kabar
  gembira — perubahan alamat ini tampak setidaknya pada sepuluh surah
  berikutnya; bila musuh disapa, itu sekunder. Tidak ada kalimat "counterpart"
  di QS 87 sendiri; dukungan pasangan 87↔88 datang dari sisi QS 88 (lihat
  D7: "forms a pair with Sūrah A'lā").
- Status kini: QS 87 punya model `ala` (tripartit Farrin 2020, TERVALIDASI)
  dan varian `alaCuypers` (atribusi TERVALIDASI, skema DRAF, §9A 91).
  Usulan ini model tambahan; `alaIslahi` berbeda dari `alaCuypers` dan
  tidak bentrok (kunci 0× di standar maupun prototipe). Tripartit Farrin
  (A 1–5 / B 6–8 / A′ 9–19) vs Islahi: bagian 1–2 Islahi sama dengan A/B
  Farrin; bagian 3–5 Islahi memecah A′ Farrin (9–19) menjadi 9–13 / 14–15 /
  16–19.

> **D6. QS 87 al-A'lā — model sekuensial Islahi (5 bagian) MASUK sebagai
> model baru `alaIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 9 Tim D — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah A‘lā — "Analysis of the Discourse": lima bagian — **dibaca penuh
> 2026-12-02** dari PDF lokal Vol. 9
> (`hidden_files/islahi-pdfs/_vol_9_sura_73_through_114.pdf`, PDF hlm.
> 243–244, cetak 1–2; md5 `dc94c332da8d014c504c12f290c05e12`). Lima bagian:
> (1) 1–5 bertasbih; segala pekerjaan Allah bertahap; (2) 6–8 kabar gembira
> (wahyu diajarkan hingga tak terlupakan; kemudahan); (3) 9–13 peringatan
> bagi yang mau mendengar; (4) 14–15 kabar gembira bagi yang menyucikan
> diri + salat; (5) 16–19 teguran (mendahulukan dunia; ajaran ini juga
> dalam suhuf Ibrahim dan Musa). Model ini **sekuensial**: `pivotIndex:
> -1`, tanpa klaim pusat. Label TERVALIDASI (atribusi) mengikuti preseden
> yang sama dengan D1. **Tidak berubah:** model `ala` (tripartit Farrin
> 2020, TERVALIDASI) dan varian `alaCuypers` (atribusi TERVALIDASI, skema
> DRAF) tidak berubah. **Alternatif:** masuk sebagai DRAF bila pengguna
> menilai satu saksi belum cukup. **Caveat tombol/UI:** lihat §0.
> **Verifikasi pasca-penerapan (wajib):** kunci `alaIslahi` 1×; 5 segmen
> dengan rentang di atas; hero 165 → 166 / 172. **Status penerapan: BELUM
> DITERAPKAN — proposal-only.**

### D7. QS 88 al-Ghāshiyah — 4 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah Ghāshiyah —
  Vol. 9, PDF hlm. 255–256, cetak hlm. 1–2 (paginasi per-surah). "Analysis
  of the Discourse". Dibaca penuh: 25 baris ekstrak Analysis.
- Empat bagian: (1) **1–6** nasib orang yang hidup di dunia dengan sama
  sekali mengabaikan akhirat: wajah tertunduk dan letih, masuk api yang
  menyala, minum dari mata air mendidih, makanan hanya duri yang tak
  menggemukkan dan tak menghilangkan lapar; (2) **7–16** gambaran
  keberhasilan orang yang hidup di dunia sambil takut pada akhirat: wajah
  berseri, puas dengan usahanya, di surga yang tinggi tanpa omong kosong,
  mata air mengalir, singgasana tinggi, gelas tertata, permadani dan bantal
  tersebar; (3) **17–20** rujukan pada tanda-tanda dunia yang menonjol
  (unta, langit, gunung, bumi) yang menunjukkan Pencipta alam semesta
  Maha Kuasa, Maha Bijaksana, Maha Penyayang — konsekuensi nyata sifat-sifat
  itu adalah datangnya hari keadilan yang memberi balasan bagi yang saleh
  dan hukuman bagi yang jahat; (4) **21–26** Nabi diyakinkan: yang ia
  peringatkan adalah kenyataan nyata dengan tanda-tanda yang sangat jelas;
  jangan putus asa karena sikap mereka — tugasnya hanya menyampaikan
  kebenaran, bukan memaksa; yang berpaling akan kembali kepada Allah dan
  dihisab.
- Ubin: 6+10+4+6 = 26 = total Tanzil QS 88. **OK.**
- Silang tafsir: surah ini tanpa judul "Section"; kelompok terjemahan
  (1-7), (8-16), (17-20), (21-26). **Perbedaan satu ayat pada batas bagian
  1/2 (dicatat jujur, bukan koreksi):** Analysis membagi 1–6 / 7–16,
  sedangkan kelompok terjemahan membagi 1–7 / 8–16 — ay. 7 ("tiada makanan
  bagi mereka kecuali duri") secara tematik melanjutkan uraian makanan
  orang celaka (ay. 1–6), tetapi label Analysis menempatkannya di awal
  bagian 2. Kedua pembagian mengubin 26 ayat; label Analysis dipertahankan
  apa adanya sebagai sumber usulan (bukan dibetulkan diam-diam); bila
  pengguna menilai batas terjemahan lebih tepat, itu putusan terpisah —
  bukan putusan-dalam-putusan ronde ini, karena label cetak tidak
  tumpang tindih, tidak duplikat, dan tidak mustahil (§6).
- Catatan pasangan: "This sūrah forms a pair with Sūrah A‘lā, the previous
  sūrah. There is no essential difference between the central themes of both
  sūrahs" — mendukung lapisan pasangan 87↔88 yang sudah dikenal, bukan
  usulan baru. (Juga: motif "remind them if reminding them is beneficial"
  dari QS 87 dirujuk di akhir pendahuluan QS 88 — lihat erratum sitasi di
  §4.)
- Status kini: QS 88 punya model `ghashiyah` (tripartit Farrin 2020,
  TERVALIDASI). Usulan ini model tambahan, tidak mengubah model itu.
  Tripartit Farrin (A 1–16 / B 17–20 / A′ 21–26) vs Islahi: bagian 3–4
  Islahi sama dengan B/A′ Farrin; bagian 1–2 Islahi memecah A Farrin
  (1–16) menjadi 1–6 / 7–16.

> **D7. QS 88 al-Ghāshiyah — model sekuensial Islahi (4 bagian) MASUK
> sebagai model baru `ghashiyahIslahi`, TERVALIDASI (atribusi), BUKAN
> cincin, tanpa pusat (DIAJUKAN 2026-12-02; Gelombang 9 Tim D — menunggu
> putusan pengguna; nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah Ghāshiyah — "Analysis of the Discourse": empat bagian — **dibaca
> penuh 2026-12-02** dari PDF lokal Vol. 9 (PDF hlm. 255–256, cetak 1–2;
> md5 `dc94c332da8d014c504c12f290c05e12`). Empat bagian: (1) 1–6 nasib
> orang yang lalai akhirat; (2) 7–16 kemenangan orang yang takut akhirat;
> (3) 17–20 tanda penciptaan (unta, langit, gunung, bumi) → Hari Keadilan
> pasti; (4) 21–26 Nabi diyakinkan (tugas hanya menyampaikan). Model ini
> **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI
> (atribusi) mengikuti preseden yang sama dengan D1. Catatan pasangan:
> Islahi menyatakan QS 88 pasangan QS 87. **Catatan batas:** kelompok
> terjemahan membagi 1–7 / 8–16, sedangkan Analysis 1–6 / 7–16 — label
> Analysis dipertahankan apa adanya (lihat §3/D7). **Tidak berubah:**
> model `ghashiyah` yang ada (tripartit Farrin 2020, TERVALIDASI) tidak
> berubah. **Alternatif:** masuk sebagai DRAF bila pengguna menilai satu
> saksi belum cukup. **Caveat tombol/UI:** lihat §0. **Verifikasi
> pasca-penerapan (wajib):** kunci `ghashiyahIslahi` 1×; 4 segmen dengan
> rentang di atas; hero 165 → 166 / 172. **Status penerapan: BELUM
> DITERAPKAN — proposal-only.**

## 4. QS 55 dan QS 101 — DICATAT SAJA (tidak diusulkan)

### QS 55 ar-Raḥmān — tanpa bagian Analysis; tiga bagian tafsir dicatat sebagai LEAD (bukan usulan)

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah al-Raḥmān —
  Vol. 8, PDF hlm. 105–110 (pendahuluan), cetak hlm. 105–110. **Tidak ada
  judul "Analysis…" di surah ini** — pindaian seluruh rentang QS 55
  (PDF hlm. 105–134) menemukan 0 kemunculan "Analysis" dan 0 "Verses (…)"
  di luar judul-judul bagian tafsir. Yang ada: pendahuluan "Tone of the
  Sūrah and its Relationship with the Previous one" (PDF hlm. 105–106),
  "Some Difficulties of this Sūrah" (hlm. 106–107, soal kata *ālā'* dan
  alamat ayat berulang kepada manusia dan jin), lalu prosa koherensi
  ("The coherence in this sūrah is very evident…", hlm. 109–110) yang
  menguraikan urutan topik TANPA nomor ayat (Qur'an sebagai manifestasi
  rahmat → tanda-tanda di langit-bumi → keadilan → rezeki dan hisab →
  penciptaan manusia/jin → Tuhan Timur dan Barat → harmoni unsur-unsur →
  hanya Allah yang kekal → semua berhajat kepada-Nya → Hari Hisab pasti →
  surga muqarrabīn lalu surga aṣḥāb al-yamīn), lalu "Text and Translation"
  dengan tiga judul bagian tafsir: **Section I (Verses 1-30)** (PDF
  hlm. 110), **Section II (Verses 31-45)** (hlm. 122), **Section III
  (Verses 46-78)** (hlm. 126).
- Tiga bagian tafsir itu mengubin 78 ayat (30+15+33 = 78 = total Tanzil
  QS 55) dan pembagiannya bermakna (1–30 tanda-tanda penciptaan dan
  keadilan; 31–45 peringatan hisab dan neraka; 46–78 dua surga). **Namun
  ini BUKAN pembagian Analysis Islahi** — melainkan judul bagian tafsir
  dalam tubuh kitab, dan metode sapu Gelombang 6–8 hanya mengusulkan model
  dari bagian Analysis. Mengusulkan `rahmanIslahi` dari judul tafsir saja
  akan menjadi preseden metode baru yang tidak diputuskan tim ini.
- **LEAD untuk putusan pengguna (bukan usulan):** bila pengguna memutuskan
  secara eksplisit bahwa tiga bagian tafsir Islahi sendiri (1–30 / 31–45 /
  46–78) cukup sebagai sumber model sekuensial, maka `rahmanIslahi`
  (kunci 0× di standar maupun prototipe) dapat diajukan pada gelombang
  berikut dengan tiga bagian: (1) 1–30 tanda-tanda di langit-bumi dan
  keadilan; (2) 31–45 hisab pasti, neraka bagi pendusta; (3) 46–78 dua
  surga (muqarrabīn 46–61, aṣḥāb al-yamīn 62–78). Sampai putusan itu ada,
  QS 55 tetap dengan model `rahman` (tripartit Farrin 2014, TERVALIDASI)
  dan TIDAK ada usulan model baru.
- Catatan hubungan: QS 55 tidak menulis kalimat "counterpart"; yang ada
  kesinambungan motif pengulangan (ayat "fa-bi-ayyi ālā'i rabbikumā
  tukadhdhibān" menjawab ayat "fa-hal min muddakir" QS 54 yang berulang)
  dan QS 56 yang menyebut pembahasan QS 50 s.d. 55 dirangkumnya (lihat D4).

### QS 101 al-Qāri'ah — tanpa bagian Analysis; hanya Central Theme + Explanation

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah Qāriah —
  Vol. 9, PDF hlm. 390–394, cetak hlm. 1–5. **Tidak ada judul "Analysis…"
  di surah ini** — pindaian seluruh rentang QS 101 (PDF hlm. 390–394)
  menemukan 0 kemunculan "Analysis" dan 0 "Verses (…)" di luar kelompok
  terjemahan. Yang ada: "Central Theme" (PDF hlm. 390, prosa: Hari Kiamat
  datang tiba-tiba seperti ketukan pintu; manusia seperti ngengat
  berserakan; gunung seperti bulu yang disisir; timbangan amal), lalu
  "Text and Translation" (hlm. 390) dan "Explanation" per ayat (hlm.
  391–394, penjelasan ayat 1, 2, 3, 4, 5, 6, 7 satu per satu, dengan
  kutipan silang 99:6, 23:101–103, 70:10–14, 21:47, 7:8–9).
- Kelompok terjemahan (1-3) / (4-5) / (6-11) mengubin 11 ayat — tetapi itu
  pengelompokan penerjemah dalam render terjemahan, BUKAN pembagian
  Analysis Islahi; preseden Gelombang 7 §4 secara eksplisit melarang
  memakai pengelompokan semacam itu sebagai model. Maka **tidak ada usulan
  `qariahIslahi`**; kunci `qariahIslahi` tetap 0× dan tidak dipakai.
- Catatan pasangan: QS 102 (Takāthur) menyatakan "forms a pair with Sūrah
  Qāri'ah" (101↔102) — sudah dikenal (Gelombang 7 §4), bukan usulan baru.
- **Tidak ada perubahan status:** model utama `qariah` (cermin Cuypers
  2011, TERVALIDASI atribusi, §9A 1) tetap model utama QS 101.

### Erratum sitasi di QS 88 (dicatat, bukan putusan)

- Pendahuluan QS 88 (Vol. 9, PDF hlm. 255) merujuk motif QS 87 dengan
  sitasi **"(97:8)"**: "the motif 'remind them if reminding them is
  beneficial,' (97:8) briefly referred to the previous sūrah is explained".
  Ayat itu adalah **87:9** (*fa-dhakkir in nafa'at adh-dhikrā*); QS 97
  hanya punya 5 ayat, jadi "97:8" mustahil. Ini kekeliruan sitasi cetak
  (97↔87 tertukar) yang tidak memengaruhi rentang apa pun — dicatat agar
  lab tidak mengutip "(97:8)" bila suatu saat mengutip bagian itu. Bukan
  putusan-dalam-putusan (§6).

## 5. Terblokir — 23 surah: status DIVERIFIKASI ULANG dari PDF jilid

Metode verifikasi ronde ini (lebih kuat dari Gelombang 7 yang memakai
berkas `_djvu.txt` per surah dari item `tadabbur_eng`): tiap surah dibuka
di PDF jilidnya (`islahi_tadabbur_al_quran`, Vol. 8/9), bagian pendahuluan
("Central Theme" / "Analysis")-nya DIBACA, dan SELURUH rentang surah
dipindai programatik untuk pola "Verses (…)".

**Hasil pindaian: kata "Verses" muncul 0× di ke-23 rentang surah** — tidak
ada satu pun label "Verses (x-y)" di bagian Analysis/pendahuluan mana pun.
Satu-satunya pola "(x-y)" yang ditemukan adalah kelompok paragraf
terjemahan "(1-3)", "(4-5)", dst. di bawah "Text and Translation" (mis.
QS 68: (1-7)/(8-16)/(17-33)/(34-41)/(42-43)/(44-45)/(46-50)/(51-52);
QS 71: (1-4)/(5-12)/(13-20)/(21-24)/(26-28); QS 93: (1-5)/(6-8)/(9-11)) —
pengelompokan penerjemah, BUKAN pembagian Analysis (preseden Gelombang 7
§4), dan sengaja TIDAK dipakai. **Temuan: 0** — tidak ada pembagian
bernomor ayat yang terlewat oleh Gelombang 7. Status terblokir ke-23 surah
**DIKONFIRMASI**.

| Surah | PDF (jilid) | Yang ditemukan di Analysis/pendahuluan | Catatan pasangan (bila ada) |
|---|---|---|---|
| QS 68 al-Qalam | Vol. 8, hlm. 419–421 | "Relationship with the Previous Sūrah and Analysis of the Discourse": 3 paragraf prosa (perbandingan Nabi vs pimpinan Quraisy; perumpamaan pemilik kebun; bantahan anggapan akan dimuliakan di akhirat + kesabaran seperti Yunus) — tanpa satu pun nomor ayat | "forms a pair with Sūrah al-Mulk" (67↔68) |
| QS 71 Nuh | Vol. 8, hlm. 485–486 | "Analysis of the Discourse" eksplisit: *"The sequence of the topics covered in the sūrah is very evident. For this reason, no analysis is required."* + fase-fase dakwah Nuh, tanpa nomor ayat | — |
| QS 72 al-Jinn | Vol. 8, hlm. 505–506 | Judul "Central Theme, Relationship with Previous Sūrah and Analysis of the Discourse" tetapi isinya hanya tema + relasi (pengaruh Qur'an pada jin vs Quraisy), tanpa rentang | "counterpart of Sūrah Nūḥ" (71↔72) |
| QS 91 asy-Syams | Vol. 9, hlm. 300–302, cetak 1–3 | "Central Theme, Relationship … and Analysis of the Discourse": 3 gerakan prosa (sumpah/keselarasan alam → jiwa manusia → contoh Thamūd), tanpa nomor ayat | — (QS 92 menyebut QS 91 pasangannya, Gelombang 7 B31) |
| QS 93 aḍ-Ḍuḥā | Vol. 9, hlm. 322–323, cetak 1–2 | "Analysis of the Sūrah": 5 gerakan prosa ("Initially… After a delineation… He is then given glad tidings… After this… At the end…"), tanpa nomor ayat | "along with the succeeding one: Alam Nashrah form a pair" (93↔94) |
| QS 94 asy-Syarḥ | Vol. 9, hlm. 332–333, cetak 1–2 | "Analysis of the Sūrah's Meanings": 1 paragraf prosa, 3 gerakan (lapang dada → kesulitan diikuti kemudahan → fase akhir + cara memanfaatkan kemenangan), tanpa nomor ayat | "along with Sūrah Duḥā … forms a pair" (93↔94) |
| QS 95 at-Tīn | Vol. 9, hlm. 337–338, cetak 1–2 | "Central Theme, Relationship … and Sequence of Discourse": prosa (sumpah tempat-tempat nabi → manusia dicipta sebaik-baiknya → balasan iman/amal), tanpa nomor ayat | Catatan kaki penerjemah (hlm. 337): pasangan Islahi adalah 92+93, bukan 92+94 — dengan angka TERTUKAR 92↔94 di teks catatan kaki itu sendiri (lihat §5 catatan) |
| QS 97 al-Qadr | Vol. 9, hlm. 361, cetak 1 | Hanya "Central Theme" (malam turunnya Qur'an), tanpa pembagian | — (QS 98 menyebut QS 97 pasangannya, Gelombang 7 B33) |
| QS 99 az-Zalzalah | Vol. 9, hlm. 377–378, cetak 1–2 | "Structure and Theme": prosa (guncangan, bumi menuturkan kisah, tiap orang sendiri), tanpa nomor ayat | — |
| QS 100 al-'Ādiyāt | Vol. 9, hlm. 382–383, cetak 1–2 | "Subject Matter and its Sequence": prosa ("initially… Later… At the end…" — kuda perang → ingkar nikmat → hisab), tanpa nomor ayat | Subjek sama dengan QS 99 (bukan disebut pasangan) |
| QS 102 at-Takāthur | Vol. 9, hlm. 395–396, cetak 1–2 | Hanya "Central Theme" (bermegah harta vs timbangan amal QS 101), tanpa pembagian | "forms a pair with Sūrah Qāri'ah" (101↔102) |
| QS 103 al-'Aṣr | Vol. 9, hlm. 401–402, cetak 1–2 | "Central Theme, Relationship … and Sequence in the Subject Matter": prosa (sumpah masa → waktu sebagai pedang bermata dua → jalan orang yang beruntung), tanpa nomor ayat | — (QS 104 menyebut QS 103 pasangannya) |
| QS 104 al-Humazah | Vol. 9, hlm. 413, cetak 1 | Hanya "Central Theme" (kikir penimbun harta vs penyeru kebenaran), tanpa pembagian | "counterpart of Sūrah 'Aṣr" (103↔104) |
| QS 105 al-Fīl | Vol. 9, hlm. 419–420, cetak 1–2 | "Central Theme, Relationship … and Sequence of the Discourse": prosa (QS 101–104 → peringatan Quraisy → peristiwa Abrahah), tanpa nomor ayat | "its dual counterpart, Sūrah Quraysh" (105↔106) |
| QS 106 Quraysh | Vol. 9, hlm. 430–431, cetak 1–2 | "Analysis of the Sūrah": 2 gerakan prosa ("First of all… Next…" — afiliasi dengan Baytullāh → perjalanan dagang musim dingin/panas), tanpa nomor ayat | "counterpart of the previous Sūrah Fīl" (105↔106) |
| QS 107 al-Mā'ūn | Vol. 9, hlm. 436–437, cetak 1–2 | Hanya "Relationship with Preceding and Succeeding Sūrahs" (pasangan Fīl+Quraysh → pasangan Mā'ūn+Kawthar; Quraisy tak layak jadi wali Baytullāh), tanpa pembagian | Pasangan Fīl+Quraysh; pasangan Mā'ūn+Kawthar (107↔108) |
| QS 108 al-Kawthar | Vol. 9, hlm. 442, cetak 1 | Hanya "Central Theme" (tuduhan atas Quraisy yang melalaikan tujuan Baytullāh), tanpa pembagian | Pasangan QS 107 (lihat baris QS 107) |
| QS 109 al-Kāfirūn | Vol. 9, hlm. 451–452, cetak 1–2 | "Central Theme, Relationship … and Sequence in the Subject Matter": prosa (deklarasi berlepas dari kafir setelah dakwah tuntas; hijrah sebagai peringatan akhir), tanpa nomor ayat | — |
| QS 110 an-Naṣr | Vol. 9, hlm. 462–464, cetak 1–3 | Prosa tanpa judul bagian (dua pendapat waktu turun + hubungan hijrah–jihad–kemenangan; penaklukan Makkah sebagai misi akhir) — tanpa nomor ayat. **Perhatian header:** header berjalan PDF hlm. 463–469 tertulis "Sūrah Lahab" padahal isinya masih Naṣr (teks + terjemahan 3 ayat di hlm. 464, Explanation hlm. 465–469); bab Lahab baru mulai hlm. 470 | "deemed appropriate to pair a Makkan sūrah" (QS 109) — mendukung LINK 109–110 yang sudah dikenal, bukan pasangan eksplisit baru |
| QS 111 al-Lahab | Vol. 9, hlm. 470–471, cetak 1–2 | "Central Theme …" berupa kutipan Farahi tentang tema + penempatan (penaklukan Makkah di QS 110 → keteguhan via QS 112–114; Lahab di antaranya sebagai prediksi/penjelasan penaklukan), tanpa nomor ayat | — |
| QS 112 al-Ikhlāṣ | Vol. 9, hlm. 482–483, cetak 1–2 | "Central Theme" + "Placement in the Qur'ān" (ikhlas = tauhid murni; setan musuh tauhid), tanpa pembagian | 113+114 "two sentinels" (lihat QS 113) |
| QS 113 al-Falaq | Vol. 9, hlm. 489, cetak 1 | "Subject Matter and Relationship with the Previous Sūrah": mu'awwadhatayn sebagai "two sentinels guarding this treasure of monotheism", tanpa pembagian | Mu'awwadhatayn 113↔114 |
| QS 114 an-Nās | Vol. 9, hlm. 500, cetak 1 | Hanya "Central Theme" (perlindungan dari setan, akar segala kejahatan), tanpa pembagian | "counterpart of Sūrah Falaq" (113↔114) |

**Catatan QS 95 (catatan kaki penerjemah, Vol. 9 PDF hlm. 337):** teks
cetakan: "There seems to be an obvious omission here. As per Islahi's own
scheme sūrahs 92 (Alam Nashrah*) and 93 (Duha) form a pair and not sūrahs
92 (Alam Nashrah*) and 94 (Layl). (Translator)" — angka-angka di dalamnya
TERTUKAR: Alam Nashrah adalah QS 94 (bukan 92) dan Layl adalah QS 92
(bukan 94); maksudnya: pasangan Islahi adalah 94+93, bukan 94+92. Sama
dengan observasi Gelombang 8 ("angka tertukar 92↔94", §9A 187 — observasi
catatan kaki QS 95 ditutup tanpa putusan). Dicatat apa adanya di sini;
tidak ada butir §9A baru untuk QS 95.

**Yang sengaja TIDAK dilakukan untuk ke-23 surah ini:** tidak ada rentang
yang diturunkan dari urutan prosa (mis. QS 91: 1–6 / 7–10 / 11–15; QS 93:
1–2 / 3 / 4–5 / 6–8 / 9–11; QS 106: 1 / 2–3 / 4) dan tidak ada rentang yang
diturunkan dari kelompok terjemahan — penurunan seperti itu adalah tafsiran
lab atas prosa/pengelompokan penerjemah, bukan pembagian Islahi, dan akan
melanggar disiplin "jangan mengada-ada rentang". Bila pengguna menginginkan
model untuk surah-surah ini, jalurnya adalah putusan eksplisit pengguna
atas penurunan dari prosa/bagian tafsir (seperti lead QS 55 di §4) — bukan
putusan tim ini.

**QS 91 — khusus:** verifikasi terblokirnya dilakukan seperti di atas
(Analysis prosa tanpa nomor ayat, PDF hlm. 300–302) — dan sesuai batas
brief, TIDAK diusulkan apa pun untuk QS 91. Varian `shamsAlsulaimi` (DRAF,
atribusi TERVALIDASI, §9A 187) tidak disentuh; model `shams` tetap DRAF.

## 6. Putusan-dalam-putusan — 0

Tidak ada koreksi label cetak ronde ini. Ketujuh label Analysis D1–D7
mengubin persis seperti tercetak (tanpa tumpang tindih, tanpa duplikat,
tanpa label mustahil), sehingga tidak ada butir yang bergantung pada
koreksi — berbeda dengan Gelombang 7 (5 putusan-dalam-putusan) dan
Gelombang 8 (QS 23, QS 28, QS 33).

Tiga observasi silang yang DICATAT JUJUR tetapi BUKAN putusan-dalam-putusan
(karena tidak mengubah rentang usulan mana pun):

| # | Surah | Observasi | Dampak |
|---|---|---|---|
| 1 | QS 53 (D2) | Judul tafsir Section III (31–53) dan Section IV (56–62) menyisakan ay. 54–55 tanpa judul bagian tersendiri (dibahas di akhir teks Section III, PDF hlm. 71) | Tidak ada — Analysis (33-55) eksplisit dan mengubin |
| 2 | QS 54 (D3) | Judul tafsir "Section III" tertulis dua kali (18–42, lalu 49–55); ay. 43–48 tanpa judul bagian tersendiri (dibahas dalam teks bagian terakhir; kelompok terjemahan (43-45)/(47-48) di PDF hlm. 99) | Tidak ada — Analysis (43-55) eksplisit dan mengubin |
| 3 | QS 88 (D7) | Kelompok terjemahan membagi 1–7 / 8–16, sedangkan Analysis 1–6 / 7–16 (ay. 7 di batas) | Tidak ada — label Analysis dipertahankan apa adanya; kedua pembagian mengubin 26 ayat |

Erratum sitasi "(97:8)" di pendahuluan QS 88 (seharusnya 87:9) dicatat di
§4 — bukan putusan-dalam-putusan karena tidak menyangkut rentang.

## 7. Verifikasi pengubinan (§7)

Dihitung programatik dari `hidden_files/tanzil/quran-uthmani-txt2.txt`
(jumlah ayat per surah) dan rentang tiap usulan:

| Surah | Segmen | Jumlah ayat (ubin) | Tanzil | Kontigu (tanpa celah/tumpang) |
|---|---|---|---|---|
| QS 52 | 3 | 49 | 49 | OK |
| QS 53 | 5 | 62 | 62 | OK |
| QS 54 | 3 | 55 | 55 | OK |
| QS 56 | 6 | 96 | 96 | OK |
| QS 70 | 4 | 44 | 44 | OK |
| QS 87 | 5 | 19 | 19 | OK |
| QS 88 | 4 | 26 | 26 | OK |
| **Total** | **30** | **351** | **351** | **7/7 OK** |

Silang judul bagian tafsir / kelompok terjemahan (di bawah tiap Analysis)
cocok dengan label Analysis di semua surah — pengelompokan yang lebih kasar
(beberapa bagian Analysis digabung dalam satu judul tafsir) konsisten di
QS 52, 53, 54, 56; kelompok terjemahan memurnikan bagian Analysis di QS 70
dan cocok persis di QS 87; QS 88 berbeda satu ayat pada batas bagian 1/2
(lihat §3/D7 dan §6 #3). Rincian per surah di §3.

Verifikasi tambahan ronde ini (programatik, atas PDF jilid):
- Kata "Verses" = **0×** di seluruh rentang ke-23 surah terblokir (§5) —
  konfirmasi independen atas temuan Gelombang 7 dari sumber berkas yang
  berbeda (PDF jilid vs `_djvu.txt` per surah).
- Kesembilan kunci usulan = **0×** di `standar-korpus.md` dan **0×** di
  prototipe live (§0).
- QS 55: 0 kemunculan "Analysis" di rentang PDF hlm. 105–134; QS 101:
  0 kemunculan "Analysis" di rentang PDF hlm. 390–394 (§4).

## 8. Dampak angka bila D1–D7 disetujui semua apa adanya

- Hero: 165 → **172 model** (+7, semuanya sekuensial Islahi baru).
- Hijau: 100 → **107** (50 `validated` + 57 `validatedAttr`).
- DRAF: tetap 63. SEBAGIAN TERVALIDASI: tetap 2 (Nur 6/8, Mu'minun 5/8).
- RING_FOR_SURAH: tidak berubah (tidak ada model cincin baru; 76 kunci per
  Gelombang 7–8, tidak diverifikasi ulang ronde ini).
- Model Islahi tanpa tombol UI menjadi 52 (45 dari Gelombang 6–8 + 7 dari
  gelombang ini) — caveat §0 tetap berlaku sampai perbaikan tombol
  disetujui terpisah.
- Tidak ada model lama yang berubah status; tidak ada model yang dihapus.
- Bila hanya sebagian disetujui, koordinator menyesuaikan aritmetika
  (hero = 165 + jumlah yang disetujui; hijau = 100 + jumlah yang disetujui).
  Bila D5 ditolak karena duplikasi segmen dengan `maarij` (lihat §3/D5),
  hero menjadi 171 dan hijau 106.

## 9. Batasan dan yang tidak dilakukan

- Proposal-only: tidak ada edit prototipe, tanpa push GitHub, tanpa email,
  tanpa Agent37, tanpa penambahan daftar ILL, tanpa live browser, tanpa
  unduhan baru (PDF sudah lokal).
- QS 55 dan QS 101 tidak diusulkan (batas metode: tanpa Analysis — §4);
  QS 91 hanya diverifikasi status terblokirnya, tidak diusulkan (§5).
- QS 70 hanya sebagai tambahan dengan caveat identitas segmen (§3/D5) —
  bukan pengganti model `maarij`/`maarijHO` yang ada.
- Tidak dipakai: AlQuranCloud/quran-uthmani; tidak ada salinan tatweel dari
  Quran.com; Arab (bila dikutip di laporan ini) tidak dikutip dari sumber
  Arab — semua kutipan di atas adalah terjemahan Inggris Islahi (Saleem)
  dan rujukan ayat (nomor surah:ayat) yang terverifikasi dari teks itu
  sendiri.
- Sumber gratis/legal saja: PDF lokal dari item archive.org yang sama dengan
  Gelombang 6–8; tidak ada unduhan baru ronde ini.
- Keterbatasan yang dicatat jujur: (a) status terjemahan tiap usulan tidak
  diverifikasi dari live (§0); (b) "status kini" per surah (§1) diambil dari
  standar-korpus §9A + pembacaan judul/`mapStatus` live ronde ini — builder
  wajib memverifikasi kunci dan jangkar live sebelum menerapkan;
  (c) verifikasi §5 atas surah-surah pendek bertumpu pada pembacaan halaman
  pendahuluan + pindaian programatik seluruh rentang ("Verses" 0×) — bukan
  pembacaan kata-per-kata seluruh tafsir tiap surah; (d) QS 55: tiga bagian
  tafsirnya hanya LEAD — memakai atau tidak memakainya sebagai sumber model
  adalah putusan metode pengguna, bukan putusan tim ini.
