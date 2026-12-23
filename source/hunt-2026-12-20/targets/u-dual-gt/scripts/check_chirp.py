# Sanity check (NOT a proof) of the analytic ingredient of CONSTRUCTOR-3.md:
# h_s(y) = a(y) e(s N y^2/2), a = smooth window on (0,1).
# (1.1) max |h_s^(k)| * sqrt(N) bounded; (1.2) sup of all partial sums bounded, uniformly in N;
# (1.3) Wiener norm of a^m e(sN y^2/2): ~ sqrt(N) for s != 0, bounded for s = 0.
import numpy as np
def step(x):
    x=np.clip(x,0,1); g=lambda t: np.where(t>0,np.exp(-1/np.maximum(t,1e-12)),0.0)
    return g(x)/(g(x)+g(1-x))
def window(y,eps): return step((y-eps)/eps)*step((1-eps-y)/eps)
def partial_sup(c,ks,G):
    # sup over K and over a grid of |sum_{k<=K} c_k e(ky)|, blockwise to save memory
    y=np.arange(G)/G; best=0.0; S=np.zeros(G,complex)
    for ck,k in zip(c,ks):
        S+=ck*np.exp(2j*np.pi*((k*np.arange(G))%G)/G); best=max(best,np.abs(S).max())
    return best
for eps in (0.05,0.01):
    for N in (100,400,1600):
        M=16*3*N if 16*3*N>4096 else 4096
        y=np.arange(M)/M; a=window(y,eps)
        for s in (1,-2,3):
            c=np.fft.fft(a*np.exp(1j*np.pi*s*N*y*y))/M
            ks=np.fft.fftfreq(M,1/M).astype(int); o=np.argsort(ks); c=c[o]; ks=ks[o]
            sel=np.abs(ks)<=2*abs(s)*N+200
            sup=partial_sup(c[sel],ks[sel],2048) if N<=400 or s==1 else float('nan')
            print(f"eps {eps} N {N:5d} s {s:2d}: max|c|*sqrt(N) {np.abs(c).max()*N**.5:.3f}  A-norm/sqrt(N) {np.abs(c).sum()/N**.5:.3f}  sup partial sums {sup:.3f}",flush=True)
    for m in (2,3):
        print(f"eps {eps}: A-norm of a^{m}: {np.abs(np.fft.fft(a**m)/M).sum():.3f},  int a^2 = {np.mean(a*a):.4f}")
