# Validasi Otomatis Gelombang 10 — Isi Terjemahan Islahi + QS 95 + QS 55 + Sapu Rute Terblokir

**Tanggal:** 2026-12-02 (koordinator Gelombang 10; mandat pengguna 2026-12-01 22:03 PST)
**Status:** PROPOSAL-ONLY — tidak ada edit prototipe, tidak ada perubahan status, tanpa push GitHub, tanpa email, tanpa Agent37.
**Laporan tim:** `hidden_files/sumber-terjemahan-gelombang10.md` (Tim A, sumber per-ayat), `hidden_files/validasi-otomatis-gelombang10-tim-B-qs95-qs55.md` (Tim B), `hidden_files/validasi-otomatis-gelombang10-tim-C-rute-terblokir.md` (Tim C, 477 baris), `hidden_files/validasi-otomatis-gelombang10-tim-D-payload-gel7.md` (Tim D), `hidden_files/validasi-otomatis-gelombang10-tim-E-payload-gel8.md` (Tim E, 774 baris), `hidden_files/validasi-otomatis-gelombang10-tim-F-payload-gel9.md` (Tim F, 499 baris).
**Baseline:** hero **200 model**, hijau **135** (50 `validated` + 85 `validatedAttr`), DRAF **63**, SEBAGIAN TERVALIDASI **2** (Nur 6/8, Mu'minun 5/8). §9A terakhir yang tercatat: **222** (verifikasi koordinator: `§9A 223` muncul 0× di `standar-korpus.md`; "Hasil akhir gelombang 9", standar baris 803).

## §0. Ringkasan eksekutif

- **Acuan terjemahan per-ayat kini ada dan terverifikasi (Tim A):** ID Kemenag 2019 dari 3 PDF resmi Pustaka Lajnah (LPMQ) — `terjemahan-kemenag2019-per-ayat.txt`, SHA `a580c35a…43f7a`, 6.236 ayat, lolos uji edisi §9A 84 (100:8 "pada harta", 105:5 tanpa "(Allah)"); EN Saheeh International dari Tanzil `en.sahih` — `terjemahan-saheeh-per-ayat.txt`, SHA `84ba3ca6…f41a8f0`, 6.236 ayat, jumlah per surah cocok 114/114 vs Tanzil.
- **57 payload terjemahan selesai (Tim D/E/F): 446 segmen baru terisi, 4.195 ayat** — Gelombang 7: 20 model / 100 segmen / 594 ayat; Gelombang 8: 4 model / 45 segmen baru / 425 ayat (+ S1 muminunIslahi dibawa apa adanya); Gelombang 9: 33 model / 301 segmen / 3.176 ayat. Semua `trans.id`/`trans.en` verbatim dari acuan; `trans.ar` tetap `""`. Verifikasi independen koordinator: 894 string diperiksa, 892 cocok persis — 2 selisih hanya S1 muminunIslahi yang memang sengaja tidak diganti.
- **Daftar koreksi string live yang sudah terisi: 170 pasangan segmen-bahasa menyimpang dari acuan verbatim** (dari 190 perbandingan; hanya 20 identik) pada 21 model — Gelombang 7: 120/124; Gelombang 8: 32/48; Gelombang 9: 18/18. Temuan terbesar: live `maarijIslahi` 70:19–35 (ID) menghilangkan isi 70:29–31. Koreksi diusulkan sebagai butir §9A terpisah (§9A 228), bukan diterapkan diam-diam.
- **2 usulan model baru:** QS 4 `nisaIslahi` (31 bagian, ubin terverifikasi; sub-putusan penerjemah Vol. 2) dan QS 55 `rahmanIslahi` (3 bagian tafsir; usulan metode — cakupan hanya QS 55).
- **Disambiguasi QS 95 §3.4** (editorial, tanpa butir status — §9A 230 mengikuti preseden butir editorial): transposisi sistematis 92↔94; dibaca menurut nama pasangannya 94+93, bukan 94+92.
- **Terblokir:** QS 1, QS 3 (prosa tanpa nomor), QS 9 (rute terbuka: berkas Tawbah ditemukan, fetch gagal — live browser gelombang berikut), QS 12 (rute Urdu dicatat, belum diverifikasi), QS 29 (5 rute gagal). 23 surah terblokir tidak berubah (verifikasi 0-temuan Gelombang 9 tetap berlaku).
- **PTIQ: MASIH BELUM MEMBALAS** (cek tunggal ronde ini, 2026-12-02 15:13 PST, read-only). Bila masih belum dibalas s.d. 2026-12-04, tindak lanjut ringan butuh putusan pengguna.
- **Caveat tombol UI (§9A 142) tetap berlaku:** 81 model tanpa tombol (80 Islahi + `shamsAlsulaimi`); dua model baru ronde ini juga akan masuk tanpa tombol bila disetujui (total 83). Perbaikan tetap butuh otorisasi terpisah — bukan bagian batch ini.
- **Dampak angka bila ke-8 butir disetujui apa adanya:** hero 200 → **202**; hijau 135 → **137** (50 `validated` + 87 `validatedAttr`); DRAF tetap 63; SEBAGIAN tetap 2 (137+2+63 = 202 ✓). RING_FOR_SURAH tidak berubah (76 kunci). Terjemahan: 57 model terisi + 21 model dikoreksi; tidak ada perubahan hitungan dari butir terjemahan.

## §1. Pemetaan nomor §9A (223–230)

Nomor terakhir di standar: 222. Pemetaan disepakati koordinator:

| §9A | Butir | Isi |
|---|---|---|
| 223 | Tim C §1 | QS 4 `nisaIslahi` (31 bagian) — TERVALIDASI (atribusi), dengan sub-putusan penerjemah Vol. 2 |
| 224 | Tim B §2 | QS 55 `rahmanIslahi` (3 bagian tafsir) — usulan metode, TERVALIDASI (atribusi), cakupan hanya QS 55 |
| 225 | Tim D | Isi terjemahan 20 model Gelombang 7 (100 segmen) — verbatim dari acuan |
| 226 | Tim E | Isi terjemahan 4 model Gelombang 8 (45 segmen baru) — verbatim dari acuan |
| 227 | Tim F | Isi terjemahan 33 model Gelombang 9 (301 segmen) — verbatim dari acuan |
| 228 | Tim D/E/F §5 | Koreksi string terjemahan live 21 model (170 pasangan) — ganti ke verbatim acuan |
| 229 | Tim A §7 | Kunci revisi Saheeh: Tanzil `en.sahih` (2011) sebagai acuan lab; revisi resource-20 dicatat, tidak diadopsi |
| 230 | Tim B §1 | Disambiguasi dossier QS 95 §3.4 (editorial, tanpa perubahan status) |

Pengelompokan butir 225–227 per gelombang (bukan per model seperti Gelombang 7–9) adalah penyimpangan sadar dari preseden: keputusannya tunggal dan seragam per gelombang (isi dari acuan verbatim), sementara payload tetap per model sehingga penerapan dan pengecualian per model tetap dimungkinkan. Varian angka per skenario di §8.

## §2. Tabel master — isi terjemahan 57 model

**Acuan (keduanya 6.236 ayat, urutan Tanzil, SHA terverifikasi — Tim A §2–§3):** ID `terjemahan-kemenag2019-per-ayat.txt` (SHA `a580c35a…43f7a`); EN `terjemahan-saheeh-per-ayat.txt` (SHA `84ba3ca6…f41a8f0`). Konvensi payload (pola Gelombang 8/9): tiap segmen `trans.id`/`trans.en` = gabungan teks acuan per-ayat (satu spasi antar-ayat) dibungkus kutip kurva "…" + sitasi "(X–Y)" (muminunIslahi memakai "(23:X–Y)" mengikuti S1 live-nya); `trans.ar` tetap `""`; tanda baca tiap ayat verbatim dari acuan. Normalisasi yang diizinkan HANYA tiga artefak berkas Tanzil ("Allah 's" → "Allah's", "al- Masjid" → "al-Masjid", spasi hilang sebelum kutip buka) — total 10 instans di seluruh batch (Tim D 0, Tim E 1, Tim F 9); kuirk acuan lain dipertahankan verbatim dan dicatat.

### Gelombang 7 — 20 model, 100 segmen, 594 ayat (Tim D)

| Model (QS) | Segmen | Model (QS) | Segmen |
|---|---|---|---|
| zukhrufIslahi (43) | 7 | mujadalahIslahi (58) | 6 |
| jathiyahIslahi (45) | 5 | hashrIslahi (59) | 4 |
| ahqafIslahi (46) | 5 | mumtahinahIslahi (60) | 6 |
| muhammadIslahi (47) | 6 | jumuahIslahi (62) | 3 |
| fathIslahi (48) | 9 | munafiqunIslahi (63) | 2 |
| hujuratIslahi (49) | 4 | taghabunIslahi (64) | 6 |
| talaqIslahi (65) | 2 | haqqahIslahi (69) | 4 |
| tahrimIslahi (66) | 3 | muddaththirIslahi (74) | 6 |
| mulkIslahi (67) | 8 | takwirIslahi (81) | 5 |
| mutaffifinIslahi (83) | 4 | burujIslahi (85) | 5 |

### Gelombang 8 — 4 model, 45 segmen baru, 425 ayat (Tim E)

| Model (QS) | Segmen baru | Catatan |
|---|---|---|
| maidahIslahi (5) | 24/24 | — |
| kahfIslahi (18) | 8/8 | Tidak diiris dari `kahf` (ringkasan) |
| muminunIslahi (23) | 6/7 (S2–S7) | S1 sengaja tetap live; koreksinya di §9A 228 |
| qasasIslahi (28) | 7/7 | — |

### Gelombang 9 — 33 model, 301 segmen, 3.176 ayat (Tim F)

| Model (QS) | Segmen | Model (QS) | Segmen | Model (QS) | Segmen |
|---|---|---|---|---|---|
| baqarahIslahi (2) | 6 | furqanIslahi (25) | 5 | ghafirIslahi (40) | 7 |
| anamIslahi (6) | 28 | shuaraIslahi (26) | 9 | fussilatIslahi (41) | 12 |
| arafIslahi (7) | 12 | namlIslahi (27) | 7 | shuraIslahi (42) | 6 |
| anfalIslahi (8) | 20 | rumIslahi (30) | 5 | qafIslahi (50) | 7 |
| yunusIslahi (10) | 16 | luqmanIslahi (31) | 5 | turIslahi (52) | 3 |
| hudIslahi (11) | 12 | fatirIslahi (35) | 8 | najmIslahi (53) | 5 |
| radIslahi (13) | 13 | yasinIslahi (36) | 7 | qamarIslahi (54) | 3 |
| ibrahimIslahi (14) | 7 | saffatIslahi (37) | 6 | waqiahIslahi (56) | 6 |
| nahlIslahi (16) | 15 | sadIslahi (38) | 8 | ghashiyahIslahi (88) | 4 |
| israIslahi (17) | 16 | zumarIslahi (39) | 7 | — | — |
| tahaIslahi (20) | 3 | anbiyaIslahi (21) | 9 | — | — |
| hajjIslahi (22) | 12 | nurIslahi (24) | 12 | — | — |

Total batch: 57 model / 446 segmen baru / 4.195 ayat baru (payload memuat 447 segmen — termasuk S1 muminunIslahi yang dibawa apa adanya; 4.206 ayat tercakup).

## §3. Per butir — temuan, bukti, rekomendasi

### §9A 223 — QS 4 an-Nisa', `nisaIslahi`, 31 bagian — TERVALIDASI (atribusi), dengan sub-putusan penerjemah (Tim C §1)

Bukti: Islahi, *Tadabbur-i Qur'an*, terj. Inggris, "Analysis of Meanings", Vol. 2 lokal (PDF hlm. 207–211, cetak 4–8; md5 `bd3d772b…`), dibaca penuh. Rentang: 1–6, 7–14, 15–18, 19–21, 22–25, 26–28, 29–31, 32–33, 34–35, 36–40, 41–42, 43–45, 46–47, 48–57, 58–59, 60–70, 71–76, 77–80, 81–85, 86–87, 88–91, 92–94, 95–100, 101–104, 105–126, 127–130, 131–147, 148–149, 150–162, 163–175, 176. **Ubin terverifikasi programatik vs Tanzil (koordinator, §7): 31 segmen, 176 ayat, kontigu 1–176, tanpa koreksi label.** Silang tafsir SEBAGIAN (22 section; potongan batas beda di 21/22, 43/44, 130/131, 147/148; "Section XXI" tertulis dua kali) — pola yang sama dengan QS 30/39 Gelombang 9; label Analysis eksplisit dan mengubin. Pendahuluan QS 4 (hlm. 206) mengonfirmasi QS 4 suplemen QS 3 ("dovetails") — dukungan L1, bukan perubahan. Kunci `nisaIslahi` 0× di standar maupun prototipe live. **Sub-putusan (§1.4 Tim C): penerjemah Vol. 2 belum terverifikasi** (berkas tanpa halaman judul; diduga Saleem — DRAF, konsisten dengan catatan dossier pasangan Vol. 2/3/6). Bila pengguna menerima dugaan Saleem: TERVALIDASI (atribusi). Bila menahan: masuk sebagai DRAF (bukan gugur — rentangnya tetap Islahi, hanya saksinya yang ditahan). Dampak: hero 200→201, hijau 135→136 (atau DRAF 64 bila ditahan). Caveat tombol UI §9A 142 berlaku. **Rekomendasi: TERVALIDASI (atribusi).**
*Provenansi: butir QS 3–4 berasal dari antrean Gelombang 10 di §10 sintesis Gelombang 9, BUKAN dari brief induk — ditandai di laporan Tim C §0 dan §1.*

### §9A 224 — QS 55 ar-Rahman, `rahmanIslahi`, 3 bagian tafsir — usulan metode, TERVALIDASI (atribusi), cakupan HANYA QS 55 (Tim B §2)

Bukti: Saleem, Vol. 8, PDF hlm. 105–134. **Tidak ada judul "Analysis"** (0× di hlm. 105–134 — verifikasi ulang Tim B). Yang ada: pendahuluan "Tone of the Sūrah…" (hlm. 105–106), "Some Difficulties…" (hlm. 106–107), prosa koherensi (hlm. 109–110), lalu tiga judul bagian tafsir: **Section I (Verses 1-30)** (hlm. 110), **Section II (Verses 31-45)** (hlm. 122), **Section III (Verses 46-78)** (hlm. 126). Ubin 30+15+33 = 78 ✓ (verifikasi koordinator, §7). Isi bermakna: I = tanda penciptaan/keadilan; II = hisab/neraka (intro: *"the Day which people are being warned of is portrayed"*); III = dua surga (muqarrabīn 46–61, aṣḥāb al-yamīn 62–78). **Penilaian metode (Tim B, direkomendasikan DISETUJUI):** (a) bagian-bagian ini ada di tubuh tafsir (bukan kelompok terjemahan); Bagian II/III punya intro bersuara Islahi; prosa koherensi hlm. 109–110 membelok tepat pada 30/31 dan 45/46 — dua saksi penulis independen. Penahan: tanpa judul Analysis; apakah judul seksi mereproduksi Urdu tidak dapat dipastikan dari edisi Inggris; ada artefak header ("Verses: 46-78" sudah di hlm. 107–109). (b) Mendukung: `baqarahIslahi` (§9A 188, dari Overview non-Analysis, TERVALIDASI); judul tafsir sebagai saksi koreksi label di 5 kasus (§9A 183/184/193/197/206); QS 55 satu-satunya Makki Kel. VI tanpa model Islahi. (c) Menolak: QS 12 — diverifikasi ulang dari Vol. 4: seksi tafsir I (1–6)…VI (102–111) mengubin 111, Analysis hanya prosa, tanpa `yusufIslahi` (0×); larangan kelompok terjemahan (Gel. 7 §4; QS 101); seksi tafsir ≠ Analysis dan terbukti divergen (QS 30, 56, 6, 8, 54, 53). **Konsekuensi bila disetujui:** `rahmanIslahi` sekuensial (`pivotIndex: -1`), 1–30/31–45/46–78; `RING_FOR_SURAH[55]` tetap `rahman` (tripartit Farrin 2014 tetap model utama); hero →202 (bersama §9A 223), hijau →137. Status TERVALIDASI (atribusi) direkomendasikan — standar yang sama dengan semua model Islahi lain dari edisi Saleem; DRAF akan tidak konsisten. **Cakupan: HANYA QS 55 — bukan otorisasi umum untuk 22 surah terblokir lain.** Draf butir lengkap di laporan Tim B. **Rekomendasi: DISETUJUI, TERVALIDASI (atribusi).**

### §9A 225 — Isi terjemahan 20 model Gelombang 7 (100 segmen, 594 ayat) — verbatim dari acuan (Tim D)

Payload: 20 berkas `hidden_files/payload-w10-trans-<kunci>.txt` (daftar §2). Semua `trans.id`/`trans.en` diiris verbatim per-ayat dari acuan (§2); `trans.ar` tetap `""`; kalimat terjemahan `modelNote` diganti di 3 locale. Verifikasi Tim D: round-trip per surah 20/20; 200/200 string cocok persis vs acuan; diff payload vs blok live tepat `nSeg + 1` baris per model (hanya baris `trans` + 1 baris `modelNote`); `node --check` lolos; 0 segmen tak terisi. Blok live diekstrak utuh dan terbukti identik byte-per-byte dengan berkas `payload-prototipe-*.txt` lama; rentang live cocok 20/20 dengan inventaris koordinator. Normalisasi: 0 instans (ketiga artefak Tanzil tidak muncul di 20 surah ini); kuirk acuan dipertahankan verbatim (mis. QS 43:13 EN `say. "Exalted…"` dan kutip membentang 43:13–14). Catatan: satu RLM (U+200F) tersisa di payload `muddaththirIslahi` pada teks yang tidak diganti ("StRBS ‏37"), dipertahankan byte-identik. **Status terjemahan sesudah penerapan: TERVERIFIKASI terhadap Kemenag 2019 (PDF resmi LPMQ) dan Saheeh International (Tanzil en.sahih)** — bukan lagi DRAF; kalimat `modelNote` mencatatnya. Tidak ada perubahan hitungan model/status. **Rekomendasi: TERAPKAN.**

### §9A 226 — Isi terjemahan 4 model Gelombang 8 (45 segmen baru, 425 ayat) — verbatim dari acuan (Tim E)

Payload: `payload-w10-trans-maidahIslahi.txt` (24/24), `-kahfIslahi.txt` (8/8), `-muminunIslahi.txt` (S2–S7; S1 sengaja tetap live), `-qasasIslahi.txt` (7/7). Rentang live cocok dengan inventaris koordinator 46/46 — tanpa selisih. Acuan diverifikasi ulang (6.236 ayat, 114/114 surah vs Tanzil); R33/Bimas/resource 20/resource 33 TIDAK dipakai; QS 18 tidak diiris dari `kahf` (ringkasan). Normalisasi: 1 instans — maidah S8 EN 5:21 `Allah 's` → `Allah's`. Verifikasi Tim E: round-trip 46/46; byte-identitas (diff hanya baris `trans` + `modelNote`); `node --check` lolos; 45/45 segmen kosong terisi, 0 gagal iris. Catatan proses: percobaan pertama gagal karena string pengganti `trans` menyertakan penutup ` }` yang sudah ada di teks asli — diperbaiki, keempat payload dibangun ulang, verifikasi ulang penuh; isi terjemahan tidak berubah. **Status terjemahan sesudah penerapan: TERVERIFIKASI** (seperti §9A 225). **Rekomendasi: TERAPKAN.**

### §9A 227 — Isi terjemahan 33 model Gelombang 9 (301 segmen, 3.176 ayat) — verbatim dari acuan (Tim F)

Payload: 33 berkas `hidden_files/payload-w10-trans-<kunci>.txt` (daftar §2). Verifikasi Tim F: round-trip per surah 33/33; byte-identitas 33/33 (hanya baris `trans` + 1 baris `modelNote`); `node --check` lolos; silang rentang NIHIL selisih (live == inventaris koordinator == tabel master §2 Gelombang 9). Normalisasi: 9 instans — `Allah 's` → `Allah's` ×8 (2:104, 2:274, 7:73, 8:67, 11:64, 11:83, 24:53, 30:56), `al- Masjid` → `al-Masjid` ×1 (2:149, satu-satunya se-korpus); spasi hilang sebelum kutip buka 0 instans (2:131 yang disebut Tim A sebagai contoh ternyata sudah berspasi di berkas acuan durable). Catatan proses: draf pertama tertulis dengan koma ganda (`},,`) di akhir blok — diperbaiki ke `},` dan diverifikasi ulang. **Status terjemahan sesudah penerapan: TERVERIFIKASI** (seperti §9A 225). **Rekomendasi: TERAPKAN.**

### §9A 228 — Koreksi string terjemahan live 21 model (170 pasangan segmen-bahasa) — ganti ke verbatim acuan (Tim D/E/F §5–§6)

Latar: spot-check Tim A (§6) membuktikan string live 87/91 bukan verbatim 2019/Saheeh; daftar koreksi tiga tim mengukurnya penuh. **Total: 190 perbandingan, 170 menyimpang, 20 identik.**

| Gelombang | Perbandingan | Menyimpang | Identik | Pola |
|---|---|---|---|---|
| 7 (14 model) | 124 (62 segmen × 2) | 120 | 4 | ID hampir semua redaksi lama bukan Kemenag 2019 (58/62 sedang/besar); EN terbagi dua — 6 model pertama Saheeh yang dirapikan kalimatnya (isi 0,94–1,00), 8 sisanya parafrase/redaksi lain yang jauh dari Saheeh Tanzil. Hanya 4 cocok persis (`dukhanIslahi` 44:58–59 EN, `saffIslahi` 61:1–4 EN, `qiyamahIslahi` 75:20–25 EN, `dahrIslahi` 76:1–3 EN). Klasifikasi: COCOK 4, COCOK-KUTIP 1, COCOK-ISI 12, HAMPIR 14, BEDA-SEDANG 35, BEDA-BESAR 58. |
| 8 (4 model + S1) | 48 | 32 | 16 | hijrIslahi 6/12 (ID redaksi lama semua 6 segmen, rasio kata 0,41–0,65; EN 6/6 IDENTIK); sajdahIslahi 5/12 (ID hampir verbatim 2019 — ejaan MahaX 32:4–9, +"Jika" 32:10, tanda baca; EN 6/6 identik); sabaIslahi 13/16 (ID hampir verbatim — MahaX + "Lauhulmahfuz"→"Lauh Mahfuz"; EN rasio isi 1,000 di semua 8 segmen — bedanya hanya gaya kutip '…' vs "…"); shamsAlsulaimi 6/6 (ID+EN parafrase/redaksi lain; EN kehilangan glosa `[…]`; deviasi terbesar S2 EN, rasio kata 0,303); muminunIslahi S1 2/2 (ID 0,937/0,964 — klausa 23:6 hilang + "serta"→"dan"; EN 0,780/0,922 — klausa 23:6 hilang, "doers of zakat" vs "observant of zakah", "carefully" hilang). |
| 9 (2 model) | 18 | 18 | 0 | maarijIslahi 8/8, alaIslahi 10/10. **Temuan terbesar: live `maarijIslahi` 70:19–35 (ID) menghilangkan isi 70:29–31** — "(Termasuk orang yang selamat dari azab adalah) orang-orang yang menjaga kemaluannya, kecuali terhadap istri-istri mereka atau hamba sahaya yang mereka miliki. Sesungguhnya mereka tidak tercela (karena menggaulinya). Maka, siapa yang mencari (pelampiasan syahwat) selain itu, mereka itulah orang-orang yang melampaui batas." — lalu melompat ke parafrase 70:29–32 dan menghilangkan pula frasa pembuka "(Termasuk orang yang selamat dari azab adalah)" di 70:29 dan 70:32. EN maarij lebih dekat (isi 0,87–0,96 — dominan hilangnya glosa `[…]` Saheeh); alaIslahi sesuai dugaan §6 Tim A (ID redaksi lain, EN parafrase; 87:9–13 EN paling jauh, rasio isi 0,529). |

Bukti lengkap: `hidden_files/koreksi-w10-trans-gel7.json` (metadata + 124 records), laporan Tim E §5 (48 perbandingan), `hidden_files/w10-F-corrections.json` (maarijIslahi 8 + alaIslahi 10 records). **Tidak ada perubahan status model** (shamsAlsulaimi tetap DRAF skema / atribusi TERVALIDASI; `maarijIslahi` tetap TERVALIDASI atribusi); yang berubah hanya string terjemahan — dicatat di `modelNote` dan log prototipe bila diterapkan. Menolak butir ini berarti string live tetap apa adanya (dan label "Kemenag 2019/Saheeh" pada segmen-segmen itu tetap tidak verbatim). **Rekomendasi: TERAPKAN (ganti ke verbatim acuan).**

### §9A 229 — Kunci revisi Saheeh: Tanzil `en.sahih` (2011) sebagai acuan lab; revisi resource-20 dicatat, tidak diadopsi (Tim A §4.3, §5.2, §7)

Fakta: dossier korpus utama QS 2 §6 (ayat 101–286) dan QS 5 §3.4 memakai Quran.com API v4 resource 20 — **revisi Saheeh International yang LEBIH BARU daripada Tanzil `en.sahih`** (Last Update April 24, 2011). Buktinya: SEMUA 84 diff EN QS 2 ada di ayat 101–286 (1–100 cocok 100/100); kelasnya glosa `[i.e., …]` (52 ayat), tanda baca (19), kapitalisasi (12), kata riil (16 — mis. "possessor" vs "full", "battle" vs "fighting", "Aware" vs "Acquainted", "Unzurna" vs "Unthurna"); pola yang sama di QS 5 (17 diff dari 45 ayat). Ini perbedaan revisi, bukan kesalahan salah satu sisi. **Keputusan yang diusulkan:** acuan EN lab adalah **Tanzil `en.sahih`** (berkas durable `terjemahan-saheeh-per-ayat.txt`, SHA `84ba3ca6…f41a8f0`) — dapat diverifikasi, berlisensi CC via Tanzil, dan menjadi dasar seluruh payload Gelombang 10. Revisi resource-20 dicatat sebagai varian yang diketahui dan TIDAK diadopsi tanpa putusan tersendiri. Catatan: keputusan ini menyangkut acuan geometri; dossier korpus utama yang sudah memakai resource-20 adalah urusan main chat (lihat §6). **Rekomendasi: KUNCI Tanzil `en.sahih` sebagai acuan Saheeh lab.**

### §9A 230 — Disambiguasi dossier QS 95 §3.4 (editorial, tanpa perubahan status) (Tim B §1)

Verifikasi ulang dari PDF: catatan kaki Vol. 9 PDF hlm. 337 diekstrak ulang dengan `pdftotext` ronde ini — **identik** dengan kutipan Gelombang 8 Tim B. Teks utama: *"…my explanation of verses 92:5-7 and 94:5 of the last two paired-sūrahs."* Catatan kaki verbatim: *"There seems to be an obvious omission here. As per Iṣlāḥī's own scheme sūrahs 92 (Alam Nashraḥ) and 93 (Ḍuḥā) form a pair and not sūrahs 92 (Alam Nashraḥ) and 94 (Layl). (Translator)"* **Disambiguasi:** satu transposisi sistematis 92↔94 pada nomor (nama konsisten benar). Dibaca menurut nama: pasangan = **94+93, BUKAN 94+92**; teks utama bermakna 93:5-7 dan 94:5. L1 (91–92, 93–94) dan QS 95 = LINK **tidak berubah**; frasa Gelombang 7 ("92+93, bukan 92+94") tidak boleh diteruskan. **Usulan teks pengganti §3.4** (butir QS 95, dossier baris 107) ditulis lengkap di laporan Tim B, plus **dua baris konsekuensial** yang frasanya menyesatkan: §5 baris 232 dan §6 baris 480 sama-sama menulis "pasangan 92/94" — diusulkan menjadi "dua pasangan berurutan 91–92 dan 93–94". Tidak perlu perubahan status; diterapkan oleh koordinator penerapan bersama batch (bukan butir model). **Rekomendasi: TERAPKAN redaksi yang diusulkan.**

## §4. Putusan-dalam-putusan (bagian dari persetujuan batch)

Dua butir. Menyetujui batch berarti menyetujui keduanya; menolak satu menggugurkan/mendemosi butirnya (lihat §8 untuk varian angka).

### 4.1 §9A 223 (QS 4) — penerjemah Vol. 2 belum terverifikasi
Berkas Vol. 2 tanpa halaman judul; diduga Saleem — DRAF (konsisten dengan catatan dossier pasangan). **Bila pengguna menerima dugaan Saleem: `nisaIslahi` masuk TERVALIDASI (atribusi). Bila menahan: masuk sebagai DRAF** (bukan gugur — rentangnya tetap Islahi, hanya saksinya yang ditahan). Varian angka: hero tetap 202, hijau 136, DRAF 64.

### 4.2 §9A 224 (QS 55) — cakupan metode hanya QS 55
Persetujuan butir ini **hanya** mengesahkan tiga bagian tafsir QS 55 sebagai sumber model sekuensial. Ini **bukan** otorisasi umum untuk 22 surah terblokir lain (QS 12, QS 101, dan 21 lainnya) — masing-masing tetap butuh putusan tersendiri bila diajukan. Bila ditolak, QS 55 tetap dengan model `rahman` dan tanpa model Islahi.

## §5. Terblokir (tanpa usulan)

### 5.1 QS 1 al-Fatihah — Vol. 1 parsial (Tim C §2)
Tidak ada berkas Vol. 1 lain (Saleem) di archive.org; amin-ahsan-islahi.org tidak mendaftar Vol. 1/2 Inggris sama sekali. Temuan baru: Scribd "Tadabbur 001 Surah Al Fatiha" (Kayani) ADA, tetapi paywall (di luar disiplin gratis); cuplikannya menunjukkan struktur esai + tafsir ayat tanpa label "Verses (x-y)" yang tampak. Rute: Vol. 1 Saleem lengkap atau salinan Kayani yang dapat dibaca penuh — keduanya belum diperoleh.

### 5.2 QS 3 Ali 'Imran — Analysis prosa tanpa nomor (Tim C §1)
Vol. 2 hlm. 1–203 tanpa lapis teks, dibaca visual (render 120 dpi): "Analysis of Meanings" (PDF hlm. 7, cetak 13) hanya membagi surah ke "two large sections" tanpa rentang ayat, dan menyatakan penjelasan urutan antar-ayat dilakukan "at the respective instances" dalam tafsir. Tafsir dimulai hlm. 9 ("Section I: Verses (1-6)"). Tidak ada usulan model; tidak ada penurunan dari judul tafsir (sesuai larangan brief). Temuan sampingan: lapis teks Vol. 2 rusak — hlm. 1–203 (seluruh QS 3) tanpa teks; teks baru mulai hlm. 204.

### 5.3 QS 9 at-Tawbah — tidak ada di Vol. 3; RUTE TERBUKA (Tim C §3)
Vol. 3 lokal berakhir di QS 8 (hlm. 401). Berkas per-surah **DITEMUKAN** di amin-ahsan-islahi.org ("Tadabbur e Quran Vol.3 [Surah Tawbah (09)]", `.../pdfs/tadabbur-e-quran-vol-3-surah-tawbah-09.pdf`), tetapi **fetch teks gagal (bodi kosong, HTTP 200) dan tidak diulang** sesuai arahan. Tindak lanjut: unduh via live browser pada gelombang berikut.

### 5.4 QS 12 Yusuf — Analysis prosa tanpa nomor; rute Urdu DICATAT, bukan dibaca (Tim C §4)
Rekhta memuat Urdu Tadabbur Vol. 001–008 (1982–1983; batas 5 halaman gratis, lalu registrasi); ghamidi.tv punya Urdu Vol. 4 teks penuh (`ghamidi.tv/books/tadabbur-e-quran-vol-4-132`, Faran Foundation 2016, 769 hlm.); equranlibrary.com dan islamone.app memuat tafsir Urdu ayat-demi-ayat dengan pendahuluan surah. "Rahnuma" tidak ditemukan sama sekali. Kayani hanya menerjemahkan Vol. 1 (QS 1–2) — tidak ada Kayani QS 12. Pemetaan Urdu Vol. 4 = QS 10–19 masih DRAF (diduga sama dengan pembagian Inggris); apakah pendahuluan Urdu QS 12 bernomor atau juga prosa **belum diverifikasi** — pekerjaan gelombang berikut.

### 5.5 QS 29 al-'Ankabut — tidak ada di set 9 jilid; 5 rute gagal (Tim C §5)
Vol. 5 lokal berakhir di QS 28 (hlm. 580). Rute yang dicoba: (a) archive.org `tadabbur_eng` / (a2) `42SurahShura` per-surah djvu — tidak ada berkas QS 29 yang terindeks; (b) **docvault.tadabbur-i-quran.org tidak ter-resolve** (browser.open gagal; pencarian web nol hasil); (c) Al-Mawrid/Monthly Renaissance — tidak ditemukan salinan Vol. 5 gratis; (d) amin-ahsan-islahi.org punya "Vol.5 (English)" tetapi PDF-nya gagal dibaca (timeout); (e) pencarian umum — nol hasil Islahi. Ketiga fetch gagal (Tawbah bodi kosong, Vol. 5 timeout, docvault tidak ter-resolve) dicatat sebagai rute/gagal-baca, bukan bukti tidak ada.

### 5.6 23 surah terblokir — tidak berubah
Tidak diverifikasi ulang ronde ini; verifikasi 0-temuan Gelombang 9 (§5.6 sintesis Gelombang 9) tetap berlaku. Pengecualian: QS 55 keluar dari daftar terblokir bila §9A 224 disetujui (cakupan hanya QS 55).

## §6. Catatan lain (bukan usulan)

- **Observasi pasangan 55–56 (Tim B §3 — BUTUH putusan tersendiri, L1 TIDAK berubah):** intro Section III QS 55 (Vol. 8, PDF hlm. 126) menyatakan al-Wāqi'ah *"forms a pair with the current sūrah"* — saksi **badan-teks untuk pasangan 55–56**, yang tidak tercatat di dossier pasangan mana pun dan berkonflik potensial dengan L1 (55 = LINK, 56 = G, 57 = P dengan 56; pasangan 56–57 dari sisi QS 57 sudah diverifikasi ulang di hlm. 167). Dua pembacaan: pemakaian longgar "pair" vs saksi badan-teks à la QS 16→17 (dossier §3.3.3). Dilaporkan sebagai observasi terpisah; L1 **tidak berubah** sampai ada putusan tersendiri. Temuan ini tidak memengaruhi penilaian metode QS 55 (§9A 224).
- **Erratum sitasi QS 88 (lanjutan §9A 222):** "(97:8)" seharusnya **87:9** — sudah dicatat Gelombang 9; tidak ada tindak lanjut ronde ini.
- **Temuan untuk main chat (BUKAN butir §9A geometri — diteruskan ke parent):** (a) dossier QS 5 §3.5 ID (5:1–45) adalah R33 (Quran.com resource 33, redaksi 2002) — **0/45 cocok** vs PDF 2019 (rasio kata 0,48–0,91); §3.5 tetap DRAF sebagaimana labelnya; PDF 2019 (§3 Tim A) kini menjadi saksi cetak yang benar untuk 5:1–45 dan seluruh QS 5. (b) Dossier QS 2 ID adalah bacaan Bimas (atribusi 2019 DRAF), bukan saksi cetak — 251/286 cocok vs PDF; perbedaan dominan sistematis ejaan "MahaX" cetak vs "Maha X" Bimas (24 ayat) + 9 perbedaan kata/tanda-baca riil (2:28, 2:29, 2:75, 2:91, 2:92, 2:102, 2:149, 2:184, 2:196, 2:220, 2:235 — dua ayat masuk dua kelas) + 2 artefak dossier (2:282, 2:285). (c) Dossier QS 2/5 EN memakai resource-20 (revisi Saheeh lebih baru) — lihat §9A 229. (d) Bimas tetap tidak dapat dibaca (API 403, 34 byte, md5 `733f2b11…` — identik di semua rentang; gagal ke-84); lubang 406 ayat (3:16–200 + 4:1–176 + 5:1–45).
- **Dibiarkan apa adanya (cetakan):** 19:9 'berfirman,”Demikianlah.”' (tanda '"' dipakai sebagai pembuka; spasi hilang sebelum '"', ambigu — tidak diperbaiki, Tim A §3.3). Normalisasi yang dicatat: spasi ganda 2:196 "hadyu  yang" diratakan ke spasi tunggal (D-P23); "berbuatbaiklah" 2:195 dipertahankan satu kata sesuai cetakan (D-P22).
- **Tidak disentuh ronde ini (sesuai brief):** QS 3, 4 model utama (bukan Islahi); QS 5, 15, 18, 19, 23, 28, 29, 32, 33, 34, 43–49, 51, 57, 58–67, 69, 73–76, 77–86, 89–92, 96, 98 (sudah punya model Islahi atau model utama TERVALIDASI); perbaikan tombol UI Islahi (§9A 142); ILL (QS 78–80 masih menunggu putusan; pengiriman butir 12/13 menunggu persetujuan tersendiri); portal geometryqu; Wayback Baalbaki (ditutup definitif — tidak dicek ulang).

## §7. Verifikasi koordinator (independen dari tim)

1. **Nomor §9A:** `§9A 223` muncul 0× di `standar-korpus.md`; nomor terakhir 222; baseline hero 200 / hijau 135 / DRAF 63 (standar baris 803, "Hasil akhir gelombang 9").
2. **Berkas payload: 57/57 ada** (`hidden_files/payload-w10-trans-*.txt`); laporan ke-6 tim ada; berkas acuan ada dengan SHA cocok (`84ba3ca6…`, `a580c35a…`); JSON koreksi Gelombang 7 (`koreksi-w10-trans-gel7.json`: metadata + 124 records) dan Gelombang 9 (`w10-F-corrections.json`: maarijIslahi 8 + alaIslahi 10) ada — JSON Tim F disalin koordinator dari /tmp ke hidden_files agar durable.
3. **Verifikasi payload independen (skrip koordinator `/tmp/w10-verify-coord.js`, hasil `/tmp/w10-verify-coord.json`):** 57 berkas diparse; tiap blok dibandingkan dengan blok live (identik kecuali `trans` + `modelNote` — **0 selisih di luar itu**); tiap segmen `trans.id`/`trans.en` dibandingkan dengan gabungan ayat acuan (dengan 2 normalisasi artefak yang diizinkan) — **894 string diperiksa, 892 cocok persis; 2 selisih hanya muminunIslahi S1 (23:1–11, ID 677 vs 729 karakter, EN 513 vs 572)** — segmen yang memang sengaja tidak diganti Tim E dan tercatat di daftar koreksi. `trans.ar` kosong di semua segmen; kalimat `modelNote` baru mengandung "verbatim" 1× per locale di semua model; total 447 segmen / 4.206 ayat tercakup (446 segmen baru / 4.195 ayat baru + S1).
4. **Ubin model baru — dihitung ulang koordinator:** `nisaIslahi` 31 segmen / 176 ayat kontigu 1–176 ✓; `rahmanIslahi` 3 segmen / 78 ayat kontigu 1–78 ✓.
5. **Koreksi aritmetik terhadap brief koordinator (dicatat jujur):** total segmen Gelombang 7 adalah **100, bukan 104** — deret per-model di brief sendiri berjumlah 100, dan live + inventaris + payload ketiganya 100 (temuan Tim D). Total segmen 33 model Gelombang 9 adalah **301, bukan 310** — 310 adalah total ke-35 model Gelombang 9 (301 + maarijIslahi 4 + alaIslahi 5 = 310; 3.176 + 44 + 19 = 3.239 ayat — cocok persis dengan §0 Gelombang 9; temuan Tim F). Tidak ada segmen yang hilang di kedua kasus.
6. **PTIQ:** cek tunggal ronde ini (Tim C, 2026-12-02 15:13 PST, read-only) — masih 0 balasan (lihat §0). Tidak ada email yang dikirim.
7. **Yang tidak diverifikasi ulang oleh koordinator:** pembacaan primer tiap tim (Analysis QS 4, bagian QS 55, rute-rute terblokir) — bersandar pada laporan tim + spot check ubin §7.4; isi tiap string payload diverifikasi programatik (§7.3), bukan dibaca satu per satu; status terjemahan tiap model terhadap live diverifikasi programatik (§7.3), bukan dari klaim tim semata.

## §8. Dampak angka

| Skenario | Hero | Hijau (validated + validatedAttr) | DRAF | SEBAGIAN |
|---|---|---|---|---|
| Baseline (Gelombang 9) | 200 | 135 (50 + 85) | 63 | 2 |
| **Ke-8 butir disetujui apa adanya** | **202** | **137 (50 + 87)** | 63 | 2 |
| §9A 223 ditahan sebagai DRAF (penerjemah Vol. 2) | 202 | 136 (50 + 86) | 64 | 2 |
| §9A 224 ditolak (QS 55 tanpa model Islahi) | 201 | 136 (50 + 86) | 63 | 2 |
| §9A 223 DRAF + §9A 224 ditolak | 201 | 135 (50 + 85) | 64 | 2 |
| §9A 228 ditolak (string live tetap apa adanya) | 202 | 137 (50 + 87) | 63 | 2 |
| Hanya butir terjemahan (225–228) disetujui | 200 | 135 (50 + 85) | 63 | 2 |

RING_FOR_SURAH tidak berubah dalam semua skenario (76 kunci). Model Islahi tanpa tombol UI: 81 → 83 bila §9A 223–224 disetujui (caveat §9A 142, perbaikan terpisah). Terjemahan terisi: 57 model / 446 segmen / 4.195 ayat; terjemahan dikoreksi: 21 model / 170 pasangan.

## §9. Batasan dan yang tidak dilakukan

- Proposal-only: tidak ada edit prototipe, tanpa push GitHub, tanpa email, tanpa Agent37, tanpa penambahan daftar ILL, tanpa live browser, tanpa unduhan baru di luar PDF resmi Pustaka Lajnah (3 vol.) dan berkas Tanzil `en.sahih` (keduanya gratis/legal; SHA tercatat).
- Tidak membaca naskah Urdu asli Islahi; yang dibaca adalah terjemahan Inggris (Saleem untuk sebagian besar; Kayani untuk Vol. 1 QS 2; Vol. 2 diduga Saleem — DRAF). Label TERVALIDASI (atribusi) di sini adalah atribusi dari edisi Inggris tersebut, bukan dari Urdu.
- Tidak dipakai: AlQuranCloud/quran-uthmani; tidak ada salinan tatweel dari Quran.com; Arab (bila dikutip) hanya dari Tanzil.
- Keterbatasan yang dicatat jujur: (a) referensi ID adalah hasil parse PDF (R1–R7) — parser diverifikasi (114/114 surah, 6.236/6.236 ayat, uji edisi lolos, cross-check QS 2/5), tetapi tetap turunan digital dari cetak, bukan cetak itu sendiri; pemeriksaan visual akhir tetap di tangan pengguna; (b) referensi EN adalah Tanzil `en.sahih` (Last Update April 24, 2011) — revisi Saheeh yang lebih baru (resource-20) diketahui berbeda di 84 ayat QS 2 + 17 ayat QS 5:1–45 dan tidak diadopsi (§9A 229); (c) pembacaan primer QS 4 bersandar pada Tim C saja (Vol. 2, satu pembaca); pembacaan visual QS 3 bersandar pada Tim C saja (render 120 dpi, tanpa lapis teks); (d) rute-rute terblokir yang gagal di-fetch (Tawbah bodi kosong, Vol. 5 timeout, docvault tidak ter-resolve) dicatat sebagai gagal-baca, bukan bukti tidak ada; (e) skrip kerja Tim F di /tmp bersifat ephemeral — sumber primernya tetap PDF lokal + berkas acuan durable, sehingga seluruh pekerjaan dapat diulang persis; skrip verifikasi koordinator di `/tmp/w10-verify-coord.js` (+ JSON hasil) juga ephemeral — hasil intinya tercatat di §7.3 ini.

## §10. Yang dibutuhkan dari pengguna

1. **Setujui / tolak batch 8 usulan (§9A 223–230)** — satu persetujuan batch, atau sebagian dengan pengecualian yang disebutkan (§8).
2. **Putusan-dalam-putusan (§4):** (a) terima dugaan Saleem untuk §9A 223, atau demosi `nisaIslahi` ke DRAF; (b) cakupan §9A 224 hanya QS 55 — bukan otorisasi umum.
3. **Observasi pasangan 55–56 (§6):** saksi badan-teks Vol. 8 hlm. 126 — butuh putusan tersendiri; L1 tidak berubah ronde ini.
4. **PTIQ (bila masih belum dibalas s.d. 2026-12-04):** tindak lanjut ringan (kunjungan / WhatsApp pustakawan) — butuh putusan pengguna.
5. **Bukan bagian batch ini (jangan dicampur):** perbaikan tombol UI Islahi (§9A 142, tawaran widget 2026-12-02 09:49 PST masih belum dijawab); pengiriman ILL butir 12/13; putusan ILL QS 78–80 gabungan; unduh Tawbah via live browser (gelombang berikut); verifikasi pendahuluan Urdu QS 12 (gelombang berikut).

**Gelombang 11 (antrian, setelah Gelombang 9–10):** unduh Tawbah (QS 9) via live browser + baca Analysis-nya; verifikasi pendahuluan Urdu QS 12 (ghamidi.tv Vol. 4 / Rekhta); Vol. 1 Saleem (QS 1–2) bila diperoleh; QS 3 bila ditemukan pembagian bernomor; observasi pasangan 55–56; sisa Gelombang 10 bila ada yang ditolak/ditahan.
