"""Auditor A, Lemma C.4 (exact identity) in 60-digit arithmetic, and Lemma C.5 for true blocks (alpha = p/q + eps), own program.
C.5: paired part of XX_m - Q_m X_m computed from the definition (double sums over the block), compared with -i d_m sigma_3."""
import random, math, cmath, time
import mpmath as mp, numpy as np
mp.mp.dps = 60; rng = random.Random(2); t0 = time.time(); e = lambda t: mp.expjpi(2 * t); w = 0
for i in range(60):
    q = rng.choice([1, 2, 3, 5, 8, 12, 21, 34, 55]); p = rng.choice([a for a in range(q if q > 1 else 1) if math.gcd(a, q) == 1] or [0]); sg = rng.choice([1, -1]); vs = rng.choice([0, 1, -1]); b = mp.mpf(rng.random()); th = mp.mpf(rng.random())
    a = [e(sg * (r * b + mp.mpf(p * r * (r - q)) / (2 * q)) + vs * th * r) for r in range(q)]; F = sg * b + vs * th; G = sum(a); g = 1 / (1 - e(-q * F)); c = mp.mpc(0); L = mp.mpc(0)
    for r in range(q): L += a[r] * mp.conj(c); c += a[r]
    w = max(w, abs(L - (abs(G)**2 - q) * g) / (q * abs(g)))
print("(C.6): 60 random cases, q <= 55, largest |left - right| / (q |gamma|) = %s" % mp.nstr(w, 3))
gam = lambda f: 1 / (1 - np.exp(-2j * np.pi * f)); E = {0: np.diag([1, -1]).astype(complex), -1: np.array([[0, 1], [0, 0]], complex), 1: np.array([[0, 0], [-1, 0]], complex)}
print("Lemma C.5: max of |paired + i d_m sigma_3| / (delta^2 (eta + 1/r + 1/(eta r^2))) over 100 random blocks, r(m) >= 4; every pair of indices summed from the definition")
for p, q in ((0, 1), (5, 8), (89, 144), (987, 1597), (83, 1337), (1, 1597)):
    out = []
    for N in (100, 10000, 1000000):
        eta = 1 / (N + .618034); eps = eta / q**2; m_ = 0
        for i in range(100):
            vr = rng.uniform(.05, .45); h = rng.randrange(q); x = rng.random(); r = np.arange(q)
            # c'_K for m near 0: u_m = eta (m - 1/2 - c') = x' + eta (m-1) mod 1
            quad = ((r * (r - 1) // 2) * p % q) / q + eps * r * (r - 1) / 2; xp = (q * x + ((q * (q - 1) // 2) * p % q) / q + q * (q - 1) / 2 * eps) % 1.0
            while True:
                m = rng.randrange(N); u = (xp + eta * (m - 1)) % 1.0; u -= round(u); d = min(abs(u - s_) for s_ in (0, vr, -vr)); rr = min(abs(u + eta / 2 - s_) for s_ in (0, vr, -vr)) / eta
                if rr >= 4: break
            S = np.zeros((2, 2), complex)
            for sg in (1, -1):
                for vs in (0, 1, -1):
                    a = np.exp(2j * np.pi * (sg * (r * (x + q * eps * m) + quad) + vs * ((h * r % q) + vr * r) / q)); c = np.concatenate([[0], np.cumsum(a)[:-1]]); S += -.25 * (np.sum(a * np.conj(c)) / q - abs(a.sum())**2 / q * gam(sg * u + vs * vr)) * E[vs] @ E[-vs]
            dm = (1 / math.tan(math.pi * (vr - u)) + 1 / math.tan(math.pi * (vr + u))) / 8; m_ = max(m_, np.abs(S + 1j * dm * E[0]).max() / (eta + 1 / rr + 1 / (eta * rr * rr)))
        out.append("1/eta = %d: %.3f" % (N, m_))
    print("  %4d/%-5d " % (p, q), "   ".join(out), "  [%.0f s]" % (time.time() - t0))
