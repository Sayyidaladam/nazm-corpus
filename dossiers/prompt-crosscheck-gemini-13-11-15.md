# Prompt cross-check Gemini — Dossier QS 13 Ar-Ra'd 13:11–15

**Status: DITULIS saja — JANGAN dikirim oleh pekerja dossier. Hanya koordinator yang memutuskan pengiriman.**

Periksa 10 klaim berikut dari dossier `dossier-ar-ra-d-13-11-15.md` (rentang 13:11–15, 2026-12-09). Untuk tiap klaim: BENAR / SALAH / TIDAK DAPAT DIPERIKSA, beserta bukti (sumber primer yang kamu baca langsung — Tanzil, QAC Leeds, Quran.com, surahquran.com, qurano.com — bukan dari ingatan). Cross-check adalah perbandingan saja, BUKAN validasi.

1. NTOK rentang 13:11–15 adalah 35/9/19/27/11 = 101 token; karakter Arab Tanzil 276/82/178/228/113 = 877. (Sumber: `tanzil/quran-uthmani-txt2.txt`, SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`.)
2. SHA-256 per ayat (Tanzil): 13:11 `1de9b5f74e665c8da7b5ccce6991da1c4c1e152fe871c38fec86ad7f9cc8df40`; 13:12 `297f327cb99c4d31e6e9b9503b4500af4e960a5eafe1e4aa9201ec21e725ba2b`; 13:13 `33d0c5ae84b2d77e9cf00cb205a3d88e7cfe97f1ba6c2dbd7b9604053865a103`; 13:14 `92b38a63a2b6353567c3cf526a935e8563592ee2daa4a0f552ec5414270ccee1`; 13:15 `a56fa9e592f6d78d566976f2fbf21729b914a186f4b32a4acf37588b82625ad0`.
3. Tanda sajdah ۩ (U+06E9) di ujung 13:15 adalah token terpisah dan BUKAN token QAC — NTOK 13:15 = 11, bukan 12; QAC `wordmorphology.jsp` lokus 13:15:12 jatuh kembali ke halaman (1:1:1); QC v4 `words` = 11 dan `sajdah_number` = 2.
4. Akar **m-ḥ-l** (13:13:19 *l-miḥāli*, lema *miḥāl*) adalah akar baru lab — tidak ada di morph-table QS 3–12 dan tidak ada hit `| m-ḥ-l |` di dossier lab; sedangkan **b-r-q** dan **r-ʿ-d** BUKAN baru karena sudah ada di QS 2 (2:19:8, 2:20:2 dan 2:19:7, dossier 2:16–20).
5. Saksi ẓarf baru **1162** adalah 11:4 *bayni* (lema *bayn*, akar b-y-n TERVALIDASI, kelas N genitif) — mengikuti preseden R-QS8-08 (*baynikum* 8:1:12 → saksi 514).
6. D-1472 rentang-lokal **5/5 strong** (terjemahan-saja maupun teks-utuh, normalizer D-7482 dan D-7237); "( 1 )" 0× di kelima ayat kolom Shihab/Muntakhab surahquran — teks utuh = terjemahan.
7. Qurano slug QS 13 yang benar adalah **`13-ar-ra-d`** (200, isi ayat QS 13); slug `13-ar-rad` mengembalikan **404** (548 byte).
8. D-5839/D-6039 HIDUP di 5 lokus (indeks QAC): 11:26 *sūan*, 13:12 *yashāu*, 14:11 *bishayin*, 14:16 *l-māi*, 14:24 *duʿāu* — kedua sumber (AQC dan Tanzil) sepakat memakai U+0621; dan ada **DIVERGENSI 1 lokus** di 15:11 *wal-āṣāli* (AQC U+0621 vs Tanzil U+0654 + tatweel).
9. Tahlili 13:14 (surahquran, 2.476 kar) memuat teks 13:15 sesudah penanda "( 15 )" — bagian sesudahnya (1.401 kar) byte-identik dengan blok Tahlili 13:15.
10. Asbab nuzul: Jalalayn 13:13 menyebut ayat ini diturunkan berkenaan dengan seorang laki-laki yang diseru Nabi menyembah Allah lalu disambar halilintar; qiraat: Jalalayn 13:14 menyebut *yadʿūna* dapat dibaca *tadʿūna*.
