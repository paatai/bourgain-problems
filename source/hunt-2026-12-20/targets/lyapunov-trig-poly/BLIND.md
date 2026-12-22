<!-- Blind reconstruction for P334. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-b0406a95-7672-573f-a04f-5170804d20f9) that saw only
the statement, not our proof; final message of 10:02 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

Independent decision of Statement A (cocycle over x -> Kx on the circle) and Statement B (cocycle over hyperbolic toral automorphisms). I worked alone: the repository was not opened, no search was made, no hints were asked for, no sub-agents were used. Numerical and symbolic checks were run in /tmp; they are not part of any proof. The copied statements were compared by script with the messages as I received them.

## 0. The statements, word for word

**Statement A.** Copied on Tuesday 22 December 2026, 08:45:29 UTC.

```text
Let K >= 2 be an integer and let f be a non-constant real trigonometric polynomial on T = R/Z, f(x) = sum_{|k| <= d} c_k e^{2 pi i k x}, c_{-k} = conj(c_k), d >= 1, c_d != 0. For a real number E put

    A_E(x) = [[E - f(x), -1], [1, 0]],   M_n(x) = A_E(K^{n-1}x) ... A_E(Kx) A_E(x),   L(E) = lim_{n -> infinity} (1/n) int_0^1 log ||M_n(x)|| dx.

(So L(E) is the Lyapunov exponent, with respect to Lebesgue measure, of the half-line Schroedinger operators with potential V_x(n) = f(K^n x). A coupling constant is part of f.)

Theorem.
(1) L(E) > 0 for every real E.
(2) inf_{E real} L(E) > 0. More generally, if F is a compact set of non-constant real trigonometric polynomials of degree at most D (compact in the finite-dimensional space of coefficients, and every element of F is non-constant), then inf { L_f(E) : f in F, E real } > 0.

Remark, for orientation: for general real-analytic non-constant f statement (1) is false (there are examples with L(0) = 0), so the proof must use that f is a trigonometric polynomial. For |E| large or f large the statement is classical.
```

**Statement B.** Copied on Tuesday 22 December 2026, 08:45 UTC.

```text
STATEMENT B. Let A in SL_2(Z) be hyperbolic (|trace| > 2), acting on T^2 = R^2/Z^2 with Lebesgue measure. For a real function f on T^2 let L(E) be the Lyapunov exponent of the Schroedinger cocycle over x -> Ax with matrices [[E - f(x), -1],[1, 0]], that is L(E) = lim (1/N) int log ||M_N(x)|| dx.
(B1) For A = [[2,1],[3,2]] (rows) and f(x) = 4 cos(2 pi x_1) cos(2 pi x_2): L(0) = 0.
(B2) For every hyperbolic A in SL_2(Z) with even trace there is a non-constant real trigonometric polynomial f on T^2 with L(0) = 0.
(B3) Only if you see it quickly: what happens for odd trace?

Report it as a separate section of your write-up with its own verdict line.
```

**Replacement of (B3).** Copied on Tuesday 22 December 2026, 08:51:25 UTC.

```text
Statement B3 is replaced by a definite statement (save it with the time, then decide true or false, with proof):
(B3) For every hyperbolic A in SL_2(Z) with odd trace there is a non-constant real trigonometric polynomial f on T^2 with L(0) = 0. In particular, for A = [[2,1],[1,1]] and V(x) = 2[cos 2 pi x_1 + cos 2 pi x_2 + cos 2 pi (2x_1 + x_2) + cos 2 pi (3x_1 + 2x_2)], the Lyapunov exponent of the cocycle [[E - V(x), -1],[1, 0]] over x -> Ax vanishes at E = 1.
Everything else is unchanged.
```

## 1. Answers

* **Statement A.** (1) is TRUE as stated. (2) is TRUE as stated, including the version for compact families. Complete proof in Part A. The proof of (2) is by compactness and gives no explicit lower bound.
* **Statement B.** (B1), (B2) and (B3) (the replacement text, both sentences) are TRUE. One explicit formula covers every trace with |trace| > 2, even or odd. Complete proof in Part B.

---

# PART A. PROOF OF (1) AND (2)

## A0. Plan

Suppose \(L(E)=0\).

1. (A2, A3) A relative entropy inequality gives probability measures \(\mu_x\) on \(P^1(\mathbb R)\), depending on \(x\in T\) only, with \(A(x)\mu_x=\mu_{Kx}\).
2. (A4, A5) Inverse branches of \(x\mapsto Kx\) contract like \(K^{-n}\) and the cocycle grows subexponentially. Therefore the holonomies along inverse branches are entire functions of the displacement \(t\in\mathbb C\), and \(\mu_x=h(x)\vartheta\) with one fixed measure \(\vartheta\) and an entire \(h:\mathbb C\to SL(2,\mathbb C)\).
3. (A6) If \(\vartheta\) has no dominant atom, this gives an invariant quadratic form with trigonometric polynomial coefficients. Degrees exclude it.
4. (A7) If \(\vartheta\) has a dominant atom, this gives a meromorphic 1-periodic solution \(z\) on all of \(\mathbb C\) of \(z(Kx)=E-f(x)-1/z(x)\). Because \(f\) is a trigonometric polynomial, \(z\) is a rational function of \(e^{2\pi i x}\), and exponents modulo \(K\) exclude it.

For (2), Step 1 is uniform in the cocycle. If \(L_{f_j}(E_j)\to0\) and \((f_j,E_j)\to(f,E)\), it gives measures \(\mu_x\) for the limit \((f,E)\). There \(L_f(E)>0\) by (1), and the \(\mu_x\) force the unstable Oseledets line to depend on \(x_0\) only. That line is again a solution as in Step 4, which is a contradiction.

## A1. Conventions and tools

**1.1 Cocycles.** \(T=\mathbb R/\mathbb Z\) carries Lebesgue measure \(dx\). For integrable \(G\)

\[ \int_T G(x)\,dx=\int_T\frac1K\sum_{Kx=y}G(x)\,dy,\qquad \int_T G(Kx)\,dx=\int_T G(x)\,dx. \tag{eq.1} \]

For continuous \(A:T\to SL(2,\mathbb R)\) put \(M_n(x)=A(K^{n-1}x)\cdots A(Kx)A(x)\), \(M_0=I\). Then

\[ M_{m+n}(x)=M_m(K^nx)\,M_n(x). \tag{eq.2} \]

Vectors carry the Euclidean norm and matrices the operator norm. For \(M\in SL(2,\mathbb C)\) we have \(\|M^{-1}\|=\|M\|\ge1\). Put \(L_n(A)=\frac1n\int_T\log\|M_n\|\,dx\ge0\). By (eq.1), (eq.2) the sequence \(nL_n\) is subadditive, so \(L(A)=\lim L_n(A)=\inf_n L_n(A)\ge0\).

For the cocycle of the statement write \(q(x)=E-f(x)\), so \(A(x)=A_E(x)=\begin{pmatrix}q(x)&-1\\1&0\end{pmatrix}\). Then \(f,q,A,M_n\) are entire 1-periodic functions of \(x\in\mathbb C\), real for real \(x\), and (eq.2) holds for complex \(x\).

**1.2 Projective line.** \(\mathbb P=P^1(\mathbb R)\) is the set of lines in \(\mathbb R^2\). The line of \((v_1,v_2)\) is identified with \(v_1/v_2\in\mathbb R\cup\{\infty\}\), and similarly \(P^1(\mathbb C)=\mathbb C\cup\{\infty\}\). So \(A(x)\cdot z=q(x)-1/z\). \(v_\xi\) is a unit vector in the line \(\xi\), and \(\sigma\) is the rotation invariant probability measure on \(\mathbb P\). For a measure \(\alpha\) and a map \(g\), \(g\alpha\) is the image measure.

For \(g\in SL(2,\mathbb R)\) the map \(\xi\mapsto g\xi\) has derivative \(\|gv_\xi\|^{-2}\) with respect to the angle (it is \(\det(gv,gv')/\|gv\|^2\) with \(v'\) the rotated unit vector). Hence for \(\alpha=p\,\sigma\)

\[ \frac{d(g\alpha)}{d\sigma}(g\xi)=p(\xi)\,\|gv_\xi\|^2. \tag{eq.3} \]

**1.3 Natural extension** (needed because \(x\mapsto Kx\) is not invertible). Let \(\hat T=\{\hat x=(x_0,x_{-1},x_{-2},\dots): x_{-i}\in T,\ Kx_{-i-1}=x_{-i}\}\), a compact abelian group with normalized Haar measure \(\hat m\), and

\[ \tau\hat x=(Kx_0,x_0,x_{-1},\dots),\qquad \hat x+t=(x_0+t,\ x_{-1}+t/K,\ x_{-2}+t/K^2,\dots)\quad(t\in\mathbb R). \]

\(\tau\) is a continuous group automorphism (its inverse deletes \(x_0\)), and \(\hat x\mapsto\hat x+t\) is a translation of the group.

* (N1) \(\tau\) and the translations preserve \(\hat m\). \(\hat x\mapsto x_{-n}\) is a continuous surjective homomorphism onto \(T\), so \(x_{-n}\) has distribution \(dx\).
* (N2) \((\tau^n\hat x)_{-n}=x_0\) and \(\tau^{-n}(\hat x+t)=\tau^{-n}\hat x+K^{-n}t\).
* (N3) \(\tau^N\), and hence \(\tau^{-N}\), is ergodic for every \(N\ge1\). Proof: every character of the closed subgroup \(\hat T\subset T^{\mathbb N}\) is the restriction of a character of \(T^{\mathbb N}\). As \(x_{-i}=K^{n-i}x_{-n}\) for \(i\le n\), it has the form \(\chi_p(\hat x)=e^{2\pi i k x_{-n}}\), \(p=k/K^n\in\mathbb Z[1/K]\). It depends only on \(p\), different \(p\) give different characters, and \(\chi_p\circ\tau=\chi_{Kp}\). If \(G\in L^2(\hat m)\) is \(\tau^N\)-invariant, its Fourier coefficients satisfy \(\hat G(K^Np)=\hat G(p)\). For \(p\ne0\) the numbers \(K^{Nj}p\), \(j\ge0\), are distinct, so Bessel's inequality gives \(\hat G(p)=0\). So \(G\) is constant.

**1.4 Theorems used, with hypotheses.**

* *Birkhoff:* for an ergodic measure preserving \(\theta\) and \(G\in L^1\), \(\frac1n\sum_{i<n}G\circ\theta^i\to\int G\) a.e. Used for \(\theta=\tau^{\pm N}\) on \((\hat T,\hat m)\), ergodic by (N3), and bounded \(G\).
* *Oseledets, two-sided, for \(SL(2,\mathbb R)\)* (used only for (2) and in Part B): let \(\theta\) be an invertible ergodic measure preserving map of a standard probability space \((\Omega,\mathbf P)\), \(\mathcal A:\Omega\to SL(2,\mathbb R)\) measurable, \(\log\|\mathcal A\|\in L^1\), \(\mathcal A^{(n)}(\omega)=\mathcal A(\theta^{n-1}\omega)\cdots\mathcal A(\omega)\), \(\mathcal A^{(-n)}(\omega)=\mathcal A^{(n)}(\theta^{-n}\omega)^{-1}\), and \(\lambda=\lim\frac1n\int\log\|\mathcal A^{(n)}\|\,d\mathbf P>0\). Then for a.e. \(\omega\) there are two different lines \(\ell^s(\omega),\ell^u(\omega)\), measurable in \(\omega\), with \(\mathcal A(\omega)\ell^{s,u}(\omega)=\ell^{s,u}(\theta\omega)\) and \(\lim_{n\to\pm\infty}\frac1n\log\|\mathcal A^{(n)}(\omega)v\|=\lambda\) for \(0\ne v\in\ell^u(\omega)\), \(=-\lambda\) for \(0\ne v\in\ell^s(\omega)\). Used for \(\Omega=\hat T\), \(\theta=\tau\), \(\mathcal A(\hat x)=A(x_0)\), which is bounded. Here \(\mathcal A^{(n)}(\hat x)=M_n(x_0)\), \(\mathcal A^{(-n)}(\hat x)=M_n(x_{-n})^{-1}\), and \(\lambda=L(A)\) by (N1).
* *Pinsker:* \(\|\alpha-\beta\|\le(2D(\alpha|\beta))^{1/2}\) for probability measures, where \(D(\alpha|\beta)=\int\log\frac{d\alpha}{d\beta}\,d\alpha\ge0\) and \(\|\cdot\|\) is total variation (the \(L^1\) norm of densities).
* Standard analysis: Fekete, Jensen, Fubini, weak-* compactness of probability measures on compact metric spaces, disintegration, Stone-Weierstrass, Bessel; Weierstrass' theorem on limits of holomorphic functions, the identity theorem, the argument principle, the maximum principle, Riemann's removable singularity theorem, and "meromorphic on the sphere = rational".

## A2. An entropy inequality

In A2 and A3, \(A:T\to SL(2,\mathbb R)\) is any continuous map. Let \(P_A(x,\xi)=(Kx,A(x)\xi)\) on \(T\times\mathbb P\) and \(m_0=dx\otimes\sigma\).

A probability measure \(\nu\) on \(T\times\mathbb P\) is called *nice* if its first marginal is \(dx\) and its density with respect to \(m_0\) lies between two positive constants. Write \(\nu=\int\nu_x\,dx\) for its disintegration. Put \(S(\alpha)=-\int\log\frac{d\alpha}{d\sigma}\,d\alpha\) for \(\alpha\) on \(\mathbb P\), and \(S(\nu)=\int_TS(\nu_x)\,dx=-\int\log\frac{d\nu}{dm_0}\,d\nu\). By Jensen \(S\le0\), and \(S(m_0)=0\). By (eq.1)

\[ (P_A\nu)_y=\frac1K\sum_{Kx=y}A(x)\nu_x, \tag{eq.4} \]

and \(P_A\nu\) is nice by (eq.3).

**Lemma 1.** For nice \(\nu\):
\[ \int_TD\big(A(x)\nu_x\,\big|\,(P_A\nu)_{Kx}\big)dx=S(P_A\nu)-S(\nu)+2\int\log\|A(x)v_\xi\|\,d\nu(x,\xi). \]

*Proof.* Fix \(y\) and let \(\beta=(P_A\nu)_y\), by (eq.4) the mean of the \(K\) measures \(\alpha_x=A(x)\nu_x\), \(Kx=y\). Then
\[ \frac1K\sum_{Kx=y}D(\alpha_x|\beta)=\frac1K\sum_{Kx=y}\int\log\frac{d\alpha_x}{d\sigma}d\alpha_x-\int\log\frac{d\beta}{d\sigma}d\beta=S(\beta)-\frac1K\sum_{Kx=y}S(\alpha_x). \]
Integrate over \(y\) and use (eq.1): the left side of the lemma equals \(S(P_A\nu)-\int_TS(A(x)\nu_x)dx\). By (eq.3), \(S(A(x)\nu_x)=S(\nu_x)-2\int\log\|A(x)v_\xi\|d\nu_x(\xi)\). ∎

**Lemma 2.** For \(n\ge2\) let \(\mu^{(n)}=\frac1n\sum_{j=0}^{n-1}P_A^j m_0\) and \(\eta_n=\frac1n\log n+(1-\frac1n)\log\frac n{n-1}\to0\). Then

(a) \(0\le\int\log\|A(x)v_\xi\|\,d\mu^{(n)}\le L_n(A)\);

(b) \(\int_T\|A(x)\mu^{(n)}_x-\mu^{(n)}_{Kx}\|\,dx\le\big(4L_n(A)+2\eta_n\big)^{1/2}+\frac2n\).

*Proof.* (a) \(P_A^j(x,\xi)=(K^jx,M_j(x)\xi)\) and \(\|A(K^jx)v_{M_j(x)\xi}\|=\|M_{j+1}(x)v_\xi\|/\|M_j(x)v_\xi\|\). The integral telescopes to \(\frac1n\int_T\int_{\mathbb P}\log\|M_n(x)v_\xi\|\,d\sigma(\xi)dx\le L_n(A)\). It is \(\ge0\), because for \(g\in SL(2,\mathbb R)\) Jensen gives \(-2\int\log\|gv_\xi\|d\sigma\le\log\int\|gv_\xi\|^{-2}d\sigma=\log1=0\), as \(\|gv_\xi\|^{-2}\) is the derivative of a diffeomorphism of the circle \(\mathbb P\).

(b) Let \(\rho_j=P_A^jm_0\) (nice) and \(m'=\frac1{n-1}\sum_{j=1}^{n-1}\rho_j\). Then \(\mu^{(n)}=\frac1n\rho_0+(1-\frac1n)m'\) and \(P_A\mu^{(n)}=\frac1n\rho_n+(1-\frac1n)m'\). For nice \(\nu',\nu''\) and \(0<s<1\)
\[ sS(\nu')+(1-s)S(\nu'')\le S(s\nu'+(1-s)\nu'')\le sS(\nu')+(1-s)S(\nu'')+s\log\tfrac1s+(1-s)\log\tfrac1{1-s}. \]
The left inequality is concavity of \(-u\log u\). The right one holds because the density of the mixture is at least \(s\) times that of \(\nu'\) and at least \(1-s\) times that of \(\nu''\). Hence \(S(P_A\mu^{(n)})-S(\mu^{(n)})\le\frac1n(S(\rho_n)-S(\rho_0))+\eta_n\le\eta_n\), since \(S(\rho_n)\le0=S(\rho_0)\). Lemma 1 and (a) give \(\int_TD(A(x)\mu^{(n)}_x|(P_A\mu^{(n)})_{Kx})dx\le\eta_n+2L_n(A)\). By Pinsker and Cauchy-Schwarz \(\int_T\|A(x)\mu^{(n)}_x-(P_A\mu^{(n)})_{Kx}\|dx\le(4L_n+2\eta_n)^{1/2}\). Finally \(\int_T\|(P_A\mu^{(n)})_{Kx}-\mu^{(n)}_{Kx}\|dx=\|P_A\mu^{(n)}-\mu^{(n)}\|=\frac1n\|\rho_n-\rho_0\|\le\frac2n\). ∎

(This is an elementary, quantitative form of Ledrappier's invariance principle for this situation; nothing is quoted from the literature.)

## A3. Limit measures

**Proposition 3.** Let \(A_j,A:T\to SL(2,\mathbb R)\) be continuous, \(A_j\to A\) uniformly, \(L(A_j)\to0\). Then there is a measurable family \((\mu_x)_{x\in T}\) of probability measures on \(\mathbb P\) with

\[ A(x)\mu_x=\mu_{Kx}\quad\text{for a.e. }x, \tag{eq.5} \]
\[ \int_T\int_{\mathbb P}\log\|A(x)v_\xi\|\,d\mu_x(\xi)\,dx=0. \tag{eq.6} \]

If \(A_j=A\) for all \(j\), then \(\mu=\int\mu_x\,dx\) can be chosen as a weak-* limit of \(\mu^{(n_i)}\) (built from \(A\)) for some \(n_i\to\infty\).

*Proof.* Since \(L_n(A_j)\to L(A_j)\) as \(n\to\infty\), there are \(n_j\ge j\) with \(L_{n_j}(A_j)\le L(A_j)+1/j\to0\). Let \(\mu^j\) be the measure \(\mu^{(n_j)}\) of Lemma 2 for the cocycle \(A_j\). Pass to a weak-* convergent subsequence \(\mu^j\to\mu\). Its first marginal is \(dx\); let \(\mu=\int\mu_xdx\). For \(G\in C(T)\), \(\psi\in C(\mathbb P)\), Lemma 2(b) gives
\[ \int G(x)\psi(A_j(x)\xi)\,d\mu^j(x,\xi)-\int_TG(x)\int\psi\,d\mu^j_{Kx}\,dx\longrightarrow0 . \]
The first integrand converges uniformly to \(G(x)\psi(A(x)\xi)\), so the first integral tends to \(\int G(x)\psi(A(x)\xi)d\mu\). By (eq.1) the second integral is \(\int G_1(y)\psi(\xi)\,d\mu^j(y,\xi)\) with the continuous function \(G_1(y)=\frac1K\sum_{Kx=y}G(x)\). It tends to \(\int G_1\psi\,d\mu=\int_TG(x)\int\psi\,d\mu_{Kx}\,dx\). As \(G,\psi\) are arbitrary, (eq.5) follows. (eq.6) follows from Lemma 2(a), because \(\log\|A_j(x)v_\xi\|\to\log\|A(x)v_\xi\|\) uniformly. ∎

## A4. Growth along inverse branches

From here on \(A=A_E\) is the cocycle of the statement. For \(t\in\mathbb C\) the point \(x_{-n}+K^{-n}t\) lies in \(\mathbb C/\mathbb Z\).

**Lemma 4.** Let \(L=L(A)\). For \(\hat m\)-a.e. \(\hat x\) and all \(R>0\)
\[ \limsup_{n\to\infty}\frac1n\log\sup_{t\in\mathbb C,|t|\le R}\|M_n(x_{-n}+K^{-n}t)\|\le L . \]

*Proof.* Let \(\varepsilon>0\), \(R>0\), and choose \(N\) with \(L_N(A)\le L+\varepsilon\). The function \((x,s)\mapsto\log\|M_N(x+s)\|\ge0\) is continuous on the compact set \(T\times\{|s|\le R\}\), so there is \(\kappa>0\) with \(\log\|M_N(x+s)\|\le\log\|M_N(x)\|+N\varepsilon\) for \(x\in T\), \(|s|\le\kappa\). Let \(n=\ell N+r\), \(0\le r<N\). By (eq.2)
\[ M_n(x_{-n}+K^{-n}t)=M_N(x_{-N}+K^{-N}t)\,M_N(x_{-2N}+K^{-2N}t)\cdots M_N(x_{-\ell N}+K^{-\ell N}t)\;M_r(x_{-n}+K^{-n}t). \]
For \(|t|\le R\) all but a bounded number of the factors \(M_N\) have \(K^{-jN}|t|\le\kappa\), and the exceptional factors and \(M_r\) are bounded by a constant. So
\[ \log\|M_n(x_{-n}+K^{-n}t)\|\le C(N,R,\kappa)+\sum_{j=1}^{\ell}\log\|M_N(x_{-jN})\|+\ell N\varepsilon . \]
By Birkhoff for \(\tau^{-N}\), \(\frac1\ell\sum_{j\le\ell}\log\|M_N(x_{-jN})\|\to NL_N(A)\le N(L+\varepsilon)\) a.e. So the limsup is \(\le L+2\varepsilon\) a.e. Let \(\varepsilon\) and \(R\) run through sequences. ∎

## A5. Zero exponent: an entire family of measures

**Lemma 5.** Let \(L(A)=0\). For \(\hat m\)-a.e. \(\hat x\) the matrices \(H_n(\hat x;t)=M_n(x_{-n}+K^{-n}t)\,M_n(x_{-n})^{-1}\) converge, uniformly for \(t\) in compact subsets of \(\mathbb C\), to an entire function \(H(\hat x;\cdot):\mathbb C\to SL(2,\mathbb C)\) which is real for real \(t\).

*Proof.* Write \(M=M_n(x_{-n})\). By (eq.2) with one step split off on the right,
\[ H_{n+1}(t)=H_n(t)\,\big(I+MB_n(t)M^{-1}\big),\quad B_n(t)=\big(A(x_{-n-1}+K^{-n-1}t)-A(x_{-n-1})\big)A(x_{-n-1})^{-1}, \]
and \(\|B_n(t)\|\le C_RK^{-n}\) for \(|t|\le R\). By Lemma 4, for a.e. \(\hat x\), \(\|M\|=\|M^{-1}\|\le C(\hat x)K^{n/4}\). So \(\|MB_nM^{-1}\|\le C(\hat x)^2C_RK^{-n/2}\) is summable, and the product converges uniformly on \(|t|\le R\). Limits of entire functions are entire, and \(\det=1\) is preserved. ∎

**Proposition 6.** Let \(L(A)=0\) and let \(\mu=\lim\mu^{(n_i)}\) be as in the last sentence of Proposition 3. For every \(t\in\mathbb R\): \(\mu_{x_0+t}=H(\hat x;t)\mu_{x_0}\) for \(\hat m\)-a.e. \(\hat x\).

*Proof.* *Step 1 (lifting).* On \(\hat T\times\mathbb P\) let \(\hat P(\hat x,\xi)=(\tau\hat x,A(x_0)\xi)\), and let \(\hat\mu^{(n)}\) have first marginal \(\hat m\) and disintegration \(\hat\mu^{(n)}_{\hat x}=\frac1n\sum_{j=0}^{n-1}M_j(x_{-j})\sigma\). Since \(x_{-j}\) has distribution \(dx\) and \(x_0=K^jx_{-j}\), the map \((\hat x,\xi)\mapsto(x_0,\xi)\) sends the \(j\)-th summand to \(P_A^jm_0\), so \(\hat\mu^{(n)}\) projects to \(\mu^{(n)}\). Since \((\tau\hat x)_{-j-1}=x_{-j}\), \(\hat P\hat\mu^{(n)}\) has disintegration \(\frac1n\sum_{j=1}^nM_j(x_{-j})\sigma\), so \(\|\hat P\hat\mu^{(n)}-\hat\mu^{(n)}\|\le2/n\). Hence every weak-* limit point of \(\hat\mu^{(n_i)}\) is \(\hat P\)-invariant and projects to \(\mu\).

The measure \(\hat\mu:=\int\delta_{\hat x}\otimes\mu_{x_0}\,d\hat m\) is also \(\hat P\)-invariant, by (eq.5), and projects to \(\mu\). There is only one such measure. If \(\hat\nu\) is \(\hat P\)-invariant and projects to \(\mu\), then for \(\varphi\in C(T\times\mathbb P)\) and \(n\ge0\)
\[ \int\varphi(x_{-n},\xi)\,d\hat\nu=\int\varphi\big((\tau^n\hat x)_{-n},M_n(x_0)\xi\big)d\hat\nu=\int\varphi(x,M_n(x)\xi)\,d\mu(x,\xi), \]
and the functions \(\varphi(x_{-n},\xi)\), \(n\ge0\), form an algebra (as \(x_{-n}=K^{n'-n}x_{-n'}\) for \(n'\ge n\)) that contains the constants and separates points. By Stone-Weierstrass it is dense in \(C(\hat T\times\mathbb P)\). Therefore \(\hat\mu^{(n_i)}\to\hat\mu\) weak-*.

All these measures have first marginal \(\hat m\). So the convergence also holds for bounded \(\Psi(\hat x,\xi)\) that are measurable in \(\hat x\) and continuous in \(\xi\): approximate the map \(\hat x\mapsto\Psi(\hat x,\cdot)\in C(\mathbb P)\) in \(L^1(\hat m;C(\mathbb P))\) by continuous maps.

*Step 2.* Fix \(t\in\mathbb R\), \(G\in C(\hat T)\), \(\psi\in C(\mathbb P)\). As \((\hat x+t)_{-j}=x_{-j}+K^{-j}t\), we have \(M_j((\hat x+t)_{-j})=H_j(\hat x;t)M_j(x_{-j})\), so
\[ \int\psi\,d\hat\mu^{(n)}_{\hat x+t}=\frac1n\sum_{j=0}^{n-1}\int\psi\big(H_j(\hat x;t)\xi\big)\,d\big(M_j(x_{-j})\sigma\big)(\xi). \]
For a.e. \(\hat x\), \(H_j(\hat x;t)\to H(\hat x;t)\) in \(SL(2,\mathbb R)\), hence \(\sup_\xi|\psi(H_j(\hat x;t)\xi)-\psi(H(\hat x;t)\xi)|\to0\). By dominated convergence for the Cesàro means,
\[ \int G(\hat x)\int\psi\,d\hat\mu^{(n)}_{\hat x+t}\,d\hat m-\int G(\hat x)\int\psi(H(\hat x;t)\xi)\,d\hat\mu^{(n)}_{\hat x}(\xi)\,d\hat m\to0 . \]
Let \(n=n_i\to\infty\). The first integral equals \(\int G(\hat x-t)\int\psi d\hat\mu^{(n)}_{\hat x}d\hat m\) and tends to \(\int G(\hat x-t)\int\psi d\mu_{x_0}d\hat m=\int G(\hat x)\int\psi d\mu_{x_0+t}d\hat m\). The second tends to \(\int G(\hat x)\int\psi(H(\hat x;t)\xi)d\mu_{x_0}(\xi)d\hat m\) by the last remark of Step 1. \(G,\psi\) are arbitrary. ∎

**Proposition 7.** Let \(L(A)=0\). There are an entire \(h:\mathbb C\to SL(2,\mathbb C)\), real on \(\mathbb R\), and a probability measure \(\vartheta\) on \(\mathbb P\) such that \(\tilde\mu_x:=h(x)\vartheta\) satisfies, for **all** \(x\in\mathbb R\),
\[ \tilde\mu_{x+1}=\tilde\mu_x,\qquad A(x)\tilde\mu_x=\tilde\mu_{Kx}. \tag{eq.7} \]

*Proof.* By Proposition 6 and Fubini there is \(\hat x\) for which \(H(\hat x;\cdot)\) exists and \(\mu_{x_0+t}=H(\hat x;t)\mu_{x_0}\) for a.e. \(t\in\mathbb R\). Fix it, choose a real representative of \(x_0\), and put \(h(x)=H(\hat x;x-x_0)\), \(\vartheta=\mu_{x_0}\). Then \(x\mapsto\tilde\mu_x\) is weak-* continuous on \(\mathbb R\), and \(\tilde\mu_x=\mu_{x\bmod1}\) for a.e. \(x\). So (eq.7) holds for a.e. \(x\) (use (eq.5)), and by continuity for all \(x\). ∎

## A6. Quadratic forms

**Lemma 8.** For a probability measure \(\vartheta\) on \(\mathbb P\) exactly one of the following holds. (I) Exactly one point has mass \(\ge1/2\). (II) \(\vartheta=\frac12(\delta_{\xi_1}+\delta_{\xi_2})\), \(\xi_1\ne\xi_2\). (III) Every point has mass \(<1/2\).
In case (III) the function \(\Phi_\vartheta(S)=\int\log(v_\xi^\top Sv_\xi)\,d\vartheta(\xi)\) on the set \(\mathcal S\) of real symmetric positive definite matrices of determinant 1 has exactly one minimum point \(S(\vartheta)\), and \(S(g\vartheta)=g^{-\top}S(\vartheta)g^{-1}\) for \(g\in SL(2,\mathbb R)\).

*Proof.* The trichotomy is clear. Let \(D_s=\mathrm{diag}(e^s,e^{-s})\). For \(g\in SL(2,\mathbb R)\) and \(\alpha=(gv_\xi)_1^2\), \(\beta=(gv_\xi)_2^2\), the function \(s\mapsto\Phi_\vartheta(g^\top D_sg)=\int\log(\alpha e^s+\beta e^{-s})d\vartheta\) is convex with second derivative \(\int4\alpha\beta(\alpha e^s+\beta e^{-s})^{-2}d\vartheta\).

*Uniqueness.* Different \(S,S'\in\mathcal S\) can be written \(S=g^\top g\), \(S'=g^\top D_\ell g\) with \(g\in SL(2,\mathbb R)\), \(\ell>0\) (take \(g=RS^{1/2}\) with \(R\in SO(2)\) diagonalizing \(S^{-1/2}S'S^{-1/2}\)). If both were minimum points, the convex function would be constant on \([0,\ell]\), so \(\alpha\beta=0\) \(\vartheta\)-a.e. Then \(\vartheta\) is carried by two points and one of them has mass \(\ge1/2\), a contradiction.

*Existence.* \(\inf\Phi_\vartheta\le\Phi_\vartheta(I)=0\). Let \(S_i\) be a minimizing sequence with \(\Phi_\vartheta(S_i)\le1\). If it has a bounded subsequence, a limit point lies in \(\mathcal S\) and is a minimum point. Otherwise, along a subsequence, \(S_i=R_i^\top D_{s_i}R_i\) with \(R_i\in SO(2)\), \(R_i\to R\), \(s_i\to\infty\). By convexity \(\Phi_\vartheta(R_i^\top D_sR_i)\le\max(\Phi_\vartheta(I),\Phi_\vartheta(S_i))\le1\) for \(0\le s\le s_i\), so \(\Phi_\vartheta(R^\top D_sR)\le1\) for all \(s\ge0\). With \(\alpha=(Rv_\xi)_1^2\) we have \(\alpha e^s+(1-\alpha)e^{-s}\ge e^{-s}\) always, and \(\ge\eta e^s\) where \(\alpha\ge\eta\). So \(\Phi_\vartheta(R^\top D_sR)\ge(s+\log\eta)\,\vartheta(\alpha\ge\eta)-s\,\vartheta(\alpha<\eta)\). As \(\eta\to0\), \(\vartheta(\alpha<\eta)\) tends to the mass of the single point \(\{\alpha=0\}\), which is \(<1/2\). Fix \(\eta\) with \(\vartheta(\alpha<\eta)<1/2\): the right side tends to \(\infty\) as \(s\to\infty\), a contradiction.

*Equivariance.* \(\Phi_{g\vartheta}(S)=\Phi_\vartheta(g^\top Sg)-2\int\log\|gv_\xi\|d\vartheta\). ∎

**Lemma 9.** Let \(h:\mathbb C\to SL(2,\mathbb C)\) be entire, \(S_0\) symmetric, \(S(x)=h(x)^{-\top}S_0h(x)^{-1}\), and suppose that for real \(x\), with constant signs \(\varepsilon_1,\varepsilon\in\{1,-1\}\),
\[ S(x+1)=\varepsilon_1S(x),\qquad S(Kx)=\varepsilon\,A(x)^{-\top}S(x)A(x)^{-1}. \tag{eq.8} \]
Then the entries of \(S\) are finite sums \(\sum_ks_kv^k\) in \(v=e^{\pi ix}\).

*Proof.* \(S\) is entire, so (eq.8) holds on \(\mathbb C\) and \(S(x+2)=S(x)\). Let \(s(y)=\sup_{|\mathrm{Im}\,x|\le y}\|S(x)\|<\infty\). As \(\|A(x)^{-1}\|=\|A(x)\|\le C_0e^{2\pi d|\mathrm{Im}x|}\), (eq.8) gives \(s(Ky)\le C_0^2e^{4\pi dy}s(y)\). Iterating, \(s(K^n)\le s(1)C_0^{2n}\exp(4\pi dK^n/(K-1))\), so \(s(y)\le e^{C(1+y)}\) for \(y\ge0\). The Fourier coefficients \(\hat S_k=\frac12\int_0^2S(x+iy)e^{-\pi ik(x+iy)}dx\) do not depend on \(y\in\mathbb R\), and \(\|\hat S_k\|\le s(|y|)e^{\pi ky}\). Let \(y\to-\infty\) if \(k>0\) and \(y\to+\infty\) if \(k<0\): \(\hat S_k=0\) as soon as \(\pi|k|>C\). ∎

**Lemma 10.** Let \(\mathcal R\) be the ring of functions \(g(x)=\sum_{|k|\le m}g_kv^k\), \(v=e^{\pi ix}\), \(g_{-k}=\overline{g_k}\). Let \(q\in\mathcal R\) be non-constant and \(\varepsilon,\delta\in\{1,-1\}\). There are no \(a,b\in\mathcal R\) with
\[ \begin{aligned} &\text{(i)}\ \ \varepsilon a(x)a(Kx)-b(x)^2=\delta,\qquad \text{(ii)}\ \ b(x)+\varepsilon b(Kx)=-\varepsilon q(x)a(Kx),\\ &\text{(iii)}\ \ a(x)=\varepsilon\big[q(x)^2a(Kx)+2q(x)b(Kx)+\varepsilon a(K^2x)\big].\end{aligned} \tag{eq.9} \]

*Proof.* Suppose \(a,b\) exist.

*\(a\) constant.* Then \(b^2\) is constant by (i), so \(b\) is constant. If \(a\ne0\), (ii) makes \(q\) constant, a contradiction. If \(a=0\), then \(b\ne0\) by (i), and (iii) reads \(0=2\varepsilon qb\), so \(q=0\), a contradiction.

*\(a\) of degree \(\alpha\ge1\).* The coefficient of \(v^{(K+1)\alpha}\) in \(a(x)a(Kx)\) is \(a_\alpha^2\ne0\). By (i) \(b\) has degree \((K+1)\alpha/2\), so the exponents of \(b\) lie in an interval of length \((K+1)\alpha<2K\alpha\). Let \(g^{[i]}\) be the part of \(g\) with exponents \(\equiv i\) mod \(K\). For \(i\not\equiv0\), (ii) gives \(b^{[i]}(x)=-\varepsilon q^{[i]}(x)a(Kx)\). If \(q^{[i]}\ne0\), then on the right the highest and the lowest exponent differ by at least \(2K\alpha\), which is impossible. So \(q^{[i]}=b^{[i]}=0\) for all \(i\not\equiv0\), that is \(q(x)=q_1(Kx)\), \(b(x)=b_1(Kx)\) with \(q_1,b_1\in\mathcal R\). By (i) \(a(x)a(Kx)\) has only exponents divisible by \(K\), so \(a^{[i]}(x)a(Kx)=0\) for \(i\not\equiv0\), and \(a(x)=a_1(Kx)\) with \(a_1\in\mathcal R\) of degree \(\alpha/K\). Writing \(x\) for \(Kx\) we see that \(a_1,b_1,q_1\) satisfy (eq.9), and \(q_1\) is non-constant. Repeating this, \(\alpha/K^m\) is a positive integer for every \(m\), a contradiction. ∎

## A7. The Riccati equation

**Proposition 11.** Let \(f\) be a non-constant real trigonometric polynomial and \(E\in\mathbb R\). There is no holomorphic map \(z:\mathbb C\to\mathbb C\cup\{\infty\}\) (that is, a meromorphic function or the constant \(\infty\)) with
\[ z(x+1)=z(x),\qquad z(Kx)=E-f(x)-1/z(x)\qquad(x\in\mathbb C). \tag{eq.10} \]

*Proof.* Suppose \(z\) exists.

*Step 1.* \(z(x)=Z(w)\), \(w=e^{2\pi ix}\), with \(Z:\mathbb C\setminus\{0\}\to\mathbb C\cup\{\infty\}\) holomorphic. With \(F(w)=\sum_{|k|\le d}c_kw^k\)
\[ Z(w^K)=E-F(w)-1/Z(w)\qquad(w\ne0). \tag{eq.11} \]
\(Z\equiv0\) would give \(Z\equiv\infty\), and \(Z\equiv\infty\) would give finite values. So \(Z\) is a meromorphic function, \(Z\not\equiv0\).

*Step 2: \(Z\) is meromorphic at \(\infty\).* As \(c_d\ne0\), there is \(R_0>1\) with \(|F(w)|\ge|E|+4\) for \(|w|\ge R_0\). By (eq.11)
\[ |w|\ge R_0,\ |Z(w)|\ge1\ \Longrightarrow\ |Z(w^K)|\ge|F(w)|-|E|-1\ge3 \tag{eq.12} \]
(\(Z(w)=\infty\) is allowed). Fix \(\rho>R_0\) and let \(\Gamma_i=\{|w|=\rho^{K^i}\}\), \(i\ge0\). Then \(w\mapsto w^K\) maps \(\Gamma_i\) onto \(\Gamma_{i+1}\). Let \(W_i\) be the winding number of \(Z\) around 0 along \(\Gamma_i\), if \(Z\) has no zeros and poles on \(\Gamma_i\). The function \(w^dF(w)\) is a polynomial of degree \(2d\) with all zeros in \(|w|<R_0\), so \(F\) has winding number \(2d-d=d\) along every \(\Gamma_i\).

*Case (α): \(|Z|\le1\) on \(\Gamma_i\) for all \(i\ge0\).* For \(w\in\Gamma_i\), \(1/Z(w)=E-F(w)-Z(w^K)=-F(w)(1+u)\) with \(|u|\le\frac{|E|+1}{|E|+4}<1\). So \(Z\) has no zeros or poles on \(\Gamma_i\) and \(W_i=-d\) for all \(i\ge0\).

*Case (β): \(|Z(w_1)|>1\) for some \(w_1\in\Gamma_{i_1}\).* By continuity \(|Z|>1\) on an arc of \(\Gamma_{i_1}\). For large \(j\) every \(w\in\Gamma_{i_1+j}\) has a \(K^j\)-th root in this arc, and (eq.12), applied \(j\) times, gives \(|Z(w)|\ge3\). So there is \(i_2\) with \(|Z|\ge3\) on \(\Gamma_i\) for \(i\ge i_2\). For \(i\ge i_2\), \(w\in\Gamma_i\): \(Z(w^K)=-F(w)(1+u)\) with \(|u|\le\frac{|E|+1}{|E|+4}<1\). So \(Z\) has no zeros or poles on \(\Gamma_{i+1}\). When \(w\) runs once through \(\Gamma_i\), \(w^K\) runs \(K\) times through \(\Gamma_{i+1}\). Hence \(KW_{i+1}=d\) for all \(i\ge i_2\).

In both cases there is \(i_3\) such that for all \(i\ge i_3\) there are no zeros or poles on \(\Gamma_i\) and \(W_{i+1}=W_i\). Let \(\mathcal A_i\) be the open annulus between \(\Gamma_i\) and \(\Gamma_{i+1}\), and let \(N^0_i,N^\infty_i\) be the numbers of zeros and poles of \(Z\) in \(\mathcal A_i\), with multiplicity. The argument principle gives \(N_i^0-N_i^\infty=W_{i+1}-W_i=0\) for \(i\ge i_3\). The map \(w\mapsto w^K\) is an unramified \(K\)-fold covering \(\mathcal A_i\to\mathcal A_{i+1}\), so \(Z(w^K)\) has \(KN_{i+1}^\infty\) poles in \(\mathcal A_i\). By (eq.11) these are exactly the zeros of \(Z\) in \(\mathcal A_i\), with the same multiplicities. Hence \(N_i^\infty=N_i^0=KN_{i+1}^\infty\) for \(i\ge i_3\). So \(N_i^\infty=K^jN_{i+j}^\infty\) for all \(j\ge0\). The integer \(N_i^\infty\) is divisible by every \(K^j\), so \(N_i^\infty=N_i^0=0\) for \(i\ge i_3\).

So \(Z\) has no zeros and no poles in \(|w|\ge\rho^{K^{i_3}}\). By the maximum principle on the annuli, \(|Z|\le1\) there in case (α) and \(|1/Z|\le1/3\) there in case (β). By Riemann's theorem \(Z\) or \(1/Z\) is holomorphic at \(\infty\).

*Step 3: \(Z\) is rational.* \(Z(1/w)\) satisfies (eq.11) with \(F(1/w)\) in place of \(F(w)\), and the leading coefficient of \(F(1/w)\) is \(c_{-d}=\overline{c_d}\ne0\). By Step 2, \(Z\) is meromorphic at \(0\) as well, so \(Z\) is meromorphic on the sphere, hence rational.

*Step 4: algebra.* Let \(\Lambda=\mathbb C[w,w^{-1}]\), a principal ideal domain with units \(\gamma w^j\) (\(\gamma\ne0\), \(j\in\mathbb Z\)). Write \(Z=P/Q\) with coprime \(P,Q\in\Lambda\setminus\{0\}\). After multiplying both by a monomial, \(Q\) is a polynomial in \(w\) with \(Q(0)\ne0\). Let \(\varrho=\deg Q\) and \(G=E-F\in\Lambda\). (eq.11) reads
\[ P(w)P(w^K)+Q(w)Q(w^K)=G(w)P(w)Q(w^K). \]
\(P(w^K)\) and \(Q(w^K)\) are coprime too (substitute \(w^K\) in \(UP+VQ=1\)). So \(P(w)\) divides \(Q(w^K)\) and \(Q(w^K)\) divides \(P(w)\), that is \(P(w)=\gamma w^jQ(w^K)\). Insert this and divide by \(\gamma w^jQ(w^K)\):
\[ \gamma w^{jK}Q(w^{K^2})+\gamma^{-1}w^{-j}Q(w)=G(w)\,Q(w^K). \tag{eq.13} \]

*Claim: \(\varrho=0\).* Suppose \(\varrho\ge1\). Let \(g^{[i]}\) be the part of \(g\in\Lambda\) with exponents \(\equiv i\) mod \(K\), and let the width of \(g\ne0\) be its highest minus its lowest exponent; widths add under multiplication. For \(i\not\equiv0\), (eq.13) gives \(\gamma^{-1}(w^{-j}Q)^{[i]}=G^{[i]}(w)\,Q(w^K)\). If \(G^{[i]}\ne0\), the right side has width \(\ge K\varrho>\varrho\), but the left side has width \(\le\varrho\). So \(G^{[i]}=0\) and \((w^{-j}Q)^{[i]}=0\) for all \(i\not\equiv0\). Hence \(G(w)=G_1(w^K)\), and \(w^{-j}Q(w)\) has only exponents divisible by \(K\). As \(Q(0)\ne0\), \(j=Kj_1\) and \(Q(w)=Q_1(w^K)\) with \(Q_1(0)\ne0\), \(\deg Q_1=\varrho/K\). Inserting this in (eq.13) and writing \(w\) for \(w^K\) gives (eq.13) for \((Q_1,j_1,G_1)\) with the same \(\gamma\). Repeating this, \(\varrho/K^m\) is a positive integer for every \(m\), a contradiction.

So \(Q\) is constant and \(G(w)=\gamma w^{jK}+\gamma^{-1}w^{-j}\). But \(G=E-F\) has non-zero coefficients \(-c_d\), \(-c_{-d}\) at \(w^d\), \(w^{-d}\), \(d\ge1\). So \(\{jK,-j\}=\{d,-d\}\), hence \(jK=j\), \(j=0\), \(d=0\), a contradiction. ∎

## A8. Proof of (1)

Let \(f\) be non-constant, \(E\in\mathbb R\), and suppose \(L(E)=0\). Take \(h,\vartheta\) from Proposition 7 and apply Lemma 8 to \(\vartheta\).

*Case (I).* Let \(\xi_0\) be the unique point with \(\vartheta(\{\xi_0\})\ge1/2\), and let \(z(x)=h(x)\cdot\xi_0\) for \(x\in\mathbb C\), a holomorphic map to \(\mathbb C\cup\{\infty\}\). For real \(x\), \(z(x)\) is the unique point of mass \(\ge1/2\) of \(\tilde\mu_x\). So (eq.7) gives \(z(x+1)=z(x)\) and \(z(Kx)=A(x)\cdot z(x)=E-f(x)-1/z(x)\) for real \(x\), and by the identity theorem for all \(x\in\mathbb C\). This contradicts Proposition 11.

*Case (II).* Let \(S_0\) be a real symmetric matrix with \(\det S_0=-1\) whose isotropic lines (\(v^\top S_0v=0\)) are \(\xi_1,\xi_2\); it is unique up to sign. For real \(x\), \(S(x)=h(x)^{-\top}S_0h(x)^{-1}\) is real symmetric with determinant \(-1\), and its isotropic lines are the two atoms of \(\tilde\mu_x\). By (eq.7), \(S(x+1)\) and \(S(x)\) have the same isotropic lines, and so do \(S(Kx)\) and \(A(x)^{-\top}S(x)A(x)^{-1}\). So (eq.8) holds with signs that are continuous in \(x\in\mathbb R\), hence constant.

*Case (III).* Let \(S_0=S(\vartheta)\), \(\det S_0=1\). Then \(S(x)=h(x)^{-\top}S_0h(x)^{-1}=S(\tilde\mu_x)\) for real \(x\) by Lemma 8, and (eq.7) gives (eq.8) with \(\varepsilon_1=\varepsilon=1\).

In cases (II) and (III) let \(\delta=\det S_0\in\{1,-1\}\) and \(S=\begin{pmatrix}a&b\\b&c\end{pmatrix}\). By Lemma 9, and since \(S\) is real on \(\mathbb R\), \(a,b,c\in\mathcal R\). The second part of (eq.8) is \(S(x)=\varepsilon A(x)^\top S(Kx)A(x)\). Multiplied out with \(a'=a(Kx)\) etc. it says
\[ a=\varepsilon(q^2a'+2qb'+c'),\qquad b=-\varepsilon(qa'+b'),\qquad c=\varepsilon a'. \]
So \(c(x)=\varepsilon a(Kx)\), and together with \(ac-b^2=\delta\) this is exactly (eq.9), with \(q=E-f\) non-constant. This contradicts Lemma 10.

So \(L(E)>0\). ∎ **(1) is proved.**

## A9. Proof of (2)

Let \(\mathcal F\) be a (non-empty) compact set as in (2); \(\mathcal F=\{f\}\) gives the first sentence of (2). Suppose the infimum is 0. Choose \(f_j\in\mathcal F\), \(E_j\in\mathbb R\) with \(L_{f_j}(E_j)\to0\).

*Step 0 (compactness).* Let \(C=\max_{f\in\mathcal F}\max_T|f|\). If \(|E|\ge C+3\), then \(|q|\ge3\) on \(T\). If \(|v_1|\ge|v_2|\), the vector \(v'=A(x)v=(qv_1-v_2,v_1)\) satisfies \(|v_1'|\ge2|v_1|=2|v_2'|\), so \(\|M_n(x)(1,0)^\top\|\ge2^n\) and \(L_f(E)\ge\log2\). So \(|E_j|<C+3\) for large \(j\), and for a subsequence \(f_j\to f\in\mathcal F\), \(E_j\to E\). The limit \(f\) is non-constant (its degree may be smaller than those of the \(f_j\), which does not matter). \(A_{E_j,f_j}\to A:=A_{E,f}\) uniformly on \(T\). Proposition 3 gives \((\mu_x)\) with (eq.5), (eq.6) for \(A\). By (1), \(\lambda:=L(A)>0\).

*Step 1: \(\mu_{x_0}=\frac12(\delta_{\ell^s(\hat x)}+\delta_{\ell^u(\hat x)})\) for a.e. \(\hat x\).* Take the Oseledets lines of \((\hat T,\hat m,\tau)\), \(\hat x\mapsto A(x_0)\). By (eq.5) the measure \(\hat\mu=\int\delta_{\hat x}\otimes\mu_{x_0}d\hat m\) is invariant under \(\hat P(\hat x,\xi)=(\tau\hat x,A(x_0)\xi)\). On the invariant set \(B=\{\xi\ne\ell^s(\hat x)\}\) let \(\psi(\hat x,\xi)=|\sin\angle(\xi,\ell^u(\hat x))|\). With a unit vector \(u\in\ell^u(\hat x)\), \(\psi\circ\hat P^n=|\det(v_\xi,u)|/(\|M_n(x_0)v_\xi\|\,\|M_n(x_0)u\|)\to0\) a.e. on \(B\), since both norms tend to \(\infty\). By invariance and dominated convergence \(\int_B\psi\,d\hat\mu=\lim\int_B\psi\circ\hat P^nd\hat\mu=0\). So \(\mu_{x_0}=\alpha\,\delta_{\ell^s(\hat x)}+(1-\alpha)\delta_{\ell^u(\hat x)}\), and \(\alpha=\alpha(\hat x)\) is \(\tau\)-invariant, hence constant. By Birkhoff \(\int\log\|A(x_0)v_{\ell^{u}(\hat x)}\|d\hat m=\lambda\) and \(\int\log\|A(x_0)v_{\ell^{s}(\hat x)}\|d\hat m=-\lambda\). So (eq.6) reads \((1-2\alpha)\lambda=0\), and \(\alpha=\frac12\).

*Step 2: \(\ell^u\) depends on \(x_0\) only.* For a.e. \(\hat x\), \(\mu_{x_0}\) has exactly two atoms, and \(\ell^u(\hat x)\) is the one with \(\frac1n\log\|M_n(x_0)v\|\to+\lambda\). This is determined by \(x_0\). So \(\ell^u(\hat x)=\xi(x_0)\) a.e., with a measurable \(\xi:T\to\mathbb P\), and \(A(x)\xi(x)=\xi(Kx)\) a.e. Let \(e(x)\) be a measurable unit vector in \(\xi(x)\), \(A(x)e(x)=a(x)e(Kx)\), \(a_n(x)=\prod_{i<n}a(K^ix)\). Then \(M_n(x)e(x)=a_n(x)e(K^nx)\), \(\log|a|\) is bounded, \(\int\log|a|dx=\lambda\), and by Birkhoff for \(\tau^{-1}\)
\[ \tfrac1n\log|a_n(x_{-n})|=\tfrac1n\sum_{i=1}^n\log|a(x_{-i})|\to\lambda\quad\text{for a.e. }\hat x. \tag{eq.14} \]

*Step 3: \(\xi\) continues meromorphically to \(\mathbb C\).* For \(t\in\mathbb C\) let \(g_n(\hat x;t)=a_n(x_{-n})^{-1}M_n(x_{-n}+K^{-n}t)\,e(x_{-n})\), so \(g_n(\hat x;0)=e(x_0)\). Since \(a_{n+1}(x_{-n-1})=a_n(x_{-n})a(x_{-n-1})\) and \(A(x_{-n-1})e(x_{-n-1})=a(x_{-n-1})e(x_{-n})\),
\[ g_{n+1}-g_n=a_{n+1}(x_{-n-1})^{-1}M_n(x_{-n}+K^{-n}t)\big[A(x_{-n-1}+K^{-n-1}t)-A(x_{-n-1})\big]e(x_{-n-1}). \]
By Lemma 4 and (eq.14), for a.e. \(\hat x\), every \(R\), and \(\epsilon=\frac14\log K\), this is at most \(C(\hat x,R)\,e^{n(\lambda+\epsilon)}e^{-n(\lambda-\epsilon)}K^{-n}=C(\hat x,R)K^{-n/2}\) for \(|t|\le R\). So \(g_n(\hat x;\cdot)\to g(\hat x;\cdot)\) locally uniformly, where \(g(\hat x;\cdot):\mathbb C\to\mathbb C^2\) is entire, real on \(\mathbb R\), and \(g(\hat x;0)=e(x_0)\ne0\). (The size of \(\lambda\) is irrelevant; no bunching is needed.)

*Claim: for a.e. \(\hat x\) and a.e. \(t\in\mathbb R\), \(g(\hat x;t)\in\xi(x_0+t)\).* By (eq.2), \(a_m(x_{-m})^{-1}M_m(x_{-m}+K^{-m}t)\,g_n(\tau^{-m}\hat x;K^{-m}t)=g_{m+n}(\hat x;t)\). With \(n\to\infty\):
\[ M_m(x_{-m}+K^{-m}t)^{-1}g(\hat x;t)=a_m(x_{-m})^{-1}g(\tau^{-m}\hat x;K^{-m}t). \tag{eq.15} \]
Choose \(\Lambda_0\) such that \(\{\hat x:\sup_{|t|\le1}\|g(\hat x;t)\|\le\Lambda_0\}\) has positive measure. By ergodicity \(\tau^{-m}\hat x\) lies in this set for infinitely many \(m\), for a.e. \(\hat x\). Along these \(m\) the right side of (eq.15) tends to 0. The left side is \(\mathcal A^{(-m)}(\hat x+t)g(\hat x;t)\). For a.e. \((\hat x,t)\) the point \(\hat x+t\) is Oseledets regular, and there \(\|\mathcal A^{(-m)}(\hat x+t)v\|\to\infty\) for every \(v\notin\ell^u(\hat x+t)\). So \(g(\hat x;t)\in\ell^u(\hat x+t)=\xi(x_0+t)\).

*Step 4 (contradiction).* Fix \(\hat x\) as in the claim and a real representative of \(x_0\). Let \(z(x)\in\mathbb C\cup\{\infty\}\) be the line of \(g(\hat x;x-x_0)\), \(x\in\mathbb C\); after division by common zeros of the two components this is a holomorphic map. For a.e. real \(x\), \(z(x)=\xi(x\bmod1)\). So \(z(x+1)=z(x)\) and \(z(Kx)=A(x)\cdot z(x)=E-f(x)-1/z(x)\) for a.e. real \(x\), and by the identity theorem for all \(x\in\mathbb C\). This contradicts Proposition 11. ∎ **(2) is proved.**

## A10. Where the hypotheses enter; consistency tests

* *Trigonometric polynomial.* A2 to A5 work for every entire \(f\). "Polynomial" is used in Lemma 9 (growth \(e^{C|\mathrm{Im}x|}\)) and in Proposition 11 (\(|F|\to\infty\) at \(0\) and \(\infty\), finite winding number).
* *The analytic counterexample.* Let \(g\) be a non-constant real trigonometric polynomial with \(\int g=0\), and \(f(x)=-e^{g(Kx)}-e^{-g(x)}\), \(E=0\). Then \(z=e^{g}\) solves (eq.10) and \(M_n(x)(z(x),1)^\top=e^{\sum_{i<n}g(K^ix)}(z(K^nx),1)^\top\), so this vector has exponent 0 and \(L(0)=0\). (\(f\) is not constant, for example for \(g=\kappa\cos2\pi x\), \(\kappa\ne0\): compare \(x=0\) with \(x=\frac12\) if \(K\) is even and with \(x=\frac14\) if \(K\) is odd.) It passes A2 to A5 and fails only at Proposition 11, as it must.
* *Reality of \(f\)* is needed: for the complex polynomial \(f(x)=-(\gamma e^{2\pi ijKx}+\gamma^{-1}e^{-2\pi ijx})\), \(|\gamma|=1\), \(j\ne0\), the function \(z=\gamma e^{2\pi ijx}\) solves (eq.10) with \(E=0\), and since \(|z|=1\) this complex cocycle has exponent 0. Only the last lines of the proof of Proposition 11 exclude it, and they use \(c_{-d}=\overline{c_d}\ne0\).
* *\(f(x)=f_1(Kx)\)* is not special: \(L_f=L_{f_1}\), and this is the descent step in Lemma 10 and Proposition 11. Small polynomials and \(g(x)+g(Kx)\) need no separate treatment, since no size or non-degeneracy condition is used.

## A11. Numerical sanity check (not part of the proof)

Orbits of \(x\mapsto Kx\) were generated from random base-\(K\) digits; 400 orbits of length 20000 (one core); statistical error below 0.0003.

```text
                               E = -2     -1      0      1      2
K=2  f=cos(2 pi x)               .128   .170   .049   .048   .277
K=2  f=2cos(2 pi x)              .409   .485   .196   .184   .403
K=2  f=cos(2 pi x)+cos(4 pi x)   .241   .237   .026   .114   .455
K=2  f=cos(4 pi x)               .128   .171   .049   .048   .277   (= first line, as it must be)
K=3  f=cos(2 pi x)+cos(6 pi x)   .415   .113   .059   .114   .416
```

For the coboundary type \(f=2\kappa(\cos2\pi x+\cos4\pi x)\), \(K=2\), \(E=0\) (8 orbits of length 60000): \(L=0.0254,\ 0.0038,\ 0.00094\) for \(\kappa=0.5,\ 0.35,\ 0.25\), the same with 53 and with 200 bit arithmetic. This is about \(0.25\,\kappa^4\) for small \(\kappa\): the second order term vanishes, but \(L>0\).

Warning: for the analytic example above (\(K=2\), \(g=1.4\cos2\pi x\)) double precision shows a false value \(L(0)\approx0.05\). With 24, 53, 113, 400, 1500 bits one gets 0.103, 0.053, 0.028, 0.020, 0.019 at \(n=6000\), where the finite-\(n\) value of an exactly zero exponent is about 0.020. The values in the table do not have this problem; I checked two of them (\(f=\cos2\pi x\) and \(f=\cos2\pi x+\cos4\pi x\), \(E=0\)) up to 1500 bits.

Also checked by computer: the identity of Lemma 1 and the bound in Lemma 2 for \(n=2,3,4\) (agreement to 6 decimals); (eq.13) has no solution with \(\deg Q=1,2,3\) for \(K=2\) and \(\deg Q=1,2\) for \(K=3\), for \(j\) from \(-(K-1)\deg Q-1\) to \(1\) (Gröbner bases); a numerical search (least squares from random starts) found no solution of (eq.9)(i),(ii) with \(a_\alpha a_{-\alpha}\ne0\) for \((K,\alpha)=(2,2),(2,4),(3,1),(3,2)\).

## A12. My own proof read as a hostile referee

1. *Non-invertible base.* Oseledets and Birkhoff in backward time are applied on \(\hat T\) only, with ergodicity of all \(\tau^{\pm N}\) proved in (N3). (eq.5) really is a statement on \(T\): it uses (eq.1) and continuity of \(y\mapsto\frac1K\sum_{Kx=y}G(x)\).
2. *Signs in the entropy identity.* If \(A(x)\) contracts \(\mathbb P\) near the support of \(\nu_x\), then \(\|A v\|>1\) there, the image is more concentrated and \(S\) decreases: consistent with \(S(A\nu_x)=S(\nu_x)-2\int\log\|Av\|\). Confirmed numerically. All densities are bounded above and below, so no \(\infty-\infty\) occurs.
3. *Is \(L=0\) really used in Step 2?* Yes. (eq.5) alone also holds when \(L>0\) (take \(\mu_x=\delta_{\ell^s}\)). The regularity of \(x\mapsto\mu_x\) comes from Lemma 5, which needs subexponential growth, and from the fact that \(\mu\) is a limit of the averages \(\mu^{(n)}\) (Proposition 6), not from (eq.5).
4. *Null sets.* Proposition 6 is for each fixed \(t\) and a.e. \(\hat x\); Fubini gives one \(\hat x\) and a.e. \(t\). All later identities are first a.e. on \(\mathbb R\), then everywhere by continuity, then on \(\mathbb C\) by the identity theorem.
5. *Degenerate solutions.* \(Z\equiv0\), \(Z\equiv\infty\), constant \(Z\) (this is \(\varrho=0\), \(j=0\)), \(a\equiv0\) in Lemma 10 (invariant pair \(\{0,\infty\}\)), atoms interchanged by the period or by the dynamics (signs \(\varepsilon_1,\varepsilon=-1\)), and half-integer frequencies (\(v=e^{\pi ix}\)) are all covered.
6. *Step 2 of Proposition 11.* The dichotomy (α)/(β) is exhaustive. In (β) poles of \(Z\) on \(\Gamma_{i_2}\) itself are possible, therefore the winding numbers are only used from \(\Gamma_{i_2+1}\) on. The number of zeros and poles in each closed annulus is finite because it is compact in \(\mathbb C\setminus\{0\}\).
7. *Uniformity in (2).* Lemma 2 has constants independent of the cocycle, so \(n_j\) may depend on \(j\) arbitrarily. Nothing is claimed about continuity of \(L\); upper semicontinuity alone would not give (2). The case \(L_f(E)>0=\lim L_{f_j}(E_j)\) is excluded in Steps 1 to 4 of A9 and not assumed away.
8. *Large \(\lambda\) in A9.* Only the quotient \(\sup_{|t|\le R}\|M_n(x_{-n}+K^{-n}t)\|/|a_n(x_{-n})|\le Ce^{2\epsilon n}\) matters, so no condition such as \(2\lambda<\log K\) is needed.
9. *All quantifiers.* \(K\ge2\) is used in \(\sum K^{-n/2}<\infty\), in \((K+1)\alpha<2K\alpha\), in \(K\varrho>\varrho\), and in \(jK=j\Rightarrow j=0\). No restriction on \(E\), on the size of \(f\), or on \(\gcd(d,K)\) occurs.
10. *Computations.* All scripts behind the numbers quoted in A11 and Part B were run a second time before sending, with the same results. The algebra from (eq.8) to (eq.9) and from (eq.11) to (eq.13) was also multiplied out symbolically.

---

# PART B. STATEMENT B

**Answer: (B1), (B2), (B3) are true.**

Notation: \(A\in SL_2(\mathbb Z)\), \(t=\mathrm{tr}A\), \(|t|>2\); \(x\in\mathbb T^2\) is a column and \(k\in\mathbb Z^2\) a row, so \(kx\) is a number mod 1. \(\mathcal A_E(x)=\begin{pmatrix}E-f(x)&-1\\1&0\end{pmatrix}\), \(M_N(x)=\mathcal A_E(A^{N-1}x)\cdots\mathcal A_E(x)\).

**Lemma B.** Let \(f\) be a real trigonometric polynomial on \(\mathbb T^2\), \(E\in\mathbb R\), \(s\in\{1,-1\}\), and let \(y\not\equiv0\) be a real trigonometric polynomial with
\[ y(Ax)+y(A^{-1}x)=s\,(E-f(x))\,y(x)\qquad(x\in\mathbb T^2). \tag{B0} \]
Then \(L(E)=0\).

*Proof.* \(u_n(x)=s^ny(A^nx)\) satisfies \(u_{n+1}+u_{n-1}=s^{n+1}\,s\,(E-f(A^nx))\,y(A^nx)=(E-f(A^nx))u_n\). So \(U_n=(u_n,u_{n-1})^\top\) satisfies \(U_N(x)=M_N(x)U_0(x)\), and \(U_0(x)\ne0\) for a.e. \(x\) (the zero set of \(y\) has measure 0). Suppose \(L(E)>0\). \(A\) is invertible and preserves Lebesgue measure. It is ergodic: for an invariant \(G\in L^2\) we have \(\hat G(kA)=\hat G(k)\), and for \(k\ne0\) the rows \(kA^j\), \(j\ge0\), are distinct because \(A^i\), \(i\ne0\), does not have the eigenvalue 1, so \(\hat G(k)=0\) by Bessel. \(\mathcal A_E\) is bounded. So by Oseledets (A1.4) \(\frac1N\log\|U_N(x)\|\to\pm L(E)\) for a.e. \(x\). Since \(\|U_N\|\le\sqrt2\max|y|\), the limit is \(-L(E)<0\), so \(y(A^Nx)\to0\) a.e. By invariance of Lebesgue measure and dominated convergence \(\int|y|dx=\int|y(A^Nx)|dx\to0\), so \(y\equiv0\), a contradiction. ∎

**(B1).** \(A=\begin{pmatrix}2&1\\3&2\end{pmatrix}\), \(A^{-1}=\begin{pmatrix}2&-1\\-3&2\end{pmatrix}\), \(y(x)=\sin2\pi x_1\). Then
\[ y(Ax)+y(A^{-1}x)=\sin2\pi(2x_1+x_2)+\sin2\pi(2x_1-x_2)=2\sin4\pi x_1\cos2\pi x_2=4\cos2\pi x_1\cos2\pi x_2\;y(x)=f(x)y(x). \]
This is (B0) with \(E=0\), \(s=-1\). Hence \(L(0)=0\).

**(B2) and (B3), first sentence: all hyperbolic \(A\) at once.** Let \(k\in\mathbb Z^2\setminus\{0\}\) and

\[ a=\pi(kAx+kx),\quad b=\pi(kAx-kx),\quad y(x)=2\cos(2\pi kx)-2\cos(2\pi kAx)=4\sin a\,\sin b, \]
\[ R(x)=-1+\frac{\sin((t-1)a)}{\sin a}\cdot\frac{\sin((t+1)b)}{\sin b}. \]

**Theorem B.** \(R\) is a non-constant real trigonometric polynomial on \(\mathbb T^2\), and \(y(Ax)+y(A^{-1}x)=R(x)y(x)\). Consequently \(f:=-R\) has \(L(0)=0\) (Lemma B with \(E=0\), \(s=1\)). This holds for every trace \(|t|>2\), even or odd.

*Proof.* *Identity.* By Cayley-Hamilton \(A^2=tA-1\), \(A^{-1}=t-A\). Modulo \(2\pi\): \(2\pi kx=a-b\), \(2\pi kAx=a+b\), \(2\pi kA^2x=t(a+b)-(a-b)\), \(2\pi kA^{-1}x=t(a-b)-(a+b)\). Hence
\[ y(Ax)+y(A^{-1}x)=2\big[\cos(a+b)-\cos(a-b)\big]+2\big[\cos(t(a-b)-(a+b))-\cos(t(a+b)-(a-b))\big]. \]
The first bracket is \(-2\sin a\sin b\). By \(\cos u-\cos u'=2\sin\frac{u+u'}2\sin\frac{u'-u}2\) the second is \(2\sin((t-1)a)\sin((t+1)b)\). The sum is \(4\sin a\sin b\cdot R(x)\).

*\(R\) is a trigonometric polynomial.* For an integer \(m\ne0\), \(\frac{\sin m\theta}{\sin\theta}=\mathrm{sgn}(m)\sum_pe^{ip\theta}\), \(p\in\{|m|-1,|m|-3,\dots,1-|m|\}\). Since \(|t|>2\), \(t-1\) and \(t+1\) have the same sign, so \(R+1=\sum_{p,p'}e^{i(pa+p'b)}\) with \(p\equiv|t-1|-1\), \(p'\equiv|t+1|-1\) mod 2. So \(p\equiv p'\) mod 2 and \(pa+p'b=2\pi\big(\tfrac{p+p'}2kA+\tfrac{p-p'}2k\big)x\) has an integer frequency vector. \(R\) is real.

*Non-constant.* \(k\) and \(kA\) are linearly independent: otherwise \(k\) would be a rational eigenvector, its eigenvalue would be a rational number that is an algebraic unit, so \(\pm1\), and \(|t|=2\). So the \(|t-1|\cdot|t+1|=t^2-1\ge8\) frequencies above are distinct, and all have coefficient \(+1\). ∎

**(B3), second sentence.** \(A=\begin{pmatrix}2&1\\1&1\end{pmatrix}\), \(t=3\), \(k=(1,0)\): \(a=\pi(3x_1+x_2)\), \(b=\pi(x_1+x_2)\), and
\[ R+1=\frac{\sin2a}{\sin a}\cdot\frac{\sin4b}{\sin b}=8\cos a\cos b\cos2b=2\big[\cos(a+3b)+\cos(a-b)+\cos(a+b)+\cos(a-3b)\big]. \]
Here \(a+3b=2\pi(3x_1+2x_2)\), \(a-b=2\pi x_1\), \(a+b=2\pi(2x_1+x_2)\), \(a-3b=-2\pi x_2\). So \(R+1=V\), and with \(y(x)=2\cos2\pi x_1-2\cos2\pi(2x_1+x_2)\)
\[ y(Ax)+y(A^{-1}x)=(V(x)-1)\,y(x)=-(1-V(x))\,y(x), \]
which is (B0) with \(E=1\), \(s=-1\), \(f=V\). Hence \(L(1)=0\). ∎

*Checks.* The identity of Theorem B was tested numerically for 300 random hyperbolic matrices with traces from \(-40\) to \(39\) and random \(k\) (error below \(2\cdot10^{-11}\)), and symbolically for \(t=\pm3,\pm4,\pm5,6,\pm7,9\). Numerical exponents (300 orbits of length 20000): (B1) \(L(0)\approx0.0002\) against \(L(0.1)\approx0.145\); (B3) \(L(1)\approx0.0005\) against \(L(1.1)\approx0.256\).

*Why this does not contradict Part A.* Here \(A^{-1}\) is again an integer matrix, so \(y\circ A^{-1}\) is again a trigonometric polynomial and exact cancellations between \(y(Ax)\) and \(y(A^{-1}x)\) are possible. For \(x\mapsto Kx\) the comparison of widths and of exponents mod \(K\) in Lemma 10 and Proposition 11 excludes this.

---

# VERDICT LINES

* **(1): RECONSTRUCTED** (true as stated; complete proof in A1 to A8).
* **(2): RECONSTRUCTED** (true as stated, including compact families; complete proof in A9, using A1 to A8).
* **Statement B: RECONSTRUCTED.** (B1) true, (B2) true, (B3) in the replaced form true (both sentences); complete proofs in Part B.
