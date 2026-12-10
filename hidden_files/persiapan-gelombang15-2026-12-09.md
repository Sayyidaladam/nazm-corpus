# Persiapan Gelombang 15 — Lab Geometri Al-Qur'an

**Tanggal:** 2026-12-09
**Status:** USULAN — riset + usulan saja. Bukan putusan validasi, bukan penerapan. Tidak ada butir §9A baru dalam laporan ini; tidak ada yang diklaim TERVALIDASI.
**Koordinator:** Koordinator Persiapan Gelombang 15 (subagen, sesi 2026-12-09)
**Dasar:** urutan paling efisien yang disetujui pengguna 2026-12-09 ("Jalankan semuanya dengan urutan paling efisien") — persiapan Gelombang 15 sebagai langkah terakhir sesudah sapuan klaim kedaluwarsa dan perburuan putaran kedua. Laporan ini merangkum kedua riset itu ke dalam inventaris DRAF.

---

## 0. Ringkasan eksekutif

Prototipe `prototipe-geometri-al-qur-an` saat ini: **204 model — 145 hijau (50 `validated` + 95 `validatedAttr`), 57 DRAF, 2 SEBAGIAN** (Nur 6/8, Mu'minun 5/8). Hero news: QS 71 (§9A 248) → QS 106 (§9A 247) → alaq (§9A 245) → Gelombang 13 → 12 → 11 → 10 → 9.

Inventaris 57 model DRAF (diekstrak dari berkas live, hanya-baca) direkonsiliasi persis dengan hero: **48 bersumber populer** (fungsi `draftReason`), **7 belum dibaca**, **2 DISPUTED** — dengan koreksi substantif yang sama seperti Gelombang 14: `kawthar` secara isi DISPUTED (atribusi Divine Speech diperselisihkan, ILL 3), sehingga pengelompokan substantifnya **pop 47 / unread 7 / disp 3** (§1.1).

**Temuan terpenting sesi ini — empat hal:**

1. **Perburuan putaran kedua (21 model tanpa jalur) menghasilkan 0 kandidat validasi P-01, tetapi 17 dari 21 model kini punya pembanding akademik baru yang dibaca penuh** (23 teks penuh baru + 2 resensi buku). Pembanding-pembanding itu sebagian besar justru *menolak* atau *berbeda* dari skema prototipe — nilainya sebagai saksi penyeimbang/penolak yang perlu dicatat, bukan sebagai jalan naik. Empat model tetap tanpa temuan baru: `maarijHO`, `saffKiradoh`, `kawthar`, dan paralel `mursalatHO` (untuk varian Abid QS 112, "pembanding"-nya — MIDEO 2004 — adalah verifikasi ulang atas bacaan 2026-12-01, bukan sumber baru; lihat §3.1).
2. **Bonus di luar 21 model: QS 85 kini punya dua saksi independen yang sepakat pada pusat 10–11** — Robinson 2003 (hlm. 141–142) + Cuypers 2001 (AnIsl 35: 1–9 / 10–11 / 12–22) — berbeda dari kedua model HO di prototipe. Ini satu-satunya temuan putaran kedua yang membuka kemungkinan revisi bermakna, dan putusannya ada di tangan pengguna (bergabung dengan putusan QS 85/73/18 yang tertunda).
3. **Dua koreksi lama terselesaikan.** (a) "Cuypers MIDEO 2004 menolak kiasmus QS 112" kini **TERVERIFIKASI dari teks artikel** (dibaca penuh, salinan almuslih.org, 2.273 baris; lab ternyata sudah membacanya penuh 2026-12-01 — putaran 1 melewatkannya). Kondisi peninjauan pada modelNote `ikhlas` butir (1) kini terpenuhi. (b) Label "W–AK" **terselesaikan** — berasal dari penulis Heavenly Order sendiri (Part 4, 2025-06-13 + Part 5, 2025-06-20, keduanya dibaca teks penuh), bukan label internal prototipe.
4. **Sapuan klaim kedaluwarsa (204 model) menemukan 12 perbaikan redaksi murni (A1–A12, semuanya terverifikasi live) dan 8 kelompok yang butuh putusan lab (B1–B8).** Delapan dari 12 perbaikan menyentuh model DRAF; sisanya menyentuh model hijau. Tidak satu pun mengubah makna validasi — tetapi semuanya menunggu persetujuan pengguna sebelum diterapkan.

**Usulan cakupan Gelombang 15 (satu hari kerja, pola Gelombang 11/12/13/14) — dicatat jujur bahwa gelombang ini tipis dan sebagian besar berupa putusan, bukan riset baru:**

| # | Butir | Jenis | Dampak bila disetujui pengguna |
|---|-------|-------|-------------------------------|
| 1 | Sapuan redaksi A1–A12 (12 butir) + koreksi dossier QS 106 (hlm. 114 → 258–261) | Perbaikan teks/dokumentasi (bukan validasi) | Hero tetap 145/57 |
| 2 | Paket putusan lab: QS 34, QS 85 (×3 model), QS 73, QS 18, ikhlas Varian 2, B1–B8 | Pertanyaan + penerapan hasil putusan | Tergantung putusan — lihat §6.2; **tidak ada kenaikan hero yang dapat dijanjikan** |
| 3 (kondisional) | `mursalatUIN` — hanya bila penulis membalas dengan BAB IV | Verifikasi + pembukuan | Hero 145 → **146**; DRAF 57 → **56** |
| 4 (opsional) | Riset lanjutan jalur terbuka putaran 2 (tanpa ILL) | Riset | — (menyiapkan gelombang berikut) |

**Tidak ada butir validasi/riset dengan dampak hero yang pasti di dalam Gelombang 15** selain Butir 3 yang kondisional pada balasan penulis. Bila pengguna menyetujui Butir 1 saja, hero tidak berubah — dan itu temuan yang benar, bukan kegagalan: 57 DRAF yang tersisa semuanya menunggu sumber primer (ILL, ditunda pengguna), putusan pengguna atas sengketa/skema, atau balasan penulis.

---

## 1. Inventaris 57 model DRAF

### 1.1 Metode

- Sumber: berkas live prototipe `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` (6.522.217 byte, build 2026-12-10 03:31 UTC — sudah memuat perbaikan sisa Indonesia EN/AR), literal `RING_MODELS` diekstrak dengan pemindai sadar-string lalu diparse dengan Node (parser JS asli). Hanya-baca; tidak ada yang diedit.
- Aturan penghitungan mengikuti logika `renderValSummary` prototipe: `validated`/`validatedAttr` = hijau; `mixed` = SEBAGIAN; tanpa `mapStatus` (atau `mapStatus: "draft"`) = DRAF.
- Klasifikasi alasan memakai fungsi `draftReason` prototipe yang direplikasi persis (hay = `MODEL_NAMES[k]` + `source` id/en; `disp` bila mengandung DIPERSELISIHKAN/DISENGKETAKAN/DISPUTED; `pop` bila mengandung Heavenly Order/AyahGuide/QuranClub/QuranCodex; selebihnya `unread`).
- Rekonsiliasi: **204 model = 145 hijau (50 `validated` + 95 `validatedAttr`) + 57 DRAF + 2 SEBAGIAN** — cocok persis dengan hero. SEBAGIAN: `nur`, `muminun` (keduanya `mixed`).
- Perbandingan dengan Gelombang 14 (59 DRAF): dua model keluar — `quraysh` (§9A 247) dan `nuh` (§9A 248), keduanya ke `validatedAttr`. Kelompok alasan: pop 50 → **48**, unread 7 → **7**, disp 2 → **2**.
- Koreksi substantif (lanjutan Gelombang 14 §1.1): `kawthar` — masukan fungsi (`MODEL_NAMES` "Al-Kawthar (108) — Heavenly Order (DRAF)" + sumber HO) tidak mengandung kata DISPUTED, sehingga fungsi mengembalikannya `pop`. Secara isi ia DISPUTED (atribusi Divine Speech DIPERSELISIHKAN; ILL 3). **Angka fungsi (pop 48 / unread 7 / disp 2) adalah yang tampil di ringkasan Bagian 4 prototipe; angka substantif (pop 47 / unread 7 / disp 3) adalah yang benar secara isi.** Laporan ini memakai angka fungsi untuk rekonsiliasi UI dan angka substantif untuk peringkat (§1.3, Lampiran A).

### 1.2 Daftar 57 kunci DRAF

`kahf`, `maryamNeuwirth`, `maryamHO`, `maryamCZ`, `maryamZakaria`, `maryamYahyaHO`, `mulk`, `qasas`, `ahzab1`, `ahzabWak`, `ahzabBattle`, `ahzabKeluarga`, `qalamAyahGuide`, `haqqah`, `maarij`, `maarijHO`, `nuhHO`, `jinn`, `muzzammil`, `muddaththir`, `qiyamah`, `hadid`, `hadidS2`, `hadidS3`, `hadidMini`, `insan`, `dukhan`, `saba`, `burujAyahGuide`, `burujHO`, `burujHOSummary`, `shams`, `naba`, `abasa`, `zalzalah`, `maun`, `kawthar`, `kafirun`, `nasr`, `masad`, `saff`, `saffKiradoh`, `mursalat`, `mursalatUIN`, `mursalatHO`, `sajdah`, `adiyatHO`, `takathurHO`, `asrHO`, `humazahHO`, `fil`, `filQuraysh`, `ikhlas`, `ikhlasHO`, `ikhlasCuypers`, `falaq`, `falaqHO`.

Tabel lengkap per model (kunci, QS, alasan, penghambat, langkah berikut) ada di **Lampiran A**.

### 1.3 Kelompok alasan DRAF

**A. Populer — 48 model (fungsi); 47 secara substantif.** Sumber satu-satunya Heavenly Order / AyahGuide / QuranClub / QuranCodex (atau varian HO dari model utama yang sudah tervalidasi). Menurut K4 (§9), sumber populer saja **tidak cukup untuk TERVALIDASI**. Model-model ini tidak bisa naik tanpa sumber primer (artikel peer-review yang dibaca penuh) atau klasik (al-Biqa'i / al-Suyuti / al-Zarkasyi dari primer) yang mendukung skemanya. Daftar: `kahf`, `maryamHO`, `maryamZakaria`, `maryamYahyaHO`, `qasas`, `ahzab1`, `ahzabWak`, `ahzabBattle`, `ahzabKeluarga`, `qalamAyahGuide`, `maarij`, `maarijHO`, `nuhHO`, `jinn`, `muzzammil`, `qiyamah`, `hadid`, `hadidS2`, `hadidS3`, `hadidMini`, `insan`, `dukhan`, `saba`, `burujAyahGuide`, `burujHO`, `burujHOSummary`, `naba`, `abasa`, `maun`, `kafirun`, `nasr`, `masad`, `saff`, `saffKiradoh`, `mursalat`, `mursalatHO`, `sajdah`, `adiyatHO`, `takathurHO`, `asrHO`, `humazahHO`, `fil`, `filQuraysh`, `ikhlas`, `ikhlasHO`, `falaq`, `falaqHO`, dan `kawthar` (fungsi; secara substantif pindah ke kelompok C).

Catatan: seperti di Gelombang 13/14, beberapa model pop adalah *varian* dari model utama yang sudah hijau (`qalamAyahGuide` dari `qalam`; `burujAyahGuide`/`burujHO`/`burujHOSummary` dari `buruj`; `ahzab1`/`ahzabWak`/`ahzabBattle`/`ahzabKeluarga` dari `ahzab2` Kiradoh; `adiyatHO`/`takathurHO`/`asrHO`/`humazahHO` dari model Cuypers yang sudah tervalidasi; `nuhHO` dari `nuh` yang kini `validatedAttr`). Varian-varian itu tetap DRAF karena sumbernya populer — benar sebagai DRAF, bukan kekeliruan pembukuan. **Pengecualian yang perlu dicatat:** `maarij` (model linear 4 tahap, bukan cincin) kini punya pembanding batas yang cocok persis dari Islahi + Neuwirth — lihat §3.3; apakah itu membuka jalan kenaikan adalah pertanyaan lab (Bukan kandidat P-01 menurut perburuan).

**B. Belum dibaca — 7 model** (label `draftReason`): `maryamNeuwirth`, `maryamCZ`, `haqqah`, `muddaththir`, `shams`, `mursalatUIN`, `ikhlasCuypers`. **Koreksi atas label ini (lanjutan Gelombang 14 §1.3B): hanya 2 yang benar-benar belum dibaca** — `maryamNeuwirth` (ILL 5) dan `maryamCZ` (ILL 6). Sisanya: `haqqah` dan `muddaththir` sudah dibaca penuh dari primer (tetapi punya duplikat tervalidasi — §2.1–§2.2 Gelombang 14); `shams` sudah dibaca sebagian (hanya pusat 9–10 tervalidasi; pembagian luar terblokir ILL 2/12); `mursalatUIN` menunggu balasan penulis (email terkirim 2026-12-08 21:32 PST; §5 Butir 3); `ikhlasCuypers` sudah dibaca penuh dari salinan almuslih.org tetapi provenansinya belum terverifikasi (ILL 11 tetap berdiri untuk salinan penerbit — dan penolakan kiasmusnya kini terverifikasi, §2).

**C. DISPUTED — 2 model (fungsi); 3 secara substantif:** `mulk` (pusat DISPUTED, 4 kandidat, §9A 41), `zalzalah` (pusat QS 99 DISPUTED — HO 4–6 vs AyahGuide ay. 5 vs Quran Architecture linear; §9A 51), dan `kawthar` (atribusi Divine Speech DIPERSELISIHKAN; skema dari HO; Quran Architecture mengonfirmasi pembagian per-ayat 1/2/3; rute primer Divine Speech Bab 12 = ILL 3).

---

## 2. Yang berubah sejak persiapan Gelombang 14

| Perubahan | Dampak |
|---|---|
| `quraysh` → `validatedAttr` (§9A 247, disetujui 2026-12-09) | DRAF 59 → 58. Cuypers 2015 hlm. 84–85 dibaca langsung (bukan hlm. 30 — cat. kaki 29 Asnawi & Idri salah nomor halaman); Asnawi & Idri 2020 hlm. 130 (DOI 10.24014/Jush.v28i2.9898) sebagai saksi peer-review. |
| `nuh` → `validatedAttr` (§9A 248, disetujui 2026-12-09) | DRAF 58 → 57. Ariansyah, Asnawi & Suharto 2025 (DOI 10.21009/JSQ.21.1.02), pusat 13–20 identik; dua selisih batas dalam + logika pasangan dicatat jujur di modelNote. |
| Perbaikan redaksi §9A 249 (disetujui 2026-12-09) | Paragraf pembanding `qiyamahSRA` + butir (1) `filQuraysh` (dukungan Rozov 2022 atas pemisahan 106:4). Tidak ada perubahan hero. |
| Perbaikan sisa Indonesia EN/AR (disetujui 2026-12-09 19:29 PST) | Label segmen Fatihah trilingual via `L()`; lencana Layer 5 mengikuti bahasa; "QS 84 Al-Inshiqaq"; kunci aria `mmRingAria`/`switcherAria`. Hero tetap 204/145/57/2; tanpa kepala stat1. Tautan publik masih melayani versi sebelum perbaikan — re-share menunggu permintaan pengguna. |
| "Cuypers MIDEO 2004 menolak kiasmus QS 112" TER VERIFIKASI | Mengoreksi putaran 1 + baris MEMORY.md lama. Dibaca penuh (salinan almuslih.org, 2.273 baris); lab sudah membacanya penuh 2026-12-01 (payload 117–127). Caveat: salinan pihak ketiga, provenance belum terverifikasi; ILL 11 tetap berlaku untuk salinan penerbit. Kondisi peninjauan modelNote `ikhlas` butir (1) kini terpenuhi. |
| Label "W–AK" TERSELESAIKAN | Berasal dari penulis Heavenly Order sendiri (Part 4, 2025-06-13 + Part 5, 2025-06-20, keduanya dibaca teks penuh). Bukan label internal prototipe. |
| "(Cuypers, 2018, hlm. 114)" | 0 kemunculan di seluruh 171 modelNote data dasar (sweep §4) — kutipan salah itu hanya hidup di dossier QS 106. Perbaikannya (→ hlm. 258–261) masih tertunda; diusulkan sebagai butir dokumentasi Gelombang 15 (§6 Butir 1). |

---

## 3. Dampak perburuan putaran kedua per model DRAF

Perburuan putaran kedua (`hidden_files/perburuan-sumber-primer-putaran2-2026-12-09.md`, 5 laporan tim) mencari sumber primer/akademik yang bisa dibaca penuh dan gratis untuk 21 model DRAF yang pada perburuan pertama tidak menemukan jalur sama sekali — memakai jalur berbeda (disertasi/tesis, artikel Arab/Persia, buku archive.org/Google Books, basis data lain). **Hasil: 0 kandidat validasi P-01; 17 dari 21 model mendapat ≥1 pembanding akademik baru dibaca penuh (23 teks penuh baru + 2 resensi buku).**

### 3.1 Catatan hitungan — nuansa yang perlu dijaga

Tabel rekap perburuan menandai 17 baris **P** (pembanding) dan 4 baris **T** (tidak ditemukan: `maarijHO`, `saffKiradoh`, `mursalatHO`, `kawthar`). Ringkasan eksekutif perburuan menyebut "4 tanpa sumber akademik baru sama sekali (Ma'arijHO, saffKiradoh, Kawthar 108, Abid QS 112)" — selisih satu nama itu dijelaskan di dalam laporan: untuk varian Abid QS 112, "pembanding"-nya (MIDEO 2004) adalah **verifikasi ulang atas bacaan 2026-12-01, bukan sumber baru**. Laporan ini memakai kedua rumusan itu apa adanya: 17 pembanding baru; tanpa temuan baru sama sekali: `maarijHO`, `saffKiradoh`, `mursalatHO`, `kawthar` — ditambah catatan bahwa varian Abid tidak mendapat sumber *baru* (verifikasi, bukan temuan).

### 3.2 Tabel dampak — 21 model yang diburu (semuanya masih DRAF)

| # | Model | Pembanding baru (dibaca penuh) | Kecocokan | Arti untuk Gelombang 15 |
|---|---|---|---|---|
| 1 | `qasas` (QS 28) | Boutoumi & Belhennich 2023 (munasabah Arab, OA) | B — koherensi awal↔akhir, tanpa tripartit/pusat | Saksi penyeimbang; bukan jalan naik |
| 2 | `ahzab1` (QS 33 Skema 1) | Hokmabadi dkk. 2019 (Persia, OA) — 10 siyaq linier | B — banyak rentang luar cocok, tanpa klaim cermin | Saksi penyeimbang |
| 3 | `ahzabWak` (QS 33 W–AK) | Hokmabadi 2019 + HO Part 4–5 (label terlacak) | B — AK/AK′ 41–44 = dua topik siyaq 5, bukan pasangan pusat; belah klausa 1a/1b, 73a/73b tidak didukung | Label terselesaikan (§2); skema tetap tidak didukung |
| 4 | `ahzabBattle` (QS 33 9–27) | Hokmabadi 2019 (siyaq 2 = 9–27 persis, linier) | B — pusat ay. 21 tidak didukung | Saksi penyeimbang; B8: Aram & Teimoori 2024 (ay. 21 awal bab baru) |
| 5 | `ahzabKeluarga` (QS 33 53–59) | Hokmabadi 2019 (siyaq 8 = 53–58) | **X — batas luar DITOLAK** (ay. 59 memulai siyaq 9) | Satu-satunya penolakan batas luar eksplisit di putaran ini — putusan: perbaiki batas di modelNote atau tahan |
| 6 | `maarij` (QS 70 linear) | Neuwirth 2022 Vol. 1 (Q 70, via Scribd) + Islahi QS 70 | **C — batas COCOK PERSIS** (Islahi 1–7/8–18/19–35/36–44); Neuwirth tripartit I 1–7/II 8–35/III 36–44 | Lihat §3.3 — pertanyaan lab, bukan kandidat P-01 |
| 7 | `maarijHO` (QS 70 cermin) | — (tidak ada sumber akademik sama sekali) | B — Neuwirth justru berbeda (tanpa cermin tingkat surah; belahan HO 4\|5 bertentangan dengan kesatuan I = 1–7) | Tanpa jalur |
| 8 | `saff` (QS 61 AG) | Esmaeili Sadrabadi 2025 (Persia, OA, peer-review) — dua siyaq 1–9/10–14 | B — poros AG D 7–9 jatuh di dalam siyaq 1, tidak mendukung pusat 7–9 | Saksi penyeimbang; Robinson Bab 13 §13.3 mengonfirmasi lapisan pasangan `saffIslahi` (bukan cincin) |
| 9 | `saffKiradoh` (QS 61 HO/Kiradoh) | — (tidak ada sumber akademik sama sekali) | – | Tanpa jalur |
| 10 | `insan` (QS 76 HO) | Nassaj & Esmaeili-zadeh 2011 (Persia, OA, peer-review) — 4 bagian 1–4/5–22/23–28/29–31 | **C-batas / B-bentuk — semua batas cincin HO cocok persis, tetapi linear, bukan cincin** | Pembanding batas terkuat putaran ini; Neuwirth Vol. 2.1 (2024) bab Q 76 berbayar — kandidat ILL baru |
| 11 | `dukhan` (QS 44 AG) | Dye & Azaiez 2016, *Qur'an Seminar Commentary* QS 36 (OA) — Q 44:43–57 *"composé de manière spéculaire"* | B-sebagian — cermin parsial 43–49↔50–57; jahitan 49\|50 vs AG 50\|51 (beda 1 ayat) | Saksi sebagian; QA QS 44 berhimpit persis dengan 7 segmen AG (linear/populer) |
| 12 | `naba` (QS 78 HO) | Nazari & Zarei 2026 (Persia, OA, peer-review); Robinson 2003 + Neuwirth 2019 | B — tripartit 1–5/6–16/17–40, **dua saksi independen**, bukan cincin | Saksi penyeimbang kuat; Robinson Bab 8 belum terbaca — kandidat ILL |
| 13 | `abasa` (QS 80 HO) | Mir 1986 (Islahi, batas cocok persis, sekuensial); IslamicNeekah 2023 (cermin 6/6 identik, populer, tidak independen) | C-batas / B-bentuk | Putusan pencatatan (B8 / round-2 Q3): apakah cermin IslamicNeekah + batas QA dicatat sebagai pembanding populer |
| 14 | `mursalat` (QS 77 AG) | Jumaa & al-Saadoun (Arab, OA — tanasub, tanpa skema makro) | B — semua batas AG jatuh persis pada batas refrain Islahi; QA berhimpit persis dengan 7 segmen AG | Saksi batas; tesis UIN sengaja tidak dipakai (rute terpisah) |
| 15 | `mursalatHO` (QS 77 paralel) | — (tidak ada sumber paralel baru) | – | Tanpa jalur baru |
| 16 | `maun` (QS 107 HO) | Cuypers 2015 hlm. 98–99 (dibaca penuh) | B-sebagian — korespondensi hanya antar final terms (ay. 3 ↔ ay. 7); mendukung sebagian pasangan B↔B′, bukan A↔A′ | Saksi sebagian; B8: seminar IDEO 2014 (dua bagian 1–3/4–7) |
| 17 | `kawthar` (QS 108 HO) | — (tidak ada sumber akademik baru sama sekali) | – | Tanpa jalur; Islahi sekuensial (tanpa klaim pusat ay. 2); Cuypers 2015: QS 108 0×; *Divine Speech* teks penuh gratis tidak ditemukan |
| 18 | `nasr` (QS 110 HO) | Al-Otaibi 2022 (Taiz, OA, via Academia) — dua bagian 1–2/3 | B — bukan cincin berpusat ay. 2; Islahi: ay. 2 penjelasan ay. 1 | Saksi penyeimbang; al-Saʿīd 2020 teks penuh belum ditemukan |
| 19 | `masad` (QS 111 HO) | Islahi QS 111 (dibaca penuh) — dua bagian 1–2/3–5 | B — ay. 3 pembuka bagian kedua, bukan pusat cincin | Saksi penyeimbang; Fikriyah & Qalyubi 2020 teks penuh belum terbaca |
| 20 | `fil` (QS 105 HO) | Cuypers 2015 hlm. 98 (dibaca penuh) — dua segmen 1–2/3–5 | **B — ay. 2 anggota akhir segmen 1, BUKAN pusat cincin** (korespondensi 2↔5) | Saksi penyeimbang kuat; MIDEO 23 (ILL 10) tetap tanpa teks penuh gratis; B8: seminar IDEO 2014 |
| 21 | `ikhlas` (QS 112 Varian 2 Abid) | Cuypers MIDEO 2004 (verifikasi ulang — lihat §3.1); Darraji & al-Badri 2025 (Arab, IASJ; "حلقة" = 0) | **X — Cuypers menolak kiasmus** ("nous ne la retiendrons pas"); dua segmen paralel bimember 1–2/3–4, bingkai 1↔4 | Kondisi peninjauan modelNote butir (1) terpenuhi — putusan pengguna (§5) |

**Temuan bonus di luar 21 model — QS 85:** Robinson, *Discovering the Qur'an* (2003), hlm. 141–142 + cat. kaki 11: *"Surah 85 exhibits a symmetrical or chiastic structure, in which the centre-piece is the eschatological diptych…"* — skema 22 bagian, **pusat ay. 10–11**, cocok dengan Cuypers 2001 (AnIsl 35: 1–9 / 10–11 / 12–22), berbeda dari kedua model HO (`burujHO` cermin tanpa pusat; `burujHOSummary` dua pusat 12 dan 13) dan dari `burujAyahGuide` (AG). Dua saksi akademik independen sepakat di pusat 10–11 → kandidat tinjauan model QS 85 (putusan lab yang masih tertunda; §5).

**Temuan lintas model — pola Quran Architecture (QA):** batas tahap QA berhimpit persis dengan segmen prototipe pada QS 44, 77, 78, 80 (dan QS 110) — linear/populer, bukan validasi; apakah QA menurunkan tahapnya dari HO/AG atau dari sumber yang sama **belum terverifikasi**. Putusan pencatatannya adalah round-2 Q3 / sweep B8 (§5).

### 3.3 Satu pertanyaan lab baru — `maarij` (QS 70 linear 4 tahap)

Model `maarij` bukan cincin, melainkan model linear 4 tahap (1–7 / 8–18 / 19–35 / 36–44). Perburuan putaran kedua menemukan pembagian Islahi QS 70 **cocok persis** dengan keempat tahap itu — dan pembagian Islahi ini **belum tercatat di modelNote** (yang hanya menyebut maqsud al-Biqa'i). Neuwirth 2022 (tripartit I 1–7 / II 8–35 / III 36–44) mengonfirmasi batas luarnya. Bonus Neuwirth: katalog kebajikan 22–35 disajikan palindromik — pembanding baru untuk cincin-mikro AG 22–34, tetapi berbeda (tanpa pusat tunggal).

**Ini dicatat sebagai pertanyaan lab, bukan kandidat validasi.** Perburuan menilai `maarij` "TIDAK (bukan cincin)" untuk P-01 — P-01/§9A 39 dirumuskan untuk skema cincin/cermin. Apakah pembagian sekuensial yang dikonfirmasi Islahi + Neuwirth mendukung kenaikan `maarij` (model linear) adalah putusan ambang yang belum pernah diputus lab. Gelombang 15 tidak mengusulkan kenaikan ini; ia hanya mencatat pertanyaannya agar tidak hilang. Bila pengguna ingin mengejarnya, langkahnya adalah: (a) putusan ambang untuk model linear, (b) pencatatan pembagian Islahi di modelNote, (c) penilaian atas salinan Scribd Neuwirth (pihak ketiga; ILL salinan penerbit tetap berlaku).

### 3.4 Model DRAF yang TIDAK tercakup putaran kedua (36 model)

`kahf`, `maryamNeuwirth`, `maryamHO`, `maryamCZ`, `maryamZakaria`, `maryamYahyaHO`, `mulk`, `qalamAyahGuide`, `haqqah`, `nuhHO`, `jinn`, `muzzammil`, `muddaththir`, `qiyamah`, `hadid`, `hadidS2`, `hadidS3`, `hadidMini`, `saba`, `burujAyahGuide`, `burujHO`, `burujHOSummary`, `shams`, `zalzalah`, `kafirun`, `mursalatUIN`, `sajdah`, `adiyatHO`, `takathurHO`, `asrHO`, `humazahHO`, `filQuraysh`, `ikhlasHO`, `ikhlasCuypers`, `falaq`, `falaqHO` — 36 model (57 − 21 yang diburu = 36; terhitung ulang dari daftar §1.2). Status mereka mengikuti perburuan putaran pertama + dokumentasi AyahGuide QS 34/71/68 + ILL (Lampiran A/B). Tidak ada yang mendapat kandidat P-01 dari sumber-sumber itu. Khusus: `saba`, `burujAyahGuide`/`burujHO`/`burujHOSummary`, `qiyamah`, `filQuraysh`, `jinn`, `kafirun`, `falaq`, dan `ikhlasCuypers` memang sudah punya pembanding/temuan dari putaran pertama atau dokumentasi AG — lihat Lampiran A per model.

---

## 4. Dampak sweep klaim kedaluwarsa modelNote

Sweep (`hidden_files/audit-klaim-kedaluwarsa-modelnote-2026-12-09.md`): 171 model diaudit teks penuh (ID/EN/AR) dari data dasar 2 Des 2026 + 33 model baru disapu pola; roster live terverifikasi 204 kunci; hero berhitung tepat. **Pelajaran metode yang dicatat sweep dan diteruskan ke sini:** dua klaim "tidak ditemukan" inspeksi (V1 `alaqCuypers`, V2 `sajdahIslahi`) terbukti salah oleh V3/V4 — pencarian berbasis offset tanpa grep melewatkan kunci. Inventaris §1 laporan ini tidak memakai metode itu (parser + eval literal, rekonsiliasi 204 persis), sehingga tidak mewarisi kelemahan tersebut.

### 4.1 Perbaikan redaksi murni A1–A12 (semuanya terverifikasi live; menunggu persetujuan pengguna)

| # | Model | Status model | Isi perbaikan |
|---|---|---|---|
| A1 | `alaqCuypers` | hijau (`validated`) | Pembuka "MASUK PROTOTIPE sebagai varian DRAF" → "TERVALIDASI (atribusi; skema tetap DRAF)…". Terlewat sapuan Gelombang 14. |
| A2 | `alaq` | hijau (`validatedAttr`) | Varian Zellentin "DITAHAN — menunggu keputusan" → "TIDAK dimasukkan — keputusan pengguna 2026-12-01 (§9A 19)". |
| A3 | `ikhlas` + `ikhlasHO` | DRAF | "Cuypers 2004 belum dibaca" → sudah dibaca penuh (§9A 108/123; terverifikasi 2026-12-09) dan menolak kiasmus QS 112 — peninjauan varian menunggu keputusan pengguna. Field `source` kedua model juga masih "not yet read". |
| A4 | `hadid` + `hadidS2` + `hadidS3` | DRAF | Hapus al-Biqa'i dari daftar "BELUM TERBACA" (sudah terbaca; §9A 142 mengutip 57:16). Archer + Abdel Haleem tetap belum terbaca. |
| A5 | `dhariyatSra` | hijau (`validatedAttr`) | "(2) PDF jurnal asli TETAP 404" [ID saja] → selaraskan dengan paragraf akhir catatan ("TIDAK TERKONFIRMASI… jangan diulangi"). EN/AR sudah benar. |
| A6 | `laylIslahi` | hijau (`validatedAttr`) | "Cuypers AI 34 tetap belum dibaca" → sudah dibaca penuh (§9A 82). |
| A7 | `maryamNeuwirth` | DRAF | (i) cincin Yahya "diagram belum terbaca" → sudah dibaca visual 2026-12-01, model tersendiri `maryamYahyaHO`; (ii) inventaris "tiga varian DRAF" → empat (+ `maryamAbdelHaleem`, validatedAttr §9A 111) dan dua sub-model cincin (+ Yahya). |
| A8 | `muzzammil` | DRAF | Varian SRA "TIDAK dimasukkan sebagai model" → sudah dimasukkan sebagai `muzzammilSRA` (§9A 128; atribusi TERVALIDASI §9A 132). |
| A9 | `qalamAyahGuide` | DRAF | Ay. 34 "disengketakan TIGA ARAH" tanpa kualifikasi → tambahkan pembaruan Tim C (§9A 79): bukan lagi tiga arah seimbang; klaim pusat E=34 kini hanya milik makro HO. |
| A10 | `saba` | DRAF | "Tidak ada pembanding akademik independen" → Alinejad Omran 2020 ada, skema BERBEDA (pusat 22–30); ambiguitas batas B′/A′ (prosa 40–42 vs tabel 40–45; hanya ay. 43–45 disengketakan). |
| A11 | `sajdah` | DRAF | "Tidak ada pembanding akademik independen" → O'Connor 2021 (BRIIFS 16, dibaca penuh) ada — membahas cincin Ernst + tripartit Neuwirth tetapi MENOLAK mengusulkan cincin QS 32. |
| A12 | `takathurHO` | DRAF | Tambahkan: Cuypers 1999 §1.4 menolak cincin tingkat-surah QS 102 (§9A 105); korespondensi 5↔7 adalah hukum keempat Lund, bukan pusat tingkat-surah (sudah ada pada model utama `takathur`). |

**Catatan penerapan:** untuk A4–A12, teks lama EN/AR belum tertangkap verbatim — usulan ID lengkap, EN draf, AR "perlu dirumuskan koordinator" (tidak ada terjemahan Arab yang dikarang dalam sweep). Tim penerapan Gelombang 15 harus merumuskan AR dari kosakata yang sudah mapan di prototipe; bila satu frasa tidak dapat dirumuskan dengan aman, laporkan sebagai sisa, jangan dikarang. Catatan sampingan sweep §6 yang relevan untuk tim penerapan: `dhariyatSra` `modelNote.en` tampak dimulai di tengah teks (kemungkinan terpotong — perlu diperiksa builder); pembaruan Tim C model utama `qalam` hanya ada dalam ID (kesenjangan trilingual); `infitarIslahi` menulis 'Analysis of the Sarah' (kemungkinan salah ketik "Surah" — belum terverifikasi terhadap teks Islahi QS 82, jangan dikoreksi sebelum dicek).

### 4.2 Kelompok butuh putusan lab B1–B8 (dari sweep; diringkas — rincian penuh di laporan sweep)

| # | Kelompok | Model terkait | Putusan yang diminta |
|---|---|---|---|
| B1 | Keluarga "cetakan resmi" (13 model, satu putusan) | `sabaIslahi`, `sajdahIslahi`, `saffIslahi`, `tariqIslahi`, `shamsAlsulaimi`, `infitarIslahi`, `inshiqaqIslahi`, `laylIslahi`, `naziatIslahi`, `qiyamahIslahi`, `muzzammilIslahi`, `maarijIslahi`, `alaIslahi` — semuanya hijau | Bukan teks basi: ke-13 terjemahan itu diiris ulang dari model cincin sumber berstatus DRAF, sedangkan model yang diiris verbatim dari Kemenag/Saheeh tercatat "terverifikasi". Putusan: (i) pertahankan DRAF karena "cetakan resmi" = cetakan fisik, atau (ii) selaraskan ke "terverifikasi terhadap acuan Kemenag 2019/Saheeh; verifikasi ke cetakan fisik masih menunggu". **Jangan diubah sebelum putusan.** |
| B2 | `muddaththir` | DRAF | "Skema AXA′ TERVALIDASI sebagai atribusi Cuypers dkk. (hlm. 3)" di tengah catatan yang dibuka dan ditutup DRAF; §9A 113 membiarkan modelNote tak tersentuh. Putusan redaksi. |
| B3 | `mutaffifinIslahi` | hijau | "TIDAK BERUBAH: model DRAF QS 83 tetap DRAF" ambigu — yang tetap DRAF adalah skemanya (`mutaffifin` naik §9A 88). Usulan arah: "skema `mutaffifin` tetap DRAF". |
| B4 | `alaqCuypers` | hijau (`validated`) | `mapStatus: "validated"` penuh vs catatan "skema tetap DRAF"; saudara `alaq` memakai `"validatedAttr"`. Putusan mapStatus — menyangkut hitungan hero (50 vs 95); **jangan diubah diam-diam**. |
| B5 | `mursalatUIN` | DRAF (tanpa `mapStatus`) | Satu-satunya model tanpa field `mapStatus` (inspeksi roster). Putusan: beri `mapStatus: draft` atau biarkan tanpa field. |
| B6 | `saba` | DRAF | Putusan skema pasca-Alinejad (revisi vs pertahankan AG sebagai varian DRAF; konfirmasi pembaca Persia atas ay. 43–45 masih penghambat). Sama dengan §5 butir 1. |
| B7 | `ikhlas` / `ikhlasCuypers` | DRAF | Peninjauan Varian 2 (kondisi terpenuhi); apakah Dockrat 2020 dicatat sebagai pembanding; caveat provenance salinan almuslih.org (ILL 11 tetap berlaku). Sama dengan §5 butir 5. |
| B8 | Pembanding baru belum tercatat | `fil`, `falaq`, `filQuraysh`, `kahf`, `jinn`, `kafirun`, `maun`, `maryamCZ`/`maryamZakaria`/`maryamYahyaHO`, `ahzabBattle`, `sajdah` | Putusan pencatatan per model (lihat Lampiran A). Berdasarkan teks data dasar 2 Des; belum diverifikasi ulang live per model — bila teks live sudah memuatnya, butir gugur. |

---

## 5. Register putusan pengguna yang tertunda (penghambat, bukan butir riset)

| # | Putusan | Model terkait | Bukti yang sudah ada | Yang masih menghambat |
|---|---|---|---|---|
| 1 | **QS 34 Saba'** — revisi mengikuti Alinejad vs pertahankan AG sebagai varian DRAF | `saba` | Alinejad 2020 dibaca langsung; pusat 22–30 vs AG 15–21 (beda total); A identik 1–9; baca-ulang 2026-12-09: B′/A′ ambigu (prosa 40–42 vs tabel 40–45; 3 saksi vs 1 baris tabel memihak prosa); dalam pembacaan prosa, A′ cocok persis dengan AG (43–54) | Konfirmasi pembaca Persia atas ay. 43–45; pertanyaan ambang: apakah artikel Persia memenuhi P-01/§9A 39 (yang dirumuskan untuk artikel SRA Indonesia) |
| 2 | **QS 85 Buruj** — revisi mengikuti pusat 10–11 vs pertahankan HO sebagai varian DRAF | `burujAyahGuide`, `burujHO`, `burujHOSummary` | Robinson 2003 hlm. 141–142 + Cuypers 2001 AnIsl 35 (1–9/10–11/12–22) sepakat pusat 10–11; berbeda dari kedua model HO | Putusan revisi itu sendiri; bila revisi disetujui, penilaian lab apakah skema hasil revisi cocok persis dengan Cuypers/Robinson (bukan janji kenaikan hero) |
| 3 | **QS 73 Muzzammil** — revisi mengikuti SRA vs pertahankan HO | `muzzammil` | Asnawi dkk. 2025 (SRA, peer-review, dibaca penuh): pusat Piece 3–4 (12–19) vs HO A 1–8/B 9–19/A′ 20; varian SRA sudah masuk sebagai `muzzammilSRA` (validated) | Putusan revisi itu sendiri |
| 4 | **QS 18 Kahf** — revisi mengikuti Ja'faruddin vs pertahankan HO | `kahf` | Ja'faruddin, Chen & Khaerati 2021 (J. Phys. Conf. Ser. 1899:012093, OA): 9 kelompok, pusat 47–59 (ay. 54–55) vs HO 60–82; pasangan luar 1–8 ↔ 100–110 cocok dengan bingkai Kahf yang sudah tervalidasi | Sumber lemah: prosiding konferensi jurnal fisika, metode karangan penulis, kritik PubPeer, salah ketik internal — pertanyaan ambang P-01 |
| 5 | **Ikhlas Varian 2** — turunkan/tandai vs pertahankan sebagai DRAF dengan catatan penolakan | `ikhlas` (varian Abid), `ikhlasCuypers` | MIDEO 2004 terverifikasi menolak kiasmus (A3/B7); tidak ada publikasi akademik Omer Abid; Darraji & al-Badri 2025 hanya mendukung bingkai 1↔4 | Putusan peninjauan itu sendiri; caveat provenance salinan almuslih.org |
| 6 | **B1 — keluarga "cetakan resmi"** | 13 model Islahi hijau (§4.2) | Pola provenance terverifikasi (iris ulang dari model DRAF vs iris verbatim Kemenag/Saheeh) | Putusan makna "cetakan resmi" (fisik vs acuan per-ayat) |
| 7 | **B2–B5 — putusan redaksi/mapStatus** | `muddaththir`, `mutaffifinIslahi`, `alaqCuypers`, `mursalatUIN` | Lihat §4.2 | Masing-masing satu putusan kecil; B4 menyangkut hitungan hero |
| 8 | **B8 + Q3 putaran 2 — pencatatan pembanding** | `fil`, `falaq`, `filQuraysh`, `kahf`, `jinn`, `kafirun`, `maun`, `maryamCZ`/`maryamZakaria`/`maryamYahyaHO`, `ahzabBattle`, `sajdah` + batas QA + cermin IslamicNeekah QS 80 | Pembanding sudah dibaca penuh (Lampiran A) | Putusan pencatatan: dicatat di modelNote sebagai pembanding (termasuk yang populer/tidak independen, dengan label jujur) atau hanya di dossier |
| 9 | **`mursalatUIN` — rute pembimbing bila penulis tak membalas ~2 minggu** | `mursalatUIN` | Email penulis terkirim 2026-12-08 21:32 PST; belum ada balasan yang tercatat dalam laporan lab sampai persiapan ini | Putusan pengguna tersendiri; **belum disetujui — jangan kirim otomatis**. Tenggat ~2 minggu jatuh sekitar 2026-12-22. |
| 10 | **Usul ILL gabungan QS 78–80** | `naba`, `abasa` (+ sekuensial Islahi QS 78–80 sudah hijau) | §9A 144–146; Robinson Bab 8 + Neuwirth Vol. 2.1 (Q 76) kini menjadi kandidat ILL tambahan | ILL+PTIQ ditunda pengguna 2026-12-08 — jangan tindaklanjuti sebelum pengguna kembali |

---

## 6. Usulan cakupan Gelombang 15 (satu hari kerja)

Pola Gelombang 11/12/13/14: 3–4 butir, tim per butir, lalu penerapan + pre-flight + push sesudah laporan diperiksa. Usulan ini mengikuti pola itu — dengan catatan jujur bahwa gelombang ini tipis dan didominasi putusan (§0).

### Butir 1 — Sapuan redaksi A1–A12 + koreksi dossier QS 106 (perbaikan teks/dokumentasi, bukan validasi)

- **Isi:** terapkan 12 perbaikan redaksi sweep (§4.1) tiga bahasa; koreksi dossier QS 106 "(Cuypers, 2018, hlm. 114)" → hlm. 258–261 (satu-satunya kemunculan kutipan salah itu; 0× di modelNote).
- **Tugas:** tim penerapan memakai jangkar verbatim dari berkas live (bukan dari ringkasan laporan ini — pelajaran AGENTS.md: jangkar kepala stat1/modelNote harus dari live); AR A4–A12 dirumuskan koordinator dari kosakata mapan; verifikasi old 0× / new 1× per bahasa + `node --check`; catatan sampingan sweep §6 diperiksa (bukan dikoreksi diam-diam).
- **Dampak:** hero tetap **145/57/2**. Tidak ada kepala stat1 baru (tidak ada perubahan status/angka).

### Butir 2 — Paket putusan lab (pertanyaan + penerapan hasil putusan)

- **Isi:** pengguna memutuskan butir-butir §5 no. 1–8 (QS 34, QS 85, QS 73, QS 18, ikhlas Varian 2, B1, B2–B5, B8/pencatatan pembanding). Tiap putusan diterapkan sesuai isinya: revisi skema (bila dipilih) dicatat sebagai revisi model dengan atribusi yang jujur; pencatatan pembanding ditambahkan ke modelNote dengan label yang benar (akademik vs populer; mendukung vs menolak vs berbeda).
- **Dampak (dinyatakan jujur, bukan dijanjikan):**
  - QS 85 revisi → **kemungkinan** satu model hasil revisi dinilai lab untuk `validatedAttr` (dua saksi independen sepakat pusat 10–11; Cuypers 2001 + Robinson 2003 keduanya dibaca penuh). Tetapi penilaian itu baru terjadi sesudah putusan revisi, dan skema hasil revisi harus cocok persis — bukan otomatis. Dampak maksimum yang masuk akal: hero 145 → 146, DRAF 57 → 56, **hanya bila** revisi + penilaian lolos.
  - QS 34 revisi → **tidak ada kenaikan yang dapat dijanjikan**: ambiguitas 43–45 belum terselesaikan dan pertanyaan ambang P-01 atas artikel Persia belum diputus.
  - QS 73 / QS 18 revisi → sama: putusan revisi dulu, penilaian skema kemudian; QS 18 terhambat ambang sumber lemah.
  - Ikhlas Varian 2 → arahnya **penandaan/penurunan**, bukan kenaikan.
  - B1–B5, B8 → perbaikan teks/mapStatus; B4 (`alaqCuypers`) bila diputus ke `validatedAttr` mengubah komposisi hijau (50/95 → 49/96) tanpa mengubah total 145.

### Butir 3 (kondisional) — `mursalatUIN`, hanya bila penulis membalas

- **Pemicu:** balasan penulis (Rida Sopiah Wardah) dengan salinan BAB IV atau tabel cincin tujuh segmen. Email terkirim 2026-12-08 21:32 PST atas persetujuan pengguna; belum ada balasan yang tercatat dalam laporan lab sampai persiapan ini. Bila ~2 minggu tidak ada balasan, rute cadangan adalah pembimbing (Dr. Phil. Mu'ammar Zayn Qadafy) — **perlu putusan pengguna tersendiri (§5 no. 9); belum disetujui**.
- **Tugas bila pemicu terjadi:** baca BAB IV; verifikasi verbatim pembagian segmen tematis (hlm. 64) dan korespondensi pasangan (hlm. 82); bandingkan dengan skema live `mursalatUIN` (A 1–7 / B 8–15 / C 16–28 / D 29–40 pivot / C′ 41–45 / B′ 46–47 / A′ 48–50) termasuk catatan wajibnya (skema timpang; batas melintasi refrain; D selebar 12 ayat); usulkan `mapStatus` → `validatedAttr` bila cocok (tesis magister sebagai sumber, per §9A 243 — tetap `validatedAttr`, bukan `validated`).
- **Dampak bila lolos:** hero 145 → **146**; DRAF 57 → **56**. Bila penulis tidak membalas dan pengguna tidak menyetujui rute pembimbing, butir ini batal — model tetap DRAF.

### Butir 4 (opsional) — Riset lanjutan jalur terbuka putaran 2 (tanpa ILL)

- **Isi (bila pengguna menginginkannya; bukan komitmen gelombang ini):** El-Awa Bab 3 (QS 33) via EThOS/ProQuest 10731712/SOAS (Tabel 1 hlm. 77 belum terekstrak; jangan buka lagi eprints.soas.ac.uk/29556 — gagal); Sayyadi-Nejad dkk. 2022 (QS 105); Al-Saʿīd 2020 (QS 110, teks penuh belum ditemukan); Tounani 2025 (QS 80) + Fikriyah & Qalyubi 2020 (QS 111) teks penuh; Farrin 2014 Lampiran B (belum dibaca langsung); komentar Substack HO (butuh live browser); dan — yang paling menutup celah — **kueri sistematis basis data yang belum dikueri satu per satu** (CORE, BASE, OpenAlex, Semantic Scholar, DOAJ, JSTOR open, Brill/De Gruyter OA, DART-Europe, NDLTD, ORA Oxford, Cambridge Apollo, ProQuest open, Magiran, Noormags, ensani.ir, SID.ir), karena perburuan putaran 2 secara eksplisit tidak mengklaim "tidak ada sumber di mana pun".
- **Dampak:** menyiapkan gelombang berikut; tidak ada dampak hero dalam Gelombang 15.

### Ringkasan dampak angka

| Tahap | Hijau | DRAF | SEBAGIAN |
|-------|-------|------|----------|
| Sekarang | 145 | 57 | 2 |
| + Butir 1 (redaksi) | 145 | 57 | 2 |
| + Butir 2 (putusan; skenario maksimum bila QS 85 revisi + penilaian lolos) | 146 | 56 | 2 |
| + Butir 3 (bila penulis `mursalatUIN` membalas + verifikasi lolos) | 146/147 | 56/55 | 2 |

---

## 7. Daftar "bukan Gelombang 15" (sengaja ditunda + alasannya)

| Butir | Alasan ditunda |
|---|---|
| 10 model terblokir ILL (§3 Lampiran B Gelombang 14 + Lampiran B laporan ini) | ILL+PTIQ ditunda pengguna 2026-12-08 12:38 PST; jangan kirim apa pun ke PTIQ. Pengecekan putaran 2: tidak ada rute gratis baru untuk MIDEO 22/23/25–26 (alkindi 403 — jangan diulangi; OpenEdition hanya 2015+) |
| Pusat DISPUTED: `mulk`, `zalzalah`, `kawthar` (isi) | Butuh putusan pengguna, bukan riset; tidak ada sumber baru yang mengubah sengketa. Sengketa batas internal QS 51 SRA dan tepi QS 68 tercatat di modelNote model yang sudah hijau — bukan model DRAF |
| QS 3, QS 12 | Terblokir (§9A 235; QS 12 terblokir di kedua edisi; Qureshi 2017 tetap model utama QS 12) |
| QS 78–80 (`naba`, `abasa`) — usul ILL gabungan | Menunggu putusan pengguna (§9A 144–146; §5 no. 10). Model sekuensial Islahi QS 78–80 sudah `validatedAttr` — yang DRAF adalah model cincin HO-nya |
| 47–48 model populer sisanya | K4: sumber populer saja tidak cukup; perburuan putaran 1 + 2 sudah menghabiskan jalur gratis yang diketahui untuk 50 + 21 model; basis data yang belum dikueri sistematis adalah Butir 4 (opsional) |
| QS 1 | Sudah selesai — TIDAK DIBAGI (§9A 238); tidak ada model `fatihahIslahi` |
| QS 15 | Sudah diputuskan (§9A 50); model `hijr` sudah `validatedAttr` |
| Sinkronisasi portal geometryqu ke 204/145/57/2 | Milik chat lain (`b8a320b5-...`); bukan pekerjaan gelombang ini |
| Mobile EN/AR | Hanya bisa ditutup dari ponsel pengguna (browser cloud tidak bisa emulasi mobile); bukan pekerjaan gelombang ini |
| Re-share tautan publik | Tautan masih melayani versi sebelum perbaikan EN/AR 2026-12-09; re-share hanya atas permintaan eksplisit pengguna |

---

## 8. Pertanyaan untuk pengguna (bersama usulan ini)

1. **Setujui cakupan Gelombang 15** (Butir 1–2, §6)? Butir 3 kondisional pada balasan penulis `mursalatUIN` — tidak perlu diputus sekarang. Butir 4 opsional.
2. **QS 34 Saba' (§5 no. 1):** revisi mengikuti Alinejad, pertahankan AG sebagai varian DRAF, tanyakan penulis, atau tahan?
3. **QS 85 Buruj (§5 no. 2):** revisi mengikuti pusat 10–11 (Robinson + Cuypers), atau pertahankan HO sebagai varian DRAF?
4. **QS 73 (§5 no. 3) dan QS 18 (§5 no. 4):** revisi mengikuti sumber primer, pertahankan HO sebagai varian DRAF, atau tahan?
5. **Ikhlas Varian 2 (§5 no. 5):** turunkan/tandai varian, atau pertahankan sebagai DRAF dengan catatan penolakan Cuypers?
6. **B1 keluarga "cetakan resmi" (§5 no. 6):** (i) pertahankan DRAF karena "cetakan resmi" = cetakan fisik, atau (ii) selaraskan ke "terverifikasi terhadap acuan Kemenag 2019/Saheeh; verifikasi ke cetakan fisik masih menunggu"?
7. **B2–B5 (§5 no. 7):** putusan redaksi `muddaththir`/`mutaffifinIslahi`; `alaqCuypers` tetap `validated` atau ke `validatedAttr`; `mursalatUIN` diberi `mapStatus: draft` atau dibiarkan tanpa field?
8. **Pencatatan pembanding (§5 no. 8):** catat pembanding baru (termasuk yang populer/tidak independen seperti batas QA dan cermin IslamicNeekah QS 80) di modelNote, atau hanya di dossier?
9. **Bila penulis `mursalatUIN` tidak membalas ~2 minggu (sekitar 2026-12-22):** hubungi pembimbingnya (Dr. Phil. Mu'ammar Zayn Qadafy)? (Belum disetujui; ditanyakan sekarang agar tidak menunggu lagi nanti.)

Tidak ada pertanyaan lain yang perlu dijawab pengguna sebelum Gelombang 15 berjalan.

---

## 9. Batasan & kejujuran

- Laporan ini **bukan** putusan validasi. Tidak ada model yang diklaim TERVALIDASI di sini — yang ada adalah (a) inventaris dari berkas live, (b) rangkuman dua riset 2026-12-09, dan (c) usulan yang **perlu disetujui pengguna** sebelum diterapkan.
- **Sudah dibaca (sesi ini, dengan bukti):** literal `RING_MODELS` prototipe live (parser Node; rekonsiliasi 204 = 145 + 57 + 2); §9A 243–249 standar (baris 867–873); `hidden_files/perburuan-sumber-primer-putaran2-2026-12-09.md` + 5 laporan tim (337/261/236/291/265 baris); `hidden_files/audit-klaim-kedaluwarsa-modelnote-2026-12-09.md` (276 baris); `hidden_files/daftar-ill-ptiq.md` (13 butir, dibaca penuh); persiapan Gelombang 14 (`hidden_files/persiapan-gelombang14-2026-12-08.md`, 309 baris) sebagai pembanding inventaris.
- **Tidak dilakukan dalam persiapan ini (sesuai larangan brief):** tidak mengubah `standar-korpus.md` (tidak ada butir §9A baru); tidak mengedit prototipe; tidak ada push GitHub; tidak ada email; tidak ada ILL/PTIQ; tidak menyentuh portal geometryqu atau main chat; tidak menurunkan ambang; tidak mengarang rentang/alasan; tidak memutuskan satu pun putusan §5.
- **Keterbatasan inventaris:** klasifikasi alasan memakai fungsi `draftReason` prototipe (berbasis string `MODEL_NAMES` + `source`); koreksi substantif `kawthar` dicatat terpisah (§1.1). Perbandingan skema putaran kedua memakai salinan lokal `hidden_files/w9-apply-scratch/w9-RING_MODELS.js` (Wave 9) menurut laporan koordinatornya — artefak live mungkin berbeda sedikit; perbandingan yang bergantung pada batas persis ditandai bila ragu dalam laporan itu. Status peer-review beberapa artikel Persia/Arab belum terverifikasi eksplisit (Hokmabadi 2019; artikel style.quran.ac.ir QS 76).
- **Caveat provenance salinan pihak ketiga (diteruskan dari perburuan putaran 2):** Neuwirth 2022 (Scribd), Neuwirth 2019 (archive.org), Cuypers MIDEO 2004 (almuslih.org) — buku/artikel berbayar yang dibaca lewat salinan pihak ketiga; provenance tidak terverifikasi. ILL salinan penerbit tetap berlaku untuk verifikasi akhir. Kutipan verbatim dalam laporan-laporan itu dicatat apa adanya.
- **Tidak diperiksa dalam persiapan ini:** isi kotak masuk email (balasan penulis `mursalatUIN` dinyatakan "belum ada balasan yang tercatat dalam laporan lab" — bukan hasil pengecekan kotak masuk oleh persiapan ini); render browser atas teks-teks A1–A12 (verifikasi live sweep memakai `artifact.inspect`/salinan build, bukan render browser).

---

## Lampiran A — Tabel 57 model DRAF (kunci | QS | alasan | penghambat | langkah berikut)

| Kunci | QS | Alasan | Penghambat | Langkah berikut |
|---|---|---|---|---|
| kahf | 18 | pop | HO; Ja'faruddin 2021 (pusat 47–59) vs HO 60–82; sumber lemah | Putusan QS 18 (§5 no. 4); B8: catat Ja'faruddin atau abaikan |
| maryamNeuwirth | 19 | unread | ILL 5 (Neuwirth *Studien* hlm. 269); teks belum dibaca langsung | ILL (ditunda); A7: perbaiki inventaris varian di catatan |
| maryamHO | 19 | pop | HO | Tanpa jalur baru; tahan DRAF |
| maryamCZ | 19 | unread | ILL 6 (Cuypers–Zahniser 2024 Bab 4) | ILL (ditunda); B8: caveat 1–15 satu sub-bagian |
| maryamZakaria | 19 | pop | HO (sub-cincin Zakaria) | B8: caveat Cuypers–Zahniser 1–15 satu sub-bagian |
| maryamYahyaHO | 19 | pop | HO (sub-cincin Yahya) | B8: caveat yang sama; A7: diagram sudah dibaca |
| mulk | 67 | disp | Pusat DISPUTED, 4 kandidat (§9A 41) | Putusan pengguna, bukan riset |
| qasas | 28 | pop | HO; Boutoumi & Belhennich 2023 (koherensi, tanpa cincin) | Saksi penyeimbang; putusan pencatatan |
| ahzab1 | 33 | pop | HO (Skema 1 N–V Samin); Hokmabadi 2019 (10 siyaq linier) | Saksi penyeimbang; putusan pencatatan |
| ahzabWak | 33 | pop | HO Part 4–5 (label W–AK terselesaikan); Hokmabadi: AK/AK′ bukan pasangan pusat | Catat penyelesaian label; tahan DRAF |
| ahzabBattle | 33 | pop | HO (Micro Ring 9–27); Hokmabadi: siyaq 2 = 9–27 linier, pusat ay. 21 tidak didukung | B8: Aram & Teimoori 2024 (ay. 21 awal bab baru) |
| ahzabKeluarga | 33 | pop | HO (Micro Mirror 53–59); Hokmabadi: siyaq 8 = 53–58 — **batas luar DITOLAK** | Putusan: perbaiki batas di modelNote atau tahan |
| qalamAyahGuide | 68 | pop | AG; dokumentasi AG: BERBEDA dari SRA 2023 (tepi pusat geser 1 ayat; ay. 34 sengketa 3 arah) | A9: tambahkan pembaruan Tim C (§9A 79); varian DRAF sudah benar |
| haqqah | 69 | unread | Sudah dibaca (MIDÉO 39, 2024); duplikat tervalidasi `haqqahCuypers` ada | Bukan kandidat; tahan DRAF |
| maarij | 70 | pop | Model linear 4 tahap; Islahi QS 70 cocok persis (belum tercatat); Neuwirth tripartit mengonfirmasi batas luar | **Tanya lab §3.3** — ambang untuk model linear; bukan kandidat P-01 |
| maarijHO | 70 | pop | HO cermin; **tanpa sumber akademik sama sekali**; Neuwirth menolak cermin tingkat surah | Tanpa jalur |
| nuhHO | 71 | pop | HO cermin; model utama `nuh` kini validatedAttr (AG) | Tanpa jalur baru; tahan DRAF |
| jinn | 72 | pop | AG; perburuan 1: pembanding bertentangan | B8: Crone 2016 + Nassaj 2022 — putusan pencatatan |
| muzzammil | 73 | pop | HO; Asnawi dkk. 2025 SRA pusat 12–19 vs HO (A 1–8/B 9–19/A′ 20) | Putusan QS 73 (§5 no. 3); A8: catatan sudah diperbaiki |
| muddaththir | 74 | unread | Sudah dibaca (StRBS 37, 2014); duplikat tervalidasi `muddaththirCuypers` ada | B2: putusan redaksi "AXA′ TERVALIDASI" |
| qiyamah | 75 | pop | HO cermin; Asnawi 2018 cocok persis 6/6 dengan `qiyamahSRA` (sudah validated); HO berbeda di 6 batas | Sudah didokumentasikan §9A 249; tahan DRAF |
| hadid | 57 | pop | HO Part 1; ILL 8 (Abdel Haleem 2008) + ILL 9 (Archer) | ILL (ditunda); A4: hapus al-Biqa'i dari daftar belum terbaca |
| hadidS2 | 57 | pop | HO Part 7; ILL 8 + 9 | ILL (ditunda); A4 |
| hadidS3 | 57 | pop | HO Part 12; ILL 8 + 9 | ILL (ditunda); A4 |
| hadidMini | 57 | pop | HO Part 1 (mini-ring 57:1–6); ILL 8 + 9 | ILL (ditunda) |
| insan | 76 | pop | HO; Nassaj & Esmaeili-zadeh 2011: **semua batas cocok persis, bentuk linear** | Saksi batas terkuat; Neuwirth Vol. 2.1 bab Q 76 kandidat ILL baru |
| dukhan | 44 | pop | AG; Dye & Azaiez 2016: cermin parsial 43–49↔50–57, jahitan beda 1 ayat | Saksi sebagian; putusan pencatatan |
| saba | 34 | pop | AG; Alinejad 2020 BERBEDA total pada pusat (22–30 vs 15–21); B′/A′ ambigu (43–45) | Putusan QS 34 (§5 no. 1); A10: catat Alinejad |
| burujAyahGuide | 85 | pop | AG; Robinson 2003 + Cuypers 2001 sepakat pusat 10–11 (beda dari AG); ILL 3 | Putusan QS 85 (§5 no. 2) |
| burujHO | 85 | pop | HO cermin tanpa pusat; Robinson + Cuypers pusat 10–11 | Putusan QS 85 (§5 no. 2) |
| burujHOSummary | 85 | pop | HO ringkasan tematik (dua pusat 12 dan 13); Robinson + Cuypers pusat 10–11 | Putusan QS 85 (§5 no. 2) |
| shams | 91 | unread | ILL 2 (*Apocalypse* hlm. 144–163) + ILL 12 (MIDEO 22); hanya pusat 9–10 tervalidasi | ILL (ditunda) |
| naba | 78 | pop | HO; Robinson 2003 + Neuwirth 2019 tripartit (dua saksi, bukan cincin); Nazari & Zarei 2026 (kohesi) | Robinson Bab 8 kandidat ILL; usul ILL gabungan QS 78–80 (§5 no. 10) |
| abasa | 80 | pop | HO; Mir 1986 batas Islahi cocok persis (sekuensial); IslamicNeekah cermin 6/6 identik (populer, tidak independen) | Putusan pencatatan Q3/B8; Tounani 2025 teks penuh belum terbaca |
| zalzalah | 99 | disp | Pusat DISPUTED (§9A 51); varian `zalzalahCuypers` validatedAttr (pusat ay. 5) | Putusan pusat, bukan riset |
| maun | 107 | pop | HO paralel; Cuypers 2015 hlm. 98–99 dukungan sebagian (final terms 3↔7) | Saksi sebagian; B8: seminar IDEO 2014 |
| kawthar | 108 | disp* | HO mini-cincin; atribusi Divine Speech DIPERSELISIHKAN; **tanpa sumber akademik baru sama sekali**; ILL 3 | ILL (ditunda); tanpa jalur |
| kafirun | 109 | pop | HO; perburuan 1: pembanding bertentangan | B8: Oryntay Ayan 2023 — putusan pencatatan |
| nasr | 110 | pop | HO konsentris; Al-Otaibi 2022 dua bagian 1–2/3 (bukan cincin); Islahi ay. 2 penjelasan ay. 1 | Saksi penyeimbang; al-Saʿīd 2020 teks penuh belum ditemukan |
| masad | 111 | pop | HO cermin; Islahi dua bagian 1–2/3–5 (ay. 3 pembuka bagian, bukan pusat) | Saksi penyeimbang; Fikriyah & Qalyubi 2020 teks penuh belum terbaca |
| saff | 61 | pop | AG; Esmaeili Sadrabadi 2025 dua siyaq 1–9/10–14 (poros 7–9 tidak didukung) | Saksi penyeimbang; Robinson Bab 13 §13.3 dukung lapisan pasangan |
| saffKiradoh | 61 | pop | HO/Kiradoh; **tanpa sumber akademik sama sekali** | Tanpa jalur |
| mursalat | 77 | pop | AG; Jumaa & al-Saadoun (tanasub, tanpa skema makro); batas AG = batas refrain Islahi | Saksi batas; putusan pencatatan |
| mursalatUIN | 77 | unread | Tesis UIN 2025; email penulis 2026-12-08; **BAB IV belum dibaca; belum ada balasan tercatat** | Butir 3 kondisional; B5 mapStatus; §5 no. 9 |
| mursalatHO | 77 | pop | HO paralel; **tanpa sumber paralel baru** | Tanpa jalur baru |
| sajdah | 32 | pop | AG; O'Connor 2021 MENOLAK mengusulkan cincin QS 32 (perburuan 1) | A11: catat O'Connor sebagai pembanding yang menolak; B8: modelNote vs dossier |
| adiyatHO | 100 | pop | HO varian; model utama `adiyat` validated (Cuypers AnIsl 33); Cuypers 1999 menolak cincin QS 100 | Varian DRAF sudah benar |
| takathurHO | 102 | pop | HO varian; model utama `takathur` validated; Cuypers 1999 §1.4 menolak cincin QS 102 | A12: tambahkan penolakan Cuypers |
| asrHO | 103 | pop | HO varian; model utama `asr` validated; Cuypers 1999 menolak cincin QS 103 | Varian DRAF sudah benar |
| humazahHO | 104 | pop | HO varian; model utama `humazah` validated; Cuypers 1999 pusat ay. 5 (HO menghilangkan) | Varian DRAF sudah benar |
| fil | 105 | pop | HO; Cuypers 2015 hlm. 98 dua segmen 1–2/3–5 (**ay. 2 bukan pusat**); MIDEO 23 ILL 10 tanpa teks gratis | Saksi penyeimbang kuat; B8: seminar IDEO 2014 |
| filQuraysh | 105+106 | pop | HO lintas-surah; Rozov 2022: pasangan ya, cincin tidak; pemisahan 106:4 didukung | §9A 249(b) sudah diterapkan; B8: kualifikasi Rozov lanjutan |
| ikhlas | 112 | pop | HO "Revisited" (diagram Omer Abid — Varian 2); MIDEO 2004 **menolak kiasmus** | A3: perbarui "belum dibaca"; B7: peninjauan Varian 2 (§5 no. 5) |
| ikhlasHO | 112 | pop | HO; MIDEO 2004 menolak kiasmus | A3: perbarui "belum dibaca" |
| ikhlasCuypers | 112 | unread | MIDEO 2004 dibaca penuh (salinan almuslih.org; provenance belum terverifikasi; ILL 11 tetap untuk salinan penerbit); model paralel bimember, bukan cincin | B7: caveat provenance; Dockrat 2020 sebagai pembanding? |
| falaq | 113 | pop | QuranClub; Farrin 2014: kiasmus berpasangan 113↔114, bukan cincin internal QS 113 | B8: catat Farrin? |
| falaqHO | 113 | pop | HO; sama seperti `falaq` | B8: sama |

\* `kawthar`: alasan fungsi = `pop`; secara substantif `disp` (§1.1).

---

## Lampiran B — Peta blokir ILL untuk model DRAF (ILL+PTIQ ditunda pengguna 2026-12-08 12:38 PST)

Diperbarui dari Lampiran B Gelombang 14 dengan dua perubahan: ILL 11 kini **sebagian terverifikasi** dari salinan pihak ketiga (MIDEO 2004 dibaca penuh; ILL tetap berdiri untuk salinan penerbit); dua kandidat ILL **baru** dari putaran 2 (Neuwirth Vol. 2.1 bab Q 76; Robinson Bab 8 QS 78) belum masuk daftar resmi — penambahannya butuh putusan pengguna tersendiri, dan ILL sedang ditunda.

| ILL | Sumber | Model DRAF yang terblokir |
|-----|--------|---------------------------|
| 2 | Cuypers, *Apocalypse*, hlm. 144–163 | `shams` (pembagian luar) |
| 3 | *Divine Speech*, Bab 12 | `kawthar`, `burujAyahGuide` |
| 5 | Neuwirth, *Studien*, hlm. 269 | `maryamNeuwirth` |
| 6 | Zahniser, Bab 4 | `maryamCZ` |
| 8 | Abdel Haleem 2008 (QS 57) | `hadid`, `hadidS2`, `hadidS3`, `hadidMini` |
| 9 | Archer (QS 57) | `hadid`, `hadidS2`, `hadidS3`, `hadidMini` |
| 10 | Cuypers, MIDEO 23 (QS 105–114) | `fil` |
| 11 | Cuypers, MIDEO 25–26 (QS 112) | `ikhlasCuypers` — **catatan 2026-12-09:** artikel sudah dibaca penuh dari salinan almuslih.org dan penolakan kiasmus terverifikasi; ILL tetap berdiri untuk salinan penerbit |
| 12 | Cuypers, MIDEO 22 (QS 91) | `shams` (analisis rinci) |
| 13 | Farrin/Baalbaki 2014 (QS 114) | — (klaim cincin QS 114; tidak ada model DRAF terkait — model QS 114 yang ada, `nas` (paralel HO), sudah `validated`) |
| (baru, belum resmi) | Neuwirth Vol. 2.1 (2024), bab Q 76 hlm. 311–324 | `insan` |
| (baru, belum resmi) | Robinson 2003, Bab 8 (QS 78) | `naba` |

Daftar lengkap ILL: `hidden_files/daftar-ill-ptiq.md` (13 butir; PTIQ baru menerima 11; butir 12–13 belum dikirim; tidak ada balasan PTIQ per 2026-12-08).

---

## Lampiran C — Catatan verifikasi sesi ini (2026-12-09, persiapan Gelombang 15)

1. Inventaris diparse dari berkas live prototipe (`RING_MODELS`; 6.522.217 byte, build 2026-12-10 03:31 UTC) dengan ekstraksi sadar-string + parser Node + `eval` literal; rekonsiliasi 204 = 145 + 57 + 2 cocok dengan hero. Skrip kerja di `/tmp` (`gel15-inventory.js`, `/tmp/gel15-models.json`) — efemeral; isi laporan ini adalah catatan yang lestari. `mursalatUIN` tanpa `mapStatus` dan `alaqCuypers` `mapStatus: "validated"` dikonfirmasi ulang dari live.
2. §9A 243–249 dibaca dari standar (baris 867–873); hero 145/57/2 dan dampak QS 106/71 terkonfirmasi dari teks §9A.
3. Perburuan putaran 2: laporan gabungan + 5 laporan tim dibaca penuh (337/261/236/291/265 baris); angka 0 P-01 / 17 pembanding baru / 23 teks penuh + 2 resensi dikutip dari ringkasan eksekutifnya; nuansa hitungan §3.1 dicatat karena ringkasan dan tabelnya berbeda satu nama.
4. Sweep modelNote: laporan 276 baris dibaca penuh; A1–A12 dan B1–B8 diringkas dari lampiran + §4 laporan itu; status verifikasi live tiap butir dikutip apa adanya.
5. Daftar ILL dibaca penuh (13 butir + opsi email penulis); status "PTIQ baru menerima 11; butir 12–13 belum dikirim" dikutip dari Lampiran B Gelombang 14 + berkas daftar (tidak ada pembaruan balasan PTIQ yang tercatat sesudah 2026-12-08).

---

*Akhir laporan persiapan Gelombang 15 — 2026-12-09. Usulan ini menunggu putusan pengguna; tidak ada status model yang berubah karenanya.*
