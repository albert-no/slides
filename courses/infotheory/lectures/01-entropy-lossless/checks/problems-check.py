"""Exact checks for the problem-session answers (problems01-03, E29).
Run from the topic folder courses/infotheory/lectures/01-entropy-lossless/: python3 -I checks/problems-check.py"""
from fractions import Fraction as F
from itertools import product
from math import comb, log2

def lg(fr):  # exact log2 of a power of two fraction
    n, d = fr.numerator, fr.denominator
    assert n == 1 and d & (d - 1) == 0, fr
    return -(d.bit_length() - 1)

# problems01 part 1: midterm2024 P1(2)(a)
p = [F(1,2),F(1,4),F(1,8),F(1,16),F(1,32),F(1,32)]
assert sum(p) == 1
contrib = [x * -lg(x) for x in p]
H = sum(contrib)
print("M24 contributions:", [str(c) for c in contrib], "H =", H, float(H))
assert H == F(31,16)
print("log2 6 =", log2(6), " gap =", log2(6) - float(H))
assert float(H) < log2(6)

# problems01 part 2 / problems03: midterm2025 P1(a) run length L, P(L=j)=2^-j
# Derive pmf by enumeration: run starting at X1 (either value) has length j iff X2..Xj = X1 and X_{j+1} != X1
for j in range(1, 8):
    K = j + 1
    cnt = sum(1 for xs in product([0,1], repeat=K) if all(xs[i]==xs[0] for i in range(j)) and xs[j]!=xs[0])
    assert F(cnt, 2**K) == F(1, 2**j), j
# Series identity sum j r^j = r/(1-r)^2 at r=1/2, and partial sums: S_N = 2 - (N+2)/2^N
r = F(1,2)
assert r/(1-r)**2 == 2
for N in range(1, 60):
    S = sum(F(j, 2**j) for j in range(1, N+1))
    assert S == 2 - F(N+2, 2**N)
print("H(L) partial sums S_N = 2 - (N+2)/2^N -> 2 ; E[L] identical series = 2")
print("first terms of j/2^j:", [str(F(j,2**j)) for j in range(1,6)])
# unary code 0^(j-1)1: prefix-free check and Kraft sum
codes = ['0'*(j-1)+'1' for j in range(1, 30)]
assert not any(a != b and b.startswith(a) for a in codes for b in codes)
print("unary prefix-free; Kraft partial sum to 29 =", sum(F(1,2**len(c)) for c in codes))
# Tuple (X1, L1..L10): product law 2^-(1 + sum l). Check independence on a small truncated case by enumeration:
# for m runs (m=2), P(X1=x, L1=a, L2=b) from sequences of length 1+a+b
def tuple_prob(x, ls):
    K = sum(ls) + 1
    tot = F(0)
    for xs in product([0,1], repeat=K):
        if xs[0] != x: continue
        pos, ok, cur = 0, True, x
        for l in ls:
            if any(xs[pos+i] != cur for i in range(l)): ok = False; break
            pos += l; cur = 1 - cur
        if ok and xs[pos] == cur:  # next run starts with flipped symbol => previous run ended exactly
            tot += F(1, 2**K)
    return tot
for x in (0,1):
    for ls in [(1,1),(2,1),(1,3),(3,2),(2,2,1)]:
        assert tuple_prob(x, ls) == F(1, 2**(1+sum(ls))), (x, ls)
print("tuple law P(X1=x,L1..Lm)=2^-(1+sum l) verified by enumeration (small cases)")
H_tuple = 1 + 10*2
EL = 10*2
print("H(X1,L1..L10) =", H_tuple, "; Albert's code mean =", 1 + 10*2, "; E[sum L] =", EL)
assert H_tuple == 21 and EL == 20

# problems03 S12c (F03): the finite string of ten complete runs, W = X_1..X_S with S = L_1+...+L_10,
# is in bijection with the tuple (X_1, L_1..L_10), so H(W) = H(tuple) = 21 bits, not E[S]*1 = 20.
def runs(w):
    ls, cur = [], 1
    for a, b in zip(w, w[1:]):
        if a == b: cur += 1
        else: ls.append(cur); cur = 1
    ls.append(cur); return w[0], tuple(ls)
def build(x, ls):
    out, cur = [], x
    for l in ls: out += [cur]*l; cur = 1 - cur
    return tuple(out)
for n in range(10, 17):
    ws = [w for w in product([0,1], repeat=n) if len(runs(w)[1]) == 10]
    assert len(ws) == 2*comb(n-1, 9), n
    tups = {runs(w) for w in ws}
    assert len(tups) == len(ws)                      # injective
    assert all(build(*runs(w)) == w for w in ws)     # inverse
# P(first ten runs = w) = 2^-(|w|+1): the stop needs the next bit to flip (tuple law above).
# So H(W) = E[S+1]; check the exact series sum_n 2C(n-1,9) 2^-(n+1) (n+1) -> 21, mass -> 1.
mass = sum(F(2*comb(n-1,9), 2**(n+1)) for n in range(10, 800))
HW = sum(F(2*comb(n-1,9), 2**(n+1)) * (n+1) for n in range(10, 800))
ES = sum(F(2*comb(n-1,9), 2**(n+1)) * n for n in range(10, 800))
assert abs(mass - 1) < F(1, 10**150) and abs(HW - 21) < F(1, 10**150) and abs(ES - 20) < F(1, 10**150)
print("ten-run string <-> tuple bijection (n<=16); H(string) = E[S+1] -> 21 bits; E[S] -> 20 symbols")
print("ratio of expected totals: 21/20 =", F(21, 20), "code bits per source symbol")

# problems02: midterm2026 P1(4) World Series. Enumerate all stopped sequences.
outs = []
def grow(s, a, b):
    if a == 4 or b == 4: outs.append(s); return
    grow(s+'A', a+1, b); grow(s+'B', a, b+1)
grow('', 0, 0)
probs = {s: F(1, 2**len(s)) for s in outs}
assert sum(probs.values()) == 1
byN = {n: [s for s in outs if len(s)==n] for n in range(4,8)}
for n in range(4,8):
    assert len(byN[n]) == 2*comb(n-1,3)
PN = {n: F(len(byN[n]), 2**n) for n in range(4,8)}
print("World Series counts:", {n: len(byN[n]) for n in byN}, "total", len(outs))
print("P(N=n):", {n: str(v) for n,v in PN.items()})
assert [PN[n] for n in range(4,8)] == [F(1,8),F(1,4),F(5,16),F(5,16)]
HX = sum(pr * -lg(pr) for pr in probs.values())
EN = sum(n*PN[n] for n in PN)
terms = [n*PN[n] for n in range(4,8)]
print("terms n P(N=n):", [str(t) for t in terms], "H(X) =", HX, float(HX), "E[N] =", EN)
assert HX == EN == F(93,16)
assert terms == [F(4,8), F(5,4), F(30,16), F(35,16)]
for ex in ['AAAA','BABABAB','BBBAAAA']: assert ex in probs
for bad in ['AAAAB','AAABAAA']: assert bad not in probs
HN = -sum(v*log2(v) for v in PN.values())
print("contrast: H(winner) = 1 bit; H(N) =", HN, "bits (not asked); 7 bits = 128 equally likely strings")
# example strings used on problems02 S03a/S03b/S05a/S05b/S08a/S08b
for ex in ['AAAA','ABAAA','BABABAB','BBBB','AAABA','BAAAA','AABBAA','BBABAB','BBBAAAA']: assert ex in probs, ex
for bad in ['AAAAB','AAABAAA','AABBAB']: assert bad not in probs, bad
print("problems01 S12 partial sums N=1..5:", [str(sum(F(j,2**j) for j in range(1,N+1))) for N in range(1,6)])
print("problems01 S06 numerators over 32:", [int(c*32) for c in contrib], "sum", sum(int(c*32) for c in contrib))
print("problems02 S10 numerators over 16:", [int(t*16) for t in terms])
print("H(U)/log2 6 bar ratio =", float(H)/log2(6))
print("ALL CHECKS PASSED")
