# Exact/numeric checks for every number shown in lecture01-entropy-loss (P1).
from fractions import Fraction as F
from math import log2, log, exp, sqrt, isclose
def H(p): return -sum(float(x)*log2(x) for x in p if x>0)
def CE(p,q):
    s=0
    for a,b in zip(p,q):
        if a>0:
            if b==0: return float('inf')
            s+= -float(a)*log2(b)
    return s
def D(p,q): return CE(p,q)-H(p)
out=[]
def chk(name,val,exp_,tol=5e-7):
    ok=isclose(val,exp_,abs_tol=tol) if exp_!=float('inf') else val==exp_
    out.append(ok); print(f"{'OK ' if ok else 'BAD'} {name}: {val!r} (expected {exp_})")
# S03 toy next-token predictor q=(1/2,1/4,1/8,1/8)
for pr,b in [(F(1,2),1),(F(1,4),2),(F(1,8),3)]: chk(f"S03 -log2 {pr}", -log2(pr), b)
# S05 surprisal
chk("S05 s(1)",-log2(1),0); chk("S05 s(1/2)",-log2(F(1,2)),1); chk("S05 s(1/4)=s(1/2)+s(1/2)",-log2(F(1,4)),2)
# S06 entropy of (1/2,1/4,1/8,1/8)
p4=[F(1,2),F(1,4),F(1,8),F(1,8)]; chk("S06 H",H(p4),1.75)
# S07 H_b(1/4) = 2 - (3/4)log2 3
hb=H([F(3,4),F(1,4)]); chk("S07 Hb(1/4)",hb,2-0.75*log2(3)); chk("S07 Hb(1/4) 6dp",round(hb,6),0.811278)
chk("S07 term A (3/4)log2(4/3)",0.75*log2(4/3),0.311278,5e-7); chk("S07 term B",0.25*2,0.5)
# S08 endpoints
chk("S08 Hb(1/2)",H([F(1,2),F(1,2)]),1)
# S10 independence: fair coin x biased coin
joint=[F(1,2)*a for a in (F(3,4),F(1,4))]*2
chk("S10 H(X,Y)",H(joint),1+hb); chk("S10 1.811 rounding",round(1+hb,3),1.811)
# S12-S18 p=(3/4,1/4), q=(1/2,1/2)
p=[F(3,4),F(1,4)]; q=[F(1,2),F(1,2)]
chk("S17 CE",CE(p,q),1); chk("S17 D",D(p,q),0.188722,5e-7); chk("S17 H+D=CE",hb+D(p,q),1)
chk("S14 D(q||p)",D(q,p),0.207519,5e-7)
chk("S14 D(q||p) closed form 1-(1/2)log2 3",D(q,p),1-0.5*log2(3),1e-12)
chk("S18 term A (3/4)log2(3/2)",0.75*log2(1.5),0.438722,5e-7); chk("S18 term B (1/4)log2(1/2)",0.25*log2(0.5),-0.25)
chk("S18 sum", 0.75*log2(1.5)+0.25*log2(0.5), D(p,q)); chk("S18 log2(3/2)",log2(1.5),0.584963,5e-7)
# S15 missed support
chk("S15 CE inf",CE([F(1,2),F(1,4),F(1,4)],[F(1,2),F(1,2),0]),float('inf'))
chk("S15 extra q-mass fine: CE p=(1,0) q=(1/2,1/2)",CE([1,0],q),1)
# S19 Jensen picture: Y in {1/2,2} equally likely
chk("S19 E[-log2 Y]",0.5*(-log2(0.5))+0.5*(-log2(2)),0); chk("S19 -log2 E[Y]",-log2(1.25),-0.321928,5e-7)
# S23 uniform max: m=4
chk("S23 D(p||u)",D(p4,[F(1,4)]*4),0.25); chk("S23 log2 4 - H",2-H(p4),0.25)
# S25 empirical loss with q=p=(3/4,1/4)
L=lambda s: sum(-log2(F(3,4)) if c=='A' else 2 for c in s)/len(s)
chk("S25 AAAA",L("AAAA"),-log2(0.75)); chk("S25 AAAA 3dp",round(L("AAAA"),3),0.415)
chk("S25 ABBA",L("ABBA"),(2*-log2(0.75)+4)/4); chk("S25 ABBA 3dp",round(L("ABBA"),3),1.208)
chk("S25 AAAB = H",L("AAAB"),hb)
# S26/S27 token strip q=1/4,1/8,1/2
qs=[F(1,4),F(1,8),F(1,2)]; h=sum(-log2(x) for x in qs)/3
chk("S26 avg loss",h,2); chk("S27 PPL",2**h,4); chk("S27 PPL geometric", float(1/(qs[0]*qs[1]*qs[2]))**(1/3),4)
chk("S27 arithmetic mean of per-token PPLs",sum(float(1/x) for x in qs)/3,14/3)
# S28 nats
chk("S28 2 bits in nats",2*log(2),1.386294,5e-7); chk("S28 exp(nats)",exp(2*log(2)),4)
# S33
chk("S33 PPL(1.5)",2**1.5,sqrt(8)); chk("S33 sqrt8 2dp",round(sqrt(8),2),2.83); chk("S33 ratio",4/sqrt(8),sqrt(2))
chk("S33 ratio 2dp",round(sqrt(2),2),1.41)
print("ALL OK" if all(out) else "FAILURES")
