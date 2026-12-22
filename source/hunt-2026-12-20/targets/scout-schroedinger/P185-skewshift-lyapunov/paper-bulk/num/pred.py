# next term of l L: -sum_k J_{2k}(2ks) cos(k beta)/k, beta from the closed form (B2) of the limit matrices (checked numerically only)
import re, numpy as np
from scipy.special import jv, gamma, loggamma
rows=[l for l in open('a30.out') if l[0].isdigit()]
def beta(p,q,eps,A,t):
    if (q*t)%1>0.5: t=1-t
    k=int(np.floor(q*t)); rho=q*t-k; s=A/(2*np.sin(np.pi*t)); nu=s*s/(8*np.pi); ell=1/(q*eps)
    r=[r for r in range(q) if (p*r-k)%q==0][0] if q>1 else 0
    chi=-2*np.pi*r*k/q-2*np.pi*rho**2*ell/q
    argb=np.pi+np.imag(loggamma(1j*nu))-np.pi/4+nu*np.log(np.pi*q*q*eps/(2*np.sin(2*np.pi*rho)**2))
    return s,-np.pi/2+2*argb-chi
for l in rows:
    m=re.match(r'(\d+)/(\d+) eps=(\S+) A=(\S+) t=(\S+) E=(\S+) s=(\S+) lL=([\d.]+)\(([\d.]+)\) s2/4=(\S+) diff=(\S+)',l)
    p,q=int(m[1]),int(m[2]); eps,A,t=float(m[3]),float(m[4]),float(m[5]); d,se=float(m[11]),float(m[9])
    s,b=beta(p,q,eps,A,t); k=np.arange(1,4000); pr=-np.sum(jv(2*k,2*k*s)*np.cos(k*b)/k)
    X=s*s*np.sqrt(q*eps)
    print(f"{p}/{q} A={A:.0f} E={float(m[6]):.4f} s={s:.2f} X={X:.2f}  measured {d:+.3f} ({se:.3f})  predicted {pr:+.3f}  bound {1.5/np.sqrt(s):.3f}")
