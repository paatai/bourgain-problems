# End-to-end test of the PRINTED one-step lemma (Lemma 66, l. 2010-2070 of the version ef7205b3), with the printed correction b_1 + b_2.
# FFT on the circle; it supports the reading, it is not a proof. One core.
import numpy as np, math

N = 2 ** 22
th = np.arange(N) * (2 * math.pi / N)
dth = 2 * math.pi / N
freq = np.fft.rfftfreq(N, 1 / N)

def conj(w):                       # conjugate function: e^{ikx} -> -i sgn(k) e^{ikx}
    W = np.fft.rfft(w); W[1:] *= -1j; W[0] = 0; W[-1] = 0
    return np.fft.irfft(W, N)

def ext(re, im, z):                # value at z in D of the analytic function with boundary values re + i im
    c = np.fft.fft(re + 1j * im)[: N // 2] / N
    k = np.arange(400)
    return np.sum(c[:400] * z ** k)

def S(x):                          # smooth step, S(x)+S(1-x)=1
    x = np.clip(x, 0, 1); out = np.zeros_like(x); out[x >= 1] = 1
    m = (x > 0) & (x < 1); a = np.exp(-1 / x[m]); b = np.exp(-1 / (1 - x[m])); out[m] = a / (a + b)
    return out

def bump(x, c, half, w):           # 1 near c, 0 for |x-c| >= half
    return S((half - np.abs(x - c)) / w)

L0, e1 = 2.0, 0.3
A0 = 1.0                           # E_0 = [A0, A0+L0]
L1 = 0.5 * (1 - e1) * L0
arcs = [(A0, A0 + L1), (A0 + L0 - L1, A0 + L0)]
gaps = [(A0 + L1, A0 + L0 - L1), (A0 + L0, A0 + 2 * math.pi)]     # generation 1, generation 0
ang = np.where(th < A0, th + 2 * math.pi, th)                     # angles in [A0, A0+2pi)

def in_arc(a, b): return (ang >= a) & (ang <= b)
E1 = in_arc(*arcs[0]) | in_arc(*arcs[1])
dist = np.full(N, 9.0)
for a, b in arcs:
    for s in (-2 * math.pi, 0, 2 * math.pi):
        dist = np.minimum(dist, np.maximum(np.maximum(a + s - ang, ang - b - s), 0))

# F = i H[b], b with compact support in the two old gaps, integral 0 over each; not symmetric
b = np.zeros(N)
for (a, c), f in zip(gaps, (0.31, 0.17)):
    l = c - a
    x1 = bump(ang, a + 0.35 * l, 0.22 * l, 0.2 * l); x2 = bump(ang, a + 0.66 * l, 0.2 * l, 0.15 * l)
    b += f * (x1 - x2 * x1.sum() / x2.sum())
FR, FI = -conj(b), b
rho = np.abs(FR[E1]).max()
z0 = 0.3 + 0.2j
F0 = ext(FR, FI, z0)
print(f"rho = {rho:.4f}, max|F| = {np.hypot(FR, FI).max():.4f}, |F(z0)| = {abs(F0):.4f}")

def run(M, delta, dp, d, n, small):
    Q = math.cosh(dp * M)
    phi = lambda s: S((delta / 2 - np.abs(s)) / (delta - dp))
    h = 2.0 ** -n * L1
    alpha = S((2 * d - dist) / d * 1.0)                            # 1 on X_d, 0 outside X_2d
    chi0 = np.full(N, dp)
    for a, c in arcs:
        near = np.zeros(N, bool)
        rel = (ang - a + math.pi) % (2 * math.pi) - math.pi       # signed distance from a
        near = (rel >= -2 * d) & (rel <= L1 + 2 * d)
        s = ((rel[near] / h) % 1.0) - 0.5
        chi0[near] = dp + alpha[near] * (phi(s) - dp)
    # pattern of E
    eps = [small * 2.0 ** (-m) for m in range(1, n + 1)]
    cent = [(a + c) / 2 for a, c in arcs]; hp = L1
    for e in eps:
        new = 0.5 * (1 - e) * hp
        cent = [x + s * (hp - new) / 2 for x in cent for s in (-1, 1)]; hp = new
    cent = np.array(sorted(cent))
    chi = chi0.copy(); chi[E1] = 0
    idx = np.clip(np.searchsorted(cent, ang), 1, len(cent) - 1)
    near_c = np.where(np.abs(ang - cent[idx - 1]) < np.abs(ang - cent[idx]), idx - 1, idx)
    s = (ang - cent[near_c]) / hp
    chi[E1] = phi(s[E1]) * (np.abs(s[E1]) < 0.5)
    new_gap = E1 & (np.abs(s) < delta / 2)
    inJ = E1 & (np.abs(s) <= 0.5)
    Eend = inJ & ~new_gap                                          # E_{j+n+1}
    tc = conj(chi)
    # (14.17)
    # sym/h grew in the first run, for two reasons that lie in the test: the centres c_J were rounded to grid points (now 6-point Lagrange
    # interpolation), and the small eps_j were 1e-3*2^-n, not small compared with h^2 (now 1e-3*h^2). With interpolation and the larger eps_j
    # sym/h is 1.5, 3.0, 5.9 for n = 7, 8, 9. So 'sufficiently small, depending on n' in the lemma is really used.
    def at(f, x):
        y = (x % (2 * math.pi)) / dth; k0 = np.floor(y).astype(int); r = y - k0; out = 0
        for a in range(-2, 4):
            l = np.ones_like(r)
            for c in range(-2, 4):
                if c != a: l = l * (r - c) / (a - c)
            out = out + l * f[(k0 + a) % N]
        return out
    off = np.concatenate([np.linspace(0, d / 4, 60), np.linspace(0, h, 60)])
    sym = max(np.abs(at(tc, cent + o) + at(tc, cent - o)).max() for o in off)
    single = np.abs(tc[inJ]).max()
    far = dist > 3 * d
    G = np.cosh(M * (chi + 1j * tc)) / Q
    FG = (FR + 1j * FI) * G
    sig_new = np.bincount(near_c[new_gap], FG.imag[new_gap] * dth, len(cent))
    b1 = np.zeros(N); b1[new_gap] = sig_new[near_c[new_gap]] * phi(s[new_gap]) / (dp * hp)
    b2 = np.zeros(N); sig_old = []
    for a, c in gaps:
        m = (ang > a) & (ang < c); sg = FG.imag[m].sum() * dth; sig_old.append(sg)
        psi = bump(ang, (a + c) / 2, 0.4 * (c - a), 0.35 * (c - a)); psi /= psi.sum() * dth
        b2 += sg * psi
    w = b1 + b2
    Fp = FG - 1j * (w + 1j * conj(w))
    small_gap = E1 & ~inJ
    res = dict(
        sum_sigma=sig_new.sum() + sum(sig_old),
        sig_h2=np.abs(sig_new).max() / h ** 2,
        tb1=np.abs(conj(b1)).max(), tb1_q=np.abs(conj(b1)).max() / (h * (1 + math.log(math.pi / h))),
        sym_h=sym / h, single=single, far_h=np.abs(tc[far]).max() / h,
        im_end=np.abs(Fp.imag[Eend | small_gap]).max(),
        i=np.abs(Fp[Eend]).max() - rho / Q,
        far_diff=np.abs(Fp - FR - 1j * FI)[far].max(),
        near=max(np.hypot(FR, FI)[~far].max() / (2 * rho), (np.abs(Fp[~far]).max()) / (2 * rho * math.cosh(M) / Q)),
        z0=abs(ext(Fp.real, Fp.imag, z0) - F0), b2=np.abs(b2 + 1j * conj(b2)).max(), F0=abs(ext(Fp.real, Fp.imag, 0)))
    return res

for M, delta, dp in ((4.0, 0.5, 0.4), (9.0, 0.2, 0.15)):
    print(f"\nM = {M}, delta = {delta}, delta' = {dp}, Q = {math.cosh(dp*M):.3f}, cosh(M)/Q = {math.cosh(M)/math.cosh(dp*M):.1f}")
    for d in (0.02, 0.005):
        print(f"  d = {d}")
        print("   n   |sigma_new|/h^2  |b1~|      |b1~|/(h(1+log))  max|chi~|  sym/h   far/h   (i): max|F+|-rho/Q  |F+-F| far  (ii) near  |F+-F|(z0)  |H[b2]|   |Im F+| on E   F+(0)")
        for n in range(4, 10):
            if 2.0 ** -n * L1 > d: continue
            r = run(M, delta, dp, d, n, 1e-3 * (2.0 ** -n * L1) ** 2)
            print(f"  {n:2d}   {r['sig_h2']:10.3f}     {r['tb1']:.2e}   {r['tb1_q']:8.4f}       {r['single']:6.3f}   {r['sym_h']:7.3f} {r['far_h']:7.3f}   {r['i']:12.2e}     {r['far_diff']:.2e}   {r['near']:.3f}     {r['z0']:.2e}   {r['b2']:.2e}   {r['im_end']:.1e}     {r['F0']:.1e}")
