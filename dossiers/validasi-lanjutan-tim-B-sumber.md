# Catatan Kerja Tim B — Perburuan Sumber (Validasi Lanjutan Geometri)

**Tim:** B (perburuan sumber) · **Tanggal kerja:** 2026-12-02 ~01:54–02:10 UTC
(2026-12-01 ~17:54–18:10 PST) · **Workspace:** `~/workspace/goals/qur-an-corpus-lab`
**Cakupan:** butir 3, 5, 6, 7, 14, 15 dari putaran lanjutan validasi lab geometri.
**Status §9A:** butir 70–74 ditambahkan di `standar-korpus.md` (setelah butir 64 dan butir 65–69 Tim A — penomoran awal 65–69 bertabrakan dengan butir Tim A yang masuk bersamaan, jadi dinomori ulang 70–74).
**Koreksi yang dipatuhi:** rumusan "Tujuan" di `daftar-ill-ptiq.md` dipertahankan
sesuai koreksi pengguna 2026-12-01 17:59 PST ("Validasi primer skema geometri
(ring composition) Al-Qur'an untuk proyek laboratorium korpus Al-Qur'an");
identitas pengirim tetap "mahasiswa S2 Ilmu Tafsir PTIQ Jakarta". Diverifikasi
dengan grep sebelum penyerahan (baris "Tujuan" benar; nol kemunculan kata
"tesis" di berkas itu).

---

## Butir 3 — QS 51 SRA: GERBANG BACA-PENUH LULUS (via 123dok) — penerapan prototipe diserahkan ke agen induk

**Hasil:** artikel Asnawi dkk. 2023 **dibaca penuh** — halaman 123dok dibaca
baris 0–337, 337–927, 900–1416, dan 1417–1447 dari total 1447 baris
(termasuk ekor daftar referensi). Angka lama "927/1447 baris" ternyata artefak
paging (satu panggilan hanya mengembalikan ~400–460 baris), bukan isi hilang.

**Klaim skema yang terverifikasi dari teks artikel:**
- Dua passage 1–37 / 38–60; tujuh bagian 1–14, 15–19, 20–23, 24–37, 38–46,
  47–51, 52–60; Tabel 1–7 per bagian.
- **Tabel 5 (ay. 38–46) ADA isinya** (baris 912–1036; teks Arab hasil OCR
  terbalik/acak tetapi nomor ayat 38–46 semua tercantum) — mengoreksi catatan
  lama "Tabel 5 terpotong".
- §8 pemetaan aksial ABC/C′B′A′ (baris 1257–1344); pasangan A↔A′ lewat
  51:13 ↔ 51:59; B↔B′ 20–23 ↔ 47–51; C↔C′ lewat *musrifin* (34) ↔
  *fasiqin* (46); ay. 21 sebagai pusat bagian 20–23; kesimpulan (baris
  1348–1382) menegaskan struktur aksial ABC/C′B′A′.
- **Inkonsistensi internal artikel (terkonfirmasi dari teks penuh):**
  "The ninth Part" (baris 1054) untuk bagian keenam; header Tabel 4
  "verse (37-24)" (rentang terbalik); §8 menyebut "each passage has three
  parts" padahal total tujuh bagian; §8 menyebut *fasiqin* "in the 36th
  verse in part C′" (seharusnya ay. 46, bukan 36); bagian 15–19 tetap tanpa
  pasangan di pemetaan aksial.

**Pencarian salinan lain:** Academia hanya mengindeks halaman figure
(`academia.edu/figures/25416452/...`) — tidak ditemukan halaman paper
Academia untuk artikel ini; Garuda hanya menampilkan abstrak + "Download
Original" (mengarah ke OJS). **Satu-satunya salinan yang terbaca penuh:
123dok.**

**OJS:** percobaan ke-4 membuka PDF OJS
(`jurnal.arraniry.ac.id/.../16021/16021-47947-3-PB.pdf`) gagal di level fetch
(tanpa status HTTP) — **JANGAN diulangi** (instruksi developer yang mengikat);
status OJS saat ini TIDAK terkonfirmasi sesi ini (sebelumnya 404 ×3).

**Caveat provenans (wajib dicatat jujur):** 123dok adalah cermin dokumen pihak
ketiga, bukan OJS dan bukan unggahan penulis; pengunggah tidak terverifikasi.
Preseden lab: edisi Arab *Banquet* via almuslih.org (host pihak ketiga,
otorisasi tak terverifikasi) pernah disetujui pengguna sebagai primer
(§9A butir 28). Tugas ini sendiri menyebut "cermin" sebagai jenis salinan
yang dicari — jadi cermin adalah temuan yang sah menurut tugas; ambang P-01
(satu artikel SRA Indonesia peer-review yang dibaca penuh → TERVALIDASI
atribusi) terpenuhi.

**Penerapan prototipe — BLOKIR ALAT, bukan blokir persetujuan:** di subagent
ini namespace `artifact` hanya mengekspos `restore`/`share`/`unshare` —
**tidak ada `artifact.edit`, `artifact.status`, atau `artifact.get`** (dua kali
load mengembalikan 3 fungsi yang sama). Tidak ada salinan sumber prototipe di
workspace (pencarian `*.html`/`*.js` di luar `hidden_files` nihil; grep
`dhariyatSRA` nihil). Maka kenaikan **tidak dapat diterapkan dari sesi ini**.
Dossier QS 51 juga mencatat prototipe "belum memiliki model QS 51" (dossier
2026-11-30, mungkin kedaluwarsa — model Farahi/Farrin QS 51 disebut
TERVALIDASI sebagai sekuensial di tempat lain). **Payload untuk agen induk
(main agent, yang punya akses artifact):**
- (i) Bila blok varian SRA QS 51 SUDAH ADA di live: ubah `mapStatus`-nya
  menjadi `validated` (atribusi) + tambahkan sitasi + DOI
  10.22373/jim.v20i1.16021 + catatan modelNote (cermin ABC/C′B′A′, bukan
  cincin 7 segmen berporos tunggal; 15–19 tanpa pasangan; inkonsistensi
  internal artikel; sumber: 123dok, cermin pihak ketiga). Segmen/pusat
  TIDAK berubah; skema tetap DRAF. Cerminkan preseden QS 68 (§9A butir 44).
- (ii) Bila BELUM ADA: masukkan sebagai model baru kunci `dhariyatSRA`
  (konvensi penamaan seperti `alaqCuypers`), 7 segmen sesuai dossier QS 51
  §5/§10 (A 1–14, B 15–19, C 20–23, D 24–37, C′ 38–46, B′ 47–51,
  A′ 52–60; tanpa poros tunggal — batas cermin C/C′), `mapStatus:
  validated` (atribusi), skema DRAF, dengan modelNote yang sama seperti (i).
  Teks Arab tiap segmen WAJIB byte-identik Tanzil v1.1 (diisi builder dari
  berkas Tanzil, bukan dari ingatan). Penambahan model mengubah hitungan hero
  (111 → 112) dan jumlah kunci RING_MODELS — verifikasi: `node --check`
  lolos; tiling; `ar` byte-identik Tanzil.
- Setelah diterapkan: catat di §9A butir 65 bahwa penerapan sudah DITERAPKAN
  + tanggal + verifikasi (saat ini butir 70 mencatat gerbang lulus +
  payload siap + penyerahan ini).

**Dossier yang perlu dikoreksi (tindak lanjut kecil):** `dossier-geometri-qs51-draft.md`
§5 baris 53 sudah menulis "Dibaca penuh via 123dok" — kini didukung penuh;
catatan lama "Tabel 5 terpotong" di log baca rinci (bukan di dossier) sudah
tidak berlaku.

---

## Butir 5 — QS 77: TERBLOKIR (berkas BAB II–IV ada tetapi 401; tidak ada cermin) + rute kontak

**Temuan baru:** metadata ekspor DC repositori (di-crawl 10 hari lalu)
membuktikan record eprint 73241 kini mencantumkan **DUA berkas**:
`/1/23205031066_BAB-I_IV-atau-V_DAFTAR-PUSTAKA.pdf` dan
`/2/23205031066_BAB-II_sampai_SEBELUM-BAB-TERAKHIR.pdf`. Nama berkas kedua
mengindikasikan isinya BAB II sampai sebelum bab terakhir — kemungkinan
mencakup BAB IV (hlm. 64–86: tabel segmen + korespondensi pasangan).

**Blokir:** `browser.open` langsung ke URL berkas `/2/` gagal HTTP 401.
**JANGAN ulangi permintaan itu** (instruksi developer yang mengikat — termasuk
dengan argumen diubah atau lewat tool/endpoint lain). Halaman landing eprint
berhasil dibuka (54 baris) tetapi tidak menampilkan daftar berkas.

**Yang berhasil dikonfirmasi tanpa membuka berkas `/2/`:**
- Pencarian frasa "Pembagian segmen tematis ayat" dan "Korespondensi pasangan
  segmen" hanya mengembalikan cuplikan Daftar Isi dari berkas `/1/` (yang
  sudah terbuka): BAB IV hlm. 63, A. Struktur Simetris hlm. 63,
  1. "Pembagian segmen tematis ayat" hlm. 64, 2. "Korespondensi pasangan
  segmen" hlm. 82, B. Dimensi Retoris hlm. 87. Keberadaan + nomor halaman
  tabel terkonfirmasi; **isi tabel tidak**.
- Abstrak (dari ekspor DC + berkas `/1/`): cincin Farrin tujuh segmen, berpusat
  pada "ancaman dan pembalasan bagi pendusta", ditutup ironi atas penolakan
  wahyu; plus pendekatan Nevin Reda (inclusio *yaumul faṣl*, iqtiṣāṣ dari
  akhir QS 76). **Batas segmen dan poros (D 29–40 vs AyahGuide 25–28) TIDAK
  terkonfirmasi** — abstrak tidak memberi nomor ayat.
- Tidak ditemukan penulis di Academia/ResearchGate lewat pencarian ini;
  tidak ada cermin lain dari berkas `/2/`.

**Rute (JANGAN hubungi dulu):** penulis Rida Sopiah Wardah (NIM 23205031066);
pembimbing Dr. Phil. Mu'ammar Zayn Qadafy, M.Hum.; perpustakaan UIN Sunan
Kalijaga Yogyakarta (layanan digilib, record eprint 73241). Opsi: minta
salinan berkas `/2/` atau akses BAB IV (hlm. 63–86) — atau ajukan via ILL
PTIQ bila digilib tidak membuka akses. Rekomendasi dossier tetap: kedua skema
cincin (AyahGuide pivot D 25–28 vs UIN pivot D 29–40) sebagai varian DRAF
bersaing sampai BAB IV terbaca.

---

## Butir 6 — QS 96: BAB GORGIAS 2012 DIBACA PENUH (ResearchGate) — payload + draf §9A siap; status TETAP DRAF, butuh putusan pengguna

**Sumber:** Michel Cuypers, "L'analyse rhétorique face à la critique
historique de J. Wansbrough et de G. Lüling", dalam *The Coming of the
Comforter: When, Where, and to Whom? Studies on the Rise of Islam and Various
Other Topics in Memory of John Wansbrough*, ed. Carlos A. Segovia & Basil
Lourié, Gorgias Press, 2012. **Dibaca penuh** via ResearchGate, baris
0–458, 458–961, 961–1432, 1432–1855, 1856–2128 (2128 baris; halaman
ResearchGate di-crawl 2026-12-02 01:55 UTC).

**Koreksi paginasi (penting):** bab = **hlm. 343–370** (sesuai Daftar Isi buku);
§1 hlm. 344; §2 analisis QS 96 hlm. 348–362; §3 hlm. 363–365; kesimpulan
hlm. 366–369. Jadi sitasi "hlm. 348–370" (almuslih) adalah rentang bagian
analisis, bukan seluruh bab; sitasi IDEO "hlm. 371–398" tampak SALAH.
Sitasi yang benar untuk model QS 96: **hlm. 343–370 (analisis 348–362)**.

**Klaim model `alaqCuypers` yang terverifikasi dari primer:**
- Tripartisi 1–5 / 6–8 / 9–19: "L'analyse rhétorique confirme cette
  tripartition" (hlm. 350).
- Catatan kaki 18: di AI 34 (2000) hlm. 116–22 Cuypers mengikuti bipartisi
  klasik, kini meninggalkannya demi tripartisi.
- Bagian 1 (1–5) paralel ABC//A′B′C′; *iqra'* = "invoque/appelle" (seruan
  berdoa, bukan perintah membaca) dengan paralel Mazmur 95.
- Bagian pusat 6–8 satu segmen trimembre AA′B; pengulangan *inna* (ay. 6, 8);
  ay. 7 "se voit dans l'aisance" sebagai poros lokal ("Le verbe « voir »
  figure au centre (7)").
- Bagian 3 (9–19) tiga morceaux 9–13 / 14 / 15–19 secara konsentris; morceau
  pusat ay. 14 (satu anggota, pertanyaan di pusat, berperan sebagai pivot);
  "L'ensemble de la sourate" (hlm. 359) dengan tabel penuh.
- Korespondensi *lam ya'lam* ay. 5 ↔ ay. 14 (hukum keempat Lund);
  paronomasia *iqra'*/*iqtarib*; pusat (6–8) menghubungkan kedua bagian lain
  ("Le centre (6–8) relie les deux autres parties…", hlm. 361–362).
- Catatan kaki 33 mengutip pusat QS 85 ay. 10–11 (bonus: Cuypers sendiri
  merujuk pusat QS 85).
- §3 + kesimpulan (hlm. 363–369): surah adalah undangan berdoa + kutukan
  atas yang menghalangi salat, dengan ancaman eskhatologis; tafsir
  tradisional atas ay. 1 (vokasi kenabian) dinilai proyeksi alegoris.

**Koroborasi dari AI 34 (2000), dibaca langsung (lihat butir 7):** §7
"La sourate 96, «l'Adhérence»" — "on les considérera comme deux parties du
passage formé par la sourate" (1–5 / 6–19); Bagian 2 (6–19) sudah konsentris
AB/X/B′A′ dengan **ay. 14 sebagai anggota pusat** ("7.2.3. Le membre central
(14)… il est ainsi parfaitement mis en valeur… Ce membre joue bien le rôle
de pivot"). Jadi perubahan 2000 → 2012 tepat seperti catatan kaki 18:
bipartisi → tripartisi (6–8 dipromosikan menjadi bagian pusat tersendiri);
ay. 14 sudah poros di 2000. Morceau 6–8 di 2000 berbentuk "aba'", di 2012
"AA′B" — pergeseran label kecil, dicatat.

**Caveat provenans:** pengunggah ResearchGate belum terverifikasi; PDF
ber-watermark "Unauthenticated Download Date 12/9/19" (PDF De Gruyter/Gorgias).
Isi teks konsisten penuh dengan sitasi sekunder yang sudah dikenal (Zellentin
2021 Bab 3; Asnawi 2021) — tidak ada anomali isi yang ditemukan.

**Status & rekomendasi (SATU):** kedua varian QS 96 (`alaqAsnawi` +
`alaqCuypers`) **tetap DRAF** — P-02 (§9A butir 40) menetapkan keduanya DRAF,
dan skema ini diperselisihkan Zellentin + Asnawi. **Rekomendasi: pengguna
memutuskan kenaikan ATRIBUSI `alaqCuypers` ke TERVALIDASI (mapStatus
validated, skema tetap DRAF)** — sumber primernya kini dibaca penuh
(Gorgias 2012, hlm. 343–370), mengikuti logika umum lab bahwa TERVALIDASI
berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema;
dissent Zellentin ("does not ultimately convince") + Asnawi tetap dicatat di
modelNote. **Payload:** ubah `mapStatus` `alaqCuypers` DRAF → validated +
tambahkan sitasi Gorgias 2012 hlm. 343–370 (analisis 348–362) + catatan
provenans RG + catatan dissent; segmen/pusat/isi TIDAK berubah. Terapkan
hanya setelah putusan pengguna, lewat agen yang punya akses artifact.
Dossier `validasi-menyeluruh-riset-qs96.md` §7 (blok JS usulan B) sudah memuat
teks blok; sitasi di dossier itu perlu dikoreksi ke 343–370 (analisis
348–362) pada putaran berikut.

---

## Butir 7 — Cuypers AI 35/37/34: TIGA DARI LIMA GRATIS PENUH DI IFAO; DUA KE ILL

### Gratis penuh, dibaca dari situs penerbit (IFAO)

**AI 35 (2001) QS 85–90 — GRATIS, teks penuh IFAO:**
`http://www.ifao.egnet.net/anisl/35/3` (7337 baris; dibaca 0–406).
Terverifikasi QS 85: "trois parties, structure concentrique A / x / A':
1-9 / 10-11 / 12-22" — pusat 10–11. (Pusat Cuypers 10–11 QS 85 sudah
TERVALIDASI dari primer IFAO menurut `validasi-draft-cuypers-lapisan.md`.)
Juga tersedia di Persée (`persee.fr/issue/anisl_0570-1716_2001_num_35_1`).

**AI 37 (2003) QS 81–84 — GRATIS, teks penuh IFAO:**
`https://www.ifao.egnet.net/anisl/037/05` (4336 baris; dibaca 0–433).
Terverifikasi QS 81: dua kesatuan 1–14 / 15–29, dipotong tiga bagian
1–14 / 15–18 / 19–29 dengan rangkaian sumpah 15–18 sebagai pusat retoris.
Catatan kaki artikel ini mengonfirmasi sitasi seri: AI 33 (1999) hlm. 31–62;
AI 34 (2000) hlm. 95–138; AI 35 (2001) hlm. 27–99.

**AI 34 (2000) QS 92–98 — GRATIS, teks penuh IFAO:**
`https://www.ifao.egnet.net/anisl/034/06` (4055 baris; dibaca 0–464 dan
1939–2365). Katalog IFAO: "Les articles de ce volume sont accessibles
gratuitement au format PDF". Terverifikasi QS 92: pendahuluan 1–4, dua bagian
5–11 / 14–21 secara konsentris mengitari segmen pusat 12–13 ("L'analyse
structurelle aboutit à un résultat assez différent: à un morceau
d'introduction (1-4), font suite deux parties (5-11 / 14-21), disposées en
concentrisme autour d'un segment central (12-13)"; §1.4 "Le centre (12-19)"
— angka "(12-19)" pada judul §1.4 tampak salah ketik/OCR, isi § menegaskan
pusat = 12–13, dan tabel hlm. 97 menempatkan 12–13 di tengah antara C (11)
dan C′ (14)). Terverifikasi QS 96 §7 (lihat butir 6 di atas).
**Koreksi sitasi:** kutip sebagai AnIsl 34 (2000), hlm. 95–138 (footer
artikel + catatan kaki Cuypers sendiri); "AnIsl 34 (2001)" di header situs
IFAO adalah tahun terbit katalog; angka "95–128" di satu sumber Academia
adalah salah.

**Persée:** halaman penulis Cuypers (`persee.fr/authority/1570018`) mencatat
4 kontribusi 1999–2003 (AI 33, 34, 35, 37). IFAO juga menghosting AI 33
(QS 99–104) dengan pola URL yang sama — tidak dibuka sesi ini (di luar
cakupan butir; tersedia via rute yang sama).

### Tidak ditemukan gratis → ILL (butir 10–11 di daftar ILL)

**MIDÉO 23 (1997) QS 105–114 — TIDAK DITEMUKAN GRATIS.** Tidak ada koleksi
MIDEO di Persée; OpenEdition MIDEO online sejak ~2016 (vol. 23 tahun 1997
tidak ada di sana); hanya sitasi bibliografi yang ditemukan. Sitasi: Cuypers,
"Structures rhétoriques des sourates 105 à 114", *MIDÉO* 23 (1997): 157–196.
→ ILL butir 10.

**AI 25–26 (2004) QS 112 — TIDAK DITEMUKAN PDF GRATIS.** "Une lecture
rhétorique et intertextuelle de la sourate al-Ikhlas", *MIDEO* 25–26 (2004),
hlm. 141–175. **Koreksi sitasi:** ini MIDEO 25–26, bukan "Annales
islamologiques (MIDÉO)" seperti tertulis di dossier lama. Artikel ini
dirujuk Cuypers sendiri di Gorgias 2012 catatan kaki 43 (hlm. 160–70) —
keberadaan + paginasi terkonfirmasi dari primer. → ILL butir 11.

**Bonus (di luar cakupan, dicatat untuk tindak lanjut):** StRBS 29b — Cuypers
dkk., "La rhétorique sémitique dans le Coran et dans un papyrus
pharaonique", *Retorica Biblica e Semitica* 29b (ISHR 2009) — GRATIS di
retoricabiblicaesemitica.org, memuat analisis QS 114 dan QS 101. Relevan
untuk inventaris-C §23 (QS 113–114).

**Status & rekomendasi (SATU):** tidak ada kenaikan status yang diterapkan
sesi ini (tugas butir 7 tidak memberi wewenang kenaikan; verifikasi per-surah
penuh adalah pekerjaan dossier lanjutan). **Rekomendasi: pengguna memutuskan
kenaikan ATRIBUSI QS 92 ke TERVALIDASI (primer IFAO dibaca penuh, verifikasi
di atas — cerminkan preseden QS 85)**; QS 81/85 tingkat-atas sudah cocok
dengan klaim live yang tercatat; QS 86–90 / 82–84 / 93–98 tetap DRAF sampai
verifikasi per-surah selesai. Payload QS 92 disiapkan dari kutipan §1.2–1.4
di atas bila putusan disetujui.

---

## Butir 14 — Sapu ulang daftar ILL (2026-12-02): TIDAK ADA BUTIR YANG GUGUR; DUA BUTIR BARU DITAMBAH

`daftar-ill-ptiq.md` diperbarui sesi ini (sapu ulang + butir 10–11).
**Rumusan "Tujuan" dipertahankan sesuai koreksi pengguna** (lihat kepala
berkas ini); grep verifikasi: baris "Tujuan" benar, nol "tesis".

| Butir ILL | Hasil sapu ulang 2026-12-02 | Status |
|---|---|---|
| 1. Banquet Bab 5 + 13 | Tidak dicek ulang (tidak ada rute gratis baru yang dicari sesi ini; status PARSIAL almuslih tetap) | Tetap ILL |
| 2. Apocalypse QS 91 | Ebook **JSTOR terkonfirmasi** lewat katalog USF (ISBN 9781948480994; Platform/Publisher: JSTOR / Lockwood Press; hak digital: pengguna tak terbatas, unduh per bab) — butuh **langganan institusi, BUKAN akses terbuka**; **nomor stabil JSTOR tidak ditemukan** (dua pencarian). PTIQ dapat menemukannya via ISBN/judul di JSTOR. Google Books pratinjau 80 hlm. cakupannya tetap tak terverifikasi. | Tetap ILL (catatan JSTOR ditambahkan) |
| 3. Divine Speech Bab 12 | Tidak dicek ulang sesi ini | Tetap ILL |
| 4. Ernst hlm. 163–166 | Tidak dicek ulang sesi ini | Tetap ILL |
| 5. Neuwirth Studien hlm. 269 | Tidak dicek ulang sesi ini | Tetap ILL |
| 6. Zahniser Bab 4 | **Tetap BUKAN OA** — terkonfirmasi ulang di Routledge, VitalSource, Kinokuniya, Google Books: "Chapters 3 and 6 … freely available as downloadable Open Access PDFs" — Bab 4 (hlm. 92–140) tidak termasuk. Almuslih menghosting PDF Bab 3 Zellentin (sudah OA). | Tetap ILL (catatan konfirmasi ditambahkan) |
| 7. Alhassen 2016 | **Tidak ada rute JSTOR gratis** yang ditemukan; laman EUP berbayar ("Get full access … purchase options"); EBSCO hanya metadata. Alternatif Bab 3 buku *Qur'anic Stories* (hlm. 40–74) terkonfirmasi isinya via resensi JQS 24(3). | Tetap ILL (catatan ditambahkan) |
| 8. Abdel Haleem 2008 | **Tidak ditemukan rekaman repositori SOAS** untuk artikel ini (pencarian mengembalikan materi terjemahan/umum, bukan artikel JQS 10(2)). | Tetap ILL (catatan ditambahkan) |
| 9. Archer disertasi 2014 | **Repositori Georgetown tidak ditemukan lewat pencarian** (hasil didominasi Routledge Companion + materi lain; afiliasi Archer kini Iowa State — garcher@iastate.edu, verifikasi dulu sebelum mengirim, sesuai catatan lama). | Tetap ILL (catatan ditambahkan) |
| **10. (BARU) Cuypers, MIDÉO 23 (1997), QS 105–114, hlm. 157–196** | Tidak ditemukan gratis (lihat butir 7) | **Ditambah ke ILL** |
| **11. (BARU) Cuypers, MIDEO 25–26 (2004), QS 112, hlm. 141–175** | Tidak ditemukan gratis (lihat butir 7) | **Ditambah ke ILL** |

Meneruskan daftar ke PTIQ tetap tugas pengguna — JANGAN kirim email.
Opsi email penulis di daftar diperluas: baris Cuypers kini mencakup artikel
MIDÉO 23 + MIDEO 25–26 sebagai yang dapat diminta.

---

## Butir 15 — Frames of Quran: MASIH "COMING SOON" — jadwal cek ulang Ramadan 2027 tetap

**Situs** `https://framesofquran.com/` (di-crawl 1 hari lalu; dibuka penuh
184 baris 2026-12-02 01:56 UTC): "Coming soon · join the waitlist";
"Every screen you just touched is being built now"; "releasing it before
Ramadan, insha'Allah"; penghitung Builders "0 builders"; "The app opens in
small groups, supporters first". Tidak ada nomor versi, tidak ada listing toko.
Detail baru: situs menyebut halaman "Found in the Text"; bahasa situs
termasuk Indonesia; aplikasi "in English and Arabic today".

**Instagram @frames.of.quran** (aktif; 660K pengikut): posting 2026-10-20 —
hitung mundur 111 hari ke Ramadan (8 Feb 2027), "66% of the wait is gone",
16 Jumat tersisa; mempromosikan aplikasi di framesofquran.com. Tidak ada
pengumuman rilis.

**Jadwal tidak berubah: cek ulang menjelang/awal Ramadan 2027 (est. 8 Feb 2027).**

---

## Daftar sumber (URL verbatim)

- QS 51 SRA 123dok (dibaca penuh 1447/1447 baris):
  https://123dok.com/document/q5mg5kww-coherence-surah-al-dzariyat-perspective-semitic-rhetoric.html
- QS 51 SRA OJS PDF (404 ×3 sebelumnya; percobaan ke-4 gagal fetch tanpa
  status HTTP — JANGAN diulangi):
  https://jurnal.arraniry.ac.id/index.php/almuashirah/article/download/16021/16021-47947-3-PB.pdf
- QS 51 Garuda (abstrak saja):
  https://garuda.kemdiktisaintek.go.id/author/view/1848761?jid=17825&jname=Jurnal Ilmiah Al-Mu'ashirah: Media Kajian Al-Qur'an dan Al-Hadits Multi Perspektif
- QS 51 Academia figure (hanya figure, bukan paper):
  https://www.academia.edu/figures/25416452/figure-6-regarding-the-sentences-content-verses-and-are
- QS 77 digilib landing:
  https://digilib.uin-suka.ac.id/id/eprint/73241/
- QS 77 berkas 1 (terbuka):
  https://digilib.uin-suka.ac.id/id/eprint/73241/1/23205031066_BAB-I_IV-atau-V_DAFTAR-PUSTAKA.pdf
- QS 77 berkas 2 (HTTP 401 — JANGAN dibuka lagi lewat tool apa pun):
  https://digilib.uin-suka.ac.id/id/eprint/73241/2/23205031066_BAB-II_sampai_SEBELUM-BAB-TERAKHIR.pdf
- QS 77 ekspor DC (metadata, dua berkas):
  https://digilib.uin-suka.ac.id/cgi/export/eprint/73241/EndNote/digilib-eprint-73241.enw
- QS 96 Gorgias ResearchGate (dibaca penuh 2128/2128 baris):
  http://researchgate.net/publication/337834554_L'analyse_rhetorique_face_a_la_critique_historique_de_J_Wansbrough_et_de_G_Luling
- QS 96 Daftar Isi buku (paginasi bab 343–370):
  http://noahbickart.fastmail.fm.user.fm/Academic%20Papers/_John%20Wansbrough/_The%20Coming%20of%20the%20Comforter%3A%20When%2C%20Where%2C%20and%20to%20Whom%3F/02_10.31826_9781463234812-toc.pdf
- IFAO AI 35 (QS 85–90, gratis penuh):
  http://www.ifao.egnet.net/anisl/35/3
- IFAO AI 37 (QS 81–84, gratis penuh):
  https://www.ifao.egnet.net/anisl/037/05
- IFAO AI 34 (QS 92–98, gratis penuh):
  https://www.ifao.egnet.net/anisl/034/06
- Persée penulis Cuypers:
  https://www.persee.fr/authority/1570018
- Persée AnIsl 35:
  https://www.persee.fr/issue/anisl_0570-1716_2001_num_35_1
- IDEO Cuypers:
  https://ideo-cairo.org/en/ideos-member/michel-cuypers/
- Almuslih studies-by-sura:
  https://almuslih.org/studies-by-quranic-sura/
- Almuslih PDF Bab 3 Zellentin (OA):
  https://almuslih.org/wp-content/uploads/2024/10/Zellentin-H-Beyond-ring-composition.pdf
- Apocalypse JSTOR via katalog USF (langganan institusi):
  http://ebplus.lib.usf.edu/faculty/viewbook.php?isbn=9781948480994&held=0&platform=JSTOR&publisher=Lockwood+Press
- Alhassen 2016 EUP (berbayar):
  https://www.euppublishing.com/doi/10.3366/jqs.2016.0223
- Alhassen 2016 EBSCO (metadata):
  https://openurl.ebsco.com/contentitem/doi%3A10.3366%252Fjqs.2016.0223?sid=ebsco:ocu:record&id=ebsco:doi:10.3366%2Fjqs.2016.0223&bquery=DE%20%22BARTHES,%20Roland,%201915-1980%22&page=1&link_origin=&searchDescription=BARTHES,%20Roland,%201915-1980
- Structural Dividers Routledge (Bab 3 & 6 OA saja):
  https://www.routledge.com/Structural-Dividers-in-the-Quran/Klar/p/book/9780367537371
- Frames of Quran:
  https://framesofquran.com/
- Frames of Quran Instagram (posting 2026-10-20):
  https://www.instagram.com/reel/DetdycOzD18/
- Heavenly Order Substack (Frames of Quran disebut):
  https://heavenlyorder.substack.com/p/new-way-to-visualize-quran-structures

---

## Yang masih terbuka / diserahkan ke agen induk

1. **QS 51:** terapkan payload §(i)/(ii) di atas lewat `artifact.edit`
   (tidak tersedia di subagent ini); lalu perbarui §9A butir 70 menjadi
   DITERAPKAN + verifikasi (`node --check` lolos; Arab byte-identik Tanzil).
2. **QS 96:** putusan pengguna atas kenaikan atribusi `alaqCuypers` →
   TERVALIDASI (skema tetap DRAF); bila disetujui, terapkan payload butir 6.
3. **Butir 7:** putusan pengguna atas kenaikan atribusi QS 92 → TERVALIDASI
   (primer IFAO); verifikasi per-surah QS 86–90 / 82–84 / 93–98 sebagai
   pekerjaan dossier lanjutan (tetap DRAF sampai saat itu).
4. **QS 77:** rute kontak penulis/pembimbing/perpustakaan UIN Suka (pengguna
   yang menghubungi; agen JANGAN kirim email).
5. **ILL:** meneruskan daftar yang diperbarui ke PTIQ adalah tugas pengguna.
6. **Frames:** cek ulang menjelang/awal Ramadan 2027 (est. 8 Feb 2027).
