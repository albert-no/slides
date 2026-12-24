#!/usr/bin/env python3
"""Checks for w14-problems.html and w14-problems-note.html (Problem Session 14).

Run from the repo root:  python3 -I courses/privacy/lectures/06-agent-privacy/checks/check-w14-problems.py

Exact arithmetic (Fraction) for every printed number; floats only for the
numerical spot checks of the u / sigma / rho algebra at a few points.
"""
import html
import math
import os
import re
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.join(HERE, '..', 'w14-problems.html')
NOTE = os.path.join(HERE, '..', 'w14-problems-note.html')
deck = open(DECK, encoding='utf-8').read()
note = open(NOTE, encoding='utf-8').read()

FAILS = []


def check(name, ok):
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        FAILS.append(name)


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(b))


def sig(u):
    return 1.0 / (1.0 + math.exp(-u))


def softplus(u):
    return math.log1p(math.exp(u))


# ---------------------------------------------------------------- S13 (E13)
p, q, beta = F(1, 10), F(2, 5), 1
e_u = (p / q) ** beta                      # e^u = (p/q)^beta, exact for beta = 1
s13 = e_u / (1 + e_u)                       # sigma(u) = e^u / (1 + e^u)
check('S13: e^u = p/q = 1/4 (so u = log 1/4 < 0)', e_u == F(1, 4) and math.log(e_u) < 0)
check('S13: sigma(u) = 1/5 = 0.2', s13 == F(1, 5))
check('S13: w = 2 sigma = 2/5 = 0.4', 2 * s13 == F(2, 5))
check('S13: also 1/(1+e^{-u}) = 1/5', 1 / (1 + 1 / e_u) == F(1, 5))
check('S13 numbers printed', all(t in deck for t in (r'\log\tfrac14\lt0', r'\frac15=0.2', r'\tfrac25=0.4')))

# ---------------------------------------------------------------- S22 (E13)
scores = (F(1), F(-1))
ga = sum(scores) / 2
wts = (F(3, 2), F(1, 2))
npo = sum(w * s for w, s in zip(wts, scores)) / 2
check('S22: unweighted (GA) average = 0', ga == 0)
check('S22: weighted average = 0.5', npo == F(1, 2))
check('S22: weights lie in (0,2)', all(0 < w < 2 for w in wts))
check('S22: |weighted| > |unweighted| (no norm ordering)', abs(npo) > abs(ga))
X = lambda v: 560 + 180 * v
check('S22 SVG geometry: X = 560 + 180 v (arrow tips, averages)',
      X(1) == 740 and X(-1) == 380 and X(F(3, 2)) == 830 and X(F(-1, 2)) == 470 and X(npo) == 650 and X(ga) == 560
      and all(t in deck for t in ('points="740,64', 'points="380,96', 'points="830,184', 'points="470,216',
                                   'points="560,68', 'points="650,188')))
check('S22 labels: weights 1.5 and 0.5, averages 0 and 0.5',
      all(t in deck for t in ('weights $1.5$ and $0.5$', 'average $0$', 'average $0.5$',
                               'Weighted average $0.5$, GA average $0$')))

# ---------------------------------------------------------------- S31 (E13)
G = 1  # coefficients on G
exact_coef = s13 / p                        # ||g|| = sigma ||grad p|| / p
env_coef = p ** (beta - 1) / q ** beta      # G p^{beta-1} / q^beta
check('S31: exact coefficient sigma/p = 2', exact_coef == 2)
check('S31: envelope coefficient = 2.5', env_coef == F(5, 2))
check('S31: exact <= envelope', exact_coef <= env_coef)
check('S31: full contribution 2g doubles to 4 and 5', 2 * exact_coef == 4 and 2 * env_coef == 5)
check('S31: dropped factor 1/(1+rho) = 0.8 explains the gap', exact_coef / env_coef == 1 / (1 + e_u) == F(4, 5))
check('S31 numbers printed', all(t in deck for t in ('2\\,\\|\\nabla p_\\theta\\|\\le2G', '=2.5\\,G', '$4G$ and $5G$')))

# ---------------------------------------------------------------- algebra at several points (E13)
pts = [(0.1, 0.4, 1.0), (0.03, 0.5, 2.0), (0.7, 0.2, 0.5), (1.0, 1.0, 3.0), (1e-4, 0.9, 1.5), (0.5, 0.05, 0.3)]
ok_rho = ok_sig = ok_le = ok_fd = ok_env = ok_w = True
for pp, qq, b in pts:
    u = b * math.log(pp / qq)
    rho = (pp / qq) ** b
    ok_rho &= close(math.exp(u), rho)
    ok_sig &= close(sig(u), rho / (1 + rho)) and 0 < sig(u) < 1
    ok_le &= sig(u) <= rho
    h = 1e-6
    ok_fd &= abs((softplus(u + h) - softplus(u - h)) / (2 * h) - sig(u)) < 1e-6
    ok_env &= sig(u) / pp <= pp ** (b - 1) / qq ** b * (1 + 1e-12)
    ok_w &= 0 < 2 * sig(u) < 2
check('e^u = (p/q)^beta at 6 points', ok_rho)
check('sigma(u) = rho/(1+rho) in (0,1) at 6 points', ok_sig)
check('sigma(u) <= rho at 6 points', ok_le)
check('finite difference of softplus = sigma at 6 points', ok_fd)
check('sigma/p <= p^(beta-1)/q^beta at 6 points', ok_env)
check('w = 2 sigma in (0,2) at 6 points', ok_w)

# gradient identity: p(theta) = sigmoid(a theta + c), fixed q; d/dtheta [(2/b) softplus(u)] = 2 sigma(u) (log p)'
ok_gi = ok_g = True
for a, c, qq, b, th in [(1.3, -0.4, 0.3, 1.0, 0.2), (-0.7, 1.1, 0.6, 2.5, -1.0), (2.0, -3.0, 0.05, 0.4, 0.5)]:
    P = lambda t: sig(a * t + c)
    Lf = lambda t: (2 / b) * softplus(b * math.log(P(t) / qq))
    h = 1e-6
    lhs = (Lf(th + h) - Lf(th - h)) / (2 * h)
    dlogp = a * (1 - P(th))
    u = b * math.log(P(th) / qq)
    ok_gi &= abs(lhs - 2 * sig(u) * dlogp) < 1e-6
    Gb = abs(a) / 4                         # |p'| = |a| p (1-p) <= |a|/4
    ok_g &= abs(sig(u) * dlogp) <= Gb * P(th) ** (b - 1) / qq ** b + 1e-12
check('finite-difference gradient = 2 sigma(u) (log p)\' (fixed reference)', ok_gi)
check('|g| <= G p^(beta-1)/q^beta with G = |a|/4 (sigmoid family)', ok_g)

# note-only counterexample (S35): p = sigmoid(theta): |p'| <= 1/4, (log p)' = 1-p -> 1
ths = [-5.0, -10.0, -20.0]
check('S35 note counterexample: |p\'| <= 1/4 and (log p)\' -> 1 as p -> 0',
      all(sig(t) * (1 - sig(t)) <= 0.25 for t in ths) and abs((1 - sig(-20.0)) - 1) < 1e-8)
s35 = deck.split('<!-- S35')[1].split('<!-- S36')[0]
check('S35 counterexample stays out of the deck', not re.search(r'sigmoid|1-p|\\theta\\to-\\infty', s35))

# ---------------------------------------------------------------- structure
IDRE = re.compile(r'<!-- (S\d+[a-z]?\d?) — ([^>]*?) -->')
dids = IDRE.findall(deck)
nids = IDRE.findall(note)
N = len(re.findall(r'<div (?:data-slide-id="[^"]*" )?class="slide[ "]', deck))
check(f'deck has {N} slides, one ID comment each', N == len(dids) == 36)
check('deck comment-ID sequence == note comment-ID sequence (IDs and titles)', dids == nids)
base = [int(re.match(r'S(\d+)', i).group(1)) for i, _ in dids]
check('IDs unique and in plan order (letter splits allowed)',
      len(set(i for i, _ in dids)) == len(dids) and base == sorted(base) and sorted(set(base)) == list(range(1, 37)))
check('note has one <article> per slide', len(re.findall(r'<article[ >]', note)) == N)
heads = re.findall(r'<h2>(\d+)\. (.*?)</h2>', note)
check('note page numbers run 1..N', [int(h) for h, _ in heads] == list(range(1, N + 1)))
check('note h2 titles == comment titles', [html.unescape(t) for _, t in heads] == [html.unescape(t) for _, t in nids])
SID = lambda t: re.findall(r'data-slide-id="([^"]+)"', t)
CID = lambda t: [i for i, _ in IDRE.findall(t)]
check('data-slide-id present on every slide and article, equal to the comment IDs, deck == note',
      len(SID(deck)) == N and SID(deck) == CID(deck) and SID(note) == CID(note) and SID(deck) == SID(note))
check(f'deck counter "1 / {N}"', f'1 / {N}' in deck)
check(f'note meta says "{N} slides"', f'{N} slides' in note)
check('no raw < inside $...$ math in deck or note',
      not any('<' in m for t in (deck, note) for m in re.findall(r'\$\$?([^$]+?)\$\$?', re.sub(r'<script.*?</script>', '', t, flags=re.S))))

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
check('elapsed ends at 60', bool(paces) and F(paces[-1][2]) == 60)
BUD = {'Setup and softplus': 20, 'Weighted gradient': 20, 'Probability-gradient bound': 15, 'Synthesis': 5}
check('section budgets = plan (20/20/15/5)', {k: F(v) for k, v in BUD.items()} == sums)
SECT = {'Setup and softplus': (1, 13), 'Weighted gradient': (14, 22), 'Probability-gradient bound': (23, 32), 'Synthesis': (33, 36)}
check('section membership by ID = plan (S01-S13, S14-S22, S23-S32, S33-S36)',
      all(SECT[sec][0] <= b <= SECT[sec][1] for b, (sec, _, _) in zip(base, paces)))

PLAN = {'S01': '.5', 'S02': '.5', 'S03': '.5', 'S04': '1', 'S05': '1.5', 'S06': '2', 'S07': '1', 'S08': '4',
        'S09': '1.5', 'S10': '2', 'S11': '2', 'S12': '1', 'S13': '2.5',
        'S14': '.5', 'S15': '1.5', 'S16': '4', 'S17': '2.5', 'S18': '2', 'S19': '2.5', 'S20': '2', 'S21': '2', 'S22': '3',
        'S23': '.5', 'S24': '1', 'S25': '1', 'S26': '3', 'S27': '1.5', 'S28': '1.5', 'S29': '1.5', 'S30': '1.5',
        'S31': '2', 'S32': '1.5',
        'S33': '.5', 'S34': '2.5', 'S35': '1.5', 'S36': '.5'}
got = {}
for (sid, _), (_, m, _) in zip(nids, paces):
    b = re.match(r'S\d+', sid).group(0)
    got[b] = got.get(b, F(0)) + F(m)
check('per-row minutes = plan', got == {k: F(v) for k, v in PLAN.items()})
check('plan rows sum to 60', sum(F(v) for v in PLAN.values()) == 60)
check('attempt pages: S08 = 4, S16 = 4, S26 = 3 min', got.get('S08') == 4 and got.get('S16') == 4 and got.get('S26') == 3)
check('attempt task lines on slides: 4 / 4 / 3 min',
      all(f'<strong>Task ({m} min):</strong>' in deck.split(f'<!-- {s}')[1].split('<!-- S')[0]
          for s, m in (('S08', 4), ('S16', 4), ('S26', 3))))
check('note meta timing 20/20/15/5 and attempts 4/4/3',
      all(t in note for t in ('Setup and softplus 20', 'Weighted gradient 20', 'Probability-gradient bound 15',
                               'Synthesis 5', 'slide 8 (4 min)', 'slide 16 (4 min)', 'slide 26 (3 min)')))
check('contents note: 20 / 20 / 15 / 5 minutes',
      all(t in note for t in ('Section 1 takes 20 minutes', 'section 2 takes 20 minutes',
                               'section 3 takes 15 minutes', 'synthesis takes 5 minutes')))

# formulas agree with E13
for name, t in (('u definition', r'u=\beta\log(p_\theta/p_{\mathrm{ref}})'),
                ('ratio = e^u', r'\Big(\frac{p_\theta}{p_{\mathrm{ref}}}\Big)^{\beta}&=\exp'),
                ('grad u', r'\nabla u=\beta\,\nabla\log p_\theta'),
                ('gradient identity', r'\nabla L_{\mathrm{NPO}}=2\,\mathbb E_{\mathcal F}\big[\sigma(u)\,\nabla\log p_\theta\big]'),
                ('pointwise envelope', r'\le2\,\mathbb E_{\mathcal F}\big[\|\nabla\log p_\theta\|\big]'),
                ('g definition', r'g:=\sigma(u)\,\nabla\log p_\theta'),
                ('half contribution', r'=2\,\sigma(u)\,\nabla\log p_\theta=2g'),
                ('sigma = rho/(1+rho)', r'\frac{\rho}{1+\rho}'),
                ('part (c) bound', r'\frac{G\,p_\theta^{\,\beta-1}}{p_{\mathrm{ref}}^{\,\beta}}')):
    check(f'E13 formula on slides: {name}', t in deck)
check('no "uniform bound" claim on the slides', 'uniform bound' not in deck.replace('uniform bound on', ''))
check('original title quoted only in the note',
      "Why NPO's Gradient Stays Bounded" not in deck and "Why NPO's Gradient Stays Bounded" in note)

ART = re.compile(r'(?<!&)\b(?:ldquo|rdquo|lsquo|rsquo|ndash|mdash|middot|asymp|nbsp|rarr);|slide slide|FAILED|ALL PASS|Traceback|\[object')
check('no leaked check output or orphan entity fragments in deck or note', not ART.search(deck) and not ART.search(note))

if FAILS:
    raise SystemExit('FAILED: ' + ', '.join(FAILS))
print('ALL PASS')
