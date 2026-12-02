# Validasi Otomatis Gelombang 5 — Tim A: Koreksi klaim "StRBS 20" di inventaris-C §19

**Tanggal riset:** 2026-12-02 · **Status:** PROPOSAL-ONLY — tidak ada berkas yang diubah dalam riset ini (kecuali penulisan berkas laporan ini sendiri) · **Cakupan:** klaim "StRBS 20" sebagai sumber Cuypers QS 96 di `hidden_files/validasi-menyeluruh-inventaris-C.md` (§19 dan bagian terkait di berkas yang sama), plus semua kemunculan lain di `hidden_files/`.

**Usulan putusan:** placeholder **[§9A 13x]** (usulan gelombang ini mulai 135; nomor final ditetapkan koordinator induk — jangan beri nomor final di sini).

---

## 1. Ringkasan temuan

1. **Klaim "StRBS 20" DITEMUKAN dan TERKONFIRMASI SALAH di inventaris-C — 5 kemunculan dalam 1 berkas** (`hidden_files/validasi-menyeluruh-inventaris-C.md`): baris 39–41 (§0.1), 540–541 (§19), 548–549 (§19), 552 (§19), 806 (§25). Total `grep -c "StRBS 20"` = **5**.
2. **Sitasi yang benar sudah terverifikasi dari dua sumber independen yang saling menguatkan:** bab Cuypers QS 96 adalah **"L'analyse rhétorique de la sourate 96"**, dalam Segovia & Lourié (eds.), *The Coming of the Comforter*, Gorgias Press, 2012, **hlm. 343–370, analisis 348–362**, dibaca penuh **2.128/2.128 baris** via ResearchGate (2026-12-02; §9A 81). Tidak ada keraguan yang tersisa atas paginasi ini — §9A 133 sudah mengoreksi dossier ke 343–370.
3. **"StRBS 20" dengan judul itu tidak ditemukan.** Yang berjudul "La rhétorique sémitique dans le Coran" adalah **StRBS 27b (13.07.2016)** — survei umum sejarah/teori (terutama QS 5, contoh Fatihah), **bukan** analisis QS 96 (dossier QS 96 §3).
4. **Tidak ada kemunculan "StRBS 20" lain yang perlu dikoreksi di luar inventaris-C.** Semua kemunculan lain di `hidden_files/` adalah (a) pencatatan koreksi itu sendiri di dossier/pendamping, atau (b) jejak audit ronde lalu / entri §9A historis — semuanya **sengaja tidak disentuh** (lihat §5). Di luar `hidden_files/`, hanya `standar-korpus.md` baris 413/417 (entri §9A 38/40 historis — tidak ditulis ulang) dan salinan cermin GitHub `~/workspace/nazm-corpus/` (tindak lanjut sinkronisasi terpisah, lihat §6). Tidak ditemukan "StRBS 20" di prototipe (koreksi sudah ada di `modelNote` `alaqCuypers` lewat payload §9A 81; verifikasi live di luar jangkauan subagen ini — lihat caveat §7).
5. **Dua baris §19 lain sudah kedaluwarsa sebagai akibat §9A 40/81** ("belum ada yang dibaca penuh"; "satu model") — diusulkan sebagai penggantian ikutan R3/R6 yang dapat dipisah dari inti koreksi StRBS 20 bila pengguna menghendaki (lihat §4).

---

## 2. Bukti sitasi yang benar

### 2.1 Bab Gorgias 2012 — sumber Cuypers QS 96 yang benar

| Fakta | Bukti |
|---|---|
| Judul bab | "L'analyse rhétorique de la sourate 96" — dossier `hidden_files/validasi-menyeluruh-riset-qs96.md` §3, baris 150–153 |
| Buku | Segovia & Lourié (eds.), *The Coming of the Comforter*, Gorgias Press, 2012 — dossier §3, baris 150–153 |
| Paginasi bab | **hlm. 343–370**; analisis **348–362** — dossier §3 ("bab = 343–370; analisis 348–362"); dikonfirmasi §9A 81 dan §9A 133 |
| Dibaca penuh | **2.128/2.128 baris via ResearchGate, 2026-12-02** — §9A 81 (`standar-korpus.md` baris 499) |
| Caveat provenans | Pengunggah ResearchGate **belum terverifikasi** — §9A 81 (caveat tetap berlaku; tidak mengubah paginasi) |
| Status atribusi/skema | Atribusi `alaqCuypers` **TERVALIDASI** (§9A 81); skema tetap **DRAF** karena diperselisihkan Zellentin 2021 + Asnawi 2021 |
| Paginasi salah yang pernah beredar | "343–367" dan "371–398" (sudah dikoreksi lewat §9A 133 di 3 berkas); "348–370" sebagai sitasi bab adalah paginasi terpotong dari bibliografi almuslih (awal analisis 348, akhir bab 370) — dossier §3 baris 153–154; §9A 133 |

### 2.2 Mengapa "StRBS 20" salah

- Dossier QS 96 §3 (baris 137–162): "Inventaris C §19 mengklaim StRBS 20 adalah Cuypers, 'La rhétorique sémitique dans le Coran. La sourate 1, al-Fatiha, et la sourate 96, al-'Alaq', gratis di situs StRBS. **Pencarian tidak menemukan StRBS 20 dengan judul itu.**"
- "La rhétorique sémitique dans le Coran" karya Michel Cuypers adalah **StRBS 27b (13.07.2016)** — survei umum sejarah/teori (terutama QS 5, contoh Fatihah), bukan analisis QS 96 (dossier §3, baris 143–147).
- Koreksi ini sudah dicatat sebagai kewajiban di dossier §3 ("Koreksi ini wajib dicatat di inventaris C §19") dan di pendamping `validasi-menyeluruh-riset-qs74-qs96-muminun-qs69.md` §2c, tetapi **belum pernah diterapkan ke inventaris-C** — ditegaskan ulang oleh Gelombang 4 Tim 3 (`validasi-otomatis-gelombang4-tim-3-sitasi-qs96.md` §5 butir 2: "§19 tidak memuat sitasi halaman Gorgias sehingga tidak masuk §9A 133. Perlu putusan/koreksi terpisah").
- **Keraguan yang dicatat:** tidak ada keraguan atas paginasi Gorgias (343–370 / analisis 348–362) — dua sumber (dossier + §9A 81/133) bersesuaian. Satu hal yang **tidak** diketahui dan tidak diklaim di sini: isi sebenarnya dari butir StRBS 20 di daftar isi situs StRBS (dossier hanya menyatakan judul yang diklaim tidak ditemukan). Penggantian di bawah ini menghapus klaim, bukan menggantinya dengan klaim baru tentang StRBS 20.

### 2.3 Dua sumber lain yang sudah dibaca penuh (konteks §19)

- **Zellentin 2021 Bab 3** (dalam Klar (ed.), *Structural Dividers*, Routledge, 2021) — dibaca penuh; menolak cincin Cuypers QS 96.
- **Asnawi 2021, QURANICA 13/1: 165–194** — dibaca penuh; mengusulkan dua bagian paralel 1–8 / 9–19, bukan cincin.
- Keduanya sudah masuk prototipe sebagai varian DRAF (`alaqAsnawi`, `alaqCuypers`) tanpa model utama — §9A 40 (P-02).

---

## 3. Semua kemunculan "StRBS 20" — inventaris-C (yang dikoreksi)

`grep -n "StRBS 20" hidden_files/validasi-menyeluruh-inventaris-C.md` → 5 baris (39, 540, 548, 552, 806). Tiap lokasi di bawah dikutip verbatim lengkap dengan kalimatnya.

| # | Lokasi | Kalimat lengkap (verbatim) |
|---|---|---|
| K1 | baris 39–41, §0.1 butir 2 | "2. **QS 96 (butir 19)** — tiga posisi, dua di antaranya gratis: StRBS 20 Cuypers ("La rhétorique sémitique dans le Coran. La sourate 1, al-Fatiha, et la sourate 96, al-'Alaq", gratis di situs StRBS yang sama) + Bab 3 Zellentin (2021, open-access menurut dossier) + Asnawi, QURANICA 13/1 (2021), jurnal Indonesia (gratis). Tinggal dibaca ketiganya → putusan pengguna atas kasus diperdebatkan." (baris 39–44) |
| K2 | baris 540–541, §19 "Jenis sumber" | "(i) Cuypers pro-ring (*A Qur'anic Apocalypse*, 2018; juga StRBS 20, "La rhétorique sémitique dans le Coran. La sourate 1, al-Fatiha, et la sourate 96, al-'Alaq");" |
| K3 | baris 548–549, §19 "Yang dibutuhkan" | "(a) baca ketiganya — StRBS 20 gratis di situs StRBS yang sama dengan butir 15 (terverifikasi ada di daftar isi situs); Bab 3 Zellentin open-access; QURANICA 13/1 jurnal UM (gratis, OJS)." |
| K4 | baris 552, §19 "Gratis daring?" | "Ya, ketiganya (per dossier; StRBS 20 terverifikasi ada)." |
| K5 | baris 806, §25 tabel | "\| StRBS 20 Cuypers (QS 1 + 96) \| YA (terdaftar gratis di situs StRBS) \| Daftar isi situs StRBS, butir 20 \|" |

Catatan: tidak ada varian lain ("StRBS 20 (2008)", "StRBS 20, hlm. …") di berkas ini — kelima kemunculan memakai bentuk polos "StRBS 20".

---

## 4. Tabel penggantian persis (untuk diterapkan bila [§9A 13x] disetujui)

Berkas: `hidden_files/validasi-menyeluruh-inventaris-C.md` (845 baris). Nomor baris = pra-koreksi. Jangkar lama diverifikasi unik (tiap string lama muncul tepat 1× di berkas ini).

### R1 — §0.1, baris 39–44 (K1)

**Lama:**
```
2. **QS 96 (butir 19)** — tiga posisi, dua di antaranya gratis: StRBS 20 Cuypers
   ("La rhétorique sémitique dans le Coran. La sourate 1, al-Fatiha, et la
   sourate 96, al-'Alaq", gratis di situs StRBS yang sama) + Bab 3 Zellentin
   (2021, open-access menurut dossier) + Asnawi, QURANICA 13/1 (2021), jurnal
   Indonesia (gratis). Tinggal dibaca ketiganya → putusan pengguna atas kasus
   diperdebatkan.
```

**Baru:**
```
2. **QS 96 (butir 19)** — tiga posisi: Cuypers, bab Gorgias 2012 ("L'analyse
   rhétorique de la sourate 96", hlm. 343–370, analisis 348–362; dibaca penuh
   2026-12-02, §9A 81 — BUKAN "StRBS 20", koreksi [§9A 13x]) + Bab 3 Zellentin
   (2021, open-access menurut dossier) + Asnawi, QURANICA 13/1 (2021), jurnal
   Indonesia (gratis). Ketiganya sudah dibaca penuh; kasus diperdebatkan —
   putusan pengguna atas label tampilannya.
```

### R2 — §19 "Jenis sumber", baris 539–541 (K2)

**Lama:**
```
- **Jenis sumber:** TIGA posisi bersengketa — (i) Cuypers pro-ring (*A Qur'anic
  Apocalypse*, 2018; juga StRBS 20, "La rhétorique sémitique dans le Coran.
  La sourate 1, al-Fatiha, et la sourate 96, al-'Alaq"); (ii) Asnawi,
```

**Baru:**
```
- **Jenis sumber:** TIGA posisi bersengketa — (i) Cuypers pro-ring (*A Qur'anic
  Apocalypse*, 2018; juga "L'analyse rhétorique de la sourate 96", dalam
  Segovia & Lourié (eds.), *The Coming of the Comforter*, Gorgias, 2012,
  hlm. 343–370, analisis 348–362 — BUKAN "StRBS 20"; koreksi [§9A 13x]);
  (ii) Asnawi,
```

### R3 — §19 "Bukti yang sudah ada" + "Yang dibutuhkan", baris 546–551 (K3 + kedaluwarsa ikutan)

**Lama:**
```
- **Bukti yang sudah ada:** posisi-posisi teridentifikasi; belum ada yang dibaca
  penuh dalam putaran ini.
- **Yang dibutuhkan:** (a) baca ketiganya — StRBS 20 gratis di situs StRBS yang
  sama dengan butir 15 (terverifikasi ada di daftar isi situs); Bab 3 Zellentin
  open-access; QURANICA 13/1 jurnal UM (gratis, OJS). Lalu ajukan sebagai kasus
  diperdebatkan (bukan konsensus) — putusan pengguna atas label tampilannya.
```

**Baru:**
```
- **Bukti yang sudah ada:** ketiganya dibaca penuh — bab Gorgias 2012 Cuypers
  (2.128/2.128 baris, 2026-12-02; atribusi `alaqCuypers` TERVALIDASI, §9A 81;
  skema tetap DRAF, diperselisihkan Zellentin + Asnawi); Bab 3 Zellentin 2021
  dan Asnawi 2021 QURANICA 13/1 (keduanya dibaca penuh; keduanya menolak/
  mengualifikasi cincin Cuypers). Dua varian DRAF (`alaqAsnawi`, `alaqCuypers`)
  sudah masuk prototipe tanpa model utama (§9A 40).
- **Yang dibutuhkan:** ajukan sebagai kasus diperdebatkan (bukan konsensus) —
  putusan pengguna atas label tampilannya. [Klaim lama "StRBS 20 gratis di
  situs StRBS" DICABUT: StRBS 20 bukan sumber QS 96 — "La rhétorique
  sémitique dans le Coran" adalah StRBS 27b (13.07.2016), survei teori umum,
  bukan analisis QS 96; koreksi [§9A 13x].]
```

### R4 — §19 "Gratis daring?", baris 552 (K4)

**Lama:**
```
- **Gratis daring?** Ya, ketiganya (per dossier; StRBS 20 terverifikasi ada).
```

**Baru:**
```
- **Gratis daring?** Ya, ketiganya dibaca dari sumber gratis — bab Gorgias 2012
  via ResearchGate (akses gratis; caveat: pengunggah belum terverifikasi,
  §9A 81); Bab 3 Zellentin open-access; QURANICA 13/1 OJS gratis. [Klaim
  "StRBS 20 terverifikasi ada" DICABUT — koreksi [§9A 13x].]
```

### R5 — §25 tabel ketersediaan gratis, baris 806 (K5)

**Lama:**
```
| StRBS 20 Cuypers (QS 1 + 96) | YA (terdaftar gratis di situs StRBS) | Daftar isi situs StRBS, butir 20 |
```

**Baru:**
```
| Cuypers, bab Gorgias 2012 (QS 96) | YA (dibaca penuh via ResearchGate, 2.128/2.128 baris) | Bab "L'analyse rhétorique de la sourate 96", hlm. 343–370, analisis 348–362; §9A 81; BUKAN "StRBS 20" — koreksi [§9A 13x] |
```

### R6 — §19 "Status kini (live)", baris 534–538 (IKUTAN, dapat dipisah)

Bukan string "StRBS 20", tetapi baris ini menjadi salah sesudah §9A 40/81 ("satu model" — live kini dua varian DRAF; atribusi `alaqCuypers` TERVALIDASI). Disertakan di sini agar §19 berhenti salah; bila pengguna menghendaki, R6 dapat dipisah menjadi putusan tersendiri dan R1–R5 tetap jalan.

**Lama:**
```
- **Status kini (live):** DRAF (satu model; struktur diperdebatkan). Mikro-cincin
  96:1–5 (simetri ritmis jumlah suku kata) menurut Robinson, *Discovering the
  Qur'an* (2004) hlm. 10 — belum dibaca langsung. Skema makro: A 1–5 ↔ A′ 19
  (sujud dan mendekatlah); tengah B/B′ = perilaku durhaka yang sombong (rentang
  tidak terverifikasi).
```

**Baru:**
```
- **Status kini (live):** DRAF — DUA varian DRAF tanpa model utama (`alaqAsnawi`
  + `alaqCuypers`, §9A 40); atribusi `alaqCuypers` TERVALIDASI (§9A 81), skema
  tetap DRAF (diperselisihkan Zellentin + Asnawi). Mikro-cincin 96:1–5
  (simetri ritmis jumlah suku kata) menurut Robinson, *Discovering the Qur'an*
  (2004) hlm. 10 — belum dibaca langsung. Skema makro: A 1–5 ↔ A′ 19 (sujud
  dan mendekatlah); tengah B/B′ = perilaku durhaka yang sombong (rentang tidak
  terverifikasi).
```

**Yang TIDAK diubah di §19:** kalimat Robinson 2004 hlm. 10 ("belum dibaca langsung" — masih benar); sitasi Asnawi QURANICA 13/1: 165–194; sitasi Zellentin (Klar (ed.), *Structural Dividers*, Routledge, 2021, Bab 3); *A Qur'anic Apocalypse* 2018 (tidak disengketakan dossier); label "Kelas: (a)" dan bintang ★.

**Dampak:** tidak ada perubahan status apa pun (skema QS 96 tetap DRAF; atribusi `alaqCuypers` tetap TERVALIDASI per §9A 81). Hanya koreksi sitasi + pemutakhiran redaksi kedaluwarsa.

---

## 5. Kemunculan "StRBS 20" di tempat lain — SENGAJA TIDAK DISENTUH

Preseden lab (§9A 133): entri §9A historis TIDAK ditulis ulang; jejak audit ronde lalu sengaja tidak disentuh; kutipan nilai lama sebagai bukti penggantian dipertahankan. Semua berkas di bawah ini menyebut "StRBS 20" **sebagai pencatatan koreksi** (bukan sebagai klaim yang masih hidup), atau sebagai jejak audit.

| # | Berkas:baris | Isi kemunculan | Alasan tidak disentuh |
|---|---|---|---|
| A1 | `hidden_files/validasi-menyeluruh-riset-qs96.md`:20, 22, 137–162 (§3), 271 (blok JS), 300 (tabel §8) | Dossier itu sendiri yang **membuktikan** klaim StRBS 20 tidak terkonfirmasi dan menetapkan sitasi Gorgias yang benar | Dokumen sumber koreksi; mengubahnya menghapus bukti |
| A2 | `hidden_files/validasi-menyeluruh-riset-qs74-qs96-muminun-qs69.md`:84–90 (§2c), 233, 244–245 | Berkas pendamping yang mencatat koreksi inventaris C §19 | Sama seperti A1; sitasi halamannya sudah dikoreksi lewat §9A 133 |
| A3 | `hidden_files/validasi-geometri-menyeluruh-2026-12-01.md`:81, 142 | Laporan audit ronde lalu: "StRBS 20 … TIDAK terkonfirmasi" | Jejak audit ronde lalu |
| A4 | `hidden_files/penerapan-p01-p26-pencatatan.md`:15, 119 | Pencatatan putusan P-02 / §9A 39–64 (butir 40) | Entri §9A historis — tidak ditulis ulang |
| A5 | `hidden_files/penerapan-p02-p16-p26-payload.md`:42, 89 | Payload penerapan; baris 89 memuat koreksi StRBS 20 di dalam `modelNote` `alaqCuypers` | Jejak audit payload (sudah diterapkan ke live) |
| A6 | `hidden_files/payload-prototipe-alaqCuypers-2026-12-01.md`:100, 105, 112, 117, 124, 129 | Payload `alaqCuypers`; koreksi StRBS 20 sudah di dalam `modelNote` ID/EN/AR (baris 105/117/129 memuat kenaikan atribusi §9A 81) | Jejak audit payload |
| A7 | `hidden_files/validasi-otomatis-gelombang1-inventaris.md`:294 | Laporan Gelombang 1: merujuk "koreksi StRBS 20" di dossier QS 96 | Jejak audit ronde lalu |
| A8 | `hidden_files/validasi-otomatis-gelombang4-tim-3-sitasi-qs96.md`:31, 76–78, 83, 160 | Laporan Tim 3 Gelombang 4; baris 160 secara eksplisit menyatakan §19 masih mengklaim StRBS 20 dan perlu koreksi terpisah | Laporan riset ronde lalu (bukti antrean) |
| A9 | `hidden_files/validasi-otomatis-gelombang4-2026-12-01.md`:316 | Laporan Gelombang 4: antrean koreksi §19 | Jejak audit ronde lalu |
| A10 | `hidden_files/penerapan-132-134-2026-12-02.md`:56 | Catatan penerapan §9A 132–134: antrean Gelombang 5 mencakup koreksi ini | Catatan penerapan (jejak audit) |
| A11 | `standar-korpus.md`:413 (§9A 38), 417 (§9A 40) | Entri §9A historis: "StRBS 20 … TIDAK terkonfirmasi (sumber benar: bab Gorgias 2012 hlm. 348–370, belum dibaca)" | Entri §9A historis — tidak ditulis ulang (preseden §9A 133). Catatan: paginasi "348–370" di sini adalah kutipan keadaan saat itu (sebelum §9A 81/133); nilai itu sudah dikualifikasi di §9A 133 |
| A12 | `hidden_files/__pycache__/payload-penerapan-117-127-2026-12-01.build.cpython-312.pyc` | Cocokan biner pada grep | Artefak build Python; abaikan |
| A13 | `~/workspace/nazm-corpus/standar-korpus.md`, `dossiers/validasi-menyeluruh-inventaris-C.md`, `dossiers/validasi-geometri-menyeluruh-2026-12-01.md`, `dossiers/penerapan-p02-p16-p26-payload.md`, `dossiers/validasi-menyeluruh-riset-qs74-qs96-muminun-qs69.md`, `dossiers/validasi-menyeluruh-riset-qs96.md` | Salinan cermin GitHub dari berkas-berkas di atas (termasuk inventaris-C yang masih mengklaim StRBS 20) | Cermin push; sinkronisasi + push adalah tindak lanjut terpisah sesudah [§9A 13x] disetujui + diterapkan di workspace goal (preseden Tim 3 §5.1) — bukan bagian putusan ini |

Tidak ditemukan kemunculan "StRBS 20" di berkas lab lain (grep seluruh `hidden_files/` + workspace goal; kecocokan di luar goal — `workspace/self_improvement/staging/.../MEMORY*.md` — adalah salinan arsip memori, bukan berkas lab, dan tidak relevan).

---

## 6. Teks usulan putusan lengkap [§9A 13x]

> **[§9A 13x]. Koreksi klaim "StRBS 20" di inventaris-C §19 → sitasi bab Gorgias 2012 yang benar — BUKAN perubahan status (DIAJUKAN, Gelombang 5 Tim A).** Klaim inventaris-C bahwa sumber Cuypers QS 96 adalah "StRBS 20" ("La rhétorique sémitique dans le Coran. La sourate 1, al-Fatiha, et la sourate 96, al-'Alaq") **DICABUT**: pencarian dossier tidak menemukan StRBS 20 dengan judul itu; "La rhétorique sémitique dans le Coran" adalah StRBS 27b (13.07.2016), survei umum sejarah/teori (terutama QS 5, contoh Fatihah), bukan analisis QS 96. Sumber yang benar: Michel Cuypers, "L'analyse rhétorique de la sourate 96", dalam Segovia & Lourié (eds.), *The Coming of the Comforter*, Gorgias Press, 2012, **hlm. 343–370, analisis 348–362** — dibaca penuh 2.128/2.128 baris via ResearchGate, 2026-12-02 (§9A 81; caveat: pengunggah ResearchGate belum terverifikasi). **Koreksi (5 lokasi, 1 berkas — `hidden_files/validasi-menyeluruh-inventaris-C.md`):** §0.1 baris 39–44; §19 "Jenis sumber" baris 539–541; §19 "Bukti yang sudah ada" + "Yang dibutuhkan" baris 546–551; §19 "Gratis daring?" baris 552; §25 baris 806 — teks lama → teks baru persis seperti tabel R1–R5 di `hidden_files/validasi-otomatis-gelombang5-tim-A-strbs20.md` §4. **Ikutan (dapat dipisah):** R6 — "Status kini (live)" §19 baris 534–538 dimutakhirkan ("satu model" → dua varian DRAF `alaqAsnawi` + `alaqCuypers`, atribusi `alaqCuypers` TERVALIDASI §9A 81) karena kedaluwarsa akibat §9A 40/81. **Sengaja tidak disentuh:** entri §9A historis (standar-korpus.md baris 413/417); jejak audit ronde lalu dan payload (A3–A10 di §5 laporan ini); dossier/pendamping yang justru mencatat koreksi ini (A1–A2); cermin GitHub `~/workspace/nazm-corpus/` (sinkronisasi + push = tindak lanjut terpisah). **Tidak ada perubahan status:** skema QS 96 tetap DRAF; atribusi `alaqCuypers` tetap TERVALIDASI (§9A 81). **Verifikasi pasca-penerapan (wajib):** `grep -F "StRBS 20" hidden_files/validasi-menyeluruh-inventaris-C.md` = 0; `grep -F "343–370"` hadir pada kelima lokasi baru; tiap jangkar lama 0× sesudah diganti; tidak ada berkas lain yang berubah. **Status penerapan: [STATUS — dilengkapi koordinator induk].**

---

## 7. Caveat dan batasan

1. **Tidak ada pembacaan ulang Gorgias** dalam riset ini — dossier QS 96 §3 + §9A 81/133 sudah memadai (bab dibaca penuh 2.128/2.128 baris, 2026-12-02). Tidak ada keraguan atas paginasi 343–370 / analisis 348–362.
2. **Isi sebenarnya StRBS 20 tidak diketahui** — laporan ini tidak mengklaim apa StRBS 20 itu; hanya menghapus klaim yang tidak terkonfirmasi. Bila kelak StRBS 20 teridentifikasi (mis. lewat daftar isi situs StRBS), catat sebagai temuan terpisah.
3. **Prototipe tidak diverifikasi live** dalam riset ini (di luar jangkauan subagen; tanpa `artifact.edit`). Bukti yang ada: payload `alaqCuypers` sudah memuat koreksi StRBS 20 di `modelNote` ID/EN/AR (§9A 81) — tidak ada perubahan prototipe yang diusulkan.
4. **Cacat B6 tidak disentuh** (sudah diperbaiki; di luar cakupan). **Daftar ILL tidak ditambah.** Tidak ada email, push GitHub, atau Agent37.
5. **Nomor baris pra-koreksi.** R1–R6 memakai nomor baris berkas saat ini (845 baris); bila R1 diterapkan lebih dulu, baris-baris sesudahnya bergeser — terapkan dengan jangkar teks (string lama unik 1×), bukan nomor baris semata.
6. **Verifikasi yang diusulkan pasca-penerapan:** `grep -F "StRBS 20" hidden_files/validasi-menyeluruh-inventaris-C.md` harus 0; `grep -rn "StRBS 20" hidden_files/` sesudahnya hanya menyisakan berkas-berkas §5 (A1–A10) yang sengaja tidak disentuh.

---

## 8. Sumber yang dipakai

- `hidden_files/validasi-menyeluruh-inventaris-C.md` (845 baris) — §0.1 baris 39–44; §19 baris 532–553; §25 baris 806.
- `hidden_files/validasi-menyeluruh-riset-qs96.md` — §3 (baris 137–162), tabel §8 baris 300.
- `hidden_files/validasi-menyeluruh-riset-qs74-qs96-muminun-qs69.md` — §2c (baris 84–90), baris 233, 244–245.
- `standar-korpus.md` — §9A 40 (baris 417), §9A 81 (baris 499), §9A 133 (baris 611), §9A 134 (baris 613).
- `hidden_files/validasi-otomatis-gelombang4-tim-3-sitasi-qs96.md` — §5 butir 2 (baris 160).
- `hidden_files/validasi-otomatis-gelombang4-2026-12-01.md` baris 316; `hidden_files/penerapan-132-134-2026-12-02.md` baris 56.
- Grep: `grep -rn "StRBS 20" hidden_files/` (11 berkas + 1 biner `.pyc`); `grep -rn "StRBS 20" . --include="*.md"` di workspace goal; `grep -rln "StRBS 20" ~/workspace/nazm-corpus/`.
