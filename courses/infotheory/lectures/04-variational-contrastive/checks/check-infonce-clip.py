#!/usr/bin/env python3
"""Checks for lecture10-infonce-clip (InfoNCE and CLIP), natural logs / nats.

Run from courses/infotheory/lectures/04-variational-contrastive/:
    python3 checks/check-infonce-clip.py
Plain Python only (fractions + math). Deterministic: no random numbers.
Every number shown on the slides or in the note is asserted here. Numerical
checks supplement the proofs on the slides; they never replace them.
"""
import itertools
import math
import os
import re
from fractions import Fraction as F

ln = math.log
TOL = 1e-12
n_checks = 0


def ok(cond, msg):
    global n_checks
    assert cond, msg
    n_checks += 1


def close(a, b, msg, tol=1e-9):
    ok(abs(a - b) <= tol, f"{msg}: {a!r} vs {b!r}")


def hb(p):
    return -p * ln(p) - (1 - p) * ln(1 - p)


# ---------------------------------------------------------------------------
# Finite candidate experiment (E07/E08), exact enumeration for any finite model
# ---------------------------------------------------------------------------
class Model:
    """Finite alphabets, joint pxy[x][y] > 0."""

    def __init__(self, pxy):
        self.pxy = pxy
        self.X = range(len(pxy))
        self.Y = range(len(pxy[0]))
        self.px = [sum(row) for row in pxy]
        self.py = [sum(pxy[x][y] for x in self.X) for y in self.Y]
        ok(all(v > 0 for row in pxy for v in row), "finite-positive joint")
        ok(abs(sum(self.px) - 1) < TOL, "joint normalized")

    def cond(self, y, x):
        return self.pxy[x][y] / self.px[x]

    def r(self, x, y):
        return self.pxy[x][y] / (self.px[x] * self.py[y])

    def mi(self):
        return sum(self.pxy[x][y] * ln(self.r(x, y)) for x in self.X for y in self.Y)


def experiment(m, K, f):
    """Enumerate (J, Z) with Z = (X, Y_1..Y_K). Returns a dict of quantities."""
    I = m.mi()
    H_JZ = 0.0          # H(J|Z) under the actual joint P
    D_MQ0 = 0.0         # D(M || Q0)
    L = 0.0             # L_K(f) = E_P[-ln q_f(J|Z)]
    EM_D = 0.0          # E_M D(pi(.|Z) || q_f(.|Z))
    E_lnrJ = 0.0        # E_P ln r_J
    E_lnKpi = 0.0       # E_P ln(K pi_J)
    E_lnrbar = 0.0      # E_P ln rbar(Z)
    E_P_rJ = 0.0        # E_P r_J  (not 1 in general)
    E_Q0_rbar = 0.0     # E_Q0 rbar  (= 1)
    totP = 0.0
    totQ0 = 0.0
    for x in m.X:
        for ys in itertools.product(m.Y, repeat=K):
            Q0 = m.px[x]
            for y in ys:
                Q0 *= m.py[y]
            rs = [m.r(x, y) for y in ys]
            rbar = sum(rs) / K
            M = Q0 * rbar
            pi = [rj / (K * rbar) for rj in rs]
            # Bayes from the definition of the experiment (not from the formula):
            joint = []
            for j in range(K):
                p = m.px[x] / K
                for l, y in enumerate(ys):
                    p *= m.cond(y, x) if l == j else m.py[y]
                joint.append(p)
                close(p, Q0 * rs[j] / K, "P(J=j,Z=z)=Q0(z) r_j/K")
            close(sum(joint), M, "M(z)=Q0(z) rbar(z)")
            for j in range(K):
                close(joint[j] / M, pi[j], "pi_j = r_j / sum_l r_l")
            fs = [f(x, y) for y in ys]
            mx = max(fs)
            Zf = sum(math.exp(v - mx) for v in fs)
            q = [math.exp(v - mx) / Zf for v in fs]
            totP += M
            totQ0 += Q0
            E_Q0_rbar += Q0 * rbar
            D_MQ0 += M * ln(M / Q0)
            EM_D += M * sum(pi[j] * ln(pi[j] / q[j]) for j in range(K))
            for j in range(K):
                pj = joint[j]
                H_JZ += -pj * ln(pi[j])
                L += -pj * ln(q[j])
                E_lnrJ += pj * ln(rs[j])
                E_lnKpi += pj * ln(K * pi[j])
                E_lnrbar += pj * ln(rbar)
                E_P_rJ += pj * rs[j]
    close(totP, 1.0, "actual law P sums to 1")
    close(totQ0, 1.0, "Q0 sums to 1")
    close(E_Q0_rbar, 1.0, "E_Q0 rbar = 1")
    close(E_lnrJ, I, "E_P ln r_J = I(X;Y)")
    close(E_lnKpi, ln(K) - H_JZ, "E_P ln(K pi_J) = ln K - H(J|Z)")
    close(E_lnrbar, D_MQ0, "E_P ln rbar = D(M||Q0)")
    close(I, ln(K) - H_JZ + D_MQ0, "I = ln K - H(J|Z) + D(M||Q0)")
    close(L, H_JZ + EM_D, "L_K(f) = H(J|Z) + E_M D(pi||q_f)")
    close(I - (ln(K) - L), D_MQ0 + EM_D, "two-gap identity")
    ok(D_MQ0 >= -TOL and EM_D >= -TOL, "both gaps nonnegative")
    return dict(I=I, H=H_JZ, D=D_MQ0, L=L, EMD=EM_D, bound=ln(K) - L, E_P_rJ=E_P_rJ)


# ---------------------------------------------------------------------------
# E09 binary source: X fair, Y = X xor N, N ~ Bern(1/4)
# ---------------------------------------------------------------------------
pxy_bin = [[3 / 8, 1 / 8], [1 / 8, 3 / 8]]
mb = Model(pxy_bin)
close(mb.r(0, 0), 1.5, "r = 3/2 on agreement")
close(mb.r(0, 1), 0.5, "r = 1/2 on disagreement")
I_bin = mb.mi()
close(I_bin, ln(2) - hb(0.25), "I = ln2 - h_b(1/4)")
close(I_bin, 0.1308120359, "I = 0.130812 nats")
close(I_bin / ln(2), 0.1887218755, "I = 0.188722 bits")
close(hb(0.25), 0.5623351446, "H(Y|X) = h_b(1/4) nats")
close(I_bin * 2 / 2, 0.130812, "rounded I (slides)", tol=5e-7)

# S11: K=2 posteriors from Bayes
pi_eq = mb.r(0, 0) / (mb.r(0, 0) + mb.r(0, 0))
pi_match = mb.r(0, 0) / (mb.r(0, 0) + mb.r(0, 1))
close(pi_eq, 0.5, "equal candidate values: posterior 1/2")
close(pi_match, 0.75, "candidate matching x: posterior 3/4")
close(mb.cond(0, 0), 0.75, "p_{Y|X}(x|x) = 3/4 (contrast on S11)")

# S08, S21: K=2 critics on the binary source
uniform = lambda x, y: 0.0
opt = lambda x, y: ln(mb.r(x, y))
opt_shift = lambda x, y: ln(mb.r(x, y)) + (7.0 if x == 0 else -3.0)   # + c(x)
arb = lambda x, y: 0.9 * (x == y) - 0.4 * y + 0.2 * x                 # arbitrary finite critic
wrong = lambda x, y: -4.0 * (x == y)                                   # confident and wrong

res_u = experiment(mb, 2, uniform)
close(res_u["L"], ln(2), "uniform critic: L = ln K")
close(res_u["bound"], 0.0, "uniform critic: bound 0")

res_o = experiment(mb, 2, opt)
close(res_o["EMD"], 0.0, "optimal critic: critic gap 0")
close(res_o["L"], 0.5 * ln(2) + 0.5 * hb(0.25), "L* = 1/2 ln2 + 1/2 h_b(1/4)")
close(res_o["L"], 0.6277411626, "L* = 0.627741")
close(res_o["bound"], 0.0654060180, "bound = 0.065406")
close(res_o["bound"], I_bin / 2, "bound = I/2 exactly")
close(res_o["D"], 0.0654060180, "batch KL gap = 0.065406")
close(res_o["H"], res_o["L"], "optimal loss = H(J|Z)")

res_s = experiment(mb, 2, opt_shift)
close(res_s["L"], res_o["L"], "f* + c(x) has the same loss (c cancels)")
close(res_s["EMD"], 0.0, "f* + c(x): critic gap 0")

res_a = experiment(mb, 2, arb)
ok(res_a["EMD"] > 1e-6, "arbitrary critic has a positive critic gap")
ok(res_a["L"] > res_o["L"], "arbitrary critic loses more than optimum")

res_w = experiment(mb, 2, wrong)
ok(res_w["bound"] < 0, "wrong-confident critic: negative bound value")

# S15 caution: unit mean holds under Q0 only
close(res_o["E_P_rJ"], 1.25, "E_P r_J = 5/4 in the binary example")

# S21: agreement probability and the half-entropy formula, by direct enumeration
p_agree = sum(mb.px[x] * mb.cond(y, x) * mb.py[y] for x in mb.X for y in mb.Y)
close(p_agree, 0.5, "candidate values agree with probability 1/2")

# K = 3 on the same source (identities only; no K-limit claim)
for f in (uniform, opt, arb):
    experiment(mb, 3, f)

# ---------------------------------------------------------------------------
# Nonuniform marginals (E09 note example) and a second nonuniform p_X model
# ---------------------------------------------------------------------------
pY_X0, pY_X1 = (0.6, 0.4), (0.8, 0.2)
mn = Model([[0.5 * pY_X0[0], 0.5 * pY_X0[1]], [0.5 * pY_X1[0], 0.5 * pY_X1[1]]])
close(mn.py[0], 0.7, "p_Y = (.7, .3)")
r00, r01 = mn.r(0, 0), mn.r(0, 1)
close(r00, 6 / 7, "r(0,0) = 6/7")
close(r01, 4 / 3, "r(0,1) = 4/3")
ok(F(6, 7) / (F(6, 7) + F(4, 3)) == F(9, 23), "index posterior 9/23 (exact)")
ok(F(4, 3) / (F(6, 7) + F(4, 3)) == F(14, 23), "index posterior 14/23 (exact)")
close(r00 / (r00 + r01), 9 / 23, "index posterior (9/23, 14/23)")
for f in (uniform, lambda x, y: ln(mn.r(x, y)), arb):
    for K in (2, 3):
        experiment(mn, K, f)
mn2 = Model([[0.12, 0.18], [0.49, 0.21]])   # p_X = (.3, .7), nonuniform p_Y too
for f in (uniform, lambda x, y: ln(mn2.r(x, y)), arb, wrong):
    for K in (2, 3):
        experiment(mn2, K, f)
mn3 = Model([[0.2, 0.05, 0.05], [0.1, 0.3, 0.3]])  # 2 x 3 alphabet
for f in (uniform, lambda x, y: ln(mn3.r(x, y)), arb):
    experiment(mn3, 2, f)
r_opt = experiment(mn3, 2, lambda x, y: ln(mn3.r(x, y)))
close(r_opt["EMD"], 0.0, "optimal critic removes only the critic gap (2x3 model)")
ok(r_opt["D"] > 1e-6, "batch KL gap stays positive at K=2 (2x3 model)")

# ---------------------------------------------------------------------------
# S08: unbounded cross-entropy
# ---------------------------------------------------------------------------
close(-ln(math.exp(-4) / (math.exp(-4) + 1)), ln(1 + math.exp(4)), "single event loss")
close(ln(1 + math.exp(4)), 4.0181499279, "ln(1+e^4) = 4.018")
ok(ln(1 + math.exp(4)) > ln(2), "event loss exceeds ln 2")
close(ln(2), 0.6931471806, "ln 2")
mi_ind = Model([[0.25, 0.25], [0.25, 0.25]])
prev = None
for Mv in (0.0, 2.0, 10.0, 40.0):
    fM = lambda x, y, Mv=Mv: Mv * (y == 1)
    res = experiment(mi_ind, 2, fM)
    formula = 0.5 * ln(2) + 0.25 * ln(1 + math.exp(Mv)) + 0.25 * ln(1 + math.exp(-Mv))
    close(res["L"], formula, f"population L_2(f_M), M={Mv}")
    close(res["I"], 0.0, "independent pair: I = 0")
    if prev is not None:
        ok(res["L"] > prev, "L_2(f_M) increases with M")
    prev = res["L"]
ok(prev > 10.0, "L_2(f_M) exceeds 10 nats at M = 40 (unbounded)")
f10 = 0.5 * ln(2) + 0.25 * ln(1 + math.exp(10)) + 0.25 * ln(1 + math.exp(-10))
close(f10, 2.846596, "note: L_2(f_10) = 2.846596", tol=5e-7)
close(ln(2) - f10, -2.153449, "note: bound value at M = 10 is -2.153449", tol=5e-7)
# S11 note: full K = 2 case table on the binary source
close(0.5 * ln(2) + 0.5 * (0.75 * -ln(0.75) + 0.25 * -ln(0.25)), 0.6277411626, "L* from the case table")

# ---------------------------------------------------------------------------
# S22: candidate ceiling, hypothetical I = 3 nats
# ---------------------------------------------------------------------------
I_hyp = 3.0
close(math.exp(I_hyp), 20.0855369232, "e^3 = 20.09")
Kmin = next(K for K in range(2, 100) if ln(K) >= I_hyp)
ok(Kmin == 21, "smallest K with ln K >= 3 is 21")
close(I_hyp / ln(2), 4.3280851226, "crossing at log2 K = 3/ln2")
close(ln(1024), 6.9314718056, "ln 1024 = 6.93 (plot right edge)")

# ---------------------------------------------------------------------------
# CLIP toy batch (E09/E10)
# ---------------------------------------------------------------------------
S = [[2, 1, 0], [0, 2, 1], [1, 0, 2]]
N = 3


def softmax(v):
    m = max(v)
    e = [math.exp(a - m) for a in v]
    s = sum(e)
    return [a / s for a in e]


p_pos = math.exp(2) / (math.exp(2) + math.e + 1)
close(p_pos, 0.6652409558, "positive probability 0.665241")
rows = [softmax(S[i]) for i in range(N)]
cols = [softmax([S[j][i] for j in range(N)]) for i in range(N)]
for i in range(N):
    close(rows[i][i], p_pos, f"row {i} positive probability")
    close(cols[i][i], p_pos, f"column {i} positive probability")
L_row = sum(-ln(rows[i][i]) for i in range(N)) / N
L_col = sum(-ln(cols[i][i]) for i in range(N)) / N
L_sym = (L_row + L_col) / 2
close(L_sym, ln(math.exp(2) + math.e + 1) - 2, "L_sym = ln(e^2+e+1) - 2")
close(L_sym, 0.4076059644, "L_sym = 0.407606")
close(L_row, L_col, "row and column losses equal for this S")
close(rows[0][1], 0.2447284711, "row 1 softmax entry 2 = 0.245")
close(rows[0][2], 0.0900305732, "row 1 softmax entry 3 = 0.090")
close(1 - p_pos, 0.3347590442, "1 - p_pos = 0.335")

# Unit-embedding realization: u_i = e_i, v_j = S[:, j] / sqrt(5), tau = 1/sqrt(5)
tau = 1 / math.sqrt(5)
U = [[1.0 if k == i else 0.0 for k in range(N)] for i in range(N)]
V = [[S[k][j] / math.sqrt(5) for k in range(N)] for j in range(N)]
for j in range(N):
    close(sum(a * a for a in V[j]), 1.0, f"text vector {j} has unit norm")
for i in range(N):
    close(sum(a * a for a in U[i]), 1.0, f"image vector {i} has unit norm")
    for j in range(N):
        close(sum(U[i][k] * V[j][k] for k in range(N)) / tau, S[i][j], "u_i.v_j/tau = S_ij")

# Row gradient: d l_i / d S_ij = softmax(S_i)_j - 1{j=i}, checked by central differences
def row_loss(Srow, i):
    return -ln(softmax(Srow)[i])


for i in range(N):
    for j in range(N):
        h = 1e-6
        Sp = [float(a) for a in S[i]]
        Sm = [float(a) for a in S[i]]
        Sp[j] += h
        Sm[j] -= h
        fd = (row_loss(Sp, i) - row_loss(Sm, i)) / (2 * h)
        close(fd, rows[i][j] - (1.0 if i == j else 0.0), f"gradient ({i},{j})", tol=1e-7)
close(sum(rows[0][j] - (j == 0) for j in range(N)), 0.0, "row gradient sums to 0")

# ---------------------------------------------------------------------------
# E15 temperature illustration: cosines (0.5, 0), tau = 1 and 0.5
# ---------------------------------------------------------------------------
def first_prob(cos, tau):
    return softmax([c / tau for c in cos])[0]


close(first_prob((0.5, 0.0), 1.0), 0.6224593312, "tau=1: 0.622459")
close(first_prob((0.5, 0.0), 0.5), 0.7310585786, "tau=0.5: 0.731059")
close(math.exp(0.5) / (math.exp(0.5) + 1), 0.6224593312, "closed form tau=1")
close(math.exp(1) / (math.exp(1) + 1), 0.7310585786, "closed form tau=0.5")
t = -ln(0.5)
close(1 / math.exp(-t), math.exp(t), "paper logit scale exp(t) = 1/tau, tau = exp(-t)")

# ---------------------------------------------------------------------------
# S29: population interpretation on a tiny finite model with fixed encoders.
# Pairs (X_i, Y_i) iid p_XY, N = 2; u(x) = e_x, v(y) = e_y, critic u.v / tau.
# Fixed-slot row loss equals the uniform-slot InfoNCE loss; bound holds.
# ---------------------------------------------------------------------------
tau2 = 0.5
fdot = lambda x, y: (1.0 if x == y else 0.0) / tau2
N2 = 2
E_row = 0.0
E_col = 0.0
for pairs in itertools.product([(x, y) for x in mb.X for y in mb.Y], repeat=N2):
    p = 1.0
    for (x, y) in pairs:
        p *= pxy_bin[x][y]
    Smat = [[fdot(pairs[i][0], pairs[j][1]) for j in range(N2)] for i in range(N2)]
    for i in range(N2):
        E_row += p * -ln(softmax(Smat[i])[i]) / N2
        E_col += p * -ln(softmax([Smat[j][i] for j in range(N2)])[i]) / N2
res_dot = experiment(mb, 2, fdot)
close(E_row, res_dot["L"], "expected row loss = InfoNCE L_N (fixed slot = uniform slot)")
close(E_col, res_dot["L"], "expected column loss = InfoNCE L_N (symmetric model)")
ok(ln(N2) - (E_row + E_col) / 2 <= I_bin + TOL, "ln N - E L_sym <= I(U;V)")

# ---------------------------------------------------------------------------
# Figure geometry stated in the deck's SVG comments (S21b, S22b, S31b)
# ---------------------------------------------------------------------------
here = os.path.dirname(os.path.abspath(__file__))
deck_p = os.path.join(here, "..", "lecture10-infonce-clip.html")


def slide_chunk(deck, sid):
    a = deck.index(f"<!-- {sid} — ")
    return deck[a:deck.index("</div>\n\n", deck.index("</svg>", a))]


if os.path.exists(deck_p):
    deck = open(deck_p, encoding="utf-8").read()
    # S21b: bar x 100..900 is I(X;Y); split at 100 + 800 * bound / I = 500
    s21 = slide_chunk(deck, "S21b")
    I21 = ln(2) - hb(0.25)
    bound21 = ln(2) - (0.5 * ln(2) + 0.5 * hb(0.25))
    split = 100 + 800 * bound21 / I21
    close(split, 500, "S21b split point", tol=1e-9)
    ok('<rect x="100" y="70" width="400"' in s21 and '<rect x="500" y="70" width="400"' in s21, "S21b bars")
    ok("M 100 160 L 100 172 L 900 172 L 900 160" in s21, "S21b brace spans I")
    # S22b: X = 120 + 90 (t - 1), t = log2 K; Y = 290 - 36 v
    s22 = slide_chunk(deck, "S22b")
    X = lambda t: 120 + 90 * (t - 1)
    Y = lambda v: 290 - 36 * v
    for t, lab in ((1, 2), (4, 16), (7, 128), (10, 1024)):
        ok(2 ** t == lab, "S22b tick label")
        if t > 1:
            ok(f'<line x1="{X(t):g}" y1="284"' in s22, f"S22b tick at K = {lab}")
    y2, y1024 = Y(ln(2)), Y(ln(1024))
    ok(f'y1="{y2:.1f}" x2="{X(10):g}" y2="{y1024:.1f}"' in s22, "S22b ln K endpoints")
    ok(f'y1="{Y(3):g}" x2="950" y2="{Y(3):g}"' in s22, "S22b I = 3 level")
    tc = 3 / ln(2)
    ok(f'cx="{X(tc):.1f}" cy="{Y(3):g}"' in s22, "S22b crossing at K = e^3")
    close(Y(3) / 330 * 100, 55.2, "S22b '3' label height", tol=0.05)
    close(Y(0) / 330 * 100, 87.9, "S22b '0' label height", tol=0.05)
    # S31b: y = 115 - 300 v for the row-1 gradient of toy row (2, 1, 0)
    s31 = slide_chunk(deck, "S31b")
    e = [math.exp(v) for v in (2, 1, 0)]
    g = [e[0] / sum(e) - 1, e[1] / sum(e), e[2] / sum(e)]
    ok(f'y="115" width="90" height="{-300 * g[0]:.1f}"' in s31, "S31b bar j=1")
    ok(f'y="{115 - 300 * g[1]:.1f}" width="90" height="{300 * g[1]:.1f}"' in s31, "S31b bar j=2")
    ok(f'y="{115 - 300 * g[2]:.1f}" width="90" height="{300 * g[2]:.1f}"' in s31, "S31b bar j=3")
    for v, s in zip(g, ("-0.335", "+0.245", "+0.090")):
        ok(f"{v:+.3f}" == s, f"S31b label {s}")

# ---------------------------------------------------------------------------
# Structure: deck/note ID pairing, page numbers and timing
# ---------------------------------------------------------------------------
note_p = os.path.join(here, "..", "lecture10-infonce-clip-note.html")
if os.path.exists(deck_p) and os.path.exists(note_p):
    deck = open(deck_p, encoding="utf-8").read()
    note = open(note_p, encoding="utf-8").read()
    did = re.findall(r"<!-- (S\d\d[a-z]?\d?) — ", deck)
    nid = re.findall(r"<!-- (S\d\d[a-z]?\d?) — ", note)
    ok(did == nid, "deck and note carry the same ID comments in the same order")
    n_slides = len(re.findall(r'<div class="slide[ "]', deck))
    ok(n_slides == len(did), "one ID comment per slide")
    ok(f'1 / {n_slides}</div>' in deck, "slide counter total")
    heads = [int(h) for h in re.findall(r"<article[^>]*>\s*<h2>(\d+)\.", note)]
    ok(heads == list(range(1, n_slides + 1)), "note h2 numbers = page numbers")
    paces = re.findall(r'class="pace">([^&]+?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min', note)
    ok(len(paces) == n_slides, "one pace line per article")
    el = 0.0
    blocks = {}
    for sec, mins, elapsed in paces:
        el += float(mins)
        close(el, float(elapsed), f"elapsed time at {sec}")
        blocks[sec] = blocks.get(sec, 0.0) + float(mins)
    close(el, 90.0, "deck total 90 min")
    want = {"Opening": 3.5, "Candidate Classification": 49.0,
            "Paired Representation Learning": 28.0, "Zero-Shot Scoring": 7.0, "Closing": 2.5}
    for k, v in want.items():
        close(blocks.get(k, -1), v, f"section block {k}")
    ok(re.findall(r'data-slide-id="([^"]+)"', deck) == did, "deck data-slide-id attributes match the ID comments")
    ok(re.findall(r'data-slide-id="([^"]+)"', note) == nid, "note data-slide-id attributes match the ID comments")

print(f"{n_checks} checks")
print("ALL CHECKS PASSED")
