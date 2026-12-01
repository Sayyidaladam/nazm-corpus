# Dossier Validasi Geometri — Komposisi Cincin Surah Qaf (QS 50)

Disusun oleh tim riset Muse, 2026-11-30. Bahasa Indonesia. Standar sama seperti dossier korpus Al-Baqarah (standar-korpus.md) dan dossier geometri Yusuf–Al-Mulk.

## 1. Ringkasan status

| Skema yang dinilai | Pemetaan cincin (rentang + tema + pasangan cermin) | Teks ayat jangkar |
|---|---|---|
| Farrin 2014, Appendix A (QS 50) | **Skema tidak terbaca — 0 segmen dapat dinilai** | — |
| Heavenly Order / Bayyinah — cincin MAKRO (Part 1) | **0 TERVALIDASI, 16 DRAF** (15 pasangan + poros) | — |
| Heavenly Order / Bayyinah — cincin MIKRO (Part 2) | **0 TERVALIDASI, 25 DRAF** (21 pasangan + poros + 3 alternatif) | — |
| **Total pemetaan** | **0 TERVALIDASI, 41 DRAF** | **Arab Tanzil: 16/16 TERVALIDASI; Terjemahan Kemenag 2019: 16/16 TERVALIDASI** |

Artinya: yang terverifikasi adalah **teks ayat jangkar**, bukan **pemetaan cincinnya**. Tidak ada satu pun dari 41 unit DRAF yang naik menjadi TERVALIDASI sebagai pemetaan dari Farrin 2014, QuranCodex, al-Biqa'i, atau al-Suyuti.

**Tidak ada model QS 50 di prototipe yang dinilai di sini.** Pencarian "qaf" pada berkas-berkas goal (`workspace/goals/qur-an-corpus-lab/`) kosong — dossier ini adalah validasi awal atas skema-skema kandidat, bukan penilaian atas model prototipe yang sudah ada. Prototipe Geometri saat ini (berdasarkan dossier-dossier sebelumnya) memuat Fatihah, Ayat Kursi, Al-Baqarah, Yusuf, Al-Mulk, Al-Kahf, An-Nur, Al-Mu'minun, dan Al-Qasas; QS 50 belum masuk.

**Sumber terkuat yang ditemukan:**
1. **Pasangan A↔A' (Al-Qur'an 50:1 ↔ 50:45) — dukungan tiga saksi independen, tetap DRAF sebagai pemetaan.** Heavenly Order makro: sumpah demi Al-Qur'an di awal dijawab perintah "peringatkanlah dengan Al-Qur'an" di akhir. TafsirLab (data kata yang dapat dihitung): akar q-r-ʾ muncul di 50:1 (*wa'l-Qurʾāni'l-majīd*) dan kembali di 50:45 (*fa-dhakkir bi'l-Qurʾān*). Al-Suyuti, *Marāṣid al-Maṭāliʿ* (terjemahan Yaqeen, dibaca langsung): Qaf "dimulai dengan menyebut kebangkitan (50:3), dan diakhiri dengan itu pula (50:44)" — bingkai awal–akhir yang sama, lewat tema kebangkitan. Ketiganya mendukung bingkai awal–akhir secara tematik, tetapi tidak satu pun menuliskan pasangan blok A↔A' sebagai segmen cincin dengan batas yang sama.
2. **Poros makro 50:28–29 ("Janganlah bertengkar di hadapan-Ku…") — dukungan tekstual eksplisit dari Heavenly Order Part 1, tetap DRAF.** Part 1 secara harfiah menulis: "The entire *sūrah* centers on Allah ﷻ declaring on the Day of Judgment, 'Do not dispute before Me…'" — tetapi sumber mikro dari penulis yang sama (Part 2) justru menempatkan pusat yang berbeda (V = ringkasan "Hari Kemunculan"), sehingga poros belum dapat dikunci.
3. **Maqsud surah menurut al-Biqa'i (dikutip quranmaqasid.com, dibaca langsung pada halaman 50:2):** "مقصودها: تصديق النبي ﷺ في الرسالة، التي معظمها الإنذار بيوم الخروج…" — maksud surah: membenarkan Nabi ﷺ dalam risalah, yang sebagian besarnya adalah peringatan tentang Hari Keluar (kebangkitan). Ini mendukung tema pusat (kebangkitan/peringatan), bukan skema cincin.

**Yang masih belum terverifikasi:** skema ring Farrin Appendix A untuk QS 50 secara keseluruhan (isi hlm. 75–99 tidak dapat dibaca dari sumber terbuka — lihat §4); seluruh rentang ayat diagram Heavenly Order makro dan mikro (rentang hanya ada di dalam gambar diagram, yang tidak terbaca sebagai teks — lihat §6–§7); poros surah (28–29 makro vs ringkasan Hari Kemunculan mikro — konflik internal satu sumber); pembahasan cincin QS 50 oleh QuranCodex (tidak ditemukan sama sekali — lihat §5); teks *Nazm al-Durar* langsung untuk QS 50 (baru kutipan maqsud lewat situs sekunder); dan *Tanasuq al-Durar* al-Suyuti untuk struktur internal QS 50 (tidak ditemukan — lihat §9).

## 2. Standar dan metode

- **Teks Arab Utsmani:** Tanzil Project, *Tanzil Quran Text (Uthmani, Version 1.1)*, CC BY 3.0 — berkas lokal `hidden_files/tanzil/quran-uthmani-txt2.txt`. Verifikasi programatik sesi ini: berkas berisi 6.266 baris, terdiri atas blok header hak cipta Tanzil (30 baris) + 6.236 kunci surah|ayat unik tanpa duplikat; QS 50 lengkap 45/45 ayat, nomor ayat 1–45 berurutan, tatweel 0. Basmalah di awal 50:1 adalah awalan format berkas Tanzil (seperti pada surah-surah lain) dan dicopot saat mengutip ayat, seperti pada dossier-dossier sebelumnya. Tanda ۞ di awal 50:27 adalah penanda bagian (rubu') dalam teks Tanzil, bukan kata ayat — dipertahankan dalam kutipan dengan catatan ini. Jangan normalisasi encoding (tatweel, dagger alif) dan jangan salin ortografi yang disederhanakan ke kolom Arab.
- **Terjemahan Indonesia:** Bimas Islam Kemenag, *Al-Qur'an dan Terjemahannya: Edisi Penyempurnaan 2019* (LPMQ) — dibaca langsung dari situs resmi Bimas Islam, `bimasislam.kemenag.go.id/al-quran/qaf` (seluruh 45 ayat terbaca). Situs `quran.kemenag.go.id` sendiri dibuka tetapi hanya menghasilkan 4 baris (aplikasi JS, tidak terrender sebagai teks), sehingga Bimas — domain resmi Kemenag yang sama — menjadi sumber terjemahan. **Teks Arab Bimas TIDAK dipakai** sebagai sumber Arab: Bimas memakai ortografi imla'i yang disederhanakan (mis. `قۤ ۗوَالْقُرْاٰنِ الْمَجِيْدِ`), bukan rasm Uthmani Tanzil.
- **Yang sengaja TIDAK dipakai untuk terjemahan:** MyIslam dan Quran.com API (redaksi lama — terbukti berbeda, lihat §11.2). Contoh: 50:2 Bimas "(Mereka menolaknya,) bahkan mereka heran…" vs MyIslam "(Mereka tidak menerimanya) bahkan mereka tercengang…"; 50:3 Bimas "Apakah setelah kami mati dan sudah menjadi tanah (akan dikembalikan)? Itu adalah pengembalian yang sangat jauh." vs MyIslam "Apakah apabila kami telah mati dan sudah menjadi tanah (akan kembali lagi)? Itu adalah suatu pengembalian yang tidak mungkin." Situs muslimkita.id juga tidak dipakai (menyatakan sendiri sumber terjemahannya "via Quran.com API").
- **Penomoran:** Mushaf Madinah, riwayat Hafs 'an 'Asim. QS 50: Makkiyah, 45 ayat, Juz 26, hlm. 518–520.
- **Dua lapis status dipisahkan:** (i) *Teks ayat* — apakah Arab dan terjemahan ayat jangkar terverifikasi; (ii) *Pemetaan* — apakah rentang + tema + pasangan cermin segmen itu didukung sumber spesifik yang bisa diperiksa. Sebuah segmen baru TERVALIDASI sebagai pemetaan bila sumber spesifik mendukung ketiganya. Dukungan tematik parsial saja = DRAF.
- **Aturan:** jangan mengarang nomor halaman, bab, atau kutipan. Yang tidak bisa dibaca langsung ditulis DRAF / TIDAK TERVERIFIKASI. Jangan isi dari tafsir lain (Hamka, Quraish Shihab, Kemenag tafsir). Jangan klaim pola yang diduga sebagai bukti. Al-Biqa'i tidak pernah memakai bahasa "poros/cincin/cermin"; ia memakai *munasabah* antar ayat berurutan dan *maqsud* surah. Dukungan darinya selalu berarti dukungan tematik/retoris dalam bahasanya sendiri, bukan pengesahan struktur cincin. Heavenly Order bukan Farrin dan bukan sumber klasik — ia adalah riset penulis blog yang merujuk Nouman Ali Khan (Bayyinah TV); dukungannya dicatat apa adanya sebagai hipotesis sekunder.
- **Catatan ekstraksi:** tanda kutip pembuka/penutup pada beberapa ayat Bimas tidak terbaca utuh pada ekstraksi halaman; redaksi kata-kata terverifikasi, tanda baca kutip tidak ditegaskan. Pada 50:19 ekstraksi Bimas tampak menggabungkan kata ("sakratulmautdengan") — ayat itu bukan ayat jangkar dan tidak dikutip di sini.

## 3. Skema kandidat yang ditemukan

| Sumber | Bentuk skema | Jumlah segmen | Status |
|---|---|---|---|
| Farrin 2014, Appendix A (hlm. 75–99) | Ringkasan struktural QS 50 — **isi tidak terbaca** | tidak diketahui | TIDAK TERVERIFIKASI (§4) |
| Farrin 2014, Bab 6 "The Central Group" (hlm. 59–69) | Kelompok pusat QS 50–56; tema: Kebangkitan, Penghakiman, Surga, Neraka | 7 surah, bukan segmen QS 50 | Terverifikasi sebagai klaim kelompok (§4) |
| Heavenly Order Part 1 (makro) | Satu cincin penuh: pasangan A–O + poros 50:28–29 | 15 pasangan + poros = 16 unit | Semua DRAF (§6) |
| Heavenly Order Part 2 (mikro) | Cincin-cincin kecil per perikop: pasangan A–U + poros V; alternatif W/X/Y untuk 17–29 | 21 pasangan + poros + 3 alternatif = 25 unit | Semua DRAF (§7) |
| QuranCodex (halaman Ring Composition + Atlas) | — tidak ada pembahasan cincin QS 50 | — | TIDAK DITEMUKAN (§5) |
| Islahi (Monthly Renaissance) | 7 bagian **linear** (bukan cincin): 1–5, 6–11, 12–14, 15–18, 19–35, 36–37, 38–45 | 7 bagian | Pembanding (§10) |
| TafsirLab | 10 blok (I–X) + "tiga cincin" berupa pengulangan kata yang dapat dihitung | 10 blok | Pembanding (§10) |
| QuranArchitecture | 4 gerakan (1–15, 16–29, 30–35, 36–45) + sub-gerakan; bacaan linear | 4 gerakan | Pembanding (§10) |

Tidak ada satu pun sumber yang mengusulkan skema 7 segmen A-B-C-D-C'-B'-A' untuk QS 50. Skema asli yang ditemukan adalah cincin banyak-pasangan Heavenly Order (makro 15 pasangan, mikro 21 pasangan), bukan 7 segmen. Karena itu dossier ini **tidak** mengarang skema 7 segmen untuk QS 50; yang dinilai adalah skema-skema asli sebagaimana ditemukan.

## 4. Farrin (2014) — QS 50 ada di Appendix A, tetapi skemanya tidak terbaca

**Yang terverifikasi:**
- Ulasan Kabakci (Hitit Üniversitesi, 2018) — **dibaca penuh sesi ini**: "Appendix A consists of structural summaries of the suras 2, 3, 12, 13, 50, 51, 52, 53 and 56 (75–99)." Dan: "In the final chapter, The Central Group, seven medium-length suras in the middle of the Qur'an (Q 50-56) are analyzed. According to Farrin, the group has a universal theme: Resurrection, Judgment, the Garden and the Fire (p. 59). … Farrin links these seven suras with the verse Q 15:87: 'We have brought you seven of the mathani [doubled ones] and the Glorious Qur'an.' The author argues that this 'seven' of the mathani is a reference to the 'seven central chapters', that is, Q 50-56 (p. 59)."
- Resensi Nicolai Sinai (*Journal of Qur'anic Studies* 19, 2017) — dibaca lewat cuplikan pencarian: Farrin "attempting to show that in fact the entire Qur'an exhibits a concentric structure that is pivoted on Q 50–56 (on which see pp. 59–69)"; "the whole Qur'an … pivoted on Q 50–56".
- Wawancara Alukah dengan Farrin — dibaca lewat cuplikan pencarian: "the Qur'an as a whole has a concentric form, emphasizing Judgment Day and the Hereafter in the center: 1 Prayer … 2–49 Longer suras … 50–56 Medium-length suras dealing with Judgment Day and the Hereafter … 57–112 Shorter suras … 113–114 Prayers of Refuge. And in the very center of the Qur'an (Suras 54–55), we find emphasis on God's two fundamental attributes, awesomeness and mercy."
- QuranCodex (halaman Ring Composition) mengonfirmasi peran yang sama: "surahs 50-56 (especially 54 and 55) at the centre" dalam cincin seluruh Qur'an menurut Farrin (hlm. 48–69).

**Yang TIDAK terverifikasi — skema ring QS 50 itu sendiri:**
- Tidak ditemukan satu pun kutipan sekunder yang menuliskan pembagian segmen, rentang ayat, atau poros Appendix A untuk QS 50. Pencarian dengan berbagai frasa ("Farrin Qaf structural summary", "Farrin Q 50 center 28 29") hanya mengembalikan ulasan Kabakci, resensi Sinai, dan materi umum — tanpa isi skema.
- Upaya akses teks penuh buku: berkas PDF di c3.abop.org.br **gagal dibuka** (kesalahan worker lokal, tanpa status HTTP sumber; sesuai instruksi, permintaan itu tidak diulang, termasuk lewat jalur lain). Scribd (dokumen 733675437) tidak dibuka dalam sesi ini — pratinjau Scribd hampir pasti tidak mencapai hlm. 75–99. Google Books: "Preview unavailable" menurut dossier sebelumnya, tidak diverifikasi ulang sesi ini. Academia.edu (unggahan buku) tidak dibuka — memerlukan login.
- Artikel-artikel Farrin yang terlacak tidak membahas QS 50: "Surat al-Baqara: A Structural Analysis" (2010), "Surat al-Nisa and the Centrality of Justice" (2016), "Concentric Symmetry in the Qur'an: Suras al-Fatiha, al-Rahman, and al-Nas". Buku barunya, *The Early Qur'an in Mecca* (Cambridge, 2026), memiliki Appendix A "Thematic Summaries" (hlm. 247–266) yang mungkin mencakup Qaf — buku berbeda, berbayar, tidak dikonsultasikan sesi ini.

**Kesimpulan Farrin:** keberadaan ringkasan struktural QS 50 di Appendix A (hlm. 75–99) **terverifikasi dari dua saksi sekunder** (Kabakci; daftar isi yang sama dikutip di Academia), dan peran QS 50–56 sebagai kelompok pusat **terverifikasi**. Tetapi isi skema — segmen, rentang, poros — **TIDAK TERVERIFIKASI**. Status ini tidak boleh diisi dari Heavenly Order atau dari dugaan. Jalan keluar: buku fisik / perpustakaan / akses institusional ke Farrin 2014 hlm. 59–69 dan 75–99 (lihat D-01).

## 5. QuranCodex — tidak ditemukan pembahasan cincin QS 50

- **Halaman Ring Composition** (`qurancodex.com/en/arac/halka-kompozisyon`) — **dibaca penuh sesi ini.** Yang dibahas: Al-Fatihah (A-B-C-D-C'-B'-A'), Ayat Kursi, cincin Al-Mu'minun 23:1–11 (atribusi Farrin), pasangan Ar-Rahman 55 ↔ Al-Waqi'ah 56, sepuluh surah terakhir (105–114), dan cincin seluruh Qur'an menurut Farrin (QS 2–49 ↔ 57–112, pusat 50–56). **QS 50 tidak pernah dibahas sebagai cincin tersendiri.** Satu-satunya penyebutan QS 50–56 adalah sebagai kelompok pusat dalam skema seluruh Qur'an (lihat §4).
- **Atlas of Surah Coherence** (`qurancodex.com/en/atlas/munasebat`) — **dibaca penuh sesi ini.** Dari 16 jembatan antar-surah yang ditampilkan, tidak ada jembatan 49↔50 maupun 50↔51 (yang ada antara lain 55↔56, 56↔57, 67↔68). Tidak ada "jangkar" internal QS 50.
- **Daftar pustaka QuranCodex** hanya mencatat Farrin 2014 sebagai referensi umum analisis cincin.

**Kesimpulan QuranCodex:** bukan sumber untuk pemetaan QS 50. Statusnya sama seperti pada dossier Yusuf–Al-Mulk untuk QS 67: tidak ditemukan.

## 6. Heavenly Order — cincin MAKRO (Part 1): 0 TERVALIDASI, 16 DRAF

Sumber: Heavenly Order (Substack), "Sūrat Qāf (Part 1)", 2022-04-15 — **dibaca penuh sesi ini**. Klaim: "When analyzed on a macro-level, it appears that the entire *sūrah* forms a single ring structure" — dengan diagram gambar. Teks artikel memberi 15 paragraf pasangan + 1 paragraf poros, **tanpa nomor ayat**; nomor ayat hanya ada di dalam gambar diagram. Gambar diagram (2608×1146) dibuka lewat `browser.open` tetapi hanya menghasilkan penanda gambar `[Image 0]` tanpa teks OCR — **rentang ayat dari diagram TIDAK terbaca**.

Reel Instagram Heavenly Order "Part 1 of 3: The outer rings, A to E" (Okt 2026, dibaca lewat ringkasan pencarian) memberi jangkar ayat untuk A–E: sisi awal ayat 1, 2, 2–3, 3, 4; sisi akhir ayat 44, 44, 45, 45. Reel "Part 2 of 3: The middle rings, F to K" (dibaca lewat ringkasan pencarian) memberi tema F–K tanpa nomor ayat.

Tabel di bawah merekonstruksi pasangan dari urutan paragraf teks Part 1 + tema reel. **Kolom rentang adalah rekonstruksi dari isi teks (kata/frasa yang dikutip), BUKAN nomor ayat yang tertulis di sumber** — kecuali A–E yang jangkarnya didukung ringkasan reel. Semua unit berstatus DRAF sampai diagram dibaca langsung oleh manusia.

| Pasangan | Rentang (rekonstruksi — DRAF) | Tema / pasangan cermin yang diklaim | Status |
|---|---|---|---|
| A ↔ A' | 50:1 ↔ 50:45 | Sumpah demi Al-Qur'an yang mulia ↔ perintah "peringatkanlah dengan Al-Qur'an" bagi yang takut ancaman | **DRAF** (dukungan terkuat, §1) |
| B ↔ B' | 50:2 ↔ 50:45 | Pemberi peringatan dari kalangan mereka sendiri ↔ Nabi bukan pemaksa (*jabbār*) atas mereka | **DRAF** |
| C ↔ C' | 50:2–3 ↔ 50:45 | Ejekan/ucapan kaum kafir ↔ "Kami lebih mengetahui apa yang mereka katakan" | **DRAF** |
| D ↔ D' | 50:3 ↔ 50:44 | Kebangkitan disebut "pengembalian yang jauh" (*rajʿun baʿīd*) ↔ pengumpulan itu "mudah bagi Kami" (*ḥashrun ʿalaynā yasīr*) | **DRAF** |
| E ↔ E' | 50:4 ↔ 50:44 | Bumi "memakan" (mengurangi) tubuh mereka ↔ bumi "terbelah" mengeluarkan mereka | **DRAF** |
| F ↔ F' | 50:4 ↔ 50:43 | Kitab yang terpelihara (*kitābun ḥafīẓ*) ↔ Yang menghidupkan dan mematikan akan membangkitkan dan menghisab | **DRAF** — sisi kanan (43) padanan isi, bukan nomor tertulis |
| G ↔ G' | 50:5 ↔ 50:42 | Mendustakan "kebenaran" (*al-ḥaqq*) ↔ dibangkitkan oleh tiupan sangkakala "dengan sebenar-benarnya" (*bi'l-ḥaqq*) | **DRAF** — sisi kanan (42) padanan isi |
| H ↔ H' | 50:6–11 ↔ 50:39–40 | Tanda penciptaan langit, bumi, hujan yang menghidupkan negeri mati ↔ bertasbih memuji Tuhan sebelum terbit/terbenam matahari | **DRAF** |
| I ↔ I' | 50:12–14 ↔ 50:39 | Umat-umat terdahulu mendustakan rasul ↔ Nabi diperintah bersabar seperti para nabi sebelumnya | **DRAF** — sisi kanan (39) padanan isi |
| J ↔ J' | 50:15 ↔ 50:38 | "Apakah Kami letih dengan penciptaan pertama?" (*afaʿayīnā*) ↔ "Kami tidak merasa letih sedikit pun" (*mā massanā min lughūb*) | **DRAF** |
| K ↔ K' | 50:16 ↔ 50:38 | Allah menciptakan manusia ↔ Allah menciptakan langit dan bumi | **DRAF** — sisi kanan berbagi ayat 38 dengan J' (catat) |
| L ↔ L' | 50:17–18 ↔ 50:37 | Malaikat pencatat mendengar/mengawasi ucapan ↔ orang yang "menggunakan pendengarannya dan dia menyaksikan" mendapat peringatan | **DRAF** — sisi kanan (37) padanan isi |
| M ↔ M' | 50:36 ↔ 50:22 | Generasi terdahulu yang lebih perkasa pun binasa ↔ "Sungguh, kamu dahulu benar-benar lalai tentang (peristiwa) ini" | **DRAF** — sisi kanan (22) padanan isi |
| N ↔ N' | 50:24–30 ↔ 50:31–35 | Neraka: "dilemparkan", azab keras, "adakah tambahan lagi?" (*mazīd*) ↔ Surga: "didekatkan", masuk dengan damai, "pada Kami masih ada lagi tambahan" (*mazīd*) | **DRAF** |
| O ↔ O' | 50:23, 27 ↔ 50:30 | Apa yang dikatakan *qarīn* (pendamping) ↔ apa yang dikatakan Neraka | **DRAF** — rentang kiri (23/27) padanan isi |
| **POROS** | **50:28–29** | "Janganlah bertengkar di hadapan-Ku dan sungguh, dahulu Aku telah memberikan ancaman kepadamu. Keputusan-Ku tidak dapat diubah dan Aku (sama sekali) tidak menzalimi hamba-hamba-Ku." — seluruh surah "berpusat" pada firman ini (teks Part 1 eksplisit) | **DRAF (dukungan terkuat)** — satu sumber sekunder; sumber mikro yang sama mengusulkan pusat berbeda (§7) |

**Catatan atas makro:**
- Urutan huruf L–O direkonstruksi dari urutan paragraf teks Part 1; label huruf untuk L–O tidak tertulis dalam teks (teks tidak memberi label huruf sama sekali — label A–K berasal dari reel Instagram). Diagram gambarlah yang memegang label dan rentang resmi; keduanya belum terbaca.
- J' dan K' sama-sama menunjuk 50:38 (tidak letih ↔ penciptaan langit-bumi) — ini berasal dari isi teks Part 1 sendiri, bukan dari diagram; diagram mungkin membedakannya.
- Pasangan N menempatkan 50:30 (Neraka bertanya) di sisi kiri dan 50:31–35 (Surga) di sisi kanan — tetapi 50:30 juga dipakai O' (ucapan Neraka). Tumpang tindih ini berasal dari rekonstruksi teks; diagram mungkin memotong berbeda.

## 7. Heavenly Order — cincin MIKRO (Part 2): 0 TERVALIDASI, 25 DRAF

Sumber: Heavenly Order (Substack), "Sūrat Qāf (Part 2)", 2022-04-22 — **dibaca penuh sesi ini**. Klaim: "there are mini-structures within shorter passages of the *sūrah*" — cincin-cincin kecil per perikop, dengan pasangan A–V dan poros V, plus usulan alternatif W/X/Y untuk ayat 17–29. Catatan kaki: "Ali Khan, Nouman. 'Heavenly Order – Lesson 14_ Title_ Structural Coherence of Surah Qaf' Bayyinah TV". Seperti Part 1, **nomor ayat hanya ada di dalam gambar-gambar diagram** (5 gambar), yang tidak terbaca sebagai teks. Tabel di bawah merekonstruksi rentang dari isi teks yang dikutip; semua DRAF.

**Peringatan penting:** huruf-huruf mikro **tidak sama** dengan huruf-huruf makro. Mikro A/A' = 50:1 ↔ 50:4 (sumpah Qur'an ↔ kitab terpelihara), sedangkan makro A/A' = 50:1 ↔ 50:45. Kedua analisis berasal dari penulis/sumber yang sama (Heavenly Order setelah Nouman Ali Khan) tetapi memakai skema huruf yang berbeda untuk pasangan yang berbeda. Jangan dicampur.

| Pasangan | Rentang (rekonstruksi dari isi teks — DRAF) | Tema / pasangan cermin yang diklaim |
|---|---|---|
| A ↔ A' | 50:1 ↔ 50:4 | Sumpah demi Qur'an yang mulia, kitab yang terpelihara sepanjang masa ↔ "kitab yang terpelihara" (*kitābun ḥafīẓ*) di sisi Allah |
| B ↔ B' | 50:2 ↔ 50:4 | Pemberi peringatan "dari kalangan mereka" (*min-hum*) ↔ Allah mengetahui apa yang bumi ambil "dari mereka" (*min-hum*) |
| C ↔ C' | 50:2 ↔ 50:3 | "Ini sesuatu yang mengherankan" (*hādhā*) ↔ "itu pengembalian yang jauh" (*dhālika*); menolak masa kini dan masa depan |
| D ↔ D' | 50:5 ↔ 50:12–14 | Mereka "mendustakan" (*kadhdhabū*) ↔ umat terdahulu "mendustakan" (*kadhdhabat/kadhdhaba*) para rasul |
| E ↔ E' | 50:5 ↔ 50:14 | "Kebenaran" (*al-ḥaqq*) didustakan ↔ ancaman "benar-benar" (*ḥaqqa*) terlaksana atas mereka |
| F ↔ F' | 50:5 ↔ 50:15 | Keadaan "kacau" (*amrin marīj*) ↔ penolakan "ciptaan pertama" sebagai sebab kebingungan mereka |
| G ↔ G' | 50:6–11 ↔ 50:15 | Ciptaan langit/bumi/tumbuhan sebagai bukti ↔ kebingungan tentang "ciptaan baru" (kebangkitan) |
| H ↔ H' | 50:16 ↔ 50:18 | Allah mengetahui bisikan jiwa ↔ pengawas (*raqīb*) yang mencatat setiap kata |
| I ↔ I' | 50:16 ↔ 50:17 | Allah "lebih dekat daripada urat leher" ↔ dua penerima duduk di kanan dan kiri |
| J ↔ J' | 50:19 ↔ 50:21 | Sakaratulmaut datang ↔ setiap jiwa "akan datang" menghadap Allah |
| K ↔ K' | 50:19 ↔ 50:22 | Manusia berusaha "menghindari" maut ↔ diberitahu ia "lalai", lalu tabir disingkap dan ia melihat dengan jelas |
| L ↔ L' | 50:23 ↔ 50:27 | *Qarīn* malaikat (pendamping) ↔ *qarīn* setan (pendamping) |
| M ↔ M' | 50:24 ↔ 50:26 | Dua kali perintah "lemparkanlah" (*alqiyā*) ke Neraka |
| N ↔ N' | 50:28 ↔ 50:29 | Jangan bertengkar "di hadapan-Ku" (*ladayya*) ↔ firman tidak diubah "di sisi-Ku" (*ladayya*) |
| O ↔ O' | 50:28 ↔ 50:29 | Peringatan sudah disampaikan semasa hidup ↔ penghakiman tidak zalim pada Hari Kebangkitan |
| P ↔ P' | 50:30 ↔ 50:35 | Neraka meminta "tambahan" (*mazīd*) ↔ penghuni Surga mendapat "tambahan" (*mazīd*) |
| Q ↔ Q' | 50:31 ↔ 50:34 | Surga "didekatkan" kepada orang bertakwa ↔ "masuklah dengan damai" |
| R ↔ R' | 50:32 ↔ 50:33 | Hamba yang "kembali" (*awwāb*) ↔ hati yang "kembali" bertobat (*qalbin munīb*); akar yang sama |
| S ↔ S' | rentang TIDAK TERVERIFIKASI | Pameran kuasa Allah yang membinasakan sebagai peringatan bagi yang merenungkan reruntuhan umat terdahulu |
| T ↔ T' | 50:37 ↔ 50:45 | Ayat-ayat sebagai "peringatan" (*dhikrā*) ↔ Al-Qur'an sebagai sarana "memberi peringatan" (*dhakkir*) |
| U ↔ U' | 50:38–39 ↔ 50:45 | Penciptaan langit-bumi dan kebangkitan mudah bagi Allah; Nabi bersabar atas "apa yang mereka katakan" (*mā yaqūlūn*) ↔ Allah Maha Mengetahui "apa yang mereka katakan" (*mā yaqūlūn*) |
| **V (POROS mikro)** | **kandidat 50:42–44 (dugaan lab, bukan klaim sumber)** | "Ringkasan Hari Kemunculan (*Day of Emergence*): Allah memberi hidup, mematikan, lalu mengumpulkan kepada-Nya di tempat tujuan yang ditetapkan." Nomor ayat tidak tertulis dalam teks; isi parafrasa mengarah ke 50:42–44 — **jangan dikunci sebelum diagram dibaca** |
| W ↔ W' (alternatif untuk 17–29) | 50:18 ↔ 50:29 | Tidak satu kata pun luput dari pencatatan ↔ firman tidak akan diubah |
| X ↔ X' (alternatif untuk 17–29) | 50:19, 22 ↔ 50:28 | Peringatan tentang maut dan kelalaian; tabir disingkap ↔ tidak ada yang dapat membantah di hadapan Allah karena peringatan sudah datang sebelum maut |
| Y ↔ Y' (alternatif untuk 17–29) | 50:23 ↔ 50:27 | Dua pernyataan *qarīn*: satu menganjurkan ke Neraka, satu masuk Neraka sendiri |

**Catatan atas mikro:** S/S' adalah satu-satunya pasangan yang rentangnya tidak dapat direkonstruksi sama sekali dari teks. Poros mikro (V) **berbeda** dari poros makro (28–29): mikro menempatkan pusat pada ringkasan Hari Kemunculan, makro pada firman "jangan bertengkar". Konflik ini (D-02) harus diputuskan sebelum model apa pun dikunci. Usulan alternatif W/X/Y menunjukkan penulis sendiri mengakui ada lebih dari satu pemotongan yang mungkin untuk 17–29.

## 8. Al-Biqa'i — maqsud terverifikasi lewat kutipan sekunder; bukan skema cincin

**Yang terverifikasi (dibaca langsung):** halaman 50:2 quranmaqasid.com — **dibuka dan dibaca penuh sesi ini** — mengutip al-Biqa'i:

> ومقصودها: تصديق النبي - صلى الله عليه وسلم - في الرسالة، التي معظمها الإنذار بيوم الخروج بالدلالة على ذلك، بعد الآيات المسموعة الغنية بإعجازنا عن تأييد الآيات المربية، الدالة قطعا على الإحاطة بجميع صفات الكمال.

Terjemahan: "Maksud surah ini: membenarkan Nabi ﷺ dalam risalah, yang sebagian besarnya adalah peringatan tentang Hari Keluar (kebangkitan), dengan ditunjukkan oleh hal itu, setelah ayat-ayat yang didengar — yang dengan kemukjizatannya mencukupi kami dari penguatan ayat-ayat yang mendidik — yang menunjukkan secara pasti atas meliputi-Nya segala sifat kesempurnaan."

Kutipan yang sama muncul konsisten pada halaman 50:11, 50:13, dan 50:14 (dibaca lewat cuplikan pencarian). Halaman-halaman itu juga mengutip al-Tabataba'i: "وبالجملة مصب الكلام في السورة هو المعاد" — "secara keseluruhan, muara pembicaraan surah ini adalah hari kembali (akhirat)".

**Batasan:** ini adalah **kutipan sekunder** (situs quranmaqasid.com, berlabel "Beta") — teks *Nazm al-Durar* langsung untuk QS 50 **tidak dibuka** sesi ini (Rafed/Shamela/altafsir tidak ditemukan untuk QS 50; pencarian "Biqa'i Nazm al-Durar Qaf 50:1 50:45" tidak mengembalikan teks tafsirnya). Tidak ditemukan pembahasan al-Biqa'i tentang kaitan awal–akhir QS 50 (mis. 50:1 ↔ 50:45) atau tentang poros 50:28–29. Maqsud di atas mendukung **tema pusat** surah (pembenaran risalah + peringatan Hari Kebangkitan) — sejalan dengan poros makro Heavenly Order secara tematik — tetapi al-Biqa'i tidak pernah mengesahkan struktur cincin. Status: dukungan tematik, bukan validasi pemetaan.

## 9. Al-Suyuti — bingkai awal–akhir terverifikasi (*Marāṣid al-Maṭāliʿ*); struktur internal tidak ditemukan

**Yang terverifikasi (dibaca langsung):** Yaqeen Institute, "Imam al-Suyūṭī and Symmetry in the Qur'an" — terjemahan *Marāṣid al-Maṭāliʿ fī Tanāsub al-Maqāṭiʿ wal-Maṭāliʿ* (berdasarkan cetakan PDF 1426H) — **dibaca penuh bagian Qaf sesi ini**:

> ### Qāf
> It begins by mentioning resurrection (50:3), and concludes with that as well. (50:44)

"Surah ini dimulai dengan menyebut kebangkitan (50:3), dan diakhiri dengan itu pula (50:44)." Pendahuluan artikel menjelaskan bahwa al-Suyuti menulis risalah ini untuk menunjukkan "kesesuaian antara pembuka dan penutup setiap surah" (*the correspondence of chapters' endings and beginnings*), berdasarkan *al-Itqan* dan *Asrār al-Tanzīl*.

Ini adalah dukungan klasik yang paling spesifik untuk **bingkai awal–akhir QS 50** — dengan nomor ayat eksplisit (3 ↔ 44) — dan sejalan dengan pasangan makro D↔D' Heavenly Order (50:3 "pengembalian yang jauh" ↔ 50:44 "pengumpulan yang mudah"). Namun al-Suyuti hanya membahas **awal–akhir**, bukan segmen-segmen tengah atau poros; dukungannya bersifat tematik (bukan pengesahan cincin), sehingga pasangan D↔D' tetap DRAF.

**Yang tidak ditemukan:** pembahasan *Tanasuq al-Durar* tentang struktur internal QS 50 atau penempatannya (pencarian tidak mengembalikan teks yang relevan — hanya kronologi urutan turun dan *Marāṣid* di atas). Teks *al-Itqan* langsung tentang munasabah belum dibuka (sama seperti pada dossier Yusuf–Al-Mulk — baru dari syarah sekunder).

## 10. Pembanding yang benar-benar terbaca (bukan Farrin/QuranCodex)

### 10.1 Islahi — 7 bagian linear (Monthly Renaissance)
Monthly Renaissance, "With Sūrah Qāf begins the sixth group of the Qur'ān" — **dibaca penuh sesi ini**. Islahi membagi QS 50 menjadi **tujuh bagian** (bukan cincin, tanpa pasangan cermin dan tanpa poros):

| Bagian | Rentang | Tema (Islahi) |
|---|---|---|
| 1 | 50:1–5 | Keagungan Al-Qur'an sebagai saksi; penolakan kaum kafir karena sombong; kebingungan mereka; kitab catatan di sisi Allah |
| 2 | 50:6–11 | Tanda langit dan bumi sebagai bukti Hari Pembalasan, pahala-siksa, dan tauhid |
| 3 | 50:12–14 | Peringatan Quraisy lewat umat-umat terdahulu yang dibinasakan |
| 4 | 50:15–18 | Sifat ilmu dan penciptaan Allah; pencatatan amal dan ucapan |
| 5 | 50:19–35 | Gambaran hidup Hari Pembalasan: nasib kafir dan mukmin |
| 6 | 50:36–37 | Peringatan lewat umat yang lebih perkasa; pelajaran bagi yang mau mendengar |
| 7 | 50:38–45 | Nabi diperintah sabar dan bertasbih; urusan kafir diserahkan ke Hari Pembalasan; tugas Nabi hanya memberi peringatan |

Catatan: pembagian Islahi ini **menarik sebagai pembanding** karena jumlahnya tujuh — tetapi ia linear, bukan ring; bagian 5 (19–35, 17 ayat) justru menelan poros makro (28–29) dan pasangan N (24–30 ↔ 31–35) sekaligus, sehingga tidak dapat dipakai sebagai skema cincin tanpa perubahan total. Islahi juga menyatakan Qaf adalah pasangan ganda (*dual counterpart*) dari QS 51 (Az-Zariyat) — dukungan antar-surah, bukan internal. Farrin sendiri merujuk Islahi untuk teori pasangan surah (Bab 3 dan 5), sehingga pembagian ini relevan sebagai konteks, bukan sebagai validasi.

### 10.2 TafsirLab — 10 blok + "tiga cincin" (data kata yang dapat dihitung)
TafsirLab, "Sūrat Qāf Commentary" — **dibaca sesi ini (bagian struktur + awal komentar ayat)**. Penulis tidak bernama pada halaman yang dibaca; perlakukan sebagai analisis sekunder modern, bukan sumber klasik.

- **10 blok** dengan penutup yang ditandai pengulangan kata: I 1–5 (*fī amrin marīj*), II 6–11 (*kadhālika'l-khurūj*), III 12–14 (*fa-ḥaqqa waʿīd*), IV 15 (*khalqin jadīd*), V 16–18 (*raqībun ʿatīd*), VI 19–23 (*hādhā mā ladayya ʿatīd*), VII 24–30 (*hal min mazīd*), VIII 31–35 (*wa ladaynā mazīd*), IX 36–38 (*mā massanā min lughūb*), X 39–45 (*man yakhāfu waʿīd*). Blok VII/VIII sama-sama berakhir dengan *mazīd*; blok III/X sama-sama berakhir dengan *waʿīd*; blok V/VI sama-sama berakhir dengan *ʿatīd*.
- **"Tiga cincin"** (bahasa penulis sendiri: "These three rings are the skeleton of the sūra"): Qur'an 50:1 ↔ 50:45; *baʿīd* 50:3 ("pengembalian yang jauh") ↔ 50:31 (*ghayra baʿīd*, surga "tidak jauh") — dengan 50:27 (*ḍalālin baʿīd*) sebagai kemunculan tengah; *khurūj* 50:11 ↔ 50:42 (*yawmu'l-khurūj*). Penulis juga mencatat "satu hari, tiga nama": *yawmu'l-waʿīd* (20), *yawmu'l-khulūd* (34), *yawmu'l-khurūj* (42).
- **Kesesuaian dengan makro Heavenly Order:** pasangan A (Qur'an 1↔45) dan pasangan *mazīd* 30↔35 (N) didukung oleh kedua sumber; pasangan *khurūj* 11↔42 mendukung sisi G' makro (50:42 sebagai "Hari Kemunculan"). Tetapi TafsirLab **tidak** mengklaim satu cincin penuh dan tidak memberi poros — "tiga cincin" itu adalah tiga pengulangan kata, bukan skema A–O. Penulisnya sendiri menulis: "What follows are verifiable textual data; what is interpretation is the claim that they form a pattern, and I present that as an observation."
- **Fakta tambahan yang dapat dihitung (TafsirLab):** seluruh 45 ayat berakhir dengan pola bunyi yang sama — vokal panjang *ī*/*ū* diikuti satu konsonan (majīd, ʿajīb, baʿīd, … waʿīd). Dicatat sebagai fakta tekstual, bukan bukti cincin.

### 10.3 QuranArchitecture — 4 gerakan linear
QuranArchitecture, "Surah Qāf (50): Structure and Analysis" — **dibaca sesi ini (bagian gerakan + awal teks Arab)**. "A proposed reading" — 4 gerakan: 1) 1–15 (penolakan kebangkitan di hadapan ilmu dan ciptaan), 2) 16–29 (dari rahasia yang diketahui ke tabir yang disingkap dan penghakiman), 3) 30–35 (dua pemakaian *mazīd* dan hati yang disambut damai), 4) 36–45 (mendengarkan kini dan menyampaikan tanpa paksaan). Sub-gerakan: 1–5, 6–11, 12–15, 16–18, 19–23, 24–29, 36–40, 41–45. Situs ini **tidak** mengklaim struktur cincin; bagian "Threads" justru memperingatkan agar gema tematik tidak disamakan (mis. "The resonance of qāf in Quran, heart, speech and companion is a sound pattern, not one root"). Berguna sebagai pembanding pemotongan blok — terutama bahwa 16–29 dan 30–35 adalah unit yang diakui dua sumber (TafsirLab blok V–VII/VIII) — tetapi bukan validasi ring.

## 11. Teks & terjemahan ayat jangkar (16 ayat)

Sumber Arab: berkas lokal Tanzil Uthmani v1.1 (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`), disilang-cek dengan halaman Tartil.id berbahasa Inggris (teks Arab QUL — kata-katanya sama, dengan varian encoding pada penempatan tanwin/dagger alif, mis. Tanzil `عَجِبُوٓا۟` vs QUL `عَجِبُوٓاْ`; kutipan di bawah memakai encoding Tanzil verbatim) dan dengan 50:1 pada TafsirLab (`قٓ وَٱلْقُرْءَانِ ٱلْمَجِيدِ`, cocok). Sumber terjemahan: Bimas Islam Kemenag (Edisi Penyempurnaan 2019), dibaca langsung dari `bimasislam.kemenag.go.id/al-quran/qaf`.

### 11.1 Tabel ayat jangkar

| Ayat | Arab (Tanzil Uthmani) | Terjemahan Kemenag 2019 (Bimas) | Status |
|---|---|---|---|
| 50:1 (A) | قٓ ۚ وَٱلْقُرْءَانِ ٱلْمَجِيدِ | Qāf. Demi Al-Qur'an yang mulia. | Arab + terj. TERVALIDASI |
| 50:2 (B, C) | بَلْ عَجِبُوٓا۟ أَن جَآءَهُم مُّنذِرٌ مِّنْهُمْ فَقَالَ ٱلْكَٰفِرُونَ هَٰذَا شَىْءٌ عَجِيبٌ | (Mereka menolaknya,) bahkan mereka heran karena telah datang kepada mereka seorang pemberi peringatan dari (kalangan) mereka sendiri. Berkatalah orang-orang kafir, "Ini adalah sesuatu yang sangat mengherankan. | TERVALIDASI — tanda kutip penutup tidak terbaca pada ekstraksi halaman (lihat §2) |
| 50:3 (C', D) | أَءِذَا مِتْنَا وَكُنَّا تُرَابًا ۖ ذَٰلِكَ رَجْعٌۢ بَعِيدٌ | Apakah setelah kami mati dan sudah menjadi tanah (akan dikembalikan)? Itu adalah pengembalian yang sangat jauh." | TERVALIDASI |
| 50:4 (E, F) | قَدْ عَلِمْنَا مَا تَنقُصُ ٱلْأَرْضُ مِنْهُمْ ۖ وَعِندَنَا كِتَٰبٌ حَفِيظٌۢ | Sungguh, Kami telah mengetahui apa yang dimakan bumi dari (tubuh) mereka karena pada Kami ada kitab (catatan) yang terpelihara baik. | TERVALIDASI |
| 50:5 (D, E, F, G) | بَلْ كَذَّبُوا۟ بِٱلْحَقِّ لَمَّا جَآءَهُمْ فَهُمْ فِىٓ أَمْرٍ مَّرِيجٍ | Bahkan, mereka mendustakan kebenaran ketika datang kepadanya. Maka, mereka berada dalam keadaan kacau balau. | TERVALIDASI |
| 50:11 (H, penutup) | رِّزْقًا لِّلْعِبَادِ ۖ وَأَحْيَيْنَا بِهِۦ بَلْدَةً مَّيْتًا ۚ كَذَٰلِكَ ٱلْخُرُوجُ | sebagai rezeki bagi hamba-hamba (Kami). Kami hidupkan pula dengan (air) itu negeri yang mati (tandus). Seperti itulah terjadinya kebangkitan (dari kubur). | TERVALIDASI |
| 50:15 (F', G', J) | أَفَعَيِينَا بِٱلْخَلْقِ ٱلْأَوَّلِ ۚ بَلْ هُمْ فِى لَبْسٍ مِّنْ خَلْقٍ جَدِيدٍ | Apakah Kami letih dengan penciptaan yang pertama? (Sama sekali tidak,) bahkan mereka dalam keadaan ragu tentang penciptaan yang baru. | TERVALIDASI |
| 50:16 (K, H, I) | وَلَقَدْ خَلَقْنَا ٱلْإِنسَٰنَ وَنَعْلَمُ مَا تُوَسْوِسُ بِهِۦ نَفْسُهُۥ ۖ وَنَحْنُ أَقْرَبُ إِلَيْهِ مِنْ حَبْلِ ٱلْوَرِيدِ | Sungguh, Kami benar-benar telah menciptakan manusia dan mengetahui apa yang dibisikkan oleh dirinya. Kami lebih dekat kepadanya daripada urat lehernya. | TERVALIDASI |
| 50:28 (POROS makro; N', O) | قَالَ لَا تَخْتَصِمُوا۟ لَدَىَّ وَقَدْ قَدَّمْتُ إِلَيْكُم بِٱلْوَعِيدِ | (Allah) berfirman, "Janganlah bertengkar di hadapan-Ku dan sungguh, dahulu Aku telah memberikan ancaman kepadamu. | TERVALIDASI |
| 50:29 (POROS makro; N', O) | مَا يُبَدَّلُ ٱلْقَوْلُ لَدَىَّ وَمَآ أَنَا۠ بِظَلَّٰمٍ لِّلْعَبِيدِ | Keputusan-Ku tidak dapat diubah dan Aku (sama sekali) tidak menzalimi hamba-hamba-Ku." | TERVALIDASI |
| 50:30 (N, O', P) | يَوْمَ نَقُولُ لِجَهَنَّمَ هَلِ ٱمْتَلَأْتِ وَتَقُولُ هَلْ مِن مَّزِيدٍ | (Ingatlah) pada hari (ketika) Kami bertanya kepada (neraka) Jahanam, "Apakah kamu sudah penuh?" Ia menjawab, "Adakah tambahan lagi?" | TERVALIDASI |
| 50:35 (N', P') | لَهُم مَّا يَشَآءُونَ فِيهَا وَلَدَيْنَا مَزِيدٌ | Mereka di dalamnya memperoleh apa yang mereka kehendaki dan pada Kami masih ada lagi tambahan (nikmat). | TERVALIDASI |
| 50:38 (J', K', U) | وَلَقَدْ خَلَقْنَا ٱلسَّمَٰوَٰتِ وَٱلْأَرْضَ وَمَا بَيْنَهُمَا فِى سِتَّةِ أَيَّامٍ وَمَا مَسَّنَا مِن لُّغُوبٍ | Sungguh, Kami benar-benar telah menciptakan langit, bumi, dan apa yang ada antara keduanya dalam enam masa dan Kami tidak merasa letih sedikit pun. | TERVALIDASI |
| 50:39 (H', I', U) | فَٱصْبِرْ عَلَىٰ مَا يَقُولُونَ وَسَبِّحْ بِحَمْدِ رَبِّكَ قَبْلَ طُلُوعِ ٱلشَّمْسِ وَقَبْلَ ٱلْغُرُوبِ | Maka, bersabarlah engkau (Nabi Muhammad) terhadap apa yang mereka katakan dan bertasbihlah seraya bertahmid (memuji) Tuhanmu sebelum terbit dan terbenamnya matahari. | TERVALIDASI |
| 50:44 (D', E', Suyuti) | يَوْمَ تَشَقَّقُ ٱلْأَرْضُ عَنْهُمْ سِرَاعًا ۚ ذَٰلِكَ حَشْرٌ عَلَيْنَا يَسِيرٌ | Pada hari itu bumi terbelah dengan mengeluarkan mereka, (kemudian mereka) bergegas (menuju Padang Mahsyar). Yang demikian itu adalah pengumpulan yang mudah bagi Kami. | TERVALIDASI |
| 50:45 (A', B', C', T', U') | نَّحْنُ أَعْلَمُ بِمَا يَقُولُونَ ۖ وَمَآ أَنتَ عَلَيْهِم بِجَبَّارٍ ۖ فَذَكِّرْ بِٱلْقُرْءَانِ مَن يَخَافُ وَعِيدِ | Kami lebih mengetahui apa yang mereka katakan dan engkau (Nabi Muhammad) bukanlah seorang pemaksa terhadap mereka. Maka, berilah peringatan dengan Al-Qur'an kepada siapa pun yang takut pada ancaman-Ku. | TERVALIDASI |

### 11.2 Bukti redaksi: mengapa MyIslam / Quran.com API tidak dipakai

Perbandingan langsung (Bimas 2019 vs MyIslam berlabel "Kemenag RI"):

| Ayat | Bimas Islam Kemenag (2019, dipakai) | MyIslam (redaksi lama, TIDAK dipakai) |
|---|---|---|
| 50:2 | (Mereka menolaknya,) bahkan mereka heran karena telah datang kepada mereka seorang pemberi peringatan dari (kalangan) mereka sendiri. | (Mereka tidak menerimanya) bahkan mereka tercengang karena telah datang kepada mereka seorang pemberi peringatan dari (kalangan) mereka sendiri, |
| 50:3 | Apakah setelah kami mati dan sudah menjadi tanah (akan dikembalikan)? Itu adalah pengembalian yang sangat jauh. | Apakah apabila kami telah mati dan sudah menjadi tanah (akan kembali lagi)? Itu adalah suatu pengembalian yang tidak mungkin. |
| 50:4 | Sungguh, Kami telah mengetahui apa yang dimakan bumi dari (tubuh) mereka karena pada Kami ada kitab (catatan) yang terpelihara baik. | Sungguh, Kami telah mengetahui apa yang ditelan bumi dari (tubuh) mereka, sebab pada Kami ada kitab (catatan) yang terpelihara baik. |
| 50:5 | Bahkan, mereka mendustakan kebenaran ketika datang kepadanya. Maka, mereka berada dalam keadaan kacau balau. | Bahkan mereka telah mendustakan kebenaran ketika (kebenaran itu) datang kepada mereka, maka mereka berada dalam keadaan kacau balau. |

Perbedaan ini ("heran" vs "tercengang", "sangat jauh" vs "tidak mungkin", "dimakan bumi" vs "ditelan bumi") adalah perbedaan redaksi, bukan sekadar ejaan — dan menjadi alasan dossier ini memakai Bimas sebagai sumber terjemahan, bukan MyIslam. Catatan: ejaan "Al-Qur'an" (Bimas) vs "Al-Qur`an" (MyIslam) juga berbeda secara konsisten.

## 12. Daftar butir DRAF untuk validasi manusia

- **D-01 — Skema Farrin Appendix A untuk QS 50 belum dibaca.** Prioritas tertinggi. Perlu akses buku fisik / perpustakaan / institusional: Farrin 2014, Bab 6 (hlm. 59–69) dan Appendix A (hlm. 75–99). Tanpa ini, tidak ada pemetaan QS 50 yang boleh diberi label "menurut Farrin". Alternatif: *The Early Qur'an in Mecca* (Farrin, Cambridge 2026), Appendix A "Thematic Summaries" (hlm. 247–266) — buku berbeda, berbayar.
- **D-02 — Poros surah: 50:28–29 (makro) vs ringkasan Hari Kemunculan (mikro, kandidat 50:42–44).** Dua pusat dari sumber yang sama (Heavenly Order/Bayyinah). Putuskan satu, atau nyatakan keduanya sebagai hipotesis bersaing. Perhatikan: Islahi menelan 28–29 di dalam bagian besar 19–35, dan TafsirLab menempatkan 28–29 di ujung blok VII (24–30) — tidak ada sumber pembanding yang menjadikan 28–29 poros.
- **D-03 — Rentang ayat diagram Heavenly Order makro (A–O) belum dibaca.** Diagram gambar Part 1 (2608×1146) hanya menyimpan rentang resmi; teks artikel tidak memberi nomor ayat. Manusia perlu membaca gambar itu (atau transkrip Bayyinah TV Lesson 14 "Structural Coherence of Surah Qaf") dan mengisi kolom rentang §6 — terutama F–K (hanya tema dari reel) dan L–O (rekonstruksi dari urutan paragraf).
- **D-04 — Rentang ayat diagram Heavenly Order mikro (A–V, W/X/Y) belum dibaca.** Lima gambar diagram Part 2 belum terbaca; kolom rentang §7 adalah rekonstruksi dari isi teks. S/S' bahkan tidak dapat direkonstruksi. Perlu dibaca langsung.
- **D-05 — Huruf makro vs mikro bertabrakan.** A/A' makro (1↔45) ≠ A/A' mikro (1↔4). Bila prototipe mengadopsi salah satu, gunakan penamaan yang tidak menimbulkan tabrakan (mis. "Makro A–O" vs "Mikro A–V") atau pilih satu skema saja.
- **D-06 — Tumpang tindih 50:38 (J' dan K') dan 50:30 (N dan O').** Rekonstruksi teks menempatkan ayat yang sama di dua pasangan. Periksa diagram: apakah Heavenly Order memang memakai satu ayat untuk dua pasangan, atau pemotongan rekonstruksi yang salah.
- **D-07 — Pasangan A↔A' (Qur'an 1↔45): dukungan terkuat, tetap DRAF.** Tiga saksi (Heavenly Order, TafsirLab, al-Suyuti untuk bingkai kebangkitan 3↔44) mendukung tema, tetapi tidak ada yang menuliskan pasangan blok A↔A' sebagai segmen cincin. Jangan naikkan status sebelum ada sumber yang menyatakan pasangan blok itu secara eksplisit.
- **D-08 — Maqsud al-Biqa'i baru dari kutipan sekunder (quranmaqasid.com, "Beta").** Perlu dibuka teks *Nazm al-Durar* langsung (Rafed/Shamela/cetakan Dar al-Kutub al-'Ilmiyyah) untuk pendahuluan QS 50 dan untuk ayat-ayat jangkar (50:1, 50:28–29, 50:45) — terutama apakah al-Biqa'i mengaitkan akhir surah ke awalnya seperti pada QS 67:30.
- **D-09 — *Tanasuq al-Durar* al-Suyuti untuk QS 50 belum ditemukan.** Yang ditemukan hanya *Marāṣid al-Maṭāliʿ* (awal–akhir). Perlu penelusuran lanjutan bila koordinator memintanya.
- **D-10 — *Al-Itqan* langsung belum dibuka.** Sama seperti dossier-dossier sebelumnya: pembahasan munasabah umum (Naw' 62 menurut syarah sekunder) belum terverifikasi dari teks langsung.
- **D-11 — Tidak ada skema 7 segmen A-B-C-D-C'-B'-A' untuk QS 50 di sumber mana pun.** Bila prototipe kelak memakai format 7 segmen untuk QS 50, itu adalah konstruksi lab (mis. dari 7 bagian Islahi atau dari pemadatan makro) dan harus diberi label demikian — bukan "menurut Farrin". Putuskan: (a) adopsi makro Heavenly Order apa adanya (15 pasangan + poros), (b) konstruksi 7 segmen lab dari Islahi/blok TafsirLab, atau (c) tunggu Farrin Appendix A (D-01).
- **D-12 — Cek akhir terjemahan ke domain Kemenag.** Status TERVALIDASI di dossier ini berarti dibaca langsung dari Bimas Islam Kemenag (`bimasislam.kemenag.go.id`) — domain resmi Kemenag, tetapi bukan `quran.kemenag.go.id` (yang tidak terrender sebagai teks sesi ini). Bila memungkinkan, silang-cek sekali lagi ke aplikasi Qur'an Kemenag.
- **D-13 — Field Arab di prototipe.** Bila model QS 50 kelak dibangun, isi kutipan Arab per segmen dari §11 (Tanzil) — jangan memakai Arab Bimas (imla'i) dan jangan biarkan field Arab kosong seperti pada Yusuf/Al-Mulk.

## 13. Sumber yang dipakai

**Farrin:** Ulasan Kabakci atas Farrin 2014 (DergiPark, dibaca penuh), https://dergipark.org.tr/en/download/article-file/548285 ; Resensi Nicolai Sinai, *Journal of Qur'anic Studies* 19 (2017): 108–124 (cuplikan pencarian), https://ora.ox.ac.uk/objects/uuid:a214da37-89d6-4431-8e4e-bc6b95be7822/files/m1cfefb049505ed9d0fdf22e6e0f35fe2 ; Wawancara Farrin–Alukah (cuplikan pencarian), https://en.alukah.net/world_Muslims/2/4842/ ; Academia.edu, unggahan buku Farrin (tidak dibuka — perlu login), https://www.academia.edu/38064109/Raymond_Farrin_Structure_and_Quranic_Interpretation_A_Study_of_Symmetry_and_Coherence_in_Islams_Holy_Text_ ; Scribd, dokumen Farrin (tidak dibuka sesi ini), https://www.scribd.com/document/733675437/Raymond-Farrin-Structure-and-Quranic-Int ; Daftar publikasi Farrin (AUK), https://auk.edu.kw/media/t20mgkxd/raymond-farrin-publications-sep2026.pdf . **Tidak berhasil dibuka:** PDF buku di c3.abop.org.br (kesalahan worker lokal, tidak diulang sesuai instruksi).

**QuranCodex:** Ring Composition, https://www.qurancodex.com/en/arac/halka-kompozisyon ; Atlas of Surah Coherence, https://www.qurancodex.com/en/atlas/munasebat ; Bibliografi, https://www.qurancodex.com/en/kaynakca .

**Heavenly Order / Bayyinah:** Part 1 (makro, dibaca penuh), https://heavenlyorder.substack.com/p/surah-qaf-part-1?s=w ; Part 2 (mikro, dibaca penuh), https://heavenlyorder.substack.com/p/surah-qaf-part-2 ; Diagram makro (gambar, dibuka tetapi hanya penanda gambar — tidak terbaca), https://substackcdn.com/image/fetch/$s_!Fv66!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fbucketeer-e05bbc84-baa3-437e-9518-adb32be77984.s3.amazonaws.com%2Fpublic%2Fimages%2Fe3d91f5b-4c6e-4e66-ace2-3728c4e67b4d_2608x1146.png ; Reel Instagram Part 1 of 3 (A–E, ringkasan pencarian), https://www.instagram.com/reel/De3cknaKrwy/ ; Reel Instagram Part 2 of 3 (F–K, ringkasan pencarian), https://www.instagram.com/reel/De3c_rrqrdu/ ; Sumber yang dirujuk Part 2: Nouman Ali Khan, "Structural Coherence of Surah Qaf", Bayyinah TV Lesson 14, https://bayyinahtv.com/topics/1/categories/1/series/28/videos/548 .

**Al-Biqa'i & al-Suyuti:** al-Biqa'i, *maqsud* QS 50 (quranmaqasid.com, halaman 50:2 dibuka penuh), http://quranmaqasid.com/quran/50/2 (kutipan sama pada http://quranmaqasid.com/quran/50/11 , http://quranmaqasid.com/quran/50/13 , http://quranmaqasid.com/quran/50/14 ) ; Al-Suyuti, *Marāṣid al-Maṭāliʿ* (terjemahan Yaqeen Institute, dibaca penuh bagian Qaf), https://yaqeeninstitute.org/read/paper/imam-al-suyuti-and-symmetry-in-the-quran-understanding-the-connection-between-the-beginning-and-ending-of-surahs ; Artikel jurnal tentang *Nazm al-Durar* (latar metode munasabah al-Biqa'i), https://jurnal.ar-raniry.ac.id/index.php/almuashirah/article/view/6564 .

**Pembanding:** Islahi, Monthly Renaissance (dibaca penuh bagian Qaf), http://monthly-renaissance.com/issue/content.aspx?id=726 ; TafsirLab QS 50 (dibaca bagian struktur), https://www.tafsirlab.com/en/sura/50 ; QuranArchitecture QS 50 (dibaca bagian gerakan), https://quranarchitecture.com/en/structures/qaf/ ; Dorar.net, pengantar Surah Qaf (latar: awal al-Mufassal; al-Suyuti), https://dorar.net/en/tafseer/1282 .

**Teks & terjemahan:** Arab Tanzil — berkas lokal `hidden_files/tanzil/quran-uthmani-txt2.txt` (Tanzil Uthmani v1.1, SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`); silang-cek Arab: Tartil.id (teks QUL, terjemahan Inggris Sahih International — hanya dipakai sebagai saksi Arab kedua), https://tartil.id/en/qaf ; Terjemahan Kemenag 2019 — Bimas Islam Kemenag (dibaca penuh 45 ayat), https://bimasislam.kemenag.go.id/al-quran/qaf ; Qur'an Kemenag (dibuka, hanya 4 baris — aplikasi JS), https://quran.kemenag.go.id/ ; Sumber terjemahan Tartil.id (Kemenag 2019 diambil dari API Kemenag — latar provenance), https://tartil.id/en/sources ; **Tidak dipakai:** MyIslam (redaksi lama — bukti §11.2), https://myislam.org/id/surat-qaf/ ; muslimkita.id (menyatakan sumber "via Quran.com API"), https://www.muslimkita.id/quran/qaf/45/ .

## Prinsip penutup
Sama seperti dossier korpus — setiap klaim ada sumbernya; AI membantu, bukan menggantikan mufasir. Yang belum diputuskan dicatat sebagai belum diputuskan; yang belum diperiksa berlabel DRAF. Pemetaan cincin QS 50 tetap hipotesis (Heavenly Order/Bayyinah) sampai D-01–D-13 di atas ditutup satu per satu — dan tidak ada satu pun bagiannya yang boleh diberi label "menurut Farrin" sebelum Appendix A dibaca langsung.
