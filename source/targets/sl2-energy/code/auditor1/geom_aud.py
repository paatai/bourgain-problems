"""AUDITOR1 checks for CONSTRUCTOR.md Lemma 4.2 (Assumption (A) for the chart S^nat of the cone det=0),
Lemma 4.4 and the numeric bound (4.1).

Part E: exact polynomial identities (sympy). These are proofs of the identities used in AUDITOR1.md.
Part N: float64 Monte Carlo. EVIDENCE ONLY (not proofs); it corroborates the explicit constants of the
        completed proof in AUDITOR1.md Section 3 and their independence of delta.

Coordinates: xi = (x11, x12, x21, x22) in R^4 = M_2(R), Frobenius norm, Q(xi) = det xi = xi1 xi4 - xi2 xi3,
R(xi) = (xi4, -xi3, -xi2, xi1), so det(x+y) = det x + det y + x.Ry.
Chart: e(u) = (1, u1, u2, u1 u2), Re(u) = (u1 u2, -u2, -u1, 1), S^nat = {s e(u): 28.5<=s<=31.5, |u|<=3},
centres a = 30 e(u_a), |u_a| <= 3 - delta^{1/2}/40; plate Pi_{a,delta}: axes (n_a, f1, f2, f_r),
half-sides 9*(delta, delta^{1/2}, delta^{1/2}, 1)  (full sides 18 delta, 18 delta^{1/2}, 18 delta^{1/2}, 18).
pi(x) = (x2/x1, x3/x1) (projective chart coordinate; pi(s e(u)) = u).

Run: python3 geom_aud.py            (about 1-2 minutes)
"""
import sys
import numpy as np
import sympy as sp

rng = np.random.default_rng(20261205)


# ----------------------------------------------------------------------------------------------
# Part E: exact identities
# ----------------------------------------------------------------------------------------------
def part_E():
    u1, u2, v1, v2, h, al, ga = sp.symbols('u1 u2 v1 v2 h alpha gamma')
    X = sp.symbols('x1:5')
    Y = sp.symbols('y1:5')
    A = sp.symbols('a1:5')
    Mv = sp.symbols('m1:5')

    def e(p, q):
        return sp.Matrix([1, p, q, p*q])

    def Rm(z):
        return sp.Matrix([z[3], -z[2], -z[1], z[0]])

    def det4(z):
        return z[0]*z[3] - z[1]*z[2]

    def dot(p, q):
        return sum(pi*qi for pi, qi in zip(p, q))

    def ok(expr, name):
        assert sp.expand(expr) == 0, (name, sp.factor(expr))
        print('OK  E:', name)

    x = sp.Matrix(X); y = sp.Matrix(Y); a = sp.Matrix(A); m = sp.Matrix(Mv)
    ok(det4(x + y) - det4(x) - det4(y) - dot(x, Rm(y)), 'polarisation det(x+y)=det x+det y+x.Ry')
    ok(dot(x, Rm(y)) - dot(Rm(x), y), 'R symmetric')
    ok(sum(Rm(x)[i]**2 for i in range(4)) - sum(xi**2 for xi in X), 'R orthogonal (|Rx|=|x|)')
    assert sp.simplify(Rm(Rm(x)) - x) == sp.zeros(4, 1); print('OK  E: R^2 = I')
    ok(det4(Rm(x)) - det4(x), 'det(Rx) = det x')
    grad = sp.Matrix([sp.diff(det4(x), xi) for xi in X])
    assert sp.simplify(grad - Rm(x)) == sp.zeros(4, 1); print('OK  E: grad det(x) = Rx')
    ok(sum(xi**2 for xi in X) - 2*det4(x) - ((X[0]-X[3])**2 + (X[1]+X[2])**2), '|x|^2-2det x = SOS')
    ok(sum(xi**2 for xi in X) + 2*det4(x) - ((X[0]+X[3])**2 + (X[1]-X[2])**2), '|x|^2+2det x = SOS  => |det x|<=|x|^2/2')

    eu = e(u1, u2); ev = e(v1, v2); Reu = Rm(eu)
    assert sp.simplify(Reu - sp.Matrix([u1*u2, -u2, -u1, 1])) == sp.zeros(4, 1); print('OK  E: R e(u) = Re(u)')
    ok(dot(Reu, ev) - (u1 - v1)*(u2 - v2), 'Re(u).e(v) = (u1-v1)(u2-v2)   [exact normal offset]')
    ok(dot(eu, eu) - (1 + u1**2)*(1 + u2**2), '|e(u)|^2 = (1+u1^2)(1+u2^2) = |Re(u)|^2')
    ok(dot(eu, Reu), 'e(u).Re(u) = 0')
    ok(dot(sp.diff(eu, u1), Reu), 'd1 e(u).Re(u) = 0 (tangency)')
    ok(dot(sp.diff(eu, u2), Reu), 'd2 e(u).Re(u) = 0 (tangency)')
    ok(det4(eu), 'det e(u) = 0')
    d1, d2 = u1 - v1, u2 - v2
    assert sp.simplify(eu - ev - sp.Matrix([0, d1, d2, v2*d1 + v1*d2 + d1*d2])) == sp.zeros(4, 1)
    print('OK  E: e(u)-e(v) = (0,D1,D2,v2 D1+v1 D2+D1 D2)  [exact quadratic expansion]')
    # explicit nearby cone point y = x1 e(pi(x)):  x - y = (0,0,0,det x / x1)
    yv = X[0]*e(X[1]/X[0], X[2]/X[0])
    diff = sp.simplify(x - yv)
    assert sp.simplify(diff - sp.Matrix([0, 0, 0, det4(x)/X[0]])) == sp.zeros(4, 1)
    print('OK  E: x - x1 e(pi(x)) = (0,0,0,det(x)/x1)   [dist(x, cone) <= |det x|/x1]')
    # frame identity: for |a|=1, det a=0, m.a=0, m.Ra=0:  det(alpha Ra + gamma a + m) = det m + alpha gamma
    lhs = det4(al*Rm(a) + ga*a + m) - det4(m) - al*ga
    rhs = al**2*det4(a) + ga**2*det4(a) + al*ga*(dot(a, a) - 1) + al*dot(a, m) + ga*dot(Rm(a), m)
    ok(lhs - rhs, 'det(alpha n + gamma f + m) = det m + alpha*gamma + (terms vanishing when |a|=1, det a=0, m in mid-plane)')
    # E_0 as a graph y3 = F(y1,y2) = y1 y2 / h in L_0 = {xi1 = h}
    y1s, y2s = sp.symbols('y1 y2')
    F = y1s*y2s/h
    H = sp.hessian(F, (y1s, y2s))
    assert sp.simplify(H.det() + 1/h**2) == 0; print('OK  E: det Hess F = -1/h^2 != 0 (E_0 has nonvanishing Gaussian curvature)')
    K = H.det()/(1 + sp.diff(F, y1s)**2 + sp.diff(F, y2s)**2)**2
    Kexp = -1/h**2/(1 + (u1**2 + u2**2))**2
    assert sp.simplify(K.subs({y1s: h*u1, y2s: h*u2}) - Kexp) == 0
    print('OK  E: Gaussian curvature of E_0 at h e(u) = -h^-2 (1+|u|^2)^-2')
    vt = sp.Matrix([1, 0])
    assert (vt.T*H*vt)[0] == 0
    print('OK  E: LP printed condition |<v,D^2F v>| >= c0|v|^2 FAILS at v=(1,0) (value 0): E_0 is NOT LP-"nondegenerate" as printed')
    w = sp.Matrix(sp.symbols('w1 w2'))
    assert sp.simplify((H*w).dot(H*w) - (w[0]**2 + w[1]**2)/h**2) == 0
    print('OK  E: |D^2F w| = |w|/h (nonsingular Hessian; the condition LP evidently intend)')


# ----------------------------------------------------------------------------------------------
# Part N: numerics (float64), evidence only
# ----------------------------------------------------------------------------------------------
def e_of(u):
    u = np.atleast_2d(u)
    return np.stack([np.ones(len(u)), u[:, 0], u[:, 1], u[:, 0]*u[:, 1]], axis=1)


def Rv(z):
    return np.stack([z[..., 3], -z[..., 2], -z[..., 1], z[..., 0]], axis=-1)


def det4(z):
    return z[..., 0]*z[..., 3] - z[..., 1]*z[..., 2]


def frames(u, rotate=False):
    """Orthonormal frames (n, f1, f2, fr) at cone points s e(u) (independent of s). Shape (k,4,4): rows."""
    u = np.atleast_2d(u)
    eu = e_of(u)
    ne = np.linalg.norm(eu, axis=1)[:, None]
    fr = eu/ne
    n = Rv(eu)/ne
    d1 = np.stack([np.zeros(len(u)), np.ones(len(u)), np.zeros(len(u)), u[:, 1]], axis=1)
    d2 = np.stack([np.zeros(len(u)), np.zeros(len(u)), np.ones(len(u)), u[:, 0]], axis=1)
    g1 = d1 - (d1*fr).sum(1)[:, None]*fr
    g1 /= np.linalg.norm(g1, axis=1)[:, None]
    g2 = d2 - (d2*fr).sum(1)[:, None]*fr - (d2*g1).sum(1)[:, None]*g1
    g2 /= np.linalg.norm(g2, axis=1)[:, None]
    if rotate:  # arbitrary orthonormal mid-basis: Assumption (A) allows any
        th = rng.uniform(0, 2*np.pi, len(u))[:, None]
        g1, g2 = np.cos(th)*g1 + np.sin(th)*g2, -np.sin(th)*g1 + np.cos(th)*g2
    return np.stack([n, g1, g2, fr], axis=1)


def halfsides(delta):
    return 9.0*np.array([delta, np.sqrt(delta), np.sqrt(delta), 1.0])


def coords(F, a, x):
    """coordinates of x - a in frame F (rows), batched"""
    return np.einsum('kij,kj->ki', F, x - a)


def disc(k, r):
    t = rng.uniform(0, 2*np.pi, k); rr = r*np.sqrt(rng.uniform(0, 1, k))
    return np.stack([rr*np.cos(t), rr*np.sin(t)], axis=1)


def check_frames():
    u = disc(20000, 3.0)
    F = frames(u, rotate=True)
    G = np.einsum('kij,klj->kil', F, F)
    err = np.abs(G - np.eye(4)).max()
    eu = e_of(u)
    tang = np.abs(np.einsum('kj,kj->k', F[:, 1], Rv(eu))).max() + np.abs(np.einsum('kj,kj->k', F[:, 2], Rv(eu))).max()
    print(f'N0 frames: max |F F^T - I| = {err:.2e}; mid vectors tangent: max|f_i.Re| = {tang:.2e}')
    # R n = f_r and det n = 0
    print(f'   max|R n - f_r| = {np.abs(Rv(F[:, 0]) - F[:, 3]).max():.2e}, max|det n| = {np.abs(det4(F[:, 0])).max():.2e}')


def test_A1(delta, k=200000):
    C1 = 1/200
    r0 = 3 - np.sqrt(delta)/40
    ua = disc(k, r0)
    ua[: k//4] *= (r0/np.linalg.norm(ua[: k//4], axis=1))[:, None]  # a quarter on the boundary of E_0'
    a = 30*e_of(ua)
    F = frames(ua, rotate=True)
    t = rng.uniform(-1, 1, (k, 4))
    t[: k//2] = np.sign(t[: k//2])  # half at vertices
    w = np.einsum('ki,kij->kj', C1*halfsides(delta)*t, F)
    x = a + w
    x1 = x[:, 0]
    pi = x[:, 1:3]/x1[:, None]
    dist_bound = np.abs(det4(x))/x1  # = |x - x1 e(pi(x))|
    normal = np.einsum('kj,kj->k', w, F[:, 0])
    print(f'A1 delta={delta:.0e}: x1 in [{x1.min():.4f},{x1.max():.4f}] (need [28.5,31.5]); max|pi(x)| = {np.linalg.norm(pi, axis=1).max():.6f} (need <=3); '
          f'max |det x|/(x1 delta) = {(dist_bound/delta).max():.4f} (need <1; proof: <=0.249); max (x-a).n_a/delta = {(normal/delta).max():.4f}')
    return (dist_bound/delta).max()


def test_A2_cover(delta, k=200000):
    """worst case over the choice of centre: any a = 30 e(u_a) with |u_a - u'| <= delta^{1/2}/30 (u' pulled-in u)."""
    r0 = 3 - np.sqrt(delta)/40
    u = disc(k, 3.0)
    u[: k//4] *= (3.0/np.linalg.norm(u[: k//4], axis=1))[:, None]
    s = rng.uniform(28.5, 31.5, k)
    s[: k//4] = rng.choice([28.5, 31.5], k//4)
    z = rng.normal(size=(k, 4)); z *= (delta*rng.uniform(0, 1, k)**0.25/np.linalg.norm(z, axis=1))[:, None]
    x = s[:, None]*e_of(u) + z
    nu = np.linalg.norm(u, axis=1)
    up = u*np.minimum(1, r0/nu)[:, None]
    ua = up + disc(k, np.sqrt(delta)/30)
    nua = np.linalg.norm(ua, axis=1)
    ua = ua*np.minimum(1, r0/nua)[:, None]  # centres lie in E_0'
    a = 30*e_of(ua)
    F = frames(ua, rotate=True)
    c = coords(F, a, x)
    H = halfsides(delta)
    cn = np.abs(c[:, 0])/H[0]; cm = np.linalg.norm(c[:, 1:3], axis=1)/H[1]; cr = np.abs(c[:, 3])/H[3]
    print(f'A2 delta={delta:.0e}: normalised |normal| max {cn.max():.4f}, |mid| (Euclidean) max {cm.max():.4f}, |long| max {cr.max():.4f}  '
          f'(all < 0.95 => x in 0.95 Pi_a; constructor: 0.12 / 0.65 / 0.92)')
    return max(cn.max(), cm.max(), cr.max())


def grid_centres_near(u0, delta, radius):
    """delta^{1/2}-separated centres: the u-grid of spacing g = delta^{1/2}/30 (|30e(u)-30e(v)| >= 30|u-v|)."""
    g = np.sqrt(delta)/30
    r0 = 3 - np.sqrt(delta)/40
    i0 = np.floor((u0 - radius)/g).astype(int); i1 = np.ceil((u0 + radius)/g).astype(int)
    I, J = np.meshgrid(np.arange(i0[0], i1[0] + 1), np.arange(i0[1], i1[1] + 1), indexing='ij')
    V = np.stack([I.ravel()*g, J.ravel()*g], axis=1)
    keep = (np.linalg.norm(V - u0, axis=1) <= radius) & (np.linalg.norm(V, axis=1) <= r0)
    return V[keep]


def test_overlap(delta, k=40):
    """count centres a (grid set) with x in 2 Pi_a; x = a0 + random point of 2 Pi_{a0}.
    Lemma L (AUDITOR1 Sec. 2.1) gives |pi(x) - u_a| <= 9.1 delta^{1/2} for x in 2 Pi_a, so scanning radius 9.2 delta^{1/2} is complete."""
    H2 = 2*halfsides(delta)
    worst2 = worst1 = 0; maxdu = 0.0
    for _ in range(k):
        u0 = disc(1, 2.9)[0]
        F0 = frames(u0[None], rotate=False)[0]
        x = 30*e_of(u0[None])[0] + (H2*rng.uniform(-1, 1, 4)) @ F0
        V = grid_centres_near(x[1:3]/x[0], delta, 9.2*np.sqrt(delta))
        F = frames(V)
        c = np.einsum('kij,kj->ki', F, x[None] - 30*e_of(V))
        in2 = np.all(np.abs(c) <= H2, axis=1); in1 = np.all(np.abs(c) <= H2/2, axis=1)
        worst2 = max(worst2, in2.sum()); worst1 = max(worst1, in1.sum())
        if in2.any():
            maxdu = max(maxdu, np.linalg.norm(V[in2] - x[1:3]/x[0], axis=1).max()/np.sqrt(delta))
    print(f'Overlap delta={delta:.0e}: max #{{a: x in 2Pi_a}} = {worst2}, max #{{a: x in Pi_a}} = {worst1} '
          f'(grid centre set, densest admissible); max |pi(x)-u_a|/delta^1/2 = {maxdu:.3f} (proof bound 9.1)')
    return worst2


def test_A3(delta, k=40):
    worst = 0
    for _ in range(k):
        u0 = disc(1, 2.9)[0]
        V = grid_centres_near(u0, delta, 36*np.sqrt(delta))
        n0 = frames(u0[None])[0, 0]
        nV = frames(V)[:, 0]
        cnt = (np.linalg.norm(nV - n0, axis=1) <= np.sqrt(delta)).sum()
        worst = max(worst, cnt)
    print(f'A3 delta={delta:.0e}: max #{{b in grid set: |n_a - n_b| <= delta^1/2}} = {worst} (delta-independent => O(1))')
    return worst


def test_A4(delta, sigma, k=200000):
    """a, b arbitrary points of S^nat (any height), arbitrary mid-bases; keep pairs with x in Pi_{a,delta} cap Pi_{b,sigma};
    C3 = min factor with Pi_{a,delta} subset C3 Pi_{b,sigma} (checked on the 16 vertices)."""
    ua = disc(k, 3.0); sa = rng.uniform(28.5, 31.5, k)
    Fa = frames(ua, rotate=True); a = sa[:, None]*e_of(ua)
    Ha = halfsides(delta); Hb = halfsides(sigma)
    x = a + np.einsum('ki,kij->kj', Ha*rng.uniform(-1, 1, (k, 4)), Fa)
    ub = ua + disc(k, 1.2*np.sqrt(sigma)); sb = sa + rng.uniform(-9, 9, k)
    ok = (np.linalg.norm(ub, axis=1) <= 3) & (sb >= 28.5) & (sb <= 31.5)
    Fb = frames(ub, rotate=True); b = sb[:, None]*e_of(ub)
    cb = coords(Fb, b, x)
    inter = ok & np.all(np.abs(cb) <= Hb, axis=1)
    idx = np.nonzero(inter)[0]
    C3 = 0.0
    signs = np.array(np.meshgrid(*[[-1, 1]]*4, indexing='ij')).reshape(4, -1).T  # 16 vertices
    for sgn in signs:
        v = a[idx] + np.einsum('ki,kij->kj', np.broadcast_to(Ha*sgn, (len(idx), 4)), Fa[idx])
        cv = coords(Fb[idx], b[idx], v)
        C3 = max(C3, (np.abs(cv)/Hb).max())
    print(f'A4 delta={delta:.0e} sigma={sigma:.0e}: intersecting pairs sampled = {len(idx)}, empirical C3 = {C3:.3f}')
    return C3


def test_41(N, k=400000):
    """Lemma 4.4 / (4.1): x,y in a sub-box with axes of a cone point, sides <= l_n, l_m, l_m, l_r."""
    Cs = 18.0; delta = 5/N**2
    ln, lm, lr = 2*Cs*delta, np.sqrt(delta)/4, 1/(40*Cs)
    u = disc(k, 3.0)
    F = frames(u, rotate=True)
    t = rng.uniform(-1, 1, (k, 4)); t[: k//2] = np.sign(t[: k//2])
    w = np.einsum('ki,kij->kj', np.array([ln, lm, lm, lr])*t, F)
    val = N**2*np.abs(det4(w))
    exact = N**2*np.abs(det4(np.einsum('ki,kij->kj', np.array([0, lm, lm, 0])*t, F)) + (ln*t[:, 0])*(lr*t[:, 3]))
    print(f'(4.1) N={N}: max N^2|det(x-y)| sampled = {val.max():.4f}; constructor bound = '
          f'{5/16 + 1/4 + 7.91*Cs/N + 50*Cs**2/N**2:.4f}; sharpened bound N^2(l_m^2 + l_n l_r) = {N**2*(lm**2 + ln*lr):.4f}; '
          f'max |Q(w) - [Q(w_mid) + w_n w_r]|*N^2 = {np.abs(val - exact).max():.1e}')
    return val.max()


def lipschitz_constants(k=400000):
    u = disc(k, 3.0); v = u + disc(k, 0.5)
    v = v*np.minimum(1, 3/np.linalg.norm(v, axis=1))[:, None]
    du = np.linalg.norm(u - v, axis=1); m = du > 1e-9
    Fu = frames(u); Fv = frames(v)
    rn = np.linalg.norm(Fu[:, 0] - Fv[:, 0], axis=1)[m]/du[m]
    rf = np.linalg.norm(Fu[:, 3] - Fv[:, 3], axis=1)[m]/du[m]
    re = np.linalg.norm(e_of(u) - e_of(v), axis=1)[m]/du[m]
    print(f'Lipschitz: |n(u)-n(v)|/|u-v| in [{rn.min():.4f},{rn.max():.4f}] (proof: >= 1/35.75 = 0.028); '
          f'|f_r(u)-f_r(v)|/|u-v| in [{rf.min():.4f},{rf.max():.4f}]; |e(u)-e(v)|/|u-v| in [{re.min():.4f},{re.max():.4f}] (proof: [1, 4.36])')


if __name__ == '__main__':
    part_E()
    print('---- numerics (evidence only) ----')
    check_frames()
    lipschitz_constants()
    for d in [1e-2, 1e-4, 1e-6, 1e-8]:
        test_A1(d)
    for d in [1e-3, 1e-4, 1e-6, 1e-8]:
        test_A2_cover(d)
    for d in [1e-4, 1e-6, 1e-8]:
        test_overlap(d)
    for d in [1e-4, 1e-6, 1e-8]:
        test_A3(d)
    for (d, s) in [(1e-4, 1e-4), (1e-6, 1e-6), (1e-6, 1e-4), (1e-8, 1e-4), (1e-8, 1e-2), (1e-6, 1e-2), (1e-8, 1e-8)]:
        test_A4(d, s)
    for N in [720, 2000, 10**4, 10**6]:
        test_41(N)
    print('DONE')
