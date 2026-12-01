# Instruksi master — Terapkan R1–R8 diagram Heavenly Order (QS 33, 61, 70, 71, 75, 76, 85)

Keputusan pengguna 2026-12-01 11:54 PST (§9A butir 27): **TERAPKAN SEMUA** — koreksi +
entri baru + label "cermin" untuk QS 75. Sumber putusan dan data:
`workspace/goals/qur-an-corpus-lab/hidden_files/verifikasi-diagram-ho-33-61-70-71-75-76-85.md`
(§3 perbandingan per surah, §4 R1–R8). Semua rentang ayat di bawah ini sudah terverifikasi
dari diagram heavenlyorder.app yang dibaca visual 2026-12-01; jangan ditebak, jangan dikarang.

## 0. Keadaan awal dan hitungan (BACA DULU)

- Hero saat ini **104** (Farahi `dharriyatFarahi` sudah mendarat, v56). Edit ini menambah
  **6 model baru** → hitungan akhir **110**.
- Terapkan keempat berkas instruksi di bawah ini, lalu perbarui hitungan 104 → 110 di
  SEMUA lokasi berangka (ikuti pola Edit 6 QS 57 di
  `edit_qs57_prototype_instructions.md`: semua kemunculan angka hitungan; teks `stat1`
  "terbaru" — ganti kalimat pembuka saja sampai "Sebelumnya: " / "Previously: " /
  "وقبل ذلك: ", sisanya dipertahankan).
- JANGAN sentuh angka lain: "99 dari 114 surah" (cakupan Marasid — sudah diperbaiki ke
  92/114 pada build sebelumnya), "99 ayat" QS 15, atau angka ayat/rentang mana pun.
- JANGAN ubah status validasi (TERVALIDASI/DRAF/DIPERSELISIHKAN), pivot, atau model lain
  di luar yang disebutkan di bawah. Semua model baru berstatus **DRAF**.

## 1. Berkas instruksi per surah (terapkan berurutan, ikuti persis)

1. **R1 — QS 33**: `hidden_files/edit_r1_qs33_instructions.md` (Edit 1–7) +
   blok `hidden_files/model_qs33_micro_block.js` (2 kunci: `ahzabBattle`, `ahzabKeluarga`).
   - KOREKSI KONVENSI `ar` (sudah diterapkan di blok, 2026-12-01): `ar` tiap segmen =
     AYAT PERTAMA segmen saja, mengikuti konvensi prototipe (QS 57/QS 32/QS 75-SRA);
     `trans` tetap terjemahan PENUH segmen. Hash baru tercantum di berkas instruksi.
     JANGAN "melengkapi" `ar` menjadi ayat-penuh saat menyisip.
   - Kunci prototipe yang benar: `ahzab2` (Kiradoh utama), `ahzab1` (Samin),
     `ahzabWak`; `RING_FOR_SURAH[33]` tetap `"ahzab2"`.
   - Edit 7 kondisional: frasa "Part 1/3/4/5" tidak ditemukan di prototipe — terapkan
     hanya bila builder menemukannya; bila tidak ditemukan, lewati dan laporkan.
2. **R2 + R3 — QS 61 dan QS 70**: `hidden_files/edit_r2_r3_qs61_70_instructions.md`
   (Edit R2-1 s.d. R2-3, R3-1 s.d. R3-6) + blok
   `hidden_files/model_qs70_ho_block.js` (1 kunci: `maarijHO`).
   - R2: isi rentang varian HO/Kiradoh (cincin E 1–4 / F 5–6 / G 7–9 pusat / F′ 10–13 /
     E′ 14; paralel A 1–3 / B 4 / C 5 / D 6 / A′ **7–8** / B′ 9–11 / C′ 12–13 / D′ 14);
     pensiunkan catatan "menunggu pembacaan diagram". **PERINGATAN KUNCI: kunci model
     varian QS 61 tidak tercatat di dossier mana pun — konfirmasi kunci aktual dari
     sumber prototipe sebelum mengedit (preseden Farahi: `dhariyat`/`dhariyatSra`
     dikonfirmasi dari sumber); jangan menebak kunci. Bila varian tidak ditemukan,
     hentikan R2 dan laporkan (jangan buatkan model baru).**
   - R3: `maarijHO` (cermin, tanpa pusat); `RING_FOR_SURAH[70]` tetap `"maarij"`;
     perbarui kalimat "belum terbaca" di modelNote `maarij`.
3. **R4 + R5 + R5b + R6 — QS 71, 75, 76**:
   `hidden_files/edit_r4_r5_r6_qs71_75_76_instructions.md` (Edit 1–14 + 14b) +
   blok `hidden_files/model_qs71_ho_block.js` (1 kunci: `nuhHO`) +
   `hidden_files/model_qs75_corrected_segments.js` (2 segmen pengganti `qiyamah`:
   B′ 22–35, A′ 36–40).
   - R4: `nuhHO` (cermin, tanpa pusat); `RING_FOR_SURAH[71]` tetap `"nuh"`;
     perbarui modelNote `nuh` (hapus "belum terbaca").
   - R5: koreksi batas `qiyamah` — B′ 22–30 → **22–35**, A′ 31–40 → **36–40**;
     A/B/C/C′ tidak berubah; JANGAN gabung dengan `qiyamahSRA`.
   - R5b: label model HO QS 75 menjadi **"cermin"** (bukan "cincin") — judul +
     modelNote + MODEL_NAMES + tombol + i18n `btnQiyamah`, trilingual;
     `pivotPair: [2,3]` dipertahankan sebagai penanda pasangan terdalam C/C′ 16–21.
   - R6: hanya modelNote `insan` (verifikasi visual selesai, tanpa perubahan rentang).
4. **R7 — QS 85**: `hidden_files/edit_r7_qs85_instructions.md` (7 edit) +
   blok `hidden_files/model_qs85_ho_block.js` (2 kunci: `burujHO`, `burujHOSummary`).
   - **KOREKSI HITUNGAN SEGMEN: `burujHOSummary` berisi 18 segmen, BUKAN 19**
     (tugas awal salah hitung; blok memakai 18 — tiling terverifikasi; `pivotIndex`
     [9,10] cocok: I′ indeks 9, H′ indeks 10).
   - `burujHO`: cermin A–J tingkat klausa, tanpa pusat; tumpang tindih ay. 9 (tiga
     segmen) dan ay. 22 (dua segmen) tampil terbuka dengan `ar` ayat-utuh — belahan
     klausanya TIDAK dirinci sumbernya dan TIDAK dikarang.
   - Catatan silang pada `buruj` (Cuypers) dan `burujAyahGuide` (termasuk konfirmasi
     R8: cincin penuh AyahGuide cocok persis dengan ayahguide.com/surahs/al-buruj,
     tab "The Ring", dibaca langsung 2026-12-01). **Status pusat Cuypers 10–11
     (TERVALIDASI atribusi) TIDAK berubah; status varian AyahGuide TIDAK berubah.**
   - `RING_FOR_SURAH[85]` tetap `"buruj"`.

## 2. Ringkasan 6 model baru (semua DRAF, atribusi Heavenly Order)

| Kunci | Surah | Bentuk | Segmen | Pusat |
|---|---|---|---|---|
| `ahzabBattle` | QS 33 | Micro Ring "The Battle" | R1 9–11 / R2 12–20 / R3 21 / R2′ 22–24 / R1′ 25–27 | R3 ay. 21 |
| `ahzabKeluarga` | QS 33 | Micro Mirror "Prophet's Family" | S1 53–55 / S2 56 / S2′ 57–58 / S1′ 59 | — (tanpa pusat) |
| `maarijHO` | QS 70 | Cermin | A 1–3 / B 4 / C 5–18 / D 19 / E 20–35 / E′ 36–38 / D′ 39–41 / C′ 42 / B′ 43 / A′ 44 | — (tanpa pusat) |
| `nuhHO` | QS 71 | Cermin | A 1–2 / B 3–14 / C 15–16 / C′ 17–20 / B′ 21–25 / A′ 26–28 | — (tanpa pusat) |
| `burujHO` | QS 85 | Cermin A–J (tingkat klausa) | A 1 / B 2 / C 3 / D 4 / E 5–7 / F 8 / G 9 / H 9 / I 9 / J 10–11 / J′ 12 / I′ 13 / H′ 14–15 / G′ 16 / F′ 17–18 / E′ 19 / D′ 20 / C′ 21 / B′ 22 / A′ 22 | — (tanpa pusat) |
| `burujHOSummary` | QS 85 | Thematic Summary (dua pusat) | A 1 / B 2 / C 3 / D 4 / E 5–7 / F 8 / G 9 / J 10 / J′ 11 / I′ 12 / H′ 13 / G′ 14–15 / F′ 16 / E′ 17–18 / D′ 19 / C′ 20 / B′ 21 / A′ 22 | I′ 12 dan H′ 13 |

## 3. Verifikasi akhir (wajib dilaporkan)

- `node --check` lolos atas seluruh skrip inline.
- Hitungan model **110** di semua lokasi (hero + teks `stat1` + badge bila ada);
  `RING_MODELS` berisi 110 kunci; keenam model baru hadir masing-masing tepat 1×
  (tombol + MODEL_NAMES + label i18n).
- `qiyamah`: B′ 22–35, A′ 36–40, label "cermin" (ID/EN/AR); `qiyamahSRA` tidak berubah.
- Varian QS 61: A′ 7–8 (bukan 7–9); catatan "menunggu diagram" hilang.
- `insan`: hanya modelNote berubah (rentang sama).
- `buruj` / `burujAyahGuide`: hanya catatan silang bertambah; status, rentang, pivot
  tidak berubah.
- Model lain tidak berubah kecuali yang disebutkan di atas. Bila ada edit yang tidak
  dapat diterapkan (jangkar tidak ditemukan / kunci tidak ditemukan), hentikan edit itu,
  laporkan persis yang gagal, dan lanjutkan edit lainnya — jangan mengarang pengganti.
