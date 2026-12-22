<!-- Blind reconstruction for P003 (basis, PCP and RNP). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-43a4836e-ffba-5c06-bf4d-49244b7a16bd) that saw only
the statement, not our proof; final message of 11:00 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

Statement copied word for word on: Tue Dec 22 10:28:48 AM UTC 2026 (`date -u`)

## THE STATEMENT (word for word)

THE STATEMENT (it may be true or false; find out which)

Notation. X is a real Banach space, "subspace" = closed subspace. X has the RNP (Radon-Nikodym property) if every bounded closed convex subset is dentable, equivalently if every bounded X-valued martingale converges almost everywhere in norm. X has the PCP (point of continuity property) if every nonempty bounded closed set has a point where the identity map (weak to norm) is continuous, equivalently if every nonempty bounded set has nonempty relatively weakly open subsets of arbitrarily small diameter. RNP implies PCP. X "contains l_infinity^n uniformly" if there is a constant lambda such that for every n there is an n-dimensional subspace that is lambda-isomorphic to l_infinity^n (equivalently: X has no finite cotype).

Theorem. Let X contain l_infinity^n uniformly.
(a) If X fails the PCP, then X has a subspace with a Schauder basis that fails the PCP.
(b) If X fails the RNP, then X has a subspace with a Schauder basis that fails the RNP.

Remark. A finite-dimensional decomposition whose summands have bases with uniformly bounded basis constants gives a basis; every finite-dimensional space W is well complemented in a finite-dimensional space with a good basis (Pelczynski; Johnson, Rosenthal and Zippin), and this complement can be found in X when X contains l_infinity^n uniformly. For (b) take care of the order of the choices: in Bourgain's construction for spaces that have the convex point of continuity property the finite-dimensional differences of one step are known only after the norming functionals of the next step are chosen.

(End of the statement.)

---

## 0. ANSWER

**(a) is true and (b) is true, exactly as stated.** The basis found below has basis constant at most \(2+40(1+3\lambda)\).

How the order problem in (b) is solved. Before the norming functionals of step \(p+1\) are chosen, the difference vectors of that step are not known, but their *number* \(n\) is. So I first reserve, inside the kernel of the old functionals, a copy \(U\) of \(\ell_\infty^{N(n)}\), where \(N(n)\) depends only on \(n\). The new functionals are then chosen so that they norm \(U\) together with everything else. Much later, when the span \(W\) of the differences is known (\(\dim W\le n\)), its complement \(Z\) is picked **inside \(U\)**. Lemma 2 says that this is possible for every \(W\) with \(\dim W\le n\).

The proof is self-contained. Section 6 says which ideas come from Bourgain's paper.

## 1. CONVENTIONS AND FOUR FINITE-DIMENSIONAL LEMMAS

\(X'\) is the dual space; \(B_X,B_{X'}\) are the closed unit balls and \(S_X,S_{X'}\) the unit spheres. For a finite set \(F\subset X'\) put \(\ker F=\bigcap_{\varphi\in F}\ker\varphi\). \(\ell_\infty^N\) has the sup norm. The basis constant of a finite or infinite basis is the supremum of the norms of its partial sum projections. \(\lambda\ge1\) is the constant of the hypothesis; after multiplication by a scalar the hypothesis reads

(1.1) for every \(N\) there is a linear \(\tau:\ell_\infty^N\to X\) with \(\|v\|\le\|\tau v\|\le\lambda\|v\|\) for all \(v\).

Two standard facts about a finite-dimensional normed space \(E\), \(\dim E=d\):

(N1) \(S_{E'}\) has a \(\frac12\)-net with at most \(5^d\) elements, and for such a net \((\varphi_j)\) we have \(\max_j\varphi_j(x)\ge\frac12\|x\|\) for all \(x\in E\). [Volume argument; choose \(\varphi\in S_{E'}\) with \(\varphi(x)=\|x\|\) and \(j\) with \(\|\varphi-\varphi_j\|\le\frac12\).]

(N2) If \(E\subset X\) and \(\varepsilon>0\), there is a finite \(F\subset S_{X'}\) such that for every \(x\in E\) some \(\varphi\in F\) satisfies \(\|x\|\le(1+\varepsilon)\varphi(x)\). [Take a finite \(\eta\)-net of the compact set \(S_{E'}\) with \(\eta=\varepsilon/(1+\varepsilon)\) and extend its elements by Hahn-Banach. If \(E=\{0\}\), any \(\varphi\in S_{X'}\) will do.]

**Lemma 1.** Let \(\tau:\ell_\infty^{L(q+1)}\to X\) be linear with \(\|v\|\le\|\tau v\|\le\lambda\|v\|\), and let \(\Psi\subset X'\) have at most \(q\) elements. Then there is a linear map \(\iota\) from \(\ell_\infty^L\) into the range of \(\tau\) with \(\|c\|\le\|\iota c\|\le\lambda\|c\|\) for all \(c\) and \(\psi\circ\iota=0\) for all \(\psi\in\Psi\).
Consequently, under (1.1), for every finite \(F\subset X'\) and every \(N\) there is a linear \(\tau:\ell_\infty^N\to\ker F\) with \(\|v\|\le\|\tau v\|\le\lambda\|v\|\).

*Proof.* Split the \(L(q+1)\) coordinates into \(L\) disjoint blocks of \(q+1\) coordinates. The vectors supported in the \(l\)-th block form a space of dimension \(q+1\), so the at most \(q\) linear equations \(\psi(\tau v)=0\), \(\psi\in\Psi\), have a solution \(v_l\) in it with \(\|v_l\|=1\). The \(v_l\) have disjoint supports, so \(\|\sum_lc_lv_l\|=\max_l|c_l|\). Put \(\iota c=\tau(\sum_lc_lv_l)\). For the second part apply the first one with \(\Psi=F\), \(q=\operatorname{card}F\), \(L=N\) and a map \(\tau\) from (1.1) defined on \(\ell_\infty^{N(q+1)}\). ∎

**Lemma 2 (the complement is found inside a space that depends only on the dimension).** For \(n\ge1\) put \(N(n)=5^{n^2}(5^n+1)\), and put \(K_\lambda=10(1+3\lambda)\). Let \(\tau:\ell_\infty^{N(n)}\to X\) be linear with \(\|v\|\le\|\tau v\|\le\lambda\|v\|\), and let \(U\) be its range. Then for **every** subspace \(W\subset X\) with \(1\le\dim W\le n\) there is a subspace \(Z\subset U\) such that \(W\cap Z=\{0\}\) and \(W+Z\) has a basis with basis constant at most \(K_\lambda\).

*Proof.* Let \(m=\dim W\) and let \((e_i,e_i')_{i\le m}\) be an Auerbach basis of \(W\): \(\|e_i\|=\|e_i'\|=1\), \(e_i'(e_k)=\delta_{ik}\).

*Step 1 (Pełczyński's trick).* For \(j=(k-1)m+i\) with \(1\le k,i\le m\) put \(u_j=e_i\) and \(u_j'=\frac1m e_i'\). If \(J=(k-1)m+i_0\) with \(1\le k,i_0\le m\), then for \(w\in W\)
\[\sum_{j\le J}u_j'(w)u_j=\frac{k-1}m\,w+\frac1m\sum_{i\le i_0}e_i'(w)e_i .\]
This has norm at most \((\frac{k-1}m+\frac{i_0}m)\|w\|\le2\|w\|\), and it equals \(w\) for \(J=m^2\).
Let \(V=\mathbb R^{m^2}\) with \(|t|_V=\max_{J\le m^2}\|\sum_{j\le J}t_ju_j\|\). This is a norm because all \(u_j\ne0\), and the unit vectors are a basis of \(V\) with basis constant 1. Let \(Q:V\to W\), \(Qt=\sum_jt_ju_j\), and \(R:W\to V\), \(Rw=(u_j'(w))_j\). Then \(\|Q\|\le1\), \(\|R\|\le2\), \(QR=\mathrm{id}_W\). Put \(V_0=\ker Q\). Then \(\dim V_0=m^2-m\le n^2\), and for \(t\in V\) we have \(t-RQt\in V_0\) and \(|t-RQt|_V\le3|t|_V\).

*Step 2 (choice of \(Z\)).* Put \(L=5^{n^2}\), \(q=5^n\), so \(N(n)=L(q+1)\). By (N1) for \(V_0\) there is a linear \(\theta:V_0\to\ell_\infty^L\) with \(\frac12|t|_V\le\|\theta t\|\le|t|_V\) (repeat functionals if there are fewer than \(L\)). By (N1) for \(W\) and Hahn-Banach there is \(\Psi\subset S_{X'}\) with \(\operatorname{card}\Psi\le q\) and \(\max_{\psi\in\Psi}|\psi(w)|\ge\frac12\|w\|\) for \(w\in W\). Lemma 1 gives \(\iota:\ell_\infty^L\to U\) with \(\|c\|\le\|\iota c\|\le\lambda\|c\|\) and \(\psi\circ\iota=0\) for \(\psi\in\Psi\). Put \(Z=\iota\theta(V_0)\subset U\). For \(w\in W\), \(z\in Z\) we get \(\|w+z\|\ge\max_\psi|\psi(w+z)|=\max_\psi|\psi(w)|\ge\frac12\|w\|\), hence
\[\|w\|\le2\|w+z\|,\qquad\|z\|\le3\|w+z\| ,\]
and in particular \(W\cap Z=\{0\}\).

*Step 3.* Define \(\Lambda:V\to W+Z\) by \(\Lambda t=Qt+\iota\theta(t-RQt)\). Then \(\|\Lambda t\|\le(1+3\lambda)|t|_V\). Let \(w\in W\) and \(z=\iota\theta t_0\) with \(t_0\in V_0\). Since \(Q(Rw+t_0)=w\), we get \(\Lambda(Rw+t_0)=w+z\), and since \(|t_0|_V\le2\|\theta t_0\|\le2\|\iota\theta t_0\|\),
\[|Rw+t_0|_V\le2\|w\|+2\|z\|\le10\|w+z\| .\]
So \(\Lambda\) is onto. As \(\iota\theta\) is injective, \(\dim(W+Z)=m+(m^2-m)=\dim V\), so \(\Lambda\) is bijective, and \(\|\Lambda\|\,\|\Lambda^{-1}\|\le10(1+3\lambda)\). The images of the unit vectors of \(V\) are a basis of \(W+Z\) with basis constant at most \(K_\lambda\). ∎

**Lemma 3 (small corrections).** For every finite \(F\subset X'\) there are a finite-dimensional subspace \(H\subset X\) and \(\kappa\in(0,1]\) such that for every \(v\in X\) there is \(w\in H\) with \(\varphi(w)=\varphi(v)\) for all \(\varphi\in F\) and \(\|w\|\le\kappa^{-1}\max_{\varphi\in F}|\varphi(v)|\).

*Proof.* Let \(\Theta:X\to\mathbb R^F\), \(\Theta v=(\varphi(v))_{\varphi\in F}\), with the max norm on \(\mathbb R^F\). Choose a finite-dimensional \(H\subset X\) that \(\Theta\) maps bijectively onto \(\Theta(X)\). Put \(w=(\Theta|_H)^{-1}\Theta v\) and \(\kappa^{-1}=\max(1,\|(\Theta|_H)^{-1}\|)\). ∎

**Lemma 4 (gluing).** Let \(\varepsilon_p>0\) with \(\prod_p(1+\varepsilon_p)\le2\), let \(K\ge1\), let \(Y_1=G_1,G_2,G_3,\dots\) be finite-dimensional subspaces of \(X\), \(Y_{p+1}=Y_p+G_{p+1}\), and suppose
\[\|u\|\le(1+\varepsilon_p)\|u+g\|\qquad(u\in Y_p,\ g\in G_{p+1},\ p\ge1),\]
and every \(G_p\ne\{0\}\) has a basis with basis constant at most \(K\). Then the concatenation of these bases is a Schauder basis of \(Y=\overline{\bigcup_pY_p}\) with basis constant at most \(2+4K\) (if \(\dim Y=\infty\)).

*Proof.* The inequality gives \(Y_p\cap G_{p+1}=\{0\}\) and a projection \(\pi_p:Y_{p+1}\to Y_p\) with kernel \(G_{p+1}\) and \(\|\pi_p\|\le1+\varepsilon_p\). On \(Y_q\), \(q\ge p\), let \(S_p=\pi_p\pi_{p+1}\cdots\pi_{q-1}\) (\(S_p=\mathrm{id}\) on \(Y_p\)). As \(\pi_q=\mathrm{id}\) on \(Y_q\), this is consistent and defines \(S_p\) on \(\bigcup_qY_q\), with \(\|S_p\|\le2\); \(S_p\) is the identity on \(Y_p\) and vanishes on \(G_r\) for \(r>p\). Put \(S_0=0\). Let \((g_j)\) be the concatenated bases, \(x=\sum_{j\le M}c_jg_j\), \(k\le M\), \(g_k\in G_p\). Then \(\sum_{j\le k}c_jg_j=S_{p-1}x+\varrho(S_px-S_{p-1}x)\), where \(\varrho\) is a partial sum projection of the basis of \(G_p\) (note \(S_px-S_{p-1}x\in G_p\)). So \(\|\sum_{j\le k}c_jg_j\|\le(2+4K)\|x\|\). By Grunblum's criterion \((g_j)\) is a basic sequence with constant at most \(2+4K\); its closed span is \(Y\). ∎

## 2. PROOF OF (a)

**Lemma 5 (Kaplansky's compactness argument).** Let \(D\subset X\), let \(0\) be in the weak closure of \(D\), let \(F\subset X'\) be finite, \(\eta>0\), \(p\in\mathbb N\). Then there is a finite \(D'\subset D\) such that \(|\varphi(d)|<\eta\) for all \(\varphi\in F\), \(d\in D'\), and such that for all \(\psi_1,\dots,\psi_p\in B_{X'}\) some \(d\in D'\) satisfies \(|\psi_i(d)|<1/p\) for \(i=1,\dots,p\).

*Proof.* Let \(D_1=\{d\in D:|\varphi(d)|<\eta\ \forall\varphi\in F\}\). For given \(\psi_1,\dots,\psi_p\) there is \(d\in D_1\) with \(|\psi_i(d)|<1/p\) for all \(i\), because \(0\) is in the weak closure of \(D\). So the sets \(O_d=\{(\psi_i)\in(B_{X'})^p:|\psi_i(d)|<1/p\ \forall i\}\), \(d\in D_1\), cover \((B_{X'})^p\). They are open for the product of the weak-star topologies, for which \((B_{X'})^p\) is compact. Take a finite subcover. ∎

**Setting.** \(X\) fails the PCP. By the second form of the PCP in the statement there are a nonempty bounded set \(\mathcal A\subset X\) and \(\delta\in(0,1]\) such that \(\operatorname{diam}O>\delta\) for every nonempty relatively weakly open \(O\subset\mathcal A\). For \(a\in\mathcal A\) put \(D_a=\{a'-a:a'\in\mathcal A,\ \|a'-a\|>\delta/2\}\). Then \(0\) is in the weak closure of \(D_a\): if \(G\) is a weakly open neighbourhood of \(0\), then \(\mathcal A\cap(a+G)\) has diameter \(>\delta\), so it contains \(a'\) with \(\|a'-a\|>\delta/2\), i.e. \(a'-a\in G\cap D_a\). Put \(\varepsilon_p=\delta2^{-p-3}\); then \(\sum_p\varepsilon_p=\delta/8\) and \(\prod_p(1+\varepsilon_p)\le e^{1/8}<2\).

**Choices.** Stage 1: \(a_1\in\mathcal A\) arbitrary, \(b_1=a_1\), \(k_1=1\), \(Y_1=G_1=\operatorname{span}\{a_1\}\).
After stage \(p\) we have a finite-dimensional \(Y_p\), an integer \(k_p\), points \(a_1,\dots,a_{k_p}\in\mathcal A\) and \(b_1,\dots,b_{k_p}\in Y_p\) with \(\|a_j-b_j\|\le\sum_{r<p}\varepsilon_r\). Stage \(p+1\), in this order:

1. \(F_p\subset S_{X'}\) finite such that for each \(u\in Y_p\) some \(\varphi\in F_p\) has \(\|u\|\le(1+\varepsilon_p)\varphi(u)\) (N2).
2. \(H_p,\kappa_p\) from Lemma 3 for \(F_p\).
3. For **every** \(j\le k_p\) a finite set \(D_{p,j}\subset D_{a_j}\) from Lemma 5 for \(D_{a_j}\), \(F_p\), \(\eta=\kappa_p\varepsilon_p\) and the number \(p\).
4. For \(d\in D_{p,j}\) a vector \(w_d\in H_p\) with \(\varphi(w_d)=-\varphi(d)\) for \(\varphi\in F_p\) and \(\|w_d\|\le\varepsilon_p\) (Lemma 3).
5. \(W_{p+1}=\operatorname{span}\{d+w_d:j\le k_p,d\in D_{p,j}\}\subset\ker F_p\). Let \(n=\dim W_{p+1}\); \(n\ge1\), because \(\|d+w_d\|\ge\delta/2-\varepsilon_p>0\).
6. **(★a: here the hypothesis on \(\ell_\infty^n\) is used.)** By Lemma 1 there is \(\tau:\ell_\infty^{N(n)}\to\ker F_p\) with \(\|v\|\le\|\tau v\|\le\lambda\|v\|\). Lemma 2 gives \(Z_{p+1}\subset\operatorname{range}\tau\subset\ker F_p\) such that \(G_{p+1}=W_{p+1}+Z_{p+1}\) has a basis with constant at most \(K_\lambda\).
7. \(Y_{p+1}=Y_p+G_{p+1}\). Number the pairs \((a_j+d,\;b_j+d+w_d)\), \(j\le k_p\), \(d\in D_{p,j}\), as \((a_i,b_i)\), \(k_p<i\le k_{p+1}\). Then \(a_i\in\mathcal A\), \(b_i\in Y_{p+1}\), \(\|a_i-b_i\|\le\sum_{r\le p}\varepsilon_r\).

**\(Y=\overline{\bigcup Y_p}\) has a basis.** If \(u\in Y_p\), \(g\in G_{p+1}\), take \(\varphi\in F_p\) from 1. As \(\varphi(g)=0\), \(\|u\|\le(1+\varepsilon_p)\varphi(u+g)\le(1+\varepsilon_p)\|u+g\|\). Lemma 4 applies with \(K=K_\lambda\); \(\dim Y=\infty\), because all \(G_{p+1}\ne\{0\}\).

**\(Y\) fails the PCP.** \(\mathcal B=\{b_j:j\ge1\}\subset Y\) is bounded, since \(\|a_j-b_j\|\le\delta/8\). Let \(O\ne\emptyset\) be relatively weakly open in \(\mathcal B\), \(b_j\in O\). There are \(\psi_1,\dots,\psi_m\in X'\) (extend from \(Y\) by Hahn-Banach) and \(\eta>0\) with \(\{b\in\mathcal B:|\psi_i(b-b_j)|<\eta,\ i\le m\}\subset O\). Let \(c=\max(1,\|\psi_1\|,\dots,\|\psi_m\|)\) and choose \(p\ge m\) so large that \(k_p\ge j\) and \(c(1/p+\varepsilon_p)<\eta\). By 3, applied to \((\psi_1/c,\dots,\psi_m/c,0,\dots,0)\), there is \(d\in D_{p,j}\) with \(|\psi_i(d)|<c/p\) for \(i\le m\). Then \(b=b_j+d+w_d\in\mathcal B\), \(|\psi_i(b-b_j)|<c/p+c\varepsilon_p<\eta\), so \(b\in O\), and \(\|b-b_j\|\ge\delta/2-\varepsilon_p\ge\delta/4\). So every nonempty relatively weakly open subset of \(\mathcal B\) has diameter at least \(\delta/4\), and \(Y\) fails the PCP. This proves (a). ∎

## 3. PROOF OF (b)

**3.0 Reduction.** Let \(X\) fail the RNP. If \(X\) fails the PCP, then (a) gives a subspace with a basis that fails the PCP, hence fails the RNP (RNP implies PCP). So from now on **\(X\) has the PCP and fails the RNP.**

### 3.1 The operator \(T\)

Notation for a probability space \((\Omega,\Sigma,P)\), a bounded operator \(T:L_1(P)\to X\) and \(A\in\Sigma\), \(P(A)>0\):
\[D(A)=\{f\in L_1(P):f\ge0,\ \textstyle\int f\,dP=1,\ f=0\text{ a.e. off }A\},\qquad C(A)=T(D(A)).\]
\(C(A)\) is nonempty, bounded and convex, and \(A_1\subset A\) implies \(C(A_1)\subset C(A)\). For \(\varphi\in X'\) let \(h_\varphi\in L_\infty(P)\) be the function with \(\varphi(Tf)=\int fh_\varphi\,dP\) for all \(f\). Then

(3.1) \(\operatorname{ess\,inf}_Ah_\varphi\le\varphi(y)\le\operatorname{ess\,sup}_Ah_\varphi\) for all \(y\in C(A)\).

**Lemma 6.** If \(X\) fails the RNP, there are \((\Omega,\Sigma,P)\), a linear \(T:L_1(P)\to X\) with \(\|T\|\le1\), \(B\in\Sigma\) with \(P(B)>0\), and \(\delta\in(0,1]\) such that \(\operatorname{diam}C(A)>\delta\) for all \(A\in\Sigma^+:=\{A\in\Sigma:A\subset B,\ P(A)>0\}\).

*Proof.* There is an \(X\)-valued martingale \((\xi_n,\Sigma_n)\) on a probability space, \(\|\xi_n\|\le M\) for all \(n\), that does not converge a.e. Let \(\Sigma\) be generated by \(\bigcup\Sigma_n\). For \(f\in L_1(\Sigma_m)\) the vector \(Tf:=\int f\xi_n\,dP\) is the same for all \(n\ge m\), and \(\|Tf\|\le M\|f\|_1\). \(\bigcup_mL_1(\Sigma_m)\) is dense in \(L_1(P)\), so \(T\) extends to \(L_1(P)\) with \(\|T\|\le M\).

Claim: there are \(B\) with \(P(B)>0\) and \(k\in\mathbb N\) with \(\operatorname{diam}C(A)>1/k\) for all \(A\subset B\), \(P(A)>0\). Suppose not. Then for each \(k\) every set of positive measure contains a set \(A\) of positive measure with \(\operatorname{diam}C(A)\le1/k\). A maximal disjoint family of such sets is countable and covers \(\Omega\) up to a null set; call it \((A_{k,j})_j\). Choose \(x_{k,j}\in C(A_{k,j})\) and put \(g_k=\sum_jx_{k,j}1_{A_{k,j}}\), so \(\|g_k\|\le M\). Splitting \(f1_{A_{k,j}}\) into positive and negative part gives \(\|T(f1_{A_{k,j}})-x_{k,j}\int_{A_{k,j}}f\|\le\frac1k\int_{A_{k,j}}|f|\), and summing over \(j\), \(\|Tf-\int fg_k\,dP\|\le\frac1k\|f\|_1\) for \(f\in L_1(P)\). If \(P(A_{k,j}\cap A_{l,i})>0\), let \(f\) be the normalized indicator of this intersection; then \(\|x_{k,j}-x_{l,i}\|\le\|x_{k,j}-Tf\|+\|Tf-x_{l,i}\|\le\frac1k+\frac1l\). So \(\|g_k-g_l\|\le\frac1k+\frac1l\) a.e.; \(g_k\) converges uniformly off a null set to a bounded strongly measurable \(g\), and \(Tf=\int fg\,dP\) for all \(f\). For \(A\in\Sigma_n\) we get \(\int_A\xi_n=T1_A=\int_Ag\), i.e. \(\xi_n=E[g|\Sigma_n]\).

But \(E[g|\Sigma_n]\to g\) a.e.: given \(\varepsilon>0\) choose \(m\) and a simple \(\Sigma_m\)-measurable \(s\) with \(E\|g-s\|<\varepsilon^2\). For \(n\ge m\), \(\|E[g|\Sigma_n]-g\|\le E[\|g-s\|\,|\Sigma_n]+\|g-s\|\). By Doob's maximal inequality \(P(\sup_nE[\|g-s\|\,|\Sigma_n]>\varepsilon)<\varepsilon\), and \(P(\|g-s\|>\varepsilon)<\varepsilon\). So \(\limsup_n\|E[g|\Sigma_n]-g\|\le2\varepsilon\) off a set of measure at most \(2\varepsilon\), for every \(\varepsilon>0\). This contradicts the choice of \((\xi_n)\) and proves the claim. Finally replace \(T\) by \(T/M\) and put \(\delta=\min(1,1/(kM))\). ∎

Fix \(T,B,\delta,\Sigma^+\) from Lemma 6. Then \(C(A)\subset B_X\) for all \(A\in\Sigma^+\).

### 3.2 Three lemmas on the sets \(C(A)\)

**Lemma 7 (localization).** Let \(A\in\Sigma^+\), \(F\subset X'\) finite, \(\eta>0\). Then \(A\) is, up to a null set, a finite disjoint union of sets \(A_i\in\Sigma^+\) with \(|\varphi(y)-\varphi(y')|\le\eta\) for all \(\varphi\in F\), \(y,y'\in C(A_i)\).

*Proof.* \((h_\varphi)_{\varphi\in F}\) is a bounded map into \(\mathbb R^F\). Divide a cube containing its range into finitely many cells of side at most \(\eta\), take the preimages in \(A\), drop the null ones and use (3.1). ∎

**Lemma 8 (small convex combinations; here the PCP is used).** Let \(A\in\Sigma^+\), \(\varepsilon>0\). There are \(A_1,\dots,A_r\in\Sigma^+\), \(A_i\subset A\), and \(\mu_i>0\), \(\sum\mu_i=1\), such that \(\sum_i\mu_iC(A_i):=\{\sum_i\mu_iy_i:y_i\in C(A_i)\}\) has diameter \(<\varepsilon\).

*Proof.* \(C(A)\) is nonempty and bounded, so by the PCP there is a weakly open \(G\) with \(G\cap C(A)\ne\emptyset\) and \(\operatorname{diam}(G\cap C(A))<\varepsilon\). Let \(f_0\in D(A)\) with \(Tf_0\in G\); let \(F\subset X'\) be finite and \(\eta>0\) with \(\{y:|\varphi(y-Tf_0)|<\eta\ \forall\varphi\in F\}\subset G\). Take the sets of Lemma 7 for \(A,F,\eta/2\), put \(\mu_i=\int_{A_i}f_0\,dP\), and keep the indices with \(\mu_i>0\). Then \(\sum\mu_i=1\) and \(Tf_0=\sum\mu_iTf_i\) with \(f_i=\mu_i^{-1}f_01_{A_i}\in D(A_i)\). If \(y_i\in C(A_i)\), then \(|\varphi(\sum\mu_iy_i-Tf_0)|\le\sum\mu_i|\varphi(y_i-Tf_i)|\le\eta/2\) for \(\varphi\in F\). So \(\sum\mu_iy_i\in G\cap C(A)\) (\(C(A)\) is convex). ∎

**Lemma 9 (moving away).** Let \(A\in\Sigma^+\), \(x\in X\). There is \(A'\in\Sigma^+\), \(A'\subset A\), with \(\|y-x\|\ge\delta/2\) for all \(y\in C(A')\).

*Proof.* As \(\operatorname{diam}C(A)>\delta\), there is \(y_0\in C(A)\) with \(\|y_0-x\|>\delta/2\). Take \(\varphi\in S_{X'}\) with \(\varphi(y_0-x)>\delta/2\) and \(A'=\{\omega\in A:h_\varphi(\omega)\ge\varphi(x)+\delta/2\}\). If \(P(A')=0\), then (3.1) gives \(\varphi(y_0)\le\varphi(x)+\delta/2\), a contradiction. For \(y\in C(A')\), (3.1) gives \(\varphi(y-x)\ge\delta/2\). ∎

### 3.3 Norming functionals that are chosen before the points

**Lemma 10.** Let \(A_1,\dots,A_n\in\Sigma^+\), let \(E\subset X\) be a finite-dimensional subspace and \(\varepsilon>0\). There are \(A_k'\in\Sigma^+\), \(A_k'\subset A_k\), and a finite set \(F\subset S_{X'}\) such that for every \(x\in E\) and \(a\in\mathbb R^n\) there is \(\varphi\in F\), depending only on \((x,a)\), with
\[\Big\|x+\sum_ka_ky_k\Big\|\le(1+\varepsilon)\,\varphi\Big(x+\sum_ka_ky_k\Big)\quad\text{for every choice of }y_k\in C(A_k'),\ k=1,\dots,n .\]

*Proof.* On \(E\times\mathbb R^n\) put \(|(x,a)|=\|x\|+\sum|a_k|\). For \(\mathbf A=(A_1,\dots,A_n)\in(\Sigma^+)^n\) let
\[\nu_{\mathbf A}(x,a)=\sup\Big\{\Big\|x+\sum_ka_ky_k\Big\|:y_k\in C(A_k)\Big\}.\]
This is a seminorm (a supremum of seminorms), \(\nu_{\mathbf A}\le|\cdot|\), and it decreases when the \(A_k\) are made smaller.

*Lower bound.* For **every** \(\mathbf A\in(\Sigma^+)^n\) we have \(\nu_{\mathbf A}(x,a)\ge c\,|(x,a)|\) with \(c=(1+4n/\delta)^{-1}\). Indeed, choose \(y_k,\tilde y_k\in C(A_k)\) with \(\|y_k-\tilde y_k\|>\delta\); changing only the \(k\)-th point gives \(|a_k|\delta\le2\nu_{\mathbf A}(x,a)\). So \(\sum|a_k|\le\frac{2n}\delta\nu_{\mathbf A}(x,a)\) and \(\|x\|\le\nu_{\mathbf A}(x,a)+\sum|a_k|\).

*Shrinking.* Let \(\varrho=c\varepsilon/(3(1+\varepsilon))\) and let \((x^j,a^j)_{j=1}^J\) be a \(\varrho\)-net of the compact sphere \(\{|(x,a)|=1\}\). Put \(\mathbf A^0=(A_1,\dots,A_n)\). Given \(\mathbf A^{j-1}\), choose \(y_k^j\in C(A_k^{j-1})\) with \(\|x^j+\sum_ka^j_ky^j_k\|>\nu_{\mathbf A^{j-1}}(x^j,a^j)-\varrho/2\), choose \(\varphi_j\in S_{X'}\) with \(\varphi_j(x^j+\sum_ka^j_ky^j_k)=\|x^j+\sum_ka^j_ky^j_k\|\), and put
\[A_k^j=\{\omega\in A_k^{j-1}:a^j_kh_{\varphi_j}(\omega)\ge a^j_k\varphi_j(y^j_k)-\varrho/(2n)\}.\]
This set has positive measure: otherwise \(a^j_kh_{\varphi_j}<a^j_k\varphi_j(y^j_k)-\varrho/(2n)\) a.e. on \(A_k^{j-1}\), and integration against a density \(f\in D(A_k^{j-1})\) with \(Tf=y_k^j\) gives a contradiction. By (3.1) applied to \(a_k^j\varphi_j\), \(a^j_k\varphi_j(y_k)\ge a^j_k\varphi_j(y^j_k)-\varrho/(2n)\) for \(y_k\in C(A_k^j)\). Hence
\[\varphi_j\Big(x^j+\sum_ka^j_ky_k\Big)\ge\nu_{\mathbf A^{j-1}}(x^j,a^j)-\varrho\qquad\text{for all }y_k\in C(A^j_k).\]

*End.* Put \(A_k'=A_k^J\), \(\nu=\nu_{\mathbf A^J}\), \(F=\{\varphi_1,\dots,\varphi_J\}\). Since \(\nu\le\nu_{\mathbf A^{j-1}}\) and \(C(A_k')\subset C(A_k^j)\), for all \(j\) and all \(y_k\in C(A_k')\): \(\varphi_j(x^j+\sum_ka^j_ky_k)\ge\nu(x^j,a^j)-\varrho\). Let \(|(x,a)|=1\) and take \(j\) with \(|(x,a)-(x^j,a^j)|\le\varrho\). As \(\|y_k\|\le1\), \(\|\varphi_j\|=1\) and \(\nu\le|\cdot|\), both sides change by at most \(\varrho\) when \((x^j,a^j)\) is replaced by \((x,a)\). So
\[\varphi_j\Big(x+\sum_ka_ky_k\Big)\ge\nu(x,a)-3\varrho\ge\Big(1-\frac{3\varrho}c\Big)\nu(x,a)=\frac{\nu(x,a)}{1+\varepsilon}\ge\frac1{1+\varepsilon}\Big\|x+\sum_ka_ky_k\Big\| .\]
For general \((x,a)\ne0\) use homogeneity (the functional of \((x,a)/|(x,a)|\)); for \((x,a)=0\) there is nothing to prove. ∎

The property in Lemma 10 is inherited by all smaller sets from \(\Sigma^+\).

### 3.4 The recursion: order of the choices

Put \(\varepsilon_p=\delta2^{-p-3}\); so \(\sum_p\varepsilon_p=\delta/8\), \(\prod_p(1+\varepsilon_p)<2\).
**After stage \(p\)** the following objects are known, and stage \(p+1\) uses only these:

- (S1) a finite index set \(I_p\subset\mathbb N^p\) and sets \(A_s\in\Sigma^+\) (\(s\in I_p\));
- (S2) a finite-dimensional subspace \(E_p\subset X\);
- (S3) a finite set \(F_p\subset S_{X'}\) such that for all \(x\in E_p\), \(a\in\mathbb R^{I_p}\) there is \(\varphi\in F_p\) with \(\|x+\sum_{s\in I_p}a_sy_s\|\le(1+\varepsilon_p)\varphi(x+\sum_{s\in I_p}a_sy_s)\) for **every** choice of \(y_s\in C(A_s)\);
- (S4) \(H_p,\kappa_p\) given by Lemma 3 for \(F_p\);
- (S5) \(|\varphi(y)-\varphi(y')|\le\kappa_p\varepsilon_p\) for \(\varphi\in F_p\), \(s\in I_p\), \(y,y'\in C(A_s)\).

**Stage 1.** \(I_1=\{1\}\), \(E_1=\{0\}\). Lemma 10 for the single set \(B\), \(E_1\), \(\varepsilon_1\) gives a set \(A_1'''\subset B\) and \(F_1\). Lemma 3 gives \(H_1,\kappa_1\). Lemma 7 (\(F_1\), \(\eta=\kappa_1\varepsilon_1\)) gives \(A_1\subset A_1'''\).

**Stage \(p+1\)**, in this order:

1. *Splitting.* For \(s\in I_p\) apply Lemma 8 to \(A_s\) and \(\varepsilon_{p+1}\): sets \(A'_{s,i}\in\Sigma^+\), \(A'_{s,i}\subset A_s\), and \(\mu_{s,i}>0\), \(1\le i\le r_s\), \(\sum_i\mu_{s,i}=1\), \(\operatorname{diam}\sum_i\mu_{s,i}C(A'_{s,i})<\varepsilon_{p+1}\). Put \(I_{p+1}=\{(s,i):s\in I_p,\ i\le r_s\}\) and \(n_{p+1}=\operatorname{card}I_{p+1}\). *From here on \(n_{p+1}\) is fixed.*
2. *Points of level \(p\).* For \(s\in I_p\) choose \(x_s\in\sum_i\mu_{s,i}C(A'_{s,i})\). Then \(x_s\in C(A_s)\), as \(C(A_s)\) is convex and contains every \(C(A'_{s,i})\).
3. *Moving away.* Lemma 9 for \(A'_{s,i}\) and \(x_s\) gives \(A''_{s,i}\subset A'_{s,i}\) with \(\|y-x_s\|\ge\delta/2\) for \(y\in C(A''_{s,i})\).
4. *Reserving room.* **(★b: here the hypothesis on \(\ell_\infty^n\) is used.)** By Lemma 1 there is a linear \(\tau_{p+1}:\ell_\infty^{N(n_{p+1})}\to\ker F_p\) with \(\|v\|\le\|\tau_{p+1}v\|\le\lambda\|v\|\). Let \(U_{p+1}\subset\ker F_p\) be its range.
5. \(E_{p+1}=E_p+H_p+\operatorname{span}\{x_s:s\in I_p\}+U_{p+1}\).
6. *Norming functionals.* Lemma 10 for the sets \(A''_{s,i}\), \((s,i)\in I_{p+1}\), the space \(E_{p+1}\) and \(\varepsilon_{p+1}\) gives \(A'''_{s,i}\subset A''_{s,i}\) and \(F_{p+1}\).
7. Lemma 3 for \(F_{p+1}\) gives \(H_{p+1},\kappa_{p+1}\).
8. *Localization.* Lemma 7 (\(F_{p+1}\), \(\eta=\kappa_{p+1}\varepsilon_{p+1}\)) gives \(A_{s,i}\in\Sigma^+\), \(A_{s,i}\subset A'''_{s,i}\).

Then (S1)-(S5) hold for \(p+1\) ((S3) because \(A_{s,i}\subset A'''_{s,i}\)). The recursion never mentions the spaces \(W\) and \(Z\) below. They are defined when the recursion is finished for all \(p\).

### 3.5 The summands (defined after the recursion)

Let \(p\ge1\), \((s,i)\in I_{p+1}\). By step 2 of stage \(p+1\), \(x_s\in C(A_s)\). By step 2 of stage \(p+2\), \(x_{s,i}\in C(A_{s,i})\subset C(A_s)\). So (S5) and Lemma 3 give \(w_{s,i}\in H_p\) with \(\varphi(w_{s,i})=\varphi(x_s-x_{s,i})\) for \(\varphi\in F_p\) and \(\|w_{s,i}\|\le\kappa_p^{-1}\kappa_p\varepsilon_p=\varepsilon_p\). Put
\[d_{s,i}=x_{s,i}-x_s+w_{s,i}\in\ker F_p,\qquad W_{p+1}=\operatorname{span}\{d_{s,i}:(s,i)\in I_{p+1}\}\subset\ker F_p .\]
\(\dim W_{p+1}\le n_{p+1}\). As \(x_{s,i}\in C(A_{s,i})\subset C(A''_{s,i})\), step 3 gives \(\|d_{s,i}\|\ge\delta/2-\varepsilon_p>0\), so \(\dim W_{p+1}\ge1\). Now Lemma 2 for \(\tau_{p+1}\), \(n=n_{p+1}\) and \(W=W_{p+1}\) gives \(Z_{p+1}\subset U_{p+1}\subset\ker F_p\) such that \(G_{p+1}=W_{p+1}+Z_{p+1}\) has a basis with basis constant at most \(K_\lambda\). Put \(Y_1=G_1=\operatorname{span}\{x_1\}\) (\(1\) is the only element of \(I_1\)), \(Y_{p+1}=Y_p+G_{p+1}\), \(Y=\overline{\bigcup_pY_p}\).

Table of dependencies (every object uses only objects from earlier stages or from the lines above it):

| object | chosen in | uses |
|---|---|---|
| \(A'_{s,i},\mu_{s,i},I_{p+1},n_{p+1}\) | stage p+1, step 1 | \(A_s\) |
| \(x_s\), \(s\in I_p\) | stage p+1, step 2 | \(A'_{s,i},\mu_{s,i}\) |
| \(A''_{s,i}\) | stage p+1, step 3 | \(A'_{s,i},x_s\) |
| \(U_{p+1}\) | stage p+1, step 4 | \(F_p\) and the number \(n_{p+1}\), nothing else |
| \(E_{p+1}\) | stage p+1, step 5 | \(E_p,H_p,x_s,U_{p+1}\) |
| \(F_{p+1},A'''_{s,i}\) | stage p+1, step 6 | \(E_{p+1},A''_{s,i}\) |
| \(H_{p+1},\kappa_{p+1},A_{s,i}\) | stage p+1, steps 7, 8 | \(F_{p+1},A'''_{s,i}\) |
| \(x_{s,i}\), \((s,i)\in I_{p+1}\) | stage p+2, step 2 | \(A_{s,i}\) (after \(F_{p+1}\)!) |
| \(w_{s,i},d_{s,i},W_{p+1}\) | after the recursion | \(x_s,x_{s,i},F_p,H_p,\kappa_p\) |
| \(Z_{p+1}\) | after \(W_{p+1}\) | \(W_{p+1},U_{p+1}\) |

### 3.6 \(Y\) has a Schauder basis

(i) \(Y_p\subset E_p+\operatorname{span}\{x_s:s\in I_p\}\). For \(p=1\) this is clear. If it holds for \(p\), then \(Y_p\subset E_{p+1}\) by step 5. Moreover \(W_{p+1}\subset\operatorname{span}\{x_{s,i}\}+\operatorname{span}\{x_s\}+H_p\subset\operatorname{span}\{x_{s,i}:(s,i)\in I_{p+1}\}+E_{p+1}\), and \(Z_{p+1}\subset U_{p+1}\subset E_{p+1}\). So it holds for \(p+1\).

(ii) \(\|u\|\le(1+\varepsilon_p)\|u+g\|\) for \(u\in Y_p\), \(g\in G_{p+1}\). By (i), \(u=x+\sum_{s\in I_p}a_sx_s\) with \(x\in E_p\), and \(x_s\in C(A_s)\). So (S3) with \(y_s=x_s\) gives \(\varphi\in F_p\) with \(\|u\|\le(1+\varepsilon_p)\varphi(u)\). Since \(G_{p+1}\subset\ker F_p\), \(\varphi(u)=\varphi(u+g)\le\|u+g\|\).

By Lemma 4 with \(K=K_\lambda\), \(Y\) has a Schauder basis with basis constant at most \(2+4K_\lambda\) (\(\dim Y=\infty\), because all \(G_{p+1}\ne\{0\}\)).

### 3.7 \(Y\) fails the RNP

Put \(z_1=x_1\) and \(z_{s,i}=z_s+d_{s,i}\). Then \(z_s\in Y_p\) for \(s\in I_p\), and \(z_s-x_s\) is the sum of the corrections \(w\) along the branch to \(s\), so \(\|z_s-x_s\|\le\sum_r\varepsilon_r\le1/8\) and \(\|z_s\|\le9/8\). For \(s\in I_p\):

- \(\|z_{s,i}-z_s\|=\|d_{s,i}\|\ge\delta/2-\varepsilon_p\);
- \(z_s-\sum_i\mu_{s,i}z_{s,i}=\big(x_s-\sum_i\mu_{s,i}x_{s,i}\big)-\sum_i\mu_{s,i}w_{s,i}\) has norm less than \(\beta_p:=\varepsilon_{p+1}+\varepsilon_p\), because \(x_s\) and \(\sum_i\mu_{s,i}x_{s,i}\) both lie in \(\sum_i\mu_{s,i}C(A'_{s,i})\), a set of diameter \(<\varepsilon_{p+1}\).

Let \(J_1=[0,1)\) and split each interval \(J_s\) into consecutive intervals \(J_{s,i}\) of length \(\mu_{s,i}|J_s|\). Let \(\mathcal D_p\) be the finite algebra generated by \(\{J_s:s\in I_p\}\) and \(\eta_p=\sum_{s\in I_p}z_s1_{J_s}\). Then \(\|E[\eta_{q+1}|\mathcal D_q]-\eta_q\|_\infty\le\beta_q\), hence \(\|E[\eta_{q+1}|\mathcal D_p]-E[\eta_q|\mathcal D_p]\|_\infty\le\beta_q\) for \(q\ge p\). So \(\zeta_p=\lim_qE[\eta_q|\mathcal D_p]\) exists uniformly, takes values in \(Y\), \((\zeta_p,\mathcal D_p)\) is a martingale, and \(\|\zeta_p-\eta_p\|_\infty\le\varrho_p:=\sum_{q\ge p}\beta_q\to0\). It is bounded, and for **every** \(t\in[0,1)\)
\[\|\zeta_{p+1}(t)-\zeta_p(t)\|\ge\|\eta_{p+1}(t)-\eta_p(t)\|-\varrho_{p+1}-\varrho_p\ge\frac\delta2-\varepsilon_p-\varrho_{p+1}-\varrho_p\longrightarrow\frac\delta2>0 .\]
So \((\zeta_p)\) is a bounded \(Y\)-valued martingale that converges at no point, and \(Y\) fails the RNP. This proves (b). ∎

## 4. WHERE IS "X CONTAINS l_infinity^n UNIFORMLY" USED?

- (b): only in line (★b), section 3.4, stage p+1, step 4: the existence of \(U_{p+1}\subset\ker F_p\) that is \(\lambda\)-isomorphic to \(\ell_\infty^{N(n_{p+1})}\), by the second part of Lemma 1. Its effect is seen in 3.5: \(Z_{p+1}\subset U_{p+1}\) makes the basis constant of \(G_{p+1}\) at most \(K_\lambda\). In addition the reduction 3.0 uses (a).
- (a): only in line (★a), section 2, step 6.
- If one puts \(U_{p+1}=Z_{p+1}=\{0\}\) in both constructions, the rest of the proof works for every \(X\) without the RNP, but it gives only a finite-dimensional decomposition \((W_p)\) (Bourgain's theorem), with no control of the basis constants of the \(W_p\). So the proof says nothing about bases when \(X\) has finite cotype.
- What is really used is this: there is \(K\) such that for every \(n\) and every finite \(F\subset X'\) there is a finite-dimensional \(U\subset\ker F\) such that every \(W\subset X\) with \(1\le\dim W\le n\) has a \(Z\subset U\) with \(W\cap Z=\{0\}\) for which \(W+Z\) has a basis with constant at most \(K\). Lemmas 1 and 2 give it when \(X\) contains \(\ell_\infty^n\) uniformly.

## 5. HOSTILE READING: WHAT I CHECKED

1. *Circularity.* \(F_{p+1}\) has to norm \(Z_{p+1}\); \(Z_{p+1}\) depends on \(W_{p+1}\); \(W_{p+1}\) depends on the points \(x_{s,i}\), which are chosen after \(F_{p+1}\). This is the trap. It is avoided because \(F_{p+1}\) norms all of \(E_{p+1}\supset U_{p+1}\), \(Z_{p+1}\subset U_{p+1}\), and \(U_{p+1}\) needs only \(F_p\) and the number \(n_{p+1}\). I checked that \(n_{p+1}\) is fixed in step 1 and that steps 2-8 and all later stages only shrink the sets \(A\) and never add indices of level \(p+1\).
2. *Lemma 2 is uniform in \(W\).* \(N(n)\) and \(U\) depend on \(n\) only; \(\Psi\), \(\iota\), \(Z\) are chosen after \(W\). Nothing is assumed on the position of \(W\) with respect to \(U\) (even \(W\subset U\) is allowed), because \(Z\subset\ker\Psi\) and \(\Psi\) norms \(W\).
3. *Points after functionals.* (S3) holds for every choice \(y_s\in C(A_s)\) with \(\varphi\) depending only on the coefficients. It is used only for \(y_s=x_s\), and \(x_s\in C(A_s)\) was checked in step 2.
4. *Lemma 10.* The lower bound \(c\) uses only \(\operatorname{diam}C(A)>\delta\) for all \(A\in\Sigma^+\). So it survives every shrinking, and \(c,\varrho,J\) are fixed before the first shrinking. There are finitely many shrinkings. Negative and zero \(a_k\) are covered, because \(A_k^j\) is defined with \(a^j_kh_{\varphi_j}\).
5. *Shrinking does not destroy earlier properties.* The small diameter (step 1), the distance to \(x_s\) (step 3), (S3) and (S5) are all inherited by smaller sets, because \(C(A_1)\subset C(A)\) for \(A_1\subset A\).
6. *Kernels.* \(W_{p+1}\subset\ker F_p\) by the choice of \(w_{s,i}\); \(Z_{p+1}\subset U_{p+1}\subset\ker F_p\) by step 4. Both are needed in 3.6 (ii).
7. *Size of corrections.* \(\kappa_p\) depends only on \(F_p\) and is known before \(A_s\) is chosen in step 8. So \(\|w_{s,i}\|\le\varepsilon_p\).
8. *PCP.* Used only in Lemma 8, for the bounded convex and in general not closed sets \(C(A)\); the second form of the PCP in the statement covers all nonempty bounded sets. (The two forms are equivalent. If all nonempty bounded sets have small weakly open pieces and \(A\) is closed, bounded and nonempty, choose inductively weakly open \(V_n\) with \(A\cap V_n\ne\emptyset\), \(\operatorname{diam}(A\cap V_n)<1/n\) and the weak closure of \(V_{n+1}\) inside \(V_n\); by completeness the sets \(A\cap V_n\) have a common point, and it is a continuity point. Conversely, if \(x\) is a continuity point of the norm closure of \(A\), small weak neighbourhoods of \(x\) meet \(A\) in nonempty sets of small diameter.) Only convex sets occur in Lemma 8, so for the main construction the convex PCP would be enough.
9. *Facts taken from the statement:* RNP is equivalent to a.e. convergence of bounded martingales (Lemma 6, 3.7), the two forms of the PCP (section 2, Lemma 8), RNP implies PCP (3.0).
10. *(a).* Every node \(j\) is treated at every stage \(p\) with \(k_p\ge j\). This is needed to reach all weak neighbourhoods. The weak topology of \(Y\) is the restriction of that of \(X\).
11. *Constants.* Lemma 2 was also tested numerically in five random examples (\(X=\ell_\infty^D\), \(\dim W=2,3\), \(\lambda=1,2,3\)): basis constants of \(W+Z\) between 2.1 and 3.1, bounds \(K_\lambda\) between 40 and 100. This is only a sanity check; the proof does not depend on it.
12. *Not claimed:* nothing is said about spaces that do not contain \(\ell_\infty^n\) uniformly.

I found no gap.

## 6. LITERATURE

- J. Bourgain, *Dentability and finite-dimensional decompositions*, Studia Math. 67 (1980), 135-148; I read the paper. No result of it is used as a black box. The scheme of section 3 is his case II, written with sets \(C(A)=T(D(A))\) instead of slices: Lemma 3 corresponds to his Lemma 18, Lemma 7 to his Lemma 3, Lemma 8 to his Lemma 8, Lemma 9 to his use of Lemma 14, Lemma 10 to his Lemmas 15-17, 3.4 to his Lemmas 19-20 and 3.7 to his Lemma 11. Different here: step 4 (reserving \(U_{p+1}\)), Lemma 2 (uniform in \(W\)), and the lower bound in Lemma 10, which replaces his Lemma 16.
- The trick in Lemma 2, step 1, is due to Pełczyński; see also Johnson, Rosenthal and Zippin. A proof is given above.
- Standard facts used without proof: Hahn-Banach, Banach-Alaoglu, Auerbach's lemma, \(L_1(P)'=L_\infty(P)\), Doob's maximal inequality, Grunblum's criterion for basic sequences, the \(5^d\) bound for \(\frac12\)-nets.
- Protocol: I did not open the repository, ran no git command, made no web search and used no helper. Bourgain's paper was fetched by direct URL from the archive matwbn.icm.edu.pl. To find the right file I looked at the first page of the other articles of volume 67 and then deleted them.

## 7. VERDICT

- **(a): RECONSTRUCTED** (true as stated; complete proof in sections 1 and 2)
- **(b): RECONSTRUCTED** (true as stated; complete proof in sections 1 and 3)

Proof finished: Tue Dec 22 10:52:21 AM UTC 2026. Last re-reading: Tue Dec 22 10:53:12 AM UTC 2026 (`date -u`)
