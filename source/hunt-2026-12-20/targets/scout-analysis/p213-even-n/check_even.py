# sanity check (not a proof): n=4, random V satisfying (N)? here only: indefinite det => span of singular elements is everything
import random
import sympy as sp
from fractions import Fraction
import itertools
random.seed(1)
def det(M):
    return sp.Matrix(M).det()
import numpy as np
np.random.seed(0)
n=4
bad=0;cnt=0;semi=0
for trial in range(400):
    d=np.random.randint(2,6)
    kind=trial%3
    if kind==0:
        B=[np.random.randn(n,n) for _ in range(d)]
    elif kind==1:
        # perturbation of R I + skew
        B=[np.eye(n)]
        for _ in range(d-1):
            S=np.random.randn(n,n);S=S-S.T
            B.append(S)
        B=[b+0.3*np.random.randn()*np.outer(np.random.randn(n),np.random.randn(n)) for b in B]
    else:
        # block-structured with sparse integer entries
        B=[np.random.randint(-1,2,(n,n)).astype(float) for _ in range(d)]
    B=np.array(B)
    if np.linalg.matrix_rank(B.reshape(d,-1))<d: continue
    # sample signs
    X=np.random.randn(4000,d)
    D=np.linalg.det(np.tensordot(X,B,axes=(1,0)))
    pos=(D>1e-9).any();neg=(D<-1e-9).any()
    if not(pos and neg):
        semi+=1;continue
    # singular elements on segments between positive and negative samples
    P=X[D>1e-9][:300];N=X[D<-1e-9][:300]
    pts=[]
    for a in range(min(300,max(len(P),len(N)))):
        p=P[a%len(P)];q=N[np.random.randint(len(N))]
        lo,hi=0.0,1.0
        f=lambda t:np.linalg.det(np.tensordot((1-t)*p+t*q,B,axes=(0,0)))
        for _ in range(60):
            m=(lo+hi)/2
            if f(m)>0: lo=m
            else: hi=m
        v=(1-lo)*p+lo*q
        pts.append(v/np.linalg.norm(v))
    s=np.linalg.svd(np.array(pts),compute_uv=False)
    cnt+=1
    if s[-1]<1e-6: bad+=1;print('suspicious',trial,d,kind,s)
print('indefinite cases',cnt,'not spanning',bad,'semidefinite in samples',semi)
