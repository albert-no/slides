#!/usr/bin/env python3
"""Checks for lecture06-rate-distortion (deck + note).
Every number shown in the deck or note is recomputed here; finite proof steps of the
random-coding argument are also checked by exact enumeration on a small block length.
Also regenerates the S24 binary R(D) curve (SVG path) and asserts that the deck uses it.
Run from the topic folder:  python3 checks/check-rd.py
Plain Python 3 (fractions, math, itertools, random); no third-party packages."""
from fractions import Fraction as F
from itertools import product
from math import comb, log2, exp, ceil, isclose, log
import os, random, re

ok = lambda msg: print("OK  ", msg)

def H(ps):
    return -sum(float(p) * log2(float(p)) for p in ps if p > 0)

def Hb(p):
    return H([p, 1 - p])

def mi(px, q):
    """I(X;Xhat) in bits for source pmf px[x] and channel q[x][xh]."""
    nx, nh = len(px), len(q[0])
    pxh = [sum(px[x] * q[x][h] for x in range(nx)) for h in range(nh)]
    s = 0.0
    for x in range(nx):
        for h in range(nh):
            j = px[x] * q[x][h]
            if j > 0:
                s += float(j) * log2(float(q[x][h]) / float(pxh[h]))
    return s

def dist(px, q, d):
    return sum(px[x] * q[x][h] * d[x][h] for x in range(len(px)) for h in range(len(q[0])))

# ---------- S03: same error, two distortion measures ----------
x = 3
ham = lambda a, b: int(a != b)
sq = lambda a, b: (a - b) ** 2
assert (ham(x, 2), ham(x, 0)) == (1, 1)
assert (sq(x, 2), sq(x, 0)) == (1, 9)
ok("S03b: x=3, xhat=2 vs 0 -> Hamming 1,1; squared 1,9")

# ---------- S10: zero-rate distortion ----------
# fair bit, Hamming: D0 = min_xh E d(X,xh) = 1/2
D0_fair = min(F(1, 2) * ham(0, h) + F(1, 2) * ham(1, h) for h in (0, 1))
assert D0_fair == F(1, 2)
# independent reproduction Bern(r): E d = 1/2 for every r (cannot go below D0)
for r in [F(k, 10) for k in range(11)]:
    assert F(1, 2) * r + F(1, 2) * (1 - r) == F(1, 2)
ok("S10/S24: fair bit Hamming D0 = 1/2; independent reproductions give exactly 1/2")
# S27: biased bit Bern(1/4): D0 = 1/4 at constant 0; independent Bern(r) gives 1/4 + r/2
D0_b = min(F(3, 4) * ham(0, h) + F(1, 4) * ham(1, h) for h in (0, 1))
assert D0_b == F(1, 4)
for r in [F(k, 20) for k in range(21)]:
    assert F(3, 4) * r + F(1, 4) * (1 - r) == F(1, 4) + r / 2
ok("S27b: biased bit P(X=1)=1/4, D=1/4: D0=1/4; independent Bern(r) costs 1/4 + r/2 -> only r=0")

# ---------- S12: mixing two test channels (random finite checks) ----------
rng = random.Random(6)
def rand_pmf(k):
    w = [rng.random() for _ in range(k)]
    s = sum(w)
    return [v / s for v in w]
for trial in range(500):
    nx, nh = rng.randint(2, 4), rng.randint(2, 4)
    px = rand_pmf(nx)
    q1 = [rand_pmf(nh) for _ in range(nx)]
    q2 = [rand_pmf(nh) for _ in range(nx)]
    d = [[rng.random() for _ in range(nh)] for _ in range(nx)]
    lam = rng.random()
    ql = [[lam * q1[a][b] + (1 - lam) * q2[a][b] for b in range(nh)] for a in range(nx)]
    assert isclose(dist(px, ql, d), lam * dist(px, q1, d) + (1 - lam) * dist(px, q2, d), abs_tol=1e-12)
    # I(X; Xhat, Theta) with Theta ~ Bern(lam) independent of X equals the weighted sum
    I_joint = 0.0
    for th, (w, qq) in enumerate([(lam, q1), (1 - lam, q2)]):
        I_joint += w * mi(px, qq)
    assert mi(px, ql) <= I_joint + 1e-12
ok("S12a2/S12b1: 500 random mixes: distortion mixes linearly; I(q_lambda) <= lambda I1 + (1-lambda) I2")

# ---------- S21-S24: binary rate-distortion ----------
D = F(1, 4)
hb = Hb(D)
R = 1 - hb
assert isclose(hb, 0.8112781244591328, rel_tol=1e-12)
assert isclose(R, 0.1887218755408672, rel_tol=1e-12)
assert round(R, 3) == 0.189 and round(R, 4) == 0.1887
ok(f"S24: H_b(1/4) = {hb:.10f}; R(1/4) = 1 - H_b(1/4) = {R:.10f} bits/symbol (0.189)")
assert 1 - Hb(0) == 1 and isclose(1 - Hb(F(1, 2)), 0.0, abs_tol=1e-15)
ok("S24: endpoints R(0) = 1, R(1/2) = 0")
# S23: backward channel joint law and its checks
joint = {(xx, h): (F(1, 2) * ((1 - D) if xx == h else D)) for xx in (0, 1) for h in (0, 1)}
assert sum(joint.values()) == 1
assert joint[(0, 0)] + joint[(0, 1)] == F(1, 2)               # X fair
assert joint[(0, 1)] + joint[(1, 0)] == D                      # P(X != Xhat) = D
qf = [[joint[(xx, h)] / F(1, 2) for h in (0, 1)] for xx in (0, 1)]
assert qf == [[F(3, 4), F(1, 4)], [F(1, 4), F(3, 4)]]          # forward law = BSC(1/4)
assert isclose(mi([F(1, 2), F(1, 2)], qf), R, rel_tol=1e-12)
ok("S23a-S23c: backward channel at D=1/4: X fair, distortion 1/4, forward BSC(1/4), I = 1 - H_b(1/4)")
# S22: lower bound I >= 1 - H_b(P(E=1)) >= 1 - H_b(D) for random fair-source channels
for trial in range(2000):
    a, b = rng.random(), rng.random()          # q(1|0)=a, q(0|1)=b
    q = [[1 - a, a], [b, 1 - b]]
    pe = 0.5 * a + 0.5 * b
    I = mi([0.5, 0.5], q)
    assert I >= 1 - Hb(pe) - 1e-12
    if pe <= 0.5:
        for Dt in (pe, min(0.5, pe + 0.1)):
            assert I >= 1 - Hb(Dt) - 1e-12
ok("S22b: 2000 random channels on a fair bit satisfy I >= 1 - H_b(P(E=1)) >= 1 - H_b(D)")
# binary R_I by brute force on a grid of channels agrees with 1 - H_b(D)
grid = [k / 200 for k in range(201)]
for Dt in (0.05, 0.1, 0.25, 0.4):
    best = min(mi([0.5, 0.5], [[1 - a, a], [b, 1 - b]])
               for a in grid for b in grid if 0.5 * a + 0.5 * b <= Dt + 1e-12)
    assert best >= 1 - Hb(Dt) - 1e-9 and best <= 1 - Hb(Dt) + 1e-9
ok("S24: grid minimisation over channels reproduces 1 - H_b(D) at D = 0.05, 0.1, 0.25, 0.4")

# ---------- S26: one uniform candidate vs a radius-6 Hamming ball, n = 24 ----------
n, rad = 24, 6
terms = [comb(n, k) for k in range(rad + 1)]
assert terms == [1, 24, 276, 2024, 10626, 42504, 134596]
ball = sum(terms)
assert ball == 190051 and 2 ** n == 16777216
p_hit = F(ball, 2 ** n)
assert isclose(float(p_hit), 0.0113279223442, rel_tol=1e-10)
ok(f"S26a: sum_(k<=6) C(24,k) = {ball}; hit probability {ball}/{2**n} = {float(p_hit):.10f}")
M_asym = 2 ** (n * R)
assert isclose(M_asym, 23.09, abs_tol=0.01) and ceil(M_asym) == 24
p_any = 1 - (1 - p_hit) ** 24
assert round(float(p_any), 4) == 0.2392 and round(float(p_any), 2) == 0.24
assert round(float(24 * p_hit), 2) == 0.27
ok(f"S26b: 2^(24 R(1/4)) = {M_asym:.2f} -> 24 candidates; P(some hit) = {float(p_any):.4f}; expected hits = {float(24*p_hit):.4f}")
# ball bound used in the note: |B| <= 2^(n H_b(1/4)) and per-candidate probability <= 2^(-n R(1/4))
assert ball <= 2 ** (n * hb) and float(p_hit) <= 2 ** (-n * R)
ok(f"note S26a: ball bound 2^(-24 R) = {2**(-n*R):.4f} >= {float(p_hit):.4f}")

# ---------- S30-S38: finite checks of the coverage proof (exact enumeration, n = 10) ----------
# Asymmetric example so that G_n is a proper subset: source P(X=1)=0.3, Hamming distortion,
# test channel q(.|0) = (0.9, 0.1), q(.|1) = (0.3, 0.7); delta = 0.1.
nn, delta = 10, 0.1
pX = {0: 0.7, 1: 0.3}
q1 = {(0, 0): 0.9, (0, 1): 0.1, (1, 0): 0.3, (1, 1): 0.7}
pxh = {b: sum(pX[a] * q1[(a, b)] for a in (0, 1)) for b in (0, 1)}
d0 = sum(pX[a] * q1[(a, b)] * (a != b) for a in (0, 1) for b in (0, 1))
I = mi([pX[0], pX[1]], [[q1[(0, 0)], q1[(0, 1)]], [q1[(1, 0)], q1[(1, 1)]]])
def dens(xs, ys):
    return sum(log2(q1[(a, b)] / pxh[b]) for a, b in zip(xs, ys))
def qn(xs, ys):
    pr = 1.0
    for a, b in zip(xs, ys):
        pr *= q1[(a, b)]
    return pr
def pn(seq, law):
    pr = 1.0
    for a in seq:
        pr *= law[a]
    return pr
seqs = list(product((0, 1), repeat=nn))
def good(xs, ys):
    return dens(xs, ys) / nn <= I + delta + 1e-12 and \
        sum(a != b for a, b in zip(xs, ys)) / nn <= d0 + delta + 1e-12
P_bad_joint = P_bad_src = 0.0
n_good_src = 0
for xs in seqs:
    px_ = pn(xs, pX)
    cond_good = sum(qn(xs, ys) for ys in seqs if good(xs, ys))
    P_bad_joint += px_ * (1 - cond_good)
    for ys in seqs[::97]:   # change of law on the joint support (all pairs have q > 0 here)
        assert isclose(pn(ys, pxh), qn(xs, ys) * 2 ** (-dens(xs, ys)), rel_tol=1e-10)
    if cond_good >= 0.5:
        n_good_src += 1
        hit = sum(pn(ys, pxh) for ys in seqs if good(xs, ys))
        assert hit >= 0.5 * 2 ** (-nn * (I + delta)) * (1 - 1e-12)
    else:
        P_bad_src += px_
assert 0 < n_good_src < len(seqs)
assert P_bad_src <= 2 * P_bad_joint + 1e-12
ok(f"S31b-S35b (n=10, delta=0.1, I={I:.4f}, d0={d0:.2f}): change of law exact; |G_n| = {n_good_src}/{len(seqs)}; "
   f"P(bad source) = {P_bad_src:.4f} <= 2 P(bad pair) = {2*P_bad_joint:.4f}; hit >= (1/2)2^(-n(I+delta)) on G_n")
# S36: (1-u)^M <= exp(-M u)
for u in (1e-4, 0.01, 0.2, 0.9):
    for M in (1, 10, 1000):
        assert (1 - u) ** M <= exp(-M * u) + 1e-15
ok("S36a/S36b: (1-u)^M <= exp(-M u) on a grid")
# S39: ceil(2^(nR)) rate overhead <= 1/n
for nR in (0.3, 4.53, 17.2, 189.0):
    for nb in (24, 100, 1000):
        Mv = ceil(2 ** nR)
        assert log2(Mv) <= nR + 1 + 1e-12
ok("S39b: log2 ceil(2^(nR)) <= nR + 1, so the rate overhead is at most 1/n")

# ---------- S41: size of an exhaustive random codebook ----------
nL, RL = 1000, F(19, 100)
assert nL * RL == 190
ok("S41a: n = 1000, R = 0.19 -> 2^190 codewords of 1000 bits each")

# ---------- S24 figure: binary R(D) curve ----------
# Geometry: viewBox 0 0 1000 460; X = 120 + 1100*D (D in [0, 0.75]); Y = 400 - 330*R.
X = lambda Dv: 120 + 1100 * Dv
Y = lambda Rv: 400 - 330 * Rv
pts = []
for k in range(0, 51):
    Dv = k / 100
    Rv = 1 - Hb(Dv) if 0 < Dv < 0.5 else (1.0 if Dv == 0 else 0.0)
    pts.append(f"{X(Dv):.1f},{Y(Rv):.1f}")
path = "M " + " L ".join(pts) + f" L {X(0.75):.1f},{Y(0):.1f}"
mark = (round(X(0.25), 1), round(Y(R), 1))
assert mark == (395.0, 337.7)
deck = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lecture06-rate-distortion.html")
if os.path.exists(deck):
    src = open(deck, encoding="utf-8").read()
    assert path in src, "S24 curve path in deck differs from the regenerated one"
    ok("S24 figure: deck path equals the regenerated curve; marker at (395.0, 337.7)")
else:
    print("PATH", path)

# ---------- structure: deck and note carry the same slide IDs (clarity split, 74 pages) ----------
import re as _re
_note = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lecture06-rate-distortion-note.html")
if os.path.exists(deck) and os.path.exists(_note):
    _d = _re.findall(r'<div class="slide[^"]*" data-slide-id="([^"]+)"', src)
    _n = _re.findall(r'<article data-slide-id="([^"]+)"', open(_note, encoding="utf-8").read())
    assert _d == _n, "deck and note slide-ID sequences differ"
    assert len(_d) == len(set(_d)) == 74, len(_d)
    assert "S09" in _d and f"1 / {len(_d)}" in src
    ok(f"structure: {len(_d)} deck slides = {len(_n)} note articles, same ID order; S09 present; 1 / {len(_d)}")

print("ALL CHECKS PASSED")
