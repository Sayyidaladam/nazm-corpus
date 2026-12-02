# Payload penerapan — Validasi Menyeluruh Geometri, Gelombang 1 (Fase 2b)

**Tanggal:** 2026-12-01 · **Slug prototipe:** `prototipe-geometri-al-qur-an` · **Mirror acuan:** `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` (2.590.284 karakter, diubah 2026-12-01 21:38).

## Cara memakai berkas ini

1. Terapkan tiap edit BERURUTAN lewat `artifact.edit` pada slug di atas (satu edit per panggilan). JANGAN edit `index.html` langsung.
2. Setiap edit mencantumkan **situs**, **teks lama** (apa adanya di berkas), **teks baru**, dan **jumlah kemunculan yang diharapkan**. Cocokkan jumlah kemunculan di live sebelum mengganti; bila berbeda, JANGAN paksa — laporkan.
3. **Tanda kutip lurus di dalam string JS:** bila teks baru mengandung `"`, di berkas ia tertulis sebagai `\"` (backslash + kutip). Blok kode di bawah menampilkan **bytes berkas persis** — salin apa adanya, termasuk backslash-nya. (Berlaku untuk A-11, D §1.4, D §3.2 A-ID.)
4. **Edit TAMBAH:** teks lama dipertahankan dan teks baru ditempel sesudahnya (teks lama adalah awalan teks baru). Ditandai `[TAMBAH]`.
5. Setelah semua edit: jalankan `node --check` atas JS yang diekstrak; hero harus tetap **112 model**; jumlah `pivotIndex:` harus tetap **68**.

## Hasil uji-terap (salinan scratch `/tmp/scratch-wave1/index.html`, 2026-12-01)

- Edit prototipe: **75** — semua jangkar cocok tepat pada jumlah yang diharapkan.
- `node --check` atas JS yang diekstrak: **rc=0 (lolos)**.
- `pivotIndex:` 68 → 68 (tidak berubah); frasa `112 model`: 10 → 10 (tidak berubah).
- Tanzil v1.1 SHA-256: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (1.384.612 byte, 6.266 baris) — cocok dengan hash acuan.
- Kutipan Arab A-08 cocok byte-per-byte dengan `validasi-sisa-semua.md:140`: **ya**; kemunculan di hasil uji-terap: **3** (satu per bahasa).
- Tidak ada field Arab Qur'an (`ar:` segmen) yang berubah — semua perubahan Arab adalah label/catatan/kutipan prosa al-Biqa'i, bukan teks ayat.
- Ukuran berkas: 2.590.284 → 2.601.286 karakter (+11.002, hanya penambahan teks).

## Butir yang SUDAH diterapkan di mirror sebelum ronde ini (hanya verifikasi, tanpa edit)

| Butir | Bukti verifikasi terhadap mirror |
|---|---|
| A-06 Fatihah | Tombol `Al-Fatihah (1) — dua cincin kecil + poros Farrin 2014`; modelNote: "Skema 7 posisi QuranCodex yang ditampilkan sebelumnya DIGANTIKAN … tetap DRAF sebagai susunan QuranCodex". |
| A-09 Qasas | Segmen makro A `28:1–52` / B `28:53–68` / A′ `28:69–88` (rentang benar). |
| A-10 Mu'minun | `Central Hinge 54–63` (3×); `23:5–7` (10×); pasangan D/D′ tercatat. |
| A-12 Kursi Redaksi B | Keenam segmen 2/3/6/7/8/9 cocok verbatim teks (B) hlm. 56 (masing-masing 1×). |
| D §2(c) 100:11 | `Mahateliti` sudah 2× pada ayat 100:11 (segmen 6–11 dan 9–11); `Maha Teliti` 6× yang tersisa adalah ayat lain, bukan 100:11. |
| A-07 sitasi | `Azaiez (2013)` di source/modelNote/catatan segmen 1; `Azaiez 2015`/`IQSA 2015` 0× — perbaikan tahun sudah diterapkan; yang tersisa hanya catatan segmen a (lihat A-07 di bawah). |

**Catatan:** verifikasi di atas terhadap *mirror lokal*. Status live wajib dicek ulang saat menerapkan (mirror lebih baru dari audit live 14:49 PST; jangkar bisa sudah berubah).

## Butir yang diterapkan LANGSUNG ke berkas (bukan prototipe — sudah selesai ronde ini)

- **A-05** — `hidden_files/cuypers-85-primer.md` §6 (2 koreksi bertanggal: cincin lengkap AyahGuide; keputusan §9A 15 disusul), `hidden_files/dossier-geometri-cuypers-69-85-74.md` §2 (1 koreksi), `hidden_files/cuypers-69-primer.md` §6 + §5 + §4 + §1.0 (4 koreksi: HTML MIDÉO terbuka `journals.openedition.org/mideo/9262`, sitasi § pengganti sah). Kalimat lama yang salah kini hanya muncul sebagai kutipan di dalam catatan koreksi.
- **B-4** — `hidden_files/ekstraksi-tanasuq-isi-tautan.md` §6: pin ★117 (27→28), ★118 (28→29), ★119 (29→30), ★121 (31→32), ★122 (32→33), ★122 (33→34); 30→31 sudah ★120. Catatan interval diperbarui + peringatan baru: interval lama 34→35 (~119–120) kini mustahil (33→34 sudah ★122) — pin 34→35/35→36 menjadi prioritas berikutnya, jangan ditebak. Prototipe TIDAK menampilkan halaman per tautan (0× `hlm. ~`, ★ hanya di teks caveat lapisan), jadi tidak ada edit prototipe untuk B-4.
- **Item 21 (D §4)** — `standar-korpus.md` §9A butir 32 (atribusi → 2021-10-08 + catatan koreksi) dan `hidden_files/qs19-heavenly-order-parts-2-9.md` §1.2 (judul + baris Part 1 + catatan koreksi), kutipan §9A di baris ~715, §12 (entri sumber Part 1). Hanya Part 1; tanggal Part 2–11 (2023) tetap.
- **Item 22** — `standar-korpus.md`: catatan editorial bertanggal sebagai butir 28 di celah 27→29 (substansi: edisi Arab *The Banquet* disetujui sebagai primer; berkas terbukti PARSIAL, Bab 5/13 absen; teks §9A-nya hilang; butir 29+ tidak di-renumber).

---

## Edit prototipe (75 edit)

### A-01

**Situs:** btnBuruj — statis ID + kamus id (2 situs, teks sama) — kemunculan yang diharapkan: **2**

Teks lama:
```text
Al-Buruj (85) — ABC/x/C′B′A′ Cuypers 2001 (DRAF)
```
Teks baru:
```text
Al-Buruj (85) — ABC/x/C′B′A′ Cuypers 2001 (DRAF sebagai model; atribusi TERVALIDASI)
```

**Situs:** btnBuruj — kamus en — kemunculan yang diharapkan: **1**

Teks lama:
```text
Al-Buruj (85) — ABC/x/C′B′A′, Cuypers 2001 (DRAFT)
```
Teks baru:
```text
Al-Buruj (85) — ABC/x/C′B′A′, Cuypers 2001 (DRAFT as a model; attribution VALIDATED)
```

**Situs:** btnBuruj — kamus ar — kemunculan yang diharapkan: **1**

Teks lama:
```text
البروج (85) — ABC/x/C′B′A′، كويبرس 2001 (مسودة)
```
Teks baru:
```text
البروج (85) — ABC/x/C′B′A′، كويبرس 2001 (مسودة بوصفه نموذجًا؛ النسبة موثّقة)
```

**Situs:** buruj.title — model id — kemunculan yang diharapkan: **1**

Teks lama:
```text
Struktur cermin — Al-Buruj (QS 85), Cuypers 2001: ABC / x / C′B′A′ — pusat x 10–11 (DRAF)
```
Teks baru:
```text
Struktur cermin — Al-Buruj (QS 85), Cuypers 2001: ABC / x / C′B′A′ — pusat x 10–11 (DRAF sebagai model; atribusi TERVALIDASI)
```

**Situs:** buruj.title — model en — kemunculan yang diharapkan: **1**

Teks lama:
```text
Mirror structure — Al-Buruj (QS 85), Cuypers 2001: ABC / x / C′B′A′ — centre x 10–11 (DRAFT)
```
Teks baru:
```text
Mirror structure — Al-Buruj (QS 85), Cuypers 2001: ABC / x / C′B′A′ — centre x 10–11 (DRAFT as a model; attribution VALIDATED)
```

**Situs:** buruj.title — model ar — kemunculan yang diharapkan: **1**

Teks lama:
```text
البنية المرآتية — البروج (85)، كويبرس 2001: ABC / x / C′B′A′ — المركز x ‏10–11 (مسودة)
```
Teks baru:
```text
البنية المرآتية — البروج (85)، كويبرس 2001: ABC / x / C′B′A′ — المركز x ‏10–11 (مسودة بوصفه نموذجًا؛ النسبة موثّقة)
```

**Situs:** hero stat1 — statis ID + kamus id (2 situs, frasa sama) — kemunculan yang diharapkan: **2**

Teks lama:
```text
di samping model utama Cuypers (pusat 10–11, TERVALIDASI sebagai atribusi dari Annales islamologiques 35 (2001) hlm. 27–99)
```
Teks baru:
```text
di samping model utama Cuypers (pusat 10–11, DRAF sebagai model; TERVALIDASI sebagai atribusi dari Annales islamologiques 35 (2001) hlm. 27–99)
```

**Situs:** hero stat1 — kamus en — kemunculan yang diharapkan: **1**

Teks lama:
```text
beside the main Cuypers model (centre 10–11, VALIDATED as an attribution from Annales islamologiques 35 (2001) pp. 27–99)
```
Teks baru:
```text
beside the main Cuypers model (centre 10–11, DRAFT as a model; VALIDATED as an attribution from Annales islamologiques 35 (2001) pp. 27–99)
```

**Situs:** hero stat1 — kamus ar — kemunculan yang diharapkan: **1**

Teks lama:
```text
إلى جانب نموذج كويبرس الرئيس (المركز 10–11، موثّق بوصفه نسبةً من Annales islamologiques ‏35 (2001) ص 27–99)
```
Teks baru:
```text
إلى جانب نموذج كويبرس الرئيس (المركز 10–11، مسودة بوصفه نموذجًا؛ موثّق بوصفه نسبةً من Annales islamologiques ‏35 (2001) ص 27–99)
```

### A-02

**Situs:** lay7 <li> terakhir — statis ID + kamus id (2 situs) — kemunculan yang diharapkan: **2**

Teks lama:
```text
Tubuh tengah QS 42 (42:10–50) belum dibaca.
```
Teks baru:
```text
Tubuh tengah QS 42 (42:10–50) kini sudah dibaca penuh (ekstraksi 2026-12-01): rantainya berurutan tanpa skema cincin; tidak menambah saksi baru bagi pasangan 19↔42 dan tidak menguranginya.
```

**Situs:** lay7 <li> terakhir — kamus en — kemunculan yang diharapkan: **1**

Teks lama:
```text
The middle body of QS 42 (42:10–50) has not been read.
```
Teks baru:
```text
The middle body of QS 42 (42:10–50) has now been read in full (extraction 2026-12-01): its chain is sequential with no ring scheme; it adds no new witness for the 19↔42 pair and removes none.
```

**Situs:** lay7 <li> terakhir — kamus ar — kemunculan yang diharapkan: **1**

Teks lama:
```text
ووسط سورة 42 (42:10–50) لم يُقرأ بعد.
```
Teks baru:
```text
ووسط سورة 42 (42:10–50) قُرئ الآن كاملًا (استخراج 2026-12-01): وسلسلته متتابعة بلا مخطط حلقي؛ فلا يضيف شاهدًا جديدًا لزوج 19↔42 ولا ينقص منه.
```

**Situs:** lay7src — statis ID + kamus id (2 situs) — kemunculan yang diharapkan: **2**

Teks lama:
```text
edisi Dar al-Kutub al-Ilmiyyah j. 6 hlm. 593–594. Dossier: ekstraksi-biqai-qs42.md.
```
Teks baru:
```text
edisi Dar al-Kutub al-Ilmiyyah j. 6 hlm. 593–594. Dossier: ekstraksi-biqai-qs42.md + ekstraksi-biqai-qs42-tengah.md (tengah 42:10–50).
```

**Situs:** lay7src — kamus en — kemunculan yang diharapkan: **1**

Teks lama:
```text
Dar al-Kutub al-Ilmiyyah ed., vol. 6 pp. 593–594. Dossier: ekstraksi-biqai-qs42.md.
```
Teks baru:
```text
Dar al-Kutub al-Ilmiyyah ed., vol. 6 pp. 593–594. Dossier: ekstraksi-biqai-qs42.md + ekstraksi-biqai-qs42-tengah.md (middle 42:10–50).
```

**Situs:** lay7src — kamus ar — kemunculan yang diharapkan: **1**

Teks lama:
```text
الملف: ekstraksi-biqai-qs42.md.
```
Teks baru:
```text
الملف: ekstraksi-biqai-qs42.md + ekstraksi-biqai-qs42-tengah.md (الوسط 42:10–50).
```

### A-03

**Situs:** label A2 — SEMUA situs (source + modelNote + catatan segmen L1/L2/L3/L7; 6 situs) — id — kemunculan yang diharapkan: **6**

Teks lama:
```text
Keputusan A2 (saksi manusia saja; TafsirLab tidak dihitung karena komentar AI)
```
Teks baru:
```text
Keputusan A2 (revisi §9A butir 37: saksi manusia + saksi AI berlabel eksplisit; TafsirLab = saksi AI tambahan, bukan saksi manusia)
```

**Situs:** label A2 — SEMUA situs (6 situs) — en — kemunculan yang diharapkan: **6**

Teks lama:
```text
Decision A2 (human witnesses only; TafsirLab excluded as AI-written commentary)
```
Teks baru:
```text
Decision A2 (revised §9A item 37: human witnesses + explicitly labelled AI witnesses; TafsirLab = additional AI witness, not a human witness)
```

**Situs:** label A2 — SEMUA situs (6 situs) — ar — kemunculan yang diharapkan: **6**

Teks lama:
```text
القرار A2 (شهود بشر فقط؛ يُستبعد TafsirLab لأنه تعليق كتبته الذكاء الاصطناعي)
```
Teks baru:
```text
القرار A2 (وفق مراجعة §9A البند 37: شهود بشر + شهود ذكاء اصطناعي موسومون صراحةً؛ TafsirLab شاهد ذكاء اصطناعي إضافي لا شاهد بشري)
```

**Situs:** modelNote — judul keputusan A2 — id — kemunculan yang diharapkan: **1**

Teks lama:
```text
KEPUTUSAN VALIDASI 2026-11-30 (Nur A2 — saksi manusia saja):
```
Teks baru:
```text
KEPUTUSAN VALIDASI 2026-11-30 (Nur A2 — direvisi §9A butir 37: saksi AI boleh ditambahkan di samping saksi manusia, dengan label AI eksplisit):
```

**Situs:** modelNote — judul keputusan A2 — en — kemunculan yang diharapkan: **1**

Teks lama:
```text
VALIDATION DECISIONS 2026-11-30 (Nur A2 — human witnesses only):
```
Teks baru:
```text
VALIDATION DECISIONS 2026-11-30 (Nur A2 — revised §9A item 37: AI witnesses may be added alongside human witnesses, with an explicit AI label):
```

**Situs:** modelNote — judul keputusan A2 — ar — kemunculan yang diharapkan: **1**

Teks lama:
```text
قرارات توثيق 2026-11-30 (النور A2 — شهود بشر فقط):
```
Teks baru:
```text
قرارات توثيق 2026-11-30 (النور A2 — وفق مراجعة §9A البند 37: يجوز إضافة شهود ذكاء اصطناعي إلى جانب الشهود البشر، بوسم ذكاء اصطناعي صريح):
```

**Situs:** modelNote — kalimat KOREKSI SAKSI WAJIB — id — kemunculan yang diharapkan: **1**

Teks lama:
```text
KOREKSI SAKSI WAJIB: TafsirLab TIDAK dihitung sebagai saksi manusia independen — menurut disclaimer situsnya sendiri, TafsirLab adalah komentar yang ditulis AI (Claude); ia dikeluarkan dari hitungan saksi.
```
Teks baru:
```text
REVISI SAKSI (§9A butir 37): TafsirLab — komentar yang ditulis AI (Claude) menurut disclaimer situsnya sendiri — kini BOLEH ditambahkan sebagai saksi AI berlabel eksplisit di samping saksi manusia; ia TIDAK PERNAH dihitung sebagai saksi manusia.
```

**Situs:** modelNote — kalimat MANDATORY WITNESS CORRECTION — en — kemunculan yang diharapkan: **1**

Teks lama:
```text
MANDATORY WITNESS CORRECTION: TafsirLab is NOT counted as an independent human witness — by its own site's disclaimer, TafsirLab is AI-written commentary (Claude); it is removed from the witness count.
```
Teks baru:
```text
WITNESS REVISION (§9A item 37): TafsirLab — AI-written commentary (Claude) by its own site's disclaimer — may now be added as an explicitly labelled AI witness alongside human witnesses; it is NEVER counted as a human witness.
```

**Situs:** modelNote — kalimat تصحيح شاهد إلزامي — ar — kemunculan yang diharapkan: **1**

Teks lama:
```text
تصحيح شاهد إلزامي: TafsirLab لا يُحسب شاهدًا بشريًا مستقلًا — فبحسب إخلاء مسؤولية موقعه نفسه، TafsirLab تعليق مكتوب بالذكاء الاصطناعي (Claude)؛ فهو مستبعد من عدد الشهود.
```
Teks baru:
```text
مراجعة الشاهد (§9A البند 37): TafsirLab — تعليق مكتوب بالذكاء الاصطناعي (Claude) بحسب إخلاء مسؤولية موقعه نفسه — يجوز الآن إضافته شاهدَ ذكاء اصطناعي موسومًا صراحةً إلى جانب الشهود البشر؛ ولا يُحسب أبدًا شاهدًا بشريًا.
```

### A-04

**Situs:** modelNote — TAMBAH label saksi AI (C §22.6) di akhir — id — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
pemenggalan di 46|47 dipersengketakan dan ditahan (Keputusan 8).
```
Teks baru:
```text
pemenggalan di 46|47 dipersengketakan dan ditahan (Keputusan 8). Saksi tambahan (AI): TafsirLab — komentar tafsir yang ditulis AI/Claude (sesuai disclaimer situsnya). Blok V 35–45, Blok VI 46–57. Saksi AI ini MENDUKUNG pembagian lama 35–45 | 46–57 dan BERTENTANGAN dengan batas koreksi 40|41 dan 46|47 (yang didukung Quran Architecture + NurulQuran + transisi al-Biqa'i). Tidak mengubah status DRAF. Saksi: Quran Architecture + NurulQuran (2018) + Kuttab (manusia) + TafsirLab (AI, tambahan — revisi A2 §9A butir 37).
```

**Situs:** modelNote — TAMBAH label saksi AI (C §22.6) di akhir — en — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
the cut at 46|47 is disputed and withheld (Decision 8).
```
Teks baru:
```text
the cut at 46|47 is disputed and withheld (Decision 8). Additional witness (AI): TafsirLab — commentary written by AI/Claude (per the site's own disclaimer). Block V 35–45, Block VI 46–57. This AI witness SUPPORTS the old division 35–45 | 46–57 and CONTRADICTS the corrected breaks 40|41 and 46|47 (supported by Quran Architecture + NurulQuran + al-Biqa'i transitions). Status unchanged (DRAF). Witnesses: Quran Architecture + NurulQuran (2018) + Kuttab (human) + TafsirLab (AI, additional — revised A2, §9A item 37).
```

**Situs:** modelNote — TAMBAH label saksi AI (C §22.6) di akhir — ar — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
والقطع عند 46|47 متنازع فيه وموقوف (القرار 8).
```
Teks baru:
```text
والقطع عند 46|47 متنازع فيه وموقوف (القرار 8). شاهد إضافي (ذكاء اصطناعي): TafsirLab — تعليق كتبه الذكاء الاصطناعي/كلود (حسب إخلاء مسؤولية الموقع نفسه). المقطع الخامس 35–45، المقطع السادس 46–57. يؤيد هذا الشاهد التقسيم القديم 35–45 | 46–57 ويعارض الحدين المصححين 40|41 و46|47 (اللذين يؤيدهما Quran Architecture وNurulQuran وانتقالات البقاعي). الحالة دون تغيير (مسودة). الشهود: Quran Architecture وNurulQuran (2018) وKuttab (بشري) وTafsirLab (ذكاء اصطناعي، إضافي — وفق مراجعة A2، البند 37 من §9A).
```

**Situs:** catatan segmen L5 (41–46) — TafsirLab kini penentang AI, bukan 'tidak dihitung' — id — kemunculan yang diharapkan: **1**

Teks lama:
```text
TafsirLab memakai 35–45 dan, sebagai komentar AI, tidak dihitung menurut Keputusan A2 dan tidak dijadikan penentang.
```
Teks baru:
```text
TafsirLab memakai 35–45 dan, sebagai saksi AI tambahan (revisi A2 §9A butir 37), kini dicatat sebagai PENENTANG pembagian terkoreksi 36–40 | 41–46 | 47–57 (lihat anotasi saksi AI pada catatan model).
```

**Situs:** catatan segmen L5 (41–46) — en — kemunculan yang diharapkan: **1**

Teks lama:
```text
TafsirLab uses 35–45 and, as AI commentary, is not counted under Decision A2 and is not made an opponent.
```
Teks baru:
```text
TafsirLab uses 35–45 and, as an additional AI witness (revised A2, §9A item 37), is now recorded as an OPPONENT of the corrected division 36–40 | 41–46 | 47–57 (see the AI-witness annotation in the model note).
```

**Situs:** catatan segmen L5 (41–46) — ar — kemunculan yang diharapkan: **1**

Teks lama:
```text
وTafsirLab يستعمل 35–45 وهو، بوصفه تعليقًا كتبته الذكاء الاصطناعي، لا يُحسب بموجب القرار A2 ولا يُجعل معارضًا.
```
Teks baru:
```text
وTafsirLab يستعمل 35–45 وهو، بوصفه شاهدَ ذكاء اصطناعي إضافيًا (وفق مراجعة A2، البند 37 من §9A)، يُسجَّل الآن معارضًا للتقسيم المصحح 36–40 | 41–46 | 47–57 (انظر حاشية شاهد الذكاء الاصطناعي في ملاحظة النموذج).
```

### A-07

**Situs:** kursi segmen 1 — TAMBAH perbedaan segmen a di akhir note — id — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
Frasa ini dibuka dengan dua nama: Yang Mahahidup dan Yang Berdiri Sendiri mengurus segala sesuatu.
```
Teks baru:
```text
Frasa ini dibuka dengan dua nama: Yang Mahahidup dan Yang Berdiri Sendiri mengurus segala sesuatu. Perbedaan segmen a: Farrin (wawancara Alukah): a mencakup “There is no god but God, the Living, the Eternal”; Azaiez (IQSA 2013): “Allāhu lā ilāha illā” berdiri tanpa label di atas “A huwa al-ḥayyu al-qayyūm” — jadi segmen a adalah Farrin: a; Azaiez: di luar A.
```

**Situs:** kursi segmen 1 — TAMBAH perbedaan segmen a — en — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
The phrase opens with two names: the Ever-Living and the Self-Subsisting Sustainer of all things.
```
Teks baru:
```text
The phrase opens with two names: the Ever-Living and the Self-Subsisting Sustainer of all things. Segment-a difference: Farrin (Alukah interview): a covers “There is no god but God, the Living, the Eternal”; Azaiez (IQSA 2013): “Allāhu lā ilāha illā” stands unlabelled above “A huwa al-ḥayyu al-qayyūm” — so segment a is Farrin: a; Azaiez: outside A.
```

**Situs:** kursi segmen 1 — TAMBAH perbedaan segmen a — ar — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
وتُفتتح العبارة باسمين: الحي الذي لا يموت، والقيوم القائم على كل شيء.
```
Teks baru:
```text
وتُفتتح العبارة باسمين: الحي الذي لا يموت، والقيوم القائم على كل شيء. وفرق المقطع a: فارين (مقابلة ألوكة): يشمل a عبارة “There is no god but God, the Living, the Eternal”؛ وعزايز (IQSA 2013): تقف عبارة “Allāhu lā ilāha illā” بلا وسم فوق “A huwa al-ḥayyu al-qayyūm” — فالمقطع a عند فارين هو a، وعند عزايز خارج A.
```

### A-08

**Situs:** mulk segmen A′ — TAMBAH kutipan Arab verbatim al-Biqa'i 67:30 — id — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
membalik koreksi D-07 yang salah (reproduksi quran-tafsir.net-lah yang memotong kalimat itu).
```
Teks baru:
```text
membalik koreksi D-07 yang salah (reproduksi quran-tafsir.net-lah yang memotong kalimat itu). Kutipan Arab verbatim al-Biqa'i 67:30 (Forghan): «ولما افتتح سبحانه السورة بعظيم بركته وتمام قدرته وتفرده في مملكته، ودل على ذلك بتفرده بالإماتة والإحياء، ختم بمثل ذلك بالماء الذي وجوده هو سبب للحياة وعدمه سبب للموت».
```

**Situs:** mulk segmen A′ — TAMBAH kutipan Arab verbatim al-Biqa'i 67:30 — en — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
reversing the erroneous correction D-07 (it was the quran-tafsir.net reproduction that truncated the sentence).
```
Teks baru:
```text
reversing the erroneous correction D-07 (it was the quran-tafsir.net reproduction that truncated the sentence). al-Biqa'i's verbatim Arabic quotation on 67:30 (Forghan): «ولما افتتح سبحانه السورة بعظيم بركته وتمام قدرته وتفرده في مملكته، ودل على ذلك بتفرده بالإماتة والإحياء، ختم بمثل ذلك بالماء الذي وجوده هو سبب للحياة وعدمه سبب للموت».
```

**Situs:** mulk segmen A′ — TAMBAH kutipan Arab verbatim al-Biqa'i 67:30 — ar — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
نقضًا لتصحيح D-07 الخاطئ (نسخ quran-tafsir.net هو الذي قطع الجملة).
```
Teks baru:
```text
نقضًا لتصحيح D-07 الخاطئ (نسخ quran-tafsir.net هو الذي قطع الجملة). والشاهد العربي الحرفي للبقاعي عند 67:30 (فرغان): «ولما افتتح سبحانه السورة بعظيم بركته وتمام قدرته وتفرده في مملكته، ودل على ذلك بتفرده بالإماتة والإحياء، ختم بمثل ذلك بالماء الذي وجوده هو سبب للحياة وعدمه سبب للموت».
```

### A-11

**Situs:** yusuf 12:3 trans.id — kemunculan yang diharapkan: **1**

Teks lama:
```text
Kami menceritakan kepadamu (Muhammad) kisah yang paling baik dengan mewahyukan Al-Qur'an ini kepadamu, dan sesungguhnya engkau sebelum itu termasuk orang-orang yang tidak mengetahui.
```
Teks baru:
```text
Kami menceritakan kepadamu (Nabi Muhammad) kisah yang paling baik dengan mewahyukan Al-Qur'an ini kepadamu. Sesungguhnya engkau sebelum itu termasuk orang-orang yang tidak mengetahui.
```

**Situs:** yusuf 12:4 trans.id — kemunculan yang diharapkan: **1**

Teks lama:
```text
(Ingatlah), ketika Yusuf berkata kepada ayahnya, “Wahai ayahku! Sungguh, aku (bermimpi) melihat sebelas bintang, matahari dan bulan; kulihat semuanya sujud kepadaku.”
```
Teks baru:
```text
(Ingatlah) ketika Yusuf berkata kepada ayahnya (Ya'qub), \"Wahai ayahku, sesungguhnya aku telah (bermimpi) melihat sebelas bintang, matahari, dan bulan. Aku melihat semuanya sujud kepadaku.\"
```

**Situs:** yusuf 12:18 trans.id — kemunculan yang diharapkan: **1**

Teks lama:
```text
Dan mereka datang membawa baju gamisnya (yang berlumuran) darah palsu. Dia (Yakub) berkata, “Sebenarnya hanya dirimu sendirilah yang memandang baik urusan yang buruk itu; maka hanya bersabar itulah yang terbaik (bagiku). Dan kepada Allah saja tempat memohon pertolongan-Nya terhadap apa yang kamu ceritakan.”
```
Teks baru:
```text
Mereka datang membawa bajunya (yang dilumuri) darah palsu. Dia (Ya'qub) berkata, \"Justru hanya dirimu sendirilah yang memandang baik urusan (yang buruk) itu, maka hanya bersabar itulah yang terbaik (bagiku). Allah sajalah Zat yang dimohonkan pertolongan terhadap apa yang kamu ceritakan.\"
```

**Situs:** yusuf 12:19 trans.id — kemunculan yang diharapkan: **1**

Teks lama:
```text
Dan datanglah sekelompok musafir, mereka menyuruh seorang pengambil air. Lalu dia menurunkan timbanya. Dia berkata, “Oh, senangnya, ini ada seorang anak muda!” Kemudian mereka menyembunyikannya sebagai barang dagangan. Dan Allah Maha Mengetahui apa yang mereka kerjakan.
```
Teks baru:
```text
Datanglah sekelompok musafir. Mereka menyuruh seorang pengambil air, lalu dia menurunkan timbanya. Dia berkata, \"Oh, senangnya! Ini ada seorang anak muda.\" Kemudian mereka menyembunyikannya sebagai barang dagangan. Allah Maha Mengetahui apa yang mereka kerjakan.
```

### A-13

**Situs:** mulk modelNote — kalimat 67:29 — id — kemunculan yang diharapkan: **1**

Teks lama:
```text
Sebaliknya, 67:29 dibahas al-Biqa'i secara sekuensial tanpa kaitan awal–akhir,
```
Teks baru:
```text
Sebaliknya, 67:29 dibahas al-Biqa'i secara sekuensial tanpa kaitan awal–akhir (D-08 DITUTUP: 67:29 terikat ke pembahasan ayat 28 — al-Biqa'i membukanya dengan “wa-lammā kāna lā yaqdiru ʿalā al-taʿmīm bi-l-niʿmah illā man kāna ʿāmm al-qudrah wa-l-niʿmah wa-l-raḥmah...” sebagai konsekuensi nikmat/rahmat ayat 28, bukan ke bingkai; jangan pakai 67:29 sebagai saksi blok A′),
```

**Situs:** mulk modelNote — kalimat 67:29 — en — kemunculan yang diharapkan: **1**

Teks lama:
```text
Conversely, 67:29 is treated by al-Biqa'i sequentially with no opening–closing link,
```
Teks baru:
```text
Conversely, 67:29 is treated by al-Biqa'i sequentially with no opening–closing link (D-08 CLOSED: 67:29 is tied to the discussion of verse 28 — al-Biqa'i opens it with “wa-lammā kāna lā yaqdiru ʿalā al-taʿmīm bi-l-niʿmah illā man kāna ʿāmm al-qudrah wa-l-niʿmah wa-l-raḥmah...” as a consequence of verse 28's blessing/mercy discussion, not to the frame; do not use 67:29 as a witness for block A′),
```

**Situs:** mulk modelNote — kalimat 67:29 — ar — kemunculan yang diharapkan: **1**

Teks lama:
```text
وبالمقابل، الآية 67:29 يتناولها البقاعي تتابعًا بلا رابطة افتتاح وختام،
```
Teks baru:
```text
وبالمقابل، الآية 67:29 يتناولها البقاعي تتابعًا بلا رابطة افتتاح وختام (D-08 مغلق: الآية 67:29 مرتبطة ببحث الآية 28 — يفتتحها البقاعي بقوله “wa-lammā kāna lā yaqdiru ʿalā al-taʿmīm bi-l-niʿmah illā man kāna ʿāmm al-qudrah wa-l-niʿmah wa-l-raḥmah...” نتيجةً لبحث نعمة الآية 28 ورحمتها، لا للإطار؛ ولا تُستعمل 67:29 شاهدًا لكتلة A′)،
```

### A-14

**Situs:** kahf modelNote — TAMBAH catatan batas di akhir — id — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
Pusat HO D/D′ tetap DRAF dan tidak diubah.
```
Teks baru:
```text
Pusat HO D/D′ tetap DRAF dan tidak diubah. Catatan batas (validasi trio 2026-12-01): rantai lammā/ʿaṭafa al-Biqa'i menjembatani batas internal Kahf 26|27 (18:27 ʿaṭf atas 18:26 — “ḥasuna taʿqībuhu bi-qawlihi ʿaṭfan ʿalā 'qul Allāhu aʿlam'”), 31|32 (18:32 ʿaṭf atas 18:29), 53|54 (18:54 ʿaṭf atas materi sebelumnya; 18:59 ʿaṭf atas 18:58), 59|60 (18:60 ʿaṭf atas 18:50), dan 99|100 tanpa penanda putus (18:100 kelanjutan adegan penghimpunan 18:99) — tidak satu pun batas internal didukung sebagai jeda oleh sumber klasik; batas-batasnya bersandar sepenuhnya pada skema modern.
```

**Situs:** kahf modelNote — TAMBAH catatan batas — en — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
The HO centre D/D′ remains DRAFT and unchanged.
```
Teks baru:
```text
The HO centre D/D′ remains DRAFT and unchanged. Boundary note (trio validation 2026-12-01): al-Biqa'i's lammā/ʿaṭafa chain bridges the internal Kahf boundaries 26|27 (18:27 is ʿaṭf on 18:26 — “ḥasuna taʿqībuhu bi-qawlihi ʿaṭfan ʿalā 'qul Allāhu aʿlam'”), 31|32 (18:32 is ʿaṭf on 18:29), 53|54 (18:54 is ʿaṭf on the preceding material; 18:59 is ʿaṭf on 18:58), 59|60 (18:60 is ʿaṭf on 18:50), and 99|100 with no break marker (18:100 continues the gathering scene of 18:99) — not one internal boundary is supported as a break by a classical source; the boundaries rest entirely on the modern scheme.
```

**Situs:** kahf modelNote — TAMBAH catatan batas — ar — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
ومركز D/D′ يبقى مسودة بلا تغيير.
```
Teks baru:
```text
ومركز D/D′ يبقى مسودة بلا تغيير. ملاحظة الحدود (تحقق الثلاثي 2026-12-01): سلسلة البقاعي «لمّا/عطف» تجسر حدود الكهف الداخلية 26|27 (الآية 18:27 عطف على 18:26 — “ḥasuna taʿqībuhu bi-qawlihi ʿaṭfan ʿalā 'qul Allāhu aʿlam'”)، و31|32 (18:32 عطف على 18:29)، و53|54 (18:54 عطف على ما سبق؛ و18:59 عطف على 18:58)، و59|60 (18:60 عطف على 18:50)، و99|100 بلا علامة انقطاع (18:100 استمرار لمشهد الجمع في 18:99) — فلا حد داخلي واحد يؤيَّد وقفةً بمصدر كلاسيكي؛ والحدود كلها معتمدة على المخطط الحديث.
```

**Situs:** mulk modelNote — TAMBAH catatan batas 24|25 + 28|29 di akhir — id — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
C′ skema lab lama (22–24) TIDAK ditulis ulang dalam keputusan ini.
```
Teks baru:
```text
C′ skema lab lama (22–24) TIDAK ditulis ulang dalam keputusan ini. Catatan batas (validasi trio 2026-12-01): selain jeda klasik 11|12 (aḍdād, 67:12) dan belokan 15|16 (67:16), batas 21|22, 24|25, dan 28|29 dijembatani klasik — 22 perumpamaan atas 21 (“sabbaba ʿanhu”); 25 respons atas nasihat sebelumnya (mungkin ḥāl atas waw 21); 29 terikat ke 28 (D-08).
```

**Situs:** mulk modelNote — TAMBAH catatan batas — en — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
Old-scheme lab C′ (22–24) is NOT rewritten in this decision.
```
Teks baru:
```text
Old-scheme lab C′ (22–24) is NOT rewritten in this decision. Boundary note (trio validation 2026-12-01): besides the classical break 11|12 (aḍdād, 67:12) and the 15|16 turn (67:16), boundaries 21|22, 24|25, and 28|29 are classically bridged — 22 is a parable on 21 (“sabbaba ʿanhu”); 25 responds to the preceding counsel (possibly ḥāl on the waw of 21); 29 is tied to 28 (D-08).
```

**Situs:** mulk modelNote — TAMBAH catatan batas — ar — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
ولا تُعاد كتابة C′ في مخطط المختبر القديم ‏(22–24) في هذا القرار.
```
Teks baru:
```text
ولا تُعاد كتابة C′ في مخطط المختبر القديم ‏(22–24) في هذا القرار. ملاحظة الحدود (تحقق الثلاثي 2026-12-01): إلى جانب الوقفة الكلاسيكية 11|12 (أضداد، 67:12) والمنعطف 15|16 (67:16)، فإن الحدود 21|22 و24|25 و28|29 مجسَّرة كلاسيكيًا — الآية 22 مثلٌ على 21 (“sabbaba ʿanhu”)؛ والآية 25 جواب عن النصح السابق (ولعلها حال على واو 21)؛ والآية 29 مرتبطة بـ28 (D-08).
```

**Situs:** qasas modelNote — TAMBAH catatan batas + saksi Marasid di akhir — id — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
QS 28 tidak ada di Appendix A Farrin 2014 — label non-Farrin pada model ini sudah benar.
```
Teks baru:
```text
QS 28 tidak ada di Appendix A Farrin 2014 — label non-Farrin pada model ini sudah benar. Catatan batas (validasi trio 2026-12-01): batas makro 52|53 dijembatani dua kali — 53 menegaskan makna 52 (“thumma akkada hādhā al-maʿnā”) dan 57 ʿaṭf atas 48; batas 68|69 dijembatani dua kali — 69 kelanjutan logis 68 (kuasa → ilmu: “wa-lammā kānat al-qudrah lā tatimmu illā bi-l-ʿilm”) dan 76 menerapkan 58 (kehancuran negeri) pada Qarun. Bingkai awal↔akhir kini punya saksi klasik kedua: Suyuti, Marasid (28:17↔28:86; 28:85 migrasi/kembali).
```

**Situs:** qasas modelNote — TAMBAH catatan batas — en — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
QS 28 is not in Farrin 2014's Appendix A — this model's non-Farrin label is correct.
```
Teks baru:
```text
QS 28 is not in Farrin 2014's Appendix A — this model's non-Farrin label is correct. Boundary note (trio validation 2026-12-01): the macro boundary 52|53 is bridged twice — 53 confirms the meaning of 52 (“thumma akkada hādhā al-maʿnā”) and 57 is ʿaṭf on 48; the boundary 68|69 is bridged twice — 69 is the logical continuation of 68 (power → knowledge: “wa-lammā kānat al-qudrah lā tatimmu illā bi-l-ʿilm”) and 76 applies 58 (the ruin of towns) to Qarun. The opening–closing frame now has a second classical witness: al-Suyuti, Marasid (28:17↔28:86; 28:85 migration/return).
```

**Situs:** qasas modelNote — TAMBAH catatan batas — ar — kemunculan yang diharapkan: **1** [TAMBAH]

Teks lama:
```text
وسورة 28 ليست في الملحق A عند فارين 2014 — ووسم هذا النموذج بغير فارين صحيح.
```
Teks baru:
```text
وسورة 28 ليست في الملحق A عند فارين 2014 — ووسم هذا النموذج بغير فارين صحيح. ملاحظة الحدود (تحقق الثلاثي 2026-12-01): الحد الكلي 52|53 مجسَّر مرتين — الآية 53 تؤكد معنى 52 (“thumma akkada hādhā al-maʿnā”) والآية 57 عطف على 48؛ والحد 68|69 مجسَّر مرتين — الآية 69 استمرار منطقي لـ68 (القدرة ← العلم: “wa-lammā kānat al-qudrah lā tatimmu illā bi-l-ʿilm”) والآية 76 تطبق 58 (هلاك القرى) على قارون. ولإطار الافتتاح والختام الآن شاهد كلاسيكي ثانٍ: السيوطي، مراصد المطالع (28:17↔28:86؛ و28:85 هجرة/عودة).
```

### B-3a

**Situs:** lay6 idx 13 — statis ID + kamus id (2 situs) — kemunculan yang diharapkan: **2**

Teks lama:
```text
disalin seperti tercetak di Shamela, bukan teks Tanzil byte-identik).</li>
```
Teks baru:
```text
disalin seperti tercetak di Shamela, bukan teks Tanzil byte-identik). (ringkasan lab — DRAF)</li>
```

**Situs:** lay6 idx 13 — kamus en — kemunculan yang diharapkan: **1**

Teks lama:
```text
copied as printed in Shamela, not byte-identical Tanzil text).</li>
```
Teks baru:
```text
copied as printed in Shamela, not byte-identical Tanzil text). (lab summary — DRAFT)</li>
```

**Situs:** lay6 idx 13 — kamus ar — kemunculan yang diharapkan: **1**

Teks lama:
```text
منسوخًا كما هو مطبوع في الشاملة، لا نص Tanzil حرفيًا).</li>
```
Teks baru:
```text
منسوخًا كما هو مطبوع في الشاملة، لا نص Tanzil حرفيًا). (خلاصة المختبر — مسودة)</li>
```

### B-3b

**Situs:** lay6 idx 122 — statis ID + kamus id (2 situs) — kemunculan yang diharapkan: **2**

Teks lama:
```text
antar-surah (rantai maju).</li>
```
Teks baru:
```text
antar-surah (rantai maju). (ringkasan lab — DRAF)</li>
```

**Situs:** lay6 idx 122 — kamus en — kemunculan yang diharapkan: **1**

Teks lama:
```text
a forward chain).</li>
```
Teks baru:
```text
a forward chain). (lab summary — DRAFT)</li>
```

**Situs:** lay6 idx 122 — kamus ar — kemunculan yang diharapkan: **1**

Teks lama:
```text
بين السور (سلسلة متقدمة).</li>
```
Teks baru:
```text
بين السور (سلسلة متقدمة). (خلاصة المختبر — مسودة)</li>
```

### B-7b

**Situs:** laySub — statis ID + kamus id (2 situs) — kemunculan yang diharapkan: **2**

Teks lama:
```text
dan hierarki Cuypers (lapisan hierarki) dari sumber primer yang dibaca langsung, serta lapisan Islahi (lapisan makro) untuk bingkai 7 kelompok + ʿamud-nya dari kata-kata Islahi sendiri dalam Foreword <i>Tadabbur-i Qur'an</i> (terj. Inggris Saleem) — sedangkan
```
Teks baru:
```text
dan hierarki Cuypers (lapisan hierarki) dari sumber primer yang dibaca langsung, rantai al-Biqa'i QS 81–86 (lapisan antar-surah) dari sumber primer yang dibaca langsung, serta lapisan Islahi (lapisan makro) untuk bingkai 7 kelompok + ʿamud-nya dari kata-kata Islahi sendiri dalam Foreword <i>Tadabbur-i Qur'an</i> (terj. Inggris Saleem) — sedangkan
```

**Situs:** laySub — kamus en — kemunculan yang diharapkan: **1**

Teks lama:
```text
and Cuypers' hierarchy (the hierarchy layer) from primary sources read directly, and the Islahi layer (the macro layer) for its 7-group frame + ʿamud from Islahi's own words in the Foreword of <i>Tadabbur-i Qur'an</i> (Saleem's English translation) — while
```
Teks baru:
```text
and Cuypers' hierarchy (the hierarchy layer) from primary sources read directly, al-Biqa'i's QS 81–86 chain (the inter-surah chain layer) from primary sources read directly, and the Islahi layer (the macro layer) for its 7-group frame + ʿamud from Islahi's own words in the Foreword of <i>Tadabbur-i Qur'an</i> (Saleem's English translation) — while
```

**Situs:** laySub — kamus ar — kemunculan yang diharapkan: **1**

Teks lama:
```text
وتسلسل كويبرس (طبقة التسلسل) من مصادر أولية مقروءة مباشرة، وطبقة الإصلاحي (الطبقة الكلية) في إطار مجموعاتها السبع + العمود من كلمات الإصلاحي نفسه في مقدمة <i>Tadabbur-i Qur'an</i> (ترجمة سليم الإنجليزية) — بينما
```
Teks baru:
```text
وتسلسل كويبرس (طبقة التسلسل) من مصادر أولية مقروءة مباشرة، وسلسلة البقاعي للسور 81–86 (طبقة السلسلة بين السور) من مصادر أولية مقروءة مباشرة، وطبقة الإصلاحي (الطبقة الكلية) في إطار مجموعاتها السبع + العمود من كلمات الإصلاحي نفسه في مقدمة <i>Tadabbur-i Qur'an</i> (ترجمة سليم الإنجليزية) — بينما
```

### D-1.4

**Situs:** maryamYahyaHO A6 19:12 trans.id — kemunculan yang diharapkan: **1**

Teks lama:
```text
“Wahai Yahya, peganglah Kitab dengan teguh; Kami beri ia hikmah selagi anak.” (12)
```
Teks baru:
```text
“(Allah berfirman,) \"Wahai Yahya, ambillah (pelajarilah) Kitab (Taurat) itu dengan sungguh-sungguh.\" Kami menganugerahkan hikmah kepadanya (Yahya) selagi dia masih kanak-kanak.” (12)
```

**Situs:** maryamYahyaHO A6 19:12 trans.en — kemunculan yang diharapkan: **1**

Teks lama:
```text
“[O Yahya], take the Scripture with determination. And We gave him judgement [while yet] a boy.” (12)
```
Teks baru:
```text
“[Allah said], \"O Yahya, take the Scripture [i.e., adhere to it] with determination.\" And We gave him judgement [while yet] a boy.” (12)
```

**Situs:** maryamYahyaHO A7 19:13a trans.id — kemunculan yang diharapkan: **1**

Teks lama:
```text
“Kasih sayang dari sisi Kami dan kesucian.” (13a)
```
Teks baru:
```text
“(Kami anugerahkan juga kepadanya) rasa kasih sayang (kepada sesama) dari Kami dan bersih (dari dosa).” (13a)
```

**Situs:** maryamYahyaHO A8 19:13b trans.id — kemunculan yang diharapkan: **1**

Teks lama:
```text
“…dan ia orang yang bertakwa (taqiyyā).” (13b)
```
Teks baru:
```text
“Dia pun adalah seorang yang bertakwa.” (13b)
```

**Situs:** maryamYahyaHO A8 19:13b trans.en — kemunculan yang diharapkan: **1**

Teks lama:
```text
“…and he was fearing of Allah (taqiyyā).” (13b)
```
Teks baru:
```text
“…and he was fearing of Allah.” (13b)
```

**Situs:** maryamYahyaHO A7′ 19:14 trans.id — kemunculan yang diharapkan: **1**

Teks lama:
```text
“Berbakti kepada kedua orang tuanya, dan bukan orang sombong yang durhaka.” (14)
```
Teks baru:
```text
“(Dia) orang yang berbakti kepada kedua orang tuanya dan dia bukan orang yang sombong lagi durhaka.” (14)
```

**Situs:** maryamYahyaHO A6′ 19:15 trans.id — kemunculan yang diharapkan: **1**

Teks lama:
```text
“Kesejahteraan atasnya pada hari ia dilahirkan, hari ia wafat, dan hari ia dibangkitkan hidup.” (15)
```
Teks baru:
```text
“Kesejahteraan baginya (Yahya) pada hari dia dilahirkan, hari dia wafat, dan hari dia dibangkitkan hidup kembali.” (15)
```

### D-3.2

**Situs:** zalzalah A (99:1–3) trans.id — kemunculan yang diharapkan: **1**

Teks lama:
```text
'Apabila bumi diguncangkan dengan guncangan yang dahsyat, dan bumi mengeluarkan beban-beban beratnya, dan manusia bertanya, 'Ada apa dengan bumi ini?'' (1–3).
```
Teks baru:
```text
'Apabila bumi diguncangkan dengan guncangan yang dahsyat, bumi mengeluarkan isi perutnya, dan manusia bertanya, \"Apa yang terjadi dengannya (bumi)?\"' (1–3).
```

**Situs:** zalzalah A (99:1–3) trans.en — kemunculan yang diharapkan: **1**

Teks lama:
```text
'When the earth is shaken with its (final) earthquake, and the earth discharges its burdens, and man says, 'What is wrong with it?'' (1–3).
```
Teks baru:
```text
'When the earth is shaken with its [final] earthquake and the earth discharges its burdens, and man says, 'What is [wrong] with it?'' (1–3).
```

**Situs:** zalzalah x (99:4–6) trans.id — kemunculan yang diharapkan: **1**

Teks lama:
```text
'Pada hari itu bumi menyampaikan beritanya, karena Tuhanmu telah mewahyukan (perintah) kepadanya. Pada hari itu manusia keluar berkelompok-kelompok untuk diperlihatkan kepada mereka (balasan) perbuatan mereka' (4–6).
```
Teks baru:
```text
'Pada hari itu (bumi) menyampaikan berita (tentang apa yang diperbuat manusia di atasnya), karena sesungguhnya Tuhanmu telah memerintahkan (yang demikian itu) kepadanya. Pada hari itu manusia keluar (dari kuburnya) dalam keadaan terpencar untuk diperlihatkan kepada mereka (balasan) semua perbuatan mereka' (4–6).
```

**Situs:** zalzalah x (99:4–6) trans.en — kemunculan yang diharapkan: **1**

Teks lama:
```text
'That Day it will report its news, because your Lord inspired it. That Day people will depart separated (into categories) to be shown (the consequence of) their deeds' (4–6).
```
Teks baru:
```text
'That Day, it will report its news, because your Lord has inspired [i.e., commanded] it. That Day, the people will depart separated [into categories] to be shown [the result of] their deeds' (4–6).
```

**Situs:** zalzalah A′ (99:7–8) trans.id — kemunculan yang diharapkan: **1**

Teks lama:
```text
'Maka siapa yang mengerjakan kebaikan seberat zarah, niscaya dia akan melihat (balasan)nya. Dan siapa yang mengerjakan kejahatan seberat zarah, niscaya dia akan melihat (balasan)nya' (7–8).
```
Teks baru:
```text
'Siapa yang mengerjakan kebaikan seberat zarah, dia akan melihat (balasan)-nya. Siapa yang mengerjakan kejahatan seberat zarah, dia akan melihat (balasan)-nya' (7–8).
```

### D-3.3

**Situs:** filQuraysh A (105:1–5) trans.en — kemunculan yang diharapkan: **1**

Teks lama:
```text
and made them like eaten straw
```
Teks baru:
```text
and He made them like eaten straw
```

### D-4

**Situs:** maryamYahyaHO source — 3 bahasa (tanggal sama di ketiganya) — kemunculan yang diharapkan: **3**

Teks lama:
```text
2023-05-12
```
Teks baru:
```text
2021-10-08
```

---

## Butir keputusan yang muncul selama penerapan (untuk parent/pengguna)

1. **A-01 — ikuti B §7.4, bukan ringkasan tugas.** Ringkasan tugas berkata tombol/judul "tanpa '(DRAF)'"; spesifikasi mengikat B §7.4 memakai disambiguasi "(DRAF sebagai model; atribusi TERVALIDASI)" di 3 situs × 3 bahasa. Payload memakai B §7.4.
2. **Konvensi nama EN 19:12–15 (D §1.4).** "O Yahya" dipertahankan (bukan "O John" verbatim Saheeh) dan "Allah" dipertahankan (bukan "Allāh"), sesuai instruksi tugas — rendering nama yang ada dipertahankan. Ini penyimpangan yang disengaja dari Saheeh verbatim, dicatat sebagai keputusan konvensi, bukan kesalahan ketik. (D §1.3 mencatat hal yang sama untuk `maryamZakaria` 19:2 "Zakaria" vs "Zechariah".)
3. **A-08 — premis usang.** Parafrasa lama ("akhir kembali kepada awal, memeluknya dengan cara terbaik") sudah 0× di mirror; teks live kini memuat pembalikan D-07 yang lebih baru (kutipan transliterasi Forghan L760). Kutipan Arab verbatim A-08 ditambahkan sebagai kutipan al-Biqa'i 67:30 TAMBAHAN pada catatan segmen A′ Mulk, tanpa menghapus teks D-07. Kutipan ini prosa al-Biqa'i (bukan teks Qur'an), jadi verifikasi Tanzil tidak berlaku; verifikasi dilakukan byte-per-byte terhadap `validasi-sisa-semua.md:140`.
4. **A-14 — string catatan disusun, bukan verbatim spesifikasi.** A-14 tidak memberi string persis; catatan batas trio disusun dari `validasi-draft-ho-trio.md` §2.5/§3.4/§3.6/§4.1/§4.2/§8 dengan kutipan Arab verbatim dari dossier itu. Kahf: 5 jembatan; Mulk: hanya 24|25 + 28|29 yang ditambahkan (11|12, 15|16, 21|22 sudah ada di modelNote); Qasas: 2 jembatan per batas + saksi kedua Marasid (28:17↔28:86; 28:85) yang belum ada di modelNote.
5. **A-03/A-04 — penempatan anotasi C §22.6.** Kedua string C §22.6 (label saksi AI + anotasi L1/L2/L3/L6) ditempel SEKALI di akhir modelNote Nur ("catatan model Nur" menurut §22.6), bukan diulang di tiap catatan segmen — untuk menghindari 12 penyisipan yang sama. Label A2 lama diganti di SEMUA 6 situs per bahasa (source + modelNote + 4 catatan segmen). Catatan segmen L5 diperbarui: TafsirLab kini PENENTANG (AI) pembagian terkoreksi, bukan "tidak dihitung".
6. **A-07 — perbaikan sitasi 2015→2013 sudah diterapkan** sebelum ronde ini (0× "Azaiez 2015" di mirror); yang diterapkan di ronde ini hanya catatan perbedaan segmen a.
7. **C §22.6 AR — koreksi ketik sumber.** String AR inventaris menulis "تفسير لاب"; payload memakai "TafsirLab" (Latin) agar konsisten dengan semua penyebutan TafsirLab lain di prototipe (AR memakai nama Latin).
8. **D §1.4 — cakupan.** Hanya field `trans` yang dikoreksi. Field `theme` dan kutipan modelNote yang memparafrasakan/mengutip wording lama (mis. theme A6 "'Wahai Yahya, peganglah Kitab dengan teguh'"; modelNote "wa-kāna taqiyyā ('dan ia orang yang bertakwa')") TIDAK diubah karena D §1.4 tidak menyebutkannya — perlu keputusan terpisah bila ingin diselaraskan.
9. **B-4 — interval 34→35 kini mustahil.** Setelah pin ★122 untuk 33→34, interval dossier 34→35 (~119–120) berada SEBELUM jangkar dan pasti salah. Dicatat di dossier sebagai prioritas pin berikutnya; tidak ditebak di ronde ini.
10. **QS 69/74 — disambiguasi label yang sama (B §7.4, catatan cakupan).** Pola yang sama (tombol "(DRAF)" + hero "TERVALIDASI sebagai atribusi") berlaku juga untuk QS 69 (`btnHaqqah`) dan QS 74 (`btnMuddaththir`). Spesifikasi gelombang ini hanya mencakup QS 85; parent memutuskan apakah disambiguasi yang sama diterapkan ke QS 69/74.

## Yang TIDAK termasuk gelombang ini (tertahan / di luar cakupan)

- Kelas (b)/(c) inventaris A/B/C/D — tidak diterapkan.
- Model baru QS 74/96/69 — gelombang 2.
- B-4 pin 34→35/35→36 dst. — belum terverifikasi via usul.ai (hanya 7 pin §4.3 yang diterapkan, di dossier).
- D §2(a) 100:8 dan D §2(b) 105:5 — TIDAK DAPAT DIPASTIKAN, tetap; butuh cek visual hlm. 599/601 buku cetak fisik.
- §9A butir 38 (catatan penerapan ronde ini) — ditulis terpisah di `standar-korpus.md` setelah payload ini terverifikasi.
