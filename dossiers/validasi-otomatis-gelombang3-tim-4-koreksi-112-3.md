# Validasi Otomatis Gelombang 3 — Tim 4: Koreksi Terjemahan 112:3a/3b (+112:4) pada `ikhlas` / `ikhlasHO`

**Tanggal riset:** 2026-12-01 (PST). **Status laporan:** proposal-only (DIAJUKAN, belum disetujui pengguna).
**Tugas:** tindak lanjut terpisah dari §9A butir 123 — "segmen live `ikhlas`/`ikhlasHO` 112:3a/3b masih memakai wording lama 'Dia tiada beranak' — perlu koreksi terpisah" (lihat `hidden_files/penerapan-117-127-2026-12-01.md` baris 61).
**Disiplin:** laporan riset saja. Prototipe TIDAK diedit, status model TIDAK diubah, TANPA push GitHub, TANPA email, TANPA Agent37, TANPA menyentuh kerja main chat.
**Salinan live (READ-ONLY):** `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` (8.706 baris; dibaca, tidak diubah).

## Ringkasan eksekutif

1. **Temuan inti terkonfirmasi:** wording lama Redaksi A 2002 `"Dia tiada beranak"` masih ada tepat **2×** di live — keduanya pada `trans.id` segmen 112:3a, satu di `ikhlas` (baris 7211) dan satu di `ikhlasHO` (baris 7345). Tidak ada kemunculan lain di luar kedua model itu.
2. **112:4 ikut perlu dikoreksi:** `"dan tidak ada seorangpun yang setara dengan Dia"` masih ada **3×** terkait 112:4 pada kedua model — `ikhlas` 112:4 (baris 7255), `ikhlasHO` 4a (baris 7389), `ikhlasHO` 4b (baris 7411, glosa kata `'seorangpun'`). Semuanya wording Redaksi A; Kemenag 2019 memakai `"sesuatu pun"`.
3. **Verifikasi ulang Kemenag 2019 (digital) BERHASIL dari situs resmi Bimas Kemenag** — `https://bimasislam.kemenag.go.id/en/al-quran/al-ikhlas`, diakses 2026-12-01 23:15 PST (2026-12-02 07:15 UTC): 112:3 = **"Dia tidak beranak dan tidak pula diperanakkan"**; 112:4 = **"serta tidak ada sesuatu pun yang setara dengan-Nya."** (lanjutan kalimat ay. 3). Cocok dengan preseden `ikhlasCuypers` (butir 123) — tidak ada perubahan atas preseden itu.
4. **Pemecahan 3a/3b TERVERIFIKASI benar:** 3a `"Dia tidak beranak"` + 3b `"dan tidak pula diperanakkan"` digabung dengan satu spasi menghasilkan persis kalimat Kemenag 2019 ay. 3; belahan Arabnya tepat di batas klausa *lam yalid* / *wa-lam yūlad*. **Tidak ada perubahan rentang segmen / `pivotIndex` / `pivotPair`.**
5. **EN (Saheeh International) dan AR (Tanzil) live pada kedua model SUDAH BENAR — tidak ada penggantian EN/AR.** EN 112:3a/3b/4 adalah kutipan/fragmen Saheeh yang tepat (dengan dua catatan kejujuran kecil, §3.3–§3.4); seluruh Arab segmen byte-identik Tanzil (terverifikasi programatik, §3.5).
6. **Usulan putusan bernomor sementara 130** (§5 di bawah): koreksi 5 string ID (Bagian A) + 6 penambahan dokumentasi `modelNote` yang dianjurkan (Bagian B, opsional). `ikhlas`/`ikhlasHO` **tetap DRAF** (§9A 108–109); bukan perubahan status.
7. **Temuan di luar cakupan (§6.2):** terjemahan ID 112:2 pada ketiga model QS 112 masih wording Redaksi A 2002 (`"Allah adalah Tuhan yang bergantung kepada-Nya segala sesuatu"`; Kemenag 2019: `"Allah tempat meminta segala sesuatu."`) — TIDAK masuk usulan 130; diusulkan putusan terpisah.

---

## §1 — Ekstraksi live (read-only)

### §1.1 Lokasi blok

| Model | Blok (baris) | `mapStatus` | Pusat | Segmen |
|---|---|---|---|---|
| `ikhlas` (MODEL UTAMA Varian 2) | 7136–7266 | `"draft"` | `pivotIndex: 2` (poros tunggal C = 112:3a) | A 112:1 / B 112:2 / C 112:3a / B′ 112:3b / A′ 112:4 |
| `ikhlasHO` (Varian 1) | 7267–7422 | `"draft"` | `pivotPair: [2, 3]` (pasangan pusat C/C′ = 3a↔3b) | A 112:1 / B 112:2 / C 112:3a / C′ 112:3b / B′ 112:4a / A′ 112:4b |
| `ikhlasCuypers` (preseden, sudah dikoreksi) | 7423–7531 | `"draft"` | `pivotIndex: -1` (paralel, tanpa poros) | A 112:1 / B 112:2 / A′ 112:3 / B′ 112:4 |

`RING_FOR_SURAH[112]` tetap `"ikhlas"` (baris 8508). Hero tetap 118 model — usulan ini tidak menambah model.

### §1.2 Segmen 112:3a/3b dan 112:4 pada `ikhlas` — wording lengkap

| Segmen | Baris | Field | Wording live |
|---|---|---|---|
| 112:3a (C, poros) | 7205 | theme.id | `POROS: lam yalid — Dia tidak beranak` (sudah "tidak" — TIDAK diubah) |
| 112:3a | 7209 | ar | `لَمْ يَلِدْ` |
| 112:3a | **7211** | **trans.id** | **`'Dia tiada beranak' (112:3a) — poros cincin: penafian kelahiran menafikan segala sekutu dan pewaris.`** ⬅ KOREKSI |
| 112:3a | 7212 | trans.en | `'He neither begets' (112:3a) — the pivot of the ring: negating birth negates every partner and heir.` (sudah benar — §3.1) |
| 112:3b (B′) | 7233 | trans.id | `'dan tidak pula diperanakkan' (112:3b).` (sudah Kemenag 2019 — TIDAK diubah) |
| 112:3b | 7234 | trans.en | `'nor is [He] born' (112:3b).` (Saheeh + sisipan kurung — TIDAK diubah, §3.3) |
| 112:3b | 7231 | ar | `وَلَمْ يُولَدْ` |
| 112:4 (A′) | 7249 | theme.id | `Penutup: tiada yang setara — kufuwan aḥad` (label tema lab, bukan kutipan terjemahan — TIDAK diubah, §6.3) |
| 112:4 | 7253 | ar | `وَلَمْ يَكُن لَّهُۥ كُفُوًا أَحَدٌۢ` |
| 112:4 | **7255** | **trans.id** | **`'dan tidak ada seorangpun yang setara dengan Dia' (112:4).`** ⬅ KOREKSI |
| 112:4 | 7256 | trans.en | `'Nor is there to Him any equivalent' (112:4).` (Saheeh persis — TIDAK diubah) |

Catatan: `trans.ar` pada semua segmen kedua model kosong (`""`) — konsisten dengan `ikhlasCuypers` (terjemahan AR tidak dipakai pada segmen; AR model adalah draf tim di judul/sumber/catatan/tema).

### §1.3 Segmen 112:3a/3b dan 112:4a/4b pada `ikhlasHO` — wording lengkap

| Segmen | Baris | Field | Wording live |
|---|---|---|---|
| 112:3a (C) | 7339 | theme.id | `Pasangan pusat (1): lam yalid` |
| 112:3a | 7343 | ar | `لَمْ يَلِدْ` |
| 112:3a | **7345** | **trans.id** | **`'Dia tiada beranak' (112:3a).`** ⬅ KOREKSI |
| 112:3a | 7346 | trans.en | `'He neither begets' (112:3a).` (sudah benar — §3.1) |
| 112:3a | 7350 | note.id | `Sisi pertama pasangan pusat C/C′: Allah tidak beranak — dijawab C′ (tidak diperanakkan). …` (sudah "tidak" — TIDAK diubah) |
| 112:3b (C′) | 7367 | trans.id | `'dan tidak pula diperanakkan' (112:3b).` (sudah Kemenag 2019 — TIDAK diubah) |
| 112:3b | 7368 | trans.en | `'nor is [He] born' (112:3b).` (sama seperti `ikhlas` — TIDAK diubah, §3.3) |
| 112:3b | 7365 | ar | `وَلَمْ يُولَدْ` |
| 112:4a (B′) | 7387 | ar | `وَلَمْ يَكُن لَّهُۥ كُفُوًا` |
| 112:4a | **7389** | **trans.id** | **`'dan tidak ada seorangpun yang setara dengan Dia' — klausa pertama ay. 4 (4a).`** ⬅ KOREKSI |
| 112:4a | 7390 | trans.en | `'Nor is there to Him any equivalent' — first clause of verse 4 (4a).` (kalimat Saheeh utuh dikutip pada 4a — TIDAK diubah, §3.4) |
| 112:4b (A′) | 7409 | ar | `أَحَدٌۢ` |
| 112:4b | **7411** | **trans.id** | **`'seorangpun' — kata penutup ay. 4 (4b).`** ⬅ KOREKSI |
| 112:4b | 7412 | trans.en | `'any one' — the closing word of verse 4 (4b).` (glosa literal *aḥad*, bukan kutipan Saheeh — TIDAK diubah, §3.4) |

### §1.4 Pemecahan ay. 3 menjadi 3a/3b (kedua model)

- **Arab:** 112:3 Tanzil `لَمْ يَلِدْ وَلَمْ يُولَدْ` dibelah tepat di batas klausa: 3a = `لَمْ يَلِدْ` (*lam yalid*), 3b = `وَلَمْ يُولَدْ` (*wa-lam yūlad*). Sama pada kedua model.
- **ID:** 3a = `"Dia tidak beranak"` (setelah koreksi), 3b = `"dan tidak pula diperanakkan"`. Gabungan 3a + " " + 3b = `"Dia tidak beranak dan tidak pula diperanakkan"` = persis kalimat Kemenag 2019 ay. 3 (§2). Pemecahan ini **benar dan dipertahankan**; Kemenag 2019 sendiri tidak memberi label 3a/3b (itu belahan struktural lab), tetapi belahan lab mereproduksi kalimat Kemenag tanpa sisa.
- **EN:** 3a = `"He neither begets"`, 3b = `"nor is [He] born"`; gabungan = `"He neither begets nor is [He] born"` — Saheeh dengan satu sisipan kurung siku (§3.3).
- **Pemecahan ay. 4 hanya ada di `ikhlasHO`:** 4a = `وَلَمْ يَكُن لَّهُۥ كُفُوًا` ("dan tidak ada … yang setara"), 4b = `أَحَدٌۢ` (kata penutup). Belahan ini **tidak diubah** — hanya wording terjemahannya yang dikoreksi (§4). Keterbatasan belahan 4a/4b terhadap edisi terkunci dicatat jujur di §3.4.

### §1.5 Apakah `"Dia tiada beranak"` muncul di luar kedua model itu? — TIDAK

Pencarian seluruh berkas (8.706 baris):

| Pola | Jumlah | Lokasi |
|---|---|---|
| `tiada beranak` | **2×** | L7211 (`ikhlas` 3a trans.id), L7345 (`ikhlasHO` 3a trans.id) — hanya itu |
| `seorangpun` (terkait 112:4) | **3×** | L7255 (`ikhlas` 112:4), L7389 (`ikhlasHO` 4a), L7411 (`ikhlasHO` 4b) |
| `seorangpun` (lain) | 1× | L7953 — QS 15 (tamu-tamu Ibrahim), tidak terkait QS 112 |
| `tidak beranak` | 4× | L3592/3594 — tema + trans **QS 72:3** ("Dia tidak beristri dan tidak beranak") — ayat lain, sudah "tidak", TIDAK diubah; L7205 tema `ikhlas` 3a ("Dia tidak beranak") — sudah benar; L7350 note `ikhlasHO` 3a ("Allah tidak beranak") — sudah benar; L7492/7498 — `ikhlasCuypers`, sudah dikoreksi gelombang 2 |
| `112:3` / `112:4` (semua kemunculan) | 21× / 22× | **Semuanya** di dalam blok `ikhlas`/`ikhlasHO`/`ikhlasCuypers` (baris 7150–7521); tidak ada kutipan terjemahan 112:3/112:4 di model lain. Kutipan Arab QS 112 pada kaitan Gharnathi 111→112 (baris 988) hanya Arab, tanpa terjemahan ID/EN — di luar cakupan tugas ini. |

---

## §2 — Verifikasi ulang terhadap Kemenag 2019 (digital)

### §2.1 Sumber

- **Situs resmi Bimas Islam, Direktorat Jenderal Bimbingan Masyarakat Islam, Kementerian Agama RI:** `https://bimasislam.kemenag.go.id/en/al-quran/al-ikhlas` (halaman "Al-Ikhlas — Al-Qur'an — Bimas Islam").
- **Tanggal akses:** 2026-12-01 23:15 PST (2026-12-02 07:15 UTC; halaman dibaca langsung via fetch teks, bukan hanya cuplikan mesin pencari).
- **Tidak perlu sumber pengganti:** situs Bimas dapat diakses penuh. Quran.com resource 33 (Redaksi A) dan AlQuranCloud TIDAK dipakai — sesuai disiplin lab.

### §2.2 Teks Kemenag 2019 QS 112:1–4 menurut Bimas (verbatim dari halaman)

| Ayat | Arab (halaman Bimas; rasm imla'i situs, bukan Tanzil) | Transliterasi | **Terjemahan ID (Kemenag 2019)** |
|---|---|---|---|
| 112:1 | قُلْ هُوَ اللّٰهُ اَحَدٌۚ | Qul huwallāhu aḥad(un). | Katakanlah (Nabi Muhammad), "Dialah Allah Yang Maha Esa. |
| 112:2 | اَللّٰهُ الصَّمَدُۚ | Allāhuṣ-ṣamad(u). | Allah tempat meminta segala sesuatu. |
| 112:3 | لَمْ يَلِدْ وَلَمْ يُوْلَدْۙ | Lam yalid wa lam yūlad. | **Dia tidak beranak dan tidak pula diperanakkan** |
| 112:4 | وَلَمْ يَكُنْ لَّهٗ كُفُوًا اَحَدٌ ࣖ | Wa lam yakul lahū kufuwan aḥad(un). | **serta tidak ada sesuatu pun yang setara dengan-Nya."** |

Catatan baca halaman: keempat ayat dirender sebagai **satu kutipan bersambung** — ay. 1 membuka tanda kutip, ay. 3 tanpa tanda baca akhir, ay. 4 diawali `"serta … dengan-Nya."` lalu menutup kutip. Saksi kedua yang independen (kutipan teks Kemenag yang sama pada tesis IAINU Kebumen dan Gramedia) memuat pembagian ayat yang identik: "3. Dia tidak beranak dan tidak pula diperanakkan / 4. Serta tidak ada sesuatu pun yang setara dengan-Nya."

### §2.3 Perbandingan dengan preseden `ikhlasCuypers` (butir 123) — COCOK

| Ayat | Preseden `ikhlasCuypers` (live, L7498/L7520) | Bimas 2026-12-01 | Putusan |
|---|---|---|---|
| 112:3 | `'Dia tidak beranak dan tidak pula diperanakkan'` | `Dia tidak beranak dan tidak pula diperanakkan` | **Cocok persis.** Preseden tidak berubah. |
| 112:4 | `'Dan tidak ada sesuatu pun yang setara dengan Dia'` | `serta tidak ada sesuatu pun yang setara dengan-Nya.` | **Cocok secara substansi.** Perbedaan hanya normalisasi kutipan mandiri (lihat §2.4). |

### §2.4 Normalisasi "serta … dengan-Nya" → "Dan … dengan Dia" (dipertahankan dari preseden)

Bimas merender ay. 4 sebagai lanjutan kalimat ay. 3 (`"serta … dengan-Nya"`). Preseden gelombang 2 menormalisasi ay. 4 mandiri menjadi `"Dan tidak ada sesuatu pun yang setara dengan Dia"` — `"serta"`→`"Dan"`, `"-Nya"`→`"Dia"`, huruf kapital di awal. Usulan 130 **mempertahankan normalisasi preseden** dengan alasan:

1. Konsisten dengan `ikhlasCuypers` (satu-satunya model QS 112 yang sudah dikoreksi) — ketiga model QS 112 harus memakai wording ay. 4 yang sama.
2. Konsisten dengan konvensi lab pada 112:1: lab merender `"Katakanlah: Dialah Allah, Yang Maha Esa"` — menghilangkan `"(Nabi Muhammad)"` dan koma dari teks Bimas — dan konvensi itu sudah diterima pada preseden (tidak dipersoalkan gelombang 2).
3. Substansi yang diverifikasi Bimas — `"tidak ada sesuatu pun yang setara"` (bukan `"seorang pun"`) — tersampaikan penuh dalam normalisasi preseden.

### §2.5 Yang dikoreksi vs yang sudah benar (ID)

- **112:3a — DIKOREKSI:** `"Dia tiada beranak"` → `"Dia tidak beranak"`. Kata `"tiada"` adalah wording Redaksi A 2002 (bukti: naskah tafsir lama yang mengutip Redaksi A memuat verbatim `"Dia tiada beranak dan tidak pula diperanakkan, Dan tidak ada seorangpun yang setara dengan Dia"` — persis gabungan wording lama live). Kemenag 2019 memakai `"tidak"`.
- **112:3b — SUDAH BENAR:** `"dan tidak pula diperanakkan"` sudah persis paruh kedua kalimat Kemenag 2019. Tidak diubah.
- **112:4 / 4a — DIKOREKSI:** `"dan tidak ada seorangpun yang setara dengan Dia"` → `"Dan tidak ada sesuatu pun yang setara dengan Dia"`. Dua perubahan: `"seorangpun"`→`"sesuatu pun"` (Kemenag 2019; `"seorang pun"` adalah Redaksi A) dan kapitalisasi `"dan"`→`"Dan"` mengikuti preseden kutipan mandiri.
- **112:4b — DIKOREKSI (glosa kata):** `'seorangpun'` → `'sesuatu pun'`. Alasan: Kemenag 2019 merender *kufuwan aḥad* (ay. 4) sebagai `"sesuatu pun yang setara"` — kata *aḥad* pada ayat ini diserap ke dalam `"sesuatu pun"`, bukan `"seorang pun"`. Glosa mandiri 4b yang selaras dengan Kemenag 2019 adalah `"sesuatu pun"`. Ini satu-satunya butir penggantian yang bersifat penafsiran glosa (bukan kutipan kalimat langsung) — dicatat eksplisit agar koordinator/pengguna dapat menilai (§4, butir A5).
- **112:1 — TIDAK DIUBAH (konvensi lab):** lab menghilangkan `"(Nabi Muhammad)"` — sama pada ketiga model termasuk preseden; bukan bagian usulan ini.
- **112:2 — TIDAK DIUBAH DALAM USULAN INI (temuan di luar cakupan, §6.2).**

---

## §3 — Verifikasi EN (Saheeh International) dan AR (Tanzil lab)

### §3.1 EN 112:3a/3b — SUDAH BENAR

Saheeh International 112:3 (terverifikasi dari 3 sumber independen yang saling cocok — legacy.quran.com 112/1-4 berlabel "Sahih International", QuranEnc `english_saheeh`, dan Wikipedia "Al-Ikhlas" yang mengutip Saheeh 1997): **"He neither begets nor is born,"**

| Segmen | EN live | Verdict |
|---|---|---|
| 3a (`ikhlas` L7212; `ikhlasHO` L7346) | `'He neither begets'` | ✅ Paruh pertama kalimat Saheeh, verbatim. Tidak diubah. |
| 3b (`ikhlas` L7234; `ikhlasHO` L7368) | `'nor is [He] born'` | ✅ Kata-kata Saheeh persis (`"nor is born"`); `"[He]"` sisipan editorial lab — lihat §3.3. Tidak diubah. |
| Gabungan 3a+3b | `He neither begets nor is [He] born` | ✅ Saheeh + satu sisipan kurung yang ditandai jujur. |

### §3.2 EN 112:4 — SUDAH BENAR (dengan keterbatasan belahan 4a/4b, §3.4)

Saheeh International 112:4: **"Nor is there to Him any equivalent."** — terverifikasi dari sumber yang sama (§3.1).

| Segmen | EN live | Verdict |
|---|---|---|
| 112:4 (`ikhlas` L7256) | `'Nor is there to Him any equivalent'` | ✅ Saheeh persis. Tidak diubah. |
| 4a (`ikhlasHO` L7390) | `'Nor is there to Him any equivalent' — first clause of verse 4 (4a).` | ✅ Kalimat Saheeh dikutip utuh pada 4a; keterbatasan dicatat §3.4. Tidak diubah. |
| 4b (`ikhlasHO` L7412) | `'any one' — the closing word of verse 4 (4b).` | ⚠️ Glosa literal *aḥad*, bukan kutipan Saheeh (Saheeh menyerap *aḥad* ke dalam `"any equivalent"`); tidak ada kutipan Saheeh yang lebih baik untuk 4b mandiri. Tidak diubah. |

Konteks: EN 112:1 (`'Say: He is Allah, [who is] One'`) dan 112:2 (`'Allah, the Eternal Refuge'`) juga cocok Saheeh — di luar cakupan, hanya dicatat sebagai pemeriksaan silang.

### §3.3 Catatan kejujuran: `"[He]"` pada EN 3b

String `'nor is [He] born'` memuat `"[He]"` yang **bukan bagian teks Saheeh** (Saheeh: `"nor is born"`). Tanda kurung siku menandai sisipan editorial lab agar fragmen 3b dapat dibaca mandiri; gabungan 3a+3b tetap terbaca sebagai kalimat Saheeh. **Tidak diusulkan perubahan dalam putusan ini** — alasannya: (a) menghapusnya (`'nor is born'`) menghasilkan fragmen gantung yang membingungkan pembaca segmen; (b) kurung siku sudah jujur menandai sisipan (praktik yang sama dengan `"[who is]"` milik Saheeh sendiri pada 112:1); (c) gelombang 2 tidak mempersoalkannya pada preseden kalimat utuh. Dicatat di sini agar pengguna/koordinator dapat memutuskan lain di ronde berikut bila menginginkan EN fragmen yang verbatim-Saheeh.

### §3.4 Catatan kejujuran: belahan 4a/4b tidak dapat dikutip rapi dari edisi terkunci

Baik Kemenag 2019 maupun Saheeh merender ay. 4 sebagai **satu kalimat utuh** yang menyerap kata *aḥad* ke dalam frasa indefinit: Kemenag `"tidak ada sesuatu pun yang setara"`, Saheeh `"Nor is there to Him any equivalent"`. Tidak ada belahan kalimat resmi pada batas 4a (`wa-lam yakun lahu kufuwan`) / 4b (`aḥad`). Konsekuensinya pada `ikhlasHO`:

- **ID/EN 4a** mengutip kalimat utuh edisi terkunci padahal Arab-nya hanya klausa pertama — ini disengaja (edisi terkunci menang atas kerapian struktural), dan label `"(4a)"` / `"first clause of verse 4 (4a)"` sudah menjelaskan bahwa kutipan itu ditempatkan pada klausa pertama.
- **ID/EN 4b** adalah glosa kata, bukan kutipan edisi: ID `'sesuatu pun'` (diusulkan, §2.5) dan EN `'any one'` (dipertahankan) adalah glosa *aḥad* yang selaras dengan cara masing-masing edisi merender kata itu pada ayat ini.
- Alternatif yang **ditolak**: fragmen literal `"dan tidak ada yang setara"` / `"Nor is there any equal"` untuk 4a — itu menyimpang dari wording edisi terkunci (`"sesuatu pun"` / `"equivalent"`) demi kerapian belahan. Disiplin lab (§10 standar-korpus) melarangnya.

### §3.5 AR — byte-identik Tanzil, TIDAK ADA penggantian

Tanzil lab: `hidden_files/tanzil/quran-uthmani-txt2.txt`, baris 6222–6225:

| Baris | Isi Tanzil |
|---|---|
| 6222 (112:1) | `بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ قُلْ هُوَ ٱللَّهُ أَحَدٌ` (basmalah melekat pada ay. 1 dalam berkas; segmen live memakai ekornya saja, tanpa basmalah — konvensi lab) |
| 6223 (112:2) | `ٱللَّهُ ٱلصَّمَدُ` |
| 6224 (112:3) | `لَمْ يَلِدْ وَلَمْ يُولَدْ` |
| 6225 (112:4) | `وَلَمْ يَكُن لَّهُۥ كُفُوًا أَحَدٌۢ` |

Perbandingan programatik (perbandingan string eksak, Python) — **semua 15 segmen Arab ketiga model cocok**:

| Model | Segmen | Hasil |
|---|---|---|
| `ikhlas` | 112:1, 112:2, 112:3a, 112:3b, 112:4 | ✅ 5/5 byte-identik Tanzil |
| `ikhlasHO` | 112:1, 112:2, 112:3a, 112:3b, 112:4a, 112:4b | ✅ 6/6 byte-identik Tanzil (4a = 4 kata pertama 112:4; 4b = kata terakhir) |
| `ikhlasCuypers` | 112:1, 112:2, 112:3, 112:4 | ✅ 4/4 byte-identik Tanzil (preseden, sudah terverifikasi gelombang 2) |
| Gabungan | `ikhlas` 3a + " " + 3b == Tanzil 112:3 | ✅ |
| Gabungan | `ikhlasHO` 4a + " " + 4b == Tanzil 112:4 | ✅ |

Tidak ada RLM (U+200F) pada field `ar` segmen mana pun (RLM hanya muncul pada beberapa string AR catatan/tema, bukan teks ayat — bukan masalah). **Tidak ada penggantian AR.**

---

## §4 — Daftar penggantian persis (untuk applier)

### Bagian A — Inti (5 string ID; wajib bila usulan disetujui)

Setiap string lama terverifikasi muncul **tepat 1×** di seluruh berkas live; setiap string baru terverifikasi **0×** (kecuali inti kutipan 112:4 yang sudah ada 1× pada preseden `ikhlasCuypers` L7520 dengan penanda DRAF yang berbeda — applier wajib berjangkar pada string lama lengkap, bukan pada inti kutipan saja). Indentasi: baris-baris ini berindentasi 14 spasi dalam berkas; yang dicantumkan di bawah adalah isi JSON lengkap tanpa indentasi.

**A1 — `ikhlas`, segmen 112:3a, `trans.id` (baris 7211)**

- LAMA: `"id": "'Dia tiada beranak' (112:3a) — poros cincin: penafian kelahiran menafikan segala sekutu dan pewaris.",`
- BARU: `"id": "'Dia tidak beranak' (112:3a) — poros cincin: penafian kelahiran menafikan segala sekutu dan pewaris. [DRAF — dicek ke Kemenag 2019 daring; 'tiada' dikoreksi ke 'tidak'; cek cetakan masih menunggu.]",`

**A2 — `ikhlas`, segmen 112:4, `trans.id` (baris 7255)**

- LAMA: `"id": "'dan tidak ada seorangpun yang setara dengan Dia' (112:4).",`
- BARU: `"id": "'Dan tidak ada sesuatu pun yang setara dengan Dia' (112:4). [DRAF — dicek ke Kemenag 2019 daring; 'seorangpun' dikoreksi ke 'sesuatu pun'; cek cetakan masih menunggu.]",`

**A3 — `ikhlasHO`, segmen 112:3a, `trans.id` (baris 7345)**

- LAMA: `"id": "'Dia tiada beranak' (112:3a).",`
- BARU: `"id": "'Dia tidak beranak' (112:3a). [DRAF — dicek ke Kemenag 2019 daring; 'tiada' dikoreksi ke 'tidak'; cek cetakan masih menunggu.]",`

**A4 — `ikhlasHO`, segmen 112:4a, `trans.id` (baris 7389)**

- LAMA: `"id": "'dan tidak ada seorangpun yang setara dengan Dia' — klausa pertama ay. 4 (4a).",`
- BARU: `"id": "'Dan tidak ada sesuatu pun yang setara dengan Dia' — klausa pertama ay. 4 (4a). [DRAF — dicek ke Kemenag 2019 daring; 'seorangpun' dikoreksi ke 'sesuatu pun'; cek cetakan masih menunggu.]",`

**A5 — `ikhlasHO`, segmen 112:4b, `trans.id` (baris 7411)**

- LAMA: `"id": "'seorangpun' — kata penutup ay. 4 (4b).",`
- BARU: `"id": "'sesuatu pun' — kata penutup ay. 4 (4b). [DRAF — 'seorangpun' (Redaksi A) dikoreksi mengikuti Kemenag 2019: aḥad ay. 4 dirender 'sesuatu pun'; cek cetakan masih menunggu.]",`
- Catatan: satu-satunya butir yang berupa glosa kata (bukan kutipan kalimat) — alasan di §2.5. Bila pengguna/koordinator menolak glosa `'sesuatu pun'`, A5 dapat ditahan tersendiri tanpa membatalkan A1–A4.

**Penanda DRAF pada string baru:** mengikuti preseden butir 123 (`ikhlasCuypers` L7498/L7520) — penanda mencatat cek daring sudah dilakukan dan cek cetakan final masih menunggu. Penanda ditempatkan di akhir string (setelah komentar yang menyertai kutipan, bila ada) agar tidak memutus kalimat komentar. Pilihan ini dicatat eksplisit: bila koordinator lebih menghendaki koreksi wording saja tanpa penanda, kelima string baru dapat dipakai tanpa segmen ` [DRAF — …]`-nya.

**Tidak ada penggantian EN/AR.** Daftar lengkap string yang DIPERIKSA tetapi TIDAK diubah: EN 3a/3b/4/4a/4b kedua model (§3.1–§3.2), AR semua segmen (§3.5), ID 3b kedua model (`"dan tidak pula diperanakkan"`), theme/note yang sudah memakai `"tidak beranak"` (L7205, L7350, L7372), dan tema 112:4 `"Penutup: tiada yang setara"` (§6.3).

**Yang TIDAK disentuh:** `ref`, `mirror`, `pivotIndex` (`ikhlas` = 2), `pivotPair` (`ikhlasHO` = [2, 3]), `mapStatus` (`"draft"` pada kedua model), `title`, `source`, `RING_FOR_SURAH[112]`, tombol/MODEL_NAMES, hero/stat1 (tetap 118 model). Setelah penerapan, verifikasi yang diharapkan: string lama 5× → 0×; string baru 5× → 1× masing-masing; `node --check` lolos; Arab tetap byte-identik Tanzil.

### Bagian B — Dokumentasi `modelNote` (6 string; DIANJURKAN, opsional bagi applier)

Satu butir kejujuran baru di ekor `modelNote` tiap model (3 bahasa), mencatat koreksi ini di satu tempat per model. Jangkar ekor lama terverifikasi muncul tepat 1×. Boleh diterapkan bersama Bagian A atau menyusul; bukan prasyarat koreksi wording.

**B1 — `ikhlas`, `modelNote.id` (baris 7150)** — tambahkan di akhir, setelah `"…Keduanya lapisan, bukan saksi atas poros 3a."`:
- Tambahan: ` (4) Terjemahan 112:3a dan 112:4 dikoreksi ke Kemenag 2019/Saheeh (putusan 130; dicek daring, cek cetakan masih menunggu).`

**B2 — `ikhlas`, `modelNote.en` (baris 7151)** — tambahkan di akhir, setelah `"…Both are layers, not witnesses to the 3a pivot."`:
- Tambahan: ` (4) The 112:3a and 112:4 renderings were corrected to Kemenag 2019/Saheeh (decision 130; checked online, final print check pending).`

**B3 — `ikhlas`, `modelNote.ar` (baris 7152)** — tambahkan di akhir, setelah `"…وكلاهما طبقة لا شاهد على محور 3أ."`:
- Tambahan: ` (4) صُحِّحت ترجمتا 112:3أ و112:4 إلى Kemenag 2019 وSaheeh (القرار 130؛ التحقق عبر الإنترنت، والتحقق من الطبعة ما زال منتظرًا).`

**B4 — `ikhlasHO`, `modelNote.id` (baris 7284)** — tambahkan di akhir, setelah `"…Kedua varian tidak digabung menjadi hibrida."`:
- Tambahan: ` (4) Terjemahan 112:3a dan 112:4a/4b dikoreksi ke Kemenag 2019/Saheeh (putusan 130; dicek daring, cek cetakan masih menunggu).`

**B5 — `ikhlasHO`, `modelNote.en` (baris 7285)** — tambahkan di akhir, setelah `"…The two variants are not merged into a hybrid."`:
- Tambahan: ` (4) The 112:3a and 112:4a/4b renderings were corrected to Kemenag 2019/Saheeh (decision 130; checked online, final print check pending).`

**B6 — `ikhlasHO`, `modelNote.ar` (baris 7286)** — tambahkan di akhir, setelah `"…والصيغتان لا تُدمجان في هجين."`:
- Tambahan: ` (4) صُحِّحت ترجمتا 112:3أ و112:4أ/4ب إلى Kemenag 2019 وSaheeh (القرار 130؛ التحقق عبر الإنترنت، والتحقق من الطبعة ما زال منتظرًا).`

---

## §5 — Teks usulan §9A butir 130 (lengkap, siap tempel ke `standar-korpus.md`)

> **130. Koreksi terjemahan 112:3a/3b (+112:4) pada `ikhlas`/`ikhlasHO` ke Kemenag 2019/Saheeh (DIAJUKAN — Gelombang 3, Tim 4, 2026-12-01; tindak lanjut terpisah dari butir 123).** Segmen live kedua model QS 112 masih memakai wording Redaksi A 2002 pada 112:3a (`"Dia tiada beranak"`, 2×) dan 112:4 (`"dan tidak ada seorangpun yang setara dengan Dia"`, 3×: `ikhlas` 112:4, `ikhlasHO` 4a, `ikhlasHO` 4b). **Diusulkan koreksi (5 string ID):** 112:3a → `"Dia tidak beranak"` (kedua model); `ikhlas` 112:4 → `"Dan tidak ada sesuatu pun yang setara dengan Dia"`; `ikhlasHO` 4a → `"Dan tidak ada sesuatu pun yang setara dengan Dia" — klausa pertama ay. 4 (4a)`; `ikhlasHO` 4b → `"sesuatu pun" — kata penutup ay. 4 (4b)`. **Bukti:** Kemenag 2019 diverifikasi ulang dari situs resmi Bimas Kemenag (`https://bimasislam.kemenag.go.id/en/al-quran/al-ikhlas`, diakses 2026-12-01 23:15 PST): 112:3 `"Dia tidak beranak dan tidak pula diperanakkan"`; 112:4 `"serta tidak ada sesuatu pun yang setara dengan-Nya."` — cocok dengan preseden `ikhlasCuypers` (butir 123); normalisasi `"serta … dengan-Nya"` → `"Dan … dengan Dia"` dipertahankan dari preseden. Pemecahan 3a/3b terverifikasi benar: 3a + " " + 3b = persis kalimat Kemenag 2019 ay. 3; belahan Arab tepat di batas klausa *lam yalid* / *wa-lam yūlad*. EN 112:3a/3b/4 sudah cocok Saheeh International persis (`"He neither begets nor is born"` / `"Nor is there to Him any equivalent"`) — **tidak diubah**; AR semua segmen byte-identik Tanzil (baris 6222–6225; gabungan 3a+3b = 112:3, 4a+4b = 112:4) — **tidak diubah**. **Catatan kejujuran:** (1) `"[He]"` pada EN 3b (`"nor is [He] born"`) adalah sisipan editorial lab, bukan teks Saheeh — dipertahankan karena kurung siku menandainya jujur; (2) ID/EN 4a mengutip kalimat utuh edisi terkunci padahal Arab-nya hanya klausa pertama, dan 4b adalah glosa kata — kedua edisi terkunci merender ay. 4 sebagai satu kalimat yang menyerap *aḥad* (`"sesuatu pun"` / `"any equivalent"`), sehingga tidak ada belahan kutipan resmi pada batas 4a/4b; (3) glosa 4b `'sesuatu pun'` adalah penafsiran glosa mengikuti Kemenag 2019, bukan kutipan kalimat langsung. **Bukan perubahan status:** `ikhlas`/`ikhlasHO` tetap DRAF (§9A 108–109); `mapStatus`, segmen, `pivotIndex`/`pivotPair`, Arab, dan RING_FOR_SURAH[112] tidak berubah; hero tetap 118 model. Penanda DRAF pada string ID yang dikoreksi mencatat cek daring sudah dilakukan. **Caveat:** saksi yang dipakai adalah digital (situs resmi Bimas + teks Saheeh daring); **cek cetakan final tetap menunggu pengguna** (buku fisik Kemenag 2019), seperti pada butir 123. **Tindak lanjut terpisah (bukan bagian butir ini):** terjemahan ID 112:2 pada ketiga model QS 112 masih wording Redaksi A (`"Allah adalah Tuhan yang bergantung kepada-Nya segala sesuatu"`; Kemenag 2019: `"Allah tempat meminta segala sesuatu."`) — diusulkan putusan terpisah. **Status penerapan: DIAJUKAN — belum diterapkan (menunggu keputusan pengguna).**

---

## §6 — Caveat & tindak lanjut

### §6.1 Caveat utama (mengikat usulan 130)

- **Saksi digital, bukan buku fisik.** Verifikasi Kemenag 2019 bersandar pada situs resmi Bimas (situs pemerintah, direktorat resmi) dan Saheeh pada teks daring berlabel Saheeh International yang dikonfirmasi 3 sumber independen. **Cek cetakan final tetap menunggu pengguna** — persis seperti caveat pada `ikhlasCuypers` (butir 123). Jangan klaim verifikasi cetak.
- **Nomor 130 sementara.** Nomor ini ditetapkan koordinator untuk Tim 4 gelombang 3; butir 128–129 adalah usulan tim gelombang 3 lain yang belum masuk `standar-korpus.md` saat laporan ini ditulis (butir terakhir di berkas standar: 127). Bila penomoran bergeser saat penggabungan, renumber mengikuti koordinator.
- **Satu butir penafsiran:** A5 (glosa 4b `'sesuatu pun'`) adalah satu-satunya penggantian yang tidak berupa kutipan kalimat langsung — dapat ditahan tersendiri tanpa membatalkan A1–A4.

### §6.2 Temuan di luar cakupan — 112:2 masih Redaksi A pada ketiga model (diusulkan putusan terpisah)

Kemenag 2019 112:2 (Bimas, §2.2): **"Allah tempat meminta segala sesuatu."** Wording live pada ketiga model QS 112 masih Redaksi A 2002:

| Model | Baris | `trans.id` 112:2 live |
|---|---|---|
| `ikhlas` | 7189 | `'Allah adalah Tuhan yang bergantung kepada-Nya segala sesuatu' (112:2) — Allah dibutuhkan semua makhluk, tanpa membutuhkan siapa pun.` |
| `ikhlasHO` | 7323 | `'Allah adalah Tuhan yang bergantung kepada-Nya segala sesuatu' (112:2).` |
| `ikhlasCuypers` | 7476 | `'Allah adalah Tuhan yang bergantung kepada-Nya segala sesuatu' (112:2).` |

Bukti Redaksi A: naskah lama yang mengutip Redaksi A memuat verbatim `"Allah adalah Tuhan yang bergantung kepada-Nya segala sesuatu. Dia tiada beranak dan tidak pula diperanakkan, Dan tidak ada seorangpun yang setara dengan Dia"` — satu paket dengan wording lama 112:3/112:4 yang dikoreksi di sini. Gelombang 2 juga membiarkan 112:2 apa adanya pada `ikhlasCuypers`. **Tidak dimasukkan ke usulan 130** (cakupan tugas: 112:3a/3b + 112:4). Diusulkan: putusan terpisah (mis. 131) untuk 112:2 pada ketiga model — perlu diputuskan juga apakah komentar penjelas setelah kutipan 112:2 pada `ikhlas` (`"— Allah dibutuhkan semua makhluk, tanpa membutuhkan siapa pun."`) ikut dipertahankan, dan bagaimana EN 112:2 (`'Allah, the Eternal Refuge'` — sudah Saheeh persis) diperlakukan.

### §6.3 Tidak diubah (dicatat agar tidak dikira terlewat)

- Tema `ikhlas` 112:4 (baris 7249): `"Penutup: tiada yang setara — kufuwan aḥad"` — label tema lab, bukan kutipan terjemahan; `"tiada"` di sini adalah parafrasa lab. Tidak masuk Bagian A. Bila koordinator menginginkan penyeragaman label, itu edit kosmetik terpisah (usulan: `"Penutup: tidak ada yang setara — kufuwan aḥad"`).
- Note `ikhlas` segmen A (baris 7172): `"(tiada yang kufuwan bagi-Nya)"` — komentar lab, bukan kutipan; tidak diubah.
- QS 72:3 (baris 3592/3594): `"Dia tidak beristri dan tidak beranak"` — ayat lain, sudah `"tidak"`; tidak terkait QS 112.
- Kutipan Arab QS 112 pada kaitan Gharnathi 111→112 (baris 988): hanya Arab, tanpa terjemahan; di luar cakupan tugas terjemahan ini (tidak diperiksa byte-identitasnya terhadap Tanzil).
- 112:1: penghilangan `"(Nabi Muhammad)"` adalah konvensi lab yang sudah diterima pada preseden; tidak diubah.

### §6.4 Verifikasi pasca-penerapan (untuk koordinator/applier)

1. String lama A1–A5: 1× → 0× masing-masing (total `"Dia tiada beranak"` 2× → 0×; `"seorangpun"` terkait 112:4 3× → 0×).
2. String baru A1–A5: 0× → 1× masing-masing (perhatian: inti kutipan A2 sudah ada 1× pada `ikhlasCuypers` L7520 dengan penanda berbeda — hitung string lengkap, bukan inti kutipan).
3. `node --check` lolos pada skrip halaman; Arab segmen tetap byte-identik Tanzil; `pivotIndex`/`pivotPair`/`mapStatus`/hero (118) tidak berubah.
4. Bila Bagian B diterapkan: butir `(4)` baru 1× per bahasa per model; butir (1)–(3) lama utuh.

---

## Metadata disiplin

- **Berkas yang dibaca (read-only):** `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`; `~/workspace/goals/qur-an-corpus-lab/hidden_files/tanzil/quran-uthmani-txt2.txt` (baris 6222–6225); `~/workspace/goals/qur-an-corpus-lab/hidden_files/penerapan-117-127-2026-12-01.md` (baris 53, 61); `~/workspace/goals/qur-an-corpus-lab/standar-korpus.md` (§9A 108–109, 123, 127).
- **Berkas yang ditulis:** laporan ini saja (`hidden_files/validasi-otomatis-gelombang3-tim-4-koreksi-112-3.md`). Prototipe tidak disentuh (tidak ada `artifact.edit`, tidak ada edit berkas).
- **Verifikasi yang dilakukan:** ekstraksi blok lengkap `ikhlas` (L7136–7266), `ikhlasHO` (L7267–7422), `ikhlasCuypers` (L7423–7531); grep seluruh berkas untuk `tiada beranak` / `seorangpun` / `112:3` / `112:4` / `beranak` / `diperanakkan`; perbandingan Arab programatik vs Tanzil (15/15 segmen + 2 gabungan); fetch langsung halaman Bimas 2026-12-01 23:15 PST; verifikasi Saheeh dari 3 sumber independen; hitung kemunculan tiap string lama/baru dan tiap jangkar `modelNote` (semua 1× / 0× sebagaimana dilaporkan).
- **Yang TIDAK dilakukan:** edit prototipe; perubahan status (`ikhlas`/`ikhlasHO` tetap DRAF §9A 108–109); push GitHub; email; Agent37; sentuhan pada kerja main chat; klaim verifikasi cetak.
