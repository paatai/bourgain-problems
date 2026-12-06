"""KILLER re-check of ../bb_certify_standalone.py (independent verification layer, exact where it matters).

The matrices built by the script are captured by wrapping its functions (composition_ok -> the normed map A,
singular_system -> the system L, det -> the claimed singular elements S_k).  They are then re-verified with
sympy, without using any of the script's own checking code:
 (1) composition identity sum_s B_s(x,y)^2 = |x|^2 |y|^2 by full polynomial expansion;
 (2) (5.29) for L via the perturbation bound: with L0^(s) = A[s]^T, D = L - L0 (first r' components),
     sum_s ||D^(s)||_F^2 < 1 (exact rational), hence |B_L(x,y)| >= (1 - sqrt(sum ||D||_F^2)) |x||y| > 0;
 (3) det S_k = 0 (sympy exact determinant);
 (4) rank of the flattened S_k equals r and rank [S; L] = r (so span S = span L);
 (5) numerical evidence for (5.29): min over random unit xi of sigma_min of the n x r matrix [L^(s) xi]_s.
Also re-checks the (3,4,5) rectangular certificate with independent sympy nullspaces.
"""
import os
import sys
import random

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import bb_certify_standalone as bb  # noqa: E402

CAP = {"comp": [], "sys": [], "det": []}
_comp, _ss, _det = bb.composition_ok, bb.singular_system, bb.det


def comp_wrap(A, r, p, q):
    CAP["comp"].append((A, r, p, q))
    return _comp(A, r, p, q)


def ss_wrap(L, n, rnd, label):
    CAP["det"].append([])
    ok = _ss(L, n, rnd, label)
    CAP["sys"].append((L, n, label, ok))
    return ok


def det_wrap(M):
    CAP["det"][-1].append([row[:] for row in M])
    return _det(M)


bb.composition_ok, bb.singular_system, bb.det = comp_wrap, ss_wrap, det_wrap


def composition_identity(A, r, p, q):
    x = sp.symbols(f"x0:{p}")
    y = sp.symbols(f"y0:{q}")
    lhs = sum(sum(sp.Integer(A[s][a][b]) * x[a] * y[b] for a in range(p) for b in range(q)) ** 2 for s in range(r))
    rhs = sum(t ** 2 for t in x) * sum(t ** 2 for t in y)
    return sp.expand(lhs - rhs) == 0


def to_sp(M):
    return sp.Matrix([[sp.Rational(v.numerator, v.denominator) if hasattr(v, "numerator") else sp.Rational(v)
                       for v in row] for row in M])


def check_system(L, A, rp, n, label, S, rng):
    r = len(L)
    Ls = [to_sp(M) for M in L]
    comp = composition_identity(A, rp, n, n)
    L0 = [sp.Matrix(n, n, lambda i, j: sp.Integer(A[s][j][i])) for s in range(rp)]
    D2 = sum(sum(v ** 2 for v in (Ls[s] - L0[s])) for s in range(rp))
    pert_ok = D2 < 1
    Ss = [to_sp(M) for M in S]
    dets = [M.det(method="bareiss") for M in Ss]
    flatS = sp.Matrix([list(M) for M in Ss])
    flatL = sp.Matrix([list(M) for M in Ls])
    rkS, rkL, rkSL = flatS.rank(), flatL.rank(), sp.Matrix.vstack(flatS, flatL).rank()
    Ln = np.array([np.array(M.tolist(), dtype=float) for M in Ls])
    xi = rng.standard_normal((20000, n))
    xi /= np.linalg.norm(xi, axis=1, keepdims=True)
    Mx = np.einsum("sij,gj->gis", Ln, xi)
    smin = np.linalg.svd(Mx, compute_uv=False)[:, -1].min()
    ok = comp and pert_ok and all(d == 0 for d in dets) and len(S) == r and rkS == r and rkSL == r
    print(f"[{label}] n={n} r={r}: composition identity {comp}; sum||L-L0||_F^2 = {float(D2):.4f} < 1: {pert_ok}; "
          f"#S={len(S)}, all det S_k = 0: {all(d == 0 for d in dets)}; rank S = {rkS}, rank L = {rkL}, "
          f"rank [S;L] = {rkSL}; ranks of S_k = {[M.rank() for M in Ss]}; numerical min sigma_min = {smin:.4f}"
          f" -> {'OK' if ok else 'FAIL'}")
    return ok


def check_rect(A, rng_seed=123):
    rnd = random.Random(rng_seed)
    comp = composition_identity(A, 4, 3, 4)
    lines = []
    tries = 0
    while sp.Matrix(lines).rank() < 5 if lines else True:
        tries += 1
        xi = [rnd.randint(-5, 5) for _ in range(3)]
        if not any(xi):
            continue
        Mx = sp.Matrix(4, 5, lambda k, s: sum(sp.Integer(A[s][j][k]) * xi[j] for j in range(3)))
        ns = Mx.nullspace()
        assert len(ns) == 1, "A(xi) should be injective with 4-dim image in Q^5"
        lines.append(list(ns[0]))
    print(f"[rect (3,4,5)] ellipticity (composition on first 4 comps): {comp}; perp lines span Q^5 after "
          f"{tries} random xi: True")
    return comp


if __name__ == "__main__":
    res = [bb.division_plus_one(bb.cmul, 2, 2),
           bb.perturbed_restriction(bb.qmul, 4, [0, 1, 2], [1, 2, 3], 3),
           bb.division_plus_one(bb.qmul, 4, 4),
           bb.perturbed_restriction(bb.omul, 8, [0, 1, 2, 3, 4], [3, 4, 5, 6, 7], 5),
           bb.perturbed_restriction(bb.omul, 8, [0, 1, 2, 3, 4, 5], [2, 3, 4, 5, 6, 7], 6),
           bb.perturbed_restriction(bb.omul, 8, [0, 1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6, 7], 7),
           bb.division_plus_one(bb.omul, 8, 8),
           bb.spin9_restriction()]
    print("script verdicts:", res)
    rng = np.random.default_rng(0)
    comps = CAP["comp"][:len(CAP["sys"])]
    allok = True
    for (L, n, label, _), (A, rp, p, q), S in zip(CAP["sys"], comps, CAP["det"]):
        assert p == q == n
        allok &= check_system(L, A, rp, n, label, S, rng)
    rect_A = None
    bb.rect_3_4_5()
    rect_A = CAP["comp"][-1][0]
    allok &= check_rect(rect_A)
    print("INDEPENDENT RECHECK:", "ALL OK" if allok else "SOME FAILED")
