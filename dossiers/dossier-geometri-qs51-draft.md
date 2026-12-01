# Dossier Validasi Geometri — Komposisi Cincin Surah Adh-Dhariyat (QS 51)

Disusun oleh tim riset Muse, 2026-11-30. Bahasa Indonesia. Standar sama seperti dossier korpus Al-Baqarah (`standar-korpus.md`) dan dossier geometri Yusuf–Al-Mulk.

## 1. Ringkasan status

| Lapisan | Status |
|---|---|
| Pemetaan cincin QS 51 (7 segmen) | **0 TERVALIDASI, 7 DRAF** |
| Teks Arab ayat jangkar (Tanzil Uthmani, berkas lokal) | **21/21 TERVALIDASI** |
| Terjemahan ayat jangkar (Kemenag 2019, PDF resmi LPMQ) | **21/21 TERVALIDASI** |

Artinya: yang terverifikasi adalah **teks ayat jangkar**, bukan **pemetaan cincinnya**. Tidak ada satu pun segmen yang naik menjadi TERVALIDASI sebagai pemetaan (rentang + tema + pasangan cermin) dari Farrin 2014, QuranCodex, al-Biqa'i, atau al-Suyuti.

**Temuan terpenting sesi ini:**
1. **Skema ring Farrin untuk QS 51 TIDAK berhasil dibaca langsung dari sumber terbuka.** Ulasan Kabakci memastikan Appendix A Farrin memang merangkum QS 51 (hlm. 75–99), dan Bab 6 membahas kelompok pusat QS 50–56 — tetapi tidak satu pun sumber terbuka yang memberi nomor ayat skema Farrin untuk QS 51. Google Books "Preview unavailable", Open Library tidak tersedia, tidak ada salinan archive.org yang ditemukan. Skema Farrin untuk QS 51 tetap **TIDAK TERVERIFIKASI**.
2. **Skema 7 bagian yang benar-benar terbaca ayat-per-ayat bukan dari Farrin, melainkan dari artikel SRA** Asnawi dkk. 2023 (*Jurnal Ilmiah Al-Mu'ashirah* 20(1): 71–84, DOI 10.22373/jim.v20i1.16021): dua passage (1–37, 38–60), tujuh bagian (1–14, 15–19, 20–23, 24–37, 38–46, 47–51, 52–60), struktur cermin ABC/C′B′A′. Skema ini **bukan** cincin 7 segmen A–B–C–D–C′–B′–A′: tidak ada poros tunggal; bagian 15–19 tidak mendapat pasangan cermin pada level seluruh surah dalam ringkasan artikel itu sendiri.
3. **Dukungan klasik terkuat adalah pasangan awal–akhir (51:5 ↔ 51:60).** Al-Biqa'i pada 51:60 menulis akhir surah "telah berlaku/bertepatan dengan awalnya" (*wa-qad inṭabaqa ākhiruhā 'alā awwalihā*) karena benarnya ancaman; al-Suyuti (*Tanasuq al-Durar*, hlm. 133) menegaskan QS 51 dibuka dengan sumpah bahwa apa yang dijanjikan itu benar. Ini mendukung **kaitan tematik 51:5 ↔ 51:60**, bukan blok 1–14 vs 52–60 sebagai kesatuan. Karena itu pasangan A↔A′ tetap **DRAF (dukungan parsial terkuat)**.
4. **Terjemahan Kemenag 2019 berhasil diverifikasi langsung dari PDF resmi** (*Al-Qur'an dan Terjemahannya: Edisi Penyempurnaan 2019*, LPMQ, via archive.org) — dan terbukti **berbeda dari redaksi lama MyIslam/Quran.com API** pada ayat-ayat kunci (51:23, 51:50, 51:51). MyIslam tidak dipakai sama sekali dalam dossier ini, sesuai instruksi tugas.

**Yang masih belum terverifikasi:** skema ring Farrin untuk QS 51 (Appendix A, hlm. 75–99 — perlu buku fisik/perpustakaan); pembahasan cincin QS 51 oleh QuranCodex (tidak ditemukan); pasangan cermin B↔B′ (20–23 ↔ 47–51) dan C↔C′ (24–37 ↔ 38–46) dari artikel SRA (baru didukung satu artikel modern, dan ringkasan artikel itu sendiri inkonsisten soal label bagian 15–19); batas poros bila memakai skema cincin AyahGuide (24–46 vs 56 sebagai titik balik); dan catatan al-Biqa'i pada sambungan 51:14→15 dan 51:23→24 (belum dibuka).

**Catatan prototipe:** dari penelusuran berkas lab, **Prototipe Geometri Al-Qur'an belum memiliki model QS 51** (tidak ada penyebutan Adh-Dhariyat/Dzariyat di dossier geometri mana pun; model yang ada: Al-Fatihah, Ayat Kursi, Al-Baqarah, Yusuf, Al-Mulk, Al-Kahf, An-Nur, Al-Mu'minun, Al-Qasas). Dossier ini adalah **usulan pertama** untuk QS 51, bukan validasi atas pemetaan DRAF yang sudah ada. Seluruh 7 segmen berstatus DRAF sampai diputuskan skema acuannya (lihat §11 dan D-01).

## 2. Standar dan metode

- **Teks Arab Utsmani:** Tanzil Project, *Tanzil Quran Text (Uthmani, Version 1.1)*, dari berkas lokal `hidden_files/tanzil/quran-uthmani-txt2.txt` (diunduh sebelumnya; 1.384.612 byte). QS 51 terkonfirmasi 60 ayat. Catatan berkas: baris 51:1 diawali prefiks basmalah dalam format berkas Tanzil (dihapus saat mengutip ayat 1); tatweel 1x di seluruh QS 51, pada 51:12 (`يَسْـَٔلُونَ`).
- **Terjemahan Indonesia:** LPMQ Kemenag, *Al-Qur'an dan Terjemahannya: Edisi Penyempurnaan 2019* — dibaca langsung dari PDF resmi (archive.org, `2019-al-quran-dan-terjemahnya-edisi-2019`), diekstrak dengan `pdftotext -layout`. Sub-judul perikop PDF 2019 dicatat sebagai pembanding segmentasi (§8).
- **Penomoran:** Mushaf Madinah, riwayat Hafs 'an 'Asim.
- **Dua lapis status dipisahkan:** (i) *Teks ayat* — apakah Arab dan terjemahan ayat jangkar terverifikasi; (ii) *Pemetaan* — apakah rentang + tema + pasangan cermin segmen itu didukung sumber spesifik yang bisa diperiksa. Sebuah segmen baru TERVALIDASI sebagai pemetaan bila sumber spesifik mendukung ketiganya. Dukungan tematik parsial saja = DRAF.
- **Aturan:** jangan mengarang nomor halaman, bab, atau kutipan. Yang tidak bisa dibaca langsung ditulis DRAF / TIDAK TERVERIFIKASI. Jangan isi dari tafsir lain (Hamka, Quraish Shihab, Kemenag). Al-Biqa'i tidak pernah memakai bahasa "poros/cincin/cermin"; ia memakai *munasabah* antar ayat berurutan (ditandai "ولما…"), *maqsud* surah, dan kaitan awal–akhir ("انطبق آخرها على أولها"). Dukungan darinya selalu berarti dukungan tematik/retoris dalam bahasanya sendiri, bukan pengesahan struktur cincin. Al-Suyuti di sini hanya membahas antar-surah, bukan struktur internal.

## 3. Farrin 2014 — apa yang terbaca, apa yang tidak

**Yang terbaca (dari ulasan, bukan dari buku):**
- Kabakci (2018, *Hitit Üniversitesi Sosyal Bilimler Enstitüsü Dergisi* 11(3): 2639–2642): "Appendix A consists of structural summaries of the suras 2, 3, 12, 13, 50, 51, 52, 53 and 56 (75–99)." Jadi QS 51 **memang** dirangkum Farrin di Appendix A.
- Kabakci: Bab 6 "The Central Group" menganalisis tujuh surah di tengah mushaf (QS 50–56) dengan tema universal "Resurrection, Judgment, the Garden and the Fire" (hlm. 59), dan mengaitkan ketujuh surah itu dengan QS 15:87 ("tujuh dari *al-mathani*").
- Gada (2017, *Islam and Civilisational Renewal* 9.1): Bab 6 membahas kelompok 50–56 "in two pairs (50-52 and 52-53), and three individual chapters (54, 55, and 56)".
- Tafsir.net (ringkasan Arab atas Farrin): Bab 6 membagi kelompok pusat menjadi dua pasangan — "(ق والذاريات والطور)" dan "(الطور والنجم)" — serta tiga surah tersendiri (Al-Qamar, Ar-Rahman, Al-Waqi'ah); Ar-Rahman dan Al-Waqi'ah disebut pusat Al-Qur'an. Jadi Farrin menempatkan QS 51 dalam **trio 50–51–52** (Qaf–Dhariyat–Tur), bukan sebagai cincin tersendiri yang dianalisis di Bab 6.
- QuranCodex (hlm. Ring Composition): Farrin disebut sebagai rujukan metodologis ("Fâtiha, Mü'minûn 23, Kasas 28 için halka analizi" — analisis cincin untuk Al-Fatihah, Al-Mu'minun 23, Al-Qasas 28). QS 51 tidak disebut sebagai contoh cincin Farrin di halaman itu.

**Yang TIDAK terbaca — dan karena itu TIDAK TERVERIFIKASI:**
- Isi Appendix A untuk QS 51: tidak ada nomor ayat, label segmen, atau poros yang bisa dikutip. Google Books Farrin ("Preview unavailable", `books.google.co.id/books?id=io03ngEACAAJ`), Open Library ("currently unavailable", OL28522386M), dan pencarian archive.org tidak menghasilkan teks buku yang bisa dibaca.
- Tidak ada artikel Farrin tersendiri tentang QS 51 (daftar publikasi AUK hanya mencatat buku 2014, artikel Al-Baqarah 2010, dan artikel An-Nisa 2016).
- **Kesimpulan Farrin:** keberadaan ringkasan QS 51 di Appendix A terkonfirmasi dari dua ulasan independen; isinya tidak. Jangan mengklaim skema apa pun sebagai "skema Farrin untuk QS 51" sebelum Appendix A dibaca langsung (buku fisik / perpustakaan).

## 4. QuranCodex — tidak ditemukan pembahasan cincin QS 51

Halaman Ring Composition QuranCodex (`qurancodex.com/en/arac/halka-kompozisyon`, dibaca penuh sesi ini) hanya menampilkan: Al-Fatihah (A–B–C–D–C′–B′–A′), Al-Mu'minun 23 (A–B–C–D–C′–B′–A′, diatribusikan ke Farrin 2014), pasangan Ar-Rahman 55 ↔ Al-Waqi'ah 56, sepuluh surah terakhir (105–114), dan hipotesis Farrin tentang seluruh Al-Qur'an sebagai satu cincin (QS 2–49 ↔ 57–112, pusat QS 50–56). **QS 51 tidak muncul sebagai cincin di halaman itu.** Atlas QuranCodex belum diperiksa per-surah untuk QS 51 (dicatat di D-08).

## 5. Skema yang benar-benar terbaca: artikel SRA Asnawi dkk. 2023

**Sumber:** Aqdi Rofiq Asnawi, Ahmad Suharto, Muhammad Badrun Shahir, Deki Ridho Adi Anggara, Hannah, "The Coherence of Surah Al-Dzariyat in Perspective of Semitic Rhetoric", *Jurnal Ilmiah Al-Mu'ashirah: Media Kajian Al-Qur'an dan Al-Hadits Multi Perspektif* 20(1) (Januari–Juni 2023): 71–84, DOI 10.22373/jim.v20i1.16021. Dibaca penuh via 123dok (teks lengkap artikel, 14 halaman) dan dikonfirmasi abstrak + DOI-nya via jurnal.arraniry.ac.id dan Garuda. Artikel ini menyatakan eksplisit: "Cuypers has not studied the sura adz-Dzariyat" (hlm. 73).

**Skema (hlm. 75):** dua *passage* (bagian besar) dan tujuh *part* (bagian):
- Passage 1: ayat 1–37. Passage 2: ayat 38–60.
- Bagian 1: 1–14; Bagian 2: 15–19; Bagian 3: 20–23; Bagian 4: 24–37; Bagian 5: 38–46; Bagian 6: 47–51; Bagian 7: 52–60.

**Struktur internal tiap bagian (menurut artikel):**
| Bagian | Rentang | Struktur internal | Isi menurut artikel |
|---|---|---|---|
| 1 | 1–14 | Paralel AB/A′B′ | Sumpah 1–4 + 7–9 berpasangan (keduanya berisi sumpah); 10–14 adalah akibat dari 5–6 |
| 2 | 15–19 | Cermin AB/B′A′ | A/A′: perbuatan di dunia & balasan di akhirat; B/B′: ciri orang bertakwa (vigil malam, istighfar, berbagi harta) |
| 3 | 20–23 | Konsentris A/B/A′ | Pusat = ayat 21 ("dan pada dirimu sendiri") — tanda kebesaran Allah pada diri manusia |
| 4 | 24–37 | Cermin AB/B′A′ | A↔A′: 25 (tamu tak dikenal) ↔ 31 (para utusan); B↔B′: 26–27 (hidangan) ↔ 28–30 (kabar gembira) |
| 5 | 38–46 | Paralel AB/A′B′ | 38–40 & 43–45: azab kaum yang mendurhakai; 41–42 ('Ad) & 46 (Nuh) sebagai pasangan |
| 6 | 47–51 | Invers A/A′ | 47–49: bukti kuasa Allah di alam; 50–51: perintah lari kepada Allah & jangan syirik |
| 7 | 52–60 | Paralel AB/A′B′ | 52–53 ↔ 59–60: azab bagi pendusta/pelaku zalim; 54–55 ↔ 56–58: perintah berpaling, beri peringatan, dan beribadah |

**Pemetaan cermin seluruh surah (hlm. 82, tabel ringkasan + pembahasan §8):**
- A (1–14) ↔ A′ (52–60): "Kepastian Hari Kebangkitan dan akibat bagi yang mendustakannya" ↔ "Mereka yang mendustakan Rasul dan azab bagi pelaku zalim". Bukti yang diklaim: 51:13 (azab di api) ↔ 51:59 (bagian azab seperti bagian kawan mereka); Quraish Shihab: awal surah menegaskan kebenaran ancaman, akhir mengingatkan ancaman Allah.
- B (20–23) ↔ B′ (47–51): "Tanda-tanda dan kebesaran Allah" ↔ "Kuasa Allah di alam semesta". Bukti yang diklaim: 47–49 mengulang apa yang digambarkan 20–23 tentang alam semesta (Quraish Shihab; Sayyid Qutb).
- C (24–37) ↔ C′ (38–46): "Kisah tamu Ibrahim" ↔ "Kisah sebagian nabi". Bukti yang diklaim: *musrifin* (34) ↔ *fasiqin* (46) — keduanya bermakna melampaui batas.
- **Bagian 2 (15–19) tidak mendapat pasangan** pada level seluruh surah dalam ringkasan artikel: kesimpulan artikel menyebut struktur aksial "ABC/C′B′A′" — enam label untuk tujuh bagian. Bagian 15–19 ("ganjaran dan ciri orang saleh") hilang dari pemetaan aksial itu. Ini inkonsistensi internal artikel, bukan kesalahan kutip dossier ini. (Catatan tambahan: bagian 6 salah ketik sebagai "The ninth Part" dalam artikel.)

**Penilaian skema SRA:** ini satu-satunya skema QS 51 yang terbaca lengkap ayat-per-ayat dari sumber yang bisa diperiksa. Tetapi (a) ini skema *cermin* (mirror), bukan cincin A–B–C–D–C′–B′–A′ dengan poros tunggal — pusatnya adalah batas C/C′ (24–37 / 38–46), bukan satu segmen poros; (b) pemetaan aksialnya inkonsisten soal 15–19; (c) bukti pasangan B↔B′ dan C↔C′ bertumpu pada kutipan tafsir (Shihab, Qutb, Maraghi) di dalam artikel, bukan pada korespondensi leksikal yang ditunjukkan artikel itu sendiri; (d) artikel ini satu sumber modern, belum ada pembanding independen yang mengusulkan pembagian yang sama. Karena itu seluruh 7 bagian tetap **DRAF** sebagai pemetaan.

## 6. Skema pembanding: cincin 7 segmen AyahGuide (bukan Farrin)

**Sumber:** AyahGuide, "Surah Adh-Dhariyat: Reflection & Tadabbur" (`ayahguide.com/posts/adh-dhariyat`, dibaca penuh sesi ini). Blog tadabbur kontemplatif (menyatakan sendiri "this is a tadabbur — not a fatwā"); **tidak mengutip Farrin atau sumber akademik mana pun** untuk skemanya.

**Skema (bagian "What the Structure Is Doing"):**
| Segmen | Rentang | Tema (AyahGuide) | Pasangan |
|---|---|---|---|
| A | 1–6 | Sumpah kosmik: kekuatan tak terlihat | A′ |
| B | 7–19 | Kebingungan pendusta vs taman orang bertakwa | B′ |
| C | 20–23 | Tanda-tanda penciptaan: bumi, diri, langit | C′ |
| D (POROS) | 24–46 | Bukti sejarah: tamu Ibrahim, umat yang dibinasakan | — |
| C′ | 47–49 | Tanda-tanda penciptaan: langit dibangun, bumi dihampar, pasangan | C |
| B′ | 50–58 | Perintah lari kepada Allah, tujuan penciptaan | B |
| A′ | 59–60 | Peringatan akhir: janji ditegaskan kembali | A |

**Ketegangan internal skema ini (dicatat, bukan diselesaikan):** AyahGuide di bagian yang sama menulis "The turning point of the surah falls at ayah 56" — ayat 56 ("Aku tidak menciptakan jin dan manusia kecuali untuk beribadah kepada-Ku") disebut "hinge between evidence and verdict" — padahal ayat 56 berada **di dalam B′ (50–58)**, bukan di poros D (24–46). Jadi skema ini mengklaim dua pusat sekaligus (D sebagai pusat geometris, 56 sebagai titik balik tematik). Selain itu B′ 50–58 menggabung dua gerakan yang berbeda (perintah 50–51 + tujuan penciptaan 56–58) dan memisahkan 52–55 dari 56–58, padahal 52–55 dan 56–58 sama-sama berada di penutup. **Status: DRAF — usulan blog modern tanpa atribusi sumber, hanya dicatat sebagai pembanding.**

**Perbedaan utama kedua skema yang terbaca:**

| Batas | SRA 2023 | AyahGuide |
|---|---|---|
| Awal | A = 1–14 | A = 1–6 |
| 7–14 | masuk A (1–14) | masuk B (7–19) |
| 15–19 | bagian sendiri, tanpa pasangan | masuk B (7–19) |
| 24–37 vs 38–46 | dua bagian berbeda (C vs C′) | satu poros D (24–46) |
| 47–49 vs 50–51 | satu bagian 47–51 | C′ 47–49 vs awal B′ 50–58 |
| 52–55 vs 56–58 | satu bagian 52–60 | 52–55 di penutup naratif; 56–58 di B′ |
| Akhir | A′ = 52–60 | A′ = 59–60 |

## 7. Al-Biqa'i, *Nazm al-Durar* — yang terbaca

**Maqsud surah** (Rafed j. 7, dan Islamweb, *Nazm al-Durar* j. 18, hlm. 444 — dibaca sebagai kutipan):
> "مقصودها الدلالة على صدق ما أنذرت به سورة ق تصريحا وبشرت به تلويحا، ولا سيما آخرها من مصاب الدنيا وعذاب الآخرة"
> "Maksudnya: menunjukkan benarnya apa yang diperingatkan surah Qaf secara tegas dan yang diberitakan gembira secara isyarat, terutama akhir surah Qaf tentang musibah dunia dan azab akhirat."

Al-Biqa'i menambahkan: sumpah beserta jawabnya "seperti satu ayat meskipun lima" (*فإنه مع القسم لشدة الارتباط كالآية الواحدة وإن كان خمسا*) — sumpah 1–4 beserta jawabnya terikat sangat erat. Ini sinyal bahwa 1–5 (atau 1–6) adalah satu unit retoris baginya, tetapi ia tidak memberi nomor batas segmen; dicatat sebagai sinyal, bukan validasi batas.

**Kaitan antar-surah (Qaf → Dhariyat → Tur):** maqsud di atas menempatkan Dhariyat sebagai penegas janji Qaf. Pada mukadimah At-Tur, al-Biqa'i menulis maqsud Tur adalah "تحقيق وقوع العذاب الذي هو مضمون الوعيد المقسم على وقوعه في الذاريات" — menegaskan terjadinya azab yang merupakan isi ancaman yang disumpahkan terjadinya di Adh-Dhariyat. Rantai Qaf → Dhariyat → Tur ini sejalan dengan trio Farrin (50–51–52, §3).

**Sambungan ayat yang terbaca:**
- **51:37** (quranpedia.net, kutipan *Nazm al-Durar*): "وتركنا فيها آية" — Allah meninggalkan tanda pada negeri kaum Lut; kehancuran mereka (diangkat ke langit, dibalik, dihujani batu, ditenggelamkan air) disebut "أنسب شيء بفعل الذاريات" — paling sesuai dengan perbuatan *adh-dhariyat* (angin yang menerbangkan). Ini mengaitkan penutup kisah Lut (37) kembali ke nama dan sumpah pembuka surah (1–4). Dukungan tematik untuk kaitan 37 ↔ 1, bukan untuk pasangan blok.
- **51:47** (quran-tafsir.net, kutipan *Nazm al-Durar*): "ولما كان إهلاكهم بالماء الذي نزل من السماء، وطلع من الأرض بغير حساب…" — karena kaum Nuh dibinasakan dengan air dari langit dan bumi, lalu dikhawatirkan ada yang mengira langit/bumi itu cacat kemudian diperbaiki, Allah berfirman "langit Kami bangun dengan kekuatan" — untuk menunjukkan bahwa perbuatan itu disengaja, bukti keesaan dan kesempurnaan kuasa yang menunjukkan kebangkitan. Ini mendukung **belokan retoris di 46/47** (dari kisah umat yang dibinasakan ke bukti kuasa penciptaan) sebagai *munasabah* berurutan, bukan pasangan cermin dengan 20–23.
- **51:60** (quran-tafsir.net, kutipan *Nazm al-Durar*): "وقد انطبق آخرها على أولها بصدق الوعيد، وثبت بالدليل القطعي لك القسم الأكيد" — "akhir surah ini telah berlaku/bertepatan dengan awalnya, karena benarnya ancaman, dan telah terbukti dengan dalil yang pasti bagimu sumpah yang dikuatkan itu." Ini adalah pernyataan eksplisit al-Biqa'i bahwa **akhir surah kembali kepada awalnya** — dukungan klasik terkuat untuk pasangan A↔A′ pada level janji/ancaman (51:5 ↔ 51:60). Yang didukung adalah kaitan 5↔60, bukan blok 1–14 vs 52–60 sebagai kesatuan; karena itu tetap DRAF (dukungan parsial terkuat), bukan TERVALIDASI penuh.
- **Belum dibuka:** catatan al-Biqa'i pada sambungan 51:14→15 (azab pendusta → taman muttaqin) dan 51:23→24 (sumpah kebenaran janji → kisah Ibrahim). Dicatat di D-06.

## 8. Al-Suyuti, *Tanasuq al-Durar* — yang terbaca (hanya antar-surah)

Shamela, *Tanasuq al-Durar fi Tanasub al-Suwar* (hlm. 133), dibaca sebagai kutipan:
- **[Surah Adh-Dhariyat]:** "أقول: لما ختمت 'ق' بذكر البعث، واشتملت على ذكر الجزاء، والجنة، والنار، وغير ذلك من أحوال القيامة، افتتح هذه السورة بالإقسام على أن ما توعدون من ذلك لصادق، وأن الدين -وهو الجزاء- لواقع." — Karena Qaf ditutup dengan penyebutan kebangkitan, balasan, surga, neraka, dan keadaan Kiamat, surah ini dibuka dengan sumpah bahwa apa yang dijanjikan itu benar dan pembalasan pasti terjadi. Ini mendukung fungsi 51:1–6 sebagai sumpah penegas atas penutup Qaf.
- **[Surah At-Tur]:** "وجه وضعها بعد الذاريات: تشابههما في المطلع والمقطع؛ فإن في مطلع كل منهما صفة حال المتقين بقوله: {إِنَّ الْمُتَّقِينَ فِي جَنَّاتٍ} 'الذاريات: 15، الطور: 17' الآيات، وفي مقطع كل منهما صفة حال الكفار، بقوله في تلك: {فَوَيْلٌ لِلَّذِينَ كَفَرُوا} 'الذاريات: 60'، وفي هذه: {فَالَّذِينَ كَفَرُوا} '42'." — At-Tur diletakkan setelah Adh-Dhariyat karena keduanya serupa di pembuka dan penutup: pembuka keduanya berisi keadaan muttaqin (Dhariyat 15, Tur 17), penutup keduanya berisi keadaan kafir (Dhariyat 60, Tur 42). Catatan kaki yang sama: penyebutan singkat pendustaan kafir di Dhariyat 52 dst. lalu dirinci di At-Tur.
- Juga (hlm. 158, bagian Al-Fajr): "كما أن أول الذاريات قسم على تحقيق ما في 'ق'" — awal Adh-Dhariyat adalah sumpah untuk menegaskan apa yang ada di Qaf.
- **Batasan:** al-Suyuti di sini hanya membahas penempatan antar-surah. Tidak ada pembahasan struktur internal QS 51 yang ditemukan. Teks *al-Itqan* langsung tentang munasabah belum dibuka (sama seperti dossier sebelumnya).

## 9. Pembanding segmentasi lain (bukan sumber validasi)

- **Sub-judul perikop PDF Kemenag 2019** (LPMQ sendiri): "Penegasan tentang Hari Kebangkitan" (1–14), "Ganjaran bagi Orang yang Bertakwa" (15–23), "Berita Gembira yang Dibawa Malaikat kepada Nabi Ibrahim" (24–30), "Kehancuran Kaum Nabi Lut" (31–37), "Kisah Umat yang Mendustakan Para Nabi" (38–46), "Bukti Kekuasaan dan Kebesaran Allah" (47–51), "Sikap Umat Dahulu kepada Para Rasul" (52–55), "Tujuan Penciptaan Jin dan Manusia untuk Beribadah kepada Allah" (56–60). Lima dari enam batas internal SRA (14/15, 23/24, 37/38, 46/47, 51/52) **cocok** dengan batas sub-judul ini; SRA memecah 24–37 menjadi satu bagian sedangkan PDF memecahnya 24–30 / 31–37, dan SRA menggabung 52–60 sedangkan PDF memecahnya 52–55 / 56–60. Ini koroborasi segmentasi, bukan validasi pasangan cermin.
- **QuranArchitecture** (`quranarchitecture.com/en/structures/adh-dhariyat/`, dibaca penuh): struktur linear 5 gerakan — 1–14, 15–23, 24–46, 47–55, 56–60 — bukan cincin. Benang yang dicatat: "The promised Day returns to the opening promise" (60 ↔ 5); *rizq* 22 ↔ 57; *isti'jal* (minta disegerakan) 14 ↔ larangan 59. Mendukung kaitan awal–akhir dan batas 14/15, 23/24, 46/47.
- **Tafsir Lab** (`tafsirlab.com/en/sura/51`, cuplikan): kerangka linear halus — 1–4, 5–6, 7, 8–9, 15–19, 20–23, 24–37, 38–46, 47–49, 50–51, 52–55, 56–58, 59–60 — dan catatan "at the centre of the sūra there is a scene of hospitality" (24–37). Blog tanpa atribusi akademik yang jelas; hanya pembanding.
- **Farahi/Islahi** (via Scribd, *Commentary on Surah al-Dhariyat*, terjemahan Hashmi): QS 51 adalah surah kedua dari kelompok tujuh surah 50–56 yang membuktikan kenabian, Al-Qur'an, dan Hari Akhir; aspek khas Dhariyat: "the need for retribution has been established" (kebutuhan akan pembalasan telah ditegakkan), sedangkan Qaf menegakkan kebangkitan. Sejalan dengan kelompok pusat Farrin, tetapi bukan skema cincin.

## 10. Penilaian per segmen (skema SRA 2023 sebagai acuan utama)

Skema acuan: tujuh bagian Asnawi dkk. 2023 (§5). Status pemetaan = DRAF untuk ketujuhnya; yang dinilai di sini adalah kekuatan dukungan tiap bagian.

| Segmen | Rentang | Tema | Pasangan yang diklaim | Status pemetaan | Alasan |
|---|---|---|---|---|---|
| A | 1–14 | Kepastian Hari Kebangkitan; sumpah & akibat bagi pendusta | A′ (52–60) | **DRAF (dukungan parsial terkuat)** | Rentang 1–14 cocok dengan sub-judul PDF 2019 dan QuranArchitecture. Pasangan A↔A′ didukung tematik oleh al-Biqa'i 51:60 ("akhir telah bertepatan dengan awal") dan al-Suyuti (sumpah pembuka 1–6 penegas Qaf) — tetapi yang didukung adalah kaitan 5↔60, bukan blok 1–14 vs 52–60. Batas dalam A (sumpah 1–4, jawab 5–6, sumpah kedua 7, dst.) diperdebatkan SRA sendiri vs AyahGuide (1–6). |
| B | 15–19 | Ganjaran & ciri orang bertakwa | — (tidak ada dalam pemetaan aksial artikel) | **DRAF** | Rentang 15–19 disepakati semua pembanding (SRA, AyahGuide sebagai bagian dari 7–19, QuranArchitecture 15–23, PDF 2019). Tetapi artikel SRA tidak memberinya pasangan cermin pada level surah; ia "hilang" dari struktur ABC/C′B′A′. Jangan dipasangkan paksa dengan bagian mana pun. |
| C | 20–23 | Tanda-tanda & kebesaran Allah (bumi, diri, langit) | C′ (24–37) dalam label artikel; secara isi dipasangkan dengan B′ (47–51) dalam pembahasan §8 | **DRAF — label membingungkan** | Rentang 20–23 disepakati semua pembanding; pusat ayat 21 diakui SRA, AyahGuide, dan QuranArchitecture. Tetapi artikel SRA sendiri tidak konsisten: tabel melabelinya B (berpasangan dengan 47–51), sedangkan urutan aksial menempatkannya sebagai C (berpasangan dengan 24–37). Pasangan yang benar menurut pembahasan §8 adalah 20–23 ↔ 47–51 — dan bukti yang diklaim artikel untuk itu adalah kutipan Shihab/Qutb, bukan korespondensi leksikal. |
| D (tengah aksial) | 24–37 | Kisah tamu Ibrahim & kaum Lut | C′ (38–46) | **DRAF** | Rentang 24–37 disepakati SRA, AyahGuide (bagian dari poros 24–46), QuranArchitecture (bagian dari 24–46), Tafsir Lab, PDF 2019 (dipecah 24–30/31–37). Al-Biqa'i 51:37 mengaitkan penutup kisah Lut ke sumpah pembuka (angin). Pasangan dengan 38–46 diklaim SRA lewat *musrifin* (34) ↔ *fasiqin* (46) — satu pasang kata, lemah sebagai bukti blok. |
| C′ | 38–46 | Kisah umat yang mendustakan (Musa, 'Ad, Thamud, Nuh) | C (24–37) | **DRAF** | Rentang 38–46 disepakati SRA, AyahGuide (bagian poros), QuranArchitecture, PDF 2019. Al-Biqa'i 51:47 menandai belokan retoris tepat setelah 46 (lihat §7). Pasangan dengan 24–37 hanya didukung klaim SRA soal *musrifin*/*fasiqin*. |
| B′ | 47–51 | Kuasa Allah di alam; perintah lari kepada-Nya | B (20–23) | **DRAF** | Rentang 47–51 cocok dengan PDF 2019 ("Bukti Kekuasaan…", 47–51) dan Tafsir Lab (47–49 + 50–51). Al-Biqa'i 51:47 mendukung awal 47 sebagai belokan baru (jawaban atas keraguan soal cacat langit/bumi). Pasangan dengan 20–23 diklaim SRA (Shihab: 47–49 mengulang gambaran 20–23) — dukungan sekunder, bukan korespondensi yang ditunjukkan dari teks. AyahGuide justru memecah 47–49 dari 50–51. |
| A′ | 52–60 | Pendusta rasul & azab pelaku zalim | A (1–14) | **DRAF (dukungan parsial terkuat)** | Rentang 52–60 cocok dengan SRA; PDF 2019 memecahnya 52–55 / 56–60. Pasangan dengan 1–14 didukung al-Biqa'i 51:60 dan Suyuti (Tur setelah Dhariyat karena penutup keduanya berisi keadaan kafir, Dhariyat 60). Tetapi lagi-lagi yang didukung adalah kaitan ujung (60 ↔ 5), bukan blok 52–60 vs 1–14. AyahGuide memotong A′ hanya 59–60. |

**Kesimpulan penilaian:** gagasan koherensi cermin QS 51 didukung satu artikel SRA yang terbaca lengkap dan diperkuat secara tematik oleh al-Biqa'i/al-Suyuti pada pasangan awal–akhir — tetapi **tidak ada satu pun segmen yang tervalidasi sebagai pemetaan** (rentang + tema + pasangan cermin) oleh sumber yang dibaca. Skema Farrin yang seharusnya menjadi acuan utama prototipe belum berhasil dibaca. Rekomendasi: jangan membangun model QS 51 di prototipe dengan label "menurut Farrin"; bila dibangun, pakai skema SRA 2023 sebagai hipotesis internal lab berlabel DRAF penuh, dengan catatan inkonsistensi 15–19 dan label C, atau tunggu pembacaan langsung Appendix A Farrin.

## 11. Teks & terjemahan ayat jangkar (21 ayat)

Sumber Arab: berkas Tanzil lokal (lihat §2); baris 51:1 sudah dibersihkan dari prefiks basmalah berkas. Sumber terjemahan: PDF *Al-Qur'an dan Terjemahannya: Edisi Penyempurnaan 2019* (LPMQ), diekstrak langsung sesi ini; tanda hubung akhir baris ("me­", "pe­", "se­") sudah disambung kembali. **MyIslam dan Quran.com API tidak dipakai** — keduanya membawa redaksi lama (bukti pembeda: 51:50 redaksi lama "Maka segeralah kembali kepada (menaati) Allah…", 51:23 "…benar, seperti (apa) yang kamu ucapkan", 51:51 "…tuhan yang lain selain Allah"; bandingkan dengan 2019 di bawah).

| Ayat | Arab (Tanzil Uthmani) | Terjemahan Kemenag 2019 | Status |
|---|---|---|---|
| 51:1 (A) | وَٱلذَّٰرِيَٰتِ ذَرْوًا | Demi (angin) yang menerbangkan debu, | Arab + terj. TERVALIDASI |
| 51:5 (A; jangkar wa'd) | إِنَّمَا تُوعَدُونَ لَصَادِقٌ | sesungguhnya apa yang dijanjikan kepadamu pasti benar | TERVALIDASI |
| 51:6 (A; akhir AyahGuide) | وَإِنَّ ٱلدِّينَ لَوَٰقِعٌ | dan sesungguhnya pembalasan pasti terjadi. | TERVALIDASI |
| 51:7 (A/B) | وَٱلسَّمَآءِ ذَاتِ ٱلْحُبُكِ | Demi langit yang mempunyai jalan-jalan yang kokoh, | TERVALIDASI |
| 51:14 (A, penutup) | ذُوقُوا۟ فِتْنَتَكُمْ هَٰذَا ٱلَّذِى كُنتُم بِهِۦ تَسْتَعْجِلُونَ | (Dikatakan kepada mereka,) "Rasakanlah azabmu! Inilah azab yang dahulu kamu minta agar disegerakan." | TERVALIDASI |
| 51:15 (B) | إِنَّ ٱلْمُتَّقِينَ فِى جَنَّٰتٍ وَعُيُونٍ | Sesungguhnya orang-orang yang bertakwa berada dalam (surga yang penuh) taman-taman dan mata air. | TERVALIDASI |
| 51:19 (B, penutup) | وَفِىٓ أَمْوَٰلِهِمْ حَقٌّ لِّلسَّآئِلِ وَٱلْمَحْرُومِ | Pada harta benda mereka ada hak bagi orang miskin yang meminta dan yang tidak meminta. | TERVALIDASI |
| 51:20 (C) | وَفِى ٱلْأَرْضِ ءَايَٰتٌ لِّلْمُوقِنِينَ | Di bumi terdapat tanda-tanda (kebesaran Allah) bagi orang-orang yang yakin. | TERVALIDASI |
| 51:23 (C, penutup) | فَوَرَبِّ ٱلسَّمَآءِ وَٱلْأَرْضِ إِنَّهُۥ لَحَقٌّ مِّثْلَ مَآ أَنَّكُمْ تَنطِقُونَ | Maka, demi Tuhan langit dan bumi, sesungguhnya (apa yang dijanjikan kepadamu itu) pasti akan nyata seperti (halnya) kamu berucap. | TERVALIDASI |
| 51:24 (D) | هَلْ أَتَىٰكَ حَدِيثُ ضَيْفِ إِبْرَٰهِيمَ ٱلْمُكْرَمِينَ | Sudahkah sampai kepadamu (Nabi Muhammad) cerita tentang tamu Ibrahim (malaikat-malaikat) yang dimuliakan? | TERVALIDASI |
| 51:37 (D, penutup) | وَتَرَكْنَا فِيهَآ ءَايَةً لِّلَّذِينَ يَخَافُونَ ٱلْعَذَابَ ٱلْأَلِيمَ | Kami meninggalkan suatu tanda (kebesaran-Nya) di (negeri) itu bagi orang-orang yang takut pada azab yang pedih. | TERVALIDASI |
| 51:38 (C′) | وَفِى مُوسَىٰٓ إِذْ أَرْسَلْنَٰهُ إِلَىٰ فِرْعَوْنَ بِسُلْطَٰنٍ مُّبِينٍ | (Begitu pula Kami meninggalkan) pada Musa (tanda-tanda kekuasaan Allah) ketika Kami mengutusnya kepada Fir'aun dengan membawa mukjizat yang nyata. | TERVALIDASI |
| 51:46 (C′, penutup) | وَقَوْمَ نُوحٍ مِّن قَبْلُ ۖ إِنَّهُمْ كَانُوا۟ قَوْمًا فَٰسِقِينَ | Sebelum itu (Kami telah membinasakan) kaum Nuh. Sesungguhnya mereka adalah kaum fasik. | TERVALIDASI |
| 51:47 (B′) | وَٱلسَّمَآءَ بَنَيْنَٰهَا بِأَيْي۟دٍ وَإِنَّا لَمُوسِعُونَ | Langit Kami bangun dengan tangan (kekuatan Kami) dan sesungguhnya Kami benar-benar meluaskan(-nya). | TERVALIDASI |
| 51:49 (B′; pasangan) | وَمِن كُلِّ شَىْءٍ خَلَقْنَا زَوْجَيْنِ لَعَلَّكُمْ تَذَكَّرُونَ | Segala sesuatu Kami ciptakan berpasang-pasangan agar kamu mengingat (kebesaran Allah). | TERVALIDASI |
| 51:50 (B′; perintah) | فَفِرُّوٓا۟ إِلَى ٱللَّهِ ۖ إِنِّى لَكُم مِّنْهُ نَذِيرٌ مُّبِينٌ | Maka, (katakanlah kepada mereka, wahai Nabi Muhammad,) "Bersegeralah kembali (taat) kepada Allah. Sesungguhnya aku adalah seorang pemberi peringatan yang jelas dari-Nya untukmu." | TERVALIDASI |
| 51:51 (B′, penutup) | وَلَا تَجْعَلُوا۟ مَعَ ٱللَّهِ إِلَٰهًا ءَاخَرَ ۖ إِنِّى لَكُم مِّنْهُ نَذِيرٌ مُّبِينٌ | Janganlah kamu mengadakan tuhan lain bersama Allah. Sesungguhnya aku adalah seorang pemberi peringatan yang jelas dari Allah untukmu. | TERVALIDASI |
| 51:52 (A′) | كَذَٰلِكَ مَآ أَتَى ٱلَّذِينَ مِن قَبْلِهِم مِّن رَّسُولٍ إِلَّا قَالُوا۟ سَاحِرٌ أَوْ مَجْنُونٌ | Demikianlah setiap kali seorang rasul datang kepada orang-orang sebelumnya, mereka pasti mengatakan, "(Dia itu adalah) penyihir atau orang gila." | TERVALIDASI |
| 51:58 (A′; ar-Razzaq) | إِنَّ ٱللَّهَ هُوَ ٱلرَّزَّاقُ ذُو ٱلْقُوَّةِ ٱلْمَتِينُ | Sesungguhnya Allahlah Maha Pemberi Rezeki yang mempunyai kekuatan lagi sangat kokoh. | TERVALIDASI |
| 51:59 (A′) | فَإِنَّ لِلَّذِينَ ظَلَمُوا۟ ذَنُوبًا مِّثْلَ ذَنُوبِ أَصْحَٰبِهِمْ فَلَا يَسْتَعْجِلُونِ | Sesungguhnya orang-orang yang zalim mendapatkan bagian (azab) seperti bagian teman-teman mereka (dahulu). Maka, janganlah mereka meminta kepada-Ku untuk menyegerakan(-nya). | TERVALIDASI |
| 51:60 (A′, penutup surah) | فَوَيْلٌ لِّلَّذِينَ كَفَرُوا۟ مِن يَوْمِهِمُ ٱلَّذِى يُوعَدُونَ | Celakalah orang-orang yang kufur pada hari yang telah dijanjikan kepada mereka (hari Kiamat). | TERVALIDASI |

Catatan teks: tatweel QS 51 hanya 1x, pada 51:12 (`يَسْـَٔلُونَ`). Ayat 51:12 Arab (Tanzil): `يَسْـَٔلُونَ أَيَّانَ يَوْمُ ٱلدِّينِ` — terjemahan 2019: "Mereka bertanya, 'Kapankah hari Pembalasan itu?'" (ikut terverifikasi dari PDF yang sama; bukan ayat jangkar segmen).

## 12. Daftar butir DRAF untuk validasi manusia

- **D-01 — Skema Farrin untuk QS 51 belum dibaca langsung.** Appendix A (hlm. 75–99 menurut Kabakci) perlu dibaca dari buku fisik/perpustakaan sebelum skema apa pun dilabeli "menurut Farrin". Sampai saat itu, QS 51 tidak boleh masuk prototipe dengan atribusi Farrin.
- **D-02 — Pilih skema acuan: SRA 2023 (cermin, 7 bagian, tanpa poros tunggal) vs AyahGuide (cincin 7 segmen, poros 24–46).** Keduanya tidak sama; batas 7–14, 15–19, 24–46, 47–51, 52–60 semuanya berbeda. Putuskan satu acuan sebelum membangun model.
- **D-03 — Bagian 15–19 tanpa pasangan (SRA).** Artikel SRA tidak memasangkan 15–19 pada level surah. Bila memakai skema SRA, jangan isi pasangan paksa; bila memakai skema AyahGuide, 15–19 masuk B (7–19) dan pasangannya B′ (50–58) — perlu diputuskan.
- **D-04 — Label C membingungkan di artikel SRA.** Tabel melabeli 20–23 sebagai B, pembahasan §8 memasangkannya dengan 47–51, sedangkan urutan aksial menempatkannya sebagai C. Perlu diputuskan pasangan 20–23 yang dipakai (47–51 menurut pembahasan) dan dicatat inkonsistensinya.
- **D-05 — Poros AyahGuide ganda (D 24–46 vs ayat 56).** Bila memakai skema AyahGuide, putuskan apakah pusatnya galeri sejarah (24–46) atau ayat 56 sebagai titik balik — keduanya diklaim di halaman yang sama.
- **D-06 — Al-Biqa'i pada 51:14→15 dan 51:23→24 — DITUTUP 2026-12-01** (dossier `ekstraksi-biqai-qs51.md`): 51:14→15 tanpa kalimat penghubung eksplisit (al-Biqa'i netral terhadap batas 14|15); 51:23→24 eksplisit dan panjang (kisah umat sebagai bukti yang disaksikan; azab Lut sesuai sumpah pembuka); kutipan 51:37, 51:47, 51:60 terverifikasi dari primer.
- **D-07 — Pasangan C↔C′ (24–37 ↔ 38–46) hanya didukung satu pasang kata (*musrifin* 34 ↔ *fasiqin* 46).** Perlu bukti korespondensi yang lebih kuat atau penurunan klaim pasangan ini.
- **D-08 — QuranCodex Atlas untuk QS 51 belum diperiksa per-surah.** Halaman Ring Composition tidak menyebut QS 51; Atlas (`qurancodex.com/en/atlas/munasebat`) belum dibuka untuk jembatan 50→51→52.
- **D-09 — Teks *al-Itqan* langsung belum dibuka; *Marasid al-Matali'* al-Suyuti belum diperiksa.** Sama seperti dossier sebelumnya.
- **D-10 — PDF Kemenag 2019 yang dipakai adalah salinan archive.org.** Isinya sudah dicocokkan dengan ciri redaksi 2019 (51:23, 51:50, 51:51 berbeda dari redaksi lama), tetapi cek akhir ke `quran.kemenag.go.id` / Pustaka Lajnah tetap disarankan bila tersedia akses langsung.

## 13. Sumber yang dipakai

**Farrin:** Kabakci 2018 (ulasan), https://dergipark.org.tr/en/download/article-file/548285 ; Gada 2017 (ulasan, via Academia), https://www.academia.edu/145430149/Raymond_Farrin_Structure_and_Quranic_Interpretation_A_Study_of_Symmetry_and_Coherence_in_Islam_s_Holy_text ; Tafsir.net ringkasan Farrin (Arab), https://tafsir.net/node/12067/printable/print ; IQSA, https://iqsaweb.org/tag/structure-and-quranic-interpretation-book/ ; Google Books Farrin ("Preview unavailable", http://books.google.co.id/books?id=io03ngEACAAJ&) ; Open Library OL28522386M ("currently unavailable"). **Tidak berhasil dibaca langsung:** teks buku Farrin 2014 (Appendix A QS 51).

**QuranCodex:** Ring Composition, https://www.qurancodex.com/en/arac/halka-kompozisyon (dibaca penuh; QS 51 tidak ada).

**Artikel SRA:** Asnawi dkk. 2023, teks lengkap via https://123dok.com/document/q5mg5kww-coherence-surah-al-dzariyat-perspective-semitic-rhetoric.html ; PDF jurnal via https://jurnal.arraniry.ac.id/index.php/almuashirah/article/download/16021/16021-47947-3-PB.pdf ; DOI 10.22373/jim.v20i1.16021 ; Garuda, https://garuda.kemdiktisaintek.go.id/author/view/507870?page=2.

**Pembanding modern:** AyahGuide, https://www.ayahguide.com/posts/adh-dhariyat (dibaca penuh) ; QuranArchitecture, https://quranarchitecture.com/en/structures/adh-dhariyat/ (dibaca penuh) ; Tafsir Lab, https://www.tafsirlab.com/en/sura/51 (cuplikan kerangka) ; Farahi, *Commentary on Surah al-Dhariyat* (Scribd, cuplikan), https://www.scribd.com/document/138360535/Surah-Al-Dhariyat.

**Al-Biqa'i:** *Nazm al-Durar* QS 51 (Rafed j. 7), http://lib.rafed.net/view.php?type=c_fbook&b_id=4710&page=267 (nomor halaman penampil; halaman cetak *maqsud* adalah 268 — koreksi 2026-12-01) ; Islamweb (j. 18, hlm. 444), https://www.islamweb.net/amp/ar/library/content/214/4643/سورة-الذاريات ; 51:37, http://quranpedia.net/tafsir/adh-dhariyat/37/al-biqai ; 51:47, https://quran-tafsir.net/moyassar-katheer-tantawy-beqaay-seddiq-jazaery-jalalen/sura51-aya47.html ; 51:60, https://quran-tafsir.net/montakhab-qattan-qotb-tantawy-beqaay-alusy-seddiq-jazaery/sura51-aya60.html ; mukadimah At-Tur (maqsud Tur merujuk Dhariyat), https://quran-tafsir.net/qotb-saady-katheer-beqaay-seddiq-jalalen/sura52-aya1.html.

**Al-Suyuti:** *Tanasuq al-Durar*, Shamela hlm. 133 (Dhariyat & Tur), https://shamela.ws/book/9992/137 dan https://shamela.ws/book/9992/136 ; hlm. 158 (Al-Fajr, menyebut awal Dhariyat sebagai sumpah atas isi Qaf), https://shamela.ws/book/9992/164.

**Teks & terjemahan:** Arab QS 51 dari berkas lokal Tanzil Uthmani v1.1 (`hidden_files/tanzil/quran-uthmani-txt2.txt`, 60 ayat, tatweel 1x pada 51:12) ; Terjemahan Kemenag 2019 dari PDF resmi LPMQ via archive.org, https://dn721608.ca.archive.org/0/items/2019-al-quran-dan-terjemahnya-edisi-2019/2019%20-%20Al-Qur%27an%20dan%20Terjemahnya.PDF (diunduh & diekstrak sesi ini; QS 51 pada hlm. 761–767 PDF). Pembeda redaksi lama: MyIslam https://myislam.org/id/surat-az-zariyat/ (tidak dipakai sebagai sumber; hanya dipakai untuk membuktikan perbedaan redaksi).

**Sinyal tambahan di luar daftar sumber tugas (dicatat, tidak dihitung sebagai validasi):** Ibn 'Ashur, *Al-Tahrir wa al-Tanwir*, pada 51:60 (via quran-tafsir.net): "وفي قوله: {من يومهم الذي يوعدون} مع قوله في أول السورة {إن ما توعدون لصادق} ردّ العجز على الصدر" — menyebut eksplisit *radd al-'ajuz 'ala al-sadr* antara 51:60 dan 51:5. Memperkuat pasangan awal–akhir, tetapi Ibn 'Ashur bukan sumber yang diminta tugas, jadi tidak mengubah status DRAF.

## Prinsip penutup
Sama seperti dossier korpus — setiap klaim ada sumbernya; AI membantu, bukan menggantikan mufasir. Yang belum diputuskan dicatat sebagai belum diputuskan; yang belum diperiksa berlabel DRAF. Pemetaan cincin QS 51 tetap hipotesis internal lab sampai D-01–D-10 di atas ditutup satu per satu, terutama pembacaan langsung Appendix A Farrin.
