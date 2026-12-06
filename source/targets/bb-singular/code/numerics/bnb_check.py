#!/usr/bin/env python3
"""Witness-free exact branch-and-bound proof of (N) for the matrices M^1..M^r of a certificate.

Uses ONLY the matrices M (not the normed reference family, not the composition identity,
not the perturbation bound of certify.py).  All arithmetic is exact (Python integers and
fractions.Fraction); no floating point anywhere.

(N) <=> for every xi != 0 the n x r matrix A(xi) = [M^1 xi | ... | M^r xi] has rank n.
For ANY symmetric r x r matrix K:  A(xi) K A(xi)^T > 0 (positive definite)  ==>  rank A(xi) = n
(if v^T A(xi) = 0 with v != 0 then v^T A K A^T v = 0).  K is a free preconditioner; it is chosen
here by exact rational least squares so that A(xi) K A(xi)^T ~ |xi|^2 I (then rounded to a dyadic
grid; the rounding is harmless since every K is admissible).

Cover: every xi != 0 is a nonzero multiple of a point of a face F_f = {xi_f = 1, |xi_j| <= 1 (j != f)}.
Boxes in F_f: xi = xi0 + delta, xi0 = e_f + sum_j c_j e_j, |delta_j| <= h_j (j != f).  With
  Q(xi) = A(xi) K A(xi)^T = Q0 + sum_j delta_j S_j + sum_{j,k} delta_j delta_k T_jk,
  T_jk = (A(e_j) K A(e_k)^T + A(e_k) K A(e_j)^T)/2,  S_j = 2 sum_k xi0_k T_jk,  Q0 = sum_jk xi0_j xi0_k T_jk,
for every unit v:  v^T Q(xi) v >= lam0 + sum_j min_{|t|<=h_j} (tau_j t^2 + shat_j t - e_j |t|)
                                  - sum_{j != k} sigma_jk h_j h_k,
lam0 = Gershgorin lower bound of lambda_min(Q0), tau_j = Gershgorin lower bound of lambda_min(T_jj),
shat_j = tr(S_j)/n, e_j = Gershgorin bound of ||S_j - shat_j I||, sigma_jk = Gershgorin bound of ||T_jk||.
Second admissible bound: replace tau_j by tau_j - rho and drop the sigma term, where
rho = max_j sum_{k != j} sigma_jk >= lambda_max((sigma_jk)) bounds sum_{j!=k} sigma_jk |d_j||d_k| <= rho |d|^2.
If the larger of the two right sides is > 0 the box is certified; otherwise it is bisected.

Usage: python3 bnb_check.py [--precond lsq|witness|identity] certs/r_n*.json
"""
import json
import sys
import time
from fractions import Fraction
from multiprocessing import Pool

from exact_la import Q, ZERO, ONE, mat, transpose, rref, fmt_dec

MAX_BOXES_PER_FACE = 400000
ROUND_BITS = 24


def A_cols(M, n):
    """Acol[j] = n x r matrix A(e_j) = [M^1 e_j | ... | M^r e_j], as list of rows."""
    r = len(M)
    return [[[M[t][p][j] for t in range(r)] for p in range(n)] for j in range(n)]


def lsq_preconditioner(M, n):
    """Symmetric K minimizing sum_{j<=k} ||T_jk(K) - delta_jk I||_F^2 (exact integer normal equations,
    exact rational solve), rounded to the dyadic grid 2^-ROUND_BITS."""
    from sympy import QQ
    from sympy.polys.matrices import DomainMatrix
    r = len(M)
    den = 1
    for Mt in M:
        for row in Mt:
            for v in row:
                den = den * v.denominator // __import__("math").gcd(den, v.denominator)
    Mi = [[[int(v * den) for v in row] for row in Mt] for Mt in M]
    A = A_cols(Mi, n)
    idx = [(s, t) for s in range(r) for t in range(s, r)]
    m = len(idx)
    XtX = [[0] * m for _ in range(m)]
    Xty = [0] * m
    for j in range(n):
        for k in range(j, n):
            Aj, Ak = A[j], A[k]
            for p in range(n):
                for q in range(p, n):
                    # 2 * (p,q) entry of (Aj K Ak^T + Ak K Aj^T)/2 as an integer linear form in K_st (s<=t);
                    # target 2*delta_jk*delta_pq*den^2 (so that K ~ unscaled-M preconditioner)
                    ajp, akq, akp, ajq = Aj[p], Ak[q], Ak[p], Aj[q]
                    nz = []
                    for a, (s, t) in enumerate(idx):
                        v = ajp[s] * akq[t] + akp[s] * ajq[t]
                        if s != t:
                            v += ajp[t] * akq[s] + akp[t] * ajq[s]
                        if v:
                            nz.append((a, v))
                    y = 2 * den * den if (j == k and p == q) else 0
                    for a, va in nz:
                        if y:
                            Xty[a] += va * y
                        XtXa = XtX[a]
                        for b, vb in nz:
                            XtXa[b] += va * vb
    aug = DomainMatrix([[QQ(XtX[a][b]) for b in range(m)] + [QQ(Xty[a])] for a in range(m)], (m, m + 1), QQ)
    R, piv = aug.rref()
    Rl = R.to_Matrix().tolist()
    kappa = [ZERO] * m
    for i, pc in enumerate(piv):
        if pc < m:
            v = Rl[i][m]
            kappa[pc] = Fraction(int(v.p), int(v.q))
    K = [[ZERO] * r for _ in range(r)]
    scale = 1 << ROUND_BITS
    for (s, t), v in zip(idx, kappa):
        v = Fraction(round(v * scale), scale)
        K[s][t] = v
        K[t][s] = v
    return K


def precompute_T(M, K, n):
    A = A_cols(M, n)
    AK = [[[sum((A[j][p][s] * K[s][t] for s in range(len(K))), ZERO) for t in range(len(K))]
           for p in range(n)] for j in range(n)]
    T = [[None] * n for _ in range(n)]
    for j in range(n):
        for k in range(j, n):
            X = [[ZERO] * n for _ in range(n)]
            for p in range(n):
                for q in range(n):
                    X[p][q] = (sum((AK[j][p][t] * A[k][q][t] for t in range(len(K))), ZERO)
                               + sum((AK[k][p][t] * A[j][q][t] for t in range(len(K))), ZERO)) / 2
            T[j][k] = X
            T[k][j] = X
    return T


def gersh_lower(X):
    n = len(X)
    return min(X[i][i] - sum(abs(X[i][k]) for k in range(n) if k != i) for i in range(n))


def gersh_radius(X):
    return max(sum(abs(v) for v in row) for row in X)


def min_piece(tau, lin, h):
    """min over t in [0, h] of tau t^2 + lin t (exact)."""
    cands = [ZERO, tau * h * h + lin * h]
    if tau > 0:
        t = -lin / (2 * tau)
        if 0 < t < h:
            cands.append(tau * t * t + lin * t)
    return min(cands)


def min_g(tau, shat, e, h):
    """min over |t| <= h of tau t^2 + shat t - e |t|."""
    return min(min_piece(tau, shat - e, h), min_piece(tau, -shat - e, h))


def face_job(args):
    """Branch-and-bound on face f.  Integer representation: T = Tint / D."""
    Tint, D, n, f, tau, sigma = args
    free = [j for j in range(n) if j != f]
    nf = len(free)
    rho_free = max([sum((sigma[j][k] for k in free if k != j), ZERO) for j in free] + [ZERO])
    # box: (cnum, L, hexp, depth): c_j = cnum[j] / 2^L, h_j = 2^-hexp[j]
    stack = [((0,) * nf, 0, (0,) * nf, 0)]
    certified = 0
    maxdepth = 0
    worst = None
    while stack:
        cnum, L, hexp, depth = stack.pop()
        xi = [0] * n                      # xi0 * 2^L (integers)
        xi[f] = 1 << L
        for a, j in enumerate(free):
            xi[j] = cnum[a]
        # Shat_j = 2 sum_k xi_k Tint_jk  ( = S_j * D * 2^L )
        S = []
        for j in range(n):
            X = [[0] * n for _ in range(n)]
            for k in range(n):
                xk = xi[k]
                if xk == 0:
                    continue
                Tk = Tint[j][k]
                for p in range(n):
                    Xp, Tp = X[p], Tk[p]
                    for q in range(n):
                        Xp[q] += xk * Tp[q]
            S.append([[2 * v for v in row] for row in X])
        # Q0 * D * 4^L = (1/2) sum_j xi_j Shat_j  (integer)
        Q0 = [[0] * n for _ in range(n)]
        for j in range(n):
            xj = xi[j]
            if xj == 0:
                continue
            Sj = S[j]
            for p in range(n):
                Qp, Sp = Q0[p], Sj[p]
                for q in range(n):
                    Qp[q] += xj * Sp[q]
        lam0 = Fraction(gersh_lower(Q0), 2 * D * (1 << (2 * L)))
        bound = lam0     # bound 1: cross terms bounded by sum_{j!=k} sigma_jk h_j h_k
        bound2 = lam0    # bound 2: cross terms bounded by rho*|delta|^2, rho = max row sum of (sigma_jk)
        infl = []
        hs = [Fraction(1, 1 << e) for e in hexp]
        for a, j in enumerate(free):
            Sj = S[j]
            tr = sum(Sj[i][i] for i in range(n))
            # n*Shat_j - tr*I, then divide by n*D*2^L
            e_num = max(sum(abs(n * Sj[p][q] - (tr if p == q else 0)) for q in range(n)) for p in range(n))
            den = n * D * (1 << L)
            shat = Fraction(tr, den)
            e = Fraction(e_num, den)
            bound += min_g(tau[j], shat, e, hs[a])
            bound2 += min_g(tau[j] - rho_free, shat, e, hs[a])
            infl.append(hs[a] * (abs(shat) + e + 1))
        for a, j in enumerate(free):
            for b, k in enumerate(free):
                if j != k:
                    bound -= sigma[j][k] * hs[a] * hs[b]
        bound = max(bound, bound2)
        if bound > 0:
            certified += 1
            maxdepth = max(maxdepth, depth)
            if worst is None or bound < worst:
                worst = bound
            continue
        if certified + len(stack) > MAX_BOXES_PER_FACE:
            return f, False, certified, maxdepth, worst
        i = max(range(nf), key=lambda t: infl[t])
        # bisect coordinate i: new half-width 2^-(hexp[i]+1); bring all centers to a common 2^L'
        newh = hexp[i] + 1
        L2 = max(L, newh)
        sh = L2 - L
        base = [v << sh for v in cnum]
        for sgn in (-1, 1):
            c2 = list(base)
            c2[i] = base[i] + sgn * (1 << (L2 - newh))
            h2 = list(hexp)
            h2[i] = newh
            stack.append((tuple(c2), L2, tuple(h2), depth + 1))
    return f, True, certified, maxdepth, worst


def bnb(cert, precond="lsq", processes=8):
    n = int(cert["n"])
    M = [mat(m) for m in cert["M"]]
    r = len(M)
    if precond == "lsq":
        K = lsq_preconditioner(M, n)
    elif precond == "witness":
        W = mat(cert["witness"]["W"])
        K = [[sum((W[s][a] * W[s][b] for s in range(len(W))), ZERO) for b in range(r)] for a in range(r)]
    else:
        K = [[ONE if a == b else ZERO for b in range(r)] for a in range(r)]
    T = precompute_T(M, K, n)
    D = 1
    for j in range(n):
        for k in range(n):
            for row in T[j][k]:
                for v in row:
                    D = D * v.denominator // __import__("math").gcd(D, v.denominator)
    Tint = [[[[int(v * D) for v in row] for row in T[j][k]] for k in range(n)] for j in range(n)]
    tau = [gersh_lower(T[j][j]) for j in range(n)]
    sigma = [[gersh_radius(T[j][k]) if j != k else ZERO for k in range(n)] for j in range(n)]
    jobs = [(Tint, D, n, f, tau, sigma) for f in range(n)]
    if processes > 1:
        with Pool(min(processes, n)) as pool:
            res = pool.map(face_job, jobs)
    else:
        res = [face_job(j) for j in jobs]
    return res, tau, sigma


def main(argv):
    precond = "lsq"
    if argv and argv[0] == "--precond":
        precond = argv[1]
        argv = argv[2:]
    allok = True
    for p in argv:
        cert = json.load(open(p))
        t0 = time.time()
        res, tau, sigma = bnb(cert, precond)
        ok = all(x[1] for x in res)
        allok &= ok
        boxes = sum(x[2] for x in res)
        depth = max(x[3] for x in res)
        margins = [x[4] for x in res if x[4] is not None]
        smax = max(max(row) for row in sigma)
        print("%s: n=%s r=%s precond=%s faces=%d boxes=%d maxdepth=%d min-margin=%s tau-range=[%s,%s] "
              "sigma-max=%s  %s  (%.1fs)"
              % (p, cert["n"], cert["r"], precond, len(res), boxes, depth,
                 fmt_dec(min(margins)) if margins else "-", fmt_dec(min(tau)), fmt_dec(max(tau)), fmt_dec(smax),
                 "(N) CERTIFIED (witness-free)" if ok else "NOT certified", time.time() - t0))
        sys.stdout.flush()
    print("ALL (N) CERTIFIED BY BRANCH-AND-BOUND" if allok else "SOME NOT CERTIFIED")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
