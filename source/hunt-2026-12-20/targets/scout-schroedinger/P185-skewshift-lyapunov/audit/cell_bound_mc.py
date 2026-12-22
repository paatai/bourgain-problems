# AI-generated (Cursor agent, audit of P185).  Independent check of the grid averages in cell_bound.txt:
# plain Monte Carlo for (1/n) E log||M_n||, original definition T(x,y)=(x+y,y+w), f=cos 2 pi x - cos 2 pi(x+y), w = golden mean, numpy, 4*10^6 samples.
# (The centre average of the grid need not be equal to the integral, but it must be close to it.)
import numpy as np
w = (np.sqrt(5)-1)/2; rng = np.random.default_rng(22122026)
for g,n in [(2.0,30),(1.0,40),(0.8,50),(0.5,80)]:
    m1=m2=0.0; N=0
    for _ in range(8):
        K=500000; x=rng.random(K); y=rng.random(K)
        a=np.ones(K); b=np.zeros(K); c=np.zeros(K); d=np.ones(K)
        for j in range(n):
            v=g*(np.cos(2*np.pi*x)-np.cos(2*np.pi*(x+y)))
            a,b,c,d = -v*a-c, -v*b-d, a, b
            x=(x+y)%1.0; y=(y+w)%1.0
        s=0.5*(np.sqrt((a+d)**2+(b-c)**2)+np.sqrt((a-d)**2+(b+c)**2))
        l=np.log(s)/n; m1+=l.sum(); m2+=(l*l).sum(); N+=K
    mean=m1/N; se=np.sqrt((m2/N-mean**2)/N)
    print("g=%g n=%d golden mean: Monte Carlo mean %.6f +- %.6f (standard error)" % (g,n,mean,se), flush=True)
