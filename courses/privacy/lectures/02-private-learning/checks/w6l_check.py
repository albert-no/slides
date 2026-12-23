"""P5 checks for w06-dp-sgd.html: every number and formula shown on the slides/notes.

Run from the repo root:  python3 -I courses/privacy/lectures/02-private-learning/checks/w6l_check.py
Add --plots to print the SVG coordinates used by the figures (regeneration path).
Exact arithmetic with fractions; logarithms with math (checked to the printed digits).
Sources: E06-E10, E16 of job 2026-12-23-privacy-w04-w06 (synthetic values are illustrative).
"""
import math, random, sys
from fractions import Fraction as F

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1

def norm2(v):  # squared Euclidean norm (exact for Fractions)
    return sum(x * x for x in v)

def clip(g, C):
    """clip_C(g) = g / max(1, ||g|| / C); exact when ||g|| is rational."""
    n = math.sqrt(norm2(g))
    nf = F(n).limit_denominator(10**9) if abs(n - round(n, 9)) < 1e-12 else n
    s = max(1, nf / C) if isinstance(nf, F) else max(1.0, n / float(C))
    return tuple(x / s for x in g)

# --- S06/S08/S09: scalar squared-loss example (E08) ---------------------------
loss = lambda th, x, y: (th * x - y) ** 2 / 2
grad = lambda th, x, y: (th * x - y) * x
th0, x, y, eta = F(0), F(2), F(1), F(1, 10)
check("S06 loss at theta=0, x=2, y=1 is 1/2", loss(th0, x, y) == F(1, 2))
check("S08 gradient (theta x - y) x at theta=0 is -2", grad(th0, x, y) == -2)
# derivative check: d/dtheta (theta x - y)^2/2 = (theta x - y) x (central difference, exact for quadratics)
h = F(1, 1000)
check("S08 gradient formula equals derivative of the loss",
      all((loss(t + h, x, y) - loss(t - h, x, y)) / (2 * h) == grad(t, x, y) for t in [F(-1), F(0), F(1, 3), F(2)]))
th1 = th0 - eta * grad(th0, x, y)
check("S09 theta_new = 0 - 0.1*(-2) = 0.2", th1 == F(1, 5))
check("S09 loss after the step = 0.18 (< 0.5)", loss(th1, x, y) == F(18, 100))
check("S09 minimiser of this one-example loss is y/x = 0.5", grad(F(1, 2), x, y) == 0)

# --- S10: uniform single-record gradient is unbiased for the empirical gradient
recs = [(F(2), F(1)), (F(1), F(3)), (F(-1), F(0)), (F(3), F(-2))]
th = F(1, 2)
full = sum(grad(th, a, b) for a, b in recs) / len(recs)
exp_single = sum(F(1, len(recs)) * grad(th, a, b) for a, b in recs)
check("S10 E[g_I | theta] = (1/n) sum_i g_i (4-record synthetic check)", full == exp_single)

# --- S14: gradient unbounded in x at theta=0, y=1
check("S14 g = -K at theta=0, y=1, x=K (K = 10, 100, 1000)",
      all(grad(F(0), F(K), F(1)) == -K for K in (10, 100, 1000)))

# --- S16-S18: clipping (E08) ---------------------------------------------------
C = F(2)
g1, g2 = (F(3), F(4)), (F(0), F(1))
check("S18 ||(3,4)|| = 5", norm2(g1) == 25)
check("S18 clip_2(3,4) = (1.2, 1.6)", clip(g1, C) == (F(6, 5), F(8, 5)))
check("S18 ||clip_2(3,4)|| = 2 = C", norm2(clip(g1, C)) == 4)
check("S18 clip_2(0,1) = (0,1) unchanged", clip(g2, C) == g2)
check("S16 clip at zero is zero (max(1, 0) = 1)", clip((F(0), F(0)), C) == (0, 0))
random.seed(6)
ok_norm, ok_dir = True, True
for _ in range(2000):
    d = random.randint(1, 6)
    g = [random.gauss(0, random.choice([0.1, 1, 10])) for _ in range(d)]
    Cf = random.choice([0.5, 1.0, 2.0])
    cg = [v / max(1.0, math.sqrt(sum(u * u for u in g)) / Cf) for v in g]
    ng, ncg = math.sqrt(sum(u * u for u in g)), math.sqrt(sum(u * u for u in cg))
    ok_norm &= abs(ncg - min(ng, Cf)) < 1e-9 and ncg <= Cf + 1e-12
    # same direction: cg is a positive multiple of g
    s = 1 / max(1.0, ng / Cf)
    ok_dir &= all(abs(cg[i] - s * g[i]) < 1e-12 for i in range(d)) and s > 0
check("S17 ||clip_C(g)|| = min(||g||, C) <= C (2000 random vectors)", ok_norm)
check("S16 clipping keeps direction: positive scalar multiple", ok_dir)

# --- S19-S22: sensitivities ------------------------------------------------------
ok = True
for _ in range(2000):
    d = random.randint(1, 5); Cf = 1.0
    a = [random.gauss(0, 3) for _ in range(d)]; b = [random.gauss(0, 3) for _ in range(d)]
    ca = [v / max(1.0, math.sqrt(sum(u * u for u in a)) / Cf) for v in a]
    cb = [v / max(1.0, math.sqrt(sum(u * u for u in b)) / Cf) for v in b]
    ok &= math.sqrt(sum((ca[i] - cb[i]) ** 2 for i in range(d))) <= 2 * Cf + 1e-12
check("S19 replace-one: ||clip(g) - clip(g')|| <= 2C (random)", ok)
check("S19 2C attained: g = C e1, g' = -C e1", math.dist((2.0, 0.0), (-2.0, 0.0)) == 2 * 2.0)
n = 4
check("S20 fixed average: 2C/n with C=2, n=4 is 1", 2 * C / n == 1)
check("S22 add/remove: one extra clipped term changes the sum by norm <= C ((1.2,1.6) has norm 2)",
      norm2(clip(g1, C)) <= C * C)

# --- S21 / E16: aggregate clipping counterexample (scalar gradients) -------------
def clip_s(a, C):
    return a / max(1, abs(a) / C)
for n_, C_ in [(2, F(1)), (4, F(1)), (10, F(1, 2))]:
    K = n_ * C_
    D = [K] + [F(0)] * (n_ - 1)
    Dp = [K, -2 * K] + [F(0)] * (n_ - 2)
    agg = clip_s(sum(D) / n_, C_) - clip_s(sum(Dp) / n_, C_)
    per = sum(clip_s(v, C_) for v in D) / n_ - sum(clip_s(v, C_) for v in Dp) / n_
    check(f"S21 aggregate clipping: n={n_}, C={C_}, K=nC gives averages C, -C (gap 2C)", agg == 2 * C_ and clip_s(sum(D) / n_, C_) == C_)
    check(f"S21 gap 2C exceeds 2C/n (n={n_})", agg > 2 * C_ / n_)
    check(f"S21 per-record clipping keeps gap <= 2C/n (here C/n) (n={n_})", abs(per) <= 2 * C_ / n_ and per == C_ / n_)

# --- S26b: illustrative noisy update (E08 values) --------------------------------
s = tuple(a + b for a, b in zip(clip(g1, C), clip(g2, C)))
check("S26b clipped sum (1.2,1.6)+(0,1) = (1.2,2.6)", s == (F(6, 5), F(13, 5)))
Z = (F(1, 5), F(-3, 5))
U = tuple(a + b for a, b in zip(s, Z))
check("S26b U = sum + chosen noise (0.2,-0.6) = (1.4,2.0)", U == (F(7, 5), F(2)))
B = F(2)
gt = tuple(u / B for u in U)
check("S26b normalised by public B=2: (0.7,1.0)", gt == (F(7, 10), F(1)))
th_t = (F(1), F(1)); eta_t = F(1, 10)
th_next = tuple(a - eta_t * b for a, b in zip(th_t, gt))
check("S26b theta_t=(1,1), eta=0.1: theta_{t+1} = (0.93, 0.9)", th_next == (F(93, 100), F(9, 10)))

# --- S29: Gaussian RDP with sensitivity C and SD zC (E06, E09) -------------------
for Cv in (F(1, 10), F(1), F(2), F(7)):
    for z in (F(1, 2), F(1), F(20)):
        for a in (F(2), F(10)):
            r_ar = a * Cv ** 2 / (2 * (z * Cv) ** 2)
            r_ro = a * (2 * Cv) ** 2 / (2 * (z * Cv) ** 2)
            ok = r_ar == a / (2 * z * z) and r_ro == 2 * a / (z * z)
            if not ok:
                break
check("S29c C cancels: alpha C^2/(2 z^2 C^2) = alpha/(2z^2); replace-one (2C): 2 alpha / z^2", ok)
# Gaussian Renyi divergence closed form vs numerical integral, 1-D, sigma=zC
def renyi_num(mu, sig, a):
    # D_a(N(mu,s^2)||N(0,s^2)) = ln( int p^a q^(1-a) ) / (a-1), midpoint rule
    lo, hi, N = -40 * sig, 40 * sig + mu, 200000
    dx = (hi - lo) / N; tot = 0.0
    for i in range(N):
        t = lo + (i + 0.5) * dx
        lp = -((t - mu) ** 2) / (2 * sig * sig); lq = -(t * t) / (2 * sig * sig)
        tot += math.exp(a * lp + (1 - a) * lq) * dx / math.sqrt(2 * math.pi * sig * sig)
    return math.log(tot) / (a - 1)
check("S29b D_alpha(N(u,s^2)||N(v,s^2)) = alpha|u-v|^2/(2s^2) (alpha=3, |u-v|=1, s=1.5; quadrature 1e-6)",
      abs(renyi_num(1.0, 1.5, 3.0) - 3.0 / (2 * 2.25)) < 1e-6)

# --- S35-S36: no-sampling endpoint q=1 (E07, E16) --------------------------------
q, T, z, alpha, delta = 1, 100, F(20), F(10), F(1, 10**5)
per = alpha / (2 * z * z)
check("S35 per-step RDP alpha/(2z^2) = 10/800 = 0.0125", per == F(125, 10000))
tot = T * per
check("S35 total after T=100 steps = 1.25", tot == F(5, 4))
lnterm = math.log(10**5) / 9
check("S36 ln(10^5)/9 = 1.279 (3 d.p.)", round(lnterm, 3) == 1.279)
eps10 = float(tot) + lnterm
check("S36 epsilon bound at order 10 = 2.529 (E16: 2.529213941)", round(eps10, 3) == 2.529 and abs(eps10 - 2.529213941) < 1e-9)
A = T * 1 / (2 * 20 ** 2)
grid = {a: a * A + math.log(10**5) / (a - 1) for a in (2, 5, 10, 20)}
check("S36 note: order grid {2,5,10,20} gives 11.763, 3.503, 2.529, 3.106",
      [round(grid[a], 3) for a in (2, 5, 10, 20)] == [11.763, 3.503, 2.529, 3.106])
check("S36 note: grid minimum is at order 10", min(grid, key=grid.get) == 10)
cont = A + 2 * math.sqrt(A * math.log(10**5))
astar = 1 + math.sqrt(math.log(10**5) / A)
check("S36 note: certified pair 2.530 >= exact order-10 bound > 2.529 (E19)", 2.530 >= eps10 > 2.529 and math.ceil(eps10 * 1000) / 1000 == 2.530)
check("S36 note: continuous optimum 2.524 at alpha* = 10.597 (E07)",
      round(cont, 3) == 2.524 and abs(cont - 2.524262956) < 1e-9 and round(astar, 3) == 10.597)
check("S36 note: continuous optimum <= grid value (sufficient bounds only)", cont <= eps10)

# --- Figure coordinates -------------------------------------------------------------
# S08/S09 parabola: l(theta) = (2 theta - 1)^2 / 2 on theta in [-0.25, 1.25]
# X = 140 + 480 (theta + 0.25), Y = 320 - 220 l
PX = lambda t: 140 + 480 * (t + 0.25)
PY = lambda v: 320 - 220 * v
pts = [(PX(t), PY(loss(t, 2, 1))) for t in [i / 20 - 0.25 for i in range(31)]]
PLOT_PARABOLA = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
check("Fig S08: point theta=0 maps to (260, 210)", (PX(0), PY(0.5)) == (260, 210))
check("Fig S09: point theta=0.2 maps to (356, 280.4)", (PX(0.2), round(PY(0.18), 1)) == (356, 280.4))
check("Fig S08: minimum theta=0.5 maps to (500, 320)", (PX(0.5), PY(0)) == (500, 320))
# tangent at theta=0: l = 0.5 - 2 theta, from theta=-0.2 (0.9) to 0.25 (0)
check("Fig S08: tangent endpoints (164, 122) and (380, 320)",
      (PX(-0.2), round(PY(0.9), 6), PX(0.25), PY(0)) == (164, 122, 380, 320))
# tangent lies below the convex parabola (touches only at 0): l(t) - tangent = 2 t^2 >= 0
check("Fig S08: tangent below parabola, gap 2 theta^2", all(abs(loss(t, 2, 1) - (0.5 - 2 * t) - 2 * t * t) < 1e-12 for t in [-0.2, 0.1, 0.25]))
# S16-S18 clipping figure: origin (300, 300), 50 px per unit, y up
CX = lambda u: 300 + 50 * u
CY = lambda v: 300 - 50 * v
check("Fig S18: (3,4) -> (450,100); (1.2,1.6) -> (360,220); (0,1) -> (300,250); radius 2 -> 100 px",
      (CX(3), CY(4), CX(1.2), CY(1.6), CX(0), CY(1), 50 * 2) == (450, 100, 360, 220, 300, 250, 100))

print()
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
if "--plots" in sys.argv:
    print("PARABOLA", PLOT_PARABOLA)
