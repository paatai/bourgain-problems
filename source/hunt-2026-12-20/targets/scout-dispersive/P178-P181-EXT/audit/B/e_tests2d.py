"""N = 2, unit disc: attempts to break Theorem 1 (uniformity in g and eps), Theorem B, Lemma 8 by data with large H^{1/2} norm.
Every quantity is divided by 1+||g||^2, ||g||^2 = int|grad w|^2; Lemma 8: E(u;B_{7/8})/k^2, k = log(1/eps)."""
import numpy as np, time, sys
from gl2d import Disc
T0 = time.time()
def step(th, c, dl):        # rises by 2 pi over width dl around c (smooth)
    x = np.clip(((th-c+np.pi) % (2*np.pi)-np.pi)/dl+0.5, 0, 1); return 2*np.pi*(x*x*(3-2*x))
def data(th, L, eps, rng):
    F = []
    for d in (1, 2, 4, 8, 16, 32, 64): F.append((f"exp(i {d} th)", np.exp(1j*d*th)))
    for dl in (1.0, 0.5, 0.25, 0.12, 0.06): F.append((f"step 2pi width {dl}", np.exp(1j*step(th, np.pi, dl))))
    for dl, l in ((0.5, 1.0), (0.25, 0.5), (0.12, 0.25), (0.12, 1.5), (0.06, 0.2)): F.append((f"steps +-2pi width {dl} dist {l}", np.exp(1j*(step(th, np.pi-l/2, dl)-step(th, np.pi+l/2, dl)))))
    m = np.arange(1, int(1/eps)+1)
    for A in (1, 3, 10, 30):
        om = 2*np.pi*rng.random(len(m)); ph = A*np.sum(np.cos(m[:, None]*th[None, :]+om[:, None])/m[:, None], axis=0); F.append((f"random phase A={A}, modes k^-1", np.exp(1j*ph)))
    for A, n in ((1.5, 8), (3, 8), (6, 8), (3, 24), (2.4, 48), (6, 48)): F.append((f"exp(i {A} cos {n} th)", np.exp(1j*A*np.cos(n*th))))
    for s in (0.3, 0.1, 0.05):
        z = np.fft.fft(rng.normal(size=L)+1j*rng.normal(size=L)); k = np.fft.fftfreq(L, 1.0/L); z = np.fft.ifft(z*np.exp(-(k*s)**2/2)); F.append((f"direction of a complex Gaussian field, corr. length {s}", z/np.abs(z)))
    return F
keys = ['V', 'M', 'J', 'z0.25', 'z0.5', 'z1', 'p2.5', 'p4', 'B']
mx = {k: (0, '') for k in keys}; mE = (0, '')
for eps in (0.05, 0.025):
    D = Disc(eps); rng = np.random.default_rng(5); k = np.log(1/eps)
    print(f"--- eps = {eps}, grid {D.M} x {D.L}.  columns: |g|^2, E/k, then V M J z^.25 z^.5 z^1 p2.5 p4 B each divided by (1+|g|^2), then E(B_7/8)/k^2")
    for name, g in data(D.th, D.L, eps, rng):
        if time.time()-T0 > 1100: print("time limit"); break
        u, E, it, res = D.best(g, 2, tol=1e-4); q = D.quantities(u, g); R = 1+q['n2']
        print(f"{name:55s} {q['n2']:8.2f} {q['E']/k:8.2f} | "+" ".join(f"{q[x]/R:6.3f}" for x in keys)+f" | {q['E78']/k**2:6.3f}  it {it}", flush=True)
        for x in keys:
            if q[x]/R > mx[x][0]: mx[x] = (q[x]/R, name+f", eps={eps}")
        if q['E78']/k**2 > mE[0]: mE = (q['E78']/k**2, name+f", eps={eps}")
print("maxima:"); [print(f"  {x}: {mx[x][0]:.3f}  at {mx[x][1]}") for x in keys]; print("  E(B_7/8)/k^2:", mE); print("time", round(time.time()-T0))
