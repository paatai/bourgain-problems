"""Own check of the constant in Lemma 7(c): min over |M|=1 (operator norm) and |t|<=1/2 of max_{i=1,2,3}|y^(i)(t)|,
y = (r - 2pt - q t^2) e^t for M = [[p,q],[r,-p]].  Also the determinant that shows y'=y''=y'''=0 => P=0."""
import numpy as np, sympy as sp
t,p,q,r=sp.symbols('t p q r')
P=r-2*p*t-q*t**2
y=P*sp.exp(t)
rows=[sp.expand(sp.simplify(sp.diff(y,t,i)*sp.exp(-t))) for i in (1,2,3)]
A=sp.Matrix([[sp.diff(R,v) for v in (p,q,r)] for R in rows])
print("determinant of (y',y'',y''') e^-t as linear forms in (p,q,r):", sp.simplify(A.det()))
f=sp.lambdify(t,A,'numpy')
best=9
rng=np.random.default_rng(0)
# all M of operator norm 1: sample the sphere of (p,q,r) and normalise by the operator norm
v=rng.normal(size=(200000,3)); 
nrm=np.array([np.linalg.norm([[a,b],[c,-a]],2) for a,b,c in v[:20000]])
v=v[:20000]/nrm[:,None]
for tt in np.linspace(-.5,.5,41):
    y=np.abs(v@np.array(f(tt),float).T)*np.exp(tt)
    best=min(best,y.max(axis=1).min())
print("sampled minimum of max(|y'|,|y''|,|y'''|):",round(float(best),4))
# local refinement
from scipy.optimize import minimize
def g(z):
    M=np.array([[z[0],z[1]],[z[2],-z[0]]]); n=np.linalg.norm(M,2); tt=0.5*np.tanh(z[3])
    return np.abs(np.array(f(tt),float)@(z[:3]/n)).max()*np.exp(tt)
res=min((minimize(g,rng.normal(size=4),method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-10,fatol=1e-12)).fun for _ in range(40)))
print("refined minimum:",round(float(res),5))
