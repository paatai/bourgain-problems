"""
Question (e), exact model.  One observed real mode x (its symplectic partner is hidden and decoupled), two steps with the linear flows
x(t1) = a1 x(0) + s delta,  x(t2) = a2 x(t1);  delta = 'change of the equation'.   y_j = x(t_j) + eps xi_j, x(0) ~ N(0,1).
Case A (contraction, then expansion): a1 = 1/G, a2 = G.    Case B (expansion, then contraction): a1 = G, a2 = 1/G.
Exact:  Hellinger-type distance of the two Gaussian laws of y (shift m delta, covariance S):  sqrt(m^T S^-1 m) |delta|.
Scheme: C_1 = a1 (y0 - eps xi0) + delta + eps xi1,  C_2 = a2 (y1 - eps xi1) + eps xi2;  L, G = L L^T, kappa = -L^T G^-1 dC.
        cost density D = kappa . grad_h log rho~  (div kappa = 0);  its standard deviation is computed exactly (h Gaussian given y is not needed:
        E D^2 under the joint law).
"""
import mpmath as mp
mp.mp.dps = 40
def run(a1, a2, eps):
    m = mp.matrix([0, 1, a2]); v = mp.matrix([1, a1, a1*a2]); S = v*v.T+eps**2*mp.eye(3)
    exact = mp.sqrt((m.T*mp.inverse(S)*m)[0])
    # hidden data h = (xi0, xi1, xi2) at fixed y;  C_1 = a1(y0-eps xi0)+eps xi1 + delta;  C_2 = a2(y1-eps xi1)+eps xi2
    L = mp.matrix([[-eps*a1, eps, 0], [0, -eps*a2, eps]]); G = L*L.T; dC = mp.matrix([1, 0])
    kap = -(L.T*mp.inverse(G)*dC); lam = min(mp.eigsy(G, eigvals_only=True))
    # log rho~ = -x0^2/2 - |xi|^2/2 with x0 = y0-eps xi0:  D = kap . (eps x0 - xi0, -xi1, -xi2)
    sd = mp.sqrt((kap[0]*eps)**2+kap[0]**2+kap[1]**2+kap[2]**2)
    return exact, sd, mp.norm(kap), lam
for eps in (mp.mpf('0.1'),):
    for g in (1, 10, 100, 1000, 10**4):
        for nm, (a1, a2) in (("A 1/G then G", (mp.mpf(1)/g, mp.mpf(g))), ("B G then 1/G", (mp.mpf(g), mp.mpf(1)/g))):
            e, sd, nk, lam = run(a1, a2, eps)
            print(f"eps={mp.nstr(eps,3)} G={g:<6} {nm}: exact size of the change of the law / delta = {mp.nstr(e,8):<12} scheme: sd(D) = {mp.nstr(sd,8):<12} |kappa| = {mp.nstr(nk,6):<10} lambda_min(G) = {mp.nstr(lam,5)}")
