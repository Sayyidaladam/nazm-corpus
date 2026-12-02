# Prompt Crosscheck Gemini — QS 4 An-Nisa' 4:156–160

**Dossier:** `dossier-an-nisa-4-156-160.md` (rentang 4:156–160, 5 ayat).
**Tugas:** periksa 10 klaim di bawah ini secara independen terhadap sumber primer yang tersedia untukmu (Tanzil, QAC Leeds, Quran.com, surahquran, dan berkas-berkas kerja di `~/workspace/goals/qur-an-corpus-lab/hidden_files/`). Untuk setiap klaim jawab: **COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA** + bukti singkat (angka, kutipan, atau nama berkas). Jangan mengubah status TERVALIDASI/DRAF di dossier — crosscheck ini hanya perbandingan, bukan validasi.

## Klaim

1. **NTOK 6/34/8/14/14 = 76 token; karakter Arab 63/277/66/125/128 = 659; waqf 5 tanda** (ۚ ×4 di 157:16, 157:23, 157:31, 158:4; ۖ ×1 di 159:9); kumulatif total s.d. 4:160 = 942; Surah 4 saja = 236. Periksa token, karakter, dan tanda-tanda waqf di teks Tanzil kelima ayat.
2. **Codepoint Tanzil rentang ini:** syaddah 24, dagger-alif 6, waslah 13, maddah 0, sukun 35, U+06DF 2, fathatan 7, kasratan 4, dammatan 0, U+06E2 1, U+06E6 3, U+0654 0, tatweel 0, U+0621 0. Periksa per kata (lokus QAC) dan bandingkan dengan §3.2.
3. **Tahlili/Wajiz/Jalalayn/Mokhtasar: panjang 7.387/3.067/2.500/2.067 kar; 1.075/414/380/280 kata; karakter Arab Tahlili 557 kar** (95/0/100/183/179). Periksa panjang teks keempat tafsir untuk 4:156–160 di surahquran (`surahquran-4-156-160-parsed.json`). Catatan: Wajiz 158 adalah teks gabung 157–158 (lihat klaim 8).
4. **Qurano ringkas = Wajiz** (rasio difflib 0,9610 / 0,9490 / 0,9490 / 0,9545 / 0,9500; perbedaan hanya tanda baca/spasi). Periksa kelima pasangan ringkas-vs-Wajiz di `qurano-4-156.html` … `qurano-4-160.html`.
5. **Hamka segmen 156 dimulai RAW 2183478 / NORM 2130666** (konvensi D-7165: tag_end+1 sesudah "(pangkal ayat 158)." — bukan awal tag). Periksa tag "(pangkal ayat 158)" di hamka02.txt dan isi di 2183478 ("Kalimat bal di sini, yang berarti bahkan, di sini digunakan sebagai bantahan…").
6. **Hamka proper total RAW 127.893 / NORM 125.095 kar; segmen 157 adalah yang terpanjang di rentang ini (proper RAW 110.681 / NORM 108.302 kar; 19 header halaman 1513–1549).** Periksa batas-batas segmen 156–160 di hamka02.txt (RAW: 156 (2183478, 2187695); 157 (2187695, 2299106); 158 (2299106, 2301618); 159 (2301618, 2307758); 160 (2307758, 2312856)).
7. **Saheeh International bersih 905 kar** (86/374/81/187/177) dengan 3 `<sup>` (156, 157, 159); **R33 bersih 1.067 kar** (114/522/82/163/186) dengan 3 `<sup>` (157, 158, 159); **pra-2019 1.134 kar** (108/544/115/164/203); **rasio difflib R33 vs pra-2019 0,5000 / 0,6197 / 0,4000 / 0,5098 / 0,5098**. Periksa ketiga terjemahan di Quran.com API v4 (translation 20 dan resource 33) dan AlQuranCloud `id.indonesian`. Tanda akhir: R33 157 berakhir "," sedangkan pra-2019 berakhir ".".
8. **Wajiz 158 == Wajiz 157 verbatim (959 kar)** — surahquran mengelompokkan 157–158 sebagai satu unit tafsir; panjang 158 BUKAN komentar independen. Periksa halaman surahquran 4:157 dan 4:158.
9. **Asbab 1 klaim, TAHAN DRAF** (Hamka 160: riwayat Ibnu Ishaq dan al-Bayhaqi dalam *Ad-Dala'il* dari Ibnu Abbas — Abdullah bin Salam beserta Usaid bin Sya'ah dan Tsa'labah bin Sya'ah sebagai rujukan 4:162); **qiraat 0 catatan varian; nasakh 0 klaim; E8 tetap TERBUKA.** Periksa hitungan 'malaikat' (Hamka 157 ×18, Hamka 160 ×2, Tahlili 156 ×1, Jalalayn 159 ×1), 'Jibril' (0×), 'membaca'/'dibaca'/'bacaan' di segmen Hamka rentang ini, dan konfirmasi tidak ada yang menyangkut ujaran malaikat 3:47.
10. **Tag Hamka: "(ujung ayat 159)" 0× bersih di seluruh berkas, 2× terbelah baris** (740482 wilayah QS 3 + 2188792 wilayah QS 4); **"(pangkal ayat 159)" QS4 di 2187676; "(ayat 160)." 0× di seluruh berkas; blok kutipan-maju matn 160–162 di akhir segmen 157 dan blok garbled matn 166 di segmen 160 adalah bagian proper, bukan derau.** Periksa tag-tag itu di hamka02.txt dan blok kutipan-maju di ujung segmen 157 (RAW 2298946–2299106) dan segmen 160.

## Format jawaban

Untuk setiap klaim: nomor, status (COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA), bukti 1–3 baris. Akhiri dengan ringkasan: berapa COCOK, berapa TIDAK COCOK, berapa TIDAK DAPAT DIPERIKSA, dan klaim mana (bila ada) yang menurutmu perlu diperbaiki di dossier.
