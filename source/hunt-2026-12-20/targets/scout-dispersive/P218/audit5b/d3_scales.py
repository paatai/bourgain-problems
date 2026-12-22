"""Paper on Theorem D (223a17c6 and cd97b694), Section 5.2: number n of steps, exponents v_m, widths of the strips,
Lemma 8 (products), and the inequalities that need L >= L_0, all in logarithms. d = 1, 2."""
import numpy as np, math
print("alpha   n  (5/4)^n/2^alpha   v_m (m=1..6)                          sum of 3n sigma / s_q")
for al in (.05,.1,.25,.5,.75,.9,.95,.99):
    n=next(k for k in range(1,20) if 1.25**k>=2**(1+al)); v=[2.]
    for m in range(400): v.append(2**-al*(v[-1]-1.2+1.2*1.25**n))
    assert min(v)>=2 and 4<=n<=7 and 1.25**n<=2.5*2**al+1e-12
    print(f"{al:4.2f}  {n:2d}   {1.25**n/2**al:6.3f}         "+' '.join(f'{x:.2f}' for x in v[:6])+f"  limit {v[-1]:.2f}   {3*n*np.pi**2/600:.3f}")

A1=np.arange(1,40.); A2=np.arange(1,4000.)
def logL(m,L,al,d,vq):
    """log of sup_k (1+|k|)^2 varpi_k^6 exp(-sigma.|k|), bounded by the product over ALL sites j of box m (worst case)"""
    tot=0.;fac=0
    for q in range(1,m+1):
        Rq=2.**q*L; Rp=0 if q==1 else 2.**(q-1)*L
        sq=vq[q-1]*Rq**al/100; sg=sq/(100*(m-q+1)**2)
        # sites of ring q, grouped by |j| on a geometric grid (upper value of the group)
        g=np.unique(np.ceil(np.geomspace(max(Rp,1),Rq,25)))
        for lo,hi in zip(g[:-1],g[1:]):
            a=(A1 if sg>5 else A2); J=2+hi
            lp=2*np.log1p(a)+6*np.log1p(a*a*J**(d+1))-sg*a
            mx=lp.max()
            if mx>0:
                num=(2*(hi-lo) if d==1 else 2*(hi**2-lo**2)); tot+=mx*num; fac+=num
    return tot,fac
print("\nLemma 8: log L_m against R_m^(alpha/2), all sites of the box taken as excited")
for d,al,Ls in [(1,.5,(1e20,1e27,1e30)),(1,.8,(1e14,1e17,1e20)),(2,.5,(1e27,1e33)),(2,.8,(1e17,1e21))]:
    n=next(k for k in range(1,20) if 1.25**k>=2**(1+al)); v=[2.]
    for m in range(80): v.append(2**-al*(v[-1]-1.2+1.2*1.25**n))
    for L in Ls:
        out=[]
        bad=[];first=None
        for m in range(1,121):
            t,f=logL(m,L,al,d,v+[v[-1]]*400)
            if t>0 and first is None: first=(m,t)
            if t>(2.**m*L)**(al/2): bad.append((m,t/(2.**m*L)**(al/2)))
        print(f"d={d} alpha={al} L={L:.0e}: first m with log L_m > 0: {first and first[0]}; stages m <= 120 where the bound fails: {[b[0] for b in bad][:6] if bad else 'none'}"
              +(f" (worst ratio {max(b[1] for b in bad):.1e})" if bad else ''))
