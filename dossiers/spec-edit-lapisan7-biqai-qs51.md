# SPEC EDIT — Dua entri DRAF ke prototipe Geometri Al-Qur'an (§9A butir 30, 2026-12-01)

**Status spec ini: SIAP TEMPEL — edit BELUM diterapkan.**
Alasan: pada sesi subagent ini fungsi `artifact.inspect` / `artifact.edit` /
`artifact.send_input` TIDAK tersedia (namespace `artifact` yang termuat hanya
berisi `restore` / `share` / `unshare`; pemanggilan `artifact.inspect`
ditolak runtime sebagai "Unknown tool"). Perintah tugas melarang keras edit
`index.html` langsung, jadi edit TIDAK dilakukan di sini. Spec ini berisi
semua yang dibutuhkan agen pelaksana (yang memiliki artifact tools) untuk
menerapkan kedua entri via `artifact.edit` dalam satu putaran, plus daftar
verifikasi wajib.

**Aturan yang tetap berlaku bagi pelaksana:**
- Edit HANYA via `artifact.edit`; jangan pernah edit `index.html` langsung.
- Tidak ada perubahan rentang/status/pivot pada model mana pun; hero tetap
  "110 model"; semua konten baru berstatus DRAF.
- Bila artifact sedang sibuk karena builder lain, gunakan antrean
  (`artifact.send_input`) sesuai pola yang berlaku.

**Sumber primer (sudah dibaca, kutipan Arab di bawah diverifikasi verbatim
terhadap kedua berkas ini):**
- `workspace/goals/qur-an-corpus-lab/hidden_files/ekstraksi-biqai-qs42.md`
- `workspace/goals/qur-an-corpus-lab/hidden_files/ekstraksi-biqai-qs51.md`

**Konvensi string JS:** semua string i18n memakai pembatas `"..."`. Di dalam
string JANGAN ada tanda petik lurus `"` — kutipan Arab memakai `«...»`,
kutipan Latin memakai `«...»` atau `'...'`. Apostrof `'` (al-Biqa'i) aman
di dalam string `"..."`.

---

## 0. Struktur yang ditemukan (anchor, diverifikasi 2026-12-01 dari `index.html` live)

- File: `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`
  (2.488.645 karakter, 8.085 baris). HANYA dibaca di sini, tidak diubah.
- Hero "110 model": `stat1` (baris 473 HTML; i18n ID baris 1088, EN 1187,
  AR 1290) + `mmEsub` + `laySub`/`layFoot`. TIDAK diubah.
- Kartu lapisan Bagian 3: `<article class="card layer" id="layer-...">`,
  pola kepala (contoh Lapisan 6, baris 827–839):
  ```html
  <article class="card layer" id="layer-gharnathi">
    <div class="layer-top">
      <span class="layer-kind" data-i18n="lay6kind">…</span>
      <span class="badge badge-draf" data-i18n="layDraf">DRAF</span>
    </div>
    <h3 data-i18n="lay6h">…</h3>
    <div class="layer-viz" aria-hidden="true">
      <div class="viz-row">…viz-box…</div>
      <p class="viz-cap" data-i18n="lay6viz">…</p>
    </div>
    <ul data-i18n-html="lay6">…<li>…</li>…</ul>
    <p class="layer-src" data-i18n-html="lay6src">…</p>
  </article>
  ```
  Badge DRAF memakai kunci bersama `layDraf` (ID "DRAF" / EN "DRAFT" /
  AR "مسودة") — dipakai ulang, tidak perlu kunci badge baru.
- Kartu Lapisan 6 berakhir baris 969 (`</article>`); penutup
  `</div>` Bagian 3 di baris 970; `layFoot` baris 971.
- Kunci i18n lapisan: ID baris 1148–1153 (`lay6kind/lay6h/lay6viz/lay6/
  lay6src`), EN baris 1247–1251, AR baris 1346–1350. Kunci `lay7*` baru
  disisipkan tepat sesudah kunci `lay6*` di masing-masing dict.
- `laySub`: ID baris 1130, EN 1229, AR 1328. `layFoot`: ID 1153, EN 1252,
  AR 1351.
- `mmSub`: ID "Seluruh halaman dalam satu gambar: enam lapisan munasabah
  (Bagian 3)…", EN "The whole page in one picture: the six munasabah
  layers (Section 3)…", AR "الصفحة كلها في صورة واحدة: طبقات المناسبة
  الست (القسم 3)…".
- Model QS 51 (objek JS): `dhariyat` baris 2056 (modelNote: id 968
  karakter, en 411, ar 331); `dhariyatSra` baris 2985 (id 3.195, en 694,
  ar 591); `dharriyatFarahi` baris 3028 (id 2.930, en 2.938, ar 2.355).
  Ekor tiap modelNote (anchor penempelan, akhir string):
  - `dhariyat` id: "…Sengketa ini dicatat, bukan diputuskan."
    en: "…This dispute is recorded, not decided."
    ar: "…وهذا النزاع مسجَّل لا محسوم."
  - `dhariyatSra` id: "…al-Biqa'i malah mengikat 1–5 sebagai satu
    kesatuan retoris."
    en: "…al-Biqa'i even binds 1–5 as one rhetorical unit."
    ar: "…بل البقاعي يربط 1–5 وحدة بلاغية واحدة."
  - `dharriyatFarahi` id: "…tidak semua koherensi surah berbentuk
    cincin."
    en: "…not all surah coherence takes the form of a ring."
    ar: "…أن اتساق السورة ليس كله على صورة حلقة."

---

## 1. ENTRI 1 — Lapisan 7: pasangan Maryam ↔ asy-Syura (19↔42), al-Biqa'i, DRAF

### 1a. HTML — artikel baru sesudah `</article>` Lapisan 6 (baris 969), sebelum `</div>` baris 970

```html
<article class="card layer" id="layer-biqai-19-42">
  <div class="layer-top">
    <span class="layer-kind" data-i18n="lay7kind">LAPISAN ANTAR-SURAH · PASANGAN DUA SURAH KLASIK</span>
    <span class="badge badge-draf" data-i18n="layDraf">DRAF</span>
  </div>
  <h3 data-i18n="lay7h">Lapisan 7 — Pasangan al-Biqa'i: Maryam ↔ asy-Syura (QS 19↔42) — Nazm al-Durar (DRAF sebagai lapisan)</h3>
  <div class="layer-viz" aria-hidden="true">
    <div class="viz-row">
      <span class="viz-box">19</span><span class="viz-arrow">↔</span><span class="viz-box">42</span>
    </div>
    <p class="viz-cap" data-i18n="lay7viz">dua surah bersaudari — satu lingkaran yang meliputi agama, bersambung tanpa putus; BUKAN cincin di dalam QS 42</p>
  </div>
  <ul data-i18n-html="lay7">
    [ISI ID di bawah — 8 <li>, salin persis dari §1b-ID]
  </ul>
  <p class="layer-src" data-i18n-html="lay7src">Sumber primer: al-Biqa'i, Nazm al-Durar — Shamela j. 17 hlm. 229–233, 362, 374–375; quranpedia.net, book 168; edisi Dar al-Kutub al-Ilmiyyah j. 6 hlm. 593–594. Dossier: ekstraksi-biqai-qs42.md.</p>
</article>
```

### 1b. Isi `lay7` — ID (8 butir; ini juga isi default `<ul>` HTML)

```html
<li><b>(a) Dua surah bersaudari — TERVALIDASI (atribusi):</b> al-Biqa'i menyebut Maryam «أختها سورة مريم» — saudari asy-Syura — yang sesuai dengannya di permulaan dan di penghabisan.</li>
<li><b>(b) Kesesuaian pembuka — TERVALIDASI (atribusi):</b> sama-sama 5 huruf muqaṭṭaʿah — kāf-hā-yā-ʿayn-ṣād dalam satu ayat (19:1); ḥā-mīm ʿayn-sīn-qāf dalam dua ayat (42:1–2).</li>
<li><b>(c) «Satu lingkaran» — TERVALIDASI (atribusi):</b> «وإيذاناً بأن السورتين دائرة واحدة محيطة بالدين متصلة لا انفصام لها» — sebagai isyarat bahwa kedua surah itu satu lingkaran yang meliputi agama, bersambung tanpa putus. Pemetaan ujungnya: 19:97 ↔ 42:3 dan 42:52 ↔ 19:2. Maryam menunjukkan uṣūl (pokok-pokok agama), asy-Syura menunjukkan keseluruhan agama — uṣūl + furūʿ (pokok + cabang).</li>
<li><b>(d) Maqsud QS 42 — TERVALIDASI (atribusi):</b> berhimpun di atas agama — asasnya iman, tiang penopangnya salat, dan ruh urusannya musyawarah; ditambah infak, pemaafan, dan tunduk pada kebenaran.</li>
<li><b>(e) Kaitan 41→42 — TERVALIDASI (atribusi):</b> akhir Fussilat (41:53–54) adalah isyarat kepada maqsud Syura. Ibn al-Zubayr — perkataan yang dinukil al-Biqa'i, bukan perkataan al-Biqa'i sendiri — menyandingkan 41:54 («إلا أنهم في مرية من لقاء ربهم») dengan 42:5 («تكاد السماوات يتفطرن من فوقهن»).</li>
<li><b>(f) Saksi kedua, dari pena al-Biqa'i sendiri — TERVALIDASI (atribusi):</b> Maryam adalah «السورة المناظرة لهذه» — surah yang sejajar dengan surah ini — lewat frasa takādu s-samāwātu yatafaṭṭarna yang sama (42:5 ↔ 19:90–91); 42:5 «kurang» dari 19:90 karena tidak menyebut klaim walad.</li>
<li><b>(g) Penutup eksplisit QS 42 — TERVALIDASI (atribusi):</b> «فقد رجع آخر السورة على أولها، وانعطف مفصلها على موصلها» — akhir surah (42:53, kembalinya segala urusan kepada Allah) kembali kepada awalnya (42:3–4).</li>
<li><b>Catatan jujur — WAJIB dibaca:</b> al-Biqa'i menyatakan kedua surah sebagai «satu lingkaran», BUKAN skema cincin di dalam QS 42 sendiri — tidak ada pembagian cincin A–B–C–B′–A′ untuk QS 42 dalam bagian yang dibaca. Tubuh tengah QS 42 (42:10–50) belum dibaca. Catatan teks: ketiga salinan merender «وآخر الشورى أو مريم» yang semestinya «أول مريم» (emendasi editorial, dicatat — maknanya pasti dari konteks).</li>
```

### 1c. Isi `lay7` — EN

```html
<li><b>(a) Two sister surahs — VALIDATED (attribution):</b> al-Biqa'i calls Maryam «أختها سورة مريم» — the sister of al-Shura — matching it at the beginning and at the end.</li>
<li><b>(b) Matching openings — VALIDATED (attribution):</b> both open with 5 disconnected letters — kāf-hā-yā-ʿayn-ṣād in a single verse (19:1); ḥā-mīm ʿayn-sīn-qāf in two verses (42:1–2).</li>
<li><b>(c) «One circle» — VALIDATED (attribution):</b> «وإيذاناً بأن السورتين دائرة واحدة محيطة بالدين متصلة لا انفصام لها» — as a sign that the two surahs are one circle encompassing the religion, joined without break. The end-mapping: 19:97 ↔ 42:3 and 42:52 ↔ 19:2. Maryam points to the uṣūl (the foundations of the religion); al-Shura points to the whole religion — uṣūl + furūʿ (foundations + branches).</li>
<li><b>(d) The maqsud of QS 42 — VALIDATED (attribution):</b> gathering upon the religion — its basis is faith, its supporting pillar is prayer, and the spirit of its affair is consultation; plus spending, forgiveness, and submission to the truth.</li>
<li><b>(e) The 41→42 link — VALIDATED (attribution):</b> the end of Fussilat (41:53–54) signals the maqsud of al-Shura. Ibn al-Zubayr — words quoted by al-Biqa'i, not al-Biqa'i's own words — sets 41:54 («إلا أنهم في مرية من لقاء ربهم») beside 42:5 («تكاد السماوات يتفطرن من فوقهن»).</li>
<li><b>(f) A second witness, from al-Biqa'i's own pen — VALIDATED (attribution):</b> Maryam is «السورة المناظرة لهذه» — the surah parallel to this one — through the shared phrase takādu s-samāwātu yatafaṭṭarna (42:5 ↔ 19:90–91); 42:5 «falls short» of 19:90 in that it does not mention the claim of a son (walad).</li>
<li><b>(g) The explicit closing of QS 42 — VALIDATED (attribution):</b> «فقد رجع آخر السورة على أولها، وانعطف مفصلها على موصلها» — the end of the surah (42:53, all matters returning to Allah) returns to its beginning (42:3–4).</li>
<li><b>Honest note — MUST be read:</b> al-Biqa'i calls the two surahs «one circle», NOT a ring scheme inside QS 42 itself — no A–B–C–B′–A′ ring division for QS 42 appears in the part read. The middle body of QS 42 (42:10–50) has not been read. Textual note: all three copies render «وآخر الشورى أو مريم» where «أول مريم» is meant (an editorial emendation, recorded — the sense is certain from context).</li>
```

### 1d. Isi `lay7` — AR

```html
<li><b>(أ) سورتان أختان — موثّقة نسبةً:</b> يسمّي البقاعي مريم «أختها سورة مريم» — أخت الشورى — الموافقة لها في الابتداء والانتهاء.</li>
<li><b>(ب) توافق الافتتاح — موثّق نسبةً:</b> كلتاهما بخمسة أحرف مقطعة — كهيعص في آية واحدة (19:1)؛ وحم عسق في آيتين (42:1–2).</li>
<li><b>(ج) «دائرة واحدة» — موثّقة نسبةً:</b> «وإيذاناً بأن السورتين دائرة واحدة محيطة بالدين متصلة لا انفصام لها» — إشارة إلى أن السورتين دائرة واحدة محيطة بالدين متصلة لا انفصام لها. وتقابل الطرفين: 19:97 ↔ 42:3 و42:52 ↔ 19:2. ومريم تدل على الأصول، والشورى تدل على مجموع الدين أصولاً وفروعاً.</li>
<li><b>(د) مقصود سورة 42 — موثّق نسبةً:</b> الاجتماع على الدين الذي أساسه الإيمان، وأم دعائمه الصلاة، وروح أمره المشاورة؛ مع الإنفاق والعفو والإذعان للحق.</li>
<li><b>(هـ) الرابط 41→42 — موثّق نسبةً:</b> آخر فصلت (41:53–54) إشارة إلى مقصود الشورى. وابن الزبير — كلام نقله البقاعي، لا كلام البقاعي نفسه — يقابل 41:54 (﴿إلا أنهم في مرية من لقاء ربهم﴾) بـ42:5 (﴿تكاد السماوات يتفطرن من فوقهن﴾).</li>
<li><b>(و) شاهد ثانٍ، بقلم البقاعي نفسه — موثّق نسبةً:</b> مريم «السورة المناظرة لهذه» — السورة المناظرة لهذه السورة — بعبارة تكاد السماوات يتفطرن نفسها (42:5 ↔ 19:90–91)؛ وما في 42:5 «ناقص» عما في 19:90 لأن الولد لم يُذكر هنا.</li>
<li><b>(ز) خاتمة سورة 42 الصريحة — موثّقة نسبةً:</b> «فقد رجع آخر السورة على أولها، وانعطف مفصلها على موصلها» — آخر السورة (42:53، مرجع الأمور إلى الله) يرجع إلى أولها (42:3–4).</li>
<li><b>ملاحظة صادقة — يجب قراءتها:</b> البقاعي يجعل السورتين «دائرة واحدة»، لا مخططًا حلقيًا داخل سورة 42 نفسها — فلا تقسيم حلقي (A–B–C–B′–A′) لسورة 42 في الجزء المقروء. ووسط سورة 42 (42:10–50) لم يُقرأ بعد. ملاحظة نصية: النسخ الثلاث ترسم «وآخر الشورى أو مريم» والمراد «أول مريم» (تصحيح تحريري، مسجَّل — والمعنى يقيني من السياق).</li>
```

### 1e. Kunci i18n baru `lay7*` (sisipkan sesudah kunci `lay6*` di tiap dict)

| Kunci | ID | EN | AR |
|---|---|---|---|
| `lay7kind` | LAPISAN ANTAR-SURAH · PASANGAN DUA SURAH KLASIK | INTER-SURAH LAYER · A CLASSICAL TWO-SURAH PAIR | طبقة بين السور · زوج سورتين كلاسيكي |
| `lay7h` | Lapisan 7 — Pasangan al-Biqa'i: Maryam ↔ asy-Syura (QS 19↔42) — Nazm al-Durar (DRAF sebagai lapisan) | Layer 7 — Al-Biqa'i's pair: Maryam ↔ al-Shura (QS 19↔42) — Nazm al-Durar (DRAFT as a layer) | الطبقة 7 — زوج البقاعي: مريم ↔ الشورى (19↔42) — نظم الدرر (مسودة بوصفها طبقة) |
| `lay7viz` | dua surah bersaudari — satu lingkaran yang meliputi agama, bersambung tanpa putus; BUKAN cincin di dalam QS 42 | two sister surahs — one circle encompassing the religion, joined without break; NOT a ring inside QS 42 | سورتان أختان — دائرة واحدة محيطة بالدين متصلة لا انفصام لها؛ لا حلقة داخل سورة 42 |
| `lay7` | §1b-ID di atas | §1c-EN di atas | §1d-AR di atas |
| `lay7src` | Sumber primer: al-Biqa'i, Nazm al-Durar — Shamela j. 17 hlm. 229–233, 362, 374–375; quranpedia.net, book 168; edisi Dar al-Kutub al-Ilmiyyah j. 6 hlm. 593–594. Dossier: ekstraksi-biqai-qs42.md. | Primary source: al-Biqa'i, Nazm al-Durar — Shamela vol. 17 pp. 229–233, 362, 374–375; quranpedia.net, book 168; Dar al-Kutub al-Ilmiyyah ed., vol. 6 pp. 593–594. Dossier: ekstraksi-biqai-qs42.md. | المصدر الأولي: البقاعي، نظم الدرر — الشاملة ج 17 ص 229–233، 362، 374–375؛ quranpedia.net، الكتاب 168؛ طبعة دار الكتب العلمية ج 6 ص 593–594. الملف: ekstraksi-biqai-qs42.md. |

### 1f. Pembaruan hitungan lapisan (wajib — kalau tidak, halaman jadi inkonsisten)

- `laySub` ID: "Enam lapisan di bawah ini…" → "Tujuh lapisan di bawah ini…";
  dan sesudah kalimat Lapisan 6, tambahkan: " Lapisan ketujuh — pasangan
  al-Biqa'i Maryam ↔ asy-Syura (19↔42) — berstatus DRAF sebagai lapisan."
- `laySub` EN: "The six layers below…" → "The seven layers below…";
  tambahkan: " The seventh layer — al-Biqa'i's Maryam ↔ al-Shura pair
  (19↔42) — is DRAFT as a layer."
- `laySub` AR: "الطبقات الست أدناه…" → "الطبقات السبع أدناه…";
  tambahkan: " والطبقة السابعة — زوج البقاعي مريم ↔ الشورى (19↔42) —
  مسودة بوصفها طبقة."
- `layFoot` (3 bahasa): tambahkan kalimat: ID " Lapisan 7 (pasangan
  al-Biqa'i 19↔42) berstatus DRAF sebagai lapisan." / EN " Layer 7
  (al-Biqa'i's 19↔42 pair) is DRAFT as a layer." / AR " والطبقة 7 (زوج
  البقاعي 19↔42) مسودة بوصفها طبقة."
- `mmSub` (3 bahasa): "enam lapisan munasabah" → "tujuh lapisan
  munasabah" / "the six munasabah layers" → "the seven munasabah layers" /
  "طبقات المناسبة الست" → "طبقات المناسبة السبع".
- **Keputusan terbuka (bukan bagian dari tugas ini, perlu diputuskan
  pelaksana/parent):** peta pikiran (mindmap) punya cabang A–G — enam
  cabang lapisan (A Islahi, B Tanasuq, C Marasid, D Cuypers, F Gharnathi,
  G Biqa'i) + E model cincin; `mmAria` berbunyi "enam cabang yang dapat
  diklik". Menambah cabang kedelapan untuk Lapisan 7 butuh kerja geometri
  SVG dan TIDAK termasuk dalam tugas ini. Opsi: (i) biarkan peta apa adanya
  dan catat di laporan bahwa Lapisan 7 belum ada di peta pikiran; atau
  (ii) tambahkan cabang. Jangan mengubah `mmAria` tanpa menambah cabang.

---

## 2. ENTRI 2 — Catatan al-Biqa'i QS 51 (DRAF) di akhir `modelNote` ketiga model QS 51

Tempelkan SATU paragraf tambahan di AKHIR tiap string `modelNote`
(id/en/ar) pada `dhariyat`, `dhariyatSra`, dan `dharriyatFarahi`
(9 penempelan total; teks inti sama di ketiga model). Awali dengan satu
spasi sesudah kalimat terakhir yang ada. JANGAN ubah satu karakter pun
dari isi modelNote yang sudah ada.

### 2a. ID (tempel ke `modelNote.id` ketiga model)

```
 CATATAN AL-BIQA'I QS 51 (DRAF, 2026-12-01, §9A butir 30 — Nazm al-Durar, Rafed j. 7 hlm. 268–280; islamweb j. 18 hlm. 444–445; quranpedia per ayat): (a) Maqsud QS 51 TERVALIDASI: menunjukkan benarnya peringatan Qaf — sumpah beserta jawabnya (1–5) «كالآية الواحدة وإن كان خمسا», seperti satu ayat meskipun lima; ini memperkuat penurunan batas 4|5 ke DRAF. (b) Kaitan 51:23→24 EKSPLISIT dan panjang: kisah-kisah umat adalah bukti yang disaksikan bagi janji/ancaman sumpah 23, dan azab Lut sesuai dengan sumpah pembuka — mendukung 23|24 sebagai belokan ke bukti sejarah, bukan pasangan cermin. (c) 51:14→15 TIDAK ADA kalimat penghubung eksplisit (temuan negatif terverifikasi): al-Biqa'i NETRAL terhadap batas 14|15 — jangan tulis ia mengaitkan 14→15. (d) Kalimat penutup 51:60 memakai redaksi inṭabaqa — «وقد انطبق آخرها على أولها بصدق الوعيد…»; formula harfiah rajaʿa/khutimat TIDAK ditemukan untuk QS 51 — jangan diseragamkan. (e) 51:37: penutup kisah Lut kembali ke sumpah pembuka (azabnya «أنسب شيء بفعل الذاريات»); 51:47: belokan retoris sesudah kisah Nuh — azab air bukan cacat langit/bumi, melainkan bukti kuasa dan kebangkitan. (f) Rantai 50→51 dan 51→52 TERVALIDASI. Penutup: al-Biqa'i tidak membahas pusat/cincin QS 51 — ia netral terhadap sengketa Farrin vs SRA vs Farahi; status model tidak berubah.
```

### 2b. EN (tempel ke `modelNote.en` ketiga model)

```
 AL-BIQA'I NOTE ON QS 51 (DRAFT, 2026-12-01, §9A item 30 — Nazm al-Durar, Rafed vol. 7 pp. 268–280; islamweb vol. 18 pp. 444–445; quranpedia per verse): (a) The maqsud of QS 51 is VALIDATED: showing the truth of Qaf's warning — the oath together with its answer (1–5) is «كالآية الواحدة وإن كان خمسا», like a single verse though five; this strengthens the downgrade of boundary 4|5 to DRAFT. (b) The 51:23→24 link is EXPLICIT and long: the stories of past peoples are witnessed evidence for the promise/threat of the oath in 23, and the punishment of Lut matches the opening oath — supporting 23|24 as a turn to historical evidence, not a mirror pair. (c) 51:14→15 has NO explicit linking sentence (a verified negative finding): al-Biqa'i is NEUTRAL on boundary 14|15 — do not write that he links 14→15. (d) The closing sentence of 51:60 uses the inṭabaqa wording — «وقد انطبق آخرها على أولها بصدق الوعيد…»; the literal rajaʿa/khutimat formula was NOT found for QS 51 — do not standardise it. (e) 51:37: the close of the Lut story returns to the opening oath (its punishment «أنسب شيء بفعل الذاريات»); 51:47: a rhetorical turn after the story of Nuh — the water punishment is not a defect of heaven and earth, but proof of power and resurrection. (f) The 50→51 and 51→52 chains are VALIDATED. Conclusion: al-Biqa'i does not discuss a centre/ring for QS 51 — he is neutral on the Farrin vs SRA vs Farahi dispute; no model status changes.
```

### 2c. AR (tempel ke `modelNote.ar` ketiga model)

```
 ملاحظة البقاعي على سورة 51 (مسودة، 2026-12-01، البند 30 من §9A — نظم الدرر، رافد ج 7 ص 268–280؛ إسلام ويب ج 18 ص 444–445؛ quranpedia لكل آية): (أ) مقصود سورة 51 موثّق: الدلالة على صدق ما أنذرت به سورة «ق» — والقسم مع جوابه (1–5) «كالآية الواحدة وإن كان خمسا»؛ وهذا يقوّي إنزال الحد 4|5 إلى مسودة. (ب) الرابط 51:23→24 صريح ومطوَّل: قصص الأمم دليل مشاهَد على الوعد والوعيد في القسم 23، وعذاب لوط مناسب للقسم الافتتاحي — مما يؤيد 23|24 منعطفًا إلى الدليل التاريخي، لا زوجًا مرآتيًا. (ج) 51:14→15 بلا جملة ربط صريحة (نتيجة سلبية موثّقة): البقاعي محايد تجاه الحد 14|15 — فلا يُكتب أنه يربط 14→15. (د) جملة خاتمة 51:60 بصيغة انطبق — «وقد انطبق آخرها على أولها بصدق الوعيد…»؛ والصيغة الحرفية «رجع»/«خُتمت» لم توجد لسورة 51 — فلا تُوحَّد. (هـ) 51:37: خاتمة قصة لوط ترجع إلى القسم الافتتاحي (عذابها «أنسب شيء بفعل الذاريات»)؛ و51:47: منعطف بلاغي بعد قصة نوح — فعذاب الماء ليس خللًا في السماء والأرض، بل دليل قدرة وبعث. (و) سلسلتا 50→51 و51→52 موثّقتان. والخاتمة: البقاعي لا يبحث مركز/حلقة سورة 51 — فهو محايد في نزاع فارين وSRA وفراهي؛ ولا تتغير حالة أي نموذج.
```

---

## 3. VERIFIKASI WAJIB (pelaksana, sebelum melapor)

1. Ekstrak skrip inline dan jalankan `node --check` sampai lolos.
2. Hero tetap "110 model" (stat1, mmEsub, laySub, layFoot tidak berubah
   angkanya); tidak ada model lain yang berubah — bandingkan diff
   (yang berubah hanya: artikel Lapisan 7 baru + kunci `lay7*` ×3 bahasa +
   `laySub`/`layFoot`/`mmSub` hitungan + 9 penempelan modelNote QS 51).
3. Catatan Entri 2 ada tepat 1× per model per bahasa dan berada di dalam
   blok model yang benar (`dhariyat` / `dhariyatSra` / `dharriyatFarahi`).
4. Lapisan Entri 1 tampil dengan badge DRAF sesudah Lapisan 6, dengan
   `id="layer-biqai-19-42"`, dan kunci `lay7kind/lay7h/lay7viz/lay7/lay7src`
   ada di ketiga dict i18n.
5. Periksa kutipan Arab verbatim (sudah diverifikasi terhadap sumber di
   §4 di bawah; pelaksana cukup memeriksa tidak ada karakter yang hilang
   saat penempelan).

## 4. Verifikasi kutipan Arab yang dilakukan di sesi ini (terhadap berkas sumber)

- «أختها سورة مريم» — ada di ekstraksi QS 42 §2.
- «وإيذاناً بأن السورتين دائرة واحدة محيطة بالدين متصلة لا انفصام لها» —
  ada verbatim di ekstraksi QS 42 §2 (dengan pendahulu «وإيذاناً بأن»).
- «السورة المناظرة لهذه» — ada di ekstraksi QS 42 §1f F3.
- «فقد رجع آخر السورة على أولها، وانعطف مفصلها على موصلها» — ada di
  ekstraksi QS 42 §1g.
- «وآخر الشورى أو مريم» (sic) — ada di ekstraksi QS 42 §2a; emendasi
  «أول مريم» dicatat sebagai editorial.
- «كالآية الواحدة وإن كان خمسا» — ada di ekstraksi QS 51 §1a (maqsud).
- «وقد انطبق آخرها على أولها بصدق الوعيد» — ada di ekstraksi QS 51 §1b
  (51:60) dan §2d (formula rajaʿa/khutimat TIDAK ditemukan).
- «أنسب شيء بفعل الذاريات» — parafrasa kutipan 51:37 di ekstraksi QS 51
  §1b («…العذاب الذي كان مبدأه أنسب شيء بفعل الذاريات من السحاب…»).
- Butir 51:14→15 tanpa kalimat penghubung — temuan negatif terverifikasi
  di ekstraksi QS 51 §1b B6; 51:23→24 eksplisit — B10.
- §9A di `standar-korpus.md` saat ini berakhir sebelum butir 30 — butir 30
  adalah keputusan baru 2026-12-01 dari tugas ini (belum tercatat di
  standar-korpus.md; pencatatan itu di luar tugas edit prototipe ini).
