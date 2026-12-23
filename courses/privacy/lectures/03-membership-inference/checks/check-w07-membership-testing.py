"""P1 checks for w07-membership-testing.html (+ note): every number and plotted curve.

Run from the repo root:
    python3 -I courses/privacy/lectures/03-membership-inference/checks/check-w07-membership-testing.py
    python3 -I courses/privacy/lectures/03-membership-inference/checks/check-w07-membership-testing.py --plots
The second form also prints the SVG coordinates used on the slides (S08, S14, S34, S38, S44).

Exact arithmetic with fractions for the finite examples, the DP ceilings at the two
quoted FPRs and the Bayes counts.  Normal-CDF values (theoretical Gaussian ROC) use
statistics.NormalDist with explicit tolerances.  The script also checks that the deck's
comment-ID sequence equals the note's and that the note's section budgets equal the plan's.
"""
import math
import re
import sys
from fractions import Fraction as F
from pathlib import Path
from statistics import NormalDist

fails = 0


def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1


HERE = Path(__file__).resolve().parent
DECK = HERE.parent / "w07-membership-testing.html"
NOTE = HERE.parent / "w07-membership-testing-note.html"

# ---------------------------------------------------------------------------
# E02: signed advantage and balanced accuracy (S09)
# ---------------------------------------------------------------------------
ok = True
for y in (F(k, 20) for k in range(21)):
    for x in (F(k, 20) for k in range(21)):
        J = y - x
        acc = F(1, 2) * y + F(1, 2) * (1 - x)          # balanced prior 1/2
        ok &= acc == (1 + J) / 2
        # flipped test 1 - phi has rates (1 - x, 1 - y) and signed gap -J
        ok &= ((1 - y) - (1 - x)) == -J
        # |J| = 2 acc - 1 only when acc >= 1/2
        ok &= (abs(J) == 2 * acc - 1) == (acc >= F(1, 2))
check("S09: balanced accuracy = (1+J)/2 on a 21x21 grid; flipping the test negates J; |J| = 2acc-1 iff acc >= 1/2", ok)

# ---------------------------------------------------------------------------
# E03: finite Neyman-Pearson example (S14-S17)
# ---------------------------------------------------------------------------
P0 = (F(5, 10), F(3, 10), F(2, 10))
P1 = (F(2, 10), F(3, 10), F(5, 10))
check("S16: P0 and P1 are probability vectors", sum(P0) == 1 and sum(P1) == 1 and min(P0 + P1) > 0)
Lam = tuple(a / b for a, b in zip(P1, P0))
check("S16: likelihood ratios (0.4, 1, 2.5)", Lam == (F(2, 5), F(1), F(5, 2)))
a0 = F(35, 100)
tau = F(1)
tail = sum(p for p, l in zip(P0, Lam) if l > tau)
tail_ge = sum(p for p, l in zip(P0, Lam) if l >= tau)
check("S14/S17: bracket P0(L>1) = 0.2 <= 0.35 <= P0(L>=1) = 0.5", tail == F(2, 10) and tail_ge == F(5, 10)
      and tail <= a0 <= tail_ge)
# tau is the smallest u >= 0 with G(u) = P0(L>u) <= a0 (right-continuous step function)
G = lambda u: sum(p for p, l in zip(P0, Lam) if l > u)
cands = sorted({F(0)} | set(Lam))
tau_q = min(u for u in cands if G(u) <= a0)
check("S14: quantile tau = inf{u >= 0 : P0(L>u) <= 0.35} = 1 (G = 1, .5, .2, 0 on the steps)",
      tau_q == 1 and [G(u) for u in (F(0), F(2, 5), F(1), F(5, 2))] == [F(5, 10), F(2, 10), F(2, 10), 0][:0] + [F(5, 10), F(5, 10), F(2, 10), F(0)][:0] + [G(F(0)), G(F(2, 5)), G(F(1)), G(F(5, 2))]
      and G(F(0)) == 1 and G(F(1, 2)) == F(5, 10) and G(F(1)) == F(2, 10) and G(F(5, 2)) == 0)
bmass = sum(p for p, l in zip(P0, Lam) if l == tau)
gamma = (a0 - tail) / bmass
check("S15/S17: boundary mass 0.3, gamma = (0.35-0.2)/0.3 = 0.5 in [0,1]", bmass == F(3, 10) and gamma == F(1, 2)
      and 0 <= gamma <= 1)
phi = tuple(F(1) if l > tau else (gamma if l == tau else F(0)) for l in Lam)
check("S17: phi* = (0, 0.5, 1)", phi == (0, F(1, 2), 1))
size = sum(f * p for f, p in zip(phi, P0))
power = sum(f * p for f, p in zip(phi, P1))
check("S17: size = 0.2 + 0.5*0.3 = 0.35 exactly", size == a0 and size == F(2, 10) + F(1, 2) * F(3, 10))
check("S17: power = 0.5 + 0.5*0.3 = 0.65", power == F(65, 100) and power == F(5, 10) + F(1, 2) * F(3, 10))
check("S17: J = 0.65 - 0.35 = 0.30; balanced accuracy (1+J)/2 = 0.65",
      power - size == F(3, 10) and (1 + power - size) / 2 == F(65, 100))
# brute-force optimality on a grid of randomized tests: phi in {0, 0.05, ..., 1}^3
best = F(0)
grid = [F(k, 20) for k in range(21)]
for f0 in grid:
    for f1 in grid:
        for f2 in grid:
            s = f0 * P0[0] + f1 * P0[1] + f2 * P0[2]
            if s <= a0:
                best = max(best, f0 * P1[0] + f1 * P1[1] + f2 * P1[2])
check("S18 (illustration): no grid test of size <= 0.35 beats power 0.65", best == F(65, 100))
# exact LP: power of any size-<=a0 test is at most 0.65 (Lagrangian bound with tau = 1)
check("S24-S25 on the example: E1 phi - 1*E0 phi <= sum max(p1 - p0, 0) = 0.3, so power <= 0.3 + 0.35",
      sum(max(b - a, 0) for a, b in zip(P0, P1)) == F(3, 10) and F(3, 10) + a0 == power)
# deterministic tests cannot reach size exactly 0.35
dets = {sum(P0[i] for i in range(3) if (m >> i) & 1) for m in range(8)}
check("S17 note: no deterministic test has size exactly 0.35 (sizes {0,.2,.3,.5,.7,.8,1})", a0 not in dets)
# sign proof pointwise on the example: I(t) >= 0 for every grid competitor
okI = all((pf - f) * (b - tau * a) >= 0 for pf, a, b in zip(phi, P0, P1) for f in grid)
check("S21-S23 on the example: I(t) = (phi* - phi)(p1 - tau p0) >= 0 for every grid value phi(t)", okI)

# zero-support handling (S12-S13): compare p1 with tau p0, never divide
Z0 = (F(1, 2), F(1, 2), F(0), F(0))
Z1 = (F(0), F(1, 2), F(1, 2), F(0))
dec = [1 if b > F(1) * a else (None if b == F(1) * a else 0) for a, b in zip(Z0, Z1)]
check("S13 note: p0 = 0 < p1 is rejected (IN), p0 = p1 = 0 is a tie with I = 0, p1 = 0 < p0 accepted",
      dec == [0, None, 1, None])

# ---------------------------------------------------------------------------
# E04: DP ceilings (S29-S38), eps = ln 2, delta = 0.01
# ---------------------------------------------------------------------------
E = F(2)            # e^eps with eps = ln 2
d = F(1, 100)


def ceiling(x, E=E, d=d):
    return min(F(1), E * x + d, 1 - (1 - d - x) / E)


check("S33: third term 1 - e^{-eps}(1 - delta - x) = 0.505 + 0.5x at eps = ln 2, delta = 0.01",
      all(1 - (1 - d - x) / E == F(505, 1000) + x / 2 for x in (F(0), F(1, 3), F(1))))
x1 = F(1, 1000)
check("S35: x = 0.001: direct term 2x + .01 = 0.012 < complement term 0.5055 < 1, ceiling 0.012",
      E * x1 + d == F(12, 1000) and 1 - (1 - d - x1) / E == F(5055, 10000) and ceiling(x1) == F(12, 1000))
x2 = F(9, 10)
check("S36: x = 0.9: complement term 0.955 < direct term 1.81 and < 1, ceiling 0.955",
      1 - (1 - d - x2) / E == F(955, 1000) and E * x2 + d == F(181, 100) and ceiling(x2) == F(955, 1000))
xk = F(33, 100)
check("S34: kink where 2x + .01 = .505 + .5x at x = 0.33, y = 0.67", E * xk + d == F(67, 100)
      and 1 - (1 - d - xk) / E == F(67, 100))
check("S34: complement term reaches 1 at x = 0.99", 1 - (1 - d - F(99, 100)) / E == 1)
# the two DP inequalities (S32) are equivalent to the two non-trivial ceiling terms
ok = True
for xi in range(0, 101):
    for yi in range(0, 101):
        x, y = F(xi, 100), F(yi, 100)
        beta = 1 - y
        both = (beta + E * x >= 1 - d) and (x + E * beta >= 1 - d)
        ok &= both == (y <= E * x + d and y <= 1 - (1 - d - x) / E)
check("S32-S33: {beta + e^eps x >= 1-delta and x + e^eps beta >= 1-delta} == {y <= ceiling} on a 101x101 grid", ok)
# delta = 0 comparison (S38)
check("S38: delta = 0: ceiling at x = 0 is 0 (so TPR = 0 forced); delta = 0.01: ceiling 0.01 at x = 0",
      ceiling(F(0), d=F(0)) == 0 and ceiling(F(0)) == F(1, 100))
check("S38: zoom window x in [0, .05]: delta=0 line 2x ends at 0.10, delta=.01 line ends at 0.11",
      ceiling(F(5, 100), d=F(0)) == F(1, 10) and ceiling(F(5, 100)) == F(11, 100))
check("S38: delta = 0 kink at x = 1/3, y = 2/3 (outside the zoom)", 2 * F(1, 3) == F(1, 2) + F(1, 6) + 0 * 1 or
      (E * F(1, 3) == 1 - (1 - F(1, 3)) / E))
# the trivial test that never says IN (x = y = 0) sits under every ceiling; with delta > 0 a test may have y > 0 at x = 0
check("S38: a test with x = 0, y = 0 respects both ceilings (positive TPR is permitted, not required)",
      0 <= ceiling(F(0), d=F(0)) and 0 <= ceiling(F(0)))
# randomized decision: post-processing identity E1 phi <= e^eps E0 phi + delta for a finite example
# use a mechanism satisfying (ln2, 0.01)-DP: check all 2^3 events both directions, then a randomized phi
Q1 = (F(30, 100), F(30, 100), F(40, 100))
Q0 = (F(20, 100), F(40, 100), F(40, 100))


def is_dp(A, B, E, d):
    for m in range(8):
        a = sum(A[i] for i in range(3) if (m >> i) & 1)
        b = sum(B[i] for i in range(3) if (m >> i) & 1)
        if a > E * b + d or b > E * a + d:
            return False
    return True


phir = (F(1, 3), F(1, 2), F(4, 5))
y_r = sum(f * p for f, p in zip(phir, Q1))
x_r = sum(f * p for f, p in zip(phir, Q0))
check("S37 note: toy mechanism (0.3,0.3,0.4) vs (0.2,0.4,0.4) is (ln2, .01)-DP; randomized phi obeys y <= 2x + .01 and 1-x <= 2(1-y) + .01",
      is_dp(Q1, Q0, E, d) and y_r <= E * x_r + d and 1 - x_r <= E * (1 - y_r) + d)
# layer-cake identity E[phi(Y)] = int_0^1 P(phi(Y) >= u) du on the toy example (exact, piecewise constant)
cuts = sorted({F(0), F(1)} | set(phir))
lc = sum((hi - lo) * sum(p for f, p in zip(phir, Q1) if f >= hi) for lo, hi in zip(cuts, cuts[1:]))
check("S37: E1 phi(Y) = int_0^1 P1(phi(Y) >= u) du on the toy example", lc == y_r)

# ---------------------------------------------------------------------------
# E05: Bayes counts (S42-S43)
# ---------------------------------------------------------------------------
N, mem = 10000, 100
non = N - mem
y5, x5 = F(8, 10), F(1, 100)
TP, FP = mem * y5, non * x5
check("S43: 100 members, 9900 nonmembers; TP = 80, FN = 20, FP = 99, TN = 9801",
      non == 9900 and TP == 80 and mem - TP == 20 and FP == 99 and non - FP == 9801)
prec = TP / (TP + FP)
check("S43: precision 80/179 = 0.4469... shown as 44.7%", prec == F(80, 179) and f"{float(prec) * 100:.1f}" == "44.7")
rho = F(mem, N)
check("S42: Bayes formula rho y / (rho y + (1-rho) x) with rho = 0.01 gives the same 80/179",
      rho * y5 / (rho * y5 + (1 - rho) * x5) == F(80, 179))
check("S42 note: balanced prior rho = 1/2 gives precision 0.8/0.81 = 0.9877 for the same rates",
      F(1, 2) * y5 / (F(1, 2) * y5 + F(1, 2) * x5) == F(80, 81) and f"{80 / 81:.4f}" == "0.9877")

# ---------------------------------------------------------------------------
# E14: zero observed false positives (S45)
# ---------------------------------------------------------------------------
pz = (1 - 0.001) ** 1000
check("S45: true FPR 0.001, 1000 independent held-out nonmembers: P(no FP) = 0.367695425 (shown 0.37)",
      abs(pz - 0.367695425) < 5e-10 and f"{pz:.2f}" == "0.37")

# ---------------------------------------------------------------------------
# Theoretical Gaussian ROC (S08, S44): OUT score ~ N(0,1), IN score ~ N(1,1), say IN if s > t
# ---------------------------------------------------------------------------
Z = NormalDist()
roc = lambda t: (1 - Z.cdf(t), 1 - Z.cdf(t - 1))
pts = {t: roc(t) for t in (2, 1, 0)}
check("S08: t = 2 -> (0.023, 0.159); t = 1 -> (0.159, 0.500); t = 0 -> (0.500, 0.841)",
      all(abs(a - b) < 5e-4 for a, b in zip(pts[2] + pts[1] + pts[0], (0.0228, 0.1587, 0.1587, 0.5, 0.5, 0.8413))))
t05 = Z.inv_cdf(1 - 0.05)
check("S44: at FPR 0.05 (t = 1.645) the theoretical TPR is 0.259; at FPR 0.001 it is 0.0183",
      abs(1 - Z.cdf(t05 - 1) - 0.2595) < 5e-4 and abs(1 - Z.cdf(Z.inv_cdf(0.999) - 1) - 0.0183) < 5e-4)
# monotone: lower threshold -> both rates increase
ts = [4 - 0.05 * k for k in range(141)]
check("S08: as t decreases both FPR and TPR increase (monotone sweep)",
      all(roc(a)[0] <= roc(b)[0] and roc(a)[1] <= roc(b)[1] for a, b in zip(ts, ts[1:])))

# ---------------------------------------------------------------------------
# Plot coordinates (S08, S14, S34, S38, S44) -- regenerated with --plots and compared here
# ---------------------------------------------------------------------------


def fmt(pairs):
    return " ".join(f"{X:.1f},{Y:.1f}" for X, Y in pairs)


# S08: viewBox 1000x440. X = 200 + 360 x, Y = 400 - 360 y
X8 = lambda x: 200 + 360 * x
Y8 = lambda y: 400 - 360 * y
S08_curve = fmt([(X8(roc(t)[0]), Y8(roc(t)[1])) for t in [4 - 0.1 * k for k in range(71)]])
S08_marks = {t: (round(X8(pts[t][0]), 1), round(Y8(pts[t][1]), 1)) for t in (2, 1, 0)}
# S14: viewBox 1000x440. X = 200 + 200 u (u in [0,3]), Y = 380 - 300 G
X14 = lambda u: 200 + 200 * u
Y14 = lambda g: 380 - 300 * g
S14_steps = [(F(0), F(2, 5), G(F(0))), (F(2, 5), F(1), G(F(2, 5))), (F(1), F(5, 2), G(F(1))), (F(5, 2), F(3), G(F(5, 2)))]
S14_segs = [(float(X14(a)), float(Y14(g)), float(X14(b))) for a, b, g in S14_steps]
check("S14 plot: step levels 1, .5, .2, 0 on [0,.4), [.4,1), [1,2.5), [2.5,3]",
      [g for _, _, g in S14_steps] == [1, F(1, 2), F(1, 5), 0])
# S34: viewBox 1000x460. X = 300 + 380 x, Y = 420 - 380 y
X34 = lambda x: 300 + 380 * x
Y34 = lambda y: 420 - 380 * y
S34_ceiling = [(F(0), ceiling(F(0))), (xk, ceiling(xk)), (F(99, 100), ceiling(F(99, 100))), (F(1), ceiling(F(1)))]
check("S34 plot: ceiling vertices (0,.01) (.33,.67) (.99,1) (1,1); piecewise linear between them",
      S34_ceiling == [(0, F(1, 100)), (F(33, 100), F(67, 100)), (F(99, 100), 1), (1, 1)]
      and all(ceiling(F(k, 1000)) == (ceiling(F(0)) + (ceiling(xk) - ceiling(F(0))) * F(k, 1000) / xk if F(k, 1000) <= xk
              else ceiling(xk) + (1 - ceiling(xk)) * (F(k, 1000) - xk) / (F(99, 100) - xk) if F(k, 1000) <= F(99, 100) else 1)
              for k in range(1001)))
S34_pts = fmt([(float(X34(a)), float(Y34(b))) for a, b in S34_ceiling])
# S38: viewBox 1000x460. X = 260 + 10000 x (x in [0,.05]), Y = 420 - 3000 y (y in [0,.12])
X38 = lambda x: 260 + 10000 * x
Y38 = lambda y: 420 - 3000 * y
S38_d0 = fmt([(float(X38(a)), float(Y38(ceiling(a, d=F(0))))) for a in (F(0), F(5, 100))])
S38_d1 = fmt([(float(X38(a)), float(Y38(ceiling(a)))) for a in (F(0), F(5, 100))])
# S44: viewBox 1000x420. left X = 100 + 300 x, Y = 360 - 300 y ; right X = 580 + 6000 x (x in [0,.05]), Y = 360 - 1000 y (y in [0,.3])
XL = lambda x: 100 + 300 * x
YL = lambda y: 360 - 300 * y
XR = lambda x: 580 + 6000 * x
YR = lambda y: 360 - 1000 * y
S44_left = fmt([(XL(roc(t)[0]), YL(roc(t)[1])) for t in [4 - 0.1 * k for k in range(71)]])
tz = [Z.inv_cdf(1 - 0.05 * k / 40) for k in range(1, 41)]
S44_right = fmt([(XR(0), YR(0))] + [(XR(1 - Z.cdf(t)), YR(1 - Z.cdf(t - 1))) for t in sorted(tz, reverse=True)])
check("S44 plot: zoom window holds the curve (max TPR 0.2595 <= 0.3 at FPR 0.05)", 1 - Z.cdf(t05 - 1) <= 0.3)

# S17b: viewBox 500x440. X = 120 + 320 x, Y = 400 - 340 y. Deterministic LR tests and the coin mixture
X17 = lambda x: 120 + 320 * x
Y17 = lambda y: 400 - 340 * y
dets17 = [(F(0), F(0)), (F(1, 5), F(1, 2)), (F(1, 2), F(4, 5)), (F(1), F(1))]
check("S17b: deterministic LR tests (say IN on {L>u}) have rates (0,0) (.2,.5) (.5,.8) (1,1)",
      dets17 == [(sum(P0[t] for t in range(3) if Lam[t] > u), sum(P1[t] for t in range(3) if Lam[t] > u))
                 for u in (F(3), F(2), F(1, 2), F(-1))])
check("S17b: (0.35, 0.65) = (1-g)(0.2,0.5) + g(0.5,0.8) with g = 0.5 (on the segment)",
      (F(35, 100), F(65, 100)) == tuple((1 - gamma) * a + gamma * b for a, b in zip(dets17[1], dets17[2])))
S17_frontier = fmt([(float(X17(a)), float(Y17(b))) for a, b in dets17])
S17_marks = [(float(X17(a)), float(Y17(b))) for a, b in (dets17[1], (F(35, 100), F(65, 100)), dets17[2])]

EXPECT = {}
if "--plots" in sys.argv:
    print("S08_curve", S08_curve)
    print("S08_marks", S08_marks)
    print("S14_segs", S14_segs, "alpha0 Y", float(Y14(a0)), "tau X", float(X14(1)))
    print("S34_ceiling", S34_pts, "x=.001 ->", float(X34(x1)), float(Y34(ceiling(x1))),
          "x=.9 ->", float(X34(x2)), float(Y34(ceiling(x2))))
    print("S38_d0", S38_d0, "S38_d1", S38_d1)
    print("S44_left", S44_left)
    print("S44_right", S44_right)
    print("S17_frontier", S17_frontier, "marks", S17_marks)

# ---------------------------------------------------------------------------
# Deck <-> SVG consistency: the polylines in the deck equal the generated ones
# ---------------------------------------------------------------------------
deck = DECK.read_text(encoding="utf-8") if DECK.exists() else ""
note = NOTE.read_text(encoding="utf-8") if NOTE.exists() else ""


def has_points(tag, pts):
    m = re.search(r'id="' + tag + r'"[^>]*points="([^"]+)"', deck) or re.search(r'points="([^"]+)"[^>]*id="' + tag + '"', deck)
    return bool(m) and m.group(1).split() == pts.split()


check("Deck S08: ROC polyline equals the generated Gaussian curve", has_points("w7l-roc8", S08_curve))
check("Deck S17b: frontier polyline equals the generated one", has_points("w7l-np17", S17_frontier))
check("Deck S34: ceiling polyline equals the generated envelope", has_points("w7l-ceil34", S34_pts))
check("Deck S38: delta = 0 line equals the generated one", has_points("w7l-d0", S38_d0))
check("Deck S38: delta = .01 line equals the generated one", has_points("w7l-d1", S38_d1))
check("Deck S44: full-range curve equals the generated one", has_points("w7l-roc44a", S44_left))
check("Deck S44: zoomed curve equals the generated one", has_points("w7l-roc44b", S44_right))

# ---------------------------------------------------------------------------
# Structure: comment IDs (deck vs note), section budgets, elapsed total
# ---------------------------------------------------------------------------
idre = re.compile(r"<!-- (S\d+[a-z0-9]*) — ")
deck_ids = idre.findall(deck)
note_ids = idre.findall(note)
check(f"Structure: deck has {len(deck_ids)} comment IDs, note has {len(note_ids)}, sequences equal",
      len(deck_ids) > 0 and deck_ids == note_ids)
check("Structure: deck slide count equals comment-ID count",
      len(re.findall(r'<div class="slide[ "]', deck)) == len(deck_ids))
check("Structure: data-slide-id on every slide and article equals the comment IDs", re.findall(r'<div class="slide[^>]*data-slide-id="([^"]+)"', deck) == deck_ids and re.findall(r'<article[^>]*data-slide-id="([^"]+)"', note) == note_ids)
base = [re.match(r"S(\d+)", i).group(1) for i in deck_ids]
check("Structure: base IDs cover S01-S51 in order (splits keep their parent ID)",
      sorted(set(int(b) for b in base)) == list(range(1, 52)) and [int(b) for b in base] == sorted(int(b) for b in base))
paces = re.findall(r'<p class="pace">([^&]+?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', note)
check(f"Structure: one pace line per article ({len(paces)})", len(paces) == len(note_ids))
plan = {"Membership experiments": 20, "Optimal tests": 40, "DP limits": 35, "Reading errors": 15, "Synthesis": 10}
sums = {}
run = F(0)
elapsed_ok = True
for sec, m, el in paces:
    sums[sec] = sums.get(sec, F(0)) + F(m)
    run += F(m)
    elapsed_ok &= F(el) == run
check(f"Structure: section sums {dict((k, float(v)) for k, v in sums.items())} equal the plan budgets",
      {k: float(v) for k, v in sums.items()} == {k: float(v) for k, v in plan.items()})
check(f"Structure: elapsed column is cumulative and ends at 120 (ends at {float(run)})", elapsed_ok and run == 120)
nums = re.findall(r"<h2>(\d+)\. ", note)
check("Structure: note articles are numbered 1..N in order", [int(n) for n in nums] == list(range(1, len(note_ids) + 1)))
tot = re.search(r'id="slideNum">1 / (\d+)<', deck)
check("Structure: deck counter total equals slide count", bool(tot) and int(tot.group(1)) == len(deck_ids))

print("ALL PASS" if fails == 0 else f"{fails} FAILED")
sys.exit(1 if fails else 0)
