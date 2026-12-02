# Validasi Lanjutan — Tim E (Terjemahan): Butir 10 + Butir 16

**Tugas:** Putaran lanjutan validasi lab geometri Al-Qur'an, butir 10 (terjemahan segmen model baru QS 69 + QS 74) dan butir 16 (D §2(a)/(b): mikro Week 5 §8 yang tertinggal).
**Tanggal kerja:** 2026-12-01 (sesi subagen Tim E; pemeriksaan web 2026-12-02 ~01:55 UTC).
**Pemeriksa:** subagen Tim E — terjemahan.
**Status berkas ini:** DOSSIER KERJA + PAYLOAD EDIT. **Tidak ada edit yang diterapkan ke prototipe live oleh tim ini** — lihat §8 (artifact.edit tidak tersedia bagi subagen ini; 7 payload edit di §4 siap diterapkan parent/agen ber-akses artifact).
**Standar:** `standar-korpus.md` §9/§9A (penomoran lanjut dari 65 — lihat §7; **tidak ada** entri §9A baru yang ditulis ke standar karena belum ada putusan pengguna); §10 (Kemenag 2019 + Saheeh International dikunci; edisi Saheeh masih DRAF).
**Metode:** pola Week 5 (`hidden_files/cek-terjemahan-minggu5.md`): ID dicek ke Kemenag 2019 (Redaksi B, cetak 2019 — BUKAN Redaksi A 2002 / Quran.com resource 33), EN dicek ke Saheeh International (Quran.com API resource 20). Saksi digital BUKAN buku fisik — verifikasi akhir tetap salinan fisik pengguna; butir yang tidak dapat dipastikan ditandai ⚠.

**Catatan penting tentang `trans` kedua model ini:** `trans` tiap segmen adalah **ringkasan isi (DRAF), BUKAN terjemahan ayat verbatim** (dinyatakan eksplisit di payload gelombang 2 dan di modelNote kedua model). Maka yang diperiksa di sini adalah **kesesuaian makna** tiap ringkasan terhadap saksi (bukan keverbatim-an kata-per-kata), mengikuti preseden Week 5 §7.1 (tulisan lab dinilai kewajaran maknanya, bukan verbatim). Koreksi hanya diterapkan bila ringkasan **menyatakan makna yang bertentangan** dengan saksi — bukan bila sekadar memilih diksi lain yang semakna.

## Ringkasan putusan

| Butir | Hasil |
|---|---|
| 10 — QS 69 `haqqahCuypers` (10 segmen × ID/EN = 20 string) | **14 COCOK, 6 TIDAK COCOK** (ID 3, EN 3) — 6 koreksi TERBUKTI, payload di §4 (K-69-1 s.d. K-69-6) |
| 10 — QS 74 `muddaththirCuypers` (12 segmen × ID/EN = 24 string) | **23 COCOK, 1 TIDAK COCOK** (ID 1, EN 0) — 1 koreksi TERBUKTI, payload di §4 (K-74-1) |
| 10 — total | **37 / 44 COCOK; 7 koreksi terbukti** (ID 4, EN 3). Tidak ada perubahan `ar`, tidak ada perubahan struktur/hitungan model |
| 16 — 100:8 "pada" vs "kepada" harta | **Mayoritas ditentukan: "pada" (10 saksi digital vs 2)** — prototipe SUDAH memakai "pada" + ⚠ (§9A butir 36); **tidak ada edit**. Kunci akhir tetap butuh cek visual hlm. 599 (tugas pengguna) |
| 16 — 105:5 "(Allah)" ada/tidak | **Mayoritas ditentukan: TANPA "(Allah)" (10 saksi digital vs 1)** — prototipe SUDAH memakai tanpa "(Allah)" + ⚠ (§9A butir 36); **tidak ada edit**. Kunci akhir tetap butuh cek visual hlm. 601 (tugas pengguna) |

---

## §1 — Saksi yang dipakai (butir 10)

### 1.1 Saksi ID — Kemenag 2019

| Saksi | URL verbatim | Cakupan yang dipakai |
|---|---|---|
| Situs resmi Kemenag (Bimas Islam) QS 69 | `https://bimasislam.kemenag.go.id/al-quran/al-haqqah` | QS 69:1–52 lengkap (dibaca 2026-12-02 01:55 UTC) |
| Situs resmi Kemenag (Bimas Islam) QS 74 | `https://bimasislam.kemenag.go.id/al-quran/al-muddassir` | QS 74:1–56 lengkap (dibaca 2026-12-02 01:55 UTC). Catatan: slug yang benar `al-muddassir` (bukan `al-muddaththir` — slug itu 404 di bimasislam maupun simbi) |
| Situs resmi Kemenag (Simbi) QS 69 — cermin Bimas | `https://simbi.kemenag.go.id/al-quran/al-haqqah` | QS 69:1–52 lengkap; teks identik dengan Bimas |
| equran.id QS 69 | `https://equran.id/surat/69` | Hanya ay. 1–5 yang terambil dari ekstraksi (cukup untuk 69:5: "dibinasakan dengan suara yang sangat keras") |
| equran.id QS 74 | `https://equran.id/surat/74` | Hanya ay. 1–5 yang terambil dari ekstraksi |
| OCR cetak 2019 (archive.org, `_djvu.txt`) | `https://archive.org/stream/2019-al-quran-dan-terjemahnya-edisi-2019/2019%20-%20Al-Qur%27an%20dan%20Terjemahnya_djvu.txt` | Ditemukan: 74:25 "Ini tidak lain kecuali perkataan manusia." (L187955); 105:5 "sehingga Dia (Allah) menjadikan mereka" (L195341); 100:8 "Sesungguhnya cintanya kepada harta" (L194977). **Tidak** ditemukan bersih: 69:5 ("suara yang sangat keras" — 0 hasil; OCR wilayah Juz 29 sangat berisik, kolom tercampur) dan 69:33/52 ("Maha Agung"/"Mahaagung" — 0 hasil di wilayah QS 69; "Mahaagung" hanya ditemukan di L174309/L174615/L185357, yaitu surah lain). Ketidakditemuan ini dicatat apa adanya — bukan bukti ketiadaan di buku cetak |

**Kunci kekuatan saksi** (lanjutan Week 5): **✓✓** = OCR cetak + situs resmi/equran.id sepakat; **✓** = situs resmi + equran.id sepakat (OCR tidak terbaca bersih); **(situs)** = hanya situs resmi.

### 1.2 Saksi EN — Saheeh International

| Saksi | URL verbatim | Cakupan |
|---|---|---|
| Quran.com API v4, resource 20, QS 69 | `https://api.quran.com/api/v4/quran/translations/20?chapter_number=69` | QS 69:1–52 lengkap (dibaca 2026-12-02 01:55 UTC) |
| Quran.com API v4, resource 20, QS 74 | `https://api.quran.com/api/v4/quran/translations/20?chapter_number=74` | QS 74:1–56 lengkap (dibaca 2026-12-02 01:55 UTC) |

Caveat Week 5 tetap berlaku: edisi Saheeh masih DRAF (standar §10); saksi adalah resource 20 sebagaimana disajikan Quran.com saat ini. Perbedaan ejaan "Allah" (ringkasan lab) vs "Allāh" (API) adalah varians ortografis, **bukan** mismatch — tidak dikoreksi.

### 1.3 Yang BUKAN saksi 2019 (hanya diagnostik / kontrol negatif)

- **myislam.org** (`https://myislam.org/id/surat-al-muddassir/`): teks "Kemenag RI"-nya memakai bacaan pra-2019 pada QS 74 (mis. 74:1 "Wahai orang yang berkemul (berselimut)!"; 74:16 "Tidak bisa!"; 74:19 "maka celakalah dia!"; 74:24 "hanyalah sihir"; 74:31 "Dan yang Kami jadikan penjaga neraka itu hanya dari malaikat" tanpa "Kami tidak menentukan bilangan mereka itu, kecuali sebagai cobaan" — bandingkan Bimas 74:31 yang memuat klausul cobaan itu). **Tidak dipakai sebagai saksi 2019.** Namun untuk 74:24–25 ia sepakat dengan Bimas ("Ini hanyalah perkataan manusia") — dicatat sebagai koroborasi sekunder saja.
- **Quran.com API resource 33** — Redaksi A / "keluarga A", BUKAN saksi 2019 (Week 5 §2.4/§6). Hanya dipakai di butir 16 sebagai saksi digital tambahan dengan label jujur (lihat §6).
- **AlQuranCloud / quran-uthmani — TIDAK dipakai** (larangan standar). **Tatweel Quran.com — TIDAK disalin.**

### 1.4 Teks `trans` yang diperiksa (sumber)

Teks lama tiap segmen dikutip dari berkas payload gelombang 2 (yang diterapkan verbatim ke prototipe live 2026-12-01, hero 112 → 114; §9A butir 38): `hidden_files/payload-prototipe-qs69-cuypers-2026-12-01.md` §2 dan `hidden_files/payload-prototipe-qs74-cuypers-2026-12-01.md` §2. **Caveat:** tim ini tidak dapat membaca prototipe live (artifact.inspect tidak tersedia bagi subagen ini — lihat §8); jangkar diasumsikan sama dengan payload karena gelombang 2 menerapkan payload "salin apa adanya" dan memverifikasi live. **Agen yang menerapkan §4 WAJIB memeriksa tiap jangkar cocok dengan live sebelum mengedit** (bila jangkar tidak cocok, jangan edit — laporkan).

---

## §2 — Per segmen: QS 69 `haqqahCuypers` (MIDÉO 39)

Saksi ID: Bimas QS 69 (situs resmi) + Simbi (identik) + equran.id (ay. 1–5). Saksi EN: API resource 20 QS 69. Status: **COCOK** = makna ringkasan sesuai saksi; **TIDAK COCOK** = ringkasan menyatakan makna yang bertentangan dengan saksi.

### P1 — 69:1–3 (Passage judul)

- **Lama ID:** "Al-Haqqah — apakah al-Haqqah itu, dan tahukah kamu apakah al-Haqqah itu? (ay. 1–3). (Ringkasan isi — DRAF)"
- **Saksi ID:** 69:1 "Al-Ḥāqqah (hari Kiamat yang pasti datang)."; 69:2 "Apakah al-Ḥāqqah itu?"; 69:3 "Tahukah kamu apakah al-Ḥāqqah itu?" ✓
- **Status ID: COCOK.**
- **Lama EN:** "Al-Ḥāqqa — what is al-Ḥāqqa, and what will make you know what al-Ḥāqqa is? (vv. 1–3). (Content summary — DRAFT)"
- **Saksi EN:** "The Inevitable Reality — What is the Inevitable Reality? And what can make you know what is the Inevitable Reality?"
- **Status EN: COCOK** (pilihan transliterasi "al-Ḥāqqa" vs "the Inevitable Reality" adalah gaya ringkasan, bukan kesalahan).

### A1 — 69:4–7 (Thamud, 'Ad)

- **Lama ID:** "Thamud dan 'Ad mendustakan al-Qari'ah; mereka dibinasakan dengan petir dan angin yang dahsyat (ay. 4–7). (Ringkasan isi — DRAF)"
- **Saksi ID:** 69:4 "(Kaum) Samud dan 'Ad telah mendustakan al-Qāri'ah (hari Kiamat yang menggetarkan hati)."; 69:5 "Adapun (kaum) Samud, mereka telah dibinasakan dengan suara yang sangat keras,"; 69:6 "sedangkan (kaum) 'Ad telah dibinasakan dengan angin topan yang sangat dingin." (Bimas + equran.id sepakat untuk 69:5.)
- **Status ID: TIDAK COCOK.** "Petir" (kilat/halilintar) bukan padanan 69:5: Arab *al-ṭāghiyah* dirender Kemenag 2019 "suara yang sangat keras" dan Saheeh "overpowering [blast]". Kata Arab untuk petir/halilintar adalah *ṣāʿiqah*, yang tidak dipakai ayat ini. "Angin yang dahsyat" untuk 'Ad dapat diterima (69:6 *rīḥ ṣarṣar ʿātiyah* = angin topan yang sangat dingin / violent wind).
- **Keputusan: KOREKSI (K-69-1).**
- **Lama EN:** "Thamūd and ʿĀd denied al-Qāriʿa; they were destroyed by the thunderbolt and the furious wind (vv. 4–7). (Content summary — DRAFT)"
- **Saksi EN:** 69:5 "So as for Thamūd, they were destroyed by the overpowering [blast]."; 69:6 "And as for ʿAad, they were destroyed by a screaming, violent wind".
- **Status EN: TIDAK COCOK.** "Thunderbolt" bertentangan dengan Saheeh "overpowering [blast]". "Furious wind" semakna dengan "screaming, violent wind" — dipertahankan.
- **Keputusan: KOREKSI (K-69-2).**

### A2 — 69:8 (pertanyaan di pusat)

- **Lama ID:** "Maka adakah kamu melihat seorang pun yang tersisa dari mereka? (ay. 8). (Ringkasan isi — DRAF)"
- **Saksi ID:** 69:8 "Adakah kamu melihat seorang pun yang masih tersisa di antara mereka?" ✓
- **Status ID: COCOK.**
- **Lama EN:** "So do you see any survivor left of them? (v. 8). (Content summary — DRAFT)"
- **Saksi EN:** 69:8 "Then do you see of them any remains?"
- **Status EN: COCOK.**

### A3 — 69:9–12 (Fir'aun; bahtera)

- **Lama ID:** "Fir'aun dan kaum-kaum sebelumnya mendurhakai utusan Tuhan mereka; bahtera Nuh menjadi pengingat (ay. 9–12). (Ringkasan isi — DRAF)"
- **Saksi ID:** 69:9–10 "Fir'aun dan orang-orang yang sebelumnya … Mereka mendurhakai utusan Tuhannya, lalu Dia menyiksa mereka dengan siksaan yang sangat keras."; 69:11–12 "Kami membawa (nenek moyang)-mu ke dalam (bahtera) yang berlayar … agar Kami jadikan (peristiwa) itu sebagai peringatan bagi kamu". ✓
- **Status ID: COCOK.**
- **Lama EN:** "Pharaoh and the peoples before him disobeyed the messenger of their Lord; Noah's Ark became a reminder (vv. 9–12). (Content summary — DRAFT)"
- **Saksi EN:** 69:9–10 "And there came Pharaoh and those before him and the overturned cities with sin. And they disobeyed the messenger of their Lord…"; 69:11–12 "We carried you [i.e., your ancestors] in the sailing ship … That We might make it for you a reminder…".
- **Status EN: COCOK.**

### B1 — 69:13–18 (sangkakala; langit terbelah)

- **Lama ID:** "Bila sangkakala ditiup sekali tiupan, bumi dan gunung diangkat lalu dihancurkan; langit terbelah, malaikat di sisinya (ay. 13–18). (Ringkasan isi — DRAF)"
- **Saksi ID:** 69:13 "Apabila sangkakala ditiup dengan sekali tiupan"; 69:14 "dan bumi serta gunung-gunung diangkat lalu dibenturkan dengan sekali benturan,"; 69:16 "Langit juga terbelah karena pada hari itu ia rapuh."; 69:17 "Para malaikat berada di berbagai penjurunya (langit). … delapan malaikat menjunjung 'Arasy (singgasana) Tuhanmu…". ✓ ("Dihancurkan" adalah parafrasa longgar dari "dibenturkan" — semakna dalam konteks ini; bukan kesalahan.)
- **Status ID: COCOK.**
- **Lama EN:** "When the trumpet is blown with one blast, the earth and mountains are lifted and crushed; the heaven splits, the angels at its sides (vv. 13–18). (Content summary — DRAFT)"
- **Saksi EN:** 69:13 "Then when the Horn is blown with one blast"; 69:14 "And the earth and the mountains are lifted and leveled with one blow"; 69:16 "And the heaven will split [open]…"; 69:17 "And the angels are at its edges. And there will bear the Throne of your Lord above them, that Day, eight [of them]."
- **Status EN: COCOK** ("crushed" ≈ "leveled with one blow" sebagai ringkasan).

### B2 — 69:19–32 (kitab kanan vs kiri)

- **Lama ID:** "Siapa yang diberi kitabnya di tangan kanan bergembira; siapa yang diberi di tangan kiri menyesal dan diseret ke Neraka (ay. 19–32). (Ringkasan isi — DRAF)"
- **Saksi ID:** 69:19–24 (kanan: gembira, surga); 69:25–29 (kiri: menyesal — "Seandainya saja aku tidak diberi catatan amalku… Hartaku sama sekali tidak berguna bagiku. Kekuasaanku telah hilang dariku."); 69:30–31 "(Allah berfirman,) 'Tangkap dia lalu belenggu tangannya ke lehernya. Kemudian, masukkan dia ke dalam (neraka) Jahim.'"
- **Status ID: COCOK** (dengan catatan §5: "diseret ke Neraka" adalah parafrasa longgar dari "tangkap–belenggu–masukkan ke dalam Jahim" / Saheeh "Seize him and shackle him. Then into Hellfire drive him" — "drive" ≈ menggiring; "diseret" tidak mengubah makna pokok. Tidak dikoreksi — lihat §5 butir (a).)
- **Lama EN:** "Whoever is given his book in his right hand rejoices; whoever is given it in his left hand regrets and is dragged to the Fire (vv. 19–32). (Content summary — DRAFT)"
- **Saksi EN:** 69:19–24 (kanan); 69:25–29 (kiri); 69:30–31 "[Allāh will say], 'Seize him and shackle him. Then into Hellfire drive him.'"
- **Status EN: COCOK** (catatan yang sama: "dragged" ≈ "drive him" sebagai ringkasan).

### B3 — 69:33–37 (durhaka: tak beriman, tak memberi makan)

- **Lama ID:** "Ia dahulu tidak beriman kepada Allah Yang Maha Besar dan tidak menganjurkan memberi makan orang miskin (ay. 33–37). (Ringkasan isi — DRAF)"
- **Saksi ID:** 69:33 "Sesungguhnya dia tidak beriman kepada Allah Yang Maha Agung."; 69:34 "Dia juga tidak mendorong (orang lain) untuk memberi makan orang miskin."; 69:35–37 (tidak ada teman setia; makanan hanya darah dan nanah; hanya pendosa yang memakannya).
- **Status ID: TIDAK COCOK.** "Maha Besar" vs Kemenag 2019 "Maha Agung" untuk *al-ʿAẓīm* di ayat ini — "Maha Besar" adalah bacaan lama (pra-2019) yang bocor ke ringkasan, pola yang sama dengan temuan Week 5 §6. (Catatan cakupan §5 butir (b): ringkasan hanya merangkum 33–34; 35–37 tidak tercakup.)
- **Keputusan: KOREKSI (K-69-3).**
- **Lama EN:** "He did not believe in God the Great and did not urge feeding the poor (vv. 33–37). (Content summary — DRAFT)"
- **Saksi EN:** 69:33 "Indeed, he did not used to believe in Allāh, the Most Great,"; 69:34 "Nor did he encourage the feeding of the poor."
- **Status EN: TIDAK COCOK.** Saheeh memakai "the Most Great", bukan "the Great". (Ejaan "Allah" dipertahankan mengikuti konvensi lab; hanya "Most" yang ditambahkan.)
- **Keputusan: KOREKSI (K-69-4).**

### A'1 — 69:38–43 (sumpah; Qur'an perkataan utusan mulia)

- **Lama ID:** "Aku bersumpah demi yang kamu lihat dan yang tidak kamu lihat: Qur'an ini perkataan utusan yang mulia, dari Tuhan semesta alam (ay. 38–43). (Ringkasan isi — DRAF)"
- **Saksi ID:** 69:38–39 "Maka, Aku bersumpah demi apa yang kamu lihat dan demi apa yang tidak kamu lihat,"; 69:40 "sesungguhnya ia (Al-Qur'an) itu benar-benar wahyu (yang diturunkan kepada) Rasul yang mulia."; 69:41–42 (bukan perkataan penyair / tukang tenung); 69:43 "(Al-Qur'an itu) diturunkan dari Tuhan semesta alam." ✓
- **Status ID: COCOK** (catatan cakupan §5 butir (b): 41–42 tidak diringkas).
- **Lama EN:** "I swear by what you see and what you do not see: this Qur'an is the word of a noble messenger, from the Lord of the worlds (vv. 38–43). (Content summary — DRAFT)"
- **Saksi EN:** 69:38–39 "So I swear by what you see / And what you do not see"; 69:40 "[That] indeed, it [i.e., the Qur'ān] is the word of a noble Messenger."; 69:41–42 (bukan perkataan penyair / tukang tenung); 69:43 "[It is] a revelation from the Lord of the worlds."
- **Status EN: COCOK** (catatan cakupan yang sama).

### A'2 — 69:44–47 (ancaman hipotetis)

- **Lama ID:** "Seandainya ia mengada-adakan perkataan atas Kami, Kami pegang tangan kanannya dan Kami putuskan urat nadinya (ay. 44–47). (Ringkasan isi — DRAF)"
- **Saksi ID:** 69:44 "Sekiranya dia (Nabi Muhammad) mengada-adakan sebagian saja perkataan atas (nama) Kami,"; 69:45 "niscaya Kami benar-benar menyiksanya dengan penuh kekuatan." (Kemenag 2019 merender *la-akhadhnā minhu bil-yamīn* secara non-harfiah; ringkasan mengikuti makna harfiah Arab/Saheeh — dapat diterima sebagai ringkasan); 69:46 "Kemudian, Kami benar-benar memotong urat nadinya."; 69:47 (tidak ada yang dapat menghalangi).
- **Status ID: COCOK.**
- **Lama EN:** "Had he invented sayings against Us, We would have seized him by the right hand and cut his life-artery (vv. 44–47). (Content summary — DRAFT)"
- **Saksi EN:** 69:44 "And if he [i.e., Muḥammad] had made up about Us some [false] sayings,"; 69:45 "We would have seized him by the right hand;"; 69:46 "Then We would have cut from him the aorta."
- **Status EN: COCOK.**

### A'3 — 69:48–52 (penutup; pengingat)

- **Lama ID:** "Sungguh Qur'an ini pengingat bagi orang bertakwa; maka sucikanlah nama Tuhanmu Yang Maha Besar (ay. 48–52). (Ringkasan isi — DRAF)"
- **Saksi ID:** 69:48 "Sesungguhnya ia (Al-Qur'an itu) benar-benar suatu pelajaran bagi orang-orang yang bertakwa."; 69:49–51 (ada pendusta; penyesalan bagi kafir; kebenaran yang meyakinkan); 69:52 "Maka, bertasbihlah dengan (menyebut) nama Tuhanmu Yang Maha Agung."
- **Status ID: TIDAK COCOK.** "Maha Besar" vs Kemenag 2019 "Maha Agung" (sama seperti B3). "Sucikanlah" untuk *sabbiḥ* TIDAK dikoreksi: Kemenag 2019 sendiri memakai "Sucikanlah nama Tuhanmu…" untuk kata kerja yang sama di 87:1 — parafrasa yang sah; hanya superlatifnya yang salah.
- **Keputusan: KOREKSI (K-69-5, hanya "Maha Besar" → "Maha Agung").**
- **Lama EN:** "Truly this Qur'an is a reminder for the God-fearing; so glorify the name of your Lord, the Great (vv. 48–52). (Content summary — DRAFT)"
- **Saksi EN:** 69:48 "And indeed, it [i.e., the Qur'ān] is a reminder for the righteous."; 69:52 "So exalt the name of your Lord, the Most Great."
- **Status EN: TIDAK COCOK.** "the Great" vs Saheeh "the Most Great".
- **Keputusan: KOREKSI (K-69-6).**

---

## §3 — Per segmen: QS 74 `muddaththirCuypers` (StRBS 37)

Saksi ID: Bimas QS 74 (situs resmi) + equran.id (ay. 1–5). Saksi EN: API resource 20 QS 74.

### A1 — 74:1–7 (perintah bangkit)

- **Lama ID:** "Perintah kepada Nabi yang berselimut: bangkit, beri peringatan, agungkan Tuhanmu (ay. 1–7). (Ringkasan isi — DRAF)"
- **Saksi ID:** 74:1 "Wahai orang yang berselimut (Nabi Muhammad),"; 74:2 "bangunlah, lalu berilah peringatan!"; 74:3 "Tuhanmu, agungkanlah!"; 74:4–7 (bersihkan pakaian; tinggalkan yang keji; jangan memberi demi balasan lebih; bersabarlah). ✓ (ringkasan parsial — 74:4–7 tidak diringkas; lihat §5 butir (b).)
- **Status ID: COCOK.**
- **Lama EN:** "Command to the enwrapped Prophet: rise, warn, magnify your Lord (vv. 1–7). (Content summary — DRAFT)"
- **Saksi EN:** 74:1 "O you who covers himself [with a garment],"; 74:2 "Arise and warn."; 74:3 "And your Lord glorify."; 74:4–7 (purify clothing; avoid uncleanliness; do not confer favor to acquire more; be patient).
- **Status EN: COCOK.**

### A2 — 74:8–10 (sangkakala)

- **Lama ID:** "Bila sangkakala ditiup — hari yang berat bagi orang kafir (ay. 8–10). (Ringkasan isi — DRAF)"
- **Saksi ID:** 74:8 "Apabila sangkakala ditiup,"; 74:9 "hari itulah hari yang sulit,"; 74:10 "(yang) tidak mudah bagi orang-orang kafir." ✓
- **Status ID: COCOK.**
- **Lama EN:** "When the trumpet is blown — a hard day for the disbelievers (vv. 8–10). (Content summary — DRAFT)"
- **Saksi EN:** 74:8 "And when the trumpet is blown,"; 74:9 "That Day will be a difficult day"; 74:10 "For the disbelievers - not easy."
- **Status EN: COCOK.**

### A3 — 74:11–15 (orang yang diberi nikmat lalu tamak)

- **Lama ID:** "«Biarkan Aku» menghadapi orang yang Kuciptakan sendirian, yang diberi harta dan anak lalu masih tamak (ay. 11–15). (Ringkasan isi — DRAF)"
- **Saksi ID:** 74:11 "Biarkanlah Aku (yang bertindak) terhadap orang yang Aku ciptakan dia dalam kesendirian."; 74:12 "Aku beri dia kekayaan yang berlimpah,"; 74:13 "anak-anak yang selalu bersamanya,"; 74:14 "dan Aku beri dia kelapangan (hidup) seluas-luasnya."; 74:15 "Kemudian, dia ingin sekali agar Aku menambahnya." ✓
- **Status ID: COCOK.**
- **Lama EN:** "“Leave Me” to deal with the one I created alone, given wealth and children yet still coveting more (vv. 11–15). (Content summary — DRAFT)"
- **Saksi EN:** 74:11 "Leave Me with the one I created alone"; 74:12 "And to whom I granted extensive wealth"; 74:13 "And children present [with him]"; 74:14 "And spread [everything] before him, easing [his life]."; 74:15 "Then he desires that I should add more."
- **Status EN: COCOK.**

### B1 — 74:16–23 (penentang ayat-ayat Allah)

- **Lama ID:** "Sekali-kali tidak: ia menentang ayat-ayat Kami, lalu berpikir dan menetapkan (ay. 16–23). (Ringkasan isi — DRAF)"
- **Saksi ID:** 74:16 "Sekali-kali tidak! Sesungguhnya dia telah menentang ayat-ayat Kami (Al-Qur'an)."; 74:17 "Aku akan membebaninya dengan pendakian yang memayahkan."; 74:18 "Sesungguhnya dia telah memikirkan dan menetapkan (apa yang ditetapkannya)."; 74:19–23 (binasa; memikirkan; berwajah masam; berpaling dan sombong). ✓
- **Status ID: COCOK.**
- **Lama EN:** "No indeed: he opposed Our signs, then pondered and decided (vv. 16–23). (Content summary — DRAFT)"
- **Saksi EN:** 74:16 "No! Indeed, he has been toward Our verses obstinate."; 74:17 "I will cover him with arduous torment."; 74:18 "Indeed, he thought and deliberated."; 74:19–23 ("may he be destroyed [for] how he deliberated"; frowned; turned back and was arrogant).
- **Status EN: COCOK.**

### B2 — 74:24–25 (pernyataan kafir) — SATU-SATUNYA KESALAHAN QS 74

- **Lama ID:** "Ia berkata: ini tidak lain sihir yang dipelajari, dan bukan perkataan manusia — melainkan perkataan manusia (ay. 24–25). (Ringkasan isi — DRAF)"
- **Saksi ID:** 74:24 "Lalu, dia berkata, '(Al-Qur'an) ini tidak lain, kecuali sihir yang dipelajari (dari orang-orang terdahulu)."; 74:25 "Ini tidak lain kecuali perkataan manusia." (Bimas.) **OCR cetak 2019 mengonfirmasi 74:25: ". Ini tidak lain kecuali perkataan manusia." (djvu L187955).** myislam (kontrol negatif, pra-2019) juga: 74:24 "(Al-Qur`an) ini hanyalah sihir yang dipelajari (dari orang-orang dahulu)."; 74:25 "Ini hanyalah perkataan manusia."
- **Status ID: TIDAK COCOK — kesalahan nyata (self-contradiction).** Ringkasan menulis "dan bukan perkataan manusia — melainkan perkataan manusia": klausa pertama menyangkal, klausa kedua menegaskan hal yang sama — kalimat itu bertentangan dengan dirinya sendiri dan dengan semua saksi. Yang benar menurut saksi: perkataan itu "tidak lain … perkataan manusia" (tanpa penyangkalan). Diduga salah ketik/penyalinan saat penyusunan ringkasan (kemungkinan kontaminasi dari 69:41–42 "bukanlah perkataan seorang penyair" — dugaan saja, tidak dibuktikan).
- **Keputusan: KOREKSI (K-74-1).**
- **Lama EN:** "He said: this is nothing but sorcery handed down, the word of a human being (vv. 24–25). (Content summary — DRAFT)"
- **Saksi EN:** 74:24 "And said, 'This is not but magic imitated [from others]."; 74:25 "This is not but the word of a human being.'"
- **Status EN: COCOK** (EN tidak mengandung kontradiksi itu).

### B3 — 74:26–30 (Saqar; sembilan belas)

- **Lama ID:** "Aku akan memasukkannya ke Saqar — di atasnya sembilan belas (ay. 26–30). (Ringkasan isi — DRAF)"
- **Saksi ID:** 74:26 "Aku akan memasukkannya ke dalam (neraka) Saqar."; 74:27 "Tahukah kamu apa (neraka) Saqar itu?"; 74:28–29 (tidak meninggalkan; menghanguskan kulit); 74:30 "Di atasnya ada sembilan belas (malaikat penjaga)." ✓
- **Status ID: COCOK.**
- **Lama EN:** "I shall cast him into Saqar — over it are nineteen (vv. 26–30). (Content summary — DRAFT)"
- **Saksi EN:** 74:26 "I will drive him into Saqar."; 74:27 "And what can make you know what is Saqar?"; 74:28–29 "It lets nothing remain and leaves nothing [unburned], / Altering [i.e., blackening] the skins."; 74:30 "Over it are nineteen [angels]."
- **Status EN: COCOK.**

### X — 74:31 (pusat surah)

- **Lama ID:** "Penjaga Neraka hanyalah malaikat; bilangan mereka ujian bagi orang kafir, keyakinan bagi Ahli Kitab dan orang beriman — «Apakah yang Allah maksud dengan perumpamaan ini?» (ay. 31). (Ringkasan isi — DRAF)"
- **Saksi ID:** 74:31 "Kami tidak menjadikan para penjaga neraka, kecuali para malaikat dan Kami tidak menentukan bilangan mereka itu, kecuali sebagai cobaan bagi orang-orang kafir. (Yang demikian itu) agar orang-orang yang diberi kitab menjadi yakin, orang yang beriman bertambah imannya, orang-orang yang diberi kitab dan orang-orang mukmin itu tidak ragu-ragu, serta orang-orang yang di dalam hatinya ada penyakit dan orang-orang kafir (berkata,) 'Apakah yang dikehendaki Allah dengan (bilangan) ini sebagai suatu perumpamaan?' … Tidak ada yang mengetahui bala tentara Tuhanmu kecuali Dia sendiri. Ia (neraka Saqar itu) tidak lain hanyalah peringatan bagi manusia." ✓
- **Status ID: COCOK.**
- **Lama EN:** "The Fire's guardians are only angels; their number is a trial for the disbelievers, certainty for the People of the Book and the believers — “What does God mean by this parable?” (v. 31). (Content summary — DRAFT)"
- **Saksi EN:** 74:31 "And We have not made the keepers of the Fire except angels. And We have not made their number except as a trial for those who disbelieve - that those who were given the Scripture will be convinced and those who have believed will increase in faith and those who were given the Scripture and the believers will not doubt and that those in whose hearts is disease [i.e., hypocrisy] and the disbelievers will say, 'What does Allāh intend by this as an example?' … And none knows the soldiers of your Lord except Him. And it [i.e., mention of the Fire] is not but a reminder to humanity."
- **Status EN: COCOK.**

### C1 — 74:32–37 (sumpah bulan; peringatan)

- **Lama ID:** "Demi bulan — sungguh Neraka salah satu yang terbesar, peringatan bagi manusia (ay. 32–37). (Ringkasan isi — DRAF)"
- **Saksi ID:** 74:32 "Sekali-kali tidak! Demi bulan,"; 74:33–34 (demi malam; demi subuh); 74:35 "sesungguhnya ia (neraka Saqar itu) benar-benar salah satu (bencana) yang sangat besar,"; 74:36 "sebagai peringatan bagi manusia,"; 74:37 "(yaitu) bagi siapa di antara kamu yang ingin maju (meraih kebajikan) atau mundur (dengan berbuat maksiat)." ✓
- **Status ID: COCOK.**
- **Lama EN:** "By the moon — truly the Fire is one of the greatest, a warning to humankind (vv. 32–37). (Content summary — DRAFT)"
- **Saksi EN:** 74:32 "No! By the moon."; 74:33–34 "And [by] the night when it departs. / And [by] the morning when it brightens,"; 74:35 "Indeed, it [i.e., the Fire] is of the greatest [afflictions]."; 74:36 "As a warning to humanity"; 74:37 "To whoever wills among you to proceed or stay behind."
- **Status EN: COCOK.**

### C2a — 74:38–42 (tiap jiwa tergadai)

- **Lama ID:** "Tiap jiwa tergadai oleh apa yang dikerjakannya — kecuali golongan kanan, yang bertanya tentang para pendosa (ay. 38–42). (Ringkasan isi — DRAF)"
- **Saksi ID:** 74:38 "Setiap orang bertanggung jawab atas apa yang telah ia lakukan,"; 74:39 "kecuali golongan kanan,"; 74:40–42 "berada di dalam surga yang mereka saling bertanya tentang (keadaan) para pendurhaka, 'Apa yang menyebabkan kamu masuk ke dalam (neraka) Saqar?'" ✓ ("Tergadai" = *rahīnah*; Kemenag merender "bertanggung jawab" — semakna sebagai ringkasan.)
- **Status ID: COCOK.**
- **Lama EN:** "Every soul is held in pledge by what it earned — except the companions of the right, who ask about the sinners (vv. 38–42). (Content summary — DRAFT)"
- **Saksi EN:** 74:38 "Every soul, for what it has earned, will be retained."; 74:39 "Except the companions of the right,"; 74:40–42 "[Who will be] in gardens, questioning each other / About the criminals, / [And asking them], 'What put you into Saqar?'"
- **Status EN: COCOK.**

### C2b — 74:43–47 (pengakuan pendosa)

- **Lama ID:** "Mereka menjawab: kami dahulu bukan orang yang salat, tidak memberi makan orang miskin, dan mendustakan Hari Pembalasan (ay. 43–47). (Ringkasan isi — DRAF)"
- **Saksi ID:** 74:43 "Mereka menjawab, 'Dahulu kami tidak termasuk orang-orang yang melaksanakan salat"; 74:44 "dan kami (juga) tidak memberi makan orang miskin."; 74:45 "Bahkan, kami selalu berbincang (untuk tujuan yang batil) bersama para pembincang,"; 74:46 "dan kami selalu mendustakan hari Pembalasan,"; 74:47 "hingga datang kepada kami kematian." ✓
- **Status ID: COCOK** (catatan cakupan §5 butir (b): ay. 45 "berbincang untuk tujuan yang batil" tidak diringkas).
- **Lama EN:** "They answer: we were not among those who prayed, we did not feed the poor, and we denied the Day of Recompense (vv. 43–47). (Content summary — DRAFT)"
- **Saksi EN:** 74:43 "They will say, 'We were not of those who prayed,"; 74:44 "Nor did we used to feed the poor."; 74:45 "And we used to enter into vain discourse with those who engaged [in it],"; 74:46 "And we used to deny the Day of Recompense"; 74:47 "Until there came to us the certainty [i.e., death].'"
- **Status EN: COCOK** (catatan cakupan yang sama).

### C2c — 74:48–53 (syafaat tak berguna; keledai lari)

- **Lama ID:** "Syafaat para pemberi syafaat tak berguna bagi mereka; mereka berpaling seperti keledai liar lari dari singa (ay. 48–53). (Ringkasan isi — DRAF)"
- **Saksi ID:** 74:48 "Maka, tidak berguna lagi bagi mereka syafaat (pertolongan) dari para pemberi syafaat."; 74:49 "Lalu, mengapa mereka (orang-orang kafir) berpaling dari peringatan (Allah)"; 74:50–51 "seakan-akan mereka keledai liar yang terkejut lari dari singa."; 74:52–53 (ingin lembaran terbuka; tidak takut akhirat). ✓
- **Status ID: COCOK.**
- **Lama EN:** "The intercession of intercessors will not benefit them; they turn away like wild onagers fleeing a lion (vv. 48–53). (Content summary — DRAFT)"
- **Saksi EN:** 74:48 "So there will not benefit them the intercession of [any] intercessors."; 74:49 "Then what is [the matter] with them that they are, from the reminder, turning away."; 74:50–51 "As if they were alarmed donkeys. / Fleeing from a lion?"; 74:52–53 (desire scriptures spread about; do not fear the Hereafter).
- **Status EN: COCOK.**

### C3 — 74:54–56 (penutup)

- **Lama ID:** "Sungguh ini peringatan — siapa menghendaki mengambil pelajaran; hanya Allah yang berhak ditakuti dan mengampuni (ay. 54–56). (Ringkasan isi — DRAF)"
- **Saksi ID:** 74:54 "Sekali-kali tidak! Sesungguhnya (Al-Qur'an) itu adalah suatu peringatan."; 74:55 "Siapa yang berkehendak tentu mengambil pelajaran darinya."; 74:56 "Mereka tidak akan mengambil pelajaran darinya (Al-Qur'an), kecuali (jika) Allah menghendakinya. Dialah yang (kita) patut bertakwa kepada-Nya dan yang berhak memberi ampunan." ✓ ("Hanya" pada "hanya Allah yang berhak ditakuti" adalah penegasan ringkasan atas *huwa ahlu al-taqwā* — tidak mengubah makna pokok; lihat §5 butir (a).)
- **Status ID: COCOK.**
- **Lama EN:** "Truly this is a reminder — whoever wills may take heed; only God is worthy of fear and of forgiveness (vv. 54–56). (Content summary — DRAFT)"
- **Saksi EN:** 74:54 "No! Indeed, it [i.e., the Qur'ān] is a reminder."; 74:55 "Then whoever wills will remember it."; 74:56 "And they will not remember except that Allāh wills. He is worthy of fear and adequate for [granting] forgiveness."
- **Status EN: COCOK.**

---

## §4 — Payload edit: 7 koreksi TERBUKTI (butir 10)

**Cara pakai:** satu edit `artifact.edit` per koreksi pada slug `prototipe-geometri-al-qur-an`, mengganti `old_text` → `new_text` persis seperti di bawah (termasuk tanda "(Ringkasan isi — DRAF)" / "(Content summary — DRAFT)"). **Verifikasi jangkar dulu:** tiap `old_text` diverifikasi muncul **tepat 1×** dalam gabungan blok model kedua payload gelombang 2 (diuji 2026-12-01, lihat §8) — tetapi agen yang menerapkan **wajib memeriksa ulang kecocokan dengan live** sebelum mengedit. Bila jangkar tidak cocok dengan live, JANGAN edit — laporkan.

**Cakupan edit:** hanya field `trans.id` / `trans.en`. **Tidak ada** perubahan `ar` (Arab byte-identik Tanzil — tidak disentuh), tidak ada perubahan `theme`/`note`/`title`/`source`/`modelNote`, tidak ada perubahan struktur segmen, `pivotIndex`, `mirror`, atau hitungan model (hero tetap 117; RING_MODELS tetap 117 kunci — koreksi ini tidak menambah/menghapus model).

### K-69-1 — QS 69 A1, ID ("petir" → "suara yang sangat keras")

- **old_text:** `Thamud dan 'Ad mendustakan al-Qari'ah; mereka dibinasakan dengan petir dan angin yang dahsyat (ay. 4–7). (Ringkasan isi — DRAF)`
- **new_text:** `Thamud dan 'Ad mendustakan al-Qari'ah; mereka dibinasakan dengan suara yang sangat keras dan angin yang dahsyat (ay. 4–7). (Ringkasan isi — DRAF)`
- **Bukti:** Kemenag 2019 69:5 "dibinasakan dengan suara yang sangat keras" (Bimas + equran.id); Saheeh "overpowering [blast]". "Petir" = *ṣāʿiqah*, tidak ada di ayat ini.

### K-69-2 — QS 69 A1, EN ("thunderbolt" → "overpowering blast")

- **old_text:** `Thamūd and ʿĀd denied al-Qāriʿa; they were destroyed by the thunderbolt and the furious wind (vv. 4–7). (Content summary — DRAFT)`
- **new_text:** `Thamūd and ʿĀd denied al-Qāriʿa; they were destroyed by the overpowering blast and the furious wind (vv. 4–7). (Content summary — DRAFT)`
- **Bukti:** Saheeh 69:5 "destroyed by the overpowering [blast]".

### K-69-3 — QS 69 B3, ID ("Maha Besar" → "Maha Agung")

- **old_text:** `Ia dahulu tidak beriman kepada Allah Yang Maha Besar dan tidak menganjurkan memberi makan orang miskin (ay. 33–37). (Ringkasan isi — DRAF)`
- **new_text:** `Ia dahulu tidak beriman kepada Allah Yang Maha Agung dan tidak menganjurkan memberi makan orang miskin (ay. 33–37). (Ringkasan isi — DRAF)`
- **Bukti:** Kemenag 2019 69:33 "Sesungguhnya dia tidak beriman kepada Allah Yang Maha Agung." (Bimas; Simbi identik). "Maha Besar" adalah bacaan lama yang bocor ke ringkasan.

### K-69-4 — QS 69 B3, EN ("God the Great" → "Allah, the Most Great")

- **old_text:** `He did not believe in God the Great and did not urge feeding the poor (vv. 33–37). (Content summary — DRAFT)`
- **new_text:** `He did not believe in Allah, the Most Great, and did not urge feeding the poor (vv. 33–37). (Content summary — DRAFT)`
- **Bukti:** Saheeh 69:33 "he did not used to believe in Allāh, the Most Great". Ejaan "Allah" mengikuti konvensi lab (bukan "Allāh").

### K-69-5 — QS 69 A'3, ID ("Maha Besar" → "Maha Agung")

- **old_text:** `Sungguh Qur'an ini pengingat bagi orang bertakwa; maka sucikanlah nama Tuhanmu Yang Maha Besar (ay. 48–52). (Ringkasan isi — DRAF)`
- **new_text:** `Sungguh Qur'an ini pengingat bagi orang bertakwa; maka sucikanlah nama Tuhanmu Yang Maha Agung (ay. 48–52). (Ringkasan isi — DRAF)`
- **Bukti:** Kemenag 2019 69:52 "Maka, bertasbihlah dengan (menyebut) nama Tuhanmu Yang Maha Agung." (Bimas; Simbi identik). "Sucikanlah" dipertahankan (Kemenag memakai "Sucikanlah nama Tuhanmu…" untuk *sabbiḥ* di 87:1).

### K-69-6 — QS 69 A'3, EN ("the Great" → "the Most Great")

- **old_text:** `Truly this Qur'an is a reminder for the God-fearing; so glorify the name of your Lord, the Great (vv. 48–52). (Content summary — DRAFT)`
- **new_text:** `Truly this Qur'an is a reminder for the God-fearing; so glorify the name of your Lord, the Most Great (vv. 48–52). (Content summary — DRAFT)`
- **Bukti:** Saheeh 69:52 "So exalt the name of your Lord, the Most Great."

### K-74-1 — QS 74 B2, ID (hapus kontradiksi "bukan … — melainkan …")

- **old_text:** `Ia berkata: ini tidak lain sihir yang dipelajari, dan bukan perkataan manusia — melainkan perkataan manusia (ay. 24–25). (Ringkasan isi — DRAF)`
- **new_text:** `Ia berkata: ini tidak lain sihir yang dipelajari, dan tidak lain perkataan manusia (ay. 24–25). (Ringkasan isi — DRAF)`
- **Bukti:** Kemenag 2019 74:25 "Ini tidak lain kecuali perkataan manusia." (Bimas; **OCR cetak 2019 L187955 mengonfirmasi kalimat yang sama**; myislam: "Ini hanyalah perkataan manusia."). Ringkasan lama menyangkal lalu menegaskan hal yang sama — kontradiksi internal yang tidak ada di saksi mana pun.

---

## §5 — Yang TIDAK dikoreksi (dicatat, bukan diedit)

**(a) Parafrasa longgar yang semakna — dibiarkan:**
- QS 69 B2 ID/EN "diseret/dragged ke Neraka" (69:30–31: "Tangkap … belenggu … masukkan dia ke dalam (neraka) Jahim" / Saheeh "Seize him and shackle him. Then into Hellfire drive him") — "drive" ≈ menggiring; "diseret" tidak mengubah makna pokok.
- QS 69 B1 ID "dihancurkan" (69:14 "dibenturkan dengan sekali benturan") dan EN "crushed" (Saheeh "leveled with one blow") — semakna sebagai ringkasan.
- QS 69 A'2 ID "Kami pegang tangan kanannya" (69:45 Kemenag 2019 merender non-harfiah "niscaya Kami benar-benar menyiksanya dengan penuh kekuatan") — ringkasan mengikuti makna harfiah Arab/Saheeh ("We would have seized him by the right hand"); sah.
- QS 74 C3 ID/EN "hanya Allah yang berhak ditakuti / only God is worthy of fear" (74:56 "Dialah yang (kita) patut bertakwa kepada-Nya") — penegasan ringkasan atas *huwa ahlu al-taqwā*; tidak mengubah makna pokok.
- QS 74 C2a ID "tergadai" (74:38 Kemenag "bertanggung jawab"; Arab *rahīnah*) — semakna.

**(b) Cakupan ringkasan yang parsial — dicatat sebagai celah cakupan, BUKAN kesalahan; perlu putusan pengguna bila hendak dilengkapi (§7 usulan 65b):**
- QS 69 B3 (33–37): hanya 33–34 diringkas; 35–37 (tidak ada teman setia; makanan hanya darah dan nanah; hanya pendosa yang memakannya) tidak tercakup.
- QS 69 A'1 (38–43): 41–42 (bukan perkataan penyair / tukang tenung) tidak diringkas.
- QS 69 A'3 (48–52): 49–51 (ada pendusta; penyesalan bagi kafir; kebenaran yang meyakinkan) tidak diringkas.
- QS 74 A1 (1–7): 74:4–7 (bersihkan pakaian; tinggalkan yang keji; jangan memberi demi balasan; bersabarlah) tidak diringkas.
- QS 74 C2b (43–47): ay. 45 ("berbincang untuk tujuan yang batil" / "vain discourse") tidak diringkas.
- Ringkasan boleh memilih (itu sifat ringkasan); kelengkapan per segmen adalah keputusan editorial lab, bukan koreksi validasi. **Rekomendasi tim: biarkan apa adanya untuk saat ini** — melengkapi ringkasan adalah pekerjaan editorial terpisah, bukan koreksi terbukti.

**(c) Diksi yang dipertahankan dengan alasan:**
- QS 69 P1 ID/EN memakai transliterasi "al-Haqqah/al-Ḥāqqa" (saksi ID: "Al-Ḥāqqah (hari Kiamat yang pasti datang)"; saksi EN: "the Inevitable Reality") — gaya ringkasan, sah.
- QS 69 A1 ID "angin yang dahsyat" untuk 'Ad (69:6 "angin topan yang sangat dingin" / "screaming, violent wind") — semakna.

---

## §6 — Butir 16: D §2(a)/(b) — saksi digital tambahan + penentuan mayoritas

**Rujukan awal:** Week 5 §8 (tiga butir mikro; yang relevan di sini (a) 100:8 dan (b) 105:5; (c) 100:11 "Mahateliti" sudah diterapkan/diputuskan — gelombang 1, §9A butir 38, dan BUKAN bagian tugas ini). **Tugas butir 16:** coba selesaikan (a) dan (b) dari saksi digital lain; bandingkan dan tentukan bacaan mayoritas + alasan; bila tetap tidak dapat dipastikan, laporkan terblokir + butuh cek visual hlm. 599/601.

### 6.1 (a) QS 100:8 — "pada harta" vs "kepada harta"

**Saksi Week 5 (dicatat ulang):** "kepada" — OCR cetak 2019 hlm. 599. "pada" — equran.id, lib.stainkepri, quran.arina.id.

**Saksi digital baru putaran ini (dibaca 2026-12-02 ~01:56 UTC):**

| # | Saksi | URL verbatim | Bacaan 100:8 |
|---|---|---|---|
| 1 | Quran.com API v4, resource 33 (Indonesian Islamic Affairs Ministry — **"keluarga A", BUKAN 2019**; Week 5 §6) | `https://api.quran.com/api/v4/quran/translations/33?chapter_number=100` | "dan sesungguhnya cintanya **kepada** harta benar-benar berlebihan." |
| 2 | Aplikita (menyatakan "Teks Arab, terjemahan … versi Kemenag: Kementerian Agama RI") | `https://aplikita.com/quran/al-adiyat/8` | "Sesungguhnya cintanya **pada** harta benar-benar berlebihan." |
| 3 | Santri Online (menyatakan "Teks Arab, Latin, dan terjemah: Kementerian Agama RI (quran.kemenag.go.id)") | `https://app.santrionline.com/al-quran/al-adiyat` | "Sesungguhnya cintanya **pada** harta benar-benar berlebihan." |
| 4 | Al-Quran Digital PDM Kebumen (sumber data: "Kementerian Agama RI (via EQuran.id)") | `https://www.muhammadiyahkebumen.or.id/al-quran/100` | "Sesungguhnya cintanya **pada** harta benar-benar berlebihan." |
| 5 | CMS PKH (melabeli "Terjemah Kemenag 2019") | `https://cmspkh.com/majmuat-lil-munaqosyah/surah-al-adiyat/` | "Sesungguhnya cintanya **pada** harta benar-benar berlebihan." |
| 6 | Rumah Fiqih (melabeli "Kemenag RI 2019") | `https://www.rumahfiqih.com/quran/surat.php?id=100` | "Sesungguhnya cintanya **pada** harta benar-benar berlebihan." |
| 7 | Rumah Fiqih, halaman per-ayat (melabeli "Kemenag RI 2019") | `https://www.rumahfiqih.com/hal/600` | "Sesungguhnya cintanya **pada** harta benar-benar berlebihan." |
| 8 | Media Pustaka | `https://mediapustaka.com/1081/bacaan-surat-al-adiyat-arab-latin.html` | "Sesungguhnya cintanya **pada** harta benar-benar berlebihan." |
| 9 | Scribd, dokumen "Harta dan Pengelolaannya dalam Al-Qur'an" (mengutip "(Kemenag, 2019)") | `https://id.scribd.com/document/785577133/Harta-Dan-Pengelolaan-Dalam-Surah-Al-Kafi-46` | "Sesungguhnya cintanya **pada** harta benar-benar berlebihan." (dikutip "(Kemenag, 2019)") |
| 10 | Litequran.net | `https://litequran.net/al-adiyat/8` | "Sesungguhnya cintanya **pada** harta benar-benar berlebihan." |
| 11 | Doa Hari Ini (terjemahan ay. 8) | `https://www.doahariini.com/alquran/al-adiyat/` | "Sesungguhnya cintanya **pada** harta benar-benar berlebihan." |

**Catatan pemisah:** Tafsir Ringkas Kemenag (prosa tafsir, BUKAN terjemahan ayat) memakai "kepada" — litequran.net / doahariini.com, Tafsir Ringkas 100:8: "Dan sesungguhnya cintanya kepada harta benar-benar berlebihan." Prosa tafsir tidak dihitung sebagai saksi terjemahan; dicatat agar tidak tertukar.

**Verifikasi ulang OCR cetak putaran ini:** frasa "cintanya kepada harta" **dikonfirmasi ada** di teks OCR (`_djvu.txt` L194977: "Sesungguhnya cintanya kepada harta Ai 3 ea NRC") — Week 5 tidak salah kutip.

**Hitungan:** "pada" = 10 saksi digital baru + 3 saksi Week 5 (equran.id, lib.stainkepri, quran.arina.id) = **13** (sumber no. 6 dan 7 di atas adalah dua halaman situs yang sama — dihitung sebagai 1 situs bila dihitung per-situs: **12 situs**). "kepada" = OCR cetak 2019 + resource 33 = **2**.

**Penentuan mayoritas: "pada harta". Alasan:**
1. Mayoritas digital telak (12–13 vs 2), termasuk dua situs yang secara eksplisit melabeli teksnya "Kemenag 2019" (cmspkh, rumahfiqih) dan garis keturunan situs resmi (santrionline menyatakan sumbernya quran.kemenag.go.id; equran.id adalah cermin data yang sama).
2. Saksi "kepada" yang terkuat — OCR cetak — adalah satu baris OCR; galat mikro OCR terdokumentasi di berkas yang sama (Week 5 §8 mencatat preseden QS 2:2: cetak djvu "orang yang" vs situs "orang-orang yang"; OCR wilayah Juz 30 berisik: kata terpenggal, tanda hubung hilang).
3. Saksi "kepada" kedua — resource 33 — sudah ditetapkan Week 5 §6 sebagai "keluarga A" (bukan 2019, bukan 2002 murni): 100:6-nya "sungguh, manusia itu sangat ingkar, (tidak bersyukur)" bukan 2019; "kepada"-nya sangat mungkin warisan pra-2019, bukan saksi independen untuk edisi 2019.

**Status akhir butir (a): MAYORITAS DITENTUKAN ("pada"), TETAP ⚠ UNTUK PENGUNCIAN AKHIR.** Alasan kehati-hatian: saksi-saksi digital "pada" kemungkinan besar menurun dari SATU berkas digital yang sama (data quran.kemenag.go.id), sehingga hitungan 12–13 bukan 12 saksi independen; satu-satunya saksi yang menunjuk ke buku cetak (OCR) justru membaca "kepada". Hanya cek visual hlm. 599 buku cetak fisik yang dapat memutus apakah ini perbedaan nyata cetak-vs-digital atau galat OCR. **Prototipe sudah memakai "pada" + ⚠** (Week 5 §5.1 diterapkan per §9A butir 36) — **tidak ada edit dari butir ini.**

### 6.2 (b) QS 105:5 — "(Allah)" ada/tidak

**Saksi Week 5 (dicatat ulang):** "(Allah)" — OCR cetak 2019 hlm. 601. Tanpa "(Allah)" — simbi (situs resmi), equran.id, asro.net.

**Saksi digital baru putaran ini (dibaca 2026-12-02 ~01:56 UTC):**

| # | Saksi | URL verbatim | Bacaan 105:5 |
|---|---|---|---|
| 1 | Simbi Kemenag (situs resmi) — dibaca ulang putaran ini | `https://simbi.kemenag.go.id/al-quran/al-fil` | "sehingga Dia menjadikan mereka seperti daun-daun yang dimakan (ulat)." — **tanpa "(Allah)"** |
| 2 | Al-Qur'an Digital STAIN Kepri | `https://lib.stainkepri.ac.id/quran/surah.php?nomor=105` | "sehingga Dia menjadikan mereka seperti daun-daun yang dimakan (ulat)." — **tanpa** |
| 3 | QuranMu Digital (Muhammadiyah) | `https://quran.muhammadiyah.or.id/al-fil` | "sehingga Dia menjadikan mereka seperti daun-daun yang dimakan (ulat)." — **tanpa** |
| 4 | Aplikita | `https://aplikita.com/quran/al-fil/5` | "sehingga Dia menjadikan mereka seperti daun-daun yang dimakan (ulat)." — **tanpa** |
| 5 | Al-Quran Digital PDM Kebumen (via EQuran.id) | `https://www.muhammadiyahkebumen.or.id/al-quran/105` | "sehingga Dia menjadikan mereka seperti daun-daun yang dimakan (ulat)." — **tanpa** |
| 6 | Media Pustaka | `https://mediapustaka.com/1058/bacaan-surat-al-fil-arab-latin.html` | "Sehingga Dia menjadikan mereka seperti daun-daun yang dimakan (ulat)." — **tanpa** |
| 7 | Kemenag Kab. Magelang (domain resmi kemenag.go.id, artikel mengutip QS 105:1–5 verbatim) | `https://magelang.kemenag.go.id/kemudahan-di-balik-kesulitan/` | "…sehingga Dia menjadikan mereka seperti daun-daun yang dimakan (ulat)." — **tanpa** |
| 8 | Quran.com API v4, resource 33 ("keluarga A", bukan 2019) | `https://api.quran.com/api/v4/quran/translations/33?chapter_number=105` | "sehingga mereka dijadikan-Nya seperti daun-daun yang dimakan (ulat)." — **tanpa "(Allah)"** (tetapi redaksi pasif "dijadikan-Nya", bukan 2019) |
| 9 | Tafsirweb (kutipan terjemahan ay. 5) | `https://tafsirweb.com/13042-surat-al-fil-ayat-5.html` | "Lalu Dia menjadikan mereka seperti daun-daun yang dimakan (ulat)." — **tanpa** (redaksi "Lalu", bukan 2019) |
| 10 | TafsirQuran.id (Terjemahan Kompleks Raja Fahd) | `https://www.tafsirquran.id/al-fil/5` | "lalu Dia menjadikan mereka seperti daun-daun yang dimakan (ulat)." — **tanpa** (bukan Kemenag 2019; hanya menunjukkan "(Allah)" tidak ada di terjemahan lain) |

**Verifikasi ulang OCR cetak putaran ini:** frasa "sehingga Dia (Allah) menjadikan mereka" **dikonfirmasi ada** di teks OCR (`_djvu.txt` L195341) — Week 5 tidak salah kutip.

**Hitungan:** tanpa "(Allah)" = 10 saksi digital baru (no. 1–7 adalah 7 saksi garis Kemenag 2019; no. 8–10 garis lain, tetap tanpa "(Allah)") + 3 saksi Week 5 (simbi — sama dengan no. 1 di atas; equran.id; asro.net) = **10 saksi unik**. Dengan "(Allah)" = OCR cetak 2019 saja = **1**.

**Penentuan mayoritas: TANPA "(Allah)". Alasan:**
1. Mayoritas digital bulat (10 vs 1), termasuk situs resmi Kemenag (simbi) dan sebuah artikel domain resmi kemenag.go.id yang mengutip seluruh QS 105:1–5 verbatim tanpa "(Allah)".
2. Tidak satu pun saksi digital — dari garis Kemenag 2019 maupun garis lain (resource 33, Kompleks Raja Fahd) — yang memuat "(Allah)".
3. Satu-satunya saksi "(Allah)" adalah satu baris OCR; OCR berkas ini terdokumentasi berisik (kata terpenggal lintas baris, "sedahsyatdahsyatnya", "Our'an").

**Status akhir butir (b): MAYORITAS DITENTUKAN (tanpa "(Allah)"), TETAP ⚠ UNTUK PENGUNCIAN AKHIR.** Alasan kehati-hatian yang sama seperti (a): saksi digital kemungkinan satu garis keturunan; satu-satunya saksi cetak (OCR) membaca "(Allah)" — dan tidak seperti "kepada/pada", "(Allah)" adalah penyisipan satu kata utuh dalam kurung, yang lebih sulit dijelaskan sebagai galat OCR karakter-per-karakter (meskipun OCR dapat menggabungkan baris catatan kaki/teks). Hanya cek visual hlm. 601 buku cetak fisik yang memutusnya. **Prototipe sudah memakai tanpa "(Allah)" + ⚠** (Week 5 §5.1 diterapkan per §9A butir 36) — **tidak ada edit dari butir ini.**

### 6.3 Ringkasan butir 16

| Butir | Mayoritas saksi digital | Skor | Prototipe saat ini | Edit? | Kunci akhir |
|---|---|---|---|---|---|
| 100:8 | "pada harta" | 12–13 vs 2 | "pada" + ⚠ (sudah, §9A 36) | Tidak | Butuh cek visual hlm. 599 (pengguna) |
| 105:5 | tanpa "(Allah)" | 10 vs 1 | tanpa "(Allah)" + ⚠ (sudah, §9A 36) | Tidak | Butuh cek visual hlm. 601 (pengguna) |

**Catatan untuk dossier Week 5:** temuan §6.1–6.2 di atas juga dicatat sebagai §10 tambahan di `hidden_files/cek-terjemahan-minggu5.md` (tugas ini meminta pencatatan di dossier Week 5).

---

## §7 — Daftar putusan untuk pengguna (penomoran lanjut dari 65)

**Belum diputuskan — JANGAN ditulis sebagai DISETUJUI di `standar-korpus.md` §9A sebelum pengguna memutuskan.** Satu rekomendasi per butir.

### Usulan 65 — Terapkan 7 koreksi `trans` QS 69/74 (butir 10; payload §4)

- **Isi:** terapkan K-69-1 s.d. K-69-6 + K-74-1 ke prototipe (`artifact.edit`, satu edit per koreksi; verifikasi jangkar live dulu; lalu `node --check`, Arab byte-identik Tanzil, hitungan model tidak berubah).
- **Rekomendasi tim: TERAPKAN.** Alasan: ketujuh koreksi terbukti terhadap saksi primer (Kemenag 2019 situs resmi + Saheeh resource 20; K-74-1 bahkan dikonfirmasi OCR cetak 2019). Satu di antaranya (K-74-1) adalah kontradiksi internal kalimat; dua di antaranya (K-69-1/K-69-2) adalah kesalahan makna ("petir/thunderbolt" vs "suara/blast"); empat sisanya menyelaraskan superlatif dengan saksi ("Maha Agung"/"the Most Great").
- **Bila disetujui, teks §9A yang diusulkan (butir 65):** "Koreksi terjemahan segmen model baru QS 69/74 (DISETUJUI pengguna <tanggal>): 7 koreksi `trans` diterapkan (QS 69: 6 — A1 'petir/thunderbolt' → 'suara yang sangat keras/overpowering blast', B3 + A'3 'Maha Besar/the Great' → 'Maha Agung/the Most Great'; QS 74: 1 — B2 ID kontradiksi 'bukan perkataan manusia — melainkan perkataan manusia' → 'tidak lain perkataan manusia'); `node --check` lolos; Arab byte-identik Tanzil; hero tetap 117. Ringkasan tetap DRAF (bukan terjemahan ayat verbatim). Dossier: `hidden_files/validasi-lanjutan-tim-E-terjemahan.md` §2–§4."

### Usulan 65b — Celah cakupan ringkasan (§5 butir (b)) — TIDAK MENDESAK, opsional

- **Isi:** lengkapi 6 ringkasan parsial (QS 69 B3 ay. 35–37; QS 69 A'1 ay. 41–42; QS 69 A'3 ay. 49–51; QS 74 A1 ay. 4–7; QS 74 C2b ay. 45) agar tiap segmen merangkum seluruh rentang `ref`-nya.
- **Rekomendasi tim: TANGGUHKAN (biarkan apa adanya untuk saat ini).** Alasan: ringkasan boleh memilih; melengkapi adalah pekerjaan editorial terpisah, bukan koreksi validasi; tidak ada kesalahan makna yang diperbaiki. Bila pengguna menghendaki, kerjakan sebagai tugas editorial berikutnya.

### Usulan 66 — Pertahankan bacaan mayoritas butir 16 + tugas cek visual ke pengguna

- **Isi:** (a) 100:8 pertahankan "pada harta" di prototipe (sudah ada + ⚠); (b) 105:5 pertahankan tanpa "(Allah)" di prototipe (sudah ada + ⚠); kunci akhir keduanya menunggu cek visual buku cetak fisik hlm. 599 (100:8) dan hlm. 601 (105:5) oleh pengguna.
- **Rekomendasi tim: PERTAHANKAN bacaan mayoritas + SERAHKAN cek visual ke pengguna.** Alasan: mayoritas saksi digital kini telak dan beralasan (§6.1: 12–13 vs 2; §6.2: 10 vs 1, termasuk situs resmi Kemenag); tetapi satu-satunya saksi cetak (OCR) menyelisihi keduanya, dan saksi digital kemungkinan satu garis keturunan — voting mayoritas tidak dapat menggantikan mata yang melihat halaman cetak (preseden QS 2:2, Week 5 §8).
- **Bila disetujui, teks §9A yang diusulkan (butir 66):** "Mikro Week 5 §8 (DISETUJUI pengguna <tanggal>): bacaan mayoritas dipertahankan — 100:8 'pada harta' (12–13 saksi digital vs OCR cetak + resource 33 'kepada'), 105:5 tanpa '(Allah)' (10 vs 1 OCR cetak); kunci akhir tetap menunggu cek visual hlm. 599/601 oleh pengguna. Dossier: `hidden_files/validasi-lanjutan-tim-E-terjemahan.md` §6 + `hidden_files/cek-terjemahan-minggu5.md` §10."

---

## §8 — Verifikasi + batasan pelaksanaan

### Verifikasi yang sudah lolos (tim ini, pada salinan scratch — BUKAN pada prototipe live)

| Pemeriksaan | Hasil |
|---|---|
| Tiap `old_text` §4 muncul tepat 1× dalam gabungan blok model payload gelombang 2 | **7/7 tepat 1×** (diuji program, 2026-12-01) |
| `node --check` atas blok model terkoreksi (salinan scratch `/tmp/timE-corrected.js`) | **Lolos** |
| Field `ar` sebelum vs sesudah koreksi (salinan scratch) | **0 perbedaan** — Arab tidak disentuh; byte-identik Tanzil terjaga (tidak ada teks Arab baru) |
| Hitungan model | **Tidak berubah** — 7 edit hanya mengganti isi string `trans`; tidak ada penambahan/penghapusan model, segmen, `pivotIndex`, atau `mirror` (hero tetap 117) |
| Saksi ID QS 69/74 | Situs resmi Kemenag (Bimas + Simbi) dibaca penuh; equran.id ay. 1–5; OCR cetak dipakai untuk 74:25 (L187955) |
| Saksi EN QS 69/74 | Quran.com API resource 20, kedua surah lengkap |
| Saksi butir 16 | 100:8: 11 saksi digital baru + verifikasi ulang OCR L194977; 105:5: 10 saksi digital baru + verifikasi ulang OCR L195341 |

### Batasan / yang TIDAK dilakukan tim ini

1. **`artifact.edit` TIDAK tersedia bagi subagen ini.** Namespace `artifact` yang berhasil dimuat hanya berisi `restore`/`share`/`unshare` — fungsi `edit`/`inspect`/`status`/`create` tidak ada dalam toolset sesi ini. Karena itu **tidak ada edit yang diterapkan ke prototipe live**; §4 adalah payload siap-pakai (jangkar terverifikasi 1× pada payload gelombang 2) untuk diterapkan parent/agen ber-akses artifact. Ini adalah satu-satunya penyimpangan dari instruksi tugas ("terapkan … lewat artifact.edit") dan semata-mata karena keterbatasan tool — bukan karena bukti kurang.
2. **Teks live prototipe tidak dapat dibaca langsung** (tanpa `artifact.inspect`); jangkar §4 bersandar pada payload gelombang 2 yang diterapkan verbatim + diverifikasi live saat itu (§9A butir 38). Agen penerap wajib memeriksa ulang tiap jangkar terhadap live.
3. **Tidak ada perubahan status DRAF → TERVALIDASI** dari pekerjaan ini. Ketujuh koreksi adalah koreksi isi ringkasan DRAF; ringkasan tetap DRAF. Tidak ada perubahan ambang §9.
4. **Tidak ada** sentuhan ke dossier Ali 'Imran / korpus utama, tidak ada push GitHub, tidak ada email, tidak ada Agent37 (jam gratis habis s.d. 7 Des 2026 — dipatuhi; cross-check yang dipakai di sini adalah saksi primer langsung, bukan model lain).
5. **Tidak ada** entri §9A baru yang ditulis ke `standar-korpus.md` (menunggu putusan pengguna atas usulan 65/65b/66 di §7).

---

*Akhir dossier Tim E. Payload §4 siap diterapkan; usulan §7 menunggu putusan pengguna.*
