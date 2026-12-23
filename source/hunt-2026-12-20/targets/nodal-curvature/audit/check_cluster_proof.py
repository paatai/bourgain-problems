"""Audit (AI-generated): test of the steps of the proof in Section 5 of AUDIT.md (nested clusters).
B_0 = {0}, B_{j+1} = (delta B_j - 1) u (delta B_j + 1), n = 2^k.  For a copy c + delta^(k-j) B_j of B_j and 32 z = c + delta^(k-j) w put
Lam(w) = sum over b in B_k of 1/(w - (b - c)/delta^(k-j)).  Claim on Q = {1/2 <= |w| <= 3, |w-1| >= 1/4, |w+1| >= 1/4}:
Lam = 2^(j-1) (L_0 + O(delta)), Lam' = 2^(j-1) (L_0' + O(delta)), L_0 = 1/(w-1) + 1/(w+1), uniformly in j, k and in the copy.
"""
import numpy as np
from fractions import Fraction as Fr


def words(m):
    return [()] if m == 0 else [(e,) + w for e in (-1, 1) for w in words(m - 1)]


def rel(word_c, word_b, j, k, delta):
    """(b - c)/delta^(k-j) without cancellation: b = sum_i e_i delta^(i-1), i = 1..k; c = first k-j letters"""
    s = Fr(0)
    for i in range(k):
        cc = word_c[i] if i < k - j else 0
        s += (word_b[i] - cc) * (Fr(delta) ** i)
    return float(s / Fr(delta) ** (k - j))


rng = np.random.default_rng(1)
w = 3 * np.sqrt(rng.random(4000)) * np.exp(2j * np.pi * rng.random(4000))
w = w[(abs(w) >= .5) & (abs(w - 1) >= .25) & (abs(w + 1) >= .25)]
L0 = 1 / (w - 1) + 1 / (w + 1); L0p = -1 / (w - 1) ** 2 - 1 / (w + 1) ** 2
G = lambda L, Lp: abs((Lp * np.conj(L) ** 2).imag) / abs(L) ** 2
print("identity |Im(L0' conj(L0)^2)|/|L0|^2 = 2|Im w^2|/(|w|^2 |w^2-1|^2): max error %.1e" % np.max(abs(G(L0, L0p) - 2 * abs((w * w).imag) / (abs(w) ** 2 * abs(w * w - 1) ** 2))))
for delta in (Fr(1, 12), Fr(1, 24), Fr(1, 48), Fr(1, 96)):
    worst = np.zeros(3)
    for k in range(1, 8):
        B = words(k)
        for j in range(1, k + 1):
            C = words(k - j); pick = C if len(C) <= 4 else [C[i] for i in rng.choice(len(C), 4, replace=False)]
            for c in pick:
                x = np.array([rel(c, b, j, k, delta) for b in B])
                D = 1 / (w[:, None] - x[None, :]); Lam = D.sum(1) / 2 ** (j - 1); Lamp = -(D ** 2).sum(1) / 2 ** (j - 1)
                worst = np.maximum(worst, [np.max(abs(Lam - L0)), np.max(abs(Lamp - L0p)), np.max(abs(G(Lam, Lamp) - G(L0, L0p)))])
    d = float(delta)
    print(f"delta = 1/{round(1/d)}: sup over k <= 7, all j, copies, Q:  |Lam/2^(j-1) - L0|/delta = {worst[0]/d:.2f},  same for the derivative {worst[1]/d:.2f},  for the integrand {worst[2]/d:.2f}", flush=True)

# kappa = integral of 2|Im w^2|/(|w|^2 |w^2-1|^2) over Q, and over the plane (exact value pi^2)
r = np.linspace(.5, 3, 4001); r = .5 * (r[1:] + r[:-1]); t = 2 * np.pi * (np.arange(4000) + .5) / 4000
W = r[:, None] * np.exp(1j * t)[None, :]; I = 2 * abs(np.sin(2 * t))[None, :] / abs(W * W - 1) ** 2 * ((abs(W - 1) >= .25) & (abs(W + 1) >= .25))
kap = float((I * r[:, None]).sum() * (r[1] - r[0]) * 2 * np.pi / 4000)
print("kappa(Q) = %.3f  (whole plane: pi^2 = %.3f)" % (kap, np.pi ** 2))
# exponent N for every beta: 1 + n log 3 <= N <= 1 + n log(17/3)
for k in range(1, 8):
    b = np.array([sum(e * (1 / 12) ** i for i, e in enumerate(wd)) for wd in words(k)]) / 32; n = 2 ** k; out = []
    for beta in np.arange(8) * np.pi / 8:
        m = []
        for R in (1.0, .25):
            z = R * np.exp(2j * np.pi * (np.arange(8192) + .5) / 8192); la = np.log(abs(z[:, None] - b)).sum(1); ph = np.angle(z[:, None] - b).sum(1) + beta
            m.append(np.max(la + np.log(abs(np.cos(ph)))))
        out.append(1 + m[0] - m[1])
    print(f"n = {n:3d}: N between {min(out):.2f} and {max(out):.2f} over beta;  1 + n log 3 = {1+n*np.log(3):.2f}, 1 + n log(17/3) = {1+n*np.log(17/3):.2f}")
