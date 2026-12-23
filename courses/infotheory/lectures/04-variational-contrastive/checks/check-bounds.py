#!/usr/bin/env python3
"""Checks for lecture09-variational-mi (deck + note).

Every number shown in the deck or its note is recomputed here (natural logs, nats):
  * binary joint/product laws, ratios, MI, Bayes joint-vs-product posterior (E05, E09);
  * the Barber-Agakov identity I = BA(q) + E_X D(p(.|X)||q(.|X)) by exact enumeration (E03);
  * the Donsker-Varadhan normalized tilt, its exact gap, equality and constant-shift
    invariance on finite positive laws (E04);
  * every E09 point (B(a), J(t)) and the E06 sampled-DV counterexample;
  * the E05 shuffled-pair mixture (1/n)P + (1-1/n)Q by enumerating all permutations and
    data for n = 3, while showing that distinct off-diagonal pairs are NOT independent;
  * the two inline SVG plots (S17, S28): curve and marker coordinates are regenerated
    here and must match the deck;
  * structure: paired slide/note IDs, note page numbers, per-slide and cumulative timing.
Run from the topic folder:  python3 checks/check-bounds.py
Plain Python 3 (fractions, math, itertools, random); no third-party packages."""
from fractions import Fraction as F
from itertools import permutations, product
from math import log, exp, isclose
import os, random, re

ok = lambda msg: print("OK  ", msg)
HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.join(HERE, "..", "lecture09-variational-mi.html")
NOTE = os.path.join(HERE, "..", "lecture09-variational-mi-note.html")
LN2, LN3 = log(2), log(3)


def kl(p, q):
    """D(p||q) in nats for dicts/lists of the same keys; p>0 => q>0 required."""
    keys = p.keys() if isinstance(p, dict) else range(len(p))
    s = 0.0
    for k in keys:
        if p[k] > 0:
            assert q[k] > 0
            s += float(p[k]) * log(float(p[k]) / float(q[k]))
    return s


def hb(a):
    return -a * log(a) - (1 - a) * log(1 - a)


# ---------- E09 source: X fair, Y = X xor N, N ~ Bern(1/4) ----------
B = (0, 1)
pXY = {(x, y): (F(3, 8) if x == y else F(1, 8)) for x in B for y in B}
pX = {x: sum(pXY[x, y] for y in B) for x in B}
pY = {y: sum(pXY[x, y] for x in B) for y in B}
assert pX == {0: F(1, 2), 1: F(1, 2)} and pY == {0: F(1, 2), 1: F(1, 2)}
# the construction X fair, N ~ Bern(1/4) independent gives exactly this joint
built = {k: F(0) for k in pXY}
for x, n in product(B, B):
    built[x, x ^ n] += F(1, 2) * (F(1, 4) if n else F(3, 4))
assert built == pXY
prod_law = {(x, y): pX[x] * pY[y] for x in B for y in B}
assert all(v == F(1, 4) for v in prod_law.values())
r = {k: pXY[k] / prod_law[k] for k in pXY}
assert r == {(0, 0): F(3, 2), (1, 1): F(3, 2), (0, 1): F(1, 2), (1, 0): F(1, 2)}
assert sum(prod_law[k] * r[k] for k in r) == 1  # E_product r = 1
I = kl(pXY, prod_law)
assert isclose(I, LN2 - hb(0.25), abs_tol=1e-15)
assert isclose(I, 0.1308120359, abs_tol=5e-11)
assert isclose(I / LN2, 0.1887218755, abs_tol=5e-11)
assert isclose(hb(0.25), 0.5623351446, abs_tol=5e-11)
assert isclose(sum(float(pXY[k]) * log(r[k]) for k in r), I, abs_tol=1e-15)  # I = E_joint ln r
assert isclose(log(1.5), 0.405465, abs_tol=5e-7) and isclose(log(0.5), -0.693147, abs_tol=5e-7)
ok("E09 joint (3/8,1/8;1/8,3/8), fair marginals, ratios (3/2,1/2), I = %.10f nats = %.10f bits, H(Y|X) = %.10f"
   % (I, I / LN2, hb(0.25)))
assert F(3, 8) + F(3, 8) == F(3, 4)  # joint agreement P(X=Y)
assert prod_law[0, 0] + prod_law[1, 1] == F(1, 2)  # product agreement
ok("agreement probability: joint 3/4, product 1/2")

# ---------- E05: Bayes joint-vs-product classification ----------
for k in pXY:
    post = pXY[k] / (pXY[k] + prod_law[k])  # equal prior 1/2 cancels
    assert post == r[k] / (1 + r[k])
    assert isclose(log(post / (1 - post)), log(r[k]), abs_tol=1e-15)
assert pXY[0, 0] / (pXY[0, 0] + prod_law[0, 0]) == F(3, 5)
assert pXY[0, 1] / (pXY[0, 1] + prod_law[0, 1]) == F(1, 3)
ok("equal prior: P(C=1|z) = r/(1+r) = 3/5 (agree), 1/3 (disagree); log-odds = ln r")
for pi in (F(1, 3), F(2, 3), F(1, 5)):
    for k in pXY:
        post = pi * pXY[k] / (pi * pXY[k] + (1 - pi) * prod_law[k])
        assert isclose(log(post / (1 - post)), log(r[k]) + log(pi / (1 - pi)), abs_tol=1e-14)
ok("unequal prior pi: log-odds = ln r + ln(pi/(1-pi))")
# Bayes accuracy (equal prior) is a different number from I
acc = sum(max(pXY[k], prod_law[k]) for k in pXY) / 2
assert acc == F(5, 8)
ok("Bayes joint-vs-product accuracy 5/8 = 0.625 versus I = 0.1308 nats (different quantities)")
# Population binary cross-entropy over the class posterior s(z) is minimized at the Bayes posterior
def bce(s):
    return sum(F(1, 2) * float(pXY[k]) * -log(s[k]) + F(1, 2) * float(prod_law[k]) * -log(1 - s[k]) for k in pXY)
bayes = {k: float(pXY[k] / (pXY[k] + prod_law[k])) for k in pXY}
best = bce(bayes)
random.seed(9)
for _ in range(2000):
    s = {k: min(max(bayes[k] + random.uniform(-0.2, 0.2), 1e-3), 1 - 1e-3) for k in pXY}
    assert bce(s) >= best - 1e-12
ok("population binary CE minimized at the Bayes posterior (2000 random perturbations)")

# ---------- E03: Barber-Agakov identity and gap ----------
HY = -sum(float(v) * log(v) for v in pY.values())
assert isclose(HY, LN2, abs_tol=1e-15)
pYgX = {(x, y): pXY[x, y] / pX[x] for x in B for y in B}


def BA(q):  # q[(x,y)] = q(y|x)
    return HY + sum(float(pXY[k]) * log(q[k]) for k in pXY)


def gap(q):
    return sum(float(pX[x]) * kl({y: pYgX[x, y] for y in B}, {y: q[x, y] for y in B}) for x in B)


def add_sub_terms(q):  # S13 three-term identity
    t1 = HY
    t2 = sum(float(pXY[k]) * log(q[k]) for k in pXY)
    t3 = sum(float(pXY[k]) * log(float(pYgX[k]) / q[k]) for k in pXY)
    return t1 + t2 + t3


random.seed(1)
for _ in range(500):
    q = {}
    for x in B:
        u = random.uniform(0.01, 0.99)
        q[x, 0], q[x, 1] = u, 1 - u
    assert isclose(I, add_sub_terms(q), abs_tol=1e-12)
    assert isclose(I - BA(q), gap(q), abs_tol=1e-12) and gap(q) >= -1e-15
qstar = {k: float(v) for k, v in pYgX.items()}
assert isclose(BA(qstar), I, abs_tol=1e-15) and gap(qstar) < 1e-15
ok("BA: I = H(Y) + E ln q + E ln(p/q) and I - BA(q) = E_X D(p(.|X)||q(.|X)) >= 0 (500 random q); equality at q = p(.|x)")
# a larger finite example with a non-binary alphabet and nonuniform marginals
random.seed(2)
X3, Y4 = range(3), range(4)
w = {(x, y): random.uniform(0.1, 1.0) for x in X3 for y in Y4}
tot = sum(w.values())
P2 = {k: v / tot for k, v in w.items()}
P2x = {x: sum(P2[x, y] for y in Y4) for x in X3}
P2y = {y: sum(P2[x, y] for x in X3) for y in Y4}
I2 = kl(P2, {(x, y): P2x[x] * P2y[y] for x in X3 for y in Y4})
H2y = -sum(v * log(v) for v in P2y.values())
for _ in range(200):
    q = {}
    for x in X3:
        v = [random.uniform(0.05, 1) for _ in Y4]
        s = sum(v)
        for y in Y4:
            q[x, y] = v[y] / s
    ba = H2y + sum(P2[k] * log(q[k]) for k in P2)
    g = sum(P2x[x] * kl({y: P2[x, y] / P2x[x] for y in Y4}, {y: q[x, y] for y in Y4}) for x in X3)
    assert isclose(I2 - ba, g, abs_tol=1e-12) and g >= 0
ok("BA identity on a 3x4 nonuniform finite positive law (200 random predictors)")
# unnormalized "q" breaks the bound: shows why q must be a conditional pmf
q_bad = {k: 1.0 for k in pXY}  # q(y|x)=1 for both y: sums to 2
assert BA(q_bad) > I
ok("unnormalized q(y|x) = 1 gives H(Y) + 0 = ln 2 > I: normalization is needed")

# B(a) = ln2 + (3/4) ln a + (1/4) ln(1-a)
def Bfun(a):
    return LN2 + 0.75 * log(a) + 0.25 * log(1 - a)


for a in (0.5, 0.6, 0.75, 0.3, 0.9):
    q = {(x, y): (a if x == y else 1 - a) for x in B for y in B}
    assert isclose(BA(q), Bfun(a), abs_tol=1e-15)
    assert isclose(I - Bfun(a), 0.75 * log(0.75 / a) + 0.25 * log(0.25 / (1 - a)), abs_tol=1e-15)
assert isclose(Bfun(0.5), 0.0, abs_tol=1e-15)
assert isclose(Bfun(0.6), 0.0809552798, abs_tol=5e-11)
assert isclose(Bfun(0.75), 0.1308120359, abs_tol=5e-11)
assert isclose(I - Bfun(0.6), 0.0498567561, abs_tol=5e-10)
ok("B(.5),B(.6),B(.75) = 0, %.10f, %.10f; gap at .6 = %.10f; gap = D(Bern(.75)||Bern(a))"
   % (Bfun(0.6), Bfun(0.75), I - Bfun(0.6)))

# ---------- E04: DV via a normalized tilt ----------
def dv(Pd, Qd, T):
    Z = sum(Qd[z] * exp(T[z]) for z in Qd)
    return sum(Pd[z] * T[z] for z in Pd) - log(Z), Z


random.seed(4)
for _ in range(300):
    n = random.randint(2, 6)
    p = [random.uniform(0.05, 1) for _ in range(n)]
    q = [random.uniform(0.05, 1) for _ in range(n)]
    sp, sq = sum(p), sum(q)
    Pd = {z: p[z] / sp for z in range(n)}
    Qd = {z: q[z] / sq for z in range(n)}
    T = {z: random.uniform(-3, 3) for z in range(n)}
    val, Z = dv(Pd, Qd, T)
    assert 0 < Z < float("inf")
    G = {z: Qd[z] * exp(T[z]) / Z for z in range(n)}
    assert isclose(sum(G.values()), 1.0, abs_tol=1e-12) and min(G.values()) > 0
    D = kl(Pd, Qd)
    assert isclose(kl(Pd, G), D - sum(Pd[z] * T[z] for z in Pd) + log(Z), abs_tol=1e-12)
    assert D >= val - 1e-12
    c = random.uniform(-5, 5)
    assert isclose(dv(Pd, Qd, {z: T[z] + c for z in T})[0], val, abs_tol=1e-12)
    Ts = {z: log(Pd[z] / Qd[z]) + c for z in Pd}
    vs, Zs = dv(Pd, Qd, Ts)
    assert isclose(vs, D, abs_tol=1e-12)
    assert isclose(Zs, exp(c), rel_tol=1e-12)  # c = 0: Z = 1
    Gs = {z: Qd[z] * exp(Ts[z]) / Zs for z in Pd}
    assert all(isclose(Gs[z], Pd[z], abs_tol=1e-12) for z in Pd)
    if D > 1e-6:
        assert dv(Pd, Qd, {z: 2 * log(Pd[z] / Qd[z]) for z in Pd})[0] < D - 1e-12
ok("DV: Z_T in (0,inf), G_T sums to 1, D(P||G_T) = D(P||Q) - E_P T + ln Z_T, bound, equality at ln(P/Q)+c, "
   "shift invariance, rescaling 2T* strictly below (300 random finite positive P,Q,T)")

# S21 tilt picture: Q uniform on 4 outcomes, e^T = (3,1,1,3)
Qu = [F(1, 4)] * 4
eT = [3, 1, 1, 3]
QeT = [Qu[i] * eT[i] for i in range(4)]
assert QeT == [F(3, 4), F(1, 4), F(1, 4), F(3, 4)] and sum(QeT) == 2
assert [v / 2 for v in QeT] == [F(3, 8), F(1, 8), F(1, 8), F(3, 8)]
ok("S21 tilt: Q = 1/4 each, Q e^T = (3/4,1/4,1/4,3/4), Z = 2, G = (3/8,1/8,1/8,3/8)")

# J(t) = 3t/4 - ln[(e^t + 1)/2], critic T_t = t 1{x=y}
def J(t):
    return 0.75 * t - log((exp(t) + 1) / 2)


for t in (0.0, 0.4, LN3, 1.7, log(9), -0.5, 3.0):
    T = {(x, y): t * (x == y) for x in B for y in B}
    val, Z = dv({k: float(v) for k, v in pXY.items()}, {k: float(v) for k, v in prod_law.items()}, T)
    assert isclose(val, J(t), abs_tol=1e-14)
    assert isclose(Z, (exp(t) + 1) / 2, rel_tol=1e-14)
assert isclose(J(0), 0, abs_tol=1e-15)
assert isclose(J(LN3), 0.1308120359, abs_tol=5e-11) and isclose(J(LN3), I, abs_tol=1e-15)
assert isclose(J(log(9)), 0.0384805206, abs_tol=5e-11)
assert isclose(0.75 * LN3, 0.823959, abs_tol=5e-7)
# J'(t) = 3/4 - e^t/(e^t+1) = 0 iff e^t = 3: unique maximizer (J concave)
for t in [i / 100 for i in range(-200, 500)]:
    assert J(t) <= J(LN3) + 1e-15
TG = {(x, y): LN3 * (x == y) for x in B for y in B}
ZG = sum(float(prod_law[k]) * exp(TG[k]) for k in TG)
assert isclose(ZG, 2.0, rel_tol=1e-14)
assert all(isclose(float(prod_law[k]) * exp(TG[k]) / ZG, float(pXY[k]), abs_tol=1e-15) for k in pXY)
ok("J(0), J(ln3), J(ln9) = 0, %.10f, %.10f; max at ln3 with Z = 2 and G = p_XY" % (J(LN3), J(log(9))))

# ---------- E06: sampled DV can exceed MI ----------
Pind = {(x, y): F(1, 4) for x in B for y in B}  # independent fair: P = Q, I = 0
assert kl(Pind, Pind) == 0
Tc = {(x, y): (LN3 if y == 1 else 0.0) for x in B for y in B}
pop, Zc = dv({k: float(v) for k, v in Pind.items()}, {k: float(v) for k, v in Pind.items()}, Tc)
assert isclose(pop, LN3 / 2 - LN2, abs_tol=1e-15) and isclose(pop, -0.143841, abs_tol=5e-7)
assert isclose(Zc, 2.0, rel_tol=1e-14)
# m = 1 joint draw and m' = 1 product draw (independent)
emp = {}
prob_exceed = F(0)
Eln = 0.0
for zj, zq in product(Pind, Pind):
    pr = Pind[zj] * Pind[zq]
    e = Tc[zj] - log(exp(Tc[zq]))
    Eln += float(pr) * Tc[zq]
    if e > 0:
        prob_exceed += pr
        assert isclose(e, LN3, abs_tol=1e-15)
assert prob_exceed == F(1, 4)
assert isclose(LN3, 1.098612, abs_tol=5e-7)
assert Eln <= log(Zc)  # Jensen: E ln Zhat <= ln Z for fixed T
assert isclose(Eln, LN3 / 2, abs_tol=1e-15)
ok("E06: I = 0, population DV = ln3/2 - ln2 = %.6f; sample DV = ln3 = %.6f > 0 with probability 1/4; "
   "E ln Zhat = %.6f <= ln Z = %.6f" % (pop, LN3, Eln, log(Zc)))
exp_emp = sum(float(Pind[zj] * Pind[zq]) * (Tc[zj] - Tc[zq]) for zj, zq in product(Pind, Pind))
assert isclose(exp_emp, 0.0, abs_tol=1e-15) and exp_emp > pop
ok("expected one-draw sample DV = 0 > population value -0.1438: upward bias for this fixed T")

# ---------- E05: shuffled pairs, n = 3, exact enumeration ----------
n = 3
P = {k: v for k, v in pXY.items()}
Q = prod_law
perms = list(permutations(range(n)))
law_shuf = {k: F(0) for k in P}
law_fixed = {k: F(0) for k in P}   # (X_1, Y_2): fixed distinct indices
joint_off = {}                     # law of ((X_1,Y_2),(X_2,Y_1))
for data in product(list(P), repeat=n):  # data[i] = (x_i, y_i), iid pairs
    pd = F(1)
    for d in data:
        pd *= P[d]
    law_fixed[data[0][0], data[1][1]] += pd
    key = ((data[0][0], data[1][1]), (data[1][0], data[0][1]))
    joint_off[key] = joint_off.get(key, F(0)) + pd
    for s in perms:  # uniform random permutation, fixed points allowed
        law_shuf[data[0][0], data[s[0]][1]] += pd / len(perms)
for k in P:
    assert law_shuf[k] == F(1, n) * P[k] + (1 - F(1, n)) * Q[k]
    assert law_fixed[k] == Q[k]
assert law_shuf[0, 0] == F(1, 3) * F(3, 8) + F(2, 3) * F(1, 4) == F(7, 24)
ok("shuffle n=3: law of (X_1, Y_sigma(1)) = (1/3)P + (2/3)Q exactly (e.g. 7/24 at (0,0)); fixed i != j gives Q")
a, b = ((0, 0), (0, 0)), None
marg1 = {k: sum(v for kk, v in joint_off.items() if kk[0] == k) for k in P}
marg2 = {k: sum(v for kk, v in joint_off.items() if kk[1] == k) for k in P}
assert marg1 == Q and marg2 == Q
assert joint_off[(0, 0), (0, 0)] == F(9, 64) != marg1[0, 0] * marg2[0, 0]
ok("(X_1,Y_2) and (X_2,Y_1) each ~ Q but are dependent: joint mass 9/64 at both (0,0), not 1/16")
# general n: P(sigma(i) = i) = 1/n for a uniform permutation
for m in range(2, 7):
    fixed = sum(1 for s in permutations(range(m)) if s[0] == 0)
    assert F(fixed, len(list(permutations(range(m))))) == F(1, m)
ok("uniform permutation keeps a given index fixed with probability 1/n (n = 2..6)")

# ---------- plots (S17 B(a), S28 J(t)): regenerate geometry, compare with the deck ----------
# viewBox 1000x280; X = 140 + 800 (u - u0)/(u1 - u0); Y = 120 - 625 v  (v in nats, v in [-0.16, 0.16])
def Ymap(v):
    return 120 - 625 * v


def curve(f, u0, u1, n=56):
    pts = []
    for i in range(n + 1):
        u = u0 + (u1 - u0) * i / n
        pts.append("%.1f,%.1f" % (140 + 800 * (u - u0) / (u1 - u0), Ymap(f(u))))
    return " ".join(pts)


A0, A1 = 0.40, 0.95
T0, T1 = -0.5, 3.0
plots = {
    "v9-ba-curve": curve(Bfun, A0, A1),
    "v9-dv-curve": curve(J, T0, T1),
}
marks = {
    "v9-ba-m1": (140 + 800 * (0.5 - A0) / (A1 - A0), Ymap(Bfun(0.5))),
    "v9-ba-m2": (140 + 800 * (0.6 - A0) / (A1 - A0), Ymap(Bfun(0.6))),
    "v9-ba-m3": (140 + 800 * (0.75 - A0) / (A1 - A0), Ymap(Bfun(0.75))),
    "v9-dv-m1": (140 + 800 * (0 - T0) / (T1 - T0), Ymap(J(0))),
    "v9-dv-m2": (140 + 800 * (LN3 - T0) / (T1 - T0), Ymap(J(LN3))),
    "v9-dv-m3": (140 + 800 * (log(9) - T0) / (T1 - T0), Ymap(J(log(9)))),
}
if os.environ.get("EMIT"):
    for k, v in plots.items():
        print(k, v)
    for k, (x, y) in marks.items():
        print(k, "%.1f %.1f" % (x, y))
    print("I line Y = %.1f" % Ymap(I))
deck = open(DECK, encoding="utf-8").read()
for k, v in plots.items():
    m = re.search(r'id="%s" points="([^"]+)"' % k, deck)
    assert m, k
    got = [tuple(map(float, p.split(","))) for p in m.group(1).split()]
    want = [tuple(map(float, p.split(","))) for p in v.split()]
    assert len(got) == len(want) and all(abs(g[0] - w[0]) < 0.06 and abs(g[1] - w[1]) < 0.06 for g, w in zip(got, want)), k
for k, (x, y) in marks.items():
    m = re.search(r'id="%s" cx="([\d.]+)" cy="([\d.]+)"' % k, deck)
    assert m, k
    assert abs(float(m.group(1)) - x) < 0.06 and abs(float(m.group(2)) - y) < 0.06, k
for k in ("v9-ba-I", "v9-dv-I"):
    m = re.search(r'id="%s" x1="[\d.]+" y1="([\d.]+)"' % k, deck)
    assert m and abs(float(m.group(1)) - Ymap(I)) < 0.06, k
ok("S17 and S28 curves, markers and true-I lines match the formulas (viewBox map in the deck comments)")

# ---------- structure: IDs, page numbers, timing ----------
ids_deck = re.findall(r"<!-- (S\d\d[a-z]?) — ", deck)
note = open(NOTE, encoding="utf-8").read()
ids_note = re.findall(r"<!-- (S\d\d[a-z]?) — ", note)
assert ids_deck == ids_note, (ids_deck, ids_note)
base = sorted({re.match(r"S\d\d", s).group(0) for s in ids_deck})
assert base == ["S%02d" % i for i in range(1, 37)], base
nslides = len(re.findall(r'<div class="slide[ "]', deck))
assert nslides == len(ids_deck) == 65, nslides
assert re.findall(r"<!-- (S\d\d[a-z]?) — (.*?) -->", deck) == re.findall(r"<!-- (S\d\d[a-z]?) — (.*?) -->", note)
assert re.search(r'id="slideNum">1 / %d<' % nslides, deck)
heads = re.findall(r"<h2>(\d+)\. ", note)
assert [int(h) for h in heads] == list(range(1, nslides + 1))
paces = re.findall(r'<p class="pace">([^&]+) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', note)
assert len(paces) == nslides
el, secs = 0.0, {}
row_minutes = {}
for sid, (sec, m, e) in zip(ids_deck, paces):
    el += float(m)
    assert isclose(el, float(e), abs_tol=1e-9), (sid, el, e)
    secs[sec] = secs.get(sec, 0) + float(m)
    row_minutes[sid[:3]] = row_minutes.get(sid[:3], 0) + float(m)
assert isclose(el, 90.0)
# baseline group minutes (plan-v1 §5 P1): children of each baseline slide sum to its minutes
group_min = {"S01": .5, "S02": 1, "S03": 1.5, "S04": .5, "S05": 2, "S06": 3, "S07": 2.5, "S08": 4,
             "S09": 2, "S10": .5, "S11": 2, "S12": 3, "S13": 5, "S14": 3.5, "S15": 2.5, "S16": 2,
             "S17": 3, "S18": 2.5, "S19": 3, "S20": .5, "S21": 3, "S22": 3, "S23": 3.5, "S24": 5,
             "S25": 3, "S26": 2, "S27": 3.5, "S28": 3.5, "S29": 3, "S30": 3, "S31": 3.5, "S32": 2.5,
             "S33": 2.5, "S34": 2, "S35": 2, "S36": .5}
assert all(isclose(row_minutes[g], v, abs_tol=1e-9) for g, v in group_min.items()) and set(row_minutes) == set(group_min), row_minutes
assert secs == {"Opening": 3, "Joint and Product": 14, "Conditional Prediction": 27,
                "Variational Critics": 43.5, "Closing": 2.5}, secs
ok("%d slides, IDs paired with %d note articles, page numbers 1..%d, slide counter, elapsed time 90 min; "
   "blocks 3/14/27/43.5/2.5; 36 baseline group minutes preserved; titles paired" % (nslides, len(ids_note), nslides))

print("ALL CHECKS PASSED")
