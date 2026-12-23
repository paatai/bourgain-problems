# CONSTRUCTOR-C — Theorem C: the RNP is determined by the subspaces with a Schauder basis (P003)

Status: SOLVED-CLAIM of the constructor, 22 December 2026, not yet audited. Real scalars. "Subspace" = closed subspace.
For spaces that fail the CPCP the proof quotes Theorem B of `CONSTRUCTOR.md` (Section 5 there, sha256 of the file `a67894e60949a1fc3726c96c858baaa6d8e25504a93974bcdc23fb14dbe2d36f`; audited in `AUDIT-B.md`). The additions to its proof which the audit asks for are in Appendix A.
For spaces with the CPCP the proof is given here in full (Sections 1-5).
Version 2. The first version had the sha256 `918c4b7a4d1522918d4f56957ad6ed226835e06164c58765a982ead0ae5dfca7`. Sections 1-6 and 9 are the same in both versions, letter by letter. Changed: this head, Section 0 (statement of Theorem B, "real"), Sections 7 and 8 (scope, credits), new Appendix A.

## 0. Statement

**Theorem C.** Let \(X\) be a real Banach space that fails the Radon-Nikodym property (RNP). Then \(X\) has a closed subspace that has a Schauder basis (with basis constant at most 114) and fails the RNP.

Consequently a real Banach space has the RNP if and only if each of its closed subspaces with a Schauder basis has the RNP. This is a positive answer (for real scalars) to Problem 1 of J. Bourgain, *Dentability and finite-dimensional decompositions*, Studia Math. 67 (1980), 135-148: "If every subspace of X possessing a Schauder basis possesses the RNP, then need X also possess it?"

**Definition.** \(X\) has the CPCP if for every nonempty bounded convex set \(A\subset X\) and every \(\varepsilon>0\) there is a weakly open set \(U\subset X\) with \(U\cap A\ne\emptyset\) and \(\operatorname{diam}(U\cap A)<\varepsilon\). (This is the definition in `CONSTRUCTOR.md`.) \(X\) has the PCP if the same holds for every nonempty bounded set \(A\subset X\), convex or not.

It makes no difference whether all bounded convex sets are used in the definition or only the closed ones: let \(A\) be bounded and convex, \(K\) its norm closure, and let \(U\) be weakly open with \(U\cap K\neq\emptyset\), \(\operatorname{diam}(U\cap K)<\varepsilon\). As \(U\) is norm open and \(A\) is norm dense in \(K\), \(U\cap A\ne\emptyset\); and \(\operatorname{diam}(U\cap A)\le\operatorname{diam}(U\cap K)<\varepsilon\).

**Division of the proof.**

- If \(X\) fails the CPCP, we quote:

  **Theorem B** (`CONSTRUCTOR.md`, Section 5, with the additions in Appendix A). Let \(X\) be a real Banach space that fails the CPCP. Then \(X\) has a closed subspace with a Schauder basis, with basis constant at most 90, that fails the PCP, and hence fails the RNP. (A space with the RNP has the PCP.)
- If \(X\) has the CPCP: this is the following theorem. Its proof fills Sections 1-5. It uses neither Theorem A nor Theorem B of `CONSTRUCTOR.md`.

**Theorem C'.** Let \(X\) be a real Banach space that has the CPCP and fails the RNP. Then \(X\) has a closed subspace with a Schauder basis, with basis constant at most 114, that fails the RNP.

**Idea of the proof of Theorem C'.** As in Bourgain's paper we build a tree \(S\) of points \(x_s\) in small cells such that \(x_s\) is almost a convex combination of its successors. But we treat one node at a time, so every node \(s\) gets its own block \(D_s\) of a finite-dimensional decomposition, and every convex combination is used in two separated copies. Then we choose in \(S\) a random dyadic subtree. The averages over the \(n\)-th level of this subtree form almost a martingale, and its increments are *flat*: their components in the blocks \(D_s\) are at most \(3\cdot2^{-n}\). If all these martingales converge, the limits form a bounded dyadic tree in a space with blocks of dimension at most 2, hence with a basis. If one of them diverges, \(X\) contains \(\ell_1^n\) uniformly, and flat vectors can be put into a space with a good basis by adding small multiples of \(\ell_1^n\)-vectors (Lemma 9). So the divergent martingale can be moved into a space with a basis.

**Facts used from the literature.**

- **(R1)** If \(X\) fails the RNP, there are a probability space \((\Omega,\Sigma,P)\) and a bounded linear operator \(T:L_1(P)\to X\) that is not representable, i.e. there is no bounded strongly measurable \(g:\Omega\to X\) with \(Tf=\int fg\,dP\) for all \(f\in L_1(P)\). [Diestel-Uhl, *Vector Measures*, III.1.]
- **(R2)** If \(Y\) has the RNP, every uniformly bounded \(Y\)-valued martingale on a probability space converges almost surely. [Chatterji, Math. Scand. 22 (1968); Diestel-Uhl, V.2.] So a space in which some bounded martingale diverges with positive probability fails the RNP.
- **(R3)** (Pisier; Maurey-Pisier) For every Banach space \(X\) at least one of the following holds.
  - **(T)** \(X\) has type \(p\) for some \(p\in(1,2]\).
  - **(L)** For every \(N\in\mathbb N\) there are \(e_1,\dots,e_N\in X\) with \(\frac12\sum|a_i|\le\|\sum a_ie_i\|\le\sum|a_i|\) for all \(a_i\in\mathbb R\).

  [G. Pisier, C. R. Acad. Sci. Paris 277 (1973), 991-994; B. Maurey, G. Pisier, Studia Math. 58 (1976), 45-90. In other words: a space that is not B-convex contains \(\ell_1^N\) uniformly, with constants arbitrarily near to 1, and a B-convex space has some type \(p>1\).]
- **(R4)** An Auerbach basis: every space of dimension 2 has a basis \(e_1,e_2\) with biorthogonal functionals \(e_1^*,e_2^*\), all four of norm 1.

**Notation.** In the whole text \(X\) is a real Banach space, and all scalars, coefficients and functionals are real. \(X^*\) is the dual, \(B_X\) the closed unit ball, \(S_{X^*}\) the unit sphere of \(X^*\). For a finite \(F\subset X^*\), \(\ker F=\bigcap_{\varphi\in F}\ker\varphi\). The basis constant of a finite or infinite basis is the supremum of the norms of its partial sum projections. \(\#\) is the number of elements.

## 1. Tools

### 1.1 The operator

Let \((\Omega,\Sigma,P)\) be a probability space and \(T:L_1(P)\to X\) linear with \(\|T\|\le1\). For \(A\in\Sigma\) with \(P(A)>0\) let
\[D(A)=\{f\in L_1(P):f\ge0,\ \textstyle\int f\,dP=1,\ f=0\text{ a.e. outside }A\},\qquad C(A)=T(D(A)).\]
\(C(A)\) is a nonempty convex subset of \(B_X\), in general not closed. If \(A_1\subset A\), then \(C(A_1)\subset C(A)\). For \(\varphi\in X^*\) let \(h_\varphi\in L_\infty(P)\) be the function with \(\varphi(Tf)=\int fh_\varphi\,dP\), \(f\in L_1(P)\). For \(y\in C(A)\) we have

(1.1) \(\operatorname{ess\,inf}_Ah_\varphi\le\varphi(y)\le\operatorname{ess\,sup}_Ah_\varphi\).

Hence, for \(y\in C(A)\) and \(\rho>0\),

(1.2) the sets \(\{\omega\in A:h_\varphi(\omega)\ge\varphi(y)-\rho\}\) and \(\{\omega\in A:h_\varphi(\omega)\le\varphi(y)+\rho\}\) have positive measure.

(If the first set is a null set, then \(h_\varphi<\varphi(y)-\rho\) a.e. on \(A\), and (1.1) gives \(\varphi(y)\le\varphi(y)-\rho\). The second set is treated in the same way.)

**Lemma 1.** If \(X\) fails the RNP, there are \((\Omega,\Sigma,P)\), \(T:L_1(P)\to X\) with \(\|T\|\le1\), \(B\in\Sigma\) with \(P(B)>0\), and \(\delta\in(0,1]\) such that \(\operatorname{diam}C(A)>\delta\) for all \(A\in\Sigma^+:=\{A\in\Sigma:A\subset B,\ P(A)>0\}\).

*Proof.* Take a non-representable \(T\) from (R1); after division by \(\|T\|\) we may assume \(\|T\|=1\). Claim: there are \(k\in\mathbb N\) and \(B\) with \(P(B)>0\) such that \(\operatorname{diam}C(A)>1/k\) for all \(A\subset B\) with \(P(A)>0\); then \(\delta=1/k\) is as required.
Suppose that the claim is false. Then for every \(k\) every set of positive measure contains a set \(A\) of positive measure with \(\operatorname{diam}C(A)\le1/k\). A maximal disjoint family of such sets \(A\) is countable and covers \(\Omega\) up to a null set. Call it \((A_{k,j})_j\), choose \(x_{k,j}\in C(A_{k,j})\) and put \(g_k=\sum_jx_{k,j}1_{A_{k,j}}\); so \(\|g_k\|\le1\). If \(f\ge0\) vanishes outside \(A_{k,j}\), then \(Tf\in(\int f)\,C(A_{k,j})\), so \(\|Tf-x_{k,j}\int f\|\le\frac1k\int f\). Splitting a general \(f\in L_1(P)\) into its positive and negative part and summing over \(j\) we get \(\|Tf-\int fg_k\,dP\|\le\frac1k\|f\|_1\). If \(P(A_{k,j}\cap A_{l,i})>0\), the normalized indicator function \(f\) of this set satisfies \(Tf\in C(A_{k,j})\cap C(A_{l,i})\), hence \(\|x_{k,j}-x_{l,i}\|\le\frac1k+\frac1l\). So \(\|g_k-g_l\|\le\frac1k+\frac1l\) a.e. Therefore \((g_k)\) converges uniformly outside a null set to a bounded strongly measurable function \(g\), and \(Tf=\int fg\,dP\) for all \(f\). This contradicts the choice of \(T\). ∎

### 1.2 Cells

In 1.2 and 1.3 we fix \(T,B,\delta,\Sigma^+\) from Lemma 1. The sets \(A\in\Sigma^+\) are called cells.

**Lemma 2 (localization).** Let \(A\in\Sigma^+\), \(F\subset X^*\) finite, \(\eta>0\). Then \(A\) is, up to a null set, a finite disjoint union of cells \(A_i\) with \(|\varphi(y)-\varphi(y')|\le\eta\) for all \(\varphi\in F\) and \(y,y'\in C(A_i)\).

*Proof.* \((h_\varphi)_{\varphi\in F}\) is, up to a null set, a bounded map from \(A\) to \(\mathbb R^F\). Divide a cube that contains its range into finitely many boxes with sides at most \(\eta\), take the preimages in \(A\), omit the null sets among them, and use (1.1). ∎

**Lemma 3 (small combinations).** Suppose that \(X\) has the CPCP. Let \(A\in\Sigma^+\), \(\varepsilon>0\). There are \(r\in\mathbb N\), cells \(A_1,\dots,A_r\subset A\) and \(\mu_1,\dots,\mu_r>0\) with \(\sum_j\mu_j=1\) such that the set
\[\sum_j\mu_jC(A_j)=\Big\{\sum_j\mu_jy_j:\ y_j\in C(A_j)\Big\}\]
is contained in \(C(A)\) and has diameter less than \(\varepsilon\).

*Proof.* \(C(A)\) is nonempty, bounded and convex. By the CPCP (for not necessarily closed convex sets, see Section 0) there is a weakly open \(U\) with \(U\cap C(A)\ne\emptyset\), \(\operatorname{diam}(U\cap C(A))<\varepsilon\). Choose \(f_0\in D(A)\) with \(Tf_0\in U\), and a finite \(F\subset X^*\) and \(\eta>0\) such that every \(y\in X\) with \(|\varphi(y-Tf_0)|\le\eta\) for all \(\varphi\in F\) belongs to \(U\). Let \(A_i\) be the cells of Lemma 2 for \(A,F,\eta\), \(\mu_i=\int_{A_i}f_0\,dP\), and keep only the indices with \(\mu_i>0\). Then \(\sum\mu_i=1\) and \(Tf_0=\sum_i\mu_iTf_i\) with \(f_i=\mu_i^{-1}f_01_{A_i}\in D(A_i)\). If \(y_i\in C(A_i)\), then \(|\varphi(\sum_i\mu_iy_i-Tf_0)|\le\sum_i\mu_i|\varphi(y_i-Tf_i)|\le\eta\) for \(\varphi\in F\). So \(\sum_i\mu_iy_i\in U\). It is in \(C(A)\), because \(C(A_i)\subset C(A)\) and \(C(A)\) is convex. ∎

*This is the only place where the CPCP is used.*

**Lemma 4 (two separated copies).** Let \(A_1,\dots,A_r\in\Sigma^+\). There are cells \(A_{i,j}\subset A_j\) (\(i\in\{0,1\}\), \(1\le j\le r\)) such that
\[\|y-y'\|\ge\delta/4\qquad\text{for all }j,j'\in\{1,\dots,r\},\ y\in C(A_{0,j}),\ y'\in C(A_{1,j'}).\]

*Proof.* (i) *Two cells.* Let \(A,\tilde A\in\Sigma^+\). We find cells \(A^-\subset A\), \(\tilde A^+\subset\tilde A\) with \(\|y-y'\|\ge\delta/4\) for \(y\in C(A^-)\), \(y'\in C(\tilde A^+)\). Let \(y_0\in C(A)\). There is \(y_1\in C(\tilde A)\) with \(\|y_1-y_0\|>\delta/2\), since otherwise \(\operatorname{diam}C(\tilde A)\le\delta\). Choose \(\varphi\in S_{X^*}\) with \(\varphi(y_1-y_0)>\delta/2\) and put
\[A^-=\{\omega\in A:h_\varphi(\omega)\le\varphi(y_0)+\delta/8\},\qquad\tilde A^+=\{\omega\in\tilde A:h_\varphi(\omega)\ge\varphi(y_1)-\delta/8\}.\]
Both sets have positive measure by (1.2). By (1.1), \(\varphi(y'-y)\ge\varphi(y_1)-\frac\delta8-\varphi(y_0)-\frac\delta8>\frac\delta4\) for \(y\in C(A^-)\), \(y'\in C(\tilde A^+)\).

(ii) *All pairs.* Start with \(A_{0,j}=A_{1,j}=A_j\) for \(1\le j\le r\). Go through the \(r^2\) pairs \((j,j')\) one after the other; for the pair \((j,j')\) apply (i) to the present cells \(A_{0,j}\) and \(A_{1,j'}\), and replace them by the smaller cells \(A^-\) and \(\tilde A^+\). A separation that has been reached for one pair remains true when cells are replaced by smaller cells, since \(C(\cdot)\) is monotone. After \(r^2\) steps it holds for all pairs. ∎

### 1.3 Norming functionals that are chosen before the points

**Lemma 5.** Let \(A_1,\dots,A_n\in\Sigma^+\), let \(E\subset X\) be a finite-dimensional subspace and \(\varepsilon>0\). There are cells \(A_k'\subset A_k\) and a finite set \(F\subset S_{X^*}\) such that for every \(x\in E\) and \(a\in\mathbb R^n\) there is \(\varphi\in F\) with
\[\Big\|x+\sum_ka_ky_k\Big\|\le(1+\varepsilon)\,\varphi\Big(x+\sum_ka_ky_k\Big)\quad\text{for every choice of points }y_k\in C(A_k'),\ 1\le k\le n .\]
This property remains true if the cells \(A_k'\) are replaced by smaller cells.

*Proof.* The last sentence is clear. On \(E\times\mathbb R^n\) let \(|(x,a)|=\|x\|+\sum_k|a_k|\). For \(\mathbf A=(A_1,\dots,A_n)\in(\Sigma^+)^n\) let
\[\nu_{\mathbf A}(x,a)=\sup\Big\{\Big\|x+\sum_ka_ky_k\Big\|:\ y_k\in C(A_k)\Big\}.\]
This is a seminorm, \(\nu_{\mathbf A}\le|\cdot|\), and \(\nu_{\mathbf A}\) decreases if the cells are made smaller.

*Lower bound.* For every \(\mathbf A\in(\Sigma^+)^n\): \(\nu_{\mathbf A}(x,a)\ge c|(x,a)|\) with \(c=(1+4n/\delta)^{-1}\). Indeed, for each \(k\) there are \(y_k,\tilde y_k\in C(A_k)\) with \(\|y_k-\tilde y_k\|>\delta\). If we change only the \(k\)-th point, we get \(|a_k|\delta\le2\nu_{\mathbf A}(x,a)\). So \(\sum_k|a_k|\le\frac{2n}\delta\nu_{\mathbf A}(x,a)\), and \(\|x\|\le\nu_{\mathbf A}(x,a)+\sum_k|a_k|\), because \(C(A_k)\subset B_X\).

*Shrinking.* Let \(\varrho=c\varepsilon/(3(1+\varepsilon))\), and let \((x^j,a^j)_{j\le J}\) be a \(\varrho\)-net of the compact set \(\{|(x,a)|=1\}\). Put \(\mathbf A^0=(A_1,\dots,A_n)\). If \(\mathbf A^{j-1}=(A^{j-1}_k)_k\) is given, choose \(y^j_k\in C(A^{j-1}_k)\) with \(\|x^j+\sum_ka^j_ky^j_k\|>\nu_{\mathbf A^{j-1}}(x^j,a^j)-\varrho/2\), then \(\varphi_j\in S_{X^*}\) with \(\varphi_j(x^j+\sum_ka_k^jy_k^j)=\|x^j+\sum_ka^j_ky^j_k\|\), and put
\[A^j_k=\{\omega\in A^{j-1}_k:\ a^j_kh_{\varphi_j}(\omega)\ge a^j_k\varphi_j(y^j_k)-\varrho/(2n)\}.\]
By (1.2), applied to the functional \(a^j_k\varphi_j\), this set has positive measure. By (1.1), \(a^j_k\varphi_j(y)\ge a^j_k\varphi_j(y^j_k)-\varrho/(2n)\) for all \(y\in C(A^j_k)\). Hence \(\varphi_j(x^j+\sum_ka^j_ky_k)\ge\nu_{\mathbf A^{j-1}}(x^j,a^j)-\varrho\) for all \(y_k\in C(A_k^j)\).

*End.* Put \(A_k'=A_k^J\), \(\nu=\nu_{\mathbf A^J}\), \(F=\{\varphi_1,\dots,\varphi_J\}\). As \(\nu\le\nu_{\mathbf A^{j-1}}\) and \(A'_k\subset A_k^j\), we have \(\varphi_j(x^j+\sum_ka_k^jy_k)\ge\nu(x^j,a^j)-\varrho\) for all \(j\) and all \(y_k\in C(A_k')\). Let \(|(x,a)|=1\); take \(j\) with \(|(x,a)-(x^j,a^j)|\le\varrho\). Both sides change by at most \(\varrho\) if \((x^j,a^j)\) is replaced by \((x,a)\). So
\[\varphi_j\Big(x+\sum_ka_ky_k\Big)\ge\nu(x,a)-3\varrho\ge\Big(1-\frac{3\varrho}c\Big)\nu(x,a)=\frac{\nu(x,a)}{1+\varepsilon}\ge\frac1{1+\varepsilon}\Big\|x+\sum_ka_ky_k\Big\| .\]
For general \((x,a)\ne0\) use homogeneity; for \((x,a)=0\) there is nothing to prove. ∎

### 1.4 Corrections, copies of \(\ell_1^N\), bases

**Lemma 6 (small corrections).** For every finite \(F\subset X^*\) there are a finite-dimensional subspace \(H\subset X\) and \(\kappa\in(0,1]\) such that for every \(v\in X\) there is \(w\in H\) with \(\varphi(w)=\varphi(v)\) for all \(\varphi\in F\) and \(\|w\|\le\kappa^{-1}\max_{\varphi\in F}|\varphi(v)|\).

*Proof.* Let \(\Theta v=(\varphi(v))_{\varphi\in F}\in\mathbb R^F\) (max norm). Choose a finite-dimensional \(H\subset X\) that \(\Theta\) maps bijectively onto \(\Theta(X)\), put \(w=(\Theta|_H)^{-1}\Theta v\) and \(\kappa^{-1}=\max(1,\|(\Theta|_H)^{-1}\|)\). ∎

**Lemma 7.** Suppose that \(X\) satisfies (L). For every finite \(F\subset X^*\) and \(N\in\mathbb N\) there are \(\zeta_1,\dots,\zeta_N\in\ker F\) with \(\frac12\sum|a_i|\le\|\sum a_i\zeta_i\|\le\sum|a_i|\) for all \(a_i\in\mathbb R\).

*Proof.* Let \(q=\#F\), and take \(e_1,\dots,e_{N(q+1)}\) from (L). Divide the indices into \(N\) disjoint blocks of \(q+1\) elements. In the span of the \(e_i\) of the \(l\)-th block the \(q\) equations \(\varphi(\cdot)=0\), \(\varphi\in F\), have a nonzero solution \(\zeta_l=\sum_ic_ie_i\), which we normalize by \(\sum_i|c_i|=1\). The coefficients of \(\sum_la_l\zeta_l\) with respect to \((e_i)\) have the sum of absolute values \(\sum_l|a_l|\). ∎

**Lemma 8 (from blocks to a basis).** Let \(W_1,W_2,\dots\) be finite-dimensional subspaces of \(X\) such that

(1.3) \(\|w_1+\dots+w_m\|\le2\|w_1+\dots+w_q\|\) for all \(m\le q\) and \(w_n\in W_n\).

Let \(H_n\subset W_n\) be subspaces, infinitely many of them \(\ne\{0\}\), such that each \(H_n\ne\{0\}\) has a basis with basis constant at most \(K\). Then these bases, written one after the other, form a Schauder basis of the closed linear span of \(\bigcup_nH_n\) with basis constant at most \(2+4K\).

*Proof.* Let \((g_j)\) be the sequence of all basis vectors, \(x=\sum_{j\le M}c_jg_j\), \(k\le M\), \(g_k\in H_p\). Let \(w_n\) be the part of the sum \(x\) that belongs to \(H_n\), so \(x=w_1+\dots+w_q\). Then \(\sum_{j\le k}c_jg_j=(w_1+\dots+w_{p-1})+\pi w_p\), where \(\pi\) is a partial sum projection of the basis of \(H_p\). By (1.3), \(\|w_1+\dots+w_{p-1}\|\le2\|x\|\) and \(\|w_p\|\le\|w_1+\dots+w_p\|+\|w_1+\dots+w_{p-1}\|\le4\|x\|\). So \(\|\sum_{j\le k}c_jg_j\|\le(2+4K)\|x\|\). Since all \(g_j\ne0\), \((g_j)\) is a basic sequence with constant at most \(2+4K\). ∎

### 1.5 The telescoping lemma for flat vectors

**Lemma 9.** Let \(D_1,\dots,D_N,Z\) be finite-dimensional subspaces of \(X\) such that

- (a) \(\|w_1+\dots+w_s\|\le2\|w_1+\dots+w_N\|\) for \(s\le N\), \(w_t\in D_t\);
- (b) \(\|w\|\le2\|w+z\|\) for \(w\in D_1+\dots+D_N\), \(z\in Z\).

Let \(J\) be a finite nonempty set, \(\eta>0\), let \(\zeta_j^t\in Z\) (\(j\in J\), \(1\le t\le N\)) with

- (c) \(\frac12\sum_{j,t}|a_j^t|\le\|\sum_{j,t}a_j^t\zeta_j^t\|\le\sum_{j,t}|a_j^t|\) for all real \(a_j^t\),

and let \(v_j^t\in D_t\) (\(j\in J\), \(1\le t\le N\)) be arbitrary vectors with \(\|v_j^t\|\le3\eta\). Put \(\zeta_j^0=0\) and
\[g_j^t=v_j^t+\eta(\zeta_j^t-\zeta_j^{t-1}).\]
Then the family \((g_j^t)\), ordered first by \(t\) and for equal \(t\) by any fixed order of \(J\), is linearly independent, and it is a basis of its linear span with basis constant at most 28. Moreover \(\sum_{t=1}^Ng_j^t=(v_j^1+\dots+v_j^N)+\eta\zeta_j^N\) and \(\|\zeta_j^N\|\le1\) for \(j\in J\).

*Remark.* Nothing is assumed about the \(v_j^t\) except \(v^t_j\in D_t\) and \(\|v_j^t\|\le3\eta\). They may vanish, coincide or be linearly dependent. The constant does not depend on \(N\), \(\#J\) and \(\eta\).

*Proof.* The last assertion is clear (telescoping sum). Let \(x=\sum_{t,j}a_j^tg_j^t\) and put \(a_j^{N+1}=0\). Since \(\zeta_j^0=0\), Abel summation gives \(\sum_{t=1}^Na_j^t(\zeta_j^t-\zeta_j^{t-1})=\sum_{t=1}^N(a_j^t-a_j^{t+1})\zeta_j^t\). So \(x=U+V\) with
\[U=\sum_{t=1}^N\sum_ja_j^tv_j^t\in D_1+\dots+D_N,\qquad V=\eta\sum_{t=1}^N\sum_j(a_j^t-a_j^{t+1})\zeta_j^t\in Z .\]
By (b), \(\|U\|\le2\|x\|\) and \(\|V\|\le3\|x\|\). Let \(\operatorname{var}=\sum_j\sum_{t=1}^N|a_j^t-a_j^{t+1}|\). By (c), \(\frac12\eta\operatorname{var}\le\|V\|\), so

(1.4) \(\eta\operatorname{var}\le6\|x\|\).

As \(a_j^{N+1}=0\), we have \(|a_j^s|\le\sum_{t\ge s}|a_j^t-a_j^{t+1}|\), hence

(1.5) \(\sum_j|a_j^s|\le\operatorname{var}\) for every \(s\in\{1,\dots,N\}\).

If \(x=0\), then \(\operatorname{var}=0\) and all \(a_j^t=0\). So the family is linearly independent.
Now let \(x'\) be a partial sum of \(x\): there are \(s\le N\) and \(J'\subset J\) with
\[x'=\sum_{t<s}\sum_{j\in J}a_j^tg_j^t+\sum_{j\in J'}a_j^sg_j^s .\]
Let \(b_j^t=a_j^t\) for \(t<s\); \(b_j^s=a_j^s\) if \(j\in J'\) and \(b_j^s=0\) if \(j\notin J'\); \(b_j^t=0\) for \(s<t\le N+1\). Then \(x'=U'+V'\) with \(U'=\sum_{t,j}b_j^tv_j^t\), \(V'=\eta\sum_{t=1}^N\sum_j(b_j^t-b_j^{t+1})\zeta_j^t\).

*Estimate of \(V'\).* For \(j\in J'\), \(\sum_t|b_j^t-b_j^{t+1}|=\sum_{t<s}|a_j^t-a_j^{t+1}|+|a_j^s|\le\sum_{t=1}^N|a_j^t-a_j^{t+1}|\). For \(j\notin J'\) the same holds with \(s-1\) in place of \(s\) (and the sum is 0 if \(s=1\)). So (c) and (1.4) give \(\|V'\|\le\eta\operatorname{var}\le6\|x\|\).

*Estimate of \(U'\).* The part of \(U'\) with \(t<s\) is \(w_1+\dots+w_{s-1}\) with \(w_t=\sum_ja_j^tv_j^t\in D_t\), and \(U=w_1+\dots+w_N\). By (a) its norm is at most \(2\|U\|\le4\|x\|\). The remaining part \(\sum_{j\in J'}a_j^sv_j^s\) has norm at most \(3\eta\sum_j|a_j^s|\le3\eta\operatorname{var}\le18\|x\|\), by (1.5) and (1.4). So \(\|U'\|\le22\|x\|\).

Together \(\|x'\|\le28\|x\|\). ∎

## 2. The tree S and the blocks

From now on \(X\) is a real Banach space that has the CPCP and fails the RNP. Fix \(T,B,\delta,\Sigma^+\) from Lemma 1. Put
\[\varepsilon_m=2^{-m-7}\delta\quad(m\ge0),\qquad\text{so}\quad\sum_{m\ge0}\varepsilon_m=\frac\delta{64},\quad\prod_{m\ge0}(1+\varepsilon_m)\le e^{1/64}<2 .\]
Decide at the beginning: **if \(X\) has some type \(p>1\), we are in case (T); otherwise (L) holds by (R3), and we are in case (L).**

### 2.1 Nodes, steps, states

*Nodes.* Nodes are finite sequences \(s=((i_1,j_1),\dots,(i_n,j_n))\) with \(i_l\in\{0,1\}\), \(j_l\in\mathbb N\); \(|s|=n\) is the level of \(s\), and \(o\) is the empty sequence. We construct \(S=\bigcup_{n\ge0}S_n\), where \(S_0=\{o\}\) and
\[S_{n+1}=\{s^\frown(i,j):\ s\in S_n,\ i\in\{0,1\},\ 1\le j\le r_s\}.\]
The numbers \(r_s\in\mathbb N\) are found during the construction. \(s^\frown(i,j)\) are the *children* of \(s\). All \(S_n\) are finite.

*Steps.* The construction consists of steps \(m=1,2,3,\dots\) of two kinds: in a *node step* one node is processed, in an *insertion step* one space \(Z_n\) is chosen. The order is:

> process \(o\); insert \(Z_0\); process all nodes of \(S_1\), one after the other in lexicographic order; insert \(Z_1\); process all nodes of \(S_2\); insert \(Z_2\); and so on.

When the nodes of \(S_n\) have been processed, all \(r_s\), \(|s|\le n\), are known, so \(S_{n+1}\) is known and finite. So the order makes sense and every node is processed in some step. Let \(m(s)\) be the number of the step in which \(s\) is processed, and \(m_n\) the number of the step in which \(Z_n\) is inserted. Then \(m(s)<m_n<m(t)\) for \(s\in S_n\), \(t\in S_{n+1}\), and

(2.1) \(m(s)-1\ge n\) for \(s\in S_n\) (the insertion steps \(m_0,\dots,m_{n-1}\) come before \(m(s)\)).

*Pending nodes.* \(P_m\) is the set of nodes that are known after step \(m\) and not yet processed: \(P_0=\{o\}\); if \(s\) is processed in step \(m\), then \(P_m=(P_{m-1}\setminus\{s\})\cup\{\text{children of }s\}\); in an insertion step \(P_m=P_{m-1}\). Each \(P_m\) is finite and not empty.

*State after step \(m\)* (\(m\ge0\)):

- (S1) the set \(P_m\), and a cell \(A_t^m\in\Sigma^+\) for each \(t\in P_m\);
- (S2) a finite-dimensional subspace \(E_m\subset X\);
- (S3) a finite set \(F_m\subset S_{X^*}\) such that for every \(x\in E_m\) and \(a\in\mathbb R^{P_m}\) there is \(\varphi\in F_m\) with
 \[\Big\|x+\sum_{t\in P_m}a_ty_t\Big\|\le(1+\varepsilon_m)\,\varphi\Big(x+\sum_{t\in P_m}a_ty_t\Big)\quad\text{for every choice of points }y_t\in C(A_t^m),\ t\in P_m;\]
- (S4) the finite-dimensional space \(H_m\) and \(\kappa_m\in(0,1]\) which Lemma 6 gives for \(F_m\);
- (S5) \(|\varphi(y)-\varphi(y')|\le\kappa_m\varepsilon_m\) for all \(\varphi\in F_m\), \(t\in P_m\), \(y,y'\in C(A_t^m)\).

*Closing operation.* Suppose that \(P_m\), \(E_m\) and cells \(\hat A_t\), \(t\in P_m\), are given. "Closing" means: apply Lemma 5 to **all** the cells \(\hat A_t\), \(t\in P_m\), the space \(E_m\) and \(\varepsilon_m\); this gives \(F_m\) and smaller cells. Apply Lemma 6 to \(F_m\); this gives \(H_m,\kappa_m\). Apply Lemma 2 with \(F_m\) and \(\eta=\kappa_m\varepsilon_m\) to each of the smaller cells and take one of the pieces; this gives \(A_t^m\subset\hat A_t\), \(t\in P_m\). Then (S3) and (S5) hold, because the property in Lemma 5 is inherited by smaller cells.

### 2.2 The construction

**State 0.** \(P_0=\{o\}\), \(E_0=\{0\}\), \(\hat A_o=B\). Close.

**Step \(m\) as a node step.** Let \(s\in P_{m-1}\) be the node to be processed.

1. Lemma 3 for the cell \(A_s^{m-1}\) and \(\varepsilon_m\) gives \(r_s\), cells \(A'_{s,j}\subset A_s^{m-1}\) and \(\mu_{s,j}>0\) (\(1\le j\le r_s\)), \(\sum_j\mu_{s,j}=1\), such that \(\sum_j\mu_{s,j}C(A'_{s,j})\) is contained in \(C(A_s^{m-1})\) and has diameter \(<\varepsilon_m\).
2. Choose a point \(x_s\in\sum_j\mu_{s,j}C(A'_{s,j})\). So \(x_s\in C(A_s^{m-1})\).
3. Lemma 4 for \(A'_{s,1},\dots,A'_{s,r_s}\) gives cells \(A''_{s^\frown(i,j)}\subset A'_{s,j}\) (\(i\in\{0,1\}\), \(1\le j\le r_s\)) such that \(C(A''_{s^\frown(0,j)})\) and \(C(A''_{s^\frown(1,j')})\) have distance \(\ge\delta/4\) for all \(j,j'\).
4. \(P_m=(P_{m-1}\setminus\{s\})\cup\{\text{children of }s\}\), \(\hat A_t=A_t^{m-1}\) for \(t\in P_{m-1}\setminus\{s\}\), \(\hat A_t=A''_t\) for the children \(t\) of \(s\).
5. \(E_m=E_{m-1}+H_{m-1}+\operatorname{span}\{x_s\}\).
6. Close.

**Step \(m=m_n\) as an insertion step.** All nodes of \(S_n\) have been processed. So the numbers \(r_s\) with \(|s|\le n\) are known, and with them \(S_n\) and the finite set \(\mathrm{Sel}_{n+1}\) of all selections of height \(n+1\); this set is defined in 3.1 and depends only on these numbers.

1. In case (T) put \(Z_n=\{0\}\). In case (L) let \(N_n=\#\mathrm{Sel}_{n+1}\cdot\#S_n\); Lemma 7 for \(F_{m-1}\) and \(N_n\) gives vectors \(\zeta_{\sigma,s}\in\ker F_{m-1}\) (\(\sigma\in\mathrm{Sel}_{n+1}\), \(s\in S_n\)) with

 (2.2) \(\frac12\sum_{\sigma,s}|a_{\sigma,s}|\le\big\|\sum_{\sigma,s}a_{\sigma,s}\zeta_{\sigma,s}\big\|\le\sum_{\sigma,s}|a_{\sigma,s}|\) for all real \(a_{\sigma,s}\),

 and \(Z_n\) is their linear span.
2. \(P_m=P_{m-1}\), \(\hat A_t=A_t^{m-1}\) for \(t\in P_m\), \(E_m=E_{m-1}+Z_n\).
3. Close.

This finishes the description. Every object is chosen from objects that are already there:

| object | chosen in | uses |
|---|---|---|
| \(r_s,\mu_{s,j},A'_{s,j}\) | step \(m(s)\), 1 | \(A_s^{m(s)-1}\) |
| \(x_s\) | step \(m(s)\), 2 | \(A'_{s,j},\mu_{s,j}\); so \(x_s\) is chosen after \(F_l\) for all \(l<m(s)\) |
| \(A''_t\), \(t\) child of \(s\) | step \(m(s)\), 3 | \(A'_{s,j}\) |
| \(Z_n\) | step \(m_n\), 1 | \(F_{m_n-1}\) and the number \(N_n\), nothing else |
| \(F_m\), then \(H_m,\kappa_m\), then \(A^m_t\) | step \(m\), closing | \(E_m\), \(\hat A_t\) (\(t\in P_m\)) |
| \(w_t,d_t,D_s\) (Section 2.3) | after the recursion | all \(x_s\), \(F_{m(s)-1},H_{m(s)-1}\) |
| \(g\)-vectors, \(\mathcal H_n\) (Section 5) | after the recursion | \(D_s\) (\(s\in S_n\)), \(Z_n\) |

*Monotonicity of the cells.* If \(t\in P_l\cap P_m\) and \(l\le m\), then \(A_t^m\subset A_t^l\). If \(t=s^\frown(i,j)\) and \(m=m(s)\), then \(A_t^m\subset A_t''\subset A'_{s,j}\subset A_s^{m-1}\). Hence:

(2.3) \(x_t\in C(A_t^m)\) for every \(m\) and every \(t\in P_m\). [\(t\) is processed in the step \(m(t)>m\), it is pending from \(m\) to \(m(t)-1\), and \(x_t\in C(A_t^{m(t)-1})\subset C(A_t^m)\).]

(2.4) If \(t\ne o\) and \(t'\) is equal to \(t\) or is a descendant of \(t\), then \(x_{t'}\in C(A''_t)\). [Go down from \(t\) to \(t'\): \(x_{t'}\in C(A_{t'}^{m(t')-1})\), \(A_{t'}^{m(t')-1}\subset A''_{t'}\), and \(A''_{t'}\subset A_{s'}^{m(s')-1}\subset A''_{s'}\) if \(t'\) is a child of \(s'\ne o\).]

### 2.3 The vectors \(d_t\), the blocks and the decomposition

Now the recursion is finished and all points \(x_s\), \(s\in S\), are known. Let \(s\in S\), \(m=m(s)\), and let \(t\) be a child of \(s\). Then \(x_s\in C(A_s^{m-1})\), and \(x_t\in C(A_t^m)\subset C(A_s^{m-1})\) by (2.3). As \(s\in P_{m-1}\), (S5) gives \(|\varphi(x_t-x_s)|\le\kappa_{m-1}\varepsilon_{m-1}\) for \(\varphi\in F_{m-1}\). By Lemma 6 there is

(2.5) \(w_t\in H_{m-1}\) with \(\varphi(w_t)=\varphi(x_t-x_s)\) for all \(\varphi\in F_{m-1}\), and \(\|w_t\|\le\varepsilon_{m-1}\), \(m=m(s)\).

Put
\[d_t=x_t-x_s-w_t,\qquad D_s=\operatorname{span}\{d_t:\ t\text{ child of }s\}.\]
So \(d_t\) is exactly in \(\ker F_{m(s)-1}\), the kernel of the functionals that were present at the moment when \(s\) was processed. We define blocks \(G_m\), \(m\ge0\):
\[G_0=\operatorname{span}\{x_o\},\qquad G_{m(s)}=D_s\ (s\in S),\qquad G_{m_n}=Z_n\ (n\ge0).\]

**Lemma 10.**

- (a) \(G_m\subset\ker F_{m-1}\) for \(m\ge1\).
- (b) \(G_0+\dots+G_m\subset V_m:=E_m+\operatorname{span}\{x_t:t\in P_m\}\) for \(m\ge0\).
- (c) \(\|u\|\le(1+\varepsilon_{m-1})\|u+g\|\) for \(m\ge1\), \(u\in G_0+\dots+G_{m-1}\), \(g\in G_m\).
- (d) \(\|g_0+\dots+g_m\|\le2\|g_0+\dots+g_q\|\) for \(m\le q\) and \(g_l\in G_l\).

*Proof.* (a) is clear from the definition of the \(d_t\) and of \(Z_n\).

(b) \(m=0\): \(P_0=\{o\}\), so \(G_0\subset V_0\). Let \(m\ge1\), \(G_0+\dots+G_{m-1}\subset V_{m-1}\).
First, \(V_{m-1}\subset V_m\): \(E_{m-1}\subset E_m\), and if \(t\in P_{m-1}\), then either \(t\in P_m\), or \(t\) is the node \(s\) which is processed in step \(m\), and then \(x_s\in E_m\).
Second, \(G_m\subset V_m\): if \(m=m_n\), then \(G_m=Z_n\subset E_m\). If \(m=m(s)\) and \(t\) is a child of \(s\), then \(t\in P_m\), \(x_s\in E_m\), \(w_t\in H_{m-1}\subset E_m\), so \(d_t=x_t-x_s-w_t\in V_m\).

(c) By (b), \(u=x+\sum_{t\in P_{m-1}}a_tx_t\) with \(x\in E_{m-1}\). By (2.3), \(x_t\in C(A_t^{m-1})\) for \(t\in P_{m-1}\). So (S3) for the state \(m-1\) with \(y_t=x_t\) gives \(\varphi\in F_{m-1}\) with \(\|u\|\le(1+\varepsilon_{m-1})\varphi(u)\). By (a), \(\varphi(u)=\varphi(u+g)\le\|u+g\|\).

(d) Apply (c) successively for \(q,q-1,\dots,m+1\) and use \(\prod(1+\varepsilon_l)<2\). ∎

So \((G_m)_{m\ge0}\) is a finite-dimensional decomposition of its closed span with constant at most 2 (some blocks may be \(\{0\}\)). *Each node has its own block.* Note that (d) applies to any choice of subspaces of the \(G_m\) and to any grouping of consecutive blocks.

### 2.4 The points \(z_s\)

Put \(z_o=x_o\) and \(z_t=z_s+d_t\) if \(t\) is a child of \(s\).

(2.6) \(\|z_s-x_s\|\le\delta/64\) for all \(s\in S\). [\(z_t-x_t=(z_s-x_s)-w_t\). So \(z_s-x_s=-\sum w_{t}\), where \(t\) runs through the nodes \(\neq o\) on the way from \(o\) to \(s\). By (2.5), \(\|w_t\|\le\varepsilon_{m(\text{parent of }t)-1}\), and the numbers \(m(\cdot)-1\ge0\) of different parents are different.]

(2.7) \(\|z_s\|\le2\), and \(\|d_t\|\le3\) for \(t\ne o\). [\(\|x_s\|\le1\), \(\|d_t\|\le\|x_t\|+\|x_s\|+\|w_t\|\).]

(2.8) (small drift) For \(s\in S_n\) and \(i\in\{0,1\}\): \(\big\|\sum_{j\le r_s}\mu_{s,j}d_{s^\frown(i,j)}\big\|\le\beta_n:=2^{-n-6}\delta\).
[Let \(m=m(s)\). By (2.4), \(x_{s^\frown(i,j)}\in C(A''_{s^\frown(i,j)})\subset C(A'_{s,j})\) for \(i=0\) and for \(i=1\). So \(\sum_j\mu_{s,j}x_{s^\frown(i,j)}\) and \(x_s\) both lie in the set \(\sum_j\mu_{s,j}C(A'_{s,j})\), whose diameter is \(<\varepsilon_m\): *the small combination survives for both copies.* Hence the norm in question is at most \(\varepsilon_m+\sum_j\mu_{s,j}\|w_{s^\frown(i,j)}\|\le\varepsilon_m+\varepsilon_{m-1}\le2\varepsilon_{m-1}\le2\varepsilon_n=2^{-n-6}\delta\); the last inequality is (2.1).]

(2.9) (separation) Let \(s\in S\), and let \(C_0=C(A''_{s^\frown(0,j)})\), \(C_1=C(A''_{s^\frown(1,j')})\). These are convex sets with distance \(\ge\delta/4\). By (2.4) \(C_0\) contains \(x_{t}\) for \(t=s^\frown(0,j)\) and all its descendants, \(C_1\) contains \(x_{t'}\) for \(t'=s^\frown(1,j')\) and all its descendants.

## 3. The random dyadic subtree

### 3.1 Selections

Let \(2^n=\{0,1\}^n\), \(2^{\le n}=\bigcup_{l\le n}2^l\), \(2^{<\omega}=\bigcup_n2^n\). For \(v\in2^{<\omega}\), \(|v|\) is its length, \(vi\) (\(i\in\{0,1\}\)) are its two successors, and \(v\ge u\) means that \(v\) is equal to \(u\) or extends \(u\).

A *selection of height* \(n\) is a map \(\sigma:2^{\le n}\to S\) with \(\sigma(\emptyset)=o\) such that for all \(|v|<n\), \(i\in\{0,1\}\)
\[\sigma(vi)=\sigma(v)^\frown(i,j)\quad\text{for some }j\in\{1,\dots,r_{\sigma(v)}\}.\]
\(\mathrm{Sel}_n\) is the set of these maps. It is finite, and it depends only on the numbers \(r_s\) with \(|s|\le n-1\). In the same way we speak of selections \(\sigma:2^{<\omega}\to S\) of infinite height.

(3.1) *A selection is injective, and \(\sigma(v)\in S_{|v|}\).* Indeed, if \(v=(i_1,\dots,i_l)\), then \(\sigma(v)=((i_1,j_1),\dots,(i_l,j_l))\) for some \(j_1,\dots,j_l\); so \(v\) can be read off from \(\sigma(v)\). (This is the reason for the two copies.)

### 3.2 The probability space

Let \(U_w\), \(w\in2^{<\omega}\setminus\{\emptyset\}\), be independent random variables on a probability space \((\Omega_0,\mathbb P)\), each uniformly distributed on \([0,1)\). For \(s\in S\) divide \([0,1)\) into disjoint intervals \(I_{s,1},\dots,I_{s,r_s}\) of lengths \(\mu_{s,1},\dots,\mu_{s,r_s}\). Define a random selection \(\Xi:2^{<\omega}\to S\) of infinite height by
\[\Xi(\emptyset)=o,\qquad\Xi(vi)=\Xi(v)^\frown(i,j)\ \text{ if }\ U_{vi}\in I_{\Xi(v),j}.\]
Let \(\Xi_n\in\mathrm{Sel}_n\) be the restriction of \(\Xi\) to \(2^{\le n}\), and \(\mathcal F_n\) the finite \(\sigma\)-field generated by \(\Xi_n\). Its atoms are the sets \([\sigma]=\{\Xi_n=\sigma\}\), \(\sigma\in\mathrm{Sel}_n\) (all of them have positive probability, because all \(\mu_{s,j}>0\)). \(\Xi_n\) is a function of the \(U_w\) with \(1\le|w|\le n\), so it is independent of the family \((U_{vi})_{|v|=n,\,i\in\{0,1\}}\), and on \([\sigma]\) the event \(\Xi(vi)=\sigma(v)^\frown(i,j)\) is the event \(U_{vi}\in I_{\sigma(v),j}\). Therefore:

(3.2) *For \(\sigma\in\mathrm{Sel}_n\), under the conditional probability \(\mathbb P(\,\cdot\,|[\sigma])\), the \(2^{n+1}\) random nodes \(\Xi(vi)\), \(|v|=n\), \(i\in\{0,1\}\), are independent, and \(\Xi(vi)=\sigma(v)^\frown(i,j)\) has probability \(\mu_{\sigma(v),j}\).*

### 3.3 The averages

For \(u\in2^{<\omega}\) and \(n\ge|u|\) put
\[Y_{u,n}=2^{-(n-|u|)}\sum_{v\in2^n,\ v\ge u}z_{\Xi(v)} .\]
There are \(2^{n-|u|}\) summands. So by (2.7) and by splitting the set of all \(v\geq u\) into those with \(v\ge u0\) and those with \(v\ge u1\):

(3.3) \(\|Y_{u,n}\|\le2\), and \(Y_{u,n}=\frac12(Y_{u0,n}+Y_{u1,n})\) for \(n>|u|\) (exact identity, at every point of \(\Omega_0\)).

*Increments.* For \(|u|\le n\) and \(\sigma\in\mathrm{Sel}_{n+1}\) let
\[h_{u,\sigma}=2^{-(n-|u|)}\sum_{v\in2^n,\ v\ge u}\tfrac12\big(d_{\sigma(v0)}+d_{\sigma(v1)}\big).\]
As \(z_{\Xi(vi)}=z_{\Xi(v)}+d_{\Xi(vi)}\), we have

(3.4) \(Y_{u,n+1}-Y_{u,n}=h_{u,\Xi_{n+1}}\).

*The increments are flat.* The vectors \(d_{\sigma(v0)},d_{\sigma(v1)}\) are in \(D_{\sigma(v)}\), and by (3.1) the nodes \(\sigma(v)\), \(v\in2^n\), are different nodes of \(S_n\). So

(3.5) \(h_{u,\sigma}=\sum_{s\in S_n}h_{u,\sigma}^s\) with \(h_{u,\sigma}^s\in D_s\), \(\|h_{u,\sigma}^s\|\le3\cdot2^{-(n-|u|)}\):

\(h^s_{u,\sigma}=2^{-(n-|u|)}\frac12(d_{\sigma(v0)}+d_{\sigma(v1)})\) if \(s=\sigma(v)\) with \(v\in2^n\), \(v\ge u\) (there is at most one such \(v\)), and \(h_{u,\sigma}^s=0\) for all other \(s\in S_n\). The norm estimate is (2.7).

*Small drift.* Let \(\sigma\in\mathrm{Sel}_n\), \(|u|\le n\). By (3.2), \(\mathbb E(d_{\Xi(vi)}|[\sigma])=\sum_j\mu_{\sigma(v),j}d_{\sigma(v)^\frown(i,j)}\) for \(|v|=n\), and by (2.8) this has norm at most \(\beta_n\). The conditional expectation of \(Y_{u,n+1}-Y_{u,n}\) is an average of such vectors. So

(3.6) \(\|\mathbb E(Y_{u,n+1}-Y_{u,n}|\mathcal F_n)\|\le\beta_n=2^{-n-6}\delta\) everywhere on \(\Omega_0\), for \(n\ge|u|\); \(\sum_{n\ge0}\beta_n=\delta/32\).

Put \(M_{u,n}=Y_{u,n}-\sum_{l=|u|}^{n-1}\mathbb E(Y_{u,l+1}-Y_{u,l}|\mathcal F_l)\) for \(n\ge|u|\). \((M_{u,n})_{n\ge|u|}\) is a martingale for \((\mathcal F_n)_{n\ge|u|}\) with finitely many values for each \(n\), \(\|M_{u,n}\|\le2+\frac\delta{32}\le3\), and \(Y_{u,n}-M_{u,n}\) converges in norm, uniformly on \(\Omega_0\), as \(n\to\infty\). In particular

(3.7) at each point of \(\Omega_0\), \((Y_{u,n})_n\) converges in norm if and only if \((M_{u,n})_n\) does.

The set of all points at which \((Y_{u,n})_n\) converges is measurable (Cauchy's criterion; each \(Y_{u,n}\) has finitely many values). So exactly one of the following cases occurs.

- **Case 1.** For every \(u\in2^{<\omega}\) the sequence \((Y_{u,n})_{n\ge|u|}\) converges almost surely.
- **Case 2.** There is \(u\in2^{<\omega}\) such that \((Y_{u,n})_{n\ge|u|}\) diverges with positive probability.

## 4. Case 1: a dyadic tree

There are only countably many \(u\in2^{<\omega}\). So there is **one** point \(\omega\in\Omega_0\) such that \((Y_{u,n}(\omega))_n\) converges for **all** \(u\in2^{<\omega}\). Fix it, let \(\sigma=\Xi(\omega)\), a selection of infinite height, and
\[y_u=\lim_{n\to\infty}Y_{u,n}(\omega)\qquad(u\in2^{<\omega}).\]

(4.1) \(\|y_u\|\le2\) and \(y_u=\frac12(y_{u0}+y_{u1})\), by (3.3).

(4.2) \(\|y_{u0}-y_{u1}\|\ge\delta/8\).

*Proof of (4.2).* Let \(\sigma(u0)=\sigma(u)^\frown(0,j)\), \(\sigma(u1)=\sigma(u)^\frown(1,j')\), and let \(C_0,C_1\) be the convex sets of (2.9) for \(s=\sigma(u)\) and these \(j,j'\). For \(n>|u|\) and \(i\in\{0,1\}\) let \(X_{i,n}\) be the average of the \(2^{n-|u|-1}\) points \(x_{\sigma(v)}\), \(v\in2^n\), \(v\ge ui\). For these \(v\), \(\sigma(v)\) is equal to \(\sigma(ui)\) or is a descendant of it, so \(X_{i,n}\in C_i\) by (2.9) and convexity, and \(\|X_{0,n}-X_{1,n}\|\ge\delta/4\). By (2.6), \(\|Y_{ui,n}(\omega)-X_{i,n}\|\le\delta/64\). So \(\|Y_{u0,n}(\omega)-Y_{u1,n}(\omega)\|\ge\frac\delta4-\frac\delta{32}\ge\frac\delta8\). Let \(n\to\infty\). ∎

*The subspace.* For \(v\in2^{<\omega}\) let \(D'_v=\operatorname{span}\{d_{\sigma(v0)},d_{\sigma(v1)}\}\subset D_{\sigma(v)}=G_{m(\sigma(v))}\). Then \(1\le\dim D_v'\le2\): \(d_{\sigma(v0)}-d_{\sigma(v1)}=z_{\sigma(v0)}-z_{\sigma(v1)}\) has norm at least \(\frac\delta4-\frac\delta{32}>0\) by (2.6), (2.9). Let \(X_1\) be the closed linear span of \(G_0\) and all \(D'_v\), \(v\in2^{<\omega}\).

*\(X_1\) has a Schauder basis with basis constant at most 6.* By (3.1) the numbers \(m(\sigma(v))\ge1\), \(v\in2^{<\omega}\), are pairwise different. So \(G_0\) and the spaces \(D'_v\), in the order of these numbers, are subspaces of different blocks \(G_m\). By Lemma 10(d) condition (1.3) of Lemma 8 holds (with \(W_n=H_n\) equal to these spaces, \(G_0\) being omitted if \(x_o=0\)). Every space of dimension 1 has a basis with constant 1, and so has every space of dimension 2: for an Auerbach basis (R4) the partial sum projections are \(e_1^*\otimes e_1\), of norm 1, and the identity. Lemma 8 with \(K=1\) gives the assertion.

*\(X_1\) fails the RNP.* We have \(z_{\sigma(v)}=x_o+\sum d_{\sigma(v')}\), where the sum is over all \(v'\neq\emptyset\) with \(v\ge v'\). If \(v'=v''i\), then \(d_{\sigma(v')}\in D'_{v''}\). So \(z_{\sigma(v)}\in X_1\), \(Y_{u,n}(\omega)\in X_1\) and \(y_u\in X_1\) for all \(u\). Let \(I_\emptyset=[0,1)\) and let \(I_{u0},I_{u1}\) be the left and the right half of \(I_u\). Put \(\xi_n=\sum_{u\in2^n}y_u1_{I_u}\) on \([0,1)\) with Lebesgue measure and with the dyadic \(\sigma\)-fields. By (4.1) \((\xi_n)\) is an \(X_1\)-valued martingale with \(\|\xi_n\|\le2\). By (4.1) and (4.2), \(\|\xi_{n+1}-\xi_n\|=\frac12\|y_{u0}-y_{u1}\|\ge\delta/16\) on \(I_u\), \(u\in2^n\). So \((\xi_n)\) converges at no point, and \(X_1\) fails the RNP by (R2). This proves Theorem C' in Case 1.

## 5. Case 2: a divergent martingale with flat increments

Fix \(u\in2^{<\omega}\) such that \((Y_{u,n})_n\) diverges with positive probability, and let \(k=|u|\).

### 5.1 \(X\) has no type \(p>1\)

Suppose that \(X\) has type \(p\in(1,2]\) with constant \(C\), i.e. \(\mathbb E\|\sum_i\theta_ix_i\|^p\le C^p\sum_i\|x_i\|^p\) for all finite families \((x_i)\) in \(X\) and independent random signs \(\theta_i\) (by Kahane's inequality the exponent of the norm on the left side does not matter). By the usual symmetrization, independent random vectors \(\xi_i\) with finitely many values and \(\mathbb E\xi_i=0\) satisfy
\[\mathbb E\Big\|\sum_i\xi_i\Big\|^p\le\mathbb E\Big\|\sum_i(\xi_i-\xi_i')\Big\|^p=\mathbb E\Big\|\sum_i\theta_i(\xi_i-\xi_i')\Big\|^p\le C^p\sum_i\mathbb E\|\xi_i-\xi'_i\|^p\le(2C)^p\sum_i\mathbb E\|\xi_i\|^p ,\]
where \((\xi'_i)\) is an independent copy of \((\xi_i)\) and the signs \(\theta_i\) are independent of both. Let \(n\ge k\). By (3.4) and the definition of \(M_{u,n}\),
\[M_{u,n+1}-M_{u,n}=\sum_{v\in2^n,\,v\ge u}\xi_v,\qquad\xi_v=2^{-(n-k)}\cdot\tfrac12\sum_{i=0,1}\big(d_{\Xi(vi)}-\mathbb E(d_{\Xi(vi)}|\mathcal F_n)\big).\]
On each atom \([\sigma]\) of \(\mathcal F_n\) the vectors \(\xi_v\) are independent for the conditional probability \(\mathbb P(\,\cdot\,|[\sigma])\) by (3.2), they have mean 0, and \(\|\xi_v\|\le6\cdot2^{-(n-k)}\) by (2.7). There are \(2^{n-k}\) of them. So
\[\mathbb E\big(\|M_{u,n+1}-M_{u,n}\|^p\,\big|\,[\sigma]\big)\le(2C)^p\,2^{n-k}\,6^p\,2^{-p(n-k)},\qquad\mathbb E\|M_{u,n+1}-M_{u,n}\|\le12\,C\,2^{-(n-k)(1-1/p)} .\]
As \(p>1\), \(\sum_n\mathbb E\|M_{u,n+1}-M_{u,n}\|<\infty\). So \(\sum_n\|M_{u,n+1}-M_{u,n}\|<\infty\) almost surely, \((M_{u,n})_n\) converges almost surely, and by (3.7) so does \((Y_{u,n})_n\). This contradicts the choice of \(u\).

Hence \(X\) has no type \(p>1\). **So we are in case (L), and the spaces \(Z_n\) were chosen with (2.2).**

### 5.2 The spaces \(\mathcal H_n\)

Let \(n\ge k\). We apply Lemma 9 to

- the spaces \(D_s\), \(s\in S_n\), in the order in which these nodes were processed (so \(N=\#S_n\)), and \(Z=Z_n\);
- \(J=\mathrm{Sel}_{n+1}\), \(\eta=2^{-(n-k)}\);
- the vectors \(\zeta_{\sigma,s}\) of (2.2), and the vectors \(v_\sigma^s=h_{u,\sigma}^s\in D_s\) of (3.5) (\(\sigma\in\mathrm{Sel}_{n+1}\), \(s\in S_n\)).

The assumptions are satisfied: the spaces \(D_s\), \(s\in S_n\), and \(Z_n\) are, in this order, consecutive blocks \(G_m\), so (a) and (b) follow from Lemma 10(d); (c) is (2.2); \(\|v_\sigma^s\|\le3\eta\) is (3.5). Lemma 9 gives vectors \(g_\sigma^s\in D_s+Z_n\) that are a basis, with basis constant at most 28, of their linear span
\[\mathcal H_n\subset\mathcal W_n:=\sum_{s\in S_n}D_s+Z_n ,\]
and with \(\zeta_\sigma:=\zeta_{\sigma,s}\) for the last node \(s\) of \(S_n\),

(5.1) \(\tilde h_\sigma:=\sum_{s\in S_n}g_\sigma^s=h_{u,\sigma}+2^{-(n-k)}\zeta_\sigma\in\mathcal H_n\), \(\ \|\zeta_\sigma\|\le1\), for all \(\sigma\in\mathrm{Sel}_{n+1}\).

### 5.3 The subspace \(X_2\)

Let \(X_2\) be the closed linear span of \(\bigcup_{n\ge k}\mathcal H_n\). The spaces \(\mathcal W_k,\mathcal W_{k+1},\dots\) are sums of consecutive groups of blocks \(G_m\), in the right order. So (1.3) holds for them by Lemma 10(d), and Lemma 8 with \(K=28\) shows: \(X_2\) has a Schauder basis with basis constant at most \(2+4\cdot28=114\). (All \(\mathcal H_n\ne\{0\}\), because the \(g_\sigma^s\) are linearly independent.)

*\(X_2\) fails the RNP.* For \(n\ge k\) let
\[Q_n=\sum_{l=k}^{n-1}\tilde h_{\Xi_{l+1}}\in X_2\qquad(Q_k=0).\]
\(Q_n\) is \(\mathcal F_n\)-measurable and has finitely many values. By (5.1) and (3.4),
\[Q_n=(Y_{u,n}-Y_{u,k})+R_n,\qquad R_n=\sum_{l=k}^{n-1}2^{-(l-k)}\zeta_{\Xi_{l+1}} .\]
The series \(R_n\) converges in norm, uniformly on \(\Omega_0\), and \(\|R_n\|\le2\). So \(\|Q_n\|\le4+2=6\), and \((Q_n)_n\) converges exactly at the points at which \((Y_{u,n})_n\) converges. Hence \((Q_n)\) diverges with positive probability. By (3.6), \(\|\mathbb E(Q_{n+1}-Q_n|\mathcal F_n)\|\le\beta_n+2^{-(n-k)}\). So
\[M'_n=Q_n-\sum_{l=k}^{n-1}\mathbb E(Q_{l+1}-Q_l|\mathcal F_l)\qquad(n\ge k)\]
is an \(X_2\)-valued martingale for \((\mathcal F_n)_{n\ge k}\) with \(\|M_n'\|\le6+\frac\delta{32}+2\le9\), and \(Q_n-M_n'\) converges in norm, uniformly on \(\Omega_0\). (The conditional expectations are averages of values of \(Q_{l+1}-Q_l\), so they are in \(X_2\).) Hence the bounded \(X_2\)-valued martingale \((M'_n)\) diverges with positive probability, and by (R2) \(X_2\) fails the RNP. This proves Theorem C' in Case 2, and Theorem C' is proved. ∎

## 6. Proof of Theorem C and the answer to Problem 1

If \(X\) fails the RNP and has the CPCP, use Theorem C'. If \(X\) fails the CPCP, use Theorem B of `CONSTRUCTOR.md`: \(X\) has a subspace with a Schauder basis, with basis constant at most 90, that fails the PCP, hence fails the RNP. This proves Theorem C. ∎

**Corollary.** Let \(X\) be a real Banach space such that every closed subspace of \(X\) with a Schauder basis has the RNP. Then \(X\) has the RNP. (Contraposition of Theorem C.) Conversely the RNP passes to closed subspaces. So the RNP is determined by the subspaces with a Schauder basis, even by those with basis constant at most 114. Problem 1 of Bourgain's paper has the answer **yes** for real scalars.

## 7. What is not claimed

1. **PCP.** Nothing new is claimed for the same question with "PCP" in place of "RNP". If \(X\) fails the CPCP, Theorem B gives a subspace with a basis that fails the PCP. If \(X\) has the CPCP and fails the PCP, then \(X\) fails the RNP, and Theorem C' gives a subspace with a basis that fails the RNP; but it is not shown that this subspace fails the PCP. So the PCP version stays open in this case (by Theorem A and a theorem of Ghoussoub and Maurey one may add: \(X\) has finite cotype and contains \(\ell_1\)).
2. **CPCP.** It is not claimed that a space failing the CPCP has a subspace with a basis that fails the CPCP. Theorem B gives a subspace that fails the PCP. So this text does not say that the CPCP or the PCP is determined by the subspaces with a Schauder basis; only for the RNP this is claimed.
3. **Complex scalars.** Not claimed.
4. The constants (114, 28, 6) are not optimal. Nothing is claimed about basis constants near 1.
5. In Case 2 the martingale \((M_n')\) diverges with positive probability; it is not claimed that it diverges almost surely.
6. Theorem B is quoted, not proved again. The theorem for all spaces \(X\) depends on it. Theorem C' does not.

## 8. Relation to the literature

- **Bourgain 1980.** The scheme of Sections 1 and 2 is case II of the proof of his theorem on finite-dimensional decompositions (Studia Math. 67, p. 143-147): the small convex combinations (his Lemma 8), the localization (his Lemma 3), norming functionals which are chosen before the points and work for all points of the cells (his Lemmas 15-17), small corrections (his Lemma 18), the order of the choices (his Lemmas 19-20), the corrected points \(z_s\). I use cells \(C(A)=T(D(A))\) of an operator \(T\) in place of slices. This form of the lemmas (here Lemmas 1, 2, 3, 5, 6) is taken with small changes from `BLIND.md`, Section 3, which was written by another worker of this project as a reconstruction of Theorem A.
- **What is different from Bourgain's construction.** (i) The nodes are processed one at a time, so each node has its own block; in Bourgain's proof all nodes of one level are treated together and give one summand. This is a small change, and I do not claim that it is new. (ii) Each small convex combination is used in two separated copies. (iii) The random dyadic subtree: its level averages are almost martingales with flat increments. (iv) Lemma 9: flat vectors can be put, with a small error, into a space with a good basis, if \(X\) contains \(\ell_1^n\) uniformly. It is a variant of Lemma 5 of `CONSTRUCTOR.md`. I do not know a source for (iii) and (iv) in this context; I have not made a systematic search for them.
- **A dyadic tree alone is not enough.** J. Bourgain and H. P. Rosenthal (*Martingales valued in certain subspaces of \(L^1\)*, Israel J. Math. 37 (1980), 54-75; I have read only the abstract) constructed a subspace \(E\) of \(L^1\) that fails the RNP and has no bounded dyadic \(\delta\)-tree for any \(\delta>0\). In Case 1 the space contains a bounded dyadic tree \((y_u)\) with \(\|y_{ui}-y_u\|\ge\delta/16\). So Case 1 cannot occur for \(E\), and a proof of Theorem C needs something like Case 2 (or Theorem B).
- **B-convexity.** The equivalence of "not B-convex", "contains \(\ell_1^n\) uniformly" and "has no type \(p>1\)" is due to Giesy, James and Pisier; only (R3) is used.
- **Special cases that were known before** (Wessel; Ghoussoub-Godefroy-Maurey; Ghoussoub-Maurey; Girardi-Johnson; Hare; López; López-Pérez and Soler-Arias): see Appendix A.2.

## 9. Hostile rereading: where could an error be?

1. **Circular choices?** \(Z_n\) needs \(F_{m_n-1}\) and the number \(N_n\). \(N_n\) depends only on the \(r_s\) with \(|s|\le n\), and these are known, because all nodes of \(S_n\) have been processed. The spaces \(D_s\), \(s\in S_n\), are *not* known at this moment, since the points \(x_t\), \(t\in S_{n+1}\), are chosen later. This does no harm. Lemma 9 uses only (a) and (b) about the \(D_s\), and these follow from Lemma 10(d). The number of the vectors \(\zeta\) does not depend on \(\dim D_s\).
2. **Functionals before points.** In Lemma 10(c) the vector \(u\) contains points \(x_t\) of pending nodes, which are chosen after \(F_{m-1}\). (S3) was proved for *every* choice of points in the cells, simultaneously for all pending nodes, and each \(x_t\) is one fixed point of its cell \(C(A_t^{m-1})\) by (2.3). Every node of \(P_{m-1}\) enters with one coefficient only.
3. **All pending cells are treated in each closing operation**, also in the insertion steps. A given cell is changed only finitely many times before its node is processed.
4. **Kernel.** \(d_t\in\ker F_{m(s)-1}\) holds exactly, not only approximately, by the choice of \(w_t\). The correction \(w_t\) lies in \(H_{m(s)-1}\subset E_{m(s)}\), and so it is normed by all later \(F_m\).
5. **Injectivity (3.1)** is what makes the increments flat. With one copy only, two different \(v,v'\in2^n\) could select the same node \(s\), and the component of the increment in \(D_s\) could be large.
6. **Independence (3.2).** For different \(v\) of the same level the random choices use different variables \(U_{vi}\), and \(\Xi(v)\) is fixed on the atoms of \(\mathcal F_n\). There is no problem of measurability, because everything has finitely many values on each level.
7. **Order of the choices in Sections 3-5.** The tree \(S\), all blocks \(D_s\) and all \(Z_n\) are fixed before the random selection is introduced. \(X_1\) depends on one outcome \(\omega\). \(X_2\) depends only on \(u\), and all values of \(Q_n\) and \(M_n'\) are in \(X_2\).
8. **Case 1 needs the convergence for all \(u\) at the same outcome,** because (4.1) uses the limits at \(u0\) and \(u1\). This is the reason for the formulation of the two cases. In Case 2 one \(u\) is enough. The starting point \(Y_{u,k}=z_{\Xi(u)}\) is random and need not be in \(X_2\), therefore it is subtracted in \(Q_n\).
9. **Coincidences in Lemma 9.** The index set is \(\mathrm{Sel}_{n+1}\), not the set of the vectors \(h_{u,\sigma}\). Different \(\sigma\) may give the same vector, components may vanish; the proof does not notice this, because the lower estimate for the coefficients comes only from the vectors \(\zeta\).
10. **(T) or (L).** The decision is made before the construction and depends only on \(X\). Case 2 implies "no type \(p>1\)", so (L) was used and the \(Z_n\) are there. In Case 1 the \(Z_n\) are not used, no matter whether they are \(\{0\}\).
11. **Where the hypotheses are used.** "\(X\) fails the RNP": Lemma 1. "\(X\) has the CPCP": Lemma 3 only. If \(X\) has the RNP, there is no \(\delta\), and Lemmas 4, 5 break down.
12. **Sizes.** \(\varepsilon_m=2^{-m-7}\delta\); \(\|z_s-x_s\|\le\delta/64\); separation \(\delta/4\) for the \(x\), \(\delta/4-\delta/32\geq\delta/8\) for the averages; \(\|d_t\|\le3\); components of the increments \(\le3\cdot2^{-(n-|u|)}\); drift \(\le2^{-n-6}\delta\), sum \(\delta/32\); Lemma 9: \(2+3=5\) for \(U,V\), \(\eta\operatorname{var}\le6\|x\|\), \(4+18+6=28\); bases: \(2+4\cdot1=6\), \(2+4\cdot28=114\).
13. **Non-separable \(X\)** are allowed; separability is not used.
14. **Numerical test of Lemma 9** (`checks-C/check_flat_telescoping.py`, output `.out`): 48 small random examples, also with coinciding and vanishing vectors; the largest basis constant that was found is 4.9. This is only a sanity check and not a part of the proof.
15. **The strongest reasons to doubt the result.** The question has been open since 1980 and the proof is short. It is possible that the result is known and that I have not found it. For spaces that fail the CPCP everything depends on Theorem B. In Theorem C' the points that deserve the most careful check are Lemma 5 with (S3) for all pending cells, Lemma 10, (3.1)-(3.6) and Lemma 9.

## Appendix A. Theorem B: scope, credits, and the additions to its proof

The proof of Theorem B is Section 5 of `CONSTRUCTOR.md`. It passed a hostile audit (`AUDIT-B.md`: "VALID WITH MINOR FIXES", no error and no gap). That file is frozen. So the additions required by the audit (its Section 9) are given here; they belong to the proof. Names and notation are those of `CONSTRUCTOR.md`, Section 5.

### A.1 Statement and scope

**Theorem B.** Let \(X\) be a real Banach space that fails the CPCP. Then \(X\) has a closed subspace with a Schauder basis, with basis constant at most \(2+22\cdot4=90\), that fails the PCP, and hence fails the RNP.

The subspace is shown to fail the PCP; it is *not* shown that it fails the CPCP. So Theorem B does not say that the CPCP is determined by the subspaces with a Schauder basis, and it does not say this for the PCP either (it says nothing about spaces that have the CPCP and fail the PCP).

### A.2 Credits: what was known before

- *Finite-dimensional decompositions.* A space that fails the CPCP has a subspace with a finite-dimensional decomposition that fails the RNP (Bourgain 1980, case I), and one that fails the CPCP (D. Hare, J. Math. Anal. Appl. 147 (1990), 599-603).
- *Girardi and Johnson* (Canad. Math. Bull. 38 (1995), 207-214, p. 213): if \(X\) fails the CPCP and has their property (*-K), then \(X\) has a subspace with a basis that fails the RNP. This is the closest known result. Theorem B has the same conclusion without the hypothesis (*-K).
- *\(X\) does not contain \(\ell_1\).* If such an \(X\) fails the PCP, it has a subspace with a basis that fails the PCP: Ghoussoub and Maurey, J. Funct. Anal. 78 (1988), Theorem IV.6. (Quoted from papers of López and Mena and of Bossard and López; the paper itself was not accessible.) If such an \(X\) fails the CPCP, it has a subspace with a basis that fails the CPCP: López-Pérez and Soler-Arias (2011); for Asplund spaces López, J. Math. Anal. Appl. 239 (1999), 264-271.
- *\(X\) fails the complete continuity property (CCP).* Then \(X\) has a subspace with a basis that fails the RNP: A. Wessel, Publ. Math. Univ. Paris VII 28 (1987), 17-32. The review Zbl 0664.46017 says that this was also proved by Ghoussoub, Godefroy and Maurey. (Only the review was read.) A space that fails the CCP fails the CPCP. The converse is false: Ghoussoub, Maurey and Schachermayer, Trans. Amer. Math. Soc. 317 (1990), Section VI.
- The Memoir 378 of the AMS (1987) of Ghoussoub, Godefroy, Maurey and Schachermayer was not accessible.
- (N1), without the set \(G\), is Lemme 5.5 of Bourgain's course of 1979, as quoted by Rosenthal, J. Funct. Anal. 76 (1988), Lemma 4.5.
- The telescoping lemma (Lemma 5 of `CONSTRUCTOR.md`) needs vectors \(z_i^t\) that behave like the unit vectors of \(\ell_1^n\). It is used only in Case 2 of Lemma 6, where \(X\) contains \(\ell_1\).

### A.3 Additions to the proof

**(1) \([T]_N\) exists.** Let \(N\) be a set of states and \(T\subset N\). Call \(F\subset N\) *closed* if \(T\subset F\) and

(A.1) if \((x,b)\in N\) and there is \(e\in(0,b)\) such that for all \(G,k\) there is a good \((G,k,e)\)-step \((y_i,h_i)_{i\in I}\) from \(x\) with \((y_i,b-e)\in F\) for all \(i\in I\), then \((x,b)\in F\).

\(N\) is closed. An intersection \(F\) of closed sets \(F_\alpha\) is closed: if \((x,b)\) and \(e\) satisfy the hypothesis of (A.1) for \(F\), they satisfy it for every \(F_\alpha\supset F\), so \((x,b)\in F_\alpha\) for all \(\alpha\). Hence the intersection of all closed sets is the smallest closed set. This is \([T]_N\).

**(2) \([T]_N\) is the union of the ranks.** Let \(F_0=T\), and for an ordinal \(s>0\) let \(F_s\) be the union of \(F_{<s}:=\bigcup_{s'<s}F_{s'}\) and of the set of all \((x,b)\in N\) for which there is \(e\in(0,b)\) such that for all \(G,k\) there is a good \((G,k,e)\)-step from \(x\) with all \((y_i,b-e)\in F_{<s}\).

- \(F_s\subset[T]_N\) for all \(s\), by transfinite induction: if \(F_{<s}\subset[T]_N\) and \((x,b)\in F_s\setminus F_{<s}\), then the hypothesis of (A.1) holds for \([T]_N\), so \((x,b)\in[T]_N\).
- The sets \(F_s\) increase with \(s\), and they are subsets of the set \(N\). So there is an ordinal \(\tau\) with \(F_{\tau+1}=F_\tau\). Then \(F_\tau\) is closed: it contains \(T\), and if the hypothesis of (A.1) holds for \(F_\tau=F_{<\tau+1}\), then \((x,b)\in F_{\tau+1}=F_\tau\). So \([T]_N\subset F_\tau\).

Therefore \([T]_N=F_\tau=\bigcup_sF_s\). The rank of \((x,b)\in[T]_N\) is the smallest \(s\) with \((x,b)\in F_s\).

**(3) The number \(e\) is fixed before \(G\) and \(k\).** Let \((x,b)\in[T]_N\setminus T\) have rank \(s\). Then \(s>0\) and \((x,b)\notin F_{<s}\), so by the definition of \(F_s\) there is a number \(e=e(x,b)\in(0,b)\), which depends only on the state \((x,b)\) (and on \(N,T\)), such that for *all* \(G,k\) there is a good \((G,k,e)\)-step from \(x\) all of whose states \((y_i,b-e)\) have rank less than \(s\). In Section 5.5 the order at a node \((x,b,z)\) that is not final is therefore: first \(e=e(x,b)\); then \(G\), which norms the space \(S_{r-1}\) constructed up to this moment, and \(k=p\); then the good \((G,k,e)\)-step, and with it the space \(H_r\).

**(4) The fact (F7).** The exact statement which is used is: *if \(X\) does not contain \(\ell_1\), \(D\subset X\) is bounded and 0 is in the weak closure of \(D\), then a sequence in \(D\) converges weakly to 0.* \(X\) need not be separable. Source: C. Soler Arias, thesis, Granada 2012 (hdl 10481/21726), Proposition 1.6, for every Banach space \(X\) and every bounded \(A\subset X\) that contains no sequence equivalent to the unit vector basis of \(\ell_1\). It follows from standard theorems in this way. By Kaplansky's theorem 0 is in the weak closure of a countable set \(D_0\subset D\). Let \(Y\) be the closed span of \(D_0\); \(Y\) is separable and does not contain \(\ell_1\). By the theorem of Odell and Rosenthal (Israel J. Math. 20 (1975), 375-384) every element of \(Y^{**}\) is the weak* limit of a sequence in \(Y\), so it is a function of the first Baire class on the compact metrizable space \((B_{Y^*},w^*)\). Let \(D_0\subset cB_Y\). Then \(cB_{Y^{**}}\) with the weak* topology is a pointwise compact set of functions of the first Baire class on a Polish space. By the theorem of Bourgain, Fremlin and Talagrand (Amer. J. Math. 100 (1978), 845-886) such a set is angelic, so a point in the closure of a subset is the limit of a sequence of this subset. Apply this to \(D_0\) and 0.

**(5) Ranges.** In \((I_p)\) the number \(r\) is in \((0,d/2)\), as in the definition of an admissible system. If \((II_p)\) holds with some \(r\), it holds with every larger \(r\) and the same vectors. So in (B) and (C) it is enough to consider \(r<d/2\), and then \(\|\hat v_t\|\ge d-r>0\). In Case 1 of the proof of Lemma 6 the value \(r=\min(e,d)/2\) may be equal to \(d/2\); this is covered. The space \(\{0\}\) counts as a space with a basis (in a good step it occurs only if all \(h_i=0\)).

**(6) Why \(w\le1\) in Section 5.5.** By Lemma 9, \((x_0,b_0)\in[T]_N\) with \(T=T_N(x_0,b_0;w,c)\) for small \(c>0\). This \(T\) is not empty: for \(T=\emptyset\) the empty set is closed, because a good step has at least one member, so \([\emptyset]_N=\emptyset\). Hence there is \(y\in K\) with \(\|y-x_0\|\ge w\), and \(w\le\operatorname{diam}K\le1\).
