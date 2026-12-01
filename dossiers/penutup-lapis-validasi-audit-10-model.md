# Audit Penutup Lapis Validasi — Batas Segmen Non-Poros 10 Model Baru Prototipe Geometri

**Tanggal:** 30 November 2026
**Auditor:** tim Muse (penutup lapis validasi)
**Ruang lingkup:** batas tiap segmen **non-poros** pada 10 model yang diterapkan ke prototipe
kemarin: QS 3, 4, 5, 8, 9, 13, 54, 55, 87, 88. Poros tiap model **di luar** ruang lingkup
audit ini (QS 4 poros DRAF dan QS 8 titik poros DRAF sudah dicatat sebelumnya dan tidak
diubah di sini).

## 0. Metode dan sumber

- **Batas prototipe** dibaca langsung dari berkas prototipe
  `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`, objek `RING_MODELS`
  (kunci `imran`, `nisa`, `maidah`, `anfal`, `taubah`, `rad`, `qamar`, `rahman`, `ala`,
  `ghashiyah`): tiap segmen diambil dari kolom `ref` dan `mapStatus` modelnya.
- **Batas menurut dossier** diambil dari
  `hidden_files/dossier-geometri-model-lain.md` §2.1–2.10 (sumber utama brief).
- **Batas menurut sumber primer** — dibaca langsung oleh auditor dalam audit ini:
  - Farrin 2014, buku (PDF di workspace): Bab 3 + Appendix A untuk QS 3 (A 1–30,
    B 31–63, C 64–99, D 100–109, C′ 110–117, B′ 118–179, A′ 180–200 — Bab 3 dan
    Appendix A **sepakat penuh**); Appendix A untuk QS 13 (A 1–17, B 18–29,
    A′ 30–43); Bab 6 untuk QS 54 (A 1–8, B 9–42, A′ 43–55; sub-B: Nuh 9–17,
    'Ad 18–22, Tsamud 23–32, Luth 33–40, Fir'aun 41–42) dan QS 55 (A 1–25,
    B 26–30, A′ 31–78; sub-A 1–2 / 3–13 / 14–25; sub-A′ 31–45 / 46–61 / 62–77 / 78).
  - Farrin 2016, *Al-Bayan* 14/1: 1–17 (teks penuh via Academia.edu, dibaca langsung):
    QS 4 A 1–42 (sub 1–14, 15–28, 29–42), B 43–104 (sub 43–57, 58–83, 84–104),
    C 105–115 (sub 105–109, 110–112, 113–115), B′ 116–126 (sub 116–121, 122, 123–126),
    A′ 127–176 (sub 127–135, 136–169, 170–176).
  - Farrin 2015, prosiding RBS hlm. 245–264 (teks penuh via Academia.edu, dibaca
    langsung, termasuk Appendix "Structural Summaries"): QS 8 A 1–29 (sub a 1–4,
    b 5–18, c 19, b′ 20–28, a′ 29), B 30–40 (sub a 30–35, b 36–37, a′ 38–40),
    A′ 41–75 (sub a 41, b 42–54, c 55–64, b′ 65–68, a′ 69–75); QS 9 A 1–37
    (a 1–6, b 7–19, c 20–22, b′ 23–35, a′ 36–37), B 38–57 (a 38–42, b 43–45,
    a′ 46–57), C 58–80 (a 58–60, b 61–66, c 67–72, b′ 73–74, a′ 75–80),
    B′ 81–99 (a 81–87, b 88–89, a′ 90–99), A′ 100–129 (a 100–106, b 107–115,
    c 116, b′ 117–118, a′ 119–129).
  - Farrin 2020, *J. College of Sharia & Islamic Studies* 38/1, DOI
    10.29117/jcsis.2020.0258 (teks penuh via Academia.edu, dibaca langsung):
    QS 87 A 1–5, B 6–8, A′ 9–19 (cincin dalam A′: 9 / 10 / 11–13 / 14–15 / 16–19);
    QS 88 A 1–16 (sub 1–7, 8–16), B 17–20, A′ 21–26.
  - Cuypers QS 5 — buku *The Banquet* **belum dibaca langsung** (sesuai dossier):
    yang dibaca auditor adalah wawancara Alukah dengan Cuypers (sub-sekuens
    A1 1–11, A2 12–26, A3 27–40, A4 41–50, A5 51–71, B1 72–86, B2 87–108,
    B3 109–120) dan resensi Boisliveau, *JQS* 9/1 (2007): 119–123 (Seksi A 1–71,
    Seksi B 72–120). Pin-point poros 47–50 **tidak** ditemukan dalam kedua sumber
    sekunder ini (hanya A4 41–50) — lihat QS 5 di bawah.
- **Status audit:** COCOK = batas prototipe sama dengan dossier dan sumber primer;
  BEDA = berbeda dari keduanya; TIDAK TERBUKTI = klaim dossier tidak dapat dikonfirmasi
  dari sumber primer yang berhasil dibaca auditor (bukan berarti salah — berarti belum
  terbukti).
- **Catatan struktural umum (berlaku untuk semua model):** prototipe hanya menampilkan
  segmen **tingkat atas** sebagai segmen yang dapat diklik. Sub-batas (sub-cincin QS 8/9,
  tripartit tiap seksi QS 4, sub-B QS 54, sub-A/A′ QS 55, cincin dalam A′ QS 87,
  sub-sekuens QS 5) **tidak** ditampilkan sebagai segmen terpisah; sebagian hanya disebut
  dalam prosa catatan model. Sub-batas itu sendiri — sejauh tertulis di dossier — semuanya
  COCOK dengan sumber primer (lihat tabel "Sub-batas" tiap model). Ini celah kelengkapan
  tampilan, bukan kesalahan batas; rekomendasi umum: tampilkan sub-batas sebagai
  sub-segmen di panel detail, atau cantumkan eksplisit bahwa sub-struktur belum ditampilkan.
- Teks Arab memakai Tanzil v1.1; terjemahan Kemenag 2019 Redaksi B (aturan lab, tidak
  diaudit ulang di sini). Tidak ada nomor halaman yang dikarang dalam berkas ini.

## 1. Ringkasan hasil

| # | Surah | Segmen non-poros tingkat atas | COCOK | BEDA | Putusan |
|---|---|---|---|---|---|
| 1 | QS 3 Ali 'Imran | 6 | 1 | 5 | **KOREKSI + turunkan status ke DRAF sampai dikoreksi** |
| 2 | QS 9 At-Taubah | 4 | 4 | 0 | Lolos — pertahankan |
| 3 | QS 4 An-Nisa' | 4 | 2 | 2 | **KOREKSI batas B′/A′ + turunkan status ke DRAF sampai dikoreksi** |
| 4 | QS 8 Al-Anfal | 2 | 2 | 0 | Lolos — pertahankan |
| 5 | QS 54 Al-Qamar | 2 | 2 | 0 | Lolos — pertahankan |
| 6 | QS 55 Ar-Rahman | 2 | 2 | 0 | Lolos — pertahankan (versi buku Farrin 2014, bukan skema populer 11 bagian) |
| 7 | QS 13 Ar-Ra'd | 2 | 2 | 0 | Lolos — pertahankan |
| 8 | QS 87 Al-A'la | 2 | 2 | 0 | Lolos — pertahankan |
| 9 | QS 88 Al-Ghashiyah | 2 | 2 | 0 | Lolos — pertahankan |
| 10 | QS 5 Al-Ma'idah | 2 | 2 | 0 | Lolos **sebagai DRAF** — pertahankan DRAF; pin-point poros 47–50 TIDAK TERBUKTI dari sumber yang dibaca |
| **Total** | | **26** | **19** | **7** | |

**Yang lolos audit (8 model):** QS 9, 8, 54, 55, 13, 87, 88 (tujuh model TERVALIDASI),
ditambah QS 5 sebagai model DRAF.
**Yang harus dikoreksi (2 model):** QS 3 (5 dari 6 batas non-poros salah) dan QS 4
(batas B′/A′ salah — geser 23 ayat).
**Yang harus diturunkan statusnya ke DRAF sampai dikoreksi (2 model):** QS 3 (saat ini
`mapStatus: "validated"` — klaim itu kini terbukti salah untuk 5/6 batas) dan QS 4
(saat ini `mapStatus: "scheme"` — "skema TERVALIDASI" — klaim itu salah untuk B′/A′).

---

## 2. QS 3 — Ali 'Imran (200 ayat), 7 segmen — KOREKSI

Sumber: Farrin 2014, Bab 3 (prosa) **dan** Appendix A — keduanya sepakat penuh.
`mapStatus` prototipe: `"validated"`.

| Segmen | Batas di prototipe | Batas menurut dossier | Batas menurut sumber primer | Status | Rekomendasi |
|---|---|---|---|---|---|
| A | 3:1–32 | 1–30 | A (1–30), Bab 3 + App. A | **BEDA** | Koreksi ke **1–30** |
| B | 3:33–63 | 31–63 | B (31–63), Bab 3 + App. A | **BEDA** | Koreksi ke **31–63** |
| C | 3:64–99 | 64–99 | C (64–99), Bab 3 + App. A | COCOK | Pertahankan |
| D (poros) | 3:100–109 | 100–109 | D (100–109) | — (di luar ruang lingkup) | — |
| C′ | 3:110–120 | 110–117 | C′ (110–17), Bab 3 + App. A | **BEDA** | Koreksi ke **110–117** |
| B′ | 3:121–175 | 118–179 | B′ (118–79), Bab 3 + App. A | **BEDA** | Koreksi ke **118–179** |
| A′ | 3:176–200 | 180–200 | A′ (180–200), Bab 3 + App. A | **BEDA** | Koreksi ke **180–200** |

**Bukti tambahan dari dalam prototipe sendiri:** teks terjemahan segmen A prototipe
menyebut "(26–32)" sebagai penutup A, dan teks C′ menyebut ayat 118–120 sebagai isi
C′ — keduanya konsisten dengan batas prototipe yang salah, bukan dengan Farrin.
Tidak ada sumber Farrin (Bab 3 maupun Appendix A) yang memberi batas 1–32 / 33–63 /
110–120 / 121–175 / 176–200; pola gesernya sistematis (A diperpanjang 2 ayat di ujung,
C′ diperpanjang 3 ayat, B′/A′ bergeser), sehingga ini kesalahan pembangun, bukan varian
sumber lain yang tercatat di dossier.
**Rekomendasi:** koreksi kelima batas ke batas Farrin di atas; **turunkan `mapStatus`
model ini ke DRAF sampai koreksi diterapkan dan diverifikasi ulang** — label
"TERVALIDASI" saat ini tidak benar untuk model ini.

## 3. QS 9 — At-Taubah (129 ayat), 5 segmen + sub-cincin — LOLOS

Sumber: Farrin 2015, prosiding RBS (teks penuh + Appendix, dibaca langsung).
`mapStatus` prototipe: `"validated"`.

| Segmen | Batas di prototipe | Batas menurut dossier | Batas menurut sumber primer | Status | Rekomendasi |
|---|---|---|---|---|---|
| A | 9:1–37 | 1–37 | A 1–37 | COCOK | Pertahankan |
| B | 9:38–57 | 38–57 | B 38–57 | COCOK | Pertahankan |
| C (poros) | 9:58–80 | 58–80 | C 58–80 | — (di luar ruang lingkup) | — |
| B′ | 9:81–99 | 81–99 | B′ 81–99 | COCOK | Pertahankan |
| A′ | 9:100–129 | 100–129 | A′ 100–129 | COCOK | Pertahankan |

**Sub-batas (tidak ditampilkan sebagai segmen di prototipe; semua COCOK dengan
Appendix Farrin 2015):** A = a 1–6, b 7–19, c 20–22, b′ 23–35, a′ 36–37;
B = a 38–42, b 43–45, a′ 46–57; B′ = a 81–87, b 88–89, a′ 90–99;
A′ = a 100–106, b 107–115, c 116, b′ 117–118, a′ 119–129. (Sub C: a 58–60,
b 61–66, c 67–72, b′ 73–74, a′ 75–80 — inti poros 67–72 terkonfirmasi dari Appendix;
porosnya sendiri di luar ruang lingkup audit ini.)
**Rekomendasi:** pertahankan status TERVALIDASI. Pertimbangkan menampilkan sub-cincin
di panel detail (lihat catatan umum §0).

## 4. QS 4 — An-Nisa' (176 ayat), 5 segmen — KOREKSI

Sumber: Farrin 2016, *Al-Bayan* 14/1 (teks penuh, dibaca langsung).
`mapStatus` prototipe: `"scheme"` (SEBAGIAN TERVALIDASI — skema TERVALIDASI, poros DRAF).

| Segmen | Batas di prototipe | Batas menurut dossier | Batas menurut sumber primer | Status | Rekomendasi |
|---|---|---|---|---|---|
| A | 4:1–42 | 1–42 | A (1–42) | COCOK | Pertahankan |
| B | 4:43–104 | 43–104 | B (43–104) | COCOK | Pertahankan |
| C (poros) | 4:105–115 | 105–115 | C (105–115) | — (di luar ruang lingkup; tetap DRAF) | — |
| B′ | 4:116–149 | 116–126 | B′ (116–126) | **BEDA** | Koreksi ke **116–126** |
| A′ | 4:150–176 | 127–176 | A′ (127–176) | **BEDA** | Koreksi ke **127–176** |

**Bukti bahwa batas prototipe salah (bukan varian sumber):**
- Farrin 2016, §2.4: "Section B′ (116–126): Islam vs. Polytheism"; §2.5:
  "Section A′ (127–176)". Tidak ada pembagian 116–149 / 150–176 dalam artikel itu.
- Farrin sendiri mencatat pembandingnya: Islahi membagi 1–43 / 44–126 / 127–176 dan
  Zahniser 1–43 / 44–70 / 71–104 / 105–126 / 127–176 — **keduanya** menempatkan
  batas B′/A′ di 126/127, sama seperti Farrin. Tidak satu pun sumber di dossier yang
  membelah di 149/150.
- Inkonsistensi internal: Farrin menempatkan ayat 4:148 "di tengah bagian" A′
  ("verse 148, in the center of this part" — bagian tengah A′ 136–169). Prototipe
  menempatkan 4:148 di dalam B′ (116–149). Tema segmen B′ prototipe ("keadilan saksi")
  pun merujuk 4:135, yang menurut Farrin termasuk A′.
- Farrin mempertahankan batas 42/43 (bukan 43/44 seperti Islahi/Zahniser) dengan alasan
  eksplisit — batas A/B prototipe (42/43) sudah benar dan COCOK.
**Sub-batas (tidak ditampilkan sebagai segmen di prototipe; semua COCOK dengan
Farrin 2016):** A = 1–14, 15–28, 29–42; B = 43–57, 58–83, 84–104;
B′ = 116–121, 122, 123–126; A′ = 127–135, 136–169, 170–176. (Sub C: 105–109,
110–112, 113–115 — poros, di luar ruang lingkup.)
**Rekomendasi:** koreksi B′ ke **116–126** dan A′ ke **127–176**; **turunkan `mapStatus`
ke DRAF sampai koreksi diterapkan dan diverifikasi ulang** — klaim "skema TERVALIDASI"
saat ini tidak benar untuk dua segmen ini.

## 5. QS 8 — Al-Anfal (75 ayat), 3 segmen + sub-cincin — LOLOS

Sumber: Farrin 2015, prosiding RBS (teks penuh + Appendix, dibaca langsung).
`mapStatus` prototipe: `"scheme"` (skema TERVALIDASI, titik poros DRAF).

| Segmen | Batas di prototipe | Batas menurut dossier | Batas menurut sumber primer | Status | Rekomendasi |
|---|---|---|---|---|---|
| A | 8:1–29 | 1–29 | A 1–29 | COCOK | Pertahankan |
| B (poros) | 8:30–40 | 30–40 | B 30–40 | — (di luar ruang lingkup; titik poros DRAF tetap) | — |
| A′ | 8:41–75 | 41–75 | A′ 41–75 | COCOK | Pertahankan |

**Sub-batas (tidak ditampilkan sebagai segmen di prototipe; semua COCOK dengan
Appendix Farrin 2015):** A = a 1–4, b 5–18, c 19, b′ 20–28, a′ 29;
A′ = a 41, b 42–54, c 55–64, b′ 65–68, a′ 69–75. (Sub B: a 30–35, b 36–37,
a′ 38–40 — sub-poros b 36–37 terkonfirmasi sebagai isi Appendix; titik porosnya
sendiri tetap DRAF sesuai catatan dossier, di luar ruang lingkup audit ini.)
**Rekomendasi:** pertahankan status. Pertimbangkan menampilkan sub-cincin di panel detail.

## 6. QS 54 — Al-Qamar (55 ayat), 3 segmen, poros bercincin — LOLOS

Sumber: Farrin 2014, Bab 6 (dibaca langsung). `mapStatus` prototipe: `"validated"`.

| Segmen | Batas di prototipe | Batas menurut dossier | Batas menurut sumber primer | Status | Rekomendasi |
|---|---|---|---|---|---|
| A | 54:1–8 | 1–8 | A (1–8), Bab 6 | COCOK | Pertahankan |
| B (poros) | 54:9–42 | 9–42 | B (9–42), Bab 6 | — (di luar ruang lingkup) | — |
| A′ | 54:43–55 | 43–55 | A′ (43–55), Bab 6 | COCOK | Pertahankan |

**Sub-batas poros B (tidak ditampilkan sebagai segmen di prototipe; semua COCOK
dengan Bab 6):** Nuh 9–17, 'Ad 18–22, Tsamud 23–32, Luth 33–40, Fir'aun 41–42.
**Rekomendasi:** pertahankan status TERVALIDASI. Pertimbangkan menampilkan cincin
lima kaum di dalam B di panel detail.

## 7. QS 55 — Ar-Rahman (78 ayat), 3 segmen — LOLOS

Sumber: Farrin 2014, Bab 6 (dibaca langsung). `mapStatus` prototipe: `"validated"`.
**Ini versi buku Farrin 2014 (A 1–25 / B 26–30 / A′ 31–78), bukan skema populer
11 bagian** — prototipe sudah benar memakai versi buku; jangan dicampur dengan skema
populer "6 cincin / 11 bagian" (dossier §2.6 dan §6).

| Segmen | Batas di prototipe | Batas menurut dossier | Batas menurut sumber primer | Status | Rekomendasi |
|---|---|---|---|---|---|
| A | 55:1–25 | 1–25 | A (1–25), Bab 6 | COCOK | Pertahankan |
| B (poros) | 55:26–30 | 26–30 | B (26–30), Bab 6 | — (di luar ruang lingkup) | — |
| A′ | 55:31–78 | 31–78 | A′ (31–78), Bab 6 | COCOK | Pertahankan |

**Sub-batas (tidak ditampilkan sebagai segmen di prototipe; semua COCOK dengan
Bab 6):** A = 1–2, 3–13, 14–25; A′ = 31–45, 46–61, 62–77, 78.
**Rekomendasi:** pertahankan status TERVALIDASI.

## 8. QS 13 — Ar-Ra'd (43 ayat), 3 segmen — LOLOS

Sumber: Farrin 2014, Appendix A (dibaca langsung). `mapStatus` prototipe: `"validated"`.

| Segmen | Batas di prototipe | Batas menurut dossier | Batas menurut sumber primer | Status | Rekomendasi |
|---|---|---|---|---|---|
| A | 13:1–17 | 1–17 | A (1–17), App. A | COCOK | Pertahankan |
| B (poros) | 13:18–29 | 18–29 | B (18–29), App. A | — (di luar ruang lingkup) | — |
| A′ | 13:30–43 | 30–43 | A′ (30–43), App. A | COCOK | Pertahankan |

**Rekomendasi:** pertahankan status TERVALIDASI.

## 9. QS 87 — Al-A'la (19 ayat), 3 segmen — LOLOS

Sumber: Farrin 2020, DOI 10.29117/jcsis.2020.0258 (teks penuh, dibaca langsung).
`mapStatus` prototipe: `"validated"`.

| Segmen | Batas di prototipe | Batas menurut dossier | Batas menurut sumber primer | Status | Rekomendasi |
|---|---|---|---|---|---|
| A | 87:1–5 | 1–5 | A 1–5 | COCOK | Pertahankan |
| B (poros) | 87:6–8 | 6–8 | B 6–8 | — (di luar ruang lingkup) | — |
| A′ | 87:9–19 | 9–19 | A′ 9–19 | COCOK | Pertahankan |

**Sub-batas (tidak ditampilkan sebagai segmen di prototipe; semua COCOK dengan
Farrin 2020):** cincin dalam A′ = 9 / 10 / 11–13 / 14–15 / 16–19.
**Rekomendasi:** pertahankan status TERVALIDASI. Pertimbangkan menampilkan cincin
dalam A′ di panel detail.

## 10. QS 88 — Al-Ghashiyah (26 ayat), 3 segmen — LOLOS

Sumber: Farrin 2020, artikel yang sama (teks penuh, dibaca langsung).
`mapStatus` prototipe: `"validated"`.

| Segmen | Batas di prototipe | Batas menurut dossier | Batas menurut sumber primer | Status | Rekomendasi |
|---|---|---|---|---|---|
| A | 88:1–16 | 1–16 | A 1–16 | COCOK | Pertahankan |
| B (poros) | 88:17–20 | 17–20 | B 17–20 | — (di luar ruang lingkup) | — |
| A′ | 88:21–26 | 21–26 | A′ 21–26 | COCOK | Pertahankan |

**Sub-batas (tidak ditampilkan sebagai segmen di prototipe; semua COCOK dengan
Farrin 2020):** A = 1–7, 8–16.
**Rekomendasi:** pertahankan status TERVALIDASI.

## 11. QS 5 — Al-Ma'idah (120 ayat), 2 seksi konsentris — LOLOS SEBAGAI DRAF

Sumber: Cuypers, *Le Festin* (2007) / *The Banquet* (2009) — **buku belum dibaca
langsung** (sesuai dossier §2.10); yang dibaca auditor: wawancara Alukah dengan
Cuypers dan resensi Boisliveau, *JQS* 9/1 (2007): 119–123. Prototipe sudah benar
berlabel DRAF kuat; audit ini tidak menaikkan statusnya.

| Segmen | Batas di prototipe | Batas menurut dossier | Batas menurut sumber sekunder yang dibaca | Status | Rekomendasi |
|---|---|---|---|---|---|
| A (Seksi A) | 5:1–71 | 1–71 | A 1–71 (Boisliveau; Alukah) | COCOK | Pertahankan (tetap DRAF) |
| A4 (poros) | 5:47–50 | 47–50 (di dalam A4 41–50) | A4 41–50 (Alukah); pin-point 47–50 **tidak ditemukan** di wawancara maupun resensi | **TIDAK TERBUKTI** (pin-pointnya; bukan BEDA) | Pertahankan DRAF; verifikasi pin-point 47–50 dari *The Banquet* sebelum menaikkan status apa pun |
| B (Seksi B) | 5:72–120 | 72–120 | B 72–120 (Boisliveau; Alukah) | COCOK | Pertahankan (tetap DRAF) |

**Sub-batas (tidak ditampilkan sebagai segmen di prototipe; semua COCOK dengan
wawancara Alukah):** A1 1–11, A2 12–26, A3 27–40, A4 41–50, A5 51–71;
B1 72–86, B2 87–108, B3 109–120.
**Rekomendasi:** pertahankan status DRAF (kuat). Jangan naikkan ke TERVALIDASI sebelum
*The Banquet* dibaca langsung dan batas A4/B1 (5:50/51) serta poros 5:47–50
diverifikasi dari buku — sesuai butir 1 daftar "yang masih belum terverifikasi" di
dossier-model-lain §7.

---

## 12. Daftar koreksi untuk pembangun prototipe (aksi)

1. **QS 3 — koreksi 5 batas:** A 1–32 → **1–30**; B 33–63 → **31–63**;
   C′ 110–120 → **110–117**; B′ 121–175 → **118–179**; A′ 176–200 → **180–200**.
   C 64–99 dan poros D 100–109 sudah benar. Turunkan `mapStatus` ke DRAF sampai
   koreksi terverifikasi.
2. **QS 4 — koreksi 2 batas:** B′ 116–149 → **116–126**; A′ 150–176 → **127–176**.
   A 1–42, B 43–104, dan poros C 105–115 sudah benar. Turunkan `mapStatus` ke DRAF
   sampai koreksi terverifikasi. Periksa juga teks tema B′ prototipe ("keadilan saksi")
   — isinya (4:135) termasuk A′ menurut Farrin, jadi teks itu ikut bergeser setelah
   batas dikoreksi.
3. **QS 3 — periksa teks jangkar/terjemahan segmen A dan C′:** keduanya saat ini
   mengutip rentang yang mengikuti batas yang salah (A menyebut 26–32; C′ menyebut
   118–120). Sesuaikan setelah batas dikoreksi.
4. **Semua model (opsional, bukan koreksi batas):** tampilkan sub-batas sebagai
   sub-segmen di panel detail — QS 9 (5 sub-cincin), QS 8 (3 sub-cincin), QS 4
   (tripartit tiap seksi), QS 54 (5 kaum di dalam B), QS 55 (sub-A dan sub-A′),
   QS 87 (cincin dalam A′), QS 88 (sub-A), QS 5 (A1–A5, B1–B3). Semua sub-batas ini
   sudah terverifikasi COCOK dalam audit ini; yang belum ada hanya tampilannya.
5. **QS 5 — jangan naikkan status** sebelum *The Banquet* dibaca langsung; pin-point
   poros 47–50 masih TIDAK TERBUKTI dari sumber yang berhasil dibaca.

## 13. Batasan audit ini

- Audit ini memeriksa **batas ayat** segmen non-poros, bukan kebenaran tafsir/isi
  skema (sesuai standar lab: TERVALIDASI = skema sebagaimana ditulis sumber primer
  yang dibaca langsung). Peringatan Sinai (2017) tetap berlaku untuk semua model.
- Poros tiap model tidak diaudit batasnya di sini (QS 4 poros DRAF dan QS 8 titik
  poros DRAF sudah dicatat sebelumnya).
- QS 5 hanya diaudit terhadap sumber sekunder (wawancara + resensi), karena
  monograf Cuypers belum dibaca langsung — sesuai status DRAF-nya.
- Teks Arab dan terjemahan per ayat tidak diaudit ulang di sini.
