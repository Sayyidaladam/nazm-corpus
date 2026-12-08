# Sumber Terjemahan Per-Ayat — Gelombang 10, Tim A

**Tanggal:** 2026-12-02 · **Status: proposal-only** (tidak ada edit prototipe, tanpa push GitHub, tanpa email, tanpa Agent37, tanpa butir §9A — penomoran di tangan koordinator sintesis).
**Workspace:** `~/workspace/goals/qur-an-corpus-lab/hidden_files/`
**Baseline:** hero 200, hijau 135, DRAF 63, §9A terakhir 222.

## 1. Ringkasan eksekutif

| # | Sumber | Status | Berkas durable |
|---|--------|--------|----------------|
| 1 | EN — Saheeh International, Tanzil `en.sahih` | **SELESAI, terverifikasi** | `terjemahan-saheeh-per-ayat.txt` — SHA-256 `84ba3ca605427b0c40b4d6238f81a227ee712dc0f3b8a8e88626bcca7f41a8f0`, 6.249 baris (13 header + 6.236 ayat) |
| 2 | ID — Kemenag 2019, PDF resmi Pustaka Lajnah (3 vol.) | **SELESAI, terverifikasi** (parser R1–R7) | `terjemahan-kemenag2019-per-ayat.txt` — SHA-256 `a580c35ae8196a765e50ce634b7da2ef017955cc511bcdb735b6e8132c643f7a`, 6.291 baris (55 header + 6.236 ayat) |
| 3 | Cross-check QS 2 (dossier korpus utama vs kedua berkas di atas) | **SELESAI** — ID 251/286 cocok persis; EN 202/286 cocok persis | `crosscheck-qs2.py`, `crosscheck-qs2.json` |
| 4 | Cross-check QS 5 (§3.5 R33 vs PDF; §3.4 EN vs Tanzil) | **SELESAI** — R33 vs PDF 0/45 (redaksi berbeda, bukan verifikasi); EN 28/45 | `crosscheck-qs5.py`, `crosscheck-qs5.json` |
| 5 | Spot-check string live prototipe (87, 91, 23) | **SELESAI** — temuan kritis §6 | (di bawah) |

**Dua temuan yang wajib diputuskan koordinator sebelum tim payload mengiris:**

1. **String EN live prototipe TIDAK verbatim Saheeh.** Pengirisan dari `terjemahan-saheeh-per-ayat.txt` akan MENGUBAH string EN live (parafrase/halusan Saheeh — contoh §6).
2. **String ID live 87:1–8 dan 91:1–8 TIDAK verbatim Kemenag 2019** (redaksi lebih tua/mirip Bimas); hanya 23:1–11 yang hampir verbatim 2019 (rasio isi 0,96). Pengirisan dari PDF akan mengubah string ID live 87/91.

---

## 2. EN — Saheeh International (Tanzil `en.sahih`)

- **Sumber:** `https://tanzil.net/trans/?transID=en.sahih&type=txt` (Saheeh International, Last Update: April 24, 2011).
- **SHA-256 berkas asal:** `c44e0b75b7447e843625e4cc0ca3db89920280d176d2ddd77fe18c2a0aef3bcd` (6.249 baris: 6.236 ayat + 2 baris kosong + 11 baris komentar footer `#`). Berkas asal diunduh ulang 2026-12-02 setelah `/tmp` terhapus; SHA sumber cocok; 6.236 baris ayat identik dengan berkas durable.
- **Verifikasi:**
  - Buang baris komentar `#` → tepat **6.236 baris ayat**, 0 baris ayat kosong, 0 spasi awal/akhir.
  - Jumlah ayat per surah cocok **114/114** vs Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`, 6.236 ayat).
  - Jangkar: baris 8 = 2:1, baris 262 = 2:255 (Ayat Kursi), baris 293 = 2:286 — ketiganya teks Saheeh yang benar.
- **Berkas durable:** `hidden_files/terjemahan-saheeh-per-ayat.txt` (satu ayat per baris, urutan Tanzil, blok komentar header berisi sumber, SHA, tanggal, hasil verifikasi).

---

## 3. ID — Kemenag 2019 per-ayat (PDF resmi Pustaka Lajnah)

### 3.1 Sumber

| Vol. | Juz | Detail Pustaka Lajnah | SHA-256 PDF | Halaman |
|------|-----|-----------------------|-------------|---------|
| 1 | 1–10 | `pustakalajnah.kemenag.go.id/detail/135` (unduhan via safelink resmi `pustakalajnah-266`) | `aae5348b99cb65957cfaa15eb099e87c29791c25c0fa323f68013134c3196df0` | 283 |
| 2 | 11–20 | `…/detail/136` (safelink `pustakalajnah-267`) | `f088890d58dbdea5917bff60b68099ef421cb75c03f59464bd1574ae33d6cf85` | 294 (katalog bilang 277 — katalog yang keliru) |
| 3 | 21–30 | `…/detail/137` (safelink `pustakalajnah-268`) | `0604e6aa2ccb97c6f16755192e726f3cc67b276ef879e0108b779f37108868a8` | 373 |

PDF: `hidden_files/kemenag2019-juz01-10-vol1.pdf`, `kemenag2019-juz11-20-vol2.pdf`, `kemenag2019-juz21-30-vol3.pdf`. Gratis, legal, LPMQ/Kemenag.

### 3.2 Uji edisi (§9A 84) — LOLOS keduanya

- **100:8** = "Sesungguhnya cintanya pada harta benar-benar berlebihan." (mengandung "pada harta") ✓
- **105:5** = "sehingga Dia menjadikan mereka seperti daun-daun yang dimakan (ulat)." (TIDAK mengandung "(Allah)") ✓

### 3.3 Parser dan perbaikan (R1–R7)

Parser: `hidden_files/parse-kemenag2019.py` (PyMuPDF); hasil parse: `hidden_files/kemenag2019-parsed.json`.
**Hasil akhir: 114/114 surah, 6.236/6.236 ayat, 0 masalah parse, 0 masalah per-surah.**

Fakta layout terverifikasi: teks terjemahan Calibri/Calibri-Italic 11,8–12,1, kolom kiri (span nomor x0≈74; teks x0 91–102); judul perikop Calibri-Bold 12,5 (v1/v3) / 12,0 (v2) — dikecualikan via font; header/footer + catatan kaki ukuran 10,0/9,0/7,0/5,8 — dikecualikan via ukuran; basmalah tak bernomor terpusat x0≈147 — dikecualikan via x0 awal baris ≥140; header surah "Makkiyyah/Madaniyyah, Surah ke-N: M ayat" punya varian — regex toleran; surah bisa mulai di bawah halaman — parser memakai aliran event global (header + baris diurutkan per (halaman, y)); volume terpotong di tengah surah (QS 9 v1→v2, QS 28 v2→v3) — parsing kontinu lintas volume; nomor ayat kadang tanpa titik ("284\tMilik..."); penanda catatan kaki inline (mis. "54)") adalah span ukuran 7,0 terpisah — dibuang, dan teks sesudahnya pada baris yang sama harus ikut (uji x0<140 berlaku pada span PERTAMA baris, bukan tiap span). Soft hyphen U+00AD: `clean_join` MEMPERTAHANKAN \xad akhir pada akumulator (hanya `tidy()` yang membuangnya saat simpan).

Perbaikan (semua diverifikasi terhadap span mentah):

- **R1 (68 ayat):** span spasi mandiri (' ') adalah LOAD-BEARING — membuangnya menyambung kata ("azabnyatidak" 2:86).
- **R2 (16 ayat):** celah kata tanpa glyph spasi sesudah '.', ',', ')' atau '"' penutup ("mereka.Pada" 2:7; "penyakit,lalu" 2:10; "(pula)mereka" 2:274; '."Sesungguhnya' 14:5). Enklitik cetakan dipertahankan: "(-nya)" (120x) dan ")nya" (2:92, 2:102, 7:9, 22:48).
- **R3 (1 ayat):** basmalah QS 97 bocor ke 96:19 (span '.' liar di x0=74 sebaseline dengan basmalah) — baris basmalah-saja dibuang.
- **R4 (1 ayat):** 2:195 tanpa nomor ayat di cetakan — dipisah dari 2:194 pada jangkar "Berinfaklah di jalan Allah", kedua belahan di-assert verbatim terhadap dossier QS 2 main chat (§5, bacaan Bimas). "berbuatbaiklah" satu kata adalah fitur asli cetakan 2019 (D-P22), bukan artefak. Spasi ganda "hadyu yang" di 2:196 (D-P23, dossier) diratakan ke spasi tunggal dalam berkas output — dicatat sebagai normalisasi.
- **R5 (16 ayat):** span spasi/tanda baca Calibri-Bold di dalam baris ayat ("MahaPengasih" 1:3; "nerakaMereka" 58:17; koma hilang 26:213; "(yaitu)" 30:32; titik akhir hilang 37:77/39:54). Baris bold mandiri (290 span) adalah judul perikop — tetap dikecualikan.
- **R6 (5 ayat):** span liar sebaris ukuran 10.0/11.0 ("(" 33:64 & 48:13; '"' penutup 3:125; huruf 'B' awal "Berpegang" 7:145; fragmen "'ir" dari "Sa'ir" 84:12).
- **R7 (10 ayat, baru ronde ini — ditemukan lewat cross-check QS 2, §4):**
  - R7a (1 ayat): kata Calibri polos di antara dua span kept direstorasi walau tidak menempel — 2:272 'kewajibanmu' (11.4pt). Bacaan lama ("leftover layer") KELIRU: kalimat tak gramatikal tanpanya dan Bimas sepakat.
  - R7b (6 ayat): penanda catatan kaki ukuran 7.0 yang membawa spasi kata di ekornya ('64) ') kini menyumbang satu spasi — 2:219 'khamar dan', 2:248 'Tabut kepadamu', 2:256 'tagut dan', 15:78 'Aikah itu', 18:9 'raqīm benar-benar', 31:27 'kalimatullah (ditulis'.
  - R7c (1 ayat): U+FEFF liar di dalam kata dibuang; glyph 'i' ganda di sekitarnya diperbaiki — 2:240 'matii' → 'mati' (pdftotext baris yang sama membaca 'mati'; U+FEFF hanya muncul 1× se-korpus, tak ada karakter zero-width lain).
  - R7d (2 ayat): tanda '-' keras akhir baris adalah jeda hyphenation, bukan hifen kata — 2:150 'wajahmu', 68:51 'mereka'. Enumerasi SEMUA 1.082 sambungan '-' akhir baris se-korpus: 1.080 lainnya hifen asli (reduplikasi, -Nya/-Ku, Al-Qur'an, dst.); hanya dua bentuk ini yang terbukti jeda hyphenation (fragmen ≤2 huruf + lanjutan huruf kecil, atau kata telanjang + enklitik telanjang mu/nya/ku/lah/kah/pun).

**Dibiarkan apa adanya (cetakan):** 19:9 'berfirman,”Demikianlah.”' (tanda '"' dipakai sebagai pembuka; spasi hilang sebelum '"', ambigu — tidak diperbaiki).

**Upaya yang GAGAL dan dibatalkan:** pisah baris berdasarkan celah-x >40pt (merusak 2:272 — span 11.4 'kewajibanmu' yang terfilter menyisakan celah 61pt di baris asli); pengelompokan y yang menyertakan span non-kept membuat diakritik Arab di y−4,9 menjembatani dua baris dan menghilangkan koma 26:213 + 'karena' 4:155 — diperbaiki dengan pengelompokan dua fase (hanya span kept yang dikelompokkan; restorasi R6 dilakukan per baris setelahnya).

**Berkas durable baru vs berkas lama (SHA `9504e318…`): 13 ayat berubah** — 10 ayat R7 di atas + 3 perbaikan yang sudah ada di JSON R1–R6 tetapi belum masuk berkas durable lama: 2:120 'Nasrani tidak', 4:28 'kepadamu dan', 16:120 'sosok anutan' (spasi kata berupa span ukuran 7.0). Diff R7-vs-R6 diverifikasi ayat per ayat (tepat 10 ayat, semua terjelaskan); tidak ada restorasi kata tak terduga dari R7a (hanya 'kewajibanmu').

### 3.4 Yang DILARANG dipakai sebagai verifikasi ID (tetap berlaku)

Quran.com resource 33 / Tanzil `id.indonesian` (Redaksi A 2002, bukan saksi 2019); Bimas (edisi tidak pasti; API 403 terus — lihat §5); sumber berbayar; FlipHTML5 hanya cross-check, jangan pernah jadi saksi utama; AlQuranCloud tidak dipakai.

---

## 4. Cross-check QS 2 — dossier korpus utama vs PDF 2019 + Saheeh

Skrip: `hidden_files/crosscheck-qs2.py` (hasil: `crosscheck-qs2.json`). Dossier READ-ONLY (tidak ada berkas main chat yang diubah).
Normalisasi perbandingan: kutip lurus↔kurva disamakan di kedua sisi (termasuk hapus spasi di sekitar tanda kutip); penanda catatan kaki dossier dibuang (`[35]`; angka menempel "membebaskannya.74" / "pertengahan40" / "Wusṭā.75" / "Allah?76" / "khamar64)"; superskrip "³²)" dst.); EN: strip tag `<sup>`, lucuti diakritik (NFKD), "al- " → "al-".

### 4.1 Hasil akhir

- **ID: ekstraksi 286/286; 251/286 cocok persis setelah normalisasi; 35 diff.**
- **EN: ekstraksi 286/286; 202/286 cocok persis setelah normalisasi; 84 diff.**

Format dossier QS 2 yang dipetakan (55 berkas `dossier-teks-terjemahan-qs-2-*.md` + `dossier-al-baqarah-2-6-10.md` / `2-11-15.md` untuk 2:6–15): lama "## Ayat N — QS 2:N" + bullet (1–5, 16–25); bernomor "## N. Ayat NN — QS 2:NN" (26–60); §3 "### §3.K — QS 2:N" + bullet `- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):**` (61–100); §5 `**2:N:**` paragraf (101–135); §5 `- **2:N:**` bullet (207–211); §5 `### QS 2:N` + paragraf berquote (136–206); §5 `**QS 2:N**` + paragraf (212–216); §4 `#### QS 2:N` + paragraf (237–286); al-baqarah `**QS 2:N** — … — Indonesia: … — Inggris: …` (2:6–15). §6 EN: format sejajar (§5-star/dash/hash3/bold/hash4 sesuai berkas).

### 4.2 Klasifikasi 35 diff ID (dossier Bimas vs cetak PDF 2019)

**Kelas dominan — "Maha X" dua kata (Bimas) vs "MahaX" satu kata (cetak), 24 ayat:**
2:20, 2:32, 2:115, 2:116, 2:129, 2:148, 2:196, 2:202, 2:209, 2:211, 2:220, 2:228, 2:240, 2:247, 2:255, 2:259, 2:260, 2:261, 2:263, 2:267, 2:268, 2:271, 2:273, 2:284.
Contoh: 2:20 Maha Kuasa/Mahakuasa; 2:32 Maha Suci/Mahasuci + Maha Bijaksana/Mahabijaksana; 2:255 Maha Hidup/Mahahidup + Maha Tinggi/Mahatinggi + Maha Agung/Mahaagung.

**Perbedaan kata/tanda baca riil Bimas-vs-2019, 9 ayat (+ 2 ayat di bawah yang masuk kelas MahaX juga):**
- 2:28 (besar): dossier "kemudian Dia mematikan kamu, lalu Dia menghidupkan kamu kembali. Kemudian kepada-Nyalah kamu dikembalikan." vs PDF "kemudian Dia akan mematikan kamu, Dia akan menghidupkan kamu kembali, dan kepada-Nyalah kamu dikembalikan?"
- 2:29: dossier "segala apa yang ada di bumi untuk kalian" vs PDF "segala yang ada di bumi untukmu"; "Dan Dia" vs "Dia".
- 2:75: dossier "mengetahui(-nya)?" vs PDF "mengetahui(-nya)."
- 2:91: dossier "pada apa yang diturunkan kepada kami" vs PDF "kepada apa yang diturunkan kepada kami" (PDF benar per span mentah).
- 2:92: dossier "(kepergian)-nya" vs PDF "(kepergian)nya"; 2:102: "(sihir)-nya" vs "(sihir)nya".
- 2:149: dossier "benar-benar (ketentuan) yang hak" vs PDF "benar-benar ketentuan yang hak" — Bimas menyisipkan "(ketentuan)"; cetak tidak (terverifikasi dari span mentah p37: '(hal) itu benar-benar ketentuan yang ').
- 2:184: "fidyah" vs "fidiah"; 2:196: "berfidyah" vs "berfidiah" (juga MahaX).
- 2:220: "Dia datangkan kesulitan" vs "Dia mendatangkan kesulitan" (juga MahaX).
- 2:235: "kata-kata yang baik" vs "kata-kata yang patut (sindiran)".

**Artefak sisi dossier, 2 ayat:**
- 2:282: dossier "mengajar-kan" vs PDF "mengajarkan" (dossier mempertahankan hifen jeda baris; cetak menggabung via soft hyphen).
- 2:285: dossier "kitab kitab-Nya" vs PDF "kitab-kitab-Nya" (dossier memakai spasi, bukan hifen).

**Yang teratasi oleh R7 + perbaikan normalizer (7 ayat, sebelumnya masuk daftar diff):** 2:120, 2:150, 2:219, 2:240 (sebagian — sisa diff-nya hanya kelas MahaX), 2:245 (residu '?76'), 2:248, 2:256, 2:272.

**Kesimpulan QS 2 ID:** dossier QS 2 adalah bacaan Bimas (atribusi 2019 DRAF), BUKAN saksi cetak — kecuali §5 2:101–110 yang eksplisit DRAF (cermin) karena Bimas langsung gagal. Perbedaan dominan bersifat sistematis (ejaan "MahaX" cetak vs "Maha X" Bimas), bukan kesalahan acak; PDF 2019 yang dipakai tim payload adalah saksi cetak yang benar.

### 4.3 Klasifikasi 84 diff EN (dossier §6 vs Tanzil en.sahih)

**Pola kunci: SEMUA diff ada di ayat 101–286; ayat 1–100 cocok 100/100.** EN 1–100 berasal dari format dossier lama (tanpa §6 Quran.com); EN 101–286 berasal dari **Quran.com API v4 resource 20** — yaitu **revisi Saheeh International yang LEBIH BARU daripada Tanzil en.sahih** (Last Update April 24, 2011). Jadi perbedaan ini adalah perbedaan revisi, bukan kesalahan salah satu sisi.

Klasifikasi per ayat (satu ayat bisa masuk >1 kelas):
- **Glosa kurung `[i.e., …]` / `[…]` (dossier punya, Tanzil tidak — atau sebaliknya): 52 ayat.** Glosa-saja: 2:101, 2:102, 2:105, 2:114, 2:124, 2:144, 2:146, 2:148, 2:149, 2:171, 2:172, 2:175, 2:178, 2:181, 2:182, 2:191, 2:193, 2:194, 2:198, 2:209, 2:213, 2:221, 2:223, 2:228, 2:229, 2:230, 2:231, 2:232, 2:233, 2:238, 2:242, 2:254, 2:255, 2:259, 2:264, 2:266, 2:272, 2:275, 2:281, 2:282 (+ 12 ayat campuran glosa + kasus/tanda-baca/kata: 2:112, 2:113, 2:125, 2:128, 2:136, 2:143, 2:158, 2:184, 2:187, 2:189, 2:251, 2:253).
  Contoh: 2:101 "[i.e., the Torah]"; 2:102 "they [i.e., the two angels] do not teach" vs Tanzil "the two angels do not teach"; "they [i.e., people] learn" vs "the people learn"; "[i.e., the Children of Israel]" vs "the Children of Israel"; 2:105 "[i.e., the Jews and Christians]"; 2:114 "[i.e., praised]".
- **Tanda baca saja (koma/titik/letak kutip): 19 ayat.** Contoh: 2:110 "Indeed Allāh, of what you do, is Seeing." vs Tanzil "Indeed, Allah of what you do, is Seeing."; 2:111 "wishful thinking. Say," vs "wishful thinking, Say,"; 2:113 'The Jews say, "The Christians…' vs 'The Jews say "The Christians…'.
- **Kapitalisasi saja: 12 ayat** (2:125, 2:128, 2:143, 2:158, 2:160, 2:196, 2:197, 2:207, 2:216, 2:253, 2:256, 2:257 — mis. "Repentance" vs "repentance", "We" vs "we", "knows" vs "Knows").
- **Kata riil (revisi redaksi): 16 ayat** (2:104, 2:120, 2:131, 2:164, 2:184, 2:185, 2:187, 2:189, 2:190, 2:216, 2:234, 2:243, 2:246, 2:251, 2:256, 2:271 — sebagian bercampur glosa/kasus/tanda-baca):
  - "the possessor (of great bounty)" vs "full (of great bounty)" (2×);
  - "battle" vs "fighting" (3×: 2:187, 2:189, 2:251);
  - "for" vs "to" (2×); "and" vs "or"; "of" vs "with"; "Aware (of)" vs "Acquainted (with)" (2×); "distinct" vs "clear"; "crescent" vs "new moon" / "new";
  - artikel/sisipan: "a" (2×), "the", "other", "against" hanya di satu sisi;
  - transliterasi: "Unzurna" vs "Unthurna" (ẓ sebagai z vs th — 2:104); "Ramadan" vs "Ramadhan" (ḍ sebagai d vs dh).
- **Kuirks sisi Tanzil (bukan perbedaan kata):** "al- Masjid" (hifen + spasi, 2:104 dst.), "Allah 's Messenger" (posesif berspasi, 2:104); kutip: 'he said"I' (spasi hilang sebelum kutip buka, 2:131).
- **Artefak normalizer (bukan perbedaan teks, sudah diperbaiki):** residu digit catatan kaki "Kursī4" di 2:255 (kelas huruf normalizer diluaskan ke huruf Unicode).

**Kesimpulan QS 2 EN:** untuk tim payload, acuan yang benar adalah **Tanzil en.sahih** (berkas §2). Dossier §6 (Quran.com resource 20) adalah revisi lebih baru — JANGAN dipakai untuk menggantikan Tanzil tanpa keputusan koordinator, karena akan mengubah string EN live (lihat §6).

---

## 5. Cross-check QS 5 — §3.5 R33 vs PDF 2019; §3.4 EN vs Tanzil

Dossier: `dossier-al-maidah-5-*.md` (9 berkas, 5:1–45) + `terjemahan-5-*.txt` (sampai 5:46–50, tidak dipakai di sini — §3.5 hanya sampai 5:45). Bimas gagal ke-76 s.d. ke-84 (API 403 terus; lubang kini **406 ayat** per dossier 5:41–45: 3:16–200 + 4:1–176 + 5:1–45). §3.5 eksplisit DRAF berbasis R33 (Quran.com resource 33, "redaksi ketiga", BUKAN Bimas 2019).

### 5.1 ID: R33 vs PDF 2019 — 0/45 cocok persis

Rasio kata (difflib, autojunk=False) R33-vs-PDF per ayat: 5:1 0,789; 5:2 0,696; 5:3 0,865; 5:4 0,836; 5:5 0,781; 5:6 0,775; 5:7 0,700; 5:8 0,583; 5:9 0,865; 5:10 0,800; 5:11 0,763; 5:12 0,741; 5:13 0,768; 5:14 0,701; 5:15 0,603; 5:16 0,476; 5:17 0,683; 5:18 0,790; 5:19 0,713; 5:20 0,627; 5:21 0,727; 5:22 0,708; 5:23 0,691; 5:24 0,743; 5:25 0,640; 5:26 0,746; 5:27 0,580; 5:28 0,816; 5:29 0,604; 5:30 0,513; 5:31 0,637; 5:32 0,763; 5:33 0,796; 5:34 0,629; 5:35 0,711; 5:36 0,833; 5:37 0,914; 5:38 0,800; 5:39 0,698; 5:40 0,786; 5:41 0,658; 5:42 0,740; 5:43 0,644; 5:44 0,577; 5:45 0,860 (rerata ≈ 0,72).

Ini BUKAN verifikasi — R33 adalah redaksi yang berbeda dari cetak 2019, dan perbedaannya sistematis (pilihan kata, susunan kalimat, glosa kurung), bukan salah ketik. Contoh:

- 5:1: R33 "Penuhilah janji-janji! Hewan ternak dihalalkan bagimu…" vs PDF "Wahai orang-orang yang beriman, penuhilah janji-janji! Dihalalkan bagimu hewan ternak, kecuali yang akan disebutkan kepadamu (keharamannya)…".
- 5:2: R33 "para pengunjung Baitulharam; mereka mencari karunia…" / "apabila kamu telah menyelesaikan ihram, maka bolehlah kamu berburu" / "sangat berat siksa-Nya" vs PDF "orang-orang yang mengunjungi Baitulharam sedangkan mereka mencari karunia dan rida Tuhannya!" / "Apabila kamu telah bertahalul (menyelesaikan ihram), berburulah (jika mau)" / "sangat berat siksaan-Nya".
- 5:3: R33 "kecuali yang sempat kamu sembelih. Dan (diharamkan pula) yang disembelih untuk berhala." vs PDF "kecuali yang (sempat) kamu sembelih. (Diharamkan pula) apa yang disembelih untuk berhala."
- 5:5: R33 "Ahli Kitab" / "perempuan piaraan" / "Barang siapa kafir setelah beriman" vs PDF "Ahlulkitab" / "pasangan gelap (gundik)" / "Siapa yang kufur setelah beriman".
- 5:10: R33 "orang-orang yang kafir" / "penghuni neraka" vs PDF "orang-orang yang kufur" / "penghuni (neraka) Jahim".
- 5:12: R33 "diantara mereka" / "melaksanakan salat" / "pasti, akan Aku masukkan" vs PDF "di antara mereka" / "mendirikan salat" / "akan Aku masukkan kamu".
- 5:15: **R33 berakhir koma, bukan titik** ("…dan Kitab yang menjelaskan,") — sudah dicatat dossier (D-7595); PDF berakhir titik ("…dan kitab suci yang jelas.").
- 5:20–5:21 (struktur kutip): R33 menutup kutip ujaran Musa di akhir 5:20 (`…umat yang lain."`) dan 5:21 tanpa kutip; **cetakan membiarkan kutip membentang dua ayat** — dibuka di 5:20 ("Wahai kaumku, …") dan ditutup di akhir 5:21 ("…orang-orang yang rugi.”"). Bukan cacat di kedua sisi; perbedaan format redaksi. (Diverifikasi dari span mentah: baris akhir 5:20 'yang lain.' tanpa span '"' penutup; 5:21 dimulai setelahnya.)
- 5:37: R33 "Dan mereka mendapat azab yang kekal." vs PDF "Bagi mereka azab yang kekal."
- 5:45: R33 "Kami telah menetapkan bagi mereka di dalamnya (Taurat)…" / "Siapa yang tidak memutuskan perkara menurut apa yang diturunkan Allah" vs PDF "…bagi mereka (Bani Israil) di dalamnya (Taurat)…" / "Siapa yang tidak memutuskan (suatu urusan) menurut ketentuan yang diturunkan Allah".

**Kesimpulan QS 5 ID:** §3.5 tetap DRAF sebagaimana labelnya; R33 TIDAK BOLEH dipakai sebagai saksi 2019. PDF 2019 (§3) kini menjadi saksi cetak yang benar untuk 5:1–45 — dan untuk seluruh QS 5 (120 ayat) pada umumnya, karena Bimas tetap tidak dapat dibaca (403).

### 5.2 EN: dossier §3.4 vs Tanzil — 28/45 cocok persis; 17 diff

Pola sama seperti QS 2 (Quran.com resource 20 = revisi lebih baru): glosa `[i.e., …]` (5:13, 5:15, 5:25, 5:31, 5:34, 5:38, 5:41, 5:44, 5:45 — mis. "[i.e., usages]", "[i.e., the Qur'an]", "[i.e., control]", "[i.e., scratching]", "[i.e., body]", "[i.e., apprehend]", "[i.e., committed]", "[i.e., worldly gain]", "[i.e., the unjust]"); kata riil ("[fully] Aware of" vs "Acquainted with" 5:8; "hardened" vs "hard" 5:13; "blessed land [i.e., Palestine]" vs "Holy Land" 5:21; "made an offering" vs "offered a sacrifice" 5:27; "toward" vs "against" 2× 5:28); kasus ("Our" vs "our" 5:32); tanda baca ("Indeed," vs "Indeed" 5:29); kuirk Tanzil ("Allah 's" 5:21); artefak ekstraksi (5:12: dossier §3.4 kehilangan tanda kutip penutup — blok dossier menggabungkan kutip penutup teks dengan kutip penutup blok; 5:41: dossier memakai `\"` escaped di markdown).

---

## 6. Spot-check string live prototipe

Sumber live: `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/.space-build/index.html` (4.641.524 byte, 2026-12-02 23:02). Diekstrak 1.180 blok `trans:{id, en}`; yang dibandingkan: segmen `alaCuypers` 87:1–8 dan 87:10–19, `shamsAlsulaimi` 91:1–8, `muminun` 23:1–11. Metode: gabungan ayat acuan (PDF/Saheeh) vs string live sesudah buang sitasi "(1–8)"/"(23:1–11)"/"(1);", samakan kutip, buang token "—". Rasio = difflib kata; "rasio isi" = kata sesudah buang semua tanda baca + huruf kecil.

### 6.1 ID live vs PDF 2019

| Segmen | Rasio kata | Rasio isi | Penilaian |
|--------|-----------|-----------|-----------|
| alaCuypers 87:1–8 | 0,667 | 0,81 | **Bukan 2019 verbatim** — redaksi lain |
| alaCuypers 87:10–19 | 0,691 | 0,77 | **Bukan 2019 verbatim** |
| shamsAlsulaimi 91:1–8 | 0,571 | 0,667 | **Bukan 2019 verbatim** — redaksi lain, lebih pendek |
| muminun 23:1–11 | 0,914 | 0,96 | **Hampir verbatim 2019** — 1 klausa hilang |

Contoh perbedaan ID:
- 87:2 live "(penciptaan-Nya)" vs PDF "(ciptaan-Nya)"; 87:4 live "yang menumbuhkan rerumputan" vs PDF "dan yang menumbuhkan (rerumputan) padang gembala"; 87:6 live "maka kamu tidak akan lupa" vs PDF "sehingga engkau tidak akan lupa"; 87:8 live "Dan Kami akan memudahkan bagimu ke (jalan) yang mudah" vs PDF "Kami akan melapangkan bagimu jalan kemudahan (dalam segala urusan)".
- 91:1 live "Demi matahari dan cahayanya di pagi hari" vs PDF "Demi matahari dan sinarnya pada waktu duha (ketika matahari naik sepenggalah)"; live "apabila" ×3 vs PDF "saat" ×3; live "dan yang membangunnya" / "dan yang menghamparkannya" vs PDF "serta pembuatannya" / "serta penghamparannya"; live menghilangkan "(gelap gulita)" 91:4.
- 23:1–11: hanya 2 beda isi — live MENGHILANGKAN klausa 23:6 "Sesungguhnya mereka tidak tercela (karena menggaulinya)." dan memakai "serta" (23:9) di tempat PDF "dan". Selebihnya identik, termasuk 23:1 "Sungguh, beruntunglah orang-orang mukmin." (bentuk 2019, bukan "Sungguh beruntung orang-orang yang beriman" redaksi lama).

### 6.2 EN live vs Saheeh (Tanzil en.sahih)

| Segmen | Rasio kata | Rasio isi | Penilaian |
|--------|-----------|-----------|-----------|
| alaCuypers 87:1–8 | 0,589 | 0,734 | **Bukan Saheeh verbatim** — parafrase/halusan |
| alaCuypers 87:10–19 | 0,534 | 0,681 | **Bukan Saheeh verbatim** |
| shamsAlsulaimi 91:1–8 | 0,576 | 0,824 | **Bukan Saheeh verbatim** |
| muminun 23:1–11 | 0,762 | 0,921 | **Paling dekat, tetap bukan verbatim** |

Contoh perbedaan EN (live vs Saheeh):
- 87:1 "Glorify" vs "Exalt"; 87:2 "perfected" vs "proportioned"; 87:3 "who determined (each thing's) measure" vs "And who destined and [then] guided"; 87:4 "brought forth" vs "brings out"; 87:5 "dark stubble" vs "black stubble"; 87:6 "We will make you recite (the Qur'an), so you will not forget" vs "We will make you recite, [O Muhammad], and you will not forget"; 87:7 "what is manifest" vs "what is declared".
- 91:1 live tambah "morning" ("its morning brightness" vs "its brightness"); 91:5 "heaven … built" vs "sky … constructed"; 91:8 "then He inspired it" vs "And inspired it [with discernment of]".
- 23:4 "doers of zakat" vs "observant of zakah"; 23:6 live MENGHILANGKAN "for indeed, they will not be blamed" (seperti sisi ID-nya); 23:9 live menghilangkan "carefully" ("maintain their prayers" vs "carefully maintain their prayers").

### 6.3 Kesimpulan spot-check

- **EN:** tidak satu pun dari 4 segmen yang verbatim Saheeh. String EN live adalah parafrase/halusan Saheeh (pilihan kata lebih umum, glosa `[…]` dihilangkan, klausa 23:6 dihilangkan). Keputusan koordinator diperlukan: apakah tim payload mengganti string EN live dengan Saheeh verbatim (mengubah tampilan yang sudah dikenal pengguna) atau mempertahankan parafrase dan menandai segmen-segmen itu DRAF-terjemahan?
- **ID:** 23:1–11 sudah (hampir) 2019 — pengirisan dari PDF hanya mengubah klausa 23:6 + "serta"→"dan". Sebaliknya 87:1–8, 87:10–19, 91:1–8 masih redaksi lama — pengirisan dari PDF akan mengubahnya secara substansial. Dugaan (belum dibuktikan): string ID 87/91 berasal dari Bimas/redaksi pra-2019, bukan dari cetak 2019 — konsisten dengan pola perbedaan Bimas-vs-2019 di §4.2 (mis. "sungguh" vs "sesungguhnya", "maka kamu" vs "sehingga engkau").

---

## 7. Yang boleh dipakai tim payload

**BOLEH dipakai (acuan per-ayat yang terverifikasi):**
- `hidden_files/terjemahan-saheeh-per-ayat.txt` — EN Saheeh International verbatim per-ayat (6.236 ayat). Untuk mengiris segmen model apa pun (57 model target + saudara).
- `hidden_files/terjemahan-kemenag2019-per-ayat.txt` — ID Kemenag 2019 verbatim per-ayat dari cetak resmi (6.236 ayat). Untuk mengiris segmen model apa pun.
- Keduanya dalam urutan Tanzil (QS 1:1 s.d. 114:6), satu ayat per baris; jumlah per surah terverifikasi 114/114 vs Tanzil.

**TIDAK BOLEH dipakai sebagai saksi:**
- Quran.com resource 33 (R33) sebagai "Kemenag 2019" — redaksi ketiga, berbeda sistematis dari cetak (§5.1). §3.5 dossier QS 5 tetap DRAF.
- Quran.com API v4 resource 20 (dossier §6 QS 2 / §3.4 QS 5) sebagai pengganti Tanzil en.sahih — revisi Saheeh lebih baru (§4.3, §5.2).
- Bimas — API 403 terus (gagal ke-84 per dossier QS 5 terakhir); edisi tidak pasti.
- String live prototipe sebagai acuan terjemahan — terbukti bukan verbatim di kedua bahasa (§6); live hanya acuan tampilan.

**Keputusan yang diminta dari koordinator (bukan dari Tim A):**
1. EN: iris dari Saheeh verbatim (mengubah string live) atau pertahankan parafrase live?
2. ID: iris dari PDF 2019 verbatim (mengubah string live 87/91 secara substansial; 23:1–11 hampir tidak berubah) atau pertahankan redaksi live?
3. Bila diputuskan mengiris: apakah segmen yang berubah ditandai/dicatat sebagai perubahan terjemahan di log prototipe?

## 8. Kegagalan & batasan

- **Bimas tetap tidak dapat dibaca** (API 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — identik di semua rentang; gagal ke-84). Lubang 406 ayat (3:16–200 + 4:1–176 + 5:1–45). Karena itu dossier QS 3–5 memakai R33 DRAF — dan karena itu pula PDF cetak 2019 (§3) kini menjadi satu-satunya saksi 2019 yang benar untuk rentang tersebut.
- **R33 bukan saksi 2019** (§5.1) — 0/45 cocok; jangan pernah dikutip sebagai Kemenag 2019.
- **19:9 dibiarkan apa adanya** ('berfirman,”Demikianlah.”' — spasi hilang sebelum '"' pembuka, ambigu).
- **Normalisasi yang dicatat:** spasi ganda 2:196 "hadyu  yang" diratakan ke spasi tunggal (D-P23); "berbuatbaiklah" 2:195 dipertahankan satu kata sesuai cetakan (D-P22).
- **Cakupan cross-check:** QS 2 penuh (286 ayat, dua bahasa) + QS 5:1–45 (dua bahasa, R33-vs-PDF). Surah lain belum di-cross-check terhadap dossier (tidak ada dossier terjemahan per-ayat untuk surah lain di workspace ini selain QS 2 dan QS 5).
- **Live check terbatas** pada 4 segmen (87:1–8, 87:10–19, 91:1–8, 23:1–11) dari `index.html` build 2026-12-02 23:02; segmen live lain belum diukur.
- **Tidak dilakukan (sesuai tugas):** edit prototipe, push GitHub, email, Agent37, butir §9A.

---

## Apendiks A — Daftar 35 diff ID QS 2 (dossier Bimas vs PDF 2019)

- **MahaX (24):** 2:20, 2:32, 2:115, 2:116, 2:129, 2:148, 2:196, 2:202, 2:209, 2:211, 2:220, 2:228, 2:240, 2:247, 2:255, 2:259, 2:260, 2:261, 2:263, 2:267, 2:268, 2:271, 2:273, 2:284.
- **Kata/tanda baca riil (9):** 2:28, 2:29, 2:75, 2:91, 2:92, 2:102, 2:149, 2:184, 2:235. (2:196 "berfidyah/berfidiah" dan 2:220 "datangkan/mendatangkan" sudah tercakup di daftar MahaX — masing-masing ayat itu punya dua perbedaan.)
- **Artefak sisi dossier (2):** 2:282 ("mengajar-kan"), 2:285 ("kitab kitab-Nya").

## Apendiks B — Daftar 84 diff EN QS 2 (dossier §6 vs Tanzil en.sahih)

- **Glosa saja (40):** 2:101, 2:102, 2:105, 2:114, 2:124, 2:144, 2:146, 2:148, 2:149, 2:171, 2:172, 2:175, 2:178, 2:181, 2:182, 2:191, 2:193, 2:194, 2:198, 2:209, 2:213, 2:221, 2:223, 2:228, 2:229, 2:230, 2:231, 2:232, 2:233, 2:238, 2:242, 2:254, 2:255, 2:259, 2:264, 2:266, 2:272, 2:275, 2:281, 2:282.
- **Tanda baca saja (15):** 2:110, 2:111, 2:116, 2:126, 2:127, 2:138, 2:139, 2:142, 2:150, 2:156, 2:201, 2:215, 2:217, 2:219, 2:222.
- **Kapitalisasi saja (5):** 2:160, 2:196, 2:197, 2:207, 2:257.
- **Kata saja (9):** 2:104, 2:120, 2:131, 2:164, 2:185, 2:234, 2:243, 2:246, 2:271.
- **Campuran:** glosa+kasus (2:125, 2:128, 2:143, 2:158, 2:253); glosa+tanda-baca (2:112, 2:113, 2:136); glosa+kata (2:184, 2:187, 2:189, 2:251); kasus+kata (2:216, 2:256); tanda-baca+kata (2:190).
- **Ayat 1–100: 0 diff (100/100 cocok). Semua 84 diff ada di 101–286.**

## Apendiks C — Rasio kata R33-vs-PDF, QS 5:1–45

5:1 0,789 · 5:2 0,696 · 5:3 0,865 · 5:4 0,836 · 5:5 0,781 · 5:6 0,775 · 5:7 0,700 · 5:8 0,583 · 5:9 0,865 · 5:10 0,800 · 5:11 0,763 · 5:12 0,741 · 5:13 0,768 · 5:14 0,701 · 5:15 0,603 · 5:16 0,476 · 5:17 0,683 · 5:18 0,790 · 5:19 0,713 · 5:20 0,627 · 5:21 0,727 · 5:22 0,708 · 5:23 0,691 · 5:24 0,743 · 5:25 0,640 · 5:26 0,746 · 5:27 0,580 · 5:28 0,816 · 5:29 0,604 · 5:30 0,513 · 5:31 0,637 · 5:32 0,763 · 5:33 0,796 · 5:34 0,629 · 5:35 0,711 · 5:36 0,833 · 5:37 0,914 · 5:38 0,800 · 5:39 0,698 · 5:40 0,786 · 5:41 0,658 · 5:42 0,740 · 5:43 0,644 · 5:44 0,577 · 5:45 0,860. Rerata ≈ 0,72. (Difflib kata, autojunk=False, sesudah normalisasi kutip/spasi — sama metodenya dengan rasio R33-vs-pra-2019 di dossier §3.5, yang berkisar 0,46–0,76.)

## Apendiks D — Berkas kerja Tim A (semua di `hidden_files/`)

- `terjemahan-saheeh-per-ayat.txt` — EN acuan (SHA `84ba3ca6…f41a8f0`).
- `terjemahan-kemenag2019-per-ayat.txt` — ID acuan (SHA `a580c35a…43f7a`, build R7).
- `kemenag2019-parsed.json` — hasil parse PDF per-ayat (114 surah, 6.236 ayat, 0 masalah).
- `parse-kemenag2019.py` — parser (R1–R7, terdokumentasi di header berkas).
- `kemenag2019-juz01-10-vol1.pdf` (`aae5348b…`), `kemenag2019-juz11-20-vol2.pdf` (`f088890d…`), `kemenag2019-juz21-30-vol3.pdf` (`0604e6aa…`) — PDF resmi.
- `crosscheck-qs2.py` + `crosscheck-qs2.json` — QS 2 (ID 251/286, EN 202/286).
- `crosscheck-qs5.py` + `crosscheck-qs5.json` — QS 5 (R33-vs-PDF 0/45, EN 28/45).
- `tanzil/quran-uthmani-txt2.txt` — acuan hitungan ayat (SHA `4b91f9e6…22e26f`).
