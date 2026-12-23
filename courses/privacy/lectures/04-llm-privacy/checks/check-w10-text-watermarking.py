#!/usr/bin/env python3
"""Numerical and structural checks for Week 10, Text Watermarking (lecture + note).

Run from the repository root:
    python3 -I courses/privacy/lectures/04-llm-privacy/checks/check-w10-text-watermarking.py

Covers: the promotion algebra (Z, q_G, q_G - g, endpoints, eta -> 0 limit, the
q_G > gamma counterexample), the four-token toy, the ln 3 question, the toy-null
binomial moments and tails, the expected-z length formula, every plotted bar
coordinate in the deck, and the deck/note ID, title and timing structure.
"""
import math
import re
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path("courses/privacy/lectures/04-llm-privacy")
DECK = ROOT / "w10-text-watermarking.html"
NOTE = ROOT / "w10-text-watermarking-note.html"

fails = 0


def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1


def close(a, b, tol=1e-12):
    return abs(a - b) <= tol


# ---------------------------------------------------------------- promotion
def Z(b, g):
    return 1 + (b - 1) * g


def qG(b, g):
    return b * g / Z(b, g)


grid_g = [F(k, 20) for k in range(0, 21)]
grid_b = [F(11, 10), F(3, 2), F(2), F(3), F(10)]

check("Z = b g + (1 - g) = 1 + (b - 1) g (exact, grid)",
      all(b * g + (1 - g) == Z(b, g) for b in grid_b for g in grid_g))
check("q_G - g = (b - 1) g (1 - g) / Z (exact, grid)",
      all(qG(b, g) - g == (b - 1) * g * (1 - g) / Z(b, g) for b in grid_b for g in grid_g))
check("q_G - g > 0 for 0 < g < 1 and b > 1 (exact, grid)",
      all(qG(b, g) - g > 0 for b in grid_b for g in grid_g if 0 < g < 1))
check("Z >= 1 for b > 1, 0 <= g <= 1", all(Z(b, g) >= 1 for b in grid_b for g in grid_g))
check("endpoint g = 0 gives q_G = 0", all(qG(b, F(0)) == 0 for b in grid_b))
check("endpoint g = 1 gives q_G = 1", all(qG(b, F(1)) == 1 for b in grid_b))
check("eta -> 0 limit: max |q_G - g| -> 0 (eta = 1e-8)",
      max(abs(qG(math.exp(1e-8), g / 100) - g / 100) for g in range(101)) < 1e-8)
check("q_G > g does not imply q_G > gamma: gamma = .5, g = .1, b = 2 gives 2/11",
      qG(F(2), F(1, 10)) == F(2, 11) and F(2, 11) > F(1, 10) and F(2, 11) < F(1, 2))
check("2/11 displayed as 0.18", f"{2/11:.2f}" == "0.18")

# ---------------------------------------------------------------- four-token toy
p = {"A": F(4, 10), "B": F(3, 10), "C": F(2, 10), "D": F(1, 10)}
G = {"B", "D"}
gamma = F(len(G), len(p))
g = sum(p[v] for v in G)
b = F(2)  # eta = ln 2
check("toy: e^(ln 2) = 2", close(math.exp(math.log(2)), 2.0))
check("toy: gamma = 2/4 = 0.5, g = 0.4", gamma == F(1, 2) and g == F(2, 5))
w = {v: (b * p[v] if v in G else p[v]) for v in p}
check("toy: green weights 0.8, other weights 0.6",
      sum(w[v] for v in G) == F(4, 5) and sum(w[v] for v in p if v not in G) == F(3, 5))
Zt = sum(w.values())
check("toy: Z = 1.4 = 1 + (2 - 1)(0.4)", Zt == F(7, 5) == Z(b, g))
q = {v: w[v] / Zt for v in p}
check("toy: final distribution (2/7, 3/7, 1/7, 1/7)",
      [q[v] for v in "ABCD"] == [F(2, 7), F(3, 7), F(1, 7), F(1, 7)])
check("toy: final distribution sums to 1", sum(q.values()) == 1)
check("toy: green total 4/7 = formula q_G", q["B"] + q["D"] == F(4, 7) == qG(b, g))
check("toy: 4/7 displayed as 0.571", f"{4/7:.3f}" == "0.571")

# ---------------------------------------------------------------- ln 3 question
check("ln 3 question: b = 3, q_G = 0.75", close(math.exp(math.log(3)), 3.0) and qG(F(3), F(1, 2)) == F(3, 4))

# ---------------------------------------------------------------- toy null
n, gam = 100, F(1, 2)


def pmf(n, k, gm):
    return math.comb(n, k) * gm ** k * (1 - gm) ** (n - k)


mean = sum(k * pmf(n, k, gam) for k in range(n + 1))
var = sum((k - mean) ** 2 * pmf(n, k, gam) for k in range(n + 1))
check("binomial mean n gamma = 50 (exact sum)", mean == 50 == n * gam)
check("binomial variance n gamma (1 - gamma) = 25 (exact sum)", var == 25 == n * gam * (1 - gam))
check("z = (65 - 50) / 5 = 3", (65 - 50) / math.sqrt(25) == 3)
tail_norm = 0.5 * math.erfc(3 / math.sqrt(2))
check("normal tail 1 - Phi(3) ~ 0.00135", f"{tail_norm:.5f}" == "0.00135")
ge65 = sum(pmf(n, k, gam) for k in range(65, n + 1))
gt65 = sum(pmf(n, k, gam) for k in range(66, n + 1))
eq65 = pmf(n, 65, gam)
check("exact P(C >= 65) ~ 0.00176", f"{float(ge65):.5f}" == "0.00176")
check("exact P(C > 65) = P(C >= 66) ~ 0.00089", f"{float(gt65):.5f}" == "0.00089")
check("P(C >= 65) and P(C > 65) differ by P(C = 65) ~ 0.00086",
      ge65 - gt65 == eq65 and f"{float(eq65):.5f}" == "0.00086")
check("normal value understates the exact tail: 0.00135 < 0.00176", tail_norm < float(ge65))
check("z has null mean 0 and variance 1 (exact sums, n = 100)",
      sum((k - 50) / F(5) * pmf(n, k, gam) for k in range(n + 1)) == 0
      and sum(((k - 50) / F(5)) ** 2 * pmf(n, k, gam) for k in range(n + 1)) == 1)
check("illustrative indicators (1,0,1,1,0,1,0,1,1,0) give C = 6", sum([1, 0, 1, 1, 0, 1, 0, 1, 1, 0]) == 6)
pm10 = [pmf(10, k, gam) for k in range(11)]
check("Bin(10, .5) max pmf at k = 5 is 0.246", max(pm10) == pm10[5] and f"{float(pm10[5]):.3f}" == "0.246")


# ---------------------------------------------------------------- expected z
def Ez(qq, gm, nn):
    return (qq - gm) * math.sqrt(nn / (gm * (1 - gm)))


for nn in (25, 100, 7):
    direct = (nn * 0.75 - nn * 0.5) / math.sqrt(nn * 0.5 * 0.5)
    check(f"E[z] formula equals direct expectation, n = {nn}", close(Ez(0.75, 0.5, nn), direct, 1e-12))
check("E[z] = 0.5 sqrt(n) for gamma = .5, q = .75", all(close(Ez(0.75, 0.5, nn), 0.5 * math.sqrt(nn)) for nn in (1, 25, 100)))
check("E[z] = 2.5 at n = 25 and 5 at n = 100", close(Ez(0.75, 0.5, 25), 2.5) and close(Ez(0.75, 0.5, 100), 5.0))

# ---------------------------------------------------------------- deck structure
deck = DECK.read_text(encoding="utf-8")
note = NOTE.read_text(encoding="utf-8")
ID_RE = re.compile(r"<!-- (S\d+[a-z0-9]*) — (.*?) -->")
dk = ID_RE.findall(deck)
nt = ID_RE.findall(note)
check(f"deck comment IDs == note comment IDs ({len(dk)} entries)", [i for i, _ in dk] == [i for i, _ in nt])
check("deck titles == note titles", dk == nt)
nslides = len(re.findall(r'<div class="slide[ "]', deck))
check(f"one comment per slide ({nslides} slides)", nslides == len(dk))
m = re.search(r'id="slideNum">1 / (\d+)<', deck)
check("slide counter total matches slide count", m is not None and int(m.group(1)) == nslides)
narts = len(re.findall(r"<article", note))
check(f"one note article per slide ({narts})", narts == nslides)
check("data-slide-id sequence == comment IDs in deck and note", (lambda I, C: I(deck) == C(deck) and I(note) == C(note) and I(deck) == I(note) and len(I(deck)) > 0)(lambda t: re.findall(r'data-slide-id="([^"]+)"', t), lambda t: re.findall(r'<!-- (S\d+[a-z0-9]*) — ', t)))
check("no epsilon variant \\epsilon in deck or note", "\\epsilon" not in deck and "\\epsilon" not in note)

# ---------------------------------------------------------------- timing
PLAN = {
    "Origin and motivation": ["S01", "S02", "S03", "S04", "S05", "S06a", "S06b"],
    "Probability promotion": ["S07", "S08", "S09", "S10", "S11", "S12", "S13", "S14a", "S14b",
                              "S15", "S16", "S17", "S18", "S19"],
    "Toy-null detection": ["S20", "S21", "S22", "S23", "S24", "S25", "S26", "S27", "S28", "S29",
                           "S30", "S31", "S32", "S33"],
    "Worked questions": ["S34", "S35", "S36", "S37", "S38", "S39", "S40", "S41", "S42", "S43"],
    "SynthID context": ["S44", "S45", "S46", "S47"],
    "Synthesis": ["S48", "S49", "S50", "S51", "S52"],
}
BUDGET = {"Origin and motivation": 15, "Probability promotion": 30, "Toy-null detection": 30,
          "Worked questions": 25, "SynthID context": 10, "Synthesis": 10}
PACE_RE = re.compile(r'<p class="pace">(.*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>')
paces = PACE_RE.findall(note)
check(f"one pace line per article ({len(paces)})", len(paces) == narts)
order = [i for i, _ in nt]
check("note ID order matches plan section order", order == [i for s in PLAN.values() for i in s])
sec_of = {i: s for s, ids in PLAN.items() for i in ids}
check("pace section label matches plan section for every article",
      len(paces) == len(order) and all(paces[k][0] == sec_of.get(order[k]) for k in range(len(order))))
sums = {s: F(0) for s in PLAN}
run = F(0)
elapsed_ok = True
for k, (sec, mins, el) in enumerate(paces):
    if sec in sums:
        sums[sec] += F(mins)
    run += F(mins)
    if F(el) != run:
        elapsed_ok = False
for s in PLAN:
    check(f"section '{s}' sums to {BUDGET[s]} min (got {float(sums[s]):g})", sums[s] == BUDGET[s])
check("elapsed column is cumulative", elapsed_ok)
check(f"elapsed ends at 120 min (got {float(run):g})", run == 120 and paces and F(paces[-1][2]) == 120)
check("note intro states 120 min", "120 min" in note.split("<article")[0])

# ---------------------------------------------------------------- plotted bars


def slide_block(sid):
    i = deck.index(f"<!-- {sid} — ")
    j = deck.find("<!-- S", i + 5)
    return deck[i:j]


RECT_RE = re.compile(r'<rect class="w10l-bar" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)" fill="([^"]+)"')
GREEN, GREY, BLUE = "#2e8b57", "#8a97a5", "#003876"


def check_bars(sid, base, scale, spec):
    """spec: list of (x, width, value, fill-or-None) in drawing order."""
    rects = RECT_RE.findall(slide_block(sid))
    ok = len(rects) == len(spec)
    worst = 0.0
    for (x, y, wd, h, fill), (ex, ew, val, ef) in zip(rects, spec):
        x, y, wd, h = map(float, (x, y, wd, h))
        eh = scale * float(val)
        worst = max(worst, abs(x - ex), abs(wd - ew), abs(h - eh), abs(y - (base - eh)))
        if ef is not None and fill != ef:
            ok = False
    ok = ok and worst <= 0.051
    check(f"{sid}: {len(spec)} bars match formula coordinates (max dev {worst:.3f})", ok)


uni = [F(1, 4)] * 4
toy = [p[v] for v in "ABCD"]
col = [GREEN if v in G else GREY for v in "ABCD"]
check_bars("S09", 270, 500,
           [(c - 35, 70, val, col[k]) for k, (c, val) in enumerate(zip([130, 230, 330, 430], uni))]
           + [(c - 35, 70, val, col[k]) for k, (c, val) in enumerate(zip([590, 690, 790, 890], toy))])
check("S09: panel green masses are 0.5 and 0.4", sum(uni[k] for k in (1, 3)) == F(1, 2) and g == F(2, 5))
check_bars("S16", 270, 400,
           [(c - 35, 70, val, col[k]) for k, (c, val) in enumerate(zip([120, 220, 320, 420], toy))]
           + [(650 - 55, 110, gamma, "none"), (850 - 55, 110, g, GREEN)])
s18 = []
for k, (c, v) in enumerate(zip([160, 380, 600, 820], "ABCD")):
    s18.append((c - 85, 70, p[v], col[k]))
    s18.append((c + 15, 70, q[v], col[k]))
check_bars("S18", 270, 500, s18)
check_bars("S23", 260, 900, [(100 + 80 * k - 25, 50, pm10[k], BLUE) for k in range(11)])
check_bars("S39", 270, 45, [(350 - 80, 160, Ez(0.75, 0.5, 25), BLUE), (650 - 80, 160, Ez(0.75, 0.5, 100), BLUE)])
lab18 = slide_block("S18")
check("S18: promoted labels 2/7, 3/7, 1/7, 1/7 present",
      all(s in lab18 for s in ("$2/7$", "$3/7$", "$1/7$")))

print("ALL PASS" if fails == 0 else f"{fails} FAILED")
sys.exit(0 if fails == 0 else 1)
