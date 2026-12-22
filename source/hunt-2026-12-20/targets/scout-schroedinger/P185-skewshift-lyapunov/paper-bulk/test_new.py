import numpy as np, math
from scipy.special import jv, zeta
rng=np.random.default_rng(5)
def f1abs2(sp,beta,iota,h,w):
    B=sp*math.sinh(h)
    D=2*B*np.sin(w)+2*h+iota
    th=2*sp*math.cosh(h)*np.cos(w)-2*w+beta
    return math.exp(-2*h-iota)*(4*np.sinh(D/2)**2+4*np.cos(th/2)**2)
def minline(sp,beta,iota,h,h0):
    sig=(h+iota/2)/(sp*math.sinh(h)); w1=-math.asin(sig); w2=math.pi+math.asin(sig)
    loc=np.concatenate([np.linspace(-1,1,20001)*3/sp**0.5,np.linspace(-1,1,20001)*5*h0,np.linspace(-1,1,20001)*h0**2])
    w=np.concatenate([np.linspace(0,2*np.pi,20001),w1+loc,w2+loc])
    return math.sqrt(np.min(f1abs2(sp,beta,iota,h,w)))
# test 1: one of three heights is good
worst=9
for _ in range(1500):
    sp=rng.uniform(14,60); h0=min(1e-2,0.1/sp)*10**(-rng.uniform(0,3)); iota=h0**3*rng.uniform(0,1)
    if rng.random()<0.7:
        # adversarial beta: make height h0 or 2h0 bad exactly
        h=rng.choice([1,2,3])*h0; sig=(h+iota/2)/(sp*math.sinh(h))
        Phi=2*sp*math.cosh(h)*math.sqrt(1-sig**2)+2*math.asin(sig)
        beta=math.pi+rng.choice([-1,1])*Phi+ rng.normal()*0.3*sp*h0**2
    else: beta=rng.uniform(0,2*np.pi)
    m=[minline(sp,beta,iota,k*h0,h0) for k in (1,2,3)]
    worst=min(worst,max(m)/(0.5*sp*h0**2))
print('test1: min over samples of max_h min_Gamma |f_1| / (s h0^2/2) =',worst)
# also test the identity (7.5)
for _ in range(3):
    sp=rng.uniform(5,40); phi0=rng.uniform(0,6); k=rng.uniform(.5,1)*np.exp(1j*rng.uniform(0,6)); tau=rng.uniform(0,.5); G=rng.uniform(0,6)
    z=G+1j*tau; ze=sp*np.cos(z+phi0); f=np.exp(1j*ze)+k*np.exp(2j*z-1j*ze)
    print('identity',abs(f)**2/f1abs2(sp,2*phi0-np.angle(k),-math.log(abs(k)),tau,G+phi0)-1)
# test 2: means and Bessel series
def series(S,beta,iota=0,K=4000):
    k=np.arange(1,K+1); return -np.sum(np.exp(-k*iota)*jv(2*k,2*k*S)*np.cos(k*beta)/k)
def Kbound(S): return zeta(1.5)/math.sqrt(math.pi)*S**-.5*(1-S**-2)**-.5
for _ in range(6):
    S=rng.uniform(12,40); beta=rng.uniform(0,6.28); iota=0.0
    w=(np.arange(4000000)+.5)*2*np.pi/4000000
    num=np.mean(0.5*np.log(4*np.cos(S*np.cos(w)-w+beta/2)**2))
    k=np.arange(1,20001); maj=np.sum(np.abs(jv(2*k,2*k*S))/k)
    print('S=%.3f mean=%.6f series=%.6f  sum|J|/k=%.5f bound=%.5f  1.5/sqrt(S)=%.5f'%(S,num,series(S,beta),maj,Kbound(S),1.5/math.sqrt(S)))
# test 3: M_iota(h) between the bounds
for _ in range(4):
    sp=rng.uniform(12,30); beta=rng.uniform(0,6.28); iota=10**rng.uniform(-8,-2); h=10**rng.uniform(-4,-1)
    w=(np.arange(1000000)+.5)*2*np.pi/1000000
    M=np.mean(0.5*np.log(f1abs2(sp,beta,iota,h,w)*math.exp(2*h+iota)))
    M0=iota/2+series(sp,beta,iota); M1=np.mean(0.5*np.log(f1abs2(sp,beta,iota,1.0,w)*math.exp(2+iota)))
    print('lower %.5f <= M=%.5f <= upper %.5f ; M1=%.3f<= %.3f'%(series(sp*math.cosh(h),beta),M,(1-h)*M0+h*M1,M1,1.2*sp+2))
