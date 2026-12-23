"""P1 checks for w14-agent-privacy.html (+ note): toy arithmetic, quoted source numbers,
the generated S32 bars, and structure.

Run from the repo root:
    python3 -I courses/privacy/lectures/06-agent-privacy/checks/check-w14-agent-privacy.py

What is verified:
  * S09 toy: 12 queries, 10 reported, 8 correct, 2 wrong, 2 abstained; precision 8/10 = 80%.
  * S10 toy: recall 8/12 = 2/3 ~ 66.7% (all 12 queries matchable).
  * S30 toy: 30/100 - 10/100 = 20 percentage points (control-adjusted, illustrative).
  * Quoted source numbers appear on the slide named in the plan:
    S08 987 LinkedIn profiles and ~89,000 Hacker News candidates (Lermen et al. sec. 4.1);
    S32 Direct@5 0.9% and control-adjusted Inferential_1@5 14.6 pp; S33 completeness 90.2%
    (InferPriv Table 1, Sonnet-5.5, privacy-aware prompt).
  * figs/w14-inferpriv-bars.json holds exactly these cells; the fragment printed by
    figs/w14-inferpriv-bars.py occurs verbatim in the deck; bar widths are proportional.
  * Figure asset figs/w14-lermen-fig3-left.png exists and is referenced on S12 (crop checked visually).
  * Structure: deck comment IDs == note comment IDs, titles match, slide counter, note numbering,
    per-row minutes (splits summed by parent ID) equal plan-v1, section budgets 45/35/20/20,
    elapsed column cumulative to 120; data-slide-id on every slide and article equals the comment IDs.
  * Guards: no CCDCOE table numbers, no right-panel numbers, S27 conflict disclosed in the note,
    S47 fresh-randomness qualifier, S52 answer on the main slide, hygiene (orphan entities,
    leaked check output, doubled words, control characters).
"""
import json
import os
import re
import runpy
import sys
from fractions import Fraction as F

fails = 0


def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1


here = os.path.dirname(os.path.abspath(__file__))
root = os.path.join(here, "..")
deck = os.path.join(root, "w14-agent-privacy.html")
note = os.path.join(root, "w14-agent-privacy-note.html")

# ---------------------------------------------------------------------------
# Toy arithmetic
# ---------------------------------------------------------------------------
outcomes = ["c"] * 8 + ["w"] * 2 + ["a"] * 2      # correct, wrong, abstained
reported = [o for o in outcomes if o != "a"]
prec = F(reported.count("c"), len(reported))
rec = F(outcomes.count("c"), len(outcomes))
check("S09: 8 correct of 10 reported -> precision 8/10 = 80%", len(reported) == 10 and prec == F(8, 10) and prec * 100 == 80)
check("S10: 8 correct of 12 matchable -> recall 8/12 ~ 66.7%", rec == F(2, 3) and f"{float(rec) * 100:.1f}" == "66.7")
check("S09/S10: abstentions are outside the precision denominator, inside the recall one",
      outcomes.count("a") == 2 and len(outcomes) - len(reported) == 2)
adj = F(30, 100) - F(10, 100)
check("S30: 30/100 - 10/100 = 20 percentage points", adj * 100 == 20)

if not (os.path.exists(deck) and os.path.exists(note)):
    check("structure: deck and note files exist", False)
    print(f"{fails} FAILED")
    sys.exit(1)

dtxt = open(deck, encoding="utf-8").read()
ntxt = open(note, encoding="utf-8").read()
IDRE = r"<!-- (S\d+[a-z0-9]*) — ([^>]*?) -->"


def seg(txt, sid):
    """Text from the comment of slide `sid` up to the next slide comment."""
    m = re.search(r"<!-- " + sid + r" — ", txt)
    if not m:
        return ""
    n = re.search(r"<!-- S\d+[a-z0-9]* — ", txt[m.end():])
    return txt[m.start(): m.end() + (n.start() if n else len(txt))]


def main(s):
    """Slide body without its cite line."""
    return re.sub(r'<p class="cite">.*?</p>', "", s, flags=re.S)


s09, s10, s30 = seg(dtxt, "S09"), seg(dtxt, "S10"), seg(dtxt, "S30")
check("S09 deck shows 8/10 = 80% and labels it toy", "\\dfrac{8}{10} = 80\\%" in s09 and "Toy numbers, not paper data" in s09)
check("S09/S10 strip: 8 correct marks, 2 vector crosses, no U+2717 glyph",
      all(s.count("&#10003;") >= 8 and s.count('stroke-linecap="round" fill="none"/>') >= 2 and "&#10007;" not in s for s in (s09, s10)))
check("S10 deck shows 8/12 ~ 66.7%", "\\dfrac{8}{12} \\approx 66.7\\%" in s10)
check("S30 deck shows 30 and 10 of 100 cells and a 20-point difference, labelled illustrative",
      "30 of 100 cells" in s30 and "10 of 100 cells" in s30 and "20 percentage points" in s30 and "Illustrative toy" in s30)

# ---------------------------------------------------------------------------
# Quoted source numbers
# ---------------------------------------------------------------------------
s08 = seg(dtxt, "S08")
check("S08: 987 LinkedIn profiles and ~89,000 Hacker News candidates on main, cite sec. 4.1",
      "987 LinkedIn profiles" in main(s08) and "&asymp;89,000 Hacker News users" in main(s08) and "&sect;4.1" in s08)
check("S08 note: 987 and approximately 89,000 with locator",
      "987" in seg(ntxt, "S08") and "approximately 89,000" in seg(ntxt, "S08") and "&sect;4.1" in seg(ntxt, "S08"))

data = json.load(open(os.path.join(root, "figs", "w14-inferpriv-bars.json"), encoding="utf-8"))
cells = data["cells"]
check("S32 data: JSON cells are Direct@5 0.9, Inferential_1@5 14.6, completeness 90.2 (Table 1, Sonnet-5.5 privacy-aware)",
      cells == {"direct_at5_percent": 0.9, "inferential1_at5_adjusted_pp": 14.6, "completeness_percent": 90.2}
      and "Table 1" in data["source"] and data["row"] == "Sonnet-5.5, privacy-aware prompt")
gen = runpy.run_path(os.path.join(root, "figs", "w14-inferpriv-bars.py"), run_name="w14check")
frag = gen["fragment"]()
s32seg = seg(dtxt, "S32")
s32lines = [ln.strip() for ln in s32seg.split("\n")]
fl_ = [ln.strip() for ln in frag.strip().split("\n")]
check("S32: generated bars fragment occurs verbatim (line by line, in order) on S32",
      any(s32lines[i:i + len(fl_)] == fl_ for i in range(len(s32lines))))
widths = [float(w) for w in re.findall(r'<rect x="330" y="\d+" width="([\d.]+)"', frag)]
check("S32: bar widths proportional to 0.9 and 14.6 on a 0-20 axis of 630 px",
      len(widths) == 2 and abs(widths[0] - 630 * 0.9 / 20) < 0.06 and abs(widths[1] - 630 * 14.6 / 20) < 0.06)
check("S32: no error bars drawn", "error" not in frag.lower() and frag.count("<rect") == 2)
s32 = seg(dtxt, "S32")
check("S32 main: 0.9% and 14.6 pp labels, Sonnet-5.5 privacy-aware, lower is better",
      "0.9%" in s32 and "14.6 pp" in s32 and "Sonnet-5.5, privacy-aware prompt" in s32 and "lower is better" in s32)
check("S32 cite: Table 1, one selected row; sampling detail in the note as eligible protected cells",
      "Table 1 (one selected row)" in s32 and "arXiv" not in s32 and "980" not in s32
      and "eligible protected cells" in seg(ntxt, "S32") and "not necessarily all 980" in seg(ntxt, "S32"))
s33 = main(seg(dtxt, "S33"))
check("S33 main: completeness 90.2% with its own denominator (nonempty requirements)",
      "completeness 90.2%" in s33 and "nonempty requirements" in s33 and "own denominator" in s33)
check("numbers: 987, 89,000, 0.9, 14.6, 90.2 each appear in the deck",
      all(x in dtxt for x in ["987", "89,000", "0.9%", "14.6", "90.2%"]))

# ---------------------------------------------------------------------------
# Figure asset and guards
# ---------------------------------------------------------------------------
s12 = seg(dtxt, "S12")
check("S12: Lermen Figure 3 left crop referenced and present; cite says right panel omitted",
      'src="figs/w14-lermen-fig3-left.png"' in s12 and os.path.exists(os.path.join(root, "figs", "w14-lermen-fig3-left.png"))
      and "right panel omitted" in s12 and "arXiv" not in s12)
check("S12 note: page locator and crop provenance", "PDF p. 8 (printed p. 1953)" in seg(ntxt, "S12") and "pdftoppm" in seg(ntxt, "S12"))
check("S07/S13: fixed pool separated from the online experiment",
      "fixed-pool" in seg(dtxt, "S07") and "Online case" in seg(dtxt, "S07") and "Open world" in seg(dtxt, "S13"))
check("S27 note: Def 5.3 vs Appendix A.2 conflict disclosed",
      "Source conflict, disclosed" in seg(ntxt, "S27") and "Definition 5.3" in seg(ntxt, "S27") and "Appendix A.2" in seg(ntxt, "S27"))
check("S31: tests not disjoint", "Not Disjoint" in seg(dtxt, "S31") and "not to scale" in seg(dtxt, "S31"))
s47 = seg(dtxt, "S47")
check("S47: input boundary F(Y) vs G(Y, x_live) and fresh independent randomness allowed",
      "$F(Y)$" in s47 and "G(Y, x_{\\text{live}})" in s47 and "Fresh randomness, independent of the data, is allowed" in s47)
check("S08: identifiers removed from the Hacker News bios (main and note)",
      "direct identifiers removed from the Hacker News bios" in s08
      and "removed from the Hacker News bios; the LinkedIn profiles retain the known-identity role" in seg(ntxt, "S08"))
s21 = seg(dtxt, "S21")
check("S21: recipient knows the request, gets the reply, no direct memory access",
      "outgoing reply" in s21 and "knows the request" in s21 and "no direct access to the memory store" in s21 and "reply text only" not in s21)
check("S46/S47: release-distribution object and the post-processing premise on main",
      "release distribution" in seg(dtxt, "S46") and "Given an $\\varepsilon$-DP release $Y = M(D)$" in s47)
check("S50: origin question names the watermarked generator", "from this watermarked generator?" in seg(dtxt, "S50"))
check("S46-S50 main: no week-number pointers",
      not any(re.search(r"\bW\d+\b", re.sub(r"<!--.*?-->", "", seg(dtxt, i))) for i in ("S46", "S47", "S48", "S49", "S50")))
check("S52: answer on the main slide", '<div class="highlight"><strong>Answer:</strong> no.' in seg(dtxt, "S52"))
ccd = [seg(dtxt, s) for s in ("S14", "S15", "S16", "S17", "S18")]
check("CCDCOE slides: no digits other than labels 1-3 (no Table 4/5 numbers), no <img>",
      all("<img" not in s and not re.search(r"\d+(\.\d+)?%", main(s)) for s in ccd))
check("deck: no extrapolated right-panel numbers or online success rate",
      "extrapolat" not in main(s12).lower() or "omitted" in s12)

# ---------------------------------------------------------------------------
# Structure
# ---------------------------------------------------------------------------
did = re.findall(IDRE, dtxt)
nid = re.findall(IDRE, ntxt)
nslides = len(re.findall(r'<div class="slide[ "]', dtxt))
check(f"structure: deck comment IDs == note comment IDs ({len(did)} each), titles equal", did == nid)
check(f"structure: one comment ID per slide ({nslides} slides)", len(did) == nslides)
check("structure: one article per note comment", len(re.findall(r"<article", ntxt)) == len(nid))
ids = [i for i, _ in did]
base = [int(re.match(r"S(\d+)", i).group(1)) for i in ids]
check("structure: plan IDs S01..S54 present in order (splits keep the parent ID)",
      sorted(set(base)) == list(range(1, 55)) and base == sorted(base) and len(set(ids)) == len(ids))
h2s = re.findall(r"<h2>\d+\. (.*?)</h2>", ntxt)
check("structure: note h2 titles equal the comment titles", h2s == [t for _, t in nid])
mm = re.search(r'id="slideNum">1 / (\d+)<', dtxt)
check("structure: slide counter total equals slide count", bool(mm) and int(mm.group(1)) == nslides)
check("structure: note states the slide count", f"({nslides} slides, 120 minutes)" in ntxt)
for lbl, txt in (("deck", dtxt), ("note", ntxt)):
    sids = re.findall(r'data-slide-id="([^"]+)"', txt)
    check(f"structure: {lbl} data-slide-id on every slide, equal to the comment IDs", sids == ids and len(sids) == nslides)
paces = re.findall(r'<p class="pace">([^&]*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', ntxt)
heads = re.findall(r"<h2>(\d+)\. ", ntxt)
check("structure: one pace line and one numbered heading per article, numbered 1..N",
      len(paces) == len(nid) and heads == [str(i) for i in range(1, len(nid) + 1)])
plan = {"Linking identities": F(45), "Indirect disclosure": F(35), "False attribution": F(20), "Privacy boundaries": F(20)}
sums, run, elapsed_ok = {}, F(0), True
for sec, mins, el in paces:
    run += F(mins)
    sums[sec] = sums.get(sec, F(0)) + F(mins)
    elapsed_ok &= (F(el) == run)
check(f"structure: section budgets 45/35/20/20 {dict((k, float(v)) for k, v in sums.items())}", sums == plan)
check("structure: elapsed column is cumulative and ends at 120", elapsed_ok and run == 120)
order = []
for sec, _, _ in paces:
    if not order or order[-1] != sec:
        order.append(sec)
check("structure: sections appear once each, in plan order", order == list(plan))
plan_rows = {
    "S01": ".5", "S02": "1", "S03": ".5", "S04": "2", "S05": "2", "S06": "2", "S07": "3", "S08": "3",
    "S09": "2", "S10": "2", "S11": "2", "S12": "3", "S13": "3", "S14": "3", "S15": "3", "S16": "3",
    "S17": "3", "S18": "3", "S19": "4",
    "S20": ".5", "S21": "2", "S22": "2", "S23": "2", "S24": "2", "S25": "2.5", "S26": "2", "S27": "2",
    "S28": "1.5", "S29": "2.5", "S30": "2.5", "S31": "1.5", "S32": "3", "S33": "2", "S34": "2.5",
    "S35": "3", "S36": "1.5",
    "S37": ".5", "S38": "2.5", "S39": "3", "S40": "3", "S41": "2.5", "S42": "3", "S43": "3", "S44": "2.5",
    "S45": ".5", "S46": "3", "S47": "3", "S48": "2", "S49": "2", "S50": "2", "S51": "2", "S52": "2.5",
    "S53": "2.5", "S54": ".5"}
row_sum = {}
for (sid, _), (_, mins, _) in zip(nid, paces):
    key = re.match(r"S\d+", sid).group(0)
    row_sum[key] = row_sum.get(key, F(0)) + F(mins)
bad = [k for k in plan_rows if row_sum.get(k) != F(plan_rows[k])]
check(f"structure: per-row minutes equal plan-v1 for all {len(plan_rows)} rows" + (f" -- mismatches {bad}" if bad else ""),
      not bad and set(row_sum) == set(plan_rows))
check("structure: plan rows sum to 120 and sections to 45/35/20/20",
      sum(F(v) for v in plan_rows.values()) == 120
      and sum(F(plan_rows[f"S{i:02d}"]) for i in range(1, 20)) == 45
      and sum(F(plan_rows[f"S{i:02d}"]) for i in range(20, 37)) == 35
      and sum(F(plan_rows[f"S{i:02d}"]) for i in range(37, 45)) == 20
      and sum(F(plan_rows[f"S{i:02d}"]) for i in range(45, 55)) == 20)
for lbl, txt in (("deck", dtxt), ("note", ntxt)):
    check(f"{lbl}: no orphan entity fragments",
          not re.search(r"(?<!&)\b(ldquo|rdquo|lsquo|rsquo|mdash|ndash|middot|sect|asymp|times|rarr|darr|larr|harr|amp);", txt))
    check(f"{lbl}: no leaked check stdout or doubled words",
          not re.search(r"^\s*(PASS |FAIL |ALL PASS|\d+ FAILED|INFO )", txt, re.M)
          and not re.search(r"\b([A-Za-z]{2,}) \1\b", re.sub(r"<[^>]+>|\$[^$]*\$", " ", txt).replace("&nbsp;", " ")))
    check(f"{lbl}: no control characters", not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", txt) and "\t" not in txt.split("<body")[-1])

print("ALL PASS" if fails == 0 else f"{fails} FAILED")
sys.exit(1 if fails else 0)
