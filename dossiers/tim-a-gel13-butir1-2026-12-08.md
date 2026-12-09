# Tim A Gelombang 13 — Butir 1: Verifikasi 2 Sub-Model Pembukuan

**Tanggal:** 2026-12-08
**Status:** LAPORAN VERIFIKASI — riset saja. Bukan penerapan, bukan putusan validasi baru. Tidak ada berkas yang diedit, tidak ada push, tidak ada status model yang berubah karena laporan ini.
**Tim:** Tim A Gelombang 13 (subagen, sesi 2026-12-08)
**Dasar:** `hidden_files/persiapan-gelombang13-2026-12-08.md` §2.1–§2.2; standar `standar-korpus.md` §9A; berkas live `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` (dibaca saja).

## Putusan

| Sub-model | Putusan | Usulan |
|---|---|---|
| `dharriyatFarahi` (QS 51) | **LOLOS** | `mapStatus` → `validatedAttr` |
| `baqarahFarrin2010` (QS 2, varian) | **LOLOS** | `mapStatus` → `validatedAttr` |

Kedua sub-model lolos. Bila keduanya disetujui pengguna dan diterapkan koordinator: hero 139 → **141** hijau; DRAF 63 → **61**; SEBAGIAN tetap 2.

**Angka dasar terverifikasi ulang sesi ini (bukan mengutip persiapan):** 204 kunci model di `RING_MODELS`; `mapStatus` — `validated` 50, `validatedAttr` 89, `draft` 7, `mixed` 2, tanpa `mapStatus` 56. Hijau = 50 + 89 = **139**; DRAF = 56 + 7 = **63**; SEBAGIAN = 2. Cocok persis dengan laporan persiapan (§0) dan hero.

**Pemeriksaan duplikat (§8 persiapan):** di antara 204 kunci, hanya ada **satu** kunci `farahi` (`dharriyatFarahi`) dan hanya **satu** kunci `farrin` (`baqarahFarrin2010`). Tidak ada varian Farahi / Farrin 2010 tervalidasi terpisah — tidak seperti kasus `haqqah`/`muddaththir` (§2.3–§2.4 persiapan). Kedua sub-model tidak menduplikasi model tervalidasi yang sudah ada.

**Batasan kejujuran:** Gemini tidak dipakai sesi ini — tidak diperlukan, karena kedua sumber primer dibaca langsung (teks Scribd Farahi; teks PDF Farrin 2010 via archive.org). Verifikasi ini adalah verifikasi-ulang atas putusan/bacaan yang sudah tercatat, bukan riset baru.

---

## Sub-model 1 — `dharriyatFarahi` (QS 51): LOLOS

### 1.1 §9A butir 26 — teks lengkap (standar, baris 241–250)

> 26. **Farahi QS 51 (diputuskan pengguna 2026-12-01): Opsi A — model sekuensial terpisah** — model baru `dharriyatFarahi`, tipe SEQUENSIAL, TERVALIDASI (atribusi), `pivotIndex` −1, label eksplisit "BUKAN cincin"; tujuh bagian 1–14, 15–19, 20–23, 24–37, 38–46, 47–51, 52–60; ʿamūd pembalasan; ayat tesis 51:5; label sumber "Farahi — tafsir QS 51 (terj. Inggris Hashmi)". Naskah Urdu asli belum dibaca langsung (DRAF). Catatan silang wajib: batas 37|38 kini dua saksi independen (Farahi + SRA) melawan Farrin (Farrin tetap TERVALIDASI sebagai atribusi); rentang SRA identik dengan Farahi; 15–19 terjelaskan; 4|5 tetap DRAF (§9A butir 13).

### 1.2 Model live — yang dibaca (blok baris 5921–5963)

- `pivotIndex: -1` ✓ (sesuai §9A 26).
- `mapStatus`: **tidak ada** dalam blok (0×) — model terhitung DRAF; inilah yang akan dibukukan.
- Judul ID: "Struktur sekuensial — Adh-Dhariyat (QS 51), Farahi: nazm linear 7 bagian — BUKAN cincin (TERVALIDASI atribusi)" ✓.
- Label sumber ID: "Ḥamīd al-Dīn Farāhī, tafsir QS 51 dalam A Study of the Qur'anic Oaths (terj. Tariq Hashmi, al-Mawrid) — dibaca langsung 2026-12-01 (Scribd, 4.014 baris); dikonfirmasi independen oleh Mustansir Mir, Coherence in the Qur'an (1986), hlm. 38–40 (merujuk Majmūʿah hlm. 93–145). Label sumber: 'Farahi — tafsir QS 51 (terj. Inggris Hashmi)'. Naskah Urdu asli (Majmūʿah hlm. 93–145 / Dalāʾil al-Niẓām) BELUM dibaca langsung — DRAF. Atribusi TERVALIDASI; skema sekuensial (bukan cincin)." ✓ — label sumber sama kata-per-kata dengan §9A 26; butir Urdu DRAF juga sama.
- Segmen (ref): `51:1–14`, `51:15–19`, `51:20–23`, `51:24–37`, `51:38–46`, `51:47–51`, `51:52–60` — tujuh bagian, identik dengan §9A 26 ✓.
- `modelNote` dibaca penuh tiga bahasa (ID 4.240 karakter, EN 4.374, AR 3.407).

### 1.3 Pencocokan kata-per-kata klaim atribusi vs §9A 26

| Butir §9A 26 | modelNote ID | Cocok? |
|---|---|---|
| Opsi A, model sekuensial terpisah, keputusan pengguna 2026-12-01, §9A butir 26 | "MASUK PROTOTIPE sebagai model SEQUENSIAL terpisah (Opsi A, keputusan pengguna 2026-12-01, §9A butir 26) — BUKAN cincin." | Ya, verbatim |
| 7 bagian 1–14 / 15–19 / 20–23 / 24–37 / 38–46 / 47–51 / 52–60, menutup penuh 60 ayat | "nazm linear 7 bagian yang saling membuktikan (1–14 / 15–19 / 20–23 / 24–37 / 38–46 / 47–51 / 52–60), menutup penuh 60 ayat" | Ya |
| ʿamūd pembalasan; ayat tesis 51:5 | "ʿAmūd: akhirat dengan penekanan pada pembalasan (retribution); ayat tesis 51:5 … terletak di DALAM Bagian 1, bukan di tengah surah" | Ya |
| BUKAN cincin; tidak ada pusat geometris; pivotIndex −1 | "Farahi tidak menulis skema cincin dan tidak menunjuk satu ayat/bagian sebagai pusat geometris: pivotIndex −1; menampilkan 51:5 sebagai 'pusat' adalah fabrikasi." | Ya |
| Catatan silang wajib: 37\|38 dua saksi (Farahi + SRA) vs Farrin; Farrin tetap TERVALIDASI | Butir (2) modelNote: "Batas 37|38 kini punya DUA saksi independen (Farahi + SRA) melawan Farrin … Farrin tetap TERVALIDASI sebagai atribusi" | Ya |
| Rentang SRA identik dengan Farahi | Butir (1): "Tujuh rentang bagian ini IDENTIK dengan tujuh bagian varian SRA Asnawi dkk. 2023" | Ya |
| 15–19 terjelaskan | Butir (3): "Masalah 15–19 'tanpa pasangan' pada SRA terjelaskan oleh Farahi … berfungsi sebagai kontras terhadap 8–14" | Ya |
| 4\|5 tetap DRAF (§9A butir 13) | Butir (4): "Batas internal 4|5 TETAP DRAF (§9A butir 13): Farahi tidak menandainya sebagai batas bagian (Bagian 1 = 1–14 utuh)" | Ya |
| Label 'Farahi–Islahi' dilarang untuk QS 51 | "Islahi atas QS 51 belum dibaca — label 'Farahi–Islahi' TIDAK BOLEH dipakai untuk QS 51." | Ya |
| Naskah Urdu asli belum dibaca (DRAF) | "SATU BUTIR DRAF: naskah Urdu asli (Majmūʿah hlm. 93–145 / Dalāʾil al-Niẓām) belum dibaca langsung; bila kelak dibaca dan berbeda, status wajib ditinjau ulang." | Ya |

EN dan AR memuat isi yang sama (diperiksa penuh; EN membuka "ENTERS THE PROTOTYPE as a separate SEQUENTIAL model (Option A, user decision 2026-12-01, §9A item 26) — NOT a ring."; AR membuka "يدخل النموذج نموذجًا متتابعًا مستقلًا (الخيار أ، قرار المستخدم 2026-12-01، البند 26 من §9A) — لا حلقة.").

### 1.4 Verifikasi independen tambahan — teks Farahi dibaca langsung sesi ini

Di luar pencocokan §9A 26, tim membuka kembali sumber primernya (Scribd, teks yang sama dengan yang dicatat di kolom sumber — 4.014 baris):

- URL: https://www.scribd.com/document/281277317/Surah-Al-Dhariyat-Final — "Commentary on Surah Al-Dhariyat", Ḥamīd al-Dīn Farāhī, terj. Tariq Mahmood Hashmi, al-Mawrid, dalam *A Study of the Qur'anic Oaths*.
- Tujuh kelompok ayat sebagai judul bagian "Text and Translation" Farahi sendiri: Q. 51:1-14 (baris 162), 15-19 (baris 848), 20-23 (baris 1074), 24-37 (baris 1967), 38-46 (baris 2265, OCR "38:46"), 47-51 (baris 3106), 52-60 (baris 3450). **Ketujuh rentang cocok persis dengan model.**
- Kelompok tujuh surah + retribusi: "This is the second of the group of seven surahs (from surah 50 to 56)…" (baris 28–30); "In the present surah the need for retribution has been established." (baris 46); "Since the central theme of the present surah is retribution…" (baris 82).
- Ayat tesis 51:5: "What you are being promised is true; and verily Judgment (al-dīn) must indeed come to pass. (Q. 51:5)" (baris 100–102).
- Kalimat penutup Farahi, verbatim sama dengan modelNote: "All these themes have been put in a striking sequence. Each among these proves and leads to the other." (baris 4008–4010; lanjutan: "The discussion culminates in a mention of the theme of the surah, that is, to admonition and threat (takhwīf)…", baris 4010–4012).
- Konfirmasi Mir: catatan kaki baris 88–96 merujuk "Mir, The Coherence in the Qur'an … (Indianapolis: American Trust Publications, 1986), 39" — sesuai kolom sumber (hlm. 38–40).

**Catatan potensi kerancuan (diperiksa, bukan kontradiksi):** situs monthly-renaissance.com ("Analysis of Sūrah Dhāriyāt") membagi QS 51 menjadi **enam** bagian (Section VI = 47–60 utuh). Itu bukan teks Farahi — pembagiannya berbeda penulis/sumbernya — dan tidak membatalkan ketujuh judul bagian dalam komentar Farahi sendiri di atas. Dicatat di sini agar koordinator tidak terkecoh bila menemukannya; tidak perlu diubah apa pun di model.

### 1.5 Sengketa batas internal SRA 4|5 (§9A 13) — tetap DRAF, bukan bagian butir ini

§9A butir 13 (standar baris 156–162): batas internal 4|5 Part 1 SRA diturunkan TERVALIDASI → DRAF karena Tabel 1 vs prosa bertentangan. ModelNote Farahi butir (4) sudah mencatatnya dengan benar ("Batas internal 4|5 TETAP DRAF (§9A butir 13)"). Butir ini **tidak** mengubah sengketa itu dan tidak mengklaim Farahi memberi bukti baru atas 4|5. Model utama QS 51 `dhariyat` (Farrin, tripartit 51:1–23 / 24–46 / 47–60, `mapStatus: validated`) dan varian `dhariyatSra` (`validated`) tidak berubah apa pun.

### 1.6 Rancangan perubahan yang diusulkan (bila disetujui pengguna)

1. `mapStatus: "validatedAttr"` — tambahkan ke blok `dharriyatFarahi` (saat ini tidak ada `mapStatus`).
2. Judul, `MODEL_NAMES`, dan teks tombol sudah menulis "(TERVALIDASI atribusi)" — **tidak perlu diubah**.
3. `modelNote` — ganti hanya kalimat pembuka (kepala lama → kepala baru di bawah); sisa isi modelNote tetap verbatim di ketiga bahasa. Kepala lama (disalin dari berkas live):
   - ID: "MASUK PROTOTIPE sebagai model SEQUENSIAL terpisah (Opsi A, keputusan pengguna 2026-12-01, §9A butir 26) — BUKAN cincin."
   - EN: "ENTERS THE PROTOTYPE as a separate SEQUENTIAL model (Option A, user decision 2026-12-01, §9A item 26) — NOT a ring."
   - AR: "يدخل النموذج نموذجًا متتابعًا مستقلًا (الخيار أ، قرار المستخدم 2026-12-01، البند 26 من §9A) — لا حلقة."
   
   Kepala baru yang diusulkan (nomor butir §9A Gelombang 13 diisi koordinator saat penerapan):
   - ID: "STATUS PEMBUKUAN (Gelombang 13, §9A butir [nomor]): ATRIBUSI TERVALIDASI — skema tetap DRAF (`mapStatus: validatedAttr`). Model SEQUENSIAL terpisah (Opsi A, keputusan pengguna 2026-12-01, §9A butir 26) — BUKAN cincin. Menandai model ini `validatedAttr` TIDAK berarti QS 51 punya cincin tervalidasi."
   - EN: "BOOKKEEPING STATUS (Wave 13, §9A item [number]): ATTRIBUTION VALIDATED — scheme remains DRAFT (`mapStatus: validatedAttr`). Separate SEQUENTIAL model (Option A, user decision 2026-12-01, §9A item 26) — NOT a ring. Marking this model `validatedAttr` does NOT mean QS 51 has a validated ring."
   - AR: "حالة التوثيق (الموجة 13، البند [رقم] من §9A): النسبة موثّقة — والمخطط يبقى مسودة (`mapStatus: validatedAttr`). نموذج متتابع مستقل (الخيار أ، قرار المستخدم 2026-12-01، البند 26 من §9A) — لا حلقة. وتوثيق نسبة هذا النموذج لا يعني أن لسورة 51 حلقة موثّقة."

---

## Sub-model 2 — `baqarahFarrin2010` (QS 2, varian): LOLOS

### 2.1 Sumber primer — PDF dilacak dan dibaca langsung sesi ini

- Artikel: Raymond K. Farrin, «Surat al-Baqara: A Structural Analysis», *The Muslim World* 100 (2010).
- PDF dibaca lewat teks archive.org (1200 baris): https://archive.org/stream/suratal-baqara-a-structural-analysis/suratal-baqara-a-structural-analysis_djvu.txt
- Salinan PDF yang sama juga di https://ia800505.us.archive.org/30/items/the-omastic-miracle-of-the-quran-pdf/Quranic%20Miricale/Surat_al_Baqarah_A_Structural_Analysis.pdf
- **Rentang halaman terverifikasi dari folio cetak di dalam PDF:** halaman pertama berfolio **17** ("17", baris 84 teks; "THE MUSLIM WORLD • VOLUME 100 • JANUARY 2010"), halaman terakhir berfolio **32** ("32 © 2010 Hartford Seminary", baris 1198); kepala berkas: "muwo_1299 17..32". Daftar isi jurnal (aecid.es) juga mencatat artikel mulai hlm. 17. **Sitiran lab "17–32" benar.**
- **Selisih kecil yang ditemukan (dicatat jujur, tidak mengubah apa pun):** daftar publikasi Farrin di AUK (auk.edu.kw) menulis artikel ini "19–36". Itu bertentangan dengan folio cetak PDF itu sendiri (17–32) dan daftar isi jurnal (mulai 17) — daftar AUK itu yang keliru. Model sudah menulis 17–32 dengan benar; tidak ada yang perlu diperbaiki di model atas selisih ini.

### 2.2 Verifikasi kata-per-kata: pembagian 9 bagian + poros + latch + tabel paralel

**Pembagian 9 bagian (teks artikel, baris 238–268):**

> "The sura, 286 verses, consists of nine sections. … The sections of the sura are arranged according to ring structure as follows: A 1-20 / B 21-39 / C 40-103 / D 104-41 / E 142-52 / D' 153-77 / C' 178-253 / B' 254-84 / A' 285-86"

(Catatan OCR: angka ratusan terpotong di teks DJVU — "104-41" = 104–141, "142-52" = 142–152, dst.; polanya konsisten di seluruh teks.) Cocok persis dengan modelNote: "A 1–20, B 21–39, C 40–103, D 104–141, E 142–152 (poros), D′ 153–177, C′ 178–253, B′ 254–284, A′ 285–286". Segmen live: `2:1–20`, `2:21–39`, `2:40–103`, `2:104–141`, `2:142–152`, `2:153–177`, `2:178–253`, `2:254–284`, `2:285–286` — sembilan segmen, cocok ✓. `pivotIndex: 4` (segmen ke-5 = E) ✓.

**Poros E 142–152 (baris 556–572, 598–608, 614–632, 1008–1014):**

> "E (142-52) — In the center of the sura one finds verses about the qibla, the prayer direction for Muslims. … In the center section also the Muslims are identified as a median community. … In the very middle of the section (vv. 147-48), there is emphasis on the truth of this message about the new qibla… each community has its own direction, so compete with each other in goodness" — struktur internal E: 142–43 / 144–46 / 147–48 / 149–50 / 151–52.

Cocok dengan catatan poros di blok model ("POROS SURAH (pivotIndex 4). Farrin 2010: E = 142–152 — «In the center of the sura one finds verses about the qibla… the Muslims are identified as a median community (ummatan wasatan, v. 143)» … 147–48 (tengah-dari-tengah…)"). Penutup artikel menegaskan lagi (baris 1008–1014): "At the center of the sura, again, one finds instructions to face Mecca … identification of the Muslims as a new, middle community…" ✓. Poros ini sama persis dengan poros D model utama (142–152) ✓.

**Latch 102–103 (C) dan 243–253 (C′):**

- Latch C: "In the last seven verses of C (97-103), we find a small ring … and a latch featuring a last example of disbelief… The latch, verses 102-103, follows this small ring and concludes the section" (baris 404–413) ✓.
- Latch C′: "The remaining eleven verses constitute a latch. … This is the second latch we have encountered in Surat al-Baqara. The first, however, in C, was part of the subsection 97-103…" (baris 758–774); "The latch, then, begins with a call to jihad (243-45). There follows the story of the Israelites' defeat of the Philistines and David's slaying of Goliath… (246-51). The latch concludes with an affirmation that Muhammad is indeed one of the apostles… (252-53)." (baris 780–788) ✓.
- Keduanya dirangkum dalam tabel paralel (baris 918): "102-03 latch (to third internal ring) | 243-53 latch (to whole section)" ✓.
- Ay. 284 menutup B′: diagram B′ berakhir "261-84 Parables about charity…" (baris 844–856) dan A′ dimulai 285 (baris 858) — cocok dengan modelNote ("ay. 284 menutup B′ (bukan awal A′)", "C′ memakai latch 243–253 (bukan awal B′)") ✓.

**Tabel paralel leksikal (baris 896–940):** "What follows are tables showing parallels between the corresponding sections of the sura…" — A/A′ (Believers/Unbelievers), B/B′ ("God knows all"), C/C′ ("God gave Moses Al-Kitab" ↔ "kutiba 'alaykum"; "102 Solomon" ↔ "251 David"), D/D′ (Abraham tried ↔ God shall try Muslims) — lalu diagram cincin ringkas (baris 942–980: A Faith vs. unbelief … E Ka'ba is the new qibla … A' Faith vs. unbelief). Klaim modelNote "tabel paralel leksikal + latch 102–103 dan 243–253" terverifikasi ✓.

**Klaim "Buku vs Artikel" (Lawson):** modelNote menulis Lawson (resensi JAOS 2017) menyatakan Bab 2 buku adalah artikel 2010 yang "direvisi" — "apakah batasnya berubah tidak diketahui dari resensi". Tim tidak memverifikasi ulang resensi Lawson sesi ini; kalimat modelNote sudah merumuskan ketidaktahuan itu secara jujur ("tidak diketahui dari resensi"), sehingga tidak ada klaim yang perlu dikoreksi. Batas 2014 vs 2010 memang berbeda (7 bagian vs 9 bagian) dan keduanya tercatat apa adanya.

### 2.3 Model live — yang dibaca (blok baris 1747–1799)

- `pivotIndex: 4` ✓; `mapStatus`: **tidak ada** dalam blok (0×) — terhitung DRAF; inilah yang akan dibukukan.
- `modelNote` dibaca penuh tiga bahasa (ID 1.358 karakter, EN 1.442, AR 1.227). ID membuka: "MASUK PROTOTIPE sebagai varian DRAF di samping model utama `baqarah` (TIDAK diubah). Farrin 2010: cincin 9 bagian A–B–C–D–E–D′–C′–B′–A′ — A 1–20, B 21–39, C 40–103, D 104–141, E 142–152 (poros), D′ 153–177, C′ 178–253, B′ 254–284, A′ 285–286; poros E sama persis dengan poros D model utama (142–152)." — semua rentang terverifikasi dari PDF di atas ✓.
- Kolom sumber: "Raymond Farrin, «Surat al-Baqara: A Structural Analysis», The Muslim World 100 (2010): 17–32 — PDF archive.org dibaca penuh; atribusi TERVALIDASI, skema DRAF" ✓ (17–32 terverifikasi §2.1; "dibaca penuh" terverifikasi ulang sesi ini dari teks 1200 baris yang sama).
- Penutup modelNote: "Atribusi TERVALIDASI (artikel 2010 dibaca penuh); skema tetap DRAF — P-09: buku 2014 tetap model utama, pembagian 2010 diawetkan sebagai varian berlabel, bukan dihapus." ✓ — konsisten dengan usulan `validatedAttr` (atribusi tervalidasi, skema DRAF).

### 2.4 Duplikat + model utama tidak berubah

- Hanya ada satu kunci `farrin` (`baqarahFarrin2010`) di antara 204 kunci. Tidak ada varian Farrin 2010 tervalidasi lain.
- Model utama `baqarah` — garis dasar yang dicatat sesi ini (untuk memastikan penerapan nanti tidak menyentuhnya): `mapStatus: "validated"`; judul "Struktur cermin — Al-Baqarah, skema buku Farrin 2014 (7 seksi)"; segmen `2:1–39`, `2:40–112`, `2:113–141`, `2:142–152`, `2:153–177`, `2:178–242`, `2:243–286` (7 bagian buku 2014 — cocok dengan yang ditulis modelNote varian). Catatan model utama sendiri menyebut skema 9 bagian artikel 2010 sebagai varian di sampingnya dan menegaskan poros yang sama berlabel E di artikel vs D di buku ("Pivot D in the 2014 book scheme (in the 2010 article the same pivot is labelled E)"). Jadi menaikkan varian ini **tidak menduplikasi** model utama: yang tervalidasi lewat varian adalah atribusi atas pembagian 9 bagian artikel 2010 itu sendiri, yang tidak dimuat model utama.
- Perintah verifikasi (aman-kode-keluar): `grep -c "mapStatus" /tmp/baqarahFarrin2010-block.txt || true` → 0; `grep -c "baqarahFarrin2010" …/index.html || true` → 3 (definisi blok + tombol + MODEL_NAMES).

### 2.5 Rancangan perubahan yang diusulkan (bila disetujui pengguna)

1. `mapStatus: "validatedAttr"` — tambahkan ke blok `baqarahFarrin2010` (saat ini tidak ada `mapStatus`).
2. **Model utama `baqarah`: TIDAK diubah apa pun** — tidak ada sentuhan pada blok, judul, segmen, maupun `mapStatus`-nya.
3. `modelNote` — ganti hanya kalimat pembuka (kepala lama → kepala baru di bawah); sisa isi tetap verbatim. Kepala lama (disalin dari berkas live):
   - ID: "MASUK PROTOTIPE sebagai varian DRAF di samping model utama `baqarah` (TIDAK diubah)."
   - EN: "ENTERS THE PROTOTYPE as a DRAFT variant alongside the main model `baqarah` (UNCHANGED)."
   - AR: "يدخل النموذج متغيّرًا مسودةً إلى جانب النموذج الرئيس `baqarah` (دون تغيير)."
   
   Kepala baru yang diusulkan (nomor butir §9A Gelombang 13 diisi koordinator saat penerapan):
   - ID: "STATUS PEMBUKUAN (Gelombang 13, §9A butir [nomor]): ATRIBUSI TERVALIDASI — skema tetap DRAF (`mapStatus: validatedAttr`). Varian berlabel di samping model utama `baqarah` (TIDAK diubah)."
   - EN: "BOOKKEEPING STATUS (Wave 13, §9A item [number]): ATTRIBUTION VALIDATED — scheme remains DRAFT (`mapStatus: validatedAttr`). Labelled variant alongside the main model `baqarah` (UNCHANGED)."
   - AR: "حالة التوثيق (الموجة 13، البند [رقم] من §9A): النسبة موثّقة — والمخطط يبقى مسودة (`mapStatus: validatedAttr`). متغيّر موسوم إلى جانب النموذج الرئيس `baqarah` (دون تغيير)."
   
   Dan kalimat penutup modelNote yang lama ("Atribusi TERVALIDASI (artikel 2010 dibaca penuh); skema tetap DRAF — P-09: …") tetap berlaku apa adanya — tidak perlu diubah.
4. Label "(DRAF)" pada judul, entri `MODEL_NAMES`, dan teks tombol model ini perlu diselaraskan koordinator menjadi "(TERVALIDASI atribusi)" mengikuti konvensi model `validatedAttr` lain (mis. `dhariyatSra`), karena status DRAF-nya kini hanya berlaku untuk skema, bukan atribusi. Kepala lama label-label itu (disalin dari berkas live):
   - Judul ID: "Al-Baqarah (QS 2) — Farrin 2010: cincin 9 bagian, poros 142–152 (DRAF)"
   - `MODEL_NAMES`: "Al-Baqarah (2) — Farrin 2010 (DRAF)"
   - Tombol (baris 580): "Al-Baqarah (2) — Farrin 2010, cincin 9 bagian, poros 142–152 (DRAF)"
   
   Usulan: ganti "(DRAF)" → "(TERVALIDASI atribusi)" pada ketiganya; isi modelNote tetap menegaskan skema DRAF.

---

## Catatan akhir untuk koordinator

1. Kedua sub-model **LOLOS**; tidak ada sub-model yang TIDAK LOLOS dalam butir ini.
2. Tidak ada putusan validasi baru yang dibuat laporan ini — yang diverifikasi adalah (a) kecocokan klaim modelNote dengan §9A 26 (Farahi) dan (b) kecocokan klaim modelNote dengan teks PDF artikel 2010 yang dibaca langsung (Farrin). Putusan `validatedAttr` tetap menunggu persetujuan pengguna.
3. Yang **tidak** diverifikasi ulang sesi ini dan tetap DRAF: naskah Urdu asli Farahi (Majmūʿah hlm. 93–145 / Dalāʾil al-Niẓām) belum dibaca — status `validatedAttr` Farahi adalah atribusi atas terjemahan Inggris Hashmi yang dibaca langsung, sesuai §9A 26; resensi Lawson (JAOS 2017) tidak dibuka ulang — modelNote sudah merumuskannya sebagai ketidaktahuan yang jujur.
4. Perintah verifikasi yang dipakai sesi ini semuanya aman-kode-keluar (`grep -c … || true`; hitungan dari output, bukan exit code). Hitungan kunci: `dharriyatFarahi` 9× di berkas live (definisi + tombol + MODEL_NAMES + 6 rujukan silang di catatan QS 51); `baqarahFarrin2010` 3× (definisi + tombol + MODEL_NAMES); `mapStatus` 0× di dalam kedua blok model; distribusi `mapStatus` global 50/89/7/2 + 56 tanpa status = 204 model.
5. Tidak dilakukan: edit prototipe/standar, push GitHub, email, ILL/PTIQ, portal geometryqu, main chat, penurunan ambang, pengarang bukti.

*Akhir laporan Tim A Gelombang 13 — Butir 1.*
