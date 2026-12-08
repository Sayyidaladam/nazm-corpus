# Gelombang 10 — Tim B: Disambiguasi dossier QS 95 §3.4 + Usulan metode QS 55

**Status:** riset proposal-only — TANPA edit prototipe, TANPA edit dossier, TANPA push GitHub, TANPA email, TANPA Agent37.
**Mandat:** Gelombang 10, Tim B (koordinator).
**Baseline:** hero 200, hijau 135, DRAF 63, §9A terakhir 222.
**Sumber primer (dibaca ulang ronde ini):**
- `hidden_files/islahi-pdfs/_vol_9_sura_73_through_114.pdf` (QS 95, PDF hlm. 337–338; QS 92/93/94 untuk silang)
- `hidden_files/islahi-pdfs/_vol_8_sura_52_through_72.pdf` (QS 55, PDF hlm. 105–134; QS 56 hlm. 135–137; QS 57 hlm. 167–168; QS 12 di Vol. 4 untuk preseden)
- `hidden_files/ekstraksi-islahi-pair-list.md` (§3.4, §5, §6)
- `hidden_files/validasi-otomatis-gelombang9-2026-12-02.md` (§5.4, §5.5, §5.6, §6)
- `hidden_files/validasi-otomatis-gelombang9-tim-D-sapu-islahi.md` (§4, D4)
- `hidden_files/validasi-otomatis-gelombang8-2026-12-02.md` (§3) + `hidden_files/validasi-otomatis-gelombang8-tim-B-qs95-pasangan.md`
- `standar-korpus.md` (§9A 34, 137, 181–184, 188–189, 191, 193, 197, 205–206, 218–222)

---

## 1. QS 95 — usulan redaksi §3.4 dossier (editorial, BUKAN putusan status)

### 1.1 Verifikasi verbatim dari PDF (diulang ronde ini)

**Lokasi:** Vol. 9, QS 95 (Sūrah Tīn), halaman cetak 1 = **halaman PDF 337**, catatan kaki 1. Diekstrak ronde ini dengan `pdftotext -layout -f 337 -l 338` — hasil **identik** dengan kutipan Gelombang 8 Tim B.

**Kalimat teks utama yang diberi catatan kaki** (PDF hlm. 337):

> "Here it would be useful if readers take a look at my explanation of verses 92:5-7 and 94:5 of the last two paired-sūrahs.¹"

**Catatan kaki 1 — verbatim:**

> "There seems to be an obvious omission here. As per Iṣlāḥī's own scheme sūrahs 92 (Alam Nashraḥ) and 93 (Ḍuḥā) form a pair and not sūrahs 92 (Alam Nashraḥ) and 94 (Layl). (Translator)"

(Catatan teknis: `pdftotext` merender ḥ/ṣ sebagai artefak `∗` — "Is∗lāh∗ī's", "Nashrah∗", "D∗uh∗ā" — bacaan bersihnya seperti dikutip di atas; isi dan nomor tidak berubah.)

**Disambiguasi nama-vs-angka** (satu transposisi sistematis 92↔94 pada nomor, nama konsisten benar):

| Yang tertulis di catatan kaki | Yang benar |
|---|---|
| 92 (Alam Nashraḥ) | 92 = **Layl**; Alam Nashraḥ = **94** |
| 93 (Ḍuḥā) | 93 = Ḍuḥā — sudah benar |
| 94 (Layl) | 94 = **Alam Nashraḥ**; Layl = **92** |

**Dibaca menurut NAMA, maksud catatan kaki:** pasangan Islahi adalah **94+93 (Alam Nashraḥ + Ḍuḥā), BUKAN 94+92 (Alam Nashraḥ + Layl)**. Teks utama "verses 92:5-7 and 94:5 of the last two paired-sūrahs" pun bermakna **93:5-7 dan 94:5** (92:5-7 dan 94:5 adalah ayat-ayat dari dua pasangan berurutan 91–92 dan 93–94; apakah rujukan itu seharusnya 93:5-7 hanya dapat dipastikan dari naskah Urdu — sudah DRAF sejak §9A 34).

**Silang tiga pernyataan eksplisit Islahi (volume yang sama, sudah dicatat Gelombang 8, tidak berubah):** QS 92 (PDF 313) "forms a pair with Sūrah Shams" → 91–92; QS 93 (PDF 322) "along with the succeeding one: Alam Nashraḥ form a pair" → 93–94; QS 94 (PDF 332) "along with Sūrah Ḍuḥā, the previous sūrah, forms a pair" → 93–94. **Tidak ada pernyataan Islahi yang memasangkan 92 dengan 93, atau 92 dengan 94.**

**Kesimpulan yang TIDAK berubah:** L1 (91–92 dan 93–94) TIDAK berubah; QS 95 tetap **LINK**. Frasa observasi Gelombang 7 ("pasangan Islahi adalah 92+93, bukan 92+94") adalah pembacaan harfiah atas ANGKA catatan kaki dan **tidak boleh diteruskan sebagai klaim**. Gelombang 9 §6 sudah menutup observasi ini "tanpa putusan"; yang diusulkan di sini hanyalah **perkuatan redaksi dossier** agar disambiguasi ini eksplisit dan tidak dapat dibaca terbalik lagi.

### 1.2 USULAN TEKS PENGGANTI §3.4 (butir QS 95)

Teks kini (dossier baris 107):

> - QS 95: catatan kaki penerjemah menandai slip penomoran: teks merujuk "verses 92:5-7 and 94:5 of the last two paired-sūrahs", padahal pasangan yang dimaksud adalah QS 93–94 (bukan 92+94). Catatan kaki: *"There seems to be an obvious omission here. As per Iṣlāḥī's own scheme sūrahs 92 (Alam Nashraḥ) and 93 (Ḍuḥā) form a pair and not sūrahs 92 (Alam Nashraḥ) and 94 (Layl)."* [sic — penomoran dalam catatan kaki itu sendiri rancu; intinya ada slip nomor dalam teks.]

**Teks pengganti yang diusulkan** (menggantikan butir itu seluruhnya):

> - QS 95: catatan kaki penerjemah (Vol. 9, PDF hlm. 337, cat. kaki 1) menandai slip penomoran pada rujukan teks utama "verses 92:5-7 and 94:5 of the last two paired-sūrahs". Catatan kaki verbatim: *"There seems to be an obvious omission here. As per Iṣlāḥī's own scheme sūrahs 92 (Alam Nashraḥ) and 93 (Ḍuḥā) form a pair and not sūrahs 92 (Alam Nashraḥ) and 94 (Layl)."* — **DIBACA MENURUT NAMA, bukan angka:** nomor-nomor di dalam catatan kaki itu sendiri tertukar secara sistematis (92↔94): Alam Nashraḥ = QS 94 (bukan 92), Layl = QS 92 (bukan 94); Ḍuḥā = QS 93 sudah benar. Jadi maksud catatan kaki: pasangan Islahi adalah **94+93 (Alam Nashraḥ + Ḍuḥā), BUKAN 94+92 (Alam Nashraḥ + Layl)**; teks utama pun bermakna **93:5-7 dan 94:5**. Pembacaan ini identik dengan L1 (91–92 dan 93–94; pasangan 93–94 dikonfirmasi dua sisi) dan **TIDAK mengubah L1; QS 95 tetap LINK**. Pembacaan harfiah atas angka ("pasangan 92+93, bukan 92+94", observasi Gelombang 7) bertentangan dengan tiga pernyataan eksplisit Islahi dan tidak diteruskan. Apakah rujukan ayat itu seharusnya 93:5-7 hanya dapat dipastikan dari naskah Urdu — DRAF sejak §9A 34.

### 1.3 Baris konsekuensial yang ikut diusulkan diubah

Dua baris lain di dossier yang sama memakai frasa yang menyesatkan — "pasangan 92/94" — padahal 92 dan 94 **bukan** pasangan (keduanya anggota dua pasangan berurutan). Diusulkan diubah seiring §3.4:

| Lokasi | Teks kini | Teks pengganti yang diusulkan |
|---|---|---|
| §5, baris 232 (ringkasan QS 95) | "QS 95: LINK (rujuk silang ke pasangan 92/94 + menunjuk ke QS 103; lihat §3.4 soal slip nomor)." | "QS 95: LINK (rujuk silang ke dua pasangan berurutan 91–92 dan 93–94 + menunjuk ke QS 103; lihat §3.4 soal slip nomor)." |
| §6 tabel, baris 480 (`\| 95 \| 9 \| 1 \| L \| …`) | "Rujuk silang pasangan 92/94; menunjuk QS 103; slip nomor (lihat §3.4)" | "Rujuk silang ke dua pasangan berurutan 91–92 dan 93–94; menunjuk QS 103; slip nomor (lihat §3.4)" |

Tidak ada baris lain di dossier yang menyebut QS 95 (grep: hanya baris 107, 232, 480). **Tidak ada butir §9A yang diperlukan** untuk perubahan editorial ini — ini bukan putusan status; L1, klasifikasi QS 95 (LINK), dan semua angka tidak berubah. Penerapan redaksi dilakukan oleh koordinator/parent setelah persetujuan, bukan oleh tim ini.

---

## 2. QS 55 — usulan metode (butuh putusan eksplisit pengguna)

### 2.1 Apa isi ketiga bagian itu (verifikasi ulang dari PDF)

**Sumber:** Saleem, Vol. 8, PDF hlm. 105–134 (md5 `c300d118d626a48b5a6f5fda1ff5106b`). Verifikasi ronde ini: `pdftotext -layout -f 105 -l 134` → kata **"Analysis" muncul 0×** di seluruh rentang (konfirmasi Gelombang 9 Tim D §4). Judul bagian tafsir terkonfirmasi pada posisinya:

- **Section I (Verses 1-30)** — PDF hlm. 110
- **Section II (Verses 31-45)** — PDF hlm. 122
- **Section III (Verses 46-78)** — PDF hlm. 126

Ubin: 30+15+33 = **78 = total Tanzil QS 55** ✓.

**Pendahuluan (hlm. 105–110):** "Tone of the Sūrah and its Relationship with the Previous one" (hlm. 105–106: nada Makki; ayat berulang *fa-bi-ayyi ālā'i rabbikumā tukadhdhibān* menjawab *fa-hal min muddakir* QS 54; "this subject is brought up in a new and unique way"), "Some Difficulties of this Sūrah" (hlm. 106–107: kata *ālā'* dan alamat ayat berulang kepada manusia dan jin), lalu **prosa koherensi** (hlm. 109–110, "The coherence in this sūrah is very evident…") yang menguraikan urutan topik **tanpa nomor ayat** — dan urutannya mengikuti persis ketiga bagian: Qur'an sebagai manifestasi rahmat → tanda-tanda langit-bumi → keadilan → rezeki dan hisab → penciptaan manusia/jin → Tuhan Timur dan Barat → harmoni unsur-unsur → hanya Allah yang kekal → semua berhajat kepada-Nya → **Hari Hisab pasti** → **surga muqarrabīn lalu surga aṣḥāb al-yamīn**.

**Isi ketiga bagian:**

| Bagian | Rentang | Isi (dari judul + intro bagian + tafsir) |
|---|---|---|
| I | 1–30 | Tanda-tanda penciptaan dan keadilan: Qur'an diajarkan (1–4), matahari-bulan-bintang-pohon (5–9), langit dan timbangan keadilan (7–9), bumi dan rezeki (10–12), penciptaan manusia dari tanah liat dan jin dari api (14–15), Tuhan dua Timur dan dua Barat (17), dua lautan dan harmoni (19–25), hanya Allah yang kekal (26–27), semua berhajat kepada-Nya (28–30). **Tanpa paragraf intro tersendiri** — langsung mengikuti prosa koherensi. |
| II | 31–45 | Hisab dan neraka. Intro 2 kalimat (hlm. 122): *"In the succeeding verses, the Day which people are being warned of is portrayed. The coherence and sequence in the discourse is obvious."* Tantangan kepada jin dan manusia (31–36), langit terbelah (37), pendosa dikenali dari tanda dan diseret ubun-ubun/kaki (39–41), Jahanam (43–45). |
| III | 46–78 | Dua surga. Intro (hlm. 126): *"After a mention of the fate of the criminals, the forthcoming verses mention the details of reward which the God-fearing will receive… verses 46-61 mention the details of the Paradise of the muqarrabīn… and the subsequent verses… the Paradise of the aṣḥāb al-yamīn."* Plus pernyataan pasangan ke QS 56 (lihat §2.5). |

**Apakah pengelompokan ini pembagian Islahi sendiri atau tata letak penerjemah?** Penilaian berimbang:

- **Yang mendukung "Islahi sendiri":** (1) Ketiga bagian berada di **tubuh tafsir** (masing-masing = "Text and Translation" + "Explanation"), BUKAN kelompok paragraf terjemahan — kelompok terjemahan yang lebih kecil ((1-4), (5-9), …) berada *di dalam* tiap bagian dan berbeda sistemnya. (2) Bagian II dan III dibuka dengan **paragraf intro bersuara Islahi** yang menjelaskan isi bagian dan tempatnya dalam urutan wacana — intro semacam itu adalah komentar penulis atas pembagian itu sendiri, bukan sekadar label layout. (3) **Prosa koherensi pendahuluan (hlm. 109–110) — yang tak diragukan lagi suara Islahi — membelok tepat pada kedua batas**: dari "semua berhajat kepada-Nya" (29–30) ke "Hari Hisab pasti" (31+), dan dari "dilempar ke Neraka" (43–45) ke "surga muqarrabīn lalu aṣḥāb al-yamīn" (46+). Dua saksi penulis yang independen (prosa + intro bagian) menunjuk pada tripartisi yang sama. (4) Batas-batasnya tajam secara tematik dan retoris (31 membuka tantangan *yā ma'shar al-jinn wa al-ins*; 46 membuka *wa li-man khāfa maqāma rabbihi jannatān*).
- **Yang menahan:** (1) Tidak ada judul "Analysis…" — pembagian ini tidak disajikan sebagai analisis struktur oleh penulis. (2) Apakah judul "Section I/II/III (Verses x-y)" mereproduksi pembagian seksi Urdu Islahi atau merupakan aparat editorial Saleem **tidak dapat dipastikan dari edisi Inggris saja** — naskah Urdu belum dibaca lab. (3) Artefak layout edisi ini: header berjalan "Verses: 46-78" sudah tercetak di hlm. 107–109, sebelum Section III dimulai (hlm. 126) — seperti kasus header "Sūrah Lahab" pada QS 110 (Gelombang 9 §5.6), edisi ini punya keanehan header; ini tidak memengaruhi rentang, tetapi mengingatkan bahwa aparat layout edisi ini tidak steril. (4) Sistem penomoran seksi tafsir di edisi ini terbukti cacat di tempat lain (QS 54 "Section III" dua kali; QS 30/42 judul "Section I" tak ditemukan; QS 6/7/8/37/41 penomoran ganda/terlewat — Gelombang 9 §6).

### 2.2 Preseden YANG MENDUKUNG

1. **`baqarahIslahi` (§9A 188, Gelombang 9 Tim A) — preseden terdekat.** Model sekuensial Islahi QS 2 (6 bagian: 1–39, 40–121, 122–162, 163–242, 243–283, 284–286) diturunkan **bukan dari Analysis**, melainkan dari "AN OVERVIEW OF THE CONTENTS OF THE SŪRAH" (Kayani, Vol. 1, PDF hlm. 35–38) — dan disetujui pengguna sebagai **TERVALIDASI (atribusi)**. Lab sudah pernah menerima pembagian non-Analysis sebagai sumber model, bila pembagian itu disajikan sebagai ringkasan isi oleh penulis sendiri. QS 55 lebih kuat dari sisi keterverifikasiannya (lapis teks dapat di-`grep`; Kayani hanya dibaca visual satu pembaca).
2. **Judul bagian tafsir sebagai saksi koreksi label — 5 kasus.** QS 23 (§9A 183: "Section II: Verses (12-22)"), QS 28 (§9A 184: "Section II: Verses (47-61)"), QS 11 (§9A 193: "Section III: Verses (100-123)"), QS 17 (§9A 197: "Section IV (Verses 22-39)"), QS 31 (§9A 206: "Section II: Verses (12-19)") — dalam kelimanya judul tafsir dipakai untuk memperbaiki label Analysis yang cacat (tumpang tindih/duplikat/menyisakan ayat). Judul tafsir tidak pernah menjadi satu-satunya sumber model, tetapi lab sudah berulang kali mempercayainya sebagai saksi primer yang andal atas batas ayat.
3. **Kesenjangan Kelompok VI Makki.** QS 52, 53, 54, 56 sudah punya model Islahi (Gelombang 9 D1–D4); QS 55 adalah satu-satunya surah Makki Kelompok VI (50–56) tanpa model Islahi — model ini menutup rantai itu.

### 2.3 Preseden YANG MENOLAK

1. **QS 12 — paralel langsung yang TIDAK menghasilkan model.** Verifikasi ronde ini dari Vol. 4 (`pdftotext -layout`, teks QS 12): "Analysis of Meanings" hanya prosa (tanpa rentang ayat), sedangkan judul tafsirnya **I (1-6), II (7-22), III (23-34), IV (35-53), V (54-101), VI (102-111) mengubin 111/111** — situasi yang sama persis dengan QS 55 — dan **tidak pernah diusulkan `yusufIslahi`**; kunci itu 0× di standar maupun prototipe; model QS 12 tetap cincin Qureshi (TERVALIDASI). Ini preseden terkuat di sisi menolak: metode Gelombang 6–9 secara sadar tidak menurunkan model dari judul tafsir.
2. **Larangan kelompok terjemahan (Gelombang 7 §4/§8.1; ditegaskan Gelombang 9 §5.5–§5.6).** Kelompok paragraf terjemahan dilarang eksplisit sebagai sumber model: QS 101 (1-3)/(4-5)/(6-11) mengubin 11 ayat tetapi **tidak** dipakai — "pengelompokan penerjemah, BUKAN pembagian Analysis Islahi". Catatan: larangan ini menyasar kelompok *terjemahan*, bukan judul *bagian tafsir*; keduanya berbeda sistem (kelompok terjemahan berada di dalam bagian tafsir), tetapi larangan ini menunjukkan kehati-hatian lab terhadap segala pembagian yang bukan Analysis.
3. **Sistem seksi tafsir ≠ sistem Analysis — terbukti divergen.** QS 30: tafsir III/IV memotong batas Analysis 4/5 (39/40 vs 45/46); QS 56 (Gelombang 9 D4): "Section I (Verses 1-56)" memotong Analysis bagian 5 di 56/57; QS 6: Analysis 136–144 terbelah di batas tafsir; QS 8: Analysis 27–29 dan 71–75 terbelah; QS 54: ay. 43–48 tanpa judul bagian tersendiri; QS 53: ay. 54–55 tanpa judul bagian tersendiri. Jadi seksi tafsir adalah sistem pembagian yang **berbeda dan kadang bertentangan** dengan Analysis — memakai salah satunya sebagai pengganti yang lain adalah langkah metode baru, bukan kelanjutan rutin.
4. **23 surah terblokir (Gelombang 7 §8.1; diverifikasi ulang Gelombang 9 §5.6).** Tidak satu pun diberi model dari prosa atau kelompok terjemahan; jalurnya dinyatakan eksplisit: "putusan eksplisit pengguna atas penurunan dari prosa/bagian tafsir (seperti lead QS 55 di §5.4) — bukan putusan tim ini".

### 2.4 Konsekuensi bila disetujui

- **Model baru:** `rahmanIslahi` — sekuensial, **BUKAN cincin**, `pivotIndex: -1`, tanpa pusat. Tiga segmen: (1) **1–30** tanda-tanda penciptaan, keadilan, dan rezeki; (2) **31–45** hari hisab dan neraka bagi pendusta; (3) **46–78** dua surga — muqarrabīn 46–61, aṣḥāb al-yamīn 62–78.
- **Tidak berubah:** model utama `rahman` (tripartit Farrin 2014, TERVALIDASI) tetap model utama QS 55; **`RING_FOR_SURAH[55]` tetap `rahman`** (Gelombang 9 Tim D §1/§4). Kunci `rahmanIslahi` kini 0× di standar maupun prototipe.
- **Angka (bila disetujui apa adanya):** hero 200 → **201**; hijau 135 → **136** (bila TERVALIDASI) atau DRAF 63 → **64** (bila DRAF). Tidak ada model lain yang berubah.
- **Status atribusi — rekomendasi tim: TERVALIDASI (atribusi), bukan DRAF.** Alasan: standar atribusi yang lab terapkan pada semua model Islahi lain adalah edisi Inggris Saleem sebagai saksi primer — ketiga judul bagian + intro bagian + prosa koherensi semuanya tercetak dalam edisi itu, dengan kualitas bukti yang sama seperti bagian Analysis (dan lebih baik dari `baqarahIslahi` yang hanya dibaca visual). Ketidakpastian soal Urdu berlaku sama untuk *semua* model Islahi dari Saleem; menandai QS 55 DRAF sementara 45+ model Islahi lain TERVALIDASI atas dasar edisi yang sama adalah tidak konsisten. "TERVALIDASI" di sini berarti **atribusi terverifikasi dari edisi primer, bukan kebenaran skema** — sesuai disiplin lab.
- **Terjemahan:** penanganannya diputuskan pada penerapan (tidak diasumsikan di sini): trans model live `rahman` adalah ringkasan per seksi Farrin, bukan terjemahan per ayat — bila irisannya tidak selaras dengan 1–30/31–45/46–78, terjemahan dibiarkan KOSONG mengikuti pola `qamarIslahi`/`ghashiyahIslahi`, pengisian menunggu verifikasi ke cetakan Kemenag 2019 / Saheeh International; **jangan mengarang terjemahan**.
- **Cakupan putusan (penting):** persetujuan ini berlaku **hanya untuk QS 55** dan TIDAK serta-merta mengotorisasi penurunan model dari judul tafsir untuk 22 surah terblokir lainnya (atau QS 12). Masing-masing memerlukan penilaian koroborasi sendiri — QS 55 punya koroborasi ganda (prosa + intro bagian) yang tidak otomatis ada di surah lain. Bila pengguna menginginkan perluasan metode, itu putusan terpisah dengan sapu ulang.

### 2.5 Konteks pasangan + TEMUAN BARU yang wajib dicatat (bukan putusan tim ini)

Konteks yang sudah dikenal (tidak berubah): **56–57 adalah pasangan eksplisit** — QS 57 (Vol. 8, PDF hlm. 167, diverifikasi ulang ronde ini): *"This sūrah is the counterpart of Sūrah al-Wāqi'ah, the previous sūrah"* (L1, §9A 142). **QS 55 berkait ke QS 54 lewat kesinambungan tematik, BUKAN pasangan** — QS 55 (PDF hlm. 105): ayat berulang *fa-bi-ayyi ālā'i rabbikumā tukadhdhibān* menjawab *fa-hal min muddakir* QS 54; subjek "dibahas dengan cara baru yang unik" (dossier §5/§6: QS 55 = LINK; QS 56 = GROUP-SUMMARY QS 50–55). Jangan dicampur.

**TEMUAN BARU (dari pembacaan QS 55 ronde ini — belum tercatat di dossier mana pun):** intro **Section III** QS 55 (Vol. 8, PDF hlm. 126) menyatakan:

> "The details of the difference of status between both these groups is mentioned in the next sūrah: Sūrah al-Wāqi'ah **which forms a pair with the current sūrah**."

Artinya, di **badan tafsir** (bukan blok pembuka), Islahi menyebut QS 56 (al-Wāqi'ah) "membentuk pasangan dengan surah ini" (QS 55) — sebuah saksi badan-teks untuk pasangan **55–56**. Dossier pasangan (yang membaca blok pembuka) tidak mencatat ini; L1 mencatat 55 = LINK, 56 = G (GROUP-SUMMARY), 57 = P dengan 56.

Tim ini **TIDAK memutuskan** status temuan ini — tetapi wajib melaporkannya, karena:
- (a) Metodologi dossier (§3.3 butir 3) sudah pernah memperlakukan saksi badan-teks "forms a pair with the current sūrah" sebagai penguat yang sah (kasus QS 16→17) — jadi temuan ini tidak dapat diabaikan begitu saja.
- (b) Bila dibaca harfiah, ia berkonflik dengan L1: QS 56 akan punya dua pasangan (55 dan 57). Pola "satu surah, dua pasangan" punya preseden (QS 107 menyatakan dua pasangan sekaligus: 105–106 dan 107–108), tetapi itu pengecualian eksplisit dari blok pembuka, bukan dari badan tafsir.
- (c) Pembacaan longgar juga mungkin: "pair" di sini dipakai untuk sekuel tematik yang komplementer (QS 56 memerinci perbedaan derajat dua golongan yang QS 55 sebutkan) — sejenis komplementaritas "singkat vs rinci / premis vs elaborasi" dalam taksonomi Mir — bukan pasangan struktural L1.
- (d) Temuan ini **tidak memengaruhi** penilaian metode §2.1–§2.4 (tiga bagian tafsir tetap berdiri sendiri sebagai sumber model); ia hanya memengaruhi lapisan pasangan dan memerlukan **putusan terpisah** oleh koordinator/pengguna: (i) catat sebagai pemakaian longgar "pair" tanpa perubahan L1, atau (ii) angkat sebagai saksi badan-teks untuk 55–56 dengan butir §9A tersendiri. Sampai putusan itu ada, **L1 tidak berubah**.

### 2.6 Rekomendasi Tim B (SATU, jelas)

**REKOMENDASIKAN DISETUJUI.** Pengguna memutuskan secara eksplisit bahwa tiga bagian tafsir Islahi sendiri (1–30 / 31–45 / 46–78) cukup sebagai sumber model sekuensial QS 55, dengan status **TERVALIDASI (atribusi)**.

Alasan penentu: pembagian ini bukan karangan lab — ia tercetak dalam edisi primer, mengubin 78 ayat secara eksak, dan **dikoroborasi dua kali oleh suara Islahi sendiri** (prosa koherensi pendahuluan yang membelok tepat pada 30/31 dan 45/46, plus intro Bagian II dan III yang menjelaskan isi dan urutan bagian). Itu melampaui ambang bukti yang sudah pengguna terima untuk `baqarahIslahi` (§9A 188, dari Overview non-Analysis). Preseden menolak terkuat (QS 12) melemah karena di sana koroborasi semacam ini tidak pernah diuji — metodenya saja yang belum diperluas — sedangkan divergensi seksi-tafsir vs Analysis (QS 30/56) tidak relevan di sini karena QS 55 tidak punya Analysis untuk didivergensikan, dan prosa justru meneguhkan batas-batasnya. Risiko metode baru dibatasi oleh cakupan eksplisit: hanya QS 55, bukan otorisasi umum.

### 2.7 Draf butir metode §9A (nomor placeholder — koordinator sintesis yang menetapkan)

> **§9A 22X. Model sekuensial Islahi baru `rahmanIslahi` QS 55 — TERVALIDASI (atribusi), BUKAN cincin (DIAJUKAN 2026-12-02; Gelombang 10 Tim B — menunggu putusan pengguna).** Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem), Vol. 8, PDF hlm. 105–134 — **tanpa bagian "Analysis"** (0 kemunculan "Analysis" di seluruh rentang, diverifikasi programatik); tiga judul bagian tafsir: Section I (Verses 1-30) (hlm. 110), Section II (Verses 31-45) (hlm. 122), Section III (Verses 46-78) (hlm. 126) — dibaca penuh 2026-12-02 dari PDF lokal (md5 `c300d118d626a48b5a6f5fda1ff5106b`). Tiga bagian: (1) 1–30 tanda-tanda penciptaan, keadilan, dan rezeki; (2) 31–45 hari hisab dan neraka bagi pendusta; (3) 46–78 dua surga (muqarrabīn 46–61, aṣḥāb al-yamīn 62–78). **Koroborasi penulis:** prosa koherensi pendahuluan (hlm. 109–110) membelok tepat pada kedua batas (dari "semua berhajat kepada-Nya" ke "Hari Hisab pasti"; dari "dilempar ke Neraka" ke "surga muqarrabīn lalu aṣḥāb al-yamīn"); intro Bagian II ("the Day which people are being warned of is portrayed. The coherence and sequence in the discourse is obvious") dan Bagian III (menamai pembagian 46–61 / 62–78) bersuara Islahi. **Preseden metode (baru):** ini model Islahi pertama yang diturunkan dari judul bagian tafsir, bukan dari bagian Analysis — disetujui pengguna secara eksplisit; preseden pendukung `baqarahIslahi` (§9A 188, dari Overview non-Analysis); preseden penahan QS 12 (enam judul tafsir I 1–6…VI 102–111 mengubin 111, tanpa `yusufIslahi`) dan larangan kelompok terjemahan (Gelombang 7 §4) dicatat dan dibedakan (judul bagian tafsir ≠ kelompok terjemahan). **Cakupan:** putusan ini hanya untuk QS 55; tidak mengotorisasi penurunan dari judul tafsir untuk surah terblokir lainnya. **Tidak berubah:** model `rahman` (tripartit Farrin 2014, TERVALIDASI) tetap model utama QS 55; RING_FOR_SURAH[55] tetap `rahman`. **Catatan hubungan:** QS 55 berkait ke QS 54 lewat kesinambungan tematik (ayat berulang menjawab *fa-hal min muddakir*), BUKAN pasangan; pasangan 56–57 tetap dari sisi QS 57. **Catatan temuan terpisah (bukan bagian putusan ini):** intro Section III QS 55 menyebut al-Wāqi'ah "forms a pair with the current sūrah" — saksi badan-teks untuk 55–56 yang belum diputuskan; L1 tidak berubah sampai ada putusan tersendiri. **Terjemahan:** KOSONG bila irisan dari model live `rahman` tidak selaras — pengisian menunggu verifikasi ke cetakan Kemenag 2019 / Saheeh International; jangan mengarang. **Penerapan prototipe (lapisan data):** blok RING_MODELS (setelah `rahman`, sebelum `waqiah` / `waqiahIslahi` bila sudah masuk) + entri MODEL_NAMES. **Caveat tombol/UI:** lihat kepala Gelombang 10 (alur terpisah, tidak disentuh). **Verifikasi pasca-penerapan (wajib):** kunci `rahmanIslahi` 1× per objek; tiling 3/3 (78 ayat); Arab 3/3 byte-identik Tanzil; `node --check` lolos; hero 200 → 201.

---

## 3. Yang TIDAK dilakukan (sesuai brief)

- Tidak ada edit prototipe; tidak ada edit dossier `ekstraksi-islahi-pair-list.md` (usulan §1.2–§1.3 hanya teks proposal di laporan ini); tanpa push GitHub; tanpa email; tanpa Agent37.
- Tidak menyentuh cacat tombol UI Islahi (§9A 142 — alur terpisah).
- Tidak menyentuh kerja main chat atau portal geometryqu.
- Tidak ada perubahan status apa pun: L1, QS 95 (LINK), QS 55 (`rahman` tetap model utama), dan semua angka (hero 200, hijau 135, DRAF 63) tidak berubah oleh laporan ini.
- Artefak layout edisi (header berjalan "Verses: 46-78" di hlm. 107–109 QS 55; artefak ligatur `∗` pada `pdftotext` QS 95) dicatat, tidak memengaruhi rentang atau kutipan.
