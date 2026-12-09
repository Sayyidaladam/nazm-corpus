# Prompt Crosscheck Gemini — Dossier QS 9 At-Tawbah 9:66–70

Tolong verifikasi 10 klaim berikut terhadap sumber primer yang kamu miliki (Tanzil, QAC Leeds, Quran.com, Bimas, dan teks tafsir). **Ini crosscheck perbandingan saja, bukan validasi.** Untuk setiap klaim, jawab: BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI, beserta bukti singkat (kutipan atau angka). Jangan mengarang sumber; bila sumber tidak dapat diakses, katakan terus terang.

**Konteks:** dossier QS 9:66–70 (5 ayat, Juz 10, QS 9 TIDAK ADA basmalah di awal) dari lab korpus Al-Qur'an. Teks Arab HANYA dari Tanzil `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`). Morfologi dari QAC Leeds `wordmorphology.jsp`. Terjemahan Saheeh via Quran.com API v4 (terjemahan 20). Hamka dan Mishbah TIDAK ADA untuk QS 9 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah AYAT 153 QS 4).

## Klaim

1. **NTOK dan karakter Arab (Tanzil):** 9:66 = 16 token / 145 karakter; 9:67 = 19 token / 215 karakter; 9:68 = 16 token / 165 karakter; 9:69 = 32 token / 349 karakter; 9:70 = 26 token / 261 karakter. Total 109 token / 1.135 karakter (QS 9 tanpa basmalah, tidak ada pengurang). SHA-256 per ayat: 9:66 `fe3005f69b1d3b029d610090094be2df541c5507f1339685ac780efc30e26f1f`; 9:67 `880cb873c8f2a4f42a0a7523a9d591cc79aef7ff6c8aa6d6864ad68746197579`; 9:68 `64ad1442127b74d4c1ec9829329b07bd08d4a60fa90ceb409368f83900c5d6e3`; 9:69 `b798469f0065cbf2cff1ef0bf1bf46b50573ab50a3be6a53244ff7163435a196`; 9:70 `c2ebaa6558485a48233fd05eefb7b73000ef93fbb5b19367a56737d1d34a7a0d`.

2. **Akar baru: 0.** 49 akar berbeda (51 lema) di rentang ini; pola eksak `| akar |` atas 1285 berkas .md di hidden_files (kecuali `dossier-al-taubah-9-*.md`) memberi **1 akar 0-hit** (ʿ-dh-r) — keduanya BUKAN baru: ʿ-dh-r — ada di morph-table QS 3–8; ada di morph-table-9-86-90 (90:2 *l-muʿadhirūna*). Kontrol terdekat lain (hit .md terendah): ʿ-dh-r (0 hit); j-r-m (2 hit); kh-w-ḍ (3 hit); n-k-r (3 hit). Total 75 berkonten (66 TERVALIDASI + 9 DRAF).

3. **Lokus DRAF 9 (n-w-r ×1, q-b-l ×3, ʾ-kh-r ×1, ʾ-l-h ×4); saksi baru 1 (saksi 475 — 66:5 *baʿda*); waqf 11.** Lokus DRAF: 67:14 *l-laha* (ʾ-l-h); 68:2 *l-lahu* (ʾ-l-h); 68:6 *nāra* (n-w-r); 68:13 *l-lahu* (ʾ-l-h); 69:3 *qablikum* (q-b-l); 69:19 *qablikum* (q-b-l); 69:29 *wal-ākhirati* (ʾ-kh-r); 70:6 *qablihim* (q-b-l); 70:21 *l-lahu* (ʾ-l-h). Waqf rentang ini = 11: ۖ ×3, ۗ ×1, ۚ ×7 (۞ 0 — tidak ada). U+06E0 (dagger alif kecil) = 0 di rentang ini.

4. **Batas mushaf:** halaman 198; rukuk 164; hizb 20; rubʿ 79; juz 10 (QC + AQC sepakat 5/5). Penutup rentang lalu (9:65): halaman 197, rukuk 163, hizb 20, rubʿ 79 (penutup 9:61–65).

5. **QC 5/5 sesudah strip tatweel; AQC strip-06ED 1/5, normBOTH 5/5, residu 1.** QC v4 strict 0/5 karena tatweel: QC memakai tatweel di 23 kata sedangkan Tanzil 1. AQC menambah U+06ED ×5, U+06E2 6 vs 2, U+0621 1 vs 0. D-5839/D-6039 TIDAK HIDUP — norm0621+strip 5/5.

6. **Qurano TERUKUR:** Qurano (slug `9-at-taubah`) mengembalikan HTTP 200 untuk kelima ayat, dan ringkas Kemenag-nya sama dengan Wajiz dengan rasio difflib kata 1,0000 / 0,9870 / 0,9663 / 0,9858 / 0,9436. Seluruh selisih hanya spasi sebelum koma/titik dan apostrof/kutip lurus vs kurva.

7. **Paralel bermakna:** 9:67 ↔ 57:13 (*alladhīna yuʾminūna* — rantai munafik/iman); 9:68 ↔ 33:73, 48:6 (*nāra jahannama* — ancaman munafik); 9:69 ↔ 2:217 (rantai *fa-anna lahu* / *khālidīna fīhā*); 9:70 ↔ 30:9 (rantai 7 kata *famā kāna l-lahu liyaẓlimahum walākin kānū anfusahum yaẓlimūna*). D-1503 tidak berubah: strip-rub 98 grup / 773 pasangan; keep-rub 97 / 772.

8. **Rujukan Tahlili:** **al-Munāfiqūn 63:7** (di 9:67) dan **al-Kahf 18:103–104** (di 9:69) — terverifikasi isi terhadap Tanzil; kutipan Arab memakai rasm imla'i (mis. *īmānan* dengan alif penuh, *al-ākhirati* dengan hamzah U+0621) seperti lazimnya Tahlili. 63:7 cocok huruf-per-huruf sesudah normalisasi (tanpa tashkeel, tanpa hamzah U+0621). 18:103–104 cocok per ayat; Tahlili mengutip kedua ayat bersambung dengan nomor ayat 103 dan 104 di tengah teks. Hadis "*Āyatul-munāfiqi thalāthun...*" (Riwayat al-Bukhārī dan Muslim dari Abu Hurairah, di 9:67) dicatat sebagai rujukan hadis, bukan ayat. Rujukan internal Tahlili 9:66 ("seperti tersebut pada ayat 65") dicatat sebagai rujukan dalam surah.

9. **D-1472 5/5 (terjemahan-saja); teks utuh 5/5.** Shihab/Muntakhab 9:66–70 sama (strong) atas bagian terjemahan; verbatim=False di kelima ayat (selisih 1 kar titik penutup Muntakhab); '( 1 )' 0×. Rasio Shihab/R33-bersih: 2,0591 / 1,2566 / 1,2720 / 1,6520 / 1,8867.

10. **Asbab TIDAK ADA; qiraat 2 lokus; E8 tetap TERBUKA.** Tidak ada kepala "Sabab Nuzul" di rentang ini. Qiraat: Jalalayn 9:66 *naʿfu* (66:14, dibaca *yaʿfa* atau *naʿfu*) dan *nuʿadhdhib* (66:16, dibaca *tuʿadzdzib* atau *nuʿadzdzib*) — DRAF. 'malaikat' 0× dan 'Jibril' 0×.

Jawab dalam Bahasa Indonesia, klaim per klaim, dengan bukti singkat.
