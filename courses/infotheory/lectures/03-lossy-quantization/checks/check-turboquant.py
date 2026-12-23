#!/usr/bin/env python3
"""Numerical checks for lecture08-turboquant.html and its note.

Run from the topic folder:
    python3 checks/check-turboquant.py          # all assertions, prints ALL CHECKS PASSED
    python3 checks/check-turboquant.py --svg    # also prints the plot geometry used in the deck

Plain Python 3 only (math, random). Sources: evidence E09, E11, E12, E13 of job
2026-12-22-infotheory-w05-w08; Zandieh et al., ICLR 2026 (TurboQuant), Theorem 1,
Theorem 2, Lemma 1, Lemma 4, Table 1. Simulations are illustrative (seeded), never
presented as paper measurements.
"""
import math
import random
import sys

PI = math.pi
FAILS = []


def check(name, cond, detail=""):
    if cond:
        print(f"  ok   {name} {detail}")
    else:
        print(f"  FAIL {name} {detail}")
        FAILS.append(name)


def close(a, b, tol):
    return abs(a - b) <= tol


# ---------------------------------------------------------------- sphere marginal
def log_const(d):
    """log of Gamma(d/2) / (sqrt(pi) Gamma((d-1)/2)), the f_d normaliser (d >= 2)."""
    return math.lgamma(d / 2) - 0.5 * math.log(PI) - math.lgamma((d - 1) / 2)


def f_d(t, d):
    return math.exp(log_const(d)) * (1 - t * t) ** ((d - 3) / 2)


def moment_theta(d, g, n=200000):
    """E[g(Y1)] for Y1 ~ f_d, via t = sin(theta) (removes the d = 2 endpoint singularity):
    f_d(t) dt = C cos^{d-2}(theta) dtheta on (-pi/2, pi/2)."""
    C = math.exp(log_const(d))
    h = PI / n
    s = 0.0
    for i in range(n):
        th = -PI / 2 + (i + 0.5) * h
        s += g(math.sin(th)) * math.cos(th) ** (d - 2)
    return C * s * h


def c_d(d):
    """E|Y1| = Gamma(d/2) / (sqrt(pi) Gamma((d+1)/2))."""
    return math.exp(math.lgamma(d / 2) - 0.5 * math.log(PI) - math.lgamma((d + 1) / 2))


def alpha_d(d):
    return d * c_d(d) ** 2


print("S08b1-S09b: coordinate law f_d of a uniform point on the sphere")
for d in (2, 3, 4, 8, 16):
    m0 = moment_theta(d, lambda t: 1.0, 20000)
    m1 = moment_theta(d, abs, 20000)
    m2 = moment_theta(d, lambda t: t * t, 20000)
    m4 = moment_theta(d, lambda t: t ** 4, 20000)
    check(f"f_{d} integrates to 1", close(m0, 1, 1e-6), f"({m0:.8f})")
    check(f"E|Y1| = c_d closed form, d={d}", close(m1, c_d(d), 1e-6), f"({m1:.8f} vs {c_d(d):.8f})")
    check(f"E Y1^2 = 1/d, d={d}", close(m2, 1 / d, 1e-6))
    check(f"E (sqrt d Y1)^4 = 3d/(d+2), d={d}", close(d * d * m4, 3 * d / (d + 2), 1e-5),
          f"({d*d*m4:.6f})")
check("c_2 = 2/pi", close(c_d(2), 2 / PI, 1e-12))
check("c_3 = 1/2", close(c_d(3), 0.5, 1e-12))
# Gaussian limit of the scaled density at t = 0 and t = 1
for d in (3, 10, 100, 10000):
    dens0 = f_d(0, d) / math.sqrt(d)
    print(f"       density of sqrt(d) Y1 at 0, d={d}: {dens0:.5f}  (N(0,1): {1/math.sqrt(2*PI):.5f})")
check("sqrt(d)Y1 density at 0 -> 1/sqrt(2 pi)", close(f_d(0, 10000) / 100, 1 / math.sqrt(2 * PI), 1e-4))
# Tail never zero: P(|Y1| > 0.9) > 0 for every finite d (tiny but positive)
for d in (16, 128):
    tail = 2 * moment_theta(d, lambda t: 1.0 if t > 0.9 else 0.0, 200000) / 2
    check(f"P(|Y1|>0.9) > 0, d={d}", tail > 0, f"({tail:.3e})")
# S09b: at d=3, sqrt(3) Y1 is uniform on [-sqrt3, sqrt3]; its tail beyond 1 exceeds the Gaussian tail (E17)
t3 = 1 - 1 / math.sqrt(3)
tG = math.erfc(1 / math.sqrt(2))
check("S09b d=3: P(|sqrt3 Y1|>1) = 1 - 1/sqrt3 = 0.42265", round(t3, 5) == 0.42265)
check("S09b d=3: direct integral of f_3 agrees", close(moment_theta(3, lambda t: 1.0 if abs(t) > 1 / math.sqrt(3) else 0.0, 200000), t3, 1e-4))
check("S09b Gaussian P(|Z|>1) = 0.31731", round(tG, 5) == 0.31731)
check("S09b d=3 tail larger than Gaussian although 4th moment 9/5 < 3", t3 > tG and close(3 * 3 / 5, 9 / 5, 1e-15))
# S08b2: peak of f_128 is about 4.49
check("S08b2: f_128(0) about 4.49", round(f_d(0, 128), 2) == 4.49, f"({f_d(0, 128):.5f})")

print("S13a-S15: one-bit sign quantizer, finite d versus Gaussian limit")
print("       d      c_d*sqrt(d)   alpha_d = d c_d^2   D_d = 1 - alpha_d   D with Gaussian amplitude")
TAB = {}
for d in (2, 3, 4, 8, 16, 64, 128, 1536):
    a = alpha_d(d)
    D = 1 - a
    aG = math.sqrt(2 / (PI * d))       # amplitude designed for N(0, 1/d)
    DG = 1 - 2 * d * aG * c_d(d) + d * aG * aG   # sum_j E(Y_j - aG sign Y_j)^2
    TAB[d] = (a, D, DG)
    print(f"    {d:5d}   {c_d(d)*math.sqrt(d):.6f}     {a:.6f}            {D:.6f}            {DG:.6f}")
    check(f"optimal amplitude beats Gaussian amplitude, d={d}", D <= DG + 1e-15)
    # direct quadratic: per-coordinate cost 1/d - 2 c c_d + c^2 minimised at c = c_d
    per = 1 / d - c_d(d) ** 2
    check(f"D_d = d * per-coordinate cost, d={d}", close(d * per, D, 1e-12))
lim_a, lim_D = 2 / PI, 1 - 2 / PI
print(f"    limit   {math.sqrt(2/PI):.6f}     {lim_a:.6f}            {lim_D:.6f}")
check("alpha_d decreases to 2/pi", all(alpha_d(d) > alpha_d(d + 1) > lim_a for d in range(2, 3000)))
check("alpha_3 = 3/4 exactly", close(alpha_d(3), 0.75, 1e-12))
check("alpha_2 = 8/pi^2", close(alpha_d(2), 8 / PI ** 2, 1e-12))
check("alpha_128 rounded 0.6391", round(alpha_d(128), 4) == 0.6391, f"({alpha_d(128):.6f})")
check("D_128 rounded 0.3609", round(1 - alpha_d(128), 4) == 0.3609)
check("S13c table: D_3, D_16, D_1536 = 0.2500, 0.3432, 0.3632",
      [round(1 - alpha_d(d), 4) for d in (3, 16, 1536)] == [0.25, 0.3432, 0.3632])
check("S15 shown: 1 - 2/pi = 0.3634", round(1 - 2 / PI, 4) == 0.3634)
check("alpha_1536 rounded 0.6368", round(alpha_d(1536), 4) == 0.6368, f"({alpha_d(1536):.6f})")
check("2/pi rounded 0.6366", round(lim_a, 4) == 0.6366)
check("1 - 2/pi = 0.36338023 (E09 anchor)", close(lim_D, 0.36338023, 5e-9))
check("sqrt(2/pi) = 0.7979 (E09 a*/sigma)", round(math.sqrt(2 / PI), 4) == 0.7979)
check("D_d = 1 - alpha_d < 1 - 2/pi for every finite d", all(1 - alpha_d(d) < lim_D for d in range(2, 3000)))
check("rounded table values d=3,16,128", (round(alpha_d(3), 4), round(alpha_d(16), 4)) == (0.75, 0.6568),
      f"({alpha_d(16):.6f})")

print("E09 anchor: Gaussian Lloyd fixed points (sigma = 1), shared with lecture07")


def Phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * PI)


def cell_moments(lo, hi):
    P = Phi(hi) - Phi(lo)
    M1 = phi(lo) - phi(hi)          # int_lo^hi x phi
    def xphi(x):
        return 0.0 if math.isinf(x) else x * phi(x)
    M2 = P + xphi(lo) - xphi(hi)    # int_lo^hi x^2 phi
    return P, M1, M2


def lloyd(reps, iters=2000):
    reps = list(reps)
    for _ in range(iters):
        th = [-math.inf] + [(reps[i] + reps[i + 1]) / 2 for i in range(len(reps) - 1)] + [math.inf]
        reps = [cell_moments(th[i], th[i + 1])[1] / cell_moments(th[i], th[i + 1])[0] for i in range(len(reps))]
    th = [-math.inf] + [(reps[i] + reps[i + 1]) / 2 for i in range(len(reps) - 1)] + [math.inf]
    D = 0.0
    for i, c in enumerate(reps):
        P, M1, M2 = cell_moments(th[i], th[i + 1])
        D += M2 - 2 * c * M1 + c * c * P
    return reps, th, D


r1, _, D1 = lloyd([-1, 1])
check("b=1 Gaussian: c = sqrt(2/pi)", close(r1[1], math.sqrt(2 / PI), 1e-12))
check("b=1 Gaussian: D = 1 - 2/pi = 0.3634", close(D1, lim_D, 1e-12))
r2, th2, D2 = lloyd([-3, -1, 1, 3])
check("b=2 Gaussian fixed point reps 0.452780035, 1.510417608",
      close(r2[2], 0.452780035, 1e-8) and close(r2[3], 1.510417608, 1e-8), f"({r2[2]:.9f}, {r2[3]:.9f})")
check("b=2 Gaussian threshold 0.981598822", close(th2[3], 0.981598822, 1e-8))
check("b=2 Gaussian D = 0.1174818478", close(D2, 0.1174818478, 1e-9), f"({D2:.10f})")
check("paper's b=2 centroids 0.453/sqrt(d), 1.51/sqrt(d) agree after rounding",
      round(r2[2], 3) == 0.453 and round(r2[3], 2) == 1.51)
check("paper's b=1, b=2 MSE values 0.36, 0.117 agree after rounding",
      round(D1, 2) == 0.36 and round(D2, 3) == 0.117)

print("S16a-S17b: Theorem 1 bound and Panter-Dite step")
B = math.sqrt(3) * PI / 2
check("sqrt(3) pi / 2 = 2.7207", round(B, 4) == 2.7207, f"({B:.6f})")
reported = {1: 0.36, 2: 0.117, 3: 0.03, 4: 0.009}
for b in (1, 2, 3, 4):
    bound = B * 4 ** (-b)
    print(f"       b={b}: bound {bound:.4f}, reported fine-grained value {reported[b]}")
    check(f"reported value below bound, b={b}", reported[b] <= bound)
check("bound values 0.680, 0.170, 0.0425, 0.0106",
      [round(B * 4 ** -b, 4) for b in (1, 2, 3, 4)] == [0.6802, 0.17, 0.0425, 0.0106])
# Panter-Dite for N(0, s2): (1/12)(int f^{1/3})^3 = sqrt(3) pi s2 / 2
for s2 in (1.0, 1 / 128):
    s = math.sqrt(s2)
    n, L = 200000, 12 * s
    h = 2 * L / n
    I = sum(((math.exp(-(-L + (i + .5) * h) ** 2 / (2 * s2)) / math.sqrt(2 * PI * s2)) ** (1 / 3)) for i in range(n)) * h
    check(f"Panter-Dite Gaussian constant, s2={s2}", close(I ** 3 / 12, B * s2, 1e-9 * max(1, B * s2)),
          f"({I**3/12:.8f} vs {B*s2:.8f})")

print("S20a-S26: QJL mean and variance (exact formulas)")
check("E|g| = sqrt(2/pi)", close(2 * sum(((i + .5) * 1e-4) * phi((i + .5) * 1e-4) for i in range(100000)) * 1e-4,
                                 math.sqrt(2 / PI), 1e-7))
check("sqrt(pi/2) * sqrt(2/pi) = 1", close(math.sqrt(PI / 2) * math.sqrt(2 / PI), 1, 1e-15))
# Var <v,uhat> = (1/d)[(pi/2)||v||^2 - <u,v>^2] <= pi ||v||^2 / (2d)


def qjl_var_exact(d, v2, uv):
    return (PI / 2 * v2 - uv * uv) / d


rng = random.Random(20261222)
SEED = 20261222


def unit(w):
    n = math.sqrt(sum(a * a for a in w))
    return [a / n for a in w]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def sgn(a):
    return 1.0 if a >= 0 else -1.0


d = 16
u = unit([rng.gauss(0, 1) for _ in range(d)])
v = [rng.gauss(0, 1) for _ in range(d)]
v2, uv = dot(v, v), dot(u, v)
N = 40000
est = []
for _ in range(N):
    acc = 0.0
    for _i in range(d):
        s = [rng.gauss(0, 1) for _ in range(d)]
        acc += dot(s, v) * sgn(dot(s, u))
    est.append(math.sqrt(PI / 2) * acc / d)
mean = sum(est) / N
var = sum((e - mean) ** 2 for e in est) / (N - 1)
ve = qjl_var_exact(d, v2, uv)
se = math.sqrt(ve / N)
print(f"       seed {SEED}, d={d}, N={N}: mean {mean:.5f} vs <u,v> {uv:.5f}; var {var:.5f} vs exact {ve:.5f} <= bound {PI*v2/(2*d):.5f}")
check("QJL simulation mean within 4 SE of <u,v>", abs(mean - uv) < 4 * se)
check("QJL simulation variance within 3% of exact", abs(var / ve - 1) < 0.03)
check("QJL exact variance <= pi||v||^2/(2d)", ve <= PI * v2 / (2 * d))
# values displayed on slide S25b (4 decimals)
check("S25b shown: sim mean -1.0802, exact -1.0860", (round(mean, 4), round(uv, 4)) == (-1.0802, -1.0860))
check("S25b shown: sim var 1.9254, exact 1.9264", (round(var, 4), round(ve, 4)) == (1.9254, 1.9264))

print("S27a-S31b: residual correction, iterated expectation (seeded simulation, d=8, b=2)")


def haar(d, rng):
    """Haar orthogonal matrix: Gram-Schmidt on iid Gaussian columns (sign-fixed QR)."""
    cols = []
    for _ in range(d):
        w = [rng.gauss(0, 1) for _ in range(d)]
        for q in cols:
            p = dot(w, q)
            w = [a - p * b for a, b in zip(w, q)]
        cols.append(unit(w))
    return [[cols[j][i] for j in range(d)] for i in range(d)]   # columns q_j


def matvec(M, w):
    return [dot(row, w) for row in M]


def matTvec(M, w):
    d = len(M)
    return [sum(M[i][j] * w[i] for i in range(d)) for j in range(d)]


d = 8
cd = c_d(d)
x = unit([rng.gauss(0, 1) for _ in range(d)])
v = [rng.gauss(0, 1) for _ in range(d)]
v2, xv = dot(v, v), dot(x, v)
N = 30000
errs, r2s, condvars = [], [], []
for _ in range(N):
    P = haar(d, rng)
    y = matvec(P, x)
    xhat = matTvec(P, [cd * sgn(a) for a in y])
    r = [a - b for a, b in zip(x, xhat)]
    g = math.sqrt(dot(r, r))
    if g > 0:
        uu = [a / g for a in r]
        acc = 0.0
        for _i in range(d):
            s = [rng.gauss(0, 1) for _ in range(d)]
            acc += dot(s, v) * sgn(dot(s, uu))
        corr = g * math.sqrt(PI / 2) * acc / d
        cv = g * g * qjl_var_exact(d, v2, dot(uu, v))
    else:
        corr, cv = 0.0, 0.0
    errs.append(dot(v, xhat) + corr - xv)
    r2s.append(g * g)
    condvars.append(cv)
mbias = sum(errs) / N
Dprod = sum(e * e for e in errs) / N
Er2 = sum(r2s) / N
Econd = sum(condvars) / N
sdD = math.sqrt(sum((e * e - Dprod) ** 2 for e in errs) / (N - 1) / N)
print(f"       seed {SEED}, d={d}, N={N}: mean error {mbias:.5f}; D_prod {Dprod:.5f} vs E[cond var] {Econd:.5f}")
print(f"       E||r||^2 sim {Er2:.5f} vs exact 1 - d c_d^2 = {1-alpha_d(d):.5f}; bound pi||v||^2 E||r||^2/(2d) = {PI*v2*(1-alpha_d(d))/(2*d):.5f}")
check("two-stage estimate unbiased (|mean error| < 4 SE)", abs(mbias) < 4 * math.sqrt(Dprod / N))
check("D_prod = E_Pi[conditional variance] (within 4 SE)", abs(Dprod - Econd) < 4 * sdD)
check("E||r||^2 matches 1 - d c_d^2 (within 2%)", abs(Er2 / (1 - alpha_d(d)) - 1) < 0.02)
check("D_prod <= pi ||v||^2 E||r||^2 / (2d)", Dprod <= PI * v2 * (1 - alpha_d(d)) / (2 * d) + 4 * sdD)
check("S30b shown: D_prod 0.165, E[cond var] 0.167", (round(Dprod, 3), round(Econd, 3)) == (0.165, 0.167))
check("S30b shown: bound 0.181 (rounded from 0.18062)",
      round(PI * v2 * (1 - alpha_d(d)) / (2 * d), 3) == 0.181 and round(PI * v2 * (1 - alpha_d(d)) / (2 * d), 5) == 0.18062)
# algebra of the final bound: pi/(2d) * (sqrt3 pi/2) 4^{-(b-1)} = sqrt3 pi^2 4^{-b} / d
for b in (2, 3, 4, 5, 6, 7, 8):
    lhs = PI / (2 * d) * B * 4 ** (-(b - 1))
    rhs = math.sqrt(3) * PI ** 2 * 4 ** (-b) / d
    check(f"final-bound algebra b={b}", close(lhs, rhs, 1e-15))
check("sqrt(3) pi^2 = 17.09", round(math.sqrt(3) * PI ** 2, 2) == 17.09)

print("S32a: payload bits")
for (dd, b) in ((128, 2), (128, 4)):
    check(f"d(b-1) + d = bd, d={dd}, b={b}", dd * (b - 1) + dd == b * dd)

print("S37a/S37b: softmax of unbiased scores is biased (our illustration)")


def sig(z):
    return 1 / (1 + math.exp(-z))


w_true = sig(1.0)                       # scores (1, 0): weight of key 1
w_noisy = 0.5 * (sig(2.0) + sig(0.0))   # score 1 + e, e = +-1 equally likely (mean 0)
print(f"       true weight {w_true:.4f}, mean weight with unbiased noise {w_noisy:.4f}")
check("true weight 0.7311", round(w_true, 4) == 0.7311)
check("noisy mean weight 0.6904", round(w_noisy, 4) == 0.6904)
check("mean of noisy score is exact", 0.5 * (2.0 + 0.0) == 1.0)

print("S38a: cache size formula")
check("2 L H d T scales linearly in T", 2 * 3 * 2 * 4 * 200 == 2 * (2 * 3 * 2 * 4 * 100))

print("S39b: Table 1 (Llama-3.1-8B-Instruct rows only)")
T1 = {"Full Cache 16": (45.29, 45.16, 26.55, 68.38, 59.54, 46.28, 50.06),
      "TurboQuant 2.5": (44.88, 44.01, 26.75, 68.39, 59.07, 46.03, 49.74),
      "TurboQuant 3.5": (45.01, 45.31, 26.00, 68.63, 59.95, 46.17, 50.06)}
check("three cited averages 50.06, 49.74, 50.06",
      [T1[k][-1] for k in T1] == [50.06, 49.74, 50.06])
check("2.5-bit average is 0.32 below full cache", round(50.06 - 49.74, 2) == 0.32)
for k, row in T1.items():
    m = sum(row[:6]) / 6
    print(f"       {k}: unweighted mean of six category columns {m:.2f} vs reported Average {row[6]}")
check("reported Average is not the unweighted category mean (so: reported, not recomputed)",
      all(abs(sum(r[:6]) / 6 - r[6]) > 1 for r in T1.values()))
check("category scores differ between 3.5-bit and full cache despite equal average",
      any(a != b for a, b in zip(T1["Full Cache 16"][:6], T1["TurboQuant 3.5"][:6])))
check("paper's 32x3 + 96x2 example averages 2.25 bits, not 2.5", (32 * 3 + 96 * 2) / 128 == 2.25)


print("Deck/note structure: slide IDs, titles and page numbers")
import os
import re
_here = os.path.dirname(os.path.abspath(__file__))
_deck = open(os.path.join(_here, "..", "lecture08-turboquant.html"), encoding="utf-8").read()
_note = open(os.path.join(_here, "..", "lecture08-turboquant-note.html"), encoding="utf-8").read()
_dids = re.findall(r'<div class="slide[^"]*" data-slide-id="(\w+)"', _deck)
_nids = re.findall(r'<article data-slide-id="(\w+)"', _note)
check("deck has 81 slides", len(_dids) == 81, f"({len(_dids)})")
check("note article IDs equal deck slide IDs, in order", _dids == _nids)
_dt = dict(re.findall(r'<!-- (S\w+) — (.*?) -->\s*\n<div class="slide', _deck))
_nh = re.findall(r'<h2>(\d+)\. (.*?)</h2>', _note)
check("note h2 numbers are page numbers 1..N", [int(n) for n, _ in _nh] == list(range(1, len(_dids) + 1)))
check("note h2 titles equal deck titles", [t for _, t in _nh] == [_dt.get(i) for i in _dids])
_mins = [float(m) for m in re.findall(r'&asymp;([\d.]+) min &middot; elapsed', _note)]
_el = [float(m) for m in re.findall(r'elapsed &asymp;([\d.]+) min', _note)]
check("pace minutes accumulate to elapsed; total 90", len(_mins) == len(_dids) and
      all(close(sum(_mins[:k + 1]), _el[k], 1e-9) for k in range(len(_el))) and _el[-1] == 90)

# ---------------------------------------------------------------- plot geometry
def svg_geometry():
    print("\n--- SVG geometry (pasted into lecture08-turboquant.html) ---")
    # S08b2: f_d on [-1,1], d = 3, 16, 128.  X = 70 + 400 (t+1), Y = 400 - 40 * f  (viewBox 940x460)
    for dd in (3, 16, 128):
        pts = []
        for i in range(201):
            t = -1 + i / 100
            fv = f_d(t, dd) if abs(t) < 1 else (0.0 if dd > 3 else f_d(0, 3))
            pts.append(f"{70 + 400 * (t + 1):.1f},{400 - 40 * fv:.1f}")
        print(f"S08b2 f_{dd}: " + " ".join(pts))
    # S09a: density of sqrt(d) Y1, d = 3, 16, and N(0,1) on z in [-3.5, 3.5].
    #      X = 470 + 120 z, Y = 400 - 800 * dens  (viewBox 940x460)
    for dd in (3, 16):
        pts = []
        for i in range(281):
            z = -3.5 + i / 40
            t = z / math.sqrt(dd)
            dens = f_d(t, dd) / math.sqrt(dd) if abs(t) < 1 else 0.0
            pts.append(f"{470 + 120 * z:.1f},{400 - 800 * dens:.1f}")
        print(f"S09a d={dd}: " + " ".join(pts))
    pts = [f"{470 + 120 * (-3.5 + i / 40):.1f},{400 - 800 * phi(-3.5 + i / 40):.1f}" for i in range(281)]
    print("S09a N(0,1): " + " ".join(pts))
    # S15: alpha_d versus log2 d, d = 2..2048.  X = 90 + 75 log2 d, Y = 420 - 1500 (alpha - 0.6)
    pts = []
    for k in range(2, 4097):
        if k in (2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 1024, 2048) or k == 1536:
            pts.append((k, f"{90 + 75 * math.log2(k):.1f},{420 - 1500 * (alpha_d(k) - 0.6):.1f}"))
    print("S15 alpha: " + " ".join(p for _, p in pts))
    print(f"S15 2/pi line Y = {420 - 1500 * (2/PI - 0.6):.1f}")


if "--svg" in sys.argv:
    svg_geometry()

print()
if FAILS:
    print(f"{len(FAILS)} CHECK(S) FAILED: {FAILS}")
    sys.exit(1)
print("ALL CHECKS PASSED")
