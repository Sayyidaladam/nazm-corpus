# Validasi Sisa Semua — Prototipe Geometri Al-Qur'an (9 Model)

**Tanggal:** 30 November 2026
**Koordinator:** tim Muse — 4 tim paralel, bahasa Indonesia
**Prototipe:** Prototipe Geometri Al-Qur'an (slug `prototipe-geometri-al-qur-an`) — 9 model: Al-Fatihah, Ayat Kursi, Al-Baqarah 9-bagian, Yusuf, Al-Mulk, Al-Kahf, An-Nur, Al-Mu'minun, Al-Qasas
**Aturan:** tidak ada nomor halaman yang dikarang; status TERVALIDASI atau DRAF per butir dengan bukti sumber spesifik; dibedakan apa yang dibaca langsung vs hanya cuplikan. Tidak ada tugas ke OpenClaw (pemakaian AI 100% minggu ini, reset 1 Desember).

**Berkas tim yang digabung:**
- `validasi-sisa-fatihah-kursi.md` — Fatihah + Ayat Kursi
- `validasi-sisa-kahf-nur.md` — Al-Kahf + An-Nur (210 baris)
- `validasi-sisa-mulk-yusuf.md` — Al-Mulk + Yusuf
- `validasi-sisa-muminun-qasas.md` — Al-Mu'minun + Al-Qasas (344 baris, termasuk tabel 130 ayat antar-jangkar)

**Dossier pendahulu yang dipakai:** `dossier-geometri-yusuf-mulk.md`, `perbaikan-geometri-d01-d14.md`, `dossier-geometri-kahf-nur.md`, `dossier-geometri-fatihah-kursi-baqarah.md`, `penutup-geometri-sisa.md`, `dossier-geometri-muminun-qasas.md`.

---

## Ringkasan eksekutif

| Area | Tertutup sesi ini | Tetap terbuka |
|---|---|---|
| Fatihah | F-03 (basmalah menurut Farrin TERVALIDASI); F-02 sebagian (pendahuluan Tanasuq: antar-surah saja) | F-01 teks buku Farrin 2014; sisa F-02 (entri batang tubuh Tanasuq, teks langsung al-Itqan) |
| Ayat Kursi | Segmen a terjawab (Farrin vs Azaiez berbeda); koreksi sitasi Azaiez © 2013 bukan 2015 | K-01 halaman buku Farrin; Divine Speech (tidak boleh dicantumkan) |
| Al-Kahf | Poros diputuskan 45–59; pasangan klasik 60–82↔83–98 TERVALIDASI; pasangan C↔C′ dihapus; ayat jangkar 14/14 TERVALIDASI; 7 segmen AyahGuide sebagai rujukan kerja | K-01 isi Appendix B Farrin; K-02 Heavenly Order Part 2; batas awal blok D (45 vs 47 vs 50) |
| An-Nur | N-01–N-05 tertutup (Tanasuq/al-Itqan dibaca langsung; poros 35–40; kaitan 1↔64 kutipan lengkap; pasangan izin; perbedaan batas); ayat jangkar 16/16 TERVALIDASI; model DIGANTI linear + ring mikro 24:35 | Sisa nau' 62 al-Itqan sesudah L12275 (opsional) |
| Al-Mulk | D-06 sebagian (saksi eksternal Heavenly Order/Bayyinah); D-07 TERVALIDASI tematik dengan KOREKSI kutipan | Rentang numerik persis 6 bagian (hanya di gambar diagram); Farrin untuk Al-Mulk nihil |
| Yusuf | 12:3, 12:4, 12:18, 12:19 DIPUTUSKAN TERVALIDASI (Redaksi B = Kemenag 2019) | Teks penuh Qureshi 2017 (JSTOR terblokir); verifikasi lapis-1 situs Kemenag per-ayat untuk 12:3/4/18/19 |
| Al-Mu'minun | D-GEO-02 poros = pasangan D/D'; D-GEO-05 hinge 54–63; subdivisi Part II; D-GEO-06 130 ayat antar-jangkar; D-GEO-07 juz/halaman; D-GEO-08 Tanzil SHA cocok; al-Itqan 1/62-63 & 1/27 dibaca langsung | D-GEO-01 PDF/cetakan LPMQ 2019 (formal); D-GEO-03 isi Appendix B/C (sebagian) |
| Al-Qasas | Rentang makro DIBETULKAN (A 1–52 / B 53–68 / A′ 69–88); sub-cincin N–X terverifikasi dari gambar | D-GEO-04 pusat Y (kandidat 28:67, DRAF); edisi rujukan Nazm al-Durar |

**Skor pemetaan cincin surah-utuh tidak berubah untuk Kahf/Nur: tetap 0 TERVALIDASI / 14 DRAF.** Yang naik statusnya adalah kutipan klasik pendukung dan ayat jangkar, bukan skemanya.

---

## 1. Al-Fatihah (F-01–F-03)

### F-03 — basmalah menurut Farrin: TERVALIDASI
Tiga sumber searah, dua di antaranya baru sesi ini:
- **Wawancara Alukah (Farrin sendiri, dibaca langsung):** Farrin menyajikan Fatihah dengan basmalah sebagai baris tanpa nomor, di luar rumusan struktur 1–3 / 4 / 5–6.
- **Blog Qur'anic Musings (cuplikan; buka langsung gagal HTTP 429):** mendiagramkan dua khiasmus mulai dari *al-ḥamdu lillāh*, tanpa basmalah.
- **Resensi Kabakci hlm. 3 (dibaca langsung):** "Farrin does not count the invocation (basmala) as a verse for it does not contribute the structure of the sura."

**Koreksi penting untuk prototipe:** Farrin sendiri menyajikan Fatihah sebagai **tiga bagian konsentris** (1–3; 4; 5–6) — dan menurut Qur'anic Musings sebagai **dua khiasmus** — BUKAN satu cincin 7 posisi A-B-C-D-C′-B′-A′. Skema 7 posisi itu susunan QuranCodex, bukan verbatim Farrin. Label "Farrin" pada skema 7 posisi harus diturunkan/diperbaiki; yang TERVALIDASI sebagai Farrin adalah tiga bagian konsentris + dua khiasmus, dengan poros 1:5.

### F-02 — Tanasuq al-Durar / al-Itqan: SEBAGIAN TERTUTUP
- **Tanasuq al-Durar, pendahuluan dibaca langsung** (usul.ai, ed. 2002): ruang lingkupnya antar-surah ("tartīb al-suwar wa tanāsuquhā wa munāsabātuhā"). Satu-satunya pernyataan Fatihah yang ditemukan: munasabah Fatihah→Baqarah (pembuka al-Baqarah sebagai jawaban doa *ihdinā al-ṣirāṭ*), BUKAN pasangan cincin.
- **Tetap terbuka:** entri batang tubuh "Surat al-Fatihah" di Tanasuq al-Durar belum terbaca langsung (fetch hanya mengembalikan 12 hlm. materi awal); teks langsung al-Itqan belum dibaca (hanya transkrip ceramah sekunder — munasabah antar-surah + Fatihah soal Makki/Madani, bukan cincin) → DRAF.

### F-01 — teks buku Farrin 2014: TETAP TERBUKA
Jalur baru yang dibaca langsung sesi ini:
- **Resensi Kabakci** (dergipark, teks penuh PDF): Bab 1 Fatihah hlm. 1, basmalah hlm. 3, Lampiran A hlm. 75–99, Lampiran B hlm. 100–113, Lampiran C hlm. 114–121. Tidak menyebut Ayat Kursi.
- **Resensi kritis Sinai 2017** ("Going Round in Circles", JQS 19(2), hlm. 108–124, teks penuh via Oxford ORA): mengonfirmasi isi buku (Q 1 dan Q 113–114 sebagai bingkai mushaf; Q 2–5 grup; seluruh Qur'an konsentris berporos Q 50–56) tetapi **tidak membahas diagram Fatihah/Kursi secara spesifik**. Peringatan metodologis untuk lab: Sinai menilai Farrin dan Cuypers "substantially overplay their hand in maintaining that ring structures are ubiquitous throughout the entire Qur'an"; banyak analisis "often counterintuitive and even arbitrary". Ini bukan pembatalan skema, tetapi peringatan yang relevan dengan standar TERVALIDASI/DRAF lab.
- HathiTrust tidak ditemukan lewat pencarian; Google Books tetap tanpa pratinjau; archive.org nihil.
- Tersisa: WorldCat/salinan fisik, wawancara audio New Books Network (23 Mar 2015), atau pembelian/pinjam antar-perpustakaan.

---

## 2. Ayat Kursi (QS 2:255) — segmen a, K-01, Divine Speech

### Segmen a: TERJAWAB — Farrin vs Azaiez BERBEDA
- **Farrin (wawancara Alukah, dibaca langsung):** a = "There is no god but God, the Living, the Eternal" — frasa pembuka **TERMASUK** segmen a → **TERVALIDASI sebagai skema Farrin**.
- **Azaiez (IQSA, dibaca langsung):** "Allāhu lā ilāha illā" berdiri tanpa label di atas "A huwa al-ḥayyu al-qayyūm"; §4 menegaskan A dan A′ masing-masing 3 kata dan berbagi kata *huwa* → **OpenClaw benar untuk Azaiez**; segmen a **DRAF/berbeda sebagai skema Azaiez**.
- **Implikasi prototipe:** skema 9 segmen yang menggabungkan Farrin + Azaiez harus mencatat perbedaan ini secara eksplisit — jangan menyajikan segmen a sebagai kesepakatan kedua sumber. Rekomendasi label: "Farrin: a; Azaiez: di luar A (A Azaiez = huwa al-hayyu al-qayyum)".

### Koreksi sitasi: Azaiez © 2013, bukan 2015
Artikel IQSA yang memuat diagram Kursi berfooter © **2013**. Bibliografi KU Leuven mencatat item Azaiez 2015 yang terpisah ("Read, Write, and Share Commentaries on Qurʾān 2:255-256", 13 Juli 2015) yang belum dibaca. Sitasi prototipe "Azaiez IQSA 2015" untuk diagram Kursi perlu diperbaiki menjadi **Azaiez, IQSA 2013** (atau diverifikasi apakah yang dimaksud posting 13 Juli 2015).

### K-01 — halaman buku Farrin untuk Kursi: TETAP TERBUKA
Tidak ada sumber yang memberi nomor halaman buku untuk Kursi; yang ada hanya ringkasan isi dari Farrin sendiri (wawancara Alukah). Kabakci dan Sinai tidak menyebut Kursi.

### Divine Speech (Khan & Randhawa, 2016): TETAP TERBUKA — tidak boleh dicantumkan
Google Books hanya metadata; Open Library unavailable; archive.org nihil. Satu-satunya kutipan langsung isi buku yang ditemukan (blog Pondering Islam, hlm. 189, cincin 2:30–34) bukan tentang Kursi. Blog Pondering Islam sendiri menyajikan A′ Kursi sebagai "He is the Hearing, the Knowing" — keliru (ayat berakhir *al-ʿaliyyu al-ʿaẓīm*); jangan dipakai sebagai sumber Kursi.

---

## 3. Al-Kahf (QS 18) — K-01–K-05

### K-03 — konflik poros: DIPUTUSKAN — poros 45–59
Al-Biqa'i dibaca langsung di Forghan QS 18:
- **Ayat 50:** Iblis/Adam sebagai dalil Ba'th sesudah 47–49, dan 18:50 di-ʿathaf-kan ke 18:45 (perumpamaan dunia) — mengikat blok 45–50 menjadi satu kesatuan argumentatif. Kutipan TERVALIDASI.
- **Ayat 83:** sesudah kisah Musa–Khidr (tawaf untuk ilmu), disusul kisah Dhul-Qarnayn (tawaf untuk jihad); kisah pertama didahulukan karena derajat ilmu lebih tinggi. Jadi al-Biqa'i menempatkan 60–82 sebagai **kisah pertama dari dua kisah berurutan, bukan sebagai pusat**. Poros 60–82 (versi Instagram) ditolak.
- **Keputusan:** poros 45–59 dipertahankan. Statusnya sebagai poros cincin tetap **DRAF** (interpretasi geometri), tetapi bukti klasik pendukungnya TERVALIDASI.
- **Batas awal blok D masih terbuka:** 45 vs 47 vs 50.

### K-04 — pasangan: DIPUTUSKAN
- **Pasangan klasik 60–82↔83–98 TERVALIDASI** (Forghan 18:83, dibaca langsung: dua kisah tawaf, "dalam kisah masing-masing ada tiga hal, yang terakhir pembangunan dinding tanpa atap"). Pemaknaannya sebagai pasangan cermin dalam skema cincin tetap DRAF (al-Biqa'i menyajikannya sebagai urutan/ta'lil linear, bukan cermin).
- **Pasangan C↔C′ (kebun 32–44 ↔ Musa–Khidr 60–82): tanpa dukungan klasik → hapus dari prototipe, atau tandai eksplisit "tanpa dukungan klasik".**
- Catatan metodologi: `browser.find` "طواف"/"جدار" sebelumnya kosong karena teks Forghan bertasydid — find negatif pada teks bertasydid bukan bukti ketiadaan.

### K-05 — jumlah segmen: DIPUTUSKAN — 7 segmen AyatGuide
Rujukan kerja: A 1–8, B 9–26, C 32–44, D 45–59, C′ 60–82, B′ 83–98, A′ 99–110, atribusi eksplisit "AyahGuide (tadabbur, bukan Farrin)", semua DRAF. Pembanding: 9 kelompok Ja'faruddin 2021 (pusat 47–59); 6 blok linear TafsirLab (I 1–8, II 9–26, III 27–49, IV 50–59, V 60–82, VI 83–110).

### K-01 — isi Farrin Appendix B: TETAP TERBUKA
Resensi Kabakci mengonfirmasi Appendix B hlm. 100–113 memuat korespondensi semua pasangan surah kecuali 43–44, 45–46, 47–48, 63–64 — jadi pasangan 17–18 dan 23–24 secara logis termasuk. Isinya sendiri belum pernah terbaca (archive.org, Open Library, Google Books, Scribd — nihil). Catatan: kalaupun terbaca, isinya korespondensi **antar-surah**, bukan ring intra-surah.

### K-02 — Heavenly Order Part 2 Kahf: TETAP TERBUKA (tidak ditemukan)
Part 1 dibaca langsung (2024-10-11): hanya A/A′; tiga pencarian terpisah tidak menemukan Part 2 (per 2026-11-30).

### Ayat jangkar Kahf: 14/14 TERVALIDASI
Arab dari berkas Tanzil lokal (SHA diverifikasi ulang), terjemahan Kemenag 2019 dari Bimas + Mahla yang sepakat kata-per-kata: 18:1, 18:8, 18:9, 18:26, 18:32, 18:44, 18:45, 18:59, 18:60, 18:82, 18:83, 18:98, 18:99, 18:110. Saksi 2019 yang dipakai hanya Bimas + Mahla; MyIslam / tafsirquran.id / Quranyy / Quran.com resource 33 bukan saksi 2019 (redaksi lama).

---

## 4. An-Nur (QS 24) — N-01–N-06

### N-01 — Tanasuq al-Durar dan al-Itqan: TERTUTUP
- **Tanasuq al-Durar** (teks archive.org, 9.745 baris): entri Kahf L5676–5781 dan entri Nur L5971–6105 **sepenuhnya antar-surah** (Isra'→Kahf; Mu'minun→Nur→Furqan). Tidak ada cincin internal; 24:35 tidak disebut sebagai pusat.
- **al-Itqan nau' 62** (PDF archive.org, dibaca L12120–12275): pembahasan teoretis munasabah; Kahf disebut 2 kali (18:98→99–100 sebagai ḥusn al-takhalluṣ; 18:49↔18:54) — kaitan intra-surah, **bukan cincin**. **Nur: tidak ada pembahasan struktural dalam nau' 62** (find "النور" 42 hasil hanya dari nau' lain). Sisa nau' 62 sesudah L12275 belum dibaca (opsional).

### N-02 — poros Nur 35–40: DIPERTAHANKAN sebagai hipotesis DRAF
Forghan QS 24 dibaca langsung: maqsud ("madlūl ismihā al-mūdaʿ qalbaha", bara'ah 'Aisyah sebagai *al-maqṣūd bi-al-dhāt*), 24:35 sebagai *ta'lil* ("thumma ʿallala inzālahu…"), dan kaitan 24:35→bara'ah — ketiganya **kutipan TERVALIDASI**. Poros sebagai cincin tetap DRAF (al-Biqa'i tidak pernah menyebutnya "poros cincin").

### N-03 — kaitan 24:1↔24:64: TERTUTUP — TERVALIDASI (kutipan lengkap)
Forghan 24:64 dibaca langsung: "faqad radda al-khitām ʿalā al-mabdaʾ, wa-iltaḥama al-ākhir bi-al-awwal **wa-al-athnā**" — kutipan lengkap mencakup "wa-al-athnā" yang sebelumnya terpotong. Penanda (p-327)/(p-328) adalah penanda salinan digital Forghan, **bukan halaman cetak**. Hanya kaitan awal–akhir, bukan cincin 7 segmen.

### N-04 — pasangan izin 27–29↔58–59: TERTUTUP sebagai temuan tersendiri
Teks 24:59 merujuk 24:27 + urutan linear Ibn al-Zubayr. Bukan pasangan cermin skema.

### N-05 — perbedaan batas: TERTUTUP — perbedaan nyata terverifikasi
TafsirLab QS 24 (dibaca langsung): 7 blok linear (I 1, II 2–10, III 11–26, IV 27–34, V 35–45, VI 46–57, VII 58–64), tanpa klaim cermin. Berbeda dengan kerangka al-Biqa'i (A 1–10, D 35–40, C′ 41–46).

### N-06 — keputusan model Nur: DIGANTI
**Cincin 7 segmen surah-utuh Nur DIGANTI dengan struktur linear + ring mikro 24:35 (DRAF).** Alasan: tidak ada skema ring surah-utuh dari sumber mana pun yang terbaca; Tanasuq/al-Itqan tidak memuat cincin internal Nur; satu-satunya dukungan klasik kuat adalah poros 35–40 (DRAF) + kaitan 1↔64 (TERVALIDASI sebagai awal–akhir saja) + pasangan izin (temuan tersendiri). Ring mikro 24:35 sendiri tetap DRAF (esai blog "observations").

### Ayat jangkar Nur: 16/16 TERVALIDASI
Arab Tanzil + terjemahan Kemenag 2019 (Bimas + Mahla, sepakat kata-per-kata): 24:1, 24:2, 24:10, 24:11, 24:26, 24:27, 24:34, 24:35, 24:40, 24:41, 24:45, 24:46, 24:47, 24:57, 24:58, 24:64.

**Skor pemetaan cincin surah-utuh Kahf + Nur tetap 0 TERVALIDASI / 14 DRAF.**

---

## 5. Al-Mulk (QS 67) — D-06–D-08

### D-06 — sumber primer hipotesis 6 bagian: TERVALIDASI SEBAGIAN
Hipotesis lab (A 1–4, B 5–15, C 16–22, C′ 23–24, B′ 25–27, A′ 28–30) **bukan murni internal lab**: Heavenly Order (artikel Substack + aplikasi, dibaca langsung) mengusulkan cincin A/B/C/C′/B′/A′ yang sama secara isi, bersumber dari kuliah Bayyinah TV Nouman Ali Khan "06. Al-Mulk – A Deeper Look" (2020-07-10). Prosa mendukung kuat C, C′, B′, A′; batas A|B (4|5) dan B|C (15|16) hanya inferensi.
- **Batasan:** rentang ayat numerik persis hanya ada di gambar diagram Heavenly Order yang tidak terbaca sebagai teks (tidak bisa di-OCR lewat tool ini). Status: **TERVALIDASI SEBAGIAN** — bukan lagi "hipotesis internal semata", tetapi belum "tervalidasi verbatim per rentang". Tetap DRAF sebagai skema cincin.
- Tidak ditemukan saksi Farrin atau QuranCodex untuk Al-Mulk. Hipotesis alternatif yang bersaing dicatat: QuranReflect (14–21↔23–30, pusat 22), Quran Architecture dan AyahGuide (pembacaan linear).

### D-07 — kaitan 67:1-2↔67:30: TERVALIDASI (tematik) — dengan KOREKSI kutipan
- **Saksi 1 — al-Biqa'i, Nazm al-Durar 67:30 (dibaca langsung):** "ولما افتتح سبحانه السورة بعظيم بركته وتمام قدرته وتفرده في مملكته، ودل على ذلك بتفرده بالإماتة والإحياء، ختم بمثل ذلك بالماء الذي وجوده هو سبب للحياة وعدمه سبب للموت" — pembuka (67:1–2: tabārak, kuasa, mencipta mati-hidup) ↔ penutup (67:30: air sebagai sebab hidup/mati).
- **Saksi 2 — al-Suyuti, Marasid al-Matali' hlm. 73 (dibaca langsung via Shamela):** "تبارك: بدئت بوصف القدرة، وختمت بمعناه وهو عجز الخلق في قوله: {فَمَن يَأْتِيكُم بِمَاء مَّعِينٍ}".
- **KOREKSI WAJIB:** frasa Indonesia lama "akhir kembali kepada awal, memeluknya dengan cara terbaik" **bukan kutipan verbatim al-Biqa'i** — itu parafrasa/ringkasan lama. Ganti dengan kutipan Arab persis di atas di prototipe/dokumen lab. Kedua saksi hanya membahas kaitan awal-akhir surah, bukan cincin.

### D-08 — QS 67:29: tetap seperti sebelumnya
Sudah selesai sebelum tugas ini (dibaca langsung di al-Biqa'i — dibahas sekuensial, tanpa kaitan awal-akhir; klaim tetap DRAF). Tidak ada bukti baru.

---

## 6. Yusuf (QS 12) — 12:3, 12:4, 12:18, 12:19 + Qureshi 2017

### 12:3, 12:4, 12:18, 12:19 — DIPUTUSKAN, TERVALIDASI (Redaksi B = Kemenag 2019)
**Penjelas konflik:** aplikasi Qur'an Kemenag menyediakan dua edisi (2002 dan 2019); Redaksi A = edisi 2002 (MyIslam/Quran.com berlabel "Kemenag RI" tanpa tahun), Redaksi B = Edisi Penyempurnaan 2019.
- **Saksi 1 — buku cetak resmi (dibaca langsung):** *Al-Qur'an dan Terjemahnya: Edisi Penyempurnaan 2019*, LPMQ (salinan PDF archive.org; Pengantar Kepala LPMQ 14 Sep 2019; 12:3–4 di hlm. 326, 12:18–19 di hlm. 328).
- **Saksi 2 — MahlaQuran** (kepala halaman "teks Arab dan terjemah Kemenag 2019"): keempat ayat cocok verbatim dengan buku.
- **Saksi 3 — Rumah Fiqih, Jilid 24** (label eksplisit "Kemenag RI 2019"): cocok verbatim. Caveat: anomali pasangan Arab–terjemah pada Surah Hud di halaman yang sama tidak mengenai baris Surah 12; Rumah Fiqih tidak boleh dipakai sendirian sebagai saksi tunggal.

**Teks yang diputuskan (TERVALIDASI):**
- **12:3:** "Kami menceritakan kepadamu (Nabi Muhammad) kisah yang paling baik dengan mewahyukan Al-Qur'an ini kepadamu. Sesungguhnya engkau sebelum itu termasuk orang-orang yang tidak mengetahui."
- **12:4:** "(Ingatlah) ketika Yusuf berkata kepada ayahnya (Ya'qub), "Wahai ayahku, sesungguhnya aku telah (bermimpi) melihat sebelas bintang, matahari, dan bulan. Aku melihat semuanya sujud kepadaku.""
- **12:18:** "Mereka datang membawa bajunya (yang dilumuri) darah palsu. Dia (Ya'qub) berkata, "Justru hanya dirimu sendirilah yang memandang baik urusan (yang buruk) itu, maka hanya bersabar itulah yang terbaik (bagiku). Allah sajalah Zat yang dimohonkan pertolongan terhadap apa yang kamu ceritakan.""
- **12:19:** "Datanglah sekelompok musafir. Mereka menyuruh seorang pengambil air, lalu dia menurunkan timbanya. Dia berkata, "Oh, senangnya! Ini ada seorang anak muda." Kemudian mereka menyembunyikannya sebagai barang dagangan. Allah Maha Mengetahui apa yang mereka kerjakan."

**Yang tidak berhasil:** teks langsung situs Kemenag jalur per-ayat untuk keempat ayat ini (12:3 fetch tanpa teks karena JS; 12:4 gagal fetch dan tidak diulang). Putusan tidak bergantung padanya (buku cetak sudah cukup), tetapi verifikasi lapis-1 dari situs resmi belum diperoleh — tindak lanjut: cek browser live seperti yang dilakukan untuk 12:101. (12:101 sendiri sudah diputuskan sebelumnya lewat jalur per-ayat Kemenag: "Tuhanku, sungguh … orang-orang saleh".)

### Qureshi 2017 — teks penuh: DRAF (tidak berhasil dibaca langsung)
JSTOR terblokir (client challenge); tidak ditemukan PDF open-access. Gambar 1 hlm. 156 dan hlm. 157–165 belum dikonfirmasi dari teks primer. Skema Yusuf tetap TERVALIDASI seperti sebelumnya lewat saksi sekunder yang konsisten (Heavenly Order; UINSAIZU Proceedings dengan rincian D1–D8; tazkira.info; MDPI Religions 2026 yang mengutip hlm. 162). Perlu akses JSTOR institusional (perpustakaan PTIQ) atau pembelian artikel.

---

## 7. Al-Mu'minun (QS 23) — D-GEO-01, D-GEO-02, D-GEO-05, D-GEO-06, D-GEO-07, D-GEO-08

### D-GEO-02 — poros 23:1-11: TERTUTUP
Robinson 2000 (dibaca penuh, hlm. 95): skema 8 posisi A(1) B(2) C(3) D(4) D′(5–7) C′(8) B′(9) A′(10–11). **Tidak ada poros ayat tunggal; pusatnya adalah pasangan D/D′ (23:4 zakat + 23:5–7)** bertema purity. Klaim QuranCodex "23:4 = poros tunggal" **DITOLAK**; atribusinya ke Farrin 2014 tidak cocok. Varian populer "poros 23:5–7" adalah setengah dari pasangan D′ Robinson, bukan poros tersendiri. **TERVALIDASI sebagai keputusan Robinson.**

### D-GEO-05 — poros keseluruhan QS 23: TERTUTUP (sebagai usulan Robinson)
**Central Hinge 54–63**, pusat internal 58–59 (Robinson hlm. 93–94, diadopsi CEIUK 2026 "Dead Centre": "The thematic pivot of the sūrah lies around vv. 54–63"). Kandidat 57–61 dan ±59–60 bersarang di dalamnya, bukan bertentangan. **Jangan tampilkan satu ayat tunggal sebagai poros surah yang tervalidasi mutlak.**

### Subdivisi internal Part II QS 23 (64–108): TERTUTUP
Robinson **tidak memberi subdivisi kiasmatik untuk Part II** ("PART II is less structured than PART I", "comparatively 'hollow'"). Yang ada urutan sekuensial (hlm. 100–103): 64–67; 68–100; 101–115; 116; 117; 118. Butir "DRAF subdivisi internal Part II" **TERTUTUP** dengan jawaban ini.

### D-GEO-06 — 130 ayat antar-jangkar: TERTUTUP
130 ayat (77 QS 23 + 53 QS 28) disiapkan di lampiran berkas tim (Arab Tanzil + Bimas tanpa footnote; 1.638 kata, 18 tatweel). **Bimas vs Mahla 206/206 cocok kata-per-kata** setelah buang nomor footnote (21 ayat ber-footnote didaftar lengkap di berkas tim). Status: **TERVALIDASI digital (2 saksi)** untuk ke-130 ayat; verifikasi PDF/cetakan mengikuti D-GEO-01.

### D-GEO-07 — juz & halaman mushaf: TERTUTUP
- **QS 28: Juz 20, hlm. 385–396** Mushaf Madinah 604 halaman (Hafs) — 5 saksi sepakat.
- **QS 23: Juz 18, hlm. 342–349** Madani.

### D-GEO-08 — unduh-ulang Tanzil v1.1: TERTUTUP
Endpoint form resmi Tanzil → 1.384.612 byte, 6.266 baris, **SHA-256 persis sama dengan berkas lokal** (`4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`).

### D-GEO-01 — cek terjemahan ke PDF/cetakan LPMQ 2019: TERBUKA (formal)
PDF/cetakan belum dibaca langsung (Pustaka Lajnah detail/136 tanpa tautan PDF; kategori unduhan Lajnah 404; FlipHTML5 berhenti di QS 5). Bukti konvergen 4 lapis dicatat di berkas tim (Bimas vs Mahla 206/206; Rumah Fiqih Jilid 35 berlabel "Kemenag RI 2019" cocok untuk 23:1, 23:2, 23:12, 23:13, 23:14, 23:20; SantriOnline mengutip quran.kemenag.go.id untuk 23:14). Status digital 76 jangkar tetap TERVALIDASI (2 saksi digital).

### al-Itqan 1/62-63 dan 1/27: TERTUTUP isi; TERBUKA penomoran edisi
- **1/62-63 (tawqīfī tartib surah):** isi dibaca langsung (eshia scan j.1 hlm. 173; Shamela merujuk "1/62-63") — Ḥawāmīm dan Ṭawāsīn dirangkai berurutan sebagai bukti tartib tawqifi. Relevansi: pengelompokan Ṭawāsīn, bukan cincin dalam-surah. Nomor halaman bergantung edisi — jangan samakan antar-edisi.
- **1/27 (urutan nuzul Jābir b. Zayd):** isi dibaca langsung — Shuʿarā' → Naml → Qaṣaṣ; al-Mu'minun setelah al-Anbiya'. **PENTING:** al-Suyuti sendiri meragukan riwayat itu ("هذا سياق غريب وفي هذا الترتيب نظر") — jangan jadikan urutan nuzul ini fakta kuat. Nomor "1/27" tidak terkonfirmasi pada salinan yang dibaca.

---

## 8. Al-Qasas (QS 28) — D-GEO-03, D-GEO-04 + koreksi makro

### KOREKSI BESAR 1 — rentang makro Heavenly Order QS 28 SALAH di dossier lama
Dossier lama: A 1–43 / B 44–75 / A′ 76–88 (inferensi tim). **Yang benar dari gambar Part 1 (dibaca langsung): A = Kisah Musa (1–52); B = Belief versus Disbelief (53–68); A′ = Kisah Qarun (69–88).** Konsekuensi: N = 53–54 (bukan 52–55); B1′ = 62–68 (bukan 62–75); 69–75 adalah prolog A′ (A7), bukan bagian B; klaim lama "V′ = 68–70" SALAH karena melintasi batas makro B/A′. **Wajib diterapkan ke prototipe.**

### KOREKSI BESAR 2 — atribusi QuranCodex ke Farrin tidak didukung
Farrin tidak memuat cincin QS 23 (Appendix A hanya 2, 3, 12, 13, 50–53, 56); skema QuranCodex bertentangan dengan Robinson. Jangan atribusi cincin QS 23 ke Farrin.

### D-GEO-03 — Lampiran B/C Farrin hlm. 100–121: SEBAGIAN TERTUTUP
Pasangan **22–23 dan 27–28 ADA di Lampiran B** (terkonfirmasi via resensi Kabakci + daftar Islahi; QS 23 masuk sebagai pasangan 22–23 dengan QS 24 sebagai suplemen, QS 28 sebagai pasangan 27–28). **Isi korespondensinya belum dibaca** — buku tidak tersedia teks terbuka (Google Books, Open Library, archive.org, Academia, Scribd — semua gagal). Appendix C (kelompok surah, hlm. 114–121) belum terverifikasi. Catatan: Lampiran B membahas korespondensi **antar-surah**, bukan cincin dalam-surah.

### D-GEO-04 — pusat Y sub-cincin QS 28: SEBAGIAN TERTUTUP; Y TETAP TERBUKA
Rentang makro dan sub-cincin N–X **terverifikasi dari 10 diagram Heavenly Order Parts 1–6** (N=53–54, P=56, Q/R/S=58–59, T/U=60–61; cincin A′ L=28:78 sebagai pusat). **Y tetap terbuka (DRAF):** Part 5 tidak memberi diagram/nomor ayat Y; kandidat terkuat **28:67**, alternatif 28:65. Pemetaan V/W/X juga DRAF (ayat 64–66 dipakai W dan X sekaligus). Jangan tampilkan Y=67 sebagai tervalidasi.
- Skema video 12 bagian (A–F–F′–A′, 1–52) **berbeda** dari skema Heavenly Order Parts 1–6 — jangan dicampur. Seluruh model QS 28 Heavenly Order tetap **DRAF** (bukan peer-review; Substack + bantuan Hasan Mangrio).

### Nazm al-Durar al-Qasas (jilid/halaman): TERBUKA
Tiga nomor edisi tidak terdamaikan (Quranpedia 232–233 tanpa edisi vs Dorar.net 14/233 vs Shamela 5/462). Isi maqṣūd terverifikasi; nomor edisi belum ditetapkan — tim harus menetapkan SATU edisi rujukan sebelum nomor dipakai di prototipe.

---

## 9. Koreksi yang wajib diterapkan ke prototipe / dokumen lab

1. **Fatihah:** skema 7 posisi adalah susunan QuranCodex, bukan verbatim Farrin; Farrin = tiga bagian konsentris / dua khiasmus, poros 1:5, basmalah di luar struktur (TERVALIDASI).
2. **Kursi segmen a:** catat perbedaan Farrin vs Azaiez secara eksplisit; jangan sajikan sebagai satu skema gabungan tanpa catatan.
3. **Sitasi Azaiez:** perbaiki "Azaiez IQSA 2015" → **Azaiez, IQSA 2013** untuk diagram Kursi (atau verifikasi posting 13 Juli 2015).
4. **Divine Speech:** tetap TIDAK BOLEH dicantumkan sebagai sumber Kursi.
5. **Kahf:** poros 45–59; hapus/tandai "tanpa dukungan klasik" pasangan C↔C′ (kebun↔Musa–Khidr); catat pasangan klasik 60–82↔83–98 TERVALIDASI; rujukan kerja 7 segmen AyatGuide (bukan Farrin).
6. **Nur:** GANTI model cincin 7 segmen surah-utuh dengan struktur linear + ring mikro 24:35 (DRAF); pertahankan poros 35–40 (DRAF, dukungan klasik terkuat) dan kaitan 1↔64 (TERVALIDASI, kutipan lengkap dengan "wa-al-athnā").
7. **Yusuf:** 12:3, 12:4, 12:18, 12:19 kini TERVALIDASI Redaksi B (teks di §6 di atas); Redaksi A = edisi 2002 — jangan pakai MyIslam/Quran.com sebagai saksi 2019.
8. **Al-Mulk:** ganti kutipan al-Biqa'i 67:30 dengan kutipan Arab verbatim (§5); tambahkan atribusi Heavenly Order/Bayyinah pada skema 6 bagian dengan catatan rentang numerik belum tervalidasi verbatim.
9. **Al-Qasas makro:** betulkan rentang menjadi A 1–52 / B 53–68 / A′ 69–88 (bukan 1–43/44–75/76–88).
10. **Al-Mu'minun:** poros 23:1-11 = pasangan D/D′ (bukan poros tunggal 23:4); poros keseluruhan = Central Hinge 54–63, pusat internal 58–59.
11. **Peringatan metodologis Sinai 2017:** banyak cincin Farrin/Cuypers dinilai arbitrer — relevan dengan standar TERVALIDASI/DRAF lab; jangan naikkan status tanpa sumber langsung.

---

## 10. Yang tetap terbuka — daftar gabungan

| Butir | Kenapa terbuka | Yang dibutuhkan |
|---|---|---|
| F-01, K-01 (Kursi), B-01, K-01 (Kahf/Nur), D-GEO-03 isi | Teks buku Farrin 2014 tidak tersedia lewat jalur daring gratis mana pun | Buku fisik / pinjam antar-perpustakaan / pembelian; atau akses JSTOR/institusional |
| F-02 sisa | Entri batang tubuh Tanasuq + teks langsung al-Itqan untuk Fatihah belum terbaca | Teks lengkap yang bisa dipaginasi (Shamela/Waqfeya/PDF) |
| Divine Speech (2016) | Buku tidak ditemukan / tidak bisa diakses | Beli/pinjam fisik; jangan cantumkan sampai dibaca langsung |
| Qureshi 2017 teks penuh | JSTOR terblokir; tidak ada PDF open-access | Akses JSTOR institusional (PTIQ) / pembelian artikel |
| K-01 isi Appendix B (17–18, 23–24) | Isi belum terbaca di mana pun | Buku Farrin fisik/digital (isinya pun antar-surah, bukan ring intra-surah) |
| K-02 Heavenly Order Part 2 Kahf | Tidak ditemukan setelah 3 pencarian | Arsip Substack penulis / konfirmasi langsung ke penulis |
| D-GEO-01 | PDF/cetakan LPMQ 2019 belum dibaca langsung | PDF per-juz resmi / pemeriksaan cetakan fisik |
| D-GEO-04 pusat Y QS 28 | Tidak ada nomor ayat Y di Heavenly Order Part 5 | Diagram/sumber Heavenly Order yang memberi nomor Y, atau keputusan lab (28:67 kandidat terkuat, DRAF) |
| Batas awal blok D Kahf | 45 vs 47 vs 50 belum diputuskan | Keputusan lab dengan bukti al-Biqa'i 18:50 |
| Nazm al-Durar al-Qasas (edisi) | Tiga nomor edisi tidak terdamaikan | Tetapkan satu edisi rujukan |
| Verifikasi lapis-1 situs Kemenag 12:3/4/18/19 | Fetch teks gagal (JS) | Cek browser live seperti 12:101 |
| Sisa nau' 62 al-Itqan sesudah L12275 | Belum dibaca (opsional) | Bacaan lanjutan (find tidak menunjukkan konten struktural Nur) |

---

## 11. Catatan metodologi yang muncul sesi ini

- **Find negatif pada teks Arab bertasydid bukan bukti ketiadaan** (kasus "طواف"/"جدار" di Forghan Kahf 18:83 — kutipan ternyata ada dan terverifikasi dengan membaca langsung barisnya).
- **Label cermin "Kemenag" tidak dapat diandalkan untuk memutuskan redaksi** — dua kubu (2002 vs 2019) sama-sama berlabel Kemenag; arbiternya adalah buku cetak Edisi Penyempurnaan 2019 atau situs resmi Kemenag.
- **Penanda "(p-…)" pada Forghan adalah penanda salinan digital, bukan halaman cetak** — jangan dikutip sebagai halaman cetak (kasus 24:64 "hlm. 327–328", 18:83 p-129).
- **Nomor halaman klasik bergantung edisi** (al-Itqan 1/62-63 vs scan eshia hlm. 173; Nazm al-Qasas tiga edisi) — tetapkan satu edisi rujukan sebelum memakai nomor.
- **Tidak ada nomor halaman yang dikarang dan tidak ada segmen yang diisi dari tafsir lain** dalam seluruh pekerjaan ini.
