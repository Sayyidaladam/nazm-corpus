# Dossier QS 9 At-Tawbah 9:111–115

**Rentang:** 9:111–115 (5 ayat, Juz 11) · **Juz:** 11 · **Surah:** At-Tawbah (9)
**Tanggal kerja:** 8–9 Desember 2026 · **Status:** SELESAI (dossier) — crosscheck BELUM DIKIRIM

## §1 Pendahuluan

Rentang ini berisi janji jual-beli dengan Allah dan sifat-sifat mukmin sempurna: ayat 111 (Allah membeli jiwa dan harta mukmin dengan surga; mereka berperang lalu membunuh atau terbunuh — janji benar dalam Taurat, Injil, dan Al-Qur'an; bergembiralah, itulah kemenangan besar), 112 (sifat-sifat mereka: bertobat, beribadah, memuji, mengembara/berpuasa, rukuk-sujud, amar makruf nahi mungkar, menjaga batas-batas Allah — gembirakanlah mukmin), 113 (tidak sepatutnya Nabi dan mukmin memohonkan ampun bagi musyrik, walau kerabat, sesudah jelas mereka penghuni Jahim), 114 (istigfar Ibrahim untuk ayahnya hanyalah karena janji; setelah jelas ayahnya musuh Allah, Ibrahim berlepas diri — Ibrahim itu awwāh ḥalīm), 115 (Allah tidak akan menyesatkan suatu kaum sesudah memberi petunjuk sampai dijelaskan apa yang harus mereka jauhi).

**Ringkasan angka rentang ini:**

| Ukuran | Nilai |
|---|---|
| Token (NTOK) | 37 / 16 / 20 / 22 / 18 = **113** |
| Karakter Arab (Tanzil) | 330 / 190 / 160 / 177 / 122 = **979** |
| Akar berbeda | 51 (59 lema; 7 akar berlema ganda: b-sh-r, b-y-n, b-y-ʿ, gh-f-r, q-t-l, w-ʿ-d, ʾ-m-n) |
| Akar BARU | **2 — s-y-ḥ, ʾ-w-h** |
| Total akar lab | **REKONSILIASI KOORDINATOR** (+2 bila diterima) |
| Lokus DRAF | **8** (ʾ-l-h 7×, ʾ-w-l 1×) |
| Saksi ẓarf BARU | **1 — saksi 502** (115:6 *baʿda*); 503–504 tidak terpakai |
| Waqf | 9 (ۖ ×1, ۗ ×1, ۚ ×6, ۞ ×1); tanpa ۞ = 8, dengan ۞ = 9 (۞ 1); kumulatif total **REKONSILIASI KOORDINATOR** |
| Mushaf | halaman **[204, 205]**; rukuk **169**; hizb **21**, rubʿ **82**, juz **11** |
| F-334 | **95** (tetap; TIDAK TERUKUR untuk rentang ini — bukan +0) |
| D-1472 | rentang-lokal **5/5 strong** (terjemahan-saja) dan teks utuh **5/5**; kumulatif **REKONSILIASI KOORDINATOR** |
| D-1503 | **tidak berubah** (98/773, 97/772); paralel ayat-utuh baru: **TIDAK ADA** di rentang ini |
| Bimas | **gagal ke-211**; lubang **1041 ayat** (REKONSILIASI KOORDINATOR) |
| Bayna.co | MATI (404; md5 `dcb88c81e7a8a14ef9141e3c1f54e8df`) |
| Nomor D | **D-14942–D-14980** (39 butir); D-14981–D-15001 tidak terpakai (21 nomor) |

## §2 Metode

Sama seperti rentang lalu (dossier 8:1–5), dengan penekanan:

- **Teks Arab HANYA dari** `hidden_files/tanzil/quran-uthmani-txt2.txt`, diverifikasi SHA-256 byte-per-byte per ayat; salinan warisan tidak dipercaya, tidak ada transkripsi tangan. Berkas Tanzil SHA-256: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (COCOK). **§3.1 disalin programatis dari Tanzil** (digest dibangkitkan skrip, lalu diverifikasi byte-per-byte — pelajaran QS 7: 34 sel Arab ketikan tangan harus diperbaiki koordinator).
- **NTOK dihitung sendiri dari Tanzil dan disilang QC v4 SEBELUM fetch QAC; token waqf BUKAN kata; QS 9 TIDAK ADA basmalah** (baris Tanzil 9:1 dimulai *barāʾah*) — tidak ada pengurang basmalah; NTOK 37/16/20/22/18 = 113. QAC Leeds `wordmorphology.jsp` per lokus (113/113, bad = []), mentah disimpan di `qac-9-111-115/`, diparse ke `morph-rows-9-111-115.json`. Parser QAC menangani akar kuadriliteral — di rentang ini 0 lokus kuadriliteral, tetapi cabang parser tetap ada.
- **Terjemahan:** Kemenag 2019 + Saheeh International. Bimas dibaca langsung dan bukti gagalnya disimpan (403 terus). Quran.com resource 33 (R33) adalah redaksi ketiga, bukan Bimas 2019 — §3.5 diberi label DRAF. Transliterasi SKB 1987 (gabungan kata QAC, D-12925; tidak ada selisih skrip-vs-QAC yang dihitung terpisah untuk QS 9 — transliterasi ADALAH bentuk QAC).
- **Tafsir** Hamka/Quraish Shihab/Kemenag diringkas dengan kata sendiri; uraian tafsir kosong TIDAK diisi dari tafsir lain. Status TERVALIDASI/DRAF per akar. Saksi ẓarf per-lokus (kriteria R-QS8-06, diputuskan pengguna: lokus ẓarf berakar TERVALIDASI kelas LOC/T + N-temporal → saksi; T murni fungsi tanpa akar → BUKAN saksi; DRAF-bentuk → bukan; N-kelas ẓarf-makan yang berfungsi genitif → BUKAN saksi). Asbab TAHAN DRAF bila belum terverifikasi dari sumber primer (ILL ditunda atas keputusan pengguna 2026-12-08). Qiraat selain Hafs DRAF tanpa tabel varian (pola grep mencakup “membaca” selain “dibaca”). Akar baru diverifikasi 0-hit pola eksak `| akar |` (string count, BUKAN regex — jebakan ṣ/ṭ QS 7) atas seluruh berkas .md di hidden_files (KECUALI `dossier-al-taubah-9-*.md` yang ditulis paralel oleh pekerja lain) DAN dicek vs `morph-table-*.json` rentang lain (kunci `akar`) DAN `morph-rows-3-*.json` (kunci `root` — perbaikan bug warisan `roots_in_jsons`).
- **F-334** metode TERKUNCI (sensitif-tanda-baca, atas blok Mishbah UTUH termasuk terjemahan dan komentar — jangan hitung ulang rentang lalu). Tidak ada blok Mishbah untuk rentang ini, sehingga F-334 tidak dapat diukur; dicatat “tidak terukur”, BUKAN +0. **Normalisasi AQC** U+0621→U+0654 hanya per-lokus, tidak pernah global (D-5839/D-6039). Prosedur strip AQC: strip U+06ED + U+06E2; difflib autojunk=False.
- **D-1472 normalizer DIPERLUAS (putusan koordinator D-7482, 2026-12-02):** kupas apostrof/tanda kutip AWAL (`'`, `‘`, `"`, `“`) di samping koma penutup (D-7237) — berlaku ke depan; normalizer juga menyatukan `'` lurus → `’` kurva dan mengupas `“”"` di mana saja. D-1472 diukur atas teks Shihab/Muntakhab surahquran APA ADANYA dan atas bagian terjemahan saja (putusan D-7540) — di rentang ini "( 1)" 0×, sehingga teks utuh = terjemahan; lihat `d1472-ulang-9-111-115.py`.
- **Jebakan adaptasi skrip (T5/D-8663, rentang 6:26–30; T13/D-8727, rentang 6:31–35; T11, rentang 6:161–165; T11, rentang 7:1–5; T11, rentang 8:1–5):** (a) skrip QS 8 yang diadaptasi semula masih membaca `surahquran-8-{a}.html` / `qurano-8-{a}.html` — pola nama itu TIDAK tercakup penggantian string; (b) dict NTOK hardcoded — pola dengan spasi itu TIDAK tercakup penggantian string, sehingga run mati KeyError; (c) tuple tag Mishbah / daftar uji ukuran grup D-1503 / nilai dict NTOK di badan skrip — ketiganya tidak tercakup penggantian string bila hanya kunci yang diganti. **Diperiksa di rentang ini:** adaptasi dilakukan dengan transformasi Python eksplisit (bukan sed buta) + grep verifikasi `surahquran-8|qurano-8|aqc-8|qac-8|qc-8|QS 8|Surah 8` = 0 sisa di skrip baru; NTOK ditulis baru (bukan hasil sed). Dua bug generator tertangkap di rentang ini: (i) `.format()` atas templat berisi `{http_code}` melempar KeyError sesudah `open('w')` memotong berkas (berkas 0-byte) — diperbaiki dengan `.replace()` placeholder; (ii) `{{v}}`/`{{i}}` ganda lolos ke skrip hasil (nama berkas literal `{v}`) — diperbaiki dan skrip dibangkitkan ulang. QC-words sempat salah hitung (memakai `text_uthmani` yang None pada objek kata + menyertakan penanda `end`) — diperbaiki ke `char_type_name=='word'`. Lihat T-jebakan di §6.
- **Angka kumulatif:** rentang QS 9 lain berjalan paralel, sehingga total lab, total akar lab, D-1472 kumulatif, waqf kumulatif, dan Juz 11 TIDAK dapat diketahui dari rentang ini saja — semuanya ditulis **REKONSILIASI KOORDINATOR** dan hanya angka rentang-lokal yang dilaporkan. Keadaan berjalan sebelum QS 9 (untuk referensi, dari tugas): total lab 23.780 token (23.751 + 29 Fatihah); akar lab 855 (845 TERVALIDASI, 10 DRAF); D-1472 kumulatif terjemahan-saja 975/976, teks-utuh 278/279 (mentah 278/280); waqf total 1.717; Juz 10 s.d. 8:75 = 644; Bimas gagal kumulatif 188, lubang 926 ayat; F-334 = 95; E8 TERBUKA; D-48 KONFLIK. **Turunan rentang-lokal untuk koordinator (bukan klaim kumulatif):** +113 token; +2 akar baru (s-y-ḥ, ʾ-w-h); D-1472 lokal 5/5 (→ 980/981 terjemahan-saja bila diterima); waqf +9 (→ 1726 bila diterima).
- Perintah verifikasi exit-code-safe (`grep -c ... || true`, `diff ... || true` bila perbedaan diharapkan); nilai dari hitungan/output, bukan exit code.

## §3 Teks dan terjemahan

### §3.1 Teks Arab (Tanzil) dan transliterasi (D-14942–D-14944)

| Ayat | Arab (Tanzil, UTF-8) |
|---|---|
| 9:111 | ۞ إِنَّ ٱللَّهَ ٱشْتَرَىٰ مِنَ ٱلْمُؤْمِنِينَ أَنفُسَهُمْ وَأَمْوَٰلَهُم بِأَنَّ لَهُمُ ٱلْجَنَّةَ ۚ يُقَٰتِلُونَ فِى سَبِيلِ ٱللَّهِ فَيَقْتُلُونَ وَيُقْتَلُونَ ۖ وَعْدًا عَلَيْهِ حَقًّا فِى ٱلتَّوْرَىٰةِ وَٱلْإِنجِيلِ وَٱلْقُرْءَانِ ۚ وَمَنْ أَوْفَىٰ بِعَهْدِهِۦ مِنَ ٱللَّهِ ۚ فَٱسْتَبْشِرُوا۟ بِبَيْعِكُمُ ٱلَّذِى بَايَعْتُم بِهِۦ ۚ وَذَٰلِكَ هُوَ ٱلْفَوْزُ ٱلْعَظِيمُ |
| 9:112 | ٱلتَّٰٓئِبُونَ ٱلْعَٰبِدُونَ ٱلْحَٰمِدُونَ ٱلسَّٰٓئِحُونَ ٱلرَّٰكِعُونَ ٱلسَّٰجِدُونَ ٱلْـَٔامِرُونَ بِٱلْمَعْرُوفِ وَٱلنَّاهُونَ عَنِ ٱلْمُنكَرِ وَٱلْحَٰفِظُونَ لِحُدُودِ ٱللَّهِ ۗ وَبَشِّرِ ٱلْمُؤْمِنِينَ |
| 9:113 | مَا كَانَ لِلنَّبِىِّ وَٱلَّذِينَ ءَامَنُوٓا۟ أَن يَسْتَغْفِرُوا۟ لِلْمُشْرِكِينَ وَلَوْ كَانُوٓا۟ أُو۟لِى قُرْبَىٰ مِنۢ بَعْدِ مَا تَبَيَّنَ لَهُمْ أَنَّهُمْ أَصْحَٰبُ ٱلْجَحِيمِ |
| 9:114 | وَمَا كَانَ ٱسْتِغْفَارُ إِبْرَٰهِيمَ لِأَبِيهِ إِلَّا عَن مَّوْعِدَةٍ وَعَدَهَآ إِيَّاهُ فَلَمَّا تَبَيَّنَ لَهُۥٓ أَنَّهُۥ عَدُوٌّ لِّلَّهِ تَبَرَّأَ مِنْهُ ۚ إِنَّ إِبْرَٰهِيمَ لَأَوَّٰهٌ حَلِيمٌ |
| 9:115 | وَمَا كَانَ ٱللَّهُ لِيُضِلَّ قَوْمًۢا بَعْدَ إِذْ هَدَىٰهُمْ حَتَّىٰ يُبَيِّنَ لَهُم مَّا يَتَّقُونَ ۚ إِنَّ ٱللَّهَ بِكُلِّ شَىْءٍ عَلِيمٌ |

SHA-256 per ayat (dari berkas Tanzil, hex penuh — D-14942):
- 9:111 `8c2a2b0f4fdb8d46712c25b619b2a774b4b461dfcbb6f175f73c75bed2e5f136`
- 9:112 `76ac9f14eca93135cfcce46fa5370dd985b49d082308532ba3833f78b71c96cc`
- 9:113 `7ee7128b0dc48ad3a691562fa7f5e8a22885b6d0ab88d17e60164ea916b363da`
- 9:114 `f7afd1a8e50c8ee78b317399e3ff9035031606b135034cefba79e25d8c8fa106`
- 9:115 `1500d6536272c60a93a67e2182b90d406f597f1db1f33aaf5698c07879e7dd5c`

NTOK: 9:111 = 37 / 9:112 = 16 / 9:113 = 20 / 9:114 = 22 / 9:115 = 18 — **total 113** (D-14943; QS 9 TIDAK ADA basmalah — tidak ada pengurang; token waqf bukan kata).
Karakter Arab (Tanzil): 9:111 = 330 / 9:112 = 190 / 9:113 = 160 / 9:114 = 177 / 9:115 = 122 — **total 979**.
Surah 9 s.d. 9:115, Juz 11 s.d. 9:115, dan total lab = **REKONSILIASI KOORDINATOR**.

**Transliterasi (SKB 1987; bentuk token QAC dipakai — D-14944):**
- 9:111: *inna l-laha ish'tarā mina l-mu'minīna anfusahum wa-amwālahum bi-anna lahumu l-janata yuqātilūna fī sabīli l-lahi fayaqtulūna wayuq'talūna waʿdan ʿalayhi ḥaqqan fī l-tawrāti wal-injīli wal-qur'āni waman awfā biʿahdihi mina l-lahi fa-is'tabshirū bibayʿikumu alladhī bāyaʿtum bihi wadhālika huwa l-fawzu l-ʿaẓīmu*
- 9:112: *al-tāibūna l-ʿābidūna l-ḥāmidūna l-sāiḥūna l-rākiʿūna l-sājidūna l-āmirūna bil-maʿrūfi wal-nāhūna ʿani l-munkari wal-ḥāfiẓūna liḥudūdi l-lahi wabashiri l-mu'minīna*
- 9:113: *mā kāna lilnnabiyyi wa-alladhīna āmanū an yastaghfirū lil'mush'rikīna walaw kānū ulī qur'bā min baʿdi mā tabayyana lahum annahum aṣḥābu l-jaḥīmi*
- 9:114: *wamā kāna is'tigh'fāru ib'rāhīma li-abīhi illā ʿan mawʿidatin waʿadahā iyyāhu falammā tabayyana lahu annahu ʿaduwwun lillahi tabarra-a min'hu inna ib'rāhīma la-awwāhun ḥalīmun*
- 9:115: *wamā kāna l-lahu liyuḍilla qawman baʿda idh hadāhum ḥattā yubayyina lahum mā yattaqūna inna l-laha bikulli shayin ʿalīmun*

**Waqf (D-14945):** 9 — ۖ ×1, ۗ ×1, ۚ ×6, ۞ ×1.
- 9:111: ۖ ×1, ۚ ×4, ۞ ×1.
- 9:112: ۗ ×1.
- 9:113: tidak ada.
- 9:114: ۚ ×1.
- 9:115: ۚ ×1.
Total waqf kumulatif = REKONSILIASI KOORDINATOR. Tanpa ۞ = 8; dengan ۞ = 9 (۞ 1 di rentang ini: 9:111).

**Codepoint total rentang ini (D-14946):** syaddah 42, dagger-alif 20, waslah 31, maddah 6, sukun 55, U+06DF 5, fathatan 3, dammatan 4, kasratan 2, U+06E2 2, U+06E5 2, U+06E6 2, U+0621 3, U+0654 1, tatweel 1. **U+06E0 (dagger alif, R-06): 0** — tidak ada lokus U+06E0 di rentang ini (sudah masuk daftar CPS skrip analisis; hitungan 0 terverifikasi, bukan terlewat). U+06ED / U+06E2 / U+06E7 = 0 di Tanzil.
- 9:111: syaddah 9, dagger-alif 6, waslah 13, sukun 24, U+06DF 1, fathatan 2, U+06E6 2, U+0621 1.
- 9:112: syaddah 7, dagger-alif 7, waslah 13, maddah 2, sukun 9, U+0654 1, tatweel 1.
- 9:113: syaddah 5, dagger-alif 2, waslah 2, maddah 2, sukun 11, U+06DF 4, U+06E2 1, U+0621 1.
- 9:114: syaddah 12, dagger-alif 3, waslah 1, maddah 2, sukun 6, dammatan 3, kasratan 1, U+06E5 2.
- 9:115: syaddah 9, dagger-alif 2, waslah 2, sukun 5, fathatan 1, dammatan 1, kasratan 1, U+06E2 1, U+0621 1.
Codepoint baru vs Surah 2: **[] (tidak ada)**. Rincian per kata: lihat `analisis-9-111-115.out` ("codepoint per kata").

### §3.2 Bimas (D-14947)

| Ukuran | Nilai |
|---|---|
| Bimas web-api verses (`/api/verses/9/1`) | 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — IDENTIK dengan rentang lalu |
| Bimas web-api quran (`/api/quran/9/1`) | 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — IDENTIK |
| Bimas attempt/site | 200, 4999 byte, md5 `1caa43f0912bba57f94bc772dec7c13a` — IDENTIK dengan rentang lalu |

**Bimas gagal ke-211**; **lubang 1041 ayat** (REKONSILIASI KOORDINATOR). Terjemahan Kemenag 2019 tetap TIDAK dapat dibaca dari sumber primer; §3.5 memakai R33 (DRAF).

### §3.3 Bayna.co (D-14948)

Bayna.co MATI: 404, 5417 byte, md5 `dcb88c81e7a8a14ef9141e3c1f54e8df` — sama di semua rentang QS 9 (bukti `bayna-9-111-115.html`).

### §3.4 Saheeh International (D-14949)

Mentah 425 / 295 / 194 / 288 / 156 = **1358 kar**; bersih sesudah strip `<sup>` sama **1358 kar**; `<sup>` 0.
- 9:111: "Indeed, Allāh has purchased from the believers their lives and their properties [in exchange] for that they will have Paradise. They fight in the cause of Allāh, so they kill and are killed. [It is] a true promise [binding] upon Him in the Torah and the Gospel and the Qur’ān. And who is truer to his covenant than Allāh? So rejoice in your transaction which you have contracted. And it is that which is the great attainment."
- 9:112: "[Such believers are] the repentant, the worshippers, the praisers [of Allāh], the travelers [for His cause], those who bow and prostrate [in prayer], those who enjoin what is right and forbid what is wrong, and those who observe the limits [set by] Allāh. And give good tidings to the believers."
- 9:113: "It is not for the Prophet and those who have believed to ask forgiveness for the polytheists, even if they were relatives, after it has become clear to them that they are companions of Hellfire."
- 9:114: "And the request of forgiveness of Abraham for his father was only because of a promise he had made to him. But when it became apparent to him [i.e., Abraham] that he [i.e., the father] was an enemy to Allāh, he disassociated himself from him. Indeed was Abraham compassionate and patient."
- 9:115: "And Allāh would not let a people stray after He has guided them until He makes clear to them what they should avoid. Indeed, Allāh is Knowing of all things."

### §3.5 Terjemahan Kemenag 2019 (DRAF — Bimas tidak dapat dibaca) (D-14950–D-14954)

Karena Bimas gagal, teks di bawah ini adalah Quran.com resource 33 (R33) — redaksi ketiga, BUKAN Kemenag 2019 primer. **Status: DRAF** (P1127).

**R33 (tr33):** mentah 430 / 286 / 239 / 319 / 237 = **1511 kar**; bersih sama **1453 kar** (`<sup>` 2) (D-14950).
- 9:111: "Sesungguhnya Allah membeli dari orang-orang mukmin, baik diri maupun harta mereka dengan memberikan surga untuk mereka. Mereka berperang di jalan Allah; sehingga mereka membunuh atau terbunuh, (sebagai) janji yang benar dari Allah di dalam Taurat, Injil dan Alquran. Dan siapakah yang lebih menepati janjinya selain Allah? Maka bergembiralah dengan jual beli yang telah kamu lakukan itu, dan demikian itulah kemenangan yang agung."
- 9:112: "Mereka itu adalah orang-orang yang bertobat, beribadah, memuji (Allah), mengembara (demi ilmu dan agama),<sup foot_note=135331>1</sup> rukuk, sujud, menyuruh berbuat makruf dan mencegah dari yang mungkar dan yang memelihara hukum-hukum Allah. Dan gembirakanlah orang-orang yang beriman."
- 9:113: "Tidak pantas bagi Nabi dan orang-orang yang beriman memohonkan ampunan (kepada Allah) bagi orang-orang musyrik, sekalipun orang-orang itu kaum kerabat-(nya), setelah jelas bagi mereka, bahwa orang-orang musyrik itu penghuni neraka Jahanam."
- 9:114: "Adapun permohonan ampunan Ibrahim (kepada Allah) untuk bapaknya, tidak lain hanyalah karena suatu janji yang telah diikrarkannya kepada bapaknya. Maka ketika jelas bagi Ibrahim bahwa bapaknya adalah musuh Allah, maka Ibrahim berlepas diri darinya. Sungguh, Ibrahim itu seorang yang sangat lembut hatinya lagi penyantun."
- 9:115: "Dan Allah sekali-kali tidak akan menyesatkan suatu kaum, setelah mereka diberi-Nya petunjuk, sehingga dapat dijelaskan kepada mereka apa yang harus mereka jauhi.<sup foot_note=135332>1</sup> Sungguh, Allah Maha Mengetahui segala sesuatu."

**Pra-2019 (AQC id.indonesian):** 438 / 250 / 269 / 340 / 219 = **1516 kar** (D-14951).
- 9:111: "Sesungguhnya Allah telah membeli dari orang-orang mukmin diri dan harta mereka dengan memberikan surga untuk mereka. Mereka berperang pada jalan Allah; lalu mereka membunuh atau terbunuh. (Itu telah menjadi) janji yang benar dari Allah di dalam Taurat, Injil dan Al Quran. Dan siapakah yang lebih menepati janjinya (selain) daripada Allah? Maka bergembiralah dengan jual beli yang telah kamu lakukan itu, dan itulah kemenangan yang besar."
- 9:112: "Mereka itu adalah orang-orang yang bertaubat, yang beribadat, yang memuji, yang melawat, yang ruku', yang sujud, yang menyuruh berbuat ma'ruf dan mencegah berbuat munkar dan yang memelihara hukum-hukum Allah. Dan gembirakanlah orang-orang mukmin itu."
- 9:113: "Tiadalah sepatutnya bagi Nabi dan orang-orang yang beriman memintakan ampun (kepada Allah) bagi orang-orang musyrik, walaupun orang-orang musyrik itu adalah kaum kerabat(nya), sesudah jelas bagi mereka, bahwasanya orang-orang musyrik itu adalah penghuni neraka jahanam."
- 9:114: "Dan permintaan ampun dari Ibrahim (kepada Allah) untuk bapaknya tidak lain hanyalah karena suatu janji yang telah diikrarkannya kepada bapaknya itu. Maka, tatkala jelas bagi Ibrahim bahwa bapaknya itu adalah musuh Allah, maka Ibrahim berlepas diri dari padanya. Sesungguhnya Ibrahim adalah seorang yang sangat lembut hatinya lagi penyantun."
- 9:115: "Dan Allah sekali-kali tidak akan menyesatkan suatu kaum, sesudah Allah memberi petunjuk kepada mereka sehingga dijelaskan-Nya kepada mereka apa yang harus mereka jauhi. Sesungguhnya Allah Maha Mengetahui segala sesuatu."

**Rasio difflib R33-bersih vs pra-2019 (kata, autojunk=False):** 0.8031 / 0.5294 / 0.6769 / 0.7391 / 0.7719 (D-14952). Metode: `difflib.SequenceMatcher(None, r33_bersih.split(), pra.split(), autojunk=False).ratio()` atas kata — CATATAN: dossier QS 8/9 awal memakai rasio karakter; angka di sini adalah rasio kata dan TIDAK dapat dibandingkan langsung dengan rasio karakter dossier 8:1–5.
**Tanda akhir ayat (6 karakter terakhir):** 9:111 `agung.` vs `besar.` / 9:112 `riman.` vs `n itu.` / 9:113 `hanam.` vs `hanam.` / 9:114 `antun.` vs `antun.` / 9:115 `suatu.` vs `suatu.` (D-14953).

Perbedaan pokok R33 vs pra-2019 per ayat:
- 9:111: R33 (tidak ada) vs pra “telah”; R33 “mukmin, baik” vs pra “mukmin”; R33 “maupun” vs pra “dan”; R33 “di” vs pra “pada”; R33 “sehingga” vs pra “lalu”.
- 9:112: R33 “bertobat, beribadah, memuji (Allah), mengembara (demi ilmu dan agama),<sup foot_note=13533…” vs pra “bertaubat, yang beribadat, yang memuji, yang melawat, yang ruku', yang”; R33 (tidak ada) vs pra “yang”; R33 “makruf” vs pra “ma'ruf”; R33 “dari yang mungkar” vs pra “berbuat munkar”; R33 “yang beriman.” vs pra “mukmin itu.”.
- 9:113: R33 “Tidak pantas” vs pra “Tiadalah sepatutnya”; R33 “memohonkan ampunan” vs pra “memintakan ampun”; R33 “sekalipun” vs pra “walaupun”; R33 (tidak ada) vs pra “musyrik”; R33 (tidak ada) vs pra “adalah”.
- 9:114: R33 “Adapun permohonan ampunan” vs pra “Dan permintaan ampun dari”; R33 “bapaknya,” vs pra “bapaknya”; R33 “bapaknya. Maka ketika” vs pra “bapaknya itu. Maka, tatkala”; R33 (tidak ada) vs pra “itu”; R33 “darinya. Sungguh,” vs pra “dari padanya. Sesungguhnya”.
- 9:115: R33 “setelah” vs pra “sesudah Allah memberi petunjuk kepada”; R33 “diberi-Nya petunjuk,” vs pra (tidak ada); R33 “dapat dijelaskan” vs pra “dijelaskan-Nya”; R33 “jauhi.<sup foot_note=135332>1</sup> Sungguh,” vs pra “jauhi. Sesungguhnya”.

### §3.6 QC v4 dan AQC (D-14955–D-14958)

**QC v4 (D-14955):** kata murni COCOK 5/5; strict 2/5; **5/5 sesudah strip tatweel**. Tatweel QC total 9 vs Tanzil 1.
- 9:111: QC tatweel=1 TNZ tatweel=0 strict=False strip-tatweel=True; kata 11 *يُقَـٰتِلُونَ*.
- 9:112: QC tatweel=7 TNZ tatweel=1 strict=False strip-tatweel=True; kata 1 *ٱلتَّـٰٓئِبُونَ*, 2 *ٱلْعَـٰبِدُونَ*, 3 *ٱلْحَـٰمِدُونَ*, 4 *ٱلسَّـٰٓئِحُونَ*, 6 *ٱلسَّـٰجِدُونَ*, 7 *ٱلْـَٔامِرُونَ*, 12 *وَٱلْحَـٰفِظُونَ*.
- 9:113: QC tatweel=1 TNZ tatweel=0 strict=False strip-tatweel=True; kata 19 *أَصْحَـٰبُ*.
- 9:114: QC tatweel=0 TNZ tatweel=0 strict=True strip-tatweel=True.
- 9:115: QC tatweel=0 TNZ tatweel=0 strict=True strip-tatweel=True.

**AQC (D-14956):** U+06ED **3 vs 0**; U+06E2 **3 vs 2**; U+06E6 2 vs 2; tatweel 0 vs 1; U+0621 **4 vs 3**; U+0654 0 vs 1; U+06DF 5 vs 5; **U+06E0 0 vs 0**. Strip-06ED **3/5**; strip-06ED+06E2 **4/5**; +tatweel 5/5; normBOTH 5/5. **Residu pasca-strip: ADA — 9:112: [(7, 'ٱلْءَامِرُونَ', 'ٱلَْٔامِرُونَ')]**.
- 9:111: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=1 06E2=0 0621=1 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=1 tat=0 0654=0 06E6=2).
- 9:112: AQC strip-06ED=False strip-06ED+06E2=False strip-06ED+06E2+tatweel=False normBOTH+strip=True (AQC 06ED=0 06E2=0 0621=1 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=1 0654=1 06E6=0).
- 9:113: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=0 06E2=1 0621=1 tat=0 0654=0 | TNZ 06ED=0 06E2=1 0621=1 tat=0 0654=0 06E6=0).
- 9:114: AQC strip-06ED=False strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=2 06E2=1 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=0 0654=0 06E6=0).
- 9:115: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=0 06E2=1 0621=1 tat=0 0654=0 | TNZ 06ED=0 06E2=1 0621=1 tat=0 0654=0 06E6=0).

**D-5839/D-6039 HIDUP di 4 lokus (D-14957):** normalisasi satu-arah U+0621→U+0654 atas AQC saja akan MERUSAK lokus ini, karena kedua sumber sepakat memakai U+0621: 9:111 kata 26 *biʿahdihi*; 9:112 kata 7 *l-āmirūna*; 9:113 kata 5 *āmanū*; 9:115 kata 18 *ʿalīmun*.
Residu D-5839/D-6039 (AQC U+0621 vs TNZ U+0654, normalisasi per-lokus): 9:112: [(7, 'ٱلْءَامِرُونَ', 'ٱلَْٔامِرُونَ')].

**Batas mushaf (D-14958):** QC + AQC sepakat 5/5 — 9:111: halaman 204, ruku 169, hizb 21, rubʿ 82, juz 11; 9:112: halaman 205, ruku 169, hizb 21, rubʿ 82, juz 11; 9:113: halaman 205, ruku 169, hizb 21, rubʿ 82, juz 11; 9:114: halaman 205, ruku 169, hizb 21, rubʿ 82, juz 11; 9:115: halaman 205, ruku 169, hizb 21, rubʿ 82, juz 11.

## §4 Morfologi (QAC Leeds)

### §4.1 Ringkasan morfologi (D-14959–D-14960)

**113/113 kata dimorfologi; mismatch kata-vs-tokenline []; mismatch fungsi-vs-akar [].**
- 9:111: berkonten 22 (T19 D3), fungsi 15.
- 9:112: berkonten 15 (T14 D1), fungsi 1.
- 9:113: berkonten 12 (T11 D1), fungsi 8.
- 9:114: berkonten 11 (T10 D1), fungsi 11.
- 9:115: berkonten 12 (T10 D2), fungsi 6.
**Total: 72 berkonten (64 T + 8 D) + 41 fungsi = 113.**

**51 akar berbeda; 59 lema; 7 akar berlema ganda:** b-sh-r (bashshara, istabshara), b-y-n (bayyana, tabayyana), b-y-ʿ (bayʿ, bāyaʿa), gh-f-r (istaghfara, istighfār), q-t-l (qatala, qātala), w-ʿ-d (mawʿidah, waʿada, waʿd), ʾ-m-n (muʾmin, āmana).

Kelas berkonten: ADJ 2, N 39, PN 9, T 1, V 21. Kelas fungsi: ACC 5, CONJ 3, P 16, PN 4, PRON 2, REL 4, REM 4, RES 1, SUB 1, T 1.

### §4.2 Akar baru lokus-pertama: 1 (D-14961)

**Akar BARU lokus-pertama: 1 — **ʾ-w-h** (114:21 *la-awwāhun*, lema *awwāh*, kelas N, TERVALIDASI).** (s-y-ḥ 112:4 *l-sāiḥūna* BUKAN baru — lokus pertama 2:1, rentang 1; koreksi koordinator K7.) Verifikasi 3 lapis:
- 0-hit pola eksak `| s-y-ḥ |`, `| ʾ-w-h |` atas berkas .md di hidden_files (string count, bukan regex — bebas jebakan ṣ/ṭ QS 7; KECUALI `dossier-al-taubah-9-*.md` yang ditulis paralel oleh pekerja lain).
- TIDAK ADA di `morph-table-*.json` rentang lain (cek silang atas seluruh JSON morfologi QS 3–8, kunci `akar`; total 857 akar berbeda di sana).
- TIDAK ADA di `morph-rows-3-*.json` (kunci `root`, 465 akar berbeda; juga dicek vs `morph-rows-4..8`, 854 akar — 0 hit).
- **s-y-ḥ**: 9:112:4 *l-sāiḥūna* (lema sāʾiḥ, N, TERVALIDASI) — lokus kedua di QS 9 (lokus pertama 2:1).
- **ʾ-w-h**: 9:114:21 *la-awwāhun* (lema awwāh, N, TERVALIDASI).
- Total akar lab menjadi REKONSILIASI KOORDINATOR (total akhir QS 9: 890 — lihat rekonsiliasi-qs9.md §1; koreksi K7: +1 lokus-pertama di rentang ini, bukan +2).

### §4.3 Lokus DRAF (D-14962)

**Lokus DRAF: 8.**
- 111:2 *l-laha* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 111:14 *l-lahi* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 111:28 *l-lahi* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 112:14 *l-lahi* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 113:11 *ulī* (ʾ-w-l, N, lema ūlū) — DRAF.
- 114:16 *lillahi* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 115:3 *l-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 115:15 *l-laha* (ʾ-l-h, PN, lema Allāh) — DRAF.
64 lokus berkonten lainnya TERVALIDASI.

### §4.4 Saksi ẓarf (D-14963)

**Saksi ẓarf BARU: 1 — saksi 502 (115:6 *baʿda*).** DIPUTUSKAN pengguna 2026-12-08 (R-QS9-02(2)): *baʿda* T DITERIMA sebagai saksi mengikuti preseden R-QS7-12 (saksi 210).
**Saksi 502:** 115:6 *baʿda* = T (lema *baʿd*, akar b-ʿ-d TERVALIDASI) — saksi mengikuti preseden R-QS7-12 (*baʿda* T 6:68:19 = saksi 210). DIPUTUSKAN pengguna 2026-12-08 (R-QS9-02(2)); klaim lama 'BUKAN saksi (D-7525)' untuk lokus ini dicabut.
Saksi 502 terpakai; 503–504 tidak terpakai; bebas berikutnya 505.

### §4.5 Lema tanpa preseden di tabel morfologi QS 3–4 (D-14964)

**24 lema tanpa preseden di tabel morfologi QS 3–4:** ab, awfā, awwāh, bayʿ, bāyaʿa, ish'tarā, istabshara, istighfār, jaḥīm, mawʿidah, munkar, mushrik, nāhin, qurʾān, rākiʿ, sāʾiḥ, tabarraʾa, tāʾib, āmir, ʿahd, ʿābid, ḥadd, ḥāfiẓ, ḥāmid.
Sudah ada di QS 5–8 (1): awfā. **Benar-benar baru vs QS 3–8 (15):** awwāh, bayʿ, bāyaʿa, ish'tarā, istabshara, istighfār, mawʿidah, nāhin, sāʾiḥ, tabarraʾa, tāʾib, āmir, ʿābid, ḥadd, ḥāmid.

### §4.6 Keputusan kelas (D-14965)

- 111:1 *inna* — ACC; 111:2 *l-laha* Allāh PN; 111:3 *ish'tarā* ish'tarā V; 111:4 *mina* — P; 111:5 *l-mu'minīna* muʾmin N; 111:6 *anfusahum* nafs N; 111:7 *wa-amwālahum* māl N; 111:8 *bi-anna* — P; 111:9 *lahumu* — P; 111:10 *l-janata* jannah PN; 111:11 *yuqātilūna* qātala V; 111:12 *fī* — P; 111:13 *sabīli* sabīl N; 111:14 *l-lahi* Allāh PN; 111:15 *fayaqtulūna* qatala V; 111:16 *wayuq'talūna* qatala V; 111:17 *waʿdan* waʿd N; 111:18 *ʿalayhi* — P; 111:19 *ḥaqqan* ḥaqq N; 111:20 *fī* — P; 111:21 *l-tawrāti* — PN; 111:22 *wal-injīli* — PN; 111:23 *wal-qur'āni* qurʾān PN; 111:24 *waman* — REM; 111:25 *awfā* awfā N; 111:26 *biʿahdihi* ʿahd N; 111:27 *mina* — P; 111:28 *l-lahi* Allāh PN; 111:29 *fa-is'tabshirū* istabshara V; 111:30 *bibayʿikumu* bayʿ N; 111:31 *alladhī* — REL; 111:32 *bāyaʿtum* bāyaʿa V; 111:33 *bihi* — P; 111:34 *wadhālika* — REM; 111:35 *huwa* — PRON; 111:36 *l-fawzu* fawz N; 111:37 *l-ʿaẓīmu* ʿaẓīm ADJ.
- 112:1 *al-tāibūna* tāʾib N; 112:2 *l-ʿābidūna* ʿābid N; 112:3 *l-ḥāmidūna* ḥāmid N; 112:4 *l-sāiḥūna* sāʾiḥ N; 112:5 *l-rākiʿūna* rākiʿ N; 112:6 *l-sājidūna* sājid N; 112:7 *l-āmirūna* āmir N; 112:8 *bil-maʿrūfi* maʿrūf N (N per D-7271 (lab terbelah 3 P / 1 N)); 112:9 *wal-nāhūna* nāhin N; 112:10 *ʿani* — P; 112:11 *l-munkari* munkar N; 112:12 *wal-ḥāfiẓūna* ḥāfiẓ N; 112:13 *liḥudūdi* ḥadd N; 112:14 *l-lahi* Allāh PN; 112:15 *wabashiri* bashshara V; 112:16 *l-mu'minīna* muʾmin N.
- 113:1 *mā* — REL; 113:2 *kāna* kāna V; 113:3 *lilnnabiyyi* nabī N; 113:4 *wa-alladhīna* — CONJ; 113:5 *āmanū* āmana V; 113:6 *an* — SUB; 113:7 *yastaghfirū* istaghfara V; 113:8 *lil'mush'rikīna* mushrik N; 113:9 *walaw* — REM; 113:10 *kānū* kāna V; 113:11 *ulī* ūlū N (lema ūlū N DRAF (per §11 A5)); 113:12 *qur'bā* qurbā N; 113:13 *min* — P; 113:14 *baʿdi* baʿd N; 113:15 *mā* — REL; 113:16 *tabayyana* tabayyana V; 113:17 *lahum* — P; 113:18 *annahum* — ACC; 113:19 *aṣḥābu* ṣāḥib N; 113:20 *l-jaḥīmi* jaḥīm N.
- 114:1 *wamā* — CONJ; 114:2 *kāna* kāna V; 114:3 *is'tigh'fāru* istighfār N; 114:4 *ib'rāhīma* — PN; 114:5 *li-abīhi* ab N; 114:6 *illā* — RES; 114:7 *ʿan* — P; 114:8 *mawʿidatin* mawʿidah N; 114:9 *waʿadahā* waʿada V; 114:10 *iyyāhu* — PRON; 114:11 *falammā* — REM; 114:12 *tabayyana* tabayyana V; 114:13 *lahu* — P; 114:14 *annahu* — ACC; 114:15 *ʿaduwwun* ʿaduww N; 114:16 *lillahi* Allāh PN; 114:17 *tabarra-a* tabarraʾa V; 114:18 *min'hu* — P; 114:19 *inna* — ACC; 114:20 *ib'rāhīma* — PN; 114:21 *la-awwāhun* awwāh N; 114:22 *ḥalīmun* ḥalīm ADJ.
- 115:1 *wamā* — CONJ; 115:2 *kāna* kāna V; 115:3 *l-lahu* Allāh PN; 115:4 *liyuḍilla* aḍalla V; 115:5 *qawman* qawm N; 115:6 *baʿda* baʿd T (SAKSI 502 — DIPUTUSKAN pengguna 2026-12-08, R-QS9-02(2)); 115:7 *idh* — T; 115:8 *hadāhum* hadā V; 115:9 *ḥattā* — P; 115:10 *yubayyina* bayyana V; 115:11 *lahum* — P; 115:12 *mā* — REL; 115:13 *yattaqūna* ittaqā V; 115:14 *inna* — ACC; 115:15 *l-laha* Allāh PN; 115:16 *bikulli* kull N; 115:17 *shayin* shayʾ N; 115:18 *ʿalīmun* ʿalīm N.

### §4.7 Tabel morfologi per lokus (kata | lema | kelas | status) (D-14966)

**9:111:** 1 inna | — | ACC | F; 2 l-laha | Allāh | PN | D; 3 ish'tarā | ish'tarā | V | T; 4 mina | — | P | F; 5 l-mu'minīna | muʾmin | N | T; 6 anfusahum | nafs | N | T; 7 wa-amwālahum | māl | N | T; 8 bi-anna | — | P | F; 9 lahumu | — | P | F; 10 l-janata | jannah | PN | T; 11 yuqātilūna | qātala | V | T; 12 fī | — | P | F; 13 sabīli | sabīl | N | T; 14 l-lahi | Allāh | PN | D; 15 fayaqtulūna | qatala | V | T; 16 wayuq'talūna | qatala | V | T; 17 waʿdan | waʿd | N | T; 18 ʿalayhi | — | P | F; 19 ḥaqqan | ḥaqq | N | T; 20 fī | — | P | F; 21 l-tawrāti | — | PN | F; 22 wal-injīli | — | PN | F; 23 wal-qur'āni | qurʾān | PN | T; 24 waman | — | REM | F; 25 awfā | awfā | N | T; 26 biʿahdihi | ʿahd | N | T; 27 mina | — | P | F; 28 l-lahi | Allāh | PN | D; 29 fa-is'tabshirū | istabshara | V | T; 30 bibayʿikumu | bayʿ | N | T; 31 alladhī | — | REL | F; 32 bāyaʿtum | bāyaʿa | V | T; 33 bihi | — | P | F; 34 wadhālika | — | REM | F; 35 huwa | — | PRON | F; 36 l-fawzu | fawz | N | T; 37 l-ʿaẓīmu | ʿaẓīm | ADJ | T
**9:112:** 1 al-tāibūna | tāʾib | N | T; 2 l-ʿābidūna | ʿābid | N | T; 3 l-ḥāmidūna | ḥāmid | N | T; 4 l-sāiḥūna | sāʾiḥ | N | T; 5 l-rākiʿūna | rākiʿ | N | T; 6 l-sājidūna | sājid | N | T; 7 l-āmirūna | āmir | N | T; 8 bil-maʿrūfi | maʿrūf | N | T; 9 wal-nāhūna | nāhin | N | T; 10 ʿani | — | P | F; 11 l-munkari | munkar | N | T; 12 wal-ḥāfiẓūna | ḥāfiẓ | N | T; 13 liḥudūdi | ḥadd | N | T; 14 l-lahi | Allāh | PN | D; 15 wabashiri | bashshara | V | T; 16 l-mu'minīna | muʾmin | N | T
**9:113:** 1 mā | — | REL | F; 2 kāna | kāna | V | T; 3 lilnnabiyyi | nabī | N | T; 4 wa-alladhīna | — | CONJ | F; 5 āmanū | āmana | V | T; 6 an | — | SUB | F; 7 yastaghfirū | istaghfara | V | T; 8 lil'mush'rikīna | mushrik | N | T; 9 walaw | — | REM | F; 10 kānū | kāna | V | T; 11 ulī | ūlū | N | D; 12 qur'bā | qurbā | N | T; 13 min | — | P | F; 14 baʿdi | baʿd | N | T; 15 mā | — | REL | F; 16 tabayyana | tabayyana | V | T; 17 lahum | — | P | F; 18 annahum | — | ACC | F; 19 aṣḥābu | ṣāḥib | N | T; 20 l-jaḥīmi | jaḥīm | N | T
**9:114:** 1 wamā | — | CONJ | F; 2 kāna | kāna | V | T; 3 is'tigh'fāru | istighfār | N | T; 4 ib'rāhīma | — | PN | F; 5 li-abīhi | ab | N | T; 6 illā | — | RES | F; 7 ʿan | — | P | F; 8 mawʿidatin | mawʿidah | N | T; 9 waʿadahā | waʿada | V | T; 10 iyyāhu | — | PRON | F; 11 falammā | — | REM | F; 12 tabayyana | tabayyana | V | T; 13 lahu | — | P | F; 14 annahu | — | ACC | F; 15 ʿaduwwun | ʿaduww | N | T; 16 lillahi | Allāh | PN | D; 17 tabarra-a | tabarraʾa | V | T; 18 min'hu | — | P | F; 19 inna | — | ACC | F; 20 ib'rāhīma | — | PN | F; 21 la-awwāhun | awwāh | N | T; 22 ḥalīmun | ḥalīm | ADJ | T
**9:115:** 1 wamā | — | CONJ | F; 2 kāna | kāna | V | T; 3 l-lahu | Allāh | PN | D; 4 liyuḍilla | aḍalla | V | T; 5 qawman | qawm | N | T; 6 baʿda | baʿd | T | T; 7 idh | — | T | F; 8 hadāhum | hadā | V | T; 9 ḥattā | — | P | F; 10 yubayyina | bayyana | V | T; 11 lahum | — | P | F; 12 mā | — | REL | F; 13 yattaqūna | ittaqā | V | T; 14 inna | — | ACC | F; 15 l-laha | Allāh | PN | D; 16 bikulli | kull | N | T; 17 shayin | shayʾ | N | T; 18 ʿalīmun | ʿalīm | N | T

Kelas per ayat: 9:111 berkonten ADJ 1, N 10, PN 5, V 6; fungsi ACC 1, P 8, PN 2, PRON 1, REL 1, REM 2 — 9:112 berkonten N 13, PN 1, V 1; fungsi P 1 — 9:113 berkonten N 7, V 5; fungsi ACC 1, CONJ 1, P 2, REL 2, REM 1, SUB 1 — 9:114 berkonten ADJ 1, N 5, PN 1, V 4; fungsi ACC 2, CONJ 1, P 3, PN 2, PRON 1, REM 1, RES 1 — 9:115 berkonten N 4, PN 2, T 1, V 5; fungsi ACC 1, CONJ 1, P 2, REL 1, T 1. (D-14966)

Sumber: `morph-table-9-111-115.json` (113 baris; berasal dari `morph-rows-9-111-115.json` tanpa tambalan). Kelas mengikuti mayoritas preseden per kata (bukan tag pertama QAC semata — lihat §4.6); lema mengikuti lema QAC dengan keputusan §4.6. (D = DRAF, T = TERVALIDASI, F = fungsi.)

## §5 Perbandingan tafsir (Hamka / Quraish Shihab / Kemenag)

### §5.1 Hamka: TIDAK ADA (D-14967)

- hamka02 len raw=2399280 len norm=2341705
- Hamka 'Taubah' sesudah RAW 2398060 (akhir QS 4): 0 | 'Tawbah': 0 | 'At-Taubah': 0
- Hamka '(pangkal ayat 1)' seluruh berkas: 1 | posisi: [949933]
- Hamka '(pangkal ayat 111)' seluruh berkas: 2 | '(ujung ayat 111)' : 1 | '(ayat 111).' : 0
-    posisi '(pangkal ayat 111)': [528974, 1949124] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 112)' seluruh berkas: 0 | '(ujung ayat 112)' : 1 | '(ayat 112).' : 1
-    posisi '(pangkal ayat 112)': [] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 113)' seluruh berkas: 1 | '(ujung ayat 113)' : 0 | '(ayat 113).' : 0
-    posisi '(pangkal ayat 113)': [539565] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 114)' seluruh berkas: 1 | '(ujung ayat 114)' : 1 | '(ayat 114).' : 0
-    posisi '(pangkal ayat 114)': [1954686] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 115)' seluruh berkas: 2 | '(ujung ayat 115)' : 2 | '(ayat 115).' : 0
-    posisi '(pangkal ayat 115)': [546372, 1961612] (semua harus < 2398060 = akhir QS 4)
- Hamka 'Surat At-Taubah (Ayat' seluruh berkas: 0 | 'Surat at-Taubah': 2
- Hamka 'Taubah' seluruh berkas: 6 | posisi: [75436, 372600, 722296, 722656, 723688, 1613050]
- mishbah2.txt len=1385717 (berakhir di tengah AYAT 153 QS 4; Mishbah QS 9 TIDAK ADA di sumber lokal)
- Mishbah 'AYAT 111' (batas kata) di seluruh berkas: 0 | posisi: []
- Mishbah 'AYAT 112' (batas kata) di seluruh berkas: 1 | posisi: [1257896]
- Mishbah 'AYAT 113' (batas kata) di seluruh berkas: 1 | posisi: [1259917]
- Mishbah 'AYAT 114' (batas kata) di seluruh berkas: 2 | posisi: [1265577, 1265599]
- Mishbah 'AYAT 115' (batas kata) di seluruh berkas: 2 | posisi: [429302, 1270004]
- F-334: TIDAK TERUKUR untuk rentang 9:111-115 (tidak ada blok Mishbah; D-5330) — TETAP 95, BUKAN +0

§5.1 KOSONG — jangan diisi dari tafsir lain (P1128).

### §5.2 Quraish Shihab (Mishbah): TIDAK ADA (D-14968)

- mishbah2.txt len=1385717 (berakhir di tengah AYAT 153 QS 4; Mishbah QS 9 TIDAK ADA di sumber lokal)
- Mishbah 'AYAT 111' (batas kata) di seluruh berkas: 0 | posisi: []
- Mishbah 'AYAT 112' (batas kata) di seluruh berkas: 1 | posisi: [1257896]
- Mishbah 'AYAT 113' (batas kata) di seluruh berkas: 1 | posisi: [1259917]
- Mishbah 'AYAT 114' (batas kata) di seluruh berkas: 2 | posisi: [1265577, 1265599]
- Mishbah 'AYAT 115' (batas kata) di seluruh berkas: 2 | posisi: [429302, 1270004]

§5.2 KOSONG — jangan diisi dari tafsir lain (P1129). **F-334 tetap 95, TIDAK TERUKUR** untuk rentang ini.

### §5.3 Tafsir Kemenag — Tahlili (D-14969)

Total **18614 kar / 2562 kata** (3472 / 5976 / 3247 / 4182 / 1737 kar; 481 / 825 / 450 / 565 / 241 kata); kar Arab 814.

- **9:111 (3472 kar; Arab 0):** Allah membeli jiwa raga dan harta kaum mukmin, dibayar dengan surga — balasan yang jauh lebih tinggi nilainya daripada pengorbanan, yang tidak pernah dilihat mata dan tidak pernah didengar telinga; jual-beli dengan Allah tidak pernah dibatalkan, tidak seperti jual-beli antarmanusia yang kadang dibatalkan dan hanya pertukaran barang-uang yang sama nilainya. Balasan berlipat itu semata karena kasih sayang dan kehormatan-Nya, padahal diri dan harta manusia pada hakikatnya milik-Nya. Cara menyerahkannya: berperang di jalan Allah membela kebenaran dan keadilan — adakalanya menumpas musuh, adakalanya gugur sebagai syuhada — keduanya sama dalam menerima pahala. Janji itu telah ditetapkan dalam Taurat, Injil, dan Al-Qur'an; Al-Qur'an tidak dapat dihapus siapa pun karena Allah menjamin keselamatannya; tidak ada yang melebihi Allah dalam menepati janji. Kemenangan dan kekuasaan yang mereka peroleh sebelumnya hanyalah jalan untuk menegakkan keadilan dan kebenaran.
- **9:112 (5976 kar; Arab 392):** Disebut sifat-sifat mukmin yang mencapai puncak kesempurnaan iman, yang mengorbankan harta dan jiwa dalam jihad: (1) bertobat — kembali kepada Allah meninggalkan segala yang menjauhkan dari rida-Nya; tobat kafir adalah kembali ke jalan Allah dan melaksanakan syariat — dikutip 9:11; tobat munafik adalah meninggalkan kemunafikannya; tobat pendurhaka adalah meninggalkan kedurhakaannya dengan penyesalan dan tekad tidak mengulangi, seperti tobat Abu Lubabah dan kawan-kawannya yang mangkir dari Tabuk; tobat yang lalai berbuat kebajikan adalah berbuat kebajikan lebih banyak; tobat yang lalai mengingat Allah adalah berzikir dan bersyukur lebih banyak; (2) beribadah kepada Allah semata dengan ikhlas, tanpa riyaʾ maupun syirik; (3) senantiasa memuji Allah dalam suka maupun duka — dikutip hadis ʿAisyah: Nabi mengucapkan “al-ḥamdu lillāhi l-ladhī biniʿmatihi tatimmu l-ṣāliḥāt” (Ibnu Majah dan al-Ḥākim) bila gembira, dan “al-ḥamdu lillāhi ʿalā kulli ḥāl” (Abu Dawud, at-Tirmiżī, dan lain-lain) bila menghadapi yang tidak diinginkan; (4) suka mengembara untuk tujuan baik — menuntut ilmu agama maupun duniawi, atau melihat keadaan bangsa-bangsa lain untuk mengambil pelajaran — dikutip 6:11 dan 6:6; (5) rukuʿ dan sujud, yakni mendirikan salat — disebut keduanya karena menunjukkan tunduk, tawaduʿ, dan penghambaan; (6) menyuruh berbuat makruf dan mencegah mungkar; (7) menjaga batas-batas dan ketentuan Allah.
- **9:113 (3247 kar; Arab 51):** Tidak sepatutnya Nabi dan mukmin memohonkan ampunan bagi musyrik, walau kerabat, apalagi sesudah jelas mereka calon penghuni neraka karena mati dalam kekafiran. Disebut 9:80 — Allah tidak akan mengampuni munafik, sama saja apakah Rasul memintakan ampun atau tidak — dan 4:48/4:116 — Allah tidak mengampuni syirik; musyrik, walau mengaku beriman dan menyembah Allah, juga menyembah selain-Nya, menunjukkan tidak beriman pada kesempurnaan dan kekuasaan Allah. Dikutip nasihat Luqman kepada putranya, 31:13 — syirik adalah kezaliman yang besar. Ada isyarat bahwa mendoakan orang yang mati dalam kekafiran agar memperoleh ampunan dan rahmat adalah terlarang, mencakup segala macam dan cara berdoa, baik sesudah salat maupun dalam upacara tertentu. Diriwayatkan Ahmad, Muslim, dan Abu Dāud dari Abu Hurairah: Rasul mengunjungi makam ibundanya, menangis, lalu bersabda beliau meminta izin memohonkan ampun untuk ibunya tetapi Allah tidak mengizinkan, dan meminta izin menziarahi kuburnya maka Allah mengizinkan — karena itu ziarah kubur dibolehkan karena mengingatkan kematian. Kenabian dan keimanan sejati tidak membolehkan doa ampunan bagi musyrik dalam keadaan bagaimana pun, walau kerabat yang dicintai.
- **9:114 (4182 kar; Arab 371):** Mungkin terlintas pertanyaan: mengapa Allah melarang Nabi dan Muslimin memohon ampun bagi yang mati dalam kemusyrikan, padahal Ibrahim pernah memohonkan ampun bagi ayahnya, Azar, yang musyrik? Jawabannya: Ibrahim berbuat demikian karena pernah berjanji kepada ayahnya untuk mendoakannya — dikutip 26:86 — dengan harapan Allah memberi taufik beriman; janji itu menunjukkan Ibrahim hanya meyakini tugasnya sekadar mendoakan, bukan memberi petunjuk atau keselamatan — disebut pula 53:37 tentang Ibrahim yang selalu menyempurnakan janji. Setelah nyata ayahnya benar-benar memusuhi Allah dalam kemusyrikan, Ibrahim tidak lagi mendoakannya sesudah matinya; doa itu hanya ketika ayahnya masih hidup, dengan harapan mendapat hidayah — doa semacam itu tidak terlarang. Keimanan tidak membiarkan seseorang mengasihi yang memusuhi Allah dan Rasul-Nya — dikutip 58:22. Ayahnya sendiri pernah mengancamnya dengan kata-kata kasar — dikutip 19:46 — namun Ibrahim tetap berjanji mendoakannya; setelah ayahnya meninggal, nyatalah ia benar-benar musuh Allah, maka Ibrahim berhenti. Sebabnya: Ibrahim amat takut kepada Allah, taat dan patuh, penyantun, kokoh pendirian, dan berhati lembut — ia sangat menyesalkan sikap musyrik kaumnya termasuk ayahnya.
- **9:115 (1737 kar; Arab 0):** Allah menegaskan: apabila suatu kaum benar-benar telah diberi petunjuk dan dilapangkan dadanya menerima Islam, Dia sekali-kali tidak akan menganggap mereka sesat lalu memperlakukan mereka sama dengan orang-orang yang benar-benar sesat, hanya karena satu kesalahan ucapan atau perbuatan yang disebabkan kesalahan ijtihad — Allah tidak akan mencela dan menyiksa mereka karena kesalahan semacam itu sampai mereka benar-benar paham ajaran agama, larangan yang harus dihindari dan perintah yang harus dikerjakan. Allah amat mengetahui segala sesuatu, termasuk kebutuhan manusia terhadap keterangan dan penjelasan; Dia telah menjelaskan masalah-masalah penting agama dengan penjelasan pasti, sehingga kaum Muslimin dapat mencapai kebenaran dalam ijtihad dan tidak tergoda hawa nafsu. Itulah sebabnya Allah tidak menyalahkan Ibrahim ketika memohon ampun untuk ayahnya — dilakukan sebelum mendapat bukti dan keterangan jelas; sesudah mendapat keterangan, ia segera menghentikan doanya. Demikian pula Allah tidak akan menghukum Nabi dan mukmin yang memohonkan ampun untuk ibu bapak dan kerabat yang mati dalam kekafiran, apabila dilakukan sebelum memperoleh keterangan jelas tentang ketentuan Allah dalam masalah itu.

**Rujukan Tahlili BENAR (D-14976):** 9:11 (dalam Tahlili 9:112) — terverifikasi kata-per-kata modulo rasm imlaʾi: 7/9 kata identik; 2 kata (ṣalāh, zakāh) berbeda hanya posisi dagger-alif (imlaʾi الصَّلٰوةَ/الزَّكٰوةَ vs Uthmani الصَّلَوٰةَ/الزَّكَوٰةَ; وَاٰتَوُا vs وَءَاتَوُا).

**Pemeriksaan geser blok Tahlili (D-14978): TIDAK ADA geser terdeteksi di rentang ini** — kelima blok Tahlili sesuai dengan ayatnya masing-masing menurut isi (diperiksa head/tail semua ayat).

### §5.4 Tafsir Kemenag — Wajiz

Total **2948 kar / 409 kata** (985 / 480 / 460 / 603 / 420 kar; 138 / 63 / 61 / 88 / 59 kata).

- **9:111 (985 kar):** Sesudah dijelaskan orang yang mendirikan bangunan atas landasan kedurhakaan kepada Allah, lalu pembangunnya akan hancur bersama bangunannya, Allah memberi perumpamaan jual-beli antara Allah dengan pejuang di jalan-Nya: sesungguhnya Allah membeli dari orang-orang mukmin — yakni menjanjikan secara pasti kepada mereka yang secara tulus berjuang di jalan Allah — baik berupa diri, yakni jiwa, maupun harta mereka; maka dengan pasti Allah akan memberikan balasan surga untuk mereka. Mereka berperang di jalan Allah dengan harta bahkan jiwa, sehingga mereka membunuh atau terbunuh. Masuknya mereka ke dalam surga adalah janji yang benar dari Allah sebagaimana tertulis dalam Taurat, Injil, dan Al-Qur'an. Siapakah yang lebih menepati janjinya selain Allah? Pasti tidak ada. Maka bergembiralah dengan jual-beli yang telah kamu lakukan itu sehingga kamu mendapatkan surga, dan demikian itulah kemenangan yang agung.
- **9:112 (480 kar):** Mereka itu orang-orang yang bertobat — baik karena melakukan dosa maupun tidak melakukan dosa — beribadah secara berkesinambungan, memuji Allah sebagai rasa syukur, mengembara untuk tujuan kebaikan, rukuk, sujud — yakni salat sebagai wujud tunduk dan patuh kepada Allah — menyuruh berbuat makruf dan mencegah dari yang mungkar, dan memelihara — yakni melaksanakan — hukum-hukum Allah. Dan gembirakanlah orang-orang beriman yang mempunyai sifat-sifat yang sudah disebutkan.
- **9:113 (460 kar):** Usai menjelaskan sifat-sifat orang yang bertobat, Allah lalu menjelaskan manusia yang tidak layak dimohonkan ampunan Allah: tidak pantas — yakni tidak pernah dan tidak mungkin terjadi — bagi nabi dan orang-orang beriman untuk memohonkan ampunan kepada Allah bagi orang-orang musyrik, sekalipun orang-orang musyrik itu kaum kerabatnya, setelah jelas bagi mereka — dengan kematian mereka dalam kemusyrikan — bahwa orang-orang musyrik itu penghuni neraka Jahanam.
- **9:114 (603 kar):** Adapun permohonan ampunan Ibrahim kepada Allah untuk bapaknya yang berbeda agama dengannya, tidak lain hanyalah karena suatu janji yang telah diikrarkannya kepada bapaknya bahwa Ibrahim akan memintakan ampunan untuk bapaknya (lihat Surah Maryam/19:47). Maka ketika jelas bagi Ibrahim bahwa bapaknya adalah musuh Allah karena tetap dalam kemusyrikan dan kesesatan, Ibrahim berlepas diri darinya walau dengan berat hati. Sungguh, Ibrahim itu seorang yang sangat lembut hatinya, sangat takut kepada Allah lagi penyantun — yakni penyabar, mampu meredam kemarahan dan sikap buruk kepada orang lain.
- **9:115 (420 kar):** Allah Yang Mahaadil, Mahabijaksana sekali-kali tidak akan menyesatkan suatu kaum, setelah mereka diberi-Nya petunjuk dengan memeluk Islam, sehingga dapat dijelaskan kepada mereka apa yang harus mereka jauhi. Apabila sudah dijelaskan apa yang harus dijauhi lalu mereka melanggar, Allah akan memberi hukuman akibat kedurhakaan itu. Sungguh, Allah Maha Mengetahui segala sesuatu yang terjadi di langit dan di bumi.

**Rujukan Wajiz:** tidak ada rujukan bernomor di rentang ini.

### §5.5 Tafsir Jalalayn

Total **3734 kar / 545 kata** (1108 / 726 / 590 / 793 / 517 kar; 163 / 104 / 81 / 122 / 75 kata).

- **9:111 (1108 kar):** Sesungguhnya Allah telah membeli dari orang-orang mukmin diri dan harta mereka — lantaran mereka menginfakkannya di jalan ketaatan kepada-Nya, seperti untuk berjuang di jalan-Nya — dengan memberikan surga untuk mereka. Mereka berperang pada jalan Allah lalu mereka membunuh atau dibunuh — ayat ini merupakan kalimat baru yang menjadi penafsir bagi makna yang terkandung di dalam lafal *fa yuqtaluuna wa yaqtuluuna*, artinya sebagian dari mereka ada yang gugur dan sebagian yang lain meneruskan pertempurannya — sebagai janji yang benar — lafal *waʿdan* dan *ḥaqqan* keduanya berbentuk mashdar yang dinashabkan fiʿilnya masing-masing yang tidak disebutkan — di dalam Taurat, Injil, dan Al-Qur'an; artinya tiada seorang pun yang lebih menepati janjinya selain dari Allah. Maka bergembiralah — dalam ayat ini terkandung pengertian iltifāt/perpindahan pembicaraan dari gaib kepada mukhathab, dari orang ketiga kepada orang kedua — dengan jual-beli yang telah kalian lakukan itu, dan yang demikian itu — yaitu jual-beli itu — adalah kemenangan yang besar, yang dapat mengantarkan kepada tujuan yang paling didambakan.
- **9:112 (726 kar):** Mereka itu adalah orang-orang yang bertobat — lafal *at-tāʾibūna* dirafaʿkan untuk tujuan memuji, yaitu dengan memperkirakan adanya mubtada sebelumnya; artinya mereka itu adalah orang-orang yang bertobat dari kemusyrikan dan kemunafikan — yang beribadah — orang-orang yang ikhlas karena Allah dalam beribadah — yang memuji — kepada Allah dalam semua kondisi — yang melawat — makna yang dimaksud adalah mereka selalu mengerjakan shaum/puasa — yang rukuk, yang sujud — artinya mereka adalah orang-orang yang salat — yang menyuruh berbuat makruf dan mencegah berbuat mungkar dan yang memelihara batasan-batasan Allah — yakni hukum-hukum-Nya dengan cara mengamalkannya. Dan gembirakanlah orang-orang mukmin itu dengan surga.
- **9:113 (590 kar):** Ayat ini diturunkan berkenaan dengan permohonan ampunan Nabi buat pamannya, yaitu Abu Thalib, dan sekaligus berkenaan pula dengan permohonan ampunan sebagian para sahabat terhadap kedua orang tua mereka masing-masing yang musyrik. Tiadalah sepatutnya bagi Nabi dan orang-orang yang beriman memintakan ampun kepada Allah bagi orang-orang musyrik walaupun orang-orang musyrik itu kaum kerabatnya — yakni familinya sendiri — sesudah jelas bagi mereka bahwasanya orang-orang yang musyrik itu adalah penghuni-penghuni Jahim, yakni neraka, lantaran mereka mati dalam keadaan kafir.
- **9:114 (793 kar):** Dan permintaan ampun dari Ibrahim kepada Allah untuk bapaknya (pamannya) tidak lain hanya karena suatu janji yang telah diikrarkannya kepada bapaknya itu, melalui perkataan Nabi Ibrahim sendiri, seperti apa yang diungkapkan oleh firman-Nya, “Aku akan mintakan ampun bagimu kepada Rabbku” (Q.S. Maryam 47). Nabi Ibrahim menjanjikan demikian dengan harapan semoga bapak (paman)nya itu mau masuk Islam. Maka tatkala jelas bagi Ibrahim bahwa bapaknya/pamannya itu adalah musuh Allah lantaran ia mati dalam keadaan kafir, maka Ibrahim berlepas diri daripadanya; kemudian Nabi Ibrahim berhenti dari memintakan ampunannya. Sesungguhnya Ibrahim adalah seorang yang sangat lembut — banyak merendahkan diri dan berdoa kepada Allah — lagi penyantun — sangat sabar di dalam menahan derita.
- **9:115 (517 kar):** Dan Allah sekali-kali tidak akan menyesatkan suatu kaum, sesudah Allah memberi petunjuk kepada mereka — kepada Islam — hingga dijelaskan-Nya kepada mereka apa yang harus mereka jauhi — yakni amal-amal perbuatan mana saja yang harus mereka jauhi; akan tetapi ternyata mereka tidak menjauhinya, maka mereka layak menjadi orang-orang yang disesatkan. Sesungguhnya Allah Maha Mengetahui segala sesuatu — antara lain ialah mengetahui siapa yang berhak untuk disesatkan dan siapa yang berhak untuk mendapat hidayah-Nya.

**Rujukan Jalalayn:** qiraat (lihat §5.9); tidak ada rujukan ayat bernomor di rentang ini.

### §5.6 Tafsir Mokhtasar

Total **3164 kar / 421 kata** (880 / 762 / 298 / 742 / 482 kar; 118 / 99 / 38 / 102 / 64 kata).

- **9:111 (880 kar):** Sesungguhnya Allah membeli jiwa orang-orang mukmin — padahal sebenarnya mereka adalah milik-Nya, untuk menunjukkan kemurahan-Nya kepada mereka — dengan harga yang sangat mahal, yaitu Surga. Mereka berperang melawan orang-orang kafir supaya kalimat Allah menjadi yang paling tinggi, kemudian mereka membunuh orang-orang kafir dan dibunuh oleh orang-orang kafir. Allah menjanjikan hal itu dengan janji yang benar di dalam Taurat, kitab suci Musa, Injil, kitab suci Isa — ʿAlaihimassalām — dan Al-Qurʾān, kitab suci Muhammad — ṣallallāhu ʿalaihi wa sallam. Tidak ada yang lebih menepati janjinya selain Allah — Subḥānahu. Maka bergembiralah dan bersuka citalah — wahai orang-orang mukmin — dengan akad jual-beli yang kalian lakukan dengan Allah itu, karena kalian benar-benar mendapatkan keuntungan yang sangat besar darinya dan jual-beli itu merupakan keberuntungan yang sangat besar.
- **9:112 (762 kar):** Orang-orang yang mendapatkan balasan tersebut ialah orang-orang yang kembali dari apa yang Allah benci dan murkai, kepada apa yang Allah cintai dan ridai. Yang senantiasa tunduk takut kepada Allah dan merendahkan diri di hadapan-Nya, sehingga bersungguh-sungguh menaati-Nya. Mereka selalu memuji Tuhan-Nya dalam setiap keadaan, berpuasa, menunaikan salat, menyuruh melaksanakan apa yang diperintahkan oleh Allah atau rasul-Nya, melarang apa yang dilarang oleh Allah dan rasul-Nya, menjaga perintah-perintah Allah dengan mengikutinya dan waspada terhadap larangan-larangan-Nya dengan cara menjauhinya. Dan sampaikanlah — wahai Rasul — kepada orang-orang mukmin yang memiliki sifat-sifat seperti itu bahwa Allah akan memudahkan urusan mereka di dunia dan di Akhirat.
- **9:113 (298 kar):** Tidak sepatutnya bagi seorang nabi dan orang-orang mukmin memohonkan ampunan kepada Allah untuk orang-orang musyrik, walaupun mereka adalah kerabat dekatnya, setelah mereka mengetahui dengan jelas bahwa orang-orang musyrik itu adalah penghuni Neraka karena mereka meninggal dunia dalam kemusyrikan.
- **9:114 (742 kar):** Permohonan ampunan yang dilakukan Ibrahim untuk bapaknya tidak lain disebabkan oleh janji Ibrahim kepada bapaknya, bahwa ia benar-benar akan memohonkan ampunan kepada Allah untuk bapaknya agar mau menganut Islam. Kemudian tatkala Ibrahim mengetahui dengan jelas bahwa bapaknya adalah musuh Allah karena ia enggan menerima nasihat yang baik, atau karena ia mengetahui dari wahyu bahwa bapaknya akan mati sebagai orang kafir, maka Ibrahim berlepas diri darinya. Dan permohonan ampunan yang dilakukan oleh Ibrahim itu adalah hasil ijtihadnya sendiri, bukan melawan hukum yang Allah wahyukan kepadanya. Sesungguhnya Ibrahim — ʿAlaihissalām — sosok orang yang rajin berdoa kepada Allah dan suka memaafkan kaumnya yang berbuat semena-mena kepadanya.
- **9:115 (482 kar):** Allah tidak akan menjatuhkan vonis sesat kepada kaum yang telah diberi-Nya petunjuk sebelum Dia menjelaskan kepada mereka larangan-larangan yang harus mereka jauhi. Apabila mereka melanggar larangan-larangan itu setelah mereka mengetahuinya maka Allah akan menjatuhkan vonis sesat kepada mereka. Sesungguhnya Allah Maha Mengetahui segala sesuatu, tidak ada sesuatu pun yang luput dari pengetahuan-Nya, dan Dia telah mengajarkan kepada kalian apa-apa yang dahulu tidak kalian ketahui.

### §5.7 Tafsir Kemenag — Shihab dan Muntakhab (D-1472) (D-14971)

Shihab total **2494 kar / 336 kata** (767 / 608 / 259 / 421 / 439 kar; 111 / 82 / 32 / 58 / 53 kata); Muntakhab total **2499 kar / 336 kata** (768 / 609 / 260 / 422 / 440 kar; 111 / 82 / 32 / 58 / 53 kata). Muntakhab +1 kar/ayat (titik penutup; Shihab tidak menutup kalimatnya sendiri). "( 1)" 0× di rentang ini. Rasio Shihab/R33 (bersih): 1.7837 / 2.3658 / 1.0837 / 1.3197 / 2.1106 — bagian Shihab/Muntakhab QS 9 bernada tafsir/parafrasa, bukan terjemahan kata-per-kata — lihat P1130 (lanjutan P834/P506/P498/P474/P428).

- **9:111 Shihab (767 kar):** Allah menegaskan janji-Nya kepada orang-orang Mukmin yang mengorbankan jiwa dan harta mereka di jalan-Nya, dengan cara menukar jiwa dan harta mereka itu dengan surga sebagai harga dari apa yang mereka korbankan itu. Mereka berjihad di jalan Allah, sehingga dapat membunuh musuh-musuh Allah atau mati syahid di jalan-Nya. Allah telah menegaskan kebenaran janji ini dalam Taurat dan Injil, sebagaimana ditegaskan dalam Al-Qurʾān. Tidak ada seorang pun yang ketulusan dan ketepatan janjinya melebihi Allah. Maka bergembiralah, wahai orang-orang Mukmin yang berjihad, dengan janji ini, karena kalian telah mengorbankan jiwa dan harta kalian yang fana dan menggantinya dengan surga yang kekal untuk itu. Jual-beli seperti ini adalah suatu keuntungan yang besar bagi kalian.
- **9:112 Shihab (608 kar):** Di antara ciri orang-orang yang mengorbankan diri mereka di jalan Allah untuk mendapatkan surga adalah bahwa mereka memperbanyak tobat kepada Allah atas kesalahan-kesalahan mereka, memuji Allah dalam keadaan apa pun, berusaha melakukan kebaikan untuk diri mereka dan orang lain, memelihara salat dan menjalankannya dengan sempurna dan penuh khusuk, menyuruh melakukan segala kebaikan yang sesuai dengan apa yang diperintahkan oleh syariat, mencegah segala keburukan yang tidak diperbolehkan agama, dan teguh menjalankan syariat Islam. Oleh karena itu, Muhammad, berilah kabar gembira kepada orang-orang Mukmin.
- **9:113 Shihab (259 kar):** Nabi dan orang-orang Mukmin tidak boleh memohonkan ampunan bagi orang-orang musyrik — meskipun mereka adalah orang-orang terdekat mereka — saat mereka mengetahui bahwa orang-orang musyrik yang mati dalam kekafiran berhak menjadi penghuni neraka untuk selamanya.
- **9:114 Shihab (421 kar):** Permohonan ampunan yang dilakukan Ibrāhīm untuk ayahnya tidak lain adalah untuk memenuhi janji Ibrāhīm kepadanya untuk beriman. Tetapi setelah ia mengetahui bahwa ayahnya adalah musuh Allah, yang tetap bersikeras mempertahankan kesyirikan sampai mati, maka ia lepas tangan dan tidak memohonkan ampunan lagi. Ibrāhīm adalah orang yang banyak berdoa dan tunduk kepada Allah serta sangat penyabar menghadapi segala keburukan.
- **9:115 Shihab (439 kar):** Bukan merupakan sunatullah dan tanda kasih sayang-Nya kepada hamba-hamba-Nya, untuk menyandangkan sifat sesat kepada suatu kaum dan menimpakan hukuman-Nya atas mereka berupa kehinaan dan malapetaka, sedangkan mereka telah mendapatkan petunjuk untuk memeluk agama Islam, sehingga mereka — melalui wahyu yang diturunkan kepada Rasulullah — dapat mengetahui apa yang seharusnya mereka tinggalkan. Sesungguhnya ilmu Allah meliputi segala sesuatu.

**D-1472 rentang-lokal = 5/5 strong** (baru dan D-7237; terjemahan-saja; teks utuh 5/5 — mentah 5/5). Kumulatif D-1472 = REKONSILIASI KOORDINATOR.

**Pemeriksaan bleed kolom Shihab/Muntakhab (D-14979): TIDAK ADA bleed terdeteksi di rentang ini** — semua kolom sesuai dengan ayatnya masing-masing menurut isi (rasio difflib antar-ayat berdekatan ≤ 0,3).

### §5.8 Asbab nuzul: 2 kandidat TAHAN DRAF (D-14972)

**Kandidat asbab — TAHAN DRAF** (ILL ditunda atas keputusan pengguna 2026-12-08; belum terverifikasi dari sumber primer):
- **9:113:** Istigfar Nabi untuk Abu Thalib (Jalalayn).
- **9:114:** Janji Ibrahim kepada ayahnya (Tahlili + Jalalayn).

### §5.9 Qiraat dan E8 (D-14973–D-14974)

**Qiraat: tidak ada lokus di rentang ini** (D-14973).
'qiraat' 0×, 'kiraah' 0×, 'dibaca' 1×, 'bacaan' 0×, 'membaca' 0×, 'nasakh' 0×, 'menasakh' 0× di seluruh surahquran rentang ini.

**E8 tetap TERBUKA** (D-14974): 'malaikat' 0× dan 'Jibril' 0× di seluruh surahquran rentang ini.

## §6 Temuan (T1–T7)

- **T1 — Jual-beli dengan Allah (111): jiwa dan harta ditukar surga; janji dalam Taurat, Injil, Al-Qurʾan.** (D-14949)
- **T2 — Sifat-sifat mukmin sempurna (112): tāʾib, ʿābid, ḥāmid, sāʾiḥ, rākiʿ, sājid, āmir, nāhin, ḥāfiẓ ḥudūd Allāh.** (D-14969)
- **T3 — Akar baru lokus-pertama: 1: ʾ-w-h (114:21 awwāh).** s-y-ḥ (112:4) BUKAN baru — lokus pertama 2:1 (rentang 1; K7). (D-14961)
- **T4 — ulī (113:11) lema ūlū N DRAF (ʾ-w-l, per §11 A5).** (D-14962)
- **T5 — Asbab DRAF: istigfar untuk Abu Thalib (113); janji Ibrahim kepada ayahnya (114).** (D-14972)
- **T6 — Kutipan Tahlili 9:112 atas 9:11 cocok modulo rasm imlaʾi (posisi dagger-alif ṣalāh/zakāh; 7/9 kata identik).** (D-14976)
- **T7 — ۞ pertama QS 9 di 9:111; Bimas gagal ke-211; Bayna 404.** (D-14945)

## §7 Qurano (D-14970)

Qurano (slug QS 9 `9-at-taubah`, terverifikasi dari isi halaman — memuat `at-taubah/ayat-{v}/`) **TERUKUR** — 200 untuk semua ayat. Ringkas Kemenag = Wajiz, hanya selisih tanda baca/spasi dan apostrof/kutip. Rasio difflib kata: **0.95 / 0.9302 / 0.9516 / 0.9257 / 0.9748**; qurano 989 / 483 / 462 / 602 / 421 kar vs Wajiz 985 / 480 / 460 / 603 / 420 kar. Selisih:
- 9:111 (0.95): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:112 (0.9302): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:113 (0.9516): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:114 (0.9257): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:115 (0.9748): spasi sebelum koma/titik + apostrof lurus vs kurva.

## §8 Paralelisme (D-1503) (D-14975)

D-1503 **tidak berubah**: strip-rub 98 grup / 773 pasangan; keep-rub 97 / 772. Semua ayat ukuran grup 1.
Frasa unik: 2-kata 20+12+9+12+9 = **62**; 3-kata 29+14+15+19+12 = **89**; total **151**. Frasa unik maksimal 4+ kata = masing-masing ayat itu sendiri. **Paralel ayat-utuh baru: TIDAK ADA di rentang ini.**

**Paralel bermakna:**
- **9:111 ↔ 4:76 / 61:4 / 73:20** — *yuqātilūna fī* (4 ayat).
- **9:111 ↔ 4:138 / 33:47** — *bi-anna lahumu* (3 ayat).
- **9:111 ↔ 7:157 / 48:29** — *fī l-tawrāti* (3 ayat).
- **9:112 ↔ 9:3** — *l-lahi wabashiri* (2 ayat).
- **9:113 ↔ 2:109 / 47:25 / 47:32** — *tabayyana lahum* (4 ayat).
- **9:113 ↔ 2:109 / 47:25 / 47:32** — *mā tabayyana lahum* (4 ayat).
- **9:114 ↔ 6:74 / 43:26 / 60:4** — *ib'rāhīma li-abīhi* (4 ayat).
- **9:114 ↔ 2:259 / 4:115** — *tabayyana lahu* (3 ayat).
- **9:114 ↔ 11:75 / 16:120** — *inna ib'rāhīma* (3 ayat).

Detail lengkap di `paralel-9-111-115.out`.

## §9 Penutup

### §9.1 Rekap verifikasi (D-14942–D-14980)

| D | Butir | Hasil |
|---|---|---|
| D-14942 | Teks Arab (SHA per ayat; berkas COCOK) | ✓ |
| D-14943 | NTOK | 37 / 16 / 20 / 22 / 18 = 113 |
| D-14944 | Transliterasi (bentuk QAC dipakai) | ✓ (bentuk QAC dipakai) |
| D-14945 | Waqf | 9 |
| D-14946 | Codepoint (U+06E0 ×0, R-06) | U+06E0 ×0, R-06; Tanzil tatweel ×1 |
| D-14947 | Bimas (gagal) | gagal ke-211 |
| D-14948 | Bayna (404) | 404 |
| D-14949 | Saheeh | 1358 kar |
| D-14950 | R33 | 1511 kar |
| D-14951 | Pra-2019 | 1516 kar |
| D-14952 | Rasio difflib (kata) | ✓ (kata) |
| D-14953 | Tanda akhir ayat | ✓ |
| D-14954 | §3.5 DRAF | DRAF |
| D-14955 | QC v4 | kata 5/5; strict 2/5; strip-tatweel 5/5 |
| D-14956 | AQC | strip-06ED 3/5; strip-06ED+06E2 4/5; residu ADA |
| D-14957 | D-5839/D-6039 | 4 lokus |
| D-14958 | Batas mushaf | halaman [204, 205], rukuk 169 |
| D-14959 | Morfologi | 113/113 |
| D-14960 | Akar/lema/berlema ganda | 51 akar; 59 lema |
| D-14961 | Akar baru lokus-pertama | ʾ-w-h (s-y-ḥ → 2:1 — K7) |
| D-14962 | Lokus DRAF | 8 |
| D-14963 | Saksi ẓarf | 1 (saksi 502) |
| D-14964 | Lema tanpa preseden QS 3–4 | 24 (QS 3–4); baru vs QS 3–8: 15 |
| D-14965 | Keputusan kelas | ✓ |
| D-14966 | Hitungan kelas | ✓ |
| D-14967 | Hamka TIDAK ADA | TIDAK ADA |
| D-14968 | Mishbah TIDAK ADA + F-334 | TIDAK ADA + F-334 95 |
| D-14969 | Panjang tafsir | Tahlili 18614 kar |
| D-14970 | Qurano | TERUKUR |
| D-14971 | D-1472 | 5/5 strong |
| D-14972 | Asbab (kandidat DRAF) | 2 kandidat DRAF |
| D-14973 | Qiraat (lokus DRAF) | 0 lokus DRAF |
| D-14974 | E8 tetap TERBUKA | tetap TERBUKA |
| D-14975 | D-1503 | tidak berubah |
| D-14976 | Rujukan BENAR | ✓ |
| D-14977 | Jebakan adaptasi skrip | ✓ |
| D-14978 | Geser blok Tahlili | TIDAK ADA |
| D-14979 | Bleed Shihab/Muntakhab | TIDAK ADA |
| D-14980 | Rekap serah terima | ✓ |

**Nomor D terakhir terpakai: D-14980; D-14981–D-15001 tidak terpakai (21 nomor).**

### §9.2 Pertanyaan terbuka

- **P1127 — §3.5 DRAF (Bimas): Kemenag 2019 tetap tidak dapat dibaca dari sumber primer (Bimas gagal ke-211); §3.5 memakai R33 (DRAF). Apakah status DRAF ini sudah cukup, atau ada sumber primer lain yang perlu dicoba?**
- **P1128 — Hamka QS 9 TIDAK ADA: hamka02.txt berakhir di penutup QS 4. Apakah ada sumber Hamka lain untuk QS 9, atau §5.1 tetap KOSONG?**
- **P1129 — Mishbah QS 9 TIDAK ADA: mishbah2.txt berakhir di tengah AYAT 153 QS 4. Apakah ada sumber Mishbah lain untuk QS 9, atau §5.2 tetap KOSONG?**
- **P1130 — Shihab/Muntakhab QS 9 bernada tafsir: rasio Shihab/R33-bersih rentang ini (lihat §5.7) — parafrasa/tafsir, bukan terjemahan kata-per-kata. Dicatat saja, atau D-1472 perlu ditandai berbeda untuk QS 9?**
- **P1131 — Qurano 9:111–115 selisih kecil vs Wajiz: rasio 0,9500 / 0,9302 / 0,9516 / 0,9257 / 0,9748 — seluruh selisih hanya spasi/tanda baca. Dicatat saja?**
- **P1132 — (tidak terpakai di rentang ini — tidak ada lokus qiraat).**
- **P1133 — (tidak terpakai di rentang ini).**
- **P1134 — (tidak terpakai di rentang ini).**
- **Q409 — ūlū DRAF: ulī 113:11 lema ūlū N DRAF (ʾ-w-l, per §11 A5). Setuju?**
- **Q410 — baʿda 115:6 (T berkonten, b-ʿ-d, TERVALIDASI): DIPUTUSKAN pengguna 2026-12-08 (R-QS9-02(2)) — DINOMORI saksi 502** mengikuti preseden R-QS7-12; klaim lama 'BUKAN saksi (D-7525)' dicabut.
- **Q411 — Kutipan Tahlili 9:112 atas 9:11 cocok modulo rasm imlaʾi (dagger-alif ṣalāh/zakāh) — dicatat sebagai kutipan imlaʾi, bukan kesalahan?**

### §9.3 Serah terima — QS 9 rentang 111–115 selesai

**Surah At-Tawbah (QS 9) rentang 111–115 selesai.** Rentang berikutnya: 9:116–120.
Hamka/Mishbah tetap KOSONG untuk QS 9; F-334 tetap 95.
Batas mushaf akhir rentang ini: halaman **205**, rukuk **169**, hizb **21**, rubʿ **82**, Juz **11**.
Slug Qurano `9-at-taubah` — 200 di rentang ini.
Saksi ẓarf bebas berikutnya: **505**. Nomor D berikutnya: **D-15002** (blok D-14942–D-15001; terakhir terpakai D-14980). Nomor P/Q berikutnya: **P1135, Q412**.
**Rekap angka:** NTOK 113 (37/16/20/22/18); karakter Arab 979; akar baru 2 (s-y-ḥ, ʾ-w-h); lokus DRAF 8; saksi baru 1 (502); waqf 9; D-1472 5/5 strong (terjemahan-saja) dan 5/5 (teks-utuh); Bimas gagal ke-211; Qurano TERUKUR.

### §9.4 Koreksi atas dossier lalu

Tidak ada koreksi atas dossier QS 8 maupun dossier QS 7. Catatan: tidak ada catatan tambahan.

Nilai awal yang dipakai (dari tugas): total lab 23.780 token (23.751 + 29 Fatihah); akar lab 855 (845 TERVALIDASI, 10 DRAF); D-1472 kumulatif terjemahan-saja 975/976, teks-utuh 278/279 (mentah 278/280); waqf total 1.717; Juz 10 s.d. 8:75 = 644; Bimas gagal kumulatif 188, lubang 926 ayat; F-334 = 95; E8 TERBUKA; D-48 KONFLIK. Semua angka kumulatif ditulis REKONSILIASI KOORDINATOR.

## Berkas kerja

- `fetch-9-111-115-web.py` / `fetch-9-111-115-web.out` — fetch QC/AQC/surahquran/qurano/Bimas/Bayna
- `fetch-9-111-115-qac.py` / `fetch-9-111-115-qac.log` — fetch QAC 113/113
- `parse-qac-9-111-115.py` / `parse-qac-9-111-115.out` — parse QAC → `morph-rows-9-111-115.json`
- `analisis-9-111-115.py` / `analisis-9-111-115.out` — analisis teks/waqf/codepoint → `morph-table-9-111-115.json`
- `analisis-tafsir-9-111-115.py` / `analisis-tafsir-9-111-115.out` — parse tafsir → `surahquran-9-111-115-parsed.json`
- `paralel-9-111-115.py` / `paralel-9-111-115.out` — paralelisme D-1503
- `d1472-ulang-9-111-115.py` / `d1472-ulang-9-111-115.out` / `d1472-ulang-9-111-115.json` — D-1472
- `qc-9-111-115/` — QC v4 (5 ayat)
- `qac-9-111-115/` — QAC mentah (113 lokus)
- `aqc-9-111.json`–`aqc-9-115.json`, `aqc-id-9-111.json`–`aqc-id-9-115.json` — AQC + pra-2019
- `surahquran-9-111.html`–`surahquran-9-115.html` — surahquran mentah
- `qurano-9-111.html`–`qurano-9-115.html` — Qurano mentah
- `bayna-9-111-115.html`, `bimas-9-111-115-webapi-verses.json`, `bimas-9-111-115-webapi-quran.json`, `bimas-9-111-115-attempt.json`, `bimas-site-9-111-115.html` — bukti Bimas/Bayna
- `morph-rows-9-111-115.json` (tanpa tambalan), `morph-table-9-111-115.json`, `surahquran-9-111-115-parsed.json`
- `prompt-crosscheck-gemini-9-111-115.md`, `prompt-crosscheck-openclaw-9-111-115.md` — prompt crosscheck (DITULIS saja, BELUM DIKIRIM)
