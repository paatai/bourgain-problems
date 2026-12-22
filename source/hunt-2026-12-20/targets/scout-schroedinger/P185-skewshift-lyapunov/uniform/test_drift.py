"""Lemma C.5: paired terms of XX_m - Q_m X_m for real blocks (alpha, not p/q), against -i d_m sigma_3.
Output: max over random blocks of |paired + i d_m sigma_3| / (delta^2 (eta+1/r+1/(eta r^2))), and median of |d_m|/that. Floating point, not a proof."""
import numpy as np
from math import pi, gcd
rng = np.random.default_rng(3)
gam = lambda f: 1 / (1 - np.exp(-2j * pi * f))
E = {0: np.array([[1, 0], [0, -1]], complex), -1: np.array([[0, 1], [0, 0]], complex), 1: np.array([[0, 0], [-1, 0]], complex)}
s3 = E[0]
def one(p, q, eta, vr, m_shift):
    eps = eta / q ** 2; h = int(rng.integers(0, q)); s = 1.0; d2 = s * s * eta; tau = 0.4
    x = rng.random(); rr = np.arange(q)
    # choose the block through u: beta_m = x + q eps m; take m=0 and x random near a wanted u
    u = m_shift * eta                                   # wanted u_m
    # u_m = q x + q(q-1)/2 alpha + eta(m-1), m=0  -> choose x accordingly (any integer K)
    K = int(rng.integers(0, q))
    tri = (q * (q - 1) // 2)
    x = (u + eta - tri * eps - ((tri * p) % q) / q + K) / q
    th = rr * x + ((rr * (rr - 1) // 2 % q) * p % q) / q + eps * rr * (rr - 1) / 2
    paired = np.zeros((2, 2), complex)
    for sg in (1, -1):
        for vs in (0, 1, -1):
            a = np.exp(2j * pi * (sg * th + vs * ((h * rr) % q + vr * rr) / q))
            c = np.concatenate([[0], np.cumsum(a)[:-1]])
            I = np.sum(a * np.conj(c)) / q; g2 = abs(a.sum()) ** 2 / q
            f = sg * u + vs * vr
            paired += -d2 / 4 * (I - g2 * gam(f)) * (E[vs] @ E[-vs])
    dm = d2 / 8 * (1 / np.tan(pi * (vr - u)) + 1 / np.tan(pi * (vr + u)))
    r = min(abs(m_shift), abs(m_shift - vr / eta), abs(m_shift + vr / eta))
    scale = d2 * (eta + 1 / r + 1 / (eta * r * r))
    return np.abs(paired + 1j * dm * s3).max() / scale, abs(dm) / scale, np.abs(paired + 1j * dm * s3).max() / abs(dm)
for p, q, name in [(0, 1, "q=1"), (8, 13, "golden"), (89, 144, "golden"), (987, 1597, "golden"), (3050, 4857, "class M=5"), (876, 23809, "a_1=27"), (1, 4001, "p=1")]:
    for eta in (1e-3, 1e-4, 1e-5):
        out = []
        for _ in range(60):
            vr = 0.1 + 0.3 * rng.random()
            while True:
                ms = (rng.random() - 0.5) / eta
                r = min(abs(ms), abs(ms - vr / eta), abs(ms + vr / eta))
                if r > 3 / np.sqrt(eta): break
            out.append(one(p, q, eta, vr, ms))
        o = np.array(out)
        print(f"q={q:6d} p={p:6d} {name:10s} eta={eta:.0e}: max error/scale {o[:,0].max():7.3f}   median error/|d_m| {np.median(o[:,2]):.2e}", flush=True)
