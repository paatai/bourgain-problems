# "What is not excluded": random letters in Z/p, m ~ log p / log theta : f(0) bounded, f(a) bounded below for most a, small L2 norms
import numpy as np, math
rng=np.random.default_rng(9)
def cloud(p,y,b):
    g=np.arange(p); L=np.zeros(p)
    for yi in y:
        ph=2*np.pi*((yi*g)%p)/p
        s=1+2*sum(math.exp(-b*k*k)*np.cos(k*ph) for k in range(1,8))
        L+=np.log(s)
    d=np.exp(L)           # density on the dual (Z/p)
    f=np.fft.fft(d).real/p
    return f
for p in (10007,100003,1000003):
    for b in (1.0,2.0):
        th=1+2*sum(math.exp(-b*k*k) for k in range(1,8)); th2=1+2*sum(math.exp(-2*b*k*k) for k in range(1,8))
        m=round(math.log(p)/math.log(th))
        y=rng.integers(1,p,size=m); f=cloud(p,y,b)
        mean=th**m/p
        q=np.quantile(f[1:],[0.01,0.05,0.5,0.95])
        print('p=%d b=%.0f m=%d f(0)=%.3f mean=%.2f quantiles(1,5,50,95%%)='%(p,b,m,f[0],mean),np.round(q,3),' mean ||a\'\'||^2=%.4f'%(th2**m/p))
