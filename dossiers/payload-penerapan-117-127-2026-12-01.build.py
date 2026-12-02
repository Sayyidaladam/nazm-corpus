# -*- coding: utf-8 -*-
"""Builder payload penerapan §9A 117-127 (Gelombang 2 validasi otomatis).
BACA live, TERAPKAN HANYA pada salinan cermin /tmp. TIDAK menyentuh live.
Setiap op: jangkar lama harus tepat 1x sebelum diganti, 0x sesudah; baru 1x.
Op perpanjangan (tail-append / insert): jangkar lama 1x sebelum, string baru 1x
sesudah, jangkar lama tersisa tepat 1x dan hanya sebagai awalan string baru.
Jalankan: python3 ~/workspace/goals/qur-an-corpus-lab/hidden_files/payload-penerapan-117-127-2026-12-01.build.py
Keluaran: payload-penerapan-117-127-2026-12-01.ops.json + .md + .verify.json
di hidden_files/ dan cermin /tmp/payload117-127/mirror.html (live + semua op).
"""
import re, json, pathlib

HOME = pathlib.Path.home()
HF = HOME / "workspace/goals/qur-an-corpus-lab/hidden_files"
LIVE_PATH = HOME / "workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html"
OUTDIR = pathlib.Path("/tmp/payload117-127")
OUTDIR.mkdir(parents=True, exist_ok=True)
LIVE = LIVE_PATH.read_text(encoding="utf-8")
RLM = "\u200f"

ops = []      # dicts: id, butir, model, field, loc, old, new
notes = []

def add(op_id, butir, model, field, loc, old, new):
    ops.append({"id": op_id, "butir": butir, "model": model,
                "field": field, "loc": loc, "old": old, "new": new})

# ---------------- helpers: ekstraksi byte-exact dari live ----------------
def js_str(s, i):
    assert s[i] == '"', s[max(0, i-20):i+20]
    out = []
    i += 1
    while i < len(s):
        c = s[i]
        if c == '\\':
            nxt = s[i+1]
            out.append({'n': '\n', 't': '\t', 'r': '\r', '"': '"',
                        "'": "'", '\\': '\\', '/': '/'}.get(nxt, nxt))
            i += 2
            continue
        if c == '"':
            return ''.join(out), i + 1
        out.append(c)
        i += 1
    raise ValueError("unterminated string")

def extract_block(text, key):
    m = re.search(r'\n      ' + re.escape(key) + r': \{', text)
    assert m, "block not found: " + key
    start = m.start()
    end = text.find('\n      },', start)
    assert end > 0, "block end not found: " + key
    return text[start:end + len('\n      },')]

def field_raw(block, field):
    m = re.search(r'\b' + field + r'\s*:\s*\{', block)
    assert m, field
    start = m.end()
    res = {}
    for lang in ("id", "en", "ar"):
        mm = re.search(r'\b' + lang + r'\s*:\s*"', block[start:])
        assert mm, (field, lang)
        q = start + mm.end() - 1
        val, end = js_str(block, q)
        res[lang] = block[q+1:end-1]  # raw inner content (byte-exact)
    return res

def check_old(op):
    """Validasi jangkar lama terhadap LIVE (sebelum penerapan)."""
    c = LIVE.count(op["old"])
    return c

# ---------------- data live (byte-exact) ----------------
BLK = {k: extract_block(LIVE, k) for k in
       ("qiyamahSRA", "maryamGokkir", "naziat", "muddaththirCuypers",
        "ikhlas", "ikhlasHO")}
TITLE = {k: field_raw(BLK[k], "title") for k in
         ("qiyamahSRA", "maryamGokkir", "naziat")}
SRC = {k: field_raw(BLK[k], "source") for k in ("naziat",)}
NOTE = {k: field_raw(BLK[k], "modelNote") for k in
        ("naziat", "muddaththirCuypers")}
# segmen Arab live ikhlas (byte Tanzil) — untuk blok baru
IKHLAS_AR = re.findall(r'"ar":\s*"([^"]*)",\s*\n\s*"trans"', BLK["ikhlas"])
assert len(IKHLAS_AR) == 5, len(IKHLAS_AR)
LIVE_AR_112 = {
    "1": IKHLAS_AR[0],
    "2": IKHLAS_AR[1],
    "3": IKHLAS_AR[2] + " " + IKHLAS_AR[3],
    "4": IKHLAS_AR[4],
}
# verifikasi Arab live == Tanzil mentah
TANZIL = (HF / "tanzil/quran-uthmani-txt2.txt").read_text(
    encoding="utf-8").splitlines()
def tanzil_verse(surah, ayah):
    for ln in TANZIL:
        p = ln.split("|", 2)
        if len(p) == 3 and int(p[0]) == surah and int(p[1]) == ayah:
            return p[2]
    raise ValueError((surah, ayah))
_t112 = [tanzil_verse(112, a) for a in (1, 2, 3, 4)]
_cut = _t112[0].find("قُلْ")
_t112[0] = _t112[0][_cut:]
for _a, _b in zip(_t112, (LIVE_AR_112["1"], LIVE_AR_112["2"],
                          LIVE_AR_112["3"], LIVE_AR_112["4"])):
    assert _a == _b, ("Tanzil != live ikhlas", repr(_a), repr(_b))
notes.append("Arab live ikhlas 112:1-4 == Tanzil mentah (byte-exact) — "
             "dipakai untuk blok ikhlasCuypers, BUKAN bentuk NFC draf tim.")

# stat1 lama (byte-exact dari live: HTML + 3 kamus)
def js_str_at(pos):
    q = LIVE.find('"', pos)
    val, end = js_str(LIVE, q)
    return val
_stat1_pos = [m.start() for m in re.finditer(r'stat1: "', LIVE)]
assert len(_stat1_pos) == 3, _stat1_pos
STAT1 = {
    "id": js_str_at(_stat1_pos[0]),
    "en": js_str_at(_stat1_pos[1]),
    "ar": js_str_at(_stat1_pos[2]),
}
_m = re.search(r'<span data-i18n="stat1">(.*?)</span>', LIVE, re.S)
STAT1_HTML = _m.group(1)
for _k, _v in STAT1.items():
    assert _v.startswith("model cincin" if _k == "id" else
                         "ring models" if _k == "en" else "نموذجًا"), _k
# kepala lama = sampai penanda putusan 79-84
def _head(txt, marker):
    _i = txt.find(marker)
    assert _i >= 0, marker
    return txt[:_i + len(marker)]
HEAD_OLD = {
    "id": _head(STAT1["id"], "(§9A butir 79–84)."),
    "en": _head(STAT1["en"], "(§9A items 79–84)."),
    "ar": _head(STAT1["ar"], "(§9A البنود 79–84)."),
}
HEAD_OLD_HTML = _head(STAT1_HTML, "(§9A butir 79–84).")
assert HEAD_OLD_HTML == HEAD_OLD["id"], "kepala HTML != kepala kamus ID"
assert all(LIVE.count(h) == (2 if k == "id" else 1)
           for k, h in HEAD_OLD.items()), "hitung kepala stat1"
notes.append("stat1 lama: kepala QS 92/79-84 terkonfirmasi di 4 tempat "
             "(HTML + ID/EN/AR); '85–116' TIDAK ada di stat1 live — "
             "kepala gelombang 1 memang belum pernah diterapkan.")

# ================= BUTIR 117 — qiyamahSRA (penyeragaman lencana) ==============
# Pola §9A 115 (9 op): mapStatus + judul x3 + tombol x4 + MODEL_NAMES.
# source/modelNote SUDAH mencatat atribusi TERVALIDASI — tidak diubah.
add("117-qiyamahSRA-mapstatus", 117, "qiyamahSRA", "mapStatus", "RING_MODELS",
    '      qiyamahSRA: {\n        pivotIndex: [2, 3],',
    '      qiyamahSRA: {\n        mapStatus: "validated",\n        pivotIndex: [2, 3],')
for _lang, _old_suf, _new_suf in (
        ("id", "(DRAF)", "(TERVALIDASI atribusi; skema tetap DRAF)"),
        ("en", "(DRAFT)", "(VALIDATED attribution; scheme stays DRAFT)"),
        ("ar", "(مسودة)", "(موثّقة النسبة؛ المخطط يبقى مسودة)")):
    _old = TITLE["qiyamahSRA"][_lang]
    assert _old.endswith(_old_suf), (_lang, _old[-30:])
    add(f"117-qiyamahSRA-title-{_lang}", 117, "qiyamahSRA", "title", _lang,
        _old, _old[:-len(_old_suf)] + _new_suf)
_Q_BTN = {
    "html": ('data-i18n="btnQiyamahSRA">Al-Qiyamah (75) — Varian SRA '
             'Asnawi 2018 — DRAF</button>'),
    "id": 'btnQiyamahSRA: "Al-Qiyamah (75) — Varian SRA Asnawi 2018 — DRAF"',
    "en": 'btnQiyamahSRA: "Al-Qiyamah (75) — Asnawi 2018 SRA variant — DRAFT"',
    "ar": 'btnQiyamahSRA: "القيامة (75) — صيغة SRA أسناوي 2018 — مسودة"',
}
_Q_BTN_NEW = {
    "html": ('data-i18n="btnQiyamahSRA">Al-Qiyamah (75) — Varian SRA '
             'Asnawi 2018 — (TERVALIDASI atribusi; skema tetap DRAF)</button>'),
    "id": ('btnQiyamahSRA: "Al-Qiyamah (75) — Varian SRA Asnawi 2018 — '
           '(TERVALIDASI atribusi; skema tetap DRAF)"'),
    "en": ('btnQiyamahSRA: "Al-Qiyamah (75) — Asnawi 2018 SRA variant — '
           '(VALIDATED attribution; scheme stays DRAFT)"'),
    "ar": ('btnQiyamahSRA: "القيامة (75) — صيغة SRA أسناوي 2018 — '
           '(موثّقة النسبة؛ المخطط يبقى مسودة)"'),
}
for _loc in ("html", "id", "en", "ar"):
    add(f"117-qiyamahSRA-btn-{_loc}", 117, "qiyamahSRA", "button", _loc,
        _Q_BTN[_loc], _Q_BTN_NEW[_loc])
add("117-qiyamahSRA-modelnames", 117, "qiyamahSRA", "MODEL_NAMES",
    "MODEL_NAMES",
    'qiyamahSRA:"Al-Qiyamah (75) — Varian SRA Asnawi 2018, cermin ABC/C′B′A′ (DRAF)"',
    'qiyamahSRA:"Al-Qiyamah (75) — Varian SRA Asnawi 2018, cermin ABC/C′B′A′ (TERVALIDASI atribusi)"')

# ================= BUTIR 127 — maryamGokkir (penyeragaman lencana) ============
# Pola §9A 115-117 (9 op). source/modelNote SUDAH mencatat atribusi
# TERVALIDASI — tidak diubah. JANGAN klaim PDF itu unggahan penulis.
add("127-maryamGokkir-mapstatus", 127, "maryamGokkir", "mapStatus",
    "RING_MODELS",
    '      maryamGokkir: {\n        pivotIndex: -1,',
    '      maryamGokkir: {\n        mapStatus: "validated",\n        pivotIndex: -1,')
for _lang, _old_suf, _new_suf in (
        ("id", "(DRAF)", "(TERVALIDASI atribusi; skema tetap DRAF)"),
        ("en", "(DRAFT)", "(VALIDATED attribution; scheme stays DRAFT)"),
        ("ar", "(مسودة)", "(موثّقة النسبة؛ المخطط يبقى مسودة)")):
    _old = TITLE["maryamGokkir"][_lang]
    assert _old.endswith(_old_suf), (_lang, _old[-30:])
    # AR: RLM sebelum "(مسودة)" dipertahankan (old dibaca dari live).
    add(f"127-maryamGokkir-title-{_lang}", 127, "maryamGokkir", "title",
        _lang, _old, _old[:-len(_old_suf)] + _new_suf)
_G_BTN = {
    "html": ('data-i18n="btnMaryamGokkir">Maryam (19) — varian Gökkir 2006, '
             'jeda utama 58|59 (DRAF)</button>'),
    "id": 'btnMaryamGokkir: "Maryam (19) — varian Gökkir 2006, jeda utama 58|59 (DRAF)"',
    "en": 'btnMaryamGokkir: "Maryam (19) — Gökkir 2006 variant, main break 58|59 (DRAFT)"',
    "ar": 'btnMaryamGokkir: "مريم (19) — صيغة غوكير 2006، الفاصل الرئيس 58|59 (مسودة)"',
}
_G_BTN_NEW = {
    "html": ('data-i18n="btnMaryamGokkir">Maryam (19) — varian Gökkir 2006, '
             'jeda utama 58|59 (TERVALIDASI atribusi; skema tetap DRAF)</button>'),
    "id": ('btnMaryamGokkir: "Maryam (19) — varian Gökkir 2006, jeda utama '
           '58|59 (TERVALIDASI atribusi; skema tetap DRAF)"'),
    "en": ('btnMaryamGokkir: "Maryam (19) — Gökkir 2006 variant, main break '
           '58|59 (VALIDATED attribution; scheme stays DRAFT)"'),
    "ar": ('btnMaryamGokkir: "مريم (19) — صيغة غوكير 2006، الفاصل الرئيس '
           '58|59 (موثّقة النسبة؛ المخطط يبقى مسودة)"'),
}
for _loc in ("html", "id", "en", "ar"):
    add(f"127-maryamGokkir-btn-{_loc}", 127, "maryamGokkir", "button", _loc,
        _G_BTN[_loc], _G_BTN_NEW[_loc])
add("127-maryamGokkir-modelnames", 127, "maryamGokkir", "MODEL_NAMES",
    "MODEL_NAMES",
    'maryamGokkir:"Maryam (19) — varian Gökkir 2006 (DRAF)"',
    'maryamGokkir:"Maryam (19) — varian Gökkir 2006 (TERVALIDASI atribusi)"')

# ================= BUTIR 119 — ekor modelNote muddaththirCuypers =============
# Teks pengganti lengkap Tim C §3.2. Bukan perubahan status.
_MUD_TAIL = {
    "id": ("Atribusi TERVALIDASI (PDF StRBS 37 dibaca penuh); skema tetap "
           "DRAF — keputusan pengguna atas pertanyaan B-06 (apakah satu "
           "primer cukup untuk TERVALIDASI atribusi) masih menunggu. "
           "Peringatan Sinai (2017) berlaku."),
    "en": ("Attribution VALIDATED (the StRBS 37 PDF read in full); the "
           "scheme remains DRAFT — the user's decision on question B-06 "
           "(whether one primary source suffices for VALIDATED attribution) "
           "is still pending. Sinai's (2017) caution applies."),
    "ar": ("والنسبة موثّقة (ملف StRBS 37 مقروء كاملًا)؛ والمخطط يبقى مسودة — "
           "وقرار المستخدم في السؤال B-06 (هل يكفي مصدر أولي واحد للنسبة "
           "الموثّقة) ما زال معلّقًا. وتحذير سيناي (2017) سارٍ."),
}
_MUD_TAIL_NEW = {
    "id": ("Atribusi TERVALIDASI (PDF StRBS 37 dibaca penuh; §9A 38; "
           "ambang B-06 diputuskan §9A 39, 2026-12-01); skema tetap DRAF. "
           "Peringatan Sinai (2017) berlaku."),
    "en": ("Attribution VALIDATED (the StRBS 37 PDF read in full; §9A 38; "
           "the B-06 threshold decided in §9A 39, 2026-12-01); the scheme "
           "remains DRAFT. Sinai's (2017) caution applies."),
    "ar": ("والنسبة موثّقة (ملف StRBS 37 مقروء كاملًا؛ §9A 38؛ وعتبة السؤال "
           "B-06 حُسمت في §9A 39، 2026-12-01)؛ والمخطط يبقى مسودة. وتحذير "
           "سيناي (2017) سارٍ."),
}
for _lang in ("id", "en", "ar"):
    assert _MUD_TAIL[_lang] in NOTE["muddaththirCuypers"][_lang], _lang
    add(f"119-muddaththirCuypers-note-tail-{_lang}", 119,
        "muddaththirCuypers", "modelNote", "tail-" + _lang,
        _MUD_TAIL[_lang], _MUD_TAIL_NEW[_lang])

# ================= BUTIR 120 — naziat NAIK ATRIBUSI, skema tetap DRAF ========
# Pola §9A 70/81/82 + 110/111 (18 op) + revisi butir kejujuran (1) (3 op)
# = 21 op. Segmen/pivotIndex/Arab TIDAK berubah.
add("120-naziat-mapstatus", 120, "naziat", "mapStatus", "RING_MODELS",
    '      naziat: {\n        pivotIndex: -1,',
    '      naziat: {\n        mapStatus: "validated",\n        pivotIndex: -1,')
for _lang, _old_suf, _new_suf in (
        ("id", "(DRAF)", "(TERVALIDASI atribusi; skema tetap DRAF)"),
        ("en", "(DRAFT)", "(VALIDATED attribution; scheme stays DRAFT)"),
        ("ar", "(مسودة)", "(موثّقة النسبة؛ المخطط يبقى مسودة)")):
    _old = TITLE["naziat"][_lang]
    assert _old.endswith(_old_suf), (_lang, _old[-30:])
    add(f"120-naziat-title-{_lang}", 120, "naziat", "title", _lang,
        _old, _old[:-len(_old_suf)] + _new_suf)
_NAZ_SRC_NEW = {
    "id": ("Hamdi Putra Ahmad, 'Thematic and Structural Unity of Q 79 "
           "(al-Nāziʿāt): An Intratextual and Intertextual Analysis', "
           "QiST: Journal of Quran and Tafseer Studies 4(1) (2025), "
           "hlm. 41–55, DOI 10.23917/qist.v4i1.6698 — dibaca penuh "
           "(906/906 baris) dari situs penerbit (journals2.ums.ac.id); "
           "struktur tripartit Bagian I 1–14 / Bagian II 15–33 / Bagian III "
           "34–46 berimpit persis dengan segmen live A 1–14 / B 15–26 / "
           "B′ 27–33 / A′ 34–46; label 'cermin' dari Heavenly Order "
           "(heavenlyorder.app/surah/79); atribusi TERVALIDASI (butir 120), "
           "skema tetap DRAF."),
    "en": ("Hamdi Putra Ahmad, 'Thematic and Structural Unity of Q 79 "
           "(al-Nāziʿāt): An Intratextual and Intertextual Analysis', "
           "QiST: Journal of Quran and Tafseer Studies 4(1) (2025), "
           "pp. 41–55, DOI 10.23917/qist.v4i1.6698 — read in full "
           "(906/906 lines) from the publisher's site (journals2.ums.ac.id); "
           "the tripartite structure Part I 1–14 / Part II 15–33 / Part III "
           "34–46 coincides exactly with the live segments A 1–14 / B 15–26 / "
           "B′ 27–33 / A′ 34–46; the 'mirror' label from Heavenly Order "
           "(heavenlyorder.app/surah/79); attribution VALIDATED (item 120), "
           "scheme remains DRAFT."),
    "ar": ("حمدي بوترا أحمد، «Thematic and Structural Unity of Q 79 "
           "(al-Nāziʿāt): An Intratextual and Intertextual Analysis»، "
           "‏QiST: Journal of Quran and Tafseer Studies ‏4(1) (2025)، "
           "ص 41–55، ‏DOI ‏10.23917/qist.v4i1.6698 — مقروء كاملًا "
           "(906/906 سطور) من موقع الناشر (‏journals2.ums.ac.id‏)؛ والبنية "
           "الثلاثية الجزء I ‏1–14 / الجزء II ‏15–33 / الجزء III ‏34–46 "
           "تطابق تمامًا مقاطع النموذج الحي A ‏1–14 / B ‏15–26 / B′ ‏27–33 / "
           "A′ ‏34–46؛ وتسمية «المرآة» من Heavenly Order "
           "(‏heavenlyorder.app/surah/79‏)؛ والنسبة موثّقة (البند 120)، "
           "والمخطط يبقى مسودة."),
}
for _lang in ("id", "en", "ar"):
    add(f"120-naziat-source-{_lang}", 120, "naziat", "source", _lang,
        SRC["naziat"][_lang], _NAZ_SRC_NEW[_lang])
# --- modelNote: kepala (pola 110/111) ---
_NAZ_HEAD = {
    "id": ("MASUK PROTOTIPE sebagai DRAF — dengan CATATAN BENTUK:",
           "MASUK PROTOTIPE sebagai DRAF — ATRIBUSI TERVALIDASI 2026-12-01 "
           "(butir 120); dengan CATATAN BENTUK:"),
    "en": ("ENTERED INTO THE PROTOTYPE as DRAFT — with a NOTE ON FORM:",
           "ENTERED INTO THE PROTOTYPE as DRAFT — ATTRIBUTION VALIDATED "
           "2026-12-01 (item 120); with a NOTE ON FORM:"),
    "ar": ("أُدخل النموذج في النموذج الأولي بصفة مسودة — مع ملاحظة على الشكل:",
           "أُدخل النموذج في النموذج الأولي بصفة مسودة — والنسبة موثّقة "
           "2026-12-01 (البند 120)؛ مع ملاحظة على الشكل:"),
}
for _lang in ("id", "en", "ar"):
    _o, _n = _NAZ_HEAD[_lang]
    assert NOTE["naziat"][_lang].startswith(_o), _lang
    add(f"120-naziat-note-head-{_lang}", 120, "naziat", "modelNote",
        "head-" + _lang, _o, _n)
# --- modelNote: revisi butir kejujuran (1) — diekstrak dari live (RLM!) ---
def _point1(note):
    _i = note.find("(1) ")
    _j = note.find(" (2) ", _i)
    assert _i >= 0 and _j > _i, note[:100]
    return note[_i:_j]
_NAZ_P1_NEW = {
    "id": ("(1) Atribusi kini TERVALIDASI dari primer QiST 2025 (butir 120); "
           "Heavenly Order (analisis penulis sendiri, sumber populer K4) "
           "tetap menjadi sumber label 'cermin' saja, bukan saksi atribusi."),
    "en": ("(1) Attribution is now VALIDATED from the QiST 2025 primary "
           "source (item 120); Heavenly Order (the author's own analysis, "
           "a popular K4 source) remains only the source of the 'mirror' "
           "label, not an attribution witness."),
    "ar": ("(1) النسبة الآن موثّقة من المصدر الأولي QiST 2025 (البند 120)؛ "
           "وHeavenly Order (تحليل المؤلف نفسه، مصدر شعبي K4) يبقى مصدر "
           "تسمية «المرآة» فقط، لا شاهد نسبة."),
}
_NAZ_P1_TAIL = {
    "id": "menurutnya adalah 79:40–41. CATATAN KEJUJURAN: ",
    "en": "its 'verse at the heart of the surah' is 79:40–41. HONESTY NOTES: ",
    "ar": "عنده 79:40–41. ملاحظات الأمانة: ",
}
for _lang in ("id", "en", "ar"):
    _o = _NAZ_P1_TAIL[_lang] + _point1(NOTE["naziat"][_lang])
    add(f"120-naziat-note-point1-{_lang}", 120, "naziat", "modelNote",
        "point1-" + _lang, _o, _NAZ_P1_TAIL[_lang] + _NAZ_P1_NEW[_lang])
# --- modelNote: ekor (tail-append; jangkar = butir (5) sampai akhir) ---
def _tail5(note):
    _i = note.find("(5) ")
    assert _i >= 0
    return note[_i:]
_NAZ_TAIL_NEW = {
    "id": (" ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 "
           "(butir 120): Hamdi Putra Ahmad, QiST 4(1) (2025), hlm. 41–55, "
           "DOI 10.23917/qist.v4i1.6698, dibaca penuh (906/906 baris) dari "
           "situs penerbit — struktur tripartit Bagian I 1–14 / Bagian II "
           "15–33 / Bagian III 34–46 berimpit persis dengan segmen live "
           "A 1–14 / B 15–26 / B′ 27–33 / A′ 34–46, beserta kaitan "
           "intratekstual antar-bagian (pengulangan leksem al-kubrā 20/34, "
           "ṭaghā 17/37, yasʿā/saʿā 22/35, arā/yarā 20/36; 'argumentative "
           "bracketing' awal–akhir surah; pembelaan ay. 33 sebagai bagian "
           "integral melawan klaim interpolasi Neuwirth); artikel itu "
           "membingkai struktur sebagai kesatuan tripartit, bukan sebagai "
           "cermin eksplisit — label cermin tetap bacaan Heavenly Order; "
           "saksi kedua (Alharthi 2019) belum terbaca; skema tetap DRAF. "
           "TERVALIDASI di sini berarti atribusi terverifikasi dari bukti "
           "primer, bukan kebenaran skema."),
    "en": (" ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 "
           "(item 120): Hamdi Putra Ahmad, QiST 4(1) (2025), pp. 41–55, "
           "DOI 10.23917/qist.v4i1.6698, read in full (906/906 lines) from "
           "the publisher's site — the tripartite structure Part I 1–14 / "
           "Part II 15–33 / Part III 34–46 coincides exactly with the live "
           "segments A 1–14 / B 15–26 / B′ 27–33 / A′ 34–46, together with "
           "the intratextual links between parts documented in the article "
           "(the repeated lexemes al-kubrā 20/34, ṭaghā 17/37, yasʿā/saʿā "
           "22/35, arā/yarā 20/36; the 'argumentative bracketing' of the "
           "surah's opening and close; the defence of v. 33 as an integral "
           "part against Neuwirth's interpolation claim); the article "
           "frames the structure as a tripartite unity, not as an explicit "
           "mirror — the mirror label remains a Heavenly Order reading; "
           "the second witness (Alharthi 2019) has not been read; the "
           "scheme stays DRAFT. VALIDATED here means attribution verified "
           "from primary evidence, not the truth of the scheme."),
    "ar": (" رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 120): "
           "حمدي بوترا أحمد، ‏QiST ‏4(1) (2025)، ص 41–55، ‏DOI "
           "‏10.23917/qist.v4i1.6698، مقروء كاملًا (906/906 سطور) من موقع "
           "الناشر — البنية الثلاثية الجزء I ‏1–14 / الجزء II ‏15–33 / "
           "الجزء III ‏34–46 تطابق تمامًا مقاطع النموذج الحي A ‏1–14 / B "
           "‏15–26 / B′ ‏27–33 / A′ ‏34–46، مع الروابط النصية بين الأجزاء "
           "الموثقة في المقال (تكرار مفردات الكبرى 20/34، طغى 17/37، "
           "يسعى/سعى 22/35، أرى/يرى 20/36؛ والتأطير الجدلي لبداية السورة "
           "وخاتمتها؛ والدفاع عن الآية 33 كجزء أصيل ضد دعوى الإدراج عند "
           "نويفيرت)؛ والمقال يؤطر البنية بوصفها وحدة ثلاثية، لا مرآة "
           "صريحة — وتسمية المرآة تبقى قراءة Heavenly Order؛ والشاهد "
           "الثاني (الحارثي 2019) لم يُقرأ بعد؛ والمخطط يبقى مسودة. "
           "و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط."),
}
for _lang in ("id", "en", "ar"):
    _o = _tail5(NOTE["naziat"][_lang])
    add(f"120-naziat-note-tail-{_lang}", 120, "naziat", "modelNote",
        "tail-" + _lang, _o, _o + _NAZ_TAIL_NEW[_lang])
# --- tombol + MODEL_NAMES ---
_N_BTN = {
    "html": ('data-i18n="btnNaziat">An-Nazi\'at (79) — cermin, tanpa poros '
             '(DRAF)</button>'),
    "id": 'btnNaziat: "An-Nazi\'at (79) — cermin, tanpa poros (DRAF)"',
    "en": 'btnNaziat: "An-Nazi\'at (79) — mirror, no pivot (DRAFT)"',
    "ar": 'btnNaziat: "النازعات (79) — مرآة، بلا محور (مسودة)"',
}
_N_BTN_NEW = {
    "html": ('data-i18n="btnNaziat">An-Nazi\'at (79) — cermin, tanpa poros '
             '(TERVALIDASI atribusi; skema tetap DRAF)</button>'),
    "id": ('btnNaziat: "An-Nazi\'at (79) — cermin, tanpa poros '
           '(TERVALIDASI atribusi; skema tetap DRAF)"'),
    "en": ('btnNaziat: "An-Nazi\'at (79) — mirror, no pivot (VALIDATED '
           'attribution; scheme stays DRAFT)"'),
    "ar": ('btnNaziat: "النازعات (79) — مرآة، بلا محور (موثّقة النسبة؛ '
           'المخطط يبقى مسودة)"'),
}
for _loc in ("html", "id", "en", "ar"):
    add(f"120-naziat-btn-{_loc}", 120, "naziat", "button", _loc,
        _N_BTN[_loc], _N_BTN_NEW[_loc])
add("120-naziat-modelnames", 120, "naziat", "MODEL_NAMES", "MODEL_NAMES",
    'naziat:"An-Nazi\'at (79) — cermin Heavenly Order (DRAF)"',
    'naziat:"An-Nazi\'at (79) — cermin Heavenly Order (TERVALIDASI atribusi)"')

# ================= BUTIR 123 — model baru ikhlasCuypers (QS 112, DRAF) ========
# Spesifikasi Tim B §D3, dengan KOREKSI hasil cek implementasi (wajib):
#  (a) Arab dipakai bentuk byte Tanzil (dari segmen live ikhlas), BUKAN
#      bentuk NFC draf tim (beda urutan shadda/fatha — terverifikasi).
#  (b) ID 112:3 'tiada' -> 'tidak' (Kemenag 2019 daring, bimasislam);
#      ID 112:4 'seorang pun' -> 'sesuatu pun' (Kemenag 2019 daring).
#      EN 112:3/112:4 cocok Saheeh persis. Penanda DRAF diperbarui:
#      dicek ke daring, cek cetakan masih menunggu.
#  (c) Butir (7) ditambahkan ke modelNote (3 bahasa): terjemahan AR draf tim.
# Model DITAMBAHKAN (hero 117->118); RING_FOR_SURAH[112] tetap 'ikhlas';
# ikhlas/ikhlasHO TIDAK diubah.
def _jsq(v):
    assert '"' not in v and '\\' not in v, repr(v[:80])
    return v

_IC_TITLE = {
    "id": ("Struktur PARALEL — Al-Ikhlas (QS 112), Cuypers 2004: dua segmen "
           "bimember paralel sinonimik yang antithetis (1–2 // 3–4), "
           "BUKAN cincin (DRAF)"),
    "en": ("PARALLEL structure — Al-Ikhlas (QS 112), Cuypers 2004: two "
           "synonymous bimember parallel segments, antithetical to each "
           "other (1–2 // 3–4), NOT a ring (DRAFT)"),
    "ar": ("بنية متوازية — الإخلاص (112)، كويبرس 2004: مقطعان ثنائيا الأعضاء "
           "متوازيان مترادفان متضادان (1–2 // 3–4)، ليست حلقة (مسودة)"),
}
_IC_SRC = {
    "id": ("Michel Cuypers, « Une lecture rhétorique et intertextuelle de la "
           "sourate al-Ikhlāṣ », MIDEO 25–26 (2004), hlm. 141–175, §2 "
           "« La rhétorique interne de la sourate al-Ikhlāṣ », dibaca penuh "
           "(2186/2186 baris) dari salinan gratis almuslih.org "
           "(https://almuslih.org/wp-content/uploads/2024/10/Cuypers-M-Une-lecture-rhetorique-et-intertextuelle-.pdf). "
           "Catatan provenance: salinan dihosting situs pihak ketiga, bukan "
           "situs penerbit (Peeters/IDEO) atau unggahan penulis yang "
           "terverifikasi; status hak ciptanya tidak dapat dipastikan — ILL "
           "butir 11 tetap berlaku untuk salinan terverifikasi penerbit. "
           "Model DRAF (putusan baru yang diajukan)."),
    "en": ("Michel Cuypers, 'Une lecture rhétorique et intertextuelle de la "
           "sourate al-Ikhlāṣ', MIDEO 25–26 (2004), pp. 141–175, §2 "
           "'La rhétorique interne de la sourate al-Ikhlāṣ', read in full "
           "(2186/2186 lines) from the free copy on almuslih.org "
           "(https://almuslih.org/wp-content/uploads/2024/10/Cuypers-M-Une-lecture-rhetorique-et-intertextuelle-.pdf). "
           "Provenance note: the copy is hosted by a third-party site, not "
           "the publisher (Peeters/IDEO) or a verified author upload; its "
           "copyright status cannot be confirmed — ILL item 11 still stands "
           "for a publisher-verified copy. DRAFT model (new decision proposed)."),
    "ar": ("ميشيل كويبرس، «قراءة بلاغية وتناصّية لسورة الإخلاص»، MIDEO "
           "‏25–26 (2004)، ص 141–175، §2 «البلاغة الداخلية لسورة الإخلاص»، "
           "مقروء كاملًا (2186/2186 سطرًا) من نسخة مجانية على almuslih.org "
           "(‏https://almuslih.org/wp-content/uploads/2024/10/Cuypers-M-Une-lecture-rhetorique-et-intertextuelle-.pdf‏). "
           "ملاحظة المصدر: النسخة مستضافة على موقع طرف ثالث، لا موقع الناشر "
           "(Peeters/IDEO) ولا رفع موثّق للمؤلف؛ ولا يمكن التأكد من وضع حقوق "
           "نشرها — ويبقى بند الإعارة بين المكتبات 11 ساريًا لنسخة موثّقة من "
           "الناشر. نموذج مسودة (قرار جديد مقترح)."),
}
_IC_NOTE = {
    "id": ("MODEL PARALEL QS 112 (Cuypers 2004) — DRAF. Dua segmen bimember "
           "paralel sinonimik yang antithetis: segmen pertama (1–2) berkata "
           "secara POSITIF apa Allah itu — Allah (diulang di kedua anggota) "
           "adalah Esa dan al-ṣamad; segmen kedua (3–4) berkata secara "
           "NEGATIF apa yang bukan Allah — bukan pemberi anak, bukan yang "
           "diperanakkan, bukan tandingan siapa pun. BUKAN cincin: Cuypers "
           "secara eksplisit menolak pembacaan kiasme ('nous ne la "
           "retiendrons pas') dan menilai hipotesis kiasmenya sendiri "
           "'peu sûre, à la fois sémantiquement, et rhétoriquement'. "
           "CATATAN KEJUJURAN: (1) Korespondensi yang dinyatakan eksplisit "
           "oleh Cuypers adalah anggota ekstrem 1↔4 (keduanya berakhiran "
           "aḥad; keduanya memakai pronomina orang ketiga huwa/la-hu dengan "
           "Allah sebagai rujukan) — 'bouclent à merveille l'ensemble des "
           "quatre membres' — serta paralelisme sinonimik di dalam tiap "
           "distikh (1//2 dan 3//4); pemasangan posisional A↔A′ (1↔3) / "
           "B↔B′ (2↔4) adalah figur paralelisme antithetis itu sendiri, "
           "bukan pasangan yang dirinci satu per satu oleh Cuypers "
           "(preseden pencatatan: model 'nas'). (2) Makna al-ṣamad menurut "
           "Cuypers dekat/melengkapi 'Un' (kebanyakan penerjemah: "
           "'l'Éternel'); usulannya 'le Rocher' (Batu Karang) adalah "
           "tesisnya sendiri dan TIDAK diadopsi lab — terjemahan ID segmen "
           "mengikuti Kemenag. (3) Rima tunggal -ad mengharmoniskan keempat "
           "anggota. (4) Model ini tidak menggantikan model cincin 'ikhlas' "
           "(Varian 2, poros 3a) dan 'ikhlasHO' (Varian 1, pasangan pusat "
           "3a↔3b) — keduanya tetap DRAF (§9A 108–109). (5) Lapisan "
           "antar-surah dalam artikel yang sama — pasangan 111//112 "
           "(paronomasia masad↔ṣamad), sekuensi 105–112, kaitan 112↔113–114 "
           "— bukan bagian model intra-surah ini. (6) Salinan artikel dari "
           "almuslih.org (pihak ketiga, provenance tidak terverifikasi); "
           "ILL butir 11 tetap berlaku. (7) Terjemahan AR model ini (judul, "
           "sumber, catatan, tema) adalah draf tim, belum ditinjau penutur asli."),
    "en": ("PARALLEL MODEL of QS 112 (Cuypers 2004) — DRAFT. Two synonymous "
           "bimember parallel segments, antithetical to each other: the "
           "first segment (1–2) says in the POSITIVE what God is — Allah "
           "(repeated in both members) is One and al-ṣamad; the second "
           "segment (3–4) says in the NEGATIVE what God is not — neither "
           "begetter, nor begotten, nor equal of anyone. NOT a ring: "
           "Cuypers explicitly rejects the chiastic reading ('nous ne la "
           "retiendrons pas') and judges his own earlier chiasm hypothesis "
           "'peu sûre, à la fois sémantiquement, et rhétoriquement'. "
           "HONESTY NOTES: (1) The correspondences Cuypers states explicitly "
           "are the extreme members 1↔4 (both ending in aḥad; both using "
           "the third-person pronoun huwa/la-hu with God as referent) — "
           "'bouclent à merveille l'ensemble des quatre membres' — and the "
           "synonymous parallelism inside each distich (1//2 and 3//4); the "
           "positional pairing A↔A′ (1↔3) / B↔B′ (2↔4) is the antithetical "
           "parallelism figure itself, not pairings spelled out one by one "
           "by Cuypers (precedent: the 'nas' model). (2) For Cuypers the "
           "sense of al-ṣamad is close/complementary to 'One' (most "
           "translators: 'the Eternal'); his proposal 'le Rocher' (the Rock) "
           "is his own thesis and is NOT adopted by the lab — the "
           "Indonesian segment rendering follows Kemenag. (3) The single "
           "-ad rhyme harmonises the four members. (4) This model does not "
           "replace the ring models 'ikhlas' (Variant 2, pivot 3a) and "
           "'ikhlasHO' (Variant 1, centre pair 3a↔3b) — both stay DRAFT "
           "(§9A 108–109). (5) The inter-surah layers in the same article — "
           "the 111//112 pair (masad↔ṣamad paronomasia), the 105–112 "
           "sequence, the 112↔113–114 link — are not part of this "
           "intra-surah model. (6) Article copy from almuslih.org (third "
           "party, unverified provenance); ILL item 11 still stands. (7) "
           "The Arabic rendering of this model (title, source, note, "
           "themes) is a team draft, not yet reviewed by a native speaker."),
    "ar": ("نموذج متوازٍ لسورة 112 (كويبرس 2004) — مسودة. مقطعان ثنائيا "
           "الأعضاء متوازيان مترادفان متضادان: المقطع الأول (1–2) يقول "
           "إيجابًا ما الله عليه — الله (مكرر في العضوين) أحد والصمد؛ "
           "والمقطع الثاني (3–4) يقول سلبًا ما ليس الله عليه — لا والد ولا "
           "مولود ولا كفؤ لأحد. وليست حلقة: كويبرس يرفض صراحة القراءة "
           "التقابلية («nous ne la retiendrons pas») ويحكم على فرضيته "
           "التقابلية السابقة بأنها «peu sûre» دلاليًا وبلاغيًا. وملاحظات "
           "الصدق: (1) المقابلات التي يذكرها كويبرس صراحة هي العضوان "
           "الطرفان 1↔4 (كلاهما ينتهي بـ«أحد»؛ وكلاهما يستعمل ضمير الغائب "
           "هو/له والمرجع الله) — «bouclent à merveille l'ensemble des "
           "quatre membres» — والتوازي الترادفي داخل كل بيت (1//2 و3//4)؛ "
           "أما المقابلة الموضعية A↔A′ ‏(1↔3) / B↔B′ ‏(2↔4) فهي صورة "
           "التوازي المتضاد نفسها، لا مقابلات فصّلها كويبرس واحدًا واحدًا "
           "(سابقة التدوين: نموذج «الناس»). (2) معنى الصمد عند كويبرس "
           "قريب/مكمّل لـ«أحد» (وأغلب المترجمين: «الأزلي»)؛ واقتراحه "
           "«الصخرة» أطروحته الخاصة ولا يتبناه المختبر — والترجمة "
           "الإندونيسية للمقاطع تتبع Kemenag. (3) القافية الوحيدة -ad "
           "تنسّق الأعضاء الأربعة. (4) هذا النموذج لا يحل محل نموذجي "
           "الحلقة «ikhlas» (الصيغة 2، المحور 3أ) و«ikhlasHO» (الصيغة 1، "
           "زوج المركز 3أ↔3ب) — وكلاهما يبقى مسودة (§9A ‏108–109). (5) "
           "طبقات ما بين السور في المقال نفسه — زوج 111//112 (جناس "
           "مسد↔صمد)، وتسلسل 105–112، وصلة 112↔113–114 — ليست جزءًا من "
           "هذا النموذج داخل السورة. (6) نسخة المقال من almuslih.org (طرف "
           "ثالث، مصدر غير موثّق)؛ ويبقى بند الإعارة 11 ساريًا. (7) "
           "الترجمة العربية لهذا النموذج (العنوان والمصدر والملاحظة "
           "والموضوعات) مسودة الفريق، ولم يراجعها متحدث أصلي بعد."),
}
_IC_SEG = [
    {"pair": "A", "lab": "A", "ref": "112:1", "mirror": 2,
     "theme": {"id": "Segmen pertama, anggota 1: Allah Maha Esa — aḥad",
               "en": "First segment, member 1: Allah is Uniquely One — aḥad",
               "ar": "المقطع الأول، العضو 1: الله أحد متفرد"},
     "trans": {"id": "'Katakanlah: Dialah Allah, Yang Maha Esa' (112:1).",
               "en": "'Say: He is Allah, [who is] One' (112:1).",
               "ar": ""},
     "note": {"id": ("Anggota ekstrem pertama; berbingkai dengan ay. 4 "
                     "(aḥad…aḥad; huwa/la-hu) — 'bouclent à merveille "
                     "l'ensemble des quatre membres' (Cuypers). Di dalam "
                     "segmen 1–2, anggota ini paralel sinonimik dengan ay. 2."),
              "en": ("First extreme member; framed with v. 4 (aḥad…aḥad; "
                     "huwa/la-hu) — 'bouclent à merveille l'ensemble des "
                     "quatre membres' (Cuypers). Inside segment 1–2, this "
                     "member is synonymously parallel with v. 2."),
              "ar": ("العضو الطرف الأول؛ يُؤطَّر مع الآية 4 (أحد…أحد؛ هو/له) — "
                     "«bouclent à merveille l'ensemble des quatre membres» "
                     "(كويبرس). وداخل المقطع 1–2، هذا العضو متوازٍ ترادفيًا "
                     "مع الآية 2.")}},
    {"pair": "B", "lab": "B", "ref": "112:2", "mirror": 3,
     "theme": {"id": "Segmen pertama, anggota 2: Allah tempat bergantung — al-ṣamad",
               "en": "First segment, member 2: Allah, the One upon whom all depend — al-ṣamad",
               "ar": "المقطع الأول، العضو 2: الله الصمد الذي يُقصد في الحوائج"},
     "trans": {"id": "'Allah adalah Tuhan yang bergantung kepada-Nya segala sesuatu' (112:2).",
               "en": "'Allah, the Eternal Refuge' (112:2).",
               "ar": ""},
     "note": {"id": ("Paralel sinonimik dengan ay. 1: Allah (diulang di kedua "
                     "anggota) adalah Esa dan al-ṣamad; makna ṣamad menurut "
                     "Cuypers dekat/melengkapi 'Un' (kebanyakan penerjemah: "
                     "'l'Éternel'); usulan 'le Rocher' adalah tesis Cuypers "
                     "sendiri dan tidak diadopsi lab."),
              "en": ("Synonymously parallel with v. 1: Allah (repeated in "
                     "both members) is One and al-ṣamad; for Cuypers the "
                     "sense of ṣamad is close/complementary to 'One' (most "
                     "translators: 'the Eternal'); the 'le Rocher' proposal "
                     "is Cuypers' own thesis and is not adopted by the lab."),
              "ar": ("متوازٍ ترادفيًا مع الآية 1: الله (مكرر في العضوين) أحد "
                     "والصمد؛ ومعنى الصمد عند كويبرس قريب/مكمّل لـ«أحد» "
                     "(وأغلب المترجمين: «الأزلي»)؛ واقتراح «الصخرة» أطروحة "
                     "كويبرس الخاصة ولا يتبناها المختبر.")}},
    {"pair": "A", "lab": "A′", "ref": "112:3", "mirror": 0,
     "theme": {"id": "Segmen kedua, anggota 1: tidak beranak dan tidak diperanakkan",
               "en": "Second segment, member 1: He neither begets nor is begotten",
               "ar": "المقطع الثاني، العضو 1: لم يلد ولم يولد"},
     "trans": {"id": ("'Dia tidak beranak dan tidak pula diperanakkan' "
                     "(112:3). [DRAF — dicek ke Kemenag 2019 daring; 'tiada' "
                     "draf tim dikoreksi ke 'tidak'; cek cetakan masih menunggu.]"),
               "en": ("'He neither begets nor is born' (112:3). [DRAFT — "
                     "checked against Saheeh; final print check pending.]"),
               "ar": ""},
     "note": {"id": ("Segmen kedua berkata secara negatif apa yang bukan "
                     "Allah: bukan pemberi anak (bapa), bukan yang "
                     "diperanakkan (anak). Paralel sinonimik dengan ay. 4 di "
                     "dalam segmen 3–4; berpasangan posisional (antithetis) "
                     "dengan ay. 1."),
              "en": ("The second segment says in the negative what God is "
                     "not: neither begetter (father) nor begotten (son). "
                     "Synonymously parallel with v. 4 inside segment 3–4; "
                     "positionally (antithetically) paired with v. 1."),
              "ar": ("المقطع الثاني يقول سلبًا ما ليس الله عليه: لا والد (أب) "
                     "ولا مولود (ابن). متوازٍ ترادفيًا مع الآية 4 داخل "
                     "المقطع 3–4؛ ومقترن موضعيًا (تضاديًا) مع الآية 1.")}},
    {"pair": "B", "lab": "B′", "ref": "112:4", "mirror": 1,
     "theme": {"id": "Segmen kedua, anggota 2: tidak ada yang setara — kufuwan aḥad",
               "en": "Second segment, member 2: none equal to Him — kufuwan aḥad",
               "ar": "المقطع الثاني، العضو 2: لا كفؤ له — أحد"},
     "trans": {"id": ("'Dan tidak ada sesuatu pun yang setara dengan Dia' "
                     "(112:4). [DRAF — dicek ke Kemenag 2019 daring; "
                     "'seorang pun' draf tim dikoreksi ke 'sesuatu pun'; cek "
                     "cetakan masih menunggu.]"),
               "en": ("'Nor is there to Him any equivalent' (112:4). [DRAFT "
                     "— checked against Saheeh; final print check pending.]"),
               "ar": ""},
     "note": {"id": ("Penutup negatif: bukan tandingan siapa pun. Anggota "
                     "ekstrem kedua yang membingkai keseluruhan bersama ay. 1 "
                     "(aḥad…aḥad; huwa/la-hu). Berpasangan posisional "
                     "(antithetis) dengan ay. 2."),
              "en": ("Negative close: equal of no one. Second extreme "
                     "member, framing the whole together with v. 1 "
                     "(aḥad…aḥad; huwa/la-hu). Positionally (antithetically) "
                     "paired with v. 2."),
              "ar": ("خاتمة سلبية: لا كفؤ لأحد. العضو الطرف الثاني، يؤطر "
                     "الكل مع الآية 1 (أحد…أحد؛ هو/له). ومقترن موضعيًا "
                     "(تضاديًا) مع الآية 2.")}},
]

# --- rakit blok ikhlasCuypers (format blok ikhlas live) ---
def _obj3(d, ind):
    _sp = " " * ind
    return ("{\n" + _sp + '  "id": "' + _jsq(d["id"]) + '",\n' +
            _sp + '  "en": "' + _jsq(d["en"]) + '",\n' +
            _sp + '  "ar": "' + _jsq(d["ar"]) + '"\n' + _sp + "}")
_seg_txt = []
for _sg in _IC_SEG:
    _ar = LIVE_AR_112[_sg["ref"].split(":")[1]]  # byte Tanzil
    _seg_txt.append(
        '          {\n'
        '            "pair": "' + _sg["pair"] + '",\n'
        '            "lab": "' + _sg["lab"] + '",\n'
        '            "ref": "' + _sg["ref"] + '",\n'
        '            "mirror": ' + str(_sg["mirror"]) + ',\n'
        '            "theme": ' + _obj3(_sg["theme"], 14) + ',\n'
        '            "ar": "' + _ar + '",\n'
        '            "trans": ' + _obj3(_sg["trans"], 14) + ',\n'
        '            "note": ' + _obj3(_sg["note"], 14) + '\n'
        '          }')
_IC_BLOCK = (
    '      ikhlasCuypers: {\n'
    '        "mapStatus": "draft",\n'
    '        "pivotIndex": -1,\n'
    '        "title": ' + _obj3(_IC_TITLE, 10) + ',\n'
    '        "source": ' + _obj3(_IC_SRC, 10) + ',\n'
    '        "modelNote": ' + _obj3(_IC_NOTE, 10) + ',\n'
    '        "segments": [\n' + ',\n'.join(_seg_txt) + '\n'
    '        ]\n'
    '      },')
# jangkar sisip: ekor blok ikhlasHO (unik) + awal falaq
_tail = BLK["ikhlasHO"][-400:]
assert LIVE.count(_tail) == 1, "ekor ikhlasHO tidak unik"
_IC_ANCHOR_OLD = _tail + "\n      falaq: {"
_IC_ANCHOR_NEW = _tail + "\n" + _IC_BLOCK + "\n      falaq: {"
add("123-ikhlasCuypers-insert", 123, "ikhlasCuypers", "RING_MODELS",
    "RING_MODELS", _IC_ANCHOR_OLD, _IC_ANCHOR_NEW)
_IC_BTN_HTML_OLD = ('data-i18n="btnIkhlasHO">Al-Ikhlas (112) — Varian 1 '
                    '(Heavenly Order) — DRAF</button>')
_IC_BTN_HTML_NEW = (_IC_BTN_HTML_OLD + '\n          <button type="button" '
                     'data-model="ikhlasCuypers" aria-pressed="false" '
                     'data-i18n="btnIkhlasCuypers">Al-Ikhlas (112) — Varian '
                     'Cuypers 2004, paralel 1–2 // 3–4, BUKAN cincin '
                     '(DRAF)</button>')
add("123-ikhlasCuypers-btn-html", 123, "ikhlasCuypers", "button", "html",
    _IC_BTN_HTML_OLD, _IC_BTN_HTML_NEW)
_IC_BTN_DICT = {
    "id": ('btnIkhlasHO: "Al-Ikhlas (112) — Varian 1 (Heavenly Order) — DRAF"',
           'btnIkhlasCuypers: "Al-Ikhlas (112) — Varian Cuypers 2004, paralel '
           '1–2 // 3–4, BUKAN cincin (DRAF)"'),
    "en": ('btnIkhlasHO: "Al-Ikhlas (112) — Variant 1 (Heavenly Order) — DRAFT"',
           'btnIkhlasCuypers: "Al-Ikhlas (112) — Cuypers 2004 variant, parallel '
           '1–2 // 3–4, NOT a ring (DRAFT)"'),
    "ar": ('btnIkhlasHO: "الإخلاص (112) — الصيغة 1 (Heavenly Order) — مسودة"',
           'btnIkhlasCuypers: "الإخلاص (112) — صيغة كويبرس 2004، متوازية '
           '1–2 // 3–4، ليست حلقة (مسودة)"'),
}
for _lang in ("id", "en", "ar"):
    _o, _n = _IC_BTN_DICT[_lang]
    add(f"123-ikhlasCuypers-btn-{_lang}", 123, "ikhlasCuypers", "button",
        "i18n-" + _lang, _o, _o + ", " + _n)
add("123-ikhlasCuypers-modelnames", 123, "ikhlasCuypers", "MODEL_NAMES",
    "MODEL_NAMES",
    'ikhlasHO:"Al-Ikhlas (112) — Varian 1 (Heavenly Order) (DRAF)"',
    'ikhlasHO:"Al-Ikhlas (112) — Varian 1 (Heavenly Order) (DRAF)", '
    'ikhlasCuypers:"Al-Ikhlas (112) — varian Cuypers 2004, paralel 1–2 // 3–4 (DRAF)"')
notes.append("Butir 123: Arab blok baru = byte Tanzil (dari segmen live "
             "ikhlas); ID 112:3 'tiada'->'tidak', ID 112:4 'seorang pun'->"
             "'sesuatu pun' (cek Kemenag 2019 daring); EN cocok Saheeh; "
             "butir (7) AR-draf ditambahkan ke modelNote.")

# ================= BUTIR 118 — stat1 hero =================
# PENYIMPANGAN DARI TEKS HARFIAH Tim C §3.1 (dicatat untuk laporan):
# Tim C menulis kepala gelombang 1 (85-116, 'hero tetap 117 model'), tetapi
# batch ini menambah model 123 sehingga hero menjadi 118. Yang diterapkan:
# kepala GELOMBANG 2 (117-127) sebagai kepala baru; kepala gelombang 1
# (teks Tim C §3.1) didemosikan menjadi entri 'Sebelumnya:' pertama;
# kepala lama (QS 92/79-84) menjadi entri 'Sebelumnya:' kedua.
_HEAD_W1 = {
    "id": ("model cincin — terbaru (2026-12-01): validasi otomatis gelombang "
           "1, putusan 85–116 — 20 atribusi naik ke TERVALIDASI (skema tetap "
           "DRAF), 10 model TAHAN DRAF, 2 penyeragaman lencana "
           "(muddaththirCuypers, buruj); hijau 28 → 50, DRAF 87 → 65, hero "
           "tetap 117 model — keputusan pengguna 2026-12-01 "
           "(§9A butir 85–116)."),
    "en": ("ring models — newest (2026-12-01): automatic validation wave 1, "
           "decisions 85–116 — 20 attributions raised to VALIDATED (schemes "
           "remain DRAFT), 10 models HELD as DRAFT, 2 badge harmonisations "
           "(muddaththirCuypers, buruj); green 28 → 50, DRAFT 87 → 65, hero "
           "still 117 models — user decisions 2026-12-01 "
           "(§9A items 85–116)."),
    "ar": ("نموذجًا حلقيًا — الأحدث (2026-12-01): موجة التحقق الآلي الأولى، "
           "القرارات 85–116 — رُفعت 20 نسبةً إلى موثّقة (تبقى المخططات "
           "مسودة)، وأُبقي 10 نماذج مسودة، ووُحّدت شارتا نموذجين "
           "(muddaththirCuypers، buruj)؛ والأخضر 28 ← 50، والمسودة 87 ← 65، "
           "والبطل ما زال 117 نموذجًا — قرار المستخدم 2026-12-01 "
           "(§9A البنود 85–116)."),
}
_HEAD_W2 = {
    "id": ("model cincin — terbaru (2026-12-01): validasi otomatis gelombang "
           "2, putusan 117–127 — 1 atribusi naik ke TERVALIDASI (skema tetap "
           "DRAF; naziat QS 79), 1 model baru masuk sebagai DRAF "
           "(ikhlasCuypers QS 112), 2 penyeragaman lencana (qiyamahSRA "
           "QS 75, maryamGokkir QS 19), 5 model TAHAN DRAF (naba QS 78, "
           "abasa QS 80, dukhan QS 44, muzzammil QS 73, maun QS 107), "
           "2 perbaikan catatan (stat1, ekor modelNote muddaththirCuypers); "
           "hijau 50 → 53, DRAF 65 → 63, hero 117 → 118 model — keputusan "
           "pengguna 2026-12-01 (§9A butir 117–127)."),
    "en": ("ring models — newest (2026-12-01): automatic validation wave 2, "
           "decisions 117–127 — 1 attribution raised to VALIDATED (scheme "
           "remains DRAFT; naziat QS 79), 1 new model entered as DRAFT "
           "(ikhlasCuypers QS 112), 2 badge harmonisations (qiyamahSRA "
           "QS 75, maryamGokkir QS 19), 5 models HELD as DRAFT (naba QS 78, "
           "abasa QS 80, dukhan QS 44, muzzammil QS 73, maun QS 107), "
           "2 note fixes (stat1, muddaththirCuypers modelNote tail); "
           "green 50 → 53, DRAFT 65 → 63, hero 117 → 118 models — user "
           "decisions 2026-12-01 (§9A items 117–127)."),
    "ar": ("نموذجًا حلقيًا — الأحدث (2026-12-01): موجة التحقق الآلي الثانية، "
           "القرارات 117–127 — رُفعت نسبة واحدة إلى موثّقة (يبقى المخطط "
           "مسودة؛ naziat سورة 79)، ودخل نموذج جديد مسودة (ikhlasCuypers "
           "سورة 112)، ووُحّدت شارتا نموذجين (qiyamahSRA سورة 75، "
           "maryamGokkir سورة 19)، وأُبقي 5 نماذج مسودة (naba سورة 78، "
           "abasa سورة 80، dukhan سورة 44، muzzammil سورة 73، maun سورة "
           "107)، وصُحّحت ملاحظتان (stat1، وذيل modelNote في "
           "muddaththirCuypers)؛ والأخضر 50 ← 53، والمسودة 65 ← 63، "
           "والبطل 117 ← 118 نموذجًا — قرار المستخدم 2026-12-01 "
           "(§9A البنود 117–127)."),
}
_SEP = {"id": " Sebelumnya: ", "en": " Previously: ",
       "ar": " وقبل ذلك: "}
add("118-stat1-html", 118, "stat1", "stat1", "html",
    '<span data-i18n="stat1">' + HEAD_OLD["id"],
    '<span data-i18n="stat1">' + _HEAD_W2["id"] + _SEP["id"] +
    _HEAD_W1["id"] + _SEP["id"] + HEAD_OLD["id"])
for _lang in ("id", "en", "ar"):
    add(f"118-stat1-{_lang}", 118, "stat1", "stat1", "i18n-" + _lang,
        'stat1: "' + HEAD_OLD[_lang],
        'stat1: "' + _HEAD_W2[_lang] + _SEP[_lang] +
        _HEAD_W1[_lang] + _SEP[_lang] + HEAD_OLD[_lang])

# ================= HERO 117 -> 118 (17 situs hitungan) =================
# <b>117</b> + 4 situs teks x (HTML + ID/EN/AR). BUKAN rujukan ayat/DOI.
_HERO = [
    ("hero-num", "<b>117</b>", "<b>118</b>"),
    ("hero-mmSub-html",
     'data-i18n="mmSub">Seluruh halaman dalam satu gambar: tujuh lapisan '
     'munasabah (Bagian 3) dan 117 model cincin per surah (Bagian 1)',
     'data-i18n="mmSub">Seluruh halaman dalam satu gambar: tujuh lapisan '
     'munasabah (Bagian 3) dan 118 model cincin per surah (Bagian 1)'),
    ("hero-mmEsub-html",
     'data-i18n="mmEsub">117 model di Bagian 1 — klik untuk membuka</text>',
     'data-i18n="mmEsub">118 model di Bagian 1 — klik untuk membuka</text>'),
    ("hero-laySub-html",
     'data-i18n-html="laySub">Tujuh lapisan di bawah ini <b>bukan model '
     'cincin</b> dan tidak masuk hitungan 117 model di Bagian 1',
     'data-i18n-html="laySub">Tujuh lapisan di bawah ini <b>bukan model '
     'cincin</b> dan tidak masuk hitungan 118 model di Bagian 1'),
    ("hero-sec4-html",
     "karena tabel itu khusus untuk 117 model cincin. Lapisan 7 (pasangan "
     "al-Biqa'i 19↔42) berstatus DRAF sebagai lapisan.</p>",
     "karena tabel itu khusus untuk 118 model cincin. Lapisan 7 (pasangan "
     "al-Biqa'i 19↔42) berstatus DRAF sebagai lapisan.</p>"),
    ("hero-laySub-id",
     'laySub: "Tujuh lapisan di bawah ini <b>bukan model cincin</b> dan '
     'tidak masuk hitungan 117 model di Bagian 1',
     'laySub: "Tujuh lapisan di bawah ini <b>bukan model cincin</b> dan '
     'tidak masuk hitungan 118 model di Bagian 1'),
    ("hero-sec4-id",
     "karena tabel itu khusus untuk 117 model cincin. Lapisan 7 (pasangan "
     "al-Biqa'i 19↔42) berstatus DRAF sebagai lapisan.\",",
     "karena tabel itu khusus untuk 118 model cincin. Lapisan 7 (pasangan "
     "al-Biqa'i 19↔42) berstatus DRAF sebagai lapisan.\","),
    ("hero-mmSub-id",
     'mmSub: "Seluruh halaman dalam satu gambar: tujuh lapisan munasabah '
     '(Bagian 3) dan 117 model cincin per surah (Bagian 1)',
     'mmSub: "Seluruh halaman dalam satu gambar: tujuh lapisan munasabah '
     '(Bagian 3) dan 118 model cincin per surah (Bagian 1)'),
    ("hero-mmEsub-id",
     'mmEsub: "117 model di Bagian 1 — klik untuk membuka"',
     'mmEsub: "118 model di Bagian 1 — klik untuk membuka"'),
    ("hero-laySub-en",
     'laySub: "The seven layers below are <b>not ring models</b> and are '
     'not counted among the 117 models in Section 1',
     'laySub: "The seven layers below are <b>not ring models</b> and are '
     'not counted among the 118 models in Section 1'),
    ("hero-sec4-en",
     "which covers only the 117 ring models. Layer 7 (al-Biqa'i's 19↔42 pair)",
     "which covers only the 118 ring models. Layer 7 (al-Biqa'i's 19↔42 pair)"),
    ("hero-mmSub-en",
     'mmSub: "The whole page in one picture: the seven munasabah layers '
     '(Section 3) and the 117 per-surah ring models (Section 1)',
     'mmSub: "The whole page in one picture: the seven munasabah layers '
     '(Section 3) and the 118 per-surah ring models (Section 1)'),
    ("hero-mmEsub-en",
     'mmEsub: "117 models in Section 1 — click to open"',
     'mmEsub: "118 models in Section 1 — click to open"'),
    ("hero-laySub-ar",
     'laySub: "الطبقات السبع أدناه <b>ليست نماذج حلقية</b> ولا تدخل في عدّ '
     'النماذج الـ117 في القسم 1',
     'laySub: "الطبقات السبع أدناه <b>ليست نماذج حلقية</b> ولا تدخل في عدّ '
     'النماذج الـ118 في القسم 1'),
    ("hero-sec4-ar",
     "لأنه خاص بالنماذج الحلقية الـ117. والطبقة 7 (زوج البقاعي 19↔42)",
     "لأنه خاص بالنماذج الحلقية الـ118. والطبقة 7 (زوج البقاعي 19↔42)"),
    ("hero-mmSub-ar",
     'mmSub: "الصفحة كلها في صورة واحدة: طبقات المناسبة السبع (القسم 3) '
     'والنماذج الحلقية الـ117 لكل سورة (القسم 1)',
     'mmSub: "الصفحة كلها في صورة واحدة: طبقات المناسبة السبع (القسم 3) '
     'والنماذج الحلقية الـ118 لكل سورة (القسم 1)'),
    ("hero-mmEsub-ar",
     'mmEsub: "117 نموذجًا في القسم 1 — انقر للفتح"',
     'mmEsub: "118 نموذجًا في القسم 1 — انقر للفتح"'),
]
for _oid, _o, _n in _HERO:
    add("118-" + _oid, 118, "hero", "count", _oid, _o, _n)

# ================= VALIDASI jangkar + tulis keluaran =================
verify = {"ops": [], "errors": []}
for op in ops:
    c = LIVE.count(op["old"])
    ok = (c == 1)
    verify["ops"].append({"id": op["id"], "old_count_live": c, "ok": ok})
    if not ok:
        verify["errors"].append(
            {"id": op["id"], "old_count_live": c,
             "old_preview": op["old"][:160]})
# terapkan pada cermin /tmp (simulasi) + hitung ulang
mirror = LIVE
for op in ops:
    c = mirror.count(op["old"])
    if c != 1:
        verify["errors"].append(
            {"id": op["id"], "stage": "apply", "old_count_mirror": c})
        continue
    mirror = mirror.replace(op["old"], op["new"], 1)
verify["mirror_counts"] = {
    "validated_unquoted": len(re.findall(r'mapStatus:\s*"validated"', mirror)),
    "validated_quoted": len(re.findall(r'"mapStatus":\s*"validated"', mirror)),
    "validatedAttr": len(re.findall(r'mapStatus["\']?\s*:\s*"validatedAttr"', mirror)),
    "mixed": len(re.findall(r'mapStatus["\']?\s*:\s*"mixed"', mirror)),
    "draft_explicit": len(re.findall(r'mapStatus["\']?\s*:\s*"draft"', mirror)),
    "mapStatus_total": len(re.findall(r'mapStatus["\']?\s*:\s*"[^"]+"', mirror)),
    "top_keys": len(re.findall(r'^      ([A-Za-z][A-Za-z0-9]*): \{$', mirror, re.M)),
    "ikhlasCuypers": mirror.count("ikhlasCuypers"),
    "hero_118": mirror.count("<b>118</b>"),
    "hero_117_left": mirror.count("<b>117</b>"),
}
verify["notes"] = notes
verify["total_ops"] = len(ops)
(OUTDIR / "mirror.html").write_text(mirror, encoding="utf-8")
(HF / "payload-penerapan-117-127-2026-12-01.ops.json").write_text(
    json.dumps({"ops": ops}, ensure_ascii=False, indent=1), encoding="utf-8")
(HF / "payload-penerapan-117-127-2026-12-01.verify.json").write_text(
    json.dumps(verify, ensure_ascii=False, indent=1), encoding="utf-8")
with open(HF / "payload-penerapan-117-127-2026-12-01.md", "w",
          encoding="utf-8") as f:
    f.write("# Payload penerapan §9A 117–127 (Gelombang 2)\n\n")
    f.write("Terapkan op demi op dengan pencarian string persis (byte-exact) "
            "pada prototipe `prototipe-geometri-al-qur-an`, sesuai urutan "
            "nomor op. Jangkar lama 1x sebelum diganti, 0x sesudahnya; "
            "string baru tepat 1x per lokasi. Op perpanjangan: string baru "
            "mengandung jangkar lama sebagai awalan — uji: jangkar lama 1x "
            "sebelum, string baru 1x sesudah, jangkar lama tersisa tepat 1x "
            "dan hanya sebagai awalan string baru.\n\n")
    f.write("Batch penerapan (artifact.edit, berurutan):\n")
    f.write("1. Batch A — 117, 127, 119 (21 op).\n")
    f.write("2. Batch B — 120 naziat (21 op).\n")
    f.write("3. Batch C — 123 ikhlasCuypers (6 op) + 118 stat1 (4 op) + "
            "hero 117→118 (17 op) = 27 op.\n\n")
    for op in ops:
        f.write(f"## {op['id']} — butir {op['butir']}, model `{op['model']}`, "
                f"field {op['field']} ({op['loc']})\n\n")
        f.write("OLD:\n```\n" + op["old"] + "\n```\n\n")
        f.write("NEW:\n```\n" + op["new"] + "\n```\n\n")
    f.write("## Catatan\n\n")
    for n in notes:
        f.write("- " + n + "\n")
print("total ops:", len(ops))
print("errors:", json.dumps(verify["errors"], ensure_ascii=False)[:3000])
print("mirror counts:", json.dumps(verify["mirror_counts"], ensure_ascii=False))
