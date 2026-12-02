# Prompt Crosscheck OpenClaw — QS 4 An-Nisa' 4:151–155

**Dossier:** `dossier-an-nisa-4-151-155.md` (rentang 4:151–155, 5 ayat).
**Tugas:** periksa 10 klaim di bawah ini secara independen terhadap sumber primer yang tersedia untukmu (Tanzil, QAC Leeds, Quran.com, surahquran, dan berkas-berkas kerja di `~/workspace/goals/qur-an-corpus-lab/hidden_files/`). Untuk setiap klaim jawab: **COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA** + bukti singkat (angka, kutipan, atau nama berkas). Jangan mengubah status TERVALIDASI/DRAF di dossier — crosscheck ini hanya perbandingan, bukan validasi.

## Klaim

1. **NTOK 8/17/37/19/22 = 103 token.** Hitung token per ayat dari Tanzil (quran-uthmani-txt2.txt) dan bandingkan dengan §3.1.
2. **Surah 4 s.d. 4:155 = 3.334 token; Juz 6 s.d. 4:155 = 153; total lab 12.931 + 29 kata Fatihah.** Periksa aritmetikanya terhadap nilai awal (Surah 4 s.d. 4:150 = 3.231; Juz 6 s.d. 4:150 = 50; total lab 12.828).
3. **1 akar baru: ṭ-b-ʿ (155:15); total akar lab 646 (636 TERVALIDASI, 10 DRAF).** Periksa bahwa akar ṭ-b-ʿ belum pernah muncul di dossier-dossier sebelumnya (pola eksak `| akar |` di berkas .md hidden_files) dan bahwa ke-51 akar lainnya sudah pernah muncul.
4. **Satu saksi ẓarf baru: saksi 152 = *bayna* 4:152:7 (LOC, akar b-y-n).** Periksa lokus ini di QAC Leeds: apakah *bayna* memang bertanda LOC dan berakar b-y-n di posisi itu.
5. **Lokus DRAF ada 5, semuanya akar ʾ-l-h** (152:3, 152:15, 153:18, 155:6, 155:16). Periksa kelima lokus di QAC.
6. **Mushaf: halaman 102 (151–154) → halaman 103 BARU (155); rukuk 82 (151–152) → rukuk 83 BARU (153–155); hizb 11; rubʿ 41; juz 6.** Periksa batas-batas ini terhadap Quran.com / mushaf standar.
7. **F-334 = 95 (tetap; observasi parsial 153 — 0 8-gram bersama Wajiz-153 — TIDAK dihitung karena metode terkunci mensyaratkan blok Mishbah utuh; 154–155 tidak dapat diukur karena Mishbah tidak ada).** Periksa blok Mishbah 153 yang terpotong di mishbah2.txt (berakhir di tengah kalimat "…tetapi dalam arti") dan konfirmasi mishbah2.txt memang berakhir di tengah AYAT 153.
8. **D-1472 = 389/389 strong; kelima ayat strong juga di bawah normalizer lama.** Periksa terjemahan Shihab dan Muntakhab untuk 4:151–155 di surahquran (Shihab total 2.320 kar / 316 kata; Muntakhab 2.325 kar / 316 kata; Muntakhab +1 kar per ayat karena titik penutup).
9. **Bimas gagal ke-71; lubang 340 ayat (3:16–200 + 4:1–155).** Periksa bukti gagal di `bimas-4-151-webapi-verses.json` / `bimas-4-151-attempt.json` (403, 34 byte) dan aritmetika lubang (335 + 5).
10. **Rujukan bernomor 4 BENAR / 1 diduga salah** (Hamka: al-Baqarah 2:63 dan 2:93 BENAR; Tahlili: al-An'ām 6:7 dan al-Baqarah 2:65 BENAR — keduanya dikutip Arab dan terverifikasi vs Tanzil; Hamka: al-A'raf 7:170 diduga salah, seharusnya 7:171). Periksa kelima nomor ayat terhadap Tanzil: apakah isi ayat yang dirujuk cocok dengan konteks penafsiran yang dicatat di §5.1 dan §5.3; khususnya apakah 7:170 tentang gunung atau bukan, dan apakah 7:171 tentang gunung.

## Format jawaban

Untuk setiap klaim: nomor, status (COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA), bukti 1–3 baris. Akhiri dengan ringkasan: berapa COCOK, berapa TIDAK COCOK, berapa TIDAK DAPAT DIPERIKSA, dan klaim mana (bila ada) yang menurutmu perlu diperbaiki di dossier.
