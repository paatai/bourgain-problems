"""Sanity checks (NOT part of the proof) for the Key Lemma of CONSTRUCTOR.md, final form.

    m = sum |z_j|^2,  A = sum (|z_j|^2 - |z_j| Re z_j),  R = Re sum z_j^2,  E = R + 8 A^2/m,
    P_delta = 4000 (A+delta)^{1/2} - E^{1/2}.

Part 1 (symbolic, sympy): the one-variable identities for phi(zeta) = |zeta|^2 - |zeta| Re zeta:
    d dbar phi = (4 - 3 cos th)/4,   |d phi|^2 = r^2 (1-cos th)(5 - 3 cos th)/4.
Part 2 (numerical): for random z, v compare
    (a) closed formula of the Levi form of A^{1/2}, E^{1/2} with circle averages,
    (b) the chain of inequalities used in the proof:
        |alpha|^2 <= 2 A D (1 - 3A/(14 m)),   E >= m/2,
        L[(A+delta)^{1/2}] >= (3/28) (A/m) D (A+delta)^{-1/2},
        L[E^{1/2}] <= 168 sqrt(2) A D m^{-3/2},
        L[P_delta] >= 0 when delta <= m.
    The smallest constant C_0 that works on the sample (instead of 4000) is printed.
"""
import numpy as np
import sympy as sp

# ---------- Part 1
r, th = sp.symbols('r theta', positive=True)
phi = r ** 2 * (1 - sp.cos(th))
lap = sp.diff(phi, r, 2) + sp.diff(phi, r) / r + sp.diff(phi, th, 2) / r ** 2
print("d dbar phi - (4-3cos)/4      =", sp.simplify(lap / 4 - (4 - 3 * sp.cos(th)) / 4))
grad2 = sp.diff(phi, r) ** 2 + (sp.diff(phi, th) / r) ** 2
print("|d phi|^2 - r^2(1-c)(5-3c)/4 =",
      sp.simplify(sp.expand_trig(sp.expand(grad2 / 4 - r ** 2 * (1 - sp.cos(th)) * (5 - 3 * sp.cos(th)) / 4))))

# ---------- Part 2
rng = np.random.default_rng(7)


def data(z, v):
    r = np.abs(z)
    t = np.angle(z)
    c = np.cos(t)
    omc = 2 * np.sin(t / 2) ** 2
    m = np.sum(r ** 2)
    A = np.sum(r ** 2 * omc)
    R = np.sum(r ** 2 * np.cos(2 * t))
    D = np.sum((4 - 3 * c) / 4 * np.abs(v) ** 2)
    al = np.sum(r * np.exp(-1j * t) * (omc - 0.5j * np.sin(t)) * v)
    be = np.sum(np.conj(z) * v)
    rho = np.sum(z * v)          # d(Re sum z_j^2)(v) = sum z_j v_j
    return m, A, R, D, al, be, rho


def levi_forms(z, v, delta):
    m, A, R, D, al, be, rho = data(z, v)
    V = np.sum(np.abs(v) ** 2)
    LA = D / (2 * np.sqrt(A + delta)) - abs(al) ** 2 / (4 * (A + delta) ** 1.5)
    E = R + 8 * A ** 2 / m
    LB = 8 * (2 * A / m * D + 2 / m * abs(al - A / m * be) ** 2 - (A / m) ** 2 * V)
    dE = rho + 8 * (2 * A / m * al - (A / m) ** 2 * be)
    LG = LB / (2 * np.sqrt(E)) - abs(dE) ** 2 / (4 * E ** 1.5)
    return LA, LG, E


def val(z, delta):
    r = np.abs(z)
    t = np.angle(z)
    m = np.sum(r ** 2)
    A = np.sum(2 * r ** 2 * np.sin(t / 2) ** 2)
    R = np.sum(r ** 2 * np.cos(2 * t))
    return np.array([np.sqrt(A + delta), np.sqrt(R + 8 * A ** 2 / m)])


err = 0
for _ in range(500):
    n = rng.integers(1, 8)
    z = rng.normal(size=n) + 1j * rng.normal(size=n)
    v = rng.normal(size=n) + 1j * rng.normal(size=n)
    v /= np.linalg.norm(v)
    delta = rng.choice([0, 0.1, 1.0])
    LA, LG, E = levi_forms(z, v, delta)
    h = 1e-3 * np.min(np.abs(z))
    pts = [val(z + h * np.exp(2j * np.pi * k / 16) * v, delta) for k in range(16)]
    fd = (np.mean(pts, axis=0) - val(z, delta)) / h ** 2
    err = max(err, np.max(np.abs(fd - [LA, LG]) / (1 + np.abs([LA, LG]))))
print("closed Levi formulas vs circle averages, max relative deviation: %.2e" % err)


def sample():
    n = int(rng.choice([1, 2, 3, 5, 10, 30, 100]))
    mode = rng.integers(0, 7)
    r = np.abs(rng.normal(size=n)) ** rng.choice([0.2, 1, 3]) + 1e-9
    if mode == 0:
        th = rng.uniform(-np.pi, np.pi, size=n)
    elif mode == 1:
        th = 10.0 ** rng.uniform(-3, 0) * rng.normal(size=n)
    elif mode == 2:
        th = 10.0 ** rng.uniform(-3, 0) * rng.choice([-1, 1], size=n)
    elif mode == 3:
        th = np.zeros(n)
        k = rng.integers(1, n + 1)
        th[:k] = rng.uniform(-np.pi, np.pi, size=k)
        r[:k] *= 10.0 ** rng.uniform(-3, 1)
    elif mode == 4:
        th = np.full(n, rng.uniform(-np.pi, np.pi))
    elif mode == 5:
        th = 10.0 ** rng.uniform(-3, 0, size=n) * rng.choice([-1, 1], size=n)
    else:
        th = rng.choice([0, np.pi, np.pi / 2, -np.pi / 2, 0.3], size=n)
    return r * np.exp(1j * th)


def direction(z):
    n = len(z)
    k = rng.integers(0, 5)
    if k == 0:
        v = rng.normal(size=n) + 1j * rng.normal(size=n)
    elif k == 1:                       # near-degenerate direction of A^{1/2}
        t = np.angle(z)
        a = (4 - 3 * np.cos(t)) / 4
        v = np.conj(np.abs(z) * np.exp(-1j * t) * (2 * np.sin(t / 2) ** 2 - 0.5j * np.sin(t))) / a
        v = v + 10.0 ** rng.uniform(-4, 0) * np.linalg.norm(v) * (rng.normal(size=n) + 1j * rng.normal(size=n)) / np.sqrt(n)
    elif k == 2:
        v = z * (1 + 0.1 * rng.normal(size=n))
    elif k == 3:
        v = np.zeros(n, complex)
        v[rng.integers(0, n)] = 1
    else:
        v = 1j * z.imag + 1e-3 * rng.normal(size=n)
    return v / np.linalg.norm(v)


worst = dict(alpha=np.inf, E=np.inf, LA=np.inf, LG=np.inf, P=np.inf)
C0 = 0
for it in range(400000):
    z = sample()
    v = direction(z)
    m, A, R, D, al, be, rho = data(z, v)
    if A < 1e-9 * m or not np.all(np.isfinite(v)):
        continue
    delta = m * rng.choice([0, 1e-8, 1e-4, 1e-2, 1.0])
    LA, LG, E = levi_forms(z, v, delta)
    worst['alpha'] = min(worst['alpha'], 1 - abs(al) ** 2 / (2 * A * D * (1 - 3 * A / (14 * m))))
    worst['E'] = min(worst['E'], E / m - 0.5)
    lowA = 3 / 28 * A / m * D / np.sqrt(A + delta)
    worst['LA'] = min(worst['LA'], LA / lowA - 1)
    worst['LG'] = min(worst['LG'], 1 - LG / (168 * np.sqrt(2) * A * D / m ** 1.5))
    worst['P'] = min(worst['P'], (4000 * LA - LG) * np.sqrt(m))
    if LG > 0:
        C0 = max(C0, LG / LA)
print("all margins below must be >= 0 (up to rounding):")
for k, x in worst.items():
    print("   %-6s %.6g" % (k, x))
print("largest ratio L[E^{1/2}] / L[(A+delta)^{1/2}] seen on the sample: %.3f  (the proof uses 4000)" % C0)
