# Sanity check (not part of any proof) of the inequality
#   int |G_f|^{7/4} |G|^{1/4} <= C int f^{7/4} |G|^{1/4},  G_f = f + i H f, G = g + i H g, f,g >= 0
# for rough / concentrated f and g.  Theoretical constant in the text: about 50.
import numpy as np
rng=np.random.default_rng(1)
N=2**14
def compl(f):
    F=np.fft.fft(f); m=np.zeros(N); m[0]=1; m[1:N//2]=2; m[N//2]=1
    return np.fft.ifft(F*m)
def rand_f(kind):
    t=np.arange(N)/N
    if kind==0:
        s=np.zeros(N)
        for _ in range(rng.integers(1,8)):
            w=2.0**(-rng.uniform(1,12)); c=rng.uniform(); d=np.abs(((t-c+0.5)%1)-0.5)
            s+=(d<w)*w**(-rng.uniform(0,1.0))
        return s+1e-9
    if kind==1:
        s=np.zeros(N)
        for _ in range(rng.integers(1,8)):
            w=2.0**(-rng.uniform(1,12)); c=rng.uniform(); d=np.abs(((t-c+0.5)%1)-0.5)
            s+=1/(w+d)**rng.uniform(0.1,0.9)
        return s
    if kind==2:
        return np.exp(3*rng.standard_normal(N))
    if kind==3:
        k=rng.integers(2,200); return (np.sin(np.pi*k*t)**2)**rng.uniform(1,10)+1e-9
best=0
for it in range(4000):
    f=rand_f(rng.integers(0,4)); g=rand_f(rng.integers(0,4))
    if rng.uniform()<0.5: f=f*(rng.uniform(size=N)<0.5)
    if rng.uniform()<0.3: g=g*(f<np.quantile(f,rng.uniform(0.3,1)))+1e-9
    Gf=compl(f); G=compl(g)
    r=np.mean(np.abs(Gf)**1.75*np.abs(G)**.25)/np.mean(f**1.75*np.abs(G)**.25)
    best=max(best,r)
print("largest observed ratio:",best)
