# Gelombang 6 — Tim B: Cek Wayback Farrin/Baalbaki 2014 + Draf Entri ILL (proposal-only)

**Tim:** B — Gelombang 6 validasi otomatis
**Tanggal cek:** 2026-12-02 (pukul ~09:04 PST; cap waktu crawl 17:04 UTC)
**Status dokumen:** PROPOSAL-ONLY. Tidak ada perubahan berkas lain, tidak ada perubahan prototipe, tidak ada email, tidak ada push GitHub, tidak ada penambahan ke daftar ILL.
**Karya yang dicek:** Raymond K. Farrin, "Concentric Symmetry in the Qur'an: Suras al-Fatiha, al-Rahman, and al-Nas", dalam Ramzi Baalbaki (ed.), *Margaret Weyerhaeuser Jewett Chair of Arabic Occasional Papers*, AUB, 2014, hlm. 1–24 — makalah kuliah (occasional paper) dari kuliah 21 Nov 2013.
**Konteks:** §9A 137 (disetujui pengguna 2026-12-02 08:48 PST) menyatakan klaim cincin internal QS 114-nya TETAP TERBLOKIR. Tautan AUB 404 terverifikasi ulang 2026-12-02; 12 rute alternatif nol berhasil (Gelombang 5 Tim C).

---

## A) Hasil cek Wayback — GAGAL / TIDAK DAPAT DITENTUKAN (jujur: bukan "tidak ada snapshot")

**Tidak ada isi PDF snapshot yang terbaca dalam ronde ini. Tidak ada klaim keberhasilan.** Yang berikut adalah respons persis yang diterima, per upaya:

### URL persis yang dicek (verbatim, dari laporan Gelombang 5 Tim C)

```
https://www.aub.edu/fas/jewett-chair/papers/Documents/concentric-symmetry-in-the-quran-suras%20al-fatiha,%20al-rahman%20and%20al-nas.pdf
```

### Upaya 1 — Availability API (3×, semua gagal di tingkat tool, tidak pernah sampai ke archive.org)

URL yang diminta:

```
https://archive.org/wayback/available?url=https://www.aub.edu/fas/jewett-chair/papers/Documents/concentric-symmetry-in-the-quran-suras%20al-fatiha,%20al-rahman%20and%20al-nas.pdf
```

(juga dicoba dengan nilai parameter yang di-encode penuh sebagai `%3A%2F%2F…%2520…%252C…`, dan dengan nilai sederhana `aub.edu` sebagai uji kontrol)

Respons persis (ketiga upaya, identik):

```json
{"error":"user_url_changed","error_code":"user_url_changed","message":"The entry link has not been opened yet. This call omitted or changed it; nothing was opened.","original_urls":["https://archive.org/wayback/available?url="],"retryable":true}
```

Artinya: tool `browser.open` memotong nilai parameter `url=` (bahkan pada uji kontrol `?url=aub.edu`), sehingga permintaan tidak pernah diteruskan ke archive.org. Uji kontrol `https://example.com/?a=b` berhasil dibuka, jadi pemotongan ini spesifik pada parameter bernama `url=` yang nilainya menyerupai URL. **Tidak ada respons dari archive.org yang diterima lewat jalur ini — bukan bukti ada/tidaknya snapshot.**

### Upaya 2 — CDX API (1×, gagal di tingkat tool yang sama)

URL yang diminta:

```
https://web.archive.org/cdx/search/cdx?url=aub.edu%2Ffas%2Fjewett-chair%2Fpapers%2FDocuments%2Fconcentric-symmetry-in-the-quran-suras%2520al-fatiha%252C%2520al-rahman%2520and%2520al-nas.pdf&output=json
```

Respons persis: `user_url_changed` yang sama (`original_urls: ["https://web.archive.org/cdx/search/cdx?url="]`). Tidak pernah sampai ke archive.org.

### Upaya 3 — Timemap, bentuk path (sampai ke archive.org, ditolak)

URL yang diminta:

```
https://web.archive.org/web/timemap/link/https://www.aub.edu/fas/jewett-chair/papers/Documents/concentric-symmetry-in-the-quran-suras%20al-fatiha,%20al-rahman%20and%20al-nas.pdf
```

Respons persis: `browser.open failed: Page not found … (HTTP error response, http_status=403 — access denied)`, `failure_stage: source_fetch`, `kind: upstream_access_rejected`. Upaya ini TIDAK diulang (sesuai arahan runtime).

### Upaya 4 — Redirect snapshot langsung `/web/2020id_/…` (sampai ke archive.org, ditolak)

URL yang diminta:

```
https://web.archive.org/web/2020id_/https://www.aub.edu/fas/jewett-chair/papers/Documents/concentric-symmetry-in-the-quran-suras%20al-fatiha,%20al-rahman%20and%20al-nas.pdf
```

Respons persis: HTTP 403 yang sama (`upstream_access_rejected`, `service_status: 200`, `upstream_status: 403`). Upaya ini TIDAK diulang.

### Upaya 5 — Pencarian web (3 kueri, tidak menemukan snapshot)

1. `Farrin "Concentric Symmetry in the Qur'an" al-Fatiha al-Rahman al-Nas web.archive.org`
2. `"concentric-symmetry-in-the-quran-suras" aub.edu archive`
3. `web.archive.org "concentric-symmetry-in-the-quran-suras"`

Hasil: **tidak satu pun hasil mengarah ke `web.archive.org`** untuk berkas ini. Yang terkonfirmasi dari pencarian hanyalah data bibliografis (daftar publikasi Farrin, AUK, PDF Sep 2026): "Concentric Symmetry in the Qur'an: Suras al-Fatiha, al-Rahman, and al-Nas." In *Margaret Weyerhaeuser Jewett Chair of Arabic Occasional Papers*, edited by Ramzi Baalbaki, 1–24. Beirut: American University of Beirut, 2014. — konsisten dengan sitasi lab. Tidak adanya hasil indeks bukan bukti tidak adanya snapshot (Wayback umumnya tidak terindeks mesin pencari umum).

### Upaya 6 — Halaman induk AUB live (berhasil dibaca; tautan unduh tetap 404)

Halaman `https://www.aub.edu/fas/jewett-chair/Pages/occasional_papers.aspx` berhasil dibaca (crawl 2026-12-02 17:04 UTC): masih mencantumkan kuliah Farrin 21 Nov 2013 dengan tombol "Download lecture". Mengikuti tautan itu (outlink 0) menghasilkan:

> `browser.open failed: Page not found for 'https://www.aub.edu/fas/jewett-chair/papers/Documents/concentric-symmetry-in-the-quran-suras%20al-fatiha,%20al-rahman%20and%20al-nas.pdf' (HTTP error response, http_status=404 — the URL may not exist)`

Jadi **tautan unduh di halaman live AUB masih mengarah ke URL persis yang sama, dan URL itu tetap 404** — verifikasi ulang 2026-12-02 terkonfirmasi sekali lagi lewat jalur ini.

### Kesimpulan Bagian A

| Pertanyaan | Jawaban ronde ini |
|---|---|
| Apakah ada snapshot Wayback? | **Tidak dapat ditentukan.** Availability API dan CDX API tidak dapat dikueri (tool memotong parameter `url=`); dua endpoint path-form dijawab archive.org dengan HTTP 403; pencarian web tidak menemukan tautan snapshot terindeks. |
| Apakah isi PDF snapshot terbaca? | **Tidak.** Tidak ada halaman snapshot, apalagi isi PDF, yang berhasil dibaca. |
| Apakah analisis al-Nas (hlm. 5 makalah; komunikasi pribadi Omer Abid, 12 Sep 2013) terverifikasi? | **Tidak.** Petunjuk lama itu tetap belum terverifikasi dari primer. |
| Apakah tautan AUB live masih 404? | **Ya — terverifikasi ulang 2026-12-02** lewat tombol "Download lecture" di halaman occasional papers AUB. |

**Penegasan disiplin:** laporan ini TIDAK mengklaim Wayback berhasil, TIDAK mengklaim snapshot ada/tidak ada, dan TIDAK mengklaim isi makalah terbaca. Yang terbukti hanya: (i) tautan live tetap 404; (ii) pengecekan Wayback lewat jalur teks-fetch yang tersedia bagi tim ini gagal karena penolakan akses (403) dan keterbatasan tool pada parameter `url=`.

---

## B) Penilaian isi — TIDAK ADA YANG DAPAT DINILAI

Karena tidak ada snapshot yang terbaca, **tidak ada penilaian isi yang dapat dibuat**: tidak ada segmen, tidak ada pusat, tidak ada bukti ayat yang dapat dicatat untuk cincin internal QS 114 dari ronde ini — bahkan sekadar "klaim tanpa batas ayat" pun tidak dapat dicatat, karena sumbernya sendiri belum terlihat. Status QS 114 tetap seperti yang dinyatakan §9A 137: TERBLOKIR.

Catatan kejujuran tambahan: buku Farrin *Structure and Qur'anic Interpretation* (White Cloud Press, 2014) adalah karya yang berbeda dari makalah occasional paper ini; apakah buku itu memuat ulang analisis al-Nas yang sama **belum terverifikasi** dan bukan dasar validasi apa pun dalam laporan ini.

---

## C) Draf entri ILL — HANYA DRAF, BUKAN PUTUSAN MENAMBAH

Draf berikut mengikuti format butir 12 (MIDEO 22) di `hidden_files/daftar-ill-ptiq.md`. **Draf ini TIDAK ditambahkan ke daftar ILL.** Penambahan apa pun menunggu putusan tersendiri pengguna — menyetujui §9A 137 TIDAK ikut menyetujui penambahan ini. Nomor butir dan prioritas di bawah ini usulan sementara; koordinator menetapkan nomor akhir.

### 13. (DRAF) Farrin, "Concentric Symmetry in the Qur'an" — Occasional Paper AUB 2014 (QS 114)

- **Judul:** "Concentric Symmetry in the Qur'an: Suras al-Fatiha, al-Rahman, and al-Nas"
- **Pengarang:** Raymond K. Farrin
- **Penerbit/tahun:** Dalam Ramzi Baalbaki (ed.), *Margaret Weyerhaeuser Jewett Chair of Arabic Occasional Papers*, American University of Beirut, 2014, hlm. 1–24. (Makalah kuliah dari kuliah 21 Nov 2013, diselenggarakan bersama oleh Sheikh Zayid bin Sultan al Nahyan Chair in Islamic Studies dan Margaret Weyerhaeuser Jewett Chair of Arabic.)
- **Bagian yang dibutuhkan:** Makalah lengkap hlm. 1–24; khususnya analisis al-Nas (QS 114) — petunjuk lama: hlm. 5 makalah merangkum komunikasi pribadi Omer Abid, 12 Sep 2013.
- **Alasan:** Validasi primer klaim cincin internal QS 114 (al-Nas) untuk lab geometri. Klaim ini TETAP TERBLOKIR (§9A 137, disetujui pengguna 2026-12-02 08:48 PST); tanpa bacaan primer atas makalah ini, klaim tidak dapat dicatat maupun dinaikkan statusnya.
- **Catatan:** Tautan PDF AUB (`https://www.aub.edu/fas/jewett-chair/papers/Documents/concentric-symmetry-in-the-quran-suras%20al-fatiha,%20al-rahman%20and%20al-nas.pdf`) 404, terverifikasi ulang 2026-12-02 lewat tombol "Download lecture" di halaman occasional papers AUB. Cek Wayback ronde ini (Gelombang 6 Tim B, 2026-12-02) GAGAL/TIDAK DAPAT DITENTUKAN: Availability API dan CDX API tidak dapat dikueri (tool memotong parameter `url=`); timemap dan redirect snapshot `/web/2020id_/…` dijawab archive.org dengan HTTP 403; pencarian web tidak menemukan tautan snapshot terindeks. 12 rute alternatif sebelumnya nol berhasil (Gelombang 5 Tim C). **Jalur paling menjanjikan: Jafet Library, AUB — penerbitnya AUB sendiri** (penerbit makalah adalah AUB; perpustakaan induknya paling mungkin menyimpan salinan cetak/arsip occasional paper ini). **Draf ini menunggu putusan tersendiri pengguna — menyetujui §9A 137 TIDAK ikut menyetujui penambahan ini.**
- **Prioritas yang diusulkan:** 2 (bersama butir 2 + 12, klaster QS 91/114 — keduanya penentu model Juz 'Amma yang masih terblokir/DRAF; QS 114 adalah satu-satunya klaim cincin internal yang berstatus TERBLOKIR penuh, bukan DRAF).

---

## D) Rekomendasi — SATU rekomendasi

**Cincin internal QS 114 TETAP TERBLOKIR; tidak ada yang dapat dicatat atau dinaikkan dari ronde ini.**

Usulan §9A sementara (nomor akhir ditetapkan koordinator; mulai 139):

> **§9A 139 (DIAJUKAN, menunggu putusan pengguna):** (a) Hasil cek Wayback Gelombang 6 Tim B atas makalah Farrin/Baalbaki 2014 dicatat sebagai GAGAL/TIDAK DAPAT DITENTUKAN — bukan sebagai bukti tidak adanya snapshot; (b) klaim cincin internal QS 114 tetap TERBLOKIR sesuai §9A 137, tanpa perubahan status; (c) draf entri ILL butir 13 (Farrin/Baalbaki 2014, jalur Jafet Library AUB) diajukan sebagai penambahan daftar ILL, menunggu putusan tersendiri pengguna.

**Rute berikutnya yang disarankan (berurutan):**

1. **Putusan pengguna atas draf ILL butir 13** — bila disetujui, PTIQ meminta salinan makalah lengkap (hlm. 1–24) via ILL, jalur utama Jafet Library AUB.
2. **Cek ulang Wayback lewat live browser** (di luar jangkauan tim ini — subagent ini tidak dapat mengoperasikan live browser): archive.org menjawab 403 pada text-fetch, tetapi live browser mungkin dapat membuka halaman kalender Wayback / availability API secara interaktif. Bila snapshot ditemukan dan PDF-nya terbaca, nilai skema QS 114 dari primer dan ajukan §9A lanjutan.
3. **Opsi kontak penulis** (dilakukan pengguna sendiri, bukan oleh lab tanpa instruksi — mengikuti pola bagian "Opsi email penulis" di daftar ILL): minta salinan makalah kepada Raymond K. Farrin (saat ini American University of Kuwait) atau kepada Ramzi Baalbaki / Jewett Chair, AUB. Alamat email JANGAN ditebak — cari lewat direktori resmi AUK/AUB sebelum mengirim.

**Yang TIDAK dilakukan dalam ronde ini:** tidak ada perubahan berkas lain; tidak ada sentuhan prototipe; tidak ada email; tidak ada push GitHub; tidak ada penambahan ke daftar ILL; tidak ada klaim TERVALIDASI dari sumber sekunder (Heavenly Order/AyahGuide/QuranClub saja tidak cukup — K4); tidak ada pemakaian AlQuranCloud/quran-uthmani; hanya sumber gratis dan legal yang dipakai.
