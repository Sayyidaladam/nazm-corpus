# Dokumentasi Skema Rinci AyahGuide — QS 34 (Saba'), QS 71 (Nuh), QS 68 (Qalam varian)

**Tanggal:** 2026-12-09
**Tugas:** mendokumentasikan skema rinci AyahGuide untuk tiga surah agar tiga kandidat validasi dari perburuan sumber primer (2026-12-09) bisa dibandingkan.
**Riset + dokumentasi saja — tidak ada status model, standar, atau prototipe yang diubah.**

## Sumber yang dipakai

1. **Skema AyahGuide sebagaimana tercatat di prototipe** — ekstraksi verbatim dari berkas live prototipe geometri Al-Qur'an (`RING_MODELS`, index.html ±13.080 baris) lewat inspeksi artefak 3949bf3d, 2026-12-09. Kunci model: `saba` (QS 34), `nuh` (QS 71), `qalamAyahGuide` (QS 68). Ketiganya berstatus DRAF; tiap surah hanya punya satu model AyahGuide.
2. **Halaman AyahGuide sendiri** — dicari lewat web (tanpa menebak URL), dibaca langsung 2026-12-09: `ayahguide.com/posts/nuh` (QS 71, cincin lengkap), `ayahguide.com/surahs/al-qalam` (QS 68, cincin lengkap). Untuk QS 34 tidak ditemukan halaman cincin (hanya tadabbur 34:11) — lihat §1.3.
3. **Kandidat akademik** — dari laporan perburuan `hidden_files/perburuan-sumber-primer-50-draf-2026-12-09.md`:
   - QS 34: Alinejad Omran 2020 (Persia), PDF dibaca ulang langsung dalam tugas ini (ekstraksi teks rusak; lihat §1.4).
   - QS 71: Ariansyah, Asnawi & Suharto 2025 — skema diambil dari laporan perburuan (teks penuh sudah dibaca penuh dan terverifikasi di sana).
   - QS 68: Zubaidi, Fattah & Asnawi 2023 — skema diambil dari laporan perburuan (teks penuh sudah dibaca penuh dan terverifikasi di sana).
4. **Pembanding tambahan** — Tafsir Lab, "Sūrat Sabaʾ Commentary" (tafsirlab.com/en/sura/34), dipakai HANYA sebagai silang-cek ekstraksi PDF Persia (§1.4), bukan sebagai saksi validasi (situs berlabel AI; aturan lab §9A 37).

## Metode perbandingan

- "COCOK" = rentang dan pusat sama persis. "COCOK SEBAGIAN" = bentuk dan pusat sama, batas dalam berbeda di titik yang disebut. "BERBEDA" = pusat dan/atau batas-batas berbeda secara substansial. "BELUM BISA DIBANDINGKAN" = datanya tidak cukup (disebut alasannya).
- Rentang AG dikutip verbatim dari prototipe (dan dari halaman AG bila berhasil dibaca); rentang akademik dikutip dari laporan perburuan / pembacaan langsung.
- Tidak ada skema atau kutipan yang dikarang. Bila suatu sumber tidak bisa dibaca penuh, batasannya ditulis apa adanya.

---

## §1. QS 34 Saba' — model `saba` (DRAF)

### 1.1 Skema AyahGuide sebagaimana tercatat di prototipe (verbatim)

- **Judul ID:** "Struktur cermin — Saba' (QS 34), AyahGuide: AB/C/B′A′ — pusat C 15–21, titik balik ay. 20–21 (DRAF)"
- **pivotIndex:** 2 (segmen C). Tanpa field mapStatus.
- **Segmen:**
  - A — 34:1–9 — "A: ilmu dan kuasa Allah yang total, dan pengingkaran Hari Kiamat — bingkai kosmologis: pujian pembuka al-ḥamdu lillāh"
  - B — 34:10–14 — "B: nikmat bagi yang bersyukur — Dawud dan Sulaiman: besi dilunakkan, angin ditundukkan, jin bekerja"
  - C — 34:15–21 — **PUSAT** — "Pusat C: nikmat bagi yang tidak bersyukur — Saba': dua kebun, banjir bendungan, dan taruhan Iblis yang terbukti". Catatan segmen: "POROS surah menurut AyahGuide: 'The center of the ring — the Saba narrative and the Iblis verse — is the gravitational core.' Titik balik ay. 20–21 ... 'The pivot falls at ayah 20-21'."
  - B′ — 34:22–42 — "B′: konfrontasi — setiap sandaran palsu dilucuti, harta terungkap sebagai ujian"
  - A′ — 34:43–54 — "A′: Hari itu tiba, pengingkaran terbukti salah — pertanyaan terakhir: apa yang akan kamu lakukan dengan kebenaran ini?"
- **Sumber tercatat (ID, verbatim):** "AyahGuide (anonim; tadabbur, bukan fatwa), «Surah Saba: Reflection & Tadabbur», ayahguide.com/surahs/saba — dibaca langsung 2026-12-01 (perayapan 18:29 UTC): bagian «The Ring» verbatim + bagian «The Turning Point» (poros ay. 20–21) + judul-judul «Walking Through the Surah» mengonfirmasi tiap batas; halaman menyatakan «This is a tadabbur — a contemplative reflection. It is not a fatwā.»; tanpa nama penulis; status DRAF."
- **Catatan modelNote yang relevan:** (a) tidak ada pembanding akademik independen untuk skema ini (Farrin 2014 Appendix A tidak memuat QS 34; tidak ada model QS 34 di Heavenly Order); (b) **ASIMETRI: B′ 21 ayat vs B 5 ayat** — asimetri terbesar di antara pasangan cermin model ini, dicatat eksplisit; (c) dua nuansa halaman dicatat, bukan dirapikan: bagian "The Parallel Dynasties" menyebut pasangan B↔C (10–14 ↔ 15–21) sebagai "the mirrored pair at its center", sementara bagian "The Ring" menempatkan C sebagai pusat dengan B bercermin pada B′ — model ini mengikuti "The Ring" verbatim; ringkasan "With more granularity" menyebut "the closing sequence (42–54)" yang melintasi batas B′/A′ 42|43 — pengelompokan prosa, bukan klaim struktural; (d) Quran Architecture punya halaman struktur QS 34 bertahap, bukan cincin — dicatat sebagai catatan penelitian, TIDAK dimasukkan.

### 1.2 Skema AyahGuide dari halaman sendiri — TIDAK DITEMUKAN ULANG dalam tugas ini

Pencarian web 2026-12-09 untuk halaman cincin Saba' di ayahguide.com hanya menemukan tadabbur 34:11 ("Dawud's Iron: Work as Worship in the Quran", ayahguide.com/posts/dawud-iron-work-worship-quran) — bukan halaman cincin surah. **Catatan prototipe (pembacaan langsung 2026-12-01) tetap menjadi satu-satunya rekaman skema AG QS 34.** Kemungkinan: halaman surah Saba' sudah diubah/dipindah sejak dibaca, atau tidak terindeks. Perbandingan di §1.5 memakai skema AG sebagaimana tercatat di prototipe.

### 1.3 Skema pembanding akademik — Alinejad Omran 2020

- **Kutipan:** Roohallah Mohamad Alinejad Omran, "Studying and explaining the continuity of the verses of Surah Saba according to the method of Neal Robinson", *Quranic Studies and Islamic Culture* 4(2) (Summer 2020): 91–117. DOI: 10.22034/isqs.2020.5518. Open Access CC BY 4.0. PDF: https://quranicstudies.ihcs.ac.ir/article_5518_add5aebfcb33a2206b6497d53bc4f309.pdf?lang=en
- **Metode:** model kesinambungan Neal Robinson (pengulangan kata / *hooked keywords*).
- **Struktur (dari abstrak Inggris, verbatim):** "By determining the sections of the surah, it was found that if only the five sections are examined, only the symmetry relationship between the first and fifth sections in the surah will be visible, but if the sections are divided into several subsections based on semantic relationship, the inverse order between the subsection sections shows itself. ... The first part of the first part and the last part of the last part, ie the initial and final verses of the surah, are also used as the opening and closing signs of the surah."
- **Notasi struktur (dari badan artikel):** "A2,B1,B2,B3,C1……..C'1,B'3,B'2,B'1,A'2" — pola kiasmus/ring ABC…C′B′A′ pada tingkat sub-bagian.
- **Rentang sub-bagian (REKONSTRUKSI dari tabel hlm. 113–115 PDF, ekstraksi teks rusak — lihat §1.4):**

| Bagian | Sub-bagian | Rentang | Pasangan |
|---|---|---|---|
| A | A1 | 1–2 | ↔ A′1 (51–54) |
| A | A2 | 3–9 | ↔ A′2 (46–50) |
| B | B1 | 10–14 | ↔ B′1 (40–45) |
| B | B2 | 15–17 | ↔ B′2 (34–39) |
| B | B3 | 18–21 | ↔ B′3 (31–33) |
| C (pasangan tengah) | C1 | 22–27 | ↔ C′1 (28–30) |
| C (pasangan tengah) | C′1 | 28–30 | ↔ C1 (22–27) |
| B′ | B′3 | 31–33 | ↔ B3 |
| B′ | B′2 | 34–39 | ↔ B2 |
| B′ | B′1 | 40–45 | ↔ B1 |
| A′ | A′2 | 46–50 | ↔ A2 |
| A′ | A′1 | 51–54 | ↔ A1 |

  Ringkasan lima bagian: **A 1–9 / B 10–21 / C 22–30 / B′ 31–45 / A′ 46–54** — mengubin penuh 1–54 tanpa celah dan tanpa tumpang tindih. Tidak ada pusat tunggal berupa satu rentang ayat; yang di tengah adalah pasangan C1↔C′1 (22–27 ↔ 28–30). A1 (1–2) dan A′1 (51–54) berfungsi sebagai tanda pembuka/penutup surah.

### 1.4 Batasan pembacaan Alinejad — WAJIB DIBACA

- Artikel berbahasa Persia. PDF dibuka langsung dalam tugas ini, tetapi **ekstraksi teksnya rusak berat** (aksara Persia tampil sebagai simbol acak). Yang berhasil dipetik dengan andal: notasi struktur (A2,B1,B2,B3,C1…C′1,B′3,B′2,B′1,A′2), angka-angka rentang pada tabel hlm. 113–115, dan pasangan-pasangan sub-bagian pada bagian pembahasan (B1 10–14 ↔ B′1; B2 15–17 ↔ B′2 34–39; B3 18–21 ↔ B′3 31–33; C1 22–27 ↔ C′1 28–30; A2 ↔ A′2 46–50; A1 ↔ A′1).
- **Satu ketidakpastian yang belum terselesaikan:** satu baris pembahasan terbaca B′1 = 40–42, yang akan menyisakan ay. 43–45 tanpa tempat (sementara tabel membaca "40-45 B′1" dan "46-50 A′", serta dua baris tabel terbaca "31-42 B′" dan "43-54 A′" — kemungkinan salah baca ekstraksi). Rekonstruksi di §1.3 memakai pembacaan tabel (B′1 = 40–45, A′ = 46–54) karena mengubin penuh 1–54 tanpa celah; **pembaca Persia wajib mengonfirmasi batas B′/A′ (ay. 43–45) sebelum rentang sub-bagian dipakai untuk keputusan apa pun.**
- Silang-cek ekstraksi: kelima rentang bagian Alinejad (1–9 / 10–21 / 22–30 / 31–45 / 46–54) **cocok persis** dengan pembagian enam blok Tafsir Lab untuk QS 34 (I 1–9, II 10–14 + III 15–21 = 10–21, IV 22–30, V 31–45, VI 46–54). Kesesuaian ini dicatat hanya sebagai silang-cek ekstraksi, BUKAN sebagai saksi validasi (Tafsir Lab berlabel AI; aturan lab §9A 37).

### 1.5 Tabel perbandingan — QS 34

| Unsur | AyahGuide (prototipe) | Alinejad 2020 | Putusan |
|---|---|---|---|
| Bentuk | Cincin 5 segmen AB/C/B′A′ | Kiasmus 5 bagian, 12 sub-bagian | Bentuk sama (5 bagian) |
| A | 1–9 | 1–9 (A1 1–2 + A2 3–9) | **COCOK** |
| B | 10–14 | 10–21 (B1 10–14 + B2 15–17 + B3 18–21) | **BERBEDA** — AG = B1 saja |
| Pusat | C 15–21 (tunggal), titik balik 20–21 | Pasangan C1 22–27 ↔ C′1 28–30 (tanpa pusat tunggal) | **BERBEDA** — ayat berbeda, perlakuan pusat berbeda |
| B′ | 22–42 | 31–45 (B′3 31–33 + B′2 34–39 + B′1 40–45) | **BERBEDA** (tumpang tindih 31–42) |
| A′ | 43–54 | 46–54 (A′2 46–50 + A′1 51–54) | **BERBEDA** (tumpang tindih 46–54; AG memasukkan 43–45) |
| Titik balik | ay. 20–21 | — (tidak dinyatakan) | Tidak sebanding |

### 1.6 Kesimpulan QS 34 — BERBEDA

Skema Alinejad **tidak memvalidasi skema AyahGuide sebagaimana adanya**: bentuknya sama (cincin 5 bagian) dan A-nya identik (1–9), tetapi pusatnya berbeda total (AG 15–21 vs Alinejad 22–30) dan batas-batas dalamnya berbeda. Yang bisa divalidasi Alinejad adalah *keberadaan struktur kiasmus* QS 34, bukan skema AG persis. **Keputusan yang menunggu:** (a) revisi model QS 34 mengikuti Alinejad, atau (b) pertahankan AG sebagai varian DRAF yang berbeda (kelas keputusan yang sama dengan QS 85/73). **Yang masih menghalangi:** konfirmasi pembaca Persia atas batas B′/A′ (ay. 43–45) dan atas rentang sub-bagian secara umum.

**Koreksi catatan lab yang perlu dicatat:** klaim modelNote `saba` bahwa "tidak ada pembanding akademik independen untuk skema ini" kini **kedaluwarsa** — Alinejad 2020 adalah pembanding akademik independen (dengan skema yang berbeda). Perbaikan redaksi modelNote ini diserahkan ke putaran standar berikutnya; bukan bagian tugas ini.

---

## §2. QS 71 Nuh — model `nuh` (DRAF)

### 2.1 Skema AyahGuide sebagaimana tercatat di prototipe (verbatim)

- **Judul ID:** "Struktur cincin — Nuh (QS 71), AyahGuide: ABCD/C′B′A′ — pusat D 13–20, tanda-tanda penciptaan (DRAF)"
- **pivotIndex:** 3 (segmen D). Tanpa field mapStatus.
- **Segmen:**
  - A — 71:1–4 — "A: pengutusan ilahi — Nuh diutus memperingatkan kaumnya sebelum datang azab yang pedih"
  - B — 71:5–9 — "B: metode dakwah Nuh — menyeru malam dan siang, terang-terangan dan diam-diam"
  - C — 71:10–12 — "C: janji — ampunan, hujan lebat, harta, anak, taman, dan sungai"
  - D — 71:13–20 — **PUSAT** — "Pusat D: tanda-tanda penciptaan — tujuh langit berlapis, bulan bercahaya, matahari pelita, bumi terhampar"
  - C′ — 71:21–24 — "C′: penolakan — harta dan anak menjadi alat kerugian; berhala Wadd, Suwa', Yagus, Ya'uq, dan Nasr"
  - B′ — 71:25 — "B′: akibat — ditenggelamkan lalu dimasukkan ke dalam Api, tanpa penolong selain Allah (satu ayat)"
  - A′ — 71:26–28 — "A′: doa Nuh — kebinasaan bagi orang kafir yang tinggal di bumi, ampunan bagi orang beriman"
- **Sumber tercatat (ID, verbatim):** "AyahGuide, «Surah Nuh: Reflection & Tadabbur», ayahguide.com/posts/nuh — dibaca langsung 2026-12-01: bagian «What the Structure Is Doing» — «The surah is built in clear rings» (A 1–4 / B 5–9 / C 10–12 / D 13–20 / C′ 21–24 / B′ 25 / A′ 26–28); tadabbur anonim («This is a tadabbur — a contemplative reflection. It is not a fatwā.»), bukan otoritas ilmiah; batas-batas konvergen dengan Quran Architecture dan Corpus Coranicum/Neuwirth; bingkai klasik al-Biqa'i, Nazm al-Durar j. 20; status model DRAF."
- **Catatan modelNote yang relevan:** cincin ini MENGUBIN PENUH 1–28 tanpa celah dan tanpa tumpang tindih (terverifikasi). Batas-batas konvergen dengan Quran Architecture (5 tahap: 1–4 / 5–9 / 10–20 / 21–25 / 26–28 — batas luar identik) dan Corpus Coranicum/Neuwirth (I 1–4 / II 5–20 / III 21–28). Asimetri dicatat: B′ hanya satu ayat (25) berhadapan dengan B lima ayat (5–9); C′ empat ayat berhadapan dengan C tiga ayat. Titik balik menurut AyahGuide: ay. 21 (ʿaṣawnī) — klaim AyahGuide, bukan poros cincin (poros = D 13–20). Inkonsistensi internal kecil AyahGuide dicatat: prosa halamannya membagi 5–12 / 13–20, cincinnya membagi B 5–9 / C 10–12. Cuypers dan Farrin TIDAK mempunyai skema QS 71. Varian Heavenly Order `nuhHO` terpisah: A 1–2 / B 3–14 / C 15–16 / C′ 17–20 / B′ 21–25 / A′ 26–28, tanpa pusat.

### 2.2 Skema AyahGuide dari halaman sendiri — COCOK PERSIS dengan prototipe

Halaman `ayahguide.com/posts/nuh` dibaca 2026-12-09 (bagian "What the Structure Is Doing", dikutip dari indeks pencarian halaman yang sama; teks halaman yang ter-fetch langsung hanya memuat 36 baris pendahuluan, jadi kutipan cincin di bawah ini berasal dari versi terindeks halaman itu):

- A (1-4): Divine commission — Allah sends Nuh with a warning
- B (5-9): Nuh's methods of da'wah — night/day, public/private
- C (10-12): The promise — forgiveness, rain, wealth, children, gardens
- D (13-20): Cosmic signs — heavens, moon, sun, earth, growth from soil — **pusat**: "The centre of that structure is the passage on creation (ayahs 13-20). So the surah's structural weight rests on the signs of creation."
- C' (21-24): The refusal — wealth and children as instruments of loss, the idols
- B' (25): The consequence of the da'wah's failure — drowning and Fire
- A' (26-28): Nuh's du'a — the prophet turns from the people back to Allah

Prosa halaman yang sama membagi surah dalam empat tahap (1–4 / 5–12 / 13–20 / 21–28) dan lima bagian rinci (1–4 / 5–12 / 13–20 / 21–24 / 25–28) — konsisten dengan inkonsistensi internal kecil yang sudah dicatat modelNote (prosa 5–12 vs cincin B 5–9 / C 10–12). **Catatan prototipe = halaman AG saat ini, tanpa selisih pada cincinnya.**

### 2.3 Skema pembanding akademik — Ariansyah, Asnawi & Suharto 2025

- **Kutipan:** Ariansyah, Aqdi Rofiq Asnawi & Ahmad Suharto, "The Coherence of Surah Nuh in Perspective of Semitic Rhetorical Analysis", *Jurnal Studi Al-Qur'an* 21(1) (2025): 23–42. DOI: 10.21009/JSQ.21.1.02. Teks penuh OA terverifikasi (dibaca penuh dalam perburuan 2026-12-09).
- **Skema:** satu *passage*, 3 bagian, 7 seksi, konstruksi konsentris paralel (AB/x/A′B′).
  - Seksi 1 (1–2), 2 (3–4), 3 (5–7), 4 (8–12), **5 (13–20) = PUSAT (x)**, 6 (21–25), 7 (26–28).
  - Bagian 1 = seksi 1–3 (1–7); Bagian 2 = seksi 4–5 (8–20); Bagian 3 = seksi 6–7 (21–28).
  - Pasangan: seksi 1 ↔ 6, seksi 2–3 ↔ 7, seksi 4 ↔ 5.
  - Pusat (x) = Seksi 5 (13–20), dakwah dengan targhib istighfar.

### 2.4 Tabel perbandingan — QS 71

| Unsur | AyahGuide (prototipe = halaman AG) | Ariansyah dkk. 2025 (SRA) | Putusan |
|---|---|---|---|
| Bentuk | Cincin 7 unit ABCD/C′B′A′ | Konsentris paralel 7 seksi AB/x/A′B′ | Bentuk sama (7 unit) |
| Pusat | D 13–20 (tanda penciptaan) | Seksi 5, 13–20 (targhib istighfar) | **COCOK** (rentang identik; label isi berbeda) |
| A / A′ | A 1–4 ↔ A′ 26–28 | §1+§2 (1–4) ↔ §7 (26–28) | **COCOK** (rentang sama; SRA memecah A menjadi §1+§2) |
| B | 5–9 | §3 (5–7) + awal §4 (8–9) | **BERBEDA** — batas 9/10 (AG) vs 7/8 (SRA); ay. 8–9 berpindah |
| C | 10–12 | Ekor §4 (8–12) | **BERBEDA** — C AG adalah ujung §4 SRA |
| C′ | 21–24 | §6 (21–25) tanpa ay. 25 | **BERBEDA** — batas 24/25 (AG) vs SRA menggabungkan 21–25 |
| B′ | 25 (satu ayat) | ay. 25 di dalam §6 | **BERBEDA** — AG mengisolasi ay. 25 sebagai unit sendiri |
| Logika pasangan | Cermin sederhana A↔A′, B↔B′, C↔C′ | Paralel: §1↔§6, §2–3↔§7, §4↔§5 | **BERBEDA** — logika pasangan tidak sama |
| Titik balik | ay. 21 (ʿaṣawnī, klaim AG) | — (tidak dinyatakan) | Tidak sebanding |

### 2.5 Kesimpulan QS 71 — COCOK SEBAGIAN (siap diputuskan)

Klaim yang paling menanggung beban — **pusat 13–20 — identik persis** antara AyahGuide dan artikel SRA; bentuk cincin 7 unit sama; batas luar (1–4 dan 26–28) sama. Yang berbeda hanya dua batas dalam (9/10 vs 7/8; 24/25 vs 21–25) dan logika pasangannya. **Tidak ada lagi yang menghalangi keputusan kecuali penilaian lab sendiri:** apakah dua selisih batas itu menghalangi validasi skema AG, atau apakah artikel SRA (peer-review, dibaca penuh — memenuhi ambang P-01/§9A 39 sebagai sumber) cukup menguatkan skema AG dengan pusat yang sama. Catatan: untuk model cermin HO Nuh (`nuhHO`, tanpa pusat), SRA tidak membandingkannya — SRA adalah konsentris *dengan pusat* (seksi 5); bila cermin HO tanpa pusat, skemanya berbeda.

---

## §3. QS 68 Al-Qalam — model `qalamAyahGuide` (DRAF, varian)

### 3.1 Skema AyahGuide sebagaimana tercatat di prototipe (verbatim)

- **Judul ID:** "Struktur cermin — Al-Qalam (QS 68), varian AyahGuide — ABC/C′B′A′ simetris 1:1, pusat pasangan C/C′ 17–33 ↔ 34–41 (DRAF — varian bersaing dengan SRA)"
- **pivotPair:** [2, 3] (segmen C dan C′). Tanpa field mapStatus.
- **Segmen:**
  - A — 68:1–7 — "A: sumpah pena — Nabi bukan orang gila, berakhlak agung"
  - B — 68:8–16 — "B: jangan taati pendusta — potret watak pendusta sampai ancaman cap pada belalai (16)"
  - C — 68:17–33 — **Pusat C** — "Pusat C: kisah pemilik kebun — sumpah memetik pagi hari, kebun hangus, titik balik 26–27 (maḥrūmūn)"
  - C′ — 68:34–41 — **Pusat C′** — "Pusat C′: surga orang bertakwa (34) & tantangan hujah — kitab, janji, penjamin, sekutu"
  - B′ — 68:42–47 — "B′: hari betis disingkapkan — diseru sujud tetapi tidak mampu; istidraj, tangguh & pertanyaan upah/gaib"
  - A′ — 68:48–52 — "A′: bersabar seperti Yunus & segel — peringatan bagi seluruh alam"
- **Sumber tercatat (ID, verbatim):** "AyahGuide, «Surah Al-Qalam: Reflection & Tadabbur», ayahguide.com — dibaca langsung dalam studi pembanding lab (2026-11-30): cincin simetris 1:1 ABC/C′B′A′ mengubin penuh 1–52 — A 1–7 / B 8–16 / C 17–33 (kisah kebun, pusat) / C′ 34–41 / B′ 42–47 / A′ 48–52, pusat pasangan C/C′, titik balik 26–27 (maḥrūmūn); sumber tadabbur kontemplatif, bukan analisis retorika peer-review; masuk sebagai varian DRAF bersaing di samping model utama SRA — keputusan pengguna 2026-12-01."
- **Catatan modelNote yang relevan (sudah mencatat sengketa ini sebelum perburuan):** kedua skema SEPAKAT bahwa kisah kebun adalah pusat surah, tetapi tepinya berbeda — **SENGKETA TEPI: pusat SRA 16–32 berbanding C AyahGuide 17–33**; kedua tepi bergeser satu ayat (ay. 16 menutup B di sini, membuka pusat pada SRA; ay. 33 masih di dalam pusat di sini, membuka passage 3 pada SRA). **Ayat 34 disengketakan TIGA ARAH:** SRA menempatkannya di dalam B′ (P6, 33–39); AyahGuide menjadikannya pembuka C′ (34–41); Heavenly Order/Gold Mine menjadikannya pusat E itu sendiri (jannāt an-naʿīm bagi orang bertakwa). Perbedaan pemotongan lain: B′ AyahGuide satu segmen (42–47) dan A′-nya mulai di 48, sedangkan pada SRA ayat 46–47 sudah masuk A′ (P8) dan B′-nya dua part (P6–P7). Kedua skema TIDAK digabung menjadi hibrida; varian ini tidak mengubah status model utama SRA (tetap DRAF).

### 3.2 Skema AyahGuide dari halaman sendiri — COCOK PERSIS dengan prototipe

Halaman `ayahguide.com/surahs/al-qalam` dibaca langsung 2026-12-09 ("What the Structure Is Doing"):

- A (1-7): Defence of the Prophet — you are not mad, you are of supreme character
- B (8-16): Portrait of the opponent — nine qualities of moral degradation
- C (17-33): The garden parable — the consequences of excluding the poor
- C' (34-41): The theological argument — the consequences of excluding God
- B' (42-47): Portrait of the disbelievers on the Day of Judgment — humiliated, unable to prostrate
- A' (48-52): The Prophet again — be patient, the Yunus warning, and the accusation returned
- Pusat: "The centre of the ring — the garden parable and the theological argument — forms the surah's gravitational core." Titik balik: "The turning point of the surah falls at ayahs 26-27, the moment the garden owners see their destroyed garden and say: 'We are the deprived.'"

Arsitektur empat bagian halaman yang sama (1–16 / 17–33 / 34–41 / 42–52) konsisten dengan cincinnya. **Catatan prototipe = halaman AG saat ini, tanpa selisih.**

### 3.3 Skema pembanding akademik — Zubaidi, Fattah & Asnawi 2023

- **Kutipan:** Sujiat Zubaidi, Dini Amalia Fattah & Aqdi Rofiq Asnawi, "Munasabah Ayat dalam Surah Al-Qalam Perspektif Semitic Rhetorical Analysis (SRA)", *Al-Burhan: Jurnal Kajian Ilmu dan Pengembangan Budaya Al-Qur'an* 23(2) (September 2023): 370–385. DOI: 10.53828/8zax3c53. Teks penuh OA terverifikasi (dibaca penuh dalam perburuan 2026-12-09).
- **Skema:** satu *sequence*, 3 *passage*, 8 *part*, konstruksi konsentris cermin (AB/x/B′A′).
  - Passage 1 (1–15) = Part 1 (1–7) + Part 2 (8–15); Passage 2 (16–32) = Part 3–4–5; Passage 3 (33–52) = Part 6–7 (33–45) + Part 8 (46–52).
  - Pasangan: Part 1 ↔ Part 8; Part 2 ↔ Part 6–7.
  - **Pusat = Part 3–5 (ay. 16–32), kisah para pemilik kebun.** (Satu baris kesimpulan menulis "16–22" — kemungkinan salah ketik; diagram dan pembahasan konsisten 16–32.)

### 3.4 Tabel perbandingan — QS 68

| Unsur | AyahGuide (prototipe = halaman AG) | Zubaidi dkk. 2023 (SRA) | Putusan |
|---|---|---|---|
| Bentuk | Cermin 6 unit ABC/C′B′A′ | Konsentris cermin 8 part AB/x/B′A′ | Bentuk mirip (cermin), jumlah unit berbeda |
| A | 1–7 | Part 1, 1–7 | **COCOK** |
| B | 8–16 | Part 2, 8–15 | **BERBEDA** — ay. 16 berpindah |
| Pusat | Pasangan C/C′ 17–33 ↔ 34–41; titik balik 26–27 | Part 3–5, 16–32 | **BERBEDA** — tepi bergeser 1 ayat di tiap sisi (16, 33); AG memakai pusat ganda |
| C′ | 34–41 | Part 6–7, 33–45 | **BERBEDA** (ay. 33, 42–45) |
| B′ | 42–47 (satu segmen) | Part 6–7 (33–45) + awal Part 8 | **BERBEDA** — pasangan berbeda |
| A′ | 48–52 | Part 8, 46–52 | **BERBEDA** — ay. 46–47 berpindah |
| Logika pasangan | A↔A′, B↔B′, C↔C′ | P1↔P8, P2↔P6–7 | **BERBEDA** — B dipasangkan dengan unit yang berbeda |
| Isi pusat | Kisah kebun (17–33) + argumen teologis (34–41) | Kisah kebun (16–32) | **COCOK** pada isi (kebun sebagai pusat) |

### 3.5 Kesimpulan QS 68 — BERBEDA (varian tetap bersaing)

Skema SRA dan skema AG **sepakat pada A (1–7) dan pada kisah kebun sebagai pusat**, tetapi berbeda pada hampir semua batas dan pada logika pasangan. Artikel SRA **tidak memvalidasi varian AyahGuide** sebagai skema yang sama; sebaliknya, perbandingan ini mengonfirmasi sengketa tepi yang sudah dicatat modelNote (16–32 vs 17–33; ay. 34 tiga arah). **Tidak ada yang menghalangi keputusan kecuali keputusan itu sendiri:** varian AG tetap DRAF bersaing di samping model utama SRA — statusnya sekarang sudah tepat. Catatan penting dari perburuan: artikel SRA ini hampir pasti merupakan sumber model UTAMA Qalam (`qalam`, SRA) yang sudah TERVALIDASI atribusi — jadi ia bukan sumber baru untuk varian AG.

---

## §4. Temuan lintas surah

1. **Prototipe vs halaman AG saat ini: COCOK PERSIS untuk QS 71 dan QS 68** (cincin, pusat, titik balik — tanpa selisih). Untuk QS 34 halaman cincinnya tidak ditemukan ulang dalam tugas ini; catatan prototipe (pembacaan 2026-12-01) tetap menjadi satu-satunya rekaman.
2. **Pusat adalah klaim yang paling sering cocok:** QS 71 pusat identik (13–20); QS 68 isi pusat sama (kebun), tepi bergeser 1 ayat; QS 34 pusat berbeda total (15–21 vs 22–30).
3. **Asimetri AG yang tercatat di prototipe terkonfirmasi sebagai ciri skema AG, bukan kesalahan catat:** QS 34 B′ 21 ayat vs B 5 ayat; QS 71 B′ 1 ayat vs B 5 ayat. Alinejad dan SRA tidak menunjukkan asimetri sebesar itu pada pasangan yang sama.
4. **Koreksi catatan lab:** klaim modelNote `saba` bahwa "tidak ada pembanding akademik independen" kini kedaluwarsa (Alinejad 2020 ada, dengan skema berbeda). Perbaikan redaksi diserahkan ke putaran standar berikutnya.
5. **Yang TIDAK berubah:** ketiga model AG tetap DRAF; tidak ada status yang diusulkan berubah dalam dokumen ini — dokumen ini hanya bahan keputusan.

## §5. Yang masih menghalangi keputusan (ringkas)

| Surah | Putusan | Yang masih menghalangi |
|---|---|---|
| QS 34 Saba' | BERBEDA | Konfirmasi pembaca Persia atas rentang sub-bagian Alinejad (khususnya batas B′/A′, ay. 43–45); keputusan lab: revisi mengikuti Alinejad atau pertahankan AG sebagai varian DRAF |
| QS 71 Nuh | COCOK SEBAGIAN | Hanya penilaian lab: apakah 2 selisih batas (9/10 vs 7/8; 24/25) menghalangi validasi, mengingat pusat 13–20 identik dan artikel SRA memenuhi ambang P-01 |
| QS 68 Qalam (varian AG) | BERBEDA | Tidak ada — status varian DRAF bersaing sudah tepat; keputusan yang tersisa hanyalah apakah lab menerima sengketa tepi ini sebagai final |

## Daftar sumber

- Prototipe geometri Al-Qur'an, `RING_MODELS` (kunci `saba`, `nuh`, `qalamAyahGuide`) — ekstraksi inspeksi 3949bf3d, 2026-12-09.
- AyahGuide, "Surah Nuh: Reflection & Tadabbur", https://www.ayahguide.com/posts/nuh (dibaca 2026-12-09).
- AyahGuide, "Surah Al-Qalam: Reflection & Tadabbur", https://www.ayahguide.com/surahs/al-qalam (dibaca langsung 2026-12-09).
- AyahGuide, "Dawud's Iron: Work as Worship in the Quran (34:11)", https://www.ayahguide.com/posts/dawud-iron-work-worship-quran (ditemukan dalam pencarian; bukan halaman cincin).
- Alinejad Omran 2020, DOI 10.22034/isqs.2020.5518 — PDF dibaca langsung 2026-12-09 (ekstraksi rusak; rekonstruksi tabel §1.3–1.4).
- Ariansyah, Asnawi & Suharto 2025, DOI 10.21009/JSQ.21.1.02 — teks penuh dibaca penuh dalam perburuan 2026-12-09.
- Zubaidi, Fattah & Asnawi 2023, DOI 10.53828/8zax3c53 — teks penuh dibaca penuh dalam perburuan 2026-12-09.
- Laporan perburuan: `hidden_files/perburuan-sumber-primer-50-draf-2026-12-09.md`.
- Tafsir Lab, "Sūrat Sabaʾ Commentary", https://www.tafsirlab.com/en/sura/34 — hanya silang-cek ekstraksi §1.4, bukan saksi validasi.
