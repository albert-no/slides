#!/usr/bin/env python3
"""Checks for w13-problems.html and w13-problems-note.html (Problem Session 13).

Run from the repo root:  python3 -I courses/privacy/lectures/05-data-removal/checks/check-w13-problems.py
  --emit   print the SVG path data and point markers for the S13 density and the S23 curves.

Exact expressions are evaluated first (Fraction for every rational quantity); floats appear
only for c_delta = sqrt(2 ln(1.25/delta)) and the plotted coordinates.
"""
import math
import os
import re
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.join(HERE, '..', 'w13-problems.html')
NOTE = os.path.join(HERE, '..', 'w13-problems-note.html')

FAILS = []


def check(name, ok):
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        FAILS.append(name)


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(b))


# ---------------------------------------------------------------- numbers (E08)
EPS = F(1, 2)
DELTA = F(1, 100000)
K = F(1)
KDP = F(1)
# 1.25/delta exactly
RATIO = F(5, 4) / DELTA
LN = math.log(RATIO)
C = math.sqrt(2 * LN)


def sig_u(n):          # K c / (n^2 eps): rational factor times c
    return (K / (n * n * EPS)), C


def sig_dp(n):         # K_DP c / (n eps)
    return (KDP / (n * EPS)), C


def val(pair):
    q, c = pair
    return float(q) * c


# ---------------------------------------------------------------- S13 geometry
def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


S13_U = -0.5


def s13_points():
    pts = []
    for i in range(0, 29):                      # x = -3.5 .. 3.5 step 0.25
        x = -3.5 + 0.25 * i
        X = 120 + 120 * (x + 3.5)
        Y = 260 - 500 * phi(x - S13_U)
        pts.append((X, Y))
    return pts


# ---------------------------------------------------------------- S23 geometry
def X23(n):
    return 220 + 300 * math.log2(n / 10)


def Y23(s):
    return 50 + 120 * (-math.log10(s))


def s23_curve(fn):
    pts = []
    for k in range(13):
        n = 10 * 2 ** (k / 6)
        pts.append((X23(n), Y23(fn(n))))
    return pts


def fu(n):
    return float(K) * C / (n * n * float(EPS))


def fdp(n):
    return float(KDP) * C / (n * float(EPS))


def path(pts):
    return 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)


def markers(fn):
    out = []
    for n in (10, 20, 40):
        out.append('<circle cx="%.1f" cy="%.1f" r="9"/>' % (X23(n), Y23(fn(n))))
    return ''.join(out)


if '--emit' in sys.argv:
    print('S13 gp-dens:', path(s13_points()))
    print('S23 gp-U:', path(s23_curve(fu)))
    print('S23 gp-DP:', path(s23_curve(fdp)))
    print('S23 gp-ptsU:', markers(fu))
    print('S23 gp-ptsDP:', markers(fdp))
    raise SystemExit(0)

deck = open(DECK, encoding='utf-8').read()
note = open(NOTE, encoding='utf-8').read()

# ---- exact-first numbers
check('ln(1.25/delta) = ln 125000 exactly', RATIO == 125000)
check('c_delta = 4.8448052626...', close(C, 4.844805262605389, 1e-12))
exp_u = {10: F(1, 50), 20: F(1, 200), 40: F(1, 800)}
exp_dp = {10: F(1, 5), 20: F(1, 10), 40: F(1, 20)}
for n in (10, 20, 40):
    check(f'sigma_U({n}) = c/{1/exp_u[n]} exactly', sig_u(n)[0] == exp_u[n])
    check(f'sigma_DP({n}) = c/{1/exp_dp[n]} exactly', sig_dp(n)[0] == exp_dp[n])
    check(f'ratio sigma_U/sigma_DP at n={n} = K/(K_DP n) = 1/{n}',
          sig_u(n)[0] / sig_dp(n)[0] == K / (KDP * n))
for n, ref in ((10, .0968961053), (20, .0242240263), (40, .00605600658)):
    check(f'sigma_U({n}) ~ {ref}', close(val(sig_u(n)), ref, 1e-8))
for n, ref in ((10, .9689610525), (20, .4844805263), (40, .2422402631)):
    check(f'sigma_DP({n}) ~ {ref}', close(val(sig_dp(n)), ref, 1e-8))
check('doubling n divides sigma_U by 4 exactly', sig_u(20)[0] / sig_u(40)[0] == 4)
check('doubling n divides sigma_DP by 2 exactly', sig_dp(20)[0] / sig_dp(40)[0] == 2)
# illustrative threshold on S21: K = 100 K_DP -> sigma_U >= sigma_DP iff n <= 100
check('K=100K_DP: sigma_U >= sigma_DP exactly for n <= 100',
      all((F(100) / (n * n)) >= (F(1) / n) for n in range(2, 101))
      and all((F(100) / (n * n)) < (F(1) / n) for n in range(101, 400)))

# ---- printed digits on slides
check('S22 prints 4.844805', '4.844805' in deck and ('%.6f' % C) == '4.844805')
check('S22 prints 0.024224', '0.024224' in deck and ('%.6f' % val(sig_u(20))) == '0.024224')
check('S22 prints 0.484481', '0.484481' in deck and ('%.6f' % val(sig_dp(20))) == '0.484481')
check('S23 labels 0.0242 and 0.484', '$0.0242$' in deck and '$0.484$' in deck
      and ('%.4f' % val(sig_u(20))) == '0.0242' and ('%.3f' % val(sig_dp(20))) == '0.484')

# ---- plotted coordinates
def parse_path(d):
    return [tuple(map(float, m)) for m in re.findall(r'([\d.]+),([\d.]+)', d)]


def path_of(pid):
    m = re.search(r'<path id="%s" d="([^"]*)"' % pid, deck)
    return parse_path(m.group(1)) if m else []


def same(a, b):
    return len(a) == len(b) and all(abs(p[0] - q[0]) <= 0.06 and abs(p[1] - q[1]) <= 0.06 for p, q in zip(a, b))


check('S13 density path = 500 phi(x+0.5) on the stated grid', same(path_of('gp-dens'), s13_points()))
check('S13 spike at r = 1.5 -> X = 720', 'x1="720" y1="260" x2="720" y2="40"' in deck)
check('S23 sigma_U curve generated from K c/(n^2 eps)', same(path_of('gp-U'), s23_curve(fu)))
check('S23 sigma_DP curve generated from K_DP c/(n eps)', same(path_of('gp-DP'), s23_curve(fdp)))
for gid, fn in (('gp-ptsU', fu), ('gp-ptsDP', fdp)):
    m = re.search(r'<g id="%s"[^>]*>(.*?)</g>' % gid, deck, re.S)
    pts = [tuple(map(float, t)) for t in re.findall(r'cx="([\d.]+)" cy="([\d.]+)"', m.group(1))] if m else []
    exp = [(X23(n), Y23(fn(n))) for n in (10, 20, 40)]
    check(f'S23 markers {gid} at n = 10, 20, 40', same(pts, exp))
check('S23 tick positions: n=10,20,40 at x=220,520,820',
      [round(X23(n)) for n in (10, 20, 40)] == [220, 520, 820]
      and all(f'<text x="{x}" y="378">{n}</text>' in deck for x, n in ((220, 10), (520, 20), (820, 40))))
check('S23 tick positions: sigma=1,0.1,0.01 at y=50,170,290',
      [round(Y23(s)) for s in (1, .1, .01)] == [50, 170, 290])
check('S23 slope ratio = 2 (log-log)',
      close((Y23(fu(40)) - Y23(fu(10))) / (Y23(fdp(40)) - Y23(fdp(10))), 2.0))

# ---- structure
IDRE = re.compile(r'<!-- (S\d+[a-z]?\d?) — ([^>]*?) -->')
dids = IDRE.findall(deck)
nids = IDRE.findall(note)
N = len(re.findall(r'<div class="slide[ "]', deck))
check(f'deck has {N} slides, one ID comment each', N == len(dids) == 28)
check('deck comment-ID sequence == note comment-ID sequence (IDs and titles)', dids == nids)
check('note has one <article> per slide', len(re.findall(r'<article[ >]', note)) == N)
check('data-slide-id sequence == comment IDs in deck and note', (lambda I, C: I(deck) == C(deck) and I(note) == C(note) and I(deck) == I(note) and len(I(deck)) > 0)(lambda t: re.findall(r'data-slide-id="([^"]+)"', t), lambda t: re.findall(r'<!-- (S\d+[a-z0-9]*) — ', t)))
check('no \\epsilon anywhere', '\\epsilon' not in deck and '\\epsilon' not in note)
check(f'deck counter "1 / {N}"', f'1 / {N}' in deck)
check(f'note meta says "{N} slides"', f'{N} slides' in note)
heads = re.findall(r'<h2>(\d+)\. ', note)
check('note page numbers run 1..N', [int(h) for h in heads] == list(range(1, N + 1)))

PACE = re.compile(r'<p class="pace">([^&]*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>')
paces = PACE.findall(note)
check('one pace line per article', len(paces) == N)
run, ok = F(0), True
sums = {}
for sec, m, el in paces:
    run += F(m)
    ok &= (run == F(el))
    sums[sec] = sums.get(sec, F(0)) + F(m)
check('elapsed is the running sum', ok)
check('elapsed ends at 60', paces and F(paces[-1][2]) == 60)
BUD = {'Setup': 8, 'Compare two noisy releases': 26, 'Read the scaling': 20, 'Synthesis': 6}
check('section budgets = plan (8/26/20/6)', {k: F(v) for k, v in BUD.items()} == sums)

PLAN = {'S01': '.5', 'S02': '.5', 'S03': '1', 'S04': '3', 'S05': '3', 'S06': '.5', 'S07': '1.5',
        'S08': '7', 'S09': '3', 'S10': '2', 'S11': '2', 'S12': '3', 'S13': '2', 'S14': '2',
        'S15': '2', 'S16': '1', 'S17': '.5', 'S18': '1.5', 'S19': '6', 'S20': '3', 'S21': '3',
        'S22': '2', 'S23': '2', 'S24': '2', 'S25': '.5', 'S26': '2', 'S27': '3', 'S28': '.5'}
got = {}
for (sid, _), (_, m, _) in zip(nids, paces):
    base = re.match(r'S\d+', sid).group(0)
    got[base] = got.get(base, F(0)) + F(m)
check('per-row minutes = plan', got == {k: F(v) for k, v in PLAN.items()})
check('attempt pages S08 = 7 min, S19 = 6 min', got.get('S08') == 7 and got.get('S19') == 6)
check('ranges stated as 0<eps<1, 0<delta<=1/2 on the recall slide',
      '0\\lt\\varepsilon\\lt1' in deck and '0\\lt\\delta\\le\\tfrac12' in deck)

# leaked check output / orphan entity fragments (review-r1 F11)
ART = re.compile(r'(?<!&)\b(?:ldquo|rdquo|lsquo|rsquo|ndash|mdash|middot|asymp|nbsp|rarr);|slide slide|FAILED|ALL PASS|Traceback|\[object')
check('no leaked check output or orphan entity fragments in deck or note', not ART.search(deck) and not ART.search(note))

if FAILS:
    raise SystemExit('FAILED: ' + ', '.join(FAILS))
print('ALL PASS')
