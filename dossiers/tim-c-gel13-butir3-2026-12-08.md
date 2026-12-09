# Tim C Gelombang 13 — Butir 3: Sapuan Verbatim Penuh Ayat Tengah Terjemahan nisa/rahman

**Tanggal:** 2026-12-08. **Tim:** C (Gelombang 13). **Sifat:** VERIFIKASI, bukan validasi.
**Hasil: TIDAK ADA KETIDAKCOCOKAN — 100% cocok.**

## 1. Ringkasan

| Cakupan | Ayat | ID | EN |
|---|---|---|---|
| nisaIslahi S2–S30 (QS 4:7–175) — ayat tengah | 169 | COCOK 169/169 | COCOK 169/169 |
| rahmanIslahi S1 55:2–29 + S3 55:47–77 — ayat tengah | 59 | COCOK 59/59 | COCOK 59/59 |
| **Ayat tengah total** | **228** | **COCOK 228/228** | **COCOK 228/228** |
| Kontrol tepi: nisa S1 (4:1–6) + S31 (4:176) | 7 | COCOK 7/7 | COCOK 7/7 |
| Kontrol tepi: rahman 55:1, 55:30, 55:46, 55:78 | 4 | COCOK 4/4 | COCOK 4/4 |
| Di luar lingkup tengah, ikut diperiksa: rahman S2 (55:31–45) | 15 | COCOK 15/15 | COCOK 15/15 |
| **Total diperiksa** | **254** | **COCOK 254/254** | **COCOK 254/254** |

- **Segmen diperiksa byte-exact: 34/34 cocok** (nisaIslahi 31 + rahmanIslahi 3). Segmen BEDA: 0.
- **Tidak ada ketidakcocokan** — tidak ada berkas payload koreksi yang dibuat (tidak diperlukan).
- Status model tidak diubah; prototipe tidak diedit; tidak ada push, email, atau tindakan lain.

## 2. Metode

- Memakai ulang fungsi generator `hidden_files/gen-terjemahan-nisa-rahman-2026-12-08.py`
  (`build_trans`, `parse_segments`, `get_block`, `load_trans`, `load_tanzil_counts`,
  `js_escape`) — rekonstruksi string `trans` yang diharapkan secara deterministik dari
  berkas acuan, lalu dibandingkan byte-exact dengan blok live kedua model di
  `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` (baca saja).
- Format persis Gelombang 10: ayat digabung satu spasi, dibungkus “…” + sufiks rentang
  `(X–Y)` / `(X)`, `"` di-escape `\"`, `ar:""`.
- Validasi metode diulang dalam run ini: rekonstruksi 5 segmen live Gelombang 10
  (maidahIslahi S1–S3, zukhrufIslahi S1, baqarahIslahi S1) cocok byte-exact **5/5, 0 beda**.
- SHA berkas acuan (dihitung ulang dalam run ini): ID
  `a580c35ae8196a765e50ce634b7da2ef017955cc511bcdb735b6e8132c643f7a` (cocok
  `a580c35a…`); EN `84ba3ca605427b0c40b4d6238f81a227ee712dc0f3b8a8e88626bcca7f41a8f0`
  (cocok `84ba3ca6…`). **Tidak berubah.**
- Skrip sapuan: `/tmp/tim-c-gel13-butir3-sweep.py` (output tersimpan
  `/tmp/tim-c-gel13-sweep-out.txt`).

## 3. Daftar per segmen (byte-exact, ID + EN)

Catatan: field `trans` adalah satu string gabungan per segmen, jadi verifikasi byte-exact
berlangsung per segmen. Status per ayat diturunkan dari kecocokan segmen (lihat §5
tentang mengapa penurunan ini sah).

### 3.1 nisaIslahi (QS 4) — 31 segmen, 176 ayat

| Segmen | Ayat | Peran | ID | EN |
|---|---|---|---|---|
| S1 | 4:1–6 | tepi/kontrol | COCOK | COCOK |
| S2 | 4:7–14 | tengah | COCOK | COCOK |
| S3 | 4:15–18 | tengah | COCOK | COCOK |
| S4 | 4:19–21 | tengah | COCOK | COCOK |
| S5 | 4:22–25 | tengah | COCOK | COCOK |
| S6 | 4:26–28 | tengah | COCOK | COCOK |
| S7 | 4:29–31 | tengah | COCOK | COCOK |
| S8 | 4:32–33 | tengah | COCOK | COCOK |
| S9 | 4:34–35 | tengah | COCOK | COCOK |
| S10 | 4:36–40 | tengah | COCOK | COCOK |
| S11 | 4:41–42 | tengah | COCOK | COCOK |
| S12 | 4:43–45 | tengah | COCOK | COCOK |
| S13 | 4:46–47 | tengah | COCOK | COCOK |
| S14 | 4:48–57 | tengah | COCOK | COCOK |
| S15 | 4:58–59 | tengah | COCOK | COCOK |
| S16 | 4:60–70 | tengah | COCOK | COCOK |
| S17 | 4:71–76 | tengah | COCOK | COCOK |
| S18 | 4:77–80 | tengah | COCOK | COCOK |
| S19 | 4:81–85 | tengah | COCOK | COCOK |
| S20 | 4:86–87 | tengah | COCOK | COCOK |
| S21 | 4:88–91 | tengah | COCOK | COCOK |
| S22 | 4:92–94 | tengah | COCOK | COCOK |
| S23 | 4:95–100 | tengah | COCOK | COCOK |
| S24 | 4:101–104 | tengah | COCOK | COCOK |
| S25 | 4:105–126 | tengah | COCOK | COCOK |
| S26 | 4:127–130 | tengah | COCOK | COCOK |
| S27 | 4:131–147 | tengah | COCOK | COCOK |
| S28 | 4:148–149 | tengah | COCOK | COCOK |
| S29 | 4:150–162 | tengah | COCOK | COCOK |
| S30 | 4:163–175 | tengah | COCOK | COCOK |
| S31 | 4:176 | tepi/kontrol | COCOK | COCOK |

### 3.2 rahmanIslahi (QS 55) — 3 segmen, 78 ayat

| Segmen | Ayat | Peran | ID | EN |
|---|---|---|---|---|
| S1 | 55:1–30 | tengah 55:2–29 + tepi 55:1, 55:30 (kontrol) | COCOK | COCOK |
| S2 | 55:31–45 | di luar lingkup tengah, ikut diperiksa | COCOK | COCOK |
| S3 | 55:46–78 | tengah 55:47–77 + tepi 55:46, 55:78 (kontrol) | COCOK | COCOK |

## 4. Karakter bermasalah

- Berkas acuan QS 4 + QS 55 (ID dan EN): karakter kontrol / U+2028 / U+2029 = **0**;
  backslash = **0**; spasi akhir = **0**.
- String `trans` live kedua model: karakter kontrol / U+2028 / U+2029 = **0**.
  Backslash live nisaIslahi = **73**, semuanya sebagai escape `\"` — tepat sama dengan
  jumlah karakter `"` di sumber EN QS 4 (73; ID QS 4 = 0; QS 55 ID/EN = 0). Backslash
  live rahmanIslahi = **0**.
- Pemeriksaan tambahan live: tanpa spasi ganda, tanpa spasi awal/akhir isi `trans`
  (ID + EN, 34 segmen).

## 5. Batas bukti (jujur)

- **Yang diperiksa byte-exact:** string `trans` (ID dan EN) tiap segmen — rekonstruksi
  deterministik dari berkas acuan dibandingkan karakter-per-karakter dengan blok live.
  Ini adalah verifikasi verbatim penuh atas isi terjemahan, bukan sekadar
  ketak-kosongan. Utang §5.2 laporan pengisian (ayat tengah hanya diperiksa
  non-kekosongan) kini **tertutup** untuk nisa/rahman.
- **Yang diturunkan, bukan dibandingkan ayat-per-ayat secara terpisah:** status per ayat
  di §1/§3 diturunkan dari kecocokan byte-exact string gabungan per segmen. Penurunan
  ini sah karena (a) tidak ada baris sumber kosong di QS 4/QS 55 (diperiksa — 0 baris
  kosong), (b) tidak ada spasi akhir pada baris sumber (0), (c) tidak ada spasi ganda
  atau spasi awal/akhir pada isi `trans` live (0) — sehingga pemisahan gabungan menjadi
  ayat-ayat sumber bersifat unik: string gabungan yang cocok byte-exact hanya dapat
  berasal dari ayat-ayat sumber yang sama, dalam urutan yang sama.
- **Yang tidak diperiksa:** kebenaran terjemahan terhadap cetakan (itu validasi, di luar
  tugas ini); teks Arab ayat (field `ar` segmen, dari Tanzil — tidak disentuh run ini);
  model lain di luar nisaIslahi/rahmanIslahi; lencana hero/Bagian 4 (utang struktural
  yang sama seperti sebelumnya, bukan lingkup sapuan ini).
- Semua perintah verifikasi memakai hitungan/output, bukan exit code
  (skrip memakai asersi internal dan mencetak hitungan; tidak ada `grep -c` yang
  menentukan hasil).

## 6. Ketidakcocokan

**Tidak ada.** Daftar ini kosong; tidak ada kutipan live-vs-harapan dan tidak ada
berkas payload koreksi (`hidden_files/payload-koreksi-terjemahan-nisa-rahman-2026-12-08.txt`
tidak dibuat karena tidak diperlukan).

## 7. Berkas

- Laporan ini: `hidden_files/tim-c-gel13-butir3-2026-12-08.md`
- Skrip sapuan (sementara): `/tmp/tim-c-gel13-butir3-sweep.py`, output
  `/tmp/tim-c-gel13-sweep-out.txt`
- Dasar: `hidden_files/pengisian-terjemahan-nisa-rahman-2026-12-08.md`,
  `hidden_files/gen-terjemahan-nisa-rahman-2026-12-08.py`
