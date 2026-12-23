#!/usr/bin/env python3
"""Audit of the two remarks without a number that were added to the paper after the first version of the audit.
(1) End of Section 7: X = {+-1,+-r}, Y = {+-m}, m = (r^2-3)/2, N = m+2, r odd: (C1) and (C2) for r >= 7 (exact, brute force); r = 3, 5 for comparison.
(2) End of Section 4: c = 1/(2cd) - 1/(2ad) + 1/(2ab) = Omega/(4abcd) and Omega = 2(ab-bc+cd): symbolic."""
from itertools import product
import sympy as sp
def config(r):
    X=[1,-1,r,-r]; m=(r*r-3)//2; N=m+2; Xs=set(X); Y={m,-m}; bad1=0; tup=[]; bad2=0
    # (C1): five of the six numbers in X. By the symmetry of the two sides: n1..n5 in X, n free.
    for a in product(X,repeat=5):
        n=a[0]-a[1]+a[2]-a[3]+a[4]; q=a[0]**2-a[1]**2+a[2]**2-a[3]**2+a[4]**2
        if n*n==q:
            if n not in Xs or sorted(map(abs,(a[0],a[2],a[4])))!=sorted(map(abs,(a[1],a[3],n))): bad1+=1
    # (C2): ends at N, exactly one entry in Y, four in X
    for i in range(5):
        for y in Y:
            for a in product(X,repeat=4):
                t=list(a[:i])+[y]+list(a[i:])
                if t[0]-t[1]+t[2]-t[3]+t[4]==N and sum(s*x*x for s,x in zip((1,-1,1,-1,1),t))==N*N: tup.append(tuple(t))
    want=sorted((p[0],-1,p[1],-1,p[2]) for p in __import__('itertools').permutations((m,r,-r)))
    return m,N,bad1,sorted(tup)==want,len(tup),len(Xs|Y)==6 and N not in Xs|Y
good=[r for r in range(7,402,2) if (lambda c:c[2]==0 and c[3] and c[5])(config(r))]
print("(C1), (C2) and disjointness hold for all odd r from 7 to 401:",good==list(range(7,402,2)))
for r in (3,5,7,9,11):
    m,N,b,ok,l,dis=config(r); print("r=%d m=%d N=%d: (C1) violations %d; (C2) six tuples as stated: %s (%d found); X, Y, N disjoint: %s"%(r,m,N,b,ok,l,dis))
a,b,c,d,n=sp.symbols('a b c d n')
n1=n-a; n2=n1-b; n5=n-d; n4=n5-c; n3=n-n1+n2+n4-n5
Om=sp.expand(n**2-n1**2+n2**2-n3**2+n4**2-n5**2)
print("Omega = 2(ab-bc+cd):",sp.expand(Om-2*(a*b-b*c+c*d))==0,"; c = Omega/(4abcd):",sp.simplify(1/(2*c*d)-1/(2*a*d)+1/(2*a*b)-Om/(4*a*b*c*d))==0)
J1=n1-n2+n3; J2=n2-n3+n4; J3=n3-n4+n5
print("the three denominators:",sp.expand(2*(n-J1)*(n-n5)-2*c*d)==0,sp.expand(2*(n-n1)*(n-n5)-2*a*d)==0,sp.expand(2*(n-n1)*(n-J3)-2*a*b)==0)
