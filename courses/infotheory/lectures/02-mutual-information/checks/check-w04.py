#!/usr/bin/env python3
"""Exact checks for folder 02-mutual-information (lecture 4 and problem session 4).
Every number shown on the slides or in the notes that comes from a worked example is
recomputed here. Prints OK lines; any mismatch fails an assertion.
Run: python3 checks/check-w04.py"""
from fractions import Fraction as F
from itertools import product
from math import log2, isclose

def H(ps):
    return -sum(float(p) * log2(p) for p in ps if p > 0)

def marg(joint, i):
    out = {}
    for k, p in joint.items():
        out[k[i]] = out.get(k[i], 0) + p
    return out

def Hj(joint):
    return H(joint.values())

def cond_H(joint, target, given):
    """H(target | given) for index tuples target, given."""
    pg, pjg = {}, {}
    for k, p in joint.items():
        g = tuple(k[i] for i in given)
        t = tuple(k[i] for i in target)
        pg[g] = pg.get(g, 0) + p
        pjg[(t, g)] = pjg.get((t, g), 0) + p
    return H(pjg.values()) - H(pg.values())

def ok(msg):
    print('OK', msg)

# ---- E07: correlated table, rows A, columns B: (1/2, 1/4; 0, 1/4) ----
J = {(0, 0): F(1, 2), (0, 1): F(1, 4), (1, 0): F(0), (1, 1): F(1, 4)}
assert sum(J.values()) == 1
pA, pB = marg(J, 0), marg(J, 1)
assert pA == {0: F(3, 4), 1: F(1, 4)} and pB == {0: F(1, 2), 1: F(1, 2)}
HA, HB, HAB = H(pA.values()), H(pB.values()), Hj(J)
assert isclose(HA, 0.8112781245, abs_tol=1e-10) and isclose(HB, 1) and isclose(HAB, 1.5)
# conditionals
pA_B0 = {a: J[(a, 0)] / pB[0] for a in (0, 1)}
pA_B1 = {a: J[(a, 1)] / pB[1] for a in (0, 1)}
assert pA_B0 == {0: 1, 1: 0} and pA_B1 == {0: F(1, 2), 1: F(1, 2)}
HA_B0, HA_B1 = H(pA_B0.values()), H(pA_B1.values())
assert HA_B0 == 0 and isclose(HA_B1, 1)
HA_B = float(pB[0]) * HA_B0 + float(pB[1]) * HA_B1
assert isclose(HA_B, 0.5) and isclose(HA_B, cond_H(J, (0,), (1,)))
assert isclose(HAB, HB + HA_B)                       # chain rule
HB_A = cond_H(J, (1,), (0,))
assert isclose(HB_A, 0.6887218755, abs_tol=1e-10) and isclose(HAB, HA + HB_A)
I = HA - HA_B
assert isclose(I, 0.3112781245, abs_tol=1e-10) and isclose(I, HB - HB_A) and isclose(I, HA + HB - HAB)
KL = sum(float(p) * log2(p / (pA[a] * pB[b])) for (a, b), p in J.items() if p > 0)
assert isclose(I, KL)
assert HA_B1 > HA                                     # strict one-event increase
ok(f'E07 H(A)={HA:.3f} H(B)={HB:.0f} H(A,B)={HAB} H(A|B)={HA_B} H(B|A)={HB_A:.3f} I={I:.3f} H(A|B=1)={HA_B1:.0f}')

# ---- E08: relabel (Y,T) = (A,B); optimal log-loss with and without the feature ----
def logloss(joint, q):  # q[(y,t)] = q(y|t)
    return -sum(float(p) * log2(q[k]) for k, p in joint.items() if p > 0)
q_true = {(y, t): J[(y, t)] / pB[t] if J[(y, t)] > 0 else F(0) for y in (0, 1) for t in (0, 1)}
assert isclose(logloss(J, q_true), HA_B)
q_nofeat = {(y, t): pA[y] for y in (0, 1) for t in (0, 1)}
assert isclose(logloss(J, q_nofeat), HA)
# any other conditional predictor is worse: L(q) = H(Y|T) + E_T D(p(.|t) || q(.|t))
q_other = {(0, 0): F(9, 10), (1, 0): F(1, 10), (0, 1): F(3, 5), (1, 1): F(2, 5)}
Lo = logloss(J, q_other)
D = sum(float(pB[t]) * sum(float(q_true[(y, t)]) * log2(q_true[(y, t)] / q_other[(y, t)])
        for y in (0, 1) if q_true[(y, t)] > 0) for t in (0, 1))
assert isclose(Lo, HA_B + D) and Lo > HA_B
ok(f'E08 no-feature loss {HA:.3f}, with-feature loss {HA_B}, gain {HA-HA_B:.3f} = I(Y;T)')

# ---- E05: XOR, U,V fair independent, Y = U xor V ----
X3 = {(u, v, u ^ v): F(1, 4) for u, v in product((0, 1), repeat=2)}  # (U,V,Y)
I_UV = H(marg(X3, 0).values()) + H(marg(X3, 1).values()) - H(X3.values())  # (U,V) determines Y
assert isclose(I_UV, 0)
HV_Y, HV_UY = cond_H(X3, (1,), (2,)), cond_H(X3, (1,), (0, 2))
assert isclose(HV_Y, 1) and isclose(HV_UY, 0) and isclose(HV_Y - HV_UY, 1)
# identical copies: A = B = C fair bit -> I(A;B)=1, I(A;B|C)=0
C3 = {(b, b, b): F(1, 2) for b in (0, 1)}
assert isclose(H(marg(C3, 0).values()) - cond_H(C3, (0,), (1,)), 1)
assert isclose(cond_H(C3, (0,), (2,)) - cond_H(C3, (0,), (1, 2)), 0)
ok('E05 XOR: I(U;V)=0, H(V|Y)=1, H(V|U,Y)=0, I(U;V|Y)=1; copies: I=1 -> I(.|C)=0')

# ---- E09: parity representation ----
P = {}
for u, v in product((0, 1), repeat=2):
    P[(u, v, u ^ v, u ^ v, u)] = F(1, 4)  # (U,V,Y,T,R)
idx = {'U': 0, 'V': 1, 'Y': 2, 'T': 3, 'R': 4}
def Hs(*names):
    m = {}
    for k, p in P.items():
        kk = tuple(k[idx[n]] for n in names)
        m[kk] = m.get(kk, 0) + p
    return H(m.values())
def MI(a, b):  # a, b: tuples of names
    return Hs(*a) + Hs(*b) - Hs(*a, *b)
X = ('U', 'V')
assert isclose(Hs(*X), 2)
assert isclose(MI(X, ('T',)), 1) and isclose(MI(X, ('R',)), 1)
assert isclose(MI(('Y',), ('T',)), 1) and isclose(MI(('Y',), ('R',)), 0)
assert isclose(MI(('Y',), X), 1)
assert isclose(Hs('Y', 'T') - Hs('T'), 0) and isclose(Hs('Y', 'R') - Hs('R'), 1)
assert isclose(Hs('T', *X) - Hs(*X), 0)              # deterministic: H(T|X)=0
ok('E09 H(X)=2, I(X;T)=I(X;R)=1, I(Y;T)=I(Y;X)=1, I(Y;R)=0, H(Y|T)=0, H(Y|R)=1')
# affine threshold heads on raw X: predict 1 iff w1 u + w2 v + b > 0
pts = [((u, v), u ^ v) for u, v in product((0, 1), repeat=2)]
pred = lambda u, v: int(u + v > F(1, 2))
assert sum(pred(*x) == y for x, y in pts) == 3          # U+V>1/2 gets 3 of 4
# perfect affine separation impossible: score(1,0)+score(0,1) = score(0,0)+score(1,1)
# brute-force small integer/half-integer grid as an extra sanity check
grid = [F(k, 2) for k in range(-6, 7)]
best = max(sum(int(w1 * u + w2 * v + b > 0) == y for (u, v), y in pts)
           for w1 in grid for w2 in grid for b in grid)
assert best == 3
assert all(int(t > F(1, 2)) == y for (u, v), y in pts for t in [u ^ v])
ok('E09 affine head on raw (U,V): best 3/4 (U+V>1/2); threshold on T at 1/2: 4/4')

# ---- E06: finite bottleneck K ----
for K in (2, 4, 16):
    assert isclose(log2(K), {2: 1, 4: 2, 16: 4}[K])
ok('E06 log2 K values')

# ---- E10: Midterm 2024 P1(2)(b-c) ----
p = [F(1, 2), F(1, 4), F(1, 8), F(1, 16), F(1, 32), F(1, 32)]
assert sum(p) == 1
Hs6 = sum(pi * F(int(log2(1 / pi))) for pi in p)  # dyadic: log(1/p) integer
assert Hs6 == F(31, 16) and isclose(H(p), 31 / 16)
assert max(p) == F(1, 2) and p.count(max(p)) == 1
gap = abs(F(1) - Hs6)
assert gap == F(15, 16) and not gap <= F(1, 10) and gap <= 1
counts = [16, 8, 4, 2, 1, 1]
assert sum(counts) == 32 and all(F(c, 32) == pi for c, pi in zip(counts, p))
rate = sum(F(c, 32) * F(int(log2(1 / pi))) for c, pi in zip(counts, p))
assert rate == F(31, 16)
ok('E10 H=31/16, mode A^n prob 2^-n, deviation 15/16 (fails 0.1, passes 1), n=32 type rate 31/16')

# ---- E11: strong -> weak typicality bound, numerical spot check ----
import random
random.seed(4)
for _ in range(2000):
    m = random.randint(2, 5)
    w = [random.random() + 0.05 for _ in range(m)]
    pp = [x / sum(w) for x in w]
    n = random.randint(1, 60)
    seq = random.choices(range(m), weights=pp, k=n)
    qh = [seq.count(i) / n for i in range(m)]
    eps = max(abs(qh[i] - pp[i]) for i in range(m)) + 1e-9   # smallest eps making x^n strongly typical
    lhs = abs(-sum(log2(pp[s]) for s in seq) / n - H(pp))
    assert lhs < eps / min(pp) * H(pp)
ok('E11 strong-to-weak bound holds on 2000 random nondegenerate cases')
# ---- P3 ----
# S33/S38: DPI gaps and posterior criterion on the parity example
def CMI(a, b, c):  # I(a;b|c)
    return Hs(*a, *c) + Hs(*b, *c) - Hs(*a, *b, *c) - Hs(*c)
assert isclose(CMI(('Y',), X, ('T',)), 0) and isclose(CMI(('Y',), X, ('R',)), 1)
assert isclose(MI(('Y',), X) - MI(('Y',), ('T',)), CMI(('Y',), X, ('T',)))
assert isclose(Hs(*X, 'T') - Hs('T'), 1)                   # H(X|T)=1: one input bit discarded
for u, v in product((0, 1), repeat=2):                     # p(y|x) = p(y|t(x))
    for y in (0, 1):
        pyx = F(int(y == u ^ v))
        t = u ^ v
        pyt = sum(q for k, q in P.items() if k[2] == y and k[3] == t) / sum(q for k, q in P.items() if k[3] == t)
        assert pyx == pyt
# S40a: same impossibility under the ">= 0" convention
best_ge = max(sum(int(w1 * u + w2 * v + b >= 0) == y for (u, v), y in pts)
              for w1 in grid for w2 in grid for b in grid)
assert best_ge == 3
ok('P3 I(Y;X|T)=0, I(Y;X|R)=1, H(X|T)=1, p(y|x)=p(y|t(x)); affine >=0 head also best 3/4')
# S36: X uniform on 8, T = X//2, Z = 3T + N, N uniform{0,1,2} independent
B = {}
for x in range(8):
    for n in range(3):
        B[(x, x // 2, 3 * (x // 2) + n)] = F(1, 24)
def Ib(i, j):
    return H(marg(B, i).values()) + H(marg(B, j).values()) - H(
        [sum(q for k, q in B.items() if (k[i], k[j]) == kk) for kk in {(k[i], k[j]) for k in B}])
assert len(marg(B, 2)) == 12 and isclose(Ib(0, 1), 2) and isclose(Ib(0, 2), 2)
ok('P3 bottleneck 8->4->12: I(X;T)=I(X;Z)=2=log2 4')
# S35: stochastic encoder ignoring X: T uniform on K, independent of X -> H(T)=log K, I(X;T)=0
for K in (2, 4, 16):
    S = {(x, t): F(1, 8 * K) for x in range(8) for t in range(K)}
    assert isclose(H(marg(S, 1).values()), log2(K))
    assert isclose(H(marg(S, 0).values()) + H(marg(S, 1).values()) - Hj(S), 0, abs_tol=1e-12)
ok('P3 stochastic encoder independent of X: H(T)=log2 K, I(X;T)=0')

print('ALL CHECKS PASSED')
