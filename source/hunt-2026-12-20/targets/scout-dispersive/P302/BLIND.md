# P302 (dependence of the Schroedinger propagator on L^p potentials, tori): blind reconstruction

Reconstructed by an independent AI worker on a separate machine from the statement of Theorems 1, 2 and 3 alone (it did not open the repository and used no literature), received 22 December 2026, 09:08 UTC. Verdict: **RECONSTRUCTED**. Theorem 4 and Corollary 5 were not part of the statement; they are covered by the hostile audit only. Text as received.

# Blind reconstruction: RECONSTRUCTED

All three theorems are proved, and the statement is true as given. I had to fix one reading: for unbounded \(V\) in Theorem 2, \(H_0+V\) means the form sum, which Lemma 4 shows exists.

I kept to the rules: I did not open any files in the repository, search the web, use any literature, or commit or post anything. The same text is in `/tmp/BLIND.md`.

**Route**
- **Theorem 1.** Take an eigenfunction with huge \(L^{2p'}\) norm and its dual potential \(W\ge0\), so that \(P_EWP_E\) has an eigenvalue \(\ge n^2/2\). Since \(H_0\) has integer spectrum, averaging shows that coupling \(s\) and time \(\tau/s\) give \(e^{-i\tau D}\). The scaling \(V=\frac1nW(Nx)\) turns this long time into a time \(\le2\pi/n\) at no \(L^p\) cost. A bounded background costs only \(O(t)\).
- **Theorem 2.** A dyadic decomposition of the resolvent plus Riesz–Thorin gives a weighted resolvent bound with decay \(\eta^{-\theta}\). Plancherel in time turns it into a retarded \(L^2_tL^2_x\) bound with small factor \(\tau^\theta\). Then absorb and apply Duhamel.
- **Theorem 3.** Use Cauchy–Schwarz over energies in an arithmetic progression, with no circle method. For even \(d\), all rational points \(2\pi b/M\) with \(|b|^2\equiv0\) contribute, giving a factor of about \(1+1/\ell\) for each prime \(\ell\mid M\).

---

## 0. Statement (verbatim)

NOTATION. T^d = R^d/(2 pi Z)^d with the normalized measure; H_0 = -Delta; P_E = orthogonal projection of L^2(T^d) onto the eigenspace span{e^{ik.x}: k in Z^d, |k|^2 = E}, E = 0,1,2,...; U_V(t) = e^{-it(H_0+V)} for real V; || || without index is the norm of L^2(T^d) or of the bounded operators on L^2(T^d). For 1 <= p <= infinity let p' be the conjugate exponent and

K_p(d) = sup { ||f||_{L^{2p'}} : f in some eigenspace, ||f|| = 1 } = sup_E ||P_E||_{L^2 -> L^{2p'}} in [1, infinity].

THEOREM 1. Let d >= 1, 1 <= p < infinity and K_p(d) = infinity. Then there are V_n in C^infty(T^d), V_n >= 0, with ||V_n||_{L^p} -> 0 and sup_{0<t<T} ||U_{V_n}(t) - U_0(t)|| -> 2 for every T > 0. The same holds at every bounded real background potential V_0: sup_{0<t<T} ||U_{V_0+V_n}(t) - U_{V_0}(t)|| -> 2.

THEOREM 2. Let d >= 1, 1 <= p_0 < infinity and K_{p_0}(d) < infinity. Then for every p > p_0 and all R, T > 0 there is C with sup_{0<=t<=T} ||U_{V_1}(t) - U_{V_2}(t)|| <= C ||V_1 - V_2||_{L^p} for all real V_1, V_2 in L^p with ||V_i||_{L^p} <= R.

THEOREM 3. (a) K_p(d) = infinity if d >= 3 and p < d/2. (b) K_{d/2}(d) = infinity if d = 3 and if d >= 4 is even. (c) K_1(2) = infinity.

## 1. Conventions

\(e(y)=e^{2\pi i y}\); inner products are linear in the second slot; \(\|\cdot\|_r\) is the \(L^r(T^d)\) norm. Each \(\mathrm{Ran}P_E\) is finite dimensional and consists of trigonometric polynomials. For bounded real \(V\), \(H_V=H_0+V\) on \(H^2(T^d)\). For unbounded \(V\in L^p\) (only in Theorem 2) \(H_V\) is the form sum; that it exists under the hypothesis of Theorem 2 is Lemma 4. For bounded real \(V,V'\) Duhamel's formula is
\[U_V(t)-U_{V'}(t)=-i\int_0^tU_V(t-r)(V-V')U_{V'}(r)\,dr,\quad\text{hence}\quad \|U_V(t)-U_{V'}(t)\|\le|t|\,\|V-V'\|_\infty.\tag{1}\]

## 2. Proof of Theorem 1

**Lemma 1 (averaging).** Let \(W\) be bounded and real, \(w=\|W\|_\infty\), \(D=\sum_EP_EWP_E\) (bounded, self-adjoint, \(\|D\|\le w\)). For \(s>0,\ \tau\ge0\) put \(\Omega_s(\tau)=e^{i(\tau/s)H_0}e^{-i(\tau/s)(H_0+sW)}\). Then \(\|\Omega_s(\tau)-e^{-i\tau D}\|\le4\pi s\,w(1+2\tau w)\).

*Proof.* \(W(r)=e^{irH_0}We^{-irH_0}\) is strongly continuous, \(\|W(r)\|\le w\), and \(2\pi\)-periodic because \(H_0\) has integer spectrum. If \(\psi\in\mathrm{Ran}P_E\), \(\varphi\in\mathrm{Ran}P_{E'}\), then \(\langle\psi,W(r)\varphi\rangle=e^{ir(E-E')}\langle\psi,W\varphi\rangle\); so the mean of \(W(r)\) over a period is \(D\). Hence \(B(r)=\int_0^r(W(r')-D)dr'\) is \(2\pi\)-periodic and \(\|B(r)\|\le2\pi\cdot2w\) for all \(r\).

For \(\psi\in H^2\), \(\frac{d}{dr}e^{irH_0}e^{-ir(H_0+sW)}\psi=-isW(r)e^{irH_0}e^{-ir(H_0+sW)}\psi\). In integrated form this extends to all \(\psi\in L^2\), so \(\Omega_s\) is strongly \(C^1\) with \(\Omega_s'(\tau)=-iW(\tau/s)\Omega_s(\tau)\), \(\Omega_s(0)=1\). Let \(Y(\tau)=e^{i\tau D}\Omega_s(\tau)\). Then \(Y'(\tau)=-ie^{i\tau D}(W(\tau/s)-D)\Omega_s(\tau)\), and \(W(\tau/s)-D=s\frac{d}{d\tau}B(\tau/s)\). Integrating by parts,
\[Y(\tau)-1=-is\,e^{i\tau D}B(\tfrac\tau s)\Omega_s(\tau)+is\int_0^\tau\Big(e^{i\sigma D}iD\,B(\tfrac\sigma s)\Omega_s(\sigma)-i\,e^{i\sigma D}B(\tfrac\sigma s)W(\tfrac\sigma s)\Omega_s(\sigma)\Big)d\sigma .\]
So \(\|\Omega_s(\tau)-e^{-i\tau D}\|=\|Y(\tau)-1\|\le4\pi sw+s\tau(4\pi w^2+4\pi w^2)\). ∎

**Step 1 (potentials that see the large eigenfunctions).** As \(K_p(d)=\infty\), for each \(n\) there are \(E_n\) and \(f_n\in\mathrm{Ran}P_{E_n}\), \(\|f_n\|=1\), \(\kappa_n:=\|f_n\|_{2p'}\ge n\).

*Claim: there is \(W_n\in C^\infty(T^d)\), \(W_n\ge0\), \(\|W_n\|_p\le1\), \(\int W_n|f_n|^2\ge\kappa_n^2/2\).*
- If \(p>1\), let \(w_n=(|f_n|/\kappa_n)^{2(p'-1)}\), a continuous function. Since \(p(p'-1)=p'\), \(\int w_n^p=1\), and \(\int w_n|f_n|^2=\kappa_n^{-2(p'-1)}\kappa_n^{2p'}=\kappa_n^2\). Convolution with a smooth nonnegative approximate identity does not increase the \(L^p\) norm and converges uniformly, which gives \(W_n\).
- If \(p=1\), then \(\kappa_n=\max|f_n|=|f_n(x_n)|\); take \(W_n\ge0\) smooth with \(\int W_n=1\), supported where \(|f_n|^2\ge\kappa_n^2/2\) near \(x_n\).

Let \(D_n=\sum_EP_EW_nP_E\) and let \(\lambda_n\) be the largest eigenvalue of \(D_n\) on the finite dimensional invariant space \(\mathrm{Ran}P_{E_n}\). Then \(\lambda_n\ge\langle f_n,W_nf_n\rangle\ge n^2/2\).

**Step 2 (scaling turns weak coupling and long time into short time).** Put
\[\tau_n=\pi/\lambda_n,\qquad t_n=n\tau_n=n\pi/\lambda_n\le2\pi/n,\qquad V_{n,N}(x)=\tfrac1nW_n(Nx)\quad(N\in\mathbb N).\]
Then \(V_{n,N}\in C^\infty(T^d)\), \(V_{n,N}\ge0\), and \(\|V_{n,N}\|_p=\frac1n\|W_n\|_p\le\frac1n\), because \(x\mapsto Nx\) preserves the normalized measure. Let \(J_N\psi(x)=\psi(Nx)\), an isometry of \(L^2(T^d)\). On \(H^2\), with \(s=1/(nN^2)\),
\[(H_0+V_{n,N})J_N=N^2J_N(H_0+sW_n),\qquad H_0J_N=N^2J_NH_0,\]
hence \(U_{V_{n,N}}(t)J_N=J_Ne^{-iN^2t(H_0+sW_n)}\) and \(U_0(t)J_N=J_Ne^{-iN^2tH_0}\). At \(t=t_n\) we have \(N^2t_n=\tau_n/s\). Therefore
\[\|U_{V_{n,N}}(t_n)-U_0(t_n)\|\ge\|\Omega_s(\tau_n)-1\|\ge\|e^{-i\tau_nD_n}-1\|-4\pi s\|W_n\|_\infty(1+2\tau_n\|W_n\|_\infty),\]
and \(\|e^{-i\tau_nD_n}-1\|\ge|e^{-i\tau_n\lambda_n}-1|=2\). For fixed \(n\), \(s\to0\) as \(N\to\infty\). Choose \(N_n\) such that the right side is \(\ge2-\frac1n\) and set \(V_n=V_{n,N_n}\).

**Conclusion.** \(\|V_n\|_p\le1/n\), \(t_n\le2\pi/n\), \(\|U_{V_n}(t_n)-U_0(t_n)\|\ge2-1/n\). Given \(T>0\), \(t_n<T\) for large \(n\), and 2 is a trivial upper bound for the norm of a difference of unitaries; so the supremum tends to 2. If \(V_0\) is bounded and real, (1) gives \(\|U_{V_0+V_n}(t)-U_{V_n}(t)\|\le t\|V_0\|_\infty\) and \(\|U_{V_0}(t)-U_0(t)\|\le t\|V_0\|_\infty\), so
\[\|U_{V_0+V_n}(t_n)-U_{V_0}(t_n)\|\ge2-\tfrac1n-2t_n\|V_0\|_\infty\to2 .\]
The same sequence \(V_n\) thus works for all \(V_0\) and all \(T\). ∎

## 3. Proof of Theorem 2

Let \(K=K_{p_0}(d)<\infty\). For \(p=\infty\) the claim is (1) with \(C=T\). Let \(p_0<p<\infty\) and
\[\theta=1-\tfrac{p_0}{p}\in(0,1),\quad q_0=2p_0'\in(2,\infty],\quad q=2p'.\]
Then \(\frac1{q_0}=\frac12-\frac1{2p_0}\), \(\frac1q=\frac12-\frac1{2p}=\frac{1-\theta}{q_0}+\frac\theta2\), \(\frac1{q'}=\frac12+\frac1{2p}\), and Hölder gives
\[\|a\psi\|_{q'}\le\|a\|_{2p}\|\psi\| .\tag{2}\]

**Lemma 2.** If \(m:\{0,1,2,\dots\}\to\mathbb C\) has finite support, then for \(f\in L^2(T^d)\)
\[\|m(H_0)f\|_q\le\Big(K^2\sum_E|m(E)|\Big)^{1-\theta}\Big(\sup_E|m(E)|\Big)^{\theta}\|f\|_{q'} .\]
*Proof.* \(P_E\) has a trigonometric polynomial as kernel, so all operators here are defined on \(L^1\). By duality \(\|P_E\|_{q_0'\to2}=\|P_E\|_{2\to q_0}\le K\), so \(\|P_E\|_{q_0'\to q_0}=\|P_EP_E\|_{q_0'\to q_0}\le K^2\) and \(\|m(H_0)\|_{q_0'\to q_0}\le K^2\sum|m(E)|\). Also \(\|m(H_0)\|_{2\to2}\le\sup|m|\). Interpolate (Riesz–Thorin). ∎

**Lemma 3 (weighted resolvent).** Let \(C_1=(6K^2)^{1-\theta}\big(1+(1-2^{-\theta})^{-1}\big)\), \(\eta\ge1\), and let \(z=\lambda+i\eta\) with \(\lambda\in\mathbb R\), or \(z=-\eta\). For bounded real \(a_1,a_2\):
\[\|a_1(H_0-z)^{-1}a_2\|\le C_1\eta^{-\theta}\|a_1\|_{2p}\|a_2\|_{2p}.\]
*Proof.* Let \(\lambda=\mathrm{Re}\,z\). In both cases \(|E-z|\ge\max(\eta,|E-\lambda|)\) for all \(E=0,1,2,\dots\). Let \(I_0=\{E:|E-\lambda|<\eta\}\), \(I_j=\{E:2^{j-1}\eta\le|E-\lambda|<2^j\eta\}\) for \(j\ge1\), and \(m_j(E)=1_{I_j}(E)(E-z)^{-1}\). As \(2^j\eta\ge1\), \(\#I_j\le2\cdot2^j\eta+1\le3\cdot2^j\eta\). Moreover \(\sup|m_0|\le\eta^{-1}\) and \(\sup|m_j|\le2^{1-j}\eta^{-1}\) for \(j\ge1\). So \(\sum_E|m_j(E)|\le6\) for every \(j\ge0\), and Lemma 2 gives
\[\|m_0(H_0)\|_{q'\to q}\le(6K^2)^{1-\theta}\eta^{-\theta},\qquad\|m_j(H_0)\|_{q'\to q}\le(6K^2)^{1-\theta}\eta^{-\theta}2^{-(j-1)\theta}\quad(j\ge1).\]
For \(f,g\in L^2\), \(\sum_jm_j(H_0)=(H_0-z)^{-1}\) strongly on \(L^2\), and by Hölder and (2) \(|\langle g,a_1m_j(H_0)a_2f\rangle|\le\|a_1g\|_{q'}\|m_j(H_0)a_2f\|_q\le\|m_j(H_0)\|_{q'\to q}\|a_1\|_{2p}\|a_2\|_{2p}\|f\|\|g\|\). Sum over \(j\). ∎

(At \(p=p_0\) this argument only gives \(K^2\sum_E|E-z|^{-1}\), which diverges logarithmically. The room \(p>p_0\) makes the dyadic pieces summable.)

**Lemma 4 (meaning of \(H_0+V\), approximation).** Let \(V\in L^p\) be real, \(c\ge1\). Then
\[\int|V||\psi|^2\le C_1c^{-\theta}\|V\|_p\langle\psi,(H_0+c)\psi\rangle\qquad(\psi\in H^1(T^d)).\tag{3}\]
So \(V\) is form bounded with respect to \(H_0\) with bound 0 and \(H_V=H_0+V\) is well defined as a form sum with form domain \(H^1\) (KLMN). If \(V^{(n)}=V1_{\{|V|\le n\}}\), then \(U_{V^{(n)}}(t)\to U_V(t)\) strongly for every \(t\).

*Proof.* Let \(v=|V|^{1/2}\), \(\|v\|_{2p}^2=\|V\|_p\). If \(v\) is bounded, \(\|v(H_0+c)^{-1/2}\|^2=\|v(H_0+c)^{-1}v\|\le C_1c^{-\theta}\|V\|_p\) by Lemma 3 with \(z=-c\). In general apply this to \(\min(v,n)\) and use monotone convergence. This is (3).

By (3) the form \(\int V\,\overline{(H_0+c)^{-1/2}\psi}\,(H_0+c)^{-1/2}\varphi\) defines a bounded self-adjoint operator \(B_c(V)\), linear in \(V\), with \(\|B_c(V)\|\le C_1c^{-\theta}\|V\|_p\). Fix \(c\) with \(C_1c^{-\theta}\|V\|_p\le\frac12\). Then
\[(H_V+c)^{-1}=(H_0+c)^{-1/2}(1+B_c(V))^{-1}(H_0+c)^{-1/2}.\tag{4}\]
Indeed, for \(f\in L^2\) the vector \(u\) = right side applied to \(f\) lies in \(H^1\), and for \(\varphi\in H^1\) the form of \(H_V+c\) at \((\varphi,u)\) is \(\langle(H_0+c)^{1/2}\varphi,(1+B_c(V))(H_0+c)^{1/2}u\rangle=\langle\varphi,f\rangle\); so \(u\in D(H_V)\) and \((H_V+c)u=f\).

Formula (4) holds for \(V^{(n)}\) with the same \(c\), since \(\|V^{(n)}\|_p\le\|V\|_p\). As \(\|B_c(V^{(n)})-B_c(V)\|\le C_1c^{-\theta}\|V^{(n)}-V\|_p\to0\), the resolvents at \(-c\) converge in norm. All these operators are \(\ge-c\), so norm resolvent convergence gives strong convergence of the unitary groups. ∎

**Lemma 5 (free flow).** Let \(0<\tau\le1\), \(\mathcal H_\tau=L^2([0,\tau];L^2(T^d))\), \(a,a_1,a_2\) bounded and real, \((GF)(t)=\int_0^ta_1U_0(t-r)a_2F(r)\,dr\). Then
\[\|GF\|_{\mathcal H_\tau}\le eC_1\tau^\theta\|a_1\|_{2p}\|a_2\|_{2p}\|F\|_{\mathcal H_\tau},\qquad\int_0^\tau\|aU_0(t)f\|^2dt\le2eC_1\tau^\theta\|a\|_{2p}^2\|f\|^2 .\]
*Proof.* Let \(\eta=1/\tau\ge1\), extend \(F\) by 0 to \(\mathbb R\), \(F_\eta(r)=e^{-\eta r}F(r)\), \(k(t)=1_{t>0}e^{-\eta t}a_1U_0(t)a_2\). For \(0\le t\le\tau\), \((GF)(t)=e^{\eta t}(k*F_\eta)(t)\). The operator function \(k\) is strongly continuous for \(t>0\) with \(\int\|k(t)\|dt<\infty\), and
\[\hat k(\lambda)=\int e^{i\lambda t}k(t)dt=a_1\big(\eta+i(H_0-\lambda)\big)^{-1}a_2=-i\,a_1(H_0-\lambda-i\eta)^{-1}a_2 .\]
By Plancherel in \(L^2(\mathbb R;L^2(T^d))\) and Lemma 3, \(\|k*F_\eta\|\le\sup_\lambda\|\hat k(\lambda)\|\,\|F_\eta\|\le C_1\eta^{-\theta}\|a_1\|_{2p}\|a_2\|_{2p}\|F\|\). As \(e^{\eta t}\le e\) on \([0,\tau]\), the first bound follows.

For the second let \(Sf(t)=aU_0(t)f\), \(S:L^2\to\mathcal H_\tau\). Then \((SS^*F)(t)=\int_0^\tau aU_0(t-r)aF(r)dr\), so \(SS^*=G+G^*\) with \(a_1=a_2=a\), and \(\|S\|^2=\|SS^*\|\le2\|G\|\). ∎

**Proposition 6 (local smoothing for \(U_V\)).** Given \(R>0\), choose \(\tau_0\in(0,1]\) with \(L:=2eC_1\tau_0^\theta\le1/R\). For bounded real \(V\) with \(\|V\|_p\le R\), bounded real \(a\), \(f\in L^2\), \(T>0\):
\[\int_0^T\|aU_V(\pm t)f\|^2dt\le M\|a\|_{2p}^2\|f\|^2,\qquad M=4L\lceil T/\tau_0\rceil .\]
*Proof.* Let \(v=|V|^{1/2}\), \(\tilde v=\mathrm{sgn}(V)v\), so \(V=\tilde vv\) and \(\|v\|_{2p}^2=\|\tilde v\|_{2p}^2=\|V\|_p\le R\). By Duhamel, for any bounded real \(b\),
\[bU_V(t)f=bU_0(t)f-i\int_0^tbU_0(t-r)\tilde v\,[vU_V(r)f]\,dr .\]
Let \(X_b=\|bU_V(\cdot)f\|_{\mathcal H_{\tau_0}}\), finite as \(b\) is bounded. Lemma 5 gives \(X_b\le L^{1/2}\|b\|_{2p}\|f\|+\frac L2\|b\|_{2p}R^{1/2}X_v\).
- For \(b=v\): \(X_v\le(LR)^{1/2}\|f\|+\frac{LR}2X_v\), and \(LR\le1\), so \(X_v\le2(LR)^{1/2}\|f\|\).
- For \(b=a\): \(X_a\le L^{1/2}\|a\|_{2p}\|f\|(1+LR)\le2L^{1/2}\|a\|_{2p}\|f\|\).

Since \(U_V(j\tau_0+t)f=U_V(t)U_V(j\tau_0)f\) and \(\|U_V(j\tau_0)f\|=\|f\|\), summing over \(\lceil T/\tau_0\rceil\) intervals gives the claim for \(+t\). As \(V\) is real, \(U_V(-t)f=\overline{U_V(t)\bar f}\), which gives it for \(-t\). ∎

**Conclusion.** Let first \(V_1,V_2\) be bounded and real, \(\|V_i\|_p\le R\). Put \(W=V_1-V_2\), \(w=|W|^{1/2}\), \(\tilde w=\mathrm{sgn}(W)w\). By (1), for \(0\le t\le T\) and \(f,g\in L^2\),
\[|\langle g,(U_{V_1}(t)-U_{V_2}(t))f\rangle|\le\int_0^t\|wU_{V_1}(r-t)g\|\,\|\tilde wU_{V_2}(r)f\|\,dr\le M\|w\|_{2p}\|\tilde w\|_{2p}\|f\|\|g\|=M\|V_1-V_2\|_p\|f\|\|g\|\]
by Cauchy–Schwarz and Proposition 6. The constant \(M\) depends only on \(K_{p_0}(d),p_0,p,R,T\).

For general real \(V_1,V_2\in L^p\) with \(\|V_i\|_p\le R\), the truncations satisfy \(\|V_i^{(n)}\|_p\le R\), so \(\|U_{V_1^{(n)}}(t)-U_{V_2^{(n)}}(t)\|\le M\|V_1^{(n)}-V_2^{(n)}\|_p\to M\|V_1-V_2\|_p\), and by Lemma 4 the operators on the left converge strongly to \(U_{V_1}(t)-U_{V_2}(t)\). The norm is lower semicontinuous under strong limits. So Theorem 2 holds with \(C=M\). ∎

## 4. Proof of Theorem 3

**Averaging principle.** Let \(A\subset\{0,1,2,\dots\}\) be finite and \(F\) a trigonometric polynomial with frequencies in \(\{k:|k|^2\in A\}\). Then, for \(1\le p\le\infty\),
\[\|F\|_{2p'}\le\sum_{E\in A}\|P_EF\|_{2p'}\le K_p(d)\sum_{E\in A}\|P_EF\|\le K_p(d)\,|A|^{1/2}\,\|F\| .\tag{5}\]
Also, if \(F=\sum_{k\in S}e^{ik\cdot x}\) with \(S\subset\{|k|\le\sqrt X\}\) finite and \(X\ge1\), then \(|F(x)|\ge\sum_{k\in S}\cos(k\cdot x)\ge\cos(1)\,|S|\) for \(|x|\le X^{-1/2}\), so
\[\|F\|_{2p'}\ge c\,|S|\,X^{-d/(4p')},\qquad\|F\|=|S|^{1/2},\qquad c=c(d)>0.\tag{6}\]

**(c)** \(\|P_E\|_{2\to\infty}^2=\sup_x\sum_{|k|^2=E}|e^{ik\cdot x}|^2=\#\{k\in\mathbb Z^2:|k|^2=E\}\). For \(E=5^m\) the Gaussian integers \((2+i)^j(2-i)^{m-j}\), \(0\le j\le m\), have norm \(5^m\) and are distinct, by unique factorization in \(\mathbb Z[i]\) (\(2\pm i\) are non-associated primes). So \(K_1(2)^2\ge m+1\) for all \(m\). ∎

**(a)** Let \(d\ge3\), \(1\le p<d/2\). Take \(A=\{0,\dots,X\}\), \(S=\{|k|^2\le X\}\), \(|S|\ge c_dX^{d/2}\). By (5), (6),
\[K_p(d)\ge\frac{c|S|^{1/2}X^{-d/(4p')}}{(X+1)^{1/2}}\ge c'X^{\frac d4-\frac d{4p'}-\frac12}=c'X^{\frac d{4p}-\frac12}\to\infty\quad(X\to\infty).\]
∎

**(b), local sums.** Let \(\ell\) be an odd prime, \(\chi\) the Legendre symbol mod \(\ell\), \(G(a)=\sum_{r\bmod\ell}e(ar^2/\ell)\). For \(a\not\equiv0\): \(G(a)=\chi(a)G(1)\), \(G(1)^2=\chi(-1)\ell\), and \(\sum_re((ar^2+\beta r)/\ell)=e(-\overline{4a}\beta^2/\ell)G(a)\), where the bar denotes the inverse mod \(\ell\).

**(b), \(d=3\).** Here \(p=\frac32\), \(p'=3\), \(2p'=6\). The number of \(r\in\mathbb F_\ell^3\) with \(|r|^2=-1\) is
\[\frac1\ell\sum_{a}\sum_re\Big(\frac{a(|r|^2+1)}\ell\Big)=\ell^2+\frac1\ell\sum_{a\ne0}\chi(a)G(1)^3e(a/\ell)=\ell^2+\frac{G(1)^4}\ell=\ell^2+\ell .\]
Let \(M=\prod_{3\le\ell\le y}\ell\), \(A=\{0\le E\le X:E\equiv-1\bmod M\}\), \(S=\{k\in\mathbb Z^3:|k|^2\in A\}\). For fixed \(M\) and \(X\to\infty\), \(|A|\le X/M+1\), and counting lattice points in each admissible residue class mod \(M\) (Chinese remainder theorem),
\[|S|=\Big(\tfrac{4\pi}3+o(1)\Big)X^{3/2}M^{-3}\prod_{\ell|M}(\ell^2+\ell).\]
By (5), (6), \(K_{3/2}(3)\ge c|S|^{1/2}X^{-1/4}|A|^{-1/2}\). Letting \(X\to\infty\),
\[K_{3/2}(3)^2\ge c'M^{-2}\prod_{\ell|M}(\ell^2+\ell)=c'\prod_{3\le\ell\le y}\Big(1+\frac1\ell\Big)\to\infty\quad(y\to\infty).\]

**(b), \(d\ge4\) even.** Here \(p=\frac d2\), \(p'=\frac d{d-2}\); write \(\rho=2p'=\frac{2d}{d-2}\). Let \(M\) be odd and squarefree and, for \(b\in(\mathbb Z/M)^d\),
\[S_M(b)=\sum_{r\in(\mathbb Z/M)^d,\ |r|^2\equiv0}e(b\cdot r/M),\qquad\sigma_M(b)=M^{1-d}S_M(b).\]

*Step 1: \(K_{d/2}(d)^\rho\ge c\,\sigma_M(0)^{-\rho/2}\sum_b|\sigma_M(b)|^\rho\) with \(c=c(d)>0\) independent of \(M\).* Fix \(\phi\in C_c^\infty(\mathbb R^d)\), \(\phi\ge0\), \(\phi\not\equiv0\), supported in the unit ball, and let \(g(u)=\int\phi(\xi)e^{iu\cdot\xi}d\xi\); then \(|g(u)|\ge\cos(1)\int\phi\) for \(|u|\le1\). Put
\[F_X(x)=\sum_{k\in\mathbb Z^d,\ M\mid|k|^2}\phi(k/\sqrt X)e^{ik\cdot x},\qquad A=\{0\le E\le X:M\mid E\},\quad|A|\le X/M+1 .\]
Let \(X\to\infty\) with \(M\) fixed. Splitting \(k\) into residue classes mod \(M\) and using Riemann sums in each class,
\[\|F_X\|^2=X^{d/2}\Big(M^{-d}S_M(0)\int\phi^2+o(1)\Big),\qquad F_X\Big(\frac{2\pi b}M+\frac u{\sqrt X}\Big)=X^{d/2}\big(M^{-d}S_M(b)g(u)+o(1)\big)\]
uniformly in \(|u|\le1\) and \(b\). For large \(X\) the balls of radius \(X^{-1/2}\) about the points \(2\pi b/M\) are disjoint in \(T^d\), so
\[\|F_X\|_\rho^\rho\ge(2\pi)^{-d}X^{\frac{d\rho}2-\frac d2}\Big(\sum_b|M^{-d}S_M(b)|^\rho\int_{|u|\le1}|g|^\rho du+o(1)\Big).\]
By (5), \(\|F_X\|_\rho^\rho\le K_{d/2}(d)^\rho(X/M+1)^{\rho/2}\|F_X\|^\rho\), and the right side has order \(X^{\frac\rho2+\frac{d\rho}4}\). The powers of \(X\) agree, because \(\frac{d\rho}2-\frac d2-\frac\rho2-\frac{d\rho}4=\frac{\rho(d-2)}4-\frac d2=0\). Divide and let \(X\to\infty\):
\[c\sum_b|M^{-d}S_M(b)|^\rho\le K_{d/2}(d)^\rho\big(M^{-1}M^{-d}S_M(0)\big)^{\rho/2}.\]
With \(M^{-d}S_M=M^{-1}\sigma_M\) this is the claim.

*Step 2 (multiplicativity).* If \(M=M_1M_2\) with coprime factors, then \(\frac1M\equiv\frac{\overline{M_2}}{M_1}+\frac{\overline{M_1}}{M_2}\bmod1\), and \(\{|r|^2\equiv0\}\) is invariant under multiplication of \(r\) by units; so \(S_M(b)=S_{M_1}(b)S_{M_2}(b)\). As \(b\bmod M\leftrightarrow(b\bmod\ell)_{\ell|M}\) is a bijection,
\[\sigma_M(0)^{-\rho/2}\sum_b|\sigma_M(b)|^\rho=\prod_{\ell|M}\Phi_\ell,\qquad\Phi_\ell=\sigma_\ell(0)^{-\rho/2}\sum_{b\in\mathbb F_\ell^d}|\sigma_\ell(b)|^\rho .\]

*Step 3 (local factor).* Since \(d\) is even, \(G(a)^d=G(1)^d=\kappa\ell^{d/2}\) with \(\kappa=\chi(-1)^{d/2}=\pm1\). Hence
\[S_\ell(b)=\frac1\ell\sum_a\sum_re\Big(\frac{a|r|^2+b\cdot r}\ell\Big)=\ell^{d-1}1_{b=0}+\kappa\ell^{\frac d2-1}\sum_{a\ne0}e\Big(\frac{-\overline{4a}|b|^2}\ell\Big),\]
and the last sum is \(\ell-1\) if \(|b|^2\equiv0\) and \(-1\) otherwise. So
\[\sigma_\ell(0)=1+\kappa(\ell-1)\ell^{-d/2},\qquad|\sigma_\ell(b)|=(\ell-1)\ell^{-d/2}\ \text{ if }b\ne0,\ |b|^2\equiv0 .\]

*Case \(d=4\):* \(\kappa=1\), \(\rho=4\), and the term \(b=0\) alone gives \(\Phi_\ell\ge\sigma_\ell(0)^2\ge1+2(\ell-1)\ell^{-2}\ge1+\frac1\ell\).

*Case \(d\ge6\):* \(|\sigma_\ell(0)-1|\le\ell^{1-d/2}\le\ell^{-2}\). The number of \(b\ne0\) with \(|b|^2\equiv0\) is \(S_\ell(0)-1=\ell^{d-1}\sigma_\ell(0)-1\). Since \((\frac d2-1)\rho=d\), \(\big((\ell-1)\ell^{-d/2}\big)^\rho=(1-\frac1\ell)^\rho\ell^{-d}\). Therefore
\[\Phi_\ell\ge\sigma_\ell(0)^{\rho/2}+\sigma_\ell(0)^{-\rho/2}\Big(1-\frac1\ell\Big)^\rho\Big(\frac{\sigma_\ell(0)}\ell-\ell^{-d}\Big)\ge1+\frac1\ell-\frac{C_d}{\ell^2}.\]

In both cases \(\Phi_\ell\ge1+\frac1{2\ell}\) for all primes \(\ell>\ell_0(d)\). With \(M=\prod_{\ell_0<\ell\le y}\ell\), Steps 1–3 give \(K_{d/2}(d)^\rho\ge c\prod_{\ell_0<\ell\le y}(1+\frac1{2\ell})\to\infty\) as \(y\to\infty\), because \(\sum1/\ell=\infty\). ∎

## 5. Remarks

1. In Theorem 2 no extra assumption such as \(p>d/2\) is needed to define \(H_0+V\): (3) follows from \(K_{p_0}(d)<\infty\). This agrees with Theorem 3(a), which forces \(p_0\ge d/2\) when \(d\ge3\).
2. The tools are all textbook: Duhamel, Riesz–Thorin, Plancherel for Hilbert space valued functions, the KLMN theorem, quadratic Gauss sums, divergence of \(\sum1/\ell\). No paper is used or cited. The average over \(E\equiv0\) (or \(-1\)) mod \(M\) in (5) replaces asymptotics on a single sphere.
3. I ran numerical sanity checks, which are not part of the proof, and all agreed:
   - the formula for \(S_\ell(b)\), by brute force for \(d=2,4,6,8\) and small \(\ell\);
   - the count \(\ell^2+\ell\) for \(\ell\le19\);
   - the \(O(s)\) rate in Lemma 1 for truncated matrices in \(d=1\);
   - \(\|\Omega_s(\tau)-1\|\approx2\) at \(\tau=\pi/\lambda\) in \(d=2\) with \(E=65\);
   - the bound of Lemma 3 in \(d=1\);
   - the asymptotics of \(F_X(2\pi b/M)\) in Step 1 for \(d=4\), \(M=3\).

**Verdict: RECONSTRUCTED.** I know of no gaps.