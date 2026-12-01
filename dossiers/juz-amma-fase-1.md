# Juz 'Amma Fase 1 — Sintesis (inisiatif sendiri, 2026-12-01)

Mandat pengguna 2026-11-30 22:19 PST: Muse boleh mengembangkan kreativitas sendiri dalam Proyek Geometri Al-Qur'an tanpa menunggu instruksi. Putaran ini mengeksekusi awal peta jalan: Juz 'Amma dulu, tiga jalur paralel.

## 1. Juz 'Amma, Seksi I Cuypers (QS 81–92) — 10 model baru, semua DRAF

Prototipe: **34 → 44 model**. Semua dari teks primer Cuypers yang dibaca langsung (artikel AnIsl 2000–2003, PDF IFAO) — BUKAN dari buku *A Qur'anic Apocalypse* (2018) yang teks lengkapnya tidak tersedia gratis secara legal (sampel Lockwood hanya materi depan s.d. hlm. xxix). Foreword buku menyatakan edisi 2018 memuat revisi atas sebagian usulan Prancis — revisi itu belum terverifikasi dan dicatat di setiap model.

| Model | Skema & pusat | Sumber |
|---|---|---|
| At-Takwir (81) | A 1–14 / x 15–18 / A′ 19–29, pusat sumpah 15–18 | AnIsl 37 (2003) |
| Al-Infitar (82) | ABC / X / C′B′A′, pusat X ay. 9 | AnIsl 37 |
| Al-Mutaffifin (83) | A 1–17 / x 18–28 / A′ 29–36, pusat 18–28; Cuypers menolak pembagian Neuwirth | AnIsl 37 |
| Al-Inshiqaq (84) | Dua bagian paralel 1–15 // 16–25, BUKAN cincin tingkat surah; pusat ay. 6 & 19 | AnIsl 37 |
| At-Tariq (86) | A 1–7 / x 8–10 / A′ 11–17, pusat 8–10 | AnIsl 35 §2 |
| Al-A'la (87) — varian | A 1–8 / x 9 / A′ 10–19, pusat ay. 9; varian DRAF bersaing dengan model utama Farrin 2020 | AnIsl 35 §4 |
| Al-Fajr (89) | AB / C / B′A′, pusat C 15–20 | AnIsl 35 §7 |
| Al-Balad (90) | A 1–11 / x 12 / A′ 13–20, pusat al-'aqabah ay. 12 | AnIsl 35 §8 |
| Ash-Shams (91) | A 1–8 / x 9–10 / A′ 11–15, pusat 9–10; HANYA pusatnya terverifikasi dari kutipan eksplisit, pembagian luar inferensi dari sinopsis | AnIsl 35 §10.2/§11 |
| Al-Layl (92) | Pendahuluan 1–4 + ABC / x / C′B′A′ 5–18 + penutup 19–21, pusat 12–13 | AnIsl 34 §1 |

Keputusan: QS 88 tidak dibuatkan model terpisah — skema Cuypers (AnIsl 35 §5) berimpit persis dengan Farrin 2020 (1–16 / 17–20 / 21–26); konvergensi dicatat di `modelNote` model `ghashiyah`, status tetap TERVALIDASI. QS 85 dilewati (sudah ada). Rincian QS 91 (buku hlm. 144–153) tidak terbaca dari sumber terbuka mana pun; model `shams` masuk dengan batas itu dicatat jujur.

Verifikasi: `node --check` lolos; harness Node (simetri mirror, validitas pivot, pengubinan penuh tanpa celah/tumpang tindih, semua field ID/EN/AR terisi, `RING_FOR_SURAH`) lolos; `switchModel()` ke-10 model baru ter-render. Teks Arab 41 segmen byte-identik dengan Tanzil v1.1 (ditemukan dan diperbaiki: draf awal memakai urutan diakritik lazim, Tanzil memakai syaddah dulu lalu vokal dan `ا`+maddah — ke-41 field `ar` dibangkitkan ulang dari byte Tanzil).

Berkas: `hidden_files/juz-amma-seksi-1-cuypers.md`.

## 2. Perbaikan nama skema Mulk (QS 67)

Temuan: label "skema lab 7 segmen" adalah skema lab lama, susunan internal sebelum diganti Heavenly Order (`dossier-geometri-yusuf-mulk.md` §3): A 1–5, B 6–11, C 12–15, D 16–21 (poros), C′ 22–24, B′ 25–28, A′ 29–30. Yang ditampilkan kini adalah hipotesis 6 bagian HO (A 1–4, B 5–15, C 16–22, C′ 23–24, B′ 25–27, A′ 28–30, tanpa D).

Yang diubah: hanya `modelNote` Mulk (ID/EN/AR, 21 penggantian) — paragraf pembuka "PENYELARASAN PENAMAAN (2026-11-30)" menyatakan eksplisit kedua skema sebagai dua skema berbeda; kedua keputusan validasi dikualifikasi "menurut skema lab lama 7 segmen". Skema lama tidak dihapus diam-diam.

Tidak diubah: status tetap DRAF 0/6, pusat tetap DIPERSELISIHKAN (4 kandidat), K2 §9 berlaku; tidak ada rentang/pasangan/klaim yang diubah. Verifikasi: `diff` hanya 1 baris berubah; `node --check` lolos.

Berkas: `hidden_files/perbaikan-mulk-penamaan.md`.

## 3. Studi pembanding QS 68 (penelitian saja — prototipe TIDAK diubah)

Temuan baru terpenting: **AyahGuide** (`ayahguide.com/surahs/al-qalam`, dibaca penuh) mengajukan cincin independen kedua yang menempatkan kisah kebun di pusat — ABC/C′B′A′ simetris 1:1, mengubin 1–52 penuh: A 1–7, B 8–16, C 17–33 (kebun), C′ 34–41, B′ 42–47, A′ 48–52; pusat pasangan C/C′, titik balik 26–27 (*maḥrūmūn*). Mengonfirmasi tesis "kebun adalah pusat", tetapi BUKAN pusat SRA 16–32 (tepi 17–33, bentuk pasangan bukan satu blok x).

Pembanding kedua: **Quran Architecture** — segmentasi linear 4 gerakan (1–16 / 17–34 / 35–47 / 48–52), bukan cincin; mendukung jeda 16|17 dan menolak ayat 28 (*awsaṭ*) sebagai "pusat geometris".

Heavenly Order/Gold Mine dibaca ulang: makro tetap membantah SRA (pusat E = *jannāt*, ay. 34); mikro pusat di U = ucapan saudara *awsaṭ* (ay. 28). Maududi (*Tafhim*) + ruku' mushaf (1–33 | 34–52) mendukung jeda 33|34. Tiga pembanding + ruku' melawan SRA pada ayat 16 dan 33. Ayat 34 kini sengketa tiga arah.

Tidak ditemukan: tidak ada skema Cuypers/Farrin/Robinson/Sinai/Ernst/QuranCodex/*Divine Speech* atas QS 68. Zubaidi 2023 satu-satunya artikel SRA Indonesia atas QS 68 (Garuda). Rezaei dkk. 2025 (UQS 2(3):7–23, model *gharad*) hanya mendukung bingkai A↔A′. Al-Biqa'i atas QS 68 belum dibaca langsung (celah terbuka).

Jawaban: (a) pusat 16–32 — tesis pusat-kebun terkonfirmasi sebagian, batas SRA tidak dikonfirmasi, pasangan B↔B′ SRA (8–15 ↔ 33–45) tidak dikonfirmasi siapa pun; (b) asimetri B↔B′ — tetap butuh keputusan pengguna; (c) rekomendasi: QS 68 TETAP DRAF; tambahkan AyahGuide sebagai varian DRAF bersaing (SRA tetap model utama); minta dua keputusan pengguna — (i) tepi pusat dipertahankan 16–32 atau dikoreksi (mis. 17–33)? (ii) pasangan B↔B′ asimetris diterima atau tidak? Jangan naikkan SRA ke TERVALIDASI sekarang.

Berkas: `hidden_files/studi-banding-qs68.md`.

## Catatan terbuka untuk putaran berikut
- Teks Arab model-model lama (`buruj`, `ala`, `haqqah`, `muddaththir`) memakai urutan diakritik ketikan tangan dan tidak byte-identik dengan Tanzil — normalisasi adalah pekerjaan lanjutan terpisah (tampilan identik).
- Diskrepansi pra-ada: tombol QS 85 berlabel "(DRAF)" padahal §9A butir 15 menyatakan model Cuypers QS 85 TERVALIDASI (atribusi).
- Bila *A Qur'anic Apocalypse* bisa dibaca legal kelak, periksa revisi buku atas kesepuluh skema Seksi I — terutama rincian QS 91.
- Batas §9 dipatuhi: K4/K1/K2/K3, K6, Mu'minun DRAF, Ma'idah Opsi A tidak diubah; QS 69 nomor halaman cetak MIDÉO tetap belum terverifikasi.
