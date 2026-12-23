# Steps 1-4 on the model cocycle T_K (exact products, y-average for fixed x, equidistant y).
# Random real constants chi_i, chi', offsets of z^+-; Gamma_K = 2 pi y + random constant (cell dependent).
import numpy as np
rng = np.random.default_rng(3)
def run(s, tau_mult=None, Ncell=60, Ny=64, F=1.0):
    loga = s * s / 8; A = np.exp(loga); a = A * np.exp(1j * rng.uniform(0, 6.3)); b = A * np.exp(1j * rng.uniform(0, 6.3))
    ch = rng.uniform(0, 6.3, 4); chi = rng.uniform(0, 6.3); phi0 = rng.uniform(0, 6.3); e = lambda t: np.exp(1j * t)
    a = a / A; b = b / A          # divide T_K by |a|^2 (the determinant, 1e-266 in this scale, is lost; it is irrelevant here)
    a1, b1, b2, a2 = a * e(ch[0] + ch[1]), b * e(ch[1] - ch[0]), np.conj(b) * e(ch[0] - ch[1]), np.conj(a) * e(-ch[0] - ch[1])
    a3, b3, b4, a4 = np.conj(a) * e(ch[2] + ch[3]), -np.conj(b) * e(ch[3] - ch[2]), -b * e(ch[2] - ch[3]), a * e(-ch[2] - ch[3])
    sp = s * F; k1 = b2 * b3 / (a1 * a3) * e(chi); beta = 2 * phi0 - np.angle(k1); iota = 0.0
    P = 0 if np.cos(beta) >= 0 else np.pi; u = sp**-.5
    k = np.arange(np.ceil((2 * sp * np.cosh(u) - P) / (2 * np.pi)), np.floor((2 * sp * np.cosh(2.7 * u) - P) / (2 * np.pi)) + 1)
    tau = np.arccosh((P + 2 * np.pi * rng.choice(k)) / (2 * sp))
    gK = rng.uniform(0, 6.3, Ncell); off = rng.uniform(0, 6.3, Ncell)
    y = (np.arange(Ny) + rng.uniform()) / Ny
    def growth(t):
        v = np.array([np.ones(Ny, complex), .3 * np.ones(Ny, complex)]); tot = np.zeros(Ny); c0 = 0
        for K in range(Ncell):
            z = 2 * np.pi * y + gK[K] + 1j * t; zp = z + off[K]; zm = z + chi - off[K]; zeta = sp * np.cos(z + phi0)
            v = np.array([a1 * v[0] + b1 * np.exp(-1j * zp) * v[1], b2 * np.exp(1j * zp) * v[0] + a2 * v[1]])
            v = np.array([np.exp(1j * zeta) * v[0], np.exp(-1j * zeta) * v[1]])
            v = np.array([a3 * v[0] + b3 * np.exp(1j * zm) * v[1], b4 * np.exp(-1j * zm) * v[0] + a4 * v[1]])
            nn = np.sqrt(abs(v[0])**2 + abs(v[1])**2); v = v / nn
            if K >= 1: tot += np.log(nn)
        return tot.mean() / (Ncell - 1)
    G = (np.arange(400000) + .5) * 2 * np.pi / 400000
    def m(t):
        w = G + phi0; D = 2 * sp * np.sinh(t) * np.sin(w) + 2 * t; th = 2 * sp * np.cosh(t) * np.cos(w) - 2 * w + beta
        return (-t + .5 * np.log(2 * np.cosh(D) + 2 * np.cos(th))).mean()
    g0, g1, g2 = growth(0), growth(tau), growth(2 * tau); B = sp * np.sinh(tau)
    step1 = m(tau) + 2 * tau; step2 = 2 * B / np.pi - tau - .50125 / B + 2 * tau; step3 = 2 * np.log(2 * np.cosh(2 * tau)) + 2 / np.pi * sp * np.sinh(2 * tau)
    rhs713 = -4 / np.pi * sp * np.sinh(tau) * (np.cosh(tau) - 1) + 2 * tau - 2 * np.log(np.cosh(2 * tau)) - 2 * np.log(2) - 1.0025 / B
    return tau, g0, g1, g2, step1, step2, step3, 2 * g1 - g0 - g2, rhs713
print('all growth rates per cell minus 2 log|a|')
print('  s     tau    growth(0) growth(tau) Step 1  Step 2(lower) growth(2tau) (7.12)  convexity 2g(tau)-g(0)-g(2tau)  (7.13) lower bound for growth(0)')
worst = [9, 9, 9, -9]
for s in list(np.linspace(35, 48, 14)) + list(rng.uniform(35, 48, 26)):
    r = run(s); worst = [min(worst[0], r[2] - r[5]), min(worst[1], r[6] - r[3]), min(worst[2], r[1] - r[8]), max(worst[3], abs(r[2] - r[4]))]
    print('%6.2f %.4f %9.4f %9.4f %9.4f %9.4f %12.4f %9.4f %12.4f %18.4f' % (s, *r))
print('smallest growth(tau)-Step 2 bound %.4f; smallest (7.12)-growth(2tau) %.4f; smallest growth(0)-(7.13) %.4f; largest |growth(tau)-Step 1| %.2e' % tuple(worst))
