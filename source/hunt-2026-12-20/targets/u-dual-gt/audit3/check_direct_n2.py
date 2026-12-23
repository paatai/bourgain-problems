# Auditor's direct one-variable test of Lemma 5, (6.6), Step 1, Step 2 of CONSTRUCTOR-3.md for n = 2 (NOT a proof).
# Everything is computed from the list of (frequency, coefficient) pairs of the polynomials f_j on T, in exact integer frequencies;
# partial sums are literal cumulative sums over the ordered list of frequencies, not the formulas of the text.
# Evaluation points t = i/2^61, so that e(nu t) is computed from (nu*i mod 2^61) without loss.
import numpy as np, itertools, sys
rng = np.random.default_rng(5)
MOD = 1 << 61
def e_int(nu, i):                     # e(nu * i / 2^61), nu python ints / int64 array (|nu| < 2^62), i python int
    # use python big ints through object arrays only once per point: split nu*i mod 2^61 via 128 bit arithmetic in two halves
    nu = nu.astype(object); return np.exp(2j*np.pi*np.array([((int(v)*i) % MOD) for v in nu], dtype=float)/MOD)
def e_fast(nu, i):                    # same, vectorised: nu < 2^62 in absolute value; i < 2^61; split i in 3 limbs of 21 bits
    nu = nu % MOD; out = np.zeros(nu.shape)                                   # uses (a*b mod 1) with a, b small enough for float128
    nu_hi, nu_lo = nu >> 31, nu & ((1 << 31)-1)
    r = 0
    for shift, part in ((31, nu_hi), (0, nu_lo)):
        j = (i << shift) % MOD; jh, jl = j >> 31, j & ((1 << 31)-1)
        # part*(jh*2^31+jl) mod 2^61 ; part < 2^31, jh < 2^30, jl < 2^31
        a = (part*jh) % (1 << 30); r = (r + ((a << 31) + part*jl) % MOD) % MOD
    return np.exp(2j*np.pi*r.astype(float)/MOD)
nu = rng.integers(-(1 << 60), 1 << 60, 200); i0 = int(rng.integers(0, MOD))
assert np.abs(e_int(nu, i0)-e_fast(nu, i0)).max() < 1e-9

def smooth(x):
    x = np.clip(x, 0, 1); g = lambda t: np.where(t > 0, np.exp(-1/np.maximum(t, 1e-300)), 0.0)
    return g(x)/(g(x)+g(1-x))
def a(y, e0=0.005, e1=0.1): return smooth((y-e0)/(e1-e0))*smooth((1-e0-y)/(e1-e0))
y = np.arange(1 << 16)/(1 << 16); a2 = (a(y)**2).mean()
n = 2; Bl = [(1, 1), (1, -1)]; B = 2; cs = [(-1, 1), (1, 1)]            # <c,beta> = 0, all coordinates nonzero
assert all(sum(x*z for x, z in zip(c, b)) == 0 for c, b in zip(cs, Bl))
print(f"window: int a^2 = {a2:.4f} > 2^(-1/2) = {2**-.5:.4f}")
assert a2 > 2**-.5

def tilde(s, N, R):                   # Fourier coefficients of h_s * F_R for |k| < R
    M = 1 << 16; assert M > 8*abs(s)*N
    c = np.fft.fft(a(y)*np.exp(1j*np.pi*((s*N*y*y) % 2.0)))/M; k = np.arange(-R+1, R)
    return c[k % M]*(1-np.abs(k)/R)

def Phi(j, N, R):
    W = 2*n*R; w = [W**(B-1-i) for i in range(B)]; S = n*R*W**B; m = [S*3**i for i in range(n)]
    g = [tilde(cs[i][j], N, R) for i in range(B)]; k = np.arange(-R+1, R)
    fr = (m[j] + np.add.outer(k*w[0], k*w[1])).ravel(); co = np.multiply.outer(g[0], g[1]).ravel()
    assert (np.diff(fr) > 0).all()                # increasing in the lexicographic order, so injective
    return fr, co, S, m

def dirichlet(L):
    M = 1 << 14; t = np.arange(M)/M; D = np.ones(M)
    for k in range(1, L+1): D += 2*np.cos(2*np.pi*k*t)
    X = np.abs(D).mean(); sg = np.fft.fft(np.sign(D)).real/M; k = np.arange(-2*L+1, 2*L)
    V = np.where(np.abs(k) <= L, 1.0, 2-np.abs(k)/L)
    chi = V*sg[k % M]/3
    ev = np.real(np.exp(2j*np.pi*np.multiply.outer(t, k)) @ chi)
    ps = np.abs(np.cumsum(np.exp(2j*np.pi*np.multiply.outer(t[::16], k))*chi, 1)).max()
    return X, k, chi, np.abs(ev).max(), (ev*D/X).mean(), ps

def run(N, R, L, npts, nptsf):
    # L is prescribed: Step 1 only needs X_L <= 1/max|Phi^|, which is asserted below (the text takes the largest such L)
    X, kc, chi, supchi, chiH, pschi = dirichlet(L)
    M = 4*L; Ph = [Phi(j, N, R) for j in range(n)]; S, m = Ph[0][2], Ph[0][3]
    q = M*(Ph[1][0].max())+2*L+5
    print(f"N={N} R={R} S={S} m_2={m[1]} L={L} X_L={X:.3f} M={M} q={q} deg f_2 = {q+M*Ph[1][0].max()+2*L-1}; sup|chi|={supchi:.3f}, int chi H={chiH:.6f}, sup|P chi|={pschi:.3f} <= 5X={5*X:.2f}")
    assert q+M*Ph[1][0].max()+2*L < 1 << 61
    for j in range(n):
        fr, co = Ph[j][0], Ph[j][1]
        l2 = (np.abs(co)**2).sum(); mc = np.abs(co).max()
        # sup of the partial sums of Phi_j and of f_j over ALL cut-offs, at random points and at points with structure
        best = 0; bestf = 0; sup = 0; supf = 0
        assert X <= 1/mc and 5*X*mc <= 5
        assert (np.diff(fr)*M).min() > kc[-1]-kc[0] and q+M*fr.min()+kc[0] >= 0      # blocks disjoint and increasing; f_j analytic
        W = 2*n*R
        for p in range(npts):
            i = int(rng.integers(0, MOD))
            if p % 3 == 1: i = (int(rng.integers(0, MOD >> 12)) - (MOD >> 13)) % MOD          # close to 0
            if p % 3 == 2: i = (MOD*int(rng.integers(0, M))//M + int(rng.integers(0, MOD >> 9))) % MOD
            E = e_fast(fr, i); cs1 = np.cumsum(E*co); best = max(best, np.abs(cs1).max()); sup = max(sup, abs(cs1[-1]))
            if p >= nptsf: continue
            cur = 0; ek = e_fast(kc, i)*chi; eM = e_fast(M*fr % MOD, i)*co                       # e(q t) has modulus 1
            for u in range(0, len(fr), 1 << 17):                                                 # literal cumulative sums, in chunks
                cf = cur + np.cumsum(np.multiply.outer(eM[u:u+(1 << 17)], ek).ravel()); cur = cf[-1]; bestf = max(bestf, np.abs(cf).max())
            supf = max(supf, abs(cur))
        print(f"   j={j+1}: int|Phi|^2={l2:.4f} (>1/2)  max coeff*N^(B/2)={mc*N**(B/2):.3f}  A-norm/N^(B/2)={np.abs(co).sum()/N**(B/2):.3f}  "
              f"sup|Phi|={sup:.3f} (<=1)  sup partial sums of Phi={best:.3f} (<=31)  of f_j={bestf:.3f} (<=36), sup|f_j|={supf:.3f}", flush=True)
        assert sup <= 1+1e-6 and best <= 31 and bestf <= 36 and l2 > .5
    # Lemma 5 (iii), (iv): products
    def conv(b):                       # A-norm and mean of Phi^b via the two-variable polynomials (box < 2R, no overlap by |k_i| < nR)
        G = []
        for i in range(B):
            g = np.array([1.0+0j])
            for j in range(n):
                c = tilde(cs[i][j], N, R)
                if b[j] == 1: g = np.convolve(g, c)
                if b[j] == -1: g = np.convolve(g, np.conj(c[::-1]))
            G.append(np.abs(g).sum())
        return G
    for b in ((1, 1), (1, -1)):
        G = conv(b); print(f"   b={b}: A-norms of the two factors {G[0]:.3f}, {G[1]:.3f} (N^(1/2) = {N**.5:.2f}); ||Phi^b||_A <= {G[0]*G[1]:.3f} = {G[0]*G[1]/N**((B-1)/2):.3f} N^(1/2);  /X_L = {G[0]*G[1]/X:.3f}")
    # spectra: 0 is not a frequency of Phi^b, b != 0, nor of Phi_j^2
    lo = [Ph[j][0].min() for j in range(n)]; hi = [Ph[j][0].max() for j in range(n)]
    for b in itertools.product((-1, 0, 1), repeat=n):
        if not any(b): continue
        mn = sum(lo[j] if b[j] == 1 else -hi[j] if b[j] == -1 else 0 for j in range(n)); mxx = sum(hi[j] if b[j] == 1 else -lo[j] if b[j] == -1 else 0 for j in range(n))
        assert mn > 0 or mxx < 0, b
    assert all(2*l > 0 for l in lo); print("   0 is outside the frequency range of every Phi^b, b != 0, and of Phi_j^2")
    return Ph, L, X, kc, chi, M, q

for par in ((16, 200, 5, 120, 60), (64, 500, 8, 45, 12), (196, 1000, 12, 18, 3)): run(*par)
