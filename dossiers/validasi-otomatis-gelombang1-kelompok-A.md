# Validasi Otomatis Gelombang 1 — Kelompok A (Riset + Usulan Putusan)

**Tanggal:** 2026-12-01 (PST) · **Tim:** Kelompok A · **Sifat:** RISET SAJA — tidak ada status diubah, tidak ada edit prototipe, tanpa push GitHub, tanpa email, tanpa Agent37.
**Standar:** `standar-korpus.md` §9A (s.d. butir 84). **Ambangan yang dipakai:** §9A butir 39 (P-01 — satu artikel SRA peer-review yang dibaca penuh cukup untuk TERVALIDASI atribusi; ambang lab adalah "atribusi terverifikasi dari primer yang dibaca langsung, bukan prestise jurnal"); preseden §9A butir 70 (QS 51 SRA), 81 (`alaqCuypers`), 82 (QS 92) — atribusi naik ke TERVALIDASI, skema tetap DRAF. **Pola penerapan yang diusulkan:** `mapStatus: "validated"` (atribusi) + sitasi + modelNote + tombol/MODEL_NAMES, mengikuti persis pola §9A 81/82; segmen/`pivotIndex`/Arab tidak berubah.
**Disiplin yang dijaga:** 3 model diperselisihkan (Mulk, Al-'Alaq, Az-Zalzalah) tidak disentuh sebagai sengketa — untuk QS 96 hanya atribusi varian yang diusulkan, persis seperti §9A 81 terhadap varian saudaranya; putusan "tetap DRAF/DISPUTED" P-03–P-21, 79–84 tidak dibalikkan; tidak ada kutipan istinbat muhaqqiq Shurbaji sebagai Suyuti; tidak ada AlQuranCloud/quran-uthmani atau tatweel Quran.com; Arab yang dikutip berasal dari Tanzil.

## Metode verifikasi live

Salinan prototipe live di workspace (`~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`, hero **117 model**) dibaca langsung dengan ekstraksi Python per blok model: `refs` (rentang segmen), `pivotIndex`, `mapStatus`, judul/sumber/tombol. Tidak ada `node --check` yang dijalankan sesi ini (hanya pembacaan); tidak ada salinan yang diubah. Setiap kunci model di bawah diverifikasi dari dossier, BUKAN ditebak.

## Ringkasan putusan (6 model)

| # | Kunci | Surah | Rekomendasi | Alasan satu baris |
|---|---|---|---|---|
| 1 | `takwir` | QS 81 | **NAIKKAN ATRIBUSI** | AnIsl 37 dibaca (bagian QS 81 terverifikasi); 3 segmen + pusat 15–18 cocok persis dengan live; preseden QS 92 (§9A 82). |
| 2 | `alaqAsnawi` | QS 96 | **NAIKKAN ATRIBUSI** | QURANICA 2021 peer-review dibaca penuh (2.050 baris + PDF); 4 segmen paralel cocok persis; skema tetap DRAF, QS 96 tetap diperselisihkan tanpa model utama (cf. §9A 81). |
| 3 | `maryamAbdelHaleem` | QS 19 | **NAIKKAN ATRIBUSI** | JQS 22.2 (naskah SOAS) dibaca penuh; 16 seksi cocok persis 16/16 termasuk S15 = 88–96; bukan cincin, tanpa pusat. |
| 4 | `haqqah` | QS 69 | **TAHAN DRAF** | Rentang tingkat-atas cocok (§9A 68), tetapi model kasar bukan kutipan skema rinci; atribusi sumber yang sama sudah dibawa `haqqahCuypers` (mapStatus validated). |
| 5 | `muddaththir` | QS 74 | **TAHAN DRAF** | Sama seperti butir 4; ditambah urutan tidak koheren — model rinci `muddaththirCuypers` sendiri masih tanpa mapStatus di live. |
| 6 | `maryamCZ` | QS 19 | **TAHAN DRAF** | Buku 2024 hanya terbaca pratinjaunya (intro/outline/kesimpulan); bab analisis belum dibaca. Bab 4 Zahniser (ILL butir 6) adalah skema lain (cincin 19:1–33) dan tidak dapat memverifikasi model ini. |

Tidak ada satu pun **NAIKKAN PENUH** (skema naik) yang diusulkan gelombang ini.

---

## 1. `takwir` — QS 81 At-Takwir — NAIKKAN ATRIBUSI

**Sumber primer:** Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », *Annales islamologiques* 37 (2003), hlm. 91–136, IFAO — teks penuh di `https://www.ifao.egnet.net/anisl/037/05` (situs penerbit, gratis). Tanpa DOI.

**Apa yang diverifikasi dari primer vs model live:**
- Dossier masuk (`hidden_files/juz-amma-seksi-1-cuypers.md` §1–§2) menyatakan PDF IFAO dibaca penuh; Tim B memverifikasi ulang bagian QS 81 dari teks IFAO yang sama (4336 baris; bagian QS 81 dibaca 0–433) — dua kesatuan 1–14 / 15–29, tiga bagian 1–14 / 15–18 / 19–29, rangkaian sumpah 15–18 sebagai pusat retoris (`hidden_files/validasi-lanjutan-tim-B-sumber.md` Butir 7; `hidden_files/validasi-lanjutan-2026-12-01.md` Butir 7; dicatat §9A butir 72: "QS 81/85 tingkat-atas sudah cocok dengan klaim live").
- Live `takwir`: `refs` 81:1–14 / 81:15–18 / 81:19–29, `pivotIndex: 1` (pusat = segmen 15–18), tanpa `mapStatus` (lencana DRAF), tombol "At-Takwir (81) — berpusat, sumpah 15–18 (DRAF)". **Cocok persis** dengan primer, termasuk pusat bersarang yang dicatat modelNote (ay. 9 pusat sub-bagian 7–10; ay. 23 pusat morceau 19–25; ay. 26) sesuai tabel dossier.
- Bentuk bukti ini sama persis dengan preseden QS 92 (§9A 82): yang dibaca penuh adalah **bagian per-surah** dari artikel IFAO (§1 QS 92), bukan seluruh artikel — dan itu sudah cukup untuk atribusi.

**Caveat yang dicatat (bukan penghalang):** (a) Foreword *A Qur'anic Apocalypse* (2018) menyatakan edisi Inggris memuat revisi atas sebagian usulan Prancis — revisi itu belum terverifikasi untuk QS 81; modelNote live sudah mencatatnya; (b) Cuypers sendiri menyebut titik awal QS 81 "entirely arbitrary" (inventaris prototipe (c)) — catatan itu menyangkut titik awal pembagian, bukan pusat sumpah 15–18; (c) teks sumber live sudah menulis "Skema TERVALIDASI sebagai atribusi Cuypers" di modelNote sementara lencana masih DRAF — usulan ini menyelaraskan lencana dengan teks, seperti pola §9A 81/82.

**Rekomendasi: NAIKKAN ATRIBUSI (skema tetap DRAF).**

**Usulan putusan §9A [85]:** **Kenaikan ATRIBUSI `takwir` (QS 81) → TERVALIDASI, skema tetap DRAF — DIAJUKAN.** Cuypers, AnIsl 37 (2003), hlm. 91–136, dibaca dari situs penerbit IFAO (bagian QS 81 terverifikasi: dua kesatuan 1–14/15–29, tiga bagian 1–14/15–18/19–29, sumpah 15–18 pusat retoris); live `takwir` cocok persis (A 1–14 / x 15–18 / A′ 19–29, `pivotIndex: 1`), cerminkan preseden QS 92 (§9A 82) dan QS 85. Penerapan mengikuti pola §9A 81/82: `mapStatus: "validated"` (atribusi) + sitasi AnIsl 37 hlm. 91–136 + modelNote/tombol/MODEL_NAMES; segmen/`pivotIndex`/Arab tidak berubah; skema tetap DRAF; caveat revisi buku 2018 dan catatan "entirely arbitrary" atas titik awal tetap dicatat di modelNote.

---

## 2. `alaqAsnawi` — QS 96 Al-'Alaq — NAIKKAN ATRIBUSI

**Sumber primer:** Aqdi Rofiq Asnawi, "Re-analyzing the Structure of Surah al-'Alaq Using SRA: A Critical Study on Cuypers' Methodology", *QURANICA* 13/1 (2021), hlm. 165–194, DOI 10.22452/quranica.vol13no1.7. Jurnal *peer-reviewed* (University of Malaya); artikel berbahasa Arab; PDF OJS `adab.um.edu.my/index.php/quranica/article/download/30895/13254`.

**Apa yang diverifikasi dari primer vs model live:**
- Dibaca penuh: PDF OJS 30 hlm., 2.050 baris via `browser.open` + unduhan PDF (1.781.948 byte) + ekstraksi `pdftotext -layout` 908 baris (`hidden_files/validasi-menyeluruh-riset-qs96.md` §2). Bukan abstrak, bukan pratinjau.
- Isi terverifikasi: seluruh surah SATU passage (*maqṭa'*) dengan struktur **paralel dua bagian — Bagian 1 = 1–8, Bagian 2 = 9–19 — BUKAN cincin, TIDAK ADA pusat surah**; Bagian 1: Seksi 1 = 1–5 (paralel ABC/A′B′C′), Seksi 2 = 6–8 (konsentris A/x/A′, ay. 7 poros lokal); Bagian 2: Seksi 1 = 9–14 (paralel), Seksi 2 = 15–19 (A 15–16 / B 17–18 pusat lokal / A′ 19); kritik terhadap Cuypers (Bagian 3 tidak merinci sendi/cabang; ay. 14 sebagai seksi poros satu ayat tidak seimbang; tripartisi sudah ada pada Bell) + penolakan bacaan *iqra'*-sebagai-doa.
- Live `alaqAsnawi`: `refs` 96:1–5 / 96:6–8 / 96:9–14 / 96:15–19, `pivotIndex: -1`, tanpa `mapStatus` (lencana DRAF), tombol "Al-'Alaq (96) — varian Asnawi 2021, dua bagian paralel 1–8 / 9–19, BUKAN cincin (DRAF)". **Cocok persis** dengan primer; poros lokal ay. 7 dan 17–18 dicatat di `note`, bukan sebagai poros surah.
- ModelNote live sendiri sudah mengantisipasi putusan ini: "bila keputusan ambang SRA … menyatakan artikel SRA peer-reviewed yang dibaca penuh cukup untuk TERVALIDASI atribusi, varian ini dapat naik ke `mapStatus: "validated"` (atribusi) tanpa mengubah isi."

**Caveat yang dicatat (bukan penghalang, tetapi wajib tampil di putusan):** QURANICA diterbitkan University of Malaya (Malaysia), bukan jurnal Indonesia — sedangkan keempat penerapan P-01 sejauh ini memakai jurnal Indonesia (Mutawatir, Reflektika, Al-Burhan, Al-Mu'ashirah). Yang membuat kenaikan ini tetap sah adalah ambang umumnya (§9A 39: "ambang lab adalah atribusi terverifikasi dari primer yang dibaca langsung, bukan prestise jurnal", dengan preseden artikel tunggal Qureshi 2017 JIQSA dan Robinson 2000 JQS — keduanya juga bukan jurnal Indonesia) dan fakta penulisnya sarjana SRA Indonesia. Bila pengguna membaca P-01 secara sempit (jurnal Indonesia saja), cabang cadangannya adalah TAHAN — putusan di bawah menuliskan fakta kewarganegaraan jurnal ini secara eksplisit agar persetujuan diberikan dengan mata terbuka.

**Batas yang TIDAK dilanggar:** QS 96 tetap diperselisihkan — tidak ada model utama, skema tetap DRAF, dissent Zellentin 2021 ("does not ultimately convince") + kritik Asnawi terhadap Cuypers tetap dicatat di modelNote. Ini persis pola §9A 81 (`alaqCuypers` naik atribusi sementara `alaq` utama tetap "DRAF, DISENGKETAKAN"); bukan pembalikan P-02 (§9A 40).

**Rekomendasi: NAIKKAN ATRIBUSI (skema tetap DRAF).**

**Usulan putusan §9A [86]:** **Kenaikan ATRIBUSI `alaqAsnawi` (QS 96) → TERVALIDASI, skema tetap DRAF — DIAJUKAN.** Asnawi 2021, *QURANICA* 13/1, hlm. 165–194, DOI 10.22452/quranica.vol13no1.7, dibaca penuh (PDF OJS 30 hlm., 2.050 baris + ekstraksi pdftotext); live `alaqAsnawi` cocok persis (dua bagian paralel 1–8/9–19, 4 segmen 1–5/6–8/9–14/15–19, `pivotIndex: -1`, BUKAN cincin, tanpa pusat; poros lokal ay. 7 dan 17–18 hanya di catatan). Jurnalnya *peer-reviewed* University of Malaya (Malaysia) — bukan jurnal Indonesia — sehingga kenaikan ini bersandar pada ambang umum §9A 39 (atribusi dari primer yang dibaca langsung, bukan prestise jurnal; preseden Qureshi 2017, Robinson 2000), bukan pada pembacaan sempit P-01. Penerapan mengikuti pola §9A 81: `mapStatus: "validated"` (atribusi) + sitasi + DOI + modelNote/tombol/MODEL_NAMES; segmen/`pivotIndex`/Arab tidak berubah; skema tetap DRAF; QS 96 tetap diperselisihkan tanpa model utama; dissent Zellentin tetap dicatat.

---

## 3. `maryamAbdelHaleem` — QS 19 Maryam — NAIKKAN ATRIBUSI

**Sumber primer:** M. A. S. Abdel Haleem, "Sūrat Maryam (Q. 19): Comforting Muḥammad", *Journal of Qur'anic Studies* 22.2 (2020), hlm. 60–85 (VoR), DOI 10.3366/jqs.2020.0425. Yang dibaca: **naskah diterima (accepted manuscript)** dari Repositori SOAS (green OA, `soas-repository.worktribe.com`), 1.736 baris ekstraksi, dibaca seluruhnya (judul, pendahuluan, 16 seksi, kesimpulan, 45 catatan kaki, bibliografi); VoR berbayar EUP tidak dibaca.

**Apa yang diverifikasi dari primer vs model live:**
- Tesis terverifikasi: tujuan surah memberi penghiburan dan peneguhan kepada Nabi Muḥammad; tema inti *raḥma* Allah kepada para nabi; konsep kunci *radd* (ay. 2, 64, 97–98). **Skema: 16 seksi dalam 2 bagian — Bagian 1: ay. 1–65 (seksi 1–10); Bagian 2: ay. 66–98 (seksi 11–16) — BUKAN cincin, TIDAK ADA pusat** (`hidden_files/abdel-haleem-2020-qs19.md` §0–§3). Hubungan: MENDUKUNG jeda Neuwirth 65|66; BERBEDA dari Gökkir (tidak membelah 58|59 — ay. 58–63 satu seksi); NETRAL terhadap cincin HO dan sub-cincin Zakaria; TIDAK SELARAS dengan C&Z 2024 (jeda 63|64 dan 74|75).
- Live `maryamAbdelHaleem`: 16 `refs` — 19:1–15 / 16–29 / 30–36 / 37–40 / 41–50 / 51–53 / 54–55 / 56–57 / 58–63 / 64–65 / 66–72 / 73–76 / 77–80 / 81–87 / **88–96** / 97–98 — `pivotIndex: -1`, tanpa `mapStatus` (lencana DRAF), tombol "Maryam (19) — varian Abdel Haleem 2020, 16 seksi 2 bagian, bukan cincin (DRAF)". **Cocok 16/16** dengan tabel §3 dossier, termasuk S15 = 88–96 (lihat caveat di bawah).
- Dossier sendiri sudah menilai "Status atribusi artikel ini: TERVALIDASI (dibaca langsung)" dan payload masuknya menulis "atribusi TERVALIDASI, skema DRAF" di sumber/modelNote — tetapi §9A butir 31 hanya memutuskan masuk sebagai "model varian DRAF baru" tanpa `mapStatus`; lencana vs teks kini tidak selaras. Usulan ini menyelaraskannya, mengikuti pola §9A 81/82.

**Caveat yang dicatat (bukan penghalang):** (a) **Diskrepansi internal naskah S15 dicatat apa adanya:** daftar isi seksi menulis "89–96", tetapi judul seksi ("Section 15: Attributing Offspring to God (Q. 19:88–96)") dan pembahasannya (dimulai ay. 88) adalah 88–96 — live memakai 88–96 dan modelNote mencatat diskrepansinya; (b) paginasi naskah ≠ VoR — hanya satu penanda halaman selamat dalam ekstraksi (Seksi 2 mulai naskah hlm. 8); jangan klaim nomor VoR untuk bagian mana pun; (c) Table 1 yang dirujuk penulis tidak muncul dalam ekstraksi dan tidak direkonstruksi. Caveat provenans ini sekelas dengan caveat ResearchGate pada §9A 81 (pengunggah tak terverifikasi) yang tidak menghalangi kenaikan atribusi.

**Rekomendasi: NAIKKAN ATRIBUSI (skema tetap DRAF).**

**Usulan putusan §9A [87]:** **Kenaikan ATRIBUSI `maryamAbdelHaleem` (QS 19) → TERVALIDASI, skema tetap DRAF — DIAJUKAN.** Abdel Haleem 2020, *JQS* 22.2, hlm. 60–85, DOI 10.3366/jqs.2020.0425, dibaca penuh dari naskah diterima Repositori SOAS (green OA, 1.736 baris; VoR berbayar tidak dibaca); live cocok 16/16 seksi dalam 2 bagian 1–65/66–98, BUKAN cincin, tanpa pusat (`pivotIndex: -1`), termasuk S15 = 88–96 dengan diskrepansi "89–96" (daftar isi) vs "88–96" (judul + pembahasan) yang tetap dicatat di modelNote. Penerapan mengikuti pola §9A 81/82: `mapStatus: "validated"` (atribusi) + sitasi + DOI + modelNote/tombol/MODEL_NAMES; segmen/`pivotIndex`/Arab tidak berubah; skema tetap DRAF; caveat paginasi naskah ≠ VoR dan Table 1 yang tidak muncul dalam ekstraksi tetap dicatat.

---

## 4. `haqqah` — QS 69 Al-Haqqah (model kasar, 4 segmen) — TAHAN DRAF

**Sumber primer:** Michel Cuypers, « Guide pratique pour l'analyse rhétorique du Coran. L'exemple de la sourate LXIX, "L'Inévitable" », *MIDÉO* 39 (2024), hlm. 81–148 (rentang terverifikasi dari newsletter resmi IDEO); teks penuh dibaca dari HTML OpenEdition (`journals.openedition.org/mideo/9262`, §1–§201; sitasi § pengganti sah nomor halaman cetak per §9A butir 14).

**Apa yang diverifikasi dari primer vs model live:**
- Sintesis akhir artikel (hlm. internal 50; §179–§184): séquence 1–52 = dua passages — Passage 1 judul 1–3 + Passage 2 badan ABA′ 4–12 / 13–37 / 38–52, tiap bagian sendiri ABA′.
- Live `haqqah`: `refs` 69:1–3 / 69:4–12 / 69:13–37 / 69:38–52, `pivotIndex: 2` (pusat 13–37), tanpa `mapStatus` (lencana DRAF). **Cocok persis pada tingkat-atas** — sudah diverifikasi Tim A dan dicatat §9A butir 68 ("DIVERIFIKASI COCOK, tanpa perubahan"), termasuk nuansa bahwa 1–3 adalah passage judul tersendiri, bukan Bagian 1 ABA′.
- Model rinci dari sumber yang sama sudah ada: `haqqahCuypers` (10 segmen: 1–3 / 4–7 / 8 / 9–12 / 13–18 / 19–32 / 33–37 / 38–43 / 44–47 / 48–52) dengan `mapStatus: "validated"` dan tombol "(TERVALIDASI)".

**Alasan TAHAN (eksplisit):** (a) kecocokan tingkat-atas memverifikasi rentang dan pusat, tetapi model kasar ini **bukan kutipan skema rinci** — ia meratakan struktur 2-passage beserta subdivisi ABA′ tiap bagian menjadi 4 segmen, dan skema rinci itu sudah dikutip tersendiri sebagai `haqqahCuypers`; (b) **atribusi untuk sumber yang sama sudah dibawa oleh model rinci** — menambah lencana TERVALIDASI kedua pada rendering kasar tidak menambah informasi atribusi apa pun, dan berisiko dibaca pengguna sebagai pengesahan rendering 4-segmen sebagai skema lengkap Cuypers; (c) modelNote live sudah menulis "Skema TERVALIDASI sebagai atribusi Cuypers" — kesenjangan yang tersisa hanyalah lencana, dan pola lab yang koheren adalah satu atribusi per sumber-skim, dibawa model yang mengutip skema itu paling lengkap. Bila pengguna kelak menginginkan lencana per model tanpa kecuali, itu putusan pola tersendiri, bukan putusan gelombang ini.

**Rekomendasi: TAHAN DRAF (tidak ada perubahan).**

**Usulan putusan §9A [88]:** **`haqqah` (QS 69, model kasar 4 segmen) TETAP DRAF — DIAJUKAN.** Rentang tingkat-atas 1–3/4–12/13–37/38–52 dan pusat 13–37 terverifikasi COCOK dengan sintesis akhir Cuypers, MIDÉO 39 (2024) (§9A 68), tetapi model kasar ini bukan kutipan skema rinci — skema rinci itu sudah dikutip tersendiri sebagai `haqqahCuypers` (10 segmen, atribusi TERVALIDASI) — dan atribusi sumber yang sama sudah dibawa model rinci tersebut; lencana TERVALIDASI kedua pada rendering kasar tidak menambah informasi atribusi dan berisiko dibaca sebagai pengesahan rendering kasar sebagai skema lengkap. Tidak ada perubahan: segmen, `pivotIndex: 2`, lencana DRAF, dan modelNote tidak disentuh; skema tetap DRAF.

---

## 5. `muddaththir` — QS 74 Al-Muddaththir (model kasar, 3 segmen) — TAHAN DRAF

**Sumber primer:** Michel Cuypers, Inès Jedidi, Sami Larbes & Yaniss Warrach, « Analyse rhétorique de la sourate 74, al-Muddaththir », *Studia rhetorica* 37 (12.12.2014), 16 hlm. (penomoran internal), PDF resmi situs Retorica Biblica e Semitica — dibaca penuh.

**Apa yang diverifikasi dari primer vs model live:**
- Pernyataan artikel hlm. 3: "trois parties disposées selon une forme concentrique AXA′, le centre X correspondant au verset 31. La 1re partie (1-30)… La 3e partie… La 2e partie est constituée du seul verset 31" — plus sub-struktur konsentris tiap bagian dan tiga pengikat antarbagian (akar N-DH-R, Saqar, *kallā*).
- Live `muddaththir`: `refs` 74:1–30 / 74:31 / 74:32–56, `pivotIndex: 1` (pusat ay. 31), tanpa `mapStatus` (lencana DRAF). **Cocok persis pada tingkat-atas** — sudah diverifikasi Tim A dan dicatat §9A butir 68.
- Model rinci dari sumber yang sama sudah ada: `muddaththirCuypers` (12 segmen) — tetapi **model rinci itu sendiri masih tanpa `mapStatus` di live** meski teks sumbernya menulis "atribusi TERVALIDASI, skema DRAF" (§9A 38 menyebutnya "tombol '(DRAF)' atribusi TERVALIDASI").

**Alasan TAHAN (eksplisit):** sama seperti butir 4 — model kasar bukan kutipan skema rinci (sub-struktur konsentris tiap bagian tidak dikutip) dan atribusi sumber yang sama sudah diklaim model rinci — **ditambah alasan urutan:** menaikkan lencana model kasar mendahului model rinci yang lencananya sendiri belum diseragamkan adalah tidak koheren; yang harus dibereskan dulu (putusan terpisah, di luar gelombang ini) adalah lencana `muddaththirCuypers`, bukan menambah lencana kedua pada rendering kasar. Bila pengguna kelak memutuskan pola satu-lencana-per-sumber, `muddaththirCuypers` yang naik dulu.

**Rekomendasi: TAHAN DRAF (tidak ada perubahan).**

**Usulan putusan §9A [89]:** **`muddaththir` (QS 74, model kasar 3 segmen) TETAP DRAF — DIAJUKAN.** Rentang tingkat-atas AXA′ 1–30/31/32–56 dan pusat ay. 31 terverifikasi COCOK dengan Cuypers dkk., StRBS 37 (2014), hlm. 3 (§9A 68), tetapi model kasar ini bukan kutipan skema rinci — skema rinci itu sudah dikutip tersendiri sebagai `muddaththirCuypers` (12 segmen) — dan menaikkan lencana model kasar mendahului model rinci yang lencananya sendiri masih tanpa `mapStatus` di live (meski teks sumbernya mengklaim atribusi TERVALIDASI, §9A 38) adalah tidak koheren; penyeragaman lencana model rinci adalah putusan terpisah yang harus mendahului. Tidak ada perubahan: segmen, `pivotIndex: 1`, lencana DRAF, dan modelNote tidak disentuh; skema tetap DRAF.

---

## 6. `maryamCZ` — QS 19 Maryam, varian Cuypers & Zahniser 2024 — TAHAN DRAF

**Sumber primer (yang diklaim):** Michel Cuypers & A. H. Mathias Zahniser, *The Composition of Sura Maryam: Rhetorical Analysis* (Routledge, Des. 2024), 119 hlm. (cetak) / 140 hlm. (ebook). **Yang benar-benar dibaca: hanya pratinjau Academia.edu** (`academia.edu/128352489/The_Composition_of_Sura_Maryam`) — Introduction + "General Outline of Sura Maryam" + "General Conclusion"; bab-bab analisis rinci TIDAK termasuk dalam pratinjau (`hidden_files/qs19-maryam-neuwirth-zahniser.md` §1.3).

**Apa yang diverifikasi dari primer vs model live:**
- Dari "General Outline" terverifikasi keputusan buku: **pembagian Blachère-lah yang benar — tiga 'sequences': 1–63, 64–74, 75–98** (Sekuens 1 naratif 1–63 kecuali interupsi polemik 34–40; Sekuens 2 wacana malaikat + eskatologi 64–74; Sekuens 3 eskatologi + polemik anak Tuhan 75–98). "General Conclusion": 34–40 dianggap interpolasi/tambahan akhir oleh kritik historis; tema Yesus manusia ditegaskan di pusat sekuens pertama (34–40) dan akhir sekuens ketiga (88–95).
- Live `maryamCZ`: `refs` 19:1–63 / 19:64–74 / 19:75–98, `pivotIndex: -1`, tanpa `mapStatus` (lencana DRAF), tombol "Maryam (19) — varian Cuypers & Zahniser 2024, tiga sekuens (DRAF)". **Rincian tiga sekuensnya cocok** dengan Outline; modelNote live sudah menulis "Atribusi TERVALIDASI (Pendahuluan + Kesimpulan Umum dibaca langsung); skema tetap DRAF" dan menegaskan ini keputusan **buku 2024 (mengadopsi Blachère), BUKAN keputusan Zahniser 2021**.

**Alasan TAHAN (eksplisit):** (a) **aturan tugas gelombang ini: dossier yang hanya membuktikan pembacaan abstrak/pratinjau → TAHAN.** Yang terbaca hanyalah materi depan/belakang pratinjau; bab analisis yang membenarkan ketiga sekuens itu belum dibaca — Outline adalah ringkasan kesimpulan, bukan analisisnya (bandingkan §9A 82: yang dibaca adalah §1 analitis QS 92 itu sendiri); (b) ketiga sekuens itu **adopsi dari Blachère**, bukan analisis Cuypers & Zahniser sendiri — lab belum membaca argumen adopsi itu; (c) **Bab 4 Zahniser (ILL butir 6) bukan gerbang yang benar untuk model ini:** Bab 4 adalah Zahniser 2021 dalam Klar (ed.), *Structural Dividers*, hlm. 92–140, tentang cincin 19:1–33 — skema yang berbeda, tanpa model live — sehingga membacanya kelak tidak memverifikasi tiga sekuens ini dengan cara apa pun; gerbang yang benar adalah bab-bab analitis buku 2024 itu sendiri (tidak ada dalam pratinjau; tidak terdaftar di ILL — bila dikejar, daftarkan sebagai butir baru, jangan dikacaukan dengan ILL butir 6); (d) rincian terbitan buku sendiri belum terverifikasi (Academia: Des. 2024; Routledge: 22 Mei 2026 — inventaris-C §10).
- Catatan kejujuran: teks sumber live sudah menulis "atribusi TERVALIDASI untuk yang terbaca itu" — klaim teks itu melebihi lencana DRAF dan, bila TAHAN disetujui, perlu dipersempit pada putaran edit berikut (dicatat di sini sebagai tindak lanjut, bukan diputuskan di sini).

**Rekomendasi: TAHAN DRAF (tidak ada perubahan).**

**Usulan putusan §9A [90]:** **`maryamCZ` (QS 19, varian Cuypers & Zahniser 2024) TETAP DRAF — DIAJUKAN.** Tiga sekuens 1–63/64–74/75–98 cocok dengan "General Outline" buku 2024, tetapi yang terbaca hanyalah pratinjau Academia.edu (Pendahuluan + General Outline + General Conclusion) — bab-bab analisis yang membenarkan sekuens-sekuens itu belum dibaca, dan sekuens-sekuens itu adalah adopsi dari Blachère, bukan analisis penulis sendiri; pembacaan pratinjau saja tidak cukup untuk atribusi. Bab 4 Zahniser 2021 (ILL butir 6, Klar ed., hlm. 92–140) menyangkut skema lain (cincin 19:1–33) dan bukan gerbang untuk model ini — gerbang yang benar adalah bab analitis buku 2024. Tidak ada perubahan: segmen, `pivotIndex: -1`, lencana DRAF, dan modelNote tidak disentuh; skema tetap DRAF. Tindak lanjut: persempit klaim "atribusi TERVALIDASI" pada teks sumber live bila TAHAN disetujui; bila bab analitis buku 2024 diperoleh dan dibaca, ajukan ulang.

---

## 7. Kandidat tambahan — TIDAK ADA yang ditambahkan sebagai putusan

Tidak ada inventaris tim lain yang tersedia sesi ini, dan tidak ada kandidat A tambahan yang buktinya sama kuat yang dapat diputuskan tanpa pemeriksaan live-vs-primer per model. Yang dicatat sebagai **tindak lanjut gelombang berikut (bukan putusan):** model-model seksi Cuypers yang sama artikelnya dengan `takwir`/`layl` tetapi verifikasi per-surahnya belum dikerjakan sesi ini — `infitar` (QS 82), `mutaffifin` (QS 83), `inshiqaq` (QS 84) dari AnIsl 37; `tariq` (QS 86), `alaCuypers` (QS 87), `fajr` (QS 89), `balad` (QS 90), `shams` (QS 91, hanya pusat 9–10 terverifikasi eksplisit) dari AnIsl 35; QS 93–98 dari AnIsl 34. Dossier masuk (`juz-amma-seksi-1-cuypers.md` §1) mengklaim PDF IFAO dibaca penuh, tetapi Tim B menahan mereka secara eksplisit (§9A 72: "QS 86–90/82–84/93–98 tetap DRAF sampai verifikasi per-surah selesai") — penahanan itu dihormati; tiap model butuh pemeriksaan live-vs-primer sendiri sebelum diajukan.

## 8. Jejak verifikasi & batas laporan

- **Dibaca:** `standar-korpus.md` §9/§9A (butir 1–84, fokus 39–40, 68, 70–72, 81–82); `hidden_files/juz-amma-seksi-1-cuypers.md`; `hidden_files/peta-sumber-juz-amma.md` (§B, QS 81); `hidden_files/validasi-lanjutan-tim-B-sumber.md` (Butir 6–7, 14); `hidden_files/validasi-lanjutan-2026-12-01.md` (Butir 6–7); `hidden_files/validasi-menyeluruh-riset-qs96.md` (§1–§6, §8); `hidden_files/abdel-haleem-2020-qs19.md` (§0–§3, §6–§8); `hidden_files/dossier-geometri-cuypers-69-85-74.md` + `hidden_files/cuypers-69-primer.md` + `hidden_files/cuypers-74-primer.md`; `hidden_files/qs19-maryam-neuwirth-zahniser.md` (§1.3, §3, varian DRAF 3); `hidden_files/validasi-menyeluruh-inventaris-prototipe.md`; `hidden_files/validasi-menyeluruh-inventaris-C.md` (§10, §15); `hidden_files/daftar-ill-ptiq.md` (butir 6); payload `hidden_files/payload-prototipe-qs19-abdel-haleem-2026-12-01.md`.
- **Live diperiksa:** `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` (hero 117 model) — ekstraksi blok `takwir`, `alaqAsnawi`, `alaqCuypers`, `maryamAbdelHaleem`, `haqqah`, `haqqahCuypers`, `muddaththir`, `muddaththirCuypers`, `maryamCZ`, `buruj`, `layl`, `qalam`, `dhariyatSra`: refs, `pivotIndex`, `mapStatus`, tombol. Pola `mapStatus` live: `"validated"` (24 model, termasuk `haqqahCuypers`, `layl`, `alaqCuypers`, `qalam`, `dhariyatSra` — pola yang diusulkan di sini), `"validatedAttr"` (4: `sad`, `qariah`, `ahzab2`, `hijr`), `"draft"`/`"mixed"` (4 model SEBAGIAN/DISPUTED).
- **Observasi live untuk koordinator (bukan putusan):** sejumlah model menegaskan "atribusi TERVALIDASI" di teks (modelNote/sumber) sementara `mapStatus`-nya kosong — `buruj`, `muddaththirCuypers`, `takwir`, `haqqah`, `muddaththir`, dan teks sumber `maryamCZ`. Tiga usulan NAIKKAN di atas menyelesaikan tiga di antaranya; sisanya (`buruj`, `muddaththirCuypers`, teks sumber `maryamCZ`) tetap menjadi inkonsistensi teks-vs-lencana yang perlu dibereskan pada putaran berikut.
- **Yang TIDAK dilakukan:** tidak ada edit prototipe, tidak ada perubahan status, tidak ada push GitHub, tidak ada email, tidak ada Agent37, tidak ada sentuhan pada kerja main chat. Satu-satunya berkas yang ditulis adalah laporan ini.
