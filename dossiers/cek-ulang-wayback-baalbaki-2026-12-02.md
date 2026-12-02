# Cek Ulang Wayback — Farrin/Baalbaki 2014 (QS 114) — 2026-12-02

**Tugas live browser:** `browser-task:e45be32f-9b5b-5885-9893-55a1b73bb9ee`
(cloud browser, Environment 2), berjalan **2026-12-02 13:33–13:36 PST**
(21:33–21:36 UTC, terukur runtime, 2 menit).
Protokol: Gelombang 7 Tim C §3.2 (8 langkah).

**Karya:** Raymond K. Farrin, "Concentric Symmetry in the Qur'an: Suras
al-Fatiha, al-Rahman, and al-Nas", dalam Ramzi Baalbaki (ed.),
*Margaret Weyerhaeuser Jewett Chair of Arabic Occasional Papers*, AUB,
2014, hlm. 1–24 (kuliah 21 Nov 2013). Yang dibutuhkan lab: analisis
al-Nas (QS 114) — petunjuk lama: hlm. 5 merangkum komunikasi pribadi
Omer Abid, 12 Sep 2013. Status: klaim cincin internal QS 114 **TETAP
TERBLOKIR** (§9A 137).

**URL persis (verbatim):**
`https://www.aub.edu/fas/jewett-chair/papers/Documents/concentric-symmetry-in-the-quran-suras%20al-fatiha,%20al-rahman%20and%20al-nas.pdf`

## Hasil per langkah

1. **Availability API** (`archive.org/wayback/available?url=...`,
   diketik di address bar) — HTTP 200, respons verbatim:
   `{"url": "https://www.aub.edu/fas/jewett-chair/papers/Documents/concentric-symmetry-in-the-quran-suras al-fatiha, al-rahman and al-nas.pdf", "archived_snapshots": {}}`
   — tidak ada objek `"closest"`.
2. **CDX API** (`web.archive.org/cdx/search/cdx?url=...&output=json&limit=100`,
   diketik di address bar) — HTTP 200, respons verbatim: `[]` (kosong).
   Pengulangan dengan nilai `url=` yang sepenuhnya percent-encoded juga `[]`.
3. **Timemap** — URL format-link persis (`web.archive.org/web/timemap/link/...`)
   diketik di address bar berulang kali, tetapi browser tidak berpindah halaman
   dan tidak menampilkan apa pun (bukan 403 dan bukan halaman error; respons
   `application/link-format` kemungkinan disajikan sebagai unduhan, sehingga
   tab tetap di halaman sebelumnya). Sebagai pengganti setara, timemap JSON
   untuk URL yang sama (`web.archive.org/web/timemap/json/...`) dibuka dan
   mengembalikan `[]` — tidak ada entri `rel="memento"`.
4. **Pola snapshot langsung (`id_`)** — semuanya menampilkan halaman Wayback
   "The Wayback Machine has not archived that URL." (kalender kosong, bukan
   403): 2020, 2014, 2015, 2016, 2018, 2024, dan wildcard `2`. Pola wildcard
   juga menyarankan pencarian di bawah
   `https://www.aub.edu/fas/jewett-chair/papers/Documents/`.
5. **Tidak berlaku** — tidak ada snapshot yang ditemukan, sehingga analisis
   QS 114 tidak dapat dibaca dari sumber primer. Segmen + pasangan + pusat
   cincin internal QS 114, serta ringkasan di hlm. 5 tentang komunikasi
   pribadi Omer Abid, 12 Sep 2013, TIDAK dapat diverifikasi dari makalah ini
   lewat Wayback; identitas makalah (judul, Farrin, Baalbaki (ed.), AUB 2014,
   hlm. 1–24) hanya terkonfirmasi dari halaman daftar AUB, bukan dari PDF-nya.
6. **Kontrol tautan live AUB** — halaman
   `https://www.aub.edu/fas/jewett-chair/Pages/occasional_papers.aspx`
   termuat (200) dan memang mencantumkan kuliah Dr. Raymond Farrin
   "Concentric Symmetry in the Qur'an: Sura al-Fatiha, al-Rahman, and al-Nas"
   tanggal 21 November 2013, dengan tautan "Download lecture" yang href-nya
   persis URL PDF di atas. Mengklik tautan itu menghasilkan 404 AUB:
   "404 — Page Not Found. Sorry, the page you are looking for does not
   exist.", URL akhir
   `https://www.aub.edu/Pages/PageNotFoundError.aspx?requestUrl=https://www.aub.edu/fas/jewett-chair/papers/Documents/concentric-symmetry-in-the-quran-suras%20al-fatiha,%20al-rahman%20and%20al-nas.pdf`
   — tautan live masih 404 seperti sebelumnya, bukan 200.

## Putusan

**TIDAK ADA SNAPSHOT** — Wayback Machine tidak mengarsipkan PDF ini.
Keenam langkah konsisten; **tidak ada 403 di rute mana pun**; semua rute
live menjawab normal dengan hasil kosong. Ini jawaban "tidak ada snapshot"
yang sah menurut aturan baca protokol — BUKAN "masih belum dapat
dipastikan" (indeterminate) seperti status Gelombang 6. Pertanyaan Wayback
untuk makalah ini **DITUTUP**.

## Bukti tersimpan (PDF halaman)

- f1 — halaman Wayback "not archived" pola wildcard:
  `workspace/.hatch-browser/outputs/browser-task:e45be32f-9b5b-5885-9893-55a1b73bb9ee/browser-page-20261202T213623.407686710Z-1.pdf`
  (54.806 byte)
- f2 — respons CDX `[]`:
  `workspace/.hatch-browser/outputs/browser-task:e45be32f-9b5b-5885-9893-55a1b73bb9ee/browser-page-20261202T213626.754768482Z-2.pdf`
  (8.261 byte)
- f3 — halaman 404 AUB:
  `workspace/.hatch-browser/outputs/browser-task:e45be32f-9b5b-5885-9893-55a1b73bb9ee/browser-page-20261202T213629.712863097Z-3.pdf`
  (60.925 byte)

## Status lanjutan

- QS 114 (cincin internal, Farrin/Baalbaki 2014) **tetap TERBLOKIR**
  (§9A 137). Tidak ada perubahan status; tidak ada edit prototipe;
  tidak ada email; tidak ada penambahan ILL dalam tugas ini.
- Rute yang tersisa: **ILL butir 13** (Jafet Library, AUB — sudah di daftar
  via §9A 140, belum dikirim; pengiriman butuh persetujuan tersendiri
  pengguna) atau menghubungi Farrin/AUB (hanya atas persetujuan pengguna).
- Catatan: pola wildcard menyarankan pencarian di bawah direktori
  `https://www.aub.edu/fas/jewett-chair/papers/Documents/` — belum dicoba;
  dapat dicoba bila rute ILL juga buntu, tetapi bukan bukti adanya PDF ini.
