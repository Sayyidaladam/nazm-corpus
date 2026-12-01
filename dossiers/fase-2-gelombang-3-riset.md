# Fase 2, Gelombang 3 — Sintesis Riset (RISET SAJA, prototipe tidak disentuh)

Tanggal: 2026-12-01. Koordinator: subagen Gelombang 3. Tiga tim paralel; ketiganya selesai.
Prototipe tidak disentuh sama sekali (antrean edit penuh: entri QS 77 + model Gelombang 2).

## Jalur 1 — Audit al-Gharnathi / Ibn al-Zubayr (w. 708 H), *al-Burhan fi Tanasub Suwar al-Qur'an*

Dossier: [gharnathi-audit-qs1-10.md](sandbox://workspace/goals/qur-an-corpus-lab/hidden_files/gharnathi-audit-qs1-10.md) (~47 KB)

### Terverifikasi dari primer (TERVALIDASI)
- Sumber: teks Shamela ed. Muhammad Sha'bani (Wizarah al-Awqaf Maroko, 1410 H/1990 M, 386 hlm.) — Muqaddimah, Bab al-Ta'rif, dan bab QS 1–10 dibaca lengkap; daftar isi lengkap dibaca dari cermin alsunniah.com (keduanya cocok soal edisi). Edisi Dar Ibn al-Jawzi (tahqiq Sa'id b. Jum'ah al-Fallah, cet. 2) ditemukan di archive.org, tapi OCR isinya rusak berat — tidak dipakai verifikasi. Nomor ayat dicek satu per satu ke Tanzil v1.1 (hash SHA-256 cocok).
- **116 entri judul bab TERVALIDASI**: Muqaddimah (hlm. 178) + Bab al-Ta'rif (hlm. 181) + **114 bab surah** (QS 1–114), dengan judul khas: *Umm al-Qur'an*, *Bara'ah*, *al-Mu'min* (Ghafir), *Ha Mim al-Sajdah* (Fussilat), *al-Shari'ah* (al-Jathiyah), *al-Qital* (Muhammad), *Nun* (al-Qalam), *'Amma* (an-Naba'), *Wa'l-Najm*. Satu salah cetak di TOC Shamela dicatat: "سووة القصص".
- **Sifat karya TERVALIDASI**: rantai sekuensial antar-surah mengikuti urutan mushaf, BUKAN cincin intra-surah. Tiap bab dibuka dengan kaitan surah itu dengan surah sebelumnya; tidak ada skema cincin/pivot di QS 1–10. Pengarang sendiri: ia mempersempit karyanya hanya pada *tawjih tartib al-suwar* (Muqaddimah, hlm. 180).

### 9 kaitan QS 1–10 terekstrak (kutipan Arab + halaman ed. Sha'bani, TERVALIDASI sebagai atribusi)
| Pasangan | Inti kaitan | Hlm. |
|---|---|---|
| 1→2 | Doa «اهدنا» (1:6) dijawab «ذلك الكتاب… هدى للمتقين» (2:2) | 189 |
| 2→3 | Tiga wajah: ihalah ke Baqarah; Qur'an membenarkan kitab terdahulu (3:3–4); 'Isa–Adam (3:59) | 194 |
| 3→4 | Adam tanpa ayah–ibu → 'Isa tanpa ayah → kaidah umum manusia dari dua orang tua (4:1); hukum nikah/waris | 197 |
| 4→5 | Poros *wafa' bil-'uhud*: «أوفوا بالعقود» (5:1) setelah rincian naqd al-'ahd | 199 |
| 5→6 | Golongan yang belum dibahas: Majusi/dualis → An'am dibuka «…وجعل الظلمات والنور» (6:1) | 202 |
| 6→7 | Ihalah An'am ke umat terdahulu menuntut dibentangkannya kisah mereka (A'raf dst.) | 209 |
| 7→8 | Iblis & Bal'am kafir di atas ilmu karena hawa (7:176) → Anfal melatih tafwidh soal ghanimah (8:1) | 213 |
| 8→9 | Satu bab jihad yang sama; saking menyatu sampai tanpa basmalah pemisah — kaitan terkuat | 219 |
| 9→10 | Keistimewaan Nabi di QS 8–9 menimbulkan takjub → Yunus dibuka «أكان للناس عجبا…» (10:2) | 220 |

Bonus konteks: pembuka Hud (hlm. 222–226) menutup blok QS 1–10 — Yunus disebut surah peringatan terpadat karena datang sesudah *as-Sab' al-Tiwal*, lalu Hud merangkum tiga poros Kitab (uluhiyyah, risalah, taklif).

### Temuan keandalan teks (penting)
Teks Shamela memuat **10 nomor ayat yang salah** (lafaz ayatnya cocok dengan Tanzil, angkanya keliru — pola kekeliruan digit, kemungkinan OCR/cetakan), semuanya terverifikasi: 3:59 tertulis 39; 6:90 tertulis 95; 29:45 tertulis 43; 6:157 tertulis 137; 6:158 tertulis 138; 7:175 tertulis 173; 5:87 tertulis 89; 5:90 tertulis 95; 5:101 tertulis 151; 5:105 tertulis 103. Nomor-nomor lain yang dicek (±45 rujukan) cocok. Penanda halaman (1/188) dan (1/215) tidak tampak di cermin Shamela (celah tampilan, isi tetap bersambung).

### Siap masuk prototipe (begitu antrean edit kosong)
- **Lapisan rantai antar-surah** yang terpisah dari model cincin (bukan model cincin, bukan pivot). Kandidat pertama: kaitan 8→9 (Anfal–Bara'ah, terkuat). Seluruh 9 kaitan QS 1–10 siap dimasukkan sebagai lapis rantai DRAF/TERVALIDASI-atribusi sesuai kebijakan lapis (cf. Tanasuq/Marasid).

### Celah
1. Isi bab QS 11–114 belum dibaca — hanya judulnya TERVALIDASI; ekstraksi rantai 10→11 s.d. 113→114 masih terbuka (~160 hlm.).
2. Paginasi edisi Ibn al-Jawzi belum dipetakan ke edisi Sha'bani (butuh baca cetakan langsung, bukan OCR).
3. Klaim sekunder soal tradisi naskah (satu naskah berhenti di al-Qamar/an-Najm; penyalinan penuh oleh al-Biqa'i) dan tahun lahir 627 H masih **DRAF**.
4. Metode «akhir surah ↔ awal surah» (dari ringkasan sekunder) belum terverifikasi dari primer.

## Jalur 2 — QS 19 Maryam (Neuwirth + Zahniser)

Dossier: [qs19-maryam-neuwirth-zahniser.md](sandbox://workspace/goals/qur-an-corpus-lab/hidden_files/qs19-maryam-neuwirth-zahniser.md) (921 baris, ~60 KB, 12 bagian)

### Neuwirth — pembagian I 1–65 / II 66–98: isinya terkonfirmasi, tapi BUKAN dari teks Neuwirth langsung
- Tabel lengkap Neuwirth direproduksi verbatim oleh Toorawa (*JQS* 13.1, 2011, hlm. 27–29 — dibaca penuh) dengan sitasi eksplisit "Neuwirth, *Studien*, ed. ke-2 2007, **hlm. 269**" (cat. kaki 24). Isinya: **I *Accounts* 1–65** (A Zakaria 1–15; B Maryam 16–40; C Ibrahim dkk. 41–65) dan **II *Polemic* 66–98** (a 66–74; b 75–95; c 96–98).
- Alasan jeda 65|66 terverifikasi dari Toorawa: wacana malaikat 64–65 menutup Bagian I, keberatan manusia 66 membuka Bagian II; rima *iyyā* membentang 2–74 sehingga bukan penanda jeda.
- Teks Neuwirth sendiri **gagal dibaca langsung** (Google Books hanya deskripsi seri; tidak ada salinan archive.org; De Gruyter berbayar). Atribusi Neuwirth berstatus **DRAF — reproduksi sekunder terverifikasi, menunggu baca langsung hlm. 269** (plus transkrip QS 19 di hlm. 388–393, pembahasan rima hlm. 65–115).

### Zahniser 2021 Bab 4: TIDAK berhasil dibaca — tidak ada skema yang diekstrak
- Hanya data bibliografis terverifikasi (daftar isi, halaman DOI T&F, Routledge): Bab 4 "The Miraculous Birth Stories…" dalam Klar (ed.), *Structural Dividers* (Routledge 2021), **hlm. 92–140**; deskripsi T&F: esai ini membahas **33 ayat pertama QS 19** dengan "discourse grammar".
- Hanya Bab 3 dan 6 yang Open Access; PDF almuslih.org ternyata hanya memuat Bab 3 + indeks; tidak ada salinan di archive.org/Academia/ResearchGate. **Skema cincin Zahniser tetap celah — tidak ditebak dan tidak direkonstruksi dari parafrase.**
- Buku Cuypers & Zahniser 2024 (Pendahuluan + Kesimpulan dibaca langsung) mengadopsi tiga sekuens Blachère **1–63 / 64–74 / 75–98**, tapi bab 1–74 di buku itu tidak dapat diatribusikan ke Zahniser dari pratinjau yang ada.

### Kajian modern lain yang dibaca langsung
- **Gökkir 2006** (teks penuh, ResearchGate): I Naratif **2–58** / II Polemik **59–98** — atribusi TERVALIDASI.
- **Heavenly Order** (aplikasi + Substack Part 1, 2 diagram dibaca visual): cincin **A 2–40 / B 41–50 / C′ 51–58 / B′ 59–65 / A′ 66–98**, pusat 51–58 ("Adam at the center"); sub-model cincin Zakaria 2–11, pusat ay. 6 (*raḍiyyā*). Diagram cincin Yahya gagal dibaca (`AccessDenied`) — ditahan.
- **Quran Architecture** (linear, populer): 1–40 / 41–58 / 59–65 / 66–87 / 88–98.
- **Farrin 2014** (PDF lokal): tidak ada skema cincin QS 19 — hanya pasangan bab 18↔19 (Appendix B).
- **Robinson 1996** via reproduksi Toorawa; **TafsirLab** dibaca langsung tapi sumber AI (bukan saksi manusia, per §9 Nur A2).

### Siap masuk prototipe (begitu antrean edit kosong) — semuanya DRAF
- Model utama DRAF Neuwirth I/II (dengan label atribusi jujur "via Toorawa 2011").
- Tiga varian DRAF: Gökkir; cincin HO; tiga sekuens C&Z 2024.
- Sub-model cincin Zakaria HO; lapisan pasangan 18↔19 Farrin; jangkar leksikal terverifikasi dari Tanzil (9↔67, 8–9↔20–21, 12–15↔30–33, *samiyyā* 7↔65).
- Empat batas hampir bulat: 15|16, 40|41, 50|51, 65|66.
- Dua sengketa batas harus tampil berdampingan: **63|64 vs 65|66** dan **58|59** (mayoritas membelah; Neuwirth menggabungkan 58–59 — padahal Tanzil menutup 58 dengan tanda sujud ۩ dan membuka 59 dengan rubʿ ۞).

### Celah
Neuwirth 2007 hlm. 269 (jalur: ILL/pembelian De Gruyter); Zahniser Bab 4 hlm. 92–140 (ILL/pembelian T&F); Abdel Haleem 2020 (*JQS* 22.2) dan Alhassen 2016 (*JQS* 18.1) — keduanya EUP berbayar, belum dibaca; diagram cincin Yahya HO; seri HO Part 2–9; al-Biqa'i atas QS 19. Tidak ada kenaikan status yang diajukan.

## Jalur 3 — QS 15 al-Hijr (*Reflektika* 2022)

Dossier: [qs15-hijr-reflektika-2022.md](sandbox://workspace/goals/qur-an-corpus-lab/hidden_files/qs15-hijr-reflektika-2022.md)

### Terverifikasi dari primer (TERVALIDASI)
- Artikel **berhasil diakses legal dan dibaca lengkap** (PDF 47 hlm., gratis dari OJS UNIA): **Muhammady, Abu Bakar, Musafa'ah & Asnawi**, "Struktur Surat al-Hijr Perspektif Semitic Rhetorical Analysis (SRA)", *Reflektika* Vol. 17 No. 2, Juli–Desember 2022, **hlm. 295–341**, DOI 10.28944/reflektika.v17i2.816. Koreksi: penulisnya **empat orang** (Asnawi penulis keempat), bukan penulis tunggal.
- Skema: satu Book dari **13 Section** dalam pola konsentris **A–B–C–B\*–A\***, seluruh 99 ayat tercakup tanpa sisa — A: S1 1–9, S2 10–13; B: S3 14–18, S4 19–22, S5 23–25, S6 26–33, S7 34–42; **C: S8 43–50**; B\*: S9 51–74, S10 75–77, S11 78–84; A\*: S12 85–88, S13 89–99. Metode SRA Cuypers; tujuan eksplisitnya membantah Richard Bell (1937) soal ketidaksistematisan QS 15. Teks Arab pusat (15:43–50, 15:1, 15:9, 15:24, 15:46) dikutip verbatim dari Tanzil v1.1.

### Siap masuk prototipe (DRAF, begitu antrean edit kosong)
- Satu model cincin "Reflektika 2022 — SRA" dengan 13 segmen di atas; atribusi TERVALIDASI, skema tetap DRAF.
- **Satu hal butuh keputusan pengguna sebelum pengisian field pusat:** artikel menyebut dua pusat pada level berbeda — pusat formal Book adalah Section 8 (43–50), tetapi prosanya menamai **ay. 49–50** sebagai "Titik Pusat" (asbab nuzul: teguran dakwah — Allah Maha Pengampun sekaligus Pemberi azab); sementara pusat internal Section 8 sendiri adalah 46–48. Dossier mencatat ketiganya tanpa memilih.

### Celah
- **Tidak ada varian Farrin, Cuypers, atau Heavenly Order untuk QS 15** — ketiganya terverifikasi tidak ada: Appendix A Farrin (PDF lokal dibaca) hanya memuat Bab 2, 3, 12, 13, 50–53, 56; Cuypers tidak pernah menyusun QS 15 sejauh terbaca; HO sendiri mencantumkan al-Hijr dalam daftar surah yang "belum diteliti sama sekali".
- **Konflik pusat pembanding:** AyahGuide (dibaca langsung, tadabbur populer, DRAF) menyebut kisah Iblis 26–44 sebagai "the center of the surah" — bertentangan dengan pusat Reflektika 43–50. QuranArchitecture (dibaca langsung) hanya linear 5 gerakan, bukan cincin.
- **Belum terbaca:** Neuwirth (2000) tentang QS 15 — primer potensial terpenting berikutnya; disertasi Asnawi (UIN Sunan Ampel, 2022); *Fi Nazm al-Qur'an* Cuypers (2018) belum diperiksa untuk QS 15; rujukan asbab nuzul ay. 49–50 belum dicek ke kitab aslinya.

## Ringkasan kesiapan masuk prototipe
| Jalur | Siap masuk | Status | Yang menunggu |
|---|---|---|---|
| al-Gharnathi QS 1–10 | Lapisan rantai antar-surah (9 kaitan), kandidat pertama 8→9 | Atribusi TERVALIDASI; lapis DRAF | Keputusan lapis rantai (dan ekstraksi QS 11–114, ~160 hlm.) |
| QS 19 | Model utama Neuwirth I/II (label "via Toorawa 2011") + 3 varian + sub-model Zakaria + lapis 18↔19 | Semua DRAF | Baca langsung Neuwirth hlm. 269; Zahniser Bab 4 (ILL/T&F) |
| QS 15 | Model cincin SRA 13 Section | Atribusi TERVALIDASI; skema DRAF | Keputusan pengguna: pusat 43–50 vs 49–50 vs 46–48 |

Tidak ada kenaikan status yang diajukan di putaran ini. Tidak ada edit prototipe yang dilakukan.
