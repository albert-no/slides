"""P5 checks for w11-llm-membership.html (+ note): numbers, toys, plotted shapes, structure.

Run from the repo root:
    python3 -I courses/privacy/lectures/04-llm-privacy/checks/check-w11-llm-membership.py
    python3 -I courses/privacy/lectures/04-llm-privacy/checks/check-w11-llm-membership.py --plots
The second form also prints every generated SVG fragment.

What is verified:
  * E02 toy (S13-S14): probabilities (1/2, 1/4, 1/2), joint 1/16, L_sum = ln 16, L_mean, S.
  * E19 toy (S15-S16, S20): A(1,1), B(1,1,1,1) totals 2/4, means 1, S = -1;
    under the decision S >= t, t = -0.8 gives OUT and t = -1.2 gives IN.
  * E14 Min-K toy (S23-S29): T = 4, kappa = .25, m = max(1, ceil(kappa T)) = 1;
    A(.2,.2,.2,3.4), B(1,1,1,1) sum to 4, mean 1, Min-K scores -3.4 and -1 (stable ties).
  * The rounding examples on S25 and the redundancy of max(1, .) for kappa in (0,1].
  * Duan Table 1 selected cells (S37), typed from PDF p3 and re-read by the author;
    the script checks the cells and the bar geometry, not the PDF itself.
  * Toy 7-gram overlap (S08/S35) with Duan's definition (PDF p6).
  * S38 binormal ROC schematic: AUC = Phi(d/sqrt 2) by quadrature, TPR at FPR .01.
  * S43: 0.999^1000 under independent OUT draws.
  * Every generated SVG fragment (bars, curves, marks) occurs verbatim in the deck,
    so the drawn coordinates are the formula's coordinates. Overlay label placement is
    checked on the render, not here.
  * Structure: deck comment IDs == note comment IDs, titles match, slide counter,
    numbered articles, section budgets equal the plan, elapsed time ends at 120.
"""
import math
import os
import re
import sys
from fractions import Fraction as F
from statistics import NormalDist

fails = 0
N01 = NormalDist(0.0, 1.0)
FRAG = {}


def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1


def close(a, b, tol):
    return abs(a - b) <= tol


def f1(v):
    return f"{v:.1f}"


# ---------------------------------------------------------------------------
# S13-S14 (E02): supplied conditional probabilities (1/2, 1/4, 1/2)
# ---------------------------------------------------------------------------
probs = [F(1, 2), F(1, 4), F(1, 2)]
joint = probs[0] * probs[1] * probs[2]
nll = [-math.log(p) for p in probs]
Lsum = sum(nll)
check("S13: joint probability (1/2)(1/4)(1/2) = 1/16", joint == F(1, 16))
check("S13: token NLLs ln2 = 0.693, ln4 = 1.386 (3 d.p.)",
      [round(v, 3) for v in nll] == [0.693, 1.386, 0.693])
check("S13: L_sum = ln 16 = 2.773 (3 d.p.) and equals -ln joint",
      round(Lsum, 3) == 2.773 and close(Lsum, -math.log(1 / 16), 1e-12))
check("S14: L_mean = ln16/3 = 0.924 (3 d.p.); S = -0.924", round(Lsum / 3, 3) == 0.924)
check("S14 note: PPL = exp(L_mean) = 16^(1/3) = 2.520 (3 d.p.)", round(math.exp(Lsum / 3), 3) == 2.520)

# S13 bars: baseline Y = 270, Y = 270 - 80 v; token bars at x = 120, 290, 460 (w 110);
# stacked total at x = 740 (w 140).
def s13_frag():
    out = []
    for i, v in enumerate(nll):
        h = 80 * v
        out.append(f'<rect x="{120 + 170 * i}" y="{f1(270 - h)}" width="110" height="{f1(h)}" fill="#003876"/>')
    top = 270.0
    for i, v in enumerate(nll):
        h = 80 * v
        top -= h
        fill = "#003876" if i % 2 == 0 else "#6f8fb8"
        out.append(f'<rect x="740" y="{f1(top)}" width="140" height="{f1(h)}" fill="{fill}" stroke="#ffffff" stroke-width="2"/>')
    return "\n".join(out)


FRAG["S13 bars"] = s13_frag()

# ---------------------------------------------------------------------------
# S15-S16, S20 (E19): A(1,1), B(1,1,1,1)
# ---------------------------------------------------------------------------
A19 = [F(1), F(1)]
B19 = [F(1)] * 4
check("S15: totals L_sum(A) = 2, L_sum(B) = 4", (sum(A19), sum(B19)) == (2, 4))
SA = -sum(A19) / len(A19)
SB = -sum(B19) / len(B19)
check("S16: means 1 and 1, so S_A = S_B = -1", (SA, SB) == (-1, -1))
check("S20: decision IN iff S >= t; t = -0.8 gives OUT for both", not (SA >= F(-8, 10)) and not (SB >= F(-8, 10)))
check("S20: t = -1.2 gives IN for both", SA >= F(-12, 10) and SB >= F(-12, 10))


# S15 bars: baseline Y = 260, Y = 260 - 50 v. A bars x = 70, 160 (w 70); A total x = 270 (w 80);
# B bars x = 470, 560, 650, 740 (w 70); B total x = 850 (w 80).
def stack(x, w, vals, base, k):
    out, top = [], float(base)
    for i, v in enumerate(vals):
        h = k * float(v)
        top -= h
        fill = "#003876" if i % 2 == 0 else "#6f8fb8"
        out.append(f'<rect x="{x}" y="{f1(top)}" width="{w}" height="{f1(h)}" fill="{fill}" stroke="#ffffff" stroke-width="2"/>')
    return out


def s15_frag():
    out = []
    for i, v in enumerate(A19):
        out.append(f'<rect x="{70 + 90 * i}" y="{f1(260 - 50 * float(v))}" width="70" height="{f1(50 * float(v))}" fill="#5a6673"/>')
    out += stack(270, 80, A19, 260, 50)
    for i, v in enumerate(B19):
        out.append(f'<rect x="{470 + 90 * i}" y="{f1(260 - 50 * float(v))}" width="70" height="{f1(50 * float(v))}" fill="#5a6673"/>')
    out += stack(850, 80, B19, 260, 50)
    return "\n".join(out)


FRAG["S15 bars"] = s15_frag()

# S20 number line: X = 100 + 800 (s + 1.5) on s in [-1.5, -0.5]
X20 = lambda s: 100 + 800 * (s + 1.5)
FRAG["S20 marks"] = "\n".join([
    f'<circle cx="{f1(X20(-1.0))}" cy="150" r="13" fill="#003876"/>',
    f'<line x1="{f1(X20(-1.2))}" y1="80" x2="{f1(X20(-1.2))}" y2="200" stroke="#2e8b57" stroke-width="4" stroke-dasharray="10 6"/>',
    f'<line x1="{f1(X20(-0.8))}" y1="80" x2="{f1(X20(-0.8))}" y2="200" stroke="#d94040" stroke-width="4"/>',
])
check("S20: plotted S = -1 lies between the two thresholds", X20(-1.2) < X20(-1.0) < X20(-0.8))

# ---------------------------------------------------------------------------
# S23-S29 (E14): Min-K toy
# ---------------------------------------------------------------------------
A14 = [F(2, 10), F(2, 10), F(2, 10), F(34, 10)]
B14 = [F(1)] * 4
T, kappa = 4, F(1, 4)
m = max(1, math.ceil(kappa * T))
check("S25/S28: T = 4, kappa = .25 gives m = max(1, ceil(1)) = 1", m == 1)
check("S27: both arrays sum to 4 with mean 1",
      sum(A14) == 4 and sum(B14) == 4 and sum(A14) / 4 == 1 and sum(B14) / 4 == 1)


def mink(nlls, kap):
    """Min-K% Prob with the classroom conventions: m = max(1, ceil(kap*T)); pick the m
    positions with smallest probability (= largest NLL); ties broken by earlier position;
    return the average log probability (= minus the average selected NLL)."""
    T_ = len(nlls)
    m_ = max(1, math.ceil(kap * T_))
    order = sorted(range(T_), key=lambda i: (-nlls[i], i))  # stable: earlier position first on ties
    sel = order[:m_]
    return -sum(nlls[i] for i in sel) / m_, sel


SKA, selA = mink(A14, kappa)
SKB, selB = mink(B14, kappa)
check("S28: Min-K score A = -3.4 (position 4 selected)", SKA == F(-34, 10) and selA == [3])
check("S28: Min-K score B = -1 (tie: position 1 by stable order)", SKB == -1 and selB == [0])
check("S28: higher-IN ranking puts B above A; mean scores tie at -1",
      SKB > SKA and -sum(A14) / 4 == -sum(B14) / 4 == -1)
check("S26: kappa = 1 recovers S = -L_mean for A and B",
      mink(A14, F(1))[0] == -sum(A14) / 4 and mink(B14, F(1))[0] == -1)
pA = [math.exp(-float(v)) for v in A14]
check("S24: token probabilities exp(-.2) = 0.819, exp(-3.4) = 0.033 (3 d.p.)",
      round(pA[0], 3) == 0.819 and round(pA[3], 3) == 0.033)
check("S24: smallest probability is the largest NLL (position 4)",
      min(range(4), key=lambda i: pA[i]) == max(range(4), key=lambda i: A14[i]) == 3)
check("S25: examples T=10,kappa=.2 -> m=2; T=3,kappa=.2 -> m=1; kappa=1 -> m=T",
      max(1, math.ceil(F(2, 10) * 10)) == 2 and max(1, math.ceil(F(2, 10) * 3)) == 1
      and all(max(1, math.ceil(F(1) * t)) == t for t in range(1, 50)))
check("S25: for kappa in (0,1] and T >= 1, 1 <= ceil(kappa T) <= T, so max(1, .) never binds (sampled grid)",
      all(1 <= math.ceil(F(a, 100) * t) <= t for a in range(1, 101) for t in range(1, 60)))
check("S25: a round-down rule could give 0 (floor(.2*3) = 0), where max(1, .) would bind",
      math.floor(F(2, 10) * 3) == 0)
check("S29: weights: mean puts 1/4 on each position; Min-K puts 1 on position 4; -S_K(A) = 3.4",
      sum(F(1, 4) * v for v in A14) == 1 and -SKA == F(34, 10))


# S23 bars: A only, baseline Y = 280, Y = 280 - 70 v, x = 200, 360, 520, 680 (w 110); mean line Y = 210.
def s23_frag():
    out = []
    for i, v in enumerate(A14):
        h = 70 * float(v)
        fill = "#d94040" if i == 3 else "#5a6673"
        out.append(f'<rect x="{200 + 160 * i}" y="{f1(280 - h)}" width="110" height="{f1(h)}" fill="{fill}"/>')
    out.append(f'<line x1="170" y1="{f1(280 - 70 * float(sum(A14) / 4))}" x2="820" y2="{f1(280 - 70 * float(sum(A14) / 4))}" stroke="#003876" stroke-width="4" stroke-dasharray="12 8"/>')
    return "\n".join(out)


FRAG["S23 bars"] = s23_frag()


# S27 bars: baseline Y = 280, Y = 280 - 70 v; A x = 80,180,280,380 (w 80); B x = 560,660,760,860 (w 80);
# mean line (v = 1) over each group.
def s27_frag():
    out = []
    for i, v in enumerate(A14):
        h = 70 * float(v)
        fill = "#d94040" if i == 3 else "#5a6673"
        out.append(f'<rect x="{80 + 100 * i}" y="{f1(280 - h)}" width="80" height="{f1(h)}" fill="{fill}"/>')
    for i, v in enumerate(B14):
        h = 70 * float(v)
        out.append(f'<rect x="{560 + 100 * i}" y="{f1(280 - h)}" width="80" height="{f1(h)}" fill="#5a6673"/>')
    y1 = f1(280 - 70 * 1.0)
    out.append(f'<line x1="60" y1="{y1}" x2="480" y2="{y1}" stroke="#003876" stroke-width="4" stroke-dasharray="12 8"/>')
    out.append(f'<line x1="540" y1="{y1}" x2="960" y2="{y1}" stroke="#003876" stroke-width="4" stroke-dasharray="12 8"/>')
    return "\n".join(out)


FRAG["S27 bars"] = s27_frag()

# S28 number line: X = 100 + 200 (s + 4) on s in [-4, 0]; marks at S_K(A) = -3.4, S_K(B) = -1.
X28 = lambda s: 100 + 200 * (s + 4)
FRAG["S28 marks"] = "\n".join([
    f'<circle cx="{f1(X28(float(SKA)))}" cy="70" r="13" fill="#d94040"/>',
    f'<circle cx="{f1(X28(float(SKB)))}" cy="70" r="13" fill="#5a6673"/>',
])
check("S28: plotted marks at X = 220 (A) and X = 700 (B)", (X28(-3.4), X28(-1)) == (220.0, 700))

# ---------------------------------------------------------------------------
# S19: schematic score laws of one record (conceptual LiRA recall), not data.
# OUT ~ N(0, 1), IN ~ N(1.5, 1); X = 100 + 800 (s + 3)/7.5, Y = 250 - 400 pdf, s in [-3, 4.5].
# ---------------------------------------------------------------------------
def npdf(s, mu, sd):
    return math.exp(-((s - mu) ** 2) / (2 * sd * sd)) / (sd * math.sqrt(2 * math.pi))


def poly19(mu):
    pts = []
    for i in range(61):
        s = -3 + 7.5 * i / 60
        pts.append(f"{f1(100 + 800 * (s + 3) / 7.5)},{f1(250 - 400 * npdf(s, mu, 1))}")
    return " ".join(pts)


FRAG["S19 OUT curve"] = poly19(0.0)
FRAG["S19 IN curve"] = poly19(1.5)
check("S19: schematic peaks at the stated means (X = 420 for 0, X = 580 for 1.5)",
      close(100 + 800 * 3 / 7.5, 420, 1e-9) and close(100 + 800 * 4.5 / 7.5, 580, 1e-9))

# ---------------------------------------------------------------------------
# S37 (E15/E19): Duan et al., COLM 2024, Table 1 (PDF p3), Pythia-DEDUP 12B row.
# ---------------------------------------------------------------------------
cells = {("Wikipedia", "LOSS"): 0.516, ("Wikipedia", "Min-K"): 0.517,
         ("GitHub", "LOSS"): 0.678, ("GitHub", "Min-K"): 0.683}
check("S37: selected cells as typed from Table 1 (12B): .516/.517/.678/.683",
      [cells[k] for k in sorted(cells)] == [0.678, 0.683, 0.516, 0.517])
check("S37: within-domain differences .001 and .005; cross-domain LOSS gap .162",
      round(cells[("Wikipedia", "Min-K")] - cells[("Wikipedia", "LOSS")], 3) == 0.001
      and round(cells[("GitHub", "Min-K")] - cells[("GitHub", "LOSS")], 3) == 0.005
      and round(cells[("GitHub", "LOSS")] - cells[("Wikipedia", "LOSS")], 3) == 0.162)
check("S37: every selected cell lies above the .5 line", all(v > 0.5 for v in cells.values()))
# Y = 340 - 300 AUC (AUC 0 -> 340, .5 -> 190, 1 -> 40). Wikipedia LOSS x = 140, Min-K 270;
# GitHub LOSS x = 560, Min-K 690; width 110.
Y37 = lambda a: 340 - 300 * a
xs = {("Wikipedia", "LOSS"): 140, ("Wikipedia", "Min-K"): 270, ("GitHub", "LOSS"): 560, ("GitHub", "Min-K"): 690}
FRAG["S37 bars"] = "\n".join(
    f'<rect x="{xs[k]}" y="{f1(Y37(cells[k]))}" width="110" height="{f1(340 - Y37(cells[k]))}" '
    f'fill="{"#5a6673" if k[1] == "LOSS" else "#003876"}"/>'
    for k in [("Wikipedia", "LOSS"), ("Wikipedia", "Min-K"), ("GitHub", "LOSS"), ("GitHub", "Min-K")])
check("S37: axis ticks Y(0) = 340, Y(.5) = 190, Y(1) = 40", (Y37(0), Y37(0.5), Y37(1)) == (340, 190, 40))

# ---------------------------------------------------------------------------
# S38: theoretical binormal ROC, d = 1: x = Phi(-c), y = Phi(d - c).
# Plot X = 120 + 340 x, Y = 370 - 340 y.
# ---------------------------------------------------------------------------
d = 1.0
auc_closed = N01.cdf(d / math.sqrt(2))
# quadrature of y dx over the curve (x from 0 to 1)
n = 20000
auc_num = 0.0
for i in range(n):
    xa, xb = i / n, (i + 1) / n
    xa = min(max(xa, 1e-12), 1 - 1e-12)
    xb = min(max(xb, 1e-12), 1 - 1e-12)
    ya = N01.cdf(d + N01.inv_cdf(xa))
    yb = N01.cdf(d + N01.inv_cdf(xb))
    auc_num += (xb - xa) * (ya + yb) / 2
check("S38: AUC = Phi(1/sqrt 2) = 0.760 (3 d.p.), matches quadrature to 1e-4",
      round(auc_closed, 3) == 0.760 and close(auc_closed, auc_num, 1e-4))
y01 = N01.cdf(d + N01.inv_cdf(0.01))
check("S38: TPR at FPR 0.01 = Phi(1 - 2.326) = 0.092 (3 d.p.)", round(y01, 3) == 0.092)
pts = []
for c in [4 - 8 * i / 80 for i in range(81)]:
    x_, y_ = N01.cdf(-c), N01.cdf(d - c)
    pts.append((120 + 340 * x_, 370 - 340 * y_))
curve = " ".join(f"{f1(a)},{f1(b)}" for a, b in pts)
FRAG["S38 curve"] = f'<polyline points="{curve}" fill="none" stroke="#003876" stroke-width="5" stroke-linejoin="round"/>'
FRAG["S38 area"] = f'<polygon points="{curve} 460.0,370.0" fill="#003876" fill-opacity="0.12"/>'
FRAG["S38 point"] = f'<circle cx="{f1(120 + 340 * 0.01)}" cy="{f1(370 - 340 * y01)}" r="9" fill="#d94040"/>'

# ---------------------------------------------------------------------------
# S08/S35: toy 7-gram overlap with Duan's definition (PDF p6), word-level.
# ---------------------------------------------------------------------------
member = "The library opens at 9 am on weekdays and closes at 6 pm".split()
cand = "The library opens at 9 am on weekdays and closes at 5 pm".split()
ng = 7
mgrams = {tuple(member[i:i + ng]) for i in range(len(member) - ng + 1)}
hits = [tuple(cand[i:i + ng]) in mgrams for i in range(len(cand) - ng + 1)]
check("S35: candidate has m = 13 words, m - n + 1 = 7 seven-grams", len(cand) == 13 and len(hits) == 7)
check("S35: 5 of 7 seven-grams occur in the member record: overlap 5/7 = 71% (rounded)",
      sum(hits) == 5 and round(100 * sum(hits) / len(hits)) == 71)
check("S08: candidate differs from the member record (exact OUT under exact match)", cand != member)
check("S08: 12 of 13 word positions agree; only position 12 differs",
      [i for i in range(13) if cand[i] != member[i]] == [11])
# S35 window figure: 13 word cells x = 110 + 60 i (w 60, y 20, h 44); cell 12 red.
# Window k (k = 0..6) covers cells k..k+6: x = 110 + 60 k, w = 420, y = 84 + 24 k, h = 16;
# blue if found in the member record, grey otherwise.
FRAG["S35 windows"] = "\n".join(
    f'<rect x="{110 + 60 * k}" y="{84 + 24 * k}" width="420" height="16" rx="4" '
    f'fill="{"#003876" if hits[k] else "#b8c0c8"}"/>' for k in range(7))
check("S35: windows 1-5 found, windows 6-7 (which contain word 12) not found",
      hits == [True] * 5 + [False] * 2 and all(k <= 11 <= k + 6 for k in (5, 6)))

# ---------------------------------------------------------------------------
# S43: zero observed false positives under a positive population FPR
# ---------------------------------------------------------------------------
p0 = (1 - 0.001) ** 1000
check("S43: P(0 false positives in 1000 independent OUT records | FPR = .001) = 0.368 (3 d.p.)",
      round(p0, 3) == 0.368)

# ---------------------------------------------------------------------------
# Generated fragments appear verbatim in the deck; structure
# ---------------------------------------------------------------------------
here = os.path.dirname(os.path.abspath(__file__))
deck = os.path.join(here, "..", "w11-llm-membership.html")
note = os.path.join(here, "..", "w11-llm-membership-note.html")
if os.path.exists(deck) and os.path.exists(note):
    dtxt = open(deck, encoding="utf-8").read()
    ntxt = open(note, encoding="utf-8").read()
    for k_, v_ in FRAG.items():
        if k_.startswith("S19"):
            ok = f'points="{v_}"' in dtxt
        else:
            ok = all(line in dtxt for line in v_.split("\n"))
        check(f"figure: generated fragment '{k_}' occurs verbatim in the deck", ok)
    check("figure: Duan Figure 4 crop referenced", 'src="figs/duan2024-fig4.png"' in dtxt
          and os.path.exists(os.path.join(here, "..", "figs", "duan2024-fig4.png")))
    did = re.findall(r"<!-- (S\d+[a-z0-9]*) — ", dtxt)
    nid = re.findall(r"<!-- (S\d+[a-z0-9]*) — ", ntxt)
    nslides = len(re.findall(r'<div class="slide[ "]', dtxt))
    check(f"structure: deck comment IDs == note comment IDs ({len(did)} each)", did == nid)
    check(f"structure: one comment ID per slide ({nslides} slides)", len(did) == nslides)
    check("structure: plan IDs S01..S50 all present in order (splits keep their parent ID)",
          [re.match(r"S(\d+)", i).group(1) for i in did if re.fullmatch(r"S\d+[a-z]?\d*", i)]
          and sorted(set(int(re.match(r"S(\d+)", i).group(1)) for i in did)) == list(range(1, 51))
          and [int(re.match(r"S(\d+)", i).group(1)) for i in did] == sorted(int(re.match(r"S(\d+)", i).group(1)) for i in did))
    check("structure: data-slide-id sequence == comment IDs in deck and note", (lambda I, C: I(dtxt) == C(dtxt) and I(ntxt) == C(ntxt) and I(dtxt) == I(ntxt) and len(I(dtxt)) > 0)(lambda t: re.findall(r'data-slide-id="([^"]+)"', t), lambda t: re.findall(r'<!-- (S\d+[a-z0-9]*) — ', t)))
    dt = re.findall(r"<!-- S\d+[a-z0-9]* — (.*?) -->", dtxt)
    nt = re.findall(r"<!-- S\d+[a-z0-9]* — (.*?) -->", ntxt)
    check("structure: deck and note comment titles match", dt == nt)
    mm = re.search(r'id="slideNum">1 / (\d+)<', dtxt)
    check("structure: slide counter total equals slide count", bool(mm) and int(mm.group(1)) == nslides)
    paces = re.findall(r'<p class="pace">(.*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', ntxt)
    heads = re.findall(r"<h2>(\d+)\. ", ntxt)
    check("structure: one pace line and one numbered heading per article, numbered 1..N",
          len(paces) == len(nid) and heads == [str(i) for i in range(1, len(nid) + 1)])
    plan = {"Membership setting": F(20), "Sequence-loss score": F(30), "Token-level score": F(25),
            "Matched evaluation": F(35), "Synthesis": F(10)}
    sums, run, elapsed_ok = {}, F(0), True
    for sec, mins, el in paces:
        run += F(mins)
        sums[sec] = sums.get(sec, F(0)) + F(mins)
        elapsed_ok &= (F(el) == run)
    check(f"structure: section budgets equal the plan {dict((k, float(v)) for k, v in sums.items())}", sums == plan)
    check("structure: elapsed column is cumulative and ends at 120", elapsed_ok and run == 120)
    order = []
    for sec, _, _ in paces:
        if not order or order[-1] != sec:
            order.append(sec)
    check("structure: sections appear once each, in plan order", order == list(plan))
else:
    check("structure: deck and note files exist", False)

if "--plots" in sys.argv:
    for k_, v_ in FRAG.items():
        print(f"\n[{k_}]\n{v_}")

print("ALL PASS" if fails == 0 else f"{fails} FAILED")
sys.exit(1 if fails else 0)
