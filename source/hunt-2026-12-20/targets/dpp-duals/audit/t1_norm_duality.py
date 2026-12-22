"""Audit test 1 (independent of the constructor's scripts): the norm of X_L, its dual norm, Section 1.

Derived by the auditor (not in CONSTRUCTOR.md):
  ||f||_L = max_Q E_Q|f| over admissible Q, the set of admissible measures is convex and compact, hence
  the unit ball of X_L^* is {w : |w| <= Q for some admissible Q}, and ||w||_* = N_root(w), where
      N_t = |w(t)|,   N_s = max( N_s0 + N_s1 , 2/(1+eta) * max(N_s0, N_s1) ).
  In the normalised coordinates w = sum b_t w_t:   M_t = |b_t|,
      M_s = max( M_s0, M_s1, (1+eta)/2 * (M_s0 + M_s1) ).

Checks, all with exact fractions unless marked LP:
 A. primal recursion = max over ALL sign choices of the tilts (extreme admissible kernels), L <= 3 (2^7 kernels)
 B. dual recursion = LP value of max <f,w> s.t. ||f|| <= 1 (epigraph LP), L <= 5 (scipy HiGHS, float)
 C. dual recursion = max over the explicit norming function, exact: build f with ||f|| = 1, <f,w> = ||w||_*
 D. Section 1: ||J|| = 1 isometry, ||R|| <= 1, R J = id, atoms (1.3), (1.4), 1.2, for random L <= 7
"""
from fractions import Fraction as F
import itertools, random
import numpy as np
from scipy.optimize import linprog

random.seed(20261222)
eta = lambda l: F(1, 4*l)

def V(f, L, m=0):
    """list of V_s(f), |s| = m; the leaf t is the integer with binary digits t_1...t_L (t_1 most significant)"""
    v = [abs(x) for x in f]
    for l in range(L, m, -1):
        h = eta(l)
        v = [max((1+h)*v[2*i]+(1-h)*v[2*i+1], (1-h)*v[2*i]+(1+h)*v[2*i+1])/2 for i in range(len(v)//2)]
    return v

def N(w, L):
    n = [abs(x) for x in w]
    for l in range(L, 0, -1):
        h = eta(l)
        n = [max(n[2*i]+n[2*i+1], 2/(1+h)*max(n[2*i], n[2*i+1])) for i in range(len(n)//2)]
    return n[0]

def Pi(m):
    p = F(1)
    for l in range(1, m+1): p *= 1+eta(l)
    return p

# A -----------------------------------------------------------------------------------------------------------------
cnt = 0
for L in (1, 2, 3):
    nodes = [(d, i) for d in range(L) for i in range(2**d)]
    for trial in range(40 if L == 3 else 100):
        f = [F(random.randint(-9, 9), random.randint(1, 5)) for _ in range(2**L)]
        best = F(-1)
        for sg in itertools.product((1, -1), repeat=len(nodes)):
            sgn = dict(zip(nodes, sg)); tot = F(0)
            for t in range(2**L):
                q = F(1)
                for d in range(L):
                    node, bit = t >> (L-d), (t >> (L-d-1)) & 1
                    q *= (1 + eta(d+1)*sgn[(d, node)]*(1 if bit == 0 else -1))/2
                tot += q*abs(f[t])
            best = max(best, tot)
        assert best == V(f, L)[0]; cnt += 1
print("A. primal recursion = max over all extreme admissible measures (exact): %d functions, L <= 3" % cnt)

# B -----------------------------------------------------------------------------------------------------------------
def dual_lp(w, L):
    """max <f,w>, f >= 0, epigraph variables z_s >= both affine forms of the children, z_root <= 1 (w >= 0)"""
    # variables: z over all nodes, level by level; leaves = f
    off = [2**d - 1 for d in range(L+1)]; nv = 2**(L+1)-1
    A, b = [], []
    for d in range(L):
        h = 1/(4*(d+1))
        for i in range(2**d):
            for s in (1, -1):
                row = np.zeros(nv); row[off[d]+i] = -1
                row[off[d+1]+2*i] = (1+s*h)/2; row[off[d+1]+2*i+1] = (1-s*h)/2
                A.append(row); b.append(0)
    row = np.zeros(nv); row[0] = 1; A.append(row); b.append(1)
    c = np.zeros(nv); c[off[L]:] = -np.array([float(x) for x in w])
    r = linprog(c, A_ub=np.array(A), b_ub=b, bounds=[(0, None)]*nv, method="highs")
    return -r.fun
worst = 0
for L in (1, 2, 3, 4, 5):
    for trial in range(25):
        w = [F(random.randint(0, 9)) if random.random() < .6 else F(0) for _ in range(2**L)]
        if not any(w): continue
        a, b = float(N(w, L)), dual_lp(w, L)
        worst = max(worst, abs(a-b)/a)
assert worst < 1e-8
print("B. dual recursion = LP value: L <= 5, max relative difference %.1e" % worst)

# C -----------------------------------------------------------------------------------------------------------------
def norming(w, L):
    """f >= 0 with ||f|| = 1 and <f,w> = N(w), built from the root down.
    At s: if N_s = N_s0+N_s1, both children get V = V_s (then V_s = V_s0 = V_s1 = v) ; otherwise put everything on the
    larger child: V_si = 2 v/(1+eta), other child 0."""
    levels = [[abs(x) for x in w]]
    for l in range(L, 0, -1):
        n = levels[-1]; h = eta(l)
        levels.append([max(n[2*i]+n[2*i+1], 2/(1+h)*max(n[2*i], n[2*i+1])) for i in range(len(n)//2)])
    levels = levels[::-1]
    v = [F(1)]
    for d in range(L):
        h = eta(d+1); nv = []
        for i in range(2**d):
            a, b = levels[d+1][2*i], levels[d+1][2*i+1]
            if levels[d][i] == a+b: nv += [v[i], v[i]]
            elif a >= b: nv += [2*v[i]/(1+h), F(0)]
            else: nv += [F(0), 2*v[i]/(1+h)]
        v = nv
    return v
cnt = 0
for trial in range(400):
    L = random.randint(1, 8)
    p = random.random()
    w = [F(random.randint(-9, 9), random.randint(1, 4)) if random.random() < p else F(0) for _ in range(2**L)]
    f = norming(w, L)
    assert V(f, L)[0] == 1 and sum(x*abs(y) for x, y in zip(f, w)) == N(w, L)
    # and the inequality <f,w> <= ||f|| ||w||_* on random pairs
    g = [F(random.randint(-9, 9)) for _ in range(2**L)]
    assert abs(sum(x*y for x, y in zip(g, w))) <= V(g, L)[0]*N(w, L)
    cnt += 1
print("C. norming functions and Hoelder inequality (exact): %d functionals, L <= 8" % cnt)

# D -----------------------------------------------------------------------------------------------------------------
for trial in range(300):
    L = random.randint(1, 7); M = random.randint(0, L)
    f = [F(random.randint(-9, 9)) for _ in range(2**M)]
    Jf = [f[t >> (L-M)] for t in range(2**L)]
    assert V(Jf, L)[0] == V(f, M)[0]
    g = [F(random.randint(-9, 9)) for _ in range(2**L)]
    Rg = [sum(g[s << (L-M):(s+1) << (L-M)])/2**(L-M) for s in range(2**M)]
    assert V(Rg, M)[0] <= V(g, L)[0]
    RJf = [sum(Jf[s << (L-M):(s+1) << (L-M)])/2**(L-M) for s in range(2**M)]
    assert RJf == f
    # level form 1.2, (with a different order of evaluation)
    assert V(V(g, L, M), M)[0] == V(g, L)[0]
    # atoms (1.3)
    t = random.randrange(2**L); y = [F(0)]*2**L; y[t] = 2**L/Pi(L)
    vs = V(y, L, M)
    assert all(vs[s] == (2**M/Pi(M) if s == t >> (L-M) else 0) for s in range(2**M))
    w = [F(0)]*2**L; w[t] = Pi(L)/2**L
    assert V(y, L)[0] == 1 and N(w, L) == 1 and w[t]*y[t] == 1
    # (1.4)
    if M < L:
        a, b = V(g, L, M+1)[0]*Pi(M+1)/2**(M+1), V(g, L, M+1)[1]*Pi(M+1)/2**(M+1)
        h = eta(M+1)
        assert V(g, L, M)[0]*Pi(M)/2**M == a+b-2*h/(1+h)*min(a, b)
    # subadditivity, monotonicity
    g2 = [F(random.randint(-9, 9)) for _ in range(2**L)]
    assert V([x+y for x, y in zip(g, g2)], L)[0] <= V(g, L)[0]+V(g2, L)[0]
    assert V([x*F(random.randint(0, 4), 4) for x in g], L)[0] <= V(g, L)[0]
print("D. Section 1 (J, R, levels, atoms, (1.4), triangle inequality, lattice property), exact: 300 random cases, L <= 7")
