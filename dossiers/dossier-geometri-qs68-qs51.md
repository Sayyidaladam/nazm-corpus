# Dossier — Baca Primer QS 68 Al-Qalam & QS 51 Adz-Dzariyat (SRA Asnawi dkk.)

**Tanggal:** 2026-11-30 · **Koordinator:** tim Muse
**Tugas:** baca TEKS PRIMER langsung (bukan parafrasa sekunder) dari
`dossier-geometri-munasabah-buku.md` butir D1; verifikasi rentang tiap seksi;
bandingkan QS 51 SRA dengan tripartite Farrin 2014 yang sudah TERVALIDASI.
**Status berkas ini:** dossier baca primer — **QS 68 dan QS 51 TIDAK dimasukkan
ke prototipe**; keputusan masuk prototipe ada di pengguna.

## Catatan akses (jujur)

- **QS 68** — teks lengkap PDF dibaca langsung via
  `journal.ptiq.ac.id/index.php/alburhan/article/download/53/47`
  (DOI 10.53828/8zax3c53; 16 hlm., 370–385; dibaca 1.206 baris).
  Unduhan via `curl` sempat 403 (Cloudflare) dan `browser_open` sempat 429
  (rate limit, sementara); pembacaan akhirnya berhasil lewat `browser_open`
  ke URL PDF yang sama. Metadata DOI dikonfirmasi via Crossref +
  Semantic Scholar / OpenAlex (satu-satunya PDF OA adalah URL PTIQ itu;
  tidak ada salinan repositori lain).
- **QS 51** — teks lengkap dibaca langsung via salinan 123dok dari artikel
  jurnal (`123dok.com/document/q5mg5kww-...`, hlm. 71–±86; dibaca baris 0–927
  dari 1.447). Unduhan PDF OJS Ar-Raniry
  (`jurnal.ar-raniry.ac.id/.../article/download/16021/pdf/47947`) mengembalikan
  404 berulang meski `pdfUrl` itu tercantum di halaman viewer OJS — berkas
  galeri tampaknya sudah tidak tersedia di server. Bagian akhir artikel
  (§8 tabel ringkasan + bagian 6–7) diverifikasi lewat cuplikan indeks
  pencarian atas salinan 123dok yang sama dan cuplikan gambar Academia.edu
  dari artikel itu — **bukan** dari PDF jurnal; bagian itu diberi label DRAF
  (lihat §2.4).
- **Farrin QS 51** — diverifikasi dari PDF buku di
  `workspace/user/files/Structure_and_Quranic_Interpretation-...pdf`
  (Appendix A, "Chapter 51: The Raisers of Dust", dan Bab tentang QS 50–53),
  dibaca langsung dengan `pdftotext`.

---

## 1. QS 68 Al-Qalam — Zubaidi, Fattah & Asnawi (2023)

**Bibliografi (TERVALIDASI dari PDF):** Sujiat Zubaidi, Dini Amalia Fattah,
Aqdi Rofiq Asnawi, "Munasabah Ayat dalam Surah Al-Qalam Perspektif Semitic
Rhetorical Analysis (SRA)", *Al-Burhan: Jurnal Kajian Ilmu dan Pengembangan
Budaya Al-Qur'an* 23(2), September 2023, hlm. 370–385.
DOI 10.53828/8zax3c53. Ketiganya dari Universitas Darussalam Gontor.
Tujuan eksplisit: menjawab Richard Bell (*The Qur'an Translated…*, 1939,
hlm. 596) yang meragukan koherensi QS 68, khususnya ayat 10–16 dan 51–52.

### 1.1 Skema tingkat tertinggi (TERVALIDASI, hlm. 374, 381–382)

> Satu *sequence* terdiri dari **3 passage dan 8 part**, konstruksi
> **konsentris cermin (AB/x/B′A′)**: Part 1 bersimetri dengan Part 8,
> Part 2 dengan Part 6–7, dan titik pusat teks berada di Passage 2
> (Part 3–5).

| Passage | Rentang | Isi | Peran |
|---|---|---|---|
| Passage 1 | 1–15 | Part 1–2 | A (1) + B (2) |
| Passage 2 | 16–32 | Part 3–4–5 | **x — pusat** (kisah pemilik kebun) |
| Passage 3 | 33–52 | Part 6–7–8 | B′ (6–7) + A′ (8) |

### 1.2 Kedelapan part dengan rentang (TERVALIDASI, hlm. 374–381)

| Part | Rentang | Struktur internal (menurut artikel) | Piece |
|---|---|---|---|
| 1 | **1–7** | Cermin ABC/C′B′A′ (6 segmen) | p1: 1–3; p2: 4–6 — *sic*; segmen: A=1, B=2, C=3, C′=4, B′=5–6, A′=7 |
| 2 | **8–15** | Paralel AB/A′B′ (4 segmen) | p3: 8–9; p4: 10–13; B′ = 14–15 |
| 3 | **16–20** | Cermin AB/B′A′ (4 segmen) | p5: 16–18; p6: 19–20 |
| 4 | **21–24** | Paralel AB/A′B′ (4 segmen) | p7: 20–22; p8: 23–24 |
| 5 | **25–32** | Konsentris paralel AB/x/A′B′ (5 segmen) | p9: 25–27; p10: 28–29 (**x**); p11: 30–32 |
| 6 | **33–39** | Konsentris A/x/A′ | p12: 33–34; p13: 35–36 (**x**); p14: 37–39 |
| 7 | **40–45** | Cermin AB/B′A′ (4 segmen) | p15: 40–41; p16: 42–43; p17: 44–45 |
| 8 | **46–52** | Konsentris A/x/A′ | p18: 46–47; p19: 48–50 (**x**); p20: 51–52 |

**Pemeriksaan ubin (tiling):** 1–7, 8–15, 16–20, 21–24, 25–32, 33–39, 40–45,
46–52 — **menutup QS 68 (52 ayat) tanpa celah dan tanpa tumpang tindih
pada tingkat part** ✓. Jumlah piece 1–20 konsisten dengan penomoran artikel.

**Pasangan cermin dan alasannya (menurut artikel):**
- P1 (1–7) ↔ P8 (46–52): sama-sama tentang tantangan dan kesabaran para
  nabi menyampaikan risalah (Muhammad ↔ Yunus).
- P2 (8–15) ↔ P6–7 (33–45): nasihat/peringatan — jangan ikuti pendusta;
  balasan akhirat, keadilan Allah, kesabaran.
- Pusat P3–5 (16–32): kisah pemilik kebun — "pesan inti" surah.

### 1.3 Celah dan inkonsistensi internal (DRAF — perlu keputusan manusia)

1. **Tumpang tindih ayat 20 pada tingkat piece (DRAF).** Part 3 = 16–20
   (piece 6 = 19–20), tetapi Part 4 piece 7 = **20–22**. Ayat 20 masuk ke
   dua part sekaligus pada tingkat piece, meski batas part 20|21 bersih.
   Kemungkinan salah ketik (piece 7 seharusnya 21–22); belum bisa diputuskan
   dari teks — perlu konfirmasi ke penulis atau keputusan manusia.
2. **B′ terdiri dari dua part (6 dan 7), B hanya satu part (2).**
   Cermin AB/x/B′A′ tidak 1:1 pada tingkat part — artikel sendiri yang
   menyatakan "Part 2 dengan Part 6–7". Ini melemahkan klaim simetri ketat;
   pasangan P2↔P6–7 dibenarkan secara tematik (nasihat/peringatan), bukan
   leksikal.
3. **Salah ketik di Kesimpulan (hlm. 382).** Kesimpulan menulis pusat
   "part 3–5 (ayat 16–22)" — seharusnya **16–32** sesuai tabel passage
   (hlm. 381) dan uraian pusat teks (hlm. 381–382). Koreksi ini
   TERVALIDASI dari dalam artikel sendiri.
4. **Penomoran piece Part 1 janggal.** Artikel menulis Part 1 = "piece 1
   (ayat 1–3), piece 2 (ayat 4–6)" tetapi strukturnya 6 segmen (ABC/C′B′A′)
   atas ayat 1–7 — ayat 7 (A′) tidak tercakup dalam pembagian piece yang
   ditulis. DRAF.
5. **Metode:** satu artikel jurnal SRA (2023), bukan monograf; klaim
   "setiap ayat mampu bersimetri" bersifat interpretatif dan bertumpu pada
   tafsir (Shihab, Razi, Biqa'i, Qurtubi, Ibnu Katsir, Hamka, Qutb,
   Zamakhshari) sebagai saksi simetri — bukan bukti leksikal mandiri.

### 1.4 Putusan QS 68

**SIAP masuk prototipe sebagai model DRAF** (bukan TERVALIDASI), dengan
catatan celah di atas dicantumkan di dalam entri model. Alasan:
rentang kedelapan part lengkap, terverifikasi dari teks primer, dan mengubin
penuh 1–52; surah ini belum digarap Cuypers/Farrin, jadi tidak ada model
bersaing. Yang belum siap: label TERVALIDASI (butuh penyelesaian celah
no. 1 dan 4, dan idealnya pembanding independen). **Tidak dimasukkan
sekarang** — menunggu keputusan pengguna.

**Entri yang disiapkan (bila disetujui):**
QS 68 Al-Qalam — SRA Zubaidi/Fattah/Asnawi 2023 — DRAF — AB/x/B′A′ —
Psg 1–15 / 16–32 / 33–52; P1 1–7, P2 8–15, P3 16–20, P4 21–24, P5 25–32,
P6 33–39, P7 40–45, P8 46–52; pusat 16–32 (kisah kebun).

---

## 2. QS 51 Adz-Dzariyat — Asnawi dkk. (2023) vs Farrin (2014)

### 2.1 Bibliografi SRA (TERVALIDASI)

Aqdi Rofiq Asnawi, Ahmad Suharto, Muhammad Badrun Shahir, Deki Ridho Adi
Anggara, Hannah, "The Coherence of Surah Al-Dzariyat in Perspective of
Semitic Rhetoric", *Jurnal Ilmiah Al-Mu'ashirah* 20(1), Januari–Juni 2023,
hlm. 71–±86. DOI 10.22373/jim.v20i1.16021. Semua penulis dari Universitas
Darussalam Gontor. Tujuan eksplisit: menjawab Richard Bell (1939, hlm. 531)
tentang lompatan antar ayat QS 51; Cuypers disebut belum menggarap QS 51.

### 2.2 Skema SRA — 2 passage, 7 part (TERVALIDASI, §B artikel)

| Passage | Rentang | Part | Rentang | Struktur internal |
|---|---|---|---|---|
| Passage 1 | **1–37** | 1 | **1–14** | Paralel AB/A′B′ (sumpah 1–4,7–9 ↔ akibat 5–6,10–14) |
| | | 2 | **15–19** | Cermin AB/B′A′ (A=15, B=16–17, B′=18, A′=19; orang bertakwa) |
| | | 3 | **20–23** | Konsentris A/B/A′, pusat ayat **21** (tanda-tanda Allah; diri manusia) |
| | | 4 | **24–37** | AB/B′A′ — cermin/paralel (tamu Ibrahim; A=24–25, B=26–27, B′=28–30, A′=31–37) |
| Passage 2 | **38–60** | 5 | **38–46** | Paralel AB/A′B′ (Fir'aun, 'Ad, Tsamud, Nuh) |
| | | 6 | **47–51** | Invers A/A′ (A=47–49 kuasa Allah; A′=50–51 perintah kembali kepada Allah) |
| | | 7 | **52–60** | Cermin AB/B′A′ (A=52–53, B=54–55, B′=56–58, A′=59–60) |

**Pemeriksaan ubin:** 1–14, 15–19, 20–23, 24–37, 38–46, 47–51, 52–60 —
**menutup 1–60 tanpa celah dan tanpa tumpang tindih** ✓.

**Isi tiap part (dari tabel §8):** A 1–14 kepastian Hari Kiamat dan akibat
bagi pendusta; B 15–19 pahala dan ciri orang bertakwa; C 20–23 tanda dan
keagungan Allah; 24–37 kisah tamu Ibrahim; C′ 38–46 kisah sebagian nabi
(kaum yang dibinasakan); B′ 47–51 kuasa Allah di alam; A′ 52–60 pendusta
rasul dan hukuman bagi orang zalim.

### 2.3 Farrin 2014 — tripartite TERVALIDASI (diverifikasi dari PDF buku)

**Koreksi atas tugas:** Farrin melabelinya **A / B / A′** (bukan A/B/C).
Appendix A, "Chapter 51: The Raisers of Dust" (hlm. Appendix A):

| Seksi Farrin | Rentang | Isi (ringkasan Appendix A) |
|---|---|---|
| **A** | **1–23** | Sumpah bahwa Kiamat datang; pendusta dihukum Api; orang bertakwa di surga; tanda di bumi dan diri; rezeki di langit; sumpah Tuhan langit-bumi bahwa pesan itu benar |
| **B** | **24–46** | Bukti rahmat: malaikat mengunjungi Ibrahim (kabar anak berilmu); bukti hukuman: kaum Luth/Sodom-Gomora, Fir'aun, 'Ad, Tsamud, Nuh |
| **A′** | **47–60** | Allah membangun langit, menghampar bumi, menciptakan pasangan; perintah kembali kepada Allah; peringatan bermanfaat bagi mukmin; jin-manusia dicipta untuk beribadah; Allah Pemberi rezeki; celaka bagi kafir pada Hari yang dijanjikan |

Dukungan dari teks utama (Bab QS 50–53): QS 50–51 dan 52–53 adalah dua
pasangan surah; Nuh disebut pertama di 50:12 dan terakhir di tengah QS 51
(51:46); kata *dhikr* (peringatan) muncul di penutup QS 50 (50:45) dan
QS 51 (51:55) — mengikat pasangan 50–51. Struktur ini **sudah TERVALIDASI
di prototipe** sebagai tripartite A–B–A′.

### 2.4 Celah internal artikel SRA QS 51 (DRAF)

1. **Rumus tingkat atas tidak cocok dengan pembagian 7 part.**
   Abstrak dan §B menyebut konstruksi cermin **ABC/C′B′A′** (6 slot, tanpa
   pusat), tetapi artikel membagi **7 part**. §8 ("An application of the
   method…") menulis "two passages, each of which has three parts" — juga
   6 part, bertentangan dengan 7 part di §B. Tabel §8 memetakan:
   A=1–14, B=15–19, C=20–23, [24–37], C′=38–46, B′=47–51, A′=52–60.
   Rekonstruksi paling koheren: **24–37 (Ibrahim) adalah pusat x**,
   sehingga bentuk sebenarnya **ABC/x/C′B′A′** (konsentris cermin, sama
   seperti QS 68) — tetapi artikel tidak pernah menulis "x" untuk QS 51,
   dan label 24–37 dalam tabel §8 terbaca rancu akibat OCR
   ("C Verses 24–37"). Status pusat 24–37: **DRAF, perlu baca langsung
   PDF jurnal** (saat ini 404 di server Ar-Raniry).
2. **Part 2: label internal bertentangan.** Disebut "mirror AB/B′A′"
   lalu di kalimat berikutnya "mirror AB/A′B′". Segmennya sendiri jelas
   (A=15, B=16–17, B′=18, A′=19) — yang pertama (AB/B′A′) yang cocok.
3. **Part 4: disebut "parallelism AB/B′A′" lalu "mirror symmetry
   A-B-B′A′".** Terminologi tidak konsisten; isinya cermin.
4. **Segmen internal Part 5 (38–46) belum terverifikasi** — tabel 5
   artikel terpotong pada batas bacaan yang tersedia (baris 927/1447
   salinan 123dok); hanya strukturnya (paralel AB/A′B′) yang terverifikasi.
5. **Pembagian passage tidak simetris:** Passage 1 memuat 4 part
   (A, B, C, + pusat 24–37), Passage 2 memuat 3 part (C′, B′, A′).
   Cermin tidak membelah surah di tengah passage.

### 2.5 Perbandingan langsung — Farrin vs SRA (berbasis rentang ayat)

| Batas | Farrin (A/B/A′) | SRA (7 part) | Sepakat? |
|---|---|---|---|
| 14\|15 | di dalam A | batas Part 1\|2 | — (SRA memotong di dalam A Farrin) |
| 19\|20 | di dalam A | batas Part 2\|3 | — |
| **23\|24** | **batas A\|B** | **batas Part 3\|4** | **YA — kedua model memotong di sini** |
| **37\|38** | di dalam B | **batas Passage 1\|2** | **TIDAK — titik sengketa utama** |
| **46\|47** | **batas B\|A′** | **batas Part 5\|6** | **YA — kedua model memotong di sini** |
| 51\|52 | di dalam A′ | batas Part 6\|7 | — |

**Pemetaan isi:**

- Farrin A (1–23) = SRA Part 1+2+3 (1–14, 15–19, 20–23) — sama persis.
- Farrin B (24–46) = SRA Part 4+5 (24–37 + 38–46) — Farrin menyatukan
  kisah Ibrahim dengan kisah kaum yang dibinasakan dalam satu pusat;
  SRA memisahnya di batas passage 37|38.
- Farrin A′ (47–60) = SRA Part 6+7 (47–51 + 52–60) — sama persis.
- Kedua model sepakat pada batas luar pusat (23|24 dan 46|47) dan pada
  isi tiga blok besar; **mereka berselisih hanya pada satu hal: apakah
  38–46 (Fir'aun, 'Ad, Tsamud, Nuh) termasuk dalam blok tengah bersama
  Ibrahim (Farrin), atau membuka paruh kedua surah (SRA).**

**Putusan: KEDUANYA BISA BERDAMPINGAN sebagai dua model bersaing —
salah satu TIDAK harus diganti.** Alasan:

1. Keduanya mengubin penuh 1–60 tanpa celah; keduanya punya pembenaran
   tematik yang dapat dibaca dari teks (Farrin: B adalah satu blok "bukti
   rahmat + bukti hukuman" dari para nabi terdahulu; SRA: 38–46 membuka
   passage 2 sebagai C′ yang berpasangan dengan C 20–23, tanda-tanda
   kuasa Allah).
2. Keduanya sepakat pada 2 dari 3 batas utama (23|24, 46|47) — ini
   model yang bersaing secara sempit (satu batas), bukan dua teori yang
   saling meniadakan.
3. Preseden lab: QS 33 sudah dicatat dengan dua varian DRAF; QS 2
   Baqarah menyimpan skema Farrin 2010 sebagai varian di samping Farrin
   2014. Pola "model utama + varian bersaing" sudah menjadi praktik lab.
4. **Tetapi hierarkinya jelas dan tidak boleh dibalik:** Farrin tetap
   model utama **TERVALIDASI** (monograf 2014, Appendix A, plus dukungan
   pasangan QS 50–51 di Bab QS 50–53 dan Appendix B). SRA masuk — bila
   disetujui pengguna — hanya sebagai **varian DRAF bersaing**, dengan
   celah §2.4 dicantumkan. Alasan hierarki: artikel SRA punya inkonsistensi
   rumus tingkat atas (§2.4 no. 1) yang belum terselesaikan; Farrin tidak
   punya masalah setara pada QS 51.
5. Yang **tidak boleh** dilakukan: menggabungkan keduanya menjadi satu
   skema hibrida (mis. memakai batas SRA 37|38 di dalam B Farrin), atau
   menaikkan SRA ke TERVALIDASI tanpa menyelesaikan celah §2.4 no. 1.

**Entri yang disiapkan (bila disetujui):** QS 51 Adz-Dzariyat — varian
bersaing DRAF (SRA Asnawi dkk. 2023) — 2 passage (1–37 / 38–60), 7 part:
1–14, 15–19, 20–23, 24–37, 38–46, 47–51, 52–60; rumus tingkat atas
DRAF: ABC/x/C′B′A′ (pusat 24–37, perlu konfirmasi) vs klaim artikel
ABC/C′B′A′. Model utama tetap Farrin A 1–23 / B 24–46 / A′ 47–60
TERVALIDASI.

---

## 3. Ringkasan label

| Klaim | Status | Sumber |
|---|---|---|
| QS 68: 3 passage, 8 part, AB/x/B′A′ | TERVALIDASI | PDF Al-Burhan 23(2) 2023, hlm. 374, 381–382 |
| QS 68: rentang 8 part (1–7, 8–15, 16–20, 21–24, 25–32, 33–39, 40–45, 46–52) | TERVALIDASI | PDF, hlm. 374 |
| QS 68: passage 1–15 / 16–32 / 33–52 | TERVALIDASI | PDF, hlm. 381 |
| QS 68: piece 7 Part 4 = 20–22 (tumpang tindih ayat 20) | DRAF (inkonsistensi internal) | PDF, hlm. 376–377 |
| QS 68: kesimpulan "pusat 16–22" | Salah ketik; benar 16–32 | PDF, hlm. 381–382 |
| QS 68 siap masuk prototipe | DRAF (siap sebagai model DRAF) | Putusan koordinator §1.4 |
| QS 51 SRA: 2 passage (1–37 / 38–60), 7 part + rentangnya | TERVALIDASI | Artikel Al-Mu'ashirah 20(1) 2023 §B |
| QS 51 SRA: struktur internal Part 1–4, 6, 7 | TERVALIDASI | Artikel §B.1–4, §B.6–7 + cuplikan §8 |
| QS 51 SRA: segmen internal Part 5 (38–46) | DRAF (belum terbaca) | Tabel 5 terpotong |
| QS 51 SRA: rumus tingkat atas ABC/C′B′A′ vs ABC/x/C′B′A′ | DRAF (bertentangan di dalam artikel) | Abstrak vs §8 vs §B |
| QS 51 Farrin: A 1–23 / B 24–46 / A′ 47–60 | TERVALIDASI (sudah di prototipe) | PDF Farrin, Appendix A |
| QS 51: Farrin vs SRA | Dua model bersaing; berdampingan, Farrin utama | Perbandingan §2.5 |

## 4. Yang masih terbuka (untuk pengguna / tim lanjut)

1. **Keputusan pengguna:** (a) masukkan QS 68 sebagai model DRAF?
   (b) masukkan QS 51 SRA sebagai varian DRAF bersaing di samping Farrin
   TERVALIDASI, atau tolak?
2. **Konfirmasi QS 68 celah no. 1:** piece 7 Part 4 (20–22) vs batas
   part 20|21 — kemungkinan salah ketik; perlu tanya penulis atau
   keputusan manusia (opsi: piece 7 = 21–22).
3. **Konfirmasi QS 51 §8:** baca langsung PDF jurnal Ar-Raniry bila
   server pulih (saat ini 404) untuk memastikan status pusat 24–37 dan
   segmen Part 5; sampai saat itu rumus tingkat atas QS 51 SRA tetap DRAF.
4. **Koreksi tugas:** Farrin QS 51 adalah A/B/**A′** (bukan A/B/C) —
   mohon perbaiki bila label "C 47–60" sudah tertulis di tempat lain.
