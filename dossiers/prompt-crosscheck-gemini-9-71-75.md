# Prompt Crosscheck Gemini — Dossier QS 9 At-Tawbah 9:71–75

Tolong verifikasi 10 klaim berikut terhadap sumber primer yang kamu miliki (Tanzil, QAC Leeds, Quran.com, Bimas, dan teks tafsir). **Ini crosscheck perbandingan saja, bukan validasi.** Untuk setiap klaim, jawab: BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI, beserta bukti singkat (kutipan atau angka). Jangan mengarang sumber; bila sumber tidak dapat diakses, katakan terus terang.

**Konteks:** dossier QS 9:71–75 (5 ayat, Juz 10, QS 9 TIDAK ADA basmalah di awal) dari lab korpus Al-Qur'an. Teks Arab HANYA dari Tanzil `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`). Morfologi dari QAC Leeds `wordmorphology.jsp`. Terjemahan Saheeh via Quran.com API v4 (terjemahan 20). Hamka dan Mishbah TIDAK ADA untuk QS 9 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah AYAT 153 QS 4).

## Klaim

1. **NTOK dan karakter Arab (Tanzil):** 9:71 = 24 token / 276 karakter; 9:72 = 24 token / 223 karakter; 9:73 = 11 token / 131 karakter; 9:74 = 46 token / 405 karakter; 9:75 = 12 token / 115 karakter. Total 117 token / 1.150 karakter (QS 9 tanpa basmalah, tidak ada pengurang). SHA-256 per ayat: 9:71 `f2d9777f1d7700cc2f3d9682f202b21d59b00e01a5706c236d86f8caf83b82e3`; 9:72 `6a841306c5ff0422cfbc15a0f34efd2795902746cfdd6efd07b0d3d3ef1d9014`; 9:73 `080e32c382de9867bc818edadd22ad5819d55a543e9c52ea22bc4b42155600cb`; 9:74 `f22f0a0c124031b5f7b04fd9d43e0122acb07982e2a8aa49951b6838fc3f02ea`; 9:75 `03ea62db567ed506f0c52a09e25a8ce18dbf689251c0e84d9c8bc04963de7ff0`.

2. **Akar baru: 0.** 59 akar berbeda (63 lema) di rentang ini; pola eksak `| akar |` atas 1285 berkas .md di hidden_files (kecuali `dossier-al-taubah-9-*.md`) memberi **0 akar 0-hit** (tidak ada) — keduanya BUKAN baru: tidak ada akar 0-hit di rentang ini. Kontrol terdekat lain (hit .md terendah): ḥ-l-f (1 hit); h-m-m (3 hit); n-k-r (3 hit); n-q-m (3 hit). Total 82 berkonten (71 TERVALIDASI + 11 DRAF).

3. **Lokus DRAF 11 (ʾ-kh-r ×1, ʾ-l-h ×9, ṣ-l-w ×1); saksi baru 1 (saksi 478 — 74:10 *baʿda*); waqf 12.** Lokus DRAF: 71:12 *l-ṣalata* (ṣ-l-w); 71:16 *l-laha* (ʾ-l-h); 71:20 *l-lahu* (ʾ-l-h); 71:22 *l-laha* (ʾ-l-h); 72:2 *l-lahu* (ʾ-l-h); 72:19 *l-lahi* (ʾ-l-h); 74:2 *bil-lahi* (ʾ-l-h); 74:21 *l-lahu* (ʾ-l-h); 74:33 *l-lahu* (ʾ-l-h); 74:38 *wal-ākhirati* (ʾ-kh-r); 75:4 *l-laha* (ʾ-l-h). Waqf rentang ini = 12: ۖ ×2, ۗ ×1, ۚ ×8, ۞ ×1 (۞ 1 — di kepala 9:75). U+06E0 (dagger alif kecil) = 0 di rentang ini.

4. **Batas mushaf:** halaman 199; rukuk 165; hizb 20; rubʿ 80; juz 10 (QC + AQC sepakat 5/5). Penutup rentang lalu (9:70): halaman 198, rukuk 164, hizb 20, rubʿ 79 (penutup 9:66–70).

5. **QC 5/5 sesudah strip tatweel; AQC strip-06ED 2/5, normBOTH 5/5, residu 1.** QC v4 strict 0/5 karena tatweel: QC memakai tatweel di 15 kata sedangkan Tanzil 1. AQC menambah U+06ED ×5, U+06E2 5 vs 0, U+0621 3 vs 2. D-5839/D-6039 HIDUP di 2 lokus (9:71 kata 4 *awliyāu*; 9:75 kata 6 *ātānā* (AQC 7)) — kedua sumber sepakat memakai U+0621, normalisasi satu-arah U+0621→U+0654 akan merusak.

6. **Qurano TERUKUR:** Qurano (slug `9-at-taubah`) mengembalikan HTTP 200 untuk kelima ayat, dan ringkas Kemenag-nya sama dengan Wajiz dengan rasio difflib kata 0,9733 / 0,9341 / 1,0000 / 0,9830 / 0,9381. Seluruh selisih hanya spasi sebelum koma/titik dan apostrof/kutip lurus vs kurva.

7. **Paralel bermakna:** 9:72 ↔ 61:12 (*wamasākina ṭayyibatan fī jannāti ʿadnin*); 9:73 ↔ 66:9 (AYAT-UTUH identik 11 kata — grup ukuran 2 (lihat §8)). D-1503 tidak berubah, kecuali pasangan ayat-utuh baru 9:73 ↔ 66:9: strip-rub 98 grup / 773 pasangan; keep-rub 97 / 772.

8. **Rujukan Tahlili:** **al-Ḥasyr 59:11–12** (di 9:71), **at-Taubah 9:54** (di 9:71), **at-Taubah 9:57** (di 9:74), **an-Nisā' 4:145–146** (di 9:74) — terverifikasi isi terhadap Tanzil; kutipan Arab memakai rasm imla'i (mis. *īmānan* dan *aṣwātakum* dengan alif penuh, *nafaqātuhum* dengan dagger-alif, *lā* dengan alif penuh) seperti lazimnya Tahlili. 59:11 cocok inti ("*alam tara ilalladhīna nāfaqū yaqūlūna li-ikhwānihimu*"); ejaan imla'i memakai alif penuh untuk dagger-alif Tanzil (*ikhwānihim* vs Tanzil *ikhwānihim* dengan dagger-alif) dan *la'in* dengan hamzah di atas yā. 9:54 cocok; 9:57 cocok huruf-per-huruf sesudah normalisasi; 4:145–146 cocok per ayat. Hadis "*Mathalul-mu'minīna...*" (al-Bukhārī dan Muslim dari Nu'man bin Basyir, di 9:71) dan "*Inna fīl-jannati mi'ata darajatin...*" (al-Bukhārī dan Muslim dari Abu Hurairah, di 9:72) serta ucapan Nabi "*Lā, akrahu an yataḥaddathan-nāsu...*" (Tafsir Ibnu Kaṡīr 2/461, di 9:74) dicatat sebagai rujukan hadis/riwayat, bukan ayat.

9. **D-1472 5/5 (terjemahan-saja); teks utuh 5/5.** Shihab/Muntakhab 9:71–75 sama (strong) atas bagian terjemahan; verbatim=False di kelima ayat (selisih 1 kar titik penutup Muntakhab); '( 1 )' 0×. Rasio Shihab/R33-bersih: 1,7080 / 1,1654 / 1,5544 / 1,5430 / 1,1689.

10. **Asbab 1 baru; qiraat TIDAK ADA; E8 tetap TERBUKA.** Asbab (Tahlili, TAHAN DRAF): 9:74 (Ibnu Jarīr aṭ-Ṭabarī, aṭ-Ṭabranī, Abu Syaikh Ibnu Mardawaihi). Jalalayn 9:75 menamai orang yang berjanji **Tsaʿlabah bin Hathib** (kandidat asbab-adjacent, DRAF). Qiraat 0× di rentang ini. 'malaikat' 0× dan 'Jibril' 0×.

Jawab dalam Bahasa Indonesia, klaim per klaim, dengan bukti singkat.
