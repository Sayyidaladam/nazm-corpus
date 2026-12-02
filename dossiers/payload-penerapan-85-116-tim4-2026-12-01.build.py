# -*- coding: utf-8 -*-
"""Builder payload penerapan §9A 99-102, 110-111, 115-116 + kontingen 114.
BACA live, TERAPKAN HANYA pada salinan cermin /tmp. TIDAK menyentuh live.
Setiap op: jangkar lama harus tepat 1x sebelum diganti, 0x sesudah; baru 1x.
Jalankan: python3 /tmp/payload85-116/build.py
"""
import re, json, pathlib, difflib, subprocess, sys

HOME = pathlib.Path.home()
LIVE_PATH = HOME / "workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html"
OUTDIR = pathlib.Path("/tmp/payload85-116")
LIVE = LIVE_PATH.read_text(encoding="utf-8")
RM_START = LIVE.find("var RING_MODELS = {")
mirror = LIVE
ops = []          # dicts: id, butir, model, field, loc, old, new
notes = []        # verifikasi / temuan non-op
RLM = "\u200f"

# ---------------- helpers: ekstraksi byte-exact dari live ----------------
def extract_block(text, key):
    # kunci di kolom 6 spasi, KECUALI duha/sharh/tin (kolom 0, generator lain) — terima indent apa pun
    pat = re.compile(r"^ *" + re.escape(key) + r": \{$", re.M)
    m = pat.search(text, RM_START if text is LIVE else text.find("var RING_MODELS = {"))
    if not m:
        raise ValueError("block not found: " + key)
    start = m.start(); i = m.end() - 1; depth = 0; instr = None; esc = False; j = i
    while j < len(text):
        c = text[j]
        if instr:
            if esc: esc = False
            elif c == "\\": esc = True
            elif c == instr: instr = None
        else:
            if c in ('"', "'"): instr = c
            elif c == "{": depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0: return text[start:j + 1]
        j += 1
    raise ValueError("unbalanced: " + key)

def scan_qstrings(s):
    out = []; i = 0
    while i < len(s):
        if s[i] == '"':
            j = i + 1; start = j
            while j < len(s):
                c = s[j]
                if c == "\\": j += 2; continue
                if c == '"': break
                j += 1
            out.append(s[start:j]); i = j + 1
        else: i += 1
    return out

def field_span(block, field):
    m = re.search(r'"?' + field + r'"?\s*:\s*\{', block)
    i = block.index("{", m.start())
    depth = 0; instr = None; esc = False; j = i
    while j < len(block):
        c = block[j]
        if instr:
            if esc: esc = False
            elif c == "\\": esc = True
            elif c == instr: instr = None
        else:
            if c in ('"', "'"): instr = c
            elif c == "{": depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0: return block[i:j + 1]
        j += 1
    raise ValueError("field span: " + field)

def field_values(block, field):
    qs = scan_qstrings(field_span(block, field))
    if len(qs) == 6 and qs[0] == "id": return [qs[1], qs[3], qs[5]]
    if len(qs) == 3: return qs
    raise ValueError(f"{field}: {len(qs)} qstrings")

def cur_block(key):
    return extract_block(mirror, key)

def cur_values(key, field):
    return field_values(cur_block(key), field)

def do(opid, butir, model, field, loc, old, new, mode="replace"):
    global mirror
    assert old and old != new, f"{opid}: old kosong/sama"
    c0 = mirror.count(old)
    assert c0 == 1, f"{opid}: jangkar lama count={c0} (harus 1): {old[:160]!r}"
    mirror = mirror.replace(old, new, 1)
    # Invarian umum: new tepat 1x; old hanya boleh tersisa bila old adalah substring new
    # (kasus perpanjangan: tail-append & ekor source — old menjadi awalan new).
    assert mirror.count(new) == 1, f"{opid}: string baru count={mirror.count(new)} (harus 1): {new[:160]!r}"
    exp_old = 1 if old in new else 0
    assert mirror.count(old) == exp_old, f"{opid}: jangkar lama count={mirror.count(old)} (harus {exp_old})"
    ops.append({"id": opid, "butir": butir, "model": model, "field": field,
                "loc": loc, "old": old, "new": new})
    print(f"  OK {opid} [{field}/{loc}]")

# ---------------- baseline live ----------------
print("== BASELINE LIVE ==")
assert "<b>117</b>" in LIVE
mn_span = LIVE[LIVE.find("var MODEL_NAMES = {"):LIVE.find("};", LIVE.find("var MODEL_NAMES = {"))]
mn_entries = re.findall(r'(?<![A-Za-z])(\w+):"', mn_span)
print("MODEL_NAMES entries:", len(mn_entries))
assert len(mn_entries) == 117, len(mn_entries)
n_val_live = LIVE.count('mapStatus: "validated"') + LIVE.count('"mapStatus": "validated"')
print("mapStatus validated (live):", n_val_live)
for k in ["adiyat", "takathur", "asr", "humazah", "alaqAsnawi", "maryamAbdelHaleem",
          "muddaththirCuypers", "buruj", "maryamCZ"]:
    b = extract_block(LIVE, k)
    assert not re.search(r"(?m)^\s*\"?mapStatus\"?\s*:", b), f"{k} sudah punya mapStatus!"
    print(f"  {k}: mapStatus kosong (terkonfirmasi) pivot={re.search(r'pivotIndex[^,\\n]*', b).group(0)}")
# temuan isi live (dicatat, bukan op)
for k in ["adiyat", "takathur", "asr", "humazah"]:
    v = field_values(extract_block(LIVE, k), "modelNote")
    assert all("2018" in x for x in v), f"{k}: caveat buku 2018 hilang di salah satu bahasa!"
    notes.append(f"{k}: caveat revisi buku Inggris 2018 SUDAH ADA di modelNote live ID/EN/AR "
                 f"(hlm. 226/236/239/240 per model) — tanpa penggantian baru.")
    assert ("BUKAN cincin" in v[0]) or ("cincin Cuypers" in v[0])
notes.append("99-101: pernyataan BUKAN cincin SUDAH ADA di modelNote live (adiyat/takathur/asr); "
             "102: konsentris + pusat ay. 5 + Neuwirth hlm. 233 SUDAH ADA — tanpa penggantian baru.")
v = field_values(extract_block(LIVE, "maryamAbdelHaleem"), "modelNote")
assert "89–96" in v[0] and "88–96" in v[0] and "Table 1" in v[0] and "VoR" in v[0]
notes.append("111: diskrepansi S15 89-96 vs 88-96, caveat paginasi naskah ≠ VoR, Table 1 SUDAH ADA "
             "di modelNote live — tanpa penggantian baru.")
v = field_values(extract_block(LIVE, "alaqAsnawi"), "modelNote")
assert "ZELLENTIN" in v[0]
notes.append("110: dissent Zellentin SUDAH ADA di modelNote live — tanpa penggantian baru.")
b = extract_block(LIVE, "maryamCZ")
assert b.count("TERVALIDASI") == 2 and b.count("VALIDATED") == 2 and b.count("موثّقة") == 2
notes.append("114: klaim 'atribusi TERVALIDASI' ADA 2x per bahasa di maryamCZ (source + modelNote head) — dipersempit (Bagian C).")
assert "5 LAPISAN TERVALIDASI" in LIVE
notes.append("layBadge Lapisan Munasabah (5 TERVALIDASI · 2 DRAF, rantai al-Gharnathi + pasangan 19↔42) "
             "TIDAK disentuh: itu lencana lapisan munasabah, bukan model cincin; frasa '5 lapisan TERVALIDASI' "
             "di riwayat keputusan §9A 31 adalah catatan historis — tidak diubah.")

# ---------------- data kalimat baru (domain nilai; tanpa " ASCII / tanpa backslash) ----------------
LI = {"id": 0, "en": 1, "ar": 2}
TITLE_SFX = {
    "id": ("(DRAF)", "(TERVALIDASI atribusi; skema tetap DRAF)"),
    "en": ("(DRAFT)", "(VALIDATED attribution; scheme stays DRAFT)"),
    "ar": ("(مسودة)", "(موثّقة النسبة؛ المخطط يبقى مسودة)"),
}
TITLE_SFX_BURUJ = {
    "id": ("(DRAF sebagai model; atribusi TERVALIDASI)", "(TERVALIDASI atribusi; skema tetap DRAF)"),
    "en": ("(DRAFT as a model; attribution VALIDATED)", "(VALIDATED attribution; scheme stays DRAFT)"),
    "ar": ("(مسودة بوصفه نموذجًا؛ النسبة موثّقة)", "(موثّقة النسبة؛ المخطط يبقى مسودة)"),
}
BTN_SFX = TITLE_SFX
BTN_SFX_BURUJ = TITLE_SFX_BURUJ

def status_sent(n, lang):
    return {"id": f"Atribusi TERVALIDASI (butir {n}); skema tetap DRAF.",
            "en": f"Attribution VALIDATED (item {n}); the scheme stays DRAFT.",
            "ar": f"النسبة موثّقة (البند {n})؛ والمخطط يبقى مسودة."}[lang]

CLOSE = {
 "id": "TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.",
 "en": "VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.",
 "ar": "و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.",
}

def src99(n, sec, q, pages):
    return {
 "id": f"Michel Cuypers, «Structures rhétoriques des sourates 99 à 104», Annales islamologiques 33 (1999), hlm. 31–62 — {sec} QS {q} (hlm. {pages}); dibaca penuh secara visual dari pindaian Persée (https://www.persee.fr/doc/anisl_0570-1716_1999_num_33_1_1234; IFAO: https://www.ifao.egnet.net/anisl/33/2 — PDF tanpa lapisan teks); atribusi TERVALIDASI (butir {n}); skema DRAF",
 "en": f"Michel Cuypers, «Structures rhétoriques des sourates 99 à 104», Annales islamologiques 33 (1999), pp. 31–62 — {sec} on QS {q} (pp. {pages}); read in full visually from the Persée scan (https://www.persee.fr/doc/anisl_0570-1716_1999_num_33_1_1234; IFAO: https://www.ifao.egnet.net/anisl/33/2 — PDF with no text layer); attribution VALIDATED (item {n}); scheme DRAFT",
 "ar": f"ميشيل كويبرس، «Structures rhétoriques des sourates 99 à 104»، {RLM}Annales islamologiques {RLM}33 (1999)، ص 31–62 — {sec} عن سورة {q} (ص {pages})؛ مقروء كاملًا بصريًا من مسح {RLM}Persée ({RLM}https://www.persee.fr/doc/anisl_0570-1716_1999_num_33_1_1234؛ {RLM}IFAO: {RLM}https://www.ifao.egnet.net/anisl/33/2 — ملف PDF بلا طبقة نصية)؛ النسبة موثّقة (البند {n})؛ والمخطط مسودة",
    }

TAILS = {
99: {
 "id": "ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 99): Cuypers, AnIsl 33 (1999) §1.2, dibaca penuh secara visual dari pindaian Persée/IFAO (PDF artikel berupa pindaian tanpa lapisan teks) — «deux morceaux nettement distincts»: sumpah (1–5) dan apodosisnya (6–11); surah ini BUKAN cincin menurut Cuypers; skema tetap DRAF sebagai struktur sekuensial. " + CLOSE["id"],
 "en": "ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 99): Cuypers, AnIsl 33 (1999) §1.2, read in full visually from the Persée/IFAO scan (the article PDF is a scan with no text layer) — “deux morceaux nettement distincts”: the oath (1–5) and its apodosis (6–11); this surah is NOT a ring according to Cuypers; the scheme stays DRAFT as a sequential structure. " + CLOSE["en"],
 "ar": f"رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 99): كويبرس، {RLM}AnIsl 33 (1999) {RLM}§1.2، مقروء كاملًا بصريًا من مسح {RLM}Persée/{RLM}IFAO (ملف PDF للمقال مسح بلا طبقة نصية) — «deux morceaux nettement distincts»: القسم (1–5) وجوابه (6–11)؛ وهذه السورة ليست حلقة عند كويبرس؛ والمخطط يبقى مسودة بوصفه بنية متتابعة. " + CLOSE["ar"],
},
100: {
 "id": "ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 100): Cuypers, AnIsl 33 (1999) §1.4, dibaca penuh secara visual dari pindaian Persée/IFAO (PDF artikel berupa pindaian tanpa lapisan teks) — tiga segmen linear: morceau bimembre tunggal (1–2, dakwaan) dan morceau dua trimembre (3–5 / 6–8, ancaman dan janji hukuman); Cuypers menolak pembagian empat pasang Neuwirth; surah ini BUKAN cincin; skema tetap DRAF sebagai struktur linear. " + CLOSE["id"],
 "en": "ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 100): Cuypers, AnIsl 33 (1999) §1.4, read in full visually from the Persée/IFAO scan (the article PDF is a scan with no text layer) — three linear segments: a single bimember part (1–2, the charge) and a part of two trimembers (3–5 / 6–8, threat and promised punishment); Cuypers rejects Neuwirth's four verse-pairs; this surah is NOT a ring; the scheme stays DRAFT as a linear structure. " + CLOSE["en"],
 "ar": f"رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 100): كويبرس، {RLM}AnIsl 33 (1999) {RLM}§1.4، مقروء كاملًا بصريًا من مسح {RLM}Persée/{RLM}IFAO (ملف PDF للمقال مسح بلا طبقة نصية) — ثلاثة مقاطع خطية: مقطع ثنائي مفرد (1–2، الدعوى) ومقطعان ثلاثيان (3–5 / 6–8، الوعيد ووعد العقاب)؛ ويرفض كويبرس تقسيم نويرث إلى أربعة أزواج؛ وهذه السورة ليست حلقة؛ والمخطط يبقى مسودة بوصفه بنية خطية. " + CLOSE["ar"],
},
101: {
 "id": "ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 101): Cuypers, AnIsl 33 (1999) §1.5, dibaca penuh secara visual dari pindaian Persée/IFAO (PDF artikel berupa pindaian tanpa lapisan teks) — «deux unités antithétiques»: perdition umum (1–2) dan pengecualian empat kebajikan (3); surah ini BUKAN cincin menurut Cuypers; hipotesis Blachère bahwa ay. 3 diduga tambahan belakangan beserta pembacaan gaya Cuypers sebagai alternatif tetap dicatat di atas; skema tetap DRAF. " + CLOSE["id"],
 "en": "ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 101): Cuypers, AnIsl 33 (1999) §1.5, read in full visually from the Persée/IFAO scan (the article PDF is a scan with no text layer) — “deux unités antithétiques”: general perdition (1–2) and the exception of the four virtues (3); this surah is NOT a ring according to Cuypers; Blachère's hypothesis that v. 3 is a later addition, together with Cuypers's stylistic reading as an alternative, remains recorded above; the scheme stays DRAFT. " + CLOSE["en"],
 "ar": f"رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 101): كويبرس، {RLM}AnIsl 33 (1999) {RLM}§1.5، مقروء كاملًا بصريًا من مسح {RLM}Persée/{RLM}IFAO (ملف PDF للمقال مسح بلا طبقة نصية) — «وحدتان متضادتان»: الخسران العام (1–2) واستثناء الفضائل الأربع (3)؛ وهذه السورة ليست حلقة عند كويبرس؛ وفرضية بلاشير بأن الآية 3 إضافة متأخرة محتملة مع قراءة كويبرس الأسلوبية بديلًا تبقيان مدونتين أعلاه؛ والمخطط يبقى مسودة. " + CLOSE["ar"],
},
102: {
 "id": "ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 102): Cuypers, AnIsl 33 (1999) §1.6, hlm. 49–51, dibaca penuh secara visual dari pindaian Persée/IFAO (PDF artikel berupa pindaian tanpa lapisan teks) — «Cette sourate, concentrique, est composée de deux morceaux séparés par un membre de transition», anggota pusat ay. 5 (pertanyaan retoris stereotip); pembagian ini sejalan dengan Neuwirth (hlm. 233); varian HO tetap DRAF; skema tetap DRAF. " + CLOSE["id"],
 "en": "ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 102): Cuypers, AnIsl 33 (1999) §1.6, pp. 49–51, read in full visually from the Persée/IFAO scan (the article PDF is a scan with no text layer) — “Cette sourate, concentrique, est composée de deux morceaux séparés par un membre de transition”, the central member v. 5 (a stereotyped rhetorical question); this division is exactly Neuwirth's (p. 233); the HO variant stays DRAFT; the scheme stays DRAFT. " + CLOSE["en"],
 "ar": f"رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 102): كويبرس، {RLM}AnIsl 33 (1999) {RLM}§1.6، ص 49–51، مقروء كاملًا بصريًا من مسح {RLM}Persée/{RLM}IFAO (ملف PDF للمقال مسح بلا طبقة نصية) — «هذه السورة، مركّزة، تتكون من جزأين يفصل بينهما عضو انتقالي»، والعضو المركزي الآية 5 (سؤال بلاغي نمطي)؛ وهذا التقسيم هو تقسيم نويرث نفسه (ص 233)؛ وصيغة {RLM}Heavenly Order تبقى مسودة؛ والمخطط يبقى مسودة. " + CLOSE["ar"],
},
110: {
 "id": "ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 110): Asnawi 2021, QURANICA 13/1, hlm. 165–194, DOI 10.22452/quranica.vol13no1.7, dibaca penuh (PDF OJS, 2.050 baris) — dua bagian paralel 1–8 / 9–19, BUKAN cincin; QURANICA terbitan University of Malaya (Malaysia), bukan jurnal Indonesia — kenaikan bersandar ambang umum §9A 39; QS 96 tetap diperselisihkan tanpa model utama; dissent Zellentin tetap dicatat di atas; skema tetap DRAF. " + CLOSE["id"],
 "en": "ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 110): Asnawi 2021, QURANICA 13/1, pp. 165–194, DOI 10.22452/quranica.vol13no1.7, read in full (OJS PDF, 2,050 lines) — two parallel parts 1–8 / 9–19, NOT a ring; QURANICA is published by the University of Malaya (Malaysia), not an Indonesian journal — the rise rests on the general §9A 39 threshold; QS 96 remains disputed with no main model; the Zellentin dissent remains recorded above; the scheme stays DRAFT. " + CLOSE["en"],
 "ar": f"رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 110): أشناوي 2021، {RLM}QURANICA {RLM}13/1، ص 165–194، {RLM}DOI {RLM}10.22452/quranica.vol13no1.7، مقروء كاملًا (ملف OJS، 2.050 سطرًا) — جزءان متوازيان 1–8 / 9–19، ليست حلقة؛ {RLM}QURANICA تصدر عن جامعة ملايا (ماليزيا)، لا عن مجلة إندونيسية — والرفع يستند إلى عتبة {RLM}§9A 39 العامة؛ وسورة 96 تبقى متنازعًا عليها بلا نموذج رئيسي؛ واعتراض زيلنتين يبقى مدونًا أعلاه؛ والمخطط يبقى مسودة. " + CLOSE["ar"],
},
111: {
 "id": "ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 111): Abdel Haleem 2020, JQS 22.2, hlm. 60–85, DOI 10.3366/jqs.2020.0425, naskah diterima SOAS dibaca penuh (1.736 baris; VoR tidak dibaca) — 16 seksi dalam 2 bagian 1–65 / 66–98, BUKAN cincin; S15 = 88–96 dengan diskrepansi “89–96” (daftar isi) vs “88–96” (judul + pembahasan) tetap dicatat di atas; caveat paginasi naskah ≠ VoR dan Table 1 yang tidak muncul dalam ekstraksi tetap dicatat di atas; skema tetap DRAF. " + CLOSE["id"],
 "en": "ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 111): Abdel Haleem 2020, JQS 22.2, pp. 60–85, DOI 10.3366/jqs.2020.0425, the SOAS accepted manuscript read in full (1,736 lines; the VoR not read) — 16 sections in 2 parts 1–65 / 66–98, NOT a ring; S15 = 88–96 with the “89–96” (contents) vs “88–96” (heading + discussion) discrepancy still recorded above; the manuscript-pagination ≠ VoR caveat and the Table 1 absent from the extraction remain recorded above; the scheme stays DRAFT. " + CLOSE["en"],
 "ar": f"رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 111): عبد الحليم 2020، {RLM}JQS {RLM}22.2، ص 60–85، {RLM}DOI {RLM}10.3366/jqs.2020.0425، المخطوط المقبول من {RLM}SOAS مقروء كاملًا (1.736 سطرًا؛ والنسخة المنشورة لم تُقرأ) — 16 قسمًا في جزأين 1–65 / 66–98، ليست حلقة؛ والقسم 15 = 88–96 مع التباين “89–96” (الفهرس) مقابل “88–96” (العنوان والمناقشة) مدون أعلاه؛ وتحفظ ترقيم المخطوط مقابل النسخة المنشورة والجدول 1 الغائب عن الاستخراج مدونان أعلاه؛ والمخطط يبقى مسودة. " + CLOSE["ar"],
},
}

HEADS = {
110: {
 "id": ("MASUK PROTOTIPE sebagai varian DRAF — keputusan pengguna 2026-12-01 (P-02).",
        "MASUK PROTOTIPE sebagai varian DRAF — keputusan pengguna 2026-12-01 (P-02); ATRIBUSI TERVALIDASI 2026-12-01 (butir 110)."),
 "en": ("ENTERS THE PROTOTYPE as a DRAFT variant — user decision 2026-12-01 (P-02).",
        "ENTERS THE PROTOTYPE as a DRAFT variant — user decision 2026-12-01 (P-02); ATTRIBUTION VALIDATED 2026-12-01 (item 110)."),
 "ar": ("تدخل النموذج صيغةَ مسودة — قرار المستخدم 2026-12-01 (P-02).",
        "تدخل النموذج صيغةَ مسودة — قرار المستخدم 2026-12-01 (P-02)؛ والنسبة موثّقة 2026-12-01 (البند 110)."),
},
111: {
 "id": ("MASUK PROTOTIPE sebagai DRAF — VARIAN 4 QS 19.",
        "MASUK PROTOTIPE sebagai DRAF — VARIAN 4 QS 19; ATRIBUSI TERVALIDASI 2026-12-01 (butir 111)."),
 "en": ("ENTERS THE PROTOTYPE as DRAFT — VARIANT 4 for QS 19.",
        "ENTERS THE PROTOTYPE as DRAFT — VARIANT 4 for QS 19; ATTRIBUTION VALIDATED 2026-12-01 (item 111)."),
 "ar": ("يدخل النموذج مسودةً — الصيغة 4 لسورة 19.",
        "يدخل النموذج مسودةً — الصيغة 4 لسورة 19؛ والنسبة موثّقة 2026-12-01 (البند 111)."),
},
}

# ---------------- op helpers per field ----------------
def apply_mapstatus(key, butir):
    b = cur_block(key)
    first = b.split("\n")[1]
    ms = '        "mapStatus": "validated",' if '"pivotIndex"' in first else '        mapStatus: "validated",'
    old = f"      {key}: {{\n{first}"
    new = f"      {key}: {{\n{ms}\n{first}"
    do(f"{butir}-{key}-mapstatus", butir, key, "mapStatus", "RING_MODELS", old, new)

def apply_title(key, butir, sfx):
    vals = cur_values(key, "title")
    for lang in ["id", "en", "ar"]:
        old_v = vals[LI[lang]]
        o_s, n_s = sfx[lang]
        assert old_v.endswith(o_s), f"{key} title[{lang}] tidak berakhir {o_s!r}: {old_v[-40:]!r}"
        new_v = old_v[:-len(o_s)] + n_s
        do(f"{butir}-{key}-title-{lang}", butir, key, "title", lang, old_v, new_v)

def apply_buttons(key, btn, butir, sfx):
    global mirror
    m = re.search(r'data-i18n="' + re.escape(btn) + r'">(.*?)</button>', mirror)
    assert m, f"HTML button {btn} tidak ditemukan"
    old_v = m.group(1)
    o_s, n_s = sfx["id"]
    assert old_v.endswith(o_s), f"{btn} HTML tidak berakhir {o_s!r}"
    new_v = old_v[:-len(o_s)] + n_s
    do(f"{butir}-{key}-btn-html", butir, key, "button", "html",
       f'data-i18n="{btn}">{old_v}</button>', f'data-i18n="{btn}">{new_v}</button>')
    occ = list(re.finditer(re.escape(btn) + r':\s*"((?:[^"\\]|\\.)*)"', mirror))
    assert len(occ) == 3, f"{btn}: kemunculan I18N = {len(occ)} (harus 3)"
    for m2, lang in zip(occ, ["id", "en", "ar"]):
        old_v = m2.group(1)
        o_s, n_s = sfx[lang]
        assert old_v.endswith(o_s), f"{btn} I18N[{lang}] tidak berakhir {o_s!r}: {old_v[-50:]!r}"
        new_v = old_v[:-len(o_s)] + n_s
        do(f"{butir}-{key}-btn-{lang}", butir, key, "button", f"i18n-{lang}",
           f'{btn}: "{old_v}"', f'{btn}: "{new_v}"')

def apply_mn(key, butir):
    global mirror
    span_start = mirror.find("var MODEL_NAMES = {")
    span_end = mirror.find("};", span_start)
    span = mirror[span_start:span_end]
    m = re.search(r'(?<![A-Za-z])' + re.escape(key) + r':"((?:[^"\\]|\\.)*)"', span)
    assert m, f"MODEL_NAMES {key} tidak ditemukan"
    old_entry = m.group(0)
    assert old_entry.endswith('(DRAF)"'), f"MN {key} tidak berakhir (DRAF): {old_entry!r}"
    new_entry = old_entry[:-len('(DRAF)"')] + '(TERVALIDASI atribusi)"'
    do(f"{butir}-{key}-modelnames", butir, key, "MODEL_NAMES", "MODEL_NAMES", old_entry, new_entry)

def apply_source_full(key, butir, new_src):
    vals = cur_values(key, "source")
    for lang in ["id", "en", "ar"]:
        do(f"{butir}-{key}-source-{lang}", butir, key, "source", lang, vals[LI[lang]], new_src[lang])

def apply_source_tail(key, butir, tails):
    # tails: lang -> (old_tail, new_tail); ganti ekor nilai source utuh
    vals = cur_values(key, "source")
    for lang in ["id", "en", "ar"]:
        old_v = vals[LI[lang]]
        o_t, n_t = tails[lang]
        assert old_v.endswith(o_t), f"{key} source[{lang}] tidak berakhir {o_t!r}: {old_v[-60:]!r}"
        new_v = old_v[:-len(o_t)] + n_t
        do(f"{butir}-{key}-source-{lang}", butir, key, "source", lang, old_v, new_v)

def apply_status99(key, butir):
    pats = {
        "id": (r"Skema artikel Prancis 1999 ini.*?Status: DRAF\.", "Status: DRAF."),
        "en": (r"This 1999 French article.*?Status: DRAF\.", "Status: DRAF."),
        "ar": (r"قد يكون مخطط المقال الفرنسي 1999.*?الحالة: مسودة\.", "الحالة: مسودة."),
    }
    for lang in ["id", "en", "ar"]:
        val = cur_values(key, "modelNote")[LI[lang]]
        m = re.search(pats[lang][0], val)
        assert m, f"{key} note[{lang}]: pola status tidak ditemukan"
        old = m.group(0)
        new = old[:old.rfind(pats[lang][1])] + status_sent(butir, lang)
        do(f"{butir}-{key}-note-status-{lang}", butir, key, "modelNote", f"status-{lang}", old, new)

def apply_tail_append(key, butir):
    for lang in ["id", "en", "ar"]:
        val = cur_values(key, "modelNote")[LI[lang]]
        old = val[-250:]
        new = old + " " + TAILS[butir][lang]
        do(f"{butir}-{key}-note-tail-{lang}", butir, key, "modelNote", f"tail-{lang}", old, new, mode="append")

def apply_head(key, butir):
    for lang in ["id", "en", "ar"]:
        val = cur_values(key, "modelNote")[LI[lang]]
        o_h, n_h = HEADS[butir][lang]
        assert val.startswith(o_h), f"{key} note[{lang}] head tidak cocok"
        do(f"{butir}-{key}-note-head-{lang}", butir, key, "modelNote", f"head-{lang}", o_h, n_h)

def apply_tail_replace110(key, butir):
    markers = {
        "id": "Skema tetap DRAF; bila keputusan ambang SRA",
        "en": "The scheme remains DRAFT; if the SRA-threshold decision",
        "ar": "والمخطط يبقى مسودة؛ وإن قرر قرار عتبة التحليل البلاغي",
    }
    for lang in ["id", "en", "ar"]:
        val = cur_values(key, "modelNote")[LI[lang]]
        i = val.find(markers[lang])
        assert i >= 0, f"{key} note[{lang}]: penanda ekor kondisional tidak ditemukan"
        old = val[i:]
        do(f"{butir}-{key}-note-tail-{lang}", butir, key, "modelNote", f"tail-{lang}", old, TAILS[butir][lang])

# ---------------- A. NAIKKAN ATRIBUSI 99-102 ----------------
print("== A. 99-102 ==")
spec99 = {
    "adiyat":   (99,  "§1.2", 100, "38–41", "btnAdiyat"),
    "takathur": (100, "§1.4", 102, "45–47", "btnTakathur"),
    "asr":      (101, "§1.5", 103, "47–48", "btnAsr"),
    "humazah":  (102, "§1.6", 104, "49–51", "btnHumazah"),
}
for key, (n, sec, q, pages, btn) in spec99.items():
    print(f"-- {key} (butir {n})")
    apply_mapstatus(key, n)
    apply_title(key, n, TITLE_SFX)
    apply_source_full(key, n, src99(n, sec, q, pages))
    apply_status99(key, n)
    apply_tail_append(key, n)
    apply_buttons(key, btn, n, BTN_SFX)
    apply_mn(key, n)

# ---------------- A. 110-111 ----------------
print("== A. 110 alaqAsnawi ==")
apply_mapstatus("alaqAsnawi", 110)
apply_title("alaqAsnawi", 110, TITLE_SFX)
apply_source_tail("alaqAsnawi", 110, {
    "id": ("; skema DRAF", "; skema DRAF; atribusi TERVALIDASI (butir 110)"),
    "en": ("; scheme DRAFT", "; scheme DRAFT; attribution VALIDATED (item 110)"),
    "ar": ("؛ المخطط مسودة", "؛ المخطط مسودة؛ النسبة موثّقة (البند 110)"),
})
apply_head("alaqAsnawi", 110)
apply_tail_replace110("alaqAsnawi", 110)
apply_buttons("alaqAsnawi", "btnAlaqAsnawi", 110, BTN_SFX)
apply_mn("alaqAsnawi", 110)

print("== A. 111 maryamAbdelHaleem ==")
apply_mapstatus("maryamAbdelHaleem", 111)
apply_title("maryamAbdelHaleem", 111, TITLE_SFX)
apply_source_tail("maryamAbdelHaleem", 111, {
    "id": ("; atribusi TERVALIDASI, skema DRAF", "; atribusi TERVALIDASI (butir 111), skema DRAF"),
    "en": ("; attribution VALIDATED, scheme DRAFT", "; attribution VALIDATED (item 111), scheme DRAFT"),
    "ar": ("؛ النسبة موثّقة، والمخطط مسودة", "؛ النسبة موثّقة (البند 111)، والمخطط مسودة"),
})
apply_head("maryamAbdelHaleem", 111)
apply_tail_append("maryamAbdelHaleem", 111)
apply_buttons("maryamAbdelHaleem", "btnMaryamAbdelHaleem", 111, BTN_SFX)
apply_mn("maryamAbdelHaleem", 111)

# ---------------- B. PENYERAGAMAN LENCANA 115-116 ----------------
print("== B. 115 muddaththirCuypers ==")
apply_mapstatus("muddaththirCuypers", 115)
apply_title("muddaththirCuypers", 115, TITLE_SFX)
apply_buttons("muddaththirCuypers", "btnMuddaththirCuypers", 115, BTN_SFX)
apply_mn("muddaththirCuypers", 115)
notes.append("115: source + modelNote muddaththirCuypers TIDAK diubah — keduanya sudah menyatakan "
             "atribusi TERVALIDASI (source: 'atribusi TERVALIDASI, skema DRAF'; modelNote: "
             "'Atribusi TERVALIDASI (PDF StRBS 37 dibaca penuh); skema tetap DRAF'). "
             "CATATAN UNTUK KOORDINATOR (di luar cakupan): ekor modelNote masih berbunyi "
             "'keputusan pengguna atas pertanyaan B-06 ... masih menunggu' — bertentangan dengan "
             "§9A 38 yang sudah memutuskan atribusi TERVALIDASI; perlu putusan terpisah, bukan payload ini.")

print("== B. 116 buruj ==")
apply_mapstatus("buruj", 116)
apply_title("buruj", 116, TITLE_SFX_BURUJ)
apply_source_tail("buruj", 116, {
    "id": ("; status model DRAF", "; status model: atribusi TERVALIDASI; skema DRAF"),
    "en": ("; DRAFT model status", "; model status: attribution VALIDATED; scheme DRAFT"),
    "ar": ("؛ حالة النموذج مسودة", "؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة"),
})
apply_buttons("buruj", "btnBuruj", 116, BTN_SFX_BURUJ)
apply_mn("buruj", 116)
notes.append("116: modelNote buruj TIDAK diubah — sudah menyatakan atribusi TERVALIDASI "
             "('Status pusat 10–11 TIDAK berubah: TERVALIDASI sebagai atribusi Cuypers ...').")

# ---------------- C. KONTINGEN 114 maryamCZ ----------------
print("== C. 114 maryamCZ (persempitan klaim) ==")
do("114-maryamCZ-source-id", 114, "maryamCZ", "source", "id",
   "; atribusi TERVALIDASI untuk yang terbaca itu, skema DRAF",
   "; atribusi DRAF — yang terbaca hanya pratinjau (Pendahuluan + General Outline + General Conclusion); bab analisis belum dibaca; tiga sekuens adopsi Blachère, bukan analisis penulis sendiri; skema DRAF")
do("114-maryamCZ-source-en", 114, "maryamCZ", "source", "en",
   "; attribution VALIDATED for what was read, scheme DRAFT",
   "; attribution DRAFT — only the preview was read (Introduction + General Outline + General Conclusion); the analysis chapters have not been read; the three sequences adopt Blachère, they are not the authors' own analysis; scheme DRAFT")
do("114-maryamCZ-source-ar", 114, "maryamCZ", "source", "ar",
   "؛ النسبة موثّقة لما قُرئ، والمخطط مسودة",
   "؛ النسبة مسودة — المقروء معاينة فقط (المقدمة و«General Outline» و«General Conclusion»)؛ وفصول التحليل لم تُقرأ؛ والتسلسلات الثلاثة اعتماد على بلاشير لا تحليل خاص بالمؤلفين؛ والمخطط مسودة")
do("114-maryamCZ-note-head-id", 114, "maryamCZ", "modelNote", "head-id",
   "Atribusi TERVALIDASI (Pendahuluan + Kesimpulan Umum dibaca langsung); skema tetap DRAF.",
   "Atribusi DRAF — yang terbaca hanya pratinjau (Pendahuluan + General Outline + General Conclusion); bab analisis belum dibaca; sekuens adopsi Blachère; skema tetap DRAF.")
do("114-maryamCZ-note-head-en", 114, "maryamCZ", "modelNote", "head-en",
   "Attribution VALIDATED (the Introduction + General Conclusion read directly); the scheme remains DRAFT.",
   "Attribution DRAFT — only the preview was read (the Introduction + General Outline + General Conclusion); the analysis chapters have not been read; the sequences adopt Blachère; the scheme remains DRAFT.")
do("114-maryamCZ-note-head-ar", 114, "maryamCZ", "modelNote", "head-ar",
   f"النسبة موثّقة {RLM}(المقدمة والخاتمة العامة مقروءتان مباشرة)؛ والمخطط يبقى مسودة.",
   f"النسبة مسودة — المقروء معاينة فقط {RLM}(المقدمة والخاتمة العامة)؛ وفصول التحليل لم تُقرأ؛ والتسلسلات اعتماد على بلاشير؛ والمخطط يبقى مسودة.")
notes.append("114: TIDAK ada perubahan judul/tombol/MODEL_NAMES/mapStatus — tetap (DRAF). "
             "CATATAN ATRIBUSI PENTING di tengah modelNote (keputusan BUKU 2024 mengadopsi Blachère, "
             "bukan Zahniser 2021; bab analisis TIDAK termasuk pratinjau) sudah benar dan TIDAK diubah.")

# ---------------- tulis cermin + ops ----------------
print(f"== TOTAL OPS: {len(ops)} ==")
(OUTDIR / "mirror.html").write_text(mirror, encoding="utf-8")
(OUTDIR / "ops.json").write_text(json.dumps({"ops": ops, "notes": notes}, ensure_ascii=False, indent=1), encoding="utf-8")
print("mirror + ops.json ditulis.")

# ---------------- verifikasi cermin ----------------
print("== VERIFIKASI CERMIN ==")
mirror_path = OUTDIR / "mirror.html"

def extract_scripts(html):
    parts = re.findall(r"<script>(.*?)</script>", html, re.S)
    return parts

for label, html in [("LIVE", LIVE), ("MIRROR", mirror)]:
    parts = extract_scripts(html)
    print(f"  {label}: {len(parts)} blok <script>, total {sum(len(p) for p in parts)} karakter")
    js_path = OUTDIR / f"script-{label.lower()}.js"
    js_path.write_text("\n;\n".join(parts), encoding="utf-8")
    r = subprocess.run(["node", "--check", str(js_path)], capture_output=True, text=True)
    print(f"  node --check {label}: rc={r.returncode} {r.stderr.strip()[:300]}")
    assert r.returncode == 0, f"node --check gagal pada {label}: {r.stderr[:500]}"

def model_facts(html):
    # Per-kunci (bukan eval objek utuh): pelacak kurung naif kehilangan sinkron pada
    # string prosa `nuh` (apostrof/backslash di dalam nilai), jadi verifikasi dilakukan
    # per blok — extract_block memulai scanner segar di tiap kunci dan terbukti benar.
    rm = html.find("var RING_MODELS = {")
    mn0 = html.find("var MODEL_NAMES = {")
    mn1 = html.find("};", mn0)
    keys = re.findall(r'(?<![A-Za-z])(\w+):"', html[mn0:mn1])
    facts = {}
    for k in keys:
        b = extract_block(html, k)
        assert b is not None, f"blok tidak ditemukan: {k}"
        piv = re.search(r'pivotIndex"?\s*:\s*[^\n,\]]+', b)
        pair = re.search(r'pivotPair"?\s*:\s*\[[^\]]*\]', b, re.S)
        piv_txt = piv.group(0).strip() if piv else None
        pair_txt = re.sub(r'\s+', '', pair.group(0)) if pair else None
        # hitung segmen HANYA di dalam span field segments (bukan kata "pair" di prosa)
        seg_m = re.search(r'"?segments"?\s*:\s*\[', b)
        n_seg = 0
        if seg_m:
            depth = 0; instr = None; esc = False; j = seg_m.end() - 1
            while j < len(b):
                c = b[j]
                if instr:
                    if esc: esc = False
                    elif c == "\\": esc = True
                    elif c == instr: instr = None
                else:
                    if c in ('"', "'"): instr = c
                    elif c == "[": depth += 1
                    elif c == "]":
                        depth -= 1
                        if depth == 0: break
                j += 1
            n_seg = len(re.findall(r'["\']?pair["\']?\s*:', b[seg_m.start():j + 1]))
        ms = re.search(r'(?m)^\s*"?mapStatus"?\s*:\s*"(\w+)"', b)
        facts[k] = {
            "pivot": piv_txt,
            "pivotPair": pair_txt,
            "mapStatus": ms.group(1) if ms else None,
            "segments": n_seg,
        }
    return keys, facts

live_keys, live_facts = model_facts(LIVE)
mir_keys, mir_facts = model_facts(mirror)
print(f"  RING_MODELS keys live={len(live_keys)} mirror={len(mir_keys)} (MODEL_NAMES)")
assert live_keys == mir_keys and len(live_keys) == 117
n_val_live = sum(1 for v in live_facts.values() if v["mapStatus"] == "validated")
n_val_mir = sum(1 for v in mir_facts.values() if v["mapStatus"] == "validated")
print(f"  mapStatus validated live={n_val_live} mirror={n_val_mir} (selisih harus +8)")
assert n_val_mir - n_val_live == 8, (n_val_live, n_val_mir)
assert all(live_facts[k]["pivot"] == mir_facts[k]["pivot"] for k in live_keys), "pivotIndex BERUBAH!"
assert all(live_facts[k]["pivotPair"] == mir_facts[k]["pivotPair"] for k in live_keys), "pivotPair BERUBAH!"
print("  pivotIndex + pivotPair: IDENTIK live vs mirror (semua 117 kunci)")
assert all(live_facts[k]["segments"] == mir_facts[k]["segments"] for k in live_keys), "segments BERUBAH!"
print("  segments: IDENTIK live vs mirror (semua 117 kunci)")
for k in ["adiyat", "takathur", "asr", "humazah", "alaqAsnawi", "maryamAbdelHaleem",
          "muddaththirCuypers", "buruj", "maryamCZ"]:
    print(f"  {k}: pivot={mir_facts[k]['pivot']} mapStatus={mir_facts[k]['mapStatus']} segments={mir_facts[k]['segments']}")
    if k != "maryamCZ":
        assert mir_facts[k]["mapStatus"] == "validated", k
    else:
        assert mir_facts[k]["mapStatus"] is None, "maryamCZ tidak boleh punya mapStatus"
hero_live = LIVE.count("<b>117</b>")
hero_mir = mirror.count("<b>117</b>")
print(f"  hero <b>117</b>: {hero_live}x live, {hero_mir}x mirror (tetap)")
assert hero_live == hero_mir >= 1
# RING_FOR_SURAH tidak berubah
def rfs(html):
    i = html.find("RING_FOR_SURAH = {")
    return html[i:html.find("};", i)]
assert rfs(LIVE) == rfs(mirror), "RING_FOR_SURAH berubah!"
print("  RING_FOR_SURAH: IDENTIK")

# diff: baris berubah hanya di wilayah yang diizinkan
live_lines = LIVE.split("\n")
mir_lines = mirror.split("\n")
sm = difflib.SequenceMatcher(a=live_lines, b=mir_lines, autojunk=False)
# wilayah live yang diizinkan (nomor baris 0-based)
allowed = set()
targets = ["adiyat", "takathur", "asr", "humazah", "alaqAsnawi", "maryamAbdelHaleem",
           "muddaththirCuypers", "buruj", "maryamCZ"]
block_ranges = {}
for k in targets:
    b = extract_block(LIVE, k)
    start = LIVE.find(b)
    l0 = LIVE[:start].count("\n")
    l1 = l0 + b.count("\n")
    block_ranges[k] = (l0, l1)
    for ln in range(l0, l1 + 1):
        allowed.add(ln)
    # baris segments: tidak boleh ada baris berubah pada/after segments
    # baris segments: field segments (bukan kata "segments" di dalam modelNote)
    seg_idx = next(i for i, x in enumerate(b.split("\n")) if re.search(r'^\s*"?segments"?\s*:\s*\[', x))
    seg_ln = l0 + seg_idx
    block_ranges[k + ":segments_at"] = (seg_ln, seg_ln)
for m in re.finditer(r'data-i18n="btn(?:Adiyat|Takathur|Asr|Humazah|AlaqAsnawi|MaryamAbdelHaleem|MuddaththirCuypers|Buruj)"', LIVE):
    allowed.add(LIVE[:m.start()].count("\n"))
for m in re.finditer(r'btn(?:Adiyat|Takathur|Asr|Humazah|AlaqAsnawi|MaryamAbdelHaleem|MuddaththirCuypers|Buruj):', LIVE):
    allowed.add(LIVE[:m.start()].count("\n"))
mn_line = LIVE[:LIVE.find("var MODEL_NAMES = {")].count("\n")
allowed.add(mn_line)
n_insert = 0
bad = []
changed_live = set()
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    if tag == "insert":
        n_insert += (j2 - j1)
        continue
    for ln in range(i1, i2):
        changed_live.add(ln)
        if ln not in allowed:
            bad.append((tag, ln, live_lines[ln][:120]))
print(f"  baris live berubah: {len(changed_live)}; baris sisipan (mapStatus): {n_insert}")
assert n_insert == 8, f"sisipan={n_insert} (harus 8 mapStatus)"
assert not bad, f"baris berubah DI LUAR wilayah izin: {bad[:10]}"
# tidak ada baris berubah pada/after segments tiap blok target
for k in targets:
    seg_ln = block_ranges[k + ":segments_at"][0]
    after = [ln for ln in changed_live if block_ranges[k][0] <= ln <= block_ranges[k][1] and ln >= seg_ln]
    assert not after, f"{k}: baris berubah pada/after segments: {after}"
print("  semua baris berubah berada di wilayah izin; TIDAK ADA perubahan pada/after segments (Arab/segmen utuh)")
# hero stat1 (teks 'terbaru') tidak berubah
assert "stat1" in mirror
print("  diff OK.")
summary = {
    "ops_total": len(ops),
    "mapStatus_validated_live": n_val_live,
    "mapStatus_validated_mirror": n_val_mir,
    "ring_keys": len(mir_keys),
    "hero117_mirror": hero_mir,
    "pivot_identical": True,
    "pivotPair_identical": True,
    "segments_identical": True,
    "ring_for_surah_identical": True,
    "node_check_live": True,
    "node_check_mirror": True,
    "changed_live_lines": len(changed_live),
    "inserted_lines": n_insert,
    "notes": notes,
}
(OUTDIR / "verify.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, indent=1))
print("SELESAI — cermin lolos semua uji. Live TIDAK disentuh.")
