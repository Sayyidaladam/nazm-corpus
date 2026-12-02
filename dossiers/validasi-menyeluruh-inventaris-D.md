# Inventaris D — Validasi Menyeluruh: Terjemahan + Teks + Tanggal HO

**Tugas:** bagian D inventaris validasi menyeluruh lab geometri Al-Qur'an.
**Tanggal cek:** 2026-12-01 (23:14–23:20 UTC; 15:14–15:20 PST).
**Pemeriksa:** subagen inventaris D.
**Status berkas ini:** DOSSIER CEK — hanya laporan. **Tidak ada yang diubah** di prototipe, `standar-korpus.md`, atau GitHub.
**Salinan prototipe yang dibaca:** `/home/hatch/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` (hero `<b>112</b>`; `maryamYahyaHO` sudah masuk — 5 kemunculan kunci `maryamYahyaHO`).

## Metode (sama seperti Week 5)

- **ID vs Kemenag 2019:** saksi utama = teks OCR buku cetak 2019 di archive.org (`2019-al-quran-dan-terjemahnya-edisi-2019_djvu.txt`, 205.013 baris), dikoroborasi situs resmi Kemenag (`bimasislam.kemenag.go.id`, `simbi.kemenag.go.id`) dan `equran.id`. Kunci kekuatan: **✓✓** = OCR cetak + situs resmi/equran.id sepakat; **✓** = OCR + satu koroborasi; **(OCR)** = hanya OCR.
- **EN vs Saheeh International:** Quran.com API v4 resource 20, dibaca langsung 2026-12-01 (chapter 19 penuh; QS 99–105 mengacu Lampiran B dossier Week 5 yang memakai sumber sama).
- **AR:** diverifikasi terhadap berkas Tanzil lokal `hidden_files/tanzil/quran-uthmani-txt2.txt` (format `surah|ayat|teks`).
- **Status:** COCOK / TIDAK COCOK / TIDAK DAPAT DIPASTIKAN, mengikuti konvensi Week 5. Koreksi di bawah ini adalah **USULAN** — belum diterapkan ke mana pun.

---

## 1. Terjemahan 19:12–15 ID/EN (sub-model `maryamYahyaHO`)

### 1.0 String prototipe saat ini (salinan live, dibaca langsung)

| Segmen | trans.id prototipe | trans.en prototipe |
|---|---|---|
| A6 19:12 | "Wahai Yahya, peganglah Kitab dengan teguh; Kami beri ia hikmah selagi anak." | "[O Yahya], take the Scripture with determination. And We gave him judgement [while yet] a boy." |
| A7 19:13a | "Kasih sayang dari sisi Kami dan kesucian." | "And affection from Us and purity." |
| A8 19:13b | "…dan ia orang yang bertakwa (taqiyyā)." | "…and he was fearing of Allah (taqiyyā)." |
| A7′ 19:14 | "Berbakti kepada kedua orang tuanya, dan bukan orang sombong yang durhaka." | "And dutiful to his parents, and he was not a disobedient tyrant." |
| A6′ 19:15 | "Kesejahteraan atasnya pada hari ia dilahirkan, hari ia wafat, dan hari ia dibangkitkan hidup." | "And peace be upon him the day he was born and the day he dies and the day he is raised alive." |

Catatan: segmen-segmen ini **tidak memakai suffix** `[Terjemahan ID DRAF …]` / `[EN translation DRAFT …]` (berakhir langsung `(12)` dst.), padahal modelNote-nya sendiri menyatakan terjemahan "masih DRAF" (payload Yahya §3, §8.4 sudah memperingatkan hal ini).

### 1.1 Saksi ID — Kemenag 2019 (✓✓ untuk 19:12–15)

Situs resmi Bimas Islam (`bimasislam.kemenag.go.id/al-quran/maryam`, dibaca 2026-12-01), dikoroborasi OCR cetak archive.org (L96791–96885, dibaca 2026-12-01):

- **19:12** — "(Allah berfirman,) "Wahai Yahya, ambillah (pelajarilah) Kitab (Taurat) itu dengan sungguh-sungguh." Kami menganugerahkan hikmah kepadanya (Yahya) selagi dia masih kanak-kanak." ✓✓ (OCR: "ambillah (pelajarilah) Kitab (Taurat) itu dengan sungguh-sungguh … menganugerahkan hikmah kepadanya (Yahya) selagi dia masih kanak-kanak", L96791–96799)
- **19:13** — "(Kami anugerahkan juga kepadanya) rasa kasih sayang (kepada sesama) dari Kami dan bersih (dari dosa). Dia pun adalah seorang yang bertakwa." ✓✓ (OCR: "rasa kasih sayang (kepada sesama) dari … Kami dan bersih (dari dosa). Dia pun adalah seorang yang bertakwa", L96801–96873)
- **19:14** — "(Dia) orang yang berbakti kepada kedua orang tuanya dan dia bukan orang yang sombong lagi durhaka." ✓✓ (OCR L96875–96879)
- **19:15** — "Kesejahteraan baginya (Yahya) pada hari dia dilahirkan, hari dia wafat, dan hari dia dibangkitkan hidup kembali." ✓✓ (OCR L96881–96885)

### 1.2 Saksi EN — Saheeh International, Quran.com API resource 20 (dibaca 2026-12-01, penanda catatan kaki dibersihkan)

- **19:12** — "[Allāh said], "O John, take the Scripture [i.e., adhere to it] with determination." And We gave him judgement [while yet] a boy"
- **19:13** — "And affection from Us and purity, and he was fearing of Allāh"
- **19:14** — "And dutiful to his parents, and he was not a disobedient tyrant."
- **19:15** — "And peace be upon him the day he was born and the day he dies and the day he is raised alive."

### 1.3 Verdict per segmen

| Segmen | ID | EN | Rincian ketidaksesuaian |
|---|---|---|---|
| 19:12 | **TIDAK COCOK** | **TIDAK COCOK** | ID: "peganglah Kitab dengan teguh" vs 2019 "ambillah (pelajarilah) Kitab (Taurat) itu dengan sungguh-sungguh"; "Kami beri ia hikmah selagi anak" vs "Kami menganugerahkan hikmah kepadanya (Yahya) selagi dia masih kanak-kanak"; hilang pembuka "(Allah berfirman,)". EN: hilang "[Allāh said]," dan "[i.e., adhere to it]"; "O Yahya" vs Saheeh "O John" (lihat catatan nama di bawah). |
| 19:13a | **TIDAK COCOK** | **COCOK** | ID: "(Kami anugerahkan juga kepadanya) rasa kasih sayang (kepada sesama) dari Kami dan bersih (dari dosa)" vs "Kasih sayang dari sisi Kami dan kesucian" — ID prototipe adalah terjemahan harfiah dari Saheeh ("affection from Us and purity"), bukan Kemenag. EN: substring persis Saheeh. |
| 19:13b | **TIDAK COCOK** | **TIDAK COCOK** (minor) | ID: "…dan ia orang yang bertakwa (taqiyyā)" vs 2019 "Dia pun adalah seorang yang bertakwa" — glosa "(taqiyyā)" adalah tambahan lab, bukan bagian terjemahan. EN: sama persis dengan Saheeh kecuali glosa "(taqiyyā)" tambahan (dan "Allah" vs "Allāh" = konvensi ortografis lab, bukan mismatch). |
| 19:14 | **TIDAK COCOK** | **COCOK** | ID: "(Dia) orang yang berbakti kepada kedua orang tuanya dan dia bukan orang yang sombong lagi durhaka" vs "Berbakti kepada kedua orang tuanya, dan bukan orang sombong yang durhaka" ("lagi" vs koma; hilang "(Dia)" dan "dia"). EN: sama persis dengan Saheeh. |
| 19:15 | **TIDAK COCOK** | **COCOK** | ID: "Kesejahteraan baginya (Yahya) pada hari dia dilahirkan, hari dia wafat, dan hari dia dibangkitkan hidup kembali" vs "Kesejahteraan atasnya pada hari ia dilahirkan, hari ia wafat, dan hari ia dibangkitkan hidup" ("baginya (Yahya)" vs "atasnya"; "dia" vs "ia"; hilang "kembali"). EN: sama persis dengan Saheeh. |

**Rekap 19:12–15: ID 0/5 COCOK; EN 3/5 COCOK.** Polanya sama dengan Week 5: ID adalah parafrasa/draf (sesuai peringatan payload Yahya §8.4: "trans ID mengikuti wording dossier §4 (parafrasa Indonesia atas teks Sahih International dalam diagram)"), EN sebagian besar mengikuti Saheeh.

**Catatan nama (konvensi, bukan putusan):** Saheeh memakai "O John" (19:12) dan "Zechariah"; prototipe memakai nama Arab "Yahya"/"Zakaria" secara sistematis (juga di `maryamZakaria` 19:2 EN: "His servant Zakaria" vs Saheeh "Zechariah"). Bila lab mempertahankan konvensi nama Arab di EN, "O Yahya" adalah penyimpangan yang disengaja dari Saheeh verbatim, bukan kesalahan ketik — tetapi harus dicatat sebagai keputusan konvensi, bukan dibiarkan tanpa label. Koreksi di §1.4 memakai "O John" (verbatim Saheeh); bila konvensi nama Arab dipertahankan, ganti "O John" → "O Yahya" secara eksplisit saat menerapkan.

### 1.4 Usulan koreksi (belum diterapkan)

**ID (Kemenag 2019):**
- 19:12 → "(Allah berfirman,) "Wahai Yahya, ambillah (pelajarilah) Kitab (Taurat) itu dengan sungguh-sungguh." Kami menganugerahkan hikmah kepadanya (Yahya) selagi dia masih kanak-kanak."
- 19:13a → "(Kami anugerahkan juga kepadanya) rasa kasih sayang (kepada sesama) dari Kami dan bersih (dari dosa)."
- 19:13b → "Dia pun adalah seorang yang bertakwa."
- 19:14 → "(Dia) orang yang berbakti kepada kedua orang tuanya dan dia bukan orang yang sombong lagi durhaka."
- 19:15 → "Kesejahteraan baginya (Yahya) pada hari dia dilahirkan, hari dia wafat, dan hari dia dibangkitkan hidup kembali."

**EN (Saheeh International, resource 20):**
- 19:12 → "[Allāh said], "O John, take the Scripture [i.e., adhere to it] with determination." And We gave him judgement [while yet] a boy"
- 19:13a → "And affection from Us and purity." (tetap — sudah COCOK)
- 19:13b → "and he was fearing of Allāh." (hapus glosa "(taqiyyā)"; "Allāh" mengikuti ejaan API — bila konvensi lab "Allah" dipertahankan, itu keputusan konvensi terpisah)
- 19:14 → tetap (sudah COCOK)
- 19:15 → tetap (sudah COCOK)

**AR (Tanzil v1.1, diverifikasi lokal):** field `ar` prototipe cocok dengan Tanzil — 19:12 `يَٰيَحْيَىٰ خُذِ ٱلْكِتَٰبَ بِقُوَّةٍ ۖ وَءَاتَيْنَٰهُ ٱلْحُكْمَ صَبِيًّا`, 19:13 `وَحَنَانًا مِّن لَّدُنَّا وَزَكَوٰةً ۖ وَكَانَ تَقِيًّا`, 19:14 `وَبَرًّۢا بِوَٰلِدَيْهِ وَلَمْ يَكُن جَبَّارًا عَصِيًّا`, 19:15 `وَسَلَٰمٌ عَلَيْهِ يَوْمَ وُلِدَ وَيَوْمَ يَمُوتُ وَيَوْمَ يُبْعَثُ حَيًّا` (baris `19|12`–`19|15` berkas Tanzil; hash segmen sudah diverifikasi payload Yahya §8.1). **Tidak ada koreksi AR.**

---

## 2. Tiga butir mikro Week 5 §8 — triangulasi ulang (2026-12-01 23:15 UTC)

Semua saksi dibaca ulang hari ini (bukan mengutip Week 5): OCR cetak archive.org (`_djvu.txt`), `equran.id`, dan situs resmi Kemenag (`simbi.kemenag.go.id` / `bimasislam.kemenag.go.id`).

### (a) QS 100:8 — "pada" vs "kepada" harta — **TIDAK DAPAT DIPASTIKAN (tetap)**

- **OCR cetak** (L194977, dibaca ulang): "Sesungguhnya cintanya **kepada** harta" — terbaca jelas walau baris OCR berisik di sekitarnya.
- **equran.id/surat/100** (dibaca ulang): "Sesungguhnya cintanya **pada** harta benar-benar berlebihan."
- **simbi.kemenag.go.id/al-quran/al-adiyat** (situs resmi Kemenag, dibaca ulang — saksi baru ronde ini): "Sesungguhnya cintanya **pada** harta benar-benar berlebihan."
- Week 5 sudah mencatat `lib.stainkepri` dan `quran.arina.id` juga "pada".
- **Penilaian:** perpecahan tetap 1 saksi cetak ("kepada") vs seluruh jalur digital ("pada"). Keempat sumber digital itu kemungkinan besar berasal dari satu jalur teks digital Kemenag yang sama, jadi hitungan 4-vs-1 menyesatkan — yang sesungguhnya berhadapan adalah **satu saksi cetak vs satu jalur digital**. OCR yang menambahkan "ke-" secara spurious kecil kemungkinannya, tetapi jalur digital yang menormalisasi "kepada"→"pada" juga mungkin. **Tidak satu pun dapat diputuskan dari saksi daring; butuh cek visual hlm. 599 buku cetak fisik (atau gambar halaman PDF-nya).** Usulan payload Week 5 ("pada harta") tetap usulan mayoritas digital, bukan putusan.

### (b) QS 105:5 — "(Allah)" dalam OCR cetak — **TIDAK DAPAT DIPASTIKAN (tetap)**

- **OCR cetak** (L195341, dibaca ulang dalam konteks L195325–195343): "sehingga **Dia (Allah)** menjadikan mereka seperti daun-daun yang dimakan (ulat)."
- **equran.id/surat/105** (dibaca ulang): "sehingga **Dia** menjadikan mereka seperti daun-daun yang dimakan (ulat)." — tanpa "(Allah)".
- **simbi.kemenag.go.id/al-quran/al-fil** (Week 5; tidak dibaca ulang ronde ini — dicatat apa adanya): tanpa "(Allah)".
- **Penilaian:** perpecahan yang sama persis dengan (a): satu saksi cetak (dengan "(Allah)") vs jalur digital (tanpa). **Tidak dapat diputuskan dari saksi daring; butuh cek visual hlm. 601 buku cetak fisik.** Usulan payload Week 5 (tanpa "(Allah)") tetap usulan mayoritas digital, bukan putusan.

### (c) QS 100:11 — "Mahateliti" vs "Maha Teliti" — **DAPAT DIPUTUSKAN secara praktis → "Mahateliti" (satu kata)**

- **OCR cetak:** "Mahateliti" (satu kata) — dan ini **bukan satu kejadian acak**: pencarian "Mahateliti" di seluruh teks OCR mengembalikan **34 kecocokan**, semuanya satu kata, termasuk yang relevan di L195019 ("itu benar-benar Mahateliti terhadap"), dan OCR yang sama secara konsisten menulis "Maha Pengasih", "Maha Penyayang", "Maha Mengetahui" dengan spasi di tempat lain. OCR tidak mungkin menghapus spasi setelah "Maha" tepat pada kata ini 34/34 kali sementara mempertahankannya pada kata sifat lain — pola sistematis ini menunjukkan **buku cetak sendiri menulisnya satu kata**.
- **equran.id/surat/100** (dibaca ulang) + **simbi.kemenag.go.id/al-quran/al-adiyat** (dibaca ulang): "Maha Teliti" (dua kata).
- **Penilaian:** berbeda dengan (a) dan (b), butir ini punya pemutus sistematis di pihak cetak (34× konsisten + aplikita menurut Week 5), sementara pihak digital (equran.id + simbi) kemungkinan berbagi satu normalisasi spasi digital. **Putusan praktis: "Mahateliti" (satu kata), seperti yang sudah dipakai usulan §5.1 Week 5.** Ini putusan berbasis bukti, bukan voting — tetapi **kunci akhir tetap cek visual hlm. 599** bila buku fisik tersedia; cek itu kini bersifat konfirmasi, bukan pemblokir. Isi kata sama di kedua bacaan; tidak memengaruhi makna.

**Ringkasan §2:** (a) dan (b) tetap butuh cek visual buku cetak fisik; (c) dapat diputuskan praktis ("Mahateliti") dengan catatan konfirmasi visual tetap diinginkan.

---

## 3. Model `zalzalah` HO (QS 99) + `filQuraysh` EN

### 3.0 Konteks

Model `zalzalah` (HO, A 1–3 / x 4–6 / A′ 7–8) **di luar cakupan payload Week 5** (payload §G.2 sudah mencatatnya sebagai keputusan terpisah) dan string-nya masih teks lama. Model `filQuraysh` A (105:1–5) sudah memakai komposit ID §5.1 yang benar — hanya EN-nya yang bermasalah. Kedua model **tidak memakai suffix DRAF** pada `trans`, jadi status DRAF terjemahannya tidak terlihat dari suffix.

### 3.1 `zalzalah` — string prototipe saat ini vs saksi

Saksi: Kemenag 2019 Lampiran A Week 5 (✓✓) dan Saheeh Lampiran B Week 5 (API resource 20).

**Segmen A (99:1–3):**
- Prototipe ID: "'Apabila bumi diguncangkan dengan guncangan yang dahsyat, dan bumi mengeluarkan beban-beban beratnya, dan manusia bertanya, 'Ada apa dengan bumi ini?'' (1–3)."
- **ID: TIDAK COCOK.** Ay. 1 cocok; ay. 2 "beban-beban beratnya" vs 2019 "bumi mengeluarkan isi perutnya"; ay. 3 "Ada apa dengan bumi ini?" vs 2019 ""Apa yang terjadi dengannya (bumi)?"".
- Prototipe EN: "'When the earth is shaken with its (final) earthquake, and the earth discharges its burdens, and man says, 'What is wrong with it?'' (1–3)."
- **EN: COCOK** (selain "(final)" vs Saheeh "[final]" — gaya kurung — dan kapitalisasi gabungan).

**Segmen x (99:4–6):**
- Prototipe ID: "'Pada hari itu bumi menyampaikan beritanya, karena Tuhanmu telah mewahyukan (perintah) kepadanya. Pada hari itu manusia keluar berkelompok-kelompok untuk diperlihatkan kepada mereka (balasan) perbuatan mereka' (4–6)."
- **ID: TIDAK COCOK.** Ay. 4 "bumi menyampaikan beritanya" vs 2019 "(bumi) menyampaikan berita (tentang apa yang diperbuat manusia di atasnya)"; ay. 5 "mewahyukan (perintah)" vs 2019 "telah memerintahkan (yang demikian itu)" (plus hilang "sesungguhnya"); ay. 6 "keluar berkelompok-kelompok … (balasan) perbuatan mereka" vs 2019 "keluar (dari kuburnya) dalam keadaan terpencar … (balasan) semua perbuatan mereka".
- Prototipe EN: "'That Day it will report its news, because your Lord inspired it. That Day people will depart separated (into categories) to be shown (the consequence of) their deeds' (4–6)."
- **EN: TIDAK COCOK.** "because your Lord inspired it" vs Saheeh "Because your Lord has inspired [i.e., commanded] it." (hilang "has" dan "[i.e., commanded]"); "(the consequence of)" vs "[the result of]"; "people" vs "the people".

**Segmen A′ (99:7–8):**
- Prototipe ID: "'Maka siapa yang mengerjakan kebaikan seberat zarah, niscaya dia akan melihat (balasan)nya. Dan siapa yang mengerjakan kejahatan seberat zarah, niscaya dia akan melihat (balasan)nya' (7–8)."
- **ID: TIDAK COCOK.** "Maka siapa" vs 2019 "Siapa"; "niscaya dia akan melihat" vs "dia akan melihat"; "(balasan)nya" vs "(balasan)-nya".
- Prototipe EN: "'So whoever does an atom's weight of good will see it. And whoever does an atom's weight of evil will see it' (7–8)."
- **EN: COCOK.**

### 3.2 Usulan koreksi `zalzalah` (irisan dari Lampiran A/B Week 5, dibelah pada batas ayat 1–3 / 4–6 / 7–8)

**ID:**
- A (1–3) → "'Apabila bumi diguncangkan dengan guncangan yang dahsyat, bumi mengeluarkan isi perutnya, dan manusia bertanya, "Apa yang terjadi dengannya (bumi)?"' (1–3)."
- x (4–6) → "'Pada hari itu (bumi) menyampaikan berita (tentang apa yang diperbuat manusia di atasnya), karena sesungguhnya Tuhanmu telah memerintahkan (yang demikian itu) kepadanya. Pada hari itu manusia keluar (dari kuburnya) dalam keadaan terpencar untuk diperlihatkan kepada mereka (balasan) semua perbuatan mereka' (4–6)."
- A′ (7–8) → "'Siapa yang mengerjakan kebaikan seberat zarah, dia akan melihat (balasan)-nya. Siapa yang mengerjakan kejahatan seberat zarah, dia akan melihat (balasan)-nya' (7–8)."

**EN:**
- A (1–3) → "'When the earth is shaken with its [final] earthquake and the earth discharges its burdens, and man says, 'What is [wrong] with it?'' (1–3)." (hanya gaya kurung "(final)" → "[final]")
- x (4–6) → "'That Day, it will report its news, because your Lord has inspired [i.e., commanded] it. That Day, the people will depart separated [into categories] to be shown [the result of] their deeds' (4–6)."
- A′ (7–8) → tetap (sudah COCOK).

**Catatan:** `theme`/`note`/`modelNote` model `zalzalah` masih memparafrasakan teks lama ("beban-beban berat", "berkelompok-kelompok", "mewahyukan") — itu tulisan lab, bukan kutipan terjemahan (Week 5 §7), jadi tidak termasuk koreksi kutipan di atas; apakah parafrasa itu ikut diperbarui adalah keputusan terpisah. Butir mikro 99:5 "padanya" vs "kepadanya" tidak muncul di model ini (sudah memakai "kepadanya" — benar).

### 3.3 `filQuraysh` EN — kehilangan "He" — **TIDAK COCOK (1 kata)**

- Prototipe EN (segmen A, 105:1–5): "'Have you not considered, [O Muhammad], how your Lord dealt with the companions of the elephant? Did He not make their plan into misguidance? And He sent against them birds in flocks, striking them with stones of hard clay, **and made them like eaten straw**.' (105:1–5)."
- Saheeh 105:5 (API resource 20): "And **He** made them like eaten straw."
- **Verdict: TIDAK COCOK** — persis seperti dugaan payload Week 5 §G.4 (yang sengaja tidak mengubahnya karena di luar 4 edit EN payload itu). "stones of hard clay" di segmen ini sudah benar; hanya "He" yang hilang. ID segmen ini sudah cocok dengan komposit §5.1 (terverifikasi: sama persis dengan P-ID-33 pengganti).
- **Usulan koreksi EN (satu kata):** "…striking them with stones of hard clay, **and He made them like eaten straw**.' (105:1–5)." — kalimat penuh yang diusulkan:
  > "'Have you not considered, [O Muhammad], how your Lord dealt with the companions of the elephant? Did He not make their plan into misguidance? And He sent against them birds in flocks, striking them with stones of hard clay, and He made them like eaten straw.' (105:1–5)."

---

## 4. Konflik tanggal Part 1 Heavenly Order — **TERSELESAIKAN dari halaman itu sendiri**

**Temuan:** halaman Substack "Sūrah Maryam (Part 1)" (`https://heavenlyorder.substack.com/p/surah-maryam-part-1`, dibaca langsung via `browser.open` 2026-12-01 23:14 UTC, 85 baris) menampilkan di bagian Additional Details:

> **Published: 2021-10-08T13:00:14+00:00**

**Tidak ada tanggal revisi / "last updated" yang tampil di halaman itu** — tidak ada satu pun tanggal lain dalam teks halaman yang terbaca (tidak ada "Updated", tidak ada tanggal revisi). Hasil pencarian web sebelumnya juga mencatat "Last Updated: 1880 days ago" untuk halaman ini, konsisten dengan Oktober 2021.

**Verdict: konflik terselesaikan untuk Part 1 — tanggal yang benar adalah 8 Oktober 2021.**

| Klaim | Sumber | Status |
|---|---|---|
| "8 Okt 2021" | `source` `maryamHO` dan `maryamZakaria` di prototipe | **BENAR** — dikonfirmasi halaman live |
| "2023-05-12" | Dossier QS 19 (§1.2, §12) + §9A butir 32 + payload Yahya (§3, §8.3) — dipakai untuk `source` model baru `maryamYahyaHO` | **SALAH untuk Part 1** — tanggal itu tidak ada di halaman Part 1; kemungkinan tanggal bagian lain seri itu (Part 2–11?) atau tanggal buku Zubairi — belum diverifikasi, jangan ditebak |

**Yang perlu dikoreksi (usulan, bukan penerapan):** tanggal `source` model `maryamYahyaHO` ("2023-05-12") harus diganti "2021-10-08" (tiga bahasa, mengikuti format entri lama), dan catatan ambiguitas payload Yahya §8.3 harus diperbarui: bukan lagi "diduga 8 Okt 2021 adalah tanggal lain", melainkan **2023-05-12-lah yang belum terverifikasi**. Bila seri Part 2–11 memang bertanggal 12 Mei–21 Juli 2023 (seperti klaim dossier), tanggal-tanggal itu perlu diverifikasi satu per satu dari halamannya masing-masing sebelum dipakai sebagai sitasi.

---

## 5. Butir terjemahan DRAF lain di prototipe geometri (inventaris singkat — tanpa audit ulang)

### 5.0 Skala

Salinan live memuat **152 kemunculan suffix `[Terjemahan ID DRAF …]`** pada **25 model** (dihitung programatik dari salinan):

| Model | Segmen bersuffix | Model | Segmen bersuffix |
|---|---|---|---|
| `ahzabBattle` | 5 | `hadidS3` | 6 |
| `ahzabKeluarga` | 4 | `hadidMini` | 7 |
| `maarij` | 4 | `burujHO` | 20 |
| `maarijHO` | 10 | `burujHOSummary` | 18 |
| `nuh` | 7 | `layl` | 6 |
| `nuhHO` | 6 | `adiyat` / `adiyatHO` | 2 / 3 |
| `jinn` | 9 | `takathur` / `takathurHO` | 3 / 5 |
| `qiyamah` | 2 | `asr` / `asrHO` | 2 / 6 |
| `hadid` | 7 | `humazah` / `humazahHO` | 3 / 4 |
| `hadidS2` | 5 | `fil` | 3 |
| | | `zalzalahCuypers` | 5 |

**Catatan penting:** string `adiyat`/`takathur`/`asr`/`humazah`/`fil`/`zalzalahCuypers` di salinan ini **sudah berisi teks koreksi §5.1/§5.2 Week 5** (terverifikasi: "Demi kuda-kuda perang" 2×, "bumi mengeluarkan isi perutnya" 1×, "Mahateliti terhadap" 2×; string lama "Demi kuda perang", "beban-beban berat (yang dikandung)nya", "Maha Mengetahui keadaan mereka" masing-masing 0×). Suffix DRAF dipertahankan sesuai desain payload Week 5 §G.3 (menunggu butir §8 + cek edisi Saheeh) — jadi suffix di kelompok ini **bukan** tanda teksnya masih lama. Pengecualian: "dan mengerjakan kebajikan" masih muncul 4× di surah lain (QS 84, 92, 98) — itu ayat berbeda, bukan QS 103 (payload §G.5).

### 5.1 Yang belum pernah dicek sama sekali (di luar Week 5)

- **`maryamZakaria` (19:2–11)** — trans ID/EN belum pernah dicek ke Kemenag/Saheeh. Cek titik (bukan audit): 19:2 ID prototipe "(Ini adalah) penyebutan rahmat Tuhanmu kepada hamba-Nya, Zakaria" vs Bimas 2019 "(Yang dibacakan ini adalah) penjelasan tentang rahmat Tuhanmu kepada hamba-Nya, Zakaria" — **TIDAK COCOK** ("penyebutan" vs "penjelasan"); 19:3 ID "dengan suara yang lembut" vs 2019 "dengan suara yang lirih" — **TIDAK COCOK**; 19:3 EN "When he called to his Lord privately" vs Saheeh "When he called to his Lord a private call [i.e., supplication]" — **TIDAK COCOK** (parafrasa). Model ini butuh putaran cek gaya Week 5 penuh (19:2–11, ID + EN).
- **Model-model Juz 'Amma lain di §5.0** (`layl` QS 92, `burujHO`/`burujHOSummary` QS 85, `jinn` QS 72, `nuh`/`nuhHO` QS 71, `maarij`/`maarijHO` QS 70, `hadid*` QS 57, `qiyamah` QS 75, `ahzabBattle`/`ahzabKeluarga` QS 33) — trans-nya masih DRAF dan belum dicek; tidak ada temuan spesifik yang dicatat di sini (bukan audit).
- **Model tanpa suffix tetapi terjemahannya DRAF** (suffix bukan inventaris lengkap): `maryamYahyaHO` (diaudit §1 di atas — 0/5 ID COCOK), `zalzalah` (diaudit §3.1–3.2), `filQuraysh` (§3.3), dan semua model QS 19 lain (`maryamNeuwirth`, `maryamHO`, `maryamCZ`, `maryamAbdelHaleem`) yang trans-nya belum diaudit ronde ini.

### 5.2 Temuan terkait dari dossier (bukan terjemahan, dicatat singkat)

- **QS 109 al-Kafirun** — label prototipe "PARALEL" salah: struktur A 1 / B 2–3 / B′ 4–5 / A′ 6 adalah **cermin/khiasmus**, bukan paralel (AB/A′B′); Heavenly Order menyebutnya "Outer Mirror Structure" (crosscheck Gemini Juz 'Amma).
- **QS 111 al-Lahab** — notasi "ABC/CB′A′" salah untuk surah 5 ayat: yang benar **A 1 / B 2 / C 3 / B′ 4 / A′ 5**, pusat ay. 3 (crosscheck Gemini Juz 'Amma).
- **QS 110 an-Nasr** — belum pernah terperiksa sama sekali (Gemini melompat dari 109 ke 111; klaim cincin A 1 / x 2 / A′ 3 pusat ay. 2 belum terverifikasi).
- **QS 105 Cuypers** — skema Cuypers di MIDEO 23 (1997, hlm. 157–196) tetap belum terbaca; DRAF dipertahankan (crosscheck Gemini Juz 'Amma).
- **QS 101** — sudah TERVALIDASI (atribusi); bukan butir DRAF — dikeluarkan dari inventaris ini.

---

## 6. Ringkasan putusan

| Butir | Hasil |
|---|---|
| 19:12–15 ID | **0/5 COCOK** — seluruhnya TIDAK COCOK vs Kemenag 2019; koreksi §1.4 |
| 19:12–15 EN | **3/5 COCOK** (13a, 14, 15); 19:12 dan 19:13b TIDAK COCOK; koreksi §1.4 |
| 19:12–15 AR | **COCOK Tanzil** — tidak ada koreksi |
| 100:8 "pada/kepada" | **TIDAK DAPAT DIPASTIKAN** — butuh cek visual hlm. 599 |
| 105:5 "(Allah)" | **TIDAK DAPAT DIPASTIKAN** — butuh cek visual hlm. 601 |
| 100:11 "Mahateliti" | **DIPUTUSKAN praktis: "Mahateliti"** (satu kata) — konfirmasi visual hlm. 599 tetap diinginkan |
| `zalzalah` HO | ID 0/3 COCOK; EN 2/3 COCOK (A, A′); koreksi §3.2 |
| `filQuraysh` EN 105:5 | **TIDAK COCOK** — hilang "He"; koreksi satu kata §3.3 |
| Tanggal HO Part 1 | **8 Oktober 2021** (halaman live) — "2023-05-12" salah untuk Part 1; `source` `maryamYahyaHO` perlu dikoreksi |
| DRAF lain | 25 model / 152 segmen bersuffix DRAF; `maryamZakaria` 19:2–11 belum dicek (titik 19:2–3 TIDAK COCOK); label QS 109 + notasi QS 111 perlu diperbaiki; QS 110 belum terperiksa |

**Tidak ada kenaikan status dari cek ini.** Semua koreksi di atas adalah usulan; penerapan dan keputusan ambang §9 ada di tangan pengguna/parent. Tidak ada perubahan yang diterapkan ke prototipe, standar, atau GitHub dalam ronde ini.
