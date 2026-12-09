# Prompt Crosscheck Gemini — Dossier QS 9 At-Tawbah 9:61–65

Tolong verifikasi 10 klaim berikut terhadap sumber primer yang kamu miliki (Tanzil, QAC Leeds, Quran.com, Bimas, dan teks tafsir). **Ini crosscheck perbandingan saja, bukan validasi.** Untuk setiap klaim, jawab: BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI, beserta bukti singkat (kutipan atau angka). Jangan mengarang sumber; bila sumber tidak dapat diakses, katakan terus terang.

**Konteks:** dossier QS 9:61–65 (5 ayat, Juz 10, QS 9 TIDAK ADA basmalah di awal) dari lab korpus Al-Qur'an. Teks Arab HANYA dari Tanzil `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`). Morfologi dari QAC Leeds `wordmorphology.jsp`. Terjemahan Saheeh via Quran.com API v4 (terjemahan 20). Hamka dan Mishbah TIDAK ADA untuk QS 9 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah AYAT 153 QS 4).

## Klaim

1. **NTOK dan karakter Arab (Tanzil):** 9:61 = 26 token / 246 karakter; 9:62 = 12 token / 113 karakter; 9:63 = 16 token / 140 karakter; 9:64 = 17 token / 155 karakter; 9:65 = 13 token / 138 karakter. Total 84 token / 792 karakter (QS 9 tanpa basmalah, tidak ada pengurang). SHA-256 per ayat: 9:61 `56081037368043d57275407ec3254ae8347a01597211e3c5b66affeb5bc340f5`; 9:62 `af9c29467a3443b39870a6174e977e666ddcd3981fdb4d9c8c19f6d0d5408bb6`; 9:63 `71ce7d549c182893aabd37a3125a72943880ed11e5f9964f1880bc597cb56273`; 9:64 `eea8883510dd092441f4cb7c8602c49470cd50eaded7ea3c2f6c9c5df86ab7de`; 9:65 `f35b30a24d2561500d6949ea4798439bcdb5c704249a4d522fdc726bd7808f21`.

2. **Akar baru: 0.** 32 akar berbeda (34 lema) di rentang ini; pola eksak `| akar |` atas 1285 berkas .md di hidden_files (kecuali `dossier-al-taubah-9-*.md`) memberi **0 akar 0-hit** (tidak ada) — keduanya BUKAN baru: tidak ada akar 0-hit di rentang ini. Kontrol terdekat lain (hit .md terendah): s-w-r (1 hit); ḥ-l-f (1 hit); kh-w-ḍ (3 hit); l-ʿ-b (3 hit). Total 57 berkonten (49 TERVALIDASI + 8 DRAF).

3. **Lokus DRAF 8 (n-w-r ×1, ʾ-l-h ×7); saksi baru 0; waqf 5.** Lokus DRAF: 61:13 *bil-lahi* (ʾ-l-h); 61:23 *l-lahi* (ʾ-l-h); 62:2 *bil-lahi* (ʾ-l-h); 62:5 *wal-lahu* (ʾ-l-h); 63:6 *l-laha* (ʾ-l-h); 63:10 *nāra* (n-w-r); 64:14 *l-laha* (ʾ-l-h); 65:9 *abil-lahi* (ʾ-l-h). Waqf rentang ini = 5: ۚ ×5 (۞ 0 — tidak ada). U+06E0 (dagger alif kecil) = 0 di rentang ini.

4. **Batas mushaf:** halaman 197; rukuk 163; hizb 20; rubʿ 79; juz 10 (QC + AQC sepakat 5/5). Penutup rentang lalu (9:60): halaman 196, rukuk 163, hizb 20, rubʿ 79 (penutup 9:56–60).

5. **QC 5/5 sesudah strip tatweel; AQC strip-06ED 4/5, normBOTH 5/5, residu 0.** QC v4 strict 2/5 karena tatweel: QC memakai tatweel di 3 kata sedangkan Tanzil 0. AQC menambah U+06ED ×6, U+06E2 1 vs 0, U+0621 4 vs 4. D-5839/D-6039 HIDUP di 4 lokus (9:61 kata 18 *āmanū* (AQC 19); 9:64 kata 12 *is'tahziū* (AQC 13); 9:65 kata 10 *waāyātihi* (AQC 11); 9:65 kata 13 *tastahziūna* (AQC 14)) — kedua sumber sepakat memakai U+0621, normalisasi satu-arah U+0621→U+0654 akan merusak.

6. **Qurano TERUKUR:** Qurano (slug `9-at-taubah`) mengembalikan HTTP 200 untuk kelima ayat, dan ringkas Kemenag-nya sama dengan Wajiz dengan rasio difflib kata 0,9643 / 1,0000 / 0,9167 / 0,9481 / 0,9005. Seluruh selisih hanya spasi sebelum koma/titik dan apostrof/kutip lurus vs kurva.

7. **Paralel bermakna:** 9:61 ↔ 33:57, 33:58 (*alladhīna yuʾdhūna*); 9:63 ↔ 72:23 (rantai *fa-anna lahu nāra jahannama*). D-1503 tidak berubah: strip-rub 98 grup / 773 pasangan; keep-rub 97 / 772.

8. **Rujukan Tahlili:** **al-Aḥzāb 33:53** dan **al-Ḥujurāt 49:2** (keduanya di 9:61) — terverifikasi isi terhadap Tanzil; kutipan Arab memakai rasm imla'i (mis. *īmānan* dan *aṣwātakum* dengan alif penuh, *yastaḥyī* ditulis dengan satu yā + alif kecil, *lā* dengan alif penuh) seperti lazimnya Tahlili. Inti 33:53 ("*inna dhālikum kāna yu'dhī n-nabiyya*") cocok; ekornya (*fayastaḥyī minkum*) berbeda ejaan imla'i vs Uthmani (Tanzil: *fayastaḥyī* dengan yā ganda + waw kecil U+06E6). Inti 49:2 ("*lā tarfaʿū aṣwātakum fawqa ṣawti n-nabiyyi*") cocok; ejaan imla'i memakai alif penuh untuk dagger-alif Tanzil dan *ā* untuk hamzah U+0621 Tanzil (*ءāmanū*). Tidak ada rujukan hadis/riwayat bernomor di rentang ini.

9. **D-1472 5/5 (terjemahan-saja); teks utuh 5/5.** Shihab/Muntakhab 9:61–65 sama (strong) atas bagian terjemahan; verbatim=False di kelima ayat (selisih 1 kar titik penutup Muntakhab); '( 1 )' 0×. Rasio Shihab/R33-bersih: 2,1188 / 2,0617 / 1,2368 / 1,5261 / 1,8282.

10. **Asbab 3 baru; qiraat 1 lokus; E8 tetap TERBUKA.** Asbab (Tahlili, TAHAN DRAF): 9:61 (Ibnu Abī Hātim dari as-Suddi), 9:62 (Ibnu Munżir dari Qatādah), 9:65 (Ibnu Munżir dari Qatādah). Qiraat: Jalalayn 9:61 *waraḥmatun* (61:16) dibaca rafaʿ atau jarr — DRAF. 'malaikat' 1× hanya di Wajiz 9:61; 'Jibril' 0×.

Jawab dalam Bahasa Indonesia, klaim per klaim, dengan bukti singkat.
