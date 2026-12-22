# AI-generated (Cursor agent, audit of P185).  Independent code, not derived from the constructor's scripts.
#
# Statistical UPPER bounds for the zero-energy Lyapunov exponent of the model of arXiv:1206.1362,
#     V_j = g ( cos 2 pi x_j - cos 2 pi x_{j+1} ),   x_j = (T^j x)_r,  T = skew shift on T^r, first coordinate rotated by omega.
#
# (i)   Subadditivity:  L_omega(g) <= L_n := (1/n) E log||M_n||  for every n.
# (ii)  Range:  ||[[-v,-1],[1,0]]|| = exp(arcsinh(|v|/2)),  |v| <= 2g,  so 0 <= (1/n) log||M_n|| <= b := arcsinh(g).
# (iii) Hoeffding, N independent samples, failure probability 1e-9:  L_n <= mean + b sqrt(ln(1e9)/(2N)).
# (iv)  Rounding.  Orbits are exact (integers mod 2^64); omega (computed with 60 digits) and the start are rounded to multiples of 2^-64.
#       The computed product satisfies  M'_j = A_j M'_{j-1} + D_j,  ||D_j|| <= EPS ||M'_{j-1}||,
#       EPS = 1e-14 (1+g) + 4 pi g 2^-64 (C(n,r)+...+C(n,1)+1)   (cosine, argument reduction, products; shift of the phases).
#       ||M_n M_j^{-1}|| <= ||M_n|| ||M_j||, so the relative error of M'_n is <= eta_n := 1.1 EPS sum_{0<=j<n} ||M'_j||^2 as long as eta_n <= 0.011.
#       At the first step k with eta > 0.01 the product is frozen and log||M_n|| is replaced by the upper bound
#       log||M_k|| + sum_{j>k} arcsinh(|v_j|/2).   2 eta/n is added to every sample.   So every sample is an upper bound for the exact value.
# The numbers are upper bounds with failure probability 1e-9 per line if the pseudo-random generator behaves like a random one.  Not a proof.
import numpy as np, mpmath as mp, math, time
from numba import njit
TP=2*math.pi/2.0**64
@njit
def splitmix(s):
    s=(s+np.uint64(0x9E3779B97F4A7C15)); z=s
    z=(z^(z>>np.uint64(30)))*np.uint64(0xBF58476D1CE4E5B9); z=(z^(z>>np.uint64(27)))*np.uint64(0x94D049BB133111EB)
    return s,z^(z>>np.uint64(31))
@njit
def run(r,om,g,n,N,seed,EPS):
    # r=2,3,..: skew shift on T^r;  r=0: independent uniform phases.  returns mean, variance, max, fraction of frozen samples
    s=np.uint64(seed); m1=0.0; m2=0.0; mx=0.0; fr=0; X=np.zeros(8,np.uint64)
    last=max(r,1)-1
    for i in range(N):
        for k in range(max(r,1)): s,X[k]=splitmix(s)
        a=1.0;b=0.0;c=0.0;d=1.0;S=2.0;ext=0.0;frozen=False
        cx=math.cos(TP*float(X[last]))
        for j in range(n):
            if r==0: s,X[0]=splitmix(s)
            else:
                for k in range(last,0,-1): X[k]=X[k]+X[k-1]
                X[0]=X[0]+om
            cy=math.cos(TP*float(X[last])); t=-g*(cx-cy); cx=cy
            if frozen: ext+=math.asinh(0.5*abs(t)); continue
            a,b,c,d=t*a-c,t*b-d,a,b
            h2=a*a+b*b+c*c+d*d; S+=h2
            if 1.1*EPS*S>0.01: frozen=True; fr+=1
        h2=a*a+b*b+c*c+d*d                      # det = 1:  ||M||^2 = (h2+sqrt(h2^2-4))/2
        v=(0.5*math.log(0.5*(h2+math.sqrt(max(h2*h2-4.0,0.0))))+ext+2.2*EPS*S)/n
        m1+=v; m2+=v*v; mx=max(mx,v)
    m1/=N; return m1,m2/N-m1*m1,mx,fr/N
mp.mp.dps=60
def frac64(x): return np.uint64(int(mp.nint((x%1)*mp.mpf(2)**64))%2**64)
phi=(mp.sqrt(5)-1)/2
OM=(("golden",phi),("1/(50+golden)",1/(50+phi)),("1/(1000+golden)",1/(1000+phi)),("0",mp.mpf(0)))
def eps(r,n,g): return 1e-14*(1+g)+4*math.pi*g*2.0**-64*sum(math.comb(n,k) for k in range(max(r,1)+1))
if __name__=="__main__":
    print("columns: n, N, mean of (1/n)log||M_n|| (upper version), upper bound for L | 1/4 log(1+g^2), 1/2 log(1+g^2) | verdict | max sample/b, frozen fraction")
    run(2,np.uint64(1),0.3,5,10,1,2e-14)
    plan={0.3:(400,3*10**6),0.5:(200,4*10**6),0.8:(120,6*10**6),1.0:(80,8*10**6),2.0:(40,8*10**6)}
    for r in (2,3,0):
        for g in (0.3,0.5,0.8,1.0,2.0):
            n,N=plan[g]; b=math.asinh(g); EPS=eps(r,n,g)
            for name,om in (OM if r else (("iid phases",0.0),)):
                t0=time.time(); m,v,mx,fr=run(r,frac64(mp.mpf(om)),g,n,N,1000*r+int(10*g),EPS)
                ub=m+(b+0.01)*math.sqrt(math.log(1e9)/(2*N)); q4=.25*math.log(1+g*g)
                ver="< 1/4 log" if ub<q4 else ("< 1/2 log" if ub<2*q4 else "no conclusion")
                print("r=%d g=%.1f omega=%-15s n=%3d N=%.0e mean=%.5f  L<=%.5f | %.5f %.5f | %-13s | %.3f %.1e  (%.0fs)"%(r,g,name,n,N,m,ub,q4,2*q4,ver,mx/b,fr,time.time()-t0),flush=True)
