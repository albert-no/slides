#!/usr/bin/env python3
"""Checks for lecture12-supervised-vib (deck + note).

Every number shown in the deck or its note is recomputed here (natural logs, nats):
  * the E05/E12 toy law A, N fair, E ~ Bern(0.1), X = (A, N), Y = A xor E, B ~ Bern(0.2),
    T = A xor B, by exact enumeration: rates, relevances, m_phi, b_phi, Bayes accuracy;
  * the rate identity R_r = I(X;T) + D(m||r) for r(T=1) = 0.75, and for random finite
    positive laws (S12-S14);
  * the log-loss decomposition C = H(Y|T) + G for s(Y=t|t) = 0.6 (S18-S19);
  * the combined identity L = J + H(Y) + G + lambda D and the inequality J <= C + lambda R - H(Y),
    on the toy at lambda = 0.5 (S21-S24) and on random finite laws for several lambda;
  * the S25 sequential closing of the two gaps; the S17 per-input reference counterexample;
  * the S29 one-sample estimator values; S35 ln 4; the rate monotonicity in lambda (exchange
    argument) over the family T = A xor Bern(eta);
  * a mutation test: flipping the sign of the rate term, or swapping the classifier's labels,
    must make the core checks FAIL;
  * SVG bar widths (S09b, S16, S19b, S24, S25) against the scales stated in the deck comments;
  * the S11a/S11b density paths regenerated from the stated law (S11a: two conditionals;
    S11b: two conditionals, mixture, reference);
  * displayed number strings present in deck/note;
  * structure: paired slide/note IDs, note page numbers, slide counter, per-slide minutes
    from the plan (per final slide and per baseline group), cumulative elapsed time 90 min and
    the section blocks 2/14/24/25/25.
Run from the topic folder:  python3 checks/check-vib.py
Plain Python 3 (fractions, math, itertools, random); no third-party packages."""
from fractions import Fraction as F
from itertools import product
from math import log, isclose
import math, os, random, re, sys

ok = lambda msg: print("OK  ", msg)
HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.join(HERE, "..", "lecture12-supervised-vib.html")
NOTE = os.path.join(HERE, "..", "lecture12-supervised-vib-note.html")
LN2 = log(2)
B01 = (0, 1)


def hb(a):
    return -a * log(a) - (1 - a) * log(1 - a)


def kl(p, q):
    s = 0.0
    for k in p:
        if p[k] > 0:
            assert q[k] > 0
            s += float(p[k]) * log(float(p[k]) / float(q[k]))
    return s


def r6(v):
    return "%.6f" % v


def bern(p1):
    return {0: 1 - p1, 1: p1}


# ---------- generic finite-law quantities ----------
def quantities(pxy, q, r, s, lam, sign=+1):
    """pxy[(x,y)], q[x][t], r[t], s[t][y]. Returns rate, relevance, D(m||r), R_r, C, G, H(Y),
    H(Y|T), J, L (L = C + sign*lam*R_r; sign=-1 is the archive's sign error)."""
    xs = sorted({x for x, _ in pxy})
    ys = sorted({y for _, y in pxy})
    ts = sorted(r)
    px = {x: sum(pxy[x, y] for y in ys) for x in xs}
    py = {y: sum(pxy[x, y] for x in xs) for y in ys}
    m = {t: sum(px[x] * q[x][t] for x in xs) for t in ts}
    pty = {(t, y): sum(pxy[x, y] * q[x][t] for x in xs) for t in ts for y in ys}
    b = {t: {y: pty[t, y] / m[t] for y in ys} for t in ts if m[t] > 0}
    rate = sum(float(px[x] * q[x][t]) * log(float(q[x][t] / m[t])) for x in xs for t in ts if px[x] * q[x][t] > 0)
    rel = sum(float(pty[t, y]) * log(float(pty[t, y] / (m[t] * py[y]))) for t in ts for y in ys if pty[t, y] > 0)
    Dmr = kl(m, r)
    Rr = sum(float(px[x]) * kl(q[x], r) for x in xs)
    C = sum(float(pty[t, y]) * -log(float(s[t][y])) for t in ts for y in ys if pty[t, y] > 0)
    G = sum(float(m[t]) * kl(b[t], s[t]) for t in b)
    HY = -sum(float(py[y]) * log(float(py[y])) for y in ys if py[y] > 0)
    HYT = -sum(float(pty[t, y]) * log(float(b[t][y])) for t in b for y in ys if pty[t, y] > 0)
    J = lam * rate - rel
    L = C + sign * lam * Rr
    return dict(rate=rate, rel=rel, Dmr=Dmr, Rr=Rr, C=C, G=G, HY=HY, HYT=HYT, J=J, L=L, m=m, b=b, py=py)


# ---------- toy law by enumeration over (A, N, E) ----------
def toy_pxy():
    pxy = {}
    for a, n, e in product(B01, B01, B01):
        x, y = (a, n), a ^ e
        pxy[x, y] = pxy.get((x, y), F(0)) + F(1, 4) * (F(1, 10) if e else F(9, 10))
    return pxy


def toy_q(eta):
    """T = A xor Bern(eta), built by enumerating B."""
    q = {}
    for a, n in product(B01, B01):
        q[a, n] = {0: F(0), 1: F(0)}
        for bb in B01:
            q[a, n][a ^ bb] += eta if bb else 1 - eta
    return q


PXY = toy_pxy()
Q = toy_q(F(1, 5))
LAM = 0.5


def s_correct(p):
    """s(Y = t | t) = p."""
    return {t: {y: (p if y == t else 1 - p) for y in B01} for t in B01}


def core(sign=+1, swap=False):
    """Core checks of S16, S19, S21-S24. Returns list of failure strings (empty = pass)."""
    s = s_correct(F(2, 5) if swap else F(3, 5))
    v = quantities(PXY, Q, bern(F(3, 4)), s, LAM, sign)
    fails = []
    def want(name, got, exp):
        if r6(got) != exp:
            fails.append("%s: %s != %s" % (name, r6(got), exp))
    want("rate", v["rate"], "0.192745")
    want("R_r", v["Rr"], "0.336586")
    want("D(m||r)", v["Dmr"], "0.143841")
    want("C", v["C"], "0.616247")
    want("G", v["G"], "0.043190")
    want("L", v["L"], "0.784539")
    want("J+H", v["J"] + v["HY"], "0.669429")
    if not isclose(v["L"], v["J"] + v["HY"] + v["G"] + LAM * v["Dmr"], abs_tol=1e-12):
        fails.append("two-gap identity")
    if not v["J"] <= v["C"] + LAM * v["Rr"] - v["HY"] + 1e-12:
        fails.append("J <= C + lam R - H(Y)")
    if v["L"] < v["J"] + v["HY"] - 1e-12:
        fails.append("surrogate below objective")
    return fails, v


fails, V = core()
assert not fails, fails
m, b = V["m"], V["b"]
assert m == {0: F(1, 2), 1: F(1, 2)}
assert V["py"] == {0: F(1, 2), 1: F(1, 2)} and isclose(V["HY"], LN2)
assert b[0][0] == F(37, 50) and b[1][1] == F(37, 50)          # Bayes accuracy 0.74
assert F(1, 10) * F(4, 5) + F(9, 10) * F(1, 5) == F(13, 50)    # delta = P(Y != T) = 0.26
assert isclose(V["rate"], LN2 - hb(0.2)) and isclose(V["rel"], LN2 - hb(0.26))
assert isclose(V["HYT"], hb(0.26))
assert isclose(V["C"], V["HYT"] + V["G"])
assert isclose(V["Rr"], V["rate"] + V["Dmr"])
assert isclose(V["C"], -(0.74 * log(0.6) + 0.26 * log(0.4)))
total_gap = V["L"] - (V["J"] + V["HY"])
assert r6(total_gap) == "0.115110"
assert r6(V["G"] + LAM * V["Dmr"]) == "0.115110"           # unrounded sum
assert r6(LAM * V["Dmr"]) == "0.071921"
assert r6(V["J"]) == "-0.023718"
ok("toy: rate %.6f, relevance %.6f, D(m||r) %.6f, R_r %.6f, C %.6f, G %.6f, h(0.26) %.6f"
   % (V["rate"], V["rel"], V["Dmr"], V["Rr"], V["C"], V["G"], V["HYT"]))
ok("toy lambda=0.5: L %.6f = J+H(Y) %.6f + G %.6f + lambda D %.6f; total gap %.6f; J %.6f"
   % (V["L"], V["J"] + V["HY"], V["G"], LAM * V["Dmr"], total_gap, V["J"]))

# S09: T = A row
VA = quantities(PXY, toy_q(F(0)), bern(F(1, 2)), s_correct(F(9, 10)), LAM)
assert r6(VA["rate"]) == "0.693147" and r6(VA["rel"]) == "0.368064"
assert isclose(VA["rel"], LN2 - hb(0.1)) and r6(V["rel"]) == "0.120090"
ok("S09 table: T=A (0.10, 0.693147, 0.368064), T=A xor B (0.26, 0.192745, 0.120090)")

# S15: fresh fair bit -> rate 0; tight when r = m
Vf = quantities(PXY, {x: bern(F(1, 2)) for x in Q}, bern(F(1, 2)), s_correct(F(1, 2)), LAM)
assert abs(Vf["rate"]) < 1e-15 and abs(Vf["Rr"]) < 1e-15
Vt = quantities(PXY, Q, bern(F(1, 2)), s_correct(F(3, 5)), LAM)
assert abs(Vt["Dmr"]) < 1e-15 and isclose(Vt["Rr"], V["rate"])
assert Q[0, 0] == {0: F(4, 5), 1: F(1, 5)} and Q[1, 0] == {0: F(1, 5), 1: F(4, 5)}
ok("S15: r = m gives R_r = rate = 0.192745 with conditionals (0.8,0.2),(0.2,0.8); fresh fair bit gives rate 0")

# S17: per-input reference r(.|x) = q(.|x) gives penalty 0, but rate > 0
pen = sum(F(1, 4) * kl(Q[x], Q[x]) for x in Q)
assert pen == 0 and V["rate"] > 0.19
ok("S17: per-input reference penalty 0 while I(X;T) = 0.192745")

# S25: sequential closing
Vu = quantities(PXY, Q, bern(F(1, 2)), s_correct(F(3, 5)), LAM)
Vb = quantities(PXY, Q, bern(F(1, 2)), s_correct(F(37, 50)), LAM)
assert r6(Vu["L"]) == "0.712619" and r6(Vb["L"]) == "0.669429"
assert abs(Vb["G"]) < 1e-15 and abs(Vb["Dmr"]) < 1e-15
for W in (Vu, Vb):
    assert isclose(W["rate"], V["rate"]) and isclose(W["rel"], V["rel"])
ok("S25: L 0.784539 -> 0.712619 (r uniform) -> 0.669429 (s = 0.74); I(X;T), I(T;Y) fixed")

# S29: one-sample values; S35
assert r6(-log(0.6)) == "0.510826" and r6(-log(0.4)) == "0.916291"
assert r6(0.8 * -log(0.6) + 0.2 * -log(0.4)) == "0.591919"
assert r6(log(4)) == "1.386294"
# S34: x with a = 0; averaged probability vs averaged log-odds
from math import exp
assert isclose(float(Q[0, 0][0] * F(3, 5) + Q[0, 0][1] * F(2, 5)), 0.56)
assert r6(1 / (1 + exp(-(0.8 * log(1.5) + 0.2 * log(2 / 3))))) == "0.560522"
ok("S34: 0.56 vs 0.560522; S29: -ln 0.6 = 0.510826, -ln 0.4 = 0.916291, expectation 0.591919; S35: ln 4 = 1.386294")

# ---------- random finite positive laws: identities and inequality ----------
rng = random.Random(12)
def rand_law(n):
    w = [rng.randint(1, 30) for _ in range(n)]
    return [F(v, sum(w)) for v in w]
for trial in range(200):
    nx, ny, nt = rng.randint(2, 4), rng.randint(2, 3), rng.randint(2, 4)
    w = rand_law(nx * ny)
    pxy = {(x, y): w[x * ny + y] for x in range(nx) for y in range(ny)}
    q = {x: dict(enumerate(rand_law(nt))) for x in range(nx)}
    r = dict(enumerate(rand_law(nt)))
    s = {t: dict(enumerate(rand_law(ny))) for t in range(nt)}
    lam = rng.choice([0, 0.25, 0.5, 1, 2, 3.5])
    v = quantities(pxy, q, r, s, lam)
    assert isclose(v["Rr"], v["rate"] + v["Dmr"], abs_tol=1e-12) and v["Dmr"] >= -1e-15
    assert isclose(v["C"], v["HYT"] + v["G"], abs_tol=1e-12) and v["G"] >= -1e-15
    assert isclose(v["rel"], v["HY"] - v["HYT"], abs_tol=1e-12)
    assert isclose(v["L"], v["J"] + v["HY"] + v["G"] + lam * v["Dmr"], abs_tol=1e-12)
    assert v["J"] <= v["C"] + lam * v["Rr"] - v["HY"] + 1e-12
    # replacing r by m and s by b closes both gaps
    vb = quantities(pxy, q, {t: v["m"][t] for t in r}, {t: v["b"][t] for t in r}, lam)
    assert isclose(vb["L"], vb["J"] + vb["HY"], abs_tol=1e-12)
ok("200 random finite positive laws: rate identity, C = H(Y|T) + G, L = J + H(Y) + G + lam D, "
   "J <= C + lam R_r - H(Y); both gaps close at r = m, s = b")

# ---------- rate monotonicity in lambda (exchange argument) on T = A xor Bern(eta) ----------
etas = [F(k, 100) for k in range(0, 51)]
fam = [quantities(PXY, toy_q(e), bern(F(1, 2)), s_correct(F(1, 2)), 0) for e in etas]
lams = [0.1 * k for k in range(1, 41)]
prev_rate = None
for lam in lams:
    best = min(range(len(etas)), key=lambda i: lam * fam[i]["rate"] - fam[i]["rel"])
    if prev_rate is not None:
        assert fam[best]["rate"] <= prev_rate + 1e-12
    prev_rate = fam[best]["rate"]
ok("eta-family: the J_lambda-optimal rate is non-increasing in lambda (exchange argument, S08 note)")

# ---------- mutation test ----------
mut_sign, _ = core(sign=-1)
mut_swap, _ = core(swap=True)
assert mut_sign, "sign-flipped rate term must fail"
assert mut_swap, "swapped labels must fail"
ok("mutation test: flipped rate sign FAILS (%s); swapped labels FAIL (%s)" % (mut_sign[0], mut_swap[0]))

# ---------- SVG bar widths ----------
deck = open(DECK, encoding="utf-8").read()
note = open(NOTE, encoding="utf-8").read()
def bar(i):
    mm = re.search(r'id="%s" x="([\d.]+)" y="[\d.]+" width="([\d.]+)"' % i, deck)
    assert mm, i
    return float(mm.group(1)), float(mm.group(2))
def wbar(i, x0, w):
    x, ww = bar(i)
    assert abs(x - x0) < 0.06 and abs(ww - w) < 0.06, (i, x, ww, x0, w)
JH = V["J"] + V["HY"]
wbar("vib12-s16-rate", 300, 1600 * V["rate"]); wbar("vib12-s16-rr-rate", 300, 1600 * V["rate"])
wbar("vib12-s16-gap", 300 + 1600 * V["rate"], 1600 * V["Dmr"])
wbar("vib12-s19-bayes", 300, 850 * V["HYT"]); wbar("vib12-s19-c-noise", 300, 850 * V["HYT"])
wbar("vib12-s19-gap", 300 + 850 * V["HYT"], 850 * V["G"])
wbar("vib12-s24-base", 60, 850 * JH); wbar("vib12-s24-g", 60 + 850 * JH, 850 * V["G"])
wbar("vib12-s24-d", 60 + 850 * (JH + V["G"]), 850 * LAM * V["Dmr"])
for k in ("1", "2", "3"):
    wbar("vib12-s25-b" + k, 270, 750 * JH)
for k in ("1", "2"):
    wbar("vib12-s25-g" + k, 270 + 750 * JH, 750 * V["G"])
wbar("vib12-s25-d1", 270 + 750 * (JH + V["G"]), 750 * LAM * V["Dmr"])
wbar("c11b-s09-rateA", 300, 800 * VA["rate"]); wbar("c11b-s09-rateB", 300, 800 * V["rate"])
wbar("c11b-s09-relA", 300, 800 * VA["rel"])
wbar("c11b-s09-relB", 300, 800 * V["rel"])
ok("SVG bars S09b (800/nat), S16 (1600/nat), S19b (850/nat), S24 (850/nat), S25 (750/nat) match the values")

# ---------- S11 density plot: regenerate the four paths ----------
# Our illustrative law (not a figure from Alemi et al.): p(x1) = p(x2) = 1/2,
# q(.|x1) = N(-1.5, 0.7^2), q(.|x2) = N(1.5, 0.7^2), m = their equal mixture, r = N(0, 1).
# Transform X = 500 + 100 t, Y = 240 - 300 * density, t = -4.0, -3.9, ..., 4.0, one-decimal coordinates.
# Regenerate: python3 checks/check-vib.py --print-s11  (prints the four d attributes in deck order)
def npdf(t, mu, sd):
    return math.exp(-0.5 * ((t - mu) / sd) ** 2) / (sd * math.sqrt(2 * math.pi))


S11_CURVES = [  # deck order: q(.|x1), q(.|x2), mixture m, reference r
    lambda t: npdf(t, -1.5, 0.7),
    lambda t: npdf(t, 1.5, 0.7),
    lambda t: 0.5 * npdf(t, -1.5, 0.7) + 0.5 * npdf(t, 1.5, 0.7),
    lambda t: npdf(t, 0.0, 1.0),
]


def s11_path(f):
    pts = []
    for k in range(81):
        t = (k - 40) / 10
        pts.append("%.1f,%.1f" % (500 + 100 * t, 240 - 300 * f(t)))
    return "M" + " L".join(pts)


s11_want = [s11_path(f) for f in S11_CURVES]
if "--print-s11" in sys.argv:
    for d_ in s11_want:
        print(d_)
s11a_block = deck[deck.index("<!-- S11a "):deck.index("<!-- S11b ")]
s11a_have = re.findall(r'<path d="([^"]+)"', s11a_block)
assert s11a_have == s11_want[:2], "S11a conditional paths differ from regenerated paths"
s11_block = deck[deck.index("<!-- S11b "):deck.index("<!-- S12a ")]
s11_have = re.findall(r'<path d="([^"]+)"', s11_block)
assert len(s11_have) == 4, len(s11_have)
for d_want, d_have in zip(s11_want, s11_have):
    pw = [tuple(map(float, c.split(","))) for c in d_want[1:].split(" L")]
    ph = [tuple(map(float, c.split(","))) for c in d_have[1:].split(" L")]
    assert len(ph) == 81 and all(x_ == w_[0] for (x_, _), w_ in zip(ph, pw))
    assert max(abs(y_ - w_[1]) for (_, y_), w_ in zip(ph, pw)) <= 0.1 + 1e-9  # at most one rounding step
    assert d_have == d_want, "S11 path differs from regenerated path; rerun with --print-s11"
# mutation: swapping the two conditionals must fail the comparison
assert s11_path(S11_CURVES[1]) != s11_have[0]
ok("S11a/S11b density plots: 2 + 4 x 81 path vertices regenerated exactly from the stated law and transform")

# ---------- displayed strings ----------
for sx in ("0.192745", "0.336586", "0.143841", "0.616247", "0.043190", "0.573057", "0.784539",
           "0.669429", "0.071921", "0.115110", "0.712619", "0.693147", "0.368064", "0.120090",
           "1.386294"):
    assert sx in deck, sx
for sx in ("0.192745", "0.143841", "0.043190", "0.115110", "0.071921", "0.510826", "0.916291",
           "0.591919", "0.023718", "0.560522"):
    assert sx in note, sx
ok("displayed values present in deck and note")

# ---------- structure: IDs, page numbers, timing ----------
ids_deck = re.findall(r"<!-- (S\d\d(?:[a-z]\d*)?) — ", deck)
ids_note = re.findall(r"<!-- (S\d\d(?:[a-z]\d*)?) — ", note)
assert ids_deck == ids_note, (ids_deck, ids_note)
base = sorted({re.match(r"S\d\d", s_).group(0) for s_ in ids_deck})
assert base == ["S%02d" % i for i in range(1, 39)], base
# Stable IDs: one data-slide-id per slide div and note article, in comment order.
assert re.findall(r'<div class="slide[^"]*" data-slide-id="(S\d\d(?:[a-z]\d*)?)"', deck) == ids_deck
assert re.findall(r'<article data-slide-id="(S\d\d(?:[a-z]\d*)?)"', note) == ids_note
nslides = len(re.findall(r'<div class="slide[ "]', deck))
assert nslides == len(ids_deck)
assert re.search(r'id="slideNum">1 / %d<' % nslides, deck)
heads = re.findall(r"<h2>(\d+)\. ", note)
assert [int(h) for h in heads] == list(range(1, nslides + 1))
paces = re.findall(r'<p class="pace">([^&]+) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', note)
assert len(paces) == nslides
PLAN = {1: 1, 2: 1, 3: .5, 4: 2, 5: 2, 6: 2, 7: 3, 8: 2, 9: 2.5, 10: .5, 11: 2, 12: 3, 13: 3, 14: 3,
        15: 2, 16: 3, 17: 2, 18: 3, 19: 2.5, 20: .5, 21: 3, 22: 4, 23: 2, 24: 3, 25: 2, 26: 2, 27: 3,
        28: 3, 29: 2.5, 30: .5, 31: 4, 32: 4, 33: 4, 34: 4, 35: 2.5, 36: 2, 37: 3, 38: 1}
# Final-slide minutes from plan-v1 P2 table (children of a baseline row sum to its group minutes).
PLAN_CHILD = {"S01": 1, "S02": 1, "S03": .5, "S04a": 1, "S04b": 1, "S05a": 1, "S05b": 1, "S06a": 1,
              "S06b": 1, "S07a": 1.5, "S07b": 1.5, "S08": 2, "S09a": 1.25, "S09b": 1.25, "S10": .5,
              "S11a": 1, "S11b": 1, "S12a": 1.5, "S12b": 1.5, "S13a": 1.5, "S13b": 1.5, "S14a": 1.5,
              "S14b": 1.5, "S15a": 1, "S15b": 1, "S16": 3, "S17a": 1, "S17b": 1, "S18a": 1.5,
              "S18b": 1.5, "S19a": 1.25, "S19b": 1.25, "S20": .5, "S21a": 1.5, "S21b": 1.5, "S22a": 2,
              "S22b": 2, "S23": 2, "S24": 3, "S25": 2, "S26a": 1, "S26b": 1, "S27a": 1.5, "S27b": 1.5,
              "S28a": 1.5, "S28b": 1.5, "S29a": 1.25, "S29b": 1.25, "S30": .5, "S31a": 1.5,
              "S31b": 1.5, "S31c": 1, "S32a": 2, "S32b": 2, "S33a": 1.5, "S33b": 1.5, "S33c": 1,
              "S34a": 1.5, "S34b": 1.5, "S34c": 1, "S35a": 1.25, "S35b": 1.25, "S36": 2, "S37": 3,
              "S38": 1}
assert list(PLAN_CHILD) == ids_deck, ids_deck
per_row = {}
el, secs = 0.0, {}
for sid, (sec, mn, e) in zip(ids_deck, paces):
    assert isclose(float(mn), PLAN_CHILD[sid]), (sid, mn)
    el += float(mn)
    assert isclose(el, float(e), abs_tol=1e-9), (sid, el, e)
    secs[sec] = secs.get(sec, 0) + float(mn)
    k = int(sid[1:3])
    per_row[k] = per_row.get(k, 0) + float(mn)
assert per_row == PLAN, per_row
assert isclose(el, 90.0)
assert secs == {"Opening": 2, "A Supervised Bottleneck": 14, "Two Tractable Bounds": 24,
                "The Supervised Objective": 25, "A Stochastic Classifier": 25}, secs
ok("%d slides, IDs paired with %d note articles, page numbers 1..%d, slide counter, row minutes = plan, "
   "elapsed 90 min; blocks 2/14/24/25/25" % (nslides, len(ids_note), nslides))

print("ALL CHECKS PASSED")
