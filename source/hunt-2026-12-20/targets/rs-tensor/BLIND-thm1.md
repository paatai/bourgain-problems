<!-- Independent blind reconstruction of P372 Theorem 1 (cloud worker bc-d6cdeb88, 22 December 2026). The worker saw only the statement. Text as delivered. -->

# BLIND reconstruction

## Statement (verbatim, as received)

Saved at: 2026-12-22 04:48:41 UTC

> Definitions. (T, m) is a probability space, L_p = L_p(T, m), and ||.||_inf is the essential supremum. Scalars are complex. (eps_n) are independent uniform signs and E_eps is the average over them. For functions f, g on T put <f, g> = integral of f g dm (bilinear, no complex conjugate). A finite family (psi_n)_{n<=N} in L_inf is Rademacher-Sidon (RS) with constant alpha if for all complex a_1..a_N:
>     sum |a_n| <= alpha * E_eps || sum eps_n a_n psi_n ||_inf.
> For functions f, g, h on T, (f tensor g tensor h)(s,t,u) = f(s) g(t) h(u) on (T^3, m x m x m).
>
> STATEMENT. For every alpha >= 1 and C >= 1 there is a constant K = K(alpha, C) such that the following holds for every probability space (T, m), every N, and all psi_1..psi_N, phi_1..phi_N in L_inf(T, m) satisfying
>   (1) ||phi_n||_inf <= 1 for every n;
>   (2) <phi_n, psi_k> = 1 if n = k and 0 if n != k;
>   (3) ||psi_n||_inf <= C for every n;
>   (4) (psi_n)_{n<=N} is RS with constant alpha.
> Then for all complex a_1..a_N:
>     sum_{k<=N} |a_k| <= K * || sum_{k<=N} a_k psi_k tensor psi_k tensor psi_k ||_{L_inf(T^3)}.
> (So in particular: for a uniformly bounded orthonormal system, Rademacher-Sidon implies that the system (psi_k tensor psi_k tensor psi_k) is Sidon with a constant independent of N; take phi_k = conj(psi_k)/M and rescale.)
>
> Background you may use: G. Pisier, Math. Res. Lett. 24 (2017) 893-932 (arXiv:1602.02430), proved the analogous statement with FOUR tensor factors (his Theorem 2.7); see also his note arXiv:1704.02969 and the survey arXiv:1607.01053. The statement above is the three-factor version, which is not in those papers.

---

## Verdict: RECONSTRUCTED

The statement is true, with \(K(\alpha,C)=32\,\alpha^4C^3\). A complete proof follows. It uses only the Hahn-Banach theorem, Fubini's theorem and finite Riesz products on \(\{-1,1\}^N\).

## 0. Conventions

- \(\Omega=\{-1,1\}^N\) carries the uniform probability, and \(\mathbb E_\varepsilon\) is the average over \(\varepsilon\in\Omega\). For \(A\subset\{1,\dots,N\}\) put \(w_A(\varepsilon)=\prod_{n\in A}\varepsilon_n\), with \(w_\emptyset=1\). These \(2^N\) real functions are orthonormal in the \(2^N\)-dimensional space \(L_2(\Omega)\). Hence for every \(h:\Omega\to\mathbb C\), writing \(\hat h(A)=\mathbb E_\varepsilon[w_A(\varepsilon)h(\varepsilon)]\), we have \(\sum_A|\hat h(A)|^2=\mathbb E_\varepsilon|h(\varepsilon)|^2\) (Parseval).
- \(L_\infty=L_\infty(T,m)\), and \(L_\infty^*\) is its Banach dual. I never claim that an element of \(L_\infty^*\) is given by a function.
- Fix measurable representatives, defined everywhere, with \(|\phi_n|\le 1\) and \(|\psi_n|\le C\) at every point of \(T\). This only changes the functions on null sets, so it affects neither the hypotheses nor the conclusion.
- Fix \(a_1,\dots,a_N\in\mathbb C\). Put \(f=\sum_k a_k\,\psi_k\otimes\psi_k\otimes\psi_k\), \(\|f\|_\infty=\|f\|_{L_\infty(T^3)}\) and \(S=\sum_k|a_k|\).

## 1. What RS gives by duality

**Lemma 1.** There are functionals \(\xi_\varepsilon\in L_\infty^*\) \((\varepsilon\in\Omega)\) such that \(\|\xi_\varepsilon\|\le\alpha\) for every \(\varepsilon\), and
\[\mathbb E_\varepsilon[\varepsilon_n\,\xi_\varepsilon(\psi_n)]=1\qquad\text{for every } n\le N.\]

*Proof.* Let \(X\) be the space of all functions \(F:\Omega\to L_\infty\), with norm \(\|F\|_X=\mathbb E_\varepsilon\|F(\varepsilon)\|_\infty\). Let \(e_n\in X\) be \(e_n(\varepsilon)=\varepsilon_n\psi_n\). By (4), for all complex \(b_1,\dots,b_N\),
\[\Big|\sum_n b_n\Big|\le\sum_n|b_n|\le\alpha\,\Big\|\sum_n b_ne_n\Big\|_X .\]
The second inequality shows that the \(e_n\) are linearly independent. So \(\sum_n b_ne_n\mapsto\sum_n b_n\) is a well-defined linear functional of norm at most \(\alpha\) on \(\mathrm{span}(e_n)\). By Hahn-Banach it extends to a linear functional \(\ell\) on \(X\) with \(|\ell(F)|\le\alpha\|F\|_X\).

For \(\varepsilon\in\Omega\) and \(g\in L_\infty\) let \(F_{\varepsilon,g}\in X\) take the value \(2^Ng\) at \(\varepsilon\) and \(0\) elsewhere, so \(\|F_{\varepsilon,g}\|_X=\|g\|_\infty\). Put \(\xi_\varepsilon(g)=\ell(F_{\varepsilon,g})\). This is linear in \(g\), and \(|\xi_\varepsilon(g)|\le\alpha\|g\|_\infty\). Since \(F=2^{-N}\sum_\varepsilon F_{\varepsilon,F(\varepsilon)}\), we get \(\ell(F)=\mathbb E_\varepsilon[\xi_\varepsilon(F(\varepsilon))]\) for every \(F\in X\). Taking \(F=e_n\) gives \(1=\ell(e_n)=\mathbb E_\varepsilon[\varepsilon_n\xi_\varepsilon(\psi_n)]\). ∎

Nothing is known about the cross terms \(\mathbb E_\varepsilon[\varepsilon_n\xi_\varepsilon(\psi_k)]\) with \(n\ne k\). The functions \(\phi_n\) will remove them in Section 4.

## 2. Two functionals acting on two variables

**Lemma 2.** Let \(\mu,\nu\in L_\infty^*\), let \(p_1,\dots,p_J,q_1,\dots,q_J\) be bounded measurable functions on \(T\), and let \(G(t,u)=\sum_j p_j(t)q_j(u)\). Then
\[\Big|\sum_j\mu(p_j)\,\nu(q_j)\Big|\le\|\mu\|\,\|\nu\|\,\|G\|_{L_\infty(T^2)} .\]

*Proof.* By Fubini, for almost every \(u\) we have \(|G(t,u)|\le\|G\|_{L_\infty(T^2)}\) for almost every \(t\). For such \(u\), linearity of \(\mu\) gives \(\sum_j\mu(p_j)q_j(u)=\mu(G(\cdot,u))\), so \(\big|\sum_j\mu(p_j)q_j(u)\big|\le\|\mu\|\,\|G\|_{L_\infty(T^2)}\). Thus \(q=\sum_j\mu(p_j)q_j\) satisfies \(\|q\|_\infty\le\|\mu\|\,\|G\|_{L_\infty(T^2)}\), and \(\big|\sum_j\mu(p_j)\nu(q_j)\big|=|\nu(q)|\le\|\nu\|\,\|q\|_\infty\). ∎

## 3. Riesz products

Let \(0<\delta<1\), and let \(c=(c_1,\dots,c_N)\in\mathbb C^N\) with \(|c_n|\le1\) for all \(n\). Write \(x_n=\operatorname{Re}c_n\) and \(y_n=\operatorname{Im}c_n\); both lie in \([-1,1]\). For \(\varepsilon,\varepsilon'\in\Omega\) put
\[R_c(\varepsilon,\varepsilon')=\frac1\delta\Big(\prod_{n\le N}(1+\delta x_n\varepsilon_n\varepsilon_n')-1\Big)+\frac i\delta\Big(\prod_{n\le N}(1+\delta y_n\varepsilon_n\varepsilon_n')-1\Big).\]

**Lemma 3.** With this notation:

(a) \(\mathbb E_\varepsilon\mathbb E_{\varepsilon'}|R_c(\varepsilon,\varepsilon')|\le 4/\delta\).

(b) For every \(h:\Omega\to\mathbb C\),
\[\mathbb E_\varepsilon\mathbb E_{\varepsilon'}\big[R_c(\varepsilon,\varepsilon')h(\varepsilon)h(\varepsilon')\big]=\sum_n c_n\big(\mathbb E_\varepsilon[\varepsilon_nh(\varepsilon)]\big)^2+\rho,\qquad|\rho|\le2\delta\,\mathbb E_\varepsilon|h(\varepsilon)|^2 .\]

*Proof.* Multiplying out, \(\prod_n(1+\delta x_n\varepsilon_n\varepsilon_n')=\sum_A\delta^{|A|}x_A\,w_A(\varepsilon)w_A(\varepsilon')\) with \(x_A=\prod_{n\in A}x_n\) and \(x_\emptyset=1\). The same holds with \(y\) in place of \(x\).

(a) Every factor is at least \(1-\delta>0\), so the product is positive. Its mean over \((\varepsilon,\varepsilon')\) is \(1\), because only \(A=\emptyset\) survives averaging. Hence (product \(-\,1\)) has \(L_1(\Omega\times\Omega)\)-norm at most \(2\). There are two such terms, each multiplied by \(1/\delta\).

(b) The terms \(A=\emptyset\) cancel the \(-1\)'s, so
\[R_c(\varepsilon,\varepsilon')=\sum_{A\ne\emptyset}\delta^{|A|-1}(x_A+iy_A)\,w_A(\varepsilon)w_A(\varepsilon').\]
Therefore the left side of (b) equals \(\sum_{A\ne\emptyset}\delta^{|A|-1}(x_A+iy_A)\,\hat h(A)^2\). The sets \(A=\{n\}\) contribute \(\sum_n c_n\hat h(\{n\})^2\), which is the main term. For \(|A|\ge2\) we have \(\delta^{|A|-1}\le\delta\) and \(|x_A+iy_A|\le2\), so \(|\rho|\le2\delta\sum_A|\hat h(A)|^2=2\delta\,\mathbb E_\varepsilon|h|^2\). ∎

## 4. Proof of the statement

Choose \(z_k\in\mathbb C\) with \(|z_k|=1\) and \(z_ka_k=|a_k|\). For \(s\in T\) let \(c(s)=(c_n(s))_{n\le N}\) with
\[c_n(s)=z_n\,\phi_n(s),\qquad\text{so } |c_n(s)|\le1\text{ by (1)}.\]
Let \(\xi_\varepsilon\) be as in Lemma 1, let \(\delta\in(0,1)\) (chosen at the end), and define
\[\Lambda=\int_T\mathbb E_\varepsilon\mathbb E_{\varepsilon'}\Big[R_{c(s)}(\varepsilon,\varepsilon')\sum_k a_k\,\psi_k(s)\,\xi_\varepsilon(\psi_k)\,\xi_{\varepsilon'}(\psi_k)\Big]\,dm(s).\]
For fixed \(\varepsilon,\varepsilon'\) the integrand is a bounded measurable function of \(s\), since \(R_{c(s)}(\varepsilon,\varepsilon')\) is a polynomial in the numbers \(\operatorname{Re}c_n(s),\operatorname{Im}c_n(s)\). Since \(\Omega\) is finite, \(\Lambda\) is well defined and sums and integrals may be interchanged freely.

**Upper bound for \(|\Lambda|\).** By Fubini, for almost every \(s\) the function \(f(s,\cdot,\cdot)\) has \(L_\infty(T^2)\)-norm at most \(\|f\|_\infty\). For such \(s\), and for all \(\varepsilon,\varepsilon'\), apply Lemma 2 with \(p_k=a_k\psi_k(s)\psi_k\), \(q_k=\psi_k\), \(\mu=\xi_\varepsilon\), \(\nu=\xi_{\varepsilon'}\). Here \(G=f(s,\cdot,\cdot)\), so
\[\Big|\sum_k a_k\psi_k(s)\,\xi_\varepsilon(\psi_k)\,\xi_{\varepsilon'}(\psi_k)\Big|\le\alpha^2\|f\|_\infty .\]
With Lemma 3(a) this gives
\[|\Lambda|\le\frac{4\alpha^2}{\delta}\,\|f\|_\infty.\tag{4.1}\]

**Evaluation of \(\Lambda\).** Put \(h_k(\varepsilon)=\xi_\varepsilon(\psi_k)\), so \(|h_k|\le\alpha C\) by (3), and \(\beta_{nk}=\mathbb E_\varepsilon[\varepsilon_nh_k(\varepsilon)]\). Lemma 1 says \(\beta_{kk}=1\). For every \(s\in T\) and every \(k\), Lemma 3(b) with \(c=c(s)\) and \(h=h_k\) gives
\[\mathbb E_\varepsilon\mathbb E_{\varepsilon'}\big[R_{c(s)}(\varepsilon,\varepsilon')h_k(\varepsilon)h_k(\varepsilon')\big]=\sum_n z_n\phi_n(s)\,\beta_{nk}^2+\rho_k(s),\qquad|\rho_k(s)|\le2\delta\alpha^2C^2 .\]
Here \(\rho_k\) is measurable, being a difference of measurable functions. Multiply by \(a_k\psi_k(s)\), integrate in \(s\), and sum over \(k\):
\[\Lambda=\sum_k a_k\sum_n z_n\,\langle\phi_n,\psi_k\rangle\,\beta_{nk}^2+\sum_k a_k\int_T\psi_k\,\rho_k\,dm .\]
By (2) all terms with \(n\ne k\) in the first sum vanish, whatever the \(\beta_{nk}\) are. The terms \(n=k\) give \(a_kz_k\beta_{kk}^2=|a_k|\). So the first sum is exactly \(S\). By (3) the second sum is at most \(\sum_k|a_k|\cdot C\cdot2\delta\alpha^2C^2\) in modulus. Hence
\[|\Lambda-S|\le2\delta\alpha^2C^3\,S.\tag{4.2}\]

**Conclusion.** From (4.1) and (4.2), \(S\le\frac{4\alpha^2}{\delta}\|f\|_\infty+2\delta\alpha^2C^3S\). Take \(\delta=\frac1{4\alpha^2C^3}\), which lies in \((0,\tfrac14]\) because \(\alpha,C\ge1\). Then \(S\le16\alpha^4C^3\|f\|_\infty+\tfrac12S\), and \(S<\infty\), so
\[\sum_{k\le N}|a_k|\le32\,\alpha^4C^3\,\Big\|\sum_{k\le N}a_k\,\psi_k\otimes\psi_k\otimes\psi_k\Big\|_{L_\infty(T^3)} .\]
The constant depends only on \(\alpha\) and \(C\). ∎

## 5. The orthonormal case

Let \((\psi_k)\) be orthonormal with \(\|\psi_k\|_\infty\le M\), and RS with constant \(\alpha\ge1\). Then \(M\ge\|\psi_k\|_2=1\). Put \(\phi_k=\overline{\psi_k}/M\) and \(\psi_k'=M\psi_k\). Then (1) and (2) hold for \((\phi_k,\psi_k')\), (3) holds with \(C=M^2\), and (4) holds for \((\psi_k')\) with the same \(\alpha\) because \(M\ge1\). The theorem gives
\[\sum_k|a_k|\le32\alpha^4M^6\cdot M^3\,\Big\|\sum_k a_k\,\psi_k\otimes\psi_k\otimes\psi_k\Big\|_\infty .\]

## 6. Where each hypothesis is used

- (1) makes \(|c_n(s)|\le1\), so the Riesz products are positive (Lemma 3(a)).
- (2) kills every cross term and fixes the diagonal in the evaluation of \(\Lambda\).
- (3) bounds \(h_k\) and \(\psi_k(s)\) in the error term.
- (4) is used only in Lemma 1.

## 7. Remarks (not used in the proof)

- **Relation to Pisier's four-factor theorem.** Pisier shows that \((\psi_n\otimes\psi_n)\) has a biorthogonal system dominated by Gaussians; one may take \(\phi_n\otimes\theta_n\), where \(\theta_n\) comes from RS. He then applies his two-factor theorem to \((\psi_n\otimes\psi_n)\), which uses \(\phi_n\) twice and costs four variables. The saving here is that, for fixed \(s\), the number \(\phi_n(s)\) can serve as a coefficient of the Riesz product. One copy of \(\phi_n\) then removes all the cross terms.
- **Two factors.** This argument says nothing about \(\psi_k\otimes\psi_k\). Without the variable \(s\), the cross terms \(\sum_{n\ne k}z_n\beta_{nk}^2\) are not controlled.

## 8. Process record

- Source read: the TeX source of arXiv:1602.02430, including its four-factor theorem. The sources of arXiv:1704.02969, arXiv:1607.01053 and arXiv:1504.05290 (Bourgain-Lewko) were downloaded, but I did not read them beyond their titles.
- I ran no git command, opened no GitHub page and made no web search.
- A script (`check.py`, same folder) tested the argument on random finite examples. It checked the normalisation in Lemma 1, the inequalities of Lemmas 2 and 3, and the bounds (4.1) and (4.2). It ran 450 cases with random functionals \(\xi_\varepsilon\) (real and complex), plus 12 real systems with norm-optimal \(\xi_\varepsilon\) found by linear programming. All checks passed. The script only guards against algebra slips and is not part of the proof.
- Proof written up and checked by: 2026-12-22 04:54:36 UTC

===== END BLIND.md =====

VERDICT: RECONSTRUCTED

Three-sentence summary of the route. (i) RS and Hahn-Banach give functionals xi_eps on L_inf, of norm at most alpha, with E_eps[eps_n xi_eps(psi_n)] = 1 for every n. (ii) For each fixed s, a Riesz product on {-1,1}^N x {-1,1}^N with coefficients z_n phi_n(s) combines xi_eps and xi_eps' into a functional of norm at most 4 alpha^2/delta, and integrating in s against psi_k(s) kills every cross term by biorthogonality, so the functional returns sum|a_k| up to an error of 2 delta alpha^2 C^3 sum|a_k|. (iii) Taking delta = 1/(4 alpha^2 C^3) gives K = 32 alpha^4 C^3, and three factors suffice instead of Pisier's four because one copy of phi_n, used as a Riesz-product coefficient, already removes the cross terms.
