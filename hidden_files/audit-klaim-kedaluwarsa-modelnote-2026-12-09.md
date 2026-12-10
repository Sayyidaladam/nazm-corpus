# Audit Klaim Kedaluwarsa modelNote — Prototipe Geometri Al-Qur'an (204 model)

**Tanggal audit:** 9–10 Desember 2026 (pemeriksaan live 2026-12-10 ~03:46–04:22 UTC = 2026-12-09 19:46–20:22 PST)
**Sifat:** Riset saja. **Tidak ada** perubahan pada status model, standar, maupun prototipe.
**Cakupan:** Seluruh 204 model — 171 model diaudit teks penuh dari data dasar 2 Des 2026 + 33 model baru disapu pola + verifikasi live.
**Hero saat audit:** 204 model — 145 TERVALIDASI (50 `validated` + 95 `validatedAttr`), 2 SEBAGIAN, 57 DRAF.
**Referensi:** `standar-korpus.md` §9A (sampai butir 249); `hidden_files/perburuan-sumber-primer-50-draf-2026-12-09.md`; `hidden_files/dokumentasi-skema-ayahguide-34-71-68-2026-12-09.md`; `hidden_files/bacaan-ulang-asnawi-2018-qs75-2026-12-09.md`; `hidden_files/baca-ulang-alinejad-2020-qs34-batas-43-45-2026-12-09.md`; `hidden_files/bacaan-rozov-2022-105-106-2026-12-09.md`.

## Ringkasan eksekutif

- **(a) Perbaikan redaksi murni — 12 butir, semuanya terverifikasi live.** Teks lama kedaluwarsa karena putusan §9A yang lebih baru, sumber yang kini sudah dibaca, varian yang kini sudah dimasukkan, atau pembanding akademik yang kini sudah ada. Tidak satu pun mengubah makna validasi.
- **(b) Butuh putusan lab — 8 kelompok.** Termasuk satu keluarga "cetakan resmi" (13 model) yang ternyata **bukan** teks basi melainkan label provenance yang koheren — putusannya adalah soal makna "cetakan resmi", bukan soal memperbaiki teks.
- **Sudah diperbaiki live (bukan temuan baru):** sapuan Gelombang 14 (20 pembuka hijau), isian terjemahan Gelombang 10, kalimat tombol Gelombang 13, koreksi §9A 249 (qiyamahSRA, filQuraysh), validasi QS 106/71 — semuanya dikonfirmasi sudah benar di live dan **tidak** dilaporkan ulang sebagai temuan.
- **Dua koreksi yang dicatat dalam tugas, hasil pengecekan:** "(Cuypers, 2018, hlm. 114)" = **0 kemunculan** di seluruh 171 modelNote data dasar (kutipan salah itu hanya hidup di dossier, bukan di modelNote). Klaim "Cuypers MIDEO 2004 rejects QS 112 chiasmus" = **TERVERIFIKASI** dari teks artikel (baca-ulang 2026-12-09, salinan almuslih.org) — lihat §4; bukan lagi "belum terverifikasi".
- **Dua "tidak ditemukan" inspeksi terbukti salah:** V1 melaporkan `alaqCuypers` tidak ada di live; V3 membuktikan ada (blok RING_MODELS lengkap, teks byte-identik dengan data dasar). V2 melaporkan `sajdahIslahi` tidak ditemukan; V4 membuktikan ada (7 kemunculan, teks TERJEMAHAN byte-identik dengan data dasar). Pelajaran metode: pencarian berbasis offset tanpa grep melewatkan kunci — klaim ketidakadaan dari inspeksi semacam itu tidak boleh dipercaya tanpa silang-cek roster.

## Metode dan cakupan

1. **Data dasar:** `hidden_files/w9-apply-scratch/w9-RING_MODELS.js` (keadaan 2 Des 2026), 171 model, semuanya bermodelNote. Lima tim audit (satu per irisan alfabetis: 35/35/35/35/31 model) memeriksa teks penuh tiap modelNote ID/EN/AR terhadap §9A sampai 249, laporan perburuan sumber primer, dokumentasi AyahGuide, bacaan ulang QS 75, validasi QS 106, dan Rozov 2022.
2. **Rekonsiliasi roster live:** inspeksi roster (`artifact.inspect`) menghitung 204 kunci MODEL_NAMES; hero berhitung tepat (50 + 95 + 2 + 57 = 204). Semua 171 kunci data dasar ada di live; live − data dasar = 33 model, semuanya model sekuensial Islahi.
3. **Verifikasi live (4 inspeksi, `repair_authorized: false`):**
   - **V1** (`da12f286`): `modelNote.id` verbatim 14 dari 15 model pembawa temuan (a) + kalimat "Cuypers 2004 belum dibaca" en/ar untuk `ikhlas`/`ikhlasHO`. Satu kegagalan: `alaqCuypers` dilaporkan tidak ditemukan (terbantah V3).
   - **V2** (`6e145bc8`): kalimat status terjemahan 16 model + sapuan pola 33 model baru terhadap 5 frasa (`BELUM DIISI`, `masih kosong`, `belum terverifikasi`, `MASUK PROTOTIPE sebagai DRAF`, `Lapisan data saja`). Satu kegagalan: `sajdahIslahi` dilaporkan tidak ditemukan (terbantah V4).
   - **V3** (`ae82a5b2`): `alaqCuypers` ADA — blok RING_MODELS + tombol + MODEL_NAMES; `modelNote.id/en/ar` byte-identik dengan data dasar (2.395 / 2.473 / 2.046 karakter); `mapStatus: "validated"`.
   - **V4** (`51615052`): `sajdahIslahi` ADA — 7 kemunculan; `mapStatus: "validatedAttr"`; kalimat TERJEMAHAN byte-identik dengan data dasar.
   - Catatan metode: V1 dan inspeksi roster memakai `artifact.inspect`; V2–V4 membaca salinan build lokal (`~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`) karena `artifact.inspect` tidak tersedia di toolset subagent-subagent tersebut. Teks-teks verbatim yang dikutip di bawah ini disilang-cek byte-identik dengan data dasar bila sebanding — kecuali dinyatakan lain.
4. **Status verifikasi tiap temuan dinyatakan eksplisit:** "terverifikasi live" (V1/V2/V3/V4) atau "berdasarkan teks data dasar 2 Des 2026, belum diverifikasi ulang live per model" (butir b dari irisan, yang menyangkut ketiadaan sumber pembanding — bukan teks yang berubah).

---

# (a) Perbaikan redaksi murni (tidak mengubah makna validasi)

Semua 12 butir di bawah ini **terverifikasi live**. Teks pengganti adalah usulan redaksi; teks AR yang belum tertangkap verbatim ditandai "perlu dirumuskan koordinator" — tidak ada terjemahan Arab yang dikarang di sini.

## A1. `alaqCuypers` — pembuka "MASUK PROTOTIPE sebagai varian DRAF" pada model hijau

- **Teks lama (live, byte-identik dengan data dasar) — ID:** "MASUK PROTOTIPE sebagai varian DRAF — keputusan pengguna 2026-12-01 (P-02); ATRIBUSI TERVALIDASI 2026-12-01 (butir 81)."
- **EN:** "ENTERS THE PROTOTYPE as a DRAFT variant — user decision 2026-12-01 (P-02); ATTRIBUTION VALIDATED 2026-12-01 (item 81)."
- **AR:** "تدخل النموذج صيغةَ مسودة — قرار المستخدم 2026-12-01 (P-02)؛ والنسبة موثّقة 2026-12-01 (البند 81)."
- **Mengapa kedaluwarsa:** Gelombang 14 (§9A 246) menyapu 20 pembuka hijau yang masih berbunyi DRAF; `alaqCuypers` terlewat. Model ini `mapStatus: "validated"`, judul dan isi catatan menegaskan "TERVALIDASI atribusi; skema tetap DRAF".
- **Teks pengganti (usulan) — ID:** "TERVALIDASI (atribusi; skema tetap DRAF) — keputusan pengguna 2026-12-01 (P-02); atribusi TERVALIDASI 2026-12-01 (butir 81)."
- **EN:** "VALIDATED (attribution; scheme stays DRAFT) — user decision 2026-12-01 (P-02); attribution VALIDATED 2026-12-01 (item 81)."
- **AR (perlu verifikasi koordinator):** "موثّقة النسبة؛ المخطط يبقى مسودة — قرار المستخدم 2026-12-01 (P-02)؛ والنسبة موثّقة 2026-12-01 (البند 81)."
- **Terkait:** `mapStatus: "validated"` penuh pada model yang catatannya berbunyi "skema tetap DRAF" tidak konsisten dengan model saudara `alaq` yang memakai `"validatedAttr"` untuk status sejenis — lihat butir (b) B4.

## A2. `alaq` — varian Zellentin "DITAHAN … menunggu keputusan pengguna"

- **Teks lama (live, V1) — ID:** "Varian Zellentin (alaqZellentin) DITAHAN — belum dimasukkan ke prototipe, menunggu keputusan pengguna."
- **Mengapa kedaluwarsa:** §9A butir 19 (putusan pengguna 2026-12-01) sudah memutuskan varian Zellentin **TIDAK** dimasukkan — bukan "menunggu keputusan".
- **Teks pengganti (usulan) — ID:** "Varian Zellentin (alaqZellentin) TIDAK dimasukkan ke prototipe — keputusan pengguna 2026-12-01 (§9A butir 19)."
- **EN (draf):** "The Zellentin variant (alaqZellentin) is NOT included in the prototype — user decision 2026-12-01 (§9A item 19)."
- **AR:** perlu dirumuskan koordinator.
- **Catatan:** kalimat pembuka model `alaq` sendiri sudah memakai redaksi pembukuan 2026-12-08 ("STATUS PEMBUKUAN … ATRIBUSI TERVALIDASI — skema tetap DISPUTED (mapStatus: validatedAttr)") — hanya kalimat Zellentin ini yang tertinggal.

## A3. `ikhlas` + `ikhlasHO` — "Cuypers 2004 (MIDEO 25–26) belum dibaca"

- **Teks lama (live, V1, ID/EN/AR) — `ikhlas` butir (1), ID:** "(1) Sumber populer, bukan primer akademik; Cuypers 2004 (MIDEO 25–26) belum dibaca — bila terbaca kelak dan skemanya berbeda, model ini harus ditinjau ulang."
- **EN:** "(1) Popular sources, not academic primaries; Cuypers 2004 (MIDEO 25–26) is unread — if it is read later and its scheme differs, this model must be revisited."
- **AR:** "(1) مصادر شعبية لا مصادر أولية أكاديمية؛ وكويبرس 2004 (MIDEO 25–26) لم يُقرأ — فإن قُرئ لاحقًا وكان مخططه مختلفًا وجب مراجعة هذا النموذج."
- **`ikhlasHO` butir (2), ID:** "(2) Sumber populer; Cuypers 2004 belum dibaca." **EN:** "(2) Popular sources; Cuypers 2004 unread." **AR:** "(2) مصادر شعبية؛ وكويبرس 2004 لم يُقرأ."
- **Mengapa kedaluwarsa:** Artikel itu sudah dibaca penuh sejak 2026-12-01 (§9A 108/123, dari salinan almuslih.org) dan dibaca ulang serta terverifikasi 2026-12-09. Lebih jauh, kondisi pemicunya ("bila terbaca kelak dan skemanya berbeda") kini **terpenuhi**: Cuypers secara eksplisit menolak kiasmus QS 112 (lihat §4).
- **Teks pengganti (usulan) — `ikhlas` ID:** "(1) Sumber populer, bukan primer akademik; Cuypers 2004 (MIDEO 25–26) sudah dibaca penuh dari salinan pihak ketiga almuslih.org (§9A 108/123; dibaca ulang dan terverifikasi 2026-12-09) dan secara eksplisit menolak kiasmus QS 112 — peninjauan ulang varian ini menunggu keputusan pengguna."
- **EN:** "(1) Popular sources, not academic primaries; Cuypers 2004 (MIDEO 25–26) has now been read in full from the third-party almuslih.org copy (§9A 108/123; re-read and verified 2026-12-09) and explicitly rejects the QS 112 chiasmus — review of this variant awaits the user's decision."
- **`ikhlasHO` ID:** "(2) Sumber populer; Cuypers 2004 sudah dibaca penuh (§9A 108/123; terverifikasi 2026-12-09)." **EN:** "(2) Popular sources; Cuypers 2004 now read in full (§9A 108/123; verified 2026-12-09)."
- **AR:** perlu dirumuskan koordinator.
- **Catatan:** angka baris sengaja TIDAK dimasukkan ke usulan — §9A 108/123 mencatat 2.186/2.186 baris sedangkan verifikasi 2026-12-09 mencatat 2.273 baris; mana yang dikutip belum terverifikasi. Field `source` kedua model juga masih berbunyi "Cuypers 2004 (MIDEO 25–26: 141–175) not yet read." / "وكويبرس 2004 (MIDEO 25–26: 141–175) لم يُقرأ بعد." — perlu pemutakhiran yang sama (di luar modelNote).

## A4. `hadid` + `hadidS2` + `hadidS3` — al-Biqa'i QS 57 dalam daftar "BELUM TERBACA"

- **Teks lama (live, V1) — `hadid` butir (3), ID:** "(3) BELUM TERBACA: Archer hlm. 225 (disertasi Georgetown, dipertahankan Juni 2014 — bukan 2015; penomoran hlm. disertasi belum tentu sama dengan buku 2017), Abdel Haleem JQS 10.2 (2008): 124–30, dan al-Biqa'i (Nazm al-Durar) atas QS 57."
- **`hadidS2` butir (4) dan `hadidS3` butir (4):** daftar yang sama (pada `hadidS2` ditambah klausa penutup "— dukungan Archer atas 57:13 masih hipotesis yang belum terverifikasi").
- **Mengapa kedaluwarsa:** catatan `hadid` yang sama mengutip al-Biqa'i QS 57 **panjang lebar** ("Catatan al-Biqa'i — Nazm al-Durar (DRAF, tetap DRAF): ayat 16 adalah teguran besar …"), dan §9A 142 mengutip al-Biqa'i 57:16. Al-Biqa'i atas QS 57 jelas sudah terbaca; yang tetap belum terbaca hanya Archer hlm. 225 dan Abdel Haleem 2008.
- **Teks pengganti (usulan) — ID, ketiga model:** hapus "dan al-Biqa'i (Nazm al-Durar) atas QS 57" dari daftar, sehingga berbunyi: "(3)/(4) BELUM TERBACA: Archer hlm. 225 (disertasi Georgetown, dipertahankan Juni 2014 — bukan 2015; penomoran hlm. disertasi belum tentu sama dengan buku 2017) dan Abdel Haleem JQS 10.2 (2008): 124–30." (Klausa penutup pada `hadidS2` dipertahankan.)
- **EN/AR:** teks lama en/ar kalimat ini belum tertangkap verbatim — terapkan penghapusan yang sama oleh koordinator.

## A5. `dhariyatSra` — "(2) PDF jurnal asli TETAP 404" [ID saja]

- **Teks lama (live, V1) — ID:** "(2) PDF jurnal asli TETAP 404 (dicek ulang 2026-12-01, putaran ketiga): URL galeri PDF OJS Ar-Raniry 404; halaman artikel via DOI 10.22373/jim.v20i1.16021 masih hidup (abstrak + daftar pustaka) tetapi tanpa tautan galeri PDF."
- **Mengapa kedaluwarsa:** paragraf akhir catatan yang sama menyatakan status yang lebih baru dan berbeda: "status OJS kini TIDAK TERKONFIRMASI (percobaan ke-4 gagal fetch tanpa status HTTP — jangan diulangi)" (§9A 70). Klaim "TETAP 404" bertentangan dengan paragraf akhir itu. EN/AR sudah benar — tanpa perubahan.
- **Teks pengganti (usulan) — ID:** "(2) Status PDF jurnal asli TIDAK TERKONFIRMASI (percobaan ke-4 gagal fetch tanpa status HTTP — jangan diulangi); halaman artikel via DOI 10.22373/jim.v20i1.16021 masih hidup (abstrak + daftar pustaka) tetapi tanpa tautan galeri PDF."

## A6. `laylIslahi` — "Cuypers AI 34 tetap belum dibaca"

- **Teks lama (live, V1) — ID:** "TIDAK BERUBAH: model DRAF QS 92 tetap DRAF; Cuypers AI 34 tetap belum dibaca."
- **Mengapa kedaluwarsa:** AnIsl 34 (2000) sudah dibaca penuh dari situs penerbit IFAO (§9A 82, 2026-12-01). Keputusan `laylIslahi` sendiri (§9A 177) bertanggal 2026-12-02 — sehari **sesudah** pembacaan itu — sehingga kalimat ini salah sejak ditulis.
- **Teks pengganti (usulan) — ID:** "TIDAK BERUBAH: model DRAF QS 92 tetap DRAF; Cuypers AnIsl 34 sudah dibaca penuh (§9A butir 82)."
- **EN (draf):** "UNCHANGED: the DRAFT QS 92 model stays DRAFT; Cuypers AnIsl 34 has been read in full (§9A item 82)."
- **AR:** perlu dirumuskan koordinator.

## A7. `maryamNeuwirth` — dua kutipan kedaluwarsa

- **Teks lama (i) (live, V1) — ID:** "cincin Yahya Heavenly Order dengan pasangan ayat rinci (diagram belum terbaca)" (dalam bagian "YANG TIDAK DIMASUKKAN").
- **Mengapa kedaluwarsa:** diagram Yahya kini sudah dibaca visual 2026-12-01 dan cincin itu tampil sebagai model tersendiri `maryamYahyaHO`.
- **Teks pengganti (usulan) — ID:** "cincin Yahya Heavenly Order dengan pasangan ayat rinci (diagram sudah dibaca visual 2026-12-01; tampil sebagai model tersendiri maryamYahyaHO)."
- **Teks lama (ii) (live, V1) — ID:** "Tiga varian DRAF bersaing tampil sebagai model tersendiri (maryamGokkir; maryamHO; maryamCZ) dan sub-model cincin Zakaria (maryamZakaria); tidak ada yang digabung menjadi hibrida."
- **Mengapa kedaluwarsa:** inventaris varian kini empat, bukan tiga — `maryamAbdelHaleem` masuk sebagai validatedAttr (§9A 111) — dan sub-model cincin kini dua (Zakaria + Yahya).
- **Teks pengganti (usulan) — ID:** "Empat varian DRAF bersaing tampil sebagai model tersendiri (maryamGokkir; maryamHO; maryamCZ; maryamAbdelHaleem — validatedAttr §9A 111) dan dua sub-model cincin (maryamZakaria; maryamYahyaHO); tidak ada yang digabung menjadi hibrida."
- **EN/AR:** teks lama en/ar kedua kutipan ini belum tertangkap verbatim — koordinator.

## A8. `muzzammil` — varian SRA "TIDAK dimasukkan sebagai model"

- **Teks lama (live, V1) — ID:** "DICATAT sebagai varian bersaing, TIDAK dimasukkan sebagai model (piece 5–7 memecah ay. 20 pada tingkat sub-ayat; pusat SRA 12–19 berbeda dengan pusat HO 9–19; jangan digabung jadi hibrida)."
- **Mengapa kedaluwarsa:** varian SRA itu **sudah** dimasukkan sebagai model tersendiri `muzzammilSRA` — disetujui pengguna 2026-12-01 (§9A 128), atribusi TERVALIDASI (§9A 132), `mapStatus: validated`.
- **Teks pengganti (usulan) — ID:** "DICATAT sebagai varian bersaing dan DIMASUKKAN sebagai model tersendiri (muzzammilSRA — disetujui pengguna 2026-12-01, §9A 128; atribusi TERVALIDASI §9A 132); piece 5–7 memecah ay. 20 pada tingkat sub-ayat; pusat SRA 12–19 berbeda dengan pusat HO 9–19; jangan digabung jadi hibrida."
- **EN/AR:** perlu dirumuskan koordinator.

## A9. `qalamAyahGuide` — ay. 34 "disengketakan TIGA ARAH" tanpa kualifikasi

- **Teks lama (live, V1) — ID:** "Ayat 34 disengketakan TIGA ARAH: SRA menempatkannya di dalam B′ (P6, 33–39); AyahGuide menjadikannya pembuka C′ (34–41); Heavenly Order/Gold Mine menjadikannya pusat E itu sendiri (jannāt an-naʿīm bagi orang bertakwa)."
- **Mengapa kedaluwarsa:** model utama `qalam` sudah membawa pembaruan Tim C yang disetujui pengguna (§9A 79): sengketa itu **bukan lagi** tiga arah yang seimbang — AyahGuide (pembuka C′), diagram Gold Mine, dan al-Biqa'i semuanya menempatkan 34 sebagai pembuka unit tandingan melawan SRA (34 di dalam P6); klaim pusat-E=34 hanya milik makro Heavenly Order, yang sumber primernya sendiri (Gold Mine) justru berpusat di P (≈ ay. 25–26). Catatan varian tertinggal dari pembaruan itu.
- **Teks pengganti (usulan) — ID:** tambahkan segera sesudah kalimat di atas: "PEMBARUAN (Tim C, 2026-12-01 — DISETUJUI pengguna, §9A 79): ay. 34 kini BUKAN lagi sengketa tiga arah yang seimbang — AyahGuide (pembuka C′), diagram Gold Mine (L′ cermin L=17), dan al-Biqa′i (aḍād) sama-sama menempatkan 34 sebagai PEMBUKA unit tandingan, melawan SRA (34 di dalam P6); klaim pusat E=34 kini hanya milik makro Heavenly Order, yang sumber primernya sendiri (Gold Mine) justru berpusat di P (≈ ay. 25–26)."
- **EN/AR:** perlu dirumuskan koordinator. Catatan: dalam data dasar 2 Des, pembaruan Tim C itu hanya ada dalam `modelNote.id` model utama `qalam`, belum dalam en/ar-nya — kesenjangan trilingual pada model utama itu sendiri dicatat di §6.

## A10. `saba` — "tidak ada pembanding akademik independen"

- **Teks lama (live, V1) — ID, butir (2):** "tidak ada pembanding akademik independen untuk skema ini: Farrin 2014 Appendix A (PDF pengguna, dibaca langsung — kata "Saba" 0 kali di seluruh buku; Appendix A hanya memuat QS 2, 3, 13, 50, 51, 52, 53, 56) tidak memuat QS 34; tidak ada model QS 34 di Heavenly Order (survei + pencarian web 2026-12-01 tidak menemukan artikel HO tentang Saba');"
- **Mengapa kedaluwarsa:** Alinejad Omran 2020 (studi Persia atas QS 34, dibaca langsung) **ada** — skemanya BERBEDA: pusat 22–30 (pasangan C1↔C′1), bukan 15–21 (dokumentasi AyahGuide; baca-ulang 2026-12-09).
- **Teks pengganti (usulan) — ID:** "(2) kini ada pembanding akademik independen — Alinejad Omran 2020 — tetapi skemanya BERBEDA: pusat 22–30 (pasangan C1↔C′1), bukan 15–21; batas B′/A′ pada Alinejad masih ambigu (prosa hlm. 109: B′1 = 40–42; tabel hlm. 115: B′1 = 40–45; hanya ay. 43–45 yang disengketakan; baca-ulang 2026-12-09); Farrin 2014 Appendix A tetap tidak memuat QS 34; tidak ada model QS 34 di Heavenly Order."
- **EN/AR:** perlu dirumuskan koordinator.
- **Terkait:** putusan skema QS 34 (revisi mengikuti Alinejad vs pertahankan AG sebagai varian DRAF; konfirmasi pembaca Persia atas ay. 43–45) tetap menunggu — lihat butir (b) B6.

## A11. `sajdah` (QS 32) — "tidak ada pembanding akademik independen"

- **Teks lama (live, V1) — ID, butir (1):** "satu-satunya sumber adalah AyahGuide — tadabbur kontemplatif anonim, bukan otoritas ilmiah; tidak ada pembanding akademik independen untuk skema ini (Appendix A Farrin 2014 tidak memuat QS 32 — dicek langsung dari PDF buku, 13 ringkasan bab, QS 32 tidak ada; "Sajdah" tidak muncul sama sekali di buku itu; belum ditemukan pembahasan Cuypers atas QS 32) — karena itu status tetap DRAF dan TIDAK naik ke TERVALIDASI;"
- **Mengapa kedaluwarsa:** O'Connor 2021, "A Close Reading of Sūrat al-Sajda (Q 32)…", *BRIIFS* 16 (teks penuh OA, dibaca penuh) **ada** — ia membahas cincin Ernst dan tripartit Neuwirth untuk QS 32 tetapi secara eksplisit **MENOLAK** mengusulkan cincin untuk QS 32 ("such an enterprise would ultimately remain a little contrived… I have here forgone any definitive conclusions regarding the structure of Q 32"). Jadi klaim "tidak ada pembanding" salah, dan satu-satunya sumber pendukung skema tetap AyahGuide.
- **Teks pengganti (usulan) — ID:** "satu-satunya sumber adalah AyahGuide — tadabbur kontemplatif anonim, bukan otoritas ilmiah; kini ada pembanding akademik independen — O'Connor 2021 (BRIIFS 16, dibaca penuh) — yang membahas cincin Ernst dan tripartit Neuwirth untuk QS 32 tetapi secara eksplisit MENOLAK mengusulkan cincin untuk QS 32 (Appendix A Farrin 2014 tidak memuat QS 32 — dicek langsung dari PDF buku, 13 ringkasan bab, QS 32 tidak ada; "Sajdah" tidak muncul sama sekali di buku itu; belum ditemukan pembahasan Cuypers atas QS 32) — karena itu status tetap DRAF dan TIDAK naik ke TERVALIDASI;"
- **EN/AR:** perlu dirumuskan koordinator.
- **Terkait:** apakah O'Connor dicatat di modelNote sebagai pembanding yang menolak, atau hanya di dossier — putusan lab, lihat butir (b) B8.

## A12. `takathurHO` — kelalaian: penolakan Cuypers 1999 §1.4 atas cincin QS 102

- **Teks lama (live, V1) — ID, seluruh catatan:** "Varian bersaing dengan model utama Cuypers (`takathur`): HO memecah segmen Cuypers 3–5 menjadi B (3–4) + pusat C (5) dan segmen 6–8 menjadi B′ (6–7) + A′ (8); bagi Cuypers 3–5 dan 6–8 adalah dua trimembre sejajar berurutan, bukan pasangan cermin. Kedua model tidak digabung. HO saja tidak cukup untuk TERVALIDASI (K4). Status: DRAF."
- **Mengapa kedaluwarsa:** catatan ini tidak menyebut bahwa Cuypers 1999 §1.4 **menolak** cincin tingkat-surah untuk QS 102 (§9A 105; perburuan putaran 2 mengonfirmasi sumber primernya "justru menyangkal cincin itu") — korespondensi 5↔7 adalah hukum keempat Lund, bukan pusat tingkat-surah. Fakta itu sudah ada pada catatan model utama `takathur`; ketiadaannya di catatan varian adalah kelalaian, bukan klaim salah.
- **Teks pengganti (usulan) — ID:** tambahkan di akhir catatan: "CATATAN: Cuypers 1999 §1.4 menolak cincin tingkat-surah untuk QS 102 (§9A 105) — korespondensi 5↔7 adalah hukum keempat Lund, bukan pusat tingkat-surah; sudah dicatat pada model utama `takathur`."
- **EN/AR:** perlu dirumuskan koordinator.

---

# (b) Temuan yang butuh putusan lab

## B1. Keluarga "cetakan resmi" — 13 model, satu putusan

**Model:** `sabaIslahi`, `sajdahIslahi`, `saffIslahi`, `tariqIslahi`, `shamsAlsulaimi` (§9A 225) · `infitarIslahi`, `inshiqaqIslahi`, `laylIslahi` (§9A 228) · `naziatIslahi`, `qiyamahIslahi`, `muzzammilIslahi` (§9A 228) · `maarijIslahi`, `alaIslahi` (temuan baru sapuan V2).

**Teks lama (live, terverifikasi):** semuanya memakai rumusan "masih DRAF / belum terverifikasi ke cetakan resmi" — contoh verbatim (V2):
- `sabaIslahi`: "TERJEMAHAN: diisi ulang dari model `saba` (diiris ulang: tiga segmen selaras + empat belahan di batas 27|28, 33|34, 39|40, 43|44 yang diverifikasi terhadap jangkar Arab Tanzil; partisi tanpa kehilangan; tetap DRAF Kemenag 2019/Saheeh, belum terverifikasi ke cetakan resmi)."
- `sajdahIslahi` (V4): "TERJEMAHAN: diisi ulang dari model `sajdah` (diiris ulang: gabung segmen yang selaras + satu belahan di batas 26|27 yang diverifikasi terhadap jangkar Arab Tanzil; partisi tanpa kehilangan; tetap DRAF Kemenag 2019/Saheeh, belum terverifikasi ke cetakan resmi)."
- `maarijIslahi`: "TERJEMAHAN: diiris dari model `maarij` (partisi eksak — rentang identik; …; tetap DRAF Kemenag 2019/Saheeh, belum terverifikasi ke cetakan resmi)."
- `alaIslahi`: "TERJEMAHAN: diiris dari model `alaCuypers` (bukan dari `ala`, yang berisi ringkasan): …; tetap DRAF Kemenag 2019/Saheeh, belum terverifikasi ke cetakan resmi."
- `laylIslahi` (V1): "Terjemahan ID/EN tiap segmen diisi ulang dari model layl yang sudah ada (diiris ulang, partisi tanpa kehilangan); tetap DRAF Kemenag 2019/Saheeh, belum terverifikasi ke cetakan resmi."
- Pola yang sama pada `saffIslahi`, `tariqIslahi`, `shamsAlsulaimi`, `infitarIslahi`, `inshiqaqIslahi`, `naziatIslahi`, `qiyamahIslahi`, `muzzammilIslahi` (verbatim V2; lihat ringkasan inspeksi).

**Mengapa ini diajukan sebagai putusan, bukan perbaikan:** V2 menemukan pola provenance yang menjelaskan rumusan itu — terjemahan ke-13 model ini **diiris ulang dari model cincin sumber yang berstatus DRAF** (`saba`←`saba`, `saff`←`saff`, `maarijIslahi`←`maarij`, `alaIslahi`←`alaCuypers`, dst.), sedangkan model yang terjemahannya diiris verbatim dari Kemenag 2019/Saheeh dan dicek ke acuan Gelombang 10 tercatat "terverifikasi terhadap acuan per-ayat Gelombang 10" / "TERISI" (contoh: `mumtahinahIslahi`, `munafiqunIslahi`, `mutaffifinIslahi`, `muminunIslahi`, `qasasIslahi` — kelimanya terverifikasi live sudah benar). Jadi rumusan DRAF pada ke-13 model ini **koheren dengan provenance irisannya** dan bukan teks basi yang terbukti salah. Pertanyaan yang tersisa adalah soal makna "cetakan resmi":
- §9A 225 menyatakan untuk 20 modelnya: "Status terjemahan sesudah penerapan: TERVERIFIKASI terhadap Kemenag 2019 dan Saheeh International (Tanzil en.sahih) — bukan lagi DRAF" — dengan acuan yang sama yang dipakai §9A 228 untuk mengoreksi 170/170 string model-model ini.
- §9A 228 **tidak** memakai kata "TERVERIFIKASI" untuk model-modelnya dan menyatakan "Tidak ada perubahan status model … yang berubah hanya string terjemahan".
- **Putusan yang diminta — pilih satu:** (i) pertahankan rumusan DRAF karena "cetakan resmi" berarti cetakan fisik, yang memang masih menunggu verifikasi; atau (ii) selaraskan ke "terverifikasi terhadap acuan Kemenag 2019/Saheeh (Tanzil en.sahih); verifikasi ke cetakan fisik masih menunggu". Sampai putusan ini ada, **jangan** ubah teks ke-13 model ini.

## B2. `muddaththir` — "Skema AXA′ TERVALIDASI sebagai atribusi Cuypers dkk. (hlm. 3)"

- **Teks lama (live, V2) — ID:** "Skema AXA′ TERVALIDASI sebagai atribusi Cuypers dkk. (hlm. 3): A 1–30 / X 31 / A′ 32–56, dengan sub-struktur konsentris pada tiap bagian (dirinci di panel segmen) dan tiga pengikat antarbagian: akar N-DH-R, Saqar, dan kallā (hlm. 16)." Catatan yang sama dibuka "MASUK PROTOTIPE sebagai DRAF — keputusan pengguna 2026-11-30 (baca primer dulu, baru masukkan)." dan ditutup "Model tetap DRAF." Tidak ada kalimat TERJEMAHAN sama sekali pada catatan ini.
- **Mengapa butuh putusan:** §9A 113 (2026-12-01) memutuskan model tetap DRAF — rentang tingkat-atas AXA′ cocok dengan Cuypers dkk. StRBS 37 (2014) hlm. 3 (§9A 68), tetapi model kasar ini bukan kutipan atas skema rinci tersebut; menaikkan lencana mendahului model rinci adalah tidak koheren. §9A 113 secara eksplisit membiarkan modelNote tidak tersentuh. Kata "TERVALIDASI" di tengah catatan yang dibuka dan ditutup DRAF adalah ketegangan redaksi yang hanya bisa diselesaikan lab.
- **Usulan arah (bukan putusan):** misalnya "rentang tingkat-atas terverifikasi cocok dengan Cuypers dkk. hlm. 3; model tetap DRAF" — atau biarkan apa adanya dengan alasan §9A 113.

## B3. `mutaffifinIslahi` — "TIDAK BERUBAH: model DRAF QS 83 tetap DRAF"

- **Teks lama (live, V2) — ID:** "TIDAK BERUBAH: model DRAF QS 83 tetap DRAF. TERJEMAHAN: diiris verbatim per-ayat dari terjemahan Kemenag 2019 (PDF resmi Pustaka Lajnah, LPMQ) dan Saheeh International (Tanzil en.sahih) — terverifikasi terhadap acuan per-ayat Gelombang 10."
- **Mengapa butuh putusan:** kalimat ini ambigu — `mutaffifin` (model cincin) sudah naik ke TERVALIDASI (atribusi) 2026-12-01 (§9A 88) **sebelum** catatan ini ditulis (§9A 171). Yang tetap DRAF adalah **skema**nya, sementara terjemahannya justru terverifikasi (kalimat kedua). Pembaca bisa salah paham bahwa "model QS 83" seluruhnya masih DRAF.
- **Usulan arah (bukan putusan):** misalnya "TIDAK BERUBAH: skema `mutaffifin` tetap DRAF" — atau biarkan apa adanya. (Pembanding: `muzzammilIslahi` "model DRAF QS 73 yang ada tetap DRAF" adalah benar karena HO `muzzammil` memang masih DRAF; `naziatIslahi` memakai "tidak berubah" yang aman.)

## B4. `alaqCuypers` — `mapStatus: "validated"` vs catatan "skema tetap DRAF"

- **Fakta live (V3):** `mapStatus: "validated"` (penuh), sementara judul, tombol pemilih, dan modelNote-nya sendiri berulang kali menegaskan "TERVALIDASI atribusi; skema tetap DRAF". Model saudara `alaq` — status sejenis (atribusi tervalidasi, skema DRAF/disputed) — memakai `"validatedAttr"`.
- **Putusan yang diminta:** apakah `mapStatus` `alaqCuypers` seharusnya `"validatedAttr"` seperti `alaq`, atau `"validated"` memang benar dan perbedaannya disengaja. Ini menyangkut hitungan hero (50 `validated` vs 95 `validatedAttr`) — **jangan** diubah diam-diam.

## B5. `mursalatUIN` — tidak ada field `mapStatus`

- **Fakta live (inspeksi roster):** `mursalatUIN` adalah satu-satunya model yang diamati tanpa field `mapStatus`. Catatannya sendiri konsisten dengan redaksi Gelombang 10/11 (termasuk baris pembaruan email 2026-12-08) dan "BAB IV BELUM terbaca" masih benar.
- **Putusan yang diminta:** apakah model ini diberi `mapStatus: draft` atau tetap tanpa field. Jangan diisi diam-diam.

## B6. `saba` (QS 34) — putusan skema sesudah Alinejad 2020

- **Konteks:** Alinejad Omran 2020 (pusat 22–30) vs AyahGuide (pusat 15–21) — skema BERBEDA total pada pusat. Baca-ulang 2026-12-09 (`hidden_files/baca-ulang-alinejad-2020-qs34-batas-43-45-2026-12-09.md`; PDF `hidden_files/alinejad-2020-qs34.pdf`) menemukan batas B′/A′ **masih ambigu**: prosa hlm. 109 menyebut B′1 = 40–42 (terkonfirmasi 300 DPI) sementara tabel hlm. 115 menyebut B′1 = 40–45; kolom bagian (B′ 31–42, A′ 43–54) + §4.3 memihak prosa (3 saksi vs 1 baris tabel); pusat C 22–30 terkonfirmasi (C1 22–27 ↔ C′1 28–30); hanya ay. 43–45 yang disengketakan. Dalam pembacaan prosa, A′ cocok persis dengan AG (43–54); vonis keseluruhan "BERBEDA" tetap berlaku karena pusat berbeda total.
- **Putusan yang diminta:** revisi skema mengikuti Alinejad vs pertahankan AG sebagai varian DRAF; konfirmasi pembaca Persia atas ay. 43–45 masih menjadi penghambat. Usulan redaksi A10 di atas sudah mencerminkan ambiguitas batas ini apa pun putusannya.

## B7. `ikhlas` / `ikhlasCuypers` — peninjauan Varian 2 sesudah MIDEO 2004 terverifikasi

- **Konteks:** kondisi peninjauan pada butir (1) catatan `ikhlas` kini **terpenuhi** (lihat A3 + §4). Peninjauan varian menunggu keputusan pengguna — sudah tercatat sebagai putusan pengguna yang tertunda.
- **Butir terkait:** `ikhlasCuypers` menyatakan penolakan Cuypers sebagai fakta ("Cuypers secara eksplisit menolak kiasmus ('nous ne la retiendrons pas')") — klaim ini kini **terverifikasi dari teks artikel** (lihat §4), bukan temuan basi. Yang tersisa: (i) caveat provenance (salinan pihak ketiga almuslih.org; salinan terverifikasi penerbit via ILL tetap berlaku); (ii) apakah Dockrat 2020 (Scriptura 119, dibaca penuh — menganalisis QS 112 sebagai dua unit tanpa cincin) dicatat sebagai pembanding; (iii) putusan peninjauan Varian 2 itu sendiri.

## B8. Pembanding akademik baru yang belum tercatat — putusan pencatatan (berdasarkan teks data dasar 2 Des 2026; belum diverifikasi ulang live per model)

Butir-butir ini menyangkut **ketiadaan** pencatatan atas sumber yang sudah dibaca penuh dalam perburuan putaran 2. Teks data dasar yang mendasarinya belum dicek ulang live satu per satu; bila teks live model-model ini ternyata sudah memuat sumber-sumber tersebut, butir terkait gugur.

- **`fil` (QS 105):** pemicu "bila kelak terbaca dan skemanya berbeda" kini terpenuhi oleh seminar Cuypers IDEO 2014 (dibaca penuh, 1.270 baris): QS 105 sebagai dua bagian linear, bukan cincin berpusat pada ay. 2. Putusan: apakah seminar itu memicu pembandingan/pemutakhiran.
- **`falaq` (QS 113):** pembanding Farrin 2014 (pasangan kiasmus 113↔114, sebagian dibaca via Scribd; Sinai 2017 menerima bingkai Farrin QS 1 + 113–114) tidak disebut dalam catatan. Putusan: dicatat atau tidak.
- **`filQuraysh`:** kualifikasi Rozov 2022 belum ada dalam catatan — Rozov mendukung pasangan 105+106, **bukan** bentuk cincin; 106:3 adalah kepala undangan ibadah, bukan poros mandiri; 106:4a+4b satu klaster. Putusan: rumusan pencatatannya. (Koreksi §9A 249(b) atas butir (1) sudah diterapkan live — butir ini melampaui 249(b).)
- **`kahf`:** Ja'faruddin dkk. 2021 (kandidat lemah: 9 kelompok, pusat 47–59 / ay. 54–55; prosiding fisika, metode karangan penulis, kritik PubPeer, salah ketik) belum tercatat. Putusan: dicatat sebagai saksi bersaing/penyeimbang atau diabaikan sebagai sumber lemah.
- **`jinn`:** dua sumber OA dengan skema berbeda belum tercatat — Crone dalam *The Qur'an Seminar Commentary* (De Gruyter 2016, OA — Q 72 dua bagian, tanpa cincin) dan Nassaj 2022 "Aesthetics of Sūra al-Jinn" (dua kategori 1–19 / 20–28; ay. 18 tidak diperlakukan sebagai pusat). Perburuan: "bukan kandidat validasi untuk cincin AG". Putusan: dicatat sebagai saksi penyeimbang/penolak atau tidak.
- **`kafirun`:** Oryntay Ayan dkk. 2023, *al-Farabi* 1(81):119, DOI 10.48010/2023.1/1999-5911.10 (dibaca penuh; pembagian mikro/makro QS 109, "tanpa pasangan A–B–A′ atau pusat cincin", satu "register polemik") belum tercatat; perburuan menyebutnya sumber penyeimbang terkuat untuk model ini. Putusan: dicatat atau tidak.
- **`maun`:** seminar Cuypers IDEO 2014 (dibaca penuh): QS 107 dua bagian (1–3) / (4–7); 107–108 sebagai antitesis, bukan paralel internal; pemetaan silang internal HO (1↔4–6; 2–3↔7) tidak dinyatakan Cuypers. Putusan: dicatat sebagai saksi sebagian atau tidak.
- **`maryamCZ` / `maryamZakaria` / `maryamYahyaHO`:** Cuypers–Zahniser 2024 memperlakukan 1–15 (Zakaria + Yahya) sebagai **satu** sub-bagian, bukan dua sub-cincin terpisah. Putusan: dicatat sebagai caveat pada kedua sub-model HO atau tidak.
- **`ahzabBattle`:** saksi bersaing baru Aram & Teimoori 2024 (peer-review, dibaca penuh, 2.033 baris) menempatkan ay. 21 sebagai awal bab baru, bukan pusat micro-ring 9–27. Putusan: apakah/bagaimana dicatat.
- **`sajdah`:** lihat A11 — putusan lanjutannya adalah apakah O'Connor 2021 dicatat di modelNote sebagai pembanding yang menolak, atau hanya di dossier.

---

# §4. Penyelesaian: klaim "Cuypers MIDEO 2004 rejects QS 112 chiasmus"

Status klaim ini **berubah selama audit**. Semula (tugas audit) berstatus "BELUM terverifikasi dari teks artikel — jangan jadikan fakta". Selama audit, MEMORY.md dimutakhirkan 2026-12-09: penolakan itu **TERVERIFIKASI dari teks artikel** — dibaca penuh, salinan almuslih.org, 2.273 baris; lab sebenarnya sudah membacanya penuh pada 2026-12-01 (payload 117–127) dan putaran 1 perburuan 2026-12-09 melewatkannya. Caveat yang tersisa: salinan pihak ketiga, provenance belum terverifikasi; salinan penerbit via ILL tetap berlaku.

Konsekuensi untuk audit ini:
- Temuan irisan-2 B1 (`ikhlasCuypers` menyatakan penolakan sebagai fakta) **terselesaikan dan memihak modelNote** — pembacaan yang mendasarinya ada (§9A 108/123 + verifikasi ulang 2026-12-09). Bukan temuan basi; hanya caveat provenance yang tersisa (lihat B7).
- Sebaliknya, klaim "belum dibaca" pada `ikhlas`/`ikhlasHO` menjadi kedaluwarsa — lihat A3.
- Pengecekan negatif: tidak ada modelNote lain dalam data dasar yang mengklaim penolakan MIDEO 2004 sebagai fakta (`zalzalah` hanya menyebut QS 108/112 sebagai preseden model DRAF populer).

---

# §5. Sudah diperbaiki live — bukan temuan baru

Butir-butir berikut ditemukan kedaluwarsa dalam data dasar 2 Des tetapi **sudah benar di live** (terverifikasi V1/V2/V4 atau dicatat tim irisan). Tidak dilaporkan sebagai temuan:

- **Sapuan Gelombang 14 (§9A 246, 20 model):** pembuka hijau pada `balad`, `bayyinah`, `buruj`, `alaqAsnawi`, `duha`, `fajr`, `infitar`, `inshiqaq`, `layl`, `maryamAbdelHaleem`, `maryamGokkir`, `muddaththirCuypers`, `mutaffifin`, `naziat`, `qadr`, `qalam`, `qiyamahSRA`, `sharh`, `takwir`, `tariq`, `tin`.
- **Isian terjemahan Gelombang 10 (§9A 225/226/227):** "TERJEMAHAN: KOSONG" / "BELUM DIISI" sudah terisi — terverifikasi live pada `mumtahinahIslahi`, `munafiqunIslahi`, `mutaffifinIslahi`, `muminunIslahi` (segmen 1 masih memakai string live, deviasinya dicatat sebagai usulan §9A terpisah), `qasasIslahi`, `fathIslahi`, `hashrIslahi`, `hujuratIslahi`, `haqqahIslahi`, `hudIslahi`, `jathiyahIslahi`, `muhammadIslahi`, `mulkIslahi`, `mujadalahIslahi`, `jumuahIslahi`, `muddaththirIslahi`, `kahfIslahi`, `maidahIslahi`, `taghabunIslahi`, `tahrimIslahi`, `talaqIslahi`, `takwirIslahi`, `zukhrufIslahi`, `yunusIslahi`, `taubahIslahi` ("TERJEMAHAN: TERISI — … sudah terisi verbatim untuk seluruh 26 segmen, 2026-12-08").
- **Kalimat tombol Gelombang 13 (§9A 242):** sudah ada pada model-model yang diperiksa (`hijrIslahi`, `hudIslahi`, `kahfIslahi`, `maidahIslahi`, `muminunIslahi`, `qasasIslahi`, `sabaIslahi`, `sajdahIslahi`, `yunusIslahi`, `shamsAlsulaimi`).
- **Koreksi §9A 249:** paragraf pembanding `qiyamahSRA` dan butir (1) `filQuraysh` sudah diperbaiki live. Nuansa: tiga versi paragraf `qiyamahSRA` beredar (teks data dasar sudah memakai rentang live B′ 22–35 / A′ 36–40 tetapi daftar perbedaannya masih belum lengkap — kurang 6|7, 25|26, 35|36 dan kesepakatan 30|31); bila paragraf itu disentuh lagi, pakai versi laporan bacaan ulang QS 75 §7.2 sebagai acuan.
- **Validasi QS 106/71:** `quraysh` (§9A 247), `nuh` (§9A 248) sudah benar live.
- **Lainnya:** kepala catatan baru §9A 245 (`alaq`), §9A 239 (`baqarahFarrin2010`); baris pembaruan email `mursalatUIN` (§9A 246); "Status: DRAF" `zalzalahCuypers` ditulis ulang Gelombang 13 (§9A 240, kini `validatedAttr`); sitasi §9A 142 pada versi AR empat model Islahi (sebelumnya salah mengutip butir 189/191/190/188) sudah benar live.
- **Pengecekan negatif:** `dukhan` "tidak ada pembanding" masih benar (perburuan: tidak ada yang ditemukan untuk QS 44). `hijr` konsisten dengan §9A 50 (pusat formal Section 8: 43–50). "(Cuypers, 2018, hlm. 114)" 0× di seluruh modelNote.

---

# §6. Catatan struktural dan sampingan (bukan temuan kedaluwarsa)

1. **`mursalatUIN` tanpa `mapStatus`** — lihat B5.
2. **`alaqCuypers` `mapStatus: "validated"`** — lihat B4.
3. **`dhariyatSra` `modelNote.en` tampak dimulai di tengah teks** (V1): string en diawali " CROSS-NOTE (2026-12-01, §9A item 26): the seven section ranges of this model are IDENTICAL to Farahi's seven sections…" tanpa bagian awal yang ada pada versi ID (VARIAN BERSAING … PENURUNAN STATUS). Kemungkinan terpotong atau hanya diterjemahkan sebagian — perlu diperiksa builder; bukan bagian dari temuan kedaluwarsa dan tidak diubah.
4. **Pembaruan Tim C model utama `qalam` hanya ada dalam ID** (data dasar 2 Des): "PEMBARUAN PUTARAN LANJUTAN …" tidak ditemukan dalam `modelNote.en`/`ar` model yang sama. Belum diverifikasi live; dicatat sebagai kesenjangan trilingual untuk diperiksa.
5. **`infitarIslahi` menulis judul bagian Islahi sebagai 'Analysis of the Sarah'** (ID/EN/AR + field `source`) — kemungkinan salah ketik untuk "Analysis of the Surah". Belum terverifikasi terhadap teks Islahi QS 82 — jangan dikoreksi sebelum dicek.
6. **Dua model hijau yang membuka dengan DRAF tetapi mengkualifikasi seketika** — bukan temuan, dicatat sebagai pembanding untuk A1: `muzzammilSRA` (validated) membuka "VARIAN DRAF — DISETUJUI pengguna 2026-12-01 (§9A 128)…" dan `nas` (validated) membuka "STRUKTUR PARALEL QS 114 — DRAF; ATRIBUSI TERVALIDASI…" — keduanya memimpin dengan DRAF tetapi langsung mengkualifikasi (skema DRAF, atribusi tervalidasi). Keduanya tidak masuk daftar sapuan §9A 246.
7. **`mursalat`:** "MODEL UTAMA dari tiga model bersaing QS 77" masih akurat bila dibaca sebagai tiga model cincin bersaing (yang keempat, `mursalatIslahi`, adalah sekuensial).

---

# §7. Cakupan, batas, dan yang tidak diperiksa

- **171 model data dasar** diaudit teks penuh (ID/EN/AR) oleh lima tim. **33 model baru** (semua Islahi sekuensial) disapu pola terhadap 5 frasa oleh V2: 31 bersih; 2 hit (`maarijIslahi`, `alaIslahi` — keduanya "belum terverifikasi", masuk keluarga B1). Sampel verbatim tambahan: 9 model dari inspeksi roster (`fatihah`/`kursi`/`baqarah`/`tariq` validated; `baqarahFarrin2010`/`fussilatIslahi`/`munafiqunIslahi`/`hijrIslahi` validatedAttr; `mursalatUIN` tanpa mapStatus) + 3 `modelNote.id` verbatim (`fussilatIslahi`, `munafiqunIslahi`, `mursalatUIN` — konsisten dengan redaksi Gelombang 10/11).
- **Tidak diperiksa ulang live per model:** butir (b) B8 (sumber pembanding baru) — mendasarkan pada teks data dasar + laporan perburuan; bila teks live model terkait sudah memuat sumber tersebut, butir terkait gugur.
- **Keterbatasan metode inspeksi:** V1/V2 memakai pencarian berbasis offset tanpa grep dan masing-masing sekali melewatkan satu kunci (`alaqCuypers`, `sajdahIslahi`) — keduanya terbantah oleh V3/V4 + roster MODEL_NAMES. Tidak ada pemeriksaan render browser atas teks-teks ini; bukti berasal dari berkas sumber (via `artifact.inspect` untuk V1/roster, via salinan build lokal untuk V2–V4).
- **Yang tidak disentuh audit ini:** status model, standar, prototipe, hero (204/145/57/2), dossier (kutipan "(Cuypers, 2018, hlm. 114)" yang salah hidup di dossier, bukan di modelNote — perbaikannya di luar cakupan ini), dan tautan publik (masih melayani versi sebelum perbaikan — re-share menunggu permintaan pengguna).

---

# Lampiran: daftar temuan (ringkas)

| # | Model | Jenis | Status verifikasi |
|---|-------|-------|-------------------|
| A1 | `alaqCuypers` | (a) pembuka DRAF pada model hijau | live (V3, byte-identik) |
| A2 | `alaq` | (a) Zellentin "menunggu keputusan" | live (V1) |
| A3 | `ikhlas`, `ikhlasHO` | (a) "Cuypers 2004 belum dibaca" | live (V1, ID/EN/AR) |
| A4 | `hadid`, `hadidS2`, `hadidS3` | (a) al-Biqa'i dalam daftar belum terbaca | live (V1) |
| A5 | `dhariyatSra` | (a) "PDF TETAP 404" [ID] | live (V1) |
| A6 | `laylIslahi` | (a) "Cuypers AI 34 belum dibaca" | live (V1) |
| A7 | `maryamNeuwirth` | (a) diagram Yahya + inventaris varian | live (V1) |
| A8 | `muzzammil` | (a) varian SRA "TIDAK dimasukkan" | live (V1) |
| A9 | `qalamAyahGuide` | (a) ay. 34 "TIGA ARAH" | live (V1) |
| A10 | `saba` | (a) "tidak ada pembanding" (Alinejad 2020) | live (V1) |
| A11 | `sajdah` | (a) "tidak ada pembanding" (O'Connor 2021) | live (V1) |
| A12 | `takathurHO` | (a) kelalaian penolakan Cuypers 1999 §1.4 | live (V1) |
| B1 | 13 model Islahi | (b) keluarga "cetakan resmi" | live (V1/V2/V4) |
| B2 | `muddaththir` | (b) "AXA′ TERVALIDASI" vs model DRAF | live (V2) |
| B3 | `mutaffifinIslahi` | (b) "model DRAF QS 83 tetap DRAF" ambigu | live (V2) |
| B4 | `alaqCuypers` | (b) `mapStatus: validated` vs "skema DRAF" | live (V3) |
| B5 | `mursalatUIN` | (b) tanpa `mapStatus` | live (roster) |
| B6 | `saba` | (b) putusan skema pasca-Alinejad | baca-ulang 2026-12-09 |
| B7 | `ikhlas`, `ikhlasCuypers` | (b) peninjauan Varian 2; Dockrat 2020 | §4 + MEMORY 2026-12-09 |
| B8 | `fil`, `falaq`, `filQuraysh`, `kahf`, `jinn`, `kafirun`, `maun`, `maryamCZ`/`maryamZakaria`/`maryamYahyaHO`, `ahzabBattle`, `sajdah` | (b) pembanding baru belum tercatat | data dasar 2 Des; belum live per model |
