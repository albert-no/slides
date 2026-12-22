#!/usr/bin/env python3
"""Numerical checks for lecture07-gaussian-scalar.html (and its note).

Run from courses/infotheory/lectures/03-lossy-quantization/:
    python3 checks/check-quantizers.py          # assert every number shown; prints ALL CHECKS PASSED
    python3 checks/check-quantizers.py --svg    # also print the exact SVG geometry used in the deck figures

Plain Python 3 (math only; no numpy/scipy). Gaussian cell moments are computed two ways:
closed form (Phi, phi) and composite Simpson integration of the density, and must agree.
Covers: Gaussian RD endpoints and benchmark values (E08); forward-kernel coefficients (E08);
one-bit Gaussian sign quantizer (E09); Lloyd-Max iteration costs for N(0,1), 4 levels (E09);
synthetic range/resolution example; payload arithmetic; linear-layer counterexample (E10);
the lecture's minute budget.
"""
import math
import sys
from fractions import Fraction as F

FAILS = []


def check(name, cond):
    if not cond:
        FAILS.append(name)
        print("FAIL:", name)


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol


# ---------------------------------------------------------------- Gaussian helpers
def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def Phi(x):
    if x == math.inf:
        return 1.0
    if x == -math.inf:
        return 0.0
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def xphi(x):
    return 0.0 if math.isinf(x) else x * phi(x)


def moments_closed(a, b):
    """mass, int x phi, int x^2 phi over (a,b) for N(0,1)."""
    m0 = Phi(b) - Phi(a)
    m1 = (0.0 if math.isinf(a) else phi(a)) - (0.0 if math.isinf(b) else phi(b))
    m2 = m0 + xphi(a) - xphi(b)
    return m0, m1, m2


def simpson(f, a, b, n=4000):
    if n % 2:
        n += 1
    h = (b - a) / n
    s = f(a) + f(b)
    for k in range(1, n):
        s += (4 if k % 2 else 2) * f(a + k * h)
    return s * h / 3


def moments_numeric(a, b):
    lo = max(a, -12.0)
    hi = min(b, 12.0)
    return (simpson(phi, lo, hi), simpson(lambda x: x * phi(x), lo, hi),
            simpson(lambda x: x * x * phi(x), lo, hi))


def distortion(th, lv, moments=moments_closed):
    """Expected squared error of the quantizer with thresholds th (sorted) and levels lv."""
    edges = [-math.inf] + list(th) + [math.inf]
    D = 0.0
    for i, c in enumerate(lv):
        m0, m1, m2 = moments(edges[i], edges[i + 1])
        D += m2 - 2 * c * m1 + c * c * m0
    return D


def centroids(th, moments=moments_closed):
    edges = [-math.inf] + list(th) + [math.inf]
    out = []
    for i in range(len(edges) - 1):
        m0, m1, _ = moments(edges[i], edges[i + 1])
        assert m0 > 0, "empty cell"
        out.append(m1 / m0)
    return out


def midpoints(lv):
    return [(lv[i] + lv[i + 1]) / 2 for i in range(len(lv) - 1)]


# ---------------------------------------------------------------- 1. Gaussian RD (E08)
def B(D, s2=1.0):
    return 0.5 * math.log2(s2 / D)


for s2 in (1.0, 4.0, 10.0):
    # endpoints: B(sigma^2) = 0; constant reproduction mu has distortion sigma^2, rate 0
    check("B(sigma^2)=0", close(B(s2, s2), 0.0))
    # benchmark D/sigma^2 = 4^-R, R = 0..3
    for R, frac in zip(range(4), (F(1), F(1, 4), F(1, 16), F(1, 64))):
        check(f"4^-{R}", F(1, 4 ** R) == frac)
        check(f"B(4^-R sigma^2)=R s2={s2}", close(B(s2 * float(frac), s2), R))
    # entropy difference: h(N(.,s2)) - h(N(.,D)) = B(D)
    for D in (0.1 * s2, 0.25 * s2, 0.9 * s2):
        h = lambda v: 0.5 * math.log2(2 * math.pi * math.e * v)
        check("h(X)-h(Z)=B(D)", close(h(s2) - h(D), B(D, s2)))
# B(D) -> infinity as D -> 0 (no finite value at D=0)
check("B grows without bound", B(1e-12) > 19.9)
check("h(N(0,1)) bits", close(0.5 * math.log2(2 * math.pi * math.e), 2.047095585, 1e-9))

# backward construction: Xhat~N(mu,s2-D), Z~N(0,D) independent, X = Xhat + Z
for s2, D in ((1.0, 0.25), (10.0, 3.0), (2.0, 0.5)):
    var_x = (s2 - D) + D
    check("Var X = sigma^2", close(var_x, s2))
    cov = s2 - D                          # Cov(X, Xhat) = Var(Xhat)
    coef = cov / s2                       # regression coefficient of Xhat on X
    cvar = (s2 - D) - cov * cov / s2      # conditional variance of Xhat given X
    check("forward coef = 1 - D/s2", close(coef, 1 - D / s2))
    check("forward var = D(1-D/s2)", close(cvar, D * (1 - D / s2)))
    check("E(X-Xhat)^2 = D", close(var_x - 2 * cov + (s2 - D), D))
# shown example on the forward-kernel slide: sigma^2 = 1, D = 1/4
check("forward example coef 3/4", F(1) - F(1, 4) == F(3, 4))
check("forward example var 3/16", F(1, 4) * (1 - F(1, 4)) == F(3, 16))

# ---------------------------------------------------------------- 2. One-bit sign quantizer (E09)
EabsX = math.sqrt(2 / math.pi)
num_EabsX = 2 * simpson(lambda x: x * phi(x), 0.0, 12.0)
check("E|X| = sqrt(2/pi) numeric", close(num_EabsX, EabsX, 1e-10))
check("E|X| value", close(EabsX, 0.7978845608, 1e-10))
D1 = 1 - 2 / math.pi
check("D_sign = 1-2/pi", close(D1, 0.36338023, 1e-8))
check("D_sign rounds to 0.363", round(D1, 3) == 0.363)
# D(a) = 1 - 2 a E|X| + a^2 (sigma=1); minimized at a* = E|X|
Da = lambda a: 1 - 2 * a * EabsX + a * a
check("D(a*) = D_sign", close(Da(EabsX), D1))
check("a* is the minimum", Da(EabsX - 1e-3) > Da(EabsX) < Da(EabsX + 1e-3))
check("sign quantizer via moments", close(distortion([0.0], [-EabsX, EabsX]), D1, 1e-12))
check("sign quantizer via Simpson", close(distortion([0.0], [-EabsX, EabsX], moments_numeric), D1, 1e-9))
check("one-bit gap to RD", D1 > 0.25 and close(D1 / 0.25, 1.45352, 1e-5))
# the sign quantizer is a Lloyd fixed point: centroids of half-lines are +-E|X|, midpoint 0
c = centroids([0.0])
check("half-line centroids", close(c[1], EabsX) and close(c[0], -EabsX))

# ---------------------------------------------------------------- 3. Lloyd-Max, N(0,1), K=4 (E09)
th0 = [-2.0, 0.0, 2.0]
lv0 = [-3.0, -1.0, 1.0, 3.0]
D0 = distortion(th0, lv0)
D0n = distortion(th0, lv0, moments_numeric)
check("D0 closed", close(D0, 0.3363052575, 1e-10))
check("D0 Simpson", close(D0n, D0, 1e-9))
check("D0 shown", round(D0, 6) == 0.336305)

lv1 = centroids(th0)
lv1n = centroids(th0, moments_numeric)
check("centroid update", all(close(a, b, 1e-9) for a, b in zip(lv1, [-2.373215533, -0.722789752, 0.722789752, 2.373215533])))
check("centroid update Simpson", all(close(a, b, 1e-9) for a, b in zip(lv1, lv1n)))
check("centroids shown", [round(x, 6) for x in lv1] == [-2.373216, -0.72279, 0.72279, 2.373216])
D1c = distortion(th0, lv1)
check("D after centroid", close(D1c, 0.2450810499, 1e-10))
check("D after centroid Simpson", close(distortion(th0, lv1, moments_numeric), D1c, 1e-9))
check("D after centroid shown", round(D1c, 6) == 0.245081)
check("not the archived 0.244", round(D1c, 3) == 0.245)

th1 = midpoints(lv1)
check("midpoint update", all(close(a, b, 1e-9) for a, b in zip(th1, [-1.548002643, 0.0, 1.548002643])))
check("midpoints shown", round(th1[2], 6) == 1.548003)
D1m = distortion(th1, lv1)
check("D after midpoint", close(D1m, 0.1957541491, 1e-10))
check("D after midpoint Simpson", close(distortion(th1, lv1, moments_numeric), D1m, 1e-9))
check("D after midpoint shown", round(D1m, 6) == 0.195754)
check("monotone first iteration", D0 > D1c > D1m > 0)

# continue alternating from this start until the fixed point; record iterations
th, lv = th1, lv1
Dhist = [D0, D1c, D1m]
it = 1
while True:
    lv_new = centroids(th)
    Dhist.append(distortion(th, lv_new))
    th_new = midpoints(lv_new)
    Dhist.append(distortion(th_new, lv_new))
    it += 1
    done = max(abs(a - b) for a, b in zip(lv_new + th_new, lv + th)) < 1e-13
    th, lv = th_new, lv_new
    if done or it > 10000:
        break
check("distortion never increases", all(Dhist[i] >= Dhist[i + 1] - 1e-15 for i in range(len(Dhist) - 1)))
check("converged", it < 10000)
check("fixed-point thresholds", close(th[2], 0.981598822, 1e-9) and close(th[1], 0.0, 1e-12))
check("fixed-point levels", close(lv[2], 0.452780035, 1e-9) and close(lv[3], 1.510417608, 1e-9))
Dstar = distortion(th, lv)
check("fixed-point D", close(Dstar, 0.1174818478, 1e-10))
check("fixed-point D Simpson", close(distortion(th, lv, moments_numeric), Dstar, 1e-9))
check("fixed-point D shown", round(Dstar, 6) == 0.117482 and round(Dstar, 4) == 0.1175)
check("fixed-point values shown", [round(x, 6) for x in (th[2], lv[2], lv[3])] == [0.981599, 0.45278, 1.510418])
# fixed-point equations hold
check("centroid condition at fixed point", all(close(a, b, 1e-12) for a, b in zip(centroids(th), lv)))
check("midpoint condition at fixed point", all(close(a, b, 1e-12) for a, b in zip(midpoints(lv), th)))
check("2-bit ideal 1/16", F(1, 16) == F(1, 4 ** 2))
check("ratio to 1/16", close(Dstar * 16, 1.879709565, 1e-8))
LLOYD_ITERS = it

# ---------------------------------------------------------------- 4. Synthetic range/resolution example
K = 2 ** 3
w_small = F(2, K)          # grid on [-1, 1]
w_wide = F(16, K)          # grid on [-8, 8]
check("cell widths", w_small == F(1, 4) and w_wide == 2)
reps_small = [-1 + w_small * (k + F(1, 2)) for k in range(K)]
reps_wide = [-8 + w_wide * (k + F(1, 2)) for k in range(K)]
check("reps small", reps_small[-1] == F(7, 8) and reps_small[0] == F(-7, 8))
check("reps wide", reps_wide == [-7, -5, -3, -1, 1, 3, 5, 7])
nearest = lambda x, reps: min(reps, key=lambda r: abs(x - r))
check("bulk worst error small grid = 1/8", max(abs(F(k, 1000) - nearest(F(k, 1000), reps_small)) for k in range(-1000, 1001)) == F(1, 8))
check("bulk worst error wide grid = 1", max(abs(F(k, 1000) - nearest(F(k, 1000), reps_wide)) for k in range(-1000, 1001)) == 1)
check("outlier clipped on small grid", 8 - nearest(F(8), reps_small) == F(57, 8))
check("outlier error on wide grid", 8 - nearest(F(8), reps_wide) == 1)
check("bulk cells used on wide grid", sum(1 for r in reps_wide if abs(r) <= 1) == 2)

# ---------------------------------------------------------------- 5. Payload arithmetic (E10)
N, b = 4096, 4
check("payload Nb", N * b == 16384)
groups = N // 64
check("one 16-bit scale per 64 weights", groups * 16 == 1024 and F(16, 64) == F(1, 4))

# ---------------------------------------------------------------- 6. Linear-layer counterexample (E10)
Sigma = [[100, 0], [0, 1]]
e1 = [F(1, 10), F(0)]
e2 = [F(0), F(2, 10)]
quad = lambda e: sum(e[i] * Sigma[i][j] * e[j] for i in range(2) for j in range(2))
sq = lambda e: sum(x * x for x in e)
check("weight sq errors", sq(e1) == F(1, 100) and sq(e2) == F(4, 100))
check("output sq errors", quad(e1) == 1 and quad(e2) == F(4, 100))
check("ordering flips", sq(e1) < sq(e2) and quad(e1) > quad(e2))
check("e1 output 25x e2", quad(e1) / quad(e2) == 25)
# Monte-Carlo-free identity check: E[(e^T a)^2] = e^T E[aa^T] e on a finite input law
pts = [((10, 1), F(1, 4)), ((-10, 1), F(1, 4)), ((10, -1), F(1, 4)), ((-10, -1), F(1, 4))]
Sig_emp = [[sum(p * a[i] * a[j] for a, p in pts) for j in range(2)] for i in range(2)]
check("finite law has Sigma=diag(100,1)", Sig_emp == [[100, 0], [0, 1]])
for e in (e1, e2):
    lhs = sum(p * (e[0] * a[0] + e[1] * a[1]) ** 2 for a, p in pts)
    check("E[(e^T a)^2] = e^T Sigma e", lhs == quad(e))

# ---------------------------------------------------------------- 7. Minutes (plan rows S01-S39)
MIN = {"S01": .5, "S02": .5, "S03": 2, "S04": .5, "S05": 2, "S06": 2, "S07": 2, "S08": 3,
       "S09": 3.5, "S10": 2, "S11": 2, "S12": 3.5, "S13": 2, "S14": 2, "S15": 2, "S16": 2,
       "S17": 3, "S18": .5, "S19": 3, "S20": 2, "S21": 4, "S22": 4, "S23": 2, "S24": 3,
       "S25": 3, "S26": 3, "S27": 2, "S28": 3, "S29": 4, "S30": 3, "S31": 2, "S32": .5,
       "S33": 2, "S34": 3.5, "S35": 3.5, "S36": 3, "S37": 2, "S38": 2, "S39": .5}
check("total 90 min", sum(MIN.values()) == 90)
sec = lambda a, b: sum(v for k, v in MIN.items() if a <= int(k[1:]) <= b)
check("sections", (sec(1, 3), sec(4, 17), sec(18, 31), sec(32, 37), sec(38, 39)) == (3, 31.5, 38.5, 14.5, 2.5))


# ---------------------------------------------------------------- SVG geometry (--svg)
def svg_geometry():
    print("\n# S17/S27 benchmark curve: viewBox 1000x400; X = 150 + 250 R, Y = 335 - 270 v, v = 4^-R")
    pts = " ".join(f"{150 + 250 * R:.1f},{335 - 270 * 4 ** (-R):.1f}" for R in [k / 20 for k in range(61)])
    print("curve points:", pts)
    for R in range(4):
        print(f"  R={R}: ({150 + 250 * R}, {335 - 270 * 4 ** (-R):.1f})")
    print(f"  sign quantizer R=1: Y = {335 - 270 * D1:.1f}")
    print("\n# S28-S31 Gaussian density: viewBox 1000x300; X = 500 + 130 x, Y = 250 - 470 phi(x), x in [-3.6, 3.6]")
    pts = " ".join(f"{500 + 130 * x:.1f},{250 - 470 * phi(x):.1f}" for x in [-3.6 + 0.1 * k for k in range(73)])
    print("density points:", pts)
    for name, vals in (("th0", th0), ("lv0", lv0), ("lv1", lv1), ("th1", th1), ("th*", th), ("lv*", lv)):
        print(f"  {name}: " + ", ".join(f"x={v:+.6f} X={500 + 130 * v:.1f} Ytop={250 - 470 * phi(v):.1f}" for v in vals))
    print("\n# S36 scatter: viewBox 1000x400; X = 170 + 15000 w, Y = 340 - 270 o")
    for nm, e in (("e1", e1), ("e2", e2)):
        print(f"  {nm}: ({170 + 15000 * float(sq(e)):.1f}, {340 - 270 * float(quad(e)):.1f})")


if "--svg" in sys.argv:
    svg_geometry()
    print(f"\nLloyd iterations from (-2,0,2)/(-3,-1,1,3) to fixed point (tol 1e-13): {LLOYD_ITERS}")

if FAILS:
    print(f"{len(FAILS)} CHECK(S) FAILED")
    sys.exit(1)
print("ALL CHECKS PASSED")
