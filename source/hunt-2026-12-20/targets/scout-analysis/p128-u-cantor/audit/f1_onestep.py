#!/usr/bin/env python3
"""Own numerical test of Lemma 1 (one-step lemma) of BLIND-F-1.md, by FFT.  Not a proof.

F = E_1: two arcs of an E_0 of length L0 = 2.6, first step eps_1 = 0.35 (so there are two old gaps).
Phi = i H[b], b smooth, supported in the old gap T \\ E_0, mean value 0: adapted to F.
One step with e, kappa, Lam; n small steps with equal eps_j (tiny, or not tiny in the exact identities).
Reported:
  max |beta_l| / (h |l|) over the new gaps, separately for the gaps next to the ends of the arcs of F;
  the same quantity if the pattern is NOT continued into the old gaps (chi_0 = q outside F): it should not
  stay bounded; this tests whether the test can see the difficulty;
  max |Phi+| on F+ against rho/A, max |Phi+ - Phi| far from F, |Phi+(z0) - Phi(z0)|, Phi+(0).
"""
import numpy as np

G = 2 ** 22
th = 2 * np.pi * np.arange(G) / G
dx = 2 * np.pi / G


def conj(f):
    c = np.fft.rfft(f)
    c[0] = 0
    c *= -1j
    c[-1] = 0
    return np.fft.irfft(c, G)


def bump(x):                                   # even, 0 <= bump <= 1, support [-1/2, 1/2]
    out = np.zeros_like(x)
    m = np.abs(x) < 0.4999
    s = np.abs(x[m]) * 2
    # flat top up to s = tau, smooth decrease to 0 at s = 1
    tau = 0.75
    u = np.clip((s - tau) / (1 - tau), 0, 1)
    a = np.where(u < 1, np.exp(-1 / np.maximum(1 - u, 1e-300)), 0)
    b = np.where(u > 0, np.exp(-1 / np.maximum(u, 1e-300)), 0)
    out[m] = a / (a + b)
    return out


xx = np.linspace(-0.5, 0.5, 400001)
kappa = bump(xx).mean()


def smoothstep(u):
    u = np.clip(u, 0, 1)
    a = np.where(u > 0, np.exp(-1 / np.maximum(u, 1e-300)), 0)
    b = np.where(u < 1, np.exp(-1 / np.maximum(1 - u, 1e-300)), 0)
    return a / (a + b)


L0, e1 = 2.6, 0.35
start = 1.0
ell = (1 - e1) * L0 / 2
F = [(start, start + ell), (start + L0 - ell, start + L0)]
old = [(start + ell, start + L0 - ell), (start + L0, start + 2 * np.pi)]
# Phi
mid, wid = (old[1][0] + old[1][1]) / 2, (old[1][1] - old[1][0]) * 0.9
w = (th - mid + np.pi) % (2 * np.pi) - np.pi     # coordinate on the circle with centre mid
# not symmetric about mid, so that the integral over the old gap is not 0 for a trivial reason
b = bump(w / wid) * np.sin(2 * np.pi * w / wid) * (1 + 0.3 * w)
b2 = bump((w - 0.6) / 1.2)
b = 0.2 * (b - b.sum() / b2.sum() * b2)
print(f"integral of Im Phi over the old gap = {b.sum() * dx:.1e} (must be 0: Phi is adapted to F)")
Phi = 1j * (b + 1j * conj(b))
inF = np.zeros(G, bool)
for a0, a1 in F:
    inF |= (th >= a0) & (th <= a1)
rho = np.abs(Phi[inF]).max()
z0 = 0.4 * np.exp(2.0j)


def at(f, z):                                  # value at z of the analytic function with boundary values f
    c = np.fft.fft(f) / G
    return np.polyval(c[:400][::-1], z)


def step(e, Lam, n, eps, delta, cont=True):
    q = kappa * e
    A = np.cosh(q * Lam)
    N = 2 ** n
    h = ell / N
    chi = np.full(G, q)
    dist = np.full(G, 9.0)
    for a0, a1 in F:
        d = np.maximum(np.maximum(a0 - th, th - a1), 0)
        d = np.minimum(d, np.minimum(np.abs(th + 2 * np.pi - a1), np.abs(th - 2 * np.pi - a0)))
        dist = np.minimum(dist, d)
    eta = 1 - smoothstep((dist / delta - 1))
    new, small = [], []
    for a0, a1 in F:
        J = (th > a0 - 2 * delta) & (th < a1 + 2 * delta)
        if cont:
            u = (th[J] - a0) / h
            p = bump((u - np.floor(u) - 0.5) / e)
            chi[J] = q + eta[J] * (p - q)
        arcs = np.array([a0])
        ln = a1 - a0
        for _ in range(n):
            nl = (1 - eps) * ln / 2
            for s0 in arcs:
                small.append((s0 + nl, s0 + ln - nl))
            arcs = np.sort(np.concatenate([arcs, arcs + ln - nl]))
            ln = nl
        I = (th >= a0) & (th <= a1)
        t = th[I]
        k = np.clip(np.searchsorted(arcs, t, side='right') - 1, 0, len(arcs) - 1)
        chi[I] = bump((t - arcs[k] - ln / 2) / (e * ln))
        new += [(s0 + (1 - e) * ln / 2, s0 + (1 + e) * ln / 2) for s0 in arcs]
    H = chi + 1j * conj(chi)
    Q = np.cosh(Lam * H) / A
    Psi = Phi * Q
    im = Psi.imag
    cum = np.concatenate([[0], np.cumsum(im)]) * dx
    idx = lambda x: int(np.clip(np.ceil(x / dx), 0, G))
    integ = lambda a_, b_: cum[idx(b_)] - cum[idx(a_)]
    beta_new = np.array([integ(*g) for g in new])
    ln = new[0][1] - new[0][0]
    r = np.abs(beta_new) / (h * ln)
    NN = len(new) // 2
    ends = [0, 1, NN - 2, NN - 1, NN, NN + 1, 2 * NN - 2, 2 * NN - 1]
    beta_old = [integ(*old[0]), integ(old[1][0], 2 * np.pi) + integ(0, start)]
    corr = np.zeros(G)
    for (g0, g1), be in zip(new, beta_new):
        i0, i1 = idx(g0) - 1, idx(g1) + 1
        w = bump((th[i0:i1] - (g0 + g1) / 2) / (g1 - g0))
        corr[i0:i1] += be * w / (w.sum() * dx)
    for (g0, g1), be in zip(old, beta_old):
        c = (g0 + g1) / 2
        w = bump(((th - c + np.pi) % (2 * np.pi) - np.pi) / (g1 - g0))
        corr += be * w / (w.sum() * dx)
    V = 1j * (corr + 1j * conj(corr))
    Pp = Psi - V
    Fp = inF.copy()
    for g0, g1 in new:
        Fp[idx(g0):idx(g1)] = False
    for g0, g1 in small:
        Fp[idx(g0):idx(g1)] = False
    far = dist >= 3 * delta
    sm = np.zeros(G, bool)
    for g0, g1 in small:
        sm[idx(g0):idx(g1)] = True
    return dict(h=h, ratio=r.max(), ratio_ends=r[ends].max(), old=np.abs(beta_old).max(), corr=np.abs(V).max(),
                onF=np.abs(Pp[Fp]).max(), bound=rho / A, imF=np.abs(Pp[Fp].imag).max(),
                imsmall=np.abs(Pp[sm].imag).max() if sm.any() else 0.0,
                far=np.abs(Pp - Phi)[far].max(), z0=abs(at(Pp, z0) - at(Phi, z0)), zero=abs(at(Pp, 0)),
                Qone=np.abs(Q - 1)[far].max())


print(f"kappa = {kappa:.4f}, rho = {rho:.5f}, h/|l| fixed; 'cont' = pattern continued into the old gaps")
for e, Lam in [(0.5, 4.0), (0.2, 9.0)]:
    runs = [(True, n, 0.08) for n in (3, 5, 7, 9)] + [(False, n, 0.08) for n in (3, 5, 7, 9)]
    runs += [(True, 9, 0.04), (True, 9, 0.02), (True, 9, 0.01), (True, 8, 0.02), (True, 7, 0.02)]
    for cont, n, delta in runs:
            d = step(e, Lam, n, 1e-9, delta, cont)
            print(f"e={e} Lam={Lam} cont={cont!s:5} delta={delta} N=2^{n}: |beta|/(h|l|) all {d['ratio']:8.3f} ends {d['ratio_ends']:8.3f}; "
                  f"old {d['old']:.1e}; corr {d['corr']:.1e}; |Phi+| on F+ {d['onF']:.5f} (rho/A {d['bound']:.5f}); "
                  f"far {d['far']:.1e}; |Q-1| far {d['Qone']:.1e}; z0 {d['z0']:.1e}; Phi+(0) {d['zero']:.0e}")
print("exact identities with small gaps that are not tiny (eps = 0.1, n = 4):")
d = step(0.4, 5.0, 4, 0.1, 0.08)
print(f"  Im Phi+ on F+ {d['imF']:.1e}, on the small gaps {d['imsmall']:.1e}, Phi+(0) {d['zero']:.1e}")
