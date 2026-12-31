#!/usr/bin/env python3
"""Max-plus closure for Table 7.2, second version (sixth audit): with the small transitions between N and its NEIGHBOURS
s_k (k ~ M_-), f_k (k ~ M_+), which cost only M^{-1/4} (A) and M^{-1/2} (B).  Compares
  (v2)  the table of version 2,
  (c)   the table with the author's corrections 47-53,
  (c+)  the same with my entry  M^{-1/2+c5}(k n_1)^{-1/2} + M^{-1+c5}  for omega op, s_k.
Exponents are exact rationals; losses M^{C c''} are not included. This checks the bookkeeping only."""
from fractions import Fraction as F
p=5
c3=F(1,100*p); c1=c3/20; b=c1/20; c=b/40; c5=c/100
one=F(1); h=F(1,2); q=F(1,4); cpp=c5/50
Mm=1-cpp; Mp=1+cpp; L6=2-2*c1
n=24
S=[b+(Mm-b)*i/F(n) for i in range(n+1)]; FF=[Mp+(L6-Mp)*i/F(n) for i in range(n+1)]
S=sorted(set(S+[1-b,1-b/2,1-3*b]))
B2=['U','V1','V2']+[('s',k) for k in S]+['L']+[('f',k) for k in FF]
isN=lambda B:B in('U','V1','V2')
def fr(B): return one if isN(B) else b if B=='L' else B[1]
def nb(s,d):
    """neighbours: N_i' and the last s-block / the first f-block"""
    if s=='V2' and d in(('s',Mm),('f',Mp)): return True
    if d=='V2' and s in(('s',Mm),('f',Mp)): return True
    return False
def opA(s,d):
    ks,kd=fr(s),fr(d)
    if s=='L' and d=='L': return -3*b
    if s=='L': return F(0) if kd<=b else -kd/2
    if d=='L': return -3*b+(F(0) if ks<=b else -ks/2)
    if nb(s,d): return -q
    if isN(s) and isN(d): return -q if s==d else -one
    if ks==kd: return -ks/4
    return -(ks+kd)/2
def opB(s,d):
    ks,kd=fr(s),fr(d)
    if s=='L' and d=='L': return b/2-3*b
    if s=='L': return b/2-(kd/2 if kd>b else 0)
    if d=='L':
        if isN(s): return -3*b-h
        return -3*b-(ks/2 if s[0]=='s' else ks/2-(ks-1)/2)
    if nb(s,d): return -h
    if isN(s) and isN(d): return -h if s==d else -one
    if isN(s) or isN(d):
        o=d if isN(s) else s
        if o[0]=='s': return -one
        return -h-o[1]/2+((o[1]-1)/2 if s==o else 0)
    if s[0]=='s' and d[0]=='s': return -ks/2 if ks==kd else -max(ks,kd)          # correction 48
    if s[0]=='f': return -ks/2+(ks-1)/2
    return -kd/2-ks/2
def fix(source,vert):
    x={B:source.get(B) for B in B2}
    while True:
        ch=False
        for d in B2:
            for s in B2:
                if x[s] is None: continue
                y=x[s]+vert(s,d)
                if x[d] is None or y>x[d]: x[d]=y; ch=True
        if not ch: return x
def hsA(s,d):
    ks,kd=fr(s),fr(d)
    if s=='L':
        v=b/2+(h if kd<=b else (1-kd)/2 if kd<=1 else (1-kd)/2); return v-(3*b if d=='L' else 0)
    if d=='L': return b/2+(1-ks)/2-3*b
    if nb(s,d): return None                                  # small transitions: only op(A) HS(source)
    if isN(s) and isN(d):
        if s==d=='U': return None
        return -h if 'V2' in(s,d) else F(0)
    if (s[0]=='f') or (d[0]=='f'):
        k=max(ks,kd); return -k/2+max(F(0),(1-k)/2)
    if s[0]=='s' and d[0]=='s':
        return h if ks==kd else h-max(ks,kd)                  # (h1): j^{-1/2} (M/j)^{1/2}
    return -h
def hsB(s,d):
    ks,kd=fr(s),fr(d)
    if s=='L':
        v=b/2+(F(0) if kd<=b else -kd/2); return v-(3*b if d=='L' else 0)
    if d=='L': return b/2-3*b+(-ks/2 if ks>b else F(0))+max(F(0),(ks-1)/2)
    if nb(s,d): return None
    if isN(s) and isN(d):
        if s==d: return None
        return -one if 'V2' in(s,d) else -h
    if s[0]=='f' or d[0]=='f':
        k=max(ks,kd); return -k+((k-1)/2 if s[0]=='f' else 0)
    if s[0]=='s' and d[0]=='s': return F(0) if ks==kd else min(ks,kd)/2-max(ks,kd)/2
    return -one
def hs_fix(src,x,yU):
    y={B:src.get(B) for B in B2}; y['U']=yU
    while True:
        ch=False
        for d in B2:
            if d=='U': continue
            for s in B2:
                if y[s] is None: continue
                v=y[s]+opA(s,d); w=hsA(s,d)
                if w is not None: v=min(v,x[s]+w)
                if y[d] is None or v>y[d]: y[d]=v; ch=True
        if not ch: return y
def rep(name,x,table,show=3):
    bad=[]; worst=None
    for B in B2:
        t=table(B)
        if t is None or x[B] is None: continue
        m=t-x[B]
        if m<0: bad.append((float(m),B,float(x[B]),float(t)))
        if worst is None or m<worst[0]: worst=(m,B)
    print(f'{name:34s} violations {len(bad):3d}; smallest reserve {float(worst[0]):+.2e} at {worst[1] if isinstance(worst[1],str) else (worst[1][0],float(worst[1][1]))}')
    for m,B,xx,t in sorted(bad)[:show]: print(f'      e.g. {B if isinstance(B,str) else (B[0],round(float(B[1]),6))}: closure {xx:.6f} > table {t:.6f}')
xi=fix({'U':F(0)},opA)
def t_xi(B):
    if B=='U': return F(0)
    if B in('V1','V2'): return -1+c5
    if B=='L': return -h+c5-2*b
    return -h+c5-B[1]/2 if B[0]=='s' else -(B[1]+1)/2+c5
rep('xi,zeta op',xi,t_xi)
om=fix({d:max(xi[s]+opB(s,d) for s in B2) for d in B2},opA)
def t_om(kind):
    def t(B):
        if B=='U': return -h
        if B in('V1','V2'): return -1+c5
        if B=='L': return -h+c5-3*b
        if B[0]=='s':
            if kind=='v2': return -h+c5-b
            e=-h+c5-(B[1]+b)/2
            return e if kind=='c' else max(e,-1+c5)
        return -h+2*c5-B[1]/2
    return t
for k in('v2','c','c+'): rep('omega op, table '+k,om,t_om(k))
# stability of the v2 table itself: start the iteration from the table entries
def stable(name,table,vert):
    bad=[]
    for d in B2:
        for s in B2:
            if table(s) is None or table(d) is None: continue
            v=table(s)+vert(s,d)-table(d)
            if v>0: bad.append((float(v),s,d))
    f=lambda B:B if isinstance(B,str) else (B[0],round(float(B[1]),6))
    print(f'{name:34s} table stable under G*A: {"yes" if not bad else "NO"}',[(round(v,4),f(s),f(d)) for v,s,d in sorted(bad,reverse=True)[:4]])
for k in('v2','c','c+'): stable('omega op, table '+k,t_om(k),opA)
yxi=hs_fix({},xi,1-c/2)
def t_yxi(B):
    if B=='V1': return c5
    if B=='V2': return -h+c5
    if B in('U','L'): return None
    return -B[1]/2+c5
rep('xi,zeta HS (corr. 49)',yxi,t_yxi)
src={}
for d in B2:
    if d=='U': continue
    L=[]
    for s in B2:
        o=[]; v=hsB(s,d)
        if v is not None: o.append(xi[s]+v)
        if yxi[s] is not None: o.append(yxi[s]+(opB(s,d) if not(isN(s) and isN(d) and s!=d) else -one))
        if o: L.append(min(o))
    src[d]=max(L)
yom=hs_fix(src,om,h-c/2)
def t_yom(kind):
    def t(B):
        if B=='V1': return -h+c5
        if B=='V2': return -1+3*c5
        if B=='L': return -h+2*c5-F(5,2)*b
        if B=='U': return None
        if B[0]=='s': return -h+2*c5 if kind=='v2' else 2*c5+min(-h,-B[1])
        return -(1+B[1])/2+c5
    return t
for k in('v2','c'): rep('omega HS, table '+k,yom,t_yom(k))
def stableHS(name,table):
    bad=[]
    for d in B2:
        if table(d) is None: continue
        for s in B2:
            if s=='U' or table(s) is None: continue
            v=table(s)+opA(s,d); w=hsA(s,d)
            if w is not None: v=min(v,om[s]+w)
            if v>table(d): bad.append((float(v-table(d)),s,d))
    f=lambda B:B if isinstance(B,str) else (B[0],round(float(B[1]),6))
    print(f'{name:34s} table stable: {"yes" if not bad else "NO"}',[(round(v,4),f(s),f(d)) for v,s,d in sorted(bad,reverse=True)[:4]])
for k in('v2','c'): stableHS('omega HS, table '+k,t_yom(k))
