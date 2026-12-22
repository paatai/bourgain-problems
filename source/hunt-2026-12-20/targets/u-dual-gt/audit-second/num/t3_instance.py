# Explicit small instance of Section 4-5 in U itself (n=2, reduced set V'={(1,1),(1,-1)}, so B=2; N, R, L, M free and small).
# Tests of the identities used in Steps 1-3 (they do not need the size conditions) and of my own structural form of the embedding.
import numpy as np, time
rng=np.random.default_rng(1); t0=time.time()
e=lambda t: np.exp(2j*np.pi*t)
def sigma(y):
    y=(y+0.25)%1.0-0.25
    return np.where(y<=0.25,0.5*y*y,1/16-0.5*(y-0.5)**2)
n=2; Vv=[(1,1),(1,-1)]; B=2; N=60; R=64
m=4096; y=np.arange(m)/m; k=np.fft.fftfreq(m,1/m).astype(int)
fej=np.clip(1-abs(k)/R,0,None)
eta={s:np.fft.fft(e(s*N*sigma(y)))/m*fej for s in (-1,1)}          # Fourier coefficients of eta_s
def coef(s,kk): return eta[s][kk%m]
W=2*n*R; w=[W,1]; box=np.arange(-R+1,R)
S=n*R*(W+1)                                                       # enough: |k1 w1+k2 w2| < S for |k_i|<nR
mj=[S,3*S]
def Phi(j):
    c={}
    A=np.outer(coef(Vv[0][j],box),coef(Vv[1][j],box))
    fr=mj[j]+box[:,None]*w[0]+box[None,:]*w[1]
    return fr.ravel(),A.ravel()
P=[Phi(0),Phi(1)]
T=2**20                                                           # grid for Phi_j(tau)
def onGrid(fr,A,T):
    a=np.zeros(T,complex); np.add.at(a,fr%T,A); return np.fft.ifft(a)*T
g=[onGrid(*P[j],T) for j in range(2)]
print("S=",S," max freq of Phi_2:",P[1][0].max()," injective:",len(set(P[1][0]))==len(P[1][0]))
print("|Phi_j|<=1:",[round(abs(x).max(),4) for x in g]," int|Phi_j|^2:",[round((abs(x)**2).mean(),4) for x in g]," max|Phi^|:",[round(abs(P[j][1]).max(),5) for j in range(2)], " (6/sqrt N)^2=",36/N)
print("int Phi^b =0:",[f"{abs(z.mean()):.1e}" for z in (g[0],g[1],g[0]*g[1],g[0]*g[1].conj(),g[0]**2,g[1]**2)])
An=lambda x: abs(np.fft.fft(x)/len(x)).sum()
print("A-norms: Phi_1 %.2f Phi_2 %.2f | Phi1Phi2 %.2f, Phi1 conj Phi2 %.2f  (bounds (32n)^{B/2}N^{(B-1)/2}=%.1f)"%(An(g[0]),An(g[1]),An(g[0]*g[1]),An(g[0]*g[1].conj()),(32*n)**(B/2)*N**((B-1)/2)))
# partial sums of Phi_j (ii): sample
o=np.argsort(P[0][0]); best=0
for j in range(2):
    fr,A=P[j]; o=np.argsort(fr); 
    for K in rng.choice(len(o),120,replace=False): best=max(best,abs(onGrid(fr[o[:K]],A[o[:K]],2**17 if True else T)).max())
print("sampled sup|P_<=K Phi_j| =",round(best,3),"(<=11)")
# --- in U: L, M, q
L=9; X=abs(np.sin(np.pi*(2*L+1)*(np.arange(2**16)+.5)/2**16)/np.sin(np.pi*(np.arange(2**16)+.5)/2**16)).mean()
M=7*L; mm=2**16; tt=(np.arange(mm)+.5)/mm; sg=np.sign(np.sin(np.pi*(2*L+1)*tt)/np.sin(np.pi*tt)); kk=np.fft.fftfreq(mm,1/mm)
chat=(np.fft.fft(sg)/mm*np.exp(-1j*np.pi*kk/mm)*np.clip(2-abs(kk)/L,0,1)/3).real       # hat chi (even function)
chi_c={int(q):chat[int(q)%mm] for q in range(-2*L+1,2*L)}
top=max(P[1][0].max(),0)*M+2*L; q=5*L+M*(4*S)                                        # large enough also for Corollary 9
print("L,X_L,M,q =",L,round(X,4),M,q)
G=2**26 if (q+top)*2<2**26 else 2**27
print("degree of f_2:",q+top," grid:",G)
# coefficient arrays of f_j
def fj(j):
    fr=[];co=[]
    f0,a0=P[j]
    for u,c in chi_c.items(): fr.append(q+u+M*f0); co.append(c*a0)
    return np.concatenate(fr),np.concatenate(co)
F=[fj(0),fj(1)]
print("min frequency of f_j:",min(F[0][0].min(),F[1][0].min()), " (>=0)")
# Lambda_i(f)=sum over frequencies: hat f(q+kM+u) * hat(H)(-u) * hat(Re Phi_i)(-k)
def RePhi(i):
    f0,a0=P[i]; return np.r_[f0,-f0],np.r_[a0,a0.conj()]/2
def Lam(i,fr,co):
    # integral f e(-q t) H Re Phi_i(M t): H^(u)=1/X for |u|<=L
    f0,a0=RePhi(i); d=dict(zip(f0.tolist(),a0)); s=0
    r=fr-q; k0=np.rint(r/M).astype(int); u=r-k0*M; ok=abs(u)<=L
    return sum(c*d.get(-int(kv),0) for kv,c in zip(k0[ok],co[ok]))/X
L4=[[Lam(i,*F[j]) for j in range(2)] for i in range(2)]
print("Lambda_i(f_j):",np.round(L4,6).tolist(),"  prediction diag (1/6) int|Phi|^2 =",[round((abs(x)**2).mean()/6,6) for x in g])
# U-norm of f_j by the structure formula, checked against direct partial sums at random points
def direct(j,K,pts):
    fr,co=F[j]; ok=fr<=K; return np.array([(co[ok]*e(fr[ok]*float(1)*0+((fr[ok].astype(np.int64)*np.int64(p))%G)/G)).sum() for p in pts])
def formula(j,K,pts):
    r=K-q; k0=int(np.floor((r+2*L-1+ (M-4*L+1)*0)/M)); 
    # block index k0: frequencies q+M k0+(-2L,2L)
    k0=int(np.rint(r/M)); Kc=r-k0*M
    if Kc>=2*L: Kc=2*L-1
    if Kc<=-2*L: Kc=-2*L
    f0,a0=P[j]; d=dict(zip(f0.tolist(),a0)); out=[]
    for p in pts:
        t=p/G; low=f0<k0; tauM=((f0[low].astype(np.int64)*M%G)*p%G)/G
        A1=(a0[low]*e(tauM)).sum(); ch=sum(c*np.cos(2*np.pi*u*t) for u,c in chi_c.items()); cp=sum(c*e(u*t) for u,c in chi_c.items() if u<=Kc)
        out.append(e((q*p%G)/G)*(ch*A1+d.get(k0,0)*e(((k0*M%G)*p%G)/G)*cp))
    return np.array(out)
pts=rng.integers(0,G,4).tolist(); er=0; mx=0
for j in range(2):
    fr=np.sort(F[j][0])
    for K in rng.choice(fr,6): 
        a=direct(j,int(K),pts); b=formula(j,int(K),pts); er=max(er,abs(a-b).max()); mx=max(mx,abs(a).max())
print("Step 1: |direct partial sum - formula| <= %.1e (sampled values up to %.3f)"%(er,mx))
print("time %.0fs"%(time.time()-t0))
