#!/usr/bin/env python3
"""Exact checks for w03-problems.html (Midterm 2026, Problem 1(a)-(c)).

Run from the repo root:  python3 -I courses/privacy/lectures/01-privacy-foundations/checks/p6_check.py
Rational algebra uses fractions.Fraction with t = e^eps treated as a rational
parameter; transcendental values (kappa(eps), ceilings) use decimal at 60 digits.
"""
from fractions import Fraction as F
from decimal import Decimal, getcontext
from itertools import product
import math

getcontext().prec = 60
fails = 0


def check(name, cond):
    global fails
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails += 1


# (a) sensitivity of the mean under replace-one adjacency, brute force on small n
ok = True
for n in range(1, 7):
    worst = F(0)
    for x in product([0, 1], repeat=n):
        for i in range(n):
            y = list(x); y[i] = 1 - y[i]
            worst = max(worst, abs(F(sum(x), n) - F(sum(y), n)))
    ok &= (worst == F(1, n))
check("Delta_1 of the binary mean is 1/n under replace-one (n=1..6, all datasets)", ok)

# Laplace variance 2b^2: closed form int_0^inf z^2 e^{-z/b}/b dz = 2b^2 (Gamma(3)=2),
# and a numerical cross-check (trapezoid on [0, 60b]).
def lap_var_numeric(b, steps=200000):
    h = 60 * b / steps
    s = 0.0
    for k in range(steps + 1):
        z = k * h
        w = 0.5 if k in (0, steps) else 1.0
        s += w * z * z * math.exp(-z / b) / b   # = 2 * int_0^inf z^2 (1/2b) e^{-z/b}
    return s * h
check("Var Lap(b) = 2b^2 (numeric, b=0.7)", abs(lap_var_numeric(0.7) - 2 * 0.49) < 1e-6)
check("Gamma(3) = 2 gives int z^2 e^{-z/b}/b = 2b^2", math.gamma(3) == 2.0)

# central variance and density at b = 1/(n eps), rational eps
ok = True
for n in (10, 1000):
    for eps in (F(1, 10), F(1, 2), F(1), F(2)):
        b = 1 / (n * eps)
        ok &= (2 * b * b == F(2) / (n * n * eps * eps))
        ok &= (1 / (2 * b) == n * eps / 2)
check("2b^2 = 2/(n^2 eps^2) and 1/(2b) = n eps/2 at b=1/(n eps)", ok)
check("sd(Lap(b)) = sqrt(2) b", math.isclose(math.sqrt(2 * 0.3 ** 2), math.sqrt(2) * 0.3))

# (b) randomized response; t = e^eps as a rational parameter > 1
ts = [F(11, 10), F(3), F(5, 2), F(27, 10), F(7)]
ok = True
for t in ts:
    rho = t / (1 + t)
    ok &= (rho * (1 - rho) == t / (1 + t) ** 2)          # x_i = 1
    ok &= ((1 - rho) * rho == t / (1 + t) ** 2)          # x_i = 0
check("rho(1-rho) = (1-rho)rho = t/(1+t)^2", ok)
check("prompt probabilities: Pr[Y=1|x=0] = 1/(1+t) = 1 - rho",
      all(1 - t / (1 + t) == 1 / (1 + t) for t in ts))


def exact_moments(x, t):
    """Enumerate all report vectors (independent coins); return E and Var of S and of hat mu."""
    n = len(x); rho = t / (1 + t)
    a = (t + 1) / (n * (t - 1)); c = -1 / (t - 1)
    ES = ES2 = Em = Em2 = F(0)
    for y in product([0, 1], repeat=n):
        p = F(1)
        for xi, yi in zip(x, y):
            q = rho if xi == 1 else 1 - rho
            p *= q if yi == 1 else 1 - q
        S = sum(y); m = a * S + c
        ES += p * S; ES2 += p * S * S; Em += p * m; Em2 += p * m * m
    return ES, ES2 - ES ** 2, Em, Em2 - Em ** 2


ok_unb = ok_vs = ok_vm = True
for x in [(1, 0, 0, 1, 0), (0, 0, 0), (1, 1, 1, 1), (1, 0, 1, 1, 0, 0)]:
    n = len(x); mu = F(sum(x), n)
    for t in ts:
        ES, VS, Em, Vm = exact_moments(x, t)
        ok_unb &= (Em == mu)
        ok_vs &= (VS == n * t / (1 + t) ** 2)
        ok_vm &= (Vm == t / (n * (t - 1) ** 2))
check("historical estimator is unbiased given D (exact enumeration)", ok_unb)
check("Var(S|D) = n t/(1+t)^2, independent of D (exact enumeration)", ok_vs)
check("Var(hat mu_local|D) = t/(n(t-1)^2) (exact enumeration)", ok_vm)
ok = True
for t in ts:
    for n in (3, 1000):
        a = (t + 1) / (n * (t - 1))
        ok &= (a * a * n * t / (1 + t) ** 2 == t / (n * (t - 1) ** 2))
check("a^2 Var(S) cancels (t+1)^2 to t/(n(t-1)^2)", ok)

# (c) exact equality: with E = eps^2 as a free positive rational, n_l = E t n_c^2/(2(t-1)^2)
ok = True
for t in ts:
    for E in (F(1, 100), F(1, 4), F(1), F(4)):
        for nc in (10, 1000):
            nl = E * t * nc * nc / (2 * (t - 1) ** 2)
            ok &= (t / (nl * (t - 1) ** 2) == F(2) / (nc * nc * E))
check("n_l = eps^2 e^eps n_c^2 / (2(e^eps-1)^2) solves Var_local(n_l) = Var_central(n_c)", ok)
check("leading-order equation 1/(n_l eps^2) = 2/(n_c^2 eps^2) gives n_l = n_c^2/2; n_c=1000 -> 500000",
      F(1000 ** 2, 2) == 500000)


def kappa(eps):
    e = Decimal(eps)
    t = e.exp()
    return e * e * t / (2 * (t - 1) ** 2)


table = {"0.1": ("0.49958", 499584), "0.5": ("0.48971", 489713), "1": ("0.46034", 460337)}
ok = True
for eps, (k5, ceil_nl) in table.items():
    k = kappa(eps)
    ok &= (format(k.quantize(Decimal("0.00001")), "f") == k5)
    v = k * Decimal(1000) ** 2
    ok &= (int(v.to_integral_value(rounding="ROUND_CEILING")) == ceil_nl)
    ok &= (v != v.to_integral_value())   # not an integer, so the ceiling is strict
check("kappa table (5 d.p.) and ceilings of kappa*1000^2 at eps=0.1,0.5,1", ok)

# kappa < 1/2 for eps>0 and -> 1/2 as eps->0:
# e^eps/(e^eps-1)^2 = 1/(4 sinh^2(eps/2)), so 2 kappa = ((eps/2)/sinh(eps/2))^2 < 1 since sinh u > u.
ok = True
for k in range(1, 400):
    eps = k / 50
    lhs = math.exp(eps) / (math.exp(eps) - 1) ** 2
    rhs = 1 / (4 * math.sinh(eps / 2) ** 2)
    ok &= math.isclose(lhs, rhs, rel_tol=1e-12)
    ok &= (math.sinh(eps / 2) > eps / 2)
    ok &= (float(kappa(str(eps))) < 0.5)
check("e^eps/(e^eps-1)^2 = 1/(4 sinh^2(eps/2)); sinh(u)>u; kappa<1/2 on eps in (0,8)", ok)
check("kappa(1e-6) within 1e-12 of 1/2", abs(kappa("0.000001") - Decimal("0.5")) < Decimal("1e-12"))

# leading-order approximation (c): n eps^2 Var_local = 2 kappa -> 1, and < 1 at finite eps,
# so 1/(n eps^2) is the small-eps leading term, not an exact finite-eps formula
ok = all(2 * float(kappa(str(k / 50))) < 1 for k in range(1, 400))
ok &= abs(2 * kappa("0.000001") - 1) < Decimal("1e-11")
check("n eps^2 Var_local = 2 kappa: -> 1 as eps -> 0, < 1 at finite eps (leading term not exact)", ok)

# illustrative recap numbers n=1000, eps=1
n = 1000
vc = Decimal(2) / (n * n)
vl = Decimal(1).exp() / (n * (Decimal(1).exp() - 1) ** 2)
check("n=1000, eps=1: central 2e-6, local 9.21e-4 (3 s.f.)",
      vc == Decimal("0.000002") and vl.quantize(Decimal("0.0000001")) == Decimal("0.0009207"))

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
