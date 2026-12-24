"""W5 problem-session checks for courses/privacy/lectures/02-private-learning/w05-problems.html.

Run from the repo root:  python3 -I courses/privacy/lectures/02-private-learning/checks/w5p_check.py
Exact arithmetic uses fractions; prints PASS lines and ends with ALL PASS.
Evidence E12 (random record, additive slack, MSE, coupling) and E16 (arithmetic checks).
"""
import itertools
import math
import random
import re
from fractions import Fraction as F
from pathlib import Path

BASE = Path("courses/privacy/lectures/02-private-learning")
DECK = BASE / "w05-problems.html"
NOTE = BASE / "w05-problems-note.html"
fails = 0


def check(cond, msg):
    global fails
    if cond:
        print("PASS", msg)
    else:
        fails += 1
        print("FAIL", msg)


def law(D):
    """Output law of M(D)=x_I, I uniform: point -> exact mass."""
    n = len(D)
    out = {}
    for x in D:
        out[x] = out.get(x, F(0)) + F(1, n)
    return out


def prob(lawd, S):
    return sum((m for x, m in lawd.items() if x in S), F(0))


def subsets(points):
    pts = sorted(points)
    for r in range(len(pts) + 1):
        for c in itertools.combinations(pts, r):
            yield set(c)


# ---- Midterm Q2(a): pure-DP failure ----
ok = True
for n in range(1, 9):
    D = [(1, 0)] + [(0, 1)] * (n - 1)
    Dp = [(0, 1)] * n
    pD, pDp = prob(law(D), {(1, 0)}), prob(law(Dp), {(1, 0)})
    ok &= pD == F(1, n) and pDp == 0
    ok &= all(pD > math.exp(e) * pDp for e in [0, 1, 10, 100])     # pure DP fails for every eps tried
    # (eps, delta)-DP on this pair forces delta >= 1/n for every eps
    ok &= all(pD > math.exp(e) * pDp + F(999, 1000) / n for e in [0, 1, 50])
check(ok, "Q2(a): unique-vector pair gives masses 1/n vs 0 (n=1..8); fails e^eps*0; needs delta>=1/n")

# S09 table: column sums
ok = all(F(n - 1, n) + F(1, n) == 1 for n in range(1, 50))
check(ok, "S09 table: (n-1)/n + 1/n = 1 and 1 + 0 = 1")

# ---- Midterm Q2(b): additive slack 1/n, brute force ----
pts = [(1, 0), (0, 1), (-1, 0), (0, -1)]
ok, worst = True, {}
for n in range(1, 5):
    w = F(0)
    for D in itertools.product(pts, repeat=n):
        LD = law(D)
        for j in range(n):
            for v in pts:
                Dp = list(D); Dp[j] = v
                LDp = law(Dp)
                for S in subsets(pts):
                    diff = prob(LD, S) - prob(LDp, S)
                    ind = F(int(D[j] in S) - int(v in S), n)
                    ok &= diff == ind and diff in (F(-1, n), F(0), F(1, n))
                    w = max(w, abs(diff))
    worst[n] = w
check(ok, "Q2(b): difference = [1{x_j in S} - 1{x_j' in S}]/n for all D in C4^n, n<=4, all j, x_j', S")
check(all(worst[n] == F(1, n) for n in worst), "Q2(b): max |difference| = 1/n exactly (sharp), n=1..4")

# ---- Midterm Q2(c): MSE identity ----
def mse(D):
    n = len(D)
    mu = (sum(x for x, _ in D) / n, sum(y for _, y in D) / n)
    e = sum((x - mu[0]) ** 2 + (y - mu[1]) ** 2 for x, y in D) / n
    return e, mu


def pyth():  # rational points on the unit circle
    t = F(random.randint(-20, 20), random.randint(1, 20))
    return ((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t))


random.seed(5)
ok = True
for _ in range(300):
    n = random.randint(1, 7)
    D = [random.choice([pyth(), (1, 0), (0, -1)]) for _ in range(n)]
    D = [(F(x), F(y)) for x, y in D]
    assert all(x * x + y * y == 1 for x, y in D)
    e, mu = mse(D)
    ok &= e == 1 - (mu[0] ** 2 + mu[1] ** 2) and 0 <= e <= 1
check(ok, "Q2(c): E||x_I-mu||^2 = 1-||mu||^2 exactly on 300 random rational unit-circle datasets; in [0,1]")

e0, _ = mse([(F(1), F(0))] * 5)
e1, mu1 = mse([(F(1), F(0))] * 3 + [(F(-1), F(0))] * 3)
check(e0 == 0 and e1 == 1 and mu1 == (0, 0), "S19: identical records error 0; balanced opposite records mu=0, error 1")

ang = [20, 70, 110, 200]
P = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in ang]
mux, muy = sum(p[0] for p in P) / 4, sum(p[1] for p in P) / 4
err = sum((x - mux) ** 2 + (y - muy) ** 2 for x, y in P) / 4
check(abs(mux) < 1e-12 and abs(muy - 0.46985) < 5e-6 and abs(err - (1 - muy ** 2)) < 1e-12
      and round(err, 3) == 0.779 and round(muy, 3) == 0.470,
      f"S16: mu=({mux:.1e},{muy:.5f}), error {err:.5f} = 1-||mu||^2 (~0.779)")

# ---- HW1 Q4: exact laws and coupling ----
BOT = "bot"


def law_a(D, d):
    return {tuple(D): d, BOT: 1 - d}


def law_b(D, d):
    out = {}
    for c in itertools.product([0, 1], repeat=len(D)):
        p = F(1)
        for ci in c:
            p *= d if ci else 1 - d
        y = tuple(x if ci else BOT for x, ci in zip(D, c))
        out[y] = out.get(y, F(0)) + p
    return out


def max_event_gap(L1, L2):
    # sup over events of P1(S)-P2(S) = total variation = sum of positive parts
    keys = set(L1) | set(L2)
    return sum((max(F(0), L1.get(k, F(0)) - L2.get(k, F(0))) for k in keys), F(0))


ok_a, ok_b, ok_c = True, True, True
for d in [F(1, 100), F(1, 10), F(1, 3)]:
    for n in range(1, 5):
        for D in itertools.product([0, 1, 2], repeat=n):
            for j in range(n):
                for v in [0, 1, 2]:
                    if v == D[j]:
                        continue
                    Dp = list(D); Dp[j] = v
                    ga = max(max_event_gap(law_a(D, d), law_a(Dp, d)), max_event_gap(law_a(Dp, d), law_a(D, d)))
                    gb = max(max_event_gap(law_b(D, d), law_b(Dp, d)), max_event_gap(law_b(Dp, d), law_b(D, d)))
                    ok_a &= ga == d
                    ok_b &= gb == d
                    # coupling: same coins; outputs differ iff coin j reveals
                    mism = F(0)
                    for c in itertools.product([0, 1], repeat=n):
                        p = F(1)
                        for ci in c:
                            p *= d if ci else 1 - d
                        A = tuple(x if ci else BOT for x, ci in zip(D, c))
                        Ap = tuple(x if ci else BOT for x, ci in zip(Dp, c))
                        mism += p if A != Ap else 0
                    ok_c &= mism == d
check(ok_a, "HW1 4(a): exact sup_S |P(S)-P'(S)| = delta for all neighbours, n<=4, delta in {1/100,1/10,1/3}")
check(ok_b, "HW1 4(b): exact sup_S |P(S)-P'(S)| = delta (not n*delta), independent coins, same grid")
check(ok_c, "Coupling: Pr[A != A'] = Pr[coin j reveals] = delta exactly")

# (b) for a non-independent joint law (all coins equal = mechanism (a) shape) still gives delta
ok = True
for d in [F(1, 10)]:
    for n in range(1, 4):
        D = tuple([0] * n); Dp = (1,) + D[1:]
        La = {D: d, tuple([BOT] * n): 1 - d}
        Lb = {Dp: d, tuple([BOT] * n): 1 - d}
        ok &= max_event_gap(La, Lb) == d
check(ok, "HW1 4(b): perfectly correlated coins also give gap delta (privacy needs only the marginal)")

# Expected counts and at-least-one
ok = True
for d in [F(1, 100), F(1, 10), F(1, 3)]:
    for n in range(1, 8):
        ERa = n * d
        ERb = sum(k * math.comb(n, k) * d ** k * (1 - d) ** (n - k) for k in range(n + 1))
        ok &= ERa == n * d and ERb == n * d
        ok &= 1 - (1 - d) ** n >= d
check(ok, "S26: E R = n*delta for (a) and Bin(n,delta); P[R>=1]: delta vs 1-(1-delta)^n >= delta")
v = 1 - 0.99 ** 100
check(abs(v - 0.63397) < 5e-6 and round(v, 3) == 0.634, f"S26: 1-0.99^100 = {v:.5f} ~ 0.634")

# ---- SVG coordinates ----
deck = DECK.read_text(encoding="utf-8")
note = NOTE.read_text(encoding="utf-8")


def px(cx, cy, r, deg):
    return (round(cx + r * math.cos(math.radians(deg)), 1), round(cy - r * math.sin(math.radians(deg)), 1))


ok = True
for deg, (x, y) in zip([30, 150, 270], [(340.9, 87.5), (159.1, 87.5), (250, 245)]):
    ok &= px(250, 140, 105, deg) == (x, y) and f'cx="{x:g}" cy="{y:g}"' in deck
check(ok, "S06 SVG: records at 30/150/270 deg on centre (250,140), r=105")
ok = all(f'cx="{x:g}" cy="{y:g}"' in deck for x, y in [px(250, 140, 105, a) for a in ang])
ok &= 'x2="250" y2="90.7"' in deck and 'y="81.7"' in deck and round(140 - 105 * muy, 1) == 90.7
check(ok, "S16 SVG: records at 20/70/110/200 deg; mu drawn at (250, 90.7)")
ok = px(250, 170, 105, 0) == (355, 170) and px(250, 170, 105, 90) == (250, 65) and px(760, 170, 105, 90) == (760, 65)
ok &= px(760, 170, 105, 180) == (655, 170) and all(s in deck for s in ['cx="355" cy="170"', 'cx="250" cy="65"', 'cx="760" cy="65"', 'cx="655" cy="170"'])
check(ok, "S07/S19 SVG: (1,0), (0,1), -u placed on circles centred (250,170) and (760,170)")

# ---- Structure, timing, notation ----
ids_deck = re.findall(r"<!-- (S\d+[a-z]?) — ", deck)
ids_note = re.findall(r"<!-- (S\d+[a-z]?) — ", note)
check(ids_deck == ids_note and len(ids_deck) == 29, f"IDs: deck and note share {len(ids_deck)} comment IDs in order")
check(len(re.findall(r'<div class="slide[ "]', deck)) == 29 and "1 / 29" in deck and len(re.findall(r"<article[ >]", note)) == 29,
      "Counts: 29 slides, counter 1 / 29, 29 note articles")
heads = re.findall(r"<article[^>]*>\n<h2>(\d+)\. ", note)
check(heads == [str(i) for i in range(1, 30)], "Note: article headings numbered 1..29")
check(re.findall(r'data-slide-id="([^"]+)"', deck) == re.findall(r'data-slide-id="([^"]+)"', note) == re.findall(r"<!-- (S\w+) \u2014", deck), "data-slide-id sequences: deck == note == comment IDs")

pace = re.findall(r'<p class="pace">([^&]*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', note)
acc, ok_t, sec = 0.0, len(pace) == 29, {}
for name, m, el in pace:
    acc += float(m)
    ok_t &= abs(acc - float(el)) < 1e-9
    sec[name] = sec.get(name, 0) + float(m)
check(ok_t and abs(acc - 60) < 1e-9, f"Timing: 29 pace lines, running sums match elapsed, total {acc:g} min")
want = {"Recall": 5, "Pure-DP failure": 15, "Slack and utility": 25, "Disclosure patterns": 10, "Check": 5}
check(sec == want, f"Sections: {sec}")
check("\\epsilon" not in deck.replace("\\varepsilon", "") and "\\epsilon" not in note.replace("\\varepsilon", ""),
      "Notation: no bare \\epsilon")
check("neighbor" not in (deck + note).replace("neighboring datasets", ""), "Spelling: neighbour (outside verbatim quotes)")

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
raise SystemExit(1 if fails else 0)
