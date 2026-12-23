# Independent test of the lemma on pair creation: for every configuration (x; y1,y2,y3) decide whether F = 2Q - S^2 is gamma*P^2,
# with the quadratic character at random points of a prime field; then test the sign and the roots at integer points.
import random, sys
from itertools import combinations_with_replacement
from math import isqrt
random.seed(151)
p=2**61-1
def values(J,M0,u,t,mod=None):
    M=[M0]; out={('M',0):M0}
    for r in range(1,J+1):
        m=M[-1]; U=u[r-1]; T=t[r-1]
        a=m+U*U-T*T; b=m-T*T-2*U*T; g=m-T*T-U*T; n=m+U*U
        if mod: a%=mod;b%=mod;g%=mod;n%=mod
        M.append(n); out[('M',r)]=n; out[('a',r)]=a; out[('b',r)]=b; out[('g',r)]=g
    return out
NP=44
for J in (1,2,3,4):
    pts=[values(J,random.randrange(p),[random.randrange(p) for _ in range(J)],[random.randrange(p) for _ in range(J)],p) for _ in range(NP)]
    zp=[values(J,random.randrange(10**18),[random.randrange(1,10**9) for _ in range(J)],[random.randrange(1,10**9) for _ in range(J)]) for _ in range(6)]
    lab=list(pts[0]); S=[(l,s) for l in lab for s in (1,-1)]
    ncfg=0; typ={'I':0,'II':0}; bad=0; eq=0; gam={}
    for x in S:
        rest=[y for y in S if y!=x]
        for ys in combinations_with_replacement(rest,3):
            ncfg+=1
            c0=None; const=True
            for P in pts:
                vx=x[1]*P[x[0]]; v=[y[1]*P[y[0]] for y in ys]
                s=(sum(v)-vx)%p; q=(sum(w*w for w in v)-vx*vx)%p
                F=(2*q-s*s)%p
                if F==0: continue
                c=1 if pow(F,(p-1)//2,p)==1 else -1
                if c0 is None: c0=c
                elif c!=c0: const=False; break
            if not const: continue
            # F = gamma P^2 (or F = 0): look at integer points
            sg=set(); roots_ok=True; sq=True
            for P in zp:
                vx=x[1]*P[x[0]]; v=[y[1]*P[y[0]] for y in ys]
                s=sum(v)-vx; q=sum(w*w for w in v)-vx*vx; F=2*q-s*s
                sg.add((F>0)-(F<0))
                if F>=0:
                    h=isqrt(F)
                    if h*h!=F: sq=False
                    else:
                        th=ys[0][1]
                        L=[th*z for z in P.values()]
                        if (s+h)%2 or (s+h)//2 not in L or (s-h)//2 not in L: roots_ok=False
            if sg<= {0,1}:
                typ['I']+=1
                same=len({x[1]}|{y[1] for y in ys})==1
                eq+=same
                if not (same and sq and roots_ok): bad+=1; print('BAD',x,ys,sg,sq,roots_ok)
            else:
                typ['II']+=1
                if sg!={-1}: bad+=1; print('sign changes',x,ys,sg)
    print(f'J={J}: configurations {ncfg}, type I {typ["I"]} (all signs equal: {eq}), type II {typ["II"]}, violations {bad}',flush=True)
