# Prompt Crosscheck Gemini — Dossier QS 6 Al-An'am 6:131–135

Tolong verifikasi 10 klaim berikut terhadap sumber primer yang kamu miliki (Tanzil, QAC Leeds, Quran.com, Bimas, dan teks tafsir). **Ini crosscheck perbandingan saja, bukan validasi.** Untuk setiap klaim, jawab: BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI, beserta bukti singkat (kutipan atau angka). Jangan mengarang sumber; bila sumber tidak dapat diakses, katakan terus terang.

**Konteks:** dossier QS 6:131–135 (5 ayat, Juz 8) dari lab korpus Al-Qur'an. Teks Arab HANYA dari Tanzil `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`). Morfologi dari QAC Leeds `wordmorphology.jsp`. Terjemahan Saheeh via Quran.com API v4 (terjemahan 20). Hamka dan Mishbah TIDAK ADA untuk QS 6 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah AYAT 153 QS 4).

## Klaim

1. **NTOK dan karakter Arab (Tanzil):** 6:131 = 10 token / 83 karakter; 6:132 = 9 / 82; 6:133 = 18 / 158; 6:134 = 7 / 59; 6:135 = 18 / 159. Total 62 token / 541 karakter. SHA-256 per ayat: 6:131 `ab89ff330ac351cd7bb9c6bb050b5645e5b9cc106493bc8229fb94fb05a7d637`; 6:132 `04155276ce0dcd8a5611a0cbd0a968efc160a3fd1e47a87243adec53dbda7c20`; 6:133 `80cd3a5c9163a2b42160751fe848c9e689ee5c80d0be830d48ef3ea819273d14`; 6:134 `2e36b55907961ab32929f8c89b8d19ec5126ae5fffccc2c1b0322eba6b3311b2`; 6:135 `b28b9e377a8ad15d7cf3a27a950b988d745f055ef605593c408f4e71ea15a549`.
2. **Akar baru: TIDAK ADA.** 28 akar berbeda di rentang ini, semuanya sudah ada di lab (0-hit pola eksak `| akar |` atas 1.035 berkas .md di hidden_files). Kandidat terdekat: n-sh-ʾ (133:14 *ansha-akum*, lema *anshaʾa*) BUKAN baru — sudah ada di 6:6:27 (*wa-anshanā*) dan 6:98:3 (*ansha-akum*); ʿ-j-z (134:7 *bimuʿ'jizīna*) BUKAN baru — sudah ada di QS 5.
3. **Lokus DRAF: TIDAK ADA (0).** Tidak ada lokus berakar ʾ-l-h maupun s-m-w di rentang ini. Sebaliknya, *dhū* (133:3) adalah nomina TANPA akar QAC yang dicatat N TERVALIDASI mengikuti preseden QS 5 (5:95:49, 5:106:13/42 — lema *dhū*, akar '', kelas N, status TERVALIDASI).
4. **Saksi ẓarf baru: TIDAK ADA.** Tidak ada lokus LOC di rentang ini, sehingga tidak ada saksi baru; nomor saksi berikutnya dalam blok (249) tidak terpakai.
5. **Waqf rentang ini = 5:** 131: tidak ada; 132: ۚ ×1; 133: ۚ ×1; 134: ۖ ×1; 135: ۖ ×1 dan ۗ ×1. Total ۚ ×2, ۖ ×2, ۗ ×1.
6. **Batas mushaf:** halaman 144 (6:131) dan 145 (6:132–135); rukuk 117; hizb 15; rubʿ 58; juz 8 (QC + AQC sepakat 5/5).
7. **Qurano TERUKUR:** Qurano (slug `6-al-an-am`) mengembalikan HTTP 200 untuk kelima ayat, dan ringkas Kemenag-nya sama dengan Wajiz dengan rasio difflib kata 1,0000 / 0,9333 / 0,9296 / 0,9348 / 0,9542 — 6:131 identik; 6:132–135 perbedaan hanya tanda baca/spasi (tanda kutip lurus vs kurva; spasi sebelum koma/titik di Qurano).
8. **Paralel kuat:** *rabbuka muh'lika l-qurā* (6:131:5–7) sama dengan QS 28:59; *l-qurā biẓul'min wa-ahluhā* (6:131:7–10, 4 kata) sama dengan QS 11:117; *walikullin darajātun mimmā ʿamilū* (6:132:1–4, 4 kata) sama dengan QS 46:19; *in yasha yudh'hib'kum* (6:133:5–7) muncul di QS 4:133, 14:19, dan 35:16; *qul yāqawmi iʿ'malū* (6:135:1–3) sama dengan QS 39:39; dan *lahu ʿāqibatu l-dāri innahu lā* (6:135:12–16, 5 kata) sama dengan QS 28:37.
9. **Qiraat (Jalalayn 6:132, 1 catatan):** "(Dan Tuhanmu tidak lengah dari apa yang mereka kerjakan) dengan memakai ya dan ta" — *yaʿmalūna* (132:9) dapat dibaca dengan yā' (orang ketiga) atau tā' (orang kedua, *taʿmalūna*).
10. **Ilustrasi D-5839/D-6039 di 6:133:** normalisasi global satu-arah U+0621→U+0654 pada teks AlQuranCloud `quran-uthmani` MERUSAK 2 lokus — *yashāu* (133:12) dan *ākharīna* (133:18) — karena Tanzil memakai U+0621 di kedua lokus itu, bukan U+0654; hanya normalisasi per-lokus yang benar (5/5).

Jawab dalam Bahasa Indonesia, klaim per klaim, dengan bukti singkat.
