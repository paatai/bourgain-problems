#!/usr/bin/env python3
"""Audit 2: Proposition 6, every estimate of the proof compared with the numerical solution of the
finite system (2.3).  Own code (DOP853, common phase 6p1^2-3p2 removed by a gauge change).

X'' is computed in two ways: directly from the right-hand side (X' = sum (2r-1) Y_r, differentiated
with the product rule and the ODE), and from the operator formula (2.11).
"""
import numpy as np, sys, time
from scipy.integrate import solve_ivp

def unpack(y, J):
    c = y[:4 * J + 1] + 1j * y[4 * J + 1:]
    return c[:J + 1], c[J + 1:2 * J + 1], c[2 * J + 1:3 * J + 1], c[3 * J + 1:]

def rhs_c(z, B, C, D, J, nu, p1):
    Gam = B * C * np.conj(D) ** 2            # Gamma_1..Gamma_J
    vp = lambda w: 4 * np.abs(w) ** 4 - 6 * p1 * np.abs(w) ** 2
    Rz = vp(z) * z
    Rz[1:] += 6 * Gam * z[:-1]
    Rz[:-1] += 6 * np.conj(Gam) * z[1:]
    com = z[1:] * np.conj(z[:-1])
    RB = vp(B) * B + 6 * com * D ** 2 * np.conj(C)
    RC = vp(C) * C + 6 * com * D ** 2 * np.conj(B)
    RD = vp(D) * D + 12 * np.conj(com) * B * C * np.conj(D)
    return -1j * Rz, -1j * RB, -1j * RC, -1j * RD

def diagnostics(z, B, C, D, J, nu, p1, eta):
    dz, dB, dC, dD = rhs_c(z, B, C, D, J, nu, p1)
    Gam = B * C * np.conj(D) ** 2
    dGam = dB * C * np.conj(D) ** 2 + B * dC * np.conj(D) ** 2 + 2 * B * C * np.conj(D) * np.conj(dD)
    r = np.arange(1, J + 1)
    w = Gam * z[:-1] * np.conj(z[1:])
    dw = dGam * z[:-1] * np.conj(z[1:]) + Gam * dz[:-1] * np.conj(z[1:]) + Gam * z[:-1] * np.conj(dz[1:])
    X1 = np.sum((2 * r - 1) * 12 * w.imag); X2 = np.sum((2 * r - 1) * 12 * dw.imag)
    # operator formula
    n = J + 1
    S = np.zeros((n, n), complex); S[np.arange(J), np.arange(1, J + 1)] = np.conj(Gam)
    dS = np.zeros((n, n), complex); dS[np.arange(J), np.arange(1, J + 1)] = np.conj(dGam)
    Sa = S.conj().T
    K = 6 * (S + Sa); V = 6j * (S - Sa); dV = 6j * (dS - dS.conj().T); dK = 6 * (dS + dS.conj().T)
    X = np.diag(np.arange(n)).astype(complex)
    E = np.diag(4 * np.abs(z) ** 4 - 6 * p1 * np.abs(z) ** 2).astype(complex)
    com = lambda A, B_: A @ B_ - B_ @ A
    N = 1j * com(E, V) + dV
    ex = lambda A: np.vdot(z, A @ z).real
    main = 2 * ex(V @ V)
    bterm = ex(X @ (1j * com(K, V)) + (1j * com(K, V)) @ X)
    dterm = ex(X @ N + N @ X)
    nrm = lambda A: np.linalg.norm(A, 2)
    return dict(X=np.sum(np.arange(n) ** 2 * np.abs(z) ** 2), X1=X1, X2=X2, X2op=main + bterm + dterm, main=main, b=bterm, d=dterm,
                Kz=np.linalg.norm(K @ z) ** 2, zJ=abs(z[-1]), Gmin=np.abs(Gam).min(), Gmax=np.abs(Gam).max(), dG=np.abs(dGam).max(),
                nK=nrm(K), nV=nrm(V), ndV=nrm(dV), nE=nrm(E), nN=nrm(N), mean=np.sum(np.arange(n) * np.abs(z) ** 2), mass=np.sum(np.abs(z) ** 2),
                aB=np.abs(np.abs(B) ** 2 - np.abs(C) ** 2).max(),
                cons=max(np.abs(np.abs(B) ** 2 - (1 - np.cumsum((np.abs(z) ** 2)[::-1])[::-1][1:])).max(), np.abs(np.abs(D) ** 2 - (1 + 2 * np.cumsum((np.abs(z) ** 2)[::-1])[::-1][1:])).max()))

def run(J, nu, eta, tend, npts=60, tol=1e-12):
    p1 = nu * (3 * J + eta ** 2)
    z = np.zeros(J + 1, complex); z[0] = eta
    c0 = np.concatenate([z, np.ones(3 * J, complex)])
    y0 = np.concatenate([c0.real, c0.imag])
    def f(t, y):
        zz, B, C, D = unpack(y, J)
        d = np.concatenate(rhs_c(zz, B, C, D, J, nu, p1))
        return np.concatenate([d.real, d.imag])
    ts = np.linspace(0, tend, npts + 1)
    sol = solve_ivp(f, (0, tend), y0, method='DOP853', t_eval=ts, rtol=tol, atol=tol * eta)
    assert sol.success
    return ts, [diagnostics(*unpack(sol.y[:, i], J), J, nu, p1, eta) for i in range(len(ts))], p1

if __name__ == '__main__':
    t0 = time.time()
    print('ratios (numerical value)/(bound of the claim); every entry must be <= 1, except "low" entries which must be >= 1')
    for J in (5, 6, 10, 20, 40, 80):
        for nu in (1, 2):
            eta = 1 / (40 * J); ts, dg, p1 = run(J, nu, eta, J / 80)
            e2 = eta ** 2; get = lambda k: np.array([x[k] for x in dg])
            tt = ts[1:]
            print('J=%3d nu=%d | mass err %.0e, cons.laws err %.0e | dGamma %.3f Gmax-1 %.3f Gmin-1 %.1e | K %.4f V %.4f dV %.3f E %.3f N %.3f | Kz %.4f | (b)>=: %.3f | zJ %.1e | X\'\' two ways diff %.0e | min X\'\'/(64 eta^2) low %.3f | X(t)/(32 eta^2 t^2) low %.3f | X(t*) low %.3f | mean low %.2f | %.0fs' % (
                J, nu, np.abs(get('mass') / e2 - 1).max(), get('cons').max(), get('dG').max() / (218 * J * e2), (get('Gmax') - 1).max() / e2, (get('Gmin') - 1).min(),
                get('nK').max() / 12.01, get('nV').max() / 12.01, get('ndV').max() / (2616 * J * e2), get('nE').max() / (36.01 * J * e2), get('nN').max() / (3481 * J * e2),
                (get('Kz') / (36 * e2 + 73300 * J * e2 ** 2 * ts)).max(), (-get('b') / (58 * J ** 2 * e2 ** 2 + 145 * J * get('zJ') ** 2 + 1e-300)).max(),
                get('zJ').max() / (eta * 0.4081 ** J / (1 - 0.4081)), np.abs(get('X2') / get('X2op') - 1).max(), get('X2').min() / (64 * e2), (get('X')[1:] / (32 * e2 * tt ** 2)).min(), get('X')[-1] / (J * J * e2 / 200), get('mean')[-1] / (J * e2 / 200), time.time() - t0), flush=True)
