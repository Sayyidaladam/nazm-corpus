# Perburuan Putaran 2 — Tim E: Sumber Primer untuk 1 Model DRAF + 2 Penyelidikan Lintas-Model

**Tim:** E · **Tanggal riset:** 2026-12-09/10 (UTC 2026-12-10 ~03:31–03:36) · **Sifat:** riset saja — TIDAK ada perubahan status model, standar, atau prototipe.
**Laporan putaran 1 (dibaca penuh sebelum bekerja):** `hidden_files/perburuan-sumber-primer-50-draf-2026-12-09.md` (309 baris). Putaran ini memakai sumber BERBEDA dari putaran 1: disertasi/tesis (EThOS, DART-Europe, NDLTD, repositori universitas, ProQuest open, ORA Oxford, Cambridge Apollo, SOAS), artikel Arab/Persia (SID.ir, Magiran, Noormags, ensani.ir, jurnal Arab, Google Scholar kueri Arab/Persia), buku di archive.org / Google Books, basis data lain (CORE, BASE, OpenAlex, Semantic Scholar, DOAJ, JSTOR open, Brill/De Gruyter OA).

**Butir tugas:**
1. **ikhlas (QS 112 Varian 2, Omer Abid + QuranClub)** — cincin lima pernyataan, pusat 3a. Segmen diverifikasi dari berkas lokal `hidden_files/w9-apply-scratch/w9-RING_MODELS.js` kunci `ikhlas` (baris 7918–7934): **A 1 | B 2 | C 3a | B′ 3b | A′ 4**; Varian 1 `ikhlasHO` (baris 8049–8068): enam posisi, pusat pasangan C/C′ 3a↔3b, belah 4a/4b. Model paralel `ikhlasCuypers` sudah ada di prototipe (baris 8205–8221, §9A 108–109).
2. **Label "W–AK" (Ahzab 33)** — asal-usul label.
3. **Buku-buku struktur Qur'an** (El-Awa 2006; Mir 1986; Robinson 1996/2003; Neuwirth 2010/2019; Farrin 2014; Klar ed. 2021) — apakah membahas struktur salah satu dari 15 surah: QS 28, 33, 44, 61, 70, 76, 77, 78, 80, 105, 107, 108, 110, 111, 112.

---

## Ringkasan eksekutif

| Butir | Hasil | Temuan utama |
|---|---|---|
| **1 — QS 112 cincin** | **DITEMUKAN: penolak akademik (Cuypers 2004) — terverifikasi ulang secara live; TIDAK DITEMUKAN publikasi akademik cincin QS 112 selain Dockrat 2020** | Cuypers MIDEO 2004 dibaca penuh dari salinan almuslih.org dan secara eksplisit MENOLAK hipotesis kiasmus QS 112 — ini mengoreksi putaran 1 ("belum terverifikasi") dan baris MEMORY.md yang sama. Omer Abid tidak punya publikasi akademik Qur'an apa pun (ia interlocutor Farrin + komentator populer; satu-satunya "Omer Abid" yang menerbitkan adalah peneliti medis). Satu artikel Arab baru 2025 tentang munasabah QS 112 (bukan cincin). Neuwirth 2019: QS 112 intertekstual, bukan cincin. |
| **2 — Label W–AK** | **DITEMUKAN / TERSELESAIKAN** | Label W–AK berasal dari penulis Heavenly Order sendiri: **HO "Sūrat al-Aḥzāb (Part 4)" 2025-06-13 + Part 5 2025-06-20** (dibaca langsung teks penuh). Putaran 1 gagal karena hanya membaca Part 1–3. Berkas lokal `validasi-draft-101-33-68-51.md` §2.1–2.2 sudah mencatat varian ini sebelumnya. Tidak ada varian Ahzab lain yang memakai huruf W. |
| **3 — Buku-buku** | **DITEMUKAN: 1 skema kiasmus akademik baru (Robinson QS 85, pusat 10–11 — sepakat dengan Cuypers 2001); 2 kesaksian tripartit QS 78 (Robinson + Neuwirth); pasangan Islahi Mir 1986; El-Awa QS 33 + QS 75 (bukan cincin)** | Farrin bab tubuh: tidak satu pun dari 15 surah dibahas intra-surah. Klar 2021: tidak satu pun dari 15 surah menjadi studi kasus. Neuwirth 2019 Bab 5: tipologi umum, bukan skema per surah. |

**Dua temuan yang membutuhkan keputusan lab (bukan oleh tim riset):**
1. **ModelNote `ikhlas` kini kedaluwarsa pada poin (1):** "Cuypers 2004 (MIDEO 25–26) belum dibaca — bila terbaca kelak dan skemanya berbeda, model ini harus ditinjau ulang." Cuypers 2004 kini SUDAH dibaca (putaran ini, salinan pihak ketiga almuslih.org) dan skemanya BERBEDA — ia menolak kiasmus dan membagi QS 112 menjadi dua segmen paralel (1–2 positif / 3–4 negatif). Kondisi peninjauan ulang dalam modelNote kini terpenuhi. Keputusan peninjauan ada di tangan pengguna/koordinator.
2. **QS 85 (bukan dalam daftar 15, tetapi temuan silang):** Robinson 1996/2003 memberi skema kiasmus 22 bagian dengan pusat ay. 10–11 — **sepakat dengan Cuypers 2001** (1–9 / 10–11 / 12–22) dan **berbeda dari kedua model HO** di prototipe (cermin tanpa pusat; dua pusat 12 dan 13). Dua sumber akademik independen sepakat di pusat 10–11. Kandidat tinjauan model QS 85.

**Koreksi terhadap catatan lama:**
- Putaran 1: "Cuypers MIDEO 2004 rejects QS 112 chiasmus UNVERIFIED from the article text — do not cite as fact." → **Kini TERVERIFIKASI dari teks artikel** (salinan almuslih.org, baris ~304–329). Caveat: salinan pihak ketiga, provenance tidak terverifikasi; ILL butir 11 tetap berlaku untuk salinan terverifikasi penerbit. Lab sudah membaca penuh artikel ini 2026-12-01 (payload `hidden_files/payload-penerapan-117-127-2026-12-01.md` baris 555–557, 2186/2186 baris) — putaran 1 melewatkannya.
- Baris MEMORY.md yang sama ("Cuypers MIDEO 2004 rejects QS 112 chiasmus UNVERIFIED — do not cite as fact") kini kedaluwarsa; perlu diperbarui oleh main agent, bukan oleh tim ini.

---

## BUTIR 1 — QS 112 (ikhlas, Varian 2 Omer Abid + QuranClub)

Skema prototipe (terverifikasi dari `w9-RING_MODELS.js` baris 7918–7934): **A 1 | B 2 | C 3a | B′ 3b | A′ 4**, pivot tunggal C = 112:3a (*lam yalid*), status DRAF. Alasan utama: penulis HO sendiri menilai varian ini lebih meyakinkan daripada varian aslinya; konvergensi independen QuranClub/Talha Ghannam; poros tunggal tidak membelah ayat 4. Saksi klasik atas bingkai 1↔4: al-Suyuti, *Marasid al-Matali'* (dibuka–ditutup kata *aḥad*); al-Biqa'i, *Nazm al-Durar* jil. 8 hlm. 575 (maqsud: tauhid, menafikan kekurangan) — keduanya lapisan, bukan saksi atas poros 3a.

### 1a. Cuypers MIDEO 2004 — DITEMUKAN dan DIBACA PENUH (penolak kiasmus)

Michel Cuypers, "Une lecture rhétorique et intertextuelle de la sourate al-Ikhlāṣ", *MIDEO* 25–26 (2004): 141–175. Salinan PDF dibaca langsung: `https://almuslih.org/wp-content/uploads/2024/10/Cuypers-M-Une-lecture-rhetorique-et-intertextuelle-.pdf` (2.273 baris, dibuka 2026-12-10 03:31 UTC).

Kutipan verbatim terkonfirmasi (baris ~304–329):
> Hipotesis kiasmus: **"nous ne la retiendrons pas"** — "Plutôt que de voir une construction en chiasme, nous observerons seulement que les membres extrêmes… bouclent à merveille l'ensemble des quatre membres."

Struktur menurut Cuypers: **dua segmen bimember paralel, sinonimik-antitetis** — segmen 1–2 positif, segmen 3–4 negatif; korespondensi eksplisit anggota ekstrem 1↔4 (keduanya berakhiran *aḥad*, pronomina *huwa* / *la-hu*). Ini struktur **paralel, bukan cincin** — dan penolakan kiasmusnya eksplisit.

**Perbandingan dengan prototipe:** BERBEDA — Cuypers menolak justru struktur yang diklaim Varian 2 (cincin dengan pusat 3a). Yang cocok hanya bingkai 1↔4 (sudah dicatat lab dari al-Suyuti). Model paralel `ikhlasCuypers` di prototipe (baris 8205–8221, §9A 108–109) adalah wadah yang tepat untuk skema ini.
**Ambang P-01/§9A 39:** artikel jurnal peer-review (MIDEO, Institut Dominicain d'Études Orientales), dibaca penuh — memenuhi ambang sebagai sumber primer. **Caveat akses:** salinan pihak ketiga (almuslih.org), provenance tidak terverifikasi; salinan terverifikasi penerbit tetap menunggu ILL butir 11.
**Dampak:** memicu kondisi peninjauan ulang dalam modelNote `ikhlas` poin (1) — lihat Ringkasan eksekutif.

### 1b. Omer Abid — TIDAK DITEMUKAN publikasi akademik apa pun

Jalur yang dicoba: pencarian web `"Omer Abid" author publication article Qur'an`; OpenAlex/Semantic Scholar (via pencarian umum); academia.edu (tidak ada profil karya Qur'an yang ditemukan).

Yang ada:
1. **Komentar pembaca** di HO "Sūrah al-Ikhlāṣ – Revisited" — skema Abid: [A]/[A′] 1↔4, [B]/[B′] 2↔3b, [C] pusat 3a (teks terverifikasi via hasil pencarian; sudah diketahui putaran 1).
2. **Farrin mengutip Abid sebagai "personal communication with author, 12 Sept. 2013"** untuk Ayat al-Nur 24:35 (sudah diketahui putaran 1).
3. **Temuan baru:** Farrin, *Structure and Qur'anic Interpretation* (2014), Acknowledgements, menyebut "Omer Abid" di antara para sarjana yang membaca sebagian karya / memberi umpan balik — ia interlocutor Farrin, bukan penulis terbitan tentang QS 112. Kutipan terverifikasi via salinan Scribd (hasil pencarian): "They are: Carl Ernst, Samer 'Ali, Dina Aburous, Martyn Smith, Sarra Tlili, Dalia Abo-Haggar, Gordon Newby, Alford Welch, Dan Ebert, Omer Abid, Carol Walker, Christian Lange, 'Afaf al-Bataineh, Asif Uddin, Nadia El Cheikh, Ramzi Baalbaki, and Bilal Orfali."
4. **Satu-satunya "Omer Abid" yang menerbitkan adalah peneliti medis** (tobacco control, Insight Research Institute / Insight Institute of Neurosurgery and Neuroscience, Flint, Michigan, omerabid70@gmail.com; mis. Abid dkk., *Tob. Induc. Dis.* 2023;21:52, DOI 10.18332/tid/153975; juga ko-penulis artikel virologi/hematologi). Identitasnya dengan interlocutor Farrin **tidak terbukti** — dicatat sebagai kemungkinan, bukan fakta. Yang pasti: tidak ada publikasi studi Qur'an atas nama Omer Abid di mana pun yang dapat ditemukan.

**Kesimpulan 1b:** TIDAK DITEMUKAN publikasi lain Omer Abid yang relevan. Skema QS 112 Abid tetap hanya bersumber pada komentar populer + konvergensi QuranClub.

### 1c. Artikel Arab baru — DITEMUKAN (bukan cincin)

Tharaa Taha Yassin al-Darraji & Hanadi Muhammad Tawfiq Abdul Latif al-Badri, "Surah Al-Ikhlāṣ: A Linguistic Study in Light of the Science of Textual Coherence (ʿIlm al-Munāsabah)", *Majallat Sarr Man Ra'a lil-Dirasat al-Insaniyyah* 20(84), Juni 2025. PDF gratis IASJ, dibaca baris 0–1115 dari 1.558 baris: `https://iasj.mohesr.gov.iq/journals/uploads/2025/10/05/a5e51ee20072ee89a0b68ae4a2b2453b.pdf`

Isi: munasabah eksternal (dengan QS 111, 113), internal (nama↔maqsud; fatiha↔khatima — pengulangan *aḥad*, ijmal ay. 1 ↔ tafsil ay. 2–4; tata bahasa: damir al-sha'n, kalimat negatif, taqdim/ta'khir, izhar). `browser.find` "حلقة" (ring) = **0 kecocokan** di seluruh PDF — bukan studi cincin. Hanya mendukung bingkai 1↔4 (sudah dicatat lab dari al-Suyuti).
**Ambang:** jurnal peer-review (IASJ, Irak), dibaca sebagian besar (71%) — cukup untuk klaim "bukan cincin", tidak untuk validasi skema cincin (tidak ada skema cincin di dalamnya).

### 1d. Kandidat lain QS 112 — tidak ada cincin akademik baru

- **Neuwirth 2019, §13.5 "Rhetorical Triumph over the Jewish and Christian Credos" (hlm. 477–481)** — QS 112 sebagai terjemahan bebas Shema (Ul 6:4, *eḥad*↔*aḥad*); ay. 3 *lam yalid wa-lam yūlad* menggema/menolak kredo Nicea ("born, not created"); ay. 4 *kufuwan* = *homoousios*; pembagian dua bagian 1–2 positif / 3–4 negatif (**sama dengan Cuypers 2004**). Kutipan: "In the two examples already presented, suras 78 and 112, we see a tendency to eclipse the Christian or Jewish texts…". Intertekstual, bukan cincin. Teks penuh gratis dibaca (lihat §3.4).
- **Newby 1973**, "Sūrat al-Ikhlāṣ—A Reconsideration" — sitasi saja (bibliografi Neuwirth 2019; dikutip Cuypers 2004); teks penuh tidak ditemukan; leksikografis, bukan cincin (per Neuwirth: tidak membahas interteks credo Yahudi-Kristen).
- **Neuenkirchen 2025**, "Al-Ikhlāṣ: An Intertextual Reading of a Qur'anic Creed" (Festschrift Amir-Moezzi, Brepols) — intertekstual, bukan cincin; salinan academia.edu, tidak terverifikasi gratis.
- **Doagoo & Marami 2024**, "Manifesting the Unity of Existence in Surah Tawheed…" (SID, *Hekmat va Falsafeh* 20(80):203–236) — stilistika mistis, bukan cincin.
- **Situs Prancis `centre-al-forqane.be`** ("Cohésion structurelle… Sourate Al Ikhlas") — mereproduksi kedua struktur HO (Varian 1 + Abid); populer, bukan akademik.
- **Divine Speech (Khan & Randhawa 2016):** teks penuh gratis TIDAK ditemukan di archive.org; Google Books saja; salinan Scribd ada (berbayar). Klaim putaran 1 "hlm. 224–230 membahas sepuluh surah terakhir" tetap belum terverifikasi. Resensi menyebut bab cincin tentang Baqarah dan Yusuf.

**Kesimpulan Butir 1:** TIDAK DITEMUKAN publikasi akademik tentang cincin/kiasmus QS 112 selain **Dockrat 2020** (putaran 1, Varian 1) — dan **Cuypers 2004** (penolak, kini terverifikasi) + **Neuwirth 2019** (intertekstual, bukan cincin). Varian 2 Abid tetap tanpa sumber akademik.

---

## BUTIR 2 — Label "W–AK" (Ahzab 33): DITEMUKAN / TERSELESAIKAN

### 2a. Asal-usul: penulis Heavenly Order sendiri (Part 4 + Part 5)

Putaran 1 gagal karena hanya membaca Part 1–3. Label W–AK muncul di dua pos lanjutan, keduanya dibaca langsung teks penuh via browser.open:

- **HO "Sūrat al-Aḥzāb (Part 4)" 2025-06-13** — "Combining the efforts of the above two structures, I propose my own mirror structure with a bit more granularity." Label segmen W, X, Y, Z, AA…AK terverifikasi verbatim dalam teks pos.
- **HO "Sūrat al-Aḥzāb (Part 5)" 2025-06-20** — "[AK]/[AK′] – … the center now focuses on the juxtaposition between how believers call out to Allah ﷻ, and how He reciprocates…". Diagram PNG sama di kedua pos: `substack-post-media a1c8f94d-69eb-4d27-b2ea-05f395c36e19_1370x1012.png`.

Jadi label W–AK **bukan label internal prototipe** — ia label penulis HO untuk struktur cermin buatannya sendiri yang menggabungkan Skema 1 (Samin, N–V) dan Skema 2 (Kiradoh, A–M).

### 2b. Jejak berkas lokal — sudah tercatat sebelumnya

`hidden_files/validasi-draft-101-33-68-51.md` §2.1–2.2 sudah mencatat varian ini (diagram dibaca sebagai gambar; tabel rentang lengkap ketiga varian):

- **W–AK:** W = 1a, X = 1b … AK = 41–42, AK′ = 43–44 (pusat), AJ′ = 45–47, AI′ = 48–49 … X′ = 73a, W′ = 73b; mengubin 2–72 penuh; konvergensi pusat ketiga varian di 41–44; selisih batas 48|49 vs Skema 2 (Skema 2: L′ = 45–48, K′ = 49; W–AK: AJ′ = 45–47, AI′ = 48–49 — ayat 48 berpindah pasangan). Hanya W–AK yang membelah ayat pada tingkat klausa (1a/1b, 73a/73b).
- Berkas itu merekomendasikan Skema 2 sebagai model utama (paling seimbang antara Skema 1 yang kasar dan W–AK yang paling rinci); W–AK dan Skema 1 tetap DRAF sebagai varian; **tidak ada hibrida** (jangan gabungkan batas Skema 2 dengan belahan W–AK).

Grep lokal mengonfirmasi jejak ini (baris 126, 168, 195, 205, 218–220, 236, 239, 251, 258, 463 pada berkas tersebut). Putaran 1 tidak menemukan label ini karena (a) hanya membaca HO Part 1–3, dan (b) tampaknya tidak meng-grep berkas validasi ini.

### 2c. Varian Ahzab lain memakai "W" — TIDAK DITEMUKAN

Pencarian `"al-Ahzab" ring structure chiastic "W" segment mirror structure` mengembalikan: HO Part 1 (Samin N–V, pusat V) dan Part 3 (Kiradoh A–M, pusat M) — keduanya sudah diketahui; **Quran Architecture** (`https://quranarchitecture.com/en/structures/al-ahzab/`) — pembacaan linear lima tahap (1–8 / 9–27 / 28–35 / 36–48 / 49–62 / 69–73), bukan cincin, tanpa label huruf; Wikipedia dan korpus.quran.com (bukan struktur). Tidak ada varian cincin Ahzab lain yang memakai huruf W–A–K atau "W" sebagai segmen.

**Celah:** komentar pembaca Substack HO tidak dapat diperiksa — subagent generik tidak dapat memakai live browser. Bila komentar perlu diperiksa, perlu delegasi ke agen dengan browser live.

**Kesimpulan Butir 2:** label W–AK **terlacak** — sumbernya HO Part 4 (2025-06-13) dan Part 5 (2025-06-20), struktur cermin buatan penulis HO. Bukan label internal prototipe. Status DRAF sebagai varian sudah benar; tidak ada temuan baru yang mengubah statusnya.

---

## BUTIR 3 — Buku-buku struktur Qur'an (archive.org / Google Books)

Daftar 15 surah yang diperiksa: QS 28, 33, 44, 61, 70, 76, 77, 78, 80, 105, 107, 108, 110, 111, 112.

### 3.1 El-Awa, *Textual Relations in the Qur'an* (Routledge 2006) — DITEMUKAN (tesis), relevan QS 33 + QS 75, BUKAN cincin

- **Buku:** Salwa M. S. El-Awa, *Textual Relations in the Qur'an: Relevance, Coherence and Structure* (Routledge, 2006; ISBN 9780415554206). Berasal dari tesis PhD SOAS 2002 (ProQuest 10731712). Analisis pragmatis/linguistik (Relevance Theory) pembagian passage/paragraf — **bukan cincin**.
- **Surah yang dibahas:** Bab 3 = **QS 33 al-Ahzab** (hlm. 69–156); Bab 4 = **QS 75 al-Qiyamah** (hlm. 157–247). Tabel "Passages of Sura 33 and their Main Content" (hlm. 77) belum terekstrak.
- **Akses teks penuh:** TIDAK terbaca penuh. Salinan docslib (`https://docslib.org/download/6267425/textual-relations-in-the-quran`, 258 hlm.) — hanya front matter/abstrak/daftar isi yang terbaca (118 baris); tautan "View Full Text" mengarah ke halaman rekomendasi, bukan teks tesis. Rekaman SOAS eprints `http://eprints.soas.ac.uk/29556/` tercantum sebagai teks penuh (via Grafiati) — **browser.open GAGAL (upstream fetch failed) dan developer melarang mengulang permintaan itu — JANGAN dicoba lagi.**
- **Artikel sekunder (dibaca abstrak + halaman jurnal):** Nisa', Mustaqim & Sahiron, "Exploring Qur'anic Coherence Through Salwa El-Awa's Pragmatic Framework", *TAFSE* 9(2), 2024, DOI 10.22373/tafse.v9i2.23622 — "The analysis focuses on two chapters, Surah al-Ahzab and Surah al-Qiyamah, to identify how these markers delineate paragraph boundaries and ensure the relevance of verses to the overarching message." … "Paragraph markers identified by Salwa elucidate structural relationships within the chapters, even when verses appear thematically unrelated." Juga: Maksum dkk. 2024, "Munasabah Al-Qur'an with Textual Relation Approach Salwa M.S. El-Awwa: a Study of Surah Al-Qiyamah", *JIE* 9(2), DOI 10.52615/jie.v9i2.449; Aini 2015, "Kesatuan Surat Al-Qur'an Dalam Pandangan Salwa M.S. El-Awwa", *Syahadah* III(1):67–87.
- **Perbandingan dengan prototipe:** TIDAK DAPAT DIBANDINGKAN sebagai skema cincin — El-Awa membagi QS 33 menjadi passage/paragraf linear berdasarkan penanda pragmatis (pergantian pembicara, pronomina, partikel), bukan pasangan cermin. Relevan sebagai **komparator pembagian passage** untuk QS 33 (dan QS 75, yang sudah TERVALIDASI sebagai skema SRA) bila tabel hlm. 77 berhasil diekstrak kelak.
- **Ambang P-01/§9A 39:** monograf akademik + tesis PhD; tetapi teks penuh belum dibaca — belum memenuhi ambang baca-penuh untuk klaim apa pun tentang isi Bab 3/4. Sekunder TAFSE (peer-review, OA) sudah dibaca abstraknya saja.

### 3.2 Mir, *Coherence in the Qur'an* (1986) — DITEMUKAN, teks penuh gratis, pasangan antar-surah (bukan cincin intra-surah)

- **Buku:** Mustansir Mir, *Coherence in the Qur'an: A Study of Islahi's Concept of Nazm in the Qur'an* (1986; disertasi Michigan 1983 yang direvisi). Teks penuh gratis archive.org, dibaca: `https://archive.org/stream/CoherenceInTheQuranMustansirMir/Coherence%20in%20the%20Quran%20-%20Mustansir%20Mir_djvu.txt` (9.460 baris).
- **Temuan — Bab V (daftar pasangan Islahi):** mencakup banyak dari 15 surah sebagai **pasangan antar-surah** (komplementaritas tematik, BUKAN skema cincin intra-surah): **44–45, 61–62, 69–70, 71–72, 73–74, 75–76, 77–78, 79–80, 105–106, 107–108, 109–110, 113–114**; **111–112 terkait (bukan pasangan)**; **QS 33 suplemen** bagi satu kelompok surah; **QS 28 dalam pasangan 27–28**.
- Kutipan verbatim (hlm. 77–78), pasangan 105–106 dan 107–108 tipe "premise and conclusion":
  > "S. 105 reminds the Quraysh of God's protection of the Ka'bah… The conclusion drawn by the next surah is that the Quraysh ought to worship only the Lord of the Ka'bah";
  > "S. 107 indicts the Quraysh… and S. 108 pronounces the punishment: dismissal from the custodianship".
  Pasangan 75–76 tipe "different types of evidence".
- **Bab III "The Surah as a Unity"** — surah-surah contohnya belum dipetakan rinci (baris ~3292 menyebut tafsir QS 105 berbeda secara radikal). Tidak ada skema cincin intra-surah untuk satu pun dari 15 surah di buku ini.
- **Perbandingan dengan prototipe:** TIDAK DAPAT DIBANDINGKAN sebagai cincin — tetapi relevan untuk **model pasangan** prototipe (105–106, 107–108, 109–110, 113–114, 77–78, 75–76, 61–62): Mir memberi tipologi hubungan pasangan yang dapat dikutip sebagai saksi sekunder atas pasangan-pasangan itu. Catatan: 111–112 "terkait, bukan pasangan" menurut Mir — relevan bila prototipe mengklaim pasangan 111–112.
- **Ambang:** monograf akademik (disertasi direvisi), teks penuh dibaca — memenuhi ambang baca-penuh untuk klaim pasangan; bukan sumber validasi cincin intra-surah.

### 3.3 Robinson, *Discovering the Qur'an* (1996/2003) — DITEMUKAN, teks penuh gratis; SKEMA KIASMUS QS 85 + tripartit QS 78

- **Buku:** Neal Robinson, *Discovering the Qur'an: A Contemporary Approach to a Veiled Text* (edisi ke-2, 2003). Salinan lengkap dibaca: `https://mizanarabic.com/wp-content/uploads/2026/05/Discovering-the-Quran.pdf` (23.001 baris). Salinan ISAM (katalog.isam.org.tr) hanya daftar isi yang ter-fetch (399 baris). Preface edisi ke-2: "three Meccan surahs seem to have chiastic structures", analisis kiasmus QS 85 "relegated… to an endnote"; artikel lanjutan QS 23 (JQS 2000) dan QS 5 (JQS 2001).

#### 3.3.1 QS 85 — SKEMA KIASMUS VERBATIM DITEMUKAN (di luar daftar 15, temuan silang terpenting)

Hlm. 141–142 + catatan kaki 11 bab 7 (hlm. ~312):
> "Surah 85 exhibits a symmetrical or chiastic structure, in which the centre-piece is the eschatological diptych which contrasts the punishment awaiting the persecutors with the bliss in store for the believers."

Pasangan: sumpah 1–3 ↔ wahyu 21–22; polemik ay. 4 ↔ 19–20; narasi 5–8a ↔ 17–18; daftar atribut 8b–9 ↔ 12–16. Catatan kaki memberi kiasmus 22 bagian tentatif: A1 ay. 1 / A2 ay. 2 / A3 ay. 3 / B1 ay. 4 / B2 ay. 5–6 / B3 ay. 7 / C1 ay. 8a / C2 ay. 8b / C3 ay. 9a / C4 ay. 9b / **D ay. 10 / D′ ay. 11** / C4′ ay. 12 / C3′ ay. 13 / C2′ ay. 14 / C1′ ay. 15 / B3′ ay. 16 / B2′ ay. 17–18 / B1′ ay. 19 / A3′ ay. 20 / A2′ ay. 21 / A1′ ay. 22.

**Pusat 10–11 — COCOK dengan Cuypers 2001** (1–9 / 10–11 / 12–22, putaran 1), **BERBEDA dari kedua model HO** di prototipe (cermin tanpa pusat; dua pusat 12 dan 13). Dua sumber akademik independen sepakat di pusat 10–11.
**Ambang:** monograf akademik peer-review, teks penuh dibaca — memenuhi ambang baca-penuh. Kandidat tinjauan model QS 85 (keputusan di tangan pengguna/koordinator).

#### 3.3.2 QS 78 — tripartit, BUKAN cincin (dua saksi independen)

Bab 8 (hlm. 162–176), §8.4: QS 78 = **polemik 1–5 / tanda-tanda 6–16 / eskatologi 17–40**; simetri ritmis pendahuluan (ay. 1–5, ay. 3 di posisi pusat), metafora tenda, pasangan-pasangan. Dibaca sampai baris ~11639; kesimpulan §8.4 (hlm. ~173–176) belum dibaca — tetapi tidak ada klaim cincin sampai titik itu. **Konvergensi:** Neuwirth 2019 §13.3.1 memberi pembagian tiga bagian yang SAMA (1–5 / 6–16 / 17–40) — dua saksi independen untuk struktur tripartit QS 78, bukan cincin.

#### 3.3.3 Surah lain dalam daftar 15 — dibahas, bukan cincin

- **Bab 8 (hlm. 162–176):** QS 103 "integrity" berbasis bunyi (ay. 3 bukan tambahan belakangan; struktur 1 / 2 / 3 dengan pemerasan fonologis *'aṣr*); QS 104 dua sub-bagian 1–4 / 5–9, keseimbangan ritmis 46/45 suku kata, kesatuan via pola bunyi. (QS 103/104 di luar daftar 15.)
- **Bab 7 (analisis register surah-surah Makki):** QS 71 enam episode (1–4 / 5–12 / 13–20 / 21–24 / 25 / 26–28); QS 19 dan **QS 28**; **QS 80** (Messenger 1–2, 3–10; Revelation 11–16; Polemic 17, 24; Signs 18–23, 25–32; Eschatology 33–42); QS 69, QS 79.
- **Bab 13:** analisis Islahi atas surah 50–66 (mencakup **QS 61**).
- Tidak satu pun dari QS 28, 33, 44, 61, 70, 76, 77, 80, 105, 107, 108, 110, 111, 112 menerima skema cincin intra-surah di buku ini.

### 3.4 Neuwirth, *Der Koran als Text der Spätantike* (2010) / *The Qur'an and Late Antiquity* (2019) — DITEMUKAN (ed. Inggris, teks penuh gratis); tipologi umum + QS 78 & QS 112 intertekstual

- **Buku:** Angelika Neuwirth, *The Qur'an and Late Antiquity: A Shared Heritage* (Oxford, 2019; terjemahan Inggris dari *Der Koran als Text der Spätantike*, 2010). Teks penuh gratis dibaca: `https://ia902908.us.archive.org/20/items/war-and-peace-in-the-life-of-the-prophet-muhammad-saw-by-zakaria-bashier/The%20Qur%27an%20and%20Late%20Antiquity.pdf` (39.977 baris). **Caveat provenance:** unggahan pihak ketiga di archive.org (di dalam item "war-and-peace…"), seperti salinan almuslih — teks terbaca, provenance tidak terverifikasi. Edisi Jerman 2010 mencetak ulang *Studien* 1981 (analisis struktur semua surah Makki) — teks penuh gratis tidak ditemukan.
- **Bab 5 "Sura Structures and Chronology" (hlm. 163–200):** tipologi umum surah Makki (register, kronologi), **bukan skema cincin per surah** dari daftar 15.
- **§13.3.1 "Psalm 104 and Sura 78" (hlm. 466–471):** QS 78 tiga bagian **1–5 / 6–16 / 17–40**; rangkaian āyāt 6–16 menggema Mazmur 104; anafor QS 78:9–13. Sama dengan Robinson §8.4 — dua saksi independen tripartit QS 78.
- **§13.5 "Rhetorical Triumph over the Jewish and Christian Credos" (hlm. 477–481):** QS 112 (lihat §1d di atas) — intertekstual, pembagian dua bagian 1–2 / 3–4, sama dengan Cuypers 2004. "Ikhl" hanya muncul di bibliografi di luar §13.5.
- **Perbandingan dengan prototipe:** QS 78 — COCOK sebagai tripartit dengan Robinson (bukan cincin; prototipe tidak punya model cincin QS 78 yang diklaim dari sumber ini). QS 112 — BERBEDA dengan cincin Varian 2 (dua bagian paralel, bukan cincin berpusaat 3a).
- **Ambang:** monograf akademik (Oxford UP), teks penuh dibaca — memenuhi ambang baca-penuh untuk klaim-klaim di atas.

### 3.5 Farrin, *Structure and Qur'anic Interpretation* (2014) — bab tubuh: TIDAK SATU PUN dari 15 surah dibahas intra-surah

Teks penuh gratis tidak diperoleh: halaman detail archive.org (`https://archive.org/details/structure-and-quranic-interpretation-a-study-of-symmetry-and-coherence-in-islams-holy-text-1`) hanya mengembalikan banner donasi (9 baris) — tidak ada tautan berkas. Salinan Scribd (`https://www.scribd.com/document/715359626/Structure-and-Qur-Anic-Interpre-Farrin-Raymond`) belum dibuka (berbayar/tidak terverifikasi). **Maka bab tubuh dinilai dari dua resensi yang dibaca penuh:**

- **Gada (resensi, academia.edu, 298 baris, dibaca penuh)** + **Kabakci 2018, *Hitit Üniversitesi Sosyal Bilimler Enstitüsü Dergisi* 11(3):2639–2642** (PDF dergipark dibaca penuh, 215 baris: `https://dergipark.org.tr/en/download/article-file/548285`).
- **Bab 1:** QS 1. **Bab 2:** QS 2. **Bab 3:** pasangan 113–114 + 2–3. **Bab 4:** pasangan menengah 12–13. **Bab 5:** kelompok surah — 19 kelompok (rata-rata 6 surah), mis. QS 10–15 (ALR) konsentris: pasangan 10–11, 12–13, 14–15; kelompok-kelompok membentuk dua "sistem" konsentris masing-masing sembilan kelompok + satu surah pusat. **Bab 6:** kelompok pusat QS 50–56.
- **Lampiran A** (terverifikasi putaran 1): hanya QS 2, 3, 12, 13, 50, 51, 52, 53, 56. **Lampiran B:** korespondensi semua pasangan surah **kecuali 43–44, 45–46, 47–48, 63–64** (per Kabakci) — termasuk, menurut putaran 1, 105–106, 109–110, 113–114. **Lampiran C:** tautan kelompok surah kecuali yang dibahas di buku.
- **Kesimpulan:** tidak satu pun dari 15 surah menerima analisis cincin intra-surah di bab tubuh; yang ada hanya penyebutan tingkat pasangan (Lampiran B) dan keanggotaan kelompok (Bab 5). Relevan untuk model pasangan, bukan cincin intra-surah. **Caveat:** Lampiran B belum dibaca langsung oleh lab — daftar pasangan persisnya (apakah mencakup 107–108, 111–112, 77–78, dsb.) belum terverifikasi dari teks buku.

### 3.6 Klar (ed.), *Structural Dividers in the Qur'an* (2021) — daftar isi TERVERIFIKASI penuh; TIDAK SATU PUN dari 15 surah menjadi studi kasus

- **Buku:** Marianna Klar (ed.), *Structural Dividers in the Qur'an* (Routledge, 2021). Daftar isi diverifikasi penuh (Routledge/NYPL/Unibe).
- **Bab:** 2 Reda — QS 3; 3 Zellentin — QS 96 (OA); 4 Zahniser — QS 19; 5 Schmid — sumpah; 6 Klar — sajʿ (OA); 7 El-Awa — QS 20; 8 Stewart — sumpah pembuka; 9 Abdel Haleem — koherensi; 10 Sinai — QS 4–5.
- Bab OA: 3 dan 6 (CC BY-NC-ND 4.0, Taylor & Francis). PDF Bab 3 Zellentin ada di almuslih.org (`https://almuslih.org/wp-content/uploads/2024/10/Zellentin-H-Beyond-ring-composition.pdf`) — belum dibuka; QS 96 bukan dalam daftar 15. Bab 5 Schmid (sumpah) hanya tangensial (mis. pembuka sumpah QS 100).
- **Kesimpulan:** tidak ada bab yang membahas struktur satu pun dari 15 surah. Buku ini tidak memberi kandidat validasi untuk daftar tersebut.

---

## Tabel per surah (15 surah × 6 buku)

| Surah | El-Awa 2006 | Mir 1986 | Robinson 2003 | Neuwirth 2019 | Farrin 2014 | Klar 2021 |
|---|---|---|---|---|---|---|
| QS 28 | — | pasangan 27–28 | register Makki (Bab 7) | — | — (kelompok?) | — |
| QS 33 | Bab 3 (passage, bukan cincin) | suplemen kelompok | — | — | — (kelompok?) | — |
| QS 44 | — | pasangan 44–45 | — | — | — (pasangan? Lamp. B) | — |
| QS 61 | — | pasangan 61–62 | Bab 13 (Islahi 50–66) | — | — (pasangan? Lamp. B) | — |
| QS 70 | — | pasangan 69–70 | — | — | — | — |
| QS 76 | — | pasangan 75–76 | — | — | — | — |
| QS 77 | — | pasangan 77–78 | — | — | — | — |
| QS 78 | — | pasangan 77–78 | tripartit 1–5/6–16/17–40 | tripartit 1–5/6–16/17–40 (§13.3.1) | — | — |
| QS 80 | — | pasangan 79–80 | register Makki (Bab 7) | — | — | — |
| QS 105 | — | pasangan 105–106 | — | — | pasangan (Lamp. B) | — |
| QS 107 | — | pasangan 107–108 | — | — | pasangan (Lamp. B?) | — |
| QS 108 | — | pasangan 107–108 | — | — | pasangan (Lamp. B?) | — |
| QS 110 | — | pasangan 109–110 | — | — | pasangan (Lamp. B) | — |
| QS 111 | — | terkait 111–112, bukan pasangan | — | — | pasangan (Lamp. B?) | — |
| QS 112 | — | terkait 111–112, bukan pasangan | — | intertekstual, 2 bagian (§13.5) | — | — |

"—" = tidak dibahas / tidak ditemukan. "?" = belum terverifikasi dari teks buku (hanya dari resensi). Tidak satu pun sel di tabel ini adalah skema cincin intra-surah dari daftar 15, kecuali catatan QS 85 Robinson (di luar daftar) pada §3.3.1.

---

## Penilaian ambang P-01/§9A 39 per kandidat

| Kandidat | Peer-review? | Dibaca penuh? | Penilaian |
|---|---|---|---|
| Cuypers 2004 QS 112 (penolak kiasmus) | Ya (MIDEO) | Ya (salinan almuslih, 2.273 baris) | **Memenuhi ambang** sebagai sumber primer; caveat provenance salinan pihak ketiga |
| Darraji & al-Badri 2025 QS 112 (munasabah) | Ya (IASJ) | Sebagian besar (71%) | Memenuhi untuk klaim "bukan cincin"; bukan sumber skema cincin |
| Robinson 2003 QS 85 (kiasmus, pusat 10–11) | Ya (monograf) | Ya (23.001 baris) | **Memenuhi ambang**; kandidat tinjauan model QS 85 |
| Robinson 2003 QS 78 (tripartit) | Ya (monograf) | Ya, kecuali kesimpulan §8.4 | Memenuhi untuk pembagian tiga bagian; dua saksi dengan Neuwirth |
| Neuwirth 2019 QS 78 (§13.3.1) + QS 112 (§13.5) | Ya (Oxford UP) | Ya | **Memenuhi ambang** |
| Mir 1986 (pasangan Islahi) | Ya (monograf/disertasi) | Ya (9.460 baris) | Memenuhi untuk klaim pasangan; bukan validasi cincin |
| El-Awa 2006 QS 33 + QS 75 | Ya (Routledge/tesis PhD) | **Tidak** (hanya front matter + abstrak) | Belum memenuhi; sekunder TAFSE hanya dibaca abstraknya |
| Farrin 2014 (bab tubuh + Lampiran B) | Ya (monograf) | **Tidak** (dua resensi dibaca penuh) | Belum memenuhi; tidak ada cincin intra-surah untuk 15 surah |
| Klar 2021 | Ya | Daftar isi saja | Tidak relevan untuk 15 surah |
| HO Part 4/5 (W–AK) | Tidak (Substack populer) | Ya (teks penuh) | Sumber populer; status DRAF sebagai varian sudah benar |
| Omer Abid QS 112 | Tidak ada publikasi | — | Tidak ada sumber akademik |

---

## Tindak lanjut yang disarankan (untuk parent / koordinator)

1. **Keputusan peninjauan `ikhlas`:** kondisi modelNote poin (1) kini terpenuhi (Cuypers 2004 dibaca, skema berbeda, menolak kiasmus). Opsi: (a) pertahankan Varian 2 sebagai DRAF dengan catatan penolakan Cuypers dicatat jujur di modelNote; (b) turunkan prioritas Varian 2 dan naikkan model paralel `ikhlasCuypers`; (c) minta ILL salinan MIDEO terverifikasi penerbit sebelum keputusan apa pun. Tim tidak merekomendasikan satu opsi — ini keputusan pengguna.
2. **Tinjauan QS 85:** Robinson 2003 (pusat 10–11) + Cuypers 2001 (pusat 10–11) vs kedua model HO di prototipe. Layak masuk antrean tinjauan model.
3. **QS 78:** dua saksi independen (Robinson + Neuwirth) untuk tripartit 1–5 / 6–16 / 17–40 — kandidat model tripartit bila lab membuka model QS 78; bukan cincin.
4. **El-Awa QS 33:** ekstrak tabel "Passages of Sura 33" (hlm. 77) — jalur: ILL tesis SOAS 2002 / ProQuest 10731712, atau minta salinan Bab 3 via perpustakaan; **JANGAN buka lagi `http://eprints.soas.ac.uk/29556/`** (gagal upstream fetch; developer melarang mengulang). Sekunder TAFSE (OA) dapat dibaca penuh sebagai jembatan.
5. **Farrin Lampiran B:** baca langsung daftar pasangan (apakah mencakup 107–108, 111–112, 77–78) — perlu salinan buku (Scribd berbayar / ILL).
6. **Komentar Substack HO** (Butir 2): perlu agen dengan live browser bila komentar pembaca Ahzab/Ikhlas perlu diperiksa.
7. **Perbarui MEMORY.md:** baris "Cuypers MIDEO 2004 rejects QS 112 chiasmus UNVERIFIED — do not cite as fact" → terverifikasi dari teks artikel (salinan almuslih.org; ILL salinan penerbit tetap berlaku). Juga modelNote `ikhlas` poin (1) ("belum dibaca") kedaluwarsa.
8. **Robinson §8.4 kesimpulan (hlm. ~173–176)** dan **Bab 13 (QS 61)** belum dibaca tuntas — celah kecil, nilai rendah.

## Celah dan keterbatasan

- Salinan Cuypers 2004 dan Neuwirth 2019 adalah unggahan pihak ketiga (almuslih.org / archive.org) — teks terbaca dan dikutip verbatim, tetapi provenance tidak terverifikasi penerbit.
- El-Awa: teks penuh tidak terbaca; SOAS eprints gagal dibuka dan dilarang diulang.
- Farrin: buku tidak dibaca langsung; bab tubuh dinilai dari dua resensi yang dibaca penuh.
- Robinson §8.4 kesimpulan dan Bab 13 belum dibaca tuntas.
- Komentar Substack tidak dapat diperiksa (butuh live browser).
- Pencarian Omer Abid: tidak ada jejak akademik Qur'an; identitas "Omer Abid medis" vs "interlocutor Farrin" tidak terbukti sama — dicatat sebagai kemungkinan saja.
- Divine Speech (Khan & Randhawa 2016): teks penuh gratis tidak ditemukan; klaim hlm. 224–230 tetap belum terverifikasi.

## Sumber dan akses (tautan verbatim)

- Cuypers MIDEO 2004: `https://almuslih.org/wp-content/uploads/2024/10/Cuypers-M-Une-lecture-rhetorique-et-intertextuelle-.pdf`
- Darraji & al-Badri 2025 (IASJ): `https://iasj.mohesr.gov.iq/journals/uploads/2025/10/05/a5e51ee20072ee89a0b68ae4a2b2453b.pdf`
- El-Awa docslib: `https://docslib.org/download/6267425/textual-relations-in-the-quran` · SOAS eprints (gagal, jangan diulang): `http://eprints.soas.ac.uk/29556/`
- TAFSE Nisa' dkk. 2024: `https://doi.org/10.22373/tafse.v9i2.23622`
- Mir 1986 (archive.org): `https://archive.org/stream/CoherenceInTheQuranMustansirMir/Coherence%20in%20the%20Quran%20-%20Mustansir%20Mir_djvu.txt`
- Robinson 2003 (mizanarabic): `https://mizanarabic.com/wp-content/uploads/2026/05/Discovering-the-Quran.pdf`
- Neuwirth 2019 (archive.org): `https://ia902908.us.archive.org/20/items/war-and-peace-in-the-life-of-the-prophet-muhammad-saw-by-zakaria-bashier/The%20Qur%27an%20and%20Late%20Antiquity.pdf`
- Farrin 2014 (Scribd, belum dibuka): `https://www.scribd.com/document/715359626/Structure-and-Qur-Anic-Interpre-Farrin-Raymond` · Resensi Kabakci 2018: `https://dergipark.org.tr/en/download/article-file/548285`
- Zellentin 2021 Bab 3 (almuslih, belum dibuka): `https://almuslih.org/wp-content/uploads/2024/10/Zellentin-H-Beyond-ring-composition.pdf`
- HO Ahzab Part 3: `https://heavenlyorder.substack.com/p/surat-al-ahzab-part-3` · Part 1: `https://heavenlyorder.substack.com/p/surat-al-ahzab-part-1?img=https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Facb93266-884f-47eb-b1f8-5ddc2f22f21c_1160x734.png%22&open=false`
- Quran Architecture al-Ahzab: `https://quranarchitecture.com/en/structures/al-ahzab/`
- Berkas lokal: `hidden_files/w9-apply-scratch/w9-RING_MODELS.js` (kunci `ikhlas`, baris 7918–7934; `ikhlasHO` 8049–8068; `ikhlasCuypers` 8205–8221); `hidden_files/validasi-draft-101-33-68-51.md` §2.1–2.2 (W–AK); `hidden_files/payload-penerapan-117-127-2026-12-01.md` baris 555–557 (Cuypers 2004 sudah dibaca lab 2026-12-01, 2186/2186 baris).

*— Tim E, perburuan putaran 2, 2026-12-09/10.*
