# Sanity checks for the proof of Proposition 8 as printed in draft/p047-v2-final.tex, Section 7.5 (not parts of a proof).
# Every displayed step is tested for random outer functions Psi with |Psi| >= 1.
#  a  (7.21): R F computed by FFT in x against the closed formula. This test needs a grid function Psi^(-1/2) that is analytic.
#     For smooth Psi this is true up to rounding. For Psi with peaks or jumps it is not (aliasing), so the convergence with the grid is shown.
#  b  |phi_x^(l)| <= (l+1) rho^l, no negative frequencies
#  c  sum_{l > N/2} (l+1) rho^l <= C delta^-2 exp(-delta N/4), delta^-2 exp(-1/(4 delta)) <= 64 e^-2
#  d  P_rho * |phi| <= 3 |phi|, and the two pointwise inequalities used for it
#  e  omega <= P_rho * |Psi|^(1/2);  3 I >= II omega(x)/omega(y) |phi(y-x)| >= int |phi| >= (1/pi) log(1/delta)
#  f  lower bound of int ||(R F)(x,.)||_E dx by the test functions of the proof, and the lower bound by 1
#  g  f(g) = sum_{k <= N} rho^k ghat(k, N-k): the Fourier coefficients of F on the relevant frequencies
import numpy as np

rng = np.random.default_rng(20261222)


def outer(n, kind):
    """Values of Psi^(1/2), Psi^(-1/2) on the grid and the Taylor coefficients of log(Psi)/2; |Psi| >= 1."""
    s = 2 * np.pi * np.arange(n) / n
    if kind == 0:
        v = np.zeros(n)
    elif kind == 1:                       # smooth
        v = sum(rng.normal() * np.cos(k * s + rng.uniform(0, 6.3)) for k in range(1, 6))
        v = 2 * (v - v.min())
    elif kind == 2:                       # a few high peaks on a fine scale
        v = np.zeros(n)
        for _ in range(4):
            c, w = rng.uniform(0, 2 * np.pi), 2.0 ** -rng.integers(2, 8)
            d = np.abs(np.exp(1j * s) - np.exp(1j * c))
            v = np.maximum(v, np.log(1 + rng.uniform(1, 3) / w / (1 + (d / w) ** 2)))
    else:                                 # rough: two values on random arcs
        v = np.zeros(n)
        for _ in range(12):
            a, b = rng.integers(0, n), rng.integers(1, n // 16)
            v[np.arange(a, a + b) % n] = np.log(rng.uniform(1, 30))
    h = np.fft.fft(v) / n
    k = np.fft.fftfreq(n, 1 / n)
    co = np.where(k > 0, 2 * h, np.where(k == 0, h, 0)) / 2
    co[n // 2] = 0
    co[0] -= np.log(np.abs(np.exp(n * np.fft.ifft(co))).min())    # the grid function has |Psi| >= 1 exactly
    return np.exp(n * np.fft.ifft(co)), co


worst = dict(a=0, b=0, neg=0, d=0, d1=0, d2=0, e1=0, e2=9, e3=9, e4=9, f=9, one=9, g=0)
for delta in (1 / 2, 1 / 3, 1 / 4, 1 / 8, 1 / 16):
    rho = 1 - delta
    N = int(np.ceil(delta ** -2))
    n = 2048
    s = 2 * np.pi * np.arange(n) / n
    k = np.fft.fftfreq(n, 1 / n)
    e = np.exp(1j * s)
    phi = 1 / (1 - rho * e)
    aphi = np.abs(phi)
    P = (1 - rho ** 2) * aphi ** 2
    conv = lambda f, g: np.real(np.fft.ifft(np.fft.fft(f) * np.fft.fft(g))) / n
    # c
    l = np.arange(N // 2 + 1, 200 * int(1 / delta) + N)
    l = l[l > N / 2]
    tail = float(np.sum((l + 1) * rho ** l))
    bound = delta ** -2 * np.exp(-delta * N / 4)
    # d
    worst['d'] = max(worst['d'], (conv(P, aphi) / aphi).max())
    worst['d1'] = max(worst['d1'], (np.abs(1 - e) / np.abs(1 - rho * e)).max())
    S, T = np.meshgrid(s[::16], s[::16], indexing='ij')
    ph = lambda u: 1 / np.abs(1 - rho * np.exp(1j * u))
    worst['d2'] = max(worst['d2'], (ph(T) / (ph(S) * (1 + np.abs(1 - np.exp(1j * (S - T))) * ph(T)))).max())
    L1 = aphi.mean()
    worst['e4'] = min(worst['e4'], L1 / (np.log(1 / delta) / np.pi))
    mult = np.minimum(1, 2 * np.maximum(0, 1 - np.abs(k) / N))
    for kind in range(4):
        for _ in range(3):
            half, co = outer(n, kind)
            inv = 1 / half
            assert np.abs(half).min() >= 1 - 1e-9
            inside = np.exp(n * np.fft.ifft(co * rho ** np.abs(k)))      # Psi^(1/2)(rho e^{iy})
            om = np.abs(inside)
            worst['e1'] = max(worst['e1'], (om / conv(P, np.abs(half))).max())
            I = np.mean(np.abs(half) * conv(1 / om, aphi))               # |phi| is even
            J = np.mean(om * conv(1 / om, aphi))
            worst['e2'] = min(worst['e2'], 3 * I / J)
            worst['e3'] = min(worst['e3'], J / L1)
            val, tv = 0, 0
            xs = range(0, n, 32)
            for ix in xs:
                x = s[ix]
                px = np.roll(phi, ix) / inside                            # phi_x(y), phi(y-x)
                c = np.fft.fft(px) / n
                pos = k >= 0
                worst['neg'] = max(worst['neg'], np.abs(c[(k < 0) & (k > -n // 4)]).max())
                sel = pos & (k < n // 4)
                worst['b'] = max(worst['b'], (np.abs(c[sel]) - (k[sel] + 1) * rho ** k[sel]).max())
                sg = np.conj(px) / np.abs(px)
                g = np.exp(1j * N * s) * np.fft.ifft(mult * np.fft.fft(sg)) / 3
                assert np.abs(g).max() <= 1 + 1e-9
                slice_ = half[ix] * np.exp(-1j * N * s) * px
                val += abs(np.mean(slice_ * g))
                tv += slice_ * np.exp(1j * N * s)
            m = len(xs)
            A = np.mean(np.abs(half) ** 2)
            lower = np.mean(np.abs(half)) and (I / 3 - tail / 3 * np.mean(np.abs(half)))
            worst['f'] = min(worst['f'], (val / m) / max(lower, 1e-9) if lower > 0 else 9)
            # f represents the same functional: int (R F) e^{iNy} = 1
            RF0 = np.mean([np.mean(half[i] * np.roll(phi, i) / inside) for i in range(n)])
            if kind <= 1:
                worst['one'] = min(worst['one'], 1 - abs(RF0 - 1))
            # a
            for iy in rng.integers(0, n, 4) if kind <= 1 else ():
                Fy = P[(np.arange(n) - iy) % n]                           # P_rho(x-y)
                num = half * np.fft.ifft(np.where(k <= 0, np.fft.fft(inv * Fy), 0))
                ex = half * phi[(iy - np.arange(n)) % n] / inside[iy]
                worst['a'] = max(worst['a'], np.abs(num - ex).max() / np.abs(ex).max())
    # g
    q = 256 if N <= 100 else 1024
    y = 2 * np.pi * np.arange(q) / q
    X, Y = np.meshgrid(y, y, indexing='ij')
    F = (1 - rho ** 2) / np.abs(np.exp(1j * X) - rho * np.exp(1j * Y)) ** 2 * np.exp(-1j * N * Y)
    H = np.fft.ifft2(F)                                                   # H[m, l] = int F e^{i(mx+ly)}
    m_ = min(q // 2, N + 5)
    want = np.zeros((m_, q // 2))
    for j in range(min(m_, N + 1)):
        if N - j < q // 2:
            want[j, N - j] = rho ** j
    if N < q // 2:
        worst['g'] = max(worst['g'], np.abs(H[:m_, :q // 2] - want).max())
    print(f'delta = 1/{round(1 / delta):3d}  N = {N:4d}  sum_(l>N/2) (l+1) rho^l = {tail:.3f}  divided by delta^-2 e^(-delta N/4) = {tail / bound:.3f}'
          f'  delta^-2 e^(-1/(4 delta)) = {delta ** -2 * np.exp(-1 / (4 * delta)):.3f}  int|phi| = {L1:.3f}')
print('a  largest relative error of (7.21), smooth Psi           ', f"{worst['a']:.1e}")
for name in ('peaks', 'jumps'):
    line = []
    for n in (2048, 8192, 32768, 131072):
        s = 2 * np.pi * np.arange(n) / n
        k = np.fft.fftfreq(n, 1 / n)
        w = 0
        for seed in range(6):
            r = np.random.default_rng(seed)
            v = np.zeros(n)
            for _ in range(4 if name == 'peaks' else 12):
                c, q, h = r.uniform(0, 2 * np.pi), 2.0 ** -r.uniform(2, 7), r.uniform(1, 30)
                v = np.maximum(v, np.log(1 + h / (1 + (np.abs(np.exp(1j * s) - np.exp(1j * c)) / q) ** 2))) if name == 'peaks' else np.where((s - c) % (2 * np.pi) < q, np.log(h), v)
            h = np.fft.fft(v) / n
            co = np.where(k > 0, 2 * h, np.where(k == 0, h, 0)) / 2
            co[n // 2] = 0
            half = np.exp(n * np.fft.ifft(co))
            for delta in (1 / 2, 1 / 8, 1 / 16):
                rho = 1 - delta
                inside = np.exp(n * np.fft.ifft(co * rho ** np.abs(k)))
                P, phi = (1 - rho ** 2) / np.abs(1 - rho * np.exp(1j * s)) ** 2, 1 / (1 - rho * np.exp(1j * s))
                for iy in (n // 7, n // 3, 5 * n // 8):
                    num = half * np.fft.ifft(np.where(k <= 0, np.fft.fft(P[(np.arange(n) - iy) % n] / half), 0))
                    ex = half * phi[(iy - np.arange(n)) % n] / inside[iy]
                    w = max(w, np.sqrt(np.mean(np.abs(num - ex) ** 2) / np.mean(np.abs(ex) ** 2)))
        line.append(f'{w:.1e}')
    print(f'a  relative L2 error of (7.21), Psi with {name}, grids 2^11, 2^13, 2^15, 2^17:', ', '.join(line))
print('b  largest excess of |phi_x^(l)| over (l+1) rho^l         ', f"{worst['b']:.1e}", '  negative frequencies', f"{worst['neg']:.1e}")
print('d  largest P_rho*|phi| / |phi|  (bound 3)                 ', f"{worst['d']:.3f}")
print('d  largest |1-e^{iv}| / |1-rho e^{iv}|  (bound 2)         ', f"{worst['d1']:.3f}")
print('d  largest |phi(t)| / (|phi(s)|(1+|1-e^{i(s-t)}||phi(t)|))', f"{worst['d2']:.3f}")
print('e  largest omega / P_rho*|Psi|^(1/2)  (bound 1)           ', f"{worst['e1']:.6f}")
print('e  smallest 3I / II omega(x)/omega(y)|phi(y-x)|  (>= 1)   ', f"{worst['e2']:.3f}")
print('e  smallest II omega(x)/omega(y)|phi(y-x)| / int|phi|(>=1)', f"{worst['e3']:.6f}")
print('e  smallest int|phi| / ((1/pi) log(1/delta))  (>= 1)      ', f"{worst['e4']:.3f}")
print('f  smallest (value of the test functions)/(I/3 - error)   ', f"{worst['f']:.3f}", '  (>= 1 up to the grid in x)')
print('f  int int (R F) e^{iNy} = 1, largest error, smooth Psi   ', f"{1 - worst['one']:.1e}")
print('g  Fourier coefficients of F for m, l >= 0, largest error ', f"{worst['g']:.1e}")
