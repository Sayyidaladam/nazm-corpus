# Persiapan Gelombang 17 — Lab Geometri Al-Qur'an

**Tanggal:** 2026-12-11
**Status:** ANALISIS SAJA — bukan putusan validasi, bukan penerapan. Laporan ini tidak mengubah prototipe/standar dan tidak ada push karenanya.
**Dasar:** hero 204 model — 145 TERVALIDASI (49 `validated` + 96 `validatedAttr`), 2 SEBAGIAN, 57 DRAF; §9A s.d. 256. Gelombang 16 tuntas kecuali yang menunggu pihak lain: balasan penulis `mursalatUIN` (satu-satunya jalur hero 145→146 yang diketahui), scan ILL UCR dua bab Cuypers 2018 (QS 85–92 hlm. 71–162; QS 105–112 hlm. 252–300; diajukan 2026-12-11, perkiraan 3–7 hari), dan ulangan Semantic Scholar dengan API key (terjadwal 2026-12-11 08:05 PST; percobaan pertama dengan key masih 429, diduga key belum aktif).
**Sumber dibaca untuk laporan ini:** persiapan Gelombang 16 (388 baris, termasuk Lampiran A tabel 57 DRAF dan Lampiran B peta ILL), laporan pratinjau Cuypers 2018 (60 baris), standar-korpus.md §9A 235, 254, 255, 256 dan catatan daftar terblokir (hasil akhir Gelombang 12/13), serta cek titik pada berkas live prototipe untuk status `tariq`/`fajr`/`nasr`. Daftar 57 kunci DRAF diambil dari inventaris Gelombang 16 §1.2 — sejak itu §9A 254–256 tidak mengubah status model mana pun, jadi daftarnya masih berlaku; tally tidak dihitung ulang dari parser dalam persiapan ini (ditandai sebagai keterbatasan, §5).

---

## 0. Ringkasan eksekutif

1. **Tidak ada kandidat validasi P-01 baru yang bisa dikerjakan sekarang.** Perburuan sumber primer menyeluruh (putaran 1 + 2, 16 basis data, 10 teks penuh lanjutan, OpenAlex penuh) menghasilkan 0 kandidat. Audit §1 menunjukkan 57 DRAF terdistribusi: **15 menunggu ILL/teks, 6 pusat/batas diperselisihkan, 1 tanpa sumber pendukung, 0 terblokir QS 3/QS 12 (keduanya bukan model DRAF — lihat §1.4), 35 lain-lain** (varian populer, duplikat tervalidasi, skema ditolak/kontra, atau sudah diputus tahan). Jumlah: 15 + 6 + 1 + 0 + 35 = **57**.
2. **Satu-satunya bahan baru yang substansial sejak Gelombang 16 adalah bacaan pratinjau Cuypers 2018** (§9A 256): skema QS 85 dan QS 86 terbaca cukup lengkap, QS 89/91/110 sebagian, sisanya hanya penempatan pasangan. Dari bahan itu, dua kandidat pekerjaan sekarang dinilai di §2: varian `tariq` Cuypers 2018 dan lapisan pasangan antar-surah. **Rekomendasi laporan ini untuk keduanya: jangan masukkan sebagai model baru sebelum scan ILL tiba** — siapkan payload/analisisnya saja. Alasannya bukan keraguan atas bacaan pratinjau (halaman QS 86 terlihat lengkap), melainkan biaya penerapan tiga bahasa yang akan diulang/dikoreksi beberapa hari lagi, dan inflasi jumlah model DRAF tanpa kenaikan hijau.
3. **Gelombang 17 yang realistis adalah gelombang kondisional + persiapan**: (i) `mursalatUIN` bila penulis membalas; (ii) penerimaan scan ILL Cuypers dan perbandingan per surah; (iii) penutupan Semantic Scholar; (iv) pekerjaan persiapan/audit yang tidak menunggu pihak lain (payload `tariq`, protokol penerimaan ILL, audit klaim kedaluwarsa putaran kedua, verifikasi rujukan silang QS 16+). Tidak ada kenaikan hero yang dapat dijanjikan selain (i).

---

## 1. Audit 57 DRAF menurut kategori penghambat

Kategori bersifat **saling eksklusif menurut penghambat utama**; penghambat sekunder dicatat dalam kurung. Daftar kunci per kategori di bawah ini mencakup seluruh 57 kunci inventaris Gelombang 16 §1.2 tepat satu kali.

### 1.1 (a) Menunggu ILL/teks — 15 model

Tiga subkelompok:

**(a1) ILL resmi (daftar ILL PTIQ, ditunda pengguna 2026-12-08) — 11 model:**
`maryamNeuwirth` (ILL 5, Neuwirth *Studien* hlm. 269), `maryamCZ` (ILL 6, Zahniser Bab 4), `shams` (ILL 2 *Apocalypse* hlm. 144–163 + ILL 12 MIDEO 22; hanya pusat 9–10 tervalidasi), `kawthar` (ILL 3, *Divine Speech* Bab 12; sekunder: atribusi diperselisihkan), `burujAyahGuide` (ILL 3), `fil` (ILL 10, MIDEO 23), `ikhlasCuypers` (ILL 11, MIDEO 25–26 — artikel sudah dibaca penuh dari salinan pihak ketiga dan penolakan kiasmusnya terverifikasi; ILL tetap berdiri untuk salinan penerbit/provenansi), `hadid`, `hadidS2`, `hadidS3`, `hadidMini` (ILL 8 Abdel Haleem 2008 + ILL 9 Archer, keduanya QS 57).

Catatan kejujuran: daftar 10 ILL-blocked yang lazim dikutip lab tidak memasukkan `hadidMini`, padahal Lampiran B Gelombang 16 memetakannya ke ILL 8+9 yang sama. Audit ini menghitungnya, sehingga (a1) = 11, bukan 10.

Dari 11 model ini, **5 berpotensi tersentuh scan ILL UCR Cuypers 2018 yang sedang dalam perjalanan** (bab 85–92 dan 105–112): `shams` (QS 91, analisis hlm. ±144–163 berada dalam bab 85–92), `kawthar` (QS 108), `burujAyahGuide` (QS 85), `fil` (QS 105), `ikhlasCuypers` (QS 112, komposisinya mulai hlm. 286). Scan itu tidak menggantikan ILL PTIQ untuk `kawthar`/`burujAyahGuide` (sumbernya *Divine Speech*, bukan Cuypers 2018) dan tidak menyelesaikan provenansi MIDEO untuk `ikhlasCuypers`, tetapi memberi skema Cuypers 2018 per surah sebagai pembanding primer yang dibaca penuh. Enam sisanya (`maryamNeuwirth`, `maryamCZ`, `hadid`, `hadidS2`, `hadidS3`, `hadidMini`) murni menunggu ILL PTIQ yang ditunda.

**(a2) Kandidat ILL belum resmi / usul gabungan — 3 model:**
`insan` (Neuwirth Vol. 2.1 bab Q 76, kandidat dari putaran 2), `naba` (Robinson 2003 Bab 8 QS 78, kandidat; usul ILL gabungan QS 78–80 §9A 144–146), `abasa` (usul ILL gabungan yang sama; rute ILL Neuwirth/Farrin App. B §9A 121–122). Ketiganya belum masuk daftar ILL resmi dan ILL sedang ditunda — penghambatnya ganda: putusan pengguna + ketersediaan teks.

**(a3) Menunggu teks dari penulis — 1 model:**
`mursalatUIN` (tesis UIN 2025; BAB IV belum dibaca; email penulis 2026-12-08, belum ada balasan tercatat per persiapan ini; rute pembimbing disetujui kondisional ~2026-12-22, §9A 254 Q7). Ini satu-satunya model DRAF dengan jalur kenaikan yang sudah diputus ambangnya (§9A 243: `validatedAttr` bila BAB IV cocok).

**Subtotal (a): 11 + 3 + 1 = 15.**

### 1.2 (b) Pusat/batas diperselisihkan — 6 model

- `mulk` (QS 67): pusat DISPUTED, 4 kandidat (§9A 41).
- `zalzalah` (QS 99): pusat DISPUTED (§9A 51) — HO 4–6 vs AyahGuide ay. 5 vs linear; varian `zalzalahCuypers` sudah `validatedAttr` (pusat ay. 5).
- `qalamAyahGuide` (QS 68): tepi pusat geser 1 ayat dari SRA; ay. 34 diperselisihkan 3 arah; preprint Rizvi 2021 sudah dibaca sebagai pembanding dan tidak menguatkan batas AG (§9A 254 Q3).
- `saba` (QS 34): pusat AG 15–21 vs Alinejad 22–30; batas B′/A′ ambigu pada ay. 43–45; putusan pertahankan AG DRAF (§9A 251).
- `ahzabKeluarga` (QS 33): batas luar 53–59 ditolak 2 saksi independen (53–58, ay. 59 passage sendiri; §9A 251).
- `ikhlas` (QS 112, Varian 2): kiasmus ditolak Cuypers MIDEO 2004 (terverifikasi dari teks); putusan pertahankan DRAF (§9A 251); Dockrat 2020 kini tercatat sebagai pembanding (§9A 254 Q6).

Catatan: sengketa pusat lain yang dikenal lab — QS 96 (tanpa model utama; `alaq` `validatedAttr` dengan sengketa dijelaskan), QS 15 (sudah diputuskan §9A 50), QS 51 SRA batas internal — **bukan** model DRAF dalam daftar 57, jadi tidak dihitung di sini. `kawthar` secara substantif juga sengketa atribusi, tetapi dihitung di (a1) karena penghambat utamanya ILL 3.

### 1.3 (c) Tanpa sumber pendukung — 1 model

`saffKiradoh` (QS 61): satu-satunya model yang tidak pernah mendapat pembanding pendukung dari semua perburuan; yang tercatat hanya pembanding kontra Ziaefar 2022 (§9A 253). Tidak ada jalur yang diketahui; ini keadaan, bukan putusan yang tertunda.

### 1.4 (d) Terblokir lain (QS 3, QS 12) — 0 dari 57 DRAF

QS 3 dan QS 12 memang tercatat terblokir dalam daftar terblokir lab (19 butir; hasil akhir Gelombang 13), tetapi **keduanya bukan model DRAF** — tidak ada model `aliImranIslahi` maupun `yusufIslahi` di prototipe, dan model utama QS 12 (`yusuf`, Qureshi 2017) berstatus hijau. Penghambat persisnya menurut standar:

- **QS 3 Ali 'Imran (§9A 235, TERBLOKIR tetap dengan bukti positif):** tamhid Islahi edisi Urdu Vol. 2 (OCR primer archive.org, dibaca) tidak memuat satu pun rentang ayat bernomor — nol penanda bagian/rentang — konvergen dengan "Analysis of Meanings" edisi Inggris yang berbentuk prosa ("two large sections", tanpa nomor ayat). Kontrol positif QS 29 (OCR sama rusaknya, 8 rentang terbaca jelas) menunjukkan ketiadaan ini bukti, bukan artefak OCR. Caveat: OCR nastaliq rusak berat; verifikasi visual halaman cetak disarankan sebagai penguat, bukan prasyarat. Jadi penghambatnya bukan akses, melainkan **sumbernya sendiri tidak memberi pembagian bernomor** yang bisa dijadikan model sekuensial.
- **QS 12 Yusuf:** enam judul bagian tafsir Islahi (I 1–6 … VI 102–111) memang mengubin 111 ayat, tetapi preseden penahan yang dicatat §9A 224 menolak menurunkan model dari judul tafsir untuk QS 12, dan putusan metode QS 55 (turun dari judul bagian tafsir) secara eksplisit **hanya untuk QS 55** — "tidak mengotorisasi penurunan dari judul tafsir untuk surah terblokir lainnya". Penghambatnya dengan demikian **putusan metode**, bukan ketersediaan teks. Membuka QS 12 memerlukan putusan ambang/metode baru dari pengguna (memperluas preseden QS 55), bukan riset.

Karena itu kategori (d) menyumbang **0** ke audit 57, dan kedua surah ini tidak diusulkan sebagai butir Gelombang 17 kecuali pengguna ingin membuka putusan metode QS 12 (lihat pertanyaan 5, §4 — rekomendasi: tidak sekarang).

### 1.5 (e) Lain-lain — 35 model

Kelompok terbesar; penghambat bersamanya adalah K4 (sumber populer saja — Heavenly Order/AyahGuide/QuranClub — tidak cukup untuk TERVALIDASI) dan perburuan menyeluruh yang sudah menghabiskan jalur gratis yang diketahui (0 kandidat P-01). Rinciannya:

- **Varian populer dari model utama yang sudah hijau:** `maryamHO`, `maryamZakaria`, `maryamYahyaHO`, `ahzab1`, `ahzabWak`, `ahzabBattle`, `maarijHO`, `nuhHO`, `muzzammil` (varian SRA-nya sudah `validatedAttr`; putusan pertahankan HO DRAF §9A 251), `qiyamah` (HO berbeda 6 batas dari `qiyamahSRA` yang sudah validated), `burujHO`, `burujHOSummary`, `adiyatHO`, `takathurHO`, `asrHO`, `humazahHO` (keempatnya varian HO dari model Cuypers tervalidasi; Cuypers 1999 menolak cincin QS 100/102/103), `ikhlasHO`, `falaq`, `falaqHO` (Farrin 2014: kiasmus berpasangan 113↔114, bukan cincin internal), `filQuraysh` (Rozov 2022: pasangan ya, cincin tidak).
- **Model populer tanpa saksi akademik pendukung (pembanding yang ada berbeda/kontra/netral):** `kahf` (Ja'faruddin 2021 lemah; putusan tahan §9A 251), `qasas` (al-Rubaie 2025 berbeda), `jinn` (Crone 2016 + Nassaj 2022 tercatat), `dukhan` (Dye & Azaiez 2016 cermin parsial, jahitan beda 1 ayat), `maun` (batas 3|4 kini 4 saksi, tetapi paralel HO-nya sendiri tanpa saksi), `kafirun`, `nasr` (Cuypers 2018 pratinjau tercatat §9A 256: satu potongan dua segmen, berbeda dari konsentris HO), `masad`, `saff` (Ziaefar 2022 kontra), `mursalat` (batas AG = batas refrain Islahi; saksi batas saja), `mursalatHO`, `sajdah` (O'Connor 2021 menolak mengusulkan cincin QS 32).
- **Duplikat dari model tervalidasi:** `haqqah` (duplikat `haqqahCuypers`), `muddaththir` (duplikat `muddaththirCuypers`; B2 dibiarkan §9A 251 sesuai §9A 113).
- **Ambang sudah diputus, tetap DRAF:** `maarij` (model linear; P-01 tetap ring/cermin, §9A 254 Q2; pembanding Islahi/Neuwirth/Alavimehr kini tercatat di modelNote-nya).

Hitungan (e): 20 + 12 + 2 + 1 = **35**. Daftar kunci lengkapnya: `kahf`, `maryamHO`, `maryamZakaria`, `maryamYahyaHO`, `qasas`, `ahzab1`, `ahzabWak`, `ahzabBattle`, `haqqah`, `maarij`, `maarijHO`, `nuhHO`, `jinn`, `muzzammil`, `muddaththir`, `qiyamah`, `dukhan`, `burujHO`, `burujHOSummary`, `maun`, `kafirun`, `nasr`, `masad`, `saff`, `mursalat`, `mursalatHO`, `sajdah`, `adiyatHO`, `takathurHO`, `asrHO`, `humazahHO`, `filQuraysh`, `ikhlasHO`, `falaq`, `falaqHO`.

**Rekonsiliasi:** (a) 15 + (b) 6 + (c) 1 + (d) 0 + (e) 35 = **57**. Dua model SEBAGIAN (`nur` 6/8, `muminun` 5/8) berada di luar audit ini.

---

## 2. Yang bisa dikerjakan sekarang — penilaian jujur per kandidat

Kriteria: tanpa menunggu pihak lain, tanpa putusan ambang baru. (Penerapan apa pun tetap butuh persetujuan pengguna atas cakupan gelombang; yang dinilai di sini adalah kelayakan teknis dan nilainya.)

### 2.1 Varian `tariq` Cuypers 2018 dari bacaan pratinjau — BISA, tetapi rekomendasi: siapkan payload, terapkan sesudah scan ILL

Fakta: model utama `tariq` (QS 86) saat ini `validated` dengan skema konsentris Cuypers 2001 (A 1–7 / x 8–10 / A′ 11–17; dicek dari berkas live). Pratinjau Cuypers 2018 hlm. 87–92 terbaca cukup lengkap: dua bagian paralel 1–10 dan 11–17, masing-masing dua potongan (1–4 + 5–10; 11–14 + 15–17), tanpa pusat tunggal — sudah dicatat sebagai pembanding BERBEDA di modelNote `tariq` (§9A 256). Usulnya: masukkan sebagai model varian baru berlabel pratinjau, status DRAF, hero 204→205 (DRAF 57→58, hijau tetap 145).

Pro:
- Skemanya utuh dari halaman yang terlihat (bukan parsial seperti QS 89/91); batas-batasnya tegas; atribusi terbaca langsung dari primer.
- Menangkap revisi penulis yang sama atas surahnya sendiri (2001 konsentris → 2018 paralel) — persis jenis divergensi yang lab ini dokumentasikan (bandingkan `baqarahFarrin2010` vs 2014).
- Pekerjaan bisa dimulai sekarang; tidak menunggu siapa pun.

Kontra:
- **Scan ILL tiba dalam hitungan hari** (perkiraan 3–7 hari sejak 2026-12-11). Menerapkan sekarang berarti membayar biaya penuh penerapan model baru tiga bahasa (segmen, terjemahan ID/EN dari Kemenag 2019/Saheeh, Arab Tanzil, modelNote ID/EN/AR, tombol, invarian) untuk label "pratinjau" yang hampir pasti harus diperbarui — dan mungkin dikoreksi rincian potongannya — begitu teks penuh terbaca. Kerja dua kali untuk keuntungan beberapa hari.
- Skema 2018 bersifat paralel, bukan cincin: modelnya akan berpivot −1 seperti model sekuensial, sehingga ia bukan kandidat P-01 dan tidak membuka jalur hijau apa pun; sebagai DRAF ia menambah penyebut DRAF (57→58) tanpa mengubah hijau — secara optik hero memburuk.
- Preseden lab untuk varian dari bacaan parsial belum ada; label pratinjau yang jujur (§9A 256) cukup untuk pencatatan pembanding, tetapi model penuh menuntut kelengkapan segmen/terjemahan yang pratinjau tidak jamin (mis. label potongan dan istilah Cuypers persisnya).

Penilaian: **nilai ilmiah nyata, urgensi nol.** Rekomendasi: kerjakan sekarang sebatas **payload siap-terap** (rancangan segmen 1–4/5–10/11–14/15–17, draf modelNote tiga bahasa, daftar verifikasi terhadap scan), terapkan sebagai varian — dengan status yang diputus saat itu (DRAF berlabel, atau penilaian `validatedAttr` karena atribusi terbaca penuh dari primer; itu putusan pengguna, bukan diasumsikan di sini) — setelah scan ILL diverifikasi cocok.

### 2.2 Pasangan antar-surah Cuypers 2018 sebagai lapisan model pasangan — BISA sebagian, rekomendasi: anotasi/desain saja, bukan model baru

Fakta: pratinjau memberi penempatan pasangan tingkat subbab — 85–86, 87–88, 89–90, 91–92 (hlm. 71) dan 105+106, 107+108, 109+110, 111+112 (hlm. 253) — dan sebagian sudah tercatat di modelNote terkait (§9A 256: 85–86 pada `buruj`/`tariq`, 89–90 pada `fajr`, 91–92 pada `shams`, 109+110 pada `nasr`). Lab sudah punya lapisan pasangan Islahi L1 (43 pasangan + 7 suplemen, TERVALIDASI atribusi), model lintas-surah `filQuraysh` (DRAF), dan catatan pasangan Farrin 113↔114 pada `falaq`.

Pro:
- Pasangan Cuypers adalah klaim struktural tingkat subbab yang eksplisit; mendokumentasikannya melengkapi peta pasangan lab dari sumber kedua yang independen dari Islahi.
- Sebagian sudah tercatat; melengkapi anotasi pasangan pada model yang belum disentuh (87, 88, 90, 92, 105–109, 111, 112) adalah pekerjaan modelNote kecil yang bisa dilakukan sekarang dari hlm. 71/253 saja.

Kontra:
- **Delapan model pasangan baru = hero 204→212 dengan +8 DRAF** dan tanpa satu pun skema internal yang terbaca (analisis individual QS 87/88/90/92/105–109/111/112 tidak terlihat di pratinjau). Itu inflasi model dari dua halaman ikhtisar — bertentangan dengan disiplin lab bahwa model masuk dengan skema yang terbaca.
- Tumpang tindih dengan pasangan Islahi L1 belum diperiksa dalam persiapan ini (ditandai belum terverifikasi): tanpa cek itu, lapisan pasangan Cuypers bisa menduplikasi atau bertabrakan label dengan L1.
- Rasional pasangan Cuypers (istilah median, kesinambungan tematik — mis. 109:6/110:2, hlm. 281) baru terbaca untuk satu pasangan; sisanya menunggu scan.

Penilaian: **anotasi ya, model tidak (belum).** Rekomendasi: (i) lengkapi anotasi pasangan di modelNote model terkait yang belum tercatat, berlabel pratinjau seperti §9A 256; (ii) kerjakan cek tumpang tindih vs L1 Islahi sebagai analisis; (iii) putusan desain lapisan pasangan (model vs anotasi vs lapisan peta tersendiri) diambil sesudah scan ILL, ketika rasional tiap pasangan terbaca.

### 2.3 Kandidat lain yang ditemukan dari standar/laporan

- **Protokol penerimaan scan ILL Cuypers (siapkan sekarang):** tabel perbandingan kosong per surah 85–92 dan 105–112 (skema Cuypers 2018 vs model live vs status), daftar halaman kunci, dan kriteria cocok/berbeda/menolak — pola dokumentasi AyahGuide QS 34/71/68. Biaya kecil, membuat hari kedatangan scan langsung produktif. **Rekomendasi: kerjakan.**
- **Checklist verifikasi BAB IV `mursalatUIN` (siapkan sekarang):** daftar verbatim yang harus dicocokkan (pembagian segmen hlm. 64, korespondensi pasangan hlm. 82, catatan wajib skema timpang/refrain/pivot lebar) agar balasan penulis bisa dinilai dalam satu sesi. **Rekomendasi: kerjakan** (kecil).
- **Audit klaim kedaluwarsa putaran kedua:** sesudah §9A 254–256, sebagian modelNote mungkin masih menyatakan hal yang kini berubah (mis. "bab Cuypers 2018 belum dibaca" pada model QS 105–112 selain lima yang disentuh §9A 256; status Semantic Scholar; ejaan Zulliandi sudah terkoreksi). Audit hanya-baca ala A1–A12, penerapan menunggu persetujuan. **Rekomendasi: kerjakan auditnya.**
- **Rujukan silang korpus QS 16+:** pola §9A 255 (QS 1–15) dapat dilanjutkan bila prototipe korpus QS 16/17/… sudah ada — keberadaannya **belum terverifikasi dalam persiapan ini** dan wilayahnya bersinggungan dengan chat utama. **Rekomendasi: verifikasi-dulu; terapkan hanya untuk slug yang terbukti ada.**
- **Penutupan Semantic Scholar:** bukan pekerjaan sekarang (menunggu jadwal 08:05 dan aktivasi key), tetapi pencatatan hasilnya — berhasil atau 429 lagi — adalah butir gelombang yang pasti. Bila 429 lagi dengan key aktif, itu temuan yang harus dilaporkan apa adanya, bukan dijadwalkan ulang tanpa putusan.
- **Yang sengaja TIDAK diusulkan:** verifikasi mobile EN/AR (pengguna menunda; hanya dari ponselnya), re-share tautan publik (hanya atas permintaan eksplisit; backlog-nya kini mencakup §9A 254–256), sinkronisasi portal geometryqu (milik chat lain), verifikasi Shahzad 2026 (peer-review belum terverifikasi; jangan dijadikan kandidat), Rozov 2022 dari situs resmi (hanya abstrak; nilai rendah), pembukaan QS 12 lewat perluasan preseden QS 55 (putusan metode — pertanyaan 5).

---

## 3. Rekomendasi cakupan Gelombang 17

| # | Butir | Jenis | Dampak hero |
|---|-------|-------|-------------|
| 1 (kondisional) | `mursalatUIN` — hanya bila penulis membalas dengan BAB IV (checklist §2.3 disiapkan lebih dulu); rute pembimbing ~22 Des sesuai §9A 254 Q7 | Verifikasi + pembukuan | 145 → **146** bila lolos; selain itu batal tanpa pengganti |
| 2 (kondisional) | Penerimaan scan ILL Cuypers 2018: baca dua bab penuh, bandingkan per surah (85–92, 105–112) dengan model live, catat pembanding; nilai varian `tariq` 2018 dan anotasi pasangan dari teks penuh | Riset + pencatatan | Tidak ada kenaikan yang dijanjikan; kemungkinan model varian baru (total naik, hijau belum tentu) hanya atas putusan pengguna |
| 3 | Penutupan Semantic Scholar: jalankan ulangan berkey (terjadwal 2026-12-11 08:05), catat hasilnya apa adanya | Riset kecil | — (menutup lubang kueri terakhir atau mengonfirmasinya tetap terbuka) |
| 4 | Persiapan + audit sekarang: payload `tariq` siap-terap, protokol penerimaan ILL, checklist BAB IV, audit klaim kedaluwarsa putaran kedua, cek tumpang tindih pasangan Cuypers vs L1 Islahi, verifikasi rujukan silang QS 16+ | Analisis/persiapan | — (tanpa perubahan status) |
| 5 (opsional, atas putusan) | Lengkapi anotasi pasangan Cuypers di modelNote yang belum tercatat (berlabel pratinjau) | Pencatatan kecil | — |

Kejujuran dampak: seperti Gelombang 16, gelombang ini didominasi kondisional. Bila penulis tidak membalas dan scan ILL terlambat/ditolak sebagian (babnya panjang: ±92 dan ±49 halaman; perpustakaan pemberi bisa membatasi), Gelombang 17 menyusut menjadi Butir 3–4 — dan itu hasil yang benar, bukan kegagalan.

---

## 4. Pertanyaan keputusan untuk pengguna (maksimal 5, masing-masing dengan rekomendasi)

1. **Varian `tariq` Cuypers 2018:** masukkan sekarang sebagai model DRAF berlabel pratinjau (hero 204→205), atau siapkan payload saja dan terapkan sesudah scan ILL terverifikasi? **Rekomendasi: payload sekarang, terapkan sesudah scan** (§2.1).
2. **Pasangan antar-surah Cuypers:** jadikan model pasangan baru, cukup anotasi modelNote, atau tunda sampai scan tiba? **Rekomendasi: anotasi + cek tumpang tindih L1 sekarang; putusan desain lapisan sesudah scan** (§2.2).
3. **Cakupan Gelombang 17 (§3 Butir 1–5):** setujui seperti diusulkan? **Rekomendasi: setujui** — Butir 1–2 kondisional, Butir 3–4 berjalan tanpa menunggu, Butir 5 opsional.
4. **Duplikat DRAF `haqqah`/`muddaththir`:** pertahankan sebagai riwayat (status quo §9A 113/251) atau pensiunkan dari prototipe? **Rekomendasi: pertahankan** — memensiunkan mengubah total hero dan menghapus jejak perbandingan tanpa keuntungan ilmiah.
5. **QS 12 lewat perluasan preseden QS 55:** buka putusan metode (turunkan `yusufIslahi` dari enam judul tafsir) atau biarkan terblokir? **Rekomendasi: biarkan terblokir** — preseden QS 55 secara eksplisit dibatasi pada QS 55; membukanya adalah perubahan metode yang sebaiknya tidak dicampur ke gelombang kondisional ini.

---

## 5. Batasan & kejujuran

- Laporan ini analisis saja: tidak ada model yang diklaim TERVALIDASI, tidak ada status yang diubah, tidak ada §9A baru, tidak ada push.
- Daftar 57 DRAF dan rincian penghambat per model diambil dari inventaris Gelombang 16 (Lampiran A/B), yang diparse dari berkas live pada 2026-12-10; §9A 254–256 sesudahnya hanya menambah pencatatan pembanding dan rujukan silang, tanpa perubahan status — tetapi tally 57 **tidak dihitung ulang** dengan parser dalam persiapan ini. Bila prototipe berubah di luar §9A 254–256, audit ini perlu diulang.
- Kategori audit adalah pengelompokan penghambat utama oleh laporan ini, bukan label `draftReason` prototipe (pop 48 / unread 7 / disp 2 menurut fungsi; substantif pop 47 / unread 7 / disp 3 karena `kawthar`). Kedua pengelompokan menjawab pertanyaan berbeda dan tidak saling menggantikan.
- Tumpang tindih pasangan Cuypers 2018 vs pasangan Islahi L1 **belum diperiksa**; keberadaan prototipe korpus QS 16+ **belum terverifikasi**; isi kotak masuk (balasan penulis `mursalatUIN`, notifikasi ILL, hasil ulangan S2) tidak diperiksa dalam persiapan ini — status ketiganya dikutip dari konteks tugas/§9A 254–256.
- Bacaan Cuypers 2018 yang dirujuk di sini hanya halaman pratinjau yang terlihat (§9A 256); skema QS 87/88/90/92/105–109/111/112 tidak diketahui dan tidak dikarang dalam laporan ini.

---

*Akhir laporan persiapan Gelombang 17 — 2026-12-11. Usulan ini menunggu putusan pengguna; tidak ada status model yang berubah karenanya.*
