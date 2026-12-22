# Auditor's checks (NOT a proof) of the parts of papers/p032-...tex that are not in the frozen CONSTRUCTOR-3.md.
import itertools, numpy as np
from math import pi
rng=np.random.default_rng(20261222)
e=lambda x: np.exp(2j*pi*x)

print("(a) Proposition 4, group (Z/3)^n x F_p^B, n = 2, direct FFT on the whole group")
def cbeta(beta):
    n=len(beta); nz=[i for i in range(n) if beta[i]]; p,q=nz[0],nz[1]
    for tau in (1,2):
        c=[1]*n; c[q]=tau; c[p]=-beta[p]*(beta[q]*tau+sum(beta[j] for j in range(n) if j not in (p,q)))
        if c[p]!=0: break
    assert all(c) and sum(x*y for x,y in zip(c,beta))==0
    return c
def family(n):
    cB=[]
    for b in itertools.product((-1,0,1),repeat=n):
        if sum(map(abs,b))>=2 and tuple(-x for x in b) not in cB: cB.append(b)
    assert len(cB)==(3**n-1-2*n)//2
    return cB,[cbeta(b) for b in cB]
n=2; cB,cs=family(n); B=len(cB); print("   B =",B,"beta:",cB,"c:",cs)
for p in (31,101):
    y=np.arange(p); shape=(3,3,p,p); X=p**(B/2)
    x1,x2,y1,y2=np.meshgrid(np.arange(3),np.arange(3),y,y,indexing='ij')
    xs=(x1,x2); ys=(y1,y2)
    Phi=[e(xs[j]/3)*np.prod([e((cs[i][j]*ys[i]**2%p)/p) for i in range(B)],axis=0) for j in range(n)]
    F=lambda g: np.fft.fftn(g)/g.size
    for j in range(n): print(f"   p={p} j={j+1}: X*max|coeff| = {X*np.abs(F(Phi[j])).max():.12f} (claim: norm 1)")
    G=np.array([[2*(Phi[i]*Phi[j].real).mean() for j in range(n)] for i in range(n)])
    print("   QJ - I:",np.abs(G-np.eye(n)).max())
    for b in itertools.product((-1,0,1),repeat=n):
        g=np.ones(shape,complex)
        for j in range(n):
            if b[j]==1: g=g*Phi[j]
            if b[j]==-1: g=g*Phi[j].conj()
        A=np.abs(F(g)).sum(); m=abs(g.mean())
        if any(b): assert m<1e-12
        if sum(map(abs,b))>=2: assert A<=p**((B-1)/2)+1e-6
        if b in ((1,0),(1,1),(1,-1)): print(f"   b={b}: A-norm {A:.6f}, A-norm/X = {A/X:.6f}, |integral| {m:.1e}")
    print(f"   Phi_1^2 (equal indices): A-norm/X = {np.abs(F(Phi[0]**2)).sum()/X:.6f}, |integral| = {abs((Phi[0]**2).mean()):.1e}")
    for th in itertools.product((1,-1),repeat=n):
        P=np.ones(shape)
        for j in range(n): P=P*(1+th[j]*Phi[j].real)
        assert P.min()>-1e-12 and abs(P.mean()-1)<1e-12
print("(a') n = 3, 4 by the product structure: largest A-norm/X over |b|>=2, and max |c|")
def An(s,p): return 1.0 if s%p==0 else p**0.5
for n in (3,4):
    cB,cs=family(n); B=len(cB)
    for p in (101,10007):
        w=0
        for b in itertools.product((-1,0,1),repeat=n):
            if sum(map(abs,b))<2: continue
            r=1.0
            for c in cs: r*=An(sum(ci*bi for ci,bi in zip(c,b)),p)/p**0.5
            w=max(w,r)
        # the same for a square Phi_1^2
        r2=1.0
        for c in cs: r2*=An(2*c[0],p)/p**0.5
        print(f"   n={n} B={B} p={p}: {w:.6f}, p^(-1/2)={p**-.5:.6f}, max|c|={max(abs(x) for c in cs for x in c)};  Phi_1^2: {r2:.3f}")

print("(b) Lemma 5: sup over intervals of |int_I e^{i pi u^2} du| (claim <= 3)")
h=1e-3; u=np.arange(-40,40,h)+h/2; S=np.concatenate([[0],np.cumsum(np.exp(1j*pi*u*u))*h])[::10]
best=0
for k in range(0,len(S),50): best=max(best,np.abs(S-S[k]).max())
print(f"   {best:.4f}")
print("    int_1^b, b>1: sup",np.abs(np.cumsum(np.exp(1j*pi*u[u>1]**2))*h).max()," (claim <= 1/pi =",1/pi,")")

print("(c) (5.3) for U with r = -8..40, and the two-sided identity of Corollary 9 for r > L")
size=512; t=np.arange(size)/size; L=5; D=sum(e(k*t) for k in range(-L,L+1)).real
deg=30; c=rng.normal(size=deg+1)+1j*rng.normal(size=deg+1); f=sum(c[k]*e(k*t) for k in range(deg+1))
S1=lambda m: 0 if m<0 else c[:min(m,deg)+1].sum()
err=max(abs((f*e(-r*t)*D).mean()-(S1(r+L)-S1(r-L-1))) for r in range(-8,41)); print("   error (5.3):",err)
d={k:rng.normal()+1j*rng.normal() for k in range(-deg,deg+1)}; g=sum(d[k]*e(k*t) for k in d); gm=sum(d[k]*e(-k*t) for k in d)
T1=lambda m: sum(d[k] for k in d if abs(k)<=m)
err=max(abs(((g+gm)*e(-r*t)*D).mean()-(T1(r+L)-T1(r-L-1))) for r in range(L+1,41)); print("   error two-sided, r>L:",err)
bad=[r for r in range(0,L+1) if abs(((g+gm)*e(-r*t)*D).mean()-((T1(r+L)-(T1(r-L-1) if r-L-1>=0 else 0))))>1e-9]; print("   r in 0..L for which it fails (so r > L is needed):",bad)

print("(d) Remark 10: f = e(r.)chi in A, |f| <= 1, int f e(-r.) H = 1/3, while sup_k |S_k f(1)| grows with L")
for L in (4,16,64,256):
    size=64*L; t=np.arange(size)/size; D=sum(e(k*t) for k in range(-L,L+1)).real; XL=np.abs(D).mean()
    sg=np.fft.fft(np.sign(D))/size; k=np.fft.fftfreq(size,1/size).round().astype(int)
    V=2*np.maximum(0,1-np.abs(k)/(2*L))-np.maximum(0,1-np.abs(k)/L)
    ch=V*sg/3; chi=np.fft.ifft(ch)*size; o=np.argsort(k); ps=np.abs(np.cumsum(ch[o])).max()
    print(f"   L={L:4d}: X_L={XL:.3f} max|chi|={np.abs(chi).max():.4f} int chi H={(chi*D/XL).mean().real:.6f}  2/X_L={2/XL:.3f}  sup_k|S_k f(1)|={ps:.3f}")
