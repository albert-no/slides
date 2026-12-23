#!/usr/bin/env python3
"""Checks for problems09-distortion-transforms (Final 2024, Problem 2(a-c)).

Run from the topic folder:  python3 checks/check-problems09.py
Plain Python (fractions + math + random with fixed seed); no third-party packages.
Units: log = log2, bits (as the exam states, final24.tex line 22).
(Re)writes three illustrative plots (evidence E12/E15):
  figures/problems09-shift.svg     S08  R0(D) and R0(D-1)          (a = 1, sigma^2 = 1)
  figures/problems09-scale.svg     S14  R0(D) and R0(D/2)          (b = 2, sigma^2 = 1)
  figures/problems09-gaussian.svg  S20  R(D) for d = 5(x-xhat)^2+3, sigma^2 = 1
Also checks the deck/note structure: paired IDs, page numbers, slide total,
per-slide minutes, elapsed times and section blocks (plan timing table).
"""
import math
import os
import random
import re
from fractions import Fraction as F

INF = float("inf")
n_checks = 0


def ok(cond, msg):
    global n_checks
    assert cond, msg
    n_checks += 1


def close(a, b, tol=1e-9):
    if a == INF or b == INF:
        return a == b
    return abs(a - b) <= tol


def log2_pos(v):
    """log2 that refuses a non-positive argument: no log of 0 or of a negative."""
    assert v > 0, f"illegal logarithm argument {v}"
    return math.log2(v)


# ---------------------------------------------------------------------------
# 1. Feasible-set transformations on a finite example (exact arithmetic)
#    Source p on 3 symbols, reproduction alphabet of 3 symbols, d >= 0.
#    Channels: random rational test channels + all deterministic maps.
# ---------------------------------------------------------------------------
rng = random.Random(20241406)
px = [F(1, 2), F(1, 3), F(1, 6)]
d = [[F(0), F(2), F(5)], [F(1), F(0), F(3)], [F(4), F(1), F(0)]]
nx, ny = 3, 3


def rand_channel():
    rows = []
    for _ in range(nx):
        w = [rng.randint(0, 6) for _ in range(ny)]
        if sum(w) == 0:
            w[rng.randrange(ny)] = 1
        s = sum(w)
        rows.append([F(v, s) for v in w])
    return rows


def det_channels():
    out = []
    for a in range(ny):
        for b in range(ny):
            for c in range(ny):
                f = [a, b, c]
                out.append([[F(1) if j == f[i] else F(0) for j in range(ny)] for i in range(nx)])
    return out


channels = det_channels() + [rand_channel() for _ in range(400)]


def exp_d(ch, dist):
    return sum(px[i] * ch[i][j] * dist[i][j] for i in range(nx) for j in range(ny))


a = F(7, 4)
dt = [[v + a for v in row] for row in d]          # tilde d = d + a
for ch in channels:
    ok(exp_d(ch, dt) == exp_d(ch, d) + a, "E[d+a] = E d + a (linearity, exact)")
    for D in [F(k, 4) for k in range(-8, 30)]:
        ok((exp_d(ch, dt) <= D) == (exp_d(ch, d) <= D - a), "F_dtilde(D) = F_d(D - a)")

for b in [F(1, 3), F(2), F(5)]:
    ds = [[b * v for v in row] for row in d]
    for ch in channels:
        ok(exp_d(ch, ds) == b * exp_d(ch, d), "E[b d] = b E d")
        for D in [F(k, 4) for k in range(-8, 30)]:
            ok((exp_d(ch, ds) <= D) == (exp_d(ch, d) <= D / b), "b > 0: F_{bd}(D) = F_d(D/b)")
            if D < 0:
                ok(not exp_d(ch, ds) <= D, "d >= 0, D < 0: infeasible")

# b = 0: d* == 0 by definition; every channel has E d* = 0
dz = [[F(0)] * ny for _ in range(nx)]
for ch in channels:
    ok(exp_d(ch, dz) == 0, "b = 0: E d* = 0 for every channel")
    for D in [F(k, 4) for k in range(-8, 9)]:
        ok((exp_d(ch, dz) <= D) == (D >= 0), "b = 0: feasible iff D >= 0")


# ---------------------------------------------------------------------------
# 2. Same channels, same objective => same infimum. Grid RD for a fair bit
#    with Hamming distortion: R(D) = 1 - Hb(D) on [0, 1/2], 0 beyond, +inf for D < 0.
#    Brute force over symmetric and asymmetric binary channels on a grid.
# ---------------------------------------------------------------------------
def Hb(p):
    if p <= 0 or p >= 1:
        return 0.0
    return -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def mi(pxv, ch):
    py = [sum(pxv[i] * ch[i][j] for i in range(len(pxv))) for j in range(len(ch[0]))]
    s = 0.0
    for i in range(len(pxv)):
        for j in range(len(ch[0])):
            v = pxv[i] * ch[i][j]
            if v > 0:
                s += v * math.log2(v / (pxv[i] * py[j]))
    return s


G = 200
bin_ch = []
for i in range(G + 1):
    for j in range(G + 1):
        e0, e1 = i / G, j / G                      # P(xhat != x | x = 0), | x = 1
        ch = [[1 - e0, e0], [e1, 1 - e1]]
        bin_ch.append((0.5 * e0 + 0.5 * e1, mi([0.5, 0.5], ch)))   # (E Hamming, I)


def grid_R(Dfun_of_Ed, D):
    vals = [I for Ed, I in bin_ch if Dfun_of_Ed(Ed) <= D + 1e-12]
    return min(vals) if vals else INF


def R_ham(D):
    if D < 0:
        return INF
    if D >= 0.5:
        return 0.0
    return 1 - Hb(D)


for D in [-0.5, 0.0, 0.1, 0.25, 0.4, 0.6]:
    ok(close(grid_R(lambda e: e, D), R_ham(D), 2e-2), f"grid RD fair bit at D={D}")
aa = 0.3
for D in [0.1, 0.3, 0.4, 0.55, 0.7, 0.9]:
    ok(close(grid_R(lambda e: e + aa, D), grid_R(lambda e: e, D - aa), 1e-12), "shift: same grid infimum")
    ok(close(grid_R(lambda e: e + aa, D), R_ham(D - aa), 2e-2), "shift: grid matches R(D - a)")
ok(grid_R(lambda e: e + aa, 0.29) == INF, "shift: D < a infeasible for Hamming (min E d = 0)")
for bb in [0.5, 2.0]:
    for D in [-0.1, 0.05, 0.2, 0.5, 1.2]:
        ok(close(grid_R(lambda e: bb * e, D), grid_R(lambda e: e, D / bb), 1e-12), "scale: same grid infimum")
        ok(close(grid_R(lambda e: bb * e, D), R_ham(D / bb), 2e-2), "scale: grid matches R(D/b)")
# b = 0: constant reproduction has I = 0
ok(close(mi([0.5, 0.5], [[1, 0], [1, 0]]), 0.0), "constant reproduction: I = 0")
ok(close(grid_R(lambda e: 0.0, 0.0), 0.0, 1e-12) and grid_R(lambda e: 0.0, -0.01) == INF, "b = 0: R* = 0 (D>=0), inf (D<0)")
# Part (a) parenthetical: R~(D) = R(D-a) >= R(D) (R nonincreasing); equal where both 0, unequal elsewhere
ok(R_ham(0.6 - aa) > R_ham(0.6), "shift: different at D = 0.6")
ok(R_ham(0.9 - aa) == R_ham(0.9) == 0.0, "shift: equal (both 0) at D = 0.9")


# ---------------------------------------------------------------------------
# 3. Gaussian squared-error RD and Part (c)
# ---------------------------------------------------------------------------
def R_se(delta, s2):
    """Squared-error information RD of N(0, s2), s2 > 0. No log at delta <= 0."""
    assert s2 > 0
    if delta <= 0:
        return INF            # delta < 0 infeasible; delta = 0 exact recovery: infinite MI
    if delta >= s2:
        return 0.0
    return 0.5 * log2_pos(s2 / delta)


def R_c(D, s2):
    """Our piecewise answer to Part (c), s2 > 0."""
    assert s2 > 0
    if D <= 3:
        return INF
    if D >= 3 + 5 * s2:
        return 0.0
    return 0.5 * log2_pos(5 * s2 / (D - 3))


def R_c_exam(D, s2):
    """Exam key (final24.tex 140-143): only defined on D >= 3; formula on 3 <= D <= 5 s2 + 3."""
    if D > 5 * s2 + 3:
        return 0.0
    return 0.5 * log2_pos(5 * s2 / (D - 3))   # raises at D = 3: the endpoint the key mis-states


for s2 in [0.2, 1.0, 2.5, 7.0]:
    Ds = [3 - 2.0, 3 - 1e-9, 3.0, 3 + 1e-6, 3.5, 3 + 2.5 * s2, 3 + 5 * s2 - 1e-9, 3 + 5 * s2, 3 + 5 * s2 + 1, 40.0]
    for D in Ds:
        ok(close(R_c(D, s2), R_se((D - 3) / 5, s2), 1e-12), f"R(D) = R_se((D-3)/5), D={D}, s2={s2}")
        if D <= 3:
            ok(R_c(D, s2) == INF, "no finite rate at D <= 3")
    # both endpoints
    ok(R_c(3 + 5 * s2, s2) == 0.0, "zero at D = 3 + 5 s2")
    ok(close(0.5 * log2_pos(5 * s2 / (5 * s2)), 0.0), "log branch tends to 0 at the right endpoint")
    ok(R_c(3 + 1e-9, s2) > 10, "rate blows up as D -> 3+")
    ok(R_c(3 + 5 * s2 + 1e-9, s2) == 0.0 and R_c(3 + 5 * s2 - 1e-6, s2) > 0, "zero-rate threshold exactly 3 + 5 s2")
    # exam key agrees strictly inside, and fails (illegal log) at D = 3
    for D in [3.5, 3 + 2.5 * s2, 3 + 5 * s2 + 1]:
        ok(close(R_c_exam(D, s2), R_c(D, s2)), "exam key agrees for D > 3")
    try:
        R_c_exam(3.0, s2)
        ok(False, "exam key should hit log(5 s2 / 0) at D = 3")
    except (AssertionError, ZeroDivisionError):
        n_checks += 1
    # achievability by the backward Gaussian test channel: X = Xhat + Z, Xhat ~ N(0, s2 - delta), Z ~ N(0, delta)
    for D in [3 + 0.3 * 5 * s2, 3 + 0.9 * 5 * s2]:
        delta = (D - 3) / 5
        I = 0.5 * log2_pos(s2 / delta)          # I(X;Xhat) = h(X) - h(Z) for jointly Gaussian
        Ed = 5 * delta + 3                      # E[5 (X - Xhat)^2 + 3] = 5 E Z^2 + 3
        ok(close(Ed, D) and close(I, R_c(D, s2)), "backward channel meets budget with equality")
    # constant reproduction xhat = 0: E d = 5 s2 + 3, I = 0
    ok(close(5 * s2 + 3, 3 + 5 * s2), "constant 0 costs 3 + 5 s2")

# sigma^2 = 0 (note only): X = 0 a.s., xhat = 0 gives E d = 3 with I = 0
ok(min(5 * (0 - xh) ** 2 + 3 for xh in [-1, -0.5, 0, 0.5, 1]) == 3, "sigma^2 = 0: min E d = 3 at xhat = 0")

# E12 checkpoints, sigma^2 = 1 (exact: arguments are powers of 2)
for D, R in [(4.25, 1.0), (5.5, 0.5), (8.0, 0.0)]:
    ok(R_c(D, 1.0) == R, f"E12 checkpoint ({D}, {R})")
ok(F(5) / (F(17, 4) - 3) == 4 and F(5) / (F(11, 2) - 3) == 2, "checkpoint ratios 4 and 2")


# E15 unit-variance curve and its shift/scale
def R0(D):
    return R_se(D, 1.0)


ok(R0(0.0) == INF and R0(-1) == INF and R0(1.0) == 0.0 and R0(0.25) == 1.0 and R0(0.5) == 0.5, "R0 values")
ok(R0(1.5 - 1) == 0.5 and R0(1.5) == 0.0, "shift plot: D = 1.5 gives 0.5 vs 0")
ok(R0(2 - 1) == 0.0 and R0(2 - 1 - 1e-9) > 0, "shift plot: zero-rate threshold 2")
ok(R0(1 - 1) == INF, "shift plot: R0(D-1) = inf at D = 1")
ok(R0(1.0 / 2) == 0.5 and R0(0.5) == 0.5, "scale plot arrow: R0(0.5) = R0(1/2) = 0.5")
ok(R0(0.5 / 2) == 1.0 and R0(0.5) / 2 == 0.25, "scale plot: R*(1/2) = 1 vs R(1/2)/2 = 1/4")
ok(R0(2.0 / 2) == 0.0 and R0(2.0 / 2 - 1e-9) > 0, "scale plot: zero-rate threshold 2")
ok(close(R_c(3 + 5 * 2 ** -5, 1.0), 2.5), "Gaussian plot clipped at R = 2.5 at D = 3.15625")

# ---------------------------------------------------------------------------
# 4. Plots (illustrative; inputs are fixed here)
# ---------------------------------------------------------------------------
BLUE, GRAY, LIGHT = "#003876", "#8a94a6", "#e8eef6"
RMAX = 2.5


def svg_axes(W, H, x0, x1, y0, y1, Dlo, Dhi, Dticks, Rticks):
    X = lambda D: x0 + (x1 - x0) * (D - Dlo) / (Dhi - Dlo)
    Y = lambda R: y0 - (y0 - y1) * R / RMAX
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="Yonsei, Noto Sans, Arial, sans-serif" font-size="26">']
    return X, Y, out


def finish_axes(out, X, Y, x0, x1, y0, y1, Dticks, Rticks):
    out.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="#333" stroke-width="2"/>')
    out.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#333" stroke-width="2"/>')
    for D in Dticks:
        out.append(f'<line x1="{X(D):.1f}" y1="{y0}" x2="{X(D):.1f}" y2="{y0 + 8}" stroke="#333" stroke-width="2"/>')
        out.append(f'<text x="{X(D):.1f}" y="{y0 + 36}" text-anchor="middle">{D:g}</text>')
    for R in Rticks:
        out.append(f'<text x="{x0 - 12}" y="{Y(R) + 9:.1f}" text-anchor="end">{R:g}</text>')
    out.append(f'<text x="{x1 + 22}" y="{y0 + 9}" text-anchor="start" font-style="italic">D</text>')
    out.append(f'<text x="{x0 + 14}" y="{y1 + 4}">R (bits)</text>')


def poly(fn, Dstart, Dend, X, Y, n=500):
    """Polyline of a finite branch. Dstart must lie strictly inside the finite region."""
    pts = []
    for k in range(n + 1):
        D = Dstart + (Dend - Dstart) * k / n
        R = fn(D)
        assert R != INF and R <= RMAX + 1e-9, f"finite branch only: D={D}"
        pts.append(f"{X(D):.1f},{Y(R):.1f}")
    return " ".join(pts)


def key(out, x, y, col, width, label, dash=False):
    da = ' stroke-dasharray="10 7"' if dash else ""
    out.append(f'<line x1="{x}" y1="{y - 9}" x2="{x + 46}" y2="{y - 9}" stroke="{col}" stroke-width="{width}"{da}/>')
    out.append(f'<text x="{x + 58}" y="{y}" fill="{col}" font-weight="700">{label}</text>')


DMIN0 = 2 ** -5          # R0(DMIN0) = 2.5 = RMAX
here = os.path.dirname(os.path.abspath(__file__))
figdir = os.path.join(here, "..", "figures")
W, H = 1000, 330
x0, x1, y0, y1 = 90, 925, 270, 24

# --- S08: shift, a = 1 ---
X, Y, out = svg_axes(W, H, x0, x1, y0, y1, 0, 3, None, None)
out.append(f'<rect x="{X(0):.1f}" y="{y1}" width="{X(1) - X(0):.1f}" height="{y0 - y1}" fill="{LIGHT}"/>')
out.append(f'<text x="{X(0.5):.1f}" y="{Y(1.9):.1f}" text-anchor="middle" fill="{BLUE}">shifted: +&#8734;</text>')
out.append(f'<line x1="{X(1):.1f}" y1="{y0}" x2="{X(1):.1f}" y2="{y1}" stroke="{BLUE}" stroke-dasharray="6 6" stroke-width="2"/>')
finish_axes(out, X, Y, x0, x1, y0, y1, [0, 0.5, 1, 1.5, 2, 2.5, 3], [0, 1, 2])
f_shift = lambda D: R0(D - 1)
out.append(f'<polyline fill="none" stroke="{GRAY}" stroke-width="5" points="{poly(R0, DMIN0, 3, X, Y)}"/>')
out.append(f'<polyline fill="none" stroke="{BLUE}" stroke-width="5" stroke-dasharray="14 8" points="{poly(f_shift, 1 + DMIN0, 3, X, Y)}"/>')
out.append(f'<circle cx="{X(1.5):.1f}" cy="{Y(0.5):.1f}" r="9" fill="{BLUE}"/>')
out.append(f'<circle cx="{X(1.5):.1f}" cy="{Y(0):.1f}" r="9" fill="{GRAY}"/>')
out.append(f'<text x="{X(1.5) + 18:.1f}" y="{Y(0.5) - 10:.1f}" fill="{BLUE}" font-weight="700">0.5 bit at D = 1.5</text>')
out.append(f'<text x="{X(2.5):.1f}" y="{Y(0) - 16:.1f}" text-anchor="middle" fill="#333">both 0 for D &#8805; 2</text>')
key(out, X(1.2), Y(2.2), GRAY, 5, "R(D), unit-variance Gaussian")
key(out, X(1.2), Y(1.75), BLUE, 5, "R(D &#8722; 1): shift a = 1", dash=True)
out.append("</svg>\n")
with open(os.path.join(figdir, "problems09-shift.svg"), "w") as fh:
    fh.write("\n".join(out))

# --- S14: scale, b = 2 ---
X, Y, out = svg_axes(W, H, x0, x1, y0, y1, 0, 3, None, None)
finish_axes(out, X, Y, x0, x1, y0, y1, [0, 0.5, 1, 1.5, 2, 2.5, 3], [0, 1, 2])
f_scale = lambda D: R0(D / 2)
out.append(f'<polyline fill="none" stroke="{GRAY}" stroke-width="5" points="{poly(R0, DMIN0, 3, X, Y)}"/>')
out.append(f'<polyline fill="none" stroke="{BLUE}" stroke-width="5" stroke-dasharray="14 8" points="{poly(f_scale, 2 * DMIN0, 3, X, Y)}"/>')
out.append(f'<defs><marker id="q9arr" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">'
           f'<path d="M0,0 L10,5 L0,10 z" fill="#333"/></marker></defs>')
out.append(f'<line x1="{X(0.5) + 10:.1f}" y1="{Y(0.5):.1f}" x2="{X(1) - 12:.1f}" y2="{Y(0.5):.1f}" stroke="#333" stroke-width="3" marker-end="url(#q9arr)"/>')
out.append(f'<circle cx="{X(0.5):.1f}" cy="{Y(0.5):.1f}" r="9" fill="{GRAY}"/>')
out.append(f'<circle cx="{X(1):.1f}" cy="{Y(0.5):.1f}" r="9" fill="{BLUE}"/>')
out.append(f'<text x="{X(1) + 18:.1f}" y="{Y(0.5) - 12:.1f}" fill="#333" font-weight="700">0.5 bit: D doubles, 0.5 &#8594; 1</text>')
out.append(f'<text x="{X(2.5):.1f}" y="{Y(0) - 16:.1f}" text-anchor="middle" fill="#333">both 0 for D &#8805; 2</text>')
key(out, X(1.2), Y(2.2), GRAY, 5, "R(D), unit-variance Gaussian")
key(out, X(1.2), Y(1.75), BLUE, 5, "R(D/2): scale b = 2", dash=True)
out.append("</svg>\n")
with open(os.path.join(figdir, "problems09-scale.svg"), "w") as fh:
    fh.write("\n".join(out))

# --- S20: Part (c), sigma^2 = 1 ---
X, Y, out = svg_axes(W, H, x0, x1, y0, y1, 2, 10, None, None)
out.append(f'<rect x="{X(2):.1f}" y="{y1}" width="{X(3) - X(2):.1f}" height="{y0 - y1}" fill="{LIGHT}"/>')
out.append(f'<text x="{X(2.5):.1f}" y="{Y(1.25):.1f}" text-anchor="middle" fill="{BLUE}">+&#8734;</text>')
out.append(f'<line x1="{X(3):.1f}" y1="{y0}" x2="{X(3):.1f}" y2="{y1}" stroke="{BLUE}" stroke-dasharray="6 6" stroke-width="2"/>')
finish_axes(out, X, Y, x0, x1, y0, y1, [2, 3, 4, 5, 6, 7, 8, 9, 10], [0, 1, 2])
f_c = lambda D: R_c(D, 1.0)
out.append(f'<polyline fill="none" stroke="{BLUE}" stroke-width="5" points="{poly(f_c, 3 + 5 * DMIN0, 10, X, Y)}"/>')
for D, R, lab, dx, dy, anc in [(4.25, 1.0, "(4.25, 1)", 18, -12, "start"),
                               (5.5, 0.5, "(5.5, 0.5)", 18, -12, "start"),
                               (8.0, 0.0, "(8, 0)", 0, -22, "middle")]:
    out.append(f'<circle cx="{X(D):.1f}" cy="{Y(R):.1f}" r="9" fill="{BLUE}"/>')
    out.append(f'<text x="{X(D) + dx:.1f}" y="{Y(R) + dy:.1f}" text-anchor="{anc}" fill="#333" font-weight="700">{lab}</text>')
out.append(f'<text x="{X(3) + 80:.1f}" y="{Y(1.6):.1f}" fill="{BLUE}">asymptote D = 3</text>')
out.append("</svg>\n")
with open(os.path.join(figdir, "problems09-gaussian.svg"), "w") as fh:
    fh.write("\n".join(out))


# ---------------------------------------------------------------------------
# 5. Structure: deck/note IDs, pages, slide total, minutes, elapsed, sections
# ---------------------------------------------------------------------------
top = os.path.join(here, "..")
deck = open(os.path.join(top, "problems09-distortion-transforms.html")).read()
note = open(os.path.join(top, "problems09-distortion-transforms-note.html")).read()
deck_ids = re.findall(r"<!-- (S\d\d(?:[a-z]\d?)?) — [^\n]*-->\n<div class=\"slide", deck)
note_ids = re.findall(r"<!-- (S\d\d(?:[a-z]\d?)?) — [^\n]*-->\n<article", note)
ok(deck_ids == note_ids and len(deck_ids) > 0, "deck/note comment IDs match in order")
ok(len(re.findall(r'class="slide[ "]', deck)) == len(deck_ids), "one comment line per slide")
ok(f'1 / {len(deck_ids)}</div>' in deck, "slide counter total")
base = sorted(set(re.sub(r"[a-z]\d?$", "", s) for s in deck_ids))
ok(base == [f"S{k:02d}" for k in range(1, 23)], "plan IDs S01-S22 all present")
arts = re.findall(r"<h2>(\d+)\. [^<]*</h2>\n<p class=\"pace\">([^&]*) &middot; &asymp;([\d.]+) min[^&]*&middot; elapsed &asymp;([\d.]+) min</p>", note)
ok(len(arts) == len(deck_ids), "one numbered article with pace line per slide")
ok([int(a_[0]) for a_ in arts] == list(range(1, len(deck_ids) + 1)), "h2 number = page")
plan_min = {"S01": 0.5, "S02": 0.5, "S03": 1.5, "S04": 0.5, "S05": 1.5, "S06": 4, "S07": 3, "S08": 2,
            "S09": 0.5, "S10": 2, "S11": 4, "S12": 2, "S13": 2, "S14": 1.5, "S15": 0.5, "S16": 2,
            "S17": 5, "S18": 1.5, "S19": 2.5, "S20": 1.5, "S21": 1, "S22": 0.5}
row_sum = {}
el = F(0)
sec = {}
for sid, (pg, secname, m, e) in zip(deck_ids, arts):
    m, e = F(m), F(e)
    el += m
    ok(el == e, f"elapsed at {sid}")
    row_sum[sid[:3]] = row_sum.get(sid[:3], 0) + m
    sec[secname] = sec.get(secname, 0) + m
for k, v in plan_min.items():
    ok(row_sum[k] == F(v), f"minutes of row {k}")
ok(el == 40, "total 40 min")
for sid, (pg, secname, m, e) in zip(deck_ids, arts):
    if sid in ("S06", "S11", "S17"):
        ok(F(m) == {"S06": 4, "S11": 4, "S17": 5}[sid], f"work pause {sid} uninterrupted minutes")
ok(sec == {"Opening": F(5, 2), "Additive shift": 11, "Multiplicative scale": 12,
           "Gaussian application": 13, "Closing": F(3, 2)}, f"section blocks {sec}")

print(f"R_c checkpoints (sigma^2=1): {R_c(4.25, 1.0)}, {R_c(5.5, 1.0)}, {R_c(8.0, 1.0)}")
print(f"{n_checks} checks")
print("ALL CHECKS PASSED")
