# Laporan Penutup — Verifikasi Visual Diagram Heavenly Order QS 75 (al-Qiyamah)

**Dokumen penutup cek (parent) — BUKAN usulan putusan bernomor §9A.**
Penutupan utang verifikasi visual di inventaris-C §23 adalah putusan
tersendiri (§9A, butuh persetujuan pengguna) — dirumuskan Gelombang 6
dengan bukti laporan ini. Protokol: `validasi-otomatis-gelombang5-tim-E-ho-qs75-visual.md`.

**Tanggal baca:** Rabu 2026-12-02, 09:04–09:06 PST (17:04–17:06 UTC, terukur runtime).
**ID tugas browser:** `browser-task:304188cf-0d13-59ac-ac09-c415c2166ff0`
(cloud browser, Environment 1). Halaman dan diagram termuat tanpa reload;
fallback Substack TIDAK digunakan.

## (a) Bukti tersimpan

- PDF halaman: `workspace/.hatch-browser/outputs/browser-task:304188cf-0d13-59ac-ac09-c415c2166ff0/browser-page-20261202T170549.592405022Z-0.pdf` (444.752 byte).
- Tangkapan layar (seluruh halaman + diagram diperbesar, diagram kiri
  terverifikasi pada zoom 2×) diambil dan dilihat selama tugas, tetapi
  TIDAK tersimpan sebagai berkas terpisah — PDF di atas adalah bukti
  tersimpan.

## (b) Cara membaca (nuansa penting)

STRUCTURE VIEW di situs live adalah **diagram batang interaktif, bukan
gambar statis**; batang-batangnya sendiri tidak mencetak nomor ayat.
Rentang dibaca langsung dari diagram dengan membuka (EXPAND ALL) tiap
segmen di panel Quranic Text dan membaca nomor ayat bernomor yang
terkandung di setiap segmen — diverifikasi ayat per ayat, bukan dari
ingatan atau tabel yang diberikan.

## (c) Tabel transkripsi verbatim — Mirror Structure (struktur utama QS 75)

| Segmen | Rentang yang TERLIHAT | Tema/label yang terlihat |
|---|---|---|
| A | 1–6 | Denial of resurrection — oaths; does man think We won't reassemble him? He asks: 'When is the Day?' |
| B | 7–15 | The Day of Judgment — vision dazzled, moon darkened, sun and moon joined; no refuge; man a witness against himself |
| C | 16–19 | Do not rush the Quran — Allah will collect and recite it; it is His responsibility |
| C′ | 20–21 | You love to rush toward the immediate and leave off the Hereafter |
| B′ | 22–35 | The Day of Judgment — faces radiant, looking at their Master; faces contorted; death approaches, no doctor can help |
| A′ | 36–40 | Denial of resurrection — does man think he'll be left neglected? Created from sperm — is not that Creator able to give life again? |

- Panah pasangan cermin: tiap header segmen menampilkan "↔ A′", "↔ B′",
  "↔ C′", "↔ C", "↔ B", "↔ A"; mengeklik batang A membuka segmen A dan
  pasangan cerminnya A′ sekaligus.
- Tidak ada segmen/ayat yang ditandai sebagai satu "centre"/"CTR" pada
  Mirror Structure ini; pasangan terdalam adalah C/C′ (16–21).
- Tidak ada ayat yang terbelah antar segmen atau muncul dua kali pada
  tingkat utama.

## (d) Hasil V1–V10 — semuanya LULUS

| # | Butir | Hasil |
|---|---|---|
| V1 | Segmen A = 1–6 | LULUS |
| V2 | Segmen B = 7–15 | LULUS |
| V3 | Segmen C = 16–19 | LULUS |
| V4 | Segmen C′ = 20–21 | LULUS |
| V5 | Segmen B′ = 22–35 (bukan 22–30) | LULUS |
| V6 | Segmen A′ = 36–40 (bukan 31–40) | LULUS |
| V7 | Pasangan cermin A↔A′, B↔B′, C↔C′ | LULUS |
| V8 | Tanpa pusat tunggal pada diagram utama | LULUS |
| V9 | Tema per segmen selaras | LULUS |
| V10 | Tiling 1–40 penuh, tanpa celah/tumpang tindih | LULUS |

## (e) Kontrol negatif (parent, dari sumber live, sebelum tugas browser)

- **Gerbang A — LULUS.** Model live `qiyamah` sudah pasca-R5/R5b:
  judul "Struktur cermin — Al-Qiyamah (QS 75), Heavenly Order: A 1–6 /
  B 7–15 / C 16–19 / C′ 20–21 / B′ 22–35 / A′ 36–40, pasangan terdalam
  C/C′ 16–21 (DRAF)"; `pivotPair: [2, 3]`; modelNote menegaskan cermin
  tanpa pusat tunggal dengan B′ 22–35 / A′ 36–40. R5 sudah mendarat.
- **`qiyamahSRA` TIDAK BERUBAH.** `mapStatus: "validated"`;
  `pivotIndex: [2, 3]`; skema P1 1–5 / P2 6–15 / P3 16–19 / P4 20–25 /
  P5 26–33 / P6 34–40 (modelNote). Tidak ada model hibrida HO–SRA.
- **Regresi "pusat 12–19" — LULUS.** Angka 12–19 hanya muncul di dalam
  catatan LARANGAN itu sendiri ("«pusat 12–19» adalah pusat varian SRA
  QS 73 al-Muzzammil, BUKAN QS 75 — tidak ditulis di model ini dalam
  bentuk apa pun", ID/EN/AR), tidak pernah sebagai pusat QS 75.
- Catatan: modelNote `qiyamah` TIDAK menulis "verifikasi visual
  tertunda" maupun "rentang dari pemadanan isi" (0× keduanya); sumbernya
  menyatakan rentang diturunkan dari prosa HO + batas QA yang berhimpit
  — jujur bahwa verifikasi diagram belum dilakukan sampai cek ini.

## (f) Putusan keseluruhan

**LULUS PENUH (V1–V10 semua lulus).**

## (g) Struktur lain di halaman yang sama (dicatat terpisah, TIDAK dicampur)

- "Thematic Summary": enam segmen/label yang sama dengan pengelompokan
  ayat yang sama.
- Sub-struktur per segmen: Section A — Mirror (vv. 1–6): A1 v1, A2 v2,
  A3 v3, A3′ v4, A2′ v5, A1′ v6; Section B — Mirror (vv. 7–15): B1 7–8,
  B2 9, B3 10–11, B3′ 12, B2′ 13–14, B1′ 15; Section C — Parallel
  (vv. 16–19): C1 16, C2 17, C1′ 18, C2′ 19; Section C′ — Parallel
  (vv. 20–21): C′1 20, C′2 21; Section B′ — Mirror (vv. 22–35): B′1
  22–23, B′2 24–25, B′3 26–30, B′3′ 31, B′2′ 32–33, B′1′ 34–35;
  Section A′ — Mirror (vv. 36–40): A4 36, A5 37–38, A5′ 39, A4′ 40.
  Sub-struktur B′ ini mengonfirmasi batas 30|31 dan 35|36 di tingkat
  sub-segmen.
- "Alternative Ring Structure" (struktur TERPISAH dengan satu pusat
  tunggal, bukan diagram utama yang diuji): D 1–4, E1 5–6, E2 7–9,
  E3 10–12, E4 13–15, F CTR 16–19, E1′ 20–21, E2′ 22–25, E3′ 26–30,
  E4′ 31–35, D′ 36–40. "F CTR" hanya ada di struktur alternatif ini —
  V8 tetap lulus untuk diagram utama. Gambar Substack kedua (alternatif
  Ammar) tidak pernah digunakan.

## (h) Kontrol kewarasan QS 76 — LULUS

`heavenlyorder.app/surah/76` sesuai harapan: Ring Structure, A 1–4,
B 5–6, C CTR 7–10 (ditandai "◆ Center"), B′ 11–22, A′ 23–31. Metode
baca bekerja; hasil spesifik QS 75.

## (i) Tindak lanjut yang diajukan (bukan edit langsung)

Utang verifikasi visual QS 75 di inventaris-C §23 dapat dinyatakan
**lunas** — penutupan itu sendiri adalah putusan §9A tersendiri
(butuh persetujuan pengguna), dirumuskan Gelombang 6 dengan bukti
laporan ini. Tidak ada perubahan status model (`qiyamah` tetap DRAF;
K4: HO saja tidak cukup untuk TERVALIDASI) dan tidak ada edit
prototipe dalam rangka cek ini.
