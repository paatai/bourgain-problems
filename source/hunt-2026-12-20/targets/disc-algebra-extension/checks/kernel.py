# scratch check of the averaged kernel: exact coefficients by enumeration, L1 norm by quadrature, extension/lower bound identities
import itertools, math, numpy as np
from fractions import Fraction
def nu_of(n):
    v=1
    while 2.0**(-v) > n**(-0.5)+1e-15: v+=1
    return v
def moments(nu,pmax):
    # int sin^p dmu, mu density (1/2pi) sin(nu y) F_nu(y)
    M=4096
    y=2*np.pi*np.arange(M)/M
    F=sum((1-abs(k)/nu)*np.exp(1j*k*y) for k in range(-nu+1,nu)).real
    d=np.sin(nu*y)*F
    assert F.min()>-1e-12
    tv=np.abs(d).mean()
    return [float((np.sin(y)**p*d).mean()) for p in range(pmax+1)],tv,y,d
for n in range(1,8):
    nu=nu_of(n); N=4**(n+1)
    mom,tv,y,d=moments(nu,n)
    # check moments
    for p in range(0,min(n,nu)+1):
        t=1/(2*nu) if p==1 else 0
        assert abs(mom[p]-t)<1e-12,(n,p,mom[p])
    assert tv<=1+1e-12
    coef={}
    for eps in itertools.product((-1,0,1),repeat=n):
        k=sum(e*4**(j+1) for j,e in enumerate(eps)); a=sum(map(abs,eps))
        assert k not in coef
        coef[k]=2.0**(1-a)*mom[a] if sum(eps)==-1 else 0.0
    neg={-4**j for j in range(1,n+1)}
    assert all(abs(coef[k]-1/(2*nu))<1e-12 for k in neg)
    mx=max(abs(c) for k,c in coef.items() if k not in neg)
    assert mx<=n**-0.5+1e-12
    assert max(abs(k) for k in coef)<N/3
    # L1 norm
    M=4*N
    if M<=2**20:
        c=np.zeros(M,complex)
        for k,v in coef.items(): c[k%M]+=v
        r=np.fft.ifft(c)*M
        L1=np.abs(r).mean()
        assert L1<=2+1e-9
        # direct formula: average over zeta (fft grid) and y for small n
        print(n,nu,'max other coeff*sqrt n',round(mx*math.sqrt(n),4),'L1',round(L1,4),'nu<=1+log n',nu<=1+math.log(n)+1e-12)
for n in [2,3,4,5,16,17,64,65,1000,10**6,2**16,10**9]:
    assert nu_of(n)<=1+math.log(n)+1e-12
# n0 check
for n in [2**16,2**17,2**20,10**9,10**15]:
    assert n**0.5>=16*(1+math.log(n))
print('min n with sqrt n>=16(1+log n) up to 2^16:', next(m for m in range(3,2**16+1) if m**0.5>=16*(1+math.log(m))))
print('48<49, 14*3=42, 42*4=168, 168*4=672')
