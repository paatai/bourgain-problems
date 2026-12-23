# Independent numerical test of the signs and identities in Sections 1, 2, 5 and 10 of P141/CONSTRUCTOR.md
# (own code; a potential that is NOT gauge invariant, d = 1).
#  T1  N_n = v_n[(d_zbar H)(V*u)]^(n) is the derivative dF/d ubar_n (needs v_n real);
#  T2  along the flow: energy conserved, identity (1.2) for a partial sum, momentum sum n|u_n|^2 conserved for a non-gauge-invariant H,
#      mass NOT conserved;
#  T3  thetadot_n = lambda_n dK/dy_n, ydot_n = -lambda_n dK/dtheta_n is the same vector field as (0.1);
#  T4  one step: {h,chi} = -P^K; H o Phi = h + [P] + (1/2){P+[P],chi} + O(g^3) (formula of Step 4);
#      Phi is canonical for the form sum lambda_n^{-1} dy_n ^ dtheta_n and has Jacobian determinant 1.
import itertools, math
import numpy as np
from scipy.integrate import solve_ivp

rng = np.random.default_rng(20261222)
NX = 48
x = 2 * np.pi * np.arange(NX) / NX
# H(z,zb) = |z|^4/2 + c (z^2 zb + z zb^2) + e (z^3 + zb^3) + f (z^4 + zb^4); real, bounded below for |f| < 1/4
c, e, f = 0.31, 0.17, 0.11
Hfun = lambda z, zb: 0.5 * z**2 * zb**2 + c * (z**2 * zb + z * zb**2) + e * (z**3 + zb**3) + f * (z**4 + zb**4)
Hzb = lambda z, zb: z**2 * zb + c * (z**2 + 2 * z * zb) + 3 * e * zb**2 + 4 * f * zb**3

modes = np.arange(-2, 3)
lam = 1 + modes**2 + rng.random(5)
v = np.array([0.21, -0.55, 0.9, 0.6, 0.27])          # real, of both signs
E = np.exp(1j * np.outer(modes, x))


def F(u):
    w = (v * u) @ E
    return float(np.mean(Hfun(w, w.conj())).real)


def N(u):
    w = (v * u) @ E
    return v * (E.conj() @ Hzb(w, w.conj())) / NX


u0 = (rng.normal(size=5) + 1j * rng.normal(size=5)) * 0.6
h = 1e-6
num = np.zeros(5, complex)
for n in range(5):
    d = np.zeros(5, complex); d[n] = h
    num[n] = 0.5 * ((F(u0 + d) - F(u0 - d)) / (2 * h) + 1j * (F(u0 + 1j * d) - F(u0 - 1j * d)) / (2 * h))
print("T1  max |dF/dubar_n - N_n| =", f"{np.abs(num - N(u0)).max():.2e}")

rhs = lambda t, U: (lambda u: np.concatenate([(1j * (lam * u + N(u))).real, (1j * (lam * u + N(u))).imag]))(U[:5] + 1j * U[5:])
sol = solve_ivp(rhs, (0, 20), np.concatenate([u0.real, u0.imag]), method='DOP853', rtol=1e-12, atol=1e-13, dense_output=True)
ut = lambda t: (lambda U: U[:5] + 1j * U[5:])(sol.sol(t))
ts = np.linspace(0, 20, 400)
en = np.array([np.sum(lam * abs(ut(t))**2) + F(ut(t)) for t in ts])
mom = np.array([np.sum(modes * abs(ut(t))**2) for t in ts])
mas = np.array([np.sum(abs(ut(t))**2) for t in ts])
print(f"T2  variation over [0,20]: energy {np.ptp(en):.1e}, momentum {np.ptp(mom):.1e} (conserved), mass {np.ptp(mas):.1e} (not conserved)")
low = np.abs(modes) <= 1
A = lambda t: np.sum((lam * abs(ut(t))**2)[low]) + F(ut(t))
dev = 0
for t in (3.1, 7.7, 12.9):
    lhs = (A(t + 1e-4) - A(t - 1e-4)) / 2e-4
    r = 2 * np.sum((lam * (ut(t).conj() * N(ut(t))).imag)[~low])
    dev = max(dev, abs(lhs - r))
print(f"T2  identity (1.2) with R=1: max |lhs-rhs| = {dev:.1e}")

# ---- (lambda,y,theta) with the modes 0,1,-1: F as a finite sum of coefficient * prod (y_n/lam_n)^{p_n/2} * e^{ik.theta}
mm = [0, 1, -1]
L3 = np.array([1.37, 2.81, 2.24])
V3 = np.array([0.9, 0.6, -0.55])
terms = {}
for (a, b, co) in [(2, 2, 0.5), (2, 1, c), (1, 2, c), (3, 0, e), (0, 3, e), (4, 0, f), (0, 4, f)]:
    for tup in itertools.product(range(3), repeat=a + b):
        if sum(mm[i] for i in tup[:a]) != sum(mm[j] for j in tup[a:]):
            continue
        p, k = [0] * 3, [0] * 3
        cf = co
        for q_, i in enumerate(tup):
            p[i] += 1; cf *= V3[i]; k[i] += 1 if q_ < a else -1
        key = (tuple(p), tuple(k)); terms[key] = terms.get(key, 0.0) + cf
Pexp = np.array([kk[0] for kk in terms], float)
Kvec = np.array([kk[1] for kk in terms], float)
Cf = np.array(list(terms.values()))
nz = np.any(Kvec != 0, axis=1)
print(f"T4  {len(Cf)} monomials, smallest |k.lambda| for k != 0: {np.abs(Kvec[nz] @ L3).min():.3f}")


def poly(cf, y, th):
    """value, d/dy, d/dtheta of sum cf*prod (y/lam)^{p/2} e^{ik.theta}"""
    m = cf * np.exp(0.5 * Pexp @ np.log(y / L3) + 1j * Kvec @ th)
    return m.sum().real, (m[:, None] * Pexp / 2 / y).sum(0).real, (1j * m[:, None] * Kvec).sum(0).real


y0, th0 = np.array([0.7, 1.1, 0.4]), np.array([0.3, 2.0, 4.4])
# T3: compare with the vector field in u
u3 = np.sqrt(y0 / L3) * np.exp(1j * th0)
w = (V3 * u3) @ np.exp(1j * np.outer(mm, x))
N3 = V3 * (np.exp(-1j * np.outer(mm, x)) @ Hzb(w, w.conj())) / NX
ud = 1j * (L3 * u3 + N3)
yd, thd = 2 * L3 * (u3.conj() * ud).real, (ud / u3).imag
_, Fy, Fth = poly(Cf, y0, th0)
print(f"T3  max deviation of (thetadot, ydot) = {max(np.abs(thd - L3 * (1 + Fy)).max(), np.abs(yd + L3 * Fth).max()):.1e}")

chi_c = np.zeros(len(Cf), complex)
chi_c[nz] = Cf[nz] / (1j * (Kvec[nz] @ L3))
mean_c, osc_c = np.where(nz, 0, Cf), np.where(nz, Cf, 0)
br = lambda A, B: np.sum(L3 * (A[2] * B[1] - A[1] * B[2]))          # {A,B} from (value, d_y, d_theta)
hh = (y0.sum(), np.ones(3), np.zeros(3))
print(f"T4  |{{h,chi}} + P^K| = {abs(br(hh, poly(chi_c, y0, th0)) + poly(osc_c, y0, th0)[0]):.1e}")


def Phi(z, g):
    def r(t, z):
        _, cy, cth = poly(g * chi_c, z[:3], z[3:])
        return np.concatenate([-L3 * cth, L3 * cy])
    return solve_ivp(r, (0, 1), z, method='DOP853', rtol=1e-13, atol=1e-15).y[:, -1]


z0 = np.concatenate([y0, th0])
for g in (1e-1, 1e-2, 1e-3):
    z1 = Phi(z0, g)
    K1 = z1[:3].sum() + poly(g * Cf, z1[:3], z1[3:])[0]
    hbar = y0.sum() + poly(g * mean_c, y0, th0)[0]
    lead = 0.5 * g * g * br(poly(Cf + mean_c, y0, th0), poly(chi_c, y0, th0))
    print(f"T4  g={g:g}: (H o Phi - h - [P])/g^2 = {(K1 - hbar) / g**2:+.6f},  (1/2){{P+[P],chi}} = {lead / g**2:+.6f},  remainder/g^3 = {(K1 - hbar - lead) / g**3:+.4f}")
g = 0.1
D = np.zeros((6, 6))
for j in range(6):
    d = np.zeros(6); d[j] = 1e-5
    D[:, j] = (Phi(z0 + d, g) - Phi(z0 - d, g)) / 2e-5
Om = np.zeros((6, 6)); Om[:3, 3:] = np.diag(1 / L3); Om[3:, :3] = -np.diag(1 / L3)
print(f"T4  g=0.1: max |DPhi^T Omega DPhi - Omega| = {np.abs(D.T @ Om @ D - Om).max():.1e}, det DPhi - 1 = {np.linalg.det(D) - 1:.1e}, max |DPhi - 1| = {np.abs(D - np.eye(6)).max():.2f}")

# T5: the frequency of the orbit. omega_n = lambda_n d/dy_n (sum y + g[F]) at the averaged action, against the mean of thetadot (window average).
for g in (0.02, 0.01, 0.005):
    def rr(t, z):
        _, a, b = poly(g * Cf, z[:3], z[3:])
        return np.concatenate([-L3 * b, L3 * (1 + a)])
    T = 400.0
    tt = np.linspace(0, T, 40001)
    s = solve_ivp(rr, (0, T), z0, method='DOP853', rtol=1e-11, atol=1e-13, t_eval=tt)
    wgt = np.sin(np.pi * tt / T) ** 4; wgt /= wgt.sum()
    ybar = (s.y[:3] * wgt).sum(1)
    thd = np.array([rr(0, s.y[:, i])[3:] for i in range(0, len(tt), 4)])
    w4 = wgt[::4] / wgt[::4].sum()
    om = (thd * w4[:, None]).sum(0)
    _, my, _ = poly(mean_c, ybar, th0)
    print(f"T5  g={g}: observed frequency shift/g {np.array2string((om - L3) / g, precision=5)}, lambda d[F]/dy {np.array2string(L3 * my, precision=5)}, "
          f"difference/g^2 {np.array2string((om - L3 * (1 + g * my)) / g**2, precision=3)}; oscillation of y / g {np.array2string(np.ptp(s.y[:3], axis=1) / g, precision=3)}")
