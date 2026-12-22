"""alpha=1/q, q odd, f=lam*alpha*cos(2 pi .): bands 2 and 3 for x=a/(b*2q); all y in a grid (dense matrices, Bloch phases 0 and pi)"""
import numpy as np, sys, time
def period(q,a,b):
    den=2*q*b
    for m in range(1,20*b):
        N=m*q
        if (N*a+(N*(N-1)//2)*2*b)%den==0: return N,m,den
q=int(sys.argv[1]);lams=[float(x) for x in sys.argv[2].split(',')];Ny=int(sys.argv[3]);fr=[tuple(map(int,s.split('/'))) for s in sys.argv[4].split(',')]
for lam in lams:
    T=[];B=[]
    for a,b in fr:
        N,m,den=period(q,a,b);n=np.arange(N);ph=((n*a+(n*(n-1)//2)*2*b)%den)/den
        for y in np.arange(Ny)/Ny:
            V=lam/q*np.cos(2*np.pi*(y+ph));H=np.diag(V)+np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1)
            e=[]
            for s in (1,-1):
                G=H.copy();G[0,-1]+=s;G[-1,0]+=s;E=np.linalg.eigvalsh(G);e.append((E[2*m-1],E[2*m]))
            T.append((max(e[0][0],e[1][0]),a/b,y));B.append((min(e[0][1],e[1][1]),a/b,y))
    t=max(T);b_=min(B);print(f"alpha=1/{q} lam={lam} top2 (E+2)/alpha={(t[0]+2)*q:.5f} at {t[1:]}  bottom3 {(b_[0]+2)*q:.5f} at {b_[1:]}  gap/alpha {(b_[0]-t[0])*q:.5f}",flush=True)
