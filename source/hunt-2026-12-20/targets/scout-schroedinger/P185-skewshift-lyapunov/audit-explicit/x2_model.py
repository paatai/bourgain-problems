# (7.5), (4.1), (4.2), (7.9), (7.11) from the matrices themselves, 80 digits, random phases chi_i.
import random
from mpmath import mp, mpf, mpc, matrix, exp, cos, sin, sinh, cosh, pi, log, sqrt, arg, fabs
mp.dps = 400
random.seed(5)
R = lambda a, b: mpf(random.uniform(a, b))
def norm2(M):   # largest singular value of a 2x2 matrix
    t = sum(fabs(M[i, j])**2 for i in range(2) for j in range(2)); d = fabs(M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0])**2
    return sqrt((t + sqrt(abs(t * t - 4 * d))) / 2)
def model(s, F, phi0, ch, argb, loga):
    A = exp(loga) * exp(mpc(0, R(0, 6))); a = A; b = sqrt(fabs(a)**2 - 1) * exp(mpc(0, argb))
    e = lambda t: exp(mpc(0, t))
    a1, b1, b2, a2 = a * e(ch[0] + ch[1]), b * e(ch[1] - ch[0]), b.conjugate() * e(ch[0] - ch[1]), a.conjugate() * e(-ch[0] - ch[1])
    a3, b3, b4, a4 = a.conjugate() * e(ch[2] + ch[3]), -b.conjugate() * e(ch[3] - ch[2]), -b * e(ch[2] - ch[3]), a * e(-ch[2] - ch[3])
    Mp = lambda w: matrix([[a1, b1 * exp(-1j * w)], [b2 * exp(1j * w), a2]]); Mm = lambda w: matrix([[a3, b3 * exp(1j * w)], [b4 * exp(-1j * w), a4]])
    return dict(a=a, b=b, a1=a1, b1=b1, b2=b2, a3=a3, b3=b3, b4=b4, Mp=Mp, Mm=Mm, sp=s * F, phi0=phi0)
w5 = w41 = w42 = worst79 = mpf(0); worst711 = [mpf(0), mpf(0)]; cnt = 0
for trial in range(400):
    s = R(35, 45); F = R(.99, 1.01); phi0 = R(.7, .87); ch = [R(0, 6.3) for _ in range(4)]
    m = model(s, F, phi0, ch, R(0, 6.3), s * s / 8 + R(-.005, .005))
    chi = R(0, 6.3)                                # chi' of (2.6)
    sp = m['sp']; zeta = lambda z: sp * cos(z + phi0)
    k1 = m['b2'] * m['b3'] / (m['a1'] * m['a3']) * exp(1j * chi); iota = -log(fabs(k1)); beta = 2 * phi0 - arg(k1)
    f1 = lambda z: exp(1j * zeta(z)) + k1 * exp(2j * z) * exp(-1j * zeta(z))
    G, tau = R(0, 6.3), R(.02, 1); z = mpc(G, tau)
    # (7.5)
    w = G + phi0; B = sp * sinh(tau); D = 2 * B * sin(w) + 2 * tau + iota; th = 2 * sp * cosh(tau) * cos(w) - 2 * w + beta
    lhs = fabs(f1(z))**2; rhs = exp(-2 * tau - iota) * (2 * cosh(D) + 2 * cos(th)); w5 = max(w5, fabs(lhs / rhs - 1))
    # cell with z^+ + z^- = 2z + chi'
    off = R(0, 6.3); zp = z + off; zm = z + chi - off
    E = matrix([[exp(1j * zeta(z)), 0], [0, exp(-1j * zeta(z))]]); Mp, Mm = m['Mp'](zp), m['Mm'](zm); T = Mm * E * Mp
    # (7.9)
    U = fabs(m['a'])**2 * (2 * cosh(tau))**2 * exp(sp * sinh(tau) * fabs(sin(G + phi0))); worst79 = max(worst79, norm2(T) / U)
    # (4.1), (4.2)
    v = matrix([mpc(R(-1, 1), R(-1, 1)), mpc(R(-1, 1), R(-1, 1))])
    lp = v[0] + m['b1'] / m['a1'] * exp(-1j * zp) * v[1]; y = Mp * v
    w41 = max(w41, fabs(y[0] - m['a1'] * lp) / norm2(Mp), fabs(y[1] - (m['a1'] * lp * m['b2'] / m['a1'] * exp(1j * zp) + v[1] / m['a1'])) / norm2(Mp))
    lm = v[0] + m['b3'] / m['a3'] * exp(1j * zm) * v[1]; y = Mm * v
    w42 = max(w42, fabs(y[0] - m['a3'] * lm) / norm2(Mm), fabs(y[1] - (m['a3'] * lm * m['b4'] / m['a3'] * exp(-1j * zm) + v[1] / m['a3'])) / norm2(Mm))
    # (7.11) with an admissible perturbation of the matrix (norm 1/100) and of the start vector (norm omega)
    u = 1 / sqrt(sp); tau = R(float(u), float(2.7 * u)); z = mpc(G, tau)
    if fabs(f1(z)) < mpf(1) / 2: continue
    cnt += 1
    zp = z + off; zm = z + chi - off; zmL = mpc(R(0, 6.3), tau)     # z^-_{K+1}
    E = matrix([[exp(1j * zeta(z)), 0], [0, exp(-1j * zeta(z))]]); T = m['Mm'](zm) * E * m['Mp'](zp)
    om = exp(-s * s / 8); eL = matrix([1, m['b4'] / m['a3'] * exp(-1j * zmL)]); eK = matrix([1, m['b4'] / m['a3'] * exp(-1j * zm)])
    P = matrix(2, 2)
    for i in range(2):
        for j in range(2): P[i, j] = mpc(R(-1, 1), R(-1, 1))
    P = P / (100 * norm2(P)); r = matrix([mpc(R(-1, 1), R(-1, 1)), mpc(R(-1, 1), R(-1, 1))]); r = r * om / sqrt(fabs(r[0])**2 + fabs(r[1])**2)
    out = (T + P) * (eL + r); mu = out[0]           # first component of e_K is 1; r' is put into the 2nd component
    pK = 1 + m['b1'] * m['b4'] / (m['a1'] * m['a3']) * exp(-1j * (zp + zmL))
    assert fabs(pK) >= tau
    rp = fabs(out[1] / mu - eK[1]); eta = fabs(mu / (m['a1'] * m['a3'] * f1(z) * pK) - 1)
    worst711 = [max(worst711[0], rp / om), max(worst711[1], eta)]
mp.dps = 6
print('(7.5) relative error', w5); print('(4.1), (4.2) relative error', w41, w42); print('(7.9) max ||T_K||/U_K =', worst79)
print('(7.11)', cnt, 'cells: max |r\'|/omega =', worst711[0], '  max |eta_K| =', worst711[1])
