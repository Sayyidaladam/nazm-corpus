# Sintesis — Gelombang Minggu 2 Juz 'Amma (QS 78–80) + Peta Sumber Juz 'Amma

Disusun 2026-12-01. Dua jalur paralel: (1) gelombang Minggu 2 peta jalan (QS 78, 79, 80);
(2) peta sumber Juz 'Amma (QS 78–114). Batas §9 dipatuhi; tidak ada kenaikan status.

## 1. Gelombang Minggu 2 — QS 78, 79, 80 masuk sebagai model DRAF

Prototipe: 45 → **48 model**. Ketiganya dari Heavenly Order (HO), dengan primer klasik
al-Biqa'i (*Nazm al-Durar*) dan al-Suyuti (*Marasid al-Matali'*) dibaca langsung.
Menurut ambang §9 (K4), HO saja tidak cukup untuk TERVALIDASI — ketiganya DRAF.

| Surah | Skema HO | Pusat | Primer klasik |
|---|---|---|---|
| 78 an-Naba' | A 1–5 / B 6–16 / C 17–20 / B′ 21–36 / A′ 37–40 | C 17–20 | al-Biqa'i j. 21 (maqsud: Kiamat yang diingkari; penutup 40 kembali ke 1–3); al-Suyuti *Marasid* hlm. 77 (ay. 40 = an-naba' al-ʿaẓīm) |
| 79 an-Nazi'at | A 1–14 / B 15–26 / B′ 27–33 / A′ 34–46, tanpa poros | — | al-Biqa'i (maqsud sumpah atas kebangkitan; penutup kembali ke awal dan bersambung ke QS 80); transisi 6→7 dan 27–33→34+ terverifikasi |
| 80 'Abasa | A 1–10 / B 11–16 / C 17–23 / C′ 24–32 / B′ 33–37 / A′ 38–42 | pasangan C/C′ 17–32 | al-Biqa'i (maqsud menjelaskan 79:45; penutup 38–42 ↔ 1–10; kaitan ke QS 81); al-Suyuti hlm. 78 (dibuka sifat wajah, ditutup sifat wajah-wajah) |

Pembanding modern yang dicatat jujur:
- QS 78: Neuwirth tripartit I 1–5 / II 6–16 / III 17–40 (batas sama); ay. 37–40 dipandang
  Einschub — bingkai luar cincin bergantung pada ayat itu. Farrin App. B: 78:17
  "toward the center". Cincin-mini HO di dalam B TIDAK dimasukkan (tanpa rentang ayat).
- QS 79: Neuwirth tripartit I 1–14 / II 15–33 / III 34–46 (batas sama persis); Robinson
  sepakat; ay. 33 diperselisihkan (Neuwirth: tambahan kemudian; Robinson: dipertahankan).
  Entri al-Suyuti QS 79 tidak terbaca andal dari OCR — tidak dikutip; perlu cetakan
  Dar al-Minhaj hlm. 78.
- QS 80: Neuwirth I 1–16 / II 17–32 / III 33–42 dan Quran Architecture 6 tahap,
  batas sama persis — QA tidak mengklaim simetri, dicatat jujur.

Hasil negatif terverifikasi: Cuypers *A Qur'anic Apocalypse* (2018) hanya membahas
QS 81–114 — tidak ada klaim darinya; Farrin App. A tidak memuat QS 78/79/80
(hanya pasangan 77–78 dan 79–80 di App. B).

Verifikasi: node --check lolos; harness Node 35/35 PASS (tiling penuh, simetri,
pivot valid, trilingual, 45 model lama byte-identik dengan backup); teks Arab 15/15
ayat pertama segmen byte-identik Tanzil v1.1. Terjemahan ID/EN masih DRAF.
Berkas: hidden_files/juz-amma-78-79-80.md, models_78_79_80.py, apply_787980.py,
verify_787980.js, render_787980.js. Backup: index-backup-pre-787980.html.

Catatan teknis: edit diterapkan langsung ke index.html via skrip Python ber-assertion
(artifact.edit tidak tersedia di subagent); insiden byte UTF-8 pada perbaikan Arab
sudah diperbaiki dan divalidasi 15/15 sebelum apply ulang dari backup.

## 2. Peta sumber Juz 'Amma (QS 78–114)

Berkas: hidden_files/peta-sumber-juz-amma.md. Hitungan 37 surah:
- **12 surah** terpeta ke primer akademik yang dibaca langsung, skema lengkap:
  QS 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 92 (Cuypers AnIsl 2000–2003, PDF IFAO)
  dan QS 101 (Cuypers JQS 2011, TERVALIDASI atribusi). QS 87/88 model utama
  Farrin 2020 TERVALIDASI; QS 85 TERVALIDASI atribusi per §9A (diskrepansi pra-ada:
  tombol prototipe masih berlabel "DRAF" — sudah diperiksa induk dan dinyatakan
  konsisten: yang TERVALIDASI adalah pusat 10–11, modelnya tetap DRAF).
- **1 surah** terpeta sebagian: QS 91 — hanya pusat 9–10 terverifikasi dari kutipan
  eksplisit; pembagian luar inferensi; rincian buku hlm. 144–153 belum terbaca.
- **2 surah** terpeta ke sumber populer yang terbaca penuh dari teks: QS 108
  (mini-ring, Heavenly Order verbatim) dan QS 112 (cincin 5 pernyataan, HO +
  konvergensi QuranClub) — keduanya BELUM masuk prototipe.
- **22 surah masih celah** (tanpa skema intra-surah yang terbaca/diekstrak):
  78, 79, 80, 93, 94, 95, 96, 97, 98, 99, 100, 102, 103, 104, 105, 106, 107,
  109, 110, 111, 113, 114. (78–80 kini masuk sebagai model DRAF HO — celah
  skema akademiknya tetap, lihat §1.)
- Status prototipe saat peta disusun: 13 surah sudah masuk; 24 belum masuk sama sekali.

Temuan penting:
- QS 78–80 tidak dibahas Cuypers 2018; QS 78 dan 80 hanya punya label HO (rentang
  di gambar, belum dibaca); QS 79 punya lead Neuwirth (tripartit, bukan cincin),
  primernya belum dibaca, baru via sekunder Toorawa.
- QS 93–104 sudah teridentifikasi sumbernya (AnIsl 34 untuk 93–98, AnIsl 33 untuk
  99–104) tapi belum dibaca bagiannya; QS 105–114 terkunci di MIDÉO 23 (1997) —
  OpenEdition gratis hanya Vol. 31+ (2015), pra-2015 hanya via katalog AlKindi IDEO.
  *Apocalypse* 2018 tetap hanya sampel (materi depan s.d. hlm. xxix).
- Saksi klasik masih kosong total untuk Juz 'Amma: al-Biqa'i belum diekstrak per surah
  (akses penuhnya belum terverifikasi); al-Suyuti *Tanasuq* tersedia tapi belum
  diekstrak; *Marasid* dinyatakan TIDAK membahas QS 86–113; Islahi Kelompok VII
  (67–114) tersedia via terjemahan Inggris archive.org tapi belum diekstrak per surah.
  Farrin Appendix A tidak memuat satu pun surah Juz 'Amma; Appendix B hanya memberi
  lapisan pasangan 105–106 dan 113–114.
- QS 96 sengketa tiga arah (Cuypers vs Asnawi 2021 vs Zellentin 2021) tanpa satu pun
  pihak dibaca penuh; QS 99/102/103 tidak diulangi klaim lama "tidak ada skema"
  karena posting Heavenly Order-nya belum diperiksa.

Sumber paling mendesak (urutan di peta §I):
1. AnIsl 34 (QS 93–98) + AnIsl 33 (QS 99–104) — gratis di IFAO; satu putaran
   menutup 12 surah celah.
2. MIDÉO 23 (1997, QS 105–114) — via katalog AlKindi IDEO / perpustakaan PTIQ.
3. *A Qur'anic Apocalypse* teks lengkap — verifikasi revisi 2018 atas Seksi I,
   rincian QS 91, posisi QS 96.
4. Farrin Baalbaki 2014 (QS 114) dan al-Biqa'i untuk Juz 'Amma.
5. Baca visual diagram Heavenly Order + Zellentin Bab 3 (open-access, QS 96)
   sebagai pelengkap cepat — tetap DRAF populer.

## 3. Rekomendasi / butir terbuka

- Tidak ada keputusan status yang diperlukan sekarang — QS 78–80 DRAF sesuai §9.
- Putaran berikut (tidak mendesak): kualifikasi pandangan Neuwirth bahwa QS 78:37–40
  adalah Einschub; entri Suyuti QS 79 (cetakan Dar al-Minhaj); cincin-mini QS 78 B
  (tanpa rentang ayat); terjemahan 15 segmen baru (masih DRAF).
- Gelombang berikutnya (Minggu 3): QS 82, 83, 84, 86 sudah masuk dari Seksi I —
  peta jalan perlu disesuaikan: gelombang Minggu 3 yang tersisa dari daftar adalah
  QS 81 (sudah masuk), jadi gelombang berikut yang benar-benar baru adalah
  QS 93–98 via AnIsl 34 (lihat §2 butir 1).
