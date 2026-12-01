# Juz 'Amma — Minggu 7 (QS 112–114): Dossier Masuk Prototipe

**Tanggal:** 2026-12-01 · **Tim:** subagent geometri (sesi `81794a91`) · **Prototipe:** `prototipe-geometri-al-qur-an` (`index.html`, 45 model — JANGAN diedit oleh tim ini; koordinator menerapkan edit berurutan)
**Status akhir:** 5 model baru + 2 lapisan antar-surah diusulkan sebagai **DRAF** — prototipe akan menjadi **50 model** bila semuanya masuk. Tidak ada satu pun model yang diusulkan naik ke TERVALIDASI pada gelombang ini (satu rekomendasi naik dicatat sebagai butir keputusan pengguna, §6.3).

## 1. Ringkasan putusan

| # | Kunci | Surah / lapisan | Skema yang diusulkan | Pusat | Status diusulkan |
|---|---|---|---|---|---|
| 1 | `ikhlas` | 112 Al-Ikhlas — MODEL UTAMA, Varian 2 (Omer Abid + QuranClub) | A 1 / B 2 / C 3a / B′ 3b / A′ 4 | C = 3a (*lam yalid*) | **DRAF** |
| 2 | `ikhlasHO` | 112 Al-Ikhlas — varian 1 (Heavenly Order, asli + aplikasi) | A 1 / B 2 / C 3a / C′ 3b / B′ 4a / A′ 4b | Pasangan C/C′ (3a↔3b) | **DRAF** |
| 3 | `falaq` | 113 Al-Falaq — MODEL UTAMA (QuranClub / Talha Ghannam) | A 1 / B 2 / C 3 / B′ 4 / A′ 5 | C = ay. 3 (*ghāsiq iẓā waqab*) | **DRAF** |
| 4 | `falaqHO` | 113 Al-Falaq — varian (Heavenly Order, aplikasi) | A 1 / B(CTR) 2 / A′ 3–5 | B = ay. 2 (*min sharri mā khalaq*) | **DRAF** |
| 5 | `nas` | 114 An-Nas — struktur PARALEL (Heavenly Order, aplikasi) | A 1 / B 2 / C 3 / A′ 4 / B′ 5 / C′ 6 | — (tanpa pusat; `pivotIndex: -1`) | **DRAF** |
| 6 | `pair-muawwidhatayn` | Lapisan pasangan 113↔114 (al-Mu'awwidhatayn) | AB / B′A′: A 113:1 / B 113:2–5 / B′ 114:1–3 / A′ 114:4–6 | — (lapisan, bukan cincin) | **DRAF** (dengan rekomendasi naik, §6.3) |
| 7 | `pair-nas-fatihah` | Lapisan 114↔1 (penutup→pembuka) | tepi peta konsep `nas`–`fatihah` | — (lapisan, bukan cincin) | **DRAF** |

**Alasan status DRAF untuk kelima model:** semuanya bersumber pada sumber populer (Heavenly Order, QuranClub) yang teks/gambarnya sudah dibaca langsung putaran ini — bukan pada primer akademik yang dibaca langsung. Satu-satunya primer akademik yang mengklaim cincin internal di gelombang ini (Farrin Baalbaki 2014 untuk QS 114) **tidak terbaca** (tautan unduh AUB 404; tidak ada salinan terbuka lain yang ditemukan). Cuypers 2004 (QS 112) dan Cuypers 1997 (QS 105–114) juga **tidak terbaca** (terkunci di katalog IDEO pra-2015). Per §9/§9A: Heavenly Order saja tidak cukup untuk TERVALIDASI; kenaikan status butuh keputusan pengguna.

**Yang TIDAK diusulkan sebagai model:** tidak ada cincin internal QS 114 yang terverifikasi dari primer — model `nas` yang diusulkan adalah struktur **paralel** dari aplikasi Heavenly Order, dengan label eksplisit BUKAN CINCIN (mengikuti preseden `inshiqaq`, `pivotIndex: -1`).

## 2. Apa yang terbaca (primer, dibaca langsung teks/gambar penuh)

| Sumber | Isi yang dipakai | Akses / cara baca |
|---|---|---|
| Farrin, *Structure and Qur'anic Interpretation* (2014), hlm. 22–24 + App. B — berkas PDF lokal lab (179 hlm.) | Pasangan kiastik 113–114 (hlm. 24, kutipan al-Razi + catatan kaki 4: "Al-Razi 16:200"); luar–dalam menurut al-Biqa'i + Yusuf Ali; App. B: "113-114 Prayers of Refuge" | PDF dibaca langsung; nomor halaman cetak diverifikasi (hlm. 24 = PDF hlm. 41) |
| al-Suyuti, *Tanasuq al-Durar fi Tanasub al-Suwar*, hlm. 173 & 180 — Shamela | Pasangan 113–114: turun bersama, al-Mu'awwidhatayn, rima Falaq↔Ikhlas↔Masad; catatan kaki hlm. 180 mengutip al-Razi verbatim (1 sifat + 3 ancaman vs 3 sifat + 1 ancaman) + rujukan Mafatih 8/763–764 | Shamela dibaca langsung (shamela.ws/book/9992/180 & /187) |
| al-Biqa'i, *Nazm al-Durar* — ed. Dar al-Kutub al-'Ilmiyyah, Beirut 1415, tahqiq 'Abd al-Razzaq Ghalib al-Mahdi, jil. 8 | Maqsud QS 112 (hlm. 575), QS 113 (hlm. 2933 versi Shamela), QS 114 (hlm. 611); kaitan 113→114 (luar→dalam); kaitan 114→1 (penutup→pembuka) | altarajim.org (hlm. 575, 611) + greattafsirs.com (QS 114:1) + khizanat.com (hlm. 2933) — dibaca langsung |
| al-Suyuti, *Marasid al-Matali'* — terjemahan Yaqeen (cetakan 1426 H) | Bingkai QS 112: *aḥad*↔*aḥad*; bingkai QS 114: *an-nās*↔*an-nās* (5×, tajānus) | yaqeeninstitute.org, dibaca langsung |
| Heavenly Order, "Sūrat al-Ikhlāṣ" (Substack) + diagram PNG | Varian 1 QS 112: prosa + diagram | Teks dibaca; diagram PNG (1112×492) dibaca langsung sebagai gambar |
| Heavenly Order, "Sūrat al-Ikhlāṣ – Revisited" (Substack, 2021-05-14) + diagram PNG | Varian 2 QS 112 (Omer Abid): prosa + diagram | Teks dibaca; diagram PNG (1603×475) dibaca langsung sebagai gambar |
| Heavenly Order, aplikasi (heavenlyorder.app/surah/112, /113, /114) | Struktur eksplisit: QS 112 varian 1; QS 113 A/BCTR/A′; QS 114 ABC/A′B′C′ paralel | Teks aplikasi dibaca langsung |
| Heavenly Order, "Sūrah al-Falaq and Sūrah an-Nās" (Substack, 2021-02-05) + 2 diagram PNG | Lapisan pasangan 113–114: tabel + ringkasan AB/B′A′ | Teks dibaca; kedua diagram PNG dibaca langsung sebagai gambar |
| Heavenly Order, "Sūrah al-Fātiḥah and Sūrah an-Nās" (Substack, 2021-01-29) | Lapisan 114↔1: tiga sifat ↔ tiga sifat Fatihah; 114:6↔1:7; 114:6→1:1 | Teks dibaca langsung |
| QuranClub / Talha Ghannam, "Ring Structure: Surah Al-Falaq" — video + naskah (talhaghannam.com, 2026-04-14) | Cincin QS 113: A 1↔A′ 5; B 2↔B′ 4; pusat ay. 3 | Deskripsi video YouTube Shorts + naskah web dibaca verbatim |
| QuranClub / Talha Ghannam, "Ring Structure: Al-Ikhlaas" (TikTok) + reel Instagram ross (@na3426877, 2026-04-21) | Konvergensi independen atas Varian 2 QS 112 (lima pernyataan, poros 3a) | Transkrip TikTok + ringkasan reel dibaca |
| Quran Architecture, "Surah An-Nās (114): Structure and Analysis" | Bacaan linear 3 tahap QS 114: 1–3 / 4–5 / 6 ("A proposed reading") | Dibaca langsung |
| Farrin, "The Pairing of Suras 8–9" (Academia.edu) | Menyebut 113–114 sebagai contoh pasangan terkemuka; catatan kaki 1: "O. Abid, personal communication … 12 Sept. 2013, as summarized in R. Farrin, 'Concentric Symmetry…', Baalbaki ed., Beirut 2014, 5" | Dibaca (cuplikan + catatan kaki) |
| Terjemahan: Kemenag 2019 (ID) + Saheeh International (EN) QS 112–114 | Teks terjemahan tiap ayat (§9) | api.alquran.cloud, edisi `id.indonesian` + `en.sahih`, dibaca langsung |
| Teks Arab: Tanzil v1.1 (`hidden_files/tanzil/quran-uthmani-txt2.txt`) | QS 112:1–4, 113:1–5, 114:1–6 (baris 6222–6236) | Dibaca + dipakai byte-per-byte oleh skrip (§10); basmalah dilepas untuk ayat 1 mengikuti konvensi prototipe |

## 3. QS 112 Al-Ikhlas — dua varian bersaing, keduanya DRAF

### 3.1 Varian 2 (MODEL UTAMA yang diusulkan: `ikhlas`) — A 1 / B 2 / C 3a / B′ 3b / A′ 4, poros C = 3a

Skema lima pernyataan; poros tunggal *lam yalid* (3a):

| Segmen | Ayat | Isi |
|---|---|---|
| A | 112:1 | *Qul huwa Allāhu aḥad* — Allah Maha Esa |
| B | 112:2 | *Allāhu al-ṣamad* — Allah tempat bergantung (Eternal) |
| C (poros) | 112:3a | *Lam yalid* — Dia tidak beranak |
| B′ | 112:3b | *Wa-lam yūlad* — dan tidak diperanakkan |
| A′ | 112:4 | *Wa-lam yakun lahu kufuwan aḥad* — tiada yang setara dengan-Nya |

**Sumber yang dibaca langsung:**
- Heavenly Order, "Sūrat al-Ikhlāṣ – Revisited" (2021-05-14): "[B]/[B′] — The second *āyah* deals with Allah ﷻ being eternal in the future. But one might ask, 'What about the past?' to which Allah ﷻ responds with the second half of the third *āyah.* He has no beginning, and thus is eternal in the past as well. [C] — The center is a succinct summary of both outer sections." Diagram PNG (1603×475) dibaca sebagai gambar: A (1) / B (2, "Allah, the Eternal") / C (3a, "He does not give birth") / B′ (3b, "nor was He given birth to") / A′ (4, "And there has never been an equal to Him"). Penulis Heavenly Order menyatakan varian ini "better than our original" — dan pada posting aslinya: "One I find much more convincing. Thank you, Omer A for sharing your reflections with me!"
- QuranClub / Talha Ghannam, "Ring Structure: Al-Ikhlaas" (TikTok @talhaghannam): lima pernyataan yang sama; "at the very core … *lam yalid* — He does not give birth, defining our relationship to Him right at its centre; Tawheed"; cincin luar 1↔4 diikat kata *aḥad* yang berulang; cincin dalam 2↔3b (ketergantungan makhluk vs ketidakbutuhan Allah).
- Reel Instagram ross (@na3426877, 2026-04-21): cincin yang sama (luar V1/V5, tengah V2/V4, inti V3 "He does not give birth") — saksi populer ketiga yang konvergen, bukan sumber independen akademik.

**Alasan diusulkan sebagai MODEL UTAMA (bukan varian 1):** (a) penulis Heavenly Order sendiri menilai varian ini lebih meyakinkan; (b) konvergensi independen dari QuranClub (+ reel ketiga); (c) poros tunggal lebih bersih — tidak membelah ayat 4 menjadi dua klausa (bandingkan varian 1). Keputusan akhir tetap di tangan pengguna.

### 3.2 Varian 1 (`ikhlasHO`) — A 1 / B 2 / C 3a / C′ 3b / B′ 4a / A′ 4b, pasangan pusat C/C′

Skema enam posisi; pusatnya PASANGAN C/C′, bukan satu poros:

| Segmen | Ayat | Isi |
|---|---|---|
| A | 112:1 | "Say, 'The truth is that Allah is Uniquely One.'" |
| B | 112:2 | "Allah is needed by all, needing none." |
| C | 112:3a | "He does not give birth," |
| C′ | 112:3b | "nor was He given birth to." |
| B′ | 112:4a | "And equal to Him has never been" |
| A′ | 112:4b | "any one." |

**Sumber yang dibaca langsung:**
- Heavenly Order, "Sūrat al-Ikhlāṣ" (Substack; metadata terbit 2022-04-01): prosa — "[A] … in contrast to the lowercase 'one' being referenced at the end [A′]. … [B] … Unlike Allah ﷻ, all of creation can never be equal to Him [B′]. Finally, the *sūrah* centers on … birthing process." Diagram PNG (1112×492) dibaca sebagai gambar dan memberi pembagian eksplisit di atas (C/C′ = 3a/3b; B′/A′ = 4a/4b).
- Heavenly Order, aplikasi (heavenlyorder.app/surah/112): tampilan STRUCTURE VIEW yang sama persis (A/B/C/C′/B′/A′), teks eksplisit per segmen — ini sumber yang memverifikasi rentang 4a/4b sebagai teks, bukan hanya gambar.

**Catatan kejujuran:** (1) Prosa posting asli tidak menuliskan pembagian 4a/4b secara eksplisit — pembagian itu hanya ada di diagram dan di aplikasi. (2) Ada keanehan tanggal: posting "Revisited" bertanggal 2021-05-14 sedangkan posting asli menampilkan tanggal terbit 2022-04-01 — kemungkinan posting asli diterbitkan ulang/diperbarui; dicatat apa adanya, bukan dikoreksi. (3) Kedua varian TIDAK digabung menjadi hibrida; keduanya tampil berdampingan seperti preseden QS 33 / QS 85 / QS 68.

### 3.3 Saksi klasik QS 112 (lapisan, bukan cincin)

- **al-Biqa'i, *Nazm al-Durar*, jil. 8 hlm. 575** (ed. Dar al-Kutub al-'Ilmiyyah, Beirut 1415; tahqiq 'Abd al-Razzaq Ghalib al-Mahdi; dibaca via altarajim.org): "مقصودها بيان الحقيقة الذات الأقدس ببيان اختصاصه بالاتصاف بأقصى الكمال للدلالة على صحيح الإعتقاد للإخلاص في التوحيد بإثبات الكمال، ونفي الشوائب النقص والاختلال…" — maqsud surah: menjelaskan hakikat Zat Yang Mahasuci dengan kesempurnaan tertinggi, menetapkan tauhid dan menafikan kekurangan. Kaitan ke surah sebelumnya: "لما كانت الكوثر علة للنهي عما تضمنه التكذيب من مساوئ الأفعال… جاءت الإخلاص كاشفة لما ثبت من العظمة لولي النبي ﷺ…" (Kawthar → Ikhlas). Bukan cincin.
- **al-Suyuti, *Marasid al-Matali'*** (terjemahan Yaqeen, cetakan 1426 H): "### Al-Ikhlāṣ — It begins with '*aḥad* (one and only),' (112:1) and also concludes with '*aḥad*.' (112:4)" — bingkai awal–akhir (A…A′ saja), bukan cincin. Ini memperkuat jangkar A↔A′ kedua varian, tetapi bukan saksi atas poros 3a.

### 3.4 Yang tidak terverifikasi untuk QS 112

- **Cuypers, "Une Lecture rhétorique et intertextuelle de la sourate al-Ikhlās", *MIDEO* 25–26 (2004): 141–175 — TIDAK TERBACA.** OpenEdition MIDEO teks penuh gratis hanya mulai Vol. 31 (2015); Vol. 25–26 tidak ada di sana; katalog AlKindi IDEO tidak menghasilkan tautan PDF langsung; tidak ada unggahan Academia.edu yang ditemukan (konfirmasi ulang putaran ini).
- **Cuypers, "Structures rhétoriques des sourates 105 à 114", *MIDEO* 23 (1997): 157–196 — TIDAK TERBACA** (akses sama-sama terkunci).
- **Cuypers, *A Qur'anic Apocalypse* (2018), "Sūrat al-Ikhlāṣ" hlm. 283 + sub-sekuens 111–112 hlm. 293 — TIDAK TERBACA** (hanya nomor halaman dari daftar isi sampel Lockwood; Google Books tanpa pratinjau; harga: hardcover USD 49,95 / PDF USD 30 menurut pengecekan lab sebelumnya; Google Play ebook $25,00). Jalur lain: terjemahan Arab *Une apocalypse coranique* (Pusat Tafsir, terj. Ziad Farouh) hanya tercetak — peraih peringkat 3 Sheikh Hamad Award 2024 — jalur akses lewat perpustakaan (PTIQ) dicatat untuk putaran berikut.

## 4. QS 113 Al-Falaq — dua varian bersaing, keduanya DRAF

### 4.1 Varian QuranClub (MODEL UTAMA yang diusulkan: `falaq`) — A 1 / B 2 / C 3 / B′ 4 / A′ 5, poros ay. 3

| Segmen | Ayat | Isi |
|---|---|---|
| A | 113:1 | *Qul a'ūdhu bi-rabb al-falaq* — berlindung kepada Tuhan fajar |
| B | 113:2 | *Min sharri mā khalaq* — dari kejahatan makhluk-Nya |
| C (poros) | 113:3 | *Wa-min sharri ghāsiqin iẓā waqab* — kegelapan malam yang pekat |
| B′ | 113:4 | *Wa-min sharri al-naffāthāti fī al-'uqad* — peniup buhul (sihir) |
| A′ | 113:5 | *Wa-min sharri ḥāsidin iẓā ḥasad* — pendengki bila dengki |

**Sumber yang dibaca langsung:**
- Talha Ghannam / QuranClub, "Ring Structure: Surah Al-Falaq" — naskah lengkap di talhaghannam.com/reflections/ring-structure-surah-al-falaq/ (diterbitkan 2026-04-14), dibaca verbatim; deskripsi video YouTube Shorts (Re7gKvnj5L4) memuat teks yang sama: "The outer ring connects *qul a'ūdhu bi-rabb al-falaq* with the final verse: *wa-min sharri ḥāsidin iẓā ḥasad*… The inner ring connects: *min sharri mā khalaq* with: *wa-min sharri al-naffāthāti fī al-'uqad*… And right at the centre is the engulfing darkness of the night." Video lanjutan "Echoes of Escape [113:3]" memperkuat poros ay. 3 lewat bunyi akhir ayat (*waqab* = titik pantul/rebound).
- Alasan utama: satu-satunya skema internal QS 113 yang disertai penjelasan prosa lengkap (perjalanan turun ke kegelapan → titik balik → naik kembali ke cahaya) dan pemetaan ayat eksplisit.

### 4.2 Varian Heavenly Order aplikasi (`falaqHO`) — A 1 / B(CTR) 2 / A′ 3–5, pusat ay. 2

| Segmen | Ayat | Isi |
|---|---|---|
| A | 113:1 | "Say, 'I seek refuge in the Lord of daybreak'" |
| B (pusat) | 113:2 | "From the evil of that which He created" |
| A′ | 113:3–5 | "And from the evil of darkness when it settles, and the blowers in knots, and an envier when he envies" |

**Sumber yang dibaca langsung:** heavenlyorder.app/surah/113 — STRUCTURE VIEW ("B … ◆ Center") + QURANIC TEXT. **Catatan kejujuran:** tidak ditemukan prosa Substack yang menjelaskan struktur ini; tidak ada posting "Last Ten Suwar" bagian 113 yang ditemukan. Skema ini hanya bersandar pada teks aplikasi. Karena itu diusulkan sebagai **varian**, bukan utama — dan bersaing langsung dengan varian QuranClub soal pusat (ay. 2 vs ay. 3). Jangan digabung.

### 4.3 Saksi klasik QS 113 (lapisan, bukan cincin)

- **al-Biqa'i, *Nazm al-Durar*** (teks Shamela; dibaca via khizanat.com, hlm. 2933): "مقصودها الاعتصام من شر كل ما انفلق عنه الخلق الظاهر والباطن، واسمها ظاهر الدلالة على ذلك." — maqsud: berlindung dari kejahatan segala yang terbelah (diciptakan), lahir dan batin. Juga: "وفي ذلك إشارة إلى الحث على معاودة القراءة من أول القرآن" (isyarat mengulang bacaan dari awal Qur'an, merujuk QS 16:98). Bukan cincin.
- **al-Suyuti, *Marasid al-Matali'*:** TIDAK membahas QS 113 — surah ini masuk dalam 21 surah antara al-Tariq s.d. al-Falaq (QS 86–113) yang tidak dicakup Marasid (catatan kaki Yaqeen). Jangan klaim saksi Marasid untuk QS 113.

### 4.4 Yang tidak terverifikasi untuk QS 113

- Cuypers, *MIDEO* 23 (1997) + *A Qur'anic Apocalypse* Seksi III — TIDAK TERBACA (lihat §3.4).

## 5. QS 114 An-Nas — TIDAK ADA cincin internal terverifikasi; struktur paralel DRAF diusulkan

### 5.1 Yang TIDAK ditemukan: cincin internal dari primer

- **Farrin, "Concentric Symmetry in the Qur'an: Suras al-Fatiha, al-Rahman, and al-Nas", dalam Ramzi Baalbaki (ed.), *Jewett Chair of Arabic Occasional Papers*, Beirut: American University of Beirut, 2014, hlm. 1–24 — TIDAK TERBACA.** Sitasi terkonfirmasi dari daftar publikasi Farrin (AUK, Sep 2026) dan halaman AUB Occasional Papers (kuliah 21 Nov 2013). Tautan "Download lecture" di halaman AUB mengarah ke berkas `concentric-symmetry-in-the-quran-suras al-fatiha, al-rahman and al-nas.pdf` yang mengembalikan **HTTP 404** (dicek 2026-12-01). Tidak ditemukan salinan terbuka lain (Academia.edu, ResearchGate, Scribd — hanya *review* Sinai dan artikel "Pairing of Suras 8–9").
- Saksi sekunder atas klaimnya (bukan verifikasi skema): Solahuddin, "Teori Ring Structure Raimond Farrin…" (*Panangkaran* 4/1, 2021: 1–25) — "Farrin berhasil menemukan ring dalam Q.S. al-Fātiḥah, al-Baqarah, al-Anfal, al-Taubah, al-Rahman dan al-Nas" — **tanpa rentang segmen**. Tidak ada rentang ayat yang bisa dicatat dari sumber ini.
- Petunjuk tambahan (bukan verifikasi): Farrin, "The Pairing of Suras 8–9", catatan kaki 1: "O. Abid, personal communication with author, 12 Sept. 2013, as summarized in R. Farrin, 'Concentric Symmetry in the Qurʾān: Sūras al-Fātiḥa, al-Raḥmān, and al-Nās', in R. Baalbaki, ed., Jewett Chair of Arabic Occasional Papers, Beirut 2014, 5" — analisis al-Nas di hlm. 5 makalah itu tampaknya merangkum komunikasi pribadi Omer Abid. Menarik karena Omer Abid juga sumber Varian 2 QS 112 — tetapi ini tetap petunjuk, bukan bacaan langsung.

### 5.2 Struktur paralel Heavenly Order aplikasi (`nas`) — A 1 / B 2 / C 3 / A′ 4 / B′ 5 / C′ 6

| Segmen | Ayat | Isi |
|---|---|---|
| A | 114:1 | "Say, 'I seek refuge in the Lord of mankind,'" |
| B | 114:2 | "The King of mankind," |
| C | 114:3 | "The God of mankind," |
| A′ | 114:4 | "From the evil of the retreating whisperer —" |
| B′ | 114:5 | "Who whispers [evil] into the breasts of mankind —" |
| C′ | 114:6 | "From among the jinn and mankind." |

**Sumber yang dibaca langsung:** heavenlyorder.app/surah/114 — STRUCTURE VIEW + QURANIC TEXT (pasangan ↔ A/A′, B/B′, C/C′).

**Catatan kejujuran (wajib tampil di modelNote):** (1) Ini struktur **PARALEL** (ABC/A′B′C′), **BUKAN cincin** — tidak ada pusat/poros; `pivotIndex: -1` mengikuti preseden `inshiqaq`. (2) Pemasangan A↔A′, B↔B′, C↔C′ bersifat posisional (paruh pertama ↔ paruh kedua berurutan); aplikasi tidak memberi penjelasan prosa atas pemasangan itu — tidak seperti posting Substack Heavenly Order lainnya. (3) Saksi kedua atas belahan 3+3 (bukan atas pemasangan): Quran Architecture, "Surah An-Nās (114): Structure and Analysis" — bacaan linear 3 tahap: "vv. 1–3 Three designations establish one refuge" / "vv. 4–5 Whispering is named, then located within the breasts" / "v. 6 Whispering's origins include human beings" ("A proposed reading"). Itu bacaan linear, bukan struktur paralel maupun cincin. (4) Bila makalah Baalbaki 2014 terbaca kelak dan skema cincin Farrin berbeda, model ini harus ditinjau ulang — cincin Farrin (bila ada) akan menjadi model utama tersendiri, bukan digabung dengan struktur paralel ini.

### 5.3 Saksi klasik QS 114 (lapisan, bukan cincin)

- **al-Biqa'i, *Nazm al-Durar*, jil. 8 hlm. 611** (ed. Dar al-Kutub al-'Ilmiyyah; dibaca via altarajim.org + greattafsirs.com QS 114:1): "سورة الناس مقصودها الاعتصام بالإله الحق من شر الخلق الباطن" — maqsud: berlindung kepada Tuhan yang hak dari kejahatan batin makhluk. "ومقصود هذه السورة معلول لمقصود الفاتحة الذي هو المراقبة… فقد اتصل الآخر بالأول اتصال العلة بالمعلول" — maqsud surah ini adalah *ma'lul* (akibat) dari maqsud al-Fatihah (muraqabah); akhir tersambung ke awal seperti sebab ke akibat. Penutup tafsir QS 114: "وكما رجع مقطعها على مطلعها كذلك كان من المناسبات العظيمة مناسبة معناها للفاتحة ليرجع مقطع القرآن على مطلعه، ويلتحم مبدؤه بمرجعه على أحسن وجه" — sebagaimana akhir surah kembali ke awalnya, demikian pula maknanya bersesuaian dengan al-Fatihah agar penutup Qur'an kembali ke pembukanya. Juga kutipan Ibn al-Zubayr (via Biqa'i, awal QS 114): "وجه تأخرها عن شقيقتها عموم الأولى وخصوص الثانية" — Falaq umum, Nas khusus (lihat §6).
- **al-Suyuti, *Marasid al-Matali'*** (terjemahan Yaqeen): "### Al-Nās — It begins with 'the people' (114:1) and concludes with 'the people.' (115:6) Also, this term is repeated five times in this [*sūrah*], with different meanings, and hence it is considered among the examples of *tajānus* (homonymy)." — bingkai awal–akhir; **catatan:** "(115:6)" adalah salah ketik pada terjemahan Yaqeen — yang benar **114:6**. Entri ini adalah penutup buku Marasid ("This is the conclusion of the book").

## 6. Lapisan pasangan 113↔114 — al-Mu'awwidhatayn (AB/B′A′)

### 6.1 Skema lapisan

| Sisi | Surah : ayat | Isi |
|---|---|---|
| A | 113:1 | SATU sifat Allah: *Rabb al-falaq* (Tuhan fajar) |
| B | 113:2–5 | Ancaman-ancaman (rumusan umum 113:2 + tiga ancaman khusus 113:3–5) |
| B′ | 114:1–3 | TIGA sifat Allah: *Rabb* (1), *Malik* (2), *Ilāh* (3) *an-nās* |
| A′ | 114:4–6 | SATU ancaman: *al-waswās al-khannās* (4), diuraikan 114:5–6 |

Bacaan tema (Farrin + Biqa'i): QS 113 = perlindungan dari bahaya **luar** (alam, sihir, dengki); QS 114 = perlindungan dari bahaya **dalam** (bisikan ke dalam dada). Keduanya doa *isti'adhah* berformula sama: "Qul a'ūdhu…" / "min sharri…".

### 6.2 Saksi yang dibaca langsung (dua jalur independen)

1. **al-Razi via Farrin 2014, hlm. 24** (PDF lokal lab; hlm. cetak 24 = PDF hlm. 41 — terverifikasi): "Furthermore, as al-Razi has perceived, the two chapters mirror each other, being chiastic. Thus in Chapter 113 one attribute is specified for God at the opening and then the threats are three, while in Chapter 114 three attributes are specified for God and then the threat is one." Catatan kaki 4: "Al-Razi 16:200." Bibliografi Farrin: "Al-Razi, *Mafatih al-ghayb*. Ed. 'Imad al-Barudi. 16 vols. Cairo: Al-Maktaba al-Tawfiqiyya, 2003." Farrin juga mencatat (hlm. 22–23): "The first invokes God's protection against harm coming from without, whereas the second invokes His protection against that coming from within, as both the classical commentator al-Biqa'i and Yusuf 'Ali from the last century have noted." (catatan kaki 3). Appendix B Farrin: "113-114 Prayers of Refuge".
2. **al-Razi via al-Suyuti, *Tanasuq al-Durar*, hlm. 173 & 180** (Shamela, dibaca langsung): hlm. 173 — "هاتان السورتان نزلتا معًا — كما في الدلائل للبيهقي — فلذلك قُرنتا، مع ما اشتركتا فيه من التسمية بالمعوذتين، ومن الافتتاح بـ {قُلْ أَعُوذُ}، وعقب بهما سورة الإخلاص؛ لأن الثلاثة سميت في الحديث بالمعوذات وبالقواقل" + "وقدمت الفلق على الناس — وإن كانت أقصر منها — لمناسبة مقطعها في الوزان لفواصل الإخلاص مع مقطع تبت". Catatan kaki hlm. 180 mengutip al-Razi verbatim: "إن المستعاذ به في سورة الفلق مذكور بصفة واحدة؛ وهي: أنه رب الفلق، والمستعاذ منه ثلاثة أنواع من الآفات؛ وهي: الغاسق، والنفاثات، والحاسد، وأما في هذه السورة 'الناس' فالمستعاذ به مذكور بصفات ثلاث؛ وهي: الرب، والملك، والإله، والمستعاذ منه آفة واحدة، وهي الوسوسة…" + rujukan: *Mafatih al-Ghayb* 8/763–764; Ibn Jama'ah, *Kashf al-Ma'ani* 433–434; *Nazm al-Durar* 3/310. Kolofon: selesai Ahad 13 Sha'ban 883 H.
3. **Heavenly Order**, "Sūrah al-Falaq and Sūrah an-Nās" (2021-02-05): prosa — "The first *sūrah* lists one attribute of Allah ﷻ and three threats, while the second lists three attributes of Allah ﷻ, and one threat… This mirror structure, which has been outlined by the famous exegete al-Rāzī" + catatan kaki: "Farrin, *Structure and Qur'anic Interpretation,* 24, citing Fakhr ad-Deen ar-Raazi, *Mafaateeḥ al-Ghayb*, ed. 'Imad al-Baaroodee (Cairo: al-Maktaba al-Tawfeeqiyya, 2003), 16:200." Kedua diagram PNG dibaca sebagai gambar: tabel dua baris ("Refuge with…" 113:1 vs 114:1–3; "From the evil of…" 113:2–5 vs 114:4–6) + ringkasan "A — One attribute of Allah / B — Three specific threats / B′ — Three attributes of Allah / A′ — One threat".
4. Saksi modern tambahan (bukan primer yang dibaca penuh): Farrin, "The Pairing of Suras 8–9" — "Prominent examples of pairs … are Suras 2–3 … Suras 54–55 … and 113–114, «al-Muʿawwidhatān»".

**Nuansa hitungan yang wajib dicatat (jangan diratakan):** al-Razi menghitung tiga ancaman QS 113 sebagai *al-ghāsiq, al-naffāthāt, al-ḥāsid* (113:3, 4, 5); ayat 113:2 (*min sharri mā khalaq*) adalah rumusan umum yang menaungi ketiganya, bukan ancaman keempat. Tabel Heavenly Order mencantumkan 113:2–5 di baris "From the evil of…" (empat butir) sementara ringkasannya menulis "Three specific threats" — konsisten dengan hitungan al-Razi bila 113:2 dibaca sebagai judul umum. Lapisan ini memakai B = 113:2–5 sebagai blok ancaman dengan catatan ini.

### 6.3 Rekomendasi status lapisan (butir keputusan pengguna)

Lapisan ini diusulkan masuk sebagai **DRAF** mengikuti instruksi gelombang — TETAPI tim mencatat bahwa bukti atribusinya memenuhi definisi lab atas TERVALIDASI *sebagai lapisan* (bukan sebagai cincin): (a) struktur pasangan tertulis eksplisit pada sumber primer modern yang dibaca langsung (Farrin 2014 hlm. 24); (b) sumber klasiknya terverifikasi dari DUA jalur independen yang dibaca langsung (al-Razi via Farrin + al-Razi via Suyuti, *Tanasuq* hlm. 173/180, dengan rujukan jilid/halaman *Mafatih*); (c) preseden prototipe: lapisan Tanasuq/Marasid sudah TERVALIDASI *sebagai lapisan* dengan standar bukti yang sama. **Rekomendasi tim: naikkan lapisan pasangan 113–114 ke TERVALIDASI (atribusi klasik + Farrin) — keputusan di tangan pengguna.** Bila pengguna menolak, lapisan tetap DRAF tanpa perubahan lain. Perlu juga dicatat pada kartu lapisan Tanasuq (Bagian 3 prototipe): isi kaitan 113–114 kini SUDAH diekstrak (sebelumnya kartu menulis "isi 113 kaitan Tanasuq belum diekstrak").

### 6.4 Implementasi yang diusulkan

- Tambah tepi peta konsep `CM_EDGES`: `["falaq","nas"]` (pasangan Mu'awwidhatayn).
- Catatan lapisan ditulis pada kartu/model terkait (koordinator menentukan penempatan persisnya; preseden: pasangan Appendix B Farrin sudah ada di `CM_EDGES` — `["qaf","dhariyat"]` dst.).

## 7. Lapisan 114↔1 dan kelompok 112–114

### 7.1 Lapisan 114↔1 (penutup → pembuka) — DRAF

- **al-Biqa'i, *Nazm al-Durar* QS 114** (lihat §5.3): akhir Qur'an tersambung ke awalnya; "فنسبتها إلى الفاتحة نسبة المعلول إلى علته"; rantai nama: "إله ملك رب الله رب - رحمن رحيم ملك" (akhir an-Nas ditempel ke awal al-Fatihah).
- **Heavenly Order**, "Sūrah al-Fātiḥah and Sūrah an-Nās" (2021-01-29, dibaca langsung): an-Nas "dovetails with al-Fātiḥah, as if al-Fātiḥah were the next sūrah"; tiga sifat 114:1–3 ↔ tiga penyebutan dalam Fatihah (114:1 *Rabb an-nās* ↔ 1:1 *Rabb al-'ālamīn*; 114:2 *Malik an-nās* ↔ 1:3 *Mālik/Malik yawm ad-dīn*; 114:3 *Ilāh an-nās* ↔ 1:4 *iyyāka na'budu*); 114:6 (jin + manusia, negatif) ↔ 1:7 (yang dimurkai + yang sesat); 114:6 kembali ke 1:1 ("all peoples" = jin + manusia). Mengutip: "Farrin, *Structure and Qur'anic Interpretation.* See the discussion of 'al-'aalameen' in chapter 8."
- Implementasi: tepi peta konsep `["nas","fatihah"]` + catatan pada model `fatihah`/`nas` bila belum ada (koordinator memeriksa duplikasi dengan `modelNote` Fatihah yang sudah ada — jangan gandakan).

### 7.2 Kelompok 112–114 (catatan, bukan model)

- **al-Suyuti, *Tanasuq*, hlm. 173:** ketiganya (Ikhlas + Falaq + Nas) disebut dalam hadis sebagai *al-mu'awwadhāt* dan *al-qawāqil*; Falaq didahulukan atas Nas — meski lebih pendek — karena rima penutupnya "ḥasad" selaras dengan fawasil Ikhlas ("aḥad, al-ṣamad, aḥad") dan Masad ("masad"). Ini mengikat 112→113→114 sebagai kelompok penutup — dicatat sebagai konteks lapisan, bukan skema.

## 8. Apa yang tertahan karena akses (jangan ditebak)

| Sumber | Status |
|---|---|
| Cuypers, *MIDEO* 25–26 (2004): 141–175 (QS 112) | **Tidak terbaca** — OpenEdition hanya Vol. 31+; katalog AlKindi tanpa tautan PDF; tidak ada unggahan Academia |
| Cuypers, *MIDEO* 23 (1997): 157–196 (QS 105–114) | **Tidak terbaca** — sama seperti di atas |
| Cuypers, *A Qur'anic Apocalypse* (Lockwood, 2018), Seksi III QS 113–114 + QS 112 hlm. 283–293 | **Tidak terbaca** — sampel Lockwood hanya materi depan s.d. hlm. xxix; Google Books tanpa pratinjau; revisi buku 2018 atas artikel Prancis belum terverifikasi untuk gelombang ini |
| Farrin, Baalbaki (ed.) 2014, hlm. 1–24 (QS 114) | **Tidak terbaca** — tautan unduh AUB HTTP 404; tidak ada salinan terbuka lain |
| al-Razi, *Mafatih al-Ghayb* 16:200 (dan 8/763–764) | **Tidak dibaca langsung** — hanya via kutipan Farrin 2014 hlm. 24 dan via Suyuti, *Tanasuq* hlm. 180; nomor jilid/halaman berasal dari kedua kutipan itu, bukan dari pengecekan langsung atas *Mafatih* |
| *Divine Speech* (Khan & Randhawa, 2016) | **Tidak dibaca** — dikutip Heavenly Order sebagai catatan kaki pada posting Falaq/Nas dan Fatihah/Nas; halaman yang dirujuk tidak terverifikasi (catatan kaki tingkat buku) |

## 9. Teks Arab + terjemahan terverifikasi

Teks Arab di bawah ini disalin dari Tanzil v1.1 (baris 6222–6236); basmalah dilepas untuk ayat 1 mengikuti konvensi prototipe. Field `ar` pada §10 dibangkitkan langsung dari berkas Tanzil oleh skrip (bukan diketik ulang) dan diverifikasi byte-per-byte.

### QS 112 Al-Ikhlas

| Ayat | Arab (Tanzil, tanpa basmalah di ay. 1) | Kemenag 2019 (ID) | Saheeh International (EN) |
|---|---|---|---|
| 1 | قُلْ هُوَ ٱللَّهُ أَحَدٌ | Katakanlah: "Dialah Allah, Yang Maha Esa." | Say, "He is Allah, [who is] One, |
| 2 | ٱللَّهُ ٱلصَّمَدُ | Allah adalah Tuhan yang bergantung kepada-Nya segala sesuatu. | Allah, the Eternal Refuge. |
| 3 | لَمْ يَلِدْ وَلَمْ يُولَدْ | Dia tiada beranak dan tidak pula diperanakkan, | He neither begets nor is born, |
| 4 | وَلَمْ يَكُن لَّهُۥ كُفُوًا أَحَدٌۢ | dan tidak ada seorangpun yang setara dengan Dia. | Nor is there to Him any equivalent." |

Catatan byte: ay. 4 mengandung U+06E5 (waw kecil, "ۥ" pada *lahū*) dan U+06E2 (tanda akhir "ۢ" pada *aḥad*) — dipertahankan apa adanya dalam field `ar` (§10). Belahan klausa: 3a = *lam yalid*; 3b = *wa-lam yūlad*; 4a = *wa-lam yakun lahu kufuwan*; 4b = *aḥad*.

### QS 113 Al-Falaq

| Ayat | Arab (Tanzil, tanpa basmalah di ay. 1) | Kemenag 2019 (ID) | Saheeh International (EN) |
|---|---|---|---|
| 1 | قُلْ أَعُوذُ بِرَبِّ ٱلْفَلَقِ | Katakanlah: "Aku berlindung kepada Tuhan Yang Menguasai subuh, | Say, "I seek refuge in the Lord of daybreak |
| 2 | مِن شَرِّ مَا خَلَقَ | dari kejahatan makhluk-Nya, | From the evil of that which He created |
| 3 | وَمِن شَرِّ غَاسِقٍ إِذَا وَقَبَ | dan dari kejahatan malam apabila telah gelap gulita, | And from the evil of darkness when it settles |
| 4 | وَمِن شَرِّ ٱلنَّفَّٰثَٰتِ فِى ٱلْعُقَدِ | dan dari kejahatan wanita-wanita tukang sihir yang menghembus pada buhul-buhul, | And from the evil of the blowers in knots |
| 5 | وَمِن شَرِّ حَاسِدٍ إِذَا حَسَدَ | dan dari kejahatan pendengki bila ia dengki." | And from the evil of an envier when he envies." |

Terjemahan Inggris Farrin (2014, hlm. 22–23, dibaca langsung): "1 Say, I seek refuge with the Lord of daybreak, / 2 From the evil of what He has created, / 3 From the evil of darkness when it descends, / 4 From the evil of the women who blow on knots, / 5 From the evil of an envier when he envies."

### QS 114 An-Nas

| Ayat | Arab (Tanzil, tanpa basmalah di ay. 1) | Kemenag 2019 (ID) | Saheeh International (EN) |
|---|---|---|---|
| 1 | قُلْ أَعُوذُ بِرَبِّ ٱلنَّاسِ | Katakanlah: "Aku berlindung kepada Tuhan (yang memelihara dan menguasai) manusia." | Say, "I seek refuge in the Lord of mankind, |
| 2 | مَلِكِ ٱلنَّاسِ | Raja manusia. | The Sovereign of mankind. |
| 3 | إِلَٰهِ ٱلنَّاسِ | Sembahan manusia. | The God of mankind, |
| 4 | مِن شَرِّ ٱلْوَسْوَاسِ ٱلْخَنَّاسِ | Dari kejahatan (bisikan) syaitan yang biasa bersembunyi, | From the evil of the retreating whisperer — |
| 5 | ٱلَّذِى يُوَسْوِسُ فِى صُدُورِ ٱلنَّاسِ | yang membisikkan (kejahatan) ke dalam dada manusia, | Who whispers [evil] into the breasts of mankind — |
| 6 | مِنَ ٱلْجِنَّةِ وَٱلنَّاسِ | dari (golongan) jin dan manusia." | From among the jinn and mankind." |

Terjemahan Inggris Farrin (2014, hlm. 22–23, dibaca langsung): "6 Say, I seek refuge with the Lord of people, / 7 King of people, / 8 God of people, / 9 From the evil of the slinking whisperer, / 10 Who whispers in the hearts of people, / 11 Of jinn and humankind." (Penomoran 6–11 adalah penomoran lanjutan Farrin atas kedua surah; ayat QS 114 yang benar adalah 1–6.)

## 10. DATA EDIT TERSTRUKTUR (untuk koordinator — JANGAN edit prototipe dari dossier ini tanpa mengikuti urutan koordinator)

Skema JSON di bawah ini dibangkitkan oleh skrip dari berkas Tanzil v1.1 (field `ar` byte-identik; belahan klausa 112:3a/3b dan 112:4a/4b diverifikasi: gabungan kembali = ayat utuh). Konvensi mengikuti model `qariah`/`inshiqaq` di prototipe: `mapStatus: "draft"`; `trans.ar: ""` (konvensi prototipe — teks Arab dibawa field `ar`/`theme.ar`/`note.ar`); `pivotIndex: -1` untuk struktur paralel tanpa pusat; `pivotPair` untuk pusat pasangan.

```json
{
  "models": {
    "ikhlas": {
      "mapStatus": "draft",
      "pivotIndex": 2,
      "title": {
        "id": "Struktur cincin — Al-Ikhlas (QS 112), MODEL UTAMA Varian 2: cincin lima pernyataan (Omer Abid + QuranClub), pusat 3a — DRAF",
        "en": "Ring structure — Al-Ikhlas (QS 112), MAIN MODEL Variant 2: the five-statement ring (Omer Abid + QuranClub), centre 3a — DRAFT",
        "ar": "البنية الحلقية — الإخلاص (112)، النموذج الرئيس الصيغة 2: حلقة الأقوال الخمسة (عمر عابد + QuranClub)، المركز 3أ — مسودة"
      },
      "source": {
        "id": "Heavenly Order, “Sūrat al-Ikhlāṣ – Revisited” (Substack, 2021-05-14) — diagram Omer Abid dibaca langsung sebagai gambar + prosa; QuranClub / Talha Ghannam, “Ring Structure: Al-Ikhlaas” (TikTok @talhaghannam) — konvergensi independen; reel Instagram ross (@na3426877, 2026-04-21) — saksi populer ketiga. Sumber populer, bukan jurnal peer-review / monograf akademik. Cuypers 2004 (MIDEO 25–26: 141–175) belum dibaca.",
        "en": "Heavenly Order, 'Sūrat al-Ikhlāṣ – Revisited' (Substack, 14 May 2021) — Omer Abid's diagram read directly as an image, plus the prose; QuranClub / Talha Ghannam, 'Ring Structure: Al-Ikhlaas' (TikTok @talhaghannam) — an independent convergence; Instagram reel by ross (@na3426877, 21 Apr 2026) — a third popular witness. Popular sources, not a peer-reviewed journal / academic monograph. Cuypers 2004 (MIDEO 25–26: 141–175) not yet read.",
        "ar": "Heavenly Order، «Sūrat al-Ikhlāṣ – Revisited» (Substack، 2021-05-14) — مخطط عمر عابد مقروء مباشرة صورةً مع النثر؛ وQuranClub / طلحة غنام، «Ring Structure: Al-Ikhlaas» (TikTok ‏@talhaghannam) — تقارب مستقل؛ ومقطع إنستغرام ross ‏(@na3426877، 2026-04-21) — شاهد شعبي ثالث. مصادر شعبية، لا مجلة محكّمة ولا دراسة أكاديمية. وكويبرس 2004 (MIDEO ‏25–26: 141–175) لم يُقرأ بعد."
      },
      "modelNote": {
        "id": "MODEL UTAMA QS 112 (direkomendasikan) — DRAF. Skema lima pernyataan, poros tunggal C = 112:3a (lam yalid): A 1 | B 2 | C 3a | B′ 3b | A′ 4. Alasan utama: (1) penulis Heavenly Order sendiri menilai varian ini lebih meyakinkan daripada varian aslinya ('better than our original'; 'One I find much more convincing'); (2) konvergensi independen QuranClub/Talha Ghannam dengan pemetaan yang sama; (3) poros tunggal lebih bersih — tidak membelah ayat 4. CATATAN KEJUJURAN: (1) Sumber populer, bukan primer akademik; Cuypers 2004 (MIDEO 25–26) belum dibaca — bila terbaca kelak dan skemanya berbeda, model ini harus ditinjau ulang. (2) Varian 1 (Heavenly Order asli + aplikasi: enam posisi, pasangan pusat C/C′ 3a↔3b, belah klausa 4a/4b) tampil sebagai varian DRAF terpisah (ikhlasHO); keduanya tidak digabung menjadi hibrida. (3) Saksi klasik atas bingkai: al-Suyuti, Marasid al-Matali' — surah dibuka dan ditutup kata aḥad (112:1↔112:4); al-Biqa'i, Nazm al-Durar jil. 8 hlm. 575 — maqsud surah (tauhid, menafikan kekurangan). Keduanya lapisan, bukan saksi atas poros 3a.",
        "en": "MAIN MODEL of QS 112 (recommended) — DRAFT. A five-statement scheme with a single pivot C = 112:3a (lam yalid): A 1 | B 2 | C 3a | B′ 3b | A′ 4. Reasons for main status: (1) the Heavenly Order author himself judges this variant more convincing than his original ('better than our original'; 'One I find much more convincing'); (2) the independent convergence of QuranClub/Talha Ghannam on the same mapping; (3) a single pivot is cleaner — it does not split verse 4. HONESTY NOTES: (1) Popular sources, not academic primaries; Cuypers 2004 (MIDEO 25–26) is unread — if it is read later and its scheme differs, this model must be revisited. (2) Variant 1 (Heavenly Order original + app: six positions, centre pair C/C′ 3a↔3b, verse 4 split 4a/4b) appears as a separate DRAFT variant (ikhlasHO); the two are not merged into a hybrid. (3) Classical witnesses to the frame: al-Suyuti, Marasid al-Matali' — the surah opens and closes with the word aḥad (112:1↔112:4); al-Biqa'i, Nazm al-Durar vol. 8 p. 575 — the surah's maqsud (tawhid, negating deficiency). Both are layers, not witnesses to the 3a pivot.",
        "ar": "النموذج الرئيس لسورة 112 (مُوصى به) — مسودة. مخطط الأقوال الخمسة بمحور وحيد C = ‏112:3أ (لم يلد): A ‏1 | B ‏2 | C ‏3أ | B′ ‏3ب | A′ ‏4. وأسباب الرئيسية: (1) مؤلف Heavenly Order نفسه يرى هذه الصيغة أقنع من صيغته الأصلية («better than our original»؛ «One I find much more convincing»)؛ (2) تقارب مستقل من QuranClub / طلحة غنام على التقسيم نفسه؛ (3) المحور الوحيد أنظف — لا يشطر الآية 4. وملاحظات الصدق: (1) مصادر شعبية لا مصادر أولية أكاديمية؛ وكويبرس 2004 (MIDEO ‏25–26) لم يُقرأ — فإن قُرئ لاحقًا وكان مخططه مختلفًا وجب مراجعة هذا النموذج. (2) الصيغة 1 (Heavenly Order الأصلية + التطبيق: ستة مواضع، زوج المركز C/C′ ‏3أ↔3ب، وشطر الآية 4 إلى 4أ/4ب) تظهر صيغةً منفصلة مسودة (ikhlasHO)؛ والصيغتان لا تُدمجان في هجين. (3) شاهدان كلاسيكيان على الإطار: السيوطي، مراصد المطالع — السورة تُفتتح وتُختم بكلمة أحد (112:1↔112:4)؛ والبقاعي، نظم الدرر ج 8 ص 575 — مقصود السورة (التوحيد ونفي النقص). وكلاهما طبقة لا شاهد على محور 3أ."
      },
      "segments": [
        {
          "pair": "A",
          "lab": "A",
          "ref": "112:1",
          "mirror": 4,
          "theme": {
            "id": "Pembuka: Allah Maha Esa — aḥad",
            "en": "Opening: Allah is Uniquely One — aḥad",
            "ar": "الافتتاح: الله أحد متفرد"
          },
          "ar": "قُلْ هُوَ ٱللَّهُ أَحَدٌ",
          "trans": {
            "id": "'Katakanlah: Dialah Allah, Yang Maha Esa' (112:1) — seruan tauhid yang membuka surah; kata aḥad akan dijawab di A′ (112:4).",
            "en": "'Say: He is Allah, [who is] One' (112:1) — the call of tawhid opening the surah; the word aḥad will be answered in A′ (112:4).",
            "ar": ""
          },
          "note": {
            "id": "Sisi A — pasangan cerminnya A′ (112:4): keesaan Allah yang ditegaskan di awal dijawab di akhir dengan penafian segala kesetaraan (tiada yang kufuwan bagi-Nya). Jangkar leksikal: aḥad di kedua ujung — juga bingkai Marasid Suyuti.",
            "en": "Side A — its mirror partner is A′ (112:4): Allah's oneness declared at the start is answered at the end by the denial of all equivalence (nothing is kufuwan to Him). Lexical anchor: aḥad at both ends — also the Marasid frame of al-Suyuti.",
            "ar": "طرف A — قرينته المرآوية A′ ‏(112:4): وحدانية الله المعلنة في البدء جوابها في الختام نفي كل مماثلة (لا كفؤ له). والمرساة اللفظية: أحد في الطرفين — وهي أيضًا إطار مراصد المطالع للسيوطي."
          }
        },
        {
          "pair": "B",
          "lab": "B",
          "ref": "112:2",
          "mirror": 3,
          "theme": {
            "id": "Allah tempat bergantung — al-ṣamad",
            "en": "Allah, the One upon whom all depend — al-ṣamad",
            "ar": "الله الصمد الذي يُقصد في الحوائج"
          },
          "ar": "ٱللَّهُ ٱلصَّمَدُ",
          "trans": {
            "id": "'Allah adalah Tuhan yang bergantung kepada-Nya segala sesuatu' (112:2) — Allah dibutuhkan semua makhluk, tanpa membutuhkan siapa pun.",
            "en": "'Allah, the Eternal Refuge' (112:2) — Allah is needed by all, needing no one.",
            "ar": ""
          },
          "note": {
            "id": "Sisi B — pasangan cerminnya B′ (112:3b): al-ṣamad (Allah kekal ke depan; semua bergantung kepada-Nya) dijawab wa-lam yūlad (Allah tidak punya awal; tidak bergantung pada siapa pun). Dua terjemahan al-ṣamad yang dipakai kedua varian ('needed by all, needing none' vs 'the Eternal') sama-sama sah menurut Heavenly Order.",
            "en": "Side B — its mirror partner is B′ (112:3b): al-ṣamad (Allah eternal into the future; all depend on Him) is answered by wa-lam yūlad (Allah has no beginning; He depends on no one). Both translations of al-ṣamad used by the two variants ('needed by all, needing none' vs 'the Eternal') are valid according to Heavenly Order.",
            "ar": "طرف B — قرينته المرآوية B′ ‏(112:3ب): الصمد (الله أزلي إلى المستقبل؛ والكل مفتقر إليه) جوابه ولم يولد (لا بداية له؛ ولا يفتقر إلى أحد). وترجمتا الصمد المستعملتان في الصيغتين («needed by all, needing none» مقابل «the Eternal») صحيحتان كلتاهما عند Heavenly Order."
          }
        },
        {
          "pair": "C",
          "lab": "C",
          "ref": "112:3a",
          "mirror": 2,
          "theme": {
            "id": "POROS: lam yalid — Dia tidak beranak",
            "en": "PIVOT: lam yalid — He does not beget",
            "ar": "المحور: لم يلد"
          },
          "ar": "لَمْ يَلِدْ",
          "trans": {
            "id": "'Dia tiada beranak' (112:3a) — poros cincin: penafian kelahiran menafikan segala sekutu dan pewaris.",
            "en": "'He neither begets' (112:3a) — the pivot of the ring: negating birth negates every partner and heir.",
            "ar": ""
          },
          "note": {
            "id": "POROS TUNGGAL model ini: lam yalid adalah ringkasan kedua sisi luar — Allah tidak butuh pencipta (B′) dan tidak butuh penerus (A′); kelahiran adalah lambang pewarisan kekuasaan dari satu otoritas ke otoritas lain, sehingga penafiannya menafikan segala tuhan selain Allah (QuranClub). Pada varian 1, 3a bukan poros tunggal melainkan sisi pertama pasangan pusat C/C′.",
            "en": "The SINGLE PIVOT of this model: lam yalid sums up both outer sides — Allah needs no creator (B′) and no successor (A′); birth symbolises the passing of power from one authority to another, so negating it negates every god besides Allah (QuranClub). In Variant 1, 3a is not a single pivot but the first side of the centre pair C/C′.",
            "ar": "المحور الوحيد لهذا النموذج: لم يلد خلاصة الطرفين الخارجيين — الله لا يحتاج خالقًا (B′) ولا يحتاج وارثًا (A′)؛ والولادة رمز انتقال السلطة من سلطة إلى أخرى، فنفيها ينفي كل إله سوى الله (QuranClub). وفي الصيغة 1، 3أ ليست محورًا وحيدًا بل الطرف الأول لزوج المركز C/C′."
          }
        },
        {
          "pair": "B",
          "lab": "B′",
          "ref": "112:3b",
          "mirror": 1,
          "theme": {
            "id": "Tidak diperanakkan — wa-lam yūlad",
            "en": "Nor was He born — wa-lam yūlad",
            "ar": "ولم يولد"
          },
          "ar": "وَلَمْ يُولَدْ",
          "trans": {
            "id": "'dan tidak pula diperanakkan' (112:3b).",
            "en": "'nor is [He] born' (112:3b).",
            "ar": ""
          },
          "note": {
            "id": "Cermin B: Allah tidak punya awal — menjawab al-ṣamad sebagai Yang Kekal: bila B dibaca 'Eternal' (kekal ke depan), B′ menjawab kekekalan ke belakang (Omer Abid).",
            "en": "Mirror of B: Allah has no beginning — answering al-ṣamad as the Eternal: if B is read as 'the Eternal' (eternal into the future), B′ answers with eternity into the past (Omer Abid).",
            "ar": "مرآة B: لا بداية لله — جوابًا للصمد بوصفه الأزلي: فإن قُرئ B «the Eternal» (أزلي إلى المستقبل) أجابت B′ بالأزلية إلى الماضي (عمر عابد)."
          }
        },
        {
          "pair": "A",
          "lab": "A′",
          "ref": "112:4",
          "mirror": 0,
          "theme": {
            "id": "Penutup: tiada yang setara — kufuwan aḥad",
            "en": "Closing: none comparable — kufuwan aḥad",
            "ar": "الخاتمة: لا كفؤ له أحد"
          },
          "ar": "وَلَمْ يَكُن لَّهُۥ كُفُوًا أَحَدٌۢ",
          "trans": {
            "id": "'dan tidak ada seorangpun yang setara dengan Dia' (112:4).",
            "en": "'Nor is there to Him any equivalent' (112:4).",
            "ar": ""
          },
          "note": {
            "id": "Cermin A: kata aḥad menutup surah sebagaimana membukanya — 'satu' di awal adalah Allah yang Esa; 'satu' di akhir adalah makhluk mana pun yang tidak setara dengan-Nya (Heavenly Order). Rima aḥad↔aḥad adalah segel cincin; juga bingkai Marasid Suyuti.",
            "en": "Mirror of A: the word aḥad closes the surah as it opens it — the 'one' at the start is Allah the Unique One; the 'one' at the end is any creature, none of whom equals Him (Heavenly Order). The rhyme aḥad↔aḥad is the ring's seal; also the Marasid frame of al-Suyuti.",
            "ar": "مرآة A: كلمة أحد تختم السورة كما تفتتحها — «واحد» البدء هو الله الأحد المتفرد؛ و«واحد» الختام أي مخلوق كان لا يكافئه (Heavenly Order). وقافية أحد↔أحد ختم الحلقة؛ وهي أيضًا إطار مراصد المطالع للسيوطي."
          }
        }
      ]
    },
    "ikhlasHO": {
      "mapStatus": "draft",
      "pivotPair": [
        2,
        3
      ],
      "title": {
        "id": "Struktur cincin — Al-Ikhlas (QS 112), Varian 1 (Heavenly Order, asli + aplikasi): enam posisi, pasangan pusat C/C′ — DRAF",
        "en": "Ring structure — Al-Ikhlas (QS 112), Variant 1 (Heavenly Order, original + app): six positions, centre pair C/C′ — DRAFT",
        "ar": "البنية الحلقية — الإخلاص (112)، الصيغة 1 (Heavenly Order، الأصلية + التطبيق): ستة مواضع، زوج المركز C/C′ — مسودة"
      },
      "source": {
        "id": "Heavenly Order, “Sūrat al-Ikhlāṣ” (Substack) — diagram dibaca langsung sebagai gambar + prosa; Heavenly Order, aplikasi (heavenlyorder.app/surah/112) — tampilan STRUCTURE VIEW, teks eksplisit per segmen. Sumber populer, bukan jurnal peer-review / monograf akademik. Cuypers 2004 (MIDEO 25–26: 141–175) belum dibaca.",
        "en": "Heavenly Order, 'Sūrat al-Ikhlāṣ' (Substack) — the diagram read directly as an image, plus the prose; Heavenly Order, the app (heavenlyorder.app/surah/112) — the STRUCTURE VIEW, explicit text per segment. Popular sources, not a peer-reviewed journal / academic monograph. Cuypers 2004 (MIDEO 25–26: 141–175) not yet read.",
        "ar": "Heavenly Order، «Sūrat al-Ikhlāṣ» (Substack) — المخطط مقروء مباشرة صورةً مع النثر؛ وHeavenly Order، التطبيق (heavenlyorder.app/surah/112) — عرض STRUCTURE VIEW، نص صريح لكل مقطع. مصادر شعبية، لا مجلة محكّمة ولا دراسة أكاديمية. وكويبرس 2004 (MIDEO ‏25–26: 141–175) لم يُقرأ بعد."
      },
      "modelNote": {
        "id": "VARIAN QS 112 — DRAF. Skema enam posisi dengan pasangan pusat C/C′: A 1 | B 2 | C 3a | C′ 3b | B′ 4a | A′ 4b. Perbedaan dengan model utama (ikhlas, Varian 2): (1) pusatnya PASANGAN 3a↔3b (proses kelahiran seutuhnya), bukan poros tunggal 3a; (2) ayat 4 dibelah dua klausa (4a 'wa-lam yakun lahu kufuwan' ↔ B; 4b 'aḥad' ↔ A). CATATAN KEJUJURAN: (1) Prosa posting asli tidak menuliskan belahan 4a/4b secara eksplisit — belahan itu hanya ada di diagram dan di aplikasi. (2) Sumber populer; Cuypers 2004 belum dibaca. (3) Kedua varian tidak digabung menjadi hibrida.",
        "en": "VARIANT of QS 112 — DRAFT. A six-position scheme with a centre pair C/C′: A 1 | B 2 | C 3a | C′ 3b | B′ 4a | A′ 4b. Differences from the main model (ikhlas, Variant 2): (1) its centre is the PAIR 3a↔3b (the birthing process as a whole), not the single pivot 3a; (2) verse 4 is split into two clauses (4a 'wa-lam yakun lahu kufuwan' ↔ B; 4b 'aḥad' ↔ A). HONESTY NOTES: (1) The original post's prose does not state the 4a/4b split explicitly — the split exists only in the diagram and in the app. (2) Popular sources; Cuypers 2004 unread. (3) The two variants are not merged into a hybrid.",
        "ar": "صيغة سورة 112 — مسودة. مخطط ستة مواضع بزوج مركز C/C′: ‏A 1 | B ‏2 | C ‏3أ | C′ ‏3ب | B′ ‏4أ | A′ ‏4ب. والفروق عن النموذج الرئيس (ikhlas، الصيغة 2): (1) مركزه زوج ‏3أ↔3ب (عملية الولادة كلها)، لا محور وحيد 3أ؛ (2) الآية 4 مشطورة شطرين (4أ «ولم يكن له كفوًا» ↔ B؛ و4ب «أحد» ↔ A). وملاحظات الصدق: (1) نثر المنشور الأصلي لا يذكر شطر 4أ/4ب صراحة — الشطر موجود في المخطط والتطبيق فقط. (2) مصادر شعبية؛ وكويبرس 2004 لم يُقرأ. (3) الصيغتان لا تُدمجان في هجين."
      },
      "segments": [
        {
          "pair": "A",
          "lab": "A",
          "ref": "112:1",
          "mirror": 5,
          "theme": {
            "id": "Pembuka: Allah Maha Esa — aḥad",
            "en": "Opening: Allah is Uniquely One — aḥad",
            "ar": "الافتتاح: الله أحد متفرد"
          },
          "ar": "قُلْ هُوَ ٱللَّهُ أَحَدٌ",
          "trans": {
            "id": "'Katakanlah: Dialah Allah, Yang Maha Esa' (112:1).",
            "en": "'Say: He is Allah, [who is] One' (112:1).",
            "ar": ""
          },
          "note": {
            "id": "Sisi A — pasangan cerminnya A′ (112:4b): 'satu' Allah yang Esa berhadapan dengan 'satu' dari sekian banyak makhluk yang lebih rendah (Heavenly Order).",
            "en": "Side A — its mirror partner is A′ (112:4b): Allah's unique 'One' faces the 'one' of many lesser beings (Heavenly Order).",
            "ar": "طرف A — قرينته المرآوية A′ ‏(112:4ب): «واحد» الله المتفرد يقابل «واحدًا» من كثير من المخلوقات الأدنى (Heavenly Order)."
          }
        },
        {
          "pair": "B",
          "lab": "B",
          "ref": "112:2",
          "mirror": 4,
          "theme": {
            "id": "Allah tempat bergantung — al-ṣamad",
            "en": "Allah, the One upon whom all depend — al-ṣamad",
            "ar": "الله الصمد الذي يُقصد في الحوائج"
          },
          "ar": "ٱللَّهُ ٱلصَّمَدُ",
          "trans": {
            "id": "'Allah adalah Tuhan yang bergantung kepada-Nya segala sesuatu' (112:2).",
            "en": "'Allah, the Eternal Refuge' (112:2).",
            "ar": ""
          },
          "note": {
            "id": "Sisi B — pasangan cerminnya B′ (112:4a): Allah dibutuhkan semua makhluk dan tidak membutuhkan siapa pun; sebaliknya, semua makhluk tidak pernah bisa setara dengan-Nya karena kekurangan dan kebutuhan mereka.",
            "en": "Side B — its mirror partner is B′ (112:4a): Allah is needed by all, needing no one; unlike Him, no creature can ever be equal to Him, with all our deficiencies and needs.",
            "ar": "طرف B — قرينته المرآوية B′ ‏(112:4أ): الله مفتقَر إليه من الكل ولا يفتقر إلى أحد؛ وبخلافه لا يمكن لمخلوق أن يكافئه بنقائصه وحاجاته."
          }
        },
        {
          "pair": "C",
          "lab": "C",
          "ref": "112:3a",
          "mirror": 3,
          "theme": {
            "id": "Pasangan pusat (1): lam yalid",
            "en": "Centre pair (1): lam yalid",
            "ar": "زوج المركز (1): لم يلد"
          },
          "ar": "لَمْ يَلِدْ",
          "trans": {
            "id": "'Dia tiada beranak' (112:3a).",
            "en": "'He neither begets' (112:3a).",
            "ar": ""
          },
          "note": {
            "id": "Sisi pertama pasangan pusat C/C′: Allah tidak beranak — dijawab C′ (tidak diperanakkan). Pada model utama, 3a adalah poros tunggal; di sini ia berpasangan dengan 3b sebagai satu proses kelahiran.",
            "en": "First side of the centre pair C/C′: Allah does not beget — answered by C′ (nor was He begotten). In the main model, 3a is a single pivot; here it pairs with 3b as one birthing process.",
            "ar": "الطرف الأول لزوج المركز C/C′: الله لا يلد — وجوابه C′ (لم يولد). وفي النموذج الرئيس 3أ محور وحيد؛ وهنا تقترن بـ3ب عمليةَ ولادة واحدة."
          }
        },
        {
          "pair": "C",
          "lab": "C′",
          "ref": "112:3b",
          "mirror": 2,
          "theme": {
            "id": "Pasangan pusat (2): wa-lam yūlad",
            "en": "Centre pair (2): wa-lam yūlad",
            "ar": "زوج المركز (2): ولم يولد"
          },
          "ar": "وَلَمْ يُولَدْ",
          "trans": {
            "id": "'dan tidak pula diperanakkan' (112:3b).",
            "en": "'nor is [He] born' (112:3b).",
            "ar": ""
          },
          "note": {
            "id": "Sisi kedua pasangan pusat C/C′: Allah tidak diperanakkan — tidak butuh orang tua, sebagaimana tidak butuh pewaris (C). Bersama-sama keduanya menegaskan keunikan Allah atas semua makhluk hidup.",
            "en": "Second side of the centre pair C/C′: Allah was not begotten — He needs no parent, just as He needs no heir (C). Together they affirm Allah's uniqueness over all living creatures.",
            "ar": "الطرف الثاني لزوج المركز C/C′: الله لم يولد — لا يحتاج والدًا كما لا يحتاج وارثًا (C). ومعًا يؤكدان تفرد الله على كل الأحياء."
          }
        },
        {
          "pair": "B",
          "lab": "B′",
          "ref": "112:4a",
          "mirror": 1,
          "theme": {
            "id": "Tidak ada yang setara — wa-lam yakun lahu kufuwan",
            "en": "None equal to Him — wa-lam yakun lahu kufuwan",
            "ar": "لا كفؤ له"
          },
          "ar": "وَلَمْ يَكُن لَّهُۥ كُفُوًا",
          "trans": {
            "id": "'dan tidak ada seorangpun yang setara dengan Dia' — klausa pertama ay. 4 (4a).",
            "en": "'Nor is there to Him any equivalent' — first clause of verse 4 (4a).",
            "ar": ""
          },
          "note": {
            "id": "Cermin B: ketidaksetaraan makhluk dengan Allah. Belahan 4a hanya terverifikasi dari diagram + aplikasi, bukan dari prosa posting asli.",
            "en": "Mirror of B: no creature equals Allah. The 4a split is verified only from the diagram and the app, not from the original post's prose.",
            "ar": "مرآة B: لا مساواة لمخلوق مع الله. وشطر 4أ موثّق من المخطط والتطبيق فقط، لا من نثر المنشور الأصلي."
          }
        },
        {
          "pair": "A",
          "lab": "A′",
          "ref": "112:4b",
          "mirror": 0,
          "theme": {
            "id": "Penutup: aḥad",
            "en": "Closing: aḥad",
            "ar": "الخاتمة: أحد"
          },
          "ar": "أَحَدٌۢ",
          "trans": {
            "id": "'seorangpun' — kata penutup ay. 4 (4b).",
            "en": "'any one' — the closing word of verse 4 (4b).",
            "ar": ""
          },
          "note": {
            "id": "Cermin A: kata penutup aḥad — 'satu' dari sekian banyak makhluk yang lebih rendah. Rima aḥad↔aḥad menyegel cincin; juga bingkai Marasid Suyuti.",
            "en": "Mirror of A: the closing word aḥad — 'one' of many lesser beings. The rhyme aḥad↔aḥad seals the ring; also the Marasid frame of al-Suyuti.",
            "ar": "مرآة A: كلمة الختام أحد — «واحد» من كثير من المخلوقات الأدنى. وقافية أحد↔أحد تختم الحلقة؛ وهي أيضًا إطار مراصد المطالع للسيوطي."
          }
        }
      ]
    },
    "falaq": {
      "mapStatus": "draft",
      "pivotIndex": 2,
      "title": {
        "id": "Struktur cincin — Al-Falaq (QS 113), MODEL UTAMA (QuranClub / Talha Ghannam): cincin lima ayat, pusat ay. 3 — DRAF",
        "en": "Ring structure — Al-Falaq (QS 113), MAIN MODEL (QuranClub / Talha Ghannam): the five-verse ring, centre verse 3 — DRAFT",
        "ar": "البنية الحلقية — الفلق (113)، النموذج الرئيس (QuranClub / طلحة غنام): حلقة الآيات الخمس، المركز الآية 3 — مسودة"
      },
      "source": {
        "id": "QuranClub / Talha Ghannam, “Ring Structure: Surah Al-Falaq” — naskah lengkap talhaghannam.com/reflections/ring-structure-surah-al-falaq/ (2026-04-14) + deskripsi video YouTube Shorts (Re7gKvnj5L4) + TikTok @talhaghannam, dibaca verbatim. Video lanjutan “Echoes of Escape [113:3]” memperkuat poros ay. 3 lewat bunyi akhir ayat. Sumber populer, bukan jurnal peer-review / monograf akademik. Cuypers 1997 (MIDEO 23) belum dibaca.",
        "en": "QuranClub / Talha Ghannam, 'Ring Structure: Surah Al-Falaq' — the full script at talhaghannam.com/reflections/ring-structure-surah-al-falaq/ (14 Apr 2026), the YouTube Shorts description (Re7gKvnj5L4) and TikTok @talhaghannam, read verbatim. The follow-up video 'Echoes of Escape [113:3]' reinforces the verse-3 pivot through the verse-endings' sounds. Popular sources, not a peer-reviewed journal / academic monograph. Cuypers 1997 (MIDEO 23) not yet read.",
        "ar": "QuranClub / طلحة غنام، «Ring Structure: Surah Al-Falaq» — النص الكامل في talhaghannam.com/reflections/ring-structure-surah-al-falaq/ ‏(2026-04-14) ووصف فيديو YouTube Shorts ‏(Re7gKvnj5L4) وTikTok ‏@talhaghannam، مقروءة حرفيًا. والفيديو اللاحق «Echoes of Escape [113:3]» يعزز محور الآية 3 بأصوات أواخر الآيات. مصادر شعبية، لا مجلة محكّمة ولا دراسة أكاديمية. وكويبرس 1997 (MIDEO ‏23) لم يُقرأ بعد."
      },
      "modelNote": {
        "id": "MODEL UTAMA QS 113 (direkomendasikan) — DRAF. Cincin lima ayat: A 1 | B 2 | C 3 | B′ 4 | A′ 5; poros ay. 3 (ghāsiq iẓā waqab — kegelapan malam yang pekat, titik terendah sekaligus titik balik). Perjalanan surah: fajar/harapan (1) → kejahatan makhluk secara umum (2) → kegelapan total (3) → sihir (4) → dengki (5), lalu kembali ke fajar karena sunnah membacanya tiga kali pagi-petang. CATATAN KEJUJURAN: (1) Sumber populer; Cuypers 1997 (MIDEO 23) dan A Qur'anic Apocalypse Seksi III belum dibaca — bila terbaca kelak dan skemanya berbeda, model ini harus ditinjau ulang. (2) Varian Heavenly Order aplikasi (falaqHO: A 1 / B-CTR 2 / A′ 3–5, pusat ay. 2) tampil sebagai varian DRAF terpisah; keduanya bersaing soal pusat (ay. 2 vs ay. 3) dan tidak digabung. (3) Saksi klasik atas maqsud: al-Biqa'i, Nazm al-Durar — berlindung dari kejahatan segala yang terbelah, lahir dan batin; bukan saksi atas cincin. (4) QS 113 tidak ada di Marasid al-Matali' Suyuti (celah 86–113) — netral, bukan bukti melawan.",
        "en": "MAIN MODEL of QS 113 (recommended) — DRAFT. A five-verse ring: A 1 | B 2 | C 3 | B′ 4 | A′ 5; pivot verse 3 (ghāsiq iẓā waqab — the engulfing darkness of night, the lowest point and the turning point). The surah's journey: daybreak/hope (1) → the evil of creation in general (2) → total darkness (3) → magic (4) → envy (5), then back to daybreak, since it is sunnah to recite it three times morning and evening. HONESTY NOTES: (1) Popular sources; Cuypers 1997 (MIDEO 23) and A Qur'anic Apocalypse Section III are unread — if read later and their scheme differs, this model must be revisited. (2) The Heavenly Order app variant (falaqHO: A 1 / B-CTR 2 / A′ 3–5, centre verse 2) appears as a separate DRAFT variant; the two compete over the centre (verse 2 vs verse 3) and are not merged. (3) Classical witness to the maqsud: al-Biqa'i, Nazm al-Durar — refuge from the evil of all that is cleft open, outward and inward; not a witness to the ring. (4) QS 113 is absent from al-Suyuti's Marasid al-Matali' (the 86–113 gap) — neutral, not evidence against.",
        "ar": "النموذج الرئيس لسورة 113 (مُوصى به) — مسودة. حلقة الآيات الخمس: A ‏1 | B ‏2 | C ‏3 | B′ ‏4 | A′ ‏5؛ والمحور الآية 3 (غاسق إذا وقب — ظلمة الليل الغامرة، أدنى نقطة ونقطة التحول). ورحلة السورة: الفجر/الأمل (1) ← شر المخلوقات عمومًا (2) ← الظلمة الكاملة (3) ← السحر (4) ← الحسد (5)، ثم العود إلى الفجر لأن السنة قراءتها ثلاثًا صباحًا ومساءً. وملاحظات الصدق: (1) مصادر شعبية؛ وكويبرس 1997 (MIDEO ‏23) وA Qur'anic Apocalypse القسم III لم يُقرأا — فإن قُرئا لاحقًا وكان مخططهما مختلفًا وجب مراجعة هذا النموذج. (2) صيغة تطبيق Heavenly Order ‏(falaqHO: ‏A 1 / B-CTR ‏2 / A′ ‏3–5، المركز الآية 2) تظهر صيغةً منفصلة مسودة؛ والصيغتان تتنافسان على المركز (الآية 2 مقابل الآية 3) ولا تُدمجان. (3) شاهد كلاسيكي على المقصود: البقاعي، نظم الدرر — الاستعاذة من شر كل ما انفلق من الخلق ظاهرًا وباطنًا؛ لا شاهد على الحلقة. (4) سورة 113 غائبة عن مراصد المطالع للسيوطي (فجوة 86–113) — محايد، لا دليل ضدها."
      },
      "segments": [
        {
          "pair": "A",
          "lab": "A",
          "ref": "113:1",
          "mirror": 4,
          "theme": {
            "id": "Pembuka: berlindung kepada Tuhan fajar",
            "en": "Opening: refuge in the Lord of daybreak",
            "ar": "الافتتاح: الاستعاذة برب الفلق"
          },
          "ar": "قُلْ أَعُوذُ بِرَبِّ ٱلْفَلَقِ",
          "trans": {
            "id": "'Katakanlah: Aku berlindung kepada Tuhan Yang Menguasai subuh' (113:1) — surah dibuka dengan harapan: cahaya fajar.",
            "en": "'Say: I seek refuge in the Lord of daybreak' (113:1) — the surah opens with hope: the light of dawn.",
            "ar": ""
          },
          "note": {
            "id": "Sisi A — pasangan cerminnya A′ (113:5): fajar di awal dijawab pendengki di akhir — cahaya di ujung terowongan; sunnah membacanya tiga kali membuat ayat terakhir berputar kembali ke ayat pertama (QuranClub).",
            "en": "Side A — its mirror partner is A′ (113:5): daybreak at the start is answered by the envier at the end — light at the end of the tunnel; the sunnah of reciting it three times loops the last verse back to the first (QuranClub).",
            "ar": "طرف A — قرينته المرآوية A′ ‏(113:5): الفجر في البدء جوابه الحاسد في الختام — نور في آخر النفق؛ وسنة قراءتها ثلاثًا تعيد الآية الأخيرة إلى الأولى (QuranClub)."
          }
        },
        {
          "pair": "B",
          "lab": "B",
          "ref": "113:2",
          "mirror": 3,
          "theme": {
            "id": "Kejahatan makhluk secara umum",
            "en": "The evil of creation in general",
            "ar": "شر ما خلق عمومًا"
          },
          "ar": "مِن شَرِّ مَا خَلَقَ",
          "trans": {
            "id": "'dari kejahatan makhluk-Nya' (113:2).",
            "en": "'From the evil of that which He created' (113:2).",
            "ar": ""
          },
          "note": {
            "id": "Sisi B — pasangan cerminnya B′ (113:4): kejahatan makhluk secara umum dijawab kejahatan sihir secara khusus — para peniup buhul termasuk manusia terburuk yang rela mengorbankan diri untuk mencelakakan, dan Allah-lah Pencipta sihir itu, bukan para penyihir (QuranClub). Menurut hitungan al-Razi (via Suyuti, Tanasuq hlm. 180), ay. 2 adalah rumusan umum; tiga ancaman khusus adalah 113:3–5.",
            "en": "Side B — its mirror partner is B′ (113:4): the evil of creation in general is answered by the specific evil of magic — the blowers in knots are among the worst of people, willing to sacrifice themselves to harm, and Allah is the Creator of magic, not the sorcerers (QuranClub). In al-Razi's count (via al-Suyuti, Tanasuq p. 180), verse 2 is the general formula; the three specific threats are 113:3–5.",
            "ar": "طرف B — قرينته المرآوية B′ ‏(113:4): شر المخلوقات عمومًا جوابه شر السحر خاصًا — النفاثات من شر الناس، يضحّون بأنفسهم للإضرار، والله خالق السحر لا السحرة (QuranClub). وفي عدّ الرازي (عبر السيوطي، تناسق الدرر ص 180) الآية 2 صيغة عامة؛ والتهديدات الثلاثة الخاصة هي 113:3–5."
          }
        },
        {
          "pair": "C",
          "lab": "C",
          "ref": "113:3",
          "mirror": 2,
          "theme": {
            "id": "POROS: kegelapan malam yang pekat",
            "en": "PIVOT: the engulfing darkness of night",
            "ar": "المحور: ظلمة الليل الغاسق"
          },
          "ar": "وَمِن شَرِّ غَاسِقٍ إِذَا وَقَبَ",
          "trans": {
            "id": "'dan dari kejahatan malam apabila telah gelap gulita' (113:3).",
            "en": "'And from the evil of darkness when it settles' (113:3).",
            "ar": ""
          },
          "note": {
            "id": "POROS model ini: titik terendah perjalanan — kegelapan di atas kegelapan, saat sepenuhnya terkepung — sekaligus titik balik: dari sini surah mulai naik kembali dengan menyebut sumber-sumber bahaya dari yang terbesar (sihir) ke yang paling ringan (dengki). Video lanjutan QuranClub: bunyi akhir waqab (qalqalah bā') memantul seperti bola — titik terendah menjadi titik pantul.",
            "en": "The PIVOT of this model: the journey's lowest point — darkness upon darkness, the moment of being completely engulfed — and also the turning point: from here the surah rises back, naming the sources of harm from the greatest (magic) to the mildest (envy). QuranClub's follow-up video: the ending sound waqab (the qalqalah of bā') bounces like a ball — the lowest point becomes the rebound point.",
            "ar": "محور هذا النموذج: أدنى نقطة في الرحلة — ظلمة فوق ظلمة، لحظة الإحاطة الكاملة — ونقطة التحول أيضًا: ومن هنا تبدأ السورة الصعود بتسمية مصادر الضرر من الأعظم (السحر) إلى الأخف (الحسد). وفي فيديو QuranClub اللاحق: صوت ختام وقب (قلقلة الباء) يرتد كالكرة — فأدنى نقطة تصير نقطة ارتداد."
          }
        },
        {
          "pair": "B",
          "lab": "B′",
          "ref": "113:4",
          "mirror": 1,
          "theme": {
            "id": "Sihir: peniup buhul",
            "en": "Magic: the blowers in knots",
            "ar": "السحر: النفاثات في العقد"
          },
          "ar": "وَمِن شَرِّ ٱلنَّفَّٰثَٰتِ فِى ٱلْعُقَدِ",
          "trans": {
            "id": "'dan dari kejahatan wanita-wanita tukang sihir yang menghembus pada buhul-buhul' (113:4).",
            "en": "'And from the evil of the blowers in knots' (113:4).",
            "ar": ""
          },
          "note": {
            "id": "Cermin B: sihir sebagai kejahatan khusus pertama sesudah poros — lihat catatan B.",
            "en": "Mirror of B: magic as the first specific evil after the pivot — see the note on B.",
            "ar": "مرآة B: السحر أول شر خاص بعد المحور — انظر ملاحظة B."
          }
        },
        {
          "pair": "A",
          "lab": "A′",
          "ref": "113:5",
          "mirror": 0,
          "theme": {
            "id": "Penutup: pendengki bila dengki",
            "en": "Closing: the envier when he envies",
            "ar": "الخاتمة: حاسد إذا حسد"
          },
          "ar": "وَمِن شَرِّ حَاسِدٍ إِذَا حَسَدَ",
          "trans": {
            "id": "'dan dari kejahatan pendengki bila ia dengki' (113:5).",
            "en": "'And from the evil of an envier when he envies' (113:5).",
            "ar": ""
          },
          "note": {
            "id": "Cermin A: dengki adalah lapisan kegelapan paling ringan — keinginan batin, bukan tindakan — sehingga surah berakhir di ambang cahaya dan berputar kembali ke fajar (QuranClub).",
            "en": "Mirror of A: envy is the lightest layer of darkness — an inward wish, not an act — so the surah ends at the threshold of light and loops back to daybreak (QuranClub).",
            "ar": "مرآة A: الحسد أخف طبقات الظلمة — رغبة باطنة لا فعل — فتنتهي السورة على عتبة النور وتعود إلى الفجر (QuranClub)."
          }
        }
      ]
    },
    "falaqHO": {
      "mapStatus": "draft",
      "pivotIndex": 1,
      "title": {
        "id": "Struktur tiga bagian — Al-Falaq (QS 113), Varian (Heavenly Order, aplikasi): A 1 / B-CTR 2 / A′ 3–5, pusat ay. 2 — DRAF",
        "en": "Three-part structure — Al-Falaq (QS 113), Variant (Heavenly Order, app): A 1 / B-CTR 2 / A′ 3–5, centre verse 2 — DRAFT",
        "ar": "بنية الأقسام الثلاثة — الفلق (113)، صيغة (Heavenly Order، التطبيق): A ‏1 / B-CTR ‏2 / A′ ‏3–5، المركز الآية 2 — مسودة"
      },
      "source": {
        "id": "Heavenly Order, aplikasi (heavenlyorder.app/surah/113) — tampilan STRUCTURE VIEW + QURANIC TEXT ('B … ◆ Center'), dibaca langsung. Tidak ditemukan prosa Substack yang menjelaskan struktur ini. Sumber populer, bukan jurnal peer-review / monograf akademik.",
        "en": "Heavenly Order, the app (heavenlyorder.app/surah/113) — the STRUCTURE VIEW and QURANIC TEXT ('B … ◆ Center'), read directly. No Substack prose explaining this structure was found. A popular source, not a peer-reviewed journal / academic monograph.",
        "ar": "Heavenly Order، التطبيق (heavenlyorder.app/surah/113) — عرض STRUCTURE VIEW وQURANIC TEXT ‏(«B … ◆ Center»)، مقروء مباشرة. ولم يُعثر على نثر Substack يشرح هذه البنية. مصدر شعبي، لا مجلة محكّمة ولا دراسة أكاديمية."
      },
      "modelNote": {
        "id": "VARIAN QS 113 — DRAF. Tiga bagian: A 1 | B (pusat) 2 | A′ 3–5. Pusatnya ay. 2 (min sharri mā khalaq — kejahatan segala yang diciptakan) sebagai rumusan umum yang menaungi tiga ancaman khusus (3–5). CATATAN KEJUJURAN: (1) Hanya bersandar pada teks aplikasi; tidak ada penjelasan prosa atas pemilihan pusat ay. 2. (2) Bersaing langsung dengan model utama QuranClub (pusat ay. 3); keduanya tidak digabung. (3) Perhatikan: hitungan al-Razi (via Suyuti, Tanasuq hlm. 180) menempatkan 113:2 sebagai rumusan umum, dan tiga ancaman khusus adalah 113:3–5 — pembacaan ini justru mendukung struktur tiga bagian ini (umum → khusus), meski bukan bukti atas pemilihan pusat.",
        "en": "VARIANT of QS 113 — DRAFT. Three parts: A 1 | B (centre) 2 | A′ 3–5. Its centre is verse 2 (min sharri mā khalaq — the evil of all that He created) as the general formula covering the three specific threats (3–5). HONESTY NOTES: (1) It rests only on the app's text; there is no prose explanation for choosing verse 2 as the centre. (2) It competes directly with the QuranClub main model (centre verse 3); the two are not merged. (3) Note: al-Razi's count (via al-Suyuti, Tanasuq p. 180) treats 113:2 as the general formula and the three specific threats as 113:3–5 — a reading that fits this three-part structure (general → specific), though it is not evidence for the choice of centre.",
        "ar": "صيغة سورة 113 — مسودة. ثلاثة أقسام: A ‏1 | B (المركز) ‏2 | A′ ‏3–5. ومركزها الآية 2 (من شر ما خلق — شر كل ما خلق) صيغةً عامة تشمل التهديدات الثلاثة الخاصة (3–5). وملاحظات الصدق: (1) تستند إلى نص التطبيق فقط؛ ولا شرح نثري لاختيار الآية 2 مركزًا. (2) تنافس مباشرة النموذج الرئيس QuranClub (المركز الآية 3)؛ والصيغتان لا تُدمجان. (3) لاحظ: عدّ الرازي (عبر السيوطي، تناسق الدرر ص 180) يجعل 113:2 صيغة عامة والتهديدات الثلاثة الخاصة 113:3–5 — قراءة تناسب هذه البنية الثلاثية (عام ← خاص)، وإن لم تكن دليلًا على اختيار المركز."
      },
      "segments": [
        {
          "pair": "A",
          "lab": "A",
          "ref": "113:1",
          "mirror": 2,
          "theme": {
            "id": "Pembuka: Tuhan fajar",
            "en": "Opening: the Lord of daybreak",
            "ar": "الافتتاح: رب الفلق"
          },
          "ar": "قُلْ أَعُوذُ بِرَبِّ ٱلْفَلَقِ",
          "trans": {
            "id": "'Katakanlah: Aku berlindung kepada Tuhan Yang Menguasai subuh' (113:1).",
            "en": "'Say: I seek refuge in the Lord of daybreak' (113:1).",
            "ar": ""
          },
          "note": {
            "id": "Sisi A — pasangan cerminnya A′ (113:3–5): perlindungan yang diminta di awal dijawab rincian bahaya di akhir.",
            "en": "Side A — its mirror partner is A′ (113:3–5): the refuge sought at the start is answered by the detail of the dangers at the end.",
            "ar": "طرف A — قرينته المرآوية A′ ‏(113:3–5): الاستعاذة المطلوبة في البدء جوابها تفصيل الأخطار في الختام."
          }
        },
        {
          "pair": "B",
          "lab": "B",
          "ref": "113:2",
          "mirror": 1,
          "theme": {
            "id": "PUSAT: kejahatan segala yang diciptakan",
            "en": "CENTRE: the evil of all that He created",
            "ar": "المركز: شر ما خلق"
          },
          "ar": "مِن شَرِّ مَا خَلَقَ",
          "trans": {
            "id": "'dari kejahatan makhluk-Nya' (113:2).",
            "en": "'From the evil of that which He created' (113:2).",
            "ar": ""
          },
          "note": {
            "id": "PUSAT model ini: rumusan umum yang menaungi ketiga ancaman khusus (gelap, sihir, dengki). Menurut hitungan al-Razi, inilah fungsi 113:2 — judul umum, bukan ancaman keempat.",
            "en": "The CENTRE of this model: the general formula covering the three specific threats (darkness, magic, envy). In al-Razi's count, this is the function of 113:2 — a general heading, not a fourth threat.",
            "ar": "مركز هذا النموذج: الصيغة العامة الشاملة للتهديدات الثلاثة الخاصة (الظلمة والسحر والحسد). وفي عدّ الرازي هذه وظيفة 113:2 — عنوان عام لا تهديد رابع."
          }
        },
        {
          "pair": "A",
          "lab": "A′",
          "ref": "113:3–5",
          "mirror": 0,
          "theme": {
            "id": "Tiga ancaman khusus",
            "en": "The three specific threats",
            "ar": "التهديدات الثلاثة الخاصة"
          },
          "ar": "وَمِن شَرِّ غَاسِقٍ إِذَا وَقَبَ",
          "trans": {
            "id": "'dan dari kejahatan malam apabila telah gelap gulita, dan dari kejahatan wanita-wanita tukang sihir yang menghembus pada buhul-buhul, dan dari kejahatan pendengki bila ia dengki' (113:3–5).",
            "en": "'And from the evil of darkness when it settles, and from the evil of the blowers in knots, and from the evil of an envier when he envies' (113:3–5).",
            "ar": ""
          },
          "note": {
            "id": "Cermin A: tiga ancaman khusus — gelap (3), sihir (4), dengki (5) — sebagai perincian rumusan umum di B.",
            "en": "Mirror of A: the three specific threats — darkness (3), magic (4), envy (5) — as the detail of the general formula in B.",
            "ar": "مرآة A: التهديدات الثلاثة الخاصة — الظلمة (3) والسحر (4) والحسد (5) — تفصيلًا للصيغة العامة في B."
          }
        }
      ]
    },
    "nas": {
      "mapStatus": "draft",
      "pivotIndex": -1,
      "title": {
        "id": "Struktur PARALEL — An-Nas (QS 114), (Heavenly Order, aplikasi): ABC / A′B′C′, BUKAN cincin — DRAF",
        "en": "PARALLEL structure — An-Nas (QS 114), (Heavenly Order, app): ABC / A′B′C′, NOT a ring — DRAFT",
        "ar": "بنية متوازية — الناس (114)، (Heavenly Order، التطبيق): ABC / A′B′C′، ليست حلقة — مسودة"
      },
      "source": {
        "id": "Heavenly Order, aplikasi (heavenlyorder.app/surah/114) — tampilan STRUCTURE VIEW + QURANIC TEXT (pasangan ↔ A/A′, B/B′, C/C′), dibaca langsung. Tidak ditemukan prosa Substack yang menjelaskan pemasangan ini. Sumber populer, bukan jurnal peer-review / monograf akademik. Farrin, Baalbaki (ed.) 2014 (cincin al-Nas) belum dibaca — tautan unduh AUB 404.",
        "en": "Heavenly Order, the app (heavenlyorder.app/surah/114) — the STRUCTURE VIEW and QURANIC TEXT (the ↔ pairs A/A′, B/B′, C/C′), read directly. No Substack prose explaining these pairings was found. A popular source, not a peer-reviewed journal / academic monograph. Farrin, Baalbaki (ed.) 2014 (the al-Nas ring) unread — the AUB download link returns 404.",
        "ar": "Heavenly Order، التطبيق (heavenlyorder.app/surah/114) — عرض STRUCTURE VIEW وQURANIC TEXT (أزواج ↔ ‏A/A′ وB/B′ وC/C′)، مقروء مباشرة. ولم يُعثر على نثر Substack يشرح هذه المقابلات. مصدر شعبي، لا مجلة محكّمة ولا دراسة أكاديمية. وفارين، Baalbaki (ed.) ‏2014 (حلقة الناس) لم يُقرأ — رابط تنزيل AUB يعيد 404."
      },
      "modelNote": {
        "id": "STRUKTUR PARALEL QS 114 — DRAF. Dua paruh sejajar ABC/A′B′C′: A 1 / B 2 / C 3 // A′ 4 / B′ 5 / C′ 6 — pivotIndex: -1 mengikuti preseden inshiqaq. BUKAN CINCIN: tidak ada pusat/poros; jangan ditampilkan sebagai cincin. CATATAN KEJUJURAN: (1) Pemasangan A↔A′, B↔B′, C↔C′ bersifat posisional (paruh pertama ↔ paruh kedua berurutan); aplikasi tidak memberi penjelasan prosa atas pemasangan itu. (2) Saksi kedua atas belahan 3+3 (bukan atas pemasangan): Quran Architecture, 'Surah An-Nās (114): Structure and Analysis' — bacaan linear 3 tahap (1–3 / 4–5 / 6), 'A proposed reading'. (3) Cincin internal QS 114 yang diklaim Farrin (Baalbaki ed. 2014) BELUM terverifikasi — bila makalah itu terbaca kelak dan skemanya berbeda, cincin Farrin masuk sebagai model utama tersendiri, bukan digabung dengan struktur paralel ini. (4) Saksi klasik atas bingkai: al-Suyuti, Marasid al-Matali' — surah dibuka dan ditutup kata an-nās (114:1↔114:6, lima kali pengulangan, tajānus); al-Biqa'i, Nazm al-Durar jil. 8 hlm. 611 — maqsud (berlindung dari kejahatan batin) + kaitan 114→1.",
        "en": "PARALLEL structure of QS 114 — DRAFT. Two parallel halves ABC/A′B′C′: A 1 / B 2 / C 3 // A′ 4 / B′ 5 / C′ 6 — pivotIndex: -1, following the inshiqaq precedent. NOT A RING: there is no centre or pivot; do not display it as a ring. HONESTY NOTES: (1) The A↔A′, B↔B′, C↔C′ pairings are positional (first half ↔ second half in order); the app gives no prose explanation for them. (2) A second witness to the 3+3 split (not to the pairings): Quran Architecture, 'Surah An-Nās (114): Structure and Analysis' — a linear three-stage reading (1–3 / 4–5 / 6), 'A proposed reading'. (3) The internal QS 114 ring claimed by Farrin (Baalbaki ed. 2014) is NOT yet verified — if that paper is read later and its scheme differs, Farrin's ring enters as its own main model, not merged with this parallel structure. (4) Classical witnesses to the frame: al-Suyuti, Marasid al-Matali' — the surah opens and closes with the word an-nās (114:1↔114:6, five repetitions, tajānus); al-Biqa'i, Nazm al-Durar vol. 8 p. 611 — the maqsud (refuge from inward evil) and the 114→1 link.",
        "ar": "بنية متوازية لسورة 114 — مسودة. نصفان متوازيان ABC/A′B′C′: ‏A 1 / B ‏2 / C ‏3 // A′ ‏4 / B′ ‏5 / C′ ‏6 — ‏pivotIndex: -1‏ على سابقة inshiqaq. ليست حلقة: لا مركز ولا محور؛ فلا تُعرض حلقةً. وملاحظات الصدق: (1) مقابلات A↔A′ وB↔B′ وC↔C′ موضعية (النصف الأول ↔ النصف الثاني بالترتيب)؛ والتطبيق لا يقدم شرحًا نثريًا لها. (2) شاهد ثانٍ على القسمة 3+3 (لا على المقابلات): Quran Architecture، «Surah An-Nās (114): Structure and Analysis» — قراءة خطية بثلاث مراحل (1–3 / 4–5 / 6)، «A proposed reading». (3) الحلقة الداخلية لسورة 114 التي يدعيها فارين (Baalbaki ed. ‏2014) لم تُوثق بعد — فإن قُرئت تلك الورقة لاحقًا وكان مخططها مختلفًا دخلت حلقة فارين نموذجًا رئيسًا مستقلًا لا مدموجة بهذه البنية المتوازية. (4) شاهدان كلاسيكيان على الإطار: السيوطي، مراصد المطالع — السورة تُفتتح وتُختم بكلمة الناس (114:1↔114:6، خمس تكرارات، تجانس)؛ والبقاعي، نظم الدرر ج 8 ص 611 — المقصود (الاستعاذة من الشر الباطن) وصلة 114←1."
      },
      "segments": [
        {
          "pair": "A",
          "lab": "A",
          "ref": "114:1",
          "mirror": 3,
          "theme": {
            "id": "Tuhan manusia — Rabb an-nās",
            "en": "Lord of mankind — Rabb an-nās",
            "ar": "رب الناس"
          },
          "ar": "قُلْ أَعُوذُ بِرَبِّ ٱلنَّاسِ",
          "trans": {
            "id": "'Katakanlah: Aku berlindung kepada Tuhan (yang memelihara dan menguasai) manusia' (114:1).",
            "en": "'Say: I seek refuge in the Lord of mankind' (114:1).",
            "ar": ""
          },
          "note": {
            "id": "Sisi A — pasangan paralelnya A′ (114:4): tempat berlindung (Tuhan manusia) berhadapan dengan bahaya yang dihindari (bisikan yang bersembunyi). Pemasangan posisional dari aplikasi; lihat catatan model.",
            "en": "Side A — its parallel partner is A′ (114:4): the refuge (the Lord of mankind) faces the danger avoided (the whisperer who withdraws). A positional pairing from the app; see the model note.",
            "ar": "طرف A — قرينه المتوازي A′ ‏(114:4): الملاذ (رب الناس) يقابل الخطر المتقى (الوسواس الخناس). مقابلة موضعية من التطبيق؛ انظر ملاحظة النموذج."
          }
        },
        {
          "pair": "B",
          "lab": "B",
          "ref": "114:2",
          "mirror": 4,
          "theme": {
            "id": "Raja manusia — Malik an-nās",
            "en": "Sovereign of mankind — Malik an-nās",
            "ar": "ملك الناس"
          },
          "ar": "مَلِكِ ٱلنَّاسِ",
          "trans": {
            "id": "'Raja manusia' (114:2).",
            "en": "'The Sovereign of mankind' (114:2).",
            "ar": ""
          },
          "note": {
            "id": "Sisi B — pasangan paralelnya B′ (114:5): Raja manusia berhadapan dengan bisikan ke dalam dada manusia.",
            "en": "Side B — its parallel partner is B′ (114:5): the King of mankind faces the whispering into the breasts of mankind.",
            "ar": "طرف B — قرينه المتوازي B′ ‏(114:5): ملك الناس يقابل الوسوسة في صدور الناس."
          }
        },
        {
          "pair": "C",
          "lab": "C",
          "ref": "114:3",
          "mirror": 5,
          "theme": {
            "id": "Sembahan manusia — Ilāh an-nās",
            "en": "God of mankind — Ilāh an-nās",
            "ar": "إله الناس"
          },
          "ar": "إِلَٰهِ ٱلنَّاسِ",
          "trans": {
            "id": "'Sembahan manusia' (114:3).",
            "en": "'The God of mankind' (114:3).",
            "ar": ""
          },
          "note": {
            "id": "Sisi C — pasangan paralelnya C′ (114:6): Sembahan manusia berhadapan dengan asal bisikan (jin dan manusia). Tiga sifat 1–3 adalah satu rangkaian tanpa kata sambung (tanpa waw) — 'seolah satu sifat' menurut Biqa'i.",
            "en": "Side C — its parallel partner is C′ (114:6): the God of mankind faces the origin of the whispering (jinn and mankind). The three attributes 1–3 form one chain with no conjunction (no wāw) — 'as if a single attribute', according to al-Biqa'i.",
            "ar": "طرف C — قرينه المتوازي C′ ‏(114:6): إله الناس يقابل مصدر الوسوسة (الجنة والناس). والصفات الثلاث 1–3 سلسلة واحدة بلا عطف (بلا واو) — «كأنها صفة واحدة» عند البقاعي."
          }
        },
        {
          "pair": "A",
          "lab": "A′",
          "ref": "114:4",
          "mirror": 0,
          "theme": {
            "id": "Bisikan yang bersembunyi — al-waswās al-khannās",
            "en": "The retreating whisperer — al-waswās al-khannās",
            "ar": "الوسواس الخناس"
          },
          "ar": "مِن شَرِّ ٱلْوَسْوَاسِ ٱلْخَنَّاسِ",
          "trans": {
            "id": "'Dari kejahatan (bisikan) syaitan yang biasa bersembunyi' (114:4).",
            "en": "'From the evil of the retreating whisperer' (114:4).",
            "ar": ""
          },
          "note": {
            "id": "Paralel A: satu ancaman — waswasah — diuraikan dua ayat berikutnya (5–6). Menurut al-Razi (via Suyuti, Tanasuq hlm. 180), inilah 'satu ancaman' yang berhadapan dengan tiga sifat.",
            "en": "Parallel to A: a single threat — whispering — described in the next two verses (5–6). According to al-Razi (via al-Suyuti, Tanasuq p. 180), this is the 'one threat' facing the three attributes.",
            "ar": "موازي A: تهديد واحد — الوسوسة — يُشرح في الآيتين التاليتين (5–6). وعند الرازي (عبر السيوطي، تناسق الدرر ص 180) هذا هو «التهديد الواحد» مقابل الصفات الثلاث."
          }
        },
        {
          "pair": "B",
          "lab": "B′",
          "ref": "114:5",
          "mirror": 1,
          "theme": {
            "id": "Bisikan ke dalam dada",
            "en": "Whispering into the breasts",
            "ar": "يوسوس في صدور الناس"
          },
          "ar": "ٱلَّذِى يُوَسْوِسُ فِى صُدُورِ ٱلنَّاسِ",
          "trans": {
            "id": "'yang membisikkan (kejahatan) ke dalam dada manusia' (114:5).",
            "en": "'Who whispers [evil] into the breasts of mankind' (114:5).",
            "ar": ""
          },
          "note": {
            "id": "Paralel B: tempat bisikan — dada manusia — berhadapan dengan Raja manusia (2).",
            "en": "Parallel to B: the place of whispering — the breasts of mankind — faces the King of mankind (2).",
            "ar": "موازي B: موضع الوسوسة — صدور الناس — يقابل ملك الناس (2)."
          }
        },
        {
          "pair": "C",
          "lab": "C′",
          "ref": "114:6",
          "mirror": 2,
          "theme": {
            "id": "Dari jin dan manusia",
            "en": "From among the jinn and mankind",
            "ar": "من الجنة والناس"
          },
          "ar": "مِنَ ٱلْجِنَّةِ وَٱلنَّاسِ",
          "trans": {
            "id": "'dari (golongan) jin dan manusia' (114:6).",
            "en": "'From among the jinn and mankind' (114:6).",
            "ar": ""
          },
          "note": {
            "id": "Paralel C: asal bisikan (jin dan manusia) berhadapan dengan Sembahan manusia (3). Kata an-nās kelima — penutup surah sekaligus penutup Qur'an; bingkai Marasid: dibuka dan ditutup kata an-nās.",
            "en": "Parallel to C: the origin of the whispering (jinn and mankind) faces the God of mankind (3). The fifth an-nās — closing the surah and the whole Qur'an; the Marasid frame: opened and closed with the word an-nās.",
            "ar": "موازي C: مصدر الوسوسة (الجنة والناس) يقابل إله الناس (3). وكلمة الناس الخامسة — خاتمة السورة وخاتمة القرآن؛ وإطار المراصد: تُفتتح وتُختم بكلمة الناس."
          }
        }
      ]
    }
  },
  "layers": {
    "pair-muawwidhatayn": {
      "type": "pair-layer",
      "surahs": [
        113,
        114
      ],
      "scheme": "AB / B′A′",
      "status": "draft — dengan rekomendasi naik ke TERVALIDASI (atribusi), keputusan pengguna (§6.3 dossier)",
      "segments": [
        {
          "lab": "A",
          "ref": "113:1",
          "id": "SATU sifat Allah: Rabb al-falaq (Tuhan fajar)",
          "en": "ONE attribute of Allah: Rabb al-falaq (Lord of daybreak)",
          "ar": "صفة واحدة لله: رب الفلق"
        },
        {
          "lab": "B",
          "ref": "113:2–5",
          "id": "Ancaman-ancaman: rumusan umum 113:2 + tiga ancaman khusus 113:3–5 (ghāsiq, naffāthāt, ḥāsid)",
          "en": "Threats: the general formula 113:2 + three specific threats 113:3–5 (ghāsiq, naffāthāt, ḥāsid)",
          "ar": "التهديدات: الصيغة العامة 113:2 + ثلاثة تهديدات خاصة 113:3–5 (الغاسق والنفاثات والحاسد)"
        },
        {
          "lab": "B′",
          "ref": "114:1–3",
          "id": "TIGA sifat Allah: Rabb (1), Malik (2), Ilāh (3) an-nās",
          "en": "THREE attributes of Allah: Rabb (1), Malik (2), Ilāh (3) of mankind",
          "ar": "ثلاث صفات لله: الرب (1) والملك (2) والإله (3) للناس"
        },
        {
          "lab": "A′",
          "ref": "114:4–6",
          "id": "SATU ancaman: al-waswās al-khannās (4), diuraikan 114:5–6",
          "en": "ONE threat: al-waswās al-khannās (4), described in 114:5–6",
          "ar": "تهديد واحد: الوسواس الخناس (4)، ويُشرح في 114:5–6"
        }
      ],
      "sources": {
        "id": "al-Razi via Farrin 2014 hlm. 24 (cat. kaki 4: Mafatih 16:200) + Farrin App. B; al-Razi via al-Suyuti, Tanasuq hlm. 173 & 180 (Shamela; cat. kaki hlm. 180 mengutip al-Razi verbatim + rujukan Mafatih 8/763–764); Heavenly Order, 'Sūrah al-Falaq and Sūrah an-Nās' (2021-02-05) + 2 diagram PNG dibaca sebagai gambar; al-Biqa'i, Nazm al-Durar (luar vs dalam; via Farrin hlm. 22–23 + dibaca langsung QS 114:1).",
        "en": "al-Razi via Farrin 2014 p. 24 (n. 4: Mafatih 16:200) + Farrin App. B; al-Razi via al-Suyuti, Tanasuq pp. 173 & 180 (Shamela; n. on p. 180 quotes al-Razi verbatim + refs Mafatih 8/763–764); Heavenly Order, 'Sūrah al-Falaq and Sūrah an-Nās' (5 Feb 2021) + 2 PNG diagrams read as images; al-Biqa'i, Nazm al-Durar (outward vs inward; via Farrin pp. 22–23 + read directly at QS 114:1).",
        "ar": "الرازي عبر فارين 2014 ص 24 (الحاشية 4: مفاتيح 16:200) + ملحق B لفارين؛ والرازي عبر السيوطي، تناسق الدرر ص 173 و180 (شاملة؛ وحاشية ص 180 تنقل الرازي حرفيًا + مراجع مفاتيح 8/763–764)؛ وHeavenly Order، «Sūrah al-Falaq and Sūrah an-Nās» ‏(2021-02-05) + مخططان PNG مقروءان صورةً؛ والبقاعي، نظم الدرر (الخارج مقابل الداخل؛ عبر فارين ص 22–23 + مقروء مباشرة عند 114:1)."
      },
      "note": {
        "id": "Nuansa hitungan: tiga ancaman QS 113 adalah ghāsiq (3), naffāthāt (4), ḥāsid (5); 113:2 adalah rumusan umum, bukan ancaman keempat. Implementasi: tepi peta konsep CM_EDGES [\"falaq\",\"nas\"]. Status DRAF mengikuti instruksi gelombang; rekomendasi naik ke TERVALIDASI (atribusi) — lihat §6.3 dossier — karena atribusi klasik + Farrin terverifikasi dari dua jalur independen yang dibaca langsung.",
        "en": "Counting nuance: the three threats of QS 113 are ghāsiq (3), naffāthāt (4), ḥāsid (5); 113:2 is the general formula, not a fourth threat. Implementation: concept-map edge CM_EDGES [\"falaq\",\"nas\"]. Status DRAFT per the wave's instructions; recommended for promotion to VALIDATED (attribution) — see dossier §6.3 — because the classical + Farrin attribution is verified from two independently read sources.",
        "ar": "دقة العد: تهديدات سورة 113 الثلاثة هي الغاسق (3) والنفاثات (4) والحاسد (5)؛ و113:2 صيغة عامة لا تهديد رابع. والتنفيذ: حافة خريطة المفاهيم CM_EDGES ‏[\"falaq\",\"nas\"]. والحالة مسودة وفق تعليمات الموجة؛ والتوصية بالترقية إلى موثّق (نسبة) — انظر §6.3 من الملف — لأن النسبة الكلاسيكية + فارين موثّقة من مصدرين مستقلين مقروءين مباشرة."
      }
    },
    "pair-nas-fatihah": {
      "type": "pair-layer",
      "surahs": [
        114,
        1
      ],
      "scheme": "dovetail 114→1",
      "status": "draft",
      "segments": [
        {
          "lab": "A",
          "ref": "114:1–3",
          "id": "Tiga sifat: Rabb / Malik / Ilāh an-nās",
          "en": "Three attributes: Rabb / Malik / Ilāh of mankind",
          "ar": "ثلاث صفات: رب / ملك / إله الناس"
        },
        {
          "lab": "A′",
          "ref": "1:1–4",
          "id": "Tiga penyebutan Fatihah: Rabb al-ʿālamīn (1:1) / Mālik yawm ad-dīn (1:3) / iyyāka naʿbudu (1:4)",
          "en": "Three mentions in al-Fatiha: Rabb al-ʿālamīn (1:1) / Mālik yawm ad-dīn (1:3) / iyyāka naʿbudu (1:4)",
          "ar": "ثلاثة مواضع في الفاتحة: رب العالمين (1:1) / مالك يوم الدين (1:3) / إياك نعبد (1:4)"
        },
        {
          "lab": "B",
          "ref": "114:6",
          "id": "Penutup: jin dan manusia (negatif)",
          "en": "Closing: jinn and mankind (negative)",
          "ar": "الخاتمة: الجنة والناس (سلبًا)"
        },
        {
          "lab": "B′",
          "ref": "1:7",
          "id": "Penutup Fatihah: yang dimurkai + yang sesat; 114:6 kembali ke 1:1 (jin + manusia = all peoples)",
          "en": "Closing of al-Fatiha: those who earned anger + the astray; 114:6 returns to 1:1 (jinn + mankind = all peoples)",
          "ar": "خاتمة الفاتحة: المغضوب عليهم + الضالون؛ و114:6 تعود إلى 1:1 (الجن والإنس = العالمين)"
        }
      ],
      "sources": {
        "id": "al-Biqa'i, Nazm al-Durar QS 114 (jil. 8 hlm. 611; dibaca langsung): maqsud an-Nas maʿlūl dari maqsud al-Fatihah (muraqabah); 'ليرجع مقطع القرآن على مطلعه، ويلتحم مبدؤه بمرجعه'. Heavenly Order, 'Sūrah al-Fātiḥah and Sūrah an-Nās' (2021-01-29), dibaca langsung (mengutip Farrin bab 8).",
        "en": "al-Biqa'i, Nazm al-Durar on QS 114 (vol. 8 p. 611; read directly): the maqsud of an-Nas is the maʿlūl of the maqsud of al-Fatiha (muraqabah); 'so that the end of the Qur'an returns to its beginning'. Heavenly Order, 'Sūrah al-Fātiḥah and Sūrah an-Nās' (29 Jan 2021), read directly (citing Farrin ch. 8).",
        "ar": "البقاعي، نظم الدرر في سورة 114 (ج 8 ص 611؛ مقروء مباشرة): مقصود الناس معلول لمقصود الفاتحة (المراقبة)؛ «ليرجع مقطع القرآن على مطلعه، ويلتحم مبدؤه بمرجعه». وHeavenly Order، «Sūrah al-Fātiḥah and Sūrah an-Nās» ‏(2021-01-29)، مقروء مباشرة (ناقلًا فارين الفصل 8)."
      },
      "note": {
        "id": "Implementasi: tepi peta konsep CM_EDGES [\"nas\",\"fatihah\"]. Koordinator memeriksa duplikasi dengan modelNote Fatihah yang sudah ada — jangan gandakan.",
        "en": "Implementation: concept-map edge CM_EDGES [\"nas\",\"fatihah\"]. The coordinator checks for duplication with the existing Fatiha modelNote — do not duplicate.",
        "ar": "التنفيذ: حافة خريطة المفاهيم CM_EDGES ‏[\"nas\",\"fatihah\"]. وعلى المنسق التحقق من عدم التكرار مع ملاحظة نموذج الفاتحة الموجودة — بلا تكرار."
      }
    }
  },
  "MODEL_NAMES": {
    "ikhlas": "Al-Ikhlas (112) — MODEL UTAMA Varian 2, cincin lima pernyataan (Omer Abid + QuranClub) (DRAF)",
    "ikhlasHO": "Al-Ikhlas (112) — Varian 1 (Heavenly Order) (DRAF)",
    "falaq": "Al-Falaq (113) — MODEL UTAMA, cincin QuranClub (DRAF)",
    "falaqHO": "Al-Falaq (113) — varian Heavenly Order, pusat ay. 2 (DRAF)",
    "nas": "An-Nas (114) — PARALEL Heavenly Order, bukan cincin (DRAF)"
  },
  "RING_FOR_SURAH": {
    "112": "ikhlas",
    "113": "falaq",
    "114": "nas"
  },
  "CM_EDGES_add": [
    [
      "falaq",
      "nas"
    ],
    [
      "nas",
      "fatihah"
    ]
  ],
  "buttons_i18n": {
    "btnIkhlas": {
      "id": "Al-Ikhlas (112) — MODEL UTAMA Varian 2 (Omer Abid + QuranClub) — DRAF",
      "en": "Al-Ikhlas (112) — MAIN MODEL Variant 2 (Omer Abid + QuranClub) — DRAFT",
      "ar": "الإخلاص (112) — النموذج الرئيس الصيغة 2 (عمر عابد + QuranClub) — مسودة"
    },
    "btnIkhlasHO": {
      "id": "Al-Ikhlas (112) — Varian 1 (Heavenly Order) — DRAF",
      "en": "Al-Ikhlas (112) — Variant 1 (Heavenly Order) — DRAFT",
      "ar": "الإخلاص (112) — الصيغة 1 (Heavenly Order) — مسودة"
    },
    "btnFalaq": {
      "id": "Al-Falaq (113) — MODEL UTAMA, cincin QuranClub — DRAF",
      "en": "Al-Falaq (113) — MAIN MODEL, QuranClub ring — DRAFT",
      "ar": "الفلق (113) — النموذج الرئيس، حلقة QuranClub — مسودة"
    },
    "btnFalaqHO": {
      "id": "Al-Falaq (113) — varian Heavenly Order, pusat ay. 2 — DRAF",
      "en": "Al-Falaq (113) — Heavenly Order variant, centre verse 2 — DRAFT",
      "ar": "الفلق (113) — صيغة Heavenly Order، المركز الآية 2 — مسودة"
    },
    "btnNas": {
      "id": "An-Nas (114) — PARALEL Heavenly Order, bukan cincin — DRAF",
      "en": "An-Nas (114) — Heavenly Order PARALLEL, not a ring — DRAFT",
      "ar": "الناس (114) — متوازية Heavenly Order، ليست حلقة — مسودة"
    }
  },
  "counts": {
    "sebelum": 45,
    "sesudah": 50,
    "model_baru": 5,
    "titik_hitung_yang_diubah": [
      "<b>45</b> (baris 423)",
      "stat1 (ID/EN/AR)",
      "mmSub",
      "mmEsub",
      "laySub",
      "layFoot"
    ]
  }
}
```

## 11. PAKET CROSS-CHECK (untuk OpenClaw dan Gemini — bahan pembanding, BUKAN validasi)

> **Aturan lab:** cross-check HANYA bahan pembanding. Hasil cross-check tidak mengubah status apa pun; perubahan status hanya oleh keputusan pengguna (§9 standar-korpus.md). Bila cross-check menemukan skema yang berbeda, catat sebagai varian/konflik — jangan timpa model di §10 tanpa keputusan.

> **Status OpenClaw (pembaruan MEMORY.md 2026-12-01 07:35 PST):** agen 'Riset Korpus Qur'an' (xmie66jimn) berstatus **Sleeping** (bukan Running — bangun bila ada pesan). Kredit bulanan **$0.20 dari $0.20 habis 100%** ($0 tersisa); kredit ekstra **$3.82 tersedia** (tidak kedaluwarsa; $1.18 ekstra sudah dipakai bulan ini); **Hours 1.4 jam tersisa minggu ini**; pencarian web 212 dipakai bulan ini. Reset bulanan (1 Des UTC) **belum tercermin di dashboard per 15:35 UTC 1 Des** — tugas baru berjalan di kredit ekstra sampai reset mendarat. Aturan pengguna: maksimalkan OpenClaw sampai 90% dulu, lalu cross-check ke Gemini — ambang itu sudah terlewati, jadi **Gemini menjadi cross-checker berikutnya**; OpenClaw dipakai bila kredit bulanan sudah kembali.

### 11.1 QS 112 Al-Ikhlas

| Butir | Isi untuk cross-check |
|---|---|
| Skema yang diusulkan (MODEL UTAMA) | `ikhlas` — A 1 / B 2 / C 3a / B′ 3b / A′ 4; poros tunggal C = 3a (*lam yalid*) |
| Skema yang diusulkan (VARIAN) | `ikhlasHO` — A 1 / B 2 / C 3a / C′ 3b / B′ 4a / A′ 4b; pasangan pusat C/C′ (3a↔3b) |
| Sumber primer yang dibaca | Heavenly Order, "Sūrat al-Ikhlāṣ – Revisited" (Substack, 2021-05-14) — diagram Omer Abid + prosa; Heavenly Order, "Sūrat al-Ikhlāṣ" (Substack) — diagram + prosa; aplikasi heavenlyorder.app/surah/112 (STRUCTURE VIEW); QuranClub / Talha Ghannam, "Ring Structure: Al-Ikhlaas" (TikTok @talhaghannam); reel Instagram ross (@na3426877, 2026-04-21) |
| Status yang diusulkan | Keduanya **DRAF** (sumber populer; Cuypers 2004 belum dibaca) |
| Yang harus diperiksa | (1) Verifikasi kedua diagram Heavenly Order: apakah pemetaan 3a/3b dan 4a/4b sesuai yang dicatat di §3.1–3.2? (2) Apakah ada sumber akademik lain (buku/artikel) yang membahas struktur QS 112 — terutama Cuypers, "Une Lecture rhétorique et intertextuelle de la sourate al-Ikhlās", *MIDEO* 25–26 (2004): 141–175 — dan bila dapat diakses, apa skemanya? (3) Apakah ada skema ketiga yang bersaing (mis. dari AyahGuide, QuranReflect, atau artikel lain)? |

### 11.2 QS 113 Al-Falaq

| Butir | Isi untuk cross-check |
|---|---|
| Skema yang diusulkan (MODEL UTAMA) | `falaq` — A 1 / B 2 / C 3 / B′ 4 / A′ 5; poros ay. 3 (*ghāsiq iẓā waqab*) |
| Skema yang diusulkan (VARIAN) | `falaqHO` — A 1 / B (pusat) 2 / A′ 3–5; pusat ay. 2 (*min sharri mā khalaq*) |
| Sumber primer yang dibaca | QuranClub / Talha Ghannam, "Ring Structure: Surah Al-Falaq" — naskah lengkap talhaghannam.com/reflections/ring-structure-surah-al-falaq/ (2026-04-14) + deskripsi YouTube Shorts (Re7gKvnj5L4) + TikTok @talhaghannam (dibaca verbatim); video lanjutan "Echoes of Escape [113:3]"; Heavenly Order, aplikasi (heavenlyorder.app/surah/113) — STRUCTURE VIEW + QURANIC TEXT |
| Status yang diusulkan | Keduanya **DRAF** (sumber populer; Cuypers 1997 belum dibaca) |
| Yang harus diperiksa | (1) Verifikasi naskah QuranClub: apakah cincin luar 1↔5, cincin dalam 2↔4, pusat ay. 3 sesuai yang dicatat di §4.1? (2) Verifikasi tampilan aplikasi Heavenly Order QS 113: apakah pusat memang ay. 2? Adakah prosa Substack Heavenly Order tentang QS 113 yang terlewat? (3) Cuypers, *MIDEO* 23 (1997): 157–196 — bila dapat diakses, apa skema QS 113-nya? (4) Cuypers, *A Qur'anic Apocalypse* (2018) Seksi III — bila ada akses legal, apa skema QS 113–114-nya? |

### 11.3 QS 114 An-Nas

| Butir | Isi untuk cross-check |
|---|---|
| Skema yang diusulkan | `nas` — struktur PARALEL A 1 / B 2 / C 3 / A′ 4 / B′ 5 / C′ 6 (ABC/A′B′C′, TANPA pusat; `pivotIndex: -1`) — **BUKAN cincin** |
| Sumber primer yang dibaca | Heavenly Order, aplikasi (heavenlyorder.app/surah/114) — STRUCTURE VIEW + QURANIC TEXT; Quran Architecture, "Surah An-Nās (114): Structure and Analysis" (saksi kedua atas belahan 3+3) |
| Status yang diusulkan | **DRAF** (pemasangan posisional; cincin Farrin belum terverifikasi) |
| Yang harus diperiksa | (1) Verifikasi tampilan aplikasi Heavenly Order QS 114: apakah pasangan ↔ A/A′, B/B′, C/C′ sesuai yang dicatat di §5.2? (2) **Prioritas tertinggi gelombang ini:** cari teks Farrin, "Concentric Symmetry in the Qur'an: Suras al-Fatiha, al-Rahman, and al-Nas", dalam Baalbaki (ed.), *Jewett Chair of Arabic Occasional Papers*, Beirut: AUB, 2014, hlm. 1–24 — tautan unduh AUB mengembalikan 404 (2026-12-01); cari salinan legal lain (Academia, ResearchGate, perpustakaan universitas, arsip AUB). Bila terbaca, apa skema cincin al-Nas-nya, dan apakah berbeda dari struktur paralel ini? (3) Apakah ada sumber lain yang mengklaim cincin internal QS 114 (mis. AyahGuide, QuranReflect)? |

### 11.4 Lapisan pasangan 113↔114 — al-Mu'awwidhatayn

| Butir | Isi untuk cross-check |
|---|---|
| Skema yang diusulkan | Lapisan AB/B′A′: A 113:1 (1 sifat) / B 113:2–5 (ancaman) / B′ 114:1–3 (3 sifat) / A′ 114:4–6 (1 ancaman). Tema: QS 113 = bahaya luar; QS 114 = bahaya dalam |
| Sumber primer yang dibaca | al-Razi via Farrin 2014 hlm. 24 (cat. kaki 4: *Mafatih* 16:200) + App. B; al-Razi via al-Suyuti, *Tanasuq al-Durar* hlm. 173 & 180 (Shamela; cat. kaki hlm. 180 mengutip al-Razi verbatim + rujukan *Mafatih* 8/763–764); Heavenly Order, "Sūrah al-Falaq and Sūrah an-Nās" (2021-02-05) + 2 diagram PNG |
| Status yang diusulkan | **DRAF** mengikuti instruksi gelombang — **dengan rekomendasi naik ke TERVALIDASI (atribusi)**; keputusan di tangan pengguna (§6.3) |
| Yang harus diperiksa | (1) Bila ada akses ke *Mafatih al-ghayb* al-Razi (ed. 'Imad al-Barudi, Kairo: al-Maktaba al-Tawfiqiyya, 2003) — verifikasi langsung 16:200 dan 8/763–764: apakah bunyi al-Razi sesuai kutipan Farrin dan Suyuti? (2) Verifikasi *Tanasuq al-Durar* hlm. 173 & 180 dari Shamela: apakah pasangan 113–114, istilah *al-mu'awwadhāt*/*al-qawāqil*, dan alasan pendahuluan Falaq atas Nas sesuai yang dicatat di §6.2? (3) Apakah ada sumber klasik lain yang mencatat pasangan 113–114 secara eksplisit (mis. Ibn Jama'ah, *Kashf al-Ma'ani* 433–434)? |

### 11.5 Lapisan 114↔1 (penutup → pembuka)

| Butir | Isi untuk cross-check |
|---|---|
| Skema yang diusulkan | Lapisan `pair-nas-fatihah`: 114:1↔1:1 (*Rabb*), 114:2↔1:3 (*Mālik/Malik*), 114:3↔1:4 (*iyyāka naʿbudu*); 114:6↔1:7; 114:6 kembali ke 1:1 |
| Sumber primer yang dibaca | al-Biqa'i, *Nazm al-Durar* QS 114 (jil. 8 hlm. 611); Heavenly Order, "Sūrah al-Fātiḥah and Sūrah an-Nās" (2021-01-29) |
| Status yang diusulkan | **DRAF** |
| Yang harus diperiksa | (1) Verifikasi kutipan Biqa'i di §7.1 dari *Nazm al-Durar* jil. 8. (2) Apakah ada sumber lain yang membahas kaitan 114↔1 (mis. Farrin bab 8, yang dikutip Heavenly Order)? |

### 11.6 Daftar sumber yang TIDAK terbaca (untuk cross-checker — jangan ditebak, laporkan bila ditemukan)

- Cuypers, "Une Lecture rhétorique et intertextuelle de la sourate al-Ikhlās", *MIDEO* 25–26 (2004): 141–175.
- Cuypers, *MIDEO* 23 (1997): 157–196.
- Cuypers, *A Qur'anic Apocalypse* (2018), Seksi III (QS 113–114) dan hlm. 283–293 (QS 112).
- Farrin, "Concentric Symmetry in the Qur'an", dalam Baalbaki (ed.), *Jewett Chair of Arabic Occasional Papers*, AUB, 2014, hlm. 1–24.
- al-Razi, *Mafatih al-ghayb* 16:200 dan 8/763–764 (ed. Barudi 2003) — dibaca langsung, bukan via kutipan.
- Khan & Randhawa, *Divine Speech* (2016) — dikutip Heavenly Order sebagai catatan kaki tingkat buku tanpa nomor halaman.

---

## 12. CATATAN KOORDINATOR (penerapan ke prototipe — JANGAN edit dari dossier ini tanpa mengikuti urutan ini)

### 12.1 Urutan penerapan

1. Tambahkan 5 model ke `RING_MODELS` (JSON §10, kunci `models`): `ikhlas`, `ikhlasHO`, `falaq`, `falaqHO`, `nas`. Urutan penyisipan: setelah model QS 114 belum ada — letakkan berdekatan dengan model Juz 'Amma lain (mengikuti pola Seksi I: model baru di akhir blok `RING_MODELS`).
2. Tambahkan 2 lapisan (JSON §10, kunci `layers`) ke struktur lapisan prototipe: `pair-muawwidhatayn`, `pair-nas-fatihah`. Periksa dulu kartu lapisan Tanasuq di prototipe (Bagian 3) — kartu itu menulis "isi 113 kaitan Tanasuq belum diekstrak"; kaitan 113–114 kini SUDAH diekstrak (§6.2) — perbarui kartu itu, jangan gandakan.
3. Tambahkan entri `MODEL_NAMES` (JSON §10) untuk kelima kunci.
4. Tambahkan entri `RING_FOR_SURAH`: 112 → `ikhlas`, 113 → `falaq`, 114 → `nas`.
5. Tambahkan tombol pemilih + kunci i18n `btnIkhlas`, `btnIkhlasHO`, `btnFalaq`, `btnFalaqHO`, `btnNas` (teks ID/EN/AR di JSON §10, kunci `buttons_i18n`). Periksa konvensi tombol varian yang sudah ada (mis. tombol varian AyahGuide QS 85 / QS 68) agar pola penamaannya konsisten.
6. Tambahkan tepi peta konsep `CM_EDGES`: `["falaq","nas"]` dan `["nas","fatihah"]`.
7. Perbarui hitungan model **45 → 50** di: `<b>45</b>` (baris 423), `stat1` (ID/EN/AR), `mmSub`, `mmEsub`, `laySub` ("tidak masuk hitungan 45 model"), `layFoot` ("khusus untuk 45 model cincin"). Periksa apakah ada titik hitung lain (cari `45` di prototipe) — laporkan bila ada.
8. Periksa duplikasi `modelNote` Fatihah: lapisan `pair-nas-fatihah` jangan menggandakan catatan yang sudah ada di model Fatihah (§7.1).
9. Verifikasi setelah edit: (a) tombol pemilih kelima model muncul dan memuat skema yang benar; (b) `nas` tampil sebagai PARALEL (bukan cincin) — `pivotIndex: -1`; (c) tepi `falaq–nas` dan `nas–fatihah` muncul di peta konsep; (d) hitungan menampilkan 50.

### 12.2 Ringkasan kunci

| Kunci | Surah | Skema | Pusat | Status |
|---|---|---|---|---|
| `ikhlas` (UTAMA) | 112 | A 1 / B 2 / C 3a / B′ 3b / A′ 4 | 3a (tunggal) | DRAF |
| `ikhlasHO` (varian) | 112 | A 1 / B 2 / C 3a / C′ 3b / B′ 4a / A′ 4b | 3a↔3b (pasangan) | DRAF |
| `falaq` (UTAMA) | 113 | A 1 / B 2 / C 3 / B′ 4 / A′ 5 | ay. 3 | DRAF |
| `falaqHO` (varian) | 113 | A 1 / B-CTR 2 / A′ 3–5 | ay. 2 | DRAF |
| `nas` (paralel) | 114 | A 1 / B 2 / C 3 / A′ 4 / B′ 5 / C′ 6 | — (tidak ada) | DRAF |
| `pair-muawwidhatayn` (lapisan) | 113↔114 | AB / B′A′ | — | DRAF (rekomendasi TERVALIDASI) |
| `pair-nas-fatihah` (lapisan) | 114↔1 | dovetail | — | DRAF |

### 12.3 Keputusan pengguna yang ditunggu

1. **QS 112 — pilihan model utama vs varian.** Rekomendasi tim: Varian 2 (`ikhlas`, poros tunggal 3a) sebagai MODEL UTAMA; Varian 1 (`ikhlasHO`, pasangan pusat C/C′) sebagai varian DRAF terpisah. Alasan: preferensi penulis Heavenly Order sendiri + konvergensi independen QuranClub + poros tunggal lebih bersih. Bila pengguna memilih sebaliknya, tukar label UTAMA/varian — struktur keduanya sudah lengkap di §10.
2. **Lapisan 113↔114 — naik ke TERVALIDASI (atribusi) atau tetap DRAF?** Rekomendasi tim: NAIK ke TERVALIDASI (atribusi klasik + Farrin), karena atribusi terverifikasi dari dua jalur independen yang dibaca langsung (al-Razi via Farrin hlm. 24 + al-Razi via Suyuti *Tanasuq* hlm. 173 & 180) + preseden lapisan Tanasuq/Marasid yang sudah TERVALIDASI sebagai lapisan. Bila ditolak, lapisan tetap DRAF — tidak ada perubahan lain.
3. **QS 114 — bila makalah Baalbaki 2014 terbaca kelak** dan skema cincin Farrin berbeda dari struktur paralel `nas`, cincin Farrin masuk sebagai model utama tersendiri (bukan digabung). Bukan keputusan sekarang — dicatat untuk putaran berikutnya.

### 12.4 Catatan integritas dossier

- Teks Arab §9 dan field `ar` §10 dibangkitkan langsung dari berkas Tanzil v1.1 (`hidden_files/tanzil/quran-uthmani-txt2.txt`, baris 6222–6236) oleh skrip `/tmp/gen_minggu7.py` — byte-identik, diverifikasi (tiling + mirror + pivot + identitas byte). Basmalah dilepas untuk ayat 1 mengikuti konvensi prototipe.
- Belahan klausa 112:3a/3b dan 112:4a/4b diverifikasi posisional: gabungan kembali = ayat utuh Tanzil.
- Salinan JSON edit data: `/tmp/minggu7-edit-data.json` (sementara; sumber otoritatif adalah blok JSON §10 di dossier ini).
- Dossier ini TIDAK mengedit prototipe. Hitungan prototipe saat penulisan: 45 model → 50 model setelah penerapan gelombang ini.

---
*Dossier selesai: 2026-12-01. Gelombang Minggu 7 — QS 112, 113, 114.*
