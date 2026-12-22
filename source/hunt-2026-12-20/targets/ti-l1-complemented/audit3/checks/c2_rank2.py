# Two examples in which the point p of Proposition 7 has rank 2.
import itertools, numpy as np
from scipy.optimize import linprog
# (A) B = {3^i+3^j : 0<=i<j} in Z, x_j = 3^(2j)+3^(2j+1)
Bset={3**i+3**j for i in range(40) for j in range(i+1,40)}
for n in range(1,9):
    ok=True
    for e in itertools.product((-1,0,1),repeat=n):
        v=sum(c*(3**(2*j)+3**(2*j+1)) for j,c in enumerate(e)); s=sum(e); w=sum(map(abs,e))
        if w and v==0: ok=False
        if s==1 and w>=3 and v in Bset: ok=False
    print('A n=%d Prop 8 (a),(b): %s'%(n,ok))
# (B) Gamma = F_2^m, B = {|A|=2}, x_j = {2j,2j+1}; mu = C(rho_r - r^2 delta_0) satisfies (1.1)
r=0.5; f=[r**m-r*r for m in range(60)]; C=1/min(abs(x) for i,x in enumerate(f) if i!=2)
print('B: |hat mu| = C|r^|A| - r^2|, C=%.3f, min off B = %.3f, ||mu|| <= %.3f'%(C,min(abs(C*x) for i,x in enumerate(f) if i!=2),C*(1+r*r)))
rng=np.random.default_rng(3)
for n in range(1,5):
    m=2*n; N=2**m; pts=np.arange(N)
    pop=np.array([bin(k).count('1') for k in range(N)])
    ch=lambda A: 1.0-2.0*(np.array([bin(int(x)&A).count('1') for x in pts])%2)
    Bl=[A for A in range(N) if pop[A]==2]; xs=[(1<<(2*j))|(1<<(2*j+1)) for j in range(n)]
    M=np.array([ch(A) for A in Bl])/N
    for t in range(3):
        a=np.ones(n) if t==0 else (rng.choice([-1.0,1.0],n) if t==1 else rng.uniform(-1,1,n))
        tgt=np.array([a[xs.index(A)] if A in xs else 0.0 for A in Bl])
        # minimise ||F||_1 = mean |F| subject to hat F = target on B
        res=linprog(np.ones(2*N)/N,A_eq=np.hstack([M,-M]),b_eq=tgt,bounds=(0,None),method='highs')
        print('B n=%d a=%s quotient norm %.6f, max|a|=%.4f, ratio %.4f (claimed in [1,2])'%(n,np.round(a,2),res.fun,abs(a).max(),res.fun/abs(a).max()))
