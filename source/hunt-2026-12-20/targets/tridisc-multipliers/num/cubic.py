"""cubic coefficients of the extremal F for uniform c: three orders = positions, reversed positions, heights. Numerics only."""
import numpy as np, sys, itertools
from dr import *
def cubic(N,m,orders,iters=4000,tol=1e-3):
    SE=masks(N,m,orders); c=np.ones(N)/np.sqrt(N)
    up,lo,z,y,b=solve(N,m,orders,c,iters=iters,tol=tol,SE=SE)
    # recover the dual function
    S,E=SE; gamma=0.5
    a=np.abs(z); x=z*np.maximum(0,1-gamma/np.maximum(a,1e-300))
    D=(z-x)/gamma; F=sf.fftn(D)/S.size; F[~S]=0; D2=sf.ifftn(F*S.size); nn=np.abs(D2).max(); F=F/nn
    return up,lo,F,D2/nn
def coef(F,N,beta):
    return F[tuple(int(b) for b in beta[:N-1])]
if __name__=='__main__':
    N=int(sys.argv[1]); m=int(sys.argv[2]); reps=int(sys.argv[3]); two=len(sys.argv)>4
    rng=np.random.default_rng(1)
    pos=list(range(N)); rev=pos[::-1]
    acc={}
    lin=[]
    for r in range(reps):
        h=rng.permutation(N)
        hts=list(np.argsort(-h))
        orders=[pos,rev] if two else [pos,rev,hts]
        up,lo,F,D=cubic(N,m,orders)
        l=np.array([coef(F,N,np.eye(N,dtype=int)[k]) for k in range(N)]).real
        lin.append(l.mean())
        print('h',h,'C2 in [%.4f,%.4f]'%(1/up**2,1/lo**2),'lin',np.round(l*np.sqrt(N),3),flush=True)
        for i,k,j in itertools.combinations(range(N),3):
            be=np.zeros(N,int); be[i]=1; be[j]=1; be[k]=-1
            v=coef(F,N,be)
            pat=tuple(np.argsort(np.argsort([h[i],h[k],h[j]])))
            acc.setdefault(pat,[]).append(v.real*N**1.5)
    print('mean linear coef * sqrt N', np.mean(lin)*np.sqrt(N))
    for p in sorted(acc): print('heights (p1,m,p2) pattern',p,'mean %.3f sd %.3f n %d'%(np.mean(acc[p]),np.std(acc[p]),len(acc[p])))
