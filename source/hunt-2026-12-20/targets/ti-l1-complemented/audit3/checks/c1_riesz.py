# Checks of Proposition 8, (4.2), Remark 14(1), 14(3) and Remark 13 with x_j = 3^j.
import itertools, numpy as np, random, math
rng=np.random.default_rng(1)
pw=lambda m: m>0 and (lambda k: 3**k==m and k>=1)(round(math.log(m,3)))
inB=lambda m: m%2==0 or pw(m)
# (a), (b) of Proposition 8 for B = 2Z u {3^j : j>=1}
for n in range(1,10):
    ok=True; vals=set(); cnt=0
    for e in itertools.product((-1,0,1),repeat=n):
        v=sum(c*3**(j+1) for j,c in enumerate(e)); s=sum(e); w=sum(abs(c) for c in e)
        vals.add(v); cnt+=1
        if w and v==0: ok=False
        if s==1 and w>=3 and inB(v): ok=False
    print('Prop 8, n=%d: (a),(b) hold: %s; all sums different: %s'%(n,ok,len(vals)==cnt))
# P_a by FFT
def P(a,N):
    n=len(a); t=2*np.pi*np.arange(N)/N
    K=4*n+4; out=np.zeros(N,complex)
    for l in range(K):
        th=2*np.pi*l/K; R=np.ones(N)
        for j in range(n): R*=1+(a[j]*np.exp(1j*(th+3**(j+1)*t))).real
        out+=np.exp(-1j*th)*R
    return 2*out/K
for n in range(1,8):
    N=4*3**(n+1); worst=0; err=0; bad=0
    for trial in range(20 if n<7 else 4):
        r=np.ones(n) if trial%2==0 else rng.random(n)**0.3
        a=r*np.exp(2j*np.pi*rng.random(n))
        if trial==0: a=np.ones(n,complex)
        f=P(a,N); worst=max(worst,np.abs(f).mean()); c=np.fft.fft(f)/N
        for m in range(-N//2,N//2):
            x=c[m%N]
            if pw(m) and m<=3**n: err=max(err,abs(x-a[round(math.log(m,3))-1]))
            elif inB(m): bad=max(bad,abs(x))
        if trial==0:
            oth=[c[m%N] for m in range(-N//2,N//2) if not(pw(m) and m<=3**n)]
            mx=max(z.real for z in oth); mn=min(z.real for z in oth)
    g=sum(np.exp(1j*3**(j+1)*2*np.pi*np.arange(N)/N) for j in range(n))
    print('n=%d: max ||P_a||_1 = %.4f (<=2), coefficient error %.1e, other points of B %.1e; a=1: other coefficients in [%.4f, %.4f]; ||g||_1=%.4f >= %.4f, ||g||_4^4=%.3f (2n^2-n=%d)'%(n,worst,err,bad,mn,mx,np.abs(g).mean(),math.sqrt(n/2),(np.abs(g)**4).mean(),2*n*n-n))
# Remark 13: R_t on F_2^{k+1}
for k in range(2,9):
    pts=np.array(list(itertools.product((0,1),repeat=k+1))); worst=0; ok=True
    b=np.eye(k+1,dtype=int)
    for _ in range(5):
        t=rng.uniform(-1,1,k); ch=lambda v: (-1.0)**(pts@v)
        R=ch(b[0]).copy()
        for i in range(k): R*=1+t[i]*ch((b[i+1]+b[0])%2)
        worst=max(worst,abs(np.abs(R).mean()-1))
        for v in itertools.product((0,1),repeat=k+1):
            c=(R*ch(np.array(v))).mean(); w=sum(v)
            if w%2==0 and abs(c)>1e-12: ok=False
            if w==1:
                i=v.index(1); 
                if abs(c-(1 if i==0 else t[i-1]))>1e-12: ok=False
    print('Remark 13, k=%d: | ||R_t||_1 - 1 | <= %.1e, spectrum as stated: %s'%(k,worst,ok))
