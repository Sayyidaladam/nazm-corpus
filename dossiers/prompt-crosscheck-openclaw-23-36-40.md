# Prompt Crosscheck OpenClaw — Dossier QS 23 Al-Mu'minun 23:36–40

Tolong verifikasi 10 klaim berikut terhadap sumber primer yang kamu miliki (Tanzil, QAC Leeds, Quran.com, Bimas, dan teks tafsir). **Ini crosscheck perbandingan saja, bukan validasi.** Untuk setiap klaim, jawab: BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI, beserta bukti singkat (kutipan atau angka). Jangan mengarang sumber; bila sumber tidak dapat diakses, katakan terus terang.

**Konteks:** dossier QS 23:36–40 (5 ayat, Juz 18 — penolakan kaum Hud terhadap janji kebangkitan; pengingkaran kehidupan selain dunia; tuduhan Hud mengada-adakan kebohongan terhadap Allah; doa Hud memohon pertolongan; janji Allah mereka tidak lama lagi menyesal — BUKAN pembuka surah; basmalah ada di 23:1, QS 23 tanpa muqatta'ah) dari lab korpus Al-Qur'an. Teks Arab HANYA dari Tanzil `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`). Morfologi dari QAC Leeds `wordmorphology.jsp`. Terjemahan Saheeh via Quran.com API v4 (terjemahan 20). Hamka dan Mishbah TIDAK ADA untuk QS 23 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah AYAT 153 QS 4).

## Klaim

1. **NTOK dan karakter Arab (Tanzil):** 23:36 = 4 token / 38 karakter; 23:37 = 10 / 84; 23:38 = 12 / 88; 23:39 = 5 / 38; 23:40 = 5 / 46. Total 36 token / 294 karakter (baris Tanzil terbelah 5/10/12/5/5 dikurangi token waqf 1/0/0/0/0). SHA-256 per ayat: 23:36 `305ee500793253f28a5a8e66e510028eaf8c1a1fa3c7fb44567dd9f745ae90ec`; 23:37 `49ce46509deab9f8ad6d3834f9e082c804707fc292f5c1ccfcf2fbb5ea8ba9cc`; 23:38 `91589618cb34e999388e02f4d8e89c6bc1d68a3e2d6ec3dda253ac182adea650`; 23:39 `ff3f3407b3fb254fdf7082a9aae74dc76a9aeb151fd34573ad018fbd0c00bc67`; 23:40 `4e80520f9a9d0d45fa0789e2c67a3358568a96c68c4c917aa185419537cc9853`. Baseline QS 23: mentah 1.091 − 4 basmalah − 37 tanda mandiri (waqf 37: U+06DA 19, U+06D6 15, U+06DE 2, U+06D9 1) = 1.050 (U+06D7/U+06DC/U+06D8/U+06DB/sajdah 0× di QS 23).

2. **QAC TIDAK menggabung apa pun; token QAC 36 = NTOK Tanzil 36** (4/10/12/5/5; QC v4 juga sama; indeks QAC = indeks Tanzil tanpa token waqf). Transliterasi memakai bentuk QAC; selisih skrip-vs-QAC total 7 (hifen/apostrof/hamzah/penggandaan syaddah semata).

3. **Akar baru: 0; lema benar-benar baru: 1; lokus DRAF 3; 'nama diri' 0; saksi ẓarf baru 0; waqf 1.** Lema baru: *hayhāta* (36:1, N akusatif tanpa akar QAC, DRAF). DRAF: *hayhāta* ×2, Allāh PN ×1. Penolakan saksi: *hayhāta* 36:1/36:2, *qalīlin* 40:3. Waqf 1 (۞1 di awal 23:36).

4. **Batas mushaf berubah:** rubʿ 137→138 pada 23:36; halaman 344, rukuk 297, hizb 35, juz 18 tetap (QC + AQC sepakat 5/5). Total 16 akar berbeda / 19 lema; 21 lokus berkonten (18 TERVALIDASI + 3 DRAF); 15 fungsi; 2 akar berlema ganda (ḥ-y-y, k-dh-b).

5. **QC v4 dan AQC:** QC kata murni 5/5; strict 4/5 (tatweel QC 1× di 40:5 vs Tanzil 0×); 5/5 sesudah strip tatweel. AQC strict 3/5 (23:36, 23:37, 23:39); strip-06ED+06E2 5/5; residu pasca-strip 0. AQC totals U+06ED 1 vs 0, U+06E2 1 vs 0, U+0621 0 vs 0, U+0654 0 vs 0. D-5839/D-6039 tidak ada lokus (HIDUP 0, DIVERGENSI 0).

6. **Qurano TERUKUR:** slug `23-al-mu-minun` 200 kelima ayat 36–40, canonical dan judul "Al-Mu'minun Ayat {v}" benar; kandidat `23-al-muminun`/`23-al-mukminun`/`23-muminun` 404 (146 byte) pada uji ayat 36; ringkas = Wajiz dengan rasio difflib kata 0,9464 / 0,9464 / 0,9464 / 0,8846 / 1,0000. Tanpa BLEED navigasi. Arab Qurano imla'i, bukan Uthmani.

7. **Paralelisme (D-1503):** strip-rub 98/773, keep-rub 97/772; 23:39 grup 2 bersama 23:26 (ayat utuh identik), ayat lain grup 1. Frasa unik 2-kata 11, 3-kata 12, total 23. Paralel penting: 23:37 *illā ḥayātunā l-dun'yā namūtu wanaḥyā* (6:29, 45:24); 23:38 *huwa illā rajulun* (23:25); 23:39 = 23:26.

8. **Rujukan dan duplikat:** Tahlili mengutip 0 rujukan bernomor. Duplikat keenam kolom tafsir: Wajiz 23:36 = 23:37 = 23:38 byte-identik (753 kar, satu blok tiga ayat diulang tiga kali); lima kolom lain tanpa duplikat; Wajiz 40 memuat isi ayat 41.

9. **D-1472 5/5 terjemahan-saja dan 5/5 teks utuh** ("( 1 )" 0× di kelima ayat). Rasio Shihab/R33-bersih 1,1493 / 1,5714 / 1,3065 / 1,9079 / 2,4559 — bernada tafsir/parafrasa. Shihab total 760 kar/113 kata; Muntakhab 770 kar/113 kata. Tanpa bleed kolom.

10. **Asbab; qiraat; E8.** Asbab: 0 kandidat (pola wajib brief semuanya 0 hit). Qiraat: 0 sub-lokus. Nasakh: tidak ada. E8 tetap TERBUKA ('malaikat' 0×, 'Jibril' 0×).

Jawab dalam Bahasa Indonesia, klaim per klaim, dengan bukti singkat.
