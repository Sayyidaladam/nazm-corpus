# Perburuan Basis Data Sistematis — Tim C: 5 Model DRAF (QS 44, 77 ×2, 78, 80)

**Tim:** C · **Tanggal:** 2026-12-10 · **Sifat:** riset saja — TIDAK ada status model, standar, atau prototipe yang diubah. TIDAK ada ILL yang dimulai, TIDAK ada yang dihubungi.

**Tugas:** menutup caveat laporan putaran 2 — basis data di bawah dikueri SATU PER SATU untuk tiap model, bukan hanya lewat pencarian web umum.

**Wajib dibaca dulu:** `hidden_files/perburuan-sumber-primer-putaran2-2026-12-09.md` (gabungan) + `hidden_files/perburuan-putaran2-tim-c-2026-12-09.md` (Tim C) — keduanya dibaca penuh sebelum bekerja. Temuan putaran 1/2 TIDAK diulang; yang dicatat di sini hanya yang BARU dari kueri basis data, plus konfirmasi teks-penuh atas dua item yang sebelumnya hanya abstrak/putaran 1.

**Rute terlarang:** tesis S2 UIN Sunan Kalijaga 2025 (Rida Sopiah Wardah, QS 77) — muncul lagi di hasil pencarian (lihat §5.4) dan SENGAJA TIDAK DIPAKAI, sesuai instruksi; hanya keberadaannya dicatat.

---

## 1. Ringkasan eksekutif

| Model | Putusan | Kandidat P-01 baru | Pembanding baru dari kueri basis data |
|---|---|---|---|
| **Dukhan 44 — cermin AG** | TIDAK DITEMUKAN kandidat | 0 | 0 baru (Mirhoseini dkk. 2025 sudah putaran 1; kini dikonfirmasi teks penuh — bukan cincin) |
| **Mursalat 77 — cincin AG** | TIDAK DITEMUKAN kandidat | 0 | 3 baru, tingkat abstrak/metadata saja (Rahiminejad 2019; al-Mansouri 2023; Zare Zardini 2021) + 1 metadata belum terverifikasi (Fallah, pragmatik fonetik) — semuanya bukan cincin |
| **Mursalat 77 — paralel HO** | TIDAK DITEMUKAN kandidat | 0 | Sama dengan baris di atas; tidak ada sumber paralel baru |
| **Naba' 78 — cincin HO** | TIDAK DITEMUKAN kandidat | 0 | 5 baru, tingkat abstrak/metadata saja (Bazgari & Teymouri; artikel semiotik tensif 2019; Karimi & Fazeli 2022; semiotik pola tekanan 2019; Darraz munasabah 2018) — semuanya bukan cincin |
| **'Abasa 80 — cincin HO** | TIDAK DITEMUKAN kandidat | 0 | **1 baru DIBACA PENUH: Humayrani & Zarei-Far 2025** — 4 wacana 1–10 / 11–16 / 17–32 / 33–42, batas luar cocok persis dengan cincin HO, bentuk sekuensial (bukan cincin) |

**Kandidat validasi P-01/§9A 39: NOL dari 5 model.** Tidak satu pun basis data menghasilkan artikel peer-review yang dibaca penuh dan mengusulkan skema cincin/cermin/paralel yang cocok dengan model prototipe.

**Temuan terpenting putaran ini:** satu pembanding baru yang dibaca penuh untuk QS 80 (Humayrani & Zarei-Far 2025, §4.5) — pembagian 4 wacana yang batas-batasnya berhimpit persis dengan segmen luar cincin HO, dengan atribusi pembagian 4 bagian itu kepada Ibn Ashur dan Darwaza. Sekuensial, tanpa klaim cincin — jadi pembanding, bukan kandidat validasi.

---

## 2. Skema prototipe (dari laporan putaran 2, tidak diubah)

- **dukhan (QS 44, cermin AG):** A 1–9 / B 10–16 / C 17–33 / D 34–42 (pusat) / C′ 43–50 / B′ 51–57 / A′ 58–59.
- **mursalat (QS 77, cincin AG):** A 1–15 / B 16–19 / C 20–24 / D 25–28 (poros) / C′ 29–34 / B′ 35–40 / A′ 41–50.
- **mursalatHO (QS 77, paralel HO):** A 1–7 / B 8–19 / C 20–34 / A′ 35–40 / B′ 41–45 / C′ 46–50.
- **naba (QS 78, cincin HO):** A 1–5 / B 6–16 / C 17–20 (pusat) / B′ 21–36 / A′ 37–40.
- **abasa (QS 80, cincin HO):** A 1–10 / B 11–16 / C 17–23 / C′ 24–32 / B′ 33–37 / A′ 38–42.

---

## 3. Metode

**API gratis (curl):** OpenAlex (`api.openalex.org/works?search=`), Semantic Scholar (`api.semanticscholar.org/graph/v1/paper/search?query=`), DOAJ (`doaj.org/api/search/articles/`). Delapan kueri Inggris per API: "Ad-Dukhan ring structure", "Surah al-Dukhan structure", "al-Mursalat ring structure", "Surah al-Mursalat structure", "An-Naba ring structure", "Surah al-Naba structure", "Surah Abasa structure", "Abasa ring structure".

**Antarmuka web basis data (browser.search / browser.open):** CORE, BASE, JSTOR open, Brill OA, De Gruyter OA, DART-Europe, NDLTD, ORA Oxford, Cambridge Apollo, ProQuest open, Magiran, Noormags, ensani.ir, SID.ir — masing-masing dengan kueri per surah (Inggris, Arab, dan Persia: الدخان/المرسلات/النبأ/عبس; دخان/مرسلات/نبأ/عبس + ring structure, chiastic, concentric, nazm, coherence, structure, تناسق, نظم, ساختار, حلقه, انسجام).

**Teks penuh yang diunduh dan dibaca pada putaran ini:** Humayrani & Zarei-Far 2025 (QS 80, PDF ensani.ir, 1.127 baris pdftotext, di-grep) dan Mirhoseini dkk. 2025 (QS 44, PDF ensani.ir, 1.009 baris, di-grep).

**Standar bukti:** sama dengan putaran 1/2 — "DITEMUKAN" hanya bila teks penuh dibuka dan dibaca sendiri dan gratis. "Pembanding" = sumber akademik yang membahas struktur surah itu tetapi skemanya berbeda/tidak mengklaim cincin. Tidak ada sumber, halaman, atau DOI yang dikarang — bila tidak yakin, tertulis "belum terverifikasi".

---

## 4. Temuan per model

### 4.1 Dukhan (QS 44) — TIDAK DITEMUKAN kandidat; 0 pembanding baru

**Konfirmasi teks penuh atas item putaran 1 — Mirhoseini dkk. 2025 (BUKAN cincin).**
- Seyed Mohammad Mirhoseini, Hosein Shirafkan & Fatemeh Alsadat Arfa', "Analysis of the Literary Discourse of the Hereafter Verses in Surah al-Dukhān with Emphasis on Textual Context and Context of Situation", *Arabic Literature Criticism* 16, 1 (30), 2025, hlm. 122–141 (diterima 2024-10-20, disetujui 2025-07-09). PDF gratis diunduh dari ensani.ir (`ensani.ir/fa/article/download/639420`), dibaca + di-grep (1.009 baris).
- Isi: analisis wacana sastra atas ayat-ayat ma'ad (akhirat) QS 44 lewat konteks teks dan konteks situasi; tiga level fonetik, sintaktis, semantik. Grep "حلقه" = 0; grep "ring"/"mirror" = 0 (satu-satunya "mirror" adalah frasa "features that mirror an audience…" — bukan klaim struktur). **Tidak ada pembagian makro surah, tidak ada klaim cermin/cincin.**
- Catatan: artikel ini sudah dicatat putaran 1 sebagai "Mirhoseini dkk. 2025 (wacana ayat ma'ad)"; yang baru di sini hanyalah konfirmasi teks penuh. **Bukan pembanding baru, bukan kandidat.**
- **Penilaian P-01/§9A 39:** peer-review, dibaca penuh — TETAPI tidak mengusulkan skema cincin; bukan kandidat validasi.

**Hasil per basis data untuk QS 44 (tidak ada yang cincin):**
- **DOAJ (API):** "Surah al-Dukhan structure" = 2 catatan, keduanya tidak relevan (antropologi pembacaan Sab'u al-Munjiyat di pesantren, 2024; semantik komparatif istilah *irteqab*, 2019). "Ad-Dukhan ring structure" = 0.
- **CORE (site:):** hanya singgungan QS 44:4 dalam artikel takdir (bukan struktur surah).
- **BASE / JSTOR / Brill / DART-Europe / NDLTD / ORA / Apollo / ProQuest:** nihil (lihat §5).
- **De Gruyter:** hanya indeks surah dalam satu buku NYU Press 2020 yang terkunci (lihat §5.8) — bukan OA, bukan klaim cincin.
- **Magiran:** "دخان" hanya sebagai kata (asap) dalam artikel i'jaz ilmiah QS 41:11 — bukan QS 44.
- **Noormags:** artikel QS 44 yang muncul: analisis fonetik Zukhruf & Dukhan; henyargari (penyimpangan) semantik/sintaktis Zukhruf & Dukhan; tafsir QS 44:29; tafsir komparatif ayat-ayat awal QS 44; kaitan Laylat al-Qadr–QS 44 — **tidak satu pun tentang struktur cincin/cermin**.
- **ensani.ir / SID.ir:** analisis fonetik Zukhruf & Dukhan (2022, hlm. 108–130, ilmiah-penelitian) — fonetik, bukan cincin; henyargari ترکیبی Zukhruf & Dukhan — stilistika, bukan cincin.
- Pembanding akademik terkuat untuk QS 44 tetap Dye & Azaiez 2016 (putaran 2) — cermin parsial 43–49 ↔ 50–57, jahitan bergeser 1 ayat.

### 4.2 Mursalat (QS 77, cincin AG) — TIDAK DITEMUKAN kandidat; 3 pembanding baru (abstrak/metadata)

**Pembanding baru 1 — Rahiminejad 2019 (stilistika level linguistik; abstrak saja).**
- Mohammad Kazem Rahiminejad, "سبک شناسی سوره مرسلات بر مبنای سطح زبانی" (Stylistics of Surah al-Mursalat Based on the Linguistic Level), *Stylistic Studies of the Holy Quran* (مطالعات سبک شناختی قرآن کریم) 3(1) (پیاپی 5), Autumn–Winter 1398 (2019), hlm. 56–74.
- Abstrak (terbaca via ensani.ir + elmnet.ir): stilistika deskriptif-analitis pada level fonetik, gramatikal, dan leksikal — kosakata dan bunyi, pengulangan frasa, konsonan/vokal — **tanpa pembagian makro, tanpa klaim cincin**. Teks penuh belum dibaca.
- **Penilaian P-01:** bukan kandidat (bukan cincin; teks penuh belum dibaca).

**Pembanding baru 2 — al-Mansouri 2023 (stilistika Arab; abstrak saja).**
- Muhammad al-Mansouri, "سُورَةُ اَلـمُرْسَلاَتِ: دِرَاسَةٌ أُسْلُوبِيَّةٌ لُغَوِيَّةٌ" (Surah al-Mursalat: A Linguistic Stylistic Study), *Majallat al-Manhal* 8(2), 2023-01-13, hlm. 127–156 (ASJP, `asjp.cerist.dz/en/article/212993`).
- Abstrak (Arab + Inggris, terbaca): tiga level — fonetik (jahr/hams, fasilah, pengulangan), sintaktis-morfologis (sumpah, syarat, istifham, nafi, hadhf), semantik (tasybih, majaz, isti'arah) — **stilistika, bukan skema makro; tanpa klaim cincin**. Teks penuh belum dibaca.
- **Penilaian P-01:** bukan kandidat.

**Pembanding baru 3 — Zare Zardini 2021 (enam ayat awal; abstrak saja).**
- Ahmad Zare Zardini, "شش آیه آغازین سوره مرسلات: نقد آراء تفسیری برپایه تفسیر قرآن به قرآن" (The First Six Verses of Surah al-Mursalat: A Critique of Exegetical Views Based on Interpreting the Qur'an by the Qur'an), *Pazhuheshnameh Naqd Ara-ye Tafsiri* 2(1) (پیاپی 3), Spring–Summer 1400 (2021), hlm. 11–34.
- Abstrak (terbaca via ensani.ir): kritik tafsir atas QS 77:1–6 (maraji' lafaz: riyah, mala'ikat, ayat, anbiya', awsiya') dengan penentuan "tujuan surah" — **hanya 6 ayat pertama, bukan skema makro; tanpa klaim cincin**. Teks penuh belum dibaca.
- **Penilaian P-01:** bukan kandidat.

**Jejak metadata belum terverifikasi — Fallah (pragmatik fonetik QS 77).**
- "کاربردشناسی نشانه‌های آوایی در نظام معنایی قرآن کریم (تحلیل موردی سوره مرسلات)" (Pragmatics of Phonetic Signs in the Semantic System of the Qur'an — Case Study: Surah al-Mursalat), Noormags `view/fa/articlepage/1164161`. Halaman artikel GAGAL dimuat (network error saat dibuka; TIDAK diulangi, sesuai larangan pengulangan). Penulis "Ibrahim Fallah" hanya dari halaman penulis Noormags — **belum terverifikasi**. Judulnya menunjukkan pragmatik fonetik, bukan cincin. Dicatat sebagai jejak, bukan pembanding.

**Lainnya (bukan cincin):** artikel terjemahan struktur sumpah (QS 68/69/74/77/86/36, SID.ir) — terjemahan, bukan cincin; tesis S1 UIN Purwokerto tentang muḥassināt lafẓiyyah QS 77 (balaghah + pengajaran) — bukan cincin; Jumaa & al-Saadoun (putaran 2) tetap pembanding tanasub terkuat.

### 4.3 MursalatHO (QS 77, paralel HO) — TIDAK DITEMUKAN sumber paralel baru

Tidak ada sumber paralel baru. Pembanding yang sama dengan §4.2 (Rahiminejad 2019; al-Mansouri 2023; Zare Zardini 2021) — semuanya stilistika/tafsir ayat, tanpa klaim paralel dan tanpa pembagian enam segmen HO. Islahi + QA tetap hanya berhimpit batas (putaran 2), tanpa klaim paralel dari sumber mana pun.

### 4.4 Naba' (QS 78) — TIDAK DITEMUKAN kandidat; 5 pembanding baru (abstrak/metadata)

**Pembanding baru 1 — Bazgari & Teymouri (kohesi Halliday; abstrak saja).**
- (Nama penulis lengkap belum terverifikasi dari cuplikan — tercatat sebagai "Bazgari/Teymouri 2023" di putaran 2 §4.2 sebagai karya terkait yang disitir Nazari & Zarei.) "تحلیل مؤلفه های انسجام در سوره نبأ بر اساس الگوی فرا نقش متنی هالیدی" (Analysis of Cohesion Components in Surah al-Naba' Based on Halliday's Textual Metafunction Model), *Stylistic Studies of the Holy Quran* 8(2) (پیاپی 15), Autumn–Winter 1403, hlm. 98–117.
- Abstrak (terbaca via ensani.ir): wacana QS 78 sebagai dialog tanya-jawab; faktor kohesi leksikal/gramatikal, pengulangan berbobot tertinggi — **kohesi, bukan cincin; tanpa pembagian segmen makro**. Teks penuh belum dibaca.
- **Penilaian P-01:** bukan kandidat.

**Pembanding baru 2 — Artikel semiotik tensif QS 78, 2019 (metadata saja).**
- "Semiotic analysis of Surah Naba" (analisis semiotik pola tensi wacana QS 78 — pola intensite/extensite, tiga pola هم‌پیوندی: meningkat, menanjak, menurun), jurnal 2019, vol. 11, issue 30, hlm. 119–148 (SID.ir). Abstrak Inggris + Persia terbaca sebagian dari hasil pencarian: *"This article seeks to provide a semiotic analysis of Surah Naba, because the system and general STRUCTURE of the Surah and the relations between its signs and the discourse of Surah are meaningful…"* — **semiotika wacana, bukan cincin**. Penulis dan judul Persia lengkap **belum terverifikasi** dari cuplikan. Teks penuh belum dibaca.
- **Penilaian P-01:** bukan kandidat.

**Pembanding baru 3 — Karimi Bonadkooki & Fazeli 2022 (Neuwirth sekunder; metadata saja).**
- Mahmoud Karimi Bonadkooki & Mohammad-Taqi Fazeli, "An Analysis of Angelika Neuwirth's View on the Structure of the Quran" (تحلیل دیدگاه آنگلیکا نویورت در باب ساختار قرآن), *Bi-Quarterly Scientific of the Qur'an and Orientalists* (قرآن‌پژوهی خاورشناسان) 17(32), Spring–Summer 2022, hlm. 177–208 (SID.ir, PDF `sid.ir/fileserver/jf/5930-478459-x-1946956.pdf` — tautan tercatat, isi belum dibaca).
- Abstrak (terbaca): analisis-kritis atas pandangan Neuwirth tentang struktur Qur'an secara umum (surah Makki terstruktur; Madani tanpa keteraturan internal) — diambil dari disertasi doktoral "Criticism of Orientalists' Views on the Structure of the Quran with an Emphasis on Neuwirth's Views" (Universitas Internasional al-Mustafa, dipertahankan 2021/2022). **Sekunder atas Neuwirth; bukan skema QS 78 dari penulis sendiri.** Apakah artikel ini membahas pembagian QS 78 Neuwirth secara spesifik **belum terverifikasi** (teks penuh belum dibaca).
- **Penilaian P-01:** bukan kandidat (sekunder, belum dibaca penuh).

**Pembanding baru 4 — DOAJ: Analisis wacana semiotik QS 78 via pola tekanan, 2019 (abstrak saja).**
- "A Semiotic Discourse Analysis of Surat Al-Naba' Via Stress Patterns", *Zabanpazhuhi* (Journal of Language Research, Universitas Alzahra), 2019 (DOAJ, `jlr.alzahra.ac.ir/article_3006_...`). Abstrak (terbaca via DOAJ): lapisan teks dan makna multidimensi; semiotika — **bukan cincin**. Teks penuh belum dibaca.
- **Penilaian P-01:** bukan kandidat.

**Pembanding baru 5 — DOAJ: Munasabah Darraz QS 78, 2018 (abstrak saja).**
- "MUNASABAH AYAT DALAM SURAT AN-NABA' (Analisis Metodologi Penafsiran Abdullah Darraz…)", *An-Nida'* (UIN Suska), 2018 (DOAJ, `ejournal.uin-suska.ac.id/index.php/Anida/article/view/4648`). Abstrak (terbaca via DOAJ): munasabah ayat menurut Darraz (*al-Naba' al-'Azhim*) — **munasabah, bukan cincin**. Teks penuh belum dibaca.
- **Penilaian P-01:** bukan kandidat.

**Lainnya (bukan cincin):** artikel lapisan stilistika QS 78 (sintaktis/fonetik/leksikal, SID.ir) — bukan cincin; tafsir komparatif QS 78:20 (ẓāhirī vs 'irfānī, Noormags) — satu ayat saja; Nazari & Zarei 2026 tetap pembanding kohesi terkuat (putaran 2, dibaca penuh); Robinson 2003 Bab 8 + Neuwirth tetap belum terbaca (jalur ILL — TIDAK dikejar).

### 4.5 'Abasa (QS 80) — TIDAK DITEMUKAN kandidat; 1 pembanding baru DIBACA PENUH

**Pembanding baru (dibaca penuh) — Humayrani & Zarei-Far 2025: empat wacana, batas cocok persis dengan segmen luar cincin HO.**
- Mansour Homirany & Ebrahim Zareifar, "A Semio-Semantic Analysis of Discourse in Blessed Surah ʿAbasa (Qur'an 80)" (تحلیل نشانه-معناشناختی گفتمان سوره عبس), *Journal of Stylistics Studies of the Holy Quran* (مطالعات سبک شناختی قرآن کریم) 9(1) (پیاپی 16), Spring–Summer 1404 (2025), hlm. 144–163. Artikel ilmiah-penelitian (research article). PDF gratis diunduh dari ensani.ir (`ensani.ir/fa/article/download/620426`, 476 KB), dibaca + di-grep (1.127 baris pdftotext). Versi Noormags (`view/ar/articlepage/2324827`) TERKUNCI (butuh login/langganan) — akses gratis diperoleh lewat ensani.ir.
- **Skema verbatim (dari teks PDF):** surah dibagi menjadi empat گفتمان (wacana):
  - گفتمان اول: آیات 1–10 — *"گفته‌پرداز در مقدمه و مبدأ گفتمان (آیات 10-1) … با دو شخصیت کنشگر یعنی کسانی که … احساس بی نیازی و تکبر دارند و کسی که استقبال کننده و جستجوگر حقیقت است"*
  - گفتمان دوم: آیات 11–16 — *"در گفتمان دوم (آیات 16-11) گفته‌پرداز با ستودن شرافت و بلندمرتبگی کلام الهی، بر ذکر بودن قرآن برای افرادی که شایستگی و لیاقت دارند، تأکید می‌نماید"*
  - گفتمان سوم: آیات 17–32 — *"در گفتمان سوم (آیات 32-17) به ناسپاسی و نیاز شدید انسان به پروردگار از ابتدای آفرینش تا روز رستاخیز اشاره شده"*
  - گفتمان چهارم: آیات 33–42 — *"در گفتمان چهارم سوره (آیات 42-33)، گفته‌پرداز ضمن ترسیم میدانی از حشر در قیامت … به دو گروه انسانهای خوشحال و غم‌گرفته اشاره می‌کند"*
  - Penegasan: *"در ساختمان سوره چهار گفتمان به وضوح برجسته شد که با وجود مضامین متفاوت حاوی پیام واحدی است"* — dengan sitasi Ibn Ashur (30/102) dan Darwaza (2/121) untuk pembagian empat bagian ini.
- **Perbandingan vs cincin HO** (A 1–10 / B 11–16 / C 17–23 / C′ 24–32 / B′ 33–37 / A′ 38–42):
  - D1 1–10 = A **COCOK PERSIS**; D2 11–16 = B **COCOK PERSIS**; D3 17–32 = C+C′ (gabungan); D4 33–42 = B′+A′ (gabungan).
  - Jadi keempat batas luar wacana (10|11, 16|17, 32|33) berhimpit persis dengan batas cincin HO; belahan internal C|C′ (23|24) dan B′|A′ (37|38) TIDAK dibuat — artikel ini tidak membelah D3/D4.
  - Grep "حلقه" (ring) = **0 kemunculan** di seluruh PDF. Tidak ada klaim cermin/cincin/pencerminan; metodenya semiotika-semantik wacana (Greimas; sistem konatif/emosional), bukan analisis struktur simetris.
  - Nilai tambah: pembagian 4 bagian ini diatribusikan penulis kepada Ibn Ashur dan Darwaza — atestasi klasik atas pembagian tersebut (bukan atas cincin).
- **Penilaian P-01/§9A 39:** artikel peer-review (jurnal ilmiah-penelitian), dibaca penuh — TETAPI tidak mengklaim cincin; **BUKAN kandidat validasi**. Nilai: pembanding terkuat baru untuk QS 80 dari sisi ilmiah — ia mengonfirmasi keempat batas luar cincin HO sebagai batas wacana nyata (sekuensial), sejajar dengan Neuwirth I 1–16 / II 17–32 / III 33–42 (yang menggabungkan A+B) dan Islahi 5 bagian (putaran 2). Bedanya dari Neuwirth: D1/D2 memisahkan 1–10 dari 11–16, persis seperti A/B cincin HO.
- **Akses:** teks penuh gratis dan bisa dibaca (PDF ensani.ir, tautan di atas). Caveat: PDF dari ensani.ir (portal agregator Iran) — bukan situs jurnal langsung; edisi jurnal terverifikasi dari halaman judul PDF itu sendiri (ISSN cetak 2645-5714, online 2676-6035).

**Pembanding lain dari kueri basis data (QS 80, bukan cincin, abstrak/metadata saja):**
- Jarfi & Mohammadian, "بررسی سوره عبس از دیدگاه سبک‌شناسی گفتمانی میشل فوکو" (QS 80 dari sudut stilistika wacana Foucault), *Faslnameh Pazhuhesh-haye Adabi-Qur'ani*, 2013 — stilistika wacana, bukan cincin (teks penuh via ensani.ir belum dibaca; hanya abstrak).
- Hadian Rasnani 2025, kritik terjemahan Qur'an (ayat awal QS 80 + ayat tathir + ayat ikmal) — konteks/siyaq, bukan cincin.
- Soltani Renani 2019, "تحلیل و نقد تأثیر مبانی کلامی در تفسیر قرآن" (Sayyid Murtada atas ayat-ayat awal QS 80), *Tahqiqat-e Ulum-e Qur'an va Hadith* 16(3), hlm. 71–98 — teologi/kalam, bukan cincin (juga muncul di Magiran + SID.ir).
- Mosalla-Nejad, Fallahi & Moridi (Magiran): teknik persuasi dalam QS 75/56/88/78/80 — persuasi, bukan cincin.
- Zariwand dkk. 2022 (Magiran): mitologi Barthes atas QS 79/80/91/95 — semiotika mitos, bukan cincin.
- IslamicNeekah 2023 (cermin 6/6 identik, populer, tidak independen) tetap satu-satunya klaim cermin yang cocok persis (putaran 2).

---

## 5. Jalur yang dicoba per basis data

| # | Basis data | Cara kueri | Hasil untuk 5 model Tim C |
|---|---|---|---|
| 1 | **CORE** | site:core.ac.uk ×4 surah (Inggris) + coba buka antarmuka native | Tangensial saja (QS 44:4 dalam artikel takdir; QS 78 jar-majrur Juz 30; QS 80 nilai pendidikan 1–10). Antarmuka native `core.ac.uk/search` **403 — ditolak akses, tidak dapat dipakai**. |
| 2 | **BASE** | site:base-search.net ×4 + coba buka antarmuka native | site: = 0 hasil untuk keempat surah. Antarmuka native **diblokir Anubis bot-check ("Access Denied")**. |
| 3 | **OpenAlex** | API, 8 kueri | **GAGAL — rate limit:** *"Rate limit exceeded… free daily budget shared by everyone on your network's IP address… $0 remaining; resets at midnight UTC."* Kueri web pengganti (openalex.org) hanya memunculkan situs audio/tafsir, bukan catatan OpenAlex. |
| 4 | **Semantic Scholar** | API, 8 kueri + site:semanticscholar.org | **GAGAL — API 429** *"Too Many Requests."* site: = 0 hasil. |
| 5 | **DOAJ** | API, 8 kueri | Berfungsi. Total catatan: QS 44 = 2 (tidak relevan); QS 77 = 0; QS 78 = 2 (semiotik pola tekanan 2019; munasabah Darraz 2018 — keduanya pembanding abstrak, §4.4); QS 80 = 0. |
| 6 | **JSTOR open** | site:jstor.org ×4 + coba pencarian native | site: = 0 hasil. Pencarian native **406 — ditolak upstream**. Tidak ada temuan baru (putaran 2 sudah mencatat JSTOR hanya punya SRA QS 73 + ring-theory QS 91). |
| 7 | **Brill OA** | site:brill.com (gabungan 4 surah) | 0 hasil. |
| 8 | **De Gruyter OA** | site:degruyter.com (gabungan 4 surah) | Hanya 2 bab buku NYU Press 2020 (DOI 10.18574/nyu/9781479869275.003.0039 dan …0059) yang indeks surahnya mencantumkan QS 44/77/78/80 (hlm. 501/602/605/609) — **"Unlicensed — Requires Authentication", bukan OA**; judul buku dan isi bab **belum terverifikasi**; bukan klaim cincin. Qur'an Seminar Commentary (OA, QS 36) sudah dipakai putaran 2. |
| 9 | **DART-Europe** | site:dart-europe.org ×2 + kueri web umum | site: = 0 hasil. Kueri umum hanya memunculkan kembali tesis UIN QS 77 (rute terlarang — tidak dipakai). |
| 10 | **NDLTD** | site:search.ndltd.org ×2 + kueri web umum | site: = 0 hasil. Kueri umum hanya situs tafsir/teks (bukan tesis). |
| 11 | **ORA Oxford** | site:ora.ox.ac.uk (gabungan 4 surah) | Hanya 1 tesis: "Topics in the syntax of Qur'ānic Arabic" (sintaksis — `ora.ox.ac.uk/objects/uuid:2727d926-…`) — bukan struktur surah, bukan cincin. |
| 12 | **Cambridge Apollo** | site:repository.cam.ac.uk (gabungan 4 surah) | 0 hasil. |
| 13 | **ProQuest open** | site:search.proquest.com + kueri web umum | site: = 0 hasil. Kueri umum hanya memunculkan item yang sudah dikenal putaran 2 (artikel morfologi QS 80; QA Abasa) — tidak ada tesis/disertasi baru. |
| 14 | **Magiran** | site:magiran.com ×4 (Persia) | QS 44: hanya kata "dukhan" (asap, QS 41:11). QS 77: hanya sebutan kata "مرسلات" dalam artikel semantik "rih" + artikel repetisi QS 11. QS 78: 0 hasil. QS 80: artikel Barthes (QS 79/80/91/95), Sayyid Murtada (QS 80:1–10), persuasi (QS 75/56/88/78/80) — **tidak satu pun cincin**. |
| 15 | **Noormags** | site:noormags.ir ×4 (Persia) | QS 44: fonetik/hengargari Zukhruf & Dukhan, tafsir 44:29, Laylat al-Qadr — bukan cincin. QS 77: pragmatik fonetik (metadata saja, halaman gagal dimuat — §4.2). QS 78: tafsir QS 78:20 saja. QS 80: Humayrani & Zarei-Far 2025 (halaman terkunci login; teks penuh diperoleh via ensani.ir — §4.5) + kritik terjemahan + tafsir 80:15–16. |
| 16 | **ensani.ir** | site:ensani.ir ×4 (Persia) | QS 44: Mirhoseini dkk. 2025 — dibaca penuh, bukan cincin (§4.1). QS 77: Rahiminejad 2019 + Zare Zardini 2021 (abstrak — §4.2). QS 78: Nazari & Zarei 2026 (putaran 2) + Bazgari & Teymouri (abstrak — §4.4). QS 80: Humayrani & Zarei-Far 2025 — dibaca penuh (§4.5) + Jarfi & Mohammadian + Hadian Rasnani (abstrak). |
| 17 | **SID.ir** | site:sid.ir ×4 (Persia) | QS 44: analisis fonetik Zukhruf & Dukhan (2022) + artikel ḥurūf muqaṭṭaʿah — bukan cincin. QS 77: artikel terjemahan sumpah (QS 68/69/74/77/86/36) — bukan cincin. QS 78: Karimi & Fazeli 2022 (Neuwirth sekunder) + semiotik tensif 2019 + lapisan stilistika QS 78 — bukan cincin. QS 80: artikel Sayyid Murtada (teologi) — bukan cincin. |

Catatan: tugas menyebut 16 basis data; tabel di atas memuat 17 baris karena Brill dan De Gruyter dihitung terpisah (keduanya disebut dalam tugas sebagai "Brill/De Gruyter OA").

---

## 6. Temuan lintas model

1. **QS 80 kini punya pembanding ilmiah baru yang dibaca penuh** (Humayrani & Zarei-Far 2025): 4 wacana dengan batas luar yang berhimpit persis dengan cincin HO. Ini pembanding batas terkuat untuk QS 80 setelah Islahi (putaran 2) — tetapi tetap sekuensial, bukan saksi cincin.
2. **Pola yang sama seperti putaran 2:** artikel-artikel Persia/Arab tentang keempat surah ini didominasi stilistika level kata/bunyi, kohesi, semiotika wacana, dan tafsir ayat — bukan analisis struktur makro simetris. Tidak satu pun dari 16 basis data menghasilkan klaim "cincin/cermin" untuk QS 44/77/78/80 selain yang sudah dikenal putaran 2 (Dye & Azaiez parsial QS 44; IslamicNeekah populer QS 80).
3. **QS 78 paling banyak pembanding kohesi baru** (5 item), semuanya non-cincin — memperkuat gambaran bahwa literatur QS 78 membahas kohesi/koherensi, bukan cincin; bersama tripartit Robinson + Neuwirth (putaran 2), arah bukti tetap melawan cincin HO.
4. **QS 77 tetap paling miskin pembanding struktural:** yang baru hanya stilistika dan tafsir 6 ayat awal; satu-satunya klaim cincin 7 segmen yang diketahui tetap tesis UIN 2025 (rute terpisah, tidak dipakai).

---

## 7. Tindak lanjut yang disarankan (untuk koordinator / parent — bukan keputusan)

1. **Humayrani & Zarei-Far 2025 (QS 80)** — putusan lab: apakah pembanding 4-wacana ini dicatat di modelNote `abasa` sebagai pembanding ilmiah (batas luar cocok persis, sekuensial), sejajar dengan Neuwirth dan Islahi.
2. **Karimi & Fazeli 2022 (QS 78, Neuwirth sekunder)** — bila dibaca penuh, periksa apakah artikel ini membahas pembagian QS 78 Neuwirth secara spesifik; bila ya, ia memperkuat/mengoreksi atribusi modelNote `naba` dari sumber sekunder.
3. **Bazgari & Teymouri (QS 78, kohesi Halliday)** — teks penuh belum dibaca; bila dibaca, periksa apakah ada pembagian segmen (kemungkinan besar tidak, sesuai abstrak).
4. **Teks penuh Tounani 2025 (QS 80)** — tetap terbuka dari putaran 2 (ASJP); kueri basis data ini tidak menemukannya.
5. **Robinson 2003 Bab 8 (QS 78) + Neuwirth 2011/2022 teks penuh** — tetap jalur ILL; tidak berubah dari putaran 2.
6. **API OpenAlex / Semantic Scholar** — keduanya kehabisan kuota gratis IP bersama pada 2026-12-10 (reset tengah malam UTC). Kueri ulang API ini paling cepat besok, atau dengan API key sendiri (gratis, per petunjuk OpenAlex). Nilai tambah diragukan: kueri web pengganti tidak memunculkan catatan relevan yang terlewat.

---

## 8. Tautan (verbatim, hanya yang terverifikasi dari hasil tool)

- Humayrani & Zarei-Far 2025, QS 80 (PDF gratis, dibaca penuh): `https://ensani.ir/fa/article/620426/%D8%AA%D8%AD%D9%84%DB%8C%D9%84-%D9%86%D8%B4%D8%A7%D9%86%D9%87-%D9%85%D8%B9%D9%86%D8%A7%D8%B4%D9%86%D8%A7%D8%AE%D8%AA%DB%8C-%DA%AF%D9%81%D8%AA%D9%85%D8%A7%D9%86-%D8%B3%D9%88%D8%B1%D9%87-%D8%B9%D8%A8%D8%B3` (unduhan PDF: `https://ensani.ir/fa/article/download/620426`)
- Humayrani & Zarei-Far 2025, QS 80 (Noormags, terkunci login): `https://www.noormags.ir/view/ar/articlepage/2324827/%D8%AA%D8%AD%D9%84%DB%8C%D9%84-%D9%86%D8%B4%D8%A7%D9%86%D9%87-%D9%85%D8%B9%D9%86%D8%A7%D8%B4%D9%86%D8%A7%D8%AE%D8%AA%DB%8C-%DA%AF%D9%81%D8%AA%D9%85%D8%A7%D9%86-%D8%B3%D9%88%D8%B1%D9%87-%D8%B9%D8%A8%D8%B3`
- Mirhoseini dkk. 2025, QS 44 (PDF gratis, dibaca penuh): `http://ensani.ir/fa/article/download/639420`
- Bazgari & Teymouri, QS 78 (abstrak ensani.ir): `https://ensani.ir/fa/article/field/3363/%D8%AD%D9%88%D8%B2%D9%87-%D9%87%D8%A7%DB%8C-%D8%AA%D8%AE%D8%B5%D8%B5%DB%8C?page=2642&ArticleSearch%5BsortBy%5D=date` (halaman bidang; artikel termuat di dalamnya)
- Nazari & Zarei 2026, QS 78 (ensani.ir): `https://ensani.ir/fa/article/download/648673`
- Karimi & Fazeli 2022, Neuwirth (SID.ir, PDF belum dibaca): `https://sid.ir/fileserver/jf/5930-478459-x-1946956.pdf`
- al-Mansouri 2023, QS 77 (ASJP, abstrak): `https://asjp.cerist.dz/en/article/212993`
- Rahiminejad 2019, QS 77 (indeks penulis jurnal): `https://style.quran.ac.ir/author.index?vol=0`
- DOAJ QS 78 semiotik pola tekanan 2019: `https://jlr.alzahra.ac.ir/article_3006_d58dcae4445301a132759fe48ec56ac4.pdf`
- DOAJ QS 78 munasabah Darraz 2018: `https://ejournal.uin-suska.ac.id/index.php/Anida/article/view/4648`
- ORA Oxford, tesis sintaksis Qur'an: `https://ora.ox.ac.uk/objects/uuid:2727d926-027f-4000-81a6-5f7727a95711`
- De Gruyter, buku NYU Press 2020 (terkunci, bukan OA): `https://www.degruyter.com/document/doi/10.18574/nyu/9781479869275.003.0039/xml`
- Tesis UIN QS 77 (DIKECUALIKAN, hanya keberadaan): `https://digilib.uin-suka.ac.id/id/eprint/73241/`

## 9. Catatan kejujuran / batasan

- **Dibaca penuh (teks penuh gratis):** Humayrani & Zarei-Far 2025 (QS 80, PDF ensani.ir, 1.127 baris, grep "حلقه" = 0); Mirhoseini dkk. 2025 (QS 44, PDF ensani.ir, 1.009 baris, grep cincin/cermin = 0 klaim struktural).
- **Hanya abstrak/metadata:** Rahiminejad 2019; al-Mansouri 2023; Zare Zardini 2021; Bazgari & Teymouri; artikel semiotik tensif QS 78 2019; Karimi & Fazeli 2022; DOAJ QS 78 (2 artikel); artikel fonetik/stilistika QS 44; artikel QS 80 (Jarfi & Mohammadian; Hadian Rasnani; Soltani Renani; Mosalla-Nejad dkk.; Zariwand dkk.); artikel terjemahan sumpah QS 77.
- **Tidak terverifikasi / tidak dapat diakses:** penulis + judul lengkap artikel semiotik tensif QS 78 2019; penulis artikel pragmatik fonetik QS 77 (Fallah — hanya dari halaman penulis Noormags); isi bab buku NYU Press 2020 di De Gruyter (terkunci); halaman Noormags 1164161 (gagal dimuat — tidak diulangi).
- **Basis data yang tidak dapat dikueri lewat API/antarmuka native pada putaran ini:** OpenAlex API (rate limit kuota IP bersama habis), Semantic Scholar API (429), CORE native (403), BASE native (Anubis), JSTOR native (406). Untuk kelimanya, kueri diganti dengan pencarian site:/web — jadi "nihil" di sana berarti "tidak muncul lewat jalur yang dicoba", bukan bukti mutlak tidak ada catatannya.
- **Kueri site: tidak sempurna:** mesin pencari tidak mengindeks seluruh isi tiap basis data; sebuah artikel bisa ada di basis data tanpa muncul di hasil site:. Caveat ini berlaku terutama untuk CORE, BASE, JSTOR, ProQuest, DART-Europe, NDLTD, dan Apollo.
- **Tesis UIN QS 77:** muncul di hasil pencarian tetapi sengaja tidak dibuka isinya dan tidak dipakai, sesuai instruksi.
- **Tidak ada status model, standar, atau prototipe yang diubah dalam putaran ini.** Semua rekomendasi di §7 adalah putusan pengguna/koordinator.
- **Berkas sementara (di /tmp/timc-db, tidak perlu dipertahankan):** `abasa_humayrani.pdf/.txt`, `dukhan_discourse.pdf/.txt`, `abasa_ensani.html`, `oa_*.json` (rate-limit), `ss_*.json` (429), `doaj_*.json`, `q_api.sh`.

*— Laporan Tim C (kueri basis data sistematis), 2026-12-10. Riset saja; tanpa perubahan model, standar, atau prototipe.*
