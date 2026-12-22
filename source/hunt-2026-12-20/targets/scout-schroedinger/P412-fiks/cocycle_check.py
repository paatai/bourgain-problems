# Sanity check (floating point, NOT used in the proof) of Lemmas 1, 2, 3 of CONSTRUCTOR-2-ac.md.
# a = 2 lam cos(2 pi .), w(th) = a(th) - a(th+s), u > 4 + 4 lam, omega = golden mean, real theta only.
#  1. N_k(theta; z) from a finite box, on a theta grid; shifts theta -> theta + k omega by FFT.
#  2. fixed point (q,p) of (8);  3. determinant identity of Lemma 3;
#  4. direct test of Lemma 1: orbit Y_n of the cocycle -> A = D + R -> residual of H A = E A in the middle of a box.
import numpy as np, sys
om=(np.sqrt(5)-1)/2

def geometry(M,L):
    S=[(n,n+l) for n in range(-M,M+1) for l in range(-L,L+1) if l!=0]
    return S,{x:i for i,x in enumerate(S)}

def GQ(th,lam,s,M,L,S,ix):
    a=lambda k: 2*lam*np.cos(2*np.pi*(k*om+th)); b=lambda k: -2*lam*np.cos(2*np.pi*(k*om+th+s))
    G=np.zeros((len(S),len(S)))
    for i,(n,m) in enumerate(S):
        G[i,i]=a(n)+b(m)
        for (dn,dm,c) in ((1,0,1.),(-1,0,1.),(0,1,-1.),(0,-1,-1.)):
            j=ix.get((n+dn,m+dm))
            if j is not None: G[i,j]=c
    return G

def Jmat(M,S,ix):
    J=np.zeros((len(S),2*M))                      # f_n, n=-M..M-1
    for c,n in enumerate(range(-M,M)):
        J[ix[(n,n+1)],c]=1.; J[ix[(n+1,n)],c]=-1.
    return J

def Nker(th,z,lam,s,M,L,K,S,ix,J):
    G=GQ(th,lam,s,M,L,S,ix)
    Mm=J.T@np.linalg.solve(z*np.eye(len(S))-G,J)
    N=np.linalg.inv(Mm); c=M                      # row n=0
    return N[c,c-K:c+K+1], N

def run(lam,u,s,zeta,Ng=48,M=16,L=7,K=9):
    S,ix=geometry(M,L); J=Jmat(M,S,ix); z=u+zeta
    grid=np.arange(Ng)/Ng
    NK=np.array([Nker(t,z,lam,s,M,L,K,S,ix,J)[0] for t in grid])       # NK[g,k+K]
    fr=np.fft.fftfreq(Ng,1/Ng)
    sh=lambda F,k: np.real(np.fft.ifft(np.fft.fft(F,axis=0)*np.exp(2j*np.pi*fr*k*om).reshape((-1,)+(1,)*(F.ndim-1)),axis=0))
    wf=lambda t: 2*lam*(np.cos(2*np.pi*t)-np.cos(2*np.pi*(t+s)))
    q=np.zeros(Ng); p=NK.sum(1)
    def Tm(q,p):
        c=wf(grid+om)-zeta; T=np.empty((Ng,2,2)); T[:,0,0]=1+q; T[:,0,1]=p; T[:,1,0]=c*(1+q); T[:,1,1]=1+c*p; return T
    def rows(T):
        l={0:np.tile([0.,1.],(Ng,1))}
        P=np.tile(np.eye(2),(Ng,1,1))
        for k in range(1,K+1):
            P=np.einsum('gij,gjk->gik',sh(T,k-1),P); l[k]=P[:,1,:]
        P=np.tile(np.eye(2),(Ng,1,1))
        for k in range(1,K+1):
            P=np.einsum('gij,gjk->gik',np.linalg.inv(sh(T,-k)),P); l[-k]=P[:,1,:]
        return l
    for it in range(200):
        l=rows(Tm(q,p))
        qn=sum(NK[:,k+K]*l[k][:,0] for k in range(-K,K+1)); pn=sum(NK[:,k+K]*l[k][:,1] for k in range(-K,K+1))
        e=max(abs(qn-q).max(),abs(pn-p).max()); q,p=qn,pn
        if e<1e-13: break
    T=Tm(q,p); l=rows(T); det=1+q
    sig=np.zeros(Ng)
    for g,t in enumerate(grid):
        N=Nker(t,z,lam,s,M,L,K,S,ix,J)[1]; c=M
        for i in range(0,K+1):
            for j in range(-K,0):
                sig[g]+=N[c+i,c+j]*(l[j][g,0]*l[i][g,1]-l[j][g,1]*l[i][g,0])
    detres=abs((1+sh(sig,1))*det-(1+sig)).max()
    # rotation number of the cocycle, in the frame Lambda = diag((zeta/p0)^{1/4}, inverse)
    P0=p.mean(); kk=(max(zeta,1e-300)/P0)**.25
    coef=np.fft.fft(T,axis=0)/Ng
    Tat=lambda t: np.real(np.tensordot(np.exp(2j*np.pi*fr*t),coef,axes=(0,0)))
    v=np.array([1.,0.]); ang=0.; n0=20000; D0=np.diag([kk,1/kk]); Di=np.diag([1/kk,kk])
    for n in range(n0):
        w2=D0@Tat(n*om)@Di@v; w2/=np.hypot(*w2)
        ang+=np.arctan2(v[0]*w2[1]-v[1]*w2[0],v@w2); v=w2
    rot=-ang/(2*np.pi*n0)
    # direct test of Lemma 1
    th=0.1234; Y={0:np.array([1.,0.3])}
    for n in range(0,M+2): Y[n+1]=Tat(th+n*om)@Y[n]
    for n in range(0,-M-2,-1): Y[n-1]=np.linalg.solve(Tat(th+(n-1)*om),Y[n])
    G=GQ(th,lam,s,M,L,S,ix); dD=np.array([Y[n+1][0]-Y[n][0] for n in range(-M,M)])
    R=np.linalg.solve(z*np.eye(len(S))-G,J@dD)
    A=lambda n,m: Y[n][0] if n==m else (R[ix[(n,m)]] if (n,m) in ix else 0.)
    a=lambda k: 2*lam*np.cos(2*np.pi*(k*om+th)); b=lambda k: -2*lam*np.cos(2*np.pi*(k*om+th+s))
    res=0.; size=0.
    for n in range(-2,3):
        for m in range(n-3,n+4):
            HA=A(n+1,m)+A(n-1,m)-A(n,m+1)-A(n,m-1)+(a(n)+b(m)+(u if n==m else 0))*A(n,m)
            res=max(res,abs(HA-z*A(n,m))); size=max(size,abs(A(n,m)))
    print('lam=%g u=%g s=%g zeta=%g | iterations %d, fixed-point change %.1e | sup|q|=%.2e, sup|p-P|=%.2e, mean p=%.4f | det identity: residual %.1e (sup|q|=%.1e, sup|sigma|=%.1e) | max|HA-EA|=%.1e (max|A|=%.2f) | rotation number %.6f, (zeta p0)^{1/2}/2pi=%.6f'
          %(lam,u,s,zeta,it+1,e,abs(q).max(),abs(p-NK.sum(1)).max(),P0,detres,abs(q).max(),abs(sig).max(),res,size,rot,np.sqrt(zeta*P0)/(2*np.pi)),flush=True)

if __name__=="__main__":
    for (lam,u,s,zeta) in ((1.5,12.,0.,0.04),(1.5,12.,0.,0.01),(1.5,12.,0.,0.0025),(1.5,12.,0.0005,0.01),(1.5,12.,0.0005,0.0025),(1.5,16.,0.0005,0.01)):
        run(lam,u,s,zeta)
