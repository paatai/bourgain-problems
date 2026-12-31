"""Numerical test of the exact identities of 5.4 and 7.4 in a small Galerkin system (p = 5).

Modes |n| <= K on the circle of length 2 pi, f(z) = z^3 zbar^2, arbitrary smooth paths u(t), Z(t)
(they need not solve the equation; the identities are algebraic).  The low-mode multiplier O has the
symbol 1, 1, 1/2, 0 at |n| = 0, 1, 2, >= 3.  Jumps at t_j = jT/J1.
(a)  P_psi = <i Z(0), psi> + <<r, zeta>>   if  i Z_t + Z_xx - V0 Z = A Z + r,  Z(T) = 0   (Lemma 5.2 (a), before the errors)
(b)  D_{e'} P_psi(e) = - << D^2 N(ubar)[xi_{e'}, ZZ], zeta_psi >>                        (Lemma 5.2 (b))
(c)  q^(1) - q^(0) = I + II + III                                                         (7.3)
"""
import numpy as np

K, Nx, V0, T, J1, STEPS = 8, 64, 0.7, 0.5, 5, 400
n = np.arange(-K, K + 1)
x = 2 * np.pi * np.arange(Nx) / Nx
E = np.exp(1j * np.outer(x, n))
O = np.where(np.abs(n) <= 1, 1.0, np.where(np.abs(n) == 2, 0.5, 0.0))
L = n ** 2 + V0
rng = np.random.default_rng(5)
dt = T / J1 / STEPS


def phys(c):
    return E @ c


def coef(g):
    return E.conj().T @ g / Nx


def ip(c, d):
    return 2 * np.pi * np.real(np.vdot(d, c))


def N(c):
    z = phys(c)
    return coef(np.abs(z) ** 4 * z) - V0 * c


def DN(c, a):
    z, a = phys(c), phys(a)
    return coef(3 * np.abs(z) ** 4 * a + 2 * np.abs(z) ** 2 * z ** 2 * a.conj()) - V0 * phys_id(a)


def phys_id(a):
    return coef(a)


def D2N(c, a, b):
    z, a, b = phys(c), phys(a), phys(b)
    zb = z.conj()
    # f = z^3 zb^2: f_zz = 6 z zb^2, f_z,zb = 6 z^2 zb, f_zb,zb = 2 z^3
    return coef(6 * z * zb ** 2 * a * b + 6 * z ** 2 * zb * (a * b.conj() + a.conj() * b) + 2 * z ** 3 * a.conj() * b.conj())


def path(size, decay):
    c = size * (rng.normal(size=2 * K + 1) + 1j * rng.normal(size=2 * K + 1)) / (1 + np.abs(n)) ** decay
    w = 3 * rng.normal(size=2 * K + 1)
    return lambda t: c * np.exp(-1j * (n ** 2 + w) * t)


def S(t):
    return np.exp(-1j * L * t)


def rk4(rhs, y, t, h):
    k1 = rhs(t, y)
    k2 = rhs(t + h / 2, y + h / 2 * k1)
    k3 = rhs(t + h / 2, y + h / 2 * k2)
    k4 = rhs(t + h, y + h * k3)
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


tj = T * np.arange(J1 + 1) / J1
m = 2 * K + 1


def interp_forward(source, free):
    """F = S(t) free + G[source(t, F)] on a double grid (values at the nodes and midpoints): list per interval."""
    F = free.astype(complex)
    out = []
    for j in range(J1):
        y = np.concatenate([F, np.zeros(m, complex)])
        rhs = lambda t, y: np.concatenate([-1j * (L * y[:m] + source(t, y[:m])), -1j * (L * y[m:] + source(t, y[:m]))])
        vals = [y[:m].copy()]
        for s in range(2 * STEPS):
            y = rk4(rhs, y, tj[j] + s * dt / 2, dt / 2)
            vals.append(y[:m].copy())
        out.append(np.array(vals))
        F = y[:m] - O * y[m:]
    return out


def solve_backward(source, z):
    """F = Sz + G^*[source(t, F)], z[j] = low data at t_j, j = 1..J1."""
    high = np.zeros(m, complex)
    out = [None] * J1
    for j in range(J1, 0, -1):
        F = z[j] + high
        y = np.concatenate([F, np.zeros(m, complex)])
        rhs = lambda t, y: np.concatenate([-1j * (L * y[:m] + source(t, y[:m])), -1j * (L * y[m:] + source(t, y[:m]))])
        vals = [y[:m].copy()]
        for s in range(2 * STEPS):
            y = rk4(rhs, y, tj[j] - s * dt / 2, -dt / 2)
            vals.append(y[:m].copy())
        out[j - 1] = np.array(vals[::-1])
        # y[m:] = i int_{t_{j-1}}^{t_j} S(t_{j-1}-t) source dt; the low part of it is reset
        high = y[:m] - S(tj[j - 1] - tj[j]) * z[j] - O * y[m:]
    return out


def integrate(g):
    """Simpson rule over [0,T] of g(j, s), s = 0..2 STEPS (index on the double grid)."""
    tot = 0.0
    for j in range(J1):
        v = np.array([g(j, s) for s in range(2 * STEPS + 1)])
        tot += dt / 6 * (v[0] + v[-1] + 4 * v[1::2].sum() + 2 * v[2:-1:2].sum())
    return tot


def time(j, s):
    return tj[j] + s * dt / 2


def at(F):
    """function of t from values on the double grid of the intervals (exact on the nodes which RK4 of step dt/2 uses only
    for explicit paths; for the grid functions we use cubic interpolation)."""
    def g(t, side):
        raise NotImplementedError
    return g


u0, u1 = path(0.45, 0.6), path(0.45, 0.6)
r = path(0.3, 0.8)
psi = np.zeros(m, complex)
psi[K + 7] = 0.8 - 0.3j
psi[K + 6] = 0.2j
ep = np.zeros(m, complex)
ep[K + 3] = 0.5 + 0.4j
ep[K + 4] = -0.3j

# (a)
y = np.zeros(m, complex)
Zt = {J1: y.copy()}
for j in range(J1, 0, -1):
    for s in range(2 * STEPS):
        t = tj[j] - s * dt / 2
        y = rk4(lambda t, y: -1j * (L * y + DN(u0(t), y) + r(t)), y, t, -dt / 2)
    Zt[j - 1] = y.copy()
z = {j: O * Zt[j] for j in Zt}


def Sz(zz, j, s):
    return S(time(j, s) - tj[j + 1]) * zz[j + 1]


zeta = interp_forward(lambda t, F: DN(u0(t), F), psi)
P = -integrate(lambda j, s: ip(Sz(z, j, s), DN(u0(time(j, s)), zeta[j][s])))
rhs_a = ip(1j * Zt[0], psi) + integrate(lambda j, s: ip(r(time(j, s)), zeta[j][s]))
print("(a)  P_psi = %.10f    <iZ(0),psi> + <<r,zeta>> = %.10f    difference %.1e   (<iZ(0),psi> alone: %.6f)" % (P, rhs_a, P - rhs_a, ip(1j * Zt[0], psi)))


# (b): v[e], zeta[e], P(e) are solved together, so that no interpolation is needed
def P_of(e, with_forms=False, epp=None):
    F = np.concatenate([e, psi, epp if epp is not None else np.zeros(m, complex)]).astype(complex)
    out, tot = [], 0.0
    for j in range(J1):
        yy = np.concatenate([F, np.zeros(3 * m, complex)])

        def rhs(t, y):
            v, ze, xi = y[:m], y[m:2 * m], y[2 * m:3 * m]
            ub = u0(t) + v
            s1, s2, s3 = N(ub) - N(u0(t)), DN(ub, ze), DN(ub, xi)
            src = np.concatenate([s1, s2, s3])
            LL = np.concatenate([L, L, L])
            return np.concatenate([-1j * (LL * y[:3 * m] + src), -1j * (LL * y[3 * m:] + src)])
        vals = [yy[:3 * m].copy()]
        for s in range(2 * STEPS):
            yy = rk4(rhs, yy, tj[j] + s * dt / 2, dt / 2)
            vals.append(yy[:3 * m].copy())
        out.append(np.array(vals))
        F = yy[:3 * m] - np.concatenate([O, O, O]) * yy[3 * m:]
    val = -integrate(lambda j, s: ip(Sz(z, j, s), DN(u0(time(j, s)) + out[j][s][:m], out[j][s][m:2 * m])))
    return (val, out) if with_forms else val


e0 = 0.3 * ep * np.exp(0.7j)
e0[K + 3] += 0.1
P0, sol = P_of(e0, True, ep)
h = 1e-3
fd = (P_of(e0 + h * ep) - P_of(e0 - h * ep)) / (2 * h)


# ZZ = (1 - G^* A)^{-1} Sz along ubar = u0 + v[e0]: backward, ubar on the double grid, step dt (its midpoints are nodes)
def backward_grid(srcs, Afun, z):
    """F = Sz + G^*[A F + srcs], coefficient functions known on the double grid; RK4 with the step dt. Values at every second node."""
    high = np.zeros(m, complex)
    out = [None] * J1
    for j in range(J1, 0, -1):
        F = (z[j] if z is not None else 0) + high
        y = np.concatenate([F, np.zeros(m, complex)])

        def rhs(i, y):
            s = Afun(j - 1, i, y[:m]) + (srcs[j - 1][i] if srcs is not None else 0)
            return np.concatenate([-1j * (L * y[:m] + s), -1j * (L * y[m:] + s)])
        vals = [y[:m].copy()]
        for s in range(STEPS):
            i = 2 * STEPS - 2 * s
            k1 = rhs(i, y)
            k2 = rhs(i - 1, y - dt / 2 * k1)
            k3 = rhs(i - 1, y - dt / 2 * k2)
            k4 = rhs(i - 2, y - dt * k3)
            y = y - dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            vals.append(y[:m].copy())
        out[j - 1] = np.array(vals[::-1])
        high = y[:m] - (S(tj[j - 1] - tj[j]) * z[j] if z is not None else 0) - O * y[m:]
    return out


def integrate_coarse(g):
    """Simpson over the nodes i = 0, 2, 4, ... of the double grid (STEPS even)."""
    tot = 0.0
    for j in range(J1):
        v = np.array([g(j, s) for s in range(STEPS + 1)])
        tot += dt / 3 * (v[0] + v[-1] + 4 * v[1:-1:2].sum() + 2 * v[2:-1:2].sum())
    return tot


ub = lambda j, i: u0(time(j, i)) + sol[j][i][:m]
ZZ = backward_grid(None, lambda j, i, F: DN(ub(j, i), F), z)
form = -integrate_coarse(lambda j, s: ip(D2N(ub(j, 2 * s), sol[j][2 * s][2 * m:3 * m], ZZ[j][s]), sol[j][2 * s][m:2 * m]))
print("(b)  finite difference of P: %.10f    -<<D^2N[xi,ZZ],zeta>> = %.10f    difference %.1e" % (fd, form, fd - form))

# (c)
Z0, Z1 = path(0.8, 0.7), path(0.8, 0.7)
zet = [interp_forward(lambda t, F, u=u: DN(u(t), F), psi) for u in (u0, u1)]
xi = [interp_forward(lambda t, F, u=u: DN(u(t), F), ep) for u in (u0, u1)]
uu, ZZZ = (u0, u1), (Z0, Z1)
B = lambda nu, t, F: D2N(uu[nu](t), ZZZ[nu](t), F)
q = [integrate_coarse(lambda j, s, nu=nu: ip(zet[nu][j][2 * s], B(nu, time(j, 2 * s), xi[nu][j][2 * s]))) for nu in (0, 1)]
om = backward_grid([np.array([B(0, time(j, i), zet[1][j][i]) for i in range(2 * STEPS + 1)]) for j in range(J1)],
                   lambda j, i, F: DN(u1(time(j, i)), F), None)
omp = backward_grid([np.array([B(0, time(j, i), xi[0][j][i]) for i in range(2 * STEPS + 1)]) for j in range(J1)],
                    lambda j, i, F: DN(u1(time(j, i)), F), None)
dA = lambda t, F: DN(u1(t), F) - DN(u0(t), F)
I = integrate_coarse(lambda j, s: ip(zet[1][j][2 * s], B(1, time(j, 2 * s), xi[1][j][2 * s]) - B(0, time(j, 2 * s), xi[1][j][2 * s])))
II = integrate_coarse(lambda j, s: ip(om[j][s], dA(time(j, 2 * s), xi[0][j][2 * s])))
III = integrate_coarse(lambda j, s: ip(omp[j][s], dA(time(j, 2 * s), zet[0][j][2 * s])))
print("(c)  q1 - q0 = %.10f    I + II + III = %.10f    difference %.1e   (I = %.5f, II = %.5f, III = %.5f)"
      % (q[1] - q[0], I + II + III, q[1] - q[0] - I - II - III, I, II, III))
