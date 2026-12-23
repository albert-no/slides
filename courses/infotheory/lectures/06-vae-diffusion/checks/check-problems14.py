#!/usr/bin/env python3
"""Checks for Problem Session 14 (problems14-star-variational-bound).

Run from courses/infotheory/lectures/06-vae-diffusion/:
    python3 checks/check-problems14.py            # all checks
    python3 checks/check-problems14.py --print-s21  # reprint the S21 numbers

Plain Python, no inputs, seeded and deterministic. All logarithms base 2
(bits), as in the exam (Final 2024, Problem 4; final24.tex lines 21-22).

Part A  E13 binary star (N = 2): enumerate all 8 outcomes; direct
        L(theta) equals R - K2 - Kprior; model marginal of X0 is fair
        (1 bit); gap equals the averaged posterior KL; nats / ln 2 equal
        the bit values; P(X1 = X2) = 0.74 (S05 note).
Part B  Random positive finite star laws (N = 2..4, random alphabets,
        whole-tail model conditionals): identity, bound and gap; the star
        conditional independence q(x^{n-1} | x0, tail) = q(x^{n-1} | x0),
        and its failure when x0 is dropped from the conditioning set.
Part C  Markov forward chains: q(x^{n-1} | x0, tail) = q(x^{n-1} | x0, x^n),
        the star targets q(x^{n-1} | x0) do not reproduce L, the ELBO bound
        still holds (S22).
Part D  Mutations that must FAIL: flipped KL sign, swapped KL order,
        Markov forward law in the star identity (Part C), product outer
        law q(x0) q(tail) in K_n, tail-dropped model conditional.
Part E  Numbers printed on the deck (S21a1, S21a2, S21b) and in the note match the
        computed values at the stated rounding; slide counter; no C0
        control characters in deck or note.
"""
import itertools
import math
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
DECK = HERE / "problems14-star-variational-bound.html"
NOTE = HERE / "problems14-star-variational-bound-note.html"
TOL = 1e-10
FAILS = []


def ok(cond, msg):
    if cond:
        print("ok   ", msg)
    else:
        print("FAIL ", msg)
        FAILS.append(msg)


def log2(x):
    return math.log2(x)


def kl(p, q):
    """D(p || q) in bits for dicts over the same finite alphabet."""
    return sum(pv * log2(pv / q[k]) for k, pv in p.items() if pv > 0)


# ---------------------------------------------------------------------------
# A generic finite model.  Variables X^(0..N); alphabet sizes A[0..N].
# Forward law: q0(x0) and a function fwd(x) -> q(x^(1:N) | x0).
# Model: prior pN(xN) and cond[n][tail][x^(n-1)] for n = 1..N,
# where tail = (x^(n), ..., x^(N)).
# ---------------------------------------------------------------------------

def rand_dist(rng, k):
    w = [rng.uniform(0.05, 1.0) for _ in range(k)]
    s = sum(w)
    return [v / s for v in w]


class Model:
    def __init__(self, A, q0, fwd_cond, prior, cond):
        self.A, self.N = A, len(A) - 1
        self.q0, self.fwd_cond, self.prior, self.cond = q0, fwd_cond, prior, cond
        self.outcomes = list(itertools.product(*[range(a) for a in A]))
        self.q = {x: q0[x[0]] * fwd_cond(x) for x in self.outcomes}
        self.p = {x: self.p_joint(x) for x in self.outcomes}

    def p_joint(self, x):
        v = self.prior[x[self.N]]
        for n in range(1, self.N + 1):
            v *= self.cond[n][tuple(x[n:])][x[n - 1]]
        return v

    # marginal of q over a set of coordinates
    def q_marg(self, idx):
        m = {}
        for x, v in self.q.items():
            k = tuple(x[i] for i in idx)
            m[k] = m.get(k, 0.0) + v
        return m

    def q_cond(self, target, given):
        """q(x_target | x_given) as dict keyed by given-values -> dict."""
        joint = self.q_marg(given + [target])
        g = self.q_marg(given)
        out = {}
        for k, v in joint.items():
            out.setdefault(k[:-1], {})[k[-1]] = v / g[k[:-1]]
        return out

    def L_direct(self):
        N = self.N
        return sum(qv * log2(self.p[x] / (qv / self.q0[x[0]])) for x, qv in self.q.items())

    def R(self):
        return sum(qv * log2(self.cond[1][tuple(x[1:])][x[0]]) for x, qv in self.q.items())

    def K_n(self, n, target=None, outer=None, order="qp", model=None):
        """E_{outer(x0, tail)} D(target(.|x0, tail) || model(.|tail))."""
        N = self.N
        tail_idx = list(range(n, N + 1))
        t_x0 = target or self.q_cond(n - 1, [0])  # star target q(x^(n-1) | x0)
        joint = outer or self.q_marg([0] + tail_idx)
        mdl = model or self.cond[n]
        s = 0.0
        for k, w in joint.items():
            if w == 0:
                continue
            x0, tail = k[0], k[1:]
            tq = t_x0[(x0,)] if (x0,) in t_x0 else t_x0[k]
            pm = {u: mdl[tail][u] for u in range(self.A[n - 1])}
            s += w * (kl(tq, pm) if order == "qp" else kl(pm, tq))
        return s

    def K_prior(self, order="qp"):
        tq = self.q_cond(self.N, [0])
        pm = {v: self.prior[v] for v in range(self.A[self.N])}
        return sum(self.q0[x0] * (kl(tq[(x0,)], pm) if order == "qp" else kl(pm, tq[(x0,)]))
                   for x0 in range(self.A[0]))

    def decomposition(self, **kw):
        return self.R() - sum(self.K_n(n, **kw) for n in range(2, self.N + 1)) - self.K_prior()

    def p_x0(self):
        m = {}
        for x, v in self.p.items():
            m[x[0]] = m.get(x[0], 0.0) + v
        return m

    def gap_kl(self):
        """E_{q(x0)} D(q(x^(1:N) | x0) || p_theta(x^(1:N) | x0))."""
        px0 = self.p_x0()
        s = 0.0
        for x, qv in self.q.items():
            qc = qv / self.q0[x[0]]
            pc = self.p[x] / px0[x[0]]
            s += qv * log2(qc / pc)
        return s


def star_fwd(qk):
    """qk[k][x0][xk] for k = 1..N; returns product conditional."""
    def f(x):
        v = 1.0
        for k in range(1, len(x)):
            v *= qk[k][x[0]][x[k]]
        return v
    return f


def rand_whole_tail_model(rng, A):
    N = len(A) - 1
    prior = rand_dist(rng, A[N])
    cond = {}
    for n in range(1, N + 1):
        cond[n] = {}
        for tail in itertools.product(*[range(a) for a in A[n:]]):
            cond[n][tail] = rand_dist(rng, A[n - 1])
    return prior, cond


def rand_star(rng, N):
    A = [rng.randint(2, 3) for _ in range(N + 1)]
    q0 = rand_dist(rng, A[0])
    qk = {k: [rand_dist(rng, A[k]) for _ in range(A[0])] for k in range(1, N + 1)}
    prior, cond = rand_whole_tail_model(rng, A)
    return Model(A, q0, star_fwd(qk), prior, cond), qk


# ---------------------------------------------------------------------------
# Part A: E13 binary star
# ---------------------------------------------------------------------------

def bsc(a):
    return [[1 - a, a], [a, 1 - a]]  # [input][output]


def e13_model():
    A = [2, 2, 2]
    qk = {1: bsc(0.1), 2: bsc(0.2)}
    prior = [0.5, 0.5]
    cond = {2: {(x2,): bsc(0.3)[x2] for x2 in (0, 1)},
            1: {(x1, x2): bsc(0.15)[x1] for x1 in (0, 1) for x2 in (0, 1)}}
    return Model(A, [0.5, 0.5], star_fwd(qk), prior, cond)


def part_a():
    print("Part A: E13 binary star, N = 2 (bits)")
    m = e13_model()
    ok(len(m.outcomes) == 8 and abs(sum(m.q.values()) - 1) < TOL
       and abs(sum(m.p.values()) - 1) < TOL, "8 outcomes; q and p_theta normalized")
    tab_q = {(0, 0, 0): 0.36, (0, 0, 1): 0.09, (0, 1, 0): 0.04, (0, 1, 1): 0.01}
    tab_p = {(0, 0, 0): 0.2975, (0, 0, 1): 0.1275, (0, 1, 0): 0.0225, (0, 1, 1): 0.0525}
    good = True
    for x in tab_q:
        xf = tuple(1 - b for b in x)
        good &= all(abs(m.q[y] - tab_q[x]) < TOL and abs(m.p[y] - tab_p[x]) < TOL for y in (x, xf))
    ok(good, "eight-outcome table in the S21a2 note (q and p_theta, flip symmetric)")
    L = m.L_direct()
    R, K2, Kp = m.R(), m.K_n(2), m.K_prior()
    ok(abs(L - (R - K2 - Kp)) < TOL, f"direct L = R - K2 - Kprior  ({L:.12f})")
    ok(abs(-L - 1.1261868015905) < 1e-9, f"-L = {-L:.10f} bits")
    ok(abs(-R - (0.1 * log2(1 / 0.15) + 0.9 * log2(1 / 0.85))) < TOL, f"-R = {-R:.10f}")
    db = lambda a, b: a * log2(a / b) + (1 - a) * log2((1 - a) / (1 - b))
    ok(abs(K2 - (0.8 * db(0.1, 0.3) + 0.2 * db(0.1, 0.7))) < TOL, f"K2 = {K2:.10f} (closed form)")
    hb = -(0.2 * log2(0.2) + 0.8 * log2(0.8))
    ok(abs(Kp - (1 - hb)) < TOL, f"Kprior = 1 - h(0.2) = {Kp:.10f}")
    px0 = m.p_x0()
    ok(abs(px0[0] - 0.5) < TOL, "model marginal of X0 is fair")
    nll = -sum(m.q0[a] * log2(px0[a]) for a in (0, 1))
    ok(abs(nll - 1.0) < TOL, "-E_q log p_theta(X0) = 1 bit")
    gap = -L - 1.0
    ok(abs(gap - m.gap_kl()) < TOL and gap > 0, f"gap {gap:.10f} = averaged posterior KL > 0")
    nats = {"-L": 0.780613206306, "-R": 0.335979035037, "K2": 0.251889414248, "Kprior": 0.192744757022}
    bits = {"-L": -L, "-R": -R, "K2": K2, "Kprior": Kp}
    ok(all(abs(nats[k] / math.log(2) - bits[k]) < 1e-11 for k in nats),
       "E13 nats values / ln 2 equal the bit values")
    p12 = sum(v for x, v in m.q.items() if x[1] == x[2])
    ok(abs(p12 - 0.74) < TOL, "P(X1 = X2) = 0.74: marginally dependent (S05 note)")
    return m, bits, gap


# ---------------------------------------------------------------------------
# Part B: random star laws
# ---------------------------------------------------------------------------

def part_b(rng):
    print("Part B: random positive finite star laws, N = 2..4")
    worst_id, worst_gap, n_ci, n_ci_fail_drop, n = 0.0, 0.0, 0, 0, 0
    bound_ok = True
    for trial in range(60):
        N = 2 + trial % 3
        m, qk = rand_star(rng, N)
        n += 1
        L = m.L_direct()
        worst_id = max(worst_id, abs(L - m.decomposition()))
        Elog = sum(qv * log2(m.p_x0()[x[0]]) for x, qv in m.q.items())
        bound_ok &= L <= Elog + TOL
        worst_gap = max(worst_gap, abs((Elog - L) - m.gap_kl()))
        for k in range(2, N + 1):
            tail = list(range(k, N + 1))
            c = m.q_cond(k - 1, [0] + tail)
            n_ci += all(abs(c[key][u] - qk[k - 1][key[0]][u]) < TOL for key in c for u in c[key])
            c2 = m.q_cond(k - 1, tail)  # x0 dropped from the conditioning set
            n_ci_fail_drop += any(abs(c2[key][u] - qk[k - 1][a][u]) > 1e-6
                                  for key in c2 for a in range(m.A[0]) for u in c2[key])
    total_ci = sum(2 + t % 3 - 1 for t in range(60))
    ok(worst_id < 1e-9, f"identity L = R - sum K_n - Kprior on {n} laws (max err {worst_id:.1e})")
    ok(bound_ok, "L <= E_q log p_theta(X0) on every law")
    ok(worst_gap < 1e-9, f"gap = E_q(x0) D(q(.|x0) || p_theta(.|x0)) (max err {worst_gap:.1e})")
    ok(n_ci == total_ci, f"star CI q(x^(n-1)|x0,tail) = q(x^(n-1)|x0): {n_ci}/{total_ci}")
    ok(n_ci_fail_drop == total_ci, f"dropping x0 breaks it: {n_ci_fail_drop}/{total_ci}")


# ---------------------------------------------------------------------------
# Part C: Markov forward chain contrast
# ---------------------------------------------------------------------------

def rand_markov(rng, N):
    A = [rng.randint(2, 3) for _ in range(N + 1)]
    q0 = rand_dist(rng, A[0])
    T = {k: [rand_dist(rng, A[k]) for _ in range(A[k - 1])] for k in range(1, N + 1)}

    def f(x):
        v = 1.0
        for k in range(1, len(x)):
            v *= T[k][x[k - 1]][x[k]]
        return v
    prior, cond = rand_whole_tail_model(rng, A)
    return Model(A, q0, f, prior, cond)


def part_c(rng):
    print("Part C: Markov forward chain contrast (S22)")
    markov_cond, star_mismatch, bound, total, worst = 0, 0, True, 0, 0.0
    for trial in range(40):
        N = 2 + trial % 3
        m = rand_markov(rng, N)
        for k in range(2, N + 1):
            total += 1
            full = m.q_cond(k - 1, [0] + list(range(k, N + 1)))
            short = m.q_cond(k - 1, [0, k])
            markov_cond += all(abs(full[key][u] - short[(key[0], key[1])][u]) < TOL
                               for key in full for u in full[key])
        L = m.L_direct()
        d = abs(L - m.decomposition())
        worst = max(worst, d)
        star_mismatch += d > 1e-6
        Elog = sum(qv * log2(m.p_x0()[x[0]]) for x, qv in m.q.items())
        bound &= L <= Elog + TOL
    ok(markov_cond == total, f"Markov: q(x^(n-1)|x0,tail) = q(x^(n-1)|x0,x^(n)) ({markov_cond}/{total})")
    ok(bound, "Markov: ELBO bound L <= E_q log p_theta(X0) still holds")
    return star_mismatch, worst


# ---------------------------------------------------------------------------
# Part D: mutations must fail
# ---------------------------------------------------------------------------

def part_d(rng, e13, markov_mismatch):
    print("Part D: mutations (each must FAIL the identity)")
    star3, _ = rand_star(random.Random(20261222), 3)
    for name, m in (("E13", e13), ("random N=3", star3)):
        L = m.L_direct()
        Ks = sum(m.K_n(n) for n in range(2, m.N + 1))
        flipped = m.R() + Ks + m.K_prior()
        ok(abs(L - flipped) > 1e-3, f"{name}: flipped KL sign fails (off by {abs(L - flipped):.4f})")
        swapped = m.R() - sum(m.K_n(n, order="pq") for n in range(2, m.N + 1)) - m.K_prior(order="pq")
        ok(abs(L - swapped) > 1e-3, f"{name}: swapped KL order fails (off by {abs(L - swapped):.4f})")
        prod_outer = 0.0
        for n in range(2, m.N + 1):
            tail_idx = list(range(n, m.N + 1))
            tm = m.q_marg(tail_idx)
            outer = {(a,) + t: m.q0[a] * w for a in range(m.A[0]) for t, w in tm.items()}
            prod_outer += m.K_n(n, outer=outer)
        mut = m.R() - prod_outer - m.K_prior()
        ok(abs(L - mut) > 1e-3, f"{name}: product outer law q(x0)q(tail) fails (off by {abs(L - mut):.4f})")
    # tail-dropped model conditional: replace p_theta(x^(n-1)|x^(n:N)) by its
    # marginal p_theta(x^(n-1)|x^(n)) inside K_n (needs N >= 3 to differ)
    m = star3
    pm = {}
    for x, v in m.p.items():
        pm[(x[1], x[2])] = pm.get((x[1], x[2]), 0.0) + v
    p2 = {}
    for (a, b), v in pm.items():
        p2.setdefault(b, {})[a] = v
    short = {tail: {u: p2[tail[0]][u] / sum(p2[tail[0]].values()) for u in range(m.A[1])}
             for tail in m.cond[2]}
    mut = m.R() - m.K_n(2, model=short) - m.K_n(3) - m.K_prior()
    ok(abs(m.L_direct() - mut) > 1e-3, f"random N=3: tail-dropped model conditional fails (off by {abs(m.L_direct() - mut):.4f})")
    ok(markov_mismatch[0] == 40, f"Markov law in the star identity fails on {markov_mismatch[0]}/40 chains (largest error {markov_mismatch[1]:.3f} bits)")


# ---------------------------------------------------------------------------
# Part E: displayed numbers, counter, control characters
# ---------------------------------------------------------------------------

def slide_block(html, sid):
    m = re.search(r"<!-- %s — .*?-->(.*?)(?=<!-- S\d|<div class=\"progress-bar\")" % sid, html, re.S)
    return m.group(1) if m else ""


def part_e(bits, gap):
    print("Part E: displayed numbers, counter, control characters")
    deck = DECK.read_text(encoding="utf-8")
    note = NOTE.read_text(encoding="utf-8")
    s21a = slide_block(deck, "S21a1") + slide_block(deck, "S21a2")
    s21b = slide_block(deck, "S21b")
    ok(all(f"Bern}}({p})" in s21a for p in ("0.1", "0.2", "0.3", "0.15")),
       "S21a1-S21a2 show the four Bernoulli parameters 0.1, 0.2, 0.3, 0.15")
    ok("=1$ bit" in s21a, "S21a2 shows the 1-bit model likelihood")
    ok("=1$ bit" in slide_block(deck, "S21a2"), "the 1-bit value sits on S21a2")
    nums = [float(v) for v in re.findall(r"\d\.\d{6}", s21b)]
    want = [round(bits["-L"], 6), round(bits["-R"], 6), round(bits["K2"], 6),
            round(bits["Kprior"], 6), round(gap, 6)]
    ok(nums == want, f"S21b numbers {nums} = computed {want}")
    ok("rounded to 6 decimals" in s21b, "S21b states the rounding")
    note_vals = ["1.126187", "0.484715", "0.363400", "0.278072", "0.126187",
                 "0.780613", "0.335979", "0.251889", "0.192745", "0.74"]
    ok(all(v in note for v in note_vals), "note carries the bit, nat and 0.74 values")
    ok(abs(round(0.780613206306, 6) - 0.780613) < 1e-12 and round(0.192744757022, 6) == 0.192745,
       "note nat values are the E13 values rounded to 6 decimals")
    n_slides = len(re.findall(r'<div class="slide[ "]', deck))
    ok(n_slides == 37 and "1 / 37" in deck, f"deck has {n_slides} slides and counter 1 / 37")
    n_art = len(re.findall(r"<article[ >]", note))
    ok(n_art == n_slides, f"note has {n_art} articles, one per slide")
    deck_ids = re.findall(r'<div class="slide[^"]*"[^>]*data-slide-id="([^"]+)"', deck)
    note_ids = re.findall(r'<article[^>]*data-slide-id="([^"]+)"', note)
    ok(len(deck_ids) == n_slides and deck_ids == note_ids,
       f"deck and note slide-ID sequences are equal ({len(deck_ids)} / {len(note_ids)})")
    pace = re.findall(r"&asymp;([\d.]+) min(?: \(student work\))? &middot; elapsed &asymp;([\d.]+) min", note)
    mins = [float(a) for a, _ in pace]
    run, good = 0.0, len(pace) == n_art
    for a, e in pace:
        run += float(a)
        good &= abs(run - float(e)) < 1e-9
    ok(good and abs(sum(mins) - 40) < 1e-9,
       f"note pace lines: {len(pace)} lines, minutes sum {sum(mins):g}, running elapsed consistent, final 40")
    pause = dict(zip(note_ids, mins)) if len(mins) == len(note_ids) else {}
    ok(pause.get("S10") == 3 and pause.get("S17") == 5, "work pauses: S10 = 3 min, S17 = 5 min")
    for path, txt in ((DECK, deck), (NOTE, note)):
        bad = [hex(ord(c)) for c in txt if ord(c) < 32 and c not in "\t\n\r"]
        ok(not bad, f"no C0 control characters in {path.name} {bad[:5]}")


def main():
    rng = random.Random(14)
    e13, bits, gap = part_a()
    if "--print-s21" in sys.argv:
        for k in ("-L", "-R", "K2", "Kprior"):
            print(f"  {k:7s} {bits[k]:.6f} bits")
        print(f"  gap     {gap:.6f} bits")
    part_b(rng)
    mm = part_c(rng)
    part_d(rng, e13, mm)
    part_e(bits, gap)
    if FAILS:
        print(f"\n{len(FAILS)} CHECK(S) FAILED")
        sys.exit(1)
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
