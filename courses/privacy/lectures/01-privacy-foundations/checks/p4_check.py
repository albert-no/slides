"""P4 fact checks for courses/privacy/lectures/01-privacy-foundations/w02-problems.html.

Run from the repo root:  python3 -I checks/p4_check.py
Exact arithmetic uses fractions; transcendental values use math. Prints PASS lines.
"""
import math
import random
import re
from fractions import Fraction as F
from pathlib import Path

DECK = Path("courses/privacy/lectures/01-privacy-foundations/w02-problems.html")
NOTE = Path("courses/privacy/lectures/01-privacy-foundations/w02-problems-note.html")
fails = 0


def check(cond, msg):
    global fails
    if cond:
        print("PASS", msg)
    else:
        fails += 1
        print("FAIL", msg)


def interval_len(a, b, c, d):
    """Length of (a,b] intersect [c,d]."""
    lo, hi = max(a, c), min(b, d)
    return max(F(0), hi - lo)


# ---- Q5: uniform noise, T=(b,b+1] ----
ok_q5 = True
for eps in [F(1, 10), F(1), F(3), F(6), F(7), F(12), F(100)]:
    b = 3 / eps
    p0 = interval_len(b, b + 1, -b, b) / (2 * b)          # count 0: support [-b,b]
    p1 = interval_len(b, b + 1, 1 - b, 1 + b) / (2 * b)   # count 1: support [1-b,1+b]
    ok_q5 &= (p0 == 0) and (p1 == min(F(1), eps / 6)) and p1 > 0
    ok_q5 &= interval_len(b, b + 1, 1 - b, 1 + b) == min(F(1), 2 * b)
check(ok_q5, "Q5: P0(T)=0 and P1(T)=min(1,eps/6)>0 for eps in {0.1,1,3,6,7,12,100}")
check(F(3, 1) / 1 == 3, "Q5 diagram: eps=1 gives b=3 (supports [-3,3] and [-2,4])")
# neighbours D=(1,0..0), D'=(0..0) differ in one record
n = 5
D, Dp = [1] + [0] * (n - 1), [0] * n
check(sum(x != y for x, y in zip(D, Dp)) == 1 and sum(D) == 1 and sum(Dp) == 0,
      "Q5: D=(1,0,..,0), D'=(0,..,0) are replace-one neighbours with counts 1 and 0")

# ---- Q7(a): disjoint intervals ----
ok_a = True
for t in [F(0), F(1, 3), F(1), F(5, 2), F(10)]:
    for n in [1, 2, 7]:
        D = [F(0)] * n
        Dp = [n * (2 * t + 1)] + [F(0)] * (n - 1)
        mu, mup = sum(D) / n, sum(Dp) / n
        A, B = (mu - t, mu + t), (mup - t, mup + t)
        ok_a &= mu == 0 and mup == 2 * t + 1
        ok_a &= A == (-t, t) and B == (t + 1, 3 * t + 1)
        ok_a &= B[0] - A[1] == 1  # gap of length 1, strictly disjoint
        ok_a &= sum(x != y for x, y in zip(D, Dp)) == 1
check(ok_a, "Q7(a): means 0 and 2t+1, A=[-t,t], B=[t+1,3t+1], gap 1, neighbours, t in {0,1/3,1,5/2,10}")
check((F(0) - 0, F(0) + 0) == (0, 0) and (F(1), F(1)) == (1, 1), "Q7(a): t=0 gives points {0} and {1}")
# original construction overlaps
ok_o = True
for t in [F(0), F(1), F(3)]:
    n = 4
    mup = (2 * n * t) / n
    ok_o &= (mup - t) == t  # intervals [-t,t] and [t,3t] share point t
ok_o &= [2 * 4 * 0] + [0] * 3 == [0] * 4  # at t=0 X'=X
check(ok_o, "Q7(a) original: X'=(2nt,0..) gives [-t,t],[t,3t] sharing t; X'=X at t=0")
v = 0.9 / math.e
check(abs(v - 0.331) < 5e-4 and v > 0.1, f"Q7(a): 0.9/e = {v:.5f} ~ 0.331 > 0.1")
s = 0.9 / math.e + 0.9
check(abs(s - 1.231) < 5e-4 and s > 1, f"Q7(a): 0.9/e + 0.9 = {s:.5f} ~ 1.231 > 1")
check(abs(math.log(9) - 2.197) < 5e-4 and 0.9 * math.exp(-math.log(9)) + 0.9 == 1.0 or
      abs(0.9 * math.exp(-math.log(9)) + 0.9 - 1) < 1e-12,
      f"Q7(a) remark: threshold eps < ln 9 = {math.log(9):.4f}")

# ---- Q7(b): clipped mean ----
def clip(x, R):
    return max(-R, min(R, x))


random.seed(0)
ok_c = True
worst = F(0)
for _ in range(3000):
    R = F(random.randint(1, 50), random.randint(1, 5))
    n = random.randint(1, 8)
    D = [F(random.randint(-10**6, 10**6), random.randint(1, 9)) for _ in range(n)]
    Dp = list(D)
    i = random.randrange(n)
    Dp[i] = F(random.randint(-10**9, 10**9), random.randint(1, 9))
    c = sum(clip(x, R) for x in D) / n
    cp = sum(clip(x, R) for x in Dp) / n
    ok_c &= abs(c - cp) <= 2 * R / n
    worst = max(worst, abs(c - cp) / (2 * R / n))
# attained
R, n = F(3), 4
ok_c &= abs(sum(clip(x, R) for x in [R, 0, 0, 0]) / n - sum(clip(x, R) for x in [-R, 0, 0, 0]) / n) == 2 * R / n
check(ok_c, f"Q7(b): clipped-mean neighbour gap <= 2R/n on 3000 random real pairs (max ratio {float(worst):.3f}); attained")
check(all(clip(x, F(2)) == x for x in [F(-2), F(0), F(3, 2), F(2)]), "Q7(b): clip is identity on [-R,R]")
# Laplace tail numerically: P(|Z|>s) = e^{-s/b}
b = 0.7
for s_ in [0.0, 0.5, b * math.log(10)]:
    N = 200000
    upper = s_ + 60 * b
    h = (upper - s_) / N
    integ = sum(math.exp(-(s_ + (k + 0.5) * h) / b) / (2 * b) for k in range(N)) * h * 2
    check(abs(integ - math.exp(-s_ / b)) < 1e-6, f"Laplace tail: 2*int_s^inf density = e^(-s/b) at s={s_:.4f} (b=0.7)")
C = 2 * math.log(10)
check(abs(C - 4.605) < 5e-4 and abs(C - 4.60517) < 1e-5, f"Q7(b): C = 2 ln 10 = {C:.5f}")
check(abs(math.exp(-math.log(10)) - 0.1) < 1e-15, "Q7(b): s=b ln10 gives failure 0.1, success 0.9")
# 10^9 R example: raw mean diff 10^9 R/n, b=2R/(n eps): ratio exponent = 10^9 eps/2
for R, n, eps in [(F(1), 10, F(1)), (F(5), 3, F(1, 2))]:
    d = F(10**9) * R / n
    bb = 2 * R / (n * eps)
    check(d / bb == F(10**9) * eps / 2, f"Option 1: exponent d/b = 1e9*eps/2 (R={R}, n={n}, eps={eps})")

# ---- structure: IDs, count, timing ----
deck, note = DECK.read_text(), NOTE.read_text()
ids_d = re.findall(r"<!-- (S\d+[ab]?) — [^>]*-->\s*<div class=\"slide[ \"]", deck)
ids_n = re.findall(r"<!-- (S\d+[ab]?) — [^>]*-->\s*<article", note)
check(len(ids_d) == 21 and ids_d == ids_n, f"IDs: deck and note sequences equal ({len(ids_d)} slides)")
check(len(re.findall(r'<div class="slide[ "]', deck)) == 21 and "1 / 21" in deck, "Deck: 21 slides, total '1 / 21'")
titles_d = re.findall(r"<!-- S\d+[ab]? — ([^>]*?) -->\s*<div class=\"slide[ \"]", deck)
titles_n = re.findall(r"<!-- S\d+[ab]? — ([^>]*?) -->\s*<article", note)
check(titles_d == titles_n, "Titles: deck and note comments equal")
ids_c = re.findall(r"<!-- (S\d+[ab]?) — ", deck)
ids_d = re.findall(r'<div class="slide[^"]*" data-slide-id="([^"]+)"', deck)
ids_n = re.findall(r'<article[^>]* data-slide-id="([^"]+)"', note)
check(ids_d == ids_c and ids_n == ids_c, "Slide IDs: deck and note data-slide-id equal the comment IDs")
mins = [float(x) for x in re.findall(r"&asymp;([\d.]+) min &middot; elapsed", note)]
els = [float(x) for x in re.findall(r"elapsed &asymp;([\d.]+) min", note)]
acc, ok_t = 0.0, len(mins) == 21
for m, e in zip(mins, els):
    acc += m
    ok_t &= abs(acc - e) < 0.051
check(ok_t and abs(acc - 60) < 1e-9, f"Timing: 21 pace lines, running sums match elapsed, total {acc:.1f} min")
sec = {}
for name, m in zip(re.findall(r'<p class="pace">([^&]*?) &middot;', note), mins):
    sec[name.strip()] = sec.get(name.strip(), 0) + m
want = [5, 15, 20, 15, 5]
check([round(v, 6) for v in sec.values()] == want, f"Sections: {[round(v, 6) for v in sec.values()]} == {want}")
check("\\epsilon" not in deck.replace("\\varepsilon", "") and "\\epsilon" not in note.replace("\\varepsilon", ""),
      "Notation: no bare \\epsilon")

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
raise SystemExit(1 if fails else 0)
