#!/usr/bin/env python3
"""P257, second audit. Test 4: a real-analytic surface WITHOUT symmetry: the sphere with g = e^{2 psi} g_0,
psi = 0.35 x y + 0.25 z + 0.2 x^3 + 0.15 y z^2 (restricted to S^2).  -Delta_0 phi = E e^{2 psi} phi, Galerkin in spherical harmonics l <= LM.
K_phi = int_Z |kappa_g| ds_g = int_Z |kappa_0 + d_n psi| d ell (round metric); nodal lines by marching squares in (theta, varphi).
Prediction for random waves: K = E Area_g/(2 sqrt2 pi).  Theorem 2 says K/E bounded."""
import numpy as np, scipy.linalg as sl, contourpy, sys, time
from scipy.special import sph_legendre_p_all
LM = int(sys.argv[1]) if len(sys.argv) > 1 else 36
def psi(x, y, z): return .35*x*y + .25*z + .2*x**3 + .15*y*z**2
def gpsi(x, y, z): return np.array([.35*y + .6*x**2, .35*x + .15*z**2, .25 + .3*y*z])
def leg(th):  # arrays P[d][l][m][i], d = 0,1,2 derivatives in theta, orthonormal
    out = np.zeros((3, LM+1, LM+1, len(th)))
    a = sph_legendre_p_all(LM, LM, th, diff_n=2)      # shape (3, n+1, 2m+1, len)
    for m in range(LM+1): out[:, :, m] = a[:, :, m]
    return out
idx = [(l, m, c) for l in range(LM+1) for m in range(l+1) for c in ((0,) if m == 0 else (0, 1))]
nt, npp = LM + 34, 2*LM + 70
x, w = np.polynomial.legendre.leggauss(nt); th = np.arccos(x); ph = 2*np.pi*np.arange(npp)/npp
P = leg(th)[0]
TH, PH = np.meshgrid(th, ph, indexing="ij")
X, Y, Z = np.sin(TH)*np.cos(PH), np.sin(TH)*np.sin(PH), np.cos(TH)
Wt = (w[:, None]*2*np.pi/npp*np.exp(2*psi(X, Y, Z)))
area = Wt.sum()
B = np.empty((nt*npp, len(idx)))
for k, (l, m, c) in enumerate(idx):
    B[:, k] = np.outer(P[l, m], (np.cos(m*ph) if c == 0 else np.sin(m*ph))*(1 if m == 0 else np.sqrt(2))).ravel()
Mm = B.T @ (Wt.ravel()[:, None]*B)
D = np.array([l*(l+1) for l, m, c in idx], float)
# solve M^{-1/2}: generalized problem D a = E M a
E, A = sl.eigh(np.diag(D), Mm)
print("Area_g/(4 pi) =", area/(4*np.pi), " basis", len(idx), " E_1..E_4 =", E[1:5])
g_t = np.linspace(2e-3, np.pi-2e-3, 24*LM+1); g_p = np.linspace(0, 2*np.pi, 48*LM+1)
Q = leg(g_t)
st, ct = np.sin(g_t)[:, None], np.cos(g_t)[:, None]
cm = np.cos(np.outer(np.arange(LM+1), g_p)); sm = np.sin(np.outer(np.arange(LM+1), g_p))
GX, GY, GZ = st*np.cos(g_p), st*np.sin(g_p), ct*np.ones_like(g_p)
gp = gpsi(GX, GY, GZ)
et = np.array([ct*np.cos(g_p), ct*np.sin(g_p), -st*np.ones_like(g_p)]); ep = np.array([-np.sin(g_p)*np.ones_like(st), np.cos(g_p)*np.ones_like(st), 0*GX])
p1, p2 = (gp*et).sum(0), (gp*ep).sum(0)
def interp(F, i, j):
    i0 = np.minimum(i.astype(int), F.shape[0]-2); j0 = np.minimum(j.astype(int), F.shape[1]-2); a, b = i-i0, j-j0
    return (1-a)*(1-b)*F[i0, j0] + a*(1-b)*F[i0+1, j0] + (1-a)*b*F[i0, j0+1] + a*b*F[i0+1, j0+1]
def Kof(coef, conformal=True):
    c = np.zeros((2, LM+1, LM+1))
    for k, (l, m, q) in enumerate(idx): c[q, l, m] = coef[k]*(1 if m == 0 else np.sqrt(2))
    R = np.einsum("dlmt,qlm->dqtm", Q, c, optimize=True)
    ms = np.arange(LM+1)
    f, ft, ftt = [R[d, 0] @ cm + R[d, 1] @ sm for d in range(3)]
    fp, ftp = [(-R[d, 0]*ms) @ sm + (R[d, 1]*ms) @ cm for d in range(2)]
    fpp = -((R[0, 0]*ms**2) @ cm + (R[0, 1]*ms**2) @ sm)
    a, b = ft, fp/st
    H11, H12, H22 = ftt, (ftp - ct/st*fp)/st, fpp/st**2 + ct/st*ft
    n2 = a*a + b*b
    num = H11*b*b - 2*H12*a*b + H22*a*a      # Hess(t,t)|grad|^2
    K = L = 0.
    ht, hp = g_t[1]-g_t[0], g_p[1]
    for q in contourpy.contour_generator(np.arange(len(g_p)), np.arange(len(g_t)), f).lines(0.0):
        j, i = q[:, 0], q[:, 1]
        mi, mj = (i[1:]+i[:-1])/2, (j[1:]+j[:-1])/2
        s = np.sin(g_t[0]+mi*ht)
        dl = np.hypot(np.diff(i)*ht, np.diff(j)*hp*s)
        aa, bb, nn, nu = [interp(F, mi, mj) for F in (a, b, n2, num)]
        g = np.sqrt(np.maximum(aa*aa+bb*bb, 1e-300))
        kap = nu/g**3                         # = - (curvature with respect to the normal grad/|grad|) up to sign: div(grad/|grad|) = -Hess(t,t).../..., sign fixed below
        if conformal:
            dn = (interp(p1, mi, mj)*aa + interp(p2, mi, mj)*bb)/g
            kap = kap + dn                    # Hess_g(t,t) = e^{-2psi}(Hess_0(t,t) + d_n psi |grad|)
            L += (dl*np.exp(psi(s*np.cos(mj*hp), s*np.sin(mj*hp), np.cos(g_t[0]+mi*ht)))).sum()
        else: L += dl.sum()
        K += (np.abs(kap)*dl).sum()
    return K, L
if __name__ == "__main__":
    # check of the program on the round sphere: zonal l=7: K = 2 pi sum |cos theta_k|
    l = 7; co = np.zeros(len(idx)); co[idx.index((l, 0, 0))] = 1
    xs, _ = np.polynomial.legendre.leggauss(l)
    print("check zonal l=7: K =", Kof(co, False)[0], " exact", 2*np.pi*np.abs(xs).sum())
    pred = area/(2*np.sqrt(2)*np.pi)
    print("random-wave prediction K/E =", pred, "   L/sqrtE =", area/(2*np.sqrt(2)))
    t0 = time.time(); res = []
    nmax = int(0.36*len(idx))
    for k in range(1, nmax):
        K, L = Kof(A[:, k]); res.append((E[k], K/E[k], L/np.sqrt(E[k])))
        if time.time()-t0 > 420: break
    r = np.array(res)
    print("number of eigenfunctions", len(r), " largest E", r[-1, 0], " time", round(time.time()-t0))
    edges = np.linspace(0, len(r), 9).astype(int)
    for a, b in zip(edges[:-1], edges[1:]):
        q = r[a:b]; print(f"E in [{q[0,0]:8.2f},{q[-1,0]:8.2f}]  K/E: mean {q[:,1].mean():.4f} min {q[:,1].min():.4f} max {q[:,1].max():.4f}    L/sqrtE: mean {q[:,2].mean():.3f} max {q[:,2].max():.3f}")
    np.save("t4_res.npy", r)
