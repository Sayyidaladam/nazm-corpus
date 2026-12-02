# Prompt Crosscheck OpenClaw — QS 4 An-Nisa' 4:156–160

**Dossier:** `dossier-an-nisa-4-156-160.md` (rentang 4:156–160, 5 ayat).
**Tugas:** periksa 10 klaim di bawah ini secara independen terhadap sumber primer yang tersedia untukmu (Tanzil, QAC Leeds, Quran.com, surahquran, dan berkas-berkas kerja di `~/workspace/goals/qur-an-corpus-lab/hidden_files/`). Untuk setiap klaim jawab: **COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA** + bukti singkat (angka, kutipan, atau nama berkas). Jangan mengubah status TERVALIDASI/DRAF di dossier — crosscheck ini hanya perbandingan, bukan validasi.

## Klaim

1. **NTOK 6/34/8/14/14 = 76 token; karakter Arab 63/277/66/125/128 = 659.** Hitung token dan karakter Arab per ayat dari Tanzil (quran-uthmani-txt2.txt) dan bandingkan dengan §3.1.
2. **Surah 4 s.d. 4:160 = 3.410 token; Juz 6 s.d. 4:160 = 229; total lab 13.007 + 29 kata Fatihah.** Periksa aritmetikanya terhadap nilai awal (Surah 4 s.d. 4:155 = 3.334; Juz 6 s.d. 4:155 = 153; total lab 12.931).
3. **1 akar baru: sh-k-k (157:22 *shakkin*); total akar lab 647 (637 TERVALIDASI, 10 DRAF).** Periksa bahwa akar sh-k-k belum pernah muncul di dossier-dossier sebelumnya (pola eksak `| akar |` di berkas .md hidden_files) dan bahwa ke-35 akar lainnya sudah pernah muncul. Catatan: ṣ-l-b (157:13) BUKAN baru — 2 hit di `dossier-an-nisa-4-21-25.md`.
4. **Lokus DRAF ada 5: 157:9 ʾ-l-h, 157:34 y-q-n, 158:3 ʾ-l-h, 158:6 ʾ-l-h, 160:13 ʾ-l-h** (4 ʾ-l-h + 1 y-q-n). Periksa kelima lokus di QAC.
5. **Saksi ẓarf baru: TIDAK ADA; bebas berikutnya tetap 153.** Periksa bahwa *qabla* 159:8 (T, q-b-l) dan *wayawma* 159:10 (T, y-w-m) memang berkonten (bukan saksi) menurut QAC, dan bahwa tidak ada lokus LOC di rentang ini.
6. **Mushaf: halaman 103, rukuk 83, hizb 11, rubʿ 41, juz 6 — kelima ayat, tanpa halaman/rukuk baru.** Periksa batas-batas ini terhadap Quran.com / mushaf standar.
7. **F-334 = 95 (tetap; TIDAK TERUKUR untuk rentang ini — bukan +0) karena Mishbah TIDAK ADA.** Periksa bahwa mishbah2.txt memang berakhir di tengah AYAT 153 (len 1.385.717) dan bahwa hit 'AYAT 156' / 'AYAT 160' di berkas itu semuanya wilayah QS 3 (Ali 'Imran), bukan QS 4.
8. **D-1472 = 394/394 strong; kelima ayat strong juga di bawah normalizer lama.** Periksa terjemahan Shihab dan Muntakhab untuk 4:156–160 di surahquran (Shihab total 1.741 kar / 251 kata; Muntakhab 1.746 kar / 251 kata; Muntakhab +1 kar per ayat karena titik penutup).
9. **Bimas gagal ke-72; lubang 345 ayat (3:16–200 + 4:1–160).** Periksa bukti gagal di `bimas-4-156-webapi-verses.json` / `bimas-4-156-attempt.json` (403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a`) dan aritmetika lubang (340 + 5). Bayna.co 404, md5 `03e1f73ba37f723747b03f3407cf36b2`.
10. **Rujukan bernomor Hamka 1 BENAR (2:37) / 4 diduga salah; Tahlili 6 BENAR; Wajiz 1 BENAR.** Hamka: al-Baqarah 2:37 BENAR; al-A'raf 7:22 diduga salah (seharusnya 7:23 — kutipan "Ya Tuhan kami, kami telah menganiaya diri kami sendiri…" adalah 7:23, sedangkan 7:22 tidak mengandung *ẓalamnā*); al-An'am (5:147) diduga salah (seharusnya 6:146 — surah 5 hanya 120 ayat; isi tentang binatang berkuku + lemak adalah 6:146, sedangkan 6:147 tentang pendustaan); Kitab Ulangan Fasal 25;20 diduga salah (untuk 23:20 — ayat yang sama disebut "Fasal 23, ayat 20" dua kali di segmen yang sama); Yahya/Yohannes 18:16 diduga salah (untuk 18:6 — peristiwa yang sama dikutip sebagai 18:3 dan 18:6 di awal segmen yang sama). Tahlili: 3:59, 3:55, 6:158, 4:41, 3:93, 6:146 BENAR (kutipan Arab terverifikasi vs Tanzil; 6:158 dan 3:93 berbeda ejaan alif-vs-dagger-alif dari Tanzil karena rendering imla'i). Wajiz 160: al-An'am/6:146 BENAR. Periksa kesepuluh nomor ayat terhadap Tanzil dan konsistensi internal segmen Hamka.

## Format jawaban

Untuk setiap klaim: nomor, status (COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA), bukti 1–3 baris. Akhiri dengan ringkasan: berapa COCOK, berapa TIDAK COCOK, berapa TIDAK DAPAT DIPERIKSA, dan klaim mana (bila ada) yang menurutmu perlu diperbaiki di dossier.
