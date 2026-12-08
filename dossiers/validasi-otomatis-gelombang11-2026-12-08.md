# Validasi Otomatis Gelombang 11 — QS 9 + QS 29 (Urdu) + Pasangan 55–56 + QS 1/QS 3/QS 12 Terblokir

**Tanggal:** 2026-12-08 (koordinator Gelombang 11; mandat pengguna 2026-12-01 22:03 PST + "Gelombang 11" 2026-12-08 12:37 PST)
**Status:** PROPOSAL-ONLY — tidak ada edit prototipe, tidak ada perubahan status, tanpa push GitHub, tanpa email, tanpa Agent37.
**Laporan tim:** `hidden_files/validasi-otomatis-gelombang11-tim-A-qs9-tawbah.md` (Tim A), `hidden_files/validasi-otomatis-gelombang11-tim-B-urdu-qs12-qs29.md` (Tim B, 231 baris), `hidden_files/validasi-otomatis-gelombang11-tim-C-qs1-qs3.md` (Tim C, 253 baris), `hidden_files/validasi-otomatis-gelombang11-tim-D-pasangan-55-56.md` (Tim D, 197 baris).
**Baseline:** hero **202 model**, hijau **137** (50 `validated` + 87 `validatedAttr`), DRAF **63**, SEBAGIAN TERVALIDASI **2** (Nur 6/8, Mu'minun 5/8). §9A terakhir yang tercatat: **230** (Gelombang 10 selesai diterapkan + didorong 2026-12-08, commit 80627101; perbaikan tombol Islahi selesai 2026-12-08 — §9A 142 TERTUTUP).

## §0. Ringkasan eksekutif

- **2 usulan model baru:** QS 9 `taubahIslahi` (26 bagian, Analysis Inggris Saleem, dibaca penuh secara visual, ubin terverifikasi; payload siap) dan QS 29 `ankabutIslahi` (8 bagian, tamhid **Urdu** Vol. 6, varian B ternormalisasi direkomendasikan; payload dibangun koordinator karena Tim B tidak membangunnya).
- **1 usulan lapisan pasangan:** pasangan baru 55–56 dari saksi badan-teks (Tim D merekomendasikan TERIMA; L1 41 → 42 pasangan; hero/hijau/DRAF **tidak berubah** karena lapisan pasangan bukan model).
- **Terblokir:** QS 1 (kini dengan alasan **struktural** — daftar isi Vol. 1 sendiri membuktikan QS 1 hanya 8 judul esai), QS 3, QS 12 (prosa di kedua edisi), QS 29 jalur Inggris (celah edisi Inggris).
- **Dua unduhan berhasil via curl langsung** (text-fetch dulu gagal): PDF Tawbah per-surah (110 hlm., md5 `85f1f79a…`, diarsipkan) dan PDF Vol. 5 Inggris (580 hlm., md5 `4a27c681…`, diarsipkan) — keduanya kini berkas durable di `hidden_files/`.
- **Koreksi pemetaan volume:** Urdu Vol. 5 = QS 20–28 (BUKAN 20–29), Urdu Vol. 6 = QS 29–39 — menjelaskan mengapa QS 29 terlewat di semua gelombang. Nama berkas Inggris Vol. 5 ("through_29") adalah kesalahan sumber (al-Qaṣaṣ = QS 28).
- **PTIQ tidak dicek ulang ronde ini** — pengguna memutuskan 2026-12-08 menunda semua kerja ILL+PTIQ ke lain waktu (dicatat di MEMORY.md); bukan bagian gelombang ini.
- **Caveat tombol UI (§9A 142) sudah TERTUTUP** (perbaikan selesai 2026-12-08: 84 tombol; seluruh 202 model dapat dipilih). Kedua usulan model baru menyertakan rencana tombol + kunci i18n `btn*` yang diterapkan **bersama** lapisan data, agar cacat itu tidak terulang.
- **Dampak angka bila ke-3 butir disetujui apa adanya:** hero 202 → **204**; hijau 137 → **139** (50 `validated` + 89 `validatedAttr`); DRAF tetap 63; SEBAGIAN tetap 2 (139+2+63 = 204 ✓). RING_FOR_SURAH tidak berubah (76 kunci). L1 pasangan 41 → 42.

## §1. Pemetaan nomor §9A (231–233)

Nomor terakhir di standar: 230. Pemetaan disepakati koordinator:

| §9A | Butir | Isi |
|---|---|---|
| 231 | Tim A | QS 9 `taubahIslahi` (26 bagian) — TERVALIDASI (atribusi), dengan sub-putusan provenansi (kompilasi ulang 2023) |
| 232 | Tim B + koordinator (payload) | QS 29 `ankabutIslahi` (8 bagian, Urdu Vol. 6) — TERVALIDASI (atribusi) diusulkan, dengan sub-putusan atribusi Urdu + varian A/B (tumpang ayat 7) |
| 233 | Tim D | Pasangan Islahi baru 55–56 dari saksi badan-teks — TERVALIDASI (atribusi), L1 41 → 42 pasangan |

## §2. Tabel master — 2 model baru

| Model (QS) | Segmen | Ayat | Sumber | Payload |
|---|---|---|---|---|
| `taubahIslahi` (9) | 26 | 129 | Analysis Inggris Saleem, PDF Tawbah hlm. 1–5 (visual penuh) | `payload-gel11-taubahIslahi.txt` (50.481 byte) |
| `ankabutIslahi` (29) | 8 | 69 | Tamhid Urdu Vol. 6, bagian (ب) مطالب کا تجزیہ (varian B) | `payload-gel11-ankabutIslahi.txt` (20.796 byte, dibangun koordinator) |

Keduanya sekuensial (`pivotIndex: -1`), tanpa pusat; `trans` kosong 26/26 dan 8/8 (pengisian terjemahan gelombang terpisah, dengan verifikasi ke cetakan Kemenag 2019 / Saheeh International).

## §3. Per butir — temuan, bukti, rekomendasi

### §9A 231 — QS 9 at-Tawbah, `taubahIslahi`, 26 bagian — TERVALIDASI (atribusi), dengan sub-putusan provenansi (Tim A)

Bukti: Islahi, *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah al-Tawbah — "Analysis of Meanings", PDF hlm. 1–5, cetak hlm. 1–5 — dibaca penuh 2026-12-08 **secara visual** (render `pdftoppm` 150 dpi; berkas tanpa lapis teks — pindaian gambar; tanpa OCR karena alat tidak tersedia) dari PDF per-surah `hidden_files/tadabbur-e-quran-vol-3-surah-tawbah-09.pdf` (110 hlm., md5 `85f1f79a94c549a1596a0698bb1d3307`; unduhan langsung dari amin-ahsan-islahi.org). Rute Gelombang 10 Tim C §5 **terselesaikan**: berkas yang dulu gagal dibaca (text-fetch bodi kosong) kini terbaca penuh.

Rentang (26 bagian): 1–4, 5–6, 7–16, 17–22, 23–28, 29–35, 36–37, 38–42, 43–46, 47–52, 53–57, 58–60, 61–66, 67–70, 71–72, 73–78, 79–84, 85–96, 97–101, 102–106, 107–110, 111–113, 114–116, 117–118, 119–122, 123–129. Tema (ringkas, ID, dari teks Islahi langsung): 1–4 deklarasi pembebasan dari musyrik pelanggar perjanjian; 5–6 perangi musyrik + suaka; 7–16 tiada perjanjian baru; 17–22 Baitullah hanya untuk mukmin; 23–28 keluarga vs iman, Hunayn; 29–35 Ahli Kitab + jizyah; 36–37 perang kolektif, bulan haram, nasi'; 38–42 munafik pengelak jihad, kisah gua; 43–46 teguran lembut kepada Nabi; 47–52 ketiadaan munafik menguntungkan; 53–57 infak munafik tak bernilai; 58–60 munafik pemburu sedekah; 61–66 propaganda + sumpah palsu; 67–70 watak munafik; 71–72 watak mukmin; 73–78 tegas terhadap munafik; 79–84 ejekan + larangan istighfar; 85–96 alasan palsu; 97–101 munafik Badui, as-sabiqun; 102–106 tobat diterima; 107–110 Masjid Dirar; 111–113 perjanjian Allah–mukmin; 114–116 larangan istighfar bagi musyrik; 117–118 tobat umum; 119–122 ikuti Nabi, utusan belajar; 123–129 arahan umum, tawakal. **Ubin terverifikasi programatik vs Tanzil (koordinator, §7): 26 segmen, 129 ayat, kontigu 1–129, tanpa koreksi label.**

**Provenansi — Saleem terverifikasi, dengan satu caveat yang dicatat jujur.** Metadata PDF (Word "09 Surah Tawbah _2__azeem.doc", Author Azeem Ayub, PScript5.dll + GPL Ghostscript 9.06, dibuat 2023-06-21) menunjukkan kompilasi ulang, bukan typeset asli; berkas tanpa halaman judul sehingga kredit penerjemah tidak tercetak. Lima bukti konvergen bahwa teksnya terjemahan Saleem: (1) baris kaki hak cipta identik kata demi kata dengan Vol. 3 lokal edisi Saleem untuk QS 8; (2) konvensi "Analysis of Meanings", label "Verses (x-y)", "(sws)" yang sama; (3) salinan dokumen yang sama di Scribd mencantumkan Author Amin Ahsan Islahi dan kalimat Analysis yang sama; (4) kolofon Islahi sendiri "Lahore, 15 August 1969" menutup berkas (PDF hlm. 110); (5) dihos di amin-ahsan-islahi.org sebagai "Tadabbur e Quran Vol.3 [Surah Tawbah (09)]". Bukti ini lebih kuat daripada kasus QS 4 Gelombang 10 (Vol. 2 tanpa halaman judul, yang tetap direkomendasikan TERVALIDASI dengan putusan-dalam-putusan dan disetujui pengguna dalam §9A 223–230). **Sub-putusan (§4.1):** bila pengguna menerima bukti konvergen: TERVALIDASI (atribusi). Bila menahan: masuk sebagai DRAF (bukan gugur — rentangnya tetap Islahi, hanya saksinya yang ditahan).

Catatan lain (dicatat, bukan dasar model): pendahuluan QS 9 menyatakan sendiri hubungan pasangan QS 8↔QS 9 ("the same as what a text has with its explanation or what a premise has with its real objective") — ini **menguatkan klasifikasi dossier yang sudah ada** (QS 8–9 = LINK KUAT, bukan pasangan eksplisit; dossier §6) — **tidak ada usulan perubahan L1** dari temuan ini. Tafsir sendiri 11 bagian (Section 1: 1–28 terverifikasi di berkas; II–XI per daftar isi Scribd, belum dicek visual satu per satu); "Section V" terdaftar (42–60) sehingga bertumpang tindih dengan Section IV (38–42) pada ayat 42 — pengelompokan tafsir saja, bukan cacat Analysis. QS 9 tanpa basmalah — `ar` S1 langsung 9:1; ۞ di S22 dipertahankan. Model live `taubah` tidak berubah; `RING_FOR_SURAH[9]` tetap `taubah`. **Rekomendasi: TERVALIDASI (atribusi).**

### §9A 232 — QS 29 al-'Ankabut, `ankabutIslahi`, 8 bagian (tamhid Urdu Vol. 6) — TERVALIDASI (atribusi) diusulkan, dengan DUA sub-putusan (Tim B + koordinator)

Bukti: Islahi, *Tadabbur-e-Quran*, edisi **Urdu** Vol. 6 (Faran Foundation 2009) — tamhid QS 29, bagian (ب) "سورۃ کے مطالب کا تجزیہ" — dibaca 2026-12-08 dari OCR primer archive.org item `tadabbur-e-quran` (`tadabbur-e-quran-vol-6_djvu.txt` baris 201–316) + reproduksi blogspot `urdu-daira-maarif-e-quran.blogspot.com/2017/11/29.html` (mengutip "تدبر قرآن از امین احسن اصلاحی"). Bagian (الف) عمود adalah prosa; bagian (ب) memuat 8 rentang bernomor.

Rentang **apa adanya** (cetakan): 1–7, 7–13, 14–40, 41–45, 46–52, 53–55, 56–60, 61–69 — cakupan 1–69 tanpa celah, **tumpang ayat 7** (di segmen 1 dan 2). Rentang **ternormalisasi (varian B, direkomendasikan Tim B):** 1–6, 7–13, 14–40, 41–45, 46–52, 53–55, 56–60, 61–69 — **ubin eksak** (verifikasi koordinator, §7). Tema (glos kerja Tim B, DRAF): 1–6/7 ujian di jalan kebenaran adalah sunnah Allah, pemisah mukmin–munafik; 7–13 batas ketaatan orang tua, tiap orang menanggung amalnya sendiri; 14–40 kisah Nuh, Ibrahim, Lut, Madyan, 'Ad, Thamud, Qarun, Fir'aun, Haman sebagai dalil sejarah; 41–45 perumpamaan sarang laba-laba, sampaikan Kitab dan tegakkan salat; 46–52 jawaban atas keberatan Ahlul Kitab, adab berdebat; 53–55 jawaban bagi yang tergesa meminta azab; 56–60 arahan hijrah bagi mukmin tertindas; 61–69 penutup — hujah tauhid dari pengakuan musyrikin sendiri.

**Peringatan kejujuran label (wajib dibaca pengguna):** label TERVALIDASI lab selama ini = atribusi **edisi Inggris (Saleem) yang dibaca langsung**. Model ini bersumber dari **edisi Urdu** — atribusi Urdu **butuh putusan pengguna tersendiri** (§4.2). Jangan disajikan sebagai TERVALIDASI atribusi Inggris tanpa putusan itu. **Kualitas bukti digit:** angka bersih berasal dari reproduksi blogspot (sekunder, verbatim); OCR primer mengonfirmasi struktur/prosa dan **2 dari 8 rentang terbaca legibel** (14–40 di baris 270; 53–55 di baris 298) — verifikasi visual halaman cetak Vol. 6 (mis. via BookReader archive.org oleh agen dengan akses browser) disarankan sebagai penguat sebelum penetapan status akhir, tetapi tidak menghalangi pengajuan proposal ini. Glos Indonesia adalah terjemahan kerja Tim B (DRAF), bukan dasar model — dasar model adalah angka rentang (bahasa-independen, terverifikasi ubin) dan kutipan Urdu verbatim.

**Konteks celah edisi Inggris (§5.4):** edisi Inggris TIDAK memuat QS 29 — Vol. 5 Inggris (580 hlm., md5 `4a27c681…`, diunduh ronde ini) berakhir di QS 28 (tafsir terakhir QS 28:88 + kolofon "29 March 1974"); Vol. 6 Inggris mulai QS 30; item `tadabbur_eng` archive.org tidak memuat berkas QS 29 sama sekali. Koreksi pemetaan: Urdu Vol. 5 = QS 20–28 (bukan 20–29), Urdu Vol. 6 = QS 29–39. QS 29 adalah satu-satunya surah di rentang 28–39 yang terlewat — persis karena celah edisi Inggris. **Sub-putusan (§4.2 + §4.3):** (a) terima atribusi Urdu sebagai TERVALIDASI, atau tahan ke DRAF; (b) varian A (apa adanya, tumpang ayat 7) atau varian B (ternormalisasi 1–6/7–13 — direkomendasikan Tim B, preseden koreksi label cetak Gelombang 9). **Rekomendasi: TERVALIDASI (atribusi, edisi Urdu) + varian B.**

### §9A 233 — Pasangan Islahi baru 55–56 dari saksi badan-teks — TERVALIDASI (atribusi), L1 41 → 42 pasangan (Tim D)

Bukti: Islahi, *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Vol. 8 — intro Section III QS 55 (PDF hlm. 126 = hlm. cetak 126), dibaca penuh 2026-12-08 dari PDF lokal (md5 `c300d118…`): *"The details of the difference of status between both these groups is mentioned in the next sūrah: Sūrah al-Wāqi'ah which forms a pair with the current sūrah."* (Konteks: ay. 46–61 surga muqarrabīn, ay. 62–78 surga aṣḥāb al-yamīn; QS 56:7–10 membagi tiga golongan lalu memerinci derajat masing-masing — pola singkat→rinci kanonik pasangan L1.) Blok pembuka QS 55 (hlm. 105) hanya LINK ke QS 54, tanpa kata "pair" — inilah dasar klasifikasi dossier selama ini (QS 55 = LINK); blok pembuka QS 56 (hlm. 135) menjadikannya ringkasan QS 50–55 (G), tanpa kata "pair".

**Preseden formula:** kalimat hlm. 126 identik kata demi kata dengan saksi badan-teks QS 16→17 yang sudah diterima dossier §3.3 butir 3 (*"These details are provided in verses 22-39 of Sūrah Banī Isrā'īl, which forms a pair with the current sūrah"*, Vol. 4, PDF hlm. 344, badan 16:90 — diverifikasi ulang langsung ronde ini). **Sapu 9 volume (ronde ini, pola "forms a pair" + "counterpart of this sūrah" / "counterpart of Sūrah"):** 14 saksi badan-teks rujukan-ke-depan ditemukan — 13 menunjuk pasangan L1 (QS 6→7 ×2, 16→17, 26→27, 42→43, 50→51, 56→57, 77→78 ×2, 81→82 ×2, 87→88, 93→94); hanya QS 55→56 yang belum tercatat; **nol contoh pemakaian longgar**. Hitungan "forms a pair": 18× korpus — 14 blok pembuka (semua L1), 3 badan (16→17, 93→94, 55→56), 1 teologis (dunia–akhirat, dikeluarkan). **Koreksi metode:** klaim dossier §3.3 butir 4 ("tidak ada pasangan 'forms a pair' lain yang terlewat") terbukti salah — grep "forms a pair with the previous" buta terhadap "with the current sūrah", "along with … forms a pair" (blok QS 94), dan "which forms a pair with Sūrah Ḍuḥā" (badan QS 93); konsekuensi tingkat pasangan tepat satu: 55–56.

**Dua pembacaan (disajikan adil di laporan Tim D):** (a) **longgar** — "pair" di hlm. 126 bukan klaim pasangan formal (cakupan metode L1 = blok pembuka; doktrin universal "Each sūrah has a counterpart", Vol. 8 hlm. 90–91; QS 56 menunjuk QS 57) — L1 tetap 41; (b) **saksi badan-teks** — hlm. 126 menyatakan pasangan 55–56 — L1 menjadi 42. **Tim D merekomendasikan (b)** dengan tiga alasan penentu: (1) tidak ada contoh pemakaian longgar di korpus — membaca hlm. 126 secara longgar adalah pengecualian tanpa preseden, sementara membaca seragam atas 14 saksi adalah konsisten; (2) formula identik dengan preseden QS 16 yang lab sendiri terima — menolaknya di sini membutuhkan pembedaan "koroborasi vs dasar-tunggal" yang tidak ada dalam teks Islahi mana pun; (3) keberatan terhadap (b) bersifat struktural (partisi ketat, cakupan metode blok-pembuka, "the counterpart" hlm. 139), bukan tekstual — taksonomi harus mengikuti bukti, bukan sebaliknya. **Temuan penguat kedua (bukan putusan status):** badan QS 56 (Vol. 8, PDF hlm. 139, penjelasan 56:7–10) menyebut QS 57 *"the counterpart of this sūrah"* — pasangan 56–57 kini dua-sisi (blok QS 57 hlm. 167 + badan QS 56 hlm. 139); dicatat di dossier.

**Perubahan bila (b) disetujui:** L1 41 → **42 pasangan**; QS 55 LINK → **P** (dengan QS 56); QS 56 tetap G (ringkasan QS 50–55) **dan** menjadi anggota dua pasangan pertama (55–56 dan 56–57); QS 57 tetap P. **Hero 202 / hijau 137 / DRAF 63 / SEBAGIAN 2 TIDAK berubah** (lapisan pasangan bukan model); model `rahman` tetap model utama QS 55; `waqiah` tetap model utama QS 56; `rahmanIslahi` (Gelombang 10 Tim B) tidak dipengaruhi. Caveat: ini pasangan pertama yang hanya bersaksi dari badan-teks (perluasan metode §3.2 dossier — saksi badan-teks dapat menciptakan pasangan bila memakai formula pair/counterpart + rujukan surah spesifik + pola singkat→rinci); korespondensi istilah Urdu dengan "pair/counterpart" tetap DRAF (§9A 34 catatan a); sapu pola non-formula ("its counterpart", "paired with") belum exhaustif — sapu lanjutan dijadwalkan, bukan prasyarat putusan ini. **Bila pengguna memilih (a):** butir ini diganti catatan dossier bahwa kalimat hlm. 126 diklasifikasikan pemakaian komplementer BUKAN pasangan L1 (alasan eksplisit dicatat), L1 tetap 41, dan inkonsistensi formula-dengan-QS-16 dicatat eksplisit sebagai keterbatasan yang diterima. **Rekomendasi: TERIMA pembacaan (b).**

## §4. Putusan-dalam-putusan (bagian dari persetujuan batch)

Empat butir. Menyetujui batch berarti menyetujui keempatnya sesuai rekomendasi; menolak satu menggugurkan/mendemosi butirnya (lihat §8 untuk varian angka).

### 4.1 §9A 231 (QS 9) — provenansi kompilasi ulang 2023
Berkas Tawbah tanpa halaman judul; metadata menunjukkan kompilasi ulang 2023 (Author Azeem Ayub). Bukti konvergen Saleem (§3, lima jalur). **Bila pengguna menerima bukti konvergen: `taubahIslahi` masuk TERVALIDASI (atribusi). Bila menahan: masuk sebagai DRAF** (bukan gugur — rentangnya tetap Islahi, hanya saksinya yang ditahan). Varian angka: hero tetap 204 (bila §9A 232 juga masuk), hijau 138, DRAF 64.

### 4.2 §9A 232 (QS 29) — atribusi Urdu
Label TERVALIDASI lab selama ini = atribusi edisi Inggris (Saleem) yang dibaca langsung. Model ini bersumber dari edisi Urdu yang dibaca langsung (OCR primer + reproduksi verbatim). **Bila pengguna menerima atribusi Urdu sebagai TERVALIDASI: `ankabutIslahi` masuk TERVALIDASI (atribusi). Bila menahan: masuk sebagai DRAF** (bukan gugur). Varian angka: hero tetap 204, hijau 138, DRAF 64.

### 4.3 §9A 232 (QS 29) — varian A vs B (tumpang ayat 7)
Cetakan menulis segmen 1 = 1–7 dan segmen 2 = 7–13 (ayat 7 di dua segmen). **Varian A (apa adanya):** 1–7, 7–13, … — cakupan penuh, tumpang 1 ayat. **Varian B (ternormalisasi — DIREKOMENDASIKAN):** 1–6, 7–13, … — ubin eksak; preseden koreksi label cetak Islahi Gelombang 9 (mis. QS 10: 59–66 + 67–70; QS 11: 100–123); cetakan asli dicatat di modelNote agar koreksi auditable. Pilihan varian tidak mengubah hitungan (hero/hijau sama), hanya rentang segmen 1.

### 4.4 §9A 233 (pasangan 55–56) — pembacaan (b) vs (a)
Persetujuan butir ini berarti menerima pembacaan saksi badan-teks (b): L1 41 → 42. **Bila pengguna memilih pembacaan longgar (a):** butir ini menjadi catatan dossier (hlm. 126 diklasifikasikan komplementer, bukan pasangan L1; inkonsistensi formula-dengan-QS-16 dicatat eksplisit); L1 tetap 41; tidak ada perubahan hero/hijau/DRAF dalam kedua kasus.

## §5. Tetap terblokir

### 5.1 QS 1 al-Fatihah — TERBLOKIR, kini dengan alasan struktural (Tim C)
Daftar isi Vol. 1 Kayani sendiri (Open Library, work `OL16812219W`, ed. `OL25437703M`, IBT 2006/2007, ISBN 9789839154887, dibaca penuh) menunjukkan QS 1 terdiri dari hanya **8 judul esai** — Theme, Style, Word study and explanation, Rationale of the sūrah, The need for prophethood, A supplication, An introduction to the Qur'ān, Relationship with subsequent sūrahs — **tanpa pembagian bernomor sama sekali**, sementara QS 2 dalam volume yang sama memiliki "An overview of the contents" + segmen bernomor (Verses 1-5 … 284-286). Jadi ketiadaan pembagian bernomor QS 1 adalah **ciri buku itu sendiri**, bukan cacat salinan. Dikoroborasi cuplikan Scribd Fatiha/Baqarah (judul sama kata demi kata). Bahkan bila Vol. 1 lengkap ditemukan, hasil yang diharapkan adalah konfirmasi struktur esai, bukan model bernomor. Koreksi lokal Vol. 1: lapis teksnya hanya Prakata (295 baris; 0× "fatiha"/"rationale" di luar Prakata); ~92 hlm. sisanya gambar. Hlm. cetak 1–59 yang hilang berisi materi awal + awal tafsir basmalah, bukan Analysis tersembunyi. Daftar berkas `tadabbur_eng` (87 berkas): hanya QS 30–114 + Prakata, **tanpa QS 1–29**.

### 5.2 QS 3 Ali 'Imran — TERBLOKIR (Tim C)
Tidak ditemukan pembagian bernomor. **Konteks baru:** Kayani Vol. 2 ADA sebagai buku komersial (IBT 2018, "Tafsir of Surah Ali 'Imran", 65 MYR, OutOfStock; PDF £2.36 — TIDAK dibeli) — relevan untuk sub-putusan penerjemah Vol. 2 Gelombang 10 §1.4: kini ada **dua** terjemahan Inggris Vol. 2 (Saleem, berkas lokal, penerjemah tak terverifikasi; dan Kayani, 2018) — tetapi tidak mengubah apa pun bagi QS 3, karena Kayani menerjemahkan teks Urdu yang sama. Rute terbuka ronde berikutnya (perlu browser live / pembaca Urdu): Rekhta Vol. 002 (muqaddamah QS 3 di awal volume), pembaca Urdu Vol. 2 amin-ahsan-islahi.org, ghamidi.tv Vol. 2 (URL belum ditemukan). Pertanyaan: apakah muqaddamah Urdu QS 3 memuat rentang bernomor atau prosa seperti edisi Inggris? DILARANG menurunkan dari judul bagian tafsir; OCR ~190 hlm. tafsir di luar mandat.

### 5.3 QS 12 Yusuf — TERBLOKIR di kedua edisi (Tim B)
Tamhid Urdu QS 12: (الف) عمود prosa; (ب) مطالب کا تجزیہ **satu paragraf prosa** yang hanya mengutip Yusuf 90; (ج) daftar bernomor 1–5 yang isinya **lima alasan** kisah Yusuf adalah *aḥsan al-qaṣaṣ* — BUKAN rentang ayat. Konsisten dengan Analysis Inggris (prosa, Vol. 4 hlm. 144–145). Tidak ada model. Judul bagian tafsir Inggris (I 1–6 … VI 102–111) tetap DILARANG sebagai dasar rentang.

### 5.4 QS 29 al-'Ankabut — jalur Inggris TERBLOKIR (celah edisi Inggris; terkonfirmasi positif)
Vol. 5 Inggris (580 hlm., md5 `4a27c681…`) berakhir di QS 28 (tafsir terakhir QS 28:88 + kolofon "29 March 1974", tajuk berjalan "Surah al-Qaṣaṣ (28)"); hanya 4 rujukan silang ke "Ankab". Nama berkas `tadabbur_eng` "_vol_5_sura_20_through_29.pdf" dan judul halaman judul "Sūrah Ṭāhā (20) – Surah al-Qaṣaṣ (29)" adalah kesalahan sumber (al-Qaṣaṣ = QS 28). Vol. 6 Inggris mulai QS 30. **QS 29 adalah satu-satunya surah di rentang 28–39 yang terlewat** — persis karena celah ini. (Jalur Urdu kini diusulkan, §9A 232.)

### 5.5 Daftar terblokir keseluruhan — 22 surah
Daftar terblokir Gelombang 9 (23 surah, §5.6 — diverifikasi ulang masih berlaku) kini **22** setelah QS 55 keluar (Gelombang 10, diterapkan). QS 9 dan QS 29 keluar bila §9A 231–232 disetujui → **20**. QS 1, QS 3, QS 12 tetap terblokir (§5.1–5.3).

## §6. Catatan lain

- **Unduhan baru yang diarsipkan ronde ini:** `hidden_files/tadabbur-e-quran-vol-3-surah-tawbah-09.pdf` (110 hlm., 79.279.685 byte, md5 `85f1f79a94c549a1596a0698bb1d3307`) dan `hidden_files/tadabbur-e-quran-vol-5-english.pdf` (580 hlm., 9.273.806 byte, md5 `4a27c681ce91bd52e359c2f1e4d5e29c`) — keduanya via `curl` langsung setelah text-fetch gagal/timeout; kini berkas durable.
- **Koreksi pemetaan volume (Tim B):** Urdu Vol. 4 = QS 10–19 (terverifikasi); Urdu Vol. 5 = **QS 20–28** (bukan 20–29); Urdu Vol. 6 = **QS 29–39**. Koreksi ini sebaiknya dicatat di dossier Islahi saat penerapan §9A 232 (agar kesalahan lama tidak terulang di gelombang berikutnya).
- **QS 8–9:** pendahuluan QS 9 menguatkan klasifikasi dossier yang sudah ada (LINK KUAT, bukan pasangan eksplisit) — **tidak ada usulan perubahan L1**.
- **Kayani Vol. 2 (komersial):** dua terjemahan Inggris Vol. 2 kini ada (Saleem + Kayani 2018) — konteks untuk sub-putusan penerjemah Vol. 2 Gelombang 10 §1.4; tidak mengubah status apa pun.
- **Rute terbuka yang tidak dikerjakan ronde ini (masing-masing perlu browser live):** verifikasi booklet Fatiha `isbn_9780954585907` (archive.org; hanya verifikasi, bukan penyelamat — Tim C menilai hasilnya kemungkinan besar tetap struktur esai); muqaddamah Urdu QS 3 (Rekhta Vol. 002 / pembaca Urdu Vol. 2); verifikasi visual halaman cetak tamhid Urdu QS 29 (BookReader archive.org, penguat status §9A 232).
- **PTIQ tidak dicek ulang ronde ini** — pengguna memutuskan 2026-12-08 menunda semua kerja ILL+PTIQ ke lain waktu (dicatat di MEMORY.md). Daftar ILL tetap 13 butir; 12/13 belum terkirim; tidak ada tindak lanjut baru.
- **Rute yang tidak digunakan (disiplin gratis-legal):** Scribd paywall (Tadabbur 001 Surah Al Fatiha), imambooks PDF £3.74, IHRC cetak £9.00, Rekhta di luar batas gratis (5 hlm./tahun), tautan spam firebaseapp (tidak dibuka).
- **Sisa Gelombang 10: NIHIL** — kedelapan butir disetujui penuh dan diterapkan penuh 2026-12-08 (commit 80627101). Tidak ada sisa yang dicari atau ditemukan.
- **Temuan penguat Tim D (bukan putusan status):** QS 56 badan hlm. 139 membuat pasangan 56–57 dua-sisi (blok QS 57 hlm. 167 + badan QS 56 hlm. 139); dicatat di dossier bila §9A 233 diterapkan.
- **Koreksi metode dossier (Tim D):** klaim §3.3 butir 4 ("tidak ada pasangan 'forms a pair' lain yang terlewat") terbukti salah; konsekuensi tingkat pasangan tepat satu: 55–56.

## §7. Verifikasi independen koordinator (2026-12-08)

1. **Nomor §9A:** §9A 231/232/233 muncul **0×** di `standar-korpus.md` (terakhir 230) — pemetaan §1 tidak bertabrakan.
2. **Payload `taubahIslahi`:** 50.481 byte; `node --check` lolos; kunci `taubahIslahi` 1×; `validatedAttr` 1×; 26 segmen; `mirror:-1` 26×; `trans` kosong 26/26; **ubin diverifikasi ulang programatik vs Tanzil: 129/129 unik, kontigu 1–129, tanpa celah/tumpang**; Arab 26/26 byte-identik Tanzil.
3. **Payload `ankabutIslahi`:** dibangun koordinator (Tim B tidak membangunnya) — 20.796 byte; `node --check` lolos; kunci `ankabutIslahi` 1×; 8 segmen; `trans` kosong 8/8; **Arab 8/8 byte-identik Tanzil** (diverifikasi ulang dari payload tertulis dengan regex jangkar-baris — regex pertama keliru menghitung 35 kecocokan karena ikut menghitung bidang `ar` pada judul/sumber/modelNote; diperbaiki, 8/8 benar); refs S1–S8 benar; **ubin diverifikasi ulang: varian A 70 entri / 69 unik (tumpang ayat 7 saja); varian B 69/69 eksak**.
4. **Pasangan 55–56 (spot-check):** Vol. 8 hlm. 126 "forms a pair" 1× ✓; hlm. 139 "counterpart" 1× ✓ (frasa terbelah lintas baris dalam `pdftotext` dengan diakritik Arab di sela — artefak render, bukan selisih dari kutipan Tim D); md5 Vol. 8 `c300d118…` terverifikasi.
5. **Unduhan:** md5 terverifikasi (Tawbah `85f1f79a…`, Vol. 5 Inggris `4a27c681…`); Tawbah 110 hlm.; Vol. 5 Inggris 580 hlm.
6. **Yang TIDAK diverifikasi independen oleh koordinator** (mengandalkan tim + bukti terlampir): pembacaan visual penuh Analysis QS 9 (Tim A + pemeriksaan ubin); pembacaan OCR Urdu (Tim B + triangulasi blogspot; verifikasi visual cetak disarankan sebagai penguat); sapu 9-volume pasangan (Tim D + spot-check hlm. 126/139; hlm. 344 preseden QS 16 tidak dicek ulang koordinator — tercatat di laporan Tim D dengan halaman dan kutipan).

## §8. Dampak angka per skenario (baseline hero 202, hijau 137, DRAF 63, SEBAGIAN 2; L1 41 pasangan)

| Skenario | Hero | Hijau | DRAF | SEBAGIAN | L1 |
|---|---|---|---|---|---|
| Semua 3 butir disetujui sesuai rekomendasi (231 TERVALIDASI, 232 TERVALIDASI varian B, 233 pembacaan b) | **204** | **139** | 63 | 2 | **42** |
| 231 ditahan → DRAF | 204 | 138 | 64 | 2 | 42 |
| 232 ditahan → DRAF (atribusi Urdu ditahan) | 204 | 138 | 64 | 2 | 42 |
| 231 + 232 ditahan → DRAF | 204 | 137 | 65 | 2 | 42 |
| 232 ditolak | 203 | 138 | 63 | 2 | 42 |
| 233 ditolak / pembacaan (a) dipilih | 204 (bila 231+232 masuk) | 139 | 63 | 2 | **41** |
| Hanya 231 | 203 | 138 | 63 | 2 | 41 |
| Hanya 232 (varian B, Urdu diterima) | 203 | 138 | 63 | 2 | 41 |
| Hanya 233 | 202 | 137 | 63 | 2 | **42** |
| Tidak ada model disetujui | 202 | 137 | 63 | 2 | 41 |

RING_FOR_SURAH tidak berubah dalam semua skenario (76 kunci). §9A 231/232 tidak mengubah `MODEL_NAMES` model lama (hanya menambah kunci baru); §9A 233 tidak mengubah model sama sekali.

## §9. Batasan (catatan jujur)

- **Proposal-only.** Tidak ada edit prototipe, tidak ada perubahan status, tidak ada push GitHub, tidak ada email, tidak ada Agent37, tidak ada ILL, tidak ada portal geometryqu, tidak ada sentuhan kerja main chat.
- **QS 9 dibaca visual** (tanpa lapis teks, tanpa OCR) — risiko salah baca satu angka rentang dimitigasi pemeriksaan ubin (angka yang salah baca akan memutus ubin; ubin 129/129 kontigu).
- **Bukti digit QS 29:** 6 dari 8 rentang bergantung pada angka bersih reproduksi sekunder (blogspot); 2 dari 8 terbaca legibel di OCR primer. Verifikasi visual halaman cetak Vol. 6 (BookReader) disarankan sebagai penguat sebelum penetapan status akhir.
- **Glos Indonesia Tim B + render EN/AR** segmen QS 29 adalah komposisi lab (DRAF) — dasar model adalah angka rentang (bahasa-independen) dan kutipan Urdu verbatim.
- **Kesimpulan QS 1** bertumpu pada daftar isi + cuplikan Scribd, bukan pembacaan penuh booklet Fatiha; verifikasi booklet hanya akan mengonfirmasi struktur esai (Tim C).
- **Sapu pola pasangan** Tim D tidak exhaustif untuk pola non-formula ("its counterpart", "paired with") — sapu lanjutan dijadwalkan, bukan prasyarat putusan §9A 233.
- **Atribusi Urdu** adalah putusan pengguna (§4.2) — jangan disajikan sebagai TERVALIDASI edisi Inggris.
- **PTIQ tidak dicek ulang** ronde ini (ditunda atas keputusan pengguna 2026-12-08).

## §10. Yang dibutuhkan dari pengguna

1. **Setujui / tolak batch §9A 231–233** (atau sebagian, dengan pengecualian yang disebutkan).
2. **Putusan-dalam-putusan (§4):** 4.1 provenansi QS 9 (terima bukti konvergen → TERVALIDASI, atau tahan → DRAF); 4.2 atribusi Urdu QS 29 (terima → TERVALIDASI, atau tahan → DRAF); 4.3 varian A vs B untuk QS 29 (B direkomendasikan); 4.4 pembacaan pasangan 55–56 — (b) saksi badan-teks (direkomendasikan) vs (a) pemakaian longgar.
3. **Antrean Gelombang 12 (bukan bagian batch ini):** verifikasi visual halaman cetak tamhid Urdu QS 29 (BookReader); sapu exhaustif pola non-formula pasangan (mungkin menambah pasangan lain); muqaddamah Urdu QS 3 (browser live); verifikasi booklet Fatiha (browser live, hanya verifikasi); pengisian terjemahan segmen `taubahIslahi`/`ankabutIslahi` bila model disetujui (gelombang terjemahan terpisah, dengan verifikasi ke cetakan Kemenag 2019 / Saheeh).
4. **Tidak termasuk gelombang ini:** perbaikan tombol (sudah selesai, §9A 142 TERTUTUP); ILL+PTIQ (ditunda pengguna); sinkronisasi portal geometryqu (chat lain); kerja main chat QS 7.

## Lampiran — berkas yang ditulis Gelombang 11

- `hidden_files/validasi-otomatis-gelombang11-2026-12-08.md` — sintesis ini.
- `hidden_files/validasi-otomatis-gelombang11-tim-A-qs9-tawbah.md` — laporan Tim A.
- `hidden_files/validasi-otomatis-gelombang11-tim-B-urdu-qs12-qs29.md` — laporan Tim B.
- `hidden_files/validasi-otomatis-gelombang11-tim-C-qs1-qs3.md` — laporan Tim C.
- `hidden_files/validasi-otomatis-gelombang11-tim-D-pasangan-55-56.md` — laporan Tim D.
- `hidden_files/payload-gel11-taubahIslahi.txt` + `hidden_files/gen-payload-gel11-taubahIslahi.py` — payload + generator QS 9 (Tim A).
- `hidden_files/payload-gel11-ankabutIslahi.txt` + `hidden_files/gen-payload-gel11-ankabutIslahi.py` — payload + generator QS 29 (koordinator).
- `hidden_files/tadabbur-e-quran-vol-3-surah-tawbah-09.pdf` — arsip sumber QS 9 (110 hlm., md5 `85f1f79a…`).
- `hidden_files/tadabbur-e-quran-vol-5-english.pdf` — arsip Vol. 5 Inggris (580 hlm., md5 `4a27c681…`).

---
**Catatan koordinator:** Gelombang 11 menutup rute QS 9 (prioritas utama sejak Gelombang 10), membuka jalur Urdu (QS 29 — celah edisi Inggris yang selama ini tidak terlihat karena pemetaan volume yang salah), dan memperbaiki satu klaim metode dossier (grep "forms a pair" yang buta terhadap tiga pola). Yang paling perlu dijaga di gelombang berikut: (a) atribusi Urdu jangan dicampur dengan atribusi Inggris; (b) sapu pasangan non-formula harus dilakukan sebelum daftar 42 dianggap final; (c) Vol. 6 Inggris (QS 30–39) perlu dicek apakah QS 30 Analysis-nya memuat rujukan silang ke QS 29 yang menguatkan pasangan 29–30 dari sisi QS 30 saja.
