<!-- Blind reconstruction for P003, full answer (no hint). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-e55a1540-1d45-5777-a131-5148f8c1796f) that saw only
the statement and one paragraph of background (Bourgain's theorem on finite-dimensional decompositions; tools for its proof: an operator T from L_1 to X, the convex sets C(A), small convex combinations, functionals chosen before the points), not our proof; final message of 14:44 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

RECONSTRUCTED

# Statement (copied word for word)

Recorded at: Tue Dec 22 12:53:55 PM UTC 2026 (output of `date -u`)

DEFINITIONS. All Banach spaces are real. X has the Radon-Nikodym property (RNP) if every bounded X-valued martingale on a probability space converges almost surely in norm. X has the convex point of continuity property (CPCP) if for every nonempty bounded convex subset C of X and every eps > 0 there is a weakly open set U such that the intersection of U and C is nonempty and has norm diameter less than eps.

THE STATEMENT (it may be true or false; find out which).

Let X be a Banach space that has the CPCP and fails the RNP. Then X has a closed infinite-dimensional subspace with a Schauder basis that fails the RNP.

# Answer and plan

The statement is TRUE. Sections 1-9 are a complete proof. The only general facts used are the Hahn-Banach theorem, elementary facts on conditional expectations and Doob's maximal inequality.

Plan. A bounded divergent martingale gives an operator \(T:L_1\to X\) for which all sets \(C(A)=T\{\text{densities living on }A\}\) have diameter \(>\varepsilon\). We build a tree of sets and choose points \(z_s\) in them. Two ideas make it work.

1. The norming functionals of the span built so far are fixed BEFORE the points of the leaves are chosen, and simultaneously for all possible choices (Lemma 4). Then the leaf sets are shrunk until these functionals are almost constant on them. So the blocks \(E_k=\operatorname{span}\{z_{\text{child}}-z_{s_k}\}\) automatically form an FDD, and we get a basis as soon as every block is \(\ell_1\)-like with a constant that does not depend on the block.
2. The limits of the averages of the \(z_s\) over deep levels form the new divergent martingale. For this the averages over deep levels must have small diameter. In Case I this comes for free with binary branching. In Case II every node carries TWO sets: one of them receives the small averages given by the CPCP, the other one gives the \(\ell_1\)-structure of the block, and the two roles alternate from level to level.

# 1. Conventions

All spaces are real and \(B_X\) is the closed unit ball of \(X\). \((\Omega,\Sigma,P)\) is a probability space and \(T:L_1(P)\to X\) is linear with \(\|T\|\le1\); both are fixed by Lemma 1. A *set* is an element of \(\Sigma\) of positive measure. Inclusions, ess sup and ess inf are modulo null sets. For a set \(A\) let
\[
\mathcal P(A)=\Big\{f\in L_1(P): f\ge0,\ \int f\,dP=1,\ f=0\text{ a.e. off }A\Big\},\qquad C(A)=T(\mathcal P(A)).
\]
\(C(A)\) is a nonempty convex subset of \(B_X\), and \(A'\subset A\) implies \(C(A')\subset C(A)\).

For \(h\in L_\infty(P)\) let \(\operatorname{osc}_Ah=\operatorname{ess\,sup}_Ah-\operatorname{ess\,inf}_Ah\). For \(\varphi\in X^*\) we have \(T^*\varphi\in L_\infty(P)\), \(\|T^*\varphi\|_\infty\le\|\varphi\|\) and \(\varphi(Tf)=\int f\,T^*\varphi\,dP\). Hence
\[
\sup\varphi(C(A))=\operatorname{ess\,sup}_AT^*\varphi,\qquad \inf\varphi(C(A))=\operatorname{ess\,inf}_AT^*\varphi, \tag{1}
\]
and \(|\varphi(x)-\varphi(x')|\le\operatorname{osc}_AT^*\varphi\) for \(x,x'\in C(A)\).

*Tuples.* For a finite tuple \(\mathfrak B=(B_1,\dots,B_M)\) of sets (repetitions and overlaps are allowed) let
\[
\operatorname{Avg}(\mathfrak B)=\Big\{\frac1M\sum_{l=1}^Mx_l:\ x_l\in C(B_l)\Big\}.
\]
Since \(\operatorname{diam}K=\sup_{\|\varphi\|\le1}(\sup\varphi(K)-\inf\varphi(K))\) for every nonempty bounded \(K\), (1) gives
\[
\operatorname{diam}\operatorname{Avg}(\mathfrak B)=\sup_{\|\varphi\|\le1}\ \frac1M\sum_{l=1}^M\operatorname{osc}_{B_l}T^*\varphi. \tag{2}
\]
We write \(\mathfrak B'\le\mathfrak B\) ("\(\mathfrak B'\) is below \(\mathfrak B\)") if both have the same length and \(B'_l\subset B_l\) for all \(l\). Then \(\operatorname{Avg}(\mathfrak B')\subset\operatorname{Avg}(\mathfrak B)\). The tuple \(\mathfrak B\) is *\(\rho\)-small* if \(\operatorname{diam}\operatorname{Avg}(\mathfrak B)\le\rho\). It is *hereditarily \(\rho\)-large* if no tuple below it is \(\rho\)-small. Both properties pass from \(\mathfrak B\) to every tuple below \(\mathfrak B\).

# 2. The operator

**Lemma 1.** If \(X\) fails the RNP, there are \((\Omega,\Sigma,P)\), a linear \(T:L_1(P)\to X\) with \(\|T\|\le1\), a set \(\Omega_0\) and \(\varepsilon\in(0,2)\) such that \(\operatorname{diam}C(A)>\varepsilon\) for every set \(A\subset\Omega_0\).

*Proof.* Let \((M_n,\mathcal F_n)\) be a martingale with \(\|M_n\|\le1\) a.s. which does not converge a.s. (scale a bounded one; for the other reading of "bounded" see the remark below). Let \(\Sigma=\sigma(\bigcup\mathcal F_n)\). For \(f\in L_1(\mathcal F_n)\) put \(Tf=\int fM_n\,dP\). By the martingale property this does not depend on \(n\), and \(\|Tf\|\le\|f\|_1\). As \(\bigcup_nL_1(\mathcal F_n)\) is dense in \(L_1(\Sigma)\), \(T\) extends to \(L_1(P)\) with \(\|T\|\le1\).

Suppose the conclusion fails for this \(T\): for every set \(\Omega_0\) and every \(\varepsilon\in(0,2)\) there is a set \(A\subset\Omega_0\) with \(\operatorname{diam}C(A)\le\varepsilon\). By exhaustion, for every \(\varepsilon\) there is a countable partition \((A_i)\) of \(\Omega\) (mod null sets) into sets with \(\operatorname{diam}C(A_i)\le\varepsilon\). Choose \(x_i\in C(A_i)\) and let \(g_\varepsilon=\sum_i1_{A_i}x_i\). For \(f\ge0\) in \(L_1\) we have \(Tf=\sum_iT(f1_{A_i})\) and \(\|T(f1_{A_i})-x_i\int_{A_i}f\|\le\varepsilon\int_{A_i}f\). So \(\|Tf-\int fg_\varepsilon\|\le\varepsilon\|f\|_1\) for \(f\ge0\), and then for all \(f\in L_1\) by \(f=f^+-f^-\). If \((A_i),(x_i)\) belong to \(\varepsilon\) and \((A'_j),(x'_j)\) to \(\varepsilon'\), testing with \(f=1_{A_i\cap A'_j}/P(A_i\cap A'_j)\) gives \(\|x_i-x'_j\|\le\varepsilon+\varepsilon'\) whenever \(P(A_i\cap A'_j)>0\). So \(\|g_\varepsilon-g_{\varepsilon'}\|_\infty\le\varepsilon+\varepsilon'\), and \(g_{1/n}\to g\) in \(L_\infty(\Sigma;X)\) with \(Tf=\int fg\,dP\) for all \(f\in L_1\). Taking \(f=1_A\), \(A\in\mathcal F_n\), we get \(M_n=E(g|\mathcal F_n)\).

Then \(M_n\to g\) a.s. (Lévy). Indeed, given \(\lambda,\kappa>0\) take \(m\) and \(h\in L_1(\mathcal F_m;X)\) with \(\|g-h\|_{L_1(X)}\le\kappa\lambda\). For \(n\ge m\) we have \(\|M_n-g\|\le E(\|g-h\|\,|\mathcal F_n)+\|g-h\|\), and Doob's maximal inequality gives \(P(\limsup\|M_n-g\|>2\lambda)\le2\kappa\). This contradicts the choice of \((M_n)\). Finally \(\varepsilon<2\) because \(C(A)\subset B_X\). \(\square\)

*Remark (reading of "bounded").* Above, "bounded" means \(\sup_n\|M_n\|_{L_\infty}<\infty\). If one reads it as \(\sup_nE\|M_n\|<\infty\), Lemma 1 remains true. Let \((M_n)\) be such a martingale that diverges with positive probability. Let \(\tau=\inf\{n:\|M_n\|>\lambda\}\), with \(\lambda\) so large that \(P(\tau<\infty)<P(M_n\text{ diverges})\) (maximal inequality). The stopped martingale \(N_n=M_{n\wedge\tau}\) equals \(M_n\) on \(\{\tau=\infty\}\), so it does not converge a.s. Moreover \(\|N_n\|\le h:=\lambda+\|M_\tau\|1_{\{\tau<\infty\}}\), and \(h\in L_1\) by Fatou's lemma and \(E\|N_n\|\le E\|M_n\|\). Put \(c=\int h\,dP\), \(dQ=(h/c)\,dP\), and \(Tf=c^{-1}\int fN_n\,dP\) for bounded \(\mathcal F_n\)-measurable \(f\). Then \(\|Tf\|\le\|f\|_{L_1(Q)}\), and the proof above works on \(L_1(Q)\): in the bad case \(Tf=\int fg\,dQ\) with \(g\) bounded, so \(N_n=E_P(gh|\mathcal F_n)\) would converge a.s. On the other hand, the \(W\)-valued martingale constructed in Section 9 is uniformly bounded and diverges everywhere. So the theorem holds for both readings.

From now on \((\Omega,\Sigma,P)\), \(T\), \(\Omega_0\), \(\varepsilon\) are fixed as in Lemma 1.

# 3. Small tuples (the only place where the CPCP is used)

**Lemma 2.** Let \(X\) have the CPCP. For every set \(A\) and \(\rho>0\) there are \(M\ge2\) and a \(\rho\)-small \(M\)-tuple of subsets of \(A\).

*Proof.* \(C(A)\) is nonempty, bounded and convex, so there is a weakly open \(U\) with \(U\cap C(A)\ne\emptyset\) and \(\operatorname{diam}(U\cap C(A))<\rho/2\). Let \(Tf_0\in U\) with \(f_0\in\mathcal P(A)\), and take \(\varphi_1,\dots,\varphi_m\in X^*\), \(\eta>0\) with \(\{x:|\varphi_j(x-Tf_0)|<\eta,\ j\le m\}\subset U\). Partition \(A\) into finitely many sets \(B_1,\dots,B_r\) with \(\operatorname{osc}_{B_l}T^*\varphi_j<\eta\) for all \(j,l\). Let \(\lambda_l=\int_{B_l}f_0\,dP\) and drop the \(l\) with \(\lambda_l=0\); so \(\sum\lambda_l=1\). If \(x_l\in C(B_l)\), then \(\sum\lambda_lx_l\in C(A)\) and
\[
\varphi_j\Big(\sum_l\lambda_lx_l-Tf_0\Big)=\sum_l\lambda_l\,\varphi_j\big(x_l-T(f_01_{B_l}/\lambda_l)\big)
\]
has modulus \(<\eta\) by (1). So \(\sum\lambda_lC(B_l)\subset U\cap C(A)\) has diameter \(<\rho/2\). Choose \(M\ge2\) and integers \(n_l\ge0\) with \(\sum n_l=M\) and \(\sum_l|\lambda_l-n_l/M|\le\rho/4\). Let \(\mathfrak B\) be the \(M\)-tuple in which \(B_l\) is repeated \(n_l\) times. By convexity \(\operatorname{Avg}(\mathfrak B)=\sum_{n_l>0}\frac{n_l}MC(B_l)\). For \(x_l,x'_l\in C(B_l)\) we have \(\|x_l-x_l'\|\le2\), so
\[
\Big\|\sum_l\frac{n_l}M(x_l-x'_l)\Big\|\le\Big\|\sum_l\lambda_l(x_l-x_l')\Big\|+2\sum_l\Big|\lambda_l-\frac{n_l}M\Big|\le\rho.\qquad\square
\]

# 4. Two cases

* **Case II.** There are a set \(A_0\subset\Omega_0\) and \(\delta\in(0,2)\) such that for every set \(B\subset A_0\) and every \(M\in\mathbb N\) there is a hereditarily \(\delta\)-large \(M\)-tuple of subsets of \(B\).
* **Case I.** Case II fails. That is: for every set \(A\subset\Omega_0\) and every \(\rho\in(0,2)\) there are a set \(B\subset A\) and \(M_0\in\mathbb N\) such that every \(M_0\)-tuple of subsets of \(B\) has a \(\rho\)-small tuple below it.

In Case I we say that such a \(B\) is *\((\rho,M_0)\)-good*. Every subset of a \((\rho,M_0)\)-good set is \((\rho,M_0)\)-good. Moreover,
\[
B\ (\rho,M_0)\text{-good},\ N\ge2M_0/\rho\ \Longrightarrow\ \text{every }N\text{-tuple of subsets of }B\text{ has a }2\rho\text{-small tuple below it.} \tag{3}
\]
Indeed, write \(N=qM_0+r\) with \(0\le r<M_0\), cut the tuple into \(q\) blocks of length \(M_0\) and a rest of length \(r\), and replace every block by a \(\rho\)-small tuple below it. The diameter of the new average is at most \(\frac1N(qM_0\rho+2r)\le\rho+2M_0/N\le2\rho\).

# 5. The \(\ell_1\)-lemma (used in Case II)

**Lemma 3.** Let \(\delta\in(0,2)\), let \(\mathfrak D=(D_1,\dots,D_m)\) be a hereditarily \(\delta\)-large tuple, let \(G_1,\dots,G_q\) be sets, \(y\in B_X\) and \(\eta>0\). Then there are \(I\subset\{1,\dots,m\}\) with \(|I|>\delta m/4\), sets \(D'_l\subset D_l\) \((l\in I)\) and \(G'_k\subset G_k\) \((k\le q)\), such that for every \(\sigma\in\{-1,1\}^I\) there is \(\theta_\sigma\in B_{X^*}\) with
\[
\sigma_l\,\theta_\sigma(x)\ge\delta/16\ \ (x\in C(D'_l),\ l\in I),\qquad |\theta_\sigma(x)|\le\eta\ \ (x\in C(G'_k),\ k\le q),\qquad|\theta_\sigma(y)|\le\eta .
\]

*Proof.* (i) *Choice of \(I\).* Let \(\mathfrak D'\le\mathfrak D\). As \(\mathfrak D'\) is not \(\delta\)-small, (2) gives \(\varphi\in B_{X^*}\) with \(\sum_l\operatorname{osc}_{D'_l}T^*\varphi>\delta m\). Every term is \(\le2\), so more than \(\delta m/4\) of the terms are \(\ge\delta/2\). (If \(J\) is the set of these terms, \(\delta m<2|J|+\frac\delta2m\).) Let \(\mathcal G(\mathfrak D')\) be the family of all \(I\subset\{1,\dots,m\}\) with \(|I|>\delta m/4\) for which one \(\varphi\in B_{X^*}\) satisfies \(\operatorname{osc}_{D'_l}T^*\varphi\ge\delta/2\) for all \(l\in I\). So \(\mathcal G(\mathfrak D')\ne\emptyset\), and \(\mathfrak D''\le\mathfrak D'\) implies \(\mathcal G(\mathfrak D'')\subset\mathcal G(\mathfrak D')\). Choose \(\mathfrak D'\le\mathfrak D\) for which the number of elements of \(\mathcal G(\mathfrak D')\) is minimal, and fix \(I\in\mathcal G(\mathfrak D')\). By minimality \(\mathcal G(\mathfrak D'')=\mathcal G(\mathfrak D')\ni I\) for every \(\mathfrak D''\le\mathfrak D'\). Hence:

(4) for all sets \(D''_l\subset D'_l\) \((l\in I)\) there is \(\varphi\in B_{X^*}\) with \(\operatorname{osc}_{D''_l}T^*\varphi\ge\delta/2\) for all \(l\in I\).

(ii) *Iteration.* We may assume \(\eta\le1\). We start with the sets \(D'_l\) \((l\in I)\) and \(G_k\) \((k\le q)\) and shrink them in steps \(j=1,2,\dots\). The current sets are again denoted by \(D_l,G_k\). Step \(j\):

* Take \(\varphi_j\in B_{X^*}\) from (4) for the current sets \(D_l\).
* For \(l\in I\) choose \(\alpha^j_l\in\frac\delta{16}\mathbb Z\) with \(\operatorname{ess\,inf}_{D_l}T^*\varphi_j+\frac\delta8\le\alpha^j_l\le\operatorname{ess\,sup}_{D_l}T^*\varphi_j-\frac\delta8\). This interval has length \(\ge\delta/4\), so \(\alpha_l^j\) exists.
* Shrink every \(G_k\) so that \(\beta^j_k\le T^*\varphi_j<\beta^j_k+\eta\) on \(G_k\) for some \(\beta^j_k\in\eta\mathbb Z\).
* Let \(\gamma^j=\lfloor\varphi_j(y)/\eta\rfloor\). The *colour* of step \(j\) is \(\big((\alpha^j_l)_{l\in I},(\beta^j_k)_{k\le q},\gamma^j\big)\). Since \(|T^*\varphi_j|\le1\) and \(|\varphi_j(y)|\le1\), only a finite number \(K\) of colours is possible, and \(K\) depends only on \(\delta,\eta,|I|,q\).
* Fix once and for all an enumeration \(\sigma^{(0)},\dots,\sigma^{(2^{|I|}-1)}\) of \(\{-1,1\}^I\). If the colour of step \(j\) occurred exactly \(\nu\) times before and \(\nu<2^{|I|}\), let \(\sigma=\sigma^{(\nu)}\) and replace \(D_l\) by \(D_l\cap\{\sigma_l(T^*\varphi_j-\alpha^j_l)>\delta/16\}\) for all \(l\in I\). By the choice of \(\alpha^j_l\) these sets have positive measure.

Stop as soon as some colour has occurred \(2^{|I|}\) times; this happens after at most \(K2^{|I|}\) steps. Let \(D'_l,G'_k\) be the final sets, and fix a colour \((\alpha,\beta,\gamma)\) that occurred \(2^{|I|}\) times. For every \(\sigma\in\{-1,1\}^I\) there is a step \(j\) with this colour in which \(\sigma\) was used; let \(\psi_\sigma=\varphi_j\) for this \(j\). Since the sets only shrink, for the final sets we have
\[
\sigma_l(\psi_\sigma(x)-\alpha_l)\ge\tfrac\delta{16}\ (x\in C(D'_l)),\qquad\psi_\sigma(x)\in[\beta_k,\beta_k+\eta]\ (x\in C(G'_k)),\qquad\psi_\sigma(y)\in[\gamma\eta,(\gamma+1)\eta].
\]
Put \(\theta_\sigma=\frac12(\psi_\sigma-\psi_{-\sigma})\in B_{X^*}\). For \(x\in C(D'_l)\) add the inequalities \(\sigma_l(\psi_\sigma(x)-\alpha_l)\ge\delta/16\) and \(-\sigma_l(\psi_{-\sigma}(x)-\alpha_l)\ge\delta/16\); this gives \(\sigma_l\theta_\sigma(x)\ge\delta/16\). The other two estimates (even with \(\eta/2\)) are clear. \(\square\)

# 6. The construction scheme

## 6.1 Trees, leaf sets, choices

Fix \(p\in\{1,2\}\) (\(p=1\) in Case I, \(p=2\) in Case II) and \(c_0\in(0,\frac1{16}]\) (\(c_0=\varepsilon^2/64\) in Case I, \(c_0=\delta/64\) in Case II).

The nodes are finite sequences \(s\) of positive integers, \(|s|\) is the length (level) of \(s\), the root is \(\emptyset\), and \(s^-\) is the predecessor of \(s\ne\emptyset\). Every node \(s\) will get a number \(M_s\ge2\) of children \((s,1),\dots,(s,M_s)\). The nodes are *processed* one after the other in an order \(s_0=\emptyset,s_1,s_2,\dots\) in which all nodes of level \(n\) come before all nodes of level \(n+1\).

*Time \(k\)* is the moment before \(s_k\) is processed. At time \(k\) the nodes \(s_0,\dots,s_{k-1}\) are processed. The *leaves* at time \(k\) are the unprocessed nodes that are present: the root if \(k=0\), and for \(k\ge1\) the children of processed nodes that are not processed themselves.

Every node \(s\) that is present carries sets \(B^1_s,\dots,B^p_s\), and we put
\[
\hat C(s)=\Big\{\frac1p\sum_{i=1}^px^i:\ x^i\in C(B^i_s)\Big\},\ \text{ a convex subset of }B_X.
\]
A processed node has final sets \(B_s^i\) and a fixed point \(z_s\in\hat C(s)\). A leaf \(s\) has no point yet, and its sets \(B^i_s\) may still be replaced by smaller sets. At any time, a *choice* means a choice of points \(z_s\in\hat C(s)\) for all leaves \(s\) of that time. Given a choice, all present nodes have points, and we put for present nodes
\[
d_s=z_s-z_{s^-}\ (s\ne\emptyset),\qquad E_j=\operatorname{span}\{d_{(s_j,l)}:l\le M_{s_j}\}\ (j<k),\qquad Y_k=E_0+\dots+E_{k-1},\ Y_0=\{0\}.
\]
So \(\|d_s\|\le2\), and \(E_j\), \(Y_k\) depend on the choice.

Constants: \(\varepsilon_k=2^{-k-4}\), \(\eta_k=c_0\varepsilon_k\), \(\beta_0=1\), \(\beta_{k+1}^{-1}=2\beta_k^{-1}+3c_0^{-1}\).

At time \(k\) we shall have a finite set \(F_k\subset B_{X^*}\) (\(F_0=\emptyset\)) with the following three properties.

* **[I]\(_k\)** For every choice and all scalars \(a_s\): \(\big\|\sum a_sd_s\big\|\ge\beta_k\sum|a_s|\) (sums over all present \(s\ne\emptyset\)).
* **[N]\(_k\)** For every choice and every \(v\in Y_k\): \(\|v\|\le(1+\varepsilon_k)\max_{\varphi\in F_k}|\varphi(v)|\) (the maximum over the empty set is \(0\)).
* **[O]\(_k\)** \(\operatorname{osc}_{B^i_s}T^*\varphi\le\eta_k\) for all \(\varphi\in F_k\), all leaves \(s\) and all \(i\le p\).

For \(k=0\) they are trivial. If they hold, they remain true when the sets of the leaves are replaced by smaller sets, because then there are fewer choices and the oscillations do not increase.

*Processing \(s_k\)* consists of three actions, in this order.

* **(P1)** Fix a point \(z_{s_k}\in\hat C(s_k)\). The sets \(B^i_{s_k}\) are now final.
* **(P2)** Choose \(M_{s_k}\ge2\) and sets \(B^i_{(s_k,l)}\subset B^i_{s_k}\) \((i\le p,\ l\le M_{s_k})\) such that
\[
\textbf{[R]}\qquad\Big\|\sum_la_l(z_l-z_{s_k})\Big\|\ge c_0\sum_l|a_l|\quad\text{for ALL }z_l\in\hat C(s_k,l)\ (l\le M_{s_k})\text{ and all scalars }a_l.
\]
* **(P3)** Shrink the sets of all leaves of time \(k+1\) and choose \(F_{k+1}\) so that [N]\(_{k+1}\) and [O]\(_{k+1}\) hold.

How (P2) is done is explained in Sections 7 and 8. [R] also survives when the sets of the children are shrunk later. At any time we may, in addition, shrink the sets of leaves for other purposes.

## 6.2 Norming functionals before points

**Lemma 4.** At some time let the processed nodes with their points and the leaves with their sets be given, and let \(\eta>0\). Then the sets of the leaves can be replaced by smaller sets, and there is a finite \(F\subset B_{X^*}\), such that for EVERY choice (from the smaller sets) and all scalars with \(\sum|a_s|=1\) (\(s\ne\emptyset\) present)
\[
\Big\|\sum_sa_sd_s\Big\|\le\max_{\varphi\in F}\varphi\Big(\sum_sa_sd_s\Big)+\eta .
\]

*Proof.* Let \(a^1,\dots,a^q\) be an \(\eta/8\)-net of \(\{a:\sum|a_s|=1\}\) in the \(\ell_1\)-norm. We treat \(a=a^1,\dots,a^q\) one after the other. For a fixed \(a\) and a choice \(z\) let \(v(a;z)=\sum_sa_sd_s\). A leaf \(s\) has no children, so its point occurs only in \(d_s\), and
\[
v(a;z)=u_a+\sum_{s\text{ leaf}}a_s\,\frac1p\sum_{i\le p}x^i_s,\qquad z_s=\frac1p\sum_{i\le p}x_s^i,\ x_s^i\in C(B_s^i),
\]
where \(u_a\) depends only on \(a\) and on the points of processed nodes. (If the only present node is the root, there is nothing to prove.) Let \(N=\sup_z\|v(a;z)\|\) over all choices from the current sets. Take a choice \(z^0\) (with components \(x^{i,0}_s\)) and \(\varphi_a\in B_{X^*}\) with \(\varphi_a(v(a;z^0))>N-\eta/8\). For every leaf \(s\) with \(a_s\ne0\) and every \(i\), let \(\sigma=\operatorname{sgn}a_s\) and replace \(B^i_s\) by
\[
B^i_s\cap\{\sigma T^*\varphi_a>\operatorname{ess\,sup}_{B^i_s}(\sigma T^*\varphi_a)-\eta/8\},
\]
a set of positive measure. If \(x\in C(\text{new }B^i_s)\), then \(a_s\varphi_a(x)\ge|a_s|\operatorname{ess\,sup}_{\text{old }B_s^i}(\sigma T^*\varphi_a)-|a_s|\eta/8\ge a_s\varphi_a(x^{i,0}_s)-|a_s|\eta/8\). Hence for every choice \(z\) from the new sets
\[
\varphi_a(v(a;z))\ge\varphi_a(v(a;z^0))-\eta/8\ge N-\eta/4\ge\|v(a;z)\|-\eta/4 .
\]
This remains true after all later shrinkings. After \(q\) rounds let \(F=\{\varphi_{a^1},\dots,\varphi_{a^q}\}\). If \(\sum|a_s|=1\), take \(a^r\) with \(\sum|a_s-a^r_s|\le\eta/8\). As \(\|d_s\|\le2\), we have \(\|v(a;z)-v(a^r;z)\|\le\eta/4\), so \(\|v(a;z)\|\le\|v(a^r;z)\|+\frac\eta4\le\varphi_{a^r}(v(a^r;z))+\frac\eta2\le\varphi_{a^r}(v(a;z))+\frac{3\eta}4\). \(\square\)

## 6.3 One step of the scheme

**Lemma 5.** Suppose that [I]\(_k\), [N]\(_k\), [O]\(_k\) hold at time \(k\) and that (P1) and (P2) have been carried out for \(s_k\). Then, for every choice at the new leaves:

(a) \(\|v\|\le(1+5\varepsilon_k)\|v+w\|\) for all \(v\in Y_k\), \(w\in E_k\);

(b) [I]\(_{k+1}\) holds;

(c) (P3) can be carried out.

*Proof.* Fix a choice at the leaves of time \(k+1\). Together with the point \(z_{s_k}\in\hat C(s_k)\) it contains a choice at the leaves of time \(k\). So the inequalities in [I]\(_k\) and [N]\(_k\) are available for \(v\in Y_k\).

(a) Let \(w=\sum_la_l(z_{(s_k,l)}-z_{s_k})\in E_k\) and \(\varphi\in F_k\). Both \(z_{(s_k,l)}\) and \(z_{s_k}\) belong to \(\hat C(s_k)=\frac1p\sum_iC(B^i_{s_k})\) and \(s_k\) was a leaf at time \(k\). So (1) and [O]\(_k\) give \(|\varphi(z_{(s_k,l)}-z_{s_k})|\le\eta_k\). With [R] we get
\[
|\varphi(w)|\le\eta_k\sum|a_l|\le\frac{\eta_k}{c_0}\|w\|=\varepsilon_k\|w\| .
\]
By [N]\(_k\), \(\|v\|\le(1+\varepsilon_k)(\|v+w\|+\varepsilon_k\|w\|)\le(1+\varepsilon_k)\big((1+\varepsilon_k)\|v+w\|+\varepsilon_k\|v\|\big)\). Hence
\[
\|v\|\le\frac{(1+\varepsilon_k)^2}{1-\varepsilon_k-\varepsilon_k^2}\|v+w\|\le(1+5\varepsilon_k)\|v+w\| .
\]
The last inequality is equivalent to \(7\varepsilon_k+5\varepsilon_k^2\le2\), which is true since \(\varepsilon_k\le1/16\).

(b) Let \(v=\sum a_sd_s\in Y_k\) (sum over the \(s\ne\emptyset\) present at time \(k\)) and \(w=\sum_lb_ld_{(s_k,l)}\in E_k\). By (a), \(\|v\|\le2\|v+w\|\) and \(\|w\|\le3\|v+w\|\). By [I]\(_k\) and [R], \(\sum|a_s|+\sum|b_l|\le(2\beta_k^{-1}+3c_0^{-1})\|v+w\|=\beta_{k+1}^{-1}\|v+w\|\).

(c) Apply Lemma 4 at time \(k+1\) with \(\eta=\frac12\beta_{k+1}\varepsilon_{k+1}\); this number is known at this moment. Let \(F_{k+1}\) be the resulting finite set. By [I]\(_{k+1}\) and homogeneity, every \(v\in Y_{k+1}\) satisfies \(\|v\|\le\max_{\varphi\in F_{k+1}}\varphi(v)+\frac12\varepsilon_{k+1}\|v\|\), and \((1-\frac12\varepsilon_{k+1})^{-1}\le1+\varepsilon_{k+1}\). This is [N]\(_{k+1}\). Finally shrink the finitely many leaf sets so that the finitely many functions \(T^*\varphi\), \(\varphi\in F_{k+1}\), have oscillation \(\le\eta_{k+1}\) on each of them. This is [O]\(_{k+1}\), and [N]\(_{k+1}\) is not destroyed. \(\square\)

## 6.4 The result of the scheme

**Proposition 6.** Suppose that all nodes \(s_0,s_1,\dots\) have been processed. Let \(z_s\) and \(B^i_s\) be the final points and sets, \(d_s=z_s-z_{s^-}\) for \(s\neq\emptyset\), and \(W=\overline{\operatorname{span}}\{d_s:s\ne\emptyset\}\). Then \((d_s)_{s\ne\emptyset}\), enumerated block after block (first the children of \(s_0\), then the children of \(s_1\), and so on), is a Schauder basis of \(W\) with basis constant at most \(2+8/c_0\).

*Proof.* Lemma 5(a) applies to the final points. Since \(\prod_k(1+5\varepsilon_k)\le\exp\big(5\sum_k2^{-k-4}\big)=e^{5/8}<2\), we get \(\|v\|\le2\|v+w\|\) for \(v\in Y_k\) and \(w\in E_k+E_{k+1}+\dots+E_{m}\) (any \(m\)). Let \(x=\sum_sa_sd_s\) be a finite sum, let \(x_k\) be its part in \(E_k\), and consider a partial sum \(S\) of \(x\) in the given enumeration that ends inside the block \(k\). Then \(S=x_0+\dots+x_{k-1}+S'\), where \(S'\) is a partial sum of \(x_k\). We have \(\|x_0+\dots+x_{k-1}\|\le2\|x\|\) and \(\|x_k\|\le4\|x\|\). If \(b\) is the coefficient vector of \(x_k\), then \(\|S'\|\le2\sum|b_l|\le\frac2{c_0}\|x_k\|\le\frac8{c_0}\|x\|\) by [R]. So \(\|S\|\le(2+8/c_0)\|x\|\). Moreover \(\|d_s\|\ge c_0>0\) by [R]. This is the well-known criterion for a basic sequence. \(\square\)

## 6.5 What remains to be done

For nodes \(t,s\) such that \(s\) extends \(t\) (written \(s\ge t\)) let \(P(s|t)=\prod_{t\le u<s}M_u^{-1}\). So \(\sum_{|s|=n,s\ge t}P(s|t)=1\) for \(n\ge|t|\). With the final sets put
\[
A_n(t)=\sum_{|s|=n,\ s\ge t}P(s|t)\,\hat C(s).
\]
In Sections 7 and 8 we show, in Case I and in Case II respectively, how to do (P2) with a constant \(c_0>0\) that does not depend on \(k\), and how to reach at the same time

* **[S]** for every node \(t\) and every \(\kappa>0\) there is \(n\ge|t|\) with \(\operatorname{diam}A_n(t)\le\kappa\).

Section 9 shows that then \(W\) fails the RNP.

# 7. Case I: \(p=1\), binary tree, \(c_0=\varepsilon^2/64\)

We write \(B_s\) for \(B^1_s\); so \(\hat C(s)=C(B_s)\). Start with \(B_\emptyset=\Omega_0\).

**(P2) in Case I.** Let \(s=s_k\), \(B=B_s\subset\Omega_0\), and let \(z=z_s\in C(B)\) be fixed. By Lemma 1 and (2) (for \(M=1\)) there is \(\varphi_1\in B_{X^*}\) with \(\operatorname{osc}_BT^*\varphi_1>\varepsilon\). Replacing \(\varphi_1\) by \(-\varphi_1\) if necessary, we have \(\operatorname{ess\,sup}_BT^*\varphi_1>\varphi_1(z)+\varepsilon/2\). Let \(B''\subset B\cap\{T^*\varphi_1>\varphi_1(z)+\varepsilon/2\}\) be a set with \(\operatorname{osc}_{B''}T^*\varphi_1\le\varepsilon^2/64\). Again by Lemma 1 there is \(\varphi_2\in B_{X^*}\) with \(\operatorname{osc}_{B''}T^*\varphi_2>\varepsilon\). The two children (\(M_s=2\)) get the sets
\[
B_{(s,1)}=B''\cap\{T^*\varphi_2>\operatorname{ess\,sup}_{B''}T^*\varphi_2-\varepsilon/4\},\qquad B_{(s,2)}=B''\cap\{T^*\varphi_2<\operatorname{ess\,inf}_{B''}T^*\varphi_2+\varepsilon/4\}.
\]
For ALL \(z_1\in C(B_{(s,1)})\), \(z_2\in C(B_{(s,2)})\) we have
\[
\varphi_1(z_i-z)\ge\tfrac\varepsilon2,\qquad|\varphi_1(z_1-z_2)|\le\tfrac{\varepsilon^2}{64},\qquad\varphi_2(z_1-z_2)\ge\tfrac\varepsilon2 .
\]
*Proof of [R].* Let \(v=a_1(z_1-z)+a_2(z_2-z)\) and \(A=|a_1|+|a_2|\).

* If \(a_1a_2\ge0\), then \(\|v\|\ge|\varphi_1(v)|\ge\frac\varepsilon2A\ge\frac{\varepsilon^2}{64}A\).
* If \(a_1a_2<0\), let \(b=a_1+a_2\). Then \(v=b(z_1-z)-a_2(z_1-z_2)\).
  * If \(|b|\le\varepsilon A/16\), then \(|a_2|\ge\frac12(A-|b|)\ge\frac7{16}A\) (as \(\varepsilon<2\)), so \(\|v\|\ge|\varphi_2(v)|\ge\frac7{16}A\cdot\frac\varepsilon2-2\cdot\frac{\varepsilon A}{16}=\frac{3\varepsilon}{32}A\ge\frac{\varepsilon^2}{64}A\).
  * If \(|b|>\varepsilon A/16\), then \(\|v\|\ge|\varphi_1(v)|\ge\frac{\varepsilon A}{16}\cdot\frac\varepsilon2-A\cdot\frac{\varepsilon^2}{64}=\frac{\varepsilon^2}{64}A\). \(\square\)

**How to reach [S].** The work is divided into stages \(j=1,2,\dots\). Let \(\rho_j=2^{-j}\) and \(n_0=0\). Stage \(j\) starts when all nodes of level \(<n_{j-1}\) are processed. So the leaves are exactly the nodes of level \(n_{j-1}\), and none of them has a point yet.

* *Beginning of stage \(j\).* By the definition of Case I we can replace the set \(B_t\) of every leaf \(t\) (\(|t|=n_{j-1}\)) by a smaller set that is \((\rho_j,M_0(t))\)-good for some \(M_0(t)\in\mathbb N\). Then choose \(k_j\in\mathbb N\) with \(2^{k_j}\ge2M_0(t)/\rho_j\) for all these finitely many \(t\), and put \(n_j=n_{j-1}+k_j\).
* *During stage \(j\)* process all nodes of the levels \(n_{j-1},\dots,n_j-1\) in the given order, by (P1), (P2) (as above) and (P3).
* *End of stage \(j\).* Now the leaves are the nodes of level \(n_j\), and they have no points yet. For every \(t\) with \(|t|=n_{j-1}\) the sets \(B_s\), \(|s|=n_j\), \(s\ge t\), form a \(2^{k_j}\)-tuple of subsets of \(B_t\), and \(B_t\) is \((\rho_j,M_0(t))\)-good. By (3) we can replace the sets \(B_s\) of this tuple by smaller ones so that the tuple becomes \(2\rho_j\)-small. We do this for all \(t\) of level \(n_{j-1}\); different \(t\) concern different leaves.

After this \(\operatorname{diam}A_{n_j}(t)\le2\rho_j\) for \(|t|=n_{j-1}\), and this remains true for the final sets, because the sets only shrink. For \(|t|<n_{j-1}\) the set \(A_{n_j}(t)\) is the average \(\sum_{|u|=n_{j-1},u\ge t}P(u|t)A_{n_j}(u)\), so again \(\operatorname{diam}A_{n_j}(t)\le2\rho_j\). This proves [S]. (The CPCP has not been used in Case I.)

# 8. Case II: \(p=2\), two alternating components, \(c_0=\delta/64\)

Let \(A_0,\delta\) be as in the definition of Case II. Start with \(B^1_\emptyset=B^2_\emptyset=A_0\). For a level \(n\) the *active* component is \(i(n)=1\) if \(n\) is even and \(i(n)=2\) if \(n\) is odd. The other component is \(i'(n)=3-i(n)\).

**(P2) in Case II.** Let \(s=s_k\), \(|s|=n\), \(i=i(n)\), \(i'=i'(n)\), and let \(z_s\in\hat C(s)=\frac12C(B^1_s)+\frac12C(B^2_s)\) be fixed. Make the following choices in this order.

1. By Lemma 2 choose \(M\ge2\) and a \(2^{-n}\)-small \(M\)-tuple \((G_1,\dots,G_M)\) of subsets of \(B^i_s\). (Here the CPCP is used.)
2. Choose \(m\in\mathbb N\) with \(m\ge4M/\delta\), and by the definition of Case II a hereditarily \(\delta\)-large \(m\)-tuple \((D_1,\dots,D_m)\) of subsets of \(B^{i'}_s\).
3. Apply Lemma 3 to \((D_1,\dots,D_m)\), \((G_1,\dots,G_M)\), \(y=z_s\) and \(\eta=\delta/128\). We get \(I\) with \(|I|>\delta m/4\ge M\), sets \(D'_l\) \((l\in I)\), \(G'_l\) \((l\le M)\) and functionals \(\theta_\sigma\).
4. Keep only \(M\) elements of \(I\) and renumber them as \(1,\dots,M\). For a sign vector \(\sigma\in\{-1,1\}^M\) let \(\theta_\sigma\) be the functional of any extension of \(\sigma\) to \(I\).
5. Put \(M_s=M\) and \(B^i_{(s,l)}=G'_l\), \(B^{i'}_{(s,l)}=D'_l\) for \(l=1,\dots,M\).

*Proof of [R].* Let \(z_l=\frac12x_l+\frac12x'_l\) with arbitrary \(x_l\in C(G'_l)\), \(x'_l\in C(D'_l)\), let \(a_1,\dots,a_M\) be scalars, and \(\sigma_l=1\) if \(a_l\ge0\), \(\sigma_l=-1\) if \(a_l<0\). Then
\[
\sigma_l\theta_\sigma(z_l-z_s)\ge\frac12\cdot\frac\delta{16}-\frac12\cdot\frac\delta{128}-\frac\delta{128}=\frac{5\delta}{256}\ge\frac\delta{64},
\]
so \(\big\|\sum a_l(z_l-z_s)\big\|\ge\theta_\sigma\big(\sum a_l(z_l-z_s)\big)=\sum|a_l|\,\sigma_l\theta_\sigma(z_l-z_s)\ge\frac\delta{64}\sum|a_l|\). \(\square\)

**Proof of [S].** All sets below are the final ones; the tuples from step 1 stay small when their members shrink. Let \(|t|=n\), \(i=i(n)\), \(i'=i'(n)=i(n+1)\).

* *Component \(i\).* For \(|s|=n+2\), \(s\ge(t,l)\), we have \(B^i_s\subset B^i_{(t,l)}\). By convexity \(\sum_{|s|=n+2,s\ge t}P(s|t)C(B^i_s)\subset\frac1{M_t}\sum_lC(B^i_{(t,l)})\), and this set has diameter \(\le2^{-n}\), since component \(i\) is active at \(t\).
* *Component \(i'\).* It is active at every child \((t,l)\), whose level is \(n+1\). So the average \(\sum_{|s|=n+2,s\ge(t,l)}P(s|(t,l))C(B^{i'}_s)\) of the sets of the children of \((t,l)\) has diameter \(\le2^{-n-1}\). Hence the average over \(l\), that is \(\sum_{|s|=n+2,s\ge t}P(s|t)C(B^{i'}_s)\), also has diameter \(\le2^{-n-1}\).

Therefore \(\operatorname{diam}A_{n+2}(t)\le\frac12(2^{-n}+2^{-n-1})\le2^{-n}\) for \(|t|=n\). If \(|t|\le n\), then \(A_{n+2}(t)=\sum_{|u|=n,u\ge t}P(u|t)A_{n+2}(u)\) has diameter \(\le2^{-n}\) too. As \(n\ge|t|\) is arbitrary, [S] follows.

# 9. \(W\) fails the RNP

Let the scheme be carried out as in Section 7 or Section 8. By Proposition 6, \(W\) is a closed infinite-dimensional subspace of \(X\) with the Schauder basis \((d_s)_{s\ne\emptyset}\).

*The limits \(y_t\).* For a node \(t\) and \(m\ge|t|\) let \(a_m(t)=\sum_{|s|=m,s\ge t}P(s|t)z_s\). If \(u\ge s\), then \(z_u\in\hat C(u)\subset\hat C(s)\), and \(\hat C(s)\) is convex; so \(a_m(s)\in\hat C(s)\) for \(m\ge|s|\). Hence for \(m\ge n\ge|t|\)
\[
a_m(t)=\sum_{|s|=n,s\ge t}P(s|t)a_m(s)\in A_n(t).
\]
By [S], \((a_m(t))_m\) is a Cauchy sequence. Let \(y_t=\lim_ma_m(t)\). Then:

* \(y_t\in\overline{\hat C(t)}\), in particular \(\|y_t\|\le1\);
* \(y_t=\frac1{M_t}\sum_{l\le M_t}y_{(t,l)}\), because \(a_m(t)=\frac1{M_t}\sum_la_m((t,l))\) for \(m>|t|\);
* \(y_t-z_\emptyset\in W\), because \(z_s-z_\emptyset=\sum_{\emptyset\ne u\le s}d_u\in W\) for every \(s\);
* \(\|y_{(t,l)}-y_t\|\ge c_0\) for all \(t\) and \(l\le M_t\). Indeed, by continuity [R] holds for all \(z_{l'}\in\overline{\hat C(t,l')}\), so we may take \(z_{l'}=y_{(t,l')}\). With \(M=M_t\) and \(a_{l'}=1_{\{l'=l\}}-\frac1M\) we have \(\sum_{l'}a_{l'}=0\), hence \(\sum_{l'}a_{l'}(y_{(t,l')}-z_t)=y_{(t,l)}-y_t\), and \(\sum|a_{l'}|=2(1-\frac1M)\ge1\) as \(M\ge2\).

*The martingale.* Let \(\Delta\) be the set of infinite branches \(\xi\) of the tree, with the \(\sigma\)-algebra generated by the cylinder sets and the probability measure \(\mu\) for which the next node is always chosen uniformly among the children: \(\mu\{\xi:\xi|_n=s\}=P(s|\emptyset)\) for \(|s|=n\). Let \(\mathcal A_n\) be the finite algebra generated by \(\xi|_n\), and
\[
Y_n(\xi)=y_{\xi|_n}-z_\emptyset .
\]
By the properties above \((Y_n,\mathcal A_n)\) is a \(W\)-valued martingale with \(\|Y_n\|\le2\), and \(\|Y_{n+1}(\xi)-Y_n(\xi)\|\ge c_0\) for all \(n\) and ALL \(\xi\in\Delta\). So it converges at no point, and \(W\) fails the RNP. The statement is proved. \(\blacksquare\)

# 10. Order of the choices, constants, use of the hypotheses

1. \(T,\Omega_0,\varepsilon\) (Lemma 1; uses only that \(X\) fails the RNP). Then the alternative of Section 4; in Case II also \(A_0,\delta\). This fixes \(p\) and \(c_0\) (\(\varepsilon^2/64\) or \(\delta/64\)) once and for all. The numbers \(\varepsilon_k=2^{-k-4}\), \(\eta_k=c_0\varepsilon_k\), \(\beta_k\) depend only on \(c_0\) and \(k\), and not on the numbers of children.
2. At time \(k\): \(F_k\) and the sets of all leaves are given. Then: the point \(z_{s_k}\); the number \(M_{s_k}\) and the sets of the children (in Case II first the small tuple and its length \(M\), afterwards the length \(m\ge4M/\delta\) of the large tuple, afterwards \(I\), the subsets, and \(M\) indices of \(I\)); then \(F_{k+1}\) and smaller leaf sets, valid for all later choices of points; then still smaller leaf sets with \(\operatorname{osc}\le\eta_{k+1}\).
3. In Case I, in addition: at the beginning of stage \(j\) good sets, then \(k_j\); at the end of stage \(j\) one more shrinking of the leaf sets.
4. No point \(z_s\) is chosen before \(s\) is processed. All properties of leaf sets that are used are inherited by smaller leaf sets.
5. The CPCP is used only in Lemma 2, and Lemma 2 only in Case II. The basis constant of \(W\) is at most \(2+8/c_0\).
6. Bourgain's theorem on finite-dimensional decompositions is not used; the FDD is built directly.

# 11. Remarks (not part of the proof)

* Case II implies that \(X\) contains the spaces \(\ell_1^n\) uniformly (Lemma 3 without the sets \(G_k\) and without \(y\)), and Case I does not use the CPCP. So the proof also shows: every \(X\) that fails the RNP and does not contain the \(\ell_1^n\) uniformly has a subspace \(W\) as in the statement.
* In Case II the CPCP is really needed for this proof. For \(Tf=(\int fr_n)_n\in c_0\), \(r_n\) the Rademacher functions, \(r_n\) takes both values \(\pm1\) on any given set for all large \(n\), so by (2) \(\operatorname{diam}\operatorname{Avg}(\mathfrak B)=2\) for EVERY tuple \(\mathfrak B\), and Lemma 2 fails.
* A false start, recorded only as a warning: I first wanted to get the basis from an arbitrary FDD by adding summands \(\ell_1^N\) to the blocks ("\(E\oplus\ell_1^N\) has a basis with an absolute constant if \(N\) is large"). I cannot prove this claim, and I believe that it is false for random-type spaces \(E\) (heuristic only). It is not used anywhere above.
