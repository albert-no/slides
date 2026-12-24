"""Checks for courses/privacy/lectures/03-membership-inference/w07-problems.html (+ note).

Run from the repo root:
    python3 -I courses/privacy/lectures/03-membership-inference/checks/check-w07-problems.py

Midterm 2026 Q2(a)-(e) (job evidence E06, E04, E15). Exact arithmetic with fractions.
sympy is optional (not installed here); the algebraic identities of part (a) are checked
exactly as polynomial identities in (q, p, e^eps, delta) over a rational grid instead.
Prints PASS lines and ends with ALL PASS.
"""
import itertools
import re
from fractions import Fraction as F
from pathlib import Path

BASE = Path("courses/privacy/lectures/03-membership-inference")
DECK = BASE / "w07-problems.html"
NOTE = BASE / "w07-problems-note.html"
fails = 0


def check(cond, msg):
    global fails
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        fails += 1


H = F(1, 2)
Z = (0, 1, 2)
P0 = {0: H, 1: H, 2: F(0)}   # Pr[M(D)=z]
P1 = {0: F(0), 1: H, 2: H}   # Pr[M(D')=z]
EVENTS = [frozenset(c) for r in range(4) for c in itertools.combinations(Z, r)]


def pr(P, T):
    return sum((P[z] for z in T), F(0))


check(len(EVENTS) == 8 and sum(P0.values()) == 1 and sum(P1.values()) == 1,
      "laws P0=(.5,.5,0), P1=(0,.5,.5) are probability vectors; 8 events of {0,1,2}")

# ---- part (a): corrected derivation, and why the printed start fails -----------------
grid = [F(i, 4) for i in range(5)]
ok_a = True
ok_wrong = True
for q, p, d in itertools.product(grid, grid, grid):
    for E in (F(1), F(2), F(3), F(7, 2)):   # E = e^eps >= 1
        # S^c, order (D,D'): P0(S^c)=1-q <= E*P1(S^c)+d = E*p+d  <=>  q+E*p >= 1-d
        ok_a &= ((1 - q <= E * p + d) == (q + E * p >= 1 - d))
        # S, order (D',D): P1(S)=1-p <= E*P0(S)+d = E*q+d  <=>  p+E*q >= 1-d
        ok_a &= ((1 - p <= E * q + d) == (p + E * q >= 1 - d))
        # printed start q <= E(1-p)+d is equivalent to the UPPER bound q+E*p <= E+d
        ok_wrong &= ((q <= E * (1 - p) + d) == (q + E * p <= E + d))
check(ok_a, "(a) 1-q<=e^eps p+delta <=> q+e^eps p>=1-delta; 1-p<=e^eps q+delta <=> p+e^eps q>=1-delta (grid, exact)")
check(ok_wrong, "(a) printed start q<=e^eps(1-p)+delta <=> q+e^eps p<=e^eps+delta (upper bound), S09")
# the printed start does not imply the claimed lower bound: counterexample
q, p, E, d = F(0), F(0), F(2), F(0)
check((q <= E * (1 - p) + d) and not (q + E * p >= 1 - d),
      "(a) counterexample q=p=0, e^eps=2, delta=0: printed start holds, claimed conclusion fails")
# the corrected bounds hold for every event of the part-(c) mechanism at (ln2, 1/2)
ok = all(q_ + 2 * p_ >= H and p_ + 2 * q_ >= H
         for S in EVENTS for q_, p_ in [(pr(P0, S), pr(P1, set(Z) - S))])
check(ok, "(a) both bounds hold for every rejection region S of the (c) mechanism at e^eps=2, delta=1/2")

# ---- S09 limits -----------------------------------------------------------------------
ok = all((q + E * p >= 1 - F(0)) == (q + E * p >= 1) for q in grid for p in grid for E in (F(1), F(2)))
ok &= all((q + 1 * p >= 1) == (1 - p <= q) for q in grid for p in grid)
check(ok, "S09: delta=0 gives q+e^eps p>=1; eps=delta=0 gives q+p>=1 <=> 1-p<=q")

# ---- part (b): eps=0, delta=1 -----------------------------------------------------------
ok = all((q + p >= 1 - 1) and (p + q >= 0) for q in grid for p in grid)
check(ok, "(b) at (0,1) both bounds read q+p>=0, true for all q,p in [0,1] (incl. q=p=0)")
# every mechanism is (0,1)-DP: Pr <= 1 <= Pr' + 1 (any probabilities)
check(all(a <= b + 1 for a in grid for b in grid), "(b) a<=b+1 for all probabilities a,b: every mechanism is (0,1)-DP")
# S13 schematic examples: identical laws -> q+p=1 for every S; disjoint -> S={b}: q=p=0
A0 = {"a": H, "b": H}
B0, B1 = {"a": F(1), "b": F(0)}, {"a": F(0), "b": F(1)}
evs2 = [set(), {"a"}, {"b"}, {"a", "b"}]
check(all(pr(A0, S) + pr(A0, {"a", "b"} - S) == 1 for S in evs2), "S13 identical laws: q+p=1 for all 4 tests")
check(pr(B0, {"b"}) == 0 and pr(B1, {"a"}) == 0, "S13 disjoint supports: S={b} gives q=p=0")

# ---- part (c) -----------------------------------------------------------------------------
S = frozenset({1, 2})
q, p = pr(P0, S), pr(P1, set(Z) - S)
check(q == H and p == 0, "(c) S={1,2}: q=P0(S)=0.5, p=P1({0})=0; ROC point (x,y)=(0.5,1)")

# ---- part (d) ------------------------------------------------------------------------------
check(pr(P1, {2}) == H and pr(P0, {2}) == 0, "(d) P1({2})=0.5 > 0 = e^eps * P0({2}) for every finite eps")
check(pr(P0, {0}) == H and pr(P1, {0}) == 0, "(d) reverse witness: P0({0})=0.5, P1({0})=0")

# ---- part (e): all 8 events, both directions, exact minimum delta ----------------------
fwd = {T: pr(P1, T) - 2 * pr(P0, T) for T in EVENTS}
rev = {T: pr(P0, T) - 2 * pr(P1, T) for T in EVENTS}
e1 = tuple(P1[z] - 2 * P0[z] for z in Z)
e0 = tuple(P0[z] - 2 * P1[z] for z in Z)
check(e1 == (-1, -H, H) and e0 == (H, -H, -1), "(e) per-output excess e1=(-1,-.5,.5), e0=(.5,-.5,-1)")
check(all(fwd[T] == sum((e1[z] for z in T), F(0)) <= sum(x for x in e1 if x > 0) for T in EVENTS),
      "(e) forward: P1(T)-2P0(T) = subset sum of e1 <= sum of positive entries = 0.5, all 8 T")
check(all(rev[T] == sum((e0[z] for z in T), F(0)) <= H for T in EVENTS),
      "(e) reverse: P0(T)-2P1(T) = subset sum of e0 <= 0.5, all 8 T")
check([sorted(T) for T in EVENTS if fwd[T] == H] == [[2]] and [sorted(T) for T in EVENTS if rev[T] == H] == [[0]],
      "(e) equality only at T={2} (forward) and T={0} (reverse)")
dmin = max([F(0)] + list(fwd.values()) + list(rev.values()))
check(dmin == H, "(e) delta_min = max(0, max_T fwd, max_T rev) = 1/2 exactly")
check(sorted(fwd.values()) == sorted([F(0), F(-1), -H, H, F(-3, 2), -H, F(0), F(-1)]),
      "(e) full forward table over the 8 events: " + ", ".join(f"{sorted(T)}:{fwd[T]}" for T in EVENTS))
print("     reverse table: " + ", ".join(f"{sorted(T)}:{rev[T]}" for T in EVENTS))
# delta slightly below 1/2 fails, delta = 1/2 works
dp = lambda d: all(pr(P1, T) <= 2 * pr(P0, T) + d and pr(P0, T) <= 2 * pr(P1, T) + d for T in EVENTS)
check(dp(H) and not dp(H - F(1, 10**6)), "(e) (ln2, 1/2)-DP holds; (ln2, 1/2 - 1e-6) fails")
# both part-(a) bounds for the computed test
check(q + 2 * p == H and q + 2 * p >= 1 - dmin, "(e) q+e^eps p = 0.5 >= 1-delta = 0.5 (tight)")
check(p + 2 * q == 1 and p + 2 * q >= 1 - dmin and p + 2 * q - (1 - dmin) == H, "(e) p+e^eps q = 1 >= 0.5 (slack 0.5)")

# ---- S08 plotted geometry (illustrative eps=ln2, delta=0.2) ---------------------------------
E8, d8 = F(2), F(1, 5)
X = lambda q: 130 + 300 * q
Y = lambda p: 350 - 300 * p
corner = (1 - d8) / (1 + E8)
check(corner == F(4, 15), "S08 equal-error corner q=p=(1-delta)/(1+e^eps)=4/15")
deck = DECK.read_text(encoding="utf-8")
poly = [(X(F(0)), Y(F(0))), (X(1 - d8), Y(F(0))), (X(corner), Y(corner)), (X(F(0)), Y((1 - d8)))]
pts = " ".join(f"{float(a):g},{float(b):g}" for a, b in poly)
check(f'points="{pts}"' in deck, f"S08 excluded polygon = {pts}")
lines = {
    "A delta=.2": ((X(1 - d8), Y(F(0))), (X(F(0)), Y((1 - d8) / E8))),
    "B delta=.2": ((X((1 - d8) / E8), Y(F(0))), (X(F(0)), Y(1 - d8))),
    "A delta=0": ((X(F(1)), Y(F(0))), (X(F(0)), Y(F(1) / E8))),
    "B delta=0": ((X(F(1) / E8), Y(F(0))), (X(F(0)), Y(F(1)))),
}
for k, ((x1, y1), (x2, y2)) in lines.items():
    tag = f'x1="{float(x1):g}" y1="{float(y1):g}" x2="{float(x2):g}" y2="{float(y2):g}"'
    check(tag in deck, f"S08 line {k}: {tag}")
check(f'cx="{float(X(corner)):g}" cy="{float(Y(corner)):g}"' in deck, "S08 corner dot at (210,270)")
# excluded region really is {q+2p<0.8 or p+2q<0.8}: sample points
inside = lambda q, p: q + E8 * p < 1 - d8 or p + E8 * q < 1 - d8
check(inside(F(1, 10), F(1, 10)) and inside(F(7, 10), F(0)) and not inside(F(3, 10), F(3, 10)), "S08 shading = union of the two violated half-planes (spot points)")

# ---- S16 bars to scale: 0.5 -> 150 px above baseline 220 ----------------------------------
s16 = deck[deck.index("<!-- S16"):deck.index("<!-- S17")]
bars = re.findall(r'<rect x="(\d+)" y="70" width="50" height="(\d+)" fill="(#003876|#F59E0B)"/>', s16)
check(len(bars) == 4 and all(h == "150" for _, h, _ in bars), "S16 four bars of mass 0.5 at height 150 (scale 300/unit)")

# ---- structure: IDs, counts, timing ---------------------------------------------------------
note = NOTE.read_text(encoding="utf-8")
ids_deck = re.findall(r"<!-- (S\d+[a-z0-9]*) — ", deck)
ids_note = re.findall(r"<!-- (S\d+[a-z0-9]*) — ", note)
check(ids_deck == ids_note and len(ids_deck) == 29, f"comment-ID sequence deck == note ({len(ids_deck)} IDs)")
titles_deck = re.findall(r"<!-- S\w+ — (.*?) -->", deck)
titles_note = re.findall(r"<!-- S\w+ — (.*?) -->", note)
check(titles_deck == titles_note, "comment titles deck == note")
nslides = len(re.findall(r'<div class="slide[ "]', deck))
check(nslides == 29 and "1 / 29" in deck and len(re.findall(r"<article[ >]", note)) == 29,
      "29 slides, counter 1 / 29, 29 articles")
cids = re.findall(r"<!-- (S\d+[a-z0-9]*) — ", deck)
check(cids == re.findall(r"<!-- (S\d+[a-z0-9]*) — ", note) and re.findall(r'<div class="slide[^>]*data-slide-id="([^"]+)"', deck) == cids and re.findall(r'<article[^>]*data-slide-id="([^"]+)"', note) == cids, "data-slide-id on every slide and article equals the comment IDs")
heads = [int(n) for n in re.findall(r"<article[^>]*>\n<h2>(\d+)\. ", note)]
check(heads == list(range(1, 30)), "article numbers 1..29 in order")
pace = re.findall(r'<p class="pace">([^&]*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', note)
acc = F(0)
ok_t = len(pace) == 29
sec = {}
for name, m, el in pace:
    acc += F(m)
    ok_t &= F(el) == acc
    sec[name] = sec.get(name, F(0)) + F(m)
check(ok_t and acc == 60, f"timing: 29 pace lines, running sums equal elapsed, total {float(acc):g} min")
plan = {"Deriving the bounds": 20, "Vacuous guarantee": 10, "Finite mechanism": 25, "Solution checks": 5}
check(sec == {k: F(v) for k, v in plan.items()}, "section budgets " + ", ".join(f"{k} {float(v):g}" for k, v in sec.items()))
plan_min = {"S01": .5, "S02": .5, "S03": .5, "S04": 3, "S05": 5, "S06": 3, "S07": 3, "S08": 3, "S09": 1.5,
            "S10": .5, "S11": 4, "S12": 3, "S13": 2.5, "S14": .5, "S15": 2, "S16": 2, "S17": 2, "S18": 2,
            "S19": 3, "S20": 2, "S21": 4, "S22": 1.5, "S23": 2, "S24": 2, "S25": 2, "S26": .5, "S27": 2,
            "S28": 1.5, "S29": 1}
check([F(m) for _, m, _ in pace] == [F(str(plan_min[i])) for i in ids_note], "per-row minutes equal plan-v1 rows S01-S29")
check("katex-error" not in note and "ldquo;" not in re.sub(r"&ldquo;", "", note) and "&amp;mdash;" not in note,
      "note: no katex-error / orphan entity fragments in source")

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
