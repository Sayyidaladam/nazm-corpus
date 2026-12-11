# Kueri Ulang OpenAlex + Semantic Scholar Pasca-Reset UTC — 2026-12-11

**Tugas:** ulangi kueri OpenAlex + Semantic Scholar setelah reset anggaran harian UTC, menutup caveat laporan basis data sistematis 2026-12-10. **Riset saja: tidak ada model, standar, atau prototipe yang diubah; tidak ada ILL yang dimulai; tidak ada pihak yang dihubungi; tidak ada teks penuh artikel yang diunduh** — yang diperiksa hanya metadata hasil pencarian API (judul, tahun, penulis, DOI, sumber).

**Laporan acuan:** `hidden_files/perburuan-basisdata-sistematis-2026-12-10.md` (gabungan) + `hidden_files/perburuan-basisdata-tim-a/b/c/d/e-2026-12-10.md` (kueri tim 10 Des) + `hidden_files/perburuan-sumber-primer-putaran2-2026-12-09.md` (skema prototipe per model).

## 1. Waktu kueri (UTC)

- **Lintas pertama:** 2026-12-11 **00:02:10–00:03:32 UTC** (16:02–16:03 PST 10 Des) — 21 kueri OpenAlex (jeda 3 detik) + 1 kueri Semantic Scholar.
- **Ulangan satu kali** (hanya untuk kueri OpenAlex yang 503; pesan API-nya sendiri berkata *"retry shortly"*): jeda 300 detik, lalu 2026-12-11 **00:08:52–00:10:23 UTC** — 16 kueri OpenAlex (jeda 5 detik) + 1 probe Semantic Scholar.
- Kueri **tidak dijalankan sebelum 00:00 UTC 11 Des 2026**: pemeriksaan `date -u` pada 22:30 UTC 10 Des, lalu menunggu bertahap (tidur 1800 + 1800 detik; satu tidur terputus oleh restart runtime pada ~23:16 UTC dan diulang 2700 detik hingga 00:02 UTC).

## 2. Status HTTP tiap API

### OpenAlex — BERHASIL SEBAGIAN (12 dari 21 kueri)

- Lintas pertama: **5× HTTP 200, 16× HTTP 503**. Isi 503 (verbatim):
  > `{"error":"Search temporarily unavailable","message":"Anonymous search is paused while the search cluster recovers from heavy load. Please retry shortly, or use a free API key for uninterrupted access: https://openalex.org/rest-api."}`
  Ini **bukan** 429 anggaran harian — klaster pencarian anonim OpenAlex sedang dijeda karena beban berat.
- Ulangan satu kali (setelah jeda 300 detik): **7× HTTP 200, 9× HTTP 429**. Isi 429 OpenAlex adalah pesan anggaran harian habis yang sama seperti 10 Des. Artinya anggaran harian IP bersama **habis lagi dalam hitungan menit setelah reset tengah malam UTC** — hampir pasti dipakai penghuni lain dari IP bersama, bukan oleh kueri tugas ini (total kueri tugas ini hanya 37 permintaan OpenAlex).
- Setelah ulangan, kueri OpenAlex **dihentikan** (tidak dipaksa berulang).

### Semantic Scholar — GAGAL TOTAL, BERHENTI

- Kueri pertama (00:03 UTC): **HTTP 429**. Isi (verbatim):
  > `{"message": "Too Many Requests. Please wait and try again or apply for a key for higher rate limits. https://www.semanticscholar.org/product/api#api-key-form", "code": "429"}`
- Sesuai aturan tugas, kueri S2 **langsung dihentikan** saat itu. Satu probe tunggal setelah jeda (~00:10 UTC): **masih HTTP 429** — S2 berhenti definitif. **0 dari 21 kueri S2 berhasil; tidak satu pun jumlah hasil (total) S2 diketahui.**

## 3. Tabel kueri + jumlah hasil (OpenAlex)

`total` = `meta.count` dari respons API (`per-page=10`; hanya 10 teratas yang diperiksa per kueri, sesuai tugas). Tanda `—` = kueri tidak berhasil (tidak ada total).

| # | Kueri | OpenAlex: HTTP | OpenAlex: total | S2: HTTP |
|---|---|---|---|---|
| 1 | ring structure Quran | 503 → 429 (ulangan) | — | 429 (×2: kueri + probe) |
| 2 | chiastic Quran | **200** | **65** | tidak dijalankan (S2 berhenti) |
| 3 | ring structure Quran surah | 503 → **200** (ulangan) | **880** | — |
| 4 | Semitic rhetorical analysis | 503 → 429 | — | — |
| 5 | Quranic coherence structure | 503 → 429 | — | — |
| 6 | Al-Qasas ring structure Quran (QS 28) | 503 → **200** | **57** | — |
| 7 | al-Ahzab ring structure Quran (QS 33) | 503 → **200** | **93** | — |
| 8 | As-Saff ring structure Quran (QS 61) | 503 → **200** | **26** | — |
| 9 | Al-Ma'arij ring structure Quran (QS 70) | **200** | **13** | — |
| 10 | Al-Insan ring structure Quran (QS 76) | 503 → 429 | — | — |
| 11 | Ad-Dukhan ring structure Quran (QS 44) | **200** | **13** | — |
| 12 | al-Mursalat ring structure Quran (QS 77) | **200** | **11** | — |
| 13 | An-Naba ring structure Quran (QS 78) | 503 → 429 | — | — |
| 14 | Abasa ring structure Quran (QS 80) | **200** | **15** | — |
| 15 | Al-Fil ring structure Quran (QS 105) | 503 → 429 | — | — |
| 16 | Al-Ma'un ring structure Quran (QS 107) | 503 → **200** | **11** | — |
| 17 | Al-Kawthar ring structure Quran (QS 108) | 503 → 429 | — | — |
| 18 | An-Nasr ring structure Quran (QS 110) | 503 → **200** | **392** | — |
| 19 | Al-Masad ring structure Quran (QS 111) | 503 → **200** | **7** | — |
| 20 | Al-Ikhlas ring structure Quran (QS 112) | 503 → 429 | — | — |
| 21 | Al-Buruj ring structure Quran (QS 85) | 503 → 429 | — | — |

**Rekap:** OpenAlex 12/21 kueri berhasil (surah yang terkueri: QS 28, 33, 61, 70, 44, 77, 80, 107, 110, 111 = **10 dari 16 surah target**; generik yang terkueri: "chiastic Quran" dan "ring structure Quran surah"). **Tidak terkueri di OpenAlex:** QS 76, 78, 105, 108, 112, 85, plus generik "ring structure Quran", "Semitic rhetorical analysis", "Quranic coherence structure". Semantic Scholar: 0/21.

**Catatan mutu pencarian:** pencarian OpenAlex bersifat fuzzy — 10 teratas tiap kueri didominasi hasil tidak relevan (mis. tesis/zenodo 2026 yang tidak terkait, artikel tafsir umum, dan satu artikel yang sama muncul di banyak kueri: "Reconstructing the Structure of the Qur'an: Al-Ghazali's Sufistic Approach", 2023, DOI 10.21580/teo.2023.34.1.17817). Total besar (mis. 880 dan 392) mencerminkan pencocokan longgar, bukan 880 artikel cincin. Hanya 10 teratas yang dinilai, sesuai tugas.

## 4. Skema prototipe yang dipakai sebagai pembanding

(dari laporan putaran 2; ambang P-01/§9A 39: artikel peer-review + skema sama dengan prototipe)

- QS 28 Qasas — cincin makro A–B–A′ (HO).
- QS 33 Ahzab — Skema 1 N–V pusat V 41–44; varian W–AK pusat AK/AK′ 41–44; Micro Ring 9–27 pusat ay. 21; Micro Mirror 53–59 tanpa pusat.
- QS 61 Saff — paralel A–D/A′–D′ dengan pusat G 7–9 (saffKiradoh).
- QS 70 Ma'arij — cermin HO A–E/E′–A′ tanpa pusat; cincin-mikro AG 22–34.
- QS 76 Insan — cincin HO A 1–4 / B 5–6 / C 7–10 (pusat) / B′ 11–22 / A′ 23–31.
- QS 44 Dukhan — cermin AG A 1–9 / B 10–16 / C 17–33 / D 34–42 (pusat) / C′ 43–50 / B′ 51–57 / A′ 58–59.
- QS 77 Mursalat — cincin AG 7 segmen; paralel HO A 1–7 / B 8–19 / C 20–34 / A′ 35–40 / B′ 41–45 / C′ 46–50.
- QS 78 Naba' — cincin HO A 1–5 / B 6–16 / C 17–20 (pusat) / B′ 21–36 / A′ 37–40.
- QS 80 'Abasa — cincin HO A 1–10 / B 11–16 / C 17–23 / C′ 24–32 / B′ 33–37 / A′ 38–42.
- QS 105 Fil — cincin HO A 1 / D 2 (pusat) / A′ 3–5.
- QS 107 Ma'un — paralel HO A 1 / B 2–3 / A′ 4–6 / B′ 7.
- QS 108 Kawthar — mini-cincin HO A 1 / B 2 (pusat) / A′ 3.
- QS 110 Nasr — konsentris HO A 1 / x 2 (pusat) / A′ 3.
- QS 111 Lahab — cermin HO A 1 / B 2 / C 3 (pusat) / B′ 4 / A′ 5.
- QS 112 Ikhlas Varian 2 (Abid) — cincin A 1 / B 2 / C 3a (pusat) / B′ 3b / A′ 4.
- QS 85 Buruj — model utama Cuypers 2001, pusat 10–11 (1–9 / 10–11 / 12–22).

## 5. Penilaian 10 teratas — 0 kandidat P-01 baru

**Hasil: 0 kandidat validasi P-01 baru.** Tidak satu pun dari 12 kueri OpenAlex yang berhasil memunculkan artikel peer-review yang mengklaim cincin/cermin/paralel yang cocok dengan skema prototipe surah target mana pun di 10 teratasnya. Pemindaian judul tambahan atas ke-12 berkas hasil (grep nama surah target) mengonfirmasi hal yang sama: satu-satunya judul yang menyebut nama surah target adalah dua positif palsu (lihat bawah).

**Item terdekat yang ditemukan (semuanya BUKAN kandidat):**

1. **Syed M. Rizvi, "The chiastic structures of Sūrat al-Yāsīn, Sūrat az-Zukhruf, Sūrat al-Qalam, Sūrat al-Luqmān, Sūrat al-Fāṭir, and Sūrat al-Qāf", 2021, DOI 10.31219/osf.io/w3qnv (OSF Preprints)** — dari kueri "chiastic Quran" (total 65). Judulnya eksplisit: surah yang dibahas adalah QS 36, 43, 68, 31, 35, 50 — **tidak satu pun surah target**. Preprint, bukan artikel jurnal peer-review. Bukan P-01.
2. **"Explaining the Main Themes Through the Chiastic Structure in Sura E Zukhruf, Chapter 43 of Quran", 2020, DOI 10.2139/ssrn.3566385 (SSRN)** — QS 43, bukan surah target. Bukan P-01.
3. **"Teori Ring Structure Raimond Farrin dan Aplikasinya pada Q.S. Al-Baqarah", 2021, DOI 10.14421/panangkaran.2020.0401-01** — dari kueri QS 33; aplikasinya pada QS 2, bukan QS 33. Bukan P-01.
4. **"Metodologi SRA dan Ring Structure dalam Konsep Keteraturan Al-Qur'an menurut Michel Cuypers dan Raymond Farrin", 2025, *AL-Ikhtiar: Jurnal Studi Islam*** — metodologi umum Cuypers/Farrin, tanpa skema per surah target. Bukan P-01.
5. **"Fractal templates in the Quran: hierarchical multifractality and long-range memory in the semantic structure of Surat Yasin", 2026, DOI 10.1080/23311983.2026.2705058 (*Cogent Arts and Humanities*)** — QS 36 (Yasin), fraktal/semantik, bukan cincin prototipe. Bukan P-01.
6. **"The Quran's Challenge with Abcdexedcba Symmetry: A Study on the Symmetry of Three Different Qur'ans", 2026, DOI 10.64420/ijris.v3i2.501** — simetri umum, tanpa skema per surah target. Bukan P-01.
7. **"Rhetorical Coherence and Eco-Theological Meaning in Qur'anic Water Verses: A Disciplined Semitic Rhetorical Analysis", 2026, DOI 10.14421/qh.v27i1.6716** — SRA atas ayat-ayat air, bukan skema cincin surah target. Bukan P-01.

**Positif palsu dari pemindaian judul** (menyebut nama surah target tetapi bukan struktur): "Member Self-Identification Toward Al-Ma'un Values as Organizational Identity" (2022, DOI 10.18196/mb.v13i1.12674 — manajemen organisasi, bukan QS 107) dan "Transcending Paradigm: … Nasr, al-Attas, and al-Faruqi" (2024 — "Nasr" di sini nama orang, Seyyed Hossein Nasr, bukan QS 110).

**Per kueri yang berhasil (ringkas):** "chiastic Quran" (65) → butir 1–2 di atas, sisanya metodologi/umum; "ring structure Quran surah" (880) → metodologi SRA/ring + Yasin + simetri umum, tanpa surah target; QS 28 (57), QS 33 (93), QS 61 (26) → tafsir/tematik umum, tanpa klaim cincin; QS 70 (13), QS 44 (13), QS 77 (11), QS 80 (15) → didominasi hasil tidak relevan (artikel Al-Ghazali, tesis, Zenodo); QS 107 (11), QS 110 (392), QS 111 (7) → tanpa satu pun klaim struktur surah (kecuali positif palsu di atas).

**Yang tidak dapat dinilai:** 9 kueri OpenAlex yang gagal (QS 76, 78, 105, 108, 112, 85 + 3 generik) dan **seluruh** Semantic Scholar — untuk surah-surah itu, "0 kandidat" **tidak** berlaku; statusnya "belum terkueri", bukan "tidak ada".

## 6. Apakah caveat "OpenAlex/Semantic Scholar belum terkueri" kini tertutup?

**Tertutup sebagian, bukan penuh.**

- **OpenAlex: TERTUTUP SEBAGIAN.** Indeks OpenAlex kini benar-benar terkueri untuk 12/21 kueri, mencakup 10 dari 16 surah target (QS 28, 33, 61, 70, 44, 77, 80, 107, 110, 111) dan 2 dari 5 kueri generik — dan untuk semuanya hasilnya 0 kandidat P-01. Yang masih terbuka di OpenAlex: QS 76, 78, 105, 108, 112, 85 dan 3 kueri generik.
- **Semantic Scholar: MASIH TERBUKA PENUH.** 0 kueri berhasil; 429 bahkan pada menit-menit pertama setelah reset UTC (00:03 dan ~00:10 UTC), jadi indeks S2 belum terkueri sama sekali untuk model-model ini.
- **Implikasi:** klaim "tidak ditemukan lewat jalur yang dicoba" kini berlaku untuk OpenAlex pada 10 surah target di atas, tetapi **belum** untuk QS 76, 78, 105, 108, 112, 85 di OpenAlex, dan belum untuk satu pun surah di Semantic Scholar. Laporan ini TIDAK mengklaim "tidak ada sumber di mana pun".

**Tindak lanjut yang jelas (di luar lingkup tugas ini, perlu pengguna/koordinator):** API key gratis untuk OpenAlex (pendaftaran lewat email pengguna) dan untuk Semantic Scholar — keduanya menghilangkan batas IP bersama. Mengulang tanpa key setelah reset berikutnya kemungkinan besar gagal lagi: anggaran harian IP bersama habis dalam hitungan menit setelah tengah malam UTC (429 sudah muncul pada 00:08–00:10 UTC), dan S2 menolak bahkan pada 00:03 UTC.

## 7. Catatan kejujuran / keterbatasan

- Hanya 10 teratas per kueri yang diperiksa (sesuai tugas); total besar (880, 392) berarti hasil di luar 10 teratas tidak diperiksa — tetapi pencarian OpenAlex yang fuzzy membuat 10 teratas sudah didominasi hasil tidak relevan, sehingga nilai tambah menggali lebih dalam dinilai kecil.
- Satu tidur penantian terputus oleh restart runtime (~23:16 UTC); penantian diulang dan kueri pertama baru dijalankan 00:02:10 UTC — setelah reset, sesuai aturan waktu.
- Ulangan OpenAlex satu kali dilakukan karena pesan 503 API sendiri mengundang ulangan ("retry shortly"); setelah 9 kueri ulangan mengembalikan 429, tidak ada ulangan lebih lanjut.
- Berkas mentah respons API (12 JSON sukses + log) disimpan di `/tmp/oa_s2/` (ephemeral; tidak dipertahankan sebagai arsip lab).

*— Laporan riset saja; tanpa perubahan model, standar, atau prototipe. Kueri 2026-12-11 00:02–00:10 UTC.*
