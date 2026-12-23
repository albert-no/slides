"""Bar geometry for lecture02-lossless-limits.html slide S22.

Run from the topic folder: python3 checks/l2-s22-bars.py
"""
# S22 bar geometry: K ~ Binomial(20, 1/4); X = 90 + 70k (bar left), width 46; Y = 320 - 1200*P(K=k)
from fractions import Fraction as F
from math import comb
n=20
for k in range(13):
    p=comb(n,k)*F(1,4)**k*F(3,4)**(n-k); h=1200*float(p)
    print(f'<rect x="{90+70*k}" y="{320-h:.1f}" width="46" height="{h:.1f}" rx="3" fill="{"#d94040" if k==0 else "#003876"}"/>  <!-- k={k} P={float(p):.4f} -->')
