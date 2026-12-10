# Dossier — QS 75 al-Qiyamah: Skema SRA Asnawi 2018

**Status riset: TEKS PENUH TERBACA DARI PRIMER (2026-12-01 11:05 PST).**
Varian SRA Asnawi 2018 **MASUK PROTOTIPE sebagai model DRAF `qiyamahSRA`**
di samping model utama HO `qiyamah` (yang TIDAK diubah). Atribusi
TERVALIDASI; skema DRAF.

- **Artikel:** Aqdi Rofiq Asnawi, "Penerapan Semitic Rhetorical Analysis
  (SRA) Pada Surah Al-Qiyamah", *Mutawatir: Jurnal Keilmuan Tafsir Hadith* 8,
  no. 1 (19 Juni 2018): 143–169. DOI 10.15642/mutawatir.2018.8.1.143-169.
  Penerbit: Jurusan Tafsir Hadis, Fakultas Ushuluddin dan Filsafat, UIN Sunan
  Ampel Surabaya. ISSN cetak 2088-7523; online 2502-6321. **TERVALIDASI**
  (identitas bibliografis terverifikasi dari Garuda + teks penuh yang kini
  dibaca langsung — lihat §0).
- **Arsip sumber (disalin ke hidden_files):** `asnawi-2018-qs75.pdf` (470 KB,
  SHA-256 `5b92fad5721e41df1fc0e8626f90cafefabce31e829ea986b5595035a04ef124`)
  dan `asnawi-2018-qs75.txt` (60 KB, konversi PDF2Go,
  SHA-256 `e7abf74cb6a4c7eeb679fa16a748afdf1e3740327e1c08a67f518861ecc97644`).
- **Blok model prototipe:** `hidden_files/model_qs75_sra_block.js`
  (terverifikasi: node --check lolos sebagai literal objek; tiling 1–40 penuh
  tanpa tumpang tindih; 6 field `ar` byte-identik Tanzil v1.1 — hash di §1.5).

## 0. Bagaimana teks penuh diperoleh (riwayat putaran 2026-12-01)

Putaran riset 10:46–10:50 PST gagal memperoleh teks penuh via 14 jalur
(§2 di bawah — dipertahankan sebagai jejak). Teks penuh kemudian diperoleh
lewat **live browser** (tugas browser `b8a0e06a`): DOI dialihkan ke laman
artikel OJS baru
https://jurnalfuf.uinsa.ac.id/index.php/mutawatir/article/view/1407 dan PDF
(470 KB) berhasil diunduh; penampil PDF browser kosong, Google Docs gview
"No preview available", PDF.js 0 dari 0 halaman, plugin PDF.js OJS 403,
ilovepdf/smallpdf pdf-to-text 404, Academia.edu meminta masuk. **PDF2Go
(pdf-to-text) berhasil mengambil PDF lewat "Paste URL"** dan mengonversinya
menjadi TXT 59 KB, yang diunduh sebagai f2. Browser juga menemukan
**salinan ResearchGate yang sama (diunggah penulis, 27 hlm., tanpa login)**.
TXT dibaca langsung dari VM dan diverifikasi §1 di bawah. **Email ke penulis
(aqdi.asnawi@unida.gontor.ac.id) sudah TERKIRIM 2026-12-01 11:03 PST** dari
Gmail pengguna (draf persis disetujui pengguna) — pengiriman itu kini
tidak lagi diperlukan untuk memperoleh teks, tetapi tetap tercatat; jangan
kirim email kedua.

**Status bagian lama dossier ini:** §1.2–§1.3 (temuan sekunder + celah
ayat 26–28) dan §5 ("TIDAK ADA model baru yang siap masuk") dari versi
sebelumnya **SUDAH TERSELESAIKAN** oleh pembacaan primer ini — ringkasan
sekunder 2023 kini digantikan primer; celah 26–28 terpetakan (§1.4);
model sudah dimasukkan. Bagian-bagian itu dipertahankan di bawah sebagai
jejak, dengan statusnya diperbarui.

## 1. Skema lengkap dari primer (TERVALIDASI — atribusi; skema DRAF)

### 1.1 Kerangka tingkatan dan pola (hlm. 148–149)

Tingkatan kelompok partikel teks, dari terkecil ke terbesar: **member
(mafsil) → segment (far') → piece (qism) → part (juz') → passage
(maqt a') → sequence (silsilah) → section (shu'bah) → book (kitab)**.
Tiga pola simetri (hlm. 148): **paralel** (ABC/A′B′C′), **konsentris/cincin**
(ABC/x/A′B′C′ atau ABC/x/C′B′A′), **cermin** (ABC/C′B′A′ — tanpa
konsentrasi teks di tengah). Tanda **waqf** dipakai sebagai pembatas antar
member, sebagai jawaban atas kritik Sinai atas pemotongan arbitrer.
Lima hukum Lund diringkaskan hlm. 149–150 (hukum pertama: pusat teks
adalah titik perubahan/*turning point*).

### 1.2 Enam piece (hlm. 152–161)

Surah (40 ayat) = **1 passage, 2 part, 6 piece** (Kesimpulan, hlm. 165–166).

| Piece | Label | Rentang | Pola internal | Pusat piece | Hlm. |
|---|---|---|---|---|---|
| 1 | A | 1–5 | konsentris A–B–A′ (A 1–2 / B 3 / A′ 4–5) | **ay. 3** | 153–155 |
| 2 | B | 6–15 | paralel AB 6–9 / A′B′ 10–15 | — (paralel) | 155–156 |
| 3 | C | 16–19 | paralel AB 16–17 / A′B′ 18–19 | — (paralel) | 156–157 |
| 4 | C′ | 20–25 | konsentris A–B–A′ (A 20–21 / B 22–23 / A′ 24–25) | **ay. 22–23** | 157–159 |
| 5 | B′ | 26–33 | paralel AB 26–30 / A′B′ 31–33 | — (paralel) | 159–160 |
| 6 | A′ | 34–40 | konsentris A–B–A′ (A 34–35 / B 36 / A′ 37–40) | **ay. 36** | 160–161 |

- **Piece 1:** ay. 3 adalah pusat karena satu-satunya pertanyaan dan titik
  tolak perubahan tema dari sumpah (lā uqsimu, ay. 1–2) ke penegasan (balā,
  ay. 4). Asbab nuzul ay. 3 (ʿAdi b. Rabiʿah; al-Wahidi, *Asbab Nuzul
  al-Qurʾan*, hlm. 448) menguatkan. Pasangan dalam piece: ay. 2 ↔ ay. 5.
- **Piece 2:** dua segment dibuka masing-masing dengan pertanyaan manusia
  (ay. 6 "kapankah Hari Kiamat?" ↔ ay. 10 "ke mana tempat lari?").
- **Piece 3:** ay. 16 ↔ ay. 18 (dua perintah), ay. 17 ↔ ay. 19 (dua
  penekanan "sesungguhnya Kami"). Kelompok ayat yang dinilai Bell dan
  Nöldeke tidak berhubungan dengan surah.
- **Piece 4:** ay. 22–23 pusat karena titik tolak perubahan tema dari
  kecenderungan duniawi (20–21) ke keadaan akhirat (24–25); kata
  "yawmaʾidhin" mengikat segment B ke A dan A′ ("wujūh").
- **Piece 5:** kata "ilā" pada ay. 30 dan ay. 33; AB adalah akibat dari
  A′B′ (manusia 31–33 akan mengalami 26–30).
- **Piece 6:** ay. 36 pusat — pokok pembahasan: manusia yang tidak percaya
  kebangkitan untuk diminta pertanggungjawaban; A 34–35 celaan ganda
  (asbab nuzul: Abu Jahl), A′ 37–40 bukti penciptaan pertama.

### 1.3 Dua part dan satu passage (hlm. 161–164)

- **Part 1 — ABC, ayat 1–19** (tabel hlm. 161): A = Piece 1, B = Piece 2,
  C = Piece 3.
- **Part 2 — A′B′C′ disajikan urutan cermin C′, B′, A′, ayat 20–40**
  (tabel hlm. 162): C′ = Piece 4, B′ = Piece 5, A′ = Piece 6.
- **Tingkat passage: CERMIN ABC/C′B′A′** (hlm. 164: "surah al-Qiyamah
  tersusun atas sebuah passage (maqt a') yang terdiri dari 2 part (juz')
  dengan pola susunan simetris cermin").
- **Pasangan antar-part (hlm. 162–164):**
  - **A↔A′:** pusat keduanya pertanyaan yang berhubungan — ay. 3
    ("Apakah manusia mengira bahwa Kami tidak akan mengumpulkan
    (kembali) tulang-belulangnya?") ↔ ay. 36 ("Apakah manusia mengira,
    dia akan dibiarkan begitu saja (tanpa pertanggungjawaban)?").
    Ibn ʿAsyur: ay. 36 adalah pertanyaan lanjutan ay. 3; al-Razi: ay. 36
    pengulangan ay. 3. Celaan sebelum pusat pada 1–2 dan 34–35; bukti
    kuasa Allah sesudah pusat pada 4 dan 37–39.
  - **B↔B′:** kesamaan tema (perbuatan manusia yang lalai); ay. 13
    dijelaskan lebih luas pada ay. 31–33; redaksi "ilā rabbika
    yawmaʾidhin" pada ay. 12 (al-mustaqarr) dan ay. 30 (al-masāq);
    ṭibāq pada ay. 13 dan ay. 31 (qaddama–akhkhara; ṣaddaqa–ṣallā).
  - **C↔C′:** keduanya teguran Allah — C kepada Nabi, C′ kepada
    manusia; interaksi Nabi–Allah (C) dan Mukmin–Allah (C′);
    "li-taʿjala bihi" (ay. 16) mirip "al-ʿājilah" (ay. 20), satu akar
    ʿajila–yaʿjalu. Al-Zamakhshari dan al-Alusi dikutip mendukung
    hubungan 16 ↔ 20.

### 1.4 PUSAT KESELURUHAN — dua pembacaan (Kesimpulan, hlm. 165–166)

> "Surah al-Qiyamah secara keseluruhan pun dapat dinilai dengan dua pola
> susunan yang berbeda, konsentris dan cermin. … kelompok ayat ini
> merupakan bagian dari part CC′ yang merupakan titik konsentrasi surah."

- **Pembacaan cermin: TIDAK ada satu pusat tunggal.**
- **Pembacaan konsentris: pusatnya CC′ = Piece 3 + Piece 4 (ayat 16–25),
  "titik konsentrasi surah".**

Kedua pembacaan dicatat secara jujur di model prototipe; `pivotIndex
[2, 3]` menandai CC′ dan **hanya berlaku dalam pembacaan konsentris**.
Jangan baca pivot itu sebagai satu ayat pusat tunggal. Pilihan ini
dijelaskan di `modelNote` model `qiyamahSRA` dan di laporan entri.

### 1.5 Teks Arab tiap piece (TERVALIDASI — byte-identik Tanzil v1.1)

Field `ar` tiap segmen = ayat pertama piece itu, diambil mentah dari
`hidden_files/tanzil/quran-uthmani-txt2.txt` (tanpa normalisasi Unicode):

| Piece | Ayat pertama | SHA-256 (16 hex pertama) |
|---|---|---|
| 1 (1–5) | 75:1 | `2ecd99b90724bee0` |
| 2 (6–15) | 75:6 | `24fcb38d190ba11f` |
| 3 (16–19) | 75:16 | `e84aa63b35afa2a6` |
| 4 (20–25) | 75:20 | `19351f05b97fca70` |
| 5 (26–33) | 75:26 | `0d9341b15c40d0a7` |
| 6 (34–40) | 75:34 | `edccaf25c5afc54f` |

Tiling: 1–5 / 6–15 / 16–19 / 20–25 / 26–33 / 34–40 = 40 ayat, penuh,
tanpa tumpang tindih. Terjemahan ID/EN tiap segmen mengikuti Kemenag 2019
/ Saheeh International (diambil dari irisan model HO `qiyamah` yang sudah
ada — diverifikasi kata-per-kata terhadap
`hidden_files/models_73_75_76.py`; hanya gaya tanda kutip dan label rentang
yang berbeda) dan masih DRAF untuk verifikasi akhir ke cetakan resmi.

### 1.6 Ketidaksesuaian cetakan (dicatat, diikuti tabel)

- Kalimat pengantar Piece 4 (hlm. 157) tertulis **"ayat ke-19-25"**,
  tetapi tabel piece (hlm. 158) dan tabel part (hlm. 162) memberi
  **20–25**. Model mengikuti tabel.
- Kalimat pengantar Piece 5 (hlm. 159) tertulis **"ayat 29-33"**,
  tetapi tabel piece (hlm. 159 — segment AB memuat ay. 26–30) dan tabel
  part (hlm. 162) memberi **26–33**. Model mengikuti tabel.
- Catatan yang sama berlaku untuk ringkasan sekunder 2023 (§1.2 lama di
  bawah): ringkasan itu mengutip "29-33" dari pengantar yang salah cetak
  itu — **bukan** dari tabel. Primer kini menyelesaikan soal ini.

### 1.7 Celah lama yang TERSELESAIKAN: ayat 26–28

Ringkasan sekunder 2023 (§1.2/§1.3 versi lama dossier ini) tidak
mencantumkan ayat 26–28 di mana pun. Primer menjawabnya: **26–28 berada
dalam Piece 5, segment AB** (tabel piece hlm. 159 memuat ay. 26, 27, 28,
29 dalam satu segment; tabel part hlm. 162: Piece 5 = 26–33). Tidak ada
lagi ayat yang hilang.

### 1.8 KOREKSI atas brief tugas: "pusat 12–19" untuk varian Asnawi 2018 TIDAK TERVERIFIKASI — TETAP BERLAKU

Angka 12–19 **tidak muncul di satu pun bahan yang dibaca**, termasuk teks
penuh 2018 yang kini terbaca. Angka itu **adalah** pusat varian SRA QS 73
al-Muzzammil (Asnawi dkk. 2025, Piece 3–4, 12–19 — dossier Juz 29
§2.2/§3). Sangat mungkin terjadi **kekeliruan silang antara QS 73 dan
QS 75** dalam brief. **JANGAN masukkan "pusat 12–19" ke model QS 75
dalam bentuk apa pun.** Larangan ini dipertahankan di `modelNote` model
`qiyamahSRA`.

### 1.9 Perbandingan orientasi: piece Asnawi vs cincin HO (diperbarui dari primer)

(Dikoreksi 2026-12-09 ke batas HO live pasca-R5 — B′ 22–35 / A′ 36–40; sebelumnya memakai batas pra-R5 B′ 22–30 / A′ 31–40.)

Model HO `qiyamah` yang sudah di prototipe (DRAF): A 1–6 / B 7–15 /
C 16–19 / C′ 20–21 / B′ 22–35 / A′ 36–40, pusat pasangan C/C′ 16–21.

| Batas | HO | Piece Asnawi (primer) | Keterangan |
|---|---|---|---|
| 5\|6 | di dalam A (1–6) | P1 1–5 \| P2 6–15 | BERBEDA satu ayat |
| 6\|7 | A 1–6 \| B 7–15 | di dalam P2 (6–15) | BERBEDA |
| 15\|16 | B \| C | P2 \| P3 | SAMA |
| 19\|20 | C \| C′ | P3 \| P4 | SAMA |
| 21\|22 | C′ 20–21 \| B′ 22–35 | P4 20–25 (melintasi) | BERBEDA |
| 25\|26 | di dalam B′ (22–35) | P4 berakhir 25; P5 mulai 26 | BERBEDA (batas hanya di SRA) |
| 30\|31 | di dalam B′ (22–35) | P5 26–33 (melintasi) | SAMA (tidak ada batas di kedua skema) |
| 33\|34 | di dalam B′ (22–35) | P5 \| P6 | BERBEDA |
| 35\|36 | B′ 22–35 \| A′ 36–40 | di dalam P6 (34–40) | BERBEDA |

Pusat: HO pasangan C/C′ 16–21 vs SRA (konsentris) CC′ 16–25; SRA
(cermin) tanpa pusat tunggal. **Jangan gabung menjadi hibrida** — kedua
skema tampil sebagai model DRAF terpisah. Quran Architecture tujuh tahap
linear (1–6 / 7–15 / 16–19 / 20–25 / 26–30 / 31–35 / 36–40): batas
19\|20 SAMA dengan kedua skema; batas 25\|26 SAMA dengan SRA (QA tahap
20–25 | 26–30) tetapi memotong B′ HO.

### 1.10 Catatan metodologis dari artikel (untuk kejujuran model)

- Penulis sendiri mencatat subjektivitas aplikator (hlm. 165):
  aplikator lain bisa saja menjadikan Piece 1 sebagai 1–6 dengan pola
  paralel (sajak "ah" berakhir ay. 6; ay. 3 ↔ ay. 6 sama-sama pertanyaan).
- Kritik Sinai dijawab lewat perhatian pada waqf; tetapi pengembangan
  waqf ini "belum diaplikasikan pada ayat-ayat yang panjang, sehingga
  belum bisa dikatakan final" (hlm. 166).
- Asbab nuzul dipakai pada ay. 3, 16, dan 34–35.
- Surah dipilih karena belum dikaji Cuypers dan karena susunannya
  dipermasalahkan Bell (1939, hlm. 620–622) dan Nöldeke — keduanya
  menilai ay. 16–19 tidak berhubungan dengan surah; Asnawi membantah
  lewat pasangan C↔C′.

## 2. Jejak pencarian teks penuh (putaran 10:46–10:50 PST; hasil negatif — dipertahankan sebagai jejak)

| # | Jalur | Alamat / sumber | Hasil |
|---|---|---|---|
| 1 | Garuda (Kemendiktisaintek) | garuda.kemdiktisaintek.go.id/author/view/1848761 (profil Aqdi Rofiq Asnawi; entri artikel + abstrak) | TERBUKA; hanya abstrak + tautan "Download Original"/"Original Source" ke OJS lama. Tidak ada PDF di Garuda. |
| 2 | OJS lama — unduh PDF | http://jurnalfuf.uinsby.ac.id/index.php/mutawatir/article/download/1407/1165 (tautan "Download Original" Garuda; article ID 1407, galley 1165) | GAGAL — DNS/timeout/connection refused; domain `uinsby.ac.id` mati (UINSA ganti domain ke `uinsa.ac.id`). Jangan diulang dari jalur ini. |
| 3 | Resolver DOI | https://doi.org/10.15642/mutawatir.2018.8.1.143-169 | GAGAL — HTTP 403 (access denied). Sama seperti putaran sebelumnya. |
| 4 | OJS baru — laman artikel | https://jurnalfuf.uinsa.ac.id/index.php/mutawatir/article/view/140 (URL ini dikutip apa adanya di artikel Al-Ikhtiar 2025; catatan: ID "140" tampak terpotong dari "1407") | GAGAL — HTTP 403 (access denied) via text fetch. ID artikel hasil migrasi belum terkonfirmasi. |
| 5 | OJS baru — beranda jurnal | https://jurnalfuf.uinsa.ac.id/index.php/mutawatir/index | TERBUKA (salinan crawl 2026-11-28). Jurnal dinyatakan open-access, SINTA 2 s.d. Des 2028; edisi terbaru Vol. 16 No. 1 (2026). TIDAK ada tautan ke arsip Vol. 8 No. 1 (2018) yang berhasil ditemukan dari halaman ini; pencarian web tidak menemukan laman issue Vol. 8 No. 1 di domain baru. |
| 6 | Google Scholar | scholar.google.com/scholar?q=+intitle:"Penerapan Semitic Rhetorical Analysis SRA Pada Surah Al-Qiyamah" (tautan Garuda "Check in Google Scholar") | GAGAL — HTTP 403 via text fetch. |
| 7 | Disertasi Asnawi 2021 (jalur pengganti) | https://digilib.uinsa.ac.id/52768/ — Asnawi, *Koherensi Struktur Al-Qur'an Perspektif SRA dalam Interpretasi Al-Qur'an Michel Cuypers*, disertasi PhD UIN Sunan Ampel 2021 | TERBUKA laman metadata + abstrak dibaca (hasil: SRA = paralel/konsentris/cermin berlapis; kelebihan/kekurangan dicatat). **Teks penuh TERKUNCI: "Actions (login required)" / View Item mensyaratkan login.** Domain baru `digilib.uinsa.ac.id` (migrasi dari `digilib.uinsby.ac.id/52768`). |
| 8 | Repositori UNIDA Gontor | repo.unida.gontor.ac.id (pencarian "Asnawi Qiyamah SRA"; daftar subjek 2X1, 224 item) | TIDAK ADA deposit artikel 2018. Hanya artikel Ma'idah 2022 (repo.unida.gontor.ac.id/1827/1/…) yang terdeposit. Profil ekinerja dosen (ekinerja.unida.gontor.ac.id/dosen/view?NIY=190758) mencatat artikel 2018 (31 Juli 2018, Vol. 8, 143–169) dengan status "Belum ada bukti tautan". Email penulis: aqdi.asnawi@unida.gontor.ac.id. |
| 9 | Academia.edu | academia.edu — pencarian profil/karya Aqdi Rofiq Asnawi | TIDAK ADA unggahan artikel 2018. Yang ada dan TERBUKA PENUH: artikel 2023 Reflektika (academia.edu/112130274/…) — dipakai sebagai sumber sekunder §3 lama. |
| 10 | ResearchGate | researchgate.net — pencarian judul + nama penulis | TIDAK ADA hasil untuk artikel 2018 pada putaran ini (hanya rujukan ke artikel al-'Alaq 2021 di ResearchGate). **DIKOREKSI putaran browser: salinan ResearchGate artikel 2018 ADA (diunggah penulis, 27 hlm., tanpa login) — lihat §0.** |
| 11 | Semantic Scholar / OpenAlex / CORE | pencarian `"mutawatir.2018.8.1.143" semanticscholar OR openalex OR core.ac.uk` | TIDAK ADA hasil relevan (tidak ada mirror teks penuh). |
| 12 | Neliti | pencarian Neliti "Surah Al-Qiyamah Asnawi SRA Mutawatir" | TIDAK ADA hasil Neliti; hasil hanya mengulang Garuda + profil ekinerja + Academia 2023. |
| 13 | Buku Asnawi 2022 | *Mengenal Semitic Rhetorical Analysis (SRA) dalam Kajian Al-Qur'an Kontemporer* (Malang: Literasi Nusantara, 2022) — pencarian PDF | TIDAK ADA PDF terbuka yang ditemukan. Buku berbayar/cetak; mungkin memuat ulang analisis QS 75 — celah tersisa (lihat §4). |
| 14 | SINTA / DOAJ | Profil jurnal Mutawatir (SINTA 2) | Hanya metadata akreditasi; tidak ada tautan teks penuh di luar OJS. |

**Diagnosis teknis (DRAF, putaran lama):** tiga host berbeda (doi.org,
scholar.google.com, jurnalfuf.uinsa.ac.id laman artikel) sama-sama
mengembalikan HTTP 403 kepada layanan text-fetch, sementara mesin pencari
berhasil merayapi laman-laman OJS baru itu 3 hari lalu dan beranda jurnal
terbuka sebagai salinan crawl. Pola ini lebih menyerupai **pemblokiran
bot/crawler** daripada paywall atau berkas hilang — jurnalnya sendiri
menyatakan open-access. Diagnosis ini **terkonfirmasi** oleh putaran
browser: PDF OJS dapat diunduh lewat browser, hanya text-fetch yang
ditolak.

## 3. Sumber yang DIBACA LANGSUNG (diperbarui)

- **Primer, dibaca penuh:** Asnawi 2018, *Mutawatir* 8/1: 143–169 (PDF OJS
  + TXT PDF2Go + salinan ResearchGate; arsip §0). **TERVALIDASI.**
- **Sekunder, dibaca penuh (kini digantikan primer):** Asnawi, Anggara &
  Al Madani 2023, *Reflektika* 18/2: 226–248 (via Academia.edu) — sumber
  §1.2/§1.3 versi lama. Ringkasannya menyebut 6 pieces (hlm. 241–242,
  mengutip Asnawi 2018 hlm. 152–53) tetapi menulis Piece 5 sebagai
  "29-33" (mengikuti pengantar yang salah cetak, §1.6) sehingga ayat
  26–28 hilang dari enumerasinya. **Status: SEKUNDER — tidak lagi dipakai
  sebagai sumber skema; primer §1 yang berlaku.**
- **Metadata + abstrak, dibaca langsung:** laman Garuda profil penulis;
  laman digilib.uinsa.ac.id/52768 (abstrak disertasi 2021); beranda OJS
  baru Mutawatir.

## 4. Celah yang tersisa

1. **Disertasi 2021 via login UINSA** — digilib.uinsa.ac.id/52768 (teks
   penuh terkunci login). Disertasi mungkin membahas ulang/mengutip
   analisis QS 75 secara lebih rinci; tetap sekunder terhadap artikel
   2018. Opsional — bukan lagi penentu skema.
2. **Buku *Mengenal SRA* (2022)** — periksa via perpustakaan (PTIQ /
   UINSA / UNIDA Gontor) apakah bab contohnya memuat ulang skema QS 75.
   Opsional.
3. **Pemeriksaan berkala Garuda/OJS** — tidak lagi mendesak; teks penuh
   sudah di tangan.
4. **Balasan email penulis** — email permintaan PDF sudah terkirim
   2026-12-01 11:03 PST; bila penulis membalas dengan PDF atau komentar,
   catat balasannya di sini. Jangan kirim email kedua.

## 5. Entri prototipe (SELESAI — diantrekan 2026-12-01)

Model baru **`qiyamahSRA`** dimasukkan sebagai varian DRAF di samping
model utama HO `qiyamah` (TIDAK diubah): 6 piece sesuai §1.2, pola
passage cermin ABC/C′B′A′, `pivotIndex [2, 3]` (CC′ 16–25, hanya dalam
pembacaan konsentris — lihat §1.4), status DRAF (skema), atribusi
TERVALIDASI. Blok: `hidden_files/model_qs75_sra_block.js`. Entri
diantrekan lewat `artifact.send_input` di belakang build QS 19 yang
sedang berjalan (juga di belakang antrean Gelombang 4: lapisan al-Biqa'i
QS 81–86 + model QS 38) — **konfirmasi pendaratan masih menunggu
handoff builder** (verifikasi: node --check, tiling, `ar` hash §1.5,
model HO tidak berubah, jumlah model +1).

## 6. Anomali sitasi yang dicatat (tidak dipakai sebagai sumber)

- Sebuah daftar pustaka tesis (Ditta Maya Yudantia, UINSA 2023, tentang
  QS 46) mengutip artikel 2018 sebagai "Jurnal Mutawatir, Vol. 8. No. 1
  (2018), 1–13" — bertentangan dengan paginasi 143–169 yang terverifikasi
  dari Garuda, dari daftar pustaka artikel 2023, **dan kini dari teks
  penuh itu sendiri**. Diduga kesalahan kutip pada tesis tersebut;
  paginasi 143–169 yang dipakai lab. **TERVALIDASI** (primer).
- Kutipan "https://jurnalfuf.uinsa.ac.id/index.php/mutawatir/article/view/140"
  pada artikel Al-Ikhtiar 2025 kemungkinan terpotong (ID lama 1407);
  jangan jadikan URL itu sebagai alamat kanonis artikel. Alamat kanonis
  yang terverifikasi lewat browser: `.../article/view/1407` (PDF galley
  `.../1407/1165`).

## 7. Butir terbuka untuk pengguna

1. **Catatan usang di model HO `qiyamah`:** `modelNote` model utama HO
   masih menulis bahwa teks penuh Asnawi 2018 "belum terbaca" dan "TIDAK
   ADA satu pun rentang Asnawi yang dikutip di model ini" — kalimat itu
   kini **kedaluwarsa** karena teks penuh sudah terbaca dan varian SRA
   sudah masuk sebagai model terpisah. Model HO sendiri TIDAK diubah
   dalam putaran ini (sesuai instruksi). Perlu keputusan pengguna/agen
   induk: perbarui kalimat itu (mis. "teks penuh kini terbaca; skema
   Asnawi masuk sebagai varian `qiyamahSRA`") atau biarkan sebagai jejak
   sejarah.
2. **Status model `qiyamahSRA`:** skema DRAF; atribusi TERVALIDASI.
   Kenaikan status skema ke TERVALIDASI memerlukan keputusan ambang
   (§9) — tidak diajukan di sini.
3. Koreksi "pusat 12–19" (§1.8) — mohon konfirmasi bahwa angka itu memang
   kekeliruan silang dengan QS 73, agar tidak muncul lagi di brief
   berikut. (Sudah dicatat di dua tempat: dossier ini dan `modelNote`
   model baru.)

---
*Dossier riset — QS 75 Asnawi 2018. Disusun 2026-12-01; diperbarui
2026-12-01 11:10 PST setelah teks penuh terbaca dari primer. Prototipe:
model `qiyamahSRA` (DRAF) diantrekan; model HO `qiyamah` tidak diubah.
Status klaim mengikuti §7 standar-korpus.md: TERVALIDASI = terverifikasi
dari primer/sumber yang dibaca langsung; DRAF = belum terverifikasi;
SEKUNDER = dibaca langsung dari sumber sekunder (bukan primer artikel
2018).*
