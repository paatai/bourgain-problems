"""The strip |n1-n2|<=4 against the full square: distribution of |psi_t|^2 over the distance from the start, u=12 and 9.1, lam=2.5."""
import numpy as np, scipy.sparse as sp
from common import strip, GOLD, Cheb
def full(N, lam, th1, th2, u):
    n = np.arange(-N, N + 1); D = sp.diags([1., 1.], [-1, 1], shape=(2 * N + 1,) * 2)
    h = lambda t: D + sp.diags(lam * np.cos(2 * np.pi * (n * GOLD + t))); I = sp.identity(2 * N + 1)
    return (sp.kron(h(th1), I) + sp.kron(I, h(th2)) + u * sp.diags(np.eye(2 * N + 1).ravel())).tocsr()
for u, s in ((12., .003), (9.1, 0.), (-12., .003)):
    N, T = 75, 150.; th = .3; n = np.arange(-N, N + 1)
    F = Cheb(full(N, 2.5, th, th + .5 + s, u)); a = np.zeros((2 * N + 1) ** 2, complex); a[N * (2 * N + 2)] = 1; a = F.step(a, T); A = abs(a.reshape(2 * N + 1, -1)) ** 2
    H, n1, n2, idx = strip(N, 4, 2.5, GOLD, th, th + .5 + s, u); b = np.zeros(H.shape[0], complex); b[idx(0, 0)] = 1; b = Cheb(H).step(b, T); B = abs(b) ** 2
    dF = np.maximum(abs(n)[:, None], abs(n)[None, :]); dS = np.maximum(abs(n1), abs(n2))
    print(f"u={u} s={s} T={T}: mass beyond r=5,10,20,30,40: full " + " ".join(f"{A[dF >= r].sum():.5f}" for r in (5, 10, 20, 30, 40)) + "  strip " + " ".join(f"{B[dS >= r].sum():.5f}" for r in (5, 10, 20, 30, 40))
          + f"   full: mass with |n1-n2|>4: {A[np.abs(n[:, None] - n[None, :]) > 4].sum():.1e}")
