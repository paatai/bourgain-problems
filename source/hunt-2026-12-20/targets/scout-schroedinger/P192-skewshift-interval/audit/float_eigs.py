"""Audit of P192, floating point only (no proof value).

Eigenvalues of h_phi = -d^2/ds^2 + mu cos(s^2+phi) on L^2(R), with a method that has nothing in common with the
author's programs: Legendre-Galerkin finite elements of high order on [0,S], even part (natural condition at 0) and
odd part (Dirichlet at 0) separately, Neumann or Dirichlet condition at S (both are printed, they bracket the tail).
"""
import numpy as np
from numpy.polynomial import legendre as Leg
from scipy.linalg import eigh_tridiagonal, eigh
from scipy.sparse import lil_matrix, csc_matrix
from scipy.sparse.linalg import eigsh

MU = 4.5


def elements(S):
    # element ends: length ~ min(0.5, 2.5/s), so that s^2 changes by a few units inside one element
    t = [0.0]
    while t[-1] < S:
        s = t[-1]
        t.append(min(S, s + min(0.5, 2.0 / max(s, 1e-9))))
    return np.array(t)


def assemble(phi, S=20.0, p=14, mu=MU):
    """stiffness+potential and mass matrices in the integrated Legendre basis"""
    t = elements(S)
    ne = len(t) - 1
    xg, wg = Leg.leggauss(p + 16)
    # 1D reference shape functions on [-1,1]: N0=(1-x)/2, N1=(1+x)/2, bubbles (P_{k}-P_{k-2})/sqrt(4k-2), k=2..p
    N = [0.5 * (1 - xg), 0.5 * (1 + xg)]
    dN = [-0.5 * np.ones_like(xg), 0.5 * np.ones_like(xg)]
    for k in range(2, p + 1):
        ck = np.zeros(k + 1); ck[k] = 1
        cm = np.zeros(k - 1); cm[k - 2] = 1
        f = 1 / np.sqrt(4 * k - 2)
        N.append(f * (Leg.legval(xg, ck) - Leg.legval(xg, cm)))
        dN.append(f * (2 * k - 1) * Leg.legval(xg, np.eye(k)[k - 1]))
    N = np.array(N); dN = np.array(dN)
    ndof = ne + 1 + ne * (p - 1)
    A = lil_matrix((ndof, ndof)); B = lil_matrix((ndof, ndof))
    for e in range(ne):
        h = t[e + 1] - t[e]
        s = t[e] + 0.5 * h * (xg + 1)
        v = mu * np.cos(s * s + phi)
        loc = (dN * wg) @ dN.T * (2 / h) + (N * (wg * v)) @ N.T * (h / 2)
        mas = (N * wg) @ N.T * (h / 2)
        idx = [e, e + 1] + list(range(ne + 1 + e * (p - 1), ne + 1 + (e + 1) * (p - 1)))
        for a, ia in enumerate(idx):
            for b, ib in enumerate(idx):
                A[ia, ib] += loc[a, b]; B[ia, ib] += mas[a, b]
    return A.tocsc(), B.tocsc(), ne


def eigs(phi, S=20.0, p=14, mu=MU, bc='N', k=3):
    A, B, ne = assemble(phi, S, p, mu)
    n = A.shape[0]
    out = []
    for par in ('even', 'odd'):
        drop = set()
        if par == 'odd': drop.add(0)
        if bc == 'D': drop.add(ne)
        keep = np.array([i for i in range(n) if i not in drop])
        a = A[keep][:, keep]; b = B[keep][:, keep]
        w = eigsh(a, k=k, M=b, sigma=-mu - 0.5, which='LM', return_eigenvectors=False)
        out.append(np.sort(w))
    return out


if __name__ == '__main__':
    import sys, time
    t0 = time.time()
    for phi in (3.597, 3.985):
        for S in (20.0, 26.0):
            for p in (10, 14):
                for bc in 'DN':
                    ev, od = eigs(phi, S, p, bc=bc)
                    print(f"phi={phi} S={S} p={p} bc={bc} even {ev} odd {od}  {time.time()-t0:.1f}s", flush=True)
