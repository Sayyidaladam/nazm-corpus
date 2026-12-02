# Validasi Otomatis Gelombang 4 — Tim 3: Sitasi QS 96 (Cuypers, Gorgias 2012)

**Tanggal riset:** 2026-12-02 (waktu setempat PST) | **Sifat:** proposal-only — TIDAK ADA berkas yang diedit, TIDAK ADA status diubah, TANPA push GitHub, TANPA email, TANPA Agent37.
**Ruang lingkup:** `~/workspace/goals/qur-an-corpus-lab` (seluruh workspace goal, grep menyeluruh).

## 0. Sitasi yang benar (patokan)

Bab Cuypers QS 96 = **hlm. 343–370**; analisis QS 96 hlm. **348–362**; §3 hlm. 363–365; kesimpulan hlm. 366–369.
Judul bab: «L'analyse rhétorique face à la critique historique de J. Wansbrough et de G. Lüling. L'exemple de la sourate 96», dalam C. A. Segovia & B. Lourié (eds.), *The Coming of the Comforter* (Gorgias, 2012).
Dasar: dibaca penuh 2026-12-02 via ResearchGate, 2.128/2.128 baris (standar-korpus.md §9A 71; `hidden_files/validasi-lanjutan-tim-B-sumber.md` §6).
Tiga nilai yang salah dan harus hilang dari teks yang menegaskan sitasi:

| Nilai salah | Asal / sifat kesalahan |
|---|---|
| 343–367 | Bab dipersempit ke hlm. 367 — salah; akhir bab hlm. 370. Ini nilai yang dipakai dossier sebelum koreksi, dan yang sudah dikoreksi di prototipe live lewat §9A 81. |
| 348–370 | Rentang yang dimulai dari analisis (hlm. 348), bukan awal bab (hlm. 343) — salah sebagai sitasi bab (§9A 71: "sitasi '348–370' adalah rentang analisis, bukan bab"). Nilai ini berasal dari bibliografi almuslih yang menulis "pp. 348-370". |
| 371–398 | Sitasi IDEO — SALAH, jangan dipakai (§9A 71). Tidak ada bab Cuypers QS 96 pada hlm. itu. |

**Catatan metode pencarian:** pola regex awal `343[–-]367` menghasilkan NOL temuan palsu (rentang karakter `[–-]` dari en-dash ke hyphen tidak valid); seluruh pencarian diulang dengan `grep -F` per varian literal: `343–367`, `343-367`, `371–398`, `371-398`, `348–370`, `348-370`, `343–370`, plus sapuan `367` dan `398` mandiri dan sapuan `Gorgias` di semua berkas. Hasil di bawah ini berasal dari sapuan `grep -F` tersebut.

## 1. Berkas-berkas QS 96 yang diperiksa

Tidak ada berkas bernama `dossier-geometri-qs96-*.md` di workspace. Dossier QS 96 yang ada:

1. `hidden_files/validasi-menyeluruh-riset-qs96.md` — dossier QS 96 (Fase 2a, inventaris C §19). **Ditemukan sitasi salah.**
2. `hidden_files/validasi-menyeluruh-riset-qs74-qs96-muminun-qs69.md` — berkas pendamping (§2c QS 96 + ringkasan). **Ditemukan sitasi salah.**

Berkas lain yang menyebut Gorgias / QS 96 dan ikut diperiksa (sapuan `Gorgias` + sapuan nomor halaman):

3. `hidden_files/tokoh-cuypers.md` — tabel referensi karya Cuypers. **Ditemukan sitasi salah (371–398).**
4. `hidden_files/validasi-menyeluruh-inventaris-C.md` (§19 QS 96) — TIDAK ada sitasi halaman Gorgias; hanya klaim atribusi "StRBS 20" (lihat §4, butir terkait).
5. `hidden_files/validasi-geometri-menyeluruh-2026-12-01.md` — ada 348–370 (jejak ronde lalu; lihat §3 B3).
6. `hidden_files/penerapan-p01-p26-pencatatan.md` — ada 348–370 (jejak penerapan P-01–P-26; lihat §3 B3).
7. `hidden_files/penerapan-p02-p16-p26-payload.md` — ada 343–367 (payload P-02 yang sudah diterapkan; lihat §3 B3).
8. `hidden_files/payload-prototipe-alaqCuypers-2026-12-01.md` — 343–367 hanya sebagai jangkar "lama" §9A 81; teks "Baru" sudah 343–370 (lihat §3 B1).
9. `hidden_files/penerapan-79-84-2026-12-01.md` — 343–367 hanya dikutip sebagai nilai lama yang salah (lihat §3 B1); baris 75 hanya menyebut koreksi dossier sebagai tugas terbuka.
10. `hidden_files/validasi-lanjutan-2026-12-01.md` — "348–370" dan "371–398" hanya dikutip sebagai kesalahan yang ditandai (§9A 71); teks lain sudah 343–370 (lihat §3 B1).
11. `hidden_files/validasi-lanjutan-tim-B-sumber.md` — "348–370" dan "371–398" hanya dikutip sebagai kesalahan; teks lain sudah 343–370 (lihat §3 B1).
12. `hidden_files/standar-korpus.md` — §9A 38/40 (348–370, jejak historis), §9A 71 (mengutip kedua kesalahan), §9A 81 (mengutip "343–367" sebagai nilai lama); teks keputusan sudah 343–370 (lihat §3 B1/B3).
13. `hidden_files/validasi-otomatis-gelombang1-inventaris.md` — sudah 343–370 (baris 117, 240); "370–385" baris 156 adalah sumber lain (lihat §3 B4).
14. `hidden_files/validasi-otomatis-gelombang1-kelompok-B.md`, `hidden_files/validasi-otomatis-gelombang1-2026-12-01.md`, `hidden_files/validasi-otomatis-gelombang2-2026-12-01.md`, `hidden_files/validasi-otomatis-gelombang3-2026-12-01.md`, `hidden_files/penerapan-117-127-2026-12-01.md`, `hidden_files/penerapan-128-131-2026-12-01.md` — hanya menyebut koreksi dossier sebagai tugas terbuka, sudah dengan nilai benar 343–370; tidak ada sitasi salah.
15. `hidden_files/dossier-geometri-tokoh-munasabah.md` — menyebut "Gorgias 2012" tanpa nomor halaman; tidak ada yang diperbaiki.
16. `hidden_files/dossier-qs57-hadid.md`, `hidden_files/akses-gratis-alternatif.md`, `hidden_files/daftar-ill-ptiq.md` — "Gorgias" di sini merujuk buku/konteks lain (QS 57, Lockwood, dll.); tidak ada sitasi bab QS 96 yang salah. Satu pengecualian dicatat di §3 B4 (daftar-ill-ptiq.md baris 118, hlm. 160–70 — benar, jangan disentuh).
17. `hidden_files/tokoh-zarkasyi-suyuti.md` — "hlm. 343–370 edisi Qatar" merujuk karya Suyuti, bukan bab Gorgias (lihat §3 B4).

**Nihil di luar Markdown:** tidak satu pun berkas `.html` / `.js` / `.json` di workspace goal yang mengandung `343–367`, `371–398`, atau `348–370`. Prototipe live sudah dikoreksi lewat §9A 81 (bukti: teks "Baru" di `payload-prototipe-alaqCuypers-2026-12-01.md` baris 69/81/93 dan standar-korpus.md §9A 81).

## 2. Daftar lengkap kemunculan sitasi salah — KELOMPOK A (diusulkan diperbaiki ke 343–370)

Total: **9 baris, 11 penggantian string** (baris 269 dossier memuat 3 bahasa dalam satu baris). Semua di bawah ini menegaskan rentang halaman yang salah sebagai sitasi bab Gorgias 2012 QS 96.

### A1. `hidden_files/validasi-menyeluruh-riset-qs96.md` (dossier QS 96 — target utama)

**A1-1 — baris 23 (§0, koreksi inventaris):**
- Lama: `yang sebenarnya adalah bab Gorgias 2012 (hlm. 343–367; analisis hlm. 348–362), yang`
- Baru: `yang sebenarnya adalah bab Gorgias 2012 (hlm. 343–370; analisis hlm. 348–362), yang`

**A1-2 — baris 77 (§1, sitasi Zellentin atas primer Cuypers):**
- Lama: `Gorgias, 2012), hlm. 343–367 (analisis hlm. 348–362); juga *The Composition of the Qur'an*,`
- Baru: `Gorgias, 2012), hlm. 343–370 (analisis hlm. 348–362); juga *The Composition of the Qur'an*,`

**A1-3 — baris 150 (§3, sitasi bab + klaim konfirmasi almuslih):**
- Lama: `*The Coming of the Comforter*, Gorgias Press, 2012, hlm. 348–370. Bibliografi almuslih ("Studies by Qur'anic sūra", bagian 96) mengonfirmasi sitasi ini:`
- Baru: `*The Coming of the Comforter*, Gorgias Press, 2012, hlm. 343–370. Bibliografi almuslih ("Studies by Qur'anic sūra", bagian 96) mengonfirmasi bab ini — dengan paginasi terpotong 348–370 (awal bab hlm. 343–347 tidak tercakup; dikoreksi per bacaan penuh primer 2026-12-02):`
- Alasan redaksi: almuslih memang menulis 348–370 (lihat kutipan verbatim baris 154 di §3 B2), sehingga klaim "mengonfirmasi sitasi ini" tidak lagi akurat bila paginasi diganti tanpa kualifikasi. Penggantian di atas menjaga kejujuran terhadap sumber almuslih.

**A1-4 — baris 269 (§7, blok JS usulan B `alaqCuypers`, field `source` — tiga bahasa dalam satu baris):**
- Lama (ID): `dalam C. A. Segovia & B. Lourié (eds.), The Coming of the Comforter (Gorgias, 2012), hlm. 343–367 (analisis hlm. 348–362)`
- Baru (ID): `dalam C. A. Segovia & B. Lourié (eds.), The Coming of the Comforter (Gorgias, 2012), hlm. 343–370 (analisis hlm. 348–362)`
- Lama (EN): `in C. A. Segovia & B. Lourié (eds.), The Coming of the Comforter (Gorgias, 2012), pp. 343–367 (analysis pp. 348–362)`
- Baru (EN): `in C. A. Segovia & B. Lourié (eds.), The Coming of the Comforter (Gorgias, 2012), pp. 343–370 (analysis pp. 348–362)`
- Lama (AR): `في C. A. Segovia وB. Lourié (محرران)، ‏The Coming of the Comforter ‏(Gorgias، 2012)، ص 343–367 (التحليل ص 348–362)`
- Baru (AR): `في C. A. Segovia وB. Lourié (محرران)، ‏The Coming of the Comforter ‏(Gorgias، 2012)، ص 343–370 (التحليل ص 348–362)`
- Catatan: blok ini adalah teks usulan DRAF yang salinannya sudah masuk prototipe live dan sudah dikoreksi di live lewat §9A 81 (dengan redaksi "PRIMER DIBACA PENUH" yang diperbarui). Koreksi dossier di sini menyelaraskan dossier dengan live. Frasa "PRIMER TIDAK DIBACA LANGSUNG putaran ini" di blok yang sama TIDAK termasuk dalam usulan ini — lihat §4 butir terkait.

**A1-5 — baris 299 (§8, tabel verifikasi, baris StRBS 20):**
- Lama: `| StRBS 20 | **Tidak ditemukan** — koreksi: StRBS 27b = makalah teori umum; sumber Cuypers QS 96 yang benar = bab Gorgias 2012, hlm. 348–370 (dikonfirmasi bibliografi almuslih) |`
- Baru: `| StRBS 20 | **Tidak ditemukan** — koreksi: StRBS 27b = makalah teori umum; sumber Cuypers QS 96 yang benar = bab Gorgias 2012, hlm. 343–370 (bab dikonfirmasi bibliografi almuslih, yang menulis paginasi terpotong 348–370; dikoreksi per bacaan penuh primer 2026-12-02) |`
- Alasan redaksi: sama seperti A1-3 — parenthetical "(dikonfirmasi bibliografi almuslih)" harus dikualifikasi karena almuslih menulis 348–370.

### A2. `hidden_files/validasi-menyeluruh-riset-qs74-qs96-muminun-qs69.md` (berkas pendamping dossier QS 96)

**A2-1 — baris 90 (§2c, koreksi StRBS 20):**
- Lama: `the Comforter*, hlm. 343–367 (analisis hlm. 348–362); juga *The Composition of the Qur'an*,`
- Baru: `the Comforter*, hlm. 343–370 (analisis hlm. 348–362); juga *The Composition of the Qur'an*,`

**A2-2 — baris 245 (pertanyaan terbuka 3, koreksi inventaris C §19):**
- Lama: `(sumber benar: bab Gorgias 2012, hlm. 348–370).`
- Baru: `(sumber benar: bab Gorgias 2012, hlm. 343–370).`

### A3. `hidden_files/tokoh-cuypers.md` (tabel referensi karya Cuypers — dokumen referensi hidup)

**A3-1 — baris 20 (tabel, butir 9, QS 96):**
- Lama: `"L'analyse rhétorique face à la critique historique… L'exemple de la sourate 96", Gorgias 2012, hlm. 371–398; dan "Une lecture de la sourate 96", Albin Michel 2011, hlm. 139–157`
- Baru: `"L'analyse rhétorique face à la critique historique… L'exemple de la sourate 96", Gorgias 2012, hlm. 343–370; dan "Une lecture de la sourate 96", Albin Michel 2011, hlm. 139–157`
- Bagian Albin Michel 2011 hlm. 139–157 TIDAK disentuh (publikasi berbeda, sitasi terpisah).

**A3-2 — baris 113 (§7.4 QS 96 al-ʿAlaq):**
- Lama: `"L'analyse rhétorique face à la critique historique de J. Wansbrough et de G. Lüling. L'exemple de la sourate 96", dalam *The Coming of the Comforter* (Gorgias, 2012), hlm. 371–398; versi pendek "Une lecture de la sourate 96" dalam *La lecture insistante. Autour de Jean Bollack* (Albin Michel, 2011), hlm. 139–157.`
- Baru: `"L'analyse rhétorique face à la critique historique de J. Wansbrough et de G. Lüling. L'exemple de la sourate 96", dalam *The Coming of the Comforter* (Gorgias, 2012), hlm. 343–370; versi pendek "Une lecture de la sourate 96" dalam *La lecture insistante. Autour de Jean Bollack* (Albin Michel, 2011), hlm. 139–157.`
- Bagian Albin Michel 2011 hlm. 139–157 TIDAK disentuh (alasan sama seperti A3-1).

## 3. Kemunculan yang sengaja TIDAK disentuh + alasannya

### B1. Kutipan nilai lama sebagai bukti penggantian / pencatatan koreksi (mengubahnya menghapus jejak apa yang salah)

- `hidden_files/payload-prototipe-alaqCuypers-2026-12-01.md` baris 64, 76, 88 — jangkar "Anchor (lama, unik 1x)" operasi §9A 81 (teks live sebelum koreksi). Teks "Baru" di baris 69/81/93 sudah 343–370.
- `hidden_files/standar-korpus.md` baris 499 (§9A 81) — mengutip `"343–367" di live sebelumnya salah` sebagai catatan koreksi yang diterapkan.
- `hidden_files/penerapan-79-84-2026-12-01.md` baris 36 — mengutip `"343–367" di live sebelumnya salah` (pencatatan penerapan §9A 79–84).
- `hidden_files/standar-korpus.md` baris 469 (§9A 71) — mengutip `sitasi "348–370" adalah rentang analisis, bukan bab; sitasi IDEO "371–398" salah` sebagai temuan Tim B.
- `hidden_files/validasi-lanjutan-2026-12-01.md` baris 59 — kalimat yang sama dengan §9A 71 (temuan Tim B).
- `hidden_files/validasi-lanjutan-tim-B-sumber.md` baris 147–148 — `sitasi "hlm. 348–370" (almuslih) adalah rentang bagian analisis, bukan seluruh bab; sitasi IDEO "hlm. 371–398" tampak SALAH` (temuan Tim B; kalimat sekitarnya sudah menyatakan bab = 343–370).

### B2. Kutipan verbatim bibliografi eksternal (mengubahnya memalsukan kutipan)

- `hidden_files/validasi-menyeluruh-riset-qs96.md` baris 154 (§3) — kutipan verbatim entri almuslih: `"Cuypers, M: *L'analyse rhétorique de la sourate 96* in Carlos A. Segovia and Basil Lourié (eds): *The Coming of the Comforter* … Gorgias Press, 2012, pp. 348-370."` (perhatikan: hyphen ASCII, bukan en-dash). Ini adalah apa yang ditulis almuslih; koreksinya dibawa oleh prosa sekitarnya (A1-3 dan A1-5 di atas), bukan dengan mengubah isi kutipan.

### B3. Jejak audit ronde lalu — berkas penerapan / laporan ronde yang sudah diterapkan (membekukan catatan; nilai benar sudah tercatat di §9A 71/81 dan live)

Berkas-berkas ini merekam apa yang diterapkan/dicatat pada saatnya, dengan nilai yang saat itu diyakini benar. Mengubahnya sesudah fakta akan memalsukan jejak audit; preseden lab: §9A 81 mengoreksi live + mencatat koreksi sebagai butir baru, tanpa menulis ulang payload/laporan ronde sebelumnya.

- `hidden_files/penerapan-p02-p16-p26-payload.md` baris 42 (`Sumber benar = bab Gorgias 2012 hlm. 343–367`) dan baris 88 (blok JS `alaqCuypers` yang dimasukkan ke prototipe pada P-02). Live sudah dikoreksi lewat §9A 81; berkas ini adalah bukti apa yang dimasukkan pada 2026-12-01.
- `hidden_files/validasi-geometri-menyeluruh-2026-12-01.md` baris 81 (§7: `sumber sebenarnya adalah bab Gorgias 2012 hlm. 348–370, belum dibaca langsung`) dan baris 142 (§8: `sumber Cuypers yang benar (bab Gorgias 2012, hlm. 348–370) belum dibaca langsung`).
- `hidden_files/penerapan-p01-p26-pencatatan.md` baris 15 (catatan penerapan P-02: `sumber sebenarnya bab Gorgias 2012 hlm. 348–370, belum dibaca langsung`) dan baris 119 (ringkasan lanjutan P-01–P-26 dengan nilai yang sama).
- `hidden_files/standar-korpus.md` baris 413 (butir 38, catatan gelombang 1: `hlm. 348–370`) dan baris 417 (butir 40/P-02: `hlm. 348–370`) — entri §9A historis; §9A 71/81 sudah menjadi koreksi yang berlaku atasnya. Entri §9A tidak ditulis ulang; koreksi dicatat sebagai butir baru (inilah §9A 133 yang diusulkan).

### B4. Bukan sitasi bab Gorgias 2012 QS 96 (merujuk hal lain)

- `hidden_files/tokoh-zarkasyi-suyuti.md` baris 237 — `hlm. 343–370 edisi Qatar` merujuk karya Suyuti (edisi Qatar), bukan bab Gorgias; kebetulan angka sama.
- `hidden_files/validasi-otomatis-gelombang1-inventaris.md` baris 156 — `370–385` adalah Zubaidi, Fattah & Asnawi 2023, *Al-Burhan* 23(2) (QS 68); sumber berbeda.
- `hidden_files/daftar-ill-ptiq.md` baris 118 — `catatan kaki 43 (hlm. 160–70)` adalah sitasi Cuypers Gorgias 2012 atas artikel MIDEO 25–26 (konteks QS 112); halaman berbeda, benar apa adanya.
- `hidden_files/daftar-ill-ptiq.md` baris 31 — `370 hlm.` adalah jumlah halaman ebook (bukan rentang sitasi).
- Sapuan mandiri `367` / `398`: semua temuan lain adalah nomor dokumen Scribd, hash SHA-256, atau nomor halaman Tafsir Al-Mishbah — bukan sitasi bab ini.
- Varian hyphen ASCII `343-367` dan `371-398`: NOL kemunculan di seluruh workspace. Varian `348-370` (hyphen ASCII): hanya baris 154 dossier (kutipan almuslih, B2 di atas).

## 4. Usulan putusan §9A 133 (teks lengkap)

> **133. Koreksi sitasi dossier QS 96 ke hlm. 343–370 — DIAJUKAN (Gelombang 4, Tim 3, 2026-12-02).**
> Bab Cuypers QS 96, «L'analyse rhétorique face à la critique historique de J. Wansbrough et de G. Lüling. L'exemple de la sourate 96», dalam *The Coming of the Comforter* (Gorgias, 2012), dibaca penuh via ResearchGate (2.128/2.128 baris, 2026-12-02): bab = **hlm. 343–370** (analisis QS 96 hlm. 348–362; §3 hlm. 363–365; kesimpulan hlm. 366–369). Koreksi ini menyelaraskan dossier dengan prototipe live yang sudah dikoreksi lewat §9A 81. TIDAK ADA perubahan status, segmen, pivotIndex, Arab, atau RING_FOR_SURAH; skema `alaqCuypers` tetap DRAF dan atribusi tetap TERVALIDASI (§9A 81).
>
> **Penggantian yang diusulkan (9 baris, 11 string):**
>
> 1. `hidden_files/validasi-menyeluruh-riset-qs96.md` baris 23: `(hlm. 343–367; analisis hlm. 348–362)` → `(hlm. 343–370; analisis hlm. 348–362)`.
> 2. `hidden_files/validasi-menyeluruh-riset-qs96.md` baris 77: `hlm. 343–367 (analisis hlm. 348–362)` → `hlm. 343–370 (analisis hlm. 348–362)`.
> 3. `hidden_files/validasi-menyeluruh-riset-qs96.md` baris 150: `hlm. 348–370. Bibliografi almuslih ("Studies by Qur'anic sūra", bagian 96) mengonfirmasi sitasi ini:` → `hlm. 343–370. Bibliografi almuslih ("Studies by Qur'anic sūra", bagian 96) mengonfirmasi bab ini — dengan paginasi terpotong 348–370 (awal bab hlm. 343–347 tidak tercakup; dikoreksi per bacaan penuh primer 2026-12-02):`
> 4. `hidden_files/validasi-menyeluruh-riset-qs96.md` baris 269 (field `source`, tiga bahasa): ID `hlm. 343–367` → `hlm. 343–370`; EN `pp. 343–367` → `pp. 343–370`; AR `ص 343–367` → `ص 343–370` (bagian `(analisis hlm. 348–362)` / `(analysis pp. 348–362)` / `(التحليل ص 348–362)` tidak berubah).
> 5. `hidden_files/validasi-menyeluruh-riset-qs96.md` baris 299: `sumber Cuypers QS 96 yang benar = bab Gorgias 2012, hlm. 348–370 (dikonfirmasi bibliografi almuslih)` → `sumber Cuypers QS 96 yang benar = bab Gorgias 2012, hlm. 343–370 (bab dikonfirmasi bibliografi almuslih, yang menulis paginasi terpotong 348–370; dikoreksi per bacaan penuh primer 2026-12-02)`.
> 6. `hidden_files/validasi-menyeluruh-riset-qs74-qs96-muminun-qs69.md` baris 90: `hlm. 343–367 (analisis hlm. 348–362)` → `hlm. 343–370 (analisis hlm. 348–362)`.
> 7. `hidden_files/validasi-menyeluruh-riset-qs74-qs96-muminun-qs69.md` baris 245: `(sumber benar: bab Gorgias 2012, hlm. 348–370)` → `(sumber benar: bab Gorgias 2012, hlm. 343–370)`.
> 8. `hidden_files/tokoh-cuypers.md` baris 20: `Gorgias 2012, hlm. 371–398; dan "Une lecture de la sourate 96", Albin Michel 2011, hlm. 139–157` → `Gorgias 2012, hlm. 343–370; dan "Une lecture de la sourate 96", Albin Michel 2011, hlm. 139–157`.
> 9. `hidden_files/tokoh-cuypers.md` baris 113: `dalam *The Coming of the Comforter* (Gorgias, 2012), hlm. 371–398; versi pendek` → `dalam *The Coming of the Comforter* (Gorgias, 2012), hlm. 343–370; versi pendek`.
>
> **Sengaja TIDAK termasuk dalam putusan ini:** (a) kutipan nilai lama sebagai bukti penggantian / pencatatan koreksi — `payload-prototipe-alaqCuypers-2026-12-01.md` baris 64/76/88, `standar-korpus.md` baris 469/499, `penerapan-79-84-2026-12-01.md` baris 36, `validasi-lanjutan-2026-12-01.md` baris 59, `validasi-lanjutan-tim-B-sumber.md` baris 147–148; (b) kutipan verbatim entri almuslih "pp. 348-370" — `validasi-menyeluruh-riset-qs96.md` baris 154; (c) jejak audit ronde lalu — `penerapan-p02-p16-p26-payload.md` baris 42/88, `validasi-geometri-menyeluruh-2026-12-01.md` baris 81/142, `penerapan-p01-p26-pencatatan.md` baris 15/119, `standar-korpus.md` baris 413/417. Alasan rinci di berkas laporan Tim 3 (`hidden_files/validasi-otomatis-gelombang4-tim-3-sitasi-qs96.md` §3). Bila pengguna menghendaki pendekatan "betulkan di semua tempat", butir (c) dapat ditambahkan sebagai perluasan putusan — tetapi itu menulis ulang jejak audit, bukan koreksi dossier.
>
> **Verifikasi pasca-penerapan (wajib):** `grep -F "343–367"` = 0 di luar kutipan nilai lama butir (a); `grep -F "371–398"` = 0 di luar kutipan nilai lama butir (a); `grep -F "348–370"` hanya tersisa pada kutipan almuslih (baris 154 dossier) dan jejak audit butir (a)/(c); `grep -F "343–370"` hadir di semua 9 baris di atas. TIDAK ADA perubahan status apa pun dalam putusan ini.

## 5. Catatan terkait (BUKAN bagian dari §9A 133 — untuk keputusan terpisah)

1. **Cermin GitHub:** berkas yang sama (`validasi-menyeluruh-riset-qs96.md`, `validasi-menyeluruh-riset-qs74-qs96-muminun-qs69.md`, `penerapan-p02-p16-p26-payload.md`, `tokoh-cuypers.md`, `standar-korpus.md`) di `~/workspace/nazm-corpus/` (dossiers/ + standar-korpus.md) masih memuat string salah yang sama — itu salinan push dari workspace goal. Bila §9A 133 disetujui dan diterapkan di workspace goal, sinkronisasi + push ke `Sayyidaladam/nazm-corpus` menjadi tindak lanjut terpisah (bukan oleh Tim 3 ronde ini).
2. **Inventaris-C §19 masih mengklaim "StRBS 20"** (`hidden_files/validasi-menyeluruh-inventaris-C.md` baris 532–556, 806) — koreksi atribusi StRBS 20 → bab Gorgias 2012 sudah diketahui sejak dossier §3 ("wajib dicatat di inventaris C §19") tetapi belum diterapkan; §19 tidak memuat sitasi halaman Gorgias sehingga tidak masuk §9A 133. Perlu putusan/koreksi terpisah.
3. **Kedaluwarsa redaksi "primer tidak dibaca langsung" di dossier:** dossier QS 96 baris 269 (blok JS) dan baris 196/207 masih menyatakan primer "tidak dibaca langsung putaran ini" — kini kedaluwarsa karena primer sudah dibaca penuh (2026-12-02, §9A 71/81). Tim 3 TIDAK mengusulkan perubahan redaksi ini dalam §9A 133 karena frasa itu merekam keadaan pada putaran riset tersebut; bila dossier hendak dimutakhirkan sebagai dokumen hidup, perlu putusan redaksi terpisah (live sudah memakai redaksi "PRIMER DIBACA PENUH").
4. **Kedaluwarsa peringkat di `tokoh-cuypers.md`:** entri QS 96 baris 20 masih berperingkat "b — butuh baca primer dulu" — kini kedaluwarsa karena primer sudah dibaca (2026-12-02). Bukan bagian §9A 133 (hanya paginasi); perlu putusan peringkat terpisah.
5. **Tidak ada berkas lain yang disentuh:** tidak ada edit berkas apa pun dalam riset ini kecuali penulisan berkas laporan ini sendiri.
