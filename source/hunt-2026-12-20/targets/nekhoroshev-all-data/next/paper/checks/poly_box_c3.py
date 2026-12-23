# (C1), (C2), (C3) and the size estimates at random points of the box in the proposition on chains of polynomial size (exact integers).
import random, sys
from itertools import combinations_with_replacement
from math import isqrt
from fractions import Fraction as Fr
random.seed(2026)
def csqrt(m):
    s=isqrt(m); return s if s*s==m else s+1
def point(J,R):
    L=10**66*J**38*(R*R+J); us=10*J*L; Ms=(R*us)**2
    M0=Ms+random.randrange(L); u=[us+random.randrange(L) for _ in range(J)]
    t=[csqrt(Ms+(r-1)*us*us)+random.randrange(L) for r in range(1,J+1)]
    return Ms,M0,u,t
def chain(M0,u,t):
    M=[M0]; a=[];b=[];g=[]
    for U,T in zip(u,t):
        m=M[-1]; M.append(m+U*U); a.append(m+U*U-T*T); b.append(m-T*T-2*U*T); g.append(m-T*T-U*T)
    return M,a,b,g
for J,R,n in ((1,3,40),(1,10,40),(2,3,12),(2,7,12),(3,3,4),(3,20,4),(4,3,1)):
    viol=0; rel=0
    for _ in range(n):
        Ms,M0,u,t=point(J,R); M,a,b,g=chain(M0,u,t)
        Th=1+Fr(J,R*R)
        assert Ms<=M0 and 100*M0<=101*Ms
        for j in range(J+1): assert M[j]*R*R>=Ms*(R*R+j)
        for v in a+b+g: assert v*v*R*R<=9*Th*Ms*Ms
        for v in M+a+b+g: assert abs(v)*10<=12*Th*Ms
        lam=M+a+b+g
        assert len(set(lam+[-v for v in lam]))==8*J+2 and 0 not in lam
        for sym in (0,1):
            Ls=lam+[-v for v in lam] if sym else lam
            st=set(Ls)
            pairs=[(x+y,x*x+y*y,x,y) for x,y in combinations_with_replacement(Ls,2)]
            tri=[(x+y+z,x*x+y*y+z*z,(x,y,z)) for x,y,z in combinations_with_replacement(Ls,3)]
            ch=set()
            for th in ((1,-1) if sym else (1,)):
                for r in range(J):
                    A=tuple(sorted((th*M[r+1],th*g[r],th*g[r]))); B=tuple(sorted((th*M[r],th*a[r],th*b[r])))
                    ch.add((A,B)); ch.add((B,A))
            # (C1),(C2)
            for s3,q3,T in tri:
                for s2,q2,x,y in pairs:
                    z=s3-s2
                    if z*z==q3-q2:
                        if z not in st: viol+=1; continue
                        A=tuple(sorted(T)); B=tuple(sorted((x,y,z)))
                        if A!=B:
                            if (A,B) in ch: rel+=1
                            else: viol+=1
            # (C3)
            for s3,q3,T in tri:
                for x in Ls:
                    if x in T: continue
                    s=s3-x; q=q3-x*x; F=2*q-s*s
                    if F<0: continue
                    h=isqrt(F)
                    if h*h==F and ((s+h)//2 not in st or (s-h)//2 not in st): viol+=1
    print(f'J={J} R={R} points={n}: sizes ok, chain relations found {rel}, violations of (C1),(C2),(C3): {viol}',flush=True)
