#!/usr/bin/env python3
r"""Checks for lecture14-gaussian-vae-diffusion.html and its note.

Run from any directory:  python3 checks/check-gaussian-diffusion.py
Prints ALL CHECKS PASSED on success; any failed assertion stops the run.
Options:  --print-s09   print the S09 bar geometry (800 px per nat)
          --print-s36a  print the S36a bar geometry (500 px per unit weight)

Coverage
  1. Gaussian prior KL (S05-S09): closed form vs direct numerical quadrature of
     E_q[ln q - ln p] in one dimension, and vs the general multivariate Gaussian KL
     formula (trace, Mahalanobis, log-det) for random diagonal encoders; S09 numbers.
  2. Reconstruction (S10-S11): Gaussian NLL expansion vs the density; E(x-Z)^2 by
     quadrature vs (x-mu)^2 + sigma^2; S11 numbers.
  3. Shared-covariance lemma (S12, S34): ||a-b||^2/(2s^2) vs the general Gaussian KL.
  4. Pathwise gradients (S14, S17-S19): exact derivatives of F = (mu-c)^2 + sigma^2
     in mu and in rho = ln sigma, vs central finite differences and vs the pathwise
     expectation computed by Gauss-Hermite quadrature; one-draw values for eps = 1;
     optional fixed-seed Monte Carlo with a stated tolerance (an estimate, never an
     exact unbiasedness check).
  5. Assembled scalar VAE (S22, S24): C, K, J; oracle NLL ln p(x) by quadrature;
     posterior N(1, 0.5) by Bayes; G = KL(q || posterior); J = NLL + G; the one-draw
     estimate at eps = 1 falls below the NLL (an estimator is not a bound).
  6. S26 identity 2 tau^2 J = E||x - f(Z)||^2 + 2 tau^2 K + m tau^2 ln(2 pi tau^2).
  7. Diffusion (S29, S33-S36b, S38): forward marginal by composing one-step laws;
     posterior q(x_{t-1}|x_t,x_0) coefficients and variance vs a direct
     conditional-Gaussian calculation from the joint covariance; the x0-form and
     noise-form of mu-tilde agree; mean-KL (general Gaussian KL with s^2 = beta-tilde)
     equals w_t ||eps - eps_theta||^2 for random schedules and vectors; E11 numbers
     (beta-tilde, w_t, L_T); interior-sum identity (T-1) E_t[w_t err].
  8. Mutations that must FAIL: missing 1/2 in K; log-variance confusion in d/drho;
     removed time weights; t = 1 treated as interior (beta-tilde_1 = 0).
  9. Displays: every number shown on a slide is present in the deck source; S09 and
     S36a SVG bar coordinates are regenerated from the numbers and compared exactly.
 10. Files: no C0 control characters (except tab, LF, CR) in deck or note.
 11. Structure and timing: comment IDs identical in deck and note, base IDs S01-S41,
     one slide per comment, slide counter 1 / 77, note h2 numbers 1..77, pace lines
     match the plan minutes (splits share the row), elapsed cumulative, sections
     2/24/20/14/20/10, total 90.
"""
import math
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DECK = HERE.parent / "lecture14-gaussian-vae-diffusion.html"
NOTE = HERE.parent / "lecture14-gaussian-vae-diffusion-note.html"
deck = DECK.read_text(encoding="utf-8")
note = NOTE.read_text(encoding="utf-8")

N_OK = 0


def ok(msg):
    global N_OK
    N_OK += 1
    print(f"ok  {msg}")


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def must_fail(fn, label):
    try:
        fn()
    except AssertionError:
        ok(f"mutation fails as required: {label}")
        return
    raise AssertionError(f"mutation passed but must fail: {label}")


# ---------- numerical helpers ----------
def normpdf(x, m, v):
    return math.exp(-(x - m) ** 2 / (2 * v)) / math.sqrt(2 * math.pi * v)


def quad(f, a, b, n=20000):
    """Composite Simpson rule on [a, b]."""
    if n % 2:
        n += 1
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * f(a + i * h)
    return s * h / 3


def gh_nodes(n=40):
    """Gauss-Hermite (probabilists') nodes/weights via Golub-Welsch on the Jacobi matrix."""
    # Build symmetric tridiagonal matrix for He_n: off-diagonal sqrt(k).
    a = [[0.0] * n for _ in range(n)]
    for k in range(1, n):
        a[k][k - 1] = a[k - 1][k] = math.sqrt(k)
    vals, vecs = jacobi_eig(a)
    w = [vecs[0][i] ** 2 for i in range(n)]
    return vals, w


def jacobi_eig(a, sweeps=100):
    n = len(a)
    a = [row[:] for row in a]
    v = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for _ in range(sweeps):
        off = sum(a[i][j] ** 2 for i in range(n) for j in range(n) if i != j)
        if off < 1e-30:
            break
        for p in range(n):
            for q in range(p + 1, n):
                if abs(a[p][q]) < 1e-300:
                    continue
                th = (a[q][q] - a[p][p]) / (2 * a[p][q])
                t = (1 if th >= 0 else -1) / (abs(th) + math.sqrt(th * th + 1))
                c = 1 / math.sqrt(t * t + 1)
                s = t * c
                for k in range(n):
                    akp, akq = a[k][p], a[k][q]
                    a[k][p] = c * akp - s * akq
                    a[k][q] = s * akp + c * akq
                for k in range(n):
                    apk, aqk = a[p][k], a[q][k]
                    a[p][k] = c * apk - s * aqk
                    a[q][k] = s * apk + c * aqk
                for k in range(n):
                    vkp, vkq = v[k][p], v[k][q]
                    v[k][p] = c * vkp - s * vkq
                    v[k][q] = s * vkp + c * vkq
    return [a[i][i] for i in range(n)], v


GH_X, GH_W = gh_nodes(40)


def e_std_normal(g):
    """E g(eps), eps ~ N(0,1), by Gauss-Hermite quadrature (exact for polynomials of degree < 80)."""
    return sum(w * g(x) for x, w in zip(GH_X, GH_W))


def gauss_kl(m1, v1, m2, v2):
    """KL(N(m1, diag v1) || N(m2, diag v2)), general diagonal formula (trace/Mahalanobis/log-det)."""
    return 0.5 * sum(a / b + (c - d) ** 2 / b - 1 + math.log(b / a)
                     for a, b, c, d in zip(v1, v2, m1, m2))


# ---------- 1. Gaussian prior KL ----------
def K_formula(mu, sig, half=0.5):
    return half * sum(m * m + s * s - 1 - math.log(s * s) for m, s in zip(mu, sig))


def check_K(Kf):
    for mu, s in [(1.0, 0.5), (-0.7, 1.8), (0.0, 1.0), (2.3, 0.2)]:
        direct = quad(lambda z: normpdf(z, mu, s * s) *
                      (math.log(normpdf(z, mu, s * s)) - math.log(normpdf(z, 0, 1))),
                      mu - 14 * s, mu + 14 * s)
        assert close(Kf([mu], [s]), direct, 1e-8), (mu, s, Kf([mu], [s]), direct)
    rng = random.Random(14)
    for _ in range(50):
        d = rng.randint(1, 6)
        mu = [rng.uniform(-3, 3) for _ in range(d)]
        sig = [math.exp(rng.uniform(-2, 1.5)) for _ in range(d)]
        assert close(Kf(mu, sig), gauss_kl(mu, [s * s for s in sig], [0] * d, [1] * d), 1e-12)


check_K(K_formula)
ok("S05: Gaussian prior KL = direct quadrature (4 scalar cases) and = general Gaussian KL (50 random d<=6)")
must_fail(lambda: check_K(lambda mu, sig: K_formula(mu, sig, half=1.0)), "missing 1/2 in K")

K09 = K_formula([1.0], [0.5])
mean09 = 0.5 * 1.0 ** 2
scale09 = 0.5 * (0.25 - 1 - math.log(0.25))
assert close(mean09 + scale09, K09)
assert f"{scale09:.6f}" == "0.318147" and f"{K09:.6f}" == "0.818147"
assert K_formula([0.0], [1.0]) == 0.0
ok(f"S08-S09: K(0,1)=0; mean 0.5 + scale {scale09:.6f} = K {K09:.6f}")

# ---------- 2. Reconstruction ----------
x, mu, sig = 2.0, 1.0, 0.5
eerr = quad(lambda z: normpdf(z, mu, sig * sig) * (x - z) ** 2, mu - 14 * sig, mu + 14 * sig)
assert close(eerr, (x - mu) ** 2 + sig ** 2, 1e-10) and close(eerr, 1.25, 1e-10)
ok("S11: E(x-Z)^2 by quadrature = (x-mu)^2 + sigma^2 = 1.25; (x-mu)^2 = 1")
rng = random.Random(10)
for _ in range(20):
    m = rng.randint(1, 5)
    tau = math.exp(rng.uniform(-1.5, 1))
    xv = [rng.gauss(0, 2) for _ in range(m)]
    fv = [rng.gauss(0, 2) for _ in range(m)]
    lhs = -sum(math.log(normpdf(a, b, tau * tau)) for a, b in zip(xv, fv))
    rhs = m / 2 * math.log(2 * math.pi * tau * tau) + sum((a - b) ** 2 for a, b in zip(xv, fv)) / (2 * tau * tau)
    assert close(lhs, rhs, 1e-12)
ok("S10: -ln N(x; f, tau^2 I) = (m/2) ln(2 pi tau^2) + ||x-f||^2/(2 tau^2) (20 random cases)")

# ---------- 3. shared covariance lemma ----------
for _ in range(30):
    n = rng.randint(1, 6)
    s2 = math.exp(rng.uniform(-3, 2))
    a = [rng.gauss(0, 2) for _ in range(n)]
    b = [rng.gauss(0, 2) for _ in range(n)]
    lem = sum((u - v) ** 2 for u, v in zip(a, b)) / (2 * s2)
    assert close(lem, gauss_kl(a, [s2] * n, b, [s2] * n), 1e-12)
ok("S12: D(N(a,s^2 I)||N(b,s^2 I)) = ||a-b||^2/(2 s^2) (30 random cases)")

# ---------- 4. pathwise gradients ----------
c = 2.0


def F(mu, rho):
    s = math.exp(rho)
    return (mu - c) ** 2 + s * s


def exact_grad(mu, rho, logvar=False):
    s = math.exp(rho)
    return 2 * (mu - c), (s * s if logvar else 2 * s * s)


def check_grads(gradfn):
    for mu0, rho0 in [(1.0, math.log(0.5)), (-0.3, 0.4), (2.5, -1.2)]:
        gm, gr = gradfn(mu0, rho0)
        h = 1e-5
        fm = (F(mu0 + h, rho0) - F(mu0 - h, rho0)) / (2 * h)
        fr = (F(mu0, rho0 + h) - F(mu0, rho0 - h)) / (2 * h)
        assert close(gm, fm, 1e-7) and close(gr, fr, 1e-7), (gm, fm, gr, fr)
        s = math.exp(rho0)
        pm = e_std_normal(lambda e: 2 * (mu0 + s * e - c))
        pr = e_std_normal(lambda e: 2 * (mu0 + s * e - c) * s * e)
        assert close(gm, pm, 1e-10) and close(gr, pr, 1e-10)
        assert close(F(mu0, rho0), e_std_normal(lambda e: (mu0 + s * e - c) ** 2), 1e-10)


check_grads(exact_grad)
ok("S18: exact grads = central differences = pathwise expectation (Gauss-Hermite), 3 points")
must_fail(lambda: check_grads(lambda m, r: exact_grad(m, r, logvar=True)),
          "log-variance confusion (d/drho = sigma^2)")
assert F(1.0, math.log(0.5)) == 1.25 and exact_grad(1.0, math.log(0.5)) == (-2.0, 0.5)
eps = 1.0
z = 1.0 + 0.5 * eps
one = ((z - c) ** 2, 2 * (z - c), 2 * (z - c) * 0.5 * eps)
assert one == (0.25, -1.0, -0.5)
ok("S18-S19: F=1.25, grads (-2, 0.5); draw eps=1: z=1.5, loss 0.25, grads (-1, -0.5)")
mc = random.Random(20261222)
nmc = 200000
acc = [0.0, 0.0]
for _ in range(nmc):
    e = mc.gauss(0, 1)
    zz = 1.0 + 0.5 * e
    acc[0] += 2 * (zz - c)
    acc[1] += 2 * (zz - c) * 0.5 * e
acc = [v / nmc for v in acc]
assert abs(acc[0] + 2) < 0.02 and abs(acc[1] - 0.5) < 0.02, acc
ok(f"S19 (MC estimate, seed 20261222, n={nmc}, tolerance 0.02): mean grads ({acc[0]:.4f}, {acc[1]:.4f})")

# ---------- 5. assembled scalar VAE ----------
C24 = 0.5 * math.log(2 * math.pi) + 0.5 * 1.25
J24 = C24 + K09
nll = -math.log(quad(lambda zz: normpdf(zz, 0, 1) * normpdf(2.0, zz, 1), -15, 15))
assert close(nll, 0.5 * math.log(4 * math.pi) + 1, 1e-10)
# posterior of z given x=2: prior N(0,1), likelihood N(z,1): N(1, 1/2)
post_m, post_v = 1.0, 0.5
pz = quad(lambda zz: normpdf(zz, 0, 1) * normpdf(2.0, zz, 1) / math.exp(-nll), -15, 15)
assert close(pz, 1.0, 1e-10)
G24 = gauss_kl([1.0], [0.25], [post_m], [post_v])
assert close(J24, nll + G24, 1e-12)
vals24 = {"1.543939": C24, "0.818147": K09, "2.362086": J24, "2.265512": nll, "0.096574": G24}
for sv, v in vals24.items():
    assert f"{v:.6f}" == sv, (sv, v)
ok(f"S24: C={C24:.6f} K={K09:.6f} J={J24:.6f}; NLL={nll:.6f} by quadrature; G={G24:.6f}; J = NLL + G")
draw = 0.5 * math.log(2 * math.pi) + 0.5 * (2.0 - 1.5) ** 2 + K09
assert draw < nll and f"{draw:.6f}" == "1.862086"
ok(f"S22: one-draw estimate at eps=1 is {draw:.6f} < NLL {nll:.6f} (estimator, not a bound)")

# ---------- 6. S26 identity ----------
for _ in range(20):
    m = rng.randint(1, 5)
    tau = math.exp(rng.uniform(-1, 1))
    Ee = rng.uniform(0, 5)
    Kv = rng.uniform(0, 3)
    Cv = m / 2 * math.log(2 * math.pi * tau * tau) + Ee / (2 * tau * tau)
    assert close(2 * tau * tau * (Cv + Kv), Ee + 2 * tau * tau * Kv + m * tau * tau * math.log(2 * math.pi * tau * tau), 1e-12)
assert f"{2 * J24:.6f}" == "4.724171"
ok("S26: 2 tau^2 J identity (20 random cases); tau=1 toy: 2J = 4.724171")


# ---------- 7. diffusion ----------
def sched(betas):
    al = [1 - b for b in betas]
    ab = []
    p = 1.0
    for a_ in al:
        p *= a_
        ab.append(p)
    return al, ab


def btilde(betas, t, interior_only=True):
    al, ab = sched(betas)
    abm1 = ab[t - 2] if t >= 2 else 1.0
    return (1 - abm1) / (1 - ab[t - 1]) * betas[t - 1]


def weight(betas, t, bt=None):
    al, ab = sched(betas)
    bt = btilde(betas, t) if bt is None else bt
    return betas[t - 1] ** 2 / (2 * bt * al[t - 1] * (1 - ab[t - 1]))


# forward marginal by composing one-step laws (scalar: mean coeff and variance)
for _ in range(20):
    T = rng.randint(2, 8)
    betas = [rng.uniform(0.01, 0.5) for _ in range(T)]
    al, ab = sched(betas)
    mc_, var = 1.0, 0.0
    for t in range(T):
        mc_ *= math.sqrt(al[t])
        var = al[t] * var + betas[t]
        assert close(mc_, math.sqrt(ab[t]), 1e-12) and close(var, 1 - ab[t], 1e-12)
ok("S29: composing one-step kernels gives q(x_t|x0) = N(sqrt(abar_t) x0, 1 - abar_t) (20 schedules)")

# posterior coefficients vs conditional Gaussian from the joint of (x_{t-1}, x_t) given x0
for _ in range(40):
    T = rng.randint(2, 8)
    betas = [rng.uniform(0.01, 0.5) for _ in range(T)]
    al, ab = sched(betas)
    t = rng.randint(2, T)
    a_t, b_t, abt, abm = al[t - 1], betas[t - 1], ab[t - 1], ab[t - 2]
    x0 = rng.gauss(0, 2)
    xt = rng.gauss(0, 2)
    # joint given x0: x_{t-1} ~ N(sqrt(abm) x0, 1-abm); x_t = sqrt(a_t) x_{t-1} + sqrt(b_t) noise
    m1, v1 = math.sqrt(abm) * x0, 1 - abm
    m2, v2 = math.sqrt(abt) * x0, a_t * v1 + b_t
    cov = math.sqrt(a_t) * v1
    cm = m1 + cov / v2 * (xt - m2)
    cv = v1 - cov * cov / v2
    c0 = math.sqrt(abm) * b_t / (1 - abt)
    ct = math.sqrt(a_t) * (1 - abm) / (1 - abt)
    assert close(cm, c0 * x0 + ct * xt, 1e-10) and close(cv, btilde(betas, t), 1e-10)
    e = (xt - math.sqrt(abt) * x0) / math.sqrt(1 - abt)
    noise_form = (xt - b_t / math.sqrt(1 - abt) * e) / math.sqrt(a_t)
    assert close(cm, noise_form, 1e-9)
    assert btilde(betas, t) > 0
ok("S33: Ho Eq. 7 coefficients and beta-tilde = conditional-Gaussian calculation; x0-form = noise-form (40 cases)")


def check_mean_kl(wfn):
    r = random.Random(36)
    for _ in range(40):
        T = r.randint(2, 8)
        betas = [r.uniform(0.01, 0.5) for _ in range(T)]
        al, ab = sched(betas)
        t = r.randint(2, T)
        n = r.randint(1, 5)
        x0 = [r.gauss(0, 1) for _ in range(n)]
        ep = [r.gauss(0, 1) for _ in range(n)]
        eh = [r.gauss(0, 1) for _ in range(n)]
        xt = [math.sqrt(ab[t - 1]) * a_ + math.sqrt(1 - ab[t - 1]) * e_ for a_, e_ in zip(x0, ep)]
        co = betas[t - 1] / math.sqrt(1 - ab[t - 1])
        mt = [(v - co * e_) / math.sqrt(al[t - 1]) for v, e_ in zip(xt, ep)]
        mth = [(v - co * e_) / math.sqrt(al[t - 1]) for v, e_ in zip(xt, eh)]
        bt = btilde(betas, t)
        kl = gauss_kl(mt, [bt] * n, mth, [bt] * n)
        err = sum((a_ - b_) ** 2 for a_, b_ in zip(ep, eh))
        assert close(kl, wfn(betas, t) * err, 1e-9), (kl, wfn(betas, t) * err)


check_mean_kl(weight)
ok("S34-S35: general Gaussian KL with s^2 = beta-tilde equals w_t ||eps - eps_theta||^2 (40 random cases)")
must_fail(lambda: check_mean_kl(lambda b, t: 1.0), "removed time weights (w_t = 1)")


def interior_ok(betas, t_from):
    """Every term treated as interior needs beta-tilde_t > 0 and a finite positive weight."""
    for t in range(t_from, len(betas) + 1):
        bt = btilde(betas, t)
        assert bt > 0, f"beta-tilde_{t} = {bt}: not an interior Gaussian KL term"
        assert weight(betas, t) > 0


interior_ok([0.1, 0.2, 0.3], 2)
assert btilde([0.1, 0.2, 0.3], 1) == 0.0
ok("interior terms t = 2..T have beta-tilde_t > 0; beta-tilde_1 = 0")
must_fail(lambda: interior_ok([0.1, 0.2, 0.3], 1), "t = 1 treated as interior (beta-tilde_1 = 0)")
B11 = [0.1, 0.2, 0.3]
al11, ab11 = sched(B11)
assert [round(v, 12) for v in ab11] == [0.9, 0.72, 0.504]
bt2, bt3 = btilde(B11, 2), btilde(B11, 3)
w2, w3 = weight(B11, 2), weight(B11, 3)
assert close(bt2, 1 / 14, 1e-12)
for sv, v in {"0.071429": bt2, "0.169355": bt3, "1.250000": w2, "0.765306": w3}.items():
    assert f"{v:.6f}" == sv, (sv, v)
LT = 0.5 * (ab11[2] * 4 + (1 - ab11[2]) - 1 - math.log(1 - ab11[2]))
assert close(LT, K_formula([math.sqrt(ab11[2]) * 2], [math.sqrt(1 - ab11[2])]), 1e-12)
assert f"{LT:.6f}" == "1.106590"
ok(f"S36a, S38: beta-tilde (1/14, {bt3:.6f}), w (1.25, {w3:.6f}), L_T = {LT:.6f} = prior-KL formula")
errs = [rng.uniform(0, 3) for _ in range(2)]
tot = w2 * errs[0] + w3 * errs[1]
assert close(tot, (3 - 1) * 0.5 * (w2 * errs[0] + w3 * errs[1]), 1e-12)
ok("S36b: sum_{t=2}^T L_{t-1} = (T-1) E_{t~U{2..T}}[w_t err]")

# ---------- 8/9. displays and SVG geometry ----------
def slide(sid):
    m = re.search(r"<!-- " + sid + r" — .*?-->\n(.*?)(?=\n<!-- S\d|\n<div class=\"progress-bar\")", deck, re.S)
    assert m, sid
    return m.group(1)


shown = {
    "S09": ["0.5", "0.318147", "0.818147"], "S11b": ["1.25"], "S18a": ["1.25", "-2,\\ 0.5"],
    "S19a": ["$0.25$", "$-1$", "$-0.5$", "$1.25$", "$-2$", "$0.5$"],
    "S24a": ["1.543939"], "S24b": ["0.818147", "2.362086"],
    "S24c": ["2.265512", "0.096574", "2.362086"],
    "S36a": ["0.071429", "0.169355", "w_2 = 1.25", "0.765306", "0.9, 0.72, 0.504"],
    "S38a": ["1.106590", "0.504", "0.496"],
}
for sid, strs in shown.items():
    body = slide(sid)
    for s_ in strs:
        assert s_ in body, (sid, s_)
ok("displayed numbers present on S09, S11b, S18a, S19a, S24a-c, S36a, S38a")


def rect(body, rid):
    m = re.search(r'<rect id="' + rid + r'" x="([\d.]+)" y="[\d.]+" width="([\d.]+)"', body)
    assert m, rid
    return float(m.group(1)), float(m.group(2))


s09 = {"gv14-s09-mean": (100.0, round(800 * mean09, 1)),
       "gv14-s09-scale": (round(100 + 800 * mean09, 1), round(800 * scale09, 1))}
s36 = {"gv14-s36-w2": (160.0, round(500 * w2, 1)), "gv14-s36-w3": (160.0, round(500 * w3, 1))}
for sid, want in (("S09", s09), ("S36a", s36)):
    body = slide(sid)
    for rid, (xx, ww) in want.items():
        assert rect(body, rid) == (xx, ww), (rid, rect(body, rid), (xx, ww))
ok("S09 and S36a SVG bar x/width regenerated from the numbers and equal to the deck")
if "--print-s09" in sys.argv:
    print("S09 bars (x, width):", s09)
if "--print-s36a" in sys.argv:
    print("S36a bars (x, width):", s36)

# ---------- 10. control characters ----------
for name, txt in (("deck", deck), ("note", note)):
    bad = [i for i, ch in enumerate(txt) if ord(ch) < 32 and ch not in "\t\n\r"]
    assert not bad, (name, bad[:5])
ok("no C0 control characters in deck or note")

# ---------- 11. structure and timing ----------
PLAN = {"S01": 0.5, "S02": 1.5, "S03": 0.5, "S04": 2, "S05": 2, "S06": 2.5, "S07": 3, "S08": 2.5,
        "S09": 2, "S10": 3, "S11": 3, "S12": 3.5, "S13": 0.5, "S14": 2, "S15": 2.5, "S16": 3,
        "S17": 3, "S18": 3, "S19": 3, "S20": 3, "S21": 0.5, "S22": 3, "S23": 3, "S24": 3,
        "S25": 2.5, "S26": 2, "S27": 0.5, "S28": 1.5, "S29": 2, "S30": 1.5, "S31": 1.5,
        "S32": 2.5, "S33": 2.5, "S34": 2, "S35": 3, "S36": 3, "S37": 0.5, "S38": 3, "S39": 2.5,
        "S40": 3, "S41": 1}
SECTIONS = {"Opening": (1, 2, 2), "Gaussian Loss Terms": (3, 12, 24), "Pathwise Gradients": (13, 20, 20),
            "A Trainable VAE": (21, 26, 14), "A Brief Diffusion Connection": (27, 36, 20),
            "Reading the Objective": (37, 41, 10)}
assert sum(PLAN.values()) == 90
for nm, (a_, b_, mins) in SECTIONS.items():
    assert sum(PLAN[f"S{i:02d}"] for i in range(a_, b_ + 1)) == mins, nm
ids_d = re.findall(r"^<!-- (S\d\d(?:[a-c]\d?)?) — ", deck, re.M)
ids_n = re.findall(r"^<!-- (S\d\d(?:[a-c]\d?)?) — ", note, re.M)
assert ids_d == ids_n, (ids_d, ids_n)
assert sorted(set(i[:3] for i in ids_d)) == [f"S{i:02d}" for i in range(1, 42)]
NP = len(ids_d)
assert NP == 77
EXPECTED_IDS = ("S01 S02 S03 S04a S04b S05a S05b S06a S06b S07a S07b S08a S08b S08c S09 S10a S10b "
                "S11a S11b S12a S12b S13 S14a S14b S15a S15b S16a S16b S17a S17b S18a S18b S18c "
                "S19a S19b S20a S20b S21 S22a S22b S22c S23a S23b S24a S24b S24c S25a S25b S26a "
                "S26b S27 S28a S28b S29a S29b S30a S30b S31 S32a S32b S33a S33b S34a S34b S35a "
                "S35b S35c S36a S36b1 S36b2 S37 S38a S38b S39a S39b S40 S41").split()
assert ids_d == EXPECTED_IDS, ids_d
nslides = len(re.findall(r'<div class="slide[ "]', deck))
assert nslides == NP, nslides
assert f'id="slideNum">1 / {NP}<' in deck
for i, cid in enumerate(ids_d):
    nxt = deck[deck.index(f"<!-- {cid} — "):].split("\n", 2)[1]
    assert nxt.startswith('<div class="slide'), cid
h2 = [int(v) for v in re.findall(r"<h2>(\d+)\. ", note)]
assert h2 == list(range(1, NP + 1)), h2
arts = len(re.findall(r"<article", note))
assert arts == NP, arts
pace = re.findall(r'<p class="pace">([^&]+) &middot; &asymp;([\d.]+) min &middot; elapsed &asymp;([\d.]+) min</p>', note)
assert len(pace) == NP, len(pace)
elapsed = 0.0
per_row = {}
sec_tot = {}
for cid, (sec, mins, el) in zip(ids_n, pace):
    mins, el = float(mins), float(el)
    elapsed += mins
    assert close(el, elapsed, 1e-9), (cid, el, elapsed)
    per_row[cid[:3]] = per_row.get(cid[:3], 0) + mins
    sec_tot[sec.strip()] = sec_tot.get(sec.strip(), 0) + mins
for k, v in PLAN.items():
    assert close(per_row[k], v, 1e-9), (k, per_row[k], v)
assert {k: v for k, v in sec_tot.items()} == {k: float(v[2]) for k, v in SECTIONS.items()}, sec_tot
assert close(elapsed, 90, 1e-9)
ok(f"structure: {NP} pages, IDs deck == note, S01-S41, 1 / {NP}, h2 1..{NP}, pace = plan, sections 2/24/20/14/20/10, total 90")

print(f"\n{N_OK} checks. ALL CHECKS PASSED")
