# Run-log: Ulangan OpenAlex + Semantic Scholar — 2026-12-10 (job ulangi-openalex-semantic-scholar)

**Waktu:** 2026-12-10 16:05–16:40 PST (00:05–00:40 UTC 11 Des 2026). **Sifat:** riset saja — TIDAK ada status model/mapStatus diubah, TIDAK ada push GitHub, TIDAK ada laporan ke pengguna (tidak ada temuan untuk ke-22 baris).

**Tugas:** ulangi kueri API OpenAlex dan Semantic Scholar untuk ke-22 baris model perburuan basis data sistematis, memakai kueri yang sama seperti laporan Tim A–E (2026-12-10). Tanpa API key / akun baru. Bukti mentah: `ulangi-oa-s2-2026-12-10/` (JSON per kueri, log, skrip, daftar 237 karya unik).

## Hasil ringkas

| API | Status | Kueri selesai | Kandidat P-01 baru | Pembanding akademik baru |
|---|---|---|---|---|
| OpenAlex | BERHASIL penuh | 35/35 (semua HTTP 200) | **0** | **0** |
| Semantic Scholar | GAGAL LAGI (429 persisten) | 1/35 (hanya A1) | 0 (dari 1 kueri itu) | 0 |

## OpenAlex — 35 kueri, 237 karya unik (top-10 per kueri)

Kueri (tag = tim): A1 "Al-Qasas ring structure Quran" (57) · A2 "Surah al-Qasas structure coherence" (161) · A3 "al-Ahzab ring structure Quran" (93) · A4 "Surah al-Ahzab structure coherence" (274) · A5 "Qasas chiasmus Quran" (3) · A6 "Ahzab chiastic structure Quran" (2) · A7 "ring structure Quran surah" (880) · A8 "chiastic Quran" (65) · B1 "As-Saff ring structure Quran" (26) · B2 "Surah as-Saff structure Quran" (188) · B3 "Al-Ma'arij ring structure Quran" (13) · B4 "Surah al-Ma'arij structure Quran" (189) · B5 "Al-Insan ring structure Quran" (288) · B6 "Surah al-Insan structure Quran" (2407) · C1 "Ad-Dukhan ring structure" (75) · C2 "Surah al-Dukhan structure" (284) · C3 "al-Mursalat ring structure" (33) · C4 "Surah al-Mursalat structure" (215) · C5 "An-Naba ring structure" (1317) · C6 "Surah al-Naba structure" (628) · C7 "Surah Abasa structure" (364) · C8 "Abasa ring structure" (64) · D1 "Surah al-Fil ring structure Quran" (36) · D2 "Surah al-Ma'un ring structure Quran" (11) · D3 "Surah al-Kawthar ring structure Quran" (9) · D4 "Surah an-Nasr ring structure Quran" (102) · D5 "Surah al-Masad ring structure Quran" (2) · D6 "Quraysh Fil Quran ring structure" (7) · D7 "Sayyadi-Nejad Quran Fil structuralist" (1) · E1 "Al-Ikhlas ring structure Quran" (121) · E2 "Surah al-Ikhlas structure Quran" (1750) · E3 "Omer Abid Quran" (387) · E4 "Al-Buruj chiastic structure Quran" (1) · E5 "Surah al-Buruj structure Quran" (170) · E6 "al-Buruj centre 10-11 Quran" (75). Angka dalam kurung = total count OpenAlex (bukan jumlah yang dibaca; yang dibaca hanya top-10 per kueri).

Catatan: kueri Tim B dan Tim D tidak dirinci kata-per-kata di laporan tim; dipakai pola yang sama (nama surah + ring/structure) seperti tim lain, plus "Quraysh Fil" dan "Sayyadi-Nejad" untuk Tim D. Kueri Tim A/C/E verbatim dari laporan tim.

**429 intermiten di OpenAlex:** 5 kueri sempat 429 (A7, B1, B2, B3, D7, E2 — sebagian), semuanya pulih setelah jeda 65 dtk dan retry (maks. 4 percobaan). Anggaran harian IP bersama ($0.10/hari) tampaknya menipis/berfluktuasi sepanjang hari, bukan habis total.

### Item baru yang disaring lewat abstrak (11) — semuanya BUKAN pembanding / BUKAN P-01

Standar yang dipakai sama dengan putaran 1–2: pembanding harus membahas struktur surah dengan skema (atau menolak cincin); tanpa segmentasi makro = tidak dapat dibandingkan (X), seperti preseden Zainab Jasim Muhammad 2019 (Tim D).

1. **QS 28** — MohamadAliNejadOmran, Sameei dkk. 2026, "The Relationship Between Structure and Content in Surah al-Qasas Based on the Theories of Nazm and Defamiliarization at Four Levels" (*Islamic Knowledge and Insight*, tanpa DOI) — stilistika 4 level (fonologi, leksikal, gramatikal, retorika); tanpa pembagian ayat/skema makro, tanpa klaim cincin. **X.**
2. **QS 33** — Setiawan & Rahmatulloh 2022, "Munasabah dalam Tren Studi Qur'an Kontemporer: Textual Relation dalam Surah al-Ahzab Perspektif Salwa M.S. El-Awwa", *PUTIH* (DOI 10.51498/z18e0q10) — bahasan sekunder atas teori El-Awa; tanpa skema sendiri. El-Awa Bab 3 QS 33 sendiri tetap jalur ILL terbuka. **Bukan pembanding.**
3. **QS 77** — Kholis, Azhar & Ismail 2024, "Tafsir Basis Surat Perspective Abdul Hamid Al-Farahi… Surah Al-Mursalat", *Al Muhafidz* 4(2) (DOI 10.57163/almuhafidz.v4i2.134) — 'amud surah = peringatan Hari Kiamat, ketaatan, berbuat baik; tanpa rentang ayat/skema. **X.**
4. **QS 80** — Ar Ridho 2024, "Dramatism in Surah 'Abasa (80)", *SUHUF* 17(1) (DOI 10.22548/shf.v17i1.1004) — dramatisme Burke atas tafsir al-Habsyi; tiga struktur proses tafsir, bukan struktur surah. **Bukan pembanding.**
5. **QS 28** — Jibrel & Aiman 2022, "Cementing devices and ambiguity in the Holy Quran: Al-Qasas Surah as a model", *Educational Research and Reviews* (DOI 10.5897/err2021.4177) — perangkat kohesi tingkat frasa/klausa; tanpa skema makro. **X.**
6. **QS 78** — Hussain, Shahzad & Sadaf 2020, "Rhetorical Analysis of Surah An Naba of the English Translated Version by Muhammad Marmaduke Pickthall", *IJEL* 10(5) (DOI 10.5539/ijel.v10n5p240) — perangkat retorika dalam *terjemahan* Inggris; tanpa skema makro. **Bukan pembanding.**
7. **QS 80** — Al-Baharat 2026, "Mechanisms and Means of Grammatical Cohesion in Surah 'Abasa", *Dirasat Human and Social Sciences* (DOI 10.35516/hum.2026.8661) — kohesi gramatikal via pronomina; tanpa skema makro. **X.**
8. **QS 61** — Hasson & Chiad 2026, "A Pragma-Stylistic Study of Glorification In Surah As-Saff", *Majallat al-Bahith* (DOI 10.63797/1j9kg890) — fungsi pragma-stilistika glorifikasi; tanpa rentang ayat/pusat. **X.**
9. **QS 85** — Elsiddig 2025, "Linguistic Modeling: Its Concept, Importance, Mechanisms, and Applications in Surah Al-Buruj", *Majallat Kulliyyat al-Lughah al-'Arabiyyah bi-Asyut* (DOI 10.21608/jfla.2025.438978.1719) — pemodelan linguistik komputasional tingkat fonetik/morfologi/sintaksis/retorika; tanpa skema makro/pusat. **X.**
10. **Di luar 22 baris** — Sandal 2026, "The Quran's Challenge with Abcdexedcba Symmetry: A Study on the Symmetry of Three Different Qur'ans", *IJRIS* 3(2) (DOI 10.64420/ijris.v3i2.501) — simetri visual *layout* tiga mushaf (Alifi, Husrev, Hunsari), sampel QS 2:164–247; bukan struktur cincin surah. **Tidak relevan.**
11. **Di luar 22 baris** — Asnawi, Rifaannudin & Anggara 2026, "Rhetorical Coherence and Eco-Theological Meaning in Qur'anic Water Verses: A Disciplined Semitic Rhetorical Analysis", *Jurnal Studi Ilmu-ilmu Al-Qur'an dan Hadis* 27(1) (DOI 10.14421/qh.v27i1.6716) — SRA atas QS 23:18–19 dan QS 25:48–49; bukan surah target. **Tidak relevan.**

### Item lama yang muncul kembali di OpenAlex (sudah dikenal — bukan temuan)

- Doagoo & Marami 2024, QS 112 (stilistika mistis; putaran 2).
- Vahabi, Zare & Sharafzadeh 2026, QS 105 (JLS; dibaca penuh Tim D).
- Darraz munasabah QS 78, 2018 + "A Semiotic Discourse Analysis of Surat Al-Naba' Via Stress Patterns" 2019 (Tim C).
- Satiarmia, "Analisis I'jaz Lughawy dalam Surah Al-Ikhlas" + Kasyful Murad, "A Stylistic Analysis of Surah Al-Ikhlas" (Tim E, disaring abstrak).
- Tesis UIN Sunan Kalijaga 2025, Rida Sopiah Wardah, QS 77 — muncul di hasil (q=C3,C4) tetapi **rute terlarang; sengaja tidak dipakai**, hanya keberadaannya dicatat (sama seperti Tim C).

### Catatan luar lingkup (bukan temuan — dicatat agar tidak hilang)

- Rizvi 2021, "The chiastic structures of Sūrat al-Yāsīn, Sūrat az-Zukhruf, Sūrat al-Qalam, Sūrat al-Luqmān, Sūrat al-Fāṭir, and Sūrat al-Qāf", *OSF Preprints* (DOI 10.31219/osf.io/w3qnv) — **preprint, bukan peer-review**; mengusulkan kiasmus tentatif untuk 6 surah, termasuk **QS 68 al-Qalam**. QS 68 bukan salah satu dari 22 baris, jadi bukan temuan ulangan ini; tetapi relevan untuk pekerjaan lab atas model QS 68 di lain waktu (perlu dibaca penuh + dinilai ambang P-01 bila lab memutuskan).
- Amir dkk. 2020, chiastic QS 43 az-Zukhruf (SSRN preprint) dan Solahuddin 2021, ring Farrin atas QS 2 — surah di luar 22 baris; bukan temuan.

## Semantic Scholar — gagal lagi (429 persisten)

- Hanya kueri A1 ("Al-Qasas ring structure Quran") selesai: total 7. Isinya: Abdullah 2024 "Syntactic Semantics in Surah Al-Qasas" (sudah disingkirkan Tim A — abstraknya eksplisit "miraculous in usage, not in structure"), "Comparative Study Of Pragma-Linguistic Losses… Surah Al-Qasas" (terjemahan, bukan struktur), sisanya noise (fisika "rings", nada dering telepon, neutrosophic rings). **0 baru.**
- Kueri A2 gagal setelah 4× retry @ 65 dtk (semua 429); batch dihentikan. Re-probe 00:36 UTC tetap 429 ("Too Many Requests… apply for a key"). Tidak dibuat API key (sesuai instruksi).
- **Jendela berikutnya: tengah malam UTC berikutnya, 00:00 UTC 12 Des 2026 (= 16:00 PST 11 Des).** Batas S2 tanpa key adalah 100 req/5 menit per IP bersama; jendela 5 menit tidak pernah lengang selama ~30 menit pengamatan — kemungkinan pemakaian berat oleh tenant lain di IP yang sama.

## Keterbatasan / kejujuran

- OpenAlex hanya membaca **top-10 per kueri** (237 karya unik). Sebagian besar pembanding Persia/Arab yang sudah dikenal **tidak muncul** di hasil (Hassani 2023, Khajehei & Shakarami 2012, Alavimehr & Mirzeinali 2022, Humayrani & Zarei-Far 2025, Kotan 2022, Monfared & Ghafelebashi 2025, Arefi & Yazdani 2025, al-Omari 2024, Ziaefar 2022, Seyedi & Mahfouzi 2021) — karena judul/abstraknya tidak mengandung kata kunci kueri atau tidak terindeks kuat. Jadi "0" dari OpenAlex adalah **bukti negatif yang lemah** untuk klaim "tidak ada di OpenAlex"; yang tertutup adalah lubang "OpenAlex belum terkueri sama sekali".
- Semantic Scholar praktis masih belum terkueri (1/35 kueri). Caveat laporan gabungan 2026-12-10 kini **tertutup sebagian**: OpenAlex sudah benar-benar terkueri; S2 masih terbuka.
- Tidak ada teks penuh baru yang dibaca dalam ulangan ini — penilaian 11 item di atas hanya dari abstrak OpenAlex (cukup untuk menyingkirkan klaim cincin/skema, karena abstraknya tidak menyatakan skema makro apa pun).
- Tidak ada status model, standar, atau prototipe yang diubah. Tidak ada ILL dimulai. Tidak ada yang dihubungi.

*— Run-log ulangan OpenAlex + Semantic Scholar, 2026-12-10. Riset saja.*
