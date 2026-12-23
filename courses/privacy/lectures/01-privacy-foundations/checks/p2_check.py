"""Exact checks for w01-problems.html (HW2 Q1(a-b), randomized response beyond bits).

Run from the repo root:  python3 -I courses/privacy/lectures/01-privacy-foundations/checks/p2_check.py

Identities are polynomial/rational in t = e^eps (or s = e^(eps/2)), so they are
checked exactly with Fractions at many rational values of t (t >= 1, i.e. eps >= 0),
and the full report-vector DP inequality is checked by brute-force enumeration of
every output vector and every event (subset) for small n and k.
"""
from fractions import Fraction as F
from itertools import product, combinations

ok = True


def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and cond


T_VALUES = [F(1), F(3, 2), F(2), F(3), F(9), F(17, 5), F(100)]

# ---------- Recall: binary RR ----------
def rho_of(t):  # rho = e^eps/(1+e^eps)
    return t / (1 + t)

good = all(rho_of(t) / (1 - rho_of(t)) == t for t in T_VALUES)
check("binary RR: rho/(1-rho) = e^eps for rho = e^eps/(1+e^eps)", good)
check("binary RR: eps=ln3 gives rho=3/4, gamma=1/4", rho_of(F(3)) == F(3, 4) and rho_of(F(3)) - F(1, 2) == F(1, 4))


def binary_rr_vector_prob(x, y, t):
    r = rho_of(t)
    p = F(1)
    for xi, yi in zip(x, y):
        p *= r if xi == yi else 1 - r
    return p


def max_event_ratio(prob_d, prob_dp):
    """max over nonempty events T of P[M(D) in T]/P[M(D') in T]; equals max pointwise ratio,
    but we enumerate events explicitly for small output spaces."""
    outs = list(prob_d)
    best = F(0)
    for r in range(1, len(outs) + 1):
        for T in combinations(outs, r):
            a = sum(prob_d[o] for o in T)
            b = sum(prob_dp[o] for o in T)
            best = max(best, a / b)
    return best


# binary RR, n=3, replace-one neighbours, all ordered pairs, all events
t = F(3)
n = 3
outs = list(product([0, 1], repeat=n))
worst = F(0)
for x in product([0, 1], repeat=n):
    for j in range(n):
        xp = list(x); xp[j] = 1 - xp[j]; xp = tuple(xp)
        pd = {y: binary_rr_vector_prob(x, y, t) for y in outs}
        pdp = {y: binary_rr_vector_prob(xp, y, t) for y in outs}
        worst = max(worst, max_event_ratio(pd, pdp))
check("binary RR vector, n=3, eps=ln3: max event ratio over all neighbours/events = 3 = e^eps (not e^(n eps))", worst == 3)

# ---------- HW2 Q1(a): categorical RR ----------
def cat_channel(k, t):
    Z = t + (k - 1)
    return lambda x, y: (t / Z) if x == y else (F(1) / Z)

good = True
for k in range(2, 8):
    for t in T_VALUES:
        ch = cat_channel(k, t)
        for x in range(k):
            good &= sum(ch(x, y) for y in range(k)) == 1
check("categorical: exactly k probabilities e^eps/Z and (k-1) x 1/Z sum to 1, Z=e^eps+k-1 (k=2..7)", good)

good = True
for k in range(2, 8):
    for t in T_VALUES:
        ch = cat_channel(k, t)
        ratios = set()
        for a in range(k):
            for b in range(k):
                if a == b:
                    continue
                for y in range(k):
                    r = ch(a, y) / ch(b, y)
                    ratios.add(r)
                    if y == a:
                        good &= r == t
                    elif y == b:
                        good &= r == 1 / t
                    else:
                        good &= r == 1
        good &= max(ratios) == t
        if k == 2:
            good &= ratios == ({t, 1 / t} if t != 1 else {F(1)})
check("categorical single-report ratios: output a -> e^eps, output b -> e^-eps, third symbol -> 1; max e^eps; k=2 has no third case", good)

good = True
for k in (2, 3):
    for t in (F(1), F(3), F(5, 2)):
        ch = cat_channel(k, t)
        n = 2
        outs = list(product(range(k), repeat=n))
        worst = F(0)
        for x in product(range(k), repeat=n):
            for j in range(n):
                for v in range(k):
                    if v == x[j]:
                        continue
                    xp = list(x); xp[j] = v; xp = tuple(xp)
                    def P(xx, y):
                        p = F(1)
                        for xi, yi in zip(xx, y):
                            p *= ch(xi, yi)
                        return p
                    pd = {y: P(x, y) for y in outs}
                    pdp = {y: P(xp, y) for y in outs}
                    worst = max(worst, max_event_ratio(pd, pdp))
        good &= worst == t
check("categorical report vector (n=2, k=2,3): max event ratio over all neighbours/events = e^eps", good)

ch = cat_channel(3, F(3))
check("k=3, eps=ln3: probabilities 3/5, 1/5, 1/5", (ch(0, 0), ch(0, 1), ch(0, 2)) == (F(3, 5), F(1, 5), F(1, 5)))
check("k=3, eps=ln3: normalizer 5 and column ratio 3", F(3) + 2 == 5 and ch(0, 0) / ch(1, 0) == 3)

# ---------- HW2 Q1(b): one-hot + bitwise RR with eps/2 ----------
def onehot(c, k):
    return tuple(1 if j == c else 0 for j in range(k))

good = True
for k in range(2, 9):
    for a in range(k):
        for b in range(k):
            d = sum(u != v for u, v in zip(onehot(a, k), onehot(b, k)))
            good &= d == (0 if a == b else 2)
check("one-hot: distinct categories differ in exactly 2 of k bits (k=2..8)", good)

S_VALUES = [F(1), F(3, 2), F(2), F(3), F(7, 3)]  # s = e^(eps/2)
good = True
for s in S_VALUES:
    r = s / (1 + s)
    good &= (r / (1 - r)) ** 2 == s * s
check("per-bit truth e^(eps/2)/(1+e^(eps/2)): two maximal factors multiply to e^eps", good)


def onehot_prob(x, y, k, s):
    r = s / (1 + s)
    p = F(1)
    for xi, yi in zip(x, y):
        bits = onehot(xi, k)
        for bj, yj in zip(bits, yi):
            p *= r if bj == yj else 1 - r
    return p

good = True
for k in (2, 3):
    for s in (F(1), F(3), F(2)):
        n = 2
        outs = list(product(product([0, 1], repeat=k), repeat=n))
        worst = F(0)
        for x in product(range(k), repeat=n):
            for j in range(n):
                for v in range(k):
                    if v == x[j]:
                        continue
                    xp = list(x); xp[j] = v; xp = tuple(xp)
                    pd = {y: onehot_prob(x, y, k, s) for y in outs}
                    pdp = {y: onehot_prob(xp, y, k, s) for y in outs}
                    # pointwise max (event max equals pointwise max; event enumeration too large)
                    worst = max(worst, max(pd[y] / pdp[y] for y in outs))
        good &= worst == s * s
check("one-hot report vector (n=2, k=2,3): max pointwise ratio over all neighbours = e^eps (= s^2)", good)

# event-level brute force for the smallest case: n=1, k=2 (4 outputs, 15 events)
good = True
for s in (F(3), F(2)):
    outs = list(product([0, 1], repeat=2))
    pd = {y: onehot_prob((0,), (y,), 2, s) for y in outs}
    pdp = {y: onehot_prob((1,), (y,), 2, s) for y in outs}
    good &= max_event_ratio(pd, pdp) == s * s
check("one-hot n=1, k=2: max event ratio over all 15 events = e^eps", good)

# eps/k per bit is also valid (conservative for k>2, identical to eps/2 at k=2):
# per-bit factor u = e^(eps/k); record-level worst ratio u^2 = e^(2eps/k) <= e^eps = u^k for k>=2.
good = True
for k in (2, 3, 4):
    for u in (F(2), F(3)):
        outs = list(product([0, 1], repeat=k))
        worst = F(0)
        for a in range(k):
            for b in range(k):
                if a == b:
                    continue
                pd = {y: onehot_prob((a,), (y,), k, u) for y in outs}
                pdp = {y: onehot_prob((b,), (y,), k, u) for y in outs}
                worst = max(worst, max(pd[y] / pdp[y] for y in outs))
        good &= worst == u * u and worst <= u ** k and ((worst == u ** k) == (k == 2))
check("per-bit eps/k (n=1, k=2,3,4): worst ratio e^(2eps/k) <= e^eps, equal only at k=2 (valid, conservative for k>2)", good)

# eps per changed bit is not enough: per-bit eps gives ratio e^(2 eps)
t = F(3)
r_full = t / (1 + t)
check("using eps per changed bit would give worst ratio e^(2eps) = 9 at eps=ln3 (so eps per changed bit is not enough)", (r_full / (1 - r_full)) ** 2 == 9)

# eps = ln 9 illustration
s = F(3)
r = s / (1 + s)
check("eps=ln9: eps/2=ln3, bit truth probability 3/4", r == F(3, 4) and s * s == 9)
table = {}
for ya, yb in product([0, 1], repeat=2):
    pa = (r if ya == 1 else 1 - r) * (r if yb == 0 else 1 - r)   # input e_a: bit a=1, bit b=0
    pb = (r if ya == 0 else 1 - r) * (r if yb == 1 else 1 - r)   # input e_b: bit a=0, bit b=1
    table[(ya, yb)] = (pa, pb, pa / pb)
check("eps=ln9 table (y_a,y_b)=(1,0): 9/16 vs 1/16, ratio 9", table[(1, 0)] == (F(9, 16), F(1, 16), F(9)))
check("eps=ln9 table (1,1) and (0,0): 3/16 vs 3/16, ratio 1", table[(1, 1)] == (F(3, 16), F(3, 16), F(1)) and table[(0, 0)] == (F(3, 16), F(3, 16), F(1)))
check("eps=ln9 table (0,1): 1/16 vs 9/16, ratio 1/9", table[(0, 1)] == (F(1, 16), F(9, 16), F(1, 9)))
check("eps=ln9 table: each column sums to 1", sum(v[0] for v in table.values()) == 1 and sum(v[1] for v in table.values()) == 1)

# timing
mins = {"A": [F("0.83"), F("1.2"), F("1.3"), F("1.67")],
        "B": [F("0.61"), F("3.05"), F("9.15"), F("3.05"), F("3.05"), F("3.05"), F("3.04")],
        "C": [F("0.61"), F("3.05"), F("9.15"), F("3.05"), F("3.05"), F("3.05"), F("3.04")],
        "D": [F("4.17"), F("0.83")]}
check("section budgets A5/B25/C25/D5, total 60", [sum(v) for v in mins.values()] == [5, 25, 25, 5])

print("ALL PASS" if ok else "SOME FAILED")
