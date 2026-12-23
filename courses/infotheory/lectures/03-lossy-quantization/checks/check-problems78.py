#!/usr/bin/env python3
"""Numerical checks for problems07-rate-distortion and problems08-gaussian-pair.

Run from the topic folder:  python3 checks/check-problems78.py
Plain Python (fractions + math); no third-party packages.
Also (re)writes figures/problems07-rd-curves.svg (the curve plot on problems07 S12, page 21).
Evidence: E07 (symmetric binary RD), E08 (scalar Gaussian RD), E14 (historical answers).
"""
import math
import os
import random
from fractions import Fraction as F

LOG2 = math.log2
TOL = 1e-12
n_checks = 0


def ok(cond, msg):
    global n_checks
    assert cond, msg
    n_checks += 1


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol


def Hb(p):
    """Binary entropy in bits, 0 log 0 = 0."""
    p = float(p)
    if p <= 0 or p >= 1:
        return 0.0
    return -p * LOG2(p) - (1 - p) * LOG2(1 - p)


def mi_table(P):
    """Mutual information (bits) of a joint pmf given as a list of rows."""
    px = [sum(r) for r in P]
    py = [sum(P[i][j] for i in range(len(P))) for j in range(len(P[0]))]
    s = 0.0
    for i, r in enumerate(P):
        for j, v in enumerate(r):
            v = float(v)
            if v > 0:
                s += v * LOG2(v / (float(px[i]) * float(py[j])))
    return s


# ---------------------------------------------------------------------------
# Problems07, Part 1 (Final 2024 Problem 1): forbidden reconstruction 0 -> 1
# Rows x = 0, 1; columns xhat = 0, 1.  d(0,1) = inf, d(1,0) = 1, diagonal 0.
# ---------------------------------------------------------------------------
INF = float("inf")
dF = [[0, INF], [1, 0]]          # forbidden-error distortion
dH = [[0, 1], [1, 0]]            # symmetric Hamming distortion (E07 comparison)


def exp_dist(P, d):
    s = 0.0
    for i in range(2):
        for j in range(2):
            if P[i][j] > 0:      # convention 0 * inf = 0: zero-mass cells contribute 0
                s += float(P[i][j]) * d[i][j]
    return s


def table_t(t):
    return [[F(1, 2), F(0)], [t, F(1, 2) - t]]


def I_t(t):
    t = float(t)
    return Hb(0.5 - t) - 0.5 * Hb(2 * t)


def R_forb(D):
    D = float(D)
    if D >= 0.5:
        return 0.0
    return I_t(D)


def R_forb_alt(D):
    """Equivalent conditional-entropy form 1 - (1/2 + D) H_b(D / (1/2 + D))."""
    D = float(D)
    return 1 - (0.5 + D) * Hb(D / (0.5 + D))


def R_forb_exam(D):
    """Exam solution's final line 1 + (1/2) log[(1/2)/(1/2+D)] + D log[D/(1/2+D)]."""
    D = float(D)
    s = 1 + 0.5 * LOG2(0.5 / (0.5 + D))
    if D > 0:
        s += D * LOG2(D / (0.5 + D))
    return s


def R_sym(D):
    D = float(D)
    return 1 - Hb(D) if D < 0.5 else 0.0


# S06a: any positive mass on the forbidden cell gives infinite distortion
ok(exp_dist([[F(1, 2) - F(1, 100), F(1, 100)], [F(0), F(1, 2)]], dF) == INF,
   "positive mass on (0,1) must give infinite distortion")
# S06b/S07a/S07b: the table has the right marginal and distortion t
for t in [F(0), F(1, 10), F(1, 4), F(1, 2)]:
    P = table_t(t)
    ok(sum(P[0]) == F(1, 2) and sum(P[1]) == F(1, 2), "row sums = p_X")
    ok(exp_dist(P, dF) == float(t), "E d = t")
    ok(P[1][0] / sum(P[1]) == 2 * t, "conditional flip probability = 2t")
# S08a-S08c: closed form I(t) equals the table MI
for k in range(0, 501):
    t = F(k, 1000)
    ok(close(I_t(t), mi_table(table_t(t))), f"I(t) closed form at t={t}")
# S09a: the two chain-rule terms (central differences)
for k in range(1, 100):
    t = k / 200.0
    h = 1e-6
    d1 = (Hb(0.5 - t - h) - Hb(0.5 - t + h)) / (2 * h)
    ok(close(d1, -LOG2((1 + 2 * t) / (1 - 2 * t)), 1e-5), f"d/dt Hb(1/2-t) at t={t}")
    d2 = (0.5 * Hb(2 * t + 2 * h) - 0.5 * Hb(2 * t - 2 * h)) / (2 * h)
    ok(close(d2, LOG2((1 - 2 * t) / (2 * t)), 1e-5), f"d/dt Hb(2t)/2 at t={t}")
# S09a/S09b: derivative formula (central difference) and its sign
for k in range(1, 100):
    t = k / 200.0
    h = 1e-6
    num = (I_t(t + h) - I_t(t - h)) / (2 * h)
    ana = LOG2(2 * t / (1 + 2 * t))
    ok(close(num, ana, 1e-5), f"I'(t) formula at t={t}")
    ok(ana < 0, "I'(t) < 0 on (0, 1/2)")
# S09b brute force: the minimum over the feasible interval is at t = min(D, 1/2)
for D in [0.0, 0.05, 0.1, 0.25, 0.4, 0.5, 0.7]:
    tmax = min(D, 0.5)
    grid = [tmax * k / 2000 for k in range(2001)]
    best = min(I_t(t) for t in grid)
    ok(close(best, I_t(tmax)), f"optimum at boundary for D={D}")
# S10a/S10b endpoints
ok(close(I_t(0), 1.0), "D=0 gives R=1")
ok(close(I_t(0.5), 0.0), "t=1/2 gives R=0")
ok(table_t(F(1, 2)) == [[F(1, 2), 0], [F(1, 2), 0]], "t=1/2 table is constant xhat=0")
ok(exp_dist(table_t(F(1, 2)), dF) == 0.5, "constant 0 has distortion 1/2")
# S11a/S11b equivalence of the three expressions, and the checked values (E14)
for k in range(0, 501):
    D = k / 1000.0
    ok(close(R_forb(D), R_forb_alt(D)), f"conditional-entropy form at D={D}")
    ok(close(R_forb(D), R_forb_exam(D)), f"exam final-line form at D={D}")
vals = {0.0: 1.0, 0.1: 0.609986547, 0.25: 0.311278124, 0.5: 0.0}
for D, v in vals.items():
    ok(close(R_forb(D), v, 5e-10), f"R({D}) = {v}")
ok(close(R_forb(0.1), 0.609986547, 5e-10), "rounded 0.610")
# S12 comparison with the symmetric fair-binary Hamming RD (E07)
ok(close(R_sym(0.25), 0.1887218755, 5e-11), "symmetric R(1/4) = 0.188722")
ok(close(R_forb(0.25), 0.311278124, 5e-10), "forbidden R(1/4) = 0.311278")
for k in range(0, 701):
    D = k / 1000.0
    ok(R_forb(D) >= R_sym(D) - TOL, f"forbidden >= symmetric at D={D}")
# pointwise distortion comparison used on S12 (feasible-set inclusion)
ok(all(dF[i][j] >= dH[i][j] for i in range(2) for j in range(2)), "dF >= dH pointwise")
# brute force over all binary channels: forbidden RD at D = 1/4 is not beaten
best = INF
N = 400
for a in range(N + 1):          # a = P(xhat=1 | x=0)
    for b in range(N + 1):      # b = P(xhat=0 | x=1)
        P = [[0.5 * (1 - a / N), 0.5 * a / N], [0.5 * b / N, 0.5 * (1 - b / N)]]
        if exp_dist(P, dF) <= 0.25 + 1e-15:
            best = min(best, mi_table(P))
ok(close(best, R_forb(0.25), 1e-9), "grid search reproduces R(1/4)")

# ---------------------------------------------------------------------------
# Problems07, Part 2 (Final 2024 Problem 3): adding a reproduction column
# Illustration on the fair binary Hamming source: a duplicate column changes nothing
# (equality, S17a/S17b); a zero-distortion column gives rate 0 (strict decrease, note only).
# ---------------------------------------------------------------------------
def rd_grid(dmat, D, steps):
    """Brute-force information RD for a fair binary source and a 3-column alphabet."""
    best = INF
    for a0 in range(steps + 1):
        for a1 in range(steps + 1 - a0):
            row0 = [a0 / steps, a1 / steps, (steps - a0 - a1) / steps]
            for b0 in range(steps + 1):
                for b1 in range(steps + 1 - b0):
                    row1 = [b0 / steps, b1 / steps, (steps - b0 - b1) / steps]
                    P = [[0.5 * v for v in row0], [0.5 * v for v in row1]]
                    dist = sum(P[i][j] * dmat[i][j] for i in range(2) for j in range(3) if P[i][j] > 0)
                    if dist <= D + 1e-15:
                        best = min(best, mi_table(P))
    return best


d_dup = [[0, 1, 1], [1, 0, 0]]        # new column x0 duplicates column 1
d_zero = [[0, 1, 0], [1, 0, 0]]       # new column x0 has zero distortion everywhere
ok(close(rd_grid(d_dup, 0.25, 40), R_sym(0.25), 1e-9), "duplicate column: equality at D=1/4")
ok(close(rd_grid(d_zero, 0.25, 8), 0.0, 1e-12), "zero-distortion column: rate 0")

# ---------------------------------------------------------------------------
# Problems08 (Final 2026 Problem 2): independent Gaussian pair, bits
# ---------------------------------------------------------------------------
def det(M):
    M = [row[:] for row in M]
    n = len(M)
    s = 1.0
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        if abs(M[p][c]) < 1e-300:
            return 0.0
        if p != c:
            M[c], M[p] = M[p], M[c]
            s = -s
        s *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            for k in range(c, n):
                M[r][k] -= f * M[c][k]
    return s


def sub(M, idx):
    return [[M[i][j] for j in idx] for i in idx]


def gauss_mi(C, ix, iy):
    """I(X;Y) in bits for jointly Gaussian (X,Y) with covariance C."""
    return 0.5 * LOG2(det(sub(C, ix)) * det(sub(C, iy)) / det(sub(C, ix + iy)))


def Ri(s2, D):
    if D <= 0:
        return INF
    return max(0.0, 0.5 * LOG2(s2 / D))


rng = random.Random(20261222)
# (a) problems08 S07a/S10b: decoupling inequality on random jointly Gaussian, non-product channels:
#     Xhat = A X + W with A full 2x2 and W correlated Gaussian noise
for trial in range(2000):
    s1, s2 = rng.uniform(0.1, 5), rng.uniform(0.1, 5)
    A = [[rng.uniform(-2, 2) for _ in range(2)] for _ in range(2)]
    L = [[rng.uniform(0.05, 2), 0], [rng.uniform(-2, 2), rng.uniform(0.05, 2)]]
    SW = [[sum(L[i][k] * L[j][k] for k in range(2)) for j in range(2)] for i in range(2)]
    SX = [[s1, 0], [0, s2]]
    SXY = [[sum(SX[i][k] * A[j][k] for k in range(2)) for j in range(2)] for i in range(2)]
    SY = [[sum(A[i][k] * SX[k][l] * A[j][l] for k in range(2) for l in range(2)) + SW[i][j]
           for j in range(2)] for i in range(2)]
    C = [[SX[0][0], SX[0][1], SXY[0][0], SXY[0][1]],
         [SX[1][0], SX[1][1], SXY[1][0], SXY[1][1]],
         [SXY[0][0], SXY[1][0], SY[0][0], SY[0][1]],
         [SXY[0][1], SXY[1][1], SY[1][0], SY[1][1]]]
    Ivec = gauss_mi(C, [0, 1], [2, 3])
    I1 = gauss_mi(C, [0], [2])
    I2 = gauss_mi(C, [1], [3])
    ok(Ivec >= I1 + I2 - 1e-9, "decoupling lemma (a)")
    # chain-rule identity used on S09a-S09c: I(X;Y) = I(X1;Y) + I(X2;Y,X1)
    ok(close(Ivec, gauss_mi(C, [0], [2, 3]) + gauss_mi(C, [1], [2, 3, 0]), 1e-7),
       "I(X;Y) = I(X1;Y) + I(X2;Y,X1)")
    # (b) problems08 S14a/S14b: each marginal pays its scalar RD: I(Xi;Xhati) >= R_i(D_i)
    D1 = SX[0][0] - 2 * SXY[0][0] + SY[0][0]
    D2 = SX[1][1] - 2 * SXY[1][1] + SY[1][1]
    ok(I1 >= Ri(s1, D1) - 1e-9 and I2 >= Ri(s2, D2) - 1e-9, "marginal RD bound (b)")

# (c) problems08 S19a-S19c, S20a/S20b: product of scalar backward channels: exact source law, distortion D_i, MI = R_i(D_i)
for (s1, s2, D1, D2) in [(1.0, 4.0, 0.25, 1.0), (2.0, 0.5, 0.5, 0.1), (3.0, 1.0, 1.5, 0.9)]:
    # backward: Xi = Xhati + Zi, Xhati ~ N(0, si - Di), Zi ~ N(0, Di), all independent
    v1, v2 = s1 - D1, s2 - D2
    C = [[s1, 0, v1, 0],
         [0, s2, 0, v2],
         [v1, 0, v1, 0],
         [0, v2, 0, v2]]
    ok(close(C[0][0], s1) and close(C[1][1], s2) and C[0][1] == 0, "source law exact")
    dist = (C[0][0] - 2 * C[0][2] + C[2][2]) + (C[1][1] - 2 * C[1][3] + C[3][3])
    ok(close(dist, D1 + D2), "product channel distortion = D1 + D2")
    ok(close(gauss_mi(C, [0, 1], [2, 3]), Ri(s1, D1) + Ri(s2, D2)), "product MI = R1 + R2")
    ok(close(gauss_mi(C, [0], [2]), Ri(s1, D1)), "scalar backward MI = R_1(D_1)")
# saturation endpoint (problems08 S05a, S21a/S21b): R_i(sigma_i^2) = 0, constant reconstruction has distortion sigma_i^2
ok(Ri(2.0, 2.0) == 0.0 and Ri(2.0, 3.0) == 0.0 and Ri(2.0, 0.0) == INF, "R_i endpoints")
# allocation minimum is attained (grid) for a sample budget; equality of bounds is structural
s1, s2, D = 1.0, 4.0, 2.0
grid = [(D * k / 4000, D - D * k / 4000) for k in range(1, 4000)]
m = min(Ri(s1, a) + Ri(s2, b) for a, b in grid)
ok(m < INF and m >= 0, "finite allocation minimum for D > 0")

# ---------------------------------------------------------------------------
# Figure for problems07 S12 (page 21): both RD curves, D in [0, 0.6]
# ---------------------------------------------------------------------------
def write_svg(path):
    W, H = 1000, 330
    x0, x1, y0, y1 = 110, 960, 280, 20       # plot box (pixels)
    Dmax = 0.6

    def X(D):
        return x0 + (x1 - x0) * D / Dmax

    def Y(R):
        return y0 - (y0 - y1) * R

    def poly(fn):
        pts = []
        for k in range(0, 601):
            D = Dmax * k / 600
            pts.append(f"{X(D):.1f},{Y(fn(D)):.1f}")
        return " ".join(pts)

    blue, gray = "#003876", "#8a94a6"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="Yonsei, Noto Sans, Arial, sans-serif" font-size="24">']
    out.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="#333" stroke-width="2"/>')
    out.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#333" stroke-width="2"/>')
    for D in [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6]:
        out.append(f'<text x="{X(D):.1f}" y="{y0 + 30}" text-anchor="middle">{D:g}</text>')
    for R in [0, 0.5, 1]:
        out.append(f'<text x="{x0 - 12}" y="{Y(R) + 8:.1f}" text-anchor="end">{R:g}</text>')
    out.append(f'<text x="{x1}" y="{y0 - 12}" text-anchor="end">D</text>')
    out.append(f'<text x="{x0 + 40}" y="{y1 + 8}">R (bits)</text>')
    out.append(f'<line x1="{X(0.25):.1f}" y1="{y0}" x2="{X(0.25):.1f}" y2="{Y(R_forb(0.25)):.1f}" '
               f'stroke="#bbb" stroke-dasharray="6 6" stroke-width="2"/>')
    out.append(f'<polyline fill="none" stroke="{gray}" stroke-width="4" points="{poly(R_sym)}"/>')
    out.append(f'<polyline fill="none" stroke="{blue}" stroke-width="5" points="{poly(R_forb)}"/>')
    for fn, col in [(R_forb, blue), (R_sym, gray)]:
        out.append(f'<circle cx="{X(0.25):.1f}" cy="{Y(fn(0.25)):.1f}" r="8" fill="{col}"/>')
    out.append(f'<text x="{X(0.25) + 16:.1f}" y="{Y(R_forb(0.25)) - 8:.1f}" fill="{blue}" '
               f'font-weight="700">0.311 forbidden 0&#8594;1</text>')
    out.append(f'<text x="{X(0.25) - 16:.1f}" y="{Y(R_sym(0.25)) + 34:.1f}" fill="{gray}" text-anchor="end" '
               f'font-weight="700">0.189 Hamming</text>')
    out.append('</svg>\n')
    with open(path, "w") as f:
        f.write("\n".join(out))


here = os.path.dirname(os.path.abspath(__file__))
write_svg(os.path.join(here, "..", "figures", "problems07-rd-curves.svg"))

print(f"R_forb: D=0 {R_forb(0):.9f}, D=0.1 {R_forb(0.1):.9f}, D=0.25 {R_forb(0.25):.9f}, D=0.5 {R_forb(0.5):.9f}")
print(f"R_sym(0.25) = {R_sym(0.25):.10f}")
print(f"{n_checks} checks")
print("ALL CHECKS PASSED")
