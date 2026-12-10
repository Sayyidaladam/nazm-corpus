# Bacaan ulang dua teks penuh yang tertunda — QS 75 dan QS 105–106 (2026-12-09)

**Tanggal:** 2026-12-09
**Tugas:** riset saja — tidak ada status model, standar, atau prototipe yang diubah
**Laporan per tugas:**
- QS 75: `hidden_files/bacaan-ulang-asnawi-2018-qs75-2026-12-09.md` (24.706 byte, 234 baris)
- QS 105–106: `hidden_files/bacaan-rozov-2022-105-106-2026-12-09.md` (19.880 byte, 152 baris)

---

## Ringkasan putusan

| Surah | Putusan | Dampak status |
|---|---|---|
| QS 75 Al-Qiyamah | **COCOK PERSIS — terkonfirmasi** | Tidak ada. `qiyamahSRA` sudah tervalidasi sejak §9A 39; tidak ada kenaikan baru |
| QS 105–106 | **COCOK SEBAGIAN — pasangan saja, bukan cincin** | Tidak ada. `filQuraysh` tetap DRAF; tetapi pemisahan 106:4a/4b kini punya dukungan akademik independen |

---

## 1. QS 75 — Asnawi 2018: atribusi `qiyamahSRA` TERKONFIRMASI

### Koreksi premis (penting)

Laporan perburuan 2026-12-09 yang menyebut teks penuh Asnawi 2018 "belum terbaca" sudah **kedaluwarsa**. Faktanya (standar §9A 39 dan 117; `hidden_files/penerapan-p01-p09-p12-payload.md`): artikel ini **sudah dibaca penuh pada 2026-12-01** dari PDF OJS (`jurnalfuf.uinsa.ac.id/index.php/mutawatir/article/view/1407/1165`, 470 KB) + salinan ResearchGate penulis (27 hlm.), dan varian `qiyamahSRA` **sudah live dengan atribusi TERVALIDASI** (`mapStatus: "validated"`; lencana diselaraskan §9A 117). Yang dilakukan tugas ini adalah **verifikasi ulang independen**, bukan pembacaan pertama.

### Yang diverifikasi

- **Sumber:** Aqdi Rofiq Asnawi, "Penerapan Semitic Rhetorical Analysis (SRA) Pada Surah Al-Qiyamah", *Mutawatir* 8(1) (2018): 143–169, DOI 10.15642/mutawatir.2018.8.1.143-169.
- **Teks penuh dibaca seluruhnya** (1.340 baris) dari arsip lokal `hidden_files/asnawi-2018-qs75.txt` (hash arsip TXT dan PDF cocok dengan catatan 2026-12-01) dan disilang dengan `hidden_files/dossier-qs75-asnawi-2018.md`.
- **Skema Asnawi verbatim:** 6 piece, 2 part, 1 passage; pola passage **cermin ABC/C′B′A′** (hlm. 164). Piece: A 1–5 (pusat ay. 3), B 6–15 (paralel), C 16–19 (paralel), C′ 20–25 (pusat ay. 22–23), B′ 26–33 (paralel), A′ 34–40 (pusat ay. 36).
- **Dua pembacaan pusat — terkonfirmasi:** cermin tanpa pusat tunggal; konsentris CC′ = Piece 3+4 (16–25), "titik konsentrasi surah" (hlm. 165–166). Frasa artikel "part CC′" adalah pemakaian longgar; `pivotIndex [2,3]` model sudah benar.
- **Perbandingan vs `qiyamahSRA`: COCOK PERSIS 6/6** — segmen, pasangan, pola passage, kedua pembacaan pusat, dan tiling 1–40. Kedua salah cetak terkonfirmasi dari teks (pengantar "19–25" dan "29–33"); model benar mengikuti tabel (20–25, 26–33). "Pusat 12–19": 0 kemunculan di teks — larangan dossier terkonfirmasi.
- **Perbandingan vs `qiyamah` HO** (live: A 1–6 / B 7–15 / C 16–19 / C′ 20–21 / B′ 22–35 / A′ 36–40): SAMA pada 15|16, 19|20 (dan 30|31 sebagai ketiadaan batas di kedua skema); BERBEDA pada 5|6, 6|7, 21|22, 25|26, 33|34, 35|36; pusat konsentris SRA 16–25 vs pasangan terdalam HO 16–21. Tidak ada yang tidak dapat dibandingkan.
- **Ambang P-01/§9A 39:** terpenuhi sejak 2026-12-01 dan terkonfirmasi ulang — peer-review, dibaca penuh, skema cocok persis dengan varian `qiyamahSRA`.

### Sumber live hari ini

OJS masih 403 (text fetch, 2026-12-09); Garuda hanya metadata/abstrak; Semantic Scholar/OpenAlex tanpa record; salinan ResearchGate tidak muncul di pencarian hari ini (temuan 2026-12-01 tidak terverifikasi ulang — tidak diperlukan, arsip lokal sudah terverifikasi). **Arsip lokal kini satu-satunya akses teks penuh yang bekerja.**

### Temuan baru (redaksi, bukan skema)

Tabel dossier §1.9 dan paragraf "PEMBANDING DENGAN MODEL UTAMA HO" di modelNote `qiyamahSRA` masih memakai **batas HO pra-R5** (B′ 22–30 / A′ 31–40). Terhadap HO live, baris 25|26 salah diklaim "SAMA" (sebenarnya BERBEDA), 30|31 salah diklaim "BERBEDA" (sebenarnya SAMA), dan batas 6|7 serta 35|36 tidak dicantumkan. Diusulkan sebagai **perbaikan redaksi, menunggu putusan pengguna** — bukan perubahan model/status apa pun.

### Yang masih menghalangi

Tidak ada, untuk atribusi `qiyamahSRA` — sudah tervalidasi dan terkonfirmasi. Yang tersisa hanya putusan atas perbaikan redaksi di atas.

---

## 2. QS 105–106 — Rozov 2022: pasangan saja, bukan cincin (dengan satu dukungan penting)

### Teks penuh BERHASIL dibaca

Bukan dari situs jurnal, melainkan dari **Academia.edu**: `https://www.academia.edu/96157361/REVISION_OF_INTERNAL_STRUCTURE_AND_ORDERING_OF_THE_QURANNIC_SURAS_105_AL_FIL_AND_106_QURAYSH_STRUCTURAL_AND_RHETORICAL_ANALYSIS` (ditemukan lewat profil Academia Rozov; seluruh hlm. 47–51 dibaca, 507 baris render).

Jalur lain yang dicoba: situs jurnal gagal di-fetch (error fetch tanpa status HTTP, tidak diulang); Crossref/Semantic Scholar/OpenAlex dikonfirmasi — semuanya tanpa tautan PDF (OpenAlex: `is_oa: false`, `pdf_url: null`, tidak ada repositori full-text); ResearchGate tidak ditemukan; Unpaywall HTTP 422.

### Putusan: mendukung pasangan saja (bukan bentuk cincinnya) — dengan satu kualifikasi penting

- **Kesatuan 105+106: didukung kuat.** Tesis utama Rozov: keduanya awalnya satu kesatuan tekstual (mushaf Ubayy tanpa basmala, Suyuti, Ibn al-Zubayr, rima, klaster tematik, emotional plot).
- **Pembelahan 106:4 menjadi 4a/4b: DIDUKUNG secara independen — temuan terpenting.** Rozov mengusulkan 106:4 dibaca sebagai dua ayat terpisah, (4) *alladhī aṭʿama-hum min jawʿ* dan (5)\* *wa-āmana-hum min khawf*, beralasan rima –aw– + paralelisme sintaksis ("with a certain degree of caution"). Ini persis pemetaan B′/A′ `filQuraysh`, yang selama ini hanya inferensi dari prosa HO + ringkasan reel.
- **Bentuk cincin: TIDAK didukung.** Rozov tidak pernah memakai istilah *ring/chiasmus/mirror/pivot*. Strukturnya adalah klaster makna Neuwirth (QS 105 = 1+3+1; QS 106 = 2+1+2; gabungan 1,3,1,2,1,2 — tidak palindromik), dan 106:4a+4b membentuk SATU klaster ("naming the God's mercies"), sementara 106:3 adalah kepala undangan ibadah dua-bagian (3+4), bukan poros mandiri. Emotional plot-nya linear: ancaman (105) → janji (106), "inverted promise-and-threat".

### Per unsur vs `filQuraysh` (A 105:1–5 / B 106:1–2 / C 106:3 / B′ 106:4a / A′ 106:4b, pivotIndex 2)

A cocok sebagai blok teks tapi bukan lengan tunggal; B cocok sebagai unit tapi bukan cermin B′; C cocok tematik (perintah ibadah memang titik tekan) tapi berbeda struktural; B′/A′ cocok pemisahannya, berbeda fungsinya; pusat cocok tematik, berbeda struktural.

### Usulan redaksi (menunggu putusan pengguna)

ModelNote kejujuran `filQuraysh` poin (1) kini dapat diperbarui — pemisahan 4a/4b **bukan lagi hanya inferensi HO**, ada dukungan akademik independen (Rozov 2022, hlm. 48–49). Keputusan itu diserahkan kepada pengguna, bukan diputuskan laporan ini.

### Yang masih menghalangi

1. PDF resmi di situs jurnal belum terperiksa — halaman artikel gagal di-fetch, perlu browser langsung untuk memeriksa tautan unduh/JS.
2. Diagram PNG Heavenly Order Substack tetap belum dibaca visual — prasyarat modelNote yang masih terbuka.
3. Tidak ada email ke penulis (sesuai larangan).

---

## 3. Yang tidak dilakukan

Tidak ada status model, standar, atau prototipe yang diubah. Tidak ada email ke penulis. Tidak ada draf entri §9A baru — tidak ada perubahan status yang diusulkan; dua usulan di atas murni redaksi modelNote dan menunggu putusan pengguna.
