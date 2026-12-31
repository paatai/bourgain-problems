# F3: counterexample to the literal last clause of Summary (2): all nonzero vectors of {0,1}^n as letters, b=n+2 : f(0) <= 2
import math, itertools
for n in range(1,40):
    x=2**(n+1)*math.exp(-(n+2)); assert x<1 and 1+x**3/(1-x)<=2
# exact f(0) for n=2,3 (kernel sum up to |x|^2<=9)
for n in (2,3):
    L=[c for c in itertools.product((0,1),repeat=n) if any(c)]; m=len(L); b=n+2; s=0
    for k in itertools.product(range(-2,3),repeat=m):
        if sum(v*v for v in k)<=9 and all(sum(v*l[i] for v,l in zip(k,L))==0 for i in range(n)): s+=math.exp(-b*sum(v*v for v in k))
    mn=min(sum(v*v for v in k) for k in itertools.product(range(-2,3),repeat=m) if any(k) and all(sum(v*l[i] for v,l in zip(k,L))==0 for i in range(n)))
    print(n,m,'f(0)=',s,'smallest |x|^2 in the kernel',mn)
# F2: translates y+H, -2^{n-1}<y<=0, H=[0,2^n-1], contain 2^0..2^{n-1}
for n in range(2,14):
    for y in (-2**(n-1)+1,0): assert all(y<=2**i<=y+2**n-1 for i in range(n))
# F(s)>= s q - log N - 1/2 log(s q) - C for A subset of [1,N], D=q
import numpy as np
rng=np.random.default_rng(1)
for N in (200,1000):
    for t in range(5):
        A=rng.choice(np.arange(1,N+1),size=60,replace=False); q=8.0; M=40*N
        x=2*np.pi*np.arange(M)/M; X=(q/60)*np.cos(np.outer(A,x)).sum(0)
        for s in (0.5,1.0,2.0):
            F=np.log(np.mean(np.exp(s*X))); lo=s*q-0.5-math.log(math.pi*N)-0.5*math.log(s*q)
            assert F>=lo-1e-9
print('ok')
