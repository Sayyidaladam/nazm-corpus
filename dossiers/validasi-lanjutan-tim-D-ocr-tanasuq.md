# Validasi Lanjutan — Tim D: OCR Islahi + Pin Tanasuq (Butir 8 & 9)

**Tanggal:** 2026-12-01 (PST) · **Tim:** D · **Workspace:** `~/workspace/goals/qur-an-corpus-lab`
**Status berkas ini:** catatan kerja. Tidak ada status validasi yang diubah di prototipe maupun `standar-korpus.md` dari pekerjaan ini, kecuali koreksi referensi halaman dossier Tanasuq (§6/§10) yang sudah diverifikasi dengan pembacaan langsung (lihat Butir 9). Draf §9A pada §5 di bawah ini adalah **DRAF SAJA** — nomor butir melanjutkan §9A terakhir yang tercatat saat draf ini ditulis (butir 74; brief awal menyebut "dari 65", tetapi tim paralel A/B sudah memakai 65–74 selama ronde ini berjalan, jadi draf Tim D memakai 75–77).

---

## Butir 8 — Islahi, OCR (tesseract)

### 8.0 Lingkungan OCR — perintah dan hasil

Perintah awal (2026-12-01):

```
which tesseract
tesseract --list-langs
```

Hasil awal: **`tesseract: command not found`** — tesseract BELUM terpasang di VM ini.

Upaya instalasi (2026-12-01, sudo tanpa kata sandi tersedia — `sudo -n true` → OK):

```
sudo apt-get update -qq
sudo apt-get install -y -qq tesseract-ocr tesseract-ocr-urd tesseract-ocr-ara
```

**Hasil instalasi: `apt-get update` menggantung >10 menit** (proses `apt-get update` + method http/https tetap berjalan tanpa keluaran; `/var/lib/apt/lists/partial/` terisi lambat — cermin lambat, bukan kunci terkunci). Proses dihentikan (`SIGTERM`) dan instalasi dialihkan ke paket `.deb` yang sudah ada di cache apt:

```
sudo dpkg -i /var/cache/apt/archives/libgif7_5.2.2-1ubuntu1.2_amd64.deb
sudo dpkg -i /var/cache/apt/archives/liblept5_1.82.0-3build4_amd64.deb \
  /var/cache/apt/archives/libtesseract5_5.3.4-1build5_amd64.deb \
  /var/cache/apt/archives/tesseract-ocr-osd_1%3a4.1.0-2_all.deb \
  /var/cache/apt/archives/tesseract-ocr-eng_1%3a4.1.0-2_all.deb \
  /var/cache/apt/archives/tesseract-ocr_5.3.4-1build5_amd64.deb
```

(Catatan: percobaan pertama gagal karena `libgif.so.7` belum terpasang — `libgif7` dari cache dipasang dulu, lalu instalasi ulang lolos.)

Paket bahasa `urd`/`ara` TIDAK ada di cache apt; unduhan `.deb` langsung dari `archive.ubuntu.com/ubuntu/pool/universe/t/tesseract-ocr/` mengembalikan **404** (jalur salah). Sebagai gantinya, data bahasa diambil dari repositori tessdata_fast (GitHub):

```
curl -sL -o urd.traineddata https://github.com/tesseract-ocr/tessdata_fast/raw/main/urd.traineddata
curl -sL -o ara.traineddata https://github.com/tesseract-ocr/tessdata_fast/raw/main/ara.traineddata
sudo cp urd.traineddata ara.traineddata /usr/share/tesseract-ocr/5/tessdata/
```

**Hasil akhir lingkungan:**

```
$ tesseract --version
tesseract 5.3.4
 leptonica-1.82.0
$ tesseract --list-langs
ara, eng, osd, urd
```

Catatan: instalasi ini tidak persisten dijamin lintas penggantian VM (paket dipasang via `dpkg` dari cache + `tessdata_fast` manual) — bila VM di-reset, ulangi langkah di atas.

Alat lain yang tersedia (terverifikasi): `pdftotext`, `pdfinfo`, `pdftoppm` (poppler-utils), `python3`, `pip3`.

### 8.1 Pemeriksaan lapisan teks PDF (sebelum OCR — menentukan halaman apa yang perlu di-OCR)

Berkas: `hidden_files/islahi-pdfs/` — 9 volume (Vol. 1: 1.610.616 byte; Vol. 2: 130.238.641 byte, 524 hlm. PDF; Vol. 3: 99.964.946 byte, 511 hlm. PDF; Vol. 6: 10.474.182 byte, 536 hlm. PDF).

Perintah yang dipakai (contoh):

```
pdfinfo islahi-pdfs/_vol_2_sura_03_through_05.pdf
pdftotext -f <p> -l <p> -layout <pdf> - | wc -c
pdftotext -layout <pdf> /tmp/timD/vol<N>.txt
grep -in "rendered into english\|translated by\|Shehzad Saleem" /tmp/timD/vol<N>.txt
pdftoppm -png -r 100 -f <p> -l <p> <pdf> /tmp/timD/img/...
```

Hasil per volume:

| Vol. | Lapisan teks | Halaman judul volume |
|---|---|---|
| 2 (QS 3–5) | PDF hlm. 1–205 TANPA teks (0–1 karakter/halaman); teks pertama di PDF hlm. 206 (2.507 karakter). PDF hlm. 524 (terakhir) = isi QS 5, hlm. cetak 140 — tidak ada halaman judul di akhir. | **TIDAK ADA dalam berkas.** PDF hlm. 1 = halaman judul SURAH QS 3 ("Tadabbur i Qur'ān / Sūrah Āl-i'Imrān (3)", dilihat langsung dari render PNG 100 dpi); hlm. 2 = kosong; hlm. 3 = isi QS 3 "Theme and Relationship with the Previous Sūrah" (hlm. cetak 9); hlm. 4 = isi lanjutan (running head "10 | Sūrah Āl-i'Imrān (3)"). Pindai (scan) file ini dimulai langsung dari judul surah QS 3 — front matter / halaman judul volume tidak ikut terpindai. |
| 3 (QS 6–9) | Sebagian besar berteks; beberapa halaman citra tanpa teks (mis. PDF hlm. 500, 505, 510, 511 = 1 karakter — render hlm. 500 menunjukkan halaman isi biasa, hlm. cetak 99 Tawbah, bukan halaman judul). PDF hlm. 1 = prakata Kelompok II ("Sūrah al-An'ām / A Brief Look at Chapter 2") dengan running head hlm. cetak **2** — artinya hlm. cetak 1 tidak ada dalam berkas. | **TIDAK ADA dalam berkas.** Tidak ada halaman judul volume di awal (berkas langsung dibuka isi) maupun di akhir. Frasa "Rendered into English" / nama penerjemah TIDAK ditemukan di seluruh lapisan teks (`grep -i` atas `vol3.txt`). |
| 6 (QS 30–39) | Berteks sejak PDF hlm. 1. PDF hlm. 1 = isi QS 30 ("Central Theme and Relation with Previous Sūrah", counterpart al-'Ankabūt); hlm. 2 = isi lanjutan (running head "2"); hlm. 3 = teks Arab QS 30:1–9 (hlm. cetak 3). Hlm. terakhir (536) = isi QS 39, hlm. cetak 61. | **TIDAK ADA dalam berkas.** Tidak ada halaman judul volume di awal maupun akhir. Frasa "Rendered into English" / nama penerjemah TIDAK ditemukan di seluruh lapisan teks (`grep -i` atas `vol6.txt`). |

Pencarian nama penerjemah di lapisan teks (semua volume):

```
grep -in -m5 "rendered into english\|translated by\|translator\|Shehzad Saleem\|Saleem" /tmp/timD/vol<N>.txt
```

- Vol. 2: hanya "(Translator)" sebagai penanda catatan kaki (3 kemunculan, tanpa nama) + "compilers and translators" (Torah) — **tidak ada nama penerjemah**.
- Vol. 3: hanya "translators of the Torah" — **tidak ada nama penerjemah**.
- Vol. 6: hanya "(Translator)" sebagai penanda catatan kaki — **tidak ada nama penerjemah**.

Koreksi atas rumusan dossier lama: `ekstraksi-islahi-pair-list.md` §2.2/§11 menulis "halaman judul berupa citra" untuk Vol. 2/3/6. Pemeriksaan ini menunjukkan rumusan yang lebih tepat: **halaman judul volume tidak ada sama sekali dalam ketiga berkas ini** (bukan sekadar berupa citra tanpa teks) — Vol. 2 dimulai dari judul surah QS 3, Vol. 3 dimulai dari isi (hlm. cetak 2), Vol. 6 dimulai dari isi QS 30. Koreksi rumusan ini dicatat ke dossier §11 (lihat §8.4).

### 8.2 Butir 8(b) — Penerjemah Vol. 2, 3, 6

**Hasil: GAGAL terverifikasi dari berkas-berkas ini — tetap DRAF.**

Alasan: halaman judul volume yang menjadi tempat nama penerjemah tercantum ("Rendered into English by …") tidak ada dalam ketiga berkas PDF di atas, sehingga tidak ada yang dapat di-OCR untuk butir ini — bukan karena OCR gagal membaca, melainkan karena objeknya tidak ada dalam sumber. Dugaan "Saleem" (blog Australian Islamic Library) tetap DRAF; blog bukan bukti primer dan tidak dipakai untuk menaikkan status.

Hasil OCR atas halaman judul surah Vol. 2 (tesseract 5.3.4, `-l eng`, render 300 dpi via `pdftoppm -png -r 300`):

```
$ tesseract /tmp/timD/img/v2p1-300-001.png stdout -l eng
Tadabbur i Qur'ān

Sūrah Al-i'Imrān (3)

© "All rights of this book are reserved for the publisher and the author. This copy is for
reading purpose only. This copy cannot be uploaded on any website except those of
the publisher and the author."
```

(psm default memberi "Al-i'Imran"; `--psm 6` memberi "Al-i'Imrdan" — varian kecil, tidak memengaruhi kesimpulan.) **Tidak ada baris penerjemah, tidak ada judul volume** — OCR mengonfirmasi hasil inspeksi visual: halaman ini hanya judul surah QS 3 + footer hak cipta.

Uji silang OCR atas isi Inggris (Vol. 2 hlm. 3, 300 dpi) — kualitas baik, cocok dengan kutipan dossier §5:

```
$ tesseract /tmp/timD/img/v2p3-300-003.png stdout -l eng | head -12
Sūrah Al-i'Imrān
Theme and Relationship with the Previous Sūrah
This sūrah has a very deep relationship with the previous one with
regard to the following aspects:
1. Both sūrahs have the same theme: affirmation of the prophethood of
Muhammad (sws) before people in general and the People of the Book in
particular.
...
5. Both form a pair. What is stated concisely in one is detailed out
comprehensively in the other. ...
```

(Kesalahan kecil khas OCR: "Sirah" untuk "Sūrah", "siirah", "Strah"/"sarah" — tidak memengaruhi isi.)

OCR atas hlm. awal Vol. 6 (200 dpi) — bersih, mengonfirmasi halaman isi:

```
$ tesseract /tmp/timD/img/v6p1-200-001.png stdout -l eng --psm 6 | head -8
Sūrah al-Rūm
Central Theme and Relation with Previous Sūrah
This sūrah is the counterpart of the previous sūrah: al-'Ankabūt. Both have
the same Qur'ānic name: Alif Lām Mīm. ...
```

OCR atas hlm. awal Vol. 3 (200 dpi) — **gagal segmentasi** (keluaran sampah: "3>", ">>", "Oo:" dst., baik psm default maupun `--psm 6`); penyebab yang tampak: bingkai ganda + ornamen + teks vertikal di tepi halaman mengacaukan segmentasi tesseract. Isi halaman ini tetap terkonfirmasi lewat dua jalur independen: lapisan teks `pdftotext` (bersih) + inspeksi visual render PNG ("Sūrah al-An'ām / A Brief Look at Chapter 2" — halaman isi, bukan halaman judul). Kegagalan OCR ini tidak mengubah kesimpulan butir 8(b).

Pencarian nama penerjemah di SELURUH keluaran OCR empat halaman (`grep -i "saleem\|rendered\|translator"`): **0 cocok**.

**Rute lanjutan (bukan putusan):** verifikasi memerlukan salinan lain yang memuat front matter — mis. situs Al-Mawrid / *Monthly Renaissance*, atau pindaian lain dari volume yang sama. Itu pekerjaan putaran berikut; tidak dikerjakan di sini (di luar berkas lokal + di luar cakupan OCR lokal).

### 8.3 Butir 8(a) — Korespondensi istilah Urdu

**Hasil: GAGAL / TERBLOKIR — tetap DRAF.**

Alasan: tidak ada naskah Urdu *Tadabbur-i Qur'an* di workspace (pencarian `find ~/workspace -iname "*urdu*"` dan `ls hidden_files/ | grep -i urdu/tadabbur` — nihil; rujukan Urdu hanya ada sebagai daftar sekunder Mir di `tokoh-farahi-islahi.md` §B4). Kesembilan PDF lokal adalah terjemahan Inggris; tidak ada teks Urdu yang dapat di-OCR di sini. Istilah kunci Inggris yang pemakaiannya tercatat di dossier (untuk perbandingan kelak): "pair" / "counterpart" / "forms a pair" (41 pasangan eksplisit), "supplement" / "addendum" / "appendix" (7 suplemen), "central theme" / "Theme", "Chapter" (= kelompok), "mathānī" ("occurs in pairs", prakata Kel. VII, Vol. 8 hlm. 399).

**Rute lanjutan yang sudah dipetakan (bukan putusan):** naskah Urdu 9 jilid tersedia gratis-legal di:
- Rahnuma eBooks — kategori `Tadabbur-e-Quran` (9 buku): https://ebooks.rahnuma.org/category/religion/Quran/Tafseer/Tadabbur-e-Quran — J1 148,4 MB; J2 141,4 MB; J3 148,9 MB; J4 151,6 MB; J5 150,2 MB; J6 88,7 MB; J7 126,3 MB; J8 113,9 MB; J9 105,3 MB. Contoh halaman buku J1: https://ebooks.rahnuma.org/book/1497217859-religion-quran-tafseer-tadabbur-e-quran-tadabbur-e-quran-j-1-urdu.html — pola unduhan: https://ebooks.rahnuma.org/download/1497217859
- Rekhta — mis. Vol. 3: https://www.rekhta.org/ebooks/detail/tadabbur-e-quran-volume-003-ameen-ahsan-islahi-ebooks ; Vol. 8: https://www.rekhta.org/ebooks/detail/tadabbur-e-quran-volume-008-ameen-ahsan-islahi-ebooks (halaman detail; akses baca via viewer Rekhta)

Catatan kehati-hatian: tiap jilid Urdu ~90–150 MB (pindaian nastaliq); OCR Urdu (tesseract `urd`) atas nastaliq kualitasnya dikenal buruk dan butuh uji coba pada beberapa halaman pembuka dulu sebelum mengunduh satu jilid penuh. Mengunduh + OCR satu jilid penuh adalah pekerjaan putaran berikut tersendiri — tidak dikerjakan di ronde ini. Rujukan vol:halaman Urdu per pasangan ada pada §B4 `tokoh-farahi-islahi.md` (daftar Mir) untuk pemetaan halaman.

### 8.4 Perubahan dossier Islahi yang diterapkan

`hidden_files/ekstraksi-islahi-pair-list.md` §11 (tabel "Yang masih perlu dibaca / tetap terblokir"), baris "Penerjemah Vol. 2, 3, 6" — **DITERAPKAN 2026-12-01** (1 edit; diverifikasi dengan `grep`): rumusan lama "Halaman judul berupa citra tanpa lapisan teks" diganti rumusan tepat hasil pemeriksaan ini — halaman judul volume TIDAK ADA dalam ketiga berkas; Vol. 2 dimulai dari judul surah QS 3, Vol. 3 dari isi (hlm. cetak 2), Vol. 6 dari isi QS 30; pencarian nama penerjemah di lapisan teks nihil; OCR tesseract 5.3.4 `-l eng` mengonfirmasi.

Tidak ada status yang dinaikkan. Label prototipe tidak disentuh.

---

## Butir 9 — Tanasuq, pin jangkar 34→35 / 35→36 via usul.ai

### 9.0 Metode

Tugas ronde sebelumnya (dossier §6, catatan entri 31→32): "interval 34→35 kini mustahil setelah 33→34 dipin ★122 — verifikasi via usul.ai putaran berikut, jangan ditebak". Verifikasi dilakukan dengan membaca langsung halaman usul.ai (teks halaman, bukan tebakan nomor):

- Pola URL: `https://usul.ai/t/tanasuq-al-durar-fi-tanasub-al-suwar/<N>` (N = nomor halaman cetak, ed. Dar al-Fadilah 2002).
- Halaman yang dibaca langsung: /122, /123, /124, /125, /126 (diambil 2026-12-01; masing-masing "crawled less than a minute ago").

### 9.1 Hasil — KEDUA pin terverifikasi + 3 koreksi efek-rantai

| Tautan | Pin lama | Pin baru | Bukti (dibaca langsung) |
|---|---|---|---|
| 33→34 (Saba') | ★122 (sudah) | ★122 (dikonfirmasi ulang) | usul.ai /122 memuat akhir entri Ahzab (32→33) DAN awal entri Saba' ("سورة سبأ:" + "أقول: ظهر لى وجه اتصالها بما قبلها … الأحزاب: ٧٣ … وَهُوَ الرَّحِيمُ الْغَفُورُ"). |
| **34→35 (Fatir)** | ~119–120 (mustahil) | **★123** | usul.ai /123 dibuka "سورة فاطر:" — isi cocok dengan dossier: tawaakhi hamd + "قال بعضهم" (Saba' 34:54 + An'am 6:45 + akhir Maidah 5:119). URL: https://usul.ai/t/tanasuq-al-durar-fi-tanasub-al-suwar/123 |
| **35→36 (Ya-Sin)** | ~121–122 (mustahil) | **★124** | usul.ai /124 dibuka "سورة يس:" — isi cocok: Fatir 35:37/42 nadhir → qasam risalah; 35:13 → 36:38–39; 35:12 → 36:41–43. URL: https://usul.ai/t/tanasuq-al-durar-fi-tanasub-al-suwar/124 |
| 36→37 (Saffat) | ~122 (mustahil setelah ★124) | **★125** | usul.ai /125 memuat entri "سورة الصافات:" ("هذه السورة بعد يس كالأعراف بعد الأنعام…") DAN "سورة ص:" dalam satu halaman. URL: https://usul.ai/t/tanasuq-al-durar-fi-tanasub-al-suwar/125 |
| 37→38 (Sad) | ~123 (mustahil) | **★125** | Halaman yang sama (/125): entri Sad ("هذه السورة بعد الصافات كطس بعد الشعراء… داود، وسليمان، وأيوب"). |
| 38→39 (Zumar) | ~123–124 (mustahil) | **★126** | usul.ai /126 dibuka "سورة الزمر:" — isi cocok: Sad 38:87 → Zumar 39:1; khalq Adam → khalq istrinya. URL: https://usul.ai/t/tanasuq-al-durar-fi-tanasub-al-suwar/126 |

Rantai pin kini bersambung tanpa celah: 31→32 ★121, 32→33 ★122, 33→34 ★122, 34→35 ★123, 35→36 ★124, 36→37 ★125, 37→38 ★125, 38→39 ★126.

Catatan: klaim model Gemini yang belum terverifikasi tentang "pergeseran penomoran +2" (dossier §12) TIDAK dipakai dan TIDAK memengaruhi pin ini — semua pin di atas adalah pembacaan langsung halaman usul.ai, dan konsisten dengan jangkar ★ yang sudah terverifikasi sebelumnya (★122 untuk 32→33/33→34).

### 9.2 Perubahan dossier Tanasuq yang diterapkan

`hidden_files/ekstraksi-tanasuq-isi-tautan.md` — 7 edit, semua terverifikasi ulang dengan `grep`:

1. §6 entri 31→32 — catatan interval diperbarui (pin baru + rantai ★121–★126 + URL catatan ini).
2. §6 entri 34→35 — `~119–120` → `★123` (+ bukti isi).
3. §6 entri 35→36 — `~121–122` → `★124` (+ bukti isi).
4. §6 entri 36→37 — `~122` → `★125`.
5. §6 entri 37→38 — `~123` → `★125`.
6. §6 entri 38→39 — `~123–124` → `★126` (+ bukti isi).
7. §10 butir 5 — ditulis ulang: rentang Sajdah–Zumar SUDAH DIPIN; interval longgar tersisa: 39→40 (~124–129, kini harus ≥126) dan 24→25 s.d. 26→27 (~111–114, antara jangkar ★110 dan ★117) sebagai prioritas pin berikutnya.

Verifikasi edit: `grep -n "★12[3-6]"` — 6 baris cocok (catatan §6 + 5 entri) + §10 butir 5 (baris 557). Tidak ada status skema/lapisan yang berubah; pin halaman adalah koreksi referensi, bukan kenaikan status.

---

## §5 Draf butir §9A baru — DRAF SAJA (belum dicatat ke `standar-korpus.md`)

Nomor melanjutkan butir terakhir yang tercatat (butir 74). Tulis "DISETUJUI" hanya bila pengguna sudah memutuskan — belum ada yang diputuskan di sini.

### Draf butir 75 — Pin Tanasuq 34→35 ★123, 35→36 ★124 (+ efek-rantai ★125/★126) — koreksi faktual dossier

> **Catatan (DRAF — menunggu pencatatan pengguna; BUKAN kenaikan status):** Jangkar halaman cetak *Tanasuq al-Durar* (ed. Dar al-Fadilah 2002) untuk 34→35 dan 35→36 sudah dipin dengan pembacaan langsung usul.ai (Tim D, 2026-12-01): 34→35 (Fatir) = **★123** (https://usul.ai/t/tanasuq-al-durar-fi-tanasub-al-suwar/123), 35→36 (Ya-Sin) = **★124** (https://usul.ai/t/tanasuq-al-durar-fi-tanasub-al-suwar/124) — interval lama (~119–120 dan ~121–122) sudah terbukti mustahil setelah 33→34 = ★122 dan kini dikoreksi di dossier. Sebagai efek-rantai yang ikut dibaca langsung: 36→37 = ★125, 37→38 = ★125 (keduanya di /125), 38→39 = ★126 (/126). Rantai pin kini bersambung ★121–★126. Dossier `hidden_files/ekstraksi-tanasuq-isi-tautan.md` §6 dan §10 butir 5 sudah diperbarui. **Rekomendasi: CATAT sebagai koreksi faktual dossier** (bukan kenaikan status; tidak ada ambang yang berubah).

### Draf butir 76 — Islahi: penerjemah Vol. 2/3/6 TETAP DRAF — halaman judul volume tidak ada dalam berkas

> **Catatan (DRAF — menunggu pencatatan pengguna):** Upaya verifikasi penerjemah Vol. 2, 3, 6 *Tadabbur-i Qur'an* (terj. Inggris) via OCR halaman judul GAGAL karena objeknya tidak ada: pemeriksaan lapisan teks + render halaman + OCR tesseract 5.3.4 `-l eng` atas ketiga berkas PDF (`hidden_files/islahi-pdfs/`, Tim D, 2026-12-01) menunjukkan tidak ada halaman judul volume dalam berkas-berkas ini — Vol. 2 dimulai dari halaman judul surah QS 3 ("Tadabbur i Qur'ān / Sūrah Āl-i'Imrān (3)", hasil OCR), Vol. 3 dimulai dari isi (hlm. cetak 2), Vol. 6 dimulai dari isi QS 30; pencarian "Rendered into English"/nama penerjemah di seluruh lapisan teks ketiga volume nihil (hanya penanda "(Translator)" tanpa nama). Dugaan "Saleem" (blog Australian Islamic Library) tetap **DRAF** dan tidak dipakai sebagai bukti. Rincian perintah + hasil OCR: `hidden_files/validasi-lanjutan-tim-D-ocr-tanasuq.md` §8.2. **Rekomendasi: TETAP DRAF;** verifikasi memerlukan salinan lain yang memuat front matter (mis. Al-Mawrid / *Monthly Renaissance* atau pindaian lain) — putaran berikut, bukan kenaikan berdasarkan blog.

### Draf butir 77 — Islahi: korespondensi istilah Urdu TETAP DRAF — naskah Urdu belum dibaca

> **Catatan (DRAF — menunggu pencatatan pengguna):** Korespondensi istilah Urdu Islahi dengan kata penerjemah "pair"/"counterpart"/"supplement" tetap **DRAF**: tidak ada naskah Urdu *Tadabbur-i Qur'an* di workspace (kesembilan PDF lokal adalah terjemahan Inggris), sehingga tidak ada teks Urdu yang dapat di-OCR/dibandingkan pada ronde ini (Tim D, 2026-12-01). Rute yang sudah dipetakan untuk putaran berikut: naskah Urdu 9 jilid gratis di Rahnuma eBooks (https://ebooks.rahnuma.org/category/religion/Quran/Tafseer/Tadabbur-e-Quran — J1–J9, ~89–152 MB per jilid; pola unduhan https://ebooks.rahnuma.org/download/<id>) dan Rekhta (mis. Vol. 3 dan Vol. 8); rujukan vol:halaman Urdu per pasangan ada pada §B4 `tokoh-farahi-islahi.md`. Peringatan: OCR Urdu (tesseract `urd`) atas nastaliq kualitasnya terbatas — uji dulu pada halaman pembuka sebelum mengunduh satu jilid penuh. **Rekomendasi: TETAP DRAF;** putuskan di putaran berikut apakah lab mengunduh satu jilid Urdu untuk uji OCR (bukan kenaikan status sekarang).

---

## Verifikasi akhir

- [x] Butir 9: 5 halaman usul.ai dibaca langsung (/122–/126); 2 pin tugas + 3 pin efek-rantai; 7 edit dossier; `grep` verifikasi cocok.
- [x] Butir 8(b): tesseract 5.3.4 terpasang (eng/osd dari cache apt + `urd`/`ara` dari tessdata_fast); OCR atas hlm. awal Vol. 2/3/6 selesai — tidak ada halaman judul volume, tidak ada nama penerjemah; 1 edit dossier Islahi §11 (rumusan dikoreksi); tetap DRAF.
- [x] Butir 8(a): tidak ada sumber Urdu lokal — tetap DRAF; rute unduhan tercatat (§8.3). Paket `urd` terpasang tetapi belum terpakai (tidak ada halaman Urdu untuk di-OCR pada ronde ini).
- [x] Penomoran draf §9A: 75–77 (65–74 sudah dipakai tim paralel A/B selama ronde ini — dicek ulang sebelum menulis draf).
- [x] Tidak ada push GitHub, tidak ada email, tidak ada Agent37, tidak ada perubahan ambang, tidak ada status naik, tidak ada sentuhan pada dossier Ali 'Imran / korpus utama.
