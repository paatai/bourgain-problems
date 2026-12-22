# claim (eq:onecell) and (eq:PN)+(growth) of part5.tex on the model with arbitrary phases, 130 digits.
# T_K = M_-(z^-) exp(i zeta(z) s3) M_+(z^+), z^+ + z^- = 2z + chi'. Adversary: z at the minimum of |f|, |p_K| minimal, worst direction of r (|r| = omega),
# worst error matrix E of norm varpi = h0/100 (rank one, aligned), h = best of the three heights for the given beta.
import mpmath as mp, random
mp.mp.dps = 130; random.seed(3); pi = mp.pi; I = mp.mpc(0, 1); E = mp.exp
def setup(s, ph, chi1):                       # ph: four phases of a1,b1,a3,b3 ; the others follow from the determinants
    s = mp.mpf(s); a = E(s * s / 8); g = a**-2; b = mp.sqrt(a * a - 1); return s, a, b, g, ph, chi1
def cellmat(S, phi0, z, zp):
    s, a, b, g, ph, chi1 = S; zm = 2 * z + chi1 - zp; a1, b1, a3, b3 = a * E(I * ph[0]), b * E(I * ph[1]), a * E(I * ph[2]), b * E(I * ph[3])
    a2, b2, a4, b4 = mp.conj(a1), mp.conj(b1), mp.conj(a3), mp.conj(b3); ze = s * mp.cos(z + phi0)
    Mp = mp.matrix([[a1, b1 * E(-I * zp)], [b2 * E(I * zp), a2]]); Mm = mp.matrix([[a3, b3 * E(I * zm)], [b4 * E(-I * zm), a4]])
    T = Mm * mp.matrix([[E(I * ze), 0], [0, E(-I * ze)]]) * Mp; k1 = b2 * b3 / (a1 * a3) * E(I * chi1)
    f = lambda w: E(I * s * mp.cos(w + phi0)) + k1 * E(2 * I * w) * E(-I * s * mp.cos(w + phi0))
    return T, f, k1, mp.matrix([[1, b1 / a1 * E(-I * zp)]]), mp.matrix([1, b4 / a3 * E(-I * zm)]), a1 * a3, b1 * b4 / (a1 * a3), zm
nrm = lambda v: mp.sqrt(sum(abs(t)**2 for t in v))
def minf(f, h, s, phi0):                      # min over Gamma of |f(Gamma+ih)|: near sin w = -sigma
    sig = (h + mp.mpf(0)) / (s * mp.sinh(h)); best = (mp.inf, None)
    for w0 in (-mp.asin(sig), pi + mp.asin(sig)):
        lo, hi = w0 - 3 * h, w0 + 3 * h; F = lambda w: abs(f(w - phi0 + I * h)); xs = [lo + (hi - lo) * k / 60 for k in range(61)]; i = min(range(61), key=lambda k: F(xs[k])); l, r = xs[max(i - 1, 0)], xs[min(i + 1, 60)]
        for _ in range(70):
            m1, m2 = l + (r - l) * mp.mpf('.382'), l + (r - l) * mp.mpf('.618')
            if F(m1) < F(m2): r = m2
            else: l = m1
        if F(l) < best[0]: best = (F(l), l - phi0)
    return best
wr = wm = weta = 0; mi = mp.inf; cnt = 0
for s in (15, 15.7, 16.3, 17, 18.5, 20, 23, 27):
    h0 = E(-mp.mpf(s)**2 / 16)
    for t in range(10):
        ph = [random.uniform(0, 6.283) for _ in range(4)]; chi1 = random.uniform(0, 6.283); phi0 = random.uniform(0, 6.283)
        if t >= 5:                            # adversarial beta: height 2h0 (or h0,3h0) killed; choose chi1 so that beta = pi - Phi
            hh = (1 + t % 3) * h0; sg = hh / (mp.mpf(s) * mp.sinh(hh)); Ph = 2 * s * mp.cosh(hh) * mp.sqrt(1 - sg**2) + 2 * mp.asin(sg)
            be = pi - Ph; chi1 = 2 * mp.mpf(phi0) - be - (-ph[1] + ph[3] - ph[0] - ph[2])
        S = setup(s, ph, chi1); s_, a, b, g = S[0], S[1], S[2], S[3]; d0 = s_ * h0**2 / 2; om = 2 * g / d0; vp = h0 / 100
        f = cellmat(S, phi0, mp.mpf(0), mp.mpf(0))[1]; c = [(minf(f, j * h0, s_, phi0), j * h0) for j in (1, 2, 3)]; (mf, Gm), h = max(c, key=lambda u: u[0][0]); mi = min(mi, mf / d0)
        for case in range(3):
            G = Gm if case < 2 else random.uniform(0, 6.283); z = G + I * h
            zp = random.uniform(0, 6.283) + I * h; T, f, k1, ell, eK, aa, bb, zm = cellmat(S, phi0, z, zp)
            zmn = pi + mp.arg(bb) - mp.re(zp) + I * h if case != 1 else random.uniform(0, 6.283) + I * h          # z^-_{K+1}: |p_K| minimal
            eN = mp.matrix([1, bb * E(-I * zmn) / (ell[1] * E(I * zp))]); pK = 1 + bb * E(-I * (zp + zmn))
            assert abs((ell * eN)[0] - pK) < mp.mpf(10)**-40 and abs(nrm(eK)) <= 1.5 and abs(pK) >= h
            for sgn in (1, -1):
                u = mp.matrix([mp.conj(ell[0]), mp.conj(ell[1])]); u = u / nrm(u) * om * (-sgn) * pK / abs(pK); v = eN + u          # l_K r opposite to p_K
                vv = mp.matrix([mp.conj(v[0]), mp.conj(v[1])]) / nrm(v); w = mp.matrix([0, 1]) if sgn == 1 else -eK / nrm(eK)
                Er = mp.matrix([[w[0] * vv[0], w[0] * vv[1]], [w[1] * vv[0], w[1] * vv[1]]]) * vp
                Tv = (T + Er) * v; # decomposition of the paper: mu from T_K only
                b2, b3 = mp.conj(b * E(I * ph[1])), b * E(I * ph[3]); a1, a3 = a * E(I * ph[0]), a * E(I * ph[2]); ze = s_ * mp.cos(z + phi0)
                rho1 = b3 / (a1**2 * a3) * E(I * (zm - ze)) * v[1]; mu = a1 * a3 * ((ell * v)[0] * f(z) + rho1); r1 = Tv / mu - eK; eta = mu / (a1 * a3 * pK * f(z)) - 1
                rho2 = E(-I * ze) / a3 * (b2 * E(I * zp) * (ell * v)[0] + v[1] / a1)
                assert nrm((T * v - mu * eK) - mp.matrix([0, rho2])) < mp.mpf(10)**-25 * abs(mu)                        # identity (TKv)
                wr = max(wr, nrm(r1) / om); weta = max(weta, abs(eta) / h0); wm = max(wm, mp.mpf('.99') * d0 / g * abs(pK) / abs(mu)); cnt += 1
print('%d cells: min over all of min|f|/delta0 = %s; max |r\'|/omega = %s (claimed <= 1); max |eta|/h0 = %s (claimed <= 1); max .99 delta0 |p|/(g |mu|) = %s (claimed <= 1)' % (cnt, mp.nstr(mi, 5), mp.nstr(wr, 5), mp.nstr(weta, 5), mp.nstr(wm, 5)))
