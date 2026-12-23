#!/usr/bin/env python3
"""Checks for lecture11-information-bottleneck (deck + note).

Natural logs, nats throughout. Every number shown in the deck or its note is recomputed here:
  * E05 toy law (A, N fair, E ~ Bern(0.1), X = (A, N), Y = A xor E) by exact enumeration of the
    8 latent combinations; p(Y), p(Y|x), h(0.1), v = ln2 - h(0.1), the four candidate encoders
    T = X, A, N, constant: rates, relevances, relevance losses, B_beta, the S10 threshold
    ln2/v = 1.8832..., H(Y|A), H(Y|N), the S22 posteriors b(Y=1|t) and costs d_q, S38 numbers;
  * the relevance identity D_q = H(Y|T) - H(Y|X) = I(X;Y) - I(T;Y) by direct enumeration
    (including the S16/S17 intermediate expectations) on E05 and on random positive finite laws;
  * the stationarity derivatives (S28-S29): the rate and relevance, written as functions of every
    q(t|x) through m, a, b, are differentiated by central finite differences in arbitrary and in
    row-preserving directions and compared with p(x) ln(q/m) and p(x) sum_y p(y|x) ln(b/p(y));
  * the normalized Gibbs form (S26, S32): rows sum to 1, induced m and b are pmfs, and a numerically
    found fixed point satisfies the equation and is stationary in every row-preserving direction;
  * the S35 odds identity and its E05 reading, and the S36 label-swap nonconvexity example;
  * mutation tests: a flipped relevance sign, a frozen marginal m, and a flipped Gibbs exponent
    must all FAIL the same tests;
  * the inline SVG plots (S07, S08, S10): coordinates are regenerated here and must match the deck;
  * structure: slide/note comment IDs, note page numbers, slide counter, per-section and total time.
Run from the topic folder:  python3 checks/check-ib.py
Plain Python 3 (fractions, math, itertools, random); no third-party packages."""
from fractions import Fraction as F
from itertools import product
from math import log, exp, isclose
import os, random, re

ok = lambda msg: print("OK  ", msg)
HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.join(HERE, "..", "lecture11-information-bottleneck.html")
NOTE = os.path.join(HERE, "..", "lecture11-information-bottleneck-note.html")
LN2 = log(2)
rng = random.Random(20261222)


def h(e):
    return -e * log(e) - (1 - e) * log(1 - e)


# ---------- generic finite-law machinery (dicts; p[x][y] joint, q[x][t] encoder) ----------
def marg_x(p):
    return {x: sum(p[x].values()) for x in p}


def marg_y(p):
    ys = next(iter(p.values())).keys()
    return {y: sum(p[x][y] for x in p) for y in ys}


def induced(p, q):
    """m(t), a(y,t), b(y|t) as functions of the (possibly unnormalized) encoder q."""
    px = marg_x(p)
    ts = next(iter(q.values())).keys()
    ys = next(iter(p.values())).keys()
    m = {t: sum(px[x] * q[x][t] for x in p) for t in ts}
    a = {(y, t): sum(p[x][y] * q[x][t] for x in p) for y in ys for t in ts}
    b = {(y, t): (a[y, t] / m[t] if m[t] > 0 else None) for y in ys for t in ts}
    return m, a, b


def rate(p, q):
    """I(X;T) = sum p(x) q ln q - sum m ln m  (same function off the simplex)."""
    px = marg_x(p)
    m, _, _ = induced(p, q)
    s = sum(px[x] * q[x][t] * log(q[x][t]) for x in p for t in q[x] if q[x][t] > 0)
    return s - sum(m[t] * log(m[t]) for t in m if m[t] > 0)


def relevance(p, q):
    """I(T;Y) = sum a ln a - sum m ln m - sum a ln p(y)  (same function off the simplex)."""
    py = marg_y(p)
    m, a, _ = induced(p, q)
    s = sum(a[k] * log(a[k]) for k in a if a[k] > 0)
    s -= sum(m[t] * log(m[t]) for t in m if m[t] > 0)
    s -= sum(a[y, t] * log(py[y]) for (y, t) in a if a[y, t] > 0)
    return s


def mi_joint(J):
    """MI of a joint dict {(u,w): P} by definition."""
    pu, pw = {}, {}
    for (u, w), v in J.items():
        pu[u] = pu.get(u, 0) + v
        pw[w] = pw.get(w, 0) + v
    return sum(v * log(v / (pu[u] * pw[w])) for (u, w), v in J.items() if v > 0)


def cond_ent(J):
    """H(W|U) for a joint dict {(u,w): P}."""
    pu = {}
    for (u, w), v in J.items():
        pu[u] = pu.get(u, 0) + v
    return -sum(v * log(v / pu[u]) for (u, w), v in J.items() if v > 0)


def kl(P, Q):
    return sum(P[k] * log(P[k] / Q[k]) for k in P if P[k] > 0)


def joints(p, q):
    """(X,T), (T,Y), (X,Y), (T,Y as (t,y)) joints under P = p(x,y) q(t|x)."""
    XT, TY, XY = {}, {}, {}
    for x in p:
        for y in p[x]:
            XY[x, y] = p[x][y]
            for t in q[x]:
                w = p[x][y] * q[x][t]
                XT[x, t] = XT.get((x, t), 0) + w
                TY[t, y] = TY.get((t, y), 0) + w
    return XT, TY, XY


def Dq_direct(p, q):
    """D_q = sum_{x,t} p(x) q(t|x) D(p(Y|x) || b(Y|t)), zero-weight pairs ignored."""
    px = marg_x(p)
    _, _, b = induced(p, q)
    s = 0.0
    for x in p:
        for t in q[x]:
            w = px[x] * q[x][t]
            if w == 0:
                continue
            s += w * sum((p[x][y] / px[x]) * log((p[x][y] / px[x]) / b[y, t])
                         for y in p[x] if p[x][y] > 0)
    return s


def dq(p, q):
    px = marg_x(p)
    _, _, b = induced(p, q)
    return {(x, t): sum((p[x][y] / px[x]) * log((p[x][y] / px[x]) / b[y, t]) for y in p[x])
            for x in p for t in q[x]}


def check_relevance_identity(p, q, tag):
    XT, TY, XY = joints(p, q)
    D = Dq_direct(p, q)
    HYX = cond_ent(XY)
    HYT = cond_ent(TY)
    IXY, ITY = mi_joint(XY), mi_joint(TY)
    assert isclose(D, HYT - HYX, abs_tol=1e-12), (tag, D, HYT - HYX)
    assert isclose(D, IXY - ITY, abs_tol=1e-12), (tag, D, IXY - ITY)
    # S16: D_q = E_P ln p(Y|X) - E_P ln b(Y|T), both under P = p(x,y) q(t|x)
    px = marg_x(p)
    _, _, b = induced(p, q)
    E1 = sum(p[x][y] * q[x][t] * log(p[x][y] / px[x]) for x in p for y in p[x] for t in q[x]
             if p[x][y] * q[x][t] > 0)
    E2 = sum(p[x][y] * q[x][t] * log(b[y, t]) for x in p for y in p[x] for t in q[x]
             if p[x][y] * q[x][t] > 0)
    assert isclose(D, E1 - E2, abs_tol=1e-12), tag
    # S17: the two averages collapse to -H(Y|X) and -H(Y|T)
    assert isclose(E1, -HYX, abs_tol=1e-12) and isclose(E2, -HYT, abs_tol=1e-12), tag
    # S18 optional chain-rule form: D_q = I(X;Y|T)
    IXY_T = 0.0
    m, _, _ = induced(p, q)
    for x in p:
        for y in p[x]:
            for t in q[x]:
                w = p[x][y] * q[x][t]
                if w > 0:
                    pxt = XT[x, t]
                    IXY_T += w * log(w * m[t] / (pxt * TY[t, y]))
    assert isclose(D, IXY_T, abs_tol=1e-12), tag
    # rate identity check: rate() equals I(X;T) by definition on the simplex
    assert isclose(rate(p, q), mi_joint(XT), abs_tol=1e-12), tag
    assert isclose(relevance(p, q), ITY, abs_tol=1e-12), tag
    return D


# ---------- E05: the toy law ----------
B2 = (0, 1)
eps = F(1, 10)
pj = {}  # p[(a,n)][y]
for A, N, E in product(B2, B2, B2):
    w = F(1, 2) * F(1, 2) * (eps if E else 1 - eps)
    x = (A, N)
    pj.setdefault(x, {0: F(0), 1: F(0)})
    pj[x][A ^ E] += w
assert sum(sum(r.values()) for r in pj.values()) == 1
for (a, n), r in pj.items():
    assert r[a] == F(9, 40) and r[1 - a] == F(1, 40)  # p(x,y) = (1/4)(0.9 or 0.1)
pyE = marg_y(pj)
assert pyE == {0: F(1, 2), 1: F(1, 2)}  # p(Y) uniform
for (a, n), r in pj.items():
    assert r[a] / sum(r.values()) == F(9, 10)  # p(Y=A|A,N) = 0.9 for both N
pE = {x: {y: float(v) for y, v in r.items()} for x, r in pj.items()}  # float copy
ok("E05 joint: p(x,y) = 9/40 or 1/40; p(Y) uniform; p(Y=A|A,N) = 0.9 for both N")

hb = h(0.1)
v = LN2 - hb
assert abs(hb - 0.3250829734) < 1e-10 and abs(v - 0.3680642072) < 1e-10
XT, TY, XY = joints(pE, {x: {0: 1.0} for x in pE})
assert isclose(cond_ent(XY), hb) and isclose(mi_joint(XY), v)
ok("h(0.1) = %.10f, H(Y|X) = h(0.1), I(X;Y) = v = ln2 - h(0.1) = %.10f" % (hb, v))

enc = {
    "X": {x: {t: (1.0 if t == x else 0.0) for t in pE} for x in pE},
    "A": {x: {t: (1.0 if t == x[0] else 0.0) for t in B2} for x in pE},
    "N": {x: {t: (1.0 if t == x[1] else 0.0) for t in B2} for x in pE},
    "const": {x: {0: 1.0} for x in pE},
}
want = {"X": (log(4), v, 0.0), "A": (LN2, v, 0.0), "N": (LN2, 0.0, v), "const": (0.0, 0.0, v)}
for k, qk in enc.items():
    XT, TY, XY = joints(pE, qk)
    R, Rel = mi_joint(XT), mi_joint(TY)
    D = check_relevance_identity(pE, qk, "E05-" + k)
    assert isclose(R, want[k][0], abs_tol=1e-12) and isclose(Rel, want[k][1], abs_tol=1e-12), k
    assert isclose(D, want[k][2], abs_tol=1e-12), k
_, TYA, _ = joints(pE, enc["A"])
_, TYN, _ = joints(pE, enc["N"])
assert isclose(cond_ent(TYA), hb) and isclose(cond_ent(TYN), LN2)
ok("candidates X, A, N, const: rates ln4, ln2, ln2, 0; relevances v, v, 0, 0; losses 0, 0, v, v; "
   "H(Y|A) = h(0.1), H(Y|N) = ln2")

thr = LN2 / v
assert abs(thr - 1.8832235438) < 1e-9
Bc = lambda k, beta: want[k][0] - beta * want[k][1]
for beta in [0, 0.5, 1, 1.5, 1.88, 1.89, 2, 3, 4, 10]:
    assert Bc("A", beta) < Bc("X", beta) and isclose(Bc("A", beta) - Bc("X", beta), -LN2)
    assert Bc("N", beta) > Bc("const", beta)
    assert (Bc("A", beta) < Bc("const", beta)) == (beta > thr)
assert abs(log(4) / v - 3.7664470876) < 1e-9
ok("S10: A - X = -ln2 for every beta; A beats constant iff beta > ln2/v = %.10f; X crosses 0 at %.4f"
   % (thr, log(4) / v))

# S22: posteriors and costs
mA, aA, bA = induced(pE, enc["A"])
assert isclose(bA[1, 0], 0.1) and isclose(bA[1, 1], 0.9)
assert all(isclose(c, 0, abs_tol=1e-12) for (x, t), c in dq(pE, enc["A"]).items()
           if enc["A"][x][t] > 0)  # positive-weight pairs only
for k in ("N", "const"):
    _, _, bk = induced(pE, enc[k])
    assert all(isclose(bk[1, t], 0.5) for t in enc[k][(0, 0)])
    assert all(isclose(c, v) for c in dq(pE, enc[k]).values())
ok("S22: b(Y=1|t) = 0.1/0.9 for T=A (d_q = 0); 0.5 for T=N and constant (d_q = v for every x)")

# S35 reading on E05: m = (1/2, 1/2), b from T = A; x with a = 1
dmis = kl({0: 0.1, 1: 0.9}, {0: 0.9, 1: 0.1})
assert isclose(dmis, 0.8 * log(9)) and abs(dmis - 1.7578) < 5e-5
assert abs(exp(2 * dmis) - 33.6) < 0.05
ok("S35 reading: D(Bern(0.9)||Bern(0.1)) = 0.8 ln 9 = %.4f; odds e^{2*%.4f} = %.1f at beta = 2"
   % (dmis, dmis, exp(2 * dmis)))

# S38: T = A keeps the label posterior but not N
XTA, _, _ = joints(pE, enc["A"])
assert isclose(cond_ent({(t, x): w for (x, t), w in XTA.items()}), LN2)  # H(X|T) = ln 2
best_err = sum(max(w for (x, t), w in XTA.items() if t == tt) for tt in B2)
assert isclose(1 - best_err, 0.5)  # best guess of X from T wrong half the time
assert isclose(sum(min(bA[0, t], bA[1, t]) * mA[t] for t in B2), 0.1)  # Bayes label error 0.1
ok("S38: H(X|T=A) = ln2, best X-guess error 1/2, Bayes label error from T=A still 0.1")


# ---------- random positive finite laws ----------
def rand_law(nx, ny):
    w = {x: {y: rng.uniform(0.2, 1.0) for y in range(ny)} for x in range(nx)}
    s = sum(sum(r.values()) for r in w.values())
    return {x: {y: w[x][y] / s for y in w[x]} for x in w}


def rand_enc(nx, nt):
    q = {}
    for x in range(nx):
        r = [rng.uniform(0.1, 1.0) for _ in range(nt)]
        q[x] = {t: r[t] / sum(r) for t in range(nt)}
    return q


for trial in range(5):
    p = rand_law(4, 3)
    q = rand_enc(4, 3)
    check_relevance_identity(p, q, "random-%d" % trial)
ok("relevance identity (S16-S18, incl. I(X;Y|T) form) on 5 random positive 4x3x3 laws")


# ---------- derivatives (S28-S29) ----------
def grad_rate(p, q):
    px = marg_x(p)
    m, _, _ = induced(p, q)
    return {(x, t): px[x] * log(q[x][t] / m[t]) for x in p for t in q[x]}


def grad_rel(p, q, sign=1):
    px, py = marg_x(p), marg_y(p)
    _, _, b = induced(p, q)
    return {(x, t): px[x] * sum((p[x][y] / px[x]) * sign * log(b[y, t] / py[y]) for y in p[x])
            for x in p for t in q[x]}


def grad_rate_m_frozen(p, q):
    """WRONG: differentiate sum p q ln q - sum m ln m with m frozen: p(x)(ln q + 1)."""
    px = marg_x(p)
    return {(x, t): px[x] * (log(q[x][t]) + 1) for x in p for t in q[x]}


def grad_rate_m_frozen_ratio(p, q):
    """Differentiate sum p q ln(q/m) with m frozen: p(x)(ln(q/m) + 1) -- off by x-only p(x)."""
    px = marg_x(p)
    m, _, _ = induced(p, q)
    return {(x, t): px[x] * (log(q[x][t] / m[t]) + 1) for x in p for t in q[x]}


def grad_rel_m_frozen(p, q):
    """WRONG: differentiate sum a ln a - sum m ln m - sum a ln p(y) with m frozen."""
    px, py = marg_x(p), marg_y(p)
    m, a, _ = induced(p, q)
    return {(x, t): sum(p[x][y] * (log(a[y, t]) + 1 - log(py[y])) for y in p[x])
            for x in p for t in q[x]}


def shift(q, d, s):
    return {x: {t: q[x][t] + s * d[x, t] for t in q[x]} for x in q}


def fd(fun, p, q, d, step=1e-6):
    return (fun(p, shift(q, d, step)) - fun(p, shift(q, d, -step))) / (2 * step)


def directions(q, row_preserving):
    d = {(x, t): rng.uniform(-1, 1) for x in q for t in q[x]}
    if row_preserving:
        for x in q:
            mu = sum(d[x, t] for t in q[x]) / len(q[x])
            for t in q[x]:
                d[x, t] -= mu
    return d


def matches(fun, g, p, q, row_preserving, n=6, tol=1e-6):
    for _ in range(n):
        d = directions(q, row_preserving)
        if abs(fd(fun, p, q, d) - sum(g[k] * d[k] for k in d)) > tol:
            return False
    return True


p = rand_law(4, 3)
q = rand_enc(4, 3)
for rp in (False, True):
    assert matches(rate, grad_rate(p, q), p, q, rp)
    assert matches(relevance, grad_rel(p, q), p, q, rp)
ok("dI(X;T)/dq(t|x) = p(x) ln(q/m) and dI(T;Y)/dq(t|x) = p(x) sum_y p(y|x) ln(b/p(y)): "
   "central differences agree in arbitrary and in row-preserving directions (m, a, b move with q)")

# mutations must FAIL
assert not matches(relevance, grad_rel(p, q, sign=-1), p, q, True)
assert not matches(rate, grad_rate_m_frozen(p, q), p, q, True)
assert not matches(relevance, grad_rel_m_frozen(p, q), p, q, True)
assert not matches(rate, grad_rate_m_frozen_ratio(p, q), p, q, False)
# ...while this last one differs from the truth only by the x-only term p(x), which a
# row-preserving direction cannot see (the multiplier absorbs it): documented, not hidden.
assert matches(rate, grad_rate_m_frozen_ratio(p, q), p, q, True)
ok("mutations FAIL: flipped relevance sign; m frozen in sum m ln m (rate and relevance); "
   "m frozen in ln(q/m) fails off the simplex (its error p(x) is x-only)")


# ---------- Gibbs form (S26, S32) and a fixed point ----------
def gibbs(p, q, beta, sign=1):
    m, _, _ = induced(p, q)
    d = dq(p, q)
    out = {}
    for x in p:
        w = {t: m[t] * exp(-sign * beta * d[x, t]) for t in q[x]}
        Z = sum(w.values())
        out[x] = {t: w[t] / Z for t in w}
    return out


beta = 3.0
# a positive 5x3 law where y mostly follows x mod 3 (random masses), so that at beta = 3
# the iteration below finds a fixed point that is NOT the trivial "T independent of X" one
_w = {x: rng.uniform(0.5, 1.0) for x in range(5)}
_s = sum(_w.values())
p = {x: {y: _w[x] / _s * (0.8 if y == x % 3 else 0.1) for y in range(3)} for x in range(5)}
q = rand_enc(5, 3)
g1 = gibbs(p, q, beta)
for x in g1:
    assert isclose(sum(g1[x].values()), 1.0) and min(g1[x].values()) > 0
m1, a1, b1 = induced(p, g1)
assert isclose(sum(m1.values()), 1.0)
assert all(isclose(sum(b1[y, t] for y in range(3)), 1.0) for t in m1)
# one update from an arbitrary q is generally NOT a fixed point
assert max(abs(gibbs(p, g1, beta)[x][t] - g1[x][t]) for x in g1 for t in g1[x]) > 1e-4
ok("Gibbs update: rows sum to 1, all entries > 0, induced m and b(.|t) are pmfs; one update is not a fixed point")

qq = {x: {t: (5.0 if t == x % 3 else 1.0) / 7.0 for t in range(3)} for x in range(5)}
for it in range(20000):
    nq = gibbs(p, qq, beta)
    delta = max(abs(nq[x][t] - qq[x][t]) for x in qq for t in qq[x])
    qq = nq
    if delta < 1e-14:
        break
assert delta < 1e-12
assert min(min(r.values()) for r in qq.values()) > 1e-8  # interior
# nontrivial: rows differ, so T depends on X (the trivial fixed point q = m is tested at S36)
assert max(abs(qq[x][t] - qq[0][t]) for x in qq for t in qq[x]) > 0.1
m, _, _ = induced(p, qq)
d = dq(p, qq)
resid = max(abs(qq[x][t] - m[t] * exp(-beta * d[x, t]) / sum(m[s] * exp(-beta * d[x, s]) for s in qq[x]))
            for x in qq for t in qq[x])
assert resid < 1e-12
Bfun = lambda p_, q_: rate(p_, q_) - beta * relevance(p_, q_)
for _ in range(6):
    dd = directions(qq, True)
    assert abs(fd(Bfun, p, qq, dd)) < 1e-6
# the analytic gradient of B is row-constant at the fixed point (= -lambda(x))
gB = {k: grad_rate(p, qq)[k] - beta * grad_rel(p, qq)[k] for k in grad_rate(p, qq)}
assert all(max(gB[x, t] for t in qq[x]) - min(gB[x, t] for t in qq[x]) < 1e-9 for x in qq)
# mutation: the flipped exponent is not satisfied by this fixed point
flip = gibbs(p, qq, beta, sign=-1)
assert max(abs(flip[x][t] - qq[x][t]) for x in qq for t in qq[x]) > 1e-3
ok("nontrivial interior fixed point found (%d iterations; no convergence claim): residual %.1e, row-preserving derivative of "
   "B_beta ~ 0, gradient row-constant; flipped exponent FAILS" % (it + 1, resid))

# S35 odds identity at the fixed point (Z cancels)
for x in qq:
    lhs = qq[x][1] / qq[x][0]
    rhs = (m[1] / m[0]) * exp(-beta * (d[x, 1] - d[x, 0]))
    assert isclose(lhs, rhs, rel_tol=1e-9)
ok("S35 odds q(t1|x)/q(t0|x) = (m1/m0) exp[-beta (d1 - d0)] at the fixed point")

# S36: label swap -> nonconvexity on E05 at beta = 4
e_ = 0.01
q1 = {x: {t: (1 - e_ if t == x[0] else e_) for t in B2} for x in pE}
q2 = {x: {t: q1[x][1 - t] for t in B2} for x in pE}
qm = {x: {t: 0.5 * (q1[x][t] + q2[x][t]) for t in B2} for x in pE}
B4 = lambda q_: rate(pE, q_) - 4 * relevance(pE, q_)
assert isclose(B4(q1), B4(q2)) and isclose(B4(qm), 0.0, abs_tol=1e-12)
assert B4(qm) > 0.5 * (B4(q1) + B4(q2))
ok("S36: swapping cluster labels keeps B_4 = %.4f; their average (T independent of X) has B_4 = 0: not convex"
   % B4(q1))

# S36: T independent of X (q = m) solves the Gibbs equation at every beta, yet at beta = 4
# the soft-A encoder q1 has lower B: a fixed point is not a certificate of a minimum
for bt in [0.0, 0.5, 1.0, 2.0, 4.0, 10.0]:
    gq = gibbs(pE, qm, bt)
    assert max(abs(gq[x][t] - qm[x][t]) for x in qm for t in qm[x]) < 1e-12, bt
assert B4(q1) < 0 < 1e-12 + B4(qm)
ok("S36: q(t|x) = m(t) is a Gibbs fixed point for every beta tested (B = 0); soft-A has B_4 = %.4f < 0"
   % B4(q1))

# ---------- SVG plots ----------
deck = open(DECK, encoding="utf-8").read()

# S36 main slide states the comparison value
assert "%.4f" % B4(q1) == "-0.7662"
assert r"q(T{=}A\mid X) = 0.99$ gives $\mathcal B_4 \approx -0.7662$" in deck
ok("S36 slide: B_4 = 0 for q = m versus -0.7662 for q(T=A|X) = 0.99")

# No stray C0 control characters (e.g. a backspace from an unescaped \b) in deck or note
for f_ in (DECK, NOTE):
    assert not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", open(f_, encoding="utf-8").read()), f_
ok("no C0 control characters in deck or note")


def attr(id_, name):
    m_ = re.search(r'id="%s"[^>]*?\b%s="([-\d.]+)"' % (id_, name), deck)
    assert m_, (id_, name)
    return float(m_.group(1))


# S07: bars of p(Y=1|x); baseline y = 220, height = 180 * value
for i, (a_, n_) in enumerate([(0, 0), (0, 1), (1, 0), (1, 1)]):
    val = float(pj[(a_, n_)][1] / sum(pj[(a_, n_)].values()))
    assert abs(attr("ib11-pb%d" % i, "height") - 180 * val) < 0.06
    assert abs(attr("ib11-pb%d" % i, "y") - (220 - 180 * val)) < 0.06
ok("S07 bars: p(Y=1|x) = 0.1, 0.1, 0.9, 0.9 drawn at 180 px per unit")

# S08: bars; baseline y = 250, 140 px per nat
bars = {"ib11-rX": log(4), "ib11-rA": LN2, "ib11-vX": v, "ib11-vA": v}
for k, val in bars.items():
    assert abs(attr(k, "height") - 140 * val) < 0.06, k
    assert abs(attr(k, "y") - (250 - 140 * val)) < 0.06, k
ok("S08 bars: ln4, ln2, v, v drawn at 140 px per nat")

# S10: lines; X = 100 + 240 beta, Y = 30 + 120 (1.4 - cost)
Xm = lambda b_: 100 + 240 * b_
Ym = lambda c_: 30 + 120 * (1.4 - c_)
for k in ("X", "A", "N", "const"):
    i_ = "ib11-c" + k
    assert abs(attr(i_, "x1") - Xm(0)) < 0.06 and abs(attr(i_, "x2") - Xm(3)) < 0.06, k
    assert abs(attr(i_, "y1") - Ym(Bc(k, 0))) < 0.06 and abs(attr(i_, "y2") - Ym(Bc(k, 3))) < 0.06, k
assert abs(attr("ib11-cstar", "cx") - Xm(thr)) < 0.06 and abs(attr("ib11-cstar", "cy") - Ym(0)) < 0.06
ok("S10 cost lines for X, A, N, constant over beta in [0, 3] and the crossing at beta = %.3f" % thr)
if os.environ.get("EMIT"):
    for k in ("X", "A", "N", "const"):
        print(k, "x1=%.1f y1=%.1f x2=%.1f y2=%.1f" % (Xm(0), Ym(Bc(k, 0)), Xm(3), Ym(Bc(k, 3))))
    print("star", "%.1f %.1f" % (Xm(thr), Ym(0)))
    for k, val in bars.items():
        print(k, "y=%.1f height=%.1f" % (250 - 140 * val, 140 * val))

# ---------- structure: IDs, page numbers, timing ----------
ids_deck = re.findall(r"<!-- (S\d\d[a-z]?\d?) — ", deck)
note = open(NOTE, encoding="utf-8").read()
ids_note = re.findall(r"<!-- (S\d\d[a-z]?\d?) — ", note)
assert ids_deck == ids_note, (ids_deck, ids_note)
base = sorted({re.match(r"S\d\d", s).group(0) for s in ids_deck})
assert base == ["S%02d" % i for i in range(1, 41)], base
nslides = len(re.findall(r'<div class="slide[ "]', deck))
assert nslides == len(ids_deck)
assert re.search(r'id="slideNum">1 / %d<' % nslides, deck)
heads = re.findall(r"<h2>(\d+)\. ", note)
assert [int(x) for x in heads] == list(range(1, nslides + 1))
paces = re.findall(r'<p class="pace">([^&]+) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', note)
assert len(paces) == nslides
plan_rows = {1: 1, 2: 1, 3: .5, 4: 2, 5: 3, 6: 3, 7: 3, 8: 3, 9: 3, 10: 3, 11: 1.5, 12: .5, 13: 2, 14: 2,
             15: 2, 16: 3, 17: 3, 18: 2, 19: 2, 20: 3, 21: 2, 22: 2.5, 23: .5, 24: 2, 25: 2, 26: 2, 27: 1,
             28: 4, 29: 4, 30: 3, 31: 4, 32: 3, 33: 3, 34: 1, 35: 3, 36: 1.5, 37: .5, 38: 3.5, 39: 3, 40: 1}
el, secs, rows = 0.0, {}, {}
for sid, (sec, mm, e) in zip(ids_deck, paces):
    el += float(mm)
    assert isclose(el, float(e), abs_tol=1e-9), (sid, el, e)
    secs[sec.strip()] = secs.get(sec.strip(), 0) + float(mm)
    r_ = int(sid[1:3])
    rows[r_] = rows.get(r_, 0) + float(mm)
assert all(isclose(rows[k], plan_rows[k]) for k in plan_rows), rows
assert isclose(el, 90.0)
assert secs == {"Opening": 2, "Task-aware compression": 22, "Relevance loss": 24,
                "Encoder self-consistency": 34, "What compression keeps": 8}, secs
ok("%d slides, IDs paired with note articles, page numbers 1..%d, slide counter, every plan row's minutes, "
   "blocks 2/22/24/34/8, total 90 min" % (nslides, nslides))

print("ALL CHECKS PASSED")
