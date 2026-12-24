"""Checks for w09-problems.html (Problem Session 9, Final 2026 Problem 2 (a), (b) equal variances, (c)).

Run from the repo root:
    python3 -I courses/privacy/lectures/04-llm-privacy/checks/check-w09-problems.py
    python3 -I courses/privacy/lectures/04-llm-privacy/checks/check-w09-problems.py --emit   # print figure geometry

Verifies:
  * part (a): the log-ratio of two Gaussian densities, exactly as a polynomial identity
    (exact rational arithmetic; sympy is not installed here) plus a numerical check
    of the full formula including the log(sigma_out/sigma_in) term;
  * part (b), equal variances: the cancellation, log Lambda = d (m - l) / sigma^2,
    the cutoff c = m - sigma^2 ln tau / d and the decision direction l < c
    (dividing by -d < 0 flips the inequality), on a grid of parameters;
  * the midpoint c = 4 at tau = 1 with means 3 and 5;
  * part (c): FPR(c) = Phi((c - mu_out)/sigma), c = mu_out + sigma Phi^-1(alpha),
    TPR = Phi(Phi^-1(alpha) + d/sigma), against numerical integration;
  * the toy alpha = 0.001, means 3/5, sigma = 1: c ~ 1.9098, TPR ~ 0.1378;
  * the SVG coordinates of the S17 density figure and the S23b ROC figure, which are
    regenerated here from their formulas and compared with the deck text;
  * structure: deck comment IDs == note comment IDs, data-slide-id sequence equal to the comment IDs,
    1 / N total, pace lines, elapsed time ending at 60, section sums 20/20/20,
    attempt minutes 5/5/5.
"""
import math
import os
import re
import sys
from fractions import Fraction as F
from statistics import NormalDist

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.join(HERE, '..', 'w09-problems.html')
NOTE = os.path.join(HERE, '..', 'w09-problems-note.html')
STD = NormalDist(0.0, 1.0)
Phi = STD.cdf
PhiInv = STD.inv_cdf
FAILS = []


def check(name, ok):
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- figure geometry
# S17: densities N(3,1) (IN) and N(5,1) (OUT) on l in [0, 8].
#   X = 100 + 110 l,  Y = 300 - 600 pdf(l)
def s17_X(l):
    return 100 + 110 * l


def s17_Y(v):
    return 300 - 600 * v


def npdf(l, mu, s=1.0):
    return math.exp(-(l - mu) ** 2 / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


S17_L = [round(0.1 * k, 1) for k in range(81)]


def s17_path(mu):
    return 'M' + ' L'.join(f'{s17_X(l):.1f},{s17_Y(npdf(l, mu)):.1f}' for l in S17_L)


# S23b: ROC TPR = Phi(Phi^-1(x) + 2) on log-log axes, x, y in [1e-4, 1].
#   X = 140 + 200 (log10 x + 4),  Y = 300 - 68 (log10 y + 4)
def r_X(x):
    return 140 + 200 * (math.log10(x) + 4)


def r_Y(y):
    return 300 - 68 * (math.log10(y) + 4)


def roc(x, sep=2.0):
    return Phi(PhiInv(x) + sep)


ROC_U = [-4 + 0.1 * k for k in range(40)]  # log10 x from -4 to -0.1; endpoint (1, 1) appended


def roc_path():
    pts = [f'{r_X(10 ** u):.1f},{r_Y(roc(10 ** u)):.1f}' for u in ROC_U]
    pts.append(f'{r_X(1):.1f},{r_Y(1):.1f}')
    return 'M' + ' L'.join(pts)


if '--emit' in sys.argv:
    print('S17 IN  ', s17_path(3))
    print('S17 OUT ', s17_path(5))
    print('S17 cut X', s17_X(4))
    print('ROC     ', roc_path())
    print('ROC marker', round(r_X(1e-3), 1), round(r_Y(roc(1e-3)), 1))
    print('chance', r_X(1e-4), r_Y(1e-4), r_X(1), r_Y(1))
    sys.exit(0)

# ---------------------------------------------------------------- (a) exact polynomial algebra
# Polynomials in variables (l, mi, mo) as dict {(i, j, k): Fraction}.


def pmul(a, b):
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = tuple(x + y for x, y in zip(ea, eb))
            out[e] = out.get(e, 0) + ca * cb
    return {e: c for e, c in out.items() if c != 0}


def padd(*ps):
    out = {}
    for p in ps:
        for e, c in p.items():
            out[e] = out.get(e, 0) + c
    return {e: c for e, c in out.items() if c != 0}


def pscale(p, k):
    return {e: c * k for e, c in p.items() if c * k != 0}


L_ = {(1, 0, 0): F(1)}
MI = {(0, 1, 0): F(1)}
MO = {(0, 0, 1): F(1)}
ONE = {(0, 0, 0): F(1)}

sq_out = pmul(padd(L_, pscale(MO, -1)), padd(L_, pscale(MO, -1)))  # (l - mo)^2
sq_in = pmul(padd(L_, pscale(MI, -1)), padd(L_, pscale(MI, -1)))   # (l - mi)^2
# difference of squares as on S13: (l-mo)^2 - (l-mi)^2 = (mi - mo)(2l - mi - mo) = (mo - mi)(mi + mo - 2l)
lhs = padd(sq_out, pscale(sq_in, -1))
f1 = pmul(padd(MI, pscale(MO, -1)), padd(pscale(L_, 2), pscale(MI, -1), pscale(MO, -1)))
f2 = pmul(padd(MO, pscale(MI, -1)), padd(MI, MO, pscale(L_, -2)))
check('(b) exact: (l-mo)^2-(l-mi)^2 = (mi-mo)(2l-mi-mo)', padd(lhs, pscale(f1, -1)) == {})
check('(b) exact: (l-mo)^2-(l-mi)^2 = (mo-mi)(mi+mo-2l)', padd(lhs, pscale(f2, -1)) == {})
check('(b) exact: the l^2 coefficient cancels', lhs.get((2, 0, 0), 0) == 0)
# d (m - l) * 2 = (mo - mi)(mi + mo - 2l): halving against 2 sigma^2
two_d_m_minus_l = pmul(padd(MO, pscale(MI, -1)), padd(MI, MO, pscale(L_, -2)))
check('(b) exact: 2 d (m - l) = (mo-mi)(mi+mo-2l) with m = (mi+mo)/2', padd(two_d_m_minus_l, pscale(f2, -1)) == {})

# (a) with unequal variances, exact rational check of the quadratic part at rational points:
# log f_in - log f_out = [-(l-mi)^2/(2 si^2) - 1/2 log(2 pi si^2)] - [-(l-mo)^2/(2 so^2) - 1/2 log(2 pi so^2)]
# quadratic part must be + (l-mo)^2/(2 so^2) - (l-mi)^2/(2 si^2)
ok = True
pts = [F(n, 7) for n in range(-20, 21, 3)]
for si2 in [F(1, 4), F(1), F(9, 4), F(3)]:
    for so2 in [F(1, 9), F(1), F(4)]:
        for mi_, mo_ in [(F(0), F(1)), (F(3), F(5)), (F(-2, 3), F(7, 2))]:
            for l in pts:
                q_in = -(l - mi_) ** 2 / (2 * si2)
                q_out = -(l - mo_) ** 2 / (2 * so2)
                ok &= (q_in - q_out) == (l - mo_) ** 2 / (2 * so2) - (l - mi_) ** 2 / (2 * si2)
check('(a) exact: quadratic part keeps +OUT, -IN signs', ok)


def log_npdf(l, mu, s):
    return -(l - mu) ** 2 / (2 * s * s) - 0.5 * math.log(2 * math.pi * s * s)


def logLam_formula(l, mi, mo, si, so):
    return (l - mo) ** 2 / (2 * so * so) - (l - mi) ** 2 / (2 * si * si) + math.log(so / si)


ok = True
for si in [0.3, 1.0, 2.5]:
    for so in [0.5, 1.0, 4.0]:
        for mi, mo in [(0.0, 1.0), (3.0, 5.0), (-1.0, 2.5)]:
            for l in [-3.0, -0.4, 0.0, 1.7, 4.0, 9.0]:
                direct = math.log(npdf(l, mi, si)) - math.log(npdf(l, mo, so))
                ok &= abs(direct - logLam_formula(l, mi, mo, si, so)) < 1e-10
                ok &= abs(direct - (log_npdf(l, mi, si) - log_npdf(l, mo, so))) < 1e-10
check('(a) numeric: log f_in - log f_out equals the exam formula', ok)
ok = all(abs((-0.5 * math.log(2 * math.pi * si * si) + 0.5 * math.log(2 * math.pi * so * so)) - math.log(so / si)) < 1e-12
         for si in [0.2, 1, 3] for so in [0.5, 1, 7])
check('(a) normalizers: -1/2 log(2 pi si^2) + 1/2 log(2 pi so^2) = log(so/si)', ok)
check('(a) SD not variance: log(so/si) != log(so^2/si^2) when so != si', abs(math.log(2 / 1) - math.log(4 / 1)) > 0.1)

# ---------------------------------------------------------------- (b) cutoff and direction


def cutoff(mi, mo, s, tau):
    d = mo - mi
    return (mi + mo) / 2 - s * s * math.log(tau) / d


ok_lin = ok_dir = True
for s in [0.5, 1.0, 2.0]:
    for mi, mo in [(3.0, 5.0), (0.0, 0.4), (-2.0, 1.0)]:
        d = mo - mi
        m = (mi + mo) / 2
        for tau in [0.05, 0.5, 1.0, 3.0, 40.0]:
            c = cutoff(mi, mo, s, tau)
            for k in range(-60, 61):
                l = c + 0.05 * k
                ll = logLam_formula(l, mi, mo, s, s)
                ok_lin &= abs(ll - d * (m - l) / (s * s)) < 1e-9
                if k != 0:
                    ok_dir &= (ll > math.log(tau)) == (l < c)
            ok_dir &= abs(logLam_formula(c, mi, mo, s, s) - math.log(tau)) < 1e-9
check('(b) equal variances: log Lambda = d (m - l) / sigma^2', ok_lin)
check('(b) log Lambda > ln tau  iff  l < c = m - sigma^2 ln tau / d (direction after dividing by -d)', ok_dir)
check('(b) slope -d/sigma^2 < 0 for mu_in < mu_out', all(-(mo - mi) / s ** 2 < 0 for mi, mo in [(3, 5), (0, .4)] for s in [.5, 2]))
check('(b) tau = 1, means 3 and 5, sigma = 1: c = midpoint 4', cutoff(3.0, 5.0, 1.0, 1.0) == 4.0)
check('(b) tau = 1 gives the midpoint for any sigma', all(cutoff(3.0, 5.0, s, 1.0) == 4.0 for s in [0.3, 1, 2.2]))
check('(b) tau > 1 moves c below the midpoint, tau < 1 above', cutoff(3, 5, 1, 2) < 4 < cutoff(3, 5, 1, 0.5))
# boundary has zero mass: P(l = c) = 0 so 1[l < c] and 1[l <= c] have equal rates
check('(b) zero boundary mass: P(c - h < l <= c + h) -> 0 as h -> 0 under both laws',
      all(NormalDist(mu, 1).cdf(4 + h) - NormalDist(mu, 1).cdf(4 - h) < 0.81 * h for mu in (3, 5) for h in (1e-2, 1e-4, 1e-6)))

# ---------------------------------------------------------------- (c) ROC


def mid_integral(f, a, b, n=200000):
    h = (b - a) / n
    return sum(f(a + (k + 0.5) * h) for k in range(n)) * h


ok = True
for mi, mo, s, alpha in [(3, 5, 1, 0.001), (3, 5, 1, 0.05), (0, 1, 2, 0.3), (-1, 0.5, 0.7, 0.9)]:
    c = mo + s * PhiInv(alpha)
    fpr = NormalDist(mo, s).cdf(c)
    tpr = NormalDist(mi, s).cdf(c)
    ok &= abs(fpr - alpha) < 1e-12
    ok &= abs(Phi((c - mo) / s) - fpr) < 1e-12
    ok &= abs(tpr - Phi(PhiInv(alpha) + (mo - mi) / s)) < 1e-12
    ok &= abs(tpr - Phi((c - mi) / s)) < 1e-12
check('(c) FPR(c) = Phi((c-mu_out)/sigma) = alpha at c = mu_out + sigma Phi^-1(alpha); TPR formula', ok)
num_fpr = mid_integral(lambda l: npdf(l, 5, 1), -10, 5 + PhiInv(0.05), 100000)
num_tpr = mid_integral(lambda l: npdf(l, 3, 1), -10, 5 + PhiInv(0.05), 100000)
check('(c) numerical integration agrees (alpha = 0.05)', abs(num_fpr - 0.05) < 1e-6 and abs(num_tpr - Phi(PhiInv(.05) + 2)) < 1e-6)
check('(c) Phi strictly increasing (sampled on [-6, 6), where doubles resolve it), Phi^-1 defined only on (0, 1)',
      all(Phi(a) < Phi(a + 0.01) for a in [x / 10 for x in range(-60, 60)]))
try:
    PhiInv(0.0)
    endpoint_ok = False
except Exception:
    endpoint_ok = True
check('(c) alpha = 0 has no finite quantile', endpoint_ok)
check('(c) ROC above chance when d > 0', all(roc(10 ** u) > 10 ** u for u in ROC_U))

# ---------------------------------------------------------------- toy alpha = .001
c_toy = 5 + 1 * PhiInv(0.001)
tpr_toy = Phi(c_toy - 3)
print(f'      toy: Phi^-1(.001) = {PhiInv(0.001):.6f}, c = {c_toy:.6f}, (c-3) = {c_toy-3:.6f}, TPR = {tpr_toy:.6f}')
check('toy: Phi^-1(0.001) ~ -3.0902', abs(PhiInv(0.001) + 3.0902) < 5e-5)
check('toy: c ~ 1.9098 (E07: 1.909768)', abs(c_toy - 1.909768) < 5e-7 and round(c_toy, 4) == 1.9098)
check('toy: c - mu_in ~ -1.0902', round(c_toy - 3, 4) == -1.0902)
check('toy: TPR ~ 0.1378 (E07: 0.137805)', abs(tpr_toy - 0.137805) < 5e-7 and round(tpr_toy, 4) == 0.1378)
check('toy: TPR = Phi(Phi^-1(alpha) + 2) equals Phi((c - 3)/1)', abs(tpr_toy - roc(0.001)) < 1e-12)
check('toy S17 rates at c = 4: TPR = Phi(1) ~ 0.8413, FPR = Phi(-1) ~ 0.1587',
      round(Phi(1), 4) == 0.8413 and round(Phi(-1), 4) == 0.1587)

# ---------------------------------------------------------------- deck figures and numbers
deck = open(DECK, encoding='utf-8').read()
note = open(NOTE, encoding='utf-8').read()
check('S17 figure: IN density path N(3,1)', f'd="{s17_path(3)}"' in deck)
check('S17 figure: OUT density path N(5,1)', f'd="{s17_path(5)}"' in deck)
check('S17 figure: cutoff line at X(4) = 540', s17_X(4) == 540 and 'x1="540" y1="40" x2="540" y2="300"' in deck)
check('S17 figure: ticks 0..8 at X(l)', all(f'x1="{s17_X(l):g}" y1="300" x2="{s17_X(l):g}" y2="308"' in deck for l in range(9)))
check('S23b figure: ROC path from TPR = Phi(Phi^-1(x) + 2)', f'd="{roc_path()}"' in deck)
mx, my = round(r_X(1e-3), 1), round(r_Y(roc(1e-3)), 1)
check(f'S23b figure: marker at ({mx:g}, {my:g}) = (FPR .001, TPR .1378)', f'cx="{mx:g}" cy="{my:g}"' in deck)
check('S23b figure: chance diagonal from (1e-4,1e-4) to (1,1)',
      f'x1="{r_X(1e-4):g}" y1="{r_Y(1e-4):g}" x2="{r_X(1):g}" y2="{r_Y(1):g}"' in deck)
check('S23b figure: x ticks at decades', all(f'x1="{r_X(10 ** -k):g}" y1="300" x2="{r_X(10 ** -k):g}" y2="308"' in deck for k in range(5)))
check('S23b figure: y ticks at decades', all(f'x1="132" y1="{r_Y(10 ** -k):g}" x2="140" y2="{r_Y(10 ** -k):g}"' in deck for k in range(5)))
for v in ['1.9098', '0.1378', '3.0902', '1.0902']:
    check(f'number {v} appears on the deck', v in deck)

# ---------------------------------------------------------------- structure
IDRE = re.compile(r'<!-- (S\d+[a-z]?\d?) — ')
dids = IDRE.findall(deck)
nids = IDRE.findall(note)
check(f'deck comment-ID sequence == note comment-ID sequence ({len(dids)})', dids == nids and len(dids) > 0)
check('one slide per deck ID comment', len(re.findall(r'<div class="slide[ "]', deck)) == len(dids))
check('one article per note ID comment', len(re.findall(r'<article[ >]', note)) == len(nids))
check('data-slide-id sequence == comment IDs in deck and note', (lambda I, C: I(deck) == C(deck) and I(note) == C(note) and I(deck) == I(note) and len(I(deck)) > 0)(lambda t: re.findall(r'data-slide-id="([^"]+)"', t), lambda t: re.findall(r'<!-- (S\d+[a-z0-9]*) — ', t)))
check(f'slide total 1 / {len(dids)}', f'1 / {len(dids)}</div>' in deck)
plan_ids = [f'S{k:02d}' for k in range(1, 27)]
base = [re.match(r'S\d+', i).group(0) for i in dids]
check('every plan row S01-S26 present, in order', sorted(set(base)) == plan_ids and base == sorted(base))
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
check('section sums match plan (20/20/20)',
      sums == {'Gaussian likelihood ratio': 20, 'Equal-variance boundary': 20, 'ROC and interpretation': 20})
PLAN_MIN = {'S01': .5, 'S02': .5, 'S03': .5, 'S04': 3, 'S05': 2, 'S06': 5, 'S07': 3, 'S08': 3, 'S09': 2.5,
            'S10': .5, 'S11': 2.5, 'S12': 5, 'S13': 3, 'S14': 3, 'S15': 3, 'S16': 1.5, 'S17': 1.5,
            'S18': .5, 'S19': 2, 'S20': 5, 'S21': 3, 'S22': 3, 'S23': 3, 'S24': 1.5, 'S25': 1.5, 'S26': .5}
per = {}
for i, (_, m, _) in zip(nids, paces):
    k = re.match(r'S\d+', i).group(0)
    per[k] = per.get(k, 0) + float(m)
check('per-row minutes equal the plan (splits divide their parent row)', per == PLAN_MIN)
titles_d = re.findall(r'<!-- S\S+ — (.*?) -->', deck)
titles_n = re.findall(r'<!-- S\S+ — (.*?) -->', note)
check('deck and note comment titles agree', titles_d == titles_n)
check('no \\epsilon in deck or note', '\\epsilon' not in deck and '\\epsilon' not in note)
check('no "last week"/"next week" on deck', not re.search(r'(last|next) week|as we saw', deck, re.I))

if FAILS:
    raise SystemExit(f'{len(FAILS)} FAIL')
print('ALL PASS')
