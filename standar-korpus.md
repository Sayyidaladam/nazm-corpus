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
