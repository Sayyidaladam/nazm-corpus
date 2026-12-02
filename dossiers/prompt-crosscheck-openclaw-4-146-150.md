# Prompt Crosscheck OpenClaw — QS 4 An-Nisa' 4:146–150

**Dossier:** `dossier-an-nisa-4-146-150.md` (rentang 4:146–150, 5 ayat).
**Tugas:** periksa 10 klaim di bawah ini secara independen terhadap sumber primer yang tersedia untukmu (Tanzil, QAC Leeds, Quran.com, surahquran, dan berkas-berkas kerja di `~/workspace/goals/qur-an-corpus-lab/hidden_files/`). Untuk setiap klaim jawab: **COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA** + bukti singkat (angka, kutipan, atau nama berkas). Jangan mengubah status TERVALIDASI/DRAF di dossier — crosscheck ini hanya perbandingan, bukan validasi.

## Klaim

1. **NTOK 18/11/14/14/22 = 79 token.** Hitung token per ayat dari Tanzil (quran-uthmani-txt2.txt) dan bandingkan dengan §3.1.
2. **Surah 4 s.d. 4:150 = 3.231 token; Juz 5 s.d. 4:147 = 2.579; Juz 6 s.d. 4:150 = 50; total lab 12.828 + 29 kata Fatihah.** Periksa aritmetikanya terhadap nilai awal (Surah 4 s.d. 4:145 = 3.152; Juz 5 s.d. 4:145 = 2.550; total lab 12.749).
3. **0 akar baru; total akar lab tetap 645 (635 TERVALIDASI, 10 DRAF).** Periksa bahwa ke-34 akar di tabel §4 (§4) sudah pernah muncul di dossier-dossier sebelumnya (pola `| akar |` di berkas .md hidden_files).
4. **Dua saksi ẓarf baru: saksi 150 = *bayna* 4:150:9 dan saksi 151 = *bayna* 4:150:20 (LOC, akar b-y-n).** Periksa kedua lokus di QAC Leeds: apakah *bayna* memang bertanda LOC dan berakar b-y-n di kedua posisi itu.
5. **Lokus DRAF ada 10, semuanya akar ʾ-l-h** (146:6, 146:9, 146:15, 147:3, 147:9, 148:3, 148:12, 149:11, 150:4, 150:10). Periksa kesepuluh lokus di QAC.
6. **Mushaf: halaman 101 (146–147) → halaman 102 BARU (148–150); rukuk 82; hizb 10 → 11 BARU; rubʿ 40 → 41 BARU; juz 5 → 6 BARU mulai 4:148.** Periksa batas-batas ini terhadap Quran.com / mushaf standar.
7. **F-334 = 95 (90 + 5: 148→1, 149→4, 150→0; 146–147 tidak dapat diukur).** Periksa 8-gram baru 148 ("orang-orang munafik dan keburukan sifat mereka. Uraian itu") dan 4 jendela 8-gram baru 149 ("sehingga tidak ada yang mengetahuinya kecuali Allah, atau memaafkan sesuatu kesalahan") — apakah rangkaian itu benar-benar muncul di Wajiz 148/149 dan di komentar Mishbah 148/149.
8. **D-1472 = 383/384 strong; ayat 150 tidak strong hanya karena koma penutup Muntakhab** (`sh150 + ',' == mu150` True). Periksa terjemahan Shihab-150 dan Muntakhab-150 di surahquran: apakah satu-satunya perbedaan memang koma penutup.
9. **Bimas gagal ke-70; lubang 335 ayat (3:16–200 + 4:1–150).** Periksa bukti gagal di `bimas-4-146-webapi-verses.json` / `bimas-4-146-attempt.json` (403, 34 byte) dan aritmetika lubang (330 + 5).
10. **Rujukan bernomor 5 BENAR / 0 salah** (Tahlili: Ibrāhīm/14:7; Mishbah: QS. an-Nur 24:19, QS. al-Baqarah 2:194, QS. Ali Imran 3:134, QS. Fushshilat 41:34; Hamka 0). Periksa kelima nomor ayat terhadap Tanzil: apakah isi ayat yang dirujuk cocok dengan konteks penafsiran yang dicatat di §5.2–§5.3.

## Format jawaban

Untuk setiap klaim: nomor, status (COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA), bukti 1–3 baris. Akhiri dengan ringkasan: berapa COCOK, berapa TIDAK COCOK, berapa TIDAK DAPAT DIPERIKSA, dan klaim mana (bila ada) yang menurutmu perlu diperbaiki di dossier.
