#!/usr/bin/env python3
"""Checks every number shown in problems05-mi-bottleneck and problems06-continuous-maxent.

Run from courses/infotheory/lectures/03-lossy-quantization/:
    python3 checks/check-problems56.py
Plain Python (fractions, math); no third-party packages.
Sources: Midterm 2026 P1(1)-(2) (overleaf/hwexam/midterm26.tex lines 59-67, solutions 104-122);
Final 2026 P1(a)-(c) (exam/final26.tex lines 71-126). Evidence E14, E15.
"""
import itertools
import math
from fractions import Fraction as F

TOL = 1e-9


def H(pmf):
    """Entropy in bits of a dict {outcome: prob}."""
    return -sum(float(p) * math.log2(float(p)) for p in pmf.values() if p > 0)


def marginal(joint, idx):
    out = {}
    for k, p in joint.items():
        key = tuple(k[i] for i in idx)
        out[key] = out.get(key, 0) + p
    return out


def MI(joint, a, b):
    """I(A;B) in bits, A and B are index tuples into the outcome tuple."""
    return H(marginal(joint, a)) + H(marginal(joint, b)) - H(marginal(joint, a + b))


def CMI(joint, a, b, c):
    """I(A;B|C) = H(A,C)+H(B,C)-H(A,B,C)-H(C)."""
    return (H(marginal(joint, a + c)) + H(marginal(joint, b + c))
            - H(marginal(joint, a + b + c)) - H(marginal(joint, c)))


def close(x, y, msg, tol=TOL):
    assert abs(x - y) < tol, f"{msg}: {x} != {y}"
    print(f"  ok  {msg}: {x:.10g}")


# ---------------------------------------------------------------- problems05, part 1)
print("problems05 S07a-S10b: parity counterexample (outcome = (x, y1, y2))")
par = {}
for y1, y2 in itertools.product((0, 1), repeat=2):
    par[(y1 ^ y2, y1, y2)] = F(1, 4)
assert sum(par.values()) == 1
# S07a-S07b: four equiprobable triples, truth table
assert sorted(par) == [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
print("  ok  four equiprobable triples (x,y1,y2): 000, 011, 101, 110")
# S08a-S08b: exact independence X _|_ Y1 and X _|_ Y2 (factorization, not correlation)
for j in (1, 2):
    pxy = marginal(par, (0, j))
    px = marginal(par, (0,))
    py = marginal(par, (j,))
    for x in (0, 1):
        for y in (0, 1):
            assert pxy[(x, y)] == px[(x,)] * py[(y,)] == F(1, 4)
            assert pxy[(x, y)] / py[(y,)] == F(1, 2)  # p(x|y_j) = 1/2
    print(f"  ok  p(x, y{j}) = 1/4 = p(x)p(y{j}) for all four pairs; p(x|y{j}) = 1/2")
close(H(marginal(par, (0,))), 1.0, "H(X) = 1 bit")
close(MI(par, (0,), (1,)), 0.0, "I(X;Y1) = 0")
close(MI(par, (0,), (2,)), 0.0, "I(X;Y2) = 0")
close(H(marginal(par, (0, 1))) - H(marginal(par, (1,))), 1.0, "H(X|Y1) = 1")
close(H(par) - H(marginal(par, (1, 2))), 0.0, "H(X|Y1,Y2) = 0")
close(MI(par, (0,), (1, 2)), 1.0, "I(X;Y1,Y2) = 1")
close(CMI(par, (0,), (2,), (1,)), 1.0, "I(X;Y2|Y1) = 1")
close(MI(par, (0,), (1,)) + CMI(par, (0,), (2,), (1,)), MI(par, (0,), (1, 2)),
      "chain rule 0 + 1 = 1")
close(MI(par, (1,), (2,)), 0.0, "I(Y1;Y2) = 0 (fair independent inputs)")

# ---------------------------------------------------------------- problems05, part 2)
print("problems05 S16a-S16b: bottleneck sharpness illustration (E15)")
# outcome = (b, u, v); X1 = (b,u), X2 = b, X3 = (b,v)
base = {(b, u, v): F(1, 8) for b, u, v in itertools.product((0, 1), repeat=3)}
joint = {}
for (b, u, v), p in base.items():
    key = ((b, u), b, (b, v))
    joint[key] = joint.get(key, 0) + p
n = len(marginal(joint, (0,)))
k = len(marginal(joint, (1,)))
m = len(marginal(joint, (2,)))
assert (n, k, m) == (4, 2, 4) and k < n and m > k
print("  ok  state counts n=4, k=2, m=4 (k<n, m>k as the question requires)")
for idx in (0, 1, 2):
    assert all(p > 0 for p in marginal(joint, (idx,)).values())
print("  ok  every state of X1, X2, X3 has positive marginal probability")
# factorization p(x1,x2,x3) = p(x1) p(x2|x1) p(x3|x2) over all 4*2*4 = 32 triples
p1 = marginal(joint, (0,))
p12 = marginal(joint, (0, 1))
p2 = marginal(joint, (1,))
p23 = marginal(joint, (1, 2))
X1s = [t[0] for t in sorted(p1)]
X2s = [t[0] for t in sorted(p2)]
X3s = [t[0] for t in sorted(marginal(joint, (2,)))]
count = 0
for x1 in X1s:
    for x2 in X2s:
        for x3 in X3s:
            lhs = joint.get((x1, x2, x3), 0)
            rhs = p1[(x1,)] * (p12.get((x1, x2), 0) / p1[(x1,)]) * (p23.get((x2, x3), 0) / p2[(x2,)])
            assert lhs == rhs
            count += 1
assert count == 32
print("  ok  p(x1,x2,x3) = p(x1)p(x2|x1)p(x3|x2) on all 32 triples (exact)")
# conditional laws as stated in the note
for (b, u) in X1s:
    for x2 in X2s:
        assert p12.get(((b, u), x2), 0) / p1[((b, u),)] == (1 if x2 == b else 0)
for x2 in X2s:
    for (b, v) in X3s:
        assert p23.get((x2, (b, v)), 0) / p2[(x2,)] == (F(1, 2) if b == x2 else 0)
print("  ok  p(x2|x1) = 1{x2=b}; p(x3|x2) = 1/2 * 1{b(x3)=x2}")
close(CMI(joint, (0,), (2,), (1,)), 0.0, "I(X1;X3|X2) = 0 (Markov)")
close(H(marginal(joint, (2,))), 2.0, "H(X3) = 2")
close(H(marginal(joint, (0, 2))) - H(marginal(joint, (0,))), 1.0, "H(X3|X1) = 1")
close(MI(joint, (0,), (2,)), 1.0, "I(X1;X3) = 1")
close(MI(joint, (0,), (1,)), 1.0, "I(X1;X2) = 1 (DPI step tight)")
close(H(marginal(joint, (1,))), 1.0, "H(X2) = 1 (cardinality step tight)")
close(math.log2(k), 1.0, "log2 k = 1")
close(CMI(joint, (0,), (1,), (2,)), 0.0, "I(X1;X2|X3) = 0 (DPI equality condition)")
close(H(marginal(joint, (0, 1))) - H(marginal(joint, (0,))), 0.0, "H(X2|X1) = 0")

# ---------------------------------------------------------------- problems06 (nats)
print("problems06: Final 2026 P1 (nats)")
LN2 = math.log(2)


def integrate(fn, a, b, N=200000):
    """Composite Simpson on [a, b]."""
    if N % 2:
        N += 1
    h = (b - a) / N
    s = fn(a) + fn(b)
    for i in range(1, N):
        s += (4 if i % 2 else 2) * fn(a + i * h)
    return s * h / 3


def xlogx(t):
    return t * math.log(t) if t > 0 else 0.0


def h_exp_numeric(lam):
    # -int f ln f over [0, L]; tail beyond L negligible
    L = 60.0 / lam
    return -integrate(lambda x: xlogx(lam * math.exp(-lam * x)), 0.0, L)


for lam in (0.5, 1.0, 2.0, math.e, 5.0):
    close(h_exp_numeric(lam), 1 - math.log(lam), f"(a) h(Exp({lam:.4g})) = 1 - ln lambda")
    close(integrate(lambda x: lam * math.exp(-lam * x), 0, 60 / lam), 1.0, f"    normalization, lambda={lam:.4g}")
    close(integrate(lambda x: x * lam * math.exp(-lam * x), 0, 60 / lam), 1 / lam, f"    E X = 1/lambda, lambda={lam:.4g}")
close(1 - math.log(1.0), 1.0, "(a) lambda=1: h = 1 nat")
close((1 - math.log(1.0)) / LN2, 1.4426950409, "    = 1/ln 2 = 1.4427 bits")
close(1 - math.log(2.0), 0.3068528194, "(a) lambda=2: h = 1 - ln 2 = 0.3069 nats")
close((1 - math.log(2.0)) / LN2, 0.4426950409, "    = 0.4427 bits")
close(1 - math.log(math.e), 0.0, "(a) lambda=e: h = 0 (negative for lambda>e)")
# (b) Y = cX ~ Exp(lambda/c); both routes
for lam, c in ((1.0, 2.0), (2.0, 3.0), (0.5, 0.25)):
    route_i = (1 - math.log(lam)) + math.log(c)
    route_ii = 1 - math.log(lam / c)
    close(route_i, route_ii, f"(b) lambda={lam}, c={c}: scaling rule = Exp(lambda/c) entropy")
    # CDF check at a few points: P(cX <= y) = 1 - exp(-lambda y / c)
    for y in (0.3, 1.0, 4.0):
        cdf = integrate(lambda x: lam * math.exp(-lam * x), 0.0, y / c, 2000)
        close(cdf, 1 - math.exp(-(lam / c) * y), f"    CDF of Y at y={y}")
    close(h_exp_numeric(lam / c), route_ii, f"    numeric h(Exp(lambda/c)), lambda={lam}, c={c}")
close(1 - math.log(1.0) + math.log(2.0), 1.6931471806, "(b) lambda=1, c=2: h(Y) = 1 + ln 2 = 1.6931 nats")
# (c) cross term and bound
for mu in (0.5, 1.0, 3.0):
    f = lambda x, mu=mu: math.exp(-x / mu) / mu
    close(1 + math.log(mu), 1 - math.log(1 / mu), f"(c) mu={mu}: h(Exp(1/mu)) = 1 + ln mu")
    # E_g ln f = -ln mu - E_g X / mu for an arbitrary g with mean mu: use g = Uniform(0, 2 mu)
    g = lambda x, mu=mu: 1 / (2 * mu)
    cross = integrate(lambda x: g(x) * math.log(f(x)), 0, 2 * mu)
    close(cross, -math.log(mu) - 1, f"    E_g ln f = -ln mu - 1 with g = Uniform(0, 2 mu)")
    hg = math.log(2 * mu)
    D = integrate(lambda x: g(x) * math.log(g(x) / f(x)), 0, 2 * mu)
    close(D, -hg - cross, f"    D(g||f) = -h(g) - E_g ln f")
    assert D > 0 and hg < 1 + math.log(mu)
# illustration table, mean mu = 1 (S17b): Exp(1), Gamma(2, scale 1/2), Uniform(0,2)
print("problems06 S17b illustration, mean 1")
close(1.0, 1.0, "Exp(1): h = 1 nat")
gam = lambda x: 4 * x * math.exp(-2 * x)  # Gamma(shape 2, scale 1/2), mean 1
close(integrate(gam, 0, 40), 1.0, "Gamma(2, 1/2) normalization")
close(integrate(lambda x: x * gam(x), 0, 40), 1.0, "Gamma(2, 1/2) mean = 1")
h_gam = -integrate(lambda x: xlogx(gam(x)), 0, 40)
euler_gamma = 0.57721566490153286
h_gam_closed = 2 - math.log(2) - (1 - euler_gamma)  # k + ln(theta) + lnGamma(k) + (1-k) psi(k), psi(2)=1-gamma
close(h_gam, h_gam_closed, "Gamma(2, 1/2): h = 1 + euler_gamma - ln 2 (numeric = closed form)",
      tol=1e-7)  # Simpson error from the x ln x endpoint at 0
print(f"        h(Gamma(2,1/2)) = {h_gam:.4f} nats")
assert abs(round(h_gam, 3) - 0.884) < 1e-12
close(math.log(2), 0.6931471806, "Uniform(0,2): h = ln 2 = 0.693 nats")
for name, hval in (("Gamma", h_gam), ("Uniform", math.log(2))):
    assert hval < 1.0
    D = 1.0 - hval  # D(g||Exp(1)) = -h(g) + ln mu + 1 with mu = 1
    print(f"  ok  {name}: D(g||Exp(1)) = 1 - h(g) = {D:.4f} > 0")
kl_gam = integrate(lambda x: 0.0 if x == 0 else gam(x) * math.log(gam(x) / math.exp(-x)), 0, 40)
close(1 - h_gam, kl_gam, "Gamma: gap 1 - h(g) equals D(g||Exp(1))", tol=1e-7)
close(1 / LN2, 1.4426950409, "conversion: 1 nat = 1/ln 2 bits")

print("ALL CHECKS PASSED")
