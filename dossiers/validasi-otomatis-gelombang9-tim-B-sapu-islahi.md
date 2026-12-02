# Validasi Otomatis Gelombang 9 — Tim B: Sapu Pola Islahi "Analysis (of the Discourse / of the Meanings / —)" Jilid 4/5 (2026-12-02)

**Selesai — proposal-only.** Tidak ada berkas lain yang diubah, tidak ada edit
prototipe, tanpa push GitHub, tanpa email, tanpa Agent37, tanpa penambahan
daftar ILL, tanpa live browser. Mandat koordinator Gelombang 9.

**Hasil utama: 13 usulan putusan sementara (B1–B14, kecuali B3) — semuanya
model sekuensial Islahi baru, dari PDF lokal yang dibaca penuh ronde ini —
plus 1 surah TERBLOKIR (QS 12, §5).** Bila ke-13 usulan disetujui apa adanya:
hero 165 → **178** (13 model baru, semuanya sekuensial, tanpa pusat); hijau
100 → **113** (semuanya TERVALIDASI atribusi; `validatedAttr` 50 → 63);
DRAF tetap 63; SEBAGIAN TERVALIDASI tetap 2. Tidak ada model DRAF lama yang
naik status; tidak ada model yang dihapus; tidak ada putusan yang dibalikkan.
Tiga dari tiga belas usulan membawa putusan-dalam-putusan (koreksi label
cetak, §6): QS 10 (B1), QS 11 (B2), QS 17 (B7). QS 12 tidak diusulkan karena
Analysis-nya tidak bernomor ayat (§5) — bukan karena sumbernya tidak ada.

| Usulan | Objek | Rekomendasi |
|---|---|---|
| **B1** | QS 10 Yunus — Islahi (16 bagian) | **MASUK model baru** `yunusIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat — dengan koreksi label duplikat "(59-70)" kedua → 67–70 |
| **B2** | QS 11 Hud — Islahi (12 bagian) | **MASUK model baru** `hudIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat — dengan koreksi label "(101-123)" → 100–123 |
| **B3** | QS 12 Yusuf — Islahi | **TERBLOKIR** — Analysis tidak bernomor ayat (§5); tidak diusulkan |
| **B4** | QS 13 ar-Ra'd — Islahi (13 bagian) | **MASUK model baru** `radIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat — TAMBAHAN (bukan pengganti model `rad` Farrin yang ada) |
| **B5** | QS 14 Ibrahim — Islahi (7 bagian) | **MASUK model baru** `ibrahimIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **B6** | QS 16 an-Nahl — Islahi (15 bagian) | **MASUK model baru** `nahlIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **B7** | QS 17 al-Isra' — Islahi (16 bagian) | **MASUK model baru** `israIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat — dengan koreksi label "(22-29)" → 22–39 |
| **B8** | QS 20 Taha — Islahi (3 bagian) | **MASUK model baru** `tahaIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **B9** | QS 21 al-Anbiya' — Islahi (9 bagian) | **MASUK model baru** `anbiyaIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **B10** | QS 22 al-Hajj — Islahi (12 bagian) | **MASUK model baru** `hajjIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **B11** | QS 24 an-Nur — Islahi (12 bagian) | **MASUK model baru** `nurIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat — TAMBAHAN (bukan pengganti model `nur` yang ada; SEBAGIAN TERVALIDASI 6/8 tetap) |
| **B12** | QS 25 al-Furqan — Islahi (5 bagian) | **MASUK model baru** `furqanIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **B13** | QS 26 asy-Syu'ara' — Islahi (9 bagian) | **MASUK model baru** `shuaraIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **B14** | QS 27 an-Naml — Islahi (7 bagian) | **MASUK model baru** `namlIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |

Penomoran: §9A berakhir di butir 187 (Gelombang 8, disetujui dan diterapkan
2026-12-02 13:50 PST); usulan di sini memakai nomor SEMENTARA B1–B14 sesuai
brief koordinator (koordinator menetapkan nomor §9A akhir, mulai 188).
Kunci model (`*Islahi`) adalah usulan — builder wajib memverifikasi terhadap
artefak live sebelum menerapkan; bila kunci sudah terpakai, pakai kunci lain
dan catat. Ke-14 kunci diperiksa ronde ini terhadap `standar-korpus.md` DAN
artefak live `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`:
tidak satu pun sudah dipakai (grep 0 hasil di kedua berkas).

## 0. Cara membaca laporan ini

- **"Dibaca penuh"** di sini berarti: berkas PDF jilid dibuka lewat
  `pdftotext -layout` lokal dan bagian "Analysis (of the Discourse / of the
  Meanings / —)"-nya dibaca sampai rentang tiap bagian terverifikasi terhadap
  jumlah ayat Tanzil (bukan hanya cuplikan pencarian). Ke-14 surah dibaca
  dengan cara ini; tiap entri §3/§5 mencatat jilid, halaman PDF, halaman
  cetak, dan jumlah baris ekstrak yang dibaca.
- **Model sekuensial ≠ model cincin.** Ke-13 usulan adalah pembagian
  bagian-bagian berurutan menurut Islahi (*Tadabbur-i Qur'an*, terj. Inggris
  Saleem, edisi yang sama dengan Gelombang 6–8 — item archive.org
  `islahi_tadabbur_al_quran`). Tidak ada klaim pusat, tidak ada pasangan
  cermin; `pivotIndex: -1`.
- **Preseden label TERVALIDASI (atribusi) untuk model sekuensial:** Farahi QS 51
  (tujuh bagian, TERVALIDASI atribusi); Neuwirth QS 38 (tripartit,
  TERVALIDASI atribusi); kerangka tujuh kelompok + 41 pasangan Islahi
  (TERVALIDASI atribusi edisi Inggris); empat model Islahi Gelombang 6
  (§9A 142–145); 34 model Islahi Gelombang 7 (§9A 146–179); tujuh model
  Islahi Gelombang 8 (§9A 180–186). "TERVALIDASI" di sini berarti atribusi
  terverifikasi dari primer yang dibaca langsung, BUKAN kebenaran skema.
  Bila pengguna menilai satu saksi tafsir belum cukup untuk entri model baru,
  tiap usulan yang sama dapat masuk sebagai DRAF — alternatif itu dicatat di
  tiap usulan.
- **K4 dijaga:** tidak ada satu pun usulan yang bersandar pada Heavenly Order /
  AyahGuide / QuranClub saja. Tidak ada usulan yang memakai TafsirLab.
- **Caveat tombol UI Islahi (wajib di tiap usulan, lihat §9A 142):** data +
  MODEL_NAMES model Islahi Gelombang 6–8 masuk, TETAPI tombol pemilih model +
  kunci i18n `btn*Islahi` belum ditambahkan sehingga model-model itu belum
  dapat dipilih di UI. Penambahan tombol adalah perbaikan terpisah yang
  memerlukan persetujuan pengguna dan TIDAK dilakukan dalam gelombang ini.
  Ke-13 usulan di sini membawa caveat yang sama: **bila disetujui, yang masuk
  adalah lapisan data saja; tombol = perbaikan terpisah.**
- **Metode baca (dicatat jujur):** PDF lokal di
  `hidden_files/islahi-pdfs/` diekstrak dengan `pdftotext -layout` (tanpa
  unduhan baru, tanpa browser). Satu halaman PDF = satu chunk yang
  dipisahkan `\f` dalam hasil ekstraksi (jumlah `\f` = jumlah halaman PDF
  persis: vol. 4 = 546, vol. 5 = 580 — 579 `\f` + halaman terakhir tanpa
  `\f` penutup), sehingga halaman PDF tiap bagian Analysis dapat dipetakan
  secara eksak. Ubin tiap usulan diverifikasi secara programatik terhadap
  `hidden_files/tanzil/quran-uthmani-txt2.txt` (13/13 OK, §7). Silang
  tambahan: judul-judul bagian tafsir ("Section …: Verses (…)" di bawah
  Analysis) dicocokkan dengan label Analysis — hasilnya per surah di §3
  (§7).
- **Status kini diverifikasi terhadap LIVE, bukan hanya §9A:** mengikuti
  koreksi §9A 180/185/186 (laporan Gelombang 8 keliru menyatakan QS 5, 32,
  34 belum punya model — ketiganya sudah punya model live), "status kini"
  per surah di §1 ronde ini diperiksa langsung terhadap
  `RING_MODELS` + `RING_FOR_SURAH` di artefak live
  `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`
  (dibaca 2026-12-02). Temuannya: QS 13 ternyata sudah punya model live
  `rad` (tripartit Farrin Appendix A, TERVALIDASI) — usulan B4 adalah
  tambahan, bukan model pertama QS 13.
- **Terjemahan:** status terjemahan tiap usulan TIDAK diverifikasi ronde ini
  (tidak dibaca dari live). Builder yang menerapkan wajib menyatakan jujur di
  `modelNote`: iris dari terjemahan DRAF model yang ada bila tersedia
  (partisi tanpa kehilangan; tetap DRAF Kemenag 2019/Saheeh), atau kosongkan
  (`trans` kosong) bila tidak ada — seperti Gelombang 7–8. QS 13 (`rad`) dan
  QS 24 (`nur`) punya model live yang mengandung `trans`, jadi iris mungkin
  dapat dilakukan (keputusan builder, diverifikasi live); 10 surah lainnya
  (QS 10, 11, 14, 16, 17, 20, 21, 22, 25, 26, 27) tidak punya model apa pun
  di live, jadi terjemahannya hampir pasti kosong; QS 12 terblokir (§5).

## 1. Penetapan kandidat — status kini per surah

Dasar: `standar-korpus.md` §9A 180–187 (Gelombang 8 diterapkan 2026-12-02
13:50 PST: hero 165, hijau 100 = 50 `validated` + 50 `validatedAttr`, DRAF
63, SEBAGIAN 2) dan pembacaan live artefak ronde ini (`RING_FOR_SURAH` 76
kunci; `RING_MODELS` diperiksa per kunci).

| Surah | Status kini di prototipe live (terverifikasi ronde ini) | Usulan |
|---|---|---|
| QS 10 Yunus | Belum punya model apa pun (tidak ada kunci `yunus*`; tidak ada di `RING_FOR_SURAH`) | B1 — model baru |
| QS 11 Hud | Belum punya model apa pun | B2 — model baru |
| QS 12 Yusuf | Model `yusuf` live, cermin Qureshi 2017, TERVALIDASI; model utama, tidak berubah | B3 — TERBLOKIR (§5) |
| QS 13 ar-Ra'd | Model `rad` live, tripartit Farrin 2014 Appendix A (A 1–17 / B 18–29 / A′ 30–43), TERVALIDASI; model utama, tidak berubah | B4 — model baru (tambahan) |
| QS 14 Ibrahim | Belum punya model apa pun | B5 — model baru |
| QS 16 an-Nahl | Belum punya model apa pun (dua hit "(QS 16)" di live hanya sebutan di catatan model lain, bukan model) | B6 — model baru |
| QS 17 al-Isra' | Belum punya model apa pun | B7 — model baru |
| QS 20 Taha | Belum punya model apa pun (dua hit "(QS 20)" di live hanya sebutan di catatan model lain, bukan model) | B8 — model baru |
| QS 21 al-Anbiya' | Belum punya model apa pun | B9 — model baru |
| QS 22 al-Hajj | Belum punya model apa pun | B10 — model baru |
| QS 24 an-Nur | Model `nur` live, linear + cincin mikro Ayat Cahaya 24:35, SEBAGIAN TERVALIDASI 6/8; model utama, tidak berubah | B11 — model baru (tambahan) |
| QS 25 al-Furqan | Belum punya model apa pun | B12 — model baru |
| QS 26 asy-Syu'ara' | Belum punya model apa pun | B13 — model baru |
| QS 27 an-Naml | Belum punya model apa pun | B14 — model baru |

## 2. Daftar berkas (PDF lokal, dibaca ronde ini)

Edisi: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem) —
jilid-jilid dari item archive.org `islahi_tadabbur_al_quran`, sama dengan yang
dipakai Gelombang 6–8. Semua berkas sudah ada lokal; tidak ada unduhan baru.

| Jilid | Berkas lokal | Hal. PDF | md5 | Surah yang dibaca |
|---|---|---|---|---|
| Vol. 4 (QS 10–19) | `_vol_4_sura_10_through_19.pdf` | 546 | `569e8ab44c6a43c315a85c74df3a0365` | QS 10, 11, 12, 13, 14, 16, 17 |
| Vol. 5 (QS 20–29) | `_vol_5_sura_20_through_29.pdf` | 580 | `0cbbeca51da37a710331fb93d02ec4aa` | QS 20, 21, 22, 24, 25, 26, 27 |

Judul bagian Analysis bervariasi menurut jilid/surah ("Analysis of Meanings"
/ "Analysis of the Discourse" / "Analysis" saja untuk QS 20 / "Analysis of
the Sūrah" untuk QS 17) — semuanya bagian yang sama fungsinya (pembagian
wacana Islahi) dan semuanya dikutip apa adanya di tiap entri. Tema tiap
bagian diringkas dalam bahasa Indonesia dari teks Islahi langsung; kutipan
Inggris kunci dicantumkan bila menjadi bukti rentang. Berkas kerja ronde ini
(ekstrak + irisan per surah): `hidden_files/w9-scratch/vol4.txt`,
`vol5.txt`, `qs10.txt` … `qs27.txt`.

## 3. Usulan putusan sementara (§9A-bertajuk, lengkap)

Setiap entri di bawah ini berisi: (a) sumber baca persis; (b) rentang tiap
bagian beserta tema singkat; (c) silang judul bagian tafsir; (d) kalimat
pasangan Islahi bila ada — sebagai dukungan L1, BUKAN usulan perubahan
pasangan; (e) status kini; (f) teks usulan putusan gaya §9A; (g) alternatif
DRAF; (h) caveat tombol UI; (i) verifikasi pasca-penerapan. Penomoran §9A
akhir ditetapkan koordinator (Gelombang 8 berakhir di butir 187; usulan di
sini memakai nomor sementara B1–B14).

### B1 — QS 10 Yunus — Analysis of Meanings (16 bagian, 109 ayat)

- **Sumber:** Vol. 4, `_vol_4_sura_10_through_19.pdf`, PDF p. 8–12,
  cetak 4–8, 185 baris ekstrak (baris 56–240 `hidden_files/w9-scratch/qs10.txt`).
  Judul: "Analysis of Meanings". Analysis diawali kalimat: "It is the first
  sūrah of the chapter. …" — QS 10 adalah surah pertama bab keempat
  (QS 10–18); tidak ada kalimat pasangan eksplisit di bagian yang dibaca.
- **Rentang (final):** 1–2, 3–4, 5–10, 11–12, 13–14, 15–19, 20–23, 24–27,
  28–36, 37–44, 45–58, 59–66, 67–70, 71–93, 94–103, 104–109. 16 bagian,
  109/109, kontigu (§7).
  - 1–2: kesedihan atas sikap Quraisy terhadap Qur'an — mengapa mereka
    heran menerima peringatan dari manusia di tengah mereka.
  - 3–4: Allah pencipta semesta, kembali kepada-Nya, keadilan dan hisab.
  - 5–10: tanda-tanda langit dan bumi; dunia bukan permainan.
  - 11–12: penangguhan bagi yang menolak kebangkitan; sifat manusia
    (meminta kebaikan saat sempit, lupa saat lapang).
  - 13–14: pelajaran dari umat terdahulu — Nabi dihibur.
  - 15–19: tuntutan kitab lain; tauhid; manusia semula satu umat.
  - 20–23: tuntutan melihat tanda azab dijawab — azab datang tiba-tiba.
  - 24–27: perumpamaan kefanaan dunia; dunia dibangkitkan lalu binasa.
  - 28–36: Hari Akhir — sekutu berlepas, syafaat hanya dengan izin Allah.
  - 37–44: Qur'an bukan karangan manusia; tantangan datangkan satu surah.
  - 45–58: tuntutan mempercepat azab; ajal tiap umat; Qur'an obat dan rahmat.
  - 59–66: sekutu batil dan larangan halal-haram; para wali Allah tidak
    takut; kehormatan hanya milik Allah. *(Koreksi label duplikat, §6.1.)*
  - 67–70: malam dan siang diciptakan Allah; Allah tidak butuh sekutu;
    azab pedih. *(Koreksi label duplikat, §6.1.)*
  - 71–93: kisah Nuh, Musa dan Fir'aun, Bani Israil.
  - 94–103: jangan ragu; hanya kaum Yunus yang selamat ketika azab datang.
  - 104–109: deklarasi tegas — ikut wahyu, bersabar hingga Allah menghukumi.
- **Silang judul bagian tafsir:** I: 1–10; II: 11–19; III: 20–27; IV: 28–36;
  V: 37–70; VI: 71–93; VI (sic, penomoran ganda): 94–109. Konsisten dengan
  partisi Analysis (pengelompokan kasar, nomor VI tertulis dua kali).
  Judul tafsir NETRAL terhadap koreksi §6.1 (59–70 keduanya di dalam
  Section V 37–70) — koreksi itu bersandar pada isi ayat + ubin, bukan pada
  judul tafsir.
- **Status kini:** QS 10 belum punya model apa pun di live. Usulan ini
  menjadi model pertama QS 10.
- **Teks usulan putusan (§9A B1):**

  > **B1. Model sekuensial Islahi QS 10 Yunus — TERVALIDASI (atribusi) —
  > model baru `yunusIslahi` (16 bagian, `pivotIndex: -1`, tanpa pusat).**
  > Dibaca penuh dari *Tadabbur-i Qur'an* (Saleem), Vol. 4, PDF p. 8–12,
  > cetak 4–8, "Analysis of Meanings", 185 baris ekstrak. Label cetak
  > "(59-70)" tertulis dua kali; dibaca 59–66 dan 67–70 (§6.1 — dua
  > bukti: isi ayat dua sisi batas + ubin 109/109). Judul tafsir (I 1–10,
  > II 11–19, III 20–27, IV 28–36, V 37–70, VI 71–93, VI 94–109)
  > konsisten. Tambahan data saja (tanpa tombol UI — §9A 142).
  > Ubin terverifikasi programatik terhadap Tanzil (16 bagian, 109/109).
  > Hero 165 → 166; hijau 100 → 101; `validatedAttr` 50 → 51. Bila
  > koreksi §6.1 ditolak pengguna, B1 gugur. Bila pengguna menilai satu
  > saksi tafsir belum cukup, masuk sebagai DRAF dan hero tetap 165.

- **Caveat tombol UI:** lapisan data saja bila disetujui; tombol = perbaikan
  terpisah (§9A 142).
- **Verifikasi pasca-penerapan:** hero 165 → 166 (bila B1 diterapkan
  sendirian); `RING_MODELS` 165 → 166 kunci; 0 model lama berubah.

### B2 — QS 11 Hud — Analysis of Meanings (12 bagian, 123 ayat)

- **Sumber:** Vol. 4, PDF p. 75–77, cetak 3–5 (hlm cetak pertama
  disimpulkan dari hlm berikut: p. 76 = 4, p. 77 = 5), 105 baris ekstrak
  (baris 21–125 `qs11.txt`). Judul: "Analysis of Meanings".
- **Rentang (final):** 1–4, 5–6, 7–11, 12–16, 17–24, 25–49, 50–60, 61–68,
  69–83, 84–95, 96–99, 100–123. 12 bagian, 123/123, kontigu (§7).
  - 1–4: pendahuluan — Qur'an yang ringkas lalu dirinci.
  - 5–6: orang yang bersembunyi dari Allah; rezeki seluruh makhluk.
  - 7–11: peringatan bagi pengingkar balasan; dunia sebagai ujian.
  - 12–16: hiburan bagi Nabi; tantangan datangkan sepuluh surah.
  - 17–24: yang menerima vs yang menolak; perumpamaan buta-tuli dan
    melihat-mendengar.
  - 25–49: Nuh.
  - 50–60: 'Ad dan Hud.
  - 61–68: Tsamud dan Salih.
  - 69–83: Lut.
  - 84–95: Syu'aib dan Madyan.
  - 96–99: Musa dan Fir'aun (ringkas — perbandingan panjang kisah).
  - 100–123: penutup — tujuan kisah-kisah, bimbingan, peringatan.
    *(Koreksi label "(101-123)" → 100–123, §6.2.)*
- **Silang judul bagian tafsir:** I: 1–24; II: 25–99; III: 100–123.
  Konsisten; Section III menguatkan koreksi §6.2.
- **Catatan pasangan:** "this sūrah forms a pair with Sūrah Yūnus" —
  dukungan L1 untuk pasangan Islahi 10↔11; bukan usulan perubahan pasangan.
- **Status kini:** QS 11 belum punya model apa pun di live.
- **Teks usulan putusan (§9A B2):**

  > **B2. Model sekuensial Islahi QS 11 Hud — TERVALIDASI (atribusi) —
  > model baru `hudIslahi` (12 bagian, `pivotIndex: -1`, tanpa pusat).**
  > Dibaca penuh dari *Tadabbur-i Qur'an* (Saleem), Vol. 4, PDF p. 75–77,
  > cetak 3–5, "Analysis of Meanings", 105 baris ekstrak. Label cetak
  > "(101-123)" menyisakan ay. 100; dibaca 100–123 (§6.2 — dua bukti:
  > isi ayat 11:100 sebagai ayat ringkasan kota-kota + judul tafsir
  > Section III: (100-123)). Tambahan data saja (tanpa tombol UI —
  > §9A 142). Ubin terverifikasi programatik terhadap Tanzil (12 bagian,
  > 123/123). Hero 165 → 166; hijau 100 → 101; `validatedAttr` 50 → 51.
  > Bila koreksi §6.2 ditolak pengguna, B2 gugur. Bila pengguna menilai
  > satu saksi tafsir belum cukup, masuk sebagai DRAF dan hero tetap 165.

- **Caveat tombol UI:** lapisan data saja bila disetujui; tombol = perbaikan
  terpisah (§9A 142).
- **Verifikasi pasca-penerapan:** hero 165 → 166 (sendirian); 0 model lama
  berubah.

### B3 — QS 12 Yusuf — TERBLOKIR (lihat §5)

Tidak diusulkan. Rute: keputusan pengguna — terima judul bagian tafsir
sebagai pembagian (TIDAK direkomendasikan) atau periksa naskah Urdu asli
(tidak tersedia; penambahan ILL dilarang gelombang ini).

### B4 — QS 13 ar-Ra'd — Analysis of Meanings (13 bagian, 43 ayat)

- **Sumber:** Vol. 4, PDF p. 206–208, cetak 3–5 (hlm cetak pertama
  disimpulkan dari hlm berikut: p. 207 = 4, p. 208 = 5), 114 baris ekstrak
  (baris 15–128 `qs13.txt`). Judul: "Analysis of Meanings".
- **Rentang:** 1, 2–4, 5–6, 7–11, 12–13, 14–16, 17, 18–25, 26, 27–32,
  33–35, 36–37, 38–43. 13 bagian, 43/43, kontigu (§7).
  - 1: pendahuluan — Kitab ini benar.
  - 2–4: tanda-tanda alam; satu Perencana.
  - 5–6: keheranan atas kebangkitan; belenggu bagi pengingkar.
  - 7–11: tuntutan tanda dijawab — Nabi hanya pemberi peringatan; ilmu
    Allah meliputi segala.
  - 12–13: kilat dan guntur — tanda azab.
  - 14–16: seruan selain Allah bagai fatamorgana.
  - 17: perumpamaan — yang bermanfaat kekal, yang lain sirna (ayat tema
    17–22).
  - 18–25: kabar gembira bagi yang memenuhi janji; laknat bagi yang
    memutuskannya.
  - 26: sanggahan — mengapa harta di tangan penentang.
  - 27–32: tuntutan mukjizat dijawab; hati tenang dengan zikir; Qur'an
    yang dapat menggoncang gunung.
  - 33–35: syirik dibantah; surga bagi yang bertakwa.
  - 36–37: dua kelompok Ahli Kitab — yang menerima dan yang mengingkar.
  - 38–43: hiburan — rasul-rasul manusia biasa; batas wilayah menyusut.
- **Silang judul bagian tafsir:** I: 1–13; II: 14–16; III: 17–26;
  IV: 27–32; V: 33–37; V (sic, penomoran ganda): 38–43. Konsisten.
- **Catatan pasangan:** "This sūrah is the counterpart of Sūrah Yūsuf,
  the previous sūrah" — dukungan L1 untuk pasangan Islahi 12↔13.
- **Status kini:** QS 13 sudah punya model live `rad` (tripartit Farrin
  2014 Appendix A, A 1–17 / B 18–29 / A′ 30–43, TERVALIDASI) — model utama,
  tidak berubah. Usulan ini model TAMBAHAN, bukan pengganti; `RING_FOR_SURAH[13]`
  tetap `rad`.
- **Teks usulan putusan (§9A B4):**

  > **B4. Model sekuensial Islahi QS 13 ar-Ra'd — TERVALIDASI (atribusi) —
  > model baru `radIslahi` (13 bagian, `pivotIndex: -1`, tanpa pusat).**
  > Dibaca penuh dari *Tadabbur-i Qur'an* (Saleem), Vol. 4, PDF p. 206–208,
  > cetak 3–5, "Analysis of Meanings", 114 baris ekstrak. Judul tafsir
  > (I 1–13, II 14–16, III 17–26, IV 27–32, V 33–37, V 38–43) konsisten.
  > Tambahan data saja (tanpa tombol UI — §9A 142). Ubin terverifikasi
  > programatik terhadap Tanzil (13 bagian, 43/43). Hero 165 → 166;
  > hijau 100 → 101; `validatedAttr` 50 → 51. Model `rad` (Farrin,
  > TERVALIDASI) tetap model utama QS 13. Bila pengguna menilai satu saksi
  > tafsir belum cukup, masuk sebagai DRAF dan hero tetap 165.

- **Caveat tombol UI:** lapisan data saja bila disetujui; tombol = perbaikan
  terpisah (§9A 142).
- **Verifikasi pasca-penerapan:** hero 165 → 166 (sendirian);
  `RING_FOR_SURAH[13]` tetap `rad`; 0 model lama berubah.

### B5 — QS 14 Ibrahim — Analysis of Meanings (7 bagian, 52 ayat)

- **Sumber:** Vol. 4, PDF p. 238–239, cetak 3–4 (hlm cetak pertama
  disimpulkan dari hlm berikut: p. 239 = 4), 57 baris ekstrak (baris 29–85
  `qs14.txt`). Judul: "Analysis of Meanings".
- **Rentang:** 1–4, 5–17, 18–22, 23–27, 28–34, 35–41, 42–52. 7 bagian,
  52/52, kontigu (§7).
  - 1–4: Qur'an membawa manusia dari gelap ke terang.
  - 5–17: Musa dan para nabi — sabar, lalu dominan.
  - 18–22: nasib orang kafir; setan berlepas di Hari Kiamat.
  - 23–27: mukmin saling memberi salam; kalimat yang baik bagai pohon.
  - 28–34: peringatan bagi pemuka Quraisy; salat dan infak.
  - 35–41: doa-doa Ibrahim untuk Makkah dan anaknya.
  - 42–52: penutup penuh peringatan.
- **Silang judul bagian tafsir:** I: 1–4; II: 5–8; III: 9–17; IV: 18–33
  (payung yang memuat Section V 24–27 sebagai sub-bagian tentang pohon);
  VI: 28–34; VII: 35–41; VIII: 42–52. Konsisten secara ubin; cacat kecil
  tafsir (Section IV memayungi V) dicatat jujur di §4 — tidak memengaruhi
  partisi Analysis.
- **Catatan pasangan:** tidak ada kalimat pasangan eksplisit di bagian yang
  dibaca (kaitan ke ancaman 13:41 dicatat sebagai kesinambungan, bukan
  pasangan).
- **Status kini:** QS 14 belum punya model apa pun di live.
- **Teks usulan putusan (§9A B5):**

  > **B5. Model sekuensial Islahi QS 14 Ibrahim — TERVALIDASI (atribusi) —
  > model baru `ibrahimIslahi` (7 bagian, `pivotIndex: -1`, tanpa pusat).**
  > Dibaca penuh dari *Tadabbur-i Qur'an* (Saleem), Vol. 4, PDF p. 238–239,
  > cetak 3–4, "Analysis of Meanings", 57 baris ekstrak. Judul tafsir
  > (I 1–4, II 5–8, III 9–17, IV 18–33, VI 28–34, VII 35–41, VIII 42–52)
  > konsisten; Section V (24–27) adalah sub-bagian di dalam Section IV
  > (§4). Tambahan data saja (tanpa tombol UI — §9A 142). Ubin
  > terverifikasi programatik terhadap Tanzil (7 bagian, 52/52).
  > Hero 165 → 166; hijau 100 → 101; `validatedAttr` 50 → 51. Bila pengguna
  > menilai satu saksi tafsir belum cukup, masuk sebagai DRAF dan hero
  > tetap 165.

- **Caveat tombol UI:** lapisan data saja bila disetujui; tombol = perbaikan
  terpisah (§9A 142).
- **Verifikasi pasca-penerapan:** hero 165 → 166 (sendirian); 0 model lama
  berubah.

### B6 — QS 16 an-Nahl — Analysis of Meanings (15 bagian, 128 ayat)

- **Sumber:** Vol. 4, PDF p. 301–303, cetak 3–5 (hlm cetak pertama
  disimpulkan dari hlm berikut: p. 302 = 4, p. 303 = 5), 98 baris ekstrak
  (baris 26–123 `qs16.txt`). Judul: "Analysis of Meanings".
- **Rentang:** 1–9, 10–23, 24–32, 33–40, 41–47, 48–60, 61–64, 65–83,
  84–90, 91–95, 96–105, 106–111, 112–117, 118–124, 125–128. 15 bagian,
  128/128, kontigu (§7).
  - 1–9: azab sudah dekat; tiada sekutu; Allah memelihara hamba-Nya.
  - 10–23: keselarasan alam sebagai bukti tauhid.
  - 24–32: sikap sombong terhadap Qur'an vs sikap orang saleh.
  - 33–40: argumen musyrik dikutip lalu dibantah.
  - 41–47: hiburan bagi muhajirin yang dianiaya.
  - 48–60: argumen tauhid — semua tunduk pada Allah.
  - 61–64: penangguhan tetap ada batas waktunya.
  - 65–83: nikmat-nikmat Allah; Nabi hanya penyampai.
  - 84–90: rasul sebagai saksi di Hari Kiamat; pesan dasar Kitab.
  - 91–95: teguran bagi Yahudi yang merobek perjanjian (perumpamaan
    perempuan pemintal).
  - 96–105: janji pahala bagi yang teguh; sanggahan atas keraguan.
  - 106–111: hiburan bagi muslim yang tertindas; peringatan bagi yang
    murtad; hijrah.
  - 112–117: perumpamaan sebuah negeri; jangan haramkan yang Allah
    halalkan.
  - 118–124: larangan yang sama bagi Yahudi; agama Ibrahim; Sabat.
  - 125–128: seru dengan hikmah; bersabar; Allah bersama orang bertakwa.
- **Silang judul bagian tafsir:** I: 1–9; II: 10–23; III: 24–32; IV: 33–47;
  V: 48–60; VI: 61–64; VI (sic, penomoran ganda): 65–83; VII: 84–90;
  VIII: 91–95; IX: 96–105; X: 106–111; XI: 112–124; XII: 125–128.
  Konsisten.
- **Catatan pasangan:** tidak ada kalimat pasangan eksplisit di bagian yang
  dibaca (QS 15 diakhiri hiburan bagi Nabi).
- **Status kini:** QS 16 belum punya model apa pun di live (dua hit
  "(QS 16)" di live hanya sebutan di catatan model lain, bukan model).
- **Teks usulan putusan (§9A B6):**

  > **B6. Model sekuensial Islahi QS 16 an-Nahl — TERVALIDASI (atribusi) —
  > model baru `nahlIslahi` (15 bagian, `pivotIndex: -1`, tanpa pusat).**
  > Dibaca penuh dari *Tadabbur-i Qur'an* (Saleem), Vol. 4, PDF p. 301–303,
  > cetak 3–5, "Analysis of Meanings", 98 baris ekstrak. Judul tafsir
  > (I 1–9 … XII 125–128) konsisten. Tambahan data saja (tanpa tombol UI
  > — §9A 142). Ubin terverifikasi programatik terhadap Tanzil (15 bagian,
  > 128/128). Hero 165 → 166; hijau 100 → 101; `validatedAttr` 50 → 51.
  > Bila pengguna menilai satu saksi tafsir belum cukup, masuk sebagai
  > DRAF dan hero tetap 165.

- **Caveat tombol UI:** lapisan data saja bila disetujui; tombol = perbaikan
  terpisah (§9A 142).
- **Verifikasi pasca-penerapan:** hero 165 → 166 (sendirian); 0 model lama
  berubah.

### B7 — QS 17 al-Isra' — Analysis of the Sūrah (16 bagian, 111 ayat)

- **Sumber:** Vol. 4, PDF p. 369–371, cetak 4–6, 122 baris ekstrak
  (baris 7–128 `qs17.txt`). Judul: "Analysis of the Sūrah".
- **Rentang (final):** 1, 2–8, 9–21, 22–39, 40–52, 53–55, 56–57, 58–60,
  61–65, 66–72, 73–77, 78–81, 82–89, 90–100, 101–104, 105–111. 16 bagian,
  111/111, kontigu (§7).
  - 1: mi'raj; perwalian dipindahkan dari Bani Israil.
  - 2–8: anggapan pilihan Bani Israil dibantah; dua pemberontakan, dua
    hukuman.
  - 9–21: seruan kepada Qur'an — kabar gembira dan kehancuran.
  - 22–39: rincian jalan lurus — sepuluh perintah (larangan syirik,
    durhaka pada orang tua, bunuh anak, zina, bunuh jiwa, harta yatim,
    takaran, ilmu, kesombongan). *(Koreksi label "(22-29)" → 22–39, §6.3.)*
  - 40–52: alasan keengganan — tauhid dan akhirat.
  - 53–55: sisipan — nasihat bagi Nabi dan sahabat.
  - 56–57: malaikat pun mencari kedekatan dengan Allah.
  - 58–60: tuntutan melihat azab dijawab.
  - 61–65: keengganan mengikuti setan.
  - 66–72: perumpamaan kesombongan saat diberi nikmat.
  - 73–77: teguh berdakwah; ancaman pengusiran — sunnah hijrah nabi.
  - 78–81: salat; waktu hijrah dekat; kebenaran menang.
  - 82–89: Qur'an obat dan rahmat; tantangan datangkan yang semisal.
  - 90–100: tuntutan mukjizat dijawab.
  - 101–104: sembilan mukjizat Musa; Fir'aun.
  - 105–111: penutup — Qur'an kebenaran; tugas rasul hanya menyampaikan.
- **Silang judul bagian tafsir:** I (ay. 1); II: 2–8; III: 9–21; IV: 22–39;
  V: 40–57; VI: 58–60; VII: 61–65; VIII: 66–72; IX: 73–84; X: 85–111.
  Konsisten; Section IV (22–39) menguatkan koreksi §6.3.
- **Catatan pasangan:** "This sūrah is the counterpart of Sūrah al-Naḥl,
  the previous sūrah" — dukungan L1 untuk pasangan Islahi 16↔17.
- **Status kini:** QS 17 belum punya model apa pun di live.
- **Teks usulan putusan (§9A B7):**

  > **B7. Model sekuensial Islahi QS 17 al-Isra' — TERVALIDASI (atribusi) —
  > model baru `israIslahi` (16 bagian, `pivotIndex: -1`, tanpa pusat).**
  > Dibaca penuh dari *Tadabbur-i Qur'an* (Saleem), Vol. 4, PDF p. 369–371,
  > cetak 4–6, "Analysis of the Sūrah", 122 baris ekstrak. Label cetak
  > "(22-29)" menyisakan ay. 30–39; dibaca 22–39 (§6.3 — dua bukti: isi
  > ayat 17:30–39 sebagai lanjutan daftar perintah yang sama + judul
  > tafsir Section IV: (22-39)). Tambahan data saja (tanpa tombol UI —
  > §9A 142). Ubin terverifikasi programatik terhadap Tanzil (16 bagian,
  > 111/111). Hero 165 → 166; hijau 100 → 101; `validatedAttr` 50 → 51.
  > Bila koreksi §6.3 ditolak pengguna, B7 gugur. Bila pengguna menilai
  > satu saksi tafsir belum cukup, masuk sebagai DRAF dan hero tetap 165.

- **Caveat tombol UI:** lapisan data saja bila disetujui; tombol = perbaikan
  terpisah (§9A 142).
- **Verifikasi pasca-penerapan:** hero 165 → 166 (sendirian); 0 model lama
  berubah.

### B8 — QS 20 Taha — Analysis (3 bagian, 135 ayat)

- **Sumber:** Vol. 5, `_vol_5_sura_20_through_29.pdf`, PDF p. 4–5,
  cetak 1–2 (hlm cetak pertama disimpulkan dari hlm berikut: p. 5 = 2),
  63 baris ekstrak (baris 17–79 `hidden_files/w9-scratch/qs20.txt`).
  Judul: "Analysis" saja. Ini pembagian paling kasar di antara ke-14 surah
  (hanya 3 bagian) — dicatat apa adanya; bukan kekeliruan baca.
- **Rentang:** 1–8, 9–98, 99–135. 3 bagian, 135/135, kontigu (§7).
  - 1–8: Nabi jangan bebani diri; Qur'an sebagai pengingat.
  - 9–98: kisah Musa lengkap — Tuwā, tongkat dan tangan putih, Fir'aun,
    masa kecil, pembunuhan Qibti, Madyan, tukang sihir, penyeberangan
    laut, Samiri.
  - 99–135: penutup — kisah itu kisahmu juga; sabar, salat, rezeki.
- **Silang judul bagian tafsir:** I: 1–8; II: 9–98; III: 99–135. Cocok
  persis 1:1 dengan Analysis.
- **Catatan pasangan:** tidak ada kalimat pasangan eksplisit di bagian yang
  dibaca (hanya perbandingan: Musa satu-satunya nabi yang kisahnya diulang
  sepanjang Qur'an — bagian ini ditandai "the only Prophet whose anecdote
  is repeated in various sūrahs").
- **Status kini:** QS 20 belum punya model apa pun di live (dua hit
  "(QS 20)" di live hanya sebutan di catatan model lain, bukan model).
- **Teks usulan putusan (§9A B8):**

  > **B8. Model sekuensial Islahi QS 20 Taha — TERVALIDASI (atribusi) —
  > model baru `tahaIslahi` (3 bagian, `pivotIndex: -1`, tanpa pusat).**
  > Dibaca penuh dari *Tadabbur-i Qur'an* (Saleem), Vol. 5, PDF p. 4–5,
  > cetak 1–2, "Analysis", 63 baris ekstrak. Judul tafsir (I 1–8, II 9–98,
  > III 99–135) cocok persis 1:1. Tambahan data saja (tanpa tombol UI —
  > §9A 142). Ubin terverifikasi programatik terhadap Tanzil (3 bagian,
  > 135/135). Hero 165 → 166; hijau 100 → 101; `validatedAttr` 50 → 51.
  > Bila pengguna menilai satu saksi tafsir belum cukup, masuk sebagai
  > DRAF dan hero tetap 165.

- **Caveat tombol UI:** lapisan data saja bila disetujui; tombol = perbaikan
  terpisah (§9A 142).
- **Verifikasi pasca-penerapan:** hero 165 → 166 (sendirian); 0 model lama
  berubah.

### B9 — QS 21 al-Anbiya' — Analysis of Meanings (9 bagian, 112 ayat)

- **Sumber:** Vol. 5, PDF p. 90–92, cetak 1–3 (hlm cetak pertama
  disimpulkan dari hlm berikut: p. 91 = 2, p. 92 = 3), 143 baris ekstrak
  (baris 57–199 `qs21.txt`). Judul: "Analysis of Meanings".
- **Rentang:** 1–15, 16–29, 30–33, 34–43, 44–47, 48–77, 78–86, 87–91,
  92–112. 9 bagian, 112/112, kontigu (§7).
  - 1–15: peringatan — hisab dekat; ejekan Quraisy.
  - 16–29: alam bukan permainan; tauhid; malaikat hamba Allah.
  - 30–33: tanda-tanda sistem alam.
  - 34–43: jawaban bagi pengejek; Nabi manusia biasa.
  - 44–47: sebab kesombongan; seruan sampai ke Makkah.
  - 48–77: Musa, Ibrahim (+ Lut, Ishaq, Ya'qub), Nuh.
  - 78–86: Dawud-Sulaiman (syukur); Ayub, Ismail, Idris, Zulkifli (sabar).
  - 87–91: Yunus, Zakaria, Yahya, Maryam, Isa — ditolong secara mukjizat.
  - 92–112: penutup — satu pesan; deklarasi hisab dekat.
- **Silang judul bagian tafsir:** I: 1–15; II: 16–29; III: 30–33; IV: 34–47;
  V: 48–77; VI: 78–94; VI (sic, penomoran ganda): 95–112. Konsisten.
- **Catatan pasangan:** "This sūrah forms a pair with Sūrah Ṭāhā, the
  previous sūrah" — dukungan L1 untuk pasangan Islahi 20↔21.
- **Status kini:** QS 21 belum punya model apa pun di live.
- **Teks usulan putusan (§9A B9):**

  > **B9. Model sekuensial Islahi QS 21 al-Anbiya' — TERVALIDASI (atribusi) —
  > model baru `anbiyaIslahi` (9 bagian, `pivotIndex: -1`, tanpa pusat).**
  > Dibaca penuh dari *Tadabbur-i Qur'an* (Saleem), Vol. 5, PDF p. 90–92,
  > cetak 1–3, "Analysis of Meanings", 143 baris ekstrak. Judul tafsir
  > (I 1–15, II 16–29, III 30–33, IV 34–47, V 48–77, VI 78–94,
  > VI 95–112) konsisten. Tambahan data saja (tanpa tombol UI — §9A 142).
  > Ubin terverifikasi programatik terhadap Tanzil (9 bagian, 112/112).
  > Hero 165 → 166; hijau 100 → 101; `validatedAttr` 50 → 51. Bila
  > pengguna menilai satu saksi tafsir belum cukup, masuk sebagai DRAF
  > dan hero tetap 165.

- **Caveat tombol UI:** lapisan data saja bila disetujui; tombol = perbaikan
  terpisah (§9A 142).
- **Verifikasi pasca-penerapan:** hero 165 → 166 (sendirian); 0 model lama
  berubah.

### B10 — QS 22 al-Hajj — Analysis of Meanings (12 bagian, 78 ayat)

- **Sumber:** Vol. 5, PDF p. 163–165, cetak 2–4, 223 baris ekstrak
  (baris 8–230 `qs22.txt`). Judul: "Analysis of Meanings".
- **Rentang:** 1–4, 5–8, 9–16, 17–24, 25–37, 38–41, 42–52, 53–57, 58–64,
  65–70, 71–76, 77–78. 12 bagian, 78/78, kontigu (§7).
  - 1–4: peringatan guncangan Hari Kiamat; setan.
  - 5–8: argumen akhirat — fase penciptaan manusia; bumi hidup.
  - 9–16: pendebat dan penyembah bersyarat dibantah.
  - 17–24: pengadilan Allah; neraka dan surga.
  - 25–37: tujuan agama Ibrahim dan Baitullah; haji; hakikat kurban.
  - 38–41: empat ayat Madani — izin berperang membersihkan Baitullah.
  - 42–52: pelajaran sejarah; umat dibinasakan; sehari Allah = 1000 tahun.
  - 53–57: hiburan — bisikan setan dihapus; mukmin vs celaka dibedakan.
  - 58–64: kabar gembira bagi muhajirin.
  - 65–70: hikmah penangguhan.
  - 71–76: pukulan terakhir bagi syirik dan syafaat.
  - 77–78: penutup — pewaris agama Ibrahim; salat; berpegang pada Allah.
- **Silang judul bagian tafsir:** I: 1–4; II: (4-24) — label tumpang tindih
  dengan Section I pada ay. 4, seharusnya 5–24 (§4); III: 25–37; IV: 38–41;
  V: 42–57; VI: 58–76; VII: 77–78. Konsisten kecuali cacat label Section II.
- **Catatan pasangan:** tidak ada kalimat pasangan eksplisit di bagian yang
  dibaca (hanya isyarat: penaklukan Makkah disinggung di 21:44 — di bagian
  terakhir QS 21). Pasangan Islahi 22↔23 bersaksi dari sisi QS 23
  (Gelombang 8, A4); bukan usulan di sini.
- **Status kini:** QS 22 belum punya model apa pun di live.
- **Teks usulan putusan (§9A B10):**

  > **B10. Model sekuensial Islahi QS 22 al-Hajj — TERVALIDASI (atribusi) —
  > model baru `hajjIslahi` (12 bagian, `pivotIndex: -1`, tanpa pusat).**
  > Dibaca penuh dari *Tadabbur-i Qur'an* (Saleem), Vol. 5, PDF p. 163–165,
  > cetak 2–4, "Analysis of Meanings", 223 baris ekstrak. Judul tafsir
  > (I 1–4, II (4-24), III 25–37, IV 38–41, V 42–57, VI 58–76, VII 77–78)
  > konsisten kecuali label Section II yang tumpang tindih pada ay. 4
  > (§4). Tambahan data saja (tanpa tombol UI — §9A 142). Ubin
  > terverifikasi programatik terhadap Tanzil (12 bagian, 78/78).
  > Hero 165 → 166; hijau 100 → 101; `validatedAttr` 50 → 51. Bila pengguna
  > menilai satu saksi tafsir belum cukup, masuk sebagai DRAF dan hero
  > tetap 165.

- **Caveat tombol UI:** lapisan data saja bila disetujui; tombol = perbaikan
  terpisah (§9A 142).
- **Verifikasi pasca-penerapan:** hero 165 → 166 (sendirian); 0 model lama
  berubah.

### B11 — QS 24 an-Nur — Analysis of Meanings (12 bagian, 64 ayat)

- **Sumber:** Vol. 5, PDF p. 287–289, cetak 1–3 (header memakai angka Arab
  ١ pada p. 287), 128 baris ekstrak (baris 62–189 `qs24.txt`). Judul:
  "Analysis of Meanings".
- **Rentang:** 1–3, 4–5, 6–10, 11–26, 27–31, 32–34, 35–40, 41–46, 47–54,
  55–57, 58–61, 62–64. 12 bagian, 64/64, kontigu (§7).
  - 1–3: hukuman zina; larangan nikah dengan musyrik/pezina.
  - 4–5: hukuman tuduhan zina (qadhf); hukum bukti.
  - 6–10: li'an — sumpah suami-istri.
  - 11–26: peristiwa ifk; munafik dibongkar.
  - 27–31: adab berkunjung; menahan pandangan.
  - 32–34: nikahkan para janda dan budak; mukatabah.
  - 35–40: perumpamaan iman (cahaya) dan kufur (kegelapan).
  - 41–46: tanda-tanda alam; semua bertasbih.
  - 47–54: penentang yang membagi loyalitas.
  - 55–57: kabar kekuasaan politik — istikhlaf (24:55).
  - 58–61: jawaban atas pertanyaan seputar interaksi gender.
  - 62–64: penutup — taat pada seruan Rasul.
- **Silang judul bagian tafsir:** I: 1–10; II: 11–26; IV: 27–34 (nomor III
  dilompati); V: 35–40; VI: (35-40) — label duplikat padahal isinya 41–57;
  VII: 58–64. Cacat penomoran/label tafsir dicatat jujur di §4; tidak ada
  judul bagian untuk 41–57 selain Section VI yang salah label. Partisi
  Analysis sendiri lengkap dan mengubin 64/64.
- **Catatan pasangan — PENTING:** "It does not have a counterpart and is
  like a supplement and appendix to Sūrah al-Mu'minūn" — QS 24 TIDAK punya
  pasangan menurut Islahi; ia suplemen/lampiran QS 23 (al-Mu'minun).
  Ini dukungan L1 untuk status pasangan yang sudah ada (bukan pasangan),
  dan BUKAN usulan perubahan pasangan.
- **Status kini:** QS 24 sudah punya model live `nur` (linear + cincin
  mikro Ayat Cahaya 24:35, SEBAGIAN TERVALIDASI 6/8) — model utama, tidak
  berubah. Usulan ini model TAMBAHAN; SEBAGIAN TERVALIDASI 6/8 tetap.
- **Teks usulan putusan (§9A B11):**

  > **B11. Model sekuensial Islahi QS 24 an-Nur — TERVALIDASI (atribusi) —
  > model baru `nurIslahi` (12 bagian, `pivotIndex: -1`, tanpa pusat).**
  > Dibaca penuh dari *Tadabbur-i Qur'an* (Saleem), Vol. 5, PDF p. 287–289,
  > cetak 1–3, "Analysis of Meanings", 128 baris ekstrak. Judul tafsir
  > (I 1–10, II 11–26, IV 27–34, V 35–40, VI (35-40), VII 58–64) memuat
  > cacat penomoran/label (§4) — tidak memengaruhi partisi Analysis.
  > Tambahan data saja (tanpa tombol UI — §9A 142). Ubin terverifikasi
  > programatik terhadap Tanzil (12 bagian, 64/64). Hero 165 → 166;
  > hijau 100 → 101; `validatedAttr` 50 → 51. Model `nur` (SEBAGIAN
  > TERVALIDASI 6/8) tetap model utama QS 24. Bila pengguna menilai satu
  > saksi tafsir belum cukup, masuk sebagai DRAF dan hero tetap 165.

- **Caveat tombol UI:** lapisan data saja bila disetujui; tombol = perbaikan
  terpisah (§9A 142).
- **Verifikasi pasca-penerapan:** hero 165 → 166 (sendirian);
  `RING_FOR_SURAH[24]` tetap `nur`; status SEBAGIAN TERVALIDASI 6/8 tetap.

### B12 — QS 25 al-Furqan — Analysis of Meanings (5 bagian, 77 ayat)

- **Sumber:** Vol. 5, PDF p. 355–356, cetak 2–3 (hlm cetak pertama
  disimpulkan dari hlm berikut: p. 356 = 3), 85 baris ekstrak (baris 57–141
  `qs25.txt`). Judul: "Analysis of Meanings".
- **Rentang:** 1–9, 10–34, 35–44, 45–60, 61–77. 5 bagian, 77/77, kontigu
  (§7).
  - 1–9: Qur'an diturunkan Yang Maha Memberkahi; propaganda penentang.
  - 10–34: jawaban atas tuduhan; motif permusuhan; kesabaran.
  - 35–44: sejarah rasul dan penolaknya; penentang lebih buruk dari
    binatang.
  - 45–60: argumen alam bagi tauhid dan akhirat; sampaikan dengan tuntas.
  - 61–77: malam dan siang sebagai pengingat; sifat hamba ar-Rahman;
    peringatan bagi yang sombong.
- **Silang judul bagian tafsir:** I: 1–9; II: 10–34; III: 35–44; IV: 45–62;
  V: 63–75. Konsisten secara garis besar; Section IV membelah bagian
  Analysis 61–77 di 62/63 dan Section V menyisakan 76–77 tanpa judul (§4).
- **Catatan pasangan:** pasangan 25↔26 bersaksi dari sisi QS 26 (B13);
  pendahuluan QS 25 menyebut al-Ahzab sebagai ringkasan/suplemen bab
  keempat, "much like Sūrah al-Nūr of the third chapter" — catatan bab,
  bukan pasangan QS 25.
- **Status kini:** QS 25 belum punya model apa pun di live.
- **Teks usulan putusan (§9A B12):**

  > **B12. Model sekuensial Islahi QS 25 al-Furqan — TERVALIDASI (atribusi) —
  > model baru `furqanIslahi` (5 bagian, `pivotIndex: -1`, tanpa pusat).**
  > Dibaca penuh dari *Tadabbur-i Qur'an* (Saleem), Vol. 5, PDF p. 355–356,
  > cetak 2–3, "Analysis of Meanings", 85 baris ekstrak. Judul tafsir
  > (I 1–9, II 10–34, III 35–44, IV 45–62, V 63–75) konsisten secara
  > garis besar; belahan 62/63 dan sisa 76–77 dicatat di §4. Tambahan data
  > saja (tanpa tombol UI — §9A 142). Ubin terverifikasi programatik
  > terhadap Tanzil (5 bagian, 77/77). Hero 165 → 166; hijau 100 → 101;
  > `validatedAttr` 50 → 51. Bila pengguna menilai satu saksi tafsir belum
  > cukup, masuk sebagai DRAF dan hero tetap 165.

- **Caveat tombol UI:** lapisan data saja bila disetujui; tombol = perbaikan
  terpisah (§9A 142).
- **Verifikasi pasca-penerapan:** hero 165 → 166 (sendirian); 0 model lama
  berubah.

### B13 — QS 26 asy-Syu'ara' — Analysis of Meanings (9 bagian, 227 ayat)

- **Sumber:** Vol. 5, PDF p. 399–400, cetak 2–3 (hlm cetak pertama
  disimpulkan dari hlm berikut: p. 400 = 3), 58 baris ekstrak (baris 23–80
  `qs26.txt`). Judul: "Analysis of Meanings".
- **Rentang:** 1–9, 10–68, 69–104, 105–122, 123–140, 141–159, 160–175,
  176–191, 192–227. 9 bagian, 227/227, kontigu (§7).
  - 1–9: pendahuluan — hiburan bagi Nabi; Qur'an bukti bagi dirinya.
  - 10–68: Musa.
  - 69–104: Ibrahim.
  - 105–122: Nuh.
  - 123–140: Hud dan 'Ad.
  - 141–159: Salih dan Tsamud.
  - 160–175: Lut.
  - 176–191: Syu'aib dan Madyan.
  - 192–227: penutup — sumber wahyu; bahasa Arab; bukan jin, bukan penyair.
- **Silang judul bagian tafsir:** I: 1–9; II: 10–68; III: 69–104; IV: 105–122;
  V: 123–140; VI: 141–159; VII: 160–175; VIII: 176–191; IX: 192–227.
  Cocok persis 1:1 dengan Analysis. Ayat berulang penutup tiap kisah
  ("Maka sesungguhnya pada yang demikian itu benar-benar terdapat tanda,
  tetapi kebanyakan mereka tidak beriman") dicatat di Analysis tiap bagian.
- **Catatan pasangan:** "This sūrah is the counterpart of Sūrah Furqān
  that precedes it" — dukungan L1 untuk pasangan Islahi 25↔26.
- **Status kini:** QS 26 belum punya model apa pun di live.
- **Teks usulan putusan (§9A B13):**

  > **B13. Model sekuensial Islahi QS 26 asy-Syu'ara' — TERVALIDASI
  > (atribusi) — model baru `shuaraIslahi` (9 bagian, `pivotIndex: -1`,
  > tanpa pusat).** Dibaca penuh dari *Tadabbur-i Qur'an* (Saleem),
  > Vol. 5, PDF p. 399–400, cetak 2–3, "Analysis of Meanings", 58 baris
  > ekstrak. Judul tafsir (I 1–9 … IX 192–227) cocok persis 1:1. Tambahan
  > data saja (tanpa tombol UI — §9A 142). Ubin terverifikasi programatik
  > terhadap Tanzil (9 bagian, 227/227). Hero 165 → 166; hijau 100 → 101;
  > `validatedAttr` 50 → 51. Bila pengguna menilai satu saksi tafsir belum
  > cukup, masuk sebagai DRAF dan hero tetap 165.

- **Caveat tombol UI:** lapisan data saja bila disetujui; tombol = perbaikan
  terpisah (§9A 142).
- **Verifikasi pasca-penerapan:** hero 165 → 166 (sendirian); 0 model lama
  berubah.

### B14 — QS 27 an-Naml — Analysis of Meanings (7 bagian, 93 ayat)

- **Sumber:** Vol. 5, PDF p. 460–461, cetak 1–2 (hlm cetak pertama
  disimpulkan dari hlm berikut: p. 461 = 2), 60 baris ekstrak (baris 25–84
  `qs27.txt`). Judul: "Analysis of Meanings".
- **Rentang:** 1–6, 7–14, 15–44, 45–53, 54–58, 59–68, 69–93. 7 bagian,
  93/93, kontigu (§7).
  - 1–6: pendahuluan — Qur'an Kitab yang jelas; hanya yang takut akhirat
    yang beriman.
  - 7–14: Musa bagian awal — sembilan tanda; Fir'aun yakin namun menolak.
  - 15–44: Dawud dan Sulaiman — nikmat dan syukur.
  - 45–53: Tsamud — sembilan kabilah pejuang; Salih.
  - 54–58: Lut (ringkas).
  - 59–68: tanda-tanda alam — kepada siapa selain Allah?
  - 69–93: penutup — hiburan bagi Nabi; bacakan Qur'an; hanya pemberi
    peringatan.
- **Silang judul bagian tafsir:** I: 1–6; II: 7–14; III: 15–44; IV: 45–58;
  V: 59–93. Konsisten.
- **Catatan pasangan:** tidak ada kalimat pasangan eksplisit di bagian
  Theme yang dibaca. Pasangan Islahi 27↔28 bersaksi dari sisi QS 28
  (Gelombang 8, A5); bukan usulan di sini.
- **Status kini:** QS 27 belum punya model apa pun di live.
- **Teks usulan putusan (§9A B14):**

  > **B14. Model sekuensial Islahi QS 27 an-Naml — TERVALIDASI (atribusi) —
  > model baru `namlIslahi` (7 bagian, `pivotIndex: -1`, tanpa pusat).**
  > Dibaca penuh dari *Tadabbur-i Qur'an* (Saleem), Vol. 5, PDF p. 460–461,
  > cetak 1–2, "Analysis of Meanings", 60 baris ekstrak. Judul tafsir
  > (I 1–6, II 7–14, III 15–44, IV 45–58, V 59–93) konsisten. Tambahan
  > data saja (tanpa tombol UI — §9A 142). Ubin terverifikasi programatik
  > terhadap Tanzil (7 bagian, 93/93). Hero 165 → 166; hijau 100 → 101;
  > `validatedAttr` 50 → 51. Bila pengguna menilai satu saksi tafsir belum
  > cukup, masuk sebagai DRAF dan hero tetap 165.

- **Caveat tombol UI:** lapisan data saja bila disetujui; tombol = perbaikan
  terpisah (§9A 142).
- **Verifikasi pasca-penerapan:** hero 165 → 166 (sendirian); 0 model lama
  berubah.

## 4. Catatan lain (bukan usulan)

1. **Pasangan Islahi yang terkonfirmasi dari sisi surah ini (dukungan L1,
   bukan usulan perubahan):** 10↔11 (dari QS 11); 12↔13 (dari QS 13);
   16↔17 (dari QS 17); 20↔21 (dari QS 21); 25↔26 (dari QS 26). Pasangan
   22↔23 bersaksi dari QS 23 dan 27↔28 dari QS 28 (Gelombang 8) — di sisi
   surah ini (QS 22, QS 27) tidak ada kalimat pasangan eksplisit.
   **QS 24 TIDAK punya pasangan** menurut Islahi — ia suplemen/lampiran
   QS 23 (al-Mu'minun); ini menguatkan status pasangan yang sudah ada,
   bukan perubahan. Tidak ada satu pun usulan perubahan pasangan dalam
   laporan ini.
2. **Cacat kecil judul bagian tafsir (dicatat jujur; tidak memengaruhi ubin
   Analysis):**
   - QS 10: penomoran ganda "VI" (71–93 dan 94–109).
   - QS 13: penomoran ganda "V" (33–37 dan 38–43).
   - QS 14: Section IV (18–33) adalah payung yang memuat Section V
     (24–27) sebagai sub-bagian.
   - QS 16: penomoran ganda "VI" (61–64 dan 65–83).
   - QS 21: penomoran ganda "VI" (78–94 dan 95–112).
   - QS 22: Section II tertulis "(4-24)" sehingga tumpang tindih dengan
     Section I (1–4) pada ay. 4; seharusnya 5–24.
   - QS 24: penomoran melompati III (IV langsung setelah II); Section VI
     menduplikat label "(35-40)" padahal isinya 41–57; tidak ada judul
     bagian untuk 41–57 selain Section VI yang salah label.
   - QS 25: Section IV (45–62) membelah bagian Analysis 61–77 di 62/63;
     Section V (63–75) menyisakan 76–77 tanpa judul.
3. **QS 20 Taha — pembagian paling kasar:** hanya 3 bagian (1–8, 9–98,
   99–135) — kisah Musa satu blok 90 ayat. Ini bukan kekeliruan baca;
   judul tafsir cocok persis 1:1.
4. **QS 26 — keselarasan penuh:** judul tafsir I–IX cocok persis 1:1
   dengan Analysis; satu-satunya surah dalam sapuan ini yang demikian
   selain QS 20.
5. **QS 25 — catatan bab keempat (QS 10–18, dari pendahuluan QS 25):**
   al-Ahzab disebut ringkasan/suplemen bab keempat, "much like Sūrah
   al-Nūr of the third chapter" — konteks bab, bukan pasangan QS 25.
6. **Nomor cetak yang disimpulkan:** hlm cetak pertama tiap Analysis yang
   tidak tercetak di header disimpulkan dari penomoran berurutan hlm
   berikut (QS 11 p. 75 = cetak 3; QS 13 p. 206 = cetak 3; QS 14 p. 238 =
   cetak 3; QS 16 p. 301 = cetak 3; QS 20 p. 4 = cetak 1; QS 21 p. 90 =
   cetak 1; QS 25 p. 355 = cetak 2; QS 26 p. 399 = cetak 2; QS 27 p. 460
   = cetak 1). QS 24 memakai angka Arab di header (p. 287 = ١).

## 5. Terblokir

### QS 12 Yusuf (B3) — Analysis tidak bernomor ayat

- **Sumber:** Vol. 4, PDF p. 144–145, cetak 4–5, 76 baris ekstrak
  (baris 14–89 `qs12.txt`). Judul: "Analysis of Meanings".
- **Yang ada:** prosa pendahuluan (maksud kisah Yusuf, ringkasan 12:90)
  + "The Anecdote of Joseph: Some aspect that make it the Best Anecdote"
  (5 poin mengapa kisah ini yang terbaik: kedalaman makna, penataan
  terperinci, kesepadanan antara peristiwa dan akhir, pelajaran yang
  padat, bahasa). Tidak ada satu pun label "Verses (x-y)" di Analysis.
  Diverifikasi dengan grep seluruh PDF p. 144–205: tidak ada label
  "Verses (x-y)" di luar judul-judul bagian tafsir.
- **Yang TIDAK dilakukan:** judul bagian tafsir QS 12 (I 1–6, II 7–22,
  III 23–34, IV 35–53, V 54–101, VI 102–111) memang mengubin 111 —
  tetapi itu judul bagian tafsir, BUKAN partisi Analysis. Menurunkannya
  menjadi model akan melanggar larangan brief ("JANGAN menurunkan rentang
  dari prosa, JANGAN mengada-ada rentang"). B3 tidak diusulkan.
- **Catatan pasangan (dari QS 13, bukan QS 12):** QS 13 adalah
  "counterpart" QS 12 — dukungan L1 untuk pasangan 12↔13, dicatat di B4.
- **Rute:** keputusan pengguna — (a) terima judul bagian tafsir sebagai
  pembagian (TIDAK direkomendasikan: bukan partisi Analysis Islahi);
  atau (b) periksa naskah Urdu asli (tidak tersedia lokal; penambahan
  ILL dilarang gelombang ini).

## 6. Putusan-dalam-putusan

Tiga label cetak cacat; ketiganya dibetulkan hanya sebagai usulan dengan dua
bukti independen, dan menolak koreksi menggugurkan butir yang bersangkutan
(kecuali catatan alternatif pada §6.1).

### 6.1 QS 10 (B1): label "(59-70)" tertulis dua kali

Dua paragraf Analysis berurutan sama-sama berlabel "(59-70)". Tanpa koreksi
jumlahnya 121 ≠ 109. Dibaca **59–66 dan 67–70**.

- **Bukti isi ayat, per kalimat berurutan.** Paragraf pertama memetakan
  59→66: halal-haram atas nikmat (59–60); jaminan bagi Nabi dan sahabat
  (61); wali Allah tanpa takut dan tanpa duka (62–64); "Honour is for God
  alone" (65); "Those who worship others besides God only worship their
  speculations" (66 — "mereka tidak mengikuti kecuali dugaan"). Paragraf
  kedua memetakan 67→70: "The night and day have been created by God"
  (67); "whatever is in the heavens and the earth belongs to Him … He is
  self-sufficient" (68 — termasuk "you have no authority for this", tanpa
  bukti); "stern punishment" (69–70).
- **Bukti ubin:** hanya dengan pembelahan di 66|67 (atau 65|66) totalnya
  109; tanpa pembelahan 121.
- **Kejujuran yang dicatat:** judul tafsir NETRAL — keduanya masuk Section V
  (37–70), tidak membedakan. Jadi koreksi ini bersandar pada isi ayat +
  aritmetik ubin, bukan pada judul tafsir seperti pola Gelombang 8.
- **Alternatif yang dicatat:** pembelahan 65|66 — yakni 59–65 dan 66–70 —
  juga mengubin 109 dan didukung pengelompokan terjemahan Islahi sendiri di
  jilid yang sama, yang mengelompokkan ayat sebagai (59-60), (61-65),
  (66-70) (Vol. 4, PDF p. 40–41). Yang membedakan: kalimat terakhir
  paragraf pertama ("only worship their speculations") adalah parafrase
  langsung 10:66, sedangkan kalimat pembuka paragraf kedua ("The night and
  day…") adalah 10:67 — karena itu usulan memakai 66|67. Bila pengguna
  memilih alternatif 65|66, B1 tetap berdiri dengan rentang yang
  disesuaikan (hanya batas yang berpindah); bila pengguna menolak kedua
  pembelahan, B1 gugur.

### 6.2 QS 11 (B2): label "(101-123)" menyisakan ay. 100

Tanpa koreksi jumlahnya 122 ≠ 123. Dibaca **100–123**.

- **Bukti isi ayat:** 11:100 ("That is from the news of the cities, which
  We relate to you…") adalah ayat ringkasan berita kota-kota yang termasuk
  refleksi penutup atas kisah-kisah — bukan bagian dari kisah Lut/Syu'aib
  sebelumnya.
- **Bukti judul tafsir:** "Section III: Verses (100-123)" (Vol. 4,
  PDF p. 129).
- Bila ditolak pengguna, B2 gugur.

### 6.3 QS 17 (B7): label "(22-29)" menyisakan ay. 30–39

Tanpa koreksi jumlahnya 101 ≠ 111. Dibaca **22–39**.

- **Bukti isi ayat:** 17:30–39 melanjutkan daftar perintah yang sama
  ("ten commandments" yang disebut paragraf itu): rezeki (30), jangan
  bunuh anak (31), jangan dekati zina (32), jangan bunuh jiwa (33), harta
  anak yatim (34), takaran (35), ilmu (36), kesombongan (37–38) — "This is
  of what your Lord has revealed to you of wisdom" (39).
- **Bukti judul tafsir:** "Section IV (Verses 22-39)" (Vol. 4, PDF p. 387).
- Bila ditolak pengguna, B7 gugur.

## 7. Verifikasi ubin (programatik vs Tanzil)

Skrip: tiap label Analysis diparse dari berkas ekstrak; jumlah ayat tiap
segmen dihitung; total dan kontinuitas dibandingkan dengan jumlah ayat surah
di `hidden_files/tanzil/quran-uthmani-txt2.txt`. Semua OK dengan tiga
koreksi §6 (QS 10, 11, 17). QS 12 tidak dapat diverifikasi karena tidak ada
label ayat (§5).

| Surah | Segmen | Total | Tanzil | Kontigu | Status |
|---|---|---|---|---|---|
| QS 10 | 16 | 109 | 109 | ya | OK (dengan koreksi §6.1) |
| QS 11 | 12 | 123 | 123 | ya | OK (dengan koreksi §6.2) |
| QS 13 | 13 | 43 | 43 | ya | OK |
| QS 14 | 7 | 52 | 52 | ya | OK |
| QS 16 | 15 | 128 | 128 | ya | OK |
| QS 17 | 16 | 111 | 111 | ya | OK (dengan koreksi §6.3) |
| QS 20 | 3 | 135 | 135 | ya | OK |
| QS 21 | 9 | 112 | 112 | ya | OK |
| QS 22 | 12 | 78 | 78 | ya | OK |
| QS 24 | 12 | 64 | 64 | ya | OK |
| QS 25 | 5 | 77 | 77 | ya | OK |
| QS 26 | 9 | 227 | 227 | ya | OK |
| QS 27 | 7 | 93 | 93 | ya | OK |
| **Total** | **136** | **1.352** | — | — | **13/13 OK** |

Silang judul bagian tafsir (§3): konsisten untuk ke-13 surah (dengan cacat
kecil penomoran/label di QS 10, 13, 14, 16, 21, 22, 24, 25 — §4 butir 2 —
yang tidak memengaruhi ubin Analysis). QS 20 dan QS 26 cocok persis 1:1.

## 8. Dampak angka (bila disetujui pengguna apa adanya)

Dasar live saat ini (Gelombang 8 diterapkan 2026-12-02 13:50 PST, §9A
180–187): hero **165** model; hijau **100** (50 `validated` + 50
`validatedAttr`); DRAF **63**; SEBAGIAN TERVALIDASI **2** (Nur 6/8,
Mu'minun 5/8); `RING_FOR_SURAH` 76 kunci.

- **Ke-13 usulan disetujui apa adanya:** hero 165 → **178**; hijau
  100 → **113** (`validatedAttr` 50 → 63); DRAF tetap 63; SEBAGIAN tetap 2;
  `RING_FOR_SURAH` tidak berubah (tidak ada model cincin baru; QS 13
  tetap `rad`, QS 24 tetap `nur`, QS 12 tetap `yusuf`).
- **Bila hanya 10 usulan tanpa koreksi yang disetujui** (B1, B2, B7
  ditolak): hero 165 → **175**; hijau 100 → **110**.
- **Model Islahi tanpa tombol UI menjadi 58** (45 dari Gelombang 6–8 + 13;
  caveat §9A 142 tetap berlaku).
- **QS 12:** tidak berubah (model Qureshi 2017 tetap model utama).

## 9. Batasan dan yang tidak dilakukan

- Proposal-only: tidak ada edit prototipe, tidak ada perubahan status,
  tanpa push GitHub, tanpa email, tanpa Agent37, tanpa penambahan ILL,
  tanpa live browser. Tidak ada berkas lain yang diubah selain laporan
  ini dan berkas kerja di `hidden_files/w9-scratch/`.
- Tidak membaca naskah Urdu asli Islahi; yang dibaca adalah terjemahan
  Inggris Saleem dari item archive.org `islahi_tadabbur_al_quran` (edisi
  sama dengan Gelombang 6–8). Label TERVALIDASI (atribusi) di sini adalah
  atribusi dari edisi Inggris tersebut, bukan dari Urdu.
- Tidak membaca sumber sekunder untuk pembuktian skema (Farahi, Mir,
  Farrin, Cuypers, dan lain-lain) — usulan ini hanya bertumpu pada teks
  Islahi yang dibaca langsung.
- Tidak memverifikasi terjemahan tiap usulan terhadap live (builder wajib
  menyatakan jujur di `modelNote`, §0).
- Tidak menyentuh QS 15, 18, 19, 23, 28, 29 (di luar mandat gelombang
  ini). QS 29 tidak ada di set 9 jilid.
- Tidak memeriksa kelengkapan bab (chapter intro) tiap surah di luar
  bagian yang dibaca; kalimat pasangan hanya dicatat bila muncul di
  bagian Analysis/Theme yang dibaca.
- Kelemahan jujur: koreksi QS 10 (§6.1) bersandar pada isi ayat + ubin,
  bukan pada judul tafsir (yang netral); alternatif 65|66 dicatat dan
  diserahkan pada keputusan pengguna.
- `/tmp/w9` terhapus antar panggilan exec dalam sesi ini — semua ekstrak
  dipindah ke direktori durable `hidden_files/w9-scratch/` (vol4.txt,
  vol5.txt, qs10.txt … qs27.txt) dan laporan ini merujuk ke sana.
