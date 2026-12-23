#!/usr/bin/env python3
"""Numerical and combinatorial checks for w03-privacy-properties (package P5).

Run: python3 -I checks/p5_check.py   -> prints PASS on success.
Checks every number and identity used on the slides and in the note:
  * amplification values eps'=ln(1+q(e^eps-1)) at eps=1, q=.1 and q=.01, and the ratios to q*eps
  * ledger totals 3*eps' and .4+.3+.3, group example 5*0.2
  * exact (rational) coefficient identities of the alignment step, and a in [0,1]
  * Pr[1 in I] = q, the binomial identity (n-m)C(n-1,m-1) = m C(n-1,m), and uniformity
    of K u {j} by enumeration (including the n=4, m=2 table)
  * an end-to-end sanity check: exact output laws of a subsampled randomized-response
    base on small datasets satisfy the amplified bound
"""
import math
from fractions import Fraction as Fr
from itertools import combinations, product

fails = []
def check(cond, msg):
    if not cond:
        fails.append(msg)

# --- amplification numbers (slides 39, 42)
def amp(eps, q):
    return math.log(1 + q * (math.exp(eps) - 1))

e1 = amp(1, 0.1)
e2 = amp(1, 0.01)
check(round(e1, 6) == 0.158565, 'eps1 %r' % e1)
check(round(e2, 6) == 0.017037, 'eps2 %r' % e2)
check(round(e1 / 0.1, 2) == 1.59 and round(e2 / 0.01, 2) == 1.70, 'ratios %r %r' % (e1 / .1, e2 / .01))
check(1.6 <= round(e1 / 0.1, 1) and round(e2 / 0.01, 1) <= 1.7, 'ratio range "1.6 to 1.7"')
check(round(3 * 0.158565, 6) == 0.475695, '3x rounded')
check(round(3 * e1, 6) == 0.475695 and round(3 * e1, 3) == 0.476, '3x exact %r' % (3 * e1))
check(round(0.1 * (math.e - 1), 6) == 0.171828 and round(0.01 * (math.e - 1), 6) == 0.017183, 'upper bounds')
# bar lengths on slide 42 (S38): 3 -> 720 units
check(abs(720 * 3 * e1 / 3 - 3 * 38.05) < 0.2, 'bar scale %r' % (720 * e1))

# --- ledger and group numbers (slides 22, 41-42)
check(Fr('0.4') + Fr('0.3') + Fr('0.3') == 1, 'ledger sum')
check(5 * Fr('0.2') == 1, 'group 5x0.2')

# --- inequalities: eps' <= eps, ln(1+x) <= x, a in [0,1]
for i in range(0, 201):
    eps = i / 20
    for j in range(0, 101):
        q = j / 100
        c = 1 + q * (math.exp(eps) - 1)
        check(math.log(c) <= eps + 1e-12, 'eps<=eps %s %s' % (eps, q))
        check(math.log(c) <= q * (math.exp(eps) - 1) + 1e-12, 'ln(1+x)<=x')
        a = q + (1 - q) * math.exp(-eps)
        check(-1e-12 <= a <= 1 + 1e-12, 'a range %s %s' % (eps, q))
check(abs(amp(1.3, 1.0) - 1.3) < 1e-12, 'q=1 gives eps')

# --- exact alignment identities with E = e^eps as a free rational >= 1
for qn in range(0, 21):
    q = Fr(qn, 20)
    for En in range(1, 60):
        E = 1 + Fr(En, 7)
        c = 1 + q * (E - 1)
        a = q + (1 - q) / E
        check(a * E == c, 'a e^eps = c')
        check(1 - a == (1 - q) * (1 - 1 / E), '1-a form')
        check(q * (1 - a) * E + 1 - q == (1 - q) * c, 'second coefficient')
        check(q * a * E + q * (1 - a) * E + (1 - q) == c, 'total coefficient = c')

# --- sampling combinatorics
for n in range(2, 31):
    for m in range(1, n):
        check(Fr(math.comb(n - 1, m - 1), math.comb(n, m)) == Fr(m, n), 'Pr[1 in I] n=%d m=%d' % (n, m))
        check((n - m) * math.comb(n - 1, m - 1) == m * math.comb(n - 1, m), 'binom id n=%d m=%d' % (n, m))
        check(Fr(m, math.comb(n - 1, m - 1) * (n - m)) == Fr(1, math.comb(n - 1, m)), 'prob form')

def coupling_law(n, m):
    rest = range(2, n + 1)
    law = {}
    for K in combinations(rest, m - 1):
        unused = [x for x in rest if x not in K]
        for j in unused:
            J = tuple(sorted(K + (j,)))
            law[J] = law.get(J, 0) + Fr(1, math.comb(n - 1, m - 1)) * Fr(1, len(unused))
    return law

for n in range(2, 10):
    for m in range(1, n):
        law = coupling_law(n, m)
        target = Fr(1, math.comb(n - 1, m))
        check(len(law) == math.comb(n - 1, m), 'support n=%d m=%d' % (n, m))
        check(all(v == target for v in law.values()), 'uniform n=%d m=%d' % (n, m))
law = coupling_law(4, 2)
check(sorted(law) == [(2, 3), (2, 4), (3, 4)] and all(v == Fr(1, 3) for v in law.values()), 'n=4 m=2 table')
check(2 * Fr(1, 3) * Fr(1, 2) == Fr(1, 3), 'n=4 m=2 row value 2*(1/3)*(1/2)')

# --- end-to-end: subsampled base mechanism satisfies the amplified bound (exact laws)
# Base: binary records; randomized response on b = [some sampled record is 1]:
# output b w.p. e^eps/(1+e^eps). One replaced record changes b by at most 1, so the
# base is eps-DP, and tight; this makes the end-to-end check sharp (see negative control).
def base_law(sample, eps):
    b = 1 if any(sample) else 0
    keep = math.exp(eps) / (1 + math.exp(eps))
    return [keep, 1 - keep] if b == 0 else [1 - keep, keep]

def full_law(D, m, eps):
    n = len(D)
    out = [0.0, 0.0]
    subs = list(combinations(range(n), m))
    for I in subs:
        bl = base_law([D[i] for i in I], eps)
        for y in range(2):
            out[y] += bl[y] / len(subs)
    return out

worst_ratio_ok = True
worst = 0.0
for n, m, eps in [(4, 2, 1.0), (5, 2, 0.5), (6, 3, 1.0), (5, 1, 2.0)]:
    c = 1 + (m / n) * (math.exp(eps) - 1)
    for D in product([0, 1], repeat=n):
        for v in (0, 1):
            Dp = (v,) + D[1:]
            if Dp == D:
                continue
            P, Pp = full_law(D, m, eps), full_law(Dp, m, eps)
            # every event T (all subsets of outputs)
            for mask in range(1, 4):
                a = sum(P[y] for y in range(2) if mask >> y & 1)
                b = sum(Pp[y] for y in range(2) if mask >> y & 1)
                if a > c * b + 1e-12 or b > c * a + 1e-12:
                    worst_ratio_ok = False
                if b > 0:
                    worst = max(worst, a / b)
check(worst_ratio_ok, 'end-to-end amplified bound')
# sharpness: for m=1 the bound is attained (worst ratio equals c for (5,1,2.0))
check(abs(worst - (1 + 0.2 * (math.exp(2.0) - 1))) < 1e-9, 'sharp at m=1: %r' % worst)
for m in range(1, 5):
    for s in product([0, 1], repeat=m):
        for v in (0, 1):
            t = (v,) + s[1:]
            A, B = base_law(list(s), 1.0), base_law(list(t), 1.0)
            check(all(x <= math.e * y + 1e-12 for x, y in zip(A, B)), 'base DP')

# --- structure: IDs, count, timing (deck and note)
import re, pathlib
HERE = pathlib.Path(__file__).resolve().parent.parent
deck = (HERE / 'w03-privacy-properties.html').read_text()
note = (HERE / 'w03-privacy-properties-note.html').read_text()
ids_c = re.findall(r'<!-- (S\d+[a-z0-9]*) — [^>]*-->\s*<div class="slide[ "]', deck)
ids_d = re.findall(r'<div class="slide[^"]*" data-slide-id="([^"]+)"', deck)
ids_nc = re.findall(r'<!-- (S\d+[a-z0-9]*) — [^>]*-->\s*<article', note)
ids_n = re.findall(r'<article[^>]* data-slide-id="([^"]+)"', note)
NS = 47
check(len(ids_d) == NS and ids_c == ids_d == ids_n == ids_nc and len(set(ids_d)) == NS, 'IDs: %d, deck/note/comment sequences equal and unique' % len(ids_d))
check('1 / %d' % NS in deck and '(%d slides' % NS in note, 'slide total %d in deck counter and note intro' % NS)
check(re.findall(r'<!-- S\S+ — ([^>]*?) -->\s*<div class="slide', deck) == re.findall(r'<!-- S\S+ — ([^>]*?) -->\s*<article', note), 'titles: deck and note comments equal')
check([int(x) for x in re.findall(r'<article[^>]*>\n<h2>(\d+)\. ', note)] == list(range(1, NS + 1)), 'note h2 numbering 1..%d' % NS)
mins = [float(x) for x in re.findall(r'&asymp;([\d.]+) min &middot; elapsed', note)]
els = [float(x) for x in re.findall(r'elapsed &asymp;([\d.]+) min', note)]
acc, ok_t = 0.0, len(mins) == NS == len(els)
for m_, e_ in zip(mins, els):
    acc += m_
    ok_t &= abs(acc - e_) < 0.051
check(ok_t and abs(acc - 120) < 1e-9, 'timing: running sums match elapsed, total %.2f' % acc)
sec = {}
for name, m_ in zip(re.findall(r'<p class="pace">([^&]*?) &middot;', note), mins):
    sec[name.strip()] = sec.get(name.strip(), 0) + m_
check([round(v, 6) for v in sec.values()] == [10, 50, 35, 15, 10], 'sections %r' % sec)
check('w3l-tag' not in deck, 'no small-type proof-stage tags')

if fails:
    print('FAIL (%d)' % len(fails))
    for f in fails[:20]:
        print('  ', f)
    raise SystemExit(1)
print('eps1=%.6f eps2=%.6f ratios=%.3f,%.3f 3x=%.6f a-in-[0,1] identities exact uniformity n<10 binom n<=30 end-to-end ok'
      % (e1, e2, e1 / .1, e2 / .01, 3 * e1))
print('structure: %d slides, IDs deck=note, sections %s, total %.2f min' % (len(ids_d), [round(v, 2) for v in sec.values()], acc))
print('PASS')
