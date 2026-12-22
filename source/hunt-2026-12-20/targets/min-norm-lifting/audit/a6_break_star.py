"""Audit, part 6: attempt to break inequality (*) through a dual necessary condition (alias-free version).

If (*)  int|w| <= K int|w+h|  holds (w_j >= 0, h_j in H^1_0, l^2 norm), then by duality for every measurable
e : T -> S^{n-1} cap R_+^n and every eps there is u in H^infty(l^2_n), |u| <= 1, with Re sum e_k u_k >= 1/K - eps, hence
        sum_k || P_+(e_k f) ||_2^2  >=  1/K^2          for all f in H^2, ||f||_2 = 1.                          (N)
So   K >= (1 - Q)^(-1/2),   Q = sum_k || P_-(e_k f) ||_2^2 .
Q is convex in e and quadratic in f, so alternating maximisation is monotone.

Discretisation without aliasing: e is constant on blocks, f is a trigonometric polynomial with frequencies in a finite
set J, and only the frequencies m in a finite set of P_-(e_k f) are counted.  The Fourier coefficients of the step
functions e_k are exact, all convolutions are linear.  So the computed Q is a LOWER bound of the true Q, and every printed
number is a valid lower bound for K (up to rounding).
(A first version of this script used the discrete circle Z_M with M-point FFTs; there products of analytic functions
alias, and it produced the false values sqrt 2, sqrt 3, 1.8, ... , 2.2.  The primal test a8 exposed this.)

Two settings:
  circle : f = sum_{0 <= j < D} f_j z^j ;
  scales : the line in logarithmic coordinates t = +-e^s, s periodic with period L; on the Mellin frequency xi the space H^2
           is the span of v(xi) = (1, -i e^{-pi xi}) / norm; this sees e^L scales at once.
Control: signs allowed, n = 1.
Usage: python3 a6_break_star.py SEED
"""
import sys
import numpy as np

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = np.random.default_rng(seed)


class Model:
    def __init__(s, kind, B, D, M1, L=None):
        s.kind, s.B = kind, B
        if kind == 'circle':
            s.C = 1
            s.J = np.arange(0, D)
            s.m = np.arange(-M1, 0)
            s.v = np.ones((1, D), complex)
            s.p = np.ones((1, M1), complex)
        else:
            s.C = 2
            s.J = np.arange(-D, D + 1)
            s.m = np.arange(-M1, M1 + 1)

            def ab(k):
                x = np.clip(2 * np.pi * np.pi * k / L, -300, 300)          # pi * xi, xi = 2 pi k / L
                return 1 / np.sqrt(1 + np.exp(-2 * x)), -1j / np.sqrt(1 + np.exp(2 * x))
            a, b = ab(s.J)
            s.v = np.stack([a.astype(complex), b])
            a, b = ab(s.m)
            s.p = np.stack([-np.conj(b), a.astype(complex)])
        s.l = np.arange(s.m[0] - s.J[-1], s.m[-1] - s.J[0] + 1)
        s.P = 1 << int(np.ceil(np.log2(len(s.l) + len(s.J))))
        s.S = np.sinc(s.l / B) * np.exp(-1j * np.pi * s.l / B) / B

    def ehat(s, e):
        """e: (n, C, B) block values -> exact Fourier coefficients on the range s.l"""
        return np.fft.fft(e, axis=-1)[..., s.l % s.B] * s.S

    def g(s, E, phi):
        """coefficients of P_-(e_k f) on the range s.m; E = FFT of ehat"""
        F = np.fft.fft(phi * s.v, s.P, axis=-1)
        c = np.fft.ifft(E * F, axis=-1)
        # index: l0 + a, j0 + b -> m = l0 + j0 + a + b
        off = s.m[0] - s.l[0] - s.J[0]
        c = c[..., off:off + len(s.m)]
        return (c * np.conj(s.p)).sum(1)

    def adj(s, E, g):
        """gradient with respect to phi"""
        G = np.zeros((g.shape[0], s.C, s.P), complex)
        off = s.m[0] - s.l[0] - s.J[0]
        G[..., off:off + len(s.m)] = g[:, None, :] * s.p
        G = np.fft.fft(G, axis=-1)
        c = np.fft.ifft((np.conj(E) * G).sum(0), axis=-1)[..., :len(s.J)]
        return (np.conj(s.v) * c).sum(0)

    def grad_e(s, g, phi):
        G = np.zeros((g.shape[0], s.C, s.P), complex)
        off = s.m[0] - s.l[0] - s.J[0]
        G[..., off:off + len(s.m)] = g[:, None, :] * s.p
        F = np.fft.fft(phi * s.v, s.P, axis=-1)
        c = np.fft.ifft(np.fft.fft(G, axis=-1) * np.conj(F), axis=-1)[..., :len(s.l)] * np.conj(s.S)
        fold = np.zeros((g.shape[0], s.C, s.B), complex)
        np.add.at(fold.transpose(2, 0, 1), s.l % s.B, c.transpose(2, 0, 1))
        return (np.fft.ifft(fold, axis=-1) * s.B).real


def climb(S, e, phi, iters, signed=False):
    Q = 0.0
    for it in range(iters):
        E = np.fft.fft(S.ehat(e), S.P, axis=-1)
        for _ in range(3):
            g = S.g(E, phi)
            phi = S.adj(E, g)
            phi = phi / np.linalg.norm(phi)
        g = S.g(E, phi)
        Qn = (np.abs(g) ** 2).sum()
        if it > 50 and Qn - Q < 1e-6:
            return Qn, e, phi
        Q = Qn
        G = S.grad_e(g, phi)
        p = G if signed else np.maximum(G, 0)
        nn = np.sqrt((p ** 2).sum(0))
        bad = nn < 1e-300
        one = np.zeros_like(e)
        np.put_along_axis(one, np.argmax(G, 0)[None], 1.0, axis=0)
        e = np.where(bad, one, p / np.where(bad, 1, nn))
    return Q, e, phi


def start(S, n, kind):
    B = S.B
    if kind == 'random smooth':
        k = np.fft.fftfreq(B, 1.0 / B)
        w = rng.choice([2, 5, 15, 50])
        e = np.abs(np.fft.ifft(np.fft.fft(rng.normal(size=(n, S.C, B)), axis=-1) * np.exp(-(k / w) ** 2), axis=-1).real) + 1e-9
    elif kind == 'random labels':
        b = rng.choice([1, 2, 4, 8, 16])
        lab = np.repeat(rng.integers(0, n, size=(S.C, B // b + 1)), b, axis=-1)[..., :B]
        e = np.stack([(lab == k).astype(float) for k in range(n)])
    elif kind == 'intervals':
        cuts = np.sort(rng.integers(0, B, size=(int(rng.choice([1, 2, 4])) * n,)))
        lab = np.searchsorted(cuts, np.arange(B)) % n
        e = np.zeros((n, S.C, B))
        for c in range(S.C):
            for k in range(n):
                e[k, c] = (np.roll(lab, 0) + c) % n == k
    elif kind == 'geometric intervals':
        x = np.arange(B) + 1.0
        lab = np.minimum(np.floor(np.log2(B / x)).astype(int), n - 1)
        e = np.zeros((n, S.C, B))
        for c in range(S.C):
            for k in range(n):
                e[k, c] = (lab + c) % n == k
    e = e / np.sqrt((e ** 2).sum(0))
    D = len(S.J)
    phi = (rng.normal(size=D) + 1j * rng.normal(size=D)) * np.exp(-np.abs(S.J) / rng.choice([3, 10, 40, 200]))
    return e, phi / np.linalg.norm(phi)


if __name__ == '__main__':
    kinds = ['random smooth', 'intervals', 'geometric intervals', 'random labels']
    print("seed", seed)
    S = Model('circle', 256, 128, 2048)
    b = 0
    for _ in range(6):
        e, phi = start(S, 1, 'random smooth')
        e = np.sign(rng.normal(size=(1, 1, 256)))
        b = max(b, climb(S, e, phi, 400, signed=True)[0])
    print("control, signed e, n = 1, circle:  lower bound for K = %.3f  (true value: infinite)" % (1 - b) ** -0.5, flush=True)
    for name, S, reps in (("circle B=256 D=128", Model('circle', 256, 128, 2048), 4),
                          ("scales L=20 B=256", Model('scales', 256, 96, 1024, 20.0), 4),
                          ("scales L=80 B=512", Model('scales', 512, 192, 2048, 80.0), 2)):
        for n in (1, 2, 3, 4, 8, 16, 32, 64):
            best = (0, '')
            for kind in kinds:
                for _ in range(reps if n < 32 else 2):
                    e, phi = start(S, n, kind)
                    Q, e, phi = climb(S, e, phi, 200 if n <= 8 else 100)
                    best = max(best, (Q, kind))
            print("%-20s n=%-3d best lower bound for K = %.4f   (start: %s)" % (name, n, (1 - best[0]) ** -0.5, best[1]), flush=True)
