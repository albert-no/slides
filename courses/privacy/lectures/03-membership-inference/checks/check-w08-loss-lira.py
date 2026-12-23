"""P3 checks for w08-loss-lira.html (+ note): every number, formula and plotted curve.

Run from the repo root:
    python3 -I courses/privacy/lectures/03-membership-inference/checks/check-w08-loss-lira.py
    python3 -I courses/privacy/lectures/03-membership-inference/checks/check-w08-loss-lira.py --plots
The second form also prints the SVG polylines/points used on the slides
(S05, S07, S18, S22, S28, S30, S31, S46); each slide carries the same transform in an
HTML comment beside its shape. The coordinates are generated, not asserted:
unlike parts of the W7 lecture script, this one does not compare them with the deck's SVG.

Exact arithmetic with fractions for the discrete (Yeom / counterexample) examples.
Gaussian quantities use math / statistics.NormalDist with explicit tolerances.
Polynomial identities in s are checked exactly at more rational points than their
degree, so passing them proves the identity for those parameter values; the general
closed forms are also checked symbolically with sympy when it is importable.
The script also checks the deck/note structure: matching comment-ID sequences, note
section budgets equal to the plan's, elapsed time ending at 120 minutes.
"""
import math
import os
import re
import sys
from fractions import Fraction as F
from statistics import NormalDist

fails = 0
N01 = NormalDist(0.0, 1.0)


def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1


def close(a, b, tol):
    return abs(a - b) <= tol


def npdf(s, mu, sd):
    return math.exp(-((s - mu) ** 2) / (2 * sd * sd)) / (sd * math.sqrt(2 * math.pi))


def log_ratio_general(s, mi, si, mo, so):
    """Closed form shown on S34: ln(sO/sI) + (s-mO)^2/(2 sO^2) - (s-mI)^2/(2 sI^2)."""
    return math.log(so / si) + (s - mo) ** 2 / (2 * so * so) - (s - mi) ** 2 / (2 * si * si)


def log_ratio_equal(s, mi, mo, sd):
    """Closed form shown on S36: (mI - mO)(s - (mI + mO)/2) / sd^2."""
    return (mi - mo) * (s - (mi + mo) / 2) / (sd * sd)


def logistic(s):
    return 1 / (1 + math.exp(-s))


def logit(p):
    return math.log(p / (1 - p))


# ---------------------------------------------------------------------------
# Section A (E07): cross-entropy loss examples on S05
# ---------------------------------------------------------------------------
check("S05: -ln 0.9 = 0.105 (3 d.p.)", round(-math.log(0.9), 3) == 0.105)
check("S05: -ln 0.2 = 1.609 (3 d.p.)", round(-math.log(0.2), 3) == 1.609)
check("S05: loss is strictly decreasing in p on (0,1) (derivative -1/p < 0), sampled",
      all(-math.log(p / 100) > -math.log((p + 1) / 100) for p in range(1, 99)))
check("S04: illustrative probability vector sums to 1 and true label is not the argmax",
      sum([F(70, 100), F(20, 100), F(6, 100), F(4, 100)]) == 1 and F(20, 100) < F(70, 100))


# S07 schematic loss laws: IN ~ Gamma(k=2, theta=0.25), OUT ~ Gamma(k=3, theta=0.4)
def gamma_pdf(x, k, th):
    return x ** (k - 1) * math.exp(-x / th) / (math.factorial(k - 1) * th ** k)


def gamma_cdf(x, k, th):  # integer shape k
    return 1 - math.exp(-x / th) * sum((x / th) ** j / math.factorial(j) for j in range(k))


t_s07 = 0.6
check("S07: schematic IN mass below t=0.6 is 0.69 (2 d.p.)", round(gamma_cdf(t_s07, 2, 0.25), 2) == 0.69)
check("S07: schematic OUT mass below t=0.6 is 0.19 (2 d.p.)", round(gamma_cdf(t_s07, 3, 0.4), 2) == 0.19)
check("S07: schematic means IN 0.5 < OUT 1.2", 2 * 0.25 == 0.5 and close(3 * 0.4, 1.2, 1e-12))

# ---------------------------------------------------------------------------
# Section B (E08): Yeom identities on a small discrete example, exact fractions
# ---------------------------------------------------------------------------
# Population P on records {a, b, c} with probabilities; n = 2; a deterministic toy
# "learning rule" A whose bounded loss (B = 1) depends on the training sequence.
# Everything is enumerated exactly: S ~ P^n (ordered sequence), IN draw z = z_I with
# I ~ Unif{1..n}, fresh draw z ~ P independent of S (may coincide with a training record).
Pz = {"a": F(1, 2), "b": F(1, 3), "c": F(1, 6)}
n = 2
B = F(1)


def loss(Sseq, z):
    # memorize-ish toy: loss 0 on records in S, otherwise 1 for c and 1/2 for a, b
    if z in Sseq:
        return F(0) if z != "a" else F(1, 4)
    return F(1) if z == "c" else F(1, 2)


import itertools
seqs = list(itertools.product(Pz, repeat=n))
pS = {sq: Pz[sq[0]] * Pz[sq[1]] for sq in seqs}
check("Yeom toy: P^n sums to 1", sum(pS.values()) == 1)
R_train = sum(pS[sq] * sum(F(1, n) * loss(sq, sq[i]) for i in range(n)) for sq in seqs)
R_pop = sum(pS[sq] * sum(Pz[z] * loss(sq, z) for z in Pz) for sq in seqs)
Delta = R_pop - R_train
# coin attack: output IN=1 with probability 1 - loss/B; rates by direct enumeration
y_rate = sum(pS[sq] * sum(F(1, n) * (1 - loss(sq, sq[i]) / B) for i in range(n)) for sq in seqs)
x_rate = sum(pS[sq] * sum(Pz[z] * (1 - loss(sq, z) / B) for z in Pz) for sq in seqs)
check(f"Yeom toy: TPR y = 1 - R_train/B exactly ({y_rate})", y_rate == 1 - R_train / B)
check(f"Yeom toy: FPR x = 1 - R_pop/B exactly ({x_rate})", x_rate == 1 - R_pop / B)
check(f"Yeom toy: J = y - x = Delta/B exactly (Delta = {Delta})", y_rate - x_rate == Delta / B)
check("Yeom toy: 0 <= loss <= B on every (S, z), so 1 - loss/B is a probability",
      all(0 <= loss(sq, z) <= B for sq in seqs for z in Pz))
coll = sum(pS[sq] * sum(Pz[z] for z in Pz if z in sq) for sq in seqs)
check(f"Yeom toy: fresh draw coincides with a training record with probability {coll} > 0",
      coll > 0)
# Same identity with B = 2 (loss rescaled by 2, so Delta doubles and J is unchanged)
B2 = F(2)
y2 = sum(pS[sq] * sum(F(1, n) * (1 - 2 * loss(sq, sq[i]) / B2) for i in range(n)) for sq in seqs)
x2 = sum(pS[sq] * sum(Pz[z] * (1 - 2 * loss(sq, z) / B2) for z in Pz) for sq in seqs)
check("Yeom toy: rescaled loss 2*loss with B=2 gives J = (2 Delta)/2", y2 - x2 == (2 * Delta) / B2)

# S18 equal-mean counterexample (abstract score laws, B = 1)
IN_law = {F(0): F(1, 2), F(1): F(1, 2)}
OUT_law = {F(1, 2): F(1)}
mean_in = sum(v * p for v, p in IN_law.items())
mean_out = sum(v * p for v, p in OUT_law.items())
check("S18: IN mean = OUT mean = 1/2, so the score-law gap is 0", mean_in == mean_out == F(1, 2))
coin_J = sum(p * (1 - v) for v, p in IN_law.items()) - sum(p * (1 - v) for v, p in OUT_law.items())
check("S18: coin attack 1 - l/B has J = 0 = gap/B", coin_J == 0)
rule_y = sum(p for v, p in IN_law.items() if v != F(1, 2))
rule_x = sum(p for v, p in OUT_law.items() if v != F(1, 2))
check("S18: rule 'IN iff l != 1/2' has y = 1, x = 0, J = 1", (rule_y, rule_x) == (1, 0))

# ---------------------------------------------------------------------------
# Section C/D (E09-E12): Gaussian log-ratio vs closed form
# ---------------------------------------------------------------------------
params = [(2.0, 1.0, 0.0, 1.0), (5.0, 1.0, 3.0, 1.0), (1.0, 0.5, 0.0, 2.0),
          (-1.0, 2.0, 1.5, 0.7), (0.3, 1.3, 0.3, 0.4)]
pts = [-4.0, -1.5, 0.0, 0.7, 2.0, 3.0, 6.5]
ok = all(close(math.log(npdf(s, mi, si) / npdf(s, mo, so)), log_ratio_general(s, mi, si, mo, so), 1e-9)
         for (mi, si, mo, so) in params for s in pts)
check("S34: ln N(s;mI,sI^2) - ln N(s;mO,sO^2) equals the general closed form (5 laws x 7 points, tol 1e-9)", ok)
ok = all(close(math.log(npdf(s, mi, sd) / npdf(s, mo, sd)), log_ratio_equal(s, mi, mo, sd), 1e-9)
         for (mi, mo, sd) in [(2, 0, 1), (5, 3, 1), (-1, 2, 0.5), (1, 1, 3), (0.2, 4.1, 1.7)] for s in pts)
check("S36: equal-variance log ratio equals (mI-mO)(s-(mI+mO)/2)/sd^2 (5 laws x 7 points, tol 1e-9)", ok)
ok = all(close(log_ratio_general(s, mi, sd, mo, sd), log_ratio_equal(s, mi, mo, sd), 1e-12)
         for (mi, mo, sd) in [(2, 0, 1), (5, 3, 1), (-1, 2, 0.5)] for s in pts)
check("S35-S36: general form with sI = sO reduces to the linear form", ok)
# exact rational check of the difference-of-squares step at more points than degree 2
ok = True
for (mi, mo, sd2) in [(F(2), F(0), F(1)), (F(5), F(3), F(1)), (F(-1), F(7, 2), F(9, 4))]:
    for s in [F(-3), F(0), F(1, 3), F(5, 2)]:
        lhs = ((s - mo) ** 2 - (s - mi) ** 2) / (2 * sd2)
        mid = (mi - mo) * (2 * s - mi - mo) / (2 * sd2)
        rhs = (mi - mo) * (s - (mi + mo) / 2) / sd2
        ok &= lhs == mid == rhs
check("S35-S36: difference of squares (a-b)(a+b) and halving, exact at 4 rational s for 3 laws", ok)
try:
    import sympy as sp
    s_, mi_, mo_ = sp.symbols("s mu_I mu_O", real=True)
    si_, so_, sd_ = sp.symbols("sigma_I sigma_O sigma", positive=True)
    f = lambda x, m, v: sp.exp(-(x - m) ** 2 / (2 * v ** 2)) / (v * sp.sqrt(2 * sp.pi))
    g = sp.expand_log(sp.log(f(s_, mi_, si_) / f(s_, mo_, so_)), force=True)
    closed = sp.log(so_) - sp.log(si_) + (s_ - mo_) ** 2 / (2 * so_ ** 2) - (s_ - mi_) ** 2 / (2 * si_ ** 2)
    check("S34 (sympy): general log ratio identity holds symbolically", sp.simplify(g - closed) == 0)
    eq = closed.subs({si_: sd_, so_: sd_})
    check("S36 (sympy): equal-variance reduction holds symbolically",
          sp.simplify(eq - (mi_ - mo_) * (s_ - (mi_ + mo_) / 2) / sd_ ** 2) == 0)
except ImportError:
    print("NOTE sympy not importable; symbolic checks skipped (numeric and exact-rational checks above cover them)")

# S37 direction: slope (mI - mO)/sd^2
check("S37: mI > mO gives increasing log ratio; mI < mO decreasing; equal means give 0",
      log_ratio_equal(3, 2, 0, 1) > log_ratio_equal(1, 2, 0, 1)
      and log_ratio_equal(3, 0, 2, 1) < log_ratio_equal(1, 0, 2, 1)
      and all(log_ratio_equal(s, 1, 1, 1) == 0 for s in pts))

# S38 / S22 / E12 synthetic records
lA = log_ratio_equal(3, 2, 0, 1)
lB = log_ratio_equal(3, 5, 3, 1)
check("S38: record A (mO,mI)=(0,2), sd 1, s=3 gives log ratio 4", close(lA, 4, 1e-12))
check("S38: record B (mO,mI)=(3,5), sd 1, s=3 gives log ratio -2", close(lB, -2, 1e-12))
check("S38: Lambda_A = e^4 = 54.5982 (4 d.p.)", round(math.exp(4), 4) == 54.5982)
check("S38: Lambda_B = e^-2 = 0.135335 (6 d.p.)", round(math.exp(-2), 6) == 0.135335)
check("S38: logistic(3) = 0.952574 (6 d.p.), same confidence for both records",
      round(logistic(3), 6) == 0.952574)
check("S28: logistic(2) = 0.880797 (6 d.p.); logit(1/2) = 0", round(logistic(2), 6) == 0.880797 and logit(0.5) == 0)
check("S28: logit inverts logistic at s = -4, 0, 3, 6.9", all(close(logit(logistic(s)), s, 1e-9) for s in (-4, 0, 3, 6.9)))
check("S28: logit(0.999) = 6.9068 (4 d.p.)", round(logit(0.999), 4) == 6.9068)
check("S28/S05: loss and logit of the same p: l = ln(1 + e^-s)",
      all(close(-math.log(logistic(s)), math.log(1 + math.exp(-s)), 1e-12) for s in (-2, 0, 3)))
check("S43: (mO,mI,sd)=(0,2,1) gives log ratio 2s - 2",
      all(close(log_ratio_equal(s, 2, 0, 1), 2 * s - 2, 1e-12) for s in pts))

# ---------------------------------------------------------------------------
# Section E (E12, E14): quantile, power, zero-FP probability
# ---------------------------------------------------------------------------
a = 0.001
c = N01.inv_cdf(1 - a)
check(f"S44: c = Phi^-1(0.999) = 3.090232 (6 d.p.) [{c:.9f}]", round(c, 6) == 3.090232)
check("S44: OUT tail at c equals 0.001 (tol 1e-12)", close(1 - N01.cdf(c), a, 1e-12))
k = 2 * c - 2
check(f"S44: matching log-ratio threshold k = 2c - 2 = 4.180465 (6 d.p.) [{k:.9f}]", round(k, 6) == 4.180465)
tpr = 1 - N01.cdf(c - 2)
check(f"S45: TPR = 1 - Phi(c - 2) = 0.137805 (6 d.p.) [{tpr:.9f}]", round(tpr, 6) == 0.137805)
check("S45: 13.78% TPR vs 0.1% FPR", round(100 * tpr, 2) == 13.78)
check("S45: c - 2 = 1.090232 (6 d.p.)", round(c - 2, 6) == 1.090232)
p0 = (1 - a) ** 1000
check(f"S47: P(no FP) = 0.999^1000 = 0.367695 (6 d.p.) [{p0:.9f}]", round(p0, 6) == 0.367695)
check("S47: 0.999^1000 is close to e^-1 = 0.367879 (within 2e-4)", close(p0, math.exp(-1), 2e-4))
check("S47: P(at least one FP) = 0.632 (3 d.p.)", round(1 - p0, 3) == 0.632)


def roc(aa):
    return 1 - N01.cdf(N01.inv_cdf(1 - aa) - 2)


check("S46: theoretical ROC lies above chance on a grid of FPR values",
      all(roc(10 ** (-e / 4)) > 10 ** (-e / 4) for e in range(1, 17)))
check("S46: ROC at a = 1e-4 is 0.0428 (4 d.p.); at a = 0.01 is 0.3721 (4 d.p.)",
      round(roc(1e-4), 4) == 0.0428 and round(roc(0.01), 4) == 0.3721)

# ---------------------------------------------------------------------------
# Plots (SVG geometry); transforms repeated in HTML comments on the slides
# ---------------------------------------------------------------------------
PLOTS = {}


def poly(fn, x0, x1, n, X, Y):
    out = []
    for i in range(n + 1):
        u = x0 + (x1 - x0) * i / n
        out.append(f"{X(u):.1f},{Y(fn(u)):.1f}")
    return " ".join(out)


# S05: l = -ln p, p in [0.02, 1]; X = 100 + 800 p, Y = 300 - 66 l
PLOTS["S05 loss curve"] = poly(lambda p: -math.log(p), 0.02, 1.0, 49, lambda p: 100 + 800 * p, lambda v: 300 - 66 * v)
PLOTS["S05 points"] = f"p=.9: ({100+800*0.9:.1f},{300-66*(-math.log(0.9)):.1f}); p=.2: ({100+800*0.2:.1f},{300-66*(-math.log(0.2)):.1f})"
# S07: Gamma densities on l in [0.005, 3]; X = 100 + 280 l, Y = 300 - 160 pdf
X7 = lambda u: 100 + 280 * u
Y7 = lambda v: 300 - 160 * v
PLOTS["S07 IN Gamma(2,.25)"] = poly(lambda u: gamma_pdf(u, 2, 0.25), 0.0, 3.0, 60, X7, Y7)
PLOTS["S07 OUT Gamma(3,.4)"] = poly(lambda u: gamma_pdf(u, 3, 0.4), 0.0, 3.0, 60, X7, Y7)
PLOTS["S07 OUT shaded l<=.6"] = (f"{X7(0):.1f},{Y7(0):.1f} " + poly(lambda u: gamma_pdf(u, 3, 0.4), 0.0, 0.6, 12, X7, Y7)
                                + f" {X7(0.6):.1f},{Y7(0):.1f}")
# S22: two panels, s in [-3, 8]; X = x0 + 460 (s + 3)/11 (x0 = 60 or 600), Y = 290 - 500 pdf
for name, x0, mo, mi in [("A", 60, 0, 2), ("B", 600, 3, 5)]:
    X = lambda s, x0=x0: x0 + 460 * (s + 3) / 11
    Y = lambda v: 290 - 500 * v
    PLOTS[f"S22 {name} OUT N({mo},1)"] = poly(lambda s, m=mo: npdf(s, m, 1), -3, 8, 66, X, Y)
    PLOTS[f"S22 {name} IN N({mi},1)"] = poly(lambda s, m=mi: npdf(s, m, 1), -3, 8, 66, X, Y)
    PLOTS[f"S22 {name} s=3 x"] = f"{X(3):.1f}; IN density at 3: Y={Y(npdf(3, mi, 1)):.1f}; OUT: Y={Y(npdf(3, mo, 1)):.1f}"
# S28: number lines, p axis X = 100 + 800 p ; s axis X = 500 + 60 s (s in [-6.5, 6.5])
PLOTS["S28 map"] = "; ".join(f"p={logistic(s):.6f} -> X_p={100+800*logistic(s):.1f}, s={s} -> X_s={500+60*s:.1f}"
                             for s in (-3, 0, 2, 3, 6))
# S30: schematic samples at normal quantiles (i - 1/2)/12, IN N(2, 0.8^2), OUT N(0.5, 1.2^2)
# axis s in [-3, 6]: X = 100 + 100 (s + 3)
for nm, mu, sd in [("IN", 2.0, 0.8), ("OUT", 0.5, 1.2)]:
    qs = [mu + sd * N01.inv_cdf((i - 0.5) / 12) for i in range(1, 13)]
    PLOTS[f"S30 {nm} sample X"] = " ".join(f"{100 + 100 * (q + 3):.1f}" for q in qs)
    m = sum(qs) / 12
    v = sum((q - m) ** 2 for q in qs) / 11
    PLOTS[f"S30 {nm} sample mean/var"] = f"{m:.3f} / {v:.3f}"
# S31: fitted IN N(2, 0.8^2), OUT N(0.5, 1.2^2), s in [-3, 6]; X = 100 + 100 (s + 3), Y = 300 - 480 pdf
X31 = lambda s: 100 + 100 * (s + 3)
Y31 = lambda v: 300 - 480 * v
PLOTS["S31 IN N(2,.8^2)"] = poly(lambda s: npdf(s, 2, 0.8), -3, 6, 72, X31, Y31)
PLOTS["S31 OUT N(.5,1.2^2)"] = poly(lambda s: npdf(s, 0.5, 1.2), -3, 6, 72, X31, Y31)
PLOTS["S31 s_obs=2.6"] = (f"X={X31(2.6):.1f}; Y_IN={Y31(npdf(2.6, 2, 0.8)):.1f}; Y_OUT={Y31(npdf(2.6, 0.5, 1.2)):.1f}; "
                          f"illustrative log ratio {log_ratio_general(2.6, 2, 0.8, 0.5, 1.2):.3f}")
check("S31: illustrative fitted laws favour IN at s_obs = 2.6 (positive log ratio)",
      log_ratio_general(2.6, 2, 0.8, 0.5, 1.2) > 0)
# S46: ROC, FPR log10 in [-4, 0]: X = 120 + 200 (log10 a + 4), TPR in [0,1]: Y = 340 - 300 TPR
X46 = lambda la: 120 + 200 * (la + 4)
Y46 = lambda v: 340 - 300 * v
PLOTS["S46 ROC"] = poly(lambda la: roc(10 ** la) if la < 0 else 1.0, -4, 0, 64, X46, Y46)
PLOTS["S46 chance"] = poly(lambda la: 10 ** la, -4, 0, 64, X46, Y46)
PLOTS["S46 point a=.001"] = f"({X46(-3):.1f},{Y46(tpr):.1f})"

# ---------------------------------------------------------------------------
# Structure: deck vs note comment IDs, section budgets, elapsed time
# ---------------------------------------------------------------------------
here = os.path.dirname(os.path.abspath(__file__))
deck = os.path.join(here, "..", "w08-loss-lira.html")
note = os.path.join(here, "..", "w08-loss-lira-note.html")
if os.path.exists(deck) and os.path.exists(note):
    dtxt = open(deck, encoding="utf-8").read()
    ntxt = open(note, encoding="utf-8").read()
    did = re.findall(r"<!-- (S\d+[a-z0-9]*) — ", dtxt)
    nid = re.findall(r"<!-- (S\d+[a-z0-9]*) — ", ntxt)
    nslides = len(re.findall(r'<div class="slide[ "]', dtxt))
    check(f"structure: deck comment IDs == note comment IDs ({len(did)} each)", did == nid)
    check(f"structure: one comment ID per slide ({nslides} slides)", len(did) == nslides)
    check("structure: data-slide-id on every slide and article equals the comment IDs", re.findall(r'<div class="slide[^>]*data-slide-id="([^"]+)"', dtxt) == did and re.findall(r'<article[^>]*data-slide-id="([^"]+)"', ntxt) == nid)
    dt = re.findall(r"<!-- S\d+[a-z0-9]* — (.*?) -->", dtxt)
    nt = re.findall(r"<!-- S\d+[a-z0-9]* — (.*?) -->", ntxt)
    check("structure: deck and note comment titles match", dt == nt)
    m = re.search(r'id="slideNum">1 / (\d+)<', dtxt)
    check("structure: slide counter total equals slide count", m and int(m.group(1)) == nslides)
    paces = re.findall(r'<p class="pace">(.*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', ntxt)
    heads = re.findall(r"<h2>(\d+)\. ", ntxt)
    check("structure: one pace line and one numbered heading per article, numbered 1..N",
          len(paces) == len(nid) and heads == [str(i) for i in range(1, len(nid) + 1)])
    plan = {"Loss attacks": F(15), "A limited gap theorem": F(25), "Reference intuition": F(10),
            "LiRA derivation": F(40), "ROC example": F(20), "Synthesis": F(10)}
    sums = {}
    run = F(0)
    elapsed_ok = True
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
    for k_, v_ in PLOTS.items():
        print(f"\n[{k_}]\n{v_}")

print("ALL PASS" if fails == 0 else f"{fails} FAILED")
sys.exit(1 if fails else 0)
