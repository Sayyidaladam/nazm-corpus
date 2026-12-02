# Validasi Otomatis Gelombang 9 — Sapu Islahi Jilid 1, 3, 4, 5, 6, 7–9

**Tanggal:** 2026-12-02 (koordinator Gelombang 9; mandat pengguna 2026-12-01 22:03 PST)
**Status:** PROPOSAL-ONLY — tidak ada edit prototipe, tidak ada perubahan status, tanpa push GitHub, tanpa email, tanpa Agent37.
**Laporan tim:** `hidden_files/validasi-otomatis-gelombang9-tim-A-sapu-islahi.md` (568 baris), `-tim-B-…` (954 baris), `-tim-C-…` (875 baris), `-tim-D-…` (830 baris).
**Baseline:** hero **165 model**, hijau **100** (50 `validated` + 50 `validatedAttr`), DRAF **63**, SEBAGIAN TERVALIDASI **2** (Nur 6/8, Mu'minun 5/8). §9A terakhir yang tercatat: **187** (verifikasi koordinator: `§9A 188` muncul 0× di `standar-korpus.md`; "Hasil akhir gelombang 8", standar baris 731).

## §0. Ringkasan eksekutif

- **35 usulan model sekuensial Islahi baru**, semuanya dari bagian "Analysis of the Discourse" / "Analysis of Meanings" yang dibaca penuh dari teks primer (*Tadabbur-i Qur'an*, terj. Inggris, item archive.org `islahi_tadabbur_al_quran`): Tim A 4 (QS 2, 6, 7, 8), Tim B 13 (QS 10, 11, 13, 14, 16, 17, 20, 21, 22, 24, 25, 26, 27), Tim C 11 (QS 30, 31, 35, 36, 37, 38, 39, 40, 41, 42, 50), Tim D 7 (QS 52, 53, 54, 56, 70, 87, 88).
- **Rekomendasi: TERVALIDASI (atribusi) untuk ke-35** — atribusi dari edisi Inggris yang dibaca langsung (Saleem untuk 34 butir; Kayani untuk A1/QS 2, lihat sub-putusan 1). Semua model `pivotIndex: -1` (sekuensial, bukan cincin). Tidak ada model lama yang berubah status; tidak ada model yang dihapus.
- **Pengubinan: 35/35 OK** (verifikasi ulang koordinator, skrip `/tmp/w9-verify.py`, dari rentang di laporan tim vs jumlah ayat Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt`): **310 segmen, 3.239 ayat** — A 66 segmen/732 ayat, B 136/1.352, C 78/804, D 30/351. Semua kontigu tanpa celah/tumpang.
- **7 putusan-dalam-putusan** (bagian dari persetujuan batch; menolak satu menggugurkan butirnya, kecuali A1 dan B1 — lihat §4): 1 caveat edisi Kayani (A1), 6 koreksi label cetak (B1, B2, B7, C2, C4, C6). B1 punya alternatif batas yang juga mengubin (65|66).
- **Terblokir:** QS 1 (Vol. 1 parsial), QS 9 (tidak ada di Vol. 3), QS 12 (Analysis prosa tanpa nomor ayat), QS 55 (tanpa Analysis — tiga bagian tafsir dicatat sebagai LEAD, bukan usulan), QS 101 (tanpa Analysis), dan **23 surah terblokir DIVERIFIKASI ULANG — 0 temuan** (tidak ada pembagian bernomor ayat yang terlewat Gelombang 7; metode kali ini lebih kuat: pindaian programatik PDF jilid, bukan `_djvu.txt`).
- **PTIQ: MASIH BELUM MEMBALAS** (cek koordinator 2026-12-02 14:21 PST, satu-satunya cek ronde ini: `(from:admin@ptiq.ac.id OR from:pascaptiq@gmail.com) after:2026/12/01` → 0 pesan; `ILL after:2026/12/01` → 2 pesan, keduanya email ILL pengguna sendiri; bounce → 0). Bila masih belum dibalas s.d. 2026-12-04, tindak lanjut ringan butuh putusan pengguna.
- **Caveat tombol UI (§9A 142) tetap berlaku dan membesar:** bila ke-35 disetujui, model Islahi lengkap di data tetapi tidak dapat dipilih di UI menjadi **80** (45 dari Gelombang 6–8 + 35 ronde ini); ditambah `shamsAlsulaimi` = 81 model tanpa tombol. Perbaikan tetap butuh otorisasi terpisah — bukan bagian batch ini.
- **Dampak angka bila ke-35 disetujui apa adanya:** hero 165 → **200**; hijau 100 → **135** (50 `validated` + 85 `validatedAttr`); DRAF tetap 63; SEBAGIAN tetap 2 (135+2+63 = 200 ✓). RING_FOR_SURAH tidak berubah (76 kunci; tidak ada model cincin baru).

## §1. Pemetaan nomor §9A (188–222)

Nomor terakhir di standar: 187. Pemetaan disepakati koordinator (B3 = QS 12 terblokir, tanpa nomor):

| §9A | Butir | Surah | Kunci | §9A | Butir | Surah | Kunci |
|---|---|---|---|---|---|---|---|
| 188 | A1 | QS 2 | `baqarahIslahi` | 206 | C2 | QS 31 | `luqmanIslahi` |
| 189 | A2 | QS 6 | `anamIslahi` | 207 | C3 | QS 35 | `fatirIslahi` |
| 190 | A3 | QS 7 | `arafIslahi` | 208 | C4 | QS 36 | `yasinIslahi` |
| 191 | A4 | QS 8 | `anfalIslahi` | 209 | C5 | QS 37 | `saffatIslahi` |
| 192 | B1 | QS 10 | `yunusIslahi` | 210 | C6 | QS 38 | `sadIslahi` |
| 193 | B2 | QS 11 | `hudIslahi` | 211 | C7 | QS 39 | `zumarIslahi` |
| 194 | B4 | QS 13 | `radIslahi` | 212 | C8 | QS 40 | `ghafirIslahi` |
| 195 | B5 | QS 14 | `ibrahimIslahi` | 213 | C9 | QS 41 | `fussilatIslahi` |
| 196 | B6 | QS 16 | `nahlIslahi` | 214 | C10 | QS 42 | `shuraIslahi` |
| 197 | B7 | QS 17 | `israIslahi` | 215 | C11 | QS 50 | `qafIslahi` |
| 198 | B8 | QS 20 | `tahaIslahi` | 216 | D1 | QS 52 | `turIslahi` |
| 199 | B9 | QS 21 | `anbiyaIslahi` | 217 | D2 | QS 53 | `najmIslahi` |
| 200 | B10 | QS 22 | `hajjIslahi` | 218 | D3 | QS 54 | `qamarIslahi` |
| 201 | B11 | QS 24 | `nurIslahi` | 219 | D4 | QS 56 | `waqiahIslahi` |
| 202 | B12 | QS 25 | `furqanIslahi` | 220 | D5 | QS 70 | `maarijIslahi` |
| 203 | B13 | QS 26 | `shuaraIslahi` | 221 | D6 | QS 87 | `alaIslahi` |
| 204 | B14 | QS 27 | `namlIslahi` | 222 | D7 | QS 88 | `ghashiyahIslahi` |

## §2. Tabel master — 35 usulan (rentang lengkap, semua mengubin)

**Tim A — Vol. 1 (Kayani) & Vol. 3 (Saleem).** Vol. 1 md5 `c5fb9ef286116c0b40fd72ff356b549d`; Vol. 3 md5 `97c26bc3f3240c9caa4dea7f3e4ccfb9`.

| §9A | Surah | Kunci | Bagian | Rentang |
|---|---|---|---|---|
| 188 | QS 2 al-Baqarah | `baqarahIslahi` | 6 | 1–39, 40–121, 122–162, 163–242, 243–283, 284–286 |
| 189 | QS 6 al-An'am | `anamIslahi` | 28 | 1–5, 6–7, 8–11, 12–13, 14–18, 19–24, 25–32, 33–39, 40–50, 51–55, 56–67, 68–70, 71–73, 74–83, 84–90, 91–92, 93–94, 95–99, 100–105, 106–108, 109–111, 112–117, 118–123, 124–127, 128–135, 136–144, 145–154, 155–165 |
| 190 | QS 7 al-A'raf | `arafIslahi` | 12 | 1–9, 10–25, 26–30, 31–34, 35–43, 44–53, 54–58, 59–93, 94–102, 103–136, 137–171, 172–206 |
| 191 | QS 8 al-Anfal | `anfalIslahi` | 20 | 1–4, 5–8, 9–14, 15–18, 19, 20–23, 24–26, 27–29, 30–37, 38–40, 41–44, 45–46, 47–49, 50–54, 55–62, 63–65, 66, 67–69, 70, 71–75 |

**Tim B — Vol. 4 (QS 10–19) & Vol. 5 (QS 20–29).** Vol. 4 md5 `569e8ab44c6a43c315a85c74df3a0365`; Vol. 5 md5 `0cbbeca51da37a710331fb93d02ec4aa`.

| §9A | Surah | Kunci | Bagian | Rentang |
|---|---|---|---|---|
| 192 | QS 10 Yunus | `yunusIslahi` | 16 | 1–2, 3–4, 5–10, 11–12, 13–14, 15–19, 20–23, 24–27, 28–36, 37–44, 45–58, 59–66, 67–70, 71–93, 94–103, 104–109 |
| 193 | QS 11 Hud | `hudIslahi` | 12 | 1–4, 5–6, 7–11, 12–16, 17–24, 25–49, 50–60, 61–68, 69–83, 84–95, 96–99, 100–123 |
| 194 | QS 13 ar-Ra'd | `radIslahi` | 13 | 1, 2–4, 5–6, 7–11, 12–13, 14–16, 17, 18–25, 26, 27–32, 33–35, 36–37, 38–43 |
| 195 | QS 14 Ibrahim | `ibrahimIslahi` | 7 | 1–4, 5–17, 18–22, 23–27, 28–34, 35–41, 42–52 |
| 196 | QS 16 an-Nahl | `nahlIslahi` | 15 | 1–9, 10–23, 24–32, 33–40, 41–47, 48–60, 61–64, 65–83, 84–90, 91–95, 96–105, 106–111, 112–117, 118–124, 125–128 |
| 197 | QS 17 al-Isra' | `israIslahi` | 16 | 1, 2–8, 9–21, 22–39, 40–52, 53–55, 56–57, 58–60, 61–65, 66–72, 73–77, 78–81, 82–89, 90–100, 101–104, 105–111 |
| 198 | QS 20 Taha | `tahaIslahi` | 3 | 1–8, 9–98, 99–135 |
| 199 | QS 21 al-Anbiya' | `anbiyaIslahi` | 9 | 1–15, 16–29, 30–33, 34–43, 44–47, 48–77, 78–86, 87–91, 92–112 |
| 200 | QS 22 al-Hajj | `hajjIslahi` | 12 | 1–4, 5–8, 9–16, 17–24, 25–37, 38–41, 42–52, 53–57, 58–64, 65–70, 71–76, 77–78 |
| 201 | QS 24 an-Nur | `nurIslahi` | 12 | 1–3, 4–5, 6–10, 11–26, 27–31, 32–34, 35–40, 41–46, 47–54, 55–57, 58–61, 62–64 |
| 202 | QS 25 al-Furqan | `furqanIslahi` | 5 | 1–9, 10–34, 35–44, 45–60, 61–77 |
| 203 | QS 26 asy-Syu'ara' | `shuaraIslahi` | 9 | 1–9, 10–68, 69–104, 105–122, 123–140, 141–159, 160–175, 176–191, 192–227 |
| 204 | QS 27 an-Naml | `namlIslahi` | 7 | 1–6, 7–14, 15–44, 45–53, 54–58, 59–68, 69–93 |

**Tim C — Vol. 6 (QS 30–39) & Vol. 7 (QS 40–51).** Vol. 6 md5 `200b3ca986bef58cd60619e68da93b20`; Vol. 7 md5 `5b6c1d1663fb6f2952f956c4a48ce9e3`.

| §9A | Surah | Kunci | Bagian | Rentang |
|---|---|---|---|---|
| 205 | QS 30 ar-Rum | `rumIslahi` | 5 | 1–7, 8–18, 19–29, 30–45, 46–60 |
| 206 | QS 31 Luqman | `luqmanIslahi` | 5 | 1–11, 12–19, 20–24, 25–30, 31–34 |
| 207 | QS 35 Fatir | `fatirIslahi` | 8 | 1–3, 4–8, 9–10, 11–18, 19–28, 29–38, 39–41, 42–45 |
| 208 | QS 36 Yasin | `yasinIslahi` | 7 | 1–12, 13–32, 33–44, 45–50, 51–65, 66–68, 69–83 |
| 209 | QS 37 as-Saffat | `saffatIslahi` | 6 | 1–10, 11–39, 40–61, 62–70, 71–148, 149–182 |
| 210 | QS 38 Sad | `sadIslahi` | 8 | 1–11, 12–16, 17–26, 27–29, 30–40, 41–49, 50–64, 65–88 |
| 211 | QS 39 az-Zumar | `zumarIslahi` | 7 | 1–4, 5–8, 9–21, 22–35, 36–52, 53–61, 62–75 |
| 212 | QS 40 Ghafir | `ghafirIslahi` | 7 | 1–6, 7–9, 10–12, 13–20, 21–22, 23–55, 56–85 |
| 213 | QS 41 Fussilat | `fussilatIslahi` | 12 | 1–8, 9–12, 13–18, 19–24, 25–29, 30–32, 33–36, 37–40, 41–44, 45–46, 47–51, 52–54 |
| 214 | QS 42 asy-Syura | `shuraIslahi` | 6 | 1–10, 11–20, 21–26, 27–36, 37–43, 44–53 |
| 215 | QS 50 Qaf | `qafIslahi` | 7 | 1–5, 6–11, 12–14, 15–18, 19–35, 36–37, 38–45 |

**Tim D — Vol. 8 (QS 52–72) & Vol. 9 (QS 73–114).** Vol. 8 md5 `c300d118d626a48b5a6f5fda1ff5106b`; Vol. 9 md5 `dc94c332da8d014c504c12f290c05e12`.

| §9A | Surah | Kunci | Bagian | Rentang |
|---|---|---|---|---|
| 216 | QS 52 at-Tur | `turIslahi` | 3 | 1–16, 17–28, 29–49 |
| 217 | QS 53 an-Najm | `najmIslahi` | 5 | 1–18, 19–28, 29–32, 33–55, 56–62 |
| 218 | QS 54 al-Qamar | `qamarIslahi` | 3 | 1–8, 9–42, 43–55 |
| 219 | QS 56 al-Waqi'ah | `waqiahIslahi` | 6 | 1–10, 11–26, 27–40, 41–48, 49–74, 75–96 |
| 220 | QS 70 al-Ma'arij | `maarijIslahi` | 4 | 1–7, 8–18, 19–35, 36–44 |
| 221 | QS 87 al-A'la | `alaIslahi` | 5 | 1–5, 6–8, 9–13, 14–15, 16–19 |
| 222 | QS 88 al-Ghasyiyah | `ghashiyahIslahi` | 4 | 1–6, 7–16, 17–20, 21–26 |

## §3. Per butir — temuan, bukti, rekomendasi

Teks usulan putusan lengkap gaya §9A untuk tiap butir ada di laporan tim (§3 masing-masing). Di bawah ini ringkasan koordinator per butir: bukti primer, status kini di prototipe, tema, catatan pasangan (dukungan L1, bukan usulan perubahan), dan caveat.

### Tim A — Jilid 1 & 3 (QS 2, 6, 7, 8)

**A1 (§9A 188) — QS 2 al-Baqarah, `baqarahIslahi`, 6 bagian — TERVALIDASI (atribusi), dengan caveat edisi (§4.1).**
Bukti: *Tadabbur-i Qur'an*, terj. Inggris **Kayani**, *Pondering over the Qur'ān*, Vol. 1 — "AN OVERVIEW OF THE CONTENTS OF THE SŪRAH", PDF hlm. 35–38, cetak hlm. 92–95. Dibaca penuh secara visual (pemetaan 100 dpi PDF hlm. 8–97, lalu verifikasi tiap judul bagian pada 200 dpi). Tema: 1–39 pendahuluan iman/kufur → 40–121 Bani Israil (iman-amal) → 122–162 Ibrahim/Ka'bah → 163–242 hukum dan perintah → 243–283 jihad/infak → 284–286 penutup. Status kini: QS 2 sudah punya model utama `baqarah` (Farrin 2014); ini model tambahan. Pasangan: hanya kaitan tematik Fatihah→Baqarah (doa→jawaban, esai cetak hlm. 87) — BUKAN klaim pasangan. Caveat: Vol. 1 BUKAN edisi Saleem (lihat §4.1); berkas hanya memuat cetak hlm. 60–158 dan tidak punya lapis teks di luar Foreword (verifikasi koordinator: `vol1.txt` 20.514 byte, hanya Foreword; judul lari "Tadabbur-i Qur'ān" + Foreword 29 Ramadan 1400 / 12 Agustus 1980 konsisten dengan Kayani). Tafsir ayat-demi-ayat QS 2 di berkas ini baru sampai ~2:20 — tidak memengaruhi Overview yang lengkap.

**A2 (§9A 189) — QS 6 al-An'am, `anamIslahi`, 28 bagian — TERVALIDASI (atribusi).**
Bukti: terj. Inggris (Saleem), Vol. 3, PDF hlm. 2–6, cetak hlm. 2–6, "Analysis of Meanings", dibaca penuh (206 baris ekstrak, baris 92–297 `vol3.txt`). Tema: argumen tauhid/akhirat → penolakan Quraisy → hujah Ibrahim (74–83) → para nabi (84–90) → bantahan syirik dan praktik musyrik → penutup. Status kini: QS 6 belum punya model apa pun. Pasangan: 6↔7 didukung 3 saksi (2× sisi QS 6 + 1× sisi QS 7). Caveat: penomoran bagian tafsir tergelincir ("Section II" dua kali); Analysis 136–144 terbelah di batas bagian tafsir — tidak memengaruhi ubin.

**A3 (§9A 190) — QS 7 al-A'raf, `arafIslahi`, 12 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 3, PDF hlm. 160–163, cetak hlm. 1–4, "Analysis of Meanings", dibaca penuh (143 baris ekstrak, baris 10177–10319 `vol3.txt`). Tema: tugas Nabi/peringatan → Adam–Setan → pakaian ketakwaan → janji surga/neraka → Ashab al-A'raf → kisah Nuh–Syu'aib (59–93) → Musa–Fir'aun (103–136) → Bani Israil → perjanjian fitrah/penutup. Status kini: QS 7 belum punya model apa pun. Pasangan: 6↔7 (sisi QS 7). Caveat: "Section VII" dua kali di penomoran tafsir — tidak memengaruhi ubin.

**A4 (§9A 191) — QS 8 al-Anfal, `anfalIslahi`, 20 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 3, PDF hlm. 322–326, cetak hlm. 2–6, "Analysis of Meanings", dibaca penuh (256 baris ekstrak, baris 20441–20696 `vol3.txt`). Tema: ghanimah dan sifat mukmin → Badar (kelemahan, pertolongan gaib, jangan lari) → taat → amanah → jawaban ghanimah (41–44) → nasihat perang → persaudaraan Muhajirin–Anshar. Status kini: QS 8 sudah punya model `anfal`; ini model tambahan. Pasangan: tidak ada kalimat pasangan eksplisit. Caveat: pendahuluan QS 8 (PDF hlm. 321) menulis "third sūrah of the fourth chapter" — bertentangan dengan pendahuluan Bab 2 (PDF hlm. 1: Bab 2 = QS 6–9); kemungkinan salah ketik edisi Saleem; dicatat apa adanya, tidak memengaruhi rentang. "Section V" dua kali; Analysis 27–29 dan 71–75 terbelah di batas bagian tafsir — tidak memengaruhi ubin.

### Tim B — Jilid 4 & 5 (QS 10, 11, 13, 14, 16, 17, 20, 21, 22, 24, 25, 26, 27)

**B1 (§9A 192) — QS 10 Yunus, `yunusIslahi`, 16 bagian — TERVALIDASI (atribusi), dengan koreksi label (§4.2).**
Bukti: Saleem, Vol. 4, PDF hlm. 8–12. Tema: kesedihan atas sikap Quraisy → penciptaan/hisab → tanda langit-bumi → umat terdahulu → tantangan datangkan satu surah → kisah Nuh, Musa, Fir'aun (71–93) → deklarasi ikut wahyu. Status kini: QS 10 belum punya model apa pun. Pasangan: QS 11 menyebut "this sūrah forms a pair with Sūrah Yūnus" (10↔11, L1). Koreksi: label "(59-70)" tertulis dua kali → dibaca **59–66 + 67–70** (bukti isi ayat per kalimat + ubin; judul tafsir NETRAL — keduanya Section V 37–70). Alternatif 65|66 juga mengubin (didukung pengelompokan terjemahan Islahi sendiri (66-70), Vol. 4 PDF hlm. 40–41) — bila pengguna memilihnya, B1 tetap berdiri dengan batas bergeser.

**B2 (§9A 193) — QS 11 Hud, `hudIslahi`, 12 bagian — TERVALIDASI (atribusi), dengan koreksi label (§4.3).**
Bukti: Saleem, Vol. 4, PDF hlm. 75–77, cetak 3–5. Tema: pendahuluan Qur'an yang dirinci → kisah Nuh (25–49), 'Ad/Hud, Tsamud/Salih, Lut, Syu'aib/Madyan, Musa/Fir'aun (ringkas) → penutup (100–123). Status kini: QS 11 belum punya model apa pun. Pasangan: "this sūrah forms a pair with Sūrah Yūnus" (10↔11). Koreksi: label "(101-123)" menyisakan ay. 100 → dibaca **100–123** (11:100 ayat ringkasan berita kota-kota; tafsir "Section III: Verses (100-123)", PDF hlm. 129).

**B4 (§9A 194) — QS 13 ar-Ra'd, `radIslahi`, 13 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 4, PDF hlm. 206–208, cetak 3–5. Tema: Kitab benar → tanda alam → kilat/guntur → perumpamaan (17) → janji/laknat → zikir menenangkan hati → hiburan rasul manusia biasa. Status kini: QS 13 sudah punya model `rad` (tripartit Farrin App. A); ini model tambahan. Pasangan: "This sūrah is the counterpart of Sūrah Yūsuf, the previous sūrah" (12↔13, L1). Tanpa koreksi label.

**B5 (§9A 195) — QS 14 Ibrahim, `ibrahimIslahi`, 7 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 4, PDF hlm. 238–239, cetak 3–4. Tema: gelap→terang → Musa dan para nabi → nasib kafir/setan berlepas → kalimat yang baik → doa Ibrahim untuk Makkah → penutup peringatan. Status kini: QS 14 belum punya model apa pun. Pasangan: tidak ada kalimat pasangan eksplisit. Tanpa koreksi label.

**B6 (§9A 196) — QS 16 an-Nahl, `nahlIslahi`, 15 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 4, PDF hlm. 301–303, cetak 3–5. Tema: azab dekat → keselarasan alam bukti tauhid → sombong vs saleh → hiburan muhajirin → nikmat Allah → seru dengan hikmah/sabar. Status kini: QS 16 belum punya model apa pun. Pasangan: tidak ada kalimat pasangan eksplisit. Tanpa koreksi label.

**B7 (§9A 197) — QS 17 al-Isra', `israIslahi`, 16 bagian — TERVALIDASI (atribusi), dengan koreksi label (§4.4).**
Bukti: Saleem, Vol. 4, PDF hlm. 369–371, cetak 4–6 (122 baris ekstrak). Tema: mi'raj → dua pemberontakan Bani Israil → seruan Qur'an → "sepuluh perintah" (22–39) → tauhid/akhirat → salat dan hijrah dekat → tantangan datangkan yang semisal → sembilan mukjizat Musa → penutup. Status kini: QS 17 belum punya model apa pun. Pasangan: "This sūrah is the counterpart of Sūrah al-Naḥl, the previous sūrah" (16↔17, L1). Koreksi: label "(22-29)" menyisakan ay. 30–39 → dibaca **22–39** (17:30–39 melanjutkan daftar perintah yang sama; tafsir "Section IV (Verses 22-39)", PDF hlm. 387).

**B8 (§9A 198) — QS 20 Taha, `tahaIslahi`, 3 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 5, PDF hlm. 4–5. Tema: Qur'an pengingat (1–8) → kisah Musa lengkap (9–98) → penutup: kisah itu kisahmu juga; sabar, salat (99–135). Status kini: QS 20 belum punya model apa pun. Pasangan: tidak ada kalimat pasangan eksplisit. Tanpa koreksi label.

**B9 (§9A 199) — QS 21 al-Anbiya', `anbiyaIslahi`, 9 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 5, PDF hlm. 90–92, cetak 1–3. Tema: hisab dekat/ejekan → tauhid → tanda alam → pengejek dijawab → Musa, Ibrahim (+Lut, Ishaq, Ya'qub), Nuh → Dawud-Sulaiman, Ayub, Ismail, Idris, Zulkifli → Yunus, Zakaria, Yahya, Maryam, Isa → penutup satu pesan. Status kini: QS 21 belum punya model apa pun. Pasangan: "This sūrah forms a pair with Sūrah Ṭāhā, the previous sūrah" (20↔21, L1). Tanpa koreksi label.

**B10 (§9A 200) — QS 22 al-Hajj, `hajjIslahi`, 12 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 5, PDF hlm. 163–165, cetak 2–4 (223 baris ekstrak). Tema: guncangan Kiamat → argumen akhirat → pengadilan → agama Ibrahim/Baitullah/haji/kurban → empat ayat Madani izin berperang (38–41) → pelajaran sejarah → hiburan → kabar muhajirin → penutup pewaris agama Ibrahim. Status kini: QS 22 belum punya model apa pun. Pasangan: tidak ada kalimat pasangan eksplisit di bagian yang dibaca; pasangan 22↔23 bersaksi dari sisi QS 23 (Gelombang 8, A4). Tanpa koreksi label.

**B11 (§9A 201) — QS 24 an-Nur, `nurIslahi`, 12 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 5, PDF hlm. 287–289, cetak 1–3 (header memakai angka Arab). Tema: zina/qadhf/li'an → peristiwa ifk (11–26) → adab berkunjung/pandangan → perumpamaan cahaya vs kegelapan (35–40) → istikhlaf (55–57) → interaksi gender → penutup taat pada seruan Rasul. Status kini: QS 24 sudah punya model `nur` (SEBAGIAN TERVALIDASI 6/8); ini model tambahan — **model `nur` tidak berubah**. Pasangan — PENTING: "It does not have a counterpart and is like a supplement and appendix to Sūrah al-Mu'minūn" — QS 24 TIDAK punya pasangan menurut Islahi; ia suplemen/lampiran QS 23. Ini dukungan L1 untuk status pasangan yang sudah ada, bukan usulan perubahan. Tanpa koreksi label.

**B12 (§9A 202) — QS 25 al-Furqan, `furqanIslahi`, 5 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 5, PDF hlm. 355–356, cetak 2–3. Tema: Qur'an diturunkan Yang Maha Memberkahi → jawaban tuduhan → sejarah rasul dan penolaknya → argumen alam → hamba ar-Rahman (61–77). Status kini: QS 25 belum punya model apa pun. Pasangan: 25↔26 bersaksi dari sisi QS 26 (B13); pendahuluan QS 25 menyebut al-Ahzab sebagai ringkasan/suplemen bab keempat, "much like Sūrah al-Nūr of the third chapter" — catatan bab, bukan pasangan QS 25. Tanpa koreksi label.

**B13 (§9A 203) — QS 26 asy-Syu'ara', `shuaraIslahi`, 9 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 5, PDF hlm. 399–400, cetak 2–3. Tema: hiburan bagi Nabi → Musa (10–68), Ibrahim, Nuh, Hud/'Ad, Salih/Tsamud, Lut, Syu'aib/Madyan → penutup sumber wahyu. Status kini: QS 26 belum punya model apa pun. Pasangan: "This sūrah is the counterpart of Sūrah Furqān that precedes it" (25↔26, L1). Tanpa koreksi label.

**B14 (§9A 204) — QS 27 an-Naml, `namlIslahi`, 7 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 5, PDF hlm. 460–461, cetak 1–2. Tema: Qur'an Kitab yang jelas → Musa awal (sembilan tanda) → Dawud/Sulaiman → Tsamud/Salih → Lut (ringkas) → tanda alam → penutup hiburan/bacakan Qur'an. Status kini: QS 27 belum punya model apa pun. Pasangan: tidak ada kalimat pasangan eksplisit di bagian Theme yang dibaca; pasangan 27↔28 bersaksi dari sisi QS 28 (Gelombang 8, A5). Tanpa koreksi label.

### Tim C — Jilid 6 & 7 (QS 30, 31, 35–42, 50)

**C1 (§9A 205) — QS 30 ar-Rum, `rumIslahi`, 5 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 6, PDF hlm. 2, cetak hlm. 2, "Analysis of the Discourse", dibaca penuh (88 baris ekstrak Analysis, baris 6–93 `qs30.txt`). Tema: kemenangan Romawi atas Majusi → dunia bukan senda gurau → argumen dari dalam/luar manusia → agama fitrah (30–45) → argumen historis janji pertolongan. Status kini: QS 30 belum punya model apa pun (verifikasi live ronde ini). Pasangan: "counterpart of the previous sūrah: al-‘Ankabūt" (30↔29, L1). Caveat: silang tafsir SEBAGIAN — tafsir III/IV memotong batas Analysis 4/5 di 39/40 vs 45/46; judul "Section I" tidak ditemukan dalam ekstraksi. Label Analysis eksplisit dan mengubin — bukan cacat rentang.

**C2 (§9A 206) — QS 31 Luqman, `luqmanIslahi`, 5 bagian — TERVALIDASI (atribusi), dengan koreksi label (§4.5).**
Bukti: Saleem, Vol. 6, PDF hlm. 43–45, cetak hlm. 2–4, judul bagian "Analysis of the Sūrah", dibaca penuh (73 baris ekstrak, baris 29–101 `qs31.txt`). Tema: Kitab penuh hikmah → nasihat Luqman (12–19) → nikmat lahir-batin → bantahan penentang → sabar/syukur. Status kini: QS 31 belum punya model apa pun. Pasangan: tidak ada kalimat pasangan eksplisit. Koreksi: label "(9-12)" tumpang tindih 9–11 dengan bagian 1 (1–11); ay. 13–19 tak tercakup → dibaca **12–19** (31:11 penutup bagian 1; 31:12 "Kami beri Luqman hikmah" awal nasihat; 31:19 akhir nasihat; tafsir "Section II: Verses (12-19)", PDF hlm. 51).

**C3 (§9A 207) — QS 35 Fatir, `fatirIslahi`, 8 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 6, PDF hlm. 278–280, cetak hlm. 1–3, "Analysis of the Discourse", dibaca penuh (93 baris ekstrak, baris 16–108 `qs35.txt`). Tema: hanya Allah layak disyukuri → hiburan Nabi/peringatan Quraisy → kesaksian Kiamat → nikmat dunia/keserasian alam → mukmin vs kafir → pujian Ahli Kitab → peringatan keadilan Allah → janji umat paling terpimpin. Status kini: QS 35 belum punya model apa pun. Pasangan: "forms a pair with Sūrah Sabā’" (35↔34, L1). Tanpa koreksi label.

**C4 (§9A 208) — QS 36 Yasin, `yasinIslahi`, 7 bagian — TERVALIDASI (atribusi), dengan koreksi label (§4.6).**
Bukti: Saleem, Vol. 6, PDF hlm. 323–324, cetak hlm. 1–2, "Analysis of the Discourse", dibaca penuh (50 baris ekstrak, baris 19–68 `qs36.txt`). Tema: kenabian diteguhkan → perumpamaan penduduk kota (13–32) → tanda alam (33–44) → penentang menuntut azab → gambaran Kiamat → penutup kembali ke tema pembuka. Status kini: QS 36 belum punya model apa pun. Pasangan: tidak ada kalimat pasangan eksplisit. Koreksi: label "(23-44)" tumpang tindih 23–32 dengan bagian 2 (13–32) → dibaca **33–44** (36:32 penutup kisah kota; 36:33 "tanda bagi mereka: bumi yang mati Kami hidupkan" awal tanda alam; tafsir "Section III: Verses (33-50)", PDF hlm. 345).

**C5 (§9A 209) — QS 37 as-Saffat, `saffatIslahi`, 6 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 6, PDF hlm. 372–373, cetak hlm. 1–2, "Analysis of the Discourse", dibaca penuh (47 baris ekstrak, baris 19–65 `qs37.txt`). Tema: malaikat taat → celaan pengejek akhirat/gambaran Kiamat → balasan mukmin → nasib pengikut buta → bukti historis umat pendusta (71–148) → penutup malaikat hamba Allah. Status kini: QS 37 belum punya model apa pun. Pasangan: "forms a pair with Sūrah Yāsīn" (37↔36, L1). Caveat: penomoran judul tafsir "Section IV" terlewat (III lalu V) — tidak memengaruhi ubin.

**C6 (§9A 210) — QS 38 Sad, `sadIslahi`, 8 bagian — TERVALIDASI (atribusi), dengan koreksi label (§4.7).**
Bukti: Saleem, Vol. 6, PDF hlm. 429–430, cetak hlm. 1–2, "Analysis of the Discourse", dibaca penuh (61 baris ekstrak, baris 12–72 `qs38.txt`). Tema: kesombongan Quraisy → umat sombong dihancurkan → Dawud (17–26) → dunia bukan senda gurau (27–29) → Sulaiman → nabi-nabi lain → Hari Pembalasan → penutup. Status kini: QS 38 punya model utama tripartit Neuwirth TERVALIDASI (atribusi), kunci `sad`, tombol `btnSad` ada — **usulan ini HANYA tambahan**. Pasangan: "counterpart of the preceding Sūrah S@u‘ād" — dari sisi QS 39 (39↔38, L1). Koreksi: label "(17-29)" duplikat awal label bagian 3 (17–26) → dibaca **27–29** (38:26 penutup bagian Dawud; 38:27 awal peringatan; 38:29 Kitab untuk ditadabburi; tafsir "Section II: Verses (17-29)", PDF hlm. 440). Observasi (bukan putusan): bagian 4 Islahi (27–29) mencakup persis ayat-ayat yang dicatat DRAF pada model Neuwirth (§9A 57).

**C7 (§9A 211) — QS 39 az-Zumar, `zumarIslahi`, 7 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 6, PDF hlm. 476–478, cetak hlm. 1–3, "Analysis of the Discourse", dibaca penuh (92 baris ekstrak, baris 25–116 `qs39.txt`). Tema: Kitab keputusan akhir debat tauhid-syirik → penciptaan bertujuan → kabar gembira hamba teraniaya → hati yang hidup → Allah cukup sebagai pelindung → jangan putus asa dari rahmat → penutup. Status kini: QS 39 belum punya model apa pun. Pasangan: "counterpart of the preceding Sūrah S@u‘ād" (39↔38, L1). Caveat: silang tafsir SEBAGIAN — tafsir memotong batas Analysis di 20/21 dan 63/64; label Analysis eksplisit dan mengubin.

**C8 (§9A 212) — QS 40 Ghafir, `ghafirIslahi`, 7 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 7, PDF hlm. 11–12, cetak hlm. 11–12, "Analysis of the Discourse", dibaca penuh (65 baris ekstrak, baris 22–86 `qs40.txt`). Tema: Kitab dari Allah → malaikat pemikul Arsy → pengakuan musyrik di Kiamat → rahmat/musibah dalam kuasa Allah → bukti historis → kisah Musa/Fir'aun (23–55) → argumen tauhid/akhirat. Status kini: QS 40 belum punya model apa pun. Pasangan: tidak ada kalimat pasangan eksplisit (hanya kesinambungan tematik Hawamim). Tanpa koreksi label.

**C9 (§9A 213) — QS 41 Fussilat, `fussilatIslahi`, 12 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 7, PDF hlm. 61–63, cetak hlm. 61–63, "Analysis of the Discourse", dibaca penuh (91 baris ekstrak, baris 11–101 `qs41.txt`). Tema: Qur'an Arab nikmat → penciptaan bukti kuasa Allah → 'Ad/Tsamud → anggota badan bersaksi → pemimpin/pengikut sesat di neraka → kabar gembira malaikat → balas kebodohan dengan kesantunan → argumen alam → keagungan Qur'an → jawaban keberatan Yahudi/olok akhirat → penutup. Status kini: QS 41 belum punya model apa pun. Pasangan: tidak ada kalimat pasangan eksplisit. Caveat: "Section II" tertulis dua kali di penomoran tafsir (untuk 1–12 dan 13–24) — tidak memengaruhi ubin.

**C10 (§9A 214) — QS 42 asy-Syura, `shuraIslahi`, 6 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 7, PDF hlm. 114–116, cetak hlm. 114–116, "Analysis of the Discourse", dibaca penuh (99 baris ekstrak, baris 4–102 `qs42.txt`). Tema: agama tauhid yang sama bagi semua rasul → Pencipta/Pemilik kunci → sekutu buatan tak menolong → kekayaan dunia vs akhirat → sifat mukmin → penutup peringatan/undangan/sabar. Status kini: QS 42 belum punya model apa pun. Pasangan: tidak ada kalimat pasangan eksplisit. Caveat: judul "Section I" tidak ditemukan dalam ekstraksi; tubuh tengah QS 42 (42:10–50) sudah dibaca penuh dari primer al-Biqa'i (A-02, Gelombang 1) dan Lapisan 7 (19↔42) tetap DRAF — tidak disentuh ronde ini.

**C11 (§9A 215) — QS 50 Qaf, `qafIslahi`, 7 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 7, PDF hlm. 434–435, cetak hlm. 434–435, "Analysis of the Discourse", dibaca penuh (53 baris ekstrak, baris 9–61 `qs50.txt`). Tema: keagungan Qur'an → tanda langit-bumi → umat sombong dihancurkan → Ilmu/Penciptaan Allah → gambaran Kiamat → peringatan jangan bangga kuasa → penutup sabar/salat. Status kini: QS 50 punya model `qaf` live (tripartit Farrin App. A, TERVALIDASI; RING_FOR_SURAH[50] = `qaf`) — **usulan ini HANYA tambahan**. Pasangan: tidak ada kalimat pasangan eksplisit (hanya penanda awal kelompok keenam). Observasi (bukan putusan): batas tripartit Farrin (15/16, 35/36) sama persis dengan batas tafsir Section I/II/III Islahi — tetapi pembagian Analysis Islahi (7 bagian) berbeda dari tripartit itu; tidak ada klaim kesesuaian skema.

### Tim D — Jilid 8 & 9 (QS 52–54, 56, 70, 87, 88)

**D1 (§9A 216) — QS 52 at-Tur, `turIslahi`, 3 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 8, PDF hlm. 9–10, cetak hlm. 9–10, "Analysis of the Discourse", dibaca penuh (40 baris ekstrak Analysis). Tema: ancaman keras bagi Quraisy (1–16) → nikmat mukmin (17–28) → hiburan bagi Nabi (29–49). Status kini: QS 52 punya model `tur` (tripartit Farrin 2014 App. A, TERVALIDASI); ini model tambahan. Pasangan: 52↔53 (L1, lihat D2). Tanpa koreksi label.

**D2 (§9A 217) — QS 53 an-Najm, `najmIslahi`, 5 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 8, PDF hlm. 39–41, cetak hlm. 39–41, "Analysis of the Discourse", dibaca penuh (84 baris ekstrak Analysis). Tema: Qur'an bukan karya dukun/penyair (1–18) → berhala palsu (19–28) → hiburan berpaling dari pengejar dunia (29–32) → celaan atas yang kikir berinfak (33–55) → penutup kembali ke awal (56–62). Status kini: QS 53 punya model `najm` (tripartit Farrin 2014 App. A, TERVALIDASI); ini model tambahan. Pasangan: 52↔53 (L1). Caveat: judul tafsir Section III (31–53) dan Section IV (56–62) menyisakan ay. 54–55 tanpa judul bagian tersendiri (dibahas di akhir teks Section III, PDF hlm. 71) — tidak memengaruhi Analysis (33–55) yang eksplisit dan mengubin.

**D3 (§9A 218) — QS 54 al-Qamar, `qamarIslahi`, 3 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 8, PDF hlm. 77–78, cetak hlm. 77–78, "Analysis of the Discourse", dibaca penuh (40 baris ekstrak Analysis). Tema: Nabi diyakinkan (1–8) → pelajaran dari nasib kaum Nuh, 'Ad, Tsamud, Lut, Fir'aun (9–42) → peringatan Quraisy (43–55). Status kini: QS 54 punya model `qamar` (tripartit Farrin 2014, TERVALIDASI); ini model tambahan. Pasangan: tidak ada kalimat pasangan eksplisit di bagian yang dibaca. Caveat: judul tafsir "Section III" tertulis dua kali (18–42, lalu 49–55); ay. 43–48 tanpa judul bagian tersendiri — tidak memengaruhi Analysis (43–55).

**D4 (§9A 219) — QS 56 al-Waqi'ah, `waqiahIslahi`, 6 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 8, PDF hlm. 135–136, cetak hlm. 135–136, "Analysis of the Discourse", dibaca penuh (72 baris ekstrak Analysis). Tema: Kiamat pasti (1–10) → sābiqūn (11–26) → aṣḥāb al-yamīn (27–40) → aṣḥāb asy-syimāl (41–48) → peringatan bagi Quraisy sombong (49–74) → penutup kedudukan Qur'an (75–96). Status kini: QS 56 punya model `waqiah` (tripartit Farrin 2014 App. A, TERVALIDASI); ini model tambahan. Pasangan: 56–57 IS pasangan eksplisit (Fase 3); QS 56 menyebut pembahasan QS 50 s.d. 55 dirangkumnya. Tanpa koreksi label.

**D5 (§9A 220) — QS 70 al-Ma'arij, `maarijIslahi`, 4 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 8, PDF hlm. 463–464, cetak hlm. 463–464, "Analysis of the Discourse", dibaca penuh (46 baris ekstrak Analysis). Tema: teguran bagi yang mengganggu Nabi (1–7) → gambaran Kiamat (8–18) → tabiat manusia gelisah/mengeluh (19–35) → keheranan atas yang berkerumun mendesak Nabi (36–44). Status kini: QS 70 punya model `maarij` (linear DRAF) dan `maarijHO` (cincin DRAF); ini model tambahan. **Caveat penting: rentang D5 IDENTIK dengan model linear DRAF `maarij` yang ada (1–7 / 8–18 / 19–35 / 36–44)** — nilai tambahnya hanya atribusi primer (Islahi) vs konvergensi QA+AyahGuide+Corpus Coranicum pada model lama. Bila pengguna menolak karena duplikasi segmen, D5 gugur tanpa kehilangan apa pun (hero 199, hijau 134). Pasangan: 69↔70 (L1; QS 69 menyebut QS 70 pasangannya — Gelombang 7 B31). Tanpa koreksi label.

**D6 (§9A 221) — QS 87 al-A'la, `alaIslahi`, 5 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 9, PDF hlm. 243–244, cetak hlm. 1–2 (paginasi per-surah), "Analysis of the Discourse" ("Following is the sequence of the discourse of the sūrah:"), dibaca penuh (29 baris ekstrak Analysis). Tema: perintah bertasbih (1–5) → kabar gembira hukum yang sama bagi Nabi (6–8) → jangan kejar yang keras kepala (9–13) → yang menyucikan diri beruntung (14–15) → teguran mendahulukan dunia (16–19). Status kini: QS 87 punya model `ala` (tripartit Farrin 2020, TERVALIDASI) dan varian `alaCuypers` (atribusi TERVALIDASI, skema DRAF, §9A 91); ini model tambahan — `alaIslahi` berbeda dari `alaCuypers`. Pasangan: 87↔88 (L1). Tanpa koreksi label.

**D7 (§9A 222) — QS 88 al-Ghasyiyah, `ghashiyahIslahi`, 4 bagian — TERVALIDASI (atribusi).**
Bukti: Saleem, Vol. 9, PDF hlm. 255–256, cetak hlm. 1–2 (paginasi per-surah), "Analysis of the Discourse", dibaca penuh (25 baris ekstrak Analysis). Tema: nasib yang hidup dengan sama (1–6) → keberhasilan yang hidup sambil beramal (7–16) → tanda dunia (unta, langit, 17–20) → Nabi diyakinkan (21–26). Status kini: QS 88 punya model `ghashiyah` (tripartit Farrin 2020, TERVALIDASI); ini model tambahan. Tripartit Farrin (A 1–16 / B 17–20 / A′ 21–26) vs Islahi: bagian 3–4 Islahi (17–20 / 21–26) sama persis dengan B/A′ Farrin; bagian 1–2 Islahi (1–6 / 7–16) membelah A Farrin (1–16). Pasangan: 87↔88 (L1). Caveat: kelompok terjemahan membagi 1–7 / 8–16, sedangkan Analysis 1–6 / 7–16 (ay. 7 di batas) — label Analysis dipertahankan apa adanya; kedua pembagian mengubin 26 ayat. Erratum sitasi di pendahuluan QS 88: "(97:8)" seharusnya **87:9** — lihat §6.

## §4. Putusan-dalam-putusan (bagian dari persetujuan batch)

Tujuh butir. Menyetujui batch berarti menyetujui ketujuhnya; menolak satu menggugurkan butirnya — kecuali A1 (demoting, bukan gugur) dan B1 (alternatif batas tersedia).

### 4.1 A1 (QS 2) — edisi sumber: Kayani, bukan Saleem (BUKAN koreksi label)
Seluruh model Islahi Gelombang 6–8 memakai edisi Saleem; A1 memakai *Pondering over the Qur'ān* (terj. Kayani). Pembagiannya adalah analisis Islahi sendiri, dibaca penuh, mengubin 286 — tetapi saksi atripsinya beda penerjemah. **Bila pengguna menerima Kayani sebagai saksi atribusi Islahi: A1 masuk TERVALIDASI (atribusi). Bila menolak: A1 masuk sebagai DRAF sampai Vol. 1 edisi Saleem dibaca** (bukan gugur sepenuhnya — rentangnya tetap Islahi, hanya saksinya yang ditahan). Varian angka: hero tetap 200, hijau 134, DRAF 64.

### 4.2 B1 (QS 10) — label "(59-70)" tertulis dua kali → 59–66 + 67–70
Tanpa koreksi jumlahnya 121 ≠ 109. Bukti isi ayat per kalimat berurutan: paragraf pertama memetakan 59→66 (halal-haram atas nikmat 59–60; jaminan bagi Nabi/sahabat 61; wali Allah 62–64; "Honour is for God alone" 65; "only worship their speculations" 66); paragraf kedua memetakan 67→70 (malam-siang 67; "whatever is in the heavens and the earth belongs to Him" 68; "stern punishment" 69–70). Bukti ubin: hanya dengan pembelahan di 66|67 (atau 65|66) totalnya 109. Kejujuran: judul tafsir NETRAL (keduanya Section V 37–70) — koreksi ini bersandar pada isi ayat + aritmetik ubin, bukan judul tafsir seperti pola Gelombang 8. **Alternatif:** pembelahan 65|66 (59–65 + 66–70) juga mengubin 109 dan didukung pengelompokan terjemahan Islahi sendiri (59-60), (61-65), (66-70), Vol. 4 PDF hlm. 40–41. Bila pengguna memilih alternatif, B1 tetap berdiri dengan batas bergeser; bila menolak kedua pembelahan, B1 gugur.

### 4.3 B2 (QS 11) — label "(101-123)" → 100–123
Tanpa koreksi jumlahnya 122 ≠ 123. Bukti isi: 11:100 ("That is from the news of the cities…") adalah ayat ringkasan berita kota-kota — bagian refleksi penutup, bukan kisah Lut/Syu'aib sebelumnya. Bukti judul tafsir: "Section III: Verses (100-123)" (Vol. 4, PDF hlm. 129). Bila ditolak, B2 gugur.

### 4.4 B7 (QS 17) — label "(22-29)" → 22–39
Tanpa koreksi jumlahnya 101 ≠ 111. Bukti isi: 17:30–39 melanjutkan daftar perintah yang sama ("ten commandments" yang disebut paragraf itu): rezeki (30), jangan bunuh anak (31), jangan dekati zina (32), jangan bunuh jiwa (33), harta yatim (34), takaran (35), ilmu (36), kesombongan (37–38), "This is of what your Lord has revealed to you of wisdom" (39). Bukti judul tafsir: "Section IV (Verses 22-39)" (Vol. 4, PDF hlm. 387). Bila ditolak, B7 gugur.

### 4.5 C2 (QS 31) — label "(9-12)" → 12–19
Label tertulis tumpang tindih 9–11 dengan bagian 1 (1–11); ay. 13–19 tak tercakup. Bukti isi: 31:11 penutup bagian 1; 31:12 "Kami beri Luqman hikmah" awal nasihat; 31:19 akhir nasihat. Bukti judul tafsir: "Section II: Verses (12-19)" (PDF hlm. 51). Bila ditolak, C2 gugur (QS 31 tetap tanpa model Islahi).

### 4.6 C4 (QS 36) — label "(23-44)" → 33–44
Label tertulis tumpang tindih 23–32 dengan bagian 2 (13–32). Bukti isi: 36:32 penutup kisah kota; 36:33 "tanda bagi mereka: bumi yang mati Kami hidupkan" awal tanda alam. Bukti judul tafsir: "Section III: Verses (33-50)" (PDF hlm. 345). Bila ditolak, C4 gugur.

### 4.7 C6 (QS 38) — label "(17-29)" → 27–29
Label tertulis duplikat awal label bagian 3 (17–26); ay. 17–26 tercakup dua kali. Bukti isi: 38:26 penutup bagian Dawud; 38:27 "Kami tidak menciptakan langit dan bumi dengan sia-sia" awal peringatan; 38:29 Kitab untuk ditadabburi. Bukti judul tafsir: "Section II: Verses (17-29)" (PDF hlm. 440). Bila ditolak, C6 gugur (QS 38 tetap hanya dengan model Neuwirth).

## §5. Terblokir (tanpa usulan)

### 5.1 QS 1 al-Fatihah — Vol. 1 parsial (Tim A §5.1)
Analysis tidak ada di berkas Vol. 1: berkas hanya memuat cetak hlm. 60–158; bagian pembuka QS 1 (cetak hlm. <60, tempat Overview/Analysis QS 1 bila ada) tidak ada; di hlm. 60–88 yang ada hanya tafsir basmalah, tafsir ay. 1–7, dan esai "AN INTRODUCTION TO THE QUR'ĀN" (cetak hlm. 85–87) — tidak ada pembagian bernomor ayat untuk QS 1. Rute: (a) Vol. 1 edisi Saleem (QS 1–2) berlapis-teks dari item archive.org yang sama, bila ada; atau (b) Vol. 1 Kayani lengkap (cetak hlm. 1–59+) — keduanya butuh berkas baru/unduhan, di luar mandat ronde ini. JANGAN menurunkan rentang dari prosa esai — esai itu tidak memberi pembagian ayat. Model live `fatihah` tidak berubah.

### 5.2 QS 9 at-Tawbah — tidak ada di Vol. 3 (Tim A §5.2)
Surah tidak ada di berkas Vol. 3: isi teks berakhir di akhir QS 8 (PDF hlm. 401); PDF hlm. 402–511 kosong — tanpa teks DAN tanpa gambar (verifikasi ganda `pdftotext` + `pdfimages`). Verifikasi koordinator: 12 kemunculan "Tawbah" di `vol3.txt` semuanya rujukan silang di dalam teks QS 6–8 (mis. "In Sūrah al-Tawbah, an ultimatum is sounded…", "verse 123 of Sūrah al-Tawbah") — bukan bab QS 9; halaman non-kosong terakhir adalah PDF hlm. 401 "Tadabbur e Quran – Vol.3: Anfāl (8)". Rute: Vol. 3 lengkap (dengan QS 9) dari item archive.org yang sama, atau Vol. 3 edisi Saleem dari sumber lain — butuh berkas baru/unduhan, di luar mandat ronde ini. Model live `taubah` tidak berubah.

### 5.3 QS 12 Yusuf — Analysis tidak bernomor ayat (Tim B §5, B3)
Sumber: Vol. 4, PDF hlm. 144–145, cetak 4–5, 76 baris ekstrak (baris 14–89 `qs12.txt`). Yang ada: prosa pendahuluan (maksud kisah Yusuf, ringkasan 12:90) + "The Anecdote of Joseph: Some aspect that make it the Best Anecdote" (5 poin mengapa kisah ini yang terbaik). Tidak ada satu pun label "Verses (x-y)" di Analysis; diverifikasi dengan grep seluruh PDF hlm. 144–205. **Verifikasi koordinator — pertanyaan "Best Anecdote" TERJAWAB:** frasa itu terkonfirmasi di berkas yang benar (`w9-scratch/vol4.txt`, baris 7849–7860 — QS 12 ada di Vol. 4, bukan Vol. 5; grep awal koordinator salah berkas): "It has been called 'the best anecdote.'" dan judul "The Anecdote of Joseph: Some aspect that make it the Best Anecdote". Kesimpulan terblokir tidak berubah — prosa + 5 poin bukan pembagian bernomor ayat. Yang TIDAK dilakukan: judul bagian tafsir QS 12 (I 1–6, II 7–22, III 23–34, IV 35–53, V 54–101, VI 102–111) memang mengubin 111 — tetapi itu judul bagian tafsir, BUKAN partisi Analysis; menurunkannya menjadi model akan melanggar larangan brief. Rute: putusan pengguna — (a) terima judul bagian tafsir sebagai pembagian (TIDAK direkomendasikan: bukan partisi Analysis Islahi); atau (b) periksa naskah Urdu asli (tidak tersedia lokal; penambahan ILL dilarang gelombang ini). Model Qureshi 2017 tetap model utama QS 12.

### 5.4 QS 55 ar-Rahman — tanpa bagian Analysis; LEAD tiga bagian tafsir (Tim D §4)
Sumber: Saleem, Vol. 8, PDF hlm. 105–110 (pendahuluan), cetak hlm. 105–110. **Tidak ada judul "Analysis…" di surah ini** — pindaian seluruh rentang QS 55 (PDF hlm. 105–134) menemukan 0 kemunculan "Analysis" dan 0 "Verses (…)" di luar judul-judul bagian tafsir. Yang ada: pendahuluan "Tone of the Sūrah and its Relationship with the Previous one" (hlm. 105–106), "Some Difficulties of this Sūrah" (hlm. 106–107, soal kata *ālā'* dan alamat ayat berulang), lalu prosa koherensi (hlm. 109–110) yang menguraikan urutan topik TANPA nomor ayat, lalu "Text and Translation" dengan tiga judul bagian tafsir: **Section I (Verses 1-30)** (hlm. 110), **Section II (Verses 31-45)** (hlm. 122), **Section III (Verses 46-78)** (hlm. 126). Verifikasi koordinator: bagian QS 55 di `vol8.txt` (baris 4781) memang dibuka "Tone of the Sūrah and its Relationship with the Previous one" — prosa, tanpa judul Analysis. Tiga bagian tafsir itu mengubin 78 ayat (30+15+33 = 78) dan pembagiannya bermakna (1–30 tanda penciptaan/keadilan; 31–45 hisab/neraka; 46–78 dua surga). **Namun ini BUKAN pembagian Analysis Islahi** — melainkan judul bagian tafsir; metode sapu Gelombang 6–8 hanya mengusulkan model dari bagian Analysis. **LEAD untuk putusan pengguna (bukan usulan):** bila pengguna memutuskan secara eksplisit bahwa tiga bagian tafsir Islahi sendiri (1–30 / 31–45 / 46–78) cukup sebagai sumber model sekuensial, maka `rahmanIslahi` (kunci 0× di standar maupun prototipe) dapat diajukan pada gelombang berikut. Sampai putusan itu ada, QS 55 tetap dengan model `rahman` (tripartit Farrin 2014, TERVALIDASI) dan TIDAK ada usulan model baru. Catatan hubungan: QS 55 tidak menulis "counterpart"; yang ada kesinambungan motif pengulangan (*fa-bi-ayyi ālā'i rabbikumā tukadhdhibān* menjawab *fa-hal min muddakir* QS 54).

### 5.5 QS 101 al-Qari'ah — tanpa bagian Analysis (Tim D §4)
Sumber: Saleem, Vol. 9, PDF hlm. 390–394, cetak hlm. 1–5. **Tidak ada judul "Analysis…"** — pindaian seluruh rentang QS 101 (PDF hlm. 390–394) menemukan 0 kemunculan "Analysis" dan 0 "Verses (…)" di luar kelompok terjemahan. Yang ada: "Central Theme" (hlm. 390, prosa) lalu "Text and Translation" dan "Explanation" per ayat. Kelompok terjemahan (1-3) / (4-5) / (6-11) mengubin 11 ayat — tetapi itu pengelompokan penerjemah, BUKAN pembagian Analysis Islahi; preseden Gelombang 7 §4 secara eksplisit melarang memakai pengelompokan semacam itu sebagai model. Maka **tidak ada usulan `qariahIslahi`**; kunci `qariahIslahi` tetap 0×. Model utama `qariah` (cermin Cuypers 2011, TERVALIDASI atribusi, §9A 1) tetap. Catatan pasangan: QS 102 menyatakan "forms a pair with Sūrah Qāri'ah" (101↔102) — sudah dikenal (Gelombang 7 §4), bukan usulan baru.

### 5.6 23 surah terblokir — DIVERIFIKASI ULANG, 0 temuan (Tim D §5)
Metode ronde ini lebih kuat dari Gelombang 7 (yang memakai berkas `_djvu.txt` per surah dari item `tadabbur_eng`): tiap surah dibuka di PDF jilidnya (`islahi_tadabbur_al_quran`, Vol. 8/9), bagian pendahuluan ("Central Theme" / "Analysis")-nya DIBACA, dan SELURUH rentang surah dipindai programatik untuk pola "Verses (…)". **Hasil: kata "Verses" muncul 0× di ke-23 rentang surah** — tidak ada satu pun label "Verses (x-y)" di bagian Analysis/pendahuluan mana pun. Satu-satunya pola "(x-y)" yang ditemukan adalah kelompok paragraf terjemahan "(1-3)", "(4-5)", dst. di bawah "Text and Translation" (mis. QS 68: (1-7)/(8-16)/(17-33)/(34-41)/(42-43)/(44-45)/(46-50)/(51-52); QS 71: (1-4)/(5-12)/(13-20)/(21-24)/(26-28); QS 93: (1-5)/(6-8)/(9-11)) — pengelompokan penerjemah, BUKAN pembagian Analysis (preseden Gelombang 7 §4), dan sengaja TIDAK dipakai. **Temuan: 0 — tidak ada pembagian bernomor ayat yang terlewat oleh Gelombang 7. Status terblokir ke-23 surah DIKONFIRMASI.**

| Surah | PDF (jilid) | Yang ditemukan di Analysis/pendahuluan |
|---|---|---|
| QS 68 al-Qalam | Vol. 8, hlm. 419–421 | "Relationship with the Previous Sūrah and Analysis of the Discourse": 3 paragraf prosa (perbandingan Nabi vs pimpinan Quraisy; perumpamaan pemilik kebun; bantahan + kesabaran seperti Yunus) — tanpa nomor ayat. Pasangan: "forms a pair with Sūrah al-Mulk" (67↔68) |
| QS 71 Nuh | Vol. 8, hlm. 485–486 | "Analysis of the Discourse" eksplisit: *"The sequence of the topics covered in the sūrah is very evident. For this reason, no analysis is required."* + fase dakwah Nuh, tanpa nomor ayat |
| QS 72 al-Jinn | Vol. 8, hlm. 505–506 | Judul "Central Theme, Relationship with Previous Sūrah and Analysis of the Discourse" tetapi isinya hanya tema + relasi, tanpa rentang. Pasangan: "counterpart of Sūrah Nūḥ" (71↔72) |
| QS 91 asy-Syams | Vol. 9, hlm. 300–302, cetak 1–3 | "Central Theme, Relationship … and Analysis of the Discourse": 3 gerakan prosa (sumpah/keselarasan alam → jiwa manusia → contoh Thamūd), tanpa nomor ayat |
| QS 93 aḍ-Ḍuḥā | Vol. 9, hlm. 322–323, cetak 1–2 | "Analysis of the Sūrah": 5 gerakan prosa ("Initially… After a delineation… He is then given glad tidings… After this… At the end…"), tanpa nomor ayat. Pasangan: "along with the succeeding one: Alam Nashrah form a pair" (93↔94) |
| QS 94 asy-Syarḥ | Vol. 9, hlm. 332–333, cetak 1–2 | "Analysis of the Sūrah's Meanings": 1 paragraf prosa, 3 gerakan, tanpa nomor ayat. Pasangan: "along with Sūrah Duḥā … forms a pair" (93↔94) |
| QS 95 at-Tīn | Vol. 9, hlm. 337–338, cetak 1–2 | "Central Theme, Relationship … and Sequence of Discourse": prosa, tanpa nomor ayat. Catatan kaki penerjemah (hlm. 337) — lihat §6 |
| QS 97 al-Qadr | Vol. 9, hlm. 361, cetak 1 | Hanya "Central Theme" (malam turunnya Qur'an), tanpa pembagian |
| QS 99 az-Zalzalah | Vol. 9, hlm. 377–378, cetak 1–2 | "Structure and Theme": prosa, tanpa nomor ayat |
| QS 100 al-'Ādiyāt | Vol. 9, hlm. 382–383, cetak 1–2 | "Subject Matter and its Sequence": prosa, tanpa nomor ayat. Subjek sama dengan QS 99 (bukan disebut pasangan) |
| QS 102 at-Takāthur | Vol. 9, hlm. 395–396, cetak 1–2 | Hanya "Central Theme", tanpa pembagian. Pasangan: "forms a pair with Sūrah Qāri'ah" (101↔102) |
| QS 103 al-'Aṣr | Vol. 9, hlm. 401–402, cetak 1–2 | "Central Theme, Relationship … and Sequence in the Subject Matter": prosa, tanpa nomor ayat |
| QS 104 al-Humazah | Vol. 9, hlm. 413, cetak 1 | Hanya "Central Theme", tanpa pembagian. Pasangan: "counterpart of Sūrah 'Aṣr" (103↔104) |
| QS 105 al-Fīl | Vol. 9, hlm. 419–420, cetak 1–2 | "Central Theme, Relationship … and Sequence of the Discourse": prosa, tanpa nomor ayat. Pasangan: "its dual counterpart, Sūrah Quraysh" (105↔106) |
| QS 106 Quraysh | Vol. 9, hlm. 430–431, cetak 1–2 | "Analysis of the Sūrah": 2 gerakan prosa ("First of all… Next…"), tanpa nomor ayat. Pasangan: "counterpart of the previous Sūrah Fīl" (105↔106) |
| QS 107 al-Mā'ūn | Vol. 9, hlm. 436–437, cetak 1–2 | Hanya "Relationship with Preceding and Succeeding Sūrahs" (pasangan Fīl+Quraysh → pasangan Mā'ūn+Kawthar), tanpa pembagian. Pasangan: 107↔108 |
| QS 108 al-Kawthar | Vol. 9, hlm. 442, cetak 1 | Hanya "Central Theme", tanpa pembagian. Pasangan QS 107 (lihat baris QS 107) |
| QS 109 al-Kāfirūn | Vol. 9, hlm. 451–452, cetak 1–2 | "Central Theme, Relationship … and Sequence in the Subject Matter": prosa, tanpa nomor ayat |
| QS 110 an-Naṣr | Vol. 9, hlm. 462–464, cetak 1–3 | Prosa tanpa judul bagian (dua pendapat waktu turun + hubungan hijrah–jihad–kemenangan), tanpa nomor ayat. Perhatian header: header berjalan PDF hlm. 463–469 tertulis "Sūrah Lahab" padahal isinya masih Naṣr (teks + terjemahan 3 ayat di hlm. 464, Explanation hlm. 465–469); bab Lahab baru mulai hlm. 470 |
| QS 111 al-Lahab | Vol. 9, hlm. 470–471, cetak 1–2 | "Central Theme …" berupa kutipan Farahi tentang tema + penempatan, tanpa nomor ayat |
| QS 112 al-Ikhlāṣ | Vol. 9, hlm. 482–483, cetak 1–2 | "Central Theme" + "Placement in the Qur'ān", tanpa pembagian. 113+114 "two sentinels" |
| QS 113 al-Falaq | Vol. 9, hlm. 489, cetak 1 | "Subject Matter and Relationship with the Previous Sūrah": mu'awwadhatayn sebagai "two sentinels guarding this treasure of monotheism", tanpa pembagian. Pasangan: 113↔114 |
| QS 114 an-Nās | Vol. 9, hlm. 500, cetak 1 | Hanya "Central Theme", tanpa pembagian. Pasangan: "counterpart of Sūrah Falaq" (113↔114) |

**Yang sengaja TIDAK dilakukan untuk ke-23 surah ini:** tidak ada rentang yang diturunkan dari urutan prosa (mis. QS 91: 1–6 / 7–10 / 11–15; QS 93: 1–2 / 3 / 4–5 / 6–8 / 9–11; QS 106: 1 / 2–3 / 4) dan tidak ada rentang yang diturunkan dari kelompok terjemahan — penurunan seperti itu adalah tafsiran lab atas prosa/pengelompokan penerjemah, bukan pembagian Islahi, dan akan melanggar disiplin "jangan mengada-ada rentang". Bila pengguna menginginkan model untuk surah-surah ini, jalurnya adalah putusan eksplisit pengguna atas penurunan dari prosa/bagian tafsir (seperti lead QS 55 di §5.4) — bukan putusan tim ini. **QS 91 — khusus:** verifikasi terblokirnya dilakukan seperti di atas — dan sesuai batas brief, TIDAK diusulkan apa pun untuk QS 91. Varian `shamsAlsulaimi` (DRAF, atribusi TERVALIDASI, §9A 187) tidak disentuh; model `shams` tetap DRAF.

## §6. Catatan lain (bukan usulan)

- **D5 (QS 70) — duplikasi segmen dengan model DRAF yang ada** (lihat §3/D5): rentang `maarijIslahi` identik dengan linear DRAF `maarij`. Nilai tambah hanya atribusi primer Islahi. Opsi tolak-tanpa-rugi tercatat di §4 (varian angka).
- **Erratum sitasi QS 88:** pendahuluan QS 88 (Vol. 9, PDF hlm. 255) merujuk motif QS 87 dengan sitasi "(97:8)": "the motif 'remind them if reminding them is beneficial,' (97:8) briefly referred to the previous sūrah is explained". Ayat itu adalah **87:9** (*fa-dhakkir in nafa'at adh-dhikrā*); QS 97 hanya punya 5 ayat, jadi "97:8" mustahil. Kekeliruan sitasi cetak (97↔87 tertukar) yang tidak memengaruhi rentang apa pun — dicatat agar lab tidak mengutip "(97:8)" bila suatu saat mengutip bagian itu. Bukan putusan-dalam-putusan.
- **QS 95 — observasi catatan kaki DITUTUP tanpa putusan (lanjutan §9A 187):** teks cetakan Vol. 9 PDF hlm. 337: "There seems to be an obvious omission here. As per Islahi's own scheme sūrahs 92 (Alam Nashrah*) and 93 (Duha) form a pair and not sūrahs 92 (Alam Nashrah*) and 94 (Layl). (Translator)" — angka-angka di dalamnya TERTUKAR: Alam Nashrah adalah QS 94 (bukan 92) dan Layl adalah QS 92 (bukan 94); maksudnya: pasangan Islahi adalah 94+93, bukan 94+92. Sama dengan observasi Gelombang 8 — dicatat apa adanya; tidak ada butir §9A baru untuk QS 95.
- **QS 8 — inkonsistensi penomoran bab** (lihat §3/A4): "third sūrah of the fourth chapter" vs pendahuluan Bab 2 (QS 6–9). Dicatat apa adanya; tidak memengaruhi rentang.
- **QS 110 — header berjalan "Sūrah Lahab"** pada PDF hlm. 463–469 padahal isinya masih Naṣr (lihat §5.6). Dicatat agar tidak salah mengutip halaman.
- **QS 38, observasi ay. 27–29:** bagian 4 Islahi (27–29) mencakup persis ayat-ayat yang dicatat DRAF pada model Neuwirth (§9A 57). Observasi arsip; tidak ada perubahan status yang diusulkan.
- **QS 50, observasi batas Farrin vs Islahi:** batas tripartit Farrin (15/16, 35/36) sama persis dengan batas tafsir Section I/II/III Islahi — tetapi pembagian Analysis Islahi (7 bagian) berbeda; tidak ada klaim kesesuaian skema.
- **Cacat penomoran judul tafsir (tidak memengaruhi ubin, tidak butuh putusan):** QS 6 "Section II" dua kali; QS 7 "Section VII" dua kali; QS 8 "Section V" dua kali; QS 37 "Section IV" terlewat; QS 41 "Section II" dua kali; QS 54 "Section III" dua kali; QS 30 dan QS 42 judul "Section I" tidak ditemukan dalam ekstraksi. Silang tafsir SEBAGIAN: QS 30 (potong batas 39/40 vs 45/46), QS 39 (potong 20/21 dan 63/64), QS 50 (potong 15/16 dalam Analysis 4), QS 53 (ay. 54–55 tanpa judul bagian tersendiri), QS 54 (ay. 43–48 tanpa judul bagian tersendiri), QS 88 (terjemahan 1–7/8–16 vs Analysis 1–6/7–16). Semua label Analysis eksplisit dan mengubin.
- **Tidak disentuh ronde ini (sesuai brief):** QS 3, 4 (Vol. 2 — bukan tugas ronde ini); QS 5, 15, 18, 19, 23, 28, 29, 32, 33, 34, 43–49, 51, 57, 58–67, 69, 73–76, 77–86, 89–92, 96, 98 (sudah punya model Islahi atau model utama TERVALIDASI); QS 29 tidak ada di set 9 jilid.

## §7. Verifikasi koordinator (independen dari tim)

1. **Nomor §9A:** `§9A 188` muncul 0× di `standar-korpus.md`; nomor terakhir 187; baseline hero 165 / hijau 100 / DRAF 63 (standar baris 731, "Hasil akhir gelombang 8").
2. **Pengubinan — dihitung ulang dari rentang di laporan tim** (skrip `/tmp/w9-verify.py`, vs jumlah ayat Tanzil): A 66 segmen/732 ayat (4/4 OK), B 136/1.352 (13/13 OK), C 78/804 (11/11 OK), D 30/351 (7/7 OK). **Total 310 segmen, 3.239 ayat, 35/35 OK.** Semua kontigu; tidak ada celah/tumpang. (Catatan: verifikasi ini menguji rentang yang dilaporkan tim, bukan membaca ulang tiap Analysis dari PDF — pembacaan primer tetap tanggung jawab tim; spot check butir 3–5 di bawah.)
3. **Spot check QS 9 (Tim A §5.2): TERKONFIRMASI.** 12 hit "Tawbah" di `vol3.txt` semuanya rujukan silang di teks QS 6–8; halaman non-kosong terakhir PDF hlm. 401 "Tadabbur e Quran – Vol.3: Anfāl (8)".
4. **Spot check QS 12 "Best Anecdote" (Tim B §5): TERKONFIRMASI — pertanyaan terbuka koordinator TERJAWAB.** Grep awal koordinator salah berkas (Vol. 5, QS 20–29). Di berkas yang benar (`w9-scratch/vol4.txt`, baris 7849–7860): "The purpose of the anecdote mentioned in Sūrah Yūsuf is no different… It has been called 'the best anecdote.'" + judul "The Anecdote of Joseph: Some aspect that make it the Best Anecdote". Kesimpulan terblokir (prosa, tanpa nomor ayat) tidak berubah.
5. **Spot check QS 55 (Tim D §4): TERKONFIRMASI.** Bagian QS 55 di `vol8.txt` (baris 4781) dibuka "Tone of the Sūrah and its Relationship with the Previous one" — prosa, tanpa judul "Analysis" di awal bagian.
6. **Spot check Vol. 1 / A1 (Tim A): TERKONFIRMASI di tingkat berkas.** `vol1.txt` hanya 20.514 byte, isinya hanya Foreword (tidak ada lapis teks di luar itu); judul lari "Tadabbur-i Qur'ān" + Foreword bertanggal 29 Ramadan 1400 / 12 Agustus 1980 konsisten dengan edisi Kayani. **Yang TIDAK diverifikasi ulang oleh koordinator:** pembacaan visual QS 2 sendiri (render 100 dpi + verifikasi 200 dpi per judul) — itu bersandar pada Tim A saja, satu pembaca tanpa lapis teks yang dapat di-`grep`. Kejujuran ini dicatat di laporan Tim A §9(b) dan di sini.
7. **PTIQ:** cek sekali ronde ini (2026-12-02 14:21 PST) — masih 0 balasan (lihat §0). Tidak ada email yang dikirim.
8. **Kunci baru:** kesembilan kunci Tim D = 0× di `standar-korpus.md` dan 0× di prototipe live (verifikasi Tim D §7); kunci-kunci Tim A–C tercatat 0× di standar dalam laporan masing-masing (§0/§1 tiap tim) — builder wajib memverifikasi ulang kunci dan jangkar live sebelum menerapkan (standar prosedur gelombang sebelumnya).
9. **Yang tidak diverifikasi ronde ini:** status terjemahan (`trans`) tiap usulan terhadap live — builder wajib menyatakan jujur di `modelNote` (pola Gelombang 6–8); status kini per surah diambil dari standar §9A + pembacaan judul/`mapStatus` live oleh tim — builder memverifikasi ulang sebelum menerapkan.

## §8. Dampak angka

| Skenario | Hero | Hijau (validated + validatedAttr) | DRAF | SEBAGIAN |
|---|---|---|---|---|
| Baseline (Gelombang 8) | 165 | 100 (50 + 50) | 63 | 2 |
| **Ke-35 disetujui apa adanya** | **200** | **135 (50 + 85)** | 63 | 2 |
| A1 didemosi ke DRAF (Kayani ditolak) | 200 | 134 (50 + 84) | 64 | 2 |
| Ke-6 koreksi label ditolak (B1, B2, B7, C2, C4, C6 gugur) | 194 | 129 (50 + 79) | 63 | 2 |
| Ke-6 koreksi ditolak + A1 DRAF | 194 | 128 (50 + 78) | 64 | 2 |
| Ke-6 koreksi ditolak + A1 DRAF + D5 ditolak (duplikasi) | 193 | 127 (50 + 77) | 64 | 2 |
| B1 pakai alternatif 65\|66 (bukan 66\|67) | 200 | 135 (50 + 85) | 63 | 2 |

RING_FOR_SURAH tidak berubah dalam semua skenario (76 kunci). Model Islahi tanpa tombol UI: 45 → 80 bila ke-35 disetujui (caveat §9A 142, perbaikan terpisah).

## §9. Batasan dan yang tidak dilakukan

- Proposal-only: tidak ada edit prototipe, tanpa push GitHub, tanpa email, tanpa Agent37, tanpa penambahan daftar ILL, tanpa live browser, tanpa unduhan baru (PDF sudah lokal; Vol. 1–9 di `hidden_files/islahi-pdfs/`).
- Tidak membaca naskah Urdu asli Islahi; yang dibaca adalah terjemahan Inggris (Saleem untuk 34 butir; Kayani untuk A1). Label TERVALIDASI (atribusi) di sini adalah atribusi dari edisi Inggris tersebut, bukan dari Urdu.
- Tidak membaca sumber sekunder untuk pembuktian skema (Farahi, Mir, Farrin, Cuypers, dan lain-lain) — usulan ini hanya bertumpu pada teks Islahi yang dibaca langsung.
- Tidak dipakai: AlQuranCloud/quran-uthmani; tidak ada salinan tatweel dari Quran.com; Arab (bila dikutip) hanya dari Tanzil — semua kutipan lain adalah terjemahan Inggris Islahi (Saleem/Kayani) dan rujukan nomor surah:ayat yang terverifikasi dari teks itu sendiri.
- Sumber gratis/legal saja: PDF lokal dari item archive.org yang sama dengan Gelombang 6–8.
- Keterbatasan yang dicatat jujur: (a) status terjemahan tiap usulan tidak diverifikasi dari live (§7.9); (b) QS 2 dibaca visual dari render PNG (bukan lapis teks) — satu pembaca, tanpa grep (§7.6); (c) koreksi QS 10 (§4.2) bersandar pada isi ayat + ubin, bukan pada judul tafsir (yang netral); alternatif 65|66 dicatat; (d) verifikasi §5.6 atas surah-surah pendek bertumpu pada pembacaan halaman pendahuluan + pindaian programatik seluruh rentang ("Verses" 0×) — bukan pembacaan kata-per-kata seluruh tafsir tiap surah; (e) ekstrak per-surah Tim C dibuat di `/tmp/w9c/` yang ephemeral dan sudah tidak dipertahankan — sumber primernya tetap PDF lokal dengan md5 dan halaman PDF yang tercatat, sehingga seluruh pembacaan dapat diulang persis; (f) "status kini" per surah diambil dari standar §9A + live oleh tim — builder memverifikasi ulang sebelum menerapkan.

## §10. Yang dibutuhkan dari pengguna

1. **Setujui / tolak batch 35 usulan (§9A 188–222)** — satu persetujuan batch, atau sebagian dengan pengecualian yang disebutkan.
2. **Putusan-dalam-putusan (§4):** (a) terima Kayani sebagai saksi atribusi untuk A1, atau demosi A1 ke DRAF; (b) untuk B1: batas 66|67 (usulan) atau 65|66 (alternatif); (c) enam koreksi label — terima atau gugur butirnya.
3. **Lead QS 55 (§5.4):** apakah tiga bagian tafsir Islahi (1–30 / 31–45 / 46–78) cukup sebagai sumber model sekuensial `rahmanIslahi` pada gelombang berikut — preseden metode baru, butuh putusan eksplisit (bukan bagian batch ini).
4. **PTIQ (bila masih belum dibalas s.d. 2026-12-04):** tindak lanjut ringan (kunjungan / WhatsApp pustakawan) — butuh putusan pengguna.
5. **Bukan bagian batch ini (jangan dicampur):** perbaikan tombol UI Islahi (§9A 142, tawaran widget 2026-12-02 09:49 PST masih belum dijawab); pengiriman ILL butir 12/13; putusan ILL QS 78–80 gabungan; Vol. 3 lengkap (QS 9) dan Vol. 1 Saleem (QS 1–2) — rute gelombang berikut.

**Gelombang 10 (antrian, setelah Gelombang 9):** Vol. 3 lengkap (QS 9) + Vol. 1 Saleem (QS 1–2) bila diperoleh; QS 55 bila preseden tafsir-title disetujui; QS 3, 4 (Vol. 2) belum disapu Islahi; QS 29 tidak ada di set 9 jilid; sisa Gelombang 9 bila ada yang ditolak/ditahan.
