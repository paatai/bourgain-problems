"""Total curvature of a zero set by marching squares (evidence only, not used in the proof).

For a cell of a fine grid the zero set {F = 0} enters and leaves through edge crossings. The crossings are refined by bisection/secant steps on the edge,
the unit normal nu is computed there from analytic derivatives, and the turning |nu(p2) - nu(p1)| (as an angle) is added up over all cells.
Cells with 4 crossings are subdivided. For a smooth zero set the sum converges to int |k| ds from below as the mesh goes to 0.

The same routine is used for plane domains (nu = unit gradient) and for the sphere (nu = unit tangential gradient in R^3; there |d nu| = |k_g| ds, because
nu, T, x is an orthonormal frame and <d nu, x> = -<nu, dx> = 0).
"""
import numpy as np


def _edge_roots(F, A, B, fa, fb, it=60):
    """zeros of F on the parameter segments A->B (arrays of shape (n,2)); fa, fb have opposite signs. Bisection with Illinois steps."""
    a = np.zeros(len(A)); b = np.ones(len(A))
    fa = fa.copy(); fb = fb.copy()
    side = np.zeros(len(A), int)
    for k in range(it):
        den = fb - fa
        c = np.where(den != 0, (a * fb - b * fa) / np.where(den == 0, 1, den), 0.5 * (a + b))
        bad = ~((c > a) & (c < b))
        if k % 4 == 3:
            bad[:] = True
        c = np.where(bad, 0.5 * (a + b), c)
        P = A + c[:, None] * (B - A)
        fc = F(P[:, 0], P[:, 1])
        left = np.sign(fc) == np.sign(fa)
        fb = np.where(left & (side == 1), 0.5 * fb, fb)
        fa = np.where(~left & (side == -1), 0.5 * fa, fa)
        a = np.where(left, c, a); fa = np.where(left, fc, fa)
        b = np.where(left, b, c); fb = np.where(left, fb, fc)
        side = np.where(left, 1, -1)
        if np.max(b - a) < 1e-13:
            break
    c = 0.5 * (a + b)
    return A + c[:, None] * (B - A)


def _cells(F, X0, Y0, hx, hy, vals, normal, metric_len, depth, maxdepth, chunk=400000):
    """X0,Y0: lower-left corners; vals: shape (n,4) values at corners 00,10,11,01. Returns (turning, length, number of ambiguous cells left)."""
    s = vals > 0
    cnt = s.sum(1)
    act = (cnt > 0) & (cnt < 4)
    X0, Y0, vals, s = X0[act], Y0[act], vals[act], s[act]
    if len(X0) == 0:
        return 0.0, 0.0, 0
    amb = (s[:, 0] == s[:, 2]) & (s[:, 1] == s[:, 3]) & (s[:, 0] != s[:, 1])
    tot = 0.0; leng = 0.0; left = 0
    if amb.any():
        if depth < maxdepth:
            t, l, k = subdivide(F, X0[amb], Y0[amb], hx, hy, normal, metric_len, 4, depth + 1, maxdepth)
            tot += t; leng += l; left += k
        else:
            left += int(amb.sum())
    X0, Y0, vals, s = X0[~amb], Y0[~amb], vals[~amb], s[~amb]
    off = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], float)
    for i0 in range(0, len(X0), chunk):
        x0 = X0[i0:i0 + chunk]; y0 = Y0[i0:i0 + chunk]; v = vals[i0:i0 + chunk]; ss = s[i0:i0 + chunk]
        pts = []
        n = len(x0)
        ea = np.zeros((n, 2), int); found = np.zeros(n, int)
        for e in range(4):
            cr = ss[:, e] != ss[:, (e + 1) % 4]
            idx = np.nonzero(cr)[0]
            ea[idx, found[idx]] = e
            found[idx] += 1
        P = []
        for j in range(2):
            e = ea[:, j]; e2 = (e + 1) % 4
            A = np.stack([x0 + off[e, 0] * hx, y0 + off[e, 1] * hy], 1)
            B = np.stack([x0 + off[e2, 0] * hx, y0 + off[e2, 1] * hy], 1)
            r = np.arange(n)
            P.append(_edge_roots(F, A, B, v[r, e], v[r, e2]))
        n1 = normal(P[0][:, 0], P[0][:, 1]); n2 = normal(P[1][:, 0], P[1][:, 1])
        c = np.linalg.norm(n1 - n2, axis=1); d = np.linalg.norm(n1 + n2, axis=1)
        ang = 2 * np.arctan2(c, d)
        tot += ang.sum()
        leng += metric_len(P[0], P[1]).sum()
    return tot, leng, left


def subdivide(F, X0, Y0, hx, hy, normal, metric_len, m, depth, maxdepth):
    hx2, hy2 = hx / m, hy / m
    g = np.arange(m + 1)
    GX, GY = np.meshgrid(g, g, indexing='ij')
    XX = X0[:, None, None] + GX * hx2; YY = Y0[:, None, None] + GY * hy2
    V = F(XX.ravel(), YY.ravel()).reshape(XX.shape)
    vals = np.stack([V[:, :-1, :-1], V[:, 1:, :-1], V[:, 1:, 1:], V[:, :-1, 1:]], -1).reshape(-1, 4)
    return _cells(F, XX[:, :-1, :-1].ravel(), YY[:, :-1, :-1].ravel(), hx2, hy2, vals, normal, metric_len, depth, maxdepth)


def zero_set_tv(F, normal, x0, x1, y0, y1, nx, ny, metric_len=None, mask=None, maxdepth=5, rowchunk=256, gridvals=None):
    """total turning and length of {F=0} in the rectangle; mask(xc,yc) selects cells by their centre."""
    if metric_len is None:
        metric_len = lambda P, Q: np.linalg.norm(P - Q, axis=1)
    hx = (x1 - x0) / nx; hy = (y1 - y0) / ny
    ys = y0 + hy * np.arange(ny + 1)
    tot = 0.0; leng = 0.0; left = 0
    prev = None
    for i0 in range(0, nx, rowchunk):
        i1 = min(nx, i0 + rowchunk)
        xs = x0 + hx * np.arange(i0, i1 + 1)
        XX, YY = np.meshgrid(xs, ys, indexing='ij')
        V = F(XX.ravel(), YY.ravel()).reshape(XX.shape) if gridvals is None else gridvals(i0, i1)
        s = V > 0
        k = s[:-1, :-1].astype(np.int8) + s[1:, :-1] + s[1:, 1:] + s[:-1, 1:]
        act = (k > 0) & (k < 4)
        if mask is not None:
            act &= mask(XX[:-1, :-1] + hx / 2, YY[:-1, :-1] + hy / 2)
        I, J = np.nonzero(act)
        vals = np.stack([V[I, J], V[I + 1, J], V[I + 1, J + 1], V[I, J + 1]], 1)
        t, l, a = _cells(F, xs[I], ys[J], hx, hy, vals, normal, metric_len, 0, maxdepth)
        tot += t; leng += l; left += a
    return tot, leng, left
