# Audit trans.ar prototipe geometri + opsi penyelesaian jujur (2026-12-11)

Audit laporan saja — prototipe/standar tidak disunting, tidak ada push.
Sumber: LIVE artifact `prototipe-geometri-al-qur-an` (objek `RING_MODELS`
diparse programatik: 204 model, 1.350 segmen) dan Tanzil v1.1
`hidden_files/tanzil/quran-uthmani-txt2.txt` (6.236 ayat) untuk estimasi.

## 1. Keadaan terverifikasi

Koreksi atas fakta awal: `trans.id`/`trans.en` terisi **1.350/1.350**
(bukan 1.248 — angka lama itu hitungan grep yang melewatkan template
literal). Yang kosong hanya `trans.ar`: terisi sungguhan **54/1.350**,
kosong 1.296. Fallback AR sudah dihapus 2026-12-09; render hanya
menampilkan baris `trans.ar` bila ada, tidak pernah fallback Indonesia.

Penting untuk menilai urgensi: mode AR **bukan** halaman kosong.
Terisi penuh dalam bahasa Arab: `title` 204/204, `source` 204/204,
`modelNote` 204/204, `theme.ar` 1.350/1.350, `note.ar` 1.350/1.350,
`seg.ar` (teks ayat pertama rentang, dari Tanzil) 1.350/1.350.
Label segmen (`lab`) netral bahasa (A, B′, S1, …) kecuali 6 segmen
berlabel tiga bahasa yang juga terisi. Jadi yang hilang di mode AR
hanya satu baris per segmen: baris `trans`.

## 2. Ke-54 segmen terisi: pola isinya

Terkonsentrasi utuh di **11 model**, semuanya terisi 100%, 193 model
lain 0% — tidak ada model terisi sebagian:

| Model | Segmen | Rentang contoh |
|---|---|---|
| `baqarah` | 7/7 | 2:1–39 … 2:243–286 |
| `yusuf` | 7/7 | 12:1–3 … 12:102–111 |
| `kahf` | 8/8 | 18:1–8 … 18:100–110 |
| `nur` | 8/8 | 24:1–10 … 24:58–64 |
| `mulk` | 6/6 | 67:1–4 … 67:28–30 |
| `qasas` | 3/3 | 28:1–52 … 28:69–88 |
| `qaf`, `dhariyat`, `tur`, `najm`, `waqiah` | 3/3 masing-masing | tripartit Farrin QS 50–56 |

Pola isi: **ringkasan Arab sejajar** dengan `trans.id`/`trans.en`
model yang sama — parafrase isi rentang dalam 1–3 kalimat, bukan
terjemahan ayat dan bukan pengulangan tema. Contoh `kahf` 18:9–26:
id "Pemuda beriman berlindung di gua dari penguasa zalim, tertidur
309 tahun…" ↔ ar "فتية مؤمنون يلجأون إلى كهف من طاغية، ينامون 309
سنين…". Rata-rata panjang: id 301 karakter, ar 199 karakter
(rasio ar/id ≈ 0,66). Ini model-model inti awal prototipe; konvensi
pengisian `trans.ar` tampaknya berhenti ketika model-model berikutnya
masuk dengan pola terjemahan verbatim (lihat §3).

Catatan kejujuran: ke-54 ringkasan Arab ini **tidak ditandai DRAF**
di mana pun (tidak ada penyebutan `trans.ar` di modelNote mana pun).
Isinya komposisi lab, sejajar statusnya dengan ringkasan Arab
al-Gharnathi yang ditandai DRAF — penandaan retroaktif layak
dipertimbangkan apa pun opsi yang dipilih.

## 3. Temuan kunci: 1.296 kosong itu dua populasi berbeda

`trans` ternyata heterogen, dan partisinya bersih per model
(0 model campuran):

- **838 segmen terjemahan verbatim (111 model):** `trans.id` =
  Kemenag 2019 dan `trans.en` = Saheeh International, gabungan
  per-ayat verbatim dalam kutip kurva + sitasi rentang (pola tercatat
  standar, mis. §9A 225: "`trans.ar` tetap \"\""). Total 1.118.355
  karakter id; mencakup 6.526 instans-ayat.
- **458 segmen ringkasan (82 model):** `trans.id`/`trans.en` =
  parafrase ringkas komposisi lab, sama genusnya dengan 54 yang
  sudah punya `trans.ar`. Rata-rata id 285 karakter (median 221);
  total 130.639 karakter id; mencakup ±2.963 instans-ayat.

Konsekuensi: "mengisi trans.ar" bukan satu pekerjaan. Untuk populasi
verbatim, padanan Arab yang setara bukanlah terjemahan (teks Arab
adalah aslinya, sudah tampil sebagai `seg.ar` ayat pertama) dan
menerjemahkan balik Kemenag/Saheeh ke Arab adalah pekerjaan absurd
yang mengarang. Untuk populasi ringkasan, padanannya persis seperti
54 yang sudah ada: ringkasan Arab komposisi lab.

## 4. Adakah sumber Arab terbit yang bisa dikutip?

Untuk tema/ringkasan segmen: **tidak**. Batas segmen adalah
komposisi skema Farrin/Cuypers/Islahi/dll. sebagaimana dimodelkan lab;
tidak ada terbitan Arab yang meringkas persis rentang-rentang itu
dengan parafrase yang sejajar `trans.id`. Ringkasan tafsir Arab per
surah memang ada (mis. al-Mukhtasar, al-Sa'di), tetapi tidak sejajar
batas segmen lab — mengutipnya seolah ringkasan segmen adalah
atribusi keliru, ditambah soal hak cipta teks modern. Satu-satunya
sumber Arab terbit yang jujur untuk populasi verbatim adalah teks
Qur'an itu sendiri (Tanzil), yang perannya sudah dipegang `seg.ar`.

## 5. Opsi penyelesaian

### (a) Biarkan kosong jujur

Mode AR tetap kaya (§1); yang hilang satu baris ringkasan per segmen.
Biaya nol, risiko nol, konsisten dengan aturan keras lab. Kekurangan:
11 model punya baris ekstra yang 193 model tidak punya — inkonsistensi
tampak, walau jujur. Bisa diperhalus dengan satu baris penjelasan di
UI mode AR ("ringkasan Arab belum tersedia untuk model ini; teks ayat
di atas dari Tanzil") agar kekosongan terbaca sebagai keputusan,
bukan kerusakan.

### (b) Ringkasan Arab komposisi lab ditandai DRAF (preseden al-Gharnathi)

Masuk akal **hanya untuk 458 segmen ringkasan** (82 model).
Estimasi beban: ±86.000 karakter Arab hasil akhir (130.639 karakter
id × rasio 0,66), rata-rata ±188 karakter/segmen, ±5–6 segmen/model.
Pekerjaan per segmen: susun ringkasan Arab dari `trans.id`/`trans.en`
dengan terminologi mengikuti `theme.ar`/`note.ar` segmen yang sama
(basis istilah sudah ada dan konsisten), salin angka/rujukan persis,
lalu verifikasi anchor 0×→1× per edit seperti biasa. 458 edit
terverifikasi — setara beberapa gelombang kerja builder, bisa dicicil
per kelompok model (mis. model utama dulu, varian DRAF belakangan).

Risiko mutu: (i) istilah teologis/nama diri tidak konsisten antar
gelombang — mitigasi: glosarium kecil dari `theme.ar` yang sudah ada;
(ii) ringkasan Arab menyimpang makna dari id/en — mitigasi: susun dari
kedua bahasa sumber + pemeriksaan silang, tandai DRAF; (iii) beban
pemeliharaan: bila `trans.id` ringkasan kelak dikoreksi, `trans.ar`
ikut kedaluwarsa tanpa penanda — mitigasi: catat di §9A bahwa
`trans.ar` mengikuti `trans.id` per tanggal pengisian; (iv) tanpa
penandaan UI, pembaca Arab bisa mengira ini kutipan sumber —
mitigasi: label DRAF/komposisi-lab yang tampak di mode AR, dan
penandaan retroaktif untuk 54 yang sudah ada.

Untuk 838 segmen verbatim opsi (b) **tidak** dianjurkan: ringkasan
Arab di samping terjemahan verbatim id/en mengubah semantik field
antar bahasa dan mengaburkan status verbatim yang sudah terverifikasi.

### (c) Opsi jujur lain

- **(c1) Isi `trans.ar` verbatim dengan teks Tanzil rentang penuh**
  (programatik, jujur, tanpa karangan). Estimasi: ±733.000 karakter
  Arab untuk 838 segmen — berkas membengkak ±12%, UI mode AR menjadi
  dinding teks yang mengulang `seg.ar`, dan label "terjemahan" untuk
  teks asli menyesatkan. Tidak dianjurkan.
- **(c2) Hibrida:** (b) untuk 458 segmen ringkasan + (a) untuk 838
  verbatim, ditambah baris penjelasan UI mode AR dan penandaan DRAF
  retroaktif 54 lama. Sesudahnya: setiap model ringkasan punya baris
  Arab sejajar; model verbatim jujur tanpa baris itu karena teks
  Arabnya adalah ayat itu sendiri.
- **(c3) Parsial terprioritas:** (b) hanya untuk model utama/TERVALIDASI
  di antara 82 model ringkasan, sisanya menyusul atau dibiarkan.
  Mengurangi beban awal; inkonsistensi antar model bertahan lebih lama.

## 6. Rekomendasi

**Opsi (c2) hibrida, dicicil per gelombang**, dengan tiga syarat
kejujuran: (1) penandaan DRAF/komposisi-lab yang tampak untuk semua
`trans.ar` ringkasan termasuk 54 lama; (2) baris penjelasan di mode
AR untuk model verbatim; (3) pencatatan §9A per gelombang termasuk
tanggal acuan `trans.id`. Alasan: ini satu-satunya opsi yang membuat
mode AR setara informasinya dengan ID/EN di tempat kesetaraan itu
memang ada (ringkasan), tanpa mengarang terjemahan Arab untuk teks
yang aslinya sudah Arab (verbatim), dan beban ±458 ringkasan pendek
sebanding dengan gelombang-gelombang terjemahan yang sudah pernah
dikerjakan lab. Bila beban itu tidak diinginkan sekarang, opsi (a)
plus baris penjelasan UI adalah keadaan jujur yang layak dipertahankan
— kekosongan `trans.ar` saat ini bukan cacat, hanya belum diputuskan.
