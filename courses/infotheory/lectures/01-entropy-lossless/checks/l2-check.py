"""Exact checks for the numbers in lecture02-lossless-limits.html and its note.

Run from the topic folder: python3 checks/l2-check.py
"""
from fractions import Fraction as F
from math import comb, log2, ceil
import itertools

def concat(code, word): return "".join(code[s] for s in word)

# S05: non-UD code A=0,B=1,C=10 : "BA" and "C" collide
bad = {"A":"0","B":"1","C":"10"}
assert concat(bad,"BA") == concat(bad,"C") == "10"
# prefix code A=0,B=10,C=11 is prefix-free; check all words up to length 6 decode uniquely
good = {"A":"0","B":"10","C":"11"}
def prefix_free(c):
    w=list(c.values()); return not any(a!=b and b.startswith(a) for a in w for b in w)
assert prefix_free(good) and not prefix_free(bad)
seen={}
for k in range(1,7):
    for word in itertools.product("ABC",repeat=k):
        s=concat(good,word); assert s not in seen, (s,word); seen[s]=word
print("S05 collision BA=C='10' ok; prefix code injective up to 6 symbols")

# S06 tree example p=(1/2,1/4,1/4), code 0,10,11
p6=[F(1,2),F(1,4),F(1,4)]; l6=[1,2,2]
print("S06 L =", sum(a*b for a,b in zip(p6,l6)), " Kraft =", sum(F(1,2**l) for l in l6))

# S07 depth-3 budget for lengths 1,2,3 (codewords 0,10,110)
for l in [1,2,3]: print(f"S07 length {l}: blocks {2**(3-l)} of 8 depth-3 leaves = {F(2**(3-l),8)}")
print("S07 Kraft sum (1,2,3) =", sum(F(1,2**l) for l in [1,2,3]))

# S10 greedy for lengths (2,2,3,3,3)
ls=[2,2,3,3,3]; assert sum(F(1,2**l) for l in ls)==F(7,8)
used=[]
for i,l in enumerate(ls):
    free=[format(v,f"0{l}b") for v in range(2**l)
          if not any(format(v,f"0{l}b").startswith(u) for u in used)]
    formula = 2**l*(1-sum(F(1,2**u) for u in ls[:i]))
    assert len(free)==formula
    print(f"S10 step {i+1}: length {l}, free depth-{l} nodes {len(free)} (formula {formula}), take {free[0]}")
    used.append(free[0])
assert prefix_free(dict(enumerate(used)))
print("S10 codewords", used)

# S19 dyadic
p=[F(1,2),F(1,4),F(1,8),F(1,8)]
H=sum(x*F(int(round(log2(1/x)))) for x in p)  # exact since dyadic
l=[ceil(log2(1/x)) for x in p]; L=sum(a*b for a,b in zip(p,l))
print("S19 lengths",l,"H =",H,"L =",L,"Kraft",sum(F(1,2**k) for k in l))
assert H==L==F(7,4)

# E20 skewed example correction (mention only in notes)
q=[0.99,0.01]; ls_sh=[ceil(-log2(x)) for x in q]
print("E20 Shannon lengths",ls_sh,"mean",sum(a*b for a,b in zip(q,ls_sh)),"; Huffman (1,1) mean 1")

# S22 Bernoulli(1/4), n=20
n=20; th=F(1,4)
Hb = -(0.25*log2(0.25)+0.75*log2(0.75))
print("S22 H_b(1/4) =",round(Hb,6)," -log2(3/4) =",round(-log2(0.75),6))
pk=[comb(n,k)*th**k*(1-th)**(n-k) for k in range(n+1)]
assert sum(pk)==1
for k in range(0,13): print(f"   P(K={k}) = {float(pk[k]):.4f}")
p0=(1-th)**n; p5=th**5*(1-th)**15
print("S22 all-zero prob",float(p0)," single k=5 string",float(p5)," ratio",p0/p5,"=3^5",
      " class k=5 total",float(pk[5])," count",comb(20,5))
print("S22 surprisal rate all-zero",-log2(float(p0))/n," k=5 string",-log2(float(p5))/n)
print("S22 mode k =", max(range(n+1),key=lambda k:pk[k]))
print("S22 P(3<=K<=7) =", float(sum(pk[3:8])))

# E20 entropy of skewed example (our calculation)
from math import log2 as _l
_p=0.99
print("E20 H_b(0.01) =", round(-_p*_l(_p)-(1-_p)*_l(1-_p),4), " Shannon lengths", (__import__('math').ceil(-_l(_p)), __import__('math').ceil(-_l(1-_p))), " mean", round(_p*1+(1-_p)*7,4))
# S38 / S39 checks: dyadic l(a)=1 < H=1.75
print("S39 l(a)=1 < H=1.75:", 1 < 1.75)

# S31 note: equality example. Uniform binary source, H = 1, R = 1: the identity map
# on {0,1}^n uses M_n = floor(2^n) = 2^n indices and has zero error.
for n in range(1,9):
    assert 2**n == len(list(itertools.product("01",repeat=n)))
print("S31 uniform binary: identity code, M_n = 2^n = |{0,1}^n| for n=1..8, zero error at R = H = 1")

# S32 note: the real chain 2^{n(H+eps)} <= floor(2^{nR}) can fail at small n;
# the integer chain |A| <= floor(2^{n(H+eps)}) <= floor(2^{nR}) always holds.
he, R, n = 0.9, 0.95, 1
assert 2**(n*he) > int(2**(n*R)) == 1
print(f"S32 n=1, H+eps=0.9, R=0.95: 2^0.9 = {2**0.9:.4f} > floor(2^0.95) = {int(2**0.95)}")
