# Prompt Crosscheck Gemini — QS 4 An-Nisa' 4:151–155

**Dossier:** `dossier-an-nisa-4-151-155.md` (rentang 4:151–155, 5 ayat).
**Tugas:** periksa 10 klaim di bawah ini secara independen terhadap sumber primer yang tersedia untukmu (Tanzil, QAC Leeds, Quran.com, surahquran, dan berkas-berkas kerja di `~/workspace/goals/qur-an-corpus-lab/hidden_files/`). Untuk setiap klaim jawab: **COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA** + bukti singkat (angka, kutipan, atau nama berkas). Jangan mengubah status TERVALIDASI/DRAF di dossier — crosscheck ini hanya perbandingan, bukan validasi.

## Klaim

1. **NTOK 8/17/37/19/22 = 103 token; karakter Arab 88/169/349/177/218 = 1.001.** Hitung token dan karakter Arab per ayat dari Tanzil (quran-uthmani-txt2.txt) dan bandingkan dengan §3.1.
2. **Waqf rentang ini 6 tanda** (ۚ ×5 di 151:4, 153:9, 153:22, 153:31, 155:13; ۗ ×1 di 152:13); kumulatif total s.d. 4:155 = 937; Surah 4 saja = 231. Periksa tanda-tanda waqf di teks Tanzil kelima ayat.
3. **Tahlili/Wajiz/Jalalayn/Mokhtasar: panjang 7.384/3.627/3.061/3.099 kar; 1.013/491/470/437 kata.** Periksa panjang teks keempat tafsir untuk 4:151–155 di surahquran (`surahquran-4-151-155-parsed.json`). Catatan: Tahlili 151 dan Wajiz 151 adalah teks gabung 150–151 (lihat klaim 9).
4. **Qurano ringkas = Wajiz** (rasio difflib 0,9579 / 0,9714 / 0,9541 / 0,9290 / 0,9735; perbedaan hanya tanda baca/spasi). Periksa kelima pasangan ringkas-vs-Wajiz di `qurano-4-151.html` … `qurano-4-155.html`.
5. **Mishbah AYAT 153 TERPOTONG di tengah kalimat** (proper 3.791 kar = terjemahan 468 + komentar 3.323) dan **mishbah2.txt berakhir di tengah AYAT 153; Mishbah 154–155 TIDAK ADA di sumber lokal** (D-5330). Periksa blok (1381588, 1385717) di mishbah2.txt dan tag pdftotext 'A Y A T 153' baris 24506.
6. **Hamka segmen 151 dimulai RAW 2168183 / NORM 2115673** (konvensi D-7165: tag_end+1 sesudah "(pangkal ayat 153)." — bukan awal tag). Periksa tag "(pangkal ayat 153)" di hamka02.txt dan isi di 2168183 ("Yaitu orang-orang Yahudi di Madinah. 'Supaya diturunkan kepada mereka sebuah…'").
7. **Hamka proper total RAW 14.692 / NORM 14.390 kar; segmen 155 adalah yang terpanjang (proper NORM 6.364 kar).** Periksa batas-batas segmen 151–155 di hamka02.txt (RAW: 151 (2168183, 2172006); 152 (2172006, 2173682); 153 (2173682, 2175533); 154 (2175533, 2176886); 155 (2176886, 2183478)).
8. **Saheeh International bersih 1.178 kar** (102/180/360/217/319) dengan 2 `<sup>` (keduanya 4:155); **R33 bersih 1.523 kar** (113/209/477/342/382) dengan 3 `<sup>` (153, 154, 155). Periksa kedua terjemahan di Quran.com API v4 (translation 20 dan resource 33).
9. **Tahlili 151 == Tahlili 150 verbatim (1.409 kar) dan Wajiz 151 == Wajiz 150 verbatim (723 kar)** — surahquran mengelompokkan 150–151 sebagai satu unit tafsir; panjang 151 BUKAN komentar independen. Periksa halaman surahquran 4:150 dan 4:151.
10. **Asbab 2 klaim, keduanya TAHAN DRAF** (Hamka 151: riwayat Ibnu Jarir dari Muhammad bin Ka'ab al-Qurazhy; Tahlili 153: riwayat Ibnu Jarir dan Ibnu Juraij); **qiraat 1 catatan varian DRAF** (Jalalayn 154: *taʿaddū* dengan idgham); **nasakh 0 klaim; E8 tetap TERBUKA.** Periksa hitungan 'malaikat' (Hamka 152 ×1, Mishbah 153 ×1), 'Jibril' (0×), 'membaca'/'dibaca' di segmen Hamka dan blok Mishbah rentang ini, dan konfirmasi tidak ada yang menyangkut ujaran malaikat 3:47.

## Format jawaban

Untuk setiap klaim: nomor, status (COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA), bukti 1–3 baris. Akhiri dengan ringkasan: berapa COCOK, berapa TIDAK COCOK, berapa TIDAK DAPAT DIPERIKSA, dan klaim mana (bila ada) yang menurutmu perlu diperbaiki di dossier.
