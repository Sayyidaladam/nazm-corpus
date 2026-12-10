# Dossier QS 11 Hud 11:81–85

**Rentang:** QS 11:81–85 (5 ayat) — Juz 12
**Pekerja:** subagent dossier QS 11 (rentang 11:81–85)
**Tanggal:** 2026-12-09
**Template:** dossier QS 10:81–85 (`dossier-al-yunus-10-81-85.md`); standar `standar-korpus.md`; pelajaran `rekonsiliasi-qs10.md` §5 (10 pelajaran pola QS 11) diterapkan semua.
**Status berkas:** selesai — belum di-push ke GitHub, belum masuk prototipe, belum dikirim ke Gemini/OpenClaw.

## §1 Pendahuluan

### §1.1 Ruang lingkup

Rentang ini mencakup 5 ayat QS 11 Hud (11:81–85), Juz 12. Ayat 81–83 menutup kisah kaum Lut (perintah malaikat kepada Lut, pembalikan negeri, hujan batu sijjil); ayat 84–85 membuka kisah Syuʿayb dan Madyan (seruan tauhid dan larangan mengurangi takaran/timbangan). Token QAC: **89** (29/12/8/26/14). Karakter Arab (Tanzil, tanpa spasi): **829** (261/115/68/238/147).

### §1.2 Keadaan berjalan sebelum rentang ini

Angka kumulatif diambil dari `rekonsiliasi-qs10.md` §8 (2026-12-09):

- Total lab: **28.111 token**; akar lab **897** (887 TERVALIDASI, 10 DRAF).
- Waqf total: **2.011**.
- D-1472: terjemahan-saja **1.212/1.214**; teks-utuh **511/515** (10:1 dikeluarkan per R-QS10-01).
- Bimas gagal kumulatif: **236**; lubang **1.164 ayat**.
- Juz 11 FINAL: **2.586 token**; batas Juz 11/12 di **11:6**.
- F-334 = **95** (tetap; tidak terukur di rentang ini karena Mishbah TIDAK ADA).
- E8 tetap TERBUKA (ujaran malaikat 3:47 tanpa tutup, D-3105).
- D-48 tetap KONFLIK.
- Saksi bebas sebelum rentang ini: 701 — **namun blok tugas rentang ini adalah 861–870** (alokasi paralel per rentang; pakai blok tugas, bukan 701).

### §1.3 Sasaran rentang ini

- Teks Arab byte-identik Tanzil (SHA-256 per ayat) + transliterasi SKB 1987 + morfologi QAC 89/89.
- Akar baru dicek silang atas SEMUA morph-table QS 3–10 + morph-rows-3 + morph-rows QS 11 rentang lebih awal, dengan memperhatikan urutan lokus.
- Saksi ẓarf baru dari blok 861–870 per preseden R-QS7-10/11, R-QS8-06/08, R-QS9-02.
- D-1472 (terjemahan-saja + teks-utuh) dengan aturan potong "( 1)" pertama (R-QS7-04) bila berlaku; D-1503 §8 WAJIB dijalankan.
- Tafsir: Tahlili, Wajiz, Jalalayn, Mokhtasar, Shihab/Muntakhab; Hamka dan Mishbah TIDAK ADA untuk QS 11 (§5.1/§5.2 tetap KOSONG).

### §1.4 Sumber yang dipakai

- Arab: `hidden_files/tanzil/quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`, terverifikasi COCOK).
- Morfologi: QAC Leeds `wordmorphology.jsp` (fetch 89/89), disilang Bayna.co (404) dan Quran.com (QC v4 + AQC).
- Terjemahan: Kemenag 2019 (tr33) + Saheeh International (tr20) via Quran.com API; pra-2019 sebagai pembanding.
- Tafsir: `surahquran-11-81-85.html` (Tahlili, Wajiz, Jalalayn, Mokhtasar, Shihab, Muntakhab) — diparse ke `surahquran-11-81-85-parsed.json` (23.663 byte; salinan `.bak` disimpan sebelum skrip lain membacanya — pelajaran insiden P1237).
- Qurano: slug `11-hud`, kelima ayat 200.

### §1.5 Catatan paralel

Rentang QS 11 lain berjalan paralel. Semua angka kumulatif di dossier ini ditulis **REKONSILIASI KOORDINATOR**; hanya angka rentang-lokal yang dilaporkan. Penomoran D/P/Q/saksi memakai blok tugas ini (D 17441–17500, P 1463–1470, Q 573–576, saksi 861–870).

---

## §2 Metode

(a) Arab disalin programatis dari Tanzil; SHA-256 per ayat dihitung dan diverifikasi; Arab TIDAK diketik tangan. (b) Transliterasi SKB 1987 mengikuti bentuk QAC; selisih skrip-vs-QAC dicatat. (c) Morfologi per kata dari QAC Leeds; `morph-table-11-81-85.json` satu baris per token QAC. (d) Akar baru: cek silang pola eksak `| akar |` atas 1.419 berkas `.md` (kecuali dossier rentang ini) DAN atas semua morph-table QS 3–10 + morph-rows-3 + morph-rows QS 11 rentang lebih awal (11-1-5, 11-11-15, 11-21-25, 11-51-55, 11-56-60, 11-76-80); rentang QS 11 yang LEBIH AKHIR sengaja dikecualikan — akar di rentang akhir tidak bisa membuat lokus ini bukan lokus pertama (pelajaran QS 10 §5 butir 2, urutan lokus). (e) Bimas dan Bayna dicoba dan dibuktikan (status, byte, md5). (f) QC v4 + AQC via Quran.com API; juz_number diverifikasi 12 untuk kelima ayat. (g) D-1472 diulang dengan skrip khusus (`d1472-ulang-11-81-85.py`) memakai pola `( 1 )` yang benar; aturan potong R-QS7-04 diterapkan bila "( 1 )" muncul ≥2×. (h) D-1503 dijalankan dengan skrip adaptasi (`paralel-11-81-85.py`, ditulis ulang dari `paralel-10-86-90.py`). (i) Tafsir dibaca penuh dari parsed JSON; rujukan bernomor diverifikasi huruf-per-huruf vs Tanzil sesudah normalisasi rasm imla'i. (j) Saksi: hanya lokus ẓarf/lokatif yang memenuhi preseden (LOC/T + N-temporal berakar TERVALIDASI → saksi; T murni fungsi tanpa akar → bukan; bentuk DRAF → bukan; yawm/dūn N → bukan per R-QS9-02(3)). (k) Waqf dihitung dari Tanzil per tanda; ۞ (U+06DE) dan ۘ (U+06D8) dihitung sebagai waqf; tanda waqf mandiri BUKAN token. (l) Perintah verifikasi aman exit-code (`grep -c ... || true`, `diff ... || true`); nilai diambil dari hitungan/output, bukan exit code.

**Batas bukti QAC (jujur, pelajaran QS 10 §2m):** HTML QAC tidak memuat kata Arab (hanya transliterasi + label gramatika) — selisih QAC–Tanzil = 0 didukung fetch 89/89, konsistensi internal QAC, dan QC text_uthmani == Tanzil 5/5 sesudah strip tatweel.

---

## §3 Teks dan terjemahan

### §3.1 Teks Arab (Tanzil, byte-identik) — D-17441

| Ayat | Teks Arab (Tanzil) | SHA-256 | NTOK |
|---|---|---|---|
| 11:81 | قَالُوا۟ يَٰلُوطُ إِنَّا رُسُلُ رَبِّكَ لَن يَصِلُوٓا۟ إِلَيْكَ ۖ فَأَسْرِ بِأَهْلِكَ بِقِطْعٍ مِّنَ ٱلَّيْلِ وَلَا يَلْتَفِتْ مِنكُمْ أَحَدٌ إِلَّا ٱمْرَأَتَكَ ۖ إِنَّهُۥ مُصِيبُهَا مَآ أَصَابَهُمْ ۚ إِنَّ مَوْعِدَهُمُ ٱلصُّبْحُ ۚ أَلَيْسَ ٱلصُّبْحُ بِقَرِيبٍ | `5e7f428c59c5d6f1f0042b3e44e09b9f4a5745fd4bd2e916ccef12cc6fd183de` | 29 |
| 11:82 | فَلَمَّا جَآءَ أَمْرُنَا جَعَلْنَا عَٰلِيَهَا سَافِلَهَا وَأَمْطَرْنَا عَلَيْهَا حِجَارَةً مِّن سِجِّيلٍ مَّنضُودٍ | `23ea360d99548553cb1a0c6fdc5f09f95bc7419baf554e6bf0e94351be40e58b` | 12 |
| 11:83 | مُّسَوَّمَةً عِندَ رَبِّكَ ۖ وَمَا هِىَ مِنَ ٱلظَّٰلِمِينَ بِبَعِيدٍ | `04ad2a5052978273e5df4ef7cfd7b23ba4a4c03d400d14a9d67130a96cae1089` | 8 |
| 11:84 | ۞ وَإِلَىٰ مَدْيَنَ أَخَاهُمْ شُعَيْبًا ۚ قَالَ يَٰقَوْمِ ٱعْبُدُوا۟ ٱللَّهَ مَا لَكُم مِّنْ إِلَٰهٍ غَيْرُهُۥ ۖ وَلَا تَنقُصُوا۟ ٱلْمِكْيَالَ وَٱلْمِيزَانَ ۚ إِنِّىٓ أَرَىٰكُم بِخَيْرٍ وَإِنِّىٓ أَخَافُ عَلَيْكُمْ عَذَابَ يَوْمٍ مُّحِيطٍ | `0e50f896c9fb1f8149ad350848f3826d592fcd91ca76a99b5feaa136f47d3e2b` | 26 |
| 11:85 | وَيَٰقَوْمِ أَوْفُوا۟ ٱلْمِكْيَالَ وَٱلْمِيزَانَ بِٱلْقِسْطِ ۖ وَلَا تَبْخَسُوا۟ ٱلنَّاسَ أَشْيَآءَهُمْ وَلَا تَعْثَوْا۟ فِى ٱلْأَرْضِ مُفْسِدِينَ | `7e4960415d18e4540735642030cfd549c7e7ed54ddd8a9082b34727c78874e66` | 14 |

Total NTOK **89** (D-17442); karakter Arab total **829** (261/115/68/238/147).

**Transliterasi SKB 1987 (bentuk QAC) — D-17443:**

- 11:81: *qālū yālūṭu innā rusulu rabbika lan yaṣilū ilayka fa-asri bi-ahlika biqiṭ'ʿin mina al-layli walā yaltafit minkum aḥadun illā im'ra-ataka innahu muṣībuhā mā aṣābahum inna mawʿidahumu l-ṣub'ḥu alaysa l-ṣub'ḥu biqarībin*
- 11:82: *falammā jāa amrunā jaʿalnā ʿāliyahā sāfilahā wa-amṭarnā ʿalayhā ḥijāratan min sijjīlin manḍūdin*
- 11:83: *musawwamatan ʿinda rabbika wamā hiya mina l-ẓālimīna bibaʿīdin*
- 11:84: *wa-ilā madyana akhāhum shuʿayban qāla yāqawmi uʿ'budū l-laha mā lakum min ilāhin ghayruhu walā tanquṣū l-mik'yāla wal-mīzāna innī arākum bikhayrin wa-innī akhāfu ʿalaykum ʿadhāba yawmin muḥīṭin*
- 11:85: *wayāqawmi awfū l-mik'yāla wal-mīzāna bil-qis'ṭi walā tabkhasū l-nāsa ashyāahum walā taʿthaw fī l-arḍi muf'sidīna*

**17 selisih skrip-vs-QAC** (hifen/apostrof/hamzah semata; dipakai bentuk QAC): 81:11 *biqiṭʿin* → `biqiṭ'ʿin`; 81:13 *allayli* → `al-layli`; 81:19 *imraʾataka* → `im'ra-ataka`; 81:26/28 *lṣubḥu* → `l-ṣub'ḥu`; 82:2 *jāʾa* → `jāa`; 83:7 *lẓālimīna* → `l-ẓālimīna`; 84:7 *iʿbudū* → `uʿ'budū`; 84:8 *llāha* → `l-laha`; 84:16 *l-mikyāla* → `l-mik'yāla`; 85:3 sama; 85:5 *bil-qisṭi* → `bil-qis'ṭi`; 85:8 *lnāsa* → `l-nāsa`; 85:9 *ashyāʾahum* → `ashyāahum`; 85:11 *taʿthawā* → `taʿthaw`; 85:13 *larḍi* → `l-arḍi`; 85:14 *mufsidīna* → `muf'sidīna`.

**Waqf (dari Tanzil, per tanda) — D-17444:** total **10** — ۖ ×5, ۚ ×4, ۞ ×1.

| Ayat | ۖ (U+06D6) | ۚ (U+06DA) | ۞ (U+06DE) | Total |
|---|---|---|---|---|
| 11:81 | 2 | 2 | 0 | 4 |
| 11:82 | 0 | 0 | 0 | 0 |
| 11:83 | 1 | 0 | 0 | 1 |
| 11:84 | 1 | 2 | 1 | 4 |
| 11:85 | 1 | 0 | 0 | 1 |
| **Total** | **5** | **4** | **1** | **10** |

۞ di kepala 11:84 (rubʿ 93). Tanda waqf mandiri BUKAN token. Kumulatif lab: REKONSILIASI KOORDINATOR (2.011 + 10 = 2.021 bila diterima).

**Codepoint (Tanzil) — D-17445:** syaddah 23, dagger-alif 8, waslah 14, maddah 6, sukun 48, U+06DF 7, fathatan 3, dammatan 1, kasratan 9, U+06E5 2, U+0621 2; **U+06E0 0; tatweel 0**; codepoint baru vs Surah 2: **[]**.

Subtotal per ayat: 81: U+06DF 2, dagger-alif 1, syaddah 9, maddah 2, sukun 14, kasratan 2, waslah 4, dammatan 1, U+06E5 1; 82: syaddah 4, maddah 1, U+0621 1, sukun 5, dagger-alif 1, fathatan 1, kasratan 2; 83: syaddah 4, fathatan 1, dagger-alif 1, waslah 1, kasratan 1; 84: dagger-alif 4, sukun 14, fathatan 1, waslah 4, U+06DF 2, syaddah 5, kasratan 4, U+06E5 1, maddah 2; 85: dagger-alif 1, sukun 15, U+06DF 3, waslah 5, syaddah 1, maddah 1, U+0621 1. Rincian per kata: lihat `analisis-11-81-85.out`.

### §3.2 Bimas (web-api) — D-17446

GAGAL, seperti QS 7/8/9/10:

- `web-api verses+quran`: **403**, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — **identik** md5 QS 7/8/9/10.
- `attempt/quran-attempt/site`: **200**, 4.999 byte, md5 `1caa43f0912bba57f94bc772dec7c13a` — **identik** md5 QS 7/8/9/10.

Gagal ke-**237** (236 + 1); lubang **1.169 ayat** (1.164 + 5). REKONSILIASI KOORDINATOR.

### §3.3 Bayna.co — D-17447

**404**, 5.419 byte, md5 `334c1345dd784ef6f7136beb8709751a` — TIDAK ADA. Morfologi hanya dari QAC (disilang QC/AQC, §3.6).

### §3.4 Saheeh International (tr20) — D-17448

Mentah: 382/138/95/273/159 = **1.047 kar**. Bersih sesudah strip `<sup>`: 353/138/95/273/159 = **1.018 kar**. `<sup>` 1× (11:81, footnote 196490).

### §3.5 Kemenag 2019 (tr33) vs pra-2019 — D-17449, D-17450, D-17451, D-17452, D-17453

R33: 442/149/84/350/191 = **1.216 kar**. Pra-2019: 471/184/90/348/217 = **1.310 kar**. Rasio difflib R33 vs pra-2019: **0,7908 / 0,6306 / 0,9310 / 0,9054 / 0,8873**.

Tanda akhir: 81 `dekat?"` vs `dekat?".` (beda); 82 `terbakar,` vs `bertubi-tubi,` (beda); 83 `zalim.` vs `zalim.` (sama); 84 `(Kiamat).` vs `(kiamat)".` (beda); 85 `kerusakan.` vs `kerusakan.` (sama).

Perbedaan pokok R33 vs pra-2019:

- **11:81** — R33: "Mereka (para malaikat) berkata, "Wahai Luṭ! Sesungguhnya kami adalah utusan-utusan Tuhanmu. Mereka tidak akan dapat mencelakakanmu. Sebab itu, pergilah bersama keluargamu pada akhir malam dan jangan ada seorang pun di antara kamu yang menoleh ke belakang, kecuali istrimu. Sesungguhnya dia (juga) akan ditimpa (siksaan) yang menimpa mereka. Sesungguhnya saat terjadinya siksaan bagi mereka itu pada waktu subuh. Bukankah subuh itu sudah dekat?"" — pra-2019: "Para utusan (malaikat) berkata: "Hai Luth, sesungguhnya kami adalah utusan-utusan Tuhanmu, sekali-kali mereka tidak akan dapat mengganggu kamu, sebab itu pergilah dengan membawa keluarga dan pengikut-pengikut kamu di akhir malam dan janganlah ada seorangpun di antara kamu yang tertinggal, kecuali isterimu. Sesungguhnya dia akan ditimpa azab yang menimpa mereka karena dia menyembunyikan kekafirannya. Sesungguhnya saat jatuhnya azab kepada mereka ialah di waktu subuh. Bukankah subuh itu sudah dekat?"." R33 membuang kalimat "karena dia menyembunyikan kekafirannya" dan menyederhanakan pembuka.
- **11:82** — R33: "Maka ketika keputusan Kami datang, Kami menjungkirbalikkan negeri kaum Luṭ, yang atas ke bawah, dan Kami hujani mereka bertubi-tubi dengan batu dari tanah yang terbakar," — pra-2019: "Maka tatkala datang azab Kami, Kami jadikan negeri kaum Luth itu yang di atas ke bawah (Kami balikkan), dan Kami hujani mereka dengan batu dari tanah yang terbakar dengan bertubi-tubi,". Perbedaan utama: "keputusan Kami datang" vs "datang azab Kami"; urutan "bertubi-tubi" (R33 di awal frasa hujan, pra-2019 di akhir).
- **11:83** — R33: "yang diberi tanda oleh Tuhanmu. Dan siksaan itu tiadalah jauh dari orang yang zalim." — pra-2019: "Yang diberi tanda oleh Tuhanmu, dan siksaan itu tiadalah jauh dari orang-orang yang zalim." Hampir identik (rasio 0,9310): hanya "orang yang" vs "orang-orang yang" dan tanda baca.
- **11:84** — R33: "Dan kepada (penduduk) Madyan (Kami utus) saudara mereka, Syu'aib. Dia berkata, "Wahai kaumku! Sembahlah Allah, tidak ada tuhan bagimu selain Dia. Dan janganlah kamu kurangi takaran dan timbangan. Sesungguhnya aku melihat kamu dalam keadaan yang baik (makmur). Dan sesungguhnya aku khawatir kamu akan ditimpa azab pada hari yang membinasakan (Kiamat)."" — pra-2019: "Dan kepada (penduduk) Mad-yan (Kami utus) saudara mereka, Syu'aib. Ia berkata: "Hai kaumku, sembahlah Allah, sekali-kali tiada Tuhan bagimu selain Dia. Dan janganlah kamu kurangi takaran dan timbangan, sesungguhnya aku melihat kamu dalam keadaan yang baik (mampu) dan sesungguhnya aku khawatir terhadapmu akan azab hari yang membinasakan (kiamat)"."
- **11:85** — R33: "Dan wahai kaumku! Penuhilah takaran dan timbangan dengan adil, dan janganlah kamu merugikan manusia terhadap hak-hak mereka dan jangan kamu membuat kejahatan di bumi dengan berbuat kerusakan."" — pra-2019: "Dan Syu'aib berkata: "Hai kaumku, cukupkanlah takaran dan timbangan dengan adil, dan janganlah kamu merugikan manusia terhadap hak-hak mereka dan janganlah kamu membuat kejahatan di muka bumi dengan membuat kerusakan."" R33 membuang atribusi "Dan Syu'aib berkata:" dan mengganti "cukupkanlah" dengan "penuhilah".

**§3.5 DRAF (Bimas) — P1463:** Bimas web-api 403 (identik QS 7/8/9/10) — status DRAF tetap; tidak ada sumber Bimas untuk rentang ini.

### §3.6 QC v4 + AQC (Quran.com API) — D-17454, D-17455, D-17456, D-17457

**QC v4:** kata murni COCOK **5/5**; strict **0/5**; **5/5 sesudah strip tatweel**. Tatweel QC 6 vs Tanzil 0 — 81 kata 2 (*yālūṭu*); 82 kata 5 (*ʿāliyhā*); 83 kata 7 (*l-ẓālimīna*); 84 kata 6 (*yāqawmi*) + kata 12 (*ilāhin*); 85 kata 1 (*wayāqawmi*).

**AQC:** U+06ED 2 vs 0 (82 ×1, 84 ×1); U+06E2 8 vs 0 (81 ×2, 82 ×2, 83 ×1, 84 ×3, 85 ×0); U+06E6 0 vs 0; tatweel 0 vs 0; U+0621 2 vs 2; U+0654 0 vs 0; U+06E0 0 vs 0. Strip-06ED+06E2 **5/5**; normBOTH 5/5. **Residu pasca-strip: TIDAK ADA.**

**D-5839/D-6039 HIDUP di 2 lokus (indeks QAC) — D-17456:** 11:82:2 *jāa* dan 11:85:9 *ashyāahum* — kedua sumber sepakat U+0621; normalisasi satu-arah U+0621→U+0654 atas AQC saja akan MERUSAK keduanya (norm0621+strip=False di 82 dan 85). Perhatian indeks: lokus 85:9 muncul sebagai indeks mentah 10 di AQC karena token waqf ۖ mendahuluinya (pelajaran QS 10 §5 butir 7 — konversi ke nomor morph).

**Batas mushaf (QC + AQC sepakat 5/5) — D-17457:**

| Ayat | Halaman | Rukuk | Hizb | Rubʿ | Juz |
|---|---|---|---|---|---|
| 11:81 | 230 | 189 | 23 | 92 | 12 |
| 11:82 | 231 | 189 | 23 | 92 | 12 |
| 11:83 | 231 | 189 | 23 | 92 | 12 |
| 11:84 | 231 | 190 | 24 | 93 | 12 |
| 11:85 | 231 | 190 | 24 | 93 | 12 |

Pembuka rentang: 230/189; penutup: 231/190. Batas baru vs 11:80 (230/189/23/92/12, dari `qc-11-76-80/qc-11-80.json` pekerja paralel — sama dengan pembuka rentang): halaman 230 (sama), rukuk 189 (sama), hizb 23→24 (berubah di antara 83 dan 84), rubʿ 92→93 (berubah di antara 83 dan 84); juz 12 tetap. ۞ di kepala 11:84 menandai rubʿ 93.

**Insiden AQC 11:81 — P1468:** fetch pertama `aqc-11-81.json` ternyata berisi **surah 10 ayat 81** (number 1445, surah 10) — galat server AlQuranCloud. Refetch sekali dari URL sama mengembalikan 11:81 yang benar (md5 refetch `35ad40ef8b8c1c21f7cc996ff6aa7d9e` vs md5 asli salah `f52ca1a13fe867aede5ff4c477839a8a`). Berkas salah disimpan sebagai `aqc-11-81-WRONG-10-81.json`; berkas benar dipasang ke `aqc-11-81.json`; parse di-rerun (exit 0). AQC 11:81 benar: strip 06ED+06E2 == Tanzil, U+06E2 ×2.

---

## §4 Morfologi (QAC)

### §4.1 Ringkasan — D-17458, D-17459

Fetch QAC: **89/89**, bad=[]. Mismatch fungsi-vs-akar: []; mismatch kata-vs-tokenline: [].

| Ayat | Berkonten (T/D) | Fungsi | Total |
|---|---|---|---|
| 11:81 | 18 (T18 D0) | 11 | 29 |
| 11:82 | 9 (T9 D0) | 3 | 12 |
| 11:83 | 5 (T5 D0) | 3 | 8 |
| 11:84 | 16 (T14 D2) | 10 | 26 |
| 11:85 | 11 (T10 D1) | 3 | 14 |
| **Total** | **59 (56 T + 3 D)** | **30** | **89** |

Khusus: 0. **Akar berbeda 51; lema 53; akar berlema ganda 2:** ṣ-w-b (*aṣāba*, *muṣīb*), ʾ-l-h (*Allāh*, *ilāh*).

Kelas berkonten: N 40, V 17, LOC 1, PN 1. Kelas fungsi: P 10, CONJ 7, ACC 4, PN 3, NEG 2, RES 1, REL 1, REM 1, PRON 1.

**Hitungan kelas — D-17465:**

| Kelas | Jumlah | Keterangan |
|---|---|---|
| N (berkonten) | 40 | termasuk *muḥīṭin* 84:26, *muf'sidīna* 85:14 |
| V (berkonten) | 17 | termasuk *fa-asri* 81:9, *alaysa* 81:27 |
| LOC (berkonten) | 1 | *ʿinda* 83:2 (saksi 861) |
| PN (berkonten) | 1 | *l-laha* 84:8 (DRAF) |
| P (fungsi) | 10 | *ilayka*, *mina*, *minkum*, *ʿalayhā*, *min*, *lakum*, *ʿalaykum*, *fī* |
| CONJ (fungsi) | 7 | *walā* ×4, *wamā*, *wa-ilā*, *wa-innī* |
| ACC (fungsi) | 4 | *innā*, *innahu*, *inna*, *innī* |
| PN (fungsi) | 3 | *yālūṭu* 81:2, *madyana* 84:2, *shuʿayban* 84:4 |
| NEG (fungsi) | 2 | *lan* 81:6, *mā* 84:9 |
| RES (fungsi) | 1 | *illā* 81:18 |
| REL (fungsi) | 1 | *mā* 81:22 |
| REM (fungsi) | 1 | *falammā* 82:1 |
| PRON (fungsi) | 1 | *hiya* 83:5 |

### §4.2 Akar baru — D-17460

**Akar BARU FINAL: 3, semua TERVALIDASI.**

| Akar | Lokus pertama | Kata | Kelas | Lema |
|---|---|---|---|---|
| s-r-y | 11:81:9 | *fa-asri* | V | asrā |
| s-j-l | 11:82:11 | *sijjīlin* | N | sijjīl |
| n-ḍ-d | 11:82:12 | *manḍūdin* | N | manḍūd |

Bukti cek silang: 0-hit pola eksak `| akar |` atas 1.419 berkas `.md` (kecuali `dossier-al-hud-11-*.md`) DAN tidak ada di morph-table QS 3–10 + morph-table-11 rentang lebih awal (11-11-15, 11-21-25, 11-51-55, 11-56-60) + morph-rows-3 + morph-rows-11-1-5..11-76-80. Audit tambahan: ketiganya hanya muncul di berkas rentang ini sendiri di SEMUA JSON; tidak ada `morph-table-2-*.json` / `morph-rows-2-*.json`. Rentang QS 11 yang LEBIH AKHIR sengaja dikecualikan (urutan lokus — pelajaran QS 10 §5 butir 2).

Total akar lab bila diterima: 897 + 3 = **900** (890 T, 10 D). REKONSILIASI KOORDINATOR.

Akar dengan hit `.md` terendah (bukan baru, untuk konteks): k-y-l 1, w-z-n 1, l-f-t 1, s-f-l 1, b-kh-s 4, w-ṣ-l 4. l-f-t: 1 hit `.md` (dossier 10-76-80) — lokus pertama QS 10:78:3, bukan baru.

### §4.3 Lokus DRAF — D-17461

**Lokus DRAF: 3** (semua berkonten; tidak ada DRAF fungsi).

| Lokus | Kata | Akar | Lema | Kelas | Alasan DRAF |
|---|---|---|---|---|---|
| 11:84:8 | *l-laha* | ʾ-l-h | Allāh | PN | standar §3: ʾ-l-h DRAF (Allāh) |
| 11:84:12 | *ilāhin* | ʾ-l-h | ilāh | N | preseden *ilāha* 10:90:18 DRAF |
| 11:85:8 | *l-nāsa* | n-w-s | nās | N | standar §3 *an-nās* DRAF + preseden QS 10 — lihat Q573 |

### §4.4 Saksi — D-17462

**Saksi BARU: 1 — saksi 861** (*ʿinda* 11:83:2, LOC, ʿ-n-d TERVALIDASI; preseden ʿinda 517/548, ʿindakum 647, ʿindinā 667). Blok 861–870: hanya 861 terpakai; **862–870 tidak terpakai; bebas berikutnya 862.**

BUKAN saksi: 82:1 *falammā* REM/T tanpa akar (analog Q486); 83:8 *bibaʿīdin* P+N, lema *baʿīd* (≠ *baʿd*; preseden *baʿīdan* ADJ QS 4 tidak pernah dinomori — Q576); 84:25 *yawmin* N y-w-m (R-QS9-02(3)); 81:11 *biqiṭʿin* (nomina partitif q-ṭ-ʿ) dan 81:13 *al-layli* (N l-y-l genitif) tanpa preseden penomoran.

### §4.5 Lema tanpa preseden QS 3–4 — D-17463

**21 lema:** amṭara, asrā, awfā, bakhasa, iltafata, layl, manḍūd, mawʿid, mikyāl, mufsid, musawwam, muṣīb, mīzān, naqaṣa, qiṭʿ, sijjīl, sāfil, ʿathā, ʿālin, ḥijārah, ṣubḥ.

**Benar-benar baru vs QS 3–10 + QS 11 rentang lebih awal: 11** (asrā, iltafata, manḍūd, mawʿid, mikyāl, musawwam, muṣīb, qiṭʿ, sijjīl, sāfil, ṣubḥ).

### §4.6 Keputusan kelas / preseden — D-17464

- 81:2 *yālūṭu* VOC+PN tanpa akar → PN fungsi, lema '—' (preseden *yāmūsā*/*yāʿīsā* PN tanpa akar; status 'fungsi' mengikuti QS 10, bukan 'nama diri' QS 5/7 — Q575). 84:2 *madyana*, 84:4 *shuʿayban* sama.
- 81:27 *alaysa* INTG+V → V, lema *laysa*, T (preseden *alaysa* V 2× di QS 6; preseden INTG QS 4/9 untuk verba berawalan alif istifham lain seperti *aturīdūna* — Q574).
- 81:9 *fa-asri* REM+V → V (D-7271). 84:6 *yāqawmi* N q-w-m T (preseden 12×+; paralel 11:51:1). 85:1 *wayāqawmi* CONJ+VOC+N → N (preseden 11:52:1 *wayāqawmi* N).
- 83:7 *l-ẓālimīna* N (tag pertama QAC), lema *ẓālim*, T — preseden terbelah N 23× / ADJ 9× di morph-table (10:85:10 ADJ); dicatat di §4.6 (calon P1470).
- 81:14/84:14/85:6/85:10 *walā* → CONJ fungsi (preseden 164×). 84:1 *wa-ilā* → CONJ fungsi (5×). 83:4 *wamā* → CONJ fungsi (93×). 84:21 *wa-innī* → CONJ fungsi.
- Lema partisip memakai bentuk dasarnya sendiri (pola QS 10: *mufsid*, *ʿālin*): 81:21 *muṣībuhā* → *muṣīb*; 82:5 → *ʿālin*; 82:6 → *sāfil*; 82:12 → *manḍūd*; 83:1 *musawwamatan* → *musawwam* (preseden *ṭayyibatin* → *ṭayyib*); 84:26 → *muḥīṭ*.
- n-w-s terbelah: DRAF 48 vs TERVALIDASI 6 di morph-table (T hanya di QS 4/6; DRAF di QS 10 termasuk *l-nāsa* 10:1–5) — dossier ini memakai DRAF (Q573).

### §4.7 Tabel per lokus

Satu baris per token QAC (89 baris), digenerasi programatis dari `morph-table-11-81-85.json`. Status: T = TERVALIDASI, D = DRAF, F = fungsi.

| Lokus | Kata | Lema | Akar | Kelas | Status |
|---|---|---|---|---|---|
| 11:81:1 | qālū | qāla | q-w-l | V | T |
| 11:81:2 | yālūṭu | — |  | PN | F |
| 11:81:3 | innā | — |  | ACC | F |
| 11:81:4 | rusulu | rasūl | r-s-l | N | T |
| 11:81:5 | rabbika | rabb | r-b-b | N | T |
| 11:81:6 | lan | — |  | NEG | F |
| 11:81:7 | yaṣilū | waṣala | w-ṣ-l | V | T |
| 11:81:8 | ilayka | — |  | P | F |
| 11:81:9 | fa-asri | asrā | s-r-y | V | T |
| 11:81:10 | bi-ahlika | ahl | ʾ-h-l | N | T |
| 11:81:11 | biqiṭ'ʿin | qiṭʿ | q-ṭ-ʿ | N | T |
| 11:81:12 | mina | — |  | P | F |
| 11:81:13 | al-layli | layl | l-y-l | N | T |
| 11:81:14 | walā | — |  | CONJ | F |
| 11:81:15 | yaltafit | iltafata | l-f-t | V | T |
| 11:81:16 | minkum | — |  | P | F |
| 11:81:17 | aḥadun | aḥad | ʾ-ḥ-d | N | T |
| 11:81:18 | illā | — |  | RES | F |
| 11:81:19 | im'ra-ataka | imraʾah | m-r-ʾ | N | T |
| 11:81:20 | innahu | — |  | ACC | F |
| 11:81:21 | muṣībuhā | muṣīb | ṣ-w-b | N | T |
| 11:81:22 | mā | — |  | REL | F |
| 11:81:23 | aṣābahum | aṣāba | ṣ-w-b | V | T |
| 11:81:24 | inna | — |  | ACC | F |
| 11:81:25 | mawʿidahumu | mawʿid | w-ʿ-d | N | T |
| 11:81:26 | l-ṣub'ḥu | ṣubḥ | ṣ-b-ḥ | N | T |
| 11:81:27 | alaysa | laysa | l-y-s | V | T |
| 11:81:28 | l-ṣub'ḥu | ṣubḥ | ṣ-b-ḥ | N | T |
| 11:81:29 | biqarībin | qarīb | q-r-b | N | T |
| 11:82:1 | falammā | — |  | REM | F |
| 11:82:2 | jāa | jāʾa | j-y-ʾ | V | T |
| 11:82:3 | amrunā | amr | ʾ-m-r | N | T |
| 11:82:4 | jaʿalnā | jaʿala | j-ʿ-l | V | T |
| 11:82:5 | ʿāliyahā | ʿālin | ʿ-l-w | N | T |
| 11:82:6 | sāfilahā | sāfil | s-f-l | N | T |
| 11:82:7 | wa-amṭarnā | amṭara | m-ṭ-r | V | T |
| 11:82:8 | ʿalayhā | — |  | P | F |
| 11:82:9 | ḥijāratan | ḥijārah | ḥ-j-r | N | T |
| 11:82:10 | min | — |  | P | F |
| 11:82:11 | sijjīlin | sijjīl | s-j-l | N | T |
| 11:82:12 | manḍūdin | manḍūd | n-ḍ-d | N | T |
| 11:83:1 | musawwamatan | musawwam | s-w-m | N | T |
| 11:83:2 | ʿinda | ʿinda | ʿ-n-d | LOC | T |
| 11:83:3 | rabbika | rabb | r-b-b | N | T |
| 11:83:4 | wamā | — |  | CONJ | F |
| 11:83:5 | hiya | — |  | PRON | F |
| 11:83:6 | mina | — |  | P | F |
| 11:83:7 | l-ẓālimīna | ẓālim | ẓ-l-m | N | T |
| 11:83:8 | bibaʿīdin | baʿīd | b-ʿ-d | N | T |
| 11:84:1 | wa-ilā | — |  | CONJ | F |
| 11:84:2 | madyana | — |  | PN | F |
| 11:84:3 | akhāhum | akh | ʾ-kh-w | N | T |
| 11:84:4 | shuʿayban | — |  | PN | F |
| 11:84:5 | qāla | qāla | q-w-l | V | T |
| 11:84:6 | yāqawmi | qawm | q-w-m | N | T |
| 11:84:7 | uʿ'budū | ʿabada | ʿ-b-d | V | T |
| 11:84:8 | l-laha | Allāh | ʾ-l-h | PN | D |
| 11:84:9 | mā | — |  | NEG | F |
| 11:84:10 | lakum | — |  | P | F |
| 11:84:11 | min | — |  | P | F |
| 11:84:12 | ilāhin | ilāh | ʾ-l-h | N | D |
| 11:84:13 | ghayruhu | ghayr | gh-y-r | N | T |
| 11:84:14 | walā | — |  | CONJ | F |
| 11:84:15 | tanquṣū | naqaṣa | n-q-ṣ | V | T |
| 11:84:16 | l-mik'yāla | mikyāl | k-y-l | N | T |
| 11:84:17 | wal-mīzāna | mīzān | w-z-n | N | T |
| 11:84:18 | innī | — |  | ACC | F |
| 11:84:19 | arākum | raʾā | r-ʾ-y | V | T |
| 11:84:20 | bikhayrin | khayr | kh-y-r | N | T |
| 11:84:21 | wa-innī | — |  | CONJ | F |
| 11:84:22 | akhāfu | khāfa | kh-w-f | V | T |
| 11:84:23 | ʿalaykum | — |  | P | F |
| 11:84:24 | ʿadhāba | ʿadhāb | ʿ-dh-b | N | T |
| 11:84:25 | yawmin | yawm | y-w-m | N | T |
| 11:84:26 | muḥīṭin | muḥīṭ | ḥ-w-ṭ | N | T |
| 11:85:1 | wayāqawmi | qawm | q-w-m | N | T |
| 11:85:2 | awfū | awfā | w-f-y | V | T |
| 11:85:3 | l-mik'yāla | mikyāl | k-y-l | N | T |
| 11:85:4 | wal-mīzāna | mīzān | w-z-n | N | T |
| 11:85:5 | bil-qis'ṭi | qisṭ | q-s-ṭ | N | T |
| 11:85:6 | walā | — |  | CONJ | F |
| 11:85:7 | tabkhasū | bakhasa | b-kh-s | V | T |
| 11:85:8 | l-nāsa | nās | n-w-s | N | D |
| 11:85:9 | ashyāahum | shayʾ | sh-y-ʾ | N | T |
| 11:85:10 | walā | — |  | CONJ | F |
| 11:85:11 | taʿthaw | ʿathā | ʿ-th-w | V | T |
| 11:85:12 | fī | — |  | P | F |
| 11:85:13 | l-arḍi | arḍ | ʾ-r-ḍ | N | T |
| 11:85:14 | muf'sidīna | mufsid | f-s-d | N | T |

---

## §5 Tafsir

### §5.1 Hamka — D-17466 — KOSONG

**TIDAK ADA.** `hamka02.txt` len 2.399.280 (raw; norm 2.341.705); berkas BERAKHIR di penutup QS 4. 'Surat Hud' 2× di seluruh berkas — keduanya di dalam tafsir QS 4, bukan tafsir Hud: @1121753 (rujukan ke Hud 11:46 di dalam tafsir QS 4) dan @2319809 (daftar surah Makkiyah di dalam tafsir QS 4). 'Hud' sesudah RAW 2398060: 0×. Tag ayat 81–85 semua < 2.398.060 (QS 2–4). Kartu Hamka KOSONG — jangan diisi dari tafsir lain.

### §5.2 Mishbah — D-17467 — KOSONG

**TIDAK ADA.** `mishbah2.txt` len 1.385.717; berkas BERAKHIR di tengah AYAT 153 QS 4 (D-5330). 'AYAT 81' 1× @1122050; 'AYAT 82' 1× @1130546; 'AYAT 83' 2× @325740, 1136742; 'AYAT 84' 2× @329566, 1140750; 'AYAT 85' 3× @335332, 1145297, 1145315 — semua nomor ayat di dalam QS 4, bukan QS 11. Kartu Mishbah KOSONG. **F-334 tetap 95, TIDAK TERUKUR.**

### §5.3 Tahlili — D-17468

Total **7.565 kar / 1.061 kata** (kar/ayat 2117/561/873/2176/1838; kata 305/85/125/297/249); kar Arab 334 (134/0/61/139/0). Duplikat antar ayat: TIDAK ADA (cek pasangan 81–85; pelajaran 10:7==10:8). Geser blok: TIDAK ADA — kelima kolom sesuai ayatnya.

- **11:81:** Malaikat tamu Lut melihat kekhawatiran Lut, menenangkan: mereka utusan Tuhan untuk membinasakan kaum dan menyelamatkan Lut; penglihatan kaum Lut dibuat gelap sehingga tak bisa melihat Lut dan tamunya (kutip 54:37); mereka pulang buta, berteriak minta tolong, menuduh disihir; malaikat memerintahkan Lut keluar beserta keluarga dan kaum beriman di akhir malam, jangan ada yang ketinggalan/menoleh kecuali istrinya yang akan ditimpa azab yang sama karena tidak beriman dan khianat; sebab larangan menoleh: menyaksikan azab membuat panik hingga kaki tak bisa melangkah lalu ditimpa azab; saat azab waktu subuh (kutip 15:73); malaikat menegaskan "Bukankah subuh itu sudah dekat?" agar segera bersiap.
- **11:82:** Ketika putusan Allah datang, negeri Lut dijungkirbalikkan (atas ke bawah, bawah ke atas) dan dihujani batu dari tanah terbakar hangus bertubi-tubi; tentang ambruknya tanah menurut ahli pengetahuan: uap/gas keluar dari dasar bumi, kekosongan di bawah lapisan bumi membuat tanah di atas runtuh dan ambruk.
- **11:83:** Allah menurunkan batu sijjil sebelum bumi dijungkirbalikkan; menurut firman Allah dalam surah aż-Żāriyāt batu itu tanah liat terbakar menjadi batu yang diberi tanda dengan nama orang yang akan ditimpanya; batu dijatuhkan di tempat yang sering dilalui musyrik Quraisy saat berdagang ke Syam sebagai peringatan agar jangan memusuhi Muhammad; tempat itu sering dilalui saat berdagang musim panas ke Syam (kutip 37:137).
- **11:84:** Allah mengutus Syuʿayb kepada Madyan; Syuʿayb dari kaumnya sendiri, keturunan Madyan bin Ibrahim; Madyan membangun daerah di Hajar dekat Syam; Syuʿayb memulai dakwah dengan ajakan menyembah Allah dan larangan syirik; lalu melarang mengurangi takaran/timbangan (mengambil hak orang dengan kecurangan jahat dan keji; kutip 83:1-3); Syuʿayb menjelaskan mereka hidup berkecukupan/kaya, tak perlu curang; curang = mengambil hak orang + mengingkari nikmat Allah; semestinya bersyukur; Syuʿayb memperingatkan azab yang membinasakan bila tetap membangkang dan berbuat tercela.
- **11:85:** Syuʿayb menjelaskan kewajiban menyempurnakan takaran/timbangan dengan adil tanpa kurang/lebih; penjual dilarang mengurangi, menambah sepantasnya tidak salah (terpuji) untuk meyakinkan kecukupan, tetapi Syuʿayb mewajibkan adil tanpa kurang/lebih agar teliti; lalu melarang segala perbuatan mengurangi hak orang lain (perseorangan/banyak, yang ditakar/ditimbang maupun yang dihitung/dibatasi); melarang perbuatan merusak/mengganggu keamanan dan ketenteraman di muka bumi (duniawi maupun keagamaan); ayat mengandung hukum: (a) wajib menyempurnakan timbangan/takaran; (b) haram mengambil hak orang lain dengan cara apa saja (termasuk harta pemerintah/perusahaan); (c) haram merusak/mengganggu keamanan dan ketenteraman (mencopet, mencuri, merampok, korupsi, menteror, dll.).

**Rujukan Tahlili BENAR 4/4 — D-17475** (terverifikasi huruf-per-huruf vs Tanzil sesudah normalisasi rasm imla'i; varian ejaan imla'i: alif vs dagger-alif, tanpa U+06DF/U+06E5/maddah, *ʿadhābī* dengan yā' vs alif maqṣūra, idgham):

| Ayat | Rujukan | Teks Tanzil pembanding |
|---|---|---|
| 11:81 | al-Qamar 54:37 | `وَلَقَدْ رَٰوَدُوهُ عَن ضَيْفِهِۦ فَطَمَسْنَآ أَعْيُنَهُمْ فَذُوقُوا۟ عَذَابِى وَنُذُرِ` |
| 11:81 | al-Hijr 15:73 | `فَأَخَذَتْهُمُ ٱلصَّيْحَةُ مُشْرِقِينَ` |
| 11:83 | aṣ-Ṣāffāt 37:137 | `وَإِنَّكُمْ لَتَمُرُّونَ عَلَيْهِم مُّصْبِحِينَ` |
| 11:84 | al-Muṭaffifīn 83:1–3 | 83:1 `وَيْلٌ لِّلْمُطَفِّفِينَ` (baris Tanzil 83:1 memuat basmalah di depannya), 83:2, 83:3 |

Catatan jujur: pola REF_PAT menemukan **0 kandidat** — keempat rujukan di atas ditemukan manual dari segmen Arab inline + label surah/ayat sesudahnya (format "( al-Qamar/54: 37 )" tidak cocok pola "Surat X ayat N"). Tahlili 11:83 menyebut aż-Żāriyāt tanpa nomor ayat (parafrasa 51:33) — bukan rujukan bernomor.

### §5.4 Wajiz — D-17468

Total **3.371 kar / 486 kata** (kar 959/438/400/1050/524; kata 136/66/61/152/71).

- **11:81:** Malaikat berkata kepada Lut: jangan takut, kami utusan Tuhanmu; kaummu tidak akan mengganggu kamu; bawalah pergi keluargamu dengan cepat di waktu malam (di akhir malam), jangan ada yang tertinggal dan menoleh ke belakang kecuali istrimu — dia akan ditimpa azab yang sama karena berkhianat; waktu kehancuran mereka subuh, dan subuh sudah dekat. **Typo sumber: "kota tempt tinggalmu"** (sic — "tempt" untuk "tempat"); typo yang sama ada di Qurano 11:81 (1×) — P1469.
- **11:82:** Ketika keputusan azab Allah datang, negeri kaum Lut dijungkirbalikkan (atas ke bawah) dan dihujani batu dari tanah yang terbakar bertubi-tubi. Merujuk al-ʿAnkabūt 29:34 dan aż-Żāriyāt 51:32–33 ("Lihat:") — keduanya ada di Tanzil dan topiknya tepat (29:34 azab kaum Lut; 51:32–33 batu dari tanah liat untuk kaum mujrimīn).
- **11:83:** Batu-batu itu ditandai oleh Tuhanmu dengan nama orang yang akan ditimpanya; azab itu tidak jauh dari orang-orang zalim (kaum Quraisy) — mereka akan ditimpa azab yang sama bila tidak beriman.
- **11:84:** Allah mengutus Syuʿayb kepada penduduk Madyan; Syuʿayb berkata: sembahlah Allah, tidak ada Tuhan selain Dia; jangan kurangi takaran dan timbangan; aku melihat kalian dalam keadaan baik (makmur) sehingga tidak perlu mengurangi; aku khawatir kalian ditimpa azab hari yang membinasakan.
- **11:85:** Syuʿayb berkata: cukupkanlah takaran dan timbangan dengan adil; jangan kurangi hak-hak manusia; jangan membuat kerusakan di muka bumi.

### §5.5 Jalalayn — D-17468

Total **3.266 kar / 500 kata** (kar 1293/381/334/685/573; kata 194/62/59/104/81).

- **11:81:** Malaikat berkata kepada Lut setelah mereka berubah menjadi bentuk aslinya: kami utusan Tuhanmu, mereka tidak akan dapat mengganggumu; bawalah pergi keluargamu di sebagian malam; jangan ada seorang pun yang menoleh ke belakang kecuali istrimu — **dua pendapat:** (a) Lut tidak membawa istrinya (ia tinggal di kota); (b) Lut membawanya lalu ia menoleh ke belakang sambil berkata "Aduh kaumku!" lalu ditimpa batu besar dan mati. **Qiraat (DRAF, §5.9):** *imra-atuka* dibaca rafaʿ, menjadi badal dari *aḥadin*; menurut qiraat lain dibaca naṣab, *imra-ataka*, menjadi istiṡnāʾ dari *al-ahl*. Lut meminta disegerakan; malaikat menjawab: "Bukankah subuh itu sudah dekat?"
- **11:82:** Ketika datang perintah Allah, negeri mereka dijungkirbalikkan — malaikat Jibril mengangkat negeri itu ke atas kemudian menjatuhkannya terbalik; batu = lumpur panas membara; bertubi-tubi terus-menerus.
- **11:83:** Batu ditandai masing-masing dengan nama orang yang dikenainya; *ʿinda rabbika* menjadi ẓarf bagi *musawwamatan*; "hal itu" = azab batu/negeri mereka; "orang-orang yang lalim" = penduduk Mekah; "tidak jauh".
- **11:84:** Seruan tauhid; larangan mengurangi takaran/timbangan; "keadaan yang baik" = hidup menyenangkan sehingga tak perlu mengurangi; khawatir azab hari yang membinasakan bila tak mau beriman; "*yawm* disifati *muḥīṭ* mengandung majaz, karena terjadinya azab itu pada hari tersebut".
- **11:85:** Cukupkan takaran/timbangan dengan adil secara tetap; jangan kurangi hak manusia sedikit pun; jangan membuat kejahatan (pembunuhan dan kejahatan lain); *taʿthaw* dari fiʿil māḍī *ʿatsiya*, artinya mengadakan kerusakan; *mufsidiina* menjadi ḥāl yang mengukuhkan makna ʿāmilnya (*taʿthaw*).

### §5.6 Mokhtasar — D-17468

Total **2.120 kar / 305 kata** (kar 553/334/217/648/368; kata 83/49/33/92/48).

- **11:81:** Malaikat berkata kepada Lut: kami utusan Allah; kaummu tidak bisa mengganggu kamu; bawa keluargamu keluar di tengah malam gelap; jangan ada yang melihat ke belakang kecuali istri — dia akan melihat ke belakang (tidak mematuhi larangan) karena akan mendapat azab yang sama; waktu pembinasaan subuh; subuh sudah dekat.
- **11:82:** Ketika datang azab Allah, negeri kaum Lut dijungkirbalikkan dan dihujani batu dari tanah yang terbakar bertubi-tubi.
- **11:83:** Batu diberi tanda khusus oleh Allah; tidak jauh dari orang zalim Quraisy maupun lainnya; dekat dengan mereka ketika Allah memutuskan menurunkannya.
- **11:84:** Allah mengutus Syuʿayb kepada penduduk Madyan; Syuʿayb berkata: sembahlah Allah, tidak ada Tuhan selain Dia; jangan kurangi takaran dan timbangan; aku melihat kalian dalam keadaan baik; aku khawatir kalian ditimpa azab hari yang meliputi.
- **11:85:** Wahai kaumku, sempurnakanlah takaran dan timbangan dengan adil; jangan kurangi hak-hak manusia; jangan membuat kerusakan di muka bumi.

### §5.7 Shihab / Muntakhab — D-17469, D-17470

**D-1472 teks utuh (D-7482): strong 5/5.** "( 1 )" 0× di 11:81/82/83/85; **2× di 11:84** (Shihab dan Muntakhab: pertama sesudah "Madyan", kedua mengawali catatan kaki "( 1 ) Ayat ini dan ayat berikutnya menerangkan...") — aturan potong R-QS7-04 berlaku (potong sebelum "( 1 )" kedua). Catatan kaki 11:84 membahas taʿzīr/pemalsuan timbangan dan letak Madyan/Aykah ("Negeri Madyan terletak antara utara Hijâz dan selatan Syâm. Di situ, terdapat pepohonan rindang yang dinamakan Aykah. Allah telah mengirim siksa yang kejam lantaran penduduk negeri itu mendurhakai-Nya").

Panjang utuh: Shihab **2.911 kar / 413 kata** (677/232/187/1413/402; 94/36/26/200/57); Muntakhab **2.917 kar / 413 kata** (679/233/188/1414/403). Terjemahan-saja (sesudah potong 11:84): Shihab **2.246 kar / 320 kata** (677/232/187/748/402; 94/36/26/107/57); Muntakhab **2.251 kar / 320 kata** (679/233/188/748/403). Muntakhab +1 kar/ayat vs Shihab (titik penutup; Shihab tidak menutup kalimatnya sendiri) — kecuali 11:84 +0 sesudah potong (utuh +1). Cacat sumber: Shihab memakai apostrof kurva (’) sedangkan Muntakhab lurus (') — disatukan normalizer D-7482; Shihab tidak menutup tanda kutip/kalimatnya sendiri (Muntakhab menutupnya dengan `.`).

**Rasio panjang Shihab-terj/R33-bersih: 1,5317 / 1,5570 / 2,2262 / 2,1371 / 2,1047** — bernada tafsir/parafrasa (P1466, lanjutan P954/P1290). Difflib char-level Shihab-terj vs R33-bersih: 0,5183 / 0,5459 / 0,4207 / 0,4791 / 0,4216. Kalimat pembuka bernada komentar: 81 "Setelah berubah menjadi bentuk aslinya, malaikat berkata, "Hai Lûth, jangan takut dan cemas!..."; 82 "Tatkala waktu terjadinya azab yang telah Kami tentukan datang..."; 83 "Bebatuan itu menimpa mereka secara bertubi-tubi sebagai tanda siksaan dari Tuhanmu, wahai Muhammad..."; 85 "Wahai kaumku, laksanakanlah timbangan dan takaran barang yang kalian jual secara adil dan seimbang dengan tidak mengurangi atau melebihkannya...".

Pemeriksaan bleed kolom Shihab/Muntakhab: TIDAK ADA bleed — kelima kolom sesuai ayatnya (81 malaikat/Lut; 82 azab Lut; 83 bebatuan; 84 Madyan; 85 takaran).

**D-1472 rentang-lokal 5/5 strong (terjemahan-saja) dan 5/5 (teks utuh — tidak ada ayat gagal; 11:81 bukan pembuka surah).** Kumulatif: REKONSILIASI KOORDINATOR (terjemahan-saja 1.212/1.214 → 1.217/1.219; teks-utuh 511/515 → 516/520 bila diterima).

### §5.8 Asbab — D-17471

**TIDAK ADA kandidat.** 0 pola asbab yang relevan (10 pola standar): 'asbab' 0×, 'sebab turun' 0×, 'turun berkenaan dengan' 0×, 'diturunkanlah ayat ini' 0×, 'turunnya ayat' 0×, 'diturunkan' 0×, 'turunlah ayat' 0×, 'ayat ini turun' 0×, 'turun ketika' 0×. Semua hit 'sebab' adalah konjungsi biasa ("sebab itu/karena", "disebabkan karena"): Tahlili 81 ×1, Wajiz 81 ×1, Jalalayn 81 ×1, Shihab 81 ×1, Muntakhab 81 ×1, Tahlili 82 ×1, Tahlili 84 ×2, Shihab 84 ×1, Muntakhab 84 ×1 — bukan klaim asbabun nuzul. **'Sabab' kapital 0×** (cek case-sensitive eksplisit, pelajaran QS 10 §5 butir 9).

### §5.9 Qiraat + E8 — D-17472, D-17473

**Qiraat: ADA 1 lokus DRAF** — Jalalayn 11:81 atas *imraʾataka* (11:81:19): "dengan dibaca rafa`, yaitu imra-atuka, berkedudukan menjadi badal dari lafal ahadin. Menurut qiraat lain dibaca nashab, yaitu imra-ataka, berkedudukan menjadi istitsna" — tanpa tabel varian, lokus wajib-periksa (P1467). Hitungan: 'qiraat' 1×, 'dibaca' 2× (keduanya di konteks yang sama), 'kiraah'/'bacaan'/'membaca'/'nasakh'/'menasakh' 0×.

**E8 tetap TERBUKA — D-17473:** E8 = "Ujaran malaikat 3:47 tanpa tutup (D-3105) — TAHAN DRAF" (standar §11 Tema E butir 8). Hitungan rentang ini: 'malaikat' Tahlili 81 ×3, Mokhtasar 81 ×1, Wajiz 81 ×1, Jalalayn 82 ×1 (total 6×); 'Jibril' ×1 (Jalalayn 82: "malaikat Jibril mengangkat negeri mereka ke atas kemudian menjatuhkannya"). Rentang ini tidak menutup E8.

---

## §6 Temuan

- **T1 — Akar baru 3 (s-r-y, s-j-l, n-ḍ-d), semua TERVALIDASI** — lokus pertama 81:9, 82:11, 82:12. Total akar lab 900 bila diterima (890 T, 10 D).
- **T2 — Lokus DRAF 3** — ʾ-l-h ×2 (84:8 *l-laha*, 84:12 *ilāhin*), n-w-s ×1 (85:8 *l-nāsa*).
- **T3 — Saksi baru 1: saksi 861** (*ʿinda* 83:2). 862–870 tidak terpakai; bebas berikutnya 862.
- **T4 — D-5839/D-6039 HIDUP di 2 lokus** — 82:2 *jāa*, 85:9 *ashyāahum* (indeks QAC; indeks mentah AQC 85:10 karena token waqf ۖ mendahului — pelajaran QS 10 §5 butir 7).
- **T5 — QC v4 5/5 sesudah strip tatweel (strict 0/5)** — tatweel QC 6 vs Tanzil 0.
- **T6 — AQC strip-06ED+06E2 5/5; residu pasca-strip TIDAK ADA** — U+06ED 2, U+06E2 8.
- **T7 — Rujukan Tahlili BENAR 4/4** — 54:37, 15:73 (11:81); 37:137 (11:83); 83:1-3 (11:84). REF_PAT 0 kandidat — keempatnya ditemukan manual dari segmen Arab inline.
- **T8 — Shihab/Muntakhab bernada tafsir/parafrasa; D-1472 5/5 + 5/5** — potong "( 1 )" pertama R-QS7-04 diterapkan di 11:84 (2× → potong sebelum kedua).
- **T9 — Qiraat ADA 1 lokus (DRAF); asbab TIDAK ADA** — 'Sabab' kapital 0×.
- **T10 — Lema baru 11** vs QS 3–10 + QS 11 awal; vs QS 3–4: 21.
- **T11 — Jebakan adaptasi skrip (didokumentasikan agar tidak terulang):** (a) sed atas `parse-qac-10-81-85.py` meninggalkan nama berkas QAC `morph-10-` dan NTOK lama — skrip parse ditulis baru, bukan sed (pelajaran T11); (b) AQC 11:81 pertama mengembalikan 10:81 — refetch + berkas salah disimpan sebagai `aqc-11-81-WRONG-10-81.json`; (c) `analisis-tafsir-11-81-85.py` menghitung '( 1)' dengan pola salah (`'( 1)'` tanpa spasi akhir — tidak pernah cocok dengan `'( 1 )'`) sehingga menampilkan 0× di 11:84; pengukuran D-1472 yang benar memakai pola `'( 1 )'` di `d1472-ulang` (2×) — skrip sudah diperbaiki dan di-rerun (parsed.json md5 tidak berubah, `.bak` tetap valid); (d) indeks lokus AQC 85:9 bergeser karena token waqf — dikonversi ke nomor morph; (e) cek akar baru mengecualikan rentang QS 11 lebih akhir (urutan lokus); (f) fetch pertama `aqc-11-81.json` salah ayat — selalu verifikasi `number`/`surah` pada respons AQC sebelum parse.
- **T12 — Kasus khusus:** ۞ di kepala 11:84 (rubʿ 93); hizb 23→24 dan rubʿ 92→93 di antara 83 dan 84; Wajiz 11:81 typo sumber "kota tempt tinggalmu" (juga di Qurano 11:81, 1×); Shihab 11:84 catatan kaki panjang (taʿzīr, Aykah); Hamka 'Surat Hud' 2× — keduanya di dalam tafsir QS 4, tetap TIDAK ADA untuk QS 11; 11:82 tanpa waqf sama sekali.

---

## §7 Qurano — D-17469

**TERUKUR (slug `11-hud`, 200 kelima ayat):** rasio difflib kata vs Wajiz **0,9420 / 0,9219 / 1,0000 / 0,9608 / 0,9859**; qurano kar 962/434/400/1052/524 vs Wajiz 959/438/400/1050/524. **11:83 identik penuh (1,0000, same-norm=True).** Seluruh selisih hanya spasi sebelum koma, apostrof/kutip lurus vs kurva, dan spasi di sekitar tanda kurung ("( Lihat: ... )" vs "(Lihat: ...)"). Tanpa BLEED; tanpa kontaminasi XML Word (`w:wordDocument` 0, `mso-` 0 di kelima HTML). Typo sumber "tempt" (Wajiz 11:81) hadir juga di Qurano 11:81 — P1469.

---

## §8 Paralelisme D-1503 — D-17474

**DIKERJAKAN** (`paralel-11-81-85.py`, exit 0; `paralel-11-81-85.out`, 181 baris).

- D-1503 strip-rub: **groups 98, pairs 773**; keep-rub: **groups 97, pairs 772** — tidak berubah dari angka historis (QS 2–6, R-QS7-02).
- Kelima ayat **group size 1** — tidak ada paralel ayat-utuh baru.
- Frasa unik 2-kata: **17 / 5 / 2 / 9 / 2**; 3-kata: **22 / 7 / 5 / 11 / 5** (per ayat 81/82/83/84/85).
- Maximal unik 4+: seluruh ayat (29/12/8/26/14 kata) — masing-masing ayat unik sebagai satu frasa panjang.

Tautan terkuat (frasa 2–3 kata, ≥2 ayat):

- **11:81 ↔ 15:65 (kisah Lut)** — *fa-asri bi-ahlika*, *bi-ahlika biqiṭ'ʿin*, *biqiṭ'ʿin mina*, *walā yaltafit*, *yaltafit minkum*, *minkum aḥadun*, *fa-asri bi-ahlika biqiṭ'ʿin*, *bi-ahlika biqiṭ'ʿin mina*, *biqiṭ'ʿin mina al-layli*, *walā yaltafit minkum*, *yaltafit minkum aḥadun* (semua 2 ayat); *mina al-layli* 5 ayat (10:27, 11:81, 11:114, 15:65, 51:17); *al-layli walā* 2 ayat (2:187, 11:81); *aḥadun illā* 2 ayat (2:102, 11:81); *illā im'ra-ataka* 2 ayat (11:81, 29:33); *mā aṣābahum* 3 ayat (3:172, 11:81, 22:35).
- **11:82 ↔ 15:74** — *ʿāliyahā sāfilahā*, *sāfilahā wa-amṭarnā*, *ʿāliyahā sāfilahā wa-amṭarnā*, *ḥijāratan min sijjīlin* (semua 2 ayat); *falammā jāa* 6 ayat (10:80, 11:66, 11:82, 15:61, 26:41, 27:36); *jāa amrunā* 6 ayat (11:40, 11:58, 11:66, 11:82, 11:94, 23:27); *falammā jāa amrunā* 2 ayat (11:66, 11:82); *ḥijāratan min* 4 ayat (8:32, 11:82, 15:74, 51:33); *min sijjīlin* 3 ayat (11:82, 15:74, 105:4).
- **11:83 ↔ 51:34** — *musawwamatan ʿinda*, *musawwamatan ʿinda rabbika* (2 ayat); *ʿinda rabbika* 10 ayat (7:206, 11:83, 12:42, 17:38, 18:46, 19:76, 22:47, 41:38, 43:35, 51:34); *rabbika wamā* 6 ayat; *wamā hiya* 3 ayat (11:83, 33:13, 74:31); *mina l-ẓālimīna* 6 ayat (2:35, 6:52, 7:19, 10:106, 11:83, 21:87).
- **11:84 ↔ 7:85 + 29:36 (Madyan/Syuʿayb)** — *wa-ilā madyana*, *madyana akhāhum*, *akhāhum shuʿayban* (3 ayat: 7:85, 11:84, 29:36); *shuʿayban qāla* 2 ayat (7:85, 11:84); *qāla yāqawmi* 19 ayat; *yāqawmi uʿ'budū* 9 ayat; *uʿ'budū l-laha* 16 ayat; *l-laha mā lakum* 10 ayat; *mā lakum min* 14 ayat; *lakum min ilāhin* 10 ayat; *min ilāhin ghayruhu* 9 ayat; *akhāfu ʿalaykum ʿadhāba* / *ʿalaykum ʿadhāba yawmin* 6 ayat (7:59, 11:3, 11:26, 11:84, 26:135, 46:21).
- **11:85 ↔ 7:85 + 26:183 (Syuʿayb)** — *walā tabkhasū*, *tabkhasū l-nāsa*, *l-nāsa ashyāahum*, *ashyāahum walā*, *walā tabkhasū l-nāsa*, *tabkhasū l-nāsa ashyāahum*, *l-nāsa ashyāahum walā* (3 ayat: 7:85, 11:85, 26:183); *ashyāahum walā taʿthaw* 2 ayat (11:85, 26:183); *l-mik'yāla wal-mīzāna* 2 ayat (11:84, 11:85); *wal-mīzāna bil-qis'ṭi* 2 ayat (6:152, 11:85); *bil-qis'ṭi walā* 3 ayat (5:8, 11:85, 55:9); *walā taʿthaw* / *taʿthaw fī* / *l-arḍi muf'sidīna* / *walā taʿthaw fī* / *taʿthaw fī l-arḍi* / *fī l-arḍi muf'sidīna* 5 ayat (2:60, 7:74, 11:85, 26:183, 29:36); *fī l-arḍi* 176 kata-murni (170 ayat).

---

## §9 Rekap dan serah terima

### §9.1 Rekap D (D-17441–D-17478 terpakai; D-17479–D-17500 tidak terpakai)

| D | Isi |
|---|---|
| D-17441 | Teks Arab (SHA per ayat) |
| D-17442 | NTOK 29/12/8/26/14 = 89; karakter Arab 829 |
| D-17443 | Transliterasi SKB 1987 (17 selisih skrip-vs-QAC) |
| D-17444 | Waqf 10 (ۖ 5, ۚ 4, ۞ 1) |
| D-17445 | Codepoint (syaddah 23, dagger-alif 8, waslah 14, maddah 6, sukun 48, U+06DF 7, fathatan 3, dammatan 1, kasratan 9, U+06E5 2, U+0621 2; U+06E0 0; tatweel 0) |
| D-17446 | Bimas 403 (gagal ke-237; lubang 1.169 ayat) |
| D-17447 | Bayna 404 (5.419 byte, md5 334c1345dd784ef6f7136beb8709751a) |
| D-17448 | Saheeh (mentah 1.047 kar; bersih 1.018 kar; `<sup>` 1) |
| D-17449 | R33 (1.216 kar) |
| D-17450 | Pra-2019 (1.310 kar) |
| D-17451 | Rasio difflib R33 vs pra-2019 (0,7908 / 0,6306 / 0,9310 / 0,9054 / 0,8873) |
| D-17452 | Tanda akhir R33 vs pra-2019 |
| D-17453 | §3.5 DRAF (Bimas) — P1463 |
| D-17454 | QC v4 (kata murni 5/5; strict 0/5; strip tatweel 5/5) |
| D-17455 | AQC (U+06ED 2, U+06E2 8; strip 5/5; residu TIDAK ADA) |
| D-17456 | D-5839/D-6039 HIDUP di 2 lokus (82:2, 85:9) |
| D-17457 | Batas mushaf (230→231, rukuk 189→190, hizb 23→24, rubʿ 92→93, juz 12) |
| D-17458 | Morfologi (89/89; 59 berkonten + 30 fungsi) |
| D-17459 | Akar/lema (51 akar, 53 lema, 2 berlema ganda) |
| D-17460 | Akar baru 3 (s-r-y, s-j-l, n-ḍ-d) |
| D-17461 | Lokus DRAF 3 (ʾ-l-h ×2, n-w-s ×1) |
| D-17462 | Saksi baru 861 (ʿinda 83:2); 862–870 tidak terpakai |
| D-17463 | Lema tanpa preseden QS 3–4: 21; benar-benar baru: 11 |
| D-17464 | Keputusan kelas / preseden |
| D-17465 | Hitungan kelas |
| D-17466 | Hamka TIDAK ADA |
| D-17467 | Mishbah TIDAK ADA; F-334 tetap 95 |
| D-17468 | Panjang tafsir (Tahlili 7.565/1.061; Wajiz 3.371/486; Jalalayn 3.266/500; Mokhtasar 2.120/305) |
| D-17469 | Qurano (rasio 0,9420 / 0,9219 / 1,0000 / 0,9608 / 0,9859; 11:83 identik) |
| D-17470 | D-1472 (terjemahan-saja 5/5; teks-utuh 5/5; potong "( 1 )" di 11:84) |
| D-17471 | Asbab TIDAK ADA ('Sabab' kapital 0×) |
| D-17472 | Qiraat ADA 1 lokus DRAF (Jalalayn 11:81) |
| D-17473 | E8 tetap TERBUKA |
| D-17474 | D-1503 (98/773, 97/772; kelima ayat grup 1) |
| D-17475 | Rujukan Tahlili BENAR 4/4 (54:37, 15:73, 37:137, 83:1-3) |
| D-17476 | Jebakan adaptasi skrip (T11) |
| D-17477 | Kasus khusus (T12) |
| D-17478 | Rekap serah terima (§9) |

### §9.2 Pertanyaan terbuka

**P (P1463–P1470 terpakai; blok habis):**

- **P1463 — §3.5 DRAF (Bimas):** Bimas web-api 403 identik QS 7/8/9/10 — tetap DRAF; apakah ada jalur Bimas alternatif untuk QS 11?
- **P1464 — Hamka TIDAK ADA untuk QS 11:** `hamka02.txt` berakhir di penutup QS 4 — apakah ada berkas Hamka lanjutan (QS 5+) yang belum masuk lab?
- **P1465 — Mishbah TIDAK ADA untuk QS 11:** `mishbah2.txt` berakhir di tengah ayat 153 QS 4 — apakah ada berkas Mishbah lanjutan? F-334 tetap 95 sampai ada sumbernya.
- **P1466 — Shihab/Muntakhab bernada tafsir/parafrasa:** rasio panjang Shihab-terj/R33-bersih 1,5317 / 1,5570 / 2,2262 / 2,1371 / 2,1047 (lanjutan P954/P1290) — apakah label "terjemahan" pada kolom ini perlu dicatat sebagai parafrasa di standar?
- **P1467 — Qiraat 11:81 DRAF:** Jalalayn atas *imraʾataka* (11:81:19) — *imra-atuka* rafaʿ (badal) vs *imra-ataka* naṣab (istiṡnāʾ). Lokus wajib-periksa; tanpa tabel varian dari ingatan.
- **P1468 — Insiden AQC 11:81:** AlQuranCloud mengembalikan 10:81 pada fetch pertama; diperbaiki dengan refetch; berkas salah disimpan sebagai `aqc-11-81-WRONG-10-81.json`. Apakah insiden ini perlu dicatat di standar sebagai peringatan verifikasi `number`/`surah` pada setiap respons AQC?
- **P1469 — Typo sumber Wajiz 11:81 "kota tempt tinggalmu":** hadir juga di Qurano 11:81 (1×). Apakah typo sumber ini dicatat sebagai cacat hulu (tanpa perbaikan) atau dilaporkan ke hulu?
- **P1470 — *l-ẓālimīna* N vs ADJ terbelah:** preseden N 23× / ADJ 9× di morph-table (10:85:10 ADJ); dossier ini memakai N (tag pertama QAC). Perlukah keputusan lab yang mengunci kelas *ẓālim* (N vs ADJ)?

**Q (Q573–Q576 terpakai; blok habis):**

- **Q573 — *l-nāsa* n-w-s DRAF (QS 10 + standar §3) vs TERVALIDASI di QS 4/6 (6 lokus):** n-w-s terbelah DRAF 48 vs T 6 di morph-table. Dossier ini memakai DRAF (11:85:8). Perlukah keputusan lab yang menyatukan status n-w-s?
- **Q574 — *alaysa* V (preseden QS 6, 2×) vs INTG (preseden QS 4/9 untuk verba berawalan alif istifham lain):** dossier ini memakai V (11:81:27, lema *laysa*).
- **Q575 — *yālūṭu* PN fungsi (QS 10) vs status 'nama diri' (QS 5/7):** dossier ini memakai PN fungsi (11:81:2; juga 84:2 *madyana*, 84:4 *shuʿayban*).
- **Q576 — *bibaʿīdin* 83:8 N *baʿīd* BUKAN saksi:** lema *baʿīd* ≠ *baʿd*; preseden *baʿīdan* ADJ QS 4 tidak pernah dinomori.

### §9.3 Serah terima

- Rentang berikutnya: **11:86–90** (pekerja paralel berikutnya).
- Nomor berikutnya (untuk koordinator): D-17501, P1471, Q577, saksi 862.
- Angka kumulatif untuk koordinator (REKONSILIASI KOORDINATOR): token +89 (28.111 → 28.200 bila diterima); akar baru +3 (897 → 900; 890 T, 10 D); waqf +10 (2.011 → 2.021); D-1472 terjemahan-saja lokal 5/5 (1.212/1.214 → 1.217/1.219); teks-utuh lokal 5/5 (511/515 → 516/520); Bimas gagal 236 → 237; lubang 1.164 → 1.169 ayat; saksi 861 terpakai, bebas berikutnya 862.
- Juz 12 s.d. 11:85: REKONSILIASI KOORDINATOR (token 11:6–11:80 milik rentang paralel lain).
- D-17479–D-17500 tidak terpakai.

### §9.4 Koreksi atas dossier lalu

Tidak ada koreksi atas dossier QS 10. Dua catatan pola dari dossier ini untuk rentang QS 11 berikutnya: (1) selalu verifikasi `number`/`surah` pada respons AQC sebelum parse (insiden P1468); (2) pola hitung `'( 1)'` di skrip analisis-tafsir harus `'( 1 )'` (dengan spasi akhir) — sudah diperbaiki di skrip rentang ini (T11c).

---

## Berkas kerja

Semua di `~/workspace/goals/qur-an-corpus-lab/hidden_files/`:

- `dossier-al-hud-11-81-85.md` (dossier ini)
- `morph-table-11-81-85.json` (89 baris, satu per token QAC)
- `d1472-ulang-11-81-85.py` + `d1472-ulang-11-81-85.out` + `d1472-ulang-11-81-85.json`
- `prompt-crosscheck-gemini-11-81-85.md`, `prompt-crosscheck-openclaw-11-81-85.md` (ditulis saja, BELUM dikirim)
- `fetch-11-81-85-web.py` + `.out`
- `fetch-11-81-85-qac.py` + `.log`
- `parse-qac-11-81-85.py` + `.out`
- `morph-rows-11-81-85.json`
- `translit-11-81-85.py` + `.out`
- `analisis-11-81-85.py` + `.out`
- `analisis-tafsir-11-81-85.py` + `.out`
- `paralel-11-81-85.py` + `.out`
- `surahquran-11-81-85-parsed.json` + `.bak` (23.663 byte, md5 `a6489be3d9f2605d9d3d8d850b1cceb3`)
- `surahquran-11-8*.html`, `qurano-11-8*.html`, `bayna-11-81-85.html`, `bimas-11-81-85-*.json/html`
- `qc-11-81-85/` (qc-11-81..85.json), `qac-11-81-85/` (qac-11-81..85.json)
- `aqc-11-*.json`, `aqc-id-11-*.json`, `aqc-11-81-WRONG-10-81.json` (berkas salah ayat, disimpan sebagai bukti insiden)
