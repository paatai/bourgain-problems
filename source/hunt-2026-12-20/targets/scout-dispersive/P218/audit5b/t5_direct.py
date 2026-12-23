"""Audit 5B, test 5: direct test of the statement for 1, 2, 3 frequencies, d = 1, eps = 0.02, p = 1, lam = 1.

  i u_x' = eps (u_{x+1}+u_{x-1}) + V_x u_x + lam |u_x|^2 u_x ,   |x| <= n0 (Dirichlet box).
Ansatz u_x(t) = sum_{n in Z^b, n_1+..+n_b = 1} a_x(n) exp(-i n.omega t), a real (gauge and time reversal symmetry, as in the
text), a_{j_i}(e_i) = amplitude fixed, omega unknown.  Newton's method on the Fourier coefficients (own code; this is not
the KAM scheme of the text, so it is an independent check of the statement).
The modes are opened one after the other with decreasing amplitudes, at sites chosen by a "good site" rule.
"""
import itertools
import sys

import numpy as np
from scipy.integrate import solve_ivp

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = np.random.default_rng(seed)
n0 = 14
xs = np.arange(-n0, n0 + 1)
nx = len(xs)
eps, lam = 0.02, 1.0
V = rng.uniform(-1, 1, nx)
H = np.diag(V) + eps * (np.eye(nx, k=1) + np.eye(nx, k=-1))
site = lambda j: int(j + n0)


def modes(b, Q):
    """free indices q = (n_2..n_b) in [-Q,Q]^(b-1), n_1 = 1 - sum q; returned on an FFT grid"""
    if b == 1:
        return np.array([[1]]), ()
    m = 2 * Q + 1
    rngs = [np.fft.fftfreq(m, 1 / m).astype(int)] * (b - 1)
    q = np.array(list(itertools.product(*rngs))).reshape(-1, b - 1)
    n = np.column_stack((1 - q.sum(1), q))
    return n, (m,) * (b - 1)


def pad_shapes(shape):
    return tuple(2 * m + 1 for m in shape)      # enough for a cubic product (2/3 rule is satisfied with 2m)


def to_grid(a, shape, big):
    """a: (nx, modes) real coefficients -> values on the big grid"""
    if not shape:
        return a[:, :1].astype(complex)
    A = np.zeros((nx,) + big, complex)
    B = a.reshape((nx,) + shape)
    idx = [np.fft.fftfreq(m, 1 / m).astype(int) % M for m, M in zip(shape, big)]
    A[np.ix_(range(nx), *idx)] = B
    return np.fft.ifftn(A, axes=range(1, len(big) + 1)) * np.prod(big)


def from_grid(U, shape, big):
    if not shape:
        return U.real.copy()
    A = np.fft.fftn(U, axes=range(1, len(big) + 1)) / np.prod(big)
    idx = [np.fft.fftfreq(m, 1 / m).astype(int) % M for m, M in zip(shape, big)]
    return A[np.ix_(range(nx), *idx)].real.reshape(nx, -1)


def residual(a, om, n, shape, big):
    U = to_grid(a, shape, big)
    N = from_grid(lam * np.abs(U) ** 2 * U, shape, big)
    return a * (n @ om)[None, :] - H @ a - N, U


def solve(a, om, n, shape, sites, amps, it=30, tol=1e-15):
    big = pad_shapes(shape)
    b = len(om)
    nm = n.shape[0]
    pin = []
    for i, j in enumerate(sites):
        e = np.zeros(b, int); e[i] = 1
        c = int(np.where((n == e).all(1))[0][0])
        pin.append(site(j) * nm + c)
    for i in range(b):
        a.reshape(-1)[pin[i]] = amps[i]
    # linearization: conv with 2|u|^2 and u^2 (acting on conj): real coefficients
    if shape:
        diff = (n[:, None, 1:] - n[None, :, 1:])
        summ = (n[:, None, 1:] + n[None, :, 1:])
        ix = lambda t: np.ravel_multi_index(tuple((t[..., i] % big[i]) for i in range(b - 1)), big)
        id_, is_ = ix(diff), ix(summ)
    for k in range(it):
        R, U = residual(a, om, n, shape, big)
        nr = np.abs(R).max()
        if nr < tol:
            break
        J = np.zeros((nx * nm, nx * nm))
        nom = n @ om
        for x in range(nx):
            if shape:
                c1 = (np.fft.fftn(2 * lam * np.abs(U[x]) ** 2) / np.prod(big)).real.reshape(-1)[id_]
                c2 = (np.fft.fftn(lam * U[x] ** 2) / np.prod(big)).real.reshape(-1)[is_]
                blk = -c1 - c2
            else:
                blk = -np.array([[3 * lam * abs(U[x, 0]) ** 2]])
            blk = blk + np.diag(nom - V[x])
            J[x * nm:(x + 1) * nm, x * nm:(x + 1) * nm] = blk
            for y in (x - 1, x + 1):
                if 0 <= y < nx:
                    J[x * nm:(x + 1) * nm, y * nm:(y + 1) * nm] -= eps * np.eye(nm)
        # replace pinned unknowns by omega
        for i in range(b):
            col = np.zeros((nx, nm))
            col[:, :] = a * n[:, i][None, :]
            J[:, pin[i]] = col.reshape(-1)
        d = np.linalg.solve(J, -R.reshape(-1))
        for i in range(b):
            om[i] += d[pin[i]]
            d[pin[i]] = 0
        a = a + d.reshape(nx, nm)
    return a, om, nr, k


# ---- choice of the sites: local eigenvector near j almost equal to delta_j, no neighbours in resonance
def score(j):
    return min(abs(V[site(j)] - V[site(j) + s]) for s in (-2, -1, 1, 2))


cand = {1: range(-3, 4), 2: range(4, 9), 3: range(-10, -4)}
sites = []
for i in (1, 2, 3):
    c = [j for j in cand[i] if all(abs(V[site(j)] - V[site(q)]) > 0.1 for q in sites)]
    sites.append(max(c, key=score))
amps = [0.3, 0.06, 0.012]
print("seed", seed, "sites", sites, "V at sites", np.round([V[site(j)] for j in sites], 4), "scores", np.round([score(j) for j in sites], 3))

Qs = {1: 0, 2: 7, 3: 5}
prev = None
sols = {}
for b in (1, 2, 3):
    n, shape = modes(b, Qs[b])
    a = np.zeros((nx, n.shape[0]))
    om = np.array([V[site(j)] for j in sites[:b]], float)
    if prev is not None:
        a_old, om_old, n_old = prev
        for c, nn in enumerate(n_old):
            t = np.append(nn, 0)
            w = np.where((n == t).all(1))[0]
            if len(w):
                a[:, w[0]] = a_old[:, c]
        om[:b - 1] = om_old
    a, om, nr, k = solve(a, om, n, shape, sites[:b], amps[:b])
    sols[b] = (a, om, n, shape)
    print(f"b={b}: Newton steps {k}, max residual {nr:.1e}, omega = {np.array2string(om, precision=10)}, |omega_i-V_j| = {np.abs(om-[V[site(j)] for j in sites[:b]])}")
    if b > 1:
        # change of the old torus caused by the new mode: coefficients with n_b = 0, and the size of the new ones on old sites
        a_old, om_old, n_old = prev
        dif = 0
        for c, nn in enumerate(n_old):
            t = np.append(nn, 0)
            w = np.where((n == t).all(1))[0]
            if len(w):
                dif = max(dif, np.abs(a[:, w[0]] - a_old[:, c]).max())
        print(f"     change of the old coefficients by opening mode {b}: {dif:.1e} (amp_b^2 = {amps[b-1]**2:.1e}); change of old omegas {np.abs(om[:b-1]-om_old).max():.1e}")
    prev = (a, om, n)

a, om, n, shape = sols[3]
prof = np.abs(a).sum(1)
print("sum_n |a_x(n)| by site:", " ".join(f"{x}:{p:.0e}" for x, p in zip(xs, prof)))
tail = np.abs(a).sum(0)[np.abs(n[:, 1:]).max(1) == Qs[3]].max()
print("largest coefficient on the edge of the Fourier box:", f"{tail:.1e}")

# ---- time integration of the ODE from the torus point theta, compared with the torus flow
theta = rng.uniform(0, 2 * np.pi, 3)


def torus(t):
    return a @ np.exp(-1j * (n @ (theta + t * om)))


rhs = lambda t, u: -1j * (H @ u + lam * np.abs(u) ** 2 * u)
Tend = 2000.0
ts = np.linspace(0, Tend, 201)
sol = solve_ivp(rhs, (0, Tend), torus(0.0).astype(complex), method="DOP853", rtol=1e-13, atol=1e-16, t_eval=ts)
err = max(np.abs(sol.y[:, i] - torus(t)).max() for i, t in enumerate(ts))
print(f"time integration up to T={Tend:.0f}: sup |u_ODE - U(theta+t omega)| = {err:.1e}; norm of the solution {np.linalg.norm(torus(0.0)):.3f}")
# Fourier-Bohr coefficients at omega_i from the ODE solution (smooth window)
fine = np.linspace(0, Tend, 40001)
y = solve_ivp(rhs, (0, Tend), torus(0.0).astype(complex), method="DOP853", rtol=1e-12, atol=1e-15, t_eval=fine).y
win = np.hanning(len(fine)); win /= win.sum()
for i, j in enumerate(sites):
    cb = (y[site(j)] * np.exp(1j * om[i] * fine) * win).sum()
    print(f"  Fourier-Bohr coefficient of u_{{{j}}} at omega_{i+1}: |.| = {abs(cb):.8f}, amplitude prescribed {amps[i]}")
