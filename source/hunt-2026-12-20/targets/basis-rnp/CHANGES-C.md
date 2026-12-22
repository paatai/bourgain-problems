# CHANGES-C — corrections and additions to CONSTRUCTOR-C.md (P003)

22 December 2026. `CONSTRUCTOR-C.md` is frozen (sha256 `679edeff244559e16eeb03c515752b15969dd81bf369abb6a961a6f3cdb77db9`) and is not changed. Everything new is here.

| Section | content | status |
|---|---|---|
| 1 | second hostile reading of `CONSTRUCTOR-C.md`, Sections 0-6 | no error, no gap; small remarks |
| 2 | replacement texts for Theorem B (`CONSTRUCTOR.md`, Section 5) | finished texts |
| 3 | **Theorem B is not needed for Theorem C**: direct proof for all spaces that fail the PCP | new claim, complete proof, not yet audited |
| 4 | **complex scalars**: Theorem C holds for them, with a complex subspace and a complex basis | new claim, complete list of changes, not yet audited |
| 5 | proposal for the structure of the paper | |
| 6 | corrections of credits required by `AUDIT-C.md` | finished texts |
| 7 | optional: basis constant \(\lambda\) for every \(\lambda>3\) in place of 114, real and complex | new claim, complete proof, not yet audited |
| 8 | credit: dyadic trees in spaces of type \(p>1\) were known (Bourgain 1980) | |

With Sections 3 and 4 the result is:

> **Theorem C (final form).** Let \(X\) be a real or complex Banach space that fails the RNP. Then \(X\) has a closed subspace with a Schauder basis, with basis constant at most 114, that fails the RNP.

The proof uses only `CONSTRUCTOR-C.md`, Sections 1-5, and Sections 3 and 4 here, and the standard facts (R1)-(R4). It does not use Theorem A or Theorem B of `CONSTRUCTOR.md`.

## 1. Second hostile reading of CONSTRUCTOR-C.md, Sections 0-6

Read again completely at 12:18-12:22 UTC, every formula recomputed. **No error and no gap was found.** What I checked, with the point where an error would have been most dangerous:

| part | checked | result |
|---|---|---|
| Lemma 1 | exhaustion; \(\|x_{k,j}-x_{l,i}\|\le\frac1k+\frac1l\) on overlaps; the limit \(g\) represents \(T\) | right |
| Lemma 3 | \(Tf_0=\sum\mu_iTf_i\), \(f_i\in D(A_i)\); the set is inside \(U\cap C(A)\) | right |
| Lemma 4 | \(\frac\delta2-\frac\delta8-\frac\delta8=\frac\delta4\); separation is inherited by smaller cells; the two cells may be equal at the start | right |
| Lemma 5 | lower bound \(c=(1+4n/\delta)^{-1}\); positive measure by (1.2) for \(a_k^j\varphi_j\), also if \(a_k^j=0\); \(1-3\varrho/c=1/(1+\varepsilon)\) | right |
| Lemma 8 | \(2+4K\), also if the partial sum ends inside the last block | right |
| Lemma 9 | \(\|U\|\le2\|x\|\), \(\|V\|\le3\|x\|\), \(\eta\operatorname{var}\le6\|x\|\), \(4+18+6=28\); partial sums in the middle of a group \(t=s\) | right |
| 2.1, 2.2 | order of the choices: \(\mathrm{Sel}_{n+1}\) needs only \(r_s\), \(|s|\le n\); these are known at step \(m_n\) | right |
| (2.3)-(2.5) | \(x_s,x_t\in C(A_s^{m-1})\), (S5) for the state \(m-1\) and the pending node \(s\) | right |
| Lemma 10 | (c) uses (S3) for the state \(m-1\) with \(y_t=x_t\) for *all* pending \(t\) | right |
| (2.6)-(2.9) | sum of the \(\varepsilon\)'s along a path; (2.8) for both copies | right |
| 3.1-3.3 | injectivity, conditional independence, (3.4)-(3.6), \(\sum\beta_n=\delta/32\) | right |
| Section 4 | one \(\omega\) for all \(u\); blocks \(D'_v\) lie in different \(G_m\); \(\frac12\|y_{u0}-y_{u1}\|\ge\delta/16\) | right |
| 5.1 | \(\|\xi_v\|\le6\cdot2^{-(n-k)}\), \(2^{n-k}\) summands, \(12\,C\,2^{-(n-k)(1-1/p)}\) | right |
| 5.2, 5.3 | number of the \(\zeta_{\sigma,s}\) is \(\#\mathrm{Sel}_{n+1}\#S_n\); \(D_s\) (\(s\in S_n\)), \(Z_n\) are consecutive blocks; \(\|Q_n\|\le6\), \(\|M'_n\|\le9\) | right |

Small remarks. None of them changes a statement or a proof.

1. *A simpler (4.2).* (2.4), (2.9) and the convexity argument in the proof of (4.2) can be omitted; see the remark at the end of Section 3 below.
2. *Lemma 5, "Shrinking".* If \(x^j+\sum_ka_k^jy_k^j=0\), take any \(\varphi_j\in S_{X^*}\).
3. *Letters used twice.* \(J\) (number of net points in Lemma 5, index set in Lemma 9); \(T\) (operator, case (T)); \(P\) (probability on \(\Omega\), sets \(P_m\)); \(H_n\) in Lemma 8, \(H_m\) in (S4), \(\mathcal H_n\) in Section 5; \(N\) in Lemma 9 and \(N_n\) in 2.2; \(r\) in Lemma 3 and \(r_s\). For the paper rename some of them.
4. *Order in 5.2.* Between the steps in which the nodes of \(S_n\) are processed there is no insertion step, and \(Z_n\) follows immediately. So the blocks used in Lemma 9 are really consecutive. (Consecutive is not even needed: Lemma 10(d) holds for every subfamily of the blocks in their order.)
5. *Section 6* can be made independent of Theorem B; see Section 3 below.

## 2. Replacement texts for Theorem B (CONSTRUCTOR.md, Section 5)

With Section 3 below, Theorem B is no longer needed for Theorem C. It remains a separate theorem (its subspace fails the PCP). If the paper contains it, these are the changes required by `AUDIT-B.md`, Section 9. "App. A" is the Appendix A of the frozen `CONSTRUCTOR-C.md`; the texts there are finished and can be copied.

**2.1 Statement.** *Let \(X\) be a real Banach space that fails the CPCP. Then \(X\) has a closed subspace with a Schauder basis, with basis constant at most 90, that fails the PCP, and hence fails the RNP.* After it: "We do not know whether the subspace can be chosen such that it fails the CPCP. The theorem does not say that the CPCP or the PCP is determined by the subspaces with a Schauder basis." Credits: App. A.2.

**2.2 Section 5.4, definition of \([T]_N\).** Replace the sentence "For a set N of states and T in N let [T]_N be the smallest subset F of N ... then (x,b) in F." by App. A.3 (1) followed by App. A.3 (2). (Existence as an intersection of closed sets; \([T]_N=\bigcup_sF_s\); rank.) The sentence about \(b>c\) which follows stays: the set \(\{(x,b)\in N:b>c\}\) is closed in this sense if it contains \(T\).

**2.3 Section 5.5, choice of the step.** Replace the text from "By the definition of [T]_N [as the smallest set with its property] there is e in (0,b)" to "the rank of a state is the first s with (x,b) in F_s." and the following two sentences (to "for u in S_{r-1}.") by:

> Let \(s>0\) be the rank of \((x,b)\). By the definition of the ranks there is a number \(e\in(0,b)\), which depends only on \((x,b)\), such that for all \(G,k\) there is a good \((G,k,e)\)-step \((y_i,h_i)_{i\in I}\) from \(x\) such that all states \((y_i,b-e)\) are in \([T]_N\) and have a rank smaller than \(s\). First we fix this \(e\). Then let \(S_{r-1}\) be the space constructed up to this moment, let \(k=p\), and let \(G\) be a finite subset of \(S_{X^*}\) with \(\|u\|\le(1+e_r)\max_{g\in G}g(u)\) for \(u\in S_{r-1}\). We take a good \((G,k,e)\)-step for these \(G,k\).

**2.4 (F7).** Replace the text of (F7) by App. A.3 (4) (exact statement, source: C. Soler Arias, thesis, Granada 2012, Proposition 1.6, and the derivation from Kaplansky, Odell-Rosenthal and Bourgain-Fremlin-Talagrand).

**2.5 Ranges in Lemma 6.** After the definition of \((I_p)\) and \((II_p)\) insert: "Here \(r\in(0,d/2)\) in \((I_p)\). If \((II_p)\) holds for some \(r\), it holds for all larger \(r\) with the same vectors; so we may assume \(r<d/2\), and then \(\|\hat v_t\|\ge d-r>0\)."

**2.6 Section 5.5, "w <= 1".** Replace "w <= 1." by: "\(w\le1\): since \([\emptyset]_N=\emptyset\) (a good step has at least one member), the set \(T_N(x_0,b_0;w,c)\) is not empty for small \(c\), so there is \(y\in K\) with \(\|y-x_0\|\ge w\), and \(\operatorname{diam}K\le1\)."

**2.7 "Real".** Section 1 (notation): "All Banach spaces are real." The same word in the statements of Theorems A and B.

## 3. Direct proof for spaces that fail the PCP (without Theorem B)

**Proposition D.** Let \(X\) be a real Banach space that fails the PCP. Then \(X\) has a closed subspace with a Schauder basis, with basis constant at most 114, that fails the RNP.

*Consequence.* A space that fails the CPCP fails the PCP. So Proposition D and Theorem C' (spaces that have the CPCP and fail the RNP) together give Theorem C. In Section 6 of `CONSTRUCTOR-C.md` "use Theorem B" can be replaced by "use Proposition D". (Theorem B is not superfluous as a theorem: its conclusion "fails the PCP" is stronger. But it is not needed for Problem 1.)

*Idea.* The proof is that of Theorem C' with an easier construction of the tree. If the PCP fails, a point \(x_s\) is almost a convex combination of points \(y_j\) that are far from \(x_s\) and almost equal to \(x_s\) on finitely many given functionals. So the points of the children can be chosen at once when \(s\) is processed. All points of pending nodes are then known when the next norming functionals are chosen, and Lemmas 1-5 of `CONSTRUCTOR-C.md` are not needed. This is the easier one of the two cases in Bourgain's proof for finite-dimensional decompositions, done node by node and with two copies.

Numbers like (2.5), Lemma 10, Section 3.1 refer to `CONSTRUCTOR-C.md`; new formulas are (D1), (D2), ...

### 3.1 The tool

There are a nonempty bounded set \(K\subset X\) and \(\delta>0\) such that \(\operatorname{diam}(U\cap K)\ge\delta\) for every weakly open \(U\subset X\) with \(U\cap K\ne\emptyset\). We multiply \(K\) and \(\delta\) by the same positive number and then make \(\delta\) smaller, if necessary; so we may assume \(K\subset B_X\) and \(\delta\le1\).

**(D1)** *Let \(x\in K\), \(F\subset X^*\) finite, \(\eta>0\), \(\varepsilon>0\). There are \(r\in\mathbb N\), \(y_1,\dots,y_r\in K\) and \(\mu_1,\dots,\mu_r>0\) with \(\sum_j\mu_j=1\) such that*
\[\|y_j-x\|\ge\delta/3,\qquad|\varphi(y_j-x)|\le\eta\ \ (\varphi\in F,\ j\le r),\qquad\Big\|\sum_j\mu_jy_j-x\Big\|\le\varepsilon .\]

*Proof.* Let \(U=\{y\in X:|\varphi(y-x)|<\eta\text{ for }\varphi\in F\}\) and \(D=\{y\in U\cap K:\|y-x\|\ge\delta/3\}\). Let \(V\) be any weakly open set with \(x\in V\). The set \(U\cap V\cap K\) contains \(x\), so its diameter is at least \(\delta\). So it is not contained in the open ball with centre \(x\) and radius \(\delta/3\), because this ball has diameter at most \(2\delta/3\). Hence \(V\cap D\neq\emptyset\). This shows that \(x\) is in the weak closure of \(D\). By the Hahn-Banach theorem (Mazur) \(x\) is in the norm closure of the convex hull of \(D\). ∎

### 3.2 The tree

Nodes, node steps, insertion steps, their order, \(m(s)\), \(m_n\), \(P_m\), (2.1) and \(\varepsilon_m=2^{-m-7}\delta\) are as in Section 2 and 2.1, with one change: the number of children may be different in the two copies. The children of \(s\) are \(s^\frown(i,j)\) with \(i\in\{0,1\}\), \(1\le j\le r_{s,i}\), and there are weights \(\mu_{s,i,j}>0\) with \(\sum_j\mu_{s,i,j}=1\) for \(i=0\) and for \(i=1\). The cases (T) and (L) are decided at the beginning, as in Section 2.

For every node \(t\) a point \(x_t\in K\) is chosen at the moment when \(t\) is created, that is, when its parent is processed. "Known after step \(m\)" are \(o\) and all children of the nodes processed in the steps \(1,\dots,m\).

*State after step \(m\):* the set \(P_m\); a finite-dimensional space \(E_m\) with \(x_t\in E_m\) for all nodes \(t\) that are known after step \(m\); a finite set \(F_m\subset S_{X^*}\) with

**(D2)** \(\|x\|\le(1+\varepsilon_m)\max_{\varphi\in F_m}\varphi(x)\) for all \(x\in E_m\);

and the space \(H_m\) and the number \(\kappa_m\in(0,1]\) which Lemma 6 gives for \(F_m\).
[(D2): let \(\varepsilon'=\varepsilon_m/(1+\varepsilon_m)\), take a finite \(\varepsilon'\)-net of the unit sphere of \(E_m\) and for each \(x'\) in it a \(\varphi\in S_{X^*}\) with \(\varphi(x')=1\). If \(\|x\|=1\) and \(\|x-x'\|\le\varepsilon'\), then \(\varphi(x)\ge1-\varepsilon'=(1+\varepsilon_m)^{-1}\). If \(E_m=\{0\}\), take any \(\varphi\in S_{X^*}\).]

*State 0.* \(x_o\in K\) is any point, \(P_0=\{o\}\), \(E_0=\operatorname{span}\{x_o\}\). Choose \(F_0\), then \(H_0,\kappa_0\).

*Step \(m\) as a node step.* Let \(s\in P_{m-1}\) be the node to be processed.

1. *Copy 0.* (D1) for \(x_s\), \(F=F_{m-1}\), \(\eta=\kappa_{m-1}\varepsilon_{m-1}\), \(\varepsilon=\varepsilon_m\) gives \(r_{s,0}\), points \(x_{s^\frown(0,j)}\in K\) and weights \(\mu_{s,0,j}\).
2. *Copy 1.* For \(j\le r_{s,0}\) choose \(\psi_j\in S_{X^*}\) with \(\psi_j(x_{s^\frown(0,j)}-x_s)=\|x_{s^\frown(0,j)}-x_s\|\). (D1) for \(x_s\), \(F=F_{m-1}\cup\{\psi_1,\dots,\psi_{r_{s,0}}\}\), \(\eta=\min(\kappa_{m-1}\varepsilon_{m-1},\delta/12)\), \(\varepsilon=\varepsilon_m\) gives \(r_{s,1}\), points \(x_{s^\frown(1,j')}\in K\) and weights \(\mu_{s,1,j'}\). Then

 **(D3)** \(\|x_{s^\frown(0,j)}-x_{s^\frown(1,j')}\|\ge\psi_j(x_{s^\frown(0,j)}-x_s)-\psi_j(x_{s^\frown(1,j')}-x_s)\ge\frac\delta3-\frac\delta{12}=\frac\delta4\) for all \(j,j'\).
3. \(E_m=E_{m-1}+H_{m-1}+\operatorname{span}\{x_t:t\text{ child of }s\}\). Choose \(F_m\), then \(H_m,\kappa_m\).

*Step \(m=m_n\) as an insertion step.* All nodes of \(S_n\) have been processed, so all \(r_{s,i}\) with \(|s|\le n\) are known, and with them \(S_{n+1}\) and the finite set \(\mathrm{Sel}_{n+1}\) (Section 3.1). \(Z_n\) is chosen as in 2.2: \(Z_n=\{0\}\) in case (T); in case (L) \(Z_n\) is the span of vectors \(\zeta_{\sigma,s}\in\ker F_{m-1}\), \(\sigma\in\mathrm{Sel}_{n+1}\), \(s\in S_n\), with (2.2), which exist by Lemma 7. \(E_m=E_{m-1}+Z_n\). Choose \(F_m\), then \(H_m,\kappa_m\).

### 3.3 The blocks

Let \(t\) be a child of \(s\) and \(m=m(s)\). By (D1), \(|\varphi(x_t-x_s)|\le\kappa_{m-1}\varepsilon_{m-1}\) for \(\varphi\in F_{m-1}\). So Lemma 6 gives \(w_t\in H_{m-1}\) with (2.5): \(\varphi(w_t)=\varphi(x_t-x_s)\) for \(\varphi\in F_{m-1}\), \(\|w_t\|\le\varepsilon_{m-1}\). Let \(d_t=x_t-x_s-w_t\), \(D_s=\operatorname{span}\{d_t:t\text{ child of }s\}\), \(G_0=\operatorname{span}\{x_o\}\), \(G_{m(s)}=D_s\), \(G_{m_n}=Z_n\), as in 2.3.

**Lemma 10 holds**, with \(V_m=E_m\):

- (a) \(G_m\subset\ker F_{m-1}\) for \(m\ge1\). This is clear.
- (b) \(G_0+\dots+G_m\subset E_m\). Indeed \(G_0=E_0\) and \(E_{m-1}\subset E_m\). In an insertion step \(G_m=Z_n\subset E_m\). In a node step \(x_s\in E_{m-1}\) (\(s\) is known after step \(m-1\)), \(x_t\in E_m\) and \(w_t\in H_{m-1}\subset E_m\), so \(d_t\in E_m\).
- (c) \(\|u\|\le(1+\varepsilon_{m-1})\|u+g\|\) for \(u\in G_0+\dots+G_{m-1}\), \(g\in G_m\). Indeed \(u\in E_{m-1}\); by (D2) there is \(\varphi\in F_{m-1}\) with \(\|u\|\le(1+\varepsilon_{m-1})\varphi(u)\), and \(\varphi(u)=\varphi(u+g)\) by (a).
- (d) follows from (c) as before: \(\|g_0+\dots+g_m\|\le2\|g_0+\dots+g_q\|\) for \(m\le q\), \(g_l\in G_l\).

### 3.4 The points \(z_s\)

Let \(z_o=x_o\), \(z_t=z_s+d_t\) for a child \(t\) of \(s\). (2.6) and (2.7) hold with the same proofs (\(\|x_s\|\le1\) because \(K\subset B_X\)). Let \(s\in S_n\) and \(m=m(s)\). Then, for \(i=0,1\),

(2.8) \(\big\|\sum_j\mu_{s,i,j}d_{s^\frown(i,j)}\big\|\le\big\|\sum_j\mu_{s,i,j}x_{s^\frown(i,j)}-x_s\big\|+\sum_j\mu_{s,i,j}\|w_{s^\frown(i,j)}\|\le\varepsilon_m+\varepsilon_{m-1}\le2\varepsilon_n=\beta_n\).

Instead of (2.9) we have, by (D3) and (2.5),

**(D4)** \(\|d_{s^\frown(0,j)}-d_{s^\frown(1,j')}\|\ge\frac\delta4-2\varepsilon_{m-1}\ge\frac\delta4-\frac\delta{64}=\frac{15}{64}\delta\) for all \(j,j'\).

### 3.5 The rest of the proof

*Section 3 (random dyadic subtree)* uses only the definition of the \(z_s\), (2.7) and (2.8). It is valid without change, if one writes \(\mu_{s,i,j}\) for \(\mu_{s,j}\), \(r_{s,i}\) for \(r_s\), and uses for each \(s\) two partitions \((I_{s,i,j})_j\), \(i=0,1\), of \([0,1)\) into intervals of lengths \(\mu_{s,i,j}\): \(\Xi(vi)=\Xi(v)^\frown(i,j)\) if \(U_{vi}\in I_{\Xi(v),i,j}\).

*Section 4 (Case 1)* uses (2.9) at two places. (i) \(D_v'\ne\{0\}\): this follows from (D4). (ii) The estimate (4.2). It is replaced by

**(4.2')** \(\|y_{u0}-y_{u1}\|\ge\delta/10\).

*Proof.* Let \(s=\sigma(u)\) and \(n>|u|\). For \(v\in2^n\), \(v\ge ui\), we have \(z_{\sigma(v)}=z_s+d_{\sigma(ui)}+\sum d_{\sigma(v')}\), where \(v'\) runs through the proper extensions of \(ui\) with \(v\ge v'\). If \(v''\) is the predecessor of such a \(v'\), then \(d_{\sigma(v')}\in D_{\sigma(v'')}\) and \(|v''|\ge|u|+1\), so the block \(D_{\sigma(v'')}=G_{m(\sigma(v''))}\) comes later than \(D_s=G_{m(s)}\). Therefore
\[Y_{u0,n}(\omega)-Y_{u1,n}(\omega)=(d_{\sigma(u0)}-d_{\sigma(u1)})+q,\]
where the first vector is in \(G_{m(s)}\) and \(q\) is a sum of vectors of blocks \(G_l\) with \(l>m(s)\). By Lemma 10(d) and (D4), \(\frac{15}{64}\delta\le2\|Y_{u0,n}(\omega)-Y_{u1,n}(\omega)\|\). So \(\|Y_{u0,n}(\omega)-Y_{u1,n}(\omega)\|\ge\frac{15}{128}\delta\ge\frac\delta{10}\). Let \(n\to\infty\). ∎

So \(\|\xi_{n+1}-\xi_n\|\ge\delta/20\) at every point, and \(X_1\) fails the RNP. The rest of Section 4 is unchanged.

*Section 5 (Case 2)* uses only (2.2), (2.7), (3.1)-(3.7), Lemmas 8, 9 and Lemma 10(d). It is valid without change.

So \(X_1\) (basis constant at most 6) or \(X_2\) (basis constant at most 114) is a subspace with a Schauder basis that fails the RNP. ∎

*Remark (the same simplification for Theorem C').* The proof of (4.2') works also in the situation of Theorem C'. There Lemma 4 and (2.3) give \(\|x_{s^\frown(0,j)}-x_{s^\frown(1,j')}\|\ge\delta/4\), and this is all that is needed. So (2.4), (2.9) and the old proof of (4.2) can be omitted, and Sections 3-5 become the same for both cases. See Section 5 below.

## 4. Complex scalars

**Theorem C (complex).** Let \(X\) be a complex Banach space that fails the RNP. Then \(X\) has a closed complex-linear subspace that has a Schauder basis over \(\mathbb C\), with basis constant at most 114, and fails the RNP.

The proof is the same (Theorem C' if \(X\) has the CPCP, Proposition D if \(X\) fails the PCP). Let \(X_{\mathbb R}\) be \(X\) regarded as a real Banach space. These notions are the same for \(X\) and for \(X_{\mathbb R}\): bounded and convex sets, the weak topology (the real-linear functionals on \(X\) are the functions \(\operatorname{Re}\varphi\), \(\varphi\in X^*\), and \(\|\operatorname{Re}\varphi\|=\|\varphi\|\)), PCP, CPCP, bounded martingales and their convergence, the RNP, the type (it is defined with real random signs).

*Convention.* Complex are: subspaces, spans, kernels, dimensions, functionals \(\varphi\in X^*\), bases and all coefficients \(a_k,a_j^t,a_t,a_{\sigma,s},c_j\). Real are: the space \(L_1(P)\), densities, weights \(\mu\), probabilities, averages. Then the following is changed, and nothing else.

1. **1.1.** \(L_1(P)\) is the real space, and \(T:L_1(P)\to X\) is real-linear, \(\|T\|\le1\). (R1) is used for \(X_{\mathbb R}\). [This is the same as for complex-linear operators on the complex \(L_1(P)\): they are the complex-linear extensions of the \(T\)'s.] For \(\varphi\in X^*\) the function \(h_\varphi\) is complex, \(h_\varphi=h_{\operatorname{Re}\varphi}+ih_{\operatorname{Im}\varphi}\). (1.1) and (1.2) are used only for real-linear functionals \(\rho=\operatorname{Re}(c\varphi)\), \(c\in\mathbb C\), with \(h_\rho=\operatorname{Re}(ch_\varphi)\).
2. **Lemma 2.** Apply the proof to the real functionals \(\operatorname{Re}\varphi,\operatorname{Im}\varphi\) (\(\varphi\in F\)) with \(\eta/2\).
3. **Lemma 4 (i).** Choose \(\varphi\in S_{X^*}\) with \(\operatorname{Re}\varphi(y_1-y_0)>\delta/2\) and write \(\operatorname{Re}\varphi\), \(\operatorname{Re}h_\varphi\) for \(\varphi\), \(h_\varphi\).
4. **Lemma 5.** \(E\) is a complex subspace, \(a\in\mathbb C^n\), and the conclusion is \(\|x+\sum a_ky_k\|\le(1+\varepsilon)\operatorname{Re}\varphi(x+\sum a_ky_k)\). In the proof \(\nu_{\mathbf A}\) is a seminorm on the complex space \(E\times\mathbb C^n\); the lower bound has the same proof; the net is a net of the compact set \(\{(x,a)\in E\times\mathbb C^n:|(x,a)|=1\}\); \(\varphi_j\in S_{X^*}\) is chosen with \(\varphi_j(x^j+\sum_ka_k^jy_k^j)=\|x^j+\sum_ka_k^jy_k^j\|\); and
\[A_k^j=\{\omega\in A_k^{j-1}:\operatorname{Re}(a_k^jh_{\varphi_j}(\omega))\ge\operatorname{Re}(a_k^j\varphi_j(y_k^j))-\varrho/(2n)\},\]
 which has positive measure by (1.2) for the functional \(\operatorname{Re}(a_k^j\varphi_j)\). In the rest of the proof \(\varphi_j(\dots)\) is replaced by \(\operatorname{Re}\varphi_j(\dots)\).
5. **(L) and Lemma 7.** (L) is needed with complex coefficients:

 **(L\(_{\mathbb C}\))** For every \(N\) there are \(e_1,\dots,e_N\in X\) with \(\frac12\sum|a_i|\le\|\sum a_ie_i\|\le\sum|a_i|\) for all \(a_i\in\mathbb C\).

 *If \(X\) has no type \(p>1\), then (L\(_{\mathbb C}\)) holds.* Proof. Let \(\tau=1/200\). By (R3) for \(X_{\mathbb R}\), with a constant near 1, there are \(e_1,\dots,e_N\in B_X\) with \(\|\sum_i\theta_ie_i\|\ge N-\tau\) for all \(\theta\in\{-1,1\}^N\). Choose \(\psi_\theta\in S_{X^*}\) with \(\psi_\theta(\sum_i\theta_ie_i)=\|\sum_i\theta_ie_i\|\). Then \(\sum_i(1-\operatorname{Re}\theta_i\psi_\theta(e_i))\le\tau\), and all summands are \(\ge0\), because \(|\psi_\theta(e_i)|\le1\). So \(|\psi_\theta(e_i)-\theta_i|^2=|\theta_i\psi_\theta(e_i)-1|^2\le2-2\operatorname{Re}\theta_i\psi_\theta(e_i)\le2\tau\), i.e. \(|\psi_\theta(e_i)-\theta_i|\le\sqrt{2\tau}=\frac1{10}\). For \(a\in\mathbb C^N\) this gives \(\|\sum a_ie_i\|\ge\max_\theta|\psi_\theta(\sum a_ie_i)|\ge\max_\theta|\sum\theta_ia_i|-\frac1{10}\sum|a_i|\), and
\[\max_\theta\Big|\sum_i\theta_ia_i\Big|=\max_{t\in[0,2\pi]}\sum_i|\operatorname{Re}(e^{-it}a_i)|\ge\frac1{2\pi}\int_0^{2\pi}\sum_i|\operatorname{Re}(e^{-it}a_i)|\,dt=\frac2\pi\sum_i|a_i| .\]
 As \(\frac2\pi-\frac1{10}>\frac12\), the lower estimate follows. The upper estimate is clear. ∎

 With (L\(_{\mathbb C}\)) the proof of Lemma 7 (linear algebra) is the same, and gives \(\zeta_l\in\ker F\) with the estimate for all \(a_l\in\mathbb C\).
6. **Lemmas 1, 3, 6, 8, 9.** No change. (The proof of Lemma 9 uses only absolute values of coefficients; in Lemma 3 the weakly open set \(U\) is described by finitely many \(\varphi\in X^*\).)
7. **(R4).** An Auerbach basis exists in complex two-dimensional spaces, with the same proof (maximum of \(|\det|\) on pairs of vectors of the unit ball).
8. **Section 2.** In (S3) \(a\in\mathbb C^{P_m}\), and \(\varphi(\dots)\) on the right side is replaced by \(\operatorname{Re}\varphi(\dots)\). (S5) is meant for the complex numbers \(\varphi(y)\). In (2.2) the \(a_{\sigma,s}\) are complex. In the proof of Lemma 10(c): \(\|u\|\le(1+\varepsilon_{m-1})\operatorname{Re}\varphi(u)=(1+\varepsilon_{m-1})\operatorname{Re}\varphi(u+g)\le(1+\varepsilon_{m-1})\|u+g\|\).
9. **Sections 3-5.** No change. (\(D'_v\) is a complex space of dimension 1 or 2. In 5.1 the type of \(X\) is used for real random signs.)
10. **Section 3 of this file (Proposition D).** In (D1) Mazur's theorem is used for \(X_{\mathbb R}\); the convex combinations are real. In (D2) write \(\operatorname{Re}\varphi(x)\) for \(\varphi(x)\). In (D3): \(\|x_{s^\frown(0,j)}-x_{s^\frown(1,j')}\|\ge|\psi_j(x_{s^\frown(0,j)}-x_s)|-|\psi_j(x_{s^\frown(1,j')}-x_s)|\).

*Theorem B for complex scalars* is not needed here and is not claimed.

## 5. Proposal for the structure of the paper

The two constructions of the tree (Section 2 of `CONSTRUCTOR-C.md` for spaces with the PCP or the CPCP, Section 3 above for spaces that fail the PCP) give the same properties, and the rest of the proof uses only these. So the paper can be organized around one proposition.

**Proposition T (the tree).** Let \(X\) fail the RNP. There are \(\delta\in(0,1]\); a tree \(S=\bigcup S_n\) as in 2.1, in which \(s\) has the children \(s^\frown(i,j)\), \(i\in\{0,1\}\), \(1\le j\le r_{s,i}\); weights \(\mu_{s,i,j}>0\) with \(\sum_j\mu_{s,i,j}=1\); a vector \(z_o\) and vectors \(d_t\) (\(t\ne o\)); finite-dimensional spaces \(Z_n\) (\(n\ge0\)); such that with \(D_s=\operatorname{span}\{d_t:t\text{ child of }s\}\) and \(z_t=z_o+\sum d_{t'}\) (sum over the \(t'\ne o\) on the way from \(o\) to \(t\)):

1. the spaces \(\operatorname{span}\{z_o\};\ D_o;\ Z_0;\ D_s\,(s\in S_1);\ Z_1;\ D_s\,(s\in S_2);\ Z_2;\dots\), in this order, satisfy \(\|g_0+\dots+g_m\|\le2\|g_0+\dots+g_q\|\) for \(m\le q\);
2. \(\|z_s\|\le2\), \(\|d_t\|\le3\);
3. \(\|\sum_j\mu_{s,i,j}d_{s^\frown(i,j)}\|\le2^{-|s|-6}\delta\) for \(i=0,1\);
4. \(\|d_{s^\frown(0,j)}-d_{s^\frown(1,j')}\|\ge\delta/5\) for all \(j,j'\);
5. if \(X\) has no type \(p>1\), then \(Z_n\) contains vectors \(\zeta_{\sigma,s}\) (\(\sigma\in\mathrm{Sel}_{n+1}\), \(s\in S_n\)) with (2.2).

Proof: (A) \(X\) fails the PCP: Section 3.1-3.4 above, half a page. (B) \(X\) has the PCP (only the CPCP is used): Lemmas 1-6 and Section 2 of `CONSTRUCTOR-C.md`. In both cases Lemma 7 gives 5.

Then: random subtree (Section 3), Case 1 with (4.2') (Section 4), Lemmas 8 and 9, Case 2 (Section 5). They use only 1-5.

It is natural to begin with (A), because there the idea of the whole proof is visible without technical work.

## 6. Corrections of credits required by AUDIT-C.md (added 13:14 UTC)

`AUDIT-C.md` (13:12 UTC) says for the frozen text and for the paper version of 12:46 UTC: VALID WITH MINOR FIXES, no error, no gap; the complex case is right. The fixes concern credits. For `CONSTRUCTOR-C.md` they read:

1. **Section 0 and Section 8, origin of the question.** The question is Problem 2 of J. Diestel and J. J. Uhl, *The Radon-Nikodym theorem for Banach space valued measures*, Rocky Mountain J. Math. 6 (1976), 1-46, and is repeated in their book *Vector Measures* (1977), p. 87. Bourgain (1980, Problem 1) repeats it as still open. Replace "Problem 1 of J. Bourgain" by "a question of Diestel and Uhl (1976), repeated by Bourgain (1980, Problem 1)". (Found by the auditor; I did not know this.)
2. **Section 8 / A.2, known cases.** Add: the case of dual spaces was solved by Bourgain before 1978 (reported by Diestel, 1978).
3. **Section 0, exact places.** (R1) Diestel-Uhl, Theorem III.1.5. (R2) Diestel-Uhl, Corollary V.2.4 and Theorem V.2.8, or Chatterji 1968, Theorem 6. (R3) Pisier 1973, the theorem, (ii) ⇔ (iv).
4. **Lemma 5.** Credit also H. P. Rosenthal, Adv. Math. 70 (1988), Theorem 2.4 (the statement for slices).

## 7. Optional improvement: basis constant \(3+\varepsilon\) (added 13:24 UTC; not audited)

**Theorem C with a better constant.** *Let \(X\) be a real or complex Banach space that fails the RNP, and let \(\lambda>3\). Then \(X\) has a closed subspace with a Schauder basis, with basis constant at most \(\lambda\), that fails the RNP.*

The proof is the same with other parameters. Let \(\varepsilon\in(0,\frac1{10}]\). Changes:

1. *Smaller \(\varepsilon_m\).* \(\varepsilon_m=2^{-m-7}\delta\varepsilon\). Then \(\prod(1+\varepsilon_m)\le e^{\varepsilon/64}\le1+\varepsilon\), and Lemma 10(d) holds with \(1+\varepsilon\) in place of 2:

 (7.1) \(\|g_0+\dots+g_m\|\le(1+\varepsilon)\|g_0+\dots+g_q\|\) for \(m\le q\), \(g_l\in G_l\).

 All other estimates in Sections 2-4 (and in Section 3 above) become better, not worse.
2. *Almost isometric \(\ell_1^N\).* In (L) and in (2.2) the constant \(\frac12\) is replaced by \(1-\varepsilon\). This is possible by (R3) ("with constants arbitrarily near to 1"); Lemma 7 and its proof do not change.
3. *Larger fillers.* In Section 5.2 use \(g_\sigma^s=h_{u,\sigma}^s+\varepsilon^{-1}2^{-(n-k)}(\zeta_{\sigma,s}-\zeta_{\sigma,s^-})\), where \(s^-\) is the node of \(S_n\) before \(s\) (and \(\zeta_{\sigma,s^-}=0\) for the first node). Then \(\sum_sg_\sigma^s=h_{u,\sigma}+\varepsilon^{-1}2^{-(n-k)}\zeta_\sigma\).

 In 5.3 the series \(R_n\) gets the factor \(\varepsilon^{-1}\). It still converges uniformly, \(\|R_n\|\le2/\varepsilon\), and \((M'_n)\) is still a bounded martingale that diverges with positive probability. Nothing else is needed for the failure of the RNP.

*Basis constant of \(X_2\).* We estimate the partial sums directly, without Lemmas 8 and 9. Let \(x\) be a finite linear combination of the basis vectors, and let \(x'\) be a partial sum of it that ends in \(\mathcal H_n\). Write \(\eta=2^{-(n-k)}\), \(N=\#S_n\), number the nodes of \(S_n\) in their order by \(t=1,\dots,N\), and let \(a_\sigma^t\) be the coefficients of the vectors \(g_\sigma^t\) of \(\mathcal H_n\) in \(x\), \(a_\sigma^{N+1}=0\). Then \(x=y+U+V+r\), where \(y\) is the part of \(x\) in the earlier spaces \(\mathcal H_l\), \(r\) the part in the later ones,
\[U=\sum_{t,\sigma}a_\sigma^th_\sigma^t,\qquad V=\frac\eta\varepsilon\sum_{t,\sigma}(a_\sigma^t-a_\sigma^{t+1})\zeta_{\sigma,t}\in Z_n .\]
Let \(\operatorname{var}=\sum_{t,\sigma}|a_\sigma^t-a_\sigma^{t+1}|\). If \(x'\) ends with a part \(J'\) of the vectors with \(t=s\), then \(x'=y+U_{<s}+E+V'\), where \(U_{<s}\) is the part of \(U\) with \(t<s\), \(E=\sum_{\sigma\in J'}a_\sigma^sh_\sigma^s\), and \(\|V'\|\le\frac\eta\varepsilon\operatorname{var}\) (the variation of the truncated coefficients is at most var, as in the proof of Lemma 9). Now:

- \(\|y+U_{<s}\|\le(1+\varepsilon)\|x\|\) by (7.1), because the \(D_s\) (\(s\in S_n\)) come after all blocks of the earlier \(\mathcal H_l\).
- \(\|V\|\le\|y+U+V\|+\|y+U\|\le2(1+\varepsilon)\|x\|\) by (7.1).
- \((1-\varepsilon)\frac\eta\varepsilon\operatorname{var}\le\|V\|\). So \(\|V'\|\le\frac{2(1+\varepsilon)}{1-\varepsilon}\|x\|\).
- \(\|E\|\le3\eta\sum_\sigma|a_\sigma^s|\le3\eta\operatorname{var}\le\frac{6\varepsilon(1+\varepsilon)}{1-\varepsilon}\|x\|\).

Together
\[\|x'\|\le\Big(1+\varepsilon+\frac{(2+6\varepsilon)(1+\varepsilon)}{1-\varepsilon}\Big)\|x\| ,\]
and the bracket tends to 3 as \(\varepsilon\to0\). If \(x=0\), the third estimate gives \(\operatorname{var}=0\) for every \(n\), so all coefficients vanish. So the vectors \(g_\sigma^s\) are linearly independent, and they form a Schauder basis of \(X_2\).

*Basis constant of \(X_1\).* Here \(x=y+w+r\) with \(w\in D'_v\), and a partial sum that ends in \(D'_v\) is \(y+\pi w\) with \(\|\pi\|\le1\) (Auerbach basis). \(\|y\|\le(1+\varepsilon)\|x\|\), \(\|w\|\le2(1+\varepsilon)\|x\|\). So \(\|y+\pi w\|\le3(1+\varepsilon)\|x\|\). ∎

*Complex scalars.* The theorem holds for them too. The estimates above use only absolute values of coefficients and (7.1), and an Auerbach basis exists over \(\mathbb C\). The only new point is that (L\(_{\mathbb C}\)) of Section 4 must be improved from \(\frac12\) to \(1-\varepsilon\). This is James' blocking argument:

> For \(N\in\mathbb N\) let \(c_N\) be the supremum of all \(c\ge0\) for which there are \(e_1,\dots,e_N\in B_X\) with \(\|\sum a_ie_i\|\ge c\sum|a_i|\) for all \(a_i\in\mathbb C\). Then \(c_{N+1}\le c_N\le1\), and \(c_N\ge\frac12\) by (L\(_{\mathbb C}\)).
> *Claim: \(c_{NM}\le c_Nc_M\).* Let \(0<c<c_{NM}\), \(c'>c_N\), and let \(e_{ij}\in B_X\) (\(i\le N\), \(j\le M\)) satisfy the lower estimate with \(c\). For each \(j\) the vectors \(e_{1j},\dots,e_{Nj}\) do not satisfy it with \(c'\); so there is \(u_j=\sum_ia_{ij}e_{ij}\) with \(\sum_i|a_{ij}|=1\) and \(\|u_j\|<c'\). Then \(u_j/c'\in B_X\) and \(\|\sum_jb_ju_j/c'\|\ge\frac c{c'}\sum_j|b_j|\) for all \(b_j\in\mathbb C\). Hence \(c_M\ge c/c'\). Let \(c\to c_{NM}\), \(c'\to c_N\).
> Let \(N\to\infty\) with \(M\) fixed, \(c_\infty=\lim c_N\ge\frac12\): \(c_\infty\le c_\infty c_M\), so \(c_M=1\) for every \(M\). ∎

*Remarks.* (i) The bound 3 comes from \(\|x'\|\le\|y+U_{<s}\|+\|V'\|+\|E\|\) with the limits \(1+2+0\). I do not know whether constants below 3 are always possible. (ii) Numerical test (`checks-C/check_three_plus_eps.py`, output `.out`): in 11 small examples in which (7.1) and (2.2) hold with constant 1 the largest constant found is 2.94, and no value exceeds the bound \(3+6\varepsilon\) which the proof gives there. This is only a sanity check. (iii) With this version Lemma 8 and Lemma 9 are not needed any more as separate statements.

## 8. A remark on dyadic trees (credits; added 13:24 UTC)

In case (T) (type \(p>1\)) the proof gives a bounded dyadic \(\delta'\)-tree. **The existence of such a tree in this case is known**, only the basis is new: J. Bourgain, *A nondentable set without the tree property*, Studia Math. 68 (1980), 131-139, Proposition 3(2): a separable Banach space that fails the RNP has the tree property if \(c_0\) is not isomorphic to a quotient of \(X\). Type \(p>1\) passes to quotients, and \(c_0\) has no type \(p>1\). (Pass first to a separable subspace that fails the RNP.) The paper writer found this independently, and the paper of 13:00 UTC already cites it (`PAPER-NOTES.md`); nothing has to be changed there. The example that shows that a tree does not always exist is Bourgain-Rosenthal 1980; a first version is Bourgain's talk in the Séminaire d'analyse fonctionnelle (École Polytechnique) 1978-79, exposé 29.
