# numbers used in the remark on (7.3), and a small exact experiment on the counting step
import math, random
ln2=math.log(2)
for s0,e0 in ((.02,1e-4),(.1,2.5e-3)):
    lc=math.log(math.cosh(2*s0/math.pi)); dA=2*(1+e0)*ln2  # d(A)<= dA*n+2
    rho=2**-15*dA
    print("s0",s0,"eps0",e0,": log cosh(2s0/pi)=",lc," eps0*log2=",e0*ln2," F/n>=",lc-e0*ln2," beta>=",(lc-e0*ln2)/dA,
          " rho/kappa=",rho," K_0 must exceed",2*rho*(1+e0)/(e0-rho)," factor in |B|<=f K d(B):",math.pi/2*dA)
# Chang in exponent 2: rank(cl_tau(J)) tau^2/2 <= D(J||dg): random densities on F_2^m
import numpy as np
rng=np.random.default_rng(3); worst=0
def rank(vs):
    vs=list(vs); r=0
    while vs:
        p=vs.pop()
        if p==0: continue
        r+=1; h=p.bit_length()-1
        vs=[v^p if (v>>h)&1 else v for v in vs]
    return r
for it in range(3000):
    m=random.randint(1,7); N=2**m
    j=rng.exponential(size=N)**random.choice([.5,1,2,4,8]);
    if random.random()<.3: j*= (rng.random(N)<random.choice([.1,.3,.6]))+1e-12
    j/=j.mean(); D=float((j*np.log(np.maximum(j,1e-300))).mean())
    a=j.copy(); h=1
    while h<N:
        for i in range(0,N,2*h):
            x=a[i:i+h].copy(); y=a[i+h:i+2*h].copy(); a[i:i+h]=x+y; a[i+h:i+2*h]=x-y
        h*=2
    a/=N; tau=random.choice([.05,.1,.2,.4,.7])
    S=[i for i in range(N) if abs(a[i])>=tau]; r=rank(S)
    if D>1e-9: worst=max(worst,r*tau*tau/2/D)
print("Chang (exponent 2): max of rank*tau^2/(2D) =",round(worst,4),"(must be <=1)")
