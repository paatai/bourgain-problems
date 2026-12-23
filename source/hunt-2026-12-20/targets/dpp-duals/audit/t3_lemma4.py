"""Audit test 3: Lemma 4 of CONSTRUCTOR.md,  V_s(f+g) >= (1 - 4 eps_m)(V_s(f)+V_s(g)),  f, g >= 0, |s| = m,
eps_m = (sum_{l>m} eta_l^2)^(1/2).

 A. WORST CASE by dynamic programming.  For a node of level l let c_l(x) = min V(f+g) subject to V(f) = x, V(g) = 1-x.
    c_L = 1, and c_l is computed from c_{l+1} by minimising over the two children (the four sign patterns of the two
    maxima are linear 2x2 systems).  x runs over a grid, so the result is an attained value (up to rounding); every
    point of the grid carries back-pointers, and explicit extremal f, g are rebuilt and re-evaluated with exact fractions.
 B. The identities inside the proof (D_u, (4.1), (4.2), telescoping, Lambda <= (8/3) sqrt2 eps_m A_s) with exact fractions
    on random and on the extremal functions.
 C. random and hill-climbing search, L up to 12.
"""
import numpy as np, math, random, sys
from fractions import Fraction as F
etaf = lambda l: 1/(4*l)
eta = lambda l: F(1, 4*l)
def eps(m, L=None):
    tail = math.pi**2/6 - sum(1/l**2 for l in range(1, m+1)) if L is None else sum(1/l**2 for l in range(m+1, L+1))
    return math.sqrt(tail)/4

def V_exact(f, L, m):
    v = [abs(x) for x in f]
    for l in range(L, m, -1):
        h = eta(l); v = [(v[2*i]+v[2*i+1])/2 + h*abs(v[2*i]-v[2*i+1])/2 for i in range(len(v)//2)]
    return v[0]

def dp(L, K):
    """returns c[l] on the grid x = 0..K-1 over K-1 and back-pointers"""
    x = np.linspace(0, 1, K)
    c = {L: np.ones(K)}; back = {}
    X0, X1 = np.meshgrid(x, x, indexing="ij")
    for l in range(L-1, -1, -1):
        h = etaf(l+1); cn = c[l+1]; C0, C1 = np.meshgrid(cn, cn, indexing="ij")
        best = np.full(K, np.inf); bp = [None]*K
        for sf in (1, -1):
            for sg in (1, -1):
                # x  = (1+sf h)/2 A0 X0 + (1-sf h)/2 A1 X1 ; 1-x = (1+sg h)/2 A0 (1-X0) + (1-sg h)/2 A1 (1-X1)
                a11, a12 = (1+sf*h)/2*X0, (1-sf*h)/2*X1
                a21, a22 = (1+sg*h)/2*(1-X0), (1-sg*h)/2*(1-X1)
                det = a11*a22-a12*a21
                with np.errstate(divide="ignore", invalid="ignore"):
                    for j in range(K):
                        A0 = (x[j]*a22-(1-x[j])*a12)/det; A1 = (a11*(1-x[j])-a21*x[j])/det
                        ok = (np.abs(det) > 1e-13) & (A0 >= -1e-12) & (A1 >= -1e-12)
                        ok &= sf*(A0*X0-A1*X1) >= -1e-12
                        ok &= sg*(A0*(1-X0)-A1*(1-X1)) >= -1e-12
                        if not ok.any(): continue
                        val = (A0*C0+A1*C1)/2+h*np.abs(A0*C0-A1*C1)/2
                        val = np.where(ok, val, np.inf); k = np.argmin(val)
                        if val.flat[k] < best[j]-1e-15:
                            i0, i1 = np.unravel_index(k, val.shape)
                            best[j] = val.flat[k]; bp[j] = (i0, i1, max(0., A0.flat[k]), max(0., A1.flat[k]))
        # the pattern "both children equal to x" (determinant 0) gives c_{l+1}(x)
        for j in range(K):
            if cn[j] < best[j]: best[j] = cn[j]; bp[j] = (j, j, 1., 1.)
        c[l] = best; back[l] = bp
    return x, c, back

def rebuild(x, back, L, m, j):
    """explicit (f,g) on the leaves below a node of level m, from the back-pointers, as fractions"""
    nodes = [(j, F(1))]
    for l in range(m, L):
        nxt = []
        for (jj, A) in nodes:
            i0, i1, A0, A1 = back[l][jj]
            nxt += [(i0, A*F(A0).limit_denominator(10**6)), (i1, A*F(A1).limit_denominator(10**6))]
        nodes = nxt
    X = [F(int(jj), len(x)-1) for jj, _ in nodes]
    return [A*t for (_, A), t in zip(nodes, X)], [A*(1-t) for (_, A), t in zip(nodes, X)]

def proof_identities(f, g, L, m):
    """exact check of every displayed formula in the proof of Lemma 4 (node s of level m, f, g on the leaves below s)"""
    n = L-m
    def lev(h):
        v = [[abs(z) for z in h]]
        for l in range(L, m, -1):
            e = eta(l); w = v[-1]; v.append([(w[2*i]+w[2*i+1])/2+e*abs(w[2*i]-w[2*i+1])/2 for i in range(len(w)//2)])
        return v[::-1]                                # v[d] = values at level m+d
    a, b = lev(f), lev(g)
    A = [[p+q for p, q in zip(u, v)] for u, v in zip(a, b)]
    lam = [[p/q if q > 0 else F(0) for p, q in zip(u, v)] for u, v in zip(a, A)]
    P = [F(1)]; Lam = F(0); S1 = F(0); S2 = F(0); tel = F(0)
    for d in range(n):
        e = eta(m+d+1); NP = []
        for u in range(2**d):
            a0, a1, b0, b1 = a[d+1][2*u], a[d+1][2*u+1], b[d+1][2*u], b[d+1][2*u+1]
            qf = ((1+e)/2, (1-e)/2) if a0 >= a1 else ((1-e)/2, (1+e)/2)
            qg = ((1+e)/2, (1-e)/2) if b0 >= b1 else ((1-e)/2, (1+e)/2)
            l0 = lam[d][u]; q = [l0*qf[i]+(1-l0)*qg[i] for i in (0, 1)]
            assert q[0]+q[1] == 1 and all((1-e)/2 <= z <= (1+e)/2 for z in q)
            Au = A[d][u]; Ac = (A[d+1][2*u], A[d+1][2*u+1]); lc = (lam[d+1][2*u], lam[d+1][2*u+1])
            Df = a[d][u]-q[0]*a0-q[1]*a1; Dg = b[d][u]-q[0]*b0-q[1]*b1; D = Au-q[0]*Ac[0]-q[1]*Ac[1]
            assert Df >= 0 and Dg >= 0 and D == Df+Dg
            assert D == sum((qf[i]-qg[i])*(lc[i]-l0)*Ac[i] for i in (0, 1))
            r1 = sum(q[i]*abs(lc[i]-l0)*Ac[i] for i in (0, 1)); assert D <= F(8, 3)*e*r1
            r2 = sum(q[i]*(lc[i]-l0)**2*Ac[i] for i in (0, 1))
            r3 = sum(q[i]*lc[i]**2*Ac[i] for i in (0, 1))-l0**2*Au
            assert r2 == r3+2*l0*Df-l0**2*D and r2 <= r3+2*D
            Lam += P[u]*D; S1 += e*P[u]*r1; S2 += P[u]*r2
            NP += [P[u]*q[0], P[u]*q[1]]
        P = NP
    As = A[0][0]; EA = sum(p*z for p, z in zip(P, A[n]))
    assert Lam == As-EA and 0 <= Lam <= As
    fg = lev([p+q for p, q in zip(f, g)])[0][0]
    assert EA <= fg                                    # (1.2)
    assert S2 <= As+Lam and Lam <= F(8, 3)*S1
    e2 = sum((eta(l)**2 for l in range(m+1, L+1)), F(0))
    assert Lam**2 <= F(128, 9)*e2*As**2                # ((8/3) sqrt 2)^2 = 128/9
    return fg, As, Lam

if __name__ == "__main__":
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 61
    L = 12
    x, c, back = dp(L, K)
    print("A. worst loss 1 - min V(f+g)/(V(f)+V(g)), L = %d, grid %d" % (L, K))
    mx = 0
    for m in range(L):
        j = int(np.argmin(c[m])); loss = 1-c[m][j]
        f, g = rebuild(x, back, L, m, j)
        fg, As, Lam = proof_identities(f, g, L, m)
        ex = float(1-fg/As)
        assert ex <= 4*eps(m, L) and ex <= 4*eps(m)
        mx = max(mx, ex/eps(m, L))
        print("   m=%2d  loss (dp) %.5f  loss (rebuilt, exact) %.5f  4 eps_m(L) %.5f   ratio to eps_m(L) %.3f   at x = %.3f"
              % (m, loss, ex, 4*eps(m, L), ex/eps(m, L), x[j]))
    print("   largest ratio %.3f (the lemma allows 4)" % mx)
    # deep trees: only values, m large
    for LL, ms in ((40, (0, 1, 5, 10, 20)),):
        xx, cc, _ = dp(LL, 41)
        print("   L=%d:" % LL, [(m, round(1-cc[m].min(), 4), "eps_m(L)=%.4f" % eps(m, LL), "ratio %.3f" % ((1-cc[m].min())/eps(m, LL))) for m in ms])

    random.seed(11); cnt = 0; worst = 0
    for tr in range(3000):
        m = random.randint(0, 8); n = random.randint(1, 5 if tr % 10 else 7); LL = m+n
        k = random.random()
        if k < .25: f = [F(random.randint(0, 9)) for _ in range(2**n)]; g = [F(random.randint(0, 9)) for _ in range(2**n)]
        elif k < .5:
            f = [F(random.random() < .5) for _ in range(2**n)]; g = [1-z for z in f]
        elif k < .75:
            p = random.random(); f = [F(random.random() < p)*random.choice([1, 10, 100]) for _ in range(2**n)]
            g = [F(random.random() < p)*random.choice([1, 10, 100]) for _ in range(2**n)]
        else:
            f = [F(int(z*1000), 1000) for z in np.random.default_rng(tr).beta(.3, .3, 2**n)]; g = [1-z for z in f]
        fg, As, Lam = proof_identities(f, g, LL, m); cnt += 1
        if As > 0: worst = max(worst, float(1-fg/As)/eps(m, LL))
    print("B. every displayed formula of the proof, exact fractions: %d random pairs; largest loss/eps_m(L) %.3f" % (cnt, worst))

    # C hill climbing directly on f, g (float), L = 12, m = 0, 1, 2, 4
    def Vf(f, L, m):
        v = np.abs(f)
        for l in range(L, m, -1):
            p, q = v[0::2], v[1::2]; v = (p+q)/2+etaf(l)*np.abs(p-q)/2
        return v[0]
    rng = np.random.default_rng(8)
    for m in (0, 1, 2, 4):
        LL = 12 if m >= 2 else 10; n = LL-m; best = 0
        for start in range(3):
            f = rng.random(2**n); g = 1-f if start else rng.random(2**n); cur = 1-Vf(f+g, LL, m)/(Vf(f, LL, m)+Vf(g, LL, m))
            step = .5
            for it in range(6000):
                d = rng.integers(0, n+1); i = rng.integers(0, 2**d); sl = slice(i << (n-d), (i+1) << (n-d))
                f2, g2 = f.copy(), g.copy()
                if rng.random() < .5: f2[sl] *= np.exp(step*rng.normal())
                else:
                    t = np.clip(step*rng.normal(), -1, 1); tot = f2[sl]+g2[sl]; f2[sl] = np.clip(f2[sl]+t*tot, 0, tot); g2[sl] = tot-f2[sl]
                z = 1-Vf(f2+g2, LL, m)/(Vf(f2, LL, m)+Vf(g2, LL, m))
                if z > cur: f, g, cur = f2, g2, z
                if it % 1500 == 1499: step *= .5
            best = max(best, cur)
        assert best <= 4*eps(m, LL)
        print("C. hill climbing m=%d L=%d: best loss %.4f = %.3f eps_m(L)" % (m, LL, best, best/eps(m, LL)))
