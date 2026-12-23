# Illustration (floating point, Monte Carlo; not used in the proofs).
# (1) Lemma 1 of CONSTRUCTOR2.md: E sum* |det(|psi_j(y_k)|^2)| 1_B(E_1..E_m) <= m! rho^m |B|   (the note proves m^m; m! is the bound of Aizenman-Warzel).
# (2) P( min over distinct eigenvalues |E1+E2-E3-E4| <= eta ) for small boxes.
import os
os.environ['OMP_NUM_THREADS']='1'; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, itertools, math
rng=np.random.default_rng(12345)
def ham(shape,eps,V):
    n=int(np.prod(shape)); H=np.diag(V.reshape(n)).astype(float)
    idx=np.arange(n).reshape(shape)
    for ax in range(len(shape)):
        a=np.take(idx,range(shape[ax]-1),axis=ax).ravel(); b=np.take(idx,range(1,shape[ax]),axis=ax).ravel()
        H[a,b]+=eps; H[b,a]+=eps
    return H
def test1(shape,eps,Y,B,volB,ntr):
    n=int(np.prod(shape)); m=len(Y); rho=0.5; s=0.0; s2=0.0
    tup=np.array(list(itertools.permutations(range(n),m)))
    for _ in range(ntr):
        V=rng.uniform(-1,1,size=shape); E,U=np.linalg.eigh(ham(shape,eps,V))
        P=U**2
        M=P[np.array(Y)][:,tup]           # k, tuple, j
        M=np.transpose(M,(1,2,0)); dets=np.abs(np.linalg.det(M))
        val=float(np.sum(dets*B(E[tup]))); s+=val; s2+=val*val
    mean=s/ntr; err=math.sqrt(max(s2/ntr-mean**2,0)/ntr)
    print('shape',shape,'eps',eps,'Y',Y,': E sum*|det|1_B / (rho^m |B|) = %.3f +- %.3f   (m! = %d, m^m = %d)'%(mean/(rho**m*volB),err/(rho**m*volB),math.factorial(m),m**m))
# m=2, B = {E1 in [-1,1], |E1-E2-0.3|<0.05}
B2=lambda E:(np.abs(E[:,0])<=1)&(np.abs(E[:,0]-E[:,1]-0.3)<0.05)
test1((5,),0.7,[0,1],B2,2*0.1,20000)
test1((5,),0.7,[1,3],B2,2*0.1,20000)
test1((3,3),0.4,[4,5],B2,2*0.1,10000)
# m=3, B = {E1,E2 in [-1,1], |E1+E2-2E3|<0.1}
B3=lambda E:(np.abs(E[:,0])<=1)&(np.abs(E[:,1])<=1)&(np.abs(E[:,0]+E[:,1]-2*E[:,2])<0.1)
test1((6,),0.5,[1,2,3],B3,4*0.1,6000)
# (2)
def test2(shape,eps,etas,ntr):
    n=int(np.prod(shape)); cnt=np.zeros(len(etas))
    quad=[(a,b,c,d) for a,b in itertools.combinations(range(n),2) for c,d in itertools.combinations(range(n),2) if a<c and len({a,b,c,d})==4]
    q=np.array(quad)
    for _ in range(ntr):
        E=np.linalg.eigvalsh(ham(shape,eps,rng.uniform(-1,1,size=shape)))
        mn=np.min(np.abs(E[q[:,0]]+E[q[:,1]]-E[q[:,2]]-E[q[:,3]])); cnt+=(mn<=etas)
    print('shape',shape,'eps',eps,'P(min|E1+E2-E3-E4|<=eta):',' '.join('eta=%.0e: %.4f (ratio to eta %.1f);'%(e,c/ntr,c/ntr/e) for e,c in zip(etas,cnt)))
etas=np.array([1e-1,3e-2,1e-2,3e-3,1e-3])
test2((5,),0.7,etas,40000)
test2((8,),0.7,etas,20000)
test2((2,3),0.7,etas,40000)
