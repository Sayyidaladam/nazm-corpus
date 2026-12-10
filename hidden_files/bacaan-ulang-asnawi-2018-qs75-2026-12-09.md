# Bacaan Ulang Asnawi 2018 tentang QS 75 — Verifikasi Independen (riset saja)

**Tanggal:** 2026-12-09
**Model:** `qiyamahSRA` (QS 75), prototipe geometri Al-Qur'an — saat ini atribusi TERVALIDASI (`mapStatus: "validated"`), skema DRAF
**Status laporan:** VERIFIKASI ULANG — atribusi TERVALIDASI **TERKONFIRMASI**; **tidak ada kenaikan status baru yang diperlukan**; tidak ada koreksi segmen/pusat pada `qiyamahSRA`
**Yang TIDAK dilakukan:** tidak ada perubahan status model, standar, atau prototipe dalam tugas ini; tidak ada email ke penulis

---

## 1. Sumber — identitas dan cara baca

- **Kutipan:** Aqdi Rofiq Asnawi, "Penerapan Semitic Rhetorical Analysis (SRA) Pada Surah Al-Qiyamah", *Mutawatir: Jurnal Keilmuan Tafsir Hadith* 8, no. 1 (Juni 2018): 143–169. DOI 10.15642/mutawatir.2018.8.1.143-169. Penerbit: Jurusan Tafsir Hadis, Fakultas Ushuluddin dan Filsafat, UIN Sunan Ampel Surabaya. ISSN cetak 2088-7523; online 2502-6321.
- **Teks penuh dibaca SELURUHNYA** — arsip lokal `hidden_files/asnawi-2018-qs75.txt`, **1.340 baris**, dibaca dari awal sampai akhir tanpa lompatan (dua chunk: baris 1–1138, lalu 1138–1340; isi mencakup abstrak, pendahuluan, metode, keenam piece, part/passage, analisis, kesimpulan hlm. 165–166, dan daftar pustaka sampai hlm. 169).
- **Integritas arsip terverifikasi ulang hari ini (2026-12-09):**
  - `asnawi-2018-qs75.txt` — 60.561 byte; SHA-256 `e7abf74cb6a4c7eeb679fa16a748afdf1e3740327e1c08a67f518861ecc97644` — **cocok** dengan hash yang dicatat dossier 2026-12-01.
  - `asnawi-2018-qs75.pdf` — 480.724 byte; SHA-256 `5b92fad5721e41df1fc0e8626f90cafefabce31e829ea986b5595035a04ef124` — **cocok** dengan hash dossier.
- **Dossier pembacaan 2026-12-01** (`hidden_files/dossier-qs75-asnawi-2018.md`) dibaca penuh dan diperiksa klaim per klaim terhadap teks — hasilnya §4–§5 di bawah. Dua kekeliruan dossier ditemukan (§7) — keduanya soal pembanding HO, bukan soal skema Asnawi.
- **Blok model yang dibandingkan:** `hidden_files/model_qs75_sra_block.js` (payload `qiyamahSRA`) dan blok live `qiyamah` HO (disalin dalam `hidden_files/w9-apply-scratch/w9-RING_MODELS.js` baris 3267 dst.; batas-batasnya dikonfirmasi pula oleh verifikasi visual §9A 141).

### 1.1 Cek sumber live (2026-12-09) — arsip lokal kini satu-satunya akses teks penuh yang bekerja

| # | Jalur | Hasil hari ini |
|---|---|---|
| 1 | OJS baru — laman artikel `jurnalfuf.uinsa.ac.id/index.php/mutawatir/article/view/1407` | **403 (access denied)** via text fetch — sama seperti putaran 2026-12-01. Jurnal menyatakan open-access; pola ini tetap menyerupai pemblokiran bot/crawler, bukan paywall. |
| 2 | Garuda (Kemendiktisaintek) — profil penulis | **TERBUKA** (hasil pencarian, crawl 6 hari lalu): entri artikel + abstrak + DOI 10.15642/mutawatir.2018.8.1.143-169 terkonfirmasi; hanya metadata/abstrak, tanpa teks penuh. |
| 3 | ResearchGate — pencarian judul + nama penulis | **Tidak muncul** hasil ResearchGate pada pencarian hari ini (hanya Garuda + Academia 2023). Salinan RG yang ditemukan lewat browser 2026-12-01 (diunggah penulis, 27 hlm., tanpa login) **tidak terverifikasi ulang** pada putaran ini — catatannya tetap bersandar pada temuan 2026-12-01. |
| 4 | Semantic Scholar / OpenAlex — pencarian DOI | **Tidak ada** record yang muncul untuk DOI ini. |
| 5 | Google Scholar — via tautan Garuda | Tidak dicoba ulang; putaran 2026-12-01 sudah 403. |

**Kesimpulan akses:** teks penuh kini hanya dapat dibaca dari arsip lokal (`asnawi-2018-qs75.pdf/.txt`). DOI/OJS masih menolak text fetch (403). Tidak ada sumber live baru yang mengubah atau membantah isi arsip.

---

## 2. Bukti — skema Asnawi verbatim

### 2.1 Kerangka tingkatan dan pola (hlm. 148–149)

Tingkatan, dari terkecil ke terbesar: **member (mafsil) → segment (far') → piece (qism) → part (juz') → passage (maqta') → sequence (silsilah) → section (shu'bah) → book (kitab)**. Tiga pola simetri: **paralel** (ABC/A′B′C′), **konsentris/cincin** (ABC/x/A′B′C′ atau ABC/x/C′B′A′), **cermin** (ABC/C′B′A′ — tanpa konsentrasi teks di tengah). Tanda **waqf** dipakai sebagai pembatas antar member, sebagai jawaban atas kritik Sinai atas pemotongan arbitrer.

### 2.2 Enam piece (hlm. 152–161) — verbatim dari teks

> "Ada 6 pieces yang penulis temukan pada surah al-Qiya>mah sebagaimana berikut" (hlm. 152–153).

| Piece | Label | Rentang (tabel) | Pola internal | Pusat piece | Hlm. |
|---|---|---|---|---|---|
| 1 | A | 1–5 | konsentris A–B–A′ (A 1–2 / B 3 / A′ 4–5) | **ay. 3** | 153–155 |
| 2 | B | 6–15 | paralel AB 6–9 / A′B′ 10–15 | — (paralel) | 155–156 |
| 3 | C | 16–19 | paralel AB 16–17 / A′B′ 18–19 | — (paralel) | 156–157 |
| 4 | C′ | 20–25 | konsentris A–B–A′ (A 20–21 / B 22–23 / A′ 24–25) | **ay. 22–23** | 157–159 |
| 5 | B′ | 26–33 | paralel AB 26–30 / A′B′ 31–33 | — (paralel) | 159–160 |
| 6 | A′ | 34–40 | konsentris A–B–A′ (A 34–35 / B 36 / A′ 37–40) | **ay. 36** | 160–161 |

Kutipan kunci per piece (jeda baris ekstraksi PDF dirapikan; isi kata tidak diubah):

- **Piece 1, pusat ay. 3:** "Ayat ke-3 adalah pusat piece karena ia satu-satunya pertanyaan dan menjadi titik tolak perubahan tema dari sumpah Allah ke penegasan Allah atas kekuasaan-Nya. Hal ini sesuai dengan hukum Lund pertama bahwa pusat teks menjadi titik perubahan (the turning point) dalam suatu kelompok teks."
- **Piece 2, paralel:** "Susunan piece ini berupa paralel karena segment AB bersimetri dengan segment A′B′. Masing-masing segment dibuka dengan pertanyaan manusia: ayat ke-6 tentang kapankah hari Kiamat itu, sedangkan ayat ke-10 tentang ke mana tempat berlari."
- **Piece 3, paralel:** "Dari segi bentuk dan kandungan kalimat, ayat ke-16 dan ayat ke-18 berpasangan karena sama-sama mengandung perintah; pertama, perintah untuk tidak menggerakkan lidah dan kedua, perintah untuk mengikuti bacaan. Sedangkan ayat ke-17 berpasangan dengan ayat ke-19 karena sama-sama bersifat penekanan menggunakan kata 'sesungguhnya' (inna)… Dengan demikian susunan teks piece ini adalah susunan paralel ABA′B′ sesuai dengan prinsip SRA."
- **Piece 4, pusat ay. 22–23:** "Ayat ke-22-23 menjadi pusat komposisi konsentris ini karena menjadi titik tolak perubahan tema pada ayat ke-20-21 yang menjelaskan kecenderungan manusia di dunia ke ayat ke-24-25 yang menerangkan keadaan di akhirat. Hal ini sesuai dengan hukum Lund pertama."
- **Piece 5, paralel:** "Salah satu alasan mengapa penulis menentukan susunan simetri paralel ialah adanya kata 'ila>' pada ayat 30 dan 33 yang berarti 'ke' atau 'kepada', yang pertama menunjukkan perginya manusia kepada Tuhannya, sedangkan yang kedua perginya manusia kepada keluarganya. Selain itu, ada hubungan sebab akibat antara kedua segment, segment AB adalah akibat dari segment A′B′."
- **Piece 6, pusat ay. 36:** "Ayat 36 merupakan pusat dari susunan teks di atas, karena ayat tersebut menunjukkan pokok pembahasan bahwa ada di antara manusia yang tidak percaya atas kebangkitan manusia setelah meninggal untuk diminta pertanggungjawaban atas apa yang dikerjakan di dunia."

### 2.3 Dua part dan satu passage (hlm. 161–164)

- **Part 1 — ABC, ayat 1–19** (tabel hlm. 161): A = Piece 1, B = Piece 2, C = Piece 3.
- **Part 2 — A′B′C′ disajikan urutan cermin C′, B′, A′, ayat 20–40** (tabel hlm. 162): C′ = Piece 4, B′ = Piece 5, A′ = Piece 6.
- **Tingkat passage: CERMIN ABC/C′B′A′** — verbatim hlm. 164:

> "Dengan demikian, surah al-Qiya>mah tersusun atas sebuah passage (maqt a') yang terdiri dari 2 part (juz') dengan pola susunan simetris cermin sesuai dengan prinsip-prinsip Semitic Rhetoric."

- **Pasangan antar-part (hlm. 162–164):**
  - **A↔A′:** "Piece A berpasangan dengan piece A′ karena pusat teks pada keduanya sama-sama berbentuk pertanyaan yang saling berhubungan. Pertanyaan pertama pada ayat 3, 'Apakah manusia mengira bahwa Kami tidak akan mengumpulkan (kembali) tulang-belulangnya?' Sedangkan pertanyaan pada pusat piece A′ adalah pada ayat 36, 'Apakah manusia mengira, dia akan dibiarkan begitu saja (tanpa pertanggungjawaban)?'"
  - **B↔B′:** kesamaan tema; "pada ayat ke-12 dan ke-30 terdapat kemiripan redaksi, ila> rabbika yawmaidhin… (kepada Tuhanmulah pada hari itu…)."
  - **C↔C′:** "Adapun piece C dan C′ juga berpasangan karena kedua-duanya menegaskan teguran Allah kepada manusia. Teguran pada piece C secara spesifik kepada Nabi, sedangkan piece C′ kepada manusia." — plus "Ungkapan lita'jala bih (karena tergesa-gesa) di ayat ke-16 pada piece C juga mirip dengan kata al-'aj>ilah (sesuatu yang tergesa-gesa) di ayat ke-20 pada piece C′."

### 2.4 PUSAT KESELURUHAN — dua pembacaan (Kesimpulan, hlm. 165–166) — TERKONFIRMASI

Verbatim hlm. 165–166:

> "Surah al-Qiyamah secara keseluruhan pun dapat dinilai dengan dua pola susunan yang berbeda, konsentris dan cermin. Hal ini menunjukkan fleksibilitas dalam penentuan pola susunan, namun tetap sesuai dengan prinsip-prinsip SRA."

> "Pendapat Richard Bell bahwa ayat 16-19 tidak ada sangkut pautnya dengan surah ini menjadi terbantahkan, bahkan kelompok ayat ini merupakan bagian dari part CC' yang merupakan titik konsentrasi surah."

**Jawaban atas pertanyaan tugas:** ya, ada **dua pembacaan pusat**, persis seperti dossier §1.4:

- **Pembacaan cermin: TIDAK ada satu pusat tunggal** (pola cermin ABC/C′B′A′ menurut definisi hlm. 148 "tidak memiliki konsentrasi teks di tengah").
- **Pembacaan konsentris: pusatnya CC′ = Piece 3 + Piece 4 (ayat 16–25), "titik konsentrasi surah".**

Catatan kejujuran: frasa artikel "part CC′" adalah pemakaian longgar — CC′ melintasi batas part (C di Part 1, C′ di Part 2), jadi bukan satu part. Model `qiyamahSRA` sudah benar menandai ini sebagai `pivotIndex [2, 3]` (dua piece tengah), bukan satu part dan bukan satu ayat. Tidak ada koreksi yang diperlukan; hanya penamaan artikelnya yang longgar.

### 2.5 Dua salah cetak — TERKONFIRMASI dari teks (bukan dari dossier saja)

- **Piece 4, pengantar hlm. 157:** "Kelompok teks selanjutnya adalah ayat ke-19-25 yang membentuk struktur simetris konsentris dengan 3 segment pembentuknya" — tetapi tabel piece (hlm. 158: A 20–21 / B 22–23 / A′ 24–25) dan tabel part (hlm. 162: Piece 4 = 20–25) memberi **20–25**. Model mengikuti tabel — **benar**.
- **Piece 5, pengantar hlm. 159:** "Kelompok teks ini terdiri dari ayat 29-33 yang menunjukkan susunan simetri paralel dengan dua segment" — tetapi tabel piece (hlm. 159: segment AB memuat ay. 26, 27, 28, 29, 30) dan tabel part (hlm. 162: Piece 5 = 26–33) memberi **26–33**. Model mengikuti tabel — **benar**. Ayat 26–28 terpetakan dalam Piece 5 segment AB; tidak ada ayat yang hilang.
- **"Pusat 12–19": TIDAK ADA.** `grep` atas teks penuh: 0 kemunculan "12–19" maupun "12-19". Larangan dossier §1.8 **terkonfirmasi** — angka itu adalah pusat varian SRA QS 73 (Asnawi dkk. 2025, §9A 128), bukan QS 75.

### 2.6 Catatan metodologis penulis sendiri (hlm. 165–166) — relevan untuk kejujuran model

> "Misalnya pada kajian ini penulis menjadikan ayat 1-5 sebagai satu piece dengan pola simetri konsentris. Aplikator lain bisa jadi berpendapat bahwa seharusnya piece pertama tersebut terdiri atas ayat 1-6 dengan pola simetri paralel. Alasannya karena ayat 1-6 diakhiri dengan sajak 'ah', kemudian baru pada ayat ke-7 diakhir dengan sajak yang berbeda. Komposisi paralel AB/A′B′ terwujud karena ayat ke-3 dan ayat ke-6 berpasangan mengingat sama-sama berupa pertanyaan."

Implikasi: batas 5|6 pada Piece 1 diakui penulis sendiri sebagai pilihan aplikator — dan alternatif 1–6 itu **persis** segmen A model HO `qiyamah`. Perbedaan SRA vs HO pada batas ini adalah perbedaan pilihan yang sah menurut penulisnya sendiri, bukan kesalahan salah satu pihak. Juga: "pengembangan ini belum diaplikasikan pada ayat-ayat yang panjang, sehingga belum bisa dikatakan final" (soal waqf, hlm. 166).

---

## 3. Sifat bukti — apa artikel ini sebenarnya lakukan dengan QS 75

Berbeda dengan QS 106 (Asnawi & Idri 2020), di mana skema adalah **contoh Cuypers yang direproduksi**, artikel 2018 ini adalah **analisis asli Asnawi atas QS 75** — surah dipilih justru karena "belum dikaji oleh Cuypers" (hlm. 146, cat. kaki 13: "Melalui karya-karyanya, Cuypers telah menerapkan SRA pada surah al-Fa>tih}ah, al-Ma>'idah, dan 33 surah terakhir"). Artikel ini menerapkan SRA langkah demi langkah (member → segment → piece → part → passage) dengan argumen simetri dan dukungan tafsir klasik/kontemporer serta asbab nuzul (ay. 3, 16, 34–35) pada tiap piece. Ini analisis primer penuh, bukan kutipan sekunder.

---

## 4. Perbandingan segmen-demi-segmen

### 4.1 Artikel vs model `qiyamahSRA` — COCOK PERSIS 6/6

Model `qiyamahSRA` (payload `model_qs75_sra_block.js`): A 75:1–5 / B 75:6–15 / C 75:16–19 / C′ 75:20–25 / B′ 75:26–33 / A′ 75:34–40; pairs A,B,C,C,B,A; `pivotIndex [2, 3]`; judul "ABC/C′B′A′ — 6 piece, 2 part, 1 passage; pusat konsentris CC′ 16–25, cermin tanpa pusat tunggal".

| Segmen | Asnawi 2018 (tabel + prosa) | Model `qiyamahSRA` | Cocok? |
|---|---|---|---|
| A / Piece 1 | 1–5; konsentris A 1–2 / B 3 / A′ 4–5; pusat ay. 3 | ref 75:1–5, pair A, mirror 5; note: pusat ay. 3 | **Ya, persis** |
| B / Piece 2 | 6–15; paralel AB 6–9 / A′B′ 10–15 | ref 75:6–15, pair B, mirror 4; note: paralel AB/A′B′ | **Ya, persis** |
| C / Piece 3 | 16–19; paralel AB 16–17 / A′B′ 18–19 | ref 75:16–19, pair C, mirror 3; note: paralel AB/A′B′ | **Ya, persis** |
| C′ / Piece 4 | 20–25; konsentris A 20–21 / B 22–23 / A′ 24–25; pusat ay. 22–23 | ref 75:20–25, pair C, lab C′, mirror 2; note: pusat ay. 22–23 | **Ya, persis** |
| B′ / Piece 5 | 26–33; paralel AB 26–30 / A′B′ 31–33 | ref 75:26–33, pair B, lab B′, mirror 1; note: paralel AB/A′B′ | **Ya, persis** |
| A′ / Piece 6 | 34–40; konsentris A 34–35 / B 36 / A′ 37–40; pusat ay. 36 | ref 75:34–40, pair A, lab A′, mirror 0; note: pusat ay. 36 | **Ya, persis** |

| Unsur tingkat atas | Artikel | Model | Cocok? |
|---|---|---|---|
| Jumlah piece | 6 | 6 | **Ya** |
| Part | 2 (ABC 1–19; A′B′C′ 20–40) | 2 (tersirat dari urutan segmen) | **Ya** |
| Passage | 1, pola **cermin ABC/C′B′A′** (hlm. 164) | 1 passage, cermin ABC/C′B′A′ | **Ya, persis** |
| Pasangan antar-part | A↔A′ (ay. 3 ↔ 36), B↔B′ (ay. 12 ↔ 30), C↔C′ (teguran; ʿajila) | pasangan cermin yang sama, dicatat di modelNote | **Ya** |
| Pusat keseluruhan | Dua pembacaan: cermin tanpa pusat tunggal; konsentris CC′ 16–25 "titik konsentrasi surah" | Judul + modelNote: "pusat konsentris CC′ 16–25, cermin tanpa pusat tunggal"; `pivotIndex [2, 3]` hanya untuk pembacaan konsentris | **Ya, persis** |
| Tiling | 1–40 penuh, tanpa tumpang tindih (mengikuti tabel, bukan pengantar yang salah cetak) | 1–5 / 6–15 / 16–19 / 20–25 / 26–33 / 34–40 = 40 ayat penuh | **Ya, persis** |

**Tidak ada satu pun selisih antara teks artikel dan segmen `qiyamahSRA`.** Semua klaim dossier §1.2–§1.4 tentang skema **terkonfirmasi kata-per-kata** dari primer, termasuk kedua pembacaan pusat dan kedua koreksi salah cetak.

### 4.2 Artikel (SRA) vs model `qiyamah` HO — BERBEDA pada 4 batas, SEPAKAT pada 2 batas

Model HO live `qiyamah` (DRAF): A 1–6 / B 7–15 / C 16–19 / C′ 20–21 / B′ 22–35 / A′ 36–40; `pivotPair [2, 3]`; pasangan terdalam C/C′ 16–21. Perbandingan per batas (batas = garis antar dua ayat berurutan):

| Batas | HO | SRA (Asnawi) | Putusan |
|---|---|---|---|
| 5\|6 | di dalam A (1–6) | P1 \| P2 (1–5 \| 6–15) | **BERBEDA** |
| 6\|7 | A \| B (1–6 \| 7–15) | di dalam P2 (6–15) | **BERBEDA** |
| 15\|16 | B \| C | P2 \| P3 | **SAMA** |
| 19\|20 | C \| C′ | P3 \| P4 | **SAMA** |
| 21\|22 | C′ \| B′ (20–21 \| 22–35) | di dalam P4 (20–25) | **BERBEDA** |
| 25\|26 | di dalam B′ (22–35) | P4 \| P5 (20–25 \| 26–33) | **BERBEDA** |
| 30\|31 | di dalam B′ (22–35) | di dalam P5 (26–33) | **SAMA** (tidak ada batas di kedua skema) |
| 33\|34 | di dalam B′ (22–35) | P5 \| P6 (26–33 \| 34–40) | **BERBEDA** |
| 35\|36 | B′ \| A′ (22–35 \| 36–40) | di dalam P6 (34–40) | **BERBEDA** |

Perbandingan segmen-demi-segmen:

| Segmen | HO | SRA | Putusan |
|---|---|---|---|
| Segmen 1 | A 1–6 | P1 1–5 | **BERBEDA** (satu ayat: ay. 6) |
| Segmen 2 | B 7–15 | P2 6–15 | **BERBEDA** (ay. 6 pindah) |
| Segmen 3 | C 16–19 | P3 16–19 | **COCOK persis** |
| Segmen 4 | C′ 20–21 | P4 20–25 | **BERBEDA** (ay. 22–25 pindah) |
| Segmen 5 | B′ 22–35 | P5 26–33 | **BERBEDA** (kedua ujung bergeser) |
| Segmen 6 | A′ 36–40 | P6 34–40 | **BERBEDA** (ay. 34–35 pindah) |
| Pusat | pasangan terdalam C/C′ 16–21, cermin tanpa pusat tunggal | dua pembacaan: cermin tanpa pusat tunggal; konsentris CC′ 16–25 | **SEBAGIAN COCOK** — pembacaan cermin sepakat (tanpa pusat tunggal); pusat konsentris SRA (16–25) lebih lebar 4 ayat daripada pasangan terdalam HO (16–21) |

**Tidak dapat dibandingkan:** tidak ada — semua segmen kedua model memetakan ayat 1–40 secara penuh, sehingga tiap segmen dapat dibandingkan langsung. Perbedaan ini adalah perbedaan dua skema yang sah (HO vs SRA), bukan kesalahan pencatatan; keduanya tampil sebagai model terpisah dan **tidak boleh digabung menjadi hibrida**.

---

## 5. Penilaian ambang P-01 / §9A 39

Ambang §9A 39 (P-01): **satu artikel SRA Indonesia peer-review yang dibaca penuh CUKUP untuk TERVALIDASI (atribusi)**; skema itu sendiri tetap dapat dipersoalkan dan label model selalu menampilkan sumber tunggalnya.

- **Gerbang baca-penuh: LULUS.** Artikel peer-review (*Mutawatir*, SINTA 2) dibaca penuh dari primer — pertama 2026-12-01, dan kini **dibaca penuh ulang secara independen** pada 2026-12-09 (1.340 baris, seluruhnya). Identitas bibliografis terkonfirmasi dari Garuda + teks penuh itu sendiri (hlm. 143–169, DOI cocok).
- **Atribusi: TERKONFIRMASI.** Skema yang diklaim atas nama Asnawi 2018 cocok persis dengan teks artikel pada keenam piece, pasangan antar-part, tingkat passage, dan kedua pembacaan pusat. Tidak ada satu pun batas segmen atau klaim pusat yang perlu dikoreksi pada `qiyamahSRA`.
- **Status skema: tetap DRAF** — tidak ada usulan kenaikan skema dalam laporan ini. Kenaikan skema penuh memerlukan putusan tersendiri (ambang §9), dan bacaan ulang ini tidak mengajukan apa pun ke arah itu. Catatan kejujuran yang sudah ada tetap berlaku: subjektivitas aplikator diakui penulis sendiri (hlm. 165), dan pengembangan waqf "belum bisa dikatakan final" (hlm. 166).

---

## 6. Putusan dan rekomendasi

**PUTUSAN: atribusi TERVALIDASI yang sudah ada pada `qiyamahSRA` TERKONFIRMASI.**

- Skema Asnawi 2018 cocok **persis** dengan keenam segmen `qiyamahSRA`, pola passage cermin ABC/C′B′A′, dan kedua pembacaan pusat (cermin tanpa pusat tunggal; konsentris CC′ 16–25).
- **Tidak ada kenaikan status baru yang diperlukan** — atribusi sudah TERVALIDASI sejak §9A 39 (ambang P-01) dan lencana `mapStatus: "validated"` sudah diselaraskan §9A 117 (diterapkan 2026-12-02). Hero tidak berubah.
- **Tidak ada koreksi segmen atau pusat yang diusulkan untuk `qiyamahSRA`.** Pilihan model mengikuti tabel (20–25, 26–33) atas pengantar yang salah cetak (19–25, 29–33) adalah pilihan yang benar, terkonfirmasi ulang dari teks.
- **Tidak ada draf entri §9A baru** dalam laporan ini, karena tidak ada perubahan yang diusulkan pada model atau standar.
- Perbandingan vs model HO `qiyamah`: sepakat pada batas 15\|16 dan 19\|20 (dan 30\|31 sebagai ketiadaan batas di kedua skema); berbeda pada 5\|6, 6\|7, 21\|22, 25\|26, 33\|34, 35\|36; pusat konsentris SRA 16–25 vs pasangan terdalam HO 16–21. Perbedaan ini sudah tercatat sebagai dua model terpisah — **model HO tidak diubah**.

---

## 7. Temuan baru dari bacaan ulang — DUA KEKELIRUAN DOSSIER §1.9 + SATU PARAGRAF modelNote YANG KEDALUWARSA (usulan, menunggu putusan pengguna)

Temuan ini **tidak menyangkut skema Asnawi** (yang terkonfirmasi penuh), melainkan catatan pembanding HO yang ditulis dossier pada 2026-12-01 — sebelum revisi R5 mengubah batas HO. Semuanya diusulkan sebagai **perbaikan redaksi, menunggu putusan pengguna; bukan penerapan**.

### 7.1 Dossier §1.9 memakai batas HO lama (pra-R5)

Tabel §1.9 menulis HO sebagai "A 1–6 / B 7–15 / C 16–19 / C′ 20–21 / B′ 22–30 / A′ 31–40". Model HO live saat ini — terkonfirmasi dari blok live dan verifikasi visual §9A 141 (cek browser parent 2026-12-02, LULUS V1–V10) — adalah **B′ 22–35 / A′ 36–40**. Akibatnya tiga baris tabel §1.9 salah terhadap HO saat ini:

| Baris §1.9 | Yang tertulis | Yang benar terhadap HO live |
|---|---|---|
| 25\|26 | "di dalam B′ … SAMA (batas 25\|26 kini ada di kedua skema)" | **BERBEDA** — 25\|26 adalah batas hanya di SRA; di HO ia di dalam B′ 22–35. Klaim "SAMA" itu sendiri bertentangan dengan kolom HO pada baris yang sama ("di dalam B′"). (Catatan: klaim ini sudah keliru bahkan terhadap HO lama, karena HO lama B′ 22–30 juga memuat 25\|26 di dalamnya.) |
| 30\|31 | "B′ \| A′ … BERBEDA" | **SAMA** (tidak ada batas di kedua skema) — HO B′ 22–35 dan SRA P5 26–33 sama-sama memuat 30\|31 di dalam. |
| 33\|34 | "di dalam A′ … BERBEDA" | Tetap BERBEDA, tetapi alasannya berubah: 33\|34 kini di dalam HO B′ 22–35 (bukan A′), dan batas di SRA P5\|P6. |

Dua batas yang tidak dicantumkan §1.9 sama sekali: **6\|7** (HO A\|B; SRA di dalam P2 — BERBEDA) dan **35\|36** (HO B′\|A′; SRA di dalam P6 — BERBEDA). Tabel yang benar adalah §4.2 laporan ini.

### 7.2 Paragraf pembanding di modelNote `qiyamahSRA` kedaluwarsa terhadap HO live

Paragraf "PEMBANDING DENGAN MODEL UTAMA HO" pada `model_qs75_sra_block.js` (payload yang masuk prototipe; §9A 117 menyatakan source/modelNote tidak diubah saat penyeragaman lencana, jadi teks ini hampir pasti masih live) menulis:

> "berbeda pada 5|6 (HO A 1–6 vs SRA Piece 1 1–5), 21|22 (HO C′ 20–21 | B′ 22–30 vs SRA Piece 4 20–25), 30|31 (HO B′ berakhir 30 vs SRA Piece 5 26–33), 33|34 (HO A′ mulai 31 vs SRA Piece 6 34–40)"

Tiga dari empat perbandingan itu memakai batas HO pra-R5 (B′ berakhir 30, A′ mulai 31). Terhadap HO live (B′ 22–35, A′ 36–40), yang benar adalah §4.2 laporan ini: berbeda pada 5\|6, 6\|7, 21\|22, 25\|26, 33\|34, 35\|36; sepakat pada 15\|16, 19\|20 (dan 30\|31 sebagai ketiadaan batas di kedua skema).

**Usulan (menunggu putusan pengguna):** perbarui paragraf pembanding modelNote `qiyamahSRA` (ID/EN/AR) dan tabel dossier §1.9 ke batas HO live, memakai tabel §4.2 laporan ini sebagai acuan. Ini perbaikan redaksi catatan pembanding saja — **bukan perubahan segmen, pivot, status, atau skema** pada model mana pun.

### 7.3 Butir terbuka lama yang tetap berlaku (dari dossier §7)

- `modelNote` model HO `qiyamah` sudah diperbarui (kini menulis teks penuh Asnawi 2018 terbaca dan skemanya masuk sebagai varian `qiyamahSRA`) — butir terbuka no. 1 dossier **sudah terselesaikan** di live dan tidak lagi memerlukan tindakan.
- Status `qiyamahSRA` tetap: skema DRAF, atribusi TERVALIDASI. Kenaikan skema memerlukan keputusan ambang (§9) — **tidak diajukan di sini**.

---

## 8. Apa yang masih menghalangi

Tidak ada yang menghalangi putusan atas tugas ini — verifikasi selesai penuh dari primer:

- **Terkonfirmasi:** skema Asnawi 2018 (6 piece, 2 part, 1 passage cermin, dua pembacaan pusat), kedua salah cetak, ketiadaan "pusat 12–19", dan kecocokan persis dengan `qiyamahSRA`.
- **Satu-satunya yang tidak terverifikasi ulang:** salinan ResearchGate (temuan browser 2026-12-01) tidak muncul pada pencarian hari ini — tetapi tidak diperlukan, karena arsip lokal PDF/TXT sudah terverifikasi hash-nya dan dibaca penuh.
- **Akses live tetap tertutup untuk text fetch** (OJS 403; DOI 403 pada putaran sebelumnya; Semantic Scholar/OpenAlex tanpa record) — arsip lokal adalah satu-satunya akses teks penuh yang bekerja, dan integritasnya terverifikasi.
- **Yang menunggu putusan pengguna:** hanya usulan redaksi §7 (perbarui paragraf pembanding modelNote `qiyamahSRA` + tabel dossier §1.9 ke batas HO live pasca-R5). Bukan blocker untuk status model mana pun.

---

*— Laporan riset, 2026-12-09. Pembaca independen kedua atas Asnawi 2018 (bacaan pertama 2026-12-01, dossier `hidden_files/dossier-qs75-asnawi-2018.md`). Tanpa perubahan model, standar, atau prototipe; tanpa email ke penulis.*
