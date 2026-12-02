# Prompt Crosscheck Gemini — QS 4 An-Nisa' 4:171–176

**Dossier:** `dossier-an-nisa-4-171-176.md` (rentang TERAKHIR QS 4, 4:171–176, 6 ayat).
**Tugas:** periksa 10 klaim di bawah ini secara independen terhadap sumber primer yang tersedia untukmu (Tanzil, QAC Leeds, Quran.com, surahquran, dan berkas-berkas kerja di `~/workspace/goals/qur-an-corpus-lab/hidden_files/`). Untuk setiap klaim jawab: **COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA** + bukti singkat (angka, kutipan, atau nama berkas). Jangan mengubah status TERVALIDASI/DRAF di dossier — crosscheck ini hanya perbandingan, bukan validasi.

## Klaim

1. **NTOK 53/18/26/11/15/50 = 173 token; karakter Arab 468/182/261/104/153/426 = 1.594.** Hitung token dan karakter Arab per ayat dari Tanzil (quran-uthmani-txt2.txt) dan bandingkan dengan §3.1.
2. **2 akar baru: gh-l-w dan n-k-f; total akar lab 651 (641 TERVALIDASI, 10 DRAF).** Periksa bahwa akar gh-l-w dan n-k-f belum pernah muncul di dossier-dossier sebelumnya (pola eksak `| gh-l-w |` dan `| n-k-f |` di berkas .md hidden_files).
3. **Lokus DRAF ada 14: ʾ-l-h ×12, n-w-s ×1 (174:2 *l-nāsu*), ṣ-r-ṭ ×1 (175:14 *ṣirāṭan*).** Periksa keempat belas lokus di QAC. Catatan: *nās* DRAF menurut §11 A2; ṣ-r-ṭ akar DRAF Fatihah §10.
4. **Morfologi 173/173; 109 berkonten (95 TERVALIDASI + 14 DRAF) + 64 fungsi; 74 akar; 83 lema.** Periksa hitungan kelas: berkonten N 54, V 40, PN 11, ADJ 4; fungsi P 25, CONJ 10, COND 5, PN 5, SUB 3, REM 3, REL 2, NEG 2, ACC 2, RSLT 2, PRO 1, RES 1, CIRC 1, VOC 1, CERT 1. Periksa khususnya: *yāahla* 171:1 N, *lā* 171:3 PRO, *illā* 171:11 RES, *khayran* 171:33 N, *fa-ammā* 173:1 REM vs 175:1 CONJ, *alladhīna* 173:2 COND, *laysa* 176:10 V, *l-masīḥu* 171:14 PN fungsi, *mus'taqīman* 175:15 ADJ.
5. **Segmen Hamka 171–174 adalah empat segmen terakhir QS 4; segmen 174 (tafsir ayat 176) berakhir di ujung paragraf penutup surah "adanya." RAW 2398060 / NORM 2340530; sesudahnya hanya back-matter penerbit (mulai RAW 2398064).** Periksa koordinat segmen Hamka: 171 RAW (2371715, 2375798); 172 (2375798, 2385487); 173 (2385487, 2388634); 174 (2388634, 2398060). Batas segmen = tag_end+1 (D-7165).
6. **Blok kutipan-maju matn 174–175 di segmen 171 (tafsir ayat 173): 520 kar norm, termasuk garbled OCR 155 kar dalam 12 bentang + 16 kar debris garbled sebelum blok. Blok kutipan-maju matn 176 di segmen 173 (tafsir ayat 175): 916 kar norm, garbled 132 kar dalam 5 bentang.** Periksa di `hamka02.txt` bahwa matn ayat 174–175 dan 176 dikutip maju di dalam segmen-segmen itu, dan periksa perkiraan panjang bloknya.
7. **"(ujung ayat 173)" 0× di seluruh berkas; "(pangkal ayat 173)" 2× di seluruh berkas (800937 QS 3, 2371696 ekor segmen 170), 0× di wilayah rentang ini.** Periksa di `hamka02.txt` bahwa "(ayat 173)." ada di RAW 2373454 sebagai jangkar di dalam tafsir 173, dan bahwa "(ayat 174).", "(ayat 175).", "(ayat 176)." masing-masing 0×.
8. **D-1472 = 409/410 strong (404 + 5); 4:172 TIDAK strong.** Periksa terjemahan Shihab dan Muntakhab untuk 4:171–176 di surahquran (Shihab total 3.738 kar / 528 kata; Muntakhab 3.745 kar / 528 kata; Muntakhab +1 kar per ayat). Rasio Shihab vs R33: 1,1871 / 1,1042 / 1,3150 / 1,4121 / 1,3256 / 2,0101.
9. **Qurano ringkas = Wajiz.** Rasio difflib ringkas vs Wajiz: 0,9700 / 0,9703 / 1,0000 (173 sama persis) / 0,9624 / 0,9686 / 0,9740 (panjang 1.668 vs 1.668; 717 vs 715; 915 vs 915; 468 vs 467; 567 vs 566; 1.509 vs 1.506). Periksa bahwa perbedaannya hanya tanda baca/spasi.
10. **Rekap penutup QS 4: token QS 4 = 3.747; akar berbeda QS 4 = 462; total akar lab 651; saksi bebas berikutnya 153; D-1472 akhir 409/410; F-334 akhir 95; waqf QS 4 = 266; Juz 6 bagian QS 4 = 566 token.** Periksa angka-angka ini terhadap `morph-table-4-*.json` (jumlah token 3.747, 176 ayat) dan dossier-dossier sebelumnya.

## Format jawaban

Untuk setiap klaim: nomor, status (COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA), bukti 1–3 baris. Akhiri dengan ringkasan: berapa COCOK, berapa TIDAK COCOK, berapa TIDAK DAPAT DIPERIKSA, dan klaim mana (bila ada) yang menurutmu perlu diperbaiki di dossier.
