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

# ---- P1 (lecture S06, S12, S13): exact forms used on slides/notes ----
assert HAB == float(F(1, 2) * 1 + F(1, 4) * 2 + F(1, 4) * 2)          # S06 cell-by-cell sum, log 2 = 1, log 4 = 2
assert isclose(HA, 2 - 0.75 * log2(3)) and round(HA, 3) == 0.811       # S13 H_b(1/4) = 2 - (3/4) log 3
assert isclose(HA, 0.25 * 2 + 0.75 * log2(F(4, 3)))                    # H_b(1/4) = (1/4)log4 + (3/4)log(4/3)
assert isclose(HB + HA_B, 1.5) and isclose(HA_B1 - HA, 0.75 * log2(3) - 1)  # S12 check; S13 excess
assert not all(max(J[(a, b)] / pB[b] for a in (0, 1)) == 1 for b in (0, 1))  # S14: A is not a function of B here
assert isclose(HB_A, 0.75 * H([F(2, 3), F(1, 3)]))                     # S09 note: H(B|A) = (3/4) H_b(1/3)
ok(f'P1 H(A,B) cell sum 1.5, H_b(1/4)=2-(3/4)log3={HA:.4f}, excess H(A|B=1)-H(A)={HA_B1-HA:.4f}')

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
# ---- P4: problems04 extra numbers (S05, S08) ----
from math import comb
assert F(1, 2) ** 32 == F(1, 2 ** 32) and isclose(2.0 ** -32, 2.33e-10, rel_tol=2e-3)
# one string of type (16,8,4,2,1,1): probability prod p^N = 2^-(32*31/16) = 2^-62
pt = F(1)
for c, pi in zip(counts, p):
    pt *= pi ** c
assert pt == F(1, 2 ** 62) and 32 * Hs6 == 62
mult = comb(32, 16) * comb(16, 8) * comb(8, 4) * comb(4, 2) * comb(2, 1) * comb(1, 1)
assert mult == 6498159880212000 and isclose(float(mult), 6.50e15, rel_tol=1e-3)
mass = mult * pt
assert isclose(float(mass), 0.00141, rel_tol=1e-3) and mass > F(1, 2 ** 32)
ok('P4 p(A^32)=2^-32~2.33e-10; type (16,8,4,2,1,1): each string 2^-62, 6.50e15 strings, mass ~0.00141')

# ---- P2 ----
# exact closed forms for the correlated table, and the MI identities used on S17-S26
JT = {(0, 0): F(1, 2), (0, 1): F(1, 4), (1, 0): F(0), (1, 1): F(1, 4)}
assert isclose(H(marg(JT, 0).values()), 2 - 0.75 * log2(3), abs_tol=1e-12)
assert isclose(cond_H(JT, (1,), (0,)), 0.75 * log2(3) - 0.5, abs_tol=1e-12)
mi_jt = H(marg(JT, 0).values()) - cond_H(JT, (0,), (1,))
assert isclose(mi_jt, 1.5 - 0.75 * log2(3), abs_tol=1e-12)
kl_jt = sum(float(p) * log2(p / (marg(JT, 0)[a] * marg(JT, 1)[b])) for (a, b), p in JT.items() if p > 0)
assert isclose(kl_jt, mi_jt, abs_tol=1e-12)
ok('P2 exact forms: H(A)=2-(3/4)log3, H(B|A)=(3/4)log3-1/2, I=3/2-(3/4)log3 = KL form')

def I3(j, a, b, c=()):
    """I(a;b|c) for index tuples, via H(a|c)-H(a|b,c)."""
    return cond_H(j, a, c) - cond_H(j, a, tuple(b) + tuple(c))

import random as _r
_r.seed(16)
for _ in range(300):
    keys = list(product(range(2), range(3), range(2), range(2)))   # A, B, C, D
    w = [_r.random() ** 3 for _ in keys]
    jt = {k: x / sum(w) for k, x in zip(keys, w)}
    A, B, C = (0,), (1,), (2,)
    # symmetry and KL form (S17-S18)
    assert isclose(I3(jt, A, B), I3(jt, B, A), abs_tol=1e-9)
    pab = {}
    for k, p in jt.items():
        pab[(k[0], k[1])] = pab.get((k[0], k[1]), 0) + p
    pa, pb = marg(pab, 0), marg(pab, 1)
    assert isclose(sum(p * log2(p / (pa[a] * pb[b])) for (a, b), p in pab.items() if p > 0), I3(jt, A, B), abs_tol=1e-9)
    # CMI = average over C of per-c KL (S24), and >= 0
    pc = marg(jt, 2)
    avg = 0.0
    for c, w_c in pc.items():
        sub = {}
        for k, p in jt.items():
            if k[2] == c:
                sub[(k[0], k[1])] = sub.get((k[0], k[1]), 0) + p / w_c
        sa, sb = marg(sub, 0), marg(sub, 1)
        avg += w_c * sum(p * log2(p / (sa[a] * sb[b])) for (a, b), p in sub.items() if p > 0)
    assert isclose(avg, I3(jt, A, B, C), abs_tol=1e-9) and avg >= -1e-12
    # two-term chain (S25) and coordinate chain with n=3, target D (S26)
    assert isclose(I3(jt, A, (1, 2)), I3(jt, A, B) + I3(jt, A, C, B), abs_tol=1e-9)
    Dv = (3,)
    rhs = I3(jt, (0,), Dv) + I3(jt, (1,), Dv, (0,)) + I3(jt, (2,), Dv, (0, 1))
    assert isclose(I3(jt, (0, 1, 2), Dv), rhs, abs_tol=1e-9)
ok('P2 random laws (300): symmetry, KL form, CMI = E_C KL >= 0, two-term and 3-coordinate chain rules')
# identical copies (S25 note): I(A;B,C)=I(A;B)=1, I(A;C|B)=0, I(A;C)=1
cp = {(0, 0, 0): F(1, 2), (1, 1, 1): F(1, 2)}
assert isclose(I3(cp, (0,), (1, 2)), 1) and isclose(I3(cp, (0,), (1,)), 1)
assert isclose(I3(cp, (0,), (2,), (1,)), 0, abs_tol=1e-12) and isclose(I3(cp, (0,), (2,)), 1)
ok('P2 identical copies: I(A;C|B)=0 while I(A;C)=1')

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
