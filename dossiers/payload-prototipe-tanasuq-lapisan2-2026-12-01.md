# Payload Penerapan Prototipe — §9A Butir 33: Tanasuq Lapisan 2 (isi DRAF → TERVALIDASI atribusi)

**Keputusan:** pengguna DISETUJUI 2026-12-01 14:13 PST (§9A butir 33). **Dokumen ini hanya spesifikasi — JANGAN diterapkan dari sini; penerapan oleh parent via artifact.edit setelah cross-check Gemini (prompt: `hidden_files/prompt-crosscheck-gemini-fase3-tanasuq.md`).**
**Salinan referensi yang dibaca:** `/home/hatch/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` (HANYA BACA; diverifikasi mengandung penanda "ringkasan lab — DRAF": 114 kemunculan, `grep -c || true`). **Dossier:** `hidden_files/ekstraksi-tanasuq-isi-tautan.md` (564 baris, dibaca penuh). **Standar:** `standar-korpus.md` §9A butir 33.

## 0. Ringkasan perubahan (hanya butir 33 — tanpa perubahan status lain)

- Status **isi** Lapisan 2 berubah: DRAF → **TERVALIDASI (atribusi)** — 112/113 pasangan terverifikasi dari primer ed. Dar al-Fadilah 2002, dengan pengecualian (a)–(g) tercatat.
- Status **lapisan** Lapisan 2 TIDAK berubah: sudah TERVALIDASI sebagai lapisan (badge `layVal` tetap "TERVALIDASI").
- Tautan **49→50 tetap tercatat kosong** (pengecualian (a)) — tidak ada entri Qaf.
- **Tidak ada** perubahan hitungan model (hero tetap 111), tidak ada perubahan status Lapisan 1, 3, 4, 5, 6, 7, dan tidak ada perubahan pada kartu Cuypers (lapisan 113↔114 di sana tetap apa adanya).

## 1. Situs edit (12 string, 3 blok × 4 kemunculan)

Setiap blok ada di **4 tempat**: teks fallback HTML + 3 entri kamus i18n (ID / EN / AR). Keempatnya WAJIB diubah serentak agar tampilan konsisten di ketiga bahasa.

| # | Blok | Fallback HTML | i18n ID | i18n EN | i18n AR |
|---|---|---|---|---|---|
| 1 | Kartu Lapisan 2, `<ul data-i18n-html="lay2">`, butir `<li><b>Status:</b>…` | baris 766 | baris 1168 (`lay2`) | baris 1273 (`lay2`) | baris 1378 (`lay2`) |
| 2 | Catatan kaki lapisan, `<p data-i18n-html="layFoot">` | baris 1004 | baris 1191 (`layFoot`) | baris 1296 (`layFoot`) | baris 1401 (`layFoot`) |
| 3 | Daftar sumber, butir Tanasuq dalam `note2` | baris ~1096 (di dalam `<li>Al-Suyuti, <i>Tanasuq…`) | baris 1160 (`note2`) | baris 1265 (`note2`) | baris 1370 (`note2`) |

Nomor baris dari salinan referensi per 2026-12-01; verifikasi ulang dengan grep sebelum edit (`grep -n "isi tiap kaitan\|belum diekstrak\|sumber Lapisan 2" index.html`).

## 2. Blok 1 — Kartu Lapisan 2 (`lay2`, butir Status)

### 2a. String saat ini — PERSIS (ID, fallback baris 766 = i18n ID baris 1168)

```html
<li><b>Status:</b> TERVALIDASI sebagai lapisan antar-surah — primer Arabnya dibaca langsung (usul.ai ed. 'Ata + Shamela, alsunniah.com/book/8953). Isi tiap kaitan (113 pasangan) tetap <b>DRAF</b> sampai diekstrak satu per satu — kecuali kaitan 113–114 yang kini <b>SUDAH diekstrak</b> (Tanasuq hlm. 173 &amp; 180; dicatat sebagai lapisan pasangan al-Mu'awwidhatayn TERVALIDASI (atribusi) pada kartu Cuypers di bawah).</li>
```

String saat ini — PERSIS (EN, i18n baris 1273):

```html
<li><b>Status:</b> VALIDATED as an inter-surah layer — the Arabic primary text was read directly (usul.ai, 'Ata ed. + Shamela, alsunniah.com/book/8953). The content of each link (113 pairs) remains <b>DRAFT</b> until extracted one by one — except the 113–114 link, now <b>extracted</b> (Tanasuq pp. 173 &amp; 180; recorded as the VALIDATED (attribution) al-Mu'awwidhatayn pair layer on the Cuypers card below).</li>
```

String saat ini — PERSIS (AR, i18n baris 1378):

```html
<li><b>الحالة:</b> موثّقة بوصفها طبقة بين السور — النص العربي الأولي قُرئ مباشرة (usul.ai تحقيق عطا + الشاملة، alsunniah.com/book/8953). ومحتوى كل رابط (113 زوجًا) يبقى <b>مسودة</b> حتى يُستخرج واحدًا واحدًا — باستثناء رابطة 113–114 <b>المستخرجة الآن</b> (تناسق الدرر ص 173 و180؛ ومدونة طبقةَ زوج المعوذتين الموثّقة (نسبةً) في بطاقة كويبرس أدناه).</li>
```

### 2b. String pengganti — ID

```html
<li><b>Status:</b> TERVALIDASI sebagai lapisan antar-surah — primer Arabnya dibaca langsung (usul.ai ed. 'Ata + Shamela, alsunniah.com/book/8953). Isi tiap kaitan kini <b>TERVALIDASI (atribusi)</b> — 112 dari 113 pasangan terverifikasi dari teks primer ed. Dar al-Fadilah 2002 (tahqiq 'Ata–Ibrahim; reproduksi majles.alukah.net dibaca penuh, dicek silang ke usul.ai per halaman cetak); 145 fragmen ayat yang dikutip Suyuti terkonfirmasi pada ayat yang dirujuk (Tanzil v1.1). Pengecualian tercatat: (a) tautan 49→50 (Hujurat→Qaf) <b>TIDAK ADA isi</b> — tidak ada entri Qaf di edisi ini (terverifikasi 3 jalur); (b) tautan 78→79 (Naba'→Nazi'at) hanya naql Ibn 'Abbas dari naskah "ظ", tanpa "أقول" Suyuti — istinbat muhaqqiq hlm. 150 BUKAN Suyuti; (c) tautan 40→41 s.d. 45→46 (Hawamim) hanya tingkat kelompok dalam entri Ghafir; (d) tautan 102→103 dan 103→104 hanya disebut sepintas dalam entri Takathur, tanpa entri sendiri; (e) tautan 83→84 tanpa isi terpisah; (f) halaman cetak per entri: yang bertanda ★ sudah dipin persis, sisanya interval antar-jangkar (±1–2 hlm); (g) 4 anomali nomor ayat tercatat di dossier §7 (2:229, 3:3, 11:1, 83:1 — "المطففين: 11" adalah kesalahan cetakan sendiri). "TERVALIDASI" di sini berarti atribusi terverifikasi dari primer yang dibaca langsung, bukan kebenaran skema (keputusan pengguna 2026-12-01, §9A butir 33).</li>
```

Catatan: pengecualian (a)–(g) di atas adalah **verbatim dari §9A butir 33** (termasuk redaksi (g) — lihat §6 Ambiguitas butir 1 soal "3 anomali" vs 4 nomor yang didaftar). KOREKSI DITERAPKAN 2026-12-01: (g) diubah 3→4 sesuai §9A butir 33 yang sudah dikoreksi parent (dossier §7: A1–A4 + ambig A5).

### 2c. String pengganti — EN

```html
<li><b>Status:</b> VALIDATED as an inter-surah layer — the Arabic primary text was read directly (usul.ai, 'Ata ed. + Shamela, alsunniah.com/book/8953). The content of each link is now <b>VALIDATED (attribution)</b> — 112 of 113 pairs verified from the primary text, Dar al-Fadilah 2002 edition (tahqiq 'Ata–Ibrahim; the majles.alukah.net reproduction read in full and cross-checked against usul.ai page by page); 145 verse fragments quoted by al-Suyuti confirmed at the cited verses (Tanzil v1.1). Recorded exceptions: (a) link 49→50 (al-Hujurat→Qaf) has <b>NO content</b> — there is no Qaf entry in this edition (verified by three independent routes); (b) link 78→79 (al-Naba'→al-Nazi'at) is only a narration from Ibn 'Abbas, from manuscript "ظ", with no "أقول" by al-Suyuti — the editor's inference on p. 150 is NOT al-Suyuti's; (c) links 40→41 through 45→46 (the Hawamim) are covered only at group level in the Ghafir entry; (d) links 102→103 and 103→104 are only mentioned in passing in the Takathur entry, with no entries of their own; (e) link 83→84 has no separate content; (f) printed page per entry: pages marked ★ are pinned exactly, the rest are intervals between anchors (±1–2 pages); (g) 4 verse-number anomalies are recorded in dossier §7 (2:229, 3:3, 11:1, 83:1 — "al-Muṭaffifīn: 11" is an error of the print edition itself). "VALIDATED" here means verified attribution from a primary text read directly, not the truth of the scheme (user decision 2026-12-01, §9A item 33).</li>
```

### 2d. String pengganti — AR

```html
<li><b>الحالة:</b> موثّقة بوصفها طبقة بين السور — النص العربي الأولي قُرئ مباشرة (usul.ai تحقيق عطا + الشاملة، alsunniah.com/book/8953). ومحتوى كل رابط الآن <b>موثّق (نسبةً)</b> — 112 من 113 زوجًا موثّقة من النص الأولي، طبعة دار الفضيلة 2002 (تحقيق عطا–إبراهيم؛ نسخة majles.alukah.net قُرئت كاملة وقوبلت مع usul.ai صفحةً صفحة)؛ و145 مقطعًا من الآيات التي استشهد بها السيوطي مؤكدة في الآيات المشار إليها (تنزيل v1.1). الاستثناءات المدونة: (أ) رابطة 49←50 (الحجرات←ق) <b>بلا محتوى</b> — لا يوجد مدخل لق في هذه الطبعة (موثّق بثلاث طرق مستقلة)؛ (ب) رابطة 78←79 (النبأ←النازعات) مجرد نقل عن ابن عباس من مخطوطة "ظ"، دون "أقول" للسيوطي — واستنباط المحقق ص 150 ليس من كلام السيوطي؛ (ج) روابط 40←41 إلى 45←46 (الحواميم) مغطاة على مستوى المجموعة فقط في مدخل غافر؛ (د) رابطتا 102←103 و103←104 مذكورتان عرضًا فقط في مدخل التكاثر، دون مدخل مستقل؛ (هـ) رابطة 83←84 بلا محتوى مستقل؛ (و) صفحة الطبعة لكل مدخل: الصفحات المميزة ★ مثبتة بدقة، والباقي فواصل بين مراسٍ (±1–2 صفحة)؛ (ز) 4 شذوذات في أرقام الآيات مدونة في الملف §7 (2:229، 3:3، 11:1، 83:1 — "المطففين: 11" خطأ الطبعة نفسها). "موثّق" هنا يعني نسبة موثّقة من نص أولي مقروء مباشرة، لا صحة المخطط (قرار المستخدم 2026-12-01، §9A بند 33).</li>
```

Catatan AR: arah panah tautan mengikuti konvensi AR yang sudah ada di prototipe (`←`, mis. "84←85" di `layFoot` AR).

## 3. Blok 2 — Catatan kaki lapisan (`layFoot`, klausa Tanasuq saja)

Hanya klausa Tanasuq yang berubah; sisa `layFoot` (Marasid, Cuypers, Lapisan 1, 6, 7) TIDAK disentuh.

### 3a. Klausa saat ini — PERSIS (ID, fallback baris 1004 = i18n ID baris 1191)

```
isi kaitan Tanasuq belum diekstrak satu per satu — kecuali kaitan 113–114 yang kini sudah diekstrak (Tanasuq hlm. 173 & 180),
```

Klausa saat ini — PERSIS (EN, i18n baris 1296):

```
Tanasuq's links are not yet extracted one by one — except the 113–114 link, now extracted (Tanasuq pp. 173 & 180),
```

Klausa saat ini — PERSIS (AR, i18n baris 1401):

```
روابط التناسق لم تُستخرج واحدة واحدة بعد — باستثناء رابطة 113–114 المستخرجة الآن (تناسق الدرر ص 173 و180)،
```

### 3b. Klausa pengganti — ID

```
isi kaitan Tanasuq kini TERVALIDASI (atribusi) — 112 dari 113 pasangan terverifikasi dari primer ed. Dar al-Fadilah 2002, dengan pengecualian tercatat pada kartu Lapisan 2 (tautan 49→50 tanpa isi; 78→79 hanya naql Ibn 'Abbas dari naskah "ظ"; Hawamim 40→41 s.d. 45→46 hanya tingkat kelompok; 102→103 dan 103→104 hanya disebut sepintas; 83→84 tanpa isi terpisah; halaman ★ dipin persis, sisanya interval; anomali nomor ayat tercatat di dossier §7),
```

### 3c. Klausa pengganti — EN

```
the content of Tanasuq's links is now VALIDATED (attribution) — 112 of 113 pairs verified from the Dar al-Fadilah 2002 primary text, with the exceptions recorded on the Layer 2 card (link 49→50 empty; 78→79 only an Ibn 'Abbas narration from manuscript "ظ"; the Hawamim 40→41 through 45→46 at group level only; 102→103 and 103→104 only mentioned in passing; 83→84 with no separate content; ★ pages pinned exactly, the rest intervals; verse-number anomalies recorded in dossier §7),
```

### 3d. Klausa pengganti — AR

```
ومحتوى روابط التناسق الآن موثّق (نسبةً) — 112 من 113 زوجًا موثّقة من النص الأولي بطبعة دار الفضيلة 2002، مع الاستثناءات المدونة في بطاقة الطبقة 2 (رابطة 49←50 فارغة؛ و78←79 مجرد نقل عن ابن عباس من مخطوطة "ظ"؛ والحواميم 40←41 إلى 45←46 على مستوى المجموعة فقط؛ و102←103 و103←104 مذكورتان عرضًا فقط؛ و83←84 بلا محتوى مستقل؛ والصفحات ★ مثبتة بدقة والباقي فواصل؛ وشذوذات أرقام الآيات مدونة في الملف §7)،
```

## 4. Blok 3 — Daftar sumber (`note2`, butir Tanasuq)

Hanya kalimat akhir butir Tanasuq yang berubah; sisa butir (judul, primer yang dibaca) TIDAK disentuh.

### 4a. Kalimat saat ini — PERSIS (ID)

```
— lapisan kini TERVALIDASI sebagai lapisan antar-surah; isi tiap kaitan (113 pasangan) tetap DRAF sampai diekstrak.
```

Kalimat saat ini — PERSIS (EN):

```
— the layer is now VALIDATED as an inter-surah layer; the content of each link (113 pairs) remains DRAFT until extracted.
```

Kalimat saat ini — PERSIS (AR):

```
— والطبقة الآن موثّقة بوصفها طبقة بين السور؛ ومحتوى كل رابط (113 زوجًا) يبقى مسودة حتى يُستخرج.
```

### 4b. Kalimat pengganti — ID

```
— lapisan kini TERVALIDASI sebagai lapisan antar-surah; isi tiap kaitan (113 pasangan) kini TERVALIDASI (atribusi) — 112 pasangan terverifikasi dari primer ed. Dar al-Fadilah 2002, dengan pengecualian tercatat (a)–(g) pada kartu Lapisan 2, termasuk tautan 49→50 tanpa isi (keputusan pengguna 2026-12-01, §9A butir 33).
```

### 4c. Kalimat pengganti — EN

```
— the layer is now VALIDATED as an inter-surah layer; the content of each link (113 pairs) is now VALIDATED (attribution) — 112 pairs verified from the Dar al-Fadilah 2002 primary text, with the exceptions (a)–(g) recorded on the Layer 2 card, including link 49→50 with no content (user decision 2026-12-01, §9A item 33).
```

### 4d. Kalimat pengganti — AR

```
— والطبقة الآن موثّقة بوصفها طبقة بين السور؛ ومحتوى كل رابط (113 زوجًا) الآن موثّق (نسبةً) — 112 زوجًا موثّقة من النص الأولي بطبعة دار الفضيلة 2002، مع الاستثناءات (أ)–(ز) المدونة في بطاقة الطبقة 2، ومنها رابطة 49←50 بلا محتوى (قرار المستخدم 2026-12-01، §9A بند 33).
```

## 5. String badge/hitungan yang menyinggung status Lapisan 2 — TIDAK berubah

| String | Lokasi | Keputusan |
|---|---|---|
| Badge kartu Lapisan 2: `TERVALIDASI` (`layVal`, baris 755) | kartu `#layer-tanasuq` | **TIDAK berubah** — Lapisan 2 sudah TERVALIDASI sebagai lapisan; butir 33 hanya menaikkan status *isi*. |
| `layBadge`: "BUKAN MODEL CINCIN — 5 LAPISAN TERVALIDASI SEBAGAI LAPISAN · 2 LAPISAN DRAF (RANTAI AL-GHARNATHI + PASANGAN 19↔42) · RINCIAN TERTENTU TETAP DRAF" (baris 1162/1267/1372) | header Bagian 3 | **TIDAK berubah** — badge menghitung *lapisan* (5 TERVALIDASI · 2 DRAF), bukan isi tiap kaitan; Lapisan 2 sudah termasuk dalam angka 5 sebelum butir 33. Frasa "RINCIAN TERTENTU TETAP DRAF" tetap benar (mis. daftar pasangan Lapisan 1, Lapisan 6, Lapisan 7 masih DRAF). |
| `stat1` baris 474 (riwayat "koreksi badge lapisan (5 lapisan TERVALIDASI · 2 lapisan DRAF) — §9A butir 31") | hero/stat | **TIDAK berubah** — catatan riwayat butir 31. |
| Kartu Cuypers, butir "Lapisan pasangan QS 113↔114 — al-Mu'awwidhatayn — TERVALIDASI (atribusi)" + kalimat "Isi kaitan 113–114 pada Tanasuq kini SUDAH diekstrak (hlm. 173 & 180)" | kartu `#layer-cuypers` | **TIDAK berubah** — sudah konsisten dengan status baru (113–114 termasuk dalam 112 pasangan terverifikasi); kalimat lama di kartu Lapisan 2 yang menyebut 113–114 sebagai pengecualian kini terserap ke dalam klaim umum 112/113 dan dihapus dari Blok 1 (lihat §2b). |
| `lay2src` ("Sumber: al-Suyuti, *Tanasuq al-Durar…* — primer Arab dibaca langsung: usul.ai (ed. 'Abd al-Qadir Ahmad 'Ata) dan Shamela…") | kartu `#layer-tanasuq`, baris 769/1169/1274/1379 | **TIDAK berubah (wajib)** — sitasi sumber tetap akurat. OPSIONAL (bukan bagian butir 33, putusan parent): tambahkan "ed. Dar al-Fadilah 2002, tahqiq 'Ata–Ibrahim; reproduksi majles.alukah.net dicek silang ke usul.ai" agar selaras dengan dossier — jangan lakukan tanpa keputusan parent. |

## 6. Ambiguitas / hal yang perlu diputuskan parent sebelum/saat penerapan

1. **(g): "3 anomali" vs 4 nomor yang didaftar.** §9A butir 33 menulis "(g) 3 anomali nomor ayat tercatat di dossier §7 (2:229, 3:3, 11:1, 83:1 …)". Dossier §7 sendiri mendaftar **4** anomali bernomor (A1–A4: 2:229, 3:3, 11:1, 83:1) **plus** 1 ambig (A5: "الانشقاق: ٥" — kemungkinan penanda catatan kaki, bukan nomor ayat); dossier §3 juga menulis "3 anomali nomor ayat" padahal §7 berisi 4. Payload ini mereproduksi (g) **verbatim dari §9A** ("3 anomali…") sesuai instruksi tugas, dan TIDAK mengoreksinya diam-diam. Rekomendasi: parent koreksi §9A butir 33 (g) menjadi "4 anomali" (atau "3 anomali + 1 ambig") saat mencatat persetujuan, lalu sesuaikan kata "3" pada string pengganti §2b/§2c/§2d menjadi "4" sebelum penerapan. Bila parent memilih verbatim apa adanya, string di §2 sudah siap pakai. KOREKSI DITERAPKAN 2026-12-01: §9A butir 33 (g) dikoreksi menjadi "4 anomali"; kata "3" pada §2b/§2c/§2d sudah diubah menjadi "4" sebelum penerapan.
2. **Status §9A butir 33 di `standar-korpus.md` masih tertulis "(DIAJUKAN 2026-12-01, menunggu keputusan pengguna…)"** (baris ~323) — persetujuan pengguna 2026-12-01 14:13 PST belum tercatat di berkas itu. Saat penerapan, parent perlu memperbarui baris status butir 33 menjadi DISETUJUI 2026-12-01 14:13 PST (di luar payload prototipe ini, tapi bagian dari penerapan butir 33 yang sama).
3. **Jangkar halaman ★ vs interval "~".** Pengecualian (f) jujur menyatakan sebagian halaman masih interval antar-jangkar (±1–2 hlm); daftar halaman ★ yang dipakai prompt cross-check ada di prompt Gemini butir 21–37. Tidak ada yang perlu dipin sebelum penerapan — (f) sudah mencatatnya.
4. **Kalimat lama 113–114 di kartu Lapisan 2 dihapus.** String pengganti Blok 1 tidak lagi menyebut kaitan 113–114 secara khusus karena kini tercakup klaim umum 112/113; rujukan rincinya (Tanasuq hlm. 173 & 180) tetap hidup di kartu Cuypers. Bila parent ingin kalimat 113–114 dipertahankan eksplisit di kartu Lapisan 2, tambahkan sesudah "(keputusan pengguna 2026-12-01, §9A butir 33)" — bukan bagian dari payload ini.

## 7. Checklist verifikasi sesudah penerapan (untuk parent)

- `grep -c "isi tiap kaitan (113 pasangan) tetap" index.html || true` → **0** (kalimat DRAF lama hilang dari fallback + i18n ID; periksa pula EN "remains <b>DRAFT</b> until extracted" → 0 dan AR "يبقى <b>مسودة</b>" → 0).
- `grep -c "TERVALIDASI (atribusi).*112 dari 113" index.html || true` → **≥1** (ID); padanan EN "112 of 113 pairs verified" ≥1; AR "112 من 113 زوجًا" ≥1.
- `grep -c "49→50" index.html || true` → memuat penanda kosong (a) di kartu Lapisan 2; `grep -c "TIDAK ADA isi" index.html || true` → ≥1.
- `node --check` pada berkas JS prototipe bila berlaku (pola verifikasi lab yang sudah-sudah); hero tetap 111 model; `layBadge` tidak berubah (5 TERVALIDASI · 2 DRAF).
- Tidak ada string lain yang berubah: `git diff` (atau diff salinan) hanya menyentuh 12 string pada §1.
