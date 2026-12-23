#!/usr/bin/env python3
"""Checks for problems10-mi-information-density (P10).

Run from courses/infotheory/lectures/04-variational-contrastive/:
    python3 checks/check-problems10.py
Plain Python (fractions + math), deterministic, no inputs. Units: log base 2, bits.

Covers
  Part A  Midterm 2024 P1(1), cumulative coins: exact enumeration of the joint law of
          (X1,...,Xn) for n = 2..6; I(X1; X2..Xn) = 1/2 bit; X2 masses; H(X1|X2) = 1/2;
          H(X1) = 1; conditional independence I(X1; X3..Xn | X2) = 0; exam route
          H(X2) - H(Z2) = 3/2 - 1.
  Part B  Midterm 2024 P1(3), information density: on a finite positive model,
          exact block factorization p(x^n,y^n)/(p(x^n)p(y^n)) = prod r(x_i,y_i) for n = 1..4,
          marginal-of-block = product of marginals, the expectation of the
          normalized log ratio equals I(X;Y) for every n (exact mean, not a limit claim),
          and E iota = H(X)+H(Y)-H(X,Y). The WLLN step is a proof on the slides; nothing
          here simulates it.
  Part C  Instructor illustration (E09 binary source): iota values log2(3/2) w.p. 3/4,
          -1 w.p. 1/4; expectation 0.188722 bits = 1 - h_b(1/4).
"""
from fractions import Fraction as F
from itertools import product
from math import log2, isclose

TOL = 1e-12


def H(masses):
    return -sum(float(m) * log2(m) for m in masses if m > 0)


def marginal(joint, idx):
    out = {}
    for k, v in joint.items():
        key = tuple(k[i] for i in idx)
        out[key] = out.get(key, 0) + v
    return out


def mi(joint, a, b):
    """I(A;B) in bits for coordinate index tuples a, b of a finite joint law."""
    pab = marginal(joint, a + b)
    pa = marginal(joint, a)
    pb = marginal(joint, b)
    return sum(float(v) * log2(v / (pa[k[:len(a)]] * pb[k[len(a):]]))
               for k, v in pab.items() if v > 0)


def cmi(joint, a, c, b):
    """I(A;C|B) = H(A,B)+H(C,B)-H(A,B,C)-H(B)."""
    return (H(marginal(joint, a + b).values()) + H(marginal(joint, c + b).values())
            - H(marginal(joint, a + b + c).values()) - H(marginal(joint, b).values()))


# ---------------- Part A: cumulative coins ----------------
for n in range(2, 7):
    joint = {}
    for z in product((0, 1), repeat=n):
        xs = tuple(sum(z[:i + 1]) for i in range(n))
        joint[xs] = joint.get(xs, 0) + F(1, 2 ** n)
    assert sum(joint.values()) == 1
    rest = tuple(range(1, n))
    I = mi(joint, (0,), rest)
    assert isclose(I, 0.5, abs_tol=TOL), (n, I)
    assert isclose(mi(joint, (0,), (1,)), 0.5, abs_tol=TOL)
    if n >= 3:
        assert abs(cmi(joint, (0,), tuple(range(2, n)), (1,))) < TOL, n
    # X2 law and H(X1|X2)
    p2 = marginal(joint, (1,))
    assert p2 == {(0,): F(1, 4), (1,): F(1, 2), (2,): F(1, 4)}
    p12 = marginal(joint, (0, 1))
    assert p12 == {(0, 0): F(1, 4), (0, 1): F(1, 4), (1, 1): F(1, 4), (1, 2): F(1, 4)}
    # conditional law of X1 given X2 = 1 is fair; deterministic at 0 and 2
    assert p12[(0, 1)] / p2[(1,)] == F(1, 2) and p12[(1, 1)] / p2[(1,)] == F(1, 2)
    h1_given_2 = H(p12.values()) - H(p2.values())
    assert isclose(h1_given_2, 0.5, abs_tol=TOL)
    assert isclose(H(marginal(joint, (0,)).values()), 1.0, abs_tol=TOL)
    assert isclose(H(p2.values()), 1.5, abs_tol=TOL)
    print(f"A n={n}: I(X1;X2..Xn)={I:.12f} bit; joint support {len(joint)} points")
# weighted conditional entropies 1/4*0 + 1/2*1 + 1/4*0
assert F(1, 4) * 0 + F(1, 2) * 1 + F(1, 4) * 0 == F(1, 2)
assert isclose(1.5 - 1.0, 0.5)  # exam route H(X2) - H(Z2)
print("A: X2 masses (1/4,1/2,1/4); H(X1|X2)=1/2; H(X1)=1; H(X2)=3/2; CI given X2 holds")

# ---------------- Part B: information density on a finite positive model ----------------
# Illustrative positive joint on {0,1,2} x {0,1} (all masses > 0, dependent).
pxy = {(0, 0): F(1, 4), (0, 1): F(1, 12), (1, 0): F(1, 6),
       (1, 1): F(1, 6), (2, 0): F(1, 12), (2, 1): F(1, 4)}
assert sum(pxy.values()) == 1 and all(v > 0 for v in pxy.values())
px = {x: sum(v for (a, _), v in pxy.items() if a == x) for x in (0, 1, 2)}
py = {y: sum(v for (_, b), v in pxy.items() if b == y) for y in (0, 1)}
r = {k: v / (px[k[0]] * py[k[1]]) for k, v in pxy.items()}
I_xy = sum(float(v) * log2(r[k]) for k, v in pxy.items())
assert isclose(I_xy, H(px.values()) + H(py.values()) - H(pxy.values()), abs_tol=TOL)
assert I_xy > 0
for n in range(1, 5):
    pairs = list(pxy)
    block = {}
    for seq in product(pairs, repeat=n):
        p = F(1)
        for k in seq:
            p *= pxy[k]
        block[seq] = p
    # block marginals computed by summation, compared with the product of marginals
    bx, by = {}, {}
    for seq, p in block.items():
        xs = tuple(k[0] for k in seq)
        ys = tuple(k[1] for k in seq)
        bx[xs] = bx.get(xs, 0) + p
        by[ys] = by.get(ys, 0) + p
    mean = 0.0
    for seq, p in block.items():
        xs = tuple(k[0] for k in seq)
        ys = tuple(k[1] for k in seq)
        prod_px = F(1)
        prod_py = F(1)
        prod_r = F(1)
        for (a, b) in seq:
            prod_px *= px[a]
            prod_py *= py[b]
            prod_r *= r[(a, b)]
        assert bx[xs] == prod_px and by[ys] == prod_py
        ratio = p / (bx[xs] * by[ys])
        assert ratio == prod_r  # exact factorization
        val = log2(ratio) / n
        assert isclose(val, sum(log2(r[k]) for k in seq) / n, abs_tol=1e-12)
        mean += float(p) * val
    assert isclose(mean, I_xy, abs_tol=1e-12), (n, mean, I_xy)
    print(f"B n={n}: {len(block)} blocks, ratio = product of r exactly; E[(1/n)log ratio]={mean:.12f}")
print(f"B: I(X;Y) = {I_xy:.12f} bits = H(X)+H(Y)-H(X,Y) on the 3x2 positive model")

# ---------------- Part C: E09 binary illustration ----------------
pb = {(0, 0): F(3, 8), (0, 1): F(1, 8), (1, 0): F(1, 8), (1, 1): F(3, 8)}
rb = {k: v / (F(1, 2) * F(1, 2)) for k, v in pb.items()}
assert rb[(0, 0)] == F(3, 2) and rb[(0, 1)] == F(1, 2)
agree = pb[(0, 0)] + pb[(1, 1)]
assert agree == F(3, 4)
assert isclose(log2(1.5), 0.584963, abs_tol=5e-7)
assert log2(0.5) == -1.0
E_iota = 0.75 * log2(1.5) + 0.25 * (-1.0)
hb = -(0.25 * log2(0.25) + 0.75 * log2(0.75))
assert isclose(E_iota, 1 - hb, abs_tol=TOL)
assert isclose(E_iota, 0.1887218755, abs_tol=1e-10)
assert round(E_iota, 6) == 0.188722
assert isclose(0.75 * 0.584963, 0.43872225, abs_tol=1e-12)
print(f"C: iota = {log2(1.5):.6f} (p=3/4), -1 (p=1/4); E iota = {E_iota:.10f} bits = 1 - h_b(1/4)")

# ---------------- Part D: deck/note structure (IDs, minutes, sections) ----------------
import os, re
_here = os.path.dirname(os.path.abspath(__file__))
_deck = open(os.path.join(_here, "..", "problems10-mi-information-density.html"), encoding="utf-8").read()
_note = open(os.path.join(_here, "..", "problems10-mi-information-density-note.html"), encoding="utf-8").read()
deck_ids = re.findall(r'<div class="slide[^"]*" data-slide-id="([^"]+)"', _deck)
note_ids = re.findall(r'<article data-slide-id="([^"]+)"', _note)
EXPECTED = ["S01", "S02a", "S02b", "S03", "S04a", "S04b", "S05", "S06a1", "S06a2", "S06b",
            "S07a", "S07b", "S08a", "S08b", "S09", "S10", "S11a", "S11b", "S12", "S13a", "S13b",
            "S14a", "S14b", "S15a", "S15b", "S16a", "S16b", "S17a", "S17b", "S18a", "S18b", "S19"]
assert deck_ids == EXPECTED, deck_ids
assert note_ids == EXPECTED, note_ids
assert f"1 / {len(deck_ids)}" in _deck
arts = re.findall(r'<article data-slide-id="([^"]+)">\s*<h2>(\d+)\. .*?</h2>\s*<p class="pace">([^&]+?) &middot; &asymp;([\d.]+) min.*?elapsed &asymp;([\d.]+) min</p>', _note, re.S)
assert [a[0] for a in arts] == EXPECTED, "pace/h2 format"
mins = {a[0]: F(a[3]) for a in arts}
el = F(0)
for k, (sid, num, sec, m, e) in enumerate(arts, 1):
    assert int(num) == k, (sid, num)
    el += F(m)
    assert F(e) == el, (sid, e, el)
assert el == 40
sec_tot = {}
for sid, num, sec, m, e in arts:
    sec_tot[sec] = sec_tot.get(sec, 0) + F(m)
assert sec_tot == {"Opening": F(5, 2), "Cumulative coins": F(33, 2),
                   "Information-density limit": 19, "Closing": 2}, sec_tot
GROUPS = {("S02a", "S02b"): 2, ("S04a", "S04b"): 2, ("S05",): 5, ("S06a1", "S06a2"): F(3, 2),
          ("S06b",): F(3, 2), ("S07a", "S07b"): 2, ("S08a", "S08b"): F(5, 2), ("S11a", "S11b"): 2,
          ("S12",): 5, ("S13a", "S13b"): F(5, 2), ("S14a", "S14b"): F(5, 2), ("S15a", "S15b"): F(5, 2),
          ("S16a", "S16b"): 2, ("S17a", "S17b"): 2, ("S18a", "S18b"): F(3, 2)}
for g, tot in GROUPS.items():
    got = sum(mins[sid] for sid in g)
    assert got == tot, (g, got, tot)
print(f"D: {len(deck_ids)} deck IDs == note IDs; page numbers, elapsed (ends 40), section and group minutes consistent")

print("ALL CHECKS PASSED")
