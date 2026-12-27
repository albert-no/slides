#!/usr/bin/env python3
"""Lecture 5 (machine unlearning) consistency checks. Stdlib only.

Run from anywhere:  python3 courses/trustworthy-ai/checks/check-lec05-unlearning.py
Checks: main/note/tech counts and ID order, actual main/note title parity (no exemptions),
no math glyphs in SVG text, note minutes
(80.0 total; block sums 12/17/14/18/10/9), slide-number totals, E13 source values and
the /100 conversion, both approximate-removal inequalities in the tech deck, local
asset existence, and byte-identical regeneration of the two SVG redraws.
Exit status 0 = all checks passed.
"""
import html, json, pathlib, re, subprocess, sys, tempfile, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent          # courses/trustworthy-ai
MAIN = ROOT / "lec05-unlearning.html"
NOTE = ROOT / "lec05-unlearning-note.html"
TECH = ROOT / "lec05tech.html"
FIGS = ROOT / "figs" / "lec05-unlearning"

BLOCKS = [
    ("P1", ["S01", "S05a", "S05b", "S08", "S14a", "S14b", "S14c", "S14d"], 12),
    ("P2", ["S20", "S15", "S16", "S17a", "S17b", "S18", "S19", "S69", "S21", "S64"], 17),
    ("P3", ["S23", "S24", "S25", "S26", "S27", "S28", "S29", "S32a", "S32b", "S33"], 14),
    ("P4", ["S41a", "S41b", "S42", "S43", "S70", "S51", "S52", "S47a", "S47b", "S63", "S71", "S50"], 18),
    ("P5", ["S54a", "S54b", "S55a", "S55b", "S59", "S61"], 10),
    ("P6", ["S66a", "S66b", "S66c", "S66d", "S68"], 9),
]
MAIN_IDS = [i for _, ids, _ in BLOCKS for i in ids]
TECH_IDS = ["S01", "S02", "S03", "S04", "S05a", "S05b", "S06", "S10", "S12"]

fails = []
def check(cond, msg):
    print(("ok    " if cond else "FAIL  ") + msg)
    if not cond:
        fails.append(msg)

def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()

def slides(src):
    """Return [(id, title)] for each div.slide, title = h2 (or h1 on the title slide)."""
    out = []
    parts = re.split(r'(?=<div class="slide[ "])', src)
    for p in parts[1:]:
        m = re.search(r'data-slide-id="([^"]+)"', p)
        h = re.search(r"<h2[^>]*>(.*?)</h2>", p, re.S) or re.search(r"<h1[^>]*>(.*?)</h1>", p, re.S)
        out.append((m.group(1) if m else None, text(h.group(1)) if h else ""))
    return out

main_src = MAIN.read_text(encoding="utf-8")
note_src = NOTE.read_text(encoding="utf-8")
tech_src = TECH.read_text(encoding="utf-8")

# ---- structure ----
ms = slides(main_src)
check(len(ms) == 51, f"main has 51 slides (found {len(ms)})")
check([i for i, _ in ms] == MAIN_IDS, "main ID order matches the plan sequence")
check(len(MAIN_IDS) == len(set(MAIN_IDS)) == 51, "plan sequence has 51 unique IDs")
check(main_src.count('class="slide title-slide active"') == 1 and main_src.count(" active\"") == 1,
      "main: only the first slide is active")
check(re.search(r'id="slideNum">1 / 51<', main_src) is not None, "main slide-num reads 1 / 51")

arts = re.findall(r'<article[^>]*data-slide-id="([^"]+)"[^>]*>(.*?)</article>', note_src, re.S)
check(len(arts) == 51, f"note has 51 articles (found {len(arts)})")
check([a for a, _ in arts] == MAIN_IDS, "note ID order matches main")

# title parity: the ACTUAL visible main title (h2, or h1 on the title slide) must equal the ACTUAL note h2
# for every matched ID. Only whitespace and <br> line breaks are normalized; comments are not consulted
# and no ID is exempt.
def norm_title(s):
    s = re.sub(r"<br\s*/?>", " ", s)
    return re.sub(r"\s+", " ", text(s)).strip()

def main_title_map(src):
    out = {}
    parts = re.split(r'(?=<div class="slide[ "])', src)
    for p in parts[1:]:
        m = re.search(r'data-slide-id="([^"]+)"', p)
        h = re.search(r"<h2[^>]*>(.*?)</h2>", p, re.S) or re.search(r"<h1[^>]*>(.*?)</h1>", p, re.S)
        if m:
            out[m.group(1)] = norm_title(h.group(1)) if h else ""
    return out

main_titles = main_title_map(main_src)
mismatch = []
for sid, body in arts:
    h2 = re.search(r"<h2[^>]*>(.*?)</h2>", body, re.S)
    nt = norm_title(h2.group(1)) if h2 else ""
    mt = main_titles.get(sid)
    if not mt or nt != mt:
        mismatch.append(sid)
        print(f"      title mismatch {sid}: main '{mt}' vs note '{nt}'")
check(len(arts) == 51 and not mismatch,
      f"actual main h1/h2 == actual note h2 for all {len(arts)} pairs" + (f" (mismatch: {mismatch})" if mismatch else ""))

# math in SVG <text> (must be KaTeX overlays or plain words): no Greek/set-difference glyphs inside <text>
svg_math = []
for name, src in (("main", main_src), ("tech", tech_src)):
    for tx in re.findall(r"<text[^>]*>(.*?)</text>", src, re.S):
        if re.search("[\u0370-\u03ff\u2200-\u22ff\u2113]", html.unescape(tx)):
            svg_math.append(f"{name}: {tx}")
check(not svg_math, "no math glyphs (Greek, set/relation operators, script l) inside SVG <text>"
      + (f" (found: {svg_math})" if svg_math else ""))

# note article structure
bad = [s for s, b in arts if not (re.search(r'<p class="msg"><span class="kt">Message:</span>', b)
                                  and "<strong>Explanation.</strong>" in b
                                  and '<div class="detail">' in b and "<h3>Details and sources</h3>" in b
                                  and re.search(r"Figure treatment:[^<]*</p>\s*</div>\s*$", b.strip() + ""))]
check(not bad, "every note article has Message / Explanation / Details ending in Figure treatment"
      + (f" (bad: {bad})" if bad else ""))

# ---- minutes ----
mins = {}
for sid, body in arts:
    m = re.search(r'<p class="msg">.*?\((\d+(?:\.\d+)?) min\)', body, re.S)
    mins[sid] = float(m.group(1)) if m else None
check(all(v is not None for v in mins.values()), "every article states its minutes")
tot = sum(v or 0 for v in mins.values())
check(abs(tot - 80.0) < 1e-9, f"minutes sum to 80.0 (found {tot:g})")
for name, ids, target in BLOCKS:
    s = sum(mins.get(i) or 0 for i in ids)
    check(abs(s - target) < 1e-9, f"{name} minutes = {target} (found {s:g})")

# ---- tech ----
ts = slides(tech_src)
check([i for i, _ in ts] == TECH_IDS, f"tech has 9 frames in order {','.join(TECH_IDS)}")
check(re.search(r'id="slideNum">1 / 9<', tech_src) is not None, "tech slide-num reads 1 / 9")
check(tech_src.count(" active\"") == 1, "tech: only the first slide is active")
compact = re.sub(r"\s+", "", tech_src)
fwd = r"P(B)\le e^{\varepsilon}\,Q(B) + \delta".replace(" ", "")
rev = r"Q(B)} &amp;\textcolor{#d94040}{\le e^{\varepsilon}\,P(B) + \delta".replace(" ", "")
fwd2 = r"P(B) &amp;\le e^{\varepsilon}\,Q(B) + \delta".replace(" ", "")
check(fwd in compact and fwd2 in compact, "tech: forward inequality P(B) <= e^eps Q(B) + delta present (S05a and S05b)")
check(rev in compact, "tech: reverse inequality Q(B) <= e^eps P(B) + delta present (S05b)")
check(r"0\le\delta\lt1" in compact and r"\varepsilon\ge0" in compact, "tech: eps >= 0 and 0 <= delta < 1 stated")
check("P(B)=Q(B)" in compact, "tech: exact equality P(B) = Q(B) present")
check(r"\theta^{+}=\theta+\eta\,\nabla_{\theta}\,\ell(\theta,x)" in compact and r"\eta\gt0" in compact,
      "tech: ascent update with plus sign and eta > 0")
for retired in ("Influence Functions", "Hessian", "SISA Cost", "3/2"):
    check(retired not in tech_src, f"tech: retired content absent ('{retired}')")

# ---- KaTeX hygiene ----
for name, src in (("main", main_src), ("note", note_src), ("tech", tech_src)):
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", src, flags=re.S)
    maths = re.findall(r"\$\$(.*?)\$\$|\$(.*?)\$", re.sub(r"<[^>]+>", " ", body), re.S)
    raw_lt = [a or b for a, b in maths if "<" in (a or b)]
    check(not raw_lt, f"{name}: no raw '<' inside math")
    plain = re.sub(r"<[^>]+>", " ", body)
    check(plain.count("$") % 2 == 0, f"{name}: even number of '$' delimiters")

# ---- E13 data ----
data = json.loads((FIGS / "source-data.json").read_text(encoding="utf-8"))
mu = data["muse_selected_tradeoff"]
cells = {r["key"]: (r["c2_forget"], r["c4_retain"]) for r in mu["rows"]}
check(cells == {"target": (63.9, 55.2), "retrain": (33.1, 55.0), "ga": (0.0, 0.0)}, "E13 MUSE source cells exact")
check(mu["scale_divisor"] == 100, "E13 MUSE divisor is 100 (both columns)")
conv = {k: (round(a / 100, 3), round(b / 100, 3)) for k, (a, b) in cells.items()}
check(conv == {"target": (0.639, 0.552), "retrain": (0.331, 0.55), "ga": (0.0, 0.0)}, "E13 MUSE converted points")
hu = {b["key"]: b["value"] for b in data["hu_ga_relearning"]["bars"]}
check(hu == {"original": 0.84, "ga_unlearn": 0.19, "ga_relearn": 0.78}, "E13 Hu bars exact")
msvg = (FIGS / "muse-selected-tradeoff.svg").read_text(encoding="utf-8")
hsvg = (FIGS / "hu-ga-relearning.svg").read_text(encoding="utf-8")
check(all(s in msvg for s in ("(0.639, 0.552)", "(0.331, 0.550)", "GA edit (0, 0)", "&#247; 100")),
      "MUSE SVG labels show converted values and the /100 note")
check(all(s in hsvg for s in ("0.84", "0.19", "0.78")), "Hu SVG labels show 0.84 / 0.19 / 0.78")

# ---- local assets ----
missing = []
for name, path, src in (("main", MAIN, main_src), ("note", NOTE, note_src), ("tech", TECH, tech_src)):
    for ref in re.findall(r'(?:src|href)="([^"#:]+)"', src):
        if not (path.parent / ref).exists():
            missing.append(f"{name}:{ref}")
check(not missing, "all local src/href targets exist" + (f" (missing: {missing})" if missing else ""))

# ---- deterministic regeneration ----
tmp = pathlib.Path(tempfile.mkdtemp())
try:
    for f in ("generate-figures.py", "source-data.json"):
        shutil.copy(FIGS / f, tmp / f)
    for _ in range(2):
        subprocess.run([sys.executable, "-I", str(tmp / "generate-figures.py")], check=True, capture_output=True)
        for f in ("muse-selected-tradeoff.svg", "hu-ga-relearning.svg"):
            check((tmp / f).read_bytes() == (FIGS / f).read_bytes(), f"regenerated {f} is byte-identical")
finally:
    shutil.rmtree(tmp)

print(f"\n{len(fails)} failure(s)")
sys.exit(1 if fails else 0)
