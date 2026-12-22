<!-- Blind reconstruction for P301. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-e49c679b-e607-57ae-b69e-7686685a699c) that saw only
the statement, not our proof; final message of 09:51 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

Statement copied word for word on: Tue Dec 22 09:05:58 AM UTC 2026 (output of `date -u`)

## THE STATEMENT (it may be true or false; find out which)

Notation. T^d = R^d/(2 pi Z)^d with Lebesgue measure. For real bounded V on T^d the operator -Delta + V is self-adjoint on L^2(T^d) and U_V(t) = e^{-it(-Delta+V)} is its unitary group. For 0 < s < 1, W^{s,1}(T^d) is the space of all f in L^1(T^d) with int int |f(x)-f(y)| |x-y|^{-d-s} dx dy < infinity, |x-y| = distance on the torus.

Statement 1. Let d >= 1 and let V be a real function in L^infinity(T^d) that belongs to W^{s,1}(T^d) for some s in (0,1) (for example any bounded function of bounded variation). Let omega in T^d be open and not empty and let T > 0. Then there is a constant C with
||u_0||^2_{L^2(T^d)} <= C int_0^T ||U_V(t)u_0||^2_{L^2(omega)} dt for all u_0 in L^2(T^d).
(For d <= 3 this is known for every bounded real V. For continuous V it is a theorem of Anantharaman and Macia in every dimension; they need that V is, up to sets of small measure, uniformly close to continuous functions. The question is d >= 4 and general V as above.)

Statement 2. Let d >= 3. Let A be the smallest norm-closed subalgebra of L^infinity(R x T^d) that contains (a) all bounded functions of (t,x) that are continuous at almost every point of R x T^d, and (b) all bounded measurable functions of (t,x) = (t,x_1,...,x_d) that depend on at most two of the variables t, x_1, ..., x_d. Then there is a closed set E in T^d of positive measure with 1_E in W^{s,1}(T^d) for every s in (0,1) such that the function (t,x) -> 1_E(x) is not equal almost everywhere to an element of A.

## ANSWER

**Statement 1 is true** in every dimension \(d\ge1\). The constant \(C\) can be chosen to depend only on \(d,s,\omega,T\) and on an upper bound for \(\|V\|_{L^\infty}\) and the \(W^{s,1}\) seminorm of \(V\). Proof: Part I. The only black box is the periodic Strichartz estimate of Bourgain and Demeter, quoted in 3.1. The theorem of Anantharaman and Macia is not used and its proof is not modified.

**Statement 2 is true** for every \(d\ge3\), with a set \(E\) of finite perimeter. Proof: Part II, self-contained.

Idea for Statement 1:

1. Let \(V_M\) be \(V\) cut off at frequencies \(<M\). The \(W^{s,1}\) regularity gives \(\|V-V_M\|_{L^{d+2}}\lesssim M^{-s/(d+2)}\). The Strichartz estimate at the endpoint \(p=2(d+2)/d\) loses only \(N^{\varepsilon}\). So on data of frequency \(N\) we may replace \(V\) by \(V_M\) with \(M=N^\delta\), \(\delta>0\) as small as we like, and the error is \(o(1)\) in operator norm.
2. For the potential \(V_M\) the lattice points of size \(N\) split into clusters. Different clusters do not interact, because the values of \(|n|^2\) differ by more than \(M^d\). Every cluster lies in a coset of a sublattice of rank \(<d\). This gives an induction on the rank.
3. The sublattices depend on \(N\), so the induction statement must be uniform over all sublattices and all potentials in a bounded set. This uniformity is proved by a compactness argument.

---

# PART I. PROOF OF STATEMENT 1

## 0. Conventions

\(d\ge1\) and \(s\in(0,1)\) are fixed. \(\|\cdot\|\) and \(\langle\cdot,\cdot\rangle\) are norm and inner product of \(L^2(\mathbb T^d)\) (linear in the first entry); \(\|\cdot\|\) is also the operator norm on \(L^2\). \(e_n(x)=e^{in\cdot x}\), \(\hat f(n)=(2\pi)^{-d}\int f\,\overline{e_n}\,dx\). For \(f\in C^\infty(\mathbb T^d)\) let \(\|f\|_A=\sum_k(1+|k|)|\hat f(k)|<\infty\).

(0.1) If \(Qe_{n'}=\sum_nQ_{nn'}e_n\) and \(|Q_{nn'}|\le q(n-n')\), then \(\|Q\|\le\sum_kq(k)\) (Young's inequality).

A subgroup \(\Lambda\subset\mathbb Z^d\) is *primitive* if \(\Lambda=\mathbb Z^d\cap\operatorname{span}_{\mathbb R}\Lambda\). \(\operatorname{rk}\Lambda=\dim\operatorname{span}\Lambda\), and \(P_\Lambda\) is the orthogonal projection of \(\mathbb R^d\) onto \(\operatorname{span}\Lambda\). If \(\Lambda'\subset\Lambda\) are primitive of the same rank, then \(\Lambda'=\Lambda\). For \(Z\subset\mathbb Z^d\), \(L^2_Z\) is the closed span of \(\{e_n:n\in Z\}\) and \(\Pi_Z\) is the orthogonal projection onto it.

\(H_0^\Lambda\) is the Fourier multiplier \(e_n\mapsto|P_\Lambda n|^2e_n\), and \(H_V^\Lambda=H_0^\Lambda+V\) for real bounded \(V\). Both are self-adjoint on \(L^2(\mathbb T^d)\), and \(H_V^{\mathbb Z^d}=-\Delta+V\).

(0.2) Let \(\Lambda'\subset\Lambda\) be primitive and \(n_0\in\mathbb Z^d\). For \(n\in n_0+\Lambda'\) we have \(|P_\Lambda n|^2=|P_{\Lambda'}n|^2+|(P_\Lambda-P_{\Lambda'})n|^2\) and \((P_\Lambda-P_{\Lambda'})n=(P_\Lambda-P_{\Lambda'})n_0\). So \(H_0^\Lambda=H_0^{\Lambda'}+c\) on \(L^2_{n_0+\Lambda'}\) with a constant \(c\). If moreover \(\hat V(k)=0\) for all \(k\notin\Lambda'\), then multiplication by \(V\) maps \(L^2_{n_0+\Lambda'}\) into itself, and \(e^{-itH_V^\Lambda}f=e^{-ict}e^{-itH_V^{\Lambda'}}f\) for \(f\in L^2_{n_0+\Lambda'}\). Hence \(|e^{-itH_V^\Lambda}f|\) is the same function for all primitive \(\Lambda\supset\Lambda'\).

(0.3) For \(n,n'\in n_0+\Lambda\): \(|n|^2-|n'|^2=|P_\Lambda n|^2-|P_\Lambda n'|^2\) (the case \(\Lambda'\to\Lambda\), \(\Lambda\to\mathbb Z^d\) of (0.2)), and \(|n-n'|=|P_\Lambda n-P_\Lambda n'|\).

## 1. The class of potentials

For \(B>0\) let \(\mathcal V_B\) be the set of all real \(V\in L^\infty(\mathbb T^d)\) with \(\|V\|_{L^\infty}\le B\) and \(\|V(\cdot-y)-V\|_{L^1}\le B|y|^s\) for all \(y\in\mathbb R^d\). For primitive \(\Lambda\) let \(\mathcal V_B(\Lambda)=\{V\in\mathcal V_B:\hat V(k)=0\text{ for all }k\in\mathbb Z^d\setminus\Lambda\}\).

(1a) *If \(V\) is real and \(V\in L^\infty\cap W^{s,1}\), then \(V\in\mathcal V_B\) for some \(B\).* Put \(g(y)=\|V(\cdot-y)-V\|_{L^1}\). Then \(g(y)\le g(y-z)+g(z)\). Let \(0<|y|\le1\) and average over \(|z|\le|y|\). Since \(|y-z|\le2|y|\), with \(\beta_d\) the volume of the unit ball,
\[g(y)\le\frac{2}{\beta_d|y|^d}\int_{|z|\le2|y|}g(z)\,dz\le\frac{2(2|y|)^{d+s}}{\beta_d|y|^d}\int_{|z|\le2}\frac{g(z)}{|z|^{d+s}}\,dz\le C_{d,s}|y|^s\iint\frac{|V(x)-V(x')|}{|x-x'|^{d+s}}\,dx\,dx'.\]
In the last step \(2<\pi\) was used: for \(|z|\le2\) the number \(|z|\) is the torus distance of \(x\) and \(x-z\). For \(|y|>1\) we have \(g(y)\le2\|V\|_{L^1}|y|^s\).

(1b) *Averages of translates.* If \(\mu\) is a probability measure on \(\mathbb T^d\) and \(V\in\mathcal V_B\), then \(V\ast\mu\in\mathcal V_B\) (Minkowski). In particular \(\langle V\rangle_\Lambda:=\sum_{k\in\Lambda}\hat V(k)e_k\) belongs to \(\mathcal V_B(\Lambda)\) for primitive \(\Lambda\). Indeed a basis of \(\Lambda\) extends to a basis of \(\mathbb Z^d\), so after an automorphism of the group \(\mathbb T^d\) we have \(\Lambda=\mathbb Z^r\times\{0\}\), and then \(\langle V\rangle_\Lambda\) is the mean of \(V\) over the last \(d-r\) variables, i.e. a mean of translates of \(V\).

(1c) *Frequency cut-off.* Take a real even \(\beta\in C_c^\infty(\{|\xi|<\frac12\})\) with \(\int\beta^2=1\) and put \(\gamma=\beta\ast\beta\). Then \(\gamma(0)=1\), \(|\gamma|\le1\), and \(\gamma(\xi)=0\) for \(|\xi|\ge1\). Put \(J(y)=(2\pi)^{-d}\int\gamma(\xi)e^{i\xi\cdot y}d\xi=(2\pi)^{-d}\big(\int\beta(\xi)e^{i\xi\cdot y}d\xi\big)^2\ge0\), a Schwartz function with \(\int J=\gamma(0)=1\). For \(M\ge1\) let
\[V_M(x)=\int_{\mathbb R^d}V(x-y)\,M^dJ(My)\,dy=\sum_k\gamma(k/M)\hat V(k)e_k(x).\]
So \(\hat V_M(k)=0\) for \(|k|\ge M\). \(V_M\) is a mean of translates of \(V\), so \(V\in\mathcal V_B(\Lambda)\) implies \(V_M\in\mathcal V_B(\Lambda)\). Moreover \(\|V-V_M\|_{L^1}\le\int M^dJ(My)B|y|^sdy=CBM^{-s}\) and \(\|V-V_M\|_{L^\infty}\le2B\), hence
\[\|V-V_M\|_{L^q}\le C_{d,s}\,B\,M^{-s/q}\qquad(1\le q<\infty,\ M\ge1).\tag{1.1}\]

(1d) *Compactness.* Every sequence in \(\mathcal V_B(\Lambda)\) has a subsequence that converges in \(L^1\) and almost everywhere to an element of \(\mathcal V_B(\Lambda)\). (Kolmogorov–Riesz; the bounds and the vanishing of Fourier coefficients pass to the limit.)

## 2. The uniform theorem and the induction

**Theorem 1.** Let \(b\in C^\infty(\mathbb T^d)\) be real, \(b\not\equiv0\), and \(T,B>0\). There is \(C=C(d,s,b,T,B)\) such that
\[\|u_0\|^2\le C\int_0^T\|b\,e^{-itH_V^\Lambda}u_0\|^2\,dt\]
for all primitive \(\Lambda\subset\mathbb Z^d\), all \(n_0\in\mathbb Z^d\), all \(V\in\mathcal V_B(\Lambda)\) and all \(u_0\in L^2_{n_0+\Lambda}\).

*Theorem 1 implies Statement 1.* Take \(\Lambda=\mathbb Z^d\), \(n_0=0\), \(B\) from (1a), and \(b\in C_c^\infty(\omega)\) with \(0\le b\le1\), \(b\not\equiv0\). Then \(\|b\,U_V(t)u_0\|\le\|U_V(t)u_0\|_{L^2(\omega)}\).

From now on \(b\) is fixed. For \(0\le r\le d\) let \(\mathcal O_r(T,B)\) be the assertion of Theorem 1 for all \(\Lambda\) of rank \(r\), with one constant for all these \(\Lambda\).

*\(\mathcal O_0(T,B)\) is true.* If \(\Lambda=\{0\}\), then \(V\) is a real constant and \(u_0=ce_{n_0}\). So \(|e^{-itH_V^\Lambda}u_0|=|c|\) and \(\int_0^T\|be^{-itH_V^\Lambda}u_0\|^2dt=T(2\pi)^{-d}\|b\|^2\|u_0\|^2\).

Hence Theorem 1 follows from the induction step, which is proved in Sections 3–7:

**(IND)** Let \(1\le r\le d\). If \(\mathcal O_{r'}(T,B)\) is true for all \(r'<r\) and all \(T,B>0\), then \(\mathcal O_r(T,B)\) is true for all \(T,B>0\).

## 3. Tools

### 3.1 Strichartz estimate

Quotation (J. Bourgain, C. Demeter, *The proof of the \(l^2\) decoupling conjecture*, Ann. of Math. 182 (2015), 351–389, arXiv:1403.5335, Theorem 2.4; the paper assumes \(n\ge2\) throughout):

> "Let \(\phi\in L^2(\mathbb T^{n-1})\) with \(\operatorname{supp}(\hat\phi)\subset[-N,N]^{n-1}\). Then for each \(\epsilon>0\), \(p\ge\frac{2(n+1)}{n-1}\) and each interval \(I\subset\mathbb R\) with \(|I|\gtrsim1\) we have \(\|e^{it\Delta}\phi\|_{L^p(\mathbb T^{n-1}\times I)}\lesssim_\epsilon N^{\frac{n-1}2-\frac{n+1}p+\epsilon}|I|^{1/p}\|\phi\|_2\), and the implicit constant does not depend on \(I\), \(N\) and \(\theta_i\)."

There \(\frac12<\theta_1,\dots,\theta_{n-1}<2\) are fixed, \(e(a)=e^{2\pi ia}\), and \(e^{it\Delta}\phi(x,t)=\sum_{\xi\in\mathbb Z^{n-1}}\hat\phi(\xi)\,e(x\cdot\xi+t(\xi_1^2\theta_1+\dots+\xi_{n-1}^2\theta_{n-1}))\).

We use it with \(n=d+1\ge2\), \(\theta_i=1\), \(|I|=1\) and \(p=p_d:=2(d+2)/d\). This is the endpoint \(\frac{2(n+1)}{n-1}\), which is allowed, and the exponent of \(N\) is \(\frac d2-\frac{d+2}{p_d}+\epsilon=\epsilon\). The substitution \(x\to2\pi x\), \(t\to-2\pi t\) gives in our normalisation: if \(\hat\psi\) is supported in \([-N,N]^d\), \(N\ge1\), then \(\|e^{it\Delta}\psi\|_{L^{p_d}([0,2\pi]\times\mathbb T^d)}\le C_\epsilon N^\epsilon\|\psi\|\).

**Lemma 3.1.** For \(\epsilon,T>0\) there is \(C_{\epsilon,T}\) (depending only on \(\epsilon,T,d\)) such that for all primitive \(\Lambda\), \(n_0\in\mathbb Z^d\), \(N\ge1\) and all \(\phi\in L^2_{n_0+\Lambda}\) with \(\hat\phi(n)=0\) whenever \(|P_\Lambda n|>N\):
\[\|e^{-itH_0^\Lambda}\phi\|_{L^{p_d}([0,T]\times\mathbb T^d)}\le C_{\epsilon,T}N^\epsilon\|\phi\|.\tag{3.1}\]

*Proof.* By (0.2) we may replace \(e^{-itH_0^\Lambda}\) by \(e^{it\Delta}\). Let \(\phi\ne0\) and fix \(n_1\) with \(\hat\phi(n_1)\ne0\). If \(\hat\phi(n)\ne0\), then \(k=n-n_1\in\Lambda\) and \(|k|=|P_\Lambda n-P_\Lambda n_1|\le2N\). Put \(\psi=\sum_k\hat\phi(n_1+k)e_k\). Since \(|n_1+k|^2=|n_1|^2+2n_1\cdot k+|k|^2\), we get \((e^{it\Delta}\phi)(x)=e^{in_1\cdot x-it|n_1|^2}(e^{it\Delta}\psi)(x-2tn_1)\). So \(\|e^{it\Delta}\phi\|_{L^{p_d}(\mathbb T^d)}=\|e^{it\Delta}\psi\|_{L^{p_d}(\mathbb T^d)}\) for every \(t\). Finally \(e^{it\Delta}\psi\) is \(2\pi\)-periodic in \(t\) and \([0,T]\) is covered by \(\lceil T/2\pi\rceil\) periods. ∎

### 3.2 Functions of \(H\)

**Lemma 3.2.** Let \(\varphi\in C_c^\infty(\mathbb R)\). There is \(C=C(\varphi,B,b,d)\) such that for all primitive \(\Lambda\), all real \(V\) with \(\|V\|_{L^\infty}\le B\) and all \(0<h\le1\)
\[\|\varphi(h^2H_V^\Lambda)-\varphi(h^2H_0^\Lambda)\|\le Ch^2,\tag{3.2}\]
\[\|[\varphi(h^2H_V^\Lambda),b]\|\le Ch.\tag{3.3}\]

*Proof.* Write \(\varphi(\lambda)=\int\check\varphi(\tau)e^{i\tau\lambda}d\tau\) with \(\tau\check\varphi(\tau)\in L^1\). By Duhamel \(\|e^{i\tau h^2H_V}-e^{i\tau h^2H_0}\|\le|\tau|h^2B\), which gives (3.2). By (3.2) it is enough to prove (3.3) for \(\varphi(h^2H_0^\Lambda)\), the multiplier \(m(n)=\varphi(h^2|P_\Lambda n|^2)\). The commutator \([m(D),e_k]\) maps \(e_n\) to \((m(n+k)-m(n))e_{n+k}\). Its norm is at most \(|k|\sup_{\xi\in\mathbb R^d}|\nabla_\xi\varphi(h^2|P_\Lambda\xi|^2)|\le|k|\,h\sup_{\rho\ge0}2\rho|\varphi'(\rho^2)|\). Multiply by \(|\hat b(k)|\) and sum over \(k\). ∎

*Cut-offs.* Fix a smooth nondecreasing \(\theta:\mathbb R\to[0,\frac\pi2]\) with \(\theta=0\) on \((-\infty,\frac54]\) and \(\theta=\frac\pi2\) on \([4,\infty)\). Put \(\chi_0(\lambda)=\cos\theta(\lambda)\) and \(\chi(\lambda)=\cos\theta(\lambda)\sin\theta(4\lambda)\). Then \(\chi\) is smooth with support in \([\frac5{16},4]\), and \(\chi(\lambda)^2=\chi_0(\lambda)^2-\chi_0(4\lambda)^2\) for all real \(\lambda\) (for \(\lambda\le1\) we have \(\cos\theta(\lambda)=1\); for \(\lambda\ge1\) we have \(\sin\theta(4\lambda)=1\) and \(\cos\theta(4\lambda)=0\)). The sum telescopes:
\[\chi_0(4^{-K}\lambda)^2+\sum_{k>K}\chi(4^{-k}\lambda)^2=1\qquad(\lambda\in\mathbb R,\ K=0,1,2,\dots).\tag{3.4}\]
Fix \(\tilde\chi,\tilde\chi_0\in C_c^\infty(\mathbb R)\) with \(\tilde\chi=1\) on \([\frac5{16},4]\), \(\operatorname{supp}\tilde\chi\subset[\frac14,9]\), \(\tilde\chi_0=1\) on \([-1,4]\), \(\operatorname{supp}\tilde\chi_0\subset[-2,9]\). If \(4^K\ge B\ge\|V\|_{L^\infty}\), the spectrum of \(4^{-K}H_V^\Lambda\) lies in \([-1,\infty)\), so \(\chi_0(4^{-K}H_V^\Lambda)=(\chi_0\tilde\chi_0)(4^{-K}H_V^\Lambda)\) with \(\chi_0\tilde\chi_0\in C_c^\infty(\mathbb R)\), and Lemma 3.2 applies to it.

### 3.3 \(V\) may be replaced by \(V_M\)

**Lemma 3.3.** Let \(\epsilon>0\). There is \(C\), depending only on \(d,s,\epsilon,B,T\) (and the fixed cut-offs), such that the following holds. Let \(\Lambda\) be primitive, \(n_0\in\mathbb Z^d\), \(V\in\mathcal V_B(\Lambda)\), \(N,M\ge1\), \(\zeta\in\{\tilde\chi,\tilde\chi_0\}\), and let \(u_0\in L^2_{n_0+\Lambda}\) satisfy \(u_0=\zeta(N^{-2}H_V^\Lambda)u_0\). Put \(Z=\{n\in n_0+\Lambda:N^{-2}|P_\Lambda n|^2\in\operatorname{supp}\zeta\}\). Then for \(0\le t\le T\)
\[\|(1-\Pi_Z)e^{-itH_V^\Lambda}u_0\|\le CN^{-2}\|u_0\|,\tag{3.5}\]
\[\|e^{-itH_V^\Lambda}u_0-e^{-itH_{V_M}^\Lambda}u_0\|\le C\big(N^\epsilon M^{-\frac s{d+2}}+N^{-2}\big)\|u_0\|.\tag{3.6}\]

*Proof.* Write \(H=H_V^\Lambda\), \(H_0=H_0^\Lambda\), \(u(t)=e^{-itH}u_0\), \(v=\Pi_Zu\). We have \(u(t)=\zeta(N^{-2}H)u(t)\), and \((1-\Pi_Z)\zeta(N^{-2}H_0)=0\) on \(L^2_{n_0+\Lambda}\). So (3.5) follows from (3.2) with \(h=1/N\).

\(\Pi_Z\) commutes with \(H_0\), so \(v(t)=e^{-itH_0}\Pi_Zu_0-i\int_0^te^{-i(t-\tau)H_0}\Pi_Z(Vu(\tau))\,d\tau\). On \(Z\) we have \(|P_\Lambda n|\le3N\). By Lemma 3.1 and Minkowski's inequality (for fixed \(\tau\), Lemma 3.1 is applied to the function \(\Pi_Z(Vu(\tau))\) and the times \(t-\tau\in[0,T-\tau]\))
\[\|v\|_{L^{p_d}([0,T]\times\mathbb T^d)}\le C_{\epsilon,T}(3N)^\epsilon\Big(\|u_0\|+\int_0^T\|\Pi_Z(Vu(\tau))\|\,d\tau\Big)\le C_{\epsilon,T}(3N)^\epsilon(1+TB)\|u_0\|.\]
Now \(H=H_{V_M}^\Lambda+(V-V_M)\). By Duhamel, for \(0\le t\le T\),
\[\|u(t)-e^{-itH_{V_M}^\Lambda}u_0\|\le\int_0^T\|(V-V_M)v(\tau)\|\,d\tau+2B\int_0^T\|u(\tau)-v(\tau)\|\,d\tau.\]
The second term is \(\le CN^{-2}\|u_0\|\) by (3.5). Since \(\frac12=\frac1{d+2}+\frac1{p_d}\), Hölder's inequality in \(x\) and in \(\tau\) and (1.1) with \(q=d+2\) bound the first term by \(\|V-V_M\|_{L^{d+2}}T^{1-1/p_d}\|v\|_{L^{p_d}([0,T]\times\mathbb T^d)}\le CM^{-s/(d+2)}N^\epsilon\|u_0\|\). ∎

### 3.4 Clusters of lattice points

For primitive \(\Lambda\), \(n_0\in\mathbb Z^d\) and \(M\ge1\) let \(\mathcal G(n_0+\Lambda,M)\) be the graph with vertex set \(n_0+\Lambda\) in which \(n\ne n'\) are joined if and only if \(|n-n'|\le M\) and \(\big||n|^2-|n'|^2\big|\le M^d\).

**Lemma 3.4.** There are \(a_d\ge1\) and \(m_d\ge2\), depending only on \(d\), such that for all \(\Lambda,n_0\), all \(M\ge m_d\) and every connected component \(\Omega\) of \(\mathcal G(n_0+\Lambda,M)\) the following holds. Let \(E_\Omega\) be the real span of \(\{n-n':n,n'\in\Omega\}\) and \(\Lambda_\Omega=E_\Omega\cap\mathbb Z^d\). Then \(\Lambda_\Omega\) is primitive, \(\Lambda_\Omega\subset\Lambda\), and for every \(n\in\Omega\) we have \(\Omega\subset n+\Lambda_\Omega\) and \(|P_{\Lambda_\Omega}n|\le M^{a_d}\). In particular, if \(\Omega\) contains a point \(n\) with \(|P_\Lambda n|>M^{a_d}\), then \(\operatorname{rk}\Lambda_\Omega<\operatorname{rk}\Lambda\).

*Proof.* (i) *Linear algebra.* Let \(w_1,\dots,w_e\in\mathbb Z^d\) be linearly independent with span \(E\), \(|w_i|\le R\), \(R\ge1\), and let \(n\in\mathbb R^d\) with \(|n\cdot w_i|\le R'\) for all \(i\). Then
\[|P_En|\le C_dR^{d-1}R',\qquad C_d\ge1.\tag{3.7}\]
Indeed, let \(G=(w_i\cdot w_j)\) be the Gram matrix and \(y=(n\cdot w_i)_i\). Then \(P_En=\sum c_iw_i\) with \(Gc=y\), so \(|P_En|^2=c^TGc=y^TG^{-1}y\). Since \(\det G\) is a positive integer, the entries of \(G^{-1}\) are at most those of the adjugate, i.e. \(\le(e-1)!\,R^{2(e-1)}\).

(ii) *Paths with distinct vertices are short.* Let \(q_0,\dots,q_L\) be a path in the graph with distinct vertices. Then \(|q_i-q_j|\le|i-j|M\) and \(\big||q_i|^2-|q_j|^2\big|\le|i-j|M^d\), so for \(i\ne j\)
\[2|q_j\cdot(q_i-q_j)|=\big||q_i|^2-|q_j|^2-|q_i-q_j|^2\big|\le|i-j|M^d+|i-j|^2M^2\le2|i-j|^2M^{d+2}.\tag{3.8}\]
Let \(\kappa=d(2d+1)+1\), \(J_0=1\), \(J_k=\lceil(J_{k-1}M)^\kappa\rceil\) for \(1\le k\le d\). *Claim:* \(L<J_d\) if \(M\ge m_d\). Suppose \(L\ge J_d\). For a set \(I\) of consecutive indices let \(E(I)=\operatorname{span}\{q_i-q_j:i,j\in I\}\). We construct sets \(I_d\supset I_{d-1}\supset\dots\supset I_0\) of consecutive indices with \(\#I_k=J_k+1\) and \(\dim E(I_k)\le k\). For \(k=0\) this is absurd, because \(I_0\) contains two different indices \(i,j\) and \(q_i\ne q_j\).

Start with any \(I_d\subset\{0,\dots,L\}\), \(\#I_d=J_d+1\). Let \(I_k\) be given, \(k\ge1\), and suppose that no set \(I'\subset I_k\) of \(J_{k-1}+1\) consecutive indices has \(\dim E(I')\le k-1\). Then \(E(I')=E(I_k)=:E\) and \(\dim E=k\) for all these \(I'\). Let \(j\in I_k\) and choose such an \(I'\) that contains \(j\). The vectors \(q_i-q_j\), \(i\in I'\), span \(E\). Choose \(k\) linearly independent ones. They have length \(\le J_{k-1}M\), and by (3.8) their inner products with \(q_j\) are \(\le J_{k-1}^2M^{d+2}\). By (3.7)
\[|P_Eq_j|\le C_d(J_{k-1}M)^{d-1}J_{k-1}^2M^{d+2}\le\rho:=C_d(J_{k-1}M)^{2d+1}\qquad\text{for every }j\in I_k.\]
For \(i\ne j\) in \(I_k\) we have \(q_i-q_j\in E\cap\mathbb Z^d\setminus\{0\}\), so \(|P_Eq_i-P_Eq_j|=|q_i-q_j|\ge1\). So a ball of radius \(\rho\ge1\) in the \(k\)-dimensional space \(E\) contains \(J_k+1\) points with mutual distances \(\ge1\). Hence \(J_k+1\le(1+2\rho)^k\le(3\rho)^d=(3C_d)^d(J_{k-1}M)^{\kappa-1}\). If \(M\ge(3C_d)^d\), the right side is \(\le(J_{k-1}M)^\kappa\le J_k\), a contradiction. So a suitable \(I_{k-1}\) exists, and the claim is proved. Since \(M\ge2\), \(J_k\le2(J_{k-1}M)^\kappa\le(J_{k-1}M)^{\kappa+1}\), so \(J_d\le M^{c'}\) with \(c'=c'(d)\).

(iii) *End of the proof.* Let \(n\ne n'\) be in \(\Omega\). A shortest path from \(n\) to \(n'\) has distinct vertices, so its length is \(<J_d\le M^{c'}\). Hence \(|n'-n|\le M^{c'+1}\) and, by (3.8), \(|n\cdot(n'-n)|\le M^{2c'+d+2}\). For fixed \(n\) the vectors \(n'-n\), \(n'\in\Omega\), span \(E_\Omega\), and (3.7) gives \(|P_{E_\Omega}n|\le C_dM^{(c'+1)(d-1)+2c'+d+2}\le M^{a_d}\) with \(a_d:=(c'+1)(d-1)+2c'+d+3\), if \(m_d\ge C_d\). \(E_\Omega\) is spanned by integer vectors, so \(\operatorname{span}\Lambda_\Omega=E_\Omega\) and \(\Lambda_\Omega\) is primitive. \(E_\Omega\subset\operatorname{span}\Lambda\) and \(\Lambda\) is primitive, so \(\Lambda_\Omega\subset\Lambda\). If \(\operatorname{rk}\Lambda_\Omega=\operatorname{rk}\Lambda\), then \(E_\Omega=\operatorname{span}\Lambda\) and \(|P_\Lambda n|\le M^{a_d}\) for all \(n\in\Omega\). ∎

### 3.5 Different clusters do not interact

**Lemma 3.5.** Let \(\Lambda\) be primitive, \(n_0\in\mathbb Z^d\), \(M\ge1\), and let \(W\) be a real trigonometric polynomial with \(\|W\|_{L^\infty}\le B\) and \(\hat W(k)=0\) unless \(k\in\Lambda\), \(|k|\le M\). Let \(\Omega\) run through the connected components of \(\mathcal G(n_0+\Lambda,M)\) and let \(D=\sum_\Omega\Pi_\Omega W\Pi_\Omega\) on \(L^2_{n_0+\Lambda}\). Let \(f\in L^2_{n_0+\Lambda}\), \(F(t)=e^{-it(H_0^\Lambda+D)}f\), \(F_\Omega=\Pi_\Omega F\). Then
\[\|e^{-it(H_0^\Lambda+W)}f-F(t)\|\le(2+2TB)\,3^{d/2}B\,M^{-d/2}\|f\|\qquad(0\le t\le T),\tag{3.9}\]
\[\Big|\int_0^T\|bF\|^2dt-\sum_\Omega\int_0^T\|bF_\Omega\|^2dt\Big|\le(2+2TB+T)\,\|b^2\|_A\,M^{-1}\|f\|^2.\tag{3.10}\]

*Proof.* Write \(H_0=H_0^\Lambda\). \(\|D\|\le B\), because \(D\) is the compression of \(W\) to orthogonal blocks. If \(n,n'\) lie in different components and \(|n-n'|\le M\), then \(\big||n|^2-|n'|^2\big|>M^d\). For such \(n,n'\) let \(S_{nn'}=\hat W(n-n')/(|n|^2-|n'|^2)\), and let \(S_{nn'}=0\) for all other pairs. By (0.1) and Cauchy–Schwarz \(\|S\|\le M^{-d}\sum_{|k|\le M}|\hat W(k)|\le M^{-d}(3M)^{d/2}B\). By (0.3), \([H_0,S]=W-D\). (\(S\) maps the domain of \(H_0\) into itself: \((1+H_0)S(1+H_0)^{-1}\) is bounded by (0.1), since \(1+|P_\Lambda n|^2\le2(1+M^2)(1+|P_\Lambda n'|^2)\) for \(|n-n'|\le M\).)

Let \(f\) be in the domain of \(H_0\) and \(w(t)=e^{-it(H_0+W)}f\). Then
\[\tfrac{d}{dt}\big(e^{it(H_0+D)}w\big)=-ie^{it(H_0+D)}(W-D)w,\qquad\tfrac{d}{dt}\big(e^{it(H_0+D)}Sw\big)=ie^{it(H_0+D)}\big([H_0,S]+DS-SW\big)w.\]
Adding, \(\frac{d}{dt}\big(e^{it(H_0+D)}(1+S)w\big)=ie^{it(H_0+D)}(DS-SW)w\). Integration gives \(\|e^{it(H_0+D)}w(t)-f\|\le2\|S\|\|f\|+2tB\|S\|\|f\|\), which is (3.9). By density (3.9) holds for all \(f\).

For (3.10): since \(b\) is real and \(F(t)\in L^2_{n_0+\Lambda}\), we have \(\|bF\|^2-\sum_\Omega\|bF_\Omega\|^2=\langle OF,F\rangle\). Here \(O\) is the operator on \(L^2_{n_0+\Lambda}\) with the matrix entries \(\widehat{b^2}(n-n')\) if \(n,n'\) lie in different components, and \(0\) otherwise. Write \(O=O'+O''\), where \(O''\) contains the entries with \(|n-n'|>M\). By (0.1), \(\|O''\|\le\sum_{|k|>M}|\widehat{b^2}(k)|\le M^{-1}\|b^2\|_A\). As before \(O'=[H_0,S']\) with \(S'_{nn'}=\widehat{b^2}(n-n')/(|n|^2-|n'|^2)\) for \(n,n'\) in different components with \(|n-n'|\le M\), and \(\|S'\|\le M^{-d}\|b^2\|_A\le M^{-1}\|b^2\|_A\). For \(f\) in the domain of \(H_0\), \(\frac d{dt}\langle S'F,F\rangle=i\langle[H_0+D,S']F,F\rangle=i\langle O'F,F\rangle+i\langle[D,S']F,F\rangle\). Integrating, \(|\int_0^T\langle O'F,F\rangle dt|\le(2+2TB)\|S'\|\|f\|^2\). Density finishes the proof. ∎

## 4. High frequencies

**Proposition 4.** Let \(1\le r\le d\), \(T,B>0\), and suppose that \(\mathcal O_{r'}(T,B)\) is true for all \(r'<r\). Then there are \(N_0\ge1\) and \(C_1\) such that
\[\|u_0\|^2\le C_1\int_0^T\|b\,e^{-itH_V^\Lambda}u_0\|^2dt\]
for all primitive \(\Lambda\) of rank \(r\), \(n_0\in\mathbb Z^d\), \(V\in\mathcal V_B(\Lambda)\), \(N\ge N_0\), and all \(u_0\in L^2_{n_0+\Lambda}\) with \(u_0=\tilde\chi(N^{-2}H_V^\Lambda)u_0\).

*Proof.* Let \(C_0\) be the largest of the constants in \(\mathcal O_{r'}(T,B)\), \(r'<r\). In this proof \(C\) denotes constants that depend only on \(d,s,b,T,B,C_0\). Let
\[\delta=\frac1{2a_d},\qquad M=N^\delta,\qquad\epsilon=\frac{\delta s}{2(d+2)},\]
and let \(N>4\) be so large that \(M\ge m_d\). Put \(W=V_M\in\mathcal V_B(\Lambda)\). Let \(\Omega\) run through the components of \(\mathcal G(n_0+\Lambda,M)\), let \(D\) be as in Lemma 3.5, \(F(t)=e^{-it(H_0^\Lambda+D)}u_0\) and \(F_\Omega=\Pi_\Omega F=e^{-it(H_0^\Lambda+D)}\Pi_\Omega u_0\). By (3.6) and (3.9)
\[\sup_{0\le t\le T}\|e^{-itH_V^\Lambda}u_0-F(t)\|\le\eta\|u_0\|,\qquad\eta:=C\big(N^{-\epsilon}+N^{-2}+N^{-\delta d/2}\big).\tag{4.1}\]
Let \(Z\) be as in Lemma 3.3 with \(\zeta=\tilde\chi\), so \(Z\subset\{N/2\le|P_\Lambda n|\le3N\}\).

*One cluster.* Let \(\Omega\) be a component with \(\Omega\cap Z\ne\emptyset\) and let \(n_\Omega\in\Omega\cap Z\). Then \(|P_\Lambda n_\Omega|\ge N/2>N^{1/2}=M^{a_d}\), so \(\operatorname{rk}\Lambda_\Omega\le r-1\) by Lemma 3.4. Let \(W^\Omega=\langle W\rangle_{\Lambda_\Omega}\), which is in \(\mathcal V_B(\Lambda_\Omega)\) by (1b). Since \(\Pi_\Omega u_0\in L^2_{n_\Omega+\Lambda_\Omega}\), the hypothesis \(\mathcal O_{\operatorname{rk}\Lambda_\Omega}(T,B)\) and (0.2) give
\[\|\Pi_\Omega u_0\|^2\le C_0\int_0^T\|b\,e^{-it(H_0^\Lambda+W^\Omega)}\Pi_\Omega u_0\|^2dt.\tag{4.2}\]
Apply (3.9) to the lattice \(\Lambda_\Omega\), the coset \(n_\Omega+\Lambda_\Omega\) and the potential \(W^\Omega\). The graph \(\mathcal G(n_\Omega+\Lambda_\Omega,M)\) is the subgraph of \(\mathcal G(n_0+\Lambda,M)\) induced on \(n_\Omega+\Lambda_\Omega\supset\Omega\). So \(\Omega\) is one of its components. Moreover \(\Pi_\Omega W^\Omega\Pi_\Omega=\Pi_\Omega W\Pi_\Omega\), because \(n-n'\in\Lambda_\Omega\) for \(n,n'\in\Omega\). So, up to the phase in (0.2), the block-diagonal evolution of \(\Pi_\Omega u_0\) in (3.9) is \(e^{-it(H_0^\Lambda+\Pi_\Omega W\Pi_\Omega)}\Pi_\Omega u_0=F_\Omega(t)\). Hence, after enlarging \(C\) in (4.1),
\[\|e^{-it(H_0^\Lambda+W^\Omega)}\Pi_\Omega u_0-F_\Omega(t)\|\le\eta\|\Pi_\Omega u_0\|\qquad(0\le t\le T).\tag{4.3}\]
(4.2) and (4.3) give \(\|\Pi_\Omega u_0\|^2\le2C_0\int_0^T\|bF_\Omega\|^2dt+C\eta^2\|\Pi_\Omega u_0\|^2\).

*Sum over the clusters.* The components that do not meet \(Z\) contribute \(\le\|(1-\Pi_Z)u_0\|^2\le CN^{-4}\|u_0\|^2\) to \(\|u_0\|^2=\sum_\Omega\|\Pi_\Omega u_0\|^2\), by (3.5) with \(t=0\). Using (3.10) and then (4.1),
\[\|u_0\|^2\le2C_0\sum_\Omega\int_0^T\|bF_\Omega\|^2dt+C(\eta^2+N^{-4})\|u_0\|^2\le2C_0\int_0^T\|bF\|^2dt+C(\eta^2+N^{-4}+M^{-1})\|u_0\|^2\]
\[\le4C_0\int_0^T\|b\,e^{-itH_V^\Lambda}u_0\|^2dt+C(\eta^2+N^{-4}+M^{-1})\|u_0\|^2.\]
The last bracket tends to \(0\) as \(N\to\infty\), uniformly in \(\Lambda,n_0,V,u_0\). Choose \(N_0\) such that the last term is \(\le\frac12\|u_0\|^2\) for \(N\ge N_0\). Then \(C_1=8C_0\) works. ∎

## 5. Gluing the frequencies

**Lemma 5.** There is \(C_2=C_2(d,b,T,B)\) such that the following holds. Let \(\Lambda\) be primitive, \(V\) real, \(\|V\|_{L^\infty}\le B\), \(H=H_V^\Lambda\), let \(K\ge0\) be an integer with \(4^K\ge B\), and put \(\mathcal T_K=\chi_0(4^{-K}H)\), \(\mathcal T_k=\chi(4^{-k}H)\) for \(k>K\). Then for all \(u_0\in L^2(\mathbb T^d)\)
\[\|u_0\|^2=\sum_{k\ge K}\|\mathcal T_ku_0\|^2,\tag{5.1}\]
\[\sum_{k\ge K}\int_0^T\|b\,e^{-itH}\mathcal T_ku_0\|^2dt\le2\int_0^T\|b\,e^{-itH}u_0\|^2dt+C_24^{-K}\|u_0\|^2.\tag{5.2}\]

*Proof.* (5.1) is (3.4) and the spectral theorem. Let \(u(t)=e^{-itH}u_0\). Then \(b\,e^{-itH}\mathcal T_ku_0=b\mathcal T_ku=\mathcal T_k(bu)+[b,\mathcal T_k]u\), and \(\|[b,\mathcal T_k]\|\le C2^{-k}\) by (3.3) with \(h=2^{-k}\). So the left side of (5.2) is at most \(2\int_0^T\sum_k\|\mathcal T_k(bu)\|^2dt+2TC^2\sum_{k\ge K}4^{-k}\|u_0\|^2\). Use (5.1) for the function \(bu(t)\). ∎

## 6. There are no invisible solutions

**Lemma 6.1 (unique continuation, classical; proof included for completeness).** Let \(\phi\in H^2(\mathbb T^d)\), \(|\Delta\phi|\le c_0|\phi|\) a.e., and \(\phi=0\) a.e. on a non-empty open set. Then \(\phi=0\).

*Proof.* *Carleman estimate.* Let \(\rho>0\) and \(R=\{x\in\mathbb R^d:\rho/2<|x|<4\rho\}\). There are \(c,\tau_0>0\) such that
\[c\,\tau^3\int e^{2\tau/|x|}|w|^2dx\le\int e^{2\tau/|x|}|\Delta w|^2dx\tag{6.1}\]
for all \(\tau\ge\tau_0\) and all \(w\in H^2(\mathbb R^d)\) with compact support in \(R\). By density let \(w\in C_c^\infty(R)\). Put \(\psi=|x|^{-1}\), \(g=|x|^{-3}\), \(v=e^{\tau\psi}w\); indices denote derivatives and are summed. Then \(\psi_{ij}=3x_ix_j|x|^{-5}-\delta_{ij}|x|^{-3}\), so \(\psi_{ij}\xi_j\bar\xi_i\ge-g|\xi|^2\), \(\psi_{ij}\psi_i\psi_j=2|x|^{-7}\) and \(|\nabla\psi|^2=|x|^{-4}\). We have \(e^{\tau\psi}\Delta w=\mathcal Sv+\mathcal Av\) with the symmetric operator \(\mathcal S=\Delta+\tau^2|\nabla\psi|^2\) and the antisymmetric operator \(\mathcal A=-2\tau\nabla\psi\cdot\nabla-\tau\Delta\psi\). So \(\|e^{\tau\psi}\Delta w\|^2=\|\mathcal Sv\|^2+\|\mathcal Av\|^2+\langle[\mathcal S,\mathcal A]v,v\rangle\) and
\[\langle[\mathcal S,\mathcal A]v,v\rangle=4\tau\int\psi_{ij}v_j\bar v_i-\tau\int(\Delta^2\psi)|v|^2+4\tau^3\int\psi_{ij}\psi_i\psi_j|v|^2\ge-4\tau\int g|\nabla v|^2+8\tau^3\int|x|^{-7}|v|^2-C\tau\|v\|^2.\]
Integration by parts gives \(\int g|\nabla v|^2=-\operatorname{Re}\langle\mathcal Sv,gv\rangle+\frac12\int(\Delta g)|v|^2+\tau^2\int|x|^{-7}|v|^2\). So
\[-4\tau\int g|\nabla v|^2\ge-\|\mathcal Sv\|^2-4\tau^2\|gv\|^2-C\tau\|v\|^2-4\tau^3\int|x|^{-7}|v|^2.\]
Altogether \(\|e^{\tau\psi}\Delta w\|^2\ge4\tau^3\int|x|^{-7}|v|^2-C\tau^2\|v\|^2\) for \(\tau\ge1\), with \(C=C(d,\rho)\). This is \(\ge c\tau^3\|v\|^2\) for \(\tau\ge\tau_0\).

*Conclusion.* Regard \(\phi\) as a periodic function on \(\mathbb R^d\). Let \(X\) be the largest open set on which \(\phi=0\) a.e. Suppose \(X\ne\mathbb R^d\). Choose \(x_0\in X\) and let \(\rho\in(0,\infty)\) be its distance to \(\mathbb R^d\setminus X\); we may assume \(x_0=0\). Let \(\zeta\in C_c^\infty(\{|x|<3\rho\})\) with \(\zeta=1\) for \(|x|\le2\rho\), and \(w=\zeta\phi\). The support of \(w\) lies in \(\{\rho\le|x|\le3\rho\}\), and \(|\Delta w|\le c_0|w|+f\) with \(f=|2\nabla\zeta\cdot\nabla\phi+\phi\Delta\zeta|\in L^2\), \(f=0\) for \(|x|<2\rho\). By (6.1), if \(c\tau^3\ge4c_0^2\), then \(\frac c2\tau^3\int e^{2\tau/|x|}|w|^2\le2\int e^{2\tau/|x|}f^2\le2e^{\tau/\rho}\|f\|_{L^2}^2\). On \(|x|\le\frac32\rho\) we have \(e^{2\tau/|x|}\ge e^{4\tau/(3\rho)}\). Let \(\tau\to\infty\): \(\phi=0\) a.e. on \(\{|x|<\frac32\rho\}\). This contradicts the choice of \(\rho\). ∎

**Lemma 6.2.** Let \(1\le r\le d\), \(B>0\), and suppose that \(\mathcal O_{r'}(T',B)\) is true for all \(r'<r\) and all \(T'>0\). Let \(\Lambda\) be primitive of rank \(r\), \(n_0\in\mathbb Z^d\), \(V\in\mathcal V_B(\Lambda)\), \(H=H_V^\Lambda\), \(T>0\). If \(u\in L^2_{n_0+\Lambda}\) and \(be^{-itH}u=0\) for almost all \(t\in(0,T)\), then \(u=0\).

*Proof.* For \(T'>0\) let \(\mathcal N_{T'}\) be the space of all \(u\in L^2_{n_0+\Lambda}\) with \(be^{-itH}u=0\) for all \(t\in[0,T']\). ("Almost all" and "all" are the same by continuity.) \(\mathcal N_{T'}\) decreases when \(T'\) increases.

*\(\dim\mathcal N_{T'}<\infty\).* Take \(N_0,C_1,C_2\) from Prop. 4 and Lemma 5 for the time \(T'\), and \(K\) with \(4^K\ge B\), \(2^K\ge N_0\), \(C_1C_24^{-K}\le\frac12\). For \(k>K\) we have \(\mathcal T_ku=\tilde\chi(4^{-k}H)\mathcal T_ku\in L^2_{n_0+\Lambda}\), so Prop. 4 applies to \(\mathcal T_ku\) with \(N=2^k\). For \(u\in\mathcal N_{T'}\) we get from (5.1), Prop. 4 and (5.2): \(\|u\|^2\le\|\mathcal T_Ku\|^2+C_1C_24^{-K}\|u\|^2\). So \(\mathcal T_K=\chi_0(4^{-K}H)\) is injective on \(\mathcal N_{T'}\). On \(L^2_{n_0+\Lambda}\) the operator \(H_0^\Lambda\) has finite-dimensional spectral subspaces for bounded intervals, because \(n\mapsto P_\Lambda n\) is an isometry on \(n_0+\Lambda\) by (0.3). So \(H_0^\Lambda\) has compact resolvent there, and so has its bounded perturbation \(H\). Hence \(\mathcal T_K\) has finite rank on \(L^2_{n_0+\Lambda}\).

*Invariance.* \(T'\mapsto\dim\mathcal N_{T'}\) is a nonincreasing function with values in \(\{0,1,2,\dots\}\). So there are \(0<T_1<T_2<T\) with \(\mathcal N_{T_1}=\mathcal N_{T_2}=:\mathcal N\). For \(u\in\mathcal N\) and \(0\le\sigma\le T_2-T_1\) we have \(e^{-i\sigma H}u\in\mathcal N_{T_2-\sigma}\subset\mathcal N_{T_1}=\mathcal N\). By iteration \(e^{-i\sigma H}\mathcal N\subset\mathcal N\) for all \(\sigma\ge0\). A continuous semigroup on a finite-dimensional space is differentiable, so \(\mathcal N\) lies in the domain of \(H\) and \(H\mathcal N\subset\mathcal N\).

*End.* If \(\mathcal N\ne0\), the symmetric operator \(H|_{\mathcal N}\) has an eigenvector \(\phi\in\mathcal N\), \(\phi\ne0\), \(H\phi=\lambda\phi\). Since \(\phi\in\mathcal N_{T_1}\), \(b\phi=0\), so \(\phi=0\) a.e. on the non-empty open set \(\{b\ne0\}\). By (0.2) \(-\Delta\phi=(\lambda+c-V)\phi\) with a constant \(c\). So \(\phi\in H^2(\mathbb T^d)\) and \(|\Delta\phi|\le c_0|\phi|\). Lemma 6.1 gives \(\phi=0\), a contradiction. So \(\mathcal N=0\), and \(\mathcal N_T\subset\mathcal N_{T_1}=0\). ∎

## 7. Proof of the induction step (IND)

Let \(1\le r\le d\), let \(\mathcal O_{r'}(T',B')\) be true for all \(r'<r\) and all \(T',B'>0\), and suppose that \(\mathcal O_r(T,B)\) is false for some \(T,B>0\). Then there are primitive \(\Lambda_j\) of rank \(r\), \(n_j\in\mathbb Z^d\), \(V_j\in\mathcal V_B(\Lambda_j)\) and \(u_j\in L^2_{n_j+\Lambda_j}\) with
\[\|u_j\|=1,\qquad\int_0^T\|b\,e^{-itH_j}u_j\|^2dt\to0,\qquad H_j:=H_{V_j}^{\Lambda_j}.\tag{7.1}\]
Let \(N_0,C_1\) be the constants of Prop. 4 and \(C_2\) that of Lemma 5, for \(T,B\).

*Step 1: a subsequence.* For \(\ell\in\mathbb N\) let \(\Lambda_j^{(\ell)}\) be the intersection of \(\mathbb Z^d\) with the span of \(\{k\in\Lambda_j:|k|\le\ell\}\). It is a primitive subgroup of \(\Lambda_j\). For fixed \(\ell\) only finitely many subgroups can occur. By a diagonal argument we pass to a subsequence such that for every \(\ell\) the group \(\Lambda_j^{(\ell)}=:\Lambda^{(\ell)}\) does not depend on \(j\) for \(j\ge j(\ell)\). The groups \(\Lambda^{(1)}\subset\Lambda^{(2)}\subset\dots\) are primitive of rank \(\le r\), so \(\Lambda^{(\ell)}=\Lambda'\) for all \(\ell\ge\ell_0\), and \(\Lambda'\subset\Lambda_j\) for large \(j\).

- Case A: \(\operatorname{rk}\Lambda'=r\). Then \(\Lambda_j=\Lambda'\) for all large \(j\).
- Case B: \(\operatorname{rk}\Lambda'<r\). Then \(\ell_j:=\min\{|k|:k\in\Lambda_j\setminus\Lambda'\}\to\infty\), because \(\ell_j>\ell\) if \(\ell\ge\ell_0\) and \(j\ge j(\ell)\).

*Step 2: Case B is impossible.* Let \(K_j\) be the largest integer with \(N_j:=2^{K_j}\le\ell_j\). For large \(j\) we have \(4^{K_j}\ge B\) and \(N_j\ge N_0\). Define \(\mathcal T_k\), \(k\ge K_j\), as in Lemma 5 with \(H=H_j\), \(K=K_j\).

*Low frequencies.* Let \(f_j=\mathcal T_{K_j}u_j=\chi_0(4^{-K_j}H_j)u_j\). Then \(f_j=\tilde\chi_0(N_j^{-2}H_j)f_j\). Let \(W_j\) be the function \(V_M\) for \(V=V_j\), \(M=\ell_j\), and let \(F_j(t)=e^{-it(H_0^{\Lambda_j}+W_j)}f_j\). By (3.6) with \(\epsilon=\frac s{2(d+2)}\), \(N=N_j\le\ell_j\), \(M=\ell_j\):
\[\sup_{0\le t\le T}\|e^{-itH_j}f_j-F_j(t)\|\le\eta_j\|f_j\|,\qquad\eta_j=C\big(\ell_j^{-\frac s{2(d+2)}}+N_j^{-2}\big)\to0.\]
\(\hat W_j(k)\ne0\) is possible only for \(k\in\Lambda_j\) with \(|k|<\ell_j\), hence only for \(k\in\Lambda'\). So \(W_j\in\mathcal V_B(\Lambda')\). Decompose \(n_j+\Lambda_j\) into the cosets \(m+\Lambda'\), and let \(F_{j,m}=\Pi_{m+\Lambda'}F_j=e^{-it(H_0^{\Lambda_j}+W_j)}\Pi_{m+\Lambda'}f_j\) (both \(H_0^{\Lambda_j}\) and \(W_j\) commute with \(\Pi_{m+\Lambda'}\)). By \(\mathcal O_{\operatorname{rk}\Lambda'}(T,B)\), with constant \(C'\), and (0.2): \(\|\Pi_{m+\Lambda'}f_j\|^2\le C'\int_0^T\|bF_{j,m}\|^2dt\). The difference \(\|bF_j\|^2-\sum_m\|bF_{j,m}\|^2\) is the quadratic form at \(F_j\) of an operator with matrix entries \(\widehat{b^2}(n-n')\), where \(n-n'\in\Lambda_j\setminus\Lambda'\), so \(|n-n'|\ge\ell_j\). By (0.1) its norm is \(\le\ell_j^{-1}\|b^2\|_A\). Therefore
\[\|f_j\|^2\le C'\int_0^T\|bF_j\|^2dt+\frac{C'T\|b^2\|_A}{\ell_j}\|f_j\|^2\le2C'\int_0^T\|b\,e^{-itH_j}f_j\|^2dt+C'\Big(2T\|b\|_{L^\infty}^2\eta_j^2+\frac{T\|b^2\|_A}{\ell_j}\Big)\|f_j\|^2.\]
For large \(j\) this gives \(\|f_j\|^2\le4C'\int_0^T\|b\,e^{-itH_j}f_j\|^2dt\).

*High frequencies.* For \(k>K_j\) Prop. 4 with \(N=2^k\ge N_0\) gives \(\|\mathcal T_ku_j\|^2\le C_1\int_0^T\|b\,e^{-itH_j}\mathcal T_ku_j\|^2dt\).

*Sum.* By (5.1), (5.2) and (7.1)
\[1=\sum_{k\ge K_j}\|\mathcal T_ku_j\|^2\le\max(4C',C_1)\Big(2\int_0^T\|b\,e^{-itH_j}u_j\|^2dt+C_24^{-K_j}\Big)\to0,\]
a contradiction.

*Step 3: Case A is impossible.* Now \(\Lambda_j=\Lambda\) for all \(j\).

*Reduction to one coset.* \(P_\Lambda\mathbb Z^d\) is a subgroup of \(\frac1g\mathbb Z^d\), where \(g\) is the Gram determinant of a basis of \(\Lambda\). So \(P_\Lambda\mathbb Z^d/\Lambda\) is finite. Passing to a subsequence and changing the representatives \(n_j\) of \(n_j+\Lambda\), we may assume \(P_\Lambda n_j=P_\Lambda n_1\) for all \(j\). Let \(m_j=n_1-n_j\), so \(P_\Lambda m_j=0\). Multiplication by \(e_{m_j}\) is unitary, maps \(L^2_{n_j+\Lambda}\) onto \(L^2_{n_1+\Lambda}\), and commutes with \(H_0^\Lambda\) (since \(P_\Lambda(n+m_j)=P_\Lambda n\)), with \(V_j\) and with \(b\). So we may replace \(u_j\) by \(e_{m_j}u_j\) and assume \(u_j\in L^2_{n_1+\Lambda}\) for all \(j\).

*Limits.* Pass to a subsequence with \(u_j\rightharpoonup u\) weakly in \(L^2_{n_1+\Lambda}\) and, by (1d), \(V_j\to V\in\mathcal V_B(\Lambda)\) a.e. Let \(H=H_V^\Lambda\). For \(\phi\in L^2\) and \(t\in[0,T]\), Duhamel gives \(\|e^{itH_j}\phi-e^{itH}\phi\|\le\int_0^T\|(V_j-V)e^{i\sigma H}\phi\|d\sigma\to0\) by dominated convergence. So \(\langle e^{-itH_j}u_j,\phi\rangle=\langle u_j,e^{itH_j}\phi\rangle\to\langle u,e^{itH}\phi\rangle\), i.e. \(e^{-itH_j}u_j\rightharpoonup e^{-itH}u\) weakly for every \(t\in[0,T]\). By weak lower semicontinuity and Fatou \(\int_0^T\|be^{-itH}u\|^2dt\le\liminf_j\int_0^T\|be^{-itH_j}u_j\|^2dt=0\). Lemma 6.2 gives \(u=0\).

*Contradiction.* Let \(K\) be an integer with \(4^K\ge B\) and \(2^K\ge N_0\). By (5.1), Prop. 4 for \(k>K\), and (5.2), as in Step 2,
\[1=\|u_j\|^2\le\|\chi_0(4^{-K}H_j)u_j\|^2+C_1\Big(2\int_0^T\|b\,e^{-itH_j}u_j\|^2dt+C_24^{-K}\Big).\tag{7.2}\]
By (3.2), \(\|\chi_0(4^{-K}H_j)u_j\|\le\|\chi_0(4^{-K}H_0^\Lambda)u_j\|+C4^{-K}\) with \(C\) independent of \(j\) and \(K\). For fixed \(K\) the operator \(\chi_0(4^{-K}H_0^\Lambda)\) has finite rank on \(L^2_{n_1+\Lambda}\), and \(u_j\rightharpoonup0\), so \(\|\chi_0(4^{-K}H_0^\Lambda)u_j\|\to0\) as \(j\to\infty\). Hence \(1\le C^24^{-2K}+C_1C_24^{-K}\) for every such \(K\). This is false for large \(K\).

Both cases are impossible, so (IND) is proved. This proves Theorem 1 and Statement 1. ∎

## 8. Where the regularity of \(V\) is used

- In (3.6), through (1.1): some power of \(M\) is gained, and this beats the Strichartz loss \(N^\epsilon\) because \(M=N^\delta\) with a fixed \(\delta=\delta(d)>0\). This is the only place where a *rate* is needed. For a general \(V\in L^\infty\) one only has \(\|V-V_M\|_{L^{d+2}}\to0\) without a rate, and then this proof does not work.
- In (1d), in Case A: compactness in \(L^1\) of the class of potentials.
- The proof works for every real \(V\in L^\infty\) with \(\|V(\cdot-y)-V\|_{L^1}\le B|y|^s\), so also for bounded functions of bounded variation directly. No semiclassical measures are used, so there is no list of places in the proof of Anantharaman and Macia to be modified.

---

# PART II. PROOF OF STATEMENT 2

## 9. Patterns of high complexity

Let \([n]=\{1,\dots,n\}\). For \(n,K\in\mathbb N\) let \(\mathcal F(n,K)\) be the set of all \(\sigma\subset[n]^3\) with \(1_\sigma=\Phi(\gamma_1,\dots,\gamma_K)\) for some functions \(\gamma_i:[n]^3\to[K]\), each depending on at most two of the three coordinates, and some \(\Phi:[K]^K\to\{0,1\}\). Then \(\#\mathcal F(n,K)\le(3K^{n^2})^K\,2^{K^K}\). For fixed \(K\) this is less than \(2^{n^3}\) when \(n\) is large. So for every \(K\) we can fix \(n_K\in\mathbb N\) and a set \(\sigma_K\subset[n_K]^3\) with \(\sigma_K\notin\mathcal F(n_K,K)\).

## 10. Construction of \(E\)

Let \(Q_1,Q_2,\dots\) be a countable base of the topology of \(\mathbb T^d\) that consists of open cubes of side \(<\pi\). Enumerate \(\mathbb N\times\mathbb N=\{(i_j,K_j):j=1,2,\dots\}\). We choose open sets \(U_1,U_2,\dots\) one after the other; each is empty or a finite union of open cubes. Suppose \(U_m\) is chosen for \(m<j\). Let \(G_j=Q_{i_j}\setminus\bigcup_{m<j}\overline{U_m}\), an open set. If \(G_j=\emptyset\), let \(U_j=\emptyset\). Otherwise let \(n=n_{K_j}\), choose a closed cube \(p^j+[0,n\eta_j]^d\subset G_j\) with \(\eta_j>0\), and put
\[c^j_\alpha=p^j+\prod_{i=1}^3\big((\alpha_i-1)\eta_j,\alpha_i\eta_j\big)\times(0,\eta_j)^{d-3}\quad(\alpha\in[n]^3),\qquad U_j=\bigcup_{\alpha\in\sigma_{K_j}}c^j_\alpha.\]
We may take \(\eta_j\) as small as we like. Since \(d\ge3\), we can require
\[2d\,n^3\eta_j^{d-1}\le2^{-j},\qquad n^3\eta_j^d\le2^{-j-2},\qquad n^3\eta_j^d\le2^{-j}\frac{\eta_m^d}{2n_{K_m}^3}\ \text{ for all }m<j\text{ with }G_m\ne\emptyset.\tag{10.1}\]
Let \(E=\mathbb T^d\setminus\bigcup_jU_j\).

(E1) *\(E\) is closed and \(|E|>0\)*, since \(|\mathbb T^d\setminus E|\le\sum_j2^{-j-2}=\frac14<(2\pi)^d\).

(E2) *\(1_E\in W^{s,1}(\mathbb T^d)\) for every \(s\in(0,1)\).* The \(U_j\) are pairwise disjoint, so \(1_{\mathbb T^d\setminus E}\) is the sum of the functions \(1_{c^j_\alpha}\), \(\alpha\in\sigma_{K_j}\). For a cube \(c\) of side \(\eta\) we have \(\|1_c(\cdot-y)-1_c\|_{L^1}\le2\eta^{d-1}\sum_i|y_i|\le2d\,\eta^{d-1}|y|\). By (10.1) \(\|1_E(\cdot-y)-1_E\|_{L^1}\le\sum_j2^{-j}|y|=|y|\). So \(\iint|1_E(x)-1_E(x')||x-x'|^{-d-s}dx\,dx'\le\int_{[-\pi,\pi]^d}|y|^{1-d-s}dy<\infty\).

(E3) *The patterns survive.* Let \(G_m\ne\emptyset\), \(n=n_{K_m}\), \(\alpha\in[n]^3\). If \(\alpha\in\sigma_{K_m}\), then \(c^m_\alpha\cap E=\emptyset\). If \(\alpha\notin\sigma_{K_m}\), then \(c^m_\alpha\) is disjoint from \(U_1,\dots,U_m\), and by (10.1) \(|c^m_\alpha\setminus E|\le\sum_{j>m}|U_j|\le\sum_{j>m}2^{-j}\frac{|c^m_\alpha|}{2n^3}<\frac{|c^m_\alpha|}{2n^3}\).

(E4) *If \(|E\cap Q_i|>0\), then \(G_j\ne\emptyset\) for every \(j\) with \(i_j=i\).* The set \(E\cap\overline{U_m}\subset\partial U_m\) is a null set. So \(|G_j|\ge|E\cap Q_i|>0\).

## 11. \(1_E\) is not in the algebra

Let \(\mathcal A\) be the algebra of Statement 2, with complex scalars (this contains the algebra with real scalars). It is the closure of the algebra generated by the functions in (a) and (b). Suppose that \((t,x)\mapsto1_E(x)\) is a.e. equal to an element of \(\mathcal A\). Then there are functions \(f=(f_1,\dots,f_m)\) of type (a), \(g=(g_1,\dots,g_l)\) of type (b), and a complex polynomial \(P\) in \(m+l\) variables such that \(|1_E(x)-P(f(t,x),g(t,x))|\le\frac18\) for almost every \((t,x)\). Choose \(\eta\in(0,1]\) such that \(|P(z,w)-P(z',w')|\le\frac18\) whenever all entries are bounded by \(1+\max_{i}(\sup|f_i|,\sup|g_i|)\) and corresponding entries differ by at most \(\eta\).

*Freezing \(f\) and \(t\).* Almost every \((t,x)\) is a point of continuity of all \(f_i\), and the set of \((t,x)\) for which \(x\) is a density point of \(E\) has positive measure. So there is \((t_0,x_0)\) with both properties. Put \(z=f(t_0,x_0)\). There are \(\rho>0\) and a cube \(Q_i\ni x_0\) of the base such that all entries of \(f-z\) are \(\le\eta\) in modulus on \((t_0-\rho,t_0+\rho)\times Q_i\). Also \(|E\cap Q_i|>0\). So \(|1_E(x)-P(z,g(t,x))|\le\frac14\) for a.e. \((t,x)\in(t_0-\rho,t_0+\rho)\times Q_i\). By Fubini we can fix \(t\) such that this holds for a.e. \(x\in Q_i\) and such that the functions \(g_\iota(t,\cdot)\) are measurable. Each of them depends on at most two of the variables \(x_1,\dots,x_d\).

*Discretising \(g\).* Choose measurable \(\tilde g_\iota\) with finitely many values that depend on the same variables as \(g_\iota(t,\cdot)\) and satisfy \(|\tilde g_\iota-g_\iota(t,\cdot)|\le\eta\) everywhere. Then \(|1_E-P(z,\tilde g)|\le\frac38\) a.e. on \(Q_i\). So
\[1_E(x)=\Phi(\tilde g_1(x),\dots,\tilde g_l(x))\quad\text{for a.e. }x\in Q_i,\qquad\Phi(w)=1\text{ if }\operatorname{Re}P(z,w)>\tfrac12,\ \Phi(w)=0\text{ otherwise}.\tag{11.1}\]
Let \(K\) be a number that is at least \(l\) and at least the number of values of each \(\tilde g_\iota\).

*Contradiction.* Let \(j\) be the index with \((i_j,K_j)=(i,K)\). By (E4) \(G_j\ne\emptyset\), so the pattern \(\sigma_K\) was used in \(Q_i\) at step \(j\). Let \(n=n_K\). Choose independent random numbers: \(y_i^\nu\) (\(i=1,2,3\), \(\nu\in[n]\)) uniformly distributed in \(p^j_i+((\nu-1)\eta_j,\nu\eta_j)\), and \(y'\) uniformly distributed in \((p^j_4,\dots,p^j_d)+(0,\eta_j)^{d-3}\). For \(\alpha\in[n]^3\) the point \(Y_\alpha=(y_1^{\alpha_1},y_2^{\alpha_2},y_3^{\alpha_3},y')\) is uniformly distributed in \(c^j_\alpha\subset Q_i\). By (E3), with probability \(>\frac12\) we have \(Y_\alpha\in E\) for all \(\alpha\notin\sigma_K\) (at most \(n^3\) events, each failing with probability \(<\frac1{2n^3}\)). For \(\alpha\in\sigma_K\) we always have \(Y_\alpha\notin E\). With probability 1, (11.1) holds at all points \(Y_\alpha\). Fix one realisation with all these properties. Then
\[1_{[n]^3\setminus\sigma_K}(\alpha)=\Phi\big(\tilde g_1(Y_\alpha),\dots,\tilde g_l(Y_\alpha)\big)\qquad\text{for all }\alpha\in[n]^3.\]
Each function \(\alpha\mapsto\tilde g_\iota(Y_\alpha)\) depends on at most two of \(\alpha_1,\alpha_2,\alpha_3\) and has at most \(K\) values, and \(l\le K\). So \(\sigma_K\in\mathcal F(n_K,K)\) (use \(1-\Phi\)). This contradicts the choice of \(\sigma_K\). ∎

*Remark.* By Part I, Statement 1 holds for \(V=1_E\) with this set \(E\).

---

# PART III. CHECKS (reading the proof as a hostile referee)

I reread Parts I and II line by line and recomputed every displayed formula. The points below are the ones where a proof of this kind can break. I found no gap.

**Sources.** The only paper opened was arXiv:1403.5335. The quotation in 3.1 was compared with its source text; wording, exponents and theorem number agree. The statement at the top was compared with the task text by a program; it is identical. The repository was not opened, and nothing was searched on the web.

**Part I**

1. *Quantifiers.* Theorem 1 claims one constant for all primitive \(\Lambda\), all cosets and all \(V\in\mathcal V_B(\Lambda)\). Statement 1 is the case \(\Lambda=\mathbb Z^d\), \(n_0=0\). The time \(T>0\), the non-empty open set \(\omega\), the exponent \(s\in(0,1)\) and the dimension \(d\ge1\) are arbitrary.
2. *The black box.* Hypotheses of the quoted theorem: \(n=d+1\ge2\); \(\theta_i=1\in(\frac12,2)\); \(|I|=1\); the endpoint \(p=p_d\) is allowed; the frequencies lie in a cube centred at \(0\) (after the Galilei shift in Lemma 3.1). The first exponents are \(p_1=6\), \(p_2=4\), \(p_3=\frac{10}3\), \(p_4=3\). The theorem is applied only to the free evolution. The perturbed solution enters through Duhamel's formula, and there only \(\|Vu(\tau)\|\le B\|u_0\|\) is used.
3. *Frequency localisation.* The data are localised by functions of \(H_V^\Lambda\). These commute with the flow, so the localisation is preserved for all times. Passing to localisation in Fourier space costs \(O(N^{-2})\), uniformly in \(V\), by (3.5). A commutator of \(V\) with a cut-off is never used. Only the smooth function \(b\) is commuted, in (3.3).
4. *\(\|V_M\|_{L^\infty}\le B\).* This is needed for \(\|D\|\le B\) in Lemma 3.5 and for \(W^\Omega\in\mathcal V_B(\Lambda_\Omega)\) in Section 4. It holds because the kernel \(J\) is nonnegative. A sharp cut-off in frequency would not give it.
5. *Uniformity.* The constants in (3.1)–(3.3), (3.5), (3.6), (3.9), (3.10) and Lemma 3.4 do not depend on \(\Lambda\), \(n_0\) or the number of clusters, and they depend on \(V\) only through \(B\). The errors in (4.3) are proportional to \(\|\Pi_\Omega u_0\|\), so their squares add up to \(\eta^2\|u_0\|^2\). (3.10) is one operator norm bound for all clusters together.
6. *Order of the choices, no circularity.* \(a_d\) depends only on \(d\). Then come \(\delta\), \(\epsilon\), then \(N_0,C_1\) (they depend on the constants of the lower ranks), then \(K\), then \(j\to\infty\). Rank \(r\) uses only ranks \(<r\). Lemma 6.2 needs the lower ranks for every time \(T'>0\); this is why each step of the induction treats all \(T\) and \(B\).
7. *Change of the lattice.* On a coset of \(\Lambda'\) the operators \(H_0^\Lambda\) and \(H_0^{\Lambda'}\) differ by a constant. It depends on the coset, but it only produces a phase, which \(|b\,e^{-itH}f|\) does not see. In (4.3) both evolutions have the same phase.
8. *Clusters at the edge of the shell.* A cluster that meets \(Z\) may leave \(Z\). This is harmless: Lemma 3.4 needs only one point of \(\Omega\) with \(|P_\Lambda n|>M^{a_d}\), and (4.2) and (4.3) treat the whole cluster. The clusters that do not meet \(Z\) carry at most \(CN^{-4}\|u_0\|^2\).
9. *A small case by hand.* Let \(r=1\), \(\Lambda=\mathbb Zk\), \(|k|\to\infty\) and \(2n_0\cdot k=|k|^2\). Then \(|n_0|=|n_0-k|\), so \(e_{n_0}\) and \(e_{n_0-k}\) are in exact resonance, and one could fear that the constant grows along such a sequence of lattices. But the coupling is \(\hat V(k)\), the cross term in the observation is \(\widehat{b^2}(k)\), and both tend to \(0\) uniformly in \(V\in\mathcal V_B\). For \(\hat V(k)\) take \(y=\pi k/|k|^2\): then \(2|\hat V(k)|\le(2\pi)^{-d}\|V(\cdot-y)-V\|_{L^1}\le CB|k|^{-s}\). So the constant stays bounded, as Theorem 1 claims.
10. *The proof does not prove too much.* It needs \(N^\epsilon\|V-V_M\|_{L^{d+2}}\to0\) with \(M=N^\delta\), hence a rate in (1.1). For arbitrary \(V\in L^\infty\) there is no rate. So the case of all bounded \(V\), \(d\ge4\), is not covered.
11. *Carleman estimate.* The Hessian identities, the conjugation and the commutator formula in the proof of Lemma 6.1 were also verified by computer algebra for \(d=1,2,3\).

**Part II**

12. *Later removals do not destroy earlier patterns.* This is the third condition in (10.1) and (E3). The size \(\eta_j\) is chosen after \(n_{K_j}\) and after all earlier \(\eta_m\), so all conditions in (10.1) can be satisfied. The first one uses \(d-1>0\).
13. *Every pattern occurs where it is needed.* The point \(x_0\) and the cube \(Q_i\) are found only after \(f,g,P\) are given. So every base cube with \(|E\cap Q_i|>0\) must contain every pattern \(\sigma_K\). This is (E4) together with the enumeration of all pairs \((i,K)\).
14. *Closure.* An element of the norm closure is approximated up to \(\frac18\) by one polynomial in finitely many generators. This is enough, because \(1_E\) has only the values \(0\) and \(1\) and the total error is \(\frac38<\frac12\).
15. *The variable \(t\).* After \(t\) is fixed by Fubini, a function of type (b) depends on at most two of \(x_1,\dots,x_d\). The variables \(x_4,\dots,x_d\) have the same value \(y'\) at all points \(Y_\alpha\). The assumption \(d\ge3\) is used because the patterns live in three space variables.

**Computer checks.** These are sanity checks. No step of the proofs depends on them.

- *Lemma 3.5* on finite boxes for \(d=1,2,3\), random \(W\) and \(b^2\) replaced by a random polynomial: \([H_0,S]=W-D\) up to \(10^{-13}\). The errors were at most \(0.59\) times the bound \((2+2tB)\|S\|\) and at most \(0.16\) times the bound \((2+2TB)\|S'\|\) from the proof.
- *Lemma 3.4* with \(M=2\), in windows around points of different size (clusters cut by the window were ignored). For \(d=2\) and centres of size 60 to 8485: rank \(\le1\), \(|P_{\Lambda_\Omega}n|\le2.1\), diameter \(\le4.2\). Rank 2 occurred only near the origin. For \(d=3\) and centres of size 200 to 3464: rank \(\le2\), \(|P_{\Lambda_\Omega}n|\le10.6\), diameter \(\le19.7\). The bounds do not grow with the size of the centre.
- The identity behind (3.4), the Galilei identity in Lemma 3.1 and the counting in Section 9 were tested numerically. By the counting bound, patterns outside \(\mathcal F(n,K)\) exist for \(K=1,2,3,4\) already with \(n=2,3,6,11\).
- *Lemma 3.3* for discontinuous \(V\), with the Fejér kernel in place of \(J\). The table shows the numerically computed norm of \(e^{-itH_V}-e^{-itH_{V_M}}\) on the frequencies \(N/2\le|n|\le2N\).

| \(V\) = indicator function of | \(t\) | \(M\) | \(N\) | norm |
|---|---|---|---|---|
| an interval, \(d=1\) | maximum over \(\frac14,\frac12,1\) | \(N^{1/2}\) | 16, 32, 64, 128 | 0.0211, 0.0096, 0.0048, 0.0024 |
| a disc, \(d=2\) | \(1\) | \(N^{1/2}\) | 4, 8, 16, 32 | 0.265, 0.142, 0.088, 0.047 |
| a disc, \(d=2\) | \(1\) | \(N^{1/3}\) | 4, 8, 16, 32 | 0.301, 0.176, 0.119, 0.079 |

For the disc, \(\sup|V-V_M|\) stayed between 0.59 and 0.74. So the norm decreases although \(V-V_M\) is not small in \(L^\infty\), as (3.6) says.

# VERDICT

- Statement 1: RECONSTRUCTED (the statement is true for every \(d\ge1\); complete proof in Part I, with a constant that is uniform for \(V\) in bounded subsets of \(L^\infty\cap W^{s,1}\)).
- Statement 2: RECONSTRUCTED (the statement is true for every \(d\ge3\); complete proof in Part II).
