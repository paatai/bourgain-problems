"""Extra checks: (1) splitting of the double eigenvalue under symmetry-breaking perturbations,
(2) explicit (projective) symmetry operators of the Fourier coins, (3) high-precision 1D values for C_0^3,
(4) truncation level that reproduces the printed table, (5) spectra of R vs R' = sum a_n a_n^dag."""
import sys
import numpy as np
from qwR import *
from symmetries import find_symmetries

np.set_printoptions(precision=6, suppress=True, linewidth=160)
rng = np.random.default_rng(2024)
PARTS = set(sys.argv[1].split(",")) if len(sys.argv) > 1 else {"1", "2", "3", "4", "5"}

print("(1) splitting under C -> C exp(i eps H), H fixed random Hermitian (M=512)")
for name, C, V in ([("CG4", CG4, SQUARE), ("CF4", CF4, SQUARE), ("CG3", CG3, TRI), ("C03", C03, TRI)] if "1" in PARTS else []):
    d = C.shape[0]
    X = rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))
    H = (X + X.conj().T) / 2
    H /= np.linalg.norm(H, 2)
    w, Y = np.linalg.eigh(H)
    for eps in [0.0, 0.003, 0.01, 0.03, 0.1]:
        Ce = C @ (Y @ np.diag(np.exp(1j * eps * w)) @ Y.conj().T)
        ev = eig_R(R_partial(first_return(moments(Ce, V, M=512)))[-1])
        gaps = np.diff(ev[::-1])
        print("   %s eps=%.3f eig=%s  min gap=%.2e  min gap/eps=%s" % (name, eps, np.round(ev, 5), gaps.min(),
              "%.3f" % (gaps.min() / eps) if eps > 0 else "-"))

print("\n(2) explicit symmetry operators found for CF4 (square) and CF3 (tri): Q on V_0, lambda, theta (units of pi)")
for name, C, V in ([("CF4", CF4, SQUARE), ("CF3", CF3, TRI)] if "2" in PARTS else []):
    syms = find_symmetries(C, V, starts=6)
    seen = set()
    for Q, anti, p, x in syms:
        if tuple(p) in seen:
            continue
        seen.add(tuple(p))
        d = C.shape[0]
        Qn = Q / Q[np.nonzero(np.abs(Q) > 0.5)][0]
        ph = np.angle(Qn[np.abs(Qn) > 0.5]) / np.pi
        print("   %s perm=%s anti=%s  Q phases/pi (col order)=%s  theta/pi=%s  lambda phase/pi=%.3f"
              % (name, list(map(int, p)), anti, np.round(ph, 3), np.round(x[d:d + 2] / np.pi, 3), (x[d + 2] / np.pi) % 2))

print("\n(3) 1D walk with coin [[1,1],[-1,1]]/sqrt2: site R and state return of |0,up>, large N (scalar series)")
for M in ([2 ** 12, 2 ** 14, 2 ** 16] if "3" in PARTS else []):
    ks = 2 * np.pi * np.arange(M) / M
    Cd = np.array([[1, 1], [-1, 1]]) / np.sqrt(2)
    # mu_n(up,up) = mean_k [U(k)^n]_{00} via eigen-decomposition and FFT over k (exact for n < M)
    Uk = np.exp(-1j * np.outer(ks, [1, -1]))[:, :, None] * Cd[None]
    lam, vec = np.linalg.eig(Uk)
    vinv = np.linalg.inv(vec)
    import finufft
    W = (vec[:, 0, :] * vinv[:, :, 0]).T.reshape(-1)          # weights for entry (0,0), atoms over (b,k)
    x = np.angle(lam).T.reshape(-1)
    N = M - 1
    m = finufft.nufft1d1(x, W.astype(complex), 2 * N + 1, isign=1, eps=max(1e-12, 4e-16 * (2 * N + 1)))[N:] / M
    a = first_return(m[:, None, None].copy())
    r = np.cumsum(np.abs(a[:, 0, 0]) ** 2)
    print("   M=%6d  state return(|0,up>) = %.10f   (8/pi - 2 = %.10f)   tail(N/2..N) = %.2e" % (M, r[-1], 8 / np.pi - 2, r[-1] - r[N // 2]))

print("\n(4) truncation N reproducing the printed table (paper: CG4 .6593 .4069 .2878 | CF4 .5517 .3882 .2880 | CG3 .8017 .2411 | C03 .6365 .5462)")
for name in (["CG4", "CF4", "CG3", "C03"] if "4" in PARTS else []):
    a = np.load("/agent/work/qw_doubling/a_%s_M1024.npy" % name)
    Rc = R_partial(a)
    row = []
    for N in [40, 60, 80, 100, 120, 160, 200, 1023]:
        row.append("N=%d:%s" % (N, np.round(eig_R(Rc[N]), 4)))
    print("   ", name, " ".join(row))

print("\n(5) eig R vs eig R' (R' = sum a_n a_n^dag) for random coins (M=256)")
for lat, V, d in ([("square", SQUARE, 4), ("tri", TRI, 3)] if "5" in PARTS else []):
    for t in range(3):
        C = haar_unitary(d, rng)
        a = first_return(moments(C, V, M=256))
        R = R_partial(a)[-1]
        Rp = np.einsum("nij,nkj->ik", a, a.conj())
        print("   %s eigR=%s  eigR'=%s  trR-trR'=%.1e" % (lat, np.round(eig_R(R), 5), np.round(eig_R(Rp), 5), abs(np.trace(R) - np.trace(Rp))))
