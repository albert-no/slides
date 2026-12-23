"""Checks for w06-problems.html and its note (package P6, Gaussian KL session).

Run from the repo root:
    python3 -I courses/privacy/lectures/02-private-learning/checks/w6p_check.py
Prints one PASS line per check and ends with ALL PASS. Our calculation, no new data.
Source of the task: archived Homework 3, Q4 (courses/privacy/exam/hw3.tex lines 235-259).
"""
import sys
sys.dont_write_bytecode = True
import importlib.util
import math
import os
import random
import re
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.join(HERE, "..", "w06-problems.html")
NOTE = os.path.join(HERE, "..", "w06-problems-note.html")
HW3 = os.path.join(HERE, "..", "..", "..", "exam", "hw3.tex")

spec = importlib.util.spec_from_file_location("w6p_fig", os.path.join(HERE, "w6p_fig.py"))
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)


def check(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)
    print("PASS:", msg)


def kl_formula(mu0, mu1, s0, s1):
    """Target identity (S06): KL(N(mu0,s0^2 I_d) || N(mu1,s1^2 I_d)), natural log."""
    d = len(mu0)
    sq = sum((a - b) ** 2 for a, b in zip(mu0, mu1))
    return sq / (2 * s1 ** 2) + d / 2 * (s0 ** 2 / s1 ** 2 - 1) + d * math.log(s1 / s0)


def npdf(x, m, s):
    return math.exp(-(x - m) ** 2 / (2 * s * s)) / math.sqrt(2 * math.pi * s * s)


def lognpdf(x, m, s):
    return -(x - m) ** 2 / (2 * s * s) - 0.5 * math.log(2 * math.pi * s * s)


def quad(f, a, b, n=200000):
    """Composite Simpson rule on [a,b]."""
    h = (b - a) / n
    tot = f(a) + f(b)
    for k in range(1, n):
        tot += (4 if k % 2 else 2) * f(a + k * h)
    return tot * h / 3


def kl_quad_1d(m0, m1, s0, s1):
    lo, hi = m0 - 14 * s0, m0 + 14 * s0
    return quad(lambda x: npdf(x, m0, s0) * (lognpdf(x, m0, s0) - lognpdf(x, m1, s1)), lo, hi, 40000)


# ---------- 1. The identity itself ----------
for (m0, m1, s0, s1) in [(0, 0, 1, 2), (1, 0, 1, 1), (0.3, -1.2, 0.7, 1.9), (2, 5, 3, 0.8)]:
    q = kl_quad_1d(m0, m1, s0, s1)
    f = kl_formula([m0], [m1], s0, s1)
    check(abs(q - f) < 1e-8, f"d=1 quadrature KL={q:.10f} matches identity {f:.10f} for (mu0,mu1,s0,s1)=({m0},{m1},{s0},{s1})")

# d>1: spherical laws factor over coordinates, so KL is the sum of the 1-D KLs
mu0, mu1, s0, s1 = [0.5, -1.0, 2.0], [1.5, 0.0, -0.5], 1.3, 0.9
coord = sum(kl_formula([a], [b], s0, s1) for a, b in zip(mu0, mu1))
check(abs(coord - kl_formula(mu0, mu1, s0, s1)) < 1e-12, "d=3 identity equals the sum of its coordinate KLs (product densities)")

# Monte Carlo in d=3: E_P[ln p(X)/q(X)] with the corrected normalizer (2 pi s^2)^(-d/2)
rng = random.Random(20261223)
def logdens(x, mu, s):
    d = len(x)
    return -d / 2 * math.log(2 * math.pi * s * s) - sum((a - b) ** 2 for a, b in zip(x, mu)) / (2 * s * s)
N = 200000
acc = acc2 = 0.0
for _ in range(N):
    x = [m + s0 * rng.gauss(0, 1) for m in mu0]
    v = logdens(x, mu0, s0) - logdens(x, mu1, s1)
    acc += v
    acc2 += v * v
mc = acc / N
se = math.sqrt((acc2 / N - mc * mc) / N)
check(abs(mc - kl_formula(mu0, mu1, s0, s1)) < 4 * se and se < 0.02, f"d=3 Monte Carlo KL={mc:.4f} vs identity {kl_formula(mu0, mu1, s0, s1):.4f}, within 4 standard errors (se={se:.4f}, N=200000, seed fixed)")

# ---------- 2. Proof steps, exact rational algebra ----------
# Non-log part of step 4b: -d s0^2/(2 s0^2) + (d s0^2 + D)/(2 s1^2) == D/(2 s1^2) + d/2 (s0^2/s1^2 - 1)
ok = True
for d in range(1, 6):
    for S0 in [F(1, 3), F(1), F(5, 2)]:
        for S1 in [F(2, 7), F(1), F(3)]:
            for D in [F(0), F(5), F(13, 4)]:
                lhs = -F(d) * S0 / (2 * S0) + (d * S0 + D) / (2 * S1)   # S0, S1 are variances here
                rhs = D / (2 * S1) + F(d, 2) * (S0 / S1 - 1)
                ok &= lhs == rhs
check(ok, "step 4b assembly is exact over rationals (d=1..5, several variances and ||mu0-mu1||^2)")

# Step 2 expansion: ||x-mu1||^2 = ||x-mu0||^2 + 2<x-mu0, mu0-mu1> + ||mu0-mu1||^2 (exact)
ok = True
r2 = random.Random(7)
for _ in range(200):
    d = r2.randint(1, 5)
    x = [F(r2.randint(-9, 9), r2.randint(1, 5)) for _ in range(d)]
    a = [F(r2.randint(-9, 9), r2.randint(1, 5)) for _ in range(d)]
    b = [F(r2.randint(-9, 9), r2.randint(1, 5)) for _ in range(d)]
    lhs = sum((xi - bi) ** 2 for xi, bi in zip(x, b))
    rhs = sum((xi - ai) ** 2 for xi, ai in zip(x, a)) + 2 * sum((xi - ai) * (ai - bi) for xi, ai, bi in zip(x, a, b)) + sum((ai - bi) ** 2 for ai, bi in zip(a, b))
    ok &= lhs == rhs
check(ok, "step 2 centring identity holds exactly (200 random rational cases)")

# Step 3a/3b in d=1 by quadrature: E_P (X-mu0)^2 = s0^2 ; E_P (X-mu0)(mu0-mu1) = 0 ; cross term not zero pointwise
m0, m1, sd = 0.4, -1.1, 1.7
mom = quad(lambda x: npdf(x, m0, sd) * (x - m0) ** 2, m0 - 14 * sd, m0 + 14 * sd, 40000)
crs = quad(lambda x: npdf(x, m0, sd) * (x - m0) * (m0 - m1), m0 - 14 * sd, m0 + 14 * sd, 40000)
check(abs(mom - sd ** 2) < 1e-9 and abs(crs) < 1e-9, f"E_P(X-mu0)^2={mom:.9f}=sigma0^2 and E_P cross term={crs:.1e}")
check((2.0 - m0) * (m0 - m1) > 0 and (-2.0 - m0) * (m0 - m1) < 0, "cross term is positive at x=2 and negative at x=-2 (random sign pointwise)")

# Normalizer ratio: corrected (2 pi s_j^2)^(-d/2) gives d ln(s1/s0); archived (2 pi s_j)^(-d/2) gives (d/2) ln(s1/s0)
d, s0, s1 = 3, 0.8, 2.5
good = -d / 2 * math.log(2 * math.pi * s0 ** 2) + d / 2 * math.log(2 * math.pi * s1 ** 2)
bad = -d / 2 * math.log(2 * math.pi * s0) + d / 2 * math.log(2 * math.pi * s1)
check(abs(good - d * math.log(s1 / s0)) < 1e-12, "corrected normalizer ratio contributes d ln(sigma1/sigma0)")
check(abs(bad - d / 2 * math.log(s1 / s0)) < 1e-12 and abs(bad - good) > 0.1, "archived normalizer 1/sqrt((2 pi sigma_j)^d) would give only (d/2) ln(sigma1/sigma0)")
# the archived normalizer is not a density: its integral in d=1 is sqrt(sigma) != 1 unless sigma=1
s = 2.5
z = quad(lambda x: math.exp(-x * x / (2 * s * s)) / math.sqrt(2 * math.pi * s), -40, 40, 40000)
check(abs(z - math.sqrt(s)) < 1e-9, f"archived d=1 normalizer integrates to sqrt(sigma)={z:.6f} at sigma=2.5, not 1")

# S16 note: variance part = (d/2)(t-1-ln t) >= 0, t = s0^2/s1^2, zero only at t = 1
ok = True
for d in [1, 2, 7]:
    for s0, s1 in [(1, 2), (2, 1), (0.3, 0.31), (5, 5), (1.7, 0.2)]:
        t_ = s0 ** 2 / s1 ** 2
        vp = d / 2 * (t_ - 1) + d * math.log(s1 / s0)
        ok &= abs(vp - d / 2 * (t_ - 1 - math.log(t_))) < 1e-12 and vp >= 0 and ((vp == 0) == (s0 == s1))
check(ok, "variance terms equal (d/2)(t-1-ln t) >= 0, zero only when sigma0 = sigma1 (note S16)")

# ---------- 3. E13 numbers ----------
check(kl_formula([1.0, -2.0], [1.0, -2.0], 1.7, 1.7) == 0.0, "identical laws give KL = 0 (S18a)")
v = kl_formula([0.0, 0.0], [1.0, 2.0], 2.0, 2.0)
check(F(5) / (2 * 4) == F(5, 8) and abs(v - 0.625) < 1e-15, "equal variance d=2, sigma=2, mu0=(0,0), mu1=(1,2): ||diff||^2=5, KL=5/8=0.625 (S18b)")
fwd = kl_formula([0, 0], [0, 0], 1.0, 2.0)
rev = kl_formula([0, 0], [0, 0], 2.0, 1.0)
check(abs(fwd - (math.log(4) - 0.75)) < 1e-15 and f"{fwd:.6f}" == "0.636294" and f"{fwd:.4f}" == "0.6363", f"KL(P||Q)=ln4-3/4={fwd:.6f} (S19a, d=2, sigma0=1, sigma1=2)")
check(abs(rev - (3 - math.log(4))) < 1e-15 and f"{rev:.6f}" == "1.613706" and f"{rev:.4f}" == "1.6137", f"KL(Q||P)=3-ln4={rev:.6f} (S19a reverse)")
check(abs(kl_quad_1d(0, 0, 1, 2) * 2 - fwd) < 1e-8 and abs(kl_quad_1d(0, 0, 2, 1) * 2 - rev) < 1e-8, "both directions confirmed by d=1 quadrature times d=2")
check(abs(fwd + rev - 2.25) < 1e-15, "KL(P||Q)+KL(Q||P) = 9/4 (the ln4 terms cancel), used in the note")
# term-by-term values shown on S19a
check(F(2, 2) * (F(1, 4) - 1) == F(-3, 4) and F(2, 2) * (F(4, 1) - 1) == F(3), "S19a variance terms: (2/2)(1/4-1)=-3/4 and (2/2)(4-1)=3")

# ---------- 4. S19b tails ----------
ratio3 = npdf(3, 0, 2) / npdf(3, 0, 1)
check(abs(ratio3 - 0.5 * math.exp(3 * 9 / 8)) < 1e-12 and f"{ratio3:.1f}" == "14.6", f"q/p at x=3 = (1/2)exp(27/8) = {ratio3:.2f} (note S19b)")
check(npdf(0, 0, 2) / npdf(0, 0, 1) == 0.5, "q/p at x=0 is 1/2: Q is thinner than P at the centre")
# |x| >= 3 mass under each law, used in the note
tailP = math.erfc(3 / math.sqrt(2))
tailQ = math.erfc(3 / (2 * math.sqrt(2)))
check(f"{tailP:.4f}" == "0.0027" and f"{tailQ:.3f}" == "0.134", f"Pr_P(|X|>=3)={tailP:.4f}, Pr_Q(|X|>=3)={tailQ:.3f} (note S19b)")

# ---------- 5. S20a/S20b: loss, KL, Renyi ----------
for x in [-3, -0.5, 0, 1.5, 4, 10]:
    L = lognpdf(x, 1, 1) - lognpdf(x, 0, 1)
    assert abs(L - (x - 0.5)) < 1e-9 and abs(fig.loss20(x) - (x - 0.5)) < 1e-12
check(True, "L(x)=ln p(x)/q(x)=x-1/2 for P=N(1,1), Q=N(0,1) (S20a), and w6p_fig.loss20 agrees")
check(abs(kl_quad_1d(1, 0, 1, 1) - 0.5) < 1e-9, "KL(N(1,1)||N(0,1)) = 1/2 nat by quadrature (S20a)")
Phi_bar = lambda t: 0.5 * math.erfc(t / math.sqrt(2))
for eps in [0.1, 1, 3, 10]:
    t = eps + 0.5                       # S = {x > eps + 1/2}
    pP, pQ = Phi_bar(t - 1), Phi_bar(t)
    assert pQ > 0 and pP > math.exp(eps) * pQ, eps
check(True, "Pr_P[S] > e^eps Pr_Q[S] for S={L>eps}, eps in {0.1,1,3,10} (no pure DP for this pair)")
pP, pQ = Phi_bar(0.5), Phi_bar(1.5)
check(f"{pP:.4f}" == "0.3085" and f"{pQ:.4f}" == "0.0668" and f"{pP / pQ:.2f}" == "4.62", f"eps=1: Pr_P[S]={pP:.4f}, Pr_Q[S]={pQ:.4f}, ratio {pP / pQ:.2f} > e (note S20a)")
# loss under P is N(1/2, 1) (E03 with a = 1): mean equals KL
check(abs(quad(lambda x: npdf(x, 1, 1) * (x - 0.5), -15, 17, 40000) - 0.5) < 1e-9, "E_P[L] = 1/2 = KL (loss mean, E03 with a=1)")
def renyi_quad(alpha, m0, m1, s):
    val = quad(lambda x: math.exp(alpha * lognpdf(x, m0, s) + (1 - alpha) * lognpdf(x, m1, s)), -30, 30, 40000)
    return math.log(val) / (alpha - 1)
for alpha in [1.001, 2, 5]:
    rq = renyi_quad(alpha, 1, 0, 1)
    assert abs(rq - alpha / 2) < 1e-7, (alpha, rq)
check(True, "D_alpha(N(1,1)||N(0,1)) = alpha*1/2 by quadrature at alpha=1.001, 2, 5; tends to KL=1/2 (S20b, E06)")

# ---------- 6. Figure coordinates in the deck ----------
deck = open(DECK, encoding="utf-8").read()
def pts(tag):
    m = re.search(r'data-w6p="%s" points="([^"]+)"' % tag, deck)
    return m.group(1) if m else None
check(pts("p19") == fig.poly19(1), "S19b P curve in the deck equals w6p_fig.poly19(1)")
check(pts("q19") == fig.poly19(2), "S19b Q curve in the deck equals w6p_fig.poly19(2)")
check(pts("l20") == fig.poly20(), "S20a loss line in the deck equals w6p_fig.poly20()")
check('x="80" y="30" width="220"' in deck and 'x="740" y="30" width="220"' in deck and round(fig.px19(-3), 1) == 300 and round(fig.px19(3), 1) == 740, "S19b shaded tails start at x=-3 and x=3")
check('x="645.7" y="25" width="314.3"' in deck and round(fig.px20(1.5), 1) == 645.7, "S20a shaded S starts at L=1, i.e. x=1.5")
check('y1="130" x2="960" y2="130"' in deck and fig.py20(1) == 130, "S20a dashed epsilon=1 level at py20(1)=130")
for x, lab in [(-6, "8%"), (-4, "22.7%"), (0, "52%"), (6, "96%")]:
    assert f"left:{lab};top:95.5%\">${x}$" in deck and abs(fig.px19(x) / 10 - float(lab[:-1])) < 0.06, x
for x, lab in [(-2, "20.6%"), (0, "45.7%"), (4, "96%")]:
    assert f"left:{lab};top:58%\">${x}$" in deck and abs(fig.px20(x) / 10 - float(lab[:-1])) < 0.06, x
check(abs(fig.py19(0.2) / 3.3 - 53.9) < 0.06 and abs(fig.py19(0.4) / 3.3 - 20) < 0.1 and abs(fig.py20(3) / 3.3 - 18.2) < 0.05 and abs(fig.py20(-3) / 3.3 - 81.8) < 0.05, "axis tick labels sit at their computed positions")

# ---------- 7. Source locators ----------
hw = open(HW3, encoding="utf-8").read().split("\n")
check("Problem 4 " in hw[233] and hw[235].strip() == "Show that" and "\\sigma_1, \\sigma_2>0" in hw[240], "hw3.tex line 236 'Show that', line 241 has 'sigma_1, sigma_2>0'")
check("\\sqrt{(2\\pi \\sigma_0)^d}" in hw[247] and "Since $\\fE_{\\mu_0, \\sigma_0}[X-\\mu_0] = 0$" in hw[250], "hw3.tex line 248 normalizer 1/sqrt((2 pi sigma_0)^d); line 251 'Since E[X-mu0]=0'")
check("\\|X-\\mu_0\\|^2+\\frac{1}{2\\sigma_1^2}\\|\\mu_1-\\mu_0\\|^2" in hw[254] and "d\\sigma_0^2" in hw[256], "hw3.tex line 255 drops the cross term; line 257 uses d sigma0^2")
check("May" in hw[17] or "May" in hw[16] or "May" in hw[18], "hw3.tex header (lines 17-19) carries a date; the deck must not cite it")
check(not re.search(r"May|2025|2026", re.sub(r"<!--.*?-->", "", deck, flags=re.S)), "deck cites no HW3 date")

# ---------- 8. Structure: IDs, timing, notation ----------
note = open(NOTE, encoding="utf-8").read()
idre = r"<!-- (S\d\d[a-z]?) — ([^>]*?) -->"
dids = re.findall(idre, deck)
nids = re.findall(idre, note)
check(len(dids) == 27 and [i for i, _ in dids] == [i for i, _ in nids], f"deck and note comment IDs match ({len(dids)} each)")
check(len(re.findall(r'<div class="slide[ "]', deck)) == 27 and "1 / 27" in deck, "deck has 27 slides and slide-num total 27")
check(all(nids[k][1] == dids[k][1] for k in range(len(dids))), "note comment titles equal deck comment titles")
check(note.count("<article") == 27, "note has one article per slide")
check("\\epsilon" not in deck and "\\epsilon" not in note, "no \\epsilon (only \\varepsilon)")
check(re.findall(r'data-slide-id="([^"]+)"', deck) == re.findall(r'data-slide-id="([^"]+)"', note) == re.findall(r"<!-- (S\w+) \u2014", deck), "data-slide-id sequences: deck == note == comment IDs")
check(not re.search(r"next week|previous lecture|last week|previous slide|next slide", deck + note, re.I), "no cross-session or slide-relative references")
check(not re.search(r"diffusion|DDPM", deck + note, re.I), "no diffusion material")

paces = re.findall(r'<p class="pace">(.*?) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', note)
check(len(paces) == 27, "27 pace lines")
el = F(0)
secs, order = {}, []
for name, mins, elapsed in paces:
    el += F(mins)
    assert F(elapsed) == el, (name, elapsed, el)
    if name not in secs:
        order.append(name)
        secs[name] = F(0)
    secs[name] += F(mins)
check(el == 60, "pace minutes sum to 60 and every elapsed value is the running sum")
check([secs[n] for n in order] == [5, 15, 25, 10, 5], f"section subtotals {[str(secs[n]) for n in order]} = 5/15/25/10/5")
check("Total 60 minutes" in note and "5 + 15 + 25 + 10 + 5 = 60" in note, "note intro states the 60-minute total and the 5/15/25/10/5 subtotals")

print("ALL PASS")
