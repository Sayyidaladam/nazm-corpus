# Prompt cross-check Gemini — Dossier QS 15 Al-Hijr 15:11–15

**Status: DITULIS saja — JANGAN dikirim oleh pekerja dossier. Hanya koordinator yang memutuskan pengiriman.**

Periksa 10 klaim berikut dari dossier `dossier-al-hijr-15-11-15.md` (rentang 15:11–15, 2026-12-10). Untuk tiap klaim: BENAR / SALAH / TIDAK DAPAT DIPERIKSA, beserta bukti (sumber primer yang kamu baca langsung — Tanzil, QAC Leeds, Quran.com, surahquran.com, qurano.com — bukan dari ingatan). Cross-check adalah perbandingan saja, BUKAN validasi.

1. NTOK rentang 15:11–15 adalah 8/5/7/9/8 = 37 token; karakter Arab Tanzil 61/44/52/72/69 = 298; waqf berdiri sendiri 1 (15:13 ۖ ×1). (Sumber: `tanzil/quran-uthmani-txt2.txt`, SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`.)
2. SHA-256 per ayat (Tanzil): 15:11 `49bb296987ecaebfa84d9afcc8de7a7ed2be6ff06e3c3eca764a7b517be9386b`; 15:12 `2382469da2c0a8375811da8710caacae66013d5072ea6d7e8646c3a160353abd`; 15:13 `c2872f31f2b1de031cc9ec986abcfe388aefb75261925c9fa3da12e2d872cf1c`; 15:14 `66c7db8e2360f731cde9ac4626c8d494c3b0d0cfbb74b7bac2990d6d0a7aef6e`; 15:15 `0fc14ad712841f9ea34c8eecf1f7e0d9ebf5e723bf345d86cdc72e34cc55d9e2`.
3. Ada **2 akar baru** di rentang ini — *s-l-k* (15:12:2 *naslukuhu*, lema *salaka*) dan *ʿ-r-j* (15:14:9 *yaʿrujūna*, lema *ʿaraja*) — keduanya belum ada di lab; sedangkan lema benar-benar baru vs QS 3–14 ada 5: *salaka, ẓalla, ʿaraja, sakkara, masḥūr* — ketiganya terakhir berakar lama (ẓ-l-l, s-k-r, s-ḥ-r).
4. Saksi ẓarf baru **0** — tidak ada lokus kelas LOC/T dan tidak ada kandidat ẓarf-makan di rentang ini; 1354–1363 tidak terpakai.
5. D-1472 rentang-lokal **5/5 strong** (terjemahan-saja maupun teks-utuh, normalizer D-7482 dan D-7237); "( 1 )" 0× di kelima ayat kolom Shihab/Muntakhab surahquran — teks utuh = terjemahan; Muntakhab = Shihab + 1 kar per ayat (titik penutup, kecuali 15:14 koma).
6. Qurano slug QS 15 yang benar adalah **`15-al-hijr`** (200 langsung pada fetch pertama, judul "Al-Hijr Ayat 11" s.d. "Al-Hijr Ayat 15", tanpa BLEED); varian `15-alhijr` dan `15-hijr` keduanya 404.
7. D-5839/D-6039 HIDUP di 2 lokus (indeks QAC): 11:8 *yastahziūna* dan 14:6 *l-samāi* — AQC dan Tanzil sepakat memakai U+0621; **DIVERGENSI 0** di rentang ini. AQC memuat U+06ED ekstra ×2 (15:14:4 *bāban*, 15:15:7 *qawmun*), hilang sesudah strip.
8. Bimas gagal (web-api 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a`) dan Bayna.co mati (404, 5.419 byte, md5 `d73d4b60edd949e3ff473b09b0898909`); quran.kemenag.go.id 000 (tidak terjangkau, berkas tidak terbentuk).
9. Tahlili 15:12 **identik byte-per-byte** dengan Tahlili 15:13, dan Tahlili 15:14 identik dengan 15:15 (SHA-256 sama per pasang); Tahlili 15:14/15:15 memuat rujukan "( al-An‘ām/6: 7 )" dan kutipan Arab al-An‘ām 6:7 (128 kar Arab); Tahlili 15:12/15:13 memuat kutipan Arab Ṣād 38:88 (37 kar Arab).
10. Asbab nuzul: **0 kandidat** (hanya 'sebab' kausal "disebabkan"/"disebab-kan" dan 'diturunkan' bukan-asbab); qiraat: **0 lokus** (pola 'dibaca'/'bacaan'/'membaca'/'qiraat'/'nasakh' 0× di surahquran rentang ini). Lokus DRAF hanya 1: 13:7 *l-awalīna* (lema *awwal*, mengikuti A5).
