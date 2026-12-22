# Auditor's checks (NOT a proof) of the version of 14:42 UTC of papers/p032-...tex (sha256 6b95c75c...): Lemmas 3, 6, 7, conditions (4.1), kernel.
import itertools, numpy as np
from math import pi, log, sqrt, cos, sin
from scipy.special import sici
e=lambda x: np.exp(2j*pi*x)

print("(a) Lemma 3: for every b with |b|>=2 there is v in V = {-2,-1,1,2}^n with <v,b> = 0; number of such v")
for n in range(2,7):
    lo=None
    for m in range(2,n+1):               # by symmetry b = (1,..,1,0,..,0) with m ones
        cnt={0:1}
        for _ in range(m):
            new={}
            for s,c in cnt.items():
                for u in (-2,-1,1,2): new[s+u]=new.get(s+u,0)+c
            cnt=new
        z=cnt.get(0,0)*4**(n-m); lo=z if lo is None else min(lo,z)
    print(f"   n={n}: B={4**n}, smallest number of v with <v,b>=0: {lo}")

print("(b) sigma is C^1: values and derivatives at 1/4 and 3/4")
def sigma(y):
    y=(y+0.25)%1.0-0.25
    return np.where(y<=0.25,0.5*y*y,1/16-0.5*(y-0.5)**2)
for y0 in (0.25,0.75):
    h=1e-6; print("  ",y0,float(sigma(np.array(y0-h))),float(sigma(np.array(y0+h))),"slopes",float((sigma(np.array(y0-h))-sigma(np.array(y0-2*h)))/h),float((sigma(np.array(y0+2*h))-sigma(np.array(y0+h)))/h))

print("(c) Lemma 6: sup_k |coeff| |lam|^{1/2} <= 6, ||h||_A |lam|^{-1/2} <= 2, sup_{K,y} |P_{<=K} h(y)| <= 5")
def coeffs(lam,size):
    y=np.arange(size)/size
    return np.fft.fft(np.exp(2j*pi*lam*sigma(y)))/size
rng=np.random.default_rng(1)
worst=[0,0,0]
for lam in [4,4.5,5,7,10,16,20,33.3,50,100,144,200,288,500,1000,2000,-4,-16,-100,-1000]:
    size=2**14 if abs(lam)<=300 else 2**16
    c=coeffs(lam,size); k=np.fft.fftfreq(size,1/size).round().astype(int)
    a=np.abs(c).max()*sqrt(abs(lam)); A=np.abs(c).sum()/sqrt(abs(lam))
    # partial sums: frequencies matter only for |k| <= |lam|/4 + O(|lam|^{1/2}); sample K densely there
    o=np.argsort(k); ks=k[o]; cs=c[o]
    Ks=np.unique(np.clip(np.concatenate([np.arange(-60,61),np.linspace(-abs(lam)/4-60,abs(lam)/4+60,121)]).astype(int),-size//2,size//2-1))
    sub=np.arange(0,size,max(1,size//4096)); y=sub/size; best=0
    for K in Ks:
        d=np.where(k<=K,c,0); best=max(best,np.abs(np.fft.ifft(d)*size).max())
    worst=[max(worst[0],a),max(worst[1],A),max(worst[2],best)]
    print(f"   lam={lam:7}: {a:.4f}  {A:.4f}  {best:.4f}")
print("   maxima:",[round(x,4) for x in worst])

print("(d) formula for P_{<=K}h with the principal value (sign check), lam=10")
lam=10; size=2**14; c=coeffs(lam,size); k=np.fft.fftfreq(size,1/size).round().astype(int)
for K,y in ((3,0.3),(-2,0.71),(0,0.05)):
    lhs=(c[k<=K]*e(k[k<=K]*y)).sum()
    m=400000; t=(np.arange(m)+0.5)/(2*m)
    F=lambda t: np.exp(2j*pi*lam*sigma(y-t))*e(K*t)/np.tan(pi*t)
    pv=(F(t)+F(-t)).sum()/(2*m)
    rhs=0.5*np.exp(2j*pi*lam*sigma(np.array(y)))+0.5*c[k==K][0]*e(K*y)-0.5j*pv
    print(f"   K={K}, y={y}: |lhs-rhs| = {abs(lhs-rhs):.2e}")
print("   2 Si(pi) =",2*sici(pi)[0],"(claim < 3.8);  1+1/pi+19/(2 pi) =",1+1/pi+19/(2*pi),"(claim < 5)")
print("   (1+2x)^{1/2} 5/4 <= 2 x^{1/2} at x=4:",sqrt(9)*1.25,2*2)

print("(e) conditions (4.1) with N=(10^4 n)^B, logarithms to the base 10")
for n in range(2,7):
    B=4**n; lN=B*log(1e4*n,10)
    print(f"   n={n}: log10 N={lN:.1f}; 6N^(-1/2)<=1/2: {log(6,10)-lN/2<=log(.5,10)}; 2nd: {-B*log(6,10)+B*lN/2>=log(4,10)}; 3rd: {(n+2)*log(2,10)+B/2*log(1152*n,10):.1f} <= {lN/2:.1f}")

print("(f) kernel: X_L >= (4/pi^2)log(L+1), 1+log(4L) <= 5 X_L, |X_{L+1}-X_L| < 2, ||P_{<=K} chi|| <= 5 X_L")
XL=[]
for L in range(0,1201):
    m=2*L+1; j=np.arange(0,m+1)  # zeros of sin((2L+1) pi t): exact integration with the closed formula of Fejer
    XL.append(1/m+2/pi*sum(np.tan(pi*kk/m)/kk for kk in range(1,L+1)))
XL=np.array(XL); L=np.arange(1,1201)
print("   min X_L/log(L+1) =",(XL[1:]/np.log(L+1)).min(),"  4/pi^2 =",4/pi**2)
print("   max (1+log 4L)/(5 X_L) =",((1+np.log(4*L))/(5*XL[1:])).max(),"  max increment =",np.abs(np.diff(XL)).max())
for l in (1,2,5,20,100):
    size=256*l; t=np.arange(size)/size; D=sum(e(kk*t) for kk in range(-l,l+1)).real
    s=np.fft.fft(np.sign(D))/size; k=np.fft.fftfreq(size,1/size).round().astype(int)
    V=2*np.maximum(0,1-np.abs(k)/(2*l))-np.maximum(0,1-np.abs(k)/l); ch=V*s/3
    best=max(np.abs(np.fft.ifft(np.where(k<=K,ch,0))*size).max() for K in range(-2*l,2*l+1))
    print(f"   L={l}: sup_K ||P_(<=K) chi|| = {best:.3f}, 5 X_L = {5*XL[l]:.3f}")

print("(g) (4.3)/(4.4): finite R, n = 2, N = 400: ratio ||prod eta||_A / ||h_{<v,b>N}||_A (claim <= 2 for large R), and int |eta_s|^2")
N=400; size=2**14; y=np.arange(size)/size; k=np.fft.fftfreq(size,1/size).round().astype(int)
for R in (200,1000,4000):
    eta={s:np.fft.ifft(np.fft.fft(np.exp(2j*pi*s*N*sigma(y)))*np.maximum(0,1-np.abs(k)/R)) for s in (-2,-1,1,2)}
    w=0
    for v in itertools.product((-2,-1,1,2),repeat=2):
        for b in itertools.product((-1,0,1),repeat=2):
            g=np.ones(size,complex)
            for j in range(2):
                if b[j]==1: g=g*eta[v[j]]
                if b[j]==-1: g=g*eta[v[j]].conj()
            s=v[0]*b[0]+v[1]*b[1]
            ref=np.abs(np.fft.fft(np.exp(2j*pi*s*N*sigma(y)))/size).sum()
            w=max(w,np.abs(np.fft.fft(g)/size).sum()/ref)
    print(f"   R={R}: largest ratio {w:.4f}, smallest int|eta|^2 {min((np.abs(eta[s])**2).mean() for s in eta):.5f}, max sup|eta| {max(np.abs(eta[s]).max() for s in eta):.5f}")
