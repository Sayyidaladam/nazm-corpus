# Laporan Tim D — Gelombang 12: QS 29/30 (Verifikasi Tamhid Urdu Vol. 6 QS 29 + Analysis QS 30)

**Tim:** D — Gelombang 12, Lab Geometri Al-Qur'an
**Tanggal kerja:** 2026-12-08 (PST)
**Status:** RISET proposal-only. Tidak ada perubahan pada prototipe, standar, atau GitHub.
**Berkas laporan:** `hidden_files/validasi-otomatis-gelombang12-tim-D-qs29-qs30.md` (berkas ini)

## Ringkasan eksekutif

1. **(a) Verifikasi ulang OCR tamhid Urdu Vol. 6 QS 29 — MENGONFIRMASI §9A 232 persis.** Teks OCR primer (`tadabbur-e-quran-vol-6_djvu.txt`, baris 201–316) dibaca ulang lewat `browser.open` 2026-12-08. Judul bagian (ب) "مطالب کا تجزیہ" terkonfirmasi di OCR primer; **2 dari 8 rentang terbaca legibel di OCR primer (14–40 dan 53–55)**; **6 rentang lainnya hanya terbukti dari reproduksi blogspot (sekunder)** — angka-angkanya tidak dapat dipulihkan secara meyakinkan dari OCR primer karena garbled. Tidak ada perubahan status `ankabutIslahi` (tetap TERVALIDASI atribusi, §9A 232).
2. **(b) Analysis QS 30 + badan tafsir QS 30 — TIDAK ADA saksi pasangan kedua.** Dalam seluruh QS 30 (PDF hlm. 1–41) hanya ada **2 penyebutan al-'Ankabūt**: (i) kalimat blok pembuka yang sudah tercatat ("counterpart of the previous sūrah", PDF hlm. 1) dan (ii) satu rujukan silang tingkat-ayat di badan tafsir QS 30:33–34 → QS 29:66 (PDF hlm. 26 = cetak hlm. 26). Rujukan (ii) adalah korespondensi tema (syukur/ingkār nikmat), **bukan** pernyataan pasangan — tidak memakai formula "pair"/"counterpart" tingkat-surah. **Analysis of the Discourse QS 30 sendiri tidak menyebut al-'Ankabūt sama sekali.** Pasangan 29–30 tetap bersaksi SATU SISI (dari sisi QS 30 saja); L1 tetap 42 pasangan; tidak ada perubahan status.
3. **Verifikasi visual halaman cetak tamhid Urdu Vol. 6 (BookReader) — TERBLOKIR** (butuh live browser + kemungkinan login; Tim D tidak memilikinya). Langkah-langkah yang masih dibutuhkan dirinci di §(a).4 di bawah.

---

## (a) Verifikasi ulang OCR tamhid Urdu Vol. 6 QS 29

### (a).1 Sumber yang dibaca

| Sumber | Status | Cara baca |
|---|---|---|
| OCR primer: archive.org item `tadabbur-e-quran`, berkas `tadabbur-e-quran-vol-6_djvu.txt` (29.466 baris) | **Primer-digit** | `browser.open` 2026-12-08 22:47 UTC, baris 201–316 dibaca langsung |
| Reproduksi sekunder: `urdu-daira-maarif-e-quran.blogspot.com/2017/11/29.html` ("29۔ سورہ العنکبوت : تعارف، مضامین اور مطالب کا تجزیہ — مولانا امین احسن اصلاحی") | **Sekunder** (verbatim, mengutip "تدبر قرآن از امین احسن اصلاحی") | `browser.open` 2026-12-08, dibaca penuh (51 baris) |
| BookReader visual halaman cetak Vol. 6 | **Belum dilakukan** | Butuh live browser — lihat §(a).4 |

### (a).2 Hasil per rentang — bagian (ب) "مطالب کا تجزیہ"

Judul bagian terkonfirmasi di OCR primer (baris 245: "ب ۔مودو کے طال بکاتجزہ" — garbled tetapi dikenali sebagai (ب) مطالب کا تجزیہ). Kedelapan rentang menurut reproduksi sekunder (angka bersih, sekunder) vs keterbacaan di OCR primer:

| # | Rentang (varian B) | OCR primer (baris) | Penilaian |
|---|---|---|---|
| 1 | 1–6 (cetakan: 1–7) | L249: "( ۔) اس تفییق..." — penanda butir garbled, **angka rentang tidak terbaca** | **Sekunder-only** (angka dari blogspot). Prosa tentang ujian di jalan kebenaran dikenali secara tematik, tetapi angka 1–7 tidak dapat dipulihkan dari OCR. |
| 2 | 7–13 | L260: "(۔-۲) فالدین..." — hanya fragmen digit "۲" yang tampak; **angka 7–13 tidak terbaca meyakinkan** | **Sekunder-only.** Prosa tentang ketaatan kepada orang tua dikenali (L266–268). |
| 3 | 14–40 | L270: "(م۱۔ ۰م )حفرت یج حضفرت برا 7..." — digit ۱ / ۴ / ۰ tampak (urutan teracak oleh OCR bidi); prosa menyebut Nūḥ, Ibrāhīm, Lūṭ, 'Ād, Thamūd — cocok dengan isi butir 3 | **Legibel primer** (dengan catatan: digit terbaca terpecah/terbalik urutan, tetapi dapat dipulihkan sebagai 14–40 bersama konteks prosa). |
| 4 | 41–45 | L280: "رام ۵م) ان گن..." — hanya "۵" yang jelas; **"41–45" tidak dapat dipulihkan** | **Sekunder-only.** Prosa perumpamaan sarang laba-laba dikenali secara tematik. |
| 5 | 46–52 | L292: "رہم 1)۰ تحضرت..." — fragmen digit tidak membentuk "46–52" | **Sekunder-only.** Prosa tentang bantahan atas kerasulan dikenali. |
| 6 | 53–55 | L298: "(۵۔ھ ۵) ہاب..." — digit ۵ dan ۵ tampak, "ھ" tengah konsisten dengan ۳ ("۵۳-۵۵"); prosa tentang orang yang tergesa meminta azab | **Legibel primer** (dengan catatan yang sama seperti butir 3: bentuk digit terdistorsi tetapi dapat dipulihkan). |
| 7 | 56–60 | L304: "...بت۳( لگ سے..." — fragmen digit tidak membentuk "56–60" | **Sekunder-only.** Prosa tentang hijrah dikenali. |
| 8 | 61–69 | L308: tanpa angka rentang yang dikenali | **Sekunder-only.** Prosa penutup surah dikenali. |

**Rekap (a): 2/8 legibel primer (14–40, 53–55); 6/8 sekunder-only.** Hasil ini **identik** dengan temuan Gelombang 11 Tim B yang dicatat §9A 232 ("OCR primer mengonfirmasi struktur/prosa dan 2 dari 8 rentang terbaca legibel (14–40, 53–55)"). Verifikasi ulang ini tidak mengubah apa pun pada §9A 232 maupun pada model `ankabutIslahi`.

**Batas verifikasi teks:** OCR primer Vol. 6 ini berkualitas buruk pada halaman tamhid (banyak baris garbled, digit Urdu terpecah/terbalik karena arah bidi). Yang dapat dipastikan dari teks OCR hanyalah: (i) keberadaan bagian (ب) beserta 8 butirnya, (ii) prosa tiap butir yang dikenali secara tematik, dan (iii) angka 2 rentang di atas. Angka 6 rentang lainnya **bergantung penuh pada reproduksi sekunder** sampai verifikasi visual dilakukan.

### (a).3 Catatan: reproduksi sekunder (blogspot) — angka bersih

Reproduksi blogspot memuat kedelapan rentang dengan bersih (verbatim, tanpa normalisasi oleh Tim D):

- (١۔ ٧) 1–7 · (٧۔ ١٣) 7–13 · (١٤۔ ٤٠) 14–40 · (٤١۔ ٤٥) 41–45 · (٤٦۔ ٥٢) 46–52 · (٥٣۔ ٥٥) 53–55 · (٥٦۔ ٦٠) 56–60 · (٦١۔ ٦٩) 61–69.

Ini adalah sumber angka yang dipakai §9A 232 (varian B ternormalisasi 1–6 untuk butir 1). Statusnya tetap **sekunder** — bukan bukti primer.

### (a).4 Langkah BookReader yang masih dibutuhkan — TERBLOKIR

Verifikasi VISUAL halaman cetak **belum dilakukan** dan **tidak diklaim** sudah dilakukan. Yang dibutuhkan (untuk agen dengan live browser):

1. **Item:** archive.org `tadabbur-e-quran` (Tadabbur-e-Quran Vol. 6, Urdu, Faran Foundation 2009).
2. **Lokasi:** tamhid QS 29 ada di lembar-lembar pembuka volume (Vol. 6 dimulai dengan QS 29; fihrist memuat entri "سورۃ العنکبوت ۲۹"). Nomor lembar (leaf) **tidak dapat ditetapkan dari fetch teks `djvu.txt` saja** — harus dilacak live: buka BookReader (`https://archive.org/details/tadabbur-e-quran`), gunakan "Search inside" untuk frasa "مطالب کا تجزیہ" atau navigasi dari fihrist ke awal QS 29, lalu maju ke halaman tamhid bagian (ب).
3. **Yang harus dicek pada gambar halaman cetak:** kedelapan angka rentang di bagian (ب) — 1–7, 7–13, 14–40, 41–45, 46–52, 53–55, 56–60, 61–69 — dibaca dari citra cetak (bukan OCR), plus konfirmasi bahwa segmen 1 tertulis 1–7 dan segmen 2 tertulis 7–13 (ayat 7 di dua segmen; dasar varian B §9A 232).
4. **Kemungkinan login:** BookReader archive.org kadang meminta login untuk peminjaman (lending) pada item tertentu — bila diminta, laporkan dan jangan memaksakan.

---

## (b) Analysis QS 30 + rujukan silang ke QS 29

### (b).1 Sumber yang dibaca

- PDF lokal: `hidden_files/islahi-pdfs/_vol_6_sura_30_through_39.pdf`
- **md5:** `200b3ca986bef58cd60619e68da93b20`
- **536 halaman PDF.** QS 30 menempati PDF hlm. 1–41 (QS 31 Luqmān mulai PDF hlm. 42).
- Metode: `pdftotext -layout` → `/tmp/vol6.txt` (31.613 baris); `grep -i ankab` di seluruh volume, lalu dipersempit ke rentang QS 30 (baris 1–4.377). Perintah grep aman-exit-code (`grep -c ... || true`; penilaian dari output, bukan exit code).

### (b).2 Hasil: hanya 2 penyebutan al-'Ankabūt di seluruh QS 30

Sapu kata "Ankab" di rentang QS 30 menghasilkan tepat **2 baris** (baris 4 dan 2.699). Pola "forms a pair" **0×** di QS 30; "counterpart" 2× (baris 4 — pernyataan pasangan; baris 1.512 — pemakaian generik tentang pasangan di alam, bukan tentang QS 29).

**Temuan 1 — Blok pembuka (SUDAH TERCATAT, bukan temuan baru).**
- Lokasi: "Central Theme and Relation with Previous Sūrah", **PDF hlm. 1 = cetak hlm. 1**.
- Kutipan verbatim:
  > "This sūrah is the counterpart of the previous sūrah: al-'Ankabūt. Both have the same Qur'ānic name: Alif Lām Mīm. For this reason, there is not much difference in the central themes of the two. In the previous sūrah, in spite of the apparent trying circumstances, Muslims are given glad tidings of divine help and supremacy. […]"
- Ini adalah saksi satu-sisi pasangan 29–30 yang sudah dicatat (§9A 232 konteks; dossier pasangan).

**Temuan 2 — Rujukan silang tingkat-ayat di badan tafsir (BARU, penguat tematik — bukan saksi pasangan).**
- Lokasi: Section III: Verses (30–39), tafsir QS **30:33–34**, **PDF hlm. 26 = cetak hlm. 26** (footer "Sūrah al-Rūm 26" pada baris 2.663; baris 2.699 berada di halaman yang sama).
- Kutipan verbatim (teks Inggris; frasa Arab dalam PDF terbaca terpecah oleh `pdftotext`, yaitu lafaz 30:34 "فَتَمَتَّعُوا فَسَوْفَ تَعْلَمُونَ"):
  > "What is discussed in the words [fa-tamatta'ū fa-sawfa ta'lamūn] has already been brought up earlier in verse 66 of Sūrah al-'Ankabūt: they receive favours from God but thank others and in this way show ingratitude to His favours. It is then said in a very stern manner that in spite of their ingratitude they may benefit from God's favours but soon they will bear the consequences of this attitude."
- Isi: Islahi mengaitkan QS 30:34 ("fa-tamatta'ū fa-sawfa ta'lamūn" — bersenang-senanglah, maka kelak kamu akan tahu) dengan QS **29:66** ("li-yakfurū bimā ātaynāhum wa li-yatamatta'ū, fa-sawfa ya'lamūn" — agar mereka mengingkari nikmat Kami dan bersenang-senang; maka kelak mereka akan tahu). Motif yang sama: menerima nikmat Allah tetapi bersyukur kepada selain-Nya.

**Analysis of the Discourse QS 30 — TIDAK ADA penyebutan al-'Ankabūt.** Analysis (5 butir: 1–7, 8–18, 19–29, 30–45, 46–60) tidak menyebut QS 29 sama sekali. Jadi judul tugas "(b) Baca Analysis QS 30" terjawab negatif untuk Analysis itu sendiri; satu-satunya temuan tambahan berasal dari **badan tafsir**, bukan dari Analysis.

### (b).3 Penyebutan al-'Ankabūt lain di Vol. 6 — di luar QS 30 (dicatat agar sapu terdokumentasi, bukan temuan tugas)

- QS 31 (Luqmān): PDF hlm. 55 ("guidance has already been mentioned in verse 8 of Sūrah 'Ankabūt"), PDF hlm. 57 (kutipan 29:12 tentang orang tua), PDF hlm. 75 (penjelasan QS 31:15 merujuk QS 29).
- QS 33 (al-Aḥzāb): PDF hlm. 137 (praktik yang dirujuk di QS 29:2–3).
- Baris 28.900 volume: penyebutan lain di surah kemudian (di luar lingkup tugas ini).
- Semua ini adalah rujukan silang tingkat-ayat biasa, bukan pernyataan pasangan, dan berada di luar QS 30 — tidak memengaruhi penilaian pasangan 29–30.

### (b).4 Penilaian

- **Tidak ada saksi pasangan kedua.** Temuan 2 tidak memakai formula "pair"/"counterpart" tingkat-surah, tidak menyatakan hubungan pasangan antarsurah, dan tidak mengikuti pola singkat→rinci kanonik pasangan L1 (§9A 233). Temuan 2 adalah **korespondensi tema tingkat-ayat** (29:66 ∥ 30:34) — bernilai sebagai **penguat tematik** bahwa Islahi sendiri membaca kedua surah itu berkaitan, tetapi **tidak menaikkan** pasangan 29–30 dari satu-sisi menjadi dua-sisi dan **tidak mengubah L1** (tetap 42 pasangan).
- **Pasangan 29–30 tetap satu-sisi** (saksi hanya dari sisi QS 30, blok pembuka). Sisi QS 29 tidak dapat bersaksi dari edisi Inggris karena jalur Inggris QS 29 TERBLOKIR (terkonfirmasi positif, §9A 232: Vol. 5 Inggris berakhir QS 28, Vol. 6 Inggris mulai QS 30) — dan tamhid Urdu QS 29 bagian (ا) "عمود اور سابق سورۃ سے تعلق" membahas hubungan dengan surah sebelumnya (QS 28) dari sisi QS 29, bukan pasangan 29–30 secara eksplisit sebagai pasangan. (Catatan: pemeriksaan bagian (ا) Urdu bukan bagian tugas ini; bila kelak dibaca, ia menyangkut QS 28↔29, bukan 29↔30.)
- **Tidak ada perubahan hero/model.** Temuan ini menyangkut lapisan pasangan saja, bukan model.

---

## Penilaian keseluruhan Tim D

1. §9A 232 **terkonfirmasi ulang** pada kejujuran bukti digitnya (2/8 legibel primer; 6/8 sekunder-only). Tidak ada koreksi atas §9A 232.
2. Sapu QS 30 menambah **satu rujukan silang badan-teks 29:66 ∥ 30:34** sebagai penguat tematik pasangan 29–30 — layak dicatat di dossier pasangan (§3.3 / baris 29–30), **bukan** sebagai saksi pasangan kedua dan **bukan** perubahan status L1.
3. Verifikasi visual tamhid Urdu Vol. 6 tetap **TERBLOKIR** (butuh live browser BookReader). Ini satu-satunya butir terbuka dari tugas ini.

---

## Draf butir §9A 237 (proposal Tim D Gelombang 12 — BELUM DISETUJUI pengguna)

> **237. Verifikasi ulang tamhid Urdu QS 29 + sapu QS 30: tidak ada saksi pasangan kedua; satu rujukan silang badan-teks 29:66 ∥ 30:34 sebagai penguat tematik; verifikasi visual TERBLOKIR (DIUSULKAN — Tim D Gelombang 12, 2026-12-08).** **(a) Verifikasi ulang OCR tamhid Urdu QS 29:** teks OCR primer archive.org item `tadabbur-e-quran` (tadabbur-e-quran-vol-6_djvu.txt baris 201–316) dibaca ulang 2026-12-08 — mengonfirmasi §9A 232 persis: judul bagian (ب) "مطالب کا تجزیہ" terkonfirmasi di OCR primer; **2 dari 8 rentang terbaca legibel (14–40, 53–55)**; 6 rentang lainnya (1–6, 7–13, 41–45, 46–52, 56–60, 61–69) hanya terbukti dari reproduksi blogspot (sekunder) karena angka OCR primer garbled. Tidak ada perubahan pada model `ankabutIslahi` (tetap TERVALIDASI atribusi). **(b) Sapu QS 30 (PDF lokal Vol. 6 Inggris, md5 `200b3ca986bef58cd60619e68da93b20`, 536 hlm.; QS 30 = PDF hlm. 1–41):** hanya 2 penyebutan al-'Ankabūt — (i) blok pembuka yang sudah tercatat (PDF hlm. 1 = cetak hlm. 1): *"This sūrah is the counterpart of the previous sūrah: al-'Ankabūt"*; (ii) rujukan silang badan-teks baru, Section III (30–39), tafsir 30:33–34, PDF hlm. 26 = cetak hlm. 26: *"What is discussed in the words [fa-tamatta'ū fa-sawfa ta'lamūn] has already been brought up earlier in verse 66 of Sūrah al-'Ankabūt: they receive favours from God but thank others and in this way show ingratitude to His favours."* (29:66 ∥ 30:34, motif nikmat–ingkar yang sama). **Analysis of the Discourse QS 30 tidak menyebut al-'Ankabūt sama sekali; pola "forms a pair" 0× di QS 30.** **Penilaian:** rujukan (ii) adalah korespondensi tema tingkat-ayat, bukan pernyataan pasangan (tanpa formula pair/counterpart tingkat-surah, tanpa pola singkat→rinci) — dicatat di dossier pasangan sebagai **penguat tematik**, bukan saksi kedua; pasangan 29–30 tetap **satu-sisi** (dari sisi QS 30 saja); **L1 tetap 42 pasangan; tidak ada perubahan hero/model.** **Verifikasi visual halaman cetak tamhid Urdu Vol. 6 (BookReader, item `tadabbur-e-quran`) — TERBLOKIR:** butuh live browser (+ kemungkinan login); langkahnya: lacak lembar pembuka Vol. 6 via "Search inside" frasa "مطالب کا تجزیہ" atau fihrist "سورۃ العنکبوت ۲۹", lalu baca kedelapan angka rentang bagian (ب) dari citra cetak (termasuk konfirmasi cetakan 1–7 / 7–13 sebagai dasar varian B). **Tidak berubah:** model `ankabutIslahi` tetap TERVALIDASI (atribusi); RING_FOR_SURAH tidak berubah; hero 204, hijau 139, DRAF 63, SEBAGIAN 2.

---

## Jejak verifikasi (untuk koordinator)

- `browser.open` OCR primer: `https://archive.org/download/tadabbur-e-quran/tadabbur-e-quran-vol-6_djvu.txt` — dibaca 2026-12-08 22:47 UTC, 29.466 baris; tamhid QS 29 baris 201–316.
- `browser.open` blogspot: `https://urdu-daira-maarif-e-quran.blogspot.com/2017/11/29.html` — dibaca 2026-12-08, 51 baris.
- PDF lokal: `hidden_files/islahi-pdfs/_vol_6_sura_30_through_39.pdf` — md5 `200b3ca986bef58cd60619e68da93b20`, 536 hlm.; `pdftotext -layout` → `/tmp/vol6.txt` (31.613 baris, berkas scratch di /tmp, bukan deliverable).
- Perintah grep (aman-exit-code): `grep -n -i "ankab" /tmp/vol6.txt || true` (9 baris se-volume; 2 di rentang QS 30); `sed -n '1,4377p' /tmp/vol6.txt | grep -c -i "counterpart" || true` (= 2); `... | grep -c -i "forms a pair" || true` (= 0). Pemetaan PDF→cetak via footer "Sūrah al-Rūm N" (baris 2.663 = cetak 26; baris 2.972 = cetak 29).
- Tidak ada teks Arab yang disalin dari AlQuranCloud/Quran.com. Satu-satunya kutipan Arab (30:34) dibaca dari PDF Inggris lokal itu sendiri; transliterasi "fa-tamatta'ū fa-sawfa ta'lamūn" adalah transliterasi Tim D atas lafaz tersebut, bukan kutipan Tanzil.
