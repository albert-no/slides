"""Checks for w01-dp-randomized-response (package P1).

Run from the repo root:  python3 -I courses/privacy/lectures/01-privacy-foundations/checks/p1_check.py

Uses exact rational arithmetic (fractions.Fraction) only; sympy is not
available in the build environment.  Identities in gamma are rational
functions of low degree, so they are checked exactly on a grid of many
rational points (more points than the degree of the cleared numerator),
which proves them as polynomial identities.
"""
import itertools
import math
from fractions import Fraction as F

ok_count = 0


def check(name, cond):
    global ok_count
    if not cond:
        raise SystemExit(f"FAIL {name}")
    ok_count += 1
    print(f"PASS {name}")


GRID = [F(k, 97) for k in range(1, 48)]  # 47 rational gammas in (0, 1/2)

# --- S19-S22: rho, gamma, e^eps ---------------------------------------------
# rho = 1/2 + gamma; likelihood ratio rho/(1-rho) plays the role of e^eps.
for g in GRID:
    rho = F(1, 2) + g
    r = rho / (1 - rho)                       # = e^eps
    assert r == (F(1, 2) + g) / (F(1, 2) - g)
    assert r / (1 + r) == rho                 # rho = e^eps/(1+e^eps)
    assert (r - 1) / (2 * (r + 1)) == g       # gamma = (e^eps-1)/(2(e^eps+1))
    assert r > 1                              # eps > 0 for gamma > 0
check("S21 rho/(1-rho)=e^eps <=> rho=e^eps/(1+e^eps) <=> gamma=(e^eps-1)/(2(e^eps+1)) on 47 rational gammas", True)

rho = F(3, 4)
check("S22 eps=ln3: rho=3/(1+3)=3/4, gamma=1/4, flip 1/4, ratio 3",
      F(3, 1 + 3) == rho and rho - F(1, 2) == F(1, 4) and 1 - rho == F(1, 4)
      and rho / (1 - rho) == 3)
check("S22 eps=ln3 numerically: e^{ln 3}=3, ln3~1.10",
      abs(math.exp(math.log(3)) - 3) < 1e-12 and round(math.log(3), 2) == 1.10)
check("S20 endpoint gamma=0: rho=1/2, ratio 1 (eps=0)", (F(1, 2) / F(1, 2)) == 1)
check("S20 endpoint gamma=1/2: rho=1, 1-rho=0 (ratio undefined, no finite eps)",
      F(1, 2) + F(1, 2) == 1 and 1 - (F(1, 2) + F(1, 2)) == 0)

# --- S13: factors e^eps ------------------------------------------------------
check("S13 e^0=1, e^{ln2}=2, e^{ln3}=3",
      math.exp(0) == 1 and abs(math.exp(math.log(2)) - 2) < 1e-12
      and abs(math.exp(math.log(3)) - 3) < 1e-12)
base = F(1, 10)
check("S13 illustrative caps with Pr[M(D')in T]=0.1: 0.1, 0.2, 0.3",
      [base * k for k in (1, 2, 3)] == [F(1, 10), F(2, 10), F(3, 10)])

# --- S05 / S15: counts -------------------------------------------------------
check("S05 difference of counts 11-10 = 1 reveals one bit", 11 - 10 == 1)
check("S15 deterministic count: Pr[M(D)=11]=1 > e^eps*0 for every finite eps", 1 > 0 * math.exp(50))

# --- S23-S25: individual RR --------------------------------------------------
def pr_R(x, y, rho):
    return rho if x == y else 1 - rho

for g in GRID:
    rho = F(1, 2) + g
    r = rho / (1 - rho)
    worst = max(pr_R(x, y, rho) / pr_R(xp, y, rho)
                for x in (0, 1) for xp in (0, 1) for y in (0, 1))
    assert worst == r
    # all events T subset of {0,1}, all ordered pairs
    for x, xp in itertools.product((0, 1), repeat=2):
        for T in [(), (0,), (1,), (0, 1)]:
            lhs = sum(pr_R(x, y, rho) for y in T)
            rhs = sum(pr_R(xp, y, rho) for y in T)
            assert lhs <= r * rhs
check("S24 single-output ratio max = rho/(1-rho) = e^eps (both y)", True)
check("S25 all 4 events T incl. empty and full, all ordered pairs", True)

# --- S26-S29: vector RR ------------------------------------------------------
def pr_vec(xs, ys, rho):
    p = F(1)
    for x, y in zip(xs, ys):
        p *= pr_R(x, y, rho)
    return p

for g in (F(1, 4), F(1, 10), F(9, 20)):
    rho = F(1, 2) + g
    r = rho / (1 - rho)
    n = 3
    for D in itertools.product((0, 1), repeat=n):
        for i in range(n):
            Dp = list(D); Dp[i] = 1 - D[i]; Dp = tuple(Dp)
            ys_all = list(itertools.product((0, 1), repeat=n))
            ratios = []
            for y in ys_all:
                a, b = pr_vec(D, y, rho), pr_vec(Dp, y, rho)
                assert a > 0 and b > 0
                ratios.append(a / b)
                # cancellation: ratio equals the i-th factor ratio only
                assert a / b == pr_R(D[i], y[i], rho) / pr_R(Dp[i], y[i], rho)
            assert max(ratios) == r          # same eps, not n*eps
            for mask in range(1 << len(ys_all)):
                T = [ys_all[k] for k in range(len(ys_all)) if mask >> k & 1]
                lhs = sum(pr_vec(D, y, rho) for y in T)
                rhs = sum(pr_vec(Dp, y, rho) for y in T)
                assert lhs <= r * rhs
check("S28 vector RR n=3: factors positive, ratio = surviving i-th factor", True)
check("S29 vector RR n=3: max ratio e^eps (not e^{n eps}); all 256 events T, all neighbours", True)
check("S29 equality n=1 vs n=3: worst ratio is the same rho/(1-rho)", True)

# --- S32-S34: expectation, unbiasedness, variance -----------------------------
for g in GRID:
    rho = F(1, 2) + g
    for x in (0, 1):
        EY = rho if x == 1 else 1 - rho
        assert EY == 2 * g * x + F(1, 2) - g
        VarY = EY * (1 - EY)
        assert VarY == F(1, 4) - g * g
check("S32 E[Y_i|D] = 2 gamma x_i + 1/2 - gamma for x_i in {0,1}", True)
check("S34b Var(Y_i|D) = 1/4 - gamma^2 for both x_i", True)

for g in (F(1, 4), F(1, 10), F(3, 7)):
    rho = F(1, 2) + g
    for xs in itertools.product((0, 1), repeat=4):
        n = len(xs)
        mu = F(sum(xs), n)
        # exact distribution of Ybar by enumerating all report vectors
        E = F(0); E2 = F(0)
        for ys in itertools.product((0, 1), repeat=n):
            p = pr_vec(xs, ys, rho)
            muhat = (F(sum(ys), n) - F(1, 2) + g) / (2 * g)
            E += p * muhat; E2 += p * muhat * muhat
        var = E2 - E * E
        assert E == mu
        assert var == (F(1, 4) - g * g) / (4 * n * g * g)
        assert var <= 1 / (16 * n * g * g)
check("S33 E[mu_hat|D] = mu exactly (enumeration n=4, all 16 datasets, 3 gammas)", True)
check("S34 Var(mu_hat|D) = (1/4-gamma^2)/(4 n gamma^2) <= 1/(16 n gamma^2) (enumeration)", True)
check("S33 inversion: (Ybar - 1/2 + gamma)/(2 gamma) applied to 2 gamma mu + 1/2 - gamma gives mu",
      all((2 * g * m + F(1, 2) - g - F(1, 2) + g) / (2 * g) == m for g in GRID for m in (F(0), F(1, 3), F(1))))
check("S33 mu_hat can leave [0,1]: gamma=1/4, Ybar=0 gives -1/2", (F(0) - F(1, 2) + F(1, 4)) / F(1, 2) == F(-1, 2))

# --- S35-S37: Chebyshev and sample size -----------------------------------------
# Pr(|muhat-mu|>alpha) <= Var/alpha^2 <= 1/(16 n gamma^2 alpha^2) <= beta
# <=> n >= 1/(16 gamma^2 beta alpha^2)
for g in (F(1, 4), F(1, 10)):
    for a in (F(1, 50), F(1, 20)):
        for b in (F(1, 20), F(1, 10)):
            nstar = 1 / (16 * g * g * b * a * a)
            n = math.ceil(nstar)
            assert 1 / (16 * n * g * g * a * a) <= b
            if n > 1:
                assert 1 / (16 * (n - 1) * g * g * a * a) > b or (n - 1) >= nstar
check("S36 n = ceil(1/(16 gamma^2 beta alpha^2)) makes the Chebyshev bound <= beta", True)

g, a, b = F(1, 4), F(2, 100), F(5, 100)
den = 16 * g * g * b * a * a
check("S37 16*(1/16)*0.05*0.0004 = 0.00002", 16 * g * g == 1 and den == F(2, 100000))
check("S37 n = 1/0.00002 = 50,000 exactly (gamma=1/4, alpha=0.02, beta=0.05)",
      1 / den == 50000 and math.ceil(1 / den) == 50000)
check("S37 at n=50,000 bound = 1/(16*50000*(1/16)*0.0004) = 0.05",
      1 / (16 * 50000 * g * g * a * a) == F(5, 100))
check("S37 exact variance at n=50,000 smaller than bound: (1/4-1/16)/(4*50000/16) = 3/(4*50000) < 1/(50000)",
      (F(1, 4) - g * g) / (4 * 50000 * g * g) == F(3, 200000))

# --- Figures ------------------------------------------------------------------
lap = lambda z, c: 0.5 * math.exp(-abs(z - c))
p11 = 0.5 * (math.exp(-(12 - 11)) - math.exp(-(14 - 11)))
p10 = 0.5 * (math.exp(-(12 - 10)) - math.exp(-(14 - 10)))
check("S10 schematic Laplace(scale 1) masses on T=[12,14]: ~0.159 and ~0.059, ratio ~2.72 <= e^1",
      abs(p11 - 0.159) < 1e-3 and abs(p10 - 0.0585) < 1e-3 and p11 / p10 <= math.e + 1e-12)
check("S08/S10 polyline peak: 0.5 density maps to 180 px (S08) / 100 px (S10)",
      360 * lap(11, 11) == 180 and 200 * lap(10, 10) == 100)

# --- Timing and IDs (parsed from the deck and its note) ---------------------
import os
import re

_here = os.path.dirname(os.path.abspath(__file__))
_deck = open(os.path.join(_here, "..", "w01-dp-randomized-response.html"), encoding="utf-8").read()
_note = open(os.path.join(_here, "..", "w01-dp-randomized-response-note.html"), encoding="utf-8").read()
_paces = re.findall(r'<p class="pace">([^&]+?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', _note)
_blocks = {}
_el = 0.0
_el_ok = True
for _sec, _m, _e in _paces:
    _el += float(_m)
    _el_ok &= abs(_el - float(_e)) < 1e-9
    _blocks[_sec] = _blocks.get(_sec, 0) + float(_m)
check("Timing blocks A20 B30 C40 D20 E10 total 120, 55 slides, elapsed running sum",
      list(_blocks.values()) == [20, 30, 40, 20, 10] and len(_paces) == 55 and _el_ok and _el == 120)
_dids = re.findall(r'<div class="slide[^"]*"[^>]*data-slide-id="([^"]+)"', _deck)
_nids = re.findall(r'<article data-slide-id="([^"]+)"', _note)
check("Deck and note: 55 unique slide IDs in the same order, counter 1 / 55",
      _dids == _nids and len(_dids) == 55 and len(set(_dids)) == 55 and "1 / 55" in _deck)

print(f"ALL {ok_count} CHECKS PASS")
