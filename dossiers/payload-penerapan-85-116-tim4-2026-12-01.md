# Payload Penerapan §9A 99–102, 110–111, 115–116 + Kontingen 114

**Tanggal penyusunan:** 2026-12-01 22:19 PST s.d. 2026-12-02 06:35 UTC (Tim 4, Gelombang 1 validasi otomatis).
**Status:** PAYLOAD — **belum diterapkan ke live**. Penerapan hanya sesudah persetujuan pengguna atas butir §9A terkait.
**Salinan live (BACA SAJA):** `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` (hero 117, 2.720.041 karakter pada salinan yang dibaca; `md5 5a251a72a2515038ba4e11c0ab73adde` saat penyusunan).
**Teks putusan otoritatif:** `hidden_files/validasi-otomatis-gelombang1-kelompok-B.md` §E1–E4 (99–102) dan `hidden_files/validasi-otomatis-gelombang1-2026-12-01.md` §3 (110, 111, 115, 116) + §3 butir 114.
**Pola penerapan:** §9A 70/81/82 — `mapStatus: "validated"` (atribusi) + sitasi + modelNote + tombol/MODEL_NAMES; segmen/`pivotIndex`/Arab/`RING_FOR_SURAH` TIDAK berubah; skema tetap DRAF.
**Jumlah penggantian:** 135 op (A: 108; B: 21; C: 6). Setiap op diuji pada salinan cermin di `/tmp/payload85-116/mirror.html` — lihat §6.

> **Cara membaca file ini.** Setiap op menampilkan **jangkar lama persis** (byte-exact dari live) dan **string baru persis**. Terapkan op demi op dengan pencarian string persis; JANGAN menebak, JANGAN memaksa bila jangkar tidak ditemukan 1×. Urutan penerapan yang aman: per model, urut sesuai nomor op di bawah (mapStatus → judul → source → modelNote → tombol → MODEL_NAMES).

## §0. Rekap

| Butir | Kunci | Surah | Jenis | Op |
|---:|---|---|---|---:|
| 99 | `adiyat` | QS 100 Al-'Adiyat | NAIKKAN ATRIBUSI | 18 |
| 100 | `takathur` | QS 102 At-Takatsur | NAIKKAN ATRIBUSI | 18 |
| 101 | `asr` | QS 103 Al-'Asr | NAIKKAN ATRIBUSI | 18 |
| 102 | `humazah` | QS 104 Al-Humazah | NAIKKAN ATRIBUSI | 18 |
| 110 | `alaqAsnawi` | QS 96 Al-'Alaq (varian Asnawi 2021) | NAIKKAN ATRIBUSI | 18 |
| 111 | `maryamAbdelHaleem` | QS 19 Maryam (varian Abdel Haleem 2020) | NAIKKAN ATRIBUSI | 18 |
| 115 | `muddaththirCuypers` | QS 74 Al-Muddaththir (Cuypers dkk. 2014, rinci) | PENYERAGAMAN LENCANA | 9 |
| 116 | `buruj` | QS 85 Al-Buruj (utama Cuypers 2001) | PENYERAGAMAN LENCANA | 12 |
| 114 | `maryamCZ` | QS 19 Maryam (varian Cuypers & Zahniser 2024) | KONTINGEN — PERSEMPIT KLAIM (tetap DRAF) | 6 |

Dampak bila diterapkan seluruhnya: `mapStatus: "validated"` 24 → 32 (+8: 6 kenaikan atribusi + 2 penyeragaman lencana); hero tetap 117; kunci `RING_MODELS` tetap 117; `pivotIndex`/`pivotPair` dan jumlah segmen identik untuk semua 117 kunci.

## §1. Metode & konvensi

- **Jangkar diambil dari byte live**, bukan diketik ulang: judul/source/modelNote diekstrak per blok `RING_MODELS` (parser string-aware); tombol diekstrak dari HTML + tiga kamus I18N (id/en/ar); `MODEL_NAMES` diekstrak dari kamusnya. Setiap jangkar diverifikasi **tepat 1× di live sebelum diganti dan 0× sesudahnya** (kecuali op perpanjangan, lihat di bawah); string baru tepat 1× per lokasi sesudah diganti.
- **Op perpanjangan** (string baru mengandung jangkar lama sebagai awalan): tail-append modelNote (99–102, 111) dan perpanjangan ekor source (110, 111, 116). Untuk op ini uji yang berlaku: jangkar lama 1× sebelum, string baru 1× sesudah, jangkar lama tersisa tepat 1× dan hanya sebagai awalan string baru.
- **Apostrof polos:** file live memakai `'` polos di dalam string JS berpetik ganda (bukan `\'` — terverifikasi: 0 kemunculan `\'` di live; 19× `Al-'Adiyat` polos). String baru di payload ini juga memakai `'` polos dan TIDAK mengandung `"` ASCII maupun backslash, sehingga mentah = nilai di semua lokasi.
- **Arab / RLM:** karakter Arab disalin byte-identik dari live; RLM adalah karakter U+200F asli (2.452× di live), bukan sekuens escape `\u200f` (0× di live). String baru AR memakai RLM (ditandai `‏` tak kasatmata) mengikuti gaya AR live — sebelum token Latin (`AnIsl`, `IFAO`, `Persée`, `QURANICA`, `DOI`, `SOAS`, `JQS`, URL).
- **Gaya `mapStatus` mengikuti gaya blok:** blok JSON (`adiyat`, `takathur`, `asr`, `humazah`) memakai kunci berpetik `"mapStatus": "validated",`; blok tanpa petik memakai `mapStatus: "validated",`. Disisipkan sebagai baris pertama blok, sebelum `pivotIndex` (preseden `layl`/`alaqCuypers`).
- **Sufiks baku (pola §9A 81/82):** ID `(DRAF)` → `(TERVALIDASI atribusi; skema tetap DRAF)`; EN `(DRAFT)` → `(VALIDATED attribution; scheme stays DRAFT)`; AR `(مسودة)` → `(موثّقة النسبة؛ المخطط يبقى مسودة)`; `MODEL_NAMES` ID `(DRAF)` → `(TERVALIDASI atribusi)`. Untuk `buruj` sufiks lamanya berbeda (`(DRAF sebagai model; atribusi TERVALIDASI)` / `(DRAFT as a model; attribution VALIDATED)` / `(مسودة بوصفه نموذجًا؛ النسبة موثّقة)`) dan diganti ke sufiks baku yang sama.
- **Kalimat ekor modelNote** mengikuti pola `layl` (butir 82) / `alaqCuypers` (butir 81): `ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir N): <bukti>; skema tetap DRAF. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.` (EN/AR setara).
- **Tidak ada jangkar yang gagal ditemukan.** Semua 135 jangkar ditemukan tepat 1× di live. Tidak ada penghambat.

## §2. Bagian A — NAIKKAN ATRIBUSI (99–102, 110–111)

### Butir 99 — `adiyat` (QS 100 Al-'Adiyat) — NAIKKAN ATRIBUSI

- Ekstraksi live: `mapStatus` **kosong** (terverifikasi); "pivotIndex": -1, 2 segmen; judul/tombol/`MODEL_NAMES` berlabel (DRAF).
- Source live hanya sitasi pendek (`Cuypers, AnIsl 33 (1999) §…, hlm. …`) — diganti sitasi lengkap + metode baca + status (pola `layl`).

**99-adiyat-mapstatus** — `mapStatus` (RING_MODELS)

Jangkar lama (persis):
````
      adiyat: {
        "pivotIndex": -1,
````
String baru (persis):
````
      adiyat: {
        "mapStatus": "validated",
        "pivotIndex": -1,
````

**99-adiyat-title-id** — `title` (id)

Jangkar lama (persis):
````
Al-'Adiyat — Dua morceau: sumpah dan apodosis (Cuypers) (DRAF)
````
String baru (persis):
````
Al-'Adiyat — Dua morceau: sumpah dan apodosis (Cuypers) (TERVALIDASI atribusi; skema tetap DRAF)
````

**99-adiyat-title-en** — `title` (en)

Jangkar lama (persis):
````
Al-'Adiyat — Two parts: oath and apodosis (Cuypers) (DRAFT)
````
String baru (persis):
````
Al-'Adiyat — Two parts: oath and apodosis (Cuypers) (VALIDATED attribution; scheme stays DRAFT)
````

**99-adiyat-title-ar** — `title` (ar)

Jangkar lama (persis):
````
العاديات — جزآن: القسم وجوابه (كويبرس) (مسودة)
````
String baru (persis):
````
العاديات — جزآن: القسم وجوابه (كويبرس) (موثّقة النسبة؛ المخطط يبقى مسودة)
````

**99-adiyat-source-id** — `source` (id)

Jangkar lama (persis):
````
Cuypers, AnIsl 33 (1999) §1.2, hlm. 38–41
````
String baru (persis):
````
Michel Cuypers, «Structures rhétoriques des sourates 99 à 104», Annales islamologiques 33 (1999), hlm. 31–62 — §1.2 QS 100 (hlm. 38–41); dibaca penuh secara visual dari pindaian Persée (https://www.persee.fr/doc/anisl_0570-1716_1999_num_33_1_1234; IFAO: https://www.ifao.egnet.net/anisl/33/2 — PDF tanpa lapisan teks); atribusi TERVALIDASI (butir 99); skema DRAF
````

**99-adiyat-source-en** — `source` (en)

Jangkar lama (persis):
````
Cuypers, AnIsl 33 (1999) §1.2, pp. 38–41
````
String baru (persis):
````
Michel Cuypers, «Structures rhétoriques des sourates 99 à 104», Annales islamologiques 33 (1999), pp. 31–62 — §1.2 on QS 100 (pp. 38–41); read in full visually from the Persée scan (https://www.persee.fr/doc/anisl_0570-1716_1999_num_33_1_1234; IFAO: https://www.ifao.egnet.net/anisl/33/2 — PDF with no text layer); attribution VALIDATED (item 99); scheme DRAFT
````

**99-adiyat-source-ar** — `source` (ar)

Jangkar lama (persis):
````
كويبرس، AnIsl 33 (1999) §1.2، ص 38–41
````
String baru (persis):
````
ميشيل كويبرس، «Structures rhétoriques des sourates 99 à 104»، ‏Annales islamologiques ‏33 (1999)، ص 31–62 — §1.2 عن سورة 100 (ص 38–41)؛ مقروء كاملًا بصريًا من مسح ‏Persée (‏https://www.persee.fr/doc/anisl_0570-1716_1999_num_33_1_1234؛ ‏IFAO: ‏https://www.ifao.egnet.net/anisl/33/2 — ملف PDF بلا طبقة نصية)؛ النسبة موثّقة (البند 99)؛ والمخطط مسودة
````

**99-adiyat-note-status-id** — `modelNote` (status-id)

Jangkar lama (persis):
````
Skema artikel Prancis 1999 ini mungkin direvisi buku 2018 (hlm. 226) yang belum terbaca. Peringatan Sinai (2017) atas metode cincin berlaku. Status: DRAF.
````
String baru (persis):
````
Skema artikel Prancis 1999 ini mungkin direvisi buku 2018 (hlm. 226) yang belum terbaca. Peringatan Sinai (2017) atas metode cincin berlaku. Atribusi TERVALIDASI (butir 99); skema tetap DRAF.
````

**99-adiyat-note-status-en** — `modelNote` (status-en)

Jangkar lama (persis):
````
This 1999 French article's scheme may have been revised in the 2018 book (p. 226), which has not been read. Sinai's (2017) caution on ring method applies. Status: DRAF.
````
String baru (persis):
````
This 1999 French article's scheme may have been revised in the 2018 book (p. 226), which has not been read. Sinai's (2017) caution on ring method applies. Attribution VALIDATED (item 99); the scheme stays DRAFT.
````

**99-adiyat-note-status-ar** — `modelNote` (status-ar)

Jangkar lama (persis):
````
قد يكون مخطط المقال الفرنسي 1999 قد راجعه الكتاب 2018 (ص 226) الذي لم يُقرأ. ينطبق تحذير سيناي (2017) على منهج الحلقات. الحالة: مسودة.
````
String baru (persis):
````
قد يكون مخطط المقال الفرنسي 1999 قد راجعه الكتاب 2018 (ص 226) الذي لم يُقرأ. ينطبق تحذير سيناي (2017) على منهج الحلقات. النسبة موثّقة (البند 99)؛ والمخطط يبقى مسودة.
````

**99-adiyat-note-tail-id** — `modelNote` (tail-id)

Jangkar lama (persis):
````
de cincin berlaku. Atribusi TERVALIDASI (butir 99); skema tetap DRAF. Tingkat sekuensi (Cuypers §2, hlm. 52–61): QS 100 adalah pusat sub-sekuensi pertama 99–101 dalam skema dua sub-sekuensi paralel A-B-C / A′-B′-C′ = (99, 100, 101) / (102, 103, 104).
````
String baru (persis):
````
de cincin berlaku. Atribusi TERVALIDASI (butir 99); skema tetap DRAF. Tingkat sekuensi (Cuypers §2, hlm. 52–61): QS 100 adalah pusat sub-sekuensi pertama 99–101 dalam skema dua sub-sekuensi paralel A-B-C / A′-B′-C′ = (99, 100, 101) / (102, 103, 104). ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 99): Cuypers, AnIsl 33 (1999) §1.2, dibaca penuh secara visual dari pindaian Persée/IFAO (PDF artikel berupa pindaian tanpa lapisan teks) — «deux morceaux nettement distincts»: sumpah (1–5) dan apodosisnya (6–11); surah ini BUKAN cincin menurut Cuypers; skema tetap DRAF sebagai struktur sekuensial. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
````

**99-adiyat-note-tail-en** — `modelNote` (tail-en)

Jangkar lama (persis):
````
s. Attribution VALIDATED (item 99); the scheme stays DRAFT. Sequence level (Cuypers §2, pp. 52–61): QS 100 is the centre of the first sub-sequence 99–101 in the scheme of two parallel sub-sequences A-B-C / A′-B′-C′ = (99, 100, 101) / (102, 103, 104).
````
String baru (persis):
````
s. Attribution VALIDATED (item 99); the scheme stays DRAFT. Sequence level (Cuypers §2, pp. 52–61): QS 100 is the centre of the first sub-sequence 99–101 in the scheme of two parallel sub-sequences A-B-C / A′-B′-C′ = (99, 100, 101) / (102, 103, 104). ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 99): Cuypers, AnIsl 33 (1999) §1.2, read in full visually from the Persée/IFAO scan (the article PDF is a scan with no text layer) — “deux morceaux nettement distincts”: the oath (1–5) and its apodosis (6–11); this surah is NOT a ring according to Cuypers; the scheme stays DRAFT as a sequential structure. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
````

**99-adiyat-note-tail-ar** — `modelNote` (tail-ar)

Jangkar lama (persis):
````
ينطبق تحذير سيناي (2017) على منهج الحلقات. النسبة موثّقة (البند 99)؛ والمخطط يبقى مسودة. وعلى مستوى التسلسل (كويبرس §2، ص 52–61): سورة 100 مركز شبه التسلسل الأول 99–101 في مخطط شبهي تسلسل متوازيين A-B-C / A′-B′-C′ = ‏(99، 100، 101) / (102، 103، 104).
````
String baru (persis):
````
ينطبق تحذير سيناي (2017) على منهج الحلقات. النسبة موثّقة (البند 99)؛ والمخطط يبقى مسودة. وعلى مستوى التسلسل (كويبرس §2، ص 52–61): سورة 100 مركز شبه التسلسل الأول 99–101 في مخطط شبهي تسلسل متوازيين A-B-C / A′-B′-C′ = ‏(99، 100، 101) / (102، 103، 104). رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 99): كويبرس، ‏AnIsl 33 (1999) ‏§1.2، مقروء كاملًا بصريًا من مسح ‏Persée/‏IFAO (ملف PDF للمقال مسح بلا طبقة نصية) — «deux morceaux nettement distincts»: القسم (1–5) وجوابه (6–11)؛ وهذه السورة ليست حلقة عند كويبرس؛ والمخطط يبقى مسودة بوصفه بنية متتابعة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
````

**99-adiyat-btn-html** — `button` (html)

Jangkar lama (persis):
````
data-i18n="btnAdiyat">Al-'Adiyat (100) — dua morceau sekuensial Cuypers, BUKAN cincin (DRAF)</button>
````
String baru (persis):
````
data-i18n="btnAdiyat">Al-'Adiyat (100) — dua morceau sekuensial Cuypers, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)</button>
````

**99-adiyat-btn-id** — `button` (i18n-id)

Jangkar lama (persis):
````
btnAdiyat: "Al-'Adiyat (100) — dua morceau sekuensial Cuypers, BUKAN cincin (DRAF)"
````
String baru (persis):
````
btnAdiyat: "Al-'Adiyat (100) — dua morceau sekuensial Cuypers, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)"
````

**99-adiyat-btn-en** — `button` (i18n-en)

Jangkar lama (persis):
````
btnAdiyat: "Al-'Adiyat (100) — two sequential parts, Cuypers, NOT a ring (DRAFT)"
````
String baru (persis):
````
btnAdiyat: "Al-'Adiyat (100) — two sequential parts, Cuypers, NOT a ring (VALIDATED attribution; scheme stays DRAFT)"
````

**99-adiyat-btn-ar** — `button` (i18n-ar)

Jangkar lama (persis):
````
btnAdiyat: "العاديات (100) — جزآن متتابعان لكويبرس، ليست حلقة (مسودة)"
````
String baru (persis):
````
btnAdiyat: "العاديات (100) — جزآن متتابعان لكويبرس، ليست حلقة (موثّقة النسبة؛ المخطط يبقى مسودة)"
````

**99-adiyat-modelnames** — `MODEL_NAMES` (MODEL_NAMES)

Jangkar lama (persis):
````
adiyat:"Al-'Adiyat (100) — dua morceau Cuypers 1999 (DRAF)"
````
String baru (persis):
````
adiyat:"Al-'Adiyat (100) — dua morceau Cuypers 1999 (TERVALIDASI atribusi)"
````

### Butir 100 — `takathur` (QS 102 At-Takatsur) — NAIKKAN ATRIBUSI

- Ekstraksi live: `mapStatus` **kosong** (terverifikasi); "pivotIndex": -1, 3 segmen; judul/tombol/`MODEL_NAMES` berlabel (DRAF).
- Source live hanya sitasi pendek (`Cuypers, AnIsl 33 (1999) §…, hlm. …`) — diganti sitasi lengkap + metode baca + status (pola `layl`).

**100-takathur-mapstatus** — `mapStatus` (RING_MODELS)

Jangkar lama (persis):
````
      takathur: {
        "pivotIndex": -1,
````
String baru (persis):
````
      takathur: {
        "mapStatus": "validated",
        "pivotIndex": -1,
````

**100-takathur-title-id** — `title` (id)

Jangkar lama (persis):
````
At-Takasur — Tiga segmen linear: dakwaan, ancaman, ancaman dijelaskan (Cuypers) (DRAF)
````
String baru (persis):
````
At-Takasur — Tiga segmen linear: dakwaan, ancaman, ancaman dijelaskan (Cuypers) (TERVALIDASI atribusi; skema tetap DRAF)
````

**100-takathur-title-en** — `title` (en)

Jangkar lama (persis):
````
At-Takathur — Three linear segments: charge, threat, threat made explicit (Cuypers) (DRAFT)
````
String baru (persis):
````
At-Takathur — Three linear segments: charge, threat, threat made explicit (Cuypers) (VALIDATED attribution; scheme stays DRAFT)
````

**100-takathur-title-ar** — `title` (ar)

Jangkar lama (persis):
````
التكاثر — ثلاثة مقاطع خطية: الدعوى والوعيد وبيان الوعيد (كويبرس) (مسودة)
````
String baru (persis):
````
التكاثر — ثلاثة مقاطع خطية: الدعوى والوعيد وبيان الوعيد (كويبرس) (موثّقة النسبة؛ المخطط يبقى مسودة)
````

**100-takathur-source-id** — `source` (id)

Jangkar lama (persis):
````
Cuypers, AnIsl 33 (1999) §1.4, hlm. 45–47
````
String baru (persis):
````
Michel Cuypers, «Structures rhétoriques des sourates 99 à 104», Annales islamologiques 33 (1999), hlm. 31–62 — §1.4 QS 102 (hlm. 45–47); dibaca penuh secara visual dari pindaian Persée (https://www.persee.fr/doc/anisl_0570-1716_1999_num_33_1_1234; IFAO: https://www.ifao.egnet.net/anisl/33/2 — PDF tanpa lapisan teks); atribusi TERVALIDASI (butir 100); skema DRAF
````

**100-takathur-source-en** — `source` (en)

Jangkar lama (persis):
````
Cuypers, AnIsl 33 (1999) §1.4, pp. 45–47
````
String baru (persis):
````
Michel Cuypers, «Structures rhétoriques des sourates 99 à 104», Annales islamologiques 33 (1999), pp. 31–62 — §1.4 on QS 102 (pp. 45–47); read in full visually from the Persée scan (https://www.persee.fr/doc/anisl_0570-1716_1999_num_33_1_1234; IFAO: https://www.ifao.egnet.net/anisl/33/2 — PDF with no text layer); attribution VALIDATED (item 100); scheme DRAFT
````

**100-takathur-source-ar** — `source` (ar)

Jangkar lama (persis):
````
كويبرس، AnIsl 33 (1999) §1.4، ص 45–47
````
String baru (persis):
````
ميشيل كويبرس، «Structures rhétoriques des sourates 99 à 104»، ‏Annales islamologiques ‏33 (1999)، ص 31–62 — §1.4 عن سورة 102 (ص 45–47)؛ مقروء كاملًا بصريًا من مسح ‏Persée (‏https://www.persee.fr/doc/anisl_0570-1716_1999_num_33_1_1234؛ ‏IFAO: ‏https://www.ifao.egnet.net/anisl/33/2 — ملف PDF بلا طبقة نصية)؛ النسبة موثّقة (البند 100)؛ والمخطط مسودة
````

**100-takathur-note-status-id** — `modelNote` (status-id)

Jangkar lama (persis):
````
Skema artikel Prancis 1999 ini mungkin direvisi buku 2018 (hlm. 236) yang belum terbaca. Peringatan Sinai (2017) berlaku. Status: DRAF.
````
String baru (persis):
````
Skema artikel Prancis 1999 ini mungkin direvisi buku 2018 (hlm. 236) yang belum terbaca. Peringatan Sinai (2017) berlaku. Atribusi TERVALIDASI (butir 100); skema tetap DRAF.
````

**100-takathur-note-status-en** — `modelNote` (status-en)

Jangkar lama (persis):
````
This 1999 French article's scheme may have been revised in the 2018 book (p. 236), which has not been read. Sinai's (2017) caution applies. Status: DRAF.
````
String baru (persis):
````
This 1999 French article's scheme may have been revised in the 2018 book (p. 236), which has not been read. Sinai's (2017) caution applies. Attribution VALIDATED (item 100); the scheme stays DRAFT.
````

**100-takathur-note-status-ar** — `modelNote` (status-ar)

Jangkar lama (persis):
````
قد يكون مخطط المقال الفرنسي 1999 قد راجعه الكتاب 2018 (ص 236) الذي لم يُقرأ. ينطبق تحذير سيناي (2017). الحالة: مسودة.
````
String baru (persis):
````
قد يكون مخطط المقال الفرنسي 1999 قد راجعه الكتاب 2018 (ص 236) الذي لم يُقرأ. ينطبق تحذير سيناي (2017). النسبة موثّقة (البند 100)؛ والمخطط يبقى مسودة.
````

**100-takathur-note-tail-id** — `modelNote` (tail-id)

Jangkar lama (persis):
````
 'mata yakin' (ay. 7) adalah hukum keempat Lund — bukan pusat tingkat surah. Skema artikel Prancis 1999 ini mungkin direvisi buku 2018 (hlm. 236) yang belum terbaca. Peringatan Sinai (2017) berlaku. Atribusi TERVALIDASI (butir 100); skema tetap DRAF.
````
String baru (persis):
````
 'mata yakin' (ay. 7) adalah hukum keempat Lund — bukan pusat tingkat surah. Skema artikel Prancis 1999 ini mungkin direvisi buku 2018 (hlm. 236) yang belum terbaca. Peringatan Sinai (2017) berlaku. Atribusi TERVALIDASI (butir 100); skema tetap DRAF. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 100): Cuypers, AnIsl 33 (1999) §1.4, dibaca penuh secara visual dari pindaian Persée/IFAO (PDF artikel berupa pindaian tanpa lapisan teks) — tiga segmen linear: morceau bimembre tunggal (1–2, dakwaan) dan morceau dua trimembre (3–5 / 6–8, ancaman dan janji hukuman); Cuypers menolak pembagian empat pasang Neuwirth; surah ini BUKAN cincin; skema tetap DRAF sebagai struktur linear. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
````

**100-takathur-note-tail-en** — `modelNote` (tail-en)

Jangkar lama (persis):
````
 7) is Lund's fourth law — not a surah-level centre. This 1999 French article's scheme may have been revised in the 2018 book (p. 236), which has not been read. Sinai's (2017) caution applies. Attribution VALIDATED (item 100); the scheme stays DRAFT.
````
String baru (persis):
````
 7) is Lund's fourth law — not a surah-level centre. This 1999 French article's scheme may have been revised in the 2018 book (p. 236), which has not been read. Sinai's (2017) caution applies. Attribution VALIDATED (item 100); the scheme stays DRAFT. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 100): Cuypers, AnIsl 33 (1999) §1.4, read in full visually from the Persée/IFAO scan (the article PDF is a scan with no text layer) — three linear segments: a single bimember part (1–2, the charge) and a part of two trimembers (3–5 / 6–8, threat and promised punishment); Cuypers rejects Neuwirth's four verse-pairs; this surah is NOT a ring; the scheme stays DRAFT as a linear structure. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
````

**100-takathur-note-tail-ar** — `modelNote` (tail-ar)

Jangkar lama (persis):
````
علم اليقين' (الآية 5) مع 'عين اليقين' (الآية 7) هو قانون لوند الرابع — وليس مركزًا على مستوى السورة. قد يكون مخطط المقال الفرنسي 1999 قد راجعه الكتاب 2018 (ص 236) الذي لم يُقرأ. ينطبق تحذير سيناي (2017). النسبة موثّقة (البند 100)؛ والمخطط يبقى مسودة.
````
String baru (persis):
````
علم اليقين' (الآية 5) مع 'عين اليقين' (الآية 7) هو قانون لوند الرابع — وليس مركزًا على مستوى السورة. قد يكون مخطط المقال الفرنسي 1999 قد راجعه الكتاب 2018 (ص 236) الذي لم يُقرأ. ينطبق تحذير سيناي (2017). النسبة موثّقة (البند 100)؛ والمخطط يبقى مسودة. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 100): كويبرس، ‏AnIsl 33 (1999) ‏§1.4، مقروء كاملًا بصريًا من مسح ‏Persée/‏IFAO (ملف PDF للمقال مسح بلا طبقة نصية) — ثلاثة مقاطع خطية: مقطع ثنائي مفرد (1–2، الدعوى) ومقطعان ثلاثيان (3–5 / 6–8، الوعيد ووعد العقاب)؛ ويرفض كويبرس تقسيم نويرث إلى أربعة أزواج؛ وهذه السورة ليست حلقة؛ والمخطط يبقى مسودة بوصفه بنية خطية. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
````

**100-takathur-btn-html** — `button` (html)

Jangkar lama (persis):
````
data-i18n="btnTakathur">At-Takasur (102) — tiga segmen linear Cuypers, BUKAN cincin (DRAF)</button>
````
String baru (persis):
````
data-i18n="btnTakathur">At-Takasur (102) — tiga segmen linear Cuypers, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)</button>
````

**100-takathur-btn-id** — `button` (i18n-id)

Jangkar lama (persis):
````
btnTakathur: "At-Takasur (102) — tiga segmen linear Cuypers, BUKAN cincin (DRAF)"
````
String baru (persis):
````
btnTakathur: "At-Takasur (102) — tiga segmen linear Cuypers, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)"
````

**100-takathur-btn-en** — `button` (i18n-en)

Jangkar lama (persis):
````
btnTakathur: "At-Takathur (102) — three linear segments, Cuypers, NOT a ring (DRAFT)"
````
String baru (persis):
````
btnTakathur: "At-Takathur (102) — three linear segments, Cuypers, NOT a ring (VALIDATED attribution; scheme stays DRAFT)"
````

**100-takathur-btn-ar** — `button` (i18n-ar)

Jangkar lama (persis):
````
btnTakathur: "التكاثر (102) — ثلاثة مقاطع خطية لكويبرس، ليست حلقة (مسودة)"
````
String baru (persis):
````
btnTakathur: "التكاثر (102) — ثلاثة مقاطع خطية لكويبرس، ليست حلقة (موثّقة النسبة؛ المخطط يبقى مسودة)"
````

**100-takathur-modelnames** — `MODEL_NAMES` (MODEL_NAMES)

Jangkar lama (persis):
````
takathur:"At-Takasur (102) — tiga segmen linear Cuypers 1999 (DRAF)"
````
String baru (persis):
````
takathur:"At-Takasur (102) — tiga segmen linear Cuypers 1999 (TERVALIDASI atribusi)"
````

### Butir 101 — `asr` (QS 103 Al-'Asr) — NAIKKAN ATRIBUSI

- Ekstraksi live: `mapStatus` **kosong** (terverifikasi); "pivotIndex": -1, 2 segmen; judul/tombol/`MODEL_NAMES` berlabel (DRAF).
- Source live hanya sitasi pendek (`Cuypers, AnIsl 33 (1999) §…, hlm. …`) — diganti sitasi lengkap + metode baca + status (pola `layl`).

**101-asr-mapstatus** — `mapStatus` (RING_MODELS)

Jangkar lama (persis):
````
      asr: {
        "pivotIndex": -1,
````
String baru (persis):
````
      asr: {
        "mapStatus": "validated",
        "pivotIndex": -1,
````

**101-asr-title-id** — `title` (id)

Jangkar lama (persis):
````
Al-'Asr — Dua unit antithetis: kerugian umum dan pengecualian (Cuypers) (DRAF)
````
String baru (persis):
````
Al-'Asr — Dua unit antithetis: kerugian umum dan pengecualian (Cuypers) (TERVALIDASI atribusi; skema tetap DRAF)
````

**101-asr-title-en** — `title` (en)

Jangkar lama (persis):
````
Al-'Asr — Two antithetical units: general loss and the exception (Cuypers) (DRAFT)
````
String baru (persis):
````
Al-'Asr — Two antithetical units: general loss and the exception (Cuypers) (VALIDATED attribution; scheme stays DRAFT)
````

**101-asr-title-ar** — `title` (ar)

Jangkar lama (persis):
````
العصر — وحدتان متضادتان: الخسران العام والاستثناء (كويبرس) (مسودة)
````
String baru (persis):
````
العصر — وحدتان متضادتان: الخسران العام والاستثناء (كويبرس) (موثّقة النسبة؛ المخطط يبقى مسودة)
````

**101-asr-source-id** — `source` (id)

Jangkar lama (persis):
````
Cuypers, AnIsl 33 (1999) §1.5, hlm. 47–48
````
String baru (persis):
````
Michel Cuypers, «Structures rhétoriques des sourates 99 à 104», Annales islamologiques 33 (1999), hlm. 31–62 — §1.5 QS 103 (hlm. 47–48); dibaca penuh secara visual dari pindaian Persée (https://www.persee.fr/doc/anisl_0570-1716_1999_num_33_1_1234; IFAO: https://www.ifao.egnet.net/anisl/33/2 — PDF tanpa lapisan teks); atribusi TERVALIDASI (butir 101); skema DRAF
````

**101-asr-source-en** — `source` (en)

Jangkar lama (persis):
````
Cuypers, AnIsl 33 (1999) §1.5, pp. 47–48
````
String baru (persis):
````
Michel Cuypers, «Structures rhétoriques des sourates 99 à 104», Annales islamologiques 33 (1999), pp. 31–62 — §1.5 on QS 103 (pp. 47–48); read in full visually from the Persée scan (https://www.persee.fr/doc/anisl_0570-1716_1999_num_33_1_1234; IFAO: https://www.ifao.egnet.net/anisl/33/2 — PDF with no text layer); attribution VALIDATED (item 101); scheme DRAFT
````

**101-asr-source-ar** — `source` (ar)

Jangkar lama (persis):
````
كويبرس، AnIsl 33 (1999) §1.5، ص 47–48
````
String baru (persis):
````
ميشيل كويبرس، «Structures rhétoriques des sourates 99 à 104»، ‏Annales islamologiques ‏33 (1999)، ص 31–62 — §1.5 عن سورة 103 (ص 47–48)؛ مقروء كاملًا بصريًا من مسح ‏Persée (‏https://www.persee.fr/doc/anisl_0570-1716_1999_num_33_1_1234؛ ‏IFAO: ‏https://www.ifao.egnet.net/anisl/33/2 — ملف PDF بلا طبقة نصية)؛ النسبة موثّقة (البند 101)؛ والمخطط مسودة
````

**101-asr-note-status-id** — `modelNote` (status-id)

Jangkar lama (persis):
````
Skema artikel Prancis 1999 ini mungkin direvisi buku 2018 (hlm. 239) yang belum terbaca. Peringatan Sinai (2017) berlaku. Status: DRAF.
````
String baru (persis):
````
Skema artikel Prancis 1999 ini mungkin direvisi buku 2018 (hlm. 239) yang belum terbaca. Peringatan Sinai (2017) berlaku. Atribusi TERVALIDASI (butir 101); skema tetap DRAF.
````

**101-asr-note-status-en** — `modelNote` (status-en)

Jangkar lama (persis):
````
This 1999 French article's scheme may have been revised in the 2018 book (p. 239), which has not been read. Sinai's (2017) caution applies. Status: DRAF.
````
String baru (persis):
````
This 1999 French article's scheme may have been revised in the 2018 book (p. 239), which has not been read. Sinai's (2017) caution applies. Attribution VALIDATED (item 101); the scheme stays DRAFT.
````

**101-asr-note-status-ar** — `modelNote` (status-ar)

Jangkar lama (persis):
````
قد يكون مخطط المقال الفرنسي 1999 قد راجعه الكتاب 2018 (ص 239) الذي لم يُقرأ. ينطبق تحذير سيناي (2017). الحالة: مسودة.
````
String baru (persis):
````
قد يكون مخطط المقال الفرنسي 1999 قد راجعه الكتاب 2018 (ص 239) الذي لم يُقرأ. ينطبق تحذير سيناي (2017). النسبة موثّقة (البند 101)؛ والمخطط يبقى مسودة.
````

**101-asr-note-tail-id** — `modelNote` (tail-id)

Jangkar lama (persis):
````
ERVALIDASI (butir 101); skema tetap DRAF. Tingkat sekuensi (Cuypers §2, hlm. 57–58): QS 103 adalah pusat sub-sekuensi kedua 102–104 — kerugian manusia dinyatakan sangat umum di pusat, lalu dikhususkan kedua surah pengapitnya pada orang kaya ambisius.
````
String baru (persis):
````
ERVALIDASI (butir 101); skema tetap DRAF. Tingkat sekuensi (Cuypers §2, hlm. 57–58): QS 103 adalah pusat sub-sekuensi kedua 102–104 — kerugian manusia dinyatakan sangat umum di pusat, lalu dikhususkan kedua surah pengapitnya pada orang kaya ambisius. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 101): Cuypers, AnIsl 33 (1999) §1.5, dibaca penuh secara visual dari pindaian Persée/IFAO (PDF artikel berupa pindaian tanpa lapisan teks) — «deux unités antithétiques»: perdition umum (1–2) dan pengecualian empat kebajikan (3); surah ini BUKAN cincin menurut Cuypers; hipotesis Blachère bahwa ay. 3 diduga tambahan belakangan beserta pembacaan gaya Cuypers sebagai alternatif tetap dicatat di atas; skema tetap DRAF. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
````

**101-asr-note-tail-en** — `modelNote` (tail-en)

Jangkar lama (persis):
````
01); the scheme stays DRAFT. Sequence level (Cuypers §2, pp. 57–58): QS 103 is the centre of the second sub-sequence 102–104 — man's loss is stated in full generality at the centre, then specified by the two flanking surahs to the ambitious rich man.
````
String baru (persis):
````
01); the scheme stays DRAFT. Sequence level (Cuypers §2, pp. 57–58): QS 103 is the centre of the second sub-sequence 102–104 — man's loss is stated in full generality at the centre, then specified by the two flanking surahs to the ambitious rich man. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 101): Cuypers, AnIsl 33 (1999) §1.5, read in full visually from the Persée/IFAO scan (the article PDF is a scan with no text layer) — “deux unités antithétiques”: general perdition (1–2) and the exception of the four virtues (3); this surah is NOT a ring according to Cuypers; Blachère's hypothesis that v. 3 is a later addition, together with Cuypers's stylistic reading as an alternative, remains recorded above; the scheme stays DRAFT. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
````

**101-asr-note-tail-ar** — `modelNote` (tail-ar)

Jangkar lama (persis):
````
م يُقرأ. ينطبق تحذير سيناي (2017). النسبة موثّقة (البند 101)؛ والمخطط يبقى مسودة. وعلى مستوى التسلسل (كويبرس §2، ص 57–58): سورة 103 مركز شبه التسلسل الثاني 102–104 — فخسران الإنسان مذكور بعموم تام في المركز، ثم يخصصه السورتان المحيطتان بالغني الطموح.
````
String baru (persis):
````
م يُقرأ. ينطبق تحذير سيناي (2017). النسبة موثّقة (البند 101)؛ والمخطط يبقى مسودة. وعلى مستوى التسلسل (كويبرس §2، ص 57–58): سورة 103 مركز شبه التسلسل الثاني 102–104 — فخسران الإنسان مذكور بعموم تام في المركز، ثم يخصصه السورتان المحيطتان بالغني الطموح. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 101): كويبرس، ‏AnIsl 33 (1999) ‏§1.5، مقروء كاملًا بصريًا من مسح ‏Persée/‏IFAO (ملف PDF للمقال مسح بلا طبقة نصية) — «وحدتان متضادتان»: الخسران العام (1–2) واستثناء الفضائل الأربع (3)؛ وهذه السورة ليست حلقة عند كويبرس؛ وفرضية بلاشير بأن الآية 3 إضافة متأخرة محتملة مع قراءة كويبرس الأسلوبية بديلًا تبقيان مدونتين أعلاه؛ والمخطط يبقى مسودة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
````

**101-asr-btn-html** — `button` (html)

Jangkar lama (persis):
````
data-i18n="btnAsr">Al-'Asr (103) — dua unit antithetis Cuypers, BUKAN cincin (DRAF)</button>
````
String baru (persis):
````
data-i18n="btnAsr">Al-'Asr (103) — dua unit antithetis Cuypers, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)</button>
````

**101-asr-btn-id** — `button` (i18n-id)

Jangkar lama (persis):
````
btnAsr: "Al-'Asr (103) — dua unit antithetis Cuypers, BUKAN cincin (DRAF)"
````
String baru (persis):
````
btnAsr: "Al-'Asr (103) — dua unit antithetis Cuypers, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)"
````

**101-asr-btn-en** — `button` (i18n-en)

Jangkar lama (persis):
````
btnAsr: "Al-'Asr (103) — two antithetical units, Cuypers, NOT a ring (DRAFT)"
````
String baru (persis):
````
btnAsr: "Al-'Asr (103) — two antithetical units, Cuypers, NOT a ring (VALIDATED attribution; scheme stays DRAFT)"
````

**101-asr-btn-ar** — `button` (i18n-ar)

Jangkar lama (persis):
````
btnAsr: "العصر (103) — وحدتان متضادتان لكويبرس، ليست حلقة (مسودة)"
````
String baru (persis):
````
btnAsr: "العصر (103) — وحدتان متضادتان لكويبرس، ليست حلقة (موثّقة النسبة؛ المخطط يبقى مسودة)"
````

**101-asr-modelnames** — `MODEL_NAMES` (MODEL_NAMES)

Jangkar lama (persis):
````
asr:"Al-'Asr (103) — dua unit antithetis Cuypers 1999 (DRAF)"
````
String baru (persis):
````
asr:"Al-'Asr (103) — dua unit antithetis Cuypers 1999 (TERVALIDASI atribusi)"
````

### Butir 102 — `humazah` (QS 104 Al-Humazah) — NAIKKAN ATRIBUSI

- Ekstraksi live: `mapStatus` **kosong** (terverifikasi); "pivotIndex": 1, 3 segmen; judul/tombol/`MODEL_NAMES` berlabel (DRAF).
- Source live hanya sitasi pendek (`Cuypers, AnIsl 33 (1999) §…, hlm. …`) — diganti sitasi lengkap + metode baca + status (pola `layl`).

**102-humazah-mapstatus** — `mapStatus` (RING_MODELS)

Jangkar lama (persis):
````
      humazah: {
        "pivotIndex": 1,
````
String baru (persis):
````
      humazah: {
        "mapStatus": "validated",
        "pivotIndex": 1,
````

**102-humazah-title-id** — `title` (id)

Jangkar lama (persis):
````
Al-Humazah — Konsentris: ancaman, pertanyaan pusat, Hutamah (Cuypers) (DRAF)
````
String baru (persis):
````
Al-Humazah — Konsentris: ancaman, pertanyaan pusat, Hutamah (Cuypers) (TERVALIDASI atribusi; skema tetap DRAF)
````

**102-humazah-title-en** — `title` (en)

Jangkar lama (persis):
````
Al-Humazah — Concentric: threat, central question, the Crusher (Cuypers) (DRAFT)
````
String baru (persis):
````
Al-Humazah — Concentric: threat, central question, the Crusher (Cuypers) (VALIDATED attribution; scheme stays DRAFT)
````

**102-humazah-title-ar** — `title` (ar)

Jangkar lama (persis):
````
الهمزة — تركيز حلقي: الوعيد والسؤال المركزي والحطمة (كويبرس) (مسودة)
````
String baru (persis):
````
الهمزة — تركيز حلقي: الوعيد والسؤال المركزي والحطمة (كويبرس) (موثّقة النسبة؛ المخطط يبقى مسودة)
````

**102-humazah-source-id** — `source` (id)

Jangkar lama (persis):
````
Cuypers, AnIsl 33 (1999) §1.6, hlm. 49–51
````
String baru (persis):
````
Michel Cuypers, «Structures rhétoriques des sourates 99 à 104», Annales islamologiques 33 (1999), hlm. 31–62 — §1.6 QS 104 (hlm. 49–51); dibaca penuh secara visual dari pindaian Persée (https://www.persee.fr/doc/anisl_0570-1716_1999_num_33_1_1234; IFAO: https://www.ifao.egnet.net/anisl/33/2 — PDF tanpa lapisan teks); atribusi TERVALIDASI (butir 102); skema DRAF
````

**102-humazah-source-en** — `source` (en)

Jangkar lama (persis):
````
Cuypers, AnIsl 33 (1999) §1.6, pp. 49–51
````
String baru (persis):
````
Michel Cuypers, «Structures rhétoriques des sourates 99 à 104», Annales islamologiques 33 (1999), pp. 31–62 — §1.6 on QS 104 (pp. 49–51); read in full visually from the Persée scan (https://www.persee.fr/doc/anisl_0570-1716_1999_num_33_1_1234; IFAO: https://www.ifao.egnet.net/anisl/33/2 — PDF with no text layer); attribution VALIDATED (item 102); scheme DRAFT
````

**102-humazah-source-ar** — `source` (ar)

Jangkar lama (persis):
````
كويبرس، AnIsl 33 (1999) §1.6، ص 49–51
````
String baru (persis):
````
ميشيل كويبرس، «Structures rhétoriques des sourates 99 à 104»، ‏Annales islamologiques ‏33 (1999)، ص 31–62 — §1.6 عن سورة 104 (ص 49–51)؛ مقروء كاملًا بصريًا من مسح ‏Persée (‏https://www.persee.fr/doc/anisl_0570-1716_1999_num_33_1_1234؛ ‏IFAO: ‏https://www.ifao.egnet.net/anisl/33/2 — ملف PDF بلا طبقة نصية)؛ النسبة موثّقة (البند 102)؛ والمخطط مسودة
````

**102-humazah-note-status-id** — `modelNote` (status-id)

Jangkar lama (persis):
````
Skema artikel Prancis 1999 ini mungkin direvisi buku 2018 (hlm. 240) yang belum terbaca. Peringatan Sinai (2017) berlaku. Status: DRAF.
````
String baru (persis):
````
Skema artikel Prancis 1999 ini mungkin direvisi buku 2018 (hlm. 240) yang belum terbaca. Peringatan Sinai (2017) berlaku. Atribusi TERVALIDASI (butir 102); skema tetap DRAF.
````

**102-humazah-note-status-en** — `modelNote` (status-en)

Jangkar lama (persis):
````
This 1999 French article's scheme may have been revised in the 2018 book (p. 240), which has not been read. Sinai's (2017) caution applies. Status: DRAF.
````
String baru (persis):
````
This 1999 French article's scheme may have been revised in the 2018 book (p. 240), which has not been read. Sinai's (2017) caution applies. Attribution VALIDATED (item 102); the scheme stays DRAFT.
````

**102-humazah-note-status-ar** — `modelNote` (status-ar)

Jangkar lama (persis):
````
قد يكون مخطط المقال الفرنسي 1999 قد راجعه الكتاب 2018 (ص 240) الذي لم يُقرأ. ينطبق تحذير سيناي (2017). الحالة: مسودة.
````
String baru (persis):
````
قد يكون مخطط المقال الفرنسي 1999 قد راجعه الكتاب 2018 (ص 240) الذي لم يُقرأ. ينطبق تحذير سيناي (2017). النسبة موثّقة (البند 102)؛ والمخطط يبقى مسودة.
````

**102-humazah-note-tail-id** — `modelNote` (tail-id)

Jangkar lama (persis):
````
inklusi ujung ay. 1↔9. Pembagian ini sama persis dengan Neuwirth (hlm. 233). Skema artikel Prancis 1999 ini mungkin direvisi buku 2018 (hlm. 240) yang belum terbaca. Peringatan Sinai (2017) berlaku. Atribusi TERVALIDASI (butir 102); skema tetap DRAF.
````
String baru (persis):
````
inklusi ujung ay. 1↔9. Pembagian ini sama persis dengan Neuwirth (hlm. 233). Skema artikel Prancis 1999 ini mungkin direvisi buku 2018 (hlm. 240) yang belum terbaca. Peringatan Sinai (2017) berlaku. Atribusi TERVALIDASI (butir 102); skema tetap DRAF. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 102): Cuypers, AnIsl 33 (1999) §1.6, hlm. 49–51, dibaca penuh secara visual dari pindaian Persée/IFAO (PDF artikel berupa pindaian tanpa lapisan teks) — «Cette sourate, concentrique, est composée de deux morceaux séparés par un membre de transition», anggota pusat ay. 5 (pertanyaan retoris stereotip); pembagian ini sejalan dengan Neuwirth (hlm. 233); varian HO tetap DRAF; skema tetap DRAF. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
````

**102-humazah-note-tail-en** — `modelNote` (tail-en)

Jangkar lama (persis):
````
. 1↔9. This division is exactly Neuwirth's (p. 233). This 1999 French article's scheme may have been revised in the 2018 book (p. 240), which has not been read. Sinai's (2017) caution applies. Attribution VALIDATED (item 102); the scheme stays DRAFT.
````
String baru (persis):
````
. 1↔9. This division is exactly Neuwirth's (p. 233). This 1999 French article's scheme may have been revised in the 2018 book (p. 240), which has not been read. Sinai's (2017) caution applies. Attribution VALIDATED (item 102); the scheme stays DRAFT. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 102): Cuypers, AnIsl 33 (1999) §1.6, pp. 49–51, read in full visually from the Persée/IFAO scan (the article PDF is a scan with no text layer) — “Cette sourate, concentrique, est composée de deux morceaux séparés par un membre de transition”, the central member v. 5 (a stereotyped rhetorical question); this division is exactly Neuwirth's (p. 233); the HO variant stays DRAFT; the scheme stays DRAFT. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
````

**102-humazah-note-tail-ar** — `modelNote` (tail-ar)

Jangkar lama (persis):
````
الأخير من كليهما (الآيتان 4↔9)، وتضمين الطرفين الآيتين 1↔9. هذا التقسيم هو تقسيم نويرث نفسه (ص 233). قد يكون مخطط المقال الفرنسي 1999 قد راجعه الكتاب 2018 (ص 240) الذي لم يُقرأ. ينطبق تحذير سيناي (2017). النسبة موثّقة (البند 102)؛ والمخطط يبقى مسودة.
````
String baru (persis):
````
الأخير من كليهما (الآيتان 4↔9)، وتضمين الطرفين الآيتين 1↔9. هذا التقسيم هو تقسيم نويرث نفسه (ص 233). قد يكون مخطط المقال الفرنسي 1999 قد راجعه الكتاب 2018 (ص 240) الذي لم يُقرأ. ينطبق تحذير سيناي (2017). النسبة موثّقة (البند 102)؛ والمخطط يبقى مسودة. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 102): كويبرس، ‏AnIsl 33 (1999) ‏§1.6، ص 49–51، مقروء كاملًا بصريًا من مسح ‏Persée/‏IFAO (ملف PDF للمقال مسح بلا طبقة نصية) — «هذه السورة، مركّزة، تتكون من جزأين يفصل بينهما عضو انتقالي»، والعضو المركزي الآية 5 (سؤال بلاغي نمطي)؛ وهذا التقسيم هو تقسيم نويرث نفسه (ص 233)؛ وصيغة ‏Heavenly Order تبقى مسودة؛ والمخطط يبقى مسودة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
````

**102-humazah-btn-html** — `button` (html)

Jangkar lama (persis):
````
data-i18n="btnHumazah">Al-Humazah (104) — konsentris Cuypers, pusat ay. 5 (DRAF)</button>
````
String baru (persis):
````
data-i18n="btnHumazah">Al-Humazah (104) — konsentris Cuypers, pusat ay. 5 (TERVALIDASI atribusi; skema tetap DRAF)</button>
````

**102-humazah-btn-id** — `button` (i18n-id)

Jangkar lama (persis):
````
btnHumazah: "Al-Humazah (104) — konsentris Cuypers, pusat ay. 5 (DRAF)"
````
String baru (persis):
````
btnHumazah: "Al-Humazah (104) — konsentris Cuypers, pusat ay. 5 (TERVALIDASI atribusi; skema tetap DRAF)"
````

**102-humazah-btn-en** — `button` (i18n-en)

Jangkar lama (persis):
````
btnHumazah: "Al-Humazah (104) — concentric, Cuypers, centre v. 5 (DRAFT)"
````
String baru (persis):
````
btnHumazah: "Al-Humazah (104) — concentric, Cuypers, centre v. 5 (VALIDATED attribution; scheme stays DRAFT)"
````

**102-humazah-btn-ar** — `button` (i18n-ar)

Jangkar lama (persis):
````
btnHumazah: "الهمزة (104) — تركيز حلقي لكويبرس، المركز الآية 5 (مسودة)"
````
String baru (persis):
````
btnHumazah: "الهمزة (104) — تركيز حلقي لكويبرس، المركز الآية 5 (موثّقة النسبة؛ المخطط يبقى مسودة)"
````

**102-humazah-modelnames** — `MODEL_NAMES` (MODEL_NAMES)

Jangkar lama (persis):
````
humazah:"Al-Humazah (104) — konsentris Cuypers 1999 (DRAF)"
````
String baru (persis):
````
humazah:"Al-Humazah (104) — konsentris Cuypers 1999 (TERVALIDASI atribusi)"
````

### Butir 110 — `alaqAsnawi` (QS 96 Al-'Alaq (varian Asnawi 2021)) — NAIKKAN ATRIBUSI

- Ekstraksi live: `mapStatus` **kosong** (terverifikasi); pivotIndex: -1, 4 segmen; judul/tombol/`MODEL_NAMES` berlabel (DRAF).
- Ekor modelNote live adalah kalimat kondisional ('…bila keputusan ambang SRA… dapat naik…') — diganti kalimat putusan (bukan ditambah). Head ditambah klausa atribusi (pola `alaqCuypers`). Dissent Zellentin sudah ada di tengah note — tidak diubah.

**110-alaqAsnawi-mapstatus** — `mapStatus` (RING_MODELS)

Jangkar lama (persis):
````
      alaqAsnawi: {
        pivotIndex: -1,
````
String baru (persis):
````
      alaqAsnawi: {
        mapStatus: "validated",
        pivotIndex: -1,
````

**110-alaqAsnawi-title-id** — `title` (id)

Jangkar lama (persis):
````
Al-'Alaq (QS 96) — varian Asnawi 2021: dua bagian paralel 1–8 / 9–19, BUKAN cincin, tanpa pusat (DRAF)
````
String baru (persis):
````
Al-'Alaq (QS 96) — varian Asnawi 2021: dua bagian paralel 1–8 / 9–19, BUKAN cincin, tanpa pusat (TERVALIDASI atribusi; skema tetap DRAF)
````

**110-alaqAsnawi-title-en** — `title` (en)

Jangkar lama (persis):
````
Al-'Alaq (QS 96) — Asnawi 2021 variant: two parallel parts 1–8 / 9–19, NOT a ring, no centre (DRAFT)
````
String baru (persis):
````
Al-'Alaq (QS 96) — Asnawi 2021 variant: two parallel parts 1–8 / 9–19, NOT a ring, no centre (VALIDATED attribution; scheme stays DRAFT)
````

**110-alaqAsnawi-title-ar** — `title` (ar)

Jangkar lama (persis):
````
العلق (96) — صيغة أشناوي 2021: جزءان متوازيان 1–8 / 9–19، ليست حلقة، بلا مركز (مسودة)
````
String baru (persis):
````
العلق (96) — صيغة أشناوي 2021: جزءان متوازيان 1–8 / 9–19، ليست حلقة، بلا مركز (موثّقة النسبة؛ المخطط يبقى مسودة)
````

**110-alaqAsnawi-source-id** — `source` (id)

Jangkar lama (persis):
````
Aqdi Rofiq Asnawi, «Re-analyzing the Structure of Surah al-'Alaq Using SRA: A Critical Study on Cuypers' Methodology», QURANICA 13/1 (2021), hlm. 165–194, DOI 10.22452/quranica.vol13no1.7 — PDF OJS dibaca penuh; skema DRAF
````
String baru (persis):
````
Aqdi Rofiq Asnawi, «Re-analyzing the Structure of Surah al-'Alaq Using SRA: A Critical Study on Cuypers' Methodology», QURANICA 13/1 (2021), hlm. 165–194, DOI 10.22452/quranica.vol13no1.7 — PDF OJS dibaca penuh; skema DRAF; atribusi TERVALIDASI (butir 110)
````

**110-alaqAsnawi-source-en** — `source` (en)

Jangkar lama (persis):
````
Aqdi Rofiq Asnawi, “Re-analyzing the Structure of Surah al-'Alaq Using SRA: A Critical Study on Cuypers' Methodology”, QURANICA 13/1 (2021), pp. 165–194, DOI 10.22452/quranica.vol13no1.7 — OJS PDF read in full; scheme DRAFT
````
String baru (persis):
````
Aqdi Rofiq Asnawi, “Re-analyzing the Structure of Surah al-'Alaq Using SRA: A Critical Study on Cuypers' Methodology”, QURANICA 13/1 (2021), pp. 165–194, DOI 10.22452/quranica.vol13no1.7 — OJS PDF read in full; scheme DRAFT; attribution VALIDATED (item 110)
````

**110-alaqAsnawi-source-ar** — `source` (ar)

Jangkar lama (persis):
````
عقدي رفيق أشناوي، «Re-analyzing the Structure of Surah al-'Alaq Using SRA: A Critical Study on Cuypers' Methodology»، ‏QURANICA ‏13/1 (2021)، ص 165–194، ‏DOI ‏10.22452/quranica.vol13no1.7 — ملف OJS مقروء كاملًا؛ المخطط مسودة
````
String baru (persis):
````
عقدي رفيق أشناوي، «Re-analyzing the Structure of Surah al-'Alaq Using SRA: A Critical Study on Cuypers' Methodology»، ‏QURANICA ‏13/1 (2021)، ص 165–194، ‏DOI ‏10.22452/quranica.vol13no1.7 — ملف OJS مقروء كاملًا؛ المخطط مسودة؛ النسبة موثّقة (البند 110)
````

**110-alaqAsnawi-note-head-id** — `modelNote` (head-id)

Jangkar lama (persis):
````
MASUK PROTOTIPE sebagai varian DRAF — keputusan pengguna 2026-12-01 (P-02).
````
String baru (persis):
````
MASUK PROTOTIPE sebagai varian DRAF — keputusan pengguna 2026-12-01 (P-02); ATRIBUSI TERVALIDASI 2026-12-01 (butir 110).
````

**110-alaqAsnawi-note-head-en** — `modelNote` (head-en)

Jangkar lama (persis):
````
ENTERS THE PROTOTYPE as a DRAFT variant — user decision 2026-12-01 (P-02).
````
String baru (persis):
````
ENTERS THE PROTOTYPE as a DRAFT variant — user decision 2026-12-01 (P-02); ATTRIBUTION VALIDATED 2026-12-01 (item 110).
````

**110-alaqAsnawi-note-head-ar** — `modelNote` (head-ar)

Jangkar lama (persis):
````
تدخل النموذج صيغةَ مسودة — قرار المستخدم 2026-12-01 (P-02).
````
String baru (persis):
````
تدخل النموذج صيغةَ مسودة — قرار المستخدم 2026-12-01 (P-02)؛ والنسبة موثّقة 2026-12-01 (البند 110).
````

**110-alaqAsnawi-note-tail-id** — `modelNote` (tail-id)

Jangkar lama (persis):
````
Skema tetap DRAF; bila keputusan ambang SRA (inventaris C §0.2) menyatakan artikel SRA peer-reviewed yang dibaca penuh cukup untuk TERVALIDASI atribusi, varian ini dapat naik ke mapStatus: \"validated\" (atribusi) tanpa mengubah isi.
````
String baru (persis):
````
ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 110): Asnawi 2021, QURANICA 13/1, hlm. 165–194, DOI 10.22452/quranica.vol13no1.7, dibaca penuh (PDF OJS, 2.050 baris) — dua bagian paralel 1–8 / 9–19, BUKAN cincin; QURANICA terbitan University of Malaya (Malaysia), bukan jurnal Indonesia — kenaikan bersandar ambang umum §9A 39; QS 96 tetap diperselisihkan tanpa model utama; dissent Zellentin tetap dicatat di atas; skema tetap DRAF. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
````

**110-alaqAsnawi-note-tail-en** — `modelNote` (tail-en)

Jangkar lama (persis):
````
The scheme remains DRAFT; if the SRA-threshold decision (inventory C §0.2) holds that a peer-reviewed SRA article read in full suffices for VALIDATED attribution, this variant may rise to mapStatus: “validated” (attribution) without changing its content.
````
String baru (persis):
````
ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 110): Asnawi 2021, QURANICA 13/1, pp. 165–194, DOI 10.22452/quranica.vol13no1.7, read in full (OJS PDF, 2,050 lines) — two parallel parts 1–8 / 9–19, NOT a ring; QURANICA is published by the University of Malaya (Malaysia), not an Indonesian journal — the rise rests on the general §9A 39 threshold; QS 96 remains disputed with no main model; the Zellentin dissent remains recorded above; the scheme stays DRAFT. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
````

**110-alaqAsnawi-note-tail-ar** — `modelNote` (tail-ar)

Jangkar lama (persis):
````
والمخطط يبقى مسودة؛ وإن قرر قرار عتبة التحليل البلاغي (الجرد C §0.2) أن مقالًا محكّمًا في التحليل البلاغي مقروءًا كاملًا يكفي للنسبة الموثّقة، جاز رفع هذه الصيغة إلى ‏mapStatus: \"validated\" ‏(نسبة) دون تغيير مضمونها.
````
String baru (persis):
````
رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 110): أشناوي 2021، ‏QURANICA ‏13/1، ص 165–194، ‏DOI ‏10.22452/quranica.vol13no1.7، مقروء كاملًا (ملف OJS، 2.050 سطرًا) — جزءان متوازيان 1–8 / 9–19، ليست حلقة؛ ‏QURANICA تصدر عن جامعة ملايا (ماليزيا)، لا عن مجلة إندونيسية — والرفع يستند إلى عتبة ‏§9A 39 العامة؛ وسورة 96 تبقى متنازعًا عليها بلا نموذج رئيسي؛ واعتراض زيلنتين يبقى مدونًا أعلاه؛ والمخطط يبقى مسودة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
````

**110-alaqAsnawi-btn-html** — `button` (html)

Jangkar lama (persis):
````
data-i18n="btnAlaqAsnawi">Al-'Alaq (96) — varian Asnawi 2021, dua bagian paralel 1–8 / 9–19, BUKAN cincin (DRAF)</button>
````
String baru (persis):
````
data-i18n="btnAlaqAsnawi">Al-'Alaq (96) — varian Asnawi 2021, dua bagian paralel 1–8 / 9–19, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)</button>
````

**110-alaqAsnawi-btn-id** — `button` (i18n-id)

Jangkar lama (persis):
````
btnAlaqAsnawi: "Al-'Alaq (96) — varian Asnawi 2021, dua bagian paralel 1–8 / 9–19, BUKAN cincin (DRAF)"
````
String baru (persis):
````
btnAlaqAsnawi: "Al-'Alaq (96) — varian Asnawi 2021, dua bagian paralel 1–8 / 9–19, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)"
````

**110-alaqAsnawi-btn-en** — `button` (i18n-en)

Jangkar lama (persis):
````
btnAlaqAsnawi: "Al-'Alaq (96) — Asnawi 2021 variant, two parallel parts 1–8 / 9–19, NOT a ring (DRAFT)"
````
String baru (persis):
````
btnAlaqAsnawi: "Al-'Alaq (96) — Asnawi 2021 variant, two parallel parts 1–8 / 9–19, NOT a ring (VALIDATED attribution; scheme stays DRAFT)"
````

**110-alaqAsnawi-btn-ar** — `button` (i18n-ar)

Jangkar lama (persis):
````
btnAlaqAsnawi: "العلق (96) — صيغة أشناوي 2021، جزءان متوازيان 1–8 / 9–19، ليست حلقة (مسودة)"
````
String baru (persis):
````
btnAlaqAsnawi: "العلق (96) — صيغة أشناوي 2021، جزءان متوازيان 1–8 / 9–19، ليست حلقة (موثّقة النسبة؛ المخطط يبقى مسودة)"
````

**110-alaqAsnawi-modelnames** — `MODEL_NAMES` (MODEL_NAMES)

Jangkar lama (persis):
````
alaqAsnawi:"Al-'Alaq (96) — varian Asnawi 2021 (DRAF)"
````
String baru (persis):
````
alaqAsnawi:"Al-'Alaq (96) — varian Asnawi 2021 (TERVALIDASI atribusi)"
````

### Butir 111 — `maryamAbdelHaleem` (QS 19 Maryam (varian Abdel Haleem 2020)) — NAIKKAN ATRIBUSI

- Ekstraksi live: `mapStatus` **kosong** (terverifikasi); pivotIndex: -1, 16 segmen; judul/tombol/`MODEL_NAMES` berlabel (DRAF).
- Source + modelNote live SUDAH menyatakan atribusi TERVALIDASI (source: '…; atribusi TERVALIDASI, skema DRAF'); yang ditambah hanya penanda butir (111), klausa head, dan kalimat ekor bukti. Diskrepansi S15, paginasi, Table 1 sudah ada di note — tidak diubah (lihat §5).

**111-maryamAbdelHaleem-mapstatus** — `mapStatus` (RING_MODELS)

Jangkar lama (persis):
````
      maryamAbdelHaleem: {
        pivotIndex: -1,
````
String baru (persis):
````
      maryamAbdelHaleem: {
        mapStatus: "validated",
        pivotIndex: -1,
````

**111-maryamAbdelHaleem-title-id** — `title` (id)

Jangkar lama (persis):
````
Maryam (QS 19) — varian Abdel Haleem 2020: 16 seksi dalam 2 bagian 1–65 / 66–98, bukan cincin, tanpa pusat (DRAF)
````
String baru (persis):
````
Maryam (QS 19) — varian Abdel Haleem 2020: 16 seksi dalam 2 bagian 1–65 / 66–98, bukan cincin, tanpa pusat (TERVALIDASI atribusi; skema tetap DRAF)
````

**111-maryamAbdelHaleem-title-en** — `title` (en)

Jangkar lama (persis):
````
Maryam (QS 19) — Abdel Haleem 2020 variant: 16 sections in 2 parts 1–65 / 66–98, not a ring, no centre (DRAFT)
````
String baru (persis):
````
Maryam (QS 19) — Abdel Haleem 2020 variant: 16 sections in 2 parts 1–65 / 66–98, not a ring, no centre (VALIDATED attribution; scheme stays DRAFT)
````

**111-maryamAbdelHaleem-title-ar** — `title` (ar)

Jangkar lama (persis):
````
مريم (19) — صيغة عبد الحليم 2020: 16 قسمًا في جزأين 1–65 / 66–98، ليست حلقة، بلا مركز (مسودة)
````
String baru (persis):
````
مريم (19) — صيغة عبد الحليم 2020: 16 قسمًا في جزأين 1–65 / 66–98، ليست حلقة، بلا مركز (موثّقة النسبة؛ المخطط يبقى مسودة)
````

**111-maryamAbdelHaleem-source-id** — `source` (id)

Jangkar lama (persis):
````
M. A. S. Abdel Haleem, “Sūrat Maryam (Q. 19): Comforting Muḥammad”, Journal of Qur'anic Studies 22.2 (2020), hlm. 60–85, DOI 10.3366/jqs.2020.0425 — naskah diterima (accepted manuscript) dari Repositori SOAS dibaca penuh (dossier abdel-haleem-2020-qs19.md); atribusi TERVALIDASI, skema DRAF
````
String baru (persis):
````
M. A. S. Abdel Haleem, “Sūrat Maryam (Q. 19): Comforting Muḥammad”, Journal of Qur'anic Studies 22.2 (2020), hlm. 60–85, DOI 10.3366/jqs.2020.0425 — naskah diterima (accepted manuscript) dari Repositori SOAS dibaca penuh (dossier abdel-haleem-2020-qs19.md); atribusi TERVALIDASI (butir 111), skema DRAF
````

**111-maryamAbdelHaleem-source-en** — `source` (en)

Jangkar lama (persis):
````
M. A. S. Abdel Haleem, “Sūrat Maryam (Q. 19): Comforting Muḥammad”, Journal of Qur'anic Studies 22.2 (2020), pp. 60–85, DOI 10.3366/jqs.2020.0425 — the accepted manuscript from the SOAS Repository read in full (dossier abdel-haleem-2020-qs19.md); attribution VALIDATED, scheme DRAFT
````
String baru (persis):
````
M. A. S. Abdel Haleem, “Sūrat Maryam (Q. 19): Comforting Muḥammad”, Journal of Qur'anic Studies 22.2 (2020), pp. 60–85, DOI 10.3366/jqs.2020.0425 — the accepted manuscript from the SOAS Repository read in full (dossier abdel-haleem-2020-qs19.md); attribution VALIDATED (item 111), scheme DRAFT
````

**111-maryamAbdelHaleem-source-ar** — `source` (ar)

Jangkar lama (persis):
````
م. أ. س. عبد الحليم، «Sūrat Maryam (Q. 19): Comforting Muḥammad»، ‏Journal of Qur'anic Studies ‏22.2 (2020)، ص 60–85، ‏DOI ‏10.3366/jqs.2020.0425 — المخطوط المقبول من مستودع SOAS مقروء كاملًا (الملف abdel-haleem-2020-qs19.md)؛ النسبة موثّقة، والمخطط مسودة
````
String baru (persis):
````
م. أ. س. عبد الحليم، «Sūrat Maryam (Q. 19): Comforting Muḥammad»، ‏Journal of Qur'anic Studies ‏22.2 (2020)، ص 60–85، ‏DOI ‏10.3366/jqs.2020.0425 — المخطوط المقبول من مستودع SOAS مقروء كاملًا (الملف abdel-haleem-2020-qs19.md)؛ النسبة موثّقة (البند 111)، والمخطط مسودة
````

**111-maryamAbdelHaleem-note-head-id** — `modelNote` (head-id)

Jangkar lama (persis):
````
MASUK PROTOTIPE sebagai DRAF — VARIAN 4 QS 19.
````
String baru (persis):
````
MASUK PROTOTIPE sebagai DRAF — VARIAN 4 QS 19; ATRIBUSI TERVALIDASI 2026-12-01 (butir 111).
````

**111-maryamAbdelHaleem-note-head-en** — `modelNote` (head-en)

Jangkar lama (persis):
````
ENTERS THE PROTOTYPE as DRAFT — VARIANT 4 for QS 19.
````
String baru (persis):
````
ENTERS THE PROTOTYPE as DRAFT — VARIANT 4 for QS 19; ATTRIBUTION VALIDATED 2026-12-01 (item 111).
````

**111-maryamAbdelHaleem-note-head-ar** — `modelNote` (head-ar)

Jangkar lama (persis):
````
يدخل النموذج مسودةً — الصيغة 4 لسورة 19.
````
String baru (persis):
````
يدخل النموذج مسودةً — الصيغة 4 لسورة 19؛ والنسبة موثّقة 2026-12-01 (البند 111).
````

**111-maryamAbdelHaleem-note-tail-id** — `modelNote` (tail-id)

Jangkar lama (persis):
````
si. Atribusi TERVALIDASI (naskah diterima SOAS dibaca penuh — dossier abdel-haleem-2020-qs19.md); skema tetap DRAF. Terjemahan ID/EN tiap segmen mengikuti pola ringkas + rujukan ke model utama Neuwirth dan masih DRAF. Peringatan Sinai (2017) berlaku.
````
String baru (persis):
````
si. Atribusi TERVALIDASI (naskah diterima SOAS dibaca penuh — dossier abdel-haleem-2020-qs19.md); skema tetap DRAF. Terjemahan ID/EN tiap segmen mengikuti pola ringkas + rujukan ke model utama Neuwirth dan masih DRAF. Peringatan Sinai (2017) berlaku. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 111): Abdel Haleem 2020, JQS 22.2, hlm. 60–85, DOI 10.3366/jqs.2020.0425, naskah diterima SOAS dibaca penuh (1.736 baris; VoR tidak dibaca) — 16 seksi dalam 2 bagian 1–65 / 66–98, BUKAN cincin; S15 = 88–96 dengan diskrepansi “89–96” (daftar isi) vs “88–96” (judul + pembahasan) tetap dicatat di atas; caveat paginasi naskah ≠ VoR dan Table 1 yang tidak muncul dalam ekstraksi tetap dicatat di atas; skema tetap DRAF. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
````

**111-maryamAbdelHaleem-note-tail-en** — `modelNote` (tail-en)

Jangkar lama (persis):
````
 manuscript read in full — dossier abdel-haleem-2020-qs19.md); the scheme remains DRAFT. The ID/EN translation of each segment follows the summary + cross-reference pattern to the main Neuwirth model and remains DRAFT. Sinai's (2017) caution applies.
````
String baru (persis):
````
 manuscript read in full — dossier abdel-haleem-2020-qs19.md); the scheme remains DRAFT. The ID/EN translation of each segment follows the summary + cross-reference pattern to the main Neuwirth model and remains DRAFT. Sinai's (2017) caution applies. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 111): Abdel Haleem 2020, JQS 22.2, pp. 60–85, DOI 10.3366/jqs.2020.0425, the SOAS accepted manuscript read in full (1,736 lines; the VoR not read) — 16 sections in 2 parts 1–65 / 66–98, NOT a ring; S15 = 88–96 with the “89–96” (contents) vs “88–96” (heading + discussion) discrepancy still recorded above; the manuscript-pagination ≠ VoR caveat and the Table 1 absent from the extraction remain recorded above; the scheme stays DRAFT. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
````

**111-maryamAbdelHaleem-note-tail-ar** — `modelNote` (tail-ar)

Jangkar lama (persis):
````
الاستخراج ولا يُعاد بناؤه. والنسبة موثّقة (المخطوط المقبول من SOAS مقروء كاملًا — الملف abdel-haleem-2020-qs19.md)؛ والمخطط يبقى مسودة. وترجمتا ID/EN لكل مقطع على نمط الخلاصة + الإحالة إلى نموذج نويفيرت الرئيس وتبقيان مسودة. وتحذير سيناي (2017) سارٍ.
````
String baru (persis):
````
الاستخراج ولا يُعاد بناؤه. والنسبة موثّقة (المخطوط المقبول من SOAS مقروء كاملًا — الملف abdel-haleem-2020-qs19.md)؛ والمخطط يبقى مسودة. وترجمتا ID/EN لكل مقطع على نمط الخلاصة + الإحالة إلى نموذج نويفيرت الرئيس وتبقيان مسودة. وتحذير سيناي (2017) سارٍ. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 111): عبد الحليم 2020، ‏JQS ‏22.2، ص 60–85، ‏DOI ‏10.3366/jqs.2020.0425، المخطوط المقبول من ‏SOAS مقروء كاملًا (1.736 سطرًا؛ والنسخة المنشورة لم تُقرأ) — 16 قسمًا في جزأين 1–65 / 66–98، ليست حلقة؛ والقسم 15 = 88–96 مع التباين “89–96” (الفهرس) مقابل “88–96” (العنوان والمناقشة) مدون أعلاه؛ وتحفظ ترقيم المخطوط مقابل النسخة المنشورة والجدول 1 الغائب عن الاستخراج مدونان أعلاه؛ والمخطط يبقى مسودة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
````

**111-maryamAbdelHaleem-btn-html** — `button` (html)

Jangkar lama (persis):
````
data-i18n="btnMaryamAbdelHaleem">Maryam (19) — varian Abdel Haleem 2020, 16 seksi 2 bagian, bukan cincin (DRAF)</button>
````
String baru (persis):
````
data-i18n="btnMaryamAbdelHaleem">Maryam (19) — varian Abdel Haleem 2020, 16 seksi 2 bagian, bukan cincin (TERVALIDASI atribusi; skema tetap DRAF)</button>
````

**111-maryamAbdelHaleem-btn-id** — `button` (i18n-id)

Jangkar lama (persis):
````
btnMaryamAbdelHaleem: "Maryam (19) — varian Abdel Haleem 2020, 16 seksi 2 bagian, bukan cincin (DRAF)"
````
String baru (persis):
````
btnMaryamAbdelHaleem: "Maryam (19) — varian Abdel Haleem 2020, 16 seksi 2 bagian, bukan cincin (TERVALIDASI atribusi; skema tetap DRAF)"
````

**111-maryamAbdelHaleem-btn-en** — `button` (i18n-en)

Jangkar lama (persis):
````
btnMaryamAbdelHaleem: "Maryam (19) — Abdel Haleem 2020 variant, 16 sections in 2 parts, not a ring (DRAFT)"
````
String baru (persis):
````
btnMaryamAbdelHaleem: "Maryam (19) — Abdel Haleem 2020 variant, 16 sections in 2 parts, not a ring (VALIDATED attribution; scheme stays DRAFT)"
````

**111-maryamAbdelHaleem-btn-ar** — `button` (i18n-ar)

Jangkar lama (persis):
````
btnMaryamAbdelHaleem: "مريم (19) — صيغة عبد الحليم 2020، 16 قسمًا في جزأين، ليست حلقة (مسودة)"
````
String baru (persis):
````
btnMaryamAbdelHaleem: "مريم (19) — صيغة عبد الحليم 2020، 16 قسمًا في جزأين، ليست حلقة (موثّقة النسبة؛ المخطط يبقى مسودة)"
````

**111-maryamAbdelHaleem-modelnames** — `MODEL_NAMES` (MODEL_NAMES)

Jangkar lama (persis):
````
maryamAbdelHaleem:"Maryam (19) — varian Abdel Haleem 2020 (DRAF)"
````
String baru (persis):
````
maryamAbdelHaleem:"Maryam (19) — varian Abdel Haleem 2020 (TERVALIDASI atribusi)"
````

## §3. Bagian B — PENYERAGAMAN LENCANA (115–116, BUKAN kenaikan status)

Verifikasi awal dari salinan live: `mapStatus` `muddaththirCuypers` dan `buruj` **memang masih kosong** (keduanya terkonfirmasi tanpa field `mapStatus`), jadi penyeragaman dapat disusun — bukan laporan 'sudah terisi'.

### Butir 115 — `muddaththirCuypers` (QS 74 Al-Muddaththir (Cuypers dkk. 2014, rinci)) — PENYERAGAMAN LENCANA

- Ekstraksi live: `mapStatus` **kosong** (terverifikasi); pivotIndex: 6, 12 segmen.
- Source + modelNote live SUDAH menyatakan atribusi TERVALIDASI — keduanya TIDAK diubah (lihat §5). Yang diseragamkan hanya `mapStatus` + judul + tombol + `MODEL_NAMES`.

**115-muddaththirCuypers-mapstatus** — `mapStatus` (RING_MODELS)

Jangkar lama (persis):
````
      muddaththirCuypers: {
        pivotIndex: 6,
````
String baru (persis):
````
      muddaththirCuypers: {
        mapStatus: "validated",
        pivotIndex: 6,
````

**115-muddaththirCuypers-title-id** — `title` (id)

Jangkar lama (persis):
````
Al-Muddaththir (QS 74) — Cuypers dkk. 2014: cincin AXA', pusat ayat 31 (DRAF)
````
String baru (persis):
````
Al-Muddaththir (QS 74) — Cuypers dkk. 2014: cincin AXA', pusat ayat 31 (TERVALIDASI atribusi; skema tetap DRAF)
````

**115-muddaththirCuypers-title-en** — `title` (en)

Jangkar lama (persis):
````
Al-Muddaththir (QS 74) — Cuypers et al. 2014: AXA' ring, centre verse 31 (DRAFT)
````
String baru (persis):
````
Al-Muddaththir (QS 74) — Cuypers et al. 2014: AXA' ring, centre verse 31 (VALIDATED attribution; scheme stays DRAFT)
````

**115-muddaththirCuypers-title-ar** — `title` (ar)

Jangkar lama (persis):
````
المدثر (74) — كويبرس وآخرون 2014: حلقة AXA'، المركز الآية 31 (مسودة)
````
String baru (persis):
````
المدثر (74) — كويبرس وآخرون 2014: حلقة AXA'، المركز الآية 31 (موثّقة النسبة؛ المخطط يبقى مسودة)
````

**115-muddaththirCuypers-btn-html** — `button` (html)

Jangkar lama (persis):
````
data-i18n="btnMuddaththirCuypers">Al-Muddaththir (74) — Cuypers dkk. 2014, cincin AXA', pusat ay. 31 (DRAF)</button>
````
String baru (persis):
````
data-i18n="btnMuddaththirCuypers">Al-Muddaththir (74) — Cuypers dkk. 2014, cincin AXA', pusat ay. 31 (TERVALIDASI atribusi; skema tetap DRAF)</button>
````

**115-muddaththirCuypers-btn-id** — `button` (i18n-id)

Jangkar lama (persis):
````
btnMuddaththirCuypers: "Al-Muddaththir (74) — Cuypers dkk. 2014, cincin AXA', pusat ay. 31 (DRAF)"
````
String baru (persis):
````
btnMuddaththirCuypers: "Al-Muddaththir (74) — Cuypers dkk. 2014, cincin AXA', pusat ay. 31 (TERVALIDASI atribusi; skema tetap DRAF)"
````

**115-muddaththirCuypers-btn-en** — `button` (i18n-en)

Jangkar lama (persis):
````
btnMuddaththirCuypers: "Al-Muddaththir (74) — Cuypers et al. 2014, AXA' ring, centre v. 31 (DRAFT)"
````
String baru (persis):
````
btnMuddaththirCuypers: "Al-Muddaththir (74) — Cuypers et al. 2014, AXA' ring, centre v. 31 (VALIDATED attribution; scheme stays DRAFT)"
````

**115-muddaththirCuypers-btn-ar** — `button` (i18n-ar)

Jangkar lama (persis):
````
btnMuddaththirCuypers: "المدثر (74) — كويبرس وآخرون 2014، حلقة AXA'، المركز الآية 31 (مسودة)"
````
String baru (persis):
````
btnMuddaththirCuypers: "المدثر (74) — كويبرس وآخرون 2014، حلقة AXA'، المركز الآية 31 (موثّقة النسبة؛ المخطط يبقى مسودة)"
````

**115-muddaththirCuypers-modelnames** — `MODEL_NAMES` (MODEL_NAMES)

Jangkar lama (persis):
````
muddaththirCuypers:"Al-Muddaththir (74) — Cuypers dkk. 2014 (DRAF)"
````
String baru (persis):
````
muddaththirCuypers:"Al-Muddaththir (74) — Cuypers dkk. 2014 (TERVALIDASI atribusi)"
````

### Butir 116 — `buruj` (QS 85 Al-Buruj (utama Cuypers 2001)) — PENYERAGAMAN LENCANA

- Ekstraksi live: `mapStatus` **kosong** (terverifikasi); pivotIndex: 3, 7 segmen.
- Source live berakhir `; status model DRAF` — diselaraskan ke pola `layl` (`status model: atribusi TERVALIDASI; skema DRAF`). ModelNote live SUDAH menyatakan atribusi TERVALIDASI — TIDAK diubah. Judul/tombol live sudah berbunyi `(DRAF sebagai model; atribusi TERVALIDASI)` — diganti ke sufiks baku §9A 81/82.

**116-buruj-mapstatus** — `mapStatus` (RING_MODELS)

Jangkar lama (persis):
````
      buruj: {
        pivotIndex: 3,
````
String baru (persis):
````
      buruj: {
        mapStatus: "validated",
        pivotIndex: 3,
````

**116-buruj-title-id** — `title` (id)

Jangkar lama (persis):
````
Struktur cermin — Al-Buruj (QS 85), Cuypers 2001: ABC / x / C′B′A′ — pusat x 10–11 (DRAF sebagai model; atribusi TERVALIDASI)
````
String baru (persis):
````
Struktur cermin — Al-Buruj (QS 85), Cuypers 2001: ABC / x / C′B′A′ — pusat x 10–11 (TERVALIDASI atribusi; skema tetap DRAF)
````

**116-buruj-title-en** — `title` (en)

Jangkar lama (persis):
````
Mirror structure — Al-Buruj (QS 85), Cuypers 2001: ABC / x / C′B′A′ — centre x 10–11 (DRAFT as a model; attribution VALIDATED)
````
String baru (persis):
````
Mirror structure — Al-Buruj (QS 85), Cuypers 2001: ABC / x / C′B′A′ — centre x 10–11 (VALIDATED attribution; scheme stays DRAFT)
````

**116-buruj-title-ar** — `title` (ar)

Jangkar lama (persis):
````
البنية المرآتية — البروج (85)، كويبرس 2001: ABC / x / C′B′A′ — المركز x ‏10–11 (مسودة بوصفه نموذجًا؛ النسبة موثّقة)
````
String baru (persis):
````
البنية المرآتية — البروج (85)، كويبرس 2001: ABC / x / C′B′A′ — المركز x ‏10–11 (موثّقة النسبة؛ المخطط يبقى مسودة)
````

**116-buruj-source-id** — `source` (id)

Jangkar lama (persis):
````
Michel Cuypers, «Structures rhétoriques des sourates 85 à 90», Annales islamologiques 35 (2001), hlm. 27–99, IFAO — §1 QS 85 di hlm. 27–39, teks primer PDF IFAO dibaca langsung (http://www.ifao.egnet.net/anisl/35/3); status model DRAF
````
String baru (persis):
````
Michel Cuypers, «Structures rhétoriques des sourates 85 à 90», Annales islamologiques 35 (2001), hlm. 27–99, IFAO — §1 QS 85 di hlm. 27–39, teks primer PDF IFAO dibaca langsung (http://www.ifao.egnet.net/anisl/35/3); status model: atribusi TERVALIDASI; skema DRAF
````

**116-buruj-source-en** — `source` (en)

Jangkar lama (persis):
````
Michel Cuypers, 'Structures rhétoriques des sourates 85 à 90', Annales islamologiques 35 (2001), pp. 27–99, IFAO — §1 on QS 85 at pp. 27–39, the IFAO PDF primary text read directly (http://www.ifao.egnet.net/anisl/35/3); DRAFT model status
````
String baru (persis):
````
Michel Cuypers, 'Structures rhétoriques des sourates 85 à 90', Annales islamologiques 35 (2001), pp. 27–99, IFAO — §1 on QS 85 at pp. 27–39, the IFAO PDF primary text read directly (http://www.ifao.egnet.net/anisl/35/3); model status: attribution VALIDATED; scheme DRAFT
````

**116-buruj-source-ar** — `source` (ar)

Jangkar lama (persis):
````
ميشيل كويبرس، «Structures rhétoriques des sourates 85 à 90»، Annales islamologiques ‏35 (2001)، ص 27–99، IFAO — الفقرة 1 عن سورة 85 في ص 27–39، والنص الأولي من ملف IFAO مقروء مباشرة (http://www.ifao.egnet.net/anisl/35/3)؛ حالة النموذج مسودة
````
String baru (persis):
````
ميشيل كويبرس، «Structures rhétoriques des sourates 85 à 90»، Annales islamologiques ‏35 (2001)، ص 27–99، IFAO — الفقرة 1 عن سورة 85 في ص 27–39، والنص الأولي من ملف IFAO مقروء مباشرة (http://www.ifao.egnet.net/anisl/35/3)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة
````

**116-buruj-btn-html** — `button` (html)

Jangkar lama (persis):
````
data-i18n="btnBuruj">Al-Buruj (85) — ABC/x/C′B′A′ Cuypers 2001 (DRAF sebagai model; atribusi TERVALIDASI)</button>
````
String baru (persis):
````
data-i18n="btnBuruj">Al-Buruj (85) — ABC/x/C′B′A′ Cuypers 2001 (TERVALIDASI atribusi; skema tetap DRAF)</button>
````

**116-buruj-btn-id** — `button` (i18n-id)

Jangkar lama (persis):
````
btnBuruj: "Al-Buruj (85) — ABC/x/C′B′A′ Cuypers 2001 (DRAF sebagai model; atribusi TERVALIDASI)"
````
String baru (persis):
````
btnBuruj: "Al-Buruj (85) — ABC/x/C′B′A′ Cuypers 2001 (TERVALIDASI atribusi; skema tetap DRAF)"
````

**116-buruj-btn-en** — `button` (i18n-en)

Jangkar lama (persis):
````
btnBuruj: "Al-Buruj (85) — ABC/x/C′B′A′, Cuypers 2001 (DRAFT as a model; attribution VALIDATED)"
````
String baru (persis):
````
btnBuruj: "Al-Buruj (85) — ABC/x/C′B′A′, Cuypers 2001 (VALIDATED attribution; scheme stays DRAFT)"
````

**116-buruj-btn-ar** — `button` (i18n-ar)

Jangkar lama (persis):
````
btnBuruj: "البروج (85) — ABC/x/C′B′A′، كويبرس 2001 (مسودة بوصفه نموذجًا؛ النسبة موثّقة)"
````
String baru (persis):
````
btnBuruj: "البروج (85) — ABC/x/C′B′A′، كويبرس 2001 (موثّقة النسبة؛ المخطط يبقى مسودة)"
````

**116-buruj-modelnames** — `MODEL_NAMES` (MODEL_NAMES)

Jangkar lama (persis):
````
buruj:"Al-Buruj (85) — Cuypers 2001 (DRAF)"
````
String baru (persis):
````
buruj:"Al-Buruj (85) — Cuypers 2001 (TERVALIDASI atribusi)"
````

## §4. Bagian C — KONTINGEN 114 (`maryamCZ`, tetap DRAF)

Hasil pemeriksaan: klaim **ADA** — 'atribusi TERVALIDASI' muncul 2× per bahasa di live (source + head modelNote). Maka disusun 6 penggantian persempitan di bawah. Judul, tombol, `MODEL_NAMES`, dan `mapStatus` (tetap tanpa field) TIDAK diubah.

**114-maryamCZ-source-id** — `source` (id)

Jangkar lama (persis):
````
; atribusi TERVALIDASI untuk yang terbaca itu, skema DRAF
````
String baru (persis):
````
; atribusi DRAF — yang terbaca hanya pratinjau (Pendahuluan + General Outline + General Conclusion); bab analisis belum dibaca; tiga sekuens adopsi Blachère, bukan analisis penulis sendiri; skema DRAF
````

**114-maryamCZ-source-en** — `source` (en)

Jangkar lama (persis):
````
; attribution VALIDATED for what was read, scheme DRAFT
````
String baru (persis):
````
; attribution DRAFT — only the preview was read (Introduction + General Outline + General Conclusion); the analysis chapters have not been read; the three sequences adopt Blachère, they are not the authors' own analysis; scheme DRAFT
````

**114-maryamCZ-source-ar** — `source` (ar)

Jangkar lama (persis):
````
؛ النسبة موثّقة لما قُرئ، والمخطط مسودة
````
String baru (persis):
````
؛ النسبة مسودة — المقروء معاينة فقط (المقدمة و«General Outline» و«General Conclusion»)؛ وفصول التحليل لم تُقرأ؛ والتسلسلات الثلاثة اعتماد على بلاشير لا تحليل خاص بالمؤلفين؛ والمخطط مسودة
````

**114-maryamCZ-note-head-id** — `modelNote` (head-id)

Jangkar lama (persis):
````
Atribusi TERVALIDASI (Pendahuluan + Kesimpulan Umum dibaca langsung); skema tetap DRAF.
````
String baru (persis):
````
Atribusi DRAF — yang terbaca hanya pratinjau (Pendahuluan + General Outline + General Conclusion); bab analisis belum dibaca; sekuens adopsi Blachère; skema tetap DRAF.
````

**114-maryamCZ-note-head-en** — `modelNote` (head-en)

Jangkar lama (persis):
````
Attribution VALIDATED (the Introduction + General Conclusion read directly); the scheme remains DRAFT.
````
String baru (persis):
````
Attribution DRAFT — only the preview was read (the Introduction + General Outline + General Conclusion); the analysis chapters have not been read; the sequences adopt Blachère; the scheme remains DRAFT.
````

**114-maryamCZ-note-head-ar** — `modelNote` (head-ar)

Jangkar lama (persis):
````
النسبة موثّقة ‏(المقدمة والخاتمة العامة مقروءتان مباشرة)؛ والمخطط يبقى مسودة.
````
String baru (persis):
````
النسبة مسودة — المقروء معاينة فقط ‏(المقدمة والخاتمة العامة)؛ وفصول التحليل لم تُقرأ؛ والتسلسلات اعتماد على بلاشير؛ والمخطط يبقى مسودة.
````

Catatan: 'CATATAN ATRIBUSI PENTING' di tengah modelNote (keputusan BUKU 2024 mengadopsi Blachère, bukan Zahniser 2021; bab analisis TIDAK termasuk pratinjau yang dibaca; rincian di bawah sekuens tidak diklaim) sudah benar dan TIDAK diubah.

## §5. Yang SUDAH ADA di live — tanpa penggantian (bukti, bukan klaim)

- **Caveat revisi buku Inggris 2018 (99–102):** sudah ada di modelNote live ID/EN/AR tiap model — 'Skema artikel Prancis 1999 ini mungkin direvisi buku 2018 (hlm. 226/236/239/240) yang belum terbaca.' (hlm. 226 = `adiyat`, 236 = `takathur`, 239 = `asr`, 240 = `humazah`; EN/AR setara). Karena itu payload ini TIDAK menambah kalimat caveat 2018.
- **99–101 BUKAN cincin:** sudah ada di head modelNote live — `adiyat`: 'BUKAN cincin tingkat surah. Cuypers: dua morceau… sumpah (1–5) dan apodosis (6–11)'; `takathur`: 'BUKAN cincin… Cuypers menolak pembagian empat pasang ayat Neuwirth; tiga segmen…'; `asr`: 'BUKAN cincin… dua unit antithetis… Blachère menduga ay. 3… tambahan belakangan; Cuypers membacanya sebagai efek gaya'. **102:** 'Satu-satunya cincin Cuypers pada gelombang ini… Anggota pusat ay. 5… Pembagian ini sama persis dengan Neuwirth (hlm. 233).' + varian HO tetap DRAF (tidak disentuh).
- **110 dissent Zellentin:** sudah ada di modelNote live ('HUBUNGAN DENGAN ZELLENTIN 2021: Zellentin … juga menolak struktur Cuypers … kesepakatannya dengan Asnawi terbatas pada penolakan terhadap Cuypers.').
- **111 caveat:** sudah ada di modelNote live — 'DISKREPANSI NASKAH: daftar isi seksi menulis seksi 15 sebagai “89–96”, tetapi judul seksi dan pembahasannya 88–96 — dipakai 88–96.'; 'PAGINASI: nomor halaman yang dikutip adalah nomor halaman NASKAH, bukan VoR (hlm. 60–85)…'; 'Table 1 yang dirujuk penulis … tidak muncul dalam ekstraksi dan tidak direkonstruksi.'
- **115:** source live '…; atribusi TERVALIDASI, skema DRAF' dan modelNote 'Atribusi TERVALIDASI (PDF StRBS 37 dibaca penuh); skema tetap DRAF' — tidak diubah.
- **116:** modelNote live 'Status pusat 10–11 TIDAK berubah: TERVALIDASI sebagai atribusi Cuypers dari primer AnIsl 35 yang dibaca langsung — status itu soal atribusi, bukan kebenaran skema.' — tidak diubah.

## §6. Hasil uji cermin (seluruh 135 penggantian)

- Salinan cermin: `/tmp/payload85-116/mirror.html` (dihasilkan `build.py` dari salinan live; live TIDAK disentuh — `md5` live tetap `5a251a72a2515038ba4e11c0ab73adde`, mtime 2026-12-02 05:24 UTC).
- Per op: jangkar lama tepat 1× sebelum diganti dan 0× sesudahnya (kecuali 21 op perpanjangan — jangkar lama tersisa 1× hanya sebagai awalan string baru); string baru tepat 1× per lokasi. **135/135 op lolos.**
- `node --check` atas isi `<script>` yang diekstrak: live rc=0, cermin rc=0 (1 blok `<script>`, 2.528.607 karakter live → 2.544.393 karakter cermin).
- Kunci `RING_MODELS`: 117 live = 117 cermin (via `MODEL_NAMES`, 117 entri).
- `mapStatus: "validated"`: 24 live → 32 cermin (+8 = 6 kenaikan + 2 penyeragaman; butir 114 menambah 0).
- `pivotIndex` + `pivotPair`: IDENTIK live vs cermin untuk semua 117 kunci; jumlah segmen IDENTIK untuk semua 117 kunci (target: 2/3/2/3/4/16/12/7/3).
- Hero `<b>117</b>`: 1× live = 1× cermin (tetap); `RING_FOR_SURAH`: IDENTIK.
- Diff live vs cermin: 59 baris live berubah + 8 baris sisipan (`mapStatus`); semua baris berubah berada di wilayah izin (blok target, tombol HTML, 3 kamus I18N, `MODEL_NAMES`); **tidak ada satu pun baris berubah pada/after field `segments`** — Arab dan segmen utuh.
- Catatan metode verifikasi: eval objek `RING_MODELS` utuh tidak dipakai — pelacak kurung naif kehilangan sinkron pada string prosa model `nuh` (apostrof di dalam nilai) sehingga berhenti prematur; verifikasi kunci/pivot/segmen dilakukan per blok (scanner segar per kunci, terbukti benar) + `node --check` atas keseluruhan `<script>`. Ini keterbatasan alat uji, bukan masalah data.

## §7. Yang TIDAK disentuh

- Live prototipe (`~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`): tidak ada edit; tidak ada `artifact.edit`; tanpa GitHub/email/Agent37; tanpa sentuhan kerja main chat.
- Varian HO `adiyatHO`/`takathurHO`/`asrHO`/`humazahHO` (butir 104–107, tetap DRAF); model lain di luar 9 kunci di atas; `RING_FOR_SURAH`; hero; `layBadge` Lapisan Munasabah ('5 LAPISAN TERVALIDASI SEBAGAI LAPISAN · 2 LAPISAN DRAF (RANTAI AL-GHARNATHI + PASANGAN 19↔42)') — itu lencana lapisan munasabah, bukan model cincin; frasa '5 lapisan TERVALIDASI · 2 lapisan DRAF' dalam riwayat keputusan §9A 31 adalah catatan historis dan tidak diubah.
- Ringkasan validasi Bagian 4 (`renderValSummary`) dihitung dinamis dari `mapStatus`, jadi ikut berubah sendiri sesudah penerapan — tidak ada angka hardcode yang perlu diubah.

## §8. Catatan untuk koordinator (di luar cakupan payload ini — perlu putusan terpisah)

1. **Butir 115 — kalimat B-06 yang kedaluwarsa.** Ekor modelNote `muddaththirCuypers` masih berbunyi '…keputusan pengguna atas pertanyaan B-06 (apakah satu primer cukup untuk TERVALIDASI atribusi) masih menunggu' (ID/EN/AR). Kalimat ini bertentangan dengan §9A 38 yang sudah memutuskan atribusi TERVALIDASI. Payload ini sengaja TIDAK mengubahnya (di luar 'penyesuaian tombol/lencana'); ajukan sebagai putusan perbaikan catatan terpisah bila perlu.
2. **Tidak ada penghambat penerapan.** Semua 135 jangkar ditemukan tepat 1× di live; tidak ada jangkar yang ditebak atau dipaksa.

## §9. Cara menerapkan (untuk applier)

1. Salin live ke kerja (jangan edit salinan `ts-spaces` langsung bila ada jalur artifact).
2. Terapkan op §2–§4 berurutan per nomor op; tiap op: cari jangkar lama persis (harus 1×), ganti dengan string baru persis (harus 1× sesudahnya).
3. Verifikasi ulang: ekstrak `<script>`, `node --check` harus lolos; hitung `mapStatus: "validated"` = 32; hero tetap 117; kunci `RING_MODELS` 117; `pivotIndex`/`pivotPair`/segmen identik (bandingkan dengan salinan live).
4. Audit machine-readable: `ops.json` + `verify.json` (salinan di `/tmp/payload85-116/`; skrip uji `build.py` di direktori yang sama).

---

**Lampiran — catatan tim penyusun (bukan bagian payload):**
- adiyat: caveat revisi buku Inggris 2018 SUDAH ADA di modelNote live ID/EN/AR (hlm. 226/236/239/240 per model) — tanpa penggantian baru.
- takathur: caveat revisi buku Inggris 2018 SUDAH ADA di modelNote live ID/EN/AR (hlm. 226/236/239/240 per model) — tanpa penggantian baru.
- asr: caveat revisi buku Inggris 2018 SUDAH ADA di modelNote live ID/EN/AR (hlm. 226/236/239/240 per model) — tanpa penggantian baru.
- humazah: caveat revisi buku Inggris 2018 SUDAH ADA di modelNote live ID/EN/AR (hlm. 226/236/239/240 per model) — tanpa penggantian baru.
- 99-101: pernyataan BUKAN cincin SUDAH ADA di modelNote live (adiyat/takathur/asr); 102: konsentris + pusat ay. 5 + Neuwirth hlm. 233 SUDAH ADA — tanpa penggantian baru.
- 111: diskrepansi S15 89-96 vs 88-96, caveat paginasi naskah ≠ VoR, Table 1 SUDAH ADA di modelNote live — tanpa penggantian baru.
- 110: dissent Zellentin SUDAH ADA di modelNote live — tanpa penggantian baru.
- 114: klaim 'atribusi TERVALIDASI' ADA 2x per bahasa di maryamCZ (source + modelNote head) — dipersempit (Bagian C).
- layBadge Lapisan Munasabah (5 TERVALIDASI · 2 DRAF, rantai al-Gharnathi + pasangan 19↔42) TIDAK disentuh: itu lencana lapisan munasabah, bukan model cincin; frasa '5 lapisan TERVALIDASI' di riwayat keputusan §9A 31 adalah catatan historis — tidak diubah.
- 115: source + modelNote muddaththirCuypers TIDAK diubah — keduanya sudah menyatakan atribusi TERVALIDASI (source: 'atribusi TERVALIDASI, skema DRAF'; modelNote: 'Atribusi TERVALIDASI (PDF StRBS 37 dibaca penuh); skema tetap DRAF'). CATATAN UNTUK KOORDINATOR (di luar cakupan): ekor modelNote masih berbunyi 'keputusan pengguna atas pertanyaan B-06 ... masih menunggu' — bertentangan dengan §9A 38 yang sudah memutuskan atribusi TERVALIDASI; perlu putusan terpisah, bukan payload ini.
- 116: modelNote buruj TIDAK diubah — sudah menyatakan atribusi TERVALIDASI ('Status pusat 10–11 TIDAK berubah: TERVALIDASI sebagai atribusi Cuypers ...').
- 114: TIDAK ada perubahan judul/tombol/MODEL_NAMES/mapStatus — tetap (DRAF). CATATAN ATRIBUSI PENTING di tengah modelNote (keputusan BUKU 2024 mengadopsi Blachère, bukan Zahniser 2021; bab analisis TIDAK termasuk pratinjau) sudah benar dan TIDAK diubah.
