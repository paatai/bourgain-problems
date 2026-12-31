# Numerical check of the exact form of (8.2):
#   sum_{k,l} |b(phi_k,phi_l)|^2  =  || (2|D_x|)^{-1/2} 1_R G ||^2_{L^2_{tx}}   (R = image of the windows),
# so for G living near n=4M and inside of the windows:  8M * sum |b|^2 / ||G||^2 -> 1.
# Also the analogous constants for the pairs (6M,7M): 2M, and (conj 6M,3M): 6M.
import numpy as np
def test(M,W,T,Cs,seed,shape):
    rng=np.random.default_rng(seed)
    hs=np.pi/(Cs*M)
    K3=3*M+hs*np.arange(-int(W/hs),int(W/hs)+1)
    K7=7*M+hs*np.arange(-int(2*W/hs),int(2*W/hs)+1)
    a=1.0
    L=2*M
    K2=-2*M+np.arange(-int(W*L/8),int(W*L/8)+1)/L
    K1=6*M+np.arange(-int(W*L/8),int(W*L/8)+1)/L
    c2=(rng.normal(size=len(K2))+1j*rng.normal(size=len(K2)))/np.sqrt(len(K2))
    c1=(rng.normal(size=len(K1))+1j*rng.normal(size=len(K1)))/np.sqrt(len(K1))
    if shape=='point':
        X=np.linspace(-2.5,2.5,101); ax=np.exp(-X**2)
    else:
        X=np.linspace(-0.25*M,0.25*M,int(4*M*W/np.pi)+1); ax=np.exp(-(X/(0.08*M))**2)*(1+np.cos(X))
    dx=X[1]-X[0]
    dt=np.pi/(60*M*W*0.5); t=(np.arange(0,T,dt)+dt/2)
    # smooth time cut-off (so that nearly everything is inside of the windows)
    th=np.sin(np.pi*t/T)**2
    def field(K,c,k0):
        return (np.exp(-1j*np.outer(t,K**2-k0**2))*c)@np.exp(1j*np.outer(K-k0,X))
    G=field(K1,c1,6*M)*field(K2,c2,-2*M)*ax[None,:]*th[:,None]
    nG=np.sum(np.abs(G)**2)*dx*dt
    b=np.zeros((len(K7),len(K3)),complex)
    for ix,x in enumerate(X):
        A3=np.exp(1j*(K3-3*M)*x)[None,:]*np.exp(-1j*np.outer(t,K3**2-9*M**2))
        A7=np.exp(-1j*(K7-7*M)*x)[None,:]*np.exp(1j*np.outer(t,K7**2-49*M**2))
        b+=(A7*(G[:,ix]*dx*dt)[:,None]).T@A3
    b/=(2*Cs*M)
    return 8*M*np.sum(np.abs(b)**2)/nG
for shape in ('point','spread'):
    for (M,W) in ((40,16),(60,24),(80,32)):
        print(shape,"M",M,"W",W,"ratio 8M sum|b|^2/||G||^2 =",[round(float(test(M,W,0.05,1.0,s,shape)),4) for s in range(3)],flush=True)
