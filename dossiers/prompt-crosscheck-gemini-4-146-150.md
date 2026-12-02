# Prompt Crosscheck Gemini — QS 4 An-Nisa' 4:146–150

**Dossier:** `dossier-an-nisa-4-146-150.md` (rentang 4:146–150, 5 ayat).
**Tugas:** periksa 10 klaim di bawah ini secara independen terhadap sumber primer yang tersedia untukmu (Tanzil, QAC Leeds, Quran.com, surahquran, dan berkas-berkas kerja di `~/workspace/goals/qur-an-corpus-lab/hidden_files/`). Untuk setiap klaim jawab: **COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA** + bukti singkat (angka, kutipan, atau nama berkas). Jangan mengubah status TERVALIDASI/DRAF di dossier — crosscheck ini hanya perbandingan, bukan validasi.

## Klaim

1. **NTOK 18/11/14/14/22 = 79 token; karakter Arab 189/99/113/102/211 = 714.** Hitung token dan karakter Arab per ayat dari Tanzil (quran-uthmani-txt2.txt) dan bandingkan dengan §3.1.
2. **Waqf rentang ini 4 tanda** (ۖ ×1 di 146, ۚ ×2 di 147 dan 148, ۞ ×1 di awal 148); kumulatif total s.d. 4:150 = 931; Surah 4 saja = 225. Periksa tanda-tanda waqf di teks Tanzil kelima ayat.
3. **Tahlili/Wajiz/Jalalayn/Mokhtasar: panjang 6.867/2.953/1.976/2.291 kar; 929/399/300/308 kata.** Periksa panjang teks keempat tafsir untuk 4:146–150 di surahquran (`surahquran-4-146-150-parsed.json`).
4. **Qurano ringkas = Wajiz** (rasio difflib 1,0000 / 0,9764 / 1,0000 / 1,0000 / 0,9579; perbedaan hanya tanda baca/spasi). Periksa kelima pasangan ringkas-vs-Wajiz di `qurano-4-146.html` … `qurano-4-150.html`.
5. **Mishbah AYAT 150–151 adalah satu blok gabung** (terjemahan 150+151 digabung, 408 kar; proper 6.546 kar) dan **AYAT 151 tidak punya tag di mishbah2.txt**. Periksa blok (1373161, 1380098) di mishbah2.txt dan tag pdftotext 'A Y A T 15 0 -15 1' baris 24358.
6. **Hamka segmen 146 dimulai RAW 2135914 / NORM 2084262** (konvensi D-7165: tag_end+1 sesudah "(pangkal ayat 148)." — bukan awal tag 2135895). Periksa tag "(pangkal ayat 148)" di hamka02.txt dan isi di 2135914 (" Kalau dikatakan Allah tidak suka…").
7. **Hamka proper total RAW 31.388 / NORM 30.532 kar; segmen 147 adalah yang terpanjang (proper NORM 12.591 kar).** Periksa batas-batas segmen 146–150 di hamka02.txt (RAW: 146 (2135914, 2141905); 147 (2141905, 2155172); 148 (2155172, 2156990); 149 (2156990, 2159100); 150 (2159100, 2168183)).
8. **Saheeh International bersih 788 kar** (208/135/121/117/207) dengan 2 `<sup>` (4:147 dan 4:149); **R33 bersih 1.002 kar** (295/105/151/148/303) dengan 4 `<sup>`. Periksa kedua terjemahan di Quran.com API v4 (translation 20 dan resource 33).
9. **Shihab-148 anomali: 3.351 kar / 455 kata** — bagian "Terjemahan - Muhammad Quraish Shihab" untuk 148 berisi terjemahan 148 + uraian lanjutan + ekor yang mengutip terjemahan 149, bukan terjemahan satu ayat. Periksa halaman surahquran 4:148.
10. **Asbab 0 klaim; qiraat 0 catatan varian; nasakh 0 klaim; E8 tetap TERBUKA.** Periksa hitungan 'malaikat' (Hamka 147 ×4, Mishbah 150 ×1), 'Jibril' (0×), 'membaca'/'dibaca' di segmen Hamka dan blok Mishbah rentang ini, dan konfirmasi tidak ada yang menyangkut ujaran malaikat 3:47.

## Format jawaban

Untuk setiap klaim: nomor, status (COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA), bukti 1–3 baris. Akhiri dengan ringkasan: berapa COCOK, berapa TIDAK COCOK, berapa TIDAK DAPAT DIPERIKSA, dan klaim mana (bila ada) yang menurutmu perlu diperbaiki di dossier.
