# Standar Korpus Al-Qur'an — Lab Korpus (Jadwal Cepat, Minggu 1)

Dokumen ini mengunci keputusan standar untuk seluruh tim, supaya tidak diulang di tiap bagian.
Disusun 2026-11-29 dari dossier QS 1:1-7, 2:1-5, 2:6-10, 2:11-15.

## 1. Sumber teks
- Teks Arab Utsmani: Tanzil Project, *Tanzil Quran Text (Uthmani, Version 1.1)*, CC BY 3.0.
  Wajib dicek byte-per-byte terhadap berkas Tanzil asli sebelum masuk prototipe.
  Jangan normalisasi encoding (tatweel U+0640, dagger alif U+0670, alif waslah U+0671,
  tanda kecil) dan jangan salin ortografi Bimas yang disederhanakan ke kolom Arab.
- Penomoran: Mushaf Madinah, riwayat Hafs 'an 'Asim. Basmalah bukan ayat bernomor
  kecuali di Al-Fatihah (ikhtilaf basmalah dicatat di sana).

## 2. Terjemahan dan transliterasi
- Indonesia: Bimas Islam Kemenag, *Al-Qur'an dan Terjemahannya: Edisi Penyempurnaan 2019* (LPMQ).
  Verifikasi akhir tiap ayat ke PDF/cetakan resmi 2019 (label edisi tidak eksplisit di laman Bimas).
- Inggris: Saheeh International (ejaan "Saheeh" vs "Sahih" dan edisinya masih DRAF).
- Transliterasi: standar SKB 1987 Kemenag, satu sistem untuk semua bagian, jangan campur.
  Contoh baku: غ = g (al-gaib), ذ = ż (żālika). Audit tiap kata; asimilasi antar-kata dicatat.

## 3. Morfologi
- Sumber: Quranic Arabic Corpus Leeds (QAC), disilang-cek dengan Bayna.co dan Quran.com.
- Status per akar/lema: TERVALIDASI atau DRAF. Akar yang diperdebatkan wajib DRAF.
- Kata fungsi, pronomina menempel, dan nama diri tidak diberi akar buatan.
- Akar yang sudah diputuskan DRAF: Allah (a-l-h diperdebatkan), aṣ-ṣirāṭ, ism,
  aṣ-ṣalāh, qablika, al-ākhirah, yūqinūn, an-nās, shayāṭīn, ṭughyān (catat perdebatan).

## 4. Glosarium Indonesia (mengikuti Kemenag 2019 dan KBBI)
- salat (bukan shalat), gaib (bukan ghaib), infak, takwa.
- "orang-orang yang kufur" vs "orang-orang kafir", "azab yang sangat berat" (2:7)
  vs "azab yang sangat pedih" (2:10): jangan tukar.
- "picik akalnya" (2:13), "pengolok-olok", "terombang-ambing dalam kesesatan".
- Sisipan "(para pemimpin)" pada syayāṭīn di terjemahan Kemenag 2019 adalah tafsir,
  bukan terjemahan harfiah — catat sebagai tafsir.

## 5. Perbandingan tafsir
- Tiga tafsir: Hamka *Tafsir Al-Azhar*, Quraish Shihab *Tafsir Al-Mishbah*,
  Kemenag *Al-Qur'an dan Tafsirnya* (tahlili sebagai acuan utama; bila poin hanya
  ada di versi ringkas, nyatakan).
- Ringkas dengan kata-kata sendiri, bukan kutipan panjang.
- Nomor jilid/halaman yang belum terverifikasi dari edisi cetak = DRAF. Jangan tebak.
- Pisahkan makna leksikal dari identifikasi tafsir berlabel nama tafsirnya.
- Uraian tafsir yang kosong (mis. Hamka 2:13-14) TIDAK BOLEH diisi dari tafsir lain.

## 6. Qiraat dan rasm
- Rasm 'Utsmānī vs imla'i: belum diputuskan satu standar — putuskan satu atau dua
  lapisan berlabel, sama untuk semua bagian.
- Qiraat selain Hafs: seluruh lapisan DRAF. Jangan buat tabel varian dari ingatan
  atau agregator; hanya daftar lokus wajib-periksa ke sumber primer
  (*Kitāb al-Sab'ah*, *al-Taysīr*, *al-Syāṭibiyyah*, *al-Nasyr*, *al-Ṭayyibah*,
  mushaf Warsy/Qālūn).

## 7. Alur validasi
- Setiap kata dan klaim berstatus TERVALIDASI atau DRAF.
- Butir DRAF dicatat bernomor (D-01 s.d. D-13 + tambahan spesifik per bagian)
  untuk validasi manusia. AI membantu, bukan menggantikan mufasir.
- Urutan turun dan asbabun nuzul hanya dari sumber sekunder = DRAF; tampilkan hanya
  dengan rujukan 'ulūm al-Qur'ān spesifik atau jangan tampilkan.
- Topik tafsir (mis. penafsiran *khatama* 2:7, *istihzā'* 2:15) disajikan sebagai
  pluralitas pendapat berlabel sumber, bukan satu keputusan AI.

## 8. Jadwal cepat (disetujui pengguna 2026-11-29)
- Minggu 1: kunci standar (dokumen ini).
- Minggu 2-3: Juz 1 selesai sebagai draf (Al-Fatihah + Al-Baqarah 286 ayat),
  6 tim paralel, 5 ayat per giliran, OpenClaw sebagai pemeriksa silang.
- Bulan 2-3: seluruh Al-Qur'an sebagai draf, paralel per juz.
- Bulan 4-6: validasi manusia, diprioritaskan pada ayat yang paling sering dipakai
  dan paling sensitif.

## 9. Ambang validasi geometri (diputuskan pengguna 2026-11-30)
- K4: Heavenly Order/Bayyinah TIDAK cukup untuk TERVALIDASI. Skema cincin
  Kahf, Mulk, Qasas tetap DRAF.
- K1: pasangan cermin Kahf D↔D′ tetap DRAF (kaitan sekuensial D→D′ TERVALIDASI).
- K2: Mulk tetap DRAF 0/6. K3: fungsi Y Qasas sebagai pusat cincin tetap DRAF.
- K6: pusat Al-Mulk ditampilkan sebagai DIPERSELISIHKAN dengan keempat
  kandidat dicatat — Heavenly Order (tanpa D), AyahGuide ring D 15–21,
  QuranReflect 22, AyahGuide waves 12 ("quiet center"). Tidak ada satu pun
  klaim pusat yang dipilih atau dinaikkan ke TERVALIDASI.
- Ma'idah: poros 47–50 dipertahankan DRAF sebagai "hipotesis lab, bukan
  atribusi Cuypers" (Cuypers tidak menunjuk poros tingkat surah).
  **DICABUT 2026-11-30, diganti Opsi A (lihat §9A butir 17): klaim poros
  surah 47–50 dihapus sepenuhnya.**
- Anfal: pasangan 36–37 DITERIMA sebagai poros TERVALIDASI (frasa jamak
  Farrin 2015, "the very middle verses"), bukan satu ayat tunggal.
- Mu'minun C/C′ tetap DRAF.
- Nisa': fungsi poros C DITERIMA TERVALIDASI berdasarkan klausula pusat 4:111
  TERVALIDASI (Farrin 2016 hlm. 13) + formula 4:58↔4:105 + saksi batas 105,
  dengan catatan sengketa pusat pesaing 71–104 tetap dicatat.
- Nur: saksi manusia modern saja yang dihitung (A2). TafsirLab adalah komentar
  yang ditulis AI (Claude) dan tidak boleh dihitung sebagai saksi manusia
  independen. Batas 10|11 bersandar pada konsensus modern karena al-Biqa'i
  24:11 mengikat 11 ke 10.
- QS 101: masuk prototipe sebagai DRAF + catatan kritik metode (Asnawi &
  Idri 2020; Sinai). **Diubah 2026-11-30 (§9A butir 1): naik ke TERVALIDASI
  (atribusi Cuypers 2011); kritik metode tetap tampil.** QS 33: masuk
  prototipe sebagai DRAF dengan kedua skema sebagai varian bersaing
  (Skema 1 N–V, Skema 2 A–M). **Diubah 2026-11-30 (§9A butir 10–11):
  Skema 2 (A–M Kiradoh) menjadi model utama dan naik ke TERVALIDASI
  (atribusi, Opsi A); Skema 1 dan W–AK tetap DRAF sebagai varian.**
- QS 68: masuk prototipe sebagai DRAF (Zubaidi/Fattah/Asnawi 2023; celah
  internal dicatat: tumpang tindih ayat 20, B′ dua part, salah ketik
  "pusat 16–22", Part 1 tidak mencakup ayat 7). QS 51 SRA: masuk sebagai
  varian DRAF bersaing di samping Farrin TERVALIDASI (sengketa hanya batas
  37|38; jangan digabung jadi hibrida). Label Farrin QS 51 dikoreksi:
  A 1–23 / B 24–46 / A′ 47–60 (bukan "C 47–60").

## 9A. Keputusan validasi putaran DRAF (diputuskan pengguna 2026-11-30)
Putaran validasi semua model DRAF (sintesis `hidden_files/validasi-draft-semua.md`
+ 4 berkas tim, 2026-11-30/2026-12-01). Hasil umum: **0 skema cincin Heavenly
Order naik ke TERVALIDASI.** Batas keras K4 (Heavenly Order/Bayyinah tidak
cukup untuk TERVALIDASI), K1 (Kahf D↔D′ tetap DRAF), K2 (Mulk DRAF 0/6, pusat
DISPUTED), K3 (Qasas Y tetap DRAF), Mu'minun tetap DRAF, dan Nur A2 (hanya
saksi manusia; TafsirLab tidak dihitung) semuanya tetap berdiri.

1. **QS 101 naik ke TERVALIDASI (atribusi Cuypers 2011).** Cuypers 2011,
   JQS 13.1: 1–24, DOI 10.3366/jqs.2011.0003, dibaca penuh ulang; Tabel 4
   (hlm. 9) terverifikasi verbatim: A 1 | B 2–3 | C 4–5 | C′ 6–9 | B′ 10 |
   A′ 11, cermin ABC/C′B′A′. Kritik Asnawi & Idri 2020 dan Sinai 2017 wajib
   tetap tampil.
2. **Kahf: kaitan awal–akhir 18:1↔18:109–110 naik ke TERVALIDASI**
   (al-Biqa'i: « wa-qad inṭabaqa ākhir al-sūrah ʿalā awwalihā », Forghan
   18:110 + Suyuti, Marasid, atas Qur'an/dhikr). Pasangan blok A↔A′ tetap DRAF.
3. **Kahf: 18:56 dicatat sebagai saksi pusat bersaing** (Farrin 2014 App. C
   hlm. 133, mengutip Abdel Haleem: 18:56 "central verse") dengan label "ayat
   tengah menurut Farrin/Abdel Haleem — bukan bukti cincin". Pusat HO D/D′
   tidak diubah.
4. **Mulk: jeda 11|12 dicatat sebagai didukung klasik** (al-Biqa'i 67:12:
   « atbaʿahum aḍdādahum », ayat 12 sebagai lawan 6–11). Cermin B↔B′ tetap DRAF.
5. **Mulk: pusat DRAF TIDAK diubah (tetap 16–21); 16–22 dicatat sebagai
   kandidat yang menguat** (al-Biqa'i + Basaere 16–22 + Heavenly Order). Bila
   16–22 dipilih kelak, C′ lab (22–24) harus ditulis ulang menjadi 23–24.
   K2 tetap DISPUTED.
6. **Nur: terapkan A2 — L1 (1–10), L3 (27–34), L6 (58–64) naik ke
   TERVALIDASI; L2 (11–26) naik dengan catatan dissent** (Maududi + ruku'
   membelah 11–26 di 20|21).
7. **Nur B1 (batas 40|41): DITERIMA.** Blok 36–40 naik ke TERVALIDASI
   (4 saksi manusia + ruku' + transisi al-Biqa'i 40|41; tanpa penentang manusia).
8. **Nur B2 (batas 46|47): DITAHAN.** Blok 41–46 dan 47–57 tetap DRAF
   (Maududi 41–50, ruku' 41–50, Yusuf Ali 35–57 menentang).
9. **Nur C (batas 10|11 vs taʿlīl al-Biqa'i): TERVALIDASI dengan catatan
   eksplisit** bahwa al-Biqa'i justru mengikat 11 ke 10 sebagai taʿlīl;
   jangan klaim dukungan klasik untuk batas ini.
10. **QS 33: Skema 2 (A–M Kiradoh) ditetapkan sebagai varian utama;**
    W–AK dan Skema 1 sebagai varian. Ketiga varian terverifikasi dari diagram
    mengubin 1–73 penuh; ketiganya sepakat wilayah pusatnya 41–44 (Skema 1:
    V 41–44; Skema 2: L 41–42 + M 43–44; W–AK: AK 41–42 + AK′ 43–44) —
    bukan tiga pusat saingan. Jangan digabung menjadi hibrida.
11. **QS 33: Opsi A — Skema 2 naik ke TERVALIDASI (atribusi) dengan label
    sumber jujur** (sumber populer); W–AK dan Skema 1 tetap DRAF sebagai varian.
12. **QS 68: TIDAK ADA PERUBAHAN — tetap DRAF; jalan naiknya studi
    pembanding dulu** (atau konfirmasi penulis). Satu-satunya skema lain
    (Heavenly Order/Gold Mine, populer) justru menempatkan pusat di E
    (jannāt), bukan kisah kebun 16–32 — varian bersaing, bukan konfirmasi.
13. **QS 51 SRA: TIDAK naik — tetap DRAF** (rumus tingkat atas ABC/x/C′B′A′
    tetap rekonstruksi lab). Konsekuensi faktual yang diterapkan: batas
    internal 4|5 Part 1 **diturunkan dari TERVALIDASI ke DRAF** (Gambar 1
    Academia: label B pada Tabel 1 duduk di baris ayat 4, sehingga tabel
    memberi A=1–3, B=4–6, bertentangan dengan prosa 1–4 ↔ 7–9). Gambar 2
    mengonfirmasi Part 2 cermin AB/B′A′; Part 5 internal tetap TERVALIDASI;
    Farrin tetap model utama; tanpa hibrida.
14. **QS 69: sitasi paragraf HTML (§1–§201) ditetapkan sebagai pengganti sah
    nomor halaman cetak MIDÉO** (artikel terbuka penuh dan gratis di
    https://journals.openedition.org/mideo/9262; hanya unduhan PDF yang
    Freemium). Pemetaan: §14, §60, §68, §145, §172, §179–§184, §185–§187,
    §196–§200; rentang keseluruhan hlm. 81–148. Nomor halaman cetak per bagian
    tetap belum terverifikasi, tetapi tidak lagi menghalangi. Skema tetap DRAF
    sebagai model.
15. **QS 85: varian AyahGuide ditampilkan sebagai varian DRAF LENGKAP**
    (A 1–3 ↔ A′ 21–22; B 4–9 ↔ B′ 17–18; C 10–11 ↔ C′ 19–20; pusat 12–16,
    al-Wadud), berdampingan dengan model Cuypers (pusat 10–11, TERVALIDASI
    sebagai atribusi), tanpa digabung. Alasan tetap DRAF adalah jenis
    sumbernya (anonim; tadabbur yang menyatakan sendiri bukan otoritas
    ilmiah), bukan ketidaklengkapan cincin — koreksi atas dossier lama yang
    menyatakan AyahGuide "tidak mengajukan skema cermin tandingan yang
    lengkap". Model Cuypers diperkuat: Islahi (Tadabbur QS 85) dan Quran
    Architecture mengonfirmasi 10–11 dan 12–16 sebagai unit wacana nyata
    (bukan klaim pusat).
16. **Islahi: label baru + kenaikan sebagian DISETUJUI.** Label lapisan
    berubah dari "Islahi via Mir" menjadi "Islahi — Tadabbur (terj. Inggris
    Saleem)"; bingkai 7 kelompok + ʿamud (I 1–5; II 6–9; III 10–24; IV 25–33;
    V 34–49; VI 50–66; VII 67–114) naik ke TERVALIDASI dari *Tadabbur*
    sendiri (Foreword Islahi, terj. Inggris Saleem/Al-Mawrid, archive.org
    `tadabbur_eng`; rincian batas dari aparatus terjemahan Saleem). Daftar
    pasangan (41+8+3) tetap DRAF; cek silang Urdu (Rekhta) adalah lanjutan
    opsional, bukan penghalang. Tetap dilarang: skema cincin "atas nama
    Islahi/Farahi".
17. **Ma'idah: Opsi A — klaim poros surah 47–50 DIHAPUS.** Model QS 5
    menjadi simetri cermin dua seksi menurut Cuypers (TERVALIDASI) tanpa poros
    surah tunggal, plus tiga pusat passage TERVALIDASI (5:45; 5:69; 15–19).
    Penguat: Asnawi atas Robinson memasangkan 41–50 ↔ 33–40; Cuypers (via
    Asnawi, The Banquet hlm. 451) memasangkan a3+a4 ↔ b2 — dua skema
    independen sama-sama menempatkan 41–50 sebagai anggota pasangan, bukan pusat.
18. **QS 68 (diputuskan pengguna 2026-12-01):** varian AyahGuide ditambahkan
    sebagai DRAF bersaing (ABC/C′B′A′ simetris, pusat C 17–33 kisah kebun,
    titik balik 26–27); tepi pusat dicatat sebagai SENGKETA TEPI (SRA 16–32
    vs AyahGuide 17–33, keduanya dicatat tanpa dipilih; ayat 34 sengketa
    tiga arah); asimetri B↔B′ model SRA DITERIMA. Model utama SRA tetap DRAF.
19. **QS 96 varian alaqZellentin: TIDAK dimasukkan** (diputuskan pengguna
    2026-12-01). Varian itu rekonstruksi lab dari lima subunit Zellentin
    2021 dan tetap ditahan di luar prototipe; model utama QS 96 (cincin
    parsial, pusat ay. 14, DRAF) tidak berubah.
20. **Lapisan pasangan 113↔114 naik ke TERVALIDASI (atribusi)**
    (diputuskan pengguna 2026-12-01). Atribusi klasik al-Razi terverifikasi
    dari dua jalur independen yang dibaca langsung (via Farrin dan via
    Suyuti). Dovetail 114↔1 tetap DRAF; model QS 113 dan QS 114 sendiri
    tidak berubah statusnya.
21. **QS 77 al-Mursalat (diputuskan pengguna 2026-12-01):** kedua skema
    cincin masuk sebagai varian DRAF bersaing, AyahGuide sebagai varian
    utama (pivot D 25–28, batas tepat pada refrain); tesis UIN Sunan
    Kalijaga 2025 sebagai varian (pivot D 29–40; skema timpang, melintasi
    refrain; BAB IV belum terbaca); Heavenly Order paralel tanpa pivot
    sebagai pembanding ketiga. Farrin sendiri tidak punya skema cincin
    QS 77 — tesis UIN hanya menerapkan metodenya. Ketiganya tetap DRAF.
22. **QS 15 al-Hijr, pusat (diputuskan pengguna 2026-12-01): TETAP
    DIPERSELISIHKAN** — ketiga kandidat tercatat tanpa dipilih: Section 8
    formal 43–50; ay. 49–50 ("Titik Pusat" menurut prosa artikel);
    pusat internal Section 8: 46–48. Model SRA 13 Section tetap DRAF;
    atribusi TERVALIDASI.
23. **QS 38 Ṣād (diputuskan pengguna 2026-12-01): TETAP TERVALIDASI
    (atribusi)** — entri model tripartit Neuwirth (I 1–16 / II 17–64 /
    III 65–88) dan statusnya dikonfirmasi; bendera "menunggu keputusan
    pengguna" di dossier §0/§7 terselesaikan. Skema tetap tripartit,
    bukan cincin; ay. 27–29 tetap DRAF.
24. **QS 57 al-Hadid (diputuskan pengguna 2026-12-01): ikuti rekomendasi
    tim** — model utama DRAF Struktur 1 Heavenly Order (pusat C 16–17);
    varian DRAF Struktur 2 (pusat F 12–15) dan Struktur 3 (pusat
    pasangan J/J′ 12–15 ↔ 16–20); mini-cincin 57:1–6 sebagai sub-model
    DRAF terpisah; ay. 25 hanya klaim tematik, bukan kandidat pusat.
    Ketiga struktur dari penulis HO yang sama (bukan tiga saksi
    independen); Archer hlm. 225, Abdel Haleem JQS 2008, al-Biqa'i
    57:16 belum terbaca.
25. **Label cakupan Marasid (diputuskan pengguna 2026-12-01): perbaiki
    99 → 92** — 92 surah dengan bahasan awal↔akhir substantif; 7 judul
    kosong tanpa isi (86, 87, 89, 91, 92, 93, 94); 15 tidak ada sama
    sekali (1, 95, 98, 99, 100, 101, 103, 105–111, 113). Angka 99
    menghitung judul fihrist. Istinbat muhaqqiq al-Shurbaji di catatan
    kaki bukan perkataan Suyuti — jangan dikutip sebagai bingkai Suyuti.
    Verifikasi: hidden_files/verifikasi-marasid-cakupan.md.
26. **Farahi QS 51 (diputuskan pengguna 2026-12-01): Opsi A — model
    sekuensial terpisah** — model baru `dharriyatFarahi`, tipe
    SEQUENSIAL, TERVALIDASI (atribusi), `pivotIndex` −1, label eksplisit
    "BUKAN cincin"; tujuh bagian 1–14, 15–19, 20–23, 24–37, 38–46,
    47–51, 52–60; ʿamūd pembalasan; ayat tesis 51:5; label sumber
    "Farahi — tafsir QS 51 (terj. Inggris Hashmi)". Naskah Urdu asli
    belum dibaca langsung (DRAF). Catatan silang wajib: batas 37|38
    kini dua saksi independen (Farahi + SRA) melawan Farrin (Farrin
    tetap TERVALIDASI sebagai atribusi); rentang SRA identik dengan
    Farahi; 15–19 terjelaskan; 4|5 tetap DRAF (§9A butir 13).
27. **Rekomendasi diagram HO R1–R8 (diputuskan pengguna 2026-12-01):
    terapkan semua** — R1 QS 33: konfirmasi Ring V1=Kiradoh /
    Summary=Samin dicatat + 2 sub-model DRAF (Micro Ring "The Battle"
    9–27 pusat ay. 21; Micro Mirror "Prophet's Family" 53–59 tanpa
    pusat) + catatan "Part 1/3/4/5" dibetulkan (tidak ada di situs);
    R2 QS 61: rentang varian diisi (A′ = 7–8, bukan 7–9); R3 QS 70:
    cermin HO sebagai model DRAF terpisah (tanpa pusat); R4 QS 71:
    cermin HO sebagai varian DRAF; R5 QS 75: koreksi B′ → 22–35,
    A′ → 36–40 (30|31 adalah rekonstruksi prosa); R5b QS 75: label HO
    menjadi "cermin" (preseden QS 109); R6 QS 76: verifikasi dicatat
    (tanpa perubahan); R7 QS 85: kedua tampilan HO sebagai model DRAF
    terpisah (cermin A–J tingkat klausa dengan ref ayat-utuh + catatan
    belahan klausa tidak dirinci; Thematic Summary dua pusat 12 & 13);
    pusat Cuypers 10–11 tidak berubah. Semua model baru DRAF.
    Verifikasi: hidden_files/verifikasi-diagram-ho-33-61-70-71-75-76-85.md.
29. **Edisi Inggris *The Banquet* sebagai primer Bab 13 (diputuskan
    pengguna 2026-12-01): BOLEH** — edisi Inggris (Convivium 2009,
    ISBN 9781934996058) disetujui sebagai primer KHUSUS untuk Bab 13
    (hlm. 449–470) yang tidak ada dalam berkas Arab parsial; §9A
    butir 28 (edisi Arab) tetap berdiri untuk bagian yang terbaca. R2 (catatan model Ma'idah) dan R4
    (koreksi dossier akses + daftar ILL: Banquet = PARSIAL,
    prioritas 1) didelegasikan 2026-12-01. Bab 13 tetap belum terbaca
    dari sumber mana pun — rute ILL PTIQ / beli bekas ~USD 25–48
    (pembelian belum disetujui).
30. **Lapisan 19↔42 (al-Biqa'i) + catatan al-Biqa'i QS 51 (diputuskan
    pengguna 2026-12-01): TERAPKAN KEDUANYA SEBAGAI DRAF** —
    (a) lapisan pasangan 19↔42 masuk Bagian 3 sebagai lapisan DRAF
    ("satu lingkaran" menurut al-Biqa'i, terkonfirmasi verbatim dari
    kepala QS 42; bukan cincin intra-surah); (b) temuan al-Biqa'i QS 51
    masuk sebagai catatan DRAF di ketiga model QS 51 (maqsud;
    23→24 eksplisit; 14→15 tanpa kalimat penghubung — al-Biqa'i
    netral; penutup 51:60 redaksi *inṭabaqa*, bukan *rajaʿa*; rantai
    50→51→52). Label "Farahi–Islahi" untuk QS 51 TETAP DILARANG
    (Islahi tidak mengikuti tujuh bagian Farahi — dossier
    islahi-qs51.md). Entri didelegasikan 2026-12-01.
31. **Perbaiki badge lapisan + varian Abdel Haleem 2020 QS 19
    (diputuskan pengguna 2026-12-01): TERAPKAN** — (a) `layBadge`
    diperbaiki 6 → 7 lapisan ("5 TERVALIDASI · 2 DRAF": rantai
    al-Gharnathi + pasangan 19↔42); (b) model varian DRAF baru
    `maryamAbdelHaleem` (Abdel Haleem 2020, JQS 22.2, 60–85, naskah
    SOAS): 16 seksi dalam 2 bagian, BUKAN cincin, TIDAK ADA pusat,
    pivotIndex −1; hero 110 → 111. Dossier QS 19 lama §4.2/§7.3
    diperbarui (Abdel Haleem kini sudah dibaca). Entri didelegasikan
    2026-12-01.
32. **QS 19: tambah sub-model cincin Yahya HO + catat inventaris mikro
    HO sebagai DRAF (DISETUJUI pengguna 2026-12-01 14:13 PST; cross-check Gemini 2026-12-01 13/15 COCOK — butir 8 TIDAK COCOK atas klaim keunikan rima ay. 1, butir 15a TIDAK DAPAT DIPERIKSA, butir 11 TERKONFIRMASI 16× (cross-check Agent37 tidak dapat dijalankan — jam gratis habis s.d. 7 Des 2026, digantikan Gemini); diterapkan ke prototipe 2026-12-01 14:45 PST, terverifikasi — hero 112, RING_MODELS 112, hash ar 5/5; dossier `qs19-heavenly-order-parts-2-9.md` §10):** (a) sub-model
    DRAF baru `maryamYahyaHO` — cincin Yahya 12–15, A6 (12) / A6′ (15),
    A7 (13a) / A7′ (14), **pusat A8 = *taqiyyā* (13b)**; diagram HO
    Part 1 kini terbaca visual (arsip
    `hidden_files/ho19-diagrams/part1-ring-yahya-12-15.png`); tampil
    berdampingan dengan sub-model cincin Zakaria yang sudah ada (pusat
    *raḍiyyā* ay. 6), tanpa digabung; atribusi "Heavenly Order,
    Substack Part 1 (2023-05-12)"; skema tetap DRAF (sumber populer,
    §9 K4). (b) Inventaris mikro HO QS 19 (5 struktur Level 1, 10
    struktur Level 2, 3 struktur Level 3, termasuk paralel 16–34a,
    paralel 34b–40, cincin [B] 41–50, cincin [C] 51–58 pusat Adam,
    cincin [B′] 59–65 pusat surga, cincin [A′] 66–98 dengan
    cincin-dalam A18/A19/A18′) dicatat sebagai **detail DRAF
    terverifikasi di bawah varian HO yang sudah ada** — bukan sebagai
    model-model terpisah; pemetaan intra-ayat (34a/34b, 48a/48b,
    49a/49b, 60a/60b, 63a/63b) ditampilkan dengan label klausa HO apa
    adanya, jangan dibulatkan. (c) Label varian HO diperkaya menjadi
    "Heavenly Order (sintesis atas Gökkir 2006; Khan 2019; Alhassen
    2016)" — tanpa mengubah status DRAF. (d) Catatan ay. 1: huruf
    pembuka *kāf-hā-yā-ʿayn-ṣād* di luar cincin makro HO; penjelasan
    HO (Part 11, motif Secrets: rahasia Allah, satu-satunya ayat tanpa
    rima *iyyā*) dicatat sebagai catatan DRAF di varian HO. [Koreksi pencatatan 2026-12-01 (keputusan pengguna 14:32 PST, "Catat motif rahasia + koreksi rima"): motif rahasia dicatat DENGAN koreksi — ay. 1 BUKAN satu-satunya ayat tanpa rima *iyyā*; ay. 34–40 juga tidak berima *iyyā* (terverifikasi dari Tanzil; cross-check Gemini butir 8 TIDAK COCOK atas klaim keunikan lama).] (e) Tidak
    ada kenaikan status apa pun; Zahniser 2021 tetap kosong (ILL
    butir 6). Rekomendasi tim: terima apa adanya — cincin Yahya
    tertahan dulu semata-mata karena diagram gagal dibaca (hambatan
    teknis, bukan hambatan bukti); pasangan ayat terverifikasi visual +
    jangkar Tanzil. Cross-check via sesi Agent37 yang sudah login
    diminta sebelum diterapkan.
33. **Lapisan 2 naik dari "isi DRAF" menjadi "isi TERVALIDASI
    (atribusi) dengan pengecualian tercatat" (DISETUJUI pengguna 2026-12-01 14:13 PST; cross-check Gemini 2026-12-01 40/40 COCOK (klaim +2 penomoran model TIDAK diverifikasi — dicatat di dossier §12, jangkar ★ tidak diubah); diterapkan ke prototipe 2026-12-01 14:48 PST, terverifikasi — 12 string, node --check lolos, hero tetap 112; `ekstraksi-tanasuq-isi-tautan.md` §9):** Isi tautan *Tanasuq
    al-Durar* (Suyuti) untuk 112/113 pasangan surah terverifikasi dari
    teks primer ed. Dar al-Fadilah 2002 (tahqiq 'Ata–Ibrahim) —
    reproduksi majles.alukah.net (dibaca penuh, baris 0–2282) dicek
    silang ke usul.ai per halaman cetak; 145 fragmen ayat yang dikutip
    Suyuti terkonfirmasi pada ayat yang dirujuk (Tanzil v1.1).
    **Pengecualian tercatat:** (a) tautan 49→50 (Hujurat→Qaf) TIDAK
    ADA isi — tidak ada entri Qaf di edisi ini (terverifikasi 3 jalur);
    (b) tautan 78→79 (Naba'→Nazi'at) hanya naql Ibn 'Abbas dari
    naskah "ظ", tanpa "أقول" Suyuti; istinbat muhaqqiq hlm. 150 BUKAN
    Suyuti; (c) tautan 40→41 s.d. 45→46 (Hawamim) hanya tingkat
    kelompok dalam entri Ghafir; (d) tautan 102→103 dan 103→104 hanya
    disebut sepintas dalam entri Takathur, tanpa entri sendiri; (e)
    tautan 83→84 tanpa isi terpisah; (f) halaman cetak per entri: yang
    bertanda ★ sudah dipin persis, sisanya interval antar-jangkar
    (±1–2 hlm) dan perlu dipin bila lab menghendaki sitasi halaman
    persis; (g) 4 anomali nomor ayat tercatat di dossier §7 (2:229,
    3:3, 11:1, 83:1 — "المطففين: 11" adalah kesalahan cetakan
    sendiri). [Koreksi pencatatan 2026-12-01: "3" dikoreksi menjadi "4" — dossier §7 mencatat 4 anomali bernomor (A1–A4) + 1 ambig (A5).] "TERVALIDASI" di sini berarti atribusi terverifikasi
    dari primer yang dibaca langsung, bukan kebenaran skema.
    Cross-check via sesi Agent37 yang sudah login diminta sebelum
    diterapkan.
34. **Pair-list Islahi naik ke TERVALIDASI (atribusi edisi Inggris)
    (DISETUJUI pengguna 2026-12-01 14:13 PST; cross-check Gemini 2026-12-01 25/25 COCOK, nihil TIDAK COCOK, tanpa pasangan eksplisit tambahan; diterapkan ke prototipe 2026-12-01 14:49 PST, terverifikasi — 16 string bersama butir 35, node --check lolos, hero tetap 112; dossier
    `ekstraksi-islahi-pair-list.md` §9):** Daftar pasangan surah
    menurut Islahi naik dari DRAF ke **TERVALIDASI sebagai atribusi
    edisi Inggris** *Tadabbur-i Qur'an* (terj. Saleem; Kayani untuk
    Vol. 1), berdasarkan pembacaan langsung blok pembuka 113 dari 114
    surah. **41 pasangan eksplisit:** 2–3, 6–7, 10–11, 12–13, 16–17,
    18–19, 20–21, 22–23, 25–26, 27–28, 29–30, 31–32, 34–35, 36–37,
    38–39, 42–43, 44–45, 50–51, 52–53, 56–57, 61–62, 67–68, 69–70,
    71–72, 73–74, 75–76, 77–78, 79–80, 81–82, 85–86, 87–88, 89–90,
    91–92, 93–94, 95–96, 97–98, 101–102, 103–104, 105–106, 107–108,
    113–114. **7 relasi suplemen eksplisit:** QS 4→3, 24→23,
    33→Kelompok IV, 49→48, 63→62, 65+66→64 (bersama), 83→82. QS 1
    (al-Fatihah) tetap pengecualian (bukan pasangan). "TERVALIDASI" di
    sini berarti **atribusi terverifikasi dari edisi Inggris yang
    dibaca langsung**, bukan kebenaran teori pasangan. **Catatan yang
    ikut tercatat:** (a) korespondensi istilah Urdu Islahi dengan kata
    "pair"/"counterpart"/"supplement" penerjemah tetap **DRAF** sampai
    naskah Urdu dibaca; (b) pasangan 29–30 bersaksi **satu sisi** (QS
    29 absen dari set 9 volume ini); (c) pasangan 61–62: kata
    "counterpart" hanya dari sisi QS 61; (d) penerjemah Vol. 2, 3, 6
    belum terverifikasi dari halaman judul (diduga Saleem — DRAF);
    Vol. 1 adalah Kayani, bukan Saleem. **Larangan yang tetap
    berlaku:** label "Farahi–Islahi" untuk QS 51 tetap DILARANG;
    Islahi 7 kelompok, Farahi 9 kelompok — jangan disamakan.
    Cross-check via sesi Agent37 yang sudah login diminta sebelum
    diterapkan.
35. **Koreksi terhadap daftar pasangan Mir + status LINK yang tetap
    DRAF (DISETUJUI pengguna 2026-12-01 14:13 PST; cross-check Gemini 2026-12-01 25/25 COCOK (sama dengan butir 34); diterapkan ke prototipe 2026-12-01 14:49 PST, terverifikasi — bersama butir 34, 16 string; dossier
    `ekstraksi-islahi-pair-list.md` §9):** (1) **109–110 bukan pasangan
    eksplisit** — kedua sisi hanya LINK; pasangan ini tetap **DRAF**;
    (2) **4–5 DITOLAK sebagai pasangan** — QS 4 adalah suplemen QS 3,
    QS 5 tanpa relasi; (3) **65–66 DIREKLASIFIKASI** — bukan pasangan
    satu sama lain, melainkan suplemen bersama QS 64; (4) **56–57
    adalah pasangan eksplisit** ("counterpart", Vol. 8, hlm. 167) —
    Mir menempatkan keduanya "tak terjelaskan"; (5) **QS 63 suplemen QS
    62** dan **QS 83 suplemen QS 82** — keduanya eksplisit di primer;
    (6) delapan pasangan "tersirat" Mir yang tersisa dicatat sebagai
    **LINK, tetap DRAF sebagai pasangan**: 8–9 (LINK KUAT), 14–15,
    40–41, 58–59, 99–100, 111–112 (lemah, lewat kutipan Farahi); (7)
    kedua belas surah "tak terjelaskan" Mir (46, 47, 48, 54, 55, 56,
    57, 60, 63, 64, 83, 84) semuanya memiliki relasi primer — tidak
    ada yang kosong. Neraca: daftar eksplisit primer = daftar Mir −
    {109–110} + {56–57} (tetap 41 pasangan).
36. **Koreksi terjemahan ID/EN Minggu 5 (QS 99–105) (DISETUJUI pengguna 2026-12-01 14:13 PST; diterapkan ke prototipe 2026-12-01 14:22 PST, terverifikasi — 37 edit trans: ID 33, EN 4, AR 0; node --check lolos; hero tetap 111; dossier
    `cek-terjemahan-minggu5.md` §5):** Terjemahan ID Minggu 5 hanya
    **3 dari 17 string cocok** dengan Kemenag 2019 cetak (lampiran QS
    99: 0 dari 5) — teks ID dossier adalah campuran Redaksi A 2002 dan
    Quran.com resource 33 saat ini, bukan salinan setia satu edisi
    mana pun; seluruh segmen ID harus diganti dengan teks §5.1 (QS 99,
    100, 102, 103, 104, 105), bukan ditambal per kata. Terjemahan EN
    **15 dari 17 cocok** dengan Saheeh (Quran.com API resource 20);
    3 koreksi EN terbukti di §5.2 (QS 104 A′ dua kesalahan, QS 105 A′
    "hard clay", QS 99 x "has inspired [i.e., commanded]"). Saksi ID:
    buku cetak 2019 via archive.org (teks OCR lengkap; keaslian
    ditriangulasi lewat penanda 2019 QS 2) dikoroborasi situs resmi
    Kemenag dan equran.id. **3 butir mikro belum dapat diputuskan**
    (§8: 100:8 "pada" vs "kepada harta"; 105:5 "(Allah)"; 100:11
    "Mahateliti" vs "Maha Teliti") — butuh cek visual halaman cetak
    fisik; §5.1 memakai bacaan mayoritas digital dengan tanda ⚠.
    Usulan: terapkan koreksi §5.1 + §5.2 ke prototipe; tidak ada
    kenaikan status dari cek ini.

**PERUBAHAN ATAS §9 LAMA (2026-11-30):** butir "Ma'idah: poros 47–50
dipertahankan DRAF sebagai 'hipotesis lab, bukan atribusi Cuypers' (Opsi B)"
**DICABUT dan diganti** butir 17 di atas (Opsi A). Butir-butir §9 lama lainnya
(K4, K1, K2, K3, K6, Anfal, Mu'minun, Nisa', Nur A2, QS 68 DRAF, QS 51 SRA)
tetap berlaku, dengan perubahan tercatat pada butir 1, 6–11, 13–17 di atas:
QS 101 tidak lagi DRAF (butir 1); QS 33 tidak lagi kedua varian DRAF
(butir 10–11); QS 51 SRA bertambah penurunan batas 4|5 Part 1 ke DRAF
(butir 13).

## 10. Keputusan validasi Al-Fatihah (diputuskan pengguna 2026-12-01)
Delapan butir validasi Al-Fatihah disampaikan ke pengguna 2026-11-29
20:45 PST dan disetujui seluruhnya 2026-12-01 08:41 PST ("semuanya
disetujui"). Ini adalah KONFIRMASI atas penanganan standar lab yang
sudah berlaku — BUKAN menaikkan status DRAF menjadi TERVALIDASI.
Tidak ada status DRAF yang berubah menjadi TERVALIDASI oleh keputusan ini.

1. **Encoding dagger alif/maddah Tanzil: DIKUNCI tetap apa adanya, tanpa
   normalisasi.** Sudah §1; konfirmasi saja.
2. **Transliterasi Kemenag (SKB 1987): DIKUNCI sebagai standar lab yang
   konsisten, satu sistem.** Sudah §2; konfirmasi saja.
3. **Edisi terjemahan: DIKUNCI Kemenag Edisi Penyempurnaan 2019 (LPMQ)
   + Inggris Saheeh International.** Sudah §2; konfirmasi saja. Catatan
   "edisi Saheeh masih DRAF" tetap DRAF sampai verifikasi edisi selesai.
4. **Rasm tampilan: lapis utama Utsmani (Tanzil v1.1)** seperti yang sudah
   tampil di prototipe; rasm imla'i sebagai lapis kedua BELUM diputuskan —
   tetap DRAF, jangan diputuskan sendiri.
5. **Tiga akar DRAF ditampilkan sebagai KEDUA PENDAPAT berlabel sumber,
   status tetap DRAF — jangan putuskan satu:** Allah (a-l-h vs ism 'alam);
   aṣ-ṣirāṭ (ṣ-r-ṭ vs serapan Latin *strāta*); ism (s-m-w vs w-s-m).
6. **Nomor jilid/halaman Al-Mishbah Vol. 1 dan Kemenag Juz 1: TETAP DRAF
   sampai dicek ke kitab cetak** — jangan diisi dari ingatan.
7. **Klaim urutan turun / "surah lengkap pertama diturunkan": TETAP TIDAK
   DITAMPILKAN** sampai ada rujukan 'ulūm al-Qur'ān spesifik.
8. **Qiraat selain Hafs: TETAP DRAF; rujukan review yang dicatat:**
   *Kitāb al-Sab'ah*, *al-Taysīr*, *al-Syāṭibiyyah*, *al-Nasyr*,
   *al-Ṭayyibah*, mushaf Warsh/Qālūn. Sudah §6; konfirmasi saja.
