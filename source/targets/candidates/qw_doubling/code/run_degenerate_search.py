"""Are the degenerate coins near C_F^4 and C_F^3 symmetric?
Start from C0 exp(i eps H) with a random Hermitian H, Newton-project onto the set where the pair of eigenvalues
of R_N (N = M-1) continuing the doubled pair of R(C0) is exactly degenerate (3 real equations, minimum-norm steps
in the d^2 Hermitian directions), then search the projected coin C* for symmetries of the Lemma A type
(point group x coin phases x gauge, unitary or antiunitary) and report the multiplicity pattern they force.
If C* has a double eigenvalue but no forcing symmetry, degenerate coins without symmetry exist near C0."""
import sys
import numpy as np
from scipy.optimize import least_squares
from qwR import *
from symmetries import point_group_perms, verify, build_Q, _residual

M = int(sys.argv[1]) if len(sys.argv) > 1 else 256
ntr = int(sys.argv[2]) if len(sys.argv) > 2 else 3
eps0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.05
h = 1e-5


def herm_basis(d):
    B = []
    for i in range(d):
        E = np.zeros((d, d), dtype=complex); E[i, i] = 1; B.append(E)
    for i in range(d):
        for j in range(i + 1, d):
            E = np.zeros((d, d), dtype=complex); E[i, j] = E[j, i] = 1 / np.sqrt(2); B.append(E)
            E = np.zeros((d, d), dtype=complex); E[i, j] = 1j / np.sqrt(2); E[j, i] = -1j / np.sqrt(2); B.append(E)
    return B


def expi(H, t=1.0):
    w, Y = np.linalg.eigh(H)
    return Y @ np.diag(np.exp(1j * t * w)) @ Y.conj().T


def Rof(C, V):
    R = R_partial(first_return(moments(C, V, M=M)))[-1]
    return 0.5 * (R + R.conj().T)


def splitting(C, V, Y0):
    """traceless part of R on the spectral subspace continuing span(Y0), in a Loewdin frame (smooth in C)."""
    R = Rof(C, V)
    w, Y = np.linalg.eigh(R)
    idx = np.sort(np.argsort(np.linalg.norm(Y0.conj().T @ Y, axis=0))[-2:])
    P = Y[:, idx] @ Y[:, idx].conj().T
    X = P @ Y0
    s, U = np.linalg.eigh(X.conj().T @ X)
    Yf = X @ U @ np.diag(s ** -0.5) @ U.conj().T
    B = Yf.conj().T @ R @ Yf
    return np.array([(B[0, 0] - B[1, 1]).real / 2, B[0, 1].real, B[0, 1].imag]), w


def phase_candidates(C, V, p, anti, starts=40, rng=None):
    """least-squares solutions of the phase equations of symmetries.py, without the strict modulus test."""
    rng = np.random.default_rng(0) if rng is None else rng
    d = C.shape[0]
    Cc = C.conj() if anti else C
    eqs = [(p[j], p[k], j, np.angle(C[p[j], p[k]]) - np.angle(Cc[j, k]))
           for j in range(d) for k in range(d) if abs(Cc[j, k]) > 1e-12]
    out = []
    for _ in range(starts):
        r = least_squares(_residual, rng.uniform(-np.pi, np.pi, d + 3), args=(eqs, d, V),
                          xtol=1e-15, ftol=1e-15, gtol=1e-15)
        out.append(r.x)
    return out


def symmetry_report(C, V, tol=1e-7):
    """symmetries (perm, anti, residual, Q) with residual < tol, and the smallest residual
    max|Q D_theta C' Q^-1 - lambda C| among the rejected nontrivial (perm, anti) pairs."""
    d = C.shape[0]
    found, near = [], np.inf
    for p in point_group_perms(V):
        for anti in (False, True):
            Cc = C.conj() if anti else C
            trivial = (not anti) and np.all(p == np.arange(d))
            mism = np.abs(np.abs(Cc) - np.abs(C[np.ix_(p, p)])).max()
            if mism > 1e-6:
                if not trivial:
                    near = min(near, mism)
                continue
            res = [(verify(C, V, x, p, anti), x) for x in phase_candidates(C, V, p, anti)]
            r, x = min(res, key=lambda t: t[0])
            if r < tol:
                found.append((p.copy(), anti, r, build_Q(x, p, d)))
            elif not trivial:
                near = min(near, r)
    return found, near


def forced_pattern(found, d, tol=1e-6, rng=np.random.default_rng(5)):
    basis = []
    for i in range(d):
        E = np.zeros((d, d), dtype=complex); E[i, i] = 1; basis.append(E)
    for i in range(d):
        for j in range(i + 1, d):
            E = np.zeros((d, d), dtype=complex); E[i, j] = E[j, i] = 1; basis.append(E)
            E = np.zeros((d, d), dtype=complex); E[i, j] = 1j; E[j, i] = -1j; basis.append(E)
    rows = []
    for _, anti, _, Q in found:
        Qi = np.linalg.inv(Q)
        cols = [np.concatenate([(Q @ (E.conj() if anti else E) @ Qi - E).real.ravel(),
                                (Q @ (E.conj() if anti else E) @ Qi - E).imag.ravel()]) for E in basis]
        rows.append(np.array(cols).T)
    A = np.vstack(rows)
    _, s, vt = np.linalg.svd(A)
    null = vt[np.sum(s > tol):]
    R = sum(rng.standard_normal() * sum(c * E for c, E in zip(v, basis)) for v in null)
    w = np.sort(np.linalg.eigvalsh(R))
    mult, cnt = [], 1
    for i in range(1, d):
        if abs(w[i] - w[i - 1]) < 1e-6:
            cnt += 1
        else:
            mult.append(cnt); cnt = 1
    mult.append(cnt)
    return tuple(sorted(mult, reverse=True)), len(null)


def project(C, V, Y0, HB, maxit=12):
    """damped Newton (minimum-norm steps, step halving) onto the set where the pair continuing span(Y0)
    is degenerate."""
    f, w = splitting(C, V, Y0)
    fs = [np.linalg.norm(f)]
    for it in range(maxit):
        if np.linalg.norm(f) < 1e-11:
            break
        J = np.array([(splitting(C @ expi(E, h), V, Y0)[0] - f) / h for E in HB]).T
        step = sum(c * E for c, E in zip(np.linalg.lstsq(J, -f, rcond=None)[0], HB))
        for _ in range(6):
            Cn = C @ expi(step)
            fn, wn = splitting(Cn, V, Y0)
            if np.linalg.norm(fn) < np.linalg.norm(f):
                break
            step = step / 2
        C, f, w = Cn, fn, wn
        fs.append(np.linalg.norm(f))
    return C, w, fs


def report(label, C, C_start, V, w, fs):
    d = C.shape[0]
    found, near = symmetry_report(C, V)
    pat, _ = forced_pattern(found, d)
    nontriv = [(list(map(int, p)), anti, "%.1e" % r) for p, anti, r, _ in found
               if anti or not np.all(p == np.arange(d))]
    print("  %s: |C*-C_start| = %.3f  |F| history %s" % (label, np.linalg.norm(C - C_start, 2),
                                                        " ".join("%.1e" % x for x in fs)))
    print("     eig R_N(C*) = %s  min gap %.1e" % (np.round(np.sort(w)[::-1], 6), np.diff(np.sort(w)).min()))
    print("     symmetries of C* (beyond the identity): %s ; forced pattern %s ; smallest residual of a "
          "rejected candidate %.1e" % (nontriv if nontriv else "none", pat, near), flush=True)


def main():
    rng = np.random.default_rng(11)
    for name, C0, V in [("CF4", CF4, SQUARE), ("CF3", CF3, TRI)]:
        d = C0.shape[0]
        HB = herm_basis(d)
        w0, Y = np.linalg.eigh(Rof(C0, V))
        i = np.argmin(np.diff(w0))
        Y0 = Y[:, i:i + 2]
        f0, _ = splitting(C0, V, Y0)
        found0, _ = symmetry_report(C0, V)
        print("%s (M=%d): base coin |F| = %.1e, %d symmetries, forced pattern %s"
              % (name, M, np.linalg.norm(f0), len(found0), forced_pattern(found0, d)[0]), flush=True)
        for t in range(ntr):
            Hr = sum(rng.standard_normal() * E for E in HB)
            Hr /= np.linalg.norm(Hr, 2)
            C, w, fs = project(C0 @ expi(Hr, eps0), V, Y0, HB)
            report("trial %d (start at distance %.2f from %s)" % (t, eps0, name), C, C0, V, w, fs)


if __name__ == "__main__":
    main()
