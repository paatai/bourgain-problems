# Own check of Section 4: the opening map O_m, formula (4.3) for one stage, T_m, Y_m (sizes for p = 1), {Gam_m, F}.  One core.
import os
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import itertools, math
import numpy as np, sympy as sp
rng = np.random.default_rng(7)
def adj(x, y): return sum(abs(a - b) for a, b in zip(x, y)) == 1
def nm(x): return sum(map(abs, x))
def test(d, RL, j, l, eps, p, lam):
    Lam = [x for x in itertools.product(range(-RL, RL + 1), repeat=d) if nm(x) <= RL]; ix = {x: i for i, x in enumerate(Lam)}; N = len(Lam)
    V = rng.uniform(-1, 1, N); Hf = np.diag(V) + eps * np.array([[adj(x, y) for y in Lam] for x in Lam])
    B = [x for x in Lam if nm(tuple(a - b for a, b in zip(x, j))) <= l]; Bp = [x for x in B if x != j]; iB = [ix[x] for x in Bp]; J = ix[j]
    X = [i for i in range(N) if i != J]
    chi = np.array([1. * adj(x, j) for x in Bp]); HB = Hf[np.ix_(iB, iB)]
    xi = rng.uniform(-1.2, 1.2); f = -eps * np.linalg.solve(HB - xi * np.eye(len(Bp)), chi); Vj = xi - eps * chi @ f; Hf[J, J] = Vj; V[J] = Vj
    c = (1 + f @ f) ** -.5; M = -(eps * c / (1 + c)) * (np.outer(f, chi) + np.outer(chi, f)) + (c / (1 + c)) ** 2 * (Vj - xi) * np.outer(f, f)
    rho = .3
    def O(th, y, z):
        u = z.copy(); zeta = (rho + y) ** .5 * np.exp(-1j * th); t = f @ z[iB]
        u[J] = c * zeta - c * t; u[iB] = c * zeta * f + z[iB] - c * c / (1 + c) * t * f
        return u, zeta, t
    g = lambda s: lam * s ** (p + 1) / (p + 1)
    err = 0
    for rep in range(5):
        th, y = rng.uniform(0, 6), rng.uniform(-.1, .1); z = rng.normal(size=N) + 1j * rng.normal(size=N); z[J] = 0
        u, zeta, t = O(th, y, z)
        lhs = (u.conj() @ Hf @ u).real + g(abs(u) ** 2).sum()
        HX = Hf.copy(); HX[J, :] = 0; HX[:, J] = 0; HX[np.ix_(iB, iB)] += M
        T = 0
        for a, x in enumerate(Bp):
            for w in Lam:
                if adj(x, w) and w not in B: T += 2 * eps * (np.conj(c * zeta * f[a] - c * c / (1 + c) * t * f[a]) * z[ix[w]]).real
        Y = g(abs(u[[ix[x] for x in B]]) ** 2).sum(); rest = sum(g(abs(z[i]) ** 2) for i in range(N) if Lam[i] not in B)
        rhs = xi * (rho + y) + (z.conj() @ HX @ z).real + T + Y + rest
        err = max(err, abs(lhs - rhs))
    # canonical: omega0(DO a, DO b) = omega(a,b); omega0 on C^N: 2 Im <a,b>; dtheta ^ dy part has the sign given by the bracket
    th, y = 1.1, .05; z = rng.normal(size=N) + 1j * rng.normal(size=N); z[J] = 0; h = 1e-5
    def D(a): return (O(th + h * a[0], y + h * a[1], z + h * a[2])[0] - O(th - h * a[0], y - h * a[1], z - h * a[2])[0]) / (2 * h)
    e2 = 0
    for rep in range(5):
        v = []
        for _ in range(2):
            q = rng.normal(size=N) + 1j * rng.normal(size=N); q[J] = 0; v.append((rng.normal(), rng.normal(), q))
        a, b = v
        lhs = 2 * (np.vdot(D(a), D(b))).imag; rhs = -(a[0] * b[1] - a[1] * b[0]) + 2 * np.vdot(a[2], b[2]).imag
        e2 = min(max(e2, abs(lhs - rhs)), max(e2, abs(lhs + (a[0] * b[1] - a[1] * b[0]) * -1 - 2 * np.vdot(a[2], b[2]).imag)))
    return err, e2
for a in ((1, 14, (5,), 4, .3, 1, .7), (1, 14, (-3,), 3, -.6, 2, -1.3), (2, 6, (1, 1), 2, .25, 1, .7), (2, 7, (0, 2), 3, .1, 3, .4)):
    e1, e2 = test(*a); print(f'(4.3) at the first stage, d={a[0]}, l={a[3]}, eps={a[4]}, p={a[5]}: largest error {e1:.1e}; O_m preserves the symplectic form up to {e2:.1e}')

# ---- sizes of the four parts of |Y_m| for p = 1, d = 1, l = 2 (z on 4 sites), as r -> 0 with rho = r^(4/3): fitted exponents
def Ynorm(r, s=1., a=.75, tau=1.3, order=4, p=1):
    rho = tau * r ** (4 / 3); sites = [-2, -1, 1, 2]; f = {-2: .002, -1: .03, 1: -.04, 2: .001}; c = (1 + sum(v * v for v in f.values())) ** -.5
    w = [math.exp(a * abs(x)) for x in sites]; n = 4
    from collections import defaultdict
    def mul(F, G):
        R = defaultdict(float)
        for m, v in F.items():
            for q, u in G.items():
                k = tuple(x + y for x, y in zip(m, q))
                if k[1] <= order: R[k] += v * u
        return R
    # monomial: (k, l, al(4), be(4)); all coefficients real
    zeta = {(-1, i) + (0,) * 8: float(sp.binomial(sp.Rational(1, 2), i)) * rho ** (.5 - i) for i in range(order + 1)}
    zb = {(1,) + m[1:]: v for m, v in zeta.items()}
    def lin(co, bar): return {(0, 0) + tuple((1 if (u == x + 4 * bar) else 0) for u in range(8)): co[x] for x in range(4) if co[x]}
    Y = defaultdict(float)
    for x in [0] + sites:
        ph = c if x == 0 else c * f[x]
        co = [(-c * f[y] if x == 0 else (x == y) - c * c / (1 + c) * f[x] * f[y]) for y in sites]
        v = defaultdict(float, {m: ph * u for m, u in zeta.items()}); vb = defaultdict(float, {m: ph * u for m, u in zb.items()})
        for m, u in lin(co, 0).items(): v[m] += u
        for m, u in lin(co, 1).items(): vb[m] += u
        q = mul(v, vb); P = q
        for _ in range(p): P = mul(P, q)
        for m, u in P.items(): Y[m] += u / (p + 1)
    def nr(F): return sum(abs(v) * math.exp(s * abs(m[0])) * r ** (2 * m[1]) * math.prod((r / w[i % 4]) ** m[2 + i] for i in range(8)) for m, v in F.items())
    def dv(F, i): return {m[:i] + (m[i] - 1,) + m[i + 1:]: v * m[i] for m, v in F.items() if m[i]}
    Y = {m: v for m, v in Y.items() if abs(v) > 1e-14 * rho ** (p + 1 - m[1])}
    A = nr(dv(Y, 1)); Bt = nr({m: v * m[0] for m, v in Y.items() if m[0]}) / r ** 2
    C = max(w[i % 4] * nr(dv(Y, 2 + i)) / r for i in range(8)); DD = max(w[i % 4] * w[k % 4] * nr(dv(dv(Y, 2 + i), 2 + k)) for i in range(8) for k in range(8))
    return np.array([A, Bt, C, DD])
rs = [1e-3, 1e-4, 1e-5, 1e-6]
for p in (1, 2):
    T = np.array([Ynorm(r, p=p) for r in rs]); sl = np.log(T[1:] / T[:-1]) / np.log(np.array(rs)[1:] / np.array(rs)[:-1])[:, None]
    print(f'Y_m, p={p}: exponents in r of ||d_y||, r^-2||d_theta||, r^-1 w||d_x||, ww||d_x d_x\'||: ' + ' '.join(f'{x:.3f}' for x in sl[-1]) + f'   (text: {4 * p / 3:.3f} {(4 * p - 1) / 3:.3f} {(4 * p - 1) / 3:.3f} {4 * p / 3:.3f});  largest |Y_m|/rho^(p-1/4) = {max(max(t) / (1.3 * r ** (4 / 3)) ** (p - .25) for t, r in zip(T, rs)):.2f}')
