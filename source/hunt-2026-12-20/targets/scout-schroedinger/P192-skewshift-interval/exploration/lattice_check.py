"""direct check on the lattice: alpha=p/q, f=alpha*g, H=-Delta (i.e. -(psi(n+1)+psi(n-1))+2psi)+f(y+nx+n(n-1)alpha/2).
For x=j/(2q)... potential has period N=q or 2q (times m for x=j/(2qm)); bands at Bloch phases 0 and pi; IDS label k*alpha."""
import numpy as np, sys
def gval(c,z):
    D=len(c)//2;r=np.zeros_like(z)
    for d in range(1,D+1): r+=c[2*d-2]*np.cos(2*np.pi*d*z)+c[2*d-1]*np.sin(2*np.pi*d*z)
    return r
def bands(V):
    N=len(V);H=np.diag(V+2.0)-np.diag(np.ones(N-1),1)-np.diag(np.ones(N-1),-1)
    out=[]
    for s in (1,-1):
        G=H.copy();G[0,-1]-=s;G[-1,0]-=s;out.append(np.linalg.eigvalsh(G))
    return np.minimum(*out),np.maximum(*out)
def edges(c,p,q,k,xs,Ny,scale=None):
    """k = label numerator: number of bands below the gap per q sites; returns max top, min bottom in units alpha"""
    al=p/q;sc=al if scale is None else scale
    hi=-9e9;lo=9e9;ah=al_=None
    for (a,b) in xs:   # x=a/b, period N: smallest with N x in Z and potential periodic
        for m in range(1,200):
            N=m*q
            if (N*a)%b==0 and (N*(N-1)//2*p)%q==0 and all(((n*N)*p)%q==0 for n in (1,)): break
        n=np.arange(N)
        for iy in range(Ny):
            y=iy/Ny
            V=sc*gval(c,(y+n*a/b+(n*(n-1)//2)*p/q)%1)
            mn,mx=bands(V);j=k*(N//q)
            if mx[j-1]>hi: hi=mx[j-1];ah=(a/b,y)
            if mn[j]<lo: lo=mn[j];al_=(a/b,y)
    return hi/al,lo/al,ah,al_
if __name__=='__main__':
    c=np.load(sys.argv[1]);p,q=int(sys.argv[2]),int(sys.argv[3]);k=int(sys.argv[4]);Ny=int(sys.argv[5])
    xs=[(j,4*q) for j in range(0,5)]
    xs=[(j*1,2*q*2) for j in range(0,3)]
    print(p,q,edges(c,p,q,k,xs,Ny))
