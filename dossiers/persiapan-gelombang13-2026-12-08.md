# Persiapan Gelombang 13 — Lab Geometri Al-Qur'an

**Tanggal:** 2026-12-08
**Status:** USULAN — riset + usulan saja. Bukan putusan validasi, bukan penerapan. Tidak ada butir §9A baru dalam laporan ini; tidak ada yang diklaim TERVALIDASI.
**Koordinator:** Koordinator Persiapan Gelombang 13 (subagen, sesi 2026-12-08)
**Dasar:** pilihan pengguna 2026-12-08 16:27 PST ("Berurutan dari pilihan atas ke bawah", butir ketiga dari tiga, sesudah pengisian terjemahan nisa/rahman dan BookReader Fatiha).

---

## 0. Ringkasan eksekutif

Prototipe `prototipe-geometri-al-qur-an` saat ini: **204 model — 139 hijau (50 `validated` + 89 `validatedAttr`), 63 DRAF, 2 SEBAGIAN** (Nur 6/8, Mu'minun 5/8). L1 = 43 pasangan Islahi + 7 suplemen. Hero news: Wave 12 → 11 → 10 → 9.

Inventaris 63 model DRAF (dibaca dari berkas live, hanya-baca) direkonsiliasi persis dengan hero: **49 bersumber populer** (Heavenly Order / AyahGuide / QuranClub / QuranCodex — tidak cukup untuk TERVALIDASI menurut K4), **10 belum dibaca** (label fungsi `draftReason`), **4 DISPUTED**.

**Temuan terpenting sesi ini** — sapuan penuh `modelNote` (ID) ke-63 model DRAF menemukan 41 model menyebut kata "TERVALIDASI", tetapi hampir semuanya soal *bagian* yang tervalidasi atau atribusi *model lain*. Empat model catatan modelnya sendiri mengklaim **atribusi-sendiri TERVALIDASI** sementara `mapStatus`-nya belum pernah diset — tetapi pemeriksaan lanjutan (MODEL_NAMES + literal `RING_MODELS`) menunjukkan **dua di antaranya sudah punya varian tervalidasi terpisah** (`haqqahCuypers` dan `muddaththirCuypers`, keduanya `validated`), sehingga yang benar-benar menjadi kandidat pembukuan tinggal **2 model**:

1. `dharriyatFarahi` (QS 51) — model sekuensial Farahi; atribusi TERVALIDASI per §9A 26 Opsi A.
2. `baqarahFarrin2010` (QS 2, varian) — artikel Farrin 2010 dibaca penuh; atribusi TERVALIDASI, skema DRAF.

Keduanya adalah **verifikasi-ulang, bukan riset baru**: sumber primernya sudah tersedia/terbaca. Mereka membentuk inti usulan Gelombang 13. (Alasan `haqqah`/`muddaththir` bukan kandidat: §2.3–§2.4.)

**Usulan cakupan Gelombang 13 (satu hari kerja, pola Gelombang 11/12):**

| # | Butir | Jenis | Dampak bila disetujui pengguna |
|---|-------|-------|-------------------------------|
| 1 | Verifikasi + pembukuan 2 model atribusi-sudah-TERVALIDASI (`dharriyatFarahi`, `baqarahFarrin2010`) — satu tim, dua sub-model | Verifikasi-ulang + pembukuan `mapStatus` → `validatedAttr` | Hero 139 → **141**; DRAF 63 → **61** |
| 2 | `zalzalahCuypers` (QS 99) — baca AnIsl 33 §1.1, hlm. 35–38; verifikasi kiasme, pusat ay. 5; upgrade atribusi varian saja | Riset (satu tim) | Hero 141 → **142**; DRAF 61 → **60** |
| 3 | Sapuan verbatim penuh ayat tengah terjemahan nisa/rahman | Verifikasi terjemahan (bukan validasi) | — |
| 4 | 42 kalimat tombol pemilih kedaluwarsa di modelNote | Perbaikan teks (bukan validasi) | — |

**Butir kondisional** (di luar inti; perlu putusan pengguna *sebelum* dikerjakan): `mursalatUIN` (BAB IV tesis tidak ada dalam berkas terbuka; item penuh butuh login digilib — plus pertanyaan ambang: tesis magister bukan artikel peer-review) dan verifikasi visual tamhid Urdu QS 29 (BookReader; bukan putusan validasi).

**Yang sengaja TIDAK diusulkan:** semua model terblokir ILL (10 model — dikoreksi dari 9; Lampiran B memuat 10 kunci unik), semua pusat DISPUTED yang menunggu putusan pengguna (Mulk, QS 96, QS 99 utama, tepi QS 68, QS 51 SRA), QS 3 dan QS 12 (terblokir), QS 78–80 (usul ILL gabungan menunggu putusan), 49 model populer (tidak bisa naik tanpa sumber primer/klasik — K4), dan utang tangkapan teks literal Bagian 4 (butuh prototipe dibagikan publik — belum disetujui pengguna).

---

## 1. Inventaris 63 model DRAF

### 1.1 Metode

- Sumber: berkas live prototipe `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`, literal `RING_MODELS` (baris 1607–12121), diparse dengan skrip Python (hanya-baca; tidak ada yang diedit).
- Aturan penghitungan mengikuti logika `renderValSummary` prototipe: model tanpa `mapStatus` terhitung DRAF; `validated`/`validatedAttr` = hijau; `partial`/`mixed`/`scheme` = SEBAGIAN.
- Rekonsiliasi: **204 model = 139 hijau + 63 DRAF + 2 SEBAGIAN** — cocok persis dengan hero. (Parser: 10 model memakai kunci JSON berpetik `"mapStatus":...`; 3 model `duha`, `sharh`, `tin` didefinisikan di kolom 0; judul/sumber model JSON membentang beberapa baris — sudah ditangani.)
- Klasifikasi alasan memakai fungsi `draftReason` prototipe: **pop 49 / unread 10 / disp 4**. Koreksi atas label "unread" ada di §2 (4 dari 10 ternyata sudah dibaca).

### 1.2 Daftar 63 kunci DRAF

`baqarahFarrin2010`, `kahf`, `maryamNeuwirth`, `maryamHO`, `maryamCZ`, `maryamZakaria`, `maryamYahyaHO`, `mulk`, `qasas`, `ahzab1`, `ahzabWak`, `ahzabBattle`, `ahzabKeluarga`, `qalamAyahGuide`, `dharriyatFarahi`, `haqqah`, `maarij`, `maarijHO`, `nuh`, `nuhHO`, `jinn`, `muzzammil`, `muddaththir`, `qiyamah`, `hadid`, `hadidS2`, `hadidS3`, `hadidMini`, `insan`, `dukhan`, `saba`, `burujAyahGuide`, `burujHO`, `burujHOSummary`, `shams`, `naba`, `abasa`, `alaq`, `zalzalah`, `quraysh`, `maun`, `kawthar`, `kafirun`, `nasr`, `masad`, `saff`, `saffKiradoh`, `mursalat`, `mursalatUIN`, `mursalatHO`, `sajdah`, `adiyatHO`, `takathurHO`, `asrHO`, `humazahHO`, `fil`, `zalzalahCuypers`, `filQuraysh`, `ikhlas`, `ikhlasHO`, `ikhlasCuypers`, `falaq`, `falaqHO`.

Tabel lengkap per model (kunci, alasan `draftReason`, sumber singkat) ada di **Lampiran A**.

### 1.3 Kelompok alasan DRAF

**A. Populer — 49 model.** Sumber satu-satunya Heavenly Order / AyahGuide / QuranClub / QuranCodex (atau varian HO dari model utama yang sudah tervalidasi). Menurut K4 (§9), sumber populer saja **tidak cukup untuk TERVALIDASI**. Model-model ini tidak bisa naik tanpa sumber primer (artikel peer-review yang dibaca penuh) atau klasik (al-Biqa'i / al-Suyuti / al-Zarkasyi dari primer) yang mendukung skemanya. Daftar: `kahf`, `maryamHO`, `maryamZakaria`, `maryamYahyaHO`, `qasas`, `ahzab1`, `ahzabWak`, `ahzabBattle`, `ahzabKeluarga`, `qalamAyahGuide`, `maarij`, `maarijHO`, `nuh`, `nuhHO`, `jinn`, `muzzammil`, `qiyamah`, `hadid`, `hadidS2`, `hadidS3`, `hadidMini`, `insan`, `dukhan`, `saba`, `burujAyahGuide`, `burujHO`, `burujHOSummary`, `naba`, `abasa`, `quraysh`, `maun`, `kafirun`, `nasr`, `masad`, `saff`, `saffKiradoh`, `mursalat`, `mursalatHO`, `sajdah`, `adiyatHO`, `takathurHO`, `asrHO`, `humazahHO`, `fil`, `filQuraysh`, `ikhlas`, `ikhlasHO`, `falaq`, `falaqHO`.

Catatan: beberapa model pop adalah *varian* dari model utama yang sudah `validatedAttr` (`qalamAyahGuide` dari `qalam` SRA; `burujAyahGuide`/`burujHO`/`burujHOSummary` dari `buruj` Cuypers; `ahzab1`/`ahzabWak`/`ahzabBattle`/`ahzabKeluarga` dari `ahzab` Kiradoh; `adiyatHO`/`takathurHO`/`asrHO`/`humazahHO` dari model Cuypers yang sudah tervalidasi). Varian-varian itu tetap DRAF karena sumbernya populer — benar sebagai DRAF, bukan kekeliruan pembukuan.

**B. Belum dibaca — 10 model** (label `draftReason`): `baqarahFarrin2010`, `maryamNeuwirth`, `maryamCZ`, `dharriyatFarahi`, `haqqah`, `muddaththir`, `shams`, `mursalatUIN`, `zalzalahCuypers`, `ikhlasCuypers`. **Koreksi: 4 dari 10 ini ternyata sudah dibaca** — lihat §2. Enam yang benar-benar belum dibaca: `maryamNeuwirth` (ILL butir 5), `maryamCZ` (ILL butir 6), `shams` (pusat 9–10 sudah dibaca dari primer IFAO; analisis luarnya di MIDEO 22 = ILL butir 12, atau Apocalypse hlm. 144–153 = ILL butir 2), `mursalatUIN` (BAB IV tidak ada dalam berkas terbuka — §3.3), `zalzalahCuypers` (AnIsl 33 belum dibuka sesi ini — §3.2), `ikhlasCuypers` (salinan pihak ketiga almuslih.org dibaca penuh 2186/2186 baris tetapi provenansinya belum terverifikasi; ILL butir 11 tetap berdiri).

**C. DISPUTED — 4 model:** `mulk` (pusat DISPUTED, 4 kandidat, §9A 41), `alaq` (skema QS 96 DISPUTED — Zellentin 2021 menolak struktur konsentris Cuypers; varian `alaqAsnawi` + `alaqCuypers` sudah `validatedAttr`; tidak ada model utama per §9A 40), `zalzalah` (pusat QS 99 DISPUTED — HO 4–6 vs AyahGuide ay. 5 vs Quran Architecture linear), `kawthar` (atribusi Divine Speech DIPERSELISIHKAN; skema dari HO; Quran Architecture mengonfirmasi pembagian per-ayat 1/2/3; rute primer Divine Speech Bab 12 = ILL butir 3).

### 1.4 Model yang atribusi-sendiri TERVALIDASI tapi skema DRAF — sudah hijau (bukan DRAF)

Untuk menghindari salah baca inventaris: model `qalam` (QS 68, SRA) dan `hijr` (QS 15, Reflektika) **tidak ada** dalam daftar 63 DRAF — keduanya `validatedAttr` (atribusi TERVALIDASI, skema DRAF). Preseden inilah yang dipakai Butir 1 (§4.1): `mapStatus: validatedAttr` berarti "atribusi tervalidasi, skema tetap DRAF".

---

## 2. Koreksi penting: label "unread" keliru untuk 4 model (temuan sapuan modelNote)

Sapuan penuh teks `modelNote` (ID) ke-63 model DRAF (sesi ini, 2026-12-08) menemukan **41 dari 63** modelNote menyebut kata "TERVALIDASI". Hampir semuanya **bukan** klaim atribusi-sendiri, melainkan:

- penegasan bahwa sumber populer "tidak cukup untuk TERVALIDASI" (K4) — contoh: `maryamHO`, `maryamZakaria`, `maryamYahyaHO`, `maarijHO`, `nuhHO`, `muzzammil`, `qiyamah`, `hadid`/`hadidS2`/`hadidS3`/`hadidMini`, `insan`, `naba`, `abasa`, `adiyatHO`, `takathurHO`, `asrHO`, `humazahHO`, `fil`;
- kaitan/bagian yang tervalidasi dari sumber klasik, sementara skema cincinnya tetap DRAF — contoh: `kahf` (kaitan sekuensial al-Biqa'i D→D′ TERVALIDASI, pasangan cermin DRAF), `mulk` (kaitan awal–akhir 67:1–2 ↔ 67:30 TERVALIDASI, pusat DISPUTED), `qasas` (Y = 28:64 TERVALIDASI, makro A–B–A′ DRAF), `shams` (hanya pusat 9–10 TERVALIDASI sebagai atribusi Cuypers, pembagian luar inferensi);
- atribusi model *utama* yang sudah hijau, disebut di dalam catatan *varian* DRAF — contoh: `ahzab1`/`ahzabWak` (model utama Skema 2 Kiradoh TERVALIDASI), `burujAyahGuide`/`burujHO` (model utama Cuypers AnIsl 35 TERVALIDASI sebagai atribusi), `qalamAyahGuide` (model utama SRA — catatannya menulis "tetap DRAF" dalam arti skema DRAF; model utamanya sendiri `validatedAttr`, lihat §1.4);
- penegasan eksplisit bahwa model "tetap DRAF dan TIDAK naik ke TERVALIDASI" — contoh: `maryamNeuwirth`, `dukhan`, `saba`, `sajdah`.

**Empat model yang catatan modelnya sendiri mengklaim atribusi-sendiri TERVALIDASI** sementara `mapStatus` belum pernah diset (terhitung DRAF) — tetapi dua di antaranya (`haqqah`, `muddaththir`) ternyata sudah punya **varian tervalidasi terpisah** di prototipe (`haqqahCuypers` dan `muddaththirCuypers`, keduanya `mapStatus: validated`), sehingga model DRAF-nya sengaja tetap DRAF (skema kasar di samping varian presisi yang sudah tervalidasi — "PENAMBAHAN, bukan pengganti", per catatan varian). Dua sisanya (`dharriyatFarahi`, `baqarahFarrin2010`) tidak punya duplikat — dirinci di §2.1–§2.2 — dan merekalah kandidat pembukuan. Alasan `haqqah`/`muddaththir` bukan kandidat dirinci di §2.3–§2.4. Status DRAF keempat model ini berasal dari keputusan pengguna 2026-11-30 ("baca primer dulu, baru masukkan"), dan primernya kini sudah dibaca; yang tertinggal bagi dua kandidat hanyalah verifikasi-ulang + putusan pengguna untuk menyetel `mapStatus`.

### 2.1 `dharriyatFarahi` (QS 51) — atribusi TERVALIDASI, model sekuensial

- Klaim: model sekuensial Farahi atas QS 51; atribusi TERVALIDASI per **§9A 26 Opsi A** (bukan cincin; label "Farahi–Islahi" untuk QS 51 dilarang).
- Sumber: Ḥamīd al-Dīn Farāhī, tafsir QS 51 dalam *A Study of the Qur'anic Oaths* (terj. Tariq Hashmi).
- Yang perlu dilakukan tim Gelombang 13: konfirmasi §9A 26 dari standar; tidak ada sumber baru yang perlu dibaca. Usulan: `mapStatus` → `validatedAttr` (sejajar `hijr`/`qalam`: atribusi tervalidasi, skema bukan-cincin/DRAF).
- Catatan kejujuran: model ini **bukan** cincin; menandainya `validatedAttr` tidak berarti QS 51 punya cincin tervalidasi. Sengketa batas internal SRA (4|5 Bagian 1, §9A 13 — tabel vs prosa bertentangan) adalah soal terpisah dan tetap DRAF; bukan bagian butir ini.

### 2.2 `baqarahFarrin2010` (QS 2, varian) — atribusi TERVALIDASI, skema DRAF

- Klaim (modelNote): "Atribusi TERVALIDASI (artikel 2010 dibaca penuh); skema tetap DRAF — P-09: buku 2014 tetap model utama, pembagian 2010 diawetkan sebagai varian berlabel, bukan dihapus."
- Sumber: Raymond Farrin, «Surat al-Baqara: A Structural Analysis», *The Muslim World* 100 (2010): 17–32 — PDF archive.org dibaca penuh (per kolom sumber model). Cincin 9 bagian A–B–C–D–E–D′–C′–B′–A′, poros E 142–152 (sama persis dengan poros D model utama).
- Yang perlu dilakukan tim: verifikasi-ulang dari PDF archive.org bahwa artikel 2010 memang membagi demikian (tabel paralel leksikal + latch 102–103 dan 243–253, per catatan). Usulan: `mapStatus` → `validatedAttr` (varian berlabel; model utama `baqarah` tidak berubah).
- Catatan kejujuran: menaikkan varian ini tidak mengubah apa pun tentang model utama; poros keduanya sama (142–152).

### 2.3 `haqqah` (QS 69) — BUKAN kandidat: varian tervalidasi sudah ada

- Model DRAF `haqqah` ("Struktur cermin — Al-Haqqah (QS 69), Cuypers, MIDÉO 39 (2024): judul 1–3 + badan ABA′ 4–12 / 13–37 / 38–52") memang mencatat klaim "Skema TERVALIDASI sebagai atribusi Cuypers dari sintesis akhir artikel (§179–§184)" — dan verifikasi sesi ini mengonfirmasi HTML MIDÉO 39 terbuka gratis (https://journals.openedition.org/mideo/9262), §14 mengonfirmasi tripartisi 1–12 / 13–37 / 38–52, §179 ditemukan verbatim ("La sourate apparaît finalement comme *une séquence composée de deux passages* : le premier (1-3)… sert de titre à la sourate. Le second (4-52)… composé de trois parties."), §187 mengonfirmasi pembingkai ḤQQ (1–3/51).
- **Tetapi:** prototipe sudah memuat model terpisah **`haqqahCuypers`** (baris 5992, `mapStatus: validated`): "Al-Haqqah (QS 69) — Cuypers 2024: sekuens 1–52, Passage judul 1–3 + tubuh ABA', pusat 13–37 (TERVALIDASI atribusi)" — sumber yang sama, HTML yang sama "dibaca penuh dan diverifikasi kata-per-kata per nomor §". Catatannya: "MASUK PROTOTIPE sebagai model ke-2 QS 69 (di samping model QS 69 lain yang tetap live — kunci haqqah, skema Cuypers kasar 4 segmen, DRAF) — PENAMBAHAN, bukan pengganti."
- **Kesimpulan:** atribusi Cuypers atas QS 69 **sudah** tervalidasi di prototipe lewat `haqqahCuypers`. Model DRAF `haqqah` adalah skema kasar yang sengaja tetap live di samping varian presisi — menaikkan `mapStatus`-nya akan menduplikasi model tervalidasi yang sudah ada. **Bukan kandidat pembukuan.** Satu observasi kecil (bukan usulan): catatan model DRAF `haqqah` tidak merujuk ke `haqqahCuypers`; rujukan silang sebaris bisa ditambahkan bila parent menganggap perlu — bukan bagian Gelombang 13.

### 2.4 `muddaththir` (QS 74) — BUKAN kandidat: varian tervalidasi sudah ada

- Model DRAF `muddaththir` ("Struktur cermin — Al-Muddaththir (QS 74), Cuypers, Jedidi, Larbes & Warrach 2014: AXA′ — A 1–30 / X 31 / A′ 32–56") memang mencatat klaim "Skema AXA′ TERVALIDASI sebagai atribusi Cuypers dkk. (hlm. 3)" — sumber: *Studia rhetorica* 37 (12.12.2014), 16 hlm., "teks primer (PDF resmi Retorica Biblica e Semitica) dibaca langsung" (per kolom sumber model). Nuansa ay. 31 dijaga di modelNote (label "tambahan Madinah 623/624" adalah pendapat Blachère yang dikutip hlm. 2, bukan temuan Cuypers; pernyataan Cuypers dkk. hlm. 16: «le v. 31 apparaît comme un ajout postérieur au reste de la sourate», namun «tout à fait à sa place» sebagai pusat).
- **Tetapi:** prototipe sudah memuat model terpisah **`muddaththirCuypers`** (baris 6448, `mapStatus: validated`): "Al-Muddaththir (QS 74) — Cuypers dkk. 2014: cincin AXA', pusat ayat 31 (TERVALIDASI atribusi; skema tetap DRAF)" — PDF yang sama "dibaca penuh; atribusi TERVALIDASI, skema DRAF". Catatannya: "model ke-2 QS 74 (di samping model QS 74 lain yang tetap live — kunci muddaththir, skema Cuypers kasar 3 segmen, DRAF)".
- **Kesimpulan:** sama seperti §2.3 — atribusi Cuypers dkk. atas QS 74 **sudah** tervalidasi lewat `muddaththirCuypers`; model DRAF `muddaththir` adalah skema kasar yang sengaja tetap live. **Bukan kandidat pembukuan.** (Catatan kecil: pembuka modelNote `muddaththirCuypers` masih menulis "MASUK PROTOTIPE sebagai DRAF" — kalimat yang kedaluwarsa mengingat `mapStatus`-nya `validated` dan judulnya sendiri menulis TERVALIDASI; perbaikan sebaris itu, bila diinginkan, adalah pekerjaan teks — bukan bagian Gelombang 13.)

---

## 3. Peringkat kandidat Gelombang 13

Peringkat berdasarkan **kedekatan bukti** (bukan besarnya surah atau urutan juz). Aturan pacing berlaku: penugasan berikutnya mengikuti capaian hari ini, bukan rencana juz yang sudah ditetapkan.

### Peringkat 1 — Verifikasi-ulang 2 model pembukuan (§2.1–§2.2)

Bukti sudah dibaca; yang tertinggal hanya verifikasi-ulang + putusan pengguna. Risiko terendah, dampak hero terbesar (2 model). Tidak butuh sumber baru, tidak butuh ILL, tidak butuh login. (`haqqah`/`muddaththir` dikeluarkan dari peringkat ini sesudah pemeriksaan duplikat — §2.3–§2.4.)

### Peringkat 2 — `zalzalahCuypers` (QS 99)

- **Sumber:** Michel Cuypers, «Structures rhétoriques des sourates 99 à 104», *Annales islamologiques* 33 (1999), hlm. 31–62; §1.1 (hlm. 35–38) memuat kiasme QS 99 di sekitar pusat ay. 5 (model: A 1–2 / B 3–4 / x 5 / B′ 6 / A′ 7–8).
- **Status bukti:** artikel **belum dibuka sesi ini** — tetapi keberadaannya terkonfirmasi: bibliografi IDEO (ideo-cairo.org) mencatat "« Structures rhétoriques des sourates 99 à 104 », *Annales islamologiques* 33, 1999, pages 31‒62" (dicek sesi ini, 2026-12-08). Rute IFAO sudah terbukti untuk AnIsl 34 (§7 QS 96), AnIsl 35 (QS 85–90) dan AnIsl 37 (QS 81–84) — §9A 72 mencatat AnIsl 33 "tersedia via rute IFAO yang sama (tidak dibuka sesi ini)".
- **Risiko akses (kecil, dicatat jujur):** URL artikel AnIsl 33 yang persis **tidak ditemukan** lewat pencarian sesi ini (pencarian hanya mengembalikan bibliografi IDEO; Persée hanya menyimpan AnIsl jilid 1–22, sampai 1987 — jilid 33 tahun 1999 tidak ada di Persée). Tim harus melacak URL artikel dari halaman edisi di situs IFAO (pola yang terbukti: `ifao.egnet.net/anisl/034/...`, `/anisl/35/...`, `/anisl/037/...`). Bila ternyata tidak dapat diakses, butir ini dicatat terblokir — jangan dipaksakan.
- **Batas usulan:** yang diusulkan naik hanyalah **atribusi varian** `zalzalahCuypers` (sejajar `alaqCuypers`). Sengketa pusat QS 99 **tidak** diselesaikan oleh butir ini: model utama `zalzalah` tetap DRAF (HO 4–6 vs AyahGuide ay. 5 vs Quran Architecture linear). Bila tim menemukan Cuypers justru mendukung salah satu pusat, itu dicatat sebagai temuan — putusannya tetap di tangan pengguna.
- **Dampak bila disetujui:** hero 141 → 142; DRAF 61 → 60.

### Peringkat 3 (kondisional) — `mursalatUIN` (QS 77)

- **Sumber:** Rida Sopiah Wardah, «Analisis Struktur Surah dan Dimensi Retorika dalam Surah al-Mursalāt», tesis magister, UIN Sunan Kalijaga Yogyakarta, 2025 (pembimbing: Dr. Phil. Mu'ammar Zayn Qadafy, M.Hum.). Tabel cincin ada di **BAB IV (hlm. 64/82)** — belum pernah dibaca ("berkas 401 tidak diakses", §9A 143).
- **Verifikasi sesi ini (2026-12-08):** halaman rekaman digilib (digilib.uin-suka.ac.id/id/eprint/73241/) berhasil dibuka dan mengonfirmasi tesisnya (2025, NIM 23205031066, deposit 02 Okt 2025). Abstraknya mengonfirmasi cincin tujuh segmen yang berpusat pada "ancaman dan balasan bagi para pendusta", memakai kerangka Farrin + Nevin Reda (inklusio *yaumul faṣl*, iqtisas dari akhir QS 76, tiga fokus Reda). **Tetapi:** halaman itu menulis "Actions (login required)" — item penuh butuh login; dan berkas terbuka yang ada hanya memuat **BAB I, BAB V, dan Daftar Pustaka** (per §9A 143) — BAB IV tidak ada di dalamnya.
- **Dua putusan pengguna dibutuhkan sebelum butir ini bisa dikerjakan:**
  1. **Rute akses:** apakah pengguna menyetujui pembuatan akun/login digilib UIN (atau rute lain, mis. menghubungi penulis) untuk membaca BAB IV? Koordinator tidak membuat akun tanpa persetujuan pengguna.
  2. **Ambang:** P-01/§9A 39 mensyaratkan artikel peer-review yang dibaca penuh untuk atribusi TERVALIDASI. Tesis magister adalah karya akademik yang dibimbing, tetapi **bukan** peer-review. Apakah pengguna menerima tesis magister 2025 sebagai cukup untuk `validatedAttr` (dengan label sumber yang jujur), atau model ini tetap DRAF dengan tesis sebagai sumber yang dikutip? Tanpa putusan ambang ini, membaca BAB IV pun tidak menghasilkan kenaikan status.
- **Rekomendasi koordinator:** jangan masukkan ke inti Gelombang 13. Sajikan sebagai butir kondisional bersama usulan; kerjakan hanya bila kedua putusan di atas dijawab "ya".

### Bukan kandidat — butuh putusan pengguna (bukan riset)

- **Pusat DISPUTED:** Mulk (4 kandidat, §9A 41); QS 96 — skema DISPUTED (Zellentin 2021 menolak konsentris Cuypers; varian sudah `validatedAttr`; tidak ada model utama per §9A 40); QS 99 utama (tiga kandidat pusat); tepi QS 68 (16–32 vs 17–33, §9A 80 — butuh studi pembanding); QS 51 SRA — batas internal 4|5 Bagian 1 diturunkan TERVALIDASI → DRAF (§9A 13) karena tabel vs prosa bertentangan.
- **QS 15 sudah diputuskan** (§9A 50: pusat Reflektika 2022 menjadi model utama beratribusi; skema tetap DRAF, atribusi TERVALIDASI; model `hijr` sudah `validatedAttr`) — bukan item Gelombang 13.
- **Pertanyaan pembukuan terpisah untuk pengguna** (bukan butir Gelombang 13): apakah model utama `alaq` (QS 96) perlu ditandai `validatedAttr` — catatan modelnya sendiri menulis "Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 34, 2000, §7)" — sejajar `hijr`, sementara skemanya tetap DISPUTED dan tetap tanpa model utama per §9A 40? Koordinator tidak mengusulkan jawabannya; ini pertanyaan, bukan rekomendasi.

### Bukan kandidat — terblokir ILL (jangan dikerjakan; ILL+PTIQ ditunda pengguna 2026-12-08 12:38 PST)

`maryamNeuwirth` (ILL 5, Neuwirth *Studien* hlm. 269), `maryamCZ` (ILL 6, Zahniser Bab 4), `shams` (ILL 2 Apocalypse hlm. 144–163 dan ILL 12 MIDEO 22 — pusat 9–10 sudah tervalidasi; pembagian luarnya yang terblokir), `kawthar` + `burujAyahGuide` (ILL 3, *Divine Speech* Bab 12), `fil` (ILL 10, MIDEO 23), `ikhlasCuypers` (ILL 11, MIDEO 25–26 — salinan almuslih.org sudah dibaca penuh tetapi provenansinya belum terverifikasi, jadi ILL 11 tetap berdiri), trio `hadid`/`hadidS2`/`hadidS3` (ILL 8 Abdel Haleem 2008 dan ILL 9 Archer). ILL 13 (Farrin/Baalbaki 2014, klaim cincin QS 114) tidak memblokir model DRAF mana pun — model QS 114 yang ada di prototipe, `nas` (paralel HO, bukan cincin), sudah `validated` (atribusi TERVALIDASI; skema tetap DRAF). QS 78–80 (`naba`, `abasa`, plus `naziat` yang sudah hijau sebagian) — usul ILL gabungan tetap menunggu putusan pengguna (§9A 144–146).

### Bukan kandidat — 49 model populer

Tidak ada satu pun dari 49 model pop yang bisa naik dalam Gelombang 13: menurut K4, Heavenly Order / AyahGuide / QuranClub / QuranCodex saja tidak cukup untuk TERVALIDASI, dan tidak ada sumber primer/klasik baru yang teridentifikasi untuk skema-skema itu dalam inventaris ini. Satu-satunya jalan naik bagi mereka adalah ditemukannya sumber primer yang dibaca penuh (atau saksi klasik dari primer) — tidak ada yang seperti itu dalam cakupan hari ini.

---

## 4. Usulan cakupan Gelombang 13 (satu hari kerja)

Pola Gelombang 11/12: 3–4 butir, tim riset per butir, lalu penerapan + pre-flight + push sesudah laporan tim diperiksa. Usulan ini mengikuti pola itu.

### Butir 1 — Verifikasi + pembukuan 2 model atribusi-sudah-TERVALIDASI (satu tim, dua sub-model)

- **Sub-model:** `dharriyatFarahi` (QS 51), `baqarahFarrin2010` (QS 2 varian).
- **Sumber yang akan dibaca (ulang):** §9A 26 (standar) untuk Farahi; PDF archive.org artikel Farrin 2010.
- **Tugas tim:** untuk tiap sub-model — (a) baca langsung bagian primer yang dikutip; (b) bandingkan kata-per-kata dengan klaim di modelNote; (c) laporkan cocok/tidak per sub-model (sub-model yang tidak cocok tetap DRAF, tidak dipaksakan); (d) rancang perubahan `mapStatus` → `validatedAttr` + kalimat modelNote yang jujur (atribusi tervalidasi; skema tetap DRAF / bukan cincin untuk Farahi).
- **Alasan:** bukti sudah dibaca; risiko terendah; dampak hero terbesar. Keduanya berbagi pola yang sama (catatan mengklaim atribusi TERVALIDASI, `mapStatus` belum diset, tanpa duplikat tervalidasi), sehingga satu tim dapat mengerjakannya sebagai satu paket verifikasi.
- **Dampak bila semua disetujui pengguna:** hero 139 → **141**; DRAF 63 → **61**. Bila hanya sebagian lolos, angka menyesuaikan per model (tiap model = 1 hijau, 1 DRAF berkurang).

### Butir 2 — `zalzalahCuypers` (QS 99) — satu tim riset

- **Sumber yang akan dibaca:** Cuypers, AnIsl 33 (1999), §1.1, hlm. 35–38 (kiasme QS 99, pusat ay. 5) — dilacak dulu URL artikelnya dari halaman edisi situs IFAO (rute terbukti untuk AnIsl 34/35/37).
- **Tugas tim:** (a) temukan dan baca §1.1; (b) verifikasi pembagian A 1–2 / B 3–4 / x 5 / B′ 6 / A′ 7–8 dan alasan pusat ay. 5; (c) catat apakah Cuypers memberi saksi pusat yang bersaing dengan HO 4–6 (temuan, bukan putusan); (d) usulkan `mapStatus` → `validatedAttr` untuk **varian** `zalzalahCuypers` saja.
- **Alasan:** satu-satunya kandidat riset-baru yang sumber primernya hampir pasti dapat dibaca gratis (IFAO); preseden `alaqCuypers` (varian Cuypers naik ke `validatedAttr` sementara model utama tetap DRAF/disputed) sudah ada.
- **Dampak bila disetujui:** hero 141 → **142**; DRAF 61 → **60**. Bila AnIsl 33 ternyata tidak dapat diakses, butir ini dicatat terblokir dan Gelombang 13 tetap berjalan dengan Butir 1, 3, 4.

### Butir 3 — Sapuan verbatim penuh ayat tengah terjemahan nisa/rahman (verifikasi, bukan validasi)

- **Latar:** pengisian terjemahan `nisaIslahi` (31 segmen, 176 ayat) + `rahmanIslahi` (3 segmen, 78 ayat) selesai 2026-12-08; ayat tengah hanya diperiksa ketak-kosongannya; verbatim bersandar pada generator deterministik + 8/8 spot-check. Inspektor menyarankan sapuan verbatim penuh.
- **Tugas:** bandingkan tiap ayat tengah terjemahan ID (Kemenag 2019) dan EN (Saheeh/Tanzil en.sahih) dalam kedua model terhadap berkas acuan `hidden_files/terjemahan-kemenag2019-per-ayat.txt` dan `hidden_files/terjemahan-saheeh-per-ayat.txt`; laporkan cocok/tidak per ayat; perbaiki bila ada yang tidak cocok (perbaikan teks terjemahan, bukan putusan validasi).
- **Alasan:** menutup utang verifikasi dari pekerjaan hari ini; mekanis; tidak mengubah status model apa pun.

### Butir 4 — 42 kalimat tombol pemilih kedaluwarsa di modelNote (perbaikan teks, bukan validasi)

- **Latar:** 42 model masih membawa kalimat "Lapisan data saja; tombol pemilih = perbaikan terpisah (§9A 142)" — kedaluwarsa sejak tombol pemilih ditambahkan di Gelombang 11 (E2; semua 204 model kini dapat dipilih dari switcher).
- **Tugas:** ganti kalimat itu di 42 modelNote (ID/EN/AR seperlunya) dengan kalimat yang benar; verifikasi jumlah 0× sesudah perbaikan (perintah verifikasi harus aman-kode-keluar, `grep -c ... || true`).
- **Alasan:** perbaikan teks mekanis seperti perbaikan modelNote sebelumnya; tidak mengubah status model apa pun. (Daftar 42 kunci: diserahkan pada tim penerapan dari hitungan terakhir 42× sesudah nisa/rahman.)

### Butir kondisional (di luar inti — hanya bila pengguna menyetujui prasyaratnya)

- **K-a. `mursalatUIN`:** kerjakan hanya bila pengguna menyetujui (1) rute akses BAB IV (login digilib / hubungi penulis) dan (2) ambang tesis magister untuk `validatedAttr`. Bila salah satu dijawab tidak, butir ini batal — model tetap DRAF.
- **K-b. Verifikasi visual tamhid Urdu QS 29 (BookReader):** penguatan untuk §9A 232, bukan putusan validasi. Rute sama seperti Fatiha (pinjaman archive.org pengguna masih aktif, auto-renew). Butuh login/pinjam bila pratinjau tidak cukup; dikerjakan sebagai pekerjaan BookReader terpisah, bukan sebagai butir validasi.

### Ringkasan dampak angka (bila semua butir inti disetujui)

| Tahap | Hijau | DRAF | SEBAGIAN |
|-------|-------|------|----------|
| Sekarang | 139 | 63 | 2 |
| + Butir 1 (2 model) | 141 | 61 | 2 |
| + Butir 2 (zalzalahCuypers) | 142 | 60 | 2 |

Butir 3 dan 4 tidak mengubah angka hero.

---

## 5. Daftar "bukan Gelombang 13" (sengaja ditunda + alasannya)

| Butir | Alasan ditunda |
|-------|----------------|
| 10 model terblokir ILL (§3, "Bukan kandidat — terblokir ILL") | ILL+PTIQ ditunda pengguna 2026-12-08 12:38 PST; jangan kirim apa pun ke PTIQ |
| Pusat DISPUTED: Mulk, QS 96, QS 99 utama, tepi QS 68, QS 51 SRA | Butuh putusan pengguna, bukan riset; tidak ada sumber baru yang mengubah sengketa |
| QS 3, QS 12 | Terblokir (§9A 235; QS 12 terblokir di kedua edisi; Qureshi 2017 tetap model utama QS 12) |
| QS 78–80 (`naba`, `abasa`) | Usul ILL gabungan menunggu putusan pengguna (§9A 144–146); model HO tanpa sumber primer |
| 49 model populer | K4: sumber populer saja tidak cukup; tidak ada sumber primer/klasik baru yang teridentifikasi |
| QS 1 | Sudah selesai — TIDAK DIBAGI (§9A 238, 2026-12-08 19:02 PST); tidak ada model `fatihahIslahi` |
| QS 15 | Sudah diputuskan (§9A 50); model `hijr` sudah `validatedAttr` |
| Utang tangkapan teks literal Bagian 4 (#valSummary) | Gagal 5×; butuh agen browser + prototipe dibagikan publik — belum disetujui pengguna (lihat §6b) |
| Sinkronisasi portal geometryqu ke 204 model | Milik chat lain (`b8a320b5-...`); bukan pekerjaan gelombang ini |

---

## 6. Butir kecil terpisah (dari brief, §3) — status

- **(a) 42 kalimat tombol pemilih kedaluwarsa** — masuk cakupan sebagai **Butir 4** (§4).
- **(b) Utang tangkapan teks literal Bagian 4 (#valSummary, gagal 5×)** — **tidak** masuk cakupan. Penangkapan literal masih gagal karena tangkapan terpotong pada rantai 113-link al-Gharnathi di Bagian 3 (Lapisan 6). Penutupannya butuh agen berkemampuan browser + prototipe dibagikan publik, yang belum disetujui pengguna. Teks ringkasan Bagian 4 (139/2/63) saat ini hanya terverifikasi secara deduktif. Tetap dicatat sebagai utang.
- **(c) Sapuan verbatim penuh ayat tengah terjemahan nisa/rahman** — masuk cakupan sebagai **Butir 3** (§4).
- **(d) Verifikasi visual tamhid Urdu QS 29 (BookReader)** — **kondisional K-b** (§4): penguatan §9A 232, bukan putusan validasi; rute sama seperti Fatiha; pinjaman pengguna masih aktif.

---

## 7. Pertanyaan untuk pengguna (bersama usulan ini)

1. **Setujui cakupan Gelombang 13** (Butir 1–4) seperti di §4? (Boleh setuju sebagian — sebutkan butir yang dicoret.)
2. **`mursalatUIN`:** (a) setujui rute akses BAB IV (login digilib / hubungi penulis)? (b) terima tesis magister 2025 sebagai cukup untuk `validatedAttr` (dengan label sumber jujur), atau tetap DRAF?
3. **Model utama `alaq` (QS 96):** tandai `validatedAttr` (atribusi Cuypers sudah TERVALIDASI menurut modelNote-nya sendiri, sejajar `hijr`) sementara skemanya tetap DISPUTED dan tetap tanpa model utama — atau biarkan DRAF?
4. **Verifikasi visual tamhid Urdu QS 29 (K-b):** kerjakan bersama Gelombang 13, atau tunda?

Tidak ada pertanyaan lain yang perlu dijawab pengguna sebelum Gelombang 13 berjalan.

---

## 8. Batasan & kejujuran

- Laporan ini **bukan** putusan validasi. Tidak ada model yang diklaim TERVALIDASI di sini — yang ada adalah (a) klaim-klaim di dalam modelNote yang **perlu diverifikasi ulang oleh tim**, dan (b) usulan yang **perlu disetujui pengguna** sebelum diterapkan.
- **Sudah dibaca (sesi ini atau sebelumnya, dengan bukti):** literal `RING_MODELS` prototipe (inventaris); `modelNote` ke-63 model DRAF (sapuan); halaman rekaman digilib tesis UIN (metadata + abstrak; BAB IV **tidak** terbaca); bibliografi IDEO untuk AnIsl 33 (judul + halaman terkonfirmasi; artikelnya **belum** dibaca); HTML MIDÉO 39 (§14, §179, §187 terkonfirmasi verbatim sesi ini — §179–§184 penuh belum dibaca kata-per-kata dalam sesi ini; itu tugas tim).
- **Butuh dibaca (oleh tim Gelombang 13):** AnIsl 33 §1.1 (hlm. 35–38); MIDÉO 39 §179–§184 penuh; *Studia rhetorica* 37 hlm. 3 dan 16; PDF Farrin 2010 (verifikasi-ulang); §9A 26 (konfirmasi Farahi); BAB IV tesis UIN (hanya bila K-a disetujui).
- **Tidak dilakukan dalam persiapan ini (sesuai larangan brief):** tidak mengubah `standar-korpus.md` (tidak ada butir §9A baru); tidak mengedit prototipe; tidak ada push GitHub; tidak ada email; tidak ada ILL/PTIQ; tidak menyentuh portal geometryqu atau main chat; tidak menurunkan ambang; tidak mengarang rentang/alasan.
- **Koreksi atas pekerjaan persiapan sebelumnya (dicatat jujur):** label `draftReason` "unread" keliru untuk 4 dari 10 model (§2) — fungsi itu tidak memeriksa apakah primer sudah dibaca; inventaris ini memperbaikinya dengan sapuan modelNote + kolom sumber.
- **Keterbatasan inventaris:** pemeriksaan "menyebut TERVALIDASI" dilakukan pada judul/sumber (5 model) dan pada `modelNote` ID (41 model). `modelNote` EN/AR tidak disapu — bila ada klaim atribusi di EN/AR yang tidak ada di ID, sapuan ini tidak menangkapnya. Tim Gelombang 13 diminta memeriksa EN/AR bila relevan.
- **Koreksi dalam laporan ini (dicatat jujur):** draf awal laporan ini mengusulkan `haqqah` dan `muddaththir` sebagai kandidat pembukuan berdasarkan klaim di modelNote mereka. Pemeriksaan lanjutan terhadap `MODEL_NAMES` + literal `RING_MODELS` (sesi ini) menemukan varian tervalidasi terpisah `haqqahCuypers` dan `muddaththirCuypers` (keduanya `validated`), sehingga kedua model DRAF itu **dikeluarkan** dari usulan (§2.3–§2.4). Pelajarannya: klaim "atribusi TERVALIDASI" di dalam sebuah modelNote tidak cukup — tim harus memeriksa apakah sudah ada model terpisah yang memuat atribusi itu.

---

## Lampiran A — Tabel 63 model DRAF (kunci | alasan draftReason | sumber singkat)

| Kunci | Alasan | Sumber (dipotong) |
|---|---|---|
| baqarahFarrin2010 | unread | Raymond Farrin, «Surat al-Baqara: A Structural Analysis», The Muslim World 100 (2010): 17–32 — PDF archive.org dibaca penuh; atribusi TERVALIDASI, skema DRAF |
| kahf | pop | Heavenly Order — heavenlyorder.app/surah/18 (DRAF — aplikasi non-peer-review; rentang 8 segmen terverifikasi dari halaman) |
| maryamNeuwirth | unread | Neuwirth 1981/2007, via reproduksi Toorawa 2011 (JQS 13.1: 27–29, mengutip hlm. 269) — teks Neuwirth sendiri gagal dibaca lewat jalur legal mana pun (ILL 5) |
| maryamHO | pop | Heavenly Order — heavenlyorder.app/surah/19 + Substack 'Sūrah Maryam (Part 1)', 8 Okt 2021 |
| maryamCZ | unread | Michel Cuypers & A. H. Mathias Zahniser, The Composition of Sura Maryam: Rhetorical Analysis (ILL 6, Zahniser Bab 4) |
| maryamZakaria | pop | Heavenly Order, Substack 'Sūrah Maryam (Part 1)', 8 Okt 2021 — diagram cincin Zakaria |
| maryamYahyaHO | pop | Heavenly Order, Substack 'Sūrah Maryam (Part 1)', 2021-10-08 — diagram cincin Yahya |
| mulk | disp | Hipotesis 6 bagian A–B–C–C'–B'–A' dari Heavenly Order, berasal dari kuliah Bayyinah TV oleh Nouman Ali Khan; pusat DISPUTED (4 kandidat, §9A 41) |
| qasas | pop | Heavenly Order (aplikasi & Substack Part 5) — makro A–B–A' DRAF, pusat Y = 28:64 terjawab dari al-Biqa'i (TERVALIDASI) |
| ahzab1 | pop | Heavenly Order, "Sūrat al-Aḥzāb (Part 1)", 2025-05-02 — varian DRAF di samping model utama Skema 2 Kiradoh (TERVALIDASI atribusi) |
| ahzabWak | pop | Heavenly Order, "Sūrat al-Aḥzāb (Part 4)", 2025-06-13, dan "(Part 5)", 2025-06-20 — varian DRAF |
| ahzabBattle | pop | Heavenly Order, Micro Ring "The Battle" (QS 33:9–27) — diagram aplikasi |
| ahzabKeluarga | pop | Heavenly Order, Micro Mirror "Prophet's Family" (QS 33:53–59) — diagram aplikasi |
| qalamAyahGuide | pop | AyahGuide, «Surah Al-Qalam: Reflection & Tadabbur» — varian DRAF; model utama SRA `qalam` sudah validatedAttr |
| dharriyatFarahi | unread | Ḥamīd al-Dīn Farāhī, tafsir QS 51 dalam A Study of the Qur'anic Oaths (terj. Tariq Hashmi) — atribusi TERVALIDASI §9A 26 Opsi A; model sekuensial, bukan cincin |
| haqqah | unread | Michel Cuypers, «Guide pratique pour l'analyse rhétorique du Coran. L'exemple de la sourate LXIX», MIDÉO 39 (2024), hlm. 81–148 — HTML OpenEdition terbuka penuh (§1–§201) |
| maarij | pop | Konvergensi tiga sumber yang dibaca langsung 2026-12-01: Quran Architecture, «Surah Al-Ma'arij» (+2 sumber lain; lihat modelNote) |
| maarijHO | pop | Heavenly Order, diagram heavenlyorder.app/surah/70 dibaca visual 2026-12-01 |
| nuh | pop | AyahGuide, «Surah Nuh: Reflection & Tadabbur» — dibaca langsung 2026-12-01 |
| nuhHO | pop | Heavenly Order, «Sūrat Nūḥ», heavenlyorder.app/surah/71 — diagram cermin dibaca visual 2026-12-01 |
| jinn | pop | AyahGuide, «Surah Al-Jinn: Reflection & Tadabbur» — dibaca langsung |
| muzzammil | pop | Heavenly Order, «Sūrat al-Muzzammil», heavenlyorder.app/surah/73 dan islamicneekah.com |
| muddaththir | unread | Michel Cuypers, Inès Jedidi, Sami Larbes & Yaniss Warrach, «Analyse rhétorique de la sourate 74, al-Muddaththir», Studia rhetorica 37 (12.12.2014), 16 hlm. — PDF resmi dibaca langsung |
| qiyamah | pop | Heavenly Order, «Sūrat al-Qiyāmah», Substack (2 Des 2022) |
| hadid | pop | Heavenly Order, "Sūrat al-Ḥadīd (Part 1)" (Substack, 27 Jun 2025) — prosa + diagram cincin A–C–… |
| hadidS2 | pop | Heavenly Order, "Sūrat al-Ḥadīd (Part 7)" (Substack, 19 Sep 2025) — diagram cincin D–F |
| hadidS3 | pop | Heavenly Order, "Sūrat al-Ḥadīd (Part 12)" (Substack, 21 Nov 2025) — diagram cermin H–J |
| hadidMini | pop | Heavenly Order, "Sūrat al-Ḥadīd (Part 1)" (Substack, 27 Jun 2025) — diagram kedua Part 1 (mini-ring) |
| insan | pop | Heavenly Order, «Sūrat al-Insān», Substack (9 Des 2022) |
| dukhan | pop | AyahGuide, «Surah Ad-Dukhan: Reflection & Tadabbur» — dibaca langsung; belum ditemukan pembahasan Cuypers atas QS 44 |
| saba | pop | AyahGuide (anonim; tadabbur, bukan fatwa), «Surah Saba: Reflection & Tadabbur» |
| burujAyahGuide | pop | AyahGuide, «Surah Al-Buruj: Reflection & Tadabbur» — varian DRAF; model utama Cuypers (AnIsl 35) sudah validatedAttr |
| burujHO | pop | Heavenly Order, diagram heavenlyorder.app/surah/85 (tampilan Mirror, pasangan A–J) — dibaca visual |
| burujHOSummary | pop | Heavenly Order, diagram heavenlyorder.app/surah/85 (tampilan Thematic Summary) — dibaca visual |
| shams | unread | Michel Cuypers, «Structures rhétoriques des sourates 85 à 90», Annales islamologiques 35 (2001) — pusat 9–10 TERVALIDASI dari primer IFAO; analisis luar di MIDEO 22 (ILL 12) / Apocalypse hlm. 144–153 (ILL 2) |
| naba | pop | Heavenly Order, «Sūrat an-Naba'», Substack + aplikasi — tidak ada skema cincin terbit yang terverifikasi |
| abasa | pop | Heavenly Order, aplikasi heavenlyorder.app/surah/80 — struktur cincin ABC/C′B′A′ dari data HO |
| alaq | disp | Michel Cuypers, «Structures rhétoriques des sourates 92 à 98», Annales islamologiques 34 (2000), §7 — skema DISPUTED (Zellentin 2021 menolak konsentris); varian alaqAsnawi + alaqCuypers sudah validatedAttr; tanpa model utama (§9A 40) |
| zalzalah | disp | Heavenly Order, aplikasi heavenlyorder.app/surah/99 — pusat DISPUTED (HO 4–6 vs AyahGuide ay. 5 vs Quran Architecture linear) |
| quraysh | pop | Heavenly Order, aplikasi heavenlyorder.app/surah/106 ('STRUCTURE VIEW') — dibaca langsung 2026-12-01 |
| maun | pop | Heavenly Order, aplikasi heavenlyorder.app/surah/107 ('STRUCTURE VIEW') — dibaca langsung 2026-12-01 |
| kawthar | disp | Heavenly Order Substack ('Sūrah Group: The Last Ten Suwar (Part 2)' + 'Sūrat al-Māʿūn and Sūrat al-Kawthar') — atribusi Divine Speech DIPERSELISIHKAN (ILL 3) |
| kafirun | pop | Heavenly Order, aplikasi heavenlyorder.app/surah/109 ('STRUCTURE VIEW') — dibaca langsung 2026-12-01 |
| nasr | pop | Heavenly Order, aplikasi heavenlyorder.app/surah/110 ('STRUCTURE VIEW') — dibaca langsung 2026-12-01 |
| masad | pop | Heavenly Order, aplikasi heavenlyorder.app/surah/111 ('STRUCTURE VIEW') — dibaca langsung 2026-12-01 |
| saff | pop | AyahGuide (anonim; tadabbur, bukan fatwa), «Surah As-Saf», bagian «The Ring» |
| saffKiradoh | pop | Heavenly Order, «Sūrat aṣ-Ṣaff» (Substack, 2024) |
| mursalat | pop | AyahGuide (anonim; tadabbur, bukan fatwa), «Surah Al-Mursalat» — dibaca penuh 2026-12-01 |
| mursalatUIN | unread | Rida Sopiah Wardah, «Analisis Struktur Surah dan Dimensi Retorika dalam Surah al-Mursalāt», tesis magister UIN Sunan Kalijaga, 2025 — tabel cincin BAB IV (hlm. 64/82) belum dibaca; berkas terbuka hanya BAB I, V, Daftar Pustaka; item penuh butuh login |
| mursalatHO | pop | Heavenly Order, aplikasi heavenlyorder.app/surah/77 — dibaca langsung 2026-12-01 |
| sajdah | pop | AyahGuide, «Surah As-Sajdah: Reflection & Tadabbur» — dibaca langsung; belum ditemukan pembahasan Cuypers atas QS 32 |
| adiyatHO | pop | Heavenly Order, heavenlyorder.app/surah/100 + Substack 2021-06-04 — varian HO dari model Cuypers yang sudah validatedAttr |
| takathurHO | pop | Heavenly Order, heavenlyorder.app/surah/102 — varian HO dari model Cuypers yang sudah validatedAttr |
| asrHO | pop | Heavenly Order, heavenlyorder.app/surah/103 — varian HO dari model Cuypers yang sudah validatedAttr |
| humazahHO | pop | Heavenly Order, heavenlyorder.app/surah/104 — varian HO dari model Cuypers yang sudah validatedAttr |
| fil | pop | Heavenly Order, heavenlyorder.app/surah/105 — atribusi Zarkasyi (al-Burhan) belum terverifikasi dari primer; Cuypers MIDEO 23 = ILL 10 |
| zalzalahCuypers | unread | Cuypers, AnIsl 33 (1999) §1.1, hlm. 35–38 — kiasme QS 99, pusat ay. 5; artikel belum dibuka sesi ini |
| filQuraysh | pop | Heavenly Order Substack, 'Sūrat al-Fīl and Sūrat Quraysh' (2023-12-08) — cincin lintas-surah HO |
| ikhlas | pop | Heavenly Order, "Sūrat al-Ikhlāṣ – Revisited" (Substack, 2021-05-14) — diagram Omer Abid |
| ikhlasHO | pop | Heavenly Order, "Sūrat al-Ikhlāṣ" (Substack) — diagram dibaca langsung |
| ikhlasCuypers | unread | Michel Cuypers, «Une lecture rhétorique et intertextuelle de la sourate al-Ikhlāṣ», MIDEO 25–26 (ILL 11) — salinan almuslih.org dibaca penuh tetapi provenansi belum terverifikasi |
| falaq | pop | QuranClub / Talha Ghannam, "Ring Structure: Surah Al-Falaq" — talhaghannam.com |
| falaqHO | pop | Heavenly Order, aplikasi heavenlyorder.app/surah/113 — STRUCTURE VIEW + QURANIC TEXT |

## Lampiran B — Peta blokir ILL untuk model DRAF (ILL+PTIQ ditunda pengguna 2026-12-08 12:38 PST)

| ILL | Sumber | Model DRAF yang terblokir |
|-----|--------|---------------------------|
| 2 | Cuypers, *Apocalypse*, hlm. 144–163 | `shams` (pembagian luar) |
| 3 | *Divine Speech*, Bab 12 | `kawthar`, `burujAyahGuide` |
| 5 | Neuwirth, *Studien*, hlm. 269 | `maryamNeuwirth` |
| 6 | Zahniser, Bab 4 | `maryamCZ` |
| 8 | Abdel Haleem 2008 (QS 57) | `hadid`, `hadidS2`, `hadidS3` |
| 9 | Archer (QS 57) | `hadid`, `hadidS2`, `hadidS3` |
| 10 | Cuypers, MIDEO 23 (QS 105–114) | `fil` |
| 11 | Cuypers, MIDEO 25–26 (QS 112) | `ikhlasCuypers` |
| 12 | Cuypers, MIDEO 22 (QS 91) | `shams` (analisis rinci) |
| 13 | Farrin/Baalbaki 2014 (QS 114) | — (klaim cincin QS 114; tidak ada model DRAF terkait — model QS 114 yang ada, `nas` (paralel HO), sudah `validated`) |

Daftar lengkap ILL: `hidden_files/daftar-ill-ptiq.md` (13 butir; PTIQ baru menerima 11; butir 12–13 belum dikirim; tidak ada balasan PTIQ per 2026-12-08 12:35 PST).

## Lampiran C — Catatan verifikasi sesi ini (2026-12-08, persiapan Gelombang 13)

1. Inventaris diparse dari berkas live prototipe (RING_MODELS, baris 1607–12121); rekonsiliasi 204 = 139 + 63 + 2 cocok dengan hero. Skrip kerja di `/tmp` (`inventory_draft5.py`, `/tmp/draft-inventory.json`, `/tmp/draft-table.md`) — efemeral; isi laporan ini adalah catatan yang lestari.
2. Sapuan `modelNote` (ID) ke-63 model DRAF: 41 menyebut "TERVALIDASI"; 4 dengan klaim atribusi-sendiri (§2.1–§2.4). `modelNote` EN/AR tidak disapu (lihat §8).
3. Halaman rekaman digilib UIN dibuka (digilib.uin-suka.ac.id/id/eprint/73241/): tesis 2025 terkonfirmasi; abstrak mengonfirmasi cincin 7 segmen (Farrin + Reda); "Actions (login required)"; BAB IV tidak ada dalam berkas terbuka.
4. Bibliografi IDEO dibuka: AnIsl 33 (1999) "Structures rhétoriques des sourates 99 à 104", hlm. 31–62, terkonfirmasi; URL artikel langsung tidak ditemukan lewat pencarian (Persée hanya sampai jilid 22).
5. HTML MIDÉO 39 dibuka (journals.openedition.org/mideo/9262, 897 baris): §14, §179, §187 terkonfirmasi verbatim; cocok dengan pemetaan sitasi di modelNote `haqqah`.
6. Pemeriksaan duplikat (`MODEL_NAMES` baris 12225 + literal `RING_MODELS`): `haqqahCuypers` (baris 5992, `validated`) dan `muddaththirCuypers` (baris 6448, `validated`) sudah ada sebagai model terpisah; `dharriyatFarahi` dan `baqarahFarrin2010` tidak punya duplikat (hanya satu kunci `farahi` / `farrin` di `RING_MODELS`); `nas` (baris 11855, `validated`) adalah paralel HO QS 114, bukan cincin — ILL 13 tidak memblokir model DRAF mana pun.

---

*Akhir laporan persiapan Gelombang 13 — 2026-12-08. Usulan ini menunggu putusan pengguna; tidak ada status model yang berubah karenanya.*
