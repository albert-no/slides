"""Checks for courses/privacy/lectures/04-llm-privacy/w10-problems.html (+ note).

Run from the repo root:
    python3 -I courses/privacy/lectures/04-llm-privacy/checks/check-w10-problems.py

Homework 4, Problem 2(a)-(b) (hw4.tex lines 95-153; job evidence E12). sympy is not
installed here, so the algebraic identities are checked exactly with a small polynomial
class over Fraction coefficients in the variables (a, x, y, d) with a = e^eps, d = delta,
plus exact grid checks. Prints PASS lines and ends with ALL PASS.
"""
import itertools
import re
from fractions import Fraction as F
from pathlib import Path

BASE = Path("courses/privacy/lectures/04-llm-privacy")
DECK = BASE / "w10-problems.html"
NOTE = BASE / "w10-problems-note.html"
fails = 0


def check(cond, msg):
    global fails
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        fails += 1


# ---- tiny exact polynomial ring in (a, x, y, d) ----------------------------------------
class P:
    def __init__(self, t=None):
        self.t = {k: v for k, v in (t or {}).items() if v != 0}

    @staticmethod
    def c(v):
        return P({(0, 0, 0, 0): F(v)})

    def __add__(self, o):
        o = o if isinstance(o, P) else P.c(o)
        t = dict(self.t)
        for k, v in o.t.items():
            t[k] = t.get(k, 0) + v
        return P(t)

    __radd__ = __add__

    def __neg__(self):
        return P({k: -v for k, v in self.t.items()})

    def __sub__(self, o):
        return self + (-(o if isinstance(o, P) else P.c(o)))

    def __rsub__(self, o):
        return P.c(o) - self

    def __mul__(self, o):
        o = o if isinstance(o, P) else P.c(o)
        t = {}
        for k1, v1 in self.t.items():
            for k2, v2 in o.t.items():
                k = tuple(i + j for i, j in zip(k1, k2))
                t[k] = t.get(k, 0) + v1 * v2
        return P(t)

    __rmul__ = __mul__

    def __eq__(self, o):
        o = o if isinstance(o, P) else P.c(o)
        return (self - o).t == {}


a, x, y, d = (P({tuple(int(i == j) for i in range(4)): F(1)}) for j in range(4))
J = y - x

# ---- part (a): the two ceilings --------------------------------------------------------
# ceiling 1: y <= a x + d (event B=1, order (D1,D0)); ceiling 2: 1-x <= a(1-y) + d (B=0, (D0,D1))
check(J - ((a - 1) * x + d) == y - a * x - d,
      "identity: J-((a-1)x+d) = y-(ax+d), so (1) J<=(a-1)x+d <=> ceiling 1 (symbolic)")
check(a * J - ((a - 1) * (1 - x) + d) == (1 - x) - (a * (1 - y) + d),
      "identity: aJ-((a-1)(1-x)+d) = (1-x)-(a(1-y)+d), so (2) aJ<=(a-1)(1-x)+d <=> ceiling 2 (symbolic)")
# corrected complement ceiling: a*(y - (1 - a^-1 (1-x-d))) = a y - a + 1 - x - d
check(a * y - a + (1 - x - d) == (1 - x) - (a * (1 - y) + d),
      "identity: a*(y-[1-a^-1(1-x-d)]) = (1-x)-(a(1-y)+d); a>0 so ceiling 2 <=> y <= 1-a^-1(1-x-d) (upward ceiling)")
s = (J - ((a - 1) * x + d)) + (a * J - ((a - 1) * (1 - x) + d))
check(s == (a + 1) * J - (a - 1) - 2 * d,
      "identity: (1)+(2) gives (a+1)J-(a-1)-2d, x eliminated, no division by a-1 (symbolic)")

# Exact grids. eps grid via a = e^eps in {1, 5/4, 3/2, 2, 3, 7}; x, y, delta on a 1/10 grid.
AS = [F(1), F(5, 4), F(3, 2), F(2), F(3), F(7)]
G = [F(i, 10) for i in range(11)]
ok_c1 = ok_c2 = ok_comb = ok_loose = ok_up = ok_le1 = True
n_feas = 0
for A, X, Y, D in itertools.product(AS, G, G, G):
    c1 = Y <= A * X + D
    c2 = 1 - X <= A * (1 - Y) + D
    ok_c1 &= (c1 == (Y - X <= (A - 1) * X + D))
    ok_c2 &= (c2 == (Y <= 1 - (1 - X - D) / A)) and (c2 == (A * (Y - X) <= (A - 1) * (1 - X) + D))
    # upward: if (x,y) satisfies ceiling 2 so does (x,y') for every y' <= y
    if c2:
        ok_up &= all(1 - X <= A * (1 - Yp) + D for Yp in G if Yp <= Y)
    if c1 and c2:
        n_feas += 1
        ok_comb &= (Y - X <= (A - 1 + 2 * D) / (A + 1))
        ok_loose &= (Y - X <= A - 1 + D)
    ok_le1 &= ((A - 1 + 2 * D) / (A + 1) <= 1)
check(ok_c1, "grid: ceiling 1 y<=ax+d <=> J<=(a-1)x+d (6 values of a, 11^3 points, exact)")
check(ok_c2, "grid: ceiling 2 1-x<=a(1-y)+d <=> y<=1-a^-1(1-x-d) <=> aJ<=(a-1)(1-x)+d (exact)")
check(ok_up, "grid: ceiling 2 is downward-closed in y (points upward: caps y, never floors it)")
check(ok_comb and n_feas > 0, f"grid: every point meeting both ceilings has J<=(a-1+2d)/(a+1) ({n_feas} points)")
check(ok_loose, "grid: every point meeting ceiling 1 has J<=a-1+d (loose bound)")
check(ok_le1, "grid: (a-1+2d)/(a+1) <= 1 whenever d<=1 (combined bound never needs clipping)")

# Source line 138 (printed): TPR >= 1 - a^-1 (1-FPR) - d a^-1. Differs from corrected RHS unless d=0.
ok_src = True
for A, X, D in itertools.product(AS, G, G):
    printed = 1 - (1 - X) / A - D / A
    corrected = 1 - (1 - X) / A + D / A
    ok_src &= ((printed == corrected) == (D == 0))
check(ok_src, "source line 138: printed RHS 1-a^-1(1-x)-d a^-1 equals corrected RHS only when delta=0 (sign error)")
A, D = F(2), F(1, 10)
X = Y = F(0)
check((Y <= A * X + D) and (1 - X <= A * (1 - Y) + D) and not (Y >= 1 - (1 - X) / A - D / A)
      and 1 - (1 + D) / A == F(45, 100),
      "always-0 test x=y=0 meets both ceilings at a=2, d=.1 but violates printed floor y>=0.45 (S14)")
# line 142: (a - a^-1) x = (1 - a^-1)(1 - d) is the corrected intersection
ok142 = True
for A, D in itertools.product(AS[1:], G):
    xs = (1 - D) / (A + 1)
    ys = (A + D) / (A + 1)
    ok142 &= ((A - 1 / A) * xs == (1 - 1 / A) * (1 - D))
    ok142 &= (ys == A * xs + D) and (ys == 1 - (1 - xs - D) / A)
    ok142 &= (ys - xs == (A - 1 + 2 * D) / (A + 1))
    # printed floor would intersect elsewhere: a x + d = 1 - (1-x)/a - d/a
    xw = F(1) / (A + 1) - D / (A - 1)
    ok142 &= (A * xw + D == 1 - (1 - xw) / A - D / A) and (D == 0 or xw != xs)
check(ok142, "line 142 equation and corner x*=(1-d)/(a+1), y*=(a+d)/(a+1) match the CORRECTED ceiling (a>1); printed form gives x=1/(a+1)-d/(a-1)")

# ---- boundary cases ------------------------------------------------------------------
ok_a1 = all((1 - 1 + 2 * D) / (1 + 1) == D for D in G)
check(ok_a1, "a=1 (eps=0): combined bound equals delta")
check((F(1) - 1 + 0) / 2 == 0, "eps=delta=0: J<=0")
ok_same = all((X + D) == 1 - (1 - X - D) / 1 for X, D in itertools.product(G, G))
check(ok_same, "a=1: both ceilings are the same line y=x+d for every delta (no unique corner)")

# ---- toy eps=ln2, delta=.1 -------------------------------------------------------------
A, D = F(2), F(1, 10)
xs, ys = (1 - D) / (A + 1), (A + D) / (A + 1)
check(xs == F(3, 10) and ys == F(7, 10) and ys - xs == F(2, 5), "toy a=2, d=.1: intersection (.3,.7), gap .4")
check(A * xs + D == ys and F(55, 100) + xs / 2 == ys, "toy: 2(.3)+.1 = .7 and .55+.3/2 = .7")
check(1 - (1 - D) / A == F(55, 100), "toy: ceiling 2 is y = .55 + x/2")
check((A - 1 + 2 * D) / (A + 1) == F(2, 5), "toy: combined bound (1+.2)/3 = .4")
loose = A - 1 + D
check(loose == F(11, 10) and min(loose, 1) == 1, "toy: loose bound 1.1, clipped to 1")

# ---- plotted coordinates ---------------------------------------------------------------
deck = DECK.read_text(encoding="utf-8")
note = NOTE.read_text(encoding="utf-8")


def X_(v):
    return 150 + 360 * F(v)


def Y_(v):
    return 400 - 360 * F(v)


def has_line(x1, y1, x2, y2):
    return f'x1="{float(x1):g}" y1="{float(y1):g}" x2="{float(x2):g}" y2="{float(y2):g}"' in deck


# S22 lines
check(has_line(X_(0), Y_(0), X_(1), Y_(1)), "S22 diagonal y=x from (0,0) to (1,1)")
x_end1 = (1 - D) / A  # 2x+.1 = 1
check(x_end1 == F(45, 100) and has_line(X_(0), Y_(D), X_(x_end1), Y_(1)), "S22 ceiling 1 y=2x+.1 from (0,.1) to (.45,1)")
x_end2 = (1 - F(55, 100)) * 2  # .55 + x/2 = 1
check(x_end2 == F(9, 10) and has_line(X_(0), Y_(F(55, 100)), X_(x_end2), Y_(1)), "S22 ceiling 2 y=.55+x/2 from (0,.55) to (.9,1)")
check(has_line(X_(xs), Y_(xs), X_(xs), Y_(ys)), "S22 gap bracket from (.3,.3) to (.3,.7)")
check(f'cx="{float(X_(xs)):g}" cy="{float(Y_(ys)):g}"' in deck and f'cx="{float(X_(xs)):g}" cy="{float(Y_(xs)):g}"' in deck,
      "S22 dots at corner (.3,.7) and diagonal foot (.3,.3)")
pts = [(0, 0), (0, D), (xs, ys), (x_end2, 1), (1, 1), (1, 0)]
poly = " ".join(f"{float(X_(p)):g},{float(Y_(q)):g}" for p, q in pts)
check(f'points="{poly}"' in deck, f"S22 allowed-region polygon vertices {poly}")
check('x="150" y="40" width="360" height="360"' in deck, "S22 unit square frame")
# S24 bars: value v -> height 200 v above baseline 300
def bar(xpos, v_lo, v_hi):
    return f'x="{xpos}" y="{float(300 - 200 * F(v_hi)):g}" width="150" height="{float(200 * (F(v_hi) - F(v_lo))):g}"' in deck
check(bar(220, 0, 1) and bar(220, 1, loose), "S24 loose bar: 0-1 solid + 1-1.1 hatched")
check(bar(465, 0, min(loose, 1)), "S24 clipped bar height 1")
check(bar(710, 0, F(2, 5)), "S24 combined bar height .4")
check(has_line(140, 300, 980, 300) and has_line(140, 300 - 200, 980, 300 - 200), "S24 baseline and J<=1 reference line")

# ---- structure ---------------------------------------------------------------------------
ids_deck = re.findall(r"<!-- (S\d+[a-z0-9]*) — ", deck)
ids_note = re.findall(r"<!-- (S\d+[a-z0-9]*) — ", note)
check(ids_deck == ids_note == [f"S{i:02d}" for i in range(1, 28)], f"comment-ID sequence deck == note == S01..S27 ({len(ids_deck)})")
check(re.findall(r"<!-- S\w+ — (.*?) -->", deck) == re.findall(r"<!-- S\w+ — (.*?) -->", note), "comment titles deck == note")
check((lambda I, C: I(deck) == C(deck) and I(note) == C(note) and I(deck) == I(note) and len(I(deck)) > 0)(lambda t: re.findall(r'data-slide-id="([^"]+)"', t), lambda t: re.findall(r'<!-- (S\d+[a-z0-9]*) — ', t)), "data-slide-id sequence == comment IDs in deck and note")
nslides = len(re.findall(r'<div class="slide[ "]', deck))
check(nslides == 27 and "1 / 27" in deck and len(re.findall(r"<article[ >]", note)) == 27, "27 slides, counter 1 / 27, 27 articles")
heads = [int(n) for n in re.findall(r"<article[^>]*>\n<h2>(\d+)\. ", note)]
check(heads == list(range(1, 28)), "article numbers 1..27 in order")
pace = re.findall(r'<p class="pace">([^&]*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', note)
acc, ok_t, sec = F(0), len(pace) == 27, {}
for name, m, el in pace:
    acc += F(m)
    ok_t &= (acc == F(el))
    sec[name] = sec.get(name, 0) + F(m)
check(ok_t and acc == 60, f"timing: 27 pace lines, running sums equal elapsed, total {float(acc):g} min")
check(sec == {"DP event bounds": 22, "Combining the bounds": 26, "Geometry and checks": 12},
      "section subtotals 22 / 26 / 12")
plan = [.5, .5, .5, 3, 3, 2, 2, 5, 2.5, 3, .5, 2, 3, 2, 2, 5, 3, 3, 3, 2.5, .5, 2.5, 2, 1.5, 2, 3, .5]
check([F(m) for _, m, _ in pace] == [F(str(v)) for v in plan], "per-row minutes S01-S27")
check("katex-error" not in note and "ldquo;" not in re.sub(r"&ldquo;", "", note) and "&amp;mdash;" not in note,
      "note: no katex-error / orphan entity fragments in source")
check("\\epsilon" not in deck + note, "notation: \\varepsilon only")
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
