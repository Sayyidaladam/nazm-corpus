# Prompt Crosscheck OpenClaw — Dossier QS 19 Maryam 19:36–40

Tolong verifikasi 10 klaim berikut terhadap sumber primer yang kamu miliki (Tanzil, QAC Leeds, Quran.com, Bimas, dan teks tafsir). **Ini crosscheck perbandingan saja, bukan validasi.** Untuk setiap klaim, jawab: BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI, beserta bukti singkat (kutipan atau angka). Jangan mengarang sumber; bila sumber tidak dapat diakses, katakan terus terang.

**Konteks:** dossier QS 19:36–40 (5 ayat, Juz 16 — penutup ucapan Isa: Allah Tuhanku dan Tuhanmu, sembahlah Dia, jalan lurus; perselisihan golongan; pendengaran/penglihatan tajam di hari datang kepada Kami; peringatan hari penyesalan; Kami mewarisi bumi — BUKAN pembuka surah; basmalah dan muqatta'ah Kāf-Hā-Yā-ʿAyn-Ṣād ada di 19:1) dari lab korpus Al-Qur'an. Teks Arab HANYA dari Tanzil `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`). Morfologi dari QAC Leeds `wordmorphology.jsp`. Terjemahan Saheeh via Quran.com API v4 (terjemahan 20). Hamka dan Mishbah TIDAK ADA untuk QS 19 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah AYAT 153 QS 4).

## Klaim

1. **NTOK dan karakter Arab (Tanzil):** 19:36 = 8 token / 77 karakter; 19:37 = 11 / 102; 19:38 = 11 / 101; 19:39 = 12 / 97; 19:40 = 8 / 71. Total 50 token / 448 karakter (baris Tanzil terbelah 9/12/12/12/8 dikurangi token waqf 1/1/1/0/0). SHA-256 per ayat: 19:36 `4896d91b816078319c512fcd162f7741b5f8a1c201c673a7d100c2a34f8b0acf`; 19:37 `fb4a77f5adeb8cc6e2aab841a28abf1152319c2e28d19e729d40ec69447788a6`; 19:38 `04ac859ab7d2323ffdd974b2e7eb7e4370d97a9a8c5f36b7fece3cbca9b1ffe9`; 19:39 `43694de6794baf7b2b2b9ee3d96353491d90ee82213f9babc8de61874a1f2f30`; 19:40 `b16e87432c2d5d1d3fbba551307f9ca75965f18559e011764dc25083f9171823`. Baseline QS 19: mentah 1.006 − 4 basmalah − 40 waqf mandiri − 1 sajdah (19:58) = 961 (ۜ U+06DC 0×, ۘ U+06D8 0× di QS 19).

2. **QAC TIDAK menggabung apa pun; token QAC 50 = NTOK Tanzil 50** (8/11/11/12/8; QC v4 juga sama; indeks QAC = indeks Tanzil tanpa token waqf). Transliterasi memakai bentuk QAC; selisih skrip-vs-QAC total 12 (hifen/apostrof/hamzah semata), termasuk 38:5 skrip `yaʾtūnanā` vs QAC `yatūnanā` (QAC tanpa hamzah).

3. **Akar baru: 0; lema benar-benar baru: 2; lokus DRAF 2; 'nama diri' 0; saksi ẓarf baru 1; waqf 3.** Lema baru: *mashhad* (37:9 *mashhadi*), *ghaflah* (39:9 *ghaflatin*), akar sh-h-d/gh-f-l lama. DRAF: 36:2 *l-laha* (PN Allāh), 36:7 *ṣirāṭun* (N ṣirāṭ, lema 16× semuanya DRAF di lab). Saksi 2298 = 37:4 *baynihim* (N genitif lema *bayn*); penolakan *yawmin* 37:10, *yawma* 38:4/39:2, *l-yawma* 38:8, *idh* 39:4. Waqf 3 (ۚ1 di 36 sesudah kata 5; ۖ2 di 37 sesudah kata 4 dan 38 sesudah kata 5). *fawaylun* 37:5 dicatat REM fungsi karena QAC tidak memberi akar untuk *wayl*.

4. **Batas mushaf:** halaman 307 (36–38) → 308 (39–40); rukuk 265; hizb 31; rubʿ 123; juz 16 (QC + AQC sepakat 5/5). Total 26 akar berbeda / 27 lema; 31 lokus berkonten (29 TERVALIDASI + 2 DRAF); 19 fungsi; 1 akar berlema ganda (b-y-n).

5. **QC v4 dan AQC:** QC kata murni 5/5; strict 3/5 (tatweel QC 4× di 36:6, 38:6, 38:7, 38:10 vs Tanzil 0×); 5/5 sesudah strip tatweel. AQC strict 1/5 (hanya 19:40); strip-06ED+06E2 5/5; residu pasca-strip 0. AQC totals U+06ED 3 vs 0, U+06E2 4 vs 1, U+0621 0 vs 0, U+0654 0 vs 0. D-5839/D-6039 TIDAK HIDUP (tidak ada lokus U+0621), DIVERGENSI 0.

6. **Qurano TERUKUR:** slug `19-maryam`, HTTP 200 kelima ayat 36–40, canonical dan judul "Maryam Ayat {v}" benar; ringkas = Wajiz dengan rasio difflib kata 0,9423 / 0,9204 / 0,9538 / 1,0000 / 0,9663 (selisih hanya spasi sebelum tanda baca). Tanpa BLEED. Arab Qurano imla'i, bukan Uthmani.

7. **Paralelisme (D-1503):** strip-rub 98/773, keep-rub 97/772; kelima ayat grup 1 (tidak ada pasangan ayat utuh). Frasa unik 2-kata 19, 3-kata 27, total 46. Paralel penting: 19:36↔3:51/43:64 (*l-laha rabbī warabbukum fa-uʿ'budūhu hādhā ṣirāṭun*); 19:37↔43:65 (*fa-ikh'talafa l-aḥzābu min baynihim fawaylun*); 19:38 *fī ḍalālin mubīnin* (13 ayat); 19:39 *quḍiya l-amru* (3 ayat), *wahum fī ghaflatin* ↔21:1; 19:40 *innā naḥnu* (5 ayat).

8. **Rujukan:** Tahlili 19:36 merujuk "ayat 30-33 Surah ini" dan 19:38 mengutip al-Ḥāqqah/69: 30–33 (Arab terverifikasi terhadap Tanzil, selisih ejaan imla'i); Jalalayn 19:36 mengutip "( Q.S. Al-Maidah, 117 )" dan isinya cocok 5:117. Duplikat Tahlili/Wajiz/Jalalayn/Mokhtasar: TIDAK ADA (SHA-256 berbeda). Tahlili mengutip 3 hadis (19:37 dua, 19:39 satu) — tidak diverifikasi terhadap Tanzil.

9. **D-1472 5/5** (terjemahan-saja dan teks utuh; "( 1 )" 0×). Rasio Shihab/R33-bersih 1,7798 / 1,6101 / 1,5176 / 2,4258 / 1,2389 — bernada tafsir/parafrasa. Shihab total 1.268 kar/175 kata; Muntakhab 1.273 kar/175 kata (+1 kar tiap ayat, titik penutup). Tanpa bleed kolom.

10. **Asbab; qiraat; E8.** Asbab: 0 kandidat ('sebab'/'diturunkan' generik/doktrin golongan). Qiraat: 1 sub-lokus — Jalalayn 19:36 mencatat bacaan *Anna* vs *Inna* kasrah pada 36:1 *wa-inna* (DRAF, tanpa nama qari). Nasakh: tidak ada. E8 tetap TERBUKA ('malaikat'/'Jibril' 0×).

Jawab dalam Bahasa Indonesia, klaim per klaim, dengan bukti singkat.
