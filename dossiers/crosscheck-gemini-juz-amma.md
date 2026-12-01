# Cross-check Gemini — Geometri Juz 'Amma (QS 78–114)

- Tanggal: 2026-12-01 10:03–10:06 PST (~4 menit, satu retry setelah error "permission denied" sesaat)
- Akun: ahmadsayyidaladam@mhs.ptiq.ac.id, Google AI Studio, chat BARU (chat lama "Riset Tafsir Al-Baqarah 2:81" hilang karena Temporary dan tidak tersimpan)
- Model: Gemini 3.8 Flash (gemini-3.8-flash), Grounding with Google Search aktif
- Jawaban: 14.583 token, "Response ready"
- **BAHAN PEMBANDING SAJA, BUKAN validasi** — status TERVALIDASI/DRAF hanya berubah lewat bukti primer + keputusan pengguna.
- Caveat: daftar Sources grounding tetap memuat scribd.com (2×) dan youtube.com yang dilarang prompt, plus situs sekunder lain. Nomor halaman diberikan di mana-mana meski diminta jangan mengarang — wajib dicek ke publikasi asli sebelum masuk korpus.

## Hasil per surah

| Surah | Gemini | Catatan |
|---|---|---|
| 78 an-Naba' | COCOK | HO A 1–5 / B 6–16 / C 17–20 / B′ 21–36 / A′ 37–40; al-Biqa'i, al-Suyuti Marasid hlm. 77 |
| 79 an-Nazi'at | COCOK | Cermin genap tanpa poros: A 1–14 / B 15–26 / B′ 27–33 / A′ 34–46 |
| 80 'Abasa | COCOK | A 1–10 / B 11–16 / C 17–23 / C′ 24–32 / B′ 33–37 / A′ 38–42, poros pasangan C/C′ |
| 93 ad-Duha | COCOK | Cuypers AnIsl 34: dua morceau paralel 1–5 // 6–11, bukan cincin |
| 94 asy-Syarh | COCOK | Cuypers: A 1–4 / x 5–6 / A′ 7–8, pusat 5–6 |
| 95 at-Tin | COCOK | Cuypers: pendahuluan 1–3 + A 4–5 / x 6 / A′ 7–8, pusat ay. 6 |
| 96 al-'Alaq | COCOK (sengketa dikonfirmasi) | Cuypers: pendahuluan 1–5 + cincin 6–19 pusat ay. 14; Zellentin 2021 menolak (Klar ed., Routledge, hlm. 54–91); Sinai 2017 mengkritik pasangan 9–13↔15–19; Neuwirth tripartit 1–5/6–8/9–19 |
| 97 al-Qadr | COCOK | Cuypers: paralel (1–3)/(4–5), bukan cincin |
| 98 al-Bayyinah | COCOK | Cuypers: paralel (1–5)/(6–8), bukan cincin |
| 99 az-Zalzalah | COCOK | HO A 1–3 / B 4–6 / A′ 7–8, pusat DIPERSELISIHKAN (HO 4–6 vs AyahGuide ay. 5 vs Quran Architecture linear); Cuypers AnIsl 33: A 1–2 / B 3–4 / x 5 / B′ 6 / A′ 7–8 |
| 100 al-'Adiyat | COCOK | Cuypers: sekuensial 1–5/6–11, bukan cincin; varian HO A 1–5 / B 6–8 / A′ 9–11 |
| 102 at-Takasur | COCOK | Cuypers: linear 1–2/3–5/6–8; varian HO cincin pusat ay. 5 (A 1–2 / B 3–4 / C 5 / B′ 6–7 / A′ 8) |
| 103 al-'Asr | COCOK | Cuypers: antithetis 1–2/3, bukan cincin; varian HO khiasmus tingkat klausa di ay. 3 |
| 104 al-Humazah | COCOK | Cuypers: A 1–4 / x 5 / A′ 6–9, pusat ay. 5; varian HO cermin tanpa pusat |
| 105 al-Fil | PERLU CEK | Skema Cuypers di MIDEO 23 (1997, hlm. 157–196) tetap belum terbaca; DRAF dipertahankan; HO A 1 / B 2 / A′ 3–5 |
| 106 Quraisy | COCOK | Farrin + HO: A 1–2 / x 3 / A′ 4, pusat ay. 3 |
| 107 al-Ma'un | COCOK | Farrin + Cuypers: paralel dua panel A 1 / B 2–3 // A′ 4–6 / B′ 7 |
| 108 al-Kawthar | COCOK | Mini-cincin A 1 / B 2 / A′ 3, pusat ay. 2; sengketa atribusi Divine Speech DINILAI VALID — skema juga dibahas riset linguistik Arab sebelumnya |
| 109 al-Kafirun | PERLU CEK — koreksi terminologi | A 1 / B 2–3 / B′ 4–5 / A′ 6 adalah struktur CERMIN/khiasmus, bukan "paralel" — paralel adalah AB/A′B′. Heavenly Order menyebutnya "Outer Mirror Structure". Label prototipe "PARALEL" perlu diperbaiki menjadi cermin antithetis berpasangan tanpa poros tengah. |
| 110 an-Nasr | TIDAK DICAKUP | Jawaban Gemini melompat dari 109 ke 111 — klaim cincin A 1 / x 2 / A′ 3 pusat ay. 2 belum terperiksa sama sekali. Perlu cross-check susulan. |
| 111 al-Lahab | PERLU CEK — koreksi notasi | Surah hanya 5 ayat; notasi "ABC/CB′A′" menyiratkan 6 elemen tanpa pusat tunggal. Notasi yang benar untuk pusat ay. 3: A 1 / B 2 / C 3 / B′ 4 / A′ 5. |
| 112 al-Ikhlas | COCOK | Varian utama (prompt) = Varian 1 Gemini: A 1 / B 2 / C 3a / B′ 3b / A′ 4, pusat tunggal 3a; varian HO: seluruh ay. 3 sebagai poros berpasangan 3a↔3b (penomoran varian tertukar, isinya cocok) |
| 113 al-Falaq | COCOK | Utama A 1 / B 2 / C 3 / B′ 4 / A′ 5, pusat ay. 3; varian HO A 1 / B 2 / A′ 3–5 |
| 114 an-Nas | COCOK | Farrin hlm. 24–25: paralel dua panel triadik 1–3 // 4–6, bukan cincin |

## Lapisan antar-surah

- **113↔114 — COCOK (tervalidasi atribusi).** al-Razi via Farrin hlm. 24: QS 113 = 1 nama : 3 kejahatan; QS 114 = 3 nama : 1 kejahatan (rasio terbalik). Jalur yang sama di al-Suyuti, Tanasuq hlm. 173 & 180.
- **Dovetail 114↔1 — COCOK substansi, DRAF dipertahankan.** al-Biqa'i jil. 8 hlm. 611 (edisi Dar al-Kutub al-Ilmiyyah): tiga nama di an-Nas (Rabb, Malik, Ilah) ↔ Rabb al-'Alamin, Malik Yawm al-Din, "You alone we worship" di Fatihah; Farrin hlm. 24–25 + Heavenly Order. Gemini mempertahankan DRAF karena nomor halaman bergantung edisi cetak (Kairo 22 jilid vs Beirut 8 jilid).

## Ringkasan

- Tidak ada surah yang ditandai TIDAK COCOK.
- PERLU CEK: QS 105 (Cuypers belum terbaca), QS 109 (perbaiki label "paralel" → cermin), QS 111 (perbaiki notasi → A B C B′ A′).
- Belum diperiksa: QS 110 an-Nasr — perlu cross-check susulan.
- Sengketa yang dikonfirmasi Gemini: QS 96 (tiga arah), QS 99 (pusat), QS 108 (atribusi Divine Speech).
- Lapisan 113↔114 dikonfirmasi; dovetail 114↔1 dikonfirmasi substansinya dengan DRAF dipertahankan karena paginasi edisi.
