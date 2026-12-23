# Independent numerical check of the statement of Theorem 3b (NOT part of the proof, no rigour):
#   2 p(0) E[ g |k + phi_2'| | f(0) = 0 ],  p(0) = (2 pi)^(-1/2),  in the ORIGINAL variables g,a,b,c,d,e,h with the law (6.3) of CONSTRUCTOR.md (plus h),
# phi_2' by the chain rule with a complex step, so none of the reduced formulas (S.1)-(S.8) is used. Quasi Monte Carlo (scrambled Sobol points).
import numpy as np
from scipy.stats import qmc, norm
def phi2(g, a, b, c, d):
    Q = 3*(g+2*d)**2+3*d*d+36*a*a+4*b*b+48*c*c
    return 2*(5*(a*b+c*d)-c*np.sqrt(Q))/Q
res = []
for seed in range(16):
    u = qmc.Sobol(7, seed=seed).random_base2(20); u = np.clip(u, 1e-12, 1-1e-12); z = norm.ppf(u[:, 1:])
    g = np.sqrt(-np.log(1-u[:, 0]))                                       # density 2 g exp(-g^2): |grad f(0)|
    a, b, c = z[:, 0]/8**.5, z[:, 1]/8**.5, z[:, 2]/32**.5
    d, e, h = -g/4+z[:, 3]/32**.5, -a+z[:, 4]/128**.5, -b/2+z[:, 5]/128**.5
    k = -a/g
    dg, da, db, dc, dd = b, c+2*k*b, d-2*k*a, e+3*k*d, h-3*k*c             # derivatives along the nodal line (level 0)
    eps = 1e-30
    dphi = phi2(g+1j*eps*dg, a+1j*eps*da, b+1j*eps*db, c+1j*eps*dc, d+1j*eps*dd).imag/eps
    res.append([2/np.sqrt(2*np.pi)*np.mean(g*np.abs(k+t*dphi)) for t in (0, 1)])
res = np.array(res)
print('phi = 0    : %.6f +- %.6f   (exact 1/(sqrt2 pi) = 0.225079)' % (res[:, 0].mean(), res[:, 0].std()/4))
print('phi = phi_2: %.6f +- %.6f   (certificate: <= 0.1737947)' % (res[:, 1].mean(), res[:, 1].std()/4))
