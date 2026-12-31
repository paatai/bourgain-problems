# Exact sums (no sampling) for the Gaussian measure g_L, E|u_n|^2 = 2/(1+n^2), u(x)=(2 pi L)^(-1/2) sum u_n e^{inx}:
#  (T3): Var P_{<=m}(w wbar - E),  w = 1_{g<=|k|<=2g}(D)u  -> claim  g^-3 (m+1/L);   window |I|: claim g^-4 |I| (m+1/L)
#  (T2): Var P_{<=m}(|P_{<=y}u|^2 - E)              -> claim (m+1/L)
#  (2.2): sup of the number of n with n^2 +- (n0-n)^2 in a unit interval -> claim C(L/k+1)
#  (h1): sup over (sigma,j) of L^-1 sum_k <A_k>^{-1+2eps}                -> claim C(1/L+1/J0) M^{C eps}
#  phase claims (6.3)-type for exactly two big waves of the same type are not tested here.
import numpy as np
def var_pair(L,sel,m):
    n=np.arange(-int(sel[1]*L)-1,int(sel[1]*L)+2)/L
    s=np.where((np.abs(n)>=sel[0])&(np.abs(n)<=sel[1])&((n>0)|(not sel[2])),2/(1+n**2),0)
    N=len(s); F=np.fft.rfft(s,2*N); ac=np.fft.irfft(np.abs(F)**2,2*N)   # sum_k s_k s_{k+j}
    J=int(np.floor(m*L)); tot=ac[0]+2*ac[1:J+1].sum()
    return tot/(2*np.pi*L)**2
print("(T3) ratio Var/(g^-3 (m+1/L)) for g=16,64,256; m; L")
for L in (4,32,256):
    print(L,[["%.3f"%(var_pair(L,(g,2*g,False),m)/(g**-3*(m+1/L))) for m in (1/L,0.1,1,g/2)] for g in (16,64,256)])
print("(T3) window ratio Var/(g^-4 |I| (m+1/L)), |I|=g/8")
for L in (32,256):
    print(L,[["%.3f"%(var_pair(L,(g,g*1.125,True),m)/(g**-4*g/8*(m+1/L))) for m in (1/L,0.1,1)] for g in (64,256)])
print("(T2) ratio Var/(m+1/L), y=64")
for L in (4,32,256): print(L,["%.3f"%(var_pair(L,(0,64,False),m)/(m+1/L)) for m in (1/L,0.03,0.1,1)])
rng=np.random.default_rng(3)
print("(2.2) sup count/(L/k+1)")
for sg in (1,-1):
    r=0
    for _ in range(4000):
        L=2.0**rng.integers(0,11); k=2.0**rng.uniform(0,np.log2(4*L)); 
        n=np.arange(np.ceil(k/2*L),np.floor(2*k*L)+1)/L; n0=np.round(rng.uniform(-3*k,3*k)*L)/L
        ok=np.abs(n0-n)<=k/8; v=np.sort((n**2+sg*(n0-n)**2)[ok])
        if len(v)==0: continue
        c=(np.searchsorted(v,v+1.0)-np.arange(len(v))).max(); r=max(r,c/(L/k+1))
    print("  sign %+d: max ratio %.2f"%(sg,r))
print("(h1) sup L^-1 sum_k <A>^{-1+2eps} / (1/L+1/J0), eps=0.01, |k|<=K=512")
for sg in (1,-1):
    r=0
    for _ in range(1500):
        L=2.0**rng.integers(0,8); K=512.; J0=2.0**rng.uniform(0,8); 
        k=np.arange(-K*L,K*L+1)/L; j=np.round(rng.uniform(-2*K,2*K)*L)/L
        kp=sg*k+j; ok=(np.abs(k-kp)>=J0)&(np.abs(kp)<=K)
        if not ok.any(): continue
        A=(kp**2-sg*k**2)[ok]; s0=-A[rng.integers(len(A))]
        r=max(r,(np.sum((1+(A+s0)**2)**(-0.49))/L)/(1/L+1/J0))
    print("  sign %+d: max ratio %.2f  (allowed: C log K)"%(sg,r))
