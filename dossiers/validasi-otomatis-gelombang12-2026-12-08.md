# Validasi Otomatis Gelombang 12 — QS 1 (Booklet) + QS 3 (Urdu) + Sapu Non-Formula + QS 29/30

**Tanggal:** 2026-12-08 (koordinator Gelombang 12; mandat pengguna 2026-12-01 22:03 PST + "Kerjakan semua secara otomatis berurutan" 2026-12-08 14:44 PST)
**Status:** PROPOSAL-ONLY — tidak ada edit prototipe, tidak ada perubahan status, tanpa push GitHub, tanpa email, tanpa Agent37.
**Laporan tim:** `hidden_files/validasi-otomatis-gelombang12-tim-A-qs1-fatiha.md` (Tim A, 181 baris), `hidden_files/validasi-otomatis-gelombang12-tim-B-urdu-qs3.md` (Tim B, 107 baris), `hidden_files/validasi-otomatis-gelombang12-tim-C-sapu-nonformula.md` (Tim C, 354 baris), `hidden_files/validasi-otomatis-gelombang12-tim-D-qs29-qs30.md` (Tim D, 126 baris).
**Baseline:** hero **204 model**, hijau **139** (50 `validated` + 89 `validatedAttr`), DRAF **63**, SEBAGIAN TERVALIDASI **2** (Nur 6/8, Mu'minun 5/8). §9A terakhir yang tercatat: **233** (Gelombang 11 selesai diterapkan + didorong 2026-12-08, commit 6e597530; amendemen dossier pair-list L1 42 didorong 2026-12-08, commit 66a49243).

## §0. Ringkasan eksekutif

- **1 usulan pasangan baru:** 109–110 (Tim C) — kata "pair" ternyata ADA di blok pembuka QS 110, sehingga klaim dossier §7/§9 ("Tidak ada kata 'pair'/'counterpart' di kedua sisi") terbukti salah secara faktual dan dasar penolakan 109–110 gugur. Mitra (Kāfirūn) diidentifikasi lewat konteks — satu-satunya surah Makki yang dibahas di pembuka itu. Diusulkan TERVALIDASI (atribusi) sebagai pasangan ke-43, dengan dua pembacaan (terima 6a / tahan 6b + fallback). L1 42 → **43** bila diterima; hero/hijau/DRAF **tidak berubah** (lapisan pasangan bukan model).
- **2 terblokir dengan bukti yang lebih kuat:** QS 1 (booklet Fatiha terbukti lending-only; bukti sekunder Scribd menguatkan ketiadaan pembagian bernomor, dengan caveat paginasi 87 vs 83) dan QS 3 (muqaddamah Urdu Vol. 2 kini TERBACA lewat OCR primer archive.org — rute baru — dan ternyata JUGA prosa tanpa nomor; terblokir kini dengan bukti positif, bukan sekadar gagal-baca).
- **1 hasil negatif + 1 penguat tematik:** sapu QS 30 tidak menemukan saksi pasangan kedua untuk 29–30 (Analysis QS 30 tidak menyebut al-'Ankabūt sama sekali), tetapi menemukan rujukan silang badan-teks 29:66 ∥ 30:34 sebagai penguat tematik; verifikasi visual tamhid Urdu QS 29 tetap TERBLOKIR (butuh BookReader live).
- **Sapu non-formula selesai:** pola "its counterpart", "paired with" (0×), "pair of sūrahs", "counterpart" 70×, "pair" 201×, "succeeding sūrah", "form(s) a pair", "dual counterpart", "pair a", "occurs as the pair of" — 9 volume. Hitungan "forms a pair" 18× direproduksi persis. Dua saksi badan-teks baru (10→11, 34→35) hanya menguatkan pasangan L1. Di luar 109–110, tidak ada kandidat baru dan nol pemakaian longgar.
- **Dampak angka bila ke-4 butir disetujui sesuai rekomendasi:** hero tetap **204**; hijau tetap **139**; DRAF tetap 63; SEBAGIAN tetap 2; L1 42 → **43** (hanya §9A 236 yang mengubah angka, dan itu pun hanya lapisan pasangan). RING_FOR_SURAH tidak berubah (76 kunci). Daftar terblokir tetap **20 surah**.

## §1. Pemetaan nomor §9A (234–237)

Nomor terakhir di standar: 233. Pemetaan disepakati koordinator:

| §9A | Butir | Isi |
|---|---|---|
| 234 | Tim A | QS 1 lewat booklet Fatiha — TERBLOKIR (primer belum dibaca langsung; bukti sekunder menguatkan ketiadaan pembagian bernomor) |
| 235 | Tim B | QS 3 lewat Urdu Vol. 2 — TERBLOKIR (tetap), kini dengan bukti positif dari naskah Urdu |
| 236 | Tim C | Pasangan Islahi baru 109–110 dari kata "pair" di pembuka QS 110 — DIUSULKAN TERVALIDASI (atribusi), L1 42 → 43; dua pembacaan (6a terima / 6b tahan) |
| 237 | Tim D | Verifikasi ulang tamhid Urdu QS 29 + sapu QS 30 — tidak ada saksi pasangan kedua; penguat tematik 29:66 ∥ 30:34; verifikasi visual TERBLOKIR |

## §2. Tabel master — usulan Gelombang 12

| Butir | Objek | Label diusulkan | Dampak bila disetujui |
|---|---|---|---|
| §9A 234 | QS 1 (booklet Fatiha) | TERBLOKIR | Tidak ada model; tidak ada perubahan angka |
| §9A 235 | QS 3 (Urdu Vol. 2) | TERBLOKIR (tetap, bukti positif) | Tidak ada model; tidak ada perubahan angka |
| §9A 236 | Pasangan 109–110 | DIUSULKAN TERVALIDASI (atribusi) | L1 42 → 43; QS 109/110 LINK → P; hero/angka model tidak berubah |
| §9A 237 | QS 29/30 (verifikasi + penguat tematik) | Catatan + TERBLOKIR (visual) | Tidak ada perubahan status; penguat tematik dicatat di dossier |

Tidak ada model baru yang diusulkan gelombang ini (0 model). Tidak ada payload yang dibangun.

## §3. Per butir — temuan, bukti, rekomendasi

### §9A 234 — QS 1 al-Fatihah lewat booklet Fatiha — TERBLOKIR (Tim A)

Bukti akses (primer, dibaca langsung 2026-12-08 via API metadata archive.org, diverifikasi ulang koordinator, §7): item `isbn_9780954585907` adalah **lending-only** — `"access-restricted-item":"true"`, koleksi `internetarchivebooks`/`inlibrary`/`printdisabled`, dan seluruh turunan teks `"private":"true"` (`djvu.txt` 132.918 byte md5 `42da35f47b354fb58b13235d3f5acffc`, PDF, EPUB, hOCR, JP2). Halaman item hanya mengembalikan spanduk donasi (10 baris); pengambilan langsung `djvu.txt` gagal di hulu (1 percobaan, tidak diulang). **Tidak satu baris pun teks booklet dibaca langsung.** Identitas bibliografis terkonfirmasi: Islahi, adaptasi Kayani, Al-Kitab Publications 2003, ISBN 9780954585907, 94 citra pindaian, catatan `"cut off text"`.

Bukti sekunder (dibaca penuh, provenansi tak terverifikasi): salinan teks Scribd `Tadabbur 001 Surah Al Fatiha` (1.298 baris) — `Analysis` **0×**, `Contents` 0×, `Word study` 0×, tidak ada segmen bernomor/rentang ayat sebagai pembagian surah. Judul bagian harfiah yang terkonfirmasi: `TAFSIR SURAH AL-FATIHAH` + `THEME` (OCR garbled, hlm. 69), `RATIONALE OF THE SURAH`, `THE NEED FOR PROPHETHOOD`, `A SUPPLICATION`, `AN INTRODUCTION TO THE QUR'AN`, `RELATIONSHIP WITH SUBSEQUENT SURAHS` (penutup); isi `Word study and explanation` hadir sebagai komentar kata-per-kata ayat 1–7 (hlm. 69–77); `Style` hanya 1× sebagai kata biasa, bukan judul.

**Penilaian:** temuan Gelombang 11 (Tim C) — QS 1 hanya 8 judul esai tanpa pembagian bernomor — **teruji dan menguat** pada teks Kayani yang tersalin; ketiadaan pembagian bernomor adalah ciri buku itu sendiri, bukan cacat salinan. **Caveat terbesar (Tim A):** salinan Scribd menampilkan nomor halaman cetak sampai **87**, tidak cocok dengan booklet 83 hlm. — salinan itu kemungkinan bagian QS 1 Vol. 1 IBT, bukan booklet al-Kitāb 2003, sehingga **tidak membuktikan isi booklet**. Salinan itu juga tanpa halaman depan (hlm. cetak pertama yang terlihat: 62). **Label: TERBLOKIR** — model `fatihahIslahi` **TIDAK dibuat**. **Tindak lanjut (bukan prasyarat label lain):** pembacaan visual BookReader via live browser + login archive.org (pinjam 1 jam) — cek halaman judul, daftar isi, hlm. depan 1–~56, judul `Style`/`Word study`, halaman terakhir; bila mengonfirmasi ketiadaan `Analysis`, butir ini menjadi catatan penutup tanpa model. **Rekomendasi: catat TERBLOKIR.**

### §9A 235 — QS 3 Ali 'Imran lewat Urdu Vol. 2 — TERBLOKIR (tetap), kini dengan bukti positif (Tim B)

Bukti: Islahi, *Tadabbur-e-Quran*, edisi Urdu Vol. 2 (Faran Foundation, cetakan Desember 2009, 633 hlm.) — tamhid QS 3 (baris OCR 55–264), dibaca 2026-12-08 dari OCR primer archive.org item `tadabbur-e-quran`, berkas `tadabbur-e-quran-vol-2_djvu.txt` (1.475.613 byte, md5 `6606b1721aee4fcfa38b69ab6ac1522f` — **terverifikasi ulang koordinator**, §7; PDF sumber 148.284.956 byte, md5 `0404c49c62012c0ac67937234fc4e4ee`, jp2 filecount 633). Rute ini tidak ada dalam brief, tetapi memakai metode yang sama persis dengan preseden §9A 232 (QS 29 dari OCR Vol. 6 item yang sama) — rute baru yang kini terbuka untuk kerja Urdu berikutnya.

Tamhid QS 3: sub-bagian (الف) tentang `عمود` (baris 55), sub-bagian (ب) (baris 208, hanya penanda "ب۔" yang jelas, sisa judul garbled), prosa penutup baris 241–258, lalu teks Arab 3:1–4 + terjemahan Urdu (baris 265–292), lalu tafsir Bagian 1 (baris ±293). **Tidak ada satu pun rentang ayat bernomor di seluruh tamhid:** nol `حصہ`/`حصے`, nol `آیت`/`آیات`, nol pola `X تا Y`, tidak ada deret butir bernomor `(n–m)`. **Kontrol positif:** dalam OCR Vol. 6 yang sama rusaknya, bagian (ب) QS 29 terbaca jelas + 8 rentang varian B §9A 232 — jadi ketiadaan deret semacam itu pada QS 3 adalah bukti, bukan artefak OCR. (Hitungan `تجزی` = 0 tidak dipakai sebagai bukti: di Vol. 6 pun 0 padahal bagiannya ada — Tesseract merusak kata itu secara sistematis.) **Konvergensi Inggris:** "Analysis of Meanings" Vol. 2 Inggris (PDF hlm. 7–8, dibaca penuh Gelombang 10 §2) adalah prosa "two large sections" tanpa satu pun nomor ayat.

**Penilaian:** pertanyaan terjawab — muqaddamah Urdu QS 3 JUGA prosa tanpa nomor. **QS 3 tetap TERBLOKIR — kini dengan bukti positif:** naskah Urdu sumbernya sendiri tidak memuat pembagian bernomor; kedua penerjemah Inggris (Saleem dan Kayani) tidak menghilangkan apa pun. Tidak ada model `aliImranIslahi`; tidak ada rentang yang disalin; tidak ada verifikasi ubin yang dapat dilakukan (QS 3 = 200 ayat menurut Tanzil lokal — konteks saja). **Caveat:** OCR nastaliq rusak berat — judul (ب) dan prosa penutup tidak dapat diterjemahkan kata demi kata dan dikutip sebagai garbled apa adanya; kemungkinan teoretis satu untai angka tersembunyi dalam baris yang sangat rusak tidak dapat disingkirkan mutlak, tetapi tidak ada satu pun penanda rentang yang lolos di seluruh tamhid. Verifikasi visual halaman cetak tamhid (live browser / BookReader) disarankan sebagai penguat, bukan prasyarat. Rute yang tetap gagal-baca ronde ini: Rekhta Vol. 002 (paywall — *"You have exhausted 5 free content pages per year"*); pembaca amin-ahsan-islahi.org Vol. 2 (*"Loading the scan…"*); ghamidi.tv Vol. 2 (URL belum ditemukan setelah 2 pencarian bertarget). **Rekomendasi: catat TERBLOKIR (tetap, bukti positif).**

### §9A 236 — Pasangan Islahi baru 109–110 dari kata "pair" di pembuka QS 110 — DIUSULKAN TERVALIDASI (atribusi), L1 42 → 43 (Tim C)

Bukti: Islahi, *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Vol. 9 — pembuka Sūrah al-Naṣr (PDF hlm. 462 = hlm. cetak 1), dibaca penuh 2026-12-08 dari PDF lokal (md5 `dc94c332da8d014c504c12f290c05e12` — terverifikasi ulang koordinator, §7):

> *"It is because of this relationship between migration and victory through divine help that this sūrah, unanimously regarded as Madīnan, was deemed appropriate to pair a Makkan Sūrah."*

(Konteks — diverifikasi ulang koordinator dari hlm. 462: pembuka membuka dengan *"It is explained in the exegesis of Sūrah Kāfirūn, the previous sūrah…"* dan seluruh argumennya adalah Kāfirūn→Naṣr — deklarasi hijrah/berlepas diri dan proklamasi perang → kabar pertolongan dan kemenangan, penaklukan Makkah — pola premis→pemenuhan; engsel Kel. VII: Kāfirūn surah Makki terakhir, Naṣr surah Madani pertama.)

**Koreksi dossier:** klaim §7/§9 (*"Tidak ada kata 'pair'/'counterpart' di kedua sisi"*, *"Tidak ada kata pair di kedua sisi"*) **terbukti salah** — kata "pair" ada di blok pembuka QS 110, lokasi kanonik pernyataan pasangan menurut metode §3.2. Dasar penolakan 109–110 sebagai pasangan eksplisit gugur. (Koordinator memverifikasi keberadaan klaim itu di dossier: §1, §7 baris 109–110, §7.4 Neraca, §8, §9 — lihat §7.)

**Identifikasi mitra (inferensi konteks, dinyatakan jujur):** mitra tidak disebut namanya dalam kalimat itu; Kāfirūn (QS 109) adalah satu-satunya surah Makki yang dibahas di pembuka itu (satu-satunya surah lain yang disebut adalah Fatḥ, QS 48, Madani) dan satu-satunya yang disambung benang *"this relationship"* (hijrah→kemenangan). Alternatif Lahab (QS 111) disingkirkan: tidak dibahas di pembuka Naṣr, dan pembuka Lahab sendiri membingkai relasinya sebagai *"appended"*, bukan *"paired"*. **Cek sisi QS 109 (koordinator):** pembuka QS 109 tidak menyebut QS 110 sebagai pasangan (hanya false positive "despair") — ketidakbalasan ini tidak melemahkan menurut §3.3 butir 2 (preseden: QS 42 NONE + QS 43 PAIR → 42–43 terkonfirmasi). **Preseden metode:** QS 43 diterima sebagai pasangan tanpa menamai mitra (*"forms a pair with the previous one"*, Vol. 7, hlm. 169). **Pembanding sekunder:** Mir mencantumkan 109–110 sebagai pasangan eksplisit (Urdu 8:615 — **terverifikasi koordinator** di tokoh-farahi-islahi.md §B4, baris 157 dan 170).

**Sapu non-formula ronde ini (pola "its counterpart", "paired with", "pair of sūrahs", "counterpart" 70×, "pair" 201×, "succeeding sūrah", "form(s) a pair", "dual counterpart", "pair a", "occurs as the pair of" — 9 volume):** "paired with" **0×**; "forms a pair" 18× **direproduksi persis oleh koordinator** (14 bukaan + 3 badan + 1 teologis — per volume 0,0,0,3,1,2,1,2,9); saksi badan-teks rujukan-ke-depan kini **16** (baru: QS 10→11, Vol. 4, PDF hlm. 55 = cetak 51, badan 10:74 — kalimat terpotong di lapis teks setelah "of", penguat, **terverifikasi koordinator**; QS 34→35, Vol. 6, PDF hlm. 228 = cetak 11, badan 34:8–9, varian formula baru *"occurs as the pair of this sūrah"*, penguat, **terverifikasi koordinator**); tidak ada kandidat baru lain dan nol pemakaian longgar.

**Dua pembacaan (disajikan adil di laporan Tim C):** (a) **terima (6a)** — huruf §3.2 terpenuhi (kata "pair" di blok pembuka), dasar penolakan lama gugur, identifikasi mitra tertutup oleh konteks, preseden QS 43, konvergensi Mir; (b) **tahan (6b)** — mitra tidak dinamai (ambang penamaan eksplisit dipertahankan), fungsi kalimat adalah penjelasan susunan, kehati-hatian terhadap naskah Urdu. **Tim C merekomendasikan (6a)** dengan tiga alasan penentu: (1) huruf metode terpenuhi dan dasar penolakan lama gugur; (2) identifikasi mitra tertutup, bukan terbuka; (3) konvergensi independen (primer Inggris + sekunder Mir). **Caveat:** mitra diidentifikasi lewat konteks, bukan penamaan eksplisit — perluasan ambang pertama dalam hal identifikasi mitra; tidak ada kata "counterpart" dan tidak ada klausa singkat→rinci; QS 109 tidak membalas; korespondensi istilah Urdu dengan "pair" tetap DRAF (§9A 34 catatan a); pemeriksaan naskah Urdu 8:615 disarankan sebagai penguat, bukan prasyarat.

**Perubahan bila (6a) disetujui:** L1 42 → **43 pasangan**; QS 109 LINK → **P** (dengan QS 110); QS 110 LINK → **P** (dengan QS 109); QS 111 tetap LINK. **Neraca vs Mir:** primer = Mir + {56–57} + {55–56} + {109–110} = **43 pasangan — dua lebih banyak dari Mir**. **Tidak berubah:** hero 204, hijau 139, DRAF 63, SEBAGIAN 2 (lapisan pasangan bukan model). **Bila pengguna memilih (6b):** kalimat pembuka QS 110 dicatat sebagai indikasi-pair **DRAF**, L1 tetap 42 — tetapi klaim lama "tidak ada kata pair" **tetap dicabut** sebagai salah faktual (koreksi dossier wajib dalam kedua kasus), dan inkonsistensi dengan preseden QS 43 dicatat eksplisit. **Rekomendasi: TERIMA pembacaan (6a).**

### §9A 237 — Verifikasi ulang tamhid Urdu QS 29 + sapu QS 30: tidak ada saksi pasangan kedua; penguat tematik 29:66 ∥ 30:34; verifikasi visual TERBLOKIR (Tim D)

**(a) Verifikasi ulang OCR tamhid Urdu QS 29 — MENGONFIRMASI §9A 232 persis.** Teks OCR primer (`tadabbur-e-quran-vol-6_djvu.txt`, baris 201–316) dibaca ulang: judul bagian (ب) "مطالب کا تجزیہ" terkonfirmasi; **2 dari 8 rentang terbaca legibel di OCR primer (14–40 di baris 270, 53–55 di baris 298)**; 6 rentang lainnya hanya terbukti dari reproduksi blogspot (sekunder) karena digit OCR garbled. Tidak ada perubahan pada `ankabutIslahi` (tetap TERVALIDASI atribusi, §9A 232).

**(b) Sapu QS 30 — TIDAK ADA saksi pasangan kedua.** PDF lokal Vol. 6 Inggris (md5 `200b3ca986bef58cd60619e68da93b20` — terverifikasi ulang koordinator, §7; 536 hlm.; QS 30 = PDF hlm. 1–41): hanya **2 penyebutan al-'Ankabūt** di seluruh QS 30 (terverifikasi koordinator: `grep -i ankab` = 2 baris dalam rentang QS 30) — (i) kalimat blok pembuka yang sudah tercatat (PDF hlm. 1 = cetak hlm. 1: *"This sūrah is the counterpart of the previous sūrah: al-'Ankabūt"*); (ii) satu rujukan silang badan-teks **baru**, Section III (30–39), tafsir 30:33–34, PDF hlm. 26 = cetak hlm. 26: *"What is discussed in the words [fa-tamatta'ū fa-sawfa ta'lamūn] has already been brought up earlier in verse 66 of Sūrah al-'Ankabūt: they receive favours from God but thank others…"* (29:66 ∥ 30:34). **Analysis of the Discourse QS 30 tidak menyebut al-'Ankabūt sama sekali; pola "forms a pair" 0× di QS 30** (keduanya terverifikasi koordinator). **Penilaian:** rujukan (ii) adalah korespondensi tema tingkat-ayat (motif nikmat–ingkar yang sama), bukan pernyataan pasangan (tanpa formula pair/counterpart tingkat-surah, tanpa pola singkat→rinci) — layak dicatat di dossier pasangan sebagai **penguat tematik**, bukan saksi kedua. Pasangan 29–30 tetap **satu-sisi** (dari sisi QS 30 saja); **L1 tetap 42 pasangan; tidak ada perubahan hero/model.** (Catatan kejujuran: lafaz Arab 30:34 dalam lapis teks PDF terbaca sebagai aksara Arab yang terpecah oleh `pdftotext` — transliterasi Latin dalam kurung siku pada kutipan di atas adalah transliterasi Tim D atas lafaz itu, bukan kutipan Tanzil; kalimat Inggrisnya sendiri terverifikasi verbatim di lapis teks.)

**Verifikasi visual halaman cetak tamhid Urdu Vol. 6 (BookReader, item `tadabbur-e-quran`) — TERBLOKIR:** butuh live browser (+ kemungkinan login); langkahnya: lacak lembar pembuka Vol. 6 via "Search inside" frasa "مطالب کا تجزیہ" atau fihrist "سورۃ العنکبوت ۲۹", lalu baca kedelapan angka rentang bagian (ب) dari citra cetak (termasuk konfirmasi cetakan 1–7 / 7–13 sebagai dasar varian B). Nomor leaf tidak dapat ditetapkan dari fetch teks saja. **Rekomendasi: catat hasil negatif + penguat tematik + TERBLOKIR visual.**

## §4. Putusan-dalam-putusan (bagian dari persetujuan batch)

Satu butir. Menyetujui batch berarti menyetujui butir-butir sesuai rekomendasi; menolak satu menggugurkan/mendemosi butirnya (lihat §8 untuk varian angka).

### 4.1 §9A 236 (pasangan 109–110) — pembacaan (6a) vs (6b)
Persetujuan butir ini berarti menerima pembacaan terima (6a): L1 42 → 43, QS 109/110 LINK → P. **Bila pengguna memilih pembacaan tahan (6b):** kalimat pembuka QS 110 dicatat sebagai indikasi-pair **DRAF** (alasan: mitra tidak dinamai; fungsi kalimat adalah penjelasan susunan; ambang penamaan eksplisit dipertahankan), L1 tetap 42 — **tetapi** klaim dossier §7/§9 "tidak ada kata pair" tetap dicabut sebagai salah faktual, dan inkonsistensi dengan preseden QS 43 dicatat eksplisit sebagai keterbatasan yang diterima.

Butir §9A 234, 235, 237 tidak memiliki putusan-dalam-putusan — ketiganya adalah pencatatan (TERBLOKIR / hasil negatif) tanpa varian angka.

## §5. Tetap terblokir

### 5.1 QS 1 al-Fatihah — TERBLOKIR (Tim A, §9A 234)
Primer (booklet) belum dibaca langsung; bukti sekunder menguatkan ketiadaan pembagian bernomor (dengan caveat paginasi). Rute BookReader live tersisa (§3).

### 5.2 QS 3 Ali 'Imran — TERBLOKIR, kini dengan bukti positif (Tim B, §9A 235)
Naskah Urdu sumbernya sendiri tidak memuat pembagian bernomor. Verifikasi visual halaman cetak tamhid tersisa sebagai penguat opsional, bukan prasyarat.

### 5.3 QS 12 Yusuf — TERBLOKIR di kedua edisi (tidak dikerjakan ronde ini)
Keadaan Gelombang 11 Tim B tidak berubah: tamhid Urdu prosa; Analysis Inggris prosa. Qureshi 2017 tetap model utama QS 12.

### 5.4 Verifikasi visual tamhid Urdu QS 29 — TERBLOKIR (Tim D, §9A 237)
Butuh live browser BookReader; langkah dirinci di laporan Tim D §(a).4.

### 5.5 Daftar terblokir keseluruhan — tetap 20 surah
Tidak ada surah yang keluar dari daftar ronde ini (tidak ada model baru) dan tidak ada yang masuk. QS 1, QS 3, QS 12 tetap terblokir (§5.1–5.3).

## §6. Catatan lain

- **Rute baru yang terbuka (Tim B):** OCR primer Urdu kini dapat dibaca langsung dari archive.org item `tadabbur-e-quran` (`tadabbur-e-quran-vol-N_djvu.txt`) — metode yang sama dengan preseden §9A 232 (Vol. 6) kini berhasil untuk Vol. 2. Rute yang sama tersedia untuk jilid Urdu lain bila dibutuhkan gelombang berikut (mis. pemeriksaan silang naskah Urdu 8:615 untuk pasangan 109–110 — disarankan sebagai penguat §9A 236, bukan prasyarat).
- **Koreksi metode dossier (Tim C):** klaim §7/§9 tentang 109–110 ("tidak ada kata pair") terbukti salah — koreksi ini wajib dicatat di amendemen dossier berikutnya **terlepas dari putusan 6a/6b** atas §9A 236. Dua saksi badan-teks baru (10→11, 34→35) juga masuk amendemen dossier §3.3 butir 3 (tabel saksi 14 → 16).
- **Sapu pasangan kini mencakup pola non-formula (P1–P17).** Terhadap pola-pola itu, daftar yang final adalah **43 pasangan** (42 + 109–110) — dengan catatan finalitas tidak mencakup pola bahasa yang belum disapu ("goes with", "matches", "corresponds to", dan sejenisnya) dan tidak mencakup naskah Urdu.
- **QS 30:** Analysis QS 30 (5 butir: 1–7, 8–18, 19–29, 30–45, 46–60) tidak menyebut QS 29 sama sekali — pertanyaan tugas "(b) Baca Analysis QS 30" terjawab negatif untuk Analysis itu sendiri; satu-satunya temuan tambahan berasal dari badan tafsir.
- **PTIQ tidak dicek ulang ronde ini** — pengguna memutuskan 2026-12-08 menunda semua kerja ILL+PTIQ ke lain waktu; bukan bagian gelombang ini.
- **Rute yang tidak digunakan (disiplin gratis-legal):** Scribd paywall (hanya cuplikan/teks yang terbaca dipakai Tim A sebagai sekunder); Kayani Vol. 2 komersial (tidak dibeli); Rekhta di luar batas gratis (kuota 5 hlm./tahun habis — pesan paywall eksplisit tercatat Tim B); tautan agregator spam (tidak dibuka).
- **Sisa Gelombang 11: NIHIL** — ketiga butir disetujui penuh dan diterapkan penuh 2026-12-08 (commit 6e597530 + amendemen dossier commit 66a49243). Tidak ada sisa yang dicari atau ditemukan ronde ini.

## §7. Verifikasi independen koordinator (2026-12-08)

1. **Nomor §9A:** §9A 234/235/236/237 muncul **0×** di `standar-korpus.md` (terakhir 233) — pemetaan §1 tidak bertabrakan.
2. **Kutipan kunci 109–110 (Tim C):** `pdftotext -layout -f 462 -l 462` Vol. 9 lokal → `"pair a Makkan"` **1×** (baris 31: *"deemed appropriate to pair a Makkan Sūrah. There are two opinions…"*); kepala halaman dibaca — pembuka membuka dengan *"It is explained in the exegesis of Sūrah Kāfirūn, the previous sūrah…"* dan menyebut Fatḥ (QS 48) — konteks identifikasi mitra terkonfirmasi. md5 Vol. 9 `dc94c332da8d014c504c12f290c05e12` terverifikasi.
3. **Reproduksi "forms a pair" 18× (Tim C):** dihitung ulang dari `/tmp/gel12-timC/vol*.txt` — per volume 0,0,0,3,1,2,1,2,9 = **18, COCOK PERSIS**.
4. **"paired with" 0×, "its counterpart" 17× (Tim C):** dihitung ulang — **COCOK**. "counterpart" total: hitungan awal koordinator 71 adalah **kesalahan koordinator sendiri** (glob `vol*.txt` ikut menghitung berkas ekstraksi halaman-tunggal `vol4_p55-56.txt`); hitungan ulang per volume 1,0,3,5,10,7,7,11,26 = **70, COCOK dengan Tim C**.
5. **Dua saksi badan-teks baru (Tim C):** QS 34→35 (`grep -c "pair of this s"` pada `vol6_p228.txt` = 1) ✓; QS 10→11 (`grep -c "counterpart of"` pada `vol4_p55-56.txt` = 1) ✓.
6. **Klaim dossier §7/§9 tentang 109–110:** diverifikasi keberadaannya di `ekstraksi-islahi-pair-list.md` — §1 ("1 tidak terkonfirmasi…: 109–110"), §7 baris 109–110 (*"Tidak ada kata 'pair'/'counterpart' di kedua sisi"*), §7.4 Neraca, §8 (*"Tidak ada kata pair di kedua sisi"*), §9 (draf butir 2) — semuanya menjadi sasaran koreksi §9A 236.
7. **Sisi QS 109 (koordinator):** pembuka QS 109 (Vol. 9, PDF hlm. ~457–461) diperiksa — **tidak ada** "pair"/"counterpart" (hanya false positive "despair") — mengonfirmasi pasangan 109–110, bila diterima, adalah satu-sisi dari QS 110, sesuai §3.3 butir 2.
8. **Konvergensi Mir (Tim C):** diverifikasi di `tokoh-farahi-islahi.md` §B4 — baris 157 (daftar eksplisit memuat 109–110) dan baris 170 (rujukan Urdu **8:615**) ✓.
9. **Rute Urdu Vol. 2 (Tim B):** md5 berkas `/tmp/tadabbur-vol2-djvu.txt` = `6606b1721aee4fcfa38b69ab6ac1522f`, ukuran 1.475.613 byte — **COCOK persis** dengan klaim Tim B.
10. **Sapu QS 30 (Tim D):** md5 Vol. 6 `200b3ca986bef58cd60619e68da93b20` terverifikasi; `grep -i ankab` dalam rentang QS 30 = **2 baris** (baris 4 pembuka + baris 2.699 "verse 66 of Sūrah al-'Ankabūt") ✓; "counterpart" = 2 ✓; "forms a pair" = 0 ✓; kalimat rujukan 29:66 terverifikasi verbatim di lapis teks (baris 2690–2705), dengan lafaz Arab 30:34 yang terpecah oleh `pdftotext` — transliterasi Latin dalam kurung siku adalah transliterasi Tim D, sudah dinyatakan jujur oleh Tim D.
11. **Metadata booklet (Tim A):** dibaca ulang koordinator via API metadata archive.org — `"access-restricted-item":"true"`, koleksi `inlibrary`/`printdisabled`, `djvu.txt` `"private":"true"` (md5 `42da35f47b354fb58b13235d3f5acffc`, 132.918 byte), 94 citra, `"cut off text"` — **COCOK dengan Tim A**.
12. **Yang TIDAK diverifikasi independen oleh koordinator** (mengandalkan tim + bukti terlampir): pembacaan penuh salinan Scribd QS 1 (Tim A + pencarian `Analysis` 0×); pembacaan penuh tamhid Urdu QS 3 baris 55–264 (Tim B + kontrol QS 29 + sapu grep); audit lengkap 70 baris "counterpart" satu per satu (Tim C + verifikasi hitungan total dan dua saksi baru); pembacaan penuh reproduksi blogspot QS 29 (Tim D + verifikasi ulang OCR primer 2/8 legibel tidak dihitung ulang baris per baris oleh koordinator).

## §8. Dampak angka per skenario (baseline hero 204, hijau 139, DRAF 63, SEBAGIAN 2; L1 42 pasangan)

| Skenario | Hero | Hijau | DRAF | SEBAGIAN | L1 |
|---|---|---|---|---|---|
| Semua 4 butir disetujui sesuai rekomendasi (234 TERBLOKIR, 235 TERBLOKIR, 236 terima 6a, 237 catatan) | **204** | **139** | 63 | 2 | **43** |
| 236 ditolak / pembacaan (6b) dipilih | 204 | 139 | 63 | 2 | **42** |
| Hanya 236 (6a) | 204 | 139 | 63 | 2 | **43** |
| Tidak ada butir disetujui | 204 | 139 | 63 | 2 | 42 |

RING_FOR_SURAH tidak berubah dalam semua skenario (76 kunci). Tidak ada model yang ditambah/dihapus/diubah status dalam skenario apa pun gelombang ini. Daftar terblokir tetap 20 surah dalam semua skenario.

## §9. Batasan (catatan jujur)

- **Proposal-only.** Tidak ada edit prototipe, tidak ada perubahan status, tidak ada push GitHub, tidak ada email, tidak ada Agent37, tidak ada ILL, tidak ada portal geometryqu, tidak ada sentuhan kerja main chat.
- **QS 1:** booklet itu sendiri belum dibaca satu baris pun; kesimpulan isi bersandar pada salinan Scribd sekunder yang paginasinya (sampai 87) tidak cocok dengan booklet 83 hlm. — salinan itu kemungkinan bagian QS 1 Vol. 1 IBT, bukan booklet al-Kitāb 2003.
- **QS 3:** OCR nastaliq rusak berat — judul (ب) dan prosa penutup tamhid dikutip sebagai garbled apa adanya; bukti "tidak ada rentang" bersifat struktural + sapu grep + kontrol QS 29, diperkuat konvergensi Inggris; verifikasi visual tetap disarankan sebagai penguat.
- **Pasangan 109–110:** mitra diidentifikasi lewat konteks, bukan penamaan eksplisit — perluasan ambang pertama dalam hal identifikasi mitra (bukan lokasi saksi, seperti 55–56); tidak ada kata "counterpart" dan tidak ada klausa singkat→rinci; QS 109 tidak membalas; korespondensi Urdu tetap DRAF; pemeriksaan naskah Urdu 8:615 disarankan sebagai penguat, bukan prasyarat.
- **Sapu non-formula:** finalitas hanya berlaku untuk pola yang disapu (P1–P17); rumusan lain yang belum disapu masih dapat menyembunyikan saksi; Vol. 1 lemah (295 baris); QS 29 absen dari set 9 volume.
- **QS 29/30:** rujukan 29:66 ∥ 30:34 adalah penguat tematik, bukan saksi pasangan — pasangan 29–30 tetap satu-sisi; verifikasi visual tamhid Urdu tetap TERBLOKIR.
- **Atribusi Urdu** adalah putusan pengguna (§9A 232) — jangan dicampur dengan atribusi Inggris; semua putusan gelombang ini adalah atribusi edisi Inggris (Saleem; Kayani untuk Vol. 1), kecuali §9A 235 yang mencatat ketiadaan pembagian dalam naskah Urdu itu sendiri.
- **PTIQ tidak dicek ulang** ronde ini (ditunda atas keputusan pengguna 2026-12-08).

## §10. Yang dibutuhkan dari pengguna

1. **Setujui / tolak batch §9A 234–237** (atau sebagian, dengan pengecualian yang disebutkan).
2. **Putusan-dalam-putusan (§4.1):** §9A 236 — pembacaan terima (6a, direkomendasikan: 109–110 pasangan ke-43) vs pembacaan tahan (6b: indikasi-pair DRAF, L1 tetap 42). **Catatan:** dalam kedua kasus, klaim dossier §7/§9 "tidak ada kata pair" wajib dicabut sebagai salah faktual pada amendemen dossier berikutnya.
3. **Antrean Gelombang 13 (bukan bagian batch ini):** pengisian terjemahan segmen `taubahIslahi`/`ankabutIslahi` (gelombang terjemahan terpisah, verifikasi ke cetakan Kemenag 2019 / Saheeh); pemeriksaan naskah Urdu 8:615 sebagai penguat §9A 236; verifikasi visual BookReader tamhid Urdu QS 29 (butuh live browser); verifikasi visual BookReader booklet Fatiha (butuh live browser + login archive.org); sapu lanjutan pola bahasa lain yang belum disapu ("goes with", "matches", "corresponds to", dan sejenisnya).
4. **Tidak termasuk gelombang ini:** perbaikan tombol (sudah selesai, §9A 142 TERTUTUP); ILL+PTIQ (ditunda pengguna); sinkronisasi portal geometryqu (chat lain); kerja main chat QS 7/8.

## Lampiran — berkas yang ditulis Gelombang 12

- `hidden_files/validasi-otomatis-gelombang12-2026-12-08.md` — sintesis ini.
- `hidden_files/validasi-otomatis-gelombang12-tim-A-qs1-fatiha.md` — laporan Tim A (181 baris).
- `hidden_files/validasi-otomatis-gelombang12-tim-B-urdu-qs3.md` — laporan Tim B (107 baris).
- `hidden_files/validasi-otomatis-gelombang12-tim-C-sapu-nonformula.md` — laporan Tim C (354 baris).
- `hidden_files/validasi-otomatis-gelombang12-tim-D-qs29-qs30.md` — laporan Tim D (126 baris).

---
**Catatan koordinator:** Gelombang 12 menutup dua rute yang sudah lama terbuka (booklet Fatiha dan muqaddamah Urdu QS 3) dengan jawaban yang jujur — keduanya terblokir, tetapi kini dengan alasan yang lebih kuat dan lebih spesifik daripada "tidak ditemukan". Temuan terbesarnya datang dari sapu yang justru dimaksudkan untuk menutup daftar pasangan: kata "pair" di pembuka QS 110 membatalkan satu-satunya penolakan eksplisit dalam daftar Mir-vs-primer, dan memaksa satu putusan ambang yang baru (identifikasi mitra lewat konteks). Yang paling perlu dijaga di gelombang berikut: (a) koreksi dossier §7/§9 tentang 109–110 wajib dilakukan dalam kedua skenario putusan 6a/6b — jangan sampai klaim yang sudah terbukti salah tertinggal di dossier; (b) atribusi Urdu jangan dicampur dengan atribusi Inggris; (c) rute OCR Urdu archive.org kini terbuka untuk jilid lain — simpan md5-nya (Vol. 2 `6606b172…`) sebagai preseden yang sama kuatnya dengan Vol. 6.
