# Prompt Crosscheck Gemini — Dossier QS 9 At-Tawbah 9:76–80

Tolong verifikasi 10 klaim berikut terhadap sumber primer yang kamu miliki (Tanzil, QAC Leeds, Quran.com, Bimas, dan teks tafsir). **Ini crosscheck perbandingan saja, bukan validasi.** Untuk setiap klaim, jawab: BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI, beserta bukti singkat (kutipan atau angka). Jangan mengarang sumber; bila sumber tidak dapat diakses, katakan terus terang.

**Konteks:** dossier QS 9:76–80 (5 ayat, Juz 10, QS 9 TIDAK ADA basmalah di awal) dari lab korpus Al-Qur'an. Teks Arab HANYA dari Tanzil `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`). Morfologi dari QAC Leeds `wordmorphology.jsp`. Terjemahan Saheeh via Quran.com API v4 (terjemahan 20). Hamka dan Mishbah TIDAK ADA untuk QS 9 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah AYAT 153 QS 4).

## Klaim

1. **NTOK dan karakter Arab (Tanzil):** 9:76 = 9 token / 84 karakter; 9:77 = 15 token / 137 karakter; 9:78 = 11 token / 103 karakter; 9:79 = 20 token / 193 karakter; 9:80 = 25 token / 222 karakter. Total 80 token / 739 karakter (QS 9 tanpa basmalah, tidak ada pengurang). SHA-256 per ayat: 9:76 `ea566078e96a031c90c0566c00bccce0a531f26eb0133655e74798e82d3cd293`; 9:77 `6c0cacc01ce1e853d19cfb5f2eb1ba4d511da8c27624d347315ceffa83ebbaba`; 9:78 `0adea2dedb1ee8ec12ee4f2d11f423426668cf5a2a5f443bcd47aca12d8a0763`; 9:79 `cd36ca0b5c891ebf65fa086b50b0bd35c30883bf3be5b1e3d8f32fed428fcb05`; 9:80 `dd441dd25e3805698246fde8eed0fa8eb9870939cadb7993f012dc2705bdff15`.

2. **Akar baru: 0.** 36 akar berbeda (38 lema) di rentang ini; pola eksak `| akar |` atas 1285 berkas .md di hidden_files (kecuali `dossier-al-taubah-9-*.md`) memberi **1 akar 0-hit** (l-m-z) — keduanya BUKAN baru: l-m-z — ada di morph-table-9-56-60 (58:3 *yalmizuka*). Kontrol terdekat lain (hit .md terendah): l-m-z (0 hit); b-kh-l (3 hit); m-r-r (4 hit); n-j-w (4 hit). Total 48 berkonten (41 TERVALIDASI + 7 DRAF).

3. **Lokus DRAF 7 (ʾ-l-h ×7); saksi baru 0; waqf 3.** Lokus DRAF: 77:10 *l-laha* (ʾ-l-h); 78:4 *l-laha* (ʾ-l-h); 78:9 *l-laha* (ʾ-l-h); 79:16 *l-lahu* (ʾ-l-h); 80:14 *l-lahu* (ʾ-l-h); 80:19 *bil-lahi* (ʾ-l-h); 80:21 *wal-lahu* (ʾ-l-h). Waqf rentang ini = 3: ۗ ×1, ۙ ×1, ۚ ×1 (۞ 0 — tidak ada). U+06E0 (dagger alif kecil) = 0 di rentang ini.

4. **Batas mushaf:** halaman 200; rukuk 165; hizb 20; rubʿ 80; juz 10 (QC + AQC sepakat 5/5). Penutup rentang lalu (9:75): halaman 199, rukuk 165, hizb 20, rubʿ 80 (penutup 9:71–75).

5. **QC 5/5 sesudah strip tatweel; AQC strip-06ED 5/5, normBOTH 5/5, residu 0.** QC v4 strict 2/5 karena tatweel: QC memakai tatweel di 3 kata sedangkan Tanzil 0. AQC menambah U+06ED ×2, U+06E2 0 vs 0, U+0621 1 vs 1. D-5839/D-6039 HIDUP di 1 lokus (9:76 kata 2 *ātāhum*) — kedua sumber sepakat memakai U+0621, normalisasi satu-arah U+0621→U+0654 akan merusak.

6. **Qurano TERUKUR:** Qurano (slug `9-at-taubah`) mengembalikan HTTP 200 untuk kelima ayat, dan ringkas Kemenag-nya sama dengan Wajiz dengan rasio difflib kata 0,9630 / 0,9531 / 1,0000 / 0,9827 / 0,9538. Seluruh selisih hanya spasi sebelum koma/titik dan apostrof/kutip lurus vs kurva.

7. **Paralel bermakna:** 9:77 ↔ 33:44 (*yawmi yalqawnahu*); 9:78 ↔ 43:80 (*sirrahum wanajwāhum*); 9:80 ↔ 47:34 (*falan yaghfira l-lahu*); 9:80 ↔ 63:6 (*tastaghfir lahum*). D-1503 tidak berubah: strip-rub 98 grup / 773 pasangan; keep-rub 97 / 772.

8. **Rujukan Tahlili:** TIDAK ADA rujukan ayat bernomor di rentang ini. Tahlili 9:76–80 tidak mengutip ayat lain dengan nomor; satu-satunya rujukan Arab adalah hadis "*Thalāthun man kunna fīhi fahuwa munāfiqun...*" (Riwayat al-Bukhārī dari Abu Hurairah, di 9:77) — dicatat sebagai rujukan hadis, bukan ayat. Rujukan ayat ada di Jalalayn 9:80: **al-Munāfiqūn 63:6** ("Sama saja bagi mereka, kamu mintakan ampunan atau tidak kamu mintakan ampunan. Niscaya Allah sekali-kali tidak akan mengampuni mereka...") — terverifikasi isi terhadap Tanzil (63:6: *sawā'un ʿalayhim astaghfarta lahum am lam tastaghfir lahum lan yaghfira l-lahu lahum*). Rujukan internal: Tahlili 9:79 menyebut Perang Tabuk; Jalalayn 9:77–9:78 merujuk ayat sebelumnya (kisah Tsa'labah, ayat sedekah).

9. **D-1472 5/5 (terjemahan-saja); teks utuh 5/5.** Shihab/Muntakhab 9:76–80 sama (strong) atas bagian terjemahan; verbatim=False di kelima ayat (selisih 1 kar titik penutup Muntakhab); '( 1 )' 0×. Rasio Shihab/R33-bersih: 1,8731 / 0,9614 / 2,9016 / 1,3988 / 1,9663.

10. **Asbab 2 baru; qiraat TIDAK ADA; E8 tetap TERBUKA.** Asbab (Tahlili, TAHAN DRAF): 9:79 (al-Wāḥidī, al-Bazzār dari Abu Hurairah) dan 9:80 ('Urwah — 'Abdullah bin Ubay). Qiraat 0× ('dibaca' 1× di Jalalayn 9:80 BUKAN varian). 'malaikat' 0× dan 'Jibril' 0×.

Jawab dalam Bahasa Indonesia, klaim per klaim, dengan bukti singkat.
