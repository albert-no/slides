"""Checks for w08-problems.html (Problem Session 8, HW4 Q1(b)-(c)).

Run from the repo root:  python3 -I courses/privacy/lectures/03-membership-inference/checks/check-w08-problems.py
Verifies the illustrative Gaussian numbers, the likelihood-ratio formula, the sign
products I(t) >= 0 and the integral identity for sample competitor tests, the
plotted figure geometry, and the deck/note ID, timing and section structure.
"""
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.join(HERE, '..', 'w08-problems.html')
NOTE = os.path.join(HERE, '..', 'w08-problems-note.html')
FAILS = []


def check(name, ok):
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        FAILS.append(name)


def phi_cdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def pdf(t, mu):
    return math.exp(-(t - mu) ** 2 / 2) / math.sqrt(2 * math.pi)


p0 = lambda t: pdf(t, 0.0)
p1 = lambda t: pdf(t, 1.0)
TAU = math.exp(0.5)
LAM = lambda t: p1(t) / p0(t)

# --- Gaussian premise -------------------------------------------------------
check('Lambda(t) = exp(t - 1/2) at sample points',
      all(abs(LAM(t) - math.exp(t - 0.5)) < 1e-12 * max(1, LAM(t)) for t in [-3, -1.2, 0, 0.5, 1, 2.7, 4]))
check('tau* = e^(1/2) > 0 and Lambda > tau* iff t > 1',
      TAU > 0 and all((LAM(t) > TAU) == (t > 1) for t in [x / 100 for x in range(-400, 501)] if abs(t - 1) > 1e-9))
alpha0 = 1 - phi_cdf(1)
check('alpha0 = 1 - Phi(1) ~ 0.158655', abs(alpha0 - 0.158655) < 5e-7)
check('rounded alpha0 ~ 0.159', round(alpha0, 3) == 0.159)
check('power of phi* = 1 - Phi(0) = 0.5', abs((1 - phi_cdf(0)) - 0.5) < 1e-15)

# --- numerical integration (midpoint rule on [-12, 13]) ----------------------
A, B, M = -12.0, 13.0, 250000
H = (B - A) / M
GRID = [A + (k + 0.5) * H for k in range(M)]


def integ(f):
    return sum(f(t) for t in GRID) * H


phistar = lambda t: 1.0 if LAM(t) > TAU else 0.0
a_star = integ(lambda t: phistar(t) * p0(t))
pi_star = integ(lambda t: phistar(t) * p1(t))
check('numerical size of phi* matches alpha0', abs(a_star - alpha0) < 1e-4)
check('numerical power of phi* matches 0.5', abs(pi_star - 0.5) < 1e-4)

# two-sided test with size alpha0: |T| > c, 2(1 - Phi(c)) = alpha0
lo, hi = 0.0, 5.0
for _ in range(200):
    mid = (lo + hi) / 2
    if 2 * (1 - phi_cdf(mid)) > alpha0:
        lo = mid
    else:
        hi = mid
C2 = lo
COMP = {
    'left tail 1{T<-1}': lambda t: 1.0 if t < -1 else 0.0,
    'two-sided 1{|T|>c} of size alpha0': lambda t: 1.0 if abs(t) > C2 else 0.0,
    'constant alpha0': lambda t: alpha0,
    'stricter 1{T>1.5}': lambda t: 1.0 if t > 1.5 else 0.0,
}
SIGN_GRID = [x / 50 for x in range(-300, 351)]
for name, f in COMP.items():
    a = integ(lambda t: f(t) * p0(t))
    p = integ(lambda t: f(t) * p1(t))
    I = lambda t: (phistar(t) - f(t)) * (p1(t) - TAU * p0(t))
    check(f'{name}: size <= alpha0', a <= alpha0 + 1e-4)  # midpoint-rule error at jumps
    check(f'{name}: I(t) >= 0 on grid', all(I(t) >= -1e-15 for t in SIGN_GRID))
    lhs = integ(I)
    rhs = pi_star - p - TAU * (alpha0 - a)
    check(f'{name}: integral identity int I = pi* - pi - tau*(alpha0 - alpha)', abs(lhs - rhs) < 1e-6)
    check(f'{name}: power <= pi* (part b)', p <= pi_star + 1e-9)
    check(f'{name}: pi* - pi >= tau*(alpha0 - alpha) >= 0', pi_star - p >= TAU * (alpha0 - a) - 1e-6 and TAU * (alpha0 - a) >= -1e-4)

# --- figure geometry --------------------------------------------------------
deck = open(DECK, encoding='utf-8').read()
note = open(NOTE, encoding='utf-8').read()
X = lambda t: 100 + 110 * (t + 3.5)
Y = lambda v: 320 - 600 * v
ts = [round(-3.5 + 0.1 * k, 1) for k in range(81)]
ta = [round(1.0 + 0.1 * k, 1) for k in range(36)]


def poly(f, pts):
    return ' L'.join(f'{X(t):.1f},{Y(f(t)):.1f}' for t in pts)


path0 = 'M' + poly(p0, ts)
path1 = 'M' + poly(p1, ts)
area1 = f'M{X(1):.1f},320 L' + poly(p1, ta) + f' L{X(4.5):.1f},320 Z'
area0 = f'M{X(1):.1f},320 L' + poly(p0, ta) + f' L{X(4.5):.1f},320 Z'
check('figure: p0 curve path matches computed densities', f'd="{path0}"' in deck)
check('figure: p1 curve path matches computed densities', f'd="{path1}"' in deck)
check('figure: power area under p1 right of t=1', f'd="{area1}"' in deck)
check('figure: size area under p0 right of t=1', f'd="{area0}"' in deck)
check('figure: threshold line at X(1)=595', 'x1="595" y1="58" x2="595"' in deck and X(1) == 595)
check('figure: ticks -3..4 at computed X', all(f'x1="{X(t):g}" y1="320" x2="{X(t):g}" y2="328"' in deck for t in range(-3, 5)))
check('figure: threshold label at x=595/1080', abs(595 / 1080 * 100 - 55.1) < 0.05 and 'left:55.1%' in deck)

# --- structure: IDs, timing, sections -----------------------------------------
IDRE = re.compile(r'<!-- (S\d+[a-z]?) — ')
dids = IDRE.findall(deck)
nids = IDRE.findall(note)
check('deck comment-ID sequence == note comment-ID sequence', dids == nids and len(dids) == 31)
check('one slide per deck ID comment', len(re.findall(r'<div class="slide[ "]', deck)) == len(dids))
check('one article per note ID comment', len(re.findall(r'<article[ >]', note)) == len(nids))
check('data-slide-id on every slide and article equals the comment IDs', re.findall(r'<div class="slide[^>]*data-slide-id="([^"]+)"', deck) == dids and re.findall(r'<article[^>]*data-slide-id="([^"]+)"', note) == nids)
check('slide total 1 / 31', '1 / 31' in deck)
PACE = re.compile(r'<p class="pace">([^&]*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>')
paces = PACE.findall(note)
check('one pace line per article', len(paces) == len(nids))
run = 0.0
ok = True
for _, m, e in paces:
    run += float(m)
    ok &= abs(run - float(e)) < 1e-9
check('elapsed is the running sum of minutes', ok)
check('note elapsed ends at 60', abs(float(paces[-1][2]) - 60) < 1e-9)
sums = {}
for s, m, _ in paces:
    sums[s] = sums.get(s, 0) + float(m)
check('section sums match plan (10/25/20/5)',
      sums == {'Supplied experiment': 10, 'Optimality': 25, 'Uniqueness': 20, 'Solution checks': 5})
check('attempt minutes S10 = 7, S20 = 6',
      float(paces[nids.index('S10')][1]) == 7 and float(paces[nids.index('S20')][1]) == 6)
check('no \\epsilon in deck or note', '\\epsilon' not in deck and '\\epsilon' not in note)

if FAILS:
    raise SystemExit(f'{len(FAILS)} FAIL')
print('ALL PASS')
