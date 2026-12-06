"""Site return-probability operator R for translation-invariant coined walks on Z^2-type lattices.

Definitions (Bourgain-Grunbaum-Velazquez-Wilkening, arXiv:1302.7286, eqs. (an:def), (R:def), Sec. 2.2):
  P = projection on the site subspace V_0 = span{|0,j>},  U~ = (I-P)U,
  a_n  = P U U~^{n-1} P          (first-return amplitudes),
  mu_n = P U^n P                 (return amplitudes),
  R    = sum_{n>=1} a_n^dag a_n  (so that R(psi) = <psi|R psi> = sum_n ||a_n psi||^2),
  renewal: (I - a^(z)) mu^(z) = I, i.e. a^(z) = I - mu^(z)^{-1}.

Walk: U = S C with S|x,j> = |x+v_j, j>.  In momentum space U(k) = diag(e^{-i k.v_j}) C and
mu_n = int U(k)^n dk/(2pi)^2.  On an M x M grid the trapezoid sum is EXACT for n < M (no wrap-around),
so mu_n (n < M) are computed exactly (up to rounding) by a type-1 NUFFT of the band structure.
"""
import numpy as np

try:
    import finufft
except ImportError:  # pragma: no cover
    finufft = None

# ---------------------------------------------------------------- lattices (shift vectors, lattice coords)
SQUARE = np.array([[1, 0], [0, 1], [-1, 0], [0, -1]])      # coin order (E, N, W, S), paper Sec. 4.2
TRI = np.array([[1, 0], [0, 1], [-1, -1]])                  # oriented triangular lattice, e1+e2+e3 = 0
LATTICES = {"square": SQUARE, "tri": TRI}

# ---------------------------------------------------------------- coins exactly as printed in the paper
CG4 = 0.5 * np.array([[-1, 1, 1, 1], [1, -1, 1, 1], [1, 1, -1, 1], [1, 1, 1, -1]], dtype=complex)
CF4 = 0.5 * np.array([[1, 1, 1, 1], [1, 1j, -1, -1j], [1, -1, 1, -1], [1, -1j, -1, 1j]], dtype=complex)
CG3 = (1 / 3) * np.array([[-1, 2, 2], [2, -1, 2], [2, 2, -1]], dtype=complex)
_w = np.exp(2j * np.pi / 3)
CF3 = (1 / np.sqrt(3)) * np.array([[1, 1, 1], [1, _w, _w.conjugate()], [1, _w.conjugate(), _w]], dtype=complex)
C03 = (1 / np.sqrt(2)) * np.array([[0, 0, np.sqrt(2)], [1, 1, 0], [1, -1, 0]], dtype=complex)


def haar_unitary(d, rng):
    z = (rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    ph = np.diag(r) / np.abs(np.diag(r))
    return q * ph[None, :]


# ---------------------------------------------------------------- exact return amplitudes mu_n, n <= N < M
def moments(C, V, M, N=None, chunk=1 << 19, eps=None):
    """mu_n = P U^n P for n = 0..N (N <= M-1), exact trapezoid on an M x M momentum grid."""
    d = C.shape[0]
    if N is None:
        N = M - 1
    assert N <= M - 1
    if eps is None:
        eps = max(1e-12, 4e-16 * (2 * N + 1))
    ks = 2 * np.pi * np.arange(M) / M
    K1, K2 = np.meshgrid(ks, ks, indexing="ij")
    K1 = K1.ravel()
    K2 = K2.ravel()
    acc = np.zeros((d * d, 2 * N + 1), dtype=complex)
    for s in range(0, K1.size, chunk):
        k1 = K1[s:s + chunk]
        k2 = K2[s:s + chunk]
        ph = np.exp(-1j * (np.outer(k1, V[:, 0]) + np.outer(k2, V[:, 1])))   # (K,d)
        Uk = ph[:, :, None] * C[None, :, :]                                   # (K,d,d)
        lam, vec = np.linalg.eig(Uk)
        vinv = np.linalg.inv(vec)
        t = np.angle(lam)                                                      # (K,d)
        # weight of atom (k,b): vec[:, :, b] (x) vinv[:, b, :]
        W = vec[:, :, None, :] * np.transpose(vinv, (0, 2, 1))[:, None, :, :]  # (K,i,j,b)
        W = np.transpose(W, (1, 2, 0, 3)).reshape(d * d, -1)                 # (d*d, K*d)
        x = t.reshape(-1)
        if finufft is not None:
            acc += finufft.nufft1d1(x, np.ascontiguousarray(W), 2 * N + 1, isign=1, eps=eps)
        else:
            n = np.arange(-N, N + 1)
            acc += W @ np.exp(1j * np.outer(x, n))
    acc /= M * M
    mu = acc[:, N:].T.reshape(N + 1, d, d)        # modes n = 0..N
    return mu


def moments_1d(C, disp, M, sub=None):
    """1D walk U(k) = diag(e^{-i k s_j}) C on Z with integer displacements s_j; returns P' U^n P' for the
    subspace span{|0,j>: j in sub}, n = 0..N with N = (M-1)//max|s| (exact trapezoid, no aliasing)."""
    d = C.shape[0]
    disp = np.asarray(disp)
    sub = list(range(d)) if sub is None else list(sub)
    N = (M - 1) // max(1, int(np.abs(disp).max()))
    eps = max(1e-12, 4e-16 * (2 * N + 1))
    ks = 2 * np.pi * np.arange(M) / M
    Uk = np.exp(-1j * np.outer(ks, disp))[:, :, None] * C[None]
    lam, vec = np.linalg.eig(Uk)
    vinv = np.linalg.inv(vec)
    x = np.angle(lam).reshape(-1)
    s = len(sub)
    W = np.stack([(vec[:, i, :] * vinv[:, :, j]).reshape(-1) for i in sub for j in sub])
    m = finufft.nufft1d1(x, np.ascontiguousarray(W.astype(complex)), 2 * N + 1, isign=1, eps=eps) / M
    return m[:, N:].T.reshape(N + 1, s, s)


def inverse_series(mu):
    """g(z) = mu^(z)^{-1} as a matrix power series (mu_0 = I), by the triangular recursion."""
    N1, d, _ = mu.shape
    g = np.zeros_like(mu)
    g[0] = np.eye(d)
    for n in range(1, N1):
        g[n] = -np.einsum("kij,kjl->il", mu[1:n + 1], g[n - 1::-1][:n], optimize=True)
    return g


def _mm_series(A, B, L):
    """first L coefficients of the product of matrix power series A, B (FFT)."""
    nfft = 1
    while nfft < A.shape[0] + B.shape[0]:
        nfft *= 2
    FA = np.fft.fft(A, n=nfft, axis=0)
    FB = np.fft.fft(B, n=nfft, axis=0)
    return np.fft.ifft(FA @ FB, axis=0)[:L]


def inverse_series_newton(mu):
    """Same as inverse_series, Newton iteration G <- G(2I - mu G) with FFT products: O(N log N)."""
    N1, d, _ = mu.shape
    G = np.eye(d, dtype=complex)[None]
    L = 1
    while L < N1:
        L2 = min(2 * L, N1)
        E = _mm_series(mu[:L2], G, L2)
        E = -E
        E[0] += 2 * np.eye(d)
        G = _mm_series(G, E, L2)
        L = L2
    return G


def first_return(mu, newton=True):
    g = inverse_series_newton(mu) if newton else inverse_series(mu)
    a = -g
    a[0] = 0
    return a          # a[n] = a_n, a[0] unused


def R_partial(a):
    """cumulative R_N = sum_{n<=N} a_n^dag a_n, returned for all N."""
    terms = np.einsum("nji,njk->nik", a.conj(), a)
    return np.cumsum(terms, axis=0)


def R_abel(a, r):
    w = r ** (2 * np.arange(a.shape[0]))
    return np.einsum("n,nji,njk->ik", w, a.conj(), a)


# ---------------------------------------------------------------- independent check: absorbed walk in position space
def absorbed_walk(C, V, N):
    """a_n e_j computed literally: psi -> U psi, record P psi, then kill the origin component."""
    d = C.shape[0]
    L = 2 * N + 3
    o = N + 1
    a = np.zeros((N + 1, d, d), dtype=complex)
    for j in range(d):
        psi = np.zeros((d, L, L), dtype=complex)
        psi[j, o, o] = 1.0
        for n in range(1, N + 1):
            phi = np.einsum("ij,jxy->ixy", C, psi)
            for c in range(d):
                phi[c] = np.roll(phi[c], shift=(V[c, 0], V[c, 1]), axis=(0, 1))
            a[n, :, j] = phi[:, o, o]
            phi[:, o, o] = 0
            psi = phi
    return a


def eig_R(R):
    Rh = 0.5 * (R + R.conj().T)
    return np.sort(np.linalg.eigvalsh(Rh))[::-1]
