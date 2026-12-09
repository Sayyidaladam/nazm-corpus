# Validasi Otomatis Gelombang 13 — Sintesis

**Tanggal:** 2026-12-08 (PST) · **Koordinator:** Gelombang 13 (subagen, sesi 2026-12-08)
**Dasar persetujuan:** pengguna menyetujui cakupan Butir 1–4 pada 2026-12-08 20:11 PST (pilihan "Setujui Butir 1–4").
**Dasar usulan:** `hidden_files/persiapan-gelombang13-2026-12-08.md` (§0–§4, Lampiran A–C).
**Status:** SINTESIS RISET — keempat butir selesai diriset dan diterapkan (lihat `hidden_files/penerapan-gelombang13-2026-12-08.md` untuk penerapan). Bukan putusan validasi baru di luar yang disetujui.

## 0. Ringkasan hasil

| Butir | Isi | Hasil | Dampak hero |
|---|---|---|---|
| 1 | Pembukuan `dharriyatFarahi` (QS 51) + `baqarahFarrin2010` (QS 2, varian) | **Keduanya LOLOS** → `validatedAttr` | 139 → **141** hijau; DRAF 63 → 61 |
| 2 | `zalzalahCuypers` (QS 99, varian) | **LOLOS** → `validatedAttr` | 141 → **142** hijau; DRAF 61 → 60 |
| 3 | Sapuan verbatim ayat tengah terjemahan nisa/rahman | **100% cocok** (228/228 tengah; 254/254 total) — tanpa koreksi | Tidak ada perubahan status |
| 4 | 43 kalimat tombol pemilih kedaluwarsa di modelNote | **129 penggantian diterapkan** (43 model × 3 bahasa) | Tidak ada perubahan status |

**Keadaan akhir:** hero **204 model (142 hijau = 50 `validated` + 92 `validatedAttr`; 2 SEBAGIAN: Nur 6/8, Mu'minun 5/8; 60 DRAF)**; L1 tidak berubah (43 pasangan eksplisit + 7 suplemen); tidak ada model baru; RING_FOR_SURAH tidak berubah (76 kunci); daftar terblokir tetap 19 (QS 3, QS 12; QS 1 TIDAK DIBAGI §9A 238).

---

## 1. Butir 1 — Pembukuan 2 model (Tim A): keduanya LOLOS

Laporan: `hidden_files/tim-a-gel13-butir1-2026-12-08.md`.

### 1.1 `dharriyatFarahi` (QS 51) — LOLOS

- Klaim atribusi TERVALIDASI per §9A 26 Opsi A terkonfirmasi kata-per-kata dari standar: model sekuensial terpisah, BUKAN cincin, `pivotIndex` −1, 7 bagian 1–14 / 15–19 / 20–23 / 24–37 / 38–46 / 47–51 / 52–60, ʿamūd pembalasan, ayat tesis 51:5.
- Verifikasi independen: teks Farahi dibaca langsung sesi ini (Scribd, `https://www.scribd.com/document/281277317/Surah-Al-Dhariyat-Final`, 4.014 baris) — ketujuh judul bagian "Text and Translation" Farahi cocok persis; konfirmasi Mir (*Coherence*, 1986, hlm. 38–40) terkonfirmasi.
- Batasan jujur: naskah Urdu asli (Majmūʿah hlm. 93–145 / Dalāʾil al-Niẓām) tetap belum dibaca — DRAF per §9A 26; status ini adalah atribusi atas terjemahan Inggris Hashmi. Sengketa batas internal SRA 4|5 (§9A 13) tetap DRAF, bukan bagian butir ini. Resensi Lawson tidak dibuka ulang.
- Tidak ada duplikat: hanya satu kunci `farahi` di antara 204 kunci.

### 1.2 `baqarahFarrin2010` (QS 2, varian) — LOLOS

- Artikel Farrin 2010 («Surat al-Baqara: A Structural Analysis», *The Muslim World* 100 (2010)) dibaca langsung dari PDF archive.org (`https://archive.org/stream/suratal-baqara-a-structural-analysis/suratal-baqara-a-structural-analysis_djvu.txt`, 1.200 baris): 9 bagian A 1–20 / B 21–39 / C 40–103 / D 104–141 / E 142–152 (poros) / D′ 153–177 / C′ 178–253 / B′ 254–284 / A′ 285–286, latch 102–103 dan 243–253, tabel paralel leksikal — semua terverifikasi verbatim; `pivotIndex: 4` benar.
- Selisih kecil yang dicatat jujur: daftar publikasi Farrin di AUK menulis artikel ini "19–36", tetapi folio cetak PDF (17–32) dan daftar isi jurnal (mulai 17) membuktikan AUK yang keliru; model sudah benar 17–32.
- Tidak ada duplikat: hanya satu kunci `farrin` di antara 204 kunci. Model utama `baqarah` TIDAK berubah.
- Angka dasar terverifikasi ulang sesi ini: 204 kunci; `validated` 50, `validatedAttr` 89, `draft` 7, `mixed` 2, tanpa `mapStatus` 56; hijau 139, DRAF 63, SEBAGIAN 2 — cocok persis dengan laporan persiapan.

---

## 2. Butir 2 — `zalzalahCuypers` (QS 99): LOLOS

Laporan: `hidden_files/tim-b-gel13-butir2-2026-12-08.md`.

- Sumber primer dibaca langsung: Michel Cuypers, «Structures rhétoriques des sourates 99 à 104», *Annales islamologiques* 33 (1999), §1.1, hlm. 35–38, dari Persée (`https://www.persee.fr/doc/anisl_0570-1716_1999_num_33_1_1234`, `?pageId=T1_35`–`T1_38`) — teks OCR gratis per halaman; §1.1 dibaca penuh tanpa celah.
- **Koreksi atas laporan persiapan (§3.2):** klaim "Persée hanya menyimpan AnIsl jilid 1–22; jilid 33 tidak ada di Persée" **salah** — Persée menyimpan AnIsl 33 lengkap dengan teks OCR gratis. Rute IFAO tidak diperlukan untuk butir ini.
- Pembagian A 1–2 / B 3–4 / x 5 / B′ 6 / A′ 7–8 dan alasan pusat ay. 5 terverifikasi verbatim (§1.1.4 hlm. 38: "c'est exactement au milieu de ce centre que figure le nom de « ton Seigneur ». Cette unique mention de Dieu dans cette sourate est ainsi parfaitement mise en valeur"). `modelNote` ID/EN/AR + semua catatan segmen cocok kata-per-kata; tidak ada koreksi rentang.
- **TEMUAN (bukan putusan):** Cuypers adalah saksi primer pusat ay. 5 yang bersaing dengan HO 4–6 pada model utama; model utama `zalzalah` tetap DRAF dan pusat QS 99 tetap DISPUTED (§9A 51) — butir ini tidak menyelesaikan sengketa pusat. Nuansa: pusat ayatnya sama dengan AyahGuide (ay. 5) tetapi strukturnya berbeda.
- Caveat: diagram sinoptik hlm. 38 tidak dibaca visual (prosa sudah cukup); caveat buku 2018 hlm. 223 tidak terverifikasi dan dipertahankan.
- Tidak ada duplikat: hanya dua model QS 99 (`zalzalah` utama, `zalzalahCuypers` varian).

---

## 3. Butir 3 — Sapuan verbatim terjemahan nisa/rahman (Tim C): 100% cocok

Laporan: `hidden_files/tim-c-gel13-butir3-2026-12-08.md`. Verifikasi, bukan validasi.

| Cakupan | Ayat | Hasil |
|---|---|---|
| nisaIslahi S2–S30 (QS 4:7–175) — ayat tengah | 169 | COCOK 169/169 (ID + EN) |
| rahmanIslahi S1 55:2–29 + S3 55:47–77 — ayat tengah | 59 | COCOK 59/59 (ID + EN) |
| **Ayat tengah total** | **228** | **COCOK 228/228** |
| Kontrol tepi + rahman S2 | 26 | COCOK 26/26 |
| **Total diperiksa** | **254** | **COCOK 254/254; 34/34 segmen byte-exact** |

- Metode: rekonstruksi deterministik string `trans` dari berkas acuan dengan fungsi generator yang sama (`gen-terjemahan-nisa-rahman-2026-12-08.py`), dibandingkan byte-exact dengan blok live; validasi metode diulang (5 segmen Gelombang 10 cocok 5/5). SHA acuan tidak berubah (ID `a580c35a…`, EN `84ba3ca6…`). 0 karakter bermasalah; backslash live nisaIslahi 73 = escape `\"` yang cocok dengan 73 `"` di sumber EN QS 4.
- **Tidak ada ketidakcocokan — tidak ada payload koreksi.** Utang §5.2 laporan pengisian nisa/rahman (ayat tengah hanya diperiksa non-kekosongan) kini **tertutup**.
- Status per ayat diturunkan dari kecocokan byte-exact string gabungan per segmen (sah: 0 baris sumber kosong, 0 spasi akhir, 0 spasi ganda). Yang tidak diperiksa: kebenaran terjemahan terhadap cetakan (itu validasi), teks Arab (Tanzil, tidak disentuh), model lain.

---

## 4. Butir 4 — 43 kalimat tombol pemilih kedaluwarsa (Tim D): paket diterapkan

Laporan: `hidden_files/tim-d-gel13-butir4-2026-12-08.md`. Payload: `hidden_files/payload-butir4-tombol-2026-12-08.txt` (624 baris, 52.240 byte, 43 entri × 3 bahasa).

- Kalimat kedaluwarsa ("Lapisan data saja; tombol pemilih = perbaikan terpisah (§9A 142)") diganti pola yang sudah live di `nisaIslahi`/`rahmanIslahi` (tombol ditambahkan perbaikan pemilih Gelombang 11, E2; semua 204 model dapat dipilih).
- **Temuan hitungan:** kalimat standar ID terverifikasi 42× sesuai pengarahan, tetapi pemindaian penuh menemukan **43 model** — 42 redaksi standar + 1 pengecualian `shamsAlsulaimi` (redaksi "Catatan UI / UI note / ملاحظة الواجهة", fakta kedaluwarsa yang sama). Payload mencakup ke-43-nya; pengecualian dicatat tersendiri, tidak dipaksakan ke pola standar.
- Varian AR lama: A1 31× (`البند 142` 24 model; `البند 188` baqarah, `180` maidah, `189` anam, `190` araf, `191` anfal, `186` saba, `185` sajdah), A2 11×. Angka `البند` berbeda per model dan tidak diseragamkan saat penerapan.
- Semua 43 string lama terverifikasi tepat 1× per blok model per bahasa (parser JS-string; tanpa jangkar `RING_FOR_SURAH[N]` yang diasumsikan — pelajaran AGENTS.md). Semua 43 kunci `btn...` terverifikasi 4× di live sebelum penerapan.
- Dua sitasi `§9A 142` yang sah TIDAK disentuh: catatan pasangan `waqiahIslahi` dan sitasi keputusan `hadidIslahi`.
- Hitungan sesudah penerapan (terverifikasi): kalimat lama 0×; `TOMBOL PEMILIH` / `SELECTOR BUTTON` / `زر الاختيار:` 4× → 47×; tiap `btn<Key>` 4× → 7×; literal `§9A 142` 96× → 95×; `§9A البند 142` 41× → 49×.

---

## 5. Koreksi atas laporan persiapan (dicatat jujur)

1. **Persée menyimpan AnIsl 33 lengkap** (butir 2) — klaim persiapan §3.2 salah; rute IFAO tidak diperlukan.
2. **`alaqCuypers` adalah `validated`, bukan `validatedAttr`** — klaim persiapan §1.4 salah (diperiksa koordinator dari berkas live). Demikian pula **`qalam` adalah `validated`, bukan `validatedAttr`** (persiapan §1.4 salah). Preseden yang dipakai butir 1 yang benar: `hijr` (`validatedAttr`).
3. **`zalzalahCuypers` dibukukan `validatedAttr` sesuai brief yang disetujui**, sejajar `hijr` — sementara saudara AnIsl 33-nya (`adiyat`, `takathur`, `asr`, `humazah`, `alaqCuypers`) memakai `validated` dengan judul atribusi yang sama. Dampak hero identik (keduanya hijau). Inkonsistensi pembukuan ini dicatat di §9A (Penyimpangan Gelombang 13) dan TIDAK diperbaiki dalam gelombang ini (di luar cakupan).
4. **Butir 4: 43 model, bukan 42** (pengecualian `shamsAlsulaimi`, butir 4 di atas).
5. Jangkar modelNote lama `zalzalahCuypers`: EN live berbunyi "Status: DRAF." (brief mengutip "DRAFT") dan string lama AR memuat karakter tak terlihat U+200F setelah "Heavenly Order " yang hilang dari kutipan laporan Tim B — kedua jangkar diambil dari berkas live (baris 10996–10998).

---

## 6. Yang TIDAK dilakukan (sesuai larangan)

- mursalatUIN (belum ada putusan akses/ambang), `alaq` (belum ada putusan `validatedAttr`), verifikasi visual tamhid Urdu QS 29 (belum diputuskan), ILL/PTIQ (ditunda pengguna), portal geometryqu, main chat, push GitHub, email.
- Tidak ada perubahan status di luar Butir 1–2 yang terverifikasi; tidak ada penurunan ambang; tidak ada model baru; tidak ada perubahan pada model utama `baqarah` / `zalzalah`, segmen, `pivotIndex`, atau `RING_FOR_SURAH`.
- Pertanyaan §7 laporan persiapan yang masih menunggu putusan pengguna (mursalatUIN, `alaq`, visual Urdu QS 29) tetap tertunda — tidak diputuskan sendiri.

## 7. Berkas

- Sintesis ini: `hidden_files/validasi-otomatis-gelombang13-2026-12-08.md`
- Laporan penerapan: `hidden_files/penerapan-gelombang13-2026-12-08.md`
- Laporan tim: `hidden_files/tim-a-gel13-butir1-2026-12-08.md`, `hidden_files/tim-b-gel13-butir2-2026-12-08.md`, `hidden_files/tim-c-gel13-butir3-2026-12-08.md`, `hidden_files/tim-d-gel13-butir4-2026-12-08.md`
- Payload Butir 4: `hidden_files/payload-butir4-tombol-2026-12-08.txt`
- Standar: `standar-korpus.md` §9A butir 239–242 + "Hasil akhir gelombang 13" + "Penyimpangan penerapan Gelombang 13"
