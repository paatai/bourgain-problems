# Second audit of Theorem U, Part C: exact identities, own code.
#  (a) Lemma C.4 (C.6);  (b) Lemma C.3: phases of the six amplitudes at the resonance points, chi' independent of K, x, y;  (c) Lemma C.5: paired terms of XX_m - Q_m X_m;  (d) (F2)
import math, random, cmath, numpy as np
random.seed(11); pi = math.pi
def e(t): return np.exp(2j * pi * np.asarray(t))
gam = lambda f: 1 / (1 - cmath.exp(-2j * pi * f))
w = 0
for _ in range(300):
    q = random.randint(1, 80); p = 0 if q == 1 else random.choice([a for a in range(1, q) if math.gcd(a, q) == 1]); sg = random.choice([1, -1]); vs = random.choice([-1, 0, 1]); be, th = random.random(), random.random(); r = np.arange(q)
    a = e(sg * (r * be + (p * r * (r - q) % (2 * q)) / (2 * q)) + vs * th * r); G = a.sum(); left = sum(a[i] * a[:i].conj().sum() for i in range(q)); right = (abs(G)**2 - q) * gam(q * (sg * be + vs * th)); w = max(w, abs(left - right) / (q + abs(right)))
print("(a) (C.6): 300 random cases, largest relative deviation %.1e" % w)
def bj(p, q, j): r = np.arange(q); return cmath.phase(e((p * r * (r - q) % (2 * q)) / (2 * q) - (j % q) * r / q).sum())
from fractions import Fraction as Fr
print("(b) Lemma C.3 with exact rational phases: largest |e^{-tau}e(Phi_nu(m))g_nu(m_bullet) - e^{i z} e(eta/2 (m-m_bullet)^2)|/eta; largest error of (C.4); spread of chi' over K, x, y")
rf = lambda: Fr(random.getrandbits(40), 2**40); ex = lambda t: cmath.exp(2j * pi * float(t % 1))
for p, q in ((0, 1), (1, 2), (8, 13), (55, 89), (29, 70), (14, 785)):
    for eta in (Fr(1, 1009), Fr(1, 100003)):
        dev = 0; d4 = 0; chis = []; vr = Fr(1, 20) + Fr(2, 5) * rf(); h = random.randrange(q); th = (h + vr) / q; eps = eta / q**2; al = Fr(p, q) + eps
        for _ in range(4):
            x, y = rf(), rf(); K = random.randint(-3, 3); c = Fr(1, 2) - (q * x + Fr(q * (q - 1), 2) * al + K) / eta; Theta = lambda m: y - eta / 2 * c * c + eta / 2 * (m - c)**2
            m = int(c) + random.randint(-50, 50); n = q * m; d4 = max(d4, abs(ex(y + n * x + Fr(n * (n - 1), 2) * al) - ex(Theta(m)))); z = y - eta / 2 * c * c; b = lambda j: bj(p, q, j) ; zz = {}
            for v, mb in ((0, c), (1, c - vr / eta), (-1, c + vr / eta)):
                be = x + q * eps * mb; g = sum(ex(r * be + Fr(r * (r - 1), 2) * al + v * th * r) for r in range(q)) / math.sqrt(q)
                zz[v] = cmath.exp(1j * b(K - v * h)) * ex(z + v * vr * c - (vr**2 / (2 * eta) if v else 0)); dev = max(dev, abs(ex(Theta(m) + v * vr * m) * g - zz[v] * ex(eta / 2 * (m - mb)**2)) / float(eta))
            chis.append(zz[1] * zz[-1] / zz[0]**2)
        rbar = pow(p, -1, q) if q > 1 else 0; chi = cmath.exp(-2j * pi * float(Fr(rbar * h * h, q) % 1)) * ex(-vr**2 / eta)
        print("    p/q = %4d/%-4d eta = 1/%d: %.3f   %.1e   %.1e (from the formula -2 pi r h/q - 2 pi varrho^2/eta, r = h/p mod q)" % (p, q, eta.denominator, dev, d4, max(abs(a - chi) for a in chis)), flush=True)
print("(c) Lemma C.5: largest |paired(XX - Q X) + i d sigma_3| / (delta^2 (eta + 1/r + 1/(eta r^2))), delta = 1, 40 random blocks")
E = {0: np.diag([1., -1.]).astype(complex), -1: np.array([[0, 1], [0, 0]], complex), 1: -np.array([[0, 0], [1, 0]], complex)}
for p, q in ((0, 1), (8, 13), (55, 89), (377, 610), (14, 785), (4181, 6765)):
    for eta in (1e-3, 1e-5):
        best = 0; eps = eta / q**2; al = p / q + eps; r = np.arange(q)
        for _ in range(40):
            vr = random.uniform(.05, .45); th = (random.randrange(q) + vr) / q
            while True:
                u = random.uniform(-.5, .5); dist = min(abs(u), abs(u - vr), abs(u + vr))
                if dist > 5 * eta: break
            rr = dist / eta; be = (u + eta - q * (q - 1) / 2 * eps - (q - 1) * p / 2) / q        # q beta_m + (q-1)p/2 = u_m + eta - q(q-1) eps/2
            be += random.randrange(q) / q; S = np.zeros((2, 2), complex)
            for sg in (1, -1):
                for vs in (0, 1, -1):
                    a = e(sg * (r * be + (p * (r * (r - 1) // 2) % q) / q + r * (r - 1) / 2 * eps) + vs * th * r); C = np.concatenate([[0], np.cumsum(a)[:-1]]); I = (a * C.conj()).sum() / q; g2 = abs(a.sum())**2 / q
                    S += -.25 * (I - g2 * gam(sg * u + vs * vr)) * E[vs] @ E[-vs]
            d = (1 / math.tan(pi * (vr - u)) + 1 / math.tan(pi * (vr + u))) / 8; best = max(best, np.abs(S + 1j * d * E[0]).max() / (eta + 1 / rr + 1 / (eta * rr**2)))
        print("    p/q = %4d/%-4d eta = %.0e: %.3f" % (p, q, eta, best), flush=True)
