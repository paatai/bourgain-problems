<!-- Independent blind verification of P372 Theorem 5 (cloud worker bc-1d6fc657, 22 December 2026). The worker saw only the construction and the claims. Text as delivered. -->

# Blind verification: Rademacher-Sidon versus the two-fold tensor

Statement saved at 2026-12-22 04:53:22 UTC, before any other work.

## Statement (verbatim)

```text
STATEMENT.
Definitions. For a probability space (T, m) and a finite real family (psi_i) in L_inf(T, m): the family is Rademacher-Sidon (RS) with constant alpha for real (resp. complex) coefficients if sum |a_i| <= alpha * E_eps || sum eps_i a_i psi_i ||_inf for all real (resp. complex) a_i, where (eps_i) are independent uniform signs and ||.||_inf is the essential supremum. It is 2-tensor-Sidon with constant K if sum |a_i| <= K * || sum a_i psi_i tensor psi_i ||_{L_inf(T x T)} for all complex a_i, where (psi tensor psi)(s,t) = psi(s) psi(t).
Construction. Let L >= 1, N = 2^L - 1, Y = (Z/2)^L with the uniform probability, and let w_1..w_N be the non-trivial characters of Y (values +1 and -1). For x in {-1,1}^N put S_x(y) = sum_{n<=N} x_n w_n(y). Let t = sqrt(2 N log(4N+4)) (natural logarithm), and U = { x in {-1,1}^N : max_{y in Y} |S_x(y)| <= t }. Let T = U x Y with the uniform probability, and on T define u_n(x,y) = x_n, v_n(x,y) = w_n(y), and for n = 1..N
   f_n = (u_n + v_n)/sqrt(2),   g_n = (u_n - v_n)/sqrt(2).
Let psi^(L) = (f_1, ..., f_N, g_1, ..., g_N).
Claims.
 (a) psi^(L) is a real orthonormal system in L_2(T) with |psi_i| <= sqrt(2) everywhere, and every psi_i has mean zero.
 (b) psi^(L) is RS with constant 4 sqrt(2) for real coefficients and 8 sqrt(2) for complex coefficients (for every L).
 (c) The 2-tensor-Sidon constant of psi^(L) is at least sqrt( N / (2 log(4N+4)) ), so it tends to infinity with L.
 (d) Put the systems psi^(L), L = 1, 2, 3, ..., on independent coordinates of the product probability space prod_L T_L (that is, compose psi^(L) with the L-th coordinate projection). The union is a real orthonormal system bounded by sqrt(2), it is RS with constant 8 sqrt(2) for real and 16 sqrt(2) for complex coefficients, and its two-fold tensor (psi_i tensor psi_i) is not Sidon (no finite constant works).
Consequently, for uniformly bounded orthonormal systems, Rademacher-Sidon does not imply that the two-fold tensor is Sidon.
```

## Result

**RECONSTRUCTED.** Claims (a), (b), (c), (d) and the final consequence are all true as stated.

## Conventions

- Each \(T_L\) is finite with the uniform measure, so \(\|\cdot\|_\infty\) is a maximum over points.
- The definitions are given for finite families. For the infinite union in (d), "RS with constant \(\alpha\)" means that the inequality holds for all finitely supported coefficient families, that is, for every finite subfamily with the same \(\alpha\). "Sidon" is read the same way.
- \(\mathbb E_U\) and \(\mathbb E_Y\) are uniform averages. Note that \(|Y|=2^L=N+1\).

## 0. Facts about U

**0.1 Symmetry.** If \(x\in U\), then \(-x\in U\), and \(x\cdot w(z):=(x_nw_n(z))_n\in U\) for every \(z\in Y\).

Proof. \(S_{-x}=-S_x\), and \(S_{x\cdot w(z)}(y)=\sum_n x_nw_n(z)w_n(y)=S_x(y+z)\). Neither operation changes \(\max_y|S(y)|\). ∎

**0.2 Size.** \(|U|>2^{N-1}\).

Proof. Let \(x\) be uniform in \(\{-1,1\}^N\) and fix \(y\). The \(x_nw_n(y)\) are independent uniform signs, so for \(\lambda>0\)
\[ \mathbb E\,e^{\lambda S_x(y)}=(\cosh\lambda)^N<e^{N\lambda^2/2}, \]
because \((2k)!\ge 2^kk!\) for all \(k\), strictly for \(k\ge2\). Take \(\lambda=t/N\). Markov's inequality gives \(P(S_x(y)>t)<e^{-t^2/(2N)}=1/(4N+4)\), and the same bound holds for \(-S_x(y)\). Summing over two signs and \(N+1\) points, \(P(x\notin U)<2(N+1)/(4N+4)=1/2\). ∎

In particular \(U\ne\emptyset\), so \(T\) is well defined.

**0.3 Moments.** For \(n\ne m\): \(\mathbb E_Ux_n=0\), \(\mathbb E_Ux_nx_m=0\), \(\mathbb E_Yw_n=0\), \(\mathbb E_Yw_nw_m=0\).

Proof. By 0.1, \(x\mapsto x\cdot w(z)\) is a bijection of \(U\). Hence \(\mathbb E_Ux_n=w_n(z)\,\mathbb E_Ux_n\) and \(\mathbb E_Ux_nx_m=w_n(z)w_m(z)\,\mathbb E_Ux_nx_m\) for every \(z\). Both \(w_n\) and \(w_nw_m\) are non-trivial characters, so each equals \(-1\) at some \(z\), and both averages vanish. The \(Y\)-averages are averages of non-trivial characters. ∎

## Claim (a)

On the product \(T=U\times Y\),
\[ \langle u_n,u_m\rangle=\mathbb E_Ux_nx_m=\delta_{nm},\qquad \langle v_n,v_m\rangle=\mathbb E_Yw_nw_m=\delta_{nm},\qquad \langle u_n,v_m\rangle=\mathbb E_Ux_n\,\mathbb E_Yw_m=0 . \]
So the \(2N\) functions \(u_n,v_n\) are orthonormal, and they have mean zero. For each \(n\), the pair \((f_n,g_n)\) is the image of \((u_n,v_n)\) under the orthogonal matrix \(\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}\). Hence \(\psi^{(L)}\) is orthonormal with mean zero. Finally \(|f_n|,|g_n|\le 2/\sqrt2=\sqrt2\). ∎

Also, since \(u_n=\pm v_n\) at every point, exactly one of \(f_n,g_n\) is non-zero at each point, and it equals \(\pm\sqrt2\).

## Claim (b)

**Real coefficients.** Let \(a_n\) be the coefficient of \(f_n\) and \(b_n\) that of \(g_n\), with independent signs \(\varepsilon_n,\varepsilon'_n\). Then
\[ F_\varepsilon:=\sum_n(\varepsilon_na_nf_n+\varepsilon'_nb_ng_n)=\frac1{\sqrt2}\sum_n\big[(\varepsilon_na_n+\varepsilon'_nb_n)u_n+(\varepsilon_na_n-\varepsilon'_nb_n)v_n\big]. \]

*Step 1: remove the \(v_n\).* For fixed \(x\), averaging over \(y\in Y\) kills every \(v_n\), and the modulus of an average is at most the maximum. So
\[ \|F_\varepsilon\|_\infty\ \ge\ \frac1{\sqrt2}\max_{x\in U}\Big|\sum_n(\varepsilon_na_n+\varepsilon'_nb_n)x_n\Big|. \tag{1} \]

*Step 2: a random sign vector lies in \(U\) with probability above 1/2.* Put \(\delta_n=\varepsilon_n\varepsilon'_n\). Then \((\varepsilon,\delta)\) is uniform on \(\{-1,1\}^{2N}\), and \(\varepsilon_na_n+\varepsilon'_nb_n=\varepsilon_nc_n\) with \(c_n=a_n+\delta_nb_n\). Let \(z_n=\varepsilon_n\,\mathrm{sgn}(c_n)\), with \(\mathrm{sgn}\,0:=1\). Given \(\delta\), the vector \(z\) is uniform on \(\{-1,1\}^N\), so \(P(z\in U\mid\delta)>1/2\) by 0.2. If \(z\in U\), then \(x=z\) in (1) gives the value \(\sum_n|c_n|\). If not, the right side of (1) is still \(\ge0\). Hence
\[ \mathbb E\big[\|F_\varepsilon\|_\infty\mid\delta\big]\ \ge\ \frac1{2\sqrt2}\sum_n|a_n+\delta_nb_n| . \]

*Step 3: average over \(\delta\).* \(\mathbb E|a_n+\delta_nb_n|=\frac12(|a_n+b_n|+|a_n-b_n|)=\max(|a_n|,|b_n|)\ge\frac12(|a_n|+|b_n|)\). Therefore
\[ \mathbb E\|F_\varepsilon\|_\infty\ \ge\ \frac1{4\sqrt2}\sum_n(|a_n|+|b_n|), \]
which is RS with constant \(4\sqrt2\).

**Complex coefficients.** (R) *If a finite real family is RS with constant \(\alpha\) for real coefficients, it is RS with constant \(2\alpha\) for complex ones.* Since the \(\psi_i\) are real, the real and imaginary parts of \(\sum\varepsilon_ia_i\psi_i\) are \(\sum\varepsilon_i\,\mathrm{Re}(a_i)\psi_i\) and \(\sum\varepsilon_i\,\mathrm{Im}(a_i)\psi_i\), and each has sup norm at most that of the full sum. So
\[ \sum|a_i|\le\sum|\mathrm{Re}\,a_i|+\sum|\mathrm{Im}\,a_i|\le2\alpha\,\mathbb E\Big\|\sum\varepsilon_ia_i\psi_i\Big\|_\infty . \]
With \(\alpha=4\sqrt2\) this gives \(8\sqrt2\). ∎

## Claim (c)

Expanding the products, \(f_n\otimes f_n-g_n\otimes g_n=u_n\otimes v_n+v_n\otimes u_n\). Hence for \(s=(x,y)\) and \(s'=(x',y')\) in \(T\) we get the key identity
\[ H(s,s'):=\sum_n\big[f_n(s)f_n(s')-g_n(s)g_n(s')\big]=\sum_n\big[x_nw_n(y')+w_n(y)x'_n\big]=S_x(y')+S_{x'}(y). \tag{2} \]
Since \(x,x'\in U\), \(\|H\|_\infty\le2t\). The coefficients are \(+1\) on each \(f_n\) and \(-1\) on each \(g_n\), so \(\sum|a_i|=2N\). If \(K\) is a 2-tensor-Sidon constant of \(\psi^{(L)}\), then \(2N\le K\cdot2t\), that is
\[ K\ \ge\ \frac Nt=\frac N{\sqrt{2N\log(4N+4)}}=\sqrt{\frac N{2\log(4N+4)}}, \]
which tends to infinity because \(N=2^L-1\to\infty\). ∎

## Claim (d)

Let \(\Omega=\prod_LT_L\) with coordinate projections \(\pi_L\), and let the union be \(\{\psi^{(L)}_i\circ\pi_L\}\). A function of finitely many coordinates takes each of its values on a cylinder of positive measure. So its \(L_\infty\) norm is its maximum over the corresponding finite product. The same holds on \(\Omega\times\Omega\).

**Orthonormal and bounded.** Inside one block this is (a). For \(L\ne M\), independence and mean zero give \(\mathbb E[\psi^{(L)}_i\circ\pi_L\;\psi^{(M)}_j\circ\pi_M]=\mathbb E\psi^{(L)}_i\,\mathbb E\psi^{(M)}_j=0\). The bound \(\sqrt2\) is inherited.

**RS, real coefficients.** Let \((a_{L,i})\) be real and finitely supported, and put \(F_L=\sum_i\varepsilon_{L,i}a_{L,i}\psi^{(L)}_i\), a real function on \(T_L\) with mean zero. Let \(M_L=\max F_L\) and \(m_L=\max(-F_L)\). Both are \(\ge0\) because the mean is zero, and \(\|F_L\|_\infty=\max(M_L,m_L)\). The coordinates can be chosen independently, so \(\sum_LF_L\circ\pi_L\) has maximum \(\sum M_L\) and minimum \(-\sum m_L\). Hence
\[ \Big\|\sum_LF_L\circ\pi_L\Big\|_\infty=\max\Big(\sum_LM_L,\sum_Lm_L\Big)\ge\frac12\sum_L(M_L+m_L)\ge\frac12\sum_L\|F_L\|_\infty . \]
Taking expectations and using (b) in each block, \(\mathbb E\|\sum_LF_L\circ\pi_L\|_\infty\ge\frac1{8\sqrt2}\sum_{L,i}|a_{L,i}|\). This is RS with constant \(8\sqrt2\).

**RS, complex coefficients.** (R) gives \(16\sqrt2\).

**The two-fold tensor is not Sidon.** Let \(K<\infty\). Choose \(L\) with \(\sqrt{N/(2\log(4N+4))}>K\), and use the coefficients of (c) on block \(L\) and \(0\) elsewhere. The resulting function on \(\Omega\times\Omega\) is \(H\circ(\pi_L\times\pi_L)\), whose norm is \(\|H\|_\infty\le2t\). So \(\sum|a_i|=2N>K\cdot2t\ge K\|H\|_\infty\), and \(K\) is not a constant for the union. ∎

**Consequence.** The union in (d) is an orthonormal system bounded by \(\sqrt2\) which is RS, for real and for complex coefficients, and whose two-fold tensor is not Sidon. So RS does not imply that the two-fold tensor is Sidon. ∎

## Remarks (not needed for the claims)

1. **The constants in (d) are not optimal.** Average over all the \(y\)-coordinates first. What remains is \(\sum_LA_L(x_L)\) with each \(A_L\) linear in \(x_L\). Since \(U_L=-U_L\), its maximum modulus over \(\prod U_L\) is exactly \(\sum_L\max_{U_L}|A_L|\), so no factor 2 is lost. Steps 2 and 3 of (b) in each block then show that the union is RS with constant \(4\sqrt2\) (real) and \(8\sqrt2\) (complex).

2. **Three-fold sum with the same coefficients (the consistency check).** Expanding,
\[ f^{\otimes3}-g^{\otimes3}=\tfrac1{\sqrt2}\,(u\otimes u\otimes v+u\otimes v\otimes u+v\otimes u\otimes u+v\otimes v\otimes v). \]
At \((s,s,s)\) with \(s=(x,0)\), \(x\in U\), we have \(w_n(0)=1\), and each of the four terms sums over \(n\) to \(N\). So the three-fold sum equals \(4N/\sqrt2=2\sqrt2\,N=\sqrt2\sum|a_i|\). This is the largest value possible, since for each \(n\) at most one of the two products is non-zero, with modulus at most \(2\sqrt2\).

3. **The three-fold tensor of \(\psi^{(L)}\) is Sidon with constant \(4\sqrt2\) (real coefficients), uniformly in \(L\).** Let \(p_n=(a_n+b_n)/(2\sqrt2)\) and \(q_n=(a_n-b_n)/(2\sqrt2)\). The sum \(\sum a_nf_n^{\otimes3}+b_ng_n^{\otimes3}\) equals \(\sum p_n(uuu+uvv+vuv+vvu)+q_n(uuv+uvu+vuu+vvv)\), where \(uuv\) means \(u_n\otimes u_n\otimes v_n\), and so on. Averaging over \(y,y',y''\) leaves \(\sum p_nx_nx'_nx''_n\). Averaging over \(y,y',x''\) leaves \(\sum q_nx_nx'_nw_n(y'')\). By 0.2, \(U\cap zU\neq\emptyset\) for every \(z\in\{-1,1\}^N\), so products \(xx'\) with \(x,x'\in U\) give every sign vector. Taking \(y''=0\), the sup norm is at least \(\max(\sum|p_n|,\sum|q_n|)\ge\frac12\sum(|p_n|+|q_n|)=\frac1{2\sqrt2}\sum\max(|a_n|,|b_n|)\ge\frac1{4\sqrt2}\sum(|a_n|+|b_n|)\). In the two-fold case the \(q\)-part only sees a single \(x\in U\), and \(U\) excludes the vectors that would make it large. That is why order two fails while order three does not. This agrees with the known theorem (Pisier, quoted from memory, not looked up) that RS implies that the four-fold tensor is Sidon.

## What the code checks

Run with Python 3.12.3 and numpy 1.26.4, in about 20 seconds. All decisions use integers or fractions, with \(\sqrt2\) cleared through \(P=\sqrt2\,\psi\).

- **(a)** Exhaustive over \(T\) for \(L=1,\dots,4\). For \(L=3,4\) the set \(U\) is a proper subset of the cube.
- **(b)** Exhaustive over all sign patterns and all points for \(L=1,2,3\), and valid for every real coefficient vector by the following certificate. For a sign pattern \(\varepsilon\), let \(h_i(\varepsilon)\) be the average of \(\sigma\varepsilon_iP_i(s)\) over all \((s,\sigma)\), \(\sigma=\pm1\), that maximise \(\sigma\sum_j\varepsilon_jP_j(s)\). For \(a_i\ge0\) we have \(\max_s|\sum\varepsilon_ia_iP_i(s)|\ge\sum a_ih_i(\varepsilon)\), so the average over \(\varepsilon\) is at least \(\sum a_ig_i\) with \(g_i=\mathbb E\,h_i\). Signs of \(a_i\) are absorbed by \(\varepsilon_i\). So the real RS constant is at most \(\sqrt2/\min g_i\), and the claim \(4\sqrt2\) follows from \(\min g_i\ge1/4\).
- **(c)** Identity (2) and \(|H|\le2t\) on all pairs of points for \(L\le3\), and on random points of \(T\) for \(L=4,\dots,10\). The three-fold sum with the same coefficients is \(\sqrt2\sum|a_i|\) for every \(L\) tested, so it is not small.
- **(d)** The certificate of (b) for the unions \(\psi^{(1)}\cup\psi^{(2)}\) and \(\psi^{(1)}\cup\psi^{(3)}\) on the product spaces.

## Code (check.py)

```python
#!/usr/bin/env python3
"""Exact checks of claims (a)-(d), written directly from the definitions.
No floating point decides anything: int64 with small entries, Python ints, Fractions.
sqrt(2) is cleared by using F_n = sqrt2*f_n = u_n+v_n and G_n = sqrt2*g_n = u_n-v_n.
A matrix P has one row per point of T and columns F_1..F_N, G_1..G_N."""
import itertools, math
from fractions import Fraction as Fr
import numpy as np

rng = np.random.default_rng(20261222)
I64 = np.int64

# ---------------------------------------------------------------- construction
K = 200                         # log 2 = sum_k 1/(k 2^k), tail after K < 1/((K+1) 2^K)
LO = sum(Fr(1, k * 2**k) for k in range(1, K + 1))
HI = LO + Fr(1, (K + 1) * 2**K)

def t2(L):
    """floor(t^2), t^2 = 2N log(4N+4) = 2N(L+2) log 2.
    For an integer S: |S| <= t iff S^2 <= floor(t^2)."""
    N = 2**L - 1
    lo, hi = (math.floor(2 * N * (L + 2) * b) for b in (LO, HI))
    assert 4 * N + 4 == 2**(L + 2) and lo == hi
    return lo

def chars(L):
    """W[y][n-1] = w_n(y) = (-1)^<n,y>; y = 0..2^L-1 (y = 0 is neutral), n = 1..N."""
    return np.array([[1 - 2 * (bin(n & y).count("1") % 2) for n in range(1, 2**L)]
                     for y in range(2**L)], dtype=I64)

def all_signs(m):
    return np.array(list(itertools.product((1, -1), repeat=m)), dtype=I64)

def in_U(X, W, L):
    return (X.dot(W.T)**2).max(axis=1) <= t2(L)

def system(X, W):
    u, v = np.repeat(X, len(W), axis=0), np.tile(W, (len(X), 1))
    return np.hstack([u + v, u - v])

def check_orthonormal(P):
    assert (P.T.dot(P) == 2 * len(P) * np.eye(P.shape[1], dtype=I64)).all()
    assert (P.sum(axis=0) == 0).all() and abs(P).max() == 2

# ------------------------------------------------------------------------- (a)
print("(a) exhaustive over T: Gram matrix, means, sup bound, |U| > 2^(N-1)")
data = {}
for L in (1, 2, 3, 4):
    N, W = 2**L - 1, chars(L)
    for y in range(2**L):                       # w_n are distinct non-trivial characters
        assert all((W[y ^ z] == W[y] * W[z]).all() for z in range(2**L))
    assert len({tuple(c) for c in W.T}) == N and (W.min(axis=0) == -1).all()
    X = all_signs(N); X = X[in_U(X, W, L)]
    P = system(X, W)
    check_orthonormal(P)
    assert 2 * len(X) > 2**N
    data[L] = (X, W, P)
    print(f"  L={L} N={N:2d} floor(t^2)={t2(L):3d} |U|={len(X)} of {2**N} |T|={len(P)}: ok")
for L in range(1, 13):                          # union bound with exact binomial tails
    N = 2**L - 1
    bad = sum(math.comb(N, k) for k in range(N + 1) if (2 * k - N)**2 > t2(L))
    assert 2 * (N + 1) * bad < 2**N
print("  (N+1) * #{x : |sum x_n| > t} < 2^(N-1) for L = 1..12: ok")

# ------------------------------------------------------------------------- (b)
def certificate(P):
    """g_i = E_eps [average of sigma*eps_i*P_i(s) over all (s,sigma), sigma = +-1, that
    maximise sigma*sum_j eps_j P_j(s)].  For all real a (absorb sgn a_i into eps_i):
        E_eps max_s |sum_i eps_i a_i P_i(s)| >= sum_i g_i |a_i|,
    with equality for a = (1,..,1).  So min g_i = c gives RS constant sqrt2/c for ALL real
    coefficient vectors, and this constant is optimal if g is constant."""
    m, acc, phi = P.shape[1], {}, 0
    E = all_signs(m)
    for B in np.array_split(E, max(1, len(E) // 1024)):
        V = B.dot(P.T); M = abs(V).max(axis=1); phi += int(M.sum())
        H = np.sign(V) * (abs(V) == M[:, None])
        R, c = H.dot(P) * B, abs(H).sum(axis=1)
        for k in np.unique(c):
            acc[int(k)] = acc.get(int(k), 0) + R[c == k].sum(axis=0)
    g = [sum(Fr(int(r[i]), k) for k, r in acc.items()) / 2**m for i in range(m)]
    assert sum(g) == Fr(phi, 2**m)
    return g

def real_ratio(P, E, a):
    """sum|a_i| / E_eps max_s |sum eps_i a_i P_i(s)|, by brute force; RS constant = sqrt2*sup."""
    return Fr(len(E) * int(abs(a).sum()), int(abs((E * a).dot(P.T)).max(axis=1).sum()))

print("(b) exhaustive over all sign patterns and all of T; valid for EVERY real vector a")
best = {}
for L in (1, 2, 3):
    g = certificate(data[L][2])
    assert min(g) >= Fr(1, 4) and len(set(g)) == 1         # 1/4 <-> RS constant 4 sqrt2
    best[L] = 1 / g[0]
    print(f"  L={L}: g_i = {g[0]} for all i, optimal real RS constant = {best[L]}*sqrt2"
          f" = {float(best[L]) * 2**.5:.4f} <= 4*sqrt2 = {4 * 2**.5:.4f}")
P, E = data[2][2], all_signs(6)
worst = max(real_ratio(P, E, np.array(a))
            for a in itertools.product(range(-2, 3), repeat=6) if any(a))
assert worst == best[2] <= 4
print(f"  L=2: direct brute force for all a in {{-2..2}}^6: worst constant {worst}*sqrt2")
P3, E3 = data[3][2], all_signs(14)
worst = max(real_ratio(P3, E3, rng.integers(-5, 6, size=14)) for _ in range(20))
assert worst <= best[3]
print(f"  L=3: direct brute force for 20 random integer a: worst {float(worst):.4f}*sqrt2")
S, worst = 10**9, 0.0                           # rigorous integer enclosures of the moduli
for _ in range(3000):
    p, q = rng.integers(-3, 4, size=(2, 6))
    if not (p.any() or q.any()): continue
    lhs = sum(math.isqrt(int(z) * S * S) + 1 for z in p * p + q * q)          # >= S*sum|a_i|
    mod2 = ((E * p).dot(P.T)**2 + (E * q).dot(P.T)**2).max(axis=1)
    rhs = sum(math.isqrt(int(z) * S * S) for z in mod2)         # <= S*64*sqrt2*E||sum eps a psi||
    assert 64 * lhs <= 8 * rhs                                  # 8 <-> RS constant 8 sqrt2
    worst = max(worst, 64 * lhs / rhs)
print(f"  L=2: 3000 random complex a = p+iq (p,q integer): worst {worst:.4f}*sqrt2 <= 8*sqrt2")

# ------------------------------------------------------------------------- (c)
def two_fold(P, N):
    """2H(s,s') for all pairs of rows, H(s,s') = sum_n f_n(s)f_n(s') - g_n(s)g_n(s')"""
    return P[:, :N].dot(P[:, :N].T) - P[:, N:].dot(P[:, N:].T)

print("(c) coefficients a = +1 on f_n, -1 on g_n (sum|a_i| = 2N); C2 = two-fold sum over the"
      "\n    pairs tested, C3 = exact sup of the three-fold sum with the same coefficients")
for L in range(1, 11):
    N = 2**L - 1
    if L <= 3:                                  # all pairs of points of T
        X, W, P = data[L]
        xi, yi = np.repeat(np.arange(len(X)), 2**L), np.tile(np.arange(2**L), len(X))
        how = "all pairs"
    else:                                       # random points of T
        W = chars(L); X = 1 - 2 * rng.integers(0, 2, size=(600, N)); X = X[in_U(X, W, L)]
        xi, yi = np.arange(len(X)), rng.integers(0, 2**L, size=len(X))
        P = np.hstack([X + W[yi], X - W[yi]]); how = f"{len(P)}^2 pairs"
    R = X.dot(W.T)[xi][:, yi]                   # R[s][s'] = S_x(y')
    H2 = two_fold(P, N)
    assert (H2 == 2 * (R + R.T)).all()          # H(s,s') = S_x(y') + S_x'(y)
    assert int(abs(H2).max())**2 <= 16 * t2(L)  # |H| <= 2t
    s = np.hstack([X[0] + W[0], X[0] - W[0]])   # the point s = (x,0), x in U
    three = int((s[:N]**3).sum() - (s[N:]**3).sum())        # 2*sqrt2 * three-fold sum at (s,s,s)
    assert three == 8 * N and (abs(P)**3).sum(axis=1).max() == 8 * N        # value = upper bound
    ln = math.log(4 * N + 4)
    print(f"  L={L:2d} N={N:4d} {how:>12}: identity ok, C2={abs(H2).max() // 2:3d} <= 2t="
          f"{2 * math.sqrt(2 * N * ln):6.2f}, 2N/2t={math.sqrt(N / (2 * ln)):5.3f};"
          f" C3={three // 4}*sqrt2, 2N/C3={2 * N / (three / 8**.5):.4f}")

full = two_fold(system(all_signs(7), chars(3)), 7)          # control: no truncation, L = 3
assert abs(full).max() == 4 * 7
print("  control, L=3 with the full cube {-1,1}^7 in place of U: C2 = 14 = 2N (no gain)")

# ------------------------------------------------------------------------- (d)
print("(d) unions on product spaces")
for i, j in ((1, 2), (1, 3)):
    A, B = data[i][2], data[j][2]
    Q = np.hstack([np.repeat(A, len(B), axis=0), np.tile(B, (len(A), 1))])
    check_orthonormal(Q)
    g = certificate(Q)
    assert min(g) >= Fr(1, 8)                   # 1/8 <-> RS constant 8 sqrt2
    print(f"  psi^({i}) u psi^({j}) on T_{i} x T_{j}: orthonormal, min g_i = {min(g)},"
          f" real RS constant <= {1 / min(g)}*sqrt2 <= 8*sqrt2")
    if j == 2:                                  # two-fold sup of block 2: same on the product
        assert abs(two_fold(Q[:, 2:], 3)).max() == abs(two_fold(B, 3)).max()

# ---------------------------------------------------------- remark on three-fold tensors
P = data[2][2]
for a in itertools.product((-1, 0, 1), repeat=6):
    val = int(abs(np.einsum("i,ai,bi,ci->abc", np.array(a), P, P, P)).max())  # 2 sqrt2 * sup
    assert sum(map(abs, a)) <= 2 * val                                        # 2 <-> 4 sqrt2
print("(remark) L=2: sum|a_i| <= 4 sqrt2 ||sum a_i psi_i^(x3)||_inf for all a in {-1,0,1}^6: ok")
print("ALL CHECKS PASSED")
```

## Output of check.py

```text
(a) exhaustive over T: Gram matrix, means, sup bound, |U| > 2^(N-1)
  L=1 N= 1 floor(t^2)=  4 |U|=2 of 2 |T|=4: ok
  L=2 N= 3 floor(t^2)= 16 |U|=8 of 8 |T|=32: ok
  L=3 N= 7 floor(t^2)= 48 |U|=112 of 128 |T|=896: ok
  L=4 N=15 floor(t^2)=124 |U|=32256 of 32768 |T|=516096: ok
  (N+1) * #{x : |sum x_n| > t} < 2^(N-1) for L = 1..12: ok
(b) exhaustive over all sign patterns and all of T; valid for EVERY real vector a
  L=1: g_i = 1 for all i, optimal real RS constant = 1*sqrt2 = 1.4142 <= 4*sqrt2 = 5.6569
  L=2: g_i = 1 for all i, optimal real RS constant = 1*sqrt2 = 1.4142 <= 4*sqrt2 = 5.6569
  L=3: g_i = 1711/1792 for all i, optimal real RS constant = 1792/1711*sqrt2 = 1.4812 <= 4*sqrt2 = 5.6569
  L=2: direct brute force for all a in {-2..2}^6: worst constant 1*sqrt2
  L=3: direct brute force for 20 random integer a: worst 0.8914*sqrt2
  L=2: 3000 random complex a = p+iq (p,q integer): worst 1.2975*sqrt2 <= 8*sqrt2
(c) coefficients a = +1 on f_n, -1 on g_n (sum|a_i| = 2N); C2 = two-fold sum over the
    pairs tested, C3 = exact sup of the three-fold sum with the same coefficients
  L= 1 N=   1    all pairs: identity ok, C2=  2 <= 2t=  4.08, 2N/2t=0.490; C3=2*sqrt2, 2N/C3=0.7071
  L= 2 N=   3    all pairs: identity ok, C2=  6 <= 2t=  8.16, 2N/2t=0.736; C3=6*sqrt2, 2N/C3=0.7071
  L= 3 N=   7    all pairs: identity ok, C2= 10 <= 2t= 13.93, 2N/2t=1.005; C3=14*sqrt2, 2N/C3=0.7071
  L= 4 N=  15  592^2 pairs: identity ok, C2= 22 <= 2t= 22.34, 2N/2t=1.343; C3=30*sqrt2, 2N/C3=0.7071
  L= 5 N=  31  577^2 pairs: identity ok, C2= 34 <= 2t= 34.69, 2N/2t=1.787; C3=62*sqrt2, 2N/C3=0.7071
  L= 6 N=  63  564^2 pairs: identity ok, C2= 50 <= 2t= 52.87, 2N/2t=2.383; C3=126*sqrt2, 2N/C3=0.7071
  L= 7 N= 127  575^2 pairs: identity ok, C2= 70 <= 2t= 79.61, 2N/2t=3.190; C3=254*sqrt2, 2N/C3=0.7071
  L= 8 N= 255  578^2 pairs: identity ok, C2=106 <= 2t=118.91, 2N/2t=4.289; C3=510*sqrt2, 2N/C3=0.7071
  L= 9 N= 511  571^2 pairs: identity ok, C2=144 <= 2t=176.55, 2N/2t=5.789; C3=1022*sqrt2, 2N/C3=0.7071
  L=10 N=1023  575^2 pairs: identity ok, C2=198 <= 2t=260.91, 2N/2t=7.842; C3=2046*sqrt2, 2N/C3=0.7071
  control, L=3 with the full cube {-1,1}^7 in place of U: C2 = 14 = 2N (no gain)
(d) unions on product spaces
  psi^(1) u psi^(2) on T_1 x T_2: orthonormal, min g_i = 1, real RS constant <= 1*sqrt2 <= 8*sqrt2
  psi^(1) u psi^(3) on T_1 x T_3: orthonormal, min g_i = 1711/1792, real RS constant <= 1792/1711*sqrt2 <= 8*sqrt2
(remark) L=2: sum|a_i| <= 4 sqrt2 ||sum a_i psi_i^(x3)||_inf for all a in {-1,0,1}^6: ok
ALL CHECKS PASSED
```

## Verdict

**RECONSTRUCTED.** All claims (a), (b), (c), (d) and the consequence are proved above as stated, and every check passes. Completed at 2026-12-22 04:59:50 UTC.

---

**VERDICT: RECONSTRUCTED**

**Summary.** The set \(U\) is invariant under \(x\mapsto-x\) and \(x\mapsto(x_nw_n(z))_n\) and contains more than half of the cube, which gives orthonormality with mean zero (a), and, because a random sign vector then lies in \(U\) with probability above 1/2, the RS constants \(4\sqrt2\) and \(8\sqrt2\) (b). With coefficients \(+1\) on \(f_n\) and \(-1\) on \(g_n\) the two-fold tensor sum is exactly \(S_x(y')+S_{x'}(y)\), which is at most \(2t\) against a coefficient sum of \(2N\), so the 2-tensor-Sidon constant is at least \(N/t=\sqrt{N/(2\log(4N+4))}\) (c), and placing the blocks on independent coordinates costs at most a factor 2 in the RS constant (d). Exact computations confirm (a) for \(L\le4\), (b) for every real coefficient vector at \(L\le3\), and the identity behind (c) up to \(L=10\), while the three-fold sum with the same coefficients equals \(\sqrt2\) times the coefficient sum, so it is not small.
