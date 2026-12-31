# numerical test of Section 8 Step 3 on a random matrix model:
# b(phi_k,phi_l) = (2 C* M)^{-1} int_0^T int A(t,x) (S e1)(t,x) v2(t,x) e^{i(k-l)x} e^{-i(k^2-l^2)t} dx dt
# A = a(x) theta(t), three shapes of a: concentrated on scale 1, on scale 1/n1 (n1 = few), spread over the block.
import numpy as np, sys
rng=np.random.default_rng(1)
def run(M,W,T,Cs,C1,shape,ns=6,seed=0):
    rng=np.random.default_rng(seed)
    hs=np.pi/(Cs*M); h1=np.pi/(C1*M)
    K3=3*M+hs*np.arange(-int(W/hs),int(W/hs)+1)
    K7=7*M+hs*np.arange(-int(2*W/hs),int(2*W/hs)+1)
    K1=6*M+h1*np.arange(-int(W/2/h1),int(W/2/h1)+1)
    L=2*M
    K2=-2*M+np.arange(-int(W*L),int(W*L)+1)/L
    # v2: random phases, |v2|^2 = a^2 on average
    a=np.sqrt(W)/M
    c2=(rng.normal(size=len(K2))+1j*rng.normal(size=len(K2)))/np.sqrt(2)*a/np.sqrt(len(K2))
    # x-grid only where A lives. bandwidth in x: product of all: use fine grid
    if shape=='point':
        X=np.linspace(-1.5,1.5,61); ax=np.exp(-X**2*4)
    elif shape=='two':
        X=np.concatenate([np.linspace(-1.5,1.5,61)-0.3*M,np.linspace(-1.5,1.5,61)+0.3*M]); ax=np.concatenate([np.exp(-np.linspace(-1.5,1.5,61)**2*4)]*2)
    elif shape=='spread':
        nx=int(M*1.0*4*2)  # dx=1/4 after removing carrier? need resolution of total freq offset (O(W)) -> dx ~ pi/(4W)
        X=np.linspace(-0.5*M,0.5*M,int(M*4*W/np.pi)+1)
        # random slowly varying amplitude with frequencies <= 1
        q=np.arange(-20,21)/20.0
        cc=rng.normal(size=len(q))+1j*rng.normal(size=len(q))
        ax=(np.exp(1j*np.outer(X,q))@cc)*np.exp(-(X/(0.25*M))**2)
    dx=X[1]-X[0]
    ax=ax/np.sqrt(np.sum(np.abs(ax)**2)*dx)
    # time grid: total time-frequency offset after removing resonant carrier is O(M W *~ 40)
    dt=np.pi/(60*M*W*0.5)
    t=np.arange(0,T,dt)
    # carriers: remove 6M,-2M,3M,7M
    def field(K,c,k0,X,t):
        # sum_k c_k e^{i(k-k0)x} e^{-i(k^2-k0^2)t}
        return (np.exp(-1j*np.outer(t,K**2-k0**2))*c)@np.exp(1j*np.outer(K-k0,X))
    V2=field(K2,c2,-2*M,X,t)
    res=[]
    n3,n7=len(K3),len(K7)
    for s in range(ns):
        g=(rng.normal(size=len(K1))+1j*rng.normal(size=len(K1)))*np.sqrt(2)
        E1=field(K1,g/M/np.sqrt(2*C1*M),6*M,X,t)
        G=E1*V2*ax[None,:]*dx*dt
        # b_{kl}= sum_{t,x} G e^{i(k-3M)x - i(k^2-9M^2)t} e^{-i(l-7M)x + i(l^2-49M^2)t}
        b=np.zeros((n7,n3),complex)
        for ix,x in enumerate(X):
            if np.abs(ax[ix])<1e-6*np.max(np.abs(ax)): continue
            A3=np.exp(1j*(K3-3*M)*x)[None,:]*np.exp(-1j*np.outer(t,K3**2-9*M**2))
            A7=np.exp(-1j*(K7-7*M)*x)[None,:]*np.exp(1j*np.outer(t,K7**2-49*M**2))
            b+=(A7*G[:,ix][:,None]).T@A3
        b/=(2*Cs*M)
        res.append(np.linalg.svd(b,compute_uv=False))
    S=np.array(res)
    HS2=np.mean(np.sum(S**2,1)); H=M**-0.5*a*a
    S4=np.mean(np.sum(S**4,1)); S1=np.mean(np.sum(S,1))
    r=[np.mean(np.sum(S>=x*H/np.sqrt(M*W),1)) for x in (1,0.3,0.1,0.03)]
    print(f"M={M} W={W} T={T} shape={shape} n3={n3} n7={n7} #t={len(t)} #x={len(X)}  h/H={np.sqrt(HS2)/H:.3f}  S1/((MW)^.5 H)={S1/H/np.sqrt(M*W):.3f}  kappaB_eff*M^4/a^2={S4/(2*HS2)*M**4/a**2:.3f}  counts/(MW) at s=x H/(MW)^.5, x=1,.3,.1,.03: "+" ".join(f"{y/(M*W):.3f}" for y in r),flush=True)
for (M,W) in ((40,8),(60,12),(80,16)):
    run(M,W,0.05,1.0,0.9,'point')
for (M,W) in ((40,8),(60,12),(80,16)):
    run(M,W,0.05,1.0,0.9,'two')
