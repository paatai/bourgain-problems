# BLIND.md

Date and time: Tuesday 22 December 2026. Request received 06:06 UTC, first computation 06:17 UTC, write-up finished 07:02 UTC.

## 0. The statement, copied word for word

```text
Definitions. (Omega, mu) is a probability space. An orthonormal system {phi_j}_{j >= 1} in L^2(mu) is uniformly bounded if sup_j ||phi_j||_infinity < infinity. It satisfies the psi_2(C) condition if for all finite scalar sequences (a_j)
   || sum_j a_j phi_j ||_{psi_2} <= C ( sum_j |a_j|^2 )^{1/2},
where ||.||_{psi_2} is the Orlicz norm of the function exp(|x|^2) - 1. A subsystem is Sidon if there is gamma > 0 with gamma sum_j |a_j| <= || sum_j a_j phi_j ||_infinity for all finite scalar sequences supported on it.

STATEMENT TO DECIDE (it may be true or false; find out which): "There is a uniformly bounded orthonormal system satisfying the psi_2(C) condition for some finite C which is not a finite union of Sidon systems. More precisely, there are constants B and C such that for every M and every gamma > 0 there is a finite uniformly bounded (by B) orthonormal system with the psi_2(C) condition that cannot be partitioned into M subsystems each of which is Sidon with constant gamma."
```

## 1. Answer and idea

**The statement is true**, with \(B=\sqrt2\) and \(C=4/\sqrt3\).

**Theorem.** For every integer \(M\ge1\) and every \(\gamma>0\) there is a finite orthonormal system of real functions, bounded by \(\sqrt2\) and satisfying \(\psi_2(4/\sqrt3)\), that cannot be partitioned into \(M\) subsystems each of which is Sidon with constant \(\gamma\). Consequently there is an infinite system with the same two constants that is not a finite union of Sidon systems.

Idea. Index the functions by the vertices of an \(M\)-ary tree. A partition into \(M\) classes is a colouring of the vertices with \(M\) colours. Every colouring defines a path from the root: from a vertex of colour \(c\) go to its \(c\)-th child. So the address of a vertex on this path lists the colours of all earlier vertices of the path. The function at a vertex can therefore be defined, before any colouring is given, as an independent sign that is switched off once one of the \(M\) partial sums of the earlier signs (one sum per colour) has reached absolute value \(L\). Switching off keeps every one-coloured sum along the path bounded by \(L\). It is a stopping rule, so the functions stay martingale differences, and this gives orthogonality and the \(\psi_2\) bound. If the path has \(R\) vertices, some colour occurs at least \(R/M\) times on it, while \(L\approx\sqrt{R\log M}\) is much smaller than \(R/M\) for large \(R\). Hence the class of that colour has a small Sidon constant. (For \(M=1\) this is the simple random walk stopped when it leaves \((-L,L)\).)

## 2. Construction

Let \(M\ge 1\) be an integer and \(\gamma>0\). Write \([M]=\{1,\dots,M\}\); \(\log\) is the natural logarithm. Put
\[
R=\Big\lfloor \frac{16M^2\log(4M)}{\gamma^2}\Big\rfloor+1,\qquad L=\Big\lceil\sqrt{2R\log(4M)}\,\Big\rceil .
\]

**Tree.** \(T\) is the finite set of all words \(v=(c_1,\dots,c_k)\) with letters \(c_i\in[M]\) and length \(|v|=k\), \(0\le k\le R-1\); the empty word \(\emptyset\) is included. For \(0\le i\le k\) let \(v|i=(c_1,\dots,c_i)\). The words \(v|0,\dots,v|k\) are the prefixes of \(v\); those with \(i<k\) are the proper prefixes.

**Signs.** \(\Omega=\{-1,1\}^T\) with the uniform probability \(\mu\); \(\varepsilon_v\) (\(v\in T\)) are the coordinate functions. They are independent and have mean \(0\).

**Functions.** For \(v=(c_1,\dots,c_k)\in T\), \(c\in[M]\) and \(0\le j\le k\) let
\[
W_c(v,j)=\sum_{0\le i<j,\;c_{i+1}=c}\varepsilon_{v|i},\qquad
A_v=\big\{\,|W_c(v,j)|<L\ \text{ for all } c\in[M],\ 0\le j\le k\,\big\},
\]
\[
X_v=\varepsilon_v\mathbf 1_{A_v},\qquad p_v=\mu(A_v),\qquad \varphi_v=p_v^{-1/2}X_v .
\]
(The vertex \(v|i\), \(i<k\), is followed in \(v\) by the letter \(c_{i+1}\), which is thought of as its colour. \(W_c(v,\cdot)\) are the partial sums of the signs at the earlier vertices of colour \(c\).) Lemma 1 shows \(p_v\ge 1/2\), so \(\varphi_v\) is well defined. The system is \(\Phi_{M,\gamma}=\{\varphi_v\}_{v\in T}\). By definition:

(2.1) \(A_v\) depends only on the signs \(\varepsilon_u\) with \(u\) a **proper** prefix of \(v\).

## 3. Orthonormality and the uniform bound

**Lemma 1.** \(p_v\ge 1/2\) for every \(v\in T\).

*Proof.* Fix \(v=(c_1,\dots,c_k)\) and \(c\in[M]\). Let \(i_1<\dots<i_n\) be the indices \(i\in\{0,\dots,k-1\}\) with \(c_{i+1}=c\), and let \(s_m=\varepsilon_{v|i_1}+\dots+\varepsilon_{v|i_m}\), \(s_0=0\). These signs belong to different vertices, so they are independent; \(n\le k\le R-1\); and \(\{W_c(v,j):0\le j\le k\}=\{s_0,\dots,s_n\}\). Claim:
\[
\mu\Big(\max_{0\le m\le n}|s_m|\ge L\Big)\le 2e^{-L^2/(2R)} .
\]
If \(n=0\) the left side is \(0\). Let \(n\ge1\), \(\lambda=L/n\), and let \(\tau\) be the least \(m\) with \(s_m\ge L\) (\(\tau=\infty\) if there is none). For \(1\le m\le n\) the variable \(s_n-s_m\) is independent of \((s_1,\dots,s_m)\), and \(\mathbb E e^{\lambda(s_n-s_m)}=(\cosh\lambda)^{n-m}\ge1\). Using \(\cosh x\le e^{x^2/2}\),
\[
e^{n\lambda^2/2}\ \ge\ (\cosh\lambda)^n=\mathbb E e^{\lambda s_n}\ \ge\ \sum_{m=1}^n\mathbb E\big[\mathbf 1_{\{\tau=m\}}e^{\lambda s_m}\big]\,\mathbb E e^{\lambda(s_n-s_m)}\ \ge\ e^{\lambda L}\mu(\tau\le n).
\]
So \(\mu(\tau\le n)\le e^{n\lambda^2/2-\lambda L}=e^{-L^2/(2n)}\le e^{-L^2/(2R)}\). The same bound holds for \(-s_m\), which proves the claim. Summing over \(c\in[M]\) and using \(L^2\ge 2R\log(4M)\),
\[
1-p_v\le 2M e^{-L^2/(2R)}\le \frac{2M}{4M}=\frac12 .\qquad\blacksquare
\]

**Lemma 2.** \(\mathbb E\varphi_v=0\), \(\mathbb E\varphi_v\varphi_w=\delta_{vw}\) and \(\|\varphi_v\|_\infty\le\sqrt2\) for all \(v,w\in T\).

*Proof.* By (2.1) \(\varepsilon_v\) is independent of \(A_v\), so \(\mathbb EX_v=0\) and \(\mathbb EX_v^2=p_v\). By Lemma 1, \(|\varphi_v|\le p_v^{-1/2}\le\sqrt2\). Let \(v\ne w\). They are not both prefixes of each other; by symmetry assume that \(w\) is not a prefix of \(v\). Then \(X_v\) is a function of the signs at prefixes of \(v\), and \(\mathbf 1_{A_w}\) is a function of the signs at proper prefixes of \(w\). The vertex \(w\) is not among these vertices. Hence \(\varepsilon_w\) is independent of \(X_v\mathbf 1_{A_w}\), and \(\mathbb EX_vX_w=\mathbb E\varepsilon_w\cdot\mathbb E[X_v\mathbf 1_{A_w}]=0\). \(\blacksquare\)

## 4. The \(\psi_2\) condition

**Lemma 3.** For all real \((a_v)_{v\in T}\) and real \(\lambda\): \(\ \mathbb E\exp\big(\lambda\sum_v a_v\varphi_v\big)\le\exp\big(\lambda^2\sum_v a_v^2\big)\).

*Proof.* Write \(T=\{u_1,\dots,u_N\}\) with \(|u_1|\le\dots\le|u_N|\), and let \(\mathcal F_m\) be generated by \(\varepsilon_{u_1},\dots,\varepsilon_{u_m}\). Proper prefixes of \(u_m\) are shorter than \(u_m\), so they are among \(u_1,\dots,u_{m-1}\). By (2.1), \(A_{u_m}\in\mathcal F_{m-1}\), while \(\varepsilon_{u_m}\) is independent of \(\mathcal F_{m-1}\). Put \(b_v=\lambda a_vp_v^{-1/2}\) and \(Y_m=\sum_{i\le m}b_{u_i}X_{u_i}\). With \(A=A_{u_m}\),
\[
\mathbb E\big(e^{Y_m}\,\big|\,\mathcal F_{m-1}\big)=e^{Y_{m-1}}\big(\mathbf 1_{A^c}+\mathbf 1_A\cosh b_{u_m}\big)\le e^{Y_{m-1}}e^{b_{u_m}^2/2}.
\]
Taking expectations and iterating, \(\mathbb Ee^{Y_N}\le\exp\big(\tfrac12\sum_v b_v^2\big)=\exp\big(\tfrac{\lambda^2}2\sum_v a_v^2/p_v\big)\le\exp\big(\lambda^2\sum_v a_v^2\big)\) by Lemma 1. \(\blacksquare\)

**Lemma 4.** Let \((\phi_j)\) be real functions on a probability space with \(\mathbb E\exp(\lambda\sum a_j\phi_j)\le\exp(\lambda^2\sum a_j^2)\) for all finite real sequences \((a_j)\) and all real \(\lambda\). Then \(\|\sum a_j\phi_j\|_{\psi_2}\le\frac4{\sqrt3}\big(\sum|a_j|^2\big)^{1/2}\) for all finite complex sequences.

*Proof.* Recall \(\|f\|_{\psi_2}=\inf\{t>0:\mathbb E\exp(|f|^2/t^2)\le2\}\).

Real coefficients. Let \(S=\sum a_j^2>0\), \(Y=\sum a_j\phi_j\), \(\theta=3/(16S)\), and let \(g\) be a standard Gaussian variable on an auxiliary space, with expectation \(\mathbb E_g\). Since \(e^{\theta Y^2}=\mathbb E_g e^{\sqrt{2\theta}\,gY}\), Tonelli's theorem and the hypothesis with \(\lambda=\sqrt{2\theta}\,g\) give
\[
\mathbb Ee^{\theta Y^2}=\mathbb E_g\mathbb Ee^{\sqrt{2\theta}\,gY}\le\mathbb E_ge^{2\theta Sg^2}=\mathbb E_ge^{\frac38g^2}=\big(1-\tfrac34\big)^{-1/2}=2 .
\]
So \(\|Y\|_{\psi_2}\le\theta^{-1/2}=\frac4{\sqrt3}S^{1/2}\).

Complex coefficients \(a_j=b_j+id_j\). Let \(\beta=\sum b_j^2\), \(\delta=\sum d_j^2\). If \(\beta=0\) or \(\delta=0\), the real case applies. Otherwise \(|Y|^2=Y_1^2+Y_2^2\) with the real functions \(Y_1=\sum b_j\phi_j\), \(Y_2=\sum d_j\phi_j\). Let \(\theta=\frac3{16(\beta+\delta)}\). Hölder's inequality with exponents \(\frac{\beta+\delta}\beta,\frac{\beta+\delta}\delta\) and the real case give
\[
\mathbb Ee^{\theta|Y|^2}\le\Big(\mathbb Ee^{\frac{3}{16\beta}Y_1^2}\Big)^{\frac{\beta}{\beta+\delta}}\Big(\mathbb Ee^{\frac{3}{16\delta}Y_2^2}\Big)^{\frac{\delta}{\beta+\delta}}\le2 .\qquad\blacksquare
\]

By Lemmas 3 and 4, \(\Phi_{M,\gamma}\) satisfies the \(\psi_2(4/\sqrt3)\) condition. The constant does not depend on \(M\) or \(\gamma\).

## 5. No partition into \(M\) systems with Sidon constant \(\gamma\)

**Lemma 5.** Let \((c_1,\dots,c_R)\in[M]^R\) and \(v_k=(c_1,\dots,c_k)\) for \(0\le k\le R-1\). For \(c\in[M]\) let \(S_c=\{v_k:\ 0\le k\le R-1,\ c_{k+1}=c\}\). Then \(\big|\sum_{v\in S_c}X_v(\omega)\big|\le L\) for every \(\omega\in\Omega\) and every \(c\in[M]\).

*Proof.* For \(0\le j\le R\) let \(U_c(j)=\sum_{0\le i<j,\;c_{i+1}=c}\varepsilon_{v_i}\). For \(i\le k\le R-1\) we have \(v_k|i=v_i\), so \(W_c(v_k,j)=U_c(j)\) for \(0\le j\le k\). Hence
\[
A_{v_k}=\big\{|U_{c'}(j)|<L\ \text{ for all }c'\in[M],\ 0\le j\le k\big\},\qquad \Omega=A_{v_0}\supset A_{v_1}\supset\dots\supset A_{v_{R-1}} .
\]
Fix \(\omega\) and let \(K\in\{1,\dots,R\}\) be the number of \(k\) with \(\omega\in A_{v_k}\). Then \(\omega\in A_{v_k}\) if and only if \(k<K\), so
\[
\sum_{v\in S_c}X_v(\omega)=\sum_{0\le k<K,\;c_{k+1}=c}\varepsilon_{v_k}(\omega)=U_c(K)(\omega).
\]
Since \(\omega\in A_{v_{K-1}}\), \(|U_c(K-1)(\omega)|<L\); both numbers are integers, so \(|U_c(K-1)(\omega)|\le L-1\). Finally \(U_c(K)-U_c(K-1)\in\{-1,0,1\}\), so \(|U_c(K)(\omega)|\le L\). \(\blacksquare\)

**Proposition 6.** \(\Phi_{M,\gamma}\) cannot be partitioned into \(M\) subsystems (empty ones allowed) each of which is Sidon with constant \(\gamma\).

*Proof.* Suppose \(T\) is the disjoint union of \(T_1,\dots,T_M\) and each \(\{\varphi_v\}_{v\in T_c}\) is Sidon with constant \(\gamma\). Let \(\chi(v)=c\) for \(v\in T_c\). Define recursively \(c_1=\chi(\emptyset)\) and \(c_{k+1}=\chi((c_1,\dots,c_k))\) for \(1\le k\le R-1\). With \(v_k\) and \(S_c\) as in Lemma 5 we have \(\chi(v_k)=c_{k+1}\) for \(0\le k\le R-1\), that is, \(S_c\subset T_c\) for every \(c\). The \(R\) vertices \(v_0,\dots,v_{R-1}\) are distinct and each lies in exactly one \(S_c\), so some \(c\) has \(|S_c|\ge R/M\). Fix this \(c\), and take the coefficients \(a_v=p_v^{1/2}\) for \(v\in S_c\) and \(a_v=0\) for the other \(v\in T_c\). Then \(\sum a_v\varphi_v=\sum_{v\in S_c}X_v\), and Lemma 1, the Sidon property of \(T_c\) and Lemma 5 give
\[
\frac{\gamma R}{\sqrt2\,M}\ \le\ \gamma\sum_{v\in S_c}p_v^{1/2}\ \le\ \Big\|\sum_{v\in S_c}X_v\Big\|_\infty\ \le\ L .
\]
Since \(\sqrt{2R\log(4M)}\ge\sqrt{2\log4}>1\), we have \(L\le1+\sqrt{2R\log(4M)}\le2\sqrt{2R\log(4M)}\). Therefore \(\gamma R\le\sqrt2M\cdot2\sqrt2\sqrt{R\log(4M)}=4M\sqrt{R\log(4M)}\), i.e. \(R\le16M^2\log(4M)/\gamma^2\). This contradicts the choice of \(R\). \(\blacksquare\)

Lemma 2, Lemmas 3–4 and Proposition 6 prove the finite ("more precise") form of the statement with \(B=\sqrt2\), \(C=4/\sqrt3\).

## 6. The infinite system

**Theorem 7.** There is a countable orthonormal system, bounded by \(\sqrt2\) and satisfying \(\psi_2(4/\sqrt3)\), which is not a finite union of Sidon systems.

*Proof.* For \(m=1,2,\dots\) let \(\Phi_{m,1/m}=\{\varphi^{(m)}_v\}_{v\in T^{(m)}}\) on \((\Omega_m,\mu_m)\) be the system above with \(M=m\), \(\gamma=1/m\). Let \((\Omega,\mu)=\prod_m(\Omega_m,\mu_m)\) and \(\varphi_{m,v}(\omega)=\varphi^{(m)}_v(\omega_m)\).

*Orthonormal and bounded.* Inside one block this is Lemma 2. Functions from different blocks are independent with mean \(0\), hence orthogonal.

*\(\psi_2\).* For a finite real sequence \((a_{m,v})\), independence of the blocks and Lemma 3 give
\[
\mathbb E\exp\Big(\lambda\sum_{m,v}a_{m,v}\varphi_{m,v}\Big)=\prod_m\mathbb E\exp\Big(\lambda\sum_va_{m,v}\varphi^{(m)}_v\Big)\le\exp\Big(\lambda^2\sum_{m,v}a_{m,v}^2\Big),
\]
and Lemma 4 applies.

*Not a finite union.* Suppose the system is a union of \(K\) Sidon systems with constants \(\gamma_1,\dots,\gamma_K>0\). A subsystem of a Sidon system is Sidon with the same constant, so we may make the \(K\) systems disjoint. Choose an integer \(m\ge\max(K,1/\gamma_1,\dots,1/\gamma_K)\). For functions of \(\omega_m\) alone the \(L_\infty\) norms on \(\Omega\) and \(\Omega_m\) agree. So intersecting with the \(m\)-th block, and adding \(m-K\) empty systems, gives a partition of \(\Phi_{m,1/m}\) into \(m\) subsystems, each Sidon with constant \(1/m\). This contradicts Proposition 6. \(\blacksquare\)

All signs of all blocks together form a countable independent family, so one can take the Rademacher functions on \([0,1]\); then all \(\varphi_{m,v}\) are step functions on \([0,1]\).

**Both sentences of the statement are proved.**

## 7. Remarks (not used in the proof)

(a) \(B\) can be any number \(>1\). For \(0<\eta<1\) and \(L=\lceil\sqrt{2R\log(2M/\eta)}\,\rceil\) the proof of Lemma 1 gives \(p_v\ge1-\eta\), so \(B=(1-\eta)^{-1/2}\) and \(C=\sqrt{8/3}\,(1-\eta)^{-1/2}\); and still \(L/R\to0\) as \(R\to\infty\).

(b) There is no conflict with the known positive results (by Bourgain and Lewko a finite \(\psi_2\) system contains a Sidon subsystem of proportional size). For real scalars every level \(\{v:|v|=k\}\) is Sidon with constant \(1/\sqrt2\): for real \(a\) supported on level \(k\), fix \(\varepsilon_v=\operatorname{sign}a_v\) for \(|v|=k\) and average over the other signs; the average of \(\sum a_v\varphi_v\) is \(\sum|a_v|p_v^{1/2}\ge\frac1{\sqrt2}\sum|a_v|\). So \(\Phi_{M,\gamma}\) is a union of \(R\) Sidon systems with constant \(1/\sqrt2\), and for \(M\ge2\) the last level alone contains more than half of the functions. What cannot be bounded is the number of classes.

(c) For \(M\ge2\) the system has \(N<M^R\) functions. So for fixed \(\gamma\) the number of \(\gamma\)-Sidon classes needed for these \(N\)-element systems grows at least like \(\sqrt{\log N}/\log\log N\).

## 8. Computer check

Notation: \(q_L(n)\) is the probability that a simple random walk stays in \((-L,L)\) for \(n\) steps. The \(M\) walks \(W_c(v,\cdot)\) use disjoint sets of signs, so \(p_v=\prod_{c}q_L(\#\{\text{letters }c\text{ in }v\})\).

**8.1 Exact check from the literal definition** (integers only, all \(2^N\) sign vectors, all \(M^N\) colourings).

```python
from itertools import product
from fractions import Fraction
import numpy as np

def system(M, R, L):
    """rows = all 2^N sign vectors, columns = the functions X_v (literal definition, integers)"""
    T = [w for k in range(R) for w in product(range(M), repeat=k)]
    N = len(T); ix = {v: i for i, v in enumerate(T)}
    om = np.arange(2**N)
    eps = np.stack([1 - 2*((om >> i) & 1) for i in range(N)], 1).astype(np.int64)
    X = np.zeros_like(eps)
    for v in T:
        ok = np.ones(2**N, bool)                      # indicator of A_v
        for c in range(M):
            w = np.zeros(2**N, np.int64)              # W_c(v,j), j = 0..|v|
            for i, a in enumerate(v):
                if a == c: w += eps[:, ix[v[:i]]]
                ok &= abs(w) < L
        X[:, ix[v]] = eps[:, ix[v]] * ok
    return T, ix, X

def q(L, n):                                          # P(simple walk stays in (-L,L) for n steps)
    d = {0: 1}
    for _ in range(n):
        e = {}
        for s, m in d.items():
            for t in (s-1, s+1):
                if abs(t) < L: e[t] = e.get(t, 0) + m
        d = e
    return Fraction(sum(d.values()), 2**n)

def check(M, R, L):
    T, ix, X = system(M, R, L); N = len(T)
    G = X.T @ X                                       # exact Gram matrix times 2^N
    assert (G == np.diag(np.diag(G))).all()           # orthogonality
    assert (X.sum(0) == 0).all() and abs(X).max() == 1
    p = [Fraction(int(G[i, i]), 2**N) for i in range(N)]
    for v in T:                                       # p_v = prod_c q_L(number of letters c in v)
        r = Fraction(1)
        for c in range(M): r *= q(L, v.count(c))
        assert p[ix[v]] == r > 0
    sup = {}; worst = 0
    for chi in product(range(M), repeat=N):           # ALL colourings chi : T -> [M]
        v = ()
        for k in range(R): v += (chi[ix[v]],)         # follow the colours; v_k = v[:k] has colour v[k]
        c = max(range(M), key=v.count)
        S = tuple(ix[v[:k]] for k in range(R) if v[k] == c)
        if S not in sup: sup[S] = int(abs(X[:, S].sum(1)).max())
        assert all(chi[i] == c for i in S) and len(S)*M >= R and sup[S] <= L
        worst = max(worst, sup[S])
    print(f"M={M} R={R} L={L}: N={N}, {2**N} points, orthogonal, min p_v={min(p)}, "
          f"{M**N} colourings checked, largest sup norm {worst} <= L")

for par in [(1, 10, 3), (1, 14, 4), (2, 3, 2), (2, 4, 2), (2, 4, 3), (3, 3, 2)]:
    check(*par)
```

Output:

```text
M=1 R=10 L=3: N=10, 1024 points, orthogonal, min p_v=81/256, 1 colourings checked, largest sup norm 3 <= L
M=1 R=14 L=4: N=14, 16384 points, orthogonal, min p_v=239/512, 1 colourings checked, largest sup norm 4 <= L
M=2 R=3 L=2: N=7, 128 points, orthogonal, min p_v=1/2, 128 colourings checked, largest sup norm 2 <= L
M=2 R=4 L=2: N=15, 32768 points, orthogonal, min p_v=1/2, 32768 colourings checked, largest sup norm 2 <= L
M=2 R=4 L=3: N=15, 32768 points, orthogonal, min p_v=3/4, 32768 colourings checked, largest sup norm 3 <= L
M=3 R=3 L=2: N=13, 8192 points, orthogonal, min p_v=1/2, 1594323 colourings checked, largest sup norm 2 <= L
```

**8.2 Larger trees, exact.** \(X_vX_w\) depends only on the signs on two root paths, so the Gram matrix can be computed exactly pair by pair. Done for \((M,R,L)=(2,6,2),(2,7,3),(3,5,3),(4,4,2)\) (\(N=63,127,121,85\)) and, with all \(2^{21}\) sign vectors, for \((4,3,2)\) (\(N=21\)). Always: exact orthogonality, the product formula for \(p_v\), and largest value of \(|\sum_{v\in S_c}X_v|\) over all paths, colours and signs equal to \(L\).

**8.3 Concrete failures with \(B=\sqrt2\), \(C=4/\sqrt3\).** For every partition into \(M\) classes the argument of Proposition 6 gives a class with Sidon constant at most \(ML/m(M,R,L)\), where \(m(M,R,L)\) is the minimum over all letter sequences of \(\sum_{k<R}p_{v_k}^{1/2}\) (some colour gets at least \(1/M\) of this sum). The script computes this with exact \(p_v\) and square roots rounded down, so the bounds are rigorous. It also checks \(p_v\ge1/2\) for all \(v\), so \(B=\sqrt2\) and \(C=4/\sqrt3\) hold for these systems.

```python
from fractions import Fraction
from math import isqrt
U = 10**12                                    # square roots are rounded DOWN to multiples of 1/U

def qlist(L, n):                              # q_L(0), ..., q_L(n), exact
    d, out = {0: 1}, []
    for k in range(n + 1):
        out.append(Fraction(sum(d.values()), 2**k))
        e = {}
        for s, m in d.items():
            for t in (s-1, s+1):
                if abs(t) < L: e[t] = e.get(t, 0) + m
        d = e
    return out

def bound(M, R, L):
    q = qlist(L, R); rq = [isqrt(x.numerator*U*U//x.denominator) for x in q]
    layer, minp = {(0,)*M: 0}, Fraction(1)    # sorted letter counts -> least sum of sqrt(p) so far
    for k in range(R):
        new = {}
        for st, val in layer.items():
            p, r = Fraction(1), U
            for n in st: p *= q[n]; r = r*rq[n]//U
            minp = min(minp, p); val += r
            for c in range(M):
                t = list(st); t[c] += 1; t = tuple(sorted(t))
                if t not in new or val < new[t]: new[t] = val
        layer = new
    return minp, Fraction(M*L*U, min(layer.values()))

for M, g, R, L in [(1, "1/2", 7, 3), (1, "1/10", 171, 15), (2, "9/10", 10, 4), (2, "3/4", 12, 4),
                   (2, "1/2", 28, 6), (2, "1/4", 109, 12), (3, "3/4", 28, 6), (3, "1/2", 67, 10)]:
    minp, b = bound(M, R, L)
    assert minp >= Fraction(1, 2) and b < Fraction(g)
    print(f"M={M} gamma={g}: R={R} L={L} min p_v={float(minp):.4f} constant <= {float(b):.4f}")
```

Output:

```text
M=1 gamma=1/2: R=7 L=3 min p_v=0.5625 constant <= 0.4814
M=1 gamma=1/10: R=171 L=15 min p_v=0.5013 constant <= 0.0996
M=2 gamma=9/10: R=10 L=4 min p_v=0.6406 constant <= 0.8692
M=2 gamma=3/4: R=12 L=4 min p_v=0.5469 constant <= 0.7489
M=2 gamma=1/2: R=28 L=6 min p_v=0.5050 constant <= 0.4874
M=2 gamma=1/4: R=109 L=12 min p_v=0.5004 constant <= 0.2497
M=3 gamma=3/4: R=28 L=6 min p_v=0.5050 constant <= 0.7311
M=3 gamma=1/2: R=67 L=10 min p_v=0.5573 constant <= 0.4963
```

For example, the 4095 functions with \(M=2,R=12,L=4\) are orthonormal, bounded by \(\sqrt2\), satisfy \(\psi_2(4/\sqrt3)\), and in every partition into two classes one class has Sidon constant below \(3/4\).

**8.4 SAT check of the failure.** For \(M=2\) and \((R,L,\gamma)=(7,3,0.9),(10,4,0.9),(12,4,0.75)\) (\(N=127,1023,4095\), all \(p_v\ge1/2\)) I gave a SAT solver all sets \(S_c\) of Lemma 5 with \(\|\sum_{v\in S_c}p_v^{1/2}\varphi_v\|_\infty<\gamma\sum_{v\in S_c}p_v^{1/2}\) (sup norms computed by dynamic programming, not taken from the bound \(L\)). The question was whether some 2-colouring leaves none of them monochromatic. Answer in all three cases: unsatisfiable. So no partition into two \(\gamma\)-Sidon classes exists.

**8.5 Search that does not use the path argument** (floating-point LP/MILP, so numerical evidence and not proof). Sidon constants of classes were computed by linear and mixed-integer programming (HiGHS). All 2-partitions were searched with a SAT solver (CaDiCaL), using only bad coefficient vectors found by these programs (no sets \(S_c\) were put in). Largest possible value of the smaller of the two Sidon constants:

| \((M,R,L)\) | \(N\) | result |
|---|---|---|
| (2,4,2) | 15 | at least 1, less than 1.01 |
| (2,5,3) | 31 | at least 1 |
| (2,5,2) | 31 | at least 0.8284, less than 0.8285 |
| (2,6,2) | 63 | less than 0.83 |
| (2,7,2) | 127 | less than 0.75 |

In the last three systems the smallest \(p_v\) is below \(1/2\), so they illustrate the failure of partitions but are not bounded by \(\sqrt2\). Further searches of this kind (lower thresholds for (2,6,2) and (2,7,2), and the systems (2,6,3), (2,7,3), (3,5,2), (3,6,2)) were stopped unfinished and are not used.

**8.6 \(\psi_2\) constant** (numerical). For the systems \((1,12,5),(2,3,2),(2,4,2),(2,4,3),(3,3,2)\) I maximised \(\|\sum a_v\varphi_v\|_{\psi_2}/\|a\|_2\) by local ascent, with expectations over all sign vectors. Largest value found: 1.80, below \(4/\sqrt3\approx2.309\). The inequality of Lemma 3 (in the sharper form with \(\frac12\sum a_v^2/p_v\)) held in all 1500 random trials.

**8.7 The parameters of the theorem.** For \((M,\gamma)=(1,0.5),(2,1),(2,0.5),(3,1),(4,1),(5,0.75)\), with \(R,L\) as in Section 2, I followed the paths of 26 colourings each (20 hash-based, 6 structured). Always \(p_v\ge1/2\) on the path, \(|S_c|\ge R/M\), all sampled sums at most \(L\), and the resulting bound for the Sidon constant below \(\gamma\).

## 9. Rereading as a hostile referee

1. *Does \(\varphi_v\) secretly depend on the colouring?* No. The system is fixed first. The letters are part of the index \(v\), and Lemma 5 holds for all \(M^R\) letter sequences. The colouring only selects one of them.
2. *Is \(\varepsilon_v\) independent of \(A_v\)?* Yes. \(W_c(v,j)\) with \(j\le|v|\) only involves \(\varepsilon_{v|i}\) with \(i<|v|\).
3. *Why is the bound \(L\) and not \(L+1\)?* \(L\) is an integer by definition and the sums are integers, so \(|U|<L\) means \(|U|\le L-1\).
4. *The norms \(p_v^{1/2}\) differ from vertex to vertex.* The coefficients in Proposition 6 are therefore \(p_v^{1/2}\) and not 1. This costs only the factor \(\sqrt2\).
5. *Do the constants depend on \(M\) or \(\gamma\)?* No. Lemmas 2–4 use only \(p_v\ge1/2\).
6. *Real or complex scalars?* Lemma 4 covers complex coefficients. The vector that violates the Sidon inequality is real and nonnegative, so it works for both.
7. *Degenerate cases.* \(M=1\), empty classes and large \(\gamma\) are covered: always \(R\ge1\) and \(L\ge2\), and \(A_\emptyset=\Omega\).
8. *Non-disjoint unions* in Theorem 7 are reduced to disjoint ones by passing to subsystems.
9. *Correction made on rereading.* My first small examples had some \(p_v<1/2\), where the bound \(\sqrt2\) fails. Sections 8.3 and 8.4 now use only parameters with all \(p_v\ge1/2\), and 8.5 says where this is not so.

I found no gap.

Sources: I did not use the repository, git, or any web search, and I did not open the papers of Bourgain–Lewko or Pisier. The proof uses only \(\cosh x\le e^{x^2/2}\), Gaussian integrals, and the theorems of Tonelli and Hölder.

## 10. Verdict

**RECONSTRUCTED** (the statement is true; the finite and the infinite form are both proved, with \(B=\sqrt2\), \(C=4/\sqrt3\)).