# Audit Klaim Kedaluwarsa Putaran Kedua — Prototipe Geometri Al-Qur'an

**Tanggal audit:** 2026-12-11
**Sifat:** LAPORAN SAJA. Tidak ada perbaikan diterapkan, tidak ada push.
**Objek:** live artifact `prototipe-geometri-al-qur-an` (build sesudah §9A 259) vs `standar-korpus.md` §9A s.d. 259.
**Baseline terverifikasi programatik dari live:** 204 model — `validated` 46, `validatedAttr` 99, DRAF 57 (field `draft` eksplisit 8 + tanpa field 49), `mixed` 2 → hero **204/145/2/57**. Ringkasan Bagian 4 dihitung dinamis dari `mapStatus`, benar.
**Konteks sejak putaran pertama (2026-12-09, A1–A12 + B1–B8):** §9A 250–259; label `maryamAbdelHaleem`/`dhariyatSra`/`duha` diseragamkan ke `validatedAttr` (§9A 257/259, komposisi 49/96 → 46/99); rujukan silang korpus QS 1–15 (§9A 255); Cuypers 2018 terbaca sebagian dari pratinjau Google Books dan dicatat (§9A 256/258); scan ILL UCR dua bab diajukan 2026-12-11; key Semantic Scholar disetujui (ulangan 35 kueri masih 429 — konteks dari brief, belum masuk §9A).

## Ringkasan

- **(A) Perbaikan redaksi mekanis yang aman: 23 kelompok temuan.** Tidak satu pun mengubah status/hero; semuanya menyelaraskan teks dengan putusan/bacaan yang sudah tercatat.
- **(B) Butuh keputusan pengguna: 5 kelompok** — terbesar: 27 model `validated` berjudul atribusi-saja yang menurut preseden §9A 257/259 seharusnya `validatedAttr` (komposisi menjadi 19/126/57/2, hero hijau tetap 145).
- **Bersih (bukan temuan):** hitungan komposisi lama sebagai klaim kini 0; "belum ada tautan publik (diperiksa 11 Des 2026)" mutakhir 3 bahasa; klaim cakupan QS 1–9 tertinggal 0; 747 rujukan §9A, nomor terbesar 254, tidak ada rujukan ke butir tak-ada; L1 43 pasangan + 7 suplemen benar; Marasid 92/114 benar; rantai al-Gharnathi 113 benar; `maarij` ambang dan Rizvi sudah tercatat benar; "Semantic Scholar" 0 kemunculan di artifact (tidak ada klaim kedaluwarsa; caveat S2 memang tidak pernah masuk modelNote).

---

# (A) Perbaikan redaksi mekanis yang aman

## A1. `shams` — judul + `source` masih "rincian buku tertahan/TIDAK terbaca"
- ID judul: "(DRAF — rincian buku tertahan)"; source: "analisis rinci QS 91 dalam A Qur'anic Apocalypse (2018, hlm. 144–153) TIDAK terbaca — teks lengkap buku tidak tersedia gratis secara legal". EN/AR sepadan ("book detail inaccessible" / "تفصيل الكتاب محجوب").
- **Usulan ID:** "(DRAF — rincian buku terbaca sebagian dari pratinjau)"; source: "…terbaca sebagian dari pratinjau Google Books (hlm. 146: pusat 9–10, bagian ketiga 11–15); analisis penuh hlm. 144–153 menunggu scan ILL UCR (diajukan 2026-12-11)". EN/AR cerminkan.
- **Bukti:** pratinjau hlm. 146 terlihat (§9A 256); ekor modelNote sendiri sudah mengualifikasi — judul/source tertinggal.

## A2. `ikhlas` — "menunggu keputusan pengguna" sudah diputus
- ID: "peninjauan ulang varian ini menunggu keputusan pengguna" (EN "awaits the user's decision", AR "بانتظار قرار المستخدم").
- **Usulan:** "peninjauan ulang diputus pengguna 2026-12-10 (§9A 251): Varian 2 dipertahankan DRAF dengan catatan penolakan Cuypers".
- **Bukti:** §9A 251(e).

## A3. `buruj`, `burujAyahGuide`, `alaCuypers` — "belum diputuskan mana yang dipakai"
- `buruj` ID: "Kedua skema BERSAING dan belum diputuskan mana yang dipakai; … status model Cuypers ini tidak berubah — model tetap DRAF." Padahal `buruj` `mapStatus: "validated"` dan pembuka catatannya sendiri berbunyi "kini TERVALIDASI (atribusi; mapStatus: validated)" — kontradiksi internal. `burujAyahGuide` ID: "dan BELUM DIPUTUSKAN mana yang dipakai." `alaCuypers` ID: "Kedua skema BERSAING dan belum diputuskan mana yang dipakai;" EN/AR sepadan.
- **Usulan ID (`buruj`):** "Kedua skema bersaing soal pusat dan sengketa itu belum diputus; statusnya sudah diputus: model Cuypers ini model utama TERVALIDASI (atribusi), varian AyahGuide tetap DRAF (§9A 251); keduanya tidak digabung." Analog untuk dua model lain.
- **Bukti:** §9A 251(b); §9A 256 saksi ketiga pusat 10–11.

## A4. `nasr` — "tidak ada sumber ketiga"
- ID: "Jadi klaim pusat ay. 2 HANYA bersandar pada Heavenly Order; tidak ada sumber ketiga yang memihak." EN/AR sepadan.
- **Usulan:** "…sumber ketiga kini ada — Cuypers 2018 (pratinjau, hlm. 279) membaca dua segmen 1–2 dan 3 tanpa pusat tunggal, sejalan dengan Quran Architecture dan tidak memihak pusat ay. 2."
- **Bukti:** §9A 256. (Harfiah "tidak ada yang memihak pusat" masih benar, tetapi menyesatkan.)

## A5. `filQuraysh` — keputusan masuk yang sudah terjadi; anotasi pasangan absen
- ID: "keputusan masuk (sekarang atau tunggu gelombang QS 105) diserahkan kepada koordinator + pengguna." EN/AR sepadan.
- **Usulan:** hapus klausul keputusan; tambahkan anotasi pasangan Cuypers 2018 105+106 (hlm. 253, pratinjau; teks penuh menunggu scan ILL).
- **Bukti:** model sudah live DRAF; anotasi §9A 258 masuk `fil`+`quraysh` tetapi melewatkan model lintas-surah ini.

## A6. `kawthar` — rujukan menggantung "dua artikel Persia di atas" (ID/EN)
- ID: "PEMBANDING BARU — KINI DIBACA PENUH (dicatat 2026-12-10): dua artikel Persia di atas kini dibaca penuh (visual; ekstraksi huruf Persia rusak)." Tidak ada penyebutan artikel Persia sebelumnya di catatan live. AR tidak menggantung.
- **Usulan ID:** "…dua artikel Persia yang sebelumnya hanya terbaca abstraknya kini dibaca penuh …".
- **Bukti:** §9A 251(k) abstrak saja → §9A 253(d) dibaca penuh.

## A7. Prosa Lapisan 4 (`lay4`/`lay4src`, 3 bahasa) — basis bacaan bertambah
- ID: "Status: TERVALIDASI sebagai lapisan hierarki — daftar isi + Overview + Pendahuluan dibaca langsung dari sampel PDF gratis Lockwood." dan batasan "pembagian ayat di dalam surah … tetap DRAF;".
- **Usulan:** tambahkan "+ halaman pratinjau Google Books bab 85–92 dan 105–112 yang terlihat (termasuk pasangan hlm. 71 dan 253; §9A 256/258); teks penuh dua bab menunggu scan ILL UCR (diajukan 2026-12-11)"; kualifikasi batasan: "…tetap DRAF, kecuali skema QS 85/QS 86 yang terbaca cukup lengkap dari pratinjau dan dicatat sebagai pembanding pada `buruj`/`tariq`".
- **Bukti:** laporan pratinjau; pasangan-vs-Islahi (7/8 identik L1, 111+112 baru, rangkaian tanpa padanan L1) belum tercermin di lapisan ini.

## A8. Kualifikasi parsial 6 model — klausul pembuka "BELUM terbaca" tanpa menyebut pratinjau
Analisis individual memang tidak terlihat, jadi klaim inti benar; yang kedaluwarsa kesan buku 2018 sama sekali belum terbaca. Pola pengganti ID: "primer akademik (Cuypers, MIDEO 23, 1997) BELUM terbaca; buku 2018 terbaca sebagian dari pratinjau Google Books (penempatan pasangan hlm. 253); analisis individual QS … tidak terlihat dan menunggu scan ILL UCR (diajukan 2026-12-11)."
- `quraysh`: "MIDEO 23 dan Apocalypse 2018 tetap belum dibaca." + "…BELUM terbaca isinya — daftar isi buku terverifikasi, isi bab tidak." (QS 106 hlm. 258–261 tak terlihat)
- `fil`: source "Cuypers MIDEO 23 (1997) belum terbaca."; catatan "…dan bab buku 2018 (hlm. 254–257) belum terbaca;" — sekalian tambahkan status ILL: "MIDEO 23 tetap ILL PTIQ (ditunda); bab 2018 menunggu scan ILL UCR yang sudah diajukan."
- `kawthar`, `maun`: "Primer akademik (Cuypers, MIDEO 23, 1997; buku 2018, … hlm. 263 dst.) BELUM terbaca isinya."
- `kafirun`, `masad`: "…buku 2018, Sequence 6) BELUM terbaca isinya." (Untuk `kafirun` rasional pasangan hlm. 281 sudah terbaca — kualifikasi paling perlu.)
EN/AR sepadan di keenamnya.

## A9. `balad`, `layl`, `alaCuypers` — "revisi edisi buku Inggris 2018 belum terverifikasi"
- ID ketiganya persis frasa itu (2× di `balad`/`alaCuypers`); EN "the 2018 English book edition's revisions are unverified"; AR sepadan.
- **Usulan ID:** "revisi edisi buku Inggris 2018 untuk surah ini belum terverifikasi (analisis individual tidak terlihat di pratinjau; yang terbaca hanya penempatan pasangan hlm. 71); teks penuh menunggu scan ILL UCR (diajukan 2026-12-11)."

## A10. `shamsAlsulaimi` — "masih terblokir"
- ID: "MIDEO 22 (ILL 12) dan Apocalypse (ILL 2) masih terblokir." EN/AR sepadan.
- **Usulan ID:** "MIDEO 22 (ILL 12) masih terblokir; Apocalypse (ILL 2) terbaca sebagian dari pratinjau (hlm. 146) dan scan bab 85–92 sudah diajukan ke UCR 2026-12-11 — teks penuh tetap menunggu scan."

## A11. Frasa "teks penuh menunggu scan ILL" di 16 model — tambahkan status pengajuan
Model: `buruj, tariq, fajr, shams, nasr, ala, ghashiyah, balad, layl, fil, quraysh, maun, kawthar, kafirun, masad, ikhlas` (3 bahasa, label kejujuran §9A 256/258). Frasa benar tetapi tidak menyatakan scan sudah diajukan.
- **Usulan:** "…; teks penuh menunggu scan ILL UCR (diajukan 2026-12-11, perkiraan 3–7 hari)" sekali per model/bahasa.

## A12. Rujuk-silang kelengkapan `ikhlasCuypers` + `burujAyahGuide`
- `ikhlasCuypers` tidak menyebut Cuypers 2018 sama sekali. **Usulan tambah:** "Cuypers 2018 mengelompokkan QS 111+112 sebagai pasangan (hlm. 253, pratinjau); analisis QS 112-nya (hlm. 286–300) belum terbaca dan menunggu scan ILL UCR — scan itu tidak menggantikan ILL butir 11 untuk salinan penerbit MIDEO." (Menghormati keputusan anti-duplikasi §9A 258.)
- `burujAyahGuide` tidak memuat klaim ILL/Divine Speech dan bingkai persaingannya tertinggal dua saksi. **Usulan tambah:** "Pembanding sesudah catatan ini: Robinson 2003 dan Cuypers 2018 (pratinjau) sama-sama berpusat 10–11 (lihat model `buruj`); varian ini tetap DRAF. Atribusi Divine Speech (ILL 3) belum dibaca; scan ILL UCR bab 85–92 tidak menggantikannya."
- Varian sejenis tanpa klaim kedaluwarsa (`burujHO`, `burujHOSummary`, `alaCuypers`, `ikhlasHO`): rujuk-silang yang sama opsional.

## A13. Bagian 5 (`secLsub`) — "Dua prototipe korpus yang sudah berjalan"
- ID: "Dua prototipe korpus yang sudah berjalan menjadi rumahnya — Al-Fatihah menampung pasangan per ayat, Al-Baqarah menampung pasangan per rentang." EN/AR sepadan.
- **Usulan ID:** "Prototipe korpus QS 1–15 yang sudah berjalan menjadi rumahnya — contoh di bawah memakai Al-Fatihah (pasangan per ayat) dan Al-Baqarah (pasangan per rentang)."
- **Bukti:** §9A 255; `CORPUS_REF` 24 entri QS 1–15.

## A14. `lab2` — "Cakupan korpus saat ini QS 2:1–30"
- ID: "Cakupan korpus saat ini QS 2:1–30, jadi anotasi rentang penuh menunggu perluasan korpus." EN/AR sepadan.
- **Usulan ID:** "Cakupan rujukan silang korpus kini QS 1–15 (diperiksa 11 Des 2026); anotasi rentang penuh mengikuti prototipe korpus surah terkait."
- **Tak terverifikasi:** kelengkapan rentang prototipe korpus QS 2 tidak dinyatakan di §9A — usulan sengaja tidak mengklaim rentang penuh QS 2.

## A15. Kepala stat1 QS 71 tanpa sitasi nomor §9A (minor)
- ID: "hero tetap 204 model — keputusan pengguna 2026-12-09. Sebelumnya:" → "…keputusan pengguna 2026-12-09 (§9A butir 248). Sebelumnya:" EN/AR sepadan. Kepala QS 106 sebelumnya sudah mengutip butir 247.

## A16. `sec1sub` — log historis terbaca sebagai status kini + kata "terbaru"
- ID: "Dua model terbaru (keputusan pengguna 2026-11-30): QS 101 Al-Qari'ah kini TERVALIDASI (atribusi)" dan pembuka "Kelompok model baru halaman ini:" tanpa tanggal. Isi paragraf-paragrafnya potret lama: "model lain tetap DRAF", "QS 68 … masuk sebagai DRAF / Model utama SRA tetap DRAF" (`qalam` kini validated), "varian DRAF bersaing dari SRA" QS 51 (`dhariyatSra` kini validatedAttr), QS 69/85/74 "masuk sebagai DRAF", QS 93/94/95/100/102/103/104/106 "masuk sebagai DRAF" (kini validated/validatedAttr), QS 99 varian Cuypers "sebagai DRAF bersaing" (kini validatedAttr).
- **Usulan:** penanda eksplisit di awal bahwa paragraf itu catatan masuk historis ("status saat masuk; status kini lihat badge/lapis validasi"), ganti "Dua model terbaru" → "Dua model dari putusan 2026-11-30", "Kelompok model baru" → "Kelompok model dari putusan awal". EN/AR sepadan. (Bagian awal sec1sub tentang Yusuf/Kursi/Baqarah/QS 50–56/Mu'minun/Qasas/Fatihah masih benar.)

## A17. `hijr` (validatedAttr) — judul & tombol hanya "(DRAF)"
- ID judul: "Al-Hijr (QS 15) — Reflektika 2022 (SRA): cincin A–B–C–B*–A*, pusat Section 8, ay. 43–50 (DRAF)"; source: "PDF OJS dibaca penuh; atribusi TERVALIDASI, skema DRAF"; badge "TERVALIDASI (atribusi)". Satu-satunya validatedAttr berjudul DRAF-saja; opener-nya satu-satunya validatedAttr tanpa "TERVALIDASI" di 500 karakter pertama.
- **Usulan:** judul/tombol "…ay. 43–50 (TERVALIDASI atribusi; skema tetap DRAF)" + EN/AR; tambah kalimat status di opener.

## A18. `sad` (validatedAttr) — judul tanpa status
- "Struktur TRIPARTIT — Ṣād (QS 38), Neuwirth Handkommentar 2017 (BUKAN cincin)" — opener dan badge benar. **Usulan:** tambah "(TERVALIDASI atribusi; skema tetap DRAF)".

## A19. Judul draft minor + wording duplikat
- `kahf` judul tanpa label status ("Struktur cermin — Al-Kahf (QS 18), 8 segmen Heavenly Order, pusat pasangan D/D′"; source/opener/tombol jelas DRAF) → tambah "(DRAF)".
- `haqqah`: "…tetap DRAF sebagai model… Skema TERVALIDASI sebagai atribusi Cuypers dari sintesis…" dan `muddaththir`: "Skema AXA′ TERVALIDASI sebagai atribusi Cuypers dkk. (hlm. 3)…" — badge DRAF tetapi kalimat "Skema TERVALIDASI" tanpa penanda model kembar pemegang status. **Usulan:** sisipkan "(status itu dipegang model `haqqahCuypers`; model ini tetap DRAF)" dsb. (`shams` sudah dibatasi benar; `mulk` judul "pusat DIPERSELISIHKAN" cukup.)
- Negatif terverifikasi: tidak ada draft berjudul TERVALIDASI; tidak ada validatedAttr berjudul TERVALIDASI penuh.

## A20. Istilah badge AR tidak seragam
- Badge `mapValAttr` AR: "التخطيط: مُتَحَقَّق مِنْهُ (نِسْبَة)" vs judul-judul AR "موثّقة النسبة". **Usulan:** samakan ke "موثّقة (نسبة)".

## A21. Legenda tidak mencakup status yang tampil
- "Legenda status validasi: TERVALIDASI · DRAF · DIPERSELISIHKAN" (EN/AR sepadan). Badge nyata empat: TERVALIDASI (46), TERVALIDASI (atribusi) (99 — mayoritas hijau, absen dari legenda), SEBAGIAN TERVALIDASI (2 — absen), DRAF (57); DIPERSELISIHKAN tidak pernah jadi badge.
- **Usulan:** "TERVALIDASI · TERVALIDASI (atribusi) · SEBAGIAN TERVALIDASI · DRAF · DIPERSELISIHKAN (di judul/Section 7)" + EN/AR, idealnya dengan hitungan. (Bila B1 diterapkan, hitungan menjadi 19/126/2/57.)

## A22. Catatan metode biner TERVALIDASI/DRAF
- `note1` ID: "Pasangan segmen bisa diperdebatkan — karena itu berstatus DRAF." dan "Status DRAF pada model-model halaman ini adalah jawaban atas peringatan itu: skema hanya naik ke TERVALIDASI bila sumbernya dibaca langsung."
- `secVsub` ID: "…pembacaan struktural yang berstatus DRAF sampai divalidasi manusia terhadap sumbernya."
- **Usulan:** status bertingkat empat ("TERVALIDASI, TERVALIDASI (atribusi; skema tetap DRAF), SEBAGIAN, atau DRAF — … TERVALIDASI berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema").

## A23. Section 7 — disp1/disp5 (+ sec7sub minor)
- disp1 QS 67: "16–21 — pusat DRAF lab yang dipertahankan (§9A butir 5, 41)" vs opener `mulk` "skema lama tidak lagi ditampilkan sebagai model" (yang tampil C 16–22). **Usulan:** "16–21 — pusat skema lab lama (tidak lagi ditampilkan; §9A butir 5, 41)"; dan "tidak ada saksi klasik yang memutuskan" → "belum ada saksi klasik yang memutuskan antara 16–21 dan 16–22".
- disp5 QS 51: judul "…sengketa batas dalam (SRA), DRAF" + "Farrin tetap TERVALIDASI sebagai atribusi (§9A butir 26)" — tidak menyebut `dhariyatSra` kini validatedAttr dan kabur terhadap `dhariyat` validated penuh. **Usulan tambah:** "Atribusi SRA kini TERVALIDASI (validatedAttr); skema/batas tetap DRAF."
- sec7sub menyederhanakan isi (ada riwayat QS 15 + sengketa atribusi QS 108) — minor.
- Selebihnya Section 7 akurat (disp2/disp3/disp4/disp6 cocok status live; disp6 QS 108/Divine Speech masih benar).

---

# (B) Butuh keputusan pengguna

## B1. BESAR — 27 model `validated` berjudul atribusi-saja/skema-DRAF
Badge menampilkan "TERVALIDASI" penuh; judul/source/opener menyatakan atribusi saja. Pola judul 25 dari 27 persis "(TERVALIDASI atribusi; skema tetap DRAF)" (EN/AR sepadan). Daftar lengkap:
`maryamGokkir, qalam, haqqahCuypers, muzzammilSRA, muddaththirCuypers, qiyamahSRA, buruj, takwir, infitar, mutaffifin, inshiqaq, tariq, alaCuypers, fajr, balad, layl, sharh, tin, naziat, alaqAsnawi, qadr, bayyinah, adiyat, takathur, asr, humazah, nas`.
- Bukti opener mis. `buruj`: "MASUK PROTOTIPE sebagai DRAF; kini TERVALIDASI (atribusi; mapStatus: validated)…"; 19 dari 27 opener memuat frasa persis "TERVALIDASI (atribusi; mapStatus: validated)"; source mis. `layl`: "status model: atribusi TERVALIDASI; skema DRAF".
- Preseden label benar = `validatedAttr`: model sejenis lebih baru berjudul identik memakai validatedAttr (`nuh, quraysh, alaq, qariah, ahzab2`, tiga yang baru diseragamkan §9A 257/259 — termasuk `duha` segelombang Cuypers 2000 dengan `layl/sharh/qadr/bayyinah` di daftar ini).
- **Usulan (rekomendasi):** `mapStatus: "validated"` → `"validatedAttr"` untuk 27 model (+ frasa opener 19 model ×3 bahasa). Komposisi **19/126/57/2**; hero hijau tetap 145, total 204 — tidak ada angka hero berubah. Sisa 19 `validated` selaras penuh (judul tanpa kualifikasi atribusi).
- Alternatif: bila `validated` memang dimaksudkan untuk model cincin P-01, legenda harus menjelaskannya dan `nuh/quraysh/alaq` menjadi pengecualian tercatat — bukti source/opener mendukung validatedAttr.
- Catatan `haqqahCuypers`: tombol ID/EN "…pusat 13–37 (TERVALIDASI)"/"(VALIDATED)" vs AR/judul atribusi — divergensi antar-bahasa, samakan ke atribusi apa pun putusannya.

## B2. Kepala stat1 baru untuk penyeragaman label?
Kepala kini: "model cincin — terbaru (2026-12-09): putusan QS 71 … hijau 144 → 145, DRAF 58 → 57, hero tetap 204 model". Dua irisan audit berbeda penilaian: (i) "terbaru (2026-12-09)" tidak lagi terbaru dan belahan 46/99 tidak pernah tampil di hero (145+57=202, 2 SEBAGIAN tak disebut); (ii) bukan kedaluwarsa — §9A 248 kenaikan hero terakhir dan §9A 255/257/259 eksplisit "tanpa kepala stat1 baru", stat1 tidak pernah menyatakan belahan komposisi.
- **Keputusan:** pertahankan (rekomendasi, sesuai putusan §9A 257/259) atau prepend kepala baru mis. "terbaru: penyeragaman label … komposisi 46 + 99 + 2 + 57 = 204" (19 + 126 bila B1 diterapkan). A15 (sitasi butir 248) aman diterapkan apa pun putusannya.

## B3. `dukhan` — klaim "tidak ada pembanding" bertentangan antar-laporan
- Live ID: "tidak ada pembanding akademik independen untuk skema ini (Appendix A Farrin 2014 tidak memuat QS 44; belum ditemukan pembahasan Cuypers atas QS 44)" EN/AR sepadan.
- Audit putaran pertama + §9A 252: klaim masih benar, Dukhan tanpa pembanding baru. Persiapan Gelombang 17 §1.5: "`dukhan` (Dye & Azaiez 2016 cermin parsial, jahitan beda 1 ayat)" sebagai pembanding yang ada. Nama Dye tidak muncul di standar.
- **Keputusan/verifikasi dulu:** sitasi Dye & Azaiez 2016 dari sumbernya. Bila terbukti → ganti klaim + catat pembanding berbeda, status tetap DRAF. Bila tidak → klaim live dipertahankan dan baris persiapan Gelombang 17 dikoreksi. **Jangan edit sebelum verifikasi.**

## B4. Dua rujukan §9A tak terverifikasi substansi/tanggal
- **B4a preseden butir 28:** `dhariyatSra` ID: "CAVEAT: 123dok adalah cermin pihak ketiga, pengunggah tak terverifikasi (preseden §9A butir 28);" EN/AR sepadan. Teks asli butir 28 hilang dari standar; catatan editorialnya hanya mer ringkas "edisi Arab The Banquet disetujui sebagai primer; berkas Arab itu kemudian terbukti PARSIAL" — tanpa cermin pihak ketiga. Rujukan berasal dari §9A 70 ("preseden §9A butir 28 (edisi Arab Banquet via almuslih.org) berlaku analog"), jadi nomor bukan karangan, substansi tak terverifikasi. Usulan redaksi jujur tersedia (rujuk butir 70 + nyatakan teks butir 28 hilang) — perlu putusan apakah presedennya dipertahankan/diganti dasar.
- **B4b tanggal butir 70:** artifact menyebut kenaikan atribusi `dhariyatSra` 2026-12-01 (10 kemunculan pola tanggal+butir 70 di `dhariyat`/`dhariyatSra`, 3 bahasa); standar §9A 70 hanya memuat "DITERAPKAN ke live 2026-12-02". Tak terverifikasi apakah 2026-12-01 tanggal keputusan sah yang tak tercatat — putuskan sebelum mengganti.

## B5. Judul mixed tanpa label SEBAGIAN (opsional)
`nur` (mixedLabel khusus 6/8 ✓) dan `muminun` (badge generik 5/8 ✓) judulnya tanpa "(SEBAGIAN TERVALIDASI)"; badge memikul status. Tambah label judul = kerapian, bukan koreksi kebenaran.

---

## Masih benar — jangan diubah
- Analisis individual QS 87, 88, 90, 92, 105–109, 111, 112 dan rasional 7/8 pasangan belum terbaca (halaman tak terlihat terpetakan); anotasi §9A 258 jujur.
- "Revisi 2018 belum terverifikasi" QS 81–84, QS 93–104, QS 113 (`falaq`): benar — pratinjau/scan hanya bab 85–92 dan 105–112.
- `kawthar` Divine Speech belum dibaca + disp6: benar penuh (scan UCR bukan Divine Speech). `ikhlasCuypers` ILL butir 11: benar.
- Pembuka `tariq/fajr/shams/nasr` yang diralat ekor catatan sendiri: pembaca utuh tidak disesatkan (penyelarasan opsional, kecuali A1/A4).
- `draftReason` "Primer akademik belum dibaca penuh": redaksi "penuh" sudah tepat untuk keadaan parsial.
- Jumlah 204, L1 43+7, QS 1 pengecualian, Marasid 92/114, Gharnathi 113, 7 lapisan: benar. Frasa "TIDAK DIBAGI" 0× di artifact (ketiadaan istilah §9A 238, bukan klaim usang).

## Metode & batas
Tiga irisan paralel: (1) hitungan/rujukan/tanggal, (2) klaim belum-dibaca/ILL/pembanding, (3) keselarasan label + prosa. Live artifact diparse programatik (204 model, title/source/modelNote ID/EN/AR; I18N 401 kunci ×3). Kutipan di atas persis dari live; usulan EN/AR yang hanya disebut "sepadan/cerminkan" perlu dirumuskan koordinator saat penerapan — tidak ada terjemahan dikarang di laporan ini. S2 key/429 dari brief tugas, belum ada di §9A.
