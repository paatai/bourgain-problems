"""Tests (not a proof) of the lemma on the C^1 phase: psi 1-periodic, psi = y^2/2 on |y|<=1/4,
psi = 1/16-(y-1/2)^2/2 on [1/4,3/4], h_lam = e(lam*psi).
Claims: |hat h(k)| <= 6|lam|^(-1/2); A-norm <= 3|lam|^(1/2); all partial sums P_{<=K} h bounded by 5;
in the principal value integral the part |t|<=delta is < 7 and the rest is <= 12."""
import numpy as np, itertools, math
rng=np.random.default_rng(1)
def psi(y):
    y=(np.asarray(y)+0.25)%1.0-0.25
    return np.where(y<=0.25,0.5*y*y,1/16-0.5*(y-0.5)**2)
e=lambda x:np.exp(2j*np.pi*x)
g=np.linspace(-1,2,3_000_001); d=np.gradient(psi(g),g)
print("sup|psi'| =",round(np.abs(d).max(),6)," Lipschitz constant of psi' ~",round(np.abs(np.diff(d)/np.diff(g))[2:-2].max(),4))
print("lam | max|h^| lam^.5 (<=6) | A-norm lam^-.5 (<=2) | sup of partial sums (<=5)")
for lam in (4,9,16,50,196,-196,784,-1568,3136,12544):
    M=2**int(np.ceil(np.log2(64*abs(lam)+1024))); y=np.arange(M)/M
    c=np.fft.fft(e(lam*psi(y)))/M; k=np.fft.fftfreq(M,1/M).astype(int); o=np.argsort(k); c=c[o]; k=k[o]
    ys=np.concatenate([[0,.25,.5,.75,.2499,.2501,.7499,.7501],rng.random(120)]); best=0
    for y0 in ys: best=max(best,np.abs(np.cumsum(c*e(k*y0))).max())
    print(lam,round(np.abs(c).max()*abs(lam)**.5,3),round(np.abs(c).sum()*abs(lam)**-.5,3),round(best,3))
def pieces(lam,y,K,n=400000):
    dl=abs(lam)**-.5; w=lambda t:e(lam*psi(y-t)+K*t)
    s=(np.arange(n)+.5)/n
    t=dl*s; near=np.sum((w(t)-w(-t))/t)*dl/n
    a,b=np.log(dl),np.log(.5); t=np.exp(a+(b-a)*s); far=np.sum(w(t)-w(-t))*(b-a)/n
    return abs(near),abs(far)
bn=bf=0
for _ in range(400):
    lam=float(rng.choice([4,16,100,500,1000,-4,-100,-1000])); y=rng.random(); K=int(rng.integers(-int(abs(lam))-3,int(abs(lam))+4))
    p,q=pieces(lam,y,K,60000); bn=max(bn,p); bf=max(bf,q)
print("near part max",round(bn,3),"(<7); far part max",round(bf,3),"(<=12)")
for n in range(2,7):
    V=list(itertools.product((-2,-1,1,2),repeat=n)); A=np.array(V)
    ok=all((A@np.array(b)==0).any() for b in itertools.product((-1,0,1),repeat=n) if sum(map(abs,b))>=2)
    print("n =",n,": every b with |b|>=2 has v in V with <v,b>=0:",ok)
L=math.log
for n in range(2,9):
    B=4**n; lN=B*L(1e4*n)
    print("n =",n," N=(10^4 n)^B: log(N/144)=%.1f>0, log(6^-B N^(B/2)/4)=%.1f>0, log of 2^(n+2)(1152n)^(B/2)N^(-1/2) = %.2f<=0"%(lN-L(144),-B*L(6)+B/2*lN-L(4),(n+2)*L(2)+B/2*L(1152*n)-lN/2))
