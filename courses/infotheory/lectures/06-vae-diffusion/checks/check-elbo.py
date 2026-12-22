#!/usr/bin/env python3
"""Exact checks for Lecture 13 (variational inference and the ELBO).

Run from the lecture folder:  python3 checks/check-elbo.py [--print-s09] [--print-s18]
Covers: E04 joint/posterior/importance identity/Jensen/posterior-KL gap/decomposition for both
encoders, the one-draw estimator counterexample, the lower-likelihood/higher-bound comparison,
the E05 rate identity and the zero-rate converse counterexample, random positive finite laws,
and mutation tests (flipped sign, swapped KL target, missing support) that must FAIL.
"""
import math
import os
import random
import re
import sys
from math import isclose, log

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.join(HERE, "..", "lecture13-variational-inference.html")
NOTE = os.path.join(HERE, "..", "lecture13-variational-inference-note.html")
TOL = 1e-12


def ok(msg):
    print("ok  " + msg)


def r6(v):
    return "%.6f" % v


def kl(a, b):
    """D(a||b) in nats for finite laws; inf if a puts mass where b has none."""
    s = 0.0
    for ai, bi in zip(a, b):
        if ai > 0:
            if bi <= 0:
                return math.inf
            s += ai * log(ai / bi)
    return s


def quantities(prior, dec_x, q, sign=+1, swap=False, drop=None):
    """For one fixed x: prior[z], dec_x[z] = p(x|z), encoder q[z].
    Returns dict of exact quantities.  Mutations: sign=-1 flips the K sign in J,
    swap=True uses D(posterior||q) for the gap, drop=z removes z from the support of the
    importance sum (missing support)."""
    joint = [pz * px for pz, px in zip(prior, dec_x)]
    px = sum(joint)
    post = [j / px for j in joint]
    zs = [z for z in range(len(q)) if q[z] > 0 and z != drop]
    imp = sum(q[z] * joint[z] / q[z] for z in zs)
    elbo = sum(q[z] * (log(joint[z]) - log(q[z])) for z in zs)
    gap = kl(post, q) if swap else kl(q, post)
    C = sum(q[z] * -log(dec_x[z]) for z in zs)
    K = kl(q, prior)
    J = C + sign * K
    return dict(joint=joint, px=px, post=post, imp=imp, elbo=elbo, gap=gap, C=C, K=K, J=J)


def core_fail(Q):
    """Return the list of identities that fail for quantities Q."""
    f = []
    if not isclose(Q["imp"], Q["px"], abs_tol=TOL):
        f.append("importance identity")
    if not isclose(log(Q["px"]), Q["elbo"] + Q["gap"], abs_tol=TOL):
        f.append("ln p = ELBO + posterior KL")
    if not isclose(Q["J"], -log(Q["px"]) + Q["gap"], abs_tol=TOL):
        f.append("J = C + K = -ln p + G")
    if Q["elbo"] > log(Q["px"]) + TOL:
        f.append("Jensen bound")
    return f


# ---------- E04 toy ----------
PRIOR = [0.5, 0.5]
P1 = [0.2, 0.8]                      # p(X=1 | z)
DEC = {1: P1, 0: [1 - t for t in P1]}
A = quantities(PRIOR, DEC[1], [0.5, 0.5])
B = quantities(PRIOR, DEC[1], [0.2, 0.8])
assert all(isclose(a, b, abs_tol=TOL) for a, b in zip(A["joint"], [0.1, 0.4]))
assert isclose(sum(PRIOR[z] * DEC[x][z] for x in (0, 1) for z in (0, 1)), 1.0, abs_tol=TOL)
assert isclose(A["px"], 0.5, abs_tol=TOL)
assert all(isclose(a, b, abs_tol=TOL) for a, b in zip(A["post"], [0.2, 0.8]))
post0 = quantities(PRIOR, DEC[0], [0.5, 0.5])["post"]
assert all(isclose(a, b, abs_tol=TOL) for a, b in zip(post0, [0.8, 0.2]))
ok("E04 joint (.1,.4) at x=1, p(x=1)=.5, posteriors (.2,.8) at x=1 and (.8,.2) at x=0")

assert not core_fail(A) and not core_fail(B)
assert (r6(A["elbo"]), r6(A["gap"]), r6(A["K"]), r6(A["C"])) == ("-0.916291", "0.223144", "0.000000", "0.916291")
assert (r6(B["elbo"]), r6(B["gap"]), r6(B["K"]), r6(B["C"])) == ("-0.693147", "0.000000", "0.192745", "0.500402")
assert isclose(B["elbo"], log(0.5), abs_tol=TOL) and abs(B["gap"]) < TOL
ok("u=.5: E=-0.916291 G=0.223144 K=0 C=0.916291; u=.8: E=-0.693147 G=0 K=0.192745 C=0.500402; "
   "importance, Jensen, ln p = E + G, J = C + K = -ln p + G all hold")

# equality case: W constant iff q = posterior (grid over u)
for k in range(1, 100):
    u = k / 100
    Q = quantities(PRIOR, P1, [1 - u, u])
    assert not core_fail(Q)
    assert isclose(Q["elbo"] + Q["gap"], log(0.5), abs_tol=TOL)
    W = [Q["joint"][z] / [1 - u, u][z] for z in (0, 1)]
    const = isclose(W[0], W[1], abs_tol=1e-12)
    assert const == (k == 80) and (abs(Q["gap"]) < 1e-12) == (k == 80)
ok("u in {.01..99}: E(u)+G(u)=ln .5 for all u; W constant and G=0 only at u=.8")

# one-draw estimator
d1, d0 = log(A["joint"][1] / 0.5), log(A["joint"][0] / 0.5)
assert (r6(d1), r6(d0)) == ("-0.223144", "-1.609438")
assert d1 > log(A["px"]) and isclose(0.5 * d1 + 0.5 * d0, A["elbo"], abs_tol=TOL)
ok("one draw: ln .8 = -0.223144 > ln p = -0.693147; ln .2 = -1.609438; average = E (unbiased, not a bound)")

# model B: higher bound, lower likelihood
MB = quantities(PRIOR, [0.45, 0.45], [0.5, 0.5])
assert isclose(MB["px"], 0.45, abs_tol=TOL) and abs(MB["gap"]) < TOL and r6(MB["elbo"]) == "-0.798508"
assert MB["elbo"] > A["elbo"] and MB["px"] < A["px"]
assert (r6(MB["elbo"] - A["elbo"]), r6(log(A["px"]) - log(MB["px"]))) == ("0.117783", "0.105361")
ok("model B: E=-0.798508 > -0.916291 while p=.45 < .5 (bound up 0.117783, ln p down 0.105361)")

# ---------- E05 rate identity ----------
def rate_terms(pdata, enc, prior):
    m = [sum(pdata[x] * enc[x][z] for x in range(len(pdata))) for z in range(len(prior))]
    R = sum(pdata[x] * kl(enc[x], prior) for x in range(len(pdata)))
    I = sum(pdata[x] * kl(enc[x], m) for x in range(len(pdata)))
    return R, I, kl(m, prior), m


PD = [0.5, 0.5]
R, I, Dm, m = rate_terms(PD, [post0, B["post"]], PRIOR)
assert all(isclose(a, 0.5, abs_tol=TOL) for a in m) and abs(Dm) < TOL
assert r6(R) == r6(I) == "0.192745"
h = lambda t: -t * log(t) - (1 - t) * log(1 - t)
assert isclose(I, log(2) - h(0.2), abs_tol=TOL) and r6(h(0.2)) == "0.500402"
ok("E05 posterior encoder, uniform data: m=(.5,.5)=p, R = I_Q = ln2 - h(.2) = 0.192745")
R2, I2, Dm2, _ = rate_terms(PD, [[0.2, 0.8], [0.2, 0.8]], PRIOR)
assert abs(I2) < TOL and r6(R2) == "0.192745" and isclose(R2, Dm2, abs_tol=TOL)
R3, I3, _, _ = rate_terms(PD, [PRIOR, PRIOR], PRIOR)
assert R3 == 0 and abs(I3) < TOL
ok("converse fails: q=(.2,.8) for all x gives I_Q=0, R=0.192745; q=p for all x gives R=I_Q=0")

# ---------- random positive finite laws ----------
rng = random.Random(13)
def rlaw(n):
    v = [rng.uniform(0.05, 1.0) for _ in range(n)]
    s = sum(v)
    return [t / s for t in v]
for _ in range(400):
    nz, nx = rng.randint(2, 6), rng.randint(2, 5)
    pr = rlaw(nz)
    dec = [rlaw(nx) for _ in range(nz)]          # dec[z][x]
    x = rng.randrange(nx)
    q = rlaw(nz)
    Q = quantities(pr, [dec[z][x] for z in range(nz)], q)
    assert not core_fail(Q), core_fail(Q)
    assert Q["gap"] >= -TOL and Q["K"] >= -TOL and Q["C"] >= -TOL
    Qp = quantities(pr, [dec[z][x] for z in range(nz)], Q["post"])
    assert abs(Qp["gap"]) < 1e-12 and isclose(Qp["elbo"], log(Q["px"]), abs_tol=1e-12)
    pdata = rlaw(nx)
    enc = [rlaw(nz) for _ in range(nx)]
    R_, I_, D_, _ = rate_terms(pdata, enc, pr)
    assert isclose(R_, I_ + D_, abs_tol=1e-12) and I_ >= -TOL and D_ >= -TOL
ok("400 random positive finite laws: importance, Jensen, ln p = E + G, J = -ln p + G, "
   "posterior attains the bound, R = I_Q + D(m||p)")

# ---------- mutation tests (must FAIL) ----------
mut_sign = core_fail(quantities(PRIOR, P1, [0.2, 0.8], sign=-1))
mut_swap = core_fail(quantities(PRIOR, P1, [0.5, 0.5], swap=True))
mut_supp = core_fail(quantities(PRIOR, P1, [0.5, 0.5], drop=0))
assert mut_sign, "flipped K sign must fail"
assert mut_swap, "swapped KL target must fail"
assert mut_supp, "missing support must fail"
ok("mutations FAIL: flipped sign (%s); swapped KL target (%s); missing support (%s)"
   % (mut_sign[0], mut_swap[0], mut_supp[0]))

# ---------- SVG plots ----------
deck = open(DECK, encoding="utf-8").read()
note = open(NOTE, encoding="utf-8").read()


def rect(i):
    mm = re.search(r'id="%s" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"' % i, deck)
    assert mm, i
    return tuple(float(g) for g in mm.groups())


# S09 bars: height = 200 * probability, baseline y = 250, viewBox 1000 x 300.
S09 = {"vi13-s09-p0": (150, B["post"][0]), "vi13-s09-p1": (290, B["post"][1]),
       "vi13-s09-q0": (630, 0.5), "vi13-s09-q1": (770, 0.5)}
for i, (x0, pr_) in S09.items():
    want = (x0, round(250 - 200 * pr_, 2), 90, round(200 * pr_, 2))
    if "--print-s09" in sys.argv:
        print('<rect id="%s" x="%g" y="%g" width="%g" height="%g"/>' % ((i,) + want))
    assert rect(i) == want, (i, rect(i), want)
ok("S09 bars: posterior (.2,.8) and u=.5 encoder (.5,.5) at 200 px per unit")

# S18: value v <= 0 at X = 880 + 600 v; rows y=50 and y=190, height 50.
X = lambda v: round(880 + 600 * v, 2)
S18 = {"vi13-s18-b1": (X(log(A["px"])), 50, round(-600 * log(A["px"]), 2), 50),
       "vi13-s18-g1": (X(A["elbo"]), 50, round(600 * A["gap"], 2), 50),
       "vi13-s18-b2": (X(log(B["px"])), 190, round(-600 * log(B["px"]), 2), 50)}
for i, want in S18.items():
    if "--print-s18" in sys.argv:
        print('<rect id="%s" x="%g" y="%g" width="%g" height="%g"/>' % ((i,) + want))
    assert rect(i) == want, (i, rect(i), want)
gx, _, gw, _ = S18["vi13-s18-g1"]
assert abs(gx + gw - S18["vi13-s18-b1"][0]) <= 0.011       # amber ends at ln p (rounding only)
lnp = re.search(r'id="vi13-s18-lnp" x1="([\d.]+)"', deck)
assert lnp and float(lnp.group(1)) == X(log(0.5))
for i, v in (("t1", -1.0), ("t2", -0.5), ("t3", 0.0)):
    t = re.search(r'id="vi13-s18-%s" x1="([\d.]+)"' % i, deck)
    assert t and float(t.group(1)) == X(v), i
ok("S18 bars, dashed ln p line and ticks (-1, -.5, 0) match X = 880 + 600 v")

# ---------- displayed strings ----------
for sx in ("0.916291", "0.223144", "0.693147", "0.192745", "0.500402", "1.609438", "0.798508"):
    assert sx in deck, sx
    assert sx in note, sx
for sx in ("0.117783", "0.105361"):
    assert sx in note, sx
ok("displayed values present in deck and note")

# ---------- control characters ----------
for name, txt in (("deck", deck), ("note", note)):
    bad = [hex(ord(c)) for c in txt if ord(c) < 32 and c not in "\t\n\r"]
    assert not bad, (name, bad[:5])
ok("no C0 control characters in deck or note")

# ---------- structure: IDs, page numbers, timing ----------
ids_deck = re.findall(r"<!-- (S\d\d[a-z]?) — ", deck)
ids_note = re.findall(r"<!-- (S\d\d[a-z]?) — ", note)
assert ids_deck == ids_note, (ids_deck, ids_note)
titles_deck = re.findall(r"<!-- S\d\d[a-z]? — (.*?) -->", deck)
titles_note = re.findall(r"<!-- S\d\d[a-z]? — (.*?) -->", note)
assert titles_deck == titles_note
base = sorted({re.match(r"S\d\d", s_).group(0) for s_ in ids_deck})
assert base == ["S%02d" % i for i in range(1, 39)], base
sid_deck = re.findall(r'<div class="slide[^"]*" data-slide-id="(S\d\d[a-z]?)"', deck)
sid_note = re.findall(r'<article data-slide-id="(S\d\d[a-z]?)"', note)
if sid_deck or sid_note:
    assert sid_deck == ids_deck and sid_note == ids_note
nslides = len(re.findall(r'<div class="slide[ "]', deck))
assert nslides == len(ids_deck), (nslides, len(ids_deck))
assert re.search(r'id="slideNum">1 / %d<' % nslides, deck)
heads = re.findall(r"<h2>(\d+)\. ", note)
assert [int(hh) for hh in heads] == list(range(1, nslides + 1))
paces = re.findall(r'<p class="pace">([^&]+) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', note)
assert len(paces) == nslides
PLAN = {1: .5, 2: 1.5, 3: .5, 4: 2, 5: 2.5, 6: 2.5, 7: 3, 8: 2.5, 9: 3, 10: 2, 11: .5, 12: 2, 13: 3,
        14: 3, 15: 2.5, 16: 3, 17: 2.5, 18: 3, 19: 2.5, 20: 3, 21: .5, 22: 2, 23: 3, 24: 3, 25: 2.5,
        26: 3, 27: 3, 28: 3, 29: .5, 30: 3, 31: 3, 32: 3, 33: 3, 34: 3, 35: 3.5, 36: 2.5, 37: 2.5, 38: 1}
per_row, el, secs = {}, 0.0, {}
for sid, (sec, mn, e) in zip(ids_deck, paces):
    el += float(mn)
    assert isclose(el, float(e), abs_tol=1e-9), (sid, el, e)
    secs[sec] = secs.get(sec, 0) + float(mn)
    k = int(sid[1:3])
    per_row[k] = per_row.get(k, 0) + float(mn)
assert per_row == PLAN, per_row
assert isclose(el, 90.0)
assert secs == {"Opening": 2, "Latent Models": 18, "A Bound and Its Gap": 25,
                "Reconstruction and Rate": 20, "From Bound to Learning": 25}, secs
ok("%d slides, IDs and titles paired with %d note articles, slide counter 1 / %d, row minutes = plan, "
   "elapsed 90 min; sections 2/18/25/20/25" % (nslides, len(ids_note), nslides))

print("ALL CHECKS PASSED")
