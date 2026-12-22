# Generates polyline points for lecture01 inline SVG curves (exact formulas; transforms noted).
from math import log2
def H(p): return 0 if p in (0,1) else -p*log2(p)-(1-p)*log2(1-p)
def pts(xs,fx,fy): return " ".join(f"{fx(x):.1f},{fy(x):.1f}" for x in xs)
# F1 surprisal s(p)=-log2 p, p in [0.15,1]; X=120+700p, Y=300-90 s
xs=[0.15+i*(0.85/60) for i in range(61)]
print("F1", pts(xs,lambda p:120+700*p,lambda p:300-90*(-log2(p))))
# F3 binary entropy; X=100+700p, Y=320-260 H
xs=[i/80 for i in range(81)]
print("F3", pts(xs,lambda p:100+700*p,lambda p:320-260*H(p)))
# F4 -log2 y, y in [0.3,3]; X=60+250y, Y=170-90 f
xs=[0.3+i*(2.7/60) for i in range(61)]
print("F4", pts(xs,lambda y:60+250*y,lambda y:170-90*(-log2(y))))
# F5 perplexity 2^h, h in [0,3]; X=80+250h, Y=330-35*2^h
xs=[i*3/60 for i in range(61)]
print("F5", pts(xs,lambda h:80+250*h,lambda h:330-35*2**h))
print("pts5", [(80+250*h, round(330-35*2**h,1)) for h in (0,1,1.5,2,3)])
