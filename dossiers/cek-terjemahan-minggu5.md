# Cek Akhir Terjemahan ID/EN Minggu 5 — vs Kemenag 2019 (cetak) & Saheeh International

**Tugas:** Fase 3 butir 5 (lab geometri Al-Qur'an).
**Tanggal cek:** 2026-12-01 (21:51–21:57 UTC).
**Pemeriksa:** subagen cek terjemahan (Fase 3 butir 5).
**Status berkas ini:** DOSSIER CEK — hanya laporan. **Tidak ada yang diubah** di prototipe, `standar-korpus.md`, atau GitHub.
**Sumber string yang dicek:** `hidden_files/juz-amma-minggu-5.md` §4 (9 model DRAF Minggu 5) dan §8 (lampiran QS 99, di luar gelombang — dicek sekalian, dilabel terpisah).

## Ringkasan putusan

| Kelompok | String ID | String EN | ID COCOK | EN COCOK |
|---|---|---|---|---|
| Minggu 5 (QS 100, 102, 103, 104, 105) | 17 | 17 | **3 / 17** | **15 / 17** |
| Lampiran §8 (QS 99) | 5 | 5 | **0 / 5** | **4 / 5** |
| **Total** | **22** | **22** | **3 / 22** | **19 / 22** |

**Putusan utama:**

1. **Terjemahan ID Minggu 5 hampir seluruhnya TIDAK COCOK dengan Kemenag 2019 cetak.** Hanya 3 dari 17 string ID yang cocok (klausa 103 C, klausa 103 B′, dan 105 B). Sisanya adalah campuran teks lama (Redaksi A 2002 / teks Quran.com resource 33 saat ini) — bukan salinan setia satu edisi mana pun (lihat §6). Dossier sendiri sudah mengakui status DRAF: *"Terjemahan ID/EN: DRAF — wajib verifikasi Kemenag 2019 PDF / Saheeh sebelum masuk prototipe."*
2. **Terjemahan EN Minggu 5 sebagian besar COCOK dengan Saheeh** (Quran.com API resource 20). Hanya **2 string EN yang tidak cocok**, keduanya di segmen akhir: **104 A′** (2 kesalahan: "mounts up to the hearts" dan "Indeed, Hellfire will be closed down") dan **105 A′** (1 kesalahan: "baked clay" vs "hard clay"). Lampiran QS 99 menambah 1 kesalahan EN: **99 x** ("has commanded it" vs "has inspired [i.e., commanded] it").
3. **QS 99 (lampiran) ID seluruhnya tidak cocok** (5/5) — sama polanya: teks lama, bukan 2019.
4. Tiga butir mikro **belum dapat diputuskan** dan butuh cek visual halaman cetak (lihat §8): 100:8 "pada" vs "kepada" harta; 105:5 "(Allah)" dalam OCR cetak vs tidak ada di situs resmi; ejaan 100:11 "Mahateliti" (satu kata) vs "Maha Teliti" (dua kata, equran.id).
5. **Tidak ada string yang naik status dari cek ini.** Ambang §9 standar tetap berlaku; keputusan TERVALIDASI ada di tangan pengguna. Usulan koreksi di §5 adalah **USULAN** — belum diterapkan ke mana pun.

---

## §1 — Inventarisasi sumber terjemahan lokal

| Sumber lokal | Isi | Relevan untuk QS 99–105? |
|---|---|---|
| `hidden_files/bimas-al-baqarah-parsed.json` | Teks Bimas dari situs `quran.kemenag.go.id`, **QS 2 saja** (286 ayat) | **Tidak** — tidak ada ayat Juz 30 |
| `hidden_files/qc3-saheeh.json` | Saheeh International via Quran.com API resource 20, **QS 3 saja** (200 ayat) | **Tidak** |
| `hidden_files/tanzil/quran-uthmani-txt2.txt` | Teks Arab Tanzil v1.1 | Hanya teks Arab — di luar lingkup cek ID/EN ini |
| PDF Kemenag 2019 di workspace | **Tidak ada** | — |
| Snapshot prototipe geometri lokal | `references/spaces/prototipe-geometri-al-qur-an.json` hanya stub (71 karakter) | — |

**Kesimpulan:** tidak ada teks Kemenag 2019 maupun Saheeh untuk QS 99–105 di workspace. Satu-satunya sumber string Minggu 5 adalah dossier `juz-amma-minggu-5.md` itu sendiri. Saksi 2019 dan Saheeh diambil dari web (lihat §2).

## §2 — Saksi yang dipakai

### 2.1 Saksi utama Kemenag 2019 (cetak)

Salinan digital buku cetak resmi di archive.org, item `2019-al-quran-dan-terjemahnya-edisi-2019`:

- Halaman item: `https://archive.org/details/2019-al-quran-dan-terjemahnya-edisi-2019` — "Al-Qur'an dan Terjemahannya (Edisi Penyempurnaan): Kementerian Agama; LPMQ".
- PDF: `https://dn721608.ca.archive.org/0/items/2019-al-quran-dan-terjemahnya-edisi-2019/2019%20-%20Al-Qur%27an%20dan%20Terjemahnya.PDF` — Pengantar mengonfirmasi edisi 2019 (Jakarta, 14 September 2019, Kepala LPMQ Dr. H. Muchlis Muhammad Hanafi; revisi 2016–2019; footnote berkurang 930→763). **Ekstraksi teks PDF ini terpotong di QS 59 (al-Hasyr, hlm. 807, Juz 28) — Juz 30 tidak terjangkau lewat PDF ini.**
- Teks lengkap OCR `_djvu.txt`: `https://archive.org/stream/2019-al-quran-dan-terjemahnya-edisi-2019/2019%20-%20Al-Qur%27an%20dan%20Terjemahnya_djvu.txt` (205.013 baris; QS 99–105 di L194845–195343). OCR berisik (mis. "Our'an" untuk "Qur'an", kata terpenggal lintas baris, tanda hubung hilang: "sedahsyatdahsyatnya", "bersusunsusun") — tetapi baris terjemahan Indonesia terbaca koheren dan **setiap ayat yang dipakai sebagai saksi di bawah dikoroborasi oleh minimal satu sumber independen** (lihat kunci kekuatan saksi).
- **Triangulasi keaslian:** teks djvu QS 2 cocok dengan semua penanda 2019 yang dikenal lab (standar §4): 2:2 "Kitab (Al-Qur'an) ini tidak ada keraguan di dalamnya; (ia merupakan) petunjuk bagi orang yang bertakwa,"; 2:7 "azab yang sangat berat"; 2:10 "azab yang sangat pedih"; 2:13 "orang yang picik akalnya"; 2:14 "setan-setan (para pemimpin)"; 2:15 "terombang-ambing dalam kesesatan".

**Kunci kekuatan saksi** (dipakai di §4 dan Lampiran A): **✓✓** = OCR cetak + situs resmi Kemenag dan/atau equran.id sepakat; **✓** = OCR cetak + mirror sekunder sepakat; **(OCR)** = hanya OCR cetak, belum ada koroborasi independen.

### 2.2 Saksi koroborasi daring (bukan saksi cetak — online ≠ saksi cetak)

- Situs resmi Kemenag: `https://bimasislam.kemenag.go.id/al-quran/az-zalzalah`, `https://bimasislam.kemenag.go.id/al-quran/at-takasur` (Bimas Islam — Ditjen Bimbingan Masyarakat Islam Kemenag RI); `https://simbi.kemenag.go.id/al-quran/al-fil`. Teksnya cocok persis dengan cetak 2019 pada semua ayat yang dicek.
- `https://equran.id/surat/99`, `/surat/100`, `/surat/102`, `/surat/103` (hanya ay. 3 yang terambil), `/surat/104`, `/surat/105` — dibaca langsung 2026-12-01; cocok dengan cetak 2019 kecuali tiga butir mikro di §8.
- Mirror sekunder (hanya koroborasi, bukan saksi): aplikita, santrionline, haibunda.com, harianbasis.co, ibm.ac.id, lib.stainkepri, quran.arina.id, quran.muhammadiyah.or.id, webquran.net, hadits.id.
- **Catatan metodologi:** situs `quran.kemenag.go.id` sendiri adalah SPA (Angular/Next.js) — `browser.open` ke `https://quran.kemenag.go.id/surah/100` gagal ("no extractable content") dan **tidak diulang**, sesuai instruksi. Situs `bimasislam.kemenag.go.id` / `simbi.kemenag.go.id` dipakai sebagai gantinya (branding Kemenag yang sama, teks cocok dengan cetak).

### 2.3 Saksi Saheeh International

Quran.com API v4, resource 20, diambil 2026-12-01 ~21:51–21:52 UTC:

- `https://api.quran.com/api/v4/quran/translations/20?chapter_number={99,100,102,103,104,105}`

Semua teks API di bawah sudah dibersihkan dari penanda catatan kaki (`<sup>`/angka "1") — dossier juga menghilangkan penanda itu; itu **bukan** ketidaksesuaian. Perbedaan ejaan "Allah" (dossier) vs "Allāh" (API) adalah varians ortografis sistematis, **bukan** kesalahan terjemahan — dicatat sebagai putusan konvensi, bukan mismatch konten.

**Caveat edisi Saheeh:** standar §10 mencatat "edisi Saheeh masih DRAF" sampai verifikasi edisi selesai. Saksi di sini adalah teks resource 20 sebagaimana disajikan Quran.com saat ini; apakah ia sama persis dengan satu cetakan Saheeh tertentu belum diverifikasi. Ketiga kesalahan EN di §5 terbukti terhadap saksi web ini; bila pengguna punya cetakan Saheeh, ketiganya layak dicek ulang terhadap cetakan itu sebelum dikunci.

### 2.4 Yang BUKAN saksi (hanya diagnostik)

- Quran.com API resource 33 (`translations/33`) — per peringatan tugas, Redaksi A (2002) **bukan** saksi 2019. Diambil hanya untuk mendiagnosis asal teks dossier (§6). Catatan: resource 33 saat ini menyajikan "keluarga A" (bukan teks 2002 murni — lihat §6), jadi ia tidak boleh dipakai sebagai saksi edisi mana pun.
- Teks "keluarga C" (Redaksi A murni: quran-uni.com, quranpedia.app, tafsirq.com "Kompleks Raja Fahd") — jangan dipakai sebagai saksi 2019.

---

## §3 — Cara membaca §4

- **Yang dicek sebagai kutipan terjemahan hanyalah "Terjemahan segmen" / "Terjemahan klausa" per ayat.** Title, source, modelNote, dan label segmen adalah tulisan lab (parafrasa), bukan kutipan Kemenag/Saheeh — hanya dinilai kesesuaian makna, bukan keverbatim-an (lihat §7).
- **Status:** COCOK = string dossier sama persis dengan saksi (toleransi: tanda baca penggabung antar-ayat, penanda catatan kaki yang dihilangkan, ejaan Allah/Allāh, kapitalisasi di awal gabungan). TIDAK COCOK = ada perbedaan kata/frasa terhadap saksi. TIDAK DAPAT DIPASTIKAN = saksi-saksi saling bertentangan (lihat §8).
- Model HO (`adiyatHO`, `takathurHO`, `asrHO`, `humazahHO`) memakai potongan string yang sama dengan model utama — statusnya mengikuti potongan yang sama dan dicatat sekali, dengan rujukan silang.
- Teks Arab tidak dicek di sini (dossier §5 sudah memverifikasi AR terhadap Tanzil secara program).

---

## §4 — Tabel per segmen

### 4.0 QS 99 — lampiran §8 (di luar Minggu 5; dicek sekalian)

#### QS 99 — A (ay. 1–2)

- **Dossier ID:** "Apabila bumi diguncangkan dengan guncangan yang dahsyat, dan bumi telah mengeluarkan beban-beban berat (yang dikandung)nya,"
- **Kemenag 2019:** "Apabila bumi diguncangkan dengan guncangan yang dahsyat, bumi mengeluarkan isi perutnya," ✓✓
- **Status ID: TIDAK COCOK.** Ay. 1 cocok; ay. 2 seluruhnya berbeda: "dan bumi telah mengeluarkan beban-beban berat (yang dikandung)nya" vs "bumi mengeluarkan isi perutnya".
- **Dossier EN:** "When the earth is shaken with its [final] earthquake and the earth discharges its burdens,"
- **Saheeh:** v1 "When the earth is shaken with its [final] earthquake" + v2 "And the earth discharges its burdens."
- **Status EN: COCOK.**

#### QS 99 — B (ay. 3–4)

- **Dossier ID:** "dan manusia bertanya, 'Apa yang terjadi pada bumi ini?' Pada hari itu bumi menyampaikan beritanya,"
- **Kemenag 2019:** "dan manusia bertanya, "Apa yang terjadi dengannya (bumi)?" Pada hari itu (bumi) menyampaikan berita (tentang apa yang diperbuat manusia di atasnya)" ✓✓
- **Status ID: TIDAK COCOK.** Ay. 3: "'Apa yang terjadi pada bumi ini?'" vs "'Apa yang terjadi dengannya (bumi)?'". Ay. 4: "bumi menyampaikan beritanya" vs "(bumi) menyampaikan berita (tentang apa yang diperbuat manusia di atasnya)".
- **Dossier EN:** "And man says, 'What is [wrong] with it?' That Day, it will report its news,"
- **Saheeh:** v3 "And man says, "What is [wrong] with it?"" + v4 "That Day, it will report its news"
- **Status EN: COCOK.**

#### QS 99 — x (ay. 5)

- **Dossier ID:** "karena sesungguhnya Tuhanmu telah memerintahkan (yang demikian itu) padanya."
- **Kemenag 2019:** "karena sesungguhnya Tuhanmu telah memerintahkan (yang demikian itu) kepadanya." ✓✓
- **Status ID: TIDAK COCOK.** "padanya" vs "kepadanya".
- **Dossier EN:** "Because your Lord has commanded it."
- **Saheeh:** "Because your Lord has inspired [i.e., commanded] it."
- **Status EN: TIDAK COCOK.** Dossier menghilangkan "has inspired [i.e., ...]".

#### QS 99 — B′ (ay. 6)

- **Dossier ID:** "Pada hari itu manusia keluar dari kuburnya dalam keadaan berkelompok-kelompok, untuk diperlihatkan kepada mereka (balasan) semua perbuatannya."
- **Kemenag 2019:** "Pada hari itu manusia keluar (dari kuburnya) dalam keadaan terpencar untuk diperlihatkan kepada mereka (balasan) semua perbuatan mereka." ✓✓
- **Status ID: TIDAK COCOK.** "keluar dari kuburnya" vs "keluar (dari kuburnya)"; "dalam keadaan berkelompok-kelompok" vs "dalam keadaan terpencar"; "semua perbuatannya" vs "semua perbuatan mereka".
- **Dossier EN:** "That Day, the people will depart separated [into categories] to be shown [the result of] their deeds."
- **Saheeh:** "That Day, the people will depart separated [into categories] to be shown [the result of] their deeds."
- **Status EN: COCOK.**

#### QS 99 — A′ (ay. 7–8)

- **Dossier ID:** "Maka barangsiapa mengerjakan kebaikan seberat zarrah, niscaya dia akan melihat (balasan)nya. Dan barangsiapa mengerjakan kejahatan seberat zarrah, niscaya dia akan melihat (balasan)nya."
- **Kemenag 2019:** "Siapa yang mengerjakan kebaikan seberat zarah, dia akan melihat (balasan)-nya. Siapa yang mengerjakan kejahatan seberat zarah, dia akan melihat (balasan)-nya." ✓✓
- **Status ID: TIDAK COCOK.** "Maka barangsiapa" vs "Siapa"; "zarrah" (dua r) vs "zarah" (satu r — dikoroborasi aplikita); "niscaya dia akan melihat" vs "dia akan melihat"; "(balasan)nya" vs "(balasan)-nya".
- **Dossier EN:** "So whoever does an atom's weight of good will see it, and whoever does an atom's weight of evil will see it."
- **Saheeh:** v7 "So whoever does an atom's weight of good will see it." + v8 "And whoever does an atom's weight of evil will see it."
- **Status EN: COCOK** (perbedaan hanya kapitalisasi "and whoever" saat penggabungan).

### 4.1 QS 100 — `adiyat` (§4.1) dan `adiyatHO` (§4.2, potongan yang sama)

#### QS 100 — A (ay. 1–5)

- **Dossier ID:** "Demi kuda perang yang berlari kencang dengan terengah-engah, dan kuda yang mencetuskan api dengan pukulan (kuku kakinya), dan kuda yang menyerang dengan tiba-tiba pada waktu pagi, sehingga menerbangkan debu, lalu menyerbu ke tengah-tengah kumpulan musuh,"
- **Kemenag 2019:** "Demi kuda-kuda perang yang berlari kencang terengah-engah, yang memercikkan bunga api (dengan entakan kakinya), yang menyerang (dengan tiba-tiba) pada waktu pagi, sehingga menerbangkan debu, lalu menyerbu ke tengah-tengah kumpulan musuh," ✓✓
- **Status ID: TIDAK COCOK.** Ay. 1: "kuda perang … dengan terengah-engah" vs "kuda-kuda perang … terengah-engah". Ay. 2: "dan kuda yang mencetuskan api dengan pukulan (kuku kakinya)" vs "yang memercikkan bunga api (dengan entakan kakinya)". Ay. 3: "dan kuda yang menyerang dengan tiba-tiba pada waktu pagi" vs "yang menyerang (dengan tiba-tiba) pada waktu pagi" (tanpa "dan kuda"; "(dengan tiba-tiba)" dalam kurung). Ay. 4–5 cocok.
- **Dossier EN:** "By the racers, panting, and the producers of sparks [when] striking, and the chargers at dawn, stirring up thereby [clouds of] dust, arriving thereby in the center collectively,"
- **Saheeh:** v1 "By the racers, panting," + v2 "And the producers of sparks [when] striking," + v3 "And the chargers at dawn," + v4 "Stirring up thereby [clouds of] dust," + v5 "Arriving thereby in the center collectively,"
- **Status EN: COCOK.**

#### QS 100 — B (ay. 6–11)

- **Dossier ID:** "sungguh, manusia itu sangat ingkar, (tidak bersyukur) kepada Tuhannya, dan sesungguhnya dia (manusia) menyaksikan (mengakui) keingkarannya, dan sesungguhnya cintanya kepada harta benar-benar berlebihan. Maka tidakkah dia mengetahui apabila apa yang di dalam kubur dikeluarkan, dan apa yang tersimpan di dalam dada dilahirkan? Sungguh, Tuhan mereka pada hari itu Maha Mengetahui keadaan mereka."
- **Kemenag 2019:** "sesungguhnya manusia itu sangatlah ingkar kepada Tuhannya. Sesungguhnya dia benar-benar menjadi saksi atas hal itu (keingkarannya). Sesungguhnya cintanya pada harta benar-benar berlebihan. Maka, tidakkah dia mengetahui (apa yang akan dialaminya) apabila dikeluarkan apa yang ada di dalam kubur dan ditampakkan apa yang tersimpan di dalam dada? Sesungguhnya Tuhan mereka pada hari itu benar-benar Mahateliti terhadap (keadaan) mereka." ✓✓ (kecuali butir 100:8, lihat §8)
- **Status ID: TIDAK COCOK.** Ay. 6 seluruhnya berbeda ("sungguh … (tidak bersyukur)" vs "sesungguhnya … sangatlah ingkar"). Ay. 7 berbeda ("dia (manusia) menyaksikan (mengakui) keingkarannya" vs "dia benar-benar menjadi saksi atas hal itu (keingkarannya)"). Ay. 8: "kepada harta" vs "pada harta" — **belum dapat dipastikan** (§8 butir a). Ay. 9 berbeda ("apabila apa yang di dalam kubur dikeluarkan" vs "(apa yang akan dialaminya) apabila dikeluarkan apa yang ada di dalam kubur"). Ay. 10: "dilahirkan" vs "ditampakkan". Ay. 11: "Sungguh, Tuhan mereka pada hari itu Maha Mengetahui keadaan mereka" vs "Sesungguhnya Tuhan mereka pada hari itu benar-benar Mahateliti terhadap (keadaan) mereka".
- **Dossier EN:** "Indeed mankind, to his Lord, is ungrateful. And indeed, he is to that a witness. And indeed he is, in love of wealth, intense. But does he not know that when the contents of the graves are scattered and that within the breasts is obtained, indeed, their Lord with them, that Day, is [fully] Aware."
- **Saheeh:** v6 "Indeed mankind, to his Lord, is ungrateful." + v7 "And indeed, he is to that a witness." + v8 "And indeed he is, in love of wealth, intense." + v9 "But does he not know that when the contents of the graves are scattered" + v10 "And that within the breasts is obtained," + v11 "Indeed, their Lord with them, that Day, is [fully] Aware."
- **Status EN: COCOK.**

### 4.2 QS 102 — `takathur` (§4.3) dan `takathurHO` (§4.4, potongan yang sama)

#### QS 102 — A (ay. 1–2)

- **Dossier ID:** "Bermegah-megahan telah melalaikan kamu, sampai kamu masuk ke dalam kubur."
- **Kemenag 2019:** "Berbangga-bangga dalam memperbanyak (dunia) telah melalaikanmu sampai kamu masuk ke dalam kubur." ✓✓
- **Status ID: TIDAK COCOK.** Ay. 1: "Bermegah-megahan telah melalaikan kamu" vs "Berbangga-bangga dalam memperbanyak (dunia) telah melalaikanmu". Ay. 2 cocok.
- **Dossier EN:** "Competition in [worldly] increase diverts you until you visit the graveyards."
- **Saheeh:** v1 "Competition in [worldly] increase diverts you" + v2 "Until you visit the graveyards."
- **Status EN: COCOK.**

#### QS 102 — B (ay. 3–5)

- **Dossier ID:** "Sekali-kali tidak! Kelak kamu akan mengetahui (akibat perbuatanmu itu), kemudian sekali-kali tidak! Kelak kamu akan mengetahui. Sekali-kali tidak! Sekiranya kamu mengetahui dengan pasti,"
- **Kemenag 2019:** "Sekali-kali tidak! Kelak kamu akan mengetahui (akibat perbuatanmu itu). Sekali-kali tidak (jangan melakukan itu)! Kelak kamu akan mengetahui (akibatnya). Sekali-kali tidak (jangan melakukan itu)! Sekiranya kamu mengetahui dengan pasti, (niscaya kamu tidak akan melakukannya)." ✓✓
- **Status ID: TIDAK COCOK.** Ay. 3 cocok (selain tanda baca gabung). Ay. 4: dossier menambahkan "kemudian" di awal dan menghilangkan "(jangan melakukan itu)!" serta "(akibatnya)". Ay. 5: dossier menghilangkan "(jangan melakukan itu)!" dan klausa penutup "(niscaya kamu tidak akan melakukannya)".
- **Dossier EN:** "No! You are going to know. Then, no! You are going to know. No! If you only knew with knowledge of certainty..."
- **Saheeh:** v3 "No! You are going to know." + v4 "Then, no! You are going to know." + v5 "No! If you only knew with knowledge of certainty..."
- **Status EN: COCOK.**

#### QS 102 — C (ay. 6–8)

- **Dossier ID:** "niscaya kamu benar-benar akan melihat (neraka) Jahim, kemudian kamu benar-benar akan melihatnya dengan mata kepala sendiri, kemudian kamu benar-benar akan ditanya pada hari itu tentang kenikmatan (yang megah di dunia itu)."
- **Kemenag 2019:** "Pasti kamu benar-benar akan melihat (neraka) Jahim. Kemudian, kamu pasti benar-benar akan melihatnya dengan ainulyakin. Kemudian, kamu pasti benar-benar akan ditanya pada hari itu tentang kenikmatan (yang megah di dunia itu)." ✓✓
- **Status ID: TIDAK COCOK.** Ay. 6: "niscaya" vs "Pasti". Ay. 7: "dengan mata kepala sendiri" vs "dengan ainulyakin", dan dossier menghilangkan "pasti". Ay. 8: dossier menghilangkan "pasti" ("kemudian kamu benar-benar" vs "Kemudian, kamu pasti benar-benar").
- **Dossier EN:** "You will surely see the Hellfire. Then you will surely see it with the eye of certainty. Then you will surely be asked that Day about pleasure."
- **Saheeh:** v6 "You will surely see the Hellfire." + v7 "Then you will surely see it with the eye of certainty." + v8 "Then you will surely be asked that Day about pleasure."
- **Status EN: COCOK.**

### 4.3 QS 103 — `asr` (§4.5) dan `asrHO` (§4.6, klausa)

#### QS 103 — A (ay. 1–2)

- **Dossier ID:** "Demi masa, sungguh, manusia berada dalam kerugian,"
- **Kemenag 2019:** "Demi masa, sesungguhnya manusia benar-benar berada dalam kerugian," ✓
- **Status ID: TIDAK COCOK.** Ay. 2: "sungguh, manusia berada dalam kerugian" vs "sesungguhnya manusia benar-benar berada dalam kerugian".
- **Dossier EN:** "By time, indeed, mankind is in loss,"
- **Saheeh:** v1 "By time," + v2 "Indeed, mankind is in loss,"
- **Status EN: COCOK.**

#### QS 103 — B (ay. 3)

- **Dossier ID:** "kecuali orang-orang yang beriman dan mengerjakan kebajikan serta saling menasihati untuk kebenaran dan saling menasihati untuk kesabaran."
- **Kemenag 2019:** "kecuali orang-orang yang beriman dan beramal saleh serta saling menasihati untuk kebenaran dan kesabaran." ✓✓
- **Status ID: TIDAK COCOK.** "mengerjakan kebajikan" vs "beramal saleh"; "saling menasihati untuk kebenaran dan saling menasihati untuk kesabaran" (ganda) vs "saling menasihati untuk kebenaran dan kesabaran" (tunggal — satu "saling menasihati" mengikat keduanya).
- **Dossier EN:** "Except for those who have believed and done righteous deeds and advised each other to truth and advised each other to patience."
- **Saheeh:** "Except for those who have believed and done righteous deeds and advised each other to truth and advised each other to patience."
- **Status EN: COCOK.**

#### QS 103 — klausa `asrHO` (§4.6, potongan ay. 3)

- **C ID** "kecuali orang-orang yang beriman" / EN "Except for those who have believed" — **COCOK** (substring persis dari ay. 3 di kedua edisi).
- **C′ ID** "dan mengerjakan kebajikan" / EN "and done righteous deeds" — **ID TIDAK COCOK** ("mengerjakan kebajikan" vs 2019 "dan beramal saleh"); **EN COCOK**.
- **B′ ID** "serta saling menasihati untuk kebenaran" / EN "and advised each other to truth" — **COCOK** (substring persis dari ay. 3 di kedua edisi).
- **A′ ID** "dan saling menasihati untuk kesabaran" / EN "and advised each other to patience" — **ID TIDAK COCOK** (teks 2019 hanya punya satu "saling menasihati" — "…serta saling menasihati untuk kebenaran dan kesabaran"; potongan ini mengulang "saling menasihati" yang tidak ada dalam teks 2019); **EN COCOK** (Saheeh memang mengulang "advised each other" dua kali).
- **Catatan:** keempat potongan ID yang benar (usulan §5) bila digabung kembali menghasilkan persis ay. 3 2019: "kecuali orang-orang yang beriman dan beramal saleh serta saling menasihati untuk kebenaran dan kesabaran."

### 4.4 QS 104 — `humazah` (§4.7) dan `humazahHO` (§4.8, potongan yang sama)

#### QS 104 — A (ay. 1–4)

- **Dossier ID:** "Celakalah bagi setiap pengumpat dan pencela, yang mengumpulkan harta dan menghitung-hitungnya, dia (manusia) mengira bahwa hartanya itu dapat mengekalkannya. Sekali-kali tidak! Pasti dia akan dilemparkan ke dalam (neraka) Hutamah."
- **Kemenag 2019:** "Celakalah setiap pengumpat lagi pencela yang mengumpulkan harta dan menghitung-hitungnya. Dia (manusia) mengira bahwa hartanya dapat mengekalkannya. Sekali-kali tidak! Pasti dia akan dilemparkan ke dalam (neraka) Hutamah." ✓✓
- **Status ID: TIDAK COCOK.** Ay. 1: "Celakalah bagi setiap pengumpat dan pencela" vs "Celakalah setiap pengumpat lagi pencela" ("bagi" tambahan; "dan" vs "lagi"). Ay. 3: "hartanya itu dapat" vs "hartanya dapat" ("itu" tambahan). Ay. 2 dan ay. 4 cocok.
- **Dossier EN:** "Woe to every scorner and mocker who collects wealth and [continuously] counts it. He thinks that his wealth will make him immortal. No! He will surely be thrown into the Crusher."
- **Saheeh:** v1 "Woe to every scorner and mocker" + v2 "Who collects wealth and [continuously] counts it." + v3 "He thinks that his wealth will make him immortal." + v4 "No! He will surely be thrown into the Crusher."
- **Status EN: COCOK.**

#### QS 104 — x (ay. 5)

- **Dossier ID:** "Dan tahukah kamu apakah (neraka) Hutamah itu?"
- **Kemenag 2019:** "Tahukah kamu apakah (neraka) Hutamah?" ✓✓
- **Status ID: TIDAK COCOK.** Dossier menambahkan "Dan" di awal dan "itu" di akhir.
- **Dossier EN:** "And what can make you know what is the Crusher?"
- **Saheeh:** "And what can make you know what is the Crusher?"
- **Status EN: COCOK.**

#### QS 104 — A′ (ay. 6–9)

- **Dossier ID:** "(Yaitu) api (azab) Allah yang dinyalakan, yang (membakar) sampai ke hati. Sungguh, api itu ditutup rapat atas (diri) mereka, (sedangkan mereka itu) diikat pada tiang-tiang yang panjang."
- **Kemenag 2019:** "(Ia adalah) api (azab) Allah yang dinyalakan yang (membakar) naik sampai ke hati. Sesungguhnya dia (api itu) tertutup rapat (sebagai hukuman) atas mereka, (sedangkan mereka) diikat pada tiang-tiang yang panjang." ✓✓
- **Status ID: TIDAK COCOK.** Ay. 6: "(Yaitu)" vs "(Ia adalah)". Ay. 7: "sampai ke hati" vs "naik sampai ke hati". Ay. 8: "Sungguh, api itu ditutup rapat atas (diri) mereka," vs "Sesungguhnya dia (api itu) tertutup rapat (sebagai hukuman) atas mereka,". Ay. 9: "(sedangkan mereka itu)" vs "(sedangkan mereka)".
- **Dossier EN:** "It is the fire of Allah, [eternally] fueled, which mounts up to the hearts. Indeed, Hellfire will be closed down upon them in extended columns."
- **Saheeh:** v6 "It is the fire of Allāh, [eternally] fueled," + v7 "Which mounts directed at the hearts." + v8 "Indeed, it [i.e., Hellfire] will be closed down upon them" + v9 "In extended columns."
- **Status EN: TIDAK COCOK (2 kesalahan).** (1) "which mounts up to the hearts" vs "Which mounts directed at the hearts" — dossier memakai redaksi Saheeh lama. (2) "Indeed, Hellfire will be closed down" vs "Indeed, it [i.e., Hellfire] will be closed down" — dossier menghilangkan "it [i.e., …]" dan menjadikan "Hellfire" subjek kalimat.

### 4.5 QS 105 — `fil` (§4.9)

#### QS 105 — A (ay. 1)

- **Dossier ID:** "Tidakkah engkau (Muhammad) perhatikan bagaimana Tuhanmu telah bertindak terhadap pasukan bergajah?"
- **Kemenag 2019:** "Tidakkah engkau (Nabi Muhammad) memperhatikan bagaimana Tuhanmu telah bertindak terhadap pasukan bergajah?" ✓✓
- **Status ID: TIDAK COCOK.** "(Muhammad) perhatikan" vs "(Nabi Muhammad) memperhatikan".
- **Dossier EN:** "Have you not considered, [O Muhammad], how your Lord dealt with the companions of the elephant?"
- **Saheeh:** "Have you not considered, [O Muḥammad], how your Lord dealt with the companions of the elephant?"
- **Status EN: COCOK** (selain diakritik Muḥammad).

#### QS 105 — B (ay. 2)

- **Dossier ID:** "Bukankah Dia telah menjadikan tipu daya mereka itu sia-sia?"
- **Kemenag 2019:** "Bukankah Dia telah menjadikan tipu daya mereka itu sia-sia?" ✓✓
- **Status ID: COCOK.** (Satu-satunya string ID Minggu 5 yang cocok penuh selain dua klausa 103.)
- **Dossier EN:** "Did He not make their plan into misguidance?"
- **Saheeh:** "Did He not make their plan into misguidance?"
- **Status EN: COCOK.**

#### QS 105 — A′ (ay. 3–5)

- **Dossier ID:** "Dan Dia mengirimkan kepada mereka burung yang berbondong-bondong, yang melempari mereka dengan batu dari tanah liat yang dibakar, sehingga mereka dijadikan-Nya seperti daun-daun yang dimakan (ulat)."
- **Kemenag 2019:** "Dia mengirimkan kepada mereka burung yang berbondong-bondong yang melempari mereka dengan batu dari tanah liat yang dibakar, sehingga Dia menjadikan mereka seperti daun-daun yang dimakan (ulat)." ✓✓ (kecuali butir 105:5, lihat §8)
- **Status ID: TIDAK COCOK.** Ay. 3: "Dan Dia mengirimkan" vs "Dia mengirimkan" ("Dan" tambahan). Ay. 4 cocok. Ay. 5: "sehingga mereka dijadikan-Nya" (pasif) vs "sehingga Dia menjadikan mereka" (aktif).
- **Dossier EN:** "And He sent against them birds in flocks, striking them with stones of baked clay, and He made them like eaten straw."
- **Saheeh:** v3 "And He sent against them birds in flocks," + v4 "Striking them with stones of hard clay," + v5 "And He made them like eaten straw."
- **Status EN: TIDAK COCOK (1 kesalahan).** Ay. 4: "stones of baked clay" vs "stones of hard clay".

---

## §5 — Daftar ketidaksesuaian terbukti + USULAN KOREKSI (belum diterapkan)

Konvensi: tanda baca penggabung antar-ayat (koma setelah ayat yang bersambung) mengikuti gaya dossier; itu konvensi lab, bukan bagian kutipan. Tanda ⚠ menandai butir yang masih menunggu cek visual cetak (§8).

### 5.1 Koreksi ID (Kemenag 2019 cetak)

**QS 99 — A (ay. 1–2):**
> "Apabila bumi diguncangkan dengan guncangan yang dahsyat, bumi mengeluarkan isi perutnya,"

**QS 99 — B (ay. 3–4):**
> "dan manusia bertanya, "Apa yang terjadi dengannya (bumi)?" Pada hari itu (bumi) menyampaikan berita (tentang apa yang diperbuat manusia di atasnya)"

**QS 99 — x (ay. 5):**
> "karena sesungguhnya Tuhanmu telah memerintahkan (yang demikian itu) kepadanya."

**QS 99 — B′ (ay. 6):**
> "Pada hari itu manusia keluar (dari kuburnya) dalam keadaan terpencar untuk diperlihatkan kepada mereka (balasan) semua perbuatan mereka."

**QS 99 — A′ (ay. 7–8):**
> "Siapa yang mengerjakan kebaikan seberat zarah, dia akan melihat (balasan)-nya. Siapa yang mengerjakan kejahatan seberat zarah, dia akan melihat (balasan)-nya."

**QS 100 — A (ay. 1–5):**
> "Demi kuda-kuda perang yang berlari kencang terengah-engah, yang memercikkan bunga api (dengan entakan kakinya), yang menyerang (dengan tiba-tiba) pada waktu pagi, sehingga menerbangkan debu, lalu menyerbu ke tengah-tengah kumpulan musuh,"

**QS 100 — B (ay. 6–11):** ⚠ butir 100:8 (lihat §8a)
> "sesungguhnya manusia itu sangatlah ingkar kepada Tuhannya. Sesungguhnya dia benar-benar menjadi saksi atas hal itu (keingkarannya). Sesungguhnya cintanya pada harta benar-benar berlebihan. Maka, tidakkah dia mengetahui (apa yang akan dialaminya) apabila dikeluarkan apa yang ada di dalam kubur dan ditampakkan apa yang tersimpan di dalam dada? Sesungguhnya Tuhan mereka pada hari itu benar-benar Mahateliti terhadap (keadaan) mereka."

**QS 102 — A (ay. 1–2):**
> "Berbangga-bangga dalam memperbanyak (dunia) telah melalaikanmu sampai kamu masuk ke dalam kubur."

**QS 102 — B (ay. 3–5):**
> "Sekali-kali tidak! Kelak kamu akan mengetahui (akibat perbuatanmu itu). Sekali-kali tidak (jangan melakukan itu)! Kelak kamu akan mengetahui (akibatnya). Sekali-kali tidak (jangan melakukan itu)! Sekiranya kamu mengetahui dengan pasti, (niscaya kamu tidak akan melakukannya)."

**QS 102 — C (ay. 6–8):**
> "Pasti kamu benar-benar akan melihat (neraka) Jahim. Kemudian, kamu pasti benar-benar akan melihatnya dengan ainulyakin. Kemudian, kamu pasti benar-benar akan ditanya pada hari itu tentang kenikmatan (yang megah di dunia itu)."

**QS 103 — A (ay. 1–2):**
> "Demi masa, sesungguhnya manusia benar-benar berada dalam kerugian,"

**QS 103 — B (ay. 3):**
> "kecuali orang-orang yang beriman dan beramal saleh serta saling menasihati untuk kebenaran dan kesabaran."

**QS 103 — klausa `asrHO`:** C "kecuali orang-orang yang beriman" (tetap); **C′ → "dan beramal saleh"**; B′ "serta saling menasihati untuk kebenaran" (tetap); **A′ → "dan kesabaran"**.

**QS 104 — A (ay. 1–4):**
> "Celakalah setiap pengumpat lagi pencela yang mengumpulkan harta dan menghitung-hitungnya. Dia (manusia) mengira bahwa hartanya dapat mengekalkannya. Sekali-kali tidak! Pasti dia akan dilemparkan ke dalam (neraka) Hutamah."

**QS 104 — x (ay. 5):**
> "Tahukah kamu apakah (neraka) Hutamah?"

**QS 104 — A′ (ay. 6–9):**
> "(Ia adalah) api (azab) Allah yang dinyalakan yang (membakar) naik sampai ke hati. Sesungguhnya dia (api itu) tertutup rapat (sebagai hukuman) atas mereka, (sedangkan mereka) diikat pada tiang-tiang yang panjang."

**QS 105 — A (ay. 1):**
> "Tidakkah engkau (Nabi Muhammad) memperhatikan bagaimana Tuhanmu telah bertindak terhadap pasukan bergajah?"

**QS 105 — B (ay. 2):** sudah COCOK — tidak ada koreksi.

**QS 105 — A′ (ay. 3–5):** ⚠ butir 105:5 (lihat §8b)
> "Dia mengirimkan kepada mereka burung yang berbondong-bondong yang melempari mereka dengan batu dari tanah liat yang dibakar, sehingga Dia menjadikan mereka seperti daun-daun yang dimakan (ulat)."

### 5.2 Koreksi EN (Saheeh International, Quran.com API resource 20)

**QS 99 — x (ay. 5):**
> "Because your Lord has inspired [i.e., commanded] it."

**QS 104 — A′ (ay. 6–9):**
> "It is the fire of Allah, [eternally] fueled, which mounts directed at the hearts. Indeed, it [i.e., Hellfire] will be closed down upon them in extended columns."

**QS 105 — A′ (ay. 3–5):**
> "And He sent against them birds in flocks, striking them with stones of hard clay, and He made them like eaten straw."

**Catatan ejaan:** "Allah" (dossier) vs "Allāh" (API) dibiarkan mengikuti konvensi lab yang berlaku; bukan bagian dari koreksi di atas.

---

## §6 — Diagnostik: dari mana teks ID dossier berasal?

Teks ID dossier **bukan salinan setia satu edisi mana pun**. Ia adalah campuran (patchwork) dari sedikitnya dua sumber daring, dengan jejak yang dapat ditunjukkan ayat per ayat pada QS 100:

| Ayat | Dossier | Cocok dengan | Bukan 2019 | Bukan 2002 murni |
|---|---|---|---|---|
| 100:1 | "Demi kuda perang … dengan terengah-engah" | quran-uni (snapshot resource 33 lama) | "kuda-kuda perang … terengah-engah" | — |
| 100:2 | "mencetuskan api dengan pukulan (kuku kakinya)" | quran-uni / Redaksi A 2002 | "memercikkan bunga api (dengan entakan kakinya)" | — |
| 100:6 | "sungguh … (tidak bersyukur)" | Quran.com API resource 33 **saat ini** | "sangatlah ingkar" | "tidak berterima kasih" |
| 100:10 | "dilahirkan" | Redaksi A 2002 | "ditampakkan" | — |
| 100:11 | "Maha Mengetahui" | Redaksi A 2002 | "Mahateliti" | — |

Pola yang sama di surah lain: QS 102 C ID ("niscaya … dengan mata kepala sendiri") adalah teks 2002 murni; QS 102 B ID mencampur 2019 (ay. 3) dengan 2002 (ay. 4–5, "kemudian" + tanpa "(jangan melakukan itu)"); QS 103 B ID ("mengerjakan kebajikan", "saling menasihati" ganda) tidak cocok dengan edisi mana pun yang ditemukan — kemungkinan parafrasa bebas; QS 99 ID seluruhnya teks lama ("beban-beban berat (yang dikandung)nya", "berkelompok-kelompok", "barangsiapa … zarrah, niscaya").

**Keluarga teks yang ditemukan (untuk arsip lab):**

- **Keluarga B — Kemenag 2019 cetak (saksi yang dikunci):** 100:6 "sesungguhnya manusia itu sangatlah ingkar"; 102:1 "Berbangga-bangga dalam memperbanyak (dunia) telah melalaikanmu"; 102:7 "dengan ainulyakin"; 103:3 "beramal saleh … saling menasihati untuk kebenaran dan kesabaran"; 104:6 "(Ia adalah) api (azab) Allah yang dinyalakan".
- **Keluarga A — Quran.com resource 33 saat ini:** 100:6 "sungguh, manusia itu sangat ingkar, (tidak bersyukur)"; 100:10 "dan apa yang tersimpan di dalam dada dikeluarkan?"; 100:11 "Mahateliti". Bukan 2002 murni, bukan 2019.
- **Keluarga C — Redaksi A 2002 murni:** 100:6 "sesungguhnya manusia itu sangat ingkar, tidak berterima kasih kepada Tuhannya,"; 103:2 "Sesungguhnya manusia itu benar-benar dalam kerugian,"; 103:3 "kecuali orang-orang yang beriman dan mengerjakan amal saleh dan nasehat menasehati supaya mentaati kebenaran dan nasehat menasehati supaya menetapi kesabaran."; 104:1 "Kecelakaanlah bagi setiap pengumpat lagi pencela,"; 104:5 "Dan tahukah kamu apa Huthamah itu?".

**Implikasi:** teks ID Minggu 5 (dan lampiran QS 99) harus diganti seluruhnya dengan teks §5.1 — perbaikan tambal-sulam per kata tidak cukup, karena hampir setiap segmen mengandung unsur dari edisi yang salah.

**Diagnostik EN:** ketiga kesalahan EN (104 A′ "mounts up to the hearts", 105 A′ "baked clay", 99 x "has commanded it") diduga berasal dari cetakan/redaksi Saheeh lama atau campuran dengan terjemahan lain ("stones of baked clay" adalah redaksi Yusuf Ali yang terkenal). Tidak dapat dipastikan tanpa cetakan Saheeh pembanding — dicatat sebagai dugaan, bukan temuan.

---

## §7 — String yang TIDAK dapat diperiksa (dengan alasan)

### 7.1 Tulisan lab, bukan kutipan terjemahan (tidak dapat diverifikasi sebagai kutipan)

String-string ini ditulis oleh tim lab (parafrasa/penamaan), bukan kutipan Kemenag/Saheeh, sehingga **tidak ada saksi yang dapat membenarkan atau menyalahkan verbatim-nya**. Yang bisa dinilai hanyalah kewajaran maknanya terhadap terjemahan resmi — dan tidak ditemukan penyimpangan makna yang kasar pada sampel yang dibaca.

| Jenis string | Jumlah | Keterangan |
|---|---|---|
| Title ID/EN (9 model §4) | 18 | Nama model lab, mis. "Model Cincin QS 100 — al-'Adiyat (Cuypers, AnIsl 33)" / "Ring Model QS 100 — al-'Adiyat (Cuypers, AnIsl 33)" |
| Source ID/EN (9 model §4) | 18 | Sitasi sumber, mis. "Cuypers, AnIsl 33 (1999) §1.2, hlm. 38–41" — sitasi, bukan terjemahan |
| ModelNote ID/EN (9 model §4 + QS 99 §8) | 20 | Catatan lab, mis. "Model cincin Cuypers … bagian A′ … menutup dengan penghakiman" |
| Label segmen ID/EN (§4: 31 segmen; §8: 5 segmen) | 72 | Label parafrasa lab, mis. "Sumpah atas kuda perang", "Apodosis: ingkarnya manusia dan penghakiman" |
| **Total** | **128** | |

Catatan khusus:

- Label `takathurHO` C: "Seandainya kamu tahu dengan ilmu yakin" — memakai "ilmu yakin" (glosa harfiah 'ilm al-yaqīn), sedangkan 2019 memakai "dengan pasti". Sebagai label parafrasa ini dapat diterima; sebagai kutipan ia salah — tetapi ia **bukan** kutipan, jadi tidak dihitung sebagai ketidaksesuaian.
- Kutipan Inggris di §2.5 dossier ("Have you not considered how your Lord dealt with the companions of the elephant?") adalah parafrasa prosa Heavenly Order, bukan kutipan Saheeh (Saheeh memakai "[O Muhammad]" dan "companions of the elephant") — bukan mismatch.
- ModelNote yang mengutip Cuypers dalam bahasa Prancis (mis. §4.1 "« … la sourate 100 est composée de deux parties »") adalah kutipan dari sumber primer skema, bukan string terjemahan ID/EN — di luar lingkup cek ini.

### 7.2 Teks Arab — di luar lingkup cek ini

Teks Arab (AR) tidak dicek terhadap Tanzil di sini; dossier §5 sudah memverifikasi AR secara program (tokenisasi Tanzil, penggabungan klausa asrHO diverifikasi persis). Cek ini hanya ID/EN.

### 7.3 Butir yang tidak dapat diputuskan dari saksi daring (lihat §8)

Tiga butir mikro (100:8, 105:5, 100:11) — saksi daring saling bertentangan; butuh cek visual halaman cetak.

---

## §8 — Tiga butir mikro yang belum diputuskan (butuh cek visual halaman cetak)

**(a) QS 100:8 — "kepada harta" vs "pada harta".** OCR cetak membaca "Sesungguhnya cintanya **kepada** harta benar-benar berlebihan." (hlm. 599). Tiga sumber digital sepakat "Sesungguhnya cintanya **pada** harta benar-benar berlebihan." (equran.id, lib.stainkepri, quran.arina.id). Dossier memakai "kepada harta" — sama dengan OCR cetak, berbeda dengan digital. Status: **TIDAK DAPAT DIPASTIKAN.** Usulan §5.1 memakai "pada harta" (mayoritas saksi digital) dengan catatan ini; kunci akhir menunggu cek visual hlm. 599 cetak (atau salinan fisik pengguna).

**(b) QS 105:5 — "(Allah)" dalam OCR cetak.** OCR cetak membaca "sehingga Dia **(Allah)** menjadikan mereka seperti daun-daun yang dimakan (ulat)." (hlm. 601). Situs resmi (`simbi.kemenag.go.id/al-quran/al-fil`) + equran.id + asro.net **tidak** memakai "(Allah)". Status: **TIDAK DAPAT DIPASTIKAN.** Usulan §5.1 memakai tanpa "(Allah)" (mayoritas saksi, termasuk situs resmi) dengan catatan ini; kunci akhir menunggu cek visual hlm. 601 cetak.

**(c) QS 100:11 — "Mahateliti" vs "Maha Teliti".** OCR cetak "Mahateliti" (satu kata) + aplikita "Mahateliti" vs equran.id "Maha Teliti" (dua kata). Isi kata sama; hanya spasi. Status: **varians ortografis, tidak memengaruhi makna.** Usulan §5.1 memakai "Mahateliti" (OCR cetak + aplikita); cek visual hlm. 599 akan menetapkannya.

**Catatan metodologi (di luar QS 99–105, untuk arsip):** ada satu mikro-perbedaan cetak-vs-situs yang sudah diketahui di QS 2:2 — cetak djvu "petunjuk bagi **orang yang** bertakwa" (tunggal) vs berkas situs lokal `bimas-al-baqarah-parsed.json` "**orang-orang yang** bertakwa" (jamak). Belum diputuskan apakah ini OCR yang menghilangkan reduplikasi atau perbedaan nyata cetak-vs-situs. Butir ini menunjukkan bahwa perbedaan mikro cetak-vs-digital memang ada dan ketiga butir di atas harus diselesaikan dengan cek visual, bukan dengan voting mayoritas.

---

## §9 — Yang tetap terblokir / caveat akhir

1. **Saksi cetak adalah salinan digital, bukan buku fisik.** Saksi utama 2019 adalah salinan digital buku cetak di archive.org (PDF + teks OCR). Verifikasi akhir yang paling kuat tetap salinan cetak fisik pengguna — terutama untuk tiga butir §8. Online ≠ saksi cetak; hal ini sudah dicatat sebagai caveat di seluruh §4 (saksi daring hanya koroborasi).
2. **Edisi Saheeh masih DRAF** (standar §10). Saksi EN adalah Quran.com API resource 20 saat ini; kesesuaiannya dengan satu cetakan Saheeh tertentu belum diverifikasi. Tiga koreksi EN §5.2 terbukti terhadap saksi web ini.
3. **Tidak ada cross-check OpenClaw yang dibutuhkan untuk laporan ini.** Temuan di atas dibuktikan langsung terhadap sumber primer (buku cetak 2019 + situs resmi Kemenag + API Saheeh), bukan terhadap penilaian model lain. Bila parent menilai perlu opini kedua yang independen atas temuan ini, catat kebutuhannya sebagai **"cross-check via sesi Agent37 yang sudah login (agent37.com, tanpa login ulang)"** — bukan Gemini, dan tanpa mencoba login ulang. (Paket cross-check OpenClaw/Gemini di dossier §6 menyangkut skema cincin, bukan terjemahan — di luar tugas ini.)
4. **Tidak ada yang diterapkan.** Semua koreksi di §5 adalah usulan. Penerapan ke prototipe, perubahan status DRAF→TERVALIDASI, dan keputusan ambang §9 ada di tangan pengguna/parent.
5. **Batasan browser yang dipatuhi:** `browser.open` ke `quran.kemenag.go.id/surah/100` pernah gagal (SPA, no extractable content) dan tidak diulang dalam bentuk apa pun; situs resmi Bimas dipakai sebagai gantinya.

---

## Lampiran A — Teks saksi Kemenag 2019 lengkap (QS 99–105)

Sumber: OCR cetak 2019 (`_djvu.txt`, L194845–195343) dikoroborasi equran.id + situs resmi Kemenag. Tanda baca akhir ayat mengikuti tampilan equran.id (OCR kadang menghilangkan koma/titik di ujung baris).

**QS 99 — az-Zalzalah**
1. Apabila bumi diguncangkan dengan guncangan yang dahsyat, ✓✓
2. bumi mengeluarkan isi perutnya, ✓✓
3. dan manusia bertanya, "Apa yang terjadi dengannya (bumi)?" ✓✓
4. Pada hari itu (bumi) menyampaikan berita (tentang apa yang diperbuat manusia di atasnya) ✓✓
5. karena sesungguhnya Tuhanmu telah memerintahkan (yang demikian itu) kepadanya. ✓✓
6. Pada hari itu manusia keluar (dari kuburnya) dalam keadaan terpencar untuk diperlihatkan kepada mereka (balasan) semua perbuatan mereka. ✓✓
7. Siapa yang mengerjakan kebaikan seberat zarah, dia akan melihat (balasan)-nya. ✓✓
8. Siapa yang mengerjakan kejahatan seberat zarah, dia akan melihat (balasan)-nya. ✓✓

**QS 100 — al-'Adiyat**
1. Demi kuda-kuda perang yang berlari kencang terengah-engah, ✓✓
2. yang memercikkan bunga api (dengan entakan kakinya), ✓✓
3. yang menyerang (dengan tiba-tiba) pada waktu pagi ✓✓
4. sehingga menerbangkan debu, ✓✓
5. lalu menyerbu ke tengah-tengah kumpulan musuh, ✓✓
6. sesungguhnya manusia itu sangatlah ingkar kepada Tuhannya. ✓✓
7. Sesungguhnya dia benar-benar menjadi saksi atas hal itu (keingkarannya). ✓✓
8. Sesungguhnya cintanya pada harta benar-benar berlebihan. ✓✓ (konflik OCR cetak "kepada" — §8a)
9. Maka, tidakkah dia mengetahui (apa yang akan dialaminya) apabila dikeluarkan apa yang ada di dalam kubur ✓✓
10. dan ditampakkan apa yang tersimpan di dalam dada? ✓✓
11. Sesungguhnya Tuhan mereka pada hari itu benar-benar Mahateliti terhadap (keadaan) mereka. ✓✓ (spasi "Maha Teliti" di equran.id — §8c)

**QS 102 — at-Takasur**
1. Berbangga-bangga dalam memperbanyak (dunia) telah melalaikanmu ✓✓
2. sampai kamu masuk ke dalam kubur. ✓✓
3. Sekali-kali tidak! Kelak kamu akan mengetahui (akibat perbuatanmu itu). ✓✓
4. Sekali-kali tidak (jangan melakukan itu)! Kelak kamu akan mengetahui (akibatnya). ✓✓
5. Sekali-kali tidak (jangan melakukan itu)! Sekiranya kamu mengetahui dengan pasti, (niscaya kamu tidak akan melakukannya). ✓✓
6. Pasti kamu benar-benar akan melihat (neraka) Jahim. ✓✓
7. Kemudian, kamu pasti benar-benar akan melihatnya dengan ainulyakin. ✓✓
8. Kemudian, kamu pasti benar-benar akan ditanya pada hari itu tentang kenikmatan (yang megah di dunia itu). ✓✓

**QS 103 — al-'Asr**
1. Demi masa, ✓
2. sesungguhnya manusia benar-benar berada dalam kerugian, ✓
3. kecuali orang-orang yang beriman dan beramal saleh serta saling menasihati untuk kebenaran dan kesabaran. ✓✓

**QS 104 — al-Humazah**
1. Celakalah setiap pengumpat lagi pencela ✓✓
2. yang mengumpulkan harta dan menghitung-hitungnya. ✓✓
3. Dia (manusia) mengira bahwa hartanya dapat mengekalkannya. ✓✓
4. Sekali-kali tidak! Pasti dia akan dilemparkan ke dalam (neraka) Hutamah. ✓✓
5. Tahukah kamu apakah (neraka) Hutamah? ✓✓
6. (Ia adalah) api (azab) Allah yang dinyalakan ✓✓
7. yang (membakar) naik sampai ke hati. ✓✓
8. Sesungguhnya dia (api itu) tertutup rapat (sebagai hukuman) atas mereka, ✓✓
9. (sedangkan mereka) diikat pada tiang-tiang yang panjang. ✓✓

**QS 105 — al-Fil**
1. Tidakkah engkau (Nabi Muhammad) memperhatikan bagaimana Tuhanmu telah bertindak terhadap pasukan bergajah? ✓✓
2. Bukankah Dia telah menjadikan tipu daya mereka itu sia-sia? ✓✓
3. Dia mengirimkan kepada mereka burung yang berbondong-bondong ✓✓
4. yang melempari mereka dengan batu dari tanah liat yang dibakar, ✓✓
5. sehingga Dia menjadikan mereka seperti daun-daun yang dimakan (ulat). ✓✓ (tambahan "(Allah)" dalam OCR cetak — §8b)

## Lampiran B — Teks saksi Saheeh lengkap (QS 99–105, Quran.com API resource 20)

Dibersihkan dari penanda catatan kaki. Ejaan "Allāh" mengikuti API.

**QS 99**
1. When the earth is shaken with its [final] earthquake
2. And the earth discharges its burdens.
3. And man says, "What is [wrong] with it?"
4. That Day, it will report its news
5. Because your Lord has inspired [i.e., commanded] it.
6. That Day, the people will depart separated [into categories] to be shown [the result of] their deeds.
7. So whoever does an atom's weight of good will see it.
8. And whoever does an atom's weight of evil will see it.

**QS 100**
1. By the racers, panting,
2. And the producers of sparks [when] striking,
3. And the chargers at dawn,
4. Stirring up thereby [clouds of] dust,
5. Arriving thereby in the center collectively,
6. Indeed mankind, to his Lord, is ungrateful.
7. And indeed, he is to that a witness.
8. And indeed he is, in love of wealth, intense.
9. But does he not know that when the contents of the graves are scattered
10. And that within the breasts is obtained,
11. Indeed, their Lord with them, that Day, is [fully] Aware.

**QS 102**
1. Competition in [worldly] increase diverts you
2. Until you visit the graveyards.
3. No! You are going to know.
4. Then, no! You are going to know.
5. No! If you only knew with knowledge of certainty...
6. You will surely see the Hellfire.
7. Then you will surely see it with the eye of certainty.
8. Then you will surely be asked that Day about pleasure.

**QS 103**
1. By time,
2. Indeed, mankind is in loss,
3. Except for those who have believed and done righteous deeds and advised each other to truth and advised each other to patience.

**QS 104**
1. Woe to every scorner and mocker
2. Who collects wealth and [continuously] counts it.
3. He thinks that his wealth will make him immortal.
4. No! He will surely be thrown into the Crusher.
5. And what can make you know what is the Crusher?
6. It is the fire of Allāh, [eternally] fueled,
7. Which mounts directed at the hearts.
8. Indeed, it [i.e., Hellfire] will be closed down upon them
9. In extended columns.

**QS 105**
1. Have you not considered, [O Muḥammad], how your Lord dealt with the companions of the elephant?
2. Did He not make their plan into misguidance?
3. And He sent against them birds in flocks,
4. Striking them with stones of hard clay,
5. And He made them like eaten straw.

---

*Akhir dossier. Tidak ada perubahan diterapkan ke prototipe, standar, atau GitHub.*
