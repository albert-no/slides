# Figure helpers for lecture03 (P3). Generates inline SVG + KaTeX overlay spans.
BLUE="#003876"; MID="#6b8fbf"; PALE="#dbe5f0"; PALER="#eef2f7"; GREY="#8a97a5"; DARK="#5a6673"

def fig(W,H,inner,labels,maxw,extra=""):
    out=[f'<div class="l3-fig" style="max-width:{maxw}px{extra}">',
         f'<svg viewBox="0 0 {W} {H}" aria-hidden="true">{inner}</svg>']
    for x,y,t,cls in labels:
        out.append(f'<span class="fl {cls}" style="left:{100*x/W:.2f}%;top:{100*y/H:.2f}%">{t}</span>')
    out.append('</div>')
    return "\n".join(out)

def rect(x0,y0,x1,y1,fill,stroke=BLUE,sw=2):
    return f'<rect x="{x0:.2f}" y="{y0}" width="{x1-x0:.2f}" height="{y1-y0}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def line(x0,y0,x1,y1,stroke=GREY,sw=2,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x0:.2f}" y1="{y0:.2f}" x2="{x1:.2f}" y2="{y1:.2f}" stroke="{stroke}" stroke-width="{sw}"{d}/>'

# ---------- nested intervals for ABA (S12-S14) ----------
def nested(upto):
    W,H=1100,370; X0,X1=50,1050
    rows=[(20,[("A",50,800,r"$q(A)=3/4$"),("B",800,1050,r"$q(B)=1/4$")],0,["$0$","$3/4$","$1$"],[50,800,1050]),
          (150,[("A",50,800,r"$q(A\mid A)=3/4$"),("B",800,1050,r"$q(B\mid A)=1/4$")],1,["$0$","$9/16$","$3/4$"],[50,800,1050]),
          (280,[("A",50,550,r"$q(A\mid AB)=1/2$"),("B",550,1050,r"$q(B\mid AB)=1/2$")],0,["$9/16$","$21/32$","$3/4$"],[50,550,1050])]
    inner=[];labels=[]
    for i,(y,segs,sel,ends,ex) in enumerate(rows[:upto]):
        for j,(s,a,b,lab) in enumerate(segs):
            chosen=(j==sel)
            inner.append(rect(a,y,b,y+50,BLUE if chosen else PALER))
            labels.append(((a+b)/2,y+25,lab,"fl-white" if chosen else "fl-grey"))
        for t,x in zip(ends,ex):
            labels.append((x,y+72,t,"fl-sub"))
        if i+1<upto:
            a,b=segs[sel][1],segs[sel][2]
            yt=y+92+18; yb=rows[i+1][0]-6
            inner.append(f'<polygon points="{a},{yt} {b},{yt} {X1},{yb} {X0},{yb}" fill="{PALE}" opacity="1"/>')
    return fig(W,H,"".join(inner),labels,1000)

# ---------- probability tree (S05) ----------
def tree():
    W,H=640,360
    P={"r":(45,180),"A":(290,100),"B":(290,290),"AA":(560,40),"AB":(560,170)}
    inner=[line(*P["r"],*P["A"],BLUE,3),line(*P["r"],*P["B"],GREY,2),
           line(*P["A"],*P["AA"],GREY,2),line(*P["A"],*P["AB"],BLUE,3)]
    for k,(x,y) in P.items():
        inner.append(f'<circle cx="{x}" cy="{y}" r="32" fill="{BLUE if k in ("r","A","AB") else PALER}" stroke="{BLUE}" stroke-width="2"/>')
    labels=[(45,180,r"$\varnothing$","fl-white"),(290,100,"$A$","fl-white"),(290,290,"$B$","fl-grey"),
            (560,40,"$AA$","fl-grey fl-sub"),(560,170,"$AB$","fl-white fl-sub"),
            (150,118,r"$3/4$","fl-blue"),(150,262,r"$1/4$","fl-grey"),
            (420,45,r"$3/4$","fl-grey"),(420,160,r"$1/4$","fl-blue"),
            (520,235,r"$q(AB)=3/16$","fl-blue")]
    return fig(W,H,"".join(inner),labels,600)

# ---------- surprisal bar (S07) ----------
def surpbar():
    W,H=1000,190; y0,y1=70,125
    segs=[(40,260,r"$-\log q(x_1)$"),(260,590,r"$-\log q(x_2\mid x_1)$"),(590,680,r"$\cdots$"),(680,960,r"$-\log q(x_n\mid x_{\lt n})$")]
    inner=[]; labels=[]
    fills=[BLUE,MID,PALER,BLUE]
    for (a,b,t),f in zip(segs,fills):
        inner.append(rect(a,y0,b,y1,f,"#ffffff",3))
        labels.append(((a+b)/2,y1+32,t,"fl-sub"))
    inner.append(line(40,40,960,40,BLUE,2)); inner.append(line(40,30,40,50,BLUE,2)); inner.append(line(960,30,960,50,BLUE,2))
    labels.append((500,18,r"total $-\log q(x^n)$ bits","fl-blue"))
    return fig(W,H,"".join(inner),labels,980)

# ---------- interval split (S08) and update (S09) ----------
def split(mode):
    W,H=1000,215; y0,y1=60,120; xs=[60,500,764,940]
    inner=[];labels=[]
    names=["$a_1$","$a_2$","$a_3$"]
    for i in range(3):
        chosen=(mode=="upd" and i==1)
        inner.append(rect(xs[i],y0,xs[i+1],y1,BLUE if chosen else PALER))
        labels.append(((xs[i]+xs[i+1])/2,90,names[i],"fl-white" if chosen else "fl-grey"))
    for x in xs: inner.append(line(x,y0-14,x,y1+14,BLUE,2))
    if mode in ("off","left"):  # S09a / S09b: build the update one endpoint at a time
        inner[1]=rect(xs[1],y0,xs[2],y1,BLUE)
        labels[1]=((xs[1]+xs[2])/2,90,names[1],"fl-white")
        labels += [(60,30,"$L$","fl-blue"),(940,30,"$U$","fl-blue"),(280,150,r"$F(a_2)=q_1$","fl-sub")]
        if mode=="left": labels.append((500,30,r"$L'=L+wF(a_2)$","fl-blue"))
        return fig(W,H,"".join(inner),labels,980)
    if mode=="alloc":
        labels += [(60,30,"$L$","fl-blue"),(940,30,"$U$","fl-blue"),
                   (280,150,r"$w\,q_1$","fl-sub"),(632,150,r"$w\,q_2$","fl-sub"),(852,150,r"$w\,q_3$","fl-sub"),
                   (500,196,r"$w=U-L$, $\;q_j=q(a_j\mid x_{\lt t})$","fl-sub")]
    else:
        labels += [(60,30,"$L$","fl-blue"),(940,30,"$U$","fl-blue"),
                   (500,30,r"$L'=L+wF(a_2)$","fl-blue"),(764,150,r"$U'=L'+w\,q_2$","fl-blue"),
                   (280,150,r"$F(a_2)=q_1$","fl-sub")]
    return fig(W,H,"".join(inner),labels,980)

# ---------- shrinking widths (S10) ----------
def widths():
    W,H=1000,200
    rows=[(20,40,960,r"$w_0=1$"),(85,240,700,r"$w_1=q(x_1)$"),(150,420,560,r"$w_2=w_1\,q(x_2\mid x_1)$")]
    inner=[];labels=[]
    for i,(y,a,b,t) in enumerate(rows):
        inner.append(rect(a,y,b,y+40,[PALER,MID,BLUE][i]))
        if i==2: labels.append((b+18,y+20,t,"fl-l"))
        elif i==1: labels.append((b+18,y+20,t,"fl-l"))
        else: labels.append(((a+b)/2,y+20,t,"fl-grey"))
    return fig(W,H,"".join(inner),labels,900)

# ---------- dyadic tree (S17) ----------
def dyadic():
    W,H=1000,280; X0,X1=50,950; Wd=X1-X0
    inner=[];labels=[]
    for r,(y,k) in enumerate([(20,1),(100,2),(180,3)]):
        n=2**k
        for j in range(n):
            a=X0+Wd*j/n; b=X0+Wd*(j+1)/n
            code=format(j,f"0{k}b")
            hi = code=="10"
            sub = (k==3 and code.startswith("10"))
            fill = BLUE if hi else (PALE if sub else PALER)
            inner.append(rect(a,y,b,y+50,fill))
            labels.append(((a+b)/2,y+25,code,("fl-white" if hi else "fl-grey")+(" fl-sub" if k==3 else "")))
    for x,t in [(X0,"$0$"),(X0+Wd/2,r"$1/2$"),(X0+Wd*3/4,r"$3/4$"),(X1,"$1$")]:
        inner.append(line(x,232,x,244,DARK,2))
        labels.append((x,262,t,"fl-sub"))
    return fig(W,H,"".join(inner),labels,900)

# ---------- 10011 inside ABA interval (S18) ----------
def cell5():
    W,H=1100,210; X0=50; s=125  # 1/32 -> 125 px, from 16/32
    X=lambda k: X0+s*(k-16)
    inner=[rect(X(16),70,X(24),125,"#ffffff",GREY,1),
           rect(X(18),70,X(21),125,PALE), rect(X(19),70,X(20),125,BLUE)]
    labels=[]
    for k in range(16,25):
        inner.append(line(X(k),125,X(k),140,DARK,2))
        labels.append((X(k),165,f"${k}/32$","fl-sub"))
    inner.append(line(X(18),45,X(21),45,BLUE,2)); inner.append(line(X(18),37,X(18),53,BLUE,2)); inner.append(line(X(21),37,X(21),53,BLUE,2))
    labels += [((X(18)+X(21))/2,20,r"ABA interval $[18/32,21/32)$","fl-blue"),
               ((X(19)+X(20))/2,97,"$10011$","fl-white fl-sub")]
    return fig(W,H,"".join(inner),labels,1000)

# ---------- grid fits (S19) ----------
def gridfit():
    W,H=1100,240; X=lambda v: 50+3200*(v-0.25)
    inner=[rect(X(0.3),70,X(0.5),120,PALE), rect(X(5/16),130,X(6/16),170,BLUE)]
    labels=[(X(0.3),40,r"$L=0.3$","fl-blue"),(X(0.5),40,r"$U=0.5$","fl-blue"),
            ((X(5/16)+X(6/16))/2,150,"cell","fl-white fl-sub")]
    for k in range(4,10):
        inner.append(line(X(k/16),60,X(k/16),185,DARK,2,"6 5"))
        labels.append((X(k/16),212,f"${k}/16$","fl-sub"))
    inner.append(line(X(0.3),55,X(0.3),125,BLUE,3)); inner.append(line(X(0.5),55,X(0.5),125,BLUE,3))
    return fig(W,H,"".join(inner),labels,1000)

# ---------- generic proof grid (S21) ----------
def proofgrid():
    W,H=1000,230; g=200; base=60
    L=base+0.55*g; U=L+2.6*g
    inner=[rect(L,80,U,130,PALE), rect(base+g,140,base+2*g,180,BLUE)]
    for i in range(0,5):
        inner.append(line(base+g*i,70,base+g*i,190,DARK,2,"6 5"))
    for x in (L,L+g,L+2*g,U):
        inner.append(line(x,62,x,132,BLUE,3 if x in (L,U) else 2, None if x in (L,U) else "3 3"))
    labels=[(L,38,"$L$","fl-blue"),(L+g,38,r"$L+\delta$","fl-blue"),(L+2*g,38,r"$L+2\delta$","fl-blue"),(U,38,"$U$","fl-blue"),
            (base+g,212,r"$k\delta$",""),(base+2*g,212,r"$(k+1)\delta$",""),(base,212,r"$(k-1)\delta$","fl-grey fl-sub"),
            (base+3*g,212,r"$(k+2)\delta$","fl-grey fl-sub"),(base+4*g,212,r"$(k+3)\delta$","fl-grey fl-sub")]
    return fig(W,H,"".join(inner),labels,900)

# ---------- n=3 partition (S23) ----------
def partition(bracket=True):
    from fractions import Fraction as Fr
    W,H=1100,140; X0=50
    seq=[("AAA",Fr(27,64)),("AAB",Fr(9,64)),("ABA",Fr(3,32)),("ABB",Fr(3,32)),("BAA",Fr(1,16)),("BAB",Fr(1,16)),("BBA",Fr(1,16)),("BBB",Fr(1,16))]
    inner=[];labels=[];c=Fr(0)
    for s,w in seq:
        a=X0+1000*float(c); b=X0+1000*float(c+w); c+=w
        inner.append(rect(a,55,b,110,BLUE if s=="ABA" else PALER))
        labels.append(((a+b)/2,82.5,s,"fl-white fl-sub" if s=="ABA" else "fl-grey fl-sub"))
    if bracket:  # S23b: the n=1 interval of A contains ABA's interval
        inner.append(line(X0,40,X0+750,40,BLUE,2)); inner.append(line(X0,32,X0,48,BLUE,2)); inner.append(line(X0+750,32,X0+750,48,BLUE,2))
        labels.append((X0+375,17,r"interval of $A$ alone ($n=1$): $[0,3/4)$","fl-blue fl-sub"))
    return fig(W,H,"".join(inner),labels,1060)

# ---------- c1: both 5-bit cells (S22c): rule's 10010 and hand-picked 10011 ----------
def cell5both():
    W,H=1100,210; X0=50; s=125
    X=lambda k: X0+s*(k-16)
    inner=[rect(X(16),70,X(24),125,"#ffffff",GREY,1),
           rect(X(18),70,X(21),125,PALE), rect(X(18),70,X(19),125,BLUE), rect(X(19),70,X(20),125,MID)]
    labels=[]
    for k in range(16,25):
        inner.append(line(X(k),125,X(k),140,DARK,2))
        labels.append((X(k),165,f"${k}/32$","fl-sub"))
    inner.append(line(X(18),45,X(21),45,BLUE,2)); inner.append(line(X(18),37,X(18),53,BLUE,2)); inner.append(line(X(21),37,X(21),53,BLUE,2))
    labels += [((X(18)+X(21))/2,20,r"ABA interval $[18/32,21/32)$","fl-blue"),
               ((X(18)+X(19))/2,97,"$10010$","fl-white fl-sub"),((X(19)+X(20))/2,97,"$10011$","fl-white fl-sub")]
    return fig(W,H,"".join(inner),labels,1000)

# ---------- c1: decoding one step at a time (S15a-c); z = 19/32, toy predictor ----------
def decstep(k):
    from fractions import Fraction as Fr
    z=Fr(19,32)
    steps={1:(Fr(0),Fr(1),Fr(3,4),["$0$","$3/4$","$1$"]),
           2:(Fr(0),Fr(3,4),Fr(9,16),["$0$","$9/16$","$3/4$"]),
           3:(Fr(9,16),Fr(3,4),Fr(21,32),["$9/16$","$21/32$","$3/4$"])}
    L,U,M,ends=steps[k]
    W,H=1100,190; X0,X1=50,1050
    X=lambda v: X0+(X1-X0)*float((v-L)/(U-L))
    zin_A = z<M
    inner=[rect(X(L),70,X(M),125,BLUE if zin_A else PALER), rect(X(M),70,X(U),125,PALER if zin_A else BLUE),
           line(X(z),48,X(z),140,DARK,4)]
    labels=[((X(L)+X(M))/2,97,"$A$","fl-white" if zin_A else "fl-grey"),
            ((X(M)+X(U))/2,97,"$B$","fl-grey" if zin_A else "fl-white"),
            (X(z),26,r"$z=19/32$","")]
    for t,x in zip(ends,[X(L),X(M),X(U)]):
        labels.append((x,165,t,"fl-sub"))
    return fig(W,H,"".join(inner),labels,1000)

# ---------- c1: a cell inside vs a cell sticking out (S17b), schematic ----------
def cellfit():
    W,H=1100,200; L,U=250,850
    inner=[rect(60,70,1040,125,"#ffffff",GREY,1), rect(L,70,U,125,PALE),
           rect(380,70,530,125,BLUE), rect(770,70,920,125,MID),
           line(L,55,L,140,DARK,3), line(U,55,U,140,DARK,3)]
    labels=[(L,165,"$L$",""),(U,165,"$U$",""),(455,35,"inside","fl-blue"),(845,35,"sticks out","fl-sub"),
            (455,97,"cell","fl-white fl-sub"),(845,97,"cell","fl-white fl-sub")]
    return fig(W,H,"".join(inner),labels,1000)
