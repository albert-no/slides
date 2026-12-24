"""P3 checks for w05-renyi-accounting.html (+ note): every formula and number shown.

Run from the repo root:
    python3 -I courses/privacy/lectures/02-private-learning/checks/w5l_check.py
    python3 -I courses/privacy/lectures/02-private-learning/checks/w5l_check.py --fig   # also print SVG geometry
Exact arithmetic with fractions for algebraic identities (polynomial identities are
checked at more points than their degree, so they hold identically); math for
logarithms/exponentials with explicit tolerances.
"""
import math
import random
import sys
from fractions import Fraction as F

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1

rng = random.Random(20261223)
def rvec(d):
    return [F(rng.randint(-9, 9), rng.randint(1, 5)) for _ in range(d)]
def dot(a, b):
    return sum(x * y for x, y in zip(a, b))
def sub(a, b):
    return [x - y for x, y in zip(a, b)]
def sq(a):
    return dot(a, a)

# --- Gaussian pair: algebra of S19-S24 ------------------------------------------
# S19: powers of the normalizer sum to one: (2 pi s2)^(-d a/2) (2 pi s2)^(-d(1-a)/2) = (2 pi s2)^(-d/2)
ok = all(F(-d) * a / 2 + F(-d) * (1 - a) / 2 == F(-d, 2) for d in range(1, 6) for a in (F(3, 2), F(2), F(7), F(21, 2)))
check("S19 exponents of (2 pi sigma^2) add to -d/2", ok)

# S20-S22: for vectors u,v,y and alpha, quadratic identities (polynomial of degree 2 in alpha:
# checking at 5 alpha values per random (u,v,y) proves it for all alpha for that triple; many triples).
ok20 = ok21 = ok22 = True
for trial in range(200):
    d = rng.randint(1, 4)
    u, v, y = rvec(d), rvec(d), rvec(d)
    for a in (F(-1), F(0), F(3, 2), F(2), F(10), F(53, 5)):
        w = [a * ui + (1 - a) * vi for ui, vi in zip(u, v)]
        lhs = a * sq(sub(y, u)) + (1 - a) * sq(sub(y, v))
        expanded = sq(y) - 2 * dot(y, w) + a * sq(u) + (1 - a) * sq(v)
        K = a * sq(u) + (1 - a) * sq(v) - sq(w)
        ok20 &= (lhs == expanded)
        ok21 &= (lhs == sq(sub(y, w)) + K)
        ok22 &= (K == a * (1 - a) * sq(sub(u, v)))
check("S20 alpha|y-u|^2+(1-alpha)|y-v|^2 = |y|^2 - 2<y,w> + alpha|u|^2 + (1-alpha)|v|^2", ok20)
check("S21 ... = |y-w|^2 + K, K = alpha|u|^2+(1-alpha)|v|^2-|w|^2", ok21)
check("S22 K = alpha(1-alpha)|u-v|^2", ok22)
# S22 sign: alpha>1, u != v -> K < 0
ok = all(a * (1 - a) * F(1) < 0 for a in (F(101, 100), F(2), F(10)))
check("S22 K < 0 for alpha > 1 and u != v", ok)
# S23: exp(-K/(2 s2)) = exp(alpha(alpha-1)|u-v|^2/(2 s2))
ok = all(-a * (1 - a) == a * (a - 1) for a in (F(3, 2), F(2), F(10)))
check("S23 -K/(2sigma^2) = alpha(alpha-1)|u-v|^2/(2sigma^2)", ok)
# w need not lie between u and v (scalar example u=1, v=0, alpha=2 -> w=2)
check("S20 note: u=1,v=0,alpha=2 gives w=2 (outside [0,1])", 2 * 1 + (1 - 2) * 0 == 2)

# Numerical integration check of the closed form, d=1 (trapezoid on a wide grid).
def renyi_gauss_numeric(u, v, s, a, lo=-60.0, hi=60.0, n=240000):
    h = (hi - lo) / n
    tot = 0.0
    for i in range(n + 1):
        y = lo + i * h
        lp = -0.5 * math.log(2 * math.pi * s * s) - (y - u) ** 2 / (2 * s * s)
        lq = -0.5 * math.log(2 * math.pi * s * s) - (y - v) ** 2 / (2 * s * s)
        val = math.exp(a * lp + (1 - a) * lq)
        tot += val * (0.5 if i in (0, n) else 1.0)
    return math.log(tot * h) / (a - 1)
ok = True
for (u, v, s, a) in [(0.0, 1.0, 1.0, 2.0), (0.3, -0.9, 1.5, 5.0), (0.0, 1.0, 2.0, 10.0)]:
    num = renyi_gauss_numeric(u, v, s, a)
    closed = a * (u - v) ** 2 / (2 * s * s)
    ok &= abs(num - closed) < 1e-6
check("S16 closed form alpha|u-v|^2/(2sigma^2) matches numerical integral (3 cases, 1e-6)", ok)

# --- Moment identity S11-S12 on a discrete pair ---------------------------------
P = [F(11, 20), F(9, 20)]
Q = [F(9, 20), F(11, 20)]
for a in (F(2), F(3)):
    lhs = sum(q * (p / q) ** int(a) for p, q in zip(P, Q))
    rhs = sum(p * (p / q) ** int(a - 1) for p, q in zip(P, Q))
    check(f"S11 E_Q[(p/q)^a] = E_P[(p/q)^(a-1)] exactly, a={a}, P=(.55,.45),Q=(.45,.55)", lhs == rhs)

# --- KL example S08 (normalized pair P=(.55,.45), Q=(.45,.55)) ------------------
Lval = math.log(11 / 9)
kl = 0.55 * Lval + 0.45 * (-Lval)
check("S08 L takes values +-ln(11/9) = +-0.2007", abs(Lval - 0.2007) < 5e-5)
check("S08 KL(P||Q) = 0.1 ln(11/9) = 0.0201 (4 dp)", abs(kl - 0.1 * Lval) < 1e-15 and round(kl, 4) == 0.0201)
check("S08 P[L(Y) = ln(11/9)] = 0.55 under Y~P; L exceeds KL there", 0.55 == 0.55 and Lval > kl)

# --- Conversion S37-S41 ----------------------------------------------------------
# threshold choice: (alpha-1)(r-c) = ln(delta) when c = r + ln(1/delta)/(alpha-1)
ok = True
for (r, a, dl) in [(0.5, 2.0, 1e-5), (1.25, 10.0, 1e-5), (0.1, 33.0, 1e-3)]:
    c = r + math.log(1 / dl) / (a - 1)
    ok &= abs(math.exp((a - 1) * (r - c)) - dl) < 1e-12 * max(1.0, dl) + 1e-18
check("S40 c = r + ln(1/delta)/(alpha-1) makes exp((alpha-1)(r-c)) = delta", ok)
# event split on a discrete pair: P(S) <= e^c Q(S) + P[L>c] for every event S (exhaustive, 4 points)
Pd = [0.4, 0.3, 0.2, 0.1]
Qd = [0.1, 0.2, 0.3, 0.4]
ok = True
for c in (0.0, 0.3, 1.0):
    tail = sum(p for p, q in zip(Pd, Qd) if math.log(p / q) > c)
    for mask in range(16):
        S = [i for i in range(4) if mask >> i & 1]
        ok &= sum(Pd[i] for i in S) <= math.exp(c) * sum(Qd[i] for i in S) + tail + 1e-12
check("S37 split bound holds for all 16 events, 3 thresholds (illustrative pair)", ok)

# --- Composition S28-S30 numeric sanity on a discrete adaptive pair ---------------
# M1: binary; M2's law depends on y1. Check E_Q12[(p12/q12)^a] <= e^{(a-1)(r1+r2)} with
# r1 = D_a(P1||Q1), r2 = max_y1 D_a(P2(.|y1)||Q2(.|y1)).
def Da(Pv, Qv, a):
    return math.log(sum(q * (p / q) ** a for p, q in zip(Pv, Qv))) / (a - 1)
P1, Q1 = [0.6, 0.4], [0.5, 0.5]
P2 = {0: [0.7, 0.3], 1: [0.2, 0.8]}
Q2 = {0: [0.6, 0.4], 1: [0.3, 0.7]}
ok = True
for a in (2.0, 5.0, 10.0):
    r1 = Da(P1, Q1, a)
    r2 = max(Da(P2[y], Q2[y], a) for y in (0, 1))
    joint = sum(Q1[y1] * Q2[y1][y2] * ((P1[y1] * P2[y1][y2]) / (Q1[y1] * Q2[y1][y2])) ** a
                for y1 in (0, 1) for y2 in (0, 1))
    ok &= math.log(joint) / (a - 1) <= r1 + r2 + 1e-12
    ok &= abs(joint - sum(Q1[y1] * (P1[y1] / Q1[y1]) ** a *
                         sum(Q2[y1][y2] * (P2[y1][y2] / Q2[y1][y2]) ** a for y2 in (0, 1))
                         for y1 in (0, 1))) < 1e-12
check("S28-S30 factorization exact and joint D_a <= r1 + r2 (adaptive toy pair, a=2,5,10)", ok)

# --- E07 repeated-release example S42-S46 ----------------------------------------
T, Delta, sigma, delta = 100, F(1), F(20), F(1, 10 ** 5)
A = T * Delta ** 2 / (2 * sigma ** 2)
check("S43 A = T Delta^2/(2 sigma^2) = 1/8 = 0.125 exactly", A == F(1, 8))
lam = math.log(10 ** 5)
check("S43 ln(1/delta) = ln(10^5) = 11.5129 (4 dp)", round(lam, 4) == 11.5129)
def eps_bound(a):
    return float(A) * a + lam / (a - 1)
shown = {2: 11.76293, 5: 3.50323, 10: 2.52921, 20: 3.10594}
for a, v in shown.items():
    check(f"S44 eps_bound({a}) = {v} (5 dp)", round(eps_bound(a), 5) == v)
check("S44 slide rounding: 3.503, 2.529, 3.106", (round(eps_bound(5), 3), round(eps_bound(10), 3), round(eps_bound(20), 3)) == (3.503, 2.529, 3.106))
check("S44 order 10 is the smallest of the three grid values", eps_bound(10) < min(eps_bound(5), eps_bound(20)))
tstar = math.sqrt(lam / float(A))
astar = 1 + tstar
estar = float(A) + 2 * math.sqrt(float(A) * lam)
check("S45 t* = sqrt(lambda/A) = 9.5971 (4 dp)", round(tstar, 4) == 9.5971)
check("S46 alpha* = 10.597 (3 dp)", round(astar, 3) == 10.597)
check("S46 eps* = A + 2 sqrt(A lambda) = 2.524 (3 dp) and = 2.524262956 (9 dp, E16)", round(estar, 3) == 2.524 and round(estar, 9) == 2.524262956)
check("E16 order-10 value 2.529213941 (9 dp)", round(eps_bound(10), 9) == 2.529213941)
check("S46 eps_bound(alpha*) equals A + 2 sqrt(A lambda) (1e-12)", abs(eps_bound(astar) - estar) < 1e-12)
# E19: certified decimal pairs on S46b are rounded up, never below the computed bound
check("S46b certified grid pair 2.530 >= eps_bound(10); 2.529 would be below it", 2.530 >= eps_bound(10) > 2.529)
check("S46b certified continuous pair 2.525 >= eps*; 2.524 would be below it", 2.525 >= estar > 2.524)
check("S46b 2.530, 2.525 are the 3-dp upward roundings", math.ceil(eps_bound(10) * 1000) / 1000 == 2.530 and math.ceil(estar * 1000) / 1000 == 2.525)
# AM-GM: A t + lambda/t >= 2 sqrt(A lambda) on a dense grid, equality at t*
ok = all(float(A) * t + lam / t >= 2 * math.sqrt(float(A) * lam) - 1e-12 for t in [0.01 * k for k in range(1, 20000)])
check("S45 AM-GM lower bound holds on t in (0,200) grid; equality at t*", ok and abs(float(A) * tstar + lam / tstar - 2 * math.sqrt(float(A) * lam)) < 1e-12)
# A + A t + lambda/t rewriting
ok = all(abs(eps_bound(1 + t) - (float(A) + float(A) * t + lam / t)) < 1e-12 for t in (0.5, 1.0, 9.0, 19.0))
check("S45 eps_bound(1+t) = A + A t + lambda/t", ok)
check("S46 gap grid - continuous = 0.005 (3 dp)", round(eps_bound(10) - estar, 3) == 0.005)
# S44 table middle columns
check("S44 r_total = 0.625, 1.250, 2.500 and ln(1e5)/(alpha-1) = 2.878, 1.279, 0.606 (3 dp)",
      [float(A) * a for a in (5, 10, 20)] == [0.625, 1.25, 2.5] and [round(lam / (a - 1), 3) for a in (5, 10, 20)] == [2.878, 1.279, 0.606])
# per-release cost at order 10 and total
check("S43 per-release r(alpha) = alpha/800; total at alpha=10 is 1.25", F(10) * Delta ** 2 / (2 * sigma ** 2) * T == F(5, 4))

# --- Figure geometry (exact curves; printed with --fig) --------------------------
# S09: weight w(l) = exp((alpha-1) l), alpha in {2, 3}, l in [-1, 1].
#      X = 120 + 380 (l + 1),  Y = 380 - 42 w   (viewBox 1000 x 420; w in [0, 8])
def fig_s09():
    out = {}
    for a in (2, 3):
        pts = []
        for k in range(0, 41):
            l = -1 + k * 0.05
            w = math.exp((a - 1) * l)
            pts.append((120 + 380 * (l + 1), 380 - 42 * w))
        out[a] = pts
    return out
f9 = fig_s09()
check("S09 curves cross weight 1 at l=0 (X=500, Y=338)", all(abs(x - 500) < 1e-9 and abs(y - 338) < 1e-9 for a in (2, 3) for (x, y) in [f9[a][20]]))
check("S09 alpha=3 curve above alpha=2 for l>0 and below for l<0 (exact: e^{2l} vs e^l)",
      all((math.exp(2 * l) > math.exp(l)) == (l > 0) for l in [k * 0.05 - 1 for k in range(41)] if abs(l) > 1e-9))
check("S09 top value e^2 = 7.389 within the 0..8 axis", math.exp(2) < 8)

# S46a: eps_bound(alpha), alpha in [3, 30]; X = 100 + 30 (alpha - 3), Y = 400 - 70 (eps - 1.5) (viewBox 1000 x 440; eps axis 1.5..6.5)
def fig_s46():
    pts = []
    a = 3.0
    while a <= 30.0001:
        pts.append((100 + 30 * (a - 3), 400 - 70 * (eps_bound(a) - 1.5)))
        a += 0.5
    return pts
f46 = fig_s46()
check("S46a curve inside the plotted range (eps in [1.5,6.5] on alpha in [3,30])", all(0 <= 400 - y <= 350 for _, y in f46))
check("S46a convex bound: second differences positive on the sampled grid", all(f46[i - 1][1] + f46[i + 1][1] - 2 * f46[i][1] < 0 for i in range(1, len(f46) - 1)))

if "--fig" in sys.argv:
    for a, pts in f9.items():
        print(f"S09 alpha={a}: " + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts))
    print("S46a: " + " ".join(f"{x:.1f},{y:.1f}" for x, y in f46))
    for a in (5, 10, 20, astar):
        print(f"S46a point alpha={a:.4f}: X={100 + 30 * (a - 3):.1f} Y={400 - 70 * (eps_bound(a) - 1.5):.1f} eps={eps_bound(a):.5f}")
    print(f"S46a eps(3)={eps_bound(3):.4f} eps(30)={eps_bound(30):.4f}")

print("ALL PASS" if fails == 0 else f"{fails} FAILED")
sys.exit(1 if fails else 0)
