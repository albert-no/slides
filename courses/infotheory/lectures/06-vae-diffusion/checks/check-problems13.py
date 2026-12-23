#!/usr/bin/env python3
r"""Checks for problems13-ternary-rate-distortion (P13).

Run from courses/infotheory/lectures/06-vae-diffusion/:
    python3 checks/check-problems13.py              # all checks
    python3 checks/check-problems13.py --print-s14  # print the generated S14 figure block
Plain Python (fractions + math + seeded random), deterministic, no inputs.
Units: log base 2, bits (Final 2025 instructions, exam/final25.tex lines 20-21).
Source: Final 2025 Problem 3(a)-(b), exam/final25.tex lines 243-271, key 278-293 (E12).

Covers
  Part A  Mod-3 arithmetic: for each fixed v, u -> u(-)v and u -> u(+)v permute {0,1,2};
          the S07a2 table entries; (+) and (-) are inverse.
  Part B  The chain (i)-(iv) on 2000 random feasible joint laws of (U,V) (some with zeros),
          with D = E d(U,V) + slack <= 1: I = H(U)-H(U|V), H(U|V) = H(Z|V) for Z = U(-)V,
          H(Z|V) <= H(Z) <= phi(D), and the exact gap identity (S10b)
              I(U;V) = H(U) - phi(D) + I(Z;V) + [phi(D) - H(Z)].
          Also the S07b2 counterexample V = U (Z = 0) for an unconditional "translation".
  Part C  Error entropy (S12a-S12b): H(Z) = h2(e) + e H(Z | Z!=0) <= h2(e) + e on random ternary laws,
          equality for the equal split; e = 0 convention.
  Part D  phi(D) (S13a-S13b, S14): brute-force maximum of H(Z) over the ternary grid with step 1/240,
          for D = k/24, k = 0..24 (includes 0, 1/4, 2/3, 1), equals the piecewise formula;
          g'(e) = log2(2(1-e)/e) versus a central difference; sign change at 2/3; g(2/3) = log2 3.
  Part E  Construction (S19a-S21b) on the same D grid: V uniform, Z independent with
          (1-e*, e*/2, e*/2), e* = min(D, 2/3), U = V(+)Z.  U uniform, Z independent of V,
          H(U|V) = H(Z) = phi(D), distortion = e* <= D, I(U;V) = log2 3 - phi(D) = R(D).
  Part F  S15 comparison at D = 1 and the exact D = 1/4 table of S22a (Fractions), parsed from
          the deck, with phi(1/4), R(1/4) and the displayed roundings.
  Part G  Deck/note structure: S14 figure block regenerated and compared byte for byte;
          displayed numbers on S13a/S13b, S15, S21b, S22b; slide/article order and comment IDs; pace
          lines (row minutes, section budgets 1/16/8/15, total 40, 8 student-work minutes);
          slide counter; C0 control characters in deck and note.
  Part H  Mutation tests (each must FAIL): phi = h2(D)+D beyond 2/3 (wrong branch), forcing
          e = D in the construction, a mutated D = 1/4 table entry, a wrong-branch S14 path,
          and a reversed step (iii).
"""
from fractions import Fraction as Fr
from math import log2, isclose
import os
import random
import re
import sys

TOL = 1e-10
HERE = os.path.dirname(os.path.abspath(__file__))
DECK_PATH = os.path.join(HERE, "..", "problems13-ternary-rate-distortion.html")
NOTE_PATH = os.path.join(HERE, "..", "problems13-ternary-rate-distortion-note.html")
LOG3 = log2(3)

checks = 0


def ok(cond, msg):
    global checks
    assert cond, msg
    checks += 1


def H(ps):
    """Entropy in bits of an iterable of masses (0 log 0 = 0)."""
    return -sum(float(p) * log2(float(p)) for p in ps if p > 0)


def h2(e):
    return H([e, 1 - e])


def g(e):
    """h2(e) + e: the maximum of H(Z) when P(Z != 0) = e exactly."""
    return h2(e) + e


def phi(D):
    """phi(D) = max_{P(Z!=0) <= D} H(Z), piecewise (S13, S14)."""
    return g(D) if D <= Fr(2, 3) else LOG3


def phi_wrong_branch(D):
    """MUTATION: h2(D) + D on the whole range."""
    return g(D)


def estar(D):
    return min(Fr(D), Fr(2, 3))


def estar_forced(D):
    """MUTATION: spend the whole budget, e = D."""
    return Fr(D)


def R(D):
    return LOG3 - phi(D)


def sub3(u, v):
    return (u - v) % 3


def add3(u, v):
    return (u + v) % 3


def marg_u(P):
    return [sum(P[u][v] for v in range(3)) for u in range(3)]


def marg_v(P):
    return [sum(P[u][v] for u in range(3)) for v in range(3)]


def Hjoint(P):
    return H([P[u][v] for u in range(3) for v in range(3)])


def I_uv(P):
    return H(marg_u(P)) + H(marg_v(P)) - Hjoint(P)


def H_u_given_v(P):
    return Hjoint(P) - H(marg_v(P))


def Z_joint(P):
    """Joint law of (Z, V), Z = U (-) V."""
    Q = [[0] * 3 for _ in range(3)]
    for u in range(3):
        for v in range(3):
            Q[sub3(u, v)][v] += P[u][v]
    return Q


def distortion(P):
    return sum(P[u][v] for u in range(3) for v in range(3) if u != v)


rng = random.Random(20250612)

# ---------------------------------------------------------------- Part A
for v in range(3):
    ok(sorted(sub3(u, v) for u in range(3)) == [0, 1, 2], "u -> u(-)v is not a permutation")
    ok(sorted(add3(u, v) for u in range(3)) == [0, 1, 2], "u -> u(+)v is not a permutation")
    for u in range(3):
        ok(add3(sub3(u, v), v) == u, "(+) does not invert (-)")
S07A_TABLE = [[sub3(u, v) for u in range(3)] for v in range(3)]  # rows v, columns u
print("Part A: mod-3 subtraction/addition are bijections for each fixed v")

# ---------------------------------------------------------------- Part B
def random_joint():
    while True:
        w = [[rng.choice([0, 0, 1, 2, 3, 5, 8, 13]) for _ in range(3)] for _ in range(3)]
        tot = sum(map(sum, w))
        if tot:
            return [[Fr(x, tot) for x in row] for row in w]


def chain_ok(P, D, phi_fn=phi, reverse_iii=False):
    """Return True when every displayed step of (i)-(iv) holds for the feasible pair (P, D)."""
    Q = Z_joint(P)
    pz = [sum(Q[z]) for z in range(3)]
    i_ = I_uv(P)
    hu = H(marg_u(P))
    huv = H_u_given_v(P)
    hzv = Hjoint(Q) - H(marg_v(P))
    hz = H(pz)
    if not isclose(i_, hu - huv, abs_tol=1e-9):                       # (i)
        return False
    if not isclose(huv, hzv, abs_tol=1e-9):                           # (ii)
        return False
    if reverse_iii:                                                    # mutated (iii)
        if not hzv >= hz - TOL:
            return False
    elif not hzv <= hz + TOL:                                          # (iii)
        return False
    if not (pz[1] + pz[2] == distortion(P) and distortion(P) <= D):    # P(Z!=0) = E d <= D
        return False
    if not hz <= phi_fn(D) + TOL:                                      # (iv)
        return False
    gap3 = hz - hzv                                                    # I(Z;V)
    gap4 = phi_fn(D) - hz
    return isclose(i_, hu - phi_fn(D) + gap3 + gap4, abs_tol=1e-9)    # S10b identity


nB = 0
rev_failed = False
for _ in range(2000):
    P = random_joint()
    d = distortion(P)
    D = min(Fr(1), d + Fr(rng.randint(0, 6), 24))
    ok(chain_ok(P, D), "chain (i)-(iv) or S10b identity failed on a feasible law")
    if not chain_ok(P, D, reverse_iii=True):
        rev_failed = True
    nB += 1
# S07b2 counterexample: V = U uniform gives Z = 0 although H(U) = log2 3
Pdiag = [[Fr(1, 3) if u == v else Fr(0) for v in range(3)] for u in range(3)]
Qd = Z_joint(Pdiag)
ok(H([sum(Qd[z]) for z in range(3)]) == 0 and isclose(H(marg_u(Pdiag)), LOG3),
   "V = U counterexample")
print(f"Part B: chain (i)-(iv) and the S10b gap identity on {nB} random feasible laws")

# ---------------------------------------------------------------- Part C
for _ in range(2000):
    w = [rng.choice([0, 1, 2, 3, 7]) for _ in range(3)]
    if sum(w) == 0:
        continue
    pz = [Fr(x, sum(w)) for x in w]
    e = pz[1] + pz[2]
    cond = H([pz[1] / e, pz[2] / e]) if e > 0 else 0.0
    ok(isclose(H(pz), h2(e) + float(e) * cond, abs_tol=1e-9), "grouping identity")
    ok(H(pz) <= g(e) + TOL, "H(Z) <= h2(e) + e")
    if e > 0:
        ok(isclose(H([1 - e, e / 2, e / 2]), g(e), abs_tol=1e-12), "equal split attains h2(e)+e")
ok(H([1, 0, 0]) == 0 and g(0) == 0, "e = 0 convention")
print("Part C: H(Z) <= h2(e) + e with equality for the equal split; e = 0 case")

# ---------------------------------------------------------------- Part D
N = 240
GRID = [(Fr(a, N), Fr(b, N)) for a in range(N + 1) for b in range(N + 1 - a)]  # (p1, p2)
GRID_H = [(p1 + p2, H([1 - p1 - p2, p1, p2])) for p1, p2 in GRID]
D_GRID = [Fr(k, 24) for k in range(25)]
ok(Fr(0) in D_GRID and Fr(2, 3) in D_GRID and Fr(1) in D_GRID and Fr(1, 4) in D_GRID, "D grid")


def brute_phi(D):
    return max(h for e, h in GRID_H if e <= D)


BRUTE = {D: brute_phi(D) for D in D_GRID}
wrong_branch_failed = []
for D in D_GRID:
    ok(isclose(BRUTE[D], phi(D), abs_tol=1e-12), f"phi({D}) differs from brute force")
    if not isclose(BRUTE[D], phi_wrong_branch(D), abs_tol=1e-9):
        wrong_branch_failed.append(D)
for e in [Fr(k, 100) for k in range(1, 100)]:
    x = float(e)
    fd = (g(x + 1e-6) - g(x - 1e-6)) / 2e-6
    ok(isclose(fd, log2(2 * (1 - x) / x), abs_tol=1e-6), "g'(e) formula")
    ok((fd > 0) == (e < Fr(2, 3)), "sign of g'")
ok(isclose(g(2 / 3), LOG3, abs_tol=1e-12) and isclose(h2(2 / 3), LOG3 - 2 / 3, abs_tol=1e-12),
   "g(2/3) = log2 3")
ok(isclose(log2(2 * (1 - 2 / 3) / (2 / 3)), 0, abs_tol=1e-12), "g'(2/3) = 0")
print(f"Part D: phi(D) equals a brute-force maximum on {len(D_GRID)} budgets "
      f"({len(GRID)} grid laws each); g' changes sign at 2/3")

# ---------------------------------------------------------------- Part E
def construction(D, estar_fn=estar):
    e = estar_fn(D)
    pz = [1 - e, e / 2, e / 2]
    P = [[Fr(1, 3) * pz[sub3(u, v)] for v in range(3)] for u in range(3)]  # P(u,v) = P(V=v)P(Z=u-v)
    return e, pz, P


def construction_ok(D, estar_fn=estar):
    e, pz, P = construction(D, estar_fn)
    Q = Z_joint(P)
    indep = all(Q[z][v] == Fr(1, 3) * pz[z] for z in range(3) for v in range(3))
    uniform = marg_u(P) == [Fr(1, 3)] * 3 and marg_v(P) == [Fr(1, 3)] * 3
    return (indep and uniform and distortion(P) == e and e <= D
            and isclose(H_u_given_v(P), H(pz), abs_tol=1e-12)
            and isclose(H(pz), phi(D), abs_tol=1e-12)
            and isclose(I_uv(P), R(D), abs_tol=1e-12)
            and isclose(I_uv(P), BRUTE_R[D], abs_tol=1e-12))


BRUTE_R = {D: LOG3 - BRUTE[D] for D in D_GRID}
forced_failed = []
for D in D_GRID:
    ok(construction_ok(D), f"construction fails at D = {D}")
    if not construction_ok(D, estar_forced):
        forced_failed.append(D)
ok(isclose(R(Fr(0)), LOG3) and R(Fr(2, 3)) == 0 and R(Fr(1)) == 0, "R at 0, 2/3, 1")
print(f"Part E: construction attains R(D) = log2 3 - phi(D) on all {len(D_GRID)} budgets")

# ---------------------------------------------------------------- S14 figure generator (checked in Part G)
# Exact geometry: X = 140 + 760 D, Y = 250 - 130 * value (bits), viewBox 1000 x 290.
# phi path: D = k/150, k = 0..150 (D = 2/3 at k = 100); dashed: h2(D) + D for k = 100..150.
VW, VH = 1000, 290
X = lambda D: 140 + 760 * float(D)
Y = lambda val: 250 - 130 * float(val)


def path(fn, ks):
    return "M" + " L".join("%.1f,%.1f" % (X(Fr(k, 150)), Y(fn(Fr(k, 150)))) for k in ks)


def lab(x, y, tex, cls=""):
    c = "fl" + (" " + cls if cls else "")
    return (f'  <span class="{c}" style="left:{100 * x / VW:.1f}%;top:{100 * y / VH:.1f}%">'
            f"{tex}</span>")


def s14_block(phi_fn=phi):
    x23, x1, ylog3, y1, y0 = X(Fr(2, 3)), X(1), Y(LOG3), Y(1), Y(0)
    lines = [
        "<!-- tr13-s14-fig:start (generated: python3 checks/check-problems13.py --print-s14) -->",
        '<div class="tr13-fig">',
        f'  <svg viewBox="0 0 {VW} {VH}" aria-hidden="true">',
        f'    <line x1="140" y1="{y0:.1f}" x2="950" y2="{y0:.1f}" stroke="#8a95a3" stroke-width="2"/>',
        f'    <line x1="140" y1="{y0:.1f}" x2="140" y2="15" stroke="#8a95a3" stroke-width="2"/>',
        f'    <line x1="140" y1="{ylog3:.1f}" x2="{x1:.1f}" y2="{ylog3:.1f}" stroke="#8a95a3" stroke-width="2" stroke-dasharray="3 6"/>',
        f'    <line x1="{x23:.1f}" y1="{y0:.1f}" x2="{x23:.1f}" y2="{ylog3:.1f}" stroke="#8a95a3" stroke-width="2" stroke-dasharray="3 6"/>',
        f'    <line x1="132" y1="{y1:.1f}" x2="148" y2="{y1:.1f}" stroke="#8a95a3" stroke-width="2"/>',
        f'    <line x1="{x1:.1f}" y1="{y0 - 8:.1f}" x2="{x1:.1f}" y2="{y0 + 8:.1f}" stroke="#8a95a3" stroke-width="2"/>',
        f'    <path d="{path(phi_wrong_branch, range(100, 151))}" fill="none" stroke="#5a6673" stroke-width="3" stroke-dasharray="12 8"/>',
        f'    <path d="{path(phi_fn, range(0, 151))}" fill="none" stroke="#003876" stroke-width="5"/>',
        "  </svg>",
        lab(140, y0 + 22, "$0$"),
        lab(x23, y0 + 24, r"$\tfrac23$"),
        lab(x1, y0 + 22, "$1$"),
        lab(975, y0, "$D$", "fl-grey"),
        lab(122, ylog3, r"$\log 3$", "fl-r"),
        lab(122, y1, "$1$", "fl-r"),
        lab(122, y0, "$0$", "fl-r"),
        lab(250, 105, r"$\varphi(D)$", "fl-blue"),
        lab(770, 105, r"$h_2(D)+D$", "fl-grey fl-sub"),
        "</div>",
        "<!-- tr13-s14-fig:end -->",
    ]
    return "\n".join(lines)


if "--print-s14" in sys.argv:
    print(s14_block())
    sys.exit(0)

# ---------------------------------------------------------------- deck / note helpers
with open(DECK_PATH, encoding="utf-8") as f:
    deck = f.read()
with open(NOTE_PATH, encoding="utf-8") as f:
    note = f.read()


def block(text, sid):
    """Text from '<!-- sid ' to the next '<!-- S' comment (or end of deck)."""
    i = text.index(f"<!-- {sid} ")
    j = text.find("<!-- S", i + 5)
    return text[i:j if j > 0 else len(text)]


FRAC = {r"\tfrac14": Fr(1, 4), r"\tfrac1{24}": Fr(1, 24)}

# ---------------------------------------------------------------- Part F
pz1 = [Fr(0), Fr(1, 2), Fr(1, 2)]
ok(H(pz1) == 1 and isclose(H([Fr(1, 3)] * 3), LOG3) and Fr(2, 3) <= 1, "S15 comparison")
s15 = block(deck, "S15")
ok(f"{LOG3:.3f}" == "1.585" and "1.585" in s15, "S15 shows log2 3 = 1.585")

e, pz, P = construction(Fr(1, 4))
ok(pz == [Fr(3, 4), Fr(1, 8), Fr(1, 8)], "D = 1/4 noise law")
s22 = block(deck, "S22a")  # joint table
s22b = block(deck, "S22b")  # displayed values


def parse_table(b):
    rows = re.findall(r"<tr>(.*?)</tr>", b, re.S)
    out = []
    for r_ in rows[1:]:
        cells = re.findall(r'<td class="tr13-num[^"]*">\$(.*?)\$</td>', r_)
        out.append([FRAC[c] for c in cells])
    return out


def table_ok(b):
    T = parse_table(b)
    return T == P and sum(map(sum, T)) == 1 and distortion(T) == Fr(1, 4)


ok(table_ok(s22), "S22a joint table differs from the construction at D = 1/4")
phi14, R14 = phi(Fr(1, 4)), R(Fr(1, 4))
ok(isclose(phi14, 1.061278124459, abs_tol=1e-12) and isclose(R14, 0.523684376262, abs_tol=1e-12),
   "E12 values phi(1/4), R(1/4)")
for shown in (f"{LOG3:.4f}", f"{phi14:.4f}", f"{R14:.4f}"):
    ok(shown in s22b, f"S22b missing displayed value {shown}")
ok(f"{LOG3:.4f}" == "1.5850" and f"{phi14:.4f}" == "1.0613" and f"{R14:.4f}" == "0.5237"
   and Fr("1.5850") - Fr("1.0613") == Fr("0.5237"), "S22 roundings")
ok(r"6\cdot\tfrac1{24}=\tfrac14" in s22b, "S22b distortion display")
ok(Fr(1, 4) + 2 * Fr(1, 24) == Fr(1, 3) and r"\tfrac14+2\cdot\tfrac1{24}=\tfrac13" in s22
   and all(sum(r_) == Fr(1, 3) for r_ in P) and all(x == Fr(1, 3) for x in marg_v(P)),
   "S22a marginal display")
print("Part F: S15 comparison and the exact D = 1/4 table, phi(1/4) ~ 1.0613, R(1/4) ~ 0.5237 bits")

# ---------------------------------------------------------------- Part G: S14 figure
s14 = block(deck, "S14")
want = s14_block()
ok(want in s14, "S14 figure block differs from the generator; rerun with --print-s14")
ok(r"\varphi(D)=\begin{cases}h_2(D)+D" in s14 and r"\log 3" in s14, "S14 piecewise formula")
# the plotted curve really is flat from 2/3 on and ends at the right endpoints
pts = [tuple(map(float, c.split(","))) for c in
       re.findall(r'<path d="M([^"]+)" fill="none" stroke="#003876"', s14)[0].split(" L")]
ok(len(pts) == 151 and pts[0] == (140.0, 250.0) and pts[-1] == (900.0, round(Y(LOG3), 1)), "S14 endpoints")
ok(all(p[1] == round(Y(LOG3), 1) for p in pts[100:]), "S14 plateau after 2/3")
# rounded to 0.1 px the last few points before 2/3 tie, so: nonincreasing y (rising curve) on the
# plotted coordinates, strictly increasing on the exact values
ok(all(pts[k + 1][1] <= pts[k][1] for k in range(100)), "S14 plotted curve rises before 2/3")
ok(all(phi(Fr(k + 1, 150)) > phi(Fr(k, 150)) for k in range(100)), "phi strictly increasing before 2/3")
print("Part G: S14 figure regenerated exactly (151 + 51 vertices, axes and labels)")

# other displayed strings
s13a, s13b = block(deck, "S13a"), block(deck, "S13b")
ok(r"\log\frac{2(1-e)}{e}" in s13a and r"e^*=\min\bigl(D,\tfrac23\bigr)" in s13b, "S13a/S13b displays")
s21 = block(deck, "S21b")
ok("1.585" in s21 and r"\log 3-h_2(D)-D" in s21, "S21b displays")
s07a = block(deck, "S07a2")
rows = re.findall(r"<tr>(.*?)</tr>", s07a, re.S)[1:]
shown = [[int(c) for c in re.findall(r'<td class="tr13-num">\$(\d)\$</td>', r_)] for r_ in rows]
ok(shown == S07A_TABLE, "S07a2 permutation table")

# structure: slide comments, articles, counter
deck_ids = re.findall(r"<!-- (S\d\d[a-z]?\d?) — ", deck)
note_ids = re.findall(r"<!-- (S\d\d[a-z]?\d?) — ", note)
slides = re.findall(r'<div class="slide[ "]', deck)
ok(deck_ids == note_ids, "deck and note comment IDs differ")
ok(len(slides) == len(deck_ids) == note.count("<article"), "slide/article count")
ok(f'id="slideNum">1 / {len(slides)}<' in deck, "slide counter total")
sid_deck = re.findall(r'<div class="slide[^"]*" data-slide-id="(S\d\d[a-z]?\d?)"', deck)
sid_note = re.findall(r'<article data-slide-id="(S\d\d[a-z]?\d?)"', note)
ok(not (sid_deck or sid_note) or (sid_deck == deck_ids and sid_note == note_ids),
   "data-slide-id, when present, must equal the comment IDs on every slide and article")
dt = re.findall(r"<!-- (S\d\d[a-z]?\d?) — (.*?) -->", deck)
nt = re.findall(r"<!-- (S\d\d[a-z]?\d?) — (.*?) -->", note)
ok(dt == nt, "deck and note comment titles differ")
h2s = re.findall(r"<h2>(\d+)\. ", note)
ok([int(x) for x in h2s] == list(range(1, len(slides) + 1)), "note h2 numbers = page numbers")

# pace lines
paces = re.findall(r'<p class="pace">(.*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', note)
ok(len(paces) == len(slides), "one pace line per article")
ROW_MIN = {"S01": .5, "S02": .5, "S03": .5, "S04": 2, "S05": 2, "S06": 4, "S07": 2, "S08": 2,
           "S09": 2, "S10": 1.5, "S11": .5, "S12": 2, "S13": 2, "S14": 2.5, "S15": 1, "S16": .5,
           "S17": 2, "S18": 4, "S19": 2, "S20": 2, "S21": 2, "S22": 1.5, "S23": 1}
SECTIONS = {"Opening": 1, "01 Error and lower bound": 16, "02 Optimize error entropy": 8,
            "03 Attain the bound": 15}
elapsed, by_row, by_sec = 0.0, {}, {}
for sid, (sec, m, el) in zip(deck_ids, paces):
    m, el = float(m), float(el)
    elapsed += m
    ok(isclose(el, elapsed, abs_tol=1e-9), f"elapsed at {sid}")
    by_row[sid[:3]] = by_row.get(sid[:3], 0) + m
    by_sec[sec] = by_sec.get(sec, 0) + m
ok(by_row == ROW_MIN, f"row minutes {by_row}")
ok(by_sec == SECTIONS, f"section minutes {by_sec}")
ok(isclose(elapsed, 40), "total 40 min")
ok(deck.count("Work pause &middot; about 4 minutes") == 2 and ROW_MIN["S06"] + ROW_MIN["S18"] == 8,
   "two 4-minute student-work pauses")

# C0 control characters
for name, text in (("deck", deck), ("note", note)):
    bad = [hex(ord(c)) for c in text if ord(c) < 32 and c not in "\t\n\r"]
    ok(not bad, f"C0 control characters in {name}: {bad[:5]}")
print(f"Part G: displays, {len(slides)} slides = {len(slides)} articles, timings 1/16/8/15 = 40, no C0 controls")

# ---------------------------------------------------------------- Part H: mutations
ok(wrong_branch_failed and min(wrong_branch_failed) > Fr(2, 3)
   and all(D in wrong_branch_failed for D in D_GRID if D > Fr(2, 3)),
   "MUTATION NOT CAUGHT: wrong branch h2(D)+D beyond 2/3")
ok(forced_failed and all(D in forced_failed for D in D_GRID if D > Fr(2, 3))
   and not any(D in forced_failed for D in D_GRID if D <= Fr(2, 3)),
   "MUTATION NOT CAUGHT: forcing e = D")
ok(not construction_ok(Fr(1), estar_forced), "MUTATION NOT CAUGHT: e = 1 at D = 1")
ok(rev_failed, "MUTATION NOT CAUGHT: reversed step (iii)")
mut22 = s22.replace(r"$\tfrac1{24}$", r"$\tfrac14$", 1)
ok(not table_ok(mut22), "MUTATION NOT CAUGHT: altered D = 1/4 table entry")
ok(s14_block(phi_wrong_branch) not in s14, "MUTATION NOT CAUGHT: wrong-branch S14 path")
print("Part H: wrong branch beyond 2/3, forced e = D, reversed (iii), altered table and "
      "wrong-branch plot all FAIL as required")

print(f"{checks} checks")
print("ALL CHECKS PASSED")
