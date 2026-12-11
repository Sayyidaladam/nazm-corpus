# Prompt Crosscheck OpenClaw — Dossier QS 24 An-Nur 24:36–40

Tolong verifikasi 10 klaim berikut terhadap sumber primer yang kamu miliki (Tanzil, QAC Leeds, Quran.com, Bimas, dan teks tafsir). **Ini crosscheck perbandingan saja, bukan validasi.** Untuk setiap klaim, jawab: BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI, beserta bukti singkat (kutipan atau angka). Jangan mengarang sumber; bila sumber tidak dapat diakses, katakan terus terang.

**Konteks:** dossier QS 24:36–40 (5 ayat, Juz 18 — rumah-rumah yang dimuliakan dan disebut nama Allah; laki-laki yang tidak dilalaikan perdagangan; balasan terbaik dan karunia tanpa batas; fatamorgana amal orang kafir; kegelapan berlapis di lautan dalam — BUKAN pembuka surah; basmalah ada di 24:1, QS 24 tanpa muqatta'ah) dari lab korpus Al-Qur'an. Teks Arab HANYA dari Tanzil `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`). Morfologi dari QAC Leeds `wordmorphology.jsp`. Terjemahan Saheeh via Quran.com API v4 (terjemahan 20). Hamka dan Mishbah TIDAK ADA untuk QS 24 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah AYAT 153 QS 4).

## Klaim

1. **NTOK dan karakter Arab (Tanzil):** 24:36 = 14 token / 117 karakter; 24:37 = 19 / 177; 24:38 = 14 / 124; 24:39 = 22 / 217; 24:40 = 33 / 250. Total 102 token / 885 karakter (baris Tanzil terbelah 14/20/15/23/35 dikurangi token waqf 0/1/1/1/2). SHA-256 per ayat: 24:36 `b71d6a4570fa52aadd7ce565518e4580be002d7a1c0dbe19c3a8c927d6936ae3`; 24:37 `a7e73814502534fdb88438f7d7aab76c34e28b16bb9eb80271a68421f146896e`; 24:38 `af8db3956b02ea284e7fc783205a6e5e0ca46154a4a8f40702affbe78debaea0`; 24:39 `fc699e811a18c1e03077dc2da46100a776480d59146e5b2d384e7d1ca898ce3a`; 24:40 `dc70b3db520064e82074beb24812e85aad44787a1a64780fe4bb1095fc8a73e3`. Baseline QS 24: mentah 1.416 − 4 basmalah − 96 tanda mandiri (waqf: U+06DA 49, U+06D6 25, U+06D7 16, U+06D9 3, U+06DE 3) = 1.316 (U+06DC/U+06D8/U+06DB/sajdah 0× di QS 24).

2. **QAC TIDAK menggabung apa pun; token QAC 102 = NTOK Tanzil 102** (14/19/14/22/33; QC v4 juga sama; indeks QAC = indeks Tanzil tanpa token waqf). Transliterasi memakai bentuk QAC; selisih skrip-vs-QAC total 20 (hifen/apostrof/hamzah/penggandaan syaddah semata).

3. **Akar baru: 0; lema benar-benar baru: 5; lokus DRAF 9; 'nama diri' 0; saksi ẓarf baru 1; waqf 5.** Lema baru: *taqallaba* (37:16), *sarāb* (39:4), *qīʿah* (39:5), *ẓamʾān* (39:7), *lujjiyy* (40:5). DRAF: Allāh PN ×7, *ism* ×1, *aṣ-ṣalāh* ×1. Saksi: 3401 *ʿindahu* 39:17 LOC; penolakan *yawman* 37:15, *idhā* 39:10/40:18, *fawq* 40:9/40:12/40:16. Waqf 5 (ۙ1, ۗ3, ۚ1).

4. **Batas mushaf berubah:** halaman 354→355 pada 24:37; rukuk 305, hizb 36, rubʿ 142, juz 18 tetap (QC + AQC sepakat 5/5). Total 54 akar berbeda / 59 lema; 74 lokus berkonten (65 TERVALIDASI + 9 DRAF); 28 fungsi; 5 akar berlema ganda (dh-k-r, q-l-b, ʿ-m-l, sh-y-ʾ, ḥ-s-b).

5. **QC v4 dan AQC:** QC kata murni 5/5; strict 2/5 (tatweel QC 8× vs Tanzil 3×); 5/5 sesudah strip tatweel. AQC strict 0/5; strip-06ED+06E2 4/5; residu pasca-strip 1 lokus (36:14); norm per-lokus 5/5. AQC totals U+06ED 9 vs 1, U+06E2 6 vs 1, U+0621 5 vs 4, U+0654 2 vs 3. D-5839/D-6039 HIDUP 4 (37:12, 38:12, 39:8, 39:11), DIVERGENSI 1 (36:14).

6. **Qurano TERUKUR:** slug `24-an-nur` 200 kelima ayat 36–40, canonical dan judul "An-Nur Ayat {v}" benar; kandidat `24-an-noor`/`24-nur`/`24-al-nur` 404 (548 byte) pada uji ayat 36; ringkas = Wajiz dengan rasio difflib kata 0,9744 / 1,0000 / 1,0000 / 0,9860 / 0,9717. Tanpa BLEED navigasi. Arab Qurano imla'i, bukan Uthmani.

7. **Paralelisme (D-1503):** strip-rub 98/773, keep-rub 97/772; kelima ayat grup 1. Frasa unik 2-kata 63, 3-kata 78, total 141. Paralel penting: 24:37 *wa-iqāmi l-ṣalati waītāi l-zakati* (21:73); 24:38 *liyajziyahumu l-lahu aḥsana* (9:121); 24:39 *wal-lahu sarīʿu l-ḥisābi* (2:202); 24:40 *lahu nūran* (6:122).

8. **Rujukan dan duplikat:** Tahlili mengutip 7 rujukan unik (63:9, 62:9, 62:10, 76:10-12, 6:160, 25:23, 14:27). Duplikat keenam kolom tafsir: Tahlili 24:36 = 24:37 byte-identik (4.004 kar, satu blok dua ayat diulang dua kali); lima kolom lain tanpa duplikat.

9. **D-1472 5/5 terjemahan-saja dan 5/5 teks utuh** ("( 1 )" 2× di 24:39 sebagai catatan kaki fatamorgana sesudah 871 kar terjemahan, 0× di empat ayat lain). Rasio Shihab/R33-bersih 1,3851 / 2,1748 / 1,2390 / 4,8619 / 2,9006 — bernada tafsir/parafrasa. Shihab total 3.669 kar/516 kata; Muntakhab 3.674 kar/516 kata. Tanpa bleed kolom.

10. **Asbab; qiraat; E8.** Asbab: 0 kandidat (pola wajib brief semuanya 0 hit). Qiraat: 1 sub-lokus (Jalalayn bacaan aktif/pasif *yusabbiḥu* 36:10). Nasakh: tidak ada. E8 tetap TERBUKA ('malaikat' 1× Zabaniah bukan ujaran, 'Jibril' 0×).

Jawab dalam Bahasa Indonesia, klaim per klaim, dengan bukti singkat.
