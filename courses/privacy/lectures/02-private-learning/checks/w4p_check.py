"""P2 fact checks for courses/privacy/lectures/02-private-learning/w04-problems.html.

Historical source: courses/privacy/exam/hw2.tex, Problem 3 "Regression" (prompt lines 148-167,
original solution lines 169-184). Evidence: E11 (corrected solution, illustrative numbers), E01.

Run from the repo root:  python3 -I courses/privacy/lectures/02-private-learning/checks/w4p_check.py
Exact arithmetic uses fractions; prints PASS lines and ends with ALL PASS.
"""
import itertools
import random
import re
from fractions import Fraction as F
from pathlib import Path

HERE = Path("courses/privacy/lectures/02-private-learning")
DECK = HERE / "w04-problems.html"
NOTE = HERE / "w04-problems-note.html"
fails = 0


def check(cond, msg):
    global fails
    if cond:
        print("PASS", msg)
    else:
        fails += 1
        print("FAIL", msg)


def sxy(rows):
    return sum(x * y for x, y in rows)


def sxx(rows):
    return sum(x * x for x, _ in rows)


def clip(t, b):
    return max(-b, min(b, t))


# ---- (a) unbounded slope sensitivity: D=((b,0),(0,0),..), D_u=((u,b),(0,0),..) ----
ok = True
for b in [F(1, 10), F(1, 2), F(1), F(3), F(10)]:
    for n in [1, 2, 5]:
        for k in [1, 2, 4, 10, 1000]:
            u = b / k                                    # 0 < u <= b
            D = [(b, F(0))] + [(F(0), F(0))] * (n - 1)
            Du = [(u, b)] + [(F(0), F(0))] * (n - 1)
            ok &= all(-b <= c <= b for r in D + Du for c in r)          # legal domain
            ok &= sum(r != s for r, s in zip(D, Du)) == 1                # one replaced row
            ok &= sxx(D) == b * b > 0 and sxx(Du) == u * u > 0           # both denominators positive
            ok &= sxy(D) == 0 and sxy(Du) == u * b
            ok &= sxy(D) / sxx(D) == 0 and sxy(Du) / sxx(Du) == b / u == k
check(ok, "(a) D, D_u legal for every b>0, neighbours, Sxx>0 both, slopes 0 and b/u = k (unbounded in k)")
check(F(1) > F(1, 2), "(a) original row (1,0) leaves [-b,b] for b=1/2: correction needed when b<1")

# ---- (b) sensitivities on a grid including endpoints ----
ok_p = ok_s = True
for b in [F(1, 2), F(1), F(3)]:
    grid = [b * F(k, 4) for k in range(-4, 5)]
    prods = [x * y for x in grid for y in grid]
    sqs = [x * x for x in grid]
    ok_p &= max(prods) - min(prods) == 2 * b * b and max(prods) == b * b and min(prods) == -b * b
    ok_p &= b * b - (b * -b) == 2 * b * b                              # (b,b) vs (b,-b)
    ok_s &= max(sqs) - min(sqs) == b * b and min(sqs) == 0
    ok_s &= b * b - 0 == b * b                                         # x=b vs x=0
    # neighbour differences never exceed the bounds (replace row 1 of a 3-row dataset)
    rest = [(grid[1], grid[6]), (grid[3], grid[0])]
    for r1 in itertools.product(grid, grid):
        for r2 in itertools.product(grid, grid):
            D, Dp = [r1] + rest, [r2] + rest
            ok_p &= abs(sxy(D) - sxy(Dp)) <= 2 * b * b
            ok_s &= abs(sxx(D) - sxx(Dp)) <= b * b
check(ok_p, "(b) Delta Sxy = 2b^2, attained by (b,b) vs (b,-b); grid neighbours never exceed it")
check(ok_s, "(b) Delta Sxx = b^2 (not 2b^2), attained by x=0 vs x=b; grid neighbours never exceed it")

# ---- (c) clipping preserves neighbours and the sensitivity bounds on R^2 ----
random.seed(4)
ok = True
for _ in range(3000):
    b = F(random.randint(1, 20), random.randint(1, 10))
    n = random.randint(1, 6)
    D = [(F(random.randint(-10**6, 10**6), 997), F(random.randint(-10**6, 10**6), 991)) for _ in range(n)]
    i = random.randrange(n)
    Dp = list(D)
    Dp[i] = (F(random.randint(-10**9, 10**9), 7), F(random.randint(-10**9, 10**9), 3))
    cD = [(clip(x, b), clip(y, b)) for x, y in D]
    cDp = [(clip(x, b), clip(y, b)) for x, y in Dp]
    ok &= sum(r != s for r, s in zip(cD, cDp)) <= 1
    ok &= abs(sxy(cD) - sxy(cDp)) <= 2 * b * b and abs(sxx(cD) - sxx(cDp)) <= b * b
check(ok, "(c) clipped neighbours differ in <=1 row; |dA|<=2b^2, |dB|<=b^2 for unbounded real inputs (3000 random)")

# ---- (c) noise scales, equal and general split ----
ok = True
for b in [F(1, 3), F(1), F(5)]:
    for eps in [F(1, 10), F(1), F(2), F(7)]:
        ok &= (2 * b * b) / (eps / 2) == 4 * b * b / eps
        ok &= (b * b) / (eps / 2) == 2 * b * b / eps
        for a in [F(1, 5), F(1, 2), F(3, 4)]:
            s_xx = (b * b) / (a * eps)                 # Sxx gets alpha*eps
            s_xy = (2 * b * b) / ((1 - a) * eps)       # Sxy gets (1-alpha)*eps (corrected)
            ok &= a * eps + (1 - a) * eps == eps
            if a == F(1, 2):
                ok &= s_xx == 2 * b * b / eps and s_xy == 4 * b * b / eps
            # the original second scale 2b^2/(1-alpha) differs whenever eps != 1
            if eps != 1:
                ok &= (2 * b * b) / (1 - a) != s_xy
check(ok, "(c) scales Lap(4b^2/eps), Lap(2b^2/eps); general split alpha; original 2b^2/(1-alpha) misses eps")

# ---- Laplace density-ratio bound for the two releases (pure DP, half budget each) ----
ok = True
b, eps = F(1), F(2)
for sens, scale in [(2 * b * b, 4 * b * b / eps), (b * b, 2 * b * b / eps)]:
    # log density ratio (|z-a'|-|z-a|)/scale <= |a-a'|/scale <= sens/scale = eps/2
    ok &= sens / scale == eps / 2
    for z in [F(k, 4) for k in range(-40, 41)]:
        for a, ap in [(F(0), sens), (sens / 3, -sens / 2), (F(1, 7), F(1, 7))]:
            if abs(a - ap) <= sens:
                ok &= (abs(z - ap) - abs(z - a)) / scale <= eps / 2
check(ok, "Laplace: each release has log density ratio <= eps/2; total eps by composition")

# ---- denominator floor ----
ok = True
for tau in [F(1, 100), F(1, 2), F(3)]:
    for Bt in [F(-50), F(-1), F(0), F(1, 1000), tau, F(10)]:
        ok &= max(Bt, tau) >= tau > 0
check(ok, "fallback: max(B~, tau) >= tau > 0 for every B~ (ratio always defined)")

# ---- illustrative realization (E11) ----
b, eps, tau = F(1), F(2), F(1, 2)
rows = [(F(1), F(1)), (F(1, 2), F(1))]
crow = [(clip(x, b), clip(y, b)) for x, y in rows]
A, B = sxy(crow), sxx(crow)
check(crow == rows, "example: rows (1,1),(0.5,1) unchanged by clipping at b=1")
check(A == F(3, 2) and B == F(5, 4) and A / B == F(6, 5), "example: A=1.5, B=1.25, clipped OLS A/B=1.2")
check(4 * b * b / eps == 2 and 2 * b * b / eps == 1, "example: noise scales Lap(2) for A, Lap(1) for B")
At, Bt = A + F(1, 2), B - 1
check(At == 2 and Bt == F(1, 4), "example: chosen draws +0.5, -1 give A~=2, B~=0.25")
check(At / max(Bt, tau) == 4 and At / Bt == 8, "example: stabilized slope 2/max(0.25,0.5)=4 (unfloored ratio would be 8)")

# ---- figure coordinates ----
deck = DECK.read_text()
# S07 panels: half-width 130 px = b, u = b/4
check(270 + 130 == 400 and 810 + 130 / 4 == 842.5 and 190 - 130 == 60,
      "S07 figure: (b,0)->(400,190), (u,b)=(b/4,b)->(842.5,60)")
check('cx="400" cy="190"' in deck and 'cx="842.5" cy="60"' in deck, "S07 figure: circles at computed coordinates")
px = lambda v: 500 + 300 * v                                   # v in units of b^2
check((px(-1), px(0), px(1)) == (200, 500, 800), "S13/S14 number line: -b^2,0,b^2 -> 200,500,800")
check('x="200" y="100" width="600"' in deck and 'x="500" y="100" width="300"' in deck,
      "S13 bar [-b^2,b^2] width 600; S14 bar [0,b^2] width 300 (same scale)")

# ---- deck/note consistency ----
for token, msg in [(r"\mathrm{Lap}\Big(\frac{4b^2}{\varepsilon}\Big)", "deck shows Lap(4b^2/eps)"),
                   (r"\mathrm{Lap}\Big(\frac{2b^2}{\varepsilon}\Big)", "deck shows Lap(2b^2/eps)"),
                   (r"\max\{\tilde B,\,\tau\}", "deck shows max{B~, tau}"),
                   ("Correction:", "deck labels the scale correction on the solution slide")]:
    check(token in deck, msg)
check("\\epsilon" not in deck, "deck uses \\varepsilon only")

ids_deck = re.findall(r"<!-- (S\d+[a-z]?\d*) — ([^>]*?) -->", deck)
if NOTE.exists():
    note = NOTE.read_text()
    ids_note = re.findall(r"<!-- (S\d+[a-z]?\d*) — ([^>]*?) -->", note)
    check(ids_deck == ids_note, f"deck and note comment IDs/titles match ({len(ids_deck)} pages)")
    nslides = len(re.findall(r'<div class="slide[ "]', deck))
    check(nslides == len(ids_deck) and f"1 / {nslides}" in deck, f"slide count {nslides} = IDs = 1 / N total")
    paces = re.findall(r'<p class="pace">([^&]*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', note)
    check(len(paces) == len(ids_deck), "one pace line per article")
    tot = F(0)
    sec = {}
    ok = True
    for name, m, el in paces:
        tot += F(m)
        sec[name] = sec.get(name, F(0)) + F(m)
        ok &= abs(F(el) - tot) < F(1, 100)
    check(ok and tot == 60, f"note minutes sum to 60 and elapsed is cumulative (sum={float(tot)})")
    budgets = [F(5), F(15), F(15), F(20), F(5)]
    check(list(sec.values()) == budgets, f"section subtotals {[float(v) for v in sec.values()]} = plan 5/15/15/20/5")
    check("\\epsilon" not in note, "note uses \\varepsilon only (source quotes rendered with varepsilon)")
else:
    check(False, "note file exists")

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
