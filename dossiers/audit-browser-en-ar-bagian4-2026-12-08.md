# Audit browser EN/AR + tangkapan literal Bagian 4 — Lab Geometri Al-Qur'an

**Tanggal:** 2026-12-08 (PST) · **Metode:** pass agen-browser (cloud 1, jendela 1920×1000) pada tautan publik prototipe
`https://muse.ai/s/prototipe-geometri-al-qur-an-cxz6oxn5xlbpaxc/3X1orUfYQRwP69fH2g_Q3GN3Oj5SNay8IXifvsQNm5s`
**Hasil:** audit visual EN/AR (desktop) + teks literal Bagian 4 TERTANGKAP — menutup utang 8 kegagalan sebelumnya. Hanya membaca; tidak ada yang diubah di halaman, tidak ada tombol lain yang diklik selain pemilih bahasa, tidak ada formulir yang diisi.

## 0. Ringkasan

- **Bagian 4 tertangkap verbatim (pertama kali):** #valSummary ID "143/204 TERVALIDASI" | "2 SEBAGIAN" | "59 DRAF"; EN "143/204 VALIDATED" | "2 PARTIAL" | "59 DRAFT"; AR "143/204 موثّق" | "2 جزئي" | "59 مسودة". Tabel #valTableBody 204 baris, terverifikasi dari hitungan sel status: TERVALIDASI penuh 50 + TERVALIDASI (atribusi) 93 = 143; SEBAGIAN 2; DRAF 59; 50+93+59+2 = 204.
- **Kelompok backlog DRAF (live, dari render):** populer 50 / primer akademik belum dibaca penuh 7 / pusat diperselisihkan 2. Ini keluaran fungsi `draftReason()` — BUKAN pengelompokan substantif persiapan Gelombang 14 (pop 49 / unread 7 / disp 3; `kawthar` secara isi DISPUTED tetapi fungsi memberinya `pop`).
- **Audit EN/AR desktop:** 10 simpul peta TIDAK terpotong di EN maupun AR desktop (lebih baik dari ID, bukan lebih parah). RTL AR terkonfirmasi (langbar pindah ke kiri atas, rantai Bagian 3 dibalik menjadi ←). Angka hero konsisten digit Barat di ketiga bahasa ("6,236" EN/AR, "6.236" ID). Sisa tak terterjemah masih ada di EN dan AR (lihat §2/§3).
- **Tidak terverifikasi:** mobile (≤600px) — jendela browser berukuran tetap 1920×1000 tanpa emulasi perangkat, sehingga hero mobile rata kiri, posisi langbar mobile, dan pemotongan simpul di mobile EN/AR TIDAK terverifikasi. Semua temuan audit ini adalah desktop.

## 1. Bagian 4 — Lapis validasi (#validasi)

Diambil langsung dari #valSummary dan #valTableBody (tampilan auto DOM + screenshot ID/EN/AR). Tampilan teks ber-query mengembalikan "no text content" untuk iframe ini, jadi tangkapan memakai DOM/screenshot.

### 1.1 Ringkasan hitungan (#valSummary, verbatim)

- ID — judul "Ringkasan hitungan status pemetaan": "143/204 TERVALIDASI" | "2 SEBAGIAN" | "59 DRAF". Catatan: "Hitungan dihitung otomatis dari status pemetaan (mapStatus) tiap model — sumber yang sama dengan tabel di bawah".
- EN — "Mapping-status count summary": "143/204 VALIDATED" | "2 PARTIAL" | "59 DRAFT".
- AR — "ملخص عدّ حالات التخطيط": "143/204 موثّق" | "2 جزئي" | "59 مسودة".

### 1.2 Tabel (#valTableBody)

204 baris model. Rincian SEBAGIAN: An-Nur (24) "SEBAGIAN (6/8 segmen)" dan Al-Mu'minun (23) "SEBAGIAN (5/8 segmen)".

Contoh baris (ID, verbatim, kolom Model | Status | Sumber):

- "Al-Fatihah (1) | Pemetaan: TERVALIDASI | Farrin (2014), Structure and Qur'anic Interpretation, Bab 1 — dua cincin kecil + pusat..."
- "Ayat Kursi (2:255) | Pemetaan: TERVALIDASI | Azayez (2013) — skema segmen sembilan a–e–a' untuk ayat 2:255..."
- "Al-Kahf (18) | Pemetaan: DRAF | Heavenly Order — heavenlyorder.app/surah/18 (DRAF — aplikasi non-peer-review...)"
- "An-Nur (24) | Pemetaan: SEBAGIAN (6/8 segmen) | Struktur linear surah (bukan cincin untuk seluruh surah)..."
- "Al-Mu'minun (23) | Pemetaan: SEBAGIAN (5/8 segmen) | Robinson (2000), 'The Structure and Interpretation of Sūrat al-Mu'minūn'..."
- "Maryam (19) — MODEL UTAMA Neuwirth (DRAF) | Pemetaan: DRAF | Neuwirth 1981/2007, melalui reproduksi Tottoli 2011 (JQS 13.1: 27–29...)"

Catatan: sel sumber di #valTableBody terpotong di tampilan DOM (diakhiri "…"), jadi kutipan sumber di atas hanya sampai batas yang terlihat; nama model dan statusnya lengkap dan terverifikasi lewat hitungan.

### 1.3 Backlog DRAF (ID, verbatim dari screenshot — daftar di DOM terpotong per baris, tetapi screenshot menampilkan penuh; tiap entri dihitung ulang)

**1) "Sumber populer (Heavenly Order, AyahGuide, QuranClub) — non-peer-review" — 50 DRAF:**

Al-Kahf (18); Maryam (19) — cincin Heavenly Order; Maryam (19) — cincin Zakaria HO; Maryam (19) — cincin Yahya HO; Al-Qasas (28); Al-Ahzab (33) — Skema 1 N–V (varian DRAF); Al-Ahzab (33) — varian W–AK (DRAF); Al-Ahzab (33) — sub-model Micro Ring "The Battle" 9–27, pusat 21 (DRAF); Al-Ahzab (33) — sub-model Micro Mirror "Prophet's Family" 53–59, tanpa pusat (DRAF); Al-Qalam (68) — varian AyahGuide (DRAF); Al-Ma'arij (70) — struktur linear 4 tahap (DRAF); Al-Ma'arij (70) — cermin Heavenly Order A–E/E′–A′, tanpa pusat (DRAF); Nuh (71) — cincin AyahGuide (DRAF); Nuh (71) — cermin Heavenly Order (DRAF); Al-Jinn (72) — cincin PARSIAL AyahGuide (DRAF); Al-Muzzammil (73) — cincin Heavenly Order (DRAF); Al-Qiyamah (75) — cermin Heavenly Order (DRAF); Al-Hadid (57) — MODEL UTAMA Struktur 1 A–C–A′, pusat 16–17 (DRAF); Al-Hadid (57) — varian Struktur 2 D–F, pusat 12–15 (DRAF); Al-Hadid (57) — varian Struktur 3 H–J, pasangan pusat 12–15 ↔ 16–20 (DRAF); Al-Hadid (57) — mini-ring 57:1–6, pusat 4a (DRAF); Al-Insan (76) — cincin Heavenly Order (DRAF); Ad-Dukhan (44) — cincin AyahGuide (DRAF); Saba' (34) — cincin AyahGuide (DRAF); Al-Buruj (85) — varian AyahGuide (DRAF); Al-Buruj (85) — cermin Heavenly Order A–J, tanpa pusat (DRAF); Al-Buruj (85) — Thematic Summary Heavenly Order, dua pusat 12 dan 13 (DRAF); An-Naba' (78) — cincin Heavenly Order (DRAF); 'Abasa (80) — cincin Heavenly Order (DRAF); Quraisy (106) — Heavenly Order (DRAF); Al-Ma'un (107) — paralel Heavenly Order (DRAF); Al-Kawthar (108) — Heavenly Order (DRAF); Al-Kafirun (109) — cermin Heavenly Order (DRAF); An-Nasr (110) — Heavenly Order (DRAF); Al-Lahab (111) — Heavenly Order (DRAF); As-Saff (61) — cincin AyahGuide (DRAF); As-Saff (61) — varian Heavenly Order/Kiradoh (DRAF); Al-Mursalat (77) — cincin AyahGuide (MODEL UTAMA, DRAF); Al-Mursalat (77) — paralel Heavenly Order (DRAF); As-Sajdah (32) — cincin AyahGuide (DRAF); Al-'Adiyat (100) — varian cincin Heavenly Order (DRAF); At-Takasur (102) — varian cincin Heavenly Order (DRAF); Al-'Asr (103) — varian cincin tingkat klausa Heavenly Order (DRAF); Al-Humazah (104) — varian Heavenly Order (DRAF); Al-Fil (105) — cincin Heavenly Order (DRAF); Al-Fil + Quraisy (105–106) — cincin lintas-surah Heavenly Order (DRAF); Al-Ikhlas (112) — MODEL UTAMA Varian 2, cincin lima pernyataan (Omer Abid + QuranClub) (DRAF); Al-Ikhlas (112) — Varian 1 (Heavenly Order) (DRAF); Al-Falaq (113) — MODEL UTAMA, cincin QuranClub (DRAF); Al-Falaq (113) — varian Heavenly Order, pusat ay. 2 (DRAF). Total terhitung 50.

**2) "Primer akademik belum dibaca penuh" — 7 DRAF:**

Maryam (19) — MODEL UTAMA Neuwirth (DRAF); Maryam (19) — varian Cuypers & Zahniser 2024 (DRAF); Al-Haqqah (69) — Cuypers 2024 (DRAF); Al-Muddaththir (74) — Cuypers dkk. 2014 (DRAF); Ash-Shams (91) — Cuypers (DRAF, rincian buku tertahan); Al-Mursalat (77) — varian tesis UIN Sunan Kalijaga 2025 (DRAF); Al-Ikhlas (112) — varian Cuypers 2004, paralel 1–2 // 3–4 (DRAF).

**3) "Pusat diperselisihkan (DISPUTED)" — 2 DRAF:**

"Al-Mulk (67) · Az-Zalzalah (99) — Heavenly Order (DRAF, pusat DIPERSELISIHKAN)".

Judul kelompok EN: "Popular sources (Heavenly Order, AyahGuide, QuranClub) — non-peer-review" / "Academic primers not yet read in full" / "Centre disputed (DISPUTED)". AR: "مصدر شعبي (Heavenly Order، AyahGuide، QuranClub) — غير محكّم" / "مصدر أكاديمي أولي لم يُقرأ كاملًا بعد" / "المركز متنازع فيه (DISPUTED)". Nama modelnya sama (tetap Indonesia) di EN dan AR.

### 1.4 Temuan tambahan — ketidakkonsistenan label nama-vs-status

- "Al-Qalam (68) — MODEL UTAMA SRA (DRAF; atribusi TERVALIDASI)" berstatus "Pemetaan: TERVALIDASI" — namanya menyebut DRAF (skema) sementara kolom statusnya TERVALIDASI (pemetaan). Perlu dilihat: apakah ini inkonsistensi tampilan atau penamaan yang memang membedakan skema vs atribusi.
- "Al-Haqqah (69) — Cuypers 2024 (DRAF)" berdampingan dengan "Al-Haqqah (69) — Cuypers 2024 (TERVALIDASI)" — dua model berbeda (satu DRAF, satu tervalidasi), sesuai desain; bukan cacat.

## 2. Audit visual — English (desktop)

- Langbar tetap di kanan atas, urutan Indonesia | English | العربية; tombol "English" bertekanan (emas). Arah teks LTR.
- Hero: judul "The Geometry of the Qur'an: Textual Symmetry & a Map of the 114 Surahs" rata kiri; paragraf hero rata justify di desktop (tepi kanan lurus, ada pemenggalan "hexago-nal") — sesuai perbaikan (justify dipertahankan di desktop ≥601px; rata kiri hanya ≤600px). Caption hero memakai "↔": "Ring composition: mirror pairs A↔A′, B↔B′, C↔C′ around a single central pivot." Panah rantai tetap "→" (LTR) di Bagian 3, contoh "80→81→82→83→84→85→86", "closing → opening", "introduction → parts → conclusion".
- Angka hero digit Barat, sama seperti ID/AR: "204", "19 × 6 = 114", "6,236".
- 10 simpul peta TIDAK terpotong di EN desktop. Peta Pikiran: Islahi "Islahi — Tadabbur / (Saleem trans.) / 7 groups & ʿamud / frame VALIDATED"; Tanasuq "Al-Suyuti · / Tanasuq al-Durar / links between surahs / 114 in sequence"; Marasid "Al-Suyuti · / Marasid al-Matali' / a surah's opening ↔ / closing frame" (4 baris, muat). Peta Konsep: caption "Appendix C · QS 50–56" utuh dan terpusat; Qaf (50) "Allah nearer than the jugular vein / — recording, death & judgement" (2 baris, utuh — padanan ID 3 baris).
- Sisa tak terterjemah di EN: nama aksesibel tombol Islahi masih "(terj. Inggris Saleem)"; nama model di tabel dan paragraf changelog "204" sebagian besar tetap bahasa Indonesia.

## 3. Audit visual — Arab (desktop)

- RTL terkonfirmasi: langbar PINDAH ke kiri atas, urutan (dari kiri) العربية (emas, bertekanan) | English | Indonesia; judul "هندسة القرآن: تناظر النص وخريطة السور الـ114" rata kanan; diagram cincin pindah ke kiri, teks ke kanan; paragraf hero rata kanan. Judul memakai "الـ114" di baris kedua.
- Angka hero tetap digit Barat, sama seperti EN: "204", "19 × 6 = 114", "6,236" (bukan angka Arab-Indik) — sesuai lokal ar-EG-u-nu-latn yang dipakai halaman.
- Panah: caption hero tetap "↔" ("التركيب الحلقي: أزواج مرآتية A↔A′ وB↔B′ وC↔C′ تحيط بمحور واحد في الوسط."), tetapi rantai di Bagian 3 DIBALIK menjadi "←", contoh "80←81←82←83←84←85←86", "1 ← 2 ← 3", "الخاتمة ← الافتتاح", "مقدمة ← أجزاء ← خاتمة" — sesuai RTL.
- 10 simpul peta TIDAK terpotong di AR desktop. Peta Pikiran tercermin (Islahi pindah ke kiri): Islahi "الإصلاحي — تدبر / (ترجمة سليم) / 7 مجموعات والعمود / الإطار موثّق"; Tanasuq "السيوطي · / تناسق الدرر / روابط بين السور · / 114 سورة متتابعة"; Marasid "السيوطي · / مراصد المطالع / إطار افتتاح السورة ↔ / خاتمتها" (4 baris, muat). Peta Konsep TIDAK tercermin urutannya (Qaf tetap paling kiri): caption "الملحق C · سور 50–56" utuh; Qaf (50) "الله أقرب من حبل الوريد — التسجيل / والموت والقضاء" (2 baris, utuh).
- Catatan AR: ekstraksi teks DOM merapatkan spasi pada paragraf hero ("القرآنبناءً ذا نمطفي"), tetapi screenshot menunjukkan spasi normal — itu artefak ekstraksi, bukan tampilan. Terjemahan hero berbunyi "وككلها/وكلاهما نموذج استكشافي". Banyak teks tetap Indonesia/Inggris di AR: nama model, paragraf changelog "204", dan terjemahan Fatihah di bawah pivot tetap "Hanya kepada Engkaulah kami menyembah dan hanya kepada Engkaulah kami memohon pertolongan."

## 4. Yang tidak berhasil ditangkap

- Mobile (≤600px) tidak dapat diperiksa: jendela browser berukuran tetap 1920×1000 tanpa alat pengubah ukuran viewport/emulasi perangkat — hero mobile rata kiri vs justify di desktop, posisi langbar mobile, dan pemotongan 10 simpul di mobile EN/AR TIDAK terverifikasi. Semua temuan di atas adalah desktop.
- Simpul Peta Pikiran/Peta Konsep mode ID tidak diambil ulang tangkapan layarnya dalam sesi ini; perbandingan EN/AR memakai deskripsi pemotongan ID dari penugasan sebagai dasar.
- Sel sumber di #valTableBody terpotong di tampilan DOM (diakhiri "…"); nama model dan statusnya lengkap dan terverifikasi lewat hitungan.

## 5. Utang tampilan yang tersisa

- Verifikasi mobile (hero rata kiri ≤600px, langbar, simpul peta EN/AR) — butuh perangkat/emulasi dengan viewport kecil.
- Sisa tak terterjemah EN/AR (nama model, changelog, terjemahan Fatihah di AR, nama aksesibel tombol Islahi di EN) — cakupan penerjemahan, bukan cacat render.
- Peta Konsep tidak tercermin urutannya di AR (Qaf tetap paling kiri) sementara Peta Pikiran tercermin — observasi, belum diputuskan apakah cacat.
- Label nama-vs-status `qalam` (§1.4) — perlu dilihat.
