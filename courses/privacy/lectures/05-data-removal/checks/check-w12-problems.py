"""Checks for w12-problems.html (Problem Session 12, HW4 Q4(a)-(c), influence deletion).

Run from the repo root:
    python3 -I courses/privacy/lectures/05-data-removal/checks/check-w12-problems.py
    python3 -I courses/privacy/lectures/05-data-removal/checks/check-w12-problems.py --emit   # print SVG paths

What this verifies (derivation validation with exact rationals, not empirical replication):
  * the added scalar example (E06): n = 3, l_i = (u - a_i)^2 / 2, a = (0, 1, 5), delete 5:
    theta_o = 2, H_F = 1, g_z = -3, H_R = 2/3, theta_r = 1/2, theta_I = 1, theta_N = 1/2,
    path theta(t) = (6 - 5t)/(3 - t) solving grad F_t = 0, theta'(0) = -1 = H_F^{-1} g_z / n,
    theta_I for the three deletions = (8/3, 7/3, 1), max gap 5/3 <= 2G/(lambda_F n) = 2;
  * the counterexample of S12: F = (u + u^2)/2 strongly convex, F_t minimizer -1/(2(1-t)), F_1 = u/2 unbounded below;
  * the curvature curves of S04b and every plotted coordinate of the deck SVGs;
  * deck/note comment-ID sequences, 1 / N, pace lines, section budgets, plan-row minutes, attempt minutes,
    the data-slide-id sequence and the absence of \\epsilon.
It does not inspect rendered pages; render checks are separate.
"""
import os
import re
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.join(HERE, '..', 'w12-problems.html')
NOTE = os.path.join(HERE, '..', 'w12-problems-note.html')
FAILS = []
EMIT = '--emit' in sys.argv


def check(name, ok):
    if EMIT:
        return
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        FAILS.append(name)


deck = open(DECK, encoding='utf-8').read()
note = open(NOTE, encoding='utf-8').read()

# ---------- scalar example (E06) ----------
a = [Fr(0), Fr(1), Fr(5)]
n = 3
theta_o = sum(a) / n                       # minimizer of F = (1/n) sum (u - a_i)^2 / 2
H_F = Fr(1)                                # F'' = 1
z = Fr(5)
g = {ai: theta_o - ai for ai in a}         # gradient of (u - a_i)^2/2 at theta_o
g_z = g[z]
H_R = H_F - Fr(1, n)                       # R_z'' = 1 - 1/n
retained = [ai for ai in a if ai != z]
theta_r = sum(retained) / len(retained)
theta_I = {ai: theta_o + g[ai] / (n * H_F) for ai in a}
theta_N = theta_o + g_z / (n * H_R)
check('scalar: theta_o = 2, H_F = 1, g_z = -3', theta_o == 2 and H_F == 1 and g_z == -3)
check('scalar: H_R = 2/3, theta_r = 1/2', H_R == Fr(2, 3) and theta_r == Fr(1, 2))
check('scalar: R_z gradient vanishes at theta_r (same n)', (sum(theta_r - ai for ai in a) - (theta_r - z)) / n == 0)
check('scalar: theta_I = 1 (delete 5), theta_I - theta_r = 1/2', theta_I[z] == 1 and theta_I[z] - theta_r == Fr(1, 2))
check('scalar: theta_N = 1/2 = theta_r (quadratic, M = 0)', theta_N == Fr(1, 2) == theta_r)
check('scalar: theta_I for deleting 0, 1, 5 = 8/3, 7/3, 1',
      [theta_I[Fr(0)], theta_I[Fr(1)], theta_I[Fr(5)]] == [Fr(8, 3), Fr(7, 3), Fr(1)])
check('scalar: gradients g = 2, 1, -3', [g[Fr(0)], g[Fr(1)], g[Fr(5)]] == [2, 1, -3])
G = max(abs(v) for v in g.values())
lamF = H_F
vals = list(theta_I.values())
gap = max(vals) - min(vals)
check('scalar: G = 3, max gap 5/3 <= 2G/(lambda_F n) = 2',
      G == 3 and gap == Fr(5, 3) and 2 * G / (lamF * n) == 2 and gap <= 2)
check('scalar: every pairwise gap <= 2G/(lambda_F n)',
      all(abs(x - y) <= 2 * G / (lamF * n) for x in vals for y in vals))


def path(t):
    return (6 - 5 * t) / (3 - t)


ts = [Fr(k, 20) for k in range(21)]
# grad F_t(u) = (1/3)[(3u - 6) - t(u - 5)]
check('path: grad F_t(theta(t)) = 0 at t = k/20', all((3 * path(t) - 6) - t * (path(t) - 5) == 0 for t in ts))
check('path: theta(0) = 2, theta(1) = 1/2', path(Fr(0)) == 2 and path(Fr(1)) == Fr(1, 2))
h = Fr(1, 10 ** 9)
dnum = (path(h) - path(Fr(0))) / h
check('path: theta\'(0) = -9/9 = -1 = H_F^{-1} g_z / n (formula -9/(3-t)^2; difference quotient)',
      Fr(-9, 9) == -1 == g_z / (n * H_F) and abs(dnum + 1) < Fr(1, 10 ** 6))
check('path: theta(t) <= 2 - t on [0, 1] (tangent above the path)', all(path(t) <= 2 - t for t in ts))
check('path: curvature of F_t = 1 - t/3 drops from 1 to 2/3', 1 - Fr(0) / 3 == 1 and 1 - Fr(1) / 3 == Fr(2, 3))

# ---------- counterexample (S12) ----------
# n = 2, l1 = u, l2 = u^2, delete z2: F = (u + u^2)/2, F'' = 1; F_t = (u + (1-t)u^2)/2
def Ft_grad(u, t):
    return (1 + 2 * (1 - t) * u) / 2


check('counterexample: F\'\' = 1 (strongly convex)', Fr(2, 2) == 1)
check('counterexample: theta(t) = -1/(2(1-t)) is stationary for t = 0, 1/2, 9/10',
      all(Ft_grad(Fr(-1) / (2 * (1 - t)), t) == 0 for t in (Fr(0), Fr(1, 2), Fr(9, 10))))
check('counterexample: F_1 = u/2 has derivative 1/2 everywhere (no minimizer)',
      all(Ft_grad(u, Fr(1)) == Fr(1, 2) for u in (Fr(-10), Fr(0), Fr(7))))


# ---------- SVG geometry ----------
def fmt_path(pts):
    return 'M' + ' L'.join(f'{float(x):.1f},{float(y):.1f}' for x, y in pts)


def find_path_after(marker, idx):
    seg = deck[deck.index(marker):]
    return re.findall(r'<path d="(M[^"]+)"', seg)[idx]


# S04b curvature: X = 140 + 220(u + 0.5), Y = 204 - 80 f
def cX(u): return 140 + 220 * (u + Fr(1, 2))
def cY(f): return 204 - 80 * f


steep = [(cX(u), cY(u * u - u)) for u in [Fr(-1, 2) + Fr(5, 2) * k / 24 for k in range(25)]]
flat = [(cX(u), cY(u * u / 4 - u)) for u in [Fr(-1, 2) + Fr(7, 2) * k / 24 for k in range(25)]]
s04b = deck[deck.index('<!-- S04b'):deck.index('<!-- S05')]
p_s04b = re.findall(r'<path d="(M[^"]+)"', s04b)
check('S04b steep curve H=2 path matches (H/2)u^2 - u on [-1/2, 2]', p_s04b[0] == fmt_path(steep))
check('S04b flat curve H=1/2 path matches on [-1/2, 3]', p_s04b[1] == fmt_path(flat))
check('S04b minima: steep (1/2) at (360, 224), flat (2) at (690, 284)',
      (cX(Fr(1, 2)), cY(Fr(1, 4) - Fr(1, 2))) == (360, 224) and (cX(Fr(2)), cY(Fr(1) - 2)) == (690, 284)
      and 'cx="360" cy="224"' in s04b and 'cx="690" cy="284"' in s04b)
check('S04b ticks u = 0,1,2,3 at x = 250, 470, 690, 910',
      [cX(Fr(k)) for k in range(4)] == [250, 470, 690, 910]
      and all(f'x1="{x}" y1="198"' in s04b for x in (250, 470, 690, 910)))

# S11 number line: X = 170 + 140 u
s11 = deck[deck.index('<!-- S11'):deck.index('<!-- S12')]
def nX(u): return 170 + 140 * u
check('S11 data points at a = 0, 1, 5 -> x = 170, 310, 870',
      [nX(v) for v in a] == [170, 310, 870] and all(f'cx="{x}" cy="170"' in s11 for x in (170, 310, 870)))
check('S11 theta_o = 2 at x = 450, influence arrow to theta_I = 1 at x = 310',
      nX(theta_o) == 450 and nX(theta_I[z]) == 310 and 'x1="450" y1="60" x2="318"' in s11 and 'cx="450" cy="60"' in s11)
check('S11 ticks 0..5 at 170 + 140k', all(f'x1="{nX(k)}" y1="164"' in s11 for k in range(6)))

# S15 / S17b path plot: X = 160 + 640 t, Y = 300 - 120 theta
def pX(t): return 160 + 640 * t
def pY(v): return 300 - 120 * v


ppts = [(pX(t), pY(path(t))) for t in ts]
for sid, nxt in (('S15', 'S16'), ('S17b', 'S18a')):
    sl = deck[deck.index(f'<!-- {sid} '):deck.index(f'<!-- {nxt} ')]
    check(f'{sid} path matches theta(t) = (6-5t)/(3-t) at t = k/20', re.findall(r'<path d="(M[^"]+)"', sl)[0] == fmt_path(ppts))
    check(f'{sid} tangent 2 - t from (160,60) to (800,180)',
          (pX(0), pY(2), pX(1), pY(1)) == (160, 60, 800, 180) and 'x1="160" y1="60" x2="800" y2="180"' in sl)
    check(f'{sid} endpoints theta_I (800,180), theta_r (800,240), gap bracket 180-240',
          pY(theta_I[z]) == 180 and pY(theta_r) == 240 and 'cx="800" cy="180"' in sl and 'cx="800" cy="240"' in sl
          and 'x1="830" y1="180" x2="830" y2="240"' in sl)
s17b = deck[deck.index('<!-- S17b'):deck.index('<!-- S18a')]
check('S17b theta ticks 0.5, 1, 1.5, 2 at y = 240, 180, 120, 60',
      [pY(Fr(k, 2)) for k in (1, 2, 3, 4)] == [240, 180, 120, 60]
      and all(f'y1="{y}" x2="160" y2="{y}"' in s17b for y in (240, 180, 120, 60)))
check('S15 theta axis unnumbered (no theta tick labels)', 'text-anchor="end"' not in deck[deck.index('<!-- S15'):deck.index('<!-- S16')])

# S25 distances: X = 120 + 260 u
s25 = deck[deck.index('<!-- S25'):deck.index('<!-- S26')]
def dX(u): return 120 + 260 * u
check('S25 theta_r = 1/2 at x = 250 (square)', dX(theta_r) == 250 and 'x="240" y="130" width="20"' in s25)
check('S25 theta_I = 1, 7/3, 8/3 at x = 380, 726.67, 813.33',
      [round(float(dX(theta_I[v])), 2) for v in (Fr(5), Fr(1), Fr(0))] == [380, 726.67, 813.33]
      and all(f'cx="{x}" cy="140"' in s25 for x in ('380', '726.67', '813.33')))
check('S25 sensitivity bracket 380..813.33 = 5/3; residual bracket 250..380 = 1/2',
      'x1="380" y1="70" x2="813.33"' in s25 and 'x1="250" y1="205" x2="380"' in s25
      and (dX(Fr(8, 3)) - dX(1)) / 260 == Fr(5, 3) and (dX(1) - dX(theta_r)) / 260 == Fr(1, 2))
check('S25 ticks 0..3 at x = 120, 380, 640, 900',
      [dX(k) for k in range(4)] == [120, 380, 640, 900] and all(f'x1="{x}" y1="134"' in s25 for x in (120, 380, 640, 900)))

if EMIT:
    print('S04b steep:', fmt_path(steep))
    print('S04b flat :', fmt_path(flat))
    print('path      :', fmt_path(ppts))
    raise SystemExit(0)

# ---------- quoted numbers ----------
check('deck quotes theta_I = 1, theta_r = 1/2, 8/3, 7/3, 5/3 <= 2, H_R = 2/3',
      all(s in deck for s in (r'\theta_I=1', r'\theta_r=\tfrac12', r'\tfrac83,\tfrac73,1', r'\tfrac53', r'H_R=\tfrac23', r'\frac{6-5t}{3-t}')))
check('deck quotes target 2G/(lambda_F n)', r'\frac{2G}{\lambda_F n}' in deck)
check('scalar example labelled as added illustration on S11, S17a, S17b',
      all('dded' in deck[deck.index(f'<!-- {s} '):deck.index(f'<!-- {t} ')] for s, t in (('S11', 'S12'), ('S17a', 'S17b'), ('S17b', 'S18a'))))
check('original wording quoted only in the note (no "Newton-step approximation" or "certified unlearning" quote in deck)',
      'Newton-step approximation' not in deck and 'used in certified unlearning' not in deck
      and 'Newton-step approximation' in note and 'used to calibrate Gaussian noise' in note)

# ---------- structure ----------
IDRE = re.compile(r'<!-- (S\d+[a-z]?\d?) — ')
dids = IDRE.findall(deck)
nids = IDRE.findall(note)
N = len(dids)
check(f'deck comment-ID sequence == note comment-ID sequence ({N})', dids == nids and N > 0)
check('one slide per deck ID comment', len(re.findall(r'<div class="slide[ "]', deck)) == N)
check('one article per note ID comment', len(re.findall(r'<article[ >]', note)) == N)
check('data-slide-id sequence == comment IDs in deck and note', (lambda I, C: I(deck) == C(deck) and I(note) == C(note) and I(deck) == I(note) and len(I(deck)) > 0)(lambda t: re.findall(r'data-slide-id="([^"]+)"', t), lambda t: re.findall(r'<!-- (S\d+[a-z0-9]*) — ', t)))
TRE = re.compile(r'<!-- S\d+[a-z]?\d? — (.+?) -->')
check('note comment titles == deck comment titles', TRE.findall(deck) == TRE.findall(note))
base = [re.match(r'S(\d+)', i).group(1) for i in dids]
check('plan IDs S01..S29 all present, in order', sorted(set(base), key=int) == [f'{k:02d}' for k in range(1, 30)]
      and base == sorted(base, key=int))
check(f'slide total 1 / {N}', f'1 / {N}' in deck and N == 32)
check(f'note meta states {N} slides', f'{N} slides' in note)
H2 = re.findall(r'<article[^>]*>\s*<h2>(\d+)\. ', note)
check('note h2 numbers are 1..N', H2 == [str(k) for k in range(1, N + 1)])
PACE = re.compile(r'<p class="pace">([^&]*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>')
paces = PACE.findall(note)
check('one pace line per article', len(paces) == N)
run, ok = Fr(0), True
for _, m, e in paces:
    run += Fr(m)
    ok &= run == Fr(e)
check('elapsed is the running sum of minutes', ok)
check('note elapsed ends at 60', Fr(paces[-1][2]) == 60)
sums = {}
for s, m, _ in paces:
    sums[s] = sums.get(s, 0) + Fr(m)
check('section sums 5/18/12/20/5', sums == {'Setup': 5, 'Differentiate the path': 18, 'Interpret the approximation': 12,
                                           'Bound deletion-choice sensitivity': 20, 'Synthesis': 5})
mins = {i: Fr(p[1]) for i, p in zip(nids, paces)}
PLAN = {'S01': '.5', 'S02': '.5', 'S03': '1', 'S04': '3', 'S05': '.5', 'S06': '1.5', 'S07': '6', 'S08': '2', 'S09': '3',
        'S10': '2', 'S11': '2', 'S12': '1', 'S13': '.5', 'S14': '1.5', 'S15': '4', 'S16': '2', 'S17': '3', 'S18': '1',
        'S19': '.5', 'S20': '1.5', 'S21': '6', 'S22': '3', 'S23': '3', 'S24': '3', 'S25': '3', 'S26': '.5', 'S27': '2',
        'S28': '2', 'S29': '.5'}
per = {}
for i, m in mins.items():
    k = re.match(r'S\d+', i).group(0)
    per[k] = per.get(k, 0) + m
check('per-row minutes (splits summed) equal the plan rows', per == {k: Fr(v) for k, v in PLAN.items()})
check('attempt minutes S07 = 6, S15 = 4, S21 = 6', mins['S07'] == 6 and mins['S15'] == 4 and mins['S21'] == 6)
check('note intro states 60 minutes and the section subtotals',
      all(s in note for s in ('Total 60 minutes', 'Setup 5', 'Differentiate the path 18', 'Interpret the approximation 12',
                              'Bound deletion-choice sensitivity 20', 'Synthesis 5')))
check('no \\epsilon in deck or note', '\\epsilon' not in deck and '\\epsilon' not in note)

# leaked check output / orphan entity fragments (review-r1 F11)
ART = re.compile(r'(?<!&)\b(?:ldquo|rdquo|lsquo|rsquo|ndash|mdash|middot|asymp|nbsp|rarr);|slide slide|FAILED|ALL PASS|Traceback|\[object')
check('no leaked check output or orphan entity fragments in deck or note', not ART.search(deck) and not ART.search(note))

if FAILS:
    raise SystemExit(f'{len(FAILS)} FAIL')
print('ALL PASS')
