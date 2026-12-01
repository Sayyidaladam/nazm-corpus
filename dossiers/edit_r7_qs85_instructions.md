# Instruksi edit prototipe — QS 85 al-Buruj, R7 (2 model HO) — UNTUK PARENT (artifact.edit)

**Status:** blok model SUDAH dibangun + terverifikasi penuh (lihat bawah). **Penyisipan ke
prototipe BELUM dilakukan** — `artifact.edit` TIDAK tersedia untuk subagent ini.
JANGAN edit `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` langsung
(aturan lab + tugas ini); terapkan 7 edit di bawah via `artifact.edit` pada artefak
slug `prototipe-geometri-al-qur-an`.

**Berkas blok (siap sisip):** `~/workspace/goals/qur-an-corpus-lab/hidden_files/model_qs85_ho_block.js`
(66.534 byte; 2 kunci: `burujHO`, `burujHOSummary`; format sama persis dengan
`model_qs57_block.js` — key, `pivotIndex`, `title`/`source`/`modelNote`
trilingual id/en/ar, `segments` dengan `pair`/`lab`/`ref`/`mirror`/`theme`/`ar`/`trans`/`note`).

**PERINGATAN KONVENSI `ar` (baca dulu, wajib):** prototipe memakai `ar` = **AYAT PERTAMA
segmen saja** — SATU ayat Tanzil, byte-identik, bukan gabungan semua ayat dalam rentang
ref (terbukti: QS 57 segmen 57:1–6 `ar`-nya hanya ayat 1; QS 32 segmen 32:1–3 hanya
"الٓمٓ"; QS 75 SRA segmen 75:6–15 hanya ayat 6). Blok ini SUDAH mengikuti konvensi itu
(38/38 field `ar` = satu ayat Tanzil = ayat pertama ref-nya; diverifikasi hash).
**JANGAN "melengkapi" `ar` menjadi gabungan ayat** — itu akan merusak konvensi.
`trans` TETAP terjemahan PENUH segmen (itu konvensinya). Pengecualian yang bukan
pengecualian: segmen tumpang-tindih cermin A–J (ay. 9 pada G/H/I, ay. 22 pada B′/A′)
`ar`-nya ayat-utuh karena ref-nya memang satu ayat — tidak ada yang berubah di sana.

---

## Edit 1 — Sisipkan kedua model (setelah `burujAyahGuide`, sebelum `takwir`)

Anchor lama (unik — akhir blok `burujAyahGuide`):
```
        ]
      },
      takwir: {
```
Ganti menjadi: `        ]\n      },\n` + **seluruh isi `model_qs85_ho_block.js`** (verbatim, sudah
berakhiran `      },\n`) + `      takwir: {`.

## Edit 2 — `MODEL_NAMES` (tambah 2 entri setelah `burujAyahGuide`)

Lama: `burujAyahGuide:"Al-Buruj (85) — varian AyahGuide (DRAF)", dukhan:`
Baru: `burujAyahGuide:"Al-Buruj (85) — varian AyahGuide (DRAF)", burujHO:"Al-Buruj (85) — cermin Heavenly Order A–J, tanpa pusat (DRAF)", burujHOSummary:"Al-Buruj (85) — Thematic Summary Heavenly Order, dua pusat 12 dan 13 (DRAF)", dukhan:`

## Edit 3 — `RING_FOR_SURAH[85]`

TIDAK BERUBAH — tetap `85:"buruj"` (model utama QS 85 tetap Cuypers). Jangan sentuh.

## Edit 4 — Tombol model (setelah tombol `burujAyahGuide`, sebelum `naba`)

Lama:
`<button type="button" data-model="burujAyahGuide" aria-pressed="false" data-i18n="btnBurujAyahGuide">Al-Buruj (85) — varian AyahGuide, pusat 12–16 (DRAF, bersaing dengan Cuypers)</button>`
Baru: tombol lama + 2 tombol berikut (tepat sesudahnya):
```
          <button type="button" data-model="burujHO" aria-pressed="false" data-i18n="btnBurujHO">Al-Buruj (85) — cermin Heavenly Order A–J, tanpa pusat (DRAF)</button>
          <button type="button" data-model="burujHOSummary" aria-pressed="false" data-i18n="btnBurujHOSummary">Al-Buruj (85) — Thematic Summary Heavenly Order, dua pusat 12 dan 13 (DRAF)</button>
```

## Edit 5 — Label tombol i18n (3 bahasa; sisipkan sesudah entri `btnBurujAyahGuide` di tiap objek I18N)

- ID (sesudah `btnBurujAyahGuide: "Al-Buruj (85) — varian AyahGuide, pusat 12–16 (DRAF, bersaing dengan Cuypers)"`):
  `, btnBurujHO: "Al-Buruj (85) — cermin Heavenly Order A–J, tanpa pusat (DRAF)", btnBurujHOSummary: "Al-Buruj (85) — Thematic Summary Heavenly Order, dua pusat 12 dan 13 (DRAF)"`
- EN (sesudah `btnBurujAyahGuide: "Al-Buruj (85) — AyahGuide variant, centre 12–16 (DRAFT, competing with Cuypers)"`):
  `, btnBurujHO: "Al-Buruj (85) — Heavenly Order A–J mirror, no centre (DRAFT)", btnBurujHOSummary: "Al-Buruj (85) — Heavenly Order Thematic Summary, two centres 12 and 13 (DRAFT)"`
- AR (sesudah `btnBurujAyahGuide: "البروج (85) — صيغة AyahGuide، المركز 12–16 (مسودة، منافسة لكويبرس)"`):
  `, btnBurujHO: "البروج (85) — مرآة Heavenly Order A–J، بلا مركز (مسودة)", btnBurujHOSummary: "البروج (85) — الملخص الموضوعي Heavenly Order، مركزان 12 و13 (مسودة)"`

## Edit 6 — Catatan silang pada model `buruj` (Cuypers): tambahkan di AKHIR tiap `modelNote` (sebelum tanda kutip penutup)

Jangkar lama ID (unik): `keduanya tidak digabung menjadi skema hibrida, dan status model Cuypers ini tidak berubah — model tetap DRAF.`
Tambahkan sesudahnya (sebelum `"` penutup):
` KEBERATAN HEAVENLY ORDER (baru, 2026-12-01): cermin HO A–J (model burujHO) menantang pusat ini — J 10–11 ↔ J′ 12 memasangkan 10–11 dengan ay. 12, sehingga 10–11 menjadi anggota biasa, bukan pusat; dan Thematic Summary HO (model burujHOSummary) memisah 10/11/12 menjadi J 10 / J′ 11 / I′ 12 (pusat). Status pusat 10–11 TIDAK berubah: TERVALIDASI sebagai atribusi Cuypers dari primer AnIsl 35 yang dibaca langsung — status itu soal atribusi, bukan kebenaran skema.`

Jangkar lama EN (unik): `they are not merged into a hybrid scheme, and this Cuypers model's status is unchanged — the model remains DRAFT.`
Tambahkan sesudahnya:
` HEAVENLY ORDER OBJECTION (new, 2026-12-01): the HO A–J mirror (model burujHO) challenges this centre — J 10–11 ↔ J′ 12 pairs 10–11 with v. 12, making 10–11 an ordinary member, not a centre; and the HO Thematic Summary (model burujHOSummary) splits 10/11/12 into J 10 / J′ 11 / I′ 12 (centre). The status of the centre 10–11 is UNCHANGED: VALIDATED as a Cuypers attribution from the AnIsl 35 primary text read directly — that status concerns attribution, not the truth of the scheme.`

Jangkar lama AR (unik): `ولا يُدمجان في مخطط هجين، وحالة نموذج كويبرس هذا لا تتغير — ويبقى النموذج مسودة.`
Tambahkan sesudahnya:
` اعتراض Heavenly Order (جديد، 2026-12-01): مرآة A–J (النموذج burujHO) تتحدى هذا المركز — فـJ ‏10–11 ↔ J′ ‏12 تقرن 10–11 بالآية 12، فتجعل 10–11 عضوًا عاديًا لا مركزًا؛ والملخص الموضوعي (النموذج burujHOSummary) يفصل 10/11/12 إلى J ‏10 / J′ ‏11 / I′ ‏12 (المركز). وحالة المركز 10–11 لا تتغير: موثّقة بوصفها نسبةً إلى كويبرس من النص الأولي AnIsl ‏35 المقروء مباشرة — وتلك الحالة تخص النسبة لا صدق المخطط.`

## Edit 7 — Catatan silang + konfirmasi baru pada varian `burujAyahGuide`: tambahkan di AKHIR tiap `modelNote` (sebelum tanda kutip penutup)

Jangkar lama ID (unik): `dan status varian ini tetap DRAF karena sumbernya tadabbur anonim, bukan analisis retorika peer-review. Peringatan Sinai (2017) atas metode cincin tetap berlaku.`
Tambahkan sesudahnya (sebelum `"` penutup):
` KONFIRMASI BARU (2026-12-01, tab "The Ring" di https://www.ayahguide.com/surahs/al-buruj, dibaca langsung): skema cincin penuh varian ini TERKONFIRMASI cocok persis — A 1–3 / B 4–9 / C 10–11 / D 12–16 (pusat, "The Divine Attributes", al-Wadud) / B′ 17–18 / C′ 19–20 / A′ 21–22, menutup 1–22 tanpa celah/tumpang-tindih; halaman tidak memakai label huruf A/B/C dan tidak ada diagram gambar — pasangan ditunjukkan lewat kartu kiri-kanan, pusat sebagai kartu lebar berbingkai emas. CATATAN SILANG HO: Thematic Summary HO (model burujHOSummary) sepakat pada wilayah pusat 12–16 tetapi memecahnya menjadi dua pusat ayat-tunggal (I′ 12 dan H′ 13). Status varian ini TIDAK berubah (tetap DRAF).`

Jangkar lama EN (unik): `and this variant remains DRAFT because its source is anonymous tadabbur, not peer-reviewed rhetorical analysis. Sinai's (2017) warning on the ring method still applies.`
Tambahkan sesudahnya:
` NEW CONFIRMATION (2026-12-01, the "The Ring" tab at https://www.ayahguide.com/surahs/al-buruj, read directly): this variant's full ring scheme is CONFIRMED to match exactly — A 1–3 / B 4–9 / C 10–11 / D 12–16 (centre, "The Divine Attributes", al-Wadud) / B′ 17–18 / C′ 19–20 / A′ 21–22, covering 1–22 with no gap or overlap; the page uses no A/B/C letter labels and has no ring-diagram image — pairs are shown via left-right cards, the centre as a wide gold-framed card. CROSS-NOTE ON HO: the HO Thematic Summary (model burujHOSummary) agrees on the centre region 12–16 but splits it into two single-verse centres (I′ 12 and H′ 13). This variant's status is UNCHANGED (still DRAFT).`

Jangkar lama AR (unik): `وتبقى هذه الصيغة مسودة لأن مصدرها تدبر بلا اسم كاتب، لا تحليل بلاغي محكّم. وتحذير سيناي (2017) من منهج الحلقات سارٍ.`
Tambahkan sesudahnya:
` تأكيد جديد (2026-12-01، تبويب "The Ring" في https://www.ayahguide.com/surahs/al-buruj، مقروء مباشرة): مخطط الحلقة الكامل لهذه الصيغة مؤكد مطابق تمامًا — A ‏1–3 / B ‏4–9 / C ‏10–11 / D ‏12–16 (المركز، "The Divine Attributes"، الودود) / B′ ‏17–18 / C′ ‏19–20 / A′ ‏21–22، تغطي 1–22 بلا فجوة ولا تداخل؛ والصفحة لا تستعمل تسميات الحروف A/B/C ولا صورة مخطط حلقي — فالأزواج تُعرض ببطاقات يمين ويسار، والمركز ببطاقة عريضة مؤطرة بالذهب. وملاحظة عابرة عن Heavenly Order: الملخص الموضوعي (النموذج burujHOSummary) متفق على منطقة المركز 12–16 لكنه يقسمها مركزين مفردي الآية (I′ ‏12 وH′ ‏13). وحالة هذه الصيغة لا تتغير (تبقى مسودة).`

**TIDAK ADA edit hitungan model dalam berkas ini** — hitungan ditangani terpusat oleh parent.

---

## Hasil verifikasi blok (sudah lolos — tidak perlu diulang, kecuali cek akhir pasca-edit)

- `node --check` pada berkas terbungkus (`var RING_MODELS = { … };`): **OK**.
- Struktur: 2 kunci (`burujHO`, `burujHOSummary`); `pivotIndex` -1 / [9, 10];
  semua `title`/`source`/`modelNote`/`theme`/`trans`/`note` trilingual id/en/ar lengkap;
  semua `trans.ar` kosong (konvensi); semua `mirror` simetris.
- Tiling: `burujHOSummary` menutup 1–22 **tanpa** tumpang-tindih; `burujHO` menutup 1–22
  dengan tumpang-tindih yang DIDOKUMENTASIKAN: **ay. 9 di tiga segmen (G, H, I)** dan
  **ay. 22 di dua segmen (B′, A′)** — tidak ada tumpang-tindih lain, tidak ada celah.
- Hash SHA-256 `ar` vs Tanzil v1.1: **38/38** field byte-identik (20 `burujHO` + 18
  `burujHOSummary`); cek ulang eksplisit konvensi `ar`: tiap field `ar` adalah TEPAT
  SATU ayat Tanzil = ayat pertama dari rentang ref-nya (bukan gabungan ayat).
- Terjemahan: ID Kemenag 2019, EN Saheeh International, per segmen PENUH, semua berstatus
  DRAF (cek cetakan) — ditandai di tiap `modelNote` trilingual + penanda DRAF di tiap
  `trans` (preseden QS 57).

## Keputusan representasi (untuk laporan)

1. **Cermin A–J, ay. 9 dan ay. 22:** belahan klausa TIDAK dirinci dalam data diagram — TIDAK
   dikarang. Ref ayat-utuh (`85:9` pada G/H/I; `85:22` pada B′/A′), `ar` = ayat utuh pada
   tiap segmen yang tumpang-tindih, sehingga tumpang-tindih tampil terbuka (preseden
   QS 57 S3 ay. 20). ModelNote + catatan tiap segmen G/H/I/B′/A′ menyatakan eksplisit
   bahwa bagian mana yang menjadi G vs H vs I (ay. 9) dan B′ vs A′ (ay. 22) tidak
   dinyatakan sumbernya. Tema G/H/I dan B′/A′ menyebut isi ayat utuh, BUKAN penetapan
   klausa per segmen.
2. **Summary, `mirror`:** pasangan mirror mengikuti LABEL (J↔J′; kedua pusat I′↔H′ saling
   menjadi cermin — preseden pasangan pusat J/J′ pada QS 57 S3 dan pasangan pusat
   `abasa`), BUKAN pencerminan posisi semata: karena dua pusat berdampingan, pasangan
   label J/J′ duduk tepat sebelum pasangan pusat. Pilihan ini dinyatakan eksplisit di
   modelNote Summary (bagian "CATATAN mirror"). Simetri mirror tetap lolos cek
   (`mirror[mirror[i]] == i` untuk semua segmen).
3. **Jumlah segmen Summary — KOREKSI HITUNGAN TUGAS:** daftar segmen Summary dalam tugas
   tertulis "(19 segmen)", tetapi daftar itu sendiri berisi **18 segmen** (A, B, C, D, E,
   F, G, J, J′, I′, H′, G′, F′, E′, D′, C′, B′, A′ — hitung sendiri: 18). Blok memakai
   18 segmen; `pivotIndex [9, 10]` cocok dengan 18 segmen (I′ indeks 9, H′ indeks 10).
   Tiling 1–22 tanpa tumpang-tindih terverifikasi pada 18 segmen itu. Bila parent
   menemukan segmen ke-19 yang dimaksud, beri tahu — jangan tambahkan tanpa sumber.
4. **Status TIDAK berubah:** pusat Cuypers 10–11 tetap TERVALIDASI atribusi (AnIsl 35);
   varian AyahGuide tetap DRAF (konfirmasi R8 memperkuat kecocokan skemanya dengan
   halaman AyahGuide, BUKAN menaikkan statusnya — sumbernya tetap tadabbur anonim).
   `RING_FOR_SURAH[85]` tetap `"buruj"`.
