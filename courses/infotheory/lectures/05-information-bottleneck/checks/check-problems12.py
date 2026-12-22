#!/usr/bin/env python3
"""Checks for problems12-processing-representations (P12).

Run from courses/infotheory/lectures/05-information-bottleneck/:
    python3 checks/check-problems12.py
Plain Python (fractions + math + seeded random), deterministic, no inputs.
Units: log base 2, bits (Midterm 2025 instructions, midterm25.tex line 20).

Covers
  Part A  Midterm 2025 P3(a): I(X1;X2) >= I(Y1;X2) >= I(Y1;Y2) for Y1=F(X1), Y2=G(X2),
          on 500 random DEPENDENT finite joint laws with random functions F, G
          (finite alphabets: our working assumption, not exam text). Also the
          exam's alternate route I(X1;X2) >= I(Y2;X1) >= I(Y1;Y2).
  Part B  Shared-bit instructor illustrations (slides S18, S19), exact enumeration
          of independent fair bits U,V,W: X1=(U,V), X2=(U,W), X0=U.
          Equality: X12=(U,V,W) gives 3+1 = 2+2 bits.
          Strict:   X12=(V,W)   gives 2+1 < 2+2 bits, gap 1 bit.
          Checks that X0=F(X1)=G(X2) and X12=R(X1,X2) are genuine functions.
  Part C  Gap identity
              H(X1)+H(X2)-H(X12)-H(X0) = H(X1,X2|X12) + I(X1;X2|X0)
          on both examples (gaps 0+0 and 1+0), on one fixed dependent law with
          exact rational masses, and on 500 random dependent laws with
          deterministic F, G, R; Part (b) inequality on the same laws.
  Part D  Mutation tests: a reversed DPI direction, a wrong gap identity, and the
          swapped X12 label must each FAIL on some instance.
"""
from fractions import Fraction as Fr
from itertools import product
from math import log2, isclose
import random

TOL = 1e-10


def H(dist):
    """Entropy in bits of a dict {outcome: mass}."""
    return -sum(float(m) * log2(float(m)) for m in dist.values() if m > 0)


def push(joint, f):
    """Law of f(outcome) under joint {outcome: mass}."""
    out = {}
    for k, v in joint.items():
        y = f(k)
        out[y] = out.get(y, 0) + v
    return out


def I(joint, fa, fb):
    """I(A;B) for A=fa(w), B=fb(w), w ~ joint."""
    return (H(push(joint, fa)) + H(push(joint, fb))
            - H(push(joint, lambda w: (fa(w), fb(w)))))


def Hcond(joint, fa, fb):
    """H(A|B)."""
    return H(push(joint, lambda w: (fa(w), fb(w)))) - H(push(joint, fb))


def Icond(joint, fa, fb, fc):
    """I(A;B|C) = H(A|C) - H(A|B,C)."""
    return Hcond(joint, fa, fc) - Hcond(joint, fa, lambda w: (fb(w), fc(w)))


def is_function(joint, fin, fout):
    """fout(w) is determined by fin(w) on the support."""
    seen = {}
    for w, m in joint.items():
        if m > 0:
            k = fin(w)
            if k in seen and seen[k] != fout(w):
                return False
            seen[k] = fout(w)
    return True


checks = 0


def ok(cond, msg):
    global checks
    assert cond, msg
    checks += 1


rng = random.Random(20251224)

# ---------------------------------------------------------------- Part A
def dpi_chain_holds(joint, F, G, reverse=False):
    """joint over (x1,x2). Returns True if the asserted chain holds."""
    x1 = lambda w: w[0]
    x2 = lambda w: w[1]
    y1 = lambda w: F[w[0]]
    y2 = lambda w: G[w[1]]
    a = I(joint, x1, x2)
    b = I(joint, y1, x2)
    c = I(joint, y1, y2)
    if reverse:  # mutated (wrong) direction
        return c >= b - TOL and b >= a - TOL
    return a >= b - TOL and b >= c - TOL


def random_dependent_law(n1, n2):
    while True:
        w = {(i, j): rng.randint(0, 9) for i in range(n1) for j in range(n2)}
        tot = sum(w.values())
        if tot == 0:
            continue
        joint = {k: Fr(v, tot) for k, v in w.items()}
        if I(joint, lambda w: w[0], lambda w: w[1]) > 1e-6:  # genuinely dependent
            return joint


nA = 0
reverse_failed = False
for _ in range(500):
    n1, n2 = rng.randint(2, 5), rng.randint(2, 5)
    joint = random_dependent_law(n1, n2)
    F = [rng.randrange(3) for _ in range(n1)]
    G = [rng.randrange(3) for _ in range(n2)]
    ok(dpi_chain_holds(joint, F, G), "Part (a) chain failed")
    # exam route: process X2 first
    a = I(joint, lambda w: w[0], lambda w: w[1])
    b2 = I(joint, lambda w: G[w[1]], lambda w: w[0])
    c = I(joint, lambda w: F[w[0]], lambda w: G[w[1]])
    ok(a >= b2 - TOL and b2 >= c - TOL, "exam route failed")
    if not dpi_chain_holds(joint, F, G, reverse=True):
        reverse_failed = True
    nA += 1
print(f"Part A: part (a) chain holds on {nA} random dependent laws (both routes)")

# ---------------------------------------------------------------- Part B
bits = {(u, v, w): Fr(1, 8) for u, v, w in product((0, 1), repeat=3)}
X1 = lambda s: (s[0], s[1])          # (U,V)
X2 = lambda s: (s[0], s[2])          # (U,W)
X0 = lambda s: s[0]                  # U
X12_eq = lambda s: (s[0], s[1], s[2])  # (U,V,W)
X12_st = lambda s: (s[1], s[2])        # (V,W)
Ff = lambda x1: x1[0]                # F keeps U
Gf = lambda x2: x2[0]                # G keeps U
pair = lambda s: (X1(s), X2(s))

ok(all(Ff(X1(s)) == X0(s) == Gf(X2(s)) for s in bits), "X0 = F(X1) = G(X2)")
ok(is_function(bits, pair, X12_eq), "X12=(U,V,W) is a function of the pair")
ok(is_function(bits, pair, X12_st), "X12=(V,W) is a function of the pair")
# R explicitly: R((u,v),(u',w)) = (u,v,w) and (v,w)
ok(all(X12_eq(s) == (X1(s)[0], X1(s)[1], X2(s)[1]) for s in bits), "R equality")
ok(all(X12_st(s) == (X1(s)[1], X2(s)[1]) for s in bits), "R strict")

h1, h2, h0 = H(push(bits, X1)), H(push(bits, X2)), H(push(bits, X0))
h12e, h12s = H(push(bits, X12_eq)), H(push(bits, X12_st))
hpair, ipair = H(push(bits, pair)), I(bits, X1, X2)
for val, want, name in [(h1, 2, "H(X1)"), (h2, 2, "H(X2)"), (h0, 1, "H(X0)"),
                        (h12e, 3, "H(X12) equality"), (h12s, 2, "H(X12) strict"),
                        (hpair, 3, "H(X1,X2)"), (ipair, 1, "I(X1;X2)")]:
    ok(isclose(val, want, abs_tol=TOL), f"{name} = {val}, expected {want}")
# displayed: 3+1 = 2+2 and 2+1 < 2+2
ok(isclose(h12e + h0, 4, abs_tol=TOL) and isclose(h1 + h2, 4, abs_tol=TOL), "3+1=2+2")
ok(isclose(h12s + h0, 3, abs_tol=TOL) and h12s + h0 < h1 + h2 - 0.5, "2+1<2+2")
print("Part B: equality 3+1 = 2+2 bits; strict 2+1 = 3 < 4 = 2+2 bits")


# ---------------------------------------------------------------- Part C
def gap_terms(joint, x1, x2, x0, x12):
    lhs = H(push(joint, x1)) + H(push(joint, x2)) - H(push(joint, x12)) - H(push(joint, x0))
    t1 = Hcond(joint, lambda w: (x1(w), x2(w)), x12)
    t2 = Icond(joint, x1, x2, x0)
    return lhs, t1, t2


lhs, t1, t2 = gap_terms(bits, X1, X2, X0, X12_eq)
ok(isclose(lhs, 0, abs_tol=TOL) and isclose(t1, 0, abs_tol=TOL) and isclose(t2, 0, abs_tol=TOL),
   "equality example gap 0 = 0 + 0")
lhs, t1, t2 = gap_terms(bits, X1, X2, X0, X12_st)
ok(isclose(lhs, 1, abs_tol=TOL) and isclose(t1, 1, abs_tol=TOL) and isclose(t2, 0, abs_tol=TOL),
   "strict example gap 1 = 1 + 0")
print("Part C: examples: gap 0 = 0 + 0 (equality), 1 = 1 + 0 (strict)")

# Fixed dependent law, exact masses. x1, x2 in {0,1,2,3}; F(x1) = x1 % 2, G(x2) = x2 // 2.
# Support only where F(x1) = G(x2); masses unequal so X1, X2 depend beyond X0.
fixed_w = {(0, 0): 3, (0, 1): 1, (2, 0): 1, (2, 1): 2,
           (1, 2): 4, (1, 3): 1, (3, 2): 1, (3, 3): 3}
tot = sum(fixed_w.values())
fixed = {k: Fr(v, tot) for k, v in fixed_w.items()}
Ffix = lambda x: x % 2
Gfix = lambda x: x // 2
Rfix = lambda a, b: (a + b) % 3          # deterministic, lossy
ok(sum(fixed.values()) == 1, "fixed law normalised")
ok(all(Ffix(a) == Gfix(b) for (a, b) in fixed), "fixed law: X0 = F(X1) = G(X2) on support")
fx1, fx2 = (lambda w: w[0]), (lambda w: w[1])
fx0 = lambda w: Ffix(w[0])
fx12 = lambda w: Rfix(w[0], w[1])
lhs, t1, t2 = gap_terms(fixed, fx1, fx2, fx0, fx12)
ok(isclose(lhs, t1 + t2, abs_tol=TOL), "fixed law gap identity")
ok(t2 > 1e-3 and t1 > 1e-3, "fixed law: both gap terms positive")
ok(lhs >= -TOL, "fixed law: part (b) inequality")
print(f"Part C: fixed dependent law: gap {lhs:.6f} = {t1:.6f} + {t2:.6f} bits")


def random_shared_law():
    """Random law on pairs (x1,x2) with F(x1)=G(x2) on the support; random F, G, R."""
    n1, n2, k = rng.randint(2, 6), rng.randint(2, 6), rng.randint(1, 3)
    F = [rng.randrange(k) for _ in range(n1)]
    G = [rng.randrange(k) for _ in range(n2)]
    w = {(a, b): rng.randint(0, 9) for a in range(n1) for b in range(n2) if F[a] == G[b]}
    tot = sum(w.values())
    if tot == 0:
        return None
    joint = {key: Fr(v, tot) for key, v in w.items() if v > 0}
    m = rng.randint(1, 6)
    R = {(a, b): rng.randrange(m) for a in range(n1) for b in range(n2)}
    return joint, F, G, R


nC = 0
wrong_failed = False
swap_failed = False
while nC < 500:
    got = random_shared_law()
    if got is None:
        continue
    joint, F, G, R = got
    x1, x2 = (lambda w: w[0]), (lambda w: w[1])
    x0 = lambda w, F=F: F[w[0]]
    x12 = lambda w, R=R: R[w]
    ok(all(F[a] == G[b] for (a, b) in joint), "X0 = F(X1) = G(X2)")
    ok(is_function(joint, lambda w: w, x12), "X12 = R(X1,X2)")
    lhs, t1, t2 = gap_terms(joint, x1, x2, x0, x12)
    ok(isclose(lhs, t1 + t2, abs_tol=1e-9), "gap identity on random law")
    ok(t1 >= -TOL and t2 >= -TOL and lhs >= -TOL, "part (b) inequality on random law")
    # component bounds used on S14, S15
    ok(H(push(joint, x12)) <= H(push(joint, lambda w: w)) + TOL, "H(X12) <= H(X1,X2)")
    ok(H(push(joint, x0)) <= I(joint, x1, x2) + TOL, "H(X0) <= I(X1;X2)")
    # Mutation 2: a wrong identity (minus sign on the conditional MI term)
    if not isclose(lhs, t1 - t2, abs_tol=1e-9):
        wrong_failed = True
    nC += 1
print(f"Part C: gap identity and part (b) inequality on {nC} random dependent laws")

# ---------------------------------------------------------------- Part D
# Mutation 1: reversed DPI direction must fail on some random instance (collected in Part A).
ok(reverse_failed, "MUTATION NOT CAUGHT: reversed DPI direction passed every instance")
# Mutation 2: wrong identity H(X1,X2|X12) - I(X1;X2|X0) must fail.
ok(wrong_failed, "MUTATION NOT CAUGHT: wrong gap identity passed every instance")
# Also on the fixed law with a specific wrong identity: drop the conditioning on X0.
lhs, t1, t2 = gap_terms(fixed, fx1, fx2, fx0, fx12)
wrong_unc = t1 + I(fixed, fx1, fx2)
ok(not isclose(lhs, wrong_unc, abs_tol=1e-6), "MUTATION NOT CAUGHT: unconditional I(X1;X2) in identity")
# Mutation 3: swapped X12 label: claiming equality for X12=(V,W) must fail.
swap_failed = not isclose(H(push(bits, X12_st)) + h0, h1 + h2, abs_tol=TOL)
ok(swap_failed, "MUTATION NOT CAUGHT: strict example claimed as equality")
# Mutation 4: a reversed inequality in part (b) must fail on the strict example.
ok(not (h12s + h0 >= h1 + h2 - TOL), "MUTATION NOT CAUGHT: reversed part (b)")
print("Part D: reversed DPI, wrong identities, swapped X12 label and reversed (b) all FAIL as required")

print(f"{checks} checks")
print("ALL CHECKS PASSED")
