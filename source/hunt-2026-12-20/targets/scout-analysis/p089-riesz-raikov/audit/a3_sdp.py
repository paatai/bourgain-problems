# Audit of P089, script A3. The best constant in Lemma 3 for abstract Gram matrices.
# Lemma 3 uses only: G is positive semidefinite, G_{rs} >= 0, G_{r+1,s+1} <= G_{rs}.
# maximize ||B_0 - X||^2 subject to a - ||X||^2 = 1. If the maximum is > 20 for some R, the lemma is wrong.
import os
os.environ["OMP_NUM_THREADS"] = "1"
import cvxpy as cp
import numpy as np
for R in (2, 3, 4, 5, 6, 7, 8, 9, 12, 16, 24, 32):
    G = cp.Variable((R, R), PSD=True)
    one = np.ones((R, 1)) / R
    e0 = np.zeros((R, 1)); e0[0] = 1
    X2 = cp.trace(G @ (one @ one.T))
    dist = cp.trace(G @ ((e0 - one) @ (e0 - one).T))
    cons = [G >= 0, G[1:, 1:] <= G[:-1, :-1], G[0, 0] - X2 == 1]
    pr = cp.Problem(cp.Maximize(dist), cons)
    pr.solve(solver=cp.CLARABEL)
    # the same without the sign condition G >= 0 (then only "PSD and decreasing along the diagonals")
    H = cp.Variable((R, R), PSD=True)
    X2h = cp.trace(H @ (one @ one.T)); dh = cp.trace(H @ ((e0 - one) @ (e0 - one).T))
    pr2 = cp.Problem(cp.Maximize(dh), [H[1:, 1:] <= H[:-1, :-1], H[0, 0] - X2h == 1])
    pr2.solve(solver=cp.CLARABEL)
    print("R = %2d: best constant %.4f (%s);  without G >= 0: %.4f (%s);  3(R-1)/(R+1) = %.4f"
          % (R, pr.value, pr.status, pr2.value, pr2.status, 3 * (R - 1) / (R + 1)), flush=True)
