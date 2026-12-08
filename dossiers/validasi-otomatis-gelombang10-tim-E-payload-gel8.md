# Validasi Otomatis — Gelombang 10, Tim E: Payload Terjemahan 4 Model Islahi + Daftar Koreksi 4 Model Gelombang 8

**Tanggal:** 2026-12-02 · **Status: proposal-only** — TIDAK ADA edit prototipe, TANPA push GitHub, TANPA email, TANPA Agent37, tanpa butir §9A (penomoran di tangan koordinator sintesis).
**Baseline:** hero 200, hijau 135, DRAF 63, §9A terakhir 222.
**Tugas:** isi `trans` 4 model Islahi Gelombang 8 yang kosong/sebagian (maidahIslahi, kahfIslahi, muminunIslahi, qasasIslahi) + daftar koreksi untuk 4 model Gelombang 8 yang sudah terisi (hijrIslahi, sajdahIslahi, sabaIslahi, shamsAlsulaimi) + S1 muminunIslahi.

## 1. Acuan (dipakai persis berkas ini, bukan yang lain)

| Bahasa | Berkas | SHA-256 | Isi |
|---|---|---|---|
| ID | `hidden_files/terjemahan-kemenag2019-per-ayat.txt` | `a580c35ae8196a765e50ce634b7da2ef017955cc511bcdb735b6e8132c643f7a` | 6.236 ayat, urutan Tanzil |
| EN | `hidden_files/terjemahan-saheeh-per-ayat.txt` | `84ba3ca605427b0c40b4d6238f81a227ee712dc0f3b8a8e88626bcca7f41a8f0` | 6.236 ayat, urutan Tanzil |

Verifikasi ulang Tim E: kedua SHA cocok dengan laporan Tim A; 6.236 baris ayat per berkas (0 baris kosong); jumlah ayat per surah cocok 114/114 vs Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt`; QS 5 = 120 ayat, QS 18 = 110, QS 23 = 118, QS 28 = 88.
**DILARANG dan tidak dipakai:** Quran.com resource 33 / Tanzil id.indonesian; Quran.com resource 20; Bimas; string live sebagai acuan terjemahan. **QS 5:** dossier korpus utama QS 5 memakai R33 (bukan saksi 2019) — TIDAK dipakai; acuan hanya PDF 2019 di atas. **QS 18:** model live `kahf` berisi ringkasan, bukan terjemahan — TIDAK diiris dari `kahf`; diiris dari acuan per-ayat.

Keputusan koordinator yang diterapkan: (1) EN diiris dari Saheeh VERBATIM (Tanzil en.sahih); ID diiris dari Kemenag 2019 VERBATIM (PDF resmi Pustaka Lajnah) — meskipun mengubah string live yang sudah ada; (2) acuan EN adalah Tanzil en.sahih, bukan Quran.com resource 20; (3) setiap segmen yang string live-nya berbeda dari acuan verbatim masuk daftar koreksi (§5) — koreksi live itu sendiri adalah usulan §9A terpisah, BUKAN diterapkan diam-diam di payload ini.

## 2. Payload yang dihasilkan (4 berkas)

| Berkas | Model | Segmen | Terisi baru | Sitasi |
|---|---|---|---|---|
| `hidden_files/payload-w10-trans-maidahIslahi.txt` | maidahIslahi (QS 5) | 24 | 24/24 | `(X–Y)`, ayat tunggal `(N)` |
| `hidden_files/payload-w10-trans-kahfIslahi.txt` | kahfIslahi (QS 18) | 8 | 8/8 | `(X–Y)` |
| `hidden_files/payload-w10-trans-muminunIslahi.txt` | muminunIslahi (QS 23) | 7 | 6/7 (S2–S7; S1 tetap live, lihat §4) | `(23:X–Y)` mengikuti konvensi S1 live |
| `hidden_files/payload-w10-trans-qasasIslahi.txt` | qasasIslahi (QS 28) | 7 | 7/7 | `(X–Y)` |
| **Total** | | **46** | **45 segmen** | |

Per model, segmen yang terisi:

- **maidahIslahi**: 24/24 segmen terisi baru — 5:1–5, 5:6–7, 5:8–11, 5:12–13, 5:14, 5:15–16, 5:17–19, 5:20–26, 5:27–31, 5:32, 5:33–34, 5:35–37, 5:38–40, 5:41–45, 5:46–47, 5:48–50, 5:51–56, 5:57–66, 5:67–71, 5:72–77, 5:78–86, 5:87–105, 5:106–108, 5:109–120.
- **kahfIslahi**: 8/8 segmen terisi baru — 18:1–8, 18:9–26, 18:27–31, 18:32–49, 18:50–59, 18:60–82, 18:83–101, 18:102–110.
- **muminunIslahi**: 6/7 segmen terisi baru — 23:1–11, 23:12–22, 23:23–50, 23:51–67, 23:68–77, 23:78–92, 23:93–118.
- **qasasIslahi**: 7/7 segmen terisi baru — 28:1–43, 28:44–46, 28:47–55, 28:56–61, 28:62–75, 28:76–84, 28:85–88.

Cara bangun: blok model live diekstrak UTUH dari `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/.space-build/index.html` (build 2026-12-02 23:02, 4.641.524 byte); hanya `trans.id`/`trans.en` segmen target dan kalimat terjemahan di `modelNote` (3 locale) yang diganti. `trans.ar` tetap `""`. Tiap segmen: gabungan teks acuan per-ayat dalam rentang segmen, digabung dengan SATU spasi antar-ayat, dibungkus kutip kurva “…” + sitasi; tanda baca tiap ayat dipakai verbatim dari acuan (termasuk titik akhir ayat bila ada). Tanda kutip lurus `"` di teks EN di-escape menjadi `\"` di string JS (bukan normalisasi — hanya escaping sintaks; 45 ayat EN di QS 5, 53 di QS 18, 39 di QS 23, 35 di QS 28 mengandung `"`).

Kalimat `modelNote` baru (3 locale, mengikuti pola alaIslahi): “TERJEMAHAN: diiris verbatim per-ayat dari terjemahan Kemenag 2019 (PDF resmi Pustaka Lajnah, LPMQ) dan Saheeh International (Tanzil en.sahih) — terverifikasi terhadap acuan per-ayat Gelombang 10; [normalisasi bila ada].” Untuk muminunIslahi ditambah klausa: segmen 1 (23:1–11) tetap memakai string live, deviasinya dicatat dalam daftar koreksi sebagai usulan §9A terpisah. Versi EN/AR ditulis sepadan.

### Normalisasi yang diterapkan (hanya 3 artefak Tanzil en.sahih yang diizinkan)

| Model | Segmen | Instans |
|---|---|---|
| maidahIslahi | S8 5:20–26 (EN, ay. 5:21) | 1× `Allah 's` → `Allah's` |
| kahfIslahi, muminunIslahi, qasasIslahi | — | 0 — tidak ada instans `al- Masjid`, `Allah 's`, maupun spasi hilang sebelum kutip buka (`said"I`) di irisan keempat model ini |

Total normalisasi: **1 instans** (maidahIslahi S8 EN). Tidak ada normalisasi lain. Catatan: kalimat modelNote maidahIslahi berbunyi “normalisasi 1 instans artefak Tanzil en.sahih”; ketiga model lain tanpa klausa normalisasi.

## 3. Verifikasi payload (wajib)

### 3.1 Kecocokan rentang vs inventaris koordinator

Rentang tiap segmen diambil dari blok live model itu sendiri dan dicocokkan dengan `hidden_files/w10-inventaris-trans-target.json`: **cocok 46/46 segmen** (maidah 24, kahf 8, muminun 7, qasas 7) — tidak ada selisih, jadi tidak ada keputusan “pakai blok live” yang perlu diambil. Partisi tiap surah mengubin penuh tanpa celah/tumpang tindih (awal segmen pertama = ayat 1; tiap segmen berikutnya mulai tepat setelah akhir segmen sebelumnya; akhir segmen terakhir = ayat terakhir surah).

### 3.2 Round-trip per surah (partisi tanpa kehilangan)

| Model | Segmen OK | Partisi ID | Partisi EN |
|---|---|---|---|
| maidahIslahi | 24/24 | LOLOS | LOLOS |
| kahfIslahi | 8/8 | LOLOS | LOLOS |
| muminunIslahi | 7/7 | LOLOS | LOLOS |
| qasasIslahi | 7/7 | LOLOS | LOLOS |

Metode: tiap `trans` payload (sesudah buang kutip kurva + sitasi) dibandingkan dengan gabungan ayat acuan pada rentangnya (EN sesudah 1 normalisasi maidah S8); gabungan semua segmen dibandingkan dengan seluruh ayat acuan surah itu. Semua LOLOS. Untuk muminunIslahi, partisi dihitung dari irisan acuan S1 (23:1–11) — bukan dari string live S1 — karena S1 sengaja dipertahankan live (lihat §4); S1 payload terverifikasi byte-identik dengan S1 live.

### 3.3 Byte-identitas payload vs blok live

| Model | Baris berubah | Baris di luar trans/modelNote |
|---|---|---|
| maidahIslahi | 50 | 0 |
| kahfIslahi | 18 | 0 |
| muminunIslahi | 14 | 0 |
| qasasIslahi | 16 | 0 |

Diff HANYA pada baris `trans:{id,en}` segmen yang diisi dan baris `modelNote` (satu baris panjang per model, berisi 3 locale). Tidak ada perubahan pada `title`, `source`, `theme`, `ar`, `note`, `pair`/`lab`/`ref`/`mirror`, `mapStatus`, atau `pivotIndex`. (Jumlah baris berubah dihitung dua sisi — baris live yang diganti + baris payload penggantinya: tiap segmen terisi = 1+1 baris, modelNote = 1+1 baris; maidah 2×(24+1)=50, kahf 2×(8+1)=18, muminun 2×(6+1)=14, qasas 2×(7+1)=16.)

### 3.4 `node --check`

Berkas JS berisi keempat blok payload (`const RING_MODELS = { … };`): **`node --check` LOLOS**. (Catatan proses: percobaan pertama GAGAL karena pengganti `trans` menyertakan penutup ` }` yang sudah ada di teks asli sehingga kurung kurawal berlebih menutup objek segmen lebih awal — diperbaiki dengan membuang ` }` dari string pengganti, lalu bangun ulang keempat payload dan verifikasi ulang penuh; isi terjemahan tidak berubah, hanya sintaks.)

### 3.5 Fidelitas ekstraksi blok live

Ekstraksi blok live (pencocokan kurung dengan pelacakan string JS) diuji terhadap berkas payload Gelombang 8 (`hidden_files/payload-prototipe-<kunci>-2026-12-02.txt`) untuk keempat model target: **byte-identik kecuali koma penutup `},`** — jadi blok yang dipakai sebagai dasar payload sama persis dengan blok live.

## 4. Segmen yang TIDAK terisi + alasan

- **muminunIslahi S1 (23:1–11): TIDAK diubah dalam payload — sengaja.** S1 sudah terisi di live. Sesuai keputusan koordinator butir 3, deviasinya terhadap acuan verbatim dicatat di daftar koreksi (§5.5) sebagai usulan §9A terpisah, bukan diterapkan diam-diam di payload ini. Payload S1 = byte-identik dengan live (terverifikasi §3.2). Bila sintesis memutuskan menerapkan koreksi S1, payload ini perlu direvisi pada S1 saja (irisan verbatim 23:1–11 sudah dihitung dalam verifikasi §5.5 dan siap dipakai).
- **Tidak ada segmen kosong lain** di keempat model target: 45/45 segmen kosong berhasil diisi; 0 segmen gagal diiris (semua rentang tercakup acuan per-ayat; tidak ada ayat yang hilang di acuan pada QS 5/18/23/28).

## 5. Daftar koreksi — 4 model Gelombang 8 yang sudah terisi + S1 muminunIslahi

**Ruang lingkup:** hijrIslahi (6 segmen), sajdahIslahi (6), sabaIslahi (8), shamsAlsulaimi (3) — seluruh segmen terisi di live — ditambah muminunIslahi S1. Total **48 perbandingan segmen×bahasa** (24 segmen × ID/EN). **32 di antaranya menyimpang** dari acuan verbatim; 16 identik.
**Metode:** string live dikupas (buang kutip pembuka/penutup + sitasi `(…)` + komentar di luar kutip, mis. shams S2 `— dua nasib jiwa…`; titik sesudah sitasi di shams S1/S3 juga dibuang) lalu dibandingkan dengan irisan acuan verbatim (EN sesudah normalisasi artefak Tanzil yang diizinkan). Rasio kata = difflib atas token kata; rasio isi = difflib sesudah buang semua tanda baca + huruf kecil. Arah diff kata: **HAPUS** = ada di live, tidak di acuan; **TAMBAH** = ada di acuan, tidak di live; **GANTI** = live → acuan. Daftar diff kata dibatasi 6 op pertama per perbandingan; string live vs acuan LENGKAP dicantumkan di bawah tiap butir.
**Status:** daftar ini saja — blok live keempat model TIDAK diubah. Koreksi live adalah usulan §9A terpisah di tangan sintesis. shamsAlsulaimi adalah model DRAF (skema) dengan atribusi TERVALIDASI — koreksi terjemahannya tidak mengubah status itu.

### 5.0 Ringkasan

| Model | Segmen | ID identik | EN identik | Menyimpang (dari 12 / 12 / 16 / 6 / 2) | Pola utama |
|---|---|---|---|---|---|
| hijrIslahi | 6 | 0/6 | 6/6 | 6 | ID redaksi lama (mirip Bimas) di semua segmen; EN verbatim Saheeh semua |
| sajdahIslahi | 6 | 2/6 | 6/6 | 5 | ID hampir verbatim 2019 (ejaan MahaX, tanda baca, +“Jika” 32:10); EN identik semua |
| sabaIslahi | 8 | 2/8 | 0/8 | 13 | ID hampir verbatim (MahaX + Lauhulmahfuz); EN isi identik semua — bedanya hanya gaya kutip dalam ‘…’ (live) vs “…” (Saheeh) |
| shamsAlsulaimi | 3 | 0/3 | 0/3 | 6 | ID + EN redaksi lain/parafrase di semua segmen; EN kehilangan glosa […] Saheeh |
| muminunIslahi S1 | 1 | 0/1 | 0/1 | 2 | ID hampir verbatim (klausa 23:6 hilang + “serta”); EN parafrase (zakat/zakah, “carefully” hilang, klausa 23:6 hilang) |

Temuan pola yang menonjol:

- **hijrIslahi: EN 6/6 IDENTIK dengan Saheeh, ID 0/6.** Pola yang sama dengan temuan Tim A §6 (EN live parafrase-halusan vs ID redaksi lama) TIDAK berlaku di sini secara simetris: EN hijr sudah verbatim Saheeh, sedangkan ID-nya redaksi lama yang sistematis berbeda dari cetak 2019 (mis. “Alif, laam, raa. (Surat) ini adalah (sebagian dari)” vs “Alif Lām Rā. Itulah”; “Dan sesungguhnya” vs “Sungguh,”; “tiap-tiap syaitan” vs “setiap setan”).
- **sabaIslahi EN: rasio isi 1.000 di semua 8 segmen** — isinya identik dengan Saheeh; satu-satunya perbedaan adalah gaya tanda kutip dalam: live memakai kutip tunggal ‘…’ sedangkan Saheeh memakai kutip ganda “…” (plus penempatan titik/koma terhadap kutip penutup). Ini murni konvensi kutip, bukan perbedaan kata.
- **sajdahIslahi + sabaIslahi ID: perbedaan dominan adalah ejaan “MahaX” cetak 2019** (satu kata: Mahaperkasa, Mahabijaksana, Mahatinggi, Mahabesar, Mahasuci, Mahadekat) vs live “Maha X” dua kata — pola yang sama dengan dominasi MahaX di cross-check QS 2 Tim A §4.2.
- **shamsAlsulaimi S2 EN adalah deviasi terbesar** (rasio kata 0,303; isi 0,364): live “Successful indeed is the one who purifies his soul; and failed indeed is the one who corrupts it” vs Saheeh “He has succeeded who purifies it, And he has failed who instills it [with corruption].” — susunan kalimat berbeda total + glosa `[with corruption]` hilang.

### 5.1 hijrIslahi (QS 15, 6 segmen)

- **S1 15:1–15 (ID) — rasio kata 0.541, rasio isi 0.647 — redaksi berbeda (parafrase/pilihan kata)**
  - GANTI: «Alif, laam, raa. (Surat) ini adalah (sebagian dari)» → «Alif Lām Rā. Itulah»
  - GANTI: «Al-Kitab (yang sempurna),» → «Kitab,»
  - GANTI: «Al Quran» → «Al-Qur’an»
  - GANTI: «kafir» → «kufur»
  - GANTI: «seringkali» → «sering kali»
  - GANTI: «kiranya» → «sekiranya»
  - GANTI: «makan dan bersenang-senang» → «makan, bersenang-senang,»
  - GANTI: «(kosong), maka kelak» → «(kosong). Kelak»
  - GANTI: «perbuatan mereka). Dan» → «perbuatannya).»
  - GANTI: «tiada» → «tidak»
  - GANTI: «sesuatu negeripun, melainkan» → «suatu negeri, kecuali sudah»
  - HAPUS: «baginya»
  - HAPUS: «masa»
  - GANTI: «telah ditetapkan.» → «ditetapkan baginya.»
  - GANTI: «suatu umatpun» → «satu umat pun»
  - GANTI: «mendahului ajalnya,» → «menyegerakan ajalnya»
  - GANTI: «dapat mengundurkan(nya).» → «menangguhkan(-nya).»
  - GANTI: «berkata: "Hai» → «berkata, “Wahai»
  - TAMBAH: «kepadanya»
  - GANTI: «Al Quran kepadanya,» → «Al-Qur’an,»
  - GANTI: «kamu» → «engkau (Nabi Muhammad)»
  - HAPUS: «yang»
  - GANTI: «kamu» → «engkau»
  - GANTI: «kamu» → «engkau»
  - GANTI: «benar?"» → «benar?”»
  - GANTI: «malaikat melainkan» → «malaikat, kecuali»
  - GANTI: «benar (untuk membawa azab) dan tiadalah» → «kebenaran. (Jika orang-orang kafir itu mengingkarinya,)»
  - GANTI: «ketika itu» → «tidak»
  - GANTI: «tangguh.» → «penangguhan (dari azab Allah).»
  - GANTI: «Kami-lah» → «Kamilah»
  - GANTI: «Al Quran,» → «Al-Qur’an»
  - GANTI: «sesungguhnya» → «pasti Kami (pula) yang memeliharanya. Sungguh,»
  - HAPUS: «memeliharanya. Dan sesungguhnya Kami»
  - GANTI: «kamu» → «engkau (Nabi Muhammad)»
  - HAPUS: «yang»
  - GANTI: «Dan tidak» → «Tidaklah»
  - GANTI: «rasulpun» → «rasul»
  - GANTI: «melainkan mereka» → «kecuali»
  - GANTI: «mamasukkan (rasa ingkar dan memperolok-olokkan» → «memasukkannya (olok-olok»
  - GANTI: «kedalam» → «ke dalam»
  - GANTI: «berdosa (orang-orang kafir), mereka» → «berdosa. Mereka»
  - GANTI: «(Al Quran) dan sesungguhnya» → «(Al-Qur’an), padahal»
  - GANTI: «sunnatullah» → «sunatullah»
  - GANTI: «dahulu. Dan jika seandainya» → «terdahulu. Kalau»
  - GANTI: «membukakan kepada mereka salah satu dari (pintu-pintu) langit,» → «bukakan (salah satu) pintu langit untuk mereka,»
  - GANTI: «berkata: "Sesungguhnya» → «berkata, “Sesungguhnya»
  - GANTI: «dikaburkan, bahkan» → «dikaburkan. Bahkan,»
  - GANTI: «orang orang» → «kaum»
  - GANTI: «kena sihir".» → «terkena sihir.”»
  - LIVE: Alif, laam, raa. (Surat) ini adalah (sebagian dari) ayat-ayat Al-Kitab (yang sempurna), yaitu (ayat-ayat) Al Quran yang memberi penjelasan. Orang-orang yang kafir itu seringkali (nanti di akhirat) menginginkan, kiranya mereka dahulu (di dunia) menjadi orang-orang muslim. Biarkanlah mereka (di dunia ini) makan dan bersenang-senang dan dilalaikan oleh angan-angan (kosong), maka kelak mereka akan mengetahui (akibat perbuatan mereka). Dan Kami tiada membinasakan sesuatu negeripun, melainkan ada baginya ketentuan masa yang telah ditetapkan. Tidak ada suatu umatpun yang dapat mendahului ajalnya, dan tidak (pula) dapat mengundurkan(nya). Mereka berkata: "Hai orang yang diturunkan Al Quran kepadanya, sesungguhnya kamu benar-benar orang yang gila. Mengapa kamu tidak mendatangkan malaikat kepada kami, jika kamu termasuk orang-orang yang benar?" Kami tidak menurunkan malaikat melainkan dengan benar (untuk membawa azab) dan tiadalah mereka ketika itu diberi tangguh. Sesungguhnya Kami-lah yang menurunkan Al Quran, dan sesungguhnya Kami benar-benar memeliharanya. Dan sesungguhnya Kami telah mengutus (beberapa rasul) sebelum kamu kepada umat-umat yang terdahulu. Dan tidak datang seorang rasulpun kepada mereka, melainkan mereka selalu memperolok-olokkannya. Demikianlah, Kami mamasukkan (rasa ingkar dan memperolok-olokkan itu) kedalam hati orang-orang yang berdosa (orang-orang kafir), mereka tidak beriman kepadanya (Al Quran) dan sesungguhnya telah berlalu sunnatullah terhadap orang-orang dahulu. Dan jika seandainya Kami membukakan kepada mereka salah satu dari (pintu-pintu) langit, lalu mereka terus menerus naik ke atasnya, tentulah mereka berkata: "Sesungguhnya pandangan kamilah yang dikaburkan, bahkan kami adalah orang orang yang kena sihir".
  - ACUAN: Alif Lām Rā. Itulah ayat-ayat Kitab, yaitu (ayat-ayat) Al-Qur’an yang memberi penjelasan. Orang-orang yang kufur itu sering kali (nanti di akhirat) menginginkan, sekiranya mereka dahulu (di dunia) menjadi orang-orang muslim. Biarkanlah mereka (di dunia ini) makan, bersenang-senang, dan dilalaikan oleh angan-angan (kosong). Kelak mereka akan mengetahui (akibat perbuatannya). Kami tidak membinasakan suatu negeri, kecuali sudah ada ketentuan yang ditetapkan baginya. Tidak ada satu umat pun yang dapat menyegerakan ajalnya dan tidak (pula) menangguhkan(-nya). Mereka berkata, “Wahai orang yang kepadanya diturunkan Al-Qur’an, sesungguhnya engkau (Nabi Muhammad) benar-benar orang gila. Mengapa engkau tidak mendatangkan malaikat kepada kami, jika engkau termasuk orang-orang yang benar?” Kami tidak menurunkan malaikat, kecuali dengan kebenaran. (Jika orang-orang kafir itu mengingkarinya,) mereka tidak diberi penangguhan (dari azab Allah). Sesungguhnya Kamilah yang menurunkan Al-Qur’an dan pasti Kami (pula) yang memeliharanya. Sungguh, Kami benar-benar telah mengutus (beberapa rasul) sebelum engkau (Nabi Muhammad) kepada umat-umat terdahulu. Tidaklah datang seorang rasul kepada mereka, kecuali selalu memperolok-olokkannya. Demikianlah, Kami memasukkannya (olok-olok itu) ke dalam hati orang-orang yang berdosa. Mereka tidak beriman kepadanya (Al-Qur’an), padahal telah berlalu sunatullah terhadap orang-orang terdahulu. Kalau Kami bukakan (salah satu) pintu langit untuk mereka, lalu mereka terus menerus naik ke atasnya, tentulah mereka berkata, “Sesungguhnya pandangan kamilah yang dikaburkan. Bahkan, kami adalah kaum yang terkena sihir.”

- **S1 15:1–15 (EN) — rasio kata 1.000, rasio isi 1.000 — IDENTIK**
  - LIVE: Alif, Lam, Ra. These are the verses of the Book and a clear Qur'an. Perhaps those who disbelieve will wish that they had been Muslims. Let them eat and enjoy themselves and be diverted by [false] hope, for they are going to know. And We did not destroy any city but that for it was a known decree. No nation will precede its term, nor will they remain thereafter. And they say, "O you upon whom the message has been sent down, indeed you are mad. Why do you not bring us the angels, if you should be among the truthful?" We do not send down the angels except with truth; and the disbelievers would not then be reprieved. Indeed, it is We who sent down the Qur'an and indeed, We will be its guardian. And We had certainly sent [messengers] before you, [O Muhammad], among the sects of the former peoples. And no messenger would come to them except that they ridiculed him. Thus do We insert denial into the hearts of the criminals. They will not believe in it, while there has already occurred the precedent of the former peoples. And [even] if We opened to them a gate from the heaven and they continued therein to ascend, They would say, "Our eyes have only been dazzled. Rather, we are a people affected by magic."
  - ACUAN: Alif, Lam, Ra. These are the verses of the Book and a clear Qur'an. Perhaps those who disbelieve will wish that they had been Muslims. Let them eat and enjoy themselves and be diverted by [false] hope, for they are going to know. And We did not destroy any city but that for it was a known decree. No nation will precede its term, nor will they remain thereafter. And they say, "O you upon whom the message has been sent down, indeed you are mad. Why do you not bring us the angels, if you should be among the truthful?" We do not send down the angels except with truth; and the disbelievers would not then be reprieved. Indeed, it is We who sent down the Qur'an and indeed, We will be its guardian. And We had certainly sent [messengers] before you, [O Muhammad], among the sects of the former peoples. And no messenger would come to them except that they ridiculed him. Thus do We insert denial into the hearts of the criminals. They will not believe in it, while there has already occurred the precedent of the former peoples. And [even] if We opened to them a gate from the heaven and they continued therein to ascend, They would say, "Our eyes have only been dazzled. Rather, we are a people affected by magic."

- **S2 15:16–25 (ID) — rasio kata 0.539, rasio isi 0.646 — redaksi berbeda (parafrase/pilihan kata)**
  - GANTI: «Dan sesungguhnya» → «Sungguh,»
  - TAMBAH: «benar-benar»
  - GANTI: «bintang-bintang (di langit)» → «bintang di langit»
  - GANTI: «Kami telah menghiasi langit itu» → «menjadikannya terasa indah»
  - GANTI: «memandang(nya), dan» → «memandang (langit itu).»
  - GANTI: «tiap-tiap syaitan» → «setiap setan»
  - GANTI: «syaitan» → «(setan)»
  - GANTI: «lalu» → «maka»
  - GANTI: «semburan api» → «bintang-bintang (berapi)»
  - HAPUS: «Dan»
  - GANTI: «bumi» → «bumi, memancangkan padanya gunung-gunung,»
  - GANTI: «menjadikan padanya gunung-gunung dan Kami tumbuhkan padanya» → «menumbuhkan di sana»
  - GANTI: «ukuran. Dan» → «ukuran(-nya).»
  - TAMBAH: «di sana sumber-sumber kehidupan»
  - TAMBAH: «dan (menjadikan pula) makhluk hidup yang bukan kamu pemberi rezekinya. Tidak ada sesuatu pun melainkan»
  - HAPUS: «bumi keperluan-keperluan hidup, dan (Kami menciptakan pula) makhluk-makhluk yang kamu sekali-kali bukan pemberi rezeki kepadanya. Dan tidak ada sesuatupun melainkan pada»
  - GANTI: «Kami-lah khazanahnya;» → «Kamilah perbendaharaannya»
  - HAPUS: «yang»
  - HAPUS: «Dan»
  - GANTI: «mengawinkan (tumbuh-tumbuhan) dan» → «mengawinkan. Maka,»
  - GANTI: «turunkan» → «menurunkan»
  - GANTI: «langit,» → «langit»
  - GANTI: «Kami beri» → «memberimu»
  - TAMBAH: «dengan (air) itu, sedangkan»
  - HAPUS: «dengan air itu, dan sekali-kali»
  - GANTI: «kamu» → «orang-orang»
  - GANTI: «Dan sesungguhnya benar-benar Kami-lah» → «Sesungguhnya Kamilah»
  - GANTI: «dan» → «serta»
  - GANTI: «Dan sesungguhnya» → «Sungguh,»
  - GANTI: «telah» → «benar-benar»
  - GANTI: «daripada-mu» → «di antara kamu»
  - HAPUS: «sesungguhnya»
  - GANTI: «terkemudian (daripadamu).» → «terkemudian.»
  - GANTI: «Tuhanmu, Dialah» → «hanya Tuhanmulah»
  - GANTI: «menghimpunkan» → «mengumpulkan»
  - GANTI: «adalah Maha Bijaksana» → «Mahabijaksana»
  - LIVE: Dan sesungguhnya Kami telah menciptakan gugusan bintang-bintang (di langit) dan Kami telah menghiasi langit itu bagi orang-orang yang memandang(nya), dan Kami menjaganya dari tiap-tiap syaitan yang terkutuk, kecuali syaitan yang mencuri-curi (berita) yang dapat didengar (dari malaikat) lalu dia dikejar oleh semburan api yang terang. Dan Kami telah menghamparkan bumi dan menjadikan padanya gunung-gunung dan Kami tumbuhkan padanya segala sesuatu menurut ukuran. Dan Kami telah menjadikan untukmu di bumi keperluan-keperluan hidup, dan (Kami menciptakan pula) makhluk-makhluk yang kamu sekali-kali bukan pemberi rezeki kepadanya. Dan tidak ada sesuatupun melainkan pada sisi Kami-lah khazanahnya; dan Kami tidak menurunkannya melainkan dengan ukuran yang tertentu. Dan Kami telah meniupkan angin untuk mengawinkan (tumbuh-tumbuhan) dan Kami turunkan hujan dari langit, lalu Kami beri minum kamu dengan air itu, dan sekali-kali bukanlah kamu yang menyimpannya. Dan sesungguhnya benar-benar Kami-lah yang menghidupkan dan mematikan dan Kami (pulalah) yang mewarisi. Dan sesungguhnya Kami telah mengetahui orang-orang yang terdahulu daripada-mu dan sesungguhnya Kami mengetahui pula orang-orang yang terkemudian (daripadamu). Sesungguhnya Tuhanmu, Dialah yang akan menghimpunkan mereka. Sesungguhnya Dia adalah Maha Bijaksana lagi Maha Mengetahui.
  - ACUAN: Sungguh, Kami benar-benar telah menciptakan gugusan bintang di langit dan menjadikannya terasa indah bagi orang-orang yang memandang (langit itu). Kami menjaganya dari setiap setan yang terkutuk, kecuali (setan) yang mencuri-curi (berita) yang dapat didengar (dari malaikat) maka dia dikejar oleh bintang-bintang (berapi) yang terang. Kami telah menghamparkan bumi, memancangkan padanya gunung-gunung, dan menumbuhkan di sana segala sesuatu menurut ukuran(-nya). Kami telah menjadikan di sana sumber-sumber kehidupan untukmu dan (menjadikan pula) makhluk hidup yang bukan kamu pemberi rezekinya. Tidak ada sesuatu pun melainkan di sisi Kamilah perbendaharaannya dan Kami tidak menurunkannya melainkan dengan ukuran tertentu. Kami telah meniupkan angin untuk mengawinkan. Maka, Kami menurunkan hujan dari langit lalu memberimu minum dengan (air) itu, sedangkan kamu bukanlah orang-orang yang menyimpannya. Sesungguhnya Kamilah yang menghidupkan dan mematikan serta Kami (pulalah) yang mewarisi. Sungguh, Kami benar-benar mengetahui orang-orang yang terdahulu di antara kamu dan Kami mengetahui pula orang-orang yang terkemudian. Sesungguhnya hanya Tuhanmulah yang akan mengumpulkan mereka. Sesungguhnya Dia Mahabijaksana lagi Maha Mengetahui.

- **S2 15:16–25 (EN) — rasio kata 1.000, rasio isi 1.000 — IDENTIK**
  - LIVE: And We have placed within the heaven great stars and have beautified it for the observers. And We have protected it from every devil expelled [from the mercy of Allah] Except one who steals a hearing and is pursued by a clear burning flame. And the earth - We have spread it and cast therein firmly set mountains and caused to grow therein [something] of every well-balanced thing. And We have made for you therein means of living and [for] those for whom you are not providers. And there is not a thing but that with Us are its depositories, and We do not send it down except according to a known measure. And We have sent the fertilizing winds and sent down water from the sky and given you drink from it. And you are not its retainers. And indeed, it is We who give life and cause death, and We are the Inheritor. And We have already known the preceding [generations] among you, and We have already known the later [ones to come]. And indeed, your Lord will gather them; indeed, He is Wise and Knowing.
  - ACUAN: And We have placed within the heaven great stars and have beautified it for the observers. And We have protected it from every devil expelled [from the mercy of Allah] Except one who steals a hearing and is pursued by a clear burning flame. And the earth - We have spread it and cast therein firmly set mountains and caused to grow therein [something] of every well-balanced thing. And We have made for you therein means of living and [for] those for whom you are not providers. And there is not a thing but that with Us are its depositories, and We do not send it down except according to a known measure. And We have sent the fertilizing winds and sent down water from the sky and given you drink from it. And you are not its retainers. And indeed, it is We who give life and cause death, and We are the Inheritor. And We have already known the preceding [generations] among you, and We have already known the later [ones to come]. And indeed, your Lord will gather them; indeed, He is Wise and Knowing.

- **S3 15:26–48 (ID) — rasio kata 0.409, rasio isi 0.677 — redaksi berbeda (parafrase/pilihan kata)**
  - GANTI: «Dan sesungguhnya» → «Sungguh,»
  - TAMBAH: «benar-benar»
  - HAPUS: «(yang berasal)»
  - GANTI: «diberi bentuk. Dan» → «dibentuk. Sebelumnya»
  - HAPUS: «sebelum (Adam)»
  - GANTI: «Dan (ingatlah),» → «(Ingatlah)»
  - GANTI: «para malaikat: "Sesungguhnya» → «malaikat, “Sesungguhnya»
  - GANTI: «(yang berasal)» → «dari lumpur hitam yang dibentuk. Maka, apabila Aku telah menyempurnakan (kejadian)-nya dan telah meniupkan roh (ciptaan)-Ku ke dalamnya, menyungkurlah kamu kepadanya dengan bersujud.” Lalu, para malaikat itu bersujud semuanya bersama-sama, kecuali Iblis. Ia enggan ikut bersama para (malaikat) yang bersujud. Dia (Allah) berfirman, “Wahai Iblis, apa yang menyebabkanmu enggan bersama mereka yang bersujud itu?” Ia (Iblis) berkata, “Aku sekali-kali tidak akan bersujud kepada manusia yang Engkau ciptakan dari tanah liat kering»
  - GANTI: «bentuk, Maka apabila Aku telah menyempurnakan kejadiannya, dan telah meniup kan kedalamnya ruh (ciptaan)-Ku, maka tunduklah kamu kepadanya dengan bersujud. Maka bersujudlah para malaikat itu semuanya bersama-sama, kecuali iblis. Ia enggan ikut besama-sama (malaikat) yang sujud itu. Allah berfirman: "Hai iblis, apa sebabnya kamu tidak (ikut sujud) bersama-sama mereka yang sujud itu?" Berkata Iblis: "Aku sekali-kali tidak akan sujud kepada manusia yang Engkau telah menciptakannya dari tanah liat kering (yang berasal) dari lumpur hitam yang diberi bentuk" Allah berfirman: "Keluarlah dari surga,» → «bentuk.” (Allah) berfirman, “Keluarlah darinya (surga)»
  - GANTI: «terkutuk, dan sesungguhnya kutukan itu tetap menimpamu» → «terkutuk. Sesungguhnya kamu terlaknat»
  - GANTI: «kiamat". Berkata iblis: "Ya» → «Kiamat.” (Iblis) berkata, “Wahai»
  - GANTI: «(kalau begitu) maka beri tangguhlah kepadaku» → «tangguhkanlah (usia)-ku»
  - TAMBAH: «mereka»
  - GANTI: «dibangkitkan, Allah berfirman: "(Kalau begitu) maka sesungguhnya» → «dibangkitkan.” (Allah) berfirman, “Sesungguhnya»
  - GANTI: «orang-orang» → «golongan»
  - GANTI: «diberi tangguh,» → «ditangguhkan»
  - HAPUS: «(suatu) waktu»
  - GANTI: «ditentukan, Iblis berkata: "Ya Tuhanku, oleh sebab» → «ditentukan waktunya (kiamat).” Ia (Iblis) berkata, “Tuhanku, karena»
  - GANTI: «memutuskan bahwa aku sesat, pasti» → «menyesatkanku, sungguh»
  - TAMBAH: «(kejahatan) terasa indah bagi»
  - HAPUS: «memandang baik (perbuatan maksiat)»
  - GANTI: «muka bumi,» → «bumi»
  - GANTI: «pasti» → «sungguh»
  - GANTI: «semuanya,» → «semua,»
  - GANTI: «hamba-hamba Engkau» → «hamba-hamba-Mu»
  - GANTI: «mukhlis» → «terpilih (karena keikhlasannya)»
  - GANTI: «mereka". Allah berfirman: "Ini» → «mereka.” Dia (Allah) berfirman, “Ini»
  - TAMBAH: «lurus»
  - GANTI: «lurus, kewajiban Aku-lah (menjaganya).» → «Aku jamin (ditunjukkan kepada hamba-hamba-Ku itu).»
  - TAMBAH: «kamu (Iblis) tidak kuasa atas»
  - HAPUS: «tidak ada kekuasaan bagimu terhadap mereka,»
  - GANTI: «orang-orang» → «mereka»
  - GANTI: «mengikut kamu,» → «mengikutimu,»
  - GANTI: «sesat. Dan sesungguhnya Jahannam itu» → «sesat.” Sesungguhnya (neraka) Jahanam»
  - GANTI: «tempat» → «(tempat)»
  - GANTI: «diancamkan kepada» → «dijanjikan untuk»
  - GANTI: «(pengikut-pengikut syaitan) semuanya. Jahannam itu» → «(pengikut setan) semua. Ia (Jahanam)»
  - GANTI: «Tiap-tiap» → «Setiap»
  - HAPUS: «yang»
  - HAPUS: «itu»
  - GANTI: «surga (taman-taman)» → «(surga yang penuh) taman-taman»
  - HAPUS: «(di dekat)»
  - GANTI: «air-mata air (yang mengalir). (Dikatakan kepada mereka): "Masuklah» → «air. (Allah berfirman,) “Masuklah»
  - GANTI: «lagi aman" Dan» → «dan aman.”»
  - GANTI: «lenyapkan» → «mencabut»
  - GANTI: «berada» → «ada»
  - GANTI: «mereka, sedang mereka merasa» → «mereka. Mereka»
  - TAMBAH: «(dan)»
  - GANTI: «dipan-dipan.» → «dipan.»
  - HAPUS: «mereka sekali-kali»
  - GANTI: «daripadanya.» → «darinya.»
  - LIVE: Dan sesungguhnya Kami telah menciptakan manusia (Adam) dari tanah liat kering (yang berasal) dari lumpur hitam yang diberi bentuk. Dan Kami telah menciptakan jin sebelum (Adam) dari api yang sangat panas. Dan (ingatlah), ketika Tuhanmu berfirman kepada para malaikat: "Sesungguhnya Aku akan menciptakan seorang manusia dari tanah liat kering (yang berasal) dari lumpur hitam yang diberi bentuk, Maka apabila Aku telah menyempurnakan kejadiannya, dan telah meniup kan kedalamnya ruh (ciptaan)-Ku, maka tunduklah kamu kepadanya dengan bersujud. Maka bersujudlah para malaikat itu semuanya bersama-sama, kecuali iblis. Ia enggan ikut besama-sama (malaikat) yang sujud itu. Allah berfirman: "Hai iblis, apa sebabnya kamu tidak (ikut sujud) bersama-sama mereka yang sujud itu?" Berkata Iblis: "Aku sekali-kali tidak akan sujud kepada manusia yang Engkau telah menciptakannya dari tanah liat kering (yang berasal) dari lumpur hitam yang diberi bentuk" Allah berfirman: "Keluarlah dari surga, karena sesungguhnya kamu terkutuk, dan sesungguhnya kutukan itu tetap menimpamu sampai hari kiamat". Berkata iblis: "Ya Tuhanku, (kalau begitu) maka beri tangguhlah kepadaku sampai hari (manusia) dibangkitkan, Allah berfirman: "(Kalau begitu) maka sesungguhnya kamu termasuk orang-orang yang diberi tangguh, sampai hari (suatu) waktu yang telah ditentukan, Iblis berkata: "Ya Tuhanku, oleh sebab Engkau telah memutuskan bahwa aku sesat, pasti aku akan menjadikan mereka memandang baik (perbuatan maksiat) di muka bumi, dan pasti aku akan menyesatkan mereka semuanya, kecuali hamba-hamba Engkau yang mukhlis di antara mereka". Allah berfirman: "Ini adalah jalan yang lurus, kewajiban Aku-lah (menjaganya). Sesungguhnya hamba-hamba-Ku tidak ada kekuasaan bagimu terhadap mereka, kecuali orang-orang yang mengikut kamu, yaitu orang-orang yang sesat. Dan sesungguhnya Jahannam itu benar-benar tempat yang telah diancamkan kepada mereka (pengikut-pengikut syaitan) semuanya. Jahannam itu mempunyai tujuh pintu. Tiap-tiap pintu (telah ditetapkan) untuk golongan yang tertentu dari mereka. Sesungguhnya orang-orang yang bertakwa itu berada dalam surga (taman-taman) dan (di dekat) mata air-mata air (yang mengalir). (Dikatakan kepada mereka): "Masuklah ke dalamnya dengan sejahtera lagi aman" Dan Kami lenyapkan segala rasa dendam yang berada dalam hati mereka, sedang mereka merasa bersaudara duduk berhadap-hadapan di atas dipan-dipan. Mereka tidak merasa lelah di dalamnya dan mereka sekali-kali tidak akan dikeluarkan daripadanya.
  - ACUAN: Sungguh, Kami benar-benar telah menciptakan manusia (Adam) dari tanah liat kering dari lumpur hitam yang dibentuk. Sebelumnya Kami telah menciptakan jin dari api yang sangat panas. (Ingatlah) ketika Tuhanmu berfirman kepada malaikat, “Sesungguhnya Aku akan menciptakan seorang manusia dari tanah liat kering dari lumpur hitam yang dibentuk. Maka, apabila Aku telah menyempurnakan (kejadian)-nya dan telah meniupkan roh (ciptaan)-Ku ke dalamnya, menyungkurlah kamu kepadanya dengan bersujud.” Lalu, para malaikat itu bersujud semuanya bersama-sama, kecuali Iblis. Ia enggan ikut bersama para (malaikat) yang bersujud. Dia (Allah) berfirman, “Wahai Iblis, apa yang menyebabkanmu enggan bersama mereka yang bersujud itu?” Ia (Iblis) berkata, “Aku sekali-kali tidak akan bersujud kepada manusia yang Engkau ciptakan dari tanah liat kering dari lumpur hitam yang diberi bentuk.” (Allah) berfirman, “Keluarlah darinya (surga) karena sesungguhnya kamu terkutuk. Sesungguhnya kamu terlaknat sampai hari Kiamat.” (Iblis) berkata, “Wahai Tuhanku, tangguhkanlah (usia)-ku sampai hari mereka (manusia) dibangkitkan.” (Allah) berfirman, “Sesungguhnya kamu termasuk golongan yang ditangguhkan sampai hari yang telah ditentukan waktunya (kiamat).” Ia (Iblis) berkata, “Tuhanku, karena Engkau telah menyesatkanku, sungguh aku akan menjadikan (kejahatan) terasa indah bagi mereka di bumi dan sungguh aku akan menyesatkan mereka semua, kecuali hamba-hamba-Mu yang terpilih (karena keikhlasannya) di antara mereka.” Dia (Allah) berfirman, “Ini adalah jalan lurus yang Aku jamin (ditunjukkan kepada hamba-hamba-Ku itu). Sesungguhnya kamu (Iblis) tidak kuasa atas hamba-hamba-Ku kecuali mereka yang mengikutimu, yaitu orang-orang yang sesat.” Sesungguhnya (neraka) Jahanam benar-benar (tempat) yang telah dijanjikan untuk mereka (pengikut setan) semua. Ia (Jahanam) mempunyai tujuh pintu. Setiap pintu (telah ditetapkan) untuk golongan tertentu dari mereka. Sesungguhnya orang-orang yang bertakwa berada dalam (surga yang penuh) taman-taman dan mata air. (Allah berfirman,) “Masuklah ke dalamnya dengan sejahtera dan aman.” Kami mencabut segala rasa dendam yang ada dalam hati mereka. Mereka bersaudara (dan) duduk berhadap-hadapan di atas dipan. Mereka tidak merasa lelah di dalamnya dan tidak akan dikeluarkan darinya.

- **S3 15:26–48 (EN) — rasio kata 1.000, rasio isi 1.000 — IDENTIK**
  - LIVE: And We did certainly create man out of clay from an altered black mud. And the jinn We created before from scorching fire. And [mention, O Muhammad], when your Lord said to the angels, "I will create a human being out of clay from an altered black mud. And when I have proportioned him and breathed into him of My [created] soul, then fall down to him in prostration." So the angels prostrated - all of them entirely, Except Iblees, he refused to be with those who prostrated. [Allah] said, O Iblees, what is [the matter] with you that you are not with those who prostrate?" He said, "Never would I prostrate to a human whom You created out of clay from an altered black mud." [Allah] said, "Then get out of it, for indeed, you are expelled. And indeed, upon you is the curse until the Day of Recompense." He said, "My Lord, then reprieve me until the Day they are resurrected." [Allah] said, "So indeed, you are of those reprieved Until the Day of the time well-known." [Iblees] said, "My Lord, because You have put me in error, I will surely make [disobedience] attractive to them on earth, and I will mislead them all Except, among them, Your chosen servants." [Allah] said, "This is a path [of return] to Me [that is] straight. Indeed, My servants - no authority will you have over them, except those who follow you of the deviators. And indeed, Hell is the promised place for them all. It has seven gates; for every gate is of them a portion designated." Indeed, the righteous will be within gardens and springs. [Having been told], "Enter it in peace, safe [and secure]." And We will remove whatever is in their breasts of resentment, [so they will be] brothers, on thrones facing each other. No fatigue will touch them therein, nor from it will they [ever] be removed.
  - ACUAN: And We did certainly create man out of clay from an altered black mud. And the jinn We created before from scorching fire. And [mention, O Muhammad], when your Lord said to the angels, "I will create a human being out of clay from an altered black mud. And when I have proportioned him and breathed into him of My [created] soul, then fall down to him in prostration." So the angels prostrated - all of them entirely, Except Iblees, he refused to be with those who prostrated. [Allah] said, O Iblees, what is [the matter] with you that you are not with those who prostrate?" He said, "Never would I prostrate to a human whom You created out of clay from an altered black mud." [Allah] said, "Then get out of it, for indeed, you are expelled. And indeed, upon you is the curse until the Day of Recompense." He said, "My Lord, then reprieve me until the Day they are resurrected." [Allah] said, "So indeed, you are of those reprieved Until the Day of the time well-known." [Iblees] said, "My Lord, because You have put me in error, I will surely make [disobedience] attractive to them on earth, and I will mislead them all Except, among them, Your chosen servants." [Allah] said, "This is a path [of return] to Me [that is] straight. Indeed, My servants - no authority will you have over them, except those who follow you of the deviators. And indeed, Hell is the promised place for them all. It has seven gates; for every gate is of them a portion designated." Indeed, the righteous will be within gardens and springs. [Having been told], "Enter it in peace, safe [and secure]." And We will remove whatever is in their breasts of resentment, [so they will be] brothers, on thrones facing each other. No fatigue will touch them therein, nor from it will they [ever] be removed.

- **S4 15:49–77 (ID) — rasio kata 0.523, rasio isi 0.721 — redaksi berbeda (parafrase/pilihan kata)**
  - GANTI: «hamba-hamba-Ku,» → «hamba-hamba-Ku»
  - GANTI: «Aku-lah» → «Akulah»
  - GANTI: «Penyayang,» → «Penyayang»
  - GANTI: «azab-Ku adalah» → «siksaan-Kulah»
  - GANTI: «Dan kabarkanlah» → «Kabarkanlah (Nabi Muhammad)»
  - GANTI: «tamu-tamu Ibrahim. Ketika» → «tamu Ibrahim (malaikat) ketika»
  - GANTI: «masuk» → «berkunjung»
  - GANTI: «tempatnya,» → «(kediaman)-nya,»
  - GANTI: «mereka mengucapkan: "Salaam". Berkata Ibrahim: "Sesungguhnya» → «mengucapkan, “Salam.” Dia (Ibrahim) berkata, “Sesungguhnya»
  - GANTI: «kepadamu". Mereka berkata: "Janganlah kamu» → «kepadamu.” (Mereka) berkata, “Janganlah»
  - GANTI: «takut,» → «takut (karena)»
  - GANTI: «(kelahiran seorang)» → «(kelahiran)»
  - HAPUS: «(yang akan menjadi) orang»
  - GANTI: «alim". Berkata Ibrahim: "Apakah» → «alim (Ishaq).” Dia (Ibrahim) berkata, “Benarkah»
  - GANTI: «kepadaku» → «kepadaku,»
  - GANTI: «lanjut, maka» → «lanjut. Maka,»
  - GANTI: «cara bagaimanakah (terlaksananya) berita gembira yang» → «(cara) apa»
  - GANTI: «kabarkan ini?"» → «memberi kabar gembira?”»
  - GANTI: «menjawab: "Kami» → «menjawab, “Kami»
  - GANTI: «benar, maka» → «benar. Maka,»
  - GANTI: «kamu» → «engkau»
  - GANTI: «orang-orang» → «orang»
  - GANTI: «asa". Ibrahim berkata: "Tidak ada» → «asa.” Dia (Ibrahim) berkata, “Adakah»
  - GANTI: «Tuhan-nya, kecuali orang-orang» → «Tuhannya selain orang»
  - GANTI: «sesat". Berkata (pula) Ibrahim: "Apakah urusanmu yang penting (selain itu), hai» → «sesat?” Dia (Ibrahim) bertanya, “Apa urusan pentingmu, wahai»
  - GANTI: «utusan?"» → «utusan?”»
  - GANTI: «menjawab: "Kami sesungguhnya» → «menjawab, “Sesungguhnya kami»
  - GANTI: «berdosa,» → «berdosa (untuk menyiksanya),»
  - GANTI: «Luth beserta pengikut-pengikutnya.» → «para pengikut Lut.»
  - GANTI: «Kami akan» → «kami pasti»
  - GANTI: «semuanya,» → «semua,»
  - GANTI: «menentukan,» → «menentukan»
  - GANTI: «ia itu» → «dia»
  - GANTI: «orang-orang» → «(orang-orang kafir)»
  - GANTI: «tertinggal (bersama-sama dengan orang kafir lainnya)". Maka tatkala» → «tertinggal.” Maka, ketika»
  - GANTI: «kaum Luth, beserta» → «para»
  - GANTI: «pengikutnya, ia berkata: "Sesungguhnya» → «Lut, dia berkata, “Sesungguhnya»
  - HAPUS: «adalah»
  - HAPUS: «dikenal". Para utusan menjawab: "Sebenarnya»
  - GANTI: «ini» → «kenal.” Mereka (para utusan) menjawab, “Kami justru»
  - HAPUS: «dengan»
  - GANTI: «Dan kami» → «Kami»
  - GANTI: «kebenaran dan sesungguhnya» → «kebenaran. Sesungguhnya»
  - HAPUS: «betul-betul»
  - TAMBAH: «yang»
  - GANTI: «Maka» → «Maka,»
  - GANTI: «kamu di» → «pada»
  - GANTI: «dengan membawa keluargamu,» → «beserta keluargamu»
  - GANTI: «ikutlah» → «ikutilah»
  - GANTI: «belakang dan janganlah seorangpun» → «belakang. Jangan seorang pun»
  - GANTI: «kebelakang» → «ke belakang»
  - GANTI: «di perintahkan kepadamu". Dan telah» → «diperintahkan kepadamu.” Telah»
  - GANTI: «(Luth) perkara itu, yaitu» → «(Lut) keputusan itu»
  - TAMBAH: «akhirnya»
  - GANTI: «di» → «pada»
  - GANTI: «Dan datanglah» → «Datanglah»
  - GANTI: «Luth)» → «Lut)»
  - GANTI: «(karena)» → «(karena»
  - GANTI: «tamu-tamu itu. Luth berkata: "Sesungguhnya» → «tamu itu). Dia (Lut) berkata, “Sesungguhnya»
  - GANTI: «tamuku; maka janganlah kamu memberi malu (kepadaku), dan bertakwalah» → «tamuku. Maka, jangan mempermalukanku. Bertakwalah»
  - GANTI: «janganlah kamu membuat aku terhina".» → «jangan membuatku terhina.”»
  - GANTI: «berkata: "Dan bukankah» → «berkata, “Bukankah»
  - GANTI: «dari (melindungi) manusia?" Luth berkata: "Inilah puteri-puteriku (kawinlah dengan mereka),» → «(menerima) manusia (para tamu)?” Dia (Lut) berkata, “Mereka itulah putri-putri (negeri)-ku. (Nikahilah mereka)»
  - GANTI: «(secara yang halal)".» → «(memenuhi nafsu syahwatmu).”»
  - GANTI: «berfirman): "Demi» → «berfirman,) “Demi»
  - GANTI: «(Muhammad), sesungguhnya» → «(Nabi Muhammad), sungguh,»
  - HAPUS: «di»
  - GANTI: «(kesesatan)". Maka» → «(demi melampiaskan hawa nafsu).” Maka,»
  - GANTI: «mengguntur,» → «mengguntur»
  - HAPUS: «akan»
  - GANTI: «Maka» → «Maka,»
  - GANTI: «jadikan bahagian atas kota itu terbalik ke bawah» → «menjungkirbalikkan (negeri itu)»
  - GANTI: «hujani» → «menghujani»
  - HAPUS: «batu dari»
  - GANTI: «keras.» → «membatu.»
  - GANTI: «tanda-tanda. Dan sesungguhnya kota» → «(dengan saksama) tanda-tanda (itu). Sesungguhnya (negeri)»
  - GANTI: «tanda-tanda» → «tanda»
  - GANTI: «yang beriman.» → «mukmin.»
  - LIVE: Kabarkanlah kepada hamba-hamba-Ku, bahwa sesungguhnya Aku-lah Yang Maha Pengampun lagi Maha Penyayang, dan bahwa sesungguhnya azab-Ku adalah azab yang sangat pedih. Dan kabarkanlah kepada mereka tentang tamu-tamu Ibrahim. Ketika mereka masuk ke tempatnya, lalu mereka mengucapkan: "Salaam". Berkata Ibrahim: "Sesungguhnya kami merasa takut kepadamu". Mereka berkata: "Janganlah kamu merasa takut, sesungguhnya kami memberi kabar gembira kepadamu dengan (kelahiran seorang) anak laki-laki (yang akan menjadi) orang yang alim". Berkata Ibrahim: "Apakah kamu memberi kabar gembira kepadaku padahal usiaku telah lanjut, maka dengan cara bagaimanakah (terlaksananya) berita gembira yang kamu kabarkan ini?" Mereka menjawab: "Kami menyampaikan kabar gembira kepadamu dengan benar, maka janganlah kamu termasuk orang-orang yang berputus asa". Ibrahim berkata: "Tidak ada orang yang berputus asa dari rahmat Tuhan-nya, kecuali orang-orang yang sesat". Berkata (pula) Ibrahim: "Apakah urusanmu yang penting (selain itu), hai para utusan?" Mereka menjawab: "Kami sesungguhnya diutus kepada kaum yang berdosa, kecuali Luth beserta pengikut-pengikutnya. Sesungguhnya Kami akan menyelamatkan mereka semuanya, kecuali istrinya. Kami telah menentukan, bahwa sesungguhnya ia itu termasuk orang-orang yang tertinggal (bersama-sama dengan orang kafir lainnya)". Maka tatkala para utusan itu datang kepada kaum Luth, beserta pengikut pengikutnya, ia berkata: "Sesungguhnya kamu adalah orang-orang yang tidak dikenal". Para utusan menjawab: "Sebenarnya kami ini datang kepadamu dengan membawa azab yang selalu mereka dustakan. Dan kami datang kepadamu membawa kebenaran dan sesungguhnya kami betul-betul orang-orang benar. Maka pergilah kamu di akhir malam dengan membawa keluargamu, dan ikutlah mereka dari belakang dan janganlah seorangpun di antara kamu menoleh kebelakang dan teruskanlah perjalanan ke tempat yang di perintahkan kepadamu". Dan telah Kami wahyukan kepadanya (Luth) perkara itu, yaitu bahwa mereka akan ditumpas habis di waktu subuh. Dan datanglah penduduk kota itu (ke rumah Luth) dengan gembira (karena) kedatangan tamu-tamu itu. Luth berkata: "Sesungguhnya mereka adalah tamuku; maka janganlah kamu memberi malu (kepadaku), dan bertakwalah kepada Allah dan janganlah kamu membuat aku terhina". Mereka berkata: "Dan bukankah kami telah melarangmu dari (melindungi) manusia?" Luth berkata: "Inilah puteri-puteriku (kawinlah dengan mereka), jika kamu hendak berbuat (secara yang halal)". (Allah berfirman): "Demi umurmu (Muhammad), sesungguhnya mereka terombang-ambing di dalam kemabukan (kesesatan)". Maka mereka dibinasakan oleh suara keras yang mengguntur, ketika matahari akan terbit. Maka Kami jadikan bahagian atas kota itu terbalik ke bawah dan Kami hujani mereka dengan batu dari tanah yang keras. Sesungguhnya pada yang demikian itu benar-benar terdapat tanda-tanda (kekuasaan Allah) bagi orang-orang yang memperhatikan tanda-tanda. Dan sesungguhnya kota itu benar-benar terletak di jalan yang masih tetap (dilalui manusia). Sesungguhnya pada yang demikian itu benar-benar terdapat tanda-tanda (kekuasaan Allah) bagi orang-orang yang beriman.
  - ACUAN: Kabarkanlah kepada hamba-hamba-Ku bahwa sesungguhnya Akulah Yang Maha Pengampun lagi Maha Penyayang dan bahwa sesungguhnya siksaan-Kulah azab yang sangat pedih. Kabarkanlah (Nabi Muhammad) kepada mereka tentang tamu Ibrahim (malaikat) ketika mereka berkunjung ke (kediaman)-nya, lalu mengucapkan, “Salam.” Dia (Ibrahim) berkata, “Sesungguhnya kami merasa takut kepadamu.” (Mereka) berkata, “Janganlah merasa takut (karena) sesungguhnya kami memberi kabar gembira kepadamu dengan (kelahiran) anak laki-laki yang alim (Ishaq).” Dia (Ibrahim) berkata, “Benarkah kamu memberi kabar gembira kepadaku, padahal usiaku telah lanjut. Maka, dengan (cara) apa kamu memberi kabar gembira?” Mereka menjawab, “Kami menyampaikan kabar gembira kepadamu dengan benar. Maka, janganlah engkau termasuk orang yang berputus asa.” Dia (Ibrahim) berkata, “Adakah orang yang berputus asa dari rahmat Tuhannya selain orang yang sesat?” Dia (Ibrahim) bertanya, “Apa urusan pentingmu, wahai para utusan?” Mereka menjawab, “Sesungguhnya kami diutus kepada kaum yang berdosa (untuk menyiksanya), kecuali para pengikut Lut. Sesungguhnya kami pasti menyelamatkan mereka semua, kecuali istrinya. Kami telah menentukan bahwa sesungguhnya dia termasuk (orang-orang kafir) yang tertinggal.” Maka, ketika para utusan itu datang kepada para pengikut Lut, dia berkata, “Sesungguhnya kamu orang-orang yang tidak kami kenal.” Mereka (para utusan) menjawab, “Kami justru datang kepadamu membawa azab yang selalu mereka dustakan. Kami datang kepadamu membawa kebenaran. Sesungguhnya kami orang-orang yang benar. Maka, pergilah pada akhir malam beserta keluargamu dan ikutilah mereka dari belakang. Jangan seorang pun di antara kamu menoleh ke belakang dan teruskanlah perjalanan ke tempat yang diperintahkan kepadamu.” Telah Kami wahyukan kepadanya (Lut) keputusan itu bahwa akhirnya mereka akan ditumpas habis pada waktu subuh. Datanglah penduduk kota itu (ke rumah Lut) dengan gembira (karena kedatangan tamu itu). Dia (Lut) berkata, “Sesungguhnya mereka adalah tamuku. Maka, jangan mempermalukanku. Bertakwalah kepada Allah dan jangan membuatku terhina.” Mereka berkata, “Bukankah kami telah melarangmu (menerima) manusia (para tamu)?” Dia (Lut) berkata, “Mereka itulah putri-putri (negeri)-ku. (Nikahilah mereka) jika kamu hendak berbuat (memenuhi nafsu syahwatmu).” (Allah berfirman,) “Demi umurmu (Nabi Muhammad), sungguh, mereka terombang-ambing dalam kemabukan (demi melampiaskan hawa nafsu).” Maka, mereka dibinasakan oleh suara keras yang mengguntur ketika matahari terbit. Maka, Kami menjungkirbalikkan (negeri itu) dan Kami menghujani mereka dengan tanah yang membatu. Sesungguhnya pada yang demikian itu benar-benar terdapat tanda-tanda (kekuasaan Allah) bagi orang-orang yang memperhatikan (dengan saksama) tanda-tanda (itu). Sesungguhnya (negeri) itu benar-benar terletak di jalan yang masih tetap (dilalui manusia). Sesungguhnya pada yang demikian itu benar-benar terdapat tanda (kekuasaan Allah) bagi orang-orang mukmin.

- **S4 15:49–77 (EN) — rasio kata 1.000, rasio isi 1.000 — IDENTIK**
  - LIVE: [O Muhammad], inform My servants that it is I who am the Forgiving, the Merciful. And that it is My punishment which is the painful punishment. And inform them about the guests of Abraham, When they entered upon him and said, "Peace." [Abraham] said, "Indeed, we are fearful of you." [The angels] said, "Fear not. Indeed, we give you good tidings of a learned boy." He said, "Have you given me good tidings although old age has come upon me? Then of what [wonder] do you inform?" They said, "We have given you good tidings in truth, so do not be of the despairing." He said, "And who despairs of the mercy of his Lord except for those astray?" [Abraham] said, "Then what is your business [here], O messengers?" They said, "Indeed, we have been sent to a people of criminals, Except the family of Lot; indeed, we will save them all Except his wife." Allah decreed that she is of those who remain behind. And when the messengers came to the family of Lot, He said, "Indeed, you are people unknown." They said, "But we have come to you with that about which they were disputing, And we have come to you with truth, and indeed, we are truthful. So set out with your family during a portion of the night and follow behind them and let not anyone among you look back and continue on to where you are commanded." And We conveyed to him [the decree] of that matter: that those [sinners] would be eliminated by early morning. And the people of the city came rejoicing. [Lot] said, "Indeed, these are my guests, so do not shame me. And fear Allah and do not disgrace me." They said, "Have we not forbidden you from [protecting] people?" [Lot] said, "These are my daughters - if you would be doers [of lawful marriage]." By your life, [O Muhammad], indeed they were, in their intoxication, wandering blindly. So the shriek seized them at sunrise. And We made the highest part [of the city] its lowest and rained upon them stones of hard clay. Indeed in that are signs for those who discern. And indeed, those cities are [situated] on an established road. Indeed in that is a sign for the believers.
  - ACUAN: [O Muhammad], inform My servants that it is I who am the Forgiving, the Merciful. And that it is My punishment which is the painful punishment. And inform them about the guests of Abraham, When they entered upon him and said, "Peace." [Abraham] said, "Indeed, we are fearful of you." [The angels] said, "Fear not. Indeed, we give you good tidings of a learned boy." He said, "Have you given me good tidings although old age has come upon me? Then of what [wonder] do you inform?" They said, "We have given you good tidings in truth, so do not be of the despairing." He said, "And who despairs of the mercy of his Lord except for those astray?" [Abraham] said, "Then what is your business [here], O messengers?" They said, "Indeed, we have been sent to a people of criminals, Except the family of Lot; indeed, we will save them all Except his wife." Allah decreed that she is of those who remain behind. And when the messengers came to the family of Lot, He said, "Indeed, you are people unknown." They said, "But we have come to you with that about which they were disputing, And we have come to you with truth, and indeed, we are truthful. So set out with your family during a portion of the night and follow behind them and let not anyone among you look back and continue on to where you are commanded." And We conveyed to him [the decree] of that matter: that those [sinners] would be eliminated by early morning. And the people of the city came rejoicing. [Lot] said, "Indeed, these are my guests, so do not shame me. And fear Allah and do not disgrace me." They said, "Have we not forbidden you from [protecting] people?" [Lot] said, "These are my daughters - if you would be doers [of lawful marriage]." By your life, [O Muhammad], indeed they were, in their intoxication, wandering blindly. So the shriek seized them at sunrise. And We made the highest part [of the city] its lowest and rained upon them stones of hard clay. Indeed in that are signs for those who discern. And indeed, those cities are [situated] on an established road. Indeed in that is a sign for the believers.

- **S5 15:78–84 (ID) — rasio kata 0.582, rasio isi 0.655 — redaksi berbeda (parafrase/pilihan kata)**
  - GANTI: «Dan sesungguhnya adalah» → «Sesungguhnya»
  - GANTI: «kaum» → «orang-orang»
  - GANTI: «zalim, maka» → «zalim. Maka,»
  - GANTI: «Dan sesungguhnya» → «Sesungguhnya»
  - GANTI: «kota» → «(negeri)»
  - HAPUS: «benar-benar»
  - TAMBAH: «satu jalur»
  - GANTI: «umum yang terang. Dan sesungguhnya penduduk-penduduk kota Al» → «raya. Sesungguhnya penduduk (negeri)»
  - TAMBAH: «benar-benar»
  - GANTI: «rasul-rasul, dan» → «para rasul (mereka),»
  - GANTI: «daripadanya, dan mereka» → «darinya. Mereka»
  - TAMBAH: «gunung-gunung (batu) menjadi»
  - HAPUS: «dari gunung-gunung batu»
  - TAMBAH: «rasa»
  - GANTI: «Maka» → «Kemudian»
  - GANTI: «di waktu pagi, maka tak dapat menolong mereka,» → «pada pagi hari, sehingga tidak berguna bagi mereka»
  - LIVE: Dan sesungguhnya adalah penduduk Aikah itu benar-benar kaum yang zalim, maka Kami membinasakan mereka. Dan sesungguhnya kedua kota itu benar-benar terletak di jalan umum yang terang. Dan sesungguhnya penduduk-penduduk kota Al Hijr telah mendustakan rasul-rasul, dan Kami telah mendatangkan kepada mereka tanda-tanda (kekuasaan) Kami, tetapi mereka selalu berpaling daripadanya, dan mereka memahat rumah-rumah dari gunung-gunung batu (yang didiami) dengan aman. Maka mereka dibinasakan oleh suara keras yang mengguntur di waktu pagi, maka tak dapat menolong mereka, apa yang telah mereka usahakan.
  - ACUAN: Sesungguhnya penduduk Aikah itu benar-benar orang-orang yang zalim. Maka, Kami membinasakan mereka. Sesungguhnya kedua (negeri) itu terletak di satu jalur jalan raya. Sesungguhnya penduduk (negeri) Hijr benar-benar telah mendustakan para rasul (mereka), Kami telah mendatangkan kepada mereka tanda-tanda (kekuasaan) Kami, tetapi mereka selalu berpaling darinya. Mereka memahat gunung-gunung (batu) menjadi rumah-rumah (yang didiami) dengan rasa aman. Kemudian mereka dibinasakan oleh suara keras yang mengguntur pada pagi hari, sehingga tidak berguna bagi mereka apa yang telah mereka usahakan.

- **S5 15:78–84 (EN) — rasio kata 1.000, rasio isi 1.000 — IDENTIK**
  - LIVE: And the companions of the thicket were [also] wrongdoers. So We took retribution from them, and indeed, both [cities] are on a clear highway. And certainly did the companions of Thamud deny the messengers. And We gave them Our signs, but from them they were turning away. And they used to carve from the mountains, houses, feeling secure. But the shriek seized them at early morning. So nothing availed them [from] what they used to earn.
  - ACUAN: And the companions of the thicket were [also] wrongdoers. So We took retribution from them, and indeed, both [cities] are on a clear highway. And certainly did the companions of Thamud deny the messengers. And We gave them Our signs, but from them they were turning away. And they used to carve from the mountains, houses, feeling secure. But the shriek seized them at early morning. So nothing availed them [from] what they used to earn.

- **S6 15:85–99 (ID) — rasio kata 0.645, rasio isi 0.754 — redaksi berbeda (parafrase/pilihan kata)**
  - HAPUS: «Dan tidaklah»
  - GANTI: «ciptakan» → «tidak menciptakan»
  - GANTI: «dan» → «serta»
  - GANTI: «Dan sesungguhnya saat (kiamat) itu» → «Sesungguhnya kiamat»
  - GANTI: «datang, maka» → «datang. Maka,»
  - GANTI: «Tuhanmu, Dialah» → «Tuhanmulah»
  - GANTI: «Dan sesungguhnya» → «Sungguh,»
  - GANTI: «telah berikan» → «benar-benar menganugerahkan»
  - GANTI: «ayat» → «(ayat)»
  - GANTI: «dibaca» → «(dibaca)»
  - GANTI: «Al Quran» → «Al-Qur’an»
  - GANTI: «Janganlah» → «Jangan»
  - GANTI: «kamu menunjukkan» → «engkau (Nabi Muhammad) menujukan»
  - GANTI: «kepada» → «(tergiur) pada»
  - GANTI: «(orang-orang kafir itu), dan janganlah kamu» → «(orang kafir). Jangan engkau»
  - GANTI: «terhadap» → «atas (kesesatan)»
  - GANTI: «berendah dirilah kamu» → «berendahhatilah engkau»
  - GANTI: «yang beriman. Dan katakanlah: "Sesungguhnya» → «mukmin. Katakanlah (Nabi Muhammad), “Sesungguhnya»
  - GANTI: «menjelaskan".» → «jelas.”»
  - TAMBAH: «(juga)»
  - GANTI: «orang-orang» → «orang»
  - GANTI: «membagi-bagi» → «memilah-milah»
  - GANTI: «Al Quran» → «Al-Qur’an»
  - GANTI: «Maka» → «Maka,»
  - GANTI: «kerjakan dahulu. Maka» → «kerjakan. Maka,»
  - GANTI: «olehmu» → «(Nabi Muhammad)»
  - GANTI: «(kepadamu)» → «kepadamu»
  - HAPUS: «yang»
  - TAMBAH: «cukuplah»
  - GANTI: «memelihara kamu daripada» → «yang memeliharamu (Nabi Muhammad) dari»
  - GANTI: «orang-orang» → «orang»
  - GANTI: «memperolok-olokkan (kamu), (Yaitu) orang-orang» → «memperolok-olokkan(-mu), (yaitu) orang»
  - GANTI: «yang lain di samping Allah; maka mereka» → «selain Allah. Mereka»
  - GANTI: «(akibat-akibatnya). Dan» → «(akibatnya). Sungguh,»
  - GANTI: «sungguh-sungguh mengetahui,» → «benar-benar mengetahui»
  - TAMBAH: «(gundah dan sedih)»
  - GANTI: «ucapkan, maka» → «ucapkan. Maka,»
  - GANTI: «kamu di antara» → «engkau termasuk»
  - GANTI: «bersujud (shalat),» → «sujud (salat),»
  - GANTI: «yang diyakini (ajal).» → «kepastian (kematian).»
  - LIVE: Dan tidaklah Kami ciptakan langit dan bumi dan apa yang ada di antara keduanya, melainkan dengan benar. Dan sesungguhnya saat (kiamat) itu pasti akan datang, maka maafkanlah (mereka) dengan cara yang baik. Sesungguhnya Tuhanmu, Dialah Yang Maha Pencipta lagi Maha Mengetahui. Dan sesungguhnya Kami telah berikan kepadamu tujuh ayat yang dibaca berulang-ulang dan Al Quran yang agung. Janganlah sekali-kali kamu menunjukkan pandanganmu kepada kenikmatan hidup yang telah Kami berikan kepada beberapa golongan di antara mereka (orang-orang kafir itu), dan janganlah kamu bersedih hati terhadap mereka dan berendah dirilah kamu terhadap orang-orang yang beriman. Dan katakanlah: "Sesungguhnya aku adalah pemberi peringatan yang menjelaskan". Sebagaimana (Kami telah memberi peringatan), Kami telah menurunkan (azab) kepada orang-orang yang membagi-bagi (Kitab Allah), (yaitu) orang-orang yang telah menjadikan Al Quran itu terbagi-bagi. Maka demi Tuhanmu, Kami pasti akan menanyai mereka semua, tentang apa yang telah mereka kerjakan dahulu. Maka sampaikanlah olehmu secara terang-terangan segala apa yang diperintahkan (kepadamu) dan berpalinglah dari orang-orang yang musyrik. Sesungguhnya Kami memelihara kamu daripada (kejahatan) orang-orang yang memperolok-olokkan (kamu), (Yaitu) orang-orang yang menganggap adanya tuhan yang lain di samping Allah; maka mereka kelak akan mengetahui (akibat-akibatnya). Dan Kami sungguh-sungguh mengetahui, bahwa dadamu menjadi sempit disebabkan apa yang mereka ucapkan, maka bertasbihlah dengan memuji Tuhanmu dan jadilah kamu di antara orang-orang yang bersujud (shalat), dan sembahlah Tuhanmu sampai datang kepadamu yang diyakini (ajal).
  - ACUAN: Kami tidak menciptakan langit dan bumi serta apa yang ada di antara keduanya, melainkan dengan benar. Sesungguhnya kiamat pasti akan datang. Maka, maafkanlah (mereka) dengan cara yang baik. Sesungguhnya Tuhanmulah Yang Maha Pencipta lagi Maha Mengetahui. Sungguh, Kami benar-benar menganugerahkan kepadamu tujuh (ayat) yang (dibaca) berulang-ulang dan Al-Qur’an yang agung. Jangan sekali-kali engkau (Nabi Muhammad) menujukan pandanganmu (tergiur) pada kenikmatan hidup yang telah Kami berikan kepada beberapa golongan di antara mereka (orang kafir). Jangan engkau bersedih hati atas (kesesatan) mereka dan berendahhatilah engkau terhadap orang-orang mukmin. Katakanlah (Nabi Muhammad), “Sesungguhnya aku adalah pemberi peringatan yang jelas.” Sebagaimana (Kami telah memberi peringatan), Kami (juga) telah menurunkan (azab) kepada orang yang memilah-milah (Kitab Allah), (yaitu) orang-orang yang telah menjadikan Al-Qur’an itu terbagi-bagi. Maka, demi Tuhanmu, Kami pasti akan menanyai mereka semua, tentang apa yang telah mereka kerjakan. Maka, sampaikanlah (Nabi Muhammad) secara terang-terangan segala apa yang diperintahkan kepadamu dan berpalinglah dari orang-orang musyrik. Sesungguhnya cukuplah Kami yang memeliharamu (Nabi Muhammad) dari (kejahatan) orang yang memperolok-olokkan(-mu), (yaitu) orang yang menganggap adanya tuhan selain Allah. Mereka kelak akan mengetahui (akibatnya). Sungguh, Kami benar-benar mengetahui bahwa dadamu menjadi sempit (gundah dan sedih) disebabkan apa yang mereka ucapkan. Maka, bertasbihlah dengan memuji Tuhanmu dan jadilah engkau termasuk orang-orang yang sujud (salat), dan sembahlah Tuhanmu sampai datang kepadamu kepastian (kematian).

- **S6 15:85–99 (EN) — rasio kata 1.000, rasio isi 1.000 — IDENTIK**
  - LIVE: And We have not created the heavens and earth and that between them except in truth. And indeed, the Hour is coming; so forgive with gracious forgiveness. Indeed, your Lord - He is the Knowing Creator. And We have certainly given you, [O Muhammad], seven of the often repeated [verses] and the great Qur'an. Do not extend your eyes toward that by which We have given enjoyment to [certain] categories of the disbelievers, and do not grieve over them. And lower your wing to the believers And say, "Indeed, I am the clear warner" - Just as We had revealed [scriptures] to the separators Who have made the Qur'an into portions. So by your Lord, We will surely question them all About what they used to do. Then declare what you are commanded and turn away from the polytheists. Indeed, We are sufficient for you against the mockers Who make [equal] with Allah another deity. But they are going to know. And We already know that your breast is constrained by what they say. So exalt [Allah] with praise of your Lord and be of those who prostrate [to Him]. And worship your Lord until there comes to you the certainty (death).
  - ACUAN: And We have not created the heavens and earth and that between them except in truth. And indeed, the Hour is coming; so forgive with gracious forgiveness. Indeed, your Lord - He is the Knowing Creator. And We have certainly given you, [O Muhammad], seven of the often repeated [verses] and the great Qur'an. Do not extend your eyes toward that by which We have given enjoyment to [certain] categories of the disbelievers, and do not grieve over them. And lower your wing to the believers And say, "Indeed, I am the clear warner" - Just as We had revealed [scriptures] to the separators Who have made the Qur'an into portions. So by your Lord, We will surely question them all About what they used to do. Then declare what you are commanded and turn away from the polytheists. Indeed, We are sufficient for you against the mockers Who make [equal] with Allah another deity. But they are going to know. And We already know that your breast is constrained by what they say. So exalt [Allah] with praise of your Lord and be of those who prostrate [to Him]. And worship your Lord until there comes to you the certainty (death).

### 5.2 sajdahIslahi (QS 32, 6 segmen)

- **S1 32:1–3 (ID) — rasio kata 0.966, rasio isi 1.000 — tanda-baca/kapitalisasi saja**
  - GANTI: «Al-Qur'an» → «Al-Qur’an»
  - GANTI: «Al-Qur'an» → «Al-Qur’an»
  - LIVE: Alif Lām Mīm. Turunnya Al-Qur'an yang tidak ada keraguan di dalamnya berasal dari Tuhan semesta alam. Akan tetapi, mengapa mereka (orang kafir) mengatakan, “Dia (Nabi Muhammad) telah mengada-adakannya.” Sebaliknya, Al-Qur'an itulah kebenaran (yang datang) dari Tuhanmu agar engkau memberi peringatan kepada kaum yang sama sekali belum pernah didatangi seorang pemberi peringatan sebelum engkau. (Demikian ini) agar mereka mendapat petunjuk.
  - ACUAN: Alif Lām Mīm. Turunnya Al-Qur’an yang tidak ada keraguan di dalamnya berasal dari Tuhan semesta alam. Akan tetapi, mengapa mereka (orang kafir) mengatakan, “Dia (Nabi Muhammad) telah mengada-adakannya.” Sebaliknya, Al-Qur’an itulah kebenaran (yang datang) dari Tuhanmu agar engkau memberi peringatan kepada kaum yang sama sekali belum pernah didatangi seorang pemberi peringatan sebelum engkau. (Demikian ini) agar mereka mendapat petunjuk.

- **S1 32:1–3 (EN) — rasio kata 1.000, rasio isi 1.000 — IDENTIK**
  - LIVE: Alif, Lam, Meem. [This is] the revelation of the Book about which there is no doubt from the Lord of the worlds. Or do they say, "He invented it"? Rather, it is the truth from your Lord, [O Muhammad], that you may warn a people to whom no warner has come before you [so] perhaps they will be guided.
  - ACUAN: Alif, Lam, Meem. [This is] the revelation of the Book about which there is no doubt from the Lord of the worlds. Or do they say, "He invented it"? Rather, it is the truth from your Lord, [O Muhammad], that you may warn a people to whom no warner has come before you [so] perhaps they will be guided.

- **S2 32:4–9 (ID) — rasio kata 0.988, rasio isi 0.989 — ejaan MahaX (cetak 2019: 'MahaX' satu kata; live 'Maha X' dua kata)**
  - GANTI: «Maha Perkasa» → «Mahaperkasa»
  - LIVE: Allah adalah Zat yang menciptakan langit dan bumi serta apa yang ada di antara keduanya dalam enam masa, kemudian Dia bersemayam di atas ‘Arasy. Bagimu tidak ada seorang pun pelindung dan pemberi syafaat selain Dia. Maka, apakah kamu tidak memperhatikan? Dia mengatur segala urusan dari langit ke bumi, kemudian (segala urusan) itu naik kepada-Nya pada hari yang kadarnya (lamanya) adalah seribu tahun menurut perhitunganmu. Itu adalah (Tuhan) yang mengetahui yang gaib dan yang nyata, Yang Maha Perkasa lagi Maha Penyayang. (Dia juga) yang memperindah segala sesuatu yang Dia ciptakan dan memulai penciptaan manusia dari tanah. Kemudian, Dia menjadikan keturunannya dari sari pati air yang hina (air mani). Kemudian, Dia menyempurnakannya dan meniupkan roh (ciptaan)-Nya ke dalam (tubuh)-nya. Dia menjadikan pendengaran, penglihatan, dan hati nurani untukmu. Sedikit sekali kamu bersyukur.
  - ACUAN: Allah adalah Zat yang menciptakan langit dan bumi serta apa yang ada di antara keduanya dalam enam masa, kemudian Dia bersemayam di atas ‘Arasy. Bagimu tidak ada seorang pun pelindung dan pemberi syafaat selain Dia. Maka, apakah kamu tidak memperhatikan? Dia mengatur segala urusan dari langit ke bumi, kemudian (segala urusan) itu naik kepada-Nya pada hari yang kadarnya (lamanya) adalah seribu tahun menurut perhitunganmu. Itu adalah (Tuhan) yang mengetahui yang gaib dan yang nyata, Yang Mahaperkasa lagi Maha Penyayang. (Dia juga) yang memperindah segala sesuatu yang Dia ciptakan dan memulai penciptaan manusia dari tanah. Kemudian, Dia menjadikan keturunannya dari sari pati air yang hina (air mani). Kemudian, Dia menyempurnakannya dan meniupkan roh (ciptaan)-Nya ke dalam (tubuh)-nya. Dia menjadikan pendengaran, penglihatan, dan hati nurani untukmu. Sedikit sekali kamu bersyukur.

- **S2 32:4–9 (EN) — rasio kata 1.000, rasio isi 1.000 — IDENTIK**
  - LIVE: It is Allah who created the heavens and the earth and whatever is between them in six days; then He established Himself above the Throne. You have not besides Him any protector or any intercessor; so will you not be reminded? He arranges [each] matter from the heaven to the earth; then it will ascend to Him in a Day, the extent of which is a thousand years of those which you count. That is the Knower of the unseen and the witnessed, the Exalted in Might, the Merciful, Who perfected everything which He created and began the creation of man from clay. Then He made his posterity out of the extract of a liquid disdained. Then He proportioned him and breathed into him from His [created] soul and made for you hearing and vision and hearts; little are you grateful.
  - ACUAN: It is Allah who created the heavens and the earth and whatever is between them in six days; then He established Himself above the Throne. You have not besides Him any protector or any intercessor; so will you not be reminded? He arranges [each] matter from the heaven to the earth; then it will ascend to Him in a Day, the extent of which is a thousand years of those which you count. That is the Knower of the unseen and the witnessed, the Exalted in Might, the Merciful, Who perfected everything which He created and began the creation of man from clay. Then He made his posterity out of the extract of a liquid disdained. Then He proportioned him and breathed into him from His [created] soul and made for you hearing and vision and hearts; little are you grateful.

- **S3 32:10–14 (ID) — rasio kata 0.985, rasio isi 0.997 — redaksi berbeda (parafrase/pilihan kata)**
  - GANTI: «Sekiranya» → «Jika sekiranya»
  - GANTI: «kerjakan!» → «kerjakan!”»
  - LIVE: Mereka berkata, “Apakah apabila kami telah lenyap (hancur) di dalam tanah, kami akan (kembali) dalam ciptaan yang baru?” Bahkan (bukan hanya itu), mereka pun mengingkari pertemuan dengan Tuhannya. Katakanlah, “Malaikat maut yang diserahi (tugas) untuk (mencabut nyawa)-mu akan mematikanmu, kemudian kepada Tuhanmulah kamu akan dikembalikan.” Sekiranya kamu melihat orang-orang yang berdosa itu menundukkan kepalanya di hadapan Tuhannya, (kamu akan melihat sesuatu yang sangat luar biasa dan mereka berkata,) “Ya Tuhan kami, kami telah melihat (hari Kiamat yang kami ingkari) dan mendengar (dari-Mu kebenaran ucapan rasul-rasul-Mu). Maka, kembalikanlah kami (ke dunia), niscaya kami akan beramal saleh. Sesungguhnya kami (sekarang) adalah orang-orang yang yakin (akan adanya hari Kiamat).” Seandainya Kami menghendaki, niscaya Kami menganugerahkan kepada setiap jiwa petunjuk (bagi)-nya, tetapi telah berlaku ketetapan dari-Ku (bahwa) sungguh Aku pasti akan memenuhi (neraka) Jahanam dengan jin dan manusia bersama-sama. Rasakanlah olehmu (azab ini) karena kamu melalaikan pertemuan dengan harimu ini (hari Kiamat). Sesungguhnya Kami pun melalaikanmu. Rasakanlah azab yang kekal karena apa yang selalu kamu kerjakan!
  - ACUAN: Mereka berkata, “Apakah apabila kami telah lenyap (hancur) di dalam tanah, kami akan (kembali) dalam ciptaan yang baru?” Bahkan (bukan hanya itu), mereka pun mengingkari pertemuan dengan Tuhannya. Katakanlah, “Malaikat maut yang diserahi (tugas) untuk (mencabut nyawa)-mu akan mematikanmu, kemudian kepada Tuhanmulah kamu akan dikembalikan.” Jika sekiranya kamu melihat orang-orang yang berdosa itu menundukkan kepalanya di hadapan Tuhannya, (kamu akan melihat sesuatu yang sangat luar biasa dan mereka berkata,) “Ya Tuhan kami, kami telah melihat (hari Kiamat yang kami ingkari) dan mendengar (dari-Mu kebenaran ucapan rasul-rasul-Mu). Maka, kembalikanlah kami (ke dunia), niscaya kami akan beramal saleh. Sesungguhnya kami (sekarang) adalah orang-orang yang yakin (akan adanya hari Kiamat).” Seandainya Kami menghendaki, niscaya Kami menganugerahkan kepada setiap jiwa petunjuk (bagi)-nya, tetapi telah berlaku ketetapan dari-Ku (bahwa) sungguh Aku pasti akan memenuhi (neraka) Jahanam dengan jin dan manusia bersama-sama. Rasakanlah olehmu (azab ini) karena kamu melalaikan pertemuan dengan harimu ini (hari Kiamat). Sesungguhnya Kami pun melalaikanmu. Rasakanlah azab yang kekal karena apa yang selalu kamu kerjakan!”

- **S3 32:10–14 (EN) — rasio kata 0.987, rasio isi 1.000 — tanda-baca/kapitalisasi saja**
  - GANTI: «together."» → «together.»
  - GANTI: «do.» → «do."»
  - LIVE: And they say, "When we are lost within the earth, will we indeed be [recreated] in a new creation?" Rather, they are, in [the matter of] the meeting with their Lord, disbelievers. Say, "The angel of death will take you who has been entrusted with you. Then to your Lord you will be returned." If you could but see when the criminals are hanging their heads before their Lord, [saying], "Our Lord, we have seen and heard, so return us [to the world]; we will work righteousness. Indeed, we are [now] certain." And if We had willed, We could have given every soul its guidance, but the word from Me will come into effect [that] "I will surely fill Hell with jinn and people all together." So taste [punishment] because you forgot the meeting of this, your Day; indeed, We have [accordingly] forgotten you. And taste the punishment of eternity for what you used to do.
  - ACUAN: And they say, "When we are lost within the earth, will we indeed be [recreated] in a new creation?" Rather, they are, in [the matter of] the meeting with their Lord, disbelievers. Say, "The angel of death will take you who has been entrusted with you. Then to your Lord you will be returned." If you could but see when the criminals are hanging their heads before their Lord, [saying], "Our Lord, we have seen and heard, so return us [to the world]; we will work righteousness. Indeed, we are [now] certain." And if We had willed, We could have given every soul its guidance, but the word from Me will come into effect [that] "I will surely fill Hell with jinn and people all together. So taste [punishment] because you forgot the meeting of this, your Day; indeed, We have [accordingly] forgotten you. And taste the punishment of eternity for what you used to do."

- **S4 32:15–22 (ID) — rasio kata 1.000, rasio isi 1.000 — IDENTIK**
  - LIVE: Sesungguhnya orang-orang yang beriman dengan ayat-ayat Kami, hanyalah orang-orang yang apabila diperingatkan dengannya (ayat-ayat Kami), mereka menyungkur (dalam keadaan) sujud dan bertasbih serta memuji Tuhannya dan mereka pun tidak menyombongkan diri. Lambung (tubuh) mereka jauh dari tempat tidur (untuk salat malam) seraya berdoa kepada Tuhannya dengan rasa takut (akan siksa-Nya) dan penuh harap (akan rahmat-Nya) dan mereka menginfakkan sebagian dari rezeki yang Kami anugerahkan kepada mereka. Tidak seorang pun mengetahui apa yang disembunyikan untuk mereka berupa (macam-macam nikmat) yang menyenangkan hati sebagai balasan terhadap apa yang selalu mereka kerjakan. Apakah orang mukmin sama dengan orang fasik (kafir)? (Pastilah) mereka tidak sama. Adapun orang-orang yang beriman dan mengerjakan amal saleh, mereka akan mendapat surga-surga (sebagai) tempat kediaman sebagai balasan atas apa yang selalu mereka kerjakan. Adapun orang-orang yang fasik (kafir), tempat kediaman mereka adalah neraka. Setiap kali mereka hendak keluar darinya, mereka dikembalikan (lagi) ke dalamnya dan dikatakan kepada mereka, “Rasakanlah azab neraka yang dahulu selalu kamu dustakan.” Kami pasti akan menimpakan kepada mereka sebagian azab yang dekat (di dunia) sebelum azab yang lebih besar (di akhirat) agar mereka kembali (ke jalan yang benar). Siapakah yang lebih zalim daripada orang yang telah diperingatkan dengan ayat-ayat Tuhannya, kemudian dia berpaling darinya? Sesungguhnya Kami akan memberikan balasan kepada para pendosa.
  - ACUAN: Sesungguhnya orang-orang yang beriman dengan ayat-ayat Kami, hanyalah orang-orang yang apabila diperingatkan dengannya (ayat-ayat Kami), mereka menyungkur (dalam keadaan) sujud dan bertasbih serta memuji Tuhannya dan mereka pun tidak menyombongkan diri. Lambung (tubuh) mereka jauh dari tempat tidur (untuk salat malam) seraya berdoa kepada Tuhannya dengan rasa takut (akan siksa-Nya) dan penuh harap (akan rahmat-Nya) dan mereka menginfakkan sebagian dari rezeki yang Kami anugerahkan kepada mereka. Tidak seorang pun mengetahui apa yang disembunyikan untuk mereka berupa (macam-macam nikmat) yang menyenangkan hati sebagai balasan terhadap apa yang selalu mereka kerjakan. Apakah orang mukmin sama dengan orang fasik (kafir)? (Pastilah) mereka tidak sama. Adapun orang-orang yang beriman dan mengerjakan amal saleh, mereka akan mendapat surga-surga (sebagai) tempat kediaman sebagai balasan atas apa yang selalu mereka kerjakan. Adapun orang-orang yang fasik (kafir), tempat kediaman mereka adalah neraka. Setiap kali mereka hendak keluar darinya, mereka dikembalikan (lagi) ke dalamnya dan dikatakan kepada mereka, “Rasakanlah azab neraka yang dahulu selalu kamu dustakan.” Kami pasti akan menimpakan kepada mereka sebagian azab yang dekat (di dunia) sebelum azab yang lebih besar (di akhirat) agar mereka kembali (ke jalan yang benar). Siapakah yang lebih zalim daripada orang yang telah diperingatkan dengan ayat-ayat Tuhannya, kemudian dia berpaling darinya? Sesungguhnya Kami akan memberikan balasan kepada para pendosa.

- **S4 32:15–22 (EN) — rasio kata 1.000, rasio isi 1.000 — IDENTIK**
  - LIVE: Only those believe in Our verses who, when they are reminded by them, fall down in prostration and exalt [Allah] with praise of their Lord, and they are not arrogant. They arise from [their] beds; they supplicate their Lord in fear and aspiration, and from what We have provided them, they spend. And no soul knows what has been hidden for them of comfort for eyes as reward for what they used to do. Then is one who was a believer like one who was defiantly disobedient? They are not equal. As for those who believed and did righteous deeds, for them will be the Gardens of Refuge as accommodation for what they used to do. But as for those who defiantly disobeyed, their refuge is the Fire. Every time they wish to emerge from it, they will be returned to it while it is said to them, "Taste the punishment of the Fire which you used to deny." And we will surely let them taste the nearer punishment short of the greater punishment that perhaps they will repent. And who is more unjust than one who is reminded of the verses of his Lord; then he turns away from them? Indeed We, from the criminals, will take retribution.
  - ACUAN: Only those believe in Our verses who, when they are reminded by them, fall down in prostration and exalt [Allah] with praise of their Lord, and they are not arrogant. They arise from [their] beds; they supplicate their Lord in fear and aspiration, and from what We have provided them, they spend. And no soul knows what has been hidden for them of comfort for eyes as reward for what they used to do. Then is one who was a believer like one who was defiantly disobedient? They are not equal. As for those who believed and did righteous deeds, for them will be the Gardens of Refuge as accommodation for what they used to do. But as for those who defiantly disobeyed, their refuge is the Fire. Every time they wish to emerge from it, they will be returned to it while it is said to them, "Taste the punishment of the Fire which you used to deny." And we will surely let them taste the nearer punishment short of the greater punishment that perhaps they will repent. And who is more unjust than one who is reminded of the verses of his Lord; then he turns away from them? Indeed We, from the criminals, will take retribution.

- **S5 32:23–26 (ID) — rasio kata 0.991, rasio isi 1.000 — tanda-baca/kapitalisasi saja**
  - GANTI: «(Al-Qur'an)» → «(Al-Qur’an)»
  - LIVE: Sungguh, Kami benar-benar telah menganugerahkan Kitab (Taurat) kepada Musa. Maka, janganlah engkau (Nabi Muhammad) ragu-ragu menerimanya (Al-Qur'an) dan Kami menjadikan Kitab (Taurat) itu sebagai petunjuk bagi Bani Israil. Kami menjadikan di antara mereka itu pemimpin-pemimpin yang memberi petunjuk dengan perintah Kami selama mereka bersabar. Mereka selalu meyakini ayat-ayat Kami. Sesungguhnya Tuhanmu, Dialah yang memutuskan di antara mereka pada hari Kiamat apa yang dahulu selalu mereka perselisihkan. Tidakkah menjadi petunjuk bagi mereka (kaum kafir Makkah), betapa banyak umat sebelum mereka yang telah Kami binasakan, sedangkan mereka sendiri berjalan di tempat-tempat kediaman mereka itu. Sesungguhnya pada yang demikian itu terdapat tanda-tanda (kekuasaan Allah). Apakah mereka tidak mendengarkan (memperhatikan)?
  - ACUAN: Sungguh, Kami benar-benar telah menganugerahkan Kitab (Taurat) kepada Musa. Maka, janganlah engkau (Nabi Muhammad) ragu-ragu menerimanya (Al-Qur’an) dan Kami menjadikan Kitab (Taurat) itu sebagai petunjuk bagi Bani Israil. Kami menjadikan di antara mereka itu pemimpin-pemimpin yang memberi petunjuk dengan perintah Kami selama mereka bersabar. Mereka selalu meyakini ayat-ayat Kami. Sesungguhnya Tuhanmu, Dialah yang memutuskan di antara mereka pada hari Kiamat apa yang dahulu selalu mereka perselisihkan. Tidakkah menjadi petunjuk bagi mereka (kaum kafir Makkah), betapa banyak umat sebelum mereka yang telah Kami binasakan, sedangkan mereka sendiri berjalan di tempat-tempat kediaman mereka itu. Sesungguhnya pada yang demikian itu terdapat tanda-tanda (kekuasaan Allah). Apakah mereka tidak mendengarkan (memperhatikan)?

- **S5 32:23–26 (EN) — rasio kata 1.000, rasio isi 1.000 — IDENTIK**
  - LIVE: And We certainly gave Moses the Scripture, so do not be in doubt over his meeting. And we made the Torah guidance for the Children of Israel. And We made from among them leaders guiding by Our command when they were patient and [when] they were certain of Our signs. Indeed, your Lord will judge between them on the Day of Resurrection concerning that over which they used to differ. Has it not become clear to them how many generations We destroyed before them, [as] they walk among their dwellings? Indeed in that are signs; then do they not hear?
  - ACUAN: And We certainly gave Moses the Scripture, so do not be in doubt over his meeting. And we made the Torah guidance for the Children of Israel. And We made from among them leaders guiding by Our command when they were patient and [when] they were certain of Our signs. Indeed, your Lord will judge between them on the Day of Resurrection concerning that over which they used to differ. Has it not become clear to them how many generations We destroyed before them, [as] they walk among their dwellings? Indeed in that are signs; then do they not hear?

- **S6 32:27–30 (ID) — rasio kata 1.000, rasio isi 1.000 — IDENTIK**
  - LIVE: Tidakkah mereka memperhatikan bahwa Kami mengarahkan (awan yang mengandung) air ke bumi yang tandus, lalu Kami menumbuhkan dengannya (air hujan) tanam-tanaman, sehingga hewan-hewan ternak mereka dan mereka sendiri dapat makan darinya. Maka, mengapa mereka tidak memperhatikan? Mereka bertanya, “Kapankah kemenangan itu (datang) jika engkau orang yang benar?” Katakanlah, “Pada hari kemenangan itu tidak berguna lagi bagi orang-orang kafir keimanan mereka dan mereka tidak diberi penangguhan.” Maka, berpalinglah dari mereka dan tunggulah! Sesungguhnya mereka (juga) menunggu.
  - ACUAN: Tidakkah mereka memperhatikan bahwa Kami mengarahkan (awan yang mengandung) air ke bumi yang tandus, lalu Kami menumbuhkan dengannya (air hujan) tanam-tanaman, sehingga hewan-hewan ternak mereka dan mereka sendiri dapat makan darinya. Maka, mengapa mereka tidak memperhatikan? Mereka bertanya, “Kapankah kemenangan itu (datang) jika engkau orang yang benar?” Katakanlah, “Pada hari kemenangan itu tidak berguna lagi bagi orang-orang kafir keimanan mereka dan mereka tidak diberi penangguhan.” Maka, berpalinglah dari mereka dan tunggulah! Sesungguhnya mereka (juga) menunggu.

- **S6 32:27–30 (EN) — rasio kata 1.000, rasio isi 1.000 — IDENTIK**
  - LIVE: Have they not seen that We drive the water [in clouds] to barren land and bring forth thereby crops from which their livestock eat and [they] themselves? Then do they not see? And they say, "When will be this conquest, if you should be truthful?" Say, [O Muhammad], "On the Day of Conquest the belief of those who had disbelieved will not benefit them, nor will they be reprieved." So turn away from them and wait. Indeed, they are waiting.
  - ACUAN: Have they not seen that We drive the water [in clouds] to barren land and bring forth thereby crops from which their livestock eat and [they] themselves? Then do they not see? And they say, "When will be this conquest, if you should be truthful?" Say, [O Muhammad], "On the Day of Conquest the belief of those who had disbelieved will not benefit them, nor will they be reprieved." So turn away from them and wait. Indeed, they are waiting.

### 5.3 sabaIslahi (QS 34, 8 segmen)

- **S1 34:1–9 (ID) — rasio kata 0.980, rasio isi 0.981 — redaksi berbeda (parafrase/pilihan kata)**
  - GANTI: «Maha Bijaksana» → «Mahabijaksana»
  - GANTI: «Maha Teliti.» → «Mahateliti.»
  - GANTI: «(Lauhulmahfuz).”» → «(Lauh Mahfuz).”»
  - GANTI: «Maha Perkasa» → «Mahaperkasa»
  - LIVE: Segala puji bagi Allah yang memiliki segala yang di langit dan yang di bumi serta bagi-Nya segala puji di akhirat. Dialah Yang Maha Bijaksana lagi Maha Teliti. Dia mengetahui apa yang masuk ke dalam bumi, apa yang keluar darinya, apa yang turun dari langit dan apa yang naik kepadanya. Dialah Yang Maha Penyayang lagi Maha Pengampun. Orang-orang yang kufur berkata, “Hari Kiamat itu tidak akan datang kepada kami.” Katakanlah (Nabi Muhammad), “Pasti datang. Demi Tuhanku yang mengetahui yang gaib, kiamat itu pasti mendatangi kamu. Tidak ada yang tersembunyi bagi-Nya sekalipun seberat atom, baik yang di langit maupun yang di bumi, yang lebih kecil daripada itu atau yang lebih besar, kecuali semuanya ada dalam kitab yang jelas (Lauhulmahfuz).” Supaya Dia memberi balasan kepada orang-orang yang beriman dan beramal saleh. Mereka itulah orang-orang yang memperoleh ampunan dan rezeki yang mulia. Orang-orang yang berusaha untuk (menentang) ayat-ayat Kami dengan anggapan dapat melemahkan (Kami), mereka itulah orang-orang yang memperoleh azab, yaitu siksa yang sangat pedih. Orang-orang yang diberi ilmu berpendapat bahwa (wahyu) yang diturunkan kepadamu (Nabi Muhammad) dari Tuhanmu itulah yang benar dan memberi petunjuk ke jalan (Allah) Yang Maha Perkasa lagi Maha Terpuji. Orang-orang yang kufur berkata (kepada teman-temannya), “Maukah kami tunjukkan kepadamu seorang laki-laki (Nabi Muhammad) yang memberitakan kepadamu bahwa apabila badanmu telah dihancurkan sehancur-hancurnya, sesungguhnya kamu pasti (akan dibangkitkan kembali) dalam ciptaan yang baru. Apakah dia mengada-adakan kebohongan besar terhadap Allah atau gila?” (Tidak), tetapi orang-orang yang tidak beriman kepada akhirat itu dalam siksaan dan kesesatan yang jauh. Tidakkah mereka memperhatikan langit dan bumi yang ada di hadapan dan di belakang mereka? Jika menghendakinya, niscaya Kami membenamkan mereka di bumi atau menjatuhkan kepingan-kepingan (benda-benda angkasa) dari langit di atas mereka. Sesungguhnya pada yang demikian itu benar-benar terdapat tanda (kebesaran dan kekuasaan Allah) bagi setiap hamba yang kembali (kepada-Nya).
  - ACUAN: Segala puji bagi Allah yang memiliki segala yang di langit dan yang di bumi serta bagi-Nya segala puji di akhirat. Dialah Yang Mahabijaksana lagi Mahateliti. Dia mengetahui apa yang masuk ke dalam bumi, apa yang keluar darinya, apa yang turun dari langit dan apa yang naik kepadanya. Dialah Yang Maha Penyayang lagi Maha Pengampun. Orang-orang yang kufur berkata, “Hari Kiamat itu tidak akan datang kepada kami.” Katakanlah (Nabi Muhammad), “Pasti datang. Demi Tuhanku yang mengetahui yang gaib, kiamat itu pasti mendatangi kamu. Tidak ada yang tersembunyi bagi-Nya sekalipun seberat atom, baik yang di langit maupun yang di bumi, yang lebih kecil daripada itu atau yang lebih besar, kecuali semuanya ada dalam kitab yang jelas (Lauh Mahfuz).” Supaya Dia memberi balasan kepada orang-orang yang beriman dan beramal saleh. Mereka itulah orang-orang yang memperoleh ampunan dan rezeki yang mulia. Orang-orang yang berusaha untuk (menentang) ayat-ayat Kami dengan anggapan dapat melemahkan (Kami), mereka itulah orang-orang yang memperoleh azab, yaitu siksa yang sangat pedih. Orang-orang yang diberi ilmu berpendapat bahwa (wahyu) yang diturunkan kepadamu (Nabi Muhammad) dari Tuhanmu itulah yang benar dan memberi petunjuk ke jalan (Allah) Yang Mahaperkasa lagi Maha Terpuji. Orang-orang yang kufur berkata (kepada teman-temannya), “Maukah kami tunjukkan kepadamu seorang laki-laki (Nabi Muhammad) yang memberitakan kepadamu bahwa apabila badanmu telah dihancurkan sehancur-hancurnya, sesungguhnya kamu pasti (akan dibangkitkan kembali) dalam ciptaan yang baru. Apakah dia mengada-adakan kebohongan besar terhadap Allah atau gila?” (Tidak), tetapi orang-orang yang tidak beriman kepada akhirat itu dalam siksaan dan kesesatan yang jauh. Tidakkah mereka memperhatikan langit dan bumi yang ada di hadapan dan di belakang mereka? Jika menghendakinya, niscaya Kami membenamkan mereka di bumi atau menjatuhkan kepingan-kepingan (benda-benda angkasa) dari langit di atas mereka. Sesungguhnya pada yang demikian itu benar-benar terdapat tanda (kebesaran dan kekuasaan Allah) bagi setiap hamba yang kembali (kepada-Nya).

- **S1 34:1–9 (EN) — rasio kata 0.978, rasio isi 1.000 — tanda-baca/kapitalisasi saja**
  - GANTI: «‘The» → «"The»
  - GANTI: «us.’» → «us."»
  - GANTI: «‘Yes,» → «"Yes,»
  - GANTI: «unseen.’» → «unseen."»
  - GANTI: «‘Shall» → «"Shall»
  - GANTI: «creation?’» → «creation?»
  - GANTI: «madness?’» → «madness?"»
  - LIVE: [All] praise is [due] to Allah, to whom belongs whatever is in the heavens and whatever is in the earth, and to Him belongs [all] praise in the Hereafter. And He is the Wise, the Acquainted. He knows what penetrates into the earth and what emerges from it and what descends from the heaven and what ascends therein. And He is the Merciful, the Forgiving. But those who disbelieve say, ‘The Hour will not come to us.’ Say, ‘Yes, by my Lord, it will surely come to you. [Allah is] the Knower of the unseen.’ Not absent from Him is an atom's weight within the heavens or within the earth or [what is] smaller than that or greater, except that it is in a clear register - That He may reward those who believe and do righteous deeds. Those will have forgiveness and noble provision. But those who strive against Our verses [seeking] to cause failure - for them will be a painful punishment of foul nature. And those who have been given knowledge see that what is revealed to you from your Lord is the truth, and it guides to the path of the Exalted in Might, the Praiseworthy. But those who disbelieve say, ‘Shall we direct you to a man who will inform you [that] when you have disintegrated in complete disintegration, you will [then] be [recreated] in a new creation?’ Has he invented about Allah a lie or is there in him madness?’ Rather, they who do not believe in the Hereafter will be in the punishment and [are in] extreme error. Then, do they not look at what is before them and what is behind them of the heaven and earth? If We should will, We could cause the earth to swallow them or [could] let fall upon them fragments from the sky. Indeed in that is a sign for every servant turning back [to Allah].
  - ACUAN: [All] praise is [due] to Allah, to whom belongs whatever is in the heavens and whatever is in the earth, and to Him belongs [all] praise in the Hereafter. And He is the Wise, the Acquainted. He knows what penetrates into the earth and what emerges from it and what descends from the heaven and what ascends therein. And He is the Merciful, the Forgiving. But those who disbelieve say, "The Hour will not come to us." Say, "Yes, by my Lord, it will surely come to you. [Allah is] the Knower of the unseen." Not absent from Him is an atom's weight within the heavens or within the earth or [what is] smaller than that or greater, except that it is in a clear register - That He may reward those who believe and do righteous deeds. Those will have forgiveness and noble provision. But those who strive against Our verses [seeking] to cause failure - for them will be a painful punishment of foul nature. And those who have been given knowledge see that what is revealed to you from your Lord is the truth, and it guides to the path of the Exalted in Might, the Praiseworthy. But those who disbelieve say, "Shall we direct you to a man who will inform you [that] when you have disintegrated in complete disintegration, you will [then] be [recreated] in a new creation? Has he invented about Allah a lie or is there in him madness?" Rather, they who do not believe in the Hereafter will be in the punishment and [are in] extreme error. Then, do they not look at what is before them and what is behind them of the heaven and earth? If We should will, We could cause the earth to swallow them or [could] let fall upon them fragments from the sky. Indeed in that is a sign for every servant turning back [to Allah].

- **S2 34:10–14 (ID) — rasio kata 0.995, rasio isi 1.000 — tanda-baca/kapitalisasi saja**
  - GANTI: «(yang» → «yang»
  - LIVE: Sungguh, benar-benar telah Kami anugerahkan kepada Daud karunia dari Kami. (Kami berfirman), “Wahai gunung-gunung dan burung-burung, bertasbihlah berulang kali bersama Daud!” Kami telah melunakkan besi untuknya. Buatlah baju-baju besi besar dan ukurlah anyamannya serta kerjakanlah amal saleh. Sesungguhnya Aku Maha Melihat apa yang kamu kerjakan. Bagi Sulaiman (Kami tundukkan) angin yang (jarak tempuh) perjalanannya pada waktu pagi sama dengan perjalanan sebulan dan perjalanannya pada waktu sore sama dengan perjalanan sebulan (pula) serta Kami alirkan cairan tembaga baginya. Sebagian dari jin ada yang bekerja di hadapannya dengan izin Tuhannya. Siapa yang menyimpang di antara mereka dari perintah Kami, Kami rasakan kepadanya azab (neraka) Sa‘ir (yang apinya menyala-nyala). Mereka (para jin) selalu bekerja untuk Sulaiman sesuai dengan kehendaknya. Di antaranya (membuat) gedung-gedung tinggi, patung-patung, piring-piring (besarnya) seperti kolam dan periuk-periuk yang tetap (di atas tungku). Bekerjalah wahai keluarga Daud untuk bersyukur. Sedikit sekali dari hamba-hamba-Ku yang banyak bersyukur. Maka, ketika telah Kami tetapkan kematian (Sulaiman), tidak ada yang menunjukkan kepada mereka kematiannya itu, kecuali rayap yang memakan tongkatnya. Ketika dia telah tersungkur, jin menyadari bahwa sekiranya mengetahui yang gaib, tentu mereka tidak berada dalam siksa yang menghinakan.
  - ACUAN: Sungguh, benar-benar telah Kami anugerahkan kepada Daud karunia dari Kami. (Kami berfirman), “Wahai gunung-gunung dan burung-burung, bertasbihlah berulang kali bersama Daud!” Kami telah melunakkan besi untuknya. Buatlah baju-baju besi besar dan ukurlah anyamannya serta kerjakanlah amal saleh. Sesungguhnya Aku Maha Melihat apa yang kamu kerjakan. Bagi Sulaiman (Kami tundukkan) angin yang (jarak tempuh) perjalanannya pada waktu pagi sama dengan perjalanan sebulan dan perjalanannya pada waktu sore sama dengan perjalanan sebulan (pula) serta Kami alirkan cairan tembaga baginya. Sebagian dari jin ada yang bekerja di hadapannya dengan izin Tuhannya. Siapa yang menyimpang di antara mereka dari perintah Kami, Kami rasakan kepadanya azab (neraka) Sa‘ir yang apinya menyala-nyala). Mereka (para jin) selalu bekerja untuk Sulaiman sesuai dengan kehendaknya. Di antaranya (membuat) gedung-gedung tinggi, patung-patung, piring-piring (besarnya) seperti kolam dan periuk-periuk yang tetap (di atas tungku). Bekerjalah wahai keluarga Daud untuk bersyukur. Sedikit sekali dari hamba-hamba-Ku yang banyak bersyukur. Maka, ketika telah Kami tetapkan kematian (Sulaiman), tidak ada yang menunjukkan kepada mereka kematiannya itu, kecuali rayap yang memakan tongkatnya. Ketika dia telah tersungkur, jin menyadari bahwa sekiranya mengetahui yang gaib, tentu mereka tidak berada dalam siksa yang menghinakan.

- **S2 34:10–14 (EN) — rasio kata 0.971, rasio isi 1.000 — tanda-baca/kapitalisasi saja**
  - GANTI: «‘O» → «"O»
  - GANTI: «well].’» → «well]."»
  - GANTI: «‘Make» → «"Make»
  - GANTI: «Seeing.’» → «Seeing."»
  - GANTI: «‘Work,» → «"Work,»
  - GANTI: «gratitude.’» → «gratitude."»
  - LIVE: And We certainly gave David from Us bounty. [We said], ‘O mountains, repeat [Our] praises with him, and the birds [as well].’ And We made pliable for him iron, [Commanding him], ‘Make full coats of mail and calculate [precisely] the links, and work [all of you] righteousness. Indeed I, of what you do, am Seeing.’ And to Solomon [We subjected] the wind - its morning [journey was that of] a month - and its afternoon [journey was that of] a month, and We made flow for him a spring of [liquid] copper. And among the jinn were those who worked for him by the permission of his Lord. And whoever deviated among them from Our command - We will make him taste of the punishment of the Blaze. They made for him what he willed of elevated chambers, statues, bowls like reservoirs, and stationary kettles. [We said], ‘Work, O family of David, in gratitude.’ And few of My servants are grateful. And when We decreed for Solomon death, nothing indicated to the jinn his death except a creature of the earth eating his staff. But when he fell, it became clear to the jinn that if they had known the unseen, they would not have remained in humiliating punishment.
  - ACUAN: And We certainly gave David from Us bounty. [We said], "O mountains, repeat [Our] praises with him, and the birds [as well]." And We made pliable for him iron, [Commanding him], "Make full coats of mail and calculate [precisely] the links, and work [all of you] righteousness. Indeed I, of what you do, am Seeing." And to Solomon [We subjected] the wind - its morning [journey was that of] a month - and its afternoon [journey was that of] a month, and We made flow for him a spring of [liquid] copper. And among the jinn were those who worked for him by the permission of his Lord. And whoever deviated among them from Our command - We will make him taste of the punishment of the Blaze. They made for him what he willed of elevated chambers, statues, bowls like reservoirs, and stationary kettles. [We said], "Work, O family of David, in gratitude." And few of My servants are grateful. And when We decreed for Solomon death, nothing indicated to the jinn his death except a creature of the earth eating his staff. But when he fell, it became clear to the jinn that if they had known the unseen, they would not have remained in humiliating punishment.

- **S3 34:15–21 (ID) — rasio kata 1.000, rasio isi 1.000 — IDENTIK**
  - LIVE: Sungguh, pada (kaum) Saba’ benar-benar ada suatu tanda (kebesaran dan kekuasaan Allah) di tempat kediaman mereka, yaitu dua bidang kebun di sebelah kanan dan kiri. (Kami berpesan kepada mereka,) “Makanlah rezeki (yang dianugerahkan) Tuhanmu dan bersyukurlah kepada-Nya. (Negerimu) adalah negeri yang baik (nyaman), sedangkan (Tuhanmu) Tuhan Yang Maha Pengampun.” Akan tetapi, mereka berpaling sehingga Kami datangkan kepada mereka banjir besar dan Kami ganti kedua kebun mereka dengan dua kebun yang ditumbuhi (pohon-pohon) berbuah pahit, pohon asal (sejenis cemara) dan sedikit pohon sidir (bidara). Demikianlah, Kami balas mereka karena kekafirannya. Kami tidak menjatuhkan azab, kecuali hanya kepada orang-orang yang sangat kufur. Kami jadikan antara mereka dan negeri-negeri yang Kami berkahi (Syam) beberapa negeri yang berdekatan dan Kami tetapkan antara negeri-negeri itu (jarak) perjalanan. Berjalanlah kamu di negeri-negeri itu pada malam dan siang hari dengan aman. Mereka berkata, “Ya Tuhan kami, jauhkanlah jarak perjalanan kami,” dan (mereka) menzalimi diri sendiri. Kami jadikan mereka buah bibir dan Kami hancurkan mereka sehancur-hancurnya. Sesungguhnya pada yang demikian itu benar-benar terdapat tanda-tanda (kebesaran dan kekuasaan Allah) bagi setiap orang yang sangat sabar lagi sangat bersyukur. Sungguh, Iblis benar-benar telah meyakinkan mereka terhadap kebenaran sangkaannya. Lalu, mereka mengikutinya, kecuali sebagian dari orang-orang mukmin. Tidak ada kekuasaan (Iblis) terhadap mereka, kecuali agar Kami dapat membedakan siapa yang beriman pada akhirat dan siapa yang ragu-ragu tentang (akhirat) itu. Tuhanmu Maha Memelihara segala sesuatu.
  - ACUAN: Sungguh, pada (kaum) Saba’ benar-benar ada suatu tanda (kebesaran dan kekuasaan Allah) di tempat kediaman mereka, yaitu dua bidang kebun di sebelah kanan dan kiri. (Kami berpesan kepada mereka,) “Makanlah rezeki (yang dianugerahkan) Tuhanmu dan bersyukurlah kepada-Nya. (Negerimu) adalah negeri yang baik (nyaman), sedangkan (Tuhanmu) Tuhan Yang Maha Pengampun.” Akan tetapi, mereka berpaling sehingga Kami datangkan kepada mereka banjir besar dan Kami ganti kedua kebun mereka dengan dua kebun yang ditumbuhi (pohon-pohon) berbuah pahit, pohon asal (sejenis cemara) dan sedikit pohon sidir (bidara). Demikianlah, Kami balas mereka karena kekafirannya. Kami tidak menjatuhkan azab, kecuali hanya kepada orang-orang yang sangat kufur. Kami jadikan antara mereka dan negeri-negeri yang Kami berkahi (Syam) beberapa negeri yang berdekatan dan Kami tetapkan antara negeri-negeri itu (jarak) perjalanan. Berjalanlah kamu di negeri-negeri itu pada malam dan siang hari dengan aman. Mereka berkata, “Ya Tuhan kami, jauhkanlah jarak perjalanan kami,” dan (mereka) menzalimi diri sendiri. Kami jadikan mereka buah bibir dan Kami hancurkan mereka sehancur-hancurnya. Sesungguhnya pada yang demikian itu benar-benar terdapat tanda-tanda (kebesaran dan kekuasaan Allah) bagi setiap orang yang sangat sabar lagi sangat bersyukur. Sungguh, Iblis benar-benar telah meyakinkan mereka terhadap kebenaran sangkaannya. Lalu, mereka mengikutinya, kecuali sebagian dari orang-orang mukmin. Tidak ada kekuasaan (Iblis) terhadap mereka, kecuali agar Kami dapat membedakan siapa yang beriman pada akhirat dan siapa yang ragu-ragu tentang (akhirat) itu. Tuhanmu Maha Memelihara segala sesuatu.

- **S3 34:15–21 (EN) — rasio kata 0.973, rasio isi 1.000 — tanda-baca/kapitalisasi saja**
  - GANTI: «‘Eat» → «"Eat»
  - GANTI: «Lord.’» → «Lord."»
  - GANTI: «‘Travel» → «"Travel»
  - GANTI: «safety.’» → «safety."»
  - GANTI: «‘Our» → «"Our»
  - GANTI: «journeys,’» → «journeys,"»
  - LIVE: There was for [the tribe of] Saba' in their dwelling place a sign: two [fields of] gardens on the right and on the left. [They were told], ‘Eat from the provisions of your Lord and be grateful to Him. A good land [have you], and a forgiving Lord.’ But they turned away [refusing], so We sent upon them the flood of the dam, and We replaced their two [fields of] gardens with gardens of bitter fruit, tamarisks and something of sparse lote trees. [By] that We repaid them because they disbelieved. And do We [thus] repay except the ungrateful? And We placed between them and the cities which We had blessed [many] visible cities. And We determined between them the [distances of] journey, [saying], ‘Travel between them by night or day in safety.’ But [insolently] they said, ‘Our Lord, lengthen the distance between our journeys,’ and wronged themselves, so We made them narrations and dispersed them in total dispersion. Indeed in that are signs for everyone patient and grateful. And Iblees had already confirmed through them his assumption, so they followed him, except for a party of believers. And he had over them no authority except [it was decreed] that We might make evident who believes in the Hereafter from who is thereof in doubt. And your Lord, over all things, is Guardian.
  - ACUAN: There was for [the tribe of] Saba' in their dwelling place a sign: two [fields of] gardens on the right and on the left. [They were told], "Eat from the provisions of your Lord and be grateful to Him. A good land [have you], and a forgiving Lord." But they turned away [refusing], so We sent upon them the flood of the dam, and We replaced their two [fields of] gardens with gardens of bitter fruit, tamarisks and something of sparse lote trees. [By] that We repaid them because they disbelieved. And do We [thus] repay except the ungrateful? And We placed between them and the cities which We had blessed [many] visible cities. And We determined between them the [distances of] journey, [saying], "Travel between them by night or day in safety." But [insolently] they said, "Our Lord, lengthen the distance between our journeys," and wronged themselves, so We made them narrations and dispersed them in total dispersion. Indeed in that are signs for everyone patient and grateful. And Iblees had already confirmed through them his assumption, so they followed him, except for a party of believers. And he had over them no authority except [it was decreed] that We might make evident who believes in the Hereafter from who is thereof in doubt. And your Lord, over all things, is Guardian.

- **S4 34:22–27 (ID) — rasio kata 0.966, rasio isi 0.968 — ejaan MahaX (cetak 2019: 'MahaX' satu kata; live 'Maha X' dua kata)**
  - GANTI: «Maha Tinggi» → «Mahatinggi»
  - GANTI: «Maha Besar.» → «Mahabesar.»
  - GANTI: «Maha Perkasa» → «Mahaperkasa»
  - GANTI: «Maha Bijaksana.”» → «Mahabijaksana.”»
  - LIVE: Katakanlah (Nabi Muhammad), “Serulah mereka yang kamu anggap (sebagai tuhan) selain Allah! Mereka tidak memiliki (kekuasaan) seberat zarah pun di langit dan di bumi. Mereka juga sama sekali tidak mempunyai peran serta dalam (penciptaan) langit dan bumi dan tidak ada di antara mereka yang menjadi pembantu bagi-Nya.” Tidaklah berguna syafaat (pertolongan) di sisi-Nya, kecuali bagi orang yang diizinkan-Nya sehingga apabila telah dihilangkan ketakutan dari hatinya, mereka berkata, “Apa yang difirmankan Tuhanmu?” Mereka menjawab, “Kebenaran.” Dialah Yang Maha Tinggi lagi Maha Besar. Katakanlah (Nabi Muhammad), “Siapakah yang menganugerahkan rezeki kepadamu dari langit dan bumi?” Katakanlah, “Allah.” Sesungguhnya kami atau kamu (orang-orang musyrik) benar-benar berada di dalam petunjuk atau dalam kesesatan yang nyata. Katakanlah, “Kamu tidak akan dimintai pertanggungjawaban atas apa yang kami kerjakan dan kami tidak akan dimintai pertanggungjawaban atas apa yang kamu kerjakan.” Katakanlah, “Tuhan kita (pada hari Kiamat) akan mengumpulkan kita, kemudian memutuskan (perkara) di antara kita dengan hak. Dialah Yang Maha Pemberi keputusan lagi Maha Mengetahui.” Katakanlah, “Perlihatkanlah kepadaku (sesembahan) yang kamu sertakan dengan-Nya sebagai sekutu-sekutu. Tidaklah (sama). Akan tetapi, Dialah Allah Yang Maha Perkasa lagi Maha Bijaksana.”
  - ACUAN: Katakanlah (Nabi Muhammad), “Serulah mereka yang kamu anggap (sebagai tuhan) selain Allah! Mereka tidak memiliki (kekuasaan) seberat zarah pun di langit dan di bumi. Mereka juga sama sekali tidak mempunyai peran serta dalam (penciptaan) langit dan bumi dan tidak ada di antara mereka yang menjadi pembantu bagi-Nya.” Tidaklah berguna syafaat (pertolongan) di sisi-Nya, kecuali bagi orang yang diizinkan-Nya sehingga apabila telah dihilangkan ketakutan dari hatinya, mereka berkata, “Apa yang difirmankan Tuhanmu?” Mereka menjawab, “Kebenaran.” Dialah Yang Mahatinggi lagi Mahabesar. Katakanlah (Nabi Muhammad), “Siapakah yang menganugerahkan rezeki kepadamu dari langit dan bumi?” Katakanlah, “Allah.” Sesungguhnya kami atau kamu (orang-orang musyrik) benar-benar berada di dalam petunjuk atau dalam kesesatan yang nyata. Katakanlah, “Kamu tidak akan dimintai pertanggungjawaban atas apa yang kami kerjakan dan kami tidak akan dimintai pertanggungjawaban atas apa yang kamu kerjakan.” Katakanlah, “Tuhan kita (pada hari Kiamat) akan mengumpulkan kita, kemudian memutuskan (perkara) di antara kita dengan hak. Dialah Yang Maha Pemberi keputusan lagi Maha Mengetahui.” Katakanlah, “Perlihatkanlah kepadaku (sesembahan) yang kamu sertakan dengan-Nya sebagai sekutu-sekutu. Tidaklah (sama). Akan tetapi, Dialah Allah Yang Mahaperkasa lagi Mahabijaksana.”

- **S4 34:22–27 (EN) — rasio kata 0.914, rasio isi 1.000 — tanda-baca/kapitalisasi saja**
  - GANTI: «‘Invoke» → «"Invoke»
  - GANTI: «Allah.’» → «Allah."»
  - GANTI: «‘What» → «"What»
  - GANTI: «said?’» → «said?"»
  - GANTI: «‘The truth.’» → «"The truth."»
  - GANTI: «‘Who» → «"Who»
  - GANTI: «earth?’» → «earth?"»
  - GANTI: «‘Allah.» → «"Allah.»
  - GANTI: «error.’» → «error."»
  - GANTI: «‘You» → «"You»
  - GANTI: «do.’» → «do."»
  - GANTI: «‘Our» → «"Our»
  - GANTI: «Judge.’» → «Judge."»
  - GANTI: «‘Show» → «"Show»
  - GANTI: «Wise.’» → «Wise."»
  - LIVE: Say, [O Muhammad], ‘Invoke those you claim [as deities] besides Allah.’ They do not possess an atom's weight [of ability] in the heavens or on the earth, and they do not have therein any partnership [with Him], nor is there for Him from among them any assistant. And intercession does not benefit with Him except for one whom He permits. [And those wait] until, when terror is removed from their hearts, they will say [to one another], ‘What has your Lord said?’ They will say, ‘The truth.’ And He is the Most High, the Grand. Say, ‘Who provides for you from the heavens and the earth?’ Say, ‘Allah. And indeed, we or you are either upon guidance or in clear error.’ Say, ‘You will not be asked about what we committed, and we will not be asked about what you do.’ Say, ‘Our Lord will bring us together; then He will judge between us in truth. And He is the Knowing Judge.’ Say, ‘Show me those whom you have attached to Him as partners. No! Rather, He [alone] is Allah, the Exalted in Might, the Wise.’
  - ACUAN: Say, [O Muhammad], "Invoke those you claim [as deities] besides Allah." They do not possess an atom's weight [of ability] in the heavens or on the earth, and they do not have therein any partnership [with Him], nor is there for Him from among them any assistant. And intercession does not benefit with Him except for one whom He permits. [And those wait] until, when terror is removed from their hearts, they will say [to one another], "What has your Lord said?" They will say, "The truth." And He is the Most High, the Grand. Say, "Who provides for you from the heavens and the earth?" Say, "Allah. And indeed, we or you are either upon guidance or in clear error." Say, "You will not be asked about what we committed, and we will not be asked about what you do." Say, "Our Lord will bring us together; then He will judge between us in truth. And He is the Knowing Judge." Say, "Show me those whom you have attached to Him as partners. No! Rather, He [alone] is Allah, the Exalted in Might, the Wise."

- **S5 34:28–33 (ID) — rasio kata 1.000, rasio isi 1.000 — IDENTIK**
  - LIVE: Tidaklah Kami mengutus engkau (Nabi Muhammad), kecuali kepada seluruh manusia sebagai pembawa berita gembira dan pemberi peringatan. Akan tetapi, kebanyakan manusia tidak mengetahuinya. Mereka berkata, “Kapankah (datangnya) janji ini jika kamu orang-orang benar?” Katakanlah (Nabi Muhammad), “Bagimu ada hari yang telah dijanjikan (hari Kiamat). Kamu tidak dapat meminta penundaan sesaat pun dan tidak pula percepatan.” Orang-orang yang kufur berkata, “Kami tidak akan pernah beriman kepada Al-Qur’an ini dan tidak (pula) kepada (kitab) yang sebelumnya.” (Alangkah mengerikan) jika engkau (Nabi Muhammad) melihat orang-orang zalim ketika mereka dihadapkan kepada Tuhannya (saat) sebagian mereka mengembalikan perkataan kepada sebagian yang lain (saling berbantah). (Para pengikut) yang dianggap lemah berkata kepada (para pemimpin) yang menyombongkan diri, “Seandainya bukan karenamu, niscaya kami menjadi orang-orang mukmin.” (Para pemimpin) yang menyombongkan diri berkata kepada (para pengikut) yang dianggap lemah, “Kamikah yang telah menghalangimu untuk memperoleh petunjuk setelah ia datang kepadamu? (Tidak!) Sebenarnya kamulah para pendurhaka.” Orang-orang yang dianggap lemah berkata kepada orang-orang yang menyombongkan diri, “(Tidak!) Sebenarnya tipu daya(-mu) pada waktu malam dan siang (yang menghalangi kami) ketika kamu menyuruh kami agar kufur kepada Allah dan menjadikan tandingan-tandingan bagi-Nya.” (Kedua kelompok itu) menyembunyikan penyesalan ketika melihat azab dan Kami pasangkan belenggu di leher orang-orang yang kufur. Bukankah mereka (tidak) akan dibalas, melainkan (sesuai dengan) apa yang telah mereka kerjakan?
  - ACUAN: Tidaklah Kami mengutus engkau (Nabi Muhammad), kecuali kepada seluruh manusia sebagai pembawa berita gembira dan pemberi peringatan. Akan tetapi, kebanyakan manusia tidak mengetahuinya. Mereka berkata, “Kapankah (datangnya) janji ini jika kamu orang-orang benar?” Katakanlah (Nabi Muhammad), “Bagimu ada hari yang telah dijanjikan (hari Kiamat). Kamu tidak dapat meminta penundaan sesaat pun dan tidak pula percepatan.” Orang-orang yang kufur berkata, “Kami tidak akan pernah beriman kepada Al-Qur’an ini dan tidak (pula) kepada (kitab) yang sebelumnya.” (Alangkah mengerikan) jika engkau (Nabi Muhammad) melihat orang-orang zalim ketika mereka dihadapkan kepada Tuhannya (saat) sebagian mereka mengembalikan perkataan kepada sebagian yang lain (saling berbantah). (Para pengikut) yang dianggap lemah berkata kepada (para pemimpin) yang menyombongkan diri, “Seandainya bukan karenamu, niscaya kami menjadi orang-orang mukmin.” (Para pemimpin) yang menyombongkan diri berkata kepada (para pengikut) yang dianggap lemah, “Kamikah yang telah menghalangimu untuk memperoleh petunjuk setelah ia datang kepadamu? (Tidak!) Sebenarnya kamulah para pendurhaka.” Orang-orang yang dianggap lemah berkata kepada orang-orang yang menyombongkan diri, “(Tidak!) Sebenarnya tipu daya(-mu) pada waktu malam dan siang (yang menghalangi kami) ketika kamu menyuruh kami agar kufur kepada Allah dan menjadikan tandingan-tandingan bagi-Nya.” (Kedua kelompok itu) menyembunyikan penyesalan ketika melihat azab dan Kami pasangkan belenggu di leher orang-orang yang kufur. Bukankah mereka (tidak) akan dibalas, melainkan (sesuai dengan) apa yang telah mereka kerjakan?

- **S5 34:28–33 (EN) — rasio kata 0.943, rasio isi 1.000 — tanda-baca/kapitalisasi saja**
  - GANTI: «‘When» → «"When»
  - GANTI: «truthful?’» → «truthful?"»
  - GANTI: «‘For» → «"For»
  - GANTI: «[it].’» → «[it]."»
  - GANTI: «‘We» → «"We»
  - GANTI: «it.’» → «it."»
  - GANTI: «‘If» → «"If»
  - GANTI: «believers.’» → «believers."»
  - GANTI: «‘Did» → «"Did»
  - GANTI: «criminals.’» → «criminals."»
  - GANTI: «‘Rather,» → «"Rather,»
  - GANTI: «equals.’» → «equals."»
  - LIVE: And We have not sent you except comprehensively to mankind as a bringer of good tidings and a warner. But most of the people do not know. And they say, ‘When is this promise, if you should be truthful?’ Say, ‘For you is the appointment of a Day [when] you will not remain thereafter an hour, nor will you precede [it].’ And those who disbelieve say, ‘We will never believe in this Qur'an nor in that before it.’ But if you could see when the wrongdoers are made to stand before their Lord, refuting each other's words... Those who were oppressed will say to those who were arrogant, ‘If not for you, we would have been believers.’ Those who were arrogant will say to those who were oppressed, ‘Did we avert you from guidance after it had come to you? Rather, you were criminals.’ Those who were oppressed will say to those who were arrogant, ‘Rather, [it was your] conspiracy of night and day when you were ordering us to disbelieve in Allah and attribute to Him equals.’ But they will [all] confide regret when they see the punishment; and We will put shackles on the necks of those who disbelieved. Will they be recompensed except for what they used to do?
  - ACUAN: And We have not sent you except comprehensively to mankind as a bringer of good tidings and a warner. But most of the people do not know. And they say, "When is this promise, if you should be truthful?" Say, "For you is the appointment of a Day [when] you will not remain thereafter an hour, nor will you precede [it]." And those who disbelieve say, "We will never believe in this Qur'an nor in that before it." But if you could see when the wrongdoers are made to stand before their Lord, refuting each other's words... Those who were oppressed will say to those who were arrogant, "If not for you, we would have been believers." Those who were arrogant will say to those who were oppressed, "Did we avert you from guidance after it had come to you? Rather, you were criminals." Those who were oppressed will say to those who were arrogant, "Rather, [it was your] conspiracy of night and day when you were ordering us to disbelieve in Allah and attribute to Him equals." But they will [all] confide regret when they see the punishment; and We will put shackles on the necks of those who disbelieved. Will they be recompensed except for what they used to do?

- **S6 34:34–39 (ID) — rasio kata 1.000, rasio isi 1.000 — IDENTIK**
  - LIVE: Tidaklah Kami utus pemberi peringatan ke suatu negeri, kecuali orang-orang yang hidup mewah (di negeri itu) berkata, “Sesungguhnya kami ingkar pada kerasulanmu.” Mereka berkata, “Kami memiliki lebih banyak harta dan anak (daripadamu) dan kami tidak akan diazab.” Katakanlah (Nabi Muhammad), “Sesungguhnya Allah melapangkan rezeki kepada siapa yang Dia kehendaki dan menyempitkan(-nya). Akan tetapi, kebanyakan manusia tidak mengetahui(-nya).” Bukanlah harta atau anak-anakmu yang mendekatkan kamu kepada Kami sedekat-dekatnya, melainkan orang yang beriman dan beramal saleh. Mereka itulah yang memperoleh balasan yang berlipat ganda atas apa yang mereka kerjakan. Mereka aman sentosa di tempat-tempat yang tinggi (dalam surga). Orang-orang yang berusaha (menentang) ayat-ayat Kami untuk melemahkan (kemauan untuk beriman), mereka itu dihadirkan di dalam azab (neraka). Katakanlah (Nabi Muhammad), “Sesungguhnya Tuhanku melapangkan rezeki kepada siapa yang Dia kehendaki di antara hamba-hamba-Nya dan menyempitkannya.” Suatu apa pun yang kamu infakkan pasti Dia akan menggantinya. Dialah sebaik-baik pemberi rezeki.
  - ACUAN: Tidaklah Kami utus pemberi peringatan ke suatu negeri, kecuali orang-orang yang hidup mewah (di negeri itu) berkata, “Sesungguhnya kami ingkar pada kerasulanmu.” Mereka berkata, “Kami memiliki lebih banyak harta dan anak (daripadamu) dan kami tidak akan diazab.” Katakanlah (Nabi Muhammad), “Sesungguhnya Allah melapangkan rezeki kepada siapa yang Dia kehendaki dan menyempitkan(-nya). Akan tetapi, kebanyakan manusia tidak mengetahui(-nya).” Bukanlah harta atau anak-anakmu yang mendekatkan kamu kepada Kami sedekat-dekatnya, melainkan orang yang beriman dan beramal saleh. Mereka itulah yang memperoleh balasan yang berlipat ganda atas apa yang mereka kerjakan. Mereka aman sentosa di tempat-tempat yang tinggi (dalam surga). Orang-orang yang berusaha (menentang) ayat-ayat Kami untuk melemahkan (kemauan untuk beriman), mereka itu dihadirkan di dalam azab (neraka). Katakanlah (Nabi Muhammad), “Sesungguhnya Tuhanku melapangkan rezeki kepada siapa yang Dia kehendaki di antara hamba-hamba-Nya dan menyempitkannya.” Suatu apa pun yang kamu infakkan pasti Dia akan menggantinya. Dialah sebaik-baik pemberi rezeki.

- **S6 34:34–39 (EN) — rasio kata 0.956, rasio isi 1.000 — tanda-baca/kapitalisasi saja**
  - GANTI: «‘Indeed» → «"Indeed»
  - GANTI: «disbelievers.’» → «disbelievers."»
  - GANTI: «‘We» → «"We»
  - GANTI: «punished.’» → «punished."»
  - GANTI: «‘Indeed,» → «"Indeed,»
  - GANTI: «know.’» → «know."»
  - GANTI: «‘Indeed,» → «"Indeed,»
  - GANTI: «providers.’» → «providers."»
  - LIVE: And We did not send into a city any warner except that its affluent said, ‘Indeed we, in that with which you were sent, are disbelievers.’ And they said, ‘We are more [than the believers] in wealth and children, and we are not to be punished.’ Say, ‘Indeed, my Lord extends provision for whom He wills and restricts [it], but most of the people do not know.’ And it is not your wealth or your children that bring you nearer to Us in position, but it is [by being] one who has believed and done righteousness. For them there will be the double reward for what they did, and they will be in the upper chambers [of Paradise], safe [and secure]. And the ones who strive against Our verses to cause [them] failure - those will be brought into the punishment [to remain]. Say, ‘Indeed, my Lord extends provision for whom He wills of His servants and restricts [it] for him. But whatever thing you spend [in His cause] - He will compensate it; and He is the best of providers.’
  - ACUAN: And We did not send into a city any warner except that its affluent said, "Indeed we, in that with which you were sent, are disbelievers." And they said, "We are more [than the believers] in wealth and children, and we are not to be punished." Say, "Indeed, my Lord extends provision for whom He wills and restricts [it], but most of the people do not know." And it is not your wealth or your children that bring you nearer to Us in position, but it is [by being] one who has believed and done righteousness. For them there will be the double reward for what they did, and they will be in the upper chambers [of Paradise], safe [and secure]. And the ones who strive against Our verses to cause [them] failure - those will be brought into the punishment [to remain]. Say, "Indeed, my Lord extends provision for whom He wills of His servants and restricts [it] for him. But whatever thing you spend [in His cause] - He will compensate it; and He is the best of providers."

- **S7 34:40–43 (ID) — rasio kata 0.988, rasio isi 0.989 — ejaan MahaX (cetak 2019: 'MahaX' satu kata; live 'Maha X' dua kata)**
  - GANTI: «“Maha Suci» → «“Mahasuci»
  - LIVE: (Ingatlah) pada hari ketika Dia mengumpulkan mereka semua, kemudian berfirman kepada malaikat, “Apakah hanya kepadamu selama ini mereka menyembah?” Malaikat menjawab, “Maha Suci Engkau. Engkaulah pelindung kami, bukan mereka. Sebenarnya, mereka selalu menyembah jin (dan) kebanyakan mereka beriman kepadanya.” Pada hari ini sebagian kamu tidak kuasa (mendatangkan) manfaat dan (menolak) mudarat kepada sebagian yang lain. Kami katakan kepada orang-orang yang zalim, “Rasakanlah olehmu azab neraka yang selalu kamu dustakan!” Apabila dibacakan kepada mereka ayat-ayat Kami yang terang, mereka berkata, “Orang ini tidak lain hanya ingin menghalang-halangi kamu dari apa yang biasa disembah oleh nenek moyangmu.” Mereka berkata, “(Al-Qur’an) ini tidak lain hanyalah kebohongan yang diada-adakan saja.” Orang-orang yang kufur berkata tentang kebenaran (Al-Qur’an) ketika ia datang kepada mereka, “Ini tidak lain hanyalah sihir yang nyata.”
  - ACUAN: (Ingatlah) pada hari ketika Dia mengumpulkan mereka semua, kemudian berfirman kepada malaikat, “Apakah hanya kepadamu selama ini mereka menyembah?” Malaikat menjawab, “Mahasuci Engkau. Engkaulah pelindung kami, bukan mereka. Sebenarnya, mereka selalu menyembah jin (dan) kebanyakan mereka beriman kepadanya.” Pada hari ini sebagian kamu tidak kuasa (mendatangkan) manfaat dan (menolak) mudarat kepada sebagian yang lain. Kami katakan kepada orang-orang yang zalim, “Rasakanlah olehmu azab neraka yang selalu kamu dustakan!” Apabila dibacakan kepada mereka ayat-ayat Kami yang terang, mereka berkata, “Orang ini tidak lain hanya ingin menghalang-halangi kamu dari apa yang biasa disembah oleh nenek moyangmu.” Mereka berkata, “(Al-Qur’an) ini tidak lain hanyalah kebohongan yang diada-adakan saja.” Orang-orang yang kufur berkata tentang kebenaran (Al-Qur’an) ketika ia datang kepada mereka, “Ini tidak lain hanyalah sihir yang nyata.”

- **S7 34:40–43 (EN) — rasio kata 0.918, rasio isi 1.000 — tanda-baca/kapitalisasi saja**
  - GANTI: «‘Did» → «"Did»
  - GANTI: «you?’» → «you?"»
  - GANTI: «‘Exalted» → «"Exalted»
  - GANTI: «them.’» → «them."»
  - GANTI: «‘Taste» → «"Taste»
  - GANTI: «deny.’» → «deny."»
  - GANTI: «‘This» → «"This»
  - GANTI: «worshipping.’» → «worshipping."»
  - GANTI: «‘This» → «"This»
  - GANTI: «invented.’» → «invented."»
  - GANTI: «‘This» → «"This»
  - GANTI: «magic.’» → «magic."»
  - LIVE: And [mention] the Day when He will gather them all and then say to the angels, ‘Did these [people] used to worship you?’ They will say, ‘Exalted are You! You, [O Allah], are our benefactor not them. Rather, they used to worship the jinn; most of them were believers in them.’ But today you do not hold for one another [the power of] benefit or harm, and We will say to those who wronged, ‘Taste the punishment of the Fire, which you used to deny.’ And when our verses are recited to them as clear evidences, they say, ‘This is not but a man who wishes to avert you from that which your fathers were worshipping.’ And they say, ‘This is not except a lie invented.’ And those who disbelieve say of the truth when it has come to them, ‘This is not but obvious magic.’
  - ACUAN: And [mention] the Day when He will gather them all and then say to the angels, "Did these [people] used to worship you?" They will say, "Exalted are You! You, [O Allah], are our benefactor not them. Rather, they used to worship the jinn; most of them were believers in them." But today you do not hold for one another [the power of] benefit or harm, and We will say to those who wronged, "Taste the punishment of the Fire, which you used to deny." And when our verses are recited to them as clear evidences, they say, "This is not but a man who wishes to avert you from that which your fathers were worshipping." And they say, "This is not except a lie invented." And those who disbelieve say of the truth when it has come to them, "This is not but obvious magic."

- **S8 34:44–54 (ID) — rasio kata 0.995, rasio isi 0.995 — ejaan MahaX (cetak 2019: 'MahaX' satu kata; live 'Maha X' dua kata)**
  - GANTI: «Maha Dekat.”» → «Mahadekat.”»
  - LIVE: Tidaklah Kami berikan kepada mereka kitab apa pun yang mereka pelajari dan tidak (pula) Kami utus seorang pemberi peringatan kepada mereka sebelum engkau (Nabi Muhammad). Orang-orang sebelum mereka (kafir Makkah) telah mendustakan (para rasul). Padahal, mereka (kafir Makkah) itu belum sampai (menerima) sepersepuluh dari apa (nikmat) yang telah Kami anugerahkan kepada orang-orang terdahulu itu, lalu mereka mendustakan para rasul-Ku. Maka, (lihatlah) bagaimana dahsyatnya akibat kemurkaan-Ku. Katakanlah (Nabi Muhammad), “Aku hendak menasihatimu dengan satu hal saja, (yaitu) agar kamu bangkit karena Allah, baik berdua-dua maupun sendiri-sendiri, kemudian memikirkan (perihal Nabi Muhammad). Kawanmu itu tidak gila sedikit pun. Dia tidak lain hanyalah pemberi peringatan bagi kamu bahwa di hadapanmu ada azab yang keras.” Katakanlah (Nabi Muhammad), “Imbalan yang aku minta kepadamu (dari dakwah ini) hanya untuk kamu (sendiri). Imbalanku hanyalah dari Allah dan Dia Maha Menyaksikan segala sesuatu.” Katakanlah (Nabi Muhammad), “Sesungguhnya Tuhanku melempar (kebatilan) dengan kebenaran. Dia Maha Mengetahui segala yang gaib.” Katakanlah, “Kebenaran telah datang dan yang batil itu tidak akan memulai dan tidak (pula) akan mengulangi.” Katakanlah, “Jika aku sesat, sesungguhnya aku sesat untuk diriku sendiri dan jika aku mendapat petunjuk, hal itu disebabkan apa yang diwahyukan Tuhanku kepadaku. Sesungguhnya Dia Maha Mendengar lagi Maha Dekat.” (Alangkah mengerikan) seandainya engkau melihat ketika mereka (orang-orang kafir) terperanjat ketakutan (pada hari Kiamat). Mereka tidak dapat melepaskan diri dan ditangkap dari tempat yang dekat (untuk diseret ke neraka). (Ketika melihat azab) mereka berkata, “Kami beriman kepadanya (kebenaran).” Namun, bagaimana mungkin (di akhirat) mereka dapat mencapai keimanan (dengan mudah) dari tempat yang jauh (dunia fana)? Sungguh, mereka telah kufur terhadap kebenaran sebelum itu (ketika di dunia) dan melontarkan (keraguan) tentang yang gaib dari tempat yang jauh. Diberilah penghalang antara mereka dan apa yang mereka inginkan sebagaimana yang dilakukan terhadap orang-orang terdahulu yang serupa dengan mereka. Sesungguhnya mereka dahulu (di dunia) dalam keraguan yang mendalam.
  - ACUAN: Tidaklah Kami berikan kepada mereka kitab apa pun yang mereka pelajari dan tidak (pula) Kami utus seorang pemberi peringatan kepada mereka sebelum engkau (Nabi Muhammad). Orang-orang sebelum mereka (kafir Makkah) telah mendustakan (para rasul). Padahal, mereka (kafir Makkah) itu belum sampai (menerima) sepersepuluh dari apa (nikmat) yang telah Kami anugerahkan kepada orang-orang terdahulu itu, lalu mereka mendustakan para rasul-Ku. Maka, (lihatlah) bagaimana dahsyatnya akibat kemurkaan-Ku. Katakanlah (Nabi Muhammad), “Aku hendak menasihatimu dengan satu hal saja, (yaitu) agar kamu bangkit karena Allah, baik berdua-dua maupun sendiri-sendiri, kemudian memikirkan (perihal Nabi Muhammad). Kawanmu itu tidak gila sedikit pun. Dia tidak lain hanyalah pemberi peringatan bagi kamu bahwa di hadapanmu ada azab yang keras.” Katakanlah (Nabi Muhammad), “Imbalan yang aku minta kepadamu (dari dakwah ini) hanya untuk kamu (sendiri). Imbalanku hanyalah dari Allah dan Dia Maha Menyaksikan segala sesuatu.” Katakanlah (Nabi Muhammad), “Sesungguhnya Tuhanku melempar (kebatilan) dengan kebenaran. Dia Maha Mengetahui segala yang gaib.” Katakanlah, “Kebenaran telah datang dan yang batil itu tidak akan memulai dan tidak (pula) akan mengulangi.” Katakanlah, “Jika aku sesat, sesungguhnya aku sesat untuk diriku sendiri dan jika aku mendapat petunjuk, hal itu disebabkan apa yang diwahyukan Tuhanku kepadaku. Sesungguhnya Dia Maha Mendengar lagi Mahadekat.” (Alangkah mengerikan) seandainya engkau melihat ketika mereka (orang-orang kafir) terperanjat ketakutan (pada hari Kiamat). Mereka tidak dapat melepaskan diri dan ditangkap dari tempat yang dekat (untuk diseret ke neraka). (Ketika melihat azab) mereka berkata, “Kami beriman kepadanya (kebenaran).” Namun, bagaimana mungkin (di akhirat) mereka dapat mencapai keimanan (dengan mudah) dari tempat yang jauh (dunia fana)? Sungguh, mereka telah kufur terhadap kebenaran sebelum itu (ketika di dunia) dan melontarkan (keraguan) tentang yang gaib dari tempat yang jauh. Diberilah penghalang antara mereka dan apa yang mereka inginkan sebagaimana yang dilakukan terhadap orang-orang terdahulu yang serupa dengan mereka. Sesungguhnya mereka dahulu (di dunia) dalam keraguan yang mendalam.

- **S8 34:44–54 (EN) — rasio kata 0.956, rasio isi 1.000 — tanda-baca/kapitalisasi saja**
  - GANTI: «‘I» → «"I»
  - GANTI: «thought.’» → «thought."»
  - GANTI: «‘Whatever» → «"Whatever»
  - GANTI: «Witness.’» → «Witness."»
  - GANTI: «‘Indeed,» → «"Indeed,»
  - GANTI: «unseen.’» → «unseen."»
  - GANTI: «‘The» → «"The»
  - GANTI: «[it].’» → «[it]."»
  - GANTI: «‘If» → «"If»
  - GANTI: «near.’» → «near."»
  - GANTI: «‘We» → «"We»
  - GANTI: «it!’» → «it!"»
  - LIVE: And We had not given them any scriptures which they could study, and We had not sent to them before you, [O Muhammad], any warner. And those before them denied, and the people of Makkah have not attained a tenth of what We had given them. But the former peoples denied My messengers, so how [terrible] was My reproach. Say, ‘I only advise you of one [thing] - that you stand for Allah, [seeking truth] in pairs and individually, and then give thought.’ There is not in your companion any madness. He is only a warner to you before a severe punishment. Say, ‘Whatever payment I might have asked of you - it is yours. My payment is only from Allah, and He is, over all things, Witness.’ Say, ‘Indeed, my Lord projects the truth. Knower of the unseen.’ Say, ‘The truth has come, and falsehood can neither begin [anything] nor repeat [it].’ Say, ‘If I should err, I would only err against myself. But if I am guided, it is by what my Lord reveals to me. Indeed, He is Hearing and near.’ And if you could see when they are terrified but there is no escape, and they will be seized from a place nearby. And they will [then] say, ‘We believe in it!’ But how for them will be the taking [of faith] from a place far away? And they had already disbelieved in it before and would assault the unseen from a place far away. And prevention will be placed between them and what they desire, as was done with their kind before. Indeed, they were in disquieting denial.
  - ACUAN: And We had not given them any scriptures which they could study, and We had not sent to them before you, [O Muhammad], any warner. And those before them denied, and the people of Makkah have not attained a tenth of what We had given them. But the former peoples denied My messengers, so how [terrible] was My reproach. Say, "I only advise you of one [thing] - that you stand for Allah, [seeking truth] in pairs and individually, and then give thought." There is not in your companion any madness. He is only a warner to you before a severe punishment. Say, "Whatever payment I might have asked of you - it is yours. My payment is only from Allah, and He is, over all things, Witness." Say, "Indeed, my Lord projects the truth. Knower of the unseen." Say, "The truth has come, and falsehood can neither begin [anything] nor repeat [it]." Say, "If I should err, I would only err against myself. But if I am guided, it is by what my Lord reveals to me. Indeed, He is Hearing and near." And if you could see when they are terrified but there is no escape, and they will be seized from a place nearby. And they will [then] say, "We believe in it!" But how for them will be the taking [of faith] from a place far away? And they had already disbelieved in it before and would assault the unseen from a place far away. And prevention will be placed between them and what they desire, as was done with their kind before. Indeed, they were in disquieting denial.

### 5.4 shamsAlsulaimi (QS 91, 3 segmen — model DRAF skema, atribusi TERVALIDASI)

- **S1 91:1–8 (ID) — rasio kata 0.593, rasio isi 0.674 — redaksi berbeda (parafrase/pilihan kata)**
  - GANTI: «cahayanya di pagi hari,» → «sinarnya pada waktu duha (ketika matahari naik sepenggalah),»
  - GANTI: «apabila» → «saat»
  - GANTI: «apabila» → «saat»
  - GANTI: «apabila menutupinya,» → «saat menutupinya (gelap gulita),»
  - GANTI: «dan yang membangunnya,» → «serta pembuatannya,»
  - GANTI: «dan yang menghamparkannya,» → «serta penghamparannya,»
  - GANTI: «(ciptaan)nya —» → «(ciptaan)-nya,»
  - GANTI: «ketakwaannya» → «ketakwaannya,»
  - LIVE: Demi matahari dan cahayanya di pagi hari, demi bulan apabila mengiringinya, demi siang apabila menampakkannya, demi malam apabila menutupinya, demi langit dan yang membangunnya, demi bumi dan yang menghamparkannya, dan demi jiwa serta penyempurnaan (ciptaan)nya — lalu Dia mengilhamkan kepadanya (jalan) kejahatan dan ketakwaannya
  - ACUAN: Demi matahari dan sinarnya pada waktu duha (ketika matahari naik sepenggalah), demi bulan saat mengiringinya, demi siang saat menampakkannya, demi malam saat menutupinya (gelap gulita), demi langit serta pembuatannya, demi bumi serta penghamparannya, dan demi jiwa serta penyempurnaan (ciptaan)-nya, lalu Dia mengilhamkan kepadanya (jalan) kejahatan dan ketakwaannya,

- **S1 91:1–8 (EN) — rasio kata 0.591, rasio isi 0.824 — redaksi berbeda (parafrase/pilihan kata) + glosa […] hilang**
  - GANTI: «morning brightness, by» → «brightness And [by]»
  - GANTI: «as» → «when»
  - GANTI: «it, by» → «it And [by]»
  - GANTI: «as» → «when»
  - GANTI: «it, by» → «it And [by]»
  - GANTI: «as» → «when»
  - GANTI: «it, by» → «it And [by]»
  - GANTI: «heaven» → «sky»
  - GANTI: «built it, by» → «constructed it And [by]»
  - GANTI: «it, and by» → «it And [by]»
  - GANTI: «perfected» → «proportioned»
  - GANTI: «— then He» → «And»
  - GANTI: «with» → «[with discernment of]»
  - GANTI: «righteousness» → «righteousness,»
  - LIVE: By the sun and its morning brightness, by the moon as it follows it, by the day as it displays it, by the night as it covers it, by the heaven and He who built it, by the earth and He who spread it, and by the soul and He who perfected it — then He inspired it with its wickedness and its righteousness
  - ACUAN: By the sun and its brightness And [by] the moon when it follows it And [by] the day when it displays it And [by] the night when it covers it And [by] the sky and He who constructed it And [by] the earth and He who spread it And [by] the soul and He who proportioned it And inspired it [with discernment of] its wickedness and its righteousness,

- **S2 91:9–10 (ID) — rasio kata 0.538, rasio isi 0.846 — redaksi berbeda (parafrase/pilihan kata)**
  - GANTI: «Sungguh» → «sungguh»
  - GANTI: «menyucikan jiwa itu;» → «menyucikannya (jiwa itu)»
  - GANTI: «merugi» → «rugi»
  - GANTI: «mengotorinya» → «mengotorinya.»
  - LIVE: Sungguh beruntung orang yang menyucikan jiwa itu; dan sungguh merugi orang yang mengotorinya
  - ACUAN: sungguh beruntung orang yang menyucikannya (jiwa itu) dan sungguh rugi orang yang mengotorinya.

- **S2 91:9–10 (EN) — rasio kata 0.303, rasio isi 0.364 — redaksi berbeda (parafrase/pilihan kata) + glosa […] hilang**
  - GANTI: «Successful indeed is the one» → «He has succeeded»
  - GANTI: «his soul; and» → «it, And he has»
  - HAPUS: «indeed is the one»
  - GANTI: «corrupts» → «instills»
  - TAMBAH: «[with corruption].»
  - LIVE: Successful indeed is the one who purifies his soul; and failed indeed is the one who corrupts it
  - ACUAN: He has succeeded who purifies it, And he has failed who instills it [with corruption].

- **S3 91:11–15 (ID) — rasio kata 0.625, rasio isi 0.822 — redaksi berbeda (parafrase/pilihan kata)**
  - GANTI: «Tsamud» → «Samud»
  - HAPUS: «(zalim);»
  - HAPUS: «bangkit»
  - TAMBAH: «bangkit»
  - GANTI: «membunuh unta); lalu» → «menyembelih unta betina Allah).»
  - TAMBAH: «lalu»
  - GANTI: «mereka: (biarkanlah)» → «mereka, “(Biarkanlah)»
  - GANTI: «dan (jangan ganggu) minumannya. Namun» → «beserta minumannya.” Namun,»
  - TAMBAH: «kemudian»
  - TAMBAH: «(Saleh)»
  - GANTI: «unta itu; maka» → «(unta betina) itu. Maka,»
  - HAPUS: «mereka»
  - GANTI: «dosa mereka,» → «dosa-dosanya,»
  - HAPUS: «Dia»
  - GANTI: «(mereka dengan tanah); dan» → «mereka (dengan tanah).»
  - GANTI: «akibatnya» → «akibatnya.»
  - LIVE: (Kaum) Tsamud telah mendustakan (rasulnya) karena mereka melampaui batas (zalim); ketika bangkit orang yang paling celaka di antara mereka (untuk membunuh unta); lalu Rasul Allah (Saleh) berkata kepada mereka: (biarkanlah) unta betina Allah ini dan (jangan ganggu) minumannya. Namun mereka mendustakannya dan menyembelih unta itu; maka Tuhan mereka membinasakan mereka karena dosa mereka, lalu Dia meratakan (mereka dengan tanah); dan Dia tidak takut terhadap akibatnya
  - ACUAN: (Kaum) Samud telah mendustakan (rasulnya) karena mereka melampaui batas ketika orang yang paling celaka di antara mereka bangkit (untuk menyembelih unta betina Allah). Rasul Allah (Saleh) lalu berkata kepada mereka, “(Biarkanlah) unta betina Allah ini beserta minumannya.” Namun, mereka kemudian mendustakannya (Saleh) dan menyembelih (unta betina) itu. Maka, Tuhan membinasakan mereka karena dosa-dosanya, lalu meratakan mereka (dengan tanah). Dia tidak takut terhadap akibatnya.

- **S3 91:11–15 (EN) — rasio kata 0.504, rasio isi 0.667 — redaksi berbeda (parafrase/pilihan kata) + glosa […] hilang**
  - GANTI: «(their messenger) because» → «[their prophet] by reason»
  - GANTI: «transgression; when» → «transgression, When»
  - GANTI: «among» → «of»
  - GANTI: «rose up (to kill» → «was sent forth. And»
  - GANTI: «camel); then the Messenger» → «messenger»
  - GANTI: «(Salih)» → «[Salih]»
  - GANTI: «them: (leave) this» → «them, "[Do not harm] the»
  - GANTI: «and (do not hinder)» → «or [prevent»
  - GANTI: «drink.» → «from] her drink."»
  - GANTI: «slaughtered her; so» → «hamstrung her. So»
  - GANTI: «destroyed» → «brought down upon»
  - TAMBAH: «destruction»
  - GANTI: «levelled them; and» → «made it equal [upon all of them]. And»
  - TAMBAH: «thereof.»
  - LIVE: Thamud denied (their messenger) because of their transgression; when the most wretched among them rose up (to kill the camel); then the Messenger of Allah (Salih) said to them: (leave) this she-camel of Allah and (do not hinder) her drink. But they denied him and slaughtered her; so their Lord destroyed them for their sin and levelled them; and He does not fear the consequence
  - ACUAN: Thamud denied [their prophet] by reason of their transgression, When the most wretched of them was sent forth. And the messenger of Allah [Salih] said to them, "[Do not harm] the she-camel of Allah or [prevent her from] her drink." But they denied him and hamstrung her. So their Lord brought down upon them destruction for their sin and made it equal [upon all of them]. And He does not fear the consequence thereof.

### 5.5 muminunIslahi S1 (QS 23:1–11)

- **S1 23:1–11 (ID) — rasio kata 0.937, rasio isi 0.964 — redaksi berbeda (parafrase/pilihan kata)**
  - TAMBAH: «Sesungguhnya mereka tidak tercela (karena menggaulinya).»
  - GANTI: «mereka serta orang-orang» → «mereka. Orang-orang»
  - LIVE: Sungguh, beruntunglah orang-orang mukmin. (Yaitu) orang-orang yang khusyuk dalam salatnya, orang-orang yang meninggalkan (perbuatan dan perkataan) yang tidak berguna, orang-orang yang menunaikan zakat, dan orang-orang yang menjaga kemaluannya, kecuali terhadap istri-istri mereka atau hamba sahaya yang mereka miliki. Maka, siapa yang mencari (pelampiasan syahwat) selain itu, mereka itulah orang-orang yang melampaui batas. (Sungguh beruntung pula) orang-orang yang memelihara amanat dan janji mereka serta orang-orang yang memelihara salat mereka. Mereka itulah orang-orang yang akan mewarisi. (Yaitu) orang-orang yang akan mewarisi (surga) Firdaus. Mereka kekal di dalamnya.
  - ACUAN: Sungguh, beruntunglah orang-orang mukmin. (Yaitu) orang-orang yang khusyuk dalam salatnya, orang-orang yang meninggalkan (perbuatan dan perkataan) yang tidak berguna, orang-orang yang menunaikan zakat, dan orang-orang yang menjaga kemaluannya, kecuali terhadap istri-istri mereka atau hamba sahaya yang mereka miliki. Sesungguhnya mereka tidak tercela (karena menggaulinya). Maka, siapa yang mencari (pelampiasan syahwat) selain itu, mereka itulah orang-orang yang melampaui batas. (Sungguh beruntung pula) orang-orang yang memelihara amanat dan janji mereka. Orang-orang yang memelihara salat mereka. Mereka itulah orang-orang yang akan mewarisi. (Yaitu) orang-orang yang akan mewarisi (surga) Firdaus. Mereka kekal di dalamnya.

- **S1 23:1–11 (EN) — rasio kata 0.780, rasio isi 0.922 — redaksi berbeda (parafrase/pilihan kata)**
  - GANTI: «succeeded.» → «succeeded:»
  - GANTI: «submissive.» → «submissive»
  - GANTI: «speech.» → «speech»
  - GANTI: «doers» → «observant»
  - GANTI: «zakat.» → «zakah»
  - GANTI: «parts, except» → «parts Except»
  - GANTI: «possess.» → «possess, for indeed, they will not be blamed -»
  - GANTI: «that —» → «that, then»
  - GANTI: «transgressors.» → «transgressors -»
  - TAMBAH: «their»
  - GANTI: «attentive.» → «attentive»
  - TAMBAH: «carefully»
  - GANTI: «prayers.» → «prayers -»
  - GANTI: «who» → «Who»
  - LIVE: Certainly will the believers have succeeded. They who are during their prayer humbly submissive. And they who turn away from ill speech. And they who are doers of zakat. And they who guard their private parts, except from their wives or those their right hands possess. But whoever seeks beyond that — those are the transgressors. And they who are to their trusts and promises attentive. And they who maintain their prayers. Those are the inheritors who will inherit al-Firdaus. They will abide therein eternally.
  - ACUAN: Certainly will the believers have succeeded: They who are during their prayer humbly submissive And they who turn away from ill speech And they who are observant of zakah And they who guard their private parts Except from their wives or those their right hands possess, for indeed, they will not be blamed - But whoever seeks beyond that, then those are the transgressors - And they who are to their trusts and their promises attentive And they who carefully maintain their prayers - Those are the inheritors Who will inherit al-Firdaus. They will abide therein eternally.

## 6. Yang TIDAK dilakukan (sesuai tugas)

- Tidak ada edit prototipe (tidak ada perubahan pada `index.html` live maupun berkas payload Gelombang 8/9 lama); tidak ada push GitHub; tidak ada email; tidak ada Agent37.
- Tidak menyentuh cacat tombol UI pemilih Islahi (§9A 142) — hanya disebut di modelNote sebagai perbaikan terpisah, seperti pola Gelombang 8/9.
- Tidak menyentuh kerja main chat atau portal geometryqu.
- Tidak ada butir §9A baru yang dinomori di sini — koreksi §5 dan payload §2 adalah usulan untuk sintesis koordinator.

## 7. Berkas kerja

- `hidden_files/payload-w10-trans-maidahIslahi.txt` — payload QS 5 (24 segmen).
- `hidden_files/payload-w10-trans-kahfIslahi.txt` — payload QS 18 (8 segmen).
- `hidden_files/payload-w10-trans-muminunIslahi.txt` — payload QS 23 (S2–S7; S1 tetap live).
- `hidden_files/payload-w10-trans-qasasIslahi.txt` — payload QS 28 (7 segmen).
- Laporan ini: `hidden_files/validasi-otomatis-gelombang10-tim-E-payload-gel8.md`.
- Skrip kerja (sementara, di /tmp, bukan deliverable): `/tmp/w10-build.py` (bangun payload), `/tmp/w10-verify.py` (verifikasi + daftar koreksi), `/tmp/w10-build.json`, `/tmp/w10-verify.json`, `/tmp/w10-corrections.json`.
