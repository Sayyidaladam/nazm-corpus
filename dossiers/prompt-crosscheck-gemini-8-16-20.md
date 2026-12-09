# Prompt Crosscheck Gemini — QS 8 Al-Anfal 8:16–20 (rentang 4 dari 15)

Anda adalah pemeriksa independen (cross-checker) untuk lab korpus Al-Qur'an. Tugas Anda: memeriksa 10 klaim berikut dari dossier rentang QS 8:16–20. Untuk setiap klaim, nyatakan **COCOK** (klaim benar), **TIDAK COCOK** (klaim salah, sertakan bukti), atau **TIDAK DAPAT DIPERIKSA** (sumber tidak dapat diakses / tidak cukup bukti). Jangan menambah klaim baru di luar daftar. Jangan mengisi tafsir yang kosong dari tafsir lain. Teks Arab hanya dari mushaf Uthmani (Tanzil / quran.com Uthmani); jangan menyalin tatweel dari Quran.com.

Konteks rentang: QS 8 Al-Anfal ayat 16–20. NTOK (jumlah kata per ayat): 8:16 = 20; 8:17 = 21; 8:18 = 6; 8:19 = 24; 8:20 = 11; total 82.

## Klaim 1 — NTOK dan teks Arab
NTOK per ayat adalah 20 / 21 / 6 / 24 / 11 (total 82). Teks Arab ayat 16–20 sama byte-per-byte dengan mushaf Uthmani Tanzil (SHA-256 per ayat: 8:16 `6e4976ee2f7c4a33b6534994ca37d52cf32e44ffe59cce37c92be1c8e4b58d0e`; 8:17 `17bb848d2787f8958f8c63584a049832e922d355a359a9866ed166cd2f97b4b3`; 8:18 `eb6ed1d020bf5069bc35497ce8ae7f75a9c41ff796b10008aaea1c2e7b825b8d`; 8:19 `a5cf3c125637b9c72885d7e7f1e11fedc6d20f040b28ff53e26d469e0a877092`; 8:20 `4403bb7843c234b183e7cfea0a07c3efbf456393cc42d3a282b15bc874b770cf`). Periksa: hitung kata per ayat dari Tanzil dan bandingkan hash-nya.

## Klaim 2 — Akar baru ḥ-w-z
Akar **ḥ-w-z** adalah akar baru di lab (kemunculan pertama 8:16:9 *mutaḥayyizan*, lema *mutaḥayyiz*, kata benda, TERVALIDASI). Periksa: apakah akar ḥ-w-z (atau lema *mutaḥayyiz*) pernah muncul di QS 2–7 (atau di bagian lain Qur'an dengan makna yang sama)? Bila ada kemunculan lebih awal di Qur'an, sebutkan lokusnya.

## Klaim 3 — Lokus DRAF, saksi, waqf
(a) Ada **7 lokus DRAF**, semuanya akar ʾ-l-h (Allah): 8:16:16, 8:17:4, 8:17:11, 8:17:19, 8:18:3, 8:19:22, 8:20:5. (b) **Saksi ẓarf baru: 0** — satu-satunya kata kelas LOC adalah 8:19:23 *maʿa* (tanpa akar, fungsi, bukan saksi); *yawma-idhin* 8:16:3 dan *idh* 8:17:8 adalah kelas T tanpa akar (bukan saksi). (c) **Waqf rentang: 6** (ۖ×3, ۚ×3, ۞×0). Periksa ketiganya dari teks Uthmani.

## Klaim 4 — Batas mushaf
Batas mushaf (QC + AQC sepakat 5/5): 8:16 halaman 178, rukuk 147; 8:17–19 halaman 179, rukuk 147; 8:20 halaman 179, rukuk 148; semuanya hizb 18, rubʿ 71, Juz 9. Periksa dari mushaf cetak / api.quran.com (verses/by_key dengan fields page_number, ruku, hizb, rub, juz).

## Klaim 5 — QC v4 dan AQC
(a) QC v4 (api.quran.com, code_v4): strict 2/5 cocok dengan Tanzil; sesudah strip tatweel 5/5. Tatweel QC ×5 vs Tanzil ×1 — tatweel tambahan QC: 8:17 kata 3 dan 10 (*walākinna*), 8:18 kata 6 (*al-kāfirīna*), 8:20 kata 1 (*yāayyuhā*); tatweel Tanzil 8:19 kata 18 (*shayʾan*) dipakai juga oleh QC dan AQC. (b) AQC: U+06ED ×4 dan U+06E2 ×3 (Tanzil 0); strip-06ED saja 4/5 (8:16 gagal, butuh strip 06E2 juga); strip-06ED+06E2 5/5; residu pasca-strip tidak ada. Periksa dari api.quran.com (code_v1/code_v2) dan Tanzil.

## Klaim 6 — D-5839/D-6039 HIDUP di 4 lokus
Di 4 lokus, QC dan AQC sepakat memakai U+0621 (bukan U+0654): 8:16:13 *bāa*, 8:17:18 *balāan*, 8:19:4 *jāakumu*, 8:20:3 *ʾāmanū*. Periksa: apakah di keempat lokus itu kedua sumber memang memakai U+0621? Apakah normalisasi satu-arah U+0621→U+0654 atas AQC saja akan merusak keempatnya?

## Klaim 7 — Qurano
Qurano (slug `8-al-anfal`) memuat ringkasan Kemenag (= Wajiz) untuk 8:16–20; rasio difflib kata terhadap Wajiz: 0,9595 / 1,0000 / 1,0000 / 1,0000 / 0,9459; selisih 8:16 dan 8:20 hanya spasi sebelum tanda baca. Periksa dari qurano.com (surah 8-al-anfal, ayat 16–20).

## Klaim 8 — Paralel bermakna
Paralel berikut benar (frasa sama, lokus sama): 8:16↔3:162 *mina l-lahi wamawāhu jahannamu wabi'sa l-maṣīru* (5 kata); 8:16↔2:61/3:112 *bighaḍabin mina l-lahi*; 8:17↔8:53 *l-laha samīʿun ʿalīmun*; 8:18↔40:25 *kaydi l-kāfirīna*; 8:19↔9:3 *khayrun lakum wa-in* dan *fahuwa khayrun lakum* (juga 2:271); 8:19↔4:146 *maʿa l-mu'minīna*; 8:20↔4:59/47:33 *āmanū aṭīʿū l-laha*; 8:20↔44:14 *tawallaw ʿanhu*. Periksa setiap pasangan dari teks Uthmani.

## Klaim 9 — Rujukan Tahlili BENAR
Rujukan ayat yang dikutip Tafsir Kemenag (Tahlili) benar: 9:14, 4:104, 2:249 (di 8:17); 24:51, 2:285 (di 8:20). Kutipan Arab memakai rasm imla'i (mis. *qātilūhum* dengan alif penuh di 9:14 vs dagger-alif Tanzil; *rasūlihi* tanpa waw kecil U+06E5 di 24:51 dan 2:285). Periksa: apakah ayat-ayat yang dikutip memang berbunyi demikian di Tanzil (tanpa tashkeel)?

## Klaim 10 — D-1472, asbab, qiraat, E8
(a) **D-1472: 5/5** (terjemahan-saja dan teks utuh) — kolom Shihab/Muntakhab surahquran untuk 8:16–20 tidak memuat "( 1)". (b) **Asbab 2 kandidat, TAHAN DRAF:** 8:17 (Ibnu 'Abbas: Rasulullah memerintahkan Ali mengambil segenggam tanah lalu melemparkannya kepada kaum musyrikin); 8:19 (as-Suddi dari Mujahid: kaum musyrikin memegang tirai Ka'bah dan berdoa meminta kemenangan sebelum Badar). Periksa apakah kedua riwayat ini memang tercatat sebagai asbab nuzul kedua ayat tersebut di kitab-kitab asbab nuzul (mis. al-Wahidi, as-Suyuti, al-ʿAzizi) — bila tidak ada, nyatakan TIDAK DAPAT DIPERIKSA. (c) **Qiraat DRAF:** Jalalayn 8:19 mencatat *inna* (kasrah, jumlah isti'naf) vs *anna* (dengan taqdir lam) — lokus 8:19:21 *wa-anna*. (d) **E8 tetap TERBUKA:** kata 'malaikat' dan 'Jibril' tidak muncul di tafsir rentang ini.

---
Catatan: hasil cross-check ini hanya bahan perbandingan, bukan validasi. DRAF tidak boleh dinaikkan statusnya oleh cross-check ini.
