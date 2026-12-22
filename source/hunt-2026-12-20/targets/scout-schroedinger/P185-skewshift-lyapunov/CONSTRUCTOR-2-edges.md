# P185 (and P192): the Lyapunov exponent of the skew-shift operator is positive near the edges of the spectrum, for almost every frequency and arbitrarily small couplings

Constructor file, 22 December 2026. AI-generated (Grok Bot using Grok Build), not refereed, no human has checked it. One hostile audit by another AI agent (`AUDIT-2-edges.md`: valid with minor fixes). Not independently reconstructed.

Sources used in the proof: [SG] = `papers/p192-skew-shift-spectral-gaps.tex` (this project, unrefereed, AI-generated, audited): Section 3 (decomposition of the potential), Lemma 9 and Lemma 10 with formulas from their proofs. [N] = `papers/p192-many-gaps-skew-shift.tex` (this project, unrefereed, AI-generated, one hostile audit by another AI agent) is used only for Corollary B(e). Everything else is proved here or is a textbook fact. No computer is used in the proof.

## 1. Statements

For real \(\alpha,\lambda,x,y\) let
\[
(H\psi)(n)=\psi(n+1)+\psi(n-1)+\lambda\cos\bigl(2\pi(y+nx+\tfrac{n(n-1)}2\alpha)\bigr)\psi(n)\quad\text{on }\ell^2(\mathbb Z),
\]
let \(M_n^E(x,y)\in SL(2,\mathbb R)\) be the transfer matrices, \(M_n^E(\psi(1),\psi(0))^T=(\psi(n+1),\psi(n))^T\) for \(H\psi=E\psi\), and
\[
L_{\alpha,\lambda}(E)=\lim_{n\to\infty}\frac1n\int_0^1\!\!\int_0^1\log\|M_n^E(x,y)\|\,dx\,dy .
\]

**Theorem A.** Let \(\mu_1>0\), \(0<k_0<k_1\) and \(\delta>0\). There is an \(\eta_0>0\) that depends only on \(\mu_1,k_0,k_1,\delta\), with the following property. Let \(\frac pq\) be a reduced fraction, let \(\alpha\) be a real number with \(0<q^2|\alpha-\frac pq|\le\eta_0\), and put \(\varepsilon=|\alpha-\frac pq|\). Let \(\lambda=\pi\mu\sqrt q\,\varepsilon\) with \(0\le\mu\le\mu_1\), and let \(E\) be a real number with \(|E|=2+\pi\varepsilon k^2\), \(k_0\le k\le k_1\). Then
\[
(k-\delta)\sqrt{\pi\varepsilon}\ \le\ L_{\alpha,\lambda}(E)\ \le\ (k+\delta)\sqrt{\pi\varepsilon}.
\]

For \(\lambda=0\) the exponent is \(\operatorname{arcosh}\frac{|E|}2=k\sqrt{\pi\varepsilon}\,(1+O(\varepsilon))\). So near \(\pm2\), outside of \([-2,2]\) and at the distance of order \(\varepsilon\), the exponent is asymptotically that of the free operator. There is no exceptional set of energies. The point is that a non-empty part of the spectrum lies in this region:

**Corollary B.** For irrational \(\alpha\) let \(\Lambda^+(\alpha)\) be the set of all \(\lambda>0\) for which there is an \(\omega>0\) such that

(i) the spectrum of \(H\) meets \((-\infty,-2-\omega)\) and \((2+\omega,\infty)\), and
(ii) \(L_{\alpha,\lambda}(E)>0\) for all real \(E\) with \(|E|\ge2+\omega\).

(a) If the partial quotients of \(\alpha\) are unbounded, then \(\Lambda^+(\alpha)\) contains a sequence of intervals that converges to \(0\). This holds for almost every \(\alpha\).
(b) There is an absolute constant \(c>0\) such that \(\liminf_{t\to0}\frac1{\log(1/t)}\int_{\Lambda^+(\alpha)\cap(t,1)}\frac{d\lambda}\lambda\ge c\) for almost every \(\alpha\).
(c) There are absolute constants \(c',\lambda_0>0\) such that for every \(\lambda\in(0,\lambda_0]\) the set of all irrational \(\alpha\in(0,1)\) with \(\lambda\in\Lambda^+(\alpha)\) has measure at least \(c'\).
(d) If \(\lambda\in\Lambda^+(\alpha)\) with the number \(\omega\), then for almost every \((x,y)\) the operator \(H\) has no absolutely continuous spectrum outside of \([-2-\omega,2+\omega]\).
(e) (with [N, Theorem 1]) For almost every \(\alpha\) and every \(N\) there are arbitrarily small \(\lambda>0\) and numbers \(E_N<-2\) such that at least \(N\) gaps of the spectrum of \(H\) lie in \((-\infty,E_N)\), and \(L_{\alpha,\lambda}(E)>0\) for all real \(E\le E_N\), in particular on the at least \(N\) non-empty parts of the spectrum that these gaps separate.

The analogue of Corollary B is false for the almost Mathieu operator with irrational frequency and \(0<\lambda<2\) (in the normalization of \(H\)): its exponent is zero on the whole spectrum ([HLS, Introduction]). So the quadratic term is essential. In the proof it enters through the model operators \(-\frac{d^2}{ds^2}+\mu\cos(s^2+\varphi)\): their negative eigenvalues move with \(\varphi\) (Lemma 2).

## 2. Idea of the proof

Replace \(y\) by \(y+\frac{i\tau}{2\pi}\). Let \(L(E,\tau)\) be the exponent of the complexified cocycle. It is a convex function of \(\tau\). Write \(E=-2-\pi\varepsilon k^2\). We show, for small \(\eta=q^2\varepsilon\),

- \(L(E,\tau)\le(k+\delta)\sqrt{\pi\varepsilon}\) for all \(\tau\in[0,1]\) (Section 4; elementary, by summation by parts), and
- \(L(E,\tau_0)\ge(k-\delta)\sqrt{\pi\varepsilon}\) for some \(\tau_0\in(0,\frac12]\) (Sections 5 to 7).

By convexity on \([0,1]\) the lower bound carries over to \(\tau=0\). For the second point we choose \(\tau_0\) such that \(-k^2\) is not an eigenvalue of the non-selfadjoint operator \(-\frac{d^2}{ds^2}+\mu\cos(s^2+\varphi+i\tau_0)\) for any real \(\varphi\). This is possible because the set of all complex phases for which \(-k^2\) is an eigenvalue is discrete (Lemma 2). For this \(\tau_0\) the complexified lattice operator is invertible at \(E\), for all \((x,y)\), even after conjugation with \(e^{(k-\delta)\sqrt{\pi\varepsilon}\,n}\). So its Green's function decays with the rate \((k-\delta)\sqrt{\pi\varepsilon}\).

## 3. Notation and preparations

**Reductions.** The exponent does not change if \((\alpha,x,y)\) is replaced by \((-\alpha,-x,-y)\), and it is even in \(E\): conjugation with \((-1)^n\) and \(y\mapsto y+\frac12\) map \(H\) to \(-H\). So let
\[
\alpha=\tfrac pq+\varepsilon,\quad \varepsilon>0,\quad \eta=q^2\varepsilon\le\eta_0\le\tfrac1{16},\quad \lambda=\pi\mu\sqrt q\,\varepsilon,\quad 0\le\mu\le\mu_1,\quad E=-2-\pi\varepsilon k^2,\quad k_0\le k\le k_1 .
\]
Then \(q\sqrt\varepsilon=\sqrt\eta\le\frac14\), \(\varepsilon\le\eta\), and \(\ell:=\frac1{q\varepsilon}=\frac q\eta\ge16q\). \(C\) and \(c\) are positive constants that depend only on \(\mu_1,k_0,k_1,\delta\) (and later on the finitely many numbers \(\tau_0\), which depend only on these). They never depend on \(p,q,\varepsilon,\mu,k,x,y\) or \(K\). We write \(e(t)=e^{2\pi it}\), \((D\varphi)(n)=\varphi(n+1)-\varphi(n)\), \(L=D^*D\).

With \(\psi(n)=(-1)^n\varphi(n)\) the equation \(H\psi=E\psi\) becomes \((L+V+\pi\varepsilon k^2)\varphi=0\), where \(V(n)=\lambda\cos(2\pi\theta_n)\), \(\theta_n=y+nx+\frac{n(n-1)}2\alpha\).

**Complex phase.** For \(\tau\in\mathbb R\) let \(V_\tau(n)=\lambda\cos(2\pi\theta_n+i\tau)\). This is \(V\) with \(y+\frac{i\tau}{2\pi}\) in place of \(y\). Let \(M_n=M_n(x,y;\tau)\in SL(2,\mathbb C)\) be the transfer matrices of
\[
(L+V_\tau+\pi\varepsilon k^2)\varphi=0,\qquad\bigl(\varphi(n+1),\varphi(n)\bigr)^T=M_n\bigl(\varphi(1),\varphi(0)\bigr)^T .\tag{3.1}
\]
The map \((x,y)\mapsto(x+\alpha,y+x)\) preserves \(dx\,dy\), and it acts on \((x,y+\frac{i\tau}{2\pi})\) without changing the imaginary part. So by subadditivity \(\mathcal L(\tau)=\lim_n\frac1n\iint\log\|M_n(x,y;\tau)\|dxdy\) exists for every \(\tau\), and \(\mathcal L(0)=L_{\alpha,\lambda}(E)\). (Conjugation with \((-1)^n\) does not change norms.)

**(3.2) \(\mathcal L\) is convex on \(\mathbb R\).** For fixed \(x\) the entries of \(M_n\) are entire functions of \(z=y+\frac{i\tau}{2\pi}\) with period \(1\) (they are trigonometric polynomials in \(z\)). So \(\log\|M_n\|\) is a continuous subharmonic function of \(z\), and its mean over \(y\in[0,1]\) is a convex function of \(\tau\). Integration over \(x\) and the limit \(n\to\infty\) preserve convexity.

**The decomposition of [SG, Section 3].** Let \(J=\{j\in\mathbb Z:-\frac q2<j\le\frac q2\}\). There are numbers \(\beta_K\) (\(K\in\mathbb Z\)) with \(|\beta_K|=q^{-1/2}\), points \(c_K=c_0-K\ell\), and unimodular numbers \(\gamma_K\) with
\[
e(\theta_n)=\gamma_K\sum_{j\in J}\beta_{K+j}e(\psi_j(n)),\qquad\psi_j(n)=\tfrac\varepsilon2(n-c_K)^2+\tfrac{nj}q .\tag{3.3}
\]
Only \(\gamma_K=e(y-\frac\varepsilon2c_K^2)\) depends on \(y\). For \(X\in\mathbb C\) let \(\Lambda_\tau(X)=\frac\lambda2\bigl(e^{-\tau}\gamma_KX+e^{\tau}\overline{\gamma_KX}\bigr)\). This is real-linear in \(X\), and \(|\Lambda_\tau(X)|\le2\lambda|X|\) for \(|\tau|\le1\). Since \(\cos(2\pi\theta+i\tau)=\frac12(e^{-\tau}e(\theta)+e^\tau\overline{e(\theta)})\), we have \(V_\tau=V_{K,\tau}+V'_{K,\tau}\), where
\[
V_{K,\tau}(n)=\Lambda_\tau\bigl(\beta_Ke(\psi_0(n))\bigr)=\pi\varepsilon\,\mu\cos(s_n^2+\varphi_K+i\tau),\qquad s_n=s_{K,n}=\sqrt{\pi\varepsilon}(n-c_K),\tag{3.4}
\]
with a real number \(\varphi_K\), and \(V'_{K,\tau}(n)=\Lambda_\tau\bigl(\sum_{j\in J\setminus\{0\}}\beta_{K+j}e(\psi_j(n))\bigr)\).

**(3.5) The two estimates of [SG, Section 4] for complex phases.** Let \(\zeta_K(n)=\zeta(\frac{n-c_K}\ell)\) with a smooth \(\zeta:\mathbb R\to[0,1]\), \(\zeta=1\) on \([-\frac23,\frac23]\), \(\operatorname{supp}\zeta\subset[-\frac34,\frac34]\). For \(|\tau|\le1\) and all \(f,g\in\ell^2(\mathbb Z)\)
\[
\Bigl|\sum_n\zeta_KV'_{K,\tau}fg\Bigr|\le C\sqrt\eta\,(\|Df\|+\sqrt\varepsilon\|f\|)(\|Dg\|+\sqrt\varepsilon\|g\|),
\]
and if \(f\) is supported in \(\{|s_{K,n}|\ge R\}\), \(R\ge1\), and \(\eta\) is smaller than an absolute constant, then
\[
\Bigl|\sum_n\zeta_KV_{K,\tau}|f|^2\Bigr|\le\frac CR\bigl(\|Df\|^2+\varepsilon\|f\|^2\bigr).
\]
For \(\tau=0\) these are Lemma 9 and Lemma 10 of [SG]. There \(\mu\in[4,5]\) is assumed, but \(\mu\) enters only through the upper bounds \(\lambda\le C\sqrt q\varepsilon\) and \(|V_K|\le C\varepsilon\), so they hold for \(0\le\mu\le\mu_1\) with \(C=C(\mu_1)\). For \(\tau\ne0\) we use \(\cos(2\pi\theta+i\tau)=\cosh\tau\cos(2\pi\theta)-i\sinh\tau\cos(2\pi(\theta-\frac14))\): so \(V_{K,\tau}\) and \(V'_{K,\tau}\) are \(\cosh\tau\) times the objects for \(y\), minus \(i\sinh\tau\) times the objects for \(y-\frac14\), with the same \(x\), hence the same \(c_K\) and \(\beta_K\).

**(3.6) A primitive of the potential.** Let \(W_K=\{n:|n-c_K|\le\frac34\ell+q\}\). For \(j\ne0\) and \(n\in W_K\) let \(a_j(n)=(e(\psi_j(n+1)-\psi_j(n))-1)^{-1}\), \(P=\sum_{j\in J\setminus\{0\}}\beta_{K+j}a_je(\psi_j)\). By [SG, (4.2), (4.3)],
\[
\sum_{j\in J\setminus\{0\}}\beta_{K+j}e(\psi_j(n))=(DP)(n)-Q(n),\quad|Q(n)|\le Cq^{3/2}\varepsilon\ (n,n+1\in W_K),\qquad\sum_{n\in\mathcal B}|P(n)|^2\le Cq^2
\]
for every block \(\mathcal B\subset W_K\) of \(q\) consecutive integers. (For \(q=1\) the sums are empty and \(P=Q=0\).)

Let \(S\ge1\) and let \(\varepsilon\) be smaller than an absolute constant. For \(|s_n|\ge S-\sqrt{\pi\varepsilon}\), \(|n-c_K|\le\frac34\ell+1\), the numbers \(a_0(n)=(e(\omega_0(n))-1)^{-1}\), \(\omega_0(n)=\psi_0(n+1)-\psi_0(n)=\varepsilon(n-c_K+\frac12)\), satisfy
\[
|a_0(n)|\le\frac C{S\sqrt\varepsilon},\qquad|a_0(n+1)-a_0(n)|\le\frac C{S^2} .
\]
This is shown in the proof of Lemma 10 of [SG]: \(\frac12S\sqrt\varepsilon\le|\omega_0(n)|\le\frac78\), so \(\operatorname{dist}(\omega_0(n),\mathbb Z)\ge\frac17|\omega_0(n)|\), and \(|a_0(n+1)-a_0(n)|\le2\pi\varepsilon|a_0(n)a_0(n+1)|\).

Let \(\vartheta:\mathbb R\to[0,1]\) be smooth with \(\vartheta=1\) on \([-1,1]\) and \(\operatorname{supp}\vartheta\subset[-2,2]\), and \(\vartheta_S(n)=\vartheta(s_n/S)\). From \(e(\psi_0)=D(a_0e(\psi_0))-(Da_0)\,e(\psi_0(\cdot+1))\) and the product rule we get
\[
(1-\vartheta_S)e(\psi_0)=D\bigl((1-\vartheta_S)a_0e(\psi_0)\bigr)+\bigl\{(D\vartheta_S)a_0(\cdot+1)-(1-\vartheta_S)Da_0\bigr\}e(\psi_0(\cdot+1)),
\]
and the bracket is at most \(C\frac{\sqrt\varepsilon}S\cdot\frac1{S\sqrt\varepsilon}+\frac C{S^2}\le\frac C{S^2}\). So for \(|\tau|\le1\), \(n\) with \(|n-c_K|\le\frac34\ell\),
\[
V_\tau(n)=\mathcal P(n+1)-\mathcal P(n)+g(n),\qquad \mathcal P=\mathcal P_K=\Lambda_\tau\bigl(P+(1-\vartheta_S)\beta_Ka_0e(\psi_0)\bigr),\tag{3.7}
\]
\[
|g(n)|\le C\varepsilon\,\mathbf 1_{\{|s_n|\le2S\}}+C\varepsilon(\eta+S^{-2}),\qquad\sum_{n\in\mathcal B}|\mathcal P(n)|^2\le Cq\varepsilon\,(\eta+S^{-2})\tag{3.8}
\]
for all blocks \(\mathcal B\subset\{|n-c_K|\le\frac34\ell\}\) of \(q\) consecutive integers. Indeed \(g=\vartheta_SV_{K,\tau}+\Lambda_\tau(\dots)\), \(\lambda|\beta_K|=\pi\mu\varepsilon\), \(\lambda q^{3/2}\varepsilon\le Cq^2\varepsilon^2=C\eta\varepsilon\), \(\lambda^2q^2\le Cq^3\varepsilon^2=Cq\varepsilon\eta\), and \(\lambda^2\cdot q\cdot q^{-1}\cdot\frac1{S^2\varepsilon}\le\frac{Cq\varepsilon}{S^2}\).

## 4. The upper bound

**Lemma 1.** For \(|\tau|\le1\) we have \(\mathcal L(\tau)\le k\sqrt{\pi\varepsilon}+C\eta^{1/4}\sqrt\varepsilon\), if \(\eta\) is smaller than an absolute constant.

*Proof.* Let \(a=k\sqrt{\pi\varepsilon}\), and let \(\varphi\) solve (3.1), that is \(D\varphi(n)-D\varphi(n-1)=(V_\tau(n)+a^2)\varphi(n)\). In the cell of \(K\) we use the vector
\[
w(n)=\bigl(a\varphi(n+1),\,Z(n)\bigr)^T,\qquad Z(n)=D\varphi(n)-\mathcal P_K(n+1)\varphi(n+1).
\]
Put \(p=\mathcal P_K(n+1)\) and \(G=a^2+g(n)\). By (3.7), \(D\varphi(n)=D\varphi(n-1)+(G+p-\mathcal P_K(n))\varphi(n)=Z(n-1)+(G+p)\varphi(n)\). Hence \(\varphi(n+1)=(1+G+p)\varphi(n)+Z(n-1)\), and
\[
Z(n)=(1-p)D\varphi(n)-p\varphi(n)=(1-p)Z(n-1)+\bigl(G-pG-p^2\bigr)\varphi(n).
\]
So \(w(n)=(1+B_n)w(n-1)\) with
\[
B_n=\begin{pmatrix}G+p&a\\ (G-pG-p^2)/a&-p\end{pmatrix}=a\begin{pmatrix}0&1\\1&0\end{pmatrix}+B_n',\qquad\|B_n'\|\le C\Bigl(\varepsilon+\frac{|g(n)|}{\sqrt\varepsilon}+|p|+\frac{|p|^2}{\sqrt\varepsilon}\Bigr);
\]
here we used \(k_0\sqrt{\pi\varepsilon}\le a\le k_1\sqrt{\pi\varepsilon}\) and \(|g|\le C\varepsilon\). Therefore \(\log\|1+B_n\|\le a+\|B_n'\|\).

*Change of the cell.* We have \(c_{K+1}=c_K-\ell\). Consider a block of \(q\) consecutive integers that begins within distance \(1\) of the midpoint of \(c_{K+1}\) and \(c_K\). Its elements have distance at most \(\frac\ell2+q+1\le\frac34\ell-q\) from \(c_K\) and from \(c_{K+1}\), if \(\eta\le\frac1{32}\). By (3.8) it contains an \(m+1\) with \(|\mathcal P_K(m+1)|+|\mathcal P_{K+1}(m+1)|\le C\sqrt\varepsilon\). At this \(m=m_K\) we pass from the vector \(w\) for \(K+1\) to the vector \(w\) for \(K\). The matrix of this change is \(\begin{pmatrix}1&0\\ *&1\end{pmatrix}\) with \(|*|=|\mathcal P_{K+1}(m+1)-\mathcal P_K(m+1)|/a\le C\). So its norm is at most \(C\).

*Sum over one cell.* Between two changes there are at most \(\ell+q+2\le2\ell\) steps, and the points \(n+1\) that occur can be covered by at most \(\frac{2\ell}q+1\le\frac{3\ell}q\) blocks of length \(q\) in \(\{|n-c_K|\le\frac34\ell\}\). By (3.8) and Cauchy's inequality
\[
\sum|p|\le\frac{3\ell}q\,\sqrt q\,\bigl(Cq\varepsilon(\eta+S^{-2})\bigr)^{1/2}\le C\ell\sqrt\varepsilon\,(\sqrt\eta+S^{-1}),\qquad\sum\frac{|p|^2}{\sqrt\varepsilon}\le C\ell\sqrt\varepsilon\,(\eta+S^{-2}),
\]
\[
\sum\frac{|g|}{\sqrt\varepsilon}\le C\sqrt\varepsilon\,\#\{n:|s_n|\le2S\}+C\ell\sqrt\varepsilon(\eta+S^{-2})\le CS+C\ell\sqrt\varepsilon(\eta+S^{-2}),\qquad\sum\varepsilon\le C\ell\varepsilon .
\]
Hence during one cell \(\log|w|\) grows by at most \(a\cdot\#\text{steps}+C\ell\sqrt\varepsilon(\sqrt\eta+S^{-1})+CS\), the change of the cell included.

*Conclusion.* The number of cells that meet \([0,n]\) is at most \(\frac n\ell+2\). The first and the last incomplete cell contribute an amount that is bounded for fixed parameters, uniformly in \(x,y\). Since \(\frac1\ell=q\varepsilon=\sqrt\eta\sqrt\varepsilon\), we get uniformly in \((x,y)\)
\[
\limsup_{n\to\infty}\frac1n\log\|M_n\|\le a+C\sqrt\varepsilon\,(\sqrt\eta+S^{-1}+S\sqrt\eta).
\]
We take \(S=\eta^{-1/4}\). (The condition on \(\varepsilon\) in (3.6), \(\sqrt\varepsilon\le S/24\) and \(\varepsilon\le\frac1{12}\), holds for small \(\eta\).) The bound is uniform in \((x,y)\) for \(n\ge n_0\), so it holds for \(\mathcal L(\tau)\). \(\square\)

With \(\tau=0\) this is the upper bound in Theorem A.

## 5. The limit operators with complex phase

For \(\mu\ge0\), \(z\in\mathbb C\) let \(v_{\mu,z}(s)=\mu\cos(s^2+z)\) and \(h_{\mu,z}=-\frac{d^2}{ds^2}+v_{\mu,z}\) on \(L^2(\mathbb R)\) with domain \(H^2(\mathbb R)\). The function \(v_{\mu,z}\) is bounded.

**Lemma 2.** Let \(\mu\ge0\) and \(k>0\). The set \(N(\mu,k)\) of all \(z\in\mathbb C\) for which \(h_{\mu,z}+k^2:H^2(\mathbb R)\to L^2(\mathbb R)\) is not invertible is closed and discrete in \(\mathbb C\), and it is \(2\pi\)-periodic. A number \(z\) belongs to \(N(\mu,k)\) if and only if \(h_{\mu,z}+k^2\) has a non-zero kernel.

*Proof.* For \(\mu=0\) the set is empty. Let \(\mu>0\).

*Step 1: analytic Fredholm theory.* Let \(\Gamma=(-\frac{d^2}{ds^2}+k^2)^{-1/2}\) and \(K(z)=\Gamma v_{\mu,z}\Gamma=\frac\mu2(e^{iz}K_++e^{-iz}K_-)\), \(K_\pm=\Gamma e^{\pm is^2}\Gamma\). The operators \(K_\pm\) are compact on \(L^2(\mathbb R)\): \(\Gamma\) maps \(L^2\) onto \(H^1\), multiplication by \(e^{\pm is^2}\mathbf 1_{\{|s|\le R\}}\) gives a compact operator, and the rest has norm \(\le\frac CR\), because \(\bigl|\int_{|s|>R}e^{\pm is^2}f\bar g\,ds\bigr|\le\frac CR\|f\|_{H^1}\|g\|_{H^1}\) by integration by parts (the primitive \(\int_s^\infty e^{\pm ir^2}dr\) is \(O(1/|s|)\)). So \(1+K(z)\) is an entire family of Fredholm operators of index \(0\), and the set of all \(z\) where it is not invertible is either \(\mathbb C\) or closed and discrete. If \(1+K(z)\) is invertible, then \(\Gamma(1+K(z))^{-1}\Gamma\) is a bounded inverse of \(h_{\mu,z}+k^2\); it maps into \(H^2\) by the equation. If it is not invertible, it has a kernel vector \(g\ne0\), and \(f=\Gamma g\in H^1\) satisfies \(-f''+(v_{\mu,z}+k^2)f=0\), so \(f\in H^2\), and \(f\ne0\). It remains to find one \(z\) for which there is no such \(f\).

*Step 2: the choice \(z=-\frac\pi2+i\tau\) with large \(\tau\ge1\).* Then \(v(s):=v_{\mu,z}(s)=\mu\sin(s^2+i\tau)\). Suppose that \(0\ne f\in H^2(\mathbb R)\) and
\[
f''=(v+k^2)f .\tag{5.1}
\]
The space of these \(f\) is one-dimensional: two solutions in \(H^2\) have a constant Wronskian that tends to zero at infinity. Since \(v\) is even, \(f\) is even or odd. \(f\) extends to an entire function with (5.1). We follow \(f\) on the curve \(s_1\), then \(s(t)\):

- \(s=e^{-i\pi/4}\sigma\), \(0\le\sigma\le\sigma_1:=\sqrt\tau\), where \(s^2=-i\sigma^2\), so \(v=\mu\sin(i(\tau-\sigma^2))=i\mu\sinh(\tau-\sigma^2)\);
- \(s=s(t)=\sqrt{t-i\tau}\), \(0\le t<\infty\), with \(\arg s\in[-\frac\pi4,0)\), where \(s^2=t-i\tau\), so \(v=\mu\sin t\) is real.

Both parts meet in \(s(0)=e^{-i\pi/4}\sqrt\tau\).

*First part.* Let \(g(\sigma)=f(e^{-i\pi/4}\sigma)\). Then \(g''=-i(v+k^2)g=(\mu\sinh(\tau-\sigma^2)-ik^2)g\). Let \(B=g'\bar g\). Since \(f\) is even or odd, \(B(0)=0\). From \(B'=|g'|^2+(\mu\sinh(\tau-\sigma^2)-ik^2)|g|^2\) we get
\[
\Re B(\sigma_1)\ge\int_0^{\sigma_1}|g'|^2d\sigma,\qquad-\Im B(\sigma_1)=k^2\int_0^{\sigma_1}|g|^2d\sigma .
\]
Since \(\sigma_1\ge1\), we have \(|g(\sigma_1)|^2\le\int_{\sigma_1-1}^{\sigma_1}(|g|^2+2|g||g'|)\,d\sigma\le\int_0^{\sigma_1}(2|g|^2+|g'|^2)\,d\sigma\). Also \(f'(e^{-i\pi/4}\sigma)=e^{i\pi/4}g'(\sigma)\). Hence
\[
\Re\bigl(f'\bar f\bigr)(s(0))=\tfrac1{\sqrt2}\bigl(\Re B(\sigma_1)-\Im B(\sigma_1)\bigr)\ \ge\ c_k\,|f(s(0))|^2,\qquad c_k=\tfrac1{\sqrt2}\min(1,\tfrac{k^2}2),\tag{5.2}
\]
and the left side is positive, because \(\int_0^{\sigma_1}|g|^2>0\).

*Second part.* We have \(s'(t)=\frac1{2s(t)}\), so \(\arg s'\in(0,\frac\pi4]\), and \(0<|s'|\le\sqrt2\,\Re s'\). Let
\[
w(t)=-\int_t^\infty\mu\sin(r)\,s'(r)\,dr,\qquad\text{so } w'=v\,s'.
\]
Integration by parts gives \(\int_t^\infty\frac{\sin r}{2s(r)}dr=\frac{\cos t}{2s(t)}-\int_t^\infty\frac{\cos r}{4s(r)^3}dr\), and \(|s(r)|=(r^2+\tau^2)^{1/4}\). So \(|w(t)|\le C\mu\tau^{-1/2}\) for all \(t\ge0\). Let \(F(t)=\Re\bigl[(f'-wf)\bar f\bigr]\), where \(f,f'\) are taken at \(s(t)\). Since \(\frac d{dt}f(s(t))=f's'\) and \(\frac d{dt}f'(s(t))=(v+k^2)fs'\),
\[
F'=\Re\Bigl[(v+k^2)s'|f|^2+\overline{s'}|f'|^2-vs'|f|^2\Bigr]-2\,\Re w\,\Re\bigl(s'f'\bar f\bigr)\ \ge\ \Re s'\Bigl[k^2|f|^2+|f'|^2-2\sqrt2\,|w||f||f'|\Bigr].
\]
If \(\tau\) is so large that \(\sqrt2|w|\le k\), then \(F'\ge0\). If moreover \(|w(0)|\le\frac{c_k}2\), then \(F(0)\ge\Re(f'\bar f)(s(0))-\frac{c_k}2|f(s(0))|^2\ge\frac12\Re(f'\bar f)(s(0))>0\) by (5.2). So \(F(t)\ge F(0)>0\) for all \(t\ge0\).

*Contradiction.* The point \(s(t)\) has the distance \(|\Im s(t)|=\frac\tau{2\Re s(t)}\to0\) from the real point \(\Re s(t)\to\infty\). On the segment between them \(-\tau\le\Im(s^2)\le0\), so \(|v|\le\mu\cosh\tau\). By (5.1) and Gronwall's inequality \((|f|+|f'|)(s(t))\le C_{\mu,k,\tau}\,(|f|+|f'|)(\Re s(t))\to0\), since \(f\in H^2(\mathbb R)\). So \(F(t)\to0\), a contradiction. \(\square\)

**Corollary 3.** There are finitely many numbers \(\tau_1,\dots,\tau_m\in(0,\frac12]\) and closed sets \(\mathcal K_1,\dots,\mathcal K_m\) with union \([0,\mu_1]\times[k_0,k_1]\) such that \(h_{\mu,\varphi+i\tau_i}+k^2\) and \(h_{\mu,\varphi-i\tau_i}+k^2\) are invertible for all \((\mu,k)\in\mathcal K_i\) and all \(\varphi\in\mathbb R\).

*Proof.* Fix \((\mu_*,k_*)\). By Lemma 2 the set \(N(\mu_*,k_*)\) has only finitely many points in \([0,2\pi]\times[0,\frac12]\). So there is a \(\tau\in(0,\frac12]\) such that \(h_{\mu_*,\varphi+i\tau}+k_*^2\) is invertible for all \(\varphi\in\mathbb R\). The operator \(h_{\mu,\varphi+i\tau}+k^2\) depends continuously in norm (as an operator from \(H^2\) to \(L^2\)) on \((\mu,k,\varphi)\), it is \(2\pi\)-periodic in \(\varphi\), and invertibility is an open condition. So the same \(\tau\) can be used in a closed neighbourhood of \((\mu_*,k_*)\). Finitely many of them cover the compact set. Complex conjugation maps the kernel of \(h_{\mu,z}+k^2\) to that of \(h_{\mu,\bar z}+k^2\). \(\square\)

## 6. The weighted lattice operators

Let \(0<\delta'\le\frac{k_0}2\) (it will be \(\min(\frac\delta3,\frac{k_0}2)\)). For a real \(r\) with \(|r|\le k-\delta'\) let \(\rho=r\sqrt{\pi\varepsilon}\) and
\[
(L^\rho f)(n)=2f(n)-e^{-\rho}f(n+1)-e^\rho f(n-1),\qquad\text{formally } L^\rho=e^{\rho n}Le^{-\rho n},
\]
\[
B^\rho=L^\rho+V_\tau+\pi\varepsilon k^2,\qquad B^\rho_K=L^\rho+\zeta_KV_\tau+\pi\varepsilon k^2\qquad\text{on }\ell^2(\mathbb Z).
\]
Here \(\tau\in\{\pm\tau_i\}\) and \((\mu,k)\in\mathcal K_i\) for one of the finitely many \(i\) in Corollary 3. The adjoint of \(B^\rho_K\) is the same operator with \((-\rho,-\tau)\) in place of \((\rho,\tau)\), and the same holds for \(B^\rho\). So everything that we prove for all \(\rho\) and \(\tau\) of this kind holds for the adjoints too.

**Lemma 4.** There are \(\eta_1>0\) and \(C\) such that for \(\eta\le\eta_1\), all parameters of this kind, all \(x,y,K\) and all \(f\in\ell^2(\mathbb Z)\)
\[
\|Df\|^2+\varepsilon\|f\|^2\le\frac C\varepsilon\|B_K^\rho f\|^2 .
\]
So \(B^\rho_K\) is invertible, \(\|(B^\rho_K)^{-1}f\|\le\frac C\varepsilon\|f\|\) and \(\|D(B^\rho_K)^{-1}f\|\le\frac C{\sqrt\varepsilon}\|f\|\).

*Proof.* The second statement follows from the first one for \(B_K^\rho\) and its adjoint. Suppose that the first statement is false. Then for a fixed \(i\) and a fixed sign of \(\tau\) there is a sequence of parameters (we suppress the index) with \(\eta\to0\), hence \(\varepsilon\to0\), and \(f\in\ell^2(\mathbb Z)\) with
\[
\|Df\|^2+\varepsilon\|f\|^2=\varepsilon,\qquad\|B_K^\rho f\|=o(\varepsilon).\tag{6.1}
\]

*Identities.* For all \(f\in\ell^2(\mathbb Z)\)
\[
\Re\langle f,L^\rho f\rangle=\cosh\rho\,\|Df\|^2-2(\cosh\rho-1)\|f\|^2 ,\tag{6.2}
\]
because \(\Re\sum f(n\pm1)\overline{f(n)}=\|f\|^2-\frac12\|Df\|^2\). Since \(2(\cosh\rho-1)\le\pi\varepsilon r^2(1+C\varepsilon)\) and \(k^2-r^2\ge\delta'k\ge\delta'k_0\),
\[
\Re\langle f,(L^\rho+\pi\varepsilon k^2)f\rangle\ge\|Df\|^2+(\pi\delta'k_0-C\varepsilon)\,\varepsilon\|f\|^2 .\tag{6.3}
\]
For a real bounded function \(\vartheta\) on \(\mathbb Z\) a direct computation gives
\[
\Re\langle\vartheta^2f,L^\rho f\rangle=\Re\langle\vartheta f,L^\rho(\vartheta f)\rangle-\sum_n\Re\bigl(f(n+1)\overline{f(n)}\bigr)\,(D\vartheta)(n)\,\bigl(e^\rho\vartheta(n+1)-e^{-\rho}\vartheta(n)\bigr).\tag{6.4}
\]

*Step 1: no mass escapes.* Let \(R\ge1\), \(\vartheta(n)=\min(1,\max(0,\frac{|s_{K,n}|}R-1))\), \(f_R=\vartheta f\). Then \(|D\vartheta|\le\frac CR\sqrt\varepsilon\), and \(|e^\rho\vartheta(n+1)-e^{-\rho}\vartheta(n)|\le C\sqrt\varepsilon\). So by (6.4) and (6.1)
\[
\Re\langle f_R,B_K^\rho f_R\rangle\le\|f\|\,\|B_K^\rho f\|+\frac CR\,\varepsilon\|f\|^2\le\varepsilon\Bigl(o(1)+\frac CR\Bigr).
\]
The support of \(f_R\) lies in \(\{|s_{K,n}|\ge R\}\). By (6.3) and (3.5) the left side is at least
\[
\bigl(1-\tfrac CR-C\sqrt\eta\bigr)\|Df_R\|^2+\bigl(\pi\delta'k_0-\tfrac CR-C\sqrt\eta-C\varepsilon\bigr)\varepsilon\|f_R\|^2 .
\]
So for \(R\ge C\) and small \(\eta\) we have \(\varepsilon\|f_R\|^2\le\varepsilon\bigl(o(1)+\frac CR\bigr)\), that is
\[
\sum_{|s_{K,n}|\ge2R}|f(n)|^2\le\frac CR+o(1).\tag{6.5}
\]

*Step 2: the limit.* Let \(u:\mathbb R\to\mathbb C\) be linear between neighbouring points \(s_{K,n}\), with \(u(s_{K,n})=(\pi\varepsilon)^{-1/4}f(n)\). Then \(\|u'\|^2=\frac{\|Df\|^2}{\pi\varepsilon}\le1\) and \(\|u\|\le\|f\|\le1\). For a subsequence \(u\to u_0\) weakly in \(H^1(\mathbb R)\) and locally uniformly, \(\varphi_K\to\varphi_*\) modulo \(2\pi\), \(\mu\to\mu_*\), \(k\to k_*\), \(r\to r_*\), with \((\mu_*,k_*)\in\mathcal K_i\) and \(|r_*|\le k_*-\delta'\). We claim that in the sense of distributions
\[
-u_0''+2r_*u_0'-r_*^2u_0+(v_{\mu_*,\varphi_*+i\tau}+k_*^2)u_0=0 .\tag{6.6}
\]
Let \(g\in C_c^\infty(\mathbb R)\), \(g_*(n)=(\pi\varepsilon)^{1/4}g(s_{K,n})\). Then \(\|g_*\|\le C_g\), \(\|Dg_*\|\le C_g\sqrt\varepsilon\), and \(\frac1{\pi\varepsilon}\langle g_*,B_K^\rho f\rangle\to0\) by (6.1). We have
\[
L^\rho f(n)=(Lf)(n)+\rho\,\bigl(f(n+1)-f(n-1)\bigr)-\tfrac{\rho^2}2\bigl(f(n+1)+f(n-1)\bigr)+O(\varepsilon^{3/2})\bigl(|f(n+1)|+|f(n-1)|\bigr).
\]
After division by \(\pi\varepsilon\) the four terms give \(\int\bar g'u'\,ds\) exactly, then \(\to2r_*\int\bar gu_0'\,ds\), then \(\to-r_*^2\int\bar gu_0\,ds\), and \(O(\sqrt\varepsilon)\). For the second one note that \(\frac{\rho}{\pi\varepsilon}(f(n+1)-f(n-1))=(\pi\varepsilon)^{1/4}\,r\,(u'(s_n^+)+u'(s_n^-))\), that \(g\) changes by \(O(\sqrt\varepsilon)\) on each interval between neighbouring points, and that \(u'\to u_0'\) weakly in \(L^2\). If \(g(s_{K,n})\ne0\), then \(\frac{|n-c_K|}\ell\le C_gq\sqrt\varepsilon=C_g\sqrt\eta\), so \(\zeta_K(n)=1\) for small \(\eta\). So the term with \(V_{K,\tau}\) is a Riemann sum that converges to \(\int\bar gv_{\mu_*,\varphi_*+i\tau}u_0\,ds\), see (3.4), and the term with \(V'_{K,\tau}\) is \(O(\sqrt\eta)\) by (3.5). This proves (6.6).

*Step 3: \(u_0=0\).* The function \(W(s)=e^{-r_*s}u_0(s)\) satisfies \(W''=(v+k_*^2)W\) with \(v=v_{\mu_*,\varphi_*+i\tau}\), and \(|W(s)|\le Ce^{|r_*||s|}\), since \(u_0\in H^1\) is bounded. We show that \(W\) decays exponentially. Then \(W\in H^2(\mathbb R)\) is in the kernel of \(h_{\mu_*,\varphi_*+i\tau}+k_*^2\), so \(W=0\) by Corollary 3.

It suffices to consider \(s\to+\infty\), because \(v\) is even. The function \(\omega(s)=-\int_s^\infty v\,dr\) satisfies \(\omega'=v\) and \(\omega(s)=O(1/s)\). Let \(\Xi=W'-\omega W\) and \(\xi_\pm=k_*W\pm\Xi\). Then \(W'=\Xi+\omega W\), \(\Xi'=(k_*^2-\omega^2)W-\omega\Xi\), and so
\[
\xi_\pm'=\pm k_*\xi_\pm+\text{(error)},\qquad|\text{error}|\le\kappa(s)\,(|\xi_+|+|\xi_-|),\qquad\kappa(s)\to0 .
\]
Choose \(s_*\) with \(\kappa(s)\le\kappa_*:=\min(\frac{\delta'}4,\frac{k_*}4)\) for \(s\ge s_*\). If \(|\xi_+|\ge|\xi_-|\), \(\xi_+\ne0\) at some point \(s\ge s_*\), then this remains true for all larger \(s\) (where \(|\xi_+|=|\xi_-|\ne0\), we have \(\frac{d}{ds}(|\xi_+|^2-|\xi_-|^2)\ge4(k_*-2\kappa_*)|\xi_+|^2>0\)), and \(|\xi_+|\) grows at least like \(e^{(k_*-2\kappa_*)s}\). But \(|W|\le Ce^{|r_*|s}\) implies \(|W''|\le Ce^{|r_*|s}\), hence \(|W'|\le Ce^{|r_*|s}\) and \(|\xi_+|\le Ce^{|r_*|s}\), and \(|r_*|\le k_*-\delta'<k_*-2\kappa_*\). This is a contradiction. So \(|\xi_+|<|\xi_-|\) for all \(s\ge s_*\) or \(W\equiv0\), and then \(|\xi_-|\) decays at least like \(e^{-(k_*-2\kappa_*)s}\). So \(W\) and \(W'\) decay exponentially.

*Step 4: contradiction.* By Step 3 \(u\to0\) locally uniformly, so \(\sum_{|s_{K,n}|\le2R}|f(n)|^2\to0\) for every fixed \(R\). With (6.5) it follows that \(\|f\|\to0\). By (6.3), (3.5) and \(|V_{K,\tau}|\le C\varepsilon\)
\[
(1-C\sqrt\eta)\|Df\|^2\le\Re\langle f,B_K^\rho f\rangle+C\varepsilon\|f\|^2=o(\varepsilon).
\]
So \(\|Df\|^2+\varepsilon\|f\|^2=o(\varepsilon)\), in contradiction to (6.1). \(\square\)

**Lemma 5.** There are \(\eta_0>0\) and \(C\) such that for \(\eta\le\eta_0\) and all parameters as above \(B^\rho\) is invertible on \(\ell^2(\mathbb Z)\), and \(\|(B^\rho)^{-1}\|\le\frac C\varepsilon\).

*Proof.* Let \(\chi:\mathbb R\to[0,1]\) be smooth, \(\operatorname{supp}\chi\subset[-\frac23,\frac23]\), \(\sum_{K\in\mathbb Z}\chi(t-K)^2=1\), and \(\chi_K(n)=\chi(\frac{n-c_K}\ell)\). Then \(\zeta_K=1\) on \(\operatorname{supp}\chi_K\), and at each point at most two of the functions \(\chi_K\) are different from zero. Let \(R_K=(B^\rho_K)^{-1}\) and \(G=\sum_K\chi_KR_K\chi_K\). Then \(\|G\|\le\frac C\varepsilon\) and
\[
B^\rho G=1+T,\qquad T=\sum_KT_K,\quad T_K=[L^\rho,\chi_K]R_K\chi_K .
\]
The commutator is
\[
([L^\rho,\chi_K]f)(n)=-e^{-\rho}(D\chi_K)(n)Df(n)-e^\rho(D\chi_K)(n-1)Df(n-1)+\bigl(e^\rho(D\chi_K)(n-1)-e^{-\rho}(D\chi_K)(n)\bigr)f(n).
\]
Since \(|D\chi_K|\le Cq\varepsilon\), \(|(D\chi_K)(n)-(D\chi_K)(n-1)|\le C(q\varepsilon)^2\) and \(|\rho|\le C\sqrt\varepsilon\), Lemma 4 gives
\[
\|T_Kf\|\le C\Bigl(\frac{q\varepsilon}{\sqrt\varepsilon}+\frac{(q\varepsilon)^2+q\varepsilon^{3/2}}\varepsilon\Bigr)\|\chi_Kf\|\le C\sqrt\eta\,\|\chi_Kf\| .
\]
For each \(n\) at most two of the numbers \((T_Kf)(n)\) are different from zero, so \(\|Tf\|^2\le2\sum_K\|T_Kf\|^2\le C\eta\|f\|^2\). If \(\eta_0\) is small, then \(\|T\|\le\frac12\), and \(B^\rho\) maps onto \(\ell^2(\mathbb Z)\). The same holds for the adjoint. So \(B^\rho\) is invertible with \((B^\rho)^{-1}=G(1+T)^{-1}\). \(\square\)

## 7. The lower bound, and the end of the proof of Theorem A

**Lemma 6.** Let \(\eta\le\eta_0\) and \((\mu,k)\in\mathcal K_i\). Then \(\mathcal L(\tau_i)\ge(k-\delta')\sqrt{\pi\varepsilon}\).

*Proof.* Let \(b=(k-\delta')\sqrt{\pi\varepsilon}\), \(\tau=\tau_i\), and fix \(x,y\).

*Decay of the Green's function.* For complex \(\rho\) define \(B^\rho\) by the same formula. This is an entire function of \(\rho\) with values in the bounded operators. For real \(t\) the operator \(B^{\rho+it}\) is unitarily equivalent to \(B^\rho\), by conjugation with \(e^{itn}\). So by Lemma 5 \(B^\rho\) is invertible for \(|\Re\rho|\le b\), with \(\|(B^\rho)^{-1}\|\le\frac C\varepsilon\), and \((B^\rho)^{-1}\) is analytic in a neighbourhood of this strip. Let \(\mathcal G(n,m)\) be the matrix elements of \((B^0)^{-1}\). For \(\rho\in i\mathbb R\) the matrix elements of \((B^\rho)^{-1}\) are \(e^{\rho(n-m)}\mathcal G(n,m)\). Both sides are analytic in \(\rho\), so this is true in the whole strip. With \(\rho=\pm b\) we get
\[
|\mathcal G(n,m)|\le\frac C\varepsilon e^{-b|n-m|}\qquad(n,m\in\mathbb Z).
\]

*Growth of \(M_n\).* Let \(\varphi_0=\mathcal G(\cdot,0)\) and \(\varphi_1=\mathcal G(\cdot,1)\). Then \(\varphi_0\) solves (3.1) at all \(n\ne0\) and \(\varphi_1\) at all \(n\ne1\). We claim that \(\varphi_0\not\equiv0\) on \([0,\infty)\) or \(\varphi_1\not\equiv0\) on \([1,\infty)\). Otherwise the equation \(B^0\varphi_0=\delta_0\) at \(n=0\) gives \(\varphi_0(-1)=-1\), \(\varphi_0(0)=0\), and \(B^0\varphi_1=\delta_1\) at \(n=1\) gives \(\varphi_1(0)=-1\). Both functions solve (3.1) at all \(n\le-1\), so \(\varphi_0(n+1)\varphi_1(n)-\varphi_0(n)\varphi_1(n+1)\) does not depend on \(n\le-1\). For \(n=-1\) it is \(-\varphi_0(-1)\varphi_1(0)=-1\), and for \(n\to-\infty\) it tends to \(0\). This is a contradiction.

So there is an \(m\in\{0,1\}\) and a solution \(\varphi=\varphi_m\) of (3.1) for \(n>m\) that does not vanish identically on \([m,\infty)\). Then the vector \((\varphi(m+1),\varphi(m))\) is not zero, and \((\varphi(n+1),\varphi(n))^T=M_nM_m^{-1}(\varphi(m+1),\varphi(m))^T\) has norm \(\le C'e^{-bn}\) for \(n\ge m\). Since \(\det M_n=1\), \(\|M_n\|=\|M_n^{-1}\|\ge c'e^{bn}\) with \(c'>0\) that does not depend on \(n\). So \(\liminf_n\frac1n\log\|M_n(x,y;\tau)\|\ge b\) for all \((x,y)\). Since \(\log\|M_n\|\ge0\), Fatou's lemma gives \(\mathcal L(\tau)\ge b\). \(\square\)

**Proof of Theorem A.** Let \(\delta'=\min(\frac\delta3,\frac{k_0}2)\). Let \(\eta_0\) be so small that Lemma 5 holds and that \(C\eta_0^{1/4}\le\delta'\sqrt\pi\) in Lemma 1. Then \(\mathcal L(\tau)\le(k+\delta')\sqrt{\pi\varepsilon}\) for \(|\tau|\le1\). In particular \(L_{\alpha,\lambda}(E)=\mathcal L(0)\le(k+\delta)\sqrt{\pi\varepsilon}\). Let \((\mu,k)\in\mathcal K_i\) and \(\tau=\tau_i\in(0,\frac12]\). By (3.2) \(\mathcal L(\tau)\le(1-\tau)\mathcal L(0)+\tau\mathcal L(1)\), so
\[
\mathcal L(0)\ge\frac{\mathcal L(\tau)-\tau\mathcal L(1)}{1-\tau}\ge\frac{(k-\delta')-\tau(k+\delta')}{1-\tau}\sqrt{\pi\varepsilon}=\Bigl(k-\frac{1+\tau}{1-\tau}\,\delta'\Bigr)\sqrt{\pi\varepsilon}\ge(k-3\delta')\sqrt{\pi\varepsilon}\ge(k-\delta)\sqrt{\pi\varepsilon}.\qquad\square
\]

## 8. Proof of Corollary B

**A part of the spectrum.** There are \(g\in C_c^\infty(\mathbb R)\) and an absolute constant \(k_*\in(0,1]\) with
\[
\langle g,h_{\mu,3\pi/4}\,g\rangle\le-2k_*^2\|g\|^2\qquad\text{for all }\mu\ge1.\tag{8.1}
\]
Indeed \(\int_{\mathbb R}\cos(s^2+\frac{3\pi}4)\,ds=\sqrt\pi\cos(\frac{3\pi}4+\frac\pi4)=-\sqrt\pi\) (an improper integral). Take \(g(s)=G(s/M)\) with \(0\ne G\in C_c^\infty(\mathbb R)\), \(G(0)=1\). For \(M\to\infty\) we have \(\|g'\|^2=O(\frac1M)\), and \(\int\cos(s^2+\frac{3\pi}4)|g|^2ds\to-\sqrt\pi\) by integration by parts. So for a large \(M\) the quadratic form with \(\mu=1\) is negative. Then \(\int\cos(s^2+\frac{3\pi}4)|g|^2ds<0\), and for \(\mu\ge1\) the form is at most its value for \(\mu=1\).

Let \(\alpha\) be irrational, \(1\le\mu\le2\), and \(\alpha=\frac pq+\varepsilon\) as in Section 3 (or its mirror image). The spectrum \(\Sigma\) of \(H\) does not depend on \((x,y)\), and \(\Sigma=-\Sigma\). By (3.4) with \(\tau=0\), \(\varphi_K-2\pi y\) does not depend on \(y\). So we can choose \(y\) such that \(\varphi_0=\frac{3\pi}4\). Let \(g_0(n)=g(s_{0,n})\). As in Step 2 of the proof of Lemma 4 (Riemann sums, and (3.5) for \(V'_{0,0}\)), the quotient \(\langle g_0,(L+V)g_0\rangle/(\pi\varepsilon\|g_0\|^2)\) differs from \(\langle g,h_{\mu,3\pi/4}g\rangle/\|g\|^2\) by a quantity that tends to zero for \(\eta\to0\), uniformly in all other parameters. So for \(\eta\le\eta_2\) with an absolute constant \(\eta_2>0\) the spectrum of \(L+V\) meets \((-\infty,-\frac32\pi\varepsilon k_*^2]\), and by symmetry
\[
\Sigma\cap(-\infty,-2-\omega)\ne\emptyset,\qquad\Sigma\cap(2+\omega,\infty)\ne\emptyset,\qquad\omega:=\pi\varepsilon k_*^2 .\tag{8.2}
\]

**An upper bound for the spectrum.** There is an absolute constant \(k_1>k_*\) such that for \(1\le\mu\le2\) and small \(\eta\) the spectrum of \(L+V\) lies in \([-\pi\varepsilon k_1^2,\infty)\). To see this let \(\chi_K\) be as in the proof of Lemma 5. For \(f\in\ell^2(\mathbb Z)\)
\[
\langle f,(L+V)f\rangle=\sum_K\langle\chi_Kf,(L+\zeta_KV)\chi_Kf\rangle-\sum_K\sum_n(D\chi_K)(n)^2\,\Re\bigl(f(n+1)\overline{f(n)}\bigr).
\]
By (3.5) and \(|V_{K,0}|\le C\varepsilon\) each term of the first sum is at least \((1-C\sqrt\eta)\|D\chi_Kf\|^2-C\varepsilon\|\chi_Kf\|^2\), and the last sum is at most \(C(q\varepsilon)^2\|f\|^2=C\eta\varepsilon\|f\|^2\).

**Conclusion.** Let \(\eta_0\) be the minimum of \(\frac1{16}\), \(\eta_2\), the constant in the last paragraph, and the constant of Theorem A for \(\mu_1=2\), \(k_0=k_*\), this \(k_1\), and \(\delta=\frac{k_*}2\). This is an absolute constant. Let \(\alpha\) be irrational, let \(\frac pq\) be a reduced fraction with \(q^2|\alpha-\frac pq|\le\eta_0\), let \(1\le\mu\le2\), and let \(\lambda=\pi\mu\sqrt q\,|\alpha-\frac pq|\). Then \(\lambda\in\Lambda^+(\alpha)\) with \(\omega=\pi|\alpha-\frac pq|k_*^2\): (i) is (8.2). For \(2+\omega\le|E|\le2+\pi\varepsilon k_1^2\) Theorem A gives \(L_{\alpha,\lambda}(E)\ge\frac{k_*}2\sqrt{\pi\varepsilon}>0\). For \(|E|>2+\pi\varepsilon k_1^2\) the energy \(E\) is not in the spectrum, so \(L_{\alpha,\lambda}(E)>0\). (This is well known: the resolvent decays exponentially by the Combes–Thomas estimate, and the second half of the proof of Lemma 6 applies.) So we have
\[
\Bigl\{\pi\mu\sqrt q\,\bigl|\alpha-\tfrac pq\bigr|:\ 1\le\mu\le2\Bigr\}\subset\Lambda^+(\alpha)\qquad\text{if } q^2\bigl|\alpha-\tfrac pq\bigr|\le\eta_0 .\tag{8.3}
\]

(a) Let \(\frac{p_n}{q_n}\) be the convergents and \(a_n\) the partial quotients of \(\alpha\), \(\varepsilon_n=|\alpha-\frac{p_n}{q_n}|\in(\frac1{2q_nq_{n+1}},\frac1{q_nq_{n+1}})\), \(\mathcal N=\{n\ge1:a_{n+1}\ge\frac1{\eta_0}\}\). For \(n\in\mathcal N\) we have \(q_n^2\varepsilon_n<\eta_0\), so \(J_n=\{\pi\mu\sqrt{q_n}\varepsilon_n:1<\mu<2\}\subset\Lambda^+(\alpha)\), and \(J_n\subset(0,2\pi\eta_0q_n^{-3/2})\). If \(\mathcal N\) is infinite, these intervals converge to \(0\).

(b) The elements of \(J_n\) lie between \(\frac\pi{2\sqrt{q_n}q_{n+1}}\) and \(\frac{2\pi}{\sqrt{q_n}q_{n+1}}\). Let \(n<m\) be in \(\mathcal N\). Then \(q_m\ge q_{n+1}\) and \(q_{m+1}\ge\frac1{\eta_0}q_{n+1}\), so the elements of \(J_m\) are smaller than \(2\pi\eta_0q_{n+1}^{-3/2}<\frac\pi2q_{n+1}^{-3/2}\), and those of \(J_n\) are larger. So the \(J_n\) are disjoint. \(J_n\subset(t,1)\) if \(q_{n+1}\le t^{-2/3}\), and \(\int_{J_n}\frac{d\lambda}\lambda=\log2\). So \(\int_{\Lambda^+(\alpha)\cap(t,1)}\frac{d\lambda}\lambda\ge\log2\cdot\#\{n\in\mathcal N:q_{n+1}\le t^{-2/3}\}\). For almost every \(\alpha\) the set \(\mathcal N\) has a positive density that does not depend on \(\alpha\), and \(\frac1n\log q_n\) is bounded for large \(n\) by an absolute constant, by Birkhoff's theorem for the Gauss map. This proves (b).

(c) Let \(\lambda>0\) be small, \(Q=(\pi\eta_0/\lambda)^{2/3}\). Consider all reduced fractions with \(0<p<q\), \(\frac Q2<q\le Q\), and \(\alpha=\frac pq\pm\frac\lambda{\pi\mu\sqrt q}\), \(1<\mu<2\). Then \(q^2|\alpha-\frac pq|\le\frac{\lambda Q^{3/2}}\pi=\eta_0\), so \(\lambda\in\Lambda^+(\alpha)\) if \(\alpha\) is irrational. For each fraction these are two intervals of length \(\frac\lambda{2\pi\sqrt q}\ge\frac\lambda{2\pi\sqrt Q}\) within distance \(\frac{\eta_0}{q^2}<\frac{4\eta_0}{Q^2}\le\frac1{4Q^2}\) of the fraction, so they are disjoint for different fractions. There are \((\frac9{4\pi^2}+o(1))Q^2\ge\frac{Q^2}5\) fractions. The total measure is at least \(\frac{Q^2}5\cdot2\cdot\frac\lambda{2\pi\sqrt Q}=\frac{\eta_0}5\).

(d) This is the theorem of Ishii and Pastur: the skew-shift with irrational \(\alpha\) is ergodic, and for almost every \((x,y)\) the absolutely continuous parts of the spectral measures of \(H\) give no mass to a Borel set on which the exponent is positive almost everywhere.

(e) The proof of [N, Theorem 1] (last section, with \(\mu\) in the compact set \(\mathcal M\) of [N]) gives intervals \(I_j\), \(j\ge2\), around the energies \(-2-\pi\varepsilon k_j^2\), with numbers \(k_2>k_3>\dots\) that do not depend on \(\varepsilon,q\) and that are bounded from below for \(\mu\in\mathcal M\), for each \(j\). If \(\eta\) is smaller than a number that depends only on \(j\), then \(I_2,\dots,I_j\) contain no spectrum, and there is spectrum below \(I_2\) and between \(I_i\) and \(I_{i+1}\) for \(2\le i<j\), because the integrated density of states takes different positive values in them. Let \(N\) be given, and let \(\eta\) be so small that this holds for \(j=N+2\). The \(N\) gaps that contain \(I_2,\dots,I_{N+1}\) lie below \(I_{N+2}\), because there is spectrum between \(I_{N+1}\) and \(I_{N+2}\). So they lie below \(-2-\pi\varepsilon\kappa_N^2\) with \(\kappa_N:=\inf_{\mu\in\mathcal M}k_{N+2}>0\). We apply Theorem A with \(\mu_1=5\), \(k_0=\kappa_N\), \(\delta=\frac{\kappa_N}2\) and a number \(k_1\) as above for \(\mu\le5\), put \(E_N=-2-\pi\varepsilon\kappa_N^2\), and proceed as in (a). This part uses the unrefereed note [N]; it is not used anywhere else. \(\square\)

## 9. Sanity checks (floating point, no part of the proof)

`edges/lyap.c`, `edges/lyapc.c`, output `edges/out.txt` (random phase, \(2\cdot10^7\) to \(10^8\) steps). The table shows \(L_{\alpha,\lambda}(E)/\sqrt{\pi\varepsilon}\) at \(|E|=2+\pi\varepsilon k^2\). Theorem A says that this tends to \(k\) for \(\eta\to0\).

| \(p/q\), \(\mu\), \(\eta\) | \(k=0.1\) | \(0.2\) | \(0.3\) | \(0.5\) | \(1.0\) | \(1.6\) |
|---|---|---|---|---|---|---|
| \(0/1\), 4, \(1.4\cdot10^{-3}\) | 0.057 | 0.160 | 0.256 | 0.457 | 0.950 | 1.565 |
| \(0/1\), 4, \(1.4\cdot10^{-4}\) | 0.085 | 0.188 | 0.286 | 0.487 | 0.984 | 1.589 |
| \(0/1\), 4, \(1.4\cdot10^{-5}\) | 0.095 | 0.196 | 0.296 | 0.496 | 0.995 | 1.597 |
| \(2/5\), 2, \(1.4\cdot10^{-4}\) | 0.096 | 0.194 | 0.296 | 0.496 | 0.993 | 1.598 |

The difference to \(k\) is of the order \(\sqrt\eta\). For \(\mu=4\) the lowest eigenvalues of \(h_{4,\varphi}\) fill the bands \([-2.93,-0.077]\), \([-1.03,-0.0425]\), \([-0.0332,-0.0007]\) when \(\varphi\) varies (floating point, `papers/ancillary/p192-many-gaps/model_eigenvalues_out.txt`). So for small \(\eta\) the energies with \(k=0.1,\,0.3,\,0.5,\,1.0,\,1.6\) are near the spectrum of \(H\), and \(k=0.2\) is in a gap. For the complex phase \(\tau\in\{0.05,0.1,0.25,0.5,1\}\) the values are between \(k-0.006\) and \(k+0.004\) in all cases that were computed, increasing and convex in \(\tau\) within the accuracy of the computation. This agrees with Lemma 1 and Lemma 6.

Other checks. (1) \(\lambda=0\): \(L=\operatorname{arcosh}(1+\frac{\pi\varepsilon k^2}2)=k\sqrt{\pi\varepsilon}(1+O(\varepsilon))\). (2) Thouless formula: \(L(E)-L_0(E)=\int\log|E-E'|\,d(\mathcal N-\mathcal N_0)(E')\). The integrated density of states changes near \(-2\) by \(O(q\varepsilon)=O(\sqrt\eta\sqrt\varepsilon)\) (a bounded number of eigenvalues per cell) and the logarithm varies by \(O(1)\) over the relevant energies, so \(L-L_0=O(\sqrt\eta\sqrt\varepsilon)\) for most energies is what one expects. The content of Theorem A is that there is no exceptional energy.

## 10. The places of [SG] that are used

| Here | Place in [SG] | What is used |
|---|---|---|
| (3.3), (3.4) | Section 3, (3.3) to (3.5) (Gauss sums, stationary points) | the decomposition of \(e(\theta_n)\), \(\lvert\beta_K\rvert=q^{-1/2}\), step \(\ell\) of the points \(c_K\); no assumption on \(\mu\) |
| (3.5) | Lemma 9 and Lemma 10 (Section 4) | the statements; \(\mu\) enters only through upper bounds for \(\lambda\) and \(\lvert V_K\rvert\) |
| (3.6) | proof of Lemma 9, (4.1) to (4.3); proof of Lemma 10 | bounds for \(a_j\), the primitive \(P\), its mean square on blocks of length \(q\) |
| Lemmas 4, 5 | Lemma 11 and Section 5.2 | the same method, but the proofs are complete here, because the operators are not self-adjoint and have weights |
| Corollary B | Section 6 | the same counting of frequencies and couplings; proofs complete here |

The computer-assisted part of [SG] (Section 2) is not used.

## 11. Known, new, open

**The question.** P185 (Bourgain, Discrete Contin. Dyn. Syst. 10 (2004)) asks for \(L>0\) and localization for the skew-shift operator for all \(\lambda>0\); item (i) of Bourgain's book, p. 114 (quoted in [SG]): "If \(\lambda\ne0\), then \(L(E)>0\) for all energies". Han, Lemm and Schlag state it as Conjecture 1.1 and write "So far, however, there has been little concrete evidence for Conjecture 1.1" [HLS, Introduction].

**Known** (read at the cited place unless it is said otherwise):
- \(L\ge\log\frac\lambda2\) (Herman), so \(L>0\) for \(\lambda>2\) [HLS, Introduction].
- J. Bourgain, *Positive Lyapounov exponents for most energies*, Lecture Notes in Math. 1745 (2000), 37–66, as quoted in H. Krüger, arXiv:0905.1791 (I have not read the paper itself, only its abstract): for small \(\lambda\) and \(|\alpha|<\varepsilon(\lambda)\), \(L(E)>0\) for all \(E\in[-2,2]\) outside a set whose measure tends to \(0\) for \(\lambda\to0\). This is a statement for frequencies near \(0\) (depending on \(\lambda\)), with an exceptional set of energies.
- H. Krüger, *Asymptotic of gaps at small coupling and applications of the skew-shift Schrödinger operator*, DCDS Suppl. 2011, 874–880 (read, Sections 1 to 3; proceedings, refereed as far as I know): for \(p\) prime, \(\lambda\) small depending on \(p\), and \(\alpha\to\frac{2a}p\) with fixed \(\lambda\), the measure of the energies with \(L=0\) tends to \(0\) in intervals of length of order \(\lambda/\sqrt p\) around \(2\cos\frac{\pi l}p\). He notes: "A second drawback of the methods of this paper is that it does not imply that the Lyapunov exponent is positive in the energy region described by (1.4)."
- J. Bourgain, *On the spectrum of lattice Schrödinger operators with deterministic potential*, J. Anal. Math. 87 (2002), 37–75, Theorem 2 (first two pages read): for every \(\lambda>0\) there is a set of frequencies \(\omega\) of positive measure for which the operator with the potential \(\lambda\cos(\frac{n(n-1)}2\omega)\) has some point spectrum whose closure has positive measure. The frequencies are small, and their measure tends to \(0\) for \(\lambda\to0\) (R. Han, M. Lemm, W. Schlag, Ergodic Theory Dynam. Systems 40 (2020), 2788–2853, Introduction). In part II (J. Anal. Math. 88 (2002), p. 221) he describes a similar method, in which the exponent is positive on an interval of energies outside of a "tiny set".
- H. Krüger, *On positive Lyapunov exponent for the skew-shift potential*, preprint, April 2010, not published (TeX in the web archive of his page at Rice University), Theorem 1.1, potential \(2\lambda\cos(2\pi\alpha n^2)\): for given \(\delta,\tau>0\) and small \(\lambda\) there is an \(\alpha_0(\lambda)>0\) such that for every irrational \(\alpha\in(0,\alpha_0(\lambda))\) one has \(L(E)\ge\gamma_0\lambda^2\) for all \(E\in[-2+\delta,-\delta]\cup[\delta,2-\delta]\) outside a set of measure at most \(\tau\).
- C. Wang, *Anderson localization for the skew-shift Schrödinger operators with arbitrary coupling*, Commun. Math. Res. (2026), doi:10.4208/cmr.2026-0041 (refereed; proof not checked by us), Theorem 1.1, for potentials \(\lambda f\) with a class of functions \(f\) that contains the cosine: for every \(\lambda>0\) and a set of frequencies of positive measure the exponent is bounded from below by a positive number on a short interval of energies that ends at \(\lambda\|f\|_\infty+2\), outside an exceptional set of small measure, and there is localization in a part of this interval of positive measure. In the proof the frequencies lie in \([N_0^{-3},2N_0^{-3}]\), where \(N_0\) is large depending on \(\lambda\).
- H. Krüger, arXiv:1206.1362 (unpublished): positivity at small coupling for a modified model. (Its Theorem 1.1 is false for \(r=2\), see `CONSTRUCTOR.md` in this folder.)
- A search on arXiv on 22 December 2026 ("skew-shift" with "Lyapunov" or "Schrodinger" in the abstract) gave no other result at small coupling. Wang, Peng, Piao, arXiv:2606.23316 (abstract read, unrefereed), treat large coupling.

**New, as far as I know:** Theorem A (positivity without exceptional energies, with the asymptotic value, near \(\pm2\), uniformly in the denominator \(q\)); positivity at all energies \(|E|\ge2+\omega\), and so on a non-empty part of the spectrum, for almost every frequency and arbitrarily small couplings (Corollary B(a), (b)), and for every small \(\lambda\) for a set of frequencies whose measure is bounded from below independently of \(\lambda\) (Corollary B(c)); absence of absolutely continuous spectrum there (d). **Not new** is that for every small \(\lambda\) and some frequencies the exponent is positive at most energies of an interval that contains spectrum, also near an edge of the spectrum, with localization in a part of it (Bourgain 2000 and 2002, Krüger 2010, Wang 2026, see above). There the frequencies are small depending on \(\lambda\), their measure tends to \(0\) for \(\lambda\to0\), and a small set of energies is excluded.

**Open:** energies with \(|E|<2+\omega\), in particular \([-2,2]\) (the bulk of the spectrum); couplings that are not of the form \(\pi\mu\sqrt q|\alpha-\frac pq|\) with bounded \(\mu\); frequencies with small partial quotients, such as the golden mean; localization, also in the region where \(L>0\) is proved.

**Sources:** [SG], [N]: unrefereed, AI-generated. [HLS] R. Han, M. Lemm, W. Schlag, arXiv:1807.00233 (TeX read: Introduction), J. Spectr. Theory 10 (2020), refereed. Textbook facts without a special source: subharmonicity and convexity, analytic Fredholm theorem, Combes–Thomas estimate, Ishii–Pastur theorem, Birkhoff's theorem for the Gauss map.

## 12. What this does and does not settle

It proves a part of what P185 asks for: for almost every \(\alpha\) and for arbitrarily small \(\lambda>0\) (a set of positive lower logarithmic density near \(0\)) the Lyapunov exponent is positive on a non-empty part of the spectrum, namely on all of the spectrum with \(|E|\ge2+\omega\), and there is no absolutely continuous spectrum in this region.

It does not settle P185. This part of the spectrum lies within distance \(C\varepsilon\) of \(\pm2\), where \(\varepsilon=|\alpha-\frac pq|\) is much smaller than \(\lambda\) if \(q\) is large; it carries only a small part (of the order \(q\varepsilon\)) of the integrated density of states. Nothing is proved here for \(|E|<2+\omega\) (this contains the bulk of the spectrum, and it can contain spectrum just outside of \([-2,2]\)), nothing for all small \(\lambda\) with a fixed \(\alpha\), and nothing about localization. The sheet P185 stays OPEN. For P192 it shows that gaps in the spectrum (iii) and a positive exponent (i) occur together: the failure of (iii) is not a sign of a failure of (i).

## 13. Corrections after the audit (22 December 2026, 17:16 UTC)

The audited text is the state of 16:00 UTC (sha256 `db390ca91c52260ce76c05948957f56a67a0f067893164a85d6295256ef57638`, copy in `audit-edges/`). The audit `AUDIT-2-edges.md` found no error in the proof. I entered its required fixes F1 to F6 with the exact wording of the audit: the header, the end of the proof of Corollary B(e), the items on Bourgain 2002, Krüger 2010 and Wang 2026 in Section 11, the paragraph "New, as far as I know", and the description of what stays open in Sections 11 and 12. I read the sources at the cited places: the first two pages of the three papers of Bourgain, the introduction of Krüger's preprint, Theorem 1.1 of Wang, and the introduction of Han, Lemm and Schlag (Ergodic Theory Dynam. Systems 40). The statements of Theorem A and Corollary B and the proof in Sections 3 to 8 are unchanged, except for the wording in (e).

Remarks from the optional list of the audit:

- (3.6): the bounds for \(a_0\) also hold at \(n+1\) if \(\varepsilon\) is smaller than an absolute constant. In the proof of Theorem A, \(\eta_0\) is so small that Lemma 1 (which uses \(\eta\le\frac1{32}\)) and Lemma 5 hold.
- \(\Lambda^+(\alpha)\) is Lebesgue measurable: \(L\) is upper semicontinuous in \((\lambda,E)\), \(\omega\) can be taken rational, and projections of Borel sets are measurable. For (b) and (c) one only needs the explicit unions of intervals in the proof.
- The constants \(\eta_0,c,c',\lambda_0\) are not explicit and very small. The proof gives \(c'=\eta_0/5\), and \(c\) is of the order of \(\eta_0\). The auditor estimates that \(\eta_0\) is about \(10^{-6}\) or smaller (rough estimate, no proof).
- The sentence of Han, Lemm and Schlag "So far, however, there has been little concrete evidence for Conjecture 1.1" goes on with a mention of Bourgain's Theorem 2 and of a preprint of Krüger on a modified model.
