# Laporan Tim E — Muhlis dkk. 2024, saj' QS 85 (Al-Buruj)

**Tanggal riset:** 2026-12-10
**Status:** TEKS PENUH BERHASIL DIBACA (bukan "tidak terbaca")
**Keputusan:** **TIDAK DAPAT DIBANDINGKAN** — bukan kandidat P-01, bukan pembanding struktur, tidak berbeda (tidak bertentangan).
**Perubahan model/standar/prototipe:** TIDAK ADA (riset saja, sesuai tugas).
**Berkas sumber:** `muhlis2024-buruj-saju.pdf` (1.282.121 byte, 11 hlm) + `muhlis2024-buruj-saju.txt` (ekstraksi `pdftotext -layout`, 531 baris, 28.900 karakter), di direktori ini.

---

## 1. Sitasi lengkap (terverifikasi dari situs penerbit)

> Muhlis, Muh. Akbar Fitrah [di halaman judul PDF: Muh. Akbar Fitrah; bersama Saifahuddin dan Haerul — lihat §2, diskrepansi penulis]. (2024). Analisis Saj'u pada Al-Quran Surah Al-Buruj (Kajian Ilmu Badi'). *Al-Muallaqat: Journal of Arabic Studies* (STAIN Majene), *4*(1), 44–54. DOI: 10.46870/jurnalbsa.v4i1.1057 (ditampilkan di situs penerbit, **tetapi tidak resolve — 404**, lihat §3). E-ISSN: 2828-562X. Terbit: 2024-12-31. Kata kunci: Saja', Ilmu Badi', Surah Al-Buruj.

**Klarifikasi identitas (penting — ini yang membuat artikel ini sulit ditemukan):**

- "Muhlis 2024" dalam laporan basis data = **Muh. Akbar Fitrah Muhlis** (nama lengkap penulis pertama sebagaimana tercantum di halaman abstrak OJS; di PDF hanya "Muh. Akbar Fitrah").
- "Jurnal BSA" = **bukan nama jurnal**. Itu slug DOI lama (`jurnalbsa`): DOI edisi ini adalah `10.46870/jurnalbsa.v4i1`, sementara konteks OJS yang hidup adalah `almuallaqat` dan nama jurnal resminya **Al-Muallaqat: Journal of Arabic Studies** (STAIN Majene). Prefiks DOI 10.46870 adalah milik STAIN Majene.
- Sitasi yang beredar di literatur sekunder **semuanya korup** dan menjelaskan kegagalan pencarian sebelumnya:
  - Nasution dkk. (2025, *Populer* 4(1)): "Muh, A. F. (2024). Analisis saj'u pada al-Qur'an surah al-Buruj. Al-Muqallaqat: Journal of Arabic Studies, 1(2), 1–23." — nama jurnal, volume, dan halaman semuanya salah.
  - Junianti & Wafiyah (2026, *Ulumul Qur'an* 6(2)): "Fitrah, Muh Akbar. … Al-Muallaqat: Journal of Arabic Studies 4, no. 1 (2024): 48-49." — volume benar, halaman salah (48–49 hanya bagian "Jenis-jenis Saj'u", bukan rentang artikel; rentang benar 44–54).
  - Sitasi benar (dari IAIN Palopo, *Ibrah*): "Fitrah, M. A. (2024). … JOURNAL OF ARABIC STUDIES, 4(1), 44–54. https://doi.org/10.46870/jurnalbsa.v4i1.1057".

---

## 2. Semua tautan/jalur yang dicoba + status

| # | Jalur | Hasil |
|---|-------|-------|
| 1 | `https://doi.org/10.46870/jurnalbsa.v4i1.1057` (curl `-I -L`) | **404 Not Found** (Cloudflare, 2026-12-10). DOI mati. |
| 2 | Crossref API `api.crossref.org/works/10.46870/jurnalbsa.v4i1.1057` | **"Resource not found."** DOI tidak terdeposit di Crossref (atau tidak pernah didaftarkan). |
| 3 | Situs jurnal OJS `jurnal.stainmajene.ac.id/index.php/almuallaqat/issue/view/86` (Vol. 4 No. 1 (2024)) | **BERHASIL — kunci penemuan.** Daftar isi memuat artikel ini (hlm. 44–54, penulis "Muh. Akbar fitrah Muhlis", ID artikel 1057). DOI edisi: `10.46870/jurnalbsa.v4i1`. |
| 4 | Halaman abstrak `…/almuallaqat/article/view/1057` | **BERHASIL.** Judul, 1 penulis ("Muh. Akbar fitrah Muhlis", STAIN Majene), DOI, abstrak ID/EN, "Published 2024-12-31", "How to Cite: Muhlis, M. A. fitrah. (2024). … 4 (1), 44–54." |
| 5 | PDF `…/almuallaqat/article/download/1057/643` | **BERHASIL — teks penuh diunduh** (1.282.121 byte, PDF 1.5, 11 hlm; metadata: Author "Qamus Mustamin", Creator/Producer "Microsoft® Word 2010", CreationDate 2024-12-31). |
| 6 | Pencarian judul lengkap `"Analisis Saj'u pada Al-Quran Surah Al-Buruj"` (web) | Menemukan artikel-artikel yang **mengutip** karya ini (Populer 2025; IAIN Palopo; Junianti & Wafiyah 2026), bukan teks penuhnya. Berguna untuk koreksi sitasi (§1). |
| 7 | Pencarian `"Muhlis Saiu" Buruj` / `"Muh, A. F." 2024` | Tidak menemukan teks penuh; "Muhlis Saiu" adalah orang lain (UMGO, 'A Jamiy) — **bukan** penulis artikel ini. |
| 8 | Pencarian Garuda (`garuda.kemdiktisaintek.go.id "Analisis Saj'u" Buruj`) | **Tidak ditemukan** dokumen Garuda untuk artikel ini (hanya artikel pengutip). Tidak ada kueri langsung ke API Garuda yang dilakukan. |
| 9 | Pencarian situs OJS Al-Muallaqat (`…/almuallaqat/search/search?query=Buruj`) | "No Results" — pencarian internal OJS tidak mengindeks artikel ini (temuan lewat daftar isi edisi, bukan lewat search). |
| 10 | `…/jurnalbsa/article/view/1057` dan `…/jurnalbsa` (slug DOI sebagai konteks OJS) | Konteks `jurnalbsa` **tidak ada** (404 untuk beranda; URL artikel dialihkan ke halaman login). Mengonfirmasi `jurnalbsa` hanya slug DOI lama, bukan situs hidup. |
| 11 | Google Scholar (pencarian web umum atas judul + nama penulis) | Tidak ada hasil Scholar yang terpisah dari hasil pencarian web di atas; tidak ada salinan teks penuh lain yang muncul. |
| 12 | ResearchGate / Academia.edu | **Tidak dikueri terpisah** — teks penuh sudah diperoleh dari situs penerbit (jalur 5), sehingga salinan pihak ketiga tidak diperlukan. |
| 13 | DOAJ | **Tidak dikueri terpisah** — alasan sama seperti (12). |
| 14 | Semantic Scholar / OpenAlex | **SENGAJA TIDAK DIKERJAKAN** — sesuai instruksi tugas (tugas terpisah). |
| 15 | CORE | Tidak diakses langsung; laporan basis data 2026-12-10 menyatakan artikel ini hanya terindeks di CORE. Penemuan lewat situs penerbit membuat CORE tidak diperlukan. |

**Catatan provenansi:** salinan yang dibaca adalah **PDF resmi dari situs penerbit (OJS STAIN Majene)**, bukan salinan pihak ketiga — tidak ada caveat provenansi pihak ketiga.

---

## 3. Jumlah yang dibaca

- **11 halaman PDF** (hlm. jurnal 44–54), dibaca **seluruhnya** dari ekstraksi teks (531 baris, 28.900 karakter) — pendahuluan, definisi saj', empat jenis saj', analisis ayat per ayat, kesimpulan, daftar pustaka.
- Pemeriksaan kata kunci atas teks penuh (exit-code-safe, `grep -ci … || true`):
  - `pusat`: 0 · `cincin`: 0 · `ring`: 0 · `cermin`: 0 · `struktur`: 0 · `tengah`: 0 · `simetris`: 0 · `chiastic`: 0 · `Cuypers`: 0 · `Farrin`: 0.
  - Artinya: artikel ini **tidak mengandung satu pun** klaim pusat, cincin, cermin, struktur, atau pembagian surah.

---

## 4. Isi artikel — skema verbatim (yang ada)

Artikel ini **bukan** kajian struktur surah. Ini katalog saj' (rima akhir ayat) menurut ilmu badi'. Tidak ada pembagian ayat ke dalam bagian/segmen surah, tidak ada klaim pusat, tidak ada klaim cincin/cermin.

### 4.1 Definisi dan jenis (hlm. 46–49)

> "Saja' adalah kesamaan huruf akhir pada dua fashilah atau susunan kalimat. Fashilah dapat berupa bait, ayat, kalimat, atau penggalan kalimat."

Empat jenis menurut artikel (abstrak + hlm. 48–49): saja' mutharraf, saja' mutawazin, saja' mutawazi, saja' murashsha (di badan artikel sekali ditulis "murashshaf"/"Murashshaf" — inkonsistensi ejaan di dalam artikel sendiri).

### 4.2 Temuan atas QS 85 (hlm. 50–52) — seluruh data

| Jenis saj' | Pasangan ayat (verbatim dari artikel) | Keterangan artikel |
|---|---|---|
| Mutharraf (3 data) | (4, 5); (12, 13); (15, 16) | Huruf akhir sama, wazan berbeda |
| Mutawazin (1 data) | **(10, 11)** | Wazan sama (faʿīl), huruf akhir berbeda |
| Mutawazi (3 data — artikel menulis "4 data" di §C tetapi hanya merinci 3; kesimpulan hlm. 53 juga menulis 3) | (2, 3); (6, 7); (8, 9) | Wazan dan huruf akhir sama |
| Murashsha(f) (0 data) | — | "Dalam surah Al-Buruj tidak ditemukan data yang termasuk dalam saja' murashshaf." (hlm. 52) |

Kutipan kunci tentang ayat 10–11 (hlm. 51, ejaan dipertahankan):

> "Dalam surah Al-Buruj ditemukan 1 data yang termasuk dalam saja' Mutawazin, yaitu: a). ayat 10 dan 11 … Pada kedua ayat di atas di temukan kesamaan pada wazan yaitu sama-sama menggunakan wazan [faʿīl] namun berbeda pada huruf terahirnya…"

(Catatan ekstraksi: huruf akhir spesifik ayat 10 dan 11 tidak terbaca bersih dari PDF — ekstraksi menampilkan "huruf ق" untuk ayat 10 dan satu huruf yang hilang/rusak untuk ayat 11; **tidak** dikarang di sini. Yang pasti dari teks: kedua ayat dinilai berwazan sama dan berhuruf akhir berbeda.)

Kutipan kesimpulan (hlm. 53):

> "Pada Al-Quran surah Al Buruj terdapat 22 ayat dan ditemukan 3 jenis saja' yang cocok, yaitu saja' mutharraf ditemukan 3 data yaitu ayat 4 dan 5, ayat 12 dan 13, serta ayat 15 dan 16. Lalu pada saja' mutawazin terdapat 1 data yaitu ayat 10 dan 11. Lalu pada saja' mutawazi ditemukan 3 data yaitu pada ayat 2 dan 3, ayat 6 dan 7, ayat 8 dan 9. Dan yang terkahir yaitu saja' Murashshaf namun tidak ditemukan data yang termasuk saja' ini dalam surah Al-Buruj."

### 4.3 Catatan mutu internal (temuan sampingan, bukan penilaian validasi)

- §C menulis mutawazi "4 data" tetapi hanya merinci 3 pasangan; kesimpulan menulis 3 — angka "4" adalah salah ketik di dalam artikel.
- Dua sub-bagian jenis sama-sama bernomor "3." (Mutawazi dan Murashsha).
- Beberapa nomor ayat dalam kutipan Arab pada PDF tampil dengan glyph angka Arab-Indik yang rusak/terbalik pada ekstraksi (mis. penanda ayat untuk pasangan 12–13); identifikasi pasangan di atas bersandar pada **label prosa** artikel ("Ayat 12 dan 13", dst.), yang konsisten di seluruh artikel.
- Diskrepansi penulis: halaman abstrak OJS hanya mencantumkan satu penulis (Muh. Akbar Fitrah Muhlis); halaman judul PDF mencantumkan tiga penulis (Muh. Akbar Fitrah, Saifahuddin, Haerul — semuanya STAIN Majene). Sitasi "How to Cite" OJS hanya mengutip Muhlis.
- Daftar pustaka artikel hanya 5 rujukan (2 skripsi/tesis, 1 artikel jurnal, 1 buku balaghah, 1 artikel Al-Muallaqat 2022); tidak ada rujukan ke Cuypers, Farrin, atau kajian struktur Qur'an mana pun.

---

## 5. Tabel perbandingan vs prototipe buruj QS 85

Prototipe (per §9A 251): model utama = skema **Cuypers 2001** (AnIsl 35): 1–9 / **10–11** / 12–22, pusat 10–11, mapStatus **validated** (atribusi); saksi kedua **Robinson 2003** (pusat 10–11); varian HO cermin DRAF (tanpa pusat / dua pusat 12 dan 13).

| Aspek | Prototipe buruj | Muhlis dkk. 2024 | Penilaian |
|---|---|---|---|
| Pembagian surah ke dalam segmen/bagian | 1–9 / 10–11 / 12–22 (Cuypers 2001) | **Tidak ada** — artikel tidak membagi surah | Tidak dapat dibandingkan |
| Klaim pusat | 10–11 (Cuypers 2001 + Robinson 2003) | **Tidak ada** — kata "pusat"/"tengah" 0× | Tidak dapat dibandingkan |
| Klaim cincin/cermin | Cincin Cuypers (utama); cermin HO (DRAF) | **Tidak ada** — kata "cincin"/"cermin"/"ring" 0× | Tidak dapat dibandingkan |
| Pasangan ayat 10–11 | Satu segmen pusat (10–11) | Satu data saj' mutawazin (10, 11): wazan sama, huruf akhir berbeda | **Resonansi fonetis lemah saja** — keduanya memperlakukan 10–11 sebagai satu unit, tetapi atas dasar yang berbeda (struktur vs. rima) dan artikel tidak mengklaim apa pun tentang posisi/pusat. Bukan dukungan, bukan bantahan. |
| Pasangan (4,5), (12,13), (15,16) | (4,5) di dalam 1–9; (12,13) dan (15,16) di dalam 12–22 | Pasangan saj' mutharraf (huruf akhir sama, wazan beda) | Kompatibel dan netral — pasangan berdekatan tidak memotong batas segmen Cuypers |
| Pasangan (2,3), (6,7), (8,9) | (2,3) di dalam 1–9; (6,7), (8,9) di dalam 1–9 | Pasangan saj' mutawazi | Kompatibel dan netral — sama seperti di atas |
| Rujukan ke Cuypers / Farrin / kajian struktur | — | Tidak ada (0×) | Artikel tidak berada dalam percakapan struktur surah |

---

## 6. Penilaian ambang P-01

| Kriteria | Hasil |
|---|---|
| Dibaca penuh? | **YA** — 11 hlm PDF (hlm. 44–54), 531 baris / 28.900 karakter ekstraksi, dibaca seluruhnya. |
| Peer-review? | **Belum terverifikasi.** Jurnal menampilkan menu "PEER REVIEW PROCESS" di situs OJS-nya dan direktori Voice of Arabic menyebutnya peer-reviewed; proses review artikel ini sendiri tidak dapat diverifikasi dari teks. (Tidak menentukan — lihat baris berikut.) |
| Skema (pembagian/pusat/cincin/cermin) cocok dengan prototipe? | **TIDAK ADA SKEMA** — artikel tidak mengajukan skema apa pun. |
| **Keputusan** | **TIDAK DAPAT DIBANDINGKAN** — bukan kandidat P-01, bukan pembanding struktur, dan bukan "berbeda" (tidak ada klaim yang bertentangan dengan model mana pun). Artikel ini kajian saj'/badi' murni: katalog pasangan rima ayat berdekatan. |

**Konsekuensi untuk lab:** Muhlis dkk. 2024 **tidak menambah saksi maupun pembanding apa pun** untuk pusat 10–11 (Cuypers 2001 + Robinson 2003) dan tidak mengubah status model utama buruj (sudah TERVALIDASI atribusi per §9A 251) maupun varian HO (tetap DRAF). Satu-satunya hal yang patut dicatat — bila lab kelak mencatat resonansi non-struktural — adalah bahwa ayat 10–11 diperlakukan sebagai satu unit saj' (mutawazin) dalam artikel ini; itu **bukan** bukti pusat dan **tidak boleh** dikutip sebagai saksi/pembanding struktur.

**Tindak lanjut yang disarankan:** tidak ada. Tidak perlu ILL (teks penuh sudah diperoleh dari penerbit), tidak perlu pencatatan sebagai pembanding. Bila koordinator ingin menutup jejak sitasi: koreksi sitasi yang beredar adalah "Al-Muallaqat 4(1), 44–54" (bukan "Al-Muqallaqat 1(2), 1–23" dan bukan "48–49"), dan DOI 10.46870/jurnalbsa.v4i1.1057 **tidak resolve** (Crossref: tidak ditemukan) — sitasi sebaiknya memakai URL OJS, bukan DOI, sampai penerbit memperbaiki deposit DOI-nya.

---

## 7. Berkas di direktori kerja

- `muhlis2024-buruj-saju.pdf` — PDF resmi dari OJS STAIN Majene (unduhan langsung, 2026-12-10).
- `muhlis2024-buruj-saju.txt` — ekstraksi teks `pdftotext -layout` dari PDF tersebut.
- `bacaan-lanjutan-tim-e-2026-12-10.md` — laporan ini.
- Tidak ada berkas lain yang diubah; berkas tim lain di direktori ini tidak disentuh.
