"""Independent verification of the two certificates found by check_small_analogue.py (no solver, no FFT, explicit error bounds).

Data: m_0..m_D, h_1..h_d, g_{-d}..g_d, b_0..b_D (complex), lam = sqrt(M/N).
Target X = C^M with norm max( max|x_s|, N^{-1/2}|x|_2 ), M > D;  w(f) = ( sum_k m_k fhat(k) s^k )_{s^M = 1}.

(1) ||w : A -> X|| <= max( ||p||_1, lam max|m_k| ),  p = sum_{k<=D} m_k z^{-k} + sum_{k>=1} h_k z^k   (the h-part annihilates A).
    L^1 norm: for a trigonometric polynomial p of degree d and M' equidistant points,
    | ||p||_1 - mean |p| | <= (pi d/M')^2 ||p||_1    (trapezoidal rule, (h^2/8) Var(|p|'), int (|p|'')^- <= int |p''|, Bernstein in L^1).
(2) Every linear extension W : C(T) -> X has  ||W|| >= | sum_{0<=k<=D} (g_k+b_k) m_k | / ( ||g||_inf + (sum_{k<0}|g_k| + sum |b_k|)/lam ).
    Sup norm: ||g||_inf <= max over the M' points / cos(pi d/M')   (M. Riesz).
"""
import numpy as np


def verify(path, lam):
    q = np.load(path)
    m, h, g, b = q["m"], q["h"], q["g"], q["b"]
    D, d = len(m) - 1, len(h)
    assert len(g) == 2 * d + 1 and len(b) == D + 1
    Mp = 512 * d
    x = 2 * np.pi * np.arange(Mp) / Mp
    p = np.exp(-1j * np.outer(x, np.arange(D + 1))) @ m + np.exp(1j * np.outer(x, np.arange(1, d + 1))) @ h
    gv = np.exp(1j * np.outer(x, np.arange(-d, d + 1))) @ g
    l1 = np.abs(p).mean() / (1 - (np.pi * d / Mp) ** 2)
    upper = max(l1, lam * np.abs(m).max())
    sup = np.abs(gv).max() / np.cos(np.pi * d / Mp)
    lower = abs(((g[d:d + D + 1] + b) * m).sum()) / (sup + (np.abs(g[:d]).sum() + np.abs(b).sum()) / lam)
    print(f"{path}: D={D}, lam={lam}: norm on A <= {upper:.6f}; every extension >= {lower:.6f}; quotient >= {lower/upper:.5f}")


if __name__ == "__main__":
    verify("analogue_D12_lam1.5.npz", 1.5)      # e.g. M = 18, N = 8
    verify("analogue_D24_lam2.5.npz", 2.5)      # e.g. M = 25, N = 4
