# Penutup Lapis Validasi — Al-Kahf (18), Al-Qasas (28), Al-Mu'minun (23)

**Tanggal:** 30 November 2026
**Koordinator:** tim Muse (penutup lapis validasi geometri)
**Prototipe:** Prototipe Geometri Al-Qur'an (slug `prototipe-geometri-al-qur-an`)
**Aturan lab yang dipatuhi:** teks Arab dari Tanzil v1.1; terjemahan Kemenag 2019 Redaksi B
(Edisi Penyempurnaan 2019, bukan redaksi lama 2002/MyIslam); setiap segmen TERVALIDASI atau
DRAF dengan jujur; tidak ada segmen yang diisi dari tafsir lain; tidak ada DRAF yang dinaikkan
tanpa bukti sumber primer yang dibaca langsung; tidak ada nomor halaman yang dikarang.

## 0. Sumber yang dibaca untuk penutup ini

**Dibaca langsung oleh tim penutup (baru sesi ini):**
- `/tmp/farrin.txt` — ekstraksi PDF Farrin 2014 (5.363 baris): Appendix B pasangan
  18–19, 22–23, 27–28, dan Appendix C kelompok 16–21 (termasuk QS 18:56 sebagai
  "central verse") serta kelompok 25–32. Semua kutipan Farrin di bawah ini berasal dari
  ekstraksi ini.
- Robinson 2000, "The Structure and Interpretation of Sūrat al-Mu'minūn", *Journal of
  Qur'anic Studies* 2(1), teks penuh via archive.org (hlm. 89–106; bagian Initial Tableau
  hlm. 94–95, Central Hinge hlm. 93–94).
- Heavenly Order app, halaman QS 18 (`heavenlyorder.app/surah/18`, di-crawl 2026-11-30):
  skema cincin 8 segmen Al-Kahf yang lengkap — **baru, belum ada di dossier mana pun**.
- Heavenly Order app, halaman QS 28 (`heavenlyorder.app/surah/28`, di-crawl 2026-11-30):
  makro A–B–A′ dengan B ditandai "Center".
- Heavenly Order Substack, "Sūrat al-Qaṣaṣ (Part 5)" — deskripsi [Y] dibaca ulang lewat
  hasil pencarian: hanya verbal, tanpa nomor ayat.
- Heavenly Order Substack, "New way to visualize Quran Structures" (21 Okt 2026): gambar
  visualisasi struktur QS 28 (PNG 1321×540). **Gagal dibuka** (fetch tanpa konten yang
  terekstrak) — isi gambar belum terbaca; lihat §4.3.

**Dibaca sebelumnya oleh tim lain dan dipakai sebagai arsip (bukan klaim bacaan langsung
tim penutup):**
- `dossier-geometri-farrin-buku-2014.md`, `validasi-sisa-semua.md`,
  `crosscheck-gemini-geometri.md`, `dossier-geometri-muminun-qasas.md`,
  `dossier-geometri-kahf-nur.md`.
- Kutipan al-Biqa'i QS 18:83 (dua kisah ṭawāf) dan QS 18:50/18:91: dibaca langsung oleh tim
  sebelumnya di Forghan; tim penutup **tidak** membaca ulang Forghan sesi ini dan tidak
  mengklaimnya sebagai bacaan langsung sendiri.

## 1. Ringkasan keputusan

| Butir | Hasil penutup |
|---|---|
| Segmen cincin yang naik ke TERVALIDASI | **Tidak ada** — 0 segmen dihijaukan sesi ini |
| Butir yang TERTUTUP (bukan segmen) | Farrin Appendix B/C untuk 18–19, 22–23, 27–28 (isi korespondensi antar-surah, TERVALIDASI, dibaca langsung); klaim "23:4 poros tunggal" **DITOLAK** (ditutup dengan bantahan, bukan DRAF); K-02 (Heavenly Order Part 2 Kahf tidak ditemukan) **digantikan** oleh skema lengkap di app Heavenly Order |
| Bukti penguat baru (status segmen tetap DRAF) | Poros Kahf 45–59: saksi kedua dari Farrin (18:56 "central verse"); skema Kahf 8 segmen Heavenly Order sebagai pembanding baru |
| Tetap DRAF | Seluruh 7 segmen Kahf (AyahGuide); seluruh makro + mikro Qasas + pusat Y; Mu'minun C (23:3) dan C′ (23:8) |
| Butuh keputusan manusia | Konflik pasangan Kahf (3 opsi, §2.4); tampilan pusat Y Qasas (§3.3); ambang "TERVALIDASI sebagai usulan" untuk C/C′ Mu'minun (§4.3) |

**Skor akhir:** Kahf 0 TERVALIDASI / 7 DRAF (tidak berubah); Qasas 0 TERVALIDASI untuk
semua segmen makro/mikro (tidak berubah; hanya 2 jangkar leksikal yang TERVALIDASI sebagai
fakta tekstual, bukan cincin); Mu'minun mikro-cincin 5/8 TERVALIDASI (tidak berubah
jumlahnya — yang berubah: D-4-sebagai-poros-tunggal pindah dari DRAF ke DITOLAK).

---

## 2. Al-Kahf (QS 18) — konflik pasangan: ditimbang, tidak diputuskan

### 2.1 Yang baru dibaca langsung sesi ini

**a) Farrin Appendix B, pasangan 18–19 (antar-surah saja) — TERVALIDASI isinya.**
Kutipan dari `/tmp/farrin.txt` (Appendix B):

> "These two middle Meccan chapters both feature, toward their beginnings, miraculous
> stories: in the former, one about the resurrection of the Sleepers in the Cave; and in
> the latter, one about the births of John the Baptist and Jesus (18:9-26 and 19:2-36).
> Other correspondences include references to the rebellion of Satan (18:50 and 19:44)
> and the instruction of Moses (18:60-82 and 19:51-52). At their outer ends they are tied
> by strong rejection of the Christian claim that God has a son (18:4-5 and 19:88-95)."

Ini **menutup K-01 untuk Al-Kahf dari segi isi**: Farrin memang membahas pasangan 18–19,
tetapi seluruhnya korespondensi **antar-surah** — tidak ada satu pun skema cincin
intra-surah QS 18. Model Kahf tetap benar tidak berlabel Farrin. Catatan: Farrin
menyebut 18:60–82 ("instruction of Moses") hanya sebagai pasangan antar-surah dengan
19:51–52, bukan sebagai poros atau pasangan cincin internal.

**b) Farrin Appendix C, kelompok 16–21: QS 18:56 disebut "central verse" — saksi baru
untuk wilayah poros 45–59.**
Kutipan dari `/tmp/farrin.txt` (Appendix C, "Chapters 16-21"):

> "Chapter 18, The Cave, begins and ends with references to revelation. Also, as Abdel
> Haleem has noted, 'the Qur'anic view of prophets is summed up in Q. 18:56; We only
> send messengers to bring good news and deliver warning.' **This central verse plainly
> states the purpose of revelation.**"

Kualifikasi wajib: ini muncul dalam pembahasan **kelompok surah**, bukan analisis cincin
QS 18; Farrin mengatribusikan pengamatan itu kepada Abdel Haleem, bukan kepada dirinya
sendiri; dan "central verse" di sini bermakna sentral secara tematik (maksud risalah),
bukan poros geometri cincin. Meski begitu, ini adalah **saksi kedua yang independen**
(dari Farrin, dibaca langsung) yang menempatkan titik sentral QS 18 di dalam wilayah
45–59 — tepatnya ayat 56 — dan **bukan** di 60–82. Poros D 45–59 **tetap DRAF sebagai
poros cincin**, tetapi dukungan buktinya kini berlapis dua: (1) al-Biqa'i (titik balik
argumentatif, 18:50 sebagai dalil Ba'th); (2) Farrin/Abdel Haleem (18:56 ayat sentral
tentang maksud risalah). Batas awal blok D (45 vs 47 vs 50) tetap terbuka.

**c) Heavenly Order app kini memuat skema cincin Kahf 8 segmen yang lengkap — sumber
baru yang belum ada di dossier mana pun.**
Dari `heavenlyorder.app/surah/18` (di-crawl 2026-11-30), STRUCTURE VIEW:

| Posisi | Deskripsi segmen (verbatim dari app) |
|---|---|
| A | Book stands firm — the flawless revelation; good news for believers; warnings for those who attribute a son to Allah |
| B | Youth of the Cave — their flight from tyranny; miraculous sleep; their city's dispute over their number |
| C | Stand with the weak companions — follow the believers; truth vs. falsehood; reward and punishment |
| D | People of the garden — the arrogant owner; the humble companion; the garden's destruction; this world's adornments |
| D′ | This life will not last — the world is like vegetation that fades; wealth and children are temporary; the Day when mountains move |
| C′ | Deeds and the Afterlife — nothing stops people from believing; people dispute the truth; punishment and mercy waiting |
| B′ | **The two journeys — Mūsā and Khaḍr; Dhūl Qarnayn's three stops** |
| A′ | Allah's words are an endless ocean — Hell prepared for disbelievers; the infinite wisdom in the Quran; I am only a man |

Poin-poin penting:
- Pusatnya adalah **pasangan D/D′: kebun (32–44) ↔ perumpamaan dunia yang fana
  (45–59)** — bukan poros tunggal 45–59 dan bukan 60–82.
- **Musa–Khidr (60–82) dan Dhul-Qarnayn (83–98) dijadikan SATU segmen B′** ("The two
  journeys"), dipasangkan dengan B (Ashab al-Kahf). Ini sejalan dengan al-Biqa'i
  (dua kisah ṭawāf) dan dengan usulan Gemini B↔B′ — tetapi dengan logika yang berbeda
  dari keduanya: keduanya satu segmen, bukan dua segmen yang berpasangan.
- **Rentang ayat tidak tercantum dalam teks hasil fetch** (bagian QURANIC TEXT hanya
  memuat deskripsi + panah pasangan). Maka: struktur 8 segmen ini TERVALIDASI sebagai
  *isi skema yang dipublikasikan Heavenly Order*, tetapi **semua rentang ayatnya DRAF /
  belum diketahui dari sumber ini**. K-02 (Part 2 Substack tidak ditemukan) kini
  **digantikan** oleh temuan ini — skema lengkapnya sudah terbit di app — tetapi
  verifikasi rentang masih membutuhkan cek live (browser/app) atau tulisan Part 2.
- Status skema ini secara keseluruhan: **DRAF** (riset penulis sendiri, bukan
  peer-review; Heavenly Order sendiri menyatakan strukturnya "from my own research").

### 2.2 Penimbangan: posisi Muse vs posisi Gemini

**Posisi Muse (validasi-sisa-semua.md §3, K-04):** pasangan klasik 60–82↔83–98
TERVALIDASI, berdasarkan al-Biqa'i QS 18:83 (dibaca langsung tim sebelumnya): Musa–Khidr
adalah "ṭawāf di bumi untuk mencari ilmu", lalu Dhul-Qarnayn "ṭawāf … untuk jihad";
"dalam kisah masing-masing ada tiga hal, yang terakhir pembangunan dinding tanpa atap".
Pasangan C↔C′ (kebun 32–44 ↔ Musa–Khidr 60–82) tanpa dukungan klasik → hapus/tandai.

**Posisi Gemini (crosscheck-gemini-geometri.md):** pasangan 60–82↔83–98 sebagai pasangan
cincin adalah "kesalahan formal" — dalam simetri konsentris, segmen sesudah poros
berpasangan melintasi poros: 60–82 (C′) berpasangan dengan kebun 27–44 (C); 83–98 (B′)
dengan Ashab al-Kahf 9–26 (B). Pasangan 60–82↔83–98 hanya valid sebagai bacaan paralel,
bukan pasangan cincin.

**Penilaian tim penutup:**

1. **Gemini benar secara formal geometri.** Dalam cincin A–B–C–D–C′–B′–A′ dengan poros
   D (45–59), pasangan cermin C′ adalah C dan pasangan cermin B′ adalah B. Dua segmen
   yang bersebelahan (C′ dan B′) tidak dapat menjadi pasangan cermin satu sama lain —
   keduanya berada di sisi yang sama dari poros. Argumen ini tidak bergantung pada
   otoritas Gemini; ia mengikuti definisi cincin konsentris itu sendiri.
2. **Muse benar secara isi klasik — tetapi labelnya menyesatkan.** Bukti al-Biqa'i itu
   nyata (dua kisah ṭawāf, tiga hal yang sejajar, dinding tanpa atap), dan tim
   sebelumnya sudah membacanya langsung. Namun al-Biqa'i menyajikannya sebagai
   **urutan/ta'līl linear** (kisah pertama didahulukan "karena derajat ilmu lebih
   tinggi"), bukan sebagai pasangan cermin melintasi poros. Label "pasangan klasik
   TERVALIDASI" di prototipe — tanpa kualifikasi — akan dibaca sebagai pasangan
   cincin, dan itu **salah secara formal**.
3. **Gemini tidak memberi bukti klasik apa pun untuk pasangan yang ia usulkan.**
   C↔C′ (kebun↔Musa–Khidr) tetap tanpa dukungan klasik — persis alasan Muse
   menghapusnya. B↔B′ (Kahf↔Dhul-Qarnayn) punya rujukan silang al-Biqa'i QS 18:91
   (Dhul-Qarnayn dirujukkan ke Ashab al-Kahf dan ruh), tetapi sebagai bingkai
   tanya-jawab yang sama, bukan sebagai cermin. Gemini berargumen dari bentuk saja.
   Ditambah lagi: grounding Gemini mengutip sumber terlarang (scribd, youtube) dan
   memberi nomor halaman tanpa verifikasi — **usulannya tidak boleh diadopsi sebagai
   validasi**, hanya argumen formalnya yang dipertimbangkan.
4. **Skema 8 segmen Heavenly Order (baru) justru melarutkan konflik ini.**
   Dengan menjadikan 60–82 + 83–98 satu segmen B′, tidak ada lagi pasangan C′↔B′
   yang bermasalah; pasangan B↔B′ (Gua ↔ dua perjalanan) menjadi pasangan cincin
   yang sah secara formal; dan pusatnya adalah pasangan D/D′ (kebun ↔ dunia fana) —
   yang **menyetujui Muse** soal kebun sebagai pusat-berdekatan dan **menyetujui
   Gemini** soal B↔B′. Tetapi skema ini sendiri DRAF dan rentangnya belum diketahui.

**Kesimpulan penimbangan:** kedua pihak setengah benar. Yang TERVALIDASI dari
al-Biqa'i adalah **kaitan klasik sekuensial/tematik** 60–82↔83–98 (dua ṭawāf),
**bukan** pasangan cermin cincin. Yang benar secara formal sebagai pasangan cincin
adalah C↔C′ dan B↔B′ (skema AyahGuide), tetapi keduanya **tetap DRAF** sebagai
pasangan cincin (C↔C′ tanpa dukungan klasik sama sekali; B↔B′ hanya dukungan
bingkai tanya-jawab). Tidak ada segmen Kahf yang naik status sesi ini.

### 2.3 Koreksi label yang wajib diterapkan ke prototipe (tanpa menunggu keputusan manusia)

- Ubah label "pasangan klasik 60–82↔83–98 TERVALIDASI" menjadi:
  **"Kaitan klasik sekuensial (dua ṭawāf) TERVALIDASI — bukan pasangan cermin cincin"**,
  dengan kutipan al-Biqa'i QS 18:83. Jangan biarkan label itu terbaca sebagai pasangan
  cincin.
- Catat di samping poros D 45–59: saksi kedua Farrin/Abdel Haleem (18:56 "central
  verse", Appendix C kelompok 16–21) — tetap DRAF sebagai poros cincin.
- Catat skema alternatif 8 segmen Heavenly Order (pusat D/D′ kebun↔dunia fana;
  B′ = dua perjalanan) sebagai pembanding DRAF; rentang ayatnya belum diketahui.

### 2.4 Yang butuh keputusan manusia (JANGAN ubah prototipe sebelum diputuskan)

Tiga opsi, masing-masing dengan konsekuensi:

- **Opsi A — Pertahankan skema 7 segmen AyahGuide** (A 1–8, B 9–26, C 32–44,
  D 45–59, C′ 60–82, B′ 83–98, A′ 99–110), dengan koreksi label §2.3.
  Konsekuensi: pasangan cincin C↔C′ dan B↔B′ tetap DRAF; kaitan 60–82↔83–98 tetap
  ditampilkan tetapi eksplisit bukan pasangan cermin. Paling konservatif; tidak ada
  yang berubah dari struktur prototipe.
- **Opsi B — Ganti ke skema 8 segmen Heavenly Order** (pusat pasangan D/D′;
  B′ = dua perjalanan). Konsekuensi: konflik pasangan hilang karena 60–82 dan 83–98
  menjadi satu segmen; tetapi perlu verifikasi rentang ayat (belum diketahui) dan
  seluruh skema tetap DRAF (riset penulis, bukan peer-review). Paling rapi secara
  formal; paling banyak pekerjaan verifikasi.
- **Opsi C — Pertahankan 7 segmen tetapi akui pasangan C↔C′ sebagai DRAF yang
  dipertahankan atas dasar formal saja** (tanpa dukungan klasik), dan hapus klaim
  pasangan 60–82↔83–98 dari tampilan cincin (pindahkan ke catatan kaki "kaitan
  klasik sekuensial"). Konsekuensi: prototipe jujur secara formal dan klasik
  sekaligus; pasangan terlemah (C↔C′) tetap tampil sebagai DRAF yang ditandai.

**Yang harus dibaca sebelum memutuskan:**
1. Rentang ayat skema 8 segmen Heavenly Order — cek live app/browser di
   `heavenlyorder.app/surah/18` (bagian QURANIC TEXT yang bisa dibuka-tutup) atau
   tulisan Heavenly Order Part 2 bila terbit. Subagent tidak dapat melakukan cek
   browser live.
2. Teks penuh al-Biqa'i QS 18:83 (Forghan) — baca ulang pasal ṭawāf untuk memastikan
   rumusan "urutan karena derajat ilmu" vs "cermin" (tim sebelumnya sudah membaca;
   kutipannya ada di dossier kahf-nur §3.3).
3. Farrin Appendix C kelompok 16–21 (sudah dibaca langsung sesi ini, kutipan §2.1b)
   — cukup sebagai saksi poros 45–59; tidak perlu dibaca lagi.

---

## 3. Al-Qasas (QS 28) — pusat Y tidak dapat diputuskan

### 3.1 Yang baru dibaca langsung sesi ini

**a) Farrin Appendix B, pasangan 27–28 (antar-surah saja) — TERVALIDASI isinya.**
Kutipan dari `/tmp/farrin.txt` (Appendix B):

> "These two chapters, middle and late Meccan respectively, include corresponding
> descriptions of God's first revelation to Moses (27:7-14; 28:29-36, 40). One finds in
> them as well similar references to population centers being destroyed (27:52, 54-58
> and 28:58-59) and to the blindness of disbelievers (27:66 and 28:66). At their
> intersection, they are bound by references to the idea of recitation (27:92 and 28:3)."

Dan Appendix C, kelompok 25–32: empat pasangan 25–26, 27–28, 29–30, 31–32, dengan
catatan QS 28 dan QS 30 sama-sama menonjolkan Wajah Tuhan (28:88 dan 30:37–38).
**Tidak ada skema intra-surah QS 28 di buku Farrin.** Ini menutup D-GEO-03 dari segi
isi untuk QS 28: yang ada di Farrin hanyalah pasangan/kelompok antar-surah. Model
Qasas tetap benar berlabel Heavenly Order (bukan Farrin).

**b) Heavenly Order app QS 28 — makro dikonfirmasi tanpa rentang.**
Dari `heavenlyorder.app/surah/28`: A "Story of Moses — from Pharaoh's tyranny to Moses
becoming a prophet to receiving the Scripture" ↔ A′ "Story of Qārūn"; B "Belief versus
Disbelief" ditandai **"◆ Center"**. Tidak ada rentang ayat dalam teks hasil fetch.
Ini mengonfirmasi struktur tiga bagian dan B sebagai pusat **sebagai isi skema yang
dipublikasikan**, tetapi rentang makro A 1–52 / B 53–68 / A′ 69–88 tetap bersumber
dari gambar Substack Part 1 (tim sebelumnya) — **tetap DRAF**, bukan peer-review.

### 3.2 Bisakah pusat Y diputuskan? Tidak — dan ada masalah baru

Jawaban: **tidak, dari tidak satu pun sumber yang sudah dibaca.**

- Teks Heavenly Order Part 5 (dibaca ulang lewat hasil pencarian sesi ini) memberi
  [Y] **hanya secara verbal, tanpa nomor ayat**: *"The ring centers on what may act as
  a summary of the surrounding parts; the punishment could have been avoided had they
  followed guidance."* Tidak ada angka ayat Y di teks Part 5, dan diagramnya berupa
  gambar (tidak terekstrak sebagai teks).
- **Temuan baru sesi ini — masalah pemakaian ganda ayat 67.** Dalam pemetaan dossier
  lama, [W]/[W′] dipetakan sebagai 64–66 ↔ **67** ("Allah telling us to repent while
  we are still alive in order to be successful" — itulah isi 28:67: *fa-ammā man tāba
  wa āmana wa ʿamila ṣāliḥan fa-ʿasā an yakūna min al-mufliḥīn*). Jika 67 sudah
  dipakai sebagai W′, maka kandidat Y = 67 akan **memakai ayat yang sama dua kali**
  dalam satu sub-cincin. Dossier lama sudah mencatat masalah sejenis ("ayat 64–66
  dipakai W dan X sekaligus") — masalah ini kini meluas ke Y. Kemungkinan yang tersisa:
  (i) Y = 67 dan W′ sebenarnya ayat lain (tetapi deskripsi W′ hanya cocok dengan 67);
  (ii) Y = 68 (*"Your Lord creates and chooses what He wills"* — pernyataan
  prerogatif ilahi yang cocok dengan tema ringkasan "hidayah hanya milik Allah",
  tetapi ini **inferensi tim penutup, bukan bukti**, dan tidak boleh dipakai untuk
  memutuskan); (iii) Y adalah gabungan 67–68. **Ketiganya tidak dapat diputuskan
  dari sumber yang ada.**
- Sub-cincin N–Y secara keseluruhan tetap DRAF, dan pemetaan V/W/X tetap DRAF
  (tumpang-tindih 64–66).

### 3.3 Bisakah segmen makro mana pun naik status? Tidak

- A 1–52 / B 53–68 / A′ 69–88: Heavenly Order app mengonfirmasi tiga bagian dan B
  sebagai pusat, tetapi tanpa rentang ayat dalam teks yang terbaca; sumber rentang
  tetap gambar Part 1. Status: **tetap DRAF** (bukan peer-review; riset penulis).
- Mikro-cincin 12 bagian (1–52): sumbernya video/reel media sosial; cakupan
  diperselisihkan (1–52 vs pasangan berakhir 39–42); pusat 14–24 vs 15–24 tidak
  konsisten. **Tetap DRAF.**
- Yang tetap TERVALIDASI hanyalah dua jangkar leksikal **sebagai fakta tekstual,
  bukan cincin**: akar R-D-D (28:7 → 13 → 85) dan ʿ-L-W + F-S-D (28:4 ↔ 83).
- Pembanding linear yang memperkuat status DRAF: TafsirLab membagi QS 28 menjadi
  5 blok linear (I 1–6, II 7–28, III 29–42, IV 43–60, V 61–88) dan Quran
  Architecture menjadi 6 gerakan — keduanya tanpa klaim cermin, dengan batas yang
  **berbeda** dari batas makro Heavenly Order (mis. blok IV TafsirLab 43–60 melintasi
  batas A/B Heavenly Order di 52/53). Tidak ada konsensus independen atas batas
  makro.

### 3.4 Yang kurang dan akses yang dibutuhkan (untuk Y dan makro)

1. **Diagram Part 5 dengan nomor ayat** — gambar di Substack Part 5 (atau gambar
   visualisasi baru 21 Okt 2026, PNG 1321×540, yang **gagal dibuka sesi ini**):
   perlu dibaca visual langsung lewat browser live oleh agen yang bisa membuka
   gambar. Bila gambar itu memuat nomor Y, Y tertutup; bila tidak, Y tetap terbuka.
2. **Konfirmasi langsung ke penulis Heavenly Order** (Substack/app) tentang nomor
   ayat Y dan tentang tumpang-tindih 64–66 di V/W/X — satu-satunya pihak yang dapat
   memutuskan pemetaan internal skemanya sendiri.
3. **Keputusan lab sebagai jalan keluar bila (1) dan (2) tidak membuahkan hasil:**
   tampilkan Y sebagai "pusat terbuka (kandidat terkuat 28:67, DRAF)" tanpa
   mengklaimnya, dan catat masalah pemakaian ganda ayat 67 di prototipe — atau
   putuskan menampilkan sub-cincin B tanpa pusat bernomor.
4. Untuk makro: tidak ada akses baru yang dapat menaikkan status — Heavenly Order
   adalah satu-satunya sumber skema ini; menaikkan ke TERVALIDASI membutuhkan sumber
   independen (peer-review atau klasik) yang tidak ada.

---

## 4. Al-Mu'minun (QS 23) — tiga segmen DRAF diperiksa dari Robinson 2000 langsung

### 4.1 Yang baru dibaca langsung sesi ini

**Robinson 2000, teks penuh (archive.org), Initial Tableau hlm. 94–95.**
Robinson membuka bagian itu dengan kualifikasi: *"The Initial Tableau at the beginning
of the sura appears to have a similar structure to the Central Hinge, although the
parallels between its members are less obvious."* Skemanya:

> A (1) Prosperous are the believers
> B (2) Those who in their prayer are humble
> C (3) And those who from vain talk turn away
> D (4) And those who for zakāt (lit. 'purity') are active
> D′ (5-7) And those who over their private parts are watchful…
> C′ (8) And those who their pledges and their covenant respect
> B′ (9) Those who over their prayers are watchful
> A′ (10-11) These are the inheritors, who shall inherit paradise…

Komentarnya (verbatim): *"A refers to the prosperity of the believers, whereas A′
explains what this prosperity comprises. B and B′ both mention prayer. **C and C′ are
opposites.** D refers to zakāt — almsgiving which purifies the giver — whereas D′
refers to purity in sexual relations."*

**Farrin Appendix B, pasangan 22–23 (antar-surah saja) — TERVALIDASI isinya.**
Kutipan dari `/tmp/farrin.txt` (Appendix B):

> "These two chapters, Medinan and middle Meccan respectively, are joined at their
> intersection by reference to the ultimate prosperity of believers, those who worship
> God and perform good deeds (22:77 and 23:1-4). Also, they both point to the creation
> of humankind as evidence of God's power to resurrect (22:5 and 23:12-15), and point
> both to Noah, 'Ad or Thamud, and Moses as earlier prophets who were rejected by their
> listeners (22:42, 44 and 23:23-41, 45-48)."

Ini menutup D-GEO-03 dari segi isi untuk QS 23: pasangan 22–23 memang ada di Farrin,
dengan korespondensinya — tetapi antar-surah, bukan cincin intra-surah. (Catatan kecil:
teks Farrin mengikat 22:77 dengan 23:1–**4**, bukan hanya 23:1 — selaras dengan
struktur Robinson yang menempatkan 23:1–4 sebagai pembuka tableau.)

### 4.2 Hasil per segmen DRAF

| Segmen | Hasil | Alasan |
|---|---|---|
| **C (23:3)** — berpaling dari laghw | **TETAP DRAF** | Satu-satunya bukti di Robinson adalah satu kata: *"C and C′ are opposites"* — tanpa jangkar leksikal apa pun, dan dengan kualifikasi penulis sendiri bahwa paralel tableau ini *"less obvious"*. Pembacaan langsung sesi ini **mengonfirmasi** penilaian tim sebelumnya, bukan mengubahnya. "Berpaling dari omong kosong" vs "menjaga amanat dan janji" juga bukan pasangan berlawanan yang alami — keduanya lebih tepat dibaca sebagai dua kebajikan menahan diri yang berbeda ranah. Tidak ada sumber lain yang dibaca yang memberi jangkar untuk pasangan ini. |
| **C′ (23:8)** — menjaga amanat & janji | **TETAP DRAF** | Alasan yang sama dengan C — keduanya satu pasangan yang sama; tidak dapat ditutup sebelah saja. |
| **D (23:4) sebagai poros tunggal** | **DITOLAK (ditutup, bukan DRAF)** | Robinson secara eksplisit **memasangkan** D dengan D′ (4 dengan 5–7) di bawah tema "purity" yang sama: zakat memurnikan pemberi, kesucian seksual memurnikan hubungan. Klaim QuranCodex "23:4 = poros tunggal" **bertentangan langsung** dengan sumber primer — bukan sekadar belum terbukti. Prototipe harus menampilkan pusat tableau sebagai **pasangan D/D′** dan mencatat klaim poros tunggal sebagai ditolak oleh Robinson. (Catatan OCR: teks archive.org menulis "C (8)" tanpa aksen prima — kemungkinan hilangnya tanda ′ saat OCR; bukan perbedaan isi.) |

**Skor mikro-cincin tetap 5/8 TERVALIDASI** (A, B, D/D′ sebagai pasangan, B′, A′)
dan 3 butir tidak tervalidasi — dengan perubahan kualitatif: butir ketiga kini
**DITOLAK**, bukan DRAF. Tidak ada segmen yang dihijaukan.

### 4.3 Catatan ambang (untuk keputusan manusia, opsional)

Ada satu pembacaan alternatif yang jujur untuk dicatat: lab sudah memakai tingkat
"TERVALIDASI sebagai skema yang diusulkan Robinson" untuk Central Hinge 54–63 —
artinya "akurat mewakili usulan Robinson, bukan satu-satunya tafsir yang benar".
Dengan ambang yang sama, C↔C′ *sebagai usulan Robinson* ("opposites") secara teknis
memenuhi syarat "mewakili usulan". Tim penutup **tidak** mengambil jalan ini, dengan
alasan: (a) tim sebelumnya yang sudah membaca Robinson memilih DRAF justru karena
bukti satu kata itu; (b) Robinson sendiri mengkualifikasi paralel tableau sebagai
"less obvious", sedangkan untuk Hinge ia memberi pembenaran leksikal rinci per
pasangan (ghamra 54↔63; nusāriʿu/al-khayrāt 56↔61); (c) menaikkan atas satu kata
akan menurunkan ambang yang lab tetapkan untuk dirinya sendiri. Bila pengguna
memutuskan ambang "sebagai usulan" sudah cukup, C/C′ dapat dinaikkan menjadi
TERVALIDASI-sebagai-usulan-Robinson **dengan catatan caveat lengkap** (satu kata,
tanpa jangkar leksikal, kualifikasi "less obvious") — bukan sebagai fakta teks.

### 4.4 Yang masih dibutuhkan untuk C/C′

- Jangkar leksikal independen (pengulangan kata/akar antara 23:3 dan 23:8) — tidak
  ada; pencarian kata tidak menunjukkan pasangan leksikal.
- Dukungan klasik (al-Biqa'i/al-Suyuti) untuk pasangan 3↔8 — tidak ada; klasik hanya
  mendukung bingkai falaḥ awal–akhir (23:1 ↔ 23:117) dan pola 7 rangkap di pembuka
  tanpa pasangan segmen.
- Tanpa salah satu dari keduanya, C/C′ tetap DRAF.

---

## 5. Daftar butir yang tertutup dan yang tetap terbuka

### 5.1 Tertutup sesi ini

- **K-01 (Kahf), isi Appendix B Farrin** — pasangan 18–19 ada, antar-surah saja
  (kutipan §2.1a). Tidak ada cincin intra-surah QS 18 dari Farrin.
- **D-GEO-03, isi Appendix B/C Farrin untuk 22–23 dan 27–28** — pasangan dan
  korespondensinya dibaca langsung (kutipan §3.1a, §4.1); keduanya antar-surah.
  Sisa D-GEO-03 yang masih formal: nomor halaman cetak Appendix B/C (hitungan dari
  PDF ebook: B ~100–114, C ~115–123; Kabakci: B 100–113, C 114–121 — selisih edisi
  ebook vs cetak, jangan dikutip sebagai nomor cetak pasti).
- **K-02 (Heavenly Order Part 2 Kahf tidak ditemukan)** — digantikan: skema lengkap
  Kahf kini terbit di app Heavenly Order (§2.1c). Yang belum diketahui: rentang ayatnya.
- **Klaim "23:4 poros tunggal"** — DITOLAK oleh Robinson 2000 yang dibaca langsung
  (§4.2).
- **Pusat Y Qasas** — dipastikan **tidak dapat diputuskan** dari sumber yang ada,
  dengan masalah baru pemakaian ganda ayat 67 (§3.2). Ini penutupan negatif yang
  tercatat, bukan penutupan dengan jawaban.

### 5.2 Tetap terbuka (dengan akses yang dibutuhkan)

| Butir | Yang dibutuhkan |
|---|---|
| Rentang ayat skema Kahf 8 segmen Heavenly Order | Cek live app/browser di `heavenlyorder.app/surah/18` (bagian QURANIC TEXT) |
| Keputusan manusia atas konflik pasangan Kahf (Opsi A/B/C, §2.4) | Membaca §2.2–2.4 dossier ini + al-Biqa'i 18:83 (sudah dibaca tim sebelumnya) |
| Pusat Y Qasas + tumpang-tindih V/W/X (64–66) | Gambar diagram Part 5 / visualisasi 21 Okt 2026 dibaca visual lewat browser live; atau konfirmasi penulis Heavenly Order |
| C/C′ Mu'minun (23:3 ↔ 23:8) | Jangkar leksikal atau dukungan klasik — keduanya tidak ditemukan; atau keputusan ambang §4.3 |
| Batas awal blok D Kahf (45 vs 47 vs 50) | Keputusan lab dengan bukti al-Biqa'i 18:50 (tetap terbuka dari validasi-sisa) |
| D-GEO-01 (PDF/cetakan LPMQ 2019 untuk 23/28) | PDF per-juz resmi / pemeriksaan cetakan fisik (di luar tugas ini) |
| Nomor halaman cetak Farrin (Appendix B/C, catatan Kursi) | Edisi cetak White Cloud Press 2014 |

---

## 6. Sumber

- Farrin, *Structure and Qur'anic Interpretation* (White Cloud Press, 2014) — PDF yang
  diunggah pengguna; ekstraksi `/tmp/farrin.txt` (5.363 baris). Kutipan Appendix B/C
  di §§2.1, 3.1, 4.1 berasal dari ekstraksi ini.
- Robinson, "The Structure and Interpretation of Sūrat al-Mu'minūn", *Journal of
  Qur'anic Studies* 2(1) (2000), hlm. 89–106 — teks penuh via archive.org
  (https://archive.org/stream/TheStructureAndInterpretationOfSuratAl-muminun/RobinsonNealTheStructureAndInterpretationOfSuratAl-muminunJournalOfQuranicStudies2i2000_djvu.txt).
- Heavenly Order app — `heavenlyorder.app/surah/18` dan `heavenlyorder.app/surah/28`
  (di-crawl 2026-11-30).
- Heavenly Order Substack — "Sūrat al-Qaṣaṣ (Part 5)" dan "New way to visualize Quran
  Structures" (21 Okt 2026).
- Arsip lab: `dossier-geometri-farrin-buku-2014.md`, `validasi-sisa-semua.md`,
  `crosscheck-gemini-geometri.md`, `dossier-geometri-muminun-qasas.md`,
  `dossier-geometri-kahf-nur.md`.
