"""Checks for w11-problems.html (Problem Session 11, HW4 Q3(a)-(c)).

Run from the repo root:
    python3 -I courses/privacy/lectures/04-llm-privacy/checks/check-w11-problems.py
    python3 -I courses/privacy/lectures/04-llm-privacy/checks/check-w11-problems.py --emit   # print SVG paths

What this verifies (derivation validation, not empirical replication):
  * the toy laws F1 = 2t - t^2, F0 = t^2 on [0, 1] (B = 1): valid CDFs with continuous densities,
    moments R_train = 1/3, R_pop = 2/3, gap Delta = 1/3, h = 2t(1 - t), max 1/2 at tau = 1/2,
    computed with exact polynomial arithmetic over Fractions (symbolic for polynomials);
  * the layer-cake identity E[X] = int_0^B (1 - F) symbolically for the toy and the crossing pair,
    and numerically (midpoint rule) for non-polynomial densities, including both orders of the
    triangle double integral;
  * Delta / B <= max h for every example pair, h endpoints h(0) = h(B) = 0;
  * the illustrative crossing pair (S08b, S28a) and the staircase (S05b);
  * every plotted coordinate in the deck SVGs against these formulas;
  * deck/note comment-ID sequences, data-slide-id equality, 1 / N, pace lines and section budgets.
It does not inspect the rendered pages; render checks are visual and separate.
"""
import math
import os
import re
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.join(HERE, '..', 'w11-problems.html')
NOTE = os.path.join(HERE, '..', 'w11-problems-note.html')
FAILS = []
EMIT = '--emit' in sys.argv


def check(name, ok):
    if EMIT:
        return
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        FAILS.append(name)


# ---------- exact polynomial helpers (coefficient lists, lowest degree first) ----------
def padd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def pscale(c, p):
    return [c * a for a in p]


def pmul(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def pder(p):
    return [i * p[i] for i in range(1, len(p))] or [Fr(0)]


def pint(p, lo, hi):
    return sum(Fr(a) / (i + 1) * (Fr(hi) ** (i + 1) - Fr(lo) ** (i + 1)) for i, a in enumerate(p))


def pev(p, t):
    return sum(a * t ** i for i, a in enumerate(p))


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


T = [Fr(0), Fr(1)]           # the polynomial t
ONE = [Fr(1)]

# ---------- toy laws (E17) ----------
F1 = [Fr(0), Fr(2), Fr(-1)]   # 2t - t^2
F0 = [Fr(0), Fr(0), Fr(1)]    # t^2
f1, f0 = pder(F1), pder(F0)
B = Fr(1)
check('toy: f1 = 2(1 - t), f0 = 2t', trim(f1) == [2, -2] and trim(f0) == [0, 2])
check('toy: F1(0) = F0(0) = 0 and F1(1) = F0(1) = 1 (endpoints)',
      pev(F1, 0) == 0 and pev(F0, 0) == 0 and pev(F1, 1) == 1 and pev(F0, 1) == 1)
# densities are linear: nonnegative on [0,1] iff nonnegative at both endpoints
check('toy: densities nonnegative on [0, 1] (linear, endpoint values 2,0 and 0,2)',
      all(pev(f, e) >= 0 for f in (f1, f0) for e in (0, 1)))
check('toy: densities integrate to 1', pint(f1, 0, 1) == 1 and pint(f0, 0, 1) == 1)
Rtrain = pint(pmul(T, f1), 0, 1)
Rpop = pint(pmul(T, f0), 0, 1)
check('toy: R_train = E[l | IN] = 1/3', Rtrain == Fr(1, 3))
check('toy: R_pop = E[l | OUT] = 2/3', Rpop == Fr(2, 3))
Delta = Rpop - Rtrain
check('toy: Delta = 1/3 >= 0', Delta == Fr(1, 3))
check('toy: second moments E[l^2|IN] = 1/6, E[l^2|OUT] = 1/2',
      pint(pmul(pmul(T, T), f1), 0, 1) == Fr(1, 6) and pint(pmul(pmul(T, T), f0), 0, 1) == Fr(1, 2))
# layer-cake, symbolically (exact polynomial integrals)
check('toy layer cake IN: int_0^1 (1 - F1) = (1 - t)^2 integral = 1/3 = R_train',
      pint(padd(ONE, pscale(-1, F1)), 0, 1) == Rtrain)
check('toy layer cake OUT: int_0^1 (1 - F0) = 2/3 = R_pop', pint(padd(ONE, pscale(-1, F0)), 0, 1) == Rpop)
h = trim(padd(F1, pscale(-1, F0)))
check('toy: h = F1 - F0 = 2t - 2t^2 = 2t(1 - t)', h == [0, 2, -2])
check('toy: int_0^1 h = Delta (signed area)', pint(h, 0, 1) == Delta)
check('toy: h(0) = h(1) = 0', pev(h, 0) == 0 and pev(h, 1) == 0)
check('toy: h\'(1/2) = 0 and h concave (leading coeff < 0), so max at tau = 1/2',
      pev(pder(h), Fr(1, 2)) == 0 and h[2] < 0)
check('toy: max h = h(1/2) = 1/2', pev(h, Fr(1, 2)) == Fr(1, 2))
check('toy: Delta / B = 1/3 <= max h = 1/2', Delta / B == Fr(1, 3) and Delta / B <= Fr(1, 2))
check('toy: J at tau = 1/2: TPR F1 = 3/4, FPR F0 = 1/4',
      pev(F1, Fr(1, 2)) == Fr(3, 4) and pev(F0, Fr(1, 2)) == Fr(1, 4))
check('toy: average height of h = Delta / B = 1/3', pint(h, 0, 1) / B == Fr(1, 3))

# ---------- illustrative crossing pair (S08b, S28a) ----------
S = [Fr(0), Fr(0), Fr(3), Fr(-2)]                     # 3t^2 - 2t^3
G1 = padd(pscale(Fr(9, 10), S), pscale(Fr(1, 10), F1))  # 0.9 S + 0.1 (2t - t^2)
G0 = [Fr(0), Fr(1)]                                   # t
g1 = pder(G1)
check('crossing: G1(0) = 0, G1(1) = 1, G0(0) = 0, G0(1) = 1',
      pev(G1, 0) == 0 and pev(G1, 1) == 1 and pev(G0, 0) == 0 and pev(G0, 1) == 1)
# g1 = 0.9*6t(1-t) + 0.1*2(1-t): both terms >= 0 on [0,1]
check('crossing: g1 = 0.9*6t(1-t) + 0.1*2(1-t) exactly (each term >= 0 on [0,1])',
      trim(g1) == trim(padd(pscale(Fr(54, 10), pmul(T, [Fr(1), Fr(-1)])), pscale(Fr(2, 10), [Fr(1), Fr(-1)]))))
hc = trim(padd(G1, pscale(-1, G0)))
check('crossing: h = t(1 - t)(1.8t - 0.8)',
      hc == trim(pmul(pmul(T, [Fr(1), Fr(-1)]), [Fr(-8, 10), Fr(18, 10)])))
Dc = pint(hc, 0, 1)
check('crossing: Delta = int h = 1/60', Dc == Fr(1, 60))
check('crossing: layer cake both laws (symbolic): int(1-G) = int t g',
      pint(padd(ONE, pscale(-1, G1)), 0, 1) == pint(pmul(T, g1), 0, 1)
      and pint(padd(ONE, pscale(-1, G0)), 0, 1) == pint(pmul(T, pder(G0)), 0, 1))
check('crossing: h(0.2) = -0.0704 (J negative there)', pev(hc, Fr(1, 5)) == Fr(-704, 10000))
check('crossing: h(0.75) = 0.103125', pev(hc, Fr(3, 4)) == Fr(103125, 1000000))
check('crossing: h changes sign at t = 4/9', pev(hc, Fr(4, 9)) == 0)
# critical points of h: h' = -5.4 t^2 + 5.2 t - 0.8
hcd = [float(a) for a in pder(hc)]
a2, a1, a0 = hcd[2], hcd[1], hcd[0]
disc = a1 * a1 - 4 * a2 * a0
roots = sorted([(-a1 + s * math.sqrt(disc)) / (2 * a2) for s in (1, -1)])
hcf = lambda t: float(pev(hc, Fr(t)))
hmax_c = max(hcf(r) for r in roots + [0.0, 1.0])
hmin_c = min(hcf(r) for r in roots + [0.0, 1.0])
check('crossing: max h ~ 0.104 at tau ~ 0.77', abs(hmax_c - 0.104) < 5e-4 and abs(roots[1] - 0.77) < 5e-3)
check('crossing: min h ~ -0.0705 at tau ~ 0.19', abs(hmin_c + 0.0705) < 5e-4 and abs(roots[0] - 0.19) < 5e-3)
check('crossing: Delta / B = 1/60 ~ 0.017 <= max h', abs(float(Dc) - 0.0167) < 1e-4 and float(Dc) <= hmax_c)

# ---------- numerical layer cake and Delta/B <= max h on non-polynomial laws ----------
M = 20000


def integ(fn, lo, hi):
    H = (hi - lo) / M
    return sum(fn(lo + (k + 0.5) * H) for k in range(M)) * H


def truncexp(lam, Bb):
    Z = 1 - math.exp(-lam * Bb)
    return (lambda x: lam * math.exp(-lam * x) / Z, lambda x: (1 - math.exp(-lam * x)) / Z)


def scaledbeta25(Bb):  # Beta(2,5) on [0, Bb]: density 30 u (1-u)^4 / Bb
    pdf = lambda x: 30 * (x / Bb) * (1 - x / Bb) ** 4 / Bb
    cdf = lambda x: 1 - (1 - x / Bb) ** 5 * (1 + 5 * (x / Bb)) if 0 <= x <= Bb else (0 if x < 0 else 1)
    return pdf, cdf


for name, (pdf, cdf, Bb) in {
    'truncated Exp(1.5) on [0,2]': (*truncexp(1.5, 2.0), 2.0),
    'Beta(2,5) scaled to [0,3]': (*scaledbeta25(3.0), 3.0),
    'uniform on [0,1]': (lambda x: 1.0, lambda x: x, 1.0),
}.items():
    EX = integ(lambda x: x * pdf(x), 0, Bb)
    tail = integ(lambda t: 1 - cdf(t), 0, Bb)
    check(f'numeric layer cake, {name}: E[X] = int_0^B (1 - F)', abs(EX - tail) < 1e-6)
    # triangle {0 <= t <= x <= B}: dx-outer vs dt-outer orders
    K = 400
    Hx = Bb / K
    xs = [(k + 0.5) * Hx for k in range(K)]
    outer_x = sum(x * pdf(x) for x in xs) * Hx                      # int_0^B (int_0^x 1 dt) f(x) dx
    Kc = 80
    Hc = Bb / Kc
    outer_t = sum(integ(pdf, (j + 0.5) * Hc, Bb) for j in range(Kc)) * Hc  # int_0^B (int_t^B f dx) dt, midpoint rule
    check(f'numeric triangle swap, {name}: both orders agree', abs(outer_x - outer_t) < 2e-3)

pairs = {
    'toy': (lambda t: 2 * t - t * t, lambda t: t * t, 1.0),
    'crossing': (lambda t: float(pev(G1, Fr(t))), lambda t: t, 1.0),
    'Exp(0.5) vs Exp(2) truncated to [0,2]': (truncexp(2.0, 2.0)[1], truncexp(0.5, 2.0)[1], 2.0),
}
for name, (A1, A0, Bb) in pairs.items():
    D = integ(lambda t: A1(t) - A0(t), 0, Bb)
    grid = [Bb * k / 4000 for k in range(4001)]
    hm = max(A1(t) - A0(t) for t in grid)
    check(f'Delta/B <= max h, {name}', D / Bb <= hm + 1e-9)
    check(f'endpoints h(0) = h(B) = 0, {name}', abs(A1(0) - A0(0)) < 1e-12 and abs(A1(Bb) - A0(Bb)) < 1e-12)
# a pair with Delta >= 0 where h is negative somewhere: the bound still holds
check('crossing pair has negative h somewhere and Delta >= 0', hmin_c < 0 and Dc >= 0)

# ---------- staircase (S05b): fixed D, n = 4 illustrative member losses ----------
LOSSES = [0.15, 0.35, 0.5, 0.8]
emp = lambda t: sum(1 for l in LOSSES if l <= t) / len(LOSSES)
check('staircase: jumps of 1/4 at each training loss (no density)',
      all(abs(emp(l) - emp(l - 1e-9) - 0.25) < 1e-12 for l in LOSSES))
check('staircase: R_train for this fixed D = mean of losses = 0.45', abs(sum(LOSSES) / 4 - 0.45) < 1e-12)

# ---------- figure geometry ----------
X = lambda t: 140 + 700 * t          # CDF and h plots: t in [0, 1]
Y = lambda v: 300 - 270 * v          # CDF value in [0, 1]
YH = lambda v: 300 - 450 * v         # h value in [0, 0.6]
TS = [k / 40 for k in range(41)]


def path(fn, yf=Y, ts=TS):
    return 'M' + ' L'.join(f'{X(t):.1f},{yf(fn(t)):.1f}' for t in ts)


toyF1 = lambda t: 2 * t - t * t
toyF0 = lambda t: t * t
toyh = lambda t: 2 * t * (1 - t)
crG1 = lambda t: 0.9 * (3 * t * t - 2 * t ** 3) + 0.1 * (2 * t - t * t)
crG0 = lambda t: t
P = {
    'S26 F1': path(toyF1), 'S26 F0': path(toyF0),
    'S27 h': path(toyh, YH),
    'S27 area': path(toyh, YH) + f' L{X(1):.1f},{YH(0):.1f} L{X(0):.1f},{YH(0):.1f} Z',
    'S08b G1': path(crG1), 'S08b G0': path(crG0),
}
stairs = []
pts = [0.0] + LOSSES + [1.0]
for i in range(len(pts) - 1):
    v = emp(pts[i])
    stairs.append(f'x1="{X(pts[i]):.1f}" y1="{Y(v):.1f}" x2="{X(pts[i+1]):.1f}" y2="{Y(v):.1f}"')
P['S05b stairs'] = stairs
jumps = [f'x1="{X(l):.1f}" y1="{Y(emp(l) - 0.25):.1f}" x2="{X(l):.1f}" y2="{Y(emp(l)):.1f}"' for l in LOSSES]
P['S05b jumps'] = jumps
dots = [f'cx="{X(l):.1f}" cy="{Y(emp(l)):.1f}"' for l in LOSSES]
P['S05b dots'] = dots
# gap markers on S08b and S27
gap = lambda t: f'x1="{X(t):.1f}" y1="{Y(crG0(t)):.1f}" x2="{X(t):.1f}" y2="{Y(crG1(t)):.1f}"'
P['S08b gaps'] = [gap(0.2), gap(0.75)]
P['S27 avg'] = f'x1="{X(0):.1f}" y1="{YH(1/3):.1f}" x2="{X(1):.1f}" y2="{YH(1/3):.1f}"'
P['S27 max'] = f'x1="{X(0.5):.1f}" y1="{YH(0):.1f}" x2="{X(0.5):.1f}" y2="{YH(0.5):.1f}"'
P['S26 gap'] = f'x1="{X(0.5):.1f}" y1="{Y(toyF0(0.5)):.1f}" x2="{X(0.5):.1f}" y2="{Y(toyF1(0.5)):.1f}"'
# triangle diagram S11: x horizontal, t vertical, both in [0, B]
TX = lambda u: 400 + 280 * u
TY = lambda u: 310 - 280 * u
P['S11 tri'] = f'points="{TX(0):g},{TY(0):g} {TX(1):g},{TY(0):g} {TX(1):g},{TY(1):g}"'
P['S11 vstrip'] = f'x1="{TX(0.6):g}" y1="{TY(0):g}" x2="{TX(0.6):g}" y2="{TY(0.6):g}"'
P['S11 hstrip'] = f'x1="{TX(0.3):g}" y1="{TY(0.3):g}" x2="{TX(1):g}" y2="{TY(0.3):g}"'

if EMIT:
    for k, v in P.items():
        print(k, '::', v)
    sys.exit(0)

deck = open(DECK, encoding='utf-8').read()
note = open(NOTE, encoding='utf-8').read()
for k, v in P.items():
    vs = v if isinstance(v, list) else [v]
    if k.endswith(('F1', 'F0', ' h', 'G1', 'G0', 'area')):
        ok = all(f'd="{s}"' in deck for s in vs)
    else:
        ok = all(s in deck for s in vs)
    check(f'figure {k}: plotted coordinates match the formula', ok)
# sampled path points equal the closed forms at every vertex (independent re-parse of the deck path)
for key, fn, yf, tag in [('S26 F1', toyF1, Y, 'w11p-F1'), ('S26 F0', toyF0, Y, 'w11p-F0'),
                         ('S27 h', toyh, YH, 'w11p-h'), ('S08b G1', crG1, Y, 'w11p-G1'), ('S08b G0', crG0, Y, 'w11p-G0')]:
    m = re.search(r'id="' + tag + r'" d="M([^"]+)"', deck)
    ok = bool(m)
    if m:
        for pt in m.group(1).split(' L'):
            px, py = map(float, pt.split(','))
            t = (px - 140) / 700
            ok &= -1e-9 <= t <= 1 + 1e-9 and abs(py - yf(fn(t))) < 0.06
    check(f'figure {key}: every vertex lies on its curve (re-parsed)', ok)
check('ticks at t = 0, .25, .5, .75, 1 on X', all(f'x1="{X(t):g}" y1="300" x2="{X(t):g}" y2="308"' in deck for t in (0, 0.25, 0.5, 0.75, 1)))

# ---------- numbers quoted on the slides/notes ----------
for s in ['R_{\\mathrm{train}}=1/3', 'R_{\\mathrm{pop}}=2/3', '\\Delta=1/3', 'h(t)=2t(1-t)', '\\tau=0.5', '1/60', '0.104', '0.0704', '0.103']:
    check(f'quoted in deck: {s}', s in deck)
for s in ['1/3', '2/3', '1/60', '0.104', 'B\\,h(\\tau^\\star)']:
    check(f'quoted in note: {s}', s in note)

# ---------- structure ----------
IDRE = re.compile(r'<!-- (S\d+[a-z]?\d?) — ')
dids = IDRE.findall(deck)
nids = IDRE.findall(note)
N = len(dids)
check(f'deck comment-ID sequence == note comment-ID sequence ({N})', dids == nids and N > 0)
check('one slide per deck ID comment', len(re.findall(r'<div class="slide[ "]', deck)) == N)
check('one article per note ID comment', len(re.findall(r'<article[ >]', note)) == N)
check('data-slide-id sequence == comment IDs in deck and note', (lambda I, C: I(deck) == C(deck) and I(note) == C(note) and I(deck) == I(note) and len(I(deck)) > 0)(lambda t: re.findall(r'data-slide-id="([^"]+)"', t), lambda t: re.findall(r'<!-- (S\d+[a-z0-9]*) — ', t)))
base = [re.match(r'S(\d+)', i).group(1) for i in dids]
check('plan IDs S01..S30 all present, in order', sorted(set(base), key=int) == [f'{k:02d}' for k in range(1, 31)]
      and base == sorted(base, key=int))
check(f'slide total 1 / {N}', f'1 / {N}' in deck)
check(f'note meta states {N} slides', f'{N} slides' in note)
PACE = re.compile(r'<p class="pace">([^&]*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>')
paces = PACE.findall(note)
check('one pace line per article', len(paces) == N)
run, ok = 0.0, True
for _, m, e in paces:
    run += float(m)
    ok &= abs(run - float(e)) < 1e-9
check('elapsed is the running sum of minutes', ok)
check('note elapsed ends at 60', abs(float(paces[-1][2]) - 60) < 1e-9)
sums = {}
for s, m, _ in paces:
    sums[s] = sums.get(s, 0) + float(m)
check('section sums match plan (15/25/20)',
      sums == {'Bounded-loss experiment': 15, 'Layer-cake identity': 25, 'Leakage lower bound': 20})
mins = {i: float(p[1]) for i, p in zip(nids, paces)}
PLAN = {'S01': .5, 'S02': .5, 'S03': .5, 'S04': 3, 'S05': 3, 'S06': 2, 'S07': 3, 'S08': 2.5, 'S09': .5, 'S10': 2,
        'S11': 2, 'S12': 4, 'S13': 1, 'S14': 2.5, 'S15': 2.5, 'S16': 2.5, 'S17': 2.5, 'S18': 2, 'S19': 2, 'S20': 1.5,
        'S21': .5, 'S22': 2, 'S23': 3, 'S24': 2, 'S25': 3, 'S26': 2, 'S27': 2.5, 'S28': 2, 'S29': 2.5, 'S30': .5}
per = {}
for i, m in mins.items():
    k = re.match(r'S\d+', i).group(0)
    per[k] = per.get(k, 0) + m
check('per-row minutes (splits summed) equal the plan rows', all(abs(per.get(k, -1) - v) < 1e-9 for k, v in PLAN.items()))
check('attempt minutes S07 = 3, S12 = 4, S23 = 3', mins['S07'] == 3 and mins['S12'] == 4 and mins['S23'] == 3)
check('no \\epsilon in deck or note', '\\epsilon' not in deck and '\\epsilon' not in note)

if FAILS:
    raise SystemExit(f'{len(FAILS)} FAIL')
print('ALL PASS')
