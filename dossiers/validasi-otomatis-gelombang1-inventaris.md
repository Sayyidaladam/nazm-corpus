# Inventaris Gelombang 1 — Validasi Otomatis Model DRAF (Lab Geometri Al-Qur'an)

**Tim:** TIM INVENTARIS · **Tanggal:** 2026-12-02 (PST) · **Status berkas:** INVENTARIS SAJA.
**Tidak ada status yang diubah, tidak ada edit prototipe, tanpa push GitHub, tanpa email, tanpa Agent37.**
Hasil ini dipakai tim lain untuk bekerja (gelombang validasi otomatis berikutnya).

**Sumber utama:** `standar-korpus.md` §9/§9A (butir 1–84); `hidden_files/validasi-menyeluruh-inventaris-prototipe.md`
(audit live 112 model, 2026-12-01 14:49 PST); `hidden_files/validasi-menyeluruh-inventaris-C.md` (§0–§26);
`hidden_files/validasi-lanjutan-2026-12-01.md` + `hidden_files/validasi-lanjutan-tim-B-sumber.md` (Tim B);
`hidden_files/validasi-menyeluruh-riset-qs96.md`; `hidden_files/abdel-haleem-2020-qs19.md`;
`hidden_files/daftar-ill-ptiq.md` (11 butir); payload `hidden_files/payload-prototipe-*.md`;
`hidden_files/model_baqarah_farrin2010_block.js`.

## §0. Angka dasar + rekonsiliasi (jujur — ada selisih ±1 yang belum terkunci)

**Angka otoritatif (hitungan live Section 4, dari tugas):** 117 model; hijau 28
(validated 24 + validatedAttr 4); SEBAGIAN TERVALIDASI 2 (Nur, Mu'minun);
**DRAF 87 (mapStatus draft 7 + unset 80).** Kartu Bagian 4: backlog DRAF 52 sumber populer /
32 primer belum dibaca / 3 diperselisihkan (Mulk, Al-'Alaq, Az-Zalzalah).

**Rekonsiliasi dari audit 112 model (87 DRAF) ke 117 model:**

| Langkah | DRAF |
|---|---|
| Audit 112 model, 2026-12-01 14:49 PST: 87 DRAF (lihat catatan (a) di bawah) | 87 |
| +4 model baru sesudah audit: `muddaththirCuypers`, `alaqAsnawi`, `alaqCuypers`, `baqarahFarrin2010` | 91 |
| −3 kenaikan atribusi yang DITERAPKAN 2026-12-02: `dhariyatSra` (§9A 70), `alaqCuypers` (§9A 81), `layl`/QS 92 (§9A 82) | 88 |
| −1 kenaikan atribusi QS 15 `hijr` → validatedAttr (§9A 50, P-12) | **87** |
| **Hasil rekonsiliasi** | **87 = angka live** |

**Dua selisih/ketidakpastian yang TIDAK dipaksakan cocok (perlu cek live):**

- **(a) Baseline ±1 — `maryamNeuwirth`.** Audit 112 model menghitung 87 DRAF dan
  menyebut "QS 19 tujuh model" di paragraf DRAF, sementara daftar TERVALIDASI-nya (23)
  tidak memuat QS 19 — tetapi inventaris-C §10 menyebut Neuwirth utama TERVALIDASI
  (atribusi). Hitungan enumerasi audit hanya genap 87 bila Neuwirth dihitung DRAF-badge.
  Penjelasan yang dipakai di inventaris ini: **badge (mapStatus) ≠ atribusi tekstual**
  — preseden mapan: `qiyamahSRA` dan `muddaththirCuypers` ber-atribusi TERVALIDASI
  tetapi berbadge DRAF (tanpa mapStatus). Maka `maryamNeuwirth` dimasukkan sebagai
  baris DRAF (badge) dengan catatan atribusi TERVALIDASI. Bila cek live membuktikan
  Neuwirth berbadge hijau, baseline yang benar adalah 86 dan inventaris ini kelebihan
  satu baris (Neuwirth-lah barisnya).
- **(b) `qalam` (QS 68) — konflik §9A 44 vs angka live.** §9A 44 menyatakan atribusi QS 68
  "DINAIKKAN ronde ini (mapStatus 'validated' + sitasi Al-Burhan + DOI)". Bila itu
  benar-benar live, DRAF menjadi 86 dan hijau 29 — bertentangan dengan angka live
  (87/28). Inventaris ini **mempertahankan `qalam` + `qalamAyahGuide` sebagai DRAF**
  (mengikuti angka live Section 4 sebagai otoritatif) dan menandai konfliknya di baris
  yang bersangkutan. Tim berikut wajib mengonfirmasi mapStatus live `qalam` sebelum
  bekerja atas QS 68.
- **(c) Rekonstruksi "draft 7".** Dari dossier, mapStatus `"draft"` eksplisit
  terkonfirmasi pada 6 model: `mulk` (`perbaikan-mulk-penamaan.md`) +
  `ikhlas`, `ikhlasHO`, `falaq`, `falaqHO`, `nas` (blok usulan `juz-amma-minggu-7.md`,
  yang konvensinya "mengikuti model `qariah`/`inshiqaq` di prototipe: mapStatus draft").
  Kandidat ke-7 yang paling plausible adalah `inshiqaq` (QS 84) — disebut sebagai
  preseden bermapStatus draft di berkas yang sama — sehingga 6 + 1 = 7 cocok dengan
  angka live. **Ini rekonstruksi, bukan verifikasi live;** `inshiqaq` ditandai
  "draft (diduga kuat)" di tabel. Semua model lain ditandai "unset" (tanpa mapStatus
  tercatat di sumber yang dibaca sesi ini); sumber prototipe live tidak ada di
  workspace, jadi "unset" di sini berarti "tidak ada mapStatus yang ditemukan",
  bukan hasil baca live.

## §1. Cara baca

- **Kelas (A)** — primer SUDAH dibaca penuh + ada dossier di `hidden_files/` (nama dossier
  + apa yang terverifikasi dicantumkan). **Inilah antrian kerja gelombang ini.**
- **Kelas (B)** — primer dapat dibaca gratis SEKARANG (IFAO, Persée, ResearchGate,
  Academia.edu unggahan penulis, repositori SOAS, dan sejenisnya — legal saja).
  URL/situs yang diduga dicantumkan + apa yang perlu dibaca.
- **Kelas (C)** — primer hanya via ILL/kontak penulis/beli. **DILEWATI ronde ini.**
  Rute dicantumkan (nomor butir `daftar-ill-ptiq.md` + opsi email penulis).
- **Kelas (K4)** — BUKAN A/B/C: sumber pemetaan hanya populer (Heavenly Order, AyahGuide,
  Gold Mine, Quran Architecture). §9 K4: HO/Bayyinah saja TIDAK cukup untuk TERVALIDASI.
  Model-model ini dapat didokumentasikan (rentang dari diagram/deskripsi) tetapi
  **tidak punya jalur naik ke TERVALIDASI** dari sumbernya; dicantumkan agar lengkap 87.
- **⛔ JANGAN SENTUH** — putusan §9A menahan model ini ("tetap DRAF/DISPUTED",
  P-03–P-21 dan 79–84) atau model utama dari 3 yang diperselisihkan (Mulk, Al-'Alaq,
  Az-Zalzalah). Alasan singkat per model ada di kolom terakhir + diringkas di §3.
- **○ BUKAN TARGET KENAIKAN** — atribusi model ini SUDAH TERVALIDASI menurut dossier/§9A;
  yang tersisa DRAF adalah skema (atau label). Jangan kerjakan sebagai kenaikan atribusi.
- **BELUM TERKUNCI** — kunci model (atau sumber pemetaan) tidak dapat dikunci identitasnya
  dengan percaya diri dari sumber yang ada; TIDAK ditebak. Dugaan yang muncul di berkas
  dicatat sebagai dugaan saja di kolom catatan.
- **Disiplin yang dipatuhi:** tidak ada perubahan ambang; Heavenly Order/AyahGuide/QuranClub
  saja TIDAK cukup untuk TERVALIDASI (K4); istinbat muhaqqiq al-Shurbaji TIDAK dikutip
  sebagai Suyuti; tidak memakai AlQuranCloud/quran-uthmani; tidak menyalin tatweel dari
  Quran.com; tidak menyentuh kerja main chat.
- **Urutan tabel:** Kelas A → B → C → K4 → BELUM TERKUNCI (sumber tidak teridentifikasi);
  di dalam tiap kelas diurutkan per surah.

## §2. Tabel berperingkat — 87 model DRAF

### Kelas (A) — primer sudah dibaca penuh + dossier (23 baris; 18 dapat dikerjakan ronde ini)

| No | Kunci model | Surah | mapStatus | Sumber pemetaan model | Kelas | Alasan kelas / catatan |
|---|---|---|---|---|---|---|
| A1 | `maryamAbdelHaleem` | QS 19 | unset | Abdel Haleem 2020, JQS 22.2: 60–85, DOI 10.3366/jqs.2020.0425 (naskah penulis SOAS, green OA) | A | Dossier `abdel-haleem-2020-qs19.md` (744 baris), dibaca penuh. Terverifikasi: 16 seksi dalam 2 bagian, BUKAN cincin, TANPA pusat; tema raḥma; konsep radd (ay. 2, 64, 97–98); Maryam 34×; al-Raḥmān 16× di badan (+basmalah = 17). Masih DRAF: paginasi naskah (satu marker), Tabel 1 tidak terekstrak, VoR belum dibaca. Kandidat kenaikan ATRIBUSI (preseden `alaqCuypers` §9A 81); skema "bukan cincin" tetap dicatat apa adanya. |
| A2 | `alaqAsnawi` | QS 96 | unset | Asnawi 2021, QURANICA 13/1: 165–194, DOI 10.22452/quranica.vol13no1.7 | A | Dossier `validasi-menyeluruh-riset-qs96.md` §2, dibaca penuh (OJS PDF 30 hlm., 2.050 baris + pdftotext 908 baris). Terverifikasi: dua bagian PARALEL 1–8 / 9–19, BUKAN cincin; poros lokal ay. 7 dan 17–18; Tabel 8–13; kritik struktural + interpretatif atas Cuypers. Artikel SRA peer-review Indonesia yang dibaca penuh → kandidat ambang P-01 (§9A 39). BUKAN model utama (model utama `alaq` tetap ⛔, lihat A22). |
| A3 | `haqqah` | QS 69 | unset | Cuypers, MIDÉO 39 (2024): 81–148 — https://journals.openedition.org/mideo/9262 (HTML terbuka penuh) | A | Rentang per segmen 1–3 / 4–12 / 13–37 / 38–52 terverifikasi COCOK dengan pembagian tingkat-atas Cuypers (§9A 68; §14, §60, §68, §145, §172, §179–§184, §185–§187, §196–§200). **Penilaian (sesuai tugas): cukup untuk USULAN atribusi** — model kasar ini adalah pembagian tingkat-atas Cuypers yang sama, dari primer yang sama yang sudah memvalidasi `haqqahCuypers`; tetapi model kasar adalah redaksi lab (4 segmen vs 10 rinci), jadi kenaikan tetap butuh putusan pengguna; jangan digabung/hibrida dengan `haqqahCuypers`. Nuansa primer: 1–3 adalah passage judul tersendiri, bukan Bagian 1 ABA′. |
| A4 | `muddaththir` | QS 74 | unset | Cuypers, Jedidi, Larbes & Warrach, StRBS 37 (2014), situs retoricabiblicaesemitica.org (PDF 1.179 baris, diambil 2026-12-01) | A | Rentang 1–30 / 31 / 32–56 terverifikasi COCOK dengan pembagian tingkat-atas Cuypers (§9A 68; AXA′, pusat ay. 31). **Penilaian: sama seperti A3 — cukup untuk USULAN atribusi** (primer sama yang mendasari `muddaththirCuypers`); kenaikan tetap butuh putusan pengguna. |
| A5 | `muddaththirCuypers` | QS 74 | unset | Cuypers dkk., StRBS 37 (2014) — sama seperti A4 | A | ○ BUKAN TARGET KENAIKAN — primer dibaca penuh; **atribusi SUDAH TERVALIDASI** (model rinci 12 segmen, AXA′ pusat ay. 31); yang tersisa DRAF adalah skema. Jangan kerjakan sebagai kenaikan atribusi. |
| A6 | `buruj` | QS 85 | unset | Cuypers, AnIsl 35 (2001): 27–99 — http://www.ifao.egnet.net/anisl/35/3 (IFAO, 7.337 baris, dibaca penuh; juga Persée) | A | ○ BUKAN TARGET KENAIKAN — pusat Cuypers 10–11 terverifikasi dari primer ("trois parties, structure concentrique A / x / A': 1-9 / 10-11 / 12-22"); atribusi sudah diputuskan TERVALIDASI (P-18/§9A 56). Yang tersisa: koreksi label A-01 (hero menyebut TERVALIDASI, tombol "(DRAF)") — bukan kenaikan status. |
| A7 | BELUM TERKUNCI (diduga `takwir`) | QS 81 | unset | Cuypers, AnIsl 37 (2003): 91–136 — https://www.ifao.egnet.net/anisl/037/05 (IFAO, 4.336 baris, dibaca penuh) | A | Dossier Tim B §7. Terverifikasi: dua kesatuan 1–14 / 15–29, tiga bagian 1–14 / 15–18 / 19–29, sumpah 15–18 pusat retoris; tingkat-atas sudah cocok dengan klaim live (§9A 72). Kandidat kenaikan ATRIBUSI (preseden QS 92 §9A 82). |
| A8 | BELUM TERKUNCI (diduga `infitar`) | QS 82 | unset | Cuypers, AnIsl 37 (2003) — sama seperti A7 | A | Artikel dibaca penuh dari IFAO (Tim B §7); **verifikasi per-surah belum selesai** (§9A 72: "QS 86–90/82–84/93–98 tetap DRAF sampai verifikasi per-surah selesai"). Kerja ronde ini: verifikasi bagian QS 82 dari teks artikel yang sama, lalu usulkan atribusi. |
| A9 | BELUM TERKUNCI (diduga `mutaffifin`) | QS 83 | unset | Cuypers, AnIsl 37 (2003) — sama seperti A7 | A | Sama seperti A8 (artikel dibaca penuh; verifikasi per-surah QS 83 belum selesai). |
| A10 | `inshiqaq` (diduga kuat — disebut sebagai preseden bermapStatus draft di `juz-amma-minggu-7.md`) | QS 84 | draft (diduga kuat — lihat §0(c)) | Cuypers, AnIsl 37 (2003) — sama seperti A7 | A | Sama seperti A8 (artikel dibaca penuh; verifikasi per-surah QS 84 belum selesai). |
| A11 | BELUM TERKUNCI (diduga `tariq`) | QS 86 | unset | Cuypers, AnIsl 35 (2001) — sama seperti A6 | A | Artikel dibaca penuh dari IFAO (Tim B §7); verifikasi per-surah QS 86 belum selesai (§9A 72). |
| A12 | `alaCuypers` | QS 87 varian | unset | Cuypers, AnIsl 35 (2001) — sama seperti A6 | A | QS 87 tercakup AnIsl 35 (85–90); artikel dibaca penuh; verifikasi per-surah varian Cuypers ini belum selesai. (Model utama QS 87 Farrin sudah TERVALIDASI — jangan sentuh.) |
| A13 | BELUM TERKUNCI (diduga `fajr`) | QS 89 | unset | Cuypers, AnIsl 35 (2001) — sama seperti A6 | A | Sama seperti A11 (verifikasi per-surah QS 89 belum selesai). |
| A14 | BELUM TERKUNCI (diduga `balad`) | QS 90 | unset | Cuypers, AnIsl 35 (2001) — sama seperti A6 | A | Sama seperti A11 (verifikasi per-surah QS 90 belum selesai). |
| A15 | BELUM TERKUNCI (disebut sebagai kunci dalam berkas payload; diduga `duha`) | QS 93 | unset | Cuypers, AnIsl 34 (2000): 95–138 — https://www.ifao.egnet.net/anisl/034/06 (IFAO, 4.055 baris, dibaca penuh) | A | Artikel dibaca penuh dari IFAO (Tim B §7); verifikasi per-surah QS 93 belum selesai (§9A 72). |
| A16 | BELUM TERKUNCI (disebut sebagai kunci dalam berkas payload; diduga `sharh`) | QS 94 | unset | Cuypers, AnIsl 34 (2000) — sama seperti A15 | A | Sama seperti A15 (verifikasi per-surah QS 94 belum selesai). |
| A17 | BELUM TERKUNCI (disebut sebagai kunci dalam berkas payload; diduga `tin`) | QS 95 | unset | Cuypers, AnIsl 34 (2000) — sama seperti A15 | A | Sama seperti A15 (verifikasi per-surah QS 95 belum selesai). |
| A18 | BELUM TERKUNCI (diduga `qadr`) | QS 97 | unset | Cuypers, AnIsl 34 (2000) — sama seperti A15 | A | Sama seperti A15 (verifikasi per-surah QS 97 belum selesai). |
| A19 | BELUM TERKUNCI (diduga `bayyinah`) | QS 98 | unset | Cuypers, AnIsl 34 (2000) — sama seperti A15 | A | Sama seperti A15 (verifikasi per-surah QS 98 belum selesai). |
| A20 | `qiyamahSRA` | QS 75 | unset | Asnawi 2018, Mutawatir 8(1): 143–169, DOI 10.15642/mutawatir.2018.8.1.143-169 (OJS UINSA + ResearchGate penulis) | A | ○ BUKAN TARGET KENAIKAN — dossier `dossier-qs75-asnawi-2018.md`; teks penuh DIBACA LANGSUNG (arsip `asnawi-2018-qs75.pdf`); skema 1 passage/2 part/6 piece, cermin ABC/C′B′A′, pusat CC′ 16–25 terverifikasi dari primer; **atribusi SUDAH TERVALIDASI** (§9A 39, P-01). Yang tersisa DRAF adalah skema. |
| A21 | `maryamCZ` | QS 19 | unset | Cuypers & Zahniser 2024, sekuens 1–63 / 64–74 / 75–98 | A | Intro/outline/kesimpulan terverifikasi (per tugas); **baca-penuh atas buku C&Z 2024 belum terdokumentasi penuh sesi ini — konfirmasi ke dossier QS 19 sebelum diajukan sebagai kenaikan**. Catatan: Bab 4 Zahniser (Klar ed., 2021) adalah varian tersendiri yang tetap kosong (ILL butir 6, §9A 32e) — jangan dicampur dengan varian C&Z ini. |
| A22 | `alaq` | QS 96 (model utama) | unset | Cuypers, bab Gorgias 2012, hlm. 343–370 (analisis 348–362) — dibaca penuh via ResearchGate, 2.128/2.128 baris (Tim B §6) | A | ⛔ **JANGAN SENTUH** — model utama dari 3 yang diperselisihkan (Al-'Alaq); §9A 19/40 (P-02): varian Zellentin DITAHAN di luar prototipe; dissent Zellentin 2021 ("does not ultimately convince") + Sinai 2017 atas pasangan 9–13↔15–19 + Asnawi 2021. Primer kini dibaca penuh, tetapi sengketa pusat/skema belum diputus pengguna. |
| A23 | `baqarahFarrin2010` | QS 2 varian | unset | Farrin 2010 (pembagian 9 bagian) | A | ⛔ **JANGAN SENTUH** — P-09/§9A 47: dipertahankan sebagai varian DRAF di samping model utama Farrin 2014 (TERVALIDASI); 9 segmen, pivotIndex 4, tiling 1–286, Arab 9/9 byte-identik Tanzil (`model_baqarah_farrin2010_block.js`). Status baca-penuh artikel 2010 tidak dikonfirmasi ulang sesi ini — dan putusan P-09 sudah menahannya sebagai varian DRAF. |

### Kelas (B) — primer dapat dibaca gratis SEKARANG (6 baris; 5 dapat dikerjakan ronde ini)

| No | Kunci model | Surah | mapStatus | Sumber pemetaan model | Kelas | Alasan kelas / catatan |
|---|---|---|---|---|---|---|
| B1 | `zalzalahCuypers` | QS 99 varian | unset | Cuypers, AnIsl 33 (1999): 31–62 (QS 99–104) — diduga gratis via IFAO dengan pola URL yang sama seperti AI 34/35/37 (mis. `ifao.egnet.net/anisl/33/…`); juga Persée (diduga `persee.fr/issue/anisl_0570-1716_1999_num_33_1`, pola dari AI 35) | B | ⛔ **JANGAN SENTUH** — P-13/§9A 51: pusat QS 99 TETAP DISPUTED (HO 4–6 vs AyahGuide ay. 5 vs QA linear tanpa pusat); "Model QS 99 (HO + varian Cuypers) tetap DRAF". AI 33 **tidak dibuka sesi ini** (Tim B §7) — nomor artikel dalam volume belum terverifikasi; verifikasi dulu via halaman volume IFAO/Persée. Membaca AI 33 tidak mengubah sengketa pusat. |
| B2 | `adiyat` | QS 100 | unset | Cuypers, AnIsl 33 (1999) — diduga gratis via IFAO, pola sama seperti B1 | B | Yang perlu dibaca: § QS 100 dalam AI 33 (belum dibuka sesi ini). Catatan: butir mikro terjemahan 100:8 "pada harta" dan 100:11 "Mahateliti" tetap butuh cek visual buku cetak pengguna (§9A 84) — itu soal terjemahan, bukan penghalang atribusi. |
| B3 | `takathur` | QS 102 | unset | Cuypers, AnIsl 33 (1999) — diduga gratis via IFAO, pola sama seperti B1 | B | Yang perlu dibaca: § QS 102 dalam AI 33 (belum dibuka sesi ini). |
| B4 | `asr` | QS 103 | unset | Cuypers, AnIsl 33 (1999) — diduga gratis via IFAO, pola sama seperti B1 | B | Yang perlu dibaca: § QS 103 dalam AI 33 (belum dibuka sesi ini). |
| B5 | `humazah` | QS 104 | unset | Cuypers, AnIsl 33 (1999) — diduga gratis via IFAO, pola sama seperti B1 | B | Yang perlu dibaca: § QS 104 dalam AI 33 (belum dibuka sesi ini). |
| B6 | `nas` | QS 114 | draft | Cuypers dkk., StRBS 29b (ISHR 2009), "La rhétorique sémitique dans le Coran et dans un papyrus pharaonique" — GRATIS di retoricabiblicaesemitica.org (memuat analisis QS 114 + QS 101; Tim B §7 bonus) | B | Yang perlu dibaca: analisis QS 114 dalam StRBS 29b (gratis sekarang; URL persis tidak tercatat di sumber — cari via situs StRBS). Rute kedua: Cuypers MIDÉO 23 (1997) QS 105–114 — ILL butir 10 (kelas C). Catatan: lapisan pasangan 113↔114 sudah TERVALIDASI (atribusi al-Razi, §9A 20); yang DRAF di sini adalah model QS 114 sendiri. |

### Kelas (C) — primer hanya via ILL/kontak penulis/beli — DILEWATI ronde ini (14 baris)

| No | Kunci model | Surah | mapStatus | Sumber pemetaan model | Kelas | Alasan kelas / catatan |
|---|---|---|---|---|---|---|
| C1 | `hadid` | QS 57 Struktur 1 | unset | Heavenly Order Parts 1, 7, 12 (pusat 16–17) — penentu pusat dari primer lain | C | Penentu pusat masih terblokir: **Archer, disertasi Georgetown 2014, hlm. 220–230 (ILL butir 9)** dan **Abdel Haleem 2008, JQS 10.2: 124–130, DOI 10.3366/E1465359109000485 (ILL butir 8)**. Ketiga struktur HO dari SATU penulis (bukan tiga saksi independen); al-Biqa'i 57:16 sudah dibaca (saksi klasik atas jeda 15\|16, bukan pusat). Opsi email penulis: G. Archer, garcher@iastate.edu — verifikasi afiliasi/alamat terbaru sebelum mengirim. |
| C2 | `hadidS2` | QS 57 Struktur 2 | unset | Heavenly Order (pusat 12–15) | C | Sama seperti C1 (ILL butir 8 + 9 penentu pusat). |
| C3 | `hadidS3` | QS 57 Struktur 3 | unset | Heavenly Order (pasangan pusat 12–15 ↔ 16–20) | C | Sama seperti C1 (ILL butir 8 + 9 penentu pusat). |
| C4 | `hadidMini` | QS 57 mini-ring | unset | Heavenly Order (mini-cincin 57:1–6, pusat 57:4a) | C | Sama seperti C1 (ILL butir 8 + 9; ay. 25 hanya klaim tematik, bukan kandidat pusat — §9A 24). |
| C5 | BELUM TERKUNCI (diduga varian UIN 2025) | QS 77 varian UIN | unset | Tesis Rida Sopiah Wardah, UIN Sunan Kalijaga 2025 (poros D 29–40) | C | BAB IV (hlm. 63–86: "Pembagian segmen tematis ayat" hlm. 64 + "Korespondensi pasangan segmen" hlm. 82) **terblokir: berkas `/2/` digilib eprint 73241 gagal HTTP 401 — JANGAN diulangi**. Rute: penulis (NIM 23205031066); pembimbing Dr. Phil. Mu'ammar Zayn Qadafy; perpustakaan UIN Sunan Kalijaga (digilib eprint 73241) — minta salinan berkas `/2/` atau akses BAB IV; atau ILL PTIQ. (Varian AyahGuide + HO QS 77 ada di kelompok K4.) |
| C6 | BELUM TERKUNCI (diduga `kawthar`) | QS 108 | unset | Khan & Randhawa, *Divine Speech*, Bab 12 "Symmetry in the Qur'an" (skema mini-ring QS 108) | C | ⛔ **JANGAN SENTUH** — P-17/§9A 55: varian Divine Speech TETAP DRAF; buku belum dibaca lab; **ILL butir 3** (Bab 12; apendiks jihad hlm. 266 sebagai patokan). Atribusi QS 108 DIPERSELISIHKAN (inventaris prototipe). |
| C7 | `fil` | QS 105 | unset | Cuypers, MIDÉO 23 (1997): 157–196, "Structures rhétoriques des sourates 105 à 114" | C | Tidak ditemukan gratis (Tim B §7/§14): tidak ada koleksi MIDEO di Persée; OpenEdition MIDEO online sejak ~2016 (vol. 23 tahun 1997 tidak ada). **ILL butir 10.** Opsi email penulis: M. Cuypers, mcuyperspfj@gmail.com (IDEO). |
| C8 | `filQuraysh` | QS 105+106 lintas-surah | unset | Cuypers, MIDÉO 23 (1997) / lapisan pasangan 105↔106 | C | Rute sama seperti C7 (**ILL butir 10**). Jangan klaim atribusi Cuypers untuk QS 105/105+106 sebelum MIDÉO 23 dibaca (inventaris-C §23). |
| C9 | BELUM TERKUNCI (diduga `quraysh`) | QS 106 | unset | Diduga Cuypers, MIDÉO 23 (1997) — sumber pemetaan BELUM TERKUNCI | C | Kelas C bersyarat: bila sumbernya benar MIDÉO 23, rutenya ILL butir 10 (sama seperti C7/C8). Perlu cek live (tombol/judul/modelNote) untuk mengunci sumber pemetaan sebelum dikerjakan. |
| C10 | `ikhlas` | QS 112 | draft | Varian live: HO + Omer Abid (poros 112:3a); jangkar akademik: Cuypers, MIDEO 25–26 (2004): 141–175, "Une lecture rhétorique et intertextuelle de la sourate al-Ikhlas" | C | MIDEO 25–26 tidak ditemukan PDF gratis (Tim B §7) — **ILL butir 11**. Koreksi sitasi: ini MIDEO 25–26, BUKAN "Annales islamologiques (MIDÉO)". Keberadaan + paginasi terkonfirmasi dari primer (Cuypers, Gorgias 2012, catatan kaki 43, hlm. 160–170). Opsi email penulis: Cuypers (mcuyperspfj@gmail.com). |
| C11 | `falaq` | QS 113 | draft | Cuypers, MIDÉO 23 (1997) (jangkar akademik; lapisan pasangan 113↔114 sudah TERVALIDASI, §9A 20) | C | Rute sama seperti C7 (**ILL butir 10**). Model QS 113 sendiri DRAF; yang TERVALIDASI hanya lapisan pasangannya. |
| C12 | `maryamNeuwirth` | QS 19 (model utama) | unset | Neuwirth, *Studien zur Komposition der mekkanischen Suren* (hlm. 269: pembagian I 1–65 / II 66–98) | C | ○ BUKAN TARGET KENAIKAN — atribusi sudah TERVALIDASI menurut inventaris-C §10 (pembagian sama terkonfirmasi dari dua pengganti gratis: Toorawa 2011 + Corpus Coranicum Handkommentar 2017). Yang tersisa: validasi primer langsung *Studien* hlm. 269 (**ILL butir 5**; edisi 1981 437 hlm. dapat diterima) + harmonisasi badge DRAF vs atribusi TERVALIDASI (lihat §0(a)). |
| C13 | BELUM TERKUNCI (diduga `maryamGokkir`) | QS 19 varian Gökkir | unset | Gökkir 2006 (skema QS 19) | C | Rute perolehan primer **belum terpetakan** (tidak ada di daftar ILL; tidak dirinci di inventaris-C §10). Perlu cek dossier QS 19 untuk judul/tempat terbit sebelum menentukan rute (ILL vs gratis). Jangan ditebak. |
| C14 | BELUM TERKUNCI (diduga `shams`) | QS 91 | unset | Cuypers, *A Qur'anic Apocalypse* (2018), hlm. 144–163 (khususnya 144–153: analisis al-Shams + al-Layl + tautan 91↔92) | C | **ILL butir 2.** Ebook JSTOR terkonfirmasi lewat katalog USF (ISBN 9781948480994; JSTOR/Lockwood Press; unduh per bab) — butuh langganan institusi, BUKAN akses terbuka; nomor stabil JSTOR tidak ditemukan. Alternatif: edisi Prancis *Une apocalypse coranique* (Gabalda, 2014) atau edisi Arab (Tafsir Center, Riyadh, 2023, ISBN 9786039192336). QS 91 satu-satunya surah Juz 'Amma yang detail Cuypers-nya tidak tercakup artikel AnIsl. Opsi email penulis: Cuypers (mcuyperspfj@gmail.com). |

### Kelas (K4) — sumber populer saja, tanpa jalur naik ke TERVALIDASI (41 baris)

| No | Kunci model | Surah | mapStatus | Sumber pemetaan model | Kelas | Alasan kelas / catatan |
|---|---|---|---|---|---|---|
| K1 | BELUM TERKUNCI (diduga `kahf`) | QS 18 | unset | AyahGuide (poros D 45–59, titik balik ay. 50) vs AyahGuide Instagram (poros C 60–82 Musa–Khidr) vs Ja'faruddin dkk. 2021 (9 kelompok, pusat 47–59; IOP, open-access) | K4 | ⛔ **JANGAN SENTUH** — P-04/K1/§9A 42: cermin Kahf TETAP DRAF; 18:1↔18:109–110 yang TERVALIDASI tidak merembet ke pasangan D↔D′/B↔B′/C↔C′; al-Biqa'i (dibaca langsung) TIDAK mendukung poros 60–82. Putusan yang dibutuhkan adalah pilihan pengguna atas poros, bukan bukti baru. |
| K2 | BELUM TERKUNCI (diduga `mulk`) | QS 67 | draft | Lab (7 segmen, poros D 16–21) vs HO/Bayyinah (6 segmen, pusat C 16–22) vs QuranReflect (pusat ay. 22) vs al-Biqa'i (parsial) | K4 | ⛔ **JANGAN SENTUH** — P-03/K2/K6/§9A 41: pusat TETAP DISPUTED dengan 4 kandidat (16–21 lab; 16–22 HO; 22 saja QuranReflect; AyahGuide waves 12 "quiet center"); 16–22 dicatat menguat, jangan pilih satu pusat. Sub-butir yang bisa dikerjakan terpisah: al-Biqa'i 67:29 sudah diperiksa (A-13: 67:29 terikat ke 28, bukan ke bingkai — D-08 ditutup negatif). |
| K3 | `qalam` | QS 68 | unset (KONFLIK — lihat §0(b)) | Zubaidi, Fattah & Asnawi 2023, Al-Burhan 23(2): 370–385, DOI 10.53828/8zax3c53 (SRA; AB/x/B′A′, pusat 16–32) | K4 | ⛔ **JANGAN SENTUH** — P-06/§9A 44 + §9A 80: skema TETAP DRAF; tepi pusat TETAP DISPUTED (SRA 16–32 vs AyahGuide 17–33, ay. 34 tiga arah); studi pembanding Tim C selesai (6 lawan 1 di kedua tepi; Gold Mine P ≈ ay. 25–26; al-Biqa'i netral atas cincin, mendukung kedua tepi). **Konflik:** §9A 44 menyebut mapStatus → "validated" (atribusi) — bila itu live, baris ini bukan DRAF (lihat §0(b)); wajib konfirmasi live sebelum bekerja. |
| K4 | `qalamAyahGuide` | QS 68 varian | unset | AyahGuide (ABC/C′B′A′, pusat C 17–33, titik balik 26–27) | K4 | ⛔ **JANGAN SENTUH** — sama seperti K3 (P-06 + §9A 80; tepi DISPUTED). Varian bersaing, bukan konfirmasi; jangan digabung menjadi hibrida SRA–AyahGuide. |
| K5 | `maarij` | QS 70 linear | unset | Model linear prototipe (sumber tidak dirinci di inventaris-C §17) | K4 | Tanpa jalur naik dari sumber yang tercatat; sepakat dengan cermin HO pada batas 18\|19 dan 35\|36. Mikro-cincin AyahGuide 22–34 (pusat D 27–28) hanya di modelNote. |
| K6 | `maarijHO` | QS 70 cermin HO | unset | Heavenly Order (cermin A 1–3 / B 4 / C 5–18 / D 19 / E 20–35 / E′ 36–38 / D′ 39–41 / C′ 42 / B′ 43 / A′ 44; tanpa pusat) | K4 | Rentang terverifikasi dari diagram HO (inventaris-C §17). K4: HO saja tidak cukup untuk TERVALIDASI. |
| K7 | `nuh` | QS 71 AyahGuide | unset | AyahGuide (cincin; wilayah pusat 13–20) | K4 | Segmentasi sungguh berbeda dari cermin HO (batas 2\|3, 14\|15, 24\|25), tetapi wilayah pusat sama (13–20) — AyahGuide sebagai pusat tunggal, HO sebagai pasangan cermin (inventaris-C §17). |
| K8 | `nuhHO` | QS 71 cermin HO | unset | Heavenly Order (cermin A 1–2 / B 3–14 / C 15–16 / C′ 17–20 / B′ 21–25 / A′ 26–28; tanpa pusat) | K4 | Rentang terverifikasi dari diagram HO (inventaris-C §17). K4. |
| K9 | `jinn` | QS 72 | unset | AyahGuide | K4 | 13 ayat tidak tercakup (ay. 5, 7, 10–17, 19, 21, 23–25) — hampir separuh surah (inventaris-C §21). Turunkan peringkat sampai celah dijelaskan; K4. |
| K10 | `qiyamah` | QS 75 HO | unset | Heavenly Order (cermin A–C/C′–A′, pusat pasangan C/C′ 16–21) | K4 | Rentang direkonstruksi dari prosa + batas Quran Architecture; B′ = 22–35, A′ = 36–40 sudah dikoreksi dari diagram (bukan 22–30/31–40); verifikasi visual LANGSUNG atas diagram HO masih tertunda (rute browser live, inventaris-C §23). K4. |
| K11 | BELUM TERKUNCI (diduga `insan`) | QS 76 | unset | Heavenly Order (A 1–4 / B 5–6 / C 7–10 pusat / B′ 11–22 / A′ 23–31) | K4 | 5/5 segmen + pusat C 7–10 TERKONFIRMASI dari diagram HO (inventaris-C §17/§23); utang verifikasi visual lunas. K4 — tidak ada jalur naik. |
| K12 | BELUM TERKUNCI (diduga varian AyahGuide) | QS 77 AyahGuide | unset | AyahGuide (poros D 25–28; batas segmen jatuh tepat pada refrain 10×) | K4 | Varian utama DRAF bersaing (§9A 21). K4. (Varian UIN: C5; varian HO: K13.) |
| K13 | BELUM TERKUNCI (diduga varian HO) | QS 77 HO | unset | Heavenly Order (paralel ABC/A′B′C′, tanpa pusat; rentang = rekonstruksi lab dari deskripsi isi) | K4 | Pembanding ketiga DRAF (§9A 21). K4. |
| K14 | BELUM TERKUNCI (diduga `qasas`) | QS 28 | unset | Heavenly Order (makro A-B-A′ + mikro-cincin 12 bagian 1–52; app + Substack Part 5) | K4 | ⛔ **JANGAN SENTUH** — P-05/K3/§9A 43: fungsi pusat Y (28:64) + P (28:56) TETAP DRAF; bukti klasik (jembatan al-Biqa'i lammā/ʿaṭafa) mendukung batas, bukan fungsi pusat. Rentang makro/mikro hanya ada di gambar diagram (butuh baca visual browser live) — dan K4 tetap menghalangi naik. |
| K15 | BELUM TERKUNCI (diduga Skema 1 Samin) | QS 33 Skema 1 | unset | Samin (Skema 1, N–V; pusat V 41–44) | K4 | ⛔ **JANGAN SENTUH** — P-20/§9A 58: Skema 2 Kiradoh dipertahankan sebagai model utama TERVALIDASI; Skema 1 tetap varian DRAF. Verifikasi diagram HO: Thematic Summary situs = Skema 1, identik 17/17 segmen. |
| K16 | BELUM TERKUNCI (diduga varian W–AK) | QS 33 W–AK | unset | Heavenly Order (model 30 segmen; pusat pasangan AK 41–42 / AK′ 43–44) | K4 | ⛔ **JANGAN SENTUH** — sama seperti K15 (P-20/§9A 58: W–AK tetap varian DRAF). |
| K17 | `ahzabBattle` | QS 33 Micro Ring | unset | Heavenly Order (Micro Ring "The Battle" 9–27; R1 9–11 / R2 12–20 / R3 21 pusat / R2′ 22–24 / R1′ 25–27) | K4 | Sub-model DRAF (R1/§9A 27); lima segmennya persis segmen D–H Kiradoh; pusat baru tingkat sub-surah (ay. 21). K4. |
| K18 | `ahzabKeluarga` | QS 33 Micro Mirror | unset | Heavenly Order (Micro Mirror "Prophet's Family" 53–59; S1 53–55 / S2 56 / S2′ 57–58 / S1′ 59; tanpa pusat) | K4 | Sub-model DRAF (R1/§9A 27); segmentasi alternatif tingkat mikro. K4. |
| K19 | `burujAyahGuide` | QS 85 varian AyahGuide | unset | AyahGuide (A 1–3 ↔ A′ 21–22; B 4–9 ↔ B′ 17–18; C 10–11 ↔ C′ 19–20; pusat 12–16, al-Wadud) | K4 | ⛔ **JANGAN SENTUH** — P-18/§9A 56: varian AyahGuide tetap DRAF di samping model utama Cuypers (pusat 10–11); perselisihan dicatat, bukan diputus dengan fiat. (Model utama: A6, ○.) |
| K20 | `burujHO` | QS 85 cermin HO | unset | Heavenly Order (cermin A–J tingkat klausa, tanpa pusat; J 10–11 ↔ J′ 12 menantang pusat Cuypers 10–11) | K4 | Diagram HO dibaca visual 2026-12-01 (verifikasi-diagram-ho); terverifikasi sebagai DRAF terpisah; jangan digabung dengan Cuypers/AyahGuide. K4. |
| K21 | `burujHOSummary` | QS 85 Thematic Summary HO | unset | Heavenly Order (Thematic Summary; DUA pusat: I′ 12 dan H′ 13) | K4 | Sama seperti K20 (DRAF terpisah; K4). |
| K22 | BELUM TERKUNCI (diduga `sajdah`) | QS 32 | unset | AyahGuide (A 1–3 / B 4–6 / C 7–9 / D 10–14 / E 15–17 poros, ay. 15 ayat sajdah / D′ 18–22 / C′ 23 / B′ 24–27 / A′ 28–30; dibaca penuh 2026-12-01) | K4 | Kelemahan dicatat: C′ hanya 1 ayat; B′/A′ asimetris. HO memberi cincin A–F/F′–A′ (rentang hanya di gambar) — konvergen, bukan konflik. K4: tidak ada jalur naik (sumber tadabbur anonim). |
| K23 | BELUM TERKUNCI (diduga `saba`) | QS 34 | unset | AyahGuide (A 1–9 / B 10–14 / C 15–21 poros: Saba', taruhan Iblis / B′ 22–42 / A′ 43–54; dibaca penuh 2026-12-01) | K4 | Asimetri B′ (21 ayat) vs B (5 ayat) dicatat. Tidak ada model QS 34 di HO. K4. |
| K24 | BELUM TERKUNCI (diduga varian AyahGuide) | QS 61 AyahGuide | unset | AyahGuide (poros D 7–9) | K4 | Varian utama DRAF. K4. |
| K25 | BELUM TERKUNCI (diduga varian HO/Kiradoh) | QS 61 HO/Kiradoh | unset | Heavenly Order/Kiradoh (paralel A 1–3 / B 4 / C 5 / D 6 / A′ 7–8 / B′ 9–11 / C′ 12–13 / D′ 14; cincin E 1–4 / F 5–6 / G 7–9 pusat / F′ 10–13 / E′ 14) | K4 | Rentang numerik TERBACA dari diagram (verifikasi-diagram-ho 2026-12-01); pusat G (7–9) KONVERGEN dengan poros D AyahGuide (7–9) — bukan pusat saingan. Catatan "menunggu pembacaan diagram" sudah bisa dipensiunkan. K4. |
| K26 | `zalzalah` | QS 99 (model utama) | unset | Heavenly Order (pusat 4–6) vs AyahGuide (ay. 5) vs Quran Architecture (linear, tanpa pusat) | K4 | ⛔ **JANGAN SENTUH** — P-13/§9A 51 + 3 diperselisihkan (Bagian 4): pusat TETAP DISPUTED; tiga arah tidak sepakat dan tidak satu pun punya saksi kedua. |
| K27 | `takathurHO` | QS 102 varian HO | unset | Heavenly Order | K4 | Varian HO DRAF; model utama `takathur` (B3, AI 33) adalah jalur validasinya. K4. |
| K28 | `asrHO` | QS 103 varian HO | unset | Heavenly Order | K4 | Sama seperti K27 (model utama `asr`, B4). |
| K29 | `humazahHO` | QS 104 varian HO | unset | Heavenly Order | K4 | Sama seperti K27 (model utama `humazah`, B5). |
| K30 | `kafirun` | QS 109 | unset | Heavenly Order (CERMIN AB/B′A′ — cermin genap, tanpa pusat) | K4 | Label "PARALEL"→"CERMIN" SUDAH mendarat di live (§9A 65; bukan butir terbuka). Rentang ayat per segmen tidak terbaca dari bukti audit — bila diperlukan, baca dari diagram HO (rute browser live); K4 tetap menghalangi naik. |
| K31 | BELUM TERKUNCI (diduga `nasr`) | QS 110 | unset | Quran Architecture (linear 1–2/3) vs model yang ada | K4 | ⛔ **JANGAN SENTUH** — P-21/§9A 59: divergensi QA TETAP DRAF; divergensi bersumber tunggal (QA) dan butuh saksi kedua. Dicatat sebagai divergensi, bukan konflik pusat. |
| K32 | `masad` | QS 111 | unset | Heavenly Order (cincin ABC/B′A′, pusat ay. 3) | K4 | Notasi segmen terkonfirmasi dari data model (A 1 / B 2 / C 3 / B′ 4 / A′ 5); label HO "in Hell" pada A′ sudah dikoreksi (frasa itu tidak ada di ay. 5). **Rentang ayat per segmen (hipotesis A 1 / B 2 / C 3 / B′ 4 / A′ 5) belum terverifikasi dari data model** — perlu konfirmasi tim inventaris B (inventaris prototipe). K4. |
| K33 | `ikhlasHO` | QS 112 varian HO | draft | Heavenly Order | K4 | Varian HO DRAF; jangkar akademik model QS 112 adalah MIDEO 25–26 (C10, ILL 11). K4. |
| K34 | `falaqHO` | QS 113 varian HO | draft | Heavenly Order | K4 | Varian HO DRAF; jangkar akademik model QS 113 adalah MIDÉO 23 (C11, ILL 10). K4. |
| K35 | BELUM TERKUNCI (diduga `naba`) | QS 78 | unset | Heavenly Order (rentang hanya di gambar diagram) | K4 | Butuh baca visual diagram HO (rute browser live, seperti inventaris-C §4/§21) untuk mendokumentasikan rentang; K4 menghalangi naik. |
| K36 | BELUM TERKUNCI (diduga `naziat`) | QS 79 | unset | Heavenly Order (rentang hanya di gambar diagram) | K4 | Sama seperti K35. |
| K37 | BELUM TERKUNCI (diduga `abasa`) | QS 80 | unset | Heavenly Order (rentang hanya di gambar diagram) | K4 | Sama seperti K35. |
| K38 | `maryamHO` | QS 19 varian HO | unset | Heavenly Order, seri 11 bagian (sintesis atas Gökkir 2006; Khan 2019; Alhassen 2016) | K4 | Parts 2–9 (+10–11) dibaca penuh termasuk diagram (inventaris-C §10); inventaris mikro HO dicatat sebagai detail DRAF di bawah varian ini (§9A 32b), bukan model terpisah. K4. |
| K39 | `maryamZakaria` | QS 19 sub-model Zakaria | unset | Heavenly Order (cincin Zakaria 2–11, pusat *raḍiyyā* ay. 6) | K4 | Sub-model DRAF; berdampingan dengan cincin Yahya (K40) tanpa digabung (§9A 32a). K4. |
| K40 | `maryamYahyaHO` | QS 19 sub-model Yahya | unset | Heavenly Order Part 1 (2021-10-08; diagram terbaca visual; arsip `hidden_files/ho19-diagrams/part1-ring-yahya-12-15.png`) | K4 | Cincin Yahya 12–15, A6 (12) / A6′ (15), A7 (13a) / A7′ (14), pusat A8 = *taqiyyā* (13b); pivotIndex 2; 5 segmen (§9A 32a). K4. |
| K41 | `adiyatHO` | QS 100 varian HO | unset | Heavenly Order | K4 | Varian HO DRAF; model utama `adiyat` (B2, AI 33) adalah jalur validasinya. K4. |

### BELUM TERKUNCI — sumber pemetaan tidak teridentifikasi dari sumber yang dibaca sesi ini (3 baris)

| No | Kunci model | Surah | mapStatus | Sumber pemetaan model | Kelas | Alasan kelas / catatan |
|---|---|---|---|---|---|---|
| U1 | BELUM TERKUNCI (diduga `dukhan`) | QS 44 | unset | BELUM TERKUNCI — inventaris-C §21 hanya mendaftar QS 44 sebagai DRAF live tanpa rincian sumber | — | Kelas tidak dapat ditentukan. Perlu cek live (tombol/judul/modelNote) sebelum diklasifikasikan; jangan ditebak. |
| U2 | BELUM TERKUNCI (diduga `muzzammil`) | QS 73 | unset | BELUM TERKUNCI — sama seperti U1 (terdaftar DRAF live tanpa rincian sumber) | — | Sama seperti U1. |
| U3 | BELUM TERKUNCI (diduga `maun`) | QS 107 | unset | BELUM TERKUNCI — sama seperti U1 (terdaftar DRAF live tanpa rincian sumber) | — | Sama seperti U1. |

**Hitungan akhir tabel:** A 23 + B 6 + C 14 + K4 41 + U 3 = **87 model DRAF** ✓ (cocok angka live).
Dapat dikerjakan ronde ini (A non-⛔/non-○ + B non-⛔): A1, A2, A3, A4, A7–A19, A21 (18) + B2–B6 (5) = **23 model**.
Ditahan (⛔): **14 model** (A22, A23, B1, C6, K1, K2, K3, K4, K14, K15, K16, K19, K26, K31).
Bukan target kenaikan (○): **4 model** (A5, A6, A20, C12).
Dilewati ronde ini (C non-⛔): **12 model**. Tanpa jalur naik (K4 non-⛔): **31 model**.
BELUM TERKUNCI: kunci model **35 baris** (A7–A9, A11, A13–A19; C5, C6, C9, C13, C14; K1, K2, K11–K16, K22–K25, K31, K35–K37; U1–U3) + 1 diduga kuat (`inshiqaq`, A10) + sumber pemetaan 3 baris (U1–U3). Rincian di §5.

## §3. Daftar "JANGAN SENTUH" (14 model + 4 butir non-model)

| Model / butir | Putusan §9A | Alasan singkat |
|---|---|---|
| `mulk` (QS 67) | P-03/§9A 41; K2/K6 | Pusat DISPUTED 4 kandidat; tidak ada saksi yang memutuskan. |
| `kahf` (QS 18) | P-04/K1/§9A 42 | Cermin D↔D′/B↔B′/C↔C′ tetap DRAF; kaitan 18:1↔18:109–110 yang TERVALIDASI tidak merembet. |
| `qasas` (QS 28) | P-05/K3/§9A 43 | Fungsi pusat Y (28:64) + P (28:56) tetap DRAF; bukti klasik hanya mendukung batas. |
| `qalam` + `qalamAyahGuide` (QS 68) | P-06/§9A 44; §9A 79–80 | Skema tetap DRAF; tepi pusat DISPUTED 16–32 vs 17–33 (6 lawan 1 di kedua tepi, tetap DISPUTED sebagai pilihan model). |
| `baqarahFarrin2010` (QS 2 varian) | P-09/§9A 47 | Dipertahankan sebagai varian DRAF di samping Farrin 2014 (TERVALIDASI). |
| `zalzalah` + `zalzalahCuypers` (QS 99) | P-13/§9A 51 | Pusat TETAP DISPUTED (HO 4–6 vs AyahGuide ay. 5 vs QA linear); model utama dari 3 yang diperselisihkan (Az-Zalzalah). |
| QS 108 (kunci BELUM TERKUNCI) | P-17/§9A 55 | Varian Divine Speech tetap DRAF; buku belum dibaca (ILL butir 3); atribusi DIPERSELISIHKAN. |
| `burujAyahGuide` (QS 85 varian) | P-18/§9A 56 | Varian AyahGuide tetap DRAF; pusat 12–16 vs Cuypers 10–11 dicatat, bukan diputus. |
| Skema 1 + W–AK (QS 33; kunci BELUM TERKUNCI) | P-20/§9A 58 | Skema 2 Kiradoh dipertahankan sebagai utama TERVALIDASI; keduanya tetap varian DRAF. |
| QS 110 (kunci BELUM TERKUNCI) | P-21/§9A 59 | Divergensi QA (linear 1–2/3) bersumber tunggal, butuh saksi kedua. |
| `alaq` (QS 96 model utama) | §9A 19/40 (P-02) | Model utama dari 3 yang diperselisihkan (Al-'Alaq); varian Zellentin DITAHAN; dissent Zellentin + Sinai + Asnawi. |
| Butir 79–84 (ringkasan status) | 79–84 (DISETUJUI 2026-12-01 18:22 PST) | 79 (catatan bobot saksi QS 68) SUDAH DITERAPKAN 2026-12-02 — bukan lagi butir terbuka; 80 tepi QS 68 tetap DISPUTED; 81/82 kenaikan atribusi SUDAH DITERAPKAN (lihat §4); 83 ringkasan parsial QS 69/74 DITANGGUHKAN (editorial, bukan validasi); 84 cek visual cetak hlm. 599/601 menjadi tugas pengguna. |

**Butir non-model yang juga ditahan (bukan baris tabel, dicatat agar tidak dikerjakan sebagai model):**
Nur B2 (batas 46|47, §9A 46 — blok 41–46/47–57 tetap DRAF; TafsirLab AI justru bertentangan);
QS 38 ay. 27–29 (§9A 57 — penempatan di II A vs III, putusan pengguna; model tripartit Neuwirth
sudah TERVALIDASI); Lapisan 7 (19↔42, §9A 52 — tetap DRAF sebagai lapisan, putusan ambang);
Fatihah imla'i + 3 akar DRAF (§10.4/§10.5, P-10/P-11); QS 51 SRA — **SUDAH NAIK** (§9A 70,
lihat §4, abaikan dari daftar tahan).

## §4. Yang sudah TIDAK DRAF lagi — dikeluarkan dari 87 (4 model) + yang bukan model

| Model / butir | Status kini | Bukti |
|---|---|---|
| `dhariyatSra` (QS 51 varian SRA) | Atribusi → TERVALIDASI, DITERAPKAN 2026-12-02 | §9A 70; artikel Asnawi dkk. 2023 dibaca penuh via 123dok (1.447/1.447 baris); mapStatus "validated"; skema tetap DRAF. |
| `alaqCuypers` (QS 96 varian) | Atribusi → TERVALIDASI, DITERAPKAN 2026-12-02 | §9A 81; bab Gorgias 2012 dibaca penuh via ResearchGate (2.128 baris, hlm. 343–370); skema tetap DRAF; dissent Zellentin + Asnawi tetap dicatat. |
| `layl` (QS 92) | Atribusi → TERVALIDASI, DITERAPKAN 2026-12-02 | §9A 82; AnIsl 34 (2000) dibaca penuh dari IFAO (pusat 12–13); skema tetap DRAF; QS 86–90/82–84/93–98 tetap DRAF. |
| `hijr` (QS 15) | Atribusi → TERVALIDASI (mapStatus "validatedAttr"), DITERAPKAN 2026-12-01 | §9A 50 (P-12, bersyarat P-01 YA); skema Asnawi dkk. 2022 (Reflektika) tetap DRAF sebagai skema. |
| `maidah` (QS 5) | Model TERVALIDASI (bukan DRAF) | Audit 112 model: QS 5 termasuk 23 TERVALIDASI (Opsi A, §9A 17). **ILL butir 1 (*The Banquet* Bab 5 + 13) tetap berjalan** — status hijau model tidak menutup kebutuhan baca Bab 5/13. |
| QS 23 Mu'minun + QS 24 Nur | SEBAGIAN TERVALIDASI (bukan DRAF penuh) | Mu'minun 5/8 segmen; Nur 6/8 segmen. Sisa DRAF-nya (Mu'minun C/C′ + subdivisi Part II 64–108; Nur B2 41–46/47–57) adalah **segmen di dalam model**, bukan model terpisah — tidak masuk hitungan 87. |
| QS 60 Al-Mumtahanah | BELUM ADA MODEL di prototipe | §9A 57 / inventaris-C §14: primer (Ernst 2011, hlm. 163–166) belum terbaca; pusat ay. 7 hanya terverifikasi dari sekunder. Bukan baris DRAF — rute: ILL butir 4. |
| QS 30 Ar-Rum + QS 43 Az-Zukhruf | Bukan model prototipe | Inventaris-C §21: hanya parafrasa HO atas Gold Mine, di luar daftar prioritas. |
| `haqqahCuypers` (QS 69 rinci) | TERVALIDASI (atribusi) | Gelombang 2; bukan DRAF — tidak masuk tabel. |

## §5. Selisih hitungan + kunci yang BELUM TERKUNCI

**Selisih yang dicatat dengan jujur (jangan dipaksakan cocok):**
1. Baseline audit 112 model: enumerasi paragraf DRAF-nya berjumlah **86 bila `maryamNeuwirth`
   dikeluarkan** sebagai TERVALIDASI (atribusi), **87 bila dihitung DRAF-badge**. Audit sendiri
   menulis "87 DRAF" — inventaris ini mengikuti angka audit (Neuwirth sebagai baris DRAF-badge,
   lihat §0(a)). Bila cek live membuktikan Neuwirth hijau, inventaris ini kelebihan 1 baris.
2. `qalam`: §9A 44 menyebut mapStatus "validated" — bila live, DRAF = 86 dan hijau = 29,
   bertentangan dengan angka live Section 4 (87/28). Inventaris ini mengikuti angka live
   (lihat §0(b)). Salah satu dari (a)/(b) — atau keduanya — akan bergeser ±1 setelah cek live;
   **angka 87 di tabel ini bersandar pada asumsi di §0, bukan pada baca live**.
3. "draft 7": rekonstruksi 6 terkonfirmasi + 1 diduga kuat (`inshiqaq`) — lihat §0(c).
4. Kartu Bagian 4 ("backlog DRAF 52 sumber populer / 32 primer belum dibaca / 3 diperselisihkan"
   = 87) **tidak** direkonsiliasi per baris ke tabel ini: kelompok "32 primer belum dibaca"
   di kartu itu tidak sama dengan Kelas C di sini (14) karena kartu menghitung per surah/sumber,
   sedangkan tabel ini menghitung per model dan memisahkan K4 (41). Selisih klasifikasi ini
   dicatat, bukan disamakan.

**Kunci model BELUM TERKUNCI (35 baris):** A7 (QS 81), A8 (QS 82), A9 (QS 83), A11 (QS 86),
A13 (QS 89), A14 (QS 90), A15 (QS 93), A16 (QS 94), A17 (QS 95), A18 (QS 97), A19 (QS 98),
C5 (QS 77 UIN), C6 (QS 108), C9 (QS 106), C13 (QS 19 Gökkir), C14 (QS 91), K1 (QS 18),
K2 (QS 67), K11 (QS 76), K12 (QS 77 AyahGuide), K13 (QS 77 HO), K14 (QS 28), K15 (QS 33 Skema 1),
K16 (QS 33 W–AK), K22 (QS 32), K23 (QS 34), K24 (QS 61 AyahGuide), K25 (QS 61 HO/Kiradoh),
K31 (QS 110), K35 (QS 78), K36 (QS 79), K37 (QS 80), U1 (QS 44), U2 (QS 73), U3 (QS 107).
Alasan umum: sumber prototipe live (tombol/judul/modelNote) tidak ada di workspace; kunci-kunci
ini hanya dapat dikunci dengan membaca live atau berkas sumber prototipe. Dugaan yang dicantumkan
(`takwir`, `kahf`, `mulk`, `naba`, dst.) mengikuti konvensi penamaan kunci yang terverifikasi
(`kafirun`, `masad`, `layl`, `fil`, `jinn`, `nuh`) — **dugaan, bukan kunci**.
**Terkunci penuh: 51 baris; diduga kuat: 1 baris (`inshiqaq`, A10).**

**mapStatus yang belum terverifikasi live:** semua "unset" (80 baris) berarti "tidak ada mapStatus
yang ditemukan di sumber yang dibaca sesi ini" — verifikasi live atas 80 baris itu masih terbuka;
khususnya `qalam` (§0(b)) dan `maryamNeuwirth`/`qiyamahSRA`/`muddaththirCuypers` (badge DRAF
vs atribusi TERVALIDASI).

## §6. Daftar sumber (dipakai sesi ini)

- `standar-korpus.md` §9 (K1/K2/K3/K4/K6), §9A butir 1–84, §10.
- `hidden_files/validasi-menyeluruh-inventaris-prototipe.md` (audit 112 model).
- `hidden_files/validasi-menyeluruh-inventaris-A.md` (kelas a/b/c; A-01–A-14, B-01–B-12, C-01–C-16).
- `hidden_files/validasi-menyeluruh-inventaris-B.md` (Lapisan 1–7; §7 layFoot/QS 109/QS 111/QS 85).
- `hidden_files/validasi-menyeluruh-inventaris-C.md` (§1–§26; per-surah DRAF).
- `hidden_files/validasi-menyeluruh-inventaris-D.md`.
- `hidden_files/validasi-lanjutan-2026-12-01.md` (§9A 65–84; butir 79–84 DISETUJUI 2026-12-01 18:22 PST).
- `hidden_files/validasi-lanjutan-tim-B-sumber.md` (butir 3/5/6/7/14/15 + daftar URL verbatim).
- `hidden_files/validasi-menyeluruh-riset-qs96.md` (Zellentin + Asnawi dibaca penuh; koreksi StRBS 20).
- `hidden_files/abdel-haleem-2020-qs19.md` (Abdel Haleem 2020 dibaca penuh).
- `hidden_files/daftar-ill-ptiq.md` (11 butir ILL + opsi email penulis).
- `hidden_files/akses-gratis-alternatif.md` (jalur gratis yang dicoba/gagal).
- Payload: `payload-prototipe-qs69-cuypers-2026-12-01.md`, `payload-prototipe-qs74-cuypers-2026-12-01.md`,
  `payload-prototipe-alaqCuypers-2026-12-01.md`, `payload-prototipe-layl-2026-12-01.md`,
  `payload-prototipe-qs19-abdel-haleem-2026-12-01.md`, `payload-prototipe-qs19-yahya-2026-12-01.md`,
  `payload-prototipe-qs68-tim-C-2026-12-01-DISETUJUI.md`, `payload-prototipe-timA-butir2-2026-12-01.md`,
  `payload-prototipe-terjemahan-minggu5-2026-12-01.md`, `payload-prototipe-islahi-pairlist-2026-12-01.md`,
  `payload-prototipe-gharnathi-draf-2026-12-01.md`, `payload-prototipe-tanasuq-lapisan2-2026-12-01.md`.
- `hidden_files/model_baqarah_farrin2010_block.js`; `hidden_files/juz-amma-minggu-7.md` (§10, blok `ikhlas`/`ikhlasHO`/`falaq`/`falaqHO`/`nas` bermapStatus "draft");
  `hidden_files/perbaikan-mulk-penamaan.md` (mulk mapStatus "draft").
- `hidden_files/validasi-menyeluruh-riset-qs74-qs96-muminun-qs69.md`; `hidden_files/validasi-geometri-menyeluruh-2026-12-01.md`.

---
*Catatan akhir: berkas ini inventaris, bukan putusan. Setiap kenaikan status tetap butuh putusan
pengguna (satu rekomendasi per butir, seperti §9A 79–84). Tim validasi otomatis gelombang 1
bekerja dari Kelas A (18 model) + Kelas B non-⛔ (5 model); Kelas C dilewati; K4 dan ⛔ tidak disentuh.*
