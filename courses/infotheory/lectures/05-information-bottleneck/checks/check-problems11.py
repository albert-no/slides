#!/usr/bin/env python3
"""Checks for problems11-js-information (P11).

Run from courses/infotheory/lectures/05-information-bottleneck/:
    python3 checks/check-problems11.py
Plain Python (fractions + math), deterministic (fixed seed), no inputs.
Units: log base 2, bits (as in midterm26.tex lines 21-22).

Covers  (Midterm 2026, Problem 3(a)-(c); E13)
  A  Random finite P, Q on {1..K}, K = 1..6, some with zero entries:
     exact mixture p_X = R (total probability over the fair label Z);
     I(X;Z) from the joint equals JS(P||Q) = .5 D(P||R) + .5 D(Q||R);
     I(X;Z) = sum_z p_Z(z) D(p_{X|Z=z} || R)  (the expectation over z, slide S10b);
     entropy form I = H(R) - [H(P)+H(Q)]/2  (slide S12b);
     symmetry, 0 <= JS <= 1, JS > 0 whenever P != Q, JS < 1 unless supports disjoint;
     posterior P(Z=1|X=x) = P(x)/(P(x)+Q(x)).
  B  Identical laws: JS = 0.  Disjoint supports (point masses on 1 and 2, K = 2..6, and
     random disjoint pairs): H(Z|X) = 0, D(P||R) = D(Q||R) = 1, JS = 1 bit.
  C  K = 1: P = Q = point mass, JS = 0 is the only value.
  D  Instructor illustration (slides S19a/S19b): P = (3/4,1/4), Q = (1/4,3/4); R = (1/2,1/2);
     posterior 3/4 and 1/4; H(Z|X) = h2(1/4); JS = 1 - h2(1/4) = 0.1887218755 bits;
     Bayes accuracy 3/4 (note only).
  E  Mutation tests: a flipped sign on the Q term (archive line 326 type error) and a
     swapped posterior label must FAIL the checks above.
  F  Every number displayed on the deck is compared with the computed value.
"""
import os
import random
from fractions import Fraction as F
from math import log2, isclose

TOL = 1e-12
HALF = F(1, 2)


def H(masses):
    return -sum(float(m) * log2(m) for m in masses if m > 0)


def h2(p):
    return H([p, 1 - p])


def D(p, q):
    """KL in bits; 0 log 0/q = 0; requires q > 0 wherever p > 0."""
    s = 0.0
    for a, b in zip(p, q):
        if a > 0:
            assert b > 0, "support violation"
            s += float(a) * log2(a / b)
    return s


def mixture(P, Q):
    return [HALF * a + HALF * b for a, b in zip(P, Q)]


def joint(P, Q):
    """p(x,z) with Z ~ Bern(1/2), X|Z=1 ~ P, X|Z=0 ~ Q."""
    return {(x, 1): HALF * P[x] for x in range(len(P))} | {(x, 0): HALF * Q[x] for x in range(len(Q))}


def mi_from_joint(J):
    px, pz = {}, {}
    for (x, z), v in J.items():
        px[x] = px.get(x, 0) + v
        pz[z] = pz.get(z, 0) + v
    return sum(float(v) * log2(v / (px[x] * pz[z])) for (x, z), v in J.items() if v > 0), px, pz


def js(P, Q, qsign=+1):
    R = mixture(P, Q)
    return 0.5 * D(P, R) + qsign * 0.5 * D(Q, R)


def h_z_given_x(P, Q):
    R = mixture(P, Q)
    s = 0.0
    for x, r in enumerate(R):
        if r > 0:
            post = HALF * P[x] / r
            s += float(r) * h2(post)
    return s


def check_pair(P, Q, qsign=+1, swap_post=False):
    """Return True iff every identity holds for (P, Q); used for both real and mutated runs."""
    ok = True
    R = mixture(P, Q)
    J = joint(P, Q)
    I, px, pz = mi_from_joint(J)
    ok &= all(px[x] == R[x] for x in range(len(R)))                      # (a) p_X = R
    ok &= pz[1] == HALF and pz[0] == HALF
    J_ = js(P, Q, qsign)
    ok &= isclose(I, J_, abs_tol=TOL)                                    # (b) I = JS
    avg = float(pz[1]) * D(P, R) + qsign * float(pz[0]) * D(Q, R)
    ok &= isclose(I, avg, abs_tol=TOL)                                   # E_Z of the KLs
    ent = H(R) - 0.5 * H(P) - qsign * 0.5 * H(Q)
    ok &= isclose(I, ent, abs_tol=TOL)                                   # entropy form
    ok &= isclose(I, 1 - h_z_given_x(P, Q), abs_tol=TOL)                 # H(Z) - H(Z|X)
    ok &= -TOL <= J_ <= 1 + TOL                                          # (c) bound
    ok &= isclose(J_, js(Q, P, qsign), abs_tol=TOL)                      # symmetry
    for x, r in enumerate(R):                                            # posterior formula
        if r > 0:
            post = J[(x, 1)] / r
            claim = P[x] / (P[x] + Q[x])
            if swap_post:
                claim = Q[x] / (P[x] + Q[x])
            ok &= post == claim
    return bool(ok)


def rand_law(K, rng, zero_prob=0.3):
    while True:
        w = [0 if rng.random() < zero_prob else rng.randint(1, 9) for _ in range(K)]
        if sum(w) > 0:
            return [F(a, sum(w)) for a in w]


rng = random.Random(20261222)
n_pairs = 0

# ---- A: random finite laws ----
for K in range(1, 7):
    for _ in range(300):
        P, Q = rand_law(K, rng), rand_law(K, rng)
        assert check_pair(P, Q), (P, Q)
        J_ = js(P, Q)
        if P != Q:
            assert J_ > 1e-15, (P, Q)                                    # P != Q => JS > 0
        disjoint = all(a * b == 0 for a, b in zip(P, Q))
        assert isclose(J_, 1, abs_tol=1e-12) == disjoint, (P, Q)          # = 1 iff disjoint
        n_pairs += 1
print(f"A  random pairs: {n_pairs} (K=1..6, zeros allowed): p_X=R, I=JS=E_Z KL=entropy form, 0<=JS<=1, symmetric -- ok")

# ---- B: identical and disjoint ----
for K in range(1, 7):
    for _ in range(50):
        P = rand_law(K, rng)
        assert check_pair(P, P) and isclose(js(P, P), 0, abs_tol=TOL)
for K in range(2, 7):
    P = [F(1) if i == 0 else F(0) for i in range(K)]
    Q = [F(1) if i == 1 else F(0) for i in range(K)]
    R = mixture(P, Q)
    assert R[:2] == [HALF, HALF] and all(r == 0 for r in R[2:])
    assert D(P, R) == 1.0 and D(Q, R) == 1.0
    assert h_z_given_x(P, Q) == 0 and js(P, Q) == 1.0 and check_pair(P, Q)
for K in range(2, 7):                                                    # random disjoint supports
    for _ in range(50):
        S = list(range(K)); rng.shuffle(S); cut = rng.randint(1, K - 1)
        wp = [rng.randint(1, 9) if i in S[:cut] else 0 for i in range(K)]
        wq = [rng.randint(1, 9) if i in S[cut:] else 0 for i in range(K)]
        P = [F(a, sum(wp)) for a in wp]; Q = [F(a, sum(wq)) for a in wq]
        assert isclose(js(P, Q), 1, abs_tol=TOL) and check_pair(P, Q)
print("B  identical laws: JS=0; point masses on 1 and 2 (K=2..6) and random disjoint supports: H(Z|X)=0, JS=1 bit -- ok")

# ---- C: K = 1 ----
P = Q = [F(1)]
assert js(P, Q) == 0 and check_pair(P, Q) and mixture(P, Q) == [F(1)]
print("C  K=1: only law is the point mass; JS=0 is the only value -- ok")

# ---- D: instructor illustration ----
P, Q = [F(3, 4), F(1, 4)], [F(1, 4), F(3, 4)]
R = mixture(P, Q)
assert R == [HALF, HALF] and check_pair(P, Q)
post = [HALF * P[x] / R[x] for x in range(2)]
assert post == [F(3, 4), F(1, 4)]
J_ = js(P, Q)
assert isclose(J_, 1 - h2(F(1, 4)), abs_tol=TOL)
assert isclose(h_z_given_x(P, Q), h2(F(1, 4)), abs_tol=TOL)
assert f"{J_:.10f}" == "0.1887218755", J_
bayes = sum(R[x] * max(post[x], 1 - post[x]) for x in range(2))
assert bayes == F(3, 4)
assert isclose(D(P, R), D(Q, R), abs_tol=TOL)
print(f"D  illustration: R=(1/2,1/2), posterior 3/4 and 1/4, h2(1/4)={h2(F(1,4)):.6f}, "
      f"JS={J_:.10f} bits, D(P||R)=D(Q||R)={D(P, R):.6f}, Bayes accuracy 3/4 -- ok")

# ---- E: mutation tests (must FAIL) ----
mut_cases = [([F(3, 4), F(1, 4)], [F(1, 4), F(3, 4)]),
             ([F(1), F(0)], [F(0), F(1)]),
             ([F(1, 2), F(1, 3), F(1, 6)], [F(1, 6), F(1, 6), F(2, 3)])]
for P, Q in mut_cases:
    assert check_pair(P, Q)
    assert not check_pair(P, Q, qsign=-1), "flipped Q-term sign was NOT caught"
assert not check_pair([F(3, 4), F(1, 4)], [F(1, 4), F(3, 4)], swap_post=True), "swapped label NOT caught"
mut = js(*mut_cases[0], qsign=-1)
print(f"E  mutations: flipped sign on the Q term gives {mut:.6f} != 0.188722 -> FAILS as required; "
      "swapped posterior label -> FAILS as required -- ok")

# ---- F: numbers displayed on the deck ----
here = os.path.dirname(os.path.abspath(__file__))
deck = open(os.path.join(here, "..", "problems11-js-information.html"), encoding="utf-8").read()
shown = {
    "0.188722": f"{1 - h2(F(1, 4)):.6f}",
    "0.811278": f"{h2(F(1, 4)):.6f}",
}
for s, v in shown.items():
    assert s == v, (s, v)
    assert s in deck, f"{s} not found on the deck"
print("F  deck numbers 0.188722 (JS) and 0.811278 (h2(1/4)) match the computed values -- ok")

print("ALL CHECKS PASSED")
