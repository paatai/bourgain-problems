"""AUDIT-C: exact worst case of the telescoping lemma (Lemma 9 of the frozen text: ||v|| <= 3 eta, constant 28;
Lemma 5 of the paper: ||h|| <= eta, constant 14).
The hypotheses differ.  Paper: U_1,...,U_q,Z is 2-monotone, so ||P_t|| <= 2 for all t <= q.  Frozen text: (a) D_1,...,D_q is 2-monotone and
(b) ||w|| <= 2||w+z||, so ||P_q|| <= 2 but only ||P_t|| <= 4 for t < q.  Below c_t is this bound (c_t = 2, or 4,...,4,2).

Reduction (my own, different from the author's test and from lemma9_adversarial.py).  Fix q (number of blocks), the index set I, K = 1 or 3,
and coefficients b.  With c = eta*b, d_i^t = c_i^t - c_i^{t+1}, and unit vectors h^_i^t = h_i^t/(K eta):
        x  = sum K c_i^t h^_i^t + sum d_i^t zeta_i^t            (eta disappears).
Among all norms with ||h^||<=1, ||zeta||<=1, ||P_t|| <= c_t (t = 1..q; P_t = projection to U_1+..+U_t) and ||x|| <= 1 there is a largest one:
its unit ball is B_x = conv{ +-h^_i^t, +-zeta_i^t, +-x, +-P_t x/c_t }.  If some norm with ||x|| <= 1 satisfies the lower l_1-estimate (c), then the
norm of B_x satisfies it too, because it is larger.  (Dependent or vanishing h_i^t: pull the norm back to a seminorm on the space with independent
h^_i^t; the argument is the same.)  So the best constant in the lemma is (for c_t = 4,..,4,2: at most)
        C*(q,|I|,K) = sup { ||x'||_{B_x} : x' partial sum of x, B_x satisfies (c) },
and both sides are explicit:
  (c) for B_x   <=>   v <= 2 m,   v = sum |d_i^t|,   m = min_g 1 + sum_t c_t |g_t - g_{t+1}| + K sum_t C_t |g_t|,   g_{q+1} = 1,  C_t = sum_i |c_i^t|;
  ||x'||        =   min_{gamma,G} |gamma| + sum_t c_t |G_t - G_{t+1}| + K sum_{i,t} |c'_i^t - G_t c_i^t| + sum |d'_i^t - gamma d_i^t|,  G_{q+1} = gamma.
The minima are attained at g_t in {0,1}, G_t in {0,1,gamma}, gamma in {0,1} u {d'/d}.  For a fixed direction of c the admissible multiples form an
interval [0, lam] and ||x'|| is nondecreasing on it, so only c = lam * direction matters.
The search below is over directions (random starts, hill climbing); the best point is evaluated again with fractions and checked with an LP.
"""
import sys, time, random, itertools
from fractions import Fraction as Fr
import numpy as np

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
budget = float(sys.argv[2]) if len(sys.argv) > 2 else 60.0        # seconds per configuration
rnd = random.Random(seed)


def consts(q, K):
    """bounds of ||P_1||,...,||P_q||: paper (K = 1) and frozen text (K = 3)"""
    return [2]*q if K == 1 else [4]*(q-1) + [2]


def lam_max(c, K):
    """largest lam with lam*v <= 2*m(lam*c); m is concave and piecewise linear in lam: exact by checking the 0/1 patterns"""
    q, J = len(c), len(c[0]); cc = consts(q, K)
    d = [[c[t][i] - (c[t+1][i] if t+1 < q else 0) for i in range(J)] for t in range(q)]
    v = sum(abs(a) for r in d for a in r)
    if v == 0:
        return None, d, v
    C = [sum(abs(a) for a in r) for r in c]
    lam = None                                                   # lam*v <= 2*(1+ch+lam*K*sum) for ALL patterns
    for g in itertools.product((0, 1), repeat=q):
        ch = sum(cc[t] for t in range(q) if g[t] != (g[t+1] if t+1 < q else 1))
        s = sum(C[t] for t in range(q) if g[t])
        den = v - 2*K*s
        if den > 0:
            L = 2*(1+ch)/den if not isinstance(v, Fr) else Fr(2*(1+ch))/den
            lam = L if lam is None else min(lam, L)
    return lam, d, v


def partial_norm(c, r, ii, K):
    """||x'||_{B_x} for the partial sum with all (t,i), t<r, and (r,i), i<ii"""
    q, J = len(c), len(c[0]); cc = consts(q, K)
    cp = [[c[t][i] if (t < r or (t == r and i < ii)) else 0*c[t][i] for i in range(J)] for t in range(q)]
    d = [[c[t][i] - (c[t+1][i] if t+1 < q else 0) for i in range(J)] for t in range(q)]
    dp = [[cp[t][i] - (cp[t+1][i] if t+1 < q else 0) for i in range(J)] for t in range(q)]
    gammas = {0, 1}
    for t in range(q):
        for i in range(J):
            if d[t][i] != 0:
                gammas.add(dp[t][i]/d[t][i])
    best = None
    for gam in gammas:
        base = abs(gam) + sum(abs(dp[t][i]-gam*d[t][i]) for t in range(q) for i in range(J))
        vals = list({0, 1, gam})
        cost = {G: (0 if G == gam else None) for G in vals}      # state G_{t+1}
        for t in range(q-1, -1, -1):
            new = {}
            for G in vals:
                cand = [cost[H] + cc[t]*abs(G-H) for H in vals if cost[H] is not None]
                new[G] = min(cand) + K*sum(abs(cp[t][i]-G*c[t][i]) for i in range(J))
            cost = new
        tot = base + min(cost.values())
        best = tot if best is None else min(best, tot)
    return best


def value(c, K):
    q, J = len(c), len(c[0])
    lam, d, v = lam_max(c, K)
    if lam is None:
        return 0, None
    cc = [[lam*a for a in r] for r in c]
    best, arg = 0, None
    for r in range(q):
        for ii in range(1, J+1):
            if r == q-1 and ii == J:
                continue
            w = partial_norm(cc, r, ii, K)
            if w > best:
                best, arg = w, (r, ii)
    return best, arg


def lp_check(c, r, ii, K):
    """the same two quantities by linear programming (floating point), as a check of the closed formulas"""
    from scipy.optimize import linprog
    q, J = len(c), len(c[0]); n = q*J
    c = np.array(c, float); cp = np.zeros_like(c)
    for t in range(q):
        for i in range(J):
            if t < r or (t == r and i < ii):
                cp[t, i] = c[t, i]
    dif = lambda y: y - np.vstack([y[1:], np.zeros((1, J))])
    x = np.concatenate([(K*c).ravel(), dif(c).ravel()]); xp = np.concatenate([(K*cp).ravel(), dif(cp).ravel()])
    gens = [np.eye(2*n)[k] for k in range(2*n)] + [x]
    for t in range(1, q+1):
        w = (K*c).copy(); w[t:] = 0
        gens.append(np.concatenate([w.ravel(), np.zeros(n)])/consts(q, K)[t-1])
    A = np.array(gens).T
    A2 = np.hstack([A, -A]); k = A2.shape[1]
    nrm = lambda y: linprog(np.ones(k), A_eq=A2, b_eq=y, bounds=[(0, None)]*k, method="highs").fun
    low = np.inf                                                  # inf of ||sum a zeta||/sum|a| over sign patterns: minimize the norm on each face
    for sg in itertools.product((-1, 1), repeat=n) if n <= 8 else []:
        sg = np.array(sg, float)
        # variables: representation p (k), a = sg*t with t >= 0, sum t = 1
        Aeq = np.zeros((2*n+1, k+n)); Aeq[:2*n, :k] = A2
        Aeq[n:2*n, k:] = -np.diag(sg); Aeq[2*n, k:] = 1
        beq = np.zeros(2*n+1); beq[2*n] = 1
        low = min(low, linprog(np.concatenate([np.ones(k), np.zeros(n)]), A_eq=Aeq, b_eq=beq, bounds=[(0, None)]*(k+n), method="highs").fun)
    return nrm(x), nrm(xp), low


for K, bound in ((1, 14), (3, 28)):
    top = 0
    for q, J in [(1, 2), (1, 4), (2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (3, 3), (4, 2), (5, 2), (4, 3), (6, 2)]:
        t0 = time.time(); best, bc = 0, None
        while time.time() - t0 < budget:
            c = [[rnd.choice((-1, 1))*rnd.choice((0, 1, rnd.random())) for _ in range(J)] for _ in range(q)]
            val, _ = value(c, K)
            step = 1.0
            fail = 0
            while fail < 60 and time.time() - t0 < budget:
                e = [r[:] for r in c]
                for _ in range(rnd.choice((1, 1, 2, 3))):
                    t, i = rnd.randrange(q), rnd.randrange(J)
                    e[t][i] = rnd.choice((e[t][i] + step*rnd.gauss(0, 1), 0.0, e[(t+1) % q][i], -e[t][i], e[t][rnd.randrange(J)]))
                w, _ = value(e, K)
                if w > val + 1e-12:
                    c, val, fail = e, w, 0
                else:
                    fail += 1
                    if fail % 15 == 0:
                        step *= .4
            if val > best:
                best, bc = val, c
        mx = max(abs(a) for r in bc for a in r)
        fc = [[Fr(a/mx).limit_denominator(60) for a in r] for r in bc]
        ex, arg = value(fc, K)
        lam, _, _ = lam_max(fc, K)
        fcl = [[lam*a for a in r] for r in fc]
        chk = lp_check([[float(a) for a in r] for r in fcl], arg[0], arg[1], K) if q*J <= 8 else None
        top = max(top, best)
        print(f"K={K} q={q} |I|={J}: worst constant found {best:.5f}  (lemma: {bound}); rational point: {ex} = {float(ex):.5f}"
              + (f"; LP: ||x||={chk[0]:.4f} ||x'||={chk[1]:.4f} l1-lower={chk[2]:.4f}" if chk else ""), flush=True)
    print(f"--- K={K}: largest value {top:.5f}, bound of the lemma {bound}", flush=True)
