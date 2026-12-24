"""Checks for w12-convex-unlearning.html (+ note): numbers, algebra, plotted shapes, structure.

Run from the repo root:
    python3 -I courses/privacy/lectures/05-data-removal/checks/check-w12-convex-unlearning.py
    python3 -I courses/privacy/lectures/05-data-removal/checks/check-w12-convex-unlearning.py --plots
The second form also prints every generated SVG fragment.

What is verified:
  * E06 scalar quadratic (S19, S22, S23, S39, S53): n = 3, l(theta; a) = (theta - a)^2 / 2,
    a = (0, 1, 5), delete a = 5: theta_o = 2, H_F = 1, H_R = 2/3, g_z = -3, theta_r = 1/2,
    theta_I = 1, theta_N = 1/2; path theta(t) = (6 - 5t)/(3 - t) solves the path stationarity
    equation, theta'(0) = -1 and H_F theta'(0) = g_z / n; errors 1/2 and 0; M = 0.
    Note-only: theta_I for the three deletion choices (8/3, 7/3, 1), max gap 5/3 <= 2G/(lambda_F n) = 2.
  * Residual-theorem algebra (S29, S36, S37): integral of (1 - t) = 1/2 (exact and by quadrature),
    (M/(2 lambda)) (G/(lambda n))^2 = M G^2 / (2 lambda^3 n^2) on exact rational samples.
  * A non-quadratic scalar sanity case (note S38 only): l(theta; a) = (theta - a)^2/2 + log cosh(theta - a),
    where the residual bound holds with the stated constants. Not shown on slides.
  * E07 Gaussian example (S48): sigma_suff = 0.05 sqrt(2 ln(1.25/1e-5)) / 0.5 = 0.4844805263 <= 0.5,
    and the equal-covariance shift gives both event inequalities on a grid of half-line and
    interval events (sanity check, not a proof).
  * Every generated SVG fragment (curves, tangent, number-line marks) occurs verbatim in the deck.
    Overlay label placement is checked on the render, not here.
  * Structure: data-slide-id sequence == comment IDs; deck comment IDs == note comment IDs; titles match; slide counter;
    numbered articles; per-row minutes and section budgets equal the plan; elapsed ends at 120.
"""
import math
import os
import re
import sys
from fractions import Fraction as F
from statistics import NormalDist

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


# ---------------------------------------------------------------------------
# E06 scalar quadratic
# ---------------------------------------------------------------------------
a = [F(0), F(1), F(5)]
n = 3
z = F(5)
theta_o = sum(a) / n                       # minimizer of F = (1/n) sum (theta - a_i)^2 / 2
H_F = F(1)                                 # (1/n) * n * 1
H_R = H_F - F(1, n)                        # minus the deleted term's curvature / n
g_z = theta_o - z
retained = [v for v in a if v != z]
theta_r = sum(retained) / len(retained)    # minimizer of R_z = (1/n) sum_{retained}
theta_I = theta_o + g_z / (n * H_F)
theta_N = theta_o + g_z / (n * H_R)
check("S22: theta_o = 2 (mean of 0, 1, 5)", theta_o == 2)
check("S22: H_F = 1 and H_R = H_F - 1/n = 2/3", H_F == 1 and H_R == F(2, 3))
check("S22: g_z = theta_o - 5 = -3", g_z == -3)
check("S20: grad R_z(theta_o) = grad F(theta_o) - g_z/n = -g_z/n = 1",
      (sum(theta_o - v for v in a) / n) == 0 and (sum(theta_o - v for v in retained) / n) == -g_z / n == 1)
check("S23: theta_r = 1/2 (retained mean; positive rescaling 1/n vs 1/(n-1) keeps it)", theta_r == F(1, 2))
check("S23: theta_I = 2 + (1/1)(-3/3) = 1", theta_I == 1)
check("S23: theta_N = 2 + (3/2)(-3/3) = 1/2 = theta_r", theta_N == F(1, 2) == theta_r)
check("S23: influence error 1/2, Newton error 0", abs(theta_I - theta_r) == F(1, 2) and theta_N - theta_r == 0)


def path(t):
    return (6 - 5 * t) / (3 - t)


ok = True
for k in range(11):
    t = F(k, 10)
    th = path(t)
    # grad F_t(theta) = (1/3)[theta + (theta - 1) + (1 - t)(theta - 5)]
    ok &= (th + (th - 1) + (1 - t) * (th - 5)) == 0
check("S14/S19: theta(t) = (6 - 5t)/(3 - t) is stationary for F_t at t = 0, .1, ..., 1", ok)
check("S14: theta(0) = theta_o = 2 and theta(1) = theta_r = 1/2", path(F(0)) == theta_o and path(F(1)) == theta_r)
hh = 1e-6
dpath0 = (float(path(F(0))) - (6 - 5 * (-hh)) / (3 + hh)) / hh
check("S18/S19: theta'(0) = -1 (exact formula -9/9; finite difference)",
      F(-5 * 3 + 6, 9) == -1 and close(dpath0, -1, 1e-5))
check("S18: H_F theta'(0) = g_z / n  (1 * (-1) = -3/3)", H_F * F(-1) == g_z / n)
check("S19: tangent endpoint theta_o + theta'(0) = 1 = theta_I", theta_o - 1 == theta_I)
check("S39: R_z'' = 2/3 is constant, so M = 0 and rho_N = 0", H_R == F(2, 3))
# note-only: all three deletion choices (E06)
thI = [theta_o + (theta_o - v) / n for v in a]
check("S40 note: theta_I for deleting 0, 1, 5 = 8/3, 7/3, 1", thI == [F(8, 3), F(7, 3), F(1)])
gap = max(abs(x - y) for x in thI for y in thI)
G = max(abs(theta_o - v) for v in a)
check("S40 note: max gap 5/3 <= 2G/(lambda_F n) = 2 with G = 3, lambda_F = 1, n = 3",
      gap == F(5, 3) and G == 3 and gap <= F(2 * G, 1 * n) == 2)
check("S53: Newton step with H_F gives 1, with H_R gives 1/2",
      theta_o + g_z / n / H_F == 1 and theta_o + g_z / n / H_R == F(1, 2))

# ---------------------------------------------------------------------------
# Residual theorem algebra
# ---------------------------------------------------------------------------
check("S36: int_0^1 (1 - t) dt = 1/2 (antiderivative t - t^2/2 at 1)", F(1) - F(1, 2) == F(1, 2))
quad = sum((1 - (k + 0.5) / 1000) for k in range(1000)) / 1000
check("S36: midpoint quadrature of (1 - t) = 0.5", close(quad, 0.5, 1e-12))
ok = True
for (M_, G_, l_, n_) in [(F(1), F(1), F(1), 2), (F(3, 2), F(7), F(1, 4), 10), (F(5), F(2, 3), F(3), 1000)]:
    lhs = M_ / (2 * l_) * (G_ / (l_ * n_)) ** 2
    ok &= lhs == M_ * G_ ** 2 / (2 * l_ ** 3 * n_ ** 2)
check("S37: (M/(2 lambda)) (G/(lambda n))^2 = M G^2/(2 lambda^3 n^2) on exact samples", ok)
check("S38: doubling n with M, G, lambda fixed divides rho_N by 4",
      F(1, 2 * 10 ** 2) / F(1, 2 * 20 ** 2) == 4)

# Note-only sanity case: l(theta; a) = (theta - a)^2/2 + log cosh(theta - a), n = 3, a = (0, 1, 5), delete 5.
def lp(th, av):
    return (th - av) + math.tanh(th - av)


def lpp(th, av):
    return 1 + 1 / math.cosh(th - av) ** 2


def solve(grad, hess, x=0.0):
    for _ in range(100):
        x -= grad(x) / hess(x)
    return x


aa = [0.0, 1.0, 5.0]
to = solve(lambda x: sum(lp(x, v) for v in aa) / 3, lambda x: sum(lpp(x, v) for v in aa) / 3)
tr = solve(lambda x: sum(lp(x, v) for v in aa[:2]) / 3, lambda x: sum(lpp(x, v) for v in aa[:2]) / 3)
hr = sum(lpp(to, v) for v in aa[:2]) / 3
tn = to + lp(to, 5.0) / 3 / hr
lam = 2 / 3                         # R_z'' >= 2/3 (each retained term has l'' >= 1)
Mc = 2 * (4 / (3 * math.sqrt(3))) / 3   # |l'''| <= 4/(3 sqrt 3) per retained term
Gc = abs(lp(to, 5.0))
rho = Mc * Gc ** 2 / (2 * lam ** 3 * 9)
check(f"S38 note: log-cosh sanity case |theta_N - theta_r| = {abs(tn - tr):.4f} <= rho_N = {rho:.4f}",
      abs(tn - tr) <= rho)

# ---------------------------------------------------------------------------
# E07 Gaussian example
# ---------------------------------------------------------------------------
eps, delta, rho_ex, sig = 0.5, 1e-5, 0.05, 0.5
c_delta = math.sqrt(2 * math.log(1.25 / delta))
sig_suff = rho_ex * c_delta / eps
check(f"S48: sigma_suff = 0.05 sqrt(2 ln(1.25e5))/0.5 = {sig_suff:.10f} (= .4844805263)",
      round(sig_suff, 10) == 0.4844805263)
check("S48: rounded 0.48448 and sigma = 0.5 suffices", round(sig_suff, 5) == 0.48448 and sig >= sig_suff)
check("S44/S48: example lies in the recall range 0 < eps < 1, 0 < delta <= 1/2", 0 < eps < 1 and 0 < delta <= 0.5)
P, Q = NormalDist(rho_ex, sig), NormalDist(0.0, sig)
ok = True
for k in range(-300, 301):
    c = k / 100
    for (pS, qS) in [(1 - P.cdf(c), 1 - Q.cdf(c)), (P.cdf(c), Q.cdf(c)),
                     (P.cdf(c + 0.2) - P.cdf(c), Q.cdf(c + 0.2) - Q.cdf(c))]:
        ok &= pS <= math.exp(eps) * qS + delta + 1e-15 and qS <= math.exp(eps) * pS + delta + 1e-15
check("S46/S48: both inequalities hold on 1803 half-line and interval events (sanity grid)", ok)


# ---------------------------------------------------------------------------
# Generated SVG fragments
# ---------------------------------------------------------------------------
# S19: path theta(t) and its tangent at t = 0; X = 150 + 700 t, Y = 300 - 120 theta.
def x19(t):
    return 150 + 700 * t


def y19(th):
    return 300 - 120 * th


FRAG["S19 path"] = " ".join(f"{f1(x19(k / 40))},{f1(y19(float(path(F(k, 40)))))}" for k in range(41))
FRAG["S19 tangent"] = f'<line x1="{f1(x19(0))}" y1="{f1(y19(2))}" x2="{f1(x19(1))}" y2="{f1(y19(1))}"'
FRAG["S19 marks"] = "\n".join([
    f'<circle cx="{f1(x19(0))}" cy="{f1(y19(2))}" r="9" fill="#003876"/>',
    f'<circle cx="{f1(x19(1))}" cy="{f1(y19(0.5))}" r="9" fill="#003876"/>',
    f'<circle cx="{f1(x19(1))}" cy="{f1(y19(1))}" r="9" fill="#d94040"/>'])


# S22: F and R_z on theta in [0, 3]; X = 100 + 260 theta, Y = 310 - 62 v.
def Fq(th):
    return sum((th - v) ** 2 / 2 for v in a) / n


def Rq(th):
    return sum((th - v) ** 2 / 2 for v in retained) / n


def poly22(fun):
    return " ".join(f"{f1(100 + 260 * k / 20)},{f1(310 - 62 * float(fun(F(k, 20))))}" for k in range(61))


FRAG["S22 F curve"] = poly22(Fq)
FRAG["S22 R curve"] = poly22(Rq)
check("S22: plotted minima F(2) = 7/3 and R_z(1/2) = 1/12", Fq(F(2)) == F(7, 3) and Rq(F(1, 2)) == F(1, 12))
FRAG["S22 marks"] = "\n".join([
    f'<circle cx="{f1(100 + 260 * 2)}" cy="{f1(310 - 62 * float(Fq(F(2))))}" r="9" fill="#003876"/>',
    f'<circle cx="{f1(100 + 260 * 0.5)}" cy="{f1(310 - 62 * float(Rq(F(1, 2))))}" r="9" fill="#d94040"/>'])

# S23: number line theta in [0, 2.5]; X = 100 + 320 theta.
FRAG["S23 marks"] = "\n".join([
    f'<circle cx="{f1(100 + 320 * float(theta_r))}" cy="90" r="11" fill="#003876"/>',
    f'<circle cx="{f1(100 + 320 * float(theta_I))}" cy="90" r="11" fill="#d94040"/>',
    f'<circle cx="{f1(100 + 320 * float(theta_o))}" cy="90" r="11" fill="#5a6673"/>'])


# S43 and S48 densities: X = 500 + 250 x, Y = 260 - 240 pdf, x in [-1.6, 1.6].
def poly_pdf(mu, sd):
    nd = NormalDist(mu, sd)
    return " ".join(f"{f1(500 + 250 * (-1.6 + 3.2 * k / 64))},{f1(260 - 240 * nd.pdf(-1.6 + 3.2 * k / 64))}"
                    for k in range(65))


FRAG["S43 density"] = poly_pdf(0.0, 0.5)
FRAG["S48 P curve"] = poly_pdf(0.05, 0.5)
FRAG["S48 Q curve"] = poly_pdf(0.0, 0.5)
check("S48: plotted means X(0) = 500 and X(.05) = 512.5; peak height 240/(0.5 sqrt(2 pi)) = 191.5",
      500 + 250 * 0.05 == 512.5 and round(240 / (0.5 * math.sqrt(2 * math.pi)), 1) == 191.5)

# ---------------------------------------------------------------------------
# Structure
# ---------------------------------------------------------------------------
PLAN_MIN = {
    "S01": .5, "S02": .5, "S03": .5, "S04": 3, "S05": 3, "S06": 2, "S07": 3, "S08": 2.5, "S09": 3, "S10": 2,
    "S11": .5, "S12": 3, "S13": 3, "S14": 3, "S15": 2, "S16": 2, "S17": 3, "S18": 2, "S19": 2, "S20": 2,
    "S21": 2, "S22": 3, "S23": 2.5,
    "S24": .5, "S25": 3, "S26": 3, "S27": 2, "S28": 3, "S29": 3, "S30": 1, "S31": 2, "S32": 3, "S33": 3,
    "S34": 3, "S35": 3, "S36": 2, "S37": 3, "S38": 1.5, "S39": 2, "S40": 2,
    "S41": .5, "S42": 2, "S43": 2, "S44": 2, "S45": 2, "S46": 2, "S47": 3, "S48": 2, "S49": 2, "S50": 2.5,
    "S51": .5, "S52": 3, "S53": 3, "S54": 3, "S55": .5}
PLAN_SEC = {"Deletion target": F(20), "Influence and Newton": F(30), "Residual proof": F(40),
            "Gaussian comparison": F(20), "Synthesis": F(10)}
check("plan: row minutes sum to the section budgets (20/30/40/20/10)",
      [sum(F(str(PLAN_MIN[f"S{i:02d}"])) for i in r) for r in
       (range(1, 11), range(11, 24), range(24, 41), range(41, 51), range(51, 56))] == [20, 30, 40, 20, 10])

here = os.path.dirname(os.path.abspath(__file__))
deck = os.path.join(here, "..", "w12-convex-unlearning.html")
note = os.path.join(here, "..", "w12-convex-unlearning-note.html")
if os.path.exists(deck) and os.path.exists(note):
    dtxt = open(deck, encoding="utf-8").read()
    ntxt = open(note, encoding="utf-8").read()
    for k_, v_ in FRAG.items():
        if k_.endswith(("path", "curve", "density")):
            ok = f'points="{v_}"' in dtxt
        else:
            ok = all(line in dtxt for line in v_.split("\n"))
        check(f"figure: generated fragment '{k_}' occurs verbatim in the deck", ok)
    did = re.findall(r"<!-- (S\d+[a-z0-9]*) — ", dtxt)
    nid = re.findall(r"<!-- (S\d+[a-z0-9]*) — ", ntxt)
    nslides = len(re.findall(r'<div class="slide[ "]', dtxt))
    nart = len(re.findall(r"<article[ >]", ntxt))
    check("structure: data-slide-id sequence == comment IDs in deck and note", (lambda I, C: I(dtxt) == C(dtxt) and I(ntxt) == C(ntxt) and I(dtxt) == I(ntxt) and len(I(dtxt)) > 0)(lambda t: re.findall(r'data-slide-id="([^"]+)"', t), lambda t: re.findall(r'<!-- (S\d+[a-z0-9]*) — ', t)))
    check(f"structure: deck comment IDs == note comment IDs ({len(did)} each)", did == nid)
    check(f"structure: one comment ID per slide ({nslides}) and per article ({nart})", len(did) == nslides == nart)
    base = [re.match(r"S(\d+)", i).group(1) for i in did]
    check("structure: plan IDs S01..S55 all present, in order (splits keep their parent ID)",
          sorted(set(int(b) for b in base)) == list(range(1, 56)) and [int(b) for b in base] == sorted(int(b) for b in base))
    dt = re.findall(r"<!-- S\d+[a-z0-9]* — (.*?) -->", dtxt)
    nt = re.findall(r"<!-- S\d+[a-z0-9]* — (.*?) -->", ntxt)
    check("structure: deck and note comment titles match", dt == nt)
    mm = re.search(r'id="slideNum">1 / (\d+)<', dtxt)
    check("structure: slide counter total equals slide count", bool(mm) and int(mm.group(1)) == nslides)
    paces = re.findall(r'<p class="pace">(.*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', ntxt)
    heads = re.findall(r"<h2>(\d+)\. ", ntxt)
    check("structure: one pace line and one numbered heading per article, numbered 1..N",
          len(paces) == len(nid) and heads == [str(i) for i in range(1, len(nid) + 1)])
    per = {}
    for i_, (_, mins, _) in zip(nid, paces):
        b = re.match(r"S\d+", i_).group(0)
        per[b] = per.get(b, F(0)) + F(mins)
    check("structure: per-row minutes (splits summed) equal the plan rows",
          per == {k: F(str(v)) for k, v in PLAN_MIN.items()})
    sums, run, elapsed_ok = {}, F(0), True
    for sec, mins, el in paces:
        run += F(mins)
        sums[sec] = sums.get(sec, F(0)) + F(mins)
        elapsed_ok &= (F(el) == run)
    check(f"structure: section budgets equal the plan {dict((k, float(v)) for k, v in sums.items())}", sums == PLAN_SEC)
    check("structure: elapsed column is cumulative and ends at 120", elapsed_ok and run == 120)
    order = []
    for sec, _, _ in paces:
        if not order or order[-1] != sec:
            order.append(sec)
    check("structure: sections appear once each, in plan order", order == list(PLAN_SEC))
    check("structure: note intro states 120 minutes and the five subtotals",
          all(s in ntxt for s in ("Total 120 minutes", "20 min", "30 min", "40 min", "10 min")))
    check("notation: no \\epsilon and no bare H^{-1} in deck or note",
          "\\epsilon" not in dtxt + ntxt and "H^{-1}" not in dtxt + ntxt)
else:
    check("structure: deck and note files exist", False)

# leaked check output / orphan entity fragments (review-r1 F11)
ART = re.compile(r'(?<!&)\b(?:ldquo|rdquo|lsquo|rsquo|ndash|mdash|middot|asymp|nbsp|rarr);|slide slide|FAILED|ALL PASS|Traceback|\[object')
_d, _n = (open(p_, encoding="utf-8").read() for p_ in (deck, note))
check("no leaked check output or orphan entity fragments in deck or note", not ART.search(_d) and not ART.search(_n))

if "--plots" in sys.argv:
    for k_, v_ in FRAG.items():
        print(f"\n[{k_}]\n{v_}")

print("ALL PASS" if fails == 0 else f"{fails} FAILED")
sys.exit(1 if fails else 0)
