# alpha=p/q, q odd. v_n = 2 lam cos(2 pi( p n(n-1)/(2q) + n x + y)). x=i/(M q): period N=Mq.
# IDS label (from the top) m/q -> between band mM and mM+1 (from the top).
import numpy as np, sys
def edges(q,p,lam,m,i,M,y):
    N=M*q
    n=np.arange(N)
    inv2=(q+1)//2
    phase=((p*n*(n-1)//2)%q)/q + ((n*i)%N)/N + y
    v=2*lam*np.cos(2*np.pi*phase)
    lo=[];up=[]
    for s in (1.0,-1.0):
        H=np.diag(v)+np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1)
        H[0,N-1]+=s; H[N-1,0]+=s
        w=np.linalg.eigvalsh(H)[::-1]
        up.append(w[m*M-1]); lo.append(w[m*M])
    return max(lo),min(up)   # gap (lo,up) at this (x,y)
def scan(q,p,lam,m,M,ny):
    N=M*q
    L=-9;U=9;res=[]
    for i in range(N):
        l=-9;u=9
        for k in range(ny):
            a,b=edges(q,p,lam,m,i,M,(k+0.5)/ny)
            l=max(l,a);u=min(u,b)
        res.append((i/N,l,u))
        L=max(L,l);U=min(U,u)
    return L,U,res
if __name__=="__main__":
    q,p,m,M,ny=[int(s) for s in sys.argv[1:6]]; lam=float(sys.argv[6])
    L,U,res=scan(q,p,lam,m,M,ny)
    print('q,p,lam,m,M,ny',q,p,lam,m,M,ny,'common gap: L=%.5f U=%.5f  width=%.5f'%(L,U,U-L))
    if len(sys.argv)>7:
        for r in res: print('%.4f %.5f %.5f %.5f'%(r[0],r[1],r[2],r[2]-r[1]))
