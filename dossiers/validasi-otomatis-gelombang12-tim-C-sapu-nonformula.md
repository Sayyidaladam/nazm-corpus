# Gelombang 12 — Tim C: Sapu non-formula pasangan Islahi (proposal-only)

**Status:** riset proposal-only — TANPA edit prototipe, TANPA edit dossier, TANPA edit standar-korpus.md, TANPA perubahan status, TANPA push GitHub, TANPA email, TANPA Agent37/OpenClaw, TANPA Gemini, TANPA ILL/PTIQ, TANPA portal geometryqu, TANPA main chat, TANPA pembelian apa pun.
**Mandat:** Gelombang 12, Tim C (tindak lanjut §9A 233: "sapu exhaustif pola pasangan non-formula").
**Baseline:** hero 204 model (139 hijau, 2 SEBAGIAN, 63 DRAF), L1 **42 pasangan eksplisit** + 7 suplemen Islahi (§9A terakhir 233).
**Sumber primer (dibaca langsung ronde ini):**
- 9 volume lokal `hidden_files/islahi-pdfs/` (md5 terverifikasi ulang ronde ini — lihat §2.1).
- Sapu teks penuh 9 volume (`pdftotext -layout` + `grep`, pola §2.2).
- `hidden_files/ekstraksi-islahi-pair-list.md` (§2.3–§2.5, §3.2–§3.4, §5, §6, §7, §9).
- `hidden_files/validasi-otomatis-gelombang11-tim-D-pasangan-55-56.md` (§2 — sapu formula yang direproduksi di sini).
- `hidden_files/tokoh-farahi-islahi.md` (§B4 — daftar sekunder Mir, dipakai hanya sebagai pembanding).
- `standar-korpus.md` (§9A 34, 233).

---

## 1. Ringkasan eksekutif

**Daftar 42 pasangan TIDAK final terhadap pola-pola yang disapu — ada SATU kandidat baru yang harus diusulkan: pasangan 109–110.**

1. **Kandidat baru (b) — QS 109–110.** Pembuka QS 110 (al-Naṣr), Vol. 9, PDF hlm. 462 = hlm. cetak 1: *"this sūrah, unanimously regarded as Madīnan, was deemed appropriate to pair a Makkan Sūrah."* Kata "pair" **ada** di blok pembuka QS 110 — sehingga klaim dossier §7 (§9, baris 109–110) bahwa *"Tidak ada kata 'pair'/'counterpart' di kedua sisi"* **terbukti salah secara faktual**. Mitra tidak disebut namanya dalam kalimat itu; identifikasi dengan QS 109 (Kāfirūn) bertumpu pada konteks terdekat pembuka itu sendiri (seluruh pembuka membingkai Naṣr sebagai sekuel Kāfirūn: deklarasi hijrah/berlepas diri → kabar kemenangan) dan diperkuat daftar sekunder Mir (109–110 eksplisit, Urdu 8:615). Diusulkan sebagai pasangan ke-43, **DIUSULKAN TERVALIDASI (atribusi)**, dengan caveat eksplisit (lihat §5–§7 dan draf §9A 236 di §8). Bila pengguna menolak langkah inferensi itu, fallback tersedia: kalimat dicatat sebagai indikasi-pair DRAF dan 109–110 tetap LINK.
2. **Dua saksi badan-teks baru yang MENGUATKAN pasangan L1 (a) — tabel saksi Tim D bertambah 14 → 16:**
   - QS 10→11 (Vol. 4, PDF hlm. 55 = cetak 51, badan 10:74): *"…complemented with details in the succeeding sūrah: Hūd, which is the counterpart of…"* — kalimat terpotong di lapis teks setelah kata "of" (dicatat jujur, §4.1); rujukan tak ambigu dan pasangan sudah TERVALIDASI dari blok QS 11, jadi saksi ini hanya penguat.
   - QS 34→35 (Vol. 6, PDF hlm. 228 = cetak 11, badan 34:8–9): *"This very topic is mentioned in Sūrah Fāṭir, the next sūrah which occurs as the pair of this sūrah…"* — varian formula baru ("occurs as the pair of"), pasangan sudah TERVALIDASI dari blok QS 35, jadi saksi ini hanya penguat.
3. **Reproduksi independen hitungan "forms a pair" 18× — COCOK PERSIS** (14 blok pembuka, 3 badan, 1 teologis; tabel lengkap §4.3 dengan nomor baris tiap hit).
4. **"paired with" = 0× di seluruh korpus** (sapu langsung + teks tergabung) — pola yang diminta brief ternyata tidak pernah dipakai penerjemah; tidak ada pasangan yang tersembunyi di balik pola itu.
5. **"counterpart" total 70× — semuanya terklasifikasi** (§4.4): tidak ada satu pun hit "counterpart" lain yang menunjuk pasangan di luar L1 42 + kandidat 109–110. Tujuh rumusan bukaan yang luput dari pola Tim D ("counterpart of the previous one", "counterpart of the preceding Sūrah", dst.) semuanya menunjuk pasangan L1 yang sudah tercatat.
6. **"its counterpart" 17×:** hanya 2 yang relevan-pasangan (6→7, 26→27 — keduanya L1); 15 sisanya doktrin/teologis/kutipan ayat/retoris (tabel §4.2). **"pair of sūrahs" 3×:** semuanya L1 (105–106, 107–108, 113–114). **"dual counterpart" 1×:** 105→106, L1 (sudah dicatat dossier §3.3 butir 1).
7. **Tidak ada kandidat baru lain.** Di luar 109–110, tidak satu pun hit pola non-formula yang menunjuk pasangan yang belum tercatat, dan tidak satu pun contoh pemakaian "pair/counterpart" badan-teks yang longgar (tanpa pasangan spesifik) — konsisten dengan temuan Tim D.

**Konsekuensi bila §9A 236 disetujui:** L1 42 → **43 pasangan**; QS 109 LINK → **P** (dengan QS 110); QS 110 LINK → **P** (dengan QS 109); QS 111 tetap LINK; hero 204 / hijau 139 / DRAF 63 / SEBAGIAN 2 **TIDAK berubah** (lapisan pasangan bukan model). Neraca vs Mir berubah: primer = Mir + {56–57} + {55–56} + {109–110} = **43 pasangan — dua lebih banyak dari Mir** (sebelumnya satu lebih banyak).

---

## 2. Metode sapu

### 2.1 Bahan dan verifikasi berkas

Direktori `hidden_files/islahi-pdfs/` berisi 9 PDF volume + 2 berkas teks lama (`vol1.txt`, `vol3.txt` — tidak dipakai; sapu memakai ekstraksi baru dari PDF):

| Vol. | Berkas | Surah | md5 (terverifikasi ulang ronde ini) | Ekstraksi `/tmp/gel12-timC/volN.txt` |
|---|---|---|---|---|
| 1 | `_vol_1_sura_01_through_02.pdf` | 1–2 | `c5fb9ef286116c0b40fd72ff356b549d` | 295 baris, 20.514 byte |
| 2 | `_vol_2_sura_03_through_05.pdf` | 3–5 | `bd3d772bdaded8197e2eddde2ef758f9` | 18.477 baris |
| 3 | `_vol_3_sura_06_through_09.pdf` | 6–9 | `97c26bc3f3240c9caa4dea7f3e4ccfb9` | 25.314 baris |
| 4 | `_vol_4_sura_10_through_19.pdf` | 10–19 | `569e8ab44c6a43c315a85c74df3a0365` | 29.305 baris |
| 5 | `_vol_5_sura_20_through_29.pdf` | 20–29 | `0cbbeca51da37a710331fb93d02ec4aa` | 36.147 baris |
| 6 | `_vol_6_sura_30_through_39.pdf` | 30–39 | `200b3ca986bef58cd60619e68da93b20` | 31.613 baris |
| 7 | `_vol_7_sura_40_through_51.pdf` | 40–51 | `5b6c1d1663fb6f2952f956c4a48ce9e3` | 25.451 baris |
| 8 | `_vol_8_sura_52_through_72.pdf` | 52–72 | `c300d118d626a48b5a6f5fda1ff5106b` | 24.262 baris |
| 9 | `_vol_9_sura_73_through_114.pdf` | 73–114 | `dc94c332da8d014c504c12f290c05e12` | 27.566 baris |

Ekstraksi: `pdftotext -layout` per volume ke `/tmp/gel12-timC/` (ephemeral, bukan artefak lab). Tiga kutipan kunci diverifikasi ulang dari halaman PDF tunggal (`pdftotext -layout -f N -l N`), bukan hanya dari teks gabungan (§5, §4.1).

### 2.2 Pola yang disapu

Pola wajib brief, ditambah pola yang ditemukan saat menyapu (semua case-insensitive; tiap pola juga disapu atas teks tergabung `tr '\n' ' '` untuk menangkap frasa yang terbelah baris/halaman):

| # | Pola | Total hit | Keterangan |
|---|---|---|---|
| P1 | `its counterpart` | 17 | §4.2 |
| P2 | `paired with` | **0** | tidak pernah dipakai penerjemah |
| P3 | `pair of sūrahs` (pola `pair of s…`) | 3 | §4.2 |
| P4 | `counterpart of the current one` | 1 | 6→7, L1 (sudah Tim D) |
| P5 | `forms its counterpart` | 1 | 6→7, L1 (sudah Tim D) |
| P6 | `which is its counterpart` | 1 | 26→27, L1 (sudah Tim D) |
| P7 | `succeeding sūrah` / `succeeding s…` | 24 | §4.1 — menemukan saksi 10→11 |
| P8 | `forms a pair` | **18** | reproduksi §4.3 |
| P9 | `form a pair` (tanpa -s) | 5 | §4.2 |
| P10 | `form(s) a <kata sifat> pair` (`complimentary`, `harmonious`) | 2 | §4.2 |
| P11 | `counterpart` (semua) | **70** | §4.4 — audit lengkap |
| P12 | `pair` (semua) | 201 | disaring: semua baris yang menyebut surah diperiksa satu per satu (§4.5) |
| P13 | `dual counterpart` | 1 | 105→106, L1 |
| P14 | `twin` / `companion s…` / `parallel s…` | 0 relevan | hanya "twin ailments" (QS 2, teologis) dan "His companion Satan" (kutipan ayat) |
| P15 | `pair a` | 1 relevan | **kandidat 109–110** (§5); sisanya false positive "despair and" |
| P16 | `occurs as the pair of` | 1 | saksi baru 34→35 (§4.1) |
| P17 | `counterpart of the previous one` / `of the preceding Sūrah` | 5 | semuanya bukaan L1 (§4.4) |

Klasifikasi tiap hit: **(a)** menunjuk pasangan L1 yang sudah tercatat · **(b)** kandidat pasangan BARU · **(c)** pemakaian non-pasangan (teologis/umum/lainnya — dijelaskan per hit).

### 2.3 Batasan (dicatat jujur)

1. **Finalitas hanya berlaku untuk pola yang disapu (P1–P17).** Rumusan lain yang belum disapu (mis. "goes with", "matches", "corresponds to", "twin sūrah" tanpa kata "twin" berdampingan, atau frasa Urdu yang diterjemahkan secara bebas) masih dapat menyembunyikan saksi — klaim final di §7 dibatasi pada pola-pola di atas.
2. **Vol. 1 lemah:** hanya 295 baris (Foreword + Fatihah + Baqarah parsial; Kayani). Sapu di sana hanya menemukan doktrin foreword (§4.2, V1). Relasi QS 1–2 sudah ditetapkan dari blok pembuka dan tidak terdampak.
3. **Lapis teks PDF tidak sempurna:** dua artefak dicatat — (i) kalimat QS 10 terpotong setelah "of" (§4.1); (ii) header berjalan PDF hlm. 463–464 Vol. 9 tertulis "Sūrah Lahab 2–3" padahal isinya masih pembuka Naṣr (§5.3). Keduanya tidak memengaruhi kutipan, tetapi nomor halaman dikutip sebagai **PDF hlm.** dengan kesetaraan cetak yang diverifikasi lewat header berjalan di halaman itu sendiri.
4. **QS 29 absen** dari set 9 volume (dossier §2.4 butir 2) — pasangan 29–30 tetap satu-sisi; sapu ini tidak dapat menambah saksi dari sisi QS 29.
5. **Korespondensi Urdu tetap DRAF** (§9A 34 catatan a): semua putusan di sini adalah atribusi edisi Inggris (Saleem; Kayani untuk Vol. 1), bukan kebenaran istilah Urdu Islahi.

---

## 3. Tabel saksi badan-teks rujukan-ke-depan (16 baris: 14 Tim D + 2 baru ronde ini)

Setiap baris = satu kalimat badan-teks di mana surah yang lebih awal menunjuk surah berikutnya sebagai pair/counterpart-nya. Nomor halaman = **PDF hlm.** (kesetaraan cetak terverifikasi untuk Vol. 4 hlm. 55, Vol. 6 hlm. 228, Vol. 8; untuk volume lain, nomor PDF-lah yang dikutip). Baris 15–16 adalah temuan baru ronde ini (tebal).

| # | Pembicara → yang ditunjuk | Vol. | PDF hlm. | Rumusan (disingkat; verbatim penuh di §4.1 / laporan Tim D §2.3) | Klas. |
|---|---|---|---|---|---|
| 1 | QS 6 → QS 7 | 3 | 11 | "Details will be found in Sūrah al-A'rāf the next sūrah, which forms its counterpart." (badan 6:6) | (a) 6–7 |
| 2 | QS 6 → QS 7 | 3 | 34 | "These details will be found in the next sūrah, which is a counterpart of the current one." | (a) 6–7 |
| 3 | QS 16 → QS 17 | 4 | 344 | "These details are provided in verses 22-39 of Sūrah Banī Isrā'īl, which forms a pair with the current sūrah." (badan 16:90) | (a) 16–17 |
| 4 | QS 26 → QS 27 | 5 | 375 | "This sūrah only briefly refers to these events. The next one, which is its counterpart, mentions these events in detail." | (a) 26–27 |
| 5 | QS 42 → QS 43 | 7 | 144 | "This subject is discussed in more detail in the succeeding sūrah: Sūrah al-Zukhruf which is the counterpart of this sūrah." | (a) 42–43 |
| 6 | QS 50 → QS 51 | 7 | 440 | "the Qur'ān has pointed to this contradiction of stance in Sūrah al-Dhāriyāt the counterpart of this sūrah" (51:8) | (a) 50–51 |
| 7 | QS 55 → QS 56 | 8 | 126 | "Sūrah al-Wāqi'ah which forms a pair with the current sūrah." | (a) 55–56 |
| 8 | QS 56 → QS 57 | 8 | 139 | "in Sūrah al-Ḥadīd, which is the counterpart of this sūrah, this reality is discussed thus" (57:10) | (a) 56–57 |
| 9 | QS 77 → QS 78 | 9 | 109 | "In the succeeding sūrah, which is the counterpart of this sūrah, the arguments drawn from providence are more detailed." | (a) 77–78 |
| 10 | QS 77 → QS 78 | 9 | 112 | "In Sūrah Nabā', the counterpart of this sūrah, the words are: (78:37)" | (a) 77–78 |
| 11 | QS 81 → QS 82 | 9 | 175 | "in the succeeding sūrah, the counterpart of this sūrah: (82:3)" | (a) 81–82 |
| 12 | QS 81 → QS 82 | 9 | 178 | "In the next sūrah, which is the counterpart of this sūrah, this aspect is elaborated upon in more detail." | (a) 81–82 |
| 13 | QS 87 → QS 88 | 9 | 251 | "In the following verse of Sūrah Ghāshiyah, the succeeding sūrah and counterpart of this sūrah, this subject is referred to in even more detail" | (a) 87–88 |
| 14 | QS 93 → QS 94 | 9 | 329 | "whose details are afforded in the next sūrah, Sūrah Alam Nashraḥ, which forms a pair with Sūrah Ḍuḥā." | (a) 93–94 |
| **15** | **QS 10 → QS 11** | **4** | **55 (= cetak 51)** | **"…complemented with details in the succeeding sūrah: Hūd, which is the counterpart of…" — kalimat terpotong di lapis teks (§4.1). (badan 10:74)** | **(a) 10–11** |
| **16** | **QS 34 → QS 35** | **6** | **228 (= cetak 11)** | **"This very topic is mentioned in Sūrah Fāṭir, the next sūrah which occurs as the pair of this sūrah…" (badan 34:8–9)** | **(a) 34–35** |

**Hasil sapu badan-teks: 15 dari 16 saksi menunjuk pasangan L1 yang sudah tercatat; 1 (baris 7, QS 55→56) menciptakan pasangan baru pada Gelombang 11.** Kedua saksi baru ronde ini (baris 15–16) hanya menguatkan pasangan yang sudah TERVALIDASI — tidak ada kandidat baru dari badan-teks. Fungsi kalimatnya seragam di ke-16 baris: menunjuk pembaca ke surah berikutnya untuk rincian suatu hal yang di sini hanya disebut singkat — pola singkat→rinci kanonik pasangan L1. Tetap **nol** contoh pemakaian "pair/counterpart" badan-teks yang longgar.

### 3.1 Catatan atas saksi baru baris 15 (QS 10→11) — kalimat terpotong

Badan tafsir QS 10 (Yūnus), penjelasan ay. 74, verbatim dari ekstraksi halaman tunggal (`pdftotext -layout -f 55 -l 56`, header berjalan: *"Tadabbur e Quran – Vol.4: Yūnus (10) … 51"*):

> "This verse concisely refers to the messengers that came after Noah (sws). Here they are not mentioned and only a passing reference is given. After this, the succeeding verses take up the anecdote of Moses (sws). This concise and brief mention has been complemented with details in the succeeding sūrah: Hūd, which is the counterpart of"

Kalimat berakhir di kata "of" — kelanjutan ("this sūrah") **tidak ada di lapis teks** halaman itu maupun halaman berikut (diperiksa hlm. 55–56). Ini artefak lapis teks, bukan kutipan yang dipotong oleh Tim C. Rujukan tetap tak ambigu (Hūd sebagai counterpart Yūnus), dan pasangan 10–11 sudah TERVALIDASI dari blok pembuka QS 11 (dossier §5: *"according to my principle, this sūrah forms a pair with Sūrah Yūnus…"*, Vol. 4, hlm. 3) — saksi ini dicatat sebagai **penguat satu-sisi tambahan**, bukan dasar pasangan. Alasan Tim D melewatkannya: pola mereka ("forms a pair" / "counterpart of this sūrah" / "counterpart of Sūrah") tidak cocok dengan rumusan terpotong "which is the counterpart of" + jeda halaman; pola P7 ("succeeding s…") ronde ini yang menemukannya.

### 3.2 Catatan atas saksi baru baris 16 (QS 34→35) — varian formula baru

Badan tafsir QS 34 (Sabā'), pembahasan ay. 8–9 (tentang syukur atas nikmat; langit-bumi yang ditahan Allah), verbatim dari halaman tunggal (`pdftotext -layout -f 228 -l 228`, header berjalan: *"Sūrah Sabā' … 11"*):

> "This very topic is mentioned in Sūrah Fāṭir, the next sūrah which occurs as the pair of this sūrah in the following words: [QS 35:41 — langit dan bumi ditahan Allah, dikutip dengan terjemahan Inggris]"

Varian formula baru: **"occurs as the pair of this sūrah"** (bukan "forms a pair" / "is the counterpart"). Fungsi sama persis dengan saksi lain (topik yang sama — syukur, langit-bumi ditahan — disebut di sini, dirinci/ditegaskan di surah berikut). Pasangan 34–35 sudah TERVALIDASI dari blok pembuka QS 35 (dossier §5) — saksi ini **penguat**, bukan dasar pasangan. Topik yang dirujuk dapat diperiksa: QS 34:9 (langit-bumi) → QS 35:41 (Allah menahan langit dan bumi agar tidak lenyap).

---

## 4. Tabel semua hit relevan lain + reproduksi hitungan

### 4.1 "its counterpart" — 17× (P1)

| # | Vol. | Pembicara / konteks | Rumusan | Klas. |
|---|---|---|---|---|
| 1 | 1 | Foreword (doktrin) | "each sūrah has its counterpart and the two form a pair" | (c) doktrin universal |
| 2 | 3 | QS 6 → QS 7 (badan 6:6) | "which forms its counterpart" | (a) 6–7 |
| 3 | 4 | QS 13 (Ra'd) body — tafsir 13:3 | "this world also has pair which is the hereafter. Together with its counterpart it fulfils its objective" | (c) teologis |
| 4 | 5 | QS 26 → QS 27 (badan) | "The next one, which is its counterpart, mentions these events in detail." | (a) 26–27 |
| 5 | 5 | QS 7:38 (kutipan terjemahan ayat) | "Whenever a group will enter, it will curse its counterpart" | (c) kutipan ayat |
| 6 | 6 | QS 30 (Rūm) body — doktrin pasangan (30:21) | "each member of a pair complements its counterpart" | (c) doktrin |
| 7 | 6 | QS 36 (Yāsīn) body — dunia–akhirat | "it is necessary that this world should also have its counterpart" | (c) teologis |
| 8 | 7 | QS 51 body — doktrin + dunia–akhirat | "Everything fulfils its purpose and meaning together with its counterpart… This counterpart is the Hereafter." | (c) doktrin/teologis |
| 9 | 7 | QS 51 body (lanjutan) | "it is essential that this world also have a counterpart" | (c) teologis |
| 10 | 8 | QS 56 body — retoris (ellipsis) | "points to the suppression of its counterpart in the first part" | (c) retoris (iḍmār) |
| 11 | 9 | QS 78 (Nabā') body — doktrin pasangan (merujuk Rūm) | "it is together with its counterpart that both members receive comfort" | (c) doktrin |
| 12 | 9 | QS 89 (Fajr) body — doktrin | "becomes meaningful and complete when viewed with its counterpart" | (c) doktrin |
| 13 | 9 | QS 89 (Fajr) body — doktrin | "every thing reaches its culmination together with its counterpart" | (c) doktrin |
| 14 | 9 | QS 92 (Layl) body — dunia–akhirat | "this world also has a counterpart: the Hereafter" | (c) teologis |
| 15 | 9 | QS 92 body (lanjutan) | "Without its counterpart neither does a thing have any use" | (c) doktrin |
| 16 | 9 | QS 92 body (lanjutan) | "this world also has its counterpart with which it forms a pair" (= hit teologis "forms a pair", §4.3) | (c) teologis |
| 17 | 9 | QS 92 body (lanjutan) | "it is together with its counterpart that an object fulfils the purpose" | (c) doktrin |

**Kesimpulan P1:** hanya 2 dari 17 yang relevan-pasangan, keduanya L1. Tidak ada kandidat baru.

### 4.2 Pola "pair" lain (P2, P3, P9, P10, P13, P15)

| Pola | Hit | Klasifikasi |
|---|---|---|
| `paired with` (P2) | **0× di 9 volume** (langsung + teks tergabung) | — (pola tidak pernah dipakai) |
| `pair of sūrahs` (P3) | 3×, Vol. 9: (i) "In the previous pair of sūrahs – Fīl and Quraysh" (pembuka QS 107); (ii) "In the succeeding pair of sūrahs, – Mā'ūn and Kawthar" (pembuka QS 107); (iii) "the last pair of sūrahs which succeed it are in fact more like two sentinels" (pembuka QS 112 → QS 113–114) | (a) 105–106, 107–108, 113–114 — semuanya L1 |
| `form a pair` tanpa -s (P9) | 5×: (i) V1 foreword "the two form a pair" (doktrin); (ii) V5 QS 21 body "Both are counterparts that form a pair" (dunia–akhirat, teologis); (iii) V9 QS 73 pembuka "together they form a pair" (73–74); (iv) V9 QS 93 pembuka "along with the succeeding one: Alam Nashraḥ form a pair" (93–94); (v) V9 QS 95 body "sūrahs 92 (Alam Nashraḥ) and 93 (Ḍuḥā) form a pair" — slip penomoran yang sudah diurai dossier §3.4 (maksud: 94+93, bukan 94+92), L1 93–94 | (c), (c), (a), (a), (a) |
| `form a complimentary pair` (P10) | 1×, Vol. 8, pembuka QS 72: "Both form a complimentary pair" [sic] — kalimat yang sama diawali "This sūrah is the counterpart of Sūrah Nūḥ" | (a) 71–72 |
| `form a harmonious pair` (P10) | 1×, Vol. 7, badan QS 45: "both of them form a harmonious pair" — siang dan malam | (c) teologis |
| `dual counterpart` (P13) | 1×, Vol. 9, pembuka QS 105: "In this particular sūrah and its dual counterpart, Sūrah Quraysh, which succeeds it" | (a) 105–106 (sudah dicatat dossier §3.3 butir 1) |
| `pair a` (P15) | 1× relevan, Vol. 9, pembuka QS 110 — **kandidat 109–110** (§5); sisanya false positive dari kata "despair" | **(b)** |

### 4.3 Reproduksi hitungan "forms a pair" — 18× (P8)

Dihitung ulang independen dari teks lokal (bukan menyalin angka Tim D). Hasil **identik**: 18 baris yang sama persis.

| # | Vol. | Baris txt | Lokasi | Rumusan (disingkat) | Klas. |
|---|---|---|---|---|---|
| 1 | 4 | 3920 | Blok pembuka QS 11 | "this sūrah forms a pair with Sūrah Yūnus" | (a) 10–11 |
| 2 | 4 | 18736 | Badan QS 16 (16:90) | "which forms a pair with the current sūrah" | (a) 16–17 |
| 3 | 4 | 26751 | Blok pembuka QS 19 | "as it forms a pair with it" (Kahf) | (a) 18–19 |
| 4 | 5 | 4106 | Blok pembuka QS 21 | "This sūrah forms a pair with Sūrah Ṭāhā" | (a) 20–21 |
| 5 | 6 | 16564 | Blok pembuka QS 35 | "This sūrah forms a pair with Sūrah Sabā'" | (a) 34–35 |
| 6 | 6 | 22093 | Blok pembuka QS 37 | "This sūrah forms a pair with Sūrah Yāsīn" | (a) 36–37 |
| 7 | 7 | 7911 | Blok pembuka QS 43 | "This sūrah forms a pair with the previous one." | (a) 42–43 |
| 8 | 8 | 5839 | Badan QS 55 (intro Sec. III) | "Sūrah al-Wāqi'ah which forms a pair with the current sūrah" | (a) 55–56 |
| 9 | 8 | 19451 | Blok pembuka QS 68 | "This sūrah forms a pair with Sūrah al-Mulk" | (a) 67–68 |
| 10 | 9 | 6748 | Blok pembuka QS 78 | "This sūrah forms a pair with Sūrah Mursalāt" | (a) 77–78 |
| 11 | 9 | 8683 | Blok pembuka QS 80 | "This sūrah forms a pair with Sūrah Nāzi'āt" | (a) 79–80 |
| 12 | 9 | 14592 | Blok pembuka QS 88 | "This sūrah forms a pair with Sūrah A'lā" | (a) 87–88 |
| 13 | 9 | 16372 | Blok pembuka QS 90 | "This sūrah forms a pair with Sūrah Fajr" | (a) 89–90 |
| 14 | 9 | 17756 | Blok pembuka QS 92 | "This sūrah forms a pair with Sūrah Shams" | (a) 91–92 |
| 15 | 9 | 17875 | Badan QS 92 (Layl) — teologis | "this world also has its counterpart with which it forms a pair" | (c) dunia–akhirat, dikeluarkan |
| 16 | 9 | 18682 | Badan QS 93 | "Sūrah Alam Nashraḥ, which forms a pair with Sūrah Ḍuḥā" | (a) 93–94 |
| 17 | 9 | 18795 | Blok pembuka QS 94 | "along with Sūrah Ḍuḥā, the previous sūrah, forms a pair" | (a) 93–94 |
| 18 | 9 | 22039 | Blok pembuka QS 102 | "Sūrah Takāthur forms a pair with Sūrah Qāri'ah" | (a) 101–102 |

**Rekap: 14 blok pembuka (semua L1: QS 11, 19, 21, 35, 37, 43, 68, 78, 80, 88, 90, 92, 94, 102) + 3 badan (16→17, 93→94, 55→56) + 1 teologis (dunia–akhirat, dikeluarkan) = 18×. COCOK dengan Tim D.**

### 4.4 Audit lengkap "counterpart" — 70× (P11)

Total per volume: V1:1, V2:0, V3:3, V4:5, V5:10, V6:7, V7:7, V8:11, V9:26 = **70**. Semua 70 baris diperiksa; ringkasannya:

| Kategori | Jumlah | Rincian |
|---|---|---|
| Blok pembuka pasangan L1 ("counterpart of Sūrah…", "counterpart of the previous one", "counterpart of the preceding Sūrah…", "dual counterpart") | **27 baris (26 pasangan)** | 6–7, 12–13, 16–17, 18–19, 22–23 ("counterpart of the previous one: Sūrah al-Ḥajj", Vol. 5), 25–26, 27–28, 29–30 ("counterpart of the previous sūrah: al-'Ankabūt", Vol. 6), 31–32, 38–39 ("counterpart of the preceding Sūrah Ṣu'ād", Vol. 6), 44–45 ("counterpart of the previous one with regard to its name…", Vol. 7), 50–51, 52–53, 56–57, 61–62, 69–70, 71–72, 73–74, 75–76, 81–82, 85–86 ("counterpart of the previous one: Sūrah Burūj", Vol. 9), 95–96, 97–98, 103–104, 105–106 (dua baris: "dual counterpart" di pembuka QS 105 + "counterpart of the previous Sūrah Fīl" di pembuka QS 106), 113–114 |
| Badan-teks saksi pasangan L1 (tabel §3) | **12 baris (9 pasangan)** | 6→7 (×2 baris), 10→11, 26→27, 42→43, 50→51, 56→57, 77→78 (×2), 81→82 (×2), 87→88 — satu kalimat saksi dapat terbelah menjadi dua baris "counterpart" (QS 56 hlm. 139: "Ḥadīd, which is the counterpart" + lanjutan) |
| Non-pasangan (doktrin/teologis/kutipan ayat/retoris/suplemen) | **31 baris** | Foreword V1 (1); doktrin/teologis pasangan V4/V5/V6/V7/V9 (1+2+2+3+10 = 18 baris: V4 dunia–akhirat; V5 dunia–akhirat ×2; V6 "each member of a pair complements its counterpart" + dunia–akhirat; V7 dunia–akhirat ×3; V9 doktrin pasangan ×5 + dunia–akhirat ×5 — lihat §4.1); "counterpart of the prayer" (V5); QS 24 suplemen "does not have / does not need a counterpart" (V5, 2 baris); kutipan ayat 7:38 "curse its counterpart" (V5); laki–perempuan (V8); sabar–syukur (V6); panas–teduh (V6); pasangan sifat Allah (V9, 1 baris); "inform their counterparts" = manusia (V8); "counterparts in this world" = bidadari (V8); retoris ellipsis QS 56 (V8) |
| **Total terklasifikasi** | **70** | **nol hit "counterpart" yang menunjuk pasangan di luar L1 42 + kandidat 109–110** |

**Tujuh rumusan bukaan yang luput dari pola Tim D** (karena bukan "counterpart of Sūrah" harfiah) — semuanya pasangan L1, tidak ada yang baru: QS 23 ("counterpart of the previous one: Sūrah al-Ḥajj"), QS 30 ("counterpart of the previous sūrah: al-'Ankabūt"), QS 39 ("counterpart of the preceding Sūrah Ṣu'ād"), QS 45 ("counterpart of the previous one with regard to its name, introductory verses and basic meanings"), QS 86 ("counterpart of the previous one: Sūrah Burūj"), QS 105 ("dual counterpart"), QS 106 ("counterpart of the previous Sūrah Fīl").

### 4.5 Saringan "pair" — 201× (P12)

Total per volume: V1:1, V2:1, V3:12, V4:21, V5:14, V6:51, V7:26, V8:19, V9:56 = **201**. Semua baris yang menyebut surah diperiksa satu per satu (daftar lengkap di §4.1–§4.4 dan laporan Tim D §2.2–§2.3). Sisanya adalah: doktrin pasangan makhluk (QS 36, 39:6, 51:49, 92), "paired-phenomenon of sūrahs" (prakata kelompok, umum), "sūrahs occur in pairs" (QS 39:23, umum), "pair of cherubim" (QS 34, terjemahan ayat), glos kata Arab *zawj* (QS 7, QS 39), "twin ailments" (QS 2), dan kutipan ayat. **Tidak ada satu pun baris "pair" lain yang menunjuk pasangan surah di luar L1 42 + kandidat 109–110.**

---

## 5. Temuan utama — kandidat pasangan baru 109–110

### 5.1 Bukti persis

**Pembuka QS 110 (al-Naṣr), Vol. 9, PDF hlm. 462 = hlm. cetak 1** (halaman pembuka surah; judul *"Sūrah Naṣr"* di kepala halaman, tanpa nomor berjalan — konsisten dengan halaman pertama tiap bagian surah). Verbatim dari halaman tunggal (`pdftotext -layout -f 462 -l 462`, md5 Vol. 9 `dc94c332da8d014c504c12f290c05e12`):

> "It is explained in the exegesis of Sūrah Kāfirūn, the previous sūrah that the sūrah is a declaration of migration and acquittal and in fact a proclamation of war. Now, in Sūrah Naṣr glad tidings are given to the Prophet (sws) that the time is near when divine help shall specially come to his rescue, Makkah shall be conquered and he shall successfully complete the mission on which he had been deputed by the Almighty. […]
>
> I have already referred to the deep relationship which exists between migration, jihād, victory and divine help in the exegesis of Sūrah Kāfirūn. […] Thus whenever Messengers have declared war on their enemies, it is after migration from their people and although during this war they have been put through trials for their own training, the help of God blesses them with a victory no one can dare challenge. The various incidents in the life of Moses (sws) and Muḥammad (sws) bear ample testimony to this.
>
> **It is because of this relationship between migration and victory through divine help that this sūrah, unanimously regarded as Madīnan, was deemed appropriate to pair a Makkan Sūrah.** There are two opinions about the time of revelation of this sūrah. […]"

Kalimat kunci:

> "It is because of this relationship between migration and victory through divine help that this sūrah, unanimously regarded as Madīnan, was deemed appropriate to pair a Makkan Sūrah."

### 5.2 Mengapa klaim dossier §7 kini gugur

Dossier §7 (dan §9, baris 109–110) mencatat: *"109–110 — QS 109 LINK …, QS 110 LINK …. Tidak ada kata 'pair'/'counterpart' di kedua sisi. Diturunkan ke LINK (tetap DRAF sebagai pasangan)."* Dan §9: *"109–110 | TIDAK — tetap DRAF sebagai pasangan; dicatat sebagai LINK | Tidak ada kata pair di kedua sisi."*

**Premis faktual itu salah:** kata "pair" ADA di pembuka QS 110 — bukan di badan tafsir, melainkan di blok pembuka itu sendiri, lokasi kanonik pernyataan pasangan menurut metode §3.2. Penolakan §7 kehilangan dasar faktualnya. Yang tersisa sebagai pertanyaan hanyalah: surah Makki manakah yang dimaksud — karena kalimat itu tidak menyebut nama.

### 5.3 Identifikasi mitra: Kāfirūn (QS 109) — inferensi konteks, dinyatakan jujur

Identifikasi ini **bukan penamaan eksplisit**; ia bertumpu pada empat penanda konteks yang semuanya terdapat dalam pembuka QS 110 itu sendiri:

1. **Satu-satunya surah Makki yang dibahas di pembuka itu adalah Kāfirūn.** Pembuka membuka dengan *"It is explained in the exegesis of Sūrah Kāfirūn, the previous sūrah…"* dan seluruh argumennya adalah Kāfirūn→Naṣr (deklarasi hijrah/berlepas diri → kabar kemenangan). Satu-satunya surah lain yang disebut adalah Fatḥ (QS 48) — Madani, bukan Makki. Jadi "a Makkan Sūrah" di antara surah-surah yang dibicarakan hanya dapat merujuk pada Kāfirūn.
2. **Kata ganti penunjuk "this relationship".** Kalimat kunci diawali *"It is because of this relationship between migration and victory…"* — "this relationship" adalah relasi Kāfirūn–Naṣr yang baru saja diuraikan (hijrah di Kāfirūn, kemenangan di Naṣr). Pasangan itu dipasangkan *karena* relasi tersebut.
3. **Engsel Kelompok VII.** Prakata Kel. VII (Vol. 8, hlm. 399) menyatakan 43 surah Makki berakhir di Kāfirūn dan surah Madani dimulai dari Naṣr; prinsip kelompok adalah "Makkan precede the Madīnan ones" dan "the latter is related to the former as a branch is related to its stem". Pasangan 109–110 adalah engsel Makki→Madani kelompok itu — persis posisi tempat Islahi menempatkan pasangan Makki–Madani lain (mis. 56–57: Makki→Madani).
4. **Komplementaritas yang dapat diperiksa (premis → pemenuhan).** QS 109 = deklarasi berlepas diri dan pemisahan (hijrah); QS 110 = kabar pertolongan dan kemenangan (penaklukan Makkah) yang dijanjikan sesudah pemisahan itu. Ini jenis komplementaritas ke-6 Mir (premis vs kesimpulan) dan pola singkat→pemenuhan yang sama dengan pasangan L1 lain (mis. 21–22: isyarat → putusan tegas; 61–62: peringatan → seruan).

**Pembanding sekunder (bukan bukti):** Mir mencantumkan 109–110 sebagai pasangan eksplisit (tokoh-farahi-islahi.md §B4, rujukan Urdu 8:615). Konvergensi sekunder ini tidak membuktikan apa pun sendiri, tetapi meniadakan keberatan "tidak ada yang pernah membaca 109–110 sebagai pasangan".

**Cek sisi QS 109 (balasan):** pembuka QS 109 tidak menyebut QS 110 sebagai pasangan (QS 109 tetap LINK menurut dossier). Ketidakbalasan ini **tidak melemahkan** menurut metode lab (§3.3 butir 2: ketiadaan pernyataan di sisi surah pertama tidak melemahkan pasangan bila sisi kedua menyatakannya — preseden: QS 42 NONE + QS 43 PAIR → 42–43 terkonfirmasi).

**Cek sisi QS 111 (alternatif yang disingkirkan):** apakah "a Makkan Sūrah" mungkin Lahab (QS 111, surah berikut)? Tidak: (i) Lahab tidak dibahas sama sekali di pembuka Naṣr; (ii) pembuka Lahab sendiri membingkai relasinya lewat kutipan Farahi sebagai "three succeeding sūrahs were appended to this sūrah [Naṣr]" — *appended*, bukan *paired* — dan dossier §6 mencatat 111–112 sebagai LINK lemah lewat kutipan Farahi; (iii) isi Lahab (kebinasaan Abū Lahab) tidak menyambung benang hijrah→kemenangan yang menjadi alasan pemasangan dalam kalimat kunci.

### 5.4 Preseden metode: mitra tak bernama sudah pernah diterima

- **QS 43** (blok pembuka, Vol. 7, hlm. 169): *"This sūrah forms a pair with the previous one."* — mitra tidak disebut namanya; diidentifikasi lewat kedekatan (QS 42). Diterima sebagai pasangan L1 42–43.
- **QS 94** (blok pembuka): *"along with Sūrah Ḍuḥā, the previous sūrah, forms a pair"* — mitra disebut lewat deskripsi, bukan sebagai objek formula.
- Perbedaan kasus 109–110 dengan QS 43 hanyalah derajat inferensi: QS 43 memakai "the previous one" (kedekatan mutlak), QS 110 memakai "a Makkan Sūrah" + konteks wacana (kedekatan tematik + satu-satunya kandidat Makki yang dibahas). Perbedaan ini nyata dan dicatat sebagai caveat — tetapi sejenis, bukan sebeda jenis.

---

## 6. Dua pembacaan

### 6a. Pembacaan terima — 109–110 adalah pasangan ke-43; L1 42 → 43

**Bukti yang mendukung:**
1. **Huruf §3.2 terpenuhi.** Kriteria PAIR-EKSPLISIT dossier mensyaratkan kata "pair"/"counterpart"/"forms a pair" di blok pembuka salah satu surah pasangan — kata "pair" ada di blok pembuka QS 110, tentang pemasangan surah itu sendiri.
2. **Dasar penolakan §7 gugur.** Penolakan itu bersandar pada premis faktual yang kini terbukti salah ("tidak ada kata pair di kedua sisi").
3. **Identifikasi mitra tertutup oleh konteks.** Hanya Kāfirūn yang memenuhi deskripsi "a Makkan Sūrah" di antara surah yang dibahas pembuka itu; benang hijrah→kemenangan dan engsel Kel. VII menutup alternatif lain (§5.3).
4. **Preseden mitra tak bernama (QS 43).** Lab sudah menerima identifikasi mitra lewat kedekatan tanpa penamaan eksplisit.
5. **Konvergensi sekunder.** Mir mencantumkan 109–110 eksplisit (Urdu 8:615) — independen dari pembacaan Tim C.

**Keberatan terhadap 6a (jujur dicatat):**
1. **Mitra tidak dinamai.** Ini satu-satunya pasangan L1 yang identifikasinya bertumpu pada inferensi wacana, bukan penamaan atau kata ganti kedekatan ("the previous one"). Bila naskah Urdu ternyata menamai surah lain (atau memakai istilah yang tidak berpadanan dengan "pair"), identifikasi ini runtuh.
2. **Tidak ada kata "counterpart", tidak ada klausa singkat→rinci.** Kalimat kunci berfungsi menjelaskan penempatan (mengapa surah Madani ini dipasangkan di sini), bukan menyatakan taksonomi di bagian "Central Theme / Relationship" dengan formula kanonik.
3. **Tidak ada balasan dari QS 109.** Berbeda dengan kebanyakan pasangan yang dua-sisi atau setidaknya dinyatakan dari sisi kedua dengan nama.
4. **Kaveat terjemahan tetap berlaku.** Korespondensi istilah Urdu dengan "pair" tetap DRAF (§9A 34 catatan a) — berlaku untuk semua pasangan, termasuk yang ini.

**Konsekuensi bila 6a diterima:** L1 42 → **43 pasangan**; QS 109 LINK → **P** (dengan QS 110); QS 110 LINK → **P** (dengan QS 109); QS 111 tetap LINK; neraca vs Mir menjadi primer = Mir + {56–57} + {55–56} + {109–110} = **43 — dua lebih banyak dari Mir** (dossier §9 diamendemen); hero/hijau/DRAF/SEBAGIAN tidak berubah (lapisan pasangan bukan model). Dossier §7 baris 109–110 dan §9 dikoreksi; §5 Kel. VII ditambah baris 109–110; §3.3 butir 1 ditambah QS 110 sebagai pernyataan pasangan dari sisi surah kedua dengan mitra inferensial.

### 6b. Pembacaan tahan — kalimat dicatat, 109–110 tetap LINK (DRAF sebagai pasangan)

**Bukti yang mendukung:**
1. **Ambang penamaan.** Semua 42 pasangan L1 menamai mitranya secara eksplisit atau lewat kata ganti kedekatan yang tak ambigu. Menerima mitra inferensial menurunkan ambang itu untuk pertama kalinya.
2. **Fungsi kalimat.** "was deemed appropriate to pair" adalah penjelasan susunan (arrangement), bukan pernyataan "X is the counterpart/pair of Y" — lebih dekat ke prinsip kelompok Makki→Madani daripada ke taksonomi pasangan.
3. **Kehati-hatian terhadap naskah Urdu.** Karena korespondensi Urdu tetap DRAF, satu kalimat verba-pasif ("was deemed appropriate to pair") adalah dasar yang tipis untuk menambah pasangan ke-43 sebelum naskah Urdu 8:615 diperiksa.

**Keberatan terhadap 6b (jujur dicatat):**
1. **Menolak huruf §3.2.** Kriteria tertulis hanya menuntut kata "pair" di blok pembuka — dan kata itu ada. Menolaknya berarti menambahkan syarat tak tertulis (penamaan eksplisit) secara retroaktif.
2. **Mengulang kesalahan §7 dalam bentuk baru.** §7 menolak karena "tidak ada kata pair" (salah); 6b menolak karena "kata pair-nya tidak cukup eksplisit" — pergeseran alasan setelah premis pertama gugur.
3. **Inkonsistensi dengan QS 43.** QS 43 diterima tanpa penamaan mitra; menolak QS 110 membutuhkan pembedaan antara "the previous one" dan "a Makkan Sūrah + konteks" yang tidak terdapat dalam teks Islahi mana pun.

**Konsekuensi bila 6b diterima:** L1 tetap 42 pasangan; QS 109 dan QS 110 tetap LINK; yang berubah hanyalah dossier: §7/§9 dikoreksi (klaim "tidak ada kata pair" dicabut dan diganti pencatatan kalimat QS 110 sebagai **indikasi-pair DRAF** dengan alasan eksplisit), dan §3.3 mendapat catatan bahwa ambang penamaan eksplisit dipertahankan. Hero dan semua angka tidak berubah.

---

## 7. Rekomendasi Tim C dan putusan finalitas

**REKOMENDASIKAN PEMBACAAN 6a — TERIMA 109–110 sebagai pasangan ke-43 (DIUSULKAN TERVALIDASI, atribusi), L1 42 → 43.**

**Alasan penentu (tiga, berurutan):**
1. **Huruf metode terpenuhi dan dasar penolakan lama gugur.** §3.2 menuntut kata "pair" di blok pembuka — kata itu ada, di lokasi kanonik. Satu-satunya alasan dossier menolak 109–110 adalah premis faktual yang kini terbukti salah. Disiplin lab adalah mengikuti apa yang dikatakan sumber primer, bukan mempertahankan taksonomi dengan alasan yang sudah gugur.
2. **Identifikasi mitra tertutup, bukan terbuka.** Ini bukan tebakan di antara banyak kandidat: hanya Kāfirūn yang memenuhi deskripsi itu di dalam pembuka tersebut, benang wacananya tunggal (hijrah→kemenangan), dan engsel Kel. VII menutup alternatif. Preseden QS 43 menunjukkan lab sudah menerima identifikasi mitra tanpa penamaan; perbedaan derajat inferensi di sini kecil dan dicatat eksplisit sebagai caveat, bukan disembunyikan.
3. **Konvergensi independen.** Mir — yang disusun tanpa kaitan dengan sapu ini — mencantumkan 109–110 sebagai pasangan eksplisit dengan rujukan Urdu 8:615. Dua jalur independen (primer Inggris + sekunder Mir) menunjuk pasangan yang sama; menolak keduanya menuntut penjelasan mengapa keduanya keliru, dan tidak ada penjelasan semacam itu di dalam teks.

**Caveat yang melekat pada rekomendasi ini (dicatat, bukan alasan menolak):** mitra diidentifikasi lewat konteks, bukan penamaan eksplisit — ini perluasan ambang pertama dalam hal identifikasi mitra (bukan dalam hal lokasi saksi, seperti 55–56); tidak ada kata "counterpart" dan tidak ada klausa singkat→rinci; QS 109 tidak membalas; korespondensi Urdu tetap DRAF; pemeriksaan naskah Urdu 8:615 tetap disarankan sebagai penguat (bukan prasyarat — preseden §9A 232 menerima atribusi Urdu tanpa verifikasi visual penuh). Bila pengguna menilai ambang penamaan lebih berat daripada tiga alasan di atas, pembacaan 6b tetap tersedia sebagai putusan alternatif — draf §8 memuat kalimat fallback-nya.

**Putusan finalitas:** daftar 42 pasangan **TIDAK final** terhadap pola-pola yang disapu (P1–P17) — tepat satu kandidat baru ditemukan (109–110). Terhadap pola-pola yang disapu, daftar yang final adalah **43 pasangan** (42 + 109–110), dengan catatan: finalitas ini tidak mencakup pola bahasa yang belum disapu (§2.3 butir 1) dan tidak mencakup naskah Urdu. Dua saksi badan-teks baru (10→11, 34→35) tidak mengubah daftar — keduanya penguat pasangan yang sudah tercatat.

---

## 8. Draf butir §9A 236 (nomor sesuai brief; label Tim C)

> **§9A 236. Pasangan Islahi baru 109–110 dari kata "pair" di pembuka QS 110 — TERVALIDASI (atribusi), L1 42 → 43 pasangan (DIAJUKAN 2026-12-08; Gelombang 12 Tim C — menunggu putusan pengguna).** Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem), Vol. 9 — pembuka Sūrah al-Naṣr (PDF hlm. 462 = hlm. cetak 1), dibaca penuh 2026-12-08 dari PDF lokal (md5 `dc94c332da8d014c504c12f290c05e12`): *"It is because of this relationship between migration and victory through divine help that this sūrah, unanimously regarded as Madīnan, was deemed appropriate to pair a Makkan Sūrah."* (Konteks: pembuka membingkai Naṣr sebagai sekuel Kāfirūn — Kāfirūn = deklarasi hijrah/berlepas diri dan proklamasi perang; Naṣr = kabar pertolongan dan kemenangan, penaklukan Makkah — pola premis→pemenuhan; engsel Kel. VII: Kāfirūn surah Makki terakhir, Naṣr surah Madani pertama.) **Koreksi dossier:** klaim §7/§9 ("Tidak ada kata 'pair'/'counterpart' di kedua sisi", "Tidak ada kata pair di kedua sisi") **terbukti salah** — kata "pair" ada di blok pembuka QS 110; dasar penolakan 109–110 sebagai pasangan eksplisit gugur. **Identifikasi mitra (inferensi konteks, dinyatakan jujur):** mitra tidak disebut namanya dalam kalimat itu; Kāfirūn (QS 109) adalah satu-satunya surah Makki yang dibahas di pembuka itu (satu-satunya surah lain yang disebut adalah Fatḥ, QS 48, Madani) dan satu-satunya yang disambung benang "this relationship" (hijrah→kemenangan). Alternatif Lahab (QS 111) disingkirkan: tidak dibahas di pembuka Naṣr, dan pembuka Lahab sendiri membingkai relasinya sebagai "appended", bukan "paired". **Preseden metode:** QS 43 diterima sebagai pasangan tanpa menamai mitra (*"forms a pair with the previous one"*, Vol. 7, hlm. 169); §3.3 butir 2 (ketiadaan pernyataan di sisi surah pertama tidak melemahkan pasangan). **Pembanding sekunder:** Mir mencantumkan 109–110 sebagai pasangan eksplisit (Urdu 8:615; tokoh-farahi-islahi.md §B4). **Sapu non-formula ronde ini (pola "its counterpart", "paired with", "pair of sūrahs", "counterpart" 70×, "pair" 201×, "succeeding sūrah", "form(s) a pair", "dual counterpart", "pair a", "occurs as the pair of" — 9 volume, §2.2):** "paired with" 0×; "forms a pair" 18× direproduksi persis (14 bukaan + 3 badan + 1 teologis); saksi badan-teks rujukan-ke-depan kini 16 (baru: QS 10→11, Vol. 4, PDF hlm. 55 = cetak 51, badan 10:74 — kalimat terpotong di lapis teks setelah "of", penguat; QS 34→35, Vol. 6, PDF hlm. 228 = cetak 11, badan 34:8–9, varian formula "occurs as the pair of this sūrah", penguat); tidak ada kandidat baru lain dan nol pemakaian longgar. **Perubahan L1:** daftar eksplisit §9A 34 menjadi **43 pasangan** (tambah 109–110); QS 109 LINK → **P** (dengan QS 110); QS 110 LINK → **P** (dengan QS 109); QS 111 tetap LINK. **Neraca vs Mir:** primer = Mir + {56–57} + {55–56} + {109–110} = **43 pasangan — dua lebih banyak dari Mir** (dossier §9 diamendemen). **Caveat:** mitra diidentifikasi lewat konteks, bukan penamaan eksplisit — perluasan ambang pertama dalam hal identifikasi mitra; tidak ada kata "counterpart" dan tidak ada klausa singkat→rinci; QS 109 tidak membalas; korespondensi istilah Urdu dengan "pair" tetap DRAF (§9A 34 catatan a); pemeriksaan naskah Urdu 8:615 disarankan sebagai penguat, bukan prasyarat. **Tidak berubah:** hero 204, hijau 139, DRAF 63, SEBAGIAN 2 (lapisan pasangan bukan model); tidak ada model yang berubah. **Penerapan (oleh koordinator setelah persetujuan):** amendemen dossier §5 Kel. VII (tambah baris 109–110), §6 baris QS 109/110 (LINK→P), §7 baris 109–110 (koreksi klaim + pencatatan kalimat), §9 (42→43, neraca vs Mir), §3.3 butir 1 (tambah QS 110) dan butir 3 (saksi badan-teks 14→16, tambah 10→11 dan 34→35); pembaruan lapisan pasangan prototipe (QS 109/110 LINK→P); verifikasi: frasa "42 pasangan eksplisit" 0× pada baris-baris yang diamendemen, "43 pasangan" 1× per lokasi; `node --check` lolos. **Bila pengguna memilih pembacaan tahan (6b):** butir ini diganti dengan catatan dossier bahwa kalimat pembuka QS 110 dicatat sebagai indikasi-pair **DRAF** (alasan: mitra tidak dinamai; fungsi kalimat adalah penjelasan susunan; ambang penamaan eksplisit dipertahankan), klaim lama "tidak ada kata pair" tetap dicabut sebagai salah faktual, L1 tetap 42 pasangan, dan inkonsistensi dengan preseden QS 43 dicatat eksplisit sebagai keterbatasan yang diterima.

---

## 9. Yang TIDAK dilakukan (sesuai brief)

- Tidak ada edit prototipe (artifact tidak disentuh); tidak ada edit dossier `ekstraksi-islahi-pair-list.md` (semua usulan redaksi hanya teks proposal di laporan ini); tidak ada edit `standar-korpus.md`; tanpa push GitHub; tanpa email; tanpa Agent37/OpenClaw; tanpa Gemini; tanpa ILL/PTIQ; tanpa portal; tanpa main chat; tanpa pembelian.
- Tidak ada perubahan status apa pun: L1 (42 pasangan), QS 109/110 (LINK), QS 111 (LINK), dan semua angka (hero 204, hijau 139, DRAF 63) tidak berubah oleh laporan ini — perubahan hanya terjadi bila pengguna menyetujui draf §8.
- Tidak ada kutipan ayat Arab dari luar Tanzil (tidak ada ayat Arab yang dikutip dalam laporan ini; kata Arab pada kutipan QS 35:41 tidak dikutip ulang — isinya dirujuk lewat terjemahan Inggris yang tercetak).
- Berkas teks penuh hasil sapu (`/tmp/gel12-timC/vol*.txt`, `/tmp/gel12-timC/vol*_p*.txt`) adalah scratch di `/tmp`, bukan artefak lab; tidak diserahkan.

## Lampiran — perintah verifikasi (aman terhadap exit code)

```bash
# md5 (semua 9 volume — lihat §2.1)
md5sum ~/workspace/goals/qur-an-corpus-lab/hidden_files/islahi-pdfs/_vol_*.pdf

# ekstraksi (sekali, ke /tmp)
pdftotext -layout <volN>.pdf /tmp/gel12-timC/volN.txt

# reproduksi "forms a pair" 18x
for i in 1 2 3 4 5 6 7 8 9; do grep -c "forms a pair" /tmp/gel12-timC/vol${i}.txt || true; done
# → vol1:0 vol2:0 vol3:0 vol4:3 vol5:1 vol6:2 vol7:1 vol8:2 vol9:9 (= 18)

# "paired with" 0x
for i in 1 2 3 4 5 6 7 8 9; do grep -ci "paired with" /tmp/gel12-timC/vol${i}.txt || true; done
# → 0 di semua volume

# "counterpart" 70x
for i in 1 2 3 4 5 6 7 8 9; do grep -ci "counterpart" /tmp/gel12-timC/vol${i}.txt || true; done
# → vol1:1 vol2:0 vol3:3 vol4:5 vol5:10 vol6:7 vol7:7 vol8:11 vol9:26 (= 70)

# "its counterpart" 17x
for i in 1 2 3 4 5 6 7 8 9; do grep -ci "its counterpart" /tmp/gel12-timC/vol${i}.txt || true; done
# → vol1:1 vol2:0 vol3:1 vol4:1 vol5:2 vol6:2 vol7:2 vol8:1 vol9:7 (= 17)

# tiga kutipan kunci (halaman tunggal)
pdftotext -layout -f 462 -l 462 <vol9> /tmp/p462.txt; grep -c "pair a Makkan" /tmp/p462.txt || true   # → 1
pdftotext -layout -f 228 -l 228 <vol6> /tmp/p228.txt; grep -c "pair of this s" /tmp/p228.txt || true  # → 1
pdftotext -layout -f 55 -l 56 <vol4> /tmp/p55.txt; grep -c "counterpart of" /tmp/p55.txt || true     # → 1
```
