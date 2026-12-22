# Audit B, script 6: the flux identity of Step 1 on a flat wall: T(h) = int_{S_h} (|d_x u|^2/2 - |d_z u|^2/2 + V) is constant in h.
# Same minimizers as in b3_strip.py (one loop of scale 1/4, 1/eps = 32), refined grids: the deviation from a constant must tend to 0 with the grid.
import numpy as np, b3_strip as S
def run(eps, ppe, j=2):
    keep = {}
    import scipy.optimize as so
    g0f = lambda x: S.blaschke(x, 0.5, 2.0**-j)
    old = S.minimize
    def wrap(*a, **k):
        s = old(*a, **k); keep['s'] = s; return s
    S.minimize = wrap
    r = S.solve(g0f, S.one, 0.5, eps, [0.0], ppe=ppe, maxit=6000)
    S.minimize = old
    nx = int(np.ceil(ppe/eps/8)*8); dx = 1/nx; nz = int(round(0.5/dx)); dz = 0.5/nz; x = np.arange(nx)*dx; z = np.arange(nz+1)*dz
    v = keep['s'].x; U = np.empty((nz+1, nx), complex); U[0] = g0f(x); U[-1] = 1; U[1:-1] = (v[:v.size//2]+1j*v[v.size//2:]).reshape(nz-1, nx)
    ux = (np.roll(U, -1, 1)-U)/dx; uz = (U[1:]-U[:-1])/dz; q = 1-np.abs(U)**2
    tan = np.sum(np.abs(ux)**2, 1)*dx/2; pot = np.sum(q**2, 1)*dx/(4*eps**2); nor = np.sum(np.abs(uz)**2, 1)*dx/2
    t = (tan+pot); T = (t[1:]+t[:-1])/2-nor; Xp = (t[1:]+t[:-1])/2+nor; T = T[1:-1]; Xp = Xp[1:-1]
    print("1/eps %4.0f  points per eps %4.1f  E %.4f  V %.4f  T(h): min %.4f max %.4f median %.4f   max X'(h) %.2f   (max-min of T)/max X' = %.5f" % (1/eps, ppe, r['E'], r['V'], T.min(), T.max(), np.median(T), Xp.max(), (T.max()-T.min())/Xp.max()), flush=True)
if __name__ == "__main__":
    for ppe in (3, 6, 12): run(1/32, ppe)
    for ppe in (3, 6): run(1/64, ppe)
