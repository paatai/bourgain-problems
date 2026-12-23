#!/usr/bin/env python3
"""Numerical search for the little-GT constant of finite-dimensional spaces X in l^infty_K.

NOT A PROOF. For Q >= 0 on X = C^d with constraints |<v_k, x>| <= 1:
  OPT(Q) = max <Qx,x> over the unit ball of X  (= ||T||^2 for T*T = Q)
  SDP(Q) = max tr(QR), R >= 0, <R v_k, v_k> <= 1  (= pi_2(T)^2 by Pietsch duality)
The little-GT constant of X squared is sup_Q SDP(Q)/OPT(Q).
OPT is only computed by multistart local search, so the printed ratios are upper estimates
of the true ratio for the given Q; the search over Q is heuristic, so the printed values are not
rigorous bounds for the constant in either direction.

SDP(Q) is computed with the full-rank Burer-Monteiro form R = B B*, and checked with the dual
certificate E* diag(w) E - Q >= 0 (its violation is printed).
"""
import argparse, json, sys, time
import numpy as np

rng = np.random.default_rng(0)


def space(name, n, tau=None, seed=0):
    """Return the constraint matrix E (K x d)."""
    if name == "linf":
        return np.eye(n, dtype=complex)
    if name in ("A", "U"):
        N = n - 1
        M = 4 * n
        z = np.exp(2j * np.pi * np.arange(M) / M)
        V = z[:, None] ** np.arange(n)[None, :]
        if name == "A":
            return V
        rows = []
        for m in range(n):
            W = V.copy()
            W[:, m + 1:] = 0
            rows.append(W)
        return np.concatenate(rows, 0)
    if name == "Z":
        L = n
        t = tau if tau is not None else np.sqrt(L)
        F = np.exp(-2j * np.pi * np.outer(np.arange(L), np.arange(L)) / L) / L
        return np.concatenate([np.eye(L, dtype=complex), t * F], 0)
    if name == "Zh":
        L = n
        k = int(np.log2(L))
        assert 2 ** k == L
        H = np.array([[1.0]])
        for _ in range(k):
            H = np.block([[H, H], [H, -H]])
        t = tau if tau is not None else np.sqrt(L)
        return np.concatenate([np.eye(L, dtype=complex), t * H.astype(complex) / L], 0)
    raise ValueError(name)


class Problem:
    def __init__(self, E):
        self.E = E
        self.K, self.d = E.shape
        G = E.conj().T @ E
        self.Ginv = np.linalg.inv(G)
        self.scale = np.sqrt(np.trace(G).real / self.d)

    def linmax(self, C, state=None, iters=400, rho=None, vector=False):
        """max Re<C, B> s.t. row norms of E B <= 1 (vector=True) or |E B| <= 1 entrywise."""
        E = self.E
        if rho is None:
            rho = 1.0
        if state is None:
            Z = np.zeros((self.K, C.shape[1]), dtype=complex)
            U = np.zeros_like(Z)
        else:
            Z, U = state
        EhC = C / rho
        for _ in range(iters):
            B = self.Ginv @ (E.conj().T @ (Z - U) + EhC)
            EB = E @ B
            W = EB + U
            if vector:
                nrm = np.linalg.norm(W, axis=1, keepdims=True)
            else:
                nrm = np.abs(W)
            Z = W / np.maximum(nrm, 1.0)
            U = W - Z
        # make feasible
        if vector:
            s = np.linalg.norm(E @ B, axis=1).max()
            B = B / max(s, 1.0)
        else:
            s = np.abs(E @ B).max(axis=0, keepdims=True)
            B = B / np.maximum(s, 1.0)
        return B, (Z, U)

    def opt(self, A, starts=64, outer=30, x0=None, iters=200):
        """Local maximization of ||A x||^2 over the unit ball of X. Returns best values and points."""
        d = self.d
        X = rng.normal(size=(d, starts)) + 1j * rng.normal(size=(d, starts))
        if x0 is not None:
            m = min(starts, x0.shape[1])
            X[:, :m] = x0[:, :m]
        X = X / np.abs(self.E @ X).max(axis=0, keepdims=True)
        Q = A.conj().T @ A
        state = None
        prev = None
        for it in range(outer):
            C = Q @ X
            nrm = np.linalg.norm(C, axis=0, keepdims=True)
            C = C / np.maximum(nrm, 1e-30) * self.scale
            X, state = self.linmax(C, state, iters=iters)
            val = (np.abs(A @ X) ** 2).sum(axis=0)
            if prev is not None and np.max(val - prev) < 1e-7 * val.max():
                break
            prev = val
        idx = np.argsort(-val)
        return val[idx], X[:, idx]

    def sdp(self, A, B0=None, outer=60, iters=300):
        """Burer-Monteiro for SDP(Q), Q = A*A; returns value, R, and dual certificate violation."""
        d = self.d
        Q = A.conj().T @ A
        B = B0 if B0 is not None else (rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
        B = B / np.linalg.norm(self.E @ B, axis=1).max()
        state = None
        prev = -1
        for it in range(outer):
            C = Q @ B
            nrm = np.linalg.norm(C)
            C = C / max(nrm, 1e-30) * self.scale * np.sqrt(d)
            B, state = self.linmax(C, state, iters=iters, vector=True)
            val = np.linalg.norm(A @ B) ** 2
            if val - prev < 1e-7 * val and it > 5:
                break
            prev = val
        # dual certificate: lambda = rho U with E* lambda = C(normalized); weights
        Z, U = state
        w = np.linalg.norm(U, axis=1) * nrm / (self.scale * np.sqrt(d))
        M = self.E.conj().T @ (w[:, None] * self.E)
        # smallest s with s M >= Q
        Mh = np.linalg.cholesky(M + 1e-12 * np.trace(M).real / d * np.eye(d))
        Li = np.linalg.inv(Mh)
        top = np.linalg.eigvalsh(Li @ Q @ Li.conj().T)[-1]
        ub = top * w.sum()
        return val, B, ub


def psd_part(Q):
    Q = (Q + Q.conj().T) / 2
    e, V = np.linalg.eigh(Q)
    e = np.maximum(e, 0)
    return (V * e) @ V.conj().T, e, V


def sqrtA(Q):
    e, V = np.linalg.eigh((Q + Q.conj().T) / 2)
    e = np.sqrt(np.maximum(e, 0))
    return (V * e).conj().T


def search(E, steps=60, starts=48, eta=0.3, init="wishart", verbose=True, seed=0, log=None):
    global rng
    rng = np.random.default_rng(seed)
    P = Problem(E)
    d = P.d
    if init == "wishart":
        G = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
        Q = G @ G.conj().T
    elif init == "id":
        G = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
        Q = np.eye(d, dtype=complex) + 0.1 * G @ G.conj().T / d
    Q /= np.trace(Q).real
    x0 = None
    B0 = None
    best = (0, None)
    for s in range(steps):
        A = sqrtA(Q)
        vs, B0, ub = P.sdp(A, B0)
        vals, X = P.opt(A, starts=starts, x0=x0)
        ratio = vs / vals[0]
        ratio_ub = ub / vals[0]
        if ratio > best[0]:
            best = (ratio, Q.copy())
        if verbose:
            print(f"  step {s:3d} sdp {vs:.5f} (ub {ub:.5f}) opt {vals[0]:.5f} ratio {ratio:.4f}", flush=True)
        # ascent direction: softmax average of the best local maximizers
        k = min(8, X.shape[1])
        wts = np.exp(200 * (vals[:k] / vals[0] - 1))
        wts /= wts.sum()
        Xk = X[:, :k]
        grad_opt = (Xk * wts) @ Xk.conj().T / vals[0]
        R = B0 @ B0.conj().T
        grad = R / vs - grad_opt
        step = eta / np.linalg.norm(grad)
        Q = Q + step * np.trace(Q).real / np.sqrt(d) * grad
        Q, _, _ = psd_part(Q)
        Q /= np.trace(Q).real
        x0 = X[:, :starts // 2]
    # final robust evaluation of the best Q
    A = sqrtA(best[1])
    vs, B0, ub = P.sdp(A, None, outer=200, iters=600)
    vals, X = P.opt(A, starts=256, outer=60, iters=400)
    vals2, _ = P.opt(A, starts=256, outer=60, iters=400, x0=X)
    o = max(vals[0], vals2[0])
    res = dict(best_seen=best[0], final_sdp=vs, final_sdp_ub=ub, final_opt=o, final_ratio=vs / o)
    if log is not None:
        np.save(log, best[1])
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--space", default="U")
    ap.add_argument("--n", type=int, default=8)
    ap.add_argument("--tau", type=float, default=None)
    ap.add_argument("--steps", type=int, default=40)
    ap.add_argument("--starts", type=int, default=48)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--init", default="wishart")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    t0 = time.time()
    E = space(a.space, a.n, a.tau)
    res = search(E, steps=a.steps, starts=a.starts, seed=a.seed, init=a.init, verbose=not a.quiet,
                 log=f"/tmp/Q_{a.space}_{a.n}_{a.seed}.npy")
    res.update(space=a.space, n=a.n, tau=a.tau, seed=a.seed, K=E.shape[0], time=round(time.time() - t0, 1))
    print(json.dumps(res))
