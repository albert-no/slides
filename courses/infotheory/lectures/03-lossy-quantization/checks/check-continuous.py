#!/usr/bin/env python3
"""Checks for lecture05-continuous-quantization (deck + note).

Every worked number shown on the slides or in the note is recomputed here, and the
three generated SVG figures (S26 curve, S28 densities, S36 cells) are regenerated from
their closed forms and compared with the path data embedded in the deck.
Plain Python only (fractions, math). Run from the folder 03-lossy-quantization:
    python3 checks/check-continuous.py           # assertions, prints ALL CHECKS PASSED
    python3 checks/check-continuous.py --paths   # print the SVG path strings
"""
import os, sys
from fractions import Fraction as F
from math import log2, sqrt, pi, e, erf, isclose

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.join(HERE, '..', 'lecture05-continuous-quantization.html')

def ok(msg):
    print('OK', msg)

def H(ps):
    return -sum(float(p) * log2(p) for p in ps if p > 0)

def Phi(x):
    return 0.5 * (1 + erf(x / sqrt(2)))

def integrate(fn, a, b, n=200000):
    """Composite Simpson rule (n even)."""
    hstep = (b - a) / n
    s = fn(a) + fn(b)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * fn(a + i * hstep)
    return s * hstep / 3

# ---------------- Resolution and units (E02) ----------------
# S05: Uniform[0,1), K equal bins -> each mass 1/K, H = log2 K exactly.
for K in (2, 4, 8, 16, 1024):
    masses = [F(1, K)] * K
    assert sum(masses) == 1
    assert isclose(H(masses), log2(K))
ok('S05 uniform[0,1): K bins have mass 1/K and H = log2 K (K=2,4,8,16,1024)')

# S06/S07: uniform on length L has h = log2 L; L = 1/2 -> h = -1.
assert log2(0.5) == -1.0
h_half = -integrate(lambda x: 2 * log2(2), 0, 0.5, 1000)
assert isclose(h_half, -1.0)
# K = 4 equal bins on [0,1/2): width 1/8, mass 1/4 each, H = 2 bits; bridge -1 + log2 8 = 2.
width = F(1, 2) / 4
assert width == F(1, 8)
assert isclose(H([F(1, 4)] * 4), 2.0)
assert isclose(-1 + log2(1 / width), 2.0)
ok('S07 uniform[0,1/2): h = -1 bit; 4 bins of width 1/8 give H = 2 = -1 + log2 8')

# S08/S09: bridge H(Q_D X) - log2(1/D) -> h(X) for a continuous density on a compact interval.
# Test density f(x) = 2x on [0,1]: h = -int 2x log2(2x) dx = 1/(2 ln 2) - 1 bits.
h_tri = log2(e) / 2 - 1
assert isclose(-integrate(lambda x: 2 * x * log2(2 * x) if x > 0 else 0.0, 0, 1), h_tri, rel_tol=1e-9)
prev = None
for K in (4, 16, 64, 256, 1024):
    D = 1 / K
    masses = [((i + 1) * D) ** 2 - (i * D) ** 2 for i in range(K)]
    gap = abs(H(masses) - log2(K) - h_tri)
    if prev is not None:
        assert gap < prev
    prev = gap
assert prev < 1e-3
ok('S08 bridge: f=2x on [0,1], |H(Q) - log2 K - h| decreases to %.2e at K=1024' % prev)

# S10/S11: h(aX+c) = h(X) + log2|a|; uniform[0,1) (h=0) -> 2X uniform[0,2) (h=1); -3X+5 has h = log2 3.
assert log2(2) == 1.0 and isclose(log2(abs(-3)), log2(3))
ok('S10 scaling: uniform[0,1) -> 2X has h = 1 bit; a = -3 gives + log2 3')

# S12: matched units: Y = aX, bins a*D -> same index; bridge terms cancel.
for a in (0.5, 2.0, 10.0):
    for x in (0.03, 0.37, 0.70, 0.99):
        D = 0.25
        assert int(x // D) == int(round(a * x, 12) // round(a * D, 12))
    assert isclose((0 + log2(a)) + log2(1 / (a * 0.25)), 0 + log2(1 / 0.25))
ok('S12 matched units: Y = aX with width aD keeps the index; h + log2(1/D) unchanged')

# S13: midpoint error of one uniform cell: (1/D) int_{-D/2}^{D/2} u^2 du = D^2/12 (exact, by antiderivative).
for D in (F(1), F(1, 4), F(1, 8)):
    val = (1 / D) * ((D / 2) ** 3 / 3 - (-D / 2) ** 3 / 3)
    assert val == D * D / 12
ok('S13 midpoint error D^2/12 exact (D = 1, 1/4, 1/8)')

# S14: uniform[0,1), K = 4: H = 2 bits, D = 1/192; K = 8: H = 3, D = 1/768 (quarter).
assert F(1, 4) ** 2 / 12 == F(1, 192) and F(1, 8) ** 2 / 12 == F(1, 768)
assert F(1, 768) / F(1, 192) == F(1, 4)
# direct average over the four cells of the squared error to the midpoint
tot = sum(F(1, 4) * (F(1, 4) ** 2 / 12) for _ in range(4))  # P(cell) * cell error
assert tot == F(1, 192)
ok('S14 K=4: H=2, D=1/192; K=8: H=3, D=1/768 = D/4')

# S03: synthetic weight w = 0.70; 2 bits (4 cells) -> index 2, w_hat 0.625; 3 bits -> index 5, w_hat 0.6875.
w = F(7, 10)
for b, idx, rec, err in ((2, 2, F(5, 8), F(3, 40)), (3, 5, F(11, 16), F(1, 80))):
    K = 2 ** b
    i = int(w * K)
    assert i == idx and (F(2 * i + 1, 2 * K)) == rec and abs(w - rec) == err
    assert F(1, 2 * K) == (F(1, 8) if b == 2 else F(1, 16))
ok('S03 w=0.70: 2 bits -> cell 2, w_hat=0.625 (err 0.075); 3 bits -> cell 5, w_hat=0.6875 (err 0.0125); max error 1/8 -> 1/16')

# ---------------- Continuous information (E03) ----------------
# S23: X ~ uniform[0,1/2) and Z independent: h(X|Z) = h(X) = -1 < 0.
assert log2(0.5) < 0
ok('S23 independent Z, X ~ uniform[0,1/2): h(X|Z) = h(X) = -1 bit (negative)')

def gauss_h(var):
    return 0.5 * log2(2 * pi * e * var)

# S25: I = h(Z) - h(N) with Z ~ N(0, s2 + t2).
def mi(s2, t2):
    return gauss_h(s2 + t2) - gauss_h(t2)
for s2, t2 in ((1, 1), (1, 0.25), (4, 1), (1, 4), (2.5, 0.7)):
    assert isclose(mi(s2, t2), 0.5 * log2(1 + s2 / t2))
# numerical check of h(N(0,v)) against the integral, v = 1 and 0.3
for v in (1.0, 0.3):
    f = lambda x, v=v: (1 / sqrt(2 * pi * v)) * pow(e, -x * x / (2 * v))
    num = -integrate(lambda x: f(x) * log2(f(x)), -12 * sqrt(v), 12 * sqrt(v))
    assert isclose(num, gauss_h(v), rel_tol=1e-9)
ok('S25 I(X;Z) = h(Z) - h(N) = (1/2)log2(1 + s2/t2); Gaussian h checked by quadrature')

# S26: s2 = t2 = 1: I = 0.5 bit, E(Z-X)^2 = E N^2 = 1.
assert mi(1, 1) == 0.5
ok('S26 equal signal and noise: I = 0.5 bit, MSE E(Z-X)^2 = 1')
# curve values quoted in the note
for t2, val in ((0.125, log2(9) / 2), (0.25, log2(5) / 2), (4, log2(1.25) / 2)):
    assert isclose(mi(1, t2), val)
ok('S26 curve: I(1/8)=%.3f, I(1/4)=%.3f, I(4)=%.3f' % (mi(1, .125), mi(1, .25), mi(1, 4)))

# S23 note: h(X|Z) for the Gaussian pair = (1/2) log2(2 pi e s2 t2/(s2+t2)), negative for small noise.
hc = gauss_h(1) - mi(1, 0.01)
assert isclose(hc, 0.5 * log2(2 * pi * e * 1 * 0.01 / 1.01)) and hc < 0
ok('S23 note: s2=1, t2=0.01 gives h(X|Z) = %.3f bits < 0' % hc)

# ---------------- Gaussian maximum entropy (E04) ----------------
hg = gauss_h(1)
hu = log2(2 * sqrt(3))
assert isclose(hg, 2.047095585, abs_tol=1e-9) and isclose(hu, 1.79248125, abs_tol=1e-8)
assert isclose(hg - hu, 0.5 * log2(pi * e / 6))
assert round(hg, 3) == 2.047 and round(hu, 3) == 1.792 and round(hg - hu, 3) == 0.255
# uniform[-sqrt3, sqrt3] has variance 1 (exact: L^2/12 with L = 2 sqrt 3)
assert isclose((2 * sqrt(3)) ** 2 / 12, 1.0)
ok('S34 h(N(0,1)) = %.9f, h(U[-sqrt3,sqrt3]) = %.8f, gap %.4f = (1/2)log2(pi e/6)' % (hg, hu, hg - hu))
# S28 peaks
assert round(1 / sqrt(2 * pi), 3) == 0.399 and round(1 / (2 * sqrt(3)), 3) == 0.289
ok('S28 peaks: Gaussian 0.399, uniform 0.289')
# S29/S32: cross term -E_f log2 g = (1/2)log2(2 pi s2) + (log2 e)/2 for any f with variance s2 (test: uniform, var 1)
cross = integrate(lambda x: (1 / (2 * sqrt(3))) * (0.5 * log2(2 * pi) + x * x / 2 * log2(e)), -sqrt(3), sqrt(3), 2000)
assert isclose(cross, hg, rel_tol=1e-12)
ok('S32 cross term under uniform[-sqrt3,sqrt3] equals (1/2)log2(2 pi e) = %.6f' % cross)
# D(uniform || N(0,1)) = gap
ok('S33 D(f||g) = h(g) - h(f) = %.4f bits for the uniform f' % (hg - hu))

# S36: same cells, boundaries 0, +-sqrt3/2. Uniform masses 1/4; Gaussian 0.193 / 0.307.
d = sqrt(3) / 2
inner = Phi(d) - 0.5
outer = 1 - Phi(d)
assert isclose(2 * inner + 2 * outer, 1.0)
assert round(inner, 3) == 0.307 and round(outer, 3) == 0.193
Hg4 = H([outer, inner, inner, outer])
assert round(Hg4, 3) == 1.962 and Hg4 < 2
ok('S36 Gaussian cell masses %.3f, %.3f (index entropy %.3f < 2); uniform 1/4 each' % (outer, inner, Hg4))

# S37: uniform cell error U[-D/2,D/2]: h = log2 D; bound (1/2)log2(2 pi e D^2/12) = log2 D + 0.2546.
for D in (1.0, 0.25):
    bound = 0.5 * log2(2 * pi * e * D * D / 12)
    assert isclose(bound - log2(D), 0.5 * log2(pi * e / 6)) and bound > log2(D)
ok('S37 uniform cell error: bound exceeds h(U) = log2 D by %.4f bits' % (0.5 * log2(pi * e / 6)))

# ---------------- Figures: regenerate and compare with deck ----------------
def fmt(v):
    return ('%.1f' % v).rstrip('0').rstrip('.')

def path(points):
    return 'M' + ' L'.join('%s,%s' % (fmt(x), fmt(y)) for x, y in points)

# S26: X = 100 + 190 t2 (t2 in [1/8, 4]), Y = 320 - 160 I.
def curve26():
    pts = []
    t2s = [0.125 + i * (4 - 0.125) / 62 for i in range(63)]
    for t2 in t2s:
        pts.append((100 + 190 * t2, 320 - 160 * mi(1, t2)))
    return path(pts)

# S28: X = 450 + 100 x (x in [-4,4]), Y = 330 - 700 f.
def gauss28():
    pts = []
    for i in range(81):
        x = -4 + i * 0.1
        pts.append((450 + 100 * x, 330 - 700 * (1 / sqrt(2 * pi)) * pow(e, -x * x / 2)))
    return path(pts)

# S36: two panels, X = c + 85 x (x in [-2.6,2.6]), c = 250 (uniform) and 750 (Gaussian); Y = 300 - 600 f.
def gauss36():
    pts = []
    for i in range(53):
        x = -2.6 + i * 0.1
        pts.append((750 + 85 * x, 300 - 600 * (1 / sqrt(2 * pi)) * pow(e, -x * x / 2)))
    return path(pts)

PATHS = {'S26 curve': curve26(), 'S28 Gaussian': gauss28(), 'S36 Gaussian': gauss36()}
if '--paths' in sys.argv:
    for k, v in PATHS.items():
        print(k, '\n', v)
    sys.exit(0)
if os.path.exists(DECK):
    html = open(DECK, encoding='utf-8').read()
    for k, v in PATHS.items():
        assert 'd="' + v + '"' in html, k + ' path not found in deck'
    # uniform geometry: S28 rectangle top at Y = 330 - 700/(2 sqrt3); S36 at 300 - 600/(2 sqrt3)
    assert fmt(330 - 700 / (2 * sqrt(3))) == '127.9' and fmt(300 - 600 / (2 * sqrt(3))) == '126.8'
    assert fmt(450 + 100 * sqrt(3)) == '623.2' and fmt(250 + 85 * sqrt(3)) == '397.2' and fmt(250 - 85 * sqrt(3)) == '102.8'
    assert fmt(85 * d) == '73.6' and fmt(750 - 85 * d) == '676.4' and fmt(750 + 85 * d) == '823.6' and fmt(100 + 190 * 1) == '290' and fmt(320 - 160 * 0.5) == '240'
    for frag in ('127.9', '126.8', '623.2', '397.2', '102.8', '176.4', '323.6', '676.4', '823.6'):
        assert frag in html, frag
    ok('figures: S26/S28/S36 paths and key coordinates match the deck')
else:
    print('SKIP figure comparison (deck not found)')

# Deck and note stay in step: same slide IDs in the same order, 65 slides, total shown as 1 / 65.
NOTE = DECK.replace('.html', '-note.html')
if os.path.exists(DECK) and os.path.exists(NOTE):
    import re
    deck_ids = re.findall(r'<div class="slide[^"]*" data-slide-id="([^"]+)"', open(DECK, encoding='utf-8').read())
    note_ids = re.findall(r'<article data-slide-id="([^"]+)"', open(NOTE, encoding='utf-8').read())
    assert deck_ids == note_ids, 'deck and note slide IDs differ'
    assert len(deck_ids) == 65 and len(set(deck_ids)) == 65, len(deck_ids)
    assert '1 / 65' in open(DECK, encoding='utf-8').read()
    ok('IDs: deck and note list the same 65 slide IDs in order')
else:
    print('SKIP ID comparison (deck or note not found)')

print('ALL CHECKS PASSED')
