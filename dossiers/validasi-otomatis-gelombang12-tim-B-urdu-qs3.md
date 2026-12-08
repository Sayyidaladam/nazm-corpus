# Validasi Otomatis Gelombang 12 — Tim B: QS 3 Ali 'Imran lewat Urdu Vol. 2 (2026-12-08)

**Tugas:** proposal-only (riset). Tidak ada perubahan pada prototipe, standar-korpus.md, atau GitHub.
**Baseline:** hero 204 model (139 hijau, 2 SEBAGIAN, 63 DRAF), L1 42 pasangan eksplisit + 7 suplemen Islahi.
**Pertanyaan yang harus dijawab:** apakah muqaddamah (tamhid) Urdu QS 3 memuat rentang ayat bernomor (angka Urdu/Arab) atau juga prosa tanpa nomor seperti edisi Inggris?

## Ringkasan eksekutif

**Jawaban: muqaddamah Urdu QS 3 JUGA prosa tanpa nomor — sama seperti edisi Inggris.**

Rute (a) Rekhta dan (b) pembaca amin-ahsan-islahi.org tetap gagal-baca lewat fetch teks (paywall/kuota; pembaca JS), dan rute (c) ghamidi.tv tetap tidak ditemukan URL-nya. Namun rute **(d) — OCR primer archive.org item `tadabbur-e-quran`, berkas `tadabbur-e-quran-vol-2_djvu.txt` — TERBACA** dan menjawab pertanyaan itu secara langsung. Rute ini tidak ada dalam brief, tetapi memakai metode yang sama persis dengan preseden §9A 232 (tamhid Urdu QS 29 dibaca dari OCR primer item yang sama, `tadabbur-e-quran-vol-6_djvu.txt`).

Temuan dari OCR primer Vol. 2 (Faran Foundation 2009, 633 hlm. — jilid yang sama dengan pembaca rute (b)):

- Tamhid QS 3 terletak di awal jilid, baris OCR 55–264: sub-bagian (الف) tentang `عمود` (amud/tema sentral) lalu sub-bagian (ب) (baris 208), diikuti prosa penutup tamhid (baris 241–258), lalu teks Arab 3:1–4 + terjemahan Urdu (baris 265–292), lalu tafsir Bagian 1 (baris ±293, "١۔ الف لام میم کی وضاحت").
- **Tidak ada satu pun rentang ayat bernomor di seluruh tamhid.** Tidak ada deret butir bernomor `(۱) … (۱۴-۴۰)` seperti pada bagian (ب) "سورۃ کے مطالب کا تجزیہ" QS 29; tidak ada kata `حصہ`/`حصے`, `آیت`/`آیات`, atau pola `X تا Y` di dalam tamhid (grep §2.3 — hanya 2 fragmen positif-palsu).
- Prosa penutup tamhid (±18 baris, baris 241–258) adalah prosa kontinu tepat sebelum teks Arab ayat 1 — konsisten dengan "Analysis of Meanings" Inggris yang dibaca penuh Gelombang 10 §2 ("two large sections" tanpa satu pun nomor ayat).

**Konsekuensi: tidak ada draf model `aliImranIslahi`. QS 3 tetap TERBLOKIR** — kini bukan lagi sekadar "tidak ada rute yang terbaca", melainkan **terblokir dengan bukti positif**: naskah Urdu sumbernya sendiri tidak memuat pembagian bernomor; kedua penerjemah Inggris (Saleem dan Kayani) tidak menghilangkan apa pun. Draf butir §9A 235 ada di §4 (label: **TERBLOKIR — tetap**).

**Tidak berubah:** hero 204, hijau 139, DRAF 63, SEBAGIAN 2, L1 42. Tidak ada model, tombol, atau pasangan yang diusulkan.

## §1. Rute yang dicoba + hasil masing-masing

| # | Rute | Hasil ronde ini |
|---|---|---|
| (a) | Rekhta — *Tadabbur-e-Quran Volume-002* (Urdu), `https://www.rekhta.org/ebooks/tadabbur-e-quran-volume-002-ameen-ahsan-islahi-ebooks` | **Gagal-baca (paywall/kuota).** Fetch teks 2026-12-08 mengembalikan 67 baris: info buku (AUTHOR Ameen Ahsan Islahi, YEAR 1983, CONTRIBUTOR Saulat Public Library Rampur, PUBLISHER Faran Foundation Lahore) + *"You have exhausted 5 free content pages per year. Register and enjoy UNLIMITED access…"* + *"Please enter the code to continue."* Tanpa isi e-book, tanpa daftar isi. Sama dengan temuan Gelombang 11 (dulu: bio penulis 26 baris); kini pesan kuota tampil eksplisit. |
| (b) | amin-ahsan-islahi.org — pembaca Urdu Vol. 2, `https://amin-ahsan-islahi.org/read/tadabbur-e-quran-vol-2/` (633 hlm.) | **Gagal-baca (pembaca JS).** Fetch teks hanya 8 baris: judul *"Tadabbur e Quran Vol. 2 (تدبر قرآن)"*, *"Urdu Books · PDF"*, *"1 / …"*, *"Loading the scan…"*. Tidak ada isi yang terbaca. Sama persis dengan Gelombang 11. |
| (c) | ghamidi.tv — Tadabbur Urdu Vol. 2 | **URL BELUM ditemukan.** Dua pencarian bertarget ronde ini (`"ghamidi.tv/books/tadabbur-e-quran-vol-2"` persis; `ghamidi.tv books tadabbur-e-quran vol 2 Islahi`) tidak mengembalikan satu pun tautan ghamidi.tv untuk Vol. 2. Yang kembali: Rekhta, Scribd ("Tadabbur 002 Surah Al Baqarah Part 1"), Wikipedia, AbeBooks/Ubuy (Kayani Vol. 2 komersial — tidak dibeli, sesuai larangan). Yang dikenal tetap hanya Vol. 4 (`…/tadabbur-e-quran-vol-4-132`) dan Vol. 7 (`…/tadabbur-e-quran-vol-7-136`). Tidak ada URL yang ditebak. |
| (d) | **archive.org — item `tadabbur-e-quran`, `tadabbur-e-quran-vol-2_djvu.txt` (RUTE BARU ronde ini)** | **TERBACA.** Metadata item (dibaca langsung 2026-12-08): `tadabbur-e-quran-vol-2.pdf` original, 148.284.956 byte, md5 `0404c49c62012c0ac67937234fc4e4ee`, `tadabbur-e-quran-vol-2_jp2.zip` filecount **633** (cocok dengan "633 hlm." rute (b) — edisi/jilid yang sama); `tadabbur-e-quran-vol-2_djvu.txt` 1.475.613 byte, md5 `6606b1721aee4fcfa38b69ab6ac1522f`, OCR Tesseract 5.3.0 `lang-urd`, script terdeteksi Arab (conf. 0,9565), bahasa `ur` (conf. 1,0000). Berkas diunduh ke `/tmp/tadabbur-vol2-djvu.txt` dan md5-nya **cocok persis** dengan metadata — berkas terverifikasi. Seluruh tamhid QS 3 dibaca dari OCR ini (§2). |

Catatan rute (d): berkas PDF Vol. 2 Inggris lokal (`hidden_files/islahi-pdfs/_vol_2_sura_03_through_05.pdf`, md5 `bd3d772bdaded8197e2eddde2ef758f9`, 130.238.641 byte) dicoba `pdftotext -f 1 -l 12` ronde ini dan menghasilkan hanya form-feed — berkas pindaian tanpa lapis teks, konsisten dengan pembacaan visual Gelombang 10. Analisis Inggris tidak dibaca ulang penuh ronde ini; temuan Gelombang 10 §2 ("two large sections", PDF hlm. 7–8) dipakai sebagai yang sudah tercatat.

## §2. Bukti persis — tamhid Urdu QS 3 dari OCR primer

### §2.1 Batas-batas tamhid (baris berkas lokal `/tmp/tadabbur-vol2-djvu.txt`, 25.150 baris)

| Bagian | Baris OCR | Isi |
|---|---|---|
| Halaman judul + kolofon | 1–54 | *"تفسیر سورۃ آل عمران ۔٣"* (baris ±64 dalam penomoran browser; baris lokal ±44: *"اشاعت 4 دسمبر 2009ء"* — cetakan Faran Foundation, Desember 2009). |
| Tamhid QS 3 | **55–264** | Prosa pendahuluan (§2.2). |
| Teks Arab 3:1–4 + terjemahan Urdu | 265–292 | Teks Arab (Uthmani, OCR rusak) lalu *"شروع خداے ریمان دی کے نام سے"* (baris 290) = terjemahan Basmalah, diikuti terjemahan 3:1–4. |
| Tafsir Bagian 1 | ±293 dst. | *"١۔ الفا کی من اورآا تک وضاحت"* = Bagian 1: penjelasan Alif Lam Mim (padanan "Section I: Verses (1-6)" Inggris). **Judul bagian tafsir — BUKAN partisi Analysis; tidak dipakai untuk menurunkan rentang.** |

### §2.2 Struktur tamhid (kutipan verbatim OCR — garbled, dikutip apa adanya)

- **Sub-bagian (الف), baris 55:** *"1 وکا عمود اوران مور و ےتحان"* — terbaca sebagai "(الف) سورہ کا عمود اور اس کے مضامین …" (`عمود` = tema sentral/tiang surah). Prosa (الف) berlanjut baris 55–205: tema sentral, hubungan dengan Surah al-Baqarah, ciri khas surah.
- **Sub-bagian (ب), baris 208:** *"ب۔ دورلی سررتول 1 تق ماغیرے ۶ہ"* (garbled; hanya penanda "ب۔" yang jelas). Prosa sesudahnya (baris 211–258) membahas kedua surah (Baqarah dan Ali 'Imran) dan isi surah — **prosa kontinu, tanpa butir bernomor**.
- **Prosa penutup tamhid, baris 241–258** (tepat sebelum teks Arab ayat 1), kutipan verbatim:
  > *"ح اورهہ کے مطاا ب۲ تس یہ / کک من کیا ےا س امن سد سک وضو ؛ ا سکےاطاہ ری ظا دسا سوہ کے / ساق راس کےیتعل سے بے ما می نہیں ا کک ارد ی نام درد سکےئقاتف اجزکیگا / انام ے ات یھھاہنہیں۔ / … / اس پہارے کرس ماک سکےف؛ ر لاح تفم ےارنضفا نک / یی ت تسد اڈ میں پ ری سورہکادر بیج ابا تبغر راہ"*
  
  Baris-baris ini terlalu rusak untuk diterjemahkan kata demi kata — **dilaporkan sebagai garbled, bukan dibaca sebagai kalimat**. Yang dapat dipastikan dari bentuknya: prosa kontinu ±18 baris, tanpa angka rentang yang legibel. Ini konsisten dengan "Analysis of Meanings" Inggris (prosa "two large sections").

### §2.3 Uji sapu (grep) atas tamhid, baris 55–264

Perintah aman-exit-code (`grep … || true`; nilai dari output, bukan exit code):

- `grep "حص|دو |دونوں|تا |آیت|آیات"` pada baris 55–264 → **hanya 2 baris**, keduanya fragmen positif-palsu di dalam kata lain (baris 150 dan 186 lokal-relatif). **Nol kemunculan `حصہ`/`حصے`, nol `آیت`/`آیات`, nol pola `X تا Y`.**
- `grep -c "تجزی"` pada seluruh berkas Vol. 2 → **0**. Kalibrasi penting: pada berkas Vol. 6 (`tadabbur-e-quran-vol-6_djvu.txt`, md5 `9c1ef2601cf561ece019b894f6f56a6d`) hasilnya juga **0**, padahal bagian (ب) "سورۃ کے مطالب کا تجزیہ" QS 29 **terbukti ada** di sana (§2.4). Jadi hitungan 0 untuk kata `تجزی` saja tidak membuktikan apa pun — Tesseract secara sistematis merusak kata itu — dan kesimpulan ronde ini **tidak** bersandar pada hitungan itu.
- `grep -n "عمران|آل عمران"` pada Vol. 2 → hanya baris 4433 (jauh di dalam tafsir, sekitar ayat 33) — judul surah tidak muncul sebagai kepala bagian di dalam tamhid (kepala tamhid memakai ejaan rusak *"الع مین"* / *"ا ھن"*).

### §2.4 Kontrol positif — QS 29 membuktikan rentang bernomor AKAN tampak dalam OCR yang sama

Tamhid QS 29 dalam OCR Vol. 6 (baris 134–198; terjemahan dimulai baris 199) memuat bagian (ب) yang terbaca:

> *"ب ۔مودو کے طال بکاتجزہ"* [= (ب) سورۃ کے مطالب کا تجزیہ] diikuti butir-butir bernomor dengan rentang dalam kurung, mis. *"(۔-۲)"* [= (۷–۱۳)], *"(م۱۔ ۰م )"* [= (۱۴–۴۰)], *"(۵۔ھ ۵)"* [= (۵۳–۵۵)] — persis 8 rentang varian B §9A 232 (1–6, 7–13, 14–40, 41–45, 46–52, 53–55, 56–60, 61–69).

Kontrol ini menunjukkan: **bila tamhid QS 3 memuat rentang bernomor, deret penanda `(n–m)` semacam itu akan tampak dalam OCR Vol. 2 — dan tidak ada satu pun yang tampak di baris 55–264.** Bukti ini bersifat struktural (bentuk deret), bukan bersandar pada satu kata kunci yang rawan OCR.

### §2.5 Tanzil (untuk konteks — tidak ada ubin yang dapat diverifikasi)

QS 3 = **200 ayat** menurut Tanzil lokal: `grep -c "^3|" hidden_files/tanzil/quran-uthmani-txt2.txt` = **200**; `3|1|` ada (baris 294 berkas), `3|200|` ada (baris 493 berkas). Kontrol: `grep -c "^2|"` = 286. Karena **tidak ada rentang** yang ditemukan, **tidak ada verifikasi ubin yang dapat dilakukan** — dan tidak dilakukan (tidak ada rentang yang diada-adakan).

## §3. Penilaian

1. **Pertanyaan terjawab — prosa tanpa nomor.** Muqaddamah Urdu QS 3 tidak memuat rentang ayat bernomor. Ia adalah prosa pendahuluan (tema sentral, hubungan dengan al-Baqarah, isi surah) yang sama substansinya dengan "Analysis of Meanings" Inggris yang sudah dibaca penuh (Gelombang 10 §2). Dua saksi independen kini konvergen: (i) Inggris dibaca penuh — prosa "two large sections", nol nomor ayat; (ii) Urdu dibaca dari OCR primer — tamhid prosa, nol rentang bernomor.
2. **Bukan DRAF model.** Tidak ada rentang yang dapat disalin verbatim, sehingga tidak ada draf `aliImranIslahi` (sekuensial, pivotIndex -1) yang dapat disiapkan. Menurunkan rentang dari judul bagian tafsir (Section I: 1–6 dst.) tetap dilarang dan tidak dilakukan — itu judul bagian tafsir, bukan partisi Analysis.
3. **Status: TERBLOKIR — tetap, dengan mutu bukti naik.** Gelombang 11: terblokir karena "tidak satu pun rute Urdu yang dapat dibaca teksnya". Gelombang 12: satu rute Urdu **dapat** dibaca (OCR primer archive.org) dan isinya **tidak bernomor**. Blokir kini bersifat substantif (naskah sumber tidak memuat pembagian), bukan lagi sekadar keterbatasan akses. Satu-satunya jalan yang tersisa adalah verifikasi visual halaman cetak tamhid (live browser / BookReader) sebagai penguat — bukan prasyarat — karena OCR nastaliq memang rusak berat (§3.4).
4. **Caveat kejujuran (wajib dicatat).**
   - OCR Tesseract atas nastaliq Urdu rusak berat: sebagian besar baris tamhid tidak dapat diterjemahkan kata demi kata; judul sub-bagian (ب) baris 208 hanya penanda "ب۔"-nya yang jelas, sisa judulnya garbled dan **tidak** ditafsirkan di sini.
   - Bukti "tidak ada rentang" adalah bukti struktural + sapu grep atas OCR, diperkuat kontrol QS 29 dan konvergensi dengan edisi Inggris. Secara logis masih mungkin satu untai angka pendek tersembunyi di dalam baris yang sangat rusak — tetapi tidak ada satu pun penanda rentang yang lolos di seluruh tamhid, padahal penanda semacam itu lolos dengan jelas pada QS 29 dalam OCR yang sama rusaknya.
   - Edisi yang dibaca: Faran Foundation 2009 (cetakan ulang dari edisi 1983 yang sama dengan Rekhta). Kemungkinan teoretis bahwa cetakan Urdu lain (mis. Taj Company 2001, tercatat di CiNii — Gelombang 11 §2.2(g)) memuat pembagian bernomor yang tidak ada di cetakan ini dinilai sangat kecil dan tidak terverifikasi; bukan dasar untuk membuka kembali tanpa bukti.
   - Kayani Vol. 2 (IBT 2018, komersial) tidak dibeli/diunduh — sesuai larangan — dan tidak dapat menciptakan pembagian yang tidak ada dalam naskah Urdu (penalaran Gelombang 11 §2.1, dipertahankan).
5. **Yang TIDAK dilakukan (sesuai larangan brief):** tidak ada edit prototipe/standar, push GitHub, email, Agent37/OpenClaw, Gemini, ILL/PTIQ, portal geometryqu, main chat, pembelian/langganan; tidak ada OCR ~190 hlm. tafsir QS 3; tidak ada penyalinan teks Arab dari AlQuranCloud/Quran.com (satu-satunya teks Arab yang dikutip di sini adalah dari Tanzil lokal, §2.5 — dan itu pun hanya nomor baris, bukan ayat).

## §4. Draf butir §9A 235 (untuk persetujuan pengguna; format §9A 231–233)

**235. QS 3 Ali 'Imran — Islahi — TERBLOKIR (tetap), kini dengan bukti positif dari naskah Urdu (DIUSULKAN Gelombang 12 Tim B; menunggu putusan pengguna).** Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-e-Quran*, edisi Urdu Vol. 2 (Faran Foundation, Lahore, cetakan Desember 2009 — halaman judul OCR: *"اشاعت 4 دسمبر 2009ء"*; edisi yang sama dengan pembaca amin-ahsan-islahi.org 633 hlm.) — tamhid QS 3, dibaca 2026-12-08 dari OCR primer archive.org item `tadabbur-e-quran`, berkas `tadabbur-e-quran-vol-2_djvu.txt` (1.475.613 byte, md5 `6606b1721aee4fcfa38b69ab6ac1522f`, Tesseract 5.3.0 `lang-urd`; md5 unduhan terverifikasi cocok dengan metadata item; berkas PDF sumber `tadabbur-e-quran-vol-2.pdf` 148.284.956 byte, md5 `0404c49c62012c0ac67937234fc4e4ee`, jp2 filecount 633). Tamhid menempati baris OCR 55–264: sub-bagian (الف) tentang `عمود` (baris 55: *"1 وکا عمود اوران مور و ےتحان"*), sub-bagian (ب) (baris 208: *"ب۔ دورلی سررتول 1 تق ماغیرے ۶ہ"* — hanya penanda "ب۔" yang jelas, sisa judul garbled), prosa penutup baris 241–258, lalu teks Arab 3:1–4 + terjemahan Urdu (baris 265–292) dan tafsir Bagian 1 (baris ±293: *"١۔ الفا کی من اورآا تک وضاحت"*). **Tidak ada rentang ayat bernomor di seluruh tamhid:** sapu grep baris 55–264 menghasilkan nol `حصہ`/`حصے`, nol `آیت`/`آیات`, nol pola `X تا Y` (hanya 2 fragmen positif-palsu); tidak ada deret butir bernomor `(n–m)` seperti pada bagian (ب) "سورۃ کے مطالب کا تجزیہ" QS 29. **Kontrol positif:** dalam OCR Vol. 6 yang sama rusaknya, bagian (ب) QS 29 terbaca jelas (*"ب ۔مودو کے طال بکاتجزہ"* + 8 rentang varian B §9A 232) — jadi ketiadaan deret semacam itu pada QS 3 adalah bukti, bukan artefak OCR. **Konvergensi Inggris:** "Analysis of Meanings" Vol. 2 Inggris (PDF hlm. 7–8, dibaca penuh Gelombang 10 §2) adalah prosa "two large sections" tanpa satu pun nomor ayat; tafsir dimulai hlm. 9 ("Section I: Verses (1-6)"). **Caveat:** OCR nastaliq rusak berat — judul (ب) dan prosa penutup tamhid tidak dapat diterjemahkan kata demi kata dan dikutip di sini sebagai garbled apa adanya; kemungkinan teoretis satu untai angka tersembunyi dalam baris yang sangat rusak tidak dapat disingkirkan mutlak, tetapi tidak ada satu pun penanda rentang yang lolos di seluruh tamhid. Verifikasi visual halaman cetak tamhid (live browser / BookReader) tetap disarankan sebagai penguat, bukan prasyarat putusan ini. **Tidak ada model `aliImranIslahi` yang diusulkan; tidak ada rentang yang disalin; tidak ada verifikasi ubin yang dapat dilakukan** (QS 3 = 200 ayat menurut Tanzil lokal, `grep -c "^3|"` = 200 — dicatat sebagai konteks saja). **Tidak berubah:** hero 204, hijau 139, DRAF 63, SEBAGIAN 2, L1 42; tidak ada model QS 3 sebelumnya yang berubah; tidak ada pasangan yang dipengaruhi. Rute yang tetap gagal-baca ronde ini: Rekhta Vol. 002 (paywall — *"You have exhausted 5 free content pages per year"*); pembaca amin-ahsan-islahi.org Vol. 2 (*"Loading the scan…"*); ghamidi.tv Vol. 2 (URL belum ditemukan setelah 2 pencarian bertarget — yang dikenal tetap Vol. 4 `…/tadabbur-e-quran-vol-4-132` dan Vol. 7 `…/tadabbur-e-quran-vol-7-136`).

## §5. Langkah browser-live yang masih dibutuhkan (bila pengguna menghendaki penguat)

Hanya sebagai penguat visual, **bukan prasyarat** putusan §9A 235:

1. **Rekhta Vol. 002** (`https://www.rekhta.org/ebooks/tadabbur-e-quran-volume-002-ameen-ahsan-islahi-ebooks`) — buka dengan live browser dalam keadaan login/kuota gratis masih tersedia (5 halaman/tahun; kuota fetch teks ronde ini sudah habis): buka halaman-halaman awal jilid (muqaddamah QS 3) dan cek apakah ada daftar butir bernomor atau hanya prosa. Yang harus dicek: ada/tidaknya angka rentang ayat (Urdu/Arab) di tamhid.
2. **amin-ahsan-islahi.org Vol. 2** (`https://amin-ahsan-islahi.org/read/tadabbur-e-quran-vol-2/`) — buka dengan live browser (pembaca JS): navigasi ke halaman-halaman awal (±hlm. 1–8 dari 633) dan baca tamhid secara visual; cek hal yang sama.
3. **archive.org BookReader** (item `tadabbur-e-quran`, `tadabbur-e-quran-vol-2.pdf`) — buka halaman pindaian awal jilid (±hlm. 3–8) dan baca tamhid secara visual sebagai pemeriksaan silang atas OCR; ini rute yang paling mungkin berhasil tanpa login/registrasi.
4. **ghamidi.tv Vol. 2** — URL masih harus ditemukan dahulu (pencarian teks tidak menemukannya ronde ini); bila ditemukan, buka dan cek tamhid dengan cara yang sama.

Tidak diperlukan lagi: pembelian Kayani Vol. 2 (tidak dapat menciptakan pembagian), OCR tafsir ±190 hlm., atau penurunan rentang dari judul bagian tafsir.

## §6. Metode, berkas, dan batas kejujuran

- **Dibaca langsung ronde ini:** halaman Rekhta Vol. 002 (fetch teks, 67 baris, 2026-12-08); pembaca amin-ahsan-islahi.org Vol. 2 (fetch teks, 8 baris); metadata archive.org item `tadabbur-e-quran` (208 baris JSON, dibaca langsung); `tadabbur-e-quran-vol-2_djvu.txt` (fetch teks browser + unduhan `/tmp` terverifikasi md5; tamhid baris 55–292 dibaca penuh, sisanya disapu grep); `tadabbur-e-quran-vol-6_djvu.txt` (kontrol QS 29, baris 53–198 + 195–320); laporan Gelombang 11 Tim C (`validasi-otomatis-gelombang11-tim-C-qs1-qs3.md` §2); butir §9A 231–233 di `standar-korpus.md` (format draf).
- **Sekunder / tidak diulang baca penuh:** Analisis Inggris QS 3 (Gelombang 10 §2, dikutip dari catatan Tim C); metadata Rekhta (YEAR 1983, Faran Foundation) dari hasil fetch/search.
- **Tidak terverifikasi ronde ini:** judul lengkap sub-bagian (ب) tamhid Urdu (garbled OCR); terjemahan kata demi kata prosa penutup tamhid (garbled OCR); URL ghamidi.tv Vol. 2 (tidak ditemukan — bukan bukti tidak ada).
- **Berkas kerja:** laporan ini (`hidden_files/validasi-otomatis-gelombang12-tim-B-urdu-qs3.md`); berkas OCR di `/tmp/tadabbur-vol2-djvu.txt` dan `/tmp/tadabbur-vol6-djvu.txt` (ephemeral; dapat diunduh ulang dari archive.org dengan md5 di §1(d)); `vol2en-p1-12.txt` di `/tmp` (hasil pdftotext kosong — PDF Inggris tanpa lapis teks).
- **Larangan dipatuhi:** tidak ada edit prototipe/standar, push, email, Agent37/OpenClaw, Gemini, ILL/PTIQ, portal, main chat, pembelian; tidak ada OCR tafsir; teks Arab hanya dari Tanzil lokal (§2.5, hanya hitungan baris).
