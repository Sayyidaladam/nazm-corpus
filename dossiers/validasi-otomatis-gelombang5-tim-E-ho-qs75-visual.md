# Validasi Otomatis Gelombang 5 — Tim E: PERSIAPAN verifikasi visual diagram Heavenly Order QS 75

**Dokumen persiapan — BUKAN usulan putusan bernomor §9A.**
Dokumen ini hanya menyiapkan protokol cek untuk parent (agen induk). Tidak ada
putusan status, tidak ada kenaikan/penurunan, tidak ada nomor §9A baru yang
diusulkan di sini. Tidak ada berkas lain yang diubah dalam pengerjaan dokumen
ini (riset saja; tanpa edit prototipe, tanpa push GitHub, tanpa email, tanpa
Agent37, tanpa tugas browser live, tanpa menyentuh cacat B6, tanpa tambahan
daftar ILL, tanpa menyentuh kerja main chat).

**Tanggal penyusunan:** 2026-12-02 07:36 PST (15:36 UTC).
**Subjek:** diagram Heavenly Order (HO) QS 75 al-Qiyamah — verifikasi visual
langsung atas diagram, terhadap model live `qiyamah` (dan kontrol negatif
`qiyamahSRA`).
**Rujukan:** `standar-korpus.md` §9A 27 (R1–R8, incl. R5/R5b), §9A 39 (ambang
SRA; atribusi QS 75 TERVALIDASI), §9A 117 (penyeragaman lencana
`qiyamahSRA`); `hidden_files/validasi-menyeluruh-inventaris-C.md` §13 dan
§23; `hidden_files/dossier-qs75-asnawi-2018.md`;
`hidden_files/verifikasi-diagram-ho-33-61-70-71-75-76-85.md` (§1, §3.5, §4
R5/R5b); `hidden_files/validasi-otomatis-gelombang1-inventaris.md` K10/K11;
`hidden_files/validasi-otomatis-gelombang4-tim-4-strbs29b.md` §5;
`hidden_files/model_qs75_sra_block.js`;
`hidden_files/model_qs75_corrected_segments.js`;
`hidden_files/edit_r4_r5_r6_qs71_75_76_instructions.md`;
`hidden_files/dossier-model-lain-2-heavenly-frames.md` (QS 75).

---

## 0. Ringkasan status — mengapa cek ini masih terbuka

- **QS 76 sudah lunas.** Diagram HO QS 76 terkonfirmasi 5/5 segmen + pusat
  C 7–10 dari diagram (inventaris-C §23; gelombang-1 inventaris K11).
- **QS 75 tetap terbuka.** Inventaris-C §23: "QS 75 / 76 — rentang HO
  direkonstruksi dari prosa + batas Quran Architecture; verifikasi visual
  diagram HO masih tertunda — kelas (a) dengan rute browser. … Yang
  tertunda: verifikasi visual LANGSUNG atas diagram HO (bukan hanya prosa +
  QA) untuk menutup utang verifikasi sepenuhnya. Rute: tugas browser live
  ke heavenlyorder.app/surah/75 dan /surah/76 (baca diagram visual)."
  Gelombang-1 inventaris K10 (`qiyamah`): "verifikasi visual LANGSUNG atas
  diagram HO masih tertunda (rute browser live, inventaris-C §23)."
  Gelombang-4 Tim 4 §5 menegaskan kembali: "QS 75 TERBUKA — B′/A′ sudah
  dikoreksi dari diagram, tetapi verifikasi visual langsung masih tertunda;
  tidak ditemukan bukti penutupan di gelombang 2/3 (rute: tugas browser
  live ke heavenlyorder.app/surah/75)".
- **Ketegangan yang harus dicatat jujur (bukan disembunyikan):** sebuah
  pembacaan visual SUDAH tercatat — `verifikasi-diagram-ho-…md` menyatakan
  diagram dibaca visual lewat live browser 2026-12-01 11:45–11:50 PST dan
  menghasilkan koreksi R5 (B′ 22–35, A′ 36–40). Namun (a) tidak ditemukan
  tangkapan layar/bukti visual yang tersimpan dalam berkas-berkas yang
  diperiksa, dan (b) audit-audit sesudahnya (inventaris-C §23 audit live
  14:49 PST hari yang sama; gelombang-4 Tim 4) tetap mencatat QS 75
  TERBUKA. Karena itu cek ini dirumuskan sebagai **baca-ulang visual
  independen yang segar, dengan bukti tersimpan** (tangkapan layar +
  transkripsi verbatim + stempel waktu + ID tugas browser), bukan sebagai
  pengulangan klaim pembacaan lama.
- **Status pendaratan koreksi R5 di live BELUM terverifikasi oleh subagen
  ini** (subagen generik tidak memakai artifact tools dan tidak membuka
  prototipe). Bukti tidak langsung bahwa R1–R8 sudah diterapkan:
  §9A 27 mencatat keputusan pengguna 2026-12-01 11:54 PST "TERAPKAN SEMUA";
  inventaris-A: "§9A 27: rekomendasi diagram HO R1–R8 diterapkan semua
  (model baru DRAF)"; hero prototipe 104 → 110 (rencana R1–R8, +6 model)
  lalu 110 → 111 (entri Abdel Haleem QS 19). Tetapi berkas instruksi
  `edit_r4_r5_r6_qs71_75_76_instructions.md` pada saat ditulis menyatakan
  "Penyisipan ke prototipe BELUM dilakukan", dan tidak ditemukan catatan
  penerapan yang menyebut eksplisit penggantian segmen R5 di berkas
  `penerapan-*.md` yang diperiksa. **Parent WAJIB mengonfirmasi keadaan
  live terlebih dahulu (Gerbang A di §3) sebelum membandingkan apa pun
  dengan diagram.**

---

## 1. Identifikasi diagram HO QS 75

### 1.1 Alamat kanonis (rute utama — WAJIB dipakai)

**`https://heavenlyorder.app/surah/75`**

- Dicek lewat text-fetch oleh subagen ini pada **2026-12-02 15:36 UTC**
  (07:36 PST): halaman TERBUKA dan terbaca sebagai teks. Isi teks yang
  berhasil diambil:
  - Judul: "75. Sūrat al-Qiyāmah", "Makkan 40 verses Revelation #31".
  - Bagian "STRUCTURE VIEW" — enam label + tema (tanpa rentang ayat):
    - A — "Denial of resurrection — oaths; does man think We won't
      reassemble him? He asks: 'When is the Day?'"
    - B — "The Day of Judgment — vision dazzled, moon darkened, sun and
      moon joined; no refuge; man a witness against himself"
    - C — "Do not rush the Quran — Allah will collect and recite it; it
      is His responsibility"
    - C′ — "You love to rush toward the immediate and leave off the
      Hereafter"
    - B′ — "The Day of Judgment — faces radiant, looking at their
      Master; faces contorted; death approaches, no doctor can help"
    - A′ — "Denial of resurrection — does man think he'll be left
      neglected? Created from sperm — is not that Creator able to give
      life again?"
  - Bagian "QURANIC TEXT" — pasangan cermin: A ↔ A′, B ↔ B′, C ↔ C′
    (C′ ↔ C, B′ ↔ B, A′ ↔ A tercantum simetris).
- **Batasan kritis hasil fetch ini: TIDAK ADA SATU PUN rentang ayat
  (mis. "1–6", "22–35") dalam teks halaman.** Rentang hanya ada di
  dalam gambar diagram — sesuai catatan inventaris-C §25: "HO rentang
  hanya di gambar — butuh baca visual". **Text-fetch TIDAK dapat
  menutup cek ini; jangan jadikan hasil fetch di atas sebagai pengganti
  pembacaan gambar diagram.**
- Tema-tema di atas selaras dengan dossier
  (`dossier-model-lain-2-heavenly-frames.md` QS 75): A/A′ = pengingkaran
  kebangkitan ("apakah manusia mengira…"); B/B′ = Hari Kiamat; C/C′ =
  jangan tergesa terhadap Al-Qur'an vs mencintai yang segera dan
  meninggalkan akhirat.

### 1.2 Isi diagram menurut pembacaan visual sebelumnya (2026-12-01 11:45–11:50 PST — HARUS dibaca ulang, bukan diterima mentah)

Sumber: `verifikasi-diagram-ho-33-61-70-71-75-76-85.md` §1 dan §3.5.
Pembacaan itu mencatat diagram sebagai **Mirror** (cermin):

| Segmen | Rentang (pembacaan 2026-12-01) |
|---|---|
| A | 1–6 |
| B | 7–15 |
| C | 16–19 |
| C′ | 20–21 |
| B′ | **22–35** |
| A′ | **36–40** |

- **Tanpa pusat tunggal** — pasangan terdalam C ↔ C′ (16–19 + 20–21 =
  16–21); diagram menyajikannya sebagai cermin, bukan cincin berpusat.
- Perbandingan pembacaan itu terhadap prototipe saat itu (B′ 22–30,
  A′ 31–40): A/B/C/C′ identik 4/6; B′ selisih (diagram memasukkan
  31–35); A′ selisih (31–35 pindah ke B′). Batas lama 30|31 dinilai
  rekonstruksi prosa yang dikoreksi diagram; batas baru 35|36 selaras
  dengan Quran Architecture (tahap 31–35 / 36–40); batas 21|22 tetap
  HO saja (QA: 20–25 satu tahap).
- **Status angka-angka di atas dalam protokol ini: HIPOTESIS YANG HARUS
  DIVERIFIKASI ULANG dari gambar, bukan fakta yang sudah final.**
  Parent harus membaca tiap rentang langsung dari gambar diagram di
  browser live dan mencatat apa yang benar-benar terlihat — termasuk
  bila ternyata berbeda dari tabel ini.

### 1.3 Rute sekunder (hanya cadangan — BUKAN pengganti diagram aplikasi)

- Substack: `https://heavenlyorder.substack.com/p/surat-al-qiyamah`
  ("Sūrat al-Qiyāmah", diterbitkan 2022-12-02). Text-fetch 2026-12-02
  15:36 UTC berhasil: prosa mengonfirmasi pasangan [A]/[A′], [B]/[B′],
  [C]/[C′] dan menyatakan surah "is centered on" C/C′ (teguran
  tergesa-gesa terhadap Al-Qur'an vs mencintai al-ʿājilah). **Prosa
  Substack TIDAK memuat rentang ayat** — rentang hanya di gambar
  [Image 0] pada halaman itu:
  `https://substackcdn.com/image/fetch/$s_!w1jl!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fbucketeer-e05bbc84-baa3-437e-9518-adb32be77984.s3.amazonaws.com%2Fpublic%2Fimages%2Fa4065c9e-0f02-44c4-b1b1-3e622eec3ad6_1042x408.png`
- **PERINGATAN:** halaman Substack yang sama memuat gambar KEDUA
  (2280×720) untuk "an alternative ring structure … which includes
  parallels between corresponding sections" (observasi Ammar
  Ljevaković). Gambar alternatif itu BUKAN diagram utama HO dan TIDAK
  BOLEH dipakai untuk cek ini. Bila parent memakai rute Substack
  sebagai cadangan, yang dibaca hanya [Image 0] (1042×408), dan
  pemakaian cadangan ini harus dicatat eksplisit sebagai penyimpangan
  dari rute kanonis (§23 menetapkan rute aplikasi).
- Dossier lama (`dossier-model-lain-2-heavenly-frames.md` QS 75)
  mencatat skema alternatif Substack itu sebagai "isi tidak terbaca
  dalam cuplikan; perlu baca halaman penuh" — tetap di luar lingkup
  cek ini.

---

## 2. Pemetaan model live QS 75 yang relevan

Subagen ini TIDAK membuka prototipe (tanpa artifact tools, sesuai
tugas). Pemetaan di bawah disusun dari inventaris/dossier/berkas blok
dan instruksi edit. **Parent harus mengonfirmasi tiap nilai terhadap
live sebelum membandingkan (Gerbang A, §3).**

### 2.1 Model utama HO — `qiyamah` (yang DIBANDINGKAN dengan diagram)

| Segmen | Keadaan PRA-R5 (prototipe lama, rekonstruksi prosa) | Keadaan YANG DIHARAPKAN DI LIVE pasca-R5/R5b (§9A 27) |
|---|---|---|
| A | 1–6 | 1–6 (tidak berubah) |
| B | 7–15 | 7–15 (tidak berubah) |
| C | 16–19 | 16–19 (tidak berubah) |
| C′ | 20–21 | 20–21 (tidak berubah) |
| B′ | 22–30 | **22–35** |
| A′ | 31–40 | **36–40** |
| Pola/label | "cincin" (label lama; pusat = pasangan C/C′ 16–21, `pivotPair: [2,3]`) | **"cermin"** (R5b, preseden QS 109 PARALEL → CERMIN); `pivotPair: [2,3]` TIDAK berubah — ia menandai pasangan terdalam C/C′, bukan satu ayat pusat tunggal |
| Status | DRAF (mapStatus unset — gelombang-1 inventaris K10) | DRAF (R5/R5b bukan kenaikan status; K4: HO saja tidak cukup untuk TERVALIDASI) |
| Tiling | 1–40 penuh | 1–40 penuh (B′ 22–35 + A′ 36–40 tetap mengubin tanpa tumpang tindih) |

- Blok segmen pengganti yang disiapkan: `hidden_files/model_qs75_corrected_segments.js`
  (B′ ref "75:22–35", `ar` = 75:22 saja, byte-identik Tanzil; A′ ref
  "75:36–40", `ar` = 75:36 saja; terjemahan penuh segmen diiris ulang
  dari model saat itu, DRAF, belum diverifikasi ke cetakan resmi).
- Catatan model (yang diharapkan): verifikasi visual selesai; batas
  35|36 sepakat dengan Quran Architecture; batas 21|22 tetap HO saja.
  (Bila parent menemukan modelNote masih menulis "verifikasi visual
  tertunda" / "rentang dari pemadanan isi", catat itu sebagai temuan —
  jangan edit dalam rangka cek ini.)
- **Bila live masih menunjukkan B′ 22–30 / A′ 31–40** (keadaan pra-R5),
  maka R5 belum mendarat: HENTIKAN perbandingan, laporkan "R5 belum
  mendarat di live", dan jangan menilai diagram sebagai GAGAL atas
  selisih yang sebenarnya berasal dari prototipe yang belum dikoreksi.

### 2.2 Varian SRA — `qiyamahSRA` (KONTROL NEGATIF — jangan dibandingkan dengan diagram HO)

- Sumber: Aqdi Rofiq Asnawi, "Penerapan Semitic Rhetorical Analysis
  (SRA) pada Surah Al-Qiyamah", *Mutawatir* 8/1 (2018): 143–169, DOI
  10.15642/mutawatir.2018.8.1.143-169 — teks penuh DIBACA LANGSUNG
  2026-12-01 (PDF OJS + ResearchGate penulis; arsip
  `hidden_files/asnawi-2018-qs75.pdf/.txt`).
- Status: **atribusi TERVALIDASI** (§9A 39, ambang SRA P-01/B-06);
  **skema tetap DRAF**; lencana diselaraskan §9A 117 ("TERVALIDASI
  atribusi; skema tetap DRAF"; `mapStatus: "validated"` diisi).
- Skema (dossier §1.2–§1.4; blok `hidden_files/model_qs75_sra_block.js`):
  1 passage, 2 part, 6 piece — P1 1–5 (pusat piece ay. 3) / P2 6–15 /
  P3 16–19 / P4 20–25 (pusat piece 22–23) / P5 26–33 / P6 34–40
  (pusat piece 36); cermin ABC/C′B′A′; `pivotIndex: [2, 3]` menandai
  CC′ 16–25 dan **hanya berlaku dalam pembacaan konsentris** —
  pembacaan cermin TIDAK punya satu pusat tunggal.
- Tabel batas HO vs SRA (dossier §1.9 — jangan gabung menjadi hibrida):

| Batas | HO (pasca-R5) | SRA Asnawi | Keterangan |
|---|---|---|---|
| 5\|6 | A 1–6 \| B 7–15 | P1 1–5 \| P2 6–15 | BERBEDA satu ayat |
| 15\|16 | B \| C | P2 \| P3 | SAMA |
| 19\|20 | C \| C′ | P3 \| P4 | SAMA |
| 21\|22 | C′ 20–21 \| B′ 22–35 | P4 20–25 (melintasi) | BERBEDA |
| 25\|26 | di dalam B′ | P4 berakhir 25; P5 mulai 26 | SAMA (batas 25\|26 ada di kedua skema) |
| 30\|31 | di dalam B′ (22–35) | P5 26–33 (melintasi) | BERBEDA |
| 33\|34 | di dalam B′ | P5 \| P6 | BERBEDA |
| 35\|36 | B′ \| A′ | di dalam P6 (34–40) | BERBEDA |
| Pusat | pasangan C/C′ 16–21 (tanpa pusat tunggal) | konsentris CC′ 16–25; cermin tanpa pusat tunggal | BERBEDA — A′ HO 36–40 memuat pusat SRA ay. 36 (konvergensi parsial, bukan kesepakatan segmentasi) |

- **LARANGAN KERAS (dossier §1.8, dipertahankan di modelNote
  `qiyamahSRA`): "pusat 12–19" adalah pusat varian SRA QS 73
  al-Muzzammil (Asnawi dkk. 2025), BUKAN QS 75. Angka 12–19 tidak
  muncul di satu pun bahan QS 75 yang dibaca. Jangan masukkan ke model
  QS 75 dalam bentuk apa pun; cek ini mencakup pemeriksaan regresi
  bahwa angka itu tidak muncul di tampilan QS 75 live.
- Peran `qiyamahSRA` dalam cek ini HANYA: (a) pastikan model itu
  tidak berubah / tidak tercampur oleh apa pun yang berkaitan dengan
  diagram HO (segmen, pivot, dan catatan pembandingnya tetap seperti
  di atas); (b) pastikan tidak ada upaya menyatukan kedua segmentasi
  menjadi hibrida. Diagram HO TIDAK BOLEH dinilai benar/salah dengan
  mengukurnya terhadap rentang SRA.

### 2.3 Saksi pembanding (konteks, bukan kriteria lulus/gagal)

- Quran Architecture (tujuh tahap linear 1–6 / 7–15 / 16–19 / 20–25 /
  26–30 / 31–35 / 36–40): batas 19|20 SAMA dengan HO dan SRA; batas
  35|36 SAMA dengan HO pasca-R5; batas 21|22 HANYA HO (QA: 20–25 satu
  tahap). Bila diagram HO ternyata menunjukkan batas 21|22 yang
  berbeda, itu selisih terhadap HO — bukan terhadap QA.

---

## 3. PROTOKOL CEK — langkah demi langkah untuk parent (live browser + akses prototipe)

Parent (bukan subagen ini) yang menjalankan semua langkah di bawah ini,
karena langkah-langkah itu membutuhkan live browser dan akses artifact
prototipe. Subagen ini tidak menjalankan satu pun langkah browser live.

### Gerbang A — Konfirmasi keadaan live model `qiyamah` (WAJIB pertama)

1. Buka prototipe geometri (artifact slug `prototipe-geometri-al-qur-an`),
   navigasi ke QS 75, pilih model utama `qiyamah` (bukan `qiyamahSRA`).
2. Catat verbatim apa yang tampil di live: (a) rentang tiap segmen
   A/B/C/C′/B′/A′; (b) label pola ("cermin" vs "cincin" vs lain);
   (c) penanda pusat/pasangan (`pivotPair` / pasangan terdalam);
   (d) status/lencana yang tampil; (e) bunyi modelNote soal verifikasi
   visual (apakah masih "tertunda" / "pemadanan isi"?).
3. **Keputusan gerbang:**
   - Bila live = B′ 22–35, A′ 36–40, label "cermin" → LANJUT ke
     Langkah 1 (inilah keadaan yang diharapkan pasca-R5/R5b).
   - Bila live = B′ 22–30, A′ 31–40 (pra-R5) → **BERHENTI. Laporkan
     "R5 belum mendarat di live; cek diagram ditunda sampai R5
     diterapkan". Jangan lanjut membandingkan diagram dengan model
     lama, dan jangan catat selisih diagram sebagai GAGAL.**
   - Bila live menunjukkan nilai ketiga yang lain → **BERHENTI.
     Laporkan nilai itu verbatim** dan minta arahan sebelum lanjut.

### Langkah 1 — Buka diagram HO di live browser

4. Buka `https://heavenlyorder.app/surah/75` di live browser.
5. Tunggu sampai "STRUCTURE VIEW" dan gambar diagram termuat penuh.
   Bila halaman gagal termuat / diagram tidak muncul: coba muat ulang
   sekali; bila tetap gagal, catat pesan galat persis + waktu, lalu
   lanjut ke Langkah 5 (rute cadangan) — jangan mengarang isi diagram.
6. **Simpan bukti:** tangkapan layar (a) seluruh halaman, (b) diagram
   diperbesar (zoom) sehingga tiap rentang ayat terbaca. Catat ID tugas
   browser, tanggal/waktu pembacaan, dan bahasa tampilan situs.

### Langkah 2 — Baca rentang dari GAMBAR diagram (bukan dari teks halaman)

7. Baca dari gambar, segmen demi segmen, dan transkripsikan verbatim
   ke tabel kerja (jangan mengandalkan ingatan atau tabel §1.2 di atas
   — tabel itu hipotesis yang sedang diuji):

| Segmen | Rentang yang TERLIHAT di gambar | Tema/label yang terlihat |
|---|---|---|
| A | … | … |
| B | … | … |
| C | … | … |
| C′ | … | … |
| B′ | … | … |
| A′ | … | … |

8. Catat juga dari gambar: (a) arah/panah pasangan (A↔A′? B↔B′?
   C↔C′?); (b) apakah ada segmen/penanda yang diberi label "pusat" /
   "centre" / "CTR" / titik pusat — dan bila ya, segmen/ayat mana;
   (c) apakah ada tampilan struktur lain di halaman yang sama untuk
   QS 75 (mis. "Thematic Summary" atau "Ring V1" seperti di QS 33/85)
   — bila ada, catat namanya dan baca rentangnya secara terpisah,
   JANGAN dicampur dengan diagram utama; (d) apakah ada ayat yang
   terbelah ke dua segmen atau muncul dua kali (seperti pola tingkat
   klausa di QS 85) — bila ya, catat ayat dan segmennya persis.
9. Periksa tiling: apakah keenam segmen yang terbaca mengubin 1–40
   penuh tanpa celah dan tanpa tumpang tindih? Catat bila ada ayat
   yang hilang / ganda.

### Langkah 3 — Bandingkan diagram vs model live `qiyamah` (butir per butir)

Gunakan nilai live dari Gerbang A sebagai pembanding (yang diharapkan:
B′ 22–35, A′ 36–40). Kriteria tiap butir:

| # | Butir | LULUS bila | GAGAL bila |
|---|---|---|---|
| V1 | Segmen A | Diagram menunjukkan A = 1–6 | Rentang A berbeda (catat nilai diagram persis) |
| V2 | Segmen B | Diagram menunjukkan B = 7–15 | Rentang B berbeda |
| V3 | Segmen C | Diagram menunjukkan C = 16–19 | Rentang C berbeda |
| V4 | Segmen C′ | Diagram menunjukkan C′ = 20–21 | Rentang C′ berbeda (khususnya bila diagram menunjukkan 20–25 — itu batas SRA/QA, bukan HO) |
| V5 | Segmen B′ | Diagram menunjukkan B′ = 22–35 | Rentang B′ berbeda — KHUSUSNYA bila diagram menunjukkan 22–30 (nilai pra-R5): itu berarti koreksi R5 salah sumber, BUKAN diagram yang salah; laporkan sebagai temuan kritis, jangan diam-diam "memperbaiki" R5 |
| V6 | Segmen A′ | Diagram menunjukkan A′ = 36–40 | Rentang A′ berbeda — khususnya bila diagram menunjukkan 31–40 (nilai pra-R5); perlakukan sama seperti V5 |
| V7 | Pasangan cermin | Pasangan A↔A′, B↔B′, C↔C′ seperti di diagram dan di live | Pasangan berbeda / ada pasangan silang lain |
| V8 | Tanpa pusat tunggal | Diagram tidak menandai satu segmen/ayat sebagai pusat tunggal; C/C′ tampil sebagai pasangan terdalam | Diagram menandai satu pusat tunggal (catat segmen/ayatnya) — bila demikian, label "cermin" dan `pivotPair [2,3]` perlu ditinjau ulang (putusan pengguna; bukan edit dalam cek ini) |
| V9 | Tema per segmen | Tema tiap label di gambar selaras dengan tema live (§1.1: sumpah/penolakan kebangkitan; Hari Kiamat; jangan tergesa; mencintai yang segera; wajah berseri/muram + kematian; penciptaan pertama) | Tema segmen bertukar tempat / berbeda isi secara substantif (catat tema yang terlihat) |
| V10 | Tiling 1–40 | Keenam segmen diagram mengubin 1–40 penuh, tanpa celah/tumpang tindih | Ada ayat hilang/ganda (catat ayatnya) |

- **Aturan putusan keseluruhan:** LULUS PENUH hanya bila V1–V10 semua
  LULUS. Satu butir GAGAL = cek keseluruhan BELUM LULUS; butir yang
  GAGAL dilaporkan satu per satu dengan nilai diagram persis — tidak
  ada pembulatan, tidak ada edit prototipe dalam rangka cek ini.
- **Bila diagram ternyata cocok dengan nilai PRA-R5 (V5/V6 menunjukkan
  22–30 / 31–40):** itu BUKAN kegagalan diagram semata — itu berarti
  pembacaan 2026-12-01 yang mendasari R5 keliru atau diagram situs
  berubah sejak itu. Laporkan sebagai temuan kritis dengan kedua
  tanggal pembacaan; keputusan perbaikan (membatalkan R5 vs menerima
  diagram baru) adalah putusan pengguna — jangan diputuskan dalam cek
  ini.

### Langkah 4 — Kontrol negatif (WAJIB, jangan dilewati)

10. Buka model `qiyamahSRA` di live dan konfirmasi TIDAK BERUBAH:
    P1 1–5 / P2 6–15 / P3 16–19 / P4 20–25 / P5 26–33 / P6 34–40;
    `pivotIndex [2, 3]`; lencana "(TERVALIDASI atribusi; skema tetap
    DRAF)". Bila ada yang berubah → laporkan sebagai temuan, jangan
    perbaiki dalam cek ini.
11. Periksa regresi "pusat 12–19": cari angka 12–19 di tampilan QS 75
    live (kedua model). Bila muncul sebagai pusat QS 75 → GAGAL
    regresi, laporkan persis di mana munculnya.
12. Pastikan tidak ada model hibrida HO–SRA (tidak ada model ketiga QS 75
    yang mencampur batas keduanya).

### Langkah 5 — Rute cadangan (hanya bila Langkah 1 gagal)

13. Bila `heavenlyorder.app/surah/75` tidak termuat di live browser
    setelah satu kali muat ulang: buka gambar [Image 0] Substack
    (URL di §1.3) dan baca rentang dari gambar itu. Catat eksplisit
    bahwa ini rute cadangan Substack (2022), bukan diagram aplikasi,
    dan bahwa hasil cadangan ini TIDAK menutup utang §23 sepenuhnya —
    rute kanonis tetap aplikasi.
14. Jangan pakai gambar alternatif Substack (2280×720, Ammar
    Ljevaković) untuk cek ini dalam keadaan apa pun.
15. Jangan pakai text-fetch / prosa / Quran Architecture sebagai
    pengganti pembacaan gambar: ketiganya tidak memuat rentang diagram
    HO.

### Langkah 6 — Kontrol kewarasan opsional (dianjurkan, murah)

16. Buka `https://heavenlyorder.app/surah/76` dan baca diagramnya:
    yang diharapkan (sudah lunas): A 1–4 / B 5–6 / C 7–10 (pusat) /
    B′ 11–22 / A′ 23–31. Bila QS 76 terbaca sesuai harapan tetapi
    QS 75 bermasalah, maka metode baca berfungsi dan masalahnya
    spesifik QS 75. Bila QS 76 pun tidak terbaca, catat itu — mungkin
    ada masalah tampilan/akses situs secara umum.

### Langkah 7 — Pencatatan hasil (format laporan penutup)

17. Laporan penutup cek ini (ditulis parent/setelah parent, BUKAN di
    dokumen persiapan ini) harus memuat: (a) ID tugas browser + waktu
    baca; (b) tangkapan layar diagram (atau rujukan tersimpannya);
    (c) tabel Langkah 2 terisi verbatim; (d) tabel V1–V10 dengan
    LULUS/GAGAL per butir; (e) hasil kontrol negatif Langkah 4;
    (f) putusan keseluruhan (LULUS PENUH / BELUM LULUS + daftar butir
    GAGAL); (g) bila ada GAGAL: nilai diagram persis + rekomendasi
    tindak lanjut yang diajukan (bukan edit langsung).
18. Bila cek LULUS PENUH, utang verifikasi visual QS 75 di inventaris-C
    §23 dapat dinyatakan lunas — penutupan itu sendiri adalah putusan
    (dicatat di §9A oleh parent/pengguna bila disetujui), bukan bagian
    dari cek ini.

---

## 4. Rute yang sudah dicoba subagen ini (jejak, 2026-12-02 07:36 PST)

| # | Rute | Hasil |
|---|---|---|
| 1 | Text-fetch `https://heavenlyorder.app/surah/75` | TERBUKA; label + tema + pasangan terbaca (§1.1); **rentang ayat TIDAK ada dalam teks** — menegaskan rentang hanya di gambar |
| 2 | Text-fetch `https://heavenlyorder.substack.com/p/surat-al-qiyamah` | TERBUKA; prosa pasangan A/A′, B/B′, C/C′ terbaca; **rentang ayat TIDAK ada dalam prosa**; diagram ada sebagai [Image 0] (URL §1.3) + gambar alternatif kedua (bukan untuk cek ini) |
| 3 | Pembacaan berkas: dossier QS 75, inventaris-C §13/§23, inventaris gelombang-1 K10/K11, gelombang-4 Tim 4 §5, verifikasi-diagram-ho §1/§3.5/§4, standar §9A 27/39/117, blok `model_qs75_sra_block.js`, `model_qs75_corrected_segments.js`, instruksi `edit_r4_r5_r6_*` | Semua dipakai sebagai sumber pemetaan §2; tidak ada berkas yang diubah |
| 4 | Live browser / artifact prototipe | TIDAK dijalankan (di luar wewenang subagen generik; diserahkan ke parent — lihat §3) |

**Batasan yang dinyatakan jujur:** subagen ini tidak memverifikasi
keadaan live model `qiyamah` secara langsung; pemetaan §2.1 bersandar
pada berkas instruksi + catatan penerapan tidak langsung (hero
104→110→111, inventaris-A). Gerbang A (§3) ada justru untuk menutup
celah ini sebelum perbandingan apa pun dilakukan. Subagen ini juga
tidak membuka gambar diagram [Image 0] Substack — gambar itu dicatat
sebagai rute cadangan untuk parent, bukan sebagai bukti yang sudah
dibaca.

---

## 5. Yang BUKAN bagian cek ini (jangan melebar)

- Bukan putusan kenaikan status apa pun (`qiyamah` tetap DRAF; K4:
  HO saja tidak cukup untuk TERVALIDASI — atribusi HO bukan atribusi
  primer yang dibaca penuh seperti Asnawi 2018).
- Bukan penilaian kebenaran skema HO vs SRA (keduanya DRAF sebagai
  skema; yang dicek hanya kecocokan diagram vs model live `qiyamah`).
- Bukan pembacaan struktur alternatif Ammar Ljevaković di Substack.
- Bukan verifikasi QS 76 (sudah lunas; hanya kontrol opsional §3
  Langkah 6), bukan QS 33/61/70/71/85, bukan cacat B6, bukan daftar ILL.
- Bukan usulan putusan bernomor §9A — bila cek ini selesai dan lulus,
  penutupan utang §23 dirumuskan sebagai usulan tersendiri oleh parent.

---

*Dokumen persiapan — Tim E Gelombang 5. Disusun 2026-12-02 07:36 PST
oleh subagen riset (tanpa live browser, tanpa artifact). Langkah
browser live + konfirmasi live prototipe diserahkan ke parent sesuai
§3.*
