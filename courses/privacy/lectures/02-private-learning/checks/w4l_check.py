"""P1 checks for w04-approximate-dp.html (+ note): every number and formula shown.

Run from the repo root:
    python3 -I courses/privacy/lectures/02-private-learning/checks/w4l_check.py
    python3 -I courses/privacy/lectures/02-private-learning/checks/w4l_check.py --plots
The second form also prints the SVG polylines used on the slides (S05, S15, S21).

Exact arithmetic with fractions where possible.  Polynomial identities are checked
exactly at more rational points than their degree (a nonzero polynomial of degree
<= k has at most k roots), so passing them proves the identity.  Transcendental
values (ln, sqrt, exp, normal tails) use math with explicit tolerances.
"""
import itertools
import math
import sys
from fractions import Fraction as F

fails = 0


def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1


def Phi_bar(t):
    """P(N > t) for N standard normal."""
    return 0.5 * math.erfc(t / math.sqrt(2))


def phi(x, mu=0.0, s=1.0):
    return math.exp(-((x - mu) ** 2) / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


# ---------------------------------------------------------------------------
# E02: approximate DP, event slack, tail lemma
# ---------------------------------------------------------------------------
# Optional counterexample (note S15/S21): P=(.55,.45), Q=(.45,.55), eps=0, delta=.1
P = (F(55, 100), F(45, 100))
Q = (F(45, 100), F(55, 100))
events = [s for r in range(3) for s in itertools.combinations(range(2), r)]
slackPQ = max(sum(P[i] for i in s) - sum(Q[i] for i in s) for s in events)
slackQP = max(sum(Q[i] for i in s) - sum(P[i] for i in s) for s in events)
check("E02 counterexample: max_S P(S)-Q(S) = 0.1 and max_S Q(S)-P(S) = 0.1, so (0, 0.1)-DP both ways",
      slackPQ == F(1, 10) and slackQP == F(1, 10))
tail0 = sum(P[i] for i in range(2) if P[i] > Q[i])          # P[L > 0]: outputs with p > q
check("E02 counterexample: P[L > 0] = 0.55 > delta = 0.1 (tail condition fails)",
      tail0 == F(55, 100) and tail0 > F(1, 10))

# Dataset-or-bot (S09a): outputs = whole dataset w.p. delta, bot w.p. 1-delta.
# Universe: datasets of n=2 binary records; replace-one neighbours.
def dob_law(D, delta):
    return {D: delta, "bot": 1 - delta}

ok = True
for delta in (F(0), F(1, 100), F(1, 3)):
    datasets = list(itertools.product((0, 1), repeat=2))
    outs = datasets + ["bot"]
    for D in datasets:
        for i in range(2):
            Dp = D[:i] + (1 - D[i],) + D[i + 1:]
            p, q = dob_law(D, delta), dob_law(Dp, delta)
            worst = max(sum(p.get(o, 0) for o in S) - sum(q.get(o, 0) for o in S)
                        for r in range(len(outs) + 1) for S in itertools.combinations(outs, r))
            ok &= worst == delta          # (0, delta)-DP, and delta is attained (S = {D})
check("S09a dataset-or-bot is (0, delta)-DP with slack exactly delta (exhaustive, n=2)", ok)

# S08: Q(S) = 0 case -> P(S) <= delta; pure DP (delta = 0) forces P(S) = 0
check("S08: Q(S)=0 gives P(S) <= e^eps*0 + delta = delta", F(0) * 3 + F(1, 10) == F(1, 10))

# S17-S20 tail lemma on random finite laws: P(S) <= e^eps Q(S) + P[L > eps] for every S
import random
rng = random.Random(4)
ok = True
for _ in range(300):
    k = 5
    pw = [rng.randint(0, 9) for _ in range(k)]
    qw = [rng.randint(0, 9) for _ in range(k)]
    if sum(pw) == 0 or sum(qw) == 0:
        continue
    p = [F(x, sum(pw)) for x in pw]
    q = [F(x, sum(qw)) for x in qw]
    eps = rng.choice([0.0, 0.3, 1.0])
    e = math.exp(eps)
    tail = sum(p[i] for i in range(k) if p[i] > e * q[i])   # includes q=0<p (L=+inf)
    for r in range(k + 1):
        for S in itertools.combinations(range(k), r):
            ok &= float(sum(p[i] for i in S)) <= e * float(sum(q[i] for i in S)) + float(tail) + 1e-12
check("Tail lemma P(S) <= e^eps Q(S) + P[L>eps] on 300 random 5-point laws, all events", ok)

# ---------------------------------------------------------------------------
# E03: Gaussian loss algebra (exact polynomial identities)
# ---------------------------------------------------------------------------
pts = [F(a, 7) for a in (-9, -4, -1, 0, 2, 5, 11)]
ok = True
for u, up, y in itertools.product(pts[:4], pts[2:6], pts):
    s2 = F(9, 4)
    lhs = ((y - up) ** 2 - (y - u) ** 2) / (2 * s2)                 # S28 difference of squares
    dos = (u - up) * (2 * y - u - up) / (2 * s2)                     # (a-b)(a+b) factorisation
    rhs = (u - up) * (y - u) / s2 + (u - up) ** 2 / (2 * s2)         # S29 / S06a form
    ok &= lhs == dos == rhs
check("S28-S29: [(y-u')^2-(y-u)^2]/(2s^2) = (u-u')(y-u)/s^2 + (u-u')^2/(2s^2) (exact, degree-2 in y)", ok)

ok = True
for u, up, n_ in itertools.product(pts[:4], pts[2:6], pts):
    s = F(3, 2)
    y = u + s * n_                                                   # S30: Y = u + sigma N
    L = (u - up) * (y - u) / s ** 2 + (u - up) ** 2 / (2 * s ** 2)
    ok &= L == (u - up) * n_ / s + (u - up) ** 2 / (2 * s ** 2)
check("S30: substituting Y = u + sigma N gives L = (u-u')N/sigma + (u-u')^2/(2 sigma^2)", ok)

# S31: law of L: mean a^2/2, variance a^2 (a = |u-u'|/sigma); check by quadrature for a few a
def moments_numeric(shift, sigma):
    h, m1, m2 = 1e-3, 0.0, 0.0
    for i in range(-12000, 12001):
        n_ = i * h
        w = phi(n_) * h
        L = shift * n_ / sigma + shift ** 2 / (2 * sigma ** 2)
        m1 += w * L
        m2 += w * L * L
    return m1, m2 - m1 * m1

ok = True
for shift, sigma in ((1.0, 1.0), (-2.0, 1.5), (0.3, 0.7)):
    a = abs(shift) / sigma
    m, v = moments_numeric(shift, sigma)
    ok &= abs(m - a * a / 2) < 1e-6 and abs(v - a * a) < 1e-6
check("S31: L has mean a^2/2 and variance a^2 for positive and negative shifts (quadrature, tol 1e-6)", ok)
check("S31: zero shift gives L = 0 identically", all(F(0) * n_ + F(0) == 0 for n_ in pts))

# S33: vector identity ||y-u'||^2 - ||y-u||^2 = 2 v.(y-u) + ||v||^2, v = u - u'
ok = True
vecs = list(itertools.product(pts[1:5], repeat=3))
for u in vecs[::17]:
    for up in vecs[::23]:
        for y in vecs[::29]:
            v = [a - b for a, b in zip(u, up)]
            lhs = sum((a - b) ** 2 for a, b in zip(y, up)) - sum((a - b) ** 2 for a, b in zip(y, u))
            rhs = 2 * sum(vi * (a - b) for vi, a, b in zip(v, y, u)) + sum(vi * vi for vi in v)
            ok &= lhs == rhs
check("S33: ||y-u'||^2 - ||y-u||^2 = 2 v.(y-u) + ||v||^2 in R^3 (exact)", ok)

# S32: v.Z ~ N(0, sigma^2 ||v||^2): variance of a sum of independent coordinates
v = [F(3), F(-4), F(12)]
s2 = F(4)
check("S32: Var(v.Z) = sum v_j^2 sigma^2 = sigma^2 ||v||^2 (v=(3,-4,12), sigma^2=4 -> 676)",
      sum(vj * vj * s2 for vj in v) == s2 * 169 == 676)
check("S33: loss variance ||v||^2/sigma^2 = a^2, no dimension factor (d=3 example: 169/4)",
      (sum(vj * vj for vj in v) * s2) / s2 ** 2 == F(169, 4))

# ---------------------------------------------------------------------------
# E03: tail lemma and the restricted-range proof (threshold / sign / range)
# ---------------------------------------------------------------------------
# S34: phi(t+s) = exp(-t^2/2 - t s) phi(s) (exact in the exponent: polynomial identity)
ok = True
for t, s_ in itertools.product(pts, pts):
    ok &= -(t + s_) ** 2 / 2 == (-(t ** 2) / 2 - t * s_) + (-(s_ ** 2) / 2)
check("S34a: exponent identity -(t+s)^2/2 = -t^2/2 - ts - s^2/2 (exact)", ok)
ok = all(Phi_bar(t) <= 0.5 * math.exp(-t * t / 2) + 1e-15 for t in [i / 100 for i in range(0, 801)])
check("S34b: P(N > t) <= (1/2) exp(-t^2/2) on t in [0, 8] (grid of 801 points)", ok)
check("S34b: equality at t = 0 (both sides 1/2)", abs(Phi_bar(0) - 0.5) < 1e-15)

def c_of(delta):
    return math.sqrt(2 * math.log(1.25 / delta))

# delta <= 1/2  =>  c^2 = 2 ln(1.25/delta) >= 2 ln 2.5 > 1
check("S36: c^2 at delta = 1/2 is 2 ln 2.5 = 1.8326 > 1, and c increases as delta decreases",
      abs(2 * math.log(2.5) - 1.8326) < 1e-4 and 2 * math.log(2.5) > 1
      and all(c_of(d1) < c_of(d2) for d1, d2 in ((0.5, 0.1), (0.1, 1e-5))))

# t(a) = eps/a - a/2 strictly decreasing in a > 0 (derivative -eps/a^2 - 1/2 < 0)
ok = True
for eps in (F(1, 10), F(1, 2), F(99, 100)):
    grid = [F(k, 50) for k in range(1, 200)]
    vals = [eps / a - a / 2 for a in grid]
    ok &= all(x > y for x, y in zip(vals, vals[1:]))
check("S36: t(a) = eps/a - a/2 strictly decreasing on a grid (exact)", ok)

# t at a = eps/c equals c - eps/(2c): exact identity in rationals for c treated as a symbol
ok = True
for eps in (F(1, 10), F(1, 2), F(9, 10)):
    for c in (F(11, 10), F(3, 2), F(5)):
        a = eps / c
        t = eps / a - a / 2
        ok &= t == c - eps / (2 * c)
        ok &= t > 0                                              # sign check (c > 1, eps < 1)
        ok &= t * t == c * c - eps + eps * eps / (4 * c * c)     # expansion on S37a
        ok &= t * t >= c * c - eps > c * c - 1                   # dropped term >= 0; eps < 1
check("S36-S37a: t(eps/c) = c - eps/(2c) > 0, t^2 = c^2 - eps + eps^2/(4c^2) >= c^2 - eps > c^2 - 1 (exact)", ok)

# The missing-correction issue: archive bound exp(-c^2/2) = delta/1.25 ignores -eps/(2c).
# Show that the correction matters numerically: exp(-t^2/2)/... with t = c - eps/(2c) exceeds delta/1.25.
ok = True
for delta in (0.5, 1e-1, 1e-5):
    for eps in (0.1, 0.5, 0.99):
        c = c_of(delta)
        t = c - eps / (2 * c)
        ok &= math.exp(-t * t / 2) > delta / 1.25                # correction cannot be dropped silently
check("S37a: exp(-t^2/2) at t = c - eps/(2c) exceeds delta/1.25 (archive step not justified)", ok)

mult = 2 * math.sqrt(math.e) / 5
check("S37b/E16: (1/2) exp(-(c^2-1)/2) = (2 sqrt(e)/5) delta, multiplier 0.65949 < 1",
      abs(mult - 0.65949) < 5e-6 and mult < 1
      and all(abs(0.5 * math.exp(-(c_of(d) ** 2 - 1) / 2) - mult * d) < 1e-15 * max(1, d) + 1e-18
              for d in (0.5, 0.1, 1e-5, 1e-9)))
check("S37b: (1/2) sqrt(e) * 4/5 = 2 sqrt(e)/5", abs(0.5 * math.sqrt(math.e) * 0.8 - mult) < 1e-15)

# Direct end-to-end check of the theorem on its range: exact Gaussian tail at the worst a = eps/c
ok = True
for delta in (0.5, 0.25, 0.1, 1e-3, 1e-5, 1e-9):
    for eps in (0.01, 0.1, 0.5, 0.9, 0.999):
        c = c_of(delta)
        for a in (eps / c, 0.5 * eps / c, 0.1 * eps / c):
            tail = Phi_bar(eps / a - a / 2)
            ok &= tail <= mult * delta * (1 + 1e-9) and tail < delta
check("S38: exact P[L > eps] <= (2 sqrt(e)/5) delta < delta for eps in (0,1), delta <= 1/2, a <= eps/c", ok)

# ---------------------------------------------------------------------------
# E04: vector counting example
# ---------------------------------------------------------------------------
# Exhaustive small case: d = 3 binary attributes, n = 2 records, replace-one.
d_s, n_s = 3, 2
recs = list(itertools.product((0, 1), repeat=d_s))
b1 = b2 = 0
rng_ok = True
for D in itertools.product(recs, repeat=n_s):
    fD = [sum(r[j] for r in D) for j in range(d_s)]
    rng_ok &= all(0 <= x <= n_s for x in fD)
    for i in range(n_s):
        for r in recs:
            Dp = D[:i] + (r,) + D[i + 1:]
            fDp = [sum(rr[j] for rr in Dp) for j in range(d_s)]
            diff = [a - b for a, b in zip(fD, fDp)]
            b1 = max(b1, sum(abs(x) for x in diff))
            b2 = max(b2, sum(x * x for x in diff))
check("E04: exhaustive d=3, n=2: Delta_1 = d = 3 and Delta_2^2 = d = 3; f(D) in {0..n}^d",
      b1 == 3 and b2 == 3 and rng_ok)

# S41 strip: n = 4 records, d = 6 bits (illustrative)
D41 = [(1, 0, 1, 1, 0, 0), (0, 1, 1, 0, 0, 1), (1, 1, 0, 0, 1, 0), (0, 0, 0, 0, 0, 0)]
f41 = [sum(r[j] for r in D41) for j in range(6)]
check("S41 strip: column sums (2,2,2,1,1,1)", f41 == [2, 2, 2, 1, 1, 1])
D42 = D41[:3] + [(1, 1, 1, 1, 1, 1)]
f42 = [sum(r[j] for r in D42) for j in range(6)]
diff = [a - b for a, b in zip(f42, f41)]
check("S42 strip: replacing the all-zero row by all-one adds 1 to every count -> (3,3,3,2,2,2)",
      f42 == [3, 3, 3, 2, 2, 2] and diff == [1] * 6)

d, eps, delta = 100, 0.5, 1e-5
D1, D2 = d, math.sqrt(d)
check("S42-S43: d=100 gives Delta_1 = 100, Delta_2 = 10", D1 == 100 and D2 == 10.0)
check("S43: theorem range holds: 0 < eps = 0.5 < 1 and 0 < delta = 1e-5 <= 1/2",
      0 < eps < 1 and 0 < delta <= 0.5)
inside = math.log(1.25 / delta)
check("S43: 1.25/delta = 125000, ln = 11.7361", abs(1.25 / delta - 125000) < 1e-6 and abs(inside - 11.7361) < 5e-5)
c = math.sqrt(2 * inside)
check("S43: c = sqrt(2 ln 125000) = 4.8448", abs(c - 4.8448) < 5e-5)
sigma = D2 * c / eps
check("S43/E16: sigma = 10 * c / 0.5 = 20 c = 96.896105 (shown 96.90)",
      abs(sigma - 96.896105) < 5e-7 and f"{sigma:.2f}" == "96.90")
b = D1 / eps
check("S44: Laplace scale b = Delta_1/eps = 200", b == 200)
check("S44 note: Laplace variance 2b^2 = 80000 (SD 282.84); Gaussian variance sigma^2 = 9388.9",
      2 * b * b == 80000 and f"{math.sqrt(2 * b * b):.2f}" == "282.84" and f"{sigma ** 2:.1f}" == "9388.9")
check("S44: scale ratio 200/96.90 = 2.06 (named parameters only)", f"{b / sigma:.2f}" == "2.06")

# ---------------------------------------------------------------------------
# Illustrative plot inputs: P = N(1,1), Q = N(0,1) (u=1, u'=0, sigma=1, a=1), eps = 1
# ---------------------------------------------------------------------------
u_, up_, s_ = 1.0, 0.0, 1.0
eps_pl = 1.0
yR = u_ + eps_pl * s_ ** 2 / (u_ - up_) - (u_ - up_) / 2          # L(y) > eps  <=>  y > yR
yL = up_ - (eps_pl * s_ ** 2 / (u_ - up_) - (u_ - up_) / 2)        # ln(q/p) > eps <=> y < yL
check("S21 plot: bad set for (D,D') is y > 1.5, for (D',D) is y < -0.5", yR == 1.5 and yL == -0.5)
mR = Phi_bar((yR - u_) / s_)
mL = 1 - Phi_bar((yL - up_) / s_)
tailL = Phi_bar((eps_pl - 0.5) / 1.0)                              # L ~ N(1/2, 1)
check("S15/S21 plot: P(y > 1.5) = Q(y < -0.5) = P[L > 1] = 0.3085 (a = 1, eps = 1)",
      abs(mR - 0.3085) < 5e-5 and abs(mL - mR) < 1e-12 and abs(tailL - mR) < 1e-12)
check("S06b: L(y) > eps on y > 1.5 has positive P-mass, and L(y) -> inf as y -> inf (slope (u-u')/sigma^2 = 1 > 0)",
      mR > 0 and (u_ - up_) / s_ ** 2 > 0)


def poly(f, x0, x1, n, X, Y):
    out = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        out.append(f"{X(x):.1f},{Y(f(x)):.1f}")
    return " ".join(out)


if "--plots" in sys.argv:
    # Figure A (S05, S21): viewBox 1200x380.  X = 100 + 125 (x + 3.5),  Y = 320 - 600 pdf
    XA = lambda x: 100 + 125 * (x + 3.5)
    YA = lambda p: 320 - 600 * p
    print("A_P", poly(lambda x: phi(x, 1, 1), -3.5, 4.5, 80, XA, YA))
    print("A_Q", poly(lambda x: phi(x, 0, 1), -3.5, 4.5, 80, XA, YA))
    print("A_Ptail", f"{XA(1.5):.1f},320", poly(lambda x: phi(x, 1, 1), 1.5, 4.5, 30, XA, YA), f"{XA(4.5):.1f},320")
    print("A_Qtail", f"{XA(-3.5):.1f},320", poly(lambda x: phi(x, 0, 1), -3.5, -0.5, 30, XA, YA), f"{XA(-0.5):.1f},320")
    print("A_peak", f"{YA(phi(0)):.1f}", "A_halfSD_y", f"{YA(phi(1)):.1f}")
    # Figure B (S15): loss law N(1/2, 1).  viewBox 1200x380.  X = 100 + 1000 (x + 3)/7.5, Y = 320 - 600 pdf
    XB = lambda x: 100 + 1000 * (x + 3) / 7.5
    YB = lambda p: 320 - 600 * p
    print("B_L", poly(lambda x: phi(x, 0.5, 1), -3, 4.5, 75, XB, YB))
    print("B_tail", f"{XB(1):.1f},320", poly(lambda x: phi(x, 0.5, 1), 1, 4.5, 35, XB, YB), f"{XB(4.5):.1f},320")
    print("B_marks", "x(0)=", f"{XB(0):.1f}", "x(1/2)=", f"{XB(0.5):.1f}", "x(1)=", f"{XB(1):.1f}",
          "peak", f"{YB(phi(0)):.1f}")

print("ALL PASS" if fails == 0 else f"{fails} FAILED")
sys.exit(1 if fails else 0)
