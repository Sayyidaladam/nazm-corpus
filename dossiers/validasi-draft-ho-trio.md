# Validasi DRAF Heavenly Order Trio — Al-Kahf (QS 18), Al-Mulk (QS 67), Al-Qasas (QS 28)

**Tanggal:** 30 November 2026 (lanjut 1 Desember 2026 dini hari)
**Tim:** tim validasi Heavenly Order trio
**Berkas yang dibaca dulu (agar tidak mengulang kerja):** `penutup-hijau-cepat.md`,
`dossier-geometri-model-lain-2.md`, `penutup-kuning-sisa.md`, `penutup-semua-hijau.md`,
plus dossier dasar `dossier-geometri-kahf-nur.md`, `dossier-geometri-muminun-qasas.md`,
`dossier-geometri-yusuf-mulk.md`, `penutup-kuning-heavenly-order.md` (via sintesis),
`penutup-hijau-heavenly-order.md` (via sintesis).
**Standar:** TERVALIDASI = skema sebagaimana ditulis sumber primer yang dibaca langsung
(bukan validasi kebenaran skema). Teks Arab dari Tanzil v1.1. Tidak ada hibrida skema bersaing.

## 0. Batas keras yang dipegang (keputusan pengguna 2026-11-30 — tidak dilanggar)

- **K4:** Heavenly Order/Bayyinah TIDAK cukup untuk TERVALIDASI — skema Kahf, Mulk, Qasas tetap DRAF.
- **K1:** Kahf D↔D′ tetap DRAF sebagai pasangan cermin (tautan sekuensial D→D′ tetap TERVALIDASI).
- **K2:** Mulk tetap DRAF 0/6; pusat DISPUTED dengan 4 kandidat, tidak ada yang dipilih.
- **K3:** fungsi Y Qasas (28:64) sebagai pusat tetap DRAF.

**Hasil putaran ini: 0 skema cincin naik ke TERVALIDASI.** Yang naik adalah satu
**kaitan awal–akhir** (Kahf, mengikuti preseden Nur 24:1↔24:64 dan Qasas 28:88),
dan yang ditemukan adalah serangkaian datum primer baru — sebagian besar justru
**melemahkan** batas-batas internal skema, plus dua penguat (Mulk 11|12; Qasas bingkai
saksi kedua) dan satu saksi pusat bersaing dari Farrin sendiri (Kahf 18:56).

## 1. Sumber primer yang dibaca langsung pada putaran ini

| # | Sumber | Yang dibaca | Cara |
|---|---|---|---|
| 1 | Farrin 2014, PDF pengguna (`workspace/user/files/Structure_and_Quranic_Interpretation-....pdf`, 179 hlm.) | Appendix B lengkap (pasangan 18–19, 27–28, 67–68) + Appendix C lengkap (kelompok 16–21, 25–32, 67–72); grep seluruh teks | `pdftotext` + grep atas berkas PDF pengguna; nomor halaman di bawah adalah **nomor halaman PDF**, bukan halaman cetak (belum diverifikasi) |
| 2 | al-Biqa'i, *Nazm al-Durar*, Forghan QS 18 | Ayat 5 (kutipan Ibn al-Zubayr), 27, 28, 32, 54, 56, 59, 60, 100, 101, 109, 110 | `browser.open` forghan.com/ar/tafsir/74/18 (2.071 baris), dibaca langsung |
| 3 | al-Biqa'i, *Nazm al-Durar*, Forghan QS 28 | Ayat 53, 56, 57, 69, 76 (+ maqsud & kutipan Ibn al-Zubayr di ayat 3) | `browser.open` forghan.com/ar/tafsir/74/28 (2.035 baris), dibaca langsung |
| 4 | al-Biqa'i, *Nazm al-Durar*, Forghan QS 67 | Ayat 12, 15, 16, 22, 23, 24, 25, 29, 30 | `browser.open` forghan.com/ar/tafsir/74/67 (762 baris), dibaca langsung |
| 5 | al-Suyuti, *Marasid al-Matali'*, entri Qasas, Kahf, Mulk | Entri QS 28, QS 18, QS 67 | Terjemahan Inggris Yaqeen Institute atas cetakan 1426 H (tahqiq al-'Askar, Dar al-Minhaj) — **bukan** teks Arab langsung; lihat catatan §6.3. Entri Arab QS 18 dan QS 28 sudah dibaca langsung tim sebelumnya (Marasid Arab QS 2–20 via usul.ai; QS 16–35 via Quranpedia/Shamela no. 38158) |
| 6 | Basaere (sura.basaere.com), kartu QS 67 | Peta 5 poros surah (Dr. Mustafa Ya'qub) | `browser.open` sura.basaere.com/k/67, dibaca langsung |

**Temuan grep atas PDF Farrin:** kata "Kahf", "Qasas", "Mulk" (dan "al-Mulk"/"al-Qasas")
**tidak muncul satu kali pun** dalam seluruh teks buku (5.363 baris ekstraksi).
Farrin tidak pernah membahas ketiga surah ini sebagai cincin intra-surah. Satu-satunya
perlakuan Farrin atas ketiganya adalah pasangan antar-surah (Appendix B) dan kelompok
antar-surah (Appendix C) — plus satu kalimat tentang 18:56 sebagai "central verse"
(lihat §2.8).

---

## 2. AL-KAHF (QS 18) — skema HO 8 segmen (model utama prototipe)

Skema: A 1–8 / B 9–26 / C 27–31 / D 32–44 / D′ 45–53 / C′ 54–59 / B′ 60–99 / A′ 100–110,
pusat pasangan D/D′. Semua rentang sudah terverifikasi verbatim dari HO pada putaran
sebelumnya; yang diuji di sini adalah **dukungan primer untuk pasangan dan batasnya**.

### 2.1 (a) NAIK ke TERVALIDASI — kaitan awal–akhir 18:1 ↔ 18:109–110 (bukan pasangan blok)

**Bukti primer 1 — al-Biqa'i, penutup QS 18 (Forghan, ayat 110, dibaca langsung):**

> *"wa-qad inṭabaqa ākhir al-sūrah ʿalā awwalihā"* — "sungguh akhir surah ini telah
> tepat mengenai awalnya"

Konteks: al-Biqa'i menutup surah dengan menyatakan akhir surah (kalimat-kalimat Allah
yang tak habis, 18:109, + wahyu kepada Nabi yang manusia, 18:110) cocok dengan awalnya
(Kitab yang diturunkan kepada hamba-Nya, 18:1). Ini pernyataan eksplisit
awal↔akhir dari sumber klasik, dibaca langsung.

**Bukti primer 2 — al-Suyuti, *Marasid al-Matali'*, entri "Al-Kahf, Maryam, & ṬāHā":**
"They all open and conclude by mentioning the Qur'an and *dhikr* (remembrance)."
Catatan kaki Yaqeen: Kahf dibuka dengan pujian kepada Allah atas penurunan Kitab
(18:1) dan ditutup dengan penegasan tinta seluas lautan pun tak cukup menulis
kalimat Allah (18:109), lalu Nabi hanyalah manusia penerima Kitab (18:110).
Entri Arab QS 18 sudah dibaca langsung tim sebelumnya (Marasid Arab QS 2–20);
terjemahan Yaqeen ini mengonfirmasi isinya.

**Status yang direkomendasikan:** kaitan awal–akhir 18:1↔18:109–110 → **TERVALIDASI**
(sebagai kaitan eksplisit, mengikuti preseden Nur 24:1↔24:64 dan Qasas 28:88).
**Pasangan blok A↔A′ (1–8 ↔ 100–110) tetap DRAF** — tidak satu pun dari kedua sumber
itu membahas blok 1–8 dan 100–110 sebagai kesatuan berpasangan.

### 2.2 (b) TETAP DRAF — B↔B′ (9–26 ↔ 60–99), dan kini LEBIH LEMAH

**Bukti baru yang melemahkan (al-Biqa'i, Forghan QS 18, dibaca langsung):**

- **18:60 di-ʿaṭf-kan eksplisit ke 18:50** (bukan ke 54–59, bukan awal baru):
  *"fa-qāla taʿālā ʿāṭifan ʿalā qawlihi subḥānahu 'wa-idh qulnā li-l-malā'ikah'
  [18:50]: 'wa-idh... qāla Mūsā'"*.
  Rantai sekuensial 45→50→60 yang dicatat putaran sebelumnya kini terverifikasi
  langsung oleh tim ini. Artinya: kisah Musa–Khidr adalah **lanjutan dari pasal
  Iblis (D′)**, bukan cermin baru atas kisah Ashab al-Kahf (B).
- Pembuka komentar 18:60 merangkai Musa–Khidr sebagai konsekuensi pembahasan
  *baʿth* dan dalil-dalil sebelumnya (45–59): *"lammā qaddama al-kalām ʿalā al-baʿth...
  fa-dhakara qiṣṣat Mūsā maʿa al-Khaḍir"*.
- **18:28 mengikat C kembali ke B dan A:** al-Biqa'i pada 18:28 merujuk kisah
  Ashab al-Kahf (*"kamā kāna li-ahl al-kahf baʿda baʿthihim..."*) dan 18:7
  (*"turīdu zīnat al-ḥayāh al-dunyā"* merujuk 18:7) — C (27–31) dibaca sebagai
  kelanjutan B, bukan pasangan cermin B′.

**Farrin (Appendix B, pasangan 18–19, PDF hlm. 119, dibaca langsung):** Farrin
memasangkan 18:60–82 (pengajaran Musa) dengan Maryam 19:51–52 — **antar-surah**,
bukan intra-surah. Ia memperlakukan 60–82 sebagai satu unit (konsisten dengan B′
memuat Musa–Khidr), tetapi tidak memberi dukungan apa pun untuk cermin B↔B′.

**Yang masih kurang:** satu saksi (klasik atau modern primer) yang memasangkan
9–26 dengan 60–99 sebagai cermin. Tidak ditemukan pada putaran ini.

### 2.3 (b) TETAP DRAF — C↔C′ (27–31 ↔ 54–59), dan kini LEBIH LEMAH

**Bukti baru yang melemahkan (al-Biqa'i, Forghan QS 18, dibaca langsung):**

- **18:54 adalah ʿaṭf atas materi sebelumnya:** *"ʿaṭafa ʿalā dhālika:
  'wa-laqad ṣarrafnā'"* — 54 melanjutkan pembahasan perumpamaan/dalil 45–53;
  *"ṣarrafnā... min kulli mathal"* merujuk kembali ke perumpamaan yang baru
  diberikan (kebun + dunia fana). **Tidak ada rujukan ke 27–31.**
- **18:32 adalah ʿaṭf atas 18:29** (di dalam C): *"ʿaṭafa ʿalā qawlihi taʿālā
  'wa-qul al-ḥaqqu min rabbikum' [18:29]"* — perumpamaan dua kebun dihadirkan
  sebagai penjelasan atas 29, lengkap dengan rujukan balik ke 18:7 dan 18:28.
  Batas C|D (31|32) dijembatani secara eksplisit.
- **Ibn al-Zubayr, *al-Burhan*, dikutip al-Biqa'i pada 18:5** (Forghan, dibaca
  langsung): urutan surah menurut Ibn al-Zubayr adalah — kisah Ashab al-Kahf,
  lalu Dhul-Qarnayn, *"wa-qad fuṣilat bayna al-qiṣṣatayn bi-mawāʿiẓ wa-āyāt...
  ʿalā atamm irtibāṭ, wa-ajall ittisāq"* (dipisahkan oleh nasihat-nasihat dengan
  keterkaitan paling sempurna) — termasuk di antaranya kisah dua lelaki dan dua
  kebun — *"thumma aʿqaba dhālika bi-ḍarb mathal al-ḥayāh al-dunyā"*
  (kemudian diikuti dengan perumpamaan kehidupan dunia, 18:45) — *"wa-ʿaqqaba
  tilka al-āyāt bi-qiṣṣat Mūsā wa-l-Khaḍir"* (kemudian diikuti ayat-ayat itu
  dengan kisah Musa dan Khidr). **Ini urutan linear, bukan cermin:**
  kebun → perumpamaan dunia → Musa–Khidr → Dhul-Qarnayn. Saksi klasik kedua
  (Ibn al-Zubayr, melalui al-Biqa'i) untuk **tautan sekuensial** kebun→dunia
  fana — bukan untuk pasangan cermin C↔C′.

**Yang masih kurang:** saksi yang memasangkan 27–31 dengan 54–59. Tidak ditemukan.

### 2.4 (b) TETAP DRAF — pasangan cermin D↔D′ (32–44 ↔ 45–53) [K1 berdiri]

Tautan sekuensial D→D′ tetap TERVALIDASI (al-Biqa'i 18:45–46, putaran sebelumnya).
**Penguat baru:** kutipan Ibn al-Zubayr di atas (§2.3) adalah saksi klasik kedua
untuk tautan sekuensial yang sama (kebun → perumpamaan dunia fana sebagai
generalisasi). Status cermin D↔D′ tidak berubah: **tetap DRAF** (K1).
Tidak ada bukti baru yang mengubah K1 ke arah mana pun.

### 2.5 (b) TETAP DRAF — batas-batas internal, kini hampir semuanya dijembatani klasik

| Batas | Temuan baru putaran ini (al-Biqa'i, Forghan QS 18, dibaca langsung) | Dampak |
|---|---|---|
| B\|C 26\|27 | 18:27: *"ḥasuna taʿqībuhu bi-qawlihi ʿaṭfan ʿalā 'qul Allāhu aʿlam' [18:26]"* — 27 adalah ʿaṭf atas 26; 27 juga menyebut *"fī qiṣṣat ahl al-kahf"* | Dijembatani eksplisit — melemahkan |
| C\|D 31\|32 | 18:32 ʿaṭf atas 18:29 (lihat §2.3) | Dijembatani eksplisit — melemahkan |
| D′\|C′ 53\|54 | 18:54 ʿaṭf atas materi sebelumnya (lihat §2.3); 18:59 ʿaṭf atas 18:58 (*"lahum mawʿid"*) | Dijembatani eksplisit — melemahkan |
| C′\|B′ 59\|60 | 18:60 ʿaṭf atas 18:50 (lihat §2.2) | Dijembatani eksplisit — melemahkan |
| B′\|A′ 99\|100 | 18:100 tanpa penanda ʿaṭf, tetapi *"wa-ʿaraḍnā jahannam yawma'idhin ay idh jamaʿnāhum li-dhālika"* — 100 adalah kelanjutan adegan penghimpunan di 99; 18:101 merujuk balik ke 18:7–8 (perhiasan bumi sebagai dalil Kiamat) | Tanpa penanda putus; 100 kelanjutan 99 — melemahkan ringan |

**Kesimpulan batas Kahf:** tidak satu pun batas internal skema 8 segmen yang
didukung sebagai jeda oleh al-Biqa'i; kelima batas di atas justru dijembatani
rantai *lammā/ʿaṭafa*-nya. Ini konsisten dengan posisi lab (al-Biqa'i membaca
sekuensial), tetapi kini terdokumentasi batas demi batas dengan kutipan verbatim.
Skema HO sebagai skema tematik tidak terbantahkan oleh ini — tetapi
**batas-batasnya bersandar sepenuhnya pada HO**, tanpa saksi klasik.

### 2.6 (b) TETAP DRAF — batas A–D punya saksi modern kedua (tidak berubah)

Temuan putaran sebelumnya tetap berdiri (Quran Architecture sebagai saksi modern
kedua untuk batas A–D). Tidak ada bukti baru untuk kesatuan B′ (60–99).

### 2.7 (c) BUTUH KEPUTUSAN PENGGUNA — Farrin menunjuk 18:56 sebagai "central verse"

**Bukti primer baru (Farrin 2014, Appendix C, kelompok 16–21, PDF pengguna hlm. 133,
dibaca langsung):**

> "Chapter 18, The Cave, begins and ends with references to revelation. Also, as
> Abdel Haleem has noted, 'the Qur'anic view of prophets is summed up in Q. 18:56;
> We only send messengers to bring good news and deliver warning.'
> **This central verse plainly states the purpose of revelation.**"

**Analisis jujur:**

- Ini pernyataan Farrin sendiri (mengutip Abdel Haleem) yang menyebut **18:56
  sebagai "central verse" QS 18**. Ayat 56 terletak di dalam **C′ HO (54–59)**
  dan di dalam **D AyahGuide 7 segmen (45–59)** — di luar pusat HO D/D′
  (32–44 / 45–53).
- Nuansa yang wajib dicatat: dalam bagian yang sama Farrin juga menyebut 16:64
  sebagai *"the central verse"* QS 16 dan 20:67–68 sebagai *"the center of the
  chapter"* QS 20. Polanya menunjukkan Farrin memakai "central verse" untuk
  **ayat tengah aritmetik** surah (16:64 dari 128 ayat; 18:56 dari 110 ayat).
  Jadi bobotnya adalah "ayat tengah menurut Farrin/Abdel Haleem", bukan bukti
  cincin. Meski begitu, ini adalah **saksi pusat bersaing yang berasal dari
  Farrin sendiri** — lebih kuat sumbernya daripada pusat HO — dan bertentangan
  dengan penempatan pusat di D/D′.
- Koreksi pencatatan lama (sudah dicatat putaran sebelumnya, dikonfirmasi):
  klaim "18:56 *central verse*" terletak di C′ HO (54–59), bukan di D/D′ —
  tidak boleh dipakai sebagai saksi pusat D/D′.

**Rekomendasi tim: catat 18:56 sebagai saksi pusat bersaing** (Farrin 2014,
Appendix C, mengutip Abdel Haleem) dalam catatan model Kahf, dengan label jujur
"ayat tengah menurut Farrin/Abdel Haleem — bukan bukti cincin". **Jangan ubah
pusat HO D/D′** tanpa keputusan pengguna (keputusan K5). Keputusan ini berdampingan
dengan K1: bila pengguna menerima 18:56 sebagai pusat, pusat HO D/D′ kehilangan
satu-satunya klaim "pusat" yang tersisa di luar HO sendiri.

### 2.8 (b) TETAP DRAF — Farrin Appendix B/C: hanya antar-surah

- **Appendix B, pasangan 18–19 (PDF hlm. 119):** kisah mukjizat di awal
  (18:9–26 ↔ 19:2–36); pemberontakan Iblis (18:50 ↔ 19:44); pengajaran Musa
  (18:60–82 ↔ 19:51–52); penolakan klaim anak Tuhan di ujung luar
  (18:4–5 ↔ 19:88–95). Antar-surah saja.
- **Appendix C, kelompok 16–21:** QS 18 sebagai anggota kelompok wahyu;
  18–19 sebagai pasangan tengah kelompok. Antar-surah saja.
- Tidak ada pembahasan cincin intra-surah QS 18 oleh Farrin.

### 2.9 Catatan — K-05 (HO Kahf Part 2)

Seri Substack HO tentang Kahf kini berjalan sampai **Part 10** ("And that concludes
our study of *Sūrat al-Kahf!*"), jadi Part 2 (B/B′) hampir pasti sudah terbit.
**Tidak dibaca pada putaran ini:** di bawah K4, membaca HO hanya mengonfirmasi
konsistensi internal HO dan tidak dapat mengubah status apa pun. Ditandai sebagai
tindak lanjut opsional berperioritas rendah.

---

## 3. AL-MULK (QS 67) — skema lab 7 segmen, 0/6

Skema lab: A 1–5 / B 6–11 / C 12–15 / D 16–21 (pusat) / C′ 22–24 / B′ 25–28 /
A′ 29–30. Skema bersaing: HO 6 segmen (pusat C 16–22); AyahGuide ring
(D 15–21, C′ 22, B′ 23–27); QuranReflect (pusat 22); AyahGuide waves (12 sebagai
*"quiet center"*). Pusat tetap DISPUTED (K2).

### 3.1 (b) TETAP DRAF — A↔A′ (1–5 ↔ 29–30) sebagai pasangan blok; D-08 DITUTUP (negatif)

**Bukti baru yang melemahkan blok A′ (al-Biqa'i, Forghan QS 67, dibaca langsung):**

- **67:29 diperiksa langsung — hasilnya negatif untuk blok A′.** Al-Biqa'i
  membuka 29 dengan *"wa-lammā kāna lā yaqdiru ʿalā al-taʿmīm bi-l-niʿmah
  illā man kāna ʿāmm al-qudrah wa-l-niʿmah wa-l-raḥmah..."* — 29 dihadirkan
  sebagai konsekuensi pembahasan nikmat/rahmat sebelumnya (ayat 28: siapa yang
  melindungi orang kafir; siapa yang mampu meratakan nikmat), **bukan** sebagai
  rujukan balik ke pembuka 1–2. Ayat 29 terikat sekuensial ke 28, bukan ke bingkai
  penutup. **D-08 ditutup: 67:29 tidak mendukung A′ sebagai satu unit.**
- **67:30 dikonfirmasi ulang verbatim** (Forghan, dibaca langsung):
  *"faqad rajaʿa dhālika al-ākhar... wa-ʿānaqahu ʿalā aḥsan wajh wa-akmal"* —
  konfirmasi ketiga atas pembalikan koreksi D-07. Kaitan ayat 67:1–2 ↔ 67:30
  tetap TERVALIDASI tematik; blok 1–5 vs 29–30 tetap DRAF.
- **Entri *Marasid* QS 67** ("It begins with mentioning His great power, (67:1)
  and concludes with the same concept... 'Who [else] could then bring you
  flowing water?' (67:30)") dibaca pada putaran ini **hanya melalui terjemahan
  Inggris Yaqeen** atas cetakan 1426 H yang sama. Teks Arab entri QS 67 belum
  dibaca langsung (bacaan Arab Marasid tim sebelumnya mencakup QS 2–20 dan
  QS 16–35, bukan 67). Lihat §6.3 — ini celah yang tersisa pada kaki Suyuti
  dari kaitan A↔A′.

**Yang masih kurang:** saksi yang membahas 29–30 sebagai satu blok penutup yang
merujuk ke 1–5. Tidak ditemukan; bukti yang ada justru mengikat 29 ke 28.

### 3.2 (b) TETAP DRAF — B↔B′ (6–11 ↔ 25–28)

Tidak ada saksi cermin baru. Bukti sekuensial yang melemahkan (al-Biqa'i,
Forghan QS 67, dibaca langsung): 25 dihadirkan sebagai respons atas nasihat
yang telah disampaikan (*"wa-lammā kāna al-taqdīr: fa-laqad ablaga subḥānahu
fī waʿẓihim..."*), dan al-Biqa'i mencatat kemungkinan *"wa-yaqūlūn"* (25)
sebagai *ḥāl* dari waw pada *"[bal] lajjū"* (21) — ikatan gramatikal 25↔21
yang melintasi 22–24. Farrin Appendix B 67–68 (PDF hlm. 125) mengaitkan 67:27
dengan 68:43 (antar-surah), bukan dengan 6–11.

### 3.3 (a) PENGUAT BARU — batas B|C 11|12 didukung klasik; (b) C↔C′ tetap DRAF

**Bukti primer baru (al-Biqa'i, Forghan QS 67 ayat 12, dibaca langsung):**

> *"wa-lammā dhakara subḥānahu ahl al-muʿāmalah bi-ṣifat al-ʿizzah...,
> **atbaʿahum aḍdādahum**..."* — "ketika Dia telah menyebut orang-orang yang
> diperlakukan dengan sifat keperkasaan (6–11)... Dia **mengikuti mereka dengan
> lawan-lawan mereka** (12: orang-orang yang takut kepada Tuhan mereka...)".

Ini **penanda kontras eksplisit** di batas 11|12 — satu-satunya batas internal
trio ini yang didukung sebagai jeda nyata oleh sumber klasik pada putaran ini.
Sebelumnya batas yang didukung klasik hanyalah 15|16 (belokan *"wa-lammā lam
yakun baʿda al-istiʿṭāf illā al-indhār"*, 67:16).

**Status:** batas B|C (11|12) kini tercatat sebagai **jeda yang didukung klasik**
(penanda kontras *aḍdād*). **Pasangan cermin C↔C′ (12–15 ↔ 22–24) tetap DRAF**
— penanda kontras mendukung *pemisahan* 11|12, bukan *pemasangan* 12–15 dengan
22–24. Tidak ada saksi yang memasangkan keduanya.

### 3.4 (b) TETAP DRAF — pusat D 16–21; sengketa pusat TETAP DISPUTED [K2 berdiri]

**Bukti baru — menguatkan sisi "22 termasuk pusat" (16–22), bukan sisi 16–21:**

- **al-Biqa'i, Forghan QS 67 ayat 22 (dibaca langsung):** *"wa-lammā kāna hādhā
  fiʿlu man lā baṣara lahu wa-lā baṣīrah, **sabbaba ʿanhu** qawluhu mumaththilan
  li-l-muwaḥḥid wa-l-mushrik bi-sālikayn..."* — "ketika ini (21: *bal lajjū
  fī ʿutuwwin wa-nufūr*, terus-menerus dalam kesombongan) adalah perbuatan
  orang yang tak punya penglihatan, **Dia menyebabkan mengikuti darinya**
  firman-Nya yang memberi perumpamaan dua pejalan (22)..." Ayat 22 secara
  eksplisit dihadirkan sebagai **perumpamaan atas ayat 21** — jembatan
  sekuensial *"sabbaba ʿanhu"* melintasi batas 21|22. Ini mendukung pembacaan
  HO/QuranReflect/Basaere bahwa 22 adalah penutup blok pusat, bukan awal C′.
- **Basaere, kartu QS 67 (dibaca langsung):** peta 5 poros (Dr. Mustafa Ya'qub):
  1–5 / 6–11 / 12–15 / **16–22** / 23–30. Pembagian modern keempat yang
  menaruh 16–22 sebagai satu blok (setelah HO, QuranReflect, Quran Architecture
  15–22). Bobot: saksi modern tunggal (kartu surah, bukan peer-review);
  perincian per skema bernama di halaman itu tidak seluruhnya transparan
  (lima pembagian bernama dicantumkan, tetapi rentang per skema tidak
  ditampilkan satu per satu dalam teks yang terbaca).
- **Batas C′|B′ 24|25 dijembatani** (lihat §3.2): 25 merespons nasihat
  sebelumnya dan mungkin terikat gramatikal ke 21.
- **Batas B′|A′ 28|29 dijembatani** (lihat §3.1): 29 terikat ke 28; ditambah
  datum kecil Farrin Appendix C kelompok 67–72 (PDF pengguna, dibaca langsung):
  pertanyaan *"Do you see?"* muncul **dua kali** di 67:28 dan 67:30
  (*"qul ara'aytum"* di kedua ayat) — 28 dan 30 membentuk pasangan yang
  mengapit 29, melintasi batas 28|29.

**Status:** pusat tetap **DISPUTED** (K2) — empat kandidat tetap dicatat, tidak
ada yang dipilih. Neraca bukti baru condong ke 16–22 atas 16–21, tetapi
perubahan pusat adalah **keputusan pengguna**, bukan tim (lihat §7 butir 4).

### 3.5 (b) TETAP DRAF — Farrin: nihil cincin intra-surah QS 67

- **Appendix B, pasangan 67–68 (PDF hlm. 125, dibaca langsung):** disatukan
  di awal dan akhir — penglihatan (67:4 ↔ 68:5); wajah muram dan mata tertunduk
  (67:27 ↔ 68:43); tengah QS 68 (perumpamaan pemilik kebun, 68:28–29) merujuk
  balik ke pembuka QS 67 (67:1). Antar-surah saja.
- **Appendix C, kelompok 67–72 (dibaca langsung):** tema penglihatan terkait
  Kiamat; 67:3–4, 67:28+30, 68:43, 72:24, 69:8, 70:6–7; jin (67:5 ↔ 72:8–9).
  Antar-surah saja.
- Farrin tidak membahas cincin QS 67. Konfirmasi negatif ini kini berasal dari
  teks buku yang dibaca langsung (bukan dari ringkasan sekunder).

### 3.6 Ringkasan Mulk — skor batas

| Batas | Status setelah putaran ini |
|---|---|
| A\|B 5\|6 | Tidak diperiksa ulang; temuan lama berdiri (67:5 melemahkan jeda 4\|5; 3–5 satu argumen) |
| B\|C 11\|12 | **BARU: didukung klasik** — penanda kontras *aḍdād* (67:12) |
| C\|D 15\|16 | Didukung klasik (belokan 67:16; temuan lama, tidak berubah) |
| D\|C′ 21\|22 | **BARU: dijembatani klasik** — *"sabbaba ʿanhu"* (67:22 dari 21); mendukung 22 sebagai penutup pusat |
| C′\|B′ 24\|25 | **BARU: dijembatani klasik** — 25 respons atas nasihat; mungkin *ḥāl* atas waw 21 |
| B′\|A′ 28\|29 | **BARU: dijembatani klasik** — 29 terikat ke 28; plus pasangan *ara'aytum* 28↔30 (Farrin, App. C) |

---

## 4. AL-QASAS (QS 28) — makro HO + mikro N–Y

Skema makro HO: A 1–52 / B 53–68 (◆ Center) / A′ 69–88. Mikro seksi B: N–Y
dengan P = 28:56 dan Y = 28:64 (terjawab putaran sebelumnya).

### 4.1 (b) TETAP DRAF — makro A/B/A′; batas 52|53 TANPA saksi kedua, kini LEBIH LEMAH

**Verifikasi langsung putaran ini (al-Biqa'i, Forghan QS 28, dibaca langsung):**

- **28:53:** *"thumma **akkada hādhā al-maʿnā** bi-qawlihi: 'wa-idhā yutlā
  ʿalayhim qālū āmannā bihi...'"* — "kemudian Dia **menegaskan makna ini**
  dengan firman-Nya..." Ayat 53 secara eksplisit adalah penegasan atas makna
  52 (orang-orang yang diberi Kitab sebelum Al-Qur'an beriman kepadanya).
  **Bukan awal seksi baru.** Ini mengonfirmasi dan memperkuat pembacaan
  putaran sebelumnya (28:53 lanjutan 51–52).
- **28:57 merujuk balik ke 28:48:** *"ʿāṭifan ʿalā qālū 'law-lā ūtī'
  [28:48]"* — ayat 57 (di dalam B HO) di-ʿaṭf-kan pada ucapan di ayat 48
  (di dalam A HO). Ikatan balik yang melintasi batas 52|53 dari arah berlawanan.
- Pembanding modern tetap melintasi batas ini (TafsirLab IV 43–60; AyahGuide
  busur 44–55; Quran Architecture gerakan 43–75 — temuan lama, tidak berubah).

**Yang masih kurang (tetap):** saksi klasik kedua untuk batas 52|53. Yang
ditemukan justru sebaliknya — dua jembatan klasik atas batas itu. Tidak ada
saksi modern baru yang mendukung 52|53 (AyahGuide membagi 1–43 / 44–55 /
56–88; TafsirLab I 1–6 / II 7–28 / III 29–42 / IV 43–60 / V 61–88).

### 4.2 (b) TETAP DRAF — batas makro 68|69; TANPA saksi kedua, kini LEBIH LEMAH

**Verifikasi langsung putaran ini (al-Biqa'i, Forghan QS 28, dibaca langsung):**

- **28:69:** *"wa-lammā kānat al-qudrah lā tatimmu illā bi-l-ʿilm, qāla:
  'wa-rabbuka yaʿlamu mā tukinnu ṣudūruhum...'"* — "ketika kuasa tidak
  sempurna kecuali dengan ilmu..." Ayat 69 adalah kelanjutan logis 68
  (Allah menciptakan dan memilih — kuasa — maka Dia mengetahui yang tersembunyi
  — ilmu). Rantai *lammā* murni; **tidak ada penanda putus.**
- **28:76 menerapkan 28:58 ke Qarun:** *"taṭbīqan li-ʿumūm 'wa-kam ahlaknā
  min qaryatin baṭirat maʿīshatahā' [28:58] ʿalā baʿḍ al-juzʾiyyāt"* —
  kehancuran negeri yang kufur nikmat (58, di dalam B) diterapkan pada Qarun
  (76, di dalam A′). Ikatan maju yang melintasi batas 68|69.
- **28:76 juga mencatat kesamaan jenis hukuman Fir'aun–Qarun:** *"wa-kāna
  dhālika al-ʿadhāb... min jins mā ʿudhdhiba bihi Firʿawn... taghyīb"*
  (penenggelaman: Fir'aun dalam cairan, Qarun dalam benda padat) — mendukung
  **tematik** pasangan A↔A′ (Fir'aun ↔ Qarun) sebagai penerapan sekuensial,
  bukan sebagai cermin.

### 4.3 (a) PENGUAT — bingkai makro A↔A′ kini punya saksi klasik KEDUA

**Bukti primer baru — al-Suyuti, *Marasid al-Matali'*, entri Al-Qaṣaṣ**
(terjemahan Yaqeen atas cetakan 1426 H; entri Arab QS 28 sudah dibaca langsung
tim sebelumnya dalam cakupan QS 16–35):

> "In its beginning, *'I will never side with the wicked,'* (28:17) and in its
> end, *'So never be an aid to the disbelievers [in their disbelief].'* (28:86)
> Also, it begins with the migration of Moses from his homeland and then his
> return to it, and in its end is the Prophet's ﷺ migration from his homeland
> and his return to it. (28:85)"

Kaitan awal–akhir Qasas (sudah TERVALIDASI via al-Biqa'i 28:88) kini punya
**saksi klasik kedua** (Suyuti). Penguat ini menyangkut **bingkai** (awal↔akhir),
bukan batas makro 52|53 dan 68|69, dan bukan pasangan blok A↔A′ sebagai unit.
Status makro tetap DRAF.

### 4.4 (b) TETAP DRAF — Y = 28:64 sebagai pusat [K3 berdiri]

Isi Y sudah TERVALIDASI dari al-Biqa'i (putaran sebelumnya). Fungsi Y sebagai
pusat cincin tetap DRAF (K3). **Tidak ada bukti baru** untuk atau melawan fungsi
pusat pada putaran ini. Al-Biqa'i pada 28:64 tidak dibaca ulang (temuan lama
berdiri: klausa penutup dibaca sebagai ratapan — andai mereka mendapat petunjuk
niscaya selamat).

### 4.5 (b) TETAP DRAF — P = 28:56 sebagai pusat seksi B

Isi P dikonfirmasi ulang verbatim pada putaran ini (al-Biqa'i, Forghan QS 28
ayat 56, dibaca langsung): asbab Abu Ṭālib via Bukhari (Sa'id ibn al-Musayyib
dari ayahnya) + Muslim (Abu Hurairah). Fungsi P sebagai pusat tetap DRAF —
al-Biqa'i membacanya sebagai jawaban atas dugaan (tentang hidayah), bukan
sebagai pusat cincin.

### 4.6 (b) TETAP DRAF — mikro 12-bagian 1–52; Farrin nihil

Tidak ada bukti baru. Farrin Appendix B 27–28 (PDF hlm. 120, dibaca langsung)
mencatat korespondensi antar-surah: wahyu pertama kepada Musa (27:7–14 ↔
28:29–36, 40); kehancuran negeri (27:52, 54–58 ↔ 28:58–59); kebutaan orang
kafir (27:66 ↔ **28:66**); tilawah di persimpangan (27:92 ↔ 28:3). Catatan:
28:66 adalah X′ dalam mikro-cincin HO — tetapi Farrin mengaitkannya dengan
27:66 (antar-surah), bukan dengan 28:64–65 (intra-surah). Bukan dukungan.
Appendix C kelompok 25–32 mencatat 28:88 (wajah Allah, ayat penutup) sebagai
pengikat kelompok — bukan klaim pusat QS 28.

---

## 5. Tabel status akhir tiap item DRAF trio

| # | Item | Status akhir | Perubahan putaran ini |
|---|---|---|---|
| K-01 | Kahf A↔A′ (1–8 ↔ 100–110), pasangan blok | DRAF | — |
| K-02 | Kahf kaitan awal–akhir 18:1↔18:109–110 | **TERVALIDASI** (kaitan, bukan blok) | **NAIK** — al-Biqa'i *"inṭabaqa ākhir al-sūrah ʿalā awwalihā"* + Marasid |
| K-03 | Kahf B↔B′ (9–26 ↔ 60–99) | DRAF | Melemah — 18:60 ʿaṭf atas 18:50 |
| K-04 | Kahf C↔C′ (27–31 ↔ 54–59) | DRAF | Melemah — 18:54 ʿaṭf atas materi sebelumnya; Ibn al-Zubayr: urutan linear |
| K-05 | Kahf D↔D′ cermin (32–44 ↔ 45–53) | DRAF [K1] | — (sekuensial D→D′ diperkuat saksi kedua: Ibn al-Zubayr) |
| K-06 | Kahf batas 26\|27, 31\|32, 53\|54, 59\|60 | DRAF | **Melemah** — keempatnya dijembatani ʿaṭf al-Biqa'i |
| K-07 | Kahf batas 99\|100 | DRAF | Melemah ringan — 100 kelanjutan 99 |
| K-08 | Kahf pusat D/D′ (HO) | DRAF | **Saksi pusat bersaing baru: Farrin 18:56** → keputusan §7.1 |
| K-09 | Kahf Farrin intra-surah | Nihil (terkonfirmasi dari teks buku) | — |
| M-01 | Mulk A↔A′ (1–5 ↔ 29–30), pasangan blok | DRAF | Melemah — 67:29 terikat ke 28 (D-08 ditutup negatif) |
| M-02 | Mulk kaitan ayat 67:1–2↔67:30 | TERVALIDASI tematik (tetap) | Dikonfirmasi ulang verbatim (D-07) |
| M-03 | Mulk B↔B′ (6–11 ↔ 25–28) | DRAF | Melemah — 25 terikat ke 21/24 |
| M-04 | Mulk C↔C′ (12–15 ↔ 22–24) | DRAF | — |
| M-05 | Mulk batas B\|C 11\|12 | **Jeda didukung klasik** (baru) | **PENGUAT** — penanda kontras *aḍdād* (67:12) |
| M-06 | Mulk batas 15\|16 | Jeda didukung klasik (tetap) | — |
| M-07 | Mulk batas 21\|22 | DRAF | Melemah — *"sabbaba ʿanhu"* (22 dari 21); mendukung 16–22 |
| M-08 | Mulk batas 24\|25, 28\|29 | DRAF | Melemah — 25 respons nasihat; 29 terikat 28; *ara'aytum* 28↔30 |
| M-09 | Mulk pusat 16–21 | DRAF, DISPUTED [K2] | Neraca condong ke 16–22 → keputusan §7.4 |
| M-10 | Mulk Farrin intra-surah | Nihil (terkonfirmasi dari teks buku) | — |
| Q-01 | Qasas makro A 1–52 / B 53–68 / A′ 69–88 | DRAF | — |
| Q-02 | Qasas batas 52\|53 | DRAF, tanpa saksi kedua | **Melemah** — 53 menegaskan 52; 57 ʿaṭf atas 48 |
| Q-03 | Qasas batas 68\|69 | DRAF, tanpa saksi kedua | **Melemah** — 69 kelanjutan 68; 76 menerapkan 58 |
| Q-04 | Qasas bingkai awal↔akhir | TERVALIDASI (tetap) | **PENGUAT** — saksi klasik kedua: Marasid (28:17↔28:86; 28:85) |
| Q-05 | Qasas Y = 28:64, fungsi pusat | DRAF [K3] | — (isi tetap TERVALIDASI) |
| Q-06 | Qasas P = 28:56, fungsi pusat | DRAF | — (isi dikonfirmasi ulang: Bukhari + Muslim) |
| Q-07 | Qasas mikro 12-bagian 1–52 | DRAF | — |
| Q-08 | Qasas Farrin intra-surah | Nihil (terkonfirmasi dari teks buku) | — |

**Skor putaran ini:** 1 kaitan naik ke TERVALIDASI (K-02) · 0 pasangan cermin naik ·
2 penguat (M-05, Q-04) · 1 saksi pusat bersaing baru (K-08) · 2 butir D lama
ditutup (D-07 dikonfirmasi ulang; D-08 ditutup negatif) · 10+ batas/pasangan
tercatat melemah dengan kutipan verbatim.

---

## 6. Kejujuran metodologi dan celah yang tersisa

### 6.1 Pola yang muncul putaran ini

Rantai *lammā/ʿaṭafa* al-Biqa'i menjembatani hampir **semua** batas internal trio:
Kahf 26|27, 31|32, 53|54, 59|60 (dan 99|100 tanpa penanda putus); Mulk 21|22,
24|25, 28|29; Qasas 52|53, 68|69. Satu-satunya batas dengan penanda jeda klasik
yang ditemukan putaran ini adalah **Mulk 11|12** (penanda kontras *aḍdād*).
Ini tidak membantah skema cincin sebagai skema tematik — al-Biqa'i memang membaca
sekuensial — tetapi artinya **batas-batas internal trio bersandar sepenuhnya pada
skema modern (HO/AyahGuide/lab)** tanpa saksi klasik sebagai jeda. Fakta ini
harus dicatat di prototipe apa adanya, bukan disembunyikan.

### 6.2 Yang TIDAK ditemukan (dicatat jujur)

- **Saksi klasik kedua untuk batas makro Qasas 52|53 dan 68|69: tidak ditemukan.**
  Yang ditemukan justru dua jembatan klasik atas tiap batas. Pencarian difokuskan
  ke al-Biqa'i (Forghan, dibaca langsung penuh pada ayat-ayat batas) dan Suyuti
  (*Marasid*, *Tanasuq* — keduanya antar-surah/bingkai, bukan batas internal).
  Jalur yang belum dicoba: al-Razi (*Mafatih al-Ghayb*) dan al-Zamakhshari
  (*al-Kashshaf*) pada 28:53 dan 28:69; Ibn al-Zubayr (*al-Burhan*) untuk Qasas
  (al-Biqa'i mengutipnya untuk Kahf dan Mu'minun, tetapi kutipan Qasas-nya belum
  dilacak). Ketiganya dicatat sebagai tindak lanjut, bukan sebagai bukti.
- **Saksi klasik untuk pasangan cermin Kahf B↔B′ dan C↔C′: tidak ditemukan.**
  Yang ditemukan justru sebaliknya (18:60 ʿaṭf atas 18:50; 18:54 ʿaṭf atas materi
  sebelumnya; urutan linear Ibn al-Zubayr).
- **Saksi klasik untuk pasangan cermin Mulk B↔B′ dan C↔C′: tidak ditemukan.**
- **Neuwirth 1981** (*Studien zur Komposition der mekkanischen Suren*): tidak
  ada akses teks penuh yang legal dan gratis (De Gruyter, berbayar) — tidak
  dipakai, tidak diklaim.
- ***Divine Speech* (Khan & Randhawa 2016):** tetap tidak ada akses gratis resmi
  — tidak dipakai.
- **HO Kahf Part 2 (B/B′):** seri kini sampai Part 10; tidak dibaca putaran ini
  (K4: tidak dapat mengubah status; prioritas rendah).

### 6.3 Batasan bukti pada putaran ini

- **Entri *Marasid* QS 67 dalam bahasa Arab belum dibaca langsung.** Yang dibaca
  adalah terjemahan Inggris Yaqeen atas cetakan 1426 H (tahqiq al-'Askar,
  Dar al-Minhaj) — cetakan yang sama dengan yang dipakai lab untuk lapisan
  Marasid. Terjemahan ini cukup sebagai penunjuk isi, tetapi klaim TERVALIDASI
  atas kaki Suyuti untuk Mulk A↔A′ masih menunggu bacaan Arab langsung
  (usul.ai / Shamela). Entri Arab QS 18 dan QS 28 sudah dibaca langsung tim
  sebelumnya, jadi celah ini khusus QS 67.
- **Nomor halaman Farrin** yang dikutip di berkas ini adalah **nomor halaman
  PDF** dari berkas pengguna (Appendix B 18–19: PDF hlm. 119; 27–28: hlm. 120;
  67–68: hlm. 125; Appendix C 18:56: PDF hlm. 133), bukan nomor halaman cetak.
  Nomor halaman cetak belum diverifikasi — jangan dikutip sebagai halaman cetak.
- **Basaere QS 67:** kartu surah modern (Dr. Mustafa Ya'qub); pembagian 16–22
  dicatat sebagai saksi modern lemah–sedang, bukan primer ilmiah.
- **TafsirLab** adalah komentar yang ditulis AI (Claude) — tidak dihitung sebagai
  saksi manusia independen (preseden putaran sebelumnya, tetap dipegang).

---

## 7. Yang butuh keputusan pengguna (dengan rekomendasi jelas)

| # | Keputusan | Rekomendasi tim |
|---|---|---|
| 1 | **Kahf — catat 18:56 sebagai saksi pusat bersaing?** Farrin 2014, App. C (PDF hlm. 133), mengutip Abdel Haleem, menyebut 18:56 *"central verse"* QS 18; ayat itu ada di C′ HO (54–59), di luar pusat HO D/D′. | **Ya, catat** — sebagai saksi pusat bersaing dengan label jujur: "ayat tengah menurut Farrin/Abdel Haleem — bukan bukti cincin" (Farrin memakai istilah yang sama untuk 16:64 dan 20:67–68, yaitu ayat tengah aritmetik). Jangan ubah pusat HO D/D′ sebelum keputusan K5. |
| 2 | **Kahf — naikkan kaitan awal–akhir 18:1↔18:109–110 ke TERVALIDASI?** Bukti: al-Biqa'i *"wa-qad inṭabaqa ākhir al-sūrah ʿalā awwalihā"* (Forghan 18:110, dibaca langsung) + Suyuti *Marasid* (Qur'an/*dhikr*). | **Ya** — mengikuti preseden Nur 24:1↔24:64 dan Qasas 28:88. Pasangan blok A↔A′ (1–8 ↔ 100–110) **tetap DRAF**. |
| 3 | **Mulk — catat jeda B\|C 11\|12 sebagai didukung klasik?** Bukti: al-Biqa'i 67:12 *"atbaʿahum aḍdādahum"* (penanda kontras eksplisit). | **Ya, catat** sebagai dukungan klasik untuk *jeda* 11\|12. Pasangan cermin B↔B′ **tetap DRAF** — penanda kontras mendukung pemisahan, bukan pemasangan. |
| 4 | **Mulk — geser pusat DRAF dari 16–21 ke 16–22?** Bukti baru: al-Biqa'i *"sabbaba ʿanhu"* (67:22 sebagai perumpamaan atas 67:21) + Basaere 16–22 + HO 16–22. K2 tetap DISPUTED. | **Tidak mengubah label pusat sekarang; catat 16–22 sebagai kandidat yang menguat.** Alasan: bukti baru bersifat sekuensial (22 mengikuti 21), bukan bukti cincin; dan mengubah pusat berarti memilih satu dari empat kandidat DISPUTED — itu keputusan pengguna (K2), bukan tim. Bila pengguna memilih 16–22, konsekuensinya: C′ lab (22–24) harus ditulis ulang (menjadi 23–24, mengikuti HO), dan sengketa pusat berkurang dari 4 menjadi 3 kandidat. |
| 5 | **Qasas — ada keputusan baru?** Bingkai kini punya saksi klasik kedua (Marasid); batas makro justru makin lemah. | **Tidak ada keputusan baru yang diminta.** Informasional saja: catat saksi kedua Marasid pada bingkai; batas 52\|53 dan 68\|69 tetap DRAF dengan dua jembatan klasik yang kini terdokumentasi. Bila pengguna ingin, jalur lanjutan yang tersisa: al-Razi / al-Zamakhshari / Ibn al-Zubayr pada 28:53 dan 28:69 (lihat §6.2). |
| 6 | **K4/K1/K2/K3 — ada yang berubah?** | **Tidak.** Semua berdiri. Tidak satu pun temuan putaran ini memenuhi ambang TERVALIDASI untuk skema cincin mana pun di trio ini — dan sebagian temuan justru melemahkan batas-batasnya. |

---

## 8. Perubahan yang diusulkan ke prototipe (untuk koordinator — bukan dilakukan di sini)

1. **Kahf:** tambahkan kaitan awal–akhir 18:1↔18:109–110 sebagai TERVALIDASI
   (al-Biqa'i, *"wa-qad inṭabaqa ākhir al-sūrah ʿalā awwalihā"*, Forghan QS 18
   ayat 110) + Suyuti *Marasid*; pasangan blok A↔A′ tetap DRAF.
2. **Kahf:** tambahkan catatan saksi pusat bersaing 18:56 (Farrin 2014, App. C,
   PDF hlm. 133, mengutip Abdel Haleem) — bila pengguna menyetujui butir §7.1.
3. **Kahf:** perbarui catatan batas 26|27, 31|32, 53|54, 59|60, 99|100 — semuanya
   dijembatani rantai *lammā/ʿaṭafa* al-Biqa'i (kutipan di §2.5); B↔B′ dan C↔C′
   dicatat sebagai "tanpa dukungan klasik; 18:60 ʿaṭf atas 18:50".
4. **Kahf:** tambahkan saksi kedua sekuensial D→D′: Ibn al-Zubayr (*al-Burhan*,
   via al-Biqa'i pada 18:5) — kebun → perumpamaan dunia → Musa–Khidr.
5. **Mulk:** catat jeda B|C 11|12 sebagai didukung klasik (*aḍdād*, 67:12).
6. **Mulk:** perbarui catatan batas 21|22, 24|25, 28|29 — dijembatani klasik
   (kutipan di §3.4); catat 16–22 sebagai kandidat pusat yang menguat
   (al-Biqa'i *"sabbaba ʿanhu"* + Basaere); pusat tetap DISPUTED (K2).
7. **Mulk:** perbarui catatan A′ — 67:29 terikat ke 28 (D-08 ditutup negatif);
   blok 29–30 sebagai unit tetap DRAF; kaitan ayat 67:1–2↔67:30 tetap
   TERVALIDASI tematik.
8. **Qasas:** catat saksi klasik kedua untuk bingkai (Suyuti *Marasid*,
   28:17↔28:86; 28:85 migrasi/kembali); catat dua jembatan klasik atas tiap
   batas makro (53 menegaskan 52; 57 ʿaṭf atas 48; 69 kelanjutan 68;
   76 menerapkan 58).
9. **Tidak ada perubahan** pada teks Arab (Tanzil) atau terjemahan dalam tugas ini.

---

## 9. Sumber (semua dibaca langsung pada putaran ini, kecuali yang ditandai)

- Farrin, *Structure and Quranic Interpretation* (2014), PDF pengguna,
  `workspace/user/files/Structure_and_Quranic_Interpretation-A_Study_of_Symmetry_and_Coherence_in_Islams_Holy_Text.pdf` —
  Appendix B (pasangan 18–19, 27–28, 67–68); Appendix C (kelompok 16–21,
  25–32, 67–72); grep nol hasil untuk "Kahf/Qasas/Mulk".
- al-Biqa'i, *Nazm al-Durar* — Forghan: QS 18 (forghan.com/ar/tafsir/74/18),
  QS 28 (forghan.com/ar/tafsir/74/28), QS 67 (forghan.com/ar/tafsir/74/67).
- al-Suyuti, *Marasid al-Matali'* — terjemahan Inggris Yaqeen Institute
  (yaqeeninstitute.org, "Imam al-Suyūṭī and Symmetry in the Qur'an..."),
  atas cetakan 1426 H (tahqiq al-'Askar, Dar al-Minhaj); entri QS 18, 28, 67.
  (Entri Arab QS 18 & 28 sudah dibaca langsung tim sebelumnya; Arab QS 67
  belum — lihat §6.3.)
- Basaere, kartu QS 67 (sura.basaere.com/k/67), peta 5 poros, Dr. Mustafa Ya'qub.
- Ibn al-Zubayr, *al-Burhan fī Tanāsub Suwar al-Qur'ān* — dikutip al-Biqa'i
  pada QS 18:5 (Forghan); **tidak dibaca langsung dari kitabnya** — dikutip
  melalui al-Biqa'i, dicatat sebagai kutipan sekunder-dalam-primer.
