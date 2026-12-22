# Auditor's own numerical test of Lemma 3 of CONSTRUCTOR-3.md (NOT a proof).  Written independently of scripts/check_chirp.py.
#  (0) the constant in van der Corput's lemma for quadratic phases: sup |int_a^b e(l t^2/2 + ct) dt| * |l|^{1/2} against 8/sqrt(2 pi)
#  (1) the principal value formula for P_{<=K} h (used in the proof of (iii)), including the sign, on random trigonometric polynomials
#  (2) |h_s^(k)| N^{1/2} against 7;  sup_K sup_y |P_{<=K} h_s(y)| against 15, for smooth and for steep monotone windows
#  (3) the three pieces of the estimate of I (|t| <= delta, delta <= |t| <= 1/2) against 3.8 + pi + 2 delta ||a'||, 9.6, 9.6
import numpy as np
from scipy.special import fresnel, sici
rng = np.random.default_rng(3)

# (0)
u = np.linspace(-12, 12, 48001); S, C = fresnel(u); Z = C + 1j * S          # int_0^u e^{i pi s^2/2} ds
P = Z[::20]
dmax = np.abs(P[:, None] - P[None, :]).max()                                  # diameter of the Cornu spiral
print(f"(0) sup |int e(psi)| |lambda|^(1/2) = {dmax/np.sqrt(2):.4f}  <=  8/sqrt(2 pi) = {8/np.sqrt(2*np.pi):.4f}")
print(f"    2 Si(pi) = {2*sici(np.pi)[0]:.5f} < 3.8;  16/sqrt(2 pi) = {16/np.sqrt(2*np.pi):.4f} < 7;  24/sqrt(2 pi) = {24/np.sqrt(2*np.pi):.4f} < 9.6")
tot = 3.8 + np.pi + 2 + 2 * 24 / np.sqrt(2 * np.pi)
print(f"    |I| <= {tot:.4f} <= 28.2;   1 + 1/pi + 3|I|/(2 pi) <= {1 + 1/np.pi + 3*28.2/(2*np.pi):.4f} < 15")

# (1) p.v. formula: P_{<=K}h(y) = h(y)/2 + h^(K)e(Ky)/2 - (i/2) p.v. int_{-1/2}^{1/2} h(y-t) e(Kt) cot(pi t) dt
def pv(fun, n=4000):            # midpoint rule symmetric about 0 is exact for trigonometric polynomials times cot, up to aliasing
    t = (np.arange(n) + 0.5) / n - 0.5
    return (fun(t) / np.tan(np.pi * t)).mean()
worst = 0
for _ in range(50):
    D = 12; c = rng.normal(size=2*D+1) + 1j * rng.normal(size=2*D+1); ks = np.arange(-D, D+1)
    h = lambda y: (c[None, :] * np.exp(2j*np.pi*np.multiply.outer(np.atleast_1d(y), ks))).sum(1)
    K = int(rng.integers(-15, 16)); y = rng.random()
    lhs = sum(c[i] * np.exp(2j*np.pi*ks[i]*y) for i in range(2*D+1) if ks[i] <= K)
    hk = c[K + D] if abs(K) <= D else 0
    rhs = 0.5*h(y)[0] + 0.5*hk*np.exp(2j*np.pi*K*y) - 0.5j*pv(lambda t: h(y - t)*np.exp(2j*np.pi*K*t))
    worst = max(worst, abs(lhs - rhs))
print(f"(1) p.v. formula: largest error on 50 random cases {worst:.2e}")

# windows
def smooth(x):
    x = np.clip(x, 0, 1); g = lambda t: np.where(t > 0, np.exp(-1/np.maximum(t, 1e-300)), 0.0)
    return g(x)/(g(x)+g(1-x))
def window(y, e0, e1): return smooth((y-e0)/(e1-e0)) * smooth((1-e0-y)/(e1-e0))       # 0 for y <= e0, 1 for e1 <= y <= 1-e1

def coeffs(a_of, s, N, m=1):
    M = 1 << int(np.ceil(np.log2(max(8192, 24*abs(s)*N))))
    y = np.arange(M)/M; a = a_of(y)
    return np.fft.fft(a**m*np.exp(1j*np.pi*((s*N*y*y) % 2.0)))/M, M

def sup_partial(c, M, T, s, N):
    """sup over all K (blockwise) and y in a set T of grid points j/M of |P_{<=K}h(y)|; frequencies are ordered from -M/2"""
    ks = np.arange(-M//2, M//2); cc = c[ks % M]
    keep = np.nonzero(np.abs(cc) > 1e-13)[0]; lo, hi = keep[0], keep[-1]+1
    ks, cc = ks[lo:hi], cc[lo:hi]; best = 0; cur = np.zeros(len(T), complex)
    for i in range(0, len(ks), 512):
        k = ks[i:i+512]; E = np.exp(2j*np.pi*((np.multiply.outer(k, T)) % M)/M)*cc[i:i+512, None]
        cs = np.cumsum(E, 0) + cur; best = max(best, np.abs(cs).max()); cur = cs[-1]
    return best

print("(2) window, N, s: max|h^| N^(1/2) (bound 7), sup of partial sums (bound 15)")
rows = []
for e0, e1 in ((0.01, 0.25), (0.01, 0.06), (0.002, 0.02)):
    yy = np.linspace(0, 1, 400001); da = np.abs(np.gradient(window(yy, e0, e1), yy)).max()
    for N in (196, 1000, 5000, 20000):
        for s in (1, -1, 2, -3):
            if abs(s)*N > 20000: continue
            c, M = coeffs(lambda y: window(y, e0, e1), s, N)
            T = np.unique(np.concatenate([rng.integers(0, M, 300), (np.linspace(0, 0.08, 60)*M).astype(int), (np.linspace(0.92, 1, 60)*M).astype(int) % M]))
            sp = sup_partial(c, M, T, s, N)
            rows.append((sp, np.abs(c).max()*N**.5))
            ok = "" if N >= 4 + da**2 else "   [hypothesis N >= 4+||a'||^2 violated]"
            print(f"    e0={e0} e1={e1} ||a'||={da:6.1f} N={N:6d} s={s:2d}: {np.abs(c).max()*N**.5:.3f}   {sp:.3f}{ok}", flush=True)
print("    largest values:", max(r[1] for r in rows), max(r[0] for r in rows))

# without a window (a = 1 on [0,1)): log growth expected, the window matters
print("    no window: ", end="")
for N in (196, 784, 3136, 12544):       # s = 1, N even: h(y) = e(N y^2/2) on [0,1) is continuous on T, but its frequency jumps from N to 0
    y_M = 1 << 19
    y = np.arange(y_M)/y_M; c = np.fft.fft(np.exp(1j*np.pi*((N*y*y) % 2.0)))/y_M
    ks = np.arange(-6*N, 6*N); T = np.concatenate([np.arange(-40, 41), rng.integers(0, y_M, 100)]) % y_M
    E = np.exp(2j*np.pi*((np.multiply.outer(ks, T)) % y_M)/y_M)*c[ks % y_M][:, None]
    print(f"N={N}: {np.abs(np.cumsum(E, 0)).max():.3f}", end="  ", flush=True)
print()

# (3) pieces of I, sampled
def pieces(a, lam, K, y, j, n=200001):
    d = abs(lam)**-0.5
    g = lambda t: a(y-j-t)*((y-j-t > 0) & (y-j-t < 1))
    f = lambda t: g(t)*np.exp(2j*np.pi*(((lam*(y-j-t)**2/2) % 1.0) + ((K*t) % 1.0)))
    t = np.linspace(0, d, n)[1:]; h = t[1]-t[0]
    near = np.sum((f(t)-f(-t))/t)*h
    t = np.linspace(d, 0.5, n); h = t[1]-t[0]; w = np.ones(n); w[0] = w[-1] = .5
    return abs(near), abs(np.sum(w*f(t)/t)*h), abs(np.sum(w*f(-t)/t)*h)
mx = np.zeros(3)
for _ in range(400):
    e0, e1 = [(0.01, 0.25), (0.01, 0.06)][rng.integers(2)]
    N = int(rng.choice([700, 2000, 8000])); s = int(rng.choice([1, -1, 2, -2])); lam = s*N
    y = rng.random() if rng.random() < .5 else rng.choice([rng.random()*.1, 1-rng.random()*.1])
    j = int(rng.integers(-1, 2)); K = int(rng.integers(-1.2*abs(lam), 1.2*abs(lam))) if rng.random() < .3 else int(lam*(y-j) + rng.normal()*3*abs(lam)**.5)
    mx = np.maximum(mx, pieces(lambda x: window(x, e0, e1), lam, K, y, j, 20001))
print(f"(3) largest sampled values: |t|<=delta {mx[0]:.3f} (bound 3.8+pi+2 = {3.8+np.pi+2:.3f}); delta<=t<=1/2 {mx[1]:.3f} (9.6); -1/2<=t<=-delta {mx[2]:.3f} (9.6)")
