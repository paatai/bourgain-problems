"""Independent tests for BLIND-GH-2.md (Sections 4-6).
(1) (g1)-(g3) on random points.
(2) Lemma 1: for random B (1-3 arcs), m, eta: LP for sup |F(0)| over polynomials of degree N with |F|<=1 on B, |F|<=m and |Im F|<=eta*m off B
    (grid on the circle, modulus by polygons from outside); ratio LP/bound must not exceed 1 (up to the grid error).
(3) omega and (5.4) for explicit levels, exact Poisson integrals of arcs, worst admissible Im Phi (|Im Phi|<=1, mean 0 on every gap and on every arc J)."""
import numpy as np, time
from scipy.optimize import linprog
rng = np.random.default_rng(7); t00 = time.time()
z = (rng.standard_normal(10**6)+1j*rng.standard_normal(10**6))*np.exp(rng.uniform(-6, 6, 10**6))
def g(z): w = np.sqrt(z-1)*np.sqrt(z+1); return np.abs(np.log(np.abs(z+w)))
G = g(z); print('g1 max |z|/cosh g:', (np.abs(z)/np.cosh(G)).max(), ' g2 max g-log((1+sqrt2)max(|z|,1)):', (G-np.log((1+2**.5)*np.maximum(np.abs(z), 1))).max())
u = z/np.abs(z)*rng.random(10**6)**.5; u[:300000] = (np.abs(u[:300000])**.01)*np.exp(1j*rng.exponential(1e-3, 300000)); print('g3 max g/|Im|^.5 on the disc:', (g(u)/np.abs(u.imag)**.5).max())
def lp(arcs, m, eta, N=60, M=720, K=12):
    th = 2*np.pi*(np.arange(M)+.5)/M; inB = np.zeros(M, bool)
    for a, b in arcs: inB |= ((th-a) % (2*np.pi)) < (b-a)
    k = np.arange(N+1); C = np.cos(np.outer(th, k)); S = np.sin(np.outer(th, k))
    Re = np.hstack([C, -S]); Im = np.hstack([S, C]); A, b = [], []
    for l in range(K):
        ph = 2*np.pi*l/K; A.append(np.cos(ph)*Re+np.sin(ph)*Im); b.append(np.where(inB, 1, m))
    for sg in (1, -1): A.append(sg*Im[~inB]); b.append(np.full((~inB).sum(), eta*m))
    best = 0
    for ph in (0, np.pi/4, np.pi/2):       # direction of F(0)
        c = np.zeros(2*N+2); c[0] = -np.cos(ph); c[N+1] = -np.sin(ph)
        r = linprog(c, A_ub=np.vstack(A), b_ub=np.concatenate(b), bounds=(None, None), method='highs'); best = max(best, -r.fun)
    return best, inB.mean()
print('Lemma 1 by LP (N=60): omega, m, eta, LP value, bound, ratio, value without reality m^(1-omega)')
worst = 0
for case in range(14):
    na = rng.integers(1, 4); start = np.sort(rng.uniform(0, 2*np.pi, na)); arcs = [(s, s+rng.uniform(.15, 1.2)) for s in start]
    m = float(np.exp(-rng.uniform(.7, 6))); eta = float(rng.choice([0, 0, .01, .1, .5]))
    v, om = lp(arcs, m, eta); bd = m*np.cosh(eta**.5+om*np.log((1+2**.5)/m)); worst = max(worst, v/bd)
    print(f'  {om:.3f} {m:.4f} {eta:4.2f}  {v:.5f}  {bd:.5f}  {v/bd:.3f}  {m**(1-om):.5f}', flush=True)
    if time.time()-t00 > 600: break
print('largest ratio:', worst, ' time', round(time.time()-t00))
# (3)
def pint(a, b, t0, r):                                  # integral of P_r(t-t0) over [a,b] (|.|<pi)
    F = lambda x: np.arctan((1+r)/(1-r)*np.tan(x/2))/np.pi
    return F(b-t0)-F(a-t0)
def children(cent, L, eps): d = L*(1+eps)/4; return np.concatenate([cent-d, cent+d]), L*(1-eps)/2
def level(name, lprev, eps_small, e, qnext):
    n = len(eps_small)+1; sig = sum(eps_small); s = 2.**(1-n)+sig; q = s**.25; c = np.zeros(1); L = lprev; gaps = []
    for x in eps_small: gaps.append((c.copy(), x*L)); c, L = children(c, L, x)
    cJ, lJ = c, L; cK, lK = children(cJ, lJ, e)
    him = q*q*lprev; hi = qnext**2*lK; r = (1-him)/(1-hi); out = []
    for t0 in (0., .13*lprev, -.31*lprev, (.5-q)*lprev, -(.5-q)*lprev):
        g0 = lK*(.5-qnext); om = 1-pint(cK-g0, cK+g0, t0, r).sum()        # good points of other arcs are counted as bad
        P = lambda x: (1-(1-him)**2)/(him**2+4*(1-him)*np.sin((x-t0)/2)**2)/(2*np.pi)
        im = 1-pint(-lprev/2, lprev/2, t0, 1-him)
        for ce, le in gaps+[(cJ, lJ)]: x = ce[:, None]+le*(np.arange(40)+.5)/40; p = P(x); im += (np.abs(p-np.median(p, axis=1)[:, None]).mean(1)*le).sum()
        out.append((om, im))
    o = np.array(out); print(f'  {name:34s} n={n} q_i={q:.4f} e={e:.3f}: omega max {o[:,0].max():.4f} <= {e+2*qnext+5*q:.4f};  |Im Phi| max {o[:,1].max():.4f} <= {4*q:.4f}')
print('omega and (5.4):')
level('Theorem 2, steps 17-32', 2*np.pi*.3*2**-16, [2.**-j for j in range(17, 32)], 1/5, (3*2.**-32)**.25)
level('Theorem 2, beta=.5', 2*np.pi*.3*2**-16, [2.**-j for j in range(17, 32)], .5/5, (3*2.**-32)**.25)
level('long arcs, n=12', 2.0, [1e-4]*11, .3, .01)
level('n=14, early step 0.002', 3.0, [.002]+[1e-7]*12, .5, .02)
level('n=16, late steps 1e-4', .5, [1e-9]*10+[1e-4]*5, .05, .05)
print('time', round(time.time()-t00))
