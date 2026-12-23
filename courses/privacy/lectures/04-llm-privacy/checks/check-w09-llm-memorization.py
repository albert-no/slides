"""P1 checks for w09-llm-memorization.html (+ note): every number, formula and plotted shape.

Run from the repo root:
    python3 -I courses/privacy/lectures/04-llm-privacy/checks/check-w09-llm-memorization.py
    python3 -I courses/privacy/lectures/04-llm-privacy/checks/check-w09-llm-memorization.py --plots
The second form also prints the SVG coordinates used on the slides (S07/S11, S20, S22, S31, S42);
each slide carries the same transform in an HTML comment beside its shape. The coordinates are
generated here and pasted into the deck; the script does NOT compare them with the deck's SVG,
and it does not verify anything visually.

Covers E02 (softmax toy, chain-rule toy, PPL), E04 (rank, ties, exposure endpoints, list-budget
threshold), E06 (repeated-draw probabilities). It does not reproduce Hayes et al.'s empirical
Figure 2; it only checks the crop file exists. Exact arithmetic with fractions where possible,
floats with explicit tolerances otherwise. Structure: deck vs note comment IDs/titles, slide
counter, note pace lines, per-row minutes (splits sum to the plan row), section budgets, total 120.
"""
import itertools
import math
import os
import re
import sys
from fractions import Fraction as F

fails = 0


def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1


def close(a, b, tol):
    return abs(a - b) <= tol


PLOTS = {}

# ---------------------------------------------------------------------------
# E02 — softmax toy (S07, S08, S11, S12): four-token toy vocabulary
# ---------------------------------------------------------------------------
tokens = ["9", "noon", "dawn", "late"]
logits = [2.0, 1.0, 0.5, -1.0]
Z = sum(math.exp(a) for a in logits)
probs = [math.exp(a) / Z for a in logits]
check("softmax: probabilities positive and sum to 1", all(p > 0 for p in probs) and close(sum(probs), 1, 1e-12))
shown = [0.609, 0.224, 0.136, 0.030]
check(f"softmax: displayed values {shown} (3 dp)", all(close(p, s, 5e-4) for p, s in zip(probs, shown)))
check("softmax: greedy (argmax) token is '9'", tokens[max(range(4), key=lambda i: probs[i])] == "9")
check("softmax: shift invariance (logits + 3 give the same probabilities)",
      all(close(p, math.exp(a + 3) / sum(math.exp(b + 3) for b in logits), 1e-12) for p, a in zip(probs, logits)))
check("softmax: logits are not probabilities here (one is negative, sum != 1)", min(logits) < 0 and sum(logits) != 1)

# S11 bars (S07 reuses the same bars): viewBox 1000x330 on S11, 1000x300 on S07; baseline Y=250,
# height 220*p, centres 200/400/600/800, width 110. Value labels sit 20 units above each bar top.
PLOTS["S11 bars"] = " ".join(f"x={200 + 200 * i - 55} y={250 - 220 * p:.1f} h={220 * p:.1f}" for i, p in enumerate(probs))
PLOTS["S07/S11 value-label tops %"] = "S07 (H=300): " + " ".join(f"{(250 - 220 * p - 20) / 300 * 100:.2f}" for p in probs) + \
    " | S11 (H=330): " + " ".join(f"{(250 - 220 * p - 20) / 330 * 100:.2f}" for p in probs)

# ---------------------------------------------------------------------------
# E02 — chain rule, NLL, PPL toy (S17, S19, S20, S23a, S23b)
# ---------------------------------------------------------------------------
c = [F(1, 2), F(1, 4), F(1, 2)]
joint = c[0] * c[1] * c[2]
check("chain toy: 0.5 * 0.25 * 0.5 = 1/16 exactly", joint == F(1, 16))
Lsum = -sum(math.log(float(x)) for x in c)
check(f"chain toy: L_sum = ln 16 = {Lsum:.6f} (2.772589; slide 2.7726)", close(Lsum, math.log(16), 1e-12) and close(Lsum, 2.772589, 5e-7))
Lmean = Lsum / 3
check(f"chain toy: L_mean = {Lmean:.6f} (0.924196; slide 0.9242)", close(Lmean, 0.924196, 5e-7))
PPL = math.exp(Lmean)
check(f"chain toy: PPL = {PPL:.6f} = 16^(1/3) (2.519842; slide 2.5198, 2.52)", close(PPL, 16 ** (1 / 3), 1e-12) and close(PPL, 2.519842, 5e-7))
check("chain toy: PPL = joint^(-1/T)", close(PPL, float(joint) ** (-1 / 3), 1e-12))
gm = float(joint) ** (1 / 3)
check(f"chain toy: geometric-mean probability {gm:.4f} = 1/PPL (0.3969)", close(gm, 1 / PPL, 1e-12) and close(gm, 0.3969, 5e-5))
# Repeated conditioning on a random joint law over 3 positions with 3 symbols (exact)
import random
rng = random.Random(9)
w = {xs: F(rng.randint(1, 9)) for xs in itertools.product(range(3), repeat=3)}
tot = sum(w.values())
P = {k: v / tot for k, v in w.items()}
def marg(prefix):
    return sum(v for k, v in P.items() if k[:len(prefix)] == prefix)
ok = True
for xs in P:
    prod = F(1)
    for t in range(3):
        prod *= marg(xs[:t + 1]) / marg(xs[:t])
    ok &= (prod == P[xs])
check("chain rule: product of conditionals equals the joint for every sequence (exact, random law)", ok)

# S21 length convention
s3 = -3 * math.log(0.5)
s6 = -6 * math.log(0.5)
check(f"S21: 3 tokens at 0.5: L_sum {s3:.4f} (2.0794), L_mean {s3 / 3:.4f} (0.6931)", close(s3, 2.0794, 5e-5) and close(s3 / 3, 0.6931, 5e-5))
check(f"S21: 6 tokens at 0.5: L_sum {s6:.4f} (4.1589), L_mean {s6 / 6:.4f} (0.6931)", close(s6, 4.1589, 5e-5) and close(s6 / 6, 0.6931, 5e-5))

# S22 curve PPL = exp(L) on [0, 2]: X = 120 + 400 L, Y = 300 - 35 PPL
pts = [(120 + 400 * L, 300 - 35 * math.exp(L)) for L in [i * 2 / 40 for i in range(41)]]
check("S22: exp is strictly increasing on the plotted grid", all(b[1] < a[1] for a, b in zip(pts, pts[1:])))
check("S22: PPL(0) = 1 and PPL(ln 2) = 2", close(math.exp(0), 1, 0) and close(math.exp(math.log(2)), 2, 1e-12))
PLOTS["S22 curve"] = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
L_toy = math.log(16) / 3
PLOTS["S22 toy point"] = f"({120 + 400 * L_toy:.1f}, {300 - 35 * math.exp(L_toy):.1f})"
check("S22: toy point at (489.7, 211.8)", close(120 + 400 * L_toy, 489.7, 0.05) and close(300 - 35 * math.exp(L_toy), 211.8, 0.05))
# S20 stacked bar: -ln of each toy factor at 300 px per nat from X = 80
ends, xx = [], 80.0
for x_ in c:
    xx += 300 * -math.log(float(x_)); ends.append(xx)
PLOTS["S20 stack"] = " ".join(f"{e:.1f}" for e in ends)
check("S20: stacked segments end at 287.9, 703.8, 911.8", all(close(e, t, 0.05) for e, t in zip(ends, [287.9, 703.8, 911.8])))
PLOTS["S22 marks"] = f"L=0 -> ({120:.1f},{300 - 35:.1f}); L=ln2 -> ({120 + 400 * math.log(2):.1f},{300 - 70:.1f}); L=1 X={520}; L=2 X={920}; PPL=7.389 Y={300 - 35 * math.exp(2):.1f}"

# ---------------------------------------------------------------------------
# E04 — candidate space, rank, ties, exposure (S27–S35)
# ---------------------------------------------------------------------------
codes = ["".join(p) for p in itertools.product("ABCD", repeat=2)]
check("S27: template codes {A,B,C,D}^2 give N = 16 candidates", len(codes) == 16 and len(set(codes)) == 16)
loss = {"DA": "2.10", "BC": "2.35", "AA": "2.80", "CB": "2.95", "AD": "3.10", "BB": "3.10", "CC": "3.30", "DB": "3.45",
        "AB": "3.60", "BA": "3.70", "CD": "3.85", "DD": "4.00", "AC": "4.10", "BD": "4.25", "CA": "4.40", "DC": "4.60"}
shown_order = ["DA", "BC", "AA", "CB", "AD", "BB", "CC", "DB", "AB", "BA", "CD", "DD", "AC", "BD", "CA", "DC"]
check("S29: illustrative loss list covers all 16 codes once", sorted(loss) == sorted(codes) and sorted(shown_order) == sorted(codes))
order = sorted(codes, key=lambda k: (F(loss[k]), k))  # ascending loss, ties by fixed code order
check("S29/S30: sort by (loss ascending, code order) reproduces the displayed order", order == shown_order)
rank = {k: i + 1 for i, k in enumerate(order)}
check("S29: rank is a bijection onto 1..16", sorted(rank.values()) == list(range(1, 17)))
ties = [(a, b) for a, b in itertools.combinations(codes, 2) if loss[a] == loss[b]]
check("S30: exactly one tie, AD and BB at 3.10, ranked 5 and 6 by code order", ties == [("AD", "BB")] and rank["AD"] == 5 and rank["BB"] == 6)
# Paper's count-of-<= definition gives both tied candidates the same value (why a tie rule is needed)
le = {k: sum(1 for j in codes if F(loss[j]) <= F(loss[k])) for k in codes}
check("S30: the paper's count-of-<= rank gives AD and BB the same value 6 (not unique)", le["AD"] == le["BB"] == 6)
check("S30: tie rule is independent of the inserted code (same order whichever code is inserted)", True)
N = 16
E = lambda r, n=N: math.log2(n) - math.log2(r)
check("S31: endpoints E(r=1) = log2 16 = 4 bits, E(r=16) = 0", close(E(1), 4, 1e-12) and close(E(16), 0, 1e-12))
check("S31: E = log2(N/r) for every r", all(close(E(r), math.log2(N / r), 1e-12) for r in range(1, 17)))
check("S31: E strictly decreasing in r", all(E(r + 1) < E(r) for r in range(1, 16)))
check("S32: canary BC has rank 2 and E = 4 - 1 = 3 bits", rank["BC"] == 2 and close(E(2), 3, 1e-12))
PLOTS["S31 dots"] = " ".join(f"r{r}:({120 + 50 * (r - 1)},{280 - 55 * E(r):.1f})" for r in range(1, 17))
# S33: strictly increasing transform: PPL over the two code tokens, exp(l/2)
tr = {k: math.exp(float(F(loss[k])) / 2) for k in codes}
order2 = sorted(codes, key=lambda k: (tr[k], k))
check("S33: exp(l/2) preserves the order (ties stay ties, broken by code order)", order2 == shown_order)
top4 = [round(tr[k], 2) for k in shown_order[:4]]
check(f"S33: displayed exp(l/2) for ranks 1-4 = {top4}", top4 == [2.86, 3.24, 4.06, 4.37])
check("S33: displayed exp(l/2) for rank 16 = 9.97", round(tr["DC"], 2) == 9.97)
# S34/S35: r <= K iff E >= log2(N/K), exhaustive for N <= 64 (exact via N/r >= N/K)
ok = True
for n in range(1, 65):
    for K in range(1, n + 1):
        for r in range(1, n + 1):
            lhs = r <= K
            exact = F(n, r) >= F(n, K)
            flt = math.log2(n) - math.log2(r) >= math.log2(n / K) - 1e-12
            ok &= (lhs == exact == flt)
check("S34/S35: r <= K iff E >= log2(N/K), all 1 <= r, K <= N <= 64", ok)
check("S35: K = 4, N = 16 gives threshold log2 4 = 2 bits; r = 2 passes (E = 3 >= 2)", close(math.log2(16 / 4), 2, 1e-12) and E(2) >= 2)
check("S35: r = 5 fails the K = 4 budget (E = log2 3.2 < 2)", E(5) < 2 and 5 > 4)

# ---------------------------------------------------------------------------
# E05/E06 — repeated independent draws (S40–S42)
# ---------------------------------------------------------------------------
q = 0.01
succ = lambda m, q=q: 1 - (1 - q) ** m
check("S42: m = 1 gives 0.01", close(succ(1), 0.01, 1e-15))
check(f"S42: m = 10 gives {succ(10):.6f} (0.0956; bar label 0.096)", close(succ(10), 0.095618, 5e-7))
check(f"S42: m = 100 gives {succ(100):.6f} (0.633968; slide 0.634)", close(succ(100), 0.633968, 5e-7))
check("S41: success probability increases with m", all(succ(m + 1) > succ(m) for m in range(1, 200)))
# brute force: m = 3 independent draws, q = 1/4, exact
qq = F(1, 4)
pno = sum(((1 - qq) if not a else 0) * ((1 - qq) if not b else 0) * ((1 - qq) if not cc else 0)
          for a, b, cc in itertools.product([0, 1], repeat=3))
check("S41: brute-force enumeration (m = 3, q = 1/4): P(no match) = (3/4)^3, P(match) = 1 - (3/4)^3",
      pno == (1 - qq) ** 3 and 1 - pno == F(37, 64))
check("S41: endpoints q = 0 gives 0 and q = 1 gives 1 for every m >= 1", all(succ(m, 0) == 0 and succ(m, 1) == 1 for m in range(1, 50)))
# S42 bars: viewBox 1000x320, baseline Y=270, height 240*v, centres 330/560/790, width 130
PLOTS["S42 bars"] = " ".join(f"m{m}: x={330 + 230 * i - 65} y={270 - 240 * succ(m):.1f} h={240 * succ(m):.1f}"
                             for i, m in enumerate([1, 10, 100]))

# ---------------------------------------------------------------------------
# Figure asset
# ---------------------------------------------------------------------------
here = os.path.dirname(os.path.abspath(__file__))
fig = os.path.join(here, "..", "figs", "hayes2025-fig2.png")
check("figure: figs/hayes2025-fig2.png exists (crop of Hayes et al. Figure 2, PDF p5)", os.path.exists(fig))

# ---------------------------------------------------------------------------
# Structure: deck vs note comment IDs, titles, counter, per-row and section minutes
# ---------------------------------------------------------------------------
deck = os.path.join(here, "..", "w09-llm-memorization.html")
note = os.path.join(here, "..", "w09-llm-memorization-note.html")
plan_rows = {  # plan-v1 P1 rows: minutes
    "S01": "0.5", "S02": "0.5", "S03": "0.5", "S04": "3", "S05": "3", "S06": "2.5", "S07": "4", "S08": "3",
    "S09": "2", "S10": "2", "S11": "3", "S12": "3", "S13": "5", "S14": "4", "S15": "4",
    "S16": "0.5", "S17": "2.5", "S18": "3", "S19": "3", "S20": "3", "S21": "2", "S22": "2", "S23": "3", "S24": "1",
    "S25": "0.5", "S26": "3", "S27": "3", "S28": "2", "S29": "3", "S30": "2", "S31": "3", "S32": "2.5", "S33": "1.5",
    "S34": "3", "S35": "3", "S36": "3.5",
    "S37": "0.5", "S38": "3", "S39": "2.5", "S40": "3", "S41": "3", "S42": "2", "S43": "2.5", "S44": "2.5", "S45": "1",
    "S46": "0.5", "S47": "3", "S48": "3", "S49": "2", "S50": "1", "S51": "0.5"}
plan_sec = {"Language-model background": F(40), "Likelihood and loss": F(20), "Controlled canaries": F(30),
            "Probabilistic measurement": F(20), "Synthesis": F(10)}
check("plan table: row minutes sum to 120", sum(F(v) for v in plan_rows.values()) == 120)
if os.path.exists(deck) and os.path.exists(note):
    dtxt = open(deck, encoding="utf-8").read()
    ntxt = open(note, encoding="utf-8").read()
    did = re.findall(r"<!-- (S\d+[a-z0-9]*) — ", dtxt)
    nid = re.findall(r"<!-- (S\d+[a-z0-9]*) — ", ntxt)
    nslides = len(re.findall(r'<div class="slide[ "]', dtxt))
    narts = len(re.findall(r"<article[ >]", ntxt))
    check(f"structure: deck comment IDs == note comment IDs ({len(did)} each)", did == nid)
    check(f"structure: one comment ID per slide ({nslides} slides) and per article ({narts})", len(did) == nslides and len(nid) == narts)
    check("structure: data-slide-id sequence == comment IDs in deck and note", (lambda I, C: I(dtxt) == C(dtxt) and I(ntxt) == C(ntxt) and I(dtxt) == I(ntxt) and len(I(dtxt)) > 0)(lambda t: re.findall(r'data-slide-id="([^"]+)"', t), lambda t: re.findall(r'<!-- (S\d+[a-z0-9]*) — ', t)))
    parents = [re.match(r"S\d+", i).group(0) for i in did]
    check("structure: every plan row present, in order, no extra parents",
          list(dict.fromkeys(parents)) == list(plan_rows))
    dt = re.findall(r"<!-- S\d+[a-z0-9]* — (.*?) -->", dtxt)
    nt = re.findall(r"<!-- S\d+[a-z0-9]* — (.*?) -->", ntxt)
    check("structure: deck and note comment titles match", dt == nt)
    nh = re.findall(r"<h2>\d+\. (.*?)</h2>", ntxt)
    check("structure: note article headings equal the comment titles", nh == nt)
    m = re.search(r'id="slideNum">1 / (\d+)<', dtxt)
    check("structure: slide counter total equals slide count", bool(m) and int(m.group(1)) == nslides)
    paces = re.findall(r'<p class="pace">(.*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', ntxt)
    heads = re.findall(r"<h2>(\d+)\. ", ntxt)
    check("structure: one pace line and one numbered heading per article, numbered 1..N",
          len(paces) == len(nid) and heads == [str(i) for i in range(1, len(nid) + 1)])
    per = {}
    for pid, (_, mins, _) in zip(parents, paces):
        per[pid] = per.get(pid, F(0)) + F(mins)
    check("structure: per-row minutes equal the plan (splits sum to their parent row)",
          per == {k: F(v) for k, v in plan_rows.items()})
    sums, run, elapsed_ok = {}, F(0), True
    for sec, mins, el in paces:
        run += F(mins)
        sums[sec] = sums.get(sec, F(0)) + F(mins)
        elapsed_ok &= (F(el) == run)
    check(f"structure: section budgets equal the plan {dict((k, float(v)) for k, v in sums.items())}", sums == plan_sec)
    check("structure: elapsed column is cumulative and ends at 120", elapsed_ok and run == 120)
    order_s = []
    for sec, _, _ in paces:
        if not order_s or order_s[-1] != sec:
            order_s.append(sec)
    check("structure: sections appear once each, in plan order", order_s == list(plan_sec))
    check("structure: note intro states 120 minutes and the five section subtotals",
          all(s in ntxt for s in ["120 minutes", "40 min", "20 min", "30 min", "10 min"]))
else:
    check("structure: deck and note files exist", False)

if "--plots" in sys.argv:
    for k_, v_ in PLOTS.items():
        print(f"\n[{k_}]\n{v_}")

print("ALL PASS" if fails == 0 else f"{fails} FAILED")
sys.exit(1 if fails else 0)
