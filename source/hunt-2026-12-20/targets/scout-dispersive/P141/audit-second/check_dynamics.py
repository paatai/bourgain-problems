"""Second audit of P141: long run of (1.2) with typical Gibbs data, d = 1, H = g|z|^4/2.

modes |n| <= 4, v_n = exp(-|n|), lambda_n = 1 + n^2 + <n>^{-2} xi_n, data from the Gibbs measure
(independent exponentials y_n, weight exp(-F) is close to 1 for small g and is ignored).
RK4 in the rotating frame.  Printed: extreme quotients |u_n(t)|^2/|u_n(0)|^2, the drift of the energy,
and the largest difference between the measured frequency of theta_n and the first order value
   Omega_n = lambda_n + g v_n^2 (2 sum_m v_m^2 I_m - v_n^2 I_n),    I_m = time average of |u_m|^2,
which is lambda_n + lambda_n d[F]/dy_n of the paper; the difference has to be O(g^2).
"""
import math

import numpy as np

n = np.arange(-4, 5)
M = 32
pos = n % M
v = np.exp(-np.abs(n).astype(float))


def run(g, seed, T=1500.0, h=0.01):
    rng = np.random.default_rng(seed)
    lam = 1 + n.astype(float) ** 2 + (1.0 + np.abs(n)) ** (-2) * rng.uniform(size=9)
    y = rng.exponential(size=9)
    th = rng.uniform(0, 2 * math.pi, size=9)
    w = np.sqrt(y / lam) * np.exp(1j * th)

    def nl(u):
        z = np.zeros(M, complex)
        z[pos] = v * u
        phi = np.fft.ifft(z) * M
        r = np.fft.fft(np.abs(phi) ** 2 * phi) / M
        return g * v * r[pos]

    def energy(u):
        z = np.zeros(M, complex)
        z[pos] = v * u
        phi = np.fft.ifft(z) * M
        return (lam * np.abs(u) ** 2).sum() + g * 0.5 * np.mean(np.abs(phi) ** 4)

    I0 = np.abs(w) ** 2
    E0 = energy(w)
    mn, mx = I0.copy(), I0.copy()
    acc = np.zeros(9)
    ph = np.zeros(9)  # unwrapped phase of w
    e1 = np.exp(1j * lam * h / 2)
    rot = np.ones(9, complex)
    N = int(T / h)
    # Hann-type weights for the frequency: average of the phase derivative with a smooth window
    freq = np.zeros(9)
    W = 0.0
    for k in range(N):
        r0, r1 = rot, rot * e1
        r2 = r1 * e1
        k1 = 1j * nl(w * r0) * r0.conj()
        k2 = 1j * nl((w + h / 2 * k1) * r1) * r1.conj()
        k3 = 1j * nl((w + h / 2 * k2) * r1) * r1.conj()
        k4 = 1j * nl((w + h * k3) * r2) * r2.conj()
        wn = w + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        dph = np.angle(wn / w)
        s = math.sin(math.pi * (k + 0.5) / N) ** 4
        freq += s * dph / h
        A = np.abs(wn) ** 2
        acc += s * A
        W += s
        w = wn
        rot = r2
        mn = np.minimum(mn, A)
        mx = np.maximum(mx, A)
    freq = lam + freq / W
    I = acc / W
    J = v ** 2 * I
    pred = lam + g * v ** 2 * (2 * J.sum() - J)
    return mx / I0, mn / I0, abs(energy(w * rot) - E0) / E0, np.abs(freq - pred).max(), np.abs(freq - lam).max()


if __name__ == "__main__":
    print("   g      seed  max quotient  min quotient  energy drift  |Omega-first order|  |Omega-lambda|")
    for g in (1.0, 0.1, 0.01):
        for seed in (1, 2, 3):
            a, b, e, f, f0 = run(g, seed)
            print("   %5.3f  %d     %.4f        %.4f        %.1e       %.3e            %.3e" % (g, seed, a.max(), b.min(), e, f, f0), flush=True)
