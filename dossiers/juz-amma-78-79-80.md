# Dossier — Gelombang Minggu 2: QS 78 an-Naba', QS 79 an-Nazi'at, QS 80 'Abasa

Tanggal: 2026-12-01. Status: **SELESAI — 3 model DRAF masuk prototipe (45 → 48 model).**
Prototipe: `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` (3447 → 3548 baris).
Backup pra-edit: `index-backup-pre-787980.html` (di direktori yang sama).
Data model (sumber kebenaran): `hidden_files/models_78_79_80.py`.
Skrip apply: `hidden_files/apply_787980.py`. Harness: `hidden_files/verify_787980.js`.
Render check: `hidden_files/render_787980.js` (jsdom, di `/tmp/jsdomtest`).

## 1. Ringkasan hasil

Ketiga surah mendapat **model Heavenly Order sebagai DRAF** (bukan sekadar lapisan munasabah),
karena HO menyediakan skema cincin/cermin lengkap dengan rentang ayat eksak yang terverifikasi
dari data aplikasinya. Menurut ambang §9 (K4), HO saja tidak cukup untuk TERVALIDASI — ketiganya
tetap DRAF. Bingkai klasik al-Biqa'i dan al-Suyuti yang dibaca langsung dicatat di tiap `modelNote`
sebagai saksi, tanpa digabung menjadi hibrida.

| Surah | Model masuk | Bentuk | Pusat | Segmen |
|---|---|---|---|---|
| 78 an-Naba' | `naba` — cincin HO | ABC/B′A′ | C 17–20 (Hari Pemisahan), `pivotIndex: 2` | 5 |
| 79 an-Nazi'at | `naziat` — cermin HO | AB/B′A′ | tanpa poros, `pivotIndex: -1` | 4 |
| 80 'Abasa | `abasa` — cincin HO | ABC/C′B′A′ | pasangan C/C′ 17–32, `pivotPair: [2,3]` | 6 |

## 2. Sumber primer yang dibaca langsung

### 2.1 Klasik

**al-Biqa'i, *Nazm al-Durar*, j. 21 (juz 30)** — archive.org item
`NathmDurarFiTanasubAlayatWaSuwar`, file `ndrr21_text.pdf`; OCR tersimpan persisten di
`hidden_files/biqa-i-nazm-durar-j21-ocr.txt`.

- **QS 78 — maqsud**: menetapkan Hari Kiamat yang mereka ingkari, dari kuasa Sang Pencipta.
  Kaitan dari QS 77 (al-Mursalat): ditutup dengan pendustaan terhadap *yawm al-fasl*, wail
  berulang, dan "jika mereka kufur terhadap Al-Qur'an ini, mereka tidak akan beriman sesudahnya
  terhadap apa pun" → QS 78 dibuka dengan pertanyaan/perselisihan mereka tentangnya.
  **Bingkai penutup (terverifikasi)**: «فرجع آخرها على أولها» — akhir surah kembali kepada
  awalnya (78:40 → 78:1–3).
- **QS 79 — maqsud**: sumpah atas kebangkitan manusia (*bi-l-iqsām ʿalā baʿth al-anām*);
  gambaran jiwa-jiwa oleh para malaikat mulia; lalu Fir'aun dengan Musa.
  **Bingkai penutup (terverifikasi)**: «فرجع آخرها بالقيامة على أولها، واتصلت بأول ما بعدها...
  فسبحان من جعله متعانق المقاطع والمطالع والمراجع» — akhir surah kembali dengan Kiamat kepada
  awalnya dan bersambung dengan awal surah sesudahnya.
  Transisi dalam-surah: «ولما ذكر الصيحة الأولى، أتبعها الثانية» (6→7);
  «ولما ذكر ما دل على البعث، أتبعه ما يكون عن البعث» (27–33 → 34+).
- **QS 80 — maqsud**: menjelaskan «إنما أنت منذر من يخشاها» (79:45): tujuan terbesar
  menyucikan orang yang mau takut, dengan menakut-nakuti mereka akan Kiamat yang dalil kuasanya
  ialah permulaan penciptaan manusia dan permulaan (serta pengulangan) makanannya; surah ini juga
  bernama al-Ṣākhkhah.
  **Bingkai penutup (terverifikasi)**: «فقد عاد آخرها على أولها فيمن يستحق الإعراض عنه ومن يستحق
  الإقبال عليه» — akhir surah kembali kepada awalnya tentang siapa yang berhak diacuhkan dan
  siapa yang berhak didekati (80:38–42 ↔ 80:1–10). Transisi: «ولما ذكر ما في الصنع في الطعام...»
  (24–32 → 33).
- **Kaitan QS 80→81 (terverifikasi)**: «لما ختمت سورة عبس بوعيد الكفرة الفجرة بيوم الصاخة
  لجحودهم بما لهذا القرآن من التذكرة، ابتدئت هذه بإتمام ذلك، فصور ذلك اليوم بما يكون فيه من
  الأمور الهائلة من عالم الملك والملكوت».

**al-Suyuti, *Marasid al-Matali'*** — edisi Shurbaji dalam *Majallat al-Ahmadiyya* no. 4
(archive.org item `lis_ak33`, file `lis_ak3314_djvu.txt`); nomor halaman dari edisi
Dar al-Minhaj (ed. al-'Askar, 1426 H, 85 hlm.) via quranpedia.app (buku b38158).

- **QS 78 (hlm. 77)**: akhir «إنا أنذرناكم عذابا قريبا» (40) ADALAH an-naba' al-ʿaẓīm itu sendiri,
  yang didekatkan oleh «كلا سيعلمون» (4–5); huruf *sīn* menunjukkan dekatnya waktu. Bingkai 4–5 ↔ 40.
- **QS 79 (hlm. 78)**: entri TIDAK terbaca andal dari OCR scan ini (hanya fragmen acak tentang
  al-rājifah/al-ṭāmmah) — **tidak dikutip** di mana pun; dicatat sebagai butuh cetakan Dar al-Minhaj.
- **QS 80 (hlm. 78)**: dibuka dengan *ʿabasa* (ay. 1) — "sifat wajah" — ditutup dengan sifat
  wajah-wajah: «وجوه يومئذ مسفرة ضاحكة مستبشرة» (38–39). Bingkai 1 ↔ 38–39.

### 2.2 Modern

- **Farrin 2014** (PDF pengguna, `~/workspace/user/files/Structure_and_Quranic_Interpretation...pdf`):
  Appendix A HANYA memuat Bab 2, 3, 12, 13, 50, 51, 52, 53, 56 — **tidak ada model cincin
  QS 78/79/80**. Appendix B (Chapter Pairs, terverifikasi dari teks): **77–78** — keduanya
  tentang Hari Pemisahan; "78:17, toward the center of Chapter 78"; kontras 77:27 ↔ 78:20, 24–25;
  balasan 77:41–44 ↔ 78:31–36. **79–80** — bergabung ke arah tengah dan akhir: penciptaan
  79:28–32 ↔ 80:18–22; rezeki + Hari Kiamat 79:33–35 ↔ 80:32–34; Musa/Fir'aun 79:17–25
  mengantisipasi Nabi dan si kaya Quraisy 80:5–7.
- **Neuwirth / Corpus Coranicum** (corpuscoranicum.de, dibaca langsung):
  QS 78, 79, 80 adalah Kelompok IIIa Makkiyah awal (bersama 53, 74, 75, 77).
  - QS 78 ("Aufbau und Inhalt", mengutip Neuwirth *Frühmekkanische Suren* 2011, hlm. 465):
    tripartit I 1–5 / II 6–16 / III 17–40 (Gesätze 3–7); alternatif dua bagian 1–16 / 17–36;
    antitese 21–36 dalam tiga Gesätze (21–26, 27–30, 31–36); **ay. 37–40 dipandang sisipan
    kemudian (Einschub)** — surah semula berakhir di 31–36; ay. 40 memperjelas "berita besar"
    pembuka sebagai "peringatan azab yang dekat".
  - QS 79: tripartit I 1–14 / II 15–33 / III 34–46.
  - QS 80: tripartit I 1–16 / II 17–32 / III 33–42.
- **Hamdi Putra Ahmad, "Thematic and Structural Unity of Q 79 (al-Nāziʿāt)", *QiST* 4/1 (2025)**,
  DOI 10.23917/qist.v4i1.6698 (PDF dibaca langsung): tripartit Neuwirth 1–14 / 15–32 / 34–46
  (ay. 33 dipandang Neuwirth sebagai tambahan kemudian); Robinson (*Discovering the Qur'an*,
  2003) sepakat tetapi memasukkan ay. 33; Alharthi (2019) enam proporsi berpusat pada Kebangkitan
  (dikutip-sekunder, tidak dibaca langsung).
- **Heavenly Order** (heavenlyorder.app + Substack; skema dibaca dari bundle JS aplikasi):
  - QS 78 cincin A 1–5 / B 6–16 / C 17–20 / B′ 21–36 / A′ 37–40 ("Author's own analysis";
    Substack `heavenlyorder.substack.com/p/surat-an-naba` + `/surah/78`). Cincin-mini di dalam B
    (bumi-gunung ↔ langit-matahari; pasangan ↔ malam-siang; tidur tanpa pasangan sebagai pusat)
    dideskripsikan TANPA rentang ayat — **tidak dimasukkan sebagai model**.
  - QS 79 cermin A 1–14 / B 15–26 / B′ 27–33 / A′ 34–46 (`/surah/79`, view `naziat_mirror`).
  - QS 80 cincin A 1–10 / B 11–16 / C 17–23 / C′ 24–32 / B′ 33–37 / A′ 38–42 (`/surah/80`).
    Batas-batasnya identik dengan 6 tahap Quran Architecture dan tiga Hauptteile Neuwirth
    (I = A+B, II = C+C′, III = B′+A′).
- **Quran Architecture** (quranarchitecture.com, dibaca langsung): QS 78 enam tahap linear
  1–5 / 6–16 / 17–20 / 21–30 / 31–36 / 37–40. QS 79 tujuh tahap 1–5 / 6–14 / 15–26 / 27–33 /
  34–36 / 37–41 / 42–46; "threads"-nya menegaskan rangkaian ṭaghā/kubrā yang berbalik
  "menghubungkan bagian-bagian tanpa memaksakan simetri pada keseluruhan surah". QS 80 enam tahap
  1–10 / 11–16 / 17–23 / 24–32 / 33–37 / 38–42 (batas SAMA PERSIS dengan cincin HO); threads-nya
  memperingatkan kaitan wajah pembuka dan wajah penutup "tanpa menyamakan pelakunya".
- **AyahGuide** (ayahguide.com/surahs/an-naba, /an-naziat, /abasa): TIDAK ada skema cincin untuk
  ketiganya. QS 78: "ayat di jantung surah" 78:40. QS 79: "ayat di jantung surah" 79:40–41.
  QS 80: tiga wilayah 1–16 / 17–32 / 33–42 (sama dengan Neuwirth I/II/III); dua *kallā*
  (11, 23) dicatat sebagai irama struktural; tanpa klaim cincin.

### 2.3 Hasil negatif (terverifikasi)

- **Cuypers, *A Qur'anic Apocalypse* (2018) TIDAK membahas QS 78–80** — buku itu hanya
  membahas QS 81–114 ("the thirty-three last sūrahs"); ToC terverifikasi dari sampel Lockwood.
  Tidak ditemukan artikel Cuypers tentang QS 78–80. Tidak ada klaim apa pun dari buku itu di sini.
- **Farrin**: tidak ada model cincin QS 78/79/80 di Appendix A (lihat §2.2).

## 3. Yang dimasukkan ke prototipe

Tiga model `naba`, `naziat`, `abasa` disisipkan sesudah `layl` di `RING_MODELS` (baris ~2801);
`MODEL_NAMES` + `RING_FOR_SURAH` (78/79/80) ditambah; 3 tombol disisipkan sebelum tombol `takwir`
(urutan kanonik); kunci i18n `btnNaba/btnNaziat/btnAbasa` ditambah ke ketiga dict (ID/EN/AR);
hitungan 45 → 48 diperbarui di 16 tempat (HTML statis + ketiga dict), termasuk klausa "terbaru"
pada `stat1` yang kini menyebut batch QS 78–80; tabel validasi ter-generate otomatis (48 baris).

Struktur tiap model (tema + terjemahan + catatan per segmen, trilingual ID/EN/AR):

- **naba** (5 seg): A 1–5 ↔ A′ 37–40; B 6–16 ↔ B′ 21–36; C 17–20 pusat (`pair:"D"`).
  Catatan jujur di modelNote: ay. 37–40 dipandang Neuwirth sebagai Einschub (bingkai luar cincin
  bergantung pada ayat-ayat itu); cincin-mini B tidak dimasukkan (tanpa rentang ayat).
- **naziat** (4 seg): A 1–14 ↔ A′ 34–46; B 15–26 ↔ B′ 27–33; tanpa poros (`pivotIndex: -1`,
  preseden `inshiqaq`). Catatan bentuk ditegaskan di modelNote: ini CERMIN, bukan cincin berpusat.
  Ay. 33 diperselisihkan (Neuwirth: tambahan kemudian; Robinson: bagian surah). Entri Suyuti
  QS 79 tidak terbaca — tidak dikutip.
- **abasa** (6 seg): A 1–10 ↔ A′ 38–42; B 11–16 ↔ B′ 33–37; C 17–23 ↔ C′ 24–32
  (`pair:"C"` untuk keduanya, preseden Kahf D/D′; `pivotPair: [2,3]`, preseden Qari'ah).
  Catatan jujur: klaim cermin hanya dari HO; Quran Architecture dengan batas yang sama justru
  tidak mengklaim simetri.

Teks Arab: 15/15 ayat pertama segmen **byte-identik dengan Tanzil v1.1**
(`hidden_files/tanzil/quran-uthmani-txt2.txt`), basmalah dihilangkan untuk ay. 1 (preseden Seksi I).
Terjemahan ID/EN tiap segmen ditulis mengikuti Kemenag 2019 / Saheeh International dan
**masih DRAF** untuk verifikasi akhir ke cetakan resmi (tidak ada berkas teks Kemenag 2019 /
Saheeh International di workspace — dicatat di tiap modelNote).

## 4. Verifikasi (semua lolos)

1. `node --check` pada blok `<script>` utuh — OK.
2. Harness `verify_787980.js` — **35/35 PASS**: 48 model; 45 model lama byte-identik dengan
   backup; tiling penuh tanpa celah/tumpang-tindih per surah (78: 1–40; 79: 1–46; 80: 1–42);
   cermin involusi; pivot valid (2 / −1 / [2,3]); semua field theme/trans/note/title/source/
   modelNote terisi ID/EN/AR; `mapStatus` dihilangkan (default DRAF); `RING_FOR_SURAH` benar;
   hitungan `<b>48</b>`; tidak ada sisa hitungan 45; tombol + kunci i18n + MODEL_NAMES ada;
   Arab 15/15 byte-identik Tanzil.
3. Render check `render_787980.js` (jsdom, `switchModel()` dipanggil langsung) — **semua PASS**:
   naba 5 baris/1 pivot, naziat 4 baris/0 pivot, abasa 6 baris/2 pivot; judul cermin benar;
   tombol `aria-pressed` benar; takwir/kahf/layl tetap me-render seperti sebelum edit
   (takwir 3 baris, layl 9 baris — sub-segmen, terverifikasi identik dengan backup);
   tabel validasi 48 baris; tanpa error JS saat load.

## 5. Catatan metode & insiden

- **`artifact.edit` tidak tersedia** di subagent ini (namespace hanya mengembalikan
  restore/share/unshare). Sesuai preseden Seksi I (terdokumentasi di
  `hidden_files/juz-amma-seksi-1-cuypers.md`), edit diterapkan langsung ke `index.html` via
  skrip Python bera-assertion dengan backup — `index.html` adalah sumber (bukan di bawah
  `.space-build/`), dan tidak ada build yang dijalankan. Penyimpangan ini dicatat untuk parent.
- **Insiden urutan diakritik Arab & perbaikan**: teks Arab awal diketik tangan — 11 dari 15
  nilai `ar` berbeda byte dari Tanzil hanya karena urutan syaddah–harakat (ketikan: harakat lalu
  syaddah; Tanzil: syaddah lalu harakat) dan alif-maddah precomposed (U+0622) vs Tanzil
  (U+0627 + U+0653). Perbaikan dilakukan dengan mengganti ke-15 nilai `ar` langsung dari berkas
  Tanzil. **Pelajaran**: jangan pernah memakai posisi akhir string dari AST Python untuk teks
  Arab — `end_col_offset` AST dihitung dalam byte UTF-8 sehingga meleset untuk string Arab dan
  skrip perbaikan pertama sempat memakan koma penutup 15 baris `ar` (file data sempat rusak,
  `TypeError: seg() missing 1 required positional argument`); diperbaiki baris-per-baris
  (3 baris ay. 1: buang basmalah + kembalikan koma; 12 baris lain: kembalikan koma) lalu
  divalidasi 15/15 byte-identik sebelum apply ulang. `index.html` tidak pernah rusak —
  kerusakan hanya di file data, dan apply ulang dilakukan dari backup pra-edit.
- Format tombol sebenarnya memakai `type="button" ... aria-pressed="false"` (bukan `class="mb"`)
  — anchor skrip apply sempat salah dan diperbaiki dari baris takwir yang sebenarnya
  ("berpusat, sumpah 15–18").

## 6. Butir terbuka

1. Entri al-Suyuti, *Marasid al-Matali'*, atas QS 79 belum terbaca andal — perlu cetakan
   Dar al-Minhaj (hlm. 78) atau sumber lain.
2. Cincin-mini HO di dalam QS 78 segmen B belum punya rentang ayat — tidak dimasukkan;
   perlu teks HO yang lebih lengkap bila ingin dimodelkan.
3. Terjemahan ID/EN 15 segmen masih DRAF — verifikasi akhir ke cetakan Kemenag 2019 /
   Saheeh International.
4. QS 69: nomor halaman cetak MIDÉO belum terverifikasi (masalah lama, bukan dari batch ini).

## 7. Rekomendasi untuk pengguna

**Tidak ada keputusan status yang diperlukan sekarang** — ketiga model masuk sebagai DRAF sesuai
ambang §9, dan tidak ada yang diusulkan naik ke TERVALIDASI. Satu keputusan yang mungkin
dipertimbangkan di putaran berikut (bukan mendesak): apakah pandangan Neuwirth bahwa QS 78:37–40
adalah sisipan kemudian (Einschub) harus dikualifikasi lebih kuat pada model An-Naba' — misalnya
menurunkan bingkai luar A/A′ ke catatan "bergantung pada ayat yang diperselisihkan" — atau
dibiarkan seperti sekarang (sudah dicatat jujur di catatan segmen A′ dan modelNote).
