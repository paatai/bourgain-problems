"""Scope exploration (auditor's side remark, NOT part of the audited claim).

Pisier's union question for k = 2 (JFAA introduction; MRL published version, Remark 2.9) is about
unions of two Sidon systems.  In Theorem 5, {f_n} and {g_n} are not uniformly Sidon.  But split the
index set as [N] = A u A^c.  {f_n}_{n in A} is Sidon with constant sqrt2 as soon as every sign
pattern on A extends to some x in U (then max over U of sum_A a_n x_n = sum_A |a_n|).
For L = 4 we look, exhaustively over patterns, for a set A such that both A and A^c have this
property when U is defined with a given threshold tau in place of t.  The 2-fold constant is >= N/tau.
"""
import numpy as np
from itertools import combinations

L = 4
N = 2 ** L - 1
W = np.array([[(-1) ** bin(n & y).count("1") for y in range(N + 1)] for n in range(1, N + 1)])
codes = np.arange(2 ** N)
X = 1 - 2 * ((codes[:, None] >> np.arange(N)) & 1)
mx = np.abs(X @ W).max(axis=1)
print("distribution of max_y |S_x(y)| over the cube, L=4:", dict(zip(*np.unique(mx, return_counts=True))))
rng = np.random.default_rng(0)
for tau in (5, 7, 9):
    good = codes[mx <= tau]
    p = len(good) / 2 ** N
    best = None
    for trial in range(4000):
        A = np.sort(rng.permutation(N)[:7])
        Ac = np.setdiff1d(np.arange(N), A)
        ka = sum(((good >> int(i)) & 1) << j for j, i in enumerate(A))
        kb = sum(((good >> int(i)) & 1) << j for j, i in enumerate(Ac))
        na, nb = len(np.unique(ka)), len(np.unique(kb))
        if best is None or na * nb > best[0]:
            best = (na * nb, na, nb, A + 1)
        if na == 2 ** len(A) and nb == 2 ** len(Ac):
            break
    print(f"tau={tau}: p={p:.4f}, 2-fold constant >= N/tau = {N / tau:.3f}; best split found: "
          f"|A|=7 realises {best[1]}/128 patterns, |A^c|=8 realises {best[2]}/256, A={list(map(int, best[3]))}")
