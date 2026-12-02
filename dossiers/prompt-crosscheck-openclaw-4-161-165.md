# Prompt Crosscheck OpenClaw — QS 4 An-Nisa' 4:161–165

**Dossier:** `dossier-an-nisa-4-161-165.md` (rentang 4:161–165, 5 ayat).
**Tugas:** periksa 10 klaim di bawah ini secara independen terhadap sumber primer yang tersedia untukmu (Tanzil, QAC Leeds, Quran.com, surahquran, dan berkas-berkas kerja di `~/workspace/goals/qur-an-corpus-lab/hidden_files/`). Untuk setiap klaim jawab: **COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA** + bukti singkat (angka, kutipan, atau nama berkas). Jangan mengubah status TERVALIDASI/DRAF di dossier — crosscheck ini hanya perbandingan, bukan validasi.

## Klaim

1. **NTOK 14/26/25/14/15 = 94 token; karakter Arab 149/280/277/125/138 = 969.** Hitung token dan karakter Arab per ayat dari Tanzil (quran-uthmani-txt2.txt) dan bandingkan dengan §3.1. Catatan: 4:163 diawali ۞ (bukan token; NTOK 25 = 26 − 1).
2. **Surah 4 s.d. 4:165 = 3.504 token; Juz 6 s.d. 4:165 = 323; total lab 13.101 + 29 kata Fatihah.** Periksa aritmetikanya terhadap nilai awal (Surah 4 s.d. 4:160 = 3.410; Juz 6 s.d. 4:160 = 229; total lab 13.007).
3. **1 akar baru: r-s-kh (162:2 *rāsikhūna*); total akar lab 648 (638 TERVALIDASI, 10 DRAF).** Periksa bahwa akar r-s-kh belum pernah muncul di dossier-dossier sebelumnya (pola eksak `| akar |` di berkas .md hidden_files) dan bahwa ke-38 akar lainnya sudah pernah muncul. Catatan: z-b-r (163:25) BUKAN baru — 3 hit di `dossier-ali-imran-3-181-185.md` (akar baru di sana, 3:184:10 *wal-zuburi*).
4. **Lokus DRAF ada 9: 161:8 n-w-s, 162:14 q-b-l, 162:16 ṣ-l-w, 162:20 ʾ-l-h, 162:22 ʾ-kh-r, 164:12 ʾ-l-h, 165:6 n-w-s, 165:8 ʾ-l-h, 165:13 ʾ-l-h.** Tujuh di antaranya DRAF-akar (n-w-s ×2, ʾ-l-h ×4, ʾ-kh-r ×1); dua sisanya DRAF-bentuk/lema: 162:14 *qablika* (DRAF bentuk bersufiks, akar q-b-l TERVALIDASI — putusan koordinator D-7320 butir 5; bandingkan *qablu* 164:6 TERVALIDASI) dan 162:16 *aṣ-ṣalāh* (DRAF lema, §11 A11). Periksa kesembilan lokus di QAC.
5. **Saksi ẓarf baru: TIDAK ADA; bebas berikutnya tetap 153.** Periksa bahwa *baʿda* 165:10 (T, b-ʿ-d) memang berkonten (bukan saksi) menurut QAC, dan bahwa tidak ada lokus LOC di rentang ini.
6. **Mushaf: halaman 103 (161–162) → 104 (163–165), rukuk 83 → 84, hizb 11, rubʿ 41 → 42, juz 6.** Periksa batas-batas ini terhadap Quran.com / mushaf standar. Catatan: 4:163 diawali ۞ (rubʿ baru).
7. **F-334 = 95 (tetap; TIDAK TERUKUR untuk rentang ini — bukan +0) karena Mishbah TIDAK ADA.** Periksa bahwa mishbah2.txt memang berakhir di tengah AYAT 153 (len 1.385.717) dan bahwa hit 'AYAT 161' / 'AYAT 162' / 'AYAT 164' / 'AYAT 165' di berkas itu semuanya wilayah QS 3 (Ali 'Imran), bukan QS 4.
8. **D-1472 = 399/399 strong; kelima ayat strong juga di bawah normalizer lama.** Periksa terjemahan Shihab dan Muntakhab untuk 4:161–165 di surahquran (Shihab total 1.767 kar / 245 kata; Muntakhab 1.772 kar / 245 kata; Muntakhab +1 kar per ayat karena titik penutup).
9. **Bimas gagal ke-73; lubang 350 ayat (3:16–200 + 4:1–165).** Periksa bukti gagal di `bimas-4-161-webapi-verses.json` / `bimas-4-161-attempt.json` (403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a`) dan aritmetika lubang (345 + 5). Bayna.co 404, md5 `662745cf48938e41ed2c3885a512aef4`.
10. **Rujukan bernomor Hamka 10 BENAR / 1 diduga salah; Tahlili 13 BENAR.** Hamka: Maryam 19:11, an-Nahl 16:68, al-Qasas 28:7, al-An'am 6:112, Fushshilat 41:12, al-A'raf 7:160, asy-Syura 42:51, al-A'raf 7:143, Tha-Ha 20:13, 'Abasa 80:13–16 BENAR; al-An'am 6:64 diduga salah (seharusnya 6:84 — 6:64 tidak mengandung nama rasul sama sekali, sedangkan daftar nama-nama rasul ada di 6:84–86). Tahlili: 19:11, 28:7, 16:68, 6:112, 6:84, 6:85, 6:86, 11:120, 16:36, 35:24, 42:51, 20:134, 6:149 BENAR (kutipan Arab terverifikasi vs Tanzil; ejaan imla'i pada kutipan Tahlili adalah rendering, bukan perbedaan isi). Periksa kesemua nomor ayat terhadap Tanzil.

## Format jawaban

Untuk setiap klaim: nomor, status (COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA), bukti 1–3 baris. Akhiri dengan ringkasan: berapa COCOK, berapa TIDAK COCOK, berapa TIDAK DAPAT DIPERIKSA, dan klaim mana (bila ada) yang menurutmu perlu diperbaiki di dossier.
