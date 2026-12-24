"""P3 checks for w02-private-mechanisms.html: every number shown on the slides/notes.

Run from the repo root:  python3 -I courses/privacy/lectures/01-privacy-foundations/checks/p3_check.py
Exact arithmetic with fractions; logarithms with math (checked to the shown digits).
"""
import math
from fractions import Fraction as F

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1

def rnd(x, d):
    return round(x, d)

# --- Sensitivities (replace-one, fixed public n) -------------------------------
import itertools
# binary count on all bit strings of length 6: max |count(D)-count(D')| over replace-one neighbours
def neighbours(D, dom):
    for i in range(len(D)):
        for v in dom:
            if v != D[i]:
                yield D[:i] + (v,) + D[i+1:]
n6 = 6
best = 0
for D in itertools.product((0, 1), repeat=n6):
    for Dp in neighbours(D, (0, 1)):
        best = max(best, abs(sum(D) - sum(Dp)))
check("binary count sensitivity = 1 (exhaustive n=6)", best == 1)
best = F(0)
for D in itertools.product((0, 1), repeat=n6):
    for Dp in neighbours(D, (0, 1)):
        best = max(best, abs(F(sum(D), n6) - F(sum(Dp), n6)))
check("binary mean sensitivity = 1/n (exhaustive n=6)", best == F(1, n6))
check("n=1000 mean sensitivity = 0.001", F(1, 1000) == F(1, 1000) and float(F(1, 1000)) == 0.001)
# histogram over 3 categories, n=4: L1 change max 2
def hist(D, c=3):
    return [sum(1 for x in D if x == j) for j in range(c)]
best = 0
for D in itertools.product(range(3), repeat=4):
    for Dp in neighbours(D, range(3)):
        best = max(best, sum(abs(a - b) for a, b in zip(hist(D), hist(Dp))))
check("histogram L1 sensitivity = 2 under replace-one (exhaustive c=3,n=4)", best == 2)
# toy strip on S07: D=10110010 count 4, D' flips position 5 (0->1) count 5
Ds = [1, 0, 1, 1, 0, 0, 1, 0]; Dps = Ds[:]; Dps[4] = 1
check("S07 strip counts 4 and 5, difference 1", sum(Ds) == 4 and sum(Dps) == 5)
# toy histogram on S09: A5 B3 C2 -> A4 B4 C2, n=10
h, hp = [5, 3, 2], [4, 4, 2]
check("S09 histogram n=10 both, change (-1,+1,0), L1 = 2",
      sum(h) == sum(hp) == 10 and [b - a for a, b in zip(h, hp)] == [-1, 1, 0]
      and sum(abs(b - a) for a, b in zip(h, hp)) == 2)
# clipped mean sensitivity 2R/n: exhaustive over a grid of values in [-R,R] (R=2, n=3, values -2..2 + outliers)
R = 2
def clip(x): return max(-R, min(R, x))
dom = [-50, -3, -2, -1, 0, 1, 2, 3, 50]
best = F(0)
for D in itertools.product(dom, repeat=3):
    for Dp in neighbours(D, dom):
        best = max(best, abs(F(sum(map(clip, D)), 3) - F(sum(map(clip, Dp)), 3)))
check("clipped mean sensitivity = 2R/n (R=2,n=3, includes unbounded raw values)", best == F(2 * R, 3))

# --- Laplace -----------------------------------------------------------------------
# tail P(|Z|>t) = exp(-t/b): integrate density numerically for b=0.7, t=1.3
b, t = 0.7, 1.3
N = 200000; U = 40 * b; hstep = (U - t) / N
num = sum(math.exp(-(t + (i + 0.5) * hstep) / b) / (2 * b) for i in range(N)) * hstep * 2
check("Laplace tail P(|Z|>t) = exp(-t/b) (numeric, b=.7,t=1.3)", abs(num - math.exp(-t / b)) < 1e-6)
# variance 2b^2 numerically
var = sum(((i + 0.5) * hstep) ** 2 * math.exp(-((i + 0.5) * hstep) / b) / (2 * b) for i in range(N)) * hstep * 2
hstep2 = U / N
var = sum(((i + 0.5) * hstep2) ** 2 * math.exp(-((i + 0.5) * hstep2) / b) / (2 * b) for i in range(N)) * hstep2 * 2
check("Laplace variance = 2 b^2 (numeric, b=.7)", abs(var - 2 * b * b) < 1e-5)
# threshold b ln(1/beta) has tail exactly beta
beta = 0.05
check("P(|Z| > b ln(1/beta)) = beta", abs(math.exp(-(1 * math.log(1 / beta)) / 1) - beta) < 1e-15)
# reverse triangle inequality: | ||y-a'||_1 - ||y-a||_1 | <= ||a-a'||_1 random tests
import random
random.seed(1)
ok = True
for _ in range(20000):
    d = random.randint(1, 4)
    y = [random.uniform(-5, 5) for _ in range(d)]
    a = [random.uniform(-5, 5) for _ in range(d)]
    ap = [random.uniform(-5, 5) for _ in range(d)]
    l1 = lambda v: sum(abs(x) for x in v)
    lhs = l1([yi - api for yi, api in zip(y, ap)]) - l1([yi - ai for yi, ai in zip(y, a)])
    if lhs > l1([ai - api for ai, api in zip(a, ap)]) + 1e-12:
        ok = False
check("reverse triangle: ||y-f(D')||_1 - ||y-f(D)||_1 <= ||f(D)-f(D')||_1 (random tests)", ok)
# density ratio bound for Laplace mechanism, d=2, random
ok = True
for _ in range(20000):
    eps = random.uniform(0.1, 3); D1 = random.uniform(0.1, 3); bb = D1 / eps
    fD = [random.uniform(-3, 3) for _ in range(2)]
    # neighbour shift with L1 norm <= D1
    s = random.uniform(0, D1); w = random.uniform(0, 1)
    fDp = [fD[0] + w * s * random.choice([-1, 1]), fD[1] + (1 - w) * s * random.choice([-1, 1])]
    y = [random.uniform(-10, 10) for _ in range(2)]
    pd = lambda c: (2 * bb) ** -2 * math.exp(-sum(abs(yi - ci) for yi, ci in zip(y, c)) / bb)
    if pd(fD) > math.exp(eps) * pd(fDp) * (1 + 1e-9):
        ok = False
check("Laplace density ratio <= e^eps when ||shift||_1 <= Delta_1 (random, d=2)", ok)
# S21 (calibration) and S21b (95% threshold) numbers
n, eps, beta = 1000, 1, 0.05
bS21 = F(1, n) / eps
thr = float(bS21) * math.log(1 / beta)
check("S21 scale b = 0.001", bS21 == F(1, 1000))
check("S21b threshold = ln20/1000 = 0.002996 (6 d.p.)", abs(thr - math.log(20) / 1000) < 1e-15 and rnd(thr, 6) == 0.002996)
check("S21 noise std sqrt(2) b = 0.001414 (6 d.p.)", rnd(math.sqrt(2) * 0.001, 6) == 0.001414)
check("S21b confidence 1 - beta = 0.95", 1 - beta == 0.95)
check("S21b note: threshold/scale = ln 20 ~ 3 ('about three times')", abs(thr / float(bS21) - 3) < 0.01)

# --- Laplace density plot (S12): b=1, X = 640 + 120 z, Y = 330 - 560 p(z); p(0)=0.5 -> Y=50
pts = []
for i in range(81):
    z = -4.5 + 9 * i / 80
    p = math.exp(-abs(z)) / 2
    pts.append((640 + 120 * z, 330 - 560 * p))
check("S12 plot peak at (640,50) and symmetric", abs(pts[40][0] - 640) < 1e-9 and abs(pts[40][1] - 50) < 1e-9
      and all(abs(pts[i][1] - pts[80 - i][1]) < 1e-9 for i in range(81)))
PLOT_S12 = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)

# --- Exponential mechanism ----------------------------------------------------------
# privacy: brute-force check on small vote domain: n=3 voters, R={A,B,C}, u = vote counts, Delta=1
def em_probs(D, eps, Delta=1, k=3):
    u = [sum(1 for x in D if x == r) for r in range(k)]
    w = [math.exp(eps * ui / (2 * Delta)) for ui in u]
    Z = sum(w)
    return [wi / Z for wi in w]
best_sens = 0
worst = 0.0
for eps in (0.3, 1.0, 2 * math.log(2)):
    for D in itertools.product(range(3), repeat=3):
        uD = [sum(1 for x in D if x == r) for r in range(3)]
        for Dp in neighbours(D, range(3)):
            uDp = [sum(1 for x in Dp if x == r) for r in range(3)]
            best_sens = max(best_sens, max(abs(a - c) for a, c in zip(uD, uDp)))
            P, Pp = em_probs(D, eps), em_probs(Dp, eps)
            for T in itertools.chain.from_iterable(itertools.combinations(range(3), m) for m in range(1, 4)):
                worst = max(worst, math.log(sum(P[r] for r in T) / sum(Pp[r] for r in T)) / eps)
check("vote-count score sensitivity Delta = 1 (exhaustive n=3,k=3)", best_sens == 1)
check("exponential mechanism events satisfy ratio <= e^eps (exhaustive toy, all events)", worst <= 1 + 1e-12)
# toy [2,1,0], Delta=1, eps=2 ln 2 -> weights 2^u
eps = 2 * math.log(2)
w = [math.exp(eps * u / 2) for u in (2, 1, 0)]
check("toy weights = 4,2,1", all(abs(a - b) < 1e-12 for a, b in zip(w, (4, 2, 1))))
probs = [F(4, 7), F(2, 7), F(1, 7)]
check("toy probabilities 4/7,2/7,1/7 sum to 1", sum(probs) == 1 and probs == [F(x, 7) for x in (4, 2, 1)])
EG = sum(g * p for g, p in zip((0, 1, 2), probs))
check("toy exact expected gap = 4/7", EG == F(4, 7))
check("toy 4/7 = 0.571 (3 d.p.)", rnd(4 / 7, 3) == 0.571)
bound = (2 * 1 / eps) * (math.log(3) + 1)
check("toy expectation bound (2D/eps)(ln3+1) = (ln3+1)/ln2 = 3.03 (2 d.p.)", abs(bound - (math.log(3) + 1) / math.log(2)) < 1e-12 and rnd(bound, 2) == 3.03)
check("toy exact 4/7 below bound", float(EG) < bound)
# toy score sensitivity in S24 picture: votes (2,1,0) for D; replace a B-voter by C -> (2,0,1)
check("S24 neighbour votes (2,1,0)->(2,0,1): each score moves <= 1", max(abs(a - b) for a, b in zip((2, 1, 0), (2, 0, 1))) == 1)
# k=100, beta=.01, Delta=1, eps=.5
k, beta, Delta, eps = 100, 0.01, 1, 0.5
thr = 2 * Delta * math.log(k / beta) / eps
check("k=100 threshold = 4 ln 10000", abs(thr - 4 * math.log(10000)) < 1e-12)
check("4 ln 10000 = 36.84 (2 d.p.)", rnd(thr, 2) == 36.84)
check("t = ln(1/beta) = ln 100 = 4.61 (2 d.p.), ln k + t = ln 10000", rnd(math.log(100), 2) == 4.61 and abs(math.log(100) + math.log(100) - math.log(10000)) < 1e-12)
check("2 Delta / eps = 4", 2 * Delta / eps == 4)
check("S41 eps = 2 ln 2 = 1.386 (3 d.p.)", rnd(2 * math.log(2), 3) == 1.386)
# high-prob utility: Pr[G > 2D(ln k + t)/eps] <= e^-t on random score vectors
ok = True
for _ in range(3000):
    kk = random.randint(1, 8); Dl = random.uniform(0.5, 2); e = random.uniform(0.1, 3)
    u = [random.uniform(0, 10) for _ in range(kk)]
    ws = [math.exp(e * x / (2 * Dl)) for x in u]; Z = sum(ws); us = max(u)
    for tt in (0, 0.5, 1, 2, 4):
        s = 2 * Dl * (math.log(kk) + tt) / e
        pbad = sum(wi for wi, x in zip(ws, u) if us - x > s) / Z
        if pbad > math.exp(-tt) + 1e-12:
            ok = False
    # expectation bound
    EGr = sum(wi * (us - x) for wi, x in zip(ws, u)) / Z
    if EGr > (2 * Dl / e) * (math.log(kk) + 1) + 1e-12:
        ok = False
check("utility tail and expectation bounds hold on random score vectors", ok)
# integral split: int_0^a 1 + int_a^inf k e^{-c s} = a + 1/c with a = ln k / c
for kk in (1, 3, 100):
    c = 0.8; a = math.log(kk) / c
    tail = kk * math.exp(-c * a) / c
    check(f"integral split k={kk}: k e^(-c a)=1 and total = (1/c)(ln k + 1)", abs(kk * math.exp(-c * a) - 1) < 1e-12 and abs(a + tail - (math.log(kk) + 1) / c) < 1e-12)

# --- S38/S39a figure: k=4, eps/(2Delta)=1, a=ln4; X = 120 + 150 s, Y = 300 - 220 * min(1, 4 e^{-s})
kk = 4; a = math.log(kk)
pts = []
for i in range(0, 61):
    s = a + (5.2 - a) * i / 60
    pts.append((120 + 150 * s, 300 - 220 * min(1, kk * math.exp(-s))))
check("S39a curve starts at the cap (Y=80) at s=a and decreases", abs(pts[0][1] - 80) < 1e-9 and all(pts[i][1] <= pts[i + 1][1] for i in range(60)))
PLOT_S39 = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
check("S39a split X = 120 + 150 ln 4 = 327.9", rnd(120 + 150 * a, 1) == 327.9)

# --- S47 synthetic outlier: values 1,2,2,3,40; R=5; n=5; eps=1
vals = [1, 2, 2, 3, 40]; R = 5; n = 5
raw = F(sum(vals), n); clipped = F(sum(max(-R, min(R, v)) for v in vals), n)
check("S47 raw mean = 9.6", raw == F(96, 10))
check("S47 clipped mean = 2.6", clipped == F(26, 10))
check("S47 clipping distortion = 7", raw - clipped == 7)
check("S47 sensitivity 2R/n = 2 and scale at eps=1 = 2", F(2 * R, n) == 2)

print()
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
if __name__ == "__main__" and "--plots" in __import__("sys").argv:
    print("S12", PLOT_S12)
    print("S39", PLOT_S39)
