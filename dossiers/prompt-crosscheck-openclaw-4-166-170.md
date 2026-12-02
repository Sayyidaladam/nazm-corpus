# Prompt Crosscheck OpenClaw — QS 4 An-Nisa' 4:166–170

**Dossier:** `dossier-an-nisa-4-166-170.md` (rentang 4:166–170, 5 ayat).
**Tugas:** periksa 10 klaim di bawah ini secara independen terhadap sumber primer yang tersedia untukmu (Tanzil, QAC Leeds, Quran.com, surahquran, dan berkas-berkas kerja di `~/workspace/goals/qur-an-corpus-lab/hidden_files/`). Untuk setiap klaim jawab: **COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA** + bukti singkat (angka, kutipan, atau nama berkas). Jangan mengubah status TERVALIDASI/DRAF di dossier — crosscheck ini hanya perbandingan, bukan validasi.

## Klaim

1. **NTOK 13/11/12/11/23 = 70 token; karakter Arab 136/89/105/92/210 = 632.** Hitung token dan karakter Arab per ayat dari Tanzil (quran-uthmani-txt2.txt) dan bandingkan dengan §3.1. SHA-256 per ayat: 166 `c391b5612421f1d1744d605a0dffcf0b45982f52e09e4287fa9c2c61fb024d03`, 167 `6f817b827183c883a6584296e2f6a433ca90593a4749299069ac165ff94d420a`, 168 `855ca25919b014e67071b99c77b24a4d7034974a08b0dea73de3d74c1828e703`, 169 `52c989afa99c58fbd969a2be7063877f480f1859844295380ac1631457dfe28b`, 170 `7703df8bb37cf5636775b34f2272ef393f14f881eda950595e166d747bc31d5b`.
2. **Surah 4 s.d. 4:170 = 3.574 token; Juz 6 s.d. 4:170 = 393; total lab 13.171 + 29 kata Fatihah.** Periksa aritmetikanya terhadap nilai awal (Surah 4 s.d. 4:165 = 3.504; Juz 6 s.d. 4:165 = 323; total lab 13.101).
3. **1 akar baru: ṭ-r-q (168:12 *ṭarīqan*, 169:2 *ṭarīqa*); total akar lab 649 (639 TERVALIDASI, 10 DRAF).** Periksa bahwa akar ṭ-r-q belum pernah muncul di dossier-dossier sebelumnya (pola eksak `| ṭ-r-q |` di berkas .md hidden_files) dan bahwa ke-28 akar lainnya sudah pernah muncul.
4. **Lokus DRAF ada 8, semuanya DRAF-akar: 166:2 ʾ-l-h, 166:12 ʾ-l-h, 167:7 ʾ-l-h, 168:7 ʾ-l-h, 169:10 ʾ-l-h, 170:2 n-w-s, 170:15 ʾ-l-h, 170:21 ʾ-l-h.** Periksa kedelapan lokus di QAC. Catatan: tidak ada DRAF-bentuk/lema baru di rentang ini.
5. **Saksi ẓarf baru: TIDAK ADA; bebas berikutnya tetap 153.** Periksa bahwa *abadan* 169:6 (T, lema *abad*) memang berkonten (bukan saksi) menurut QAC, dan bahwa tidak ada lokus LOC di rentang ini.
6. **Mushaf: halaman 104, rukuk 84, hizb 11, rubʿ 42, juz 6 untuk kelima ayat; tidak ada batas baru.** Periksa batas-batas ini terhadap Quran.com / mushaf standar. Catatan: QC v4 kata-murni COCOK 5/5, strict 1/5 (hanya 168), 5/5 sesudah strip tatweel; AQC strip-U+06ED saja 5/5.
7. **F-334 = 95 (tetap; TIDAK TERUKUR untuk rentang ini — bukan +0) karena Mishbah TIDAK ADA.** Periksa bahwa mishbah2.txt memang berakhir di tengah AYAT 153 (len 1.385.717) dan bahwa hit 'AYAT 166' / 'AYAT 168' / 'AYAT 169' di berkas itu semuanya wilayah QS 3 (Ali 'Imran), bukan QS 4.
8. **D-1472 = 404/404 strong; kelima ayat strong juga di bawah normalizer lama.** Periksa terjemahan Shihab dan Muntakhab untuk 4:166–170 di surahquran (Shihab total 1.653 kar / 229 kata; Muntakhab 1.658 kar / 229 kata; Muntakhab +1 kar per ayat karena titik penutup).
9. **Bimas gagal ke-74; lubang 355 ayat (3:16–200 + 4:1–170).** Periksa bukti gagal di `bimas-4-161-webapi-verses.json` / `bimas-4-161-attempt.json` / `bimas-site-4-attempt-166-170.html` (403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a`) dan aritmetika lubang (350 + 5). Bayna.co 404, md5 `45004659b92820112cd7af65f239e703`.
10. **Rujukan Hamka: Lukas 1:43 DIDUGA SALAH NOMOR (untuk Lukas 1:36 + 1:41); rujukan lain BENAR.** Hamka segmen 169 mengutip Lukas 1:43 dengan isi "Elisabeth yang selama ini dalam keadaan mandul, dan suaminya Zakariyapun sudah amat tua, diapun telah mengandung pula, dan diri Elisabeth itupun dipenuhi oleh Ruhul-Gudus". Periksa isi Lukas 1:43, 1:36, dan 1:41 terhadap teks Terjemahan Baru. Rujukan lain yang diklaim BENAR: Maryam 19:21, Ulangan 18:15, Yohanes 1:19–21, Kejadian 6:6, Matius 1:18, Lukas 1:35, Lukas 1:37, dan "(ujung ayat 169/170/171/172)" — periksa kesemua nomor ayat terhadap Tanzil (Qur'an) dan TB (Alkitab).

## Format jawaban

Untuk setiap klaim: nomor, status (COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA), bukti 1–3 baris. Akhiri dengan ringkasan: berapa COCOK, berapa TIDAK COCOK, berapa TIDAK DAPAT DIPERIKSA, dan klaim mana (bila ada) yang menurutmu perlu diperbaiki di dossier.
