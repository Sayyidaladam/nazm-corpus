# Payload Penerapan §9A 85–89 — TIM 1 (Gelombang 1 Validasi Otomatis)

**Tanggal penyusunan:** 2026-12-01 22:19 PST (sesi subagent def98a1c).
**Sifat berkas ini:** PAYLOAD PENERAPAN — **TANPA edit live**. Tidak ada berkas prototipe yang diubah saat penyusunan; semua penggantian di bawah ini baru DIUJI pada salinan cermin di `/tmp` (lihat §6). Penerapan ke live hanya sesudah persetujuan pengguna atas butir §9A 85–89.
**Cakupan berkas ini:** Tim 1 — butir **85–89** saja (`nas`, `takwir`, `infitar`, `mutaffifin`, `inshiqaq`). Butir 90–116 adalah tim lain dan TIDAK ada di berkas ini (nama berkas memakai rentang 85–116 karena ini payload Tim 1 dari batch itu).
**Salinan live yang dibaca (BACA SAJA):** `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` — hero **117 model**, 8573 baris.
**Pendamping byte-exact:** `payload-penerapan-85-116-tim1-2026-12-01.replacements.json` (daftar penggantian yang sama dalam JSON — terapkan secara programatik dari berkas itu, jangan mengetik ulang dari .md; string Arab memuat karakter RLM U+200F yang tak kasatmata).

## §0. Dasar putusan & pola penerapan

**Teks putusan otoritatif:**
- Butir 85 (`nas`): `hidden_files/validasi-otomatis-gelombang1-kelompok-B.md` §A1.
- Butir 86 (`takwir`): teks **GABUNGAN** Tim A + Tim B di `hidden_files/validasi-otomatis-gelombang1-2026-12-01.md` §3 (bukan teks Tim B saja) — memuat caveat revisi buku Inggris 2018 + catatan Cuypers “titik awal QS 81 *entirely arbitrary*”.
- Butir 87 (`infitar`), 88 (`mutaffifin`), 89 (`inshiqaq`): berkas Kelompok B §B2, §B3, §B4.

**Pola penerapan (preseden §9A 70/81/82, terverifikasi live pada `layl` §9A 82 dan `alaqCuypers` §9A 81):** `mapStatus: "validated"` (atribusi) + sitasi primer + modelNote + tombol + `MODEL_NAMES`; segmen / `pivotIndex` / Arab / `RING_FOR_SURAH` TIDAK berubah; skema tetap DRAF. Judul/sumber keempat model AnIsl 37 SUDAH memuat sitasi primer lengkap di live (Cuypers, judul artikel, AnIsl 37 (2003) hlm. 91–136, IFAO) — yang berubah di sana hanya akhiran status. Hanya `nas` yang sumbernya belum memuat Cuypers sama sekali, sehingga sitasi StRBS 29b ditambahkan ke source + modelNote.

**Invarian yang dijaga (terverifikasi di cermin, §6):**
- `segments`, `pivotIndex`, dan seluruh field `ar` segmen TIDAK berubah (31 baris live berubah, semuanya di luar wilayah `segments`; jumlah & total `pivotIndex` tetap 88 / 113).
- `RING_FOR_SURAH` tidak disentuh (114 tetap → `nas`; 81–84 tetap → `takwir`/`infitar`/`mutaffifin`/`inshiqaq`).
- Tidak ada model lain yang disentuh.
- Hero tetap **117 model**; kunci `RING_MODELS` tetap 117.

### §0.3 Catatan jangkar (baca sebelum menerapkan)

1. **Nilai `source` ID/EN/AR keempat model AnIsl 37 adalah byte-identik (4× di live).** Karena itu penggantian source butir 86–89 TIDAK berjangkar string global 1×, melainkan **satu baris penuh `source: { … },` pada nomor baris di dalam blok tiap model** (baris tercantum per model). Nilai lama → 4× jadi 0×, nilai baru → 0× jadi 4× di cermin (terverifikasi §6). Ini sifat berkas live, bukan penghambat.
2. **Butir 85 (`nas`) memakai gaya JSON berpetik** (`"mapStatus": "draft"`, `"title": { "id": … }`) — berbeda dari keempat model lain (gaya JS tanpa petik). Jangkarnya mencakup baris `"mapStatus"` beserta baris kunci `nas: {` di atasnya, karena `"mapStatus": "draft",` saja muncul 5× di live (`ikhlas`, `ikhlasHO`, `falaq`, `falaqHO`, `nas`).
3. **Tombol & judul `nas` tidak memakai `(DRAF)` melainkan `— DRAF`.** Penggantinya mengikuti pola 81/82 dengan menukar `— DRAF` menjadi `(TERVALIDASI atribusi; skema tetap DRAF)` (tanda `—` ikut terganti, agar sejajar dengan tombol tervalidasi live lainnya, mis. `layl`).
4. **Judul `nas` — tambahan saksi (USULAN, boleh dipangkas koordinator):** judul live hanya menyebut `(Heavenly Order, aplikasi)`. Payload ini menambahkan `; saksi Cuypers 2009` (ID) / `; witness Cuypers 2009` (EN) / `؛ والشاهد كويبرس 2009` (AR) ke dalam kurung itu, karena §9A 85 menetapkan Cuypers sebagai saksi akademik independen. Bila koordinator menilai judul harus tetap ringkas, hapus saja fragmen saksi itu dari penggantian #2 `nas` — sisa payload tidak bergantung padanya.
5. **Karakter RLM (U+200F)** ada di string Arab (sebelum angka/latin, mengikuti gaya live). Jangan mengetik ulang string Arab dari .md — terapkan dari `.replacements.json`.
6. **Tidak ada jangkar yang gagal ditemukan 1×** (dengan kualifikasi butir 1 di atas). Tidak ada penghambat.

## §85. `nas` — QS 114 An-Nas — NAIKKAN ATRIBUSI

- **Kunci model:** `nas` · **Surah:** QS 114 · **`pivotIndex` live:** -1 (TIDAK berubah) · **`mapStatus` live:** `"draft"` (gaya JSON berpetik) → `"validated"`.
- **Lokasi blok `RING_MODELS`:** baris 7616–7767 · **judul:** baris 7619 · **source:** baris 7624 · **modelNote:** baris 7629 · **tombol HTML:** baris 677 · **tombol i18n `btnNas`:** baris 1145, 1250, 1355 (ID/EN/AR) · **`MODEL_NAMES`:** baris 7947.

### Penggantian #1 — RING_MODELS mapStatus

**Lama (jangkar — tepat 1× di live):**
```
      nas: {
        "mapStatus": "draft",
```
**Baru:**
```
      nas: {
        "mapStatus": "validated",
```

### Penggantian #2 — title [id]

**Lama (jangkar — tepat 1× di live):**
```
"id": "Struktur PARALEL — An-Nas (QS 114), (Heavenly Order, aplikasi): ABC / A′B′C′, BUKAN cincin — DRAF"
```
**Baru:**
```
"id": "Struktur PARALEL — An-Nas (QS 114), (Heavenly Order, aplikasi; saksi Cuypers 2009): ABC / A′B′C′, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Penggantian #3 — title [en]

**Lama (jangkar — tepat 1× di live):**
```
"en": "PARALLEL structure — An-Nas (QS 114), (Heavenly Order, app): ABC / A′B′C′, NOT a ring — DRAFT"
```
**Baru:**
```
"en": "PARALLEL structure — An-Nas (QS 114), (Heavenly Order, app; witness Cuypers 2009): ABC / A′B′C′, NOT a ring (VALIDATED attribution; scheme stays DRAFT)"
```

### Penggantian #4 — title [ar]

**Lama (jangkar — tepat 1× di live):**
```
"ar": "بنية متوازية — الناس (114)، (Heavenly Order، التطبيق): ABC / A′B′C′، ليست حلقة — مسودة"
```
**Baru:**
```
"ar": "بنية متوازية — الناس (114)، (Heavenly Order، التطبيق؛ والشاهد كويبرس 2009): ABC / A′B′C′، ليست حلقة (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Penggantian #5 — source [id]

**Lama (jangkar — tepat 1× di live):**
```
"id": "Heavenly Order, aplikasi (heavenlyorder.app/surah/114) — tampilan STRUCTURE VIEW + QURANIC TEXT (pasangan ↔ A/A′, B/B′, C/C′), dibaca langsung. Tidak ditemukan prosa Substack yang menjelaskan pemasangan ini. Sumber populer, bukan jurnal peer-review / monograf akademik. Farrin, Baalbaki (ed.) 2014 (cincin al-Nas) belum dibaca — tautan unduh AUB 404."
```
**Baru:**
```
"id": "Heavenly Order, aplikasi (heavenlyorder.app/surah/114) — tampilan STRUCTURE VIEW + QURANIC TEXT (pasangan ↔ A/A′, B/B′, C/C′), dibaca langsung. Tidak ditemukan prosa Substack yang menjelaskan pemasangan ini. Sumber populer, bukan jurnal peer-review / monograf akademik. Farrin, Baalbaki (ed.) 2014 (cincin al-Nas) belum dibaca — tautan unduh AUB 404. Saksi akademik independen: Michel Cuypers, « La rhétorique sémitique dans le Coran et dans un papyrus pharaonique », Studia Rhetorica Biblica et Semitica (StRBS) 29b (25.09.2009), §1 « Les hommes » (QS 114), dibaca penuh (430/430 baris) dari situs penerbit/seri (https://www.retoricabiblicaesemitica.org/wp-content/uploads/2021/06/29b.stRBS_Cuypers_ISHR-2009_articolo_12.07.2016.pdf); status model: atribusi TERVALIDASI (butir 85); skema DRAF."
```

### Penggantian #6 — source [en]

**Lama (jangkar — tepat 1× di live):**
```
"en": "Heavenly Order, the app (heavenlyorder.app/surah/114) — the STRUCTURE VIEW and QURANIC TEXT (the ↔ pairs A/A′, B/B′, C/C′), read directly. No Substack prose explaining these pairings was found. A popular source, not a peer-reviewed journal / academic monograph. Farrin, Baalbaki (ed.) 2014 (the al-Nas ring) unread — the AUB download link returns 404."
```
**Baru:**
```
"en": "Heavenly Order, the app (heavenlyorder.app/surah/114) — the STRUCTURE VIEW and QURANIC TEXT (the ↔ pairs A/A′, B/B′, C/C′), read directly. No Substack prose explaining these pairings was found. A popular source, not a peer-reviewed journal / academic monograph. Farrin, Baalbaki (ed.) 2014 (the al-Nas ring) unread — the AUB download link returns 404. Independent academic witness: Michel Cuypers, 'La rhétorique sémitique dans le Coran et dans un papyrus pharaonique', Studia Rhetorica Biblica et Semitica (StRBS) 29b (25.09.2009), §1 'Les hommes' (QS 114), read in full (430/430 lines) from the publisher/series site (https://www.retoricabiblicaesemitica.org/wp-content/uploads/2021/06/29b.stRBS_Cuypers_ISHR-2009_articolo_12.07.2016.pdf); model status: attribution VALIDATED (item 85); scheme DRAFT."
```

### Penggantian #7 — source [ar]

**Lama (jangkar — tepat 1× di live):**
```
"ar": "Heavenly Order، التطبيق (heavenlyorder.app/surah/114) — عرض STRUCTURE VIEW وQURANIC TEXT (أزواج ↔ ‏A/A′ وB/B′ وC/C′)، مقروء مباشرة. ولم يُعثر على نثر Substack يشرح هذه المقابلات. مصدر شعبي، لا مجلة محكّمة ولا دراسة أكاديمية. وفارين، Baalbaki (ed.) ‏2014 (حلقة الناس) لم يُقرأ — رابط تنزيل AUB يعيد 404."
```
**Baru:**
```
"ar": "Heavenly Order، التطبيق (heavenlyorder.app/surah/114) — عرض STRUCTURE VIEW وQURANIC TEXT (أزواج ↔ ‏A/A′ وB/B′ وC/C′)، مقروء مباشرة. ولم يُعثر على نثر Substack يشرح هذه المقابلات. مصدر شعبي، لا مجلة محكّمة ولا دراسة أكاديمية. وفارين، Baalbaki (ed.) ‏2014 (حلقة الناس) لم يُقرأ — رابط تنزيل AUB يعيد 404. شاهد أكاديمي مستقل: ميشيل كويبرس، «La rhétorique sémitique dans le Coran et dans un papyrus pharaonique»، ‏Studia Rhetorica Biblica et Semitica (StRBS) 29b (25.09.2009)، §1 «Les hommes» (سورة 114)، مقروء كاملًا (430/430 سطرًا) من موقع الناشر/السلسلة (‏https://www.retoricabiblicaesemitica.org/wp-content/uploads/2021/06/29b.stRBS_Cuypers_ISHR-2009_articolo_12.07.2016.pdf)؛ حالة النموذج: النسبة موثّقة (البند 85)؛ المخطط مسودة."
```

### Penggantian #8 — modelNote [id]

**Lama (jangkar — tepat 1× di live):**
```
"id": "STRUKTUR PARALEL QS 114 — DRAF. Dua paruh sejajar ABC/A′B′C′: A 1 / B 2 / C 3 // A′ 4 / B′ 5 / C′ 6 — pivotIndex: -1 mengikuti preseden inshiqaq. BUKAN CINCIN: tidak ada pusat/poros; jangan ditampilkan sebagai cincin. CATATAN KEJUJURAN: (1) Pemasangan A↔A′, B↔B′, C↔C′ bersifat posisional (paruh pertama ↔ paruh kedua berurutan); aplikasi tidak memberi penjelasan prosa atas pemasangan itu. (2) Saksi kedua atas belahan 3+3 (bukan atas pemasangan): Quran Architecture, 'Surah An-Nās (114): Structure and Analysis' — bacaan linear 3 tahap (1–3 / 4–5 / 6), 'A proposed reading'. (3) Cincin internal QS 114 yang diklaim Farrin (Baalbaki ed. 2014) BELUM terverifikasi — bila makalah itu terbaca kelak dan skemanya berbeda, cincin Farrin masuk sebagai model utama tersendiri, bukan digabung dengan struktur paralel ini. (4) Saksi klasik atas bingkai: al-Suyuti, Marasid al-Matali' — surah dibuka dan ditutup kata an-nās (114:1↔114:6, lima kali pengulangan, tajānus); al-Biqa'i, Nazm al-Durar jil. 8 hlm. 611 — maqsud (berlindung dari kejahatan batin) + kaitan 114→1."
```
**Baru:**
```
"id": "STRUKTUR PARALEL QS 114 — DRAF; ATRIBUSI TERVALIDASI 2026-12-01 (butir 85). Dua paruh sejajar ABC/A′B′C′: A 1 / B 2 / C 3 // A′ 4 / B′ 5 / C′ 6 — pivotIndex: -1 mengikuti preseden inshiqaq. BUKAN CINCIN: tidak ada pusat/poros; jangan ditampilkan sebagai cincin. CATATAN KEJUJURAN: (1) Pemasangan A↔A′, B↔B′, C↔C′ bersifat posisional (paruh pertama ↔ paruh kedua berurutan); aplikasi tidak memberi penjelasan prosa atas pemasangan itu. (2) Saksi kedua atas belahan 3+3 (bukan atas pemasangan): Quran Architecture, 'Surah An-Nās (114): Structure and Analysis' — bacaan linear 3 tahap (1–3 / 4–5 / 6), 'A proposed reading'. (3) Cincin internal QS 114 yang diklaim Farrin (Baalbaki ed. 2014) BELUM terverifikasi — bila makalah itu terbaca kelak dan skemanya berbeda, cincin Farrin masuk sebagai model utama tersendiri, bukan digabung dengan struktur paralel ini. (4) Saksi klasik atas bingkai: al-Suyuti, Marasid al-Matali' — surah dibuka dan ditutup kata an-nās (114:1↔114:6, lima kali pengulangan, tajānus); al-Biqa'i, Nazm al-Durar jil. 8 hlm. 611 — maqsud (berlindung dari kejahatan batin) + kaitan 114→1. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 85): Michel Cuypers, « La rhétorique sémitique dans le Coran et dans un papyrus pharaonique », Studia Rhetorica Biblica et Semitica (StRBS) 29b (25.09.2009), §1 « Les hommes » (QS 114), dibaca penuh (430/430 baris) dari situs penerbit/seri (https://www.retoricabiblicaesemitica.org/wp-content/uploads/2021/06/29b.stRBS_Cuypers_ISHR-2009_articolo_12.07.2016.pdf); pembelahan 1–3 // 4–6 sebagai dua segmen trimember antitetik berimpit persis dengan model live; skema tetap DRAF sebagai struktur paralel, bukan cincin. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema. Heavenly Order tetap perumus awal model; Cuypers adalah saksi akademik independen yang berimpit persis. Pemasangan anggota-ke-anggota tetap bersifat posisional sebagai figur paralelisme (lihat catatan kejujuran (1) di atas), bukan pasangan yang dirinci satu per satu oleh Cuypers."
```

### Penggantian #9 — modelNote [en]

**Lama (jangkar — tepat 1× di live):**
```
"en": "PARALLEL structure of QS 114 — DRAFT. Two parallel halves ABC/A′B′C′: A 1 / B 2 / C 3 // A′ 4 / B′ 5 / C′ 6 — pivotIndex: -1, following the inshiqaq precedent. NOT A RING: there is no centre or pivot; do not display it as a ring. HONESTY NOTES: (1) The A↔A′, B↔B′, C↔C′ pairings are positional (first half ↔ second half in order); the app gives no prose explanation for them. (2) A second witness to the 3+3 split (not to the pairings): Quran Architecture, 'Surah An-Nās (114): Structure and Analysis' — a linear three-stage reading (1–3 / 4–5 / 6), 'A proposed reading'. (3) The internal QS 114 ring claimed by Farrin (Baalbaki ed. 2014) is NOT yet verified — if that paper is read later and its scheme differs, Farrin's ring enters as its own main model, not merged with this parallel structure. (4) Classical witnesses to the frame: al-Suyuti, Marasid al-Matali' — the surah opens and closes with the word an-nās (114:1↔114:6, five repetitions, tajānus); al-Biqa'i, Nazm al-Durar vol. 8 p. 611 — the maqsud (refuge from inward evil) and the 114→1 link."
```
**Baru:**
```
"en": "PARALLEL structure of QS 114 — DRAFT; ATTRIBUTION VALIDATED 2026-12-01 (item 85). Two parallel halves ABC/A′B′C′: A 1 / B 2 / C 3 // A′ 4 / B′ 5 / C′ 6 — pivotIndex: -1, following the inshiqaq precedent. NOT A RING: there is no centre or pivot; do not display it as a ring. HONESTY NOTES: (1) The A↔A′, B↔B′, C↔C′ pairings are positional (first half ↔ second half in order); the app gives no prose explanation for them. (2) A second witness to the 3+3 split (not to the pairings): Quran Architecture, 'Surah An-Nās (114): Structure and Analysis' — a linear three-stage reading (1–3 / 4–5 / 6), 'A proposed reading'. (3) The internal QS 114 ring claimed by Farrin (Baalbaki ed. 2014) is NOT yet verified — if that paper is read later and its scheme differs, Farrin's ring enters as its own main model, not merged with this parallel structure. (4) Classical witnesses to the frame: al-Suyuti, Marasid al-Matali' — the surah opens and closes with the word an-nās (114:1↔114:6, five repetitions, tajānus); al-Biqa'i, Nazm al-Durar vol. 8 p. 611 — the maqsud (refuge from inward evil) and the 114→1 link. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 85): Michel Cuypers, 'La rhétorique sémitique dans le Coran et dans un papyrus pharaonique', Studia Rhetorica Biblica et Semitica (StRBS) 29b (25.09.2009), §1 'Les hommes' (QS 114), read in full (430/430 lines) from the publisher/series site (https://www.retoricabiblicaesemitica.org/wp-content/uploads/2021/06/29b.stRBS_Cuypers_ISHR-2009_articolo_12.07.2016.pdf); the 1–3 // 4–6 split as two antithetical trimember segments coincides exactly with the live model; the scheme stays DRAFT as a parallel structure, not a ring. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme. Heavenly Order remains the model's original formulator; Cuypers is an independent academic witness who coincides exactly. The member-to-member pairings remain positional, as the parallelism figure itself (see honesty note (1) above), not pairings detailed one by one by Cuypers."
```

### Penggantian #10 — modelNote [ar]

**Lama (jangkar — tepat 1× di live):**
```
"ar": "بنية متوازية لسورة 114 — مسودة. نصفان متوازيان ABC/A′B′C′: ‏A 1 / B ‏2 / C ‏3 // A′ ‏4 / B′ ‏5 / C′ ‏6 — ‏pivotIndex: -1‏ على سابقة inshiqaq. ليست حلقة: لا مركز ولا محور؛ فلا تُعرض حلقةً. وملاحظات الصدق: (1) مقابلات A↔A′ وB↔B′ وC↔C′ موضعية (النصف الأول ↔ النصف الثاني بالترتيب)؛ والتطبيق لا يقدم شرحًا نثريًا لها. (2) شاهد ثانٍ على القسمة 3+3 (لا على المقابلات): Quran Architecture، «Surah An-Nās (114): Structure and Analysis» — قراءة خطية بثلاث مراحل (1–3 / 4–5 / 6)، «A proposed reading». (3) الحلقة الداخلية لسورة 114 التي يدعيها فارين (Baalbaki ed. ‏2014) لم تُوثق بعد — فإن قُرئت تلك الورقة لاحقًا وكان مخططها مختلفًا دخلت حلقة فارين نموذجًا رئيسًا مستقلًا لا مدموجة بهذه البنية المتوازية. (4) شاهدان كلاسيكيان على الإطار: السيوطي، مراصد المطالع — السورة تُفتتح وتُختم بكلمة الناس (114:1↔114:6، خمس تكرارات، تجانس)؛ والبقاعي، نظم الدرر ج 8 ص 611 — المقصود (الاستعاذة من الشر الباطن) وصلة 114←1."
```
**Baru:**
```
"ar": "بنية متوازية لسورة 114 — مسودة؛ والنسبة موثّقة 2026-12-01 (البند 85). نصفان متوازيان ABC/A′B′C′: ‏A 1 / B ‏2 / C ‏3 // A′ ‏4 / B′ ‏5 / C′ ‏6 — ‏pivotIndex: -1‏ على سابقة inshiqaq. ليست حلقة: لا مركز ولا محور؛ فلا تُعرض حلقةً. وملاحظات الصدق: (1) مقابلات A↔A′ وB↔B′ وC↔C′ موضعية (النصف الأول ↔ النصف الثاني بالترتيب)؛ والتطبيق لا يقدم شرحًا نثريًا لها. (2) شاهد ثانٍ على القسمة 3+3 (لا على المقابلات): Quran Architecture، «Surah An-Nās (114): Structure and Analysis» — قراءة خطية بثلاث مراحل (1–3 / 4–5 / 6)، «A proposed reading». (3) الحلقة الداخلية لسورة 114 التي يدعيها فارين (Baalbaki ed. ‏2014) لم تُوثق بعد — فإن قُرئت تلك الورقة لاحقًا وكان مخططها مختلفًا دخلت حلقة فارين نموذجًا رئيسًا مستقلًا لا مدموجة بهذه البنية المتوازية. (4) شاهدان كلاسيكيان على الإطار: السيوطي، مراصد المطالع — السورة تُفتتح وتُختم بكلمة الناس (114:1↔114:6، خمس تكرارات، تجانس)؛ والبقاعي، نظم الدرر ج 8 ص 611 — المقصود (الاستعاذة من الشر الباطن) وصلة 114←1. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 85): ميشيل كويبرس، «La rhétorique sémitique dans le Coran et dans un papyrus pharaonique»، ‏Studia Rhetorica Biblica et Semitica (StRBS) 29b (25.09.2009)، §1 «Les hommes» (سورة 114)، مقروء كاملًا (430/430 سطرًا) من موقع الناشر/السلسلة (‏https://www.retoricabiblicaesemitica.org/wp-content/uploads/2021/06/29b.stRBS_Cuypers_ISHR-2009_articolo_12.07.2016.pdf)؛ والقسمة 1–3 // 4–6 جزآن ثلاثيا الأعضاء متقابلان تطابق النموذج الحي تمامًا؛ والمخطط يبقى مسودة بوصفه بنية متوازية، لا حلقة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط. ويبقى ‏Heavenly Order الواضعَ الأول للنموذج، وكويبرس شاهد أكاديمي مستقل يطابق تمامًا. ومقابلات الأعضاء بعضها ببعض تبقى موضعية بوصفها شكل التوازي نفسه (انظر ملاحظة الصدق (1) أعلاه)، لا أزواجًا فصّلها كويبرس واحدًا واحدًا."
```

### Penggantian #11 — tombol HTML [id]

**Lama (jangkar — tepat 1× di live):**
```
<button type="button" data-model="nas" aria-pressed="false" data-i18n="btnNas">An-Nas (114) — PARALEL Heavenly Order, bukan cincin — DRAF</button>
```
**Baru:**
```
<button type="button" data-model="nas" aria-pressed="false" data-i18n="btnNas">An-Nas (114) — PARALEL Heavenly Order, bukan cincin (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

### Penggantian #12 — tombol i18n [id]

**Lama (jangkar — tepat 1× di live):**
```
btnNas: "An-Nas (114) — PARALEL Heavenly Order, bukan cincin — DRAF"
```
**Baru:**
```
btnNas: "An-Nas (114) — PARALEL Heavenly Order, bukan cincin (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Penggantian #13 — tombol i18n [en]

**Lama (jangkar — tepat 1× di live):**
```
btnNas: "An-Nas (114) — Heavenly Order PARALLEL, not a ring — DRAFT"
```
**Baru:**
```
btnNas: "An-Nas (114) — Heavenly Order PARALLEL, not a ring (VALIDATED attribution; scheme stays DRAFT)"
```

### Penggantian #14 — tombol i18n [ar]

**Lama (jangkar — tepat 1× di live):**
```
btnNas: "الناس (114) — متوازية Heavenly Order، ليست حلقة — مسودة"
```
**Baru:**
```
btnNas: "الناس (114) — متوازية Heavenly Order، ليست حلقة (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Penggantian #15 — MODEL_NAMES

**Lama (jangkar — tepat 1× di live):**
```
nas:"An-Nas (114) — PARALEL Heavenly Order, bukan cincin (DRAF)"
```
**Baru:**
```
nas:"An-Nas (114) — PARALEL Heavenly Order, bukan cincin (TERVALIDASI atribusi)"
```

## §86. `takwir` — QS 81 At-Takwir — NAIKKAN ATRIBUSI

- **Kunci model:** `takwir` · **Surah:** QS 81 · **`pivotIndex` live:** 1 (TIDAK berubah) · **`mapStatus` live:** TIDAK ADA field (lencana DRAF) → `"validated"`.
- **Lokasi blok `RING_MODELS`:** baris 4378–4399 · **judul:** baris 4380 · **source:** baris 4381 · **modelNote:** baris 4382 · **tombol HTML:** baris 649 · **tombol i18n `btnTakwir`:** baris 1145, 1250, 1355 (ID/EN/AR) · **`MODEL_NAMES`:** baris 7947.

### Penggantian #16 — RING_MODELS mapStatus (sisip)

**Lama (jangkar — tepat 1× di live):**
```
      takwir: {
        pivotIndex: 1,
```
**Baru:**
```
      takwir: {
        mapStatus: "validated",
        pivotIndex: 1,
```

### Penggantian #17 — title [id]

**Lama (jangkar — tepat 1× di live):**
```
id:"Struktur berpusat — At-Takwir (QS 81), Cuypers 2003: A 1–14 / x 15–18 / A′ 19–29, pusat rangkaian sumpah 15–18 (DRAF)"
```
**Baru:**
```
id:"Struktur berpusat — At-Takwir (QS 81), Cuypers 2003: A 1–14 / x 15–18 / A′ 19–29, pusat rangkaian sumpah 15–18 (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Penggantian #18 — title [en]

**Lama (jangkar — tepat 1× di live):**
```
en:"Centred structure — At-Takwir (QS 81), Cuypers 2003: A 1–14 / x 15–18 / A′ 19–29, centre the oath series 15–18 (DRAFT)"
```
**Baru:**
```
en:"Centred structure — At-Takwir (QS 81), Cuypers 2003: A 1–14 / x 15–18 / A′ 19–29, centre the oath series 15–18 (VALIDATED attribution; scheme stays DRAFT)"
```

### Penggantian #19 — title [ar]

**Lama (jangkar — tepat 1× di live):**
```
ar:"البنية المتمركزة — التكوير (81)، كويبرس 2003: A ‏1–14 / x ‏15–18 / A′ ‏19–29، المركز سلسلة الأقسام 15–18 (مسودة)"
```
**Baru:**
```
ar:"البنية المتمركزة — التكوير (81)، كويبرس 2003: A ‏1–14 / x ‏15–18 / A′ ‏19–29، المركز سلسلة الأقسام 15–18 (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Penggantian #20 — source [id/en/ar] (baris 4381)

**Mode:** satu baris penuh (baris 4381) — lihat §0.3 butir 1. Nilai per bahasa:

**[id] lama:**
```
Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, IFAO — teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/037/05); status model DRAF
```
**[id] baru:**
```
Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, IFAO — teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/037/05); status model: atribusi TERVALIDASI; skema DRAF
```

**[en] lama:**
```
Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, IFAO — the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/037/05); DRAFT model status
```
**[en] baru:**
```
Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, IFAO — the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/037/05); model status: attribution VALIDATED; scheme DRAFT
```

**[ar] lama:**
```
ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، IFAO — النص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/037/05)؛ حالة النموذج مسودة
```
**[ar] baru:**
```
ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، IFAO — النص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/037/05)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة
```

**Baris lama (jangkar penerapan):**
```
        source: { id:"Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, IFAO — teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/037/05); status model DRAF", en:"Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, IFAO — the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/037/05); DRAFT model status", ar:"ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، IFAO — النص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/037/05)؛ حالة النموذج مسودة" },
```
**Baris baru:**
```
        source: { id:"Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, IFAO — teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/037/05); status model: atribusi TERVALIDASI; skema DRAF", en:"Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, IFAO — the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/037/05); model status: attribution VALIDATED; scheme DRAFT", ar:"ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، IFAO — النص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/037/05)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة" },
```

### Penggantian #21 — modelNote [id]

**Lama (jangkar — tepat 1× di live):**
```
id:"MASUK PROTOTIPE sebagai DRAF. Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 37, 2003): tiga bagian 1–14 / 15–18 / 19–29 dengan pusat rangkaian sumpah 15–18 (al-khunnas, al-jawār al-kunnas, malam yang berlalu, subuh yang bernafas). Pusat bersarang: ay. 9 (pusat sub-bagian 7–10 — bayi perempuan yang dikubur hidup ditanya 'dosa apa ia dibunuh'), ay. 23 (pusat morceau 19–25 — Nabi melihat Jibril di ufuk yang nyata), ay. 26 (pusat bagian 3 — 'ke mana kalian pergi?'). Bagian 1 sendiri tiga sub-bagian 1–6 / 7–10 / 11–14. CATATAN KEJUJURAN: skema ini dari artikel Prancis 2003; edisi buku Inggris A Qur'anic Apocalypse (2018) dinyatakan diperbarui penulisnya dengan revisi atas sebagian usulan Prancis — revisi itu belum terverifikasi karena teks lengkap buku (hlm. 3–163) tidak tersedia gratis secara legal; bila revisi buku mengubah skema ini, model harus diperbarui. Peringatan Sinai (2017) atas metode cincin Cuypers tetap berlaku."
```
**Baru:**
```
id:"MASUK PROTOTIPE sebagai DRAF — ATRIBUSI TERVALIDASI 2026-12-01 (butir 86). Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 37, 2003): tiga bagian 1–14 / 15–18 / 19–29 dengan pusat rangkaian sumpah 15–18 (al-khunnas, al-jawār al-kunnas, malam yang berlalu, subuh yang bernafas). Pusat bersarang: ay. 9 (pusat sub-bagian 7–10 — bayi perempuan yang dikubur hidup ditanya 'dosa apa ia dibunuh'), ay. 23 (pusat morceau 19–25 — Nabi melihat Jibril di ufuk yang nyata), ay. 26 (pusat bagian 3 — 'ke mana kalian pergi?'). Bagian 1 sendiri tiga sub-bagian 1–6 / 7–10 / 11–14. CATATAN KEJUJURAN: skema ini dari artikel Prancis 2003; edisi buku Inggris A Qur'anic Apocalypse (2018) dinyatakan diperbarui penulisnya dengan revisi atas sebagian usulan Prancis — revisi itu belum terverifikasi karena teks lengkap buku (hlm. 3–163) tidak tersedia gratis secara legal; bila revisi buku mengubah skema ini, model harus diperbarui. Peringatan Sinai (2017) atas metode cincin Cuypers tetap berlaku. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 86): Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, dibaca penuh dari situs penerbit IFAO (https://www.ifao.egnet.net/anisl/037/05; §1 QS 81: dua kesatuan 1–14 / 15–29 dan tiga bagian 1–14 / 15–18 / 19–29, sumpah 15–18 sebagai pusat retoris — terverifikasi); skema tetap DRAF. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema. Caveat: revisi buku Inggris A Qur'anic Apocalypse (2018) atas artikel Prancis ini belum terverifikasi untuk QS 81 (lihat CATATAN KEJUJURAN di atas); Cuypers sendiri menyebut titik awal QS 81 'entirely arbitrary' — catatan itu menyangkut titik awal pembagian, bukan pusat sumpah 15–18."
```

### Penggantian #22 — modelNote [en]

**Lama (jangkar — tepat 1× di live):**
```
en:"ENTERS THE PROTOTYPE as DRAFT. The scheme is VALIDATED as a Cuypers attribution (AnIsl 37, 2003): three parts 1–14 / 15–18 / 19–29, centred on the oath series 15–18 (al-khunnas, al-jawār al-kunnas, the departing night, the breathing dawn). Nested centres: v. 9 (centre of sub-part 7–10 — the buried girl asked 'for what sin was she killed'), v. 23 (centre of morceau 19–25 — the Prophet saw Gabriel on the clear horizon), v. 26 (centre of part 3 — 'where are you going?'). Part 1 is itself three sub-parts 1–6 / 7–10 / 11–14. HONESTY NOTE: this scheme is from the 2003 French article; the English book edition, A Qur'anic Apocalypse (2018), is stated to have been updated by the author with revisions of some French proposals — those revisions are unverified because the book's full text (pp. 3–163) is not legally available free of charge; if the book revises this scheme, the model must be updated. Sinai's (2017) warning on Cuypers' ring method still applies."
```
**Baru:**
```
en:"ENTERS THE PROTOTYPE as DRAFT — ATTRIBUTION VALIDATED 2026-12-01 (item 86). The scheme is VALIDATED as a Cuypers attribution (AnIsl 37, 2003): three parts 1–14 / 15–18 / 19–29, centred on the oath series 15–18 (al-khunnas, al-jawār al-kunnas, the departing night, the breathing dawn). Nested centres: v. 9 (centre of sub-part 7–10 — the buried girl asked 'for what sin was she killed'), v. 23 (centre of morceau 19–25 — the Prophet saw Gabriel on the clear horizon), v. 26 (centre of part 3 — 'where are you going?'). Part 1 is itself three sub-parts 1–6 / 7–10 / 11–14. HONESTY NOTE: this scheme is from the 2003 French article; the English book edition, A Qur'anic Apocalypse (2018), is stated to have been updated by the author with revisions of some French proposals — those revisions are unverified because the book's full text (pp. 3–163) is not legally available free of charge; if the book revises this scheme, the model must be updated. Sinai's (2017) warning on Cuypers' ring method still applies. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 86): Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, read in full from the publisher's IFAO site (https://www.ifao.egnet.net/anisl/037/05; §1 on QS 81: two units 1–14 / 15–29 and three parts 1–14 / 15–18 / 19–29, the oath series 15–18 as the rhetorical centre — verified); the scheme stays DRAFT. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme. Caveat: the revisions of the English book A Qur'anic Apocalypse (2018) over this French article are unverified for QS 81 (see the HONESTY NOTE above); Cuypers himself calls the starting point of QS 81 'entirely arbitrary' — that remark concerns the starting point of the division, not the oath centre 15–18."
```

### Penggantian #23 — modelNote [ar]

**Lama (jangkar — tepat 1× di live):**
```
ar:"يدخل النموذج مسودةً. والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏37، 2003): ثلاثة أجزاء 1–14 / 15–18 / 19–29، ومركزها سلسلة الأقسام 15–18 (الخنّس، الجوار الكنّس، الليل إذا عسعس، الصبح إذا تنفس). ومراكز متداخلة: الآية 9 (مركز المقطع الفرعي 7–10 — الموءودة تُسأل «بأي ذنب قُتلت»)، والآية 23 (مركز المقطع 19–25 — رأى النبي جبريل في الأفق المبين)، والآية 26 (مركز الجزء 3 — «فأين تذهبون؟»). والجزء 1 نفسه ثلاثة مقاطع فرعية 1–6 / 7–10 / 11–14. وملاحظة صدق: هذا المخطط من المقال الفرنسي 2003؛ وطبعة الكتاب الإنجليزية A Qur'anic Apocalypse ‏(2018) ذُكر أن مؤلفها حدّثها بمراجعة بعض مقترحات الفرنسية — وتلك المراجعات غير موثّقة لأن نص الكتاب الكامل (ص 3–163) غير متاح مجانًا بصورة قانونية؛ فإن راجعت الطبعة هذا المخطط وجب تحديث النموذج. وتحذير سيناي (2017) من منهج كويبرس الحلقي سارٍ."
```
**Baru:**
```
ar:"يدخل النموذج مسودةً — والنسبة موثّقة 2026-12-01 (البند 86). والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏37، 2003): ثلاثة أجزاء 1–14 / 15–18 / 19–29، ومركزها سلسلة الأقسام 15–18 (الخنّس، الجوار الكنّس، الليل إذا عسعس، الصبح إذا تنفس). ومراكز متداخلة: الآية 9 (مركز المقطع الفرعي 7–10 — الموءودة تُسأل «بأي ذنب قُتلت»)، والآية 23 (مركز المقطع 19–25 — رأى النبي جبريل في الأفق المبين)، والآية 26 (مركز الجزء 3 — «فأين تذهبون؟»). والجزء 1 نفسه ثلاثة مقاطع فرعية 1–6 / 7–10 / 11–14. وملاحظة صدق: هذا المخطط من المقال الفرنسي 2003؛ وطبعة الكتاب الإنجليزية A Qur'anic Apocalypse ‏(2018) ذُكر أن مؤلفها حدّثها بمراجعة بعض مقترحات الفرنسية — وتلك المراجعات غير موثّقة لأن نص الكتاب الكامل (ص 3–163) غير متاح مجانًا بصورة قانونية؛ فإن راجعت الطبعة هذا المخطط وجب تحديث النموذج. وتحذير سيناي (2017) من منهج كويبرس الحلقي سارٍ. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 86): ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، مقروء كاملًا من موقع الناشر ‏IFAO (‏https://www.ifao.egnet.net/anisl/037/05؛ الفقرة 1 عن سورة 81: وحدتان 1–14 / 15–29 وثلاثة أجزاء 1–14 / 15–18 / 19–29، وسلسلة الأقسام 15–18 مركزًا بلاغيًا — موثّق)؛ والمخطط يبقى مسودة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط. وتحفّظ: مراجعات طبعة الكتاب الإنجليزية A Qur'anic Apocalypse ‏(2018) لهذا المقال الفرنسي غير موثّقة لسورة 81 (انظر ملاحظة الصدق أعلاه)؛ وكويبرس نفسه يصف نقطة بداية سورة 81 بأنها «entirely arbitrary» — وتلك الملاحظة تخص نقطة بداية التقسيم، لا مركز الأقسام 15–18."
```

### Penggantian #24 — tombol HTML [id]

**Lama (jangkar — tepat 1× di live):**
```
<button type="button" data-model="takwir" aria-pressed="false" data-i18n="btnTakwir">At-Takwir (81) — berpusat, sumpah 15–18 (DRAF)</button>
```
**Baru:**
```
<button type="button" data-model="takwir" aria-pressed="false" data-i18n="btnTakwir">At-Takwir (81) — berpusat, sumpah 15–18 (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

### Penggantian #25 — tombol i18n [id]

**Lama (jangkar — tepat 1× di live):**
```
btnTakwir: "At-Takwir (81) — berpusat, sumpah 15–18 (DRAF)"
```
**Baru:**
```
btnTakwir: "At-Takwir (81) — berpusat, sumpah 15–18 (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Penggantian #26 — tombol i18n [en]

**Lama (jangkar — tepat 1× di live):**
```
btnTakwir: "At-Takwir (81) — centred, oaths 15–18 (DRAFT)"
```
**Baru:**
```
btnTakwir: "At-Takwir (81) — centred, oaths 15–18 (VALIDATED attribution; scheme stays DRAFT)"
```

### Penggantian #27 — tombol i18n [ar]

**Lama (jangkar — tepat 1× di live):**
```
btnTakwir: "التكوير (81) — متمركزة، الأقسام 15–18 (مسودة)"
```
**Baru:**
```
btnTakwir: "التكوير (81) — متمركزة، الأقسام 15–18 (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Penggantian #28 — MODEL_NAMES

**Lama (jangkar — tepat 1× di live):**
```
takwir:"At-Takwir (81) — Cuypers 2003 (DRAF)"
```
**Baru:**
```
takwir:"At-Takwir (81) — Cuypers 2003 (TERVALIDASI atribusi)"
```

## §87. `infitar` — QS 82 Al-Infitar — NAIKKAN ATRIBUSI

- **Kunci model:** `infitar` · **Surah:** QS 82 · **`pivotIndex` live:** 3 (TIDAK berubah) · **`mapStatus` live:** TIDAK ADA field (lencana DRAF) → `"validated"`.
- **Lokasi blok `RING_MODELS`:** baris 4401–4442 · **judul:** baris 4403 · **source:** baris 4404 · **modelNote:** baris 4405 · **tombol HTML:** baris 650 · **tombol i18n `btnInfitar`:** baris 1145, 1250, 1355 (ID/EN/AR) · **`MODEL_NAMES`:** baris 7947.

### Penggantian #29 — RING_MODELS mapStatus (sisip)

**Lama (jangkar — tepat 1× di live):**
```
      infitar: {
        pivotIndex: 3,
```
**Baru:**
```
      infitar: {
        mapStatus: "validated",
        pivotIndex: 3,
```

### Penggantian #30 — title [id]

**Lama (jangkar — tepat 1× di live):**
```
id:"Struktur cermin — Al-Infitar (QS 82), Cuypers 2003: ABC / X / C′B′A′ — pusat X ay. 9, 'kamu mendustakan hari Pembalasan' (DRAF)"
```
**Baru:**
```
id:"Struktur cermin — Al-Infitar (QS 82), Cuypers 2003: ABC / X / C′B′A′ — pusat X ay. 9, 'kamu mendustakan hari Pembalasan' (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Penggantian #31 — title [en]

**Lama (jangkar — tepat 1× di live):**
```
en:"Mirror structure — Al-Infitar (QS 82), Cuypers 2003: ABC / X / C′B′A′ — centre X v. 9, 'you deny the Day of Recompense' (DRAFT)"
```
**Baru:**
```
en:"Mirror structure — Al-Infitar (QS 82), Cuypers 2003: ABC / X / C′B′A′ — centre X v. 9, 'you deny the Day of Recompense' (VALIDATED attribution; scheme stays DRAFT)"
```

### Penggantian #32 — title [ar]

**Lama (jangkar — tepat 1× di live):**
```
ar:"البنية المرآتية — الانفطار (82)، كويبرس 2003: ABC / X / C′B′A′ — المركز X الآية 9، «تكذّبون بالدين» (مسودة)"
```
**Baru:**
```
ar:"البنية المرآتية — الانفطار (82)، كويبرس 2003: ABC / X / C′B′A′ — المركز X الآية 9، «تكذّبون بالدين» (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Penggantian #33 — source [id/en/ar] (baris 4404)

**Mode:** satu baris penuh (baris 4404) — lihat §0.3 butir 1. Nilai per bahasa:

**[id] lama:**
```
Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, IFAO — teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/037/05); status model DRAF
```
**[id] baru:**
```
Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, IFAO — teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/037/05); status model: atribusi TERVALIDASI; skema DRAF
```

**[en] lama:**
```
Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, IFAO — the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/037/05); DRAFT model status
```
**[en] baru:**
```
Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, IFAO — the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/037/05); model status: attribution VALIDATED; scheme DRAFT
```

**[ar] lama:**
```
ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، IFAO — النص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/037/05)؛ حالة النموذج مسودة
```
**[ar] baru:**
```
ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، IFAO — النص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/037/05)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة
```

**Baris lama (jangkar penerapan):**
```
        source: { id:"Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, IFAO — teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/037/05); status model DRAF", en:"Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, IFAO — the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/037/05); DRAFT model status", ar:"ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، IFAO — النص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/037/05)؛ حالة النموذج مسودة" },
```
**Baris baru:**
```
        source: { id:"Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, IFAO — teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/037/05); status model: atribusi TERVALIDASI; skema DRAF", en:"Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, IFAO — the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/037/05); model status: attribution VALIDATED; scheme DRAFT", ar:"ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، IFAO — النص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/037/05)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة" },
```

### Penggantian #34 — modelNote [id]

**Lama (jangkar — tepat 1× di live):**
```
id:"MASUK PROTOTIPE sebagai DRAF. Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 37, 2003): cincin konsentris eksplisit ABC / X / C′B′A′ — A 1–4 / B 5 / C 6–8 / X 9 / C′ 10–12 / B′ 13–14 / A′ 15–19, dengan pusat X ay. 9: «kamu mendustakan hari Pembalasan (ad-dīn)». Tiga bagian besar 1–5 / 6–12 / 13–19. CATATAN KEJUJURAN: sama seperti QS 81 — skema dari artikel Prancis 2003; revisi edisi buku Inggris 2018 belum terverifikasi (teks lengkap buku tidak tersedia gratis secara legal). Peringatan Sinai (2017) tetap berlaku."
```
**Baru:**
```
id:"MASUK PROTOTIPE sebagai DRAF — ATRIBUSI TERVALIDASI 2026-12-01 (butir 87). Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 37, 2003): cincin konsentris eksplisit ABC / X / C′B′A′ — A 1–4 / B 5 / C 6–8 / X 9 / C′ 10–12 / B′ 13–14 / A′ 15–19, dengan pusat X ay. 9: «kamu mendustakan hari Pembalasan (ad-dīn)». Tiga bagian besar 1–5 / 6–12 / 13–19. CATATAN KEJUJURAN: sama seperti QS 81 — skema dari artikel Prancis 2003; revisi edisi buku Inggris 2018 belum terverifikasi (teks lengkap buku tidak tersedia gratis secara legal). Peringatan Sinai (2017) tetap berlaku. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 87): Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, dibaca penuh dari situs penerbit IFAO (https://www.ifao.egnet.net/anisl/037/05; §2 QS 82: tiga bagian 1–5 / 6–12 / 13–19 dan konstruksi konsentris final A 1–4 / B 5 / C 6–8 / X 9 / C′ 10–12 / B′ 13–14 / A′ 15–19 — terverifikasi); skema tetap DRAF. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema. Cuypers menyatakan eksplisit bahwa ay. 9 adalah « le verset central de la partie et de toute la sourate »."
```

### Penggantian #35 — modelNote [en]

**Lama (jangkar — tepat 1× di live):**
```
en:"ENTERS THE PROTOTYPE as DRAFT. The scheme is VALIDATED as a Cuypers attribution (AnIsl 37, 2003): an explicit concentric ring ABC / X / C′B′A′ — A 1–4 / B 5 / C 6–8 / X 9 / C′ 10–12 / B′ 13–14 / A′ 15–19, with centre X v. 9: 'you deny the Day of Recompense (ad-dīn)'. Three large parts 1–5 / 6–12 / 13–19. HONESTY NOTE: as with QS 81 — the scheme is from the 2003 French article; the 2018 English book edition's revisions are unverified (the book's full text is not legally available free of charge). Sinai's (2017) warning still applies."
```
**Baru:**
```
en:"ENTERS THE PROTOTYPE as DRAFT — ATTRIBUTION VALIDATED 2026-12-01 (item 87). The scheme is VALIDATED as a Cuypers attribution (AnIsl 37, 2003): an explicit concentric ring ABC / X / C′B′A′ — A 1–4 / B 5 / C 6–8 / X 9 / C′ 10–12 / B′ 13–14 / A′ 15–19, with centre X v. 9: 'you deny the Day of Recompense (ad-dīn)'. Three large parts 1–5 / 6–12 / 13–19. HONESTY NOTE: as with QS 81 — the scheme is from the 2003 French article; the 2018 English book edition's revisions are unverified (the book's full text is not legally available free of charge). Sinai's (2017) warning still applies. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 87): Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, read in full from the publisher's IFAO site (https://www.ifao.egnet.net/anisl/037/05; §2 on QS 82: three parts 1–5 / 6–12 / 13–19 and the final concentric construction A 1–4 / B 5 / C 6–8 / X 9 / C′ 10–12 / B′ 13–14 / A′ 15–19 — verified); the scheme stays DRAFT. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme. Cuypers states explicitly that v. 9 is 'le verset central de la partie et de toute la sourate'."
```

### Penggantian #36 — modelNote [ar]

**Lama (jangkar — tepat 1× di live):**
```
ar:"يدخل النموذج مسودةً. والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏37، 2003): حلقة متحدة المركز صريحة ABC / X / C′B′A′ ‏— A ‏1–4 / B ‏5 / C ‏6–8 / X ‏9 / C′ ‏10–12 / B′ ‏13–14 / A′ ‏15–19، ومركزها X الآية 9: «تكذّبون بالدين». وثلاثة أجزاء كبيرة 1–5 / 6–12 / 13–19. وملاحظة صدق: كما في سورة 81 — المخطط من المقال الفرنسي 2003؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة (نص الكتاب الكامل غير متاح مجانًا بصورة قانونية). وتحذير سيناي (2017) سارٍ."
```
**Baru:**
```
ar:"يدخل النموذج مسودةً — والنسبة موثّقة 2026-12-01 (البند 87). والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏37، 2003): حلقة متحدة المركز صريحة ABC / X / C′B′A′ ‏— A ‏1–4 / B ‏5 / C ‏6–8 / X ‏9 / C′ ‏10–12 / B′ ‏13–14 / A′ ‏15–19، ومركزها X الآية 9: «تكذّبون بالدين». وثلاثة أجزاء كبيرة 1–5 / 6–12 / 13–19. وملاحظة صدق: كما في سورة 81 — المخطط من المقال الفرنسي 2003؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة (نص الكتاب الكامل غير متاح مجانًا بصورة قانونية). وتحذير سيناي (2017) سارٍ. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 87): ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، مقروء كاملًا من موقع الناشر ‏IFAO (‏https://www.ifao.egnet.net/anisl/037/05؛ الفقرة 2 عن سورة 82: ثلاثة أجزاء 1–5 / 6–12 / 13–19 والبنية المتّحدة المركز الختامية A ‏1–4 / B ‏5 / C ‏6–8 / X ‏9 / C′ ‏10–12 / B′ ‏13–14 / A′ ‏15–19 — موثّقة)؛ والمخطط يبقى مسودة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط. وكويبرس يصرّح بأن الآية 9 هي «le verset central de la partie et de toute la sourate»."
```

### Penggantian #37 — tombol HTML [id]

**Lama (jangkar — tepat 1× di live):**
```
<button type="button" data-model="infitar" aria-pressed="false" data-i18n="btnInfitar">Al-Infitar (82) — ABC/X/C′B′A′, pusat ay. 9 (DRAF)</button>
```
**Baru:**
```
<button type="button" data-model="infitar" aria-pressed="false" data-i18n="btnInfitar">Al-Infitar (82) — ABC/X/C′B′A′, pusat ay. 9 (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

### Penggantian #38 — tombol i18n [id]

**Lama (jangkar — tepat 1× di live):**
```
btnInfitar: "Al-Infitar (82) — ABC/X/C′B′A′, pusat ay. 9 (DRAF)"
```
**Baru:**
```
btnInfitar: "Al-Infitar (82) — ABC/X/C′B′A′, pusat ay. 9 (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Penggantian #39 — tombol i18n [en]

**Lama (jangkar — tepat 1× di live):**
```
btnInfitar: "Al-Infitar (82) — ABC/X/C′B′A′, centre v. 9 (DRAFT)"
```
**Baru:**
```
btnInfitar: "Al-Infitar (82) — ABC/X/C′B′A′, centre v. 9 (VALIDATED attribution; scheme stays DRAFT)"
```

### Penggantian #40 — tombol i18n [ar]

**Lama (jangkar — tepat 1× di live):**
```
btnInfitar: "الانفطار (82) — ABC/X/C′B′A′، المركز الآية 9 (مسودة)"
```
**Baru:**
```
btnInfitar: "الانفطار (82) — ABC/X/C′B′A′، المركز الآية 9 (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Penggantian #41 — MODEL_NAMES

**Lama (jangkar — tepat 1× di live):**
```
infitar:"Al-Infitar (82) — Cuypers 2003 (DRAF)"
```
**Baru:**
```
infitar:"Al-Infitar (82) — Cuypers 2003 (TERVALIDASI atribusi)"
```

## §88. `mutaffifin` — QS 83 Al-Mutaffifin — NAIKKAN ATRIBUSI

- **Kunci model:** `mutaffifin` · **Surah:** QS 83 · **`pivotIndex` live:** 1 (TIDAK berubah) · **`mapStatus` live:** TIDAK ADA field (lencana DRAF) → `"validated"`.
- **Lokasi blok `RING_MODELS`:** baris 4444–4465 · **judul:** baris 4446 · **source:** baris 4447 · **modelNote:** baris 4448 · **tombol HTML:** baris 651 · **tombol i18n `btnMutaffifin`:** baris 1145, 1250, 1355 (ID/EN/AR) · **`MODEL_NAMES`:** baris 7947.

### Penggantian #42 — RING_MODELS mapStatus (sisip)

**Lama (jangkar — tepat 1× di live):**
```
      mutaffifin: {
        pivotIndex: 1,
```
**Baru:**
```
      mutaffifin: {
        mapStatus: "validated",
        pivotIndex: 1,
```

### Penggantian #43 — title [id]

**Lama (jangkar — tepat 1× di live):**
```
id:"Struktur berpusat — Al-Mutaffifin (QS 83), Cuypers 2003: A 1–17 / x 18–28 / A′ 29–36, pusat kenikmatan surga 18–28 (DRAF)"
```
**Baru:**
```
id:"Struktur berpusat — Al-Mutaffifin (QS 83), Cuypers 2003: A 1–17 / x 18–28 / A′ 29–36, pusat kenikmatan surga 18–28 (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Penggantian #44 — title [en]

**Lama (jangkar — tepat 1× di live):**
```
en:"Centred structure — Al-Mutaffifin (QS 83), Cuypers 2003: A 1–17 / x 18–28 / A′ 29–36, centre the delights of Paradise 18–28 (DRAFT)"
```
**Baru:**
```
en:"Centred structure — Al-Mutaffifin (QS 83), Cuypers 2003: A 1–17 / x 18–28 / A′ 29–36, centre the delights of Paradise 18–28 (VALIDATED attribution; scheme stays DRAFT)"
```

### Penggantian #45 — title [ar]

**Lama (jangkar — tepat 1× di live):**
```
ar:"البنية المتمركزة — المطففين (83)، كويبرس 2003: A ‏1–17 / x ‏18–28 / A′ ‏29–36، المركز نعيم الجنة 18–28 (مسودة)"
```
**Baru:**
```
ar:"البنية المتمركزة — المطففين (83)، كويبرس 2003: A ‏1–17 / x ‏18–28 / A′ ‏29–36، المركز نعيم الجنة 18–28 (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Penggantian #46 — source [id/en/ar] (baris 4447)

**Mode:** satu baris penuh (baris 4447) — lihat §0.3 butir 1. Nilai per bahasa:

**[id] lama:**
```
Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, IFAO — teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/037/05); status model DRAF
```
**[id] baru:**
```
Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, IFAO — teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/037/05); status model: atribusi TERVALIDASI; skema DRAF
```

**[en] lama:**
```
Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, IFAO — the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/037/05); DRAFT model status
```
**[en] baru:**
```
Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, IFAO — the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/037/05); model status: attribution VALIDATED; scheme DRAFT
```

**[ar] lama:**
```
ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، IFAO — النص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/037/05)؛ حالة النموذج مسودة
```
**[ar] baru:**
```
ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، IFAO — النص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/037/05)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة
```

**Baris lama (jangkar penerapan):**
```
        source: { id:"Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, IFAO — teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/037/05); status model DRAF", en:"Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, IFAO — the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/037/05); DRAFT model status", ar:"ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، IFAO — النص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/037/05)؛ حالة النموذج مسودة" },
```
**Baris baru:**
```
        source: { id:"Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, IFAO — teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/037/05); status model: atribusi TERVALIDASI; skema DRAF", en:"Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, IFAO — the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/037/05); model status: attribution VALIDATED; scheme DRAFT", ar:"ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، IFAO — النص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/037/05)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة" },
```

### Penggantian #47 — modelNote [id]

**Lama (jangkar — tepat 1× di live):**
```
id:"MASUK PROTOTIPE sebagai DRAF. Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 37, 2003): tiga bagian berpusat 1–17 / 18–28 / 29–36; pusatnya bagian 18–28 — kitab orang-orang baik di 'Illiyyīn dan kenikmatan surga. Bagian 1 = dua sub-bagian paralel 1–9 / 10–17 (kecurangan takaran, lalu kitab orang-orang durhaka di Sijjīn). Bagian 3 = 29–32 / 33 / 34–36 dengan pusat ay. 33 — ejekan di dunia dibalas di akhirat. Cuypers MENOLAK pembagian Neuwirth (1–6 / 7–28 / 29–36). CATATAN KEJUJURAN: sama seperti QS 81–82 — skema dari artikel Prancis 2003; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku."
```
**Baru:**
```
id:"MASUK PROTOTIPE sebagai DRAF — ATRIBUSI TERVALIDASI 2026-12-01 (butir 88). Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 37, 2003): tiga bagian berpusat 1–17 / 18–28 / 29–36; pusatnya bagian 18–28 — kitab orang-orang baik di 'Illiyyīn dan kenikmatan surga. Bagian 1 = dua sub-bagian paralel 1–9 / 10–17 (kecurangan takaran, lalu kitab orang-orang durhaka di Sijjīn). Bagian 3 = 29–32 / 33 / 34–36 dengan pusat ay. 33 — ejekan di dunia dibalas di akhirat. Cuypers MENOLAK pembagian Neuwirth (1–6 / 7–28 / 29–36). CATATAN KEJUJURAN: sama seperti QS 81–82 — skema dari artikel Prancis 2003; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 88): Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, dibaca penuh dari situs penerbit IFAO (https://www.ifao.egnet.net/anisl/037/05; §4 QS 83: tiga bagian berpusat 1–17 / 18–28 / 29–36, bagian tengah 18–28 gambaran nikmat surga bagi orang-orang benar — terverifikasi); skema tetap DRAF. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema. Cuypers secara eksplisit menolak pembagian Neuwirth (1–6 / 7–28 / 29–36) yang memotong bagian tengah."
```

### Penggantian #48 — modelNote [en]

**Lama (jangkar — tepat 1× di live):**
```
en:"ENTERS THE PROTOTYPE as DRAFT. The scheme is VALIDATED as a Cuypers attribution (AnIsl 37, 2003): a centred three-part structure 1–17 / 18–28 / 29–36; its centre is part 18–28 — the book of the righteous in 'Illiyyīn and the delights of Paradise. Part 1 is two parallel sub-parts 1–9 / 10–17 (cheating in measure, then the book of the wicked in Sijjīn). Part 3 is 29–32 / 33 / 34–36 with centre v. 33 — mockery in this world repaid in the next. Cuypers REJECTS Neuwirth's division (1–6 / 7–28 / 29–36). HONESTY NOTE: as with QS 81–82 — the scheme is from the 2003 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies."
```
**Baru:**
```
en:"ENTERS THE PROTOTYPE as DRAFT — ATTRIBUTION VALIDATED 2026-12-01 (item 88). The scheme is VALIDATED as a Cuypers attribution (AnIsl 37, 2003): a centred three-part structure 1–17 / 18–28 / 29–36; its centre is part 18–28 — the book of the righteous in 'Illiyyīn and the delights of Paradise. Part 1 is two parallel sub-parts 1–9 / 10–17 (cheating in measure, then the book of the wicked in Sijjīn). Part 3 is 29–32 / 33 / 34–36 with centre v. 33 — mockery in this world repaid in the next. Cuypers REJECTS Neuwirth's division (1–6 / 7–28 / 29–36). HONESTY NOTE: as with QS 81–82 — the scheme is from the 2003 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 88): Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, read in full from the publisher's IFAO site (https://www.ifao.egnet.net/anisl/037/05; §4 on QS 83: three centred parts 1–17 / 18–28 / 29–36, the middle part 18–28 a depiction of the delights of Paradise for the righteous — verified); the scheme stays DRAFT. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme. Cuypers explicitly rejects Neuwirth's division (1–6 / 7–28 / 29–36), which cuts through the middle part."
```

### Penggantian #49 — modelNote [ar]

**Lama (jangkar — tepat 1× di live):**
```
ar:"يدخل النموذج مسودةً. والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏37، 2003): بنية متمركزة من ثلاثة أجزاء 1–17 / 18–28 / 29–36؛ ومركزها الجزء 18–28 — كتاب الأبرار في عليين ونعيم الجنة. والجزء 1 مقطعان فرعيان متوازيان 1–9 / 10–17 (التطفيف في الكيل، ثم كتاب الفجار في سجين). والجزء 3 هو 29–32 / 33 / 34–36 ومركزه الآية 33 — سخرية الدنيا تُردّ في الآخرة. وكويبرس يرفض تقسيم نويفيرت (1–6 / 7–28 / 29–36). وملاحظة صدق: كما في سورتي 81–82 — المخطط من المقال الفرنسي 2003؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ."
```
**Baru:**
```
ar:"يدخل النموذج مسودةً — والنسبة موثّقة 2026-12-01 (البند 88). والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏37، 2003): بنية متمركزة من ثلاثة أجزاء 1–17 / 18–28 / 29–36؛ ومركزها الجزء 18–28 — كتاب الأبرار في عليين ونعيم الجنة. والجزء 1 مقطعان فرعيان متوازيان 1–9 / 10–17 (التطفيف في الكيل، ثم كتاب الفجار في سجين). والجزء 3 هو 29–32 / 33 / 34–36 ومركزه الآية 33 — سخرية الدنيا تُردّ في الآخرة. وكويبرس يرفض تقسيم نويفيرت (1–6 / 7–28 / 29–36). وملاحظة صدق: كما في سورتي 81–82 — المخطط من المقال الفرنسي 2003؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 88): ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، مقروء كاملًا من موقع الناشر ‏IFAO (‏https://www.ifao.egnet.net/anisl/037/05؛ الفقرة 4 عن سورة 83: ثلاثة أجزاء متمركزة 1–17 / 18–28 / 29–36، والجزء الأوسط 18–28 وصف نعيم الجنة للأبرار — موثّق)؛ والمخطط يبقى مسودة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط. وكويبرس يرفض صراحة تقسيم نويفيرت (1–6 / 7–28 / 29–36) الذي يقطع الجزء الأوسط."
```

### Penggantian #50 — tombol HTML [id]

**Lama (jangkar — tepat 1× di live):**
```
<button type="button" data-model="mutaffifin" aria-pressed="false" data-i18n="btnMutaffifin">Al-Mutaffifin (83) — berpusat, kenikmatan surga 18–28 (DRAF)</button>
```
**Baru:**
```
<button type="button" data-model="mutaffifin" aria-pressed="false" data-i18n="btnMutaffifin">Al-Mutaffifin (83) — berpusat, kenikmatan surga 18–28 (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

### Penggantian #51 — tombol i18n [id]

**Lama (jangkar — tepat 1× di live):**
```
btnMutaffifin: "Al-Mutaffifin (83) — berpusat, kenikmatan surga 18–28 (DRAF)"
```
**Baru:**
```
btnMutaffifin: "Al-Mutaffifin (83) — berpusat, kenikmatan surga 18–28 (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Penggantian #52 — tombol i18n [en]

**Lama (jangkar — tepat 1× di live):**
```
btnMutaffifin: "Al-Mutaffifin (83) — centred, Paradise delights 18–28 (DRAFT)"
```
**Baru:**
```
btnMutaffifin: "Al-Mutaffifin (83) — centred, Paradise delights 18–28 (VALIDATED attribution; scheme stays DRAFT)"
```

### Penggantian #53 — tombol i18n [ar]

**Lama (jangkar — tepat 1× di live):**
```
btnMutaffifin: "المطففين (83) — متمركزة، نعيم الجنة 18–28 (مسودة)"
```
**Baru:**
```
btnMutaffifin: "المطففين (83) — متمركزة، نعيم الجنة 18–28 (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Penggantian #54 — MODEL_NAMES

**Lama (jangkar — tepat 1× di live):**
```
mutaffifin:"Al-Mutaffifin (83) — Cuypers 2003 (DRAF)"
```
**Baru:**
```
mutaffifin:"Al-Mutaffifin (83) — Cuypers 2003 (TERVALIDASI atribusi)"
```

## §89. `inshiqaq` — QS 84 Al-Inshiqaq — NAIKKAN ATRIBUSI

- **Kunci model:** `inshiqaq` · **Surah:** QS 84 · **`pivotIndex` live:** -1 (TIDAK berubah) · **`mapStatus` live:** TIDAK ADA field (lencana DRAF) → `"validated"`.
- **Lokasi blok `RING_MODELS`:** baris 4467–4483 · **judul:** baris 4469 · **source:** baris 4470 · **modelNote:** baris 4471 · **tombol HTML:** baris 652 · **tombol i18n `btnInshiqaq`:** baris 1145, 1250, 1355 (ID/EN/AR) · **`MODEL_NAMES`:** baris 7947.

### Penggantian #55 — RING_MODELS mapStatus (sisip)

**Lama (jangkar — tepat 1× di live):**
```
      inshiqaq: {
        pivotIndex: -1,
```
**Baru:**
```
      inshiqaq: {
        mapStatus: "validated",
        pivotIndex: -1,
```

### Penggantian #56 — title [id]

**Lama (jangkar — tepat 1× di live):**
```
id:"Struktur paralel — Al-Inshiqaq (QS 84), Cuypers 2003: dua bagian sejajar 1–15 // 16–25, masing-masing berpusat (ay. 6 & ay. 19) — BUKAN cincin tingkat surah (DRAF)"
```
**Baru:**
```
id:"Struktur paralel — Al-Inshiqaq (QS 84), Cuypers 2003: dua bagian sejajar 1–15 // 16–25, masing-masing berpusat (ay. 6 & ay. 19) — BUKAN cincin tingkat surah (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Penggantian #57 — title [en]

**Lama (jangkar — tepat 1× di live):**
```
en:"Parallel structure — Al-Inshiqaq (QS 84), Cuypers 2003: two parallel parts 1–15 // 16–25, each centred (vv. 6 & 19) — NOT a surah-level ring (DRAFT)"
```
**Baru:**
```
en:"Parallel structure — Al-Inshiqaq (QS 84), Cuypers 2003: two parallel parts 1–15 // 16–25, each centred (vv. 6 & 19) — NOT a surah-level ring (VALIDATED attribution; scheme stays DRAFT)"
```

### Penggantian #58 — title [ar]

**Lama (jangkar — tepat 1× di live):**
```
ar:"بنية متوازية — الانشقاق (84)، كويبرس 2003: جزءان متوازيان 1–15 // 16–25، وكل منهما متمركز (الآيتان 6 و19) — ليست حلقة على مستوى السورة (مسودة)"
```
**Baru:**
```
ar:"بنية متوازية — الانشقاق (84)، كويبرس 2003: جزءان متوازيان 1–15 // 16–25، وكل منهما متمركز (الآيتان 6 و19) — ليست حلقة على مستوى السورة (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Penggantian #59 — source [id/en/ar] (baris 4470)

**Mode:** satu baris penuh (baris 4470) — lihat §0.3 butir 1. Nilai per bahasa:

**[id] lama:**
```
Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, IFAO — teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/037/05); status model DRAF
```
**[id] baru:**
```
Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, IFAO — teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/037/05); status model: atribusi TERVALIDASI; skema DRAF
```

**[en] lama:**
```
Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, IFAO — the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/037/05); DRAFT model status
```
**[en] baru:**
```
Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, IFAO — the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/037/05); model status: attribution VALIDATED; scheme DRAFT
```

**[ar] lama:**
```
ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، IFAO — النص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/037/05)؛ حالة النموذج مسودة
```
**[ar] baru:**
```
ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، IFAO — النص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/037/05)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة
```

**Baris lama (jangkar penerapan):**
```
        source: { id:"Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, IFAO — teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/037/05); status model DRAF", en:"Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, IFAO — the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/037/05); DRAFT model status", ar:"ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، IFAO — النص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/037/05)؛ حالة النموذج مسودة" },
```
**Baris baru:**
```
        source: { id:"Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, IFAO — teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/037/05); status model: atribusi TERVALIDASI; skema DRAF", en:"Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, IFAO — the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/037/05); model status: attribution VALIDATED; scheme DRAFT", ar:"ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، IFAO — النص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/037/05)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة" },
```

### Penggantian #60 — modelNote [id]

**Lama (jangkar — tepat 1× di live):**
```
id:"MASUK PROTOTIPE sebagai DRAF — dengan CATATAN BENTUK yang wajib dibaca: surah ini BUKAN cincin tingkat surah menurut Cuypers (AnIsl 37, 2003), melainkan DUA BAGIAN PARALEL 1–15 // 16–25; masing-masing bagian sendiri tiga morceau berpusat (1–5 / 6 / 7–15 // 16–18 / 19 / 20–25) dengan pusat ay. 6 (panggilan 'wahai manusia, sungguh engkau berusaha menuju Tuhanmu') dan ay. 19 (sumpah 'kamu benar-benar akan menjalani keadaan demi keadaan'). Model ini ditampilkan sebagai dua sisi sejajar, bukan cincin — jangan dibaca sebagai struktur konsentris. CATATAN KEJUJURAN: sama seperti QS 81–83 — skema dari artikel Prancis 2003; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku."
```
**Baru:**
```
id:"MASUK PROTOTIPE sebagai DRAF — ATRIBUSI TERVALIDASI 2026-12-01 (butir 89). CATATAN BENTUK yang wajib dibaca: surah ini BUKAN cincin tingkat surah menurut Cuypers (AnIsl 37, 2003), melainkan DUA BAGIAN PARALEL 1–15 // 16–25; masing-masing bagian sendiri tiga morceau berpusat (1–5 / 6 / 7–15 // 16–18 / 19 / 20–25) dengan pusat ay. 6 (panggilan 'wahai manusia, sungguh engkau berusaha menuju Tuhanmu') dan ay. 19 (sumpah 'kamu benar-benar akan menjalani keadaan demi keadaan'). Model ini ditampilkan sebagai dua sisi sejajar, bukan cincin — jangan dibaca sebagai struktur konsentris. CATATAN KEJUJURAN: sama seperti QS 81–83 — skema dari artikel Prancis 2003; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 89): Michel Cuypers, « La composition rhétorique des sourates 81 à 84 », Annales islamologiques 37 (2003), hlm. 91–136, dibaca penuh dari situs penerbit IFAO (https://www.ifao.egnet.net/anisl/037/05; §5 QS 84: dua bagian paralel 1–15 // 16–25, masing-masing tiga morceau berpusat (1–5 / 6 / 7–15 // 16–18 / 19 / 20–25) — terverifikasi); skema tetap DRAF sebagai struktur paralel, bukan cincin berpusa tunggal. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema. Cuypers menyatakan eksplisit bahwa ay. 19, di pusat bagian kedua, berkorespondensi dengan ay. 6, segmen pusat bagian pertama."
```

### Penggantian #61 — modelNote [en]

**Lama (jangkar — tepat 1× di live):**
```
en:"ENTERS THE PROTOTYPE as DRAFT — with a MANDATORY FORM NOTE: this surah is NOT a surah-level ring in Cuypers (AnIsl 37, 2003), but TWO PARALLEL PARTS 1–15 // 16–25; each part is itself three centred morceaux (1–5 / 6 / 7–15 // 16–18 / 19 / 20–25) with centres v. 6 (the call 'O man, indeed you are labouring toward your Lord') and v. 19 (the oath 'you will surely pass from state to state'). This model is shown as two parallel sides, not a ring — do not read it as a concentric structure. HONESTY NOTE: as with QS 81–83 — the scheme is from the 2003 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies."
```
**Baru:**
```
en:"ENTERS THE PROTOTYPE as DRAFT — ATTRIBUTION VALIDATED 2026-12-01 (item 89). MANDATORY FORM NOTE: this surah is NOT a surah-level ring in Cuypers (AnIsl 37, 2003), but TWO PARALLEL PARTS 1–15 // 16–25; each part is itself three centred morceaux (1–5 / 6 / 7–15 // 16–18 / 19 / 20–25) with centres v. 6 (the call 'O man, indeed you are labouring toward your Lord') and v. 19 (the oath 'you will surely pass from state to state'). This model is shown as two parallel sides, not a ring — do not read it as a concentric structure. HONESTY NOTE: as with QS 81–83 — the scheme is from the 2003 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 89): Michel Cuypers, 'La composition rhétorique des sourates 81 à 84', Annales islamologiques 37 (2003), pp. 91–136, read in full from the publisher's IFAO site (https://www.ifao.egnet.net/anisl/037/05; §5 on QS 84: two parallel parts 1–15 // 16–25, each of three centred morceaux (1–5 / 6 / 7–15 // 16–18 / 19 / 20–25) — verified); the scheme stays DRAFT as a parallel structure, not a single-centred ring. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme. Cuypers states explicitly that v. 19, at the centre of the second part, corresponds exactly to v. 6, the central segment of the first part."
```

### Penggantian #62 — modelNote [ar]

**Lama (jangkar — tepat 1× di live):**
```
ar:"يدخل النموذج مسودةً — مع ملاحظة شكل إلزامية: هذه السورة ليست حلقة على مستوى السورة عند كويبرس (AnIsl ‏37، 2003)، بل جزءان متوازيان 1–15 // 16–25؛ وكل جزء نفسه ثلاثة مقاطع متمركزة (1–5 / 6 / 7–15 // 16–18 / 19 / 20–25) ومركزاه الآية 6 (النداء «يا أيها الإنسان إنك كادح إلى ربك») والآية 19 (القسم «لتركبن طبقًا عن طبق»). ويُعرض هذا النموذج طرفين متوازيين، لا حلقة — فلا يُقرأ بنيةً متحدة المركز. وملاحظة صدق: كما في سور 81–83 — المخطط من المقال الفرنسي 2003؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ."
```
**Baru:**
```
ar:"يدخل النموذج مسودةً — والنسبة موثّقة 2026-12-01 (البند 89). ملاحظة شكل إلزامية: هذه السورة ليست حلقة على مستوى السورة عند كويبرس (AnIsl ‏37، 2003)، بل جزءان متوازيان 1–15 // 16–25؛ وكل جزء نفسه ثلاثة مقاطع متمركزة (1–5 / 6 / 7–15 // 16–18 / 19 / 20–25) ومركزاه الآية 6 (النداء «يا أيها الإنسان إنك كادح إلى ربك») والآية 19 (القسم «لتركبن طبقًا عن طبق»). ويُعرض هذا النموذج طرفين متوازيين، لا حلقة — فلا يُقرأ بنيةً متحدة المركز. وملاحظة صدق: كما في سور 81–83 — المخطط من المقال الفرنسي 2003؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 89): ميشيل كويبرس، «La composition rhétorique des sourates 81 à 84»، Annales islamologiques ‏37 (2003)، ص 91–136، مقروء كاملًا من موقع الناشر ‏IFAO (‏https://www.ifao.egnet.net/anisl/037/05؛ الفقرة 5 عن سورة 84: جزءان متوازيان 1–15 // 16–25، كل منهما من ثلاثة مقاطع متمركزة (1–5 / 6 / 7–15 // 16–18 / 19 / 20–25) — موثّق)؛ والمخطط يبقى مسودة بوصفه بنية متوازية، لا حلقة ذات مركز واحد. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط. وكويبرس يصرّح بأن الآية 19، في مركز الجزء الثاني، تقابل الآية 6، المقطع المركزي للجزء الأول."
```

### Penggantian #63 — tombol HTML [id]

**Lama (jangkar — tepat 1× di live):**
```
<button type="button" data-model="inshiqaq" aria-pressed="false" data-i18n="btnInshiqaq">Al-Inshiqaq (84) — dua bagian paralel, BUKAN cincin (DRAF)</button>
```
**Baru:**
```
<button type="button" data-model="inshiqaq" aria-pressed="false" data-i18n="btnInshiqaq">Al-Inshiqaq (84) — dua bagian paralel, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

### Penggantian #64 — tombol i18n [id]

**Lama (jangkar — tepat 1× di live):**
```
btnInshiqaq: "Al-Inshiqaq (84) — dua bagian paralel, BUKAN cincin (DRAF)"
```
**Baru:**
```
btnInshiqaq: "Al-Inshiqaq (84) — dua bagian paralel, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Penggantian #65 — tombol i18n [en]

**Lama (jangkar — tepat 1× di live):**
```
btnInshiqaq: "Al-Inshiqaq (84) — two parallel parts, NOT a ring (DRAFT)"
```
**Baru:**
```
btnInshiqaq: "Al-Inshiqaq (84) — two parallel parts, NOT a ring (VALIDATED attribution; scheme stays DRAFT)"
```

### Penggantian #66 — tombol i18n [ar]

**Lama (jangkar — tepat 1× di live):**
```
btnInshiqaq: "الانشقاق (84) — جزءان متوازيان، ليست حلقة (مسودة)"
```
**Baru:**
```
btnInshiqaq: "الانشقاق (84) — جزءان متوازيان، ليست حلقة (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Penggantian #67 — MODEL_NAMES

**Lama (jangkar — tepat 1× di live):**
```
inshiqaq:"Al-Inshiqaq (84) — paralel Cuypers 2003 (DRAF)"
```
**Baru:**
```
inshiqaq:"Al-Inshiqaq (84) — paralel Cuypers 2003 (TERVALIDASI atribusi)"
```

## §6. Hasil uji cermin (salinan di /tmp — live TIDAK disentuh)

Cermin: `/tmp/extract-85-89/mirror.html` (salinan `index.html` live + seluruh 67 penggantian di atas, diterapkan via skrip Python `/tmp/extract-85-89/build.py`; skrip ekstraksi `/tmp/extract-85-89/extract.py`). Perintah verifikasi exit-code-safe (`grep -c … || true`; `diff … || true`).

| Pemeriksaan | Live | Cermin | Hasil |
|---|---|---|---|
| Jangkar lama tiap penggantian `str` | 1× | 0× | Lolos (63 penggantian) |
| String baru tiap penggantian `str` | — | 1× | Lolos |
| Baris `source` lama AnIsl 37 (4 model) | 4× | 0× | Lolos |
| Baris `source` baru AnIsl 37 | 0× | 4× | Lolos |
| Nilai `source` lama AnIsl 37 per bahasa | 4× | 0× | Lolos |
| Nilai `source` baru AnIsl 37 per bahasa | 0× | 4× | Lolos |
| `node --check` pada `<script>` hasil ekstraksi cermin | — | rc = 0 | **Lolos** |
| Hero `<b>117</b>` | ada | ada | Lolos |
| Kunci `RING_MODELS` | 117 | 117 | Lolos |
| Jumlah field `pivotIndex` | 88 | 88 | Lolos |
| Total nilai `pivotIndex` | 113 | 113 | Lolos |
| `mapStatus: "validated",` (tanpa petik) | 24 | 28 | +4 (86–89) |
| `"mapStatus": "validated",` (berpetik) | 0 | 1 | +1 (85 `nas`) |
| `mapStatus: "validatedAttr",` | 4 | 4 | Tidak berubah |
| `"mapStatus": "draft",` (berpetik) | 5 | 4 | −1 (`nas`) |
| `mapStatus: "draft",` (tanpa petik) | 2 | 2 | Tidak berubah |
| Baris live yang berubah | — | 31 baris | Semua di dalam wilayah yang dibolehkan (5 blok model + 5 tombol HTML + 3 baris i18n + 1 baris `MODEL_NAMES`) |
| Baris cermin yang berubah/disisip | — | 35 baris | = 31 baris berubah + 4 baris `mapStatus` sisipan |
| Baris `segments` / field `pivotIndex` yang berubah | — | 0 | Lolos |

**Dampak hitungan otomatis (Bagian 4, dihitung dari `mapStatus`):** bila hanya Tim 1 ini diterapkan, hijau 28 → **33** (`validated` 24→28 + `validatedAttr` 4 tetap), DRAF 87 → **82**. (Batch penuh 85–116 bila seluruhnya disetujui: hijau 28 → 50, DRAF 87 → 65 — lihat laporan sintesis §0.)

## §7. Yang TIDAK disentuh / pertanyaan terbuka

- **Baris `stat1` “terbaru”** (HTML baris 487; i18n ID baris 1141, EN 1246, AR ~1351: “…atribusi QS 92 Al-Layl naik ke TERVALIDASI…”) TIDAK diubah dalam payload ini. Baris itu menyebut kabar terbaru; apakah ia harus diperbarui mengikuti batch ini adalah keputusan koordinator, bukan bagian dari pola §9A 81/82 per model.
- **`RING_FOR_SURAH`, hero, `MODEL_NAMES` model lain, dan seluruh model di luar kelima ini** tidak disentuh.
- **Judul `nas`:** tambahan saksi Cuypers (lihat §0.3 butir 4) adalah usulan yang boleh dipangkas.
- **Tidak ada penghambat jangkar.** Semua 67 penggantian terverifikasi 1× (atau per-baris untuk source AnIsl 37) sebelum diterapkan pada cermin.

## §8. Cara menerapkan (untuk koordinator/penerap)

1. Terapkan `.replacements.json` secara programatik (urut sesuai nomor `#n`; mode `str` = `replace(old, new, 1)` dengan prasyarat hitungan 1×; mode `line` = ganti baris penuh pada nomor baris yang tercantum, di dalam blok model yang bersangkutan).
2. Ulangi verifikasi §6 pada hasil penerapan: `grep -c` tiap jangkar lama = 0, tiap string baru = 1 (baris source baru AnIsl 37 = 4), ekstrak `<script>` lalu `node --check` (harus rc 0), hero tetap 117, kunci `RING_MODELS` 117, total `pivotIndex` 113.
3. Periksa visual/lencana Bagian 1 untuk kelima model (lencana hijau “Pemetaan: TERVALIDASI”, tombol berlabel “(TERVALIDASI atribusi; skema tetap DRAF)”).
