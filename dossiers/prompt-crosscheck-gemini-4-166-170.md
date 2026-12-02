# Prompt Crosscheck Gemini — QS 4 An-Nisa' 4:166–170

**Dossier:** `dossier-an-nisa-4-166-170.md` (rentang 4:166–170, 5 ayat).
**Tugas:** periksa 10 klaim di bawah ini secara independen terhadap sumber primer yang tersedia untukmu (Tanzil, QAC Leeds, Quran.com, surahquran, dan berkas-berkas kerja di `~/workspace/goals/qur-an-corpus-lab/hidden_files/`). Untuk setiap klaim jawab: **COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA** + bukti singkat (angka, kutipan, atau nama berkas). Jangan mengubah status TERVALIDASI/DRAF di dossier — crosscheck ini hanya perbandingan, bukan validasi.

## Klaim

1. **NTOK 13/11/12/11/23 = 70 token; karakter Arab 136/89/105/92/210 = 632.** Hitung token dan karakter Arab per ayat dari Tanzil (quran-uthmani-txt2.txt) dan bandingkan dengan §3.1.
2. **1 akar baru: ṭ-r-q; total akar lab 649 (639 TERVALIDASI, 10 DRAF).** Periksa bahwa akar ṭ-r-q belum pernah muncul di dossier-dossier sebelumnya (pola eksak `| ṭ-r-q |` di berkas .md hidden_files).
3. **Lokus DRAF ada 8: 166:2, 166:12, 167:7, 168:7, 169:10, 170:15, 170:21 (ʾ-l-h) dan 170:2 (n-w-s).** Periksa kedelapan lokus di QAC. Catatan: *nās* 170:2 DRAF menurut §11 A2; ʾ-l-h DRAF-akar.
4. **Morfologi 70/70; 45 berkonten (37 TERVALIDASI + 8 DRAF) + 25 fungsi; 29 akar; 32 lema.** Periksa hitungan kelas: berkonten V 18, N 16, ADJ 3, PN 7, T 1; fungsi P 9, ACC 2, REL 3, CERT 2, NEG 1, CONJ 1, EXP 1, PN 1, DEM 1, VOC 1, REM 1, RSLT 1, AMD 1. Periksa khususnya: *illā* 169:1 EXP, *fa-inna* 170:14 RSLT, *wa-in* 170:12 REM, *walā* 168:10 CONJ, *yāayyuhā* 170:1 VOC, *jahannama* 169:3 PN fungsi, *lākini* 166:1 AMD.
5. **Tahlili/Wajiz 168 = 169 (blok gabungan).** Periksa di surahquran bahwa blok Tahlili (1.412 kar) dan blok Wajiz (388 kar) untuk 168 dan 169 identik — Kemenag memperlakukan 168–169 sebagai satu unit tafsir. Total tanpa hitung-ganda: Tahlili 6.862 kar / 951 kata; Wajiz 1.558 kar / 212 kata.
6. **Blok kutipan-maju matn 171–173 di segmen Hamka 168 (tafsir ayat 170): 1.879 kar norm, termasuk garbled OCR 516 kar.** Periksa di `hamka02.txt` (RAW 2336332–2347885) bahwa matn ayat 171–173 dikutip maju di dalam segmen ini, dan periksa perkiraan panjang bloknya. Garbled 40 kar juga ada di segmen 166 sebelum kutipan hadis tentang doa orang yang dianiaya.
7. **Segmen Hamka 169 (tafsir ayat 171) terpanjang di rentang ini: RAW 22.023 / NORM 21.593 (proper 21.795 / 21.366).** Periksa koordinat segmen Hamka: 166 RAW (2333182, 2334083); 167 (2334083, 2336332); 168 (2336332, 2347885); 169 (2347885, 2369908); 170 (2369908, 2371715). Batas segmen = tag_end+1 (D-7165).
8. **"(pangkal ayat 168)" dan "(ujung ayat 168)" TIDAK ADA di wilayah QS 4; "(ujung ayat 173)" 0× di seluruh berkas.** Periksa di `hamka02.txt` bahwa kedua tag 168 hanya ada di wilayah QS 3, dan bahwa "(ayat 168)." ada di RAW 2333171 sebagai jangkar penutup segmen 165.
9. **D-1472 = 404/404 strong (399 + 5).** Periksa terjemahan Shihab dan Muntakhab untuk 4:166–170 di surahquran (Shihab total 1.653 kar / 229 kata; Muntakhab 1.658 kar / 229 kata; Muntakhab +1 kar per ayat). Rasio Shihab vs R33: 1,7487 / 1,3178 / 2,2988 / 1,2143 / 1,9813.
10. **Qurano ringkas = Wajiz.** Rasio difflib ringkas vs Wajiz: 0,8750 / 0,9677 / 0,9455 / 0,9455 / 0,9875 (panjang 355 vs 353; 243 vs 243; 390 vs 388; 390 vs 388; 574 vs 574). Periksa bahwa perbedaannya hanya tanda baca/spasi. Catatan: qurano ringkas 169 juga menduplikasi 168 (390 kar).

## Format jawaban

Untuk setiap klaim: nomor, status (COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA), bukti 1–3 baris. Akhiri dengan ringkasan: berapa COCOK, berapa TIDAK COCOK, berapa TIDAK DAPAT DIPERIKSA, dan klaim mana (bila ada) yang menurutmu perlu diperbaiki di dossier.
