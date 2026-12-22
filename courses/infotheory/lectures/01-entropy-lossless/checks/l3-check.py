"""Exact checks for lecture03-arithmetic-llm (package P3). Run: python3 -I check_l3.py"""
from fractions import Fraction as Fr
from math import log2, ceil
import itertools

# ---- toy conditional predictor (E31) ----
def q(sym, ctx):
    tab = {'': Fr(3,4), 'A': Fr(3,4), 'AB': Fr(1,2)}
    pa = tab.get(ctx, Fr(1,2))
    return pa if sym == 'A' else 1 - pa
ORDER = ['A','B']
def F(sym, ctx):  # cumulative mass of symbols strictly before sym
    return sum((q(y, ctx) for y in ORDER[:ORDER.index(sym)]), Fr(0))

def encode_interval(x, qf=q):
    L, U = Fr(0), Fr(1)
    out = []
    for t, s in enumerate(x):
        ctx = x[:t]; w = U - L
        def Fq(sym):
            return sum((qf(y, ctx) for y in ORDER[:ORDER.index(sym)]), Fr(0))
        L, U = L + w*Fq(s), L + w*Fq(s) + w*qf(s, ctx)
        out.append((L, U))
    return out

ivs = encode_interval('ABA')
print('ABA intervals:', [(str(a), str(b)) for a, b in ivs])
assert ivs == [(Fr(0), Fr(3,4)), (Fr(9,16), Fr(3,4)), (Fr(9,16), Fr(21,32))]
w = ivs[-1][1] - ivs[-1][0]; assert w == Fr(3,32) == Fr(3,4)*Fr(1,4)*Fr(1,2)
print('width', w, 'ideal bits', log2(1/w))
assert abs(log2(32/3) - 3.415037) < 1e-6
# per-token average
print('per-token ideal', log2(32/3)/3, 'terms', -log2(3/4), -log2(1/4), -log2(1/2))
# product rule example S05
assert q('A','')*q('B','A') == Fr(3,16)

# partitions used in decoding
print('step2 partition of [0,3/4): A [0,%s) B [%s,3/4)' % (Fr(3,4)*Fr(3,4), Fr(3,4)*Fr(3,4)))
print('step3 partition of [9/16,3/4): A [9/16,%s) B [%s,3/4)' % (Fr(9,16)+Fr(3,16)/2, Fr(9,16)+Fr(3,16)/2))

# ---- decoding ----
def decode(z, n, qf=q):
    L, U = Fr(0), Fr(1); x = ''
    steps = []
    for t in range(n):
        w = U - L; c = L
        for s in ORDER:
            lo, hi = c, c + w*qf(s, x)
            if lo <= z < hi:
                steps.append((x, s, lo, hi)); x += s; L, U = lo, hi; break
            c = hi
    return x, steps
z = Fr(19,32)
x, st = decode(z, 3); print('decode 19/32 ->', x, [(c, s, str(a), str(b)) for c, s, a, b in st]); assert x == 'ABA'
# whole cell decodes identically: left endpoint and anything below 20/32
assert decode(Fr(20,32) - Fr(1,10**9), 3)[0] == 'ABA'

# mismatched decoder q'(A|A)=0.8
def q_bad(sym, ctx):
    if ctx == 'A':
        return Fr(4,5) if sym == 'A' else Fr(1,5)
    return q(sym, ctx)
xb, stb = decode(z, 3, q_bad); print('mismatched decoder ->', xb, [(c, s, str(a), str(b)) for c, s, a, b in stb]); assert xb == 'AAB'
print('threshold q(A|A) above which step 2 flips:', Fr(19,32)/Fr(3,4))

# ---- dyadic cells ----
def cell(bits):
    k = int(bits, 2); m = len(bits); return Fr(k, 2**m), Fr(k+1, 2**m)
assert cell('10011') == (Fr(19,32), Fr(20,32))
L, U = ivs[-1]
contained5 = [format(k,'05b') for k in range(32) if L <= Fr(k,32) and Fr(k+1,32) <= U]
print('5-bit cells inside [9/16,21/32):', contained5)
for m in range(1, 6):
    c = [format(k, '0%db' % m) for k in range(2**m) if L <= Fr(k, 2**m) and Fr(k+1, 2**m) <= U]
    print(' m=%d contained:' % m, c)
print('overhead 5 - ideal =', 5 - log2(32/3))
assert abs((5 - log2(32/3)) - 1.584963) < 1e-6

# ---- E30 lemma: construction ----
def construct(L, U):
    w = U - L
    # m = ceil(log2(1/w)) + 1, computed exactly
    m0 = 0
    while Fr(1, 2**m0) > w: m0 += 1      # smallest m0 with 2^-m0 <= w, i.e. ceil(log2(1/w))
    m = m0 + 1; d = Fr(1, 2**m)
    k = -((-L) // d)  # ceil(L/d)
    return m, d, k
m, d, k = construct(*ivs[-1]); print('ABA construction m,delta,k:', m, d, k, format(k, '0%db' % m))
assert (m, d, k) == (5, Fr(1,32), 18)

# generic illustration [0.3, 0.5)
Lg, Ug = Fr(3,10), Fr(1,2)
m, d, k = construct(Lg, Ug); print('generic [0.3,0.5): m,delta,k', m, d, k, 'cell', k*d, (k+1)*d, 'L+delta', Lg+d, 'L+2delta', Lg+2*d, 'bits', format(k,'0%db'%m))
assert (m, d, k) == (4, Fr(1,16), 5)
assert Lg <= k*d < Lg + d and (k+1)*d < Lg + 2*d <= Ug and m < log2(1/(Ug-Lg)) + 2

# brute-force check of the lemma on many random rational intervals
import random
random.seed(1)
for _ in range(200000):
    a = Fr(random.randint(0, 10**6), 10**6); b = Fr(random.randint(0, 10**6), 10**6)
    if a == b: continue
    L_, U_ = min(a, b), max(a, b)
    m, d, k = construct(L_, U_)
    assert d <= (U_-L_)/2
    assert L_ <= k*d < L_ + d
    assert (k+1)*d < L_ + 2*d <= U_
    assert 0 <= k <= 2**m - 1
    assert m < log2(1/float(U_-L_)) + 2 + 1e-12
    # lower side: 2^-m <= w
    assert d <= U_-L_
print('lemma brute-force OK')

# ---- whole code for n=3: prefix-free, lengths, expected length bounds ----
seqs = [''.join(s) for s in itertools.product('AB', repeat=3)]
code = {}
for s in seqs:
    Ls, Us = encode_interval(s)[-1]
    m, d, k = construct(Ls, Us)
    code[s] = format(k, '0%db' % m)
    qs = Us - Ls
    assert Fr(1, 2**m) <= qs and m < -log2(qs) + 2
    print(' ', s, 'q=', qs, 'interval', (str(Ls), str(Us)), 'codeword', code[s], 'len', m, '-log q=%.6f' % -log2(qs))
assert sum(encode_interval(s)[-1][1]-encode_interval(s)[-1][0] for s in seqs) == 1
cw = list(code.values())
assert not any(a != b and b.startswith(a) for a in cw for b in cw)
print('n=3 code prefix-free OK; Kraft sum', sum(Fr(1, 2**len(c)) for c in cw))

# ---- E31 entropy numbers ----
Hp = -(0.75*log2(0.75) + 0.25*log2(0.25)); CE = -(0.75*log2(0.5)+0.25*log2(0.5)); D = CE - Hp
print('H(3/4,1/4)=%.6f CE=%.6f D=%.6f' % (Hp, CE, D))
print('Bernoulli 1/4 all-zero surprisal rate -log2(3/4)=%.6f' % -log2(0.75))

# minutes check (deck meta)
import json
_m=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'l3-slides-meta.json')))
_tot=sum(x[3] for x in _m); assert _tot==90, _tot
_sec={}
for _s in _m: _sec[_s[2]]=_sec.get(_s[2],0)+_s[3]
assert _sec=={'Opening':3.5,'Section 1':33.5,'Section 2':26.5,'Section 3':24,'Closing':2.5}, _sec
# S30 mismatch and S19 grid example
from fractions import Fraction as Fr
assert Fr(3,4)*Fr(4,5) > Fr(19,32) and Fr(3,4)*Fr(19,24) == Fr(19,32)
import math
assert math.ceil(math.log2(1/0.2))+1==4 and math.ceil(Fr(3,10)*16)==5
print("minutes OK", _tot, _sec)

# ---- S27a/S27b: Delétang et al. Fig. 1 (AIXI), exact endpoints from the printed probabilities ----
_P = [('A', Fr(0), Fr(45,100)),            # step 1: A -> [0, 0.45)
      ('I|A', Fr(20,100), Fr(60,100)),     # step 2: P(A|A)=0.2 below, I takes 0.6
      ('X|AI', Fr(65,100), Fr(35,100)),    # step 3: P(A|AI)+P(I|AI)=0.65 below, X takes 0.35
      ('I|AIX', Fr(60,100), Fr(20,100))]   # step 4: P(A|AIX)=0.6 below, I takes 0.2
L_, U_ = Fr(0), Fr(1); _iv = []
for _n, below, width in _P:
    w_ = U_ - L_; L_, U_ = L_ + w_*below, L_ + w_*(below + width); _iv.append((L_, U_))
assert _iv[0] == (Fr(0), Fr(45,100)) and _iv[1] == (Fr(9,100), Fr(36,100))
assert _iv[2] == (Fr(2655,10000), Fr(36,100)) and _iv[3] == (Fr(3222,10000), Fr(3411,10000))
assert Fr(45,100) <= Fr(1,2)                      # [0,0.45) inside cell b0
assert _iv[1][0] < Fr(1,4) < _iv[1][1]            # [0.09,0.36) straddles 0.25: 2nd bit open
_c = cell('0101010'); assert _c == (Fr(42,128), Fr(43,128))
assert _iv[3][0] <= _c[0] and _c[1] <= _iv[3][1]  # b0101010 inside the final interval
print('AIXI intervals', [(float(a), float(b)) for a, b in _iv], 'cell b0101010', [float(x) for x in _c])

# ---- S25 note: D(p_n||q_n)/n can vanish (q differs from p only in the first symbol) ----
def _kl_block(n, p1, q1):
    tot = 0.0
    for xs in itertools.product([0, 1], repeat=n):
        pp = 1.0; qq = 1.0
        for t, x in enumerate(xs):
            a = p1 if x == 1 else 1 - p1
            pp *= a; qq *= (q1 if x == 1 else 1 - q1) if t == 0 else a
        tot += pp * log2(pp / qq)
    return tot
_d1 = 0.25*log2(0.25/0.5) + 0.75*log2(0.75/0.5)
for _n in range(1, 9):
    assert abs(_kl_block(_n, 0.25, 0.5) - _d1) < 1e-12
print('block KL constant = D(p1||q1) = %.6f; D/n -> 0' % _d1)

# ---- pacing: note <p class="pace"> per article equals l3-slides-meta.json ----
import re, os
_note = open(os.path.join(os.path.dirname(__file__), '..', 'lecture03-arithmetic-llm-note.html'), encoding='utf-8').read()
_arts = re.findall(r'<article data-slide-id="([^"]+)">\s*<h2>(\d+)\. .*?</h2>\s*<p class="pace">[^<]*?&asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', _note, re.S)
assert [(a, float(b)) for a, _, b, _ in _arts] == [(x[0], float(x[3])) for x in _m], 'note pace != meta'
assert [int(n) for _, n, _, _ in _arts] == list(range(1, len(_m) + 1)), 'note numbering'
_el = 0.0
for (_a, _, _, _e), _x in zip(_arts, _m):
    _el += _x[3]; assert abs(float(_e) - _el) < 1e-9, ('elapsed', _a, _e, _el)
assert _note.count('<article data-slide-id=') == len(_m), 'article count'
_deck = open(os.path.join(os.path.dirname(__file__), '..', 'lecture03-arithmetic-llm.html'), encoding='utf-8').read()
assert re.findall(r'class="slide[^"]*" data-slide-id="([^"]+)"', _deck) == [x[0] for x in _m], 'deck ids != meta'
print('note pace and deck IDs match meta:', len(_m), 'slides')
