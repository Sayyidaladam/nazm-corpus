# Laporan riset gabungan — Fase 2a validasi menyeluruh: QS 74, QS 96, Mu'minun A-10, QS 69, QS 77

**Tanggal:** 2026-12-01 | **Agen:** subagent riset Fase 2a (kedalaman 2/2)
**Aturan tugas:** BACA + siapkan payload saja — TIDAK ada edit prototipe, TIDAK ada push GitHub,
TIDAK ada email, TIDAK ada pembelian. Semua sumber gratis.
**Berkas deliverable:**
- `hidden_files/payload-prototipe-qs74-cuypers-2026-12-01.md` (QS 74 — payload siap)
- `hidden_files/payload-prototipe-qs69-cuypers-2026-12-01.md` (QS 69 — payload siap)
- `hidden_files/validasi-menyeluruh-riset-qs96.md` (QS 96 — dossier + 2 blok JS usulan)
- Berkas ini (laporan gabungan)

**Baseline hitungan (inventaris C §0, audit 2026-12-01 14:49 PST):** 112 model = 87 DRAF,
2 SEBAGIAN TERVALIDASI (QS 24 Nur 6/8; QS 23 Mu'minun 5/8), 23 TERVALIDASI.
**Koordinasi hero:** QS 74 saja → 113; QS 69 saja → 113; keduanya → **114**.
Bila kedua varian QS 96 di §2 disetujui pengguna → 116. Teks `stat1` dikoordinasikan
sekali saja oleh agen gelombang 2.

---

## 1. QS 74 Al-Muddaththir — Cuypers dkk. 2014 ✅ TERVERIFIKASI, payload siap (DRAF)

**Sumber:** Michel Cuypers, Michel Jedidi, Mehdi Larbes & Éric Warrach, "Analyse rhétorique
de la sourate 74, al-Muddaththir", *Studia Rhetorica* 37 (12 Des 2014).
**Tautan:** `https://www.retoricabiblicaesemitica.org/wp-content/uploads/2021/06/37.stRBS_Sourate-74_14.12.12.pdf`
**Yang dibaca:** PDF penuh, 1.179 baris (browser.open, 2026-12-01 23:16 UTC). Klaim inventaris
C §15 bahwa PDF sudah diambil 2026-12-01 konsisten (berkas 1.179 baris yang sama), tetapi
berkasnya tidak ditemukan di `hidden_files/` — diambil ulang secara independen.

**Verdict:** **Struktur terverifikasi.** Surah konsentris **AXA'**, pusat **X = ayat 31 saja**:
A = 1–30 (dua sub-bagian paralel 1–15 / 16–30, masing-masing tiga morceau konsentris,
pusat lokal ay. 8–10 dan ay. 24–25); X = 31 (tiga morceau konsentris mengelilingi pertanyaan
"Que veut Dieu par ce symbole ?" 31g); A' = 32–56 (tiga sub-bagian konsentris 32–37 / 38–53 /
54–56; pusat 38–53 adalah kutipan pengakuan pendosa 43–47). Ikatan antarbagian: akar N-Dh-R
(ay. 2 / 36), Saqar median (26, 27 / 35, 42), *bashar* (25, 29 / 31k / 36), *kallā*
(16, 32, 53, 54), tiga kutipan di pusat sub-bagian. Ay. 31 "tampak sebagai tambahan kemudian"
(Blachère: tambahan Madinah 623/624) tetapi retoris "tout à fait à sa place". Pembanding
Neuwirth 1981 (tiga bagian 1–10 / 11–48 / 49–55) dicatat dan tidak diikuti.
Arab diverifikasi terhadap Tanzil v1.1 (14 jangkar kunci cocok).

**Payload:** `payload-prototipe-qs74-cuypers-2026-12-01.md` — model `muddaththirCuypers`,
12 segmen (level morceau), `pivotIndex: 6`, `mirror` simetris, **DRAF** (tanpa `mapStatus`),
atribusi TERVALIDASI. Hero 112→113 (atau 114 bersama QS 69). **Verifikasi lolos:**
`node --check` OK; tiling 1–56 tepat; `ar` 12/12 byte-identik (SHA-256) vs Tanzil.
**Terbuka:** keputusan pengguna atas pertanyaan B-06 (apakah satu primer cukup untuk
TERVALIDASI atribusi) — bila ya, model ini naik ke `mapStatus: "validated"` tanpa
perubahan isi; terjemahan Kemenag/Saheeh per segmen belum dimasukkan (trans saat ini =
ringkasan isi DRAF); koroborasi *Luqmān* 26 (1997) hlm. 37–74 belum ditemukan terbuka.

---

## 2. QS 96 Al-'Alaq — tiga sumber dibaca penuh; KASUS DIPERSELISIHKAN, tanpa model utama ⚠️

**Status kini (live):** dua varian DRAF masuk live (§9A 40); atribusi `alaqCuypers` TERVALIDASI, skema tetap DRAF (§9A 81); varian Zellentin ditahan (§9A 19); tanpa model utama — [diperbarui Gelombang 6 atas §9A 40/81].

### 2a. Zellentin 2021, Bab 3 — dibaca penuh
**Sumber:** Holger M. Zellentin, "Beyond Ring Composition: A Comparison of Formal Features
in Sūrat al-'Alaq (Q 96) and Bavli Bava Batra 8a", dalam Klar (ed.), *Structural Dividers
in the Qur'an* (Routledge, 2021), Bab 3, hlm. 54–91.
**Tautan:** `https://almuslih.org/wp-content/uploads/2024/10/Zellentin-H-Beyond-ring-composition.pdf`
(PDF OA, seluruh volume 4.109 baris; Bab 3 baris ~357–1911; Bab 3 dan 6 OA gratis CC-BY-NC-ND 4.0).
**Isi:** Lima subunit menurut rima + kata awal (I 1–2, II 3–5, III 6–14, IV 15–18, V 19);
dwibagian tradisional 1–5/6–19 "paling kokoh"; inklusio *iqra' bi-* (1) / *waqtarib* (19).
**Penilaian atas Cuypers** (konsentris 1–5 / 6–8 poros / 9–19, poros ay. 14): "does not
ultimately convince" — mengabaikan skema rima; pengulangan satu partikel *inna* (ay. 6, 8)
bukan dasar memadai untuk unit 6–8; poros ay. 14 "quite problematic on formal grounds"
(mengabaikan *kallā* pertama ay. 6 dan konsentris r-'-y ABBBA' ay. 7, 9, 11, 13, 14).
**Penilaian atas Neuwirth** (tiga bagian 1–5 / 6–18 / 19): "strikes a persuasive balance
between form and content", tetapi pemisahan 6–8 mengaburkan konsentris r-'-y subunit III.

### 2b. Asnawi 2021, QURANICA 13/1: 165–194 — dibaca penuh
**Sumber:** Aqdi Rofiq Asnawi, "Re-analyzing the Structure of Surah al-'Alaq Using SRA:
A Critical Study on Cuypers' Methodology", DOI 10.22452/quranica.vol13no1.7 (Arab).
**Tautan:** halaman OJS `https://jml.um.edu.my/index.php/quranica/article/view/30895`;
PDF `https://adab.um.edu.my/index.php/quranica/article/download/30895/13254`
(30 hlm., 2.050 baris via browser.open 2026-12-01 23:25 UTC; salinan `/tmp/asnawi-qs96.pdf`,
ekstraksi `/tmp/asnawi-qs96.txt` 908 baris).
**Isi:** Kritik struktural Cuypers (Bagian 3 tak merinci sendi/cabang — melanggar aturan SRA
sendiri; ay. 14 sebagai seksi poros satu ayat tak seimbang; tripartisi sama sudah ada pada
Richard Bell) dan interpretatif (*iqra'*-sebagai-doa bertentangan dengan bahasa, konteks,
hadis; *mā* ay. 5 ≠ yang diketahui ay. 14). **Analisis ulang: dua bagian PARALEL 1–8 /
9–19, BUKAN cincin**, satu passage (*maqṭa'*); poros lokal ay. 7 (di 6–8) dan ay. 17–18
(pusat 15–19). Kesimpulan: SRA membuktikan struktur koheren tetapi juga subjektif.

### 2c. StRBS 20 — KOREKSI inventaris ❌
Klaim inventaris C §19 (StRBS 20 = Cuypers, "La rhétorique sémitique dans le Coran.
La sourate 1, al-Fatiha, et la sourate 96, al-'Alaq") **tidak terkonfirmasi**.
"La rhétorique sémitique dans le Coran" adalah **StRBS 27b (13.07.2016)** — survei
teori umum, bukan analisis QS 96. Analisis QS 96 Cuypers yang benar: **bab Gorgias 2012**,
"L'analyse rhétorique de la sourate 96", dalam Segovia & Lourié (eds.), *The Coming of
the Comforter*, hlm. 343–370 (analisis hlm. 348–362); juga *The Composition of the Qur'an*,
hlm. 162–66 — dikonfirmasi bibliografi almuslih
(`https://almuslih.org/studies-by-quranic-sura/`, bagian 96). Salinan ResearchGate
**dibuka dan dibaca penuh 2.128/2.128 baris, 2026-12-02 (§9A 71)**. Skema Cuypers QS 96
kini terverifikasi dari primer (tripartisi 1–5/6–8/9–19; poros ay. 14); ringkasan
Zellentin + Asnawi §3/Tabel 8 tetap tercatat sebagai dua saksi sekunder yang bersesuaian.
[Koreksi Gelombang 6 Tim A atas keadaan putaran 2026-12-01; teks lama tersimpan verbatim di laporan ini §4.]

### 2d. Verdict QS 96
**Tidak ada payload untuk satu model cincin.** Rekomendasi (dossier lengkap di
`validasi-menyeluruh-riset-qs96.md` §5): masukkan dua varian DRAF — `alaqAsnawi`
(primer dibaca penuh; paralel 1–8/9–19, bukan cincin, `pivotIndex: -1`) dan
`alaqCuypers` (konsentris 1–5/6–8/9–19, poros ay. 14; primer dibaca penuh 2026-12-02,
§9A 71; atribusi TERVALIDASI, skema tetap DRAF, §9A 81) — [usulan putaran 2026-12-01
ini sudah DIPUTUSKAN (§9A 40: kedua varian masuk live sebagai DRAF); syarat "tahan
sampai dibaca" dan ambang SRA kini terpenuhi (§9A 71; P-01/§9A 39)]. Blok JS kedua varian sudah
ditulis dan terverifikasi (`node --check` lolos; tiling 1–19; `ar` 4/4 dan 3/3
byte-identik vs Tanzil). Arab formal terverifikasi vs Tanzil (iqra' 1, 3; kallā 6, 15, 19;
ara'ayta 9, 11, 13; r-'-y 7, 9, 11, 13, 14; inklusio 1/19). Masih terbuka: mikro-cincin
Robinson 96:1–5 (belum dibaca langsung); kritik Sinai 2017 atas pasangan 9–13↔15–19;
varian Zellentin tetap ditahan (§9A butir 19).

---

## 3. QS 69 Al-Haqqah — Cuypers 2024 ✅ TERVERIFIKASI kata-per-kata, payload siap (TERVALIDASI atribusi)

**Sumber:** Michel Cuypers, "Guide pratique pour l'analyse rhétorique du Coran. L'exemple
de la sourate LXIX, 'L'Inévitable'", *MIDÉO* 39 (2024), hlm. 81–148.
**Tautan (HTML TERBUKA):** `https://journals.openedition.org/mideo/9262`
**Yang dibaca:** HTML penuh, 897 baris, §§1–201 (browser.open, 2026-12-01 23:23 UTC).
Salinan Scribd yang dipakai primer lama (`cuypers-69-primer.md`) **TIDAK dipakai** untuk
verifikasi ini.

**Verdict:** **Skema terverifikasi kata-per-kata** (13 kutipan § kunci, lihat payload §1):
sekuens 1–52 = Passage 1 (judul) 1–3 + Passage 2 (tubuh) 4–52, **ABA'**: A = 4–12
(4–7 / 8 / 9–12), **B (pusat) = 13–37** (13–18 / 19–32 / 33–37), A' = 38–52
(38–43 / 44–47 / 48–52). Pusat keseluruhan 13–37 "de contenu directement eschatologique";
pusat tiap bagian: pertanyaan ay. 8; pertentangan selamat/hukum 19–32; ancaman hipotetis
44–47. Peringatan: ay. 33–37 kemungkinan tambahan redaksional (Bell) tetapi terintegrasi;
pembagian alternatif 4–10/11–12 tidak dipakai; tripartisi semantik 1–12/13–37/38–52 hanya
tahap pendahuluan; dikutip per § (paginasi MIDÉO per bagian tidak dipetakan).
Arab diverifikasi terhadap Tanzil v1.1 (11 jangkar kunci cocok). Arab artikel memakai
tatweel dari teks daring — Arab lab tetap dari Tanzil lokal.

**Payload:** `payload-prototipe-qs69-cuypers-2026-12-01.md` — model `haqqahCuypers`,
10 segmen, `pivotIndex: [4, 5, 6]`, `mapStatus: "validated"` (**TERVALIDASI atribusi**),
**PENAMBAHAN** di samping model AyahGuide live (DRAF) — bukan pengganti. Hero 112→113
(atau 114 bersama QS 74). **Verifikasi lolos:** `node --check` OK; tiling 1–52 tepat;
`ar` 10/10 byte-identik (SHA-256) vs Tanzil.
**Terbuka:** paginasi MIDÉO per bagian (bila kelak diperlukan); terjemahan Kemenag/Saheeh
per segmen (trans saat ini = ringkasan isi DRAF).

---

## 4. Mu'minun (QS 23) — verifikasi A-10 ✅ TERKONFIRMASI SESUAI A-10

**Sumber:** Neal Robinson, "The Structure and Interpretation of Sūrat al-Mu'minūn",
*Journal of Qur'anic Studies* 2 (2000), hlm. 89–106.
**Tautan (teks penuh):**
`https://archive.org/stream/TheStructureAndInterpretationOfSuratAl-muminun/RobinsonNealTheStructureAndInterpretationOfSuratAl-muminunJournalOfQuranicStudies2i2000_djvu.txt`
(1.354 baris; OCR berisik — mis. "Pinai Tableau" untuk "Final Tableau", "dyas" untuk
"āyas" — tetapi semua klaim struktural terbaca dan konsisten). Salinan Academia.edu
(`https://www.academia.edu/118905632/The_Structure_and_Interpretation_of_S%C5%ABrat_al_Mu_min%C5%ABn1`)
ditemukan lewat pencarian, tidak dibuka.

**Verdict: "terkonfirmasi sesuai A-10" — tidak ada koreksi.**
- **Tableau Awal 1–11, kiasmus delapan posisi (hlm. 95):** A(1) "Prosperous are the
  believers" / B(2) khusyuk salat / C(3) berpaling dari laghw / D(4) zakat ("purity") /
  D'(5–7) kesucian seksual / C'(8) amanat dan janji / B'(9) menjaga salat / A'(10–11)
  pewaris Firdaus. **Tanpa poros ayat tunggal** — pusatnya pasangan D/D' (23:4 + 23:5–7)
  tentang kesucian. Klaim QuranCodex "23:4 = poros tunggal" **ditolak** oleh presentasi
  Robinson sendiri (Farrin 2014 juga tidak memuat cincin QS 23; Appendix A hanya 2, 3, 12,
  13, 50–53, 56).
- **Struktur keseluruhan (hlm. 92):** Pembuka (basmalah, ay. 0) / Tableau Awal 1–11 /
  BAGIAN I 12–53 / **Central Hinge 54–63** / BAGIAN II 64–108 / Tableau Akhir 109–118 /
  Penutup. "PART I (42 āyas) and PART II (45 āyas)… PART II is more diffuse and might
  therefore be described as comparatively 'hollow'."
- **Central Hinge 54–63, kiasmus lima bagian (hlm. 93–94):** A(54) *ghamra* / B(55) harta
  dan anak / C(56) *nusāriʿu… al-khayrāt* / D(57) takut kepada Tuhan / E(58) beriman
  kepada ayat-ayat Tuhan / E'(59) tidak menyekutukan / D'(60) memberi dengan hati takut /
  C'(61) *yusāriʿūn… al-khayrāt* / B'(62) "We task not any soul beyond its capacity… Book
  that utters the truth" / A'(63) *ghamra* lagi. "E and E', which occur at the very centre
  of the sūra, present two of the sūra's chief concerns: belief, and its corollary, the
  avoidance of shirk." Poros surah = hinge 54–63; pusat internal 58–59 — sesuai A-10.
- **Robinson TIDAK memberi subdivisi kiasmatik Bagian II (64–108).** Bagian "The Coherence
  of Vv. 64–118" (hlm. 100–103) menguraikan Bagian II secara sekuensial (seksi eskatologis
  64–67, polemik panjang 68–100, rujukan maut/barzakh 99–100, seksi eskatologis kedua
  101–115, himne tauhid 116, kutukan syirik 117, arahan penutup 118). Pencarian kata
  "chiasmus" pada teks penuh hanya mengenai: bagian kiasmus/inklusio (Pembuka/Penutup,
  Tableau Awal, Central Hinge), "The Final Tableau seems not to exhibit chiasmus.
  Appropriately, like PART II it is hollow", dan catatan kaki. Butir subdivisi Bagian II
  di A-10 **tertutup** dengan pernyataan Robinson sendiri ("PART II is less structured…
  comparatively 'hollow'").
- Tabel Neuwirth yang dikutip Robinson (hlm. 90) juga terkonfirmasi: I 1–11; II A 12–16,
  17–22; II B 23–30, 31–41, 42–44, 45–49, 50, 51–53; II C 54–56, 57–61, 62–63, 64–67,
  68–71, 72–77; III 78–80, 81–83, 84–89, 90–92, 93–98, 99–104, 105–108, 109–111, 112–115,
  116–118.
- Spot-check Tanzil: 23:3, 23:4, 23:8, 23:54, 23:56, 23:58, 23:59, 23:61, 23:63 cocok.
- **Nuansa (bukan koreksi):** pasangan C/C' 23:3↔23:8 tetap DRAF per inventaris C C-14 —
  Robinson sendiri menyebut paralel itu "less obvious"; al-Biqa'i menghubungkan 23:8
  dengan 23:5–7, bukan 23:3; tidak ada akar/kata bersama antara 23:3 dan 23:8. Itu butir
  terpisah, bukan bagian verifikasi ini.

---

## 5. QS 77 Al-Mursalat — BAB IV tesis UIN: TIDAK tersedia gratis ✅ (kelas (c) terkonfirmasi)

**Sumber yang diperiksa:** Rida Sopiah Wardah, "Analisis Struktur Surah dan Dimensi Retorika
dalam Surah al-Mursalat", tesis Magister, UIN Sunan Kalijaga Yogyakarta, 2025, 124 hlm.,
pembimbing Dr. Phil. Mu'ammar Zayn Qadafy.
**Tautan (rekaman digilib):** `https://digilib.uin-suka.ac.id/id/eprint/73241/`
(disimpan 02 Okt 2025).
**Tautan (berkas terbuka):**
`https://digilib.uin-suka.ac.id/id/eprint/73241/1/23205031066_BAB-I_IV-atau-V_DAFTAR-PUSTAKA.pdf`
(1.666 baris, browser.open 2026-12-01 23:24 UTC).

**Verdict: klaim inventaris C §12 terkonfirmasi — BAB IV TIDAK tersedia gratis; kelas (c)
berdiri.** Meski nama berkas menyebut BAB I + IV/V, isi sebenarnya: materi depan, Daftar Isi
(yang mencantumkan semua bab: BAB I hlm. 1; BAB II hlm. 19; BAB III hlm. 42; BAB IV hlm. 63
"Analisis Struktur Simetris dan Dimensi Retoris Surah al-Mursalat", sub-bagian A.1 "Pembagian
segmen tematis ayat" hlm. 64, A.2 "Korespondensi pasangan segmen" hlm. 82, B.1–3 hlm. 87–95;
BAB V hlm. 99 Penutup; Daftar Pustaka hlm. 103), lalu **hanya badan BAB I** (baris 466–~1155,
berakhir dengan bagian sistematika yang mendeskripsikan Bab II–V), langsung meloncat ke
**BAB V Penutup** (baris 1158), lalu Daftar Pustaka (baris 1305–1666). Pencarian kata
mengonfirmasi: "BAB IV" hanya muncul di Daftar Isi dan deskripsi sistematika BAB I;
"ANALISIS STRUKTUR SIMETRIS" hanya di Daftar Isi; "Pembagian segmen" hanya di Daftar Isi;
badan BAB II/III tidak ada.

**Jalur yang tersisa:** hubungi penulis/pembimbing atau minta salinan via perpustakaan UIN Suka.
Jangan klaim analisis penuh sudah dibaca.
**Koroborasi dari BAB V** (sudah diketahui dari inventaris, diverifikasi ulang verbatim):
cincin tujuh segmen — A 1–7 (sumpah) ↔ A' 48–50 (ironi penolakan); B 8–15 (masa depan,
Hari Kiamat) ↔ B' 46–47 (masa kini, kenikmatan duniawi yang singkat); C 16–28
(masa lalu/kini, nikmat di dunia) ↔ C' 41–45 (masa depan, nikmat di Akhirat); D 29–40
sebagai pusat konsentris (hukuman, pertanyaan menantang, nikmat habis, tanpa pembela).
Penulis sendiri mengakui subjektivitas klasifikasi tematis (BAB V, akhir). Ringkasan ini
tidak menggantikan tabel BAB IV (hlm. 64 dan 82).

---

## 6. Ringkasan eksekutif untuk parent

| Butir | Verdict | Payload / tindak lanjut |
|---|---|---|
| QS 74 Cuypers 2014 | ✅ Terverifikasi; AXA', pusat ay. 31 | Payload siap (`payload-prototipe-qs74-cuypers-2026-12-01.md`); DRAF; hero 112→113 (114 dgn QS 69) |
| QS 96 | ⚠️ Diperselisihkan; tanpa model utama | Dossier + 2 blok JS usulan DRAF (`validasi-menyeluruh-riset-qs96.md`); keputusan pengguna sudah ada (§9A 40/81); koreksi sitasi StRBS 20 → bab Gorgias 2012 sudah diterapkan (§9A 135) |
| QS 69 Cuypers 2024 | ✅ Terverifikasi kata-per-kata vs HTML terbuka | Payload siap (`payload-prototipe-qs69-cuypers-2026-12-01.md`); TERVALIDASI atribusi; PENAMBAHAN; hero 112→113 (114 dgn QS 74) |
| Mu'minun A-10 | ✅ Terkonfirmasi sesuai A-10 | Tanpa payload; tanpa koreksi |
| QS 77 BAB IV | ✅ Tidak tersedia gratis; kelas (c) | Hubungi penulis/pembimbing atau perpustakaan UIN Suka |

**Pertanyaan terbuka untuk pengguna:**
1. **QS 96:** masukkan varian DRAF `alaqAsnawi` dan/atau `alaqCuypers` (lihat dossier §5),
   atau tahan keduanya sampai bab Gorgias 2012 dibaca + keputusan ambang SRA diambil?
   [DIPUTUSKAN: kedua varian masuk live sebagai DRAF (§9A 40); bab Gorgias 2012 dibaca penuh 2026-12-02 (§9A 71); ambang SRA terpenuhi (P-01/§9A 39).]
2. **Kebijakan ambang SRA (B-06 / inventaris C §0.2):** apakah satu sumber primer / artikel
   SRA *peer-reviewed* yang dibaca penuh cukup untuk TERVALIDASI (atribusi)? Keputusan ini
   sekaligus menentukan nasib QS 74 (naik dari DRAF), QS 96 Asnawi, dan butir QS 75/15/51/68.
   [DIPUTUSKAN: ya — satu artikel SRA peer-reviewed yang dibaca penuh cukup untuk TERVALIDASI (atribusi) (P-01/§9A 39).]
3. **Koreksi inventaris C §19:** catat bahwa StRBS 20 bukan sumber QS 96 Cuypers
   (sumber benar: bab Gorgias 2012, hlm. 343–370; bibliografi almuslih menulis paginasi terpotong 348–370).
