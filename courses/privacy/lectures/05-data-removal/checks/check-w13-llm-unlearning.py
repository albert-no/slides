"""P3 checks for w13-llm-unlearning.html (+ note): formulas, toy weights, plotted shapes, structure.

Run from the repo root:
    python3 -I courses/privacy/lectures/05-data-removal/checks/check-w13-llm-unlearning.py
    python3 -I courses/privacy/lectures/05-data-removal/checks/check-w13-llm-unlearning.py --plots
The second form also prints every generated SVG fragment.

What is verified:
  * E09 derivative (S17-S21): softplus' = sigmoid, chain rule factor 2/beta * sigmoid * beta,
    w = 2 sigmoid(beta r) = 2 q^beta / (1 + q^beta), by finite differences on a scalar
    toy p_theta = sigmoid(theta) with fixed p_ref, and symbolically if sympy is importable.
  * Range 0 < w < 2, w = 1 at r = 0, w < 1 below the reference, w -> 0 as the ratio -> 0.
  * E10 toy (S22-S23): beta = 1, p_ref = 2/5, p = 1/10, 2/5, 4/5 -> ratios 1/4, 1, 2 and
    weights 2/5, 1, 4/3 (exact fractions); curve w(r) = 2/(1 + e^{-r}) on [-ln 4, ln 2].
  * S24: at ratio 1/4, w = 2/(1 + 4^beta): beta = 2 -> 2/17, beta = 1 -> 2/5, beta -> 0 -> 1;
    w -> 1 as beta -> 0 at fixed r; raw-loss constant (2/beta) log 2 diverges (note).
  * S13: one-example first-order change of log p under a descent step on L_GA is
    -eta ||grad log p||^2 <= 0 (checked on the scalar toy, small eta).
  * S21/S25 cancellation illustration: gradients v and -v with weights 2/5 and 4/3:
    GA average 0, NPO average (2/5 - 4/3)/2 v = -(7/15) v, nonzero.
  * S26 pointwise inequality ||E[w g]|| <= E[w ||g||] <= 2 E||g|| on random vectors.
  * E10 note sanity check: logistic p = sigmoid(theta): d log p / d theta = 1 - p <= 1.
  * E11/E12 counts (S29): 200 x 20 = 4000 QA; Forget05 = 5% of authors = 10 authors = 200 QA.
  * Every generated SVG fragment (bars, curve, marks, author grid) occurs verbatim in the
    deck. Overlay label placement is checked on the render, not here.
  * Figure assets exist and are referenced (raster crops are checked visually, not here).
  * Structure: deck comment IDs == note comment IDs, titles match, slide counter,
    numbered articles, section budgets equal the plan, elapsed time ends at 120.
  * Per-row timing: minutes of split pages (S04a/b, S20a/b, S32a/b, S33a/b) summed per parent
    ID equal plan-v2's row minutes for every row S01-S53.
  * Hygiene (review r1 F11): no leaked check stdout (PASS/FAIL/ALL PASS/N FAILED lines),
    no "slide slide", no orphan entity fragments (ldquo; etc. without &) in deck or note.
  * Review r1 wording guards: S32a shows a 3 x 3 set-by-metric table and the ROUGE-L
    definition on main; NPO/TOFU expanded on main; S38 finding title.
"""
import math
import os
import random
import re
import sys
from fractions import Fraction as F

fails = 0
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


def sigmoid(u):
    return 1.0 / (1.0 + math.exp(-u))


def softplus(u):
    return math.log1p(math.exp(u))


# ---------------------------------------------------------------------------
# E09: softplus derivative and chain rule
# ---------------------------------------------------------------------------
h = 1e-6
ok = all(close((softplus(u + h) - softplus(u - h)) / (2 * h), sigmoid(u), 1e-8)
         for u in [-5, -1.3, 0, 0.7, 4])
check("S19: d/du log(1+e^u) = e^u/(1+e^u) = sigmoid(u) (finite differences, tol 1e-8)", ok)
check("S19: sigmoid(u) in (0,1) on a grid", all(0 < sigmoid(u / 10) < 1 for u in range(-80, 81)))

# scalar toy: p_theta = sigmoid(theta), fixed p_ref; L(theta) = (2/beta) softplus(beta log(p/p_ref))
def L_npo(theta, beta, pref):
    return (2 / beta) * softplus(beta * math.log(sigmoid(theta) / pref))


def grad_npo_formula(theta, beta, pref):
    p = sigmoid(theta)
    w = 2 * sigmoid(beta * math.log(p / pref))
    return w * (1 - p)  # d log p / d theta = 1 - p for p = sigmoid(theta)


ok = True
for beta in [0.3, 1.0, 2.5]:
    for pref in [0.2, 0.4, 0.9]:
        for th in [-3.0, -0.5, 0.0, 1.2]:
            num = (L_npo(th + h, beta, pref) - L_npo(th - h, beta, pref)) / (2 * h)
            ok &= close(num, grad_npo_formula(th, beta, pref), 1e-6)
check("S20-S21: grad L_NPO = w * grad log p, w = 2 sigmoid(beta r) (scalar toy, 36 cases, tol 1e-6)", ok)

ok = True
for beta in [0.5, 1.0, 3.0]:
    for q in [0.01, 0.25, 1.0, 2.0, 7.0]:
        ok &= close(2 * sigmoid(beta * math.log(q)), 2 * q ** beta / (1 + q ** beta), 1e-12)
check("S21: 2 sigmoid(beta r) = 2 q^beta/(1+q^beta) with q = p/p_ref", ok)

try:
    import sympy as sp
    u, b, lp, lr = sp.symbols("u beta lp lr", real=True)
    sp_ok = sp.simplify(sp.diff(sp.log(1 + sp.exp(u)), u) - sp.exp(u) / (1 + sp.exp(u))) == 0
    expr = (2 / b) * sp.log(1 + sp.exp(b * (lp - lr)))
    sp_ok &= sp.simplify(sp.diff(expr, lp) - 2 * sp.exp(b * (lp - lr)) / (1 + sp.exp(b * (lp - lr)))) == 0
    sp_ok &= sp.diff(expr, lr).subs(lr, lr) != 0  # reference enters; it is held fixed in theta
    check("S19-S21 (sympy): softplus derivative and d/d(log p) of the NPO term = 2 sigmoid(beta r)", sp_ok)
except ImportError:
    print("INFO sympy not importable; symbolic check skipped (finite differences above cover it)")

check("S18: -log sigmoid(-u) = log(1+e^u) (paper's form equals the softplus form)",
      all(close(-math.log(sigmoid(-u)), softplus(u), 1e-12) for u in [-6, -1, 0, 2.5, 8]))

# S16 schematic arrows: beta = 1, ratios 1, 1/4, 1/16 -> w = 1, 2/5, 2/17; NPO arrow length 150 w,
# GA arrow length 150 (weight 1). Columns at x = 140, 280, 420 (GA) and 680, 820, 960 (NPO).
s16_w = [2 * q / (1 + q) for q in [F(1), F(1, 4), F(1, 16)]]
check("S16: ratios 1, 1/4, 1/16 give w = 1, 2/5, 2/17 (beta = 1)", s16_w == [F(1), F(2, 5), F(2, 17)])
def arrow(x, L, col):
    y2 = 80 + L
    return (f'<rect x="{x - 7}" y="80" width="14" height="{f1(L)}" fill="{col}"/>\n'
            f'<polygon points="{x - 18},{f1(y2)} {x + 18},{f1(y2)} {x},{f1(y2 + 24)}" fill="{col}"/>')
FRAG["S16 arrows"] = "\n".join([arrow(x, 150, "#5a6673") for x in (140, 280, 420)]
                               + [arrow(x, 150 * float(w), "#d94040") for x, w in zip((680, 820, 960), s16_w)])

ws = [2 * sigmoid(1.0 * r / 10) for r in range(-200, 201)]
check("S23: 0 < w < 2 on r in [-20, 20] (beta = 1)", all(0 < w < 2 for w in ws))
check("S17/S23: w = 1 at r = 0 for beta in {0.1, 1, 5}", all(close(2 * sigmoid(b_ * 0), 1, 1e-15) for b_ in [0.1, 1, 5]))
check("S16/S23: w < 1 for r < 0 (below the reference)", all(2 * sigmoid(r / 10) < 1 for r in range(-200, 0)))
check("S23: w -> 0 as ratio -> 0 (w(1e-12) < 1e-11, beta = 1)", 2 * sigmoid(math.log(1e-12)) < 1e-11)

# ---------------------------------------------------------------------------
# E10 toy: beta = 1, p_ref = 2/5
# ---------------------------------------------------------------------------
pref = F(2, 5)
ps = [F(1, 10), F(2, 5), F(4, 5)]
ratios = [p / pref for p in ps]
wts = [2 * q / (1 + q) for q in ratios]  # beta = 1: w = 2q/(1+q)
check("S22: ratios p/p_ref = 1/4, 1, 2", ratios == [F(1, 4), F(1), F(2)])
check("S22: weights 2/5, 1, 4/3 (exact)", wts == [F(2, 5), F(1), F(4, 3)])
check("S22: decimals 0.40, 1.00, 1.33", [round(float(w), 2) for w in wts] == [0.40, 1.00, 1.33])
check("S22: float path 2 sigmoid(ln q) agrees", all(close(2 * sigmoid(math.log(float(q))), float(w), 1e-12)
                                                   for q, w in zip(ratios, wts)))
check("S23: marked r = -ln 4, 0, ln 2", [math.log(float(q)) for q in ratios] == [-math.log(4), 0.0, math.log(2)])

# S22 bars: viewBox 1000 x 380, baseline Y = 320, Y = 320 - 130 w; bars x = 170, 420, 670 (w 140).
def s22_frag():
    out = []
    for i, w in enumerate(wts):
        hgt = 130 * float(w)
        out.append(f'<rect x="{170 + 250 * i}" y="{f1(320 - hgt)}" width="140" height="{f1(hgt)}" fill="#003876"/>')
    return "\n".join(out)


FRAG["S22 bars"] = s22_frag()

# S23 curve: r in [-ln4, ln2]; X = 140 + 720 (r + ln4)/ln8, Y = 330 - 130 w; 25 samples.
rmin, rmax = -math.log(4), math.log(2)
X = lambda r: 140 + 720 * (r - rmin) / (rmax - rmin)
Y = lambda w: 330 - 130 * w
pts = []
for k in range(25):
    r = rmin + (rmax - rmin) * k / 24
    pts.append(f"{f1(X(r))},{f1(Y(2 * sigmoid(r)))}")
FRAG["S23 curve"] = " ".join(pts)
marks = []
for q, w in zip(ratios, wts):
    r = math.log(float(q))
    marks.append(f'<circle cx="{f1(X(r))}" cy="{f1(Y(float(w)))}" r="10" fill="#d94040"/>')
FRAG["S23 marks"] = "\n".join(marks)
check("S23: curve endpoints are w(-ln4) = 0.4 and w(ln2) = 4/3", close(2 * sigmoid(rmin), 0.4, 1e-12)
      and close(2 * sigmoid(rmax), 4 / 3, 1e-12))
check("S23: r = 0 maps to X = 620 (ln4/ln8 = 2/3 of the axis)", close(X(0.0), 140 + 720 * 2 / 3, 1e-9))

# ---------------------------------------------------------------------------
# S24: beta dependence at ratio 1/4
# ---------------------------------------------------------------------------
def w_quarter(beta):
    return 2 / (1 + 4 ** beta)


check("S24: ratio 1/4: w = 2/(1+4^beta) equals 2 sigmoid(beta ln(1/4))",
      all(close(w_quarter(b_), 2 * sigmoid(b_ * math.log(0.25)), 1e-12) for b_ in [0.01, 0.5, 1, 2]))
check("S24: beta = 2 -> 2/17 = 0.118 (3 d.p.); beta = 1 -> 2/5", F(2, 1 + 4 ** 2) == F(2, 17)
      and round(2 / 17, 3) == 0.118 and F(2, 1 + 4) == F(2, 5))
check("S24: beta -> 0 at fixed r gives w -> 1 (beta = 1e-8, r in {-3, 2})",
      all(close(2 * sigmoid(1e-8 * r), 1, 1e-7) for r in [-3, 2]))
check("S24 note: additive constant (2/beta) log 2 diverges as beta -> 0 (> 1e6 at beta = 1e-6)",
      (2 / 1e-6) * math.log(2) > 1e6)
# Raw loss minus that constant tends to E log(p/p_ref): check one example numerically.
p_, pr_ = 0.3, 0.6
b_ = 1e-6
check("S24 note: (2/beta)[softplus(beta r) - log 2] -> r as beta -> 0 (tol 1e-5)",
      close((2 / b_) * (softplus(b_ * math.log(p_ / pr_)) - math.log(2)), math.log(p_ / pr_), 1e-5))

# ---------------------------------------------------------------------------
# S13: first-order sign of one descent step on L_GA, one example
# ---------------------------------------------------------------------------
ok = True
for th in [-2.0, 0.0, 1.5]:
    g = 1 - sigmoid(th)  # grad log p
    eta = 1e-4
    new = th - eta * g  # descent on L_GA = log p
    dlog = math.log(sigmoid(new)) - math.log(sigmoid(th))
    ok &= dlog < 0 and close(dlog, -eta * g * g, 1e-7)
check("S13: one-example descent step on L_GA lowers log p; change ~ -eta ||grad||^2 (tol 1e-7)", ok)

# ---------------------------------------------------------------------------
# S21/S25: cancellation illustration
# ---------------------------------------------------------------------------
ga = (F(1) + F(-1)) / 2
npo = (F(2, 5) * 1 + F(4, 3) * (-1)) / 2
check("S25: gradients v, -v: GA average 0; NPO average (2/5 - 4/3)/2 = -7/15 (nonzero)",
      ga == 0 and npo == F(-7, 15))

# S26: pointwise inequality on random vectors
random.seed(13)
ok = True
for _ in range(200):
    m = random.randint(1, 6)
    gs = [[random.gauss(0, 1) for _ in range(3)] for _ in range(m)]
    w_ = [2 * sigmoid(random.uniform(-5, 5)) for _ in range(m)]
    avg = [sum(w_[i] * gs[i][j] for i in range(m)) / m for j in range(3)]
    lhs = math.sqrt(sum(a * a for a in avg))
    mid = sum(w_[i] * math.sqrt(sum(x * x for x in gs[i])) for i in range(m)) / m
    rhs = 2 * sum(math.sqrt(sum(x * x for x in gs[i])) for i in range(m)) / m
    ok &= lhs <= mid + 1e-12 and mid <= rhs + 1e-12
check("S26: ||E[w g]|| <= E[w ||g||] <= 2 E||g|| (200 random cases)", ok)

# E10 note: logistic scalar
check("S26 note: p = sigmoid(theta): d log p/d theta = 1 - p <= 1, even as p -> 0",
      all(close((math.log(sigmoid(t + h)) - math.log(sigmoid(t - h))) / (2 * h), 1 - sigmoid(t), 1e-6)
          and 1 - sigmoid(t) <= 1 for t in [-20, -5, 0, 3]))

# ---------------------------------------------------------------------------
# S29: TOFU counts (E11/E12)
# ---------------------------------------------------------------------------
authors, qa = 200, 20
check("S29: 200 authors x 20 QA = 4000 QA pairs", authors * qa == 4000)
check("S29: Forget05 = 5% of 200 authors = 10 authors = 200 QA pairs",
      F(5, 100) * authors == 10 and 10 * qa == 200)
check("S29: retain side 190 authors = 3800 QA pairs", (authors - 10) * qa == 3800)

# S29 grid: 20 columns x 10 rows, cell 34, step 40, x = 40 + 40c, y = 10 + 40r;
# last 10 cells of row 9 red (illustrative position of the 10 forget authors).
cells = []
for r in range(10):
    for c in range(20):
        red = (r == 9 and c >= 10)
        cells.append(f'<rect x="{40 + 40 * c}" y="{10 + 40 * r}" width="34" height="34" rx="4" fill="{"#d94040" if red else "#c9d3e0"}"/>')
check("S29 grid: 200 cells, 10 red", len(cells) == 200 and sum('#d94040' in c for c in cells) == 10)
FRAG["S29 grid"] = "\n".join(cells)

# ---------------------------------------------------------------------------
# Generated fragments appear verbatim in the deck; structure
# ---------------------------------------------------------------------------
here = os.path.dirname(os.path.abspath(__file__))
deck = os.path.join(here, "..", "w13-llm-unlearning.html")
note = os.path.join(here, "..", "w13-llm-unlearning-note.html")
if os.path.exists(deck) and os.path.exists(note):
    dtxt = open(deck, encoding="utf-8").read()
    ntxt = open(note, encoding="utf-8").read()
    for k_, v_ in FRAG.items():
        if k_ == "S23 curve":
            ok = f'points="{v_}"' in dtxt
        else:
            ok = all(line in dtxt for line in v_.split("\n"))
        check(f"figure: generated fragment '{k_}' occurs verbatim in the deck", ok)
    for fig in ["tofu2024-fig1.png", "npo2024-fig2-utility.png", "npo2024-fig2-forget.png"]:
        check(f"figure: {fig} referenced and present", f'src="figs/{fig}"' in dtxt
              and os.path.exists(os.path.join(here, "..", "figs", fig)))
    check("figure: archive npo-ga-collapse.png not used", "npo-ga-collapse" not in dtxt)
    check("notation: no \\epsilon, no bare \\sigma( in the deck", "\\epsilon" not in dtxt and "\\sigma(" not in dtxt)
    check("structure: data-slide-id sequence == comment IDs in deck and note", (lambda I, C: I(dtxt) == C(dtxt) and I(ntxt) == C(ntxt) and I(dtxt) == I(ntxt) and len(I(dtxt)) > 0)(lambda t: re.findall(r'data-slide-id="([^"]+)"', t), lambda t: re.findall(r'<!-- (S\d+[a-z0-9]*) — ', t)))
    did = re.findall(r"<!-- (S\d+[a-z0-9]*) — ", dtxt)
    nid = re.findall(r"<!-- (S\d+[a-z0-9]*) — ", ntxt)
    nslides = len(re.findall(r'<div class="slide[ "]', dtxt))
    check(f"structure: deck comment IDs == note comment IDs ({len(did)} each)", did == nid)
    check(f"structure: one comment ID per slide ({nslides} slides)", len(did) == nslides)
    check(f"structure: one article per note comment ({len(re.findall(r'<article', ntxt))})",
          len(re.findall(r"<article", ntxt)) == len(nid))
    base = [int(re.match(r"S(\d+)", i).group(1)) for i in did]
    check("structure: plan IDs S01..S53 all present in order (splits keep their parent ID)",
          sorted(set(base)) == list(range(1, 54)) and base == sorted(base) and len(set(did)) == len(did))
    dt = re.findall(r"<!-- S\d+[a-z0-9]* — (.*?) -->", dtxt)
    nt = re.findall(r"<!-- S\d+[a-z0-9]* — (.*?) -->", ntxt)
    check("structure: deck and note comment titles match", dt == nt)
    h2s = re.findall(r"<h2>\d+\. (.*?)</h2>", ntxt)
    check("structure: note h2 titles equal the comment titles", h2s == nt)
    mm = re.search(r'id="slideNum">1 / (\d+)<', dtxt)
    check("structure: slide counter total equals slide count", bool(mm) and int(mm.group(1)) == nslides)
    paces = re.findall(r'<p class="pace">(.*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', ntxt)
    heads = re.findall(r"<h2>(\d+)\. ", ntxt)
    check("structure: one pace line and one numbered heading per article, numbered 1..N",
          len(paces) == len(nid) and heads == [str(i) for i in range(1, len(nid) + 1)])
    plan = {"Forgetting and retention": F(20), "GA and NPO": F(40), "One TOFU benchmark": F(30),
            "Limits and evaluation": F(20), "Synthesis": F(10)}
    sums, run, elapsed_ok = {}, F(0), True
    for sec, mins, el in paces:
        run += F(mins)
        sums[sec] = sums.get(sec, F(0)) + F(mins)
        elapsed_ok &= (F(el) == run)
    check(f"structure: section budgets equal the plan {dict((k, float(v)) for k, v in sums.items())}", sums == plan)
    check("structure: elapsed column is cumulative and ends at 120", elapsed_ok and run == 120)
    plan_rows = {"S01": ".5", "S02": ".5", "S03": ".5", "S04": "3", "S05": "2.5", "S06": "3", "S07": "3",
                 "S08": "3", "S09": "2.5", "S10": "1.5", "S11": ".5", "S12": "3", "S13": "3", "S14": "2",
                 "S15": "2", "S16": "2", "S17": "3", "S18": "3", "S19": "2", "S20": "3", "S21": "3",
                 "S22": "2.5", "S23": "2", "S24": "2", "S25": "3", "S26": "3", "S27": "1", "S28": ".5",
                 "S29": "3", "S30": "2", "S31": "3", "S32": "3", "S33": "3", "S34": "3", "S35": "2",
                 "S36": "2", "S37": "2.5", "S38": "2.5", "S39": "2", "S40": "1.5", "S41": ".5", "S42": "3",
                 "S43": "3", "S44": "3", "S45": "3", "S46": "3", "S47": "2.5", "S48": "2", "S49": ".5",
                 "S50": "3", "S51": "3", "S52": "3", "S53": ".5"}
    row_sum = {}
    for sid, (_, mins, _) in zip(nid, paces):
        key = re.match(r"S\d+", sid).group(0)
        row_sum[key] = row_sum.get(key, F(0)) + F(mins)
    bad = [k for k in plan_rows if row_sum.get(k) != F(plan_rows[k])]
    check(f"structure: per-row minutes (splits summed by parent ID) equal plan-v2 for all {len(plan_rows)} rows"
          + (f" -- mismatches {bad}" if bad else ""), not bad and set(row_sum) == set(plan_rows))
    order = []
    for sec, _, _ in paces:
        if not order or order[-1] != sec:
            order.append(sec)
    check("structure: sections appear once each, in plan order", order == list(plan))
    check("note: intro states 120 minutes and the five subtotals",
          all(s in ntxt for s in ["120 minutes", "Forgetting and retention", "20 min", "40 min", "30 min", "10 min"]))
    for lbl, txt in (("note", ntxt), ("deck", dtxt)):
        check(f"{lbl}: no orphan entity fragments",
              not re.search(r"(?<!&)\b(ldquo|rdquo|lsquo|rsquo|mdash|ndash|middot|sect|asymp|times|rarr|darr);", txt)
              and "&amp;mdash;" not in txt)
        check(f"{lbl}: no leaked check stdout or doubled words ('slide slide')",
              not re.search(r"^\s*(PASS |FAIL |ALL PASS|\d+ FAILED|INFO )", txt, re.M)
              and not re.search(r"\b([A-Za-z]{2,}) \1\b", re.sub(r"<[^>]+>|\$[^$]*\$", " ", txt).replace("&nbsp;", " ")))
        check(f"{lbl}: no control characters (e.g. TeX \\t/\\f eaten as escapes)",
              not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", txt) and "\t" not in txt.split("<body")[-1])
    s32a = dtxt[dtxt.index('data-slide-id="S32a"'):dtxt.index('data-slide-id="S32b"')]
    check("S32a: 3 x 3 table (3 metric headers, 3 set rows, 9 marks) and ROUGE-L definition in body",
          s32a.count("<th>") == 4 and s32a.count('class="lu-rh"') == 3 and s32a.count("&#10003;") == 9
          and "longest-common-subsequence overlap with the reference answer" in s32a.split('class="cite"')[0])
    check("main: NPO and TOFU expanded at first substantive use (S06, S29)",
          "Negative Preference Optimization" in dtxt[dtxt.index('data-slide-id="S06"'):dtxt.index('data-slide-id="S07"')]
          and "Task of Fictitious Unlearning" in dtxt[dtxt.index('data-slide-id="S29"'):dtxt.index('data-slide-id="S30"')])
    check("S38: finding title", "<h2>NPO's Reported P-Value Rises Here</h2>" in dtxt)
else:
    check("structure: deck and note files exist", False)

if "--plots" in sys.argv:
    for k_, v_ in FRAG.items():
        print(f"\n[{k_}]\n{v_}")

print("ALL PASS" if fails == 0 else f"{fails} FAILED")
sys.exit(1 if fails else 0)
