# Payload — Entri §9A butir 32 ke prototipe geometri (QS 19: sub-model cincin Yahya HO + inventaris mikro HO + label sintesis + catatan ay. 1)

**Tanggal:** 2026-12-01 | **Status:** SIAP TERAPKAN, TERVERIFIKASI PADA SALINAN — **BELUM diterapkan ke prototipe live**
**Alasan:** sesi subagent ini TIDAK memiliki `artifact.edit`; aturan lab melarang edit `index.html` langsung, jadi TIDAK ADA perubahan yang dilakukan pada prototipe live. Yang dilakukan: seluruh edit disiapkan sebagai payload eksak di bawah ini + diverifikasi pada salinan `/home/hatch/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` (salinan ini mutakhir — mengandung penanda "ringkasan lab — DRAF", 114 kemunculan, diverifikasi dengan `grep -c` || true). Agen dengan akses `artifact.edit` tinggal menerapkan operasi-operasi di §2–§7 apa adanya (anchor + jumlah kemunculan sudah dipastikan).

**Keputusan pengguna:** DISETUJUI 2026-12-01 14:13 PST (semua §9A butir 32–36). Cross-check Gemini diminta sebelum penerapan — prompt ada di `prompt-crosscheck-gemini-fase3-qs19.md` (file pendamping).

**File pendukung (di folder yang sama):**
- `prompt-crosscheck-gemini-fase3-qs19.md` — prompt cross-check Gemini (15 klaim)
- `gen-payload-qs19-yahya.py` — generator blok model (semua `ar` diambil langsung dari Tanzil, bukan diketik tangan; blok hasil generator diverifikasi `node --check` + hash — lihat §8)
- `qs19-heavenly-order-parts-2-9.md` — dossier sumber (868 baris; §2 inventaris, §4 cincin Yahya, §10 draf butir 32, §11 hal terbuka)
- `standar-korpus.md` §9A butir 32 — teks keputusan yang diterapkan

**Sumber yang dibaca penuh sebelum membangun payload:** dossier QS 19 HO Parts 2–9 (§2–§5, §10, §11); `standar-korpus.md` §9A butir 32; salinan prototipe (grep + ekstraksi blok `maryamZakaria`, `maryamHO`, `maryamAbdelHaleem`, `MODEL_NAMES`, kamus ID/EN/AR).

---

## KOREKSI PENERAPAN 2026-12-01 (sebelum artifact.edit)

- **Catatan ay. 1 (§4.1 + §6):** per keputusan pengguna 2026-12-01 14:32 PST ("Catat motif rahasia + koreksi rima"), keenam string ay. 1 sudah dikoreksi: motif "rahasia" (Part 11, mengikuti Alhassen 2016, DRAF) dicatat DENGAN koreksi eksplisit bahwa ay. 1 BUKAN satu-satunya ayat tanpa rima iyyā — ay. 34–40 juga tidak berima iyyā (terverifikasi dari Tanzil; cross-check Gemini butir 8 TIDAK COCOK atas klaim keunikan lama). Klaim keunikan yang salah tidak muncul dalam bentuk apa pun.
- **§8.5:** hitungan ar-Raḥmān teresolusi 16× (lihat catatan RESOLUSI di §8.5); tidak ada perubahan prototipe dari resolusi ini.

## 0. TEMUAN POLA — Zakaria ADALAH kunci RING_MODELS tersendiri (bukan sub-struktur)

Pola yang ditiru PERSIS adalah kunci `maryamZakaria` (salinan prototipe, baris 1847):

- Kunci RING_MODELS tersendiri, `pivotIndex: 4`, 9 segmen (A1…A5…A1′), `pair` A/B/C/D/E/D/C/B/A, `lab` A1…A5…A1′, tiap segmen `{ pair, lab, ref, theme:{id,en,ar}, ar, trans:{id,en,ar}, note:{id,en,ar} }`, tanpa `mapStatus` (→ badge DRAF default, sama seperti `maryamNeuwirth`/`maryamCZ`).
- Tombol sendiri sesudah `maryamHO` (`data-model="maryamZakaria"`, `data-i18n="btnMaryamZakaria"`, baris 578), entri sendiri di `MODEL_NAMES`, dan kunci `btnMaryamZakaria` sendiri di kamus ID/EN/AR.
- `modelNote` Zakaria menyebut Yahya sebagai "TIDAK dimasukkan" — kalimat itu kini usang dan WAJIB dikoreksi (§4).

**Konsekuensi untuk butir 32:** sub-model baru `maryamYahyaHO` adalah kunci RING_MODELS baru (5 segmen, `pivotIndex: 2` — indeks 0-based segmen pusat A8 dari 5 segmen), berdampingan dengan Zakaria tanpa digabung, tombol sendiri sesudah tombol Zakaria.

### 0.1 AMBIGUITAS HITUNGAN HERO — baca ini sebelum mengubah angka (temuan verifikasi, BUKAN asumsi)

Hitungan yang ditampilkan ("111") dan hitungan kunci RING_MODELS **tidak sama** di salinan ini:

| Yang dihitung | Hasil verifikasi (salinan, 2026-12-01) |
|---|---|
| Tombol `data-model` (distinct) | **111** |
| Entri `MODEL_NAMES` | **111** |
| Kunci `RING_MODELS` (brace-matched, tanpa duplikat) | **108** |
| Selisih | **3 tombol tanpa definisi RING_MODELS: `duha` (93), `sharh` (94), `tin` (95)** — tombol ada (baris 641–643), kunci tidak ada; `MODEL_NAMES` memuat ketiganya. Klik ketiganya membaca `RING_MODELS[currentModel]` = `undefined` (baris 7662 dst, tanpa guard yang terlihat) — **cacat pra-ada di luar cakupan butir 32, JANGAN diperbaiki dalam entri ini, tapi JANGAN pula mengklaim "111 kunci"**. |

**Maka yang benar setelah entri ini:** tombol distinct **111 → 112**, entri `MODEL_NAMES` **111 → 112**, kunci `RING_MODELS` **108 → 109**, angka hero yang ditampilkan **111 → 112** (angka hero menghitung tombol, bukan kunci). Semua situs di §1 memakai angka tampilan 111 → 112. Tabel validasi Bagian 4 (dibangun dari `Object.keys(RING_MODELS)`, baris 7673) bertambah otomatis 108 → 109 baris — tidak ada edit manual; jadikan itu cek pasca-terap (§9).

---

## 1. ENTRI 0 — Situs hitungan hero 111 → 112 (17 situs)

Ganti angka tampilan di semua situs berikut. Tidak ada situs lain: `grep -n "111 model\|111 models\|111 نموذج\|الـ111\|<b>111</b>"` mengembalikan persis situs-situs ini (ditambah `layFoot`, yang juga memuat angka — lihat baris terakhir tiap kelompok). Kemunculan "111" lain (tombol Al-Lahab (111), rantai Gharnathi 110→111 / 111→112, "total 77 model" di stat1) adalah nomor surah / riwayat rantai — JANGAN diubah.

| # | Situs | Baris | Lama → Baru |
|---|---|---|---|
| 1 | HTML hero `<b>111</b>` | 474 | `<b>111</b>` → `<b>112</b>` |
| 2 | HTML `mmSub` (statis) | 486 | `111 model cincin per surah` → `112 model cincin per surah` |
| 3 | HTML `mmEsub` (teks SVG) | 520 | `111 model di Bagian 1` → `112 model di Bagian 1` |
| 4 | HTML `laySub` (statis) | 731 | `hitungan 111 model di Bagian 1` → `hitungan 112 model di Bagian 1` |
| 5 | HTML `layFoot` (statis) | 1004 | `khusus untuk 111 model cincin` → `khusus untuk 112 model cincin` |
| 6 | Kamus ID `laySub` | 1163 | `hitungan 111 model di Bagian 1` → `hitungan 112 model di Bagian 1` |
| 7 | Kamus ID `layFoot` | 1191 | `khusus untuk 111 model cincin` → `khusus untuk 112 model cincin` |
| 8 | Kamus ID `mmSub` | 1194 | `111 model cincin per surah` → `112 model cincin per surah` |
| 9 | Kamus ID `mmEsub` | 1200 | `111 model di Bagian 1` → `112 model di Bagian 1` |
| 10 | Kamus EN `laySub` | 1268 | `the 111 models in Section 1` → `the 112 models in Section 1` |
| 11 | Kamus EN `layFoot` | 1296 | `only the 111 ring models` → `only the 112 ring models` |
| 12 | Kamus EN `mmSub` | 1299 | `the 111 per-surah ring models` → `the 112 per-surah ring models` |
| 13 | Kamus EN `mmEsub` | 1305 | `111 models in Section 1` → `112 models in Section 1` |
| 14 | Kamus AR `laySub` | 1373 | `النماذج الـ111 في القسم 1` → `النماذج الـ112 في القسم 1` |
| 15 | Kamus AR `layFoot` | 1401 | `النماذج الحلقية الـ111` → `النماذج الحلقية الـ112` |
| 16 | Kamus AR `mmSub` | 1404 | `النماذج الحلقية الـ111 لكل سورة` → `النماذج الحلقية الـ112 لكل سورة` |
| 17 | Kamus AR `mmEsub` | 1410 | `111 نموذجًا في القسم 1` → `112 نموذجًا في القسم 1` |

Verifikasi sesudah edit: `grep -c "111 model\|111 models\|111 نموذج\|الـ111" index.html || true` harus 0 untuk frasa hitungan (sisakan hanya nomor surah 111 / rantai 110→111 / 111→112); `grep -c "112 model\|112 models\|112 نموذج\|الـ112" || true` harus 17 (5 HTML + 12 kamus; `<b>112</b>` dihitung terpisah — lihat §9).

---

## 2. ENTRI A — Tombol + MODEL_NAMES + kunci i18n tombol (baru)

### 2.1 Tombol HTML (sisipkan SEGERA sesudah tombol Zakaria, baris 578, sebelum tombol Abdel Haleem)

```html
          <button type="button" data-model="maryamYahyaHO" aria-pressed="false" data-i18n="btnMaryamYahyaHO">Maryam (19) — sub-model cincin Yahya HO 12–15, pusat ay. 13 (DRAF)</button>
```

### 2.2 MODEL_NAMES (sisipkan sesudah entri `maryamZakaria`, baris 7659)

```js
maryamYahyaHO:"Maryam (19) — cincin Yahya HO (DRAF)",
```

### 2.3 Kunci `btnMaryamYahyaHO` di kamus ID/EN/AR (sisipkan sesudah `btnMaryamZakaria` di tiap kamus)

| Kamus | Nilai |
|---|---|
| ID | `Maryam (19) — sub-model cincin Yahya HO 12–15, pusat ay. 13 (DRAF)` |
| EN | `Maryam (19) — HO Yahya sub-ring 12–15, centre v. 13 (DRAFT)` |
| AR | `مريم (19) — الحلقة الفرعية ليحيى HO ‏12–15، المركز الآية 13 (مسودة)` |

---

## 3. ENTRI B — Blok model DRAF `maryamYahyaHO` (kunci RING_MODELS baru)

- Penempatan: sisipkan blok di bawah ini SEGERA sesudah blok `maryamZakaria` (sebelum `maryamAbdelHaleem`), meniru pola Zakaria PERSIS.
- Kunci `maryamYahyaHO`, DRAF (tanpa `mapStatus` → badge DRAF default, sama seperti `maryamZakaria`), `pivotIndex: 2` (5 segmen; pusat A8 indeks ke-2), `pair` A/B/C/B/A, `lab` A6/A7/A8/A7′/A6′.
- Atribusi: Heavenly Order, Substack "Sūrah Maryam (Part 1)", **2023-05-12** (per dossier §12 + §9A butir 32) — lihat ambiguitas tanggal di §8.3.
- Diagram: cincin Yahya PNG 1682×358, 91.606 byte, dibaca visual; arsip `hidden_files/ho19-diagrams/part1-ring-yahya-12-15.png` (dossier §4).
- Semua field `ar` diambil langsung dari Tanzil v1.1 oleh generator (bukan diketik tangan); 13a/13b adalah hasil belah 19:13 pada U+06D6 (ۖ) lalu trim spasi — keduanya substring eksak 19:13 (hash §8).
- `trans` ID mengikuti wording dossier §4 (parafrasa Indonesia atas teks Sahih International dalam diagram); `trans` EN adalah draf lab mengikuti Saheeh International — keduanya DRAF dan WAJIB dicek ke Kemenag 2019 / Saheeh International cetak pada putaran pengecekan terjemahan berikut (lihat §8.4). `trans.ar` kosong mengikuti pola Zakaria.
- Prosa AR pada `theme`/`note`/`modelNote` adalah komposisi lab (seperti semua AR prototipe) — yang byte-identik Tanzil hanyalah field `ar`.

### Blok model (JS — salin apa adanya; dihasilkan `gen-payload-qs19-yahya.py`)

```js
      maryamYahyaHO: {
        pivotIndex: 2,
        title: { id:"Maryam (QS 19) — SUB-MODEL: cincin Yahya (Heavenly Order) 12–15, pusat A8 ay. 13 taqiyyā (DRAF)", en:"Maryam (QS 19) — SUB-MODEL: the Yahya ring (Heavenly Order) 12–15, centre A8 v. 13 taqiyyā (DRAFT)", ar:"مريم (19) — النموذج الفرعي: حلقة يحيى (Heavenly Order) 12–15، المركز A8 الآية 13 «تقيًّا» (مسودة)" },
        source: { id:"Heavenly Order, Substack 'Sūrah Maryam (Part 1)', 2023-05-12 — diagram cincin Yahya (1682×358) dibaca visual; prosa dibaca langsung — sumber populer, bukan otoritas ilmiah; skema DRAF (K4)", en:"Heavenly Order, Substack 'Sūrah Maryam (Part 1)', 2023-05-12 — the Yahya ring diagram (1682×358) read visually; the prose read directly — a popular source, not a scholarly authority; scheme DRAFT (K4)", ar:"Heavenly Order، Substack «Sūrah Maryam (Part 1)»‏، 2023-05-12 — مخطط حلقة يحيى (1682×358) مقروء بصريًا؛ والنثر مقروء مباشرة — مصدر شعبي، لا سلطة علمية؛ والمخطط مسودة (K4)" },
        modelNote: { id:"MASUK PROTOTIPE sebagai DRAF — SUB-MODEL terpisah di dalam QS 19 (tidak tergantung model makro mana pun): cincin Yahya Heavenly Order atas 19:12–15 — A6 (12) ↔ A6′ (15); A7 (13a) ↔ A7′ (14); pusat A8 (13b). PUSAT: ay. 13b — wa-kāna taqiyyā ('dan ia orang yang bertakwa'); prosa HO: sifat kelima Yahya, di tengah cincin. Jangkar tekstual pusat terverifikasi dari Tanzil v1.1: 19:13 memuat ḥanān + zakāt (13a), lalu taqiyyā (13b) yang menutup ayat. Pembelahan 13a/13b adalah klaim HO tingkat klausa (DRAF) — dicatat apa adanya, jangan dibulatkan. Status tetap DRAF (K4: Heavenly Order tidak cukup untuk TERVALIDASI). Tautan tematik HO: pusat ini dengan pusat Zakaria — 'hallmark anak yang raḍiyyā (6) adalah anak yang selalu taqiyyā (13)' — tautan HO, bukan klaim lab. Terjemahan ID/EN tiap segmen mengikuti Kemenag 2019 / Saheeh International dan masih DRAF. Peringatan Sinai (2017) berlaku.", en:"ENTERS THE PROTOTYPE as DRAFT — a separate SUB-MODEL inside QS 19 (independent of any macro model): Heavenly Order's Yahya ring over 19:12–15 — A6 (12) ↔ A6′ (15); A7 (13a) ↔ A7′ (14); centre A8 (13b). CENTRE: v. 13b — wa-kāna taqiyyā ('and he was fearing of Allah'); HO's prose: Yahya's fifth trait, at the ring's centre. The centre's textual anchor is verified from Tanzil v1.1: 19:13 carries ḥanān + zakāt (13a), then taqiyyā (13b) closing the verse. The 13a/13b split is HO's clause-level claim (DRAFT) — recorded as-is, not rounded. Status remains DRAFT (K4: Heavenly Order is not enough for VALIDATED). HO's thematic link: this centre with the Zakaria centre — 'the hallmark of a child who is raḍiyyā (6) is a child who is always taqiyyā (13)' — an HO link, not a lab claim. The ID/EN segment translations follow Kemenag 2019 / Saheeh International and remain DRAFT. Sinai's (2017) caution applies.", ar:"يدخل النموذج مسودةً — نموذج فرعي مستقل داخل سورة 19 (غير تابع لأي نموذج كلي): حلقة يحيى عند Heavenly Order على 19:12–15 — A6 (12) ↔ A6′ (15)؛ A7 (13أ) ↔ A7′ (14)؛ والمركز A8 (13ب). والمركز: الآية 13ب — «وكان تقيًّا»؛ ونثر HO: الصفة الخامسة ليحيى، في وسط الحلقة. ومرساة المركز النصية موثقة من تنزيل v1.1: الآية 19:13 تحمل الحنان والزكاة (13أ)، ثم «تقيًّا» (13ب) خاتمةً للآية. وتقسيم 13أ/13ب ادعاء HO على مستوى الجملة (مسودة) — يُدوَّن كما هو، لا يُدوَّر. والحالة تبقى مسودة (K4: Heavenly Order لا يكفي للتوثيق). ورابط HO الموضوعي: هذا المركز مع مركز زكريا — سمة الولد المرضيّ (6) أنه تقيّ دائمًا (13) — رابط HO لا ادعاء المختبر. وترجمتا ID/EN لكل مقطع على نمط Kemenag 2019 وSaheeh International وتبقيان مسودة. وتحذير سيناي (2017) سارٍ." },
        segments: [
          { pair:"A", lab:"A6", ref:"19:12",
            theme:{ id:"A6 · 'Wahai Yahya, peganglah Kitab dengan teguh' — hikmah diberikan selagi anak", en:"A6 · 'O Yahya, take the Scripture with determination' — wisdom given while still a boy", ar:"A6 · «يا يحيى خذ الكتاب بقوة» — والحكمة تُعطى وهو صبي" },
            ar:"يَٰيَحْيَىٰ خُذِ ٱلْكِتَٰبَ بِقُوَّةٍ ۖ وَءَاتَيْنَٰهُ ٱلْحُكْمَ صَبِيًّا",
            trans:{ id:"“Wahai Yahya, peganglah Kitab dengan teguh; Kami beri ia hikmah selagi anak.” (12)", en:"“[O Yahya], take the Scripture with determination. And We gave him judgement [while yet] a boy.” (12)", ar:"" },
            note:{ id:"Sisi terluar cincin Yahya: perintah memegang Kitab dengan teguh dan hikmah sejak kecil — awal hidup Yahya. Cerminnya A6′ (ay. 15): kesejahteraan pada tiga hari — kelahiran, kematian, kebangkitan — akhir hidup. Awal ↔ akhir hidup.", en:"The Yahya ring's outermost side: the command to hold the Scripture firmly, and wisdom from childhood — the beginning of Yahya's life. Its mirror is A6′ (v. 15): peace on the three days — birth, death, resurrection — the end of life. Beginning ↔ end of life.", ar:"الطرف الخارجي لحلقة يحيى: الأمر بأخذ الكتاب بقوة والحكمة منذ الصغر — بداية حياة يحيى. ومرآته A6′ (الآية 15): السلام في الأيام الثلاثة — المولد والموت والبعث — نهاية الحياة. البداية ↔ النهاية." } },
          { pair:"B", lab:"A7", ref:"19:13a",
            theme:{ id:"A7 · kasih sayang (ḥanān) dari sisi Kami dan kesucian (zakāt)", en:"A7 · affection (ḥanān) from Us and purity (zakāt)", ar:"A7 · الحنان من لدنا والزكاة" },
            ar:"وَحَنَانًا مِّن لَّدُنَّا وَزَكَوٰةً",
            trans:{ id:"“Kasih sayang dari sisi Kami dan kesucian.” (13a)", en:"“And affection from Us and purity.” (13a)", ar:"" },
            note:{ id:"Sisi A7: dua sifat terpuji pertama Yahya — ḥanān dan zakāt (13a). Cerminnya A7′ (ay. 14): dua sifat terpuji kedua — bakti kepada kedua orang tua, bukan sombong dan durhaka. Pembelahan 13a/13b adalah klaim HO tingkat klausa (DRAF).", en:"Side A7: Yahya's first two praiseworthy traits — ḥanān and zakāt (13a). Its mirror is A7′ (v. 14): the second two praiseworthy traits — dutiful to both parents, neither arrogant nor disobedient. The 13a/13b split is HO's clause-level claim (DRAFT).", ar:"طرف A7: أولى صفتي يحيى المحمودتين — الحنان والزكاة (13أ). ومرآته A7′ (الآية 14): الصفتان المحمودتان الأخريان — البر بالوالدين، لا جبارًا عصيًا. وتقسيم 13أ/13ب ادعاء HO على مستوى الجملة (مسودة)." } },
          { pair:"C", lab:"A8", ref:"19:13b",
            theme:{ id:"PUSAT A8 · taqiyyā: '…dan ia orang yang bertakwa'", en:"CENTRE A8 · taqiyyā: '…and he was fearing of Allah'", ar:"المركز A8 · تقيًّا: «…وكان تقيًّا»" },
            ar:"وَكَانَ تَقِيًّا",
            trans:{ id:"“…dan ia orang yang bertakwa (taqiyyā).” (13b)", en:"“…and he was fearing of Allah (taqiyyā).” (13b)", ar:"" },
            note:{ id:"PUSAT cincin Yahya menurut HO: taqiyyā — sifat kelima Yahya, berdiri sendiri sebagai pusat (13b) setelah ḥanān + zakāt (13a). Kata taqiyyā menutup ay. 13 (terverifikasi dari Tanzil). Prosa HO menghubungkan pusat ini dengan pusat Zakaria: 'hallmark anak yang raḍiyyā (6) adalah anak yang selalu taqiyyā (13)' — tautan HO, bukan klaim lab. Pusat ini DRAF (K4).", en:"The Yahya ring's CENTRE in HO: taqiyyā — Yahya's fifth trait, standing alone as the centre (13b) after ḥanān + zakāt (13a). The word taqiyyā closes v. 13 (verified from Tanzil). HO's prose links this centre to the Zakaria centre: 'the hallmark of a child who is raḍiyyā (6) is a child who is always taqiyyā (13)' — an HO link, not a lab claim. This centre is DRAFT (K4).", ar:"مركز حلقة يحيى عند HO: «تقيًّا» — الصفة الخامسة ليحيى، قائمة وحدها مركزًا (13ب) بعد الحنان والزكاة (13أ). ولفظة «تقيًّا» تختم الآية 13 (موثقة من تنزيل). ونثر HO يربط هذا المركز بمركز زكريا: سمة الولد المرضيّ (6) أنه تقيّ دائمًا (13) — رابط HO لا ادعاء المختبر. والمركز مسودة (K4)." } },
          { pair:"B", lab:"A7′", ref:"19:14",
            theme:{ id:"A7′ · berbakti kepada kedua orang tuanya, bukan orang sombong yang durhaka", en:"A7′ · dutiful to his parents, neither arrogant nor disobedient", ar:"A7′ · بارًّا بوالديه، ولم يكن جبارًا عصيًا" },
            ar:"وَبَرًّۢا بِوَٰلِدَيْهِ وَلَمْ يَكُن جَبَّارًا عَصِيًّا",
            trans:{ id:"“Berbakti kepada kedua orang tuanya, dan bukan orang sombong yang durhaka.” (14)", en:"“And dutiful to his parents, and he was not a disobedient tyrant.” (14)", ar:"" },
            note:{ id:"Cermin A7 (13a): dua sifat terpuji kedua Yahya — bakti kepada orang tua (barr) dan bukan jabbār ʿaṣiyy. Kata barr di sini menggema ay. 32 (Isa berbakti kepada ibunya) — jangkar paralel Zakaria/Yahya ↔ Maryam/Isa (Gökkir via HO Part 3).", en:"Mirror of A7 (13a): Yahya's second two praiseworthy traits — dutifulness to his parents (barr) and not being a tyrant or disobedient. The word barr here echoes v. 32 (Jesus dutiful to his mother) — an anchor of the Zakaria/Yahya ↔ Maryam/Jesus parallel (Gökkir via HO Part 3).", ar:"مرآة A7 (13أ): الصفتان المحمودتان الأخريان ليحيى — البر بالوالدين وعدم الجبروت والعصيان. ولفظة «برًّا» هنا تردّد الآية 32 (بر عيسى بأمه) — مرساة التوازي زكريا/يحيى ↔ مريم/عيسى (غوكير عبر HO، الجزء 3)." } },
          { pair:"A", lab:"A6′", ref:"19:15",
            theme:{ id:"A6′ · kesejahteraan atasnya pada hari ia dilahirkan, hari ia wafat, dan hari ia dibangkitkan hidup", en:"A6′ · peace be upon him the day he was born, the day he dies, and the day he is raised alive", ar:"A6′ · السلام عليه يوم ولد ويوم يموت ويوم يبعث حيًّا" },
            ar:"وَسَلَٰمٌ عَلَيْهِ يَوْمَ وُلِدَ وَيَوْمَ يَمُوتُ وَيَوْمَ يُبْعَثُ حَيًّا",
            trans:{ id:"“Kesejahteraan atasnya pada hari ia dilahirkan, hari ia wafat, dan hari ia dibangkitkan hidup.” (15)", en:"“And peace be upon him the day he was born and the day he dies and the day he is raised alive.” (15)", ar:"" },
            note:{ id:"Cermin A6 (ay. 12): tiga hari Yahya — kelahiran, kematian, kebangkitan — dijawab salam yang sama pada Isa (ay. 33). Cincin 12–15 tertutup; kisah berlanjut ke Maryam (16–…) di luar sub-cincin ini.", en:"Mirror of A6 (v. 12): Yahya's three days — birth, death, resurrection — answered by the same greeting of peace for Jesus (v. 33). The 12–15 ring closes; the story continues to Maryam (16–…) outside this sub-ring.", ar:"مرآة A6 (الآية 12): أيام يحيى الثلاثة — المولد والموت والبعث — يقابلها السلام نفسه لعيسى (الآية 33). وتُغلق حلقة 12–15؛ وتستمر القصة إلى مريم (16–…) خارج هذه الحلقة الفرعية." } }
        ]
      },
```

---

## 4. ENTRI C — Koreksi kalimat usang di modelNote HO dan Zakaria (wajib — kini bertentangan dengan keadaan baru)

Tanpa koreksi ini prototipe akan menyatakan sekaligus bahwa diagram Yahya "gagal dibaca" DAN menampilkan sub-model Yahya. Ganti kalimat lama → kalimat baru, per bahasa. Anchor tiap kalimat unik di salinan (verifikasi dengan `grep -c` || true sebelum/sesudah).

### 4.1 modelNote `maryamHO` — kalimat 1 (ay. 1: penjelasan "belum dibaca")

| Bahasa | Lama → Baru |
|---|---|
| ID | `AYAT 1 TIDAK TERCAKUP dalam cincin: HO sengaja menghilangkannya ('Note the omission of the first āyah…') dengan janji penjelasan di akhir analisis — penjelasan itu belum dibaca.` → `AYAT 1 TIDAK TERCAKUP dalam cincin: HO sengaja menghilangkannya ('Note the omission of the first āyah…') — penjelasan yang dijanjikan itu kini SUDAH dibaca (Part 11, motif Secrets: huruf pembuka adalah rahasia Allah yang tidak disingkap — dengan koreksi: ay. 1 BUKAN satu-satunya ayat tanpa rima iyyā, karena ay. 34–40 juga tidak berima iyyā (terverifikasi dari Tanzil)); lihat catatan ay. 1 di akhir catatan model ini.` |
| EN | `VERSE 1 IS NOT COVERED by the ring: HO deliberately omits it ('Note the omission of the first āyah…') with a promised explanation at the end of the analysis — that explanation has not been read.` → `VERSE 1 IS NOT COVERED by the ring: HO deliberately omits it ('Note the omission of the first āyah…') — the promised explanation has now been read (Part 11, the Secrets motif: the opening letters are God's secret, undisclosed — with a correction: v. 1 is NOT the only verse without the iyyā rhyme, since vv. 34–40 also lack the iyyā rhyme (verified from Tanzil)); see the v. 1 note at the end of this model note.` |
| AR | `والآية 1 غير مشمولة في الحلقة: HO يحذفها عمدًا («Note the omission of the first āyah…») مع وعد بتفسير في آخر التحليل — وذلك التفسير لم يُقرأ.` → `والآية 1 غير مشمولة في الحلقة: HO يحذفها عمدًا («Note the omission of the first āyah…») — والتفسير الموعود قُرئ الآن (الجزء 11، موضوع الأسرار: الحروف المفتتحية سر الله غير المكشوف — مع تصحيح: الآية 1 ليست الوحيدة بلا قافية «يًّا»، إذ الآيات 34–40 أيضًا بلا قافية «يًّا» (موثّق من تنزيل))؛ انظر ملاحظة الآية 1 في آخر ملاحظة النموذج هذه.` |

### 4.2 modelNote `maryamHO` — kalimat 2 (Yahya "TIDAK dimasukkan")

| Bahasa | Lama → Baru |
|---|---|
| ID | `Cincin Yahya HO (12–15, pusat taqiyyā ay. 13) TIDAK dimasukkan: diagramnya gagal dibaca (AccessDenied) dan hanya prosanya yang terverifikasi — pasangan ayat rinci tidak ditebak.` → `Cincin Yahya HO (12–15, pusat taqiyyā ay. 13) kini MASUK sebagai sub-model tersendiri (maryamYahyaHO) — diagramnya terbaca visual 2026-12-01 (arsip hidden_files/ho19-diagrams/part1-ring-yahya-12-15.png); pasangan ayat rinci terverifikasi.` |
| EN | `The HO Yahya ring (12–15, centre taqiyyā v. 13) is NOT entered: its diagram could not be read (AccessDenied) and only its prose is verified — detailed verse pairs are not guessed.` → `The HO Yahya ring (12–15, centre taqiyyā v. 13) now ENTERS as a separate sub-model (maryamYahyaHO) — its diagram was read visually on 2026-12-01 (archive hidden_files/ho19-diagrams/part1-ring-yahya-12-15.png); the detailed verse pairs are verified.` |
| AR | `وحلقة يحيى عند HO (12–15، المركز تقيًّا الآية 13) غير مدخَلة: مخططها تعذّرت قراءته (AccessDenied) ولم يُوثّق إلا نثرها — وأزواج الآيات المفصلة لا تُخمّن.` → `وحلقة يحيى عند HO (12–15، المركز تقيًّا الآية 13) دخلت الآن نموذجًا فرعيًا مستقلًا (maryamYahyaHO) — مخططها قُرئ بصريًا في 2026-12-01 (الأرشيف hidden_files/ho19-diagrams/part1-ring-yahya-12-15.png)؛ وأزواج الآيات المفصلة موثّقة.` |

### 4.3 modelNote `maryamHO` — kalimat 3 (Parts 2–9 "belum dibaca")

| Bahasa | Lama → Baru |
|---|---|
| ID | `Seri Substack Part 2–9 dan buku tafsir Zubairi (lampiran HO) belum dibaca.` → `Seri Substack Parts 2–11 kini SUDAH dibaca penuh (dossier qs19-heavenly-order-parts-2-9.md); buku tafsir Zubairi sendiri belum dibaca lab — tidak diperlukan, karena lampirannya sudah dipublikasikan penuh di Substack.` |
| EN | `The Substack series Parts 2–9 and Zubairi's tafsir book (HO's appendix) have not been read.` → `The Substack series Parts 2–11 has now been read in full (dossier qs19-heavenly-order-parts-2-9.md); Zubairi's tafsir book itself has not been read by the lab — not needed, since its appendix is published in full on Substack.` |
| AR | `وسلسلة Substack الأجزاء 2–9 وكتاب تفسير الزبيري (ملحق HO) لم تُقرأ.` → `وسلسلة Substack الأجزاء 2–11 قُرئت الآن كاملةً (الملف qs19-heavenly-order-parts-2-9.md)؛ وكتاب تفسير الزبيري نفسه لم يقرأه المختبر — ولا حاجة إليه، لأن ملحقه منشور كاملًا على Substack.` |

### 4.4 modelNote `maryamZakaria` — kalimat Yahya (satu kalimat × 3 bahasa)

| Bahasa | Lama → Baru |
|---|---|
| ID | `Cincin Yahya HO (12–15) TIDAK dimasukkan di sini — diagramnya gagal dibaca; hanya pusat taqiyyā (ay. 13) yang terverifikasi dari prosa, tanpa pasangan ayat rinci.` → `Cincin Yahya HO (12–15) kini masuk sebagai sub-model tersendiri (maryamYahyaHO) — diagram terbaca visual 2026-12-01; pasangan ayat rinci terverifikasi.` |
| EN | `The HO Yahya ring (12–15) is NOT entered here — its diagram could not be read; only its centre taqiyyā (v. 13) is verified from prose, without detailed verse pairs.` → `The HO Yahya ring (12–15) now enters as a separate sub-model (maryamYahyaHO) — its diagram was read visually on 2026-12-01; the detailed verse pairs are verified.` |
| AR | `وحلقة يحيى عند HO (12–15) غير مدخَلة هنا — مخططها تعذّرت قراءته؛ ولم يُوثّق إلا مركزها «تقيًّا» (الآية 13) من النثر، دون أزواج آيات مفصلة.` → `وحلقة يحيى عند HO (12–15) دخلت الآن نموذجًا فرعيًا مستقلًا (maryamYahyaHO) — مخططها قُرئ بصريًا في 2026-12-01؛ وأزواج الآيات المفصلة موثّقة.` |

---

## 5. ENTRI D — Label varian HO diperkaya "sintesis atas Gökkir 2006; Khan 2019; Alhassen 2016" (3 bahasa)

Tanpa mengubah status DRAF. Sisipkan frasa sintesis sesudah "varian Heavenly Order" / "Heavenly Order variant" / "صيغة Heavenly Order".

### 5.1 `title` model `maryamHO`

| Bahasa | Lama → Baru |
|---|---|
| ID | `Maryam (QS 19) — varian Heavenly Order: cincin A 2–40 / B 41–50 / C′ 51–58 (pusat) / B′ 59–65 / A′ 66–98 (DRAF)` → `Maryam (QS 19) — varian Heavenly Order (sintesis atas Gökkir 2006; Khan 2019; Alhassen 2016): cincin A 2–40 / B 41–50 / C′ 51–58 (pusat) / B′ 59–65 / A′ 66–98 (DRAF)` |
| EN | `Maryam (QS 19) — Heavenly Order variant: ring A 2–40 / B 41–50 / C′ 51–58 (centre) / B′ 59–65 / A′ 66–98 (DRAFT)` → `Maryam (QS 19) — Heavenly Order variant (a synthesis of Gökkir 2006; Khan 2019; Alhassen 2016): ring A 2–40 / B 41–50 / C′ 51–58 (centre) / B′ 59–65 / A′ 66–98 (DRAFT)` |
| AR | `مريم (19) — صيغة Heavenly Order: حلقة A ‏2–40 / B ‏41–50 / C′ ‏51–58 ‏(المركز) / B′ ‏59–65 / A′ ‏66–98 ‏(مسودة)` → `مريم (19) — صيغة Heavenly Order (تركيب من غوكير 2006؛ خان 2019؛ الحسن 2016): حلقة A ‏2–40 / B ‏41–50 / C′ ‏51–58 ‏(المركز) / B′ ‏59–65 / A′ ‏66–98 ‏(مسودة)` |

### 5.2 Tombol + kunci i18n `btnMaryamHO` (HTML statis + kamus ID/EN/AR; cari berdasarkan kunci, bukan salin-tempel string AR yang mengandung RLM)

| Bahasa | Lama → Baru |
|---|---|
| ID | `Maryam (19) — varian cincin Heavenly Order, pusat C′ 51–58 (DRAF)` → `Maryam (19) — varian cincin Heavenly Order (sintesis Gökkir 2006; Khan 2019; Alhassen 2016), pusat C′ 51–58 (DRAF)` |
| EN | `Maryam (19) — Heavenly Order ring variant, centre C′ 51–58 (DRAFT)` → `Maryam (19) — Heavenly Order ring variant (synthesis of Gökkir 2006; Khan 2019; Alhassen 2016), centre C′ 51–58 (DRAFT)` |
| AR | `مريم (19) — صيغة حلقة Heavenly Order، المركز C′ ‏51–58 (مسودة)` → `مريم (19) — صيغة حلقة Heavenly Order (تركيب من غوكير 2006؛ خان 2019؛ الحسن 2016)، المركز C′ ‏51–58 (مسودة)` |

---

## 6. ENTRI E — Teks detail DRAF inventaris mikro + catatan ay. 1 (append ke modelNote `maryamHO`)

Tempelkan teks berikut DI AKHIR tiap `modelNote` `maryamHO`, sesudah kalimat penutup yang sudah ada (anchor akhir — unik per bahasa):

- ID anchor: `…sengketa 58|59 dan 65|66 condong ke kubu Neuwirth (saksi, bukan putusan); penutup eksplisit «ختمت السورة بما بدئت به من الرحمة».`
- EN anchor: `…the 58|59 and 65|66 disputes lean toward Neuwirth (witness, not a verdict); the explicit closing «ختمت السورة بما بدئت به من الرحمة».`
- AR anchor: `…ونزاعا 58|59 و65|66 يميلان إلى جانب نوويرث (شاهد لا حكم)؛ والختام الصريح «ختمت السورة بما بدئت به من الرحمة».`

### 6.1 Append ID

```
 INVENTARIS MIKRO HO QS 19 (DRAF — terverifikasi dari seri Substack Parts 2–9 + tabel ringkasan Part 11; BUKAN model-model terpisah): 1 cincin makro (2–98) + 5 struktur Level 1 + 10 struktur Level 2 + 3 struktur Level 3. Level 1: paralel [A] 2–40; cincin [B] 41–50 (pusat B2/B2′ 47–48, Ibrahim meninggalkan kaum); cincin [C] 51–58 (pusat C4 Adam, ay. 58); cincin [B′] 59–65 (pusat B5 surga, 60b–63a); cincin [A′] 66–98 (pusat A19 ganjaran mukmin, 75–82). Level 2: cincin Zakaria 2–11 (pusat A5 raḍiyyā, ay. 6 — sub-model tersendiri maryamZakaria); cincin Yahya 12–15 (pusat A8 taqiyyā, ay. 13 — sub-model tersendiri maryamYahyaHO); paralel 16–34a (Maryam–Isa); paralel 34b–40 (polemik anak Tuhan); cincin [B1] 41–46 (pusat B1.2 argumen Ibrahim, 42–45); paralel [B2] 47–49a; paralel [B1′] 49b–50; cincin [A18] 66–74 (pusat A18.2, ay. 72); cincin [A19] 75–82 (pusat A19.2, ay. 76); cincin [A18′] 83–98 (pusat A18.4 hujatan besar, 88–93). Level 3: cincin [A12′] 26–29 (pusat keterkejutan kaum, 27–28); cincin [A13′] 30–34a (pusat salat-zakat 31 ↔ bakti ibu 32); paralel 42–45 di dalam pusat [B1] (WORSHIP 42, 44 ↔ RATIONALE 43, 45). Pemetaan intra-ayat (34a/34b, 48a/48b, 49a/49b, 60a/60b, 63a/63b) adalah klaim HO tingkat klausa — ditampilkan dengan label HO apa adanya, jangan dibulatkan. Ketiga klausa C1′/C2′/C3′ semuanya terletak dalam ay. 58 yang sama (bukan tiga ayat berbeda). CATATAN AY. 1 (DRAF): huruf pembuka kāf-hā-yā-ʿayn-ṣād («كٓهيعٓصٓ») berada DI LUAR cincin makro HO. Penjelasan HO (Part 11, motif Secrets): huruf-huruf itu rahasia Allah yang tidak disingkap — dengan koreksi: ay. 1 BUKAN satu-satunya ayat dalam surah tanpa rima iyyā, karena ay. 34–40 juga tidak berima iyyā (terverifikasi dari Tanzil) — dan membuka motif speech vs silence yang menutup surah di ay. 98 (rikzā). LABEL SINTESIS: 'sintesis atas Gökkir 2006; Khan 2019; Alhassen 2016' mencatat atribusi menurut catatan kaki HO sendiri (Part 3 fn 1 Gökkir; Part 4 fn 1 + Part 7 fn 1 Khan; Part 11 fn 2 + fn 7 Alhassen); Alhassen 2016 belum dibaca lab (ILL butir 7) dan video Khan belum dibaca lab — keduanya tetap DRAF.
```

### 6.2 Append EN

```
 HO QS 19 MICRO-INVENTORY (DRAFT — verified from the Substack series Parts 2–9 + the Part 11 summary table; NOT separate models): 1 macro ring (2–98) + 5 Level 1 structures + 10 Level 2 structures + 3 Level 3 structures. Level 1: parallel [A] 2–40; ring [B] 41–50 (centre B2/B2′ 47–48, Abraham leaving his people); ring [C] 51–58 (centre C4 Adam, v. 58); ring [B′] 59–65 (centre B5 Paradise, 60b–63a); ring [A′] 66–98 (centre A19 the believers' reward, 75–82). Level 2: Zakaria ring 2–11 (centre A5 raḍiyyā, v. 6 — separate sub-model maryamZakaria); Yahya ring 12–15 (centre A8 taqiyyā, v. 13 — separate sub-model maryamYahyaHO); parallel 16–34a (Maryam–Jesus); parallel 34b–40 (the son-of-God polemic); ring [B1] 41–46 (centre B1.2 Abraham's argument, 42–45); parallel [B2] 47–49a; parallel [B1′] 49b–50; ring [A18] 66–74 (centre A18.2, v. 72); ring [A19] 75–82 (centre A19.2, v. 76); ring [A18′] 83–98 (centre A18.4 the great blasphemy, 88–93). Level 3: ring [A12′] 26–29 (centre the people's shock, 27–28); ring [A13′] 30–34a (centre prayer-alms 31 ↔ dutifulness to the mother 32); parallel 42–45 inside the [B1] centre (WORSHIP 42, 44 ↔ RATIONALE 43, 45). The intra-verse mappings (34a/34b, 48a/48b, 49a/49b, 60a/60b, 63a/63b) are HO's clause-level claims — shown with HO's labels as-is, not rounded. All three clauses C1′/C2′/C3′ sit inside the same v. 58 (not three different verses). NOTE ON V. 1 (DRAFT): the opening letters kāf-hā-yā-ʿayn-ṣād («كٓهيعٓصٓ») lie OUTSIDE the HO macro ring. HO's explanation (Part 11, the Secrets motif): the letters are God's secret, undisclosed — with a correction: v. 1 is NOT the only verse in the surah without the iyyā rhyme, since vv. 34–40 also lack the iyyā rhyme (verified from Tanzil) — and it opens the speech-vs-silence motif that closes the surah at v. 98 (rikzā). SYNTHESIS LABEL: 'a synthesis of Gökkir 2006; Khan 2019; Alhassen 2016' records the attribution from HO's own footnotes (Part 3 fn 1 Gökkir; Part 4 fn 1 + Part 7 fn 1 Khan; Part 11 fn 2 + fn 7 Alhassen); Alhassen 2016 has not been read by the lab (ILL item 7) and the Khan videos have not been read by the lab — both remain DRAFT.
```

### 6.3 Append AR

```
 الجرد المصغّر لـ HO في سورة 19 (مسودة — موثّق من سلسلة Substack الأجزاء 2–9 + جدول التلخيص في الجزء 11؛ وليس نماذج مستقلة): حلقة كلية واحدة (2–98) + 5 بنى مستوى 1 + 10 بنى مستوى 2 + 3 بنى مستوى 3. المستوى 1: متوازٍ [A] ‏2–40؛ حلقة [B] ‏41–50 (المركز B2/B2′ ‏47–48، اعتزال إبراهيم قومه)؛ حلقة [C] ‏51–58 (المركز C4 آدم، الآية 58)؛ حلقة [B′] ‏59–65 (المركز B5 الجنة، 60ب–63أ)؛ حلقة [A′] ‏66–98 (المركز A19 جزاء المؤمنين، 75–82). المستوى 2: حلقة زكريا 2–11 (المركز A5 «رضيًّا»، الآية 6 — نموذج فرعي مستقل maryamZakaria)؛ حلقة يحيى 12–15 (المركز A8 «تقيًّا»، الآية 13 — نموذج فرعي مستقل maryamYahyaHO)؛ متوازٍ 16–34أ (مريم–عيسى)؛ متوازٍ 34ب–40 (جدل ابن الله)؛ حلقة [B1] ‏41–46 (المركز B1.2 حجة إبراهيم، 42–45)؛ متوازٍ [B2] ‏47–49أ؛ متوازٍ [B1′] ‏49ب–50؛ حلقة [A18] ‏66–74 (المركز A18.2، الآية 72)؛ حلقة [A19] ‏75–82 (المركز A19.2، الآية 76)؛ حلقة [A18′] ‏83–98 (المركز A18.4 الافتراء العظيم، 88–93). المستوى 3: حلقة [A12′] ‏26–29 (المركز دهشة القوم، 27–28)؛ حلقة [A13′] ‏30–34أ (المركز الصلاة والزكاة 31 ↔ بر الأم 32)؛ متوازٍ 42–45 داخل مركز [B1] (العبادة 42، 44 ↔ التعليل 43، 45). وتقسيمات داخل الآيات (34أ/34ب، 48أ/48ب، 49أ/49ب، 60أ/60ب، 63أ/63ب) ادعاءات HO على مستوى الجملة — تُعرض بوسوم HO كما هي، لا تُدوَّر. والجمل الثلاث C1′/C2′/C3′ كلها في الآية 58 نفسها (لا ثلاث آيات مختلفة). وملاحظة الآية 1 (مسودة): الحروف المفتتحية كاف هاء ياء عين صاد («كٓهيعٓصٓ») خارج الحلقة الكلية لـ HO. وتفسير HO (الجزء 11، موضوع الأسرار): الحروف سر الله غير المكشوف — مع تصحيح: الآية 1 ليست الوحيدة في السورة بلا قافية «يًّا»، إذ الآيات 34–40 أيضًا بلا قافية «يًّا» (موثّق من تنزيل) — وتفتتح موضوع الكلام مقابل الصمت الذي يختم السورة في الآية 98 (ركزًا). ووسم التركيب: «تركيب من غوكير 2006؛ خان 2019؛ الحسن 2016» يدوّن النسبة من حواشي HO نفسها (الجزء 3 حاشية 1 غوكير؛ والجزء 4 حاشية 1 + الجزء 7 حاشية 1 خان؛ والجزء 11 حاشيتا 2 و7 الحسن)؛ والحسن 2016 لم يقرأه المختبر (ILL البند 7) ومقاطع خان لم يقرأها المختبر — وكلاهما يبقى مسودة.
```

---

## 7. ENTRI F — stat1: catat entri terbaru butir 32 (4 situs: HTML statis + kamus ID/EN/AR)

Ganti awalan stat1 (teks selebihnya — riwayat butir 31 ke belakang — TIDAK diubah). Anchor lama → baru, per bahasa:

| Bahasa | Lama → Baru (hanya awalan; sisa teks menyambung) |
|---|---|
| ID (HTML + kamus) | `model cincin — terbaru (2026-12-01): 1 model varian baru masuk` → `model cincin — terbaru (2026-12-01): 1 sub-model baru masuk (QS 19 Maryam — cincin Yahya HO 12–15, pusat A8 taqiyyā ay. 13, DRAF) + detail inventaris mikro HO (DRAF) + label varian HO diperkaya + catatan ay. 1 (DRAF) — keputusan pengguna 2026-12-01, §9A butir 32. Sebelumnya: 1 model varian baru masuk` |
| EN | `ring models — newest (2026-12-01): 1 new variant model entered` → `ring models — newest (2026-12-01): 1 new sub-model entered (QS 19 Maryam — HO Yahya ring 12–15, centre A8 taqiyyā v. 13, DRAFT) + HO micro-inventory detail (DRAFT) + enriched HO variant label + v. 1 note (DRAFT) — user decision 2026-12-01, §9A item 32. Previously: 1 new variant model entered` |
| AR | `نموذجًا حلقيًا — الأحدث (2026-12-01): دخل نموذج صيغة جديد واحد` → `نموذجًا حلقيًا — الأحدث (2026-12-01): دخل نموذج فرعي جديد واحد (مريم 19 — حلقة يحيى HO ‏12–15، المركز A8 «تقيًّا» الآية 13، مسودة) + تفصيل الجرد المصغّر لـ HO (مسودة) + إغناء وسم صيغة HO + ملاحظة الآية 1 (مسودة) — قرار المستخدم 2026-12-01، البند 32 من §9A. وقبل ذلك: دخل نموذج صيغة جديد واحد` |

---

## 8. VERIFIKASI (dilakukan penyusun payload, 2026-12-01 — hasil, bukan janji)

### 8.1 Tanzil v1.1 — hash berkas + ayat jangkar (skrip Python, bukan ketikan)

- Berkas `hidden_files/tanzil/quran-uthmani-txt2.txt` — SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok dengan standar lab `4b91f9e6…22e26f`); QS 19 = **98 baris** terkonfirmasi.
- Hash SHA-256 penuh tiap segmen Arab di blok §3 (dihasilkan generator dari berkas Tanzil):
  - 19:12 `e91dd9629a64ad148edccd3e7e890d850c1d6427ceba579c3512862f1f7839e6`
  - 19:13 `22198a31d9cd2847a39a6258372ca553d7f815b8ada9654991cacc46a2e313b5`
  - 19:13a (belah 19:13 pada U+06D6, trim) `df36ab6b15acee46bb45f2177d978dcc0c0cbeb57aa89340d6342891a0be0456`
  - 19:13b (belah 19:13 pada U+06D6, trim) `961a6f4e2f9ed2e791aaf600cde6608375c136de7a6fa45b2838305b16e50c32`
  - 19:14 `1edf7d69a28544041bbc5de83ad82ada31910dc6f0a340a42d9589c13e8c0ecd`
  - 19:15 `37185dd8bc562860400fa8519069691c48dfc9c9b419c0c0d8dd257dcdad4c2d`
  - 19:13a dan 19:13b keduanya substring eksak 19:13 (diperiksa programatik: `True`/`True`).
  - Token huruf muqaṭṭaʿah 19:1 `كٓهيعٓصٓ` (token terakhir baris Tanzil 19:1, yang diawali basmalah) — SHA-256 `5d8f31d500cef98dbbbe4a812905775233be04ab330d80629bd60f1ae4765b26`; byte-identik dengan `ar` segmen S1 `maryamCZ` yang sudah ada di prototipe (3 kemunculan token ini di salinan).
- `node --check` atas blok §3 (dibungkus `var RING_MODELS = { … };`) — **LOLOS**.
- 5 field `ar` segmen di blok §3 — semuanya cocok Tanzil (hash 16-char pertama cocok semua; lihat keluaran generator).

### 8.2 Hitungan (salinan prototipe, sebelum terap)

- Kunci `RING_MODELS`: **108** (brace-matched; 0 duplikat) — bukan 111 seperti diklaim riwayat entri Abdel Haleem. Tombol distinct: **111**. `MODEL_NAMES`: **111**. Selisih = 3 tombol yatim `duha`/`sharh`/`tin` (§0.1).
- Penanda "ringkasan lab — DRAF": **114** kemunculan (`grep -c … || true`) — salinan mutakhir.
- Baris-baris anchor yang dirujuk payload ini sudah dipastikan ada di salinan (nomor baris di §1–§7 diambil dari salinan yang sama).

### 8.3 AMBIGUITAS 1 — tanggal Part 1: "8 Okt 2021" (prototipe) vs "2023-05-12" (dossier)

`source` `maryamHO` dan `maryamZakaria` di prototipe menulis Substack Part 1 sebagai **"8 Okt 2021"**, sedangkan dossier (§1.2, §12) dan §9A butir 32 menulis Part 1 = **2023-05-12** (seri 12 Mei–21 Juli 2023). Payload ini memakai **2023-05-12** untuk entri baru (mengikuti dossier + keputusan §9A) dan **TIDAK mengubah** tanggal "8 Okt 2021" pada kedua entri lama — itu keputusan tersendiri (diduga "8 Okt 2021" adalah tanggal lain: mungkin tanggal aplikasi/unggah ulang; belum diverifikasi). Tim penerap: jangan menyeragamkan diam-diam; laporkan ke parent bila ingin dikoreksi.

### 8.4 AMBIGUITAS 2 — terjemahan ID/EN segmen Yahya belum dicek ke cetak

`trans` ID di §3 mengikuti wording dossier §4 (parafrasa Indonesia atas teks Sahih International dalam diagram HO); `trans` EN adalah draf lab mengikuti Saheeh International. Keduanya DRAF (modelNote sudah menyatakan itu). Pencarian teks "take the Scripture with determination" di seluruh `workspace/goals/qur-an-corpus-lab/` menghasilkan **0** — tidak ada teks Saheeh/Kemenag lokal untuk dicek silang. Putaran pengecekan terjemahan berikut (cf. Week 5) WAJIB memverifikasi 19:12–15 ke Kemenag 2019 + Saheeh International cetak. JANGAN menaikkan status terjemahan atas dasar payload ini.

### 8.5 AMBIGUITAS 3 — klaim HO "ar-Raḥmān 16 kali" (Part 11) TIDAK terkonfirmasi untuk nama itu

Hitungan lab dari Tanzil (strip diakritik, ٱ→ا): nama *ar-Raḥmān* muncul **13 kali** di QS 19 (13 ayat: 1, 18, 45, 58, 61, 69, 75, 78, 85, 87, 88, 93, 96 — termasuk basmalah ay. 1; **12 kali** tanpa basmalah). Angka **16 TIDAK dipakai** di prototipe (payload ini tidak memuatnya); kemungkinan 16 menghitung akar *r-ḥ-m* beserta turunan (dossier §5.5 ambigu: "*ar-Raḥmān* / turunan *raḥmah*"). Klaim ini masuk prompt Gemini butir 11 untuk diperiksa — jangan tulis 16× sebelum hasil cross-check.

**RESOLUSI 2026-12-01:** cross-check Gemini butir 11 COCOK + verifikasi programatik parent langsung dari Tanzil v1.1: *ar-Raḥmān* muncul **16× di ayat bernomor (17 termasuk basmalah)** — hitungan lama lab 13× di atas keliru (melewatkan bentuk berprefiks seperti bi-/li-/ʿinda r-raḥmān). Payload ini tetap tidak memuat angka hitungan apa pun di prototipe, jadi tidak ada perubahan prototipe dari resolusi ini.

### 8.6 AMBIGUITAS 4 — tombol yatim duha/sharh/tin (pra-ada, di luar butir 32)

Tiga tombol tanpa kunci RING_MODELS (§0.1). Bukan bagian butir 32; dicatat di sini hanya karena memengaruhi arti angka hero. Bila parent ingin diperbaiki, itu keputusan + payload terpisah.

### 8.7 Yang TIDAK diubah oleh payload ini

- Tidak ada kenaikan status apa pun (semua baru DRAF; `maryamHO`/`maryamZakaria`/lainnya tetap seperti semula).
- Tidak ada model lain yang disentuh (0 dari 108 kunci lama berubah isinya, kecuali 2 kalimat koreksi di §4 dan append §6 pada `maryamHO` + 1 kalimat di `maryamZakaria`).
- Zahniser 2021 Bab 4 tetap kosong (ILL butir 6); al-Biqa'i QS 19 tetap belum dibaca; Alhassen 2016 tetap belum dibaca (ILL butir 7); video Khan tetap belum dibaca.
- Diskrepansi label pusat makro HO ("C′" diagram vs "C"/"CCTR" aplikasi) tetap seperti dicatat dossier induk §1.4 — tidak diseragamkan.
- RING_FOR_SURAH tidak berubah (19 tetap → `maryamNeuwirth`, model utama).

---

## 9. CHECKLIST PASCA-TERAP (untuk agen penerap — semua perintah exit-code-safe)

1. `node --check` atas salinan hasil edit — harus LOLOS (gagal = perbaiki sintaks, bukan menutupi).
2. `grep -c "maryamYahyaHO" index.html || true` — harus **8** (1 tombol `data-model` + 1 kunci RING_MODELS + 1 MODEL_NAMES + 1 penyebutan di modelNote HO §4.2 + 1 penyebutan di modelNote Zakaria §4.4 + 3 penyebutan di append §6 ID/EN/AR). `grep -c "MaryamYahyaHO" index.html || true` (M kapital — kunci i18n) — harus **4** (1 `data-i18n` tombol + 3 kunci kamus). Bila hasil ≠ 8 / 4, periksa situs mana yang terlewat.
3. `grep -c "111 model\|111 models\|111 نموذج\|الـ111" index.html || true` — harus **0** untuk frasa hitungan (sisakan hanya "Al-Lahab (111)" / rantai 110→111 / 111→112 bila grep kasar menangkapnya — pakai pola frasa di atas).
4. `grep -c "<b>112</b>" index.html || true` — harus **1**; `grep -c "112 model\|112 models\|112 نموذج\|الـ112" index.html || true` — harus **16** (4 HTML teks + 12 kamus; `<b>112</b>` tidak termasuk pola ini).
5. Hitung kunci RING_MODELS ulang (brace-matched) — harus **109**; tombol distinct — **112**; `MODEL_NAMES` — **112**.
6. `grep -c "TIDAK dimasukkan\|NOT entered\|غير مدخَلة" index.html || true` — harus **0** (semua kalimat usang §4 sudah terkoreksi).
7. `grep -c "penjelasan itu belum dibaca\|that explanation has not been read\|لم يُقرأ" index.html || true` — kalimat ay. 1 lama harus **0** (hati-hati: "belum dibaca" generik masih muncul di tempat lain yang sah — pakai pola spesifik ini).
8. Verifikasi hash: ekstrak 5 field `ar` segmen `maryamYahyaHO` dari hasil edit dan cocokkan SHA-256 dengan §8.1 (13a/13b harus substring 19:13).
9. Periksa visual (artifact.inspect): tombol Yahya muncul sesudah tombol Zakaria; klik tombol Yahya menampilkan 5 segmen dengan pusat A8; label varian HO memuat frasa sintesis; tidak ada model lain yang berubah.
