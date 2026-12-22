"""
Stress test for (A), (B) of PCP-PARTIAL-2.md (Lemma H, Section 2.4).
F = R^D with ||x|| = max(|x|_inf, |<x,g>|), g = (1,..,1,-1,..,-1): (e_l) is an Auerbach basis with basis constant D/2.
N = l_1-, l_2-, l_inf-sum and the Garling norm sup_{l_1<..<l_k} sum_r r^{-1/2} ||b_{l_r}|| (1-spreading, 1-unconditional, NOT symmetric).
C = 1 here (i_l isometric).  We maximise |||P a||| / |||a||| by subgradient ascent, over a and over the partial sums P.
Negative control: the same without the Hilbertian part (then (B) must fail when D grows).
Also a separate look at the pieces: ||a'_0||, N(b'), H(b') against the bounds in the text.
"""
import numpy as np, sys, time
rng = np.random.default_rng(12345)

class Sp:
    def __init__(s, D, h, kind, hil=True):
        s.D, s.h, s.kind, s.hil = D, h, kind, hil
        s.n = 2 ** h
        s.lev = np.concatenate([np.full(2 ** j, j) for j in range(h)])
        s.g = np.r_[np.ones(D // 2), -np.ones(D - D // 2)]
        s.w = np.arange(1, s.n) ** -0.5
    # fast Haar transform (orthonormal, in L2[0,1)) : values a (n x D) -> a0, b (m x D) in the order level / left-right
    def coef(s, a):
        cur = a; out = []
        for j in range(s.h - 1, -1, -1):
            L, R = cur[0::2], cur[1::2]
            out.append(2 ** (j / 2) * (L - R) / 2 * 2.0 ** (-j))   # int a h_I = 2^{j/2}*(mean_L-mean_R)/2*|I|
            cur = (L + R) / 2
        return cur[0], np.concatenate(out[::-1])
    def val(s, a0, b):
        cur = a0[None, :]; p = 0
        for j in range(s.h):
            bj = b[p:p + 2 ** j]; p += 2 ** j
            new = np.empty((2 ** (j + 1), s.D))
            new[0::2] = cur + 2 ** (j / 2) * bj; new[1::2] = cur - 2 ** (j / 2) * bj
            cur = new
        return cur
    def nF(s, x):      # norms of the rows, and norming functionals
        i = np.argmax(np.abs(x), axis=1); r = np.arange(len(x))
        m1 = np.abs(x[r, i]); q = x @ s.g; m2 = np.abs(q)
        f = np.zeros_like(x); f[r, i] = np.sign(x[r, i])
        big = m2 > m1; f[big] = np.sign(q[big])[:, None] * s.g
        return np.maximum(m1, m2), f
    def N(s, b):
        u, f = s.nF(b)
        if s.kind == 'l1': return u.sum(), f
        if s.kind == 'linf':
            i = np.argmax(u); g = np.zeros_like(b); g[i] = f[i]; return u[i], g
        if s.kind == 'l2':
            t = np.sqrt((u ** 2).sum()); return t, f * (u / max(t, 1e-300))[:, None]
        if s.kind == 'garling':
            m = len(u); best = np.zeros(m + 1); choice = np.zeros((m + 1, m), bool)   # DP: best[k] = max with k chosen among the first i
            best[1:] = -np.inf
            for i in range(m):
                cand = best[:-1] + s.w[:m] * u[i]
                up = cand > best[1:]
                choice[1:, i] = up
                best[1:] = np.where(up, cand, best[1:])
            k = int(np.argmax(best)); val = best[k]; g = np.zeros_like(b)
            for i in range(m - 1, -1, -1):
                if k > 0 and choice[k, i]:
                    g[i] = s.w[k - 1] * f[i]; k -= 1
            return val, g
    def H(s, b):
        w = 2.0 ** (s.lev / 2)[:, None]
        t = np.sqrt((w * b * b).sum()); return t, w * b / max(t, 1e-300)
    def norm(s, a, parts=False):
        a0, b = s.coef(a)
        u, f0 = s.nF(a0[None]); n1, f1 = s.N(b); n2, f2 = s.H(b)
        c = s.D ** -0.5 if s.hil else 0.0
        if parts: return u[0], n1, n2 * s.D ** -0.5
        # gradient as a function on the atoms: <F, a> = f0(a0) + sum f_I(b_I),  b_I = int a h_I -> gradient (1/n) * val(f0, fI)
        return u[0] + n1 + c * n2, s.val(f0[0], f1 + c * f2) / s.n
    def P(s, a, u, l0):  # partial sum: atoms < u complete, l0 coordinates of atom u
        c = np.zeros_like(a); c[:u] = a[:u]; c[u, :l0] = a[u, :l0]; return c

def ascend(sp, a, u, l0, it, lr=0.3):
    best = 0
    a = a / sp.norm(a)[0]
    for k in range(it):
        nu, gu = sp.norm(a); nv, gv = sp.norm(sp.P(a, u, l0))
        r = nv / nu; best = max(best, r)
        g = sp.P(gv, u, l0) / max(nv, 1e-300) - gu / nu
        # precondition: scale the step in the Haar coordinates
        g0, gb = sp.coef(g * sp.n)
        d = sp.val(g0, gb)
        a = a + lr / np.sqrt(k + 1) * d / max(np.sqrt((g0 ** 2).sum() + (gb ** 2).sum()), 1e-300) * np.sqrt((a ** 2).mean() * sp.D)
        a = a / sp.norm(a)[0]
    return best

def starts(sp, u):
    n, D = sp.n, sp.D
    yield rng.normal(size=(n, D))
    a = np.zeros((n, D)); a[u] = 1; yield a                       # one interval, the bad vector (1,...,1)
    a = np.zeros((n, D)); a[u] = 1; yield a + 1e-3 * rng.normal(size=(n, D))
    a0 = rng.normal(size=D); b = rng.normal(size=(n - 1, D)) * 2.0 ** (-sp.lev)[:, None]; yield sp.val(a0, b)
    b = np.zeros((n - 1, D))                                      # coefficients only on the chain of u
    p = 0
    for j in range(sp.h):
        b[p + (u >> (sp.h - j))] = 2 ** (-j / 2) * rng.normal(); p += 2 ** j
    yield sp.val(np.zeros(D), b)
    yield np.ones((n, D)) + 1e-3 * rng.normal(size=(n, D))

T0 = time.time()
def run(D, h, kind, hil, it, nu):
    sp = Sp(D, h, kind, hil); n = sp.n
    # self tests of transform and gradient
    a = rng.normal(size=(n, D)); a0, b = sp.coef(a); assert np.allclose(sp.val(a0, b), a)
    v, g = sp.norm(a); assert abs((g * a).sum() - v) < 1e-9 * v     # Euler identity
    best = 0; us = list(dict.fromkeys([n // 2, n // 2 - 1, n // 3, 2 * n // 3, 1, n - 1] + list(rng.integers(0, n, size=nu))))
    for u in us:
        for a in starts(sp, u):
            for l0 in (D // 2, 0):
                if l0 == 0 and u == 0: continue
                best = max(best, ascend(sp, a, u, l0, it))
    ex = np.zeros((n, D)); ex[n // 2] = 1
    e = sp.norm(sp.P(ex, n // 2, D // 2))[0] / sp.norm(ex)[0]
    print(f"D={D} h={h} 2^(h/4)={2**(h/4):.2f} N={kind:8s} Hilbert part={hil!s:5s} max ratio found {best:7.3f}   ratio at 1_J(1,..,1): {e:6.3f}   [{time.time()-T0:.0f}s]")
    sys.stdout.flush()

for kind in ('l1', 'l2', 'linf'):
    run(4, 8, kind, True, 60, 4)
    run(8, 12, kind, True, 12, 0)
    run(4, 8, kind, False, 60, 4)
    run(8, 12, kind, False, 12, 0)
run(4, 8, 'garling', True, 12, 0)
# larger D: only the vector 1_J(1,...,1) and only the chain matters; closed form
print("\nclosed form for a = 1_J (1,...,1), N = l_1-sum, partial sum = first half of the coordinates (||v|| = D/2, ||a(J)|| = 1):")
for D in (16, 256, 4096):
    for h in (4, int(np.ceil(4 * np.log2(D)))):
        S1 = sum(2 ** (j / 2 - h) for j in range(h)); S2 = sum(2 ** (j / 2) * 2.0 ** (j - 2 * h) for j in range(h)) ** .5
        num = (2.0 ** -h + S1) * D / 2 + D ** -.5 * S2 * (D / 2) ** .5
        den = 2.0 ** -h + S1 + D ** -.5 * S2 * D ** .5
        print(f"  D={D:5d} h={h:3d}: with Hilbert part {num/den:9.3f};  without {D/2:9.1f}")
