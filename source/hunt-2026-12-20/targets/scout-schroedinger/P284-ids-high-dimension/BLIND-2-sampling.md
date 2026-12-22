<!-- Blind reconstruction for P284, second result (sampling functions). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-41d9b587-2daa-52c4-be88-b27f26c5d980) that saw only
the statement, not our proof; final message of 09:52 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

Statement copied: Tue Dec 22 09:28:27 AM UTC 2026 (output of `date -u`). Text finished: Tue Dec 22 09:47:05 AM UTC 2026 (output of `date -u`).

## 0. The statement (word for word)

THE STATEMENT

Setting. d >= 1. Omega is a compact metric space, (T_x), x in R^d, a continuous action of R^d on Omega (T_{x+y} = T_x T_y, the map (x, omega) -> T_x omega is continuous), mu an ergodic T-invariant Borel probability measure on Omega. V0: Omega -> R is a bounded Borel function. For a real continuous function f on Omega put
H^f_omega = -Delta + V0(T_x omega) + f(T_x omega) on L^2(R^d) (multiplication by the bounded function x -> V0(T_x omega) + f(T_x omega)),
N_f(E) = int_Omega tr( chi 1_{(-infinity,E]}(H^f_omega) chi ) dmu(omega), E in R, where chi is the indicator function of [0,1)^d.
N_f is the integrated density of states. It is finite, nondecreasing and right continuous.
X is a separable real Frechet space that is continuously embedded in C(Omega) (real continuous functions, sup norm) and dense in C(Omega).
A random series F = sum_i t_i g_i is called admissible if g_1, g_2, ... in X have a dense linear span in X, the t_i are independent real random variables, the law of each t_i is absolutely continuous with respect to Lebesgue measure, and the series converges in X almost surely.

Theorem 1. For every ergodic system as above, every d >= 1, every f_0 in X and every admissible random series F, the function N_{f_0+F} is almost surely continuous on R.

Corollary 2. The set of all f in X for which N_f is continuous on R is a dense G_delta subset of X.

Proposition 3. Let V0 = 0, Omega = T^nu = R^nu/Z^nu, T_x omega = omega + Bx with a real nu x d matrix B, and let mu be Lebesgue measure on T^nu (N_f is defined by the same formula, also when mu is not ergodic). There is a dense G_delta set of matrices B in R^{nu x d} such that for every Hoelder continuous function f on T^nu (any exponent > 0) the integrated density of states of -Delta + f(omega + Bx) is continuous on R.

## 1. Answer

Theorem 1, Corollary 2 and Proposition 3 are all **true as stated**. Complete proofs follow; nothing has to be changed. The proof uses less than is assumed: independent \(t_i\) with atomless laws suffice, and invariance of \(\mu\) suffices (Section 11).

How the proof works:

1. **Key lemma (Lemma 7).** On any line \(f+tg\) in \(C(\Omega)\), for all but countably many \(t\), every jump energy \(E\) of \(N_{f+tg}\) satisfies \(PgP=\lambda P\) with a number \(\lambda\), where \(P=1_{\{E\}}(H^{f+tg})\). Reason: the eigenprojections live in a separable Hilbert space. So for all but countably many \(t\) there are \(t_k\to t\), \(t_k\ne t\), with eigenprojections \(P_k\to P\), and \((E_k-E)P_kP=(t_k-t)P_kgP\).
2. **Rigidity (Lemma 9).** If \(Pg_iP=\lambda_iP\) for functions \(g_i\) with dense span, then for all unit vectors \(\psi\in\operatorname{Ran}P_\omega\) and almost all \(\omega\) the image of \(|\psi|^2dx\) under \(x\mapsto T_x\omega\) is one and the same measure on \(\Omega\). This image is carried by the orbit of \(\omega\). So almost all \(\omega\) with \(P_\omega\ne0\) lie on a single orbit.
3. **One orbit.** On an orbit of positive measure the potentials are periodic (Lemma 6), and Thomas' argument (Lemma 5, proved here for bounded measurable potentials in every dimension) excludes eigenvalues.
4. **Proposition 3.** The jump is upper semicontinuous in \((B,f,E)\), balls of Hoelder functions are compact in \(C(\mathbb T^\nu)\), and rational \(B\) gives periodic potentials.

## 2. Conventions and textbook facts

\(Q=[0,1)^d\), \(\chi=1_Q\), \(\chi_j=1_{Q+j}\) for \(j\in\mathbb Z^d\); the same letters denote multiplication operators on \(L^2=L^2(\mathbb R^d)\). Inner products are linear in the second entry. \(\|\cdot\|\) is the norm of \(L^2\) or the operator norm. \(\mathfrak S_2\) is the separable Hilbert space of Hilbert-Schmidt operators on \(L^2\), \(\langle A,B\rangle_2=\operatorname{tr}A^*B\). \((e_l)\) is a fixed orthonormal basis of \(L^2\).

For a bounded measurable real \(W\) on \(\mathbb R^d\), \(H(W)=-\Delta+W\) is self-adjoint on \(H^2(\mathbb R^d)\) (T7) and \(H(W)\ge-\|W\|_\infty\).

\(\mathfrak V\) is the set of bounded real Borel functions \(V\) on \(\Omega\times\mathbb R^d\); \(V_\omega=V(\omega,\cdot)\), \(H_\omega(V)=H(V_\omega)\). For \(f\in C(\Omega)\) and \(E\in\mathbb R\) the function \(V^{f,E}(\omega,x)=V_0(T_x\omega)+f(T_x\omega)-E\) is in \(\mathfrak V\) (a Borel function composed with a continuous map), and \(H_\omega(V^{f,E})=H^f_\omega-E\).

\(\mathcal K=L^2(\Omega,\mu;\mathfrak S_2)\). This Hilbert space is **separable**, because \(L^2(\Omega,\mu)\) (\(\Omega\) is compact metric) and \(\mathfrak S_2\) are separable. A family \(A=(A_\omega)\) of bounded operators is called weakly measurable if all functions \(\omega\mapsto\langle u,A_\omega v\rangle\) are measurable. If moreover \(\int\|A_\omega\chi\|_2^2\,d\mu<\infty\), then \(A\chi\) denotes the element \(\omega\mapsto A_\omega\chi\) of \(\mathcal K\). (For \(S\in\mathfrak S_2\), \(\langle S,A_\omega\chi\rangle_2=\sum_l\langle Se_l,A_\omega\chi e_l\rangle\) is measurable, so the map is measurable by Pettis' theorem.)

Covariance. Let \((U_au)(x)=u(x+a)\), and for \(g\in C(\Omega)\) let \(g_\omega\) be multiplication by \(x\mapsto g(T_x\omega)\). Since \(T_{x+a}\omega=T_x(T_a\omega)\), for **all** \(\omega\in\Omega\), \(a\in\mathbb R^d\), \(j\in\mathbb Z^d\):
\[U_aH^f_\omega U_a^*=H^f_{T_a\omega},\qquad U_ag_\omega U_a^*=g_{T_a\omega},\qquad U_j\chi_jU_j^*=\chi.\tag{C}\]
So if \(A_\omega\) is built from \(H^f_\omega\) and \(g_\omega\) by bounded Borel functional calculus, products and linear combinations, then \(U_jA_\omega\chi_jU_j^*=A_{T_j\omega}\chi\), in particular \(\|A_\omega\chi_j\|_2=\|A_{T_j\omega}\chi\|_2\).

The orbit \(O(\omega)=\{T_x\omega:x\in\mathbb R^d\}=\bigcup_n\{T_x\omega:|x|\le n\}\) is \(\sigma\)-compact, hence Borel. Two orbits are equal or disjoint.

Textbook facts (RS I = Reed-Simon, Methods of Modern Mathematical Physics I):

- (T1) RS I, Thm VIII.20(b): if \(A_k,A\) are self-adjoint and \((A_k-z)^{-1}\to(A-z)^{-1}\) strongly for all \(z\) with \(\operatorname{Im}z\ne0\), then \(\varphi(A_k)\to\varphi(A)\) strongly for every bounded continuous \(\varphi\).
- (T2) Analytic Fredholm theorem, RS I, Thm VI.14: if \(K\) is an analytic function on an open connected set \(\mathcal O\subset\mathbb C\) with values in the compact operators on a Hilbert space, then either \(1-K(z)\) is invertible for no \(z\in\mathcal O\), or it is invertible for all \(z\in\mathcal O\setminus S\), where \(S\) has no limit point in \(\mathcal O\).
- (T3) A finite Borel measure on a compact metric space is determined by the integrals of the continuous functions.
- (T4) Arzela-Ascoli: a closed, bounded, equicontinuous subset of \(C(K)\), \(K\) compact metric, is compact.
- (T5) Monotone class theorem: a vector space of bounded functions on \(\mathbb R\) that contains the constants and \(C_c(\mathbb R)\) and is closed under pointwise limits of uniformly bounded sequences contains all bounded Borel functions.
- (T6) Pettis: a weakly measurable map into a separable Banach space is measurable.
- (T7) Kato-Rellich for bounded perturbations: if \(A\) is self-adjoint and \(B\) is bounded and symmetric, then \(A+B\) is self-adjoint on \(D(A)\).

## 3. Preliminary lemmas

**Lemma 1.** Let \(W,W'\) be real measurable functions on \(\mathbb R^d\) with \(|W|,|W'|\le M\), \(p_t(x)=(4\pi t)^{-d/2}e^{-|x|^2/4t}\), \(c_d=(8\pi)^{-d/4}\).

(a) \(|e^{-tH(W)}u|\le e^{tM}e^{t\Delta}|u|\) a.e., for \(u\in L^2\), \(t\ge0\).

(b) \(\|e^{-H(W)}\chi\|_2\le c_de^{M}\). Hence \(\|\varphi(H(W))\chi\|_2\le c_de^{M}\sup_{s\ge-M}|\varphi(s)|e^{s}\) for every bounded Borel function \(\varphi\) for which the supremum is finite.

(c) If \(|W_k|\le M\) and \(W_k\to W\) a.e., then \(\|(e^{-H(W_k)}-e^{-H(W)})\chi\|_2\to0\).

*Proof.* Duhamel's formula: for \(u\in L^2\), \(t\ge0\),
\[e^{-tH(W)}u-e^{-tH(W')}u=\int_0^te^{-(t-s)H(W)}(W'-W)e^{-sH(W')}u\,ds.\tag{1}\]
For \(u\in H^2(\mathbb R^d)\) the function \(s\mapsto e^{-(t-s)H(W)}e^{-sH(W')}u\) is \(C^1\) with derivative \(e^{-(t-s)H(W)}(W-W')e^{-sH(W')}u\); integrate over \([0,t]\). Both sides of (1) are bounded in \(u\in L^2\), so (1) extends by density.

(a) Formula (1) with \((0,W)\) instead of \((W,W')\) reads \(e^{-tH(W)}=e^{t\Delta}-\int_0^te^{(t-s)\Delta}We^{-sH(W)}ds\). Iteration gives \(e^{-tH(W)}=\sum_{n\ge0}(-1)^nI_n(t)\) with \(I_0(t)=e^{t\Delta}\), \(I_{n+1}(t)=\int_0^te^{(t-s)\Delta}WI_n(s)\,ds\); the remainder after \(n\) steps has norm at most \(e^{tM}(tM)^n/n!\). \(e^{t\Delta}\) is convolution with \(p_t>0\), and \(|\int_0^t\Psi(s)ds|\le\int_0^t|\Psi(s)|ds\) a.e. for continuous \(L^2\)-valued \(\Psi\). So induction gives \(|I_n(t)u|\le\frac{(tM)^n}{n!}e^{t\Delta}|u|\). Sum over \(n\).

Domination principle: let \(A\) be a bounded operator on \(L^2\) and \(b\ge0\) measurable with \(|Au|(x)\le\int b(x,y)|u(y)|dy\) a.e. for all \(u\in L^2\), and \(\beta^2:=\int_{\mathbb R^d}\int_Qb(x,y)^2dy\,dx<\infty\). Then
\[\|A\chi\|_2\le\beta.\tag{2}\]
Let \(\Pi_n\) be the orthogonal projection onto the span of the orthonormal functions \(v_q=2^{nd/2}1_q\), where \(q\) runs through the \(2^{nd}\) dyadic cubes of side \(2^{-n}\) in \(Q\). By Cauchy-Schwarz \(\|A\Pi_n\|_2^2=\sum_q\|Av_q\|^2\le\sum_q\int\int_qb(x,y)^2dy\,dx=\beta^2\). As \(\Pi_n\to\chi\) strongly, \(\sum_{l\le L}\|A\chi e_l\|^2=\lim_n\sum_{l\le L}\|A\Pi_ne_l\|^2\le\beta^2\) for every \(L\).

(b) Use (a) and (2) with \(b(x,y)=e^Mp_1(x-y)\) and \(\int p_1^2=p_2(0)=(8\pi)^{-d/2}\). For the second statement write \(\varphi(H(W))\chi=\Phi(H(W))\,e^{-H(W)}\chi\) with \(\Phi(s)=\varphi(s)e^s\) and note \(\sigma(H(W))\subset[-M,\infty)\).

(c) By (1) with \(t=1\) and (a), \(A_k=e^{-H(W_k)}-e^{-H(W)}\) satisfies the hypothesis of (2) with
\[b_k(x,y)=e^M\int_0^1\!\!\int p_{1-s}(x-z)\,|W_k(z)-W(z)|\,p_s(z-y)\,dz\,ds\ \le\ 2Me^Mp_1(x-y).\]
For all \(x,y\) we have \(b_k(x,y)\to0\) by dominated convergence, because \(p_{1-s}(x-z)p_s(z-y)\,dz\,ds\) has total mass \(p_1(x-y)<\infty\). The majorant \(2Me^Mp_1(x-y)\) is square integrable on \(\mathbb R^d\times Q\). So \(\int\int_Qb_k^2\to0\), and (2) gives (c). \(\square\)

**Lemma 2 (measurability).** For \(V\in\mathfrak V\) and a bounded Borel function \(\varphi\) on \(\mathbb R\) the family \(\omega\mapsto\varphi(H_\omega(V))\) is weakly measurable.

*Proof.* Let \(|V|\le M\) and \(R=(-\Delta+M+1)^{-1}\). Since \(\|V_\omega R\|\le\frac M{M+1}<1\), \(r_\omega:=(H_\omega(V)+M+1)^{-1}=\sum_{n\ge0}(-1)^nR(V_\omega R)^n\) in norm. The function \(\langle u,V_\omega v\rangle=\int V(\omega,x)\bar u(x)v(x)dx\) is measurable in \(\omega\) by Fubini. Products of bounded weakly measurable families are weakly measurable: \(\langle u,A_\omega B_\omega v\rangle=\sum_l\langle u,A_\omega e_l\rangle\langle e_l,B_\omega v\rangle\). So \(r_\omega\) and all polynomials in \(r_\omega\) are weakly measurable. The map \(s\mapsto(s+M+1)^{-1}\) is a homeomorphism of \([-M,\infty)\) onto \((0,1]\), so by Weierstrass' theorem every \(\varphi\in C_c(\mathbb R)\) is, on \([-M,\infty)\supset\sigma(H_\omega(V))\), a uniform limit of polynomials in \((s+M+1)^{-1}\). This proves the claim for \(\varphi\in C_c(\mathbb R)\). The bounded Borel functions \(\varphi\) with the claimed property form a vector space that contains the constants and is closed under bounded pointwise limits (then \(\varphi_n(H_\omega)\to\varphi(H_\omega)\) strongly), so by (T5) it contains all bounded Borel functions. \(\square\)

**Lemma 3 (convergence).** Let \(V,V_k\in\mathfrak V\), \(|V|,|V_k|\le M\), and assume that for \(\mu\)-a.e. \(\omega\): \(V_k(\omega,x)\to V(\omega,x)\) for a.e. \(x\). Let \(\varphi\in C_c(\mathbb R)\). Then \(\varphi(H_\omega(V_k))\to\varphi(H_\omega(V))\) strongly for a.e. \(\omega\), and \(\varphi(H(V_k))\chi\to\varphi(H(V))\chi\) in \(\mathcal K\).

*Proof.* Fix a good \(\omega\), \(H_k=H_\omega(V_k)\), \(H=H_\omega(V)\). For \(\operatorname{Im}z\ne0\) and \(w=(H-z)^{-1}u\), \(\|(H_k-z)^{-1}u-(H-z)^{-1}u\|=\|(H_k-z)^{-1}(V_\omega-V_{k,\omega})w\|\le|\operatorname{Im}z|^{-1}\|(V_\omega-V_{k,\omega})w\|\to0\) by dominated convergence. By (T1) \(\psi(H_k)\to\psi(H)\) strongly for all \(\psi\in C_c(\mathbb R)\). Take \(\psi(s)=e^s\varphi(s)\):
\[\varphi(H_k)\chi-\varphi(H)\chi=\psi(H_k)\,(e^{-H_k}-e^{-H})\chi+(\psi(H_k)-\psi(H))\,e^{-H}\chi .\]
The first term tends to 0 in \(\mathfrak S_2\) by Lemma 1(c). So does the second: \(\sum_l\|(\psi(H_k)-\psi(H))e^{-H}\chi e_l\|^2\to0\) by dominated convergence with the summable majorant \(4\|\psi\|_\infty^2\|e^{-H}\chi e_l\|^2\). By Lemma 1(b) \(\|\varphi(H_k)\chi-\varphi(H)\chi\|_2\) is bounded by a constant that depends only on \(\varphi,M,d\); dominated convergence in \(\omega\) finishes the proof. \(\square\)

**Jumps.** For \(V\in\mathfrak V\) let \(P(V)_\omega=1_{\{0\}}(H_\omega(V))\), the orthogonal projection onto \(\ker H_\omega(V)\), and
\[m(V)=\|P(V)\chi\|_{\mathcal K}^2=\int\operatorname{tr}(\chi P(V)_\omega\chi)\,d\mu(\omega)<\infty\]
(Lemmas 1(b) and 2). Put \(m(f,E)=m(V^{f,E})\); here \(P(V^{f,E})_\omega=1_{\{E\}}(H^f_\omega)\). Let \(\varphi_n(s)=\max(0,1-n|s|)\).

**Lemma 4.**
(a) \(N_f(E)-N_f(E-0)=m(f,E)\). So \(N_f\) is continuous on \(\mathbb R\) if and only if \(m(f,E)=0\) for all \(E\), and \(\sum_{E\in I}m(f,E)<\infty\) for compact intervals \(I\).
(b) For \(V\in\mathfrak V\) and \(n\to\infty\): \(\varphi_n(H_\omega(V))\to P(V)_\omega\) strongly for every \(\omega\), and \(\varphi_n(H(V))\chi\to P(V)\chi\) in \(\mathcal K\).
(c) In the situation of Lemma 3, \(\limsup_km(V_k)\le m(V)\). In particular \(\limsup_km(f_k,E_k)\le m(f,E)\) if \(f_k\to f\) in \(C(\Omega)\) and \(E_k\to E\).

*Proof.* (a) For \(E'<E\), \(N_f(E)-N_f(E')=\int\sum_l\|1_{(E',E]}(H^f_\omega)\chi e_l\|^2d\mu\). As \(E'\uparrow E\) each term decreases to \(\|1_{\{E\}}(H^f_\omega)\chi e_l\|^2\); use dominated convergence. The rest follows because \(N_f\) is finite, nondecreasing and right continuous.
(b) \(\varphi_n\to1_{\{0\}}\) boundedly and pointwise, which gives the strong convergence. Since \(|\varphi_n-1_{\{0\}}|\le1_{[-1,1]}\), \(\|(\varphi_n(H_\omega)-P_\omega)\chi e_l\|\le\|1_{[-1,1]}(H_\omega)\chi e_l\|\), and the squares of the right-hand sides are summable over \(l\) and integrable over \(\omega\) by Lemma 1(b). Use dominated convergence.
(c) \(\varphi_n(0)=1\) gives \(P(V_k)=P(V_k)\varphi_n(H(V_k))\), so \(m(V_k)\le\|\varphi_n(H(V_k))\chi\|_{\mathcal K}^2\), which tends to \(\|\varphi_n(H(V))\chi\|^2_{\mathcal K}\) as \(k\to\infty\) by Lemma 3. Let \(n\to\infty\) and use (b). \(\square\)

## 4. Periodic potentials and orbits of positive measure

**Lemma 5 (Thomas).** Let \(a_1,\dots,a_d\) be a basis of \(\mathbb R^d\), \(\Lambda=\bigoplus\mathbb Za_i\), \(d\ge1\), and let \(W\) be a bounded measurable real function with \(W(x+a)=W(x)\) for \(a\in\Lambda\). Then \(-\Delta+W\) has no eigenvalue.

*Proof.* Let \(C=\{\sum s_ia_i:0\le s_i<1\}\), \(\Lambda^*=\{k:k\cdot a\in2\pi\mathbb Z\ \forall a\in\Lambda\}\), \(C^*\) a fundamental cell of \(\Lambda^*\), \(\mathbb T=\mathbb R^d/\Lambda\), \(L^2(\mathbb T)=L^2(C)\) with the orthonormal basis \(\epsilon_k(x)=|C|^{-1/2}e^{ik\cdot x}\), \(k\in\Lambda^*\), \(D=-i\nabla\), \(H^2(\mathbb T)=\{\sum c_k\epsilon_k:\sum(1+|k|^2)^2|c_k|^2<\infty\}\). For \(\zeta\in\mathbb C^d\) write \(\zeta^2=\sum\zeta_j^2\) and define \(h_0(\zeta)=(D+\zeta)^2\), that is \(h_0(\zeta)\epsilon_k=(k+\zeta)^2\epsilon_k\), and \(h(\zeta)=h_0(\zeta)+W\), both from \(H^2(\mathbb T)\) to \(L^2(\mathbb T)\). Fix \(E\in\mathbb R\).

*Step 1. Let \(e=a_1/|a_1|\) and \(\theta\in\mathbb R^d\). The set \(\{x\in\mathbb R:\ker(h(\theta+xe)-E)\ne0\}\) is countable.* Let \(G=(D^2+1)^{-1}\), a compact operator on \(L^2(\mathbb T)\) that maps bijectively onto \(H^2(\mathbb T)\). For \(z\in\mathbb C\),
\[(h(\theta+ze)-E)G=1-K(z),\qquad K(z)=-\big[2(\theta+ze)\cdot D+(\theta+ze)^2+W-E-1\big]G.\]
\(K(z)\) is a polynomial in \(z\) with compact coefficients, since \(G\) and all \(D_jG\) are compact and \(W\) is bounded. Moreover \(\ker(h(\theta+ze)-E)\ne0\) iff \(1-K(z)\) is not injective iff \(1-K(z)\) is not invertible (Fredholm alternative). By (T2) with \(\mathcal O=\mathbb C\) it is enough to find one \(z\in\mathbb C\) with \(\ker(h(\theta+ze)-E)=0\): then the exceptional set \(S\) has no limit point in \(\mathbb C\), so \(S\cap\mathbb R\) is countable. Choose \(x_0\in\mathbb R\) with \((\theta+x_0e)\cdot a_1=\pi\) and put \(z=x_0+iy\), \(y>0\). For \(k\in\Lambda^*\) we have \((k+\theta+x_0e)\cdot e\in(2\pi\mathbb Z+\pi)/|a_1|\), so
\[|(k+\theta+ze)^2-E|\ \ge\ |\operatorname{Im}(k+\theta+ze)^2|=2y\,|(k+\theta+x_0e)\cdot e|\ \ge\ 2\pi y/|a_1| .\]
So the symbol \((k+\theta+ze)^2-E\) has no zero \(k\in\Lambda^*\), and its modulus is at least \(|k|^2/2\) for large \(|k|\). Hence \(h_0(\theta+ze)-E\) is a bijection of \(H^2(\mathbb T)\) onto \(L^2(\mathbb T)\), and the \(L^2(\mathbb T)\)-norm of its inverse is at most \(|a_1|/(2\pi y)\). Take \(y>\|W\|_\infty|a_1|/(2\pi)\). If \((h(\theta+ze)-E)u=0\), then \(v=(h_0(\theta+ze)-E)u\) satisfies \(v=-W(h_0(\theta+ze)-E)^{-1}v\), so \(\|v\|\le\frac{\|W\|_\infty|a_1|}{2\pi y}\|v\|\), \(v=0\), \(u=0\).

*Step 2. \(\Theta=\{\theta\in\mathbb R^d:\ker(h(\theta)-E)\ne0\}\) is a closed Lebesgue null set.* As in Step 1, \(\theta\in\Theta\) iff \(1-K_\theta\) is not invertible, with \(K_\theta=-[2\theta\cdot D+\theta^2+W-E-1]G\) norm continuous in \(\theta\). So \(\Theta\) is closed. By Step 1 every line parallel to \(e\) meets \(\Theta\) in a countable set, so \(|\Theta|=0\) by Fubini.

*Step 3.* Let \(\psi\in H^2(\mathbb R^d)\) with \((-\Delta+W)\psi=E\psi\). For \(\phi\in L^2(\mathbb R^d)\) put
\[(\mathcal U\phi)(\theta,x)=\sum_{a\in\Lambda}e^{-i\theta\cdot(x+a)}\phi(x+a),\qquad(\theta,x)\in C^*\times C .\]
The functions \(\theta\mapsto e^{-i\theta\cdot a}\) are orthogonal in \(L^2(C^*)\) with squared norm \(|C^*|\). So the series converges in \(L^2(C^*\times C)\) and \(\|\mathcal U\phi\|^2=|C^*|\,\|\phi\|^2\). Since \(W\) is periodic, \(\mathcal U(W\phi)=W\,\mathcal U\phi\). For \(\phi\in C_c^\infty(\mathbb R^d)\) the function \((\mathcal U\phi)(\theta,\cdot)\) is smooth and \(\Lambda\)-periodic, and \((D_j+\theta_j)\big(e^{-i\theta\cdot y}\phi(y)\big)=e^{-i\theta\cdot y}(D_j\phi)(y)\) gives \(h_0(\theta)(\mathcal U\phi)(\theta,\cdot)=(\mathcal U(-\Delta\phi))(\theta,\cdot)\). Choose \(\phi_n\in C_c^\infty\) with \(\phi_n\to\psi\) in \(H^2(\mathbb R^d)\). Then \(\mathcal U\phi_n\to\mathcal U\psi\) and \(\mathcal U(-\Delta\phi_n)\to\mathcal U(-\Delta\psi)\) in \(L^2(C^*\times C)\), and for a subsequence also in \(L^2(C)\) for a.e. \(\theta\in C^*\). The operator \(h_0(\theta)\) is closed (it is multiplication by \(|k+\theta|^2\) in the basis \((\epsilon_k)\) on its maximal domain \(H^2(\mathbb T)\)). So for a.e. \(\theta\): \(u_\theta:=(\mathcal U\psi)(\theta,\cdot)\in H^2(\mathbb T)\) and \(h(\theta)u_\theta=(\mathcal U(-\Delta\psi+W\psi))(\theta,\cdot)=Eu_\theta\). By Step 2 \(u_\theta=0\) for a.e. \(\theta\). Hence \(\|\psi\|^2=|C^*|^{-1}\|\mathcal U\psi\|^2=0\). \(\square\)

**Lemma 6.** Let \(O\) be an orbit with \(\mu(O)>0\). Then \(1_{\{E\}}(H^f_\omega)=0\) for all \(\omega\in O\), \(f\in C(\Omega)\), \(E\in\mathbb R\). (Only invariance of \(\mu\) is used.)

*Proof.* Let \(O=O(\omega_0)\) and \(\Gamma=\{a\in\mathbb R^d:T_a\omega_0=\omega_0\}\), a subgroup of \(\mathbb R^d\). Claim: \(\Gamma\) spans \(\mathbb R^d\). Otherwise there is a unit vector \(e\perp\Gamma\). Then \(\eta(T_x\omega_0)=x\cdot e\) is a well-defined function on \(O\), because \(T_x\omega_0=T_y\omega_0\) implies \(x-y\in\Gamma\). It is Borel, because \(\{\eta\le s\}=\bigcup_n\{T_x\omega_0:|x|\le n,\ x\cdot e\le s\}\) is \(\sigma\)-compact. And \(\eta(T_{re}\omega)=\eta(\omega)+r\). So the sets \(O_k=\{k\le\eta<k+1\}=T_{ke}O_0\), \(k\in\mathbb Z\), are a partition of \(O\) into sets of equal measure. This is impossible because \(0<\mu(O)\le1\). So \(\Gamma\) contains a basis \(a_1,\dots,a_d\) of \(\mathbb R^d\) and the lattice \(\Lambda=\bigoplus\mathbb Za_i\). For \(\omega=T_y\omega_0\in O\) and \(a\in\Lambda\), \(T_{x+a}\omega=T_{x+y}T_a\omega_0=T_x\omega\). So the potential of \(H^f_\omega\) is bounded, Borel and \(\Lambda\)-periodic, and Lemma 5 applies. \(\square\)

(This covers fixed points, where \(\Gamma=\mathbb R^d\) and the potential is constant, and all periodic orbits.)

## 5. The key lemma

**Lemma 7.** Let \(f,g\in C(\Omega)\). There is a countable set \(Z\subset\mathbb R\) such that for every \(t\in\mathbb R\setminus Z\) and **every** \(E\in\mathbb R\) with \(m(f+tg,E)>0\) there is a \(\lambda\in\mathbb R\) with
\[P_\omega g_\omega P_\omega=\lambda P_\omega\quad\text{for }\mu\text{-a.e. }\omega,\qquad P_\omega=1_{\{E\}}(H^{f+tg}_\omega).\]

*Proof.* Let \(P^{t,E}_\omega=1_{\{E\}}(H^{f+tg}_\omega)\) and \(\mathcal J=\{(t,E):m(f+tg,E)>0\}\). For \((t,E)\in\mathcal J\) let \(p(t,E)=(t,P^{t,E}\chi)\in\mathcal Y:=\mathbb R\times\mathcal K\) (Lemmas 1(b) and 2). \(\mathcal Y\) is a separable metric space; let \(\mathfrak U\) be a countable base of its topology. For \(U\in\mathfrak U\) let \(S_U=\{t:\exists E,\ (t,E)\in\mathcal J,\ p(t,E)\in U\}\). Let \(Z\) be the union of those \(S_U\), \(U\in\mathfrak U\), that consist of exactly one point. \(Z\) is countable.

Let \(t\notin Z\), \((t,E)\in\mathcal J\), \(P=P^{t,E}\). If \(U\in\mathfrak U\) contains \(p(t,E)\), then \(t\in S_U\) and \(S_U\ne\{t\}\), so there is \((t',E')\in\mathcal J\) with \(t'\ne t\) and \(p(t',E')\in U\). Letting \(U\) shrink to \(p(t,E)\) we get \((t_k,E_k)\in\mathcal J\) with
\[t_k\ne t,\qquad t_k\to t,\qquad P^k\chi\to P\chi\ \text{ in }\mathcal K,\qquad P^k:=P^{t_k,E_k}.\]
By (C) and invariance of \(\mu\), \(\int\|(P^k_\omega-P_\omega)\chi_j\|_2^2\,d\mu=\|(P^k-P)\chi\|_{\mathcal K}^2\to0\) for every \(j\in\mathbb Z^d\). Passing to a subsequence (diagonal argument) we find \(\Omega_0\) with \(\mu(\Omega_0)=1\) and \(\|(P^k_\omega-P_\omega)\chi_j\|_2\to0\) for all \(j\) and all \(\omega\in\Omega_0\). As \(\|P^k_\omega-P_\omega\|\le2\) and finite sums of functions from the spaces \(\chi_jL^2\) are dense, \(P^k_\omega\to P_\omega\) strongly for \(\omega\in\Omega_0\).

Let \(\omega\in\Omega_0\), \(\psi\in\operatorname{Ran}P_\omega\), \(\psi'\in\operatorname{Ran}P^k_\omega\). Both are in \(H^2(\mathbb R^d)\), the common domain, so
\[(t_k-t)\langle\psi',g_\omega\psi\rangle=\langle H^{f+t_kg}_\omega\psi',\psi\rangle-\langle\psi',H^{f+tg}_\omega\psi\rangle=(E_k-E)\langle\psi',\psi\rangle .\]
With \(\lambda_k=(E_k-E)/(t_k-t)\), a real number that does not depend on \(\omega\), this says
\[P^k_\omega g_\omega\psi=\lambda_kP^k_\omega\psi\qquad(\omega\in\Omega_0,\ \psi\in\operatorname{Ran}P_\omega).\tag{3}\]
Since \(m(f+tg,E)>0\), there are \(\omega_1\in\Omega_0\) and a unit vector \(\psi_1\in\operatorname{Ran}P_{\omega_1}\). Take the inner product of (3) for \(\omega_1,\psi_1\) with \(\psi_1\): \(\lambda_k\langle\psi_1,P^k_{\omega_1}\psi_1\rangle=\langle\psi_1,P^k_{\omega_1}g_{\omega_1}\psi_1\rangle\). Here \(\langle\psi_1,P^k_{\omega_1}\psi_1\rangle\to1\) and the right-hand side converges to \(\langle\psi_1,g_{\omega_1}\psi_1\rangle\). So \(\lambda_k\to\lambda:=\langle\psi_1,g_{\omega_1}\psi_1\rangle\in\mathbb R\). Now let \(k\to\infty\) in (3) for arbitrary \(\omega\in\Omega_0\), \(\psi\in\operatorname{Ran}P_\omega\): \(P_\omega g_\omega\psi=\lambda P_\omega\psi=\lambda\psi\). \(\square\)

## 6. Measurability of the exceptional set

For \(g\in C(\Omega)\) let \(\mathrm{Bad}(g)\) be the set of all \(f\in C(\Omega)\) for which there is an \(E\in\mathbb R\) such that \(m(f,E)>0\) and, with \(P_\omega=1_{\{E\}}(H^f_\omega)\), there is **no** \(\lambda\in\mathbb R\) with \(P_\omega g_\omega P_\omega=\lambda P_\omega\) for a.e. \(\omega\). Lemma 7 says: for all \(h,g\in C(\Omega)\) the set \(\{t\in\mathbb R:h+tg\in\mathrm{Bad}(g)\}\) is countable.

**Lemma 8.** \(\mathrm{Bad}(g)\) is a Borel subset of \(C(\Omega)\).

*Proof.* On \(C(\Omega)\times\mathbb R\) define, with \(P=1_{\{E\}}(H^f)\) and \(A_n=\varphi_n(H^f-E)\) (families in \(\omega\); \(g\) acts on \(\mathcal K\) by \((gK)_\omega=g_\omega K_\omega\)),
\[a=\|P\chi\|_{\mathcal K}^2=m(f,E),\quad b=\langle P\chi,gP\chi\rangle_{\mathcal K},\quad c=\|PgP\chi\|_{\mathcal K}^2,\]
\[a_n=\|A_n\chi\|_{\mathcal K}^2,\quad b_n=\langle A_n\chi,gA_n\chi\rangle_{\mathcal K},\quad c_n=\|A_ngA_n\chi\|_{\mathcal K}^2 .\]

(i) \(a_n,b_n,c_n\) are continuous. Let \(f_k\to f\), \(E_k\to E\), and let \(A_n^{(k)}\) belong to \((f_k,E_k)\). Then \(V^{f_k,E_k}\to V^{f,E}\) uniformly, so by Lemma 3 \(A_n^{(k)}\chi\to A_n\chi\) in \(\mathcal K\) and \(A^{(k)}_{n,\omega}\to A_{n,\omega}\) strongly for a.e. \(\omega\). This settles \(a_n\), \(b_n\). For \(c_n\) write
\(A_n^{(k)}gA_n^{(k)}\chi-A_ngA_n\chi=A_n^{(k)}g(A_n^{(k)}-A_n)\chi+(A_n^{(k)}-A_n)gA_n\chi\). The first term has norm at most \(\|g\|_\infty\|(A_n^{(k)}-A_n)\chi\|_{\mathcal K}\to0\). In the second a strongly convergent sequence acts on the fixed Hilbert-Schmidt operator \(g_\omega A_{n,\omega}\chi\), so it tends to 0 in \(\mathfrak S_2\) for a.e. \(\omega\), with majorant \(2\|g\|_\infty\|A_{n,\omega}\chi\|_2\); so it tends to 0 in \(\mathcal K\).

(ii) As \(n\to\infty\), \(a_n\to a\), \(b_n\to b\), \(c_n\to c\) pointwise. This follows from Lemma 4(b) with the same decomposition. So \(a,b,c\) are Borel, and so is \(v=ac-b^2\).

(iii) For every \(\omega\), \(\langle P_\omega\chi,g_\omega P_\omega\chi\rangle_2=\langle P_\omega\chi,P_\omega g_\omega P_\omega\chi\rangle_2\), and this number is real. So \(b=\langle P\chi,PgP\chi\rangle_{\mathcal K}\in\mathbb R\). By Cauchy-Schwarz \(v\ge0\), and if \(a>0\), then \(v=0\) iff \(PgP\chi=\lambda P\chi\) in \(\mathcal K\) for some \(\lambda\), necessarily \(\lambda=b/a\in\mathbb R\). In that case \((P_\omega g_\omega P_\omega-\lambda P_\omega)\chi=0\) for \(\omega\) in a set \(\Omega'\) of full measure. For \(\omega\in\bigcap_{j\in\mathbb Z^d}T_{-j}\Omega'\), again of full measure, (C) gives \((P_\omega g_\omega P_\omega-\lambda P_\omega)\chi_j=0\) for all \(j\), so \(P_\omega g_\omega P_\omega=\lambda P_\omega\). If \(a=0\) then \(v=0\). Therefore
\[\mathrm{Bad}(g)=\{f:\exists E\in\mathbb R,\ v(f,E)>0\}.\]

(iv) Projection. For rational \(c_0>0\) and a compact interval \(I\) with rational endpoints let \(\mathcal D(c_0,I)=\{f\in C(\Omega):\exists E\in I,\ m(f,E)\ge c_0\}\). This set is closed: if \(f_k\in\mathcal D(c_0,I)\), \(f_k\to f\), \(m(f_k,E_k)\ge c_0\), \(E_k\in I\), then along a subsequence \(E_k\to E\in I\), and \(m(f,E)\ge c_0\) by Lemma 4(c). Let \(\mathcal D_1(c_0,I)\) be the set of \(f\) for which exactly one \(E\in I\) has \(m(f,E)\ge c_0\); call it \(E_{c_0,I}(f)\). Then
\[\mathcal D_1(c_0,I)=\mathcal D(c_0,I)\setminus\bigcup_{I',I''}\big(\mathcal D(c_0,I')\cap\mathcal D(c_0,I'')\big),\]
where \(I',I''\) run through the pairs of disjoint compact subintervals of \(I\) with rational endpoints. So \(\mathcal D_1(c_0,I)\) is Borel. The function \(E_{c_0,I}\) is continuous on \(\mathcal D_1(c_0,I)\): if \(f_k\to f\) in this set, then by Lemma 4(c) every limit point \(E\in I\) of \(E_{c_0,I}(f_k)\) has \(m(f,E)\ge c_0\), so \(E=E_{c_0,I}(f)\). Hence \(\mathcal B(c_0,I)=\{f\in\mathcal D_1(c_0,I):v(f,E_{c_0,I}(f))>0\}\) is Borel. Finally \(\mathrm{Bad}(g)=\bigcup_{c_0,I}\mathcal B(c_0,I)\), a countable union. The inclusion \(\supseteq\) is clear. If \(v(f,E)>0\), then \(m(f,E)>0\); choose a rational \(c_0\in(0,m(f,E)]\). By Lemma 4(a) only finitely many \(E'\in[E-1,E+1]\) have \(m(f,E')\ge c_0\), so there is a compact interval \(I\ni E\) with rational endpoints that contains no other such \(E'\). Then \(f\in\mathcal B(c_0,I)\). \(\square\)

(Cross-check for (iv): \(\{(f,E):v(f,E)>0\}\) is a Borel set in a product of Polish spaces with countable sections \(\{E:v(f,E)>0\}\), so its projection is Borel by the Lusin-Novikov theorem, Kechris, Classical Descriptive Set Theory, Thm 18.10.)

## 7. Rigidity

**Lemma 9.** Let \(f\in C(\Omega)\), \(E\in\mathbb R\), \(P_\omega=1_{\{E\}}(H^f_\omega)\), \(m(f,E)>0\). Let \(g_1,g_2,\dots\in C(\Omega)\) have a dense linear span in \(C(\Omega)\), and suppose that for every \(i\) there is \(\lambda_i\in\mathbb R\) with \(P_\omega g_{i,\omega}P_\omega=\lambda_iP_\omega\) for a.e. \(\omega\). Then there is an orbit \(O\) with \(\mu(O)>0\) such that \(P_\omega=0\) for a.e. \(\omega\notin O\).

*Proof.* Let \(\Omega_1\) be the set of full measure on which \(P_\omega g_{i,\omega}P_\omega=\lambda_iP_\omega\) holds for all \(i\), and \(\Omega_2=\{\omega\in\Omega_1:P_\omega\ne0\}\). This set is measurable (Lemma 2), and \(\mu(\Omega_2)>0\) because \(m(f,E)>0\). For \(\omega\in\Omega_2\) choose any unit vector \(\psi\in\operatorname{Ran}P_\omega\) and let \(\nu_\omega\) be the image of the probability measure \(|\psi(x)|^2dx\) under the continuous map \(x\mapsto T_x\omega\). For every \(i\)
\[\int g_i\,d\nu_\omega=\int g_i(T_x\omega)|\psi(x)|^2dx=\langle\psi,P_\omega g_{i,\omega}P_\omega\psi\rangle=\lambda_i .\]
So for \(\omega,\omega'\in\Omega_2\) the probability measures \(\nu_\omega\) and \(\nu_{\omega'}\) have the same integrals over all \(g_i\), hence over all of \(C(\Omega)\), and \(\nu_\omega=\nu_{\omega'}\) by (T3). But \(\nu_\omega(O(\omega))=1\) and \(\nu_{\omega'}(O(\omega'))=1\). So \(O(\omega)\cap O(\omega')\ne\emptyset\), that is \(O(\omega)=O(\omega')\). So \(\Omega_2\) is contained in one orbit \(O\), and \(\mu(O)\ge\mu(\Omega_2)>0\). (No measurable choice of \(\psi\) is needed, because only two points \(\omega,\omega'\) are compared at a time.) \(\square\)

**Proposition 10 (deterministic form).** Let \(g_1,g_2,\dots\in C(\Omega)\) have a dense linear span in \(C(\Omega)\). If \(f\in C(\Omega)\setminus\bigcup_i\mathrm{Bad}(g_i)\), then \(N_f\) is continuous on \(\mathbb R\).

*Proof.* Suppose \(m(f,E)>0\) for some \(E\). Since \(f\notin\mathrm{Bad}(g_i)\) for all \(i\), the hypotheses of Lemma 9 hold. So \(P_\omega=0\) for a.e. \(\omega\) outside an orbit \(O\) with \(\mu(O)>0\). By Lemma 6 \(P_\omega=0\) for all \(\omega\in O\). So \(P_\omega=0\) a.e. and \(m(f,E)=0\), a contradiction. Now use Lemma 4(a). \(\square\)

## 8. Proof of Theorem 1

The set \(\mathcal G=\{f\in C(\Omega):N_f\text{ continuous}\}\) equals \(\bigcap_{n\ge1}\big(C(\Omega)\setminus\mathcal D(1/n,[-n,n])\big)\) by Lemma 4(a), so it is a \(G_\delta\) in \(C(\Omega)\), in particular Borel.

Let \(F=\sum t_ig_i\) be admissible on a probability space with probability \(\mathbb P\), let \(\pi_i\) be the law of \(t_i\), and \(f_0\in X\). The embedding \(X\to C(\Omega)\) is linear and continuous, so the series converges a.s. in \(C(\Omega)\) as well. Fix \(i\). Let \(F=\lim_n\sum_{l\le n}t_lg_l\) and \(F^{(i)}=\lim_n\sum_{l\le n,\,l\ne i}t_lg_l\) in \(C(\Omega)\) where the limits exist and 0 elsewhere. These are Borel random variables with values in the separable Banach space \(C(\Omega)\), \(F=t_ig_i+F^{(i)}\) a.s., and \(F^{(i)}\) is measurable with respect to \(\sigma(t_l:l\ne i)\), so it is independent of \(t_i\). Let \(\rho_i\) be its law. Since \(\mathbb R\) and \(C(\Omega)\) are second countable, the Borel \(\sigma\)-field of \(\mathbb R\times C(\Omega)\) is the product \(\sigma\)-field. So \(\{(t,h):f_0+h+tg_i\in\mathrm{Bad}(g_i)\}\) is product measurable by Lemma 8, and by Tonelli
\[\mathbb P\big(f_0+F\in\mathrm{Bad}(g_i)\big)=\int_{C(\Omega)}\pi_i\big(\{t:(f_0+h)+tg_i\in\mathrm{Bad}(g_i)\}\big)\,d\rho_i(h)=0 ,\]
because by Lemma 7 the set in braces is countable for **every** \(h\in C(\Omega)\), and \(\pi_i\) is absolutely continuous, so it has no atoms.

Hence almost surely \(f_0+F\notin\bigcup_i\mathrm{Bad}(g_i)\). The span of \((g_i)\) is dense in \(X\), the embedding is continuous and \(X\) is dense in \(C(\Omega)\); so the span is dense in \(C(\Omega)\). By Proposition 10 \(N_{f_0+F}\) is continuous on \(\mathbb R\) almost surely. \(\blacksquare\)

## 9. Proof of Corollary 2

*\(G_\delta\).* The set in question is the preimage of the \(G_\delta\) set \(\mathcal G\subset C(\Omega)\) under the continuous embedding \(X\to C(\Omega)\).

*Dense.* Let \(p_1\le p_2\le\dots\) be seminorms that define the topology of \(X\), \((h_i)\) a dense sequence in \(X\), and \(g_i=2^{-i}(1+p_i(h_i))^{-1}h_i\). The span of \((g_i)\) contains all \(h_i\), so it is dense. For \(i\ge n\), \(p_n(g_i)\le p_i(g_i)\le2^{-i}\). So \(\sum_it_ig_i\) converges absolutely in \(X\) whenever all \(|t_i|\le1\). Let \(t_i\) be independent and uniformly distributed on \([0,1]\), \(F=\sum t_ig_i\). For every \(k\in\mathbb N\), \(\frac1kF=\sum\frac{t_i}kg_i\) is admissible. Let \(f_0\in X\). By Theorem 1 there is a realization for which \(N_{f_0+F/k}\) is continuous for all \(k\in\mathbb N\) at once. For it \(f_0+\frac1kF\to f_0\) in \(X\). \(\blacksquare\)

## 10. Proof of Proposition 3

For \(B\in\mathbb R^{\nu\times d}\), \(f\in C(\mathbb T^\nu)\), \(E\in\mathbb R\) let \(m(B,f,E)=m(V)\) for \(V(\omega,x)=f(\omega+Bx)-E\), with \(\Omega=\mathbb T^\nu\) and \(\mu\) Lebesgue measure. By Lemma 4(a) this is the jump at \(E\) of the integrated density of states of \(-\Delta+f(\omega+Bx)\). (Lemmas 1 to 4 use neither ergodicity nor invariance of \(\mu\).) For \(j\in\mathbb N\) let
\[\mathcal F_j=\{f\in C(\mathbb T^\nu):\|f\|_\infty\le j,\ |f(\omega)-f(\omega')|\le j\operatorname{dist}(\omega,\omega')^{1/j}\ \forall\omega,\omega'\},\]
\[\mathcal N_j=\{B:\exists f\in\mathcal F_j,\ \exists E\in[-j,j],\ m(B,f,E)\ge1/j\},\qquad\mathcal B=\mathbb R^{\nu\times d}\setminus\bigcup_{j\ge1}\mathcal N_j .\]

*(i) \(\mathcal N_j\) is closed, so \(\mathcal B\) is a \(G_\delta\).* Let \(B_k\in\mathcal N_j\), \(B_k\to B\), with \(f_k\in\mathcal F_j\), \(E_k\in[-j,j]\), \(m(B_k,f_k,E_k)\ge1/j\). \(\mathcal F_j\) is compact in \(C(\mathbb T^\nu)\) by (T4). So along a subsequence \(f_k\to f\in\mathcal F_j\) uniformly and \(E_k\to E\in[-j,j]\). Then \(V_k(\omega,x)=f_k(\omega+B_kx)-E_k\to f(\omega+Bx)-E\) for all \((\omega,x)\), and \(|V_k|\le2j\). By Lemma 4(c) \(m(B,f,E)\ge\limsup_km(B_k,f_k,E_k)\ge1/j\), so \(B\in\mathcal N_j\).

*(ii) If \(B\in\mathcal B\), then the integrated density of states is continuous for every Hoelder continuous \(f\).* Let \(|f(\omega)-f(\omega')|\le L\operatorname{dist}(\omega,\omega')^\alpha\) with \(\alpha>0\), let \(E\in\mathbb R\), and let \(\delta\ge1\) be an upper bound for the diameter of \(\mathbb T^\nu\). For \(1/j\le\alpha\) we have \(\operatorname{dist}^\alpha=\operatorname{dist}^{1/j}\operatorname{dist}^{\alpha-1/j}\le\delta^\alpha\operatorname{dist}^{1/j}\). So \(f\in\mathcal F_j\) and \(|E|\le j\) for all large \(j\). \(B\notin\mathcal N_j\) gives \(m(B,f,E)<1/j\) for all large \(j\). So \(m(B,f,E)=0\).

*(iii) \(\mathcal B\) is dense: it contains \(\mathbb Q^{\nu\times d}\).* Let \(B=\frac1qA\) with \(q\in\mathbb N\), \(A\in\mathbb Z^{\nu\times d}\). For \(n\in\mathbb Z^d\), \(\omega+B(x+qn)=\omega+Bx+An=\omega+Bx\) in \(\mathbb T^\nu\). So \(x\mapsto f(\omega+Bx)\) is bounded, continuous and \(q\mathbb Z^d\)-periodic for every \(f\in C(\mathbb T^\nu)\) and every \(\omega\). By Lemma 5 no \(-\Delta+f(\omega+Bx)\) has an eigenvalue, so \(m(B,f,E)=0\) for all \(f\in C(\mathbb T^\nu)\) and all \(E\).

So \(\mathcal B\) is a dense \(G_\delta\) set with the required property; it does not depend on \(f\). \(\blacksquare\)

The proposition is not only about periodic potentials: \(\{B:B^{T}k\ne0\ \forall k\in\mathbb Z^\nu\setminus\{0\}\}\) (the ergodic flows) is also a dense \(G_\delta\), so by Baire \(\mathcal B\) contains a dense \(G_\delta\) set of matrices with ergodic flow.

## 11. Remarks (not needed for the proofs)

- Absolute continuity of the laws was used only as "no atoms". Also \(f_0\in C(\Omega)\) and \(g_i\in C(\Omega)\) with dense span in \(C(\Omega)\) would do.
- Ergodicity was never used. Theorem 1 and Corollary 2 hold for every invariant Borel probability measure \(\mu\).
- In the aperiodic part (Lemmas 7 to 9) the Laplacian enters only through covariance and the local Hilbert-Schmidt bounds of Lemma 1. Only on orbits of positive measure is Thomas' argument needed.
- The theorem says nothing about an individual \(f\). Along a single line the jump can persist for all \(t\), when \(PgP=\lambda P\) (see the lattice example \(g_A\) below).

## 12. Numerical sanity check on a lattice analogue (2 cores, under 2 minutes)

Lieb lattice with \(L\times L\) cells, sites \(A(n)=n\), \(B(n)=n+(\frac12,0)\), \(C(n)=n+(0,\frac12)\), nearest neighbour hopping 1, open boundary. The clean operator \(H_0\) has a flat band: the eigenvalue 0 has density 1/3 per site. Potential \(f(\omega+\mathsf Bx)\) at the site \(x\), \(f\in C(\mathbb T^2)\), \(\mathsf B=\begin{pmatrix}\sqrt2-1&\sqrt3/7\\\sqrt5/11&(\sqrt5-1)/2\end{pmatrix}\). Random series (truncated): \(t_0+\sum_k2^{-|k|_1}(t_k\cos2\pi k\cdot\omega+t_k'\sin2\pi k\cdot\omega)\), \(k\in\mathbb Z^2\) with \(0<|k|_\infty\le3\), one of each pair \(\pm k\), all \(t_k,t'_k\) independent and uniform on \([-1,1]\). \(g_A=\cos2\pi\omega_1\) on the \(A\) sites and 0 on the \(B\), \(C\) sites. \(J(\delta)=\max_E\#\{\text{eigenvalues in }[E-\delta,E+\delta]\}/\#\text{sites}\). Results for \(L=28\) (2352 sites, one eigenvalue counts 0.0004); \(L=12\) and \(L=20\) look the same.

| potential | \(\delta=10^{-1}\) | \(10^{-2}\) | \(10^{-3}\) | \(10^{-4}\) | \(10^{-6}\) |
|---|---|---|---|---|---|
| \(f=0\) | 0.3346 | 0.3333 | 0.3333 | 0.3333 | 0.3333 |
| \(1.0\,g_A\) and \(0.37\,g_A\) | 0.3346 | 0.3333 | 0.3333 | 0.3333 | 0.3333 |
| random series on \(\mathbb T^2\) | 0.0838 | 0.0123 | 0.0026 | 0.0009 | 0.0009 |
| random series on \(\mathbb T^2\times\{A,B,C\}\) | 0.0629 | 0.0119 | 0.0021 | 0.0009 | 0.0004 |
| 0.1 times the random series on \(\mathbb T^2\) | 0.3342 | 0.0782 | 0.0128 | 0.0021 | 0.0004 |

Maximum over 8 further seeds at \(L=20\) (1200 sites, one eigenvalue counts 0.0008), same \(\delta\): for the random series \(F\): 0.1308, 0.0183, 0.0050, 0.0017, 0.0008. For \(f_0+0.1F\) with \(f_0=g_A\), where \(f_0\) alone gives 0.3333 at every \(\delta\le10^{-2}\): 0.3342, 0.1283, 0.0183, 0.0042, 0.0008.

Mechanism of Lemma 7 at \(t=0\), \(L=14\), \(P\) = projection onto \(\ker H_0\), dimension 196. For \(g_A\): \(PgP=0\) up to rounding, and the jump persists for all \(t\). For \(g=\cos2\pi\omega_1\) on all sites: the spectrum of \(PgP\) on \(\operatorname{Ran}P\) spreads over \([-0.868,0.873]\), and at \(t=10^{-4}\) the 196 eigenvalues of \(H_0+tg\) closest to 0, divided by \(t\), agree with the eigenvalues of \(PgP\) up to \(10^{-8}\), so the jump splits. This agrees with Lemma 7 and Theorem 1. A finite volume cannot prove continuity; this is an illustration, not part of the proof.

## 13. Second reading as a hostile referee

I read Sections 2 to 10 once more line by line and tried to break them. Points checked:

1. *Exceptional \(t\) (Lemma 7).* \(Z\) depends on \(f,g\), not on \(E\). It comes from a countable base of \(\mathbb R\times\mathcal K\); no measurable, continuous or Lipschitz choice \(t\mapsto E(t)\) is used, and \(\mathcal J\) may be uncountable. For \(t\notin Z\) the conclusion holds for all jump energies at once.
2. *\(\lambda\) does not depend on \(\omega\).* \(\lambda_k\) is a quotient of numbers. One \(\omega_1\) with \(P_{\omega_1}\ne0\) gives its convergence, and (3) transfers the limit to all \(\omega\in\Omega_0\). Lemma 9 needs exactly this.
3. *Fubini (Theorem 1).* It needs \(\mathrm{Bad}(g_i)\) Borel (Lemma 8) and countable \(t\)-sections for every \(h\in C(\Omega)\), not only for almost every \(h\) (Lemma 7). Independence is used only between \(t_i\) and \((t_l)_{l\ne i}\).
4. *Null sets in \(\omega\).* Covariance (C) holds for every \(\omega\). All exceptional sets are countable unions over \(k,j,i\). Lemma 9 compares two fixed points of \(\Omega_2\), so no measurable selection of eigenfunctions is hidden there.
5. *Actions with periods.* Lemma 9 uses only that different orbits are disjoint, not freeness. Null orbits with non-trivial stabilizers (for example one coordinate acting trivially) are covered by Lemma 9, orbits of positive measure by Lemma 6, including fixed points and \(\mu\) a point mass.
6. *Thomas' argument (Lemma 5).* Textbook versions often assume conditions on the Fourier coefficients of \(W\). To avoid this the proof is written out for bounded measurable \(W\), every lattice and every \(d\ge1\). The critical bound \(|\operatorname{Im}(k+\theta+ze)^2|\ge2\pi y/|a_1|\) is uniform in \(k\in\Lambda^*\) because \(e\) is parallel to the lattice vector \(a_1\).
7. *\(V_0\) only bounded and Borel.* \(V_0\) is never approximated; only \(f,E,t,B\) vary. \((\omega,x)\mapsto V_0(T_x\omega)\) is Borel because \((x,\omega)\mapsto T_x\omega\) is continuous.
8. *Traces and domains.* All traces are squared norms in \(\mathcal K\); cyclicity of a trace per unit volume is not used. All operators have the domain \(H^2(\mathbb R^d)\), so the identity before (3) is legitimate.
9. *Semicontinuity.* Closedness of \(\mathcal D(c_0,I)\) and \(\mathcal N_j\) needs compactness in \(E\) and in \(f\): \(I\) and \([-j,j]\) are compact, \(\mathcal F_j\) is compact. \(C(\mathbb T^\nu)\) is not \(\sigma\)-compact, so this proof of Proposition 3 does not extend to all continuous \(f\).
10. *Quantifiers in Proposition 3.* \(\mathcal B\) is fixed before \(f\). The union over \(j\) exhausts all exponents, all Hoelder constants and all energies. \(\nu<d\) is allowed.
11. *Does the argument prove too much?* Two models with jumps for every \(f\): \(\Omega\) a point and \(H_0=0\) on a lattice, or \(\Omega\) a point and the Landau Hamiltonian (constant magnetic field, Landau levels). In both, \(\mu\) sits on one orbit, so Lemma 9 is consistent with the jumps, and the only step that is not available is Lemma 5, as it must be. For matrices \(\operatorname{diag}(t,-t)\), \(g=\operatorname{diag}(1,-1)\), the argument of Lemma 7 gives \(Z=\{0\}\), which is correct.
12. *Corrected in this reading:* a symbol used twice in Lemma 1 and in (T2), the imprecise phrase "real part" in Step 1 of Lemma 5, the growth of the symbol there, exact wording of (T4) to (T7), and the description of the random series in Section 12. I found no mathematical gap.

## 14. Verdicts

- Theorem 1: **RECONSTRUCTED** (true as stated, complete proof, all d, all ergodic systems including fixed points and periodic orbits, V0 bounded Borel).
- Corollary 2: **RECONSTRUCTED** (true as stated, complete proof).
- Proposition 3: **RECONSTRUCTED** (true as stated, complete proof).
