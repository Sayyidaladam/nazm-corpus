# Inventaris Validasi Menyeluruh — Bagian B: Lapisan Munasabah 1–7 + Perbaikan Teks Prototipe

**Tanggal:** 2026-12-01 · **Status:** INVENTARIS + SPESIFIKASI PERBAIKAN — **bukan edit**.
Prototipe TIDAK disentuh, tidak ada push GitHub, tidak ada email. Semua perbaikan di bawah ini
berupa spesifikasi (teks lama → teks baru) untuk diterapkan koordinator/parent.

**Sumber yang dibaca sampai tuntas / diverifikasi:**
`gharnathi-ekstraksi-qs11-114.md` (sintesis), `gharnathi-audit-qs1-10.md` (pilot),
`gharnathi-ekstraksi-qs78-114.md` (§4.8 al-Buruj dibaca ulang),
`payload-prototipe-gharnathi-draf-2026-12-01.md` (§0–§7),
`ekstraksi-tanasuq-isi-tautan.md` (§2, §6, §9, §12),
`ekstraksi-islahi-pair-list.md` (§2, §5–§9, §11, Lampiran A),
`verifikasi-marasid-cakupan.md`, `penutup-hijau-lapisan.md`,
`spec-edit-lapisan7-biqai-qs51.md`, `ekstraksi-biqai-qs42-tengah.md` (§5–§8),
`validasi-menyeluruh-inventaris-prototipe.md` (inspeksi live 2026-12-01 14:49 PST),
salinan kerja lokal prototipe `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`
(2.543.856 karakter, diubah 2026-12-01 21:38 — dipakai sebagai sumber teks tampil),
`qs19-heavenly-order-parts-2-9.md` (§1.2, §12), `qs19-maryam-neuwirth-zahniser.md`,
`payload-prototipe-qs19-yahya-2026-12-01.md` (§8.3), `crosscheck-gemini-fase3-qs19.md`.

**Metode verifikasi teks prototipe:** semua kutipan "teks tampil" di bawah ini diambil dari salinan
lokal di atas (bukan dari artefak live — subagen ini tidak memiliki `artifact.inspect`).
Kesesuaiannya dengan live dikonfirmasi sebagian oleh inspeksi live 14:49 PST
(`validasi-menyeluruh-inventaris-prototipe.md`), yang mengutip teks yang sama untuk
layFoot, QS 109, QS 111, QS 85, dan kartu Lapisan 7. Bila salinan lokal dan live
berselisih, koordinator WAJIB memeriksa jangkar di live sebelum menerapkan (§6.1 payload
Gharnathi).

**Konvensi klasifikasi (dipakai konsisten di seluruh berkas):**
- **(a) Siap diterapkan** — perbaikan persis tersedia (teks lama → teks baru di bawah);
  tinggal keputusan/penerapan, tidak butuh bukti baru.
- **(b) Butuh keputusan pengguna** — ada pilihan antartafsir/ambang, atau perubahan status;
  tidak boleh diputuskan sepihak oleh subagen.
- **(c) Terblokir / butuh sumber baru** — tidak dapat diselesaikan tanpa bacaan primer baru,
  pemeriksaan cetakan, OCR, atau akses eksternal; dicatat apa yang kurang dan rute yang mungkin.

---

## §0 Penyesuaian dari inspeksi prototipe live (audit 2026-12-01 14:49 PST)

| # | Temuan inspeksi | Penyesuaian di inventaris ini |
|---|---|---|
| 0.1 | QS 109 label "CERMIN" SUDAH mendarat di live (tombol "cermin Heavenly Order (DRAF)", hero "CERMIN AB/B′A′") | Perbaikan PARALEL→CERMIN dicatat **SELESAI** — bukan butir terbuka (§7.2). |
| 0.2 | QS 111 tampil ABC/B′A′ pusat ay. 3, label HO "in Hell" pada A′ sudah dikoreksi — TAPI rentang ayat per segmen belum terverifikasi dari data model | **TERJAWAB di sini:** rentang per segmen ADA di data model (§7.3) — `segments` masad: A ref 111:1, B ref 111:2, C (lab "C") ref 111:3, B′ ref 111:4, A′ ref 111:5; `pivotIndex: 2`. Bukan butir terbuka lagi. |
| 0.3 | QS 85 model utama Cuypers disebut TERVALIDASI (atribusi) di pengantar/hero tetapi tombolnya "(DRAF)" | Butir kelas **(a)** baru — spesifikasi persis di §7.4 (bukan perubahan status). |
| 0.4 | Kartu Lapisan 7 masih menulis tubuh tengah QS 42 (42:10–50) "belum dibaca" — padahal sudah dibaca penuh | Butir kelas **(a)** baru — spesifikasi persis di §6.2. |
| 0.5 | layFoot ("Status tiap lapisan:") tampak sudah konsisten 7 lapisan | **Diverifikasi terhadap teks tampil (§7.1): klaim "layFoot penomoran usang" TIDAK terbukti** pada salinan lokal maupun kutipan inspeksi live — dicatat **SELESAI/bukan-butir**. Satu celah tersisa yang terkait tetapi berbeda tempat: `laySub` (§7.5). |
| 0.6 | Catatan DRAF lain yang tampil (Biqa'i QS 81–86, Cuypers) | Dicatat di §9 sebagai kelengkapan inventaris. |

---

## §1 Gharnathi 84→85 DRAF — adakah sudut baru?

**Status: tetap DRAF. Klasifikasi: (c).**

### 1.1 Bukti yang dibaca ulang

Seluruh bab al-Buruj hanya satu paragraf pendek (dossier `gharnathi-ekstraksi-qs78-114.md`
§4.8, hlm. 359, disalin verbatim dari Shamela ed. Sha'bani):

> «وردت هذه السورة في قصة أصحاب الأخدود وقد تقدم هذا الضرب في سورة المجادلة وسورة
> النبأ وبينا وقوعه في أنفس السور ومتونها وهو أقرب فيما بين السورتين وأوضح.»

Terjemahan tim dossier: surah ini datang dengan kisah Ashab al-Ukhdud; "jenis" (*ḍarb*) ini
sudah lewat di surah al-Mujadalah (58) dan an-Naba' (78), dan telah dijelaskan terjadinya
di dalam surah-surah itu sendiri; "dan itu lebih dekat di antara kedua surah dan lebih jelas".

### 1.2 Sudut-sudut baru yang diperiksa (dan hasilnya)

1. **Ambiguitas "fīmā bayna as-sūratayn" (di antara kedua surah).** Satu-satunya celah
   tafsir yang belum dicatat eksplisit oleh dossier: frasa "kedua surah" itu secara
   gramatikal dapat merujuk (i) al-Mujadalah + an-Naba' (dua surah yang baru saja
   disebut — bacaan wajar tim dossier), ATAU (ii) al-Inshiqaq + al-Buruj (pasangan
   yang sedang dibahas). Bila bacaan (ii) yang dimaksud pengarang, kalimat itu
   justru menegaskan kaitan 84→85: pola Ukhdud itu "lebih dekat dan lebih jelas
   di antara kedua surah" ini. **Tetapi:** anteseden terdekat adalah Mujadalah +
   Naba', dan klausa sebelumnya ("telah kami jelaskan terjadinya di dalam
   surah-surah itu sendiri") merujuk pada penjelasan di dalam kedua surah
   tersebut — bukan pada 84/85. Bacaan (ii) mungkin secara gramatikal, lemah
   secara konteks. Ini BUKAN alasan eksplisit baru; ini ambiguitas yang layak
   dicatat, bukan dasar upgrade.
2. **Daftar pasangan "jelas" di muqaddimah (hlm. 184; pilot §1.3).** Pengarang sendiri
   menyebut pasangan yang kaitannya "jelas": Anfal–Bara'ah, Talaq–Tahrim,
   Takwir–Infitar, Duha–Sharh, Fil–Quraysh, Mu'awwidhatayn. **Al-Buruj tidak ada
   di daftar itu** — pengarang tidak menganggap 84→85 termasuk pasangan yang
   jelas. Menguatkan DRAF.
3. **Pola akhir→pembuka yang terbukti di Juz 'Amma.** Di bab-bab tetangga pengarang
   mengaitkan akhir surah → pembuka surah berikut secara eksplisit (83→84 kitab;
   85→86 kesaksian). Di bab al-Buruj tidak ada satu pun kalimat akhir→pembuka
   84→85. Ketiadaan ini konsisten di seluruh bab (satu paragraf).
4. **Isi tematik (Ukhud vs kitab).** Secara tematik dapat dikarang jembatan
   (penganiayaan orang beriman di 85 ↔ pembalasan amal di 84) — tetapi pengarang
   TIDAK mengatakannya, dan disiplin lab melarang mengarang kaitan. Tidak dipakai.

### 1.3 Putusan

Tidak ditemukan alasan eksplisit baru untuk 84→85. Satu-satunya temuan baru adalah
ambiguitas (1.2 butir 1). **Rekomendasi:** tambahkan satu catatan kaki DRAF di dossier
sintesis `gharnathi-ekstraksi-qs11-114.md` §7.1 (dan di butir kesenjangan idx 125
prototipe bila kelak direvisi): "Frasa «وهو أقرب فيما بين السورتين وأوضح» ambigu —
anteseden wajarnya al-Mujadalah + an-Naba'; bacaan alternatif (al-Inshiqaq +
al-Buruj) mungkin tetapi lemah; tidak dipakai sebagai alasan kaitan." Penyelesaian
definitif ambiguitas ini butuh edisi/naskah lain atau catatan muhaqqiq — **(c)**.

---

## §2 38 diskrepansi nomor ayat vs Tanzil — tercatat semua? Perlukah catatan prototipe dilengkapi?

**Status: semua 38 tercatat di dossier; catatan prototipe TIDAK perlu dilengkapi.
Klasifikasi: (a) — tidak ada tindakan.**

### 2.1 Verifikasi pencatatan dossier

Sintesis `gharnathi-ekstraksi-qs11-114.md` §5 memuat keenam tabel dengan jumlah
yang tepat: pilot QS 1–10 = **10** (§5.1); QS 12–25 = **6** (§5.2); QS 26–40 =
**4** (§5.3); QS 41–54 = **8** (§5.4); QS 55–77 = **9** (§5.5); QS 78–114 =
**1** (§5.6). **10 + 6 + 4 + 8 + 9 + 1 = 38. ✓** Termasuk dua kasus bukan-sekadar-digit
(penggabungan 21:72 + 12:22; kutipan gabungan 35:2–3 bernomor 2) dan catatan kasus
9:119 yang bukan kesalahan nomor (penutup tematik).

### 2.2 Isi catatan prototipe (butir lay6 idx 124, 3 bahasa)

Catatan prototipe memuat: angka 38 + asal (pilot 10 + baru 28); pola kekeliruan digit;
asal belum terjawab (cetakan vs OCR vs naskah); **6 contoh representatif**
(3:59; 29:45; 24:55; 3:110; 56:56; 6:35); kedua kasus penggabungan; kasus 9:119;
**dan penunjuk ke daftar lengkap: "Daftar lengkap 38 selisih ada di dossier per
rentang (§5 masing-masing)"** — kalimat penunjuk ini ADA di ketiga bahasa (ID/EN/AR,
teks persis di §3 berkas ini).

### 2.3 Putusan

Enam contoh + penunjuk ke daftar lengkap sudah memadai untuk kartu prototipe;
memuat seluruh 38 selisih di kartu akan menggelembungkan Lapisan 6 tanpa nilai tambah
(daftar lengkap sudah ada di dossier per rentang, terverifikasi §2.1). **Tidak ada
perbaikan yang diusulkan.** Yang tetap terbuka — dan BUKAN soal kelengkapan catatan —
adalah asal selisihnya (cetakan Sha'bani vs OCR Shamela vs naskah): **(c)**, perlu cek
cetakan langsung (warisan pilot §5.3, sintesis §7.6).

---

## §3 14 butir non-tautan Lapisan 6 — daftar persis + klasifikasi + spesifikasi

**Sumber teks:** daftar `lay6` di salinan lokal (127 butir `<li>`: 113 tautan + 14 butir
lain). Indeks butir non-tautan (payload §6.2, diverifikasi ulang dari salinan lokal):
**0, 1, 2, 13, 14, 29, 45, 60, 84, 122, 123, 124, 125, 126**.
(Indeks 12 adalah tautan 10→11 "Konteks penutup pilot" — SUDAH ditandai DRAF di
payload §2, bukan butir non-tautan.)

**Penanda DRAF yang dipakai** (persis seperti payload §1, tiga bahasa):
ID ` (ringkasan lab — DRAF)` · EN ` (lab summary — DRAFT)` · AR ` (خلاصة المختبر — مسودة)`,
ditempel di akhir ringkasan, sesudah titik terakhir, sebelum `</li>`.

### 3.1 Tabel klasifikasi

| Idx | Butir | Sifat | Putusan penandaan |
|---|---|---|---|
| 0 | Sifat karya | **Campuran**: kalimat 1–2 ringkasan lab atas sifat kitab; fakta pengarang (w. 708 H) + judul alternatif = primer TERVALIDASI; kalimat status lapisan sudah berlabel DRAF sendiri | **(a) Tidak ada tindakan** — penanda DRAF akhir akan salah mengesankan fakta pengarang/judul ikut DRAF; status lapisan sudah berlabel di dalam butir. |
| 1 | Pernyataan tujuan pengarang (Muqaddimah hlm. 180) | **Kutipan primer + parafrase atribusi** — header sudah "TERVALIDASI (atribusi)" | **(a) Tidak ada tindakan** — jangan tandai kutipan primer. |
| 2 | Bab QS 1 al-Fatihah | **Kutipan primer + parafrase atribusi** — header sudah "TERVALIDASI (atribusi)" | **(a) Tidak ada tindakan.** |
| 13 | Perpanjangan rantai penuh (pengantar) | **Ringkasan lab murni** (framing lab atas ekstraksi; bukan kutipan, bukan atribusi primer) | **(a) TERAPKAN penanda akhir** — spesifikasi §3.3. |
| 14, 29, 45, 60, 84 | Judul Blok A–E | **Label struktural lab** (bukan klaim isi); hitungan terverifikasi: A 14, B 15, C 14, D 23, E 37 = 103 ✓ | **(a) Tidak ada tindakan** — judul + hitungan benar, bukan ringkasan. |
| 122 | Temuan blok (a)–(d) | **Campuran**: (a)–(c) ringkasan lab atas isi primer TERVALIDASI, masing-masing berjangkar kutipan verbatim + halaman; (d) "Rangkuman penutup mushaf" = **ringkasan lab** (payload §6.2 menyebutnya eksplisit) | **(a) TERAPKAN penanda akhir hanya pada (d)** — spesifikasi §3.4. (a)–(c) tidak ditandai (berjangkar kutipan + halaman). |
| 123 | Daftar bab lengkap kitab | **Fakta primer TERVALIDASI** (116 entri, hlm. 178–386) + rujukan dossier | **(a) Tidak ada tindakan.** |
| 124 | Catatan anomali nomor ayat (38 selisih) | **Temuan lab terverifikasi** (38 selisih TERVALIDASI vs Tanzil) + penunjuk daftar lengkap | **(a) Tidak ada tindakan** — menandainya DRAF akan salah (temuan ini TERVALIDASI); lihat §2. |
| 125 | Kesenjangan yang tersisa (8 butir) | **Daftar DRAF yang sudah berlabel DRAF di isinya** | **(a) Tidak ada tindakan** — jangan tandai ulang. |
| 126 | Yang tetap DRAF | **Sudah berlabel DRAF di isinya** | **(a) Tidak ada tindakan.** |

**Ringkasan §3:** dari 14 butir, hanya **2 yang perlu penanda DRAF**: idx 13 (seluruh butir)
dan idx 122 butir (d) saja. 12 butir lainnya tidak ditandai, dengan alasan di tabel.
Tidak satu pun dari 14 butir ini adalah "turunan Suyuti" — semuanya berasal dari
ekstraksi Gharnathi/dossier lab sendiri; jebakan atribusi Suyuti tidak berlaku di sini
(berbeda dengan Lapisan 2 — lihat §4).

### 3.2 Daftar persis 14 butir (ID / EN / AR)

Teks di bawah ini disalin persis (inner HTML tiap `<li>`) dari salinan lokal prototipe:
ID = daftar statis `<ul data-i18n-html="lay6">` + kamus I18N `id` (keduanya identik
untuk ke-14 butir ini — diverifikasi); EN = kamus I18N `en`; AR = kamus I18N `ar`.

#### Indeks 0 — Sifat karya

**ID (statis + kamus id):**
```html
<li><b>Sifat karya — dicatat jujur:</b> kitab ini adalah <b>RANTAI SEKUENSIAL antar-surah</b> yang berjalan surah demi surah mengikuti urutan mushaf (QS 1 → 2 → 3 → … → 114); tiap bab surah dibuka dengan kaitan surah itu dengan surah sebelumnya. Di QS 1–114 <b>tidak ada satu pun</b> skema cincin (A–B–C–B′–A′), pusat (pivot), atau pasangan cermin intra-surah — karena itu kaitan-kaitan ini <b>tidak dipaksakan</b> menjadi pusat/pivot cincin. Pengarang: Ahmad b. Ibrahim b. al-Zubayr al-Thaqafi al-Gharnathi, Abu Ja'far (w. 708 H); judul kitab juga disebut <i>al-Burhan fi Tartib Suwar al-Qur'an</i>. <b>Status lapisan: DRAF</b> — rantai penuh 113 kaitan QS 1–114 di bawah ini diekstrak dari primer Shamela ed. Sha'bani (hlm. 178–386, dibaca langsung), dengan atribusi TERVALIDASI per kaitan (112 kaitan), kecuali 1 kaitan DRAF (84→85).</li>
```

**EN:**
```html
<li><b>The nature of the work — recorded honestly:</b> this book is a <b>SEQUENTIAL inter-surah CHAIN</b> that proceeds surah by surah in mushaf order (QS 1 → 2 → 3 → … → 114); each surah's chapter opens with that surah's link to the one before it. In QS 1–114 there is <b>not one</b> ring scheme (A–B–C–B′–A′), centre (pivot), or intra-surah mirror pair — so these links are <b>not forced</b> into a ring centre/pivot. Author: Ahmad b. Ibrahim b. al-Zubayr al-Thaqafi al-Gharnathi, Abu Ja'far (d. 708 AH); the book is also called <i>al-Burhan fi Tartib Suwar al-Qur'an</i>. <b>Layer status: DRAFT</b> — the full chain of 113 links QS 1–114 below was extracted from the primary text (Shamela, Sha'bani ed., pp. 178–386, read directly), each link's attribution VALIDATED (112 links), except 1 DRAFT link (84→85).</li>
```

**AR:**
```html
<li><b>طبيعة الكتاب — مدوّنة بصدق:</b> هذا الكتاب <b>سلسلة متتابعة بين السور</b> تسير سورةً سورة بترتيب المصحف (1 ← 2 ← 3 ← … ← 114)؛ وكل باب سورة يُفتتح بربطها بالسورة قبلها. وفي السور 1–114 <b>لا يوجد أي</b> مخطط حلقي (A–B–C–B′–A′) ولا مركز (محور) ولا زوج مرآتي داخل سورة — فلا تُفرض هذه الروابط مركزًا/محورًا حلقيًا. والمؤلف: أحمد بن إبراهيم بن الزبير الثقفي الغرناطي، أبو جعفر (ت 708 هـ)؛ ويُسمى الكتاب أيضًا <i>البرهان في ترتيب سور القرآن</i>. <b>حالة الطبقة: مسودة</b> — استُخرجت السلسلة الكاملة 113 رابطة للسور 1–114 أدناه من النص الأولي (الشاملة، تحقيق شعباني، ص 178–386، مقروءًا مباشرة) مع توثيق نسبة كل رابطة (112 رابطة)، باستثناء رابطة واحدة مسودة (84←85).</li>
```

#### Indeks 1 — Pernyataan tujuan pengarang

**ID (statis + kamus id):**
```html
<li><b>Pernyataan tujuan pengarang (Muqaddimah, hlm. 180) — TERVALIDASI (atribusi):</b> ia mengklaim belum ada yang menulis tentang kaitan antar-surah dalam urutan mushaf sebelum dia — «أما تعلق السور على ما ترتب في الإمام، واتفق عليه الصحابة الأعلام فمما لم يتعرض له فيما أعلم، ولا قرع أحد هذا الباب ممن تأخر أو تقدم» — dan mempersempit pembahasan hanya pada <i>tawjih tartib al-suwar</i>: penjelasan mengapa surah-surah tersusun dalam urutan mushaf seperti sekarang.</li>
```

**EN:**
```html
<li><b>The author's stated aim (Muqaddimah, p. 180) — VALIDATED (attribution):</b> he claims no one before him had written on the links between surahs in mushaf order — «أما تعلق السور على ما ترتب في الإمام، واتفق عليه الصحابة الأعلام فمما لم يتعرض له فيما أعلم، ولا قرع أحد هذا الباب ممن تأخر أو تقدم» — and narrowed his discussion to <i>tawjih tartib al-suwar</i> alone: explaining why the surahs stand in the mushaf order they do.</li>
```

**AR:**
```html
<li><b>بيان المؤلف لغايته (المقدمة، ص 180) — موثّق (نسبةً):</b> يزعم أنه لم يكتب أحد قبله في روابط السور بترتيب المصحف — «أما تعلق السور على ما ترتب في الإمام، واتفق عليه الصحابة الأعلام فمما لم يتعرض له فيما أعلم، ولا قرع أحد هذا الباب ممن تأخر أو تقدم» — وقصَر بحثه على <i>توجيه ترتيب السور</i> فحسب: بيان علة ترتيب السور في المصحف على ما هو عليه.</li>
```

#### Indeks 2 — Bab QS 1 al-Fatihah

**ID (statis + kamus id):**
```html
<li><b>Bab QS 1 al-Fatihah — mengapa ia di depan (hlm. 186–188) — TERVALIDASI (atribusi):</b> al-Fatihah memuat secara ringkas (<i>mujmal</i>) apa yang dirinci seluruh Kitab — «قد ذكر الناس كيفية تضمنها مجملا لما تفصل في الكتاب العزيز بجملته» —; ia wajib dihafal dan dibaca dalam salat; dibuka dengan hamdalah; menyebut pengutusan rasul dan perpecahan manusia (مهتدون / مغضوب عليهم / ضالون), dan bahwa kendali hidayah di tangan Allah («وإياك نستعين»).</li>
```

**EN:**
```html
<li><b>The QS 1 chapter, on al-Fatihah — why it stands first (pp. 186–188) — VALIDATED (attribution):</b> al-Fatihah contains in summary (<i>mujmal</i>) what the whole Book spells out — «قد ذكر الناس كيفية تضمنها مجملا لما تفصل في الكتاب العزيز بجملته» —; it must be memorised and recited in prayer; it opens with the hamdalah; it mentions the sending of messengers and the division of mankind (مهتدون / مغضوب عليهم / ضالون), and that guidance rests in Allah's hand («وإياك نستعين»).</li>
```

**AR:**
```html
<li><b>باب سورة 1 الفاتحة — لماذا هي في المقدمة (ص 186–188) — موثّق (نسبةً):</b> الفاتحة تضم مجملًا ما فصّله الكتاب كله — «قد ذكر الناس كيفية تضمنها مجملا لما تفصل في الكتاب العزيز بجملته» —؛ ويجب حفظها وقراءتها في الصلاة؛ وتُفتتح بالحمدلة؛ وتذكر إرسال الرسل وافتراق الناس (مهتدون / مغضوب عليهم / ضالون)، وأن زمام الهداية بيد الله («وإياك نستعين»).</li>
```

#### Indeks 13 — Perpanjangan rantai penuh (pengantar)

**ID (statis + kamus id):**
```html
<li><b>Perpanjangan rantai penuh (ekstraksi 2026-12-01):</b> 103 kaitan baru berikut melengkapi pilot menjadi <b>113 kaitan</b> (1→2 s.d. 113→114) — <b>112 TERVALIDASI (atribusi)</b> + <b>1 DRAF</b> (84→85); primer Shamela ed. Sha'bani hlm. 178–386 dibaca langsung; nomor ayat dicek ke Tanzil v1.1. Tiap kaitan: inti kaitan, halaman edisi Sha'bani, status atribusi, dan kutipan Arab singkat dari pembuka babnya (disalin seperti tercetak di Shamela, bukan teks Tanzil byte-identik).</li>
```

**EN:**
```html
<li><b>Extension to the full chain (extracted 2026-12-01):</b> the 103 new links below complete the pilot into <b>113 links</b> (1→2 through 113→114) — <b>112 VALIDATED (attribution)</b> + <b>1 DRAFT</b> (84→85); the primary Shamela text, Sha'bani ed., pp. 178–386, read directly; verse numbers checked against Tanzil v1.1. Each link gives: the link's gist, the Sha'bani page, its attribution status, and a short Arabic quotation from its chapter opening (copied as printed in Shamela, not byte-identical Tanzil text).</li>
```

**AR:**
```html
<li><b>تمديد السلسلة كاملة (استُخرجت 2026-12-01):</b> الروابط الـ103 الجديدة أدناه تُكمل التجربة إلى <b>113 رابطة</b> (1←2 إلى 113←114) — <b>112 موثّقة (نسبةً)</b> + <b>1 مسودة</b> (84←85)؛ والنص الأولي للشاملة بتحقيق شعباني، ص 178–386، مقروء مباشرة؛ وأرقام الآيات قوبلت بـTanzil v1.1. وكل رابطة تعرض: جوهر الربط، وصفحة طبعة شعباني، وحالة نسبتها، وشاهدًا عربيًا قصيرًا من مطلع بابها (منسوخًا كما هو مطبوع في الشاملة، لا نص Tanzil حرفيًا).</li>
```

#### Indeks 14 — Judul Blok A

**ID (statis + kamus id):**
```html
<li><b>Blok A — QS 11–25 (14 kaitan: 11→12 s.d. 24→25)</b></li>
```

**EN:**
```html
<li><b>Block A — QS 11–25 (14 links: 11→12 to 24→25)</b></li>
```

**AR:**
```html
<li><b>الكتلة A — السور 11–25 (14 رابطة: 11←12 إلى 24←25)</b></li>
```

#### Indeks 29 — Judul Blok B

**ID (statis + kamus id):**
```html
<li><b>Blok B — QS 26–40 (15 kaitan: 25→26 s.d. 39→40)</b></li>
```

**EN:**
```html
<li><b>Block B — QS 26–40 (15 links: 25→26 to 39→40)</b></li>
```

**AR:**
```html
<li><b>الكتلة B — السور 26–40 (15 رابطة: 25←26 إلى 39←40)</b></li>
```

#### Indeks 45 — Judul Blok C

**ID (statis + kamus id):**
```html
<li><b>Blok C — QS 41–54 (14 kaitan: 40→41 s.d. 53→54)</b></li>
```

**EN:**
```html
<li><b>Block C — QS 41–54 (14 links: 40→41 to 53→54)</b></li>
```

**AR:**
```html
<li><b>الكتلة C — السور 41–54 (14 رابطة: 40←41 إلى 53←54)</b></li>
```

#### Indeks 60 — Judul Blok D

**ID (statis + kamus id):**
```html
<li><b>Blok D — QS 55–77 (23 kaitan: 54→55 s.d. 76→77)</b></li>
```

**EN:**
```html
<li><b>Block D — QS 55–77 (23 links: 54→55 to 76→77)</b></li>
```

**AR:**
```html
<li><b>الكتلة D — السور 55–77 (23 رابطة: 54←55 إلى 76←77)</b></li>
```

#### Indeks 84 — Judul Blok E

**ID (statis + kamus id):**
```html
<li><b>Blok E — QS 78–114 (37 kaitan: 77→78 s.d. 113→114)</b></li>
```

**EN:**
```html
<li><b>Block E — QS 78–114 (37 links: 77→78 to 113→114)</b></li>
```

**AR:**
```html
<li><b>الكتلة E — السور 78–114 (37 رابطة: 77←78 إلى 113←114)</b></li>
```

#### Indeks 122 — Temuan blok (a)–(d)

**ID (statis + kamus id):**
```html
<li><b>Temuan blok (dari ekstraksi penuh):</b> (a) <b>Pernyataan programatik di bab Mujadalah (hlm. 330):</b> sesudah blok kisah umat dan ancaman tuntas, pengarang menyatakan surah-surah sesudah ini sebagian besar berisi hukum-hukum kaum mukmin — «السور الواردة بعد إلى آخر الكتاب استمر معظمها على هذا الغرض» — membingkai seluruh rentang rantai 58→77. (b) <b>Bab al-Qamar sebagai simpul retrospektif blok QS 38–54 (hlm. 318–325):</b> bab terpanjang kitab (±224 baris, 8 hlm.) — survei celaan atas musyrik QS 38–53 satu per satu; perintah «فتول عنهم» berjenjang di QS 32 → 51 → 54; kisah umat-umat sebagai i'dhar (54:4–5, 54:43–45); dan sesudah Qamar, kisah umat tidak lagi diceritakan sepanjang itu sampai akhir Kitab. (c) <b>Busur sumpah 50→51→52→53 (Qaf → Dhariyat → Thur → Najm):</b> janji ukhrawi (Qaf) → sumpah atas kebenarannya (Dhariyat, 51:5–6) → sumpah atas kepastian ancamannya (Thur, 52:1–7) → sumpah penyucian Nabi (Najm, 53:1–2) — empat bab berurutan yang masing-masing dibuka dengan sumpah/penegasan atas bab sebelumnya. (d) <b>Rangkuman penutup mushaf menurut pengarang (TERVALIDASI):</b> dua golongan (yang diberi petunjuk vs yang menyimpang) dirinci dari Fatihah sampai al-Kawthar, dicatat akhir oleh al-Kafirun (khatimah rincian Kitab); agama sempurna dan ajal Nabi ditandai oleh an-Nasr; urusan Kitab berakhir di al-Masad («وها هنا انتهى أمر الكتاب بجملته»); lalu kembali ke asal (tauhid, al-Ikhlas) dan ditutup dengan dua Mu'awwidhatayn — yang umum (al-Falaq) lalu yang khusus (an-Nas). <b>Yang sengaja TIDAK dimasukkan:</b> klaim pola «akhir ↔ awal» <i>di dalam satu surah</i> tetap <b>tidak terverifikasi</b> dari primer — di QS 1–114 tidak ditemukan contoh eksplisitnya sebagai pola tetap; pola yang terbukti adalah kaitan <b>akhir surah → pembuka surah berikut</b> antar-surah (rantai maju).</li>
```

**EN:**
```html
<li><b>Block findings (from the full extraction):</b> (a) <b>The programmatic statement in the al-Mujadalah chapter (p. 330):</b> after the block of the nations' stories and threats is complete, the author states that most of the surahs from here to the end of the Book concern the rulings of the believers — «السور الواردة بعد إلى آخر الكتاب استمر معظمها على هذا الغرض» — framing the whole 58→77 stretch of the chain. (b) <b>The al-Qamar chapter as the retrospective node of the QS 38–54 block (pp. 318–325):</b> the book's longest chapter (c. 224 lines, 8 pp.) — a survey of the rebukes of the idolaters in QS 38–53 one by one; the command «فتول عنهم» escalating across QS 32 → 51 → 54; the nations' stories as i'dhar (54:4–5, 54:43–45); and after al-Qamar the nations' stories are never again told at such length to the end of the Book. (c) <b>The oath arc 50→51→52→53 (Qaf → Dhariyat → Tur → Najm):</b> the promises of the Hereafter (Qaf) → an oath by their truth (Dhariyat, 51:5–6) → an oath by the certainty of the threat (Tur, 52:1–7) → an oath clearing the Prophet (Najm, 53:1–2) — four consecutive chapters each opening with an oath or affirmation over the previous one. (d) <b>The author's own closing summary of the mushaf (VALIDATED):</b> the two groups (the guided vs the astray) are detailed from al-Fatihah to al-Kawthar and finally recorded by al-Kafirun (the seal of the Book's exposition); the completed religion and the sign of the Prophet's end are marked by an-Nasr; the affair of the Book ends at al-Masad («وها هنا انتهى أمر الكتاب بجملته»); then the matter returns to its origin (tawhid, al-Ikhlas) and closes with the two Mu'awwidhatayn — the general (al-Falaq) then the specific (an-Nas). <b>Deliberately NOT included:</b> the claimed «end ↔ beginning» pattern <i>within a single surah</i> remains <b>unverified</b> from the primary text — in QS 1–114 no explicit instance of it as a fixed pattern was found; the proven pattern is the inter-surah link <b>end of a surah → opening of the next</b> (a forward chain).</li>
```

**AR:**
```html
<li><b>نتائج الكتل (من الاستخراج الكامل):</b> (أ) <b>البيان البرنامجي في باب المجادلة (ص 330):</b> بعد اكتمال كتلة قصص الأمم والتهديد، يقرر المؤلف أن أغلب السور الواردة بعد إلى آخر الكتاب على غرض أحكام المؤمنين — «السور الواردة بعد إلى آخر الكتاب استمر معظمها على هذا الغرض» — مؤطرًا مدى السلسلة 58←77 كله. (ب) <b>باب القمر عقدة استرجاعية لكتلة السور 38–54 (ص 318–325):</b> أطول أبواب الكتاب (نحو 224 سطرًا، 8 صفحات) — استعراض لتوبيخات المشركين في السور 38–53 واحدة واحدة؛ والأمر «فتول عنهم» متدرجًا في 32 ← 51 ← 54؛ وقصص الأمم إعذارًا (54:4–5، 54:43–45)؛ وبعد القمر لا تُروى قصص الأمم بهذا الطول إلى آخر الكتاب. (ج) <b>قوس الأقسام 50←51←52←53 (ق ← الذاريات ← الطور ← النجم):</b> وعود الآخرة (ق) ← قسم بصدقها (الذاريات، 51:5–6) ← قسم بوقوع التهديد حتمًا (الطور، 52:1–7) ← قسم بتبرئة النبي (النجم، 53:1–2) — أربعة أبواب متتابعة يُفتتح كل منها بقسم أو تقرير على سابقه. (د) <b>خلاصة المؤلف نفسه لختم المصحف (موثّقة):</b> الفرقتان (المهتدون والضالون) مفصّلتان من الفاتحة إلى الكوثر، ومسجلتان أخيرًا في الكافرون (خاتمة تفصيل الكتاب)؛ واكتمال الدين وعلامة أجل النبي في النصر؛ وأمر الكتاب ينتهي في المسد («وها هنا انتهى أمر الكتاب بجملته»)؛ ثم يرجع الأمر إلى أصله (التوحيد، الإخلاص) ويُختم بالمعوذتين — العامة (الفلق) ثم الخاصة (الناس). <b>وما لم يُدخل عمدًا:</b> دعوى نمط «الآخر ↔ الأول» <i>داخل سورة واحدة</i> تبقى <b>غير موثّقة</b> من المصدر الأولي — لم يوجد في السور 1–114 مثال صريح لها نمطًا ثابتًا؛ والنمط الثابت هو ربط <b>آخر سورة ← مطلع التالية</b> بين السور (سلسلة متقدمة).</li>
```

#### Indeks 123 — Daftar bab lengkap kitab

**ID (statis + kamus id):**
```html
<li><b>Daftar bab lengkap kitab:</b> 116 entri (Muqaddimah + Bab al-Ta'rif + 114 bab surah) — seluruh isi bab QS 1–114 kini sudah dibaca langsung dan diekstrak (hlm. 178–386); rantai lengkap 113 kaitan (1→2 s.d. 113→114) tampil di atas: 112 TERVALIDASI (atribusi) + 1 DRAF (84→85). Dossier rujukan: gharnathi-audit-qs1-10.md (pilot) · gharnathi-ekstraksi-qs12-25.md · gharnathi-ekstraksi-qs26-40.md · gharnathi-ekstraksi-qs41-54.md · gharnathi-ekstraksi-qs55-77.md · gharnathi-ekstraksi-qs78-114.md · sintesis gharnathi-ekstraksi-qs11-114.md.</li>
```

**EN:**
```html
<li><b>The book's full chapter list:</b> 116 entries (Muqaddimah + Bab al-Ta'rif + 114 surah chapters) — the contents of all the QS 1–114 chapters have now been read directly and extracted (pp. 178–386); the complete chain of 113 links (1→2 through 113→114) is shown above: 112 VALIDATED (attribution) + 1 DRAFT (84→85). Reference dossiers: gharnathi-audit-qs1-10.md (pilot) · gharnathi-ekstraksi-qs12-25.md · gharnathi-ekstraksi-qs26-40.md · gharnathi-ekstraksi-qs41-54.md · gharnathi-ekstraksi-qs55-77.md · gharnathi-ekstraksi-qs78-114.md · synthesis gharnathi-ekstraksi-qs11-114.md.</li>
```

**AR:**
```html
<li><b>قائمة أبواب الكتاب كاملة:</b> 116 مدخلًا (المقدمة + باب التعريف + 114 باب سورة) — مضمون جميع أبواب السور 1–114 قُرئ الآن مباشرة واستُخرج (ص 178–386)؛ والسلسلة الكاملة 113 رابطة (1←2 إلى 113←114) معروضة أعلاه: 112 موثّقة (نسبةً) + 1 مسودة (84←85). وملفات المرجع: gharnathi-audit-qs1-10.md (التجربة) · gharnathi-ekstraksi-qs12-25.md · gharnathi-ekstraksi-qs26-40.md · gharnathi-ekstraksi-qs41-54.md · gharnathi-ekstraksi-qs55-77.md · gharnathi-ekstraksi-qs78-114.md · والتركيب gharnathi-ekstraksi-qs11-114.md.</li>
```

#### Indeks 124 — Catatan anomali nomor ayat (38 selisih)

**ID (statis + kamus id):**
```html
<li><b>Catatan keandalan teks — anomali nomor ayat:</b> <b>38 selisih nomor ayat terverifikasi terhadap Tanzil v1.1</b> (pilot 10 + baru 28). Lafaz ayat yang dikutip cocok dengan Tanzil; yang salah hanya nomornya (kecuali dua kasus penggabungan). Polanya kebanyakan kekeliruan digit (puluhan/ekor angka), konsisten dengan dugaan OCR/cetakan — tetapi <b>asalnya (cetakan Sha'bani vs OCR Shamela vs naskah) belum terjawab</b>, perlu cek cetakan langsung. Enam contoh representatif: (1) «إن مثل عيسى…» tercetak آل عمران: 39, benar 3:59 (bab Ali 'Imran, hlm. 194); (2) «إن الصلاة تنهى…» tercetak العنكبوت 43, benar 29:45 (bab Baqarah, hlm. 189); (3) «وعد الله الذين آمنوا منكم…» tercetak النور: 35, benar 24:55 (bab Furqan, hlm. 259); (4) «كنتم خير أمة…» tercetak آل عمران: 115, benar 3:110 (bab Hujurat, hlm. 310); (5) «هذا نزلهم يوم الدين» tercetak الواقعة: 36, benar 56:56 (bab Waqi'ah, hlm. 327); (6) «ولو شاء الله لجمعهم على الهدى» tercetak الأنعام: 33, benar 6:35 (bab an-Nasr, hlm. 381). Dua kasus bukan sekadar digit salah: penggabungan «ووهبنا له إسحاق ويعقوب» + «وكذلك نجزي المحسنين» seolah satu ayat (padahal 21:72 + 12:22, dua ayat dari dua surah), dan kutipan gabungan 35:2–3 yang hanya diberi nomor 2. Kasus «كونوا مع الصادقين» (9:119) di akhir bab Ma'idah bukan kesalahan nomor: pengarang memakainya sebagai penutup tematik, bukan sebagai kutipan dari surah itu. Daftar lengkap 38 selisih ada di dossier per rentang (§5 masing-masing). Dalam lapisan ini nomor ayat mengikuti Tanzil bila sudah dicek; kutipan Arab disalin seperti tercetak di Shamela (termasuk singkatannya), bukan teks Tanzil byte-identik.</li>
```

**EN:**
```html
<li><b>Text-reliability note — verse-number anomalies:</b> <b>38 verse-number discrepancies verified against Tanzil v1.1</b> (pilot 10 + 28 new). The quoted verse wording matches Tanzil; only the number is wrong (except two merging cases). The pattern is mostly digit errors (tens/final digits), consistent with a print/OCR suspicion — but <b>their origin (Sha'bani's print vs Shamela's OCR vs the manuscript) is still unanswered</b> and needs a direct check of the print edition. Six representative examples: (1) «إن مثل عيسى…» printed as Ali 'Imran 39, correctly 3:59 (Ali 'Imran chapter, p. 194); (2) «إن الصلاة تنهى…» printed as al-'Ankabut 43, correctly 29:45 (al-Baqarah chapter, p. 189); (3) «وعد الله الذين آمنوا منكم…» printed as an-Nur 35, correctly 24:55 (al-Furqan chapter, p. 259); (4) «كنتم خير أمة…» printed as Ali 'Imran 115, correctly 3:110 (al-Hujurat chapter, p. 310); (5) «هذا نزلهم يوم الدين» printed as al-Waqi'ah 36, correctly 56:56 (al-Waqi'ah chapter, p. 327); (6) «ولو شاء الله لجمعهم على الهدى» printed as al-An'am 33, correctly 6:35 (an-Nasr chapter, p. 381). Two cases are not mere digit errors: the merging of «ووهبنا له إسحاق ويعقوب» + «وكذلك نجزي المحسنين» as if one verse (in fact 21:72 + 12:22, two verses from two surahs), and a combined quotation of 35:2–3 numbered only 2. The case of «كونوا مع الصادقين» (9:119) at the end of the al-Ma'idah chapter is not a numbering error: the author uses it as a thematic close, not as a quotation from that surah. The full list of 38 is in the per-range dossiers (§5 of each). In this layer, verse numbers follow Tanzil where checked; the Arabic quotations are copied as printed in Shamela (including its abbreviations), not as byte-identical Tanzil text.</li>
```

**AR:**
```html
<li><b>ملاحظة موثوقية النص — شذوذ أرقام الآيات:</b> <b>38 فرقًا في أرقام الآيات موثّقة مقابل Tanzil v1.1</b> (10 تجريبية + 28 جديدة). ولفظ الآيات المقتبسة يطابق Tanzil؛ والخطأ في الرقم فقط (باستثناء حالتي دمج). وأغلب النمط أخطاء أرقام (عشرات/آحاد)، منسجم مع ظن خطأ طباعي أو OCR — لكن <b>أصله (طبعة شعباني أم OCR الشاملة أم النسخة) لم يُحسم بعد</b>، ويحتاج إلى مراجعة الطبعة مباشرة. ستة أمثلة ممثلة: (1) «إن مثل عيسى…» مطبوعة آل عمران: 39، والصحيح 3:59 (باب آل عمران، ص 194)؛ (2) «إن الصلاة تنهى…» مطبوعة العنكبوت 43، والصحيح 29:45 (باب البقرة، ص 189)؛ (3) «وعد الله الذين آمنوا منكم…» مطبوعة النور: 35، والصحيح 24:55 (باب الفرقان، ص 259)؛ (4) «كنتم خير أمة…» مطبوعة آل عمران: 115، والصحيح 3:110 (باب الحجرات، ص 310)؛ (5) «هذا نزلهم يوم الدين» مطبوعة الواقعة: 36، والصحيح 56:56 (باب الواقعة، ص 327)؛ (6) «ولو شاء الله لجمعهم على الهدى» مطبوعة الأنعام: 33، والصحيح 6:35 (باب النصر، ص 381). وحالتان ليستا مجرد خطأ رقمي: دمج «ووهبنا له إسحاق ويعقوب» + «وكذلك نجزي المحسنين» كأنهما آية واحدة (وهما 21:72 + 12:22، آيتان من سورتين)، واقتباس مدمج من 35:2–3 رُقّم 2 فقط. وحالة «كونوا مع الصادقين» (9:119) في آخر باب المائدة ليست خطأ ترقيم: يستعملها المؤلف ختامًا موضوعيًا لا اقتباسًا من تلك السورة. والقائمة الكاملة للفروق الـ38 في ملفات كل مدى (§5 من كل منها). وفي هذه الطبقة تتبع أرقام الآيات Tanzil حيثما فُحصت؛ والشواهد العربية منسوخة كما هي مطبوعة في الشاملة (بما فيها اختصاراتها)، لا نص Tanzil حرفيًا.</li>
```

#### Indeks 125 — Kesenjangan yang tersisa (8 butir)

**ID (statis + kamus id):**
```html
<li><b>Kesenjangan yang tersisa — ditampilkan jujur:</b> (1) <b>84→85 DRAF</b> — bab al-Buruj satu paragraf pendek tanpa alasan kaitan eksplisit dengan al-Inshiqaq; hanya menyebut pola serupa di al-Mujadalah dan an-Naba'. Tidak dikarang; satu-satunya celah dalam 113 kaitan. (2) <b>112→113 hanya rujukan silang</b> — bab al-Falaq dua baris, tanpa alasan baru; substansi dari bab al-Ikhlas (penutup isti'azah). (3) <b>99→100 implisit</b> — kaitan dibawa kutipan ayat tanpa rumus «لما» pembuka. (4) <b>Ambiguitas «السور الثلاث المتقدمة» di bab Jathiyah (hlm. 302):</b> QS 41–43 atau QS 42–44 — belum diputuskan (konteks condong ke QS 41–43). (5) <b>Hadis-hadis di dalam bab belum ditakhrij</b> (terutama bab Isra' hlm. 243–246; bab Fath hlm. 308–310; hadis bacaan Jumat di bab Munafiqun) — disalin seperti tercetak; keabsahannya tidak diaudit. (6) <b>Paginasi edisi Ibn al-Jawzi belum dipetakan</b> ke edisi Sha'bani. (7) <b>Tradisi naskah</b> (satu naskah berhenti di al-Qamar/an-Najm; penyalinan penuh oleh al-Biqa'i) dan <b>tahun lahir 627 H</b> — masih DRAF/sekunder. (8) <b>Asal selisih nomor ayat</b> — cetakan Sha'bani vs OCR Shamela vs naskah — belum terjawab; perlu cek cetakan langsung.</li>
```

**EN:**
```html
<li><b>Remaining gaps — shown honestly:</b> (1) <b>84→85 DRAFT</b> — the al-Buruj chapter is one short paragraph with no explicit link-reason to al-Inshiqaq; it only notes a similar pattern in al-Mujadalah and al-Naba'. Not invented; the only gap in the 113 links. (2) <b>112→113 is only a cross-reference</b> — the al-Falaq chapter is two lines with no new reason; the substance comes from the al-Ikhlas chapter (the closing refuge). (3) <b>99→100 is implicit</b> — the link is carried by the quoted verses, without the opening «لما» formula. (4) <b>The ambiguity of «السور الثلاث المتقدمة» in the al-Jathiyah chapter (p. 302):</b> QS 41–43 or QS 42–44 — undecided (the context leans to QS 41–43). (5) <b>The hadiths inside the chapters have not yet been given takhrij</b> (notably the al-Isra' chapter, pp. 243–246; the al-Fath chapter, pp. 308–310; and the Friday-recitation hadith in the al-Munafiqun chapter) — copied as printed; their authenticity is not audited. (6) <b>The pagination of the Ibn al-Jawzi edition has not been mapped</b> to Sha'bani's edition. (7) <b>The manuscript tradition</b> (one manuscript stops at al-Qamar/an-Najm; the full copying by al-Biqa'i) and <b>the birth year 627 AH</b> remain DRAFT/secondary. (8) <b>The origin of the verse-number discrepancies</b> — Sha'bani's print vs Shamela's OCR vs the manuscript — is unanswered; a direct check of the print edition is needed.</li>
```

**AR:**
```html
<li><b>الفجوات الباقية — معروضة بصدق:</b> (1) <b>84←85 مسودة</b> — باب البروج فقرة قصيرة واحدة بلا سبب اتصال صريح بالانشقاق؛ يذكر فقط ضربًا مشابهًا في المجادلة والنبأ. لم يُختلق؛ وهي الفجوة الوحيدة في الروابط الـ113. (2) <b>112←113 إحالة فقط</b> — باب الفلق سطران بلا سبب جديد؛ والجوهر من باب الإخلاص (الاستعاذة الختامية). (3) <b>99←100 ضمنية</b> — الرابطة تحملها الآيات المقتبسة بلا صيغة «لما» الافتتاحية. (4) <b>غموض «السور الثلاث المتقدمة» في باب الجاثية (ص 302):</b> السور 41–43 أم 42–44 — لم يُحسم (والسياق يميل إلى 41–43). (5) <b>أحاديث الأبواب لم تُخرَّج بعد</b> (لا سيما باب الإسراء ص 243–246؛ وباب الفتح ص 308–310؛ وحديث قراءة الجمعة في باب المنافقون) — منسوخة كما هي مطبوعة؛ ولم تُدقق صحتها. (6) <b>ترقيم طبعة ابن الجوزي لم يُقابل بعد</b> بطبعة شعباني. (7) <b>تقليد النسخ</b> (نسخة تتوقف عند القمر/النجم؛ والنسخ الكامل للبقاعي) و<b>سنة المولد 627 هـ</b> — ما زالا مسودة/ثانويين. (8) <b>أصل فروق أرقام الآيات</b> — طبعة شعباني أم OCR الشاملة أم النسخة — لم يُجَب عنه؛ ويحتاج إلى مراجعة الطبعة مباشرة.</li>
```

#### Indeks 126 — Yang tetap DRAF

**ID (statis + kamus id):**
```html
<li><b>Yang tetap DRAF:</b> status lapisan ini sendiri (DRAF sebagai lapisan); kaitan 84→85; hadis-hadis dalam bab yang belum ditakhrij; tahun lahir pengarang 627 H (hanya sumber sekunder — tidak ditampilkan sebagai fakta terverifikasi); paginasi edisi Ibn al-Jawzi yang belum dipetakan ke edisi Sha'bani; dan asal selisih nomor ayat yang belum terjawab.</li>
```

**EN:**
```html
<li><b>What remains DRAFT:</b> this layer's own status (DRAFT as a layer); the 84→85 link; the hadiths inside the chapters, not yet given takhrij; the author's birth year 627 AH (secondary sources only — not shown as a verified fact); the pagination of the Ibn al-Jawzi edition, not yet mapped to Sha'bani's edition; and the unanswered origin of the verse-number discrepancies.</li>
```

**AR:**
```html
<li><b>ما يبقى مسودة:</b> حالة هذه الطبقة نفسها (مسودة بوصفها طبقة)؛ ورابطة 84←85؛ وأحاديث الأبواب غير المخرَّجة بعد؛ وسنة مولد المؤلف 627 هـ (من مصادر ثانوية فقط — لا تُعرض حقيقةً موثّقة)؛ وترقيم طبعة ابن الجوزي غير المقابَل بعد بطبعة شعباني؛ وأصل فروق أرقام الآيات غير المجاب عنه.</li>
```


### 3.3 Spesifikasi perbaikan idx 13 (kelas a)

Tempel penanda akhir di **4 situs**: daftar statis HTML (ID) + kamus I18N `id` + `en` + `ar`.
Teks lama → teks baru (seluruh butir; yang berubah hanya akhiran):

**ID — LAMA:**
```html
<li><b>Perpanjangan rantai penuh (ekstraksi 2026-12-01):</b> 103 kaitan baru berikut melengkapi pilot menjadi <b>113 kaitan</b> (1→2 s.d. 113→114) — <b>112 TERVALIDASI (atribusi)</b> + <b>1 DRAF</b> (84→85); primer Shamela ed. Sha'bani hlm. 178–386 dibaca langsung; nomor ayat dicek ke Tanzil v1.1. Tiap kaitan: inti kaitan, halaman edisi Sha'bani, status atribusi, dan kutipan Arab singkat dari pembuka babnya (disalin seperti tercetak di Shamela, bukan teks Tanzil byte-identik).</li>
```
**ID — BARU:**
```html
<li><b>Perpanjangan rantai penuh (ekstraksi 2026-12-01):</b> 103 kaitan baru berikut melengkapi pilot menjadi <b>113 kaitan</b> (1→2 s.d. 113→114) — <b>112 TERVALIDASI (atribusi)</b> + <b>1 DRAF</b> (84→85); primer Shamela ed. Sha'bani hlm. 178–386 dibaca langsung; nomor ayat dicek ke Tanzil v1.1. Tiap kaitan: inti kaitan, halaman edisi Sha'bani, status atribusi, dan kutipan Arab singkat dari pembuka babnya (disalin seperti tercetak di Shamela, bukan teks Tanzil byte-identik). (ringkasan lab — DRAF)</li>
```

**EN — LAMA:**
```html
<li><b>Extension to the full chain (extracted 2026-12-01):</b> the 103 new links below complete the pilot into <b>113 links</b> (1→2 through 113→114) — <b>112 VALIDATED (attribution)</b> + <b>1 DRAFT</b> (84→85); the primary Shamela text, Sha'bani ed., pp. 178–386, read directly; verse numbers checked against Tanzil v1.1. Each link gives: the link's gist, the Sha'bani page, its attribution status, and a short Arabic quotation from its chapter opening (copied as printed in Shamela, not byte-identical Tanzil text).</li>
```
**EN — BARU:**
```html
<li><b>Extension to the full chain (extracted 2026-12-01):</b> the 103 new links below complete the pilot into <b>113 links</b> (1→2 through 113→114) — <b>112 VALIDATED (attribution)</b> + <b>1 DRAFT</b> (84→85); the primary Shamela text, Sha'bani ed., pp. 178–386, read directly; verse numbers checked against Tanzil v1.1. Each link gives: the link's gist, the Sha'bani page, its attribution status, and a short Arabic quotation from its chapter opening (copied as printed in Shamela, not byte-identical Tanzil text). (lab summary — DRAFT)</li>
```

**AR — LAMA:**
```html
<li><b>تمديد السلسلة كاملة (استُخرجت 2026-12-01):</b> الروابط الـ103 الجديدة أدناه تُكمل التجربة إلى <b>113 رابطة</b> (1←2 إلى 113←114) — <b>112 موثّقة (نسبةً)</b> + <b>1 مسودة</b> (84←85)؛ والنص الأولي للشاملة بتحقيق شعباني، ص 178–386، مقروء مباشرة؛ وأرقام الآيات قوبلت بـTanzil v1.1. وكل رابطة تعرض: جوهر الربط، وصفحة طبعة شعباني، وحالة نسبتها، وشاهدًا عربيًا قصيرًا من مطلع بابها (منسوخًا كما هو مطبوع في الشاملة، لا نص Tanzil حرفيًا).</li>
```
**AR — BARU:**
```html
<li><b>تمديد السلسلة كاملة (استُخرجت 2026-12-01):</b> الروابط الـ103 الجديدة أدناه تُكمل التجربة إلى <b>113 رابطة</b> (1←2 إلى 113←114) — <b>112 موثّقة (نسبةً)</b> + <b>1 مسودة</b> (84←85)؛ والنص الأولي للشاملة بتحقيق شعباني، ص 178–386، مقروء مباشرة؛ وأرقام الآيات قوبلت بـTanzil v1.1. وكل رابطة تعرض: جوهر الربط، وصفحة طبعة شعباني، وحالة نسبتها، وشاهدًا عربيًا قصيرًا من مطلع بابها (منسوخًا كما هو مطبوع في الشاملة، لا نص Tanzil حرفيًا). (خلاصة المختبر — مسودة)</li>
```


### 3.4 Spesifikasi perbaikan idx 122 butir (d) (kelas a)

Butir (d) adalah sub-butir terakhir idx 122, sehingga penanda ditempel di akhir seluruh
butir (posisi yang sama dengan akhir (d)). **4 situs**: daftar statis HTML (ID) + kamus
I18N `id` + `en` + `ar`. Teks lama → teks baru (seluruh butir; yang berubah hanya
akhiran — penanda ini menandai (d) "Rangkuman penutup mushaf" sebagai ringkasan lab;
(a)–(c) tidak berubah statusnya):

**ID — LAMA:**
```html
<li><b>Temuan blok (dari ekstraksi penuh):</b> (a) <b>Pernyataan programatik di bab Mujadalah (hlm. 330):</b> sesudah blok kisah umat dan ancaman tuntas, pengarang menyatakan surah-surah sesudah ini sebagian besar berisi hukum-hukum kaum mukmin — «السور الواردة بعد إلى آخر الكتاب استمر معظمها على هذا الغرض» — membingkai seluruh rentang rantai 58→77. (b) <b>Bab al-Qamar sebagai simpul retrospektif blok QS 38–54 (hlm. 318–325):</b> bab terpanjang kitab (±224 baris, 8 hlm.) — survei celaan atas musyrik QS 38–53 satu per satu; perintah «فتول عنهم» berjenjang di QS 32 → 51 → 54; kisah umat-umat sebagai i'dhar (54:4–5, 54:43–45); dan sesudah Qamar, kisah umat tidak lagi diceritakan sepanjang itu sampai akhir Kitab. (c) <b>Busur sumpah 50→51→52→53 (Qaf → Dhariyat → Thur → Najm):</b> janji ukhrawi (Qaf) → sumpah atas kebenarannya (Dhariyat, 51:5–6) → sumpah atas kepastian ancamannya (Thur, 52:1–7) → sumpah penyucian Nabi (Najm, 53:1–2) — empat bab berurutan yang masing-masing dibuka dengan sumpah/penegasan atas bab sebelumnya. (d) <b>Rangkuman penutup mushaf menurut pengarang (TERVALIDASI):</b> dua golongan (yang diberi petunjuk vs yang menyimpang) dirinci dari Fatihah sampai al-Kawthar, dicatat akhir oleh al-Kafirun (khatimah rincian Kitab); agama sempurna dan ajal Nabi ditandai oleh an-Nasr; urusan Kitab berakhir di al-Masad («وها هنا انتهى أمر الكتاب بجملته»); lalu kembali ke asal (tauhid, al-Ikhlas) dan ditutup dengan dua Mu'awwidhatayn — yang umum (al-Falaq) lalu yang khusus (an-Nas). <b>Yang sengaja TIDAK dimasukkan:</b> klaim pola «akhir ↔ awal» <i>di dalam satu surah</i> tetap <b>tidak terverifikasi</b> dari primer — di QS 1–114 tidak ditemukan contoh eksplisitnya sebagai pola tetap; pola yang terbukti adalah kaitan <b>akhir surah → pembuka surah berikut</b> antar-surah (rantai maju).</li>
```
**ID — BARU:**
```html
<li><b>Temuan blok (dari ekstraksi penuh):</b> (a) <b>Pernyataan programatik di bab Mujadalah (hlm. 330):</b> sesudah blok kisah umat dan ancaman tuntas, pengarang menyatakan surah-surah sesudah ini sebagian besar berisi hukum-hukum kaum mukmin — «السور الواردة بعد إلى آخر الكتاب استمر معظمها على هذا الغرض» — membingkai seluruh rentang rantai 58→77. (b) <b>Bab al-Qamar sebagai simpul retrospektif blok QS 38–54 (hlm. 318–325):</b> bab terpanjang kitab (±224 baris, 8 hlm.) — survei celaan atas musyrik QS 38–53 satu per satu; perintah «فتول عنهم» berjenjang di QS 32 → 51 → 54; kisah umat-umat sebagai i'dhar (54:4–5, 54:43–45); dan sesudah Qamar, kisah umat tidak lagi diceritakan sepanjang itu sampai akhir Kitab. (c) <b>Busur sumpah 50→51→52→53 (Qaf → Dhariyat → Thur → Najm):</b> janji ukhrawi (Qaf) → sumpah atas kebenarannya (Dhariyat, 51:5–6) → sumpah atas kepastian ancamannya (Thur, 52:1–7) → sumpah penyucian Nabi (Najm, 53:1–2) — empat bab berurutan yang masing-masing dibuka dengan sumpah/penegasan atas bab sebelumnya. (d) <b>Rangkuman penutup mushaf menurut pengarang (TERVALIDASI):</b> dua golongan (yang diberi petunjuk vs yang menyimpang) dirinci dari Fatihah sampai al-Kawthar, dicatat akhir oleh al-Kafirun (khatimah rincian Kitab); agama sempurna dan ajal Nabi ditandai oleh an-Nasr; urusan Kitab berakhir di al-Masad («وها هنا انتهى أمر الكتاب بجملته»); lalu kembali ke asal (tauhid, al-Ikhlas) dan ditutup dengan dua Mu'awwidhatayn — yang umum (al-Falaq) lalu yang khusus (an-Nas). <b>Yang sengaja TIDAK dimasukkan:</b> klaim pola «akhir ↔ awal» <i>di dalam satu surah</i> tetap <b>tidak terverifikasi</b> dari primer — di QS 1–114 tidak ditemukan contoh eksplisitnya sebagai pola tetap; pola yang terbukti adalah kaitan <b>akhir surah → pembuka surah berikut</b> antar-surah (rantai maju). (ringkasan lab — DRAF)</li>
```

**EN — LAMA:**
```html
<li><b>Block findings (from the full extraction):</b> (a) <b>The programmatic statement in the al-Mujadalah chapter (p. 330):</b> after the block of the nations' stories and threats is complete, the author states that most of the surahs from here to the end of the Book concern the rulings of the believers — «السور الواردة بعد إلى آخر الكتاب استمر معظمها على هذا الغرض» — framing the whole 58→77 stretch of the chain. (b) <b>The al-Qamar chapter as the retrospective node of the QS 38–54 block (pp. 318–325):</b> the book's longest chapter (c. 224 lines, 8 pp.) — a survey of the rebukes of the idolaters in QS 38–53 one by one; the command «فتول عنهم» escalating across QS 32 → 51 → 54; the nations' stories as i'dhar (54:4–5, 54:43–45); and after al-Qamar the nations' stories are never again told at such length to the end of the Book. (c) <b>The oath arc 50→51→52→53 (Qaf → Dhariyat → Tur → Najm):</b> the promises of the Hereafter (Qaf) → an oath by their truth (Dhariyat, 51:5–6) → an oath by the certainty of the threat (Tur, 52:1–7) → an oath clearing the Prophet (Najm, 53:1–2) — four consecutive chapters each opening with an oath or affirmation over the previous one. (d) <b>The author's own closing summary of the mushaf (VALIDATED):</b> the two groups (the guided vs the astray) are detailed from al-Fatihah to al-Kawthar and finally recorded by al-Kafirun (the seal of the Book's exposition); the completed religion and the sign of the Prophet's end are marked by an-Nasr; the affair of the Book ends at al-Masad («وها هنا انتهى أمر الكتاب بجملته»); then the matter returns to its origin (tawhid, al-Ikhlas) and closes with the two Mu'awwidhatayn — the general (al-Falaq) then the specific (an-Nas). <b>Deliberately NOT included:</b> the claimed «end ↔ beginning» pattern <i>within a single surah</i> remains <b>unverified</b> from the primary text — in QS 1–114 no explicit instance of it as a fixed pattern was found; the proven pattern is the inter-surah link <b>end of a surah → opening of the next</b> (a forward chain).</li>
```
**EN — BARU:**
```html
<li><b>Block findings (from the full extraction):</b> (a) <b>The programmatic statement in the al-Mujadalah chapter (p. 330):</b> after the block of the nations' stories and threats is complete, the author states that most of the surahs from here to the end of the Book concern the rulings of the believers — «السور الواردة بعد إلى آخر الكتاب استمر معظمها على هذا الغرض» — framing the whole 58→77 stretch of the chain. (b) <b>The al-Qamar chapter as the retrospective node of the QS 38–54 block (pp. 318–325):</b> the book's longest chapter (c. 224 lines, 8 pp.) — a survey of the rebukes of the idolaters in QS 38–53 one by one; the command «فتول عنهم» escalating across QS 32 → 51 → 54; the nations' stories as i'dhar (54:4–5, 54:43–45); and after al-Qamar the nations' stories are never again told at such length to the end of the Book. (c) <b>The oath arc 50→51→52→53 (Qaf → Dhariyat → Tur → Najm):</b> the promises of the Hereafter (Qaf) → an oath by their truth (Dhariyat, 51:5–6) → an oath by the certainty of the threat (Tur, 52:1–7) → an oath clearing the Prophet (Najm, 53:1–2) — four consecutive chapters each opening with an oath or affirmation over the previous one. (d) <b>The author's own closing summary of the mushaf (VALIDATED):</b> the two groups (the guided vs the astray) are detailed from al-Fatihah to al-Kawthar and finally recorded by al-Kafirun (the seal of the Book's exposition); the completed religion and the sign of the Prophet's end are marked by an-Nasr; the affair of the Book ends at al-Masad («وها هنا انتهى أمر الكتاب بجملته»); then the matter returns to its origin (tawhid, al-Ikhlas) and closes with the two Mu'awwidhatayn — the general (al-Falaq) then the specific (an-Nas). <b>Deliberately NOT included:</b> the claimed «end ↔ beginning» pattern <i>within a single surah</i> remains <b>unverified</b> from the primary text — in QS 1–114 no explicit instance of it as a fixed pattern was found; the proven pattern is the inter-surah link <b>end of a surah → opening of the next</b> (a forward chain). (lab summary — DRAFT)</li>
```

**AR — LAMA:**
```html
<li><b>نتائج الكتل (من الاستخراج الكامل):</b> (أ) <b>البيان البرنامجي في باب المجادلة (ص 330):</b> بعد اكتمال كتلة قصص الأمم والتهديد، يقرر المؤلف أن أغلب السور الواردة بعد إلى آخر الكتاب على غرض أحكام المؤمنين — «السور الواردة بعد إلى آخر الكتاب استمر معظمها على هذا الغرض» — مؤطرًا مدى السلسلة 58←77 كله. (ب) <b>باب القمر عقدة استرجاعية لكتلة السور 38–54 (ص 318–325):</b> أطول أبواب الكتاب (نحو 224 سطرًا، 8 صفحات) — استعراض لتوبيخات المشركين في السور 38–53 واحدة واحدة؛ والأمر «فتول عنهم» متدرجًا في 32 ← 51 ← 54؛ وقصص الأمم إعذارًا (54:4–5، 54:43–45)؛ وبعد القمر لا تُروى قصص الأمم بهذا الطول إلى آخر الكتاب. (ج) <b>قوس الأقسام 50←51←52←53 (ق ← الذاريات ← الطور ← النجم):</b> وعود الآخرة (ق) ← قسم بصدقها (الذاريات، 51:5–6) ← قسم بوقوع التهديد حتمًا (الطور، 52:1–7) ← قسم بتبرئة النبي (النجم، 53:1–2) — أربعة أبواب متتابعة يُفتتح كل منها بقسم أو تقرير على سابقه. (د) <b>خلاصة المؤلف نفسه لختم المصحف (موثّقة):</b> الفرقتان (المهتدون والضالون) مفصّلتان من الفاتحة إلى الكوثر، ومسجلتان أخيرًا في الكافرون (خاتمة تفصيل الكتاب)؛ واكتمال الدين وعلامة أجل النبي في النصر؛ وأمر الكتاب ينتهي في المسد («وها هنا انتهى أمر الكتاب بجملته»)؛ ثم يرجع الأمر إلى أصله (التوحيد، الإخلاص) ويُختم بالمعوذتين — العامة (الفلق) ثم الخاصة (الناس). <b>وما لم يُدخل عمدًا:</b> دعوى نمط «الآخر ↔ الأول» <i>داخل سورة واحدة</i> تبقى <b>غير موثّقة</b> من المصدر الأولي — لم يوجد في السور 1–114 مثال صريح لها نمطًا ثابتًا؛ والنمط الثابت هو ربط <b>آخر سورة ← مطلع التالية</b> بين السور (سلسلة متقدمة).</li>
```
**AR — BARU:**
```html
<li><b>نتائج الكتل (من الاستخراج الكامل):</b> (أ) <b>البيان البرنامجي في باب المجادلة (ص 330):</b> بعد اكتمال كتلة قصص الأمم والتهديد، يقرر المؤلف أن أغلب السور الواردة بعد إلى آخر الكتاب على غرض أحكام المؤمنين — «السور الواردة بعد إلى آخر الكتاب استمر معظمها على هذا الغرض» — مؤطرًا مدى السلسلة 58←77 كله. (ب) <b>باب القمر عقدة استرجاعية لكتلة السور 38–54 (ص 318–325):</b> أطول أبواب الكتاب (نحو 224 سطرًا، 8 صفحات) — استعراض لتوبيخات المشركين في السور 38–53 واحدة واحدة؛ والأمر «فتول عنهم» متدرجًا في 32 ← 51 ← 54؛ وقصص الأمم إعذارًا (54:4–5، 54:43–45)؛ وبعد القمر لا تُروى قصص الأمم بهذا الطول إلى آخر الكتاب. (ج) <b>قوس الأقسام 50←51←52←53 (ق ← الذاريات ← الطور ← النجم):</b> وعود الآخرة (ق) ← قسم بصدقها (الذاريات، 51:5–6) ← قسم بوقوع التهديد حتمًا (الطور، 52:1–7) ← قسم بتبرئة النبي (النجم، 53:1–2) — أربعة أبواب متتابعة يُفتتح كل منها بقسم أو تقرير على سابقه. (د) <b>خلاصة المؤلف نفسه لختم المصحف (موثّقة):</b> الفرقتان (المهتدون والضالون) مفصّلتان من الفاتحة إلى الكوثر، ومسجلتان أخيرًا في الكافرون (خاتمة تفصيل الكتاب)؛ واكتمال الدين وعلامة أجل النبي في النصر؛ وأمر الكتاب ينتهي في المسد («وها هنا انتهى أمر الكتاب بجملته»)؛ ثم يرجع الأمر إلى أصله (التوحيد، الإخلاص) ويُختم بالمعوذتين — العامة (الفلق) ثم الخاصة (الناس). <b>وما لم يُدخل عمدًا:</b> دعوى نمط «الآخر ↔ الأول» <i>داخل سورة واحدة</i> تبقى <b>غير موثّقة</b> من المصدر الأولي — لم يوجد في السور 1–114 مثال صريح لها نمطًا ثابتًا؛ والنمط الثابت هو ربط <b>آخر سورة ← مطلع التالية</b> بين السور (سلسلة متقدمة). (خلاصة المختبر — مسودة)</li>
```


**Catatan penerapan §3.3–§3.4:** jangkar OLD harus dicocokkan utuh di live sebelum
mengganti (pola payload §5); bila di live ada selisih, JANGAN paksa — laporkan ke parent.
Aturan bentuk raw: di dalam string kamus JS, `"` tampil sebagai `\"`; di daftar statis
HTML tampil apa adanya.

---

## §4 Tanasuq — entri yang halamannya belum dipin persis

**Status: 81 dari 113 tautan masih interval (±1–2 hlm); 25 sudah dipin ★; 1 tanpa isi
(49→50); 6 hanya tingkat kelompok (Hawamim, tercakup dalam entri Ghafir).
Klasifikasi: (a) — pin murah via usul.ai (gratis), terverifikasi bisa.**

### 4.1 Hitungan

- **Dipin persis (★, 25):** 1→2 (52–59), 3→4 (70), 5→6 (80), 7→8 (90), 15→16 (100),
  23→24 (110), 30→31 (120), 47→48 (130), 48→49 (130), 50→51 (131), 51→52 (131),
  52→53 (132), 62→63 (140), 77→78 (150), 78→79 (151), 79→80 (151), 80→81 (151),
  81→82 (152), 82→83 (152–154), 83→84 (154), 84→85 (154), 85→86 (154), 94→95 (160),
  112→113 (170), 113→114 (170).
- **Tanpa isi (1):** 49→50 (Hujurat→Qaf) — tidak ada entri Qaf di edisi ini.
- **Tingkat kelompok (6):** 40→41 s.d. 45→46 — hanya dalam entri Ghafir (hlm. ~124–129).
- **Interval (81):** daftar lengkap di §4.2.

### 4.2 Daftar 81 entri berinterval (tautan → interval dossier)

| Tautan | Interval | Tautan | Interval | Tautan | Interval |
|---|---|---|---|---|---|
| 2→3 | ~60–67 | 39→40 | ~124–129 | 72→73 | ~148 |
| 4→5 | ~73–77 | 46→47 | ~129–130 | 73→74 | ~148 |
| 6→7 | ~85–88 | 53→54 | ~133 | 74→75 | ~149 |
| 8→9 | ~92–93 | 54→55 | ~133–134 | 75→76 | ~149–150 |
| 9→10 | ~94–96 | 55→56 | ~134–135 | 76→77 | ~150 |
| 10→11 | ~96–98 | 56→57 | ~135–136 | 86→87 | ~154–155 |
| 11→12 | ~98–99 | 57→58 | ~136–137 | 87→88 | ~155 |
| 12→13 | ~99–100 | 58→59 | ~137–138 | 88→89 | ~155–156 |
| 13→14 | ~98–100 | 59→60 | ~138 | 89→90 | ~156 |
| 14→15 | ~98–99 | 60→61 | ~138–139 | 90→91 | ~156–157 |
| 16→17 | ~101–102 | 61→62 | ~139–140 | 91→92 | ~156–157 |
| 17→18 | ~103–104 | 63→64 | ~141–142 | 92→93 | ~156–157 |
| 18→19 | ~105 | 64→65 | ~142 | 93→94 | ~158–159 |
| 19→20 | ~106–107 | 65→66 | ~142–143 | 95→96 | ~161 |
| 20→21 | ~108 | 66→67 | ~143–144 | 96→97 | ~161–162 |
| 21→22 | ~109 | 67→68 | ~144 | 97→98 | ~162 |
| 22→23 | ~109–110 | 68→69 | ~145 | 98→99 | ~162–163 |
| 24→25 | ~111–112 | 69→70 | ~145–146 | 99→100 | ~163 |
| 25→26 | ~112–113 | 70→71 | ~146–147 | 100→101 | ~163–164 |
| 26→27 | ~113–114 | 71→72 | ~147 | 101→102 | ~164–165 |
| 27→28 | ~114–115 | 102→103 | ~164–165 | 103→104 | ~164–165 |
| 28→29 | ~115–116 | 104→105 | ~165 | 105→106 | ~165–166 |
| 29→30 | ~116–117 | 106→107 | ~166 | 107→108 | ~166–167 |
| 31→32 | ~117–118 | 108→109 | ~167 | 109→110 | ~167 |
| 32→33 | ~118–119 | 110→111 | ~168 | 111→112 | ~168–169 |
| 33→34 | ~119 | | | | |
| 34→35 | ~119–120 | | | | |
| 35→36 | ~121–122 | | | | |
| 36→37 | ~122 | | | | |
| 37→38 | ~123 | | | | |
| 38→39 | ~123–124 | | | | |

(Interval di atas disalin dari dossier `ekstraksi-tanasuq-isi-tautan.md` §6; tiap entri
juga punya rujukan baris majles Lx–Ly yang sudah persis — lihat dossier.)

### 4.3 Rute pin gratis via usul.ai — TERVERIFIKASI BISA (bukan sekadar dugaan)

Diuji 2026-12-01 lewat pengambilan teks halaman (tanpa login, tanpa biaya):
`https://usul.ai/t/tanasuq-al-durar-fi-tanasub-al-suwar/<N>` dengan N = nomor halaman
cetak — teks Arab lengkap + catatan kaki muhaqqiq tampil dan terbaca. Halaman yang
dicek: **117, 118, 119, 120, 121, 122**. Hasil pin baru dari pengecekan ini:

| Tautan (entri surah N+1) | Halaman usul.ai terverifikasi | Interval dossier | Selisih |
|---|---|---|---|
| 27→28 (entri Qasas) | **117** | ~114–115 | **+2–3 (dossier terlalu rendah)** |
| 28→29 (entri 'Ankabut) | **118** | ~115–116 | **+2–3** |
| 29→30 (entri Rum) | **119** | ~116–117 | **+2–3** |
| 30→31 (entri Luqman) | **120** ★ | ★120 | 0 (jangkar benar) |
| 31→32 (entri Sajdah) | **121** | ~117–118 | **+3–4, dan MUSTAHIL** (interval dossier mendahului jangkar ★120 entri sebelumnya) |
| 32→33 (entri Ahzab) | **122** | ~118–119 | **+3–4** |
| 33→34 (entri Saba') | **122** | ~119 | **+3** |

### 4.4 Temuan baru: interval dossier di rentang 111–122 sistematis terlalu rendah

Enam halaman yang dicek menunjukkan interval dossier di sekitar hlm. 111–122
**bukan sekadar "belum dipin" — sebagian SALAH**: entri-entri di sana berjalan
±2 halaman per entri, bukan ±1 seperti asumsi interval. Khususnya:
- **31→32 s.d. 35→36 adalah prioritas pertama** (dossier §10 butir 5 sudah
  menandainya) — dan kini terbukti intervalnya mustahil (31→32 ~117–118 berada
  SEBELUM jangkar ★120).
- Klaim model Gemini tentang "pergeseran penomoran +2" (dossier §12, belum
  terverifikasi) **mendapat dukungan sebagian di rentang ini** (+2–3 pada
  27→28 s.d. 29→30; +3–4 pada 31→32 s.d. 33→34) — tetapi TIDAK seragam
  (30→31 tepat di 120; jangkar ★ lain tidak diuji ulang di sini). Jangan
  terapkan koreksi +2 membabi buta ke seluruh rantai; pin per entri via usul.ai.
- **Spesifikasi penerapan (kelas a):** untuk tiap dari 81 entri, buka
  `usul.ai/t/tanasuq-al-durar-fi-tanasub-al-suwar/<N>`, cari judul entri surah
  N+1, ganti `hlm. ~X–Y` dengan `hlm. ★N` (atau `★N–M` bila entri melewati
  satu halaman) di dossier; bila prototipe kelak menampilkan halaman per
  tautan, pakai nilai ★ yang sama. Perkiraan usaha: hitungan menit per entri
  (dossier §10). Tujuh pin di §4.3 sudah terverifikasi dan dapat langsung dipakai:
  27→28 = ★117; 28→29 = ★118; 29→30 = ★119; 31→32 = ★121; 32→33 = ★122;
  33→34 = ★122 (30→31 = ★120 sudah benar).

---

## §5 Islahi — tiga butir terbuka

### 5.1 Korespondensi istilah Urdu vs "pair / counterpart / supplement" — tetap DRAF

**Klasifikasi: (c).** Kata "pair"/"counterpart"/"supplement" adalah pilihan kata
penerjemah (Saleem; Kayani untuk Vol. 1) atas istilah Urdu Islahi. Yang naik ke
TERVALIDASI (§9A butir 34) adalah **atribusi edisi Inggris**; apakah istilah Urdu
aslinya identik baru TERVALIDASI bila naskah Urdu *Tadabbur-i Qur'an* (9 jilid)
dibaca dan dibandingkan. Naskah Urdu belum dibaca; rujukan volume:halaman Urdu per
pasangan ada pada daftar sekunder Mir (dossier §2.4 butir 6, `tokoh-farahi-islahi.md`
§B4). Tidak ada rute gratis yang teridentifikasi dalam tugas ini — perlu akses
edisi Urdu (cari gratis-legal dulu). **Bukan butir prototipe** (tidak ada teks
prototipe yang perlu diubah — label "atribusi edisi Inggris" sudah benar).

### 5.2 Pasangan 29–30 bersaksi satu sisi — tetap DRAF sebagai pasangan dua-sisi

**Klasifikasi: (c).** QS 29 (al-'Ankabut) ABSEN dari seluruh set 9 volume archive.org
yang dipakai (Vol. 5 berlabel "Sūrah Ṭāhā (20) – Surah al-Qaṣaṣ (29)" tetapi
isinya berakhir di QS 28; Vol. 6 langsung mulai QS 30). Pernyataan pasangan hanya
dari sisi QS 30 (Vol. 6, hlm. 1: "This sūrah is the counterpart of the previous
sūrah: al-'Ankabūt"). Bukti pendukung tidak langsung: prakata Kelompok IV (Vol. 5,
hlm. 2) menyebut "Eight sūrahs" tetapi hanya menamai tujuh (QS 29 hilang dari
daftar). Konfirmasi dua sisi menunggu QS 29 dari edisi Inggris lain atau Urdu.
**Bukan butir prototipe** (label pasangan 29–30 di prototipe sudah membawa catatan
"satu sisi" — tidak ada teks yang perlu diubah).

### 5.3 Penerjemah Vol. 2, 3, 6 belum terverifikasi dari halaman judul — tetap DRAF

**Klasifikasi: (c).** Hasil pemeriksaan ulang 2026-12-01 atas PDF di
`hidden_files/islahi-pdfs/`:
- **Vol. 2** (524 hlm., QS 3–5), **Vol. 3** (511 hlm., QS 6–9), **Vol. 6** (536 hlm.,
  QS 30–39): `pdftotext` penuh + `grep -i` atas "rendered into english" /
  "translated from" / "shehzad saleem" / "translator" — **tidak ada satu pun
  baris halaman judul penerjemah**. Yang ada hanya catatan kaki "(Translator)"
  di badan teks (Vol. 2: 3 hit; Vol. 3: 0 hit relevan; Vol. 6: 2 hit) — itu
  penanda catatan kaki, bukan nama penerjemah.
- **Halaman judul berupa citra tanpa lapisan teks:** Vol. 2 hlm. 1–4 tidak
  menghasilkan teks sama sekali; Vol. 3 dan 6 juga tidak memuat teks halaman
  judul dalam lapisan teksnya. Dugaan "Saleem" hanya dari blog Australian Islamic
  Library (sekunder) — tetap DRAF.
- **Rute gratis yang dicoba / tersisa:** (i) OCR halaman judul — **tidak tersedia
  lokal**: `tesseract`, `ocrmypdf`, `gs`, `convert` semuanya tidak terpasang
  (cek `which` kosong); instalasi tesseract + OCR atas halaman judul PDF adalah
  rute gratis yang paling murah; (ii) metadata archive.org item
  `islahi_tadabbur_al_quran` — belum dicek dalam tugas ini; (iii) situs
  Al-Mawrid / *Monthly Renaissance* (penerbit) — belum dicek.
- **Dampak:** label prototipe "Islahi — Tadabbur (terj. Inggris Saleem)" tepat
  untuk Vol. 4, 5, 7, 8, 9; Vol. 1 adalah Kayani; untuk QS 3–9 dan QS 30–39
  status penerjemah tetap DRAF (draf §9A §9 butir (d) sudah mencatatnya).
  **Bukan butir perbaikan teks prototipe saat ini** — tidak ada teks prototipe
  yang salah; yang kurang adalah verifikasi sumber.

---

## §6 Lapisan 7 (19↔42) — apa yang dibutuhkan untuk naik dari DRAF?

### 6.1 Putusan utama: kenaikan BUKAN soal bukti — klasifikasi (b)

Bukti pasangan itu sendiri sudah TERVALIDASI sebagai atribusi (butir (a)–(g) kartu
Lapisan 7: saudari, 5 huruf muqaṭṭaʿah, "satu lingkaran", maqsud QS 42, kaitan
41→42, saksi 42:5 ↔ 19:90–91, penutup eksplisit 42:53). Tubuh tengah QS 42
(42:10–50) kini sudah dibaca penuh (`ekstraksi-biqai-qs42-tengah.md`, 1.082 baris)
dan hasilnya (§5, §7): **"Tidak ada kenaikan status yang diajukan"** — tengah
tidak menambah saksi baru untuk lapisan itu dan tidak menguranginya (kata "Maryam"
tidak muncul satu kali pun di 42:10–50 — negatif terverifikasi; tiga kandidat
dekat — ʿĪsā 42:13, Yaḥyā/ʿĪsā 42:50, uṣūl/furūʿ 42:10 dan 42:38 — semuanya DRAF
sebagai saksi karena al-Biqa'i tidak menghubungkannya dengan QS 19).

Jadi yang dibutuhkan untuk naik dari DRAF **bukan bukti tambahan, melainkan
keputusan pengguna (b)** tentang ambang "lapisan TERVALIDASI" untuk pasangan
klasik: apakah 3 saksi kepala + kalimat penutup eksplisit sudah cukup, atau
apakah lapisan ini sengaja dipertahankan DRAF sebagai kehati-hatian (seperti
saat dimasukkan §9A butir 30)? Subagen tidak mengusulkan kenaikan di sini.

### 6.2 Teks usang di kartu Lapisan 7 — kelas (a), spesifikasi persis

Butir "Catatan jujur" kartu Lapisan 7 masih menulis **"Tubuh tengah QS 42 (42:10–50)
belum dibaca"** — kalimat ini SUDAH SALAH sejak ekstraksi tengah selesai
2026-12-01 (dikonfirmasi tampil di salinan lokal maupun inspeksi live 14:49 PST).
Perbaiki di **4 situs**: daftar statis HTML (ID) + kamus I18N `id` + `en` + `ar`
(butir terakhir `<li>` daftar `lay7`, 8 butir).

**ID — LAMA:**
```text
Catatan jujur — WAJIB dibaca: al-Biqa'i menyatakan kedua surah sebagai «satu lingkaran», BUKAN skema cincin di dalam QS 42 sendiri — tidak ada pembagian cincin A–B–C–B′–A′ untuk QS 42 dalam bagian yang dibaca. Tubuh tengah QS 42 (42:10–50) belum dibaca. Catatan teks: ketiga salinan merender «وآخر الشورى أو مريم» yang semestinya «أول مريم» (emendasi editorial, dicatat — maknanya pasti dari konteks).
```
**ID — BARU:**
```text
Catatan jujur — WAJIB dibaca: al-Biqa'i menyatakan kedua surah sebagai «satu lingkaran», BUKAN skema cincin di dalam QS 42 sendiri — tidak ada pembagian cincin A–B–C–B′–A′ untuk QS 42 dalam bagian yang dibaca. Tubuh tengah QS 42 (42:10–50) kini sudah dibaca penuh (ekstraksi 2026-12-01): rantainya berurutan tanpa skema cincin; tidak menambah saksi baru bagi pasangan 19↔42 dan tidak menguranginya. Catatan teks: ketiga salinan merender «وآخر الشورى أو مريم» yang semestinya «أول مريم» (emendasi editorial, dicatat — maknanya pasti dari konteks).
```

**EN — LAMA:**
```text
Honest note — MUST be read: al-Biqa'i calls the two surahs «one circle», NOT a ring scheme inside QS 42 itself — no A–B–C–B′–A′ ring division for QS 42 appears in the part read. The middle body of QS 42 (42:10–50) has not been read. Textual note: all three copies render «وآخر الشورى أو مريم» where «أول مريم» is meant (an editorial emendation, recorded — the sense is certain from context).
```
**EN — BARU:**
```text
Honest note — MUST be read: al-Biqa'i calls the two surahs «one circle», NOT a ring scheme inside QS 42 itself — no A–B–C–B′–A′ ring division for QS 42 appears in the part read. The middle body of QS 42 (42:10–50) has now been read in full (extraction 2026-12-01): its chain is sequential with no ring scheme; it adds no new witness for the 19↔42 pair and removes none. Textual note: all three copies render «وآخر الشورى أو مريم» where «أول مريم» is meant (an editorial emendation, recorded — the sense is certain from context).
```

**AR — LAMA:**
```text
ملاحظة صادقة — يجب قراءتها: البقاعي يجعل السورتين «دائرة واحدة»، لا مخططًا حلقيًا داخل سورة 42 نفسها — فلا تقسيم حلقي (A–B–C–B′–A′) لسورة 42 في الجزء المقروء. ووسط سورة 42 (42:10–50) لم يُقرأ بعد. ملاحظة نصية: النسخ الثلاث ترسم «وآخر الشورى أو مريم» والمراد «أول مريم» (تصحيح تحريري، مسجَّل — والمعنى يقيني من السياق).
```
**AR — BARU:**
```text
ملاحظة صادقة — يجب قراءتها: البقاعي يجعل السورتين «دائرة واحدة»، لا مخططًا حلقيًا داخل سورة 42 نفسها — فلا تقسيم حلقي (A–B–C–B′–A′) لسورة 42 في الجزء المقروء. ووسط سورة 42 (42:10–50) قُرئ الآن كاملًا (استخراج 2026-12-01): وسلسلته متتابعة بلا مخطط حلقي؛ فلا يضيف شاهدًا جديدًا لزوج 19↔42 ولا ينقص منه. ملاحظة نصية: النسخ الثلاث ترسم «وآخر الشورى أو مريم» والمراد «أول مريم» (تصحيح تحريري، مسجَّل — والمعنى يقيني من السياق).
```

**Tambahan dalam paket yang sama (kelas a):** `lay7src` ditambah rujukan dossier tengah —
ID: `… Dossier: ekstraksi-biqai-qs42.md.` → `… Dossier: ekstraksi-biqai-qs42.md + ekstraksi-biqai-qs42-tengah.md (tengah 42:10–50).`
EN: `… Dossier: ekstraksi-biqai-qs42.md.` → `… Dossier: ekstraksi-biqai-qs42.md + ekstraksi-biqai-qs42-tengah.md (middle 42:10–50).`
AR: `… الملف: ekstraksi-biqai-qs42.md.` → `… الملف: ekstraksi-biqai-qs42.md + ekstraksi-biqai-qs42-tengah.md (الوسط 42:10–50).`

### 6.3 Yang tetap DRAF di sekitar Lapisan 7 — klasifikasi (c)

(dossier tengah §8 — semuanya menyangkut tubuh tengah, bukan pasangan itu sendiri):
- Silang Shamela atas tubuh tengah hanya dua cuplikan (hlm. 260, 335); halaman tengah
  lain belum disilang halaman-per-halaman dengan Shamela.
- Edisi Ilmiyyah (Dar al-Kutub al-Ilmiyyah) belum disilang untuk bagian tengah.
- Nomor ayat dalam tanda kurung siku pada kutipan Ibn al-Zubayr §4.4 adalah nomor
  salinan digital itu sendiri; identifikasi lab atas frasa lain (mis. 43:17, 43:33)
  adalah anotasi lab (DRAF sebagai penomoran) sampai dicek terhadap cetakan bertanda ayat.
- Hubungan uṣūl/furūʿ di 42:10 dan 42:38 dengan lapisan 19↔42 adalah pengamatan lab
  (DRAF); al-Biqa'i tidak merujuk ke Maryam di kedua tempat itu — **tidak bisa naik
  tanpa kalimat penghubung baru (tidak ada)**.
- Penyebutan Yaḥyā b. Zakariyyā dan ʿĪsā pada 42:50 sebagai saksi lapisan 19↔42
  adalah DRAF (al-Biqa'i tidak menghubungkannya dengan QS 19; contoh-contoh itu
  bahkan diragukannya sendiri).

### 6.4 Siap tempel yang belum masuk prototipe (bukan kenaikan status)

Dossier tengah §7 menyatakan rantai tengah 42:10–50 + dua penanda tingkat surah
(busur 42:13→42:48; ringkasan retrospektif 42:49–51) + kaitan 42→43 (maqsud QS 43,
sumpah demi Kitab, kutipan Ibn al-Zubayr) sebagai **"siap tempel"** begitu antrean
edit kosong — dengan penegasan "Tidak ada kenaikan status yang diajukan". Ini
penambahan konten Lapisan 7, bukan kenaikan status; pelaksanaannya butuh
keputusan/antrean edit terpisah (di luar inventaris ini).

---

## §7 layFoot / QS 109 / QS 111 / QS 85 / laySub

### 7.1 layFoot — klaim "penomoran usang" TIDAK terbukti → SELESAI/bukan-butir

Teks tampil `layFoot` ("Status tiap lapisan:") diverifikasi dari salinan lokal di
ketiga bahasa dan cocok dengan kutipan inspeksi live 14:49 PST: Lapisan 2, 3, 4, 5
TERVALIDASI sebagai lapisan dengan batasannya (isi Tanasuq TERVALIDASI dengan
pengecualian; Marasid 92/114; pembagian ayat dalam-surah Cuypers termasuk QS 101
tetap DRAF); Lapisan 1 TERVALIDASI (bingkai 7 kelompok + ʿamud; daftar pasangan
41 + 7 suplemen, §9A butir 34–35); Lapisan 6 DRAF (113 kaitan, 112 TERVALIDASI +
1 DRAF 84→85); Lapisan 7 DRAF; "lapisan-lapisan ini juga tidak tampil di tabel
Lapis Validasi Bagian 4, karena tabel itu khusus untuk 112 model cincin".
Penomoran 1–7 sudah benar dan konsisten dengan `laySub` ("Tujuh lapisan") dan
`mmSub`/`mmAria` ("tujuh lapisan munasabah" / "tujuh cabang yang dapat diklik").
**Tidak ada perbaikan layFoot yang diusulkan.**

### 7.2 QS 109 — label PARALEL → CERMIN → SELESAI

Tombol (3 bahasa): "Al-Kafirun (109) — cermin Heavenly Order (DRAF)"; judul model:
"Struktur cermin — Al-Kafirun (QS 109), Heavenly Order: A 1 / B 2–3 / B′ 4–5 /
A′ 6, cermin genap tanpa poros (DRAF)"; `modelNote` mencatat "KOREKSI TERMINOLOGI
2026-12-01 … label lama 'paralel' salah — paralel adalah dua panel dengan urutan
sama (AB // A′B′, seperti QS 107); di sini urutannya terbalik dan Heavenly Order
sendiri memasangkan A↔A′ dan B↔B′ dengan tanda ↔". Segmen data: A ref 109:1,
B ref 109:2–3, B′ ref 109:4–5, A′ ref 109:6. **Bukan butir terbuka.**

### 7.3 QS 111 — notasi segmen TERKONFIRMASI dari data model → SELESAI

Judul model (3 bahasa): "Struktur cermin — Al-Lahab (QS 111), Heavenly Order:
ABC/B′A′ — A 1 / B 2 / C 3 / B′ 4 / A′ 5, pusat api yang bergejolak (DRAF)";
`modelNote`: "Skema cincin dari Heavenly Order: ABC/B′A′ — A 1 / B 2 / C 3 /
B′ 4 / A′ 5. Pusat ay. 3…"; label HO "in Hell" pada A′ sudah dikoreksi
(frasa itu TIDAK ADA dalam ay. 5 — dicatat di `modelNote`).
**Data model (`segments` objek `masad`, diverifikasi dari salinan lokal):**
A ref `111:1` (mirror 4); B ref `111:2` (mirror 3); pusat lab `C` ref `111:3`
(theme "Pusat C: 'kelak dia akan masuk ke dalam api yang bergejolak'");
B′ ref `111:4` (mirror 1); A′ ref `111:5` (mirror 0); `pivotIndex: 2`.
→ Hipotesis notasi **A 1 / B 2 / C 3 / B′ 4 / A′ 5 TERKONFIRMASI dari data model.**
Catatan kosmetik internal (bukan butir tampil): kunci `pair` segmen pusat bernilai
`"D"` (bukan `"C"`) — yang tampil ke pengguna adalah `lab: "C"` dan tema "Pusat C",
jadi tidak ada dampak tampil; jangan diubah tanpa memeriksa fungsi `pair` di renderer.

### 7.4 QS 85 — model utama Cuypers: inkonsistensi label antar-tempat — kelas (a)

**Bukti (salinan lokal + inspeksi live 14:49 PST):**
- Tombol `btnBuruj` (3 bahasa): "Al-Buruj (85) — ABC/x/C′B′A′ Cuypers 2001 (DRAF)";
  judul model: "…pusat x 10–11 (DRAF)"; `source`: "status model DRAF";
  `modelNote`: "…status model Cuypers ini tidak berubah — model tetap DRAF."
- Hero (`stat1`, 3 bahasa) menyebut model yang sama sebagai **"TERVALIDASI sebagai
  atribusi"**: "…di samping model utama Cuypers (pusat 10–11, TERVALIDASI sebagai
  atribusi dari Annales islamologiques 35 (2001) hlm. 27–99); kedua skema tidak
  digabung, belum diputuskan mana yang dipakai, dan status model utama Cuypers
  tidak berubah." Dan: "Ketiganya masuk sebagai DRAF — skema TERVALIDASI sebagai
  atribusi Cuypers dari teks primer yang dibaca langsung, bukan validasi
  independen lab…" Dan: "…plus catatan keberatan HO atas pusat Cuypers 10–11
  (status atribusi TERVALIDASI tidak berubah)…".
- Daftar sumber Bagian 1 sudah merumuskan dengan benar: "…masuk prototipe sebagai
  model DRAF (keputusan pengguna 2026-11-30)" — tidak perlu diubah.

**Analisis:** kedua predikat itu benar dalam konvensi dua tingkat lab (status MODEL =
DRAF; status ATRIBUSI = TERVALIDASI — skema memang diajukan Cuypers, dibaca dari
primer IFAO). Yang salah adalah tampilannya: tombol/judul hanya menulis "(DRAF)"
tanpa kualifikasi, sedangkan hero hanya menulis "TERVALIDASI sebagai atribusi" —
pembaca melihat dua status yang tampak bertentangan untuk model yang sama.
**Ini koreksi label, BUKAN perubahan status** — tidak ada status model maupun
atribusi yang berubah.

**Spesifikasi perbaikan (kelas a) — 3 situs per bahasa:**

**(i) Tombol `btnBuruj`** — situs: tombol statis HTML (ID) + kamus I18N `id`/`en`/`ar`:
- ID LAMA: `Al-Buruj (85) — ABC/x/C′B′A′ Cuypers 2001 (DRAF)`
  ID BARU: `Al-Buruj (85) — ABC/x/C′B′A′ Cuypers 2001 (DRAF sebagai model; atribusi TERVALIDASI)`
- EN LAMA: `Al-Buruj (85) — ABC/x/C′B′A′, Cuypers 2001 (DRAFT)`
  EN BARU: `Al-Buruj (85) — ABC/x/C′B′A′, Cuypers 2001 (DRAFT as a model; attribution VALIDATED)`
- AR LAMA: `البروج (85) — ABC/x/C′B′A′، كويبرس 2001 (مسودة)`
  AR BARU: `البروج (85) — ABC/x/C′B′A′، كويبرس 2001 (مسودة بوصفه نموذجًا؛ النسبة موثّقة)`

**(ii) Judul model `buruj.title`** — situs: objek model (3 bahasa):
- ID LAMA: `Struktur cermin — Al-Buruj (QS 85), Cuypers 2001: ABC / x / C′B′A′ — pusat x 10–11 (DRAF)`
  ID BARU: `Struktur cermin — Al-Buruj (QS 85), Cuypers 2001: ABC / x / C′B′A′ — pusat x 10–11 (DRAF sebagai model; atribusi TERVALIDASI)`
- EN LAMA: `Mirror structure — Al-Buruj (QS 85), Cuypers 2001: ABC / x / C′B′A′ — centre x 10–11 (DRAFT)`
  EN BARU: `Mirror structure — Al-Buruj (QS 85), Cuypers 2001: ABC / x / C′B′A′ — centre x 10–11 (DRAFT as a model; attribution VALIDATED)`
- AR LAMA: `البنية المرآتية — البروج (85)، كويبرس 2001: ABC / x / C′B′A′ — المركز x ‏10–11 (مسودة)`
  AR BARU: `البنية المرآتية — البروج (85)، كويبرس 2001: ABC / x / C′B′A′ — المركز x ‏10–11 (مسودة بوصفه نموذجًا؛ النسبة موثّقة)`

**(iii) Kalimat hero `stat1`** — situs: teks hero statis (ID) + kamus I18N `id`/`en`/`ar`
(hanya frasa dalam kurung yang berubah):
- ID LAMA: `di samping model utama Cuypers (pusat 10–11, TERVALIDASI sebagai atribusi dari Annales islamologiques 35 (2001) hlm. 27–99)`
  ID BARU: `di samping model utama Cuypers (pusat 10–11, DRAF sebagai model; TERVALIDASI sebagai atribusi dari Annales islamologiques 35 (2001) hlm. 27–99)`
- EN LAMA: `beside the main Cuypers model (centre 10–11, VALIDATED as an attribution from Annales islamologiques 35 (2001) pp. 27–99)`
  EN BARU: `beside the main Cuypers model (centre 10–11, DRAFT as a model; VALIDATED as an attribution from Annales islamologiques 35 (2001) pp. 27–99)`
- AR LAMA: `إلى جانب نموذج كويبرس الرئيس (المركز 10–11، موثّق بوصفه نسبةً من Annales islamologiques ‏35 (2001) ص 27–99)`
  AR BARU: `إلى جانب نموذج كويبرس الرئيس (المركز 10–11، مسودة بوصفه نموذجًا؛ موثّق بوصفه نسبةً من Annales islamologiques ‏35 (2001) ص 27–99)`

**Luas cakupan — catatan penting:** pola yang sama (tombol/judul "(DRAF)" + hero
"TERVALIDASI sebagai atribusi") berlaku juga untuk **QS 69** (`btnHaqqah`:
"Al-Haqqah (69) — konsentris Cuypers, MIDÉO 39 (2024) (DRAF)") dan **QS 74**
(`btnMuddaththir`: "Al-Muddaththir (74) — AXA′ Cuypers dkk. 2014 (DRAF)") —
ketiganya masuk bersamaan sebagai DRAF atas keputusan pengguna 2026-11-30 dengan
skema "TERVALIDASI sebagai atribusi Cuypers". Spesifikasi di atas hanya mencakup
QS 85 (sesuai penugasan); **rekomendasi: terapkan disambiguasi yang sama pada
QS 69 dan QS 74** (atau catat konvensi dua tingkat itu di satu tempat agar tidak
dianggap inkonsistensi berulang). Keputusan itu di tangan parent.

### 7.5 laySub — celah baru: Lapisan 5 tidak disebut dalam enumerasi "Lima lapisan pertama" — kelas (a)

**Bukti (salinan lokal, ketiga bahasa):** kalimat "Lima lapisan pertama kini
TERVALIDASI sebagai lapisan" / "The first five layers are now VALIDATED as layers" /
"والطبقات الخمس الأولى الآن كلها موثّقة بوصفها طبقات" hanya menyebut EMPAT lapisan:
Marasid (bingkai), Tanasuq (antar-surah), hierarki Cuypers, Islahi (makro).
**Lapisan 5 — rantai al-Biqa'i QS 81–86 (TERVALIDASI sebagai lapisan) — tidak
disebut.** (Pemeriksaan: kata "Biqa" muncul 1× di `laySub` ID/EN — itu di kalimat
"Lapisan ketujuh — pasangan al-Biqa'i…"; angka "81" 0×; AR 0× "Biqa".)
Ini celah enumerasi, bukan kesalahan status.

**Spesifikasi perbaikan (kelas a)** — sisipkan frasa Lapisan 5 sesudah hierarki
Cuypers, sebelum lapisan Islahi, di **4 situs**: teks statis (ID) + kamus I18N
`id`/`en`/`ar`:
- ID LAMA: `…dan hierarki Cuypers (lapisan hierarki) dari sumber primer yang dibaca langsung, serta lapisan Islahi (lapisan makro) untuk bingkai 7 kelompok + ʿamud-nya dari kata-kata Islahi sendiri dalam Foreword <i>Tadabbur-i Qur'an</i> (terj. Inggris Saleem) — sedangkan…`
  ID BARU: `…dan hierarki Cuypers (lapisan hierarki) dari sumber primer yang dibaca langsung, rantai al-Biqa'i QS 81–86 (lapisan antar-surah) dari sumber primer yang dibaca langsung, serta lapisan Islahi (lapisan makro) untuk bingkai 7 kelompok + ʿamud-nya dari kata-kata Islahi sendiri dalam Foreword <i>Tadabbur-i Qur'an</i> (terj. Inggris Saleem) — sedangkan…`
- EN LAMA: `…and Cuypers' hierarchy (the hierarchy layer) from primary sources read directly, and the Islahi layer (the macro layer) for its 7-group frame + ʿamud from Islahi's own words in the Foreword of <i>Tadabbur-i Qur'an</i> (Saleem's English translation) — while…`
  EN BARU: `…and Cuypers' hierarchy (the hierarchy layer) from primary sources read directly, al-Biqa'i's QS 81–86 chain (the inter-surah chain layer) from primary sources read directly, and the Islahi layer (the macro layer) for its 7-group frame + ʿamud from Islahi's own words in the Foreword of <i>Tadabbur-i Qur'an</i> (Saleem's English translation) — while…`
- AR LAMA: `…وتسلسل كويبرس (طبقة التسلسل) من مصادر أولية مقروءة مباشرة، وطبقة الإصلاحي (الطبقة الكلية) في إطار مجموعاتها السبع + العمود من كلمات الإصلاحي نفسه في مقدمة <i>Tadabbur-i Qur'an</i> (ترجمة سليم الإنجليزية) — بينما…`
  AR BARU: `…وتسلسل كويبرس (طبقة التسلسل) من مصادر أولية مقروءة مباشرة، وسلسلة البقاعي للسور 81–86 (طبقة السلسلة بين السور) من مصادر أولية مقروءة مباشرة، وطبقة الإصلاحي (الطبقة الكلية) في إطار مجموعاتها السبع + العمود من كلمات الإصلاحي نفسه في مقدمة <i>Tadabbur-i Qur'an</i> (ترجمة سليم الإنجليزية) — بينما…`

---

## §8 Konflik tanggal Part 1 Heavenly Order — "8 Okt 2021" (prototipe) vs 2023-05-12 (dossier)

**Klasifikasi: (b) — jangan diseragamkan diam-diam; perlu verifikasi + keputusan pengguna.**

### 8.1 Kedua klaim (dicatat apa adanya)

| Sumber | Klaim tanggal Part 1 | Konteks |
|---|---|---|
| **Prototipe — `source` model `maryamHO` dan `maryamZakaria`** (3 bahasa) | **"8 Okt 2021"** | "Heavenly Order, Substack 'Sūrah Maryam (Part 1)', 8 Okt 2021 — diagram cincin Zakaria (1684×841) dibaca visual; prosa dibaca langsung — sumber populer, bukan otoritas ilmiah; skema DRAF (K4)" (dan paralel untuk cincin Yahya pada `maryamZakaria`). |
| **Dossier `qs19-heavenly-order-parts-2-9.md` §1.2 + §12** | **2023-05-12** | "Seri yang dibaca (11 bagian, 2023-05-12 s.d. 2023-07-21)"; Part 1 = 2023-05-12; cincin makro (2–98), Zakaria 2–11, Yahya 12–15. |
| **§9A butir 32 + `payload-prototipe-qs19-yahya-2026-12-01.md` §8.3** | **2023-05-12** | Payload memakai 2023-05-12 untuk entri baru (mengikuti dossier + keputusan §9A) dan **TIDAK mengubah** "8 Okt 2021" pada kedua entri lama — "itu keputusan tersendiri (diduga '8 Okt 2021' adalah tanggal lain: mungkin tanggal aplikasi/unggah ulang; belum diverifikasi). Tim penerap: jangan menyeragamkan diam-diam; laporkan ke parent bila ingin dikoreksi." |
| **Entri baru `maryamYahya` (payload Yahya)** | **2023-05-12** | "Heavenly Order, Substack 'Sūrah Maryam (Part 1)', 2023-05-12 — diagram cincin Yahya (1682×358) dibaca visual…" |
| **Cross-check Gemini Fase 3 QS 19** | **Keduanya** | "Sumber: Heavenly Order Substack, Sūrat Maryam (Part 1) (8 Okt 2021 / revisi 12 Mei 2023)" — hipotesis: 8 Okt 2021 = publikasi awal, 12 Mei 2023 = revisi. Hipotesis ini **belum diverifikasi lab**. |

### 8.2 Keadaan saat ini (inkonsistensi internal prototipe)

Prototipe kini memuat **kedua tanggal untuk Part 1 yang sama** di model yang berbeda:
entri lama (`maryamHO`, `maryamZakaria`) memakai 8 Okt 2021; entri baru
(`maryamYahya`) memakai 2023-05-12. Pembaca yang membandingkan ketiganya akan
melihat tanggal yang bertentangan tanpa penjelasan.

### 8.3 Yang perlu diverifikasi (tugas browser — di luar subagen ini)

1. Buka halaman Substack "Sūrat Maryam (Part 1)" Heavenly Order secara live;
   baca tanggal publikasi dan tanggal revisi/terakhir diubah yang ditampilkan
   Substack (Substack menampilkan keduanya bila ada revisi).
2. Cek tanggal 10 bagian lain (Parts 2–11) untuk memastikan seri 2023-05-12
   s.d. 2023-07-21.
3. Bila hipotesis "8 Okt 2021 = publikasi awal, 12 Mei 2023 = revisi" terkonfirmasi,
   keputusan pengguna yang dibutuhkan: (i) seragamkan semua entri ke "8 Okt 2021
   (revisi 12 Mei 2023)" / "12 Mei 2023 (publ. awal 8 Okt 2021)"; atau
   (ii) pertahankan 2023-05-12 dengan catatan kaki; atau (iii) biarkan berbeda
   dengan penjelasan. Bila hipotesis itu GAGAL (mis. 8 Okt 2021 ternyata tanggal
   lain — unggah ulang/aplikasi), koreksi entri lama ke tanggal yang benar.

---

## §9 Catatan DRAF lain yang tampil (kelengkapan inventaris)

Butir-butir ini sudah tampil benar sebagai DRAF di prototipe (atau sudah dicatat di
dossier) — dicatat di sini agar inventaris Bagian B lengkap, **tanpa spesifikasi
perbaikan** (tidak ada teks yang salah):

- **(a) Biqa'i QS 81–86 (Lapisan 5):** kaitan pembuka–penutup QS 86 hanya PARSIAL —
  DRAF; nomor halaman sebagian ayat belum terverifikasi — DRAF. (Sumber: inspeksi
  live 14:49 PST; dossier Lapisan 5.)
- **(b) Cuypers (Lapisan 4):** pembagian ayat dalam-surah tetap DRAF termasuk 6 segmen
  QS 101 (hlm. 230–234); titik awal QS 81 diakui Cuypers "entirely arbitrary";
  teks Qur'an yang dipakai Cuypers adalah versi Kairo 1924 (bukan Tanzil v1.1).
- **(c) Islahi (Lapisan 1):** delapan pasangan "tersirat" Mir tetap LINK/DRAF
  (8–9 LINK KUAT, 14–15, 40–41, 58–59, 99–100, 111–112 lemah; 109–110 LINK bukan
  pasangan eksplisit; 4–5 DITOLAK; 65–66 suplemen bersama QS 64); kelompok Farahi
  (9 kelompok) DRAF; 5 fase Kelompok VII (Ghamidi) DRAF; korespondensi istilah
  Urdu DRAF (§5.1); penerjemah Vol. 2/3/6 DRAF (§5.3).
- **(d) Tanasuq (Lapisan 2):** pengecualian (a)–(g): 49→50 tanpa isi; 78→79 hanya
  naql Ibn 'Abbas (naskah "ظ"); Hawamim 40→41 s.d. 45→46 tingkat kelompok;
  102→103 dan 103→104 hanya disebut sepintas; 83→84 tanpa isi terpisah;
  halaman ★ dipin, sisanya interval (§4); 4 anomali nomor ayat (§7 dossier).
- **(e) Gharnathi (Lapisan 6):** 84→85 DRAF (§1); 112→113 hanya rujukan silang;
  99→100 implisit; ambiguitas "as-suwar ats-tsalats" di bab Jathiyah (hlm. 302);
  hadis-hadis dalam bab belum ditakhrij; tahun lahir pengarang 627 H DRAF/sekunder;
  paginasi edisi Ibn al-Jawzi belum dipetakan; asal 38 selisih nomor ayat belum
  terjawab (§2.3).
- **(f) Lapisan 7:** teks usang "belum dibaca" (§6.2 — kelas a); emendasi
  "awwal Maryam" dicatat; butir DRAF §6.3.
- **(g) Di luar Bagian B — diteruskan tanpa spesifikasi di sini:** kartu An-Nur masih
  menulis "Keputusan A2 (saksi manusia saja; TafsirLab tidak dihitung)" — revisi
  saksi AI (§9A butir 37, 2026-12-01 15:13 PST) belum tercermin (inspeksi live);
  blok Nur 41–46 dan 47–57 tetap DRAF, batas 46|47 ditahan; terjemahan segmen
  bertanda "[Terjemahan ID DRAF — verifikasi akhir ke Kemenag 2019.]" /
  "[EN translation DRAFT — verify against Saheeh International.]" di banyak model;
  QS 75/76 rentang HO direkonstruksi dari prosa + batas Quran Architecture,
  verifikasi visual diagram HO masih tertunda; QS 105 skema Cuypers (MIDEO 23)
  belum terbaca; QS 112/113–114 Cuypers belum terverifikasi/tidak diklaim terbaca;
  QS 91 rincian buku hlm. 144–153 tertahan; QS 110 divergensi Quran Architecture
  (linear 1–2/3) dicatat.

---

## §10 Daftar butir kelas (a) siap diterapkan (untuk koordinator)

| ID | Butir | Spesifikasi | Situs |
|---|---|---|---|
| B-3a | Penanda DRAF idx 13 (pengantar perpanjangan rantai) | §3.3 | statis ID + I18N id/en/ar (4 situs) |
| B-3b | Penanda DRAF idx 122 butir (d) (rangkuman penutup mushaf) | §3.4 | statis ID + I18N id/en/ar (4 situs) |
| B-4 | Pin halaman Tanasuq (81 entri) | §4.4; 7 pin sudah terverifikasi (§4.3) | dossier (lalu prototipe bila menampilkan halaman) |
| B-6a | L7: "belum dibaca" → "kini sudah dibaca penuh" + `lay7src` | §6.2 | statis ID + I18N id/en/ar (4 situs) + `lay7src` 3 bahasa |
| B-7a | QS 85: disambiguasi label (DRAF sebagai model; atribusi TERVALIDASI) | §7.4 (i)–(iii) | tombol + judul + hero, 3 bahasa |
| B-7b | laySub: sebut Lapisan 5 dalam enumerasi "Lima lapisan pertama" | §7.5 | statis ID + I18N id/en/ar (4 situs) |

**Dicatat SELESAI / bukan-butir (jangan dilaporkan sebagai terbuka):** QS 109
PARALEL→CERMIN (§7.2); QS 111 notasi segmen A 1 / B 2 / C 3 / B′ 4 / A′ 5
terkonfirmasi dari data model (§7.3); layFoot penomoran 7 lapisan (§7.1);
38 diskrepansi tercatat lengkap + catatan prototipe memadai (§2).

**Butuh keputusan pengguna (b):** §1 ambiguitas "bayna as-sūratayn" (catat sebagai
catatan kaki DRAF atau biarkan); §6.1 ambang kenaikan Lapisan 7; §8 tanggal Part 1 HO;
§7.4 rekomendasi disambiguasi QS 69/74.

**Terblokir / butuh sumber baru (c):** §1 penyelesaian ambiguitas 84→85 (edisi/naskah
lain); §2.3 asal 38 selisih (cek cetakan); §5.1 Urdu; §5.2 QS 29; §5.3 penerjemah
Vol. 2/3/6 (OCR halaman judul / metadata archive.org / Al-Mawrid); §6.3 silang
Shamela/Ilmiyyah tengah QS 42.

---

*Akhir inventaris Bagian B — 2026-12-01. Tidak ada edit prototipe, push GitHub, atau
email dalam tugas ini.*
