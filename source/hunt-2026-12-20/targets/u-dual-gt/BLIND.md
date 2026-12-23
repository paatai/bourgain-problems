<!-- Blind reconstruction for P032 (operators from U). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-95fcc046-6854-5d2a-a08b-28d059c66648) that saw only
the statement, not our proof; final message of 11:46 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

Output of `date -u` when the statement was copied: `Tue Dec 22 11:35:05 AM UTC 2026`

**VERDICT: RECONSTRUCTED.** All four parts (Theorem 1, Corollaries 2, 3, 4) are true. Sections 2–8 contain a complete proof. Black boxes: the Carleson–Hunt theorem, M. Riesz' theorem on the Riesz projection, Khinchine's inequality; for the corollaries also Pietsch's theorem (as quoted in the statement) and, for Corollary 3, the cotype 2 of \(L^p\), \(1\le p\le 2\). The proof gives more than was asked: in Theorem 1 the factor \(\|w\|_p^{\varepsilon}\) can be replaced by \((1+\log\|w\|_p)^{3/2}\) (Section 9, not needed for the statement).

## 0. The statement (copied word for word)

```text
Notation. T is the unit circle with the normalized Lebesgue measure m, and L^p = L^p(T,m). For an analytic function f with Taylor (Fourier) coefficients f^(k), k >= 0, let S_n f = sum_{k<=n} f^(k) z^k. U is the Banach space of all f in the disc algebra whose Taylor series converges uniformly on the circle, with the norm ||f||_U = sup_{n>=0} ||S_n f||_infty. Let N* = {0,1,2,...} united with {infinity}, the one-point compactification, and S_infinity f = f. For f in U the function (n,zeta) -> S_n f(zeta) is continuous on N* x T, so U is isometrically a subspace of C(N* x T). By Pietsch's theorem, for every 2-summing operator S from U into a Banach space Y there is a probability measure mu on N* x T with

   (1)   ||Sx||^2 <= pi_2(S)^2 * integral over N* x T of |S_n x(zeta)|^2 dmu(n,zeta)     for all x in U.

Here pi_2 is the 2-summing norm. For f in U and eta in T let f_eta(z) = f(eta z). All spaces are complex. Y always denotes a Banach space of cotype 2.

Theorem 1. Let S: U -> Y be 2-summing and let mu be a probability measure on N* x T with (1). Suppose that the image of mu under the projection (n,zeta) -> zeta has a density w in L^p(T,m) for some p with 1 < p <= infinity. Then for every eps > 0
      pi_2(S) <= C(p,eps,Y) ||w||_p^eps ||S||,
where the constant C(p,eps,Y) depends only on p, eps and Y (not on S, mu, w).

Corollary 2. Let S: U -> Y be a bounded operator with ||S(f_eta)|| = ||Sf|| for all f in U and all eta in T. Then ||Sf|| <= C(Y) ||S|| ||f||_{L^2} for all f in U. In particular S is 2-summing with pi_2(S) <= C(Y) ||S||.

Corollary 3. Let 1 <= p <= 2 and let (lambda_k), k >= 0, be a sequence of complex numbers. If for every f in U the series sum lambda_k f^(k) z^k is the Fourier series of a function in L^p, then the same is true for every f in H^2.

Corollary 4. Let S: U -> Y be any bounded operator. Then for every f in U
      ( integral over T of ||S(f_eta)||^2 dm(eta) )^{1/2} <= C(Y) ||S|| ||f||_{L^2}.
```

## 1. Idea of the proof

For \(y^*\) in the unit ball of \(Y^*\) write \(y^*(Sf)=\int f\,\overline{\Phi}\,dm\) on polynomials, with an analytic polynomial \(\Phi\). There are two bounds for \(\Phi\).

- Boundedness of \(S\) on \(U\) gives \(\Phi=\sum_n P_n\nu_n\) with measures \(\nu_n\), \(\sum\|\nu_n\|\le\|S\|\) (\(P_n\) = partial sums of the analytic part). The operator \((\nu_n)\mapsto\sum_nP_n\nu_n\) is of weak type (1,1). This follows from the \(L^2\) case of Carleson's theorem by duality and a Calderón–Zygmund decomposition.
- (1), Hölder and the Carleson–Hunt theorem give \(\|\Phi\|_{s'}\le C\,\pi_2(S)\|w\|_p^{1/2}\) with \(s=2p'<\infty\).

Interpolation between weak \(L^1\) and \(L^{s'}\) gives \(\|Sf\|\le C\|S\|^{1-s/q}(\pi_2(S)\|w\|_p^{1/2})^{s/q}\|f\|_q\) for every \(q>s\). Cotype 2 turns this into the same bound for \(\pi_2(S)\). Since \(s/q<1\), \(\pi_2(S)\) on the right is absorbed. Letting \(q\) grow makes the power of \(\|w\|_p\) as small as we like.

## 2. Conventions and quoted theorems

**Conventions.** For a complex Borel measure \(\nu\) on \(\mathbb T\) let \(\hat\nu(k)=\int\bar\zeta^{\,k}d\nu(\zeta)\), \(k\in\mathbb Z\), and let \(\|\nu\|\) be the total variation; \(g\in L^1\) is identified with \(g\,dm\). For finite \(n\ge0\) put \(P_n\nu=\sum_{k=0}^n\hat\nu(k)z^k\). \(P\) is the orthogonal projection of \(L^2\) onto \(H^2\), \(Pg=\sum_{k\ge0}\hat g(k)z^k\). For analytic \(f\), \(P_nf=S_nf\). \(\mathcal P_N=\operatorname{span}\{1,z,\dots,z^N\}\), and "polynomial" means an element of some \(\mathcal P_N\). \(F_M(\eta)=\sum_{|k|\le M}\bigl(1-\tfrac{|k|}{M+1}\bigr)\eta^k\) is the Fejér kernel; \(F_M\ge0\), \(\int F_M\,dm=1\). \(p'\) is the conjugate exponent of \(p\). \(r_1,r_2,\dots\) are independent random signs and \(\mathbb E\) is the expectation.

\(C_2(Y)\) is the cotype 2 constant of \(Y\), the least \(C\) with \((\sum_j\|y_j\|^2)^{1/2}\le C(\mathbb E\|\sum_jr_jy_j\|^2)^{1/2}\) for all finite families. \(\pi_2(S)\) is the least \(C\) with \((\sum_j\|Sx_j\|^2)^{1/2}\le C\sup\{(\sum_j|x^*(x_j)|^2)^{1/2}:\ x^*\in U^*,\ \|x^*\|\le1\}\) for all finite families in \(U\). In particular \(\|S\|\le\pi_2(S)\). (If cotype 2 is defined with another moment of \(\|\sum r_jy_j\|\), then by Kahane's inequality only the value of \(C_2(Y)\) changes.)

**Quoted theorems.**

- **(Q1) Carleson–Hunt.** Let \(1<s<\infty\). There is \(H_s<\infty\) such that \(\bigl\|\sup_{n\ge0}\bigl|\sum_{|k|\le n}\hat g(k)z^k\bigr|\bigr\|_{L^s(\mathbb T)}\le H_s\|g\|_{L^s(\mathbb T)}\) for all \(g\in L^s(\mathbb T)\). [L. Carleson, Acta Math. 116 (1966), 135–157; R. A. Hunt, On the convergence of Fourier series, in: Orthogonal Expansions and their Continuous Analogues (Edwardsville 1967), Southern Illinois Univ. Press 1968, 235–255. In exactly this form: inequality (2) in Oberlin–Seeger–Tao–Thiele–Wright, J. Eur. Math. Soc. 14 (2012), 421–464.]
- **(Q2) M. Riesz.** Let \(1<s<\infty\). There is \(R_s<\infty\) such that for every \(g\in L^s(\mathbb T)\) the series \(\sum_{k\ge0}\hat g(k)z^k\) is the Fourier series of a function \(Pg\in L^s\) with \(\|Pg\|_s\le R_s\|g\|_s\). [M. Riesz, Math. Z. 27 (1928), 218–244.]
- **(Q3) Khinchine.** Let \(2\le q<\infty\). There is \(K_q<\infty\) with \((\mathbb E|\sum_jr_ja_j|^q)^{1/q}\le K_q(\sum_j|a_j|^2)^{1/2}\) for all finite families of complex numbers. [Diestel–Jarchow–Tonge, Absolutely Summing Operators, Cambridge 1995, 1.10.]
- **(Q4)** For \(1\le p\le2\) every \(L^p\)-space has cotype 2. [G. Pisier, Martingales in Banach spaces, IHP lecture notes 2011, Prop. 4.33. Proof: \((\sum\|f_j\|_p^2)^{1/2}\le\|(\sum|f_j|^2)^{1/2}\|_p\) by Minkowski's inequality in \(\ell^{2/p}\); then use Khinchine's lower inequality pointwise.] Used only in Corollary 3.
- **(Q5) Pietsch's theorem** in the form given in the statement. Used only in Corollary 2 (hence in 3 and 4).

Besides these only textbook tools are used: Hahn–Banach, the Riesz representation of \(C(K)^*\), the closed graph theorem.

## 3. Elementary facts about \(U\)

**(3.1)** \(\|f\|_{L^s}\le\|f\|_\infty\le\|f\|_U\) for \(f\in U\), \(1\le s\le\infty\), because \(S_nf\to f\) uniformly. In particular \(f\mapsto f(\zeta)\) is a functional of norm \(\le1\) on \(U\), for each \(\zeta\in\mathbb T\).

**(3.2)** \(S_nf\to f\) in \(U\); so the polynomials are dense in \(U\). Indeed \(S_k(f-S_nf)=0\) for \(k\le n\) and \(=S_kf-S_nf\) for \(k>n\), so \(\|f-S_nf\|_U=\sup_{k>n}\|S_kf-S_nf\|_\infty\to0\).

**(3.3)** \(S_n(f_\eta)=(S_nf)_\eta\) for \(n\in\mathbb N^*\). So \(f\mapsto f_\eta\) is an isometry of \(U\). Moreover \(\eta\mapsto f_\eta\) is continuous from \(\mathbb T\) to \(U\): this is clear for polynomials, and \(\|f_\eta-f_{\eta'}\|_U\le2\|f-g\|_U+\|g_\eta-g_{\eta'}\|_U\) for polynomials \(g\).

**(3.4)** Let \(\sigma_Mf=\int f_\eta\,F_M(\eta)\,dm(\eta)=\sum_{k=0}^M\bigl(1-\tfrac k{M+1}\bigr)\hat f(k)z^k\). By (3.3) \(\|\sigma_Mf\|_U\le\|f\|_U\). Also \(\sigma_M(f_\eta)=(\sigma_Mf)_\eta\), \(\sigma_M\) has range in \(\mathcal P_M\), and \(\sigma_Mf\to f\) in \(U\) for all \(f\in U\) (clear for polynomials; then use (3.2) and \(\|\sigma_M\|\le1\)).

**(3.5)** If \(f\in\mathcal P_N\), then \(S_nf=f\) for \(n\ge N\), so \(\|f\|_U=\max_{0\le n\le N}\|S_nf\|_\infty\).

## 4. The maximal inequality and its dual form

**(4.1)** For \(1<s<\infty\) and \(g\in L^s\): \(\ \bigl\|\sup_{n\ge0}|P_ng|\bigr\|_s\le A_s\|g\|_s\), where \(A_s:=H_sR_s\).

Indeed \(P_ng=\sum_{|k|\le n}\widehat{Pg}(k)z^k\); apply (Q1) to \(Pg\) and then (Q2). Taking \(g=1\) we see \(A_s\ge1\).

**(4.2)** For \(g_0,\dots,g_N\in L^2\): \(\ \bigl\|\sum_{n=0}^NP_ng_n\bigr\|_2\le A_2\bigl\|\sum_{n=0}^N|g_n|\bigr\|_2\).

Indeed, for \(\|h\|_2\le1\), since \(P_n\) is an orthogonal projection in \(L^2\),
\[
\Bigl|\int\sum_nP_ng_n\,\bar h\,dm\Bigr|=\Bigl|\sum_n\int g_n\,\overline{P_nh}\,dm\Bigr|\le\int\sum_n|g_n|\cdot\sup_n|P_nh|\,dm\le\Bigl\|\sum_n|g_n|\Bigr\|_2A_2 .
\]

## 5. The weak type (1,1) inequality

**Lemma 1.** Let \(u_0,\dots,u_N\) be measurable functions on \(\mathbb T\) with \(|u_n|=1\), and put \(Vg=\sum_{n=0}^Nu_n\,P(g_n)\) for \(g=(g_0,\dots,g_N)\), \(g_n\in L^2\). Let \(\kappa\) be a constant with \(\|Vg\|_2\le\kappa\|\sum_n|g_n|\|_2\) for all such \(g\). Then for all continuous \(h_0,\dots,h_N\) and all \(\lambda>0\)
\[
m\{|Vh|>\lambda\}\le\frac{8\kappa^2+6}{\lambda}\int\sum_n|h_n|\,dm .
\]

*Proof.* Put \(H=\sum_n|h_n|\) and \(\alpha=\int H\,dm\). If \(\alpha=0\) then \(Vh=0\). If \(0<\lambda\le\alpha\) the right side is \(\ge1\). So let \(\lambda>\alpha\).

*Stopping arcs.* The dyadic arcs of generation \(k\) are \(\{e^{2\pi it}:j2^{-k}\le t<(j+1)2^{-k}\}\), \(0\le j<2^k\). As \(H\) is uniformly continuous, there is \(k_0\) such that \(|H(\zeta)-H(\zeta')|\le\lambda\) whenever \(\zeta,\zeta'\) lie in the same dyadic arc of generation \(k_0\). Let \(I_1,\dots,I_J\) be the maximal arcs among the (finitely many) dyadic arcs \(I\) of generations \(0,\dots,k_0\) with \(m(I)^{-1}\int_IH\,dm>\lambda\). They are disjoint. Since \(\lambda>\alpha\), \(\mathbb T\) is not one of them, so \(m(I_j)\le\frac12\), and by maximality the dyadic arc of the previous generation containing \(I_j\) has average \(\le\lambda\). Hence
\[
\lambda<\frac1{m(I_j)}\int_{I_j}H\,dm\le2\lambda .
\]
Let \(\Omega=\bigcup I_j\). Then \(m(\Omega)\le\lambda^{-1}\sum_j\int_{I_j}H\,dm\le\alpha/\lambda\). If \(\zeta\notin\Omega\), the arc of generation \(k_0\) containing \(\zeta\) has average \(\le\lambda\), so \(H(\zeta)\le2\lambda\).

*Decomposition.* Let \(g_n=h_n\) off \(\Omega\) and \(g_n=m(I_j)^{-1}\int_{I_j}h_n\,dm\) on \(I_j\). Let \(d_n=h_n-g_n\) and \(d_{n,j}=d_n1_{I_j}\). Then \(d_n=\sum_jd_{n,j}\), \(\int d_{n,j}\,dm=0\), and with \(G=\sum_n|g_n|\)
\[
G\le2\lambda\ \text{ on }\mathbb T,\qquad\int G\,dm\le\alpha,\qquad\sum_{n,j}\int|d_{n,j}|\,dm\le2\int_\Omega H\,dm\le2\alpha .
\]

*Good part.* \(m\{|Vg|>\lambda/2\}\le4\lambda^{-2}\|Vg\|_2^2\le4\lambda^{-2}\kappa^2\int G^2dm\le4\lambda^{-2}\kappa^2\cdot2\lambda\alpha=8\kappa^2\alpha/\lambda\).

*Bad part.* Let \(\xi_j\) be the centre of \(I_j\), and let \(I_j^*\) be the closed arc with centre \(\xi_j\) and measure \(2m(I_j)\). Let \(\Omega^*=\bigcup I_j^*\); \(m(\Omega^*)\le2m(\Omega)\le2\alpha/\lambda\). We use two facts.

(A) *If \(c\) is a bounded function vanishing outside an arc \(I\), then \((Pc)(\zeta)=\int_I\frac{c(\xi)}{1-\zeta\bar\xi}\,dm(\xi)\) for a.e. \(\zeta\notin\bar I\).* For \(0<r<1\), \(\sum_{k\ge0}\hat c(k)r^k\zeta^k=\int_I\frac{c(\xi)}{1-r\zeta\bar\xi}\,dm(\xi)\). As \(r\to1\) the left side tends to \(Pc\) in \(L^2\), so a.e. along a sequence \(r_i\to1\). The right side tends to \(\int_I\frac{c(\xi)}{1-\zeta\bar\xi}dm(\xi)\) for every \(\zeta\notin\bar I\) by dominated convergence, because \(|1-\zeta\bar\xi|\le|1-r\zeta\bar\xi|+(1-r)\le2|1-r\zeta\bar\xi|\).

(B) *Let \(I\) be an arc with centre \(\xi_0\), \(m(I)=\ell\le\frac12\), and \(I^*\) the closed arc with centre \(\xi_0\) and measure \(2\ell\). Then \(\int_{\mathbb T\setminus I^*}\bigl|\frac1{1-\zeta\bar\xi}-\frac1{1-\zeta\bar\xi_0}\bigr|dm(\zeta)\le\frac\pi4\) for all \(\xi\in I\).* The integrand equals \(\frac{|\xi-\xi_0|}{|\zeta-\xi|\,|\zeta-\xi_0|}\). Let \(\rho\) be the angular distance on \(\mathbb T\) (with values in \([0,\pi]\)); then \(\frac2\pi\rho(\zeta,\zeta')\le|\zeta-\zeta'|\le\rho(\zeta,\zeta')\). For \(\zeta\notin I^*\) put \(\theta=\rho(\zeta,\xi_0)>2\pi\ell\). We have \(\rho(\xi,\xi_0)\le\pi\ell<\theta/2\), so \(\rho(\zeta,\xi)\ge\theta/2\). So the integrand is \(\le\pi\ell\cdot\frac\pi\theta\cdot\frac\pi{2\theta}=\frac{\pi^3\ell}{2\theta^2}\), and the integral is \(\le\frac{2}{2\pi}\int_{2\pi\ell}^\infty\frac{\pi^3\ell}{2\theta^2}d\theta=\frac\pi4\).

By (A) and \(\int d_{n,j}\,dm=0\), for a.e. \(\zeta\notin I_j^*\) we have \(P(d_{n,j})(\zeta)=\int_{I_j}d_{n,j}(\xi)\bigl[\frac1{1-\zeta\bar\xi}-\frac1{1-\zeta\bar\xi_j}\bigr]dm(\xi)\). By (B) and Fubini, \(\int_{\mathbb T\setminus I_j^*}|P(d_{n,j})|\,dm\le\int|d_{n,j}|\,dm\). Since \(|u_n|=1\), \(|Vd|\le\sum_{n,j}|P(d_{n,j})|\) a.e., so \(\int_{\mathbb T\setminus\Omega^*}|Vd|\,dm\le2\alpha\) and \(m\{\zeta\notin\Omega^*:|Vd(\zeta)|>\lambda/2\}\le4\alpha/\lambda\).

*Sum.* As \(Vh=Vg+Vd\), \(m\{|Vh|>\lambda\}\le(8\kappa^2+2+4)\alpha/\lambda\). \(\square\)

**Lemma 2.** Let \(B:=16(1+A_2)^2+40\). For all \(N\ge0\), all complex Borel measures \(\nu_0,\dots,\nu_N\) on \(\mathbb T\) and all \(\lambda>0\), the polynomial \(\Phi=\sum_{n=0}^NP_n\nu_n\) satisfies
\[
m\{|\Phi|>\lambda\}\le\frac B\lambda\sum_{n=0}^N\|\nu_n\| .
\]

*Proof.* (a) First let \(\nu_n=h_n\,dm\) with trigonometric polynomials \(h_n\). Comparing Fourier coefficients we have for \(g\in L^2\)
\[
P_ng=Pg-z^{n+1}P(\bar z^{\,n+1}g). \tag{5.1}
\]
Let \(Vg=\sum_{n=0}^Nz^{n+1}P(g_n)\). By (5.1), applied to \(z^{n+1}g_n\), \(Vg=P\bigl(\sum_nz^{n+1}g_n\bigr)-\sum_nP_n(z^{n+1}g_n)\), so by (4.2) \(\|Vg\|_2\le(1+A_2)\|\sum_n|g_n|\|_2\). So \(V\) satisfies the hypothesis of Lemma 1 with \(\kappa=1+A_2\), and the single operator \(P\) (\(N=0\), \(u_0=1\)) satisfies it with \(\kappa=1\). By (5.1), \(\Phi=P(\sum_nh_n)-Vh'\) with \(h'_n=\bar z^{\,n+1}h_n\), \(|h_n'|=|h_n|\). With \(\alpha=\sum_n\int|h_n|dm\),
\[
m\{|\Phi|>\lambda\}\le m\{|P(\textstyle\sum h_n)|>\tfrac\lambda2\}+m\{|Vh'|>\tfrac\lambda2\}\le\frac2\lambda\bigl[14+8(1+A_2)^2+6\bigr]\alpha=\frac{B\alpha}\lambda .
\]

(b) In general let \(h_n^{(M)}=F_M*\nu_n\), a trigonometric polynomial with \(\|h^{(M)}_n\|_1\le\|\nu_n\|\) and Fourier coefficients \((1-\frac{|k|}{M+1})_+\hat\nu_n(k)\). So \(\Phi^{(M)}=\sum_nP_nh^{(M)}_n\to\Phi\) uniformly on \(\mathbb T\) as \(M\to\infty\). If \(0<\lambda'<\lambda\), then \(\{|\Phi|>\lambda\}\subset\{|\Phi^{(M)}|>\lambda'\}\) for large \(M\), so \(m\{|\Phi|>\lambda\}\le\frac B{\lambda'}\sum\|\nu_n\|\) by (a). Let \(\lambda'\to\lambda\). \(\square\)

## 6. The main inequality

**Proposition 3.** Let \(1<s<q<\infty\), let \(Y\) be any Banach space, \(S:U\to Y\) bounded, and let \(\beta\) be a constant with
\[
\|Sf\|\le\beta\|f\|_s\qquad\text{for all polynomials }f. \tag{6.1}
\]
Then, with \(c_{s,q}=\bigl(\frac{q(q-1)}{q-s}\bigr)^{1-1/q}\),
\[
\|Sf\|\le c_{s,q}\,(B\|S\|)^{1-s/q}\,(A_s\beta)^{s/q}\,\|f\|_q\qquad\text{for all }f\in U. \tag{6.2}
\]

*Proof.* We may assume \(S\ne0\); then \(\beta>0\) by (3.2). Put \(a=B\|S\|\) and \(b=A_s\beta\). Fix \(N\ge0\) and \(y^*\in Y^*\) with \(\|y^*\|\le1\). Let \(\varphi(f)=y^*(Sf)\) for \(f\in\mathcal P_N\) and \(\Phi=\sum_{k=0}^N\overline{\varphi(z^k)}\,z^k\). Then
\[
\varphi(f)=\sum_{k=0}^N\hat f(k)\varphi(z^k)=\int f\,\overline\Phi\,dm\qquad(f\in\mathcal P_N). \tag{6.3}
\]

(i) *Weak type bound: \(m\{|\Phi|>\lambda\}\le a/\lambda\).* By (3.5) \(f\mapsto(S_nf(\zeta))_{(n,\zeta)}\) is an isometric embedding of \((\mathcal P_N,\|\cdot\|_U)\) into \(C(\{0,\dots,N\}\times\mathbb T)\). As \(|\varphi(f)|\le\|S\|\|f\|_U\), the Hahn–Banach theorem and the Riesz representation theorem give complex measures \(\tau_0,\dots,\tau_N\) on \(\mathbb T\) with \(\sum\|\tau_n\|\le\|S\|\) and \(\varphi(f)=\sum_{n=0}^N\int S_nf\,d\tau_n\) for \(f\in\mathcal P_N\). Let \(\nu_n=\overline{\tau_n}\). Since \(S_nz^k=z^k\) for \(k\le n\) and \(S_nz^k=0\) for \(k>n\), for \(0\le k\le N\)
\[
\hat\Phi(k)=\overline{\varphi(z^k)}=\sum_{n=k}^N\overline{\int z^k\,d\tau_n}=\sum_{n=k}^N\int\bar z^{\,k}\,d\nu_n=\sum_{n=k}^N\hat\nu_n(k),
\]
that is, \(\Phi=\sum_{n=0}^NP_n\nu_n\). Apply Lemma 2.

(ii) *Strong bound: \(\|\Phi\|_{s'}\le b\), so \(m\{|\Phi|>\lambda\}\le(b/\lambda)^{s'}\).* Let \(\|g\|_s\le1\). As \(\Phi\in\mathcal P_N\), \(\int g\overline\Phi\,dm=\int(P_Ng)\overline\Phi\,dm=\varphi(P_Ng)\). By (6.1) and (4.1) this is at most \(\beta\|P_Ng\|_s\le\beta A_s=b\) in absolute value.

(iii) *Interpolation.* We have \(1<q'<s'\). For every \(\Lambda>0\)
\[
\|\Phi\|_{q'}^{q'}=q'\int_0^\infty\lambda^{q'-1}m\{|\Phi|>\lambda\}\,d\lambda\le q'\int_0^\Lambda a\lambda^{q'-2}d\lambda+q'\int_\Lambda^\infty b^{s'}\lambda^{q'-1-s'}d\lambda=\frac{q'}{q'-1}a\Lambda^{q'-1}+\frac{q'}{s'-q'}b^{s'}\Lambda^{q'-s'} .
\]
Choose \(\Lambda=(b^{s'}/a)^{1/(s'-1)}\), so that \(b^{s'}\Lambda^{q'-s'}=a\Lambda^{q'-1}\). Since \(\frac{q'}{q'-1}=q\) and \(\frac{q'}{s'-q'}=\frac{q(s-1)}{q-s}\), the sum of the two coefficients is \(\frac{q(q-1)}{q-s}\). Since \(\frac{q'-1}{s'-1}=\frac{s-1}{q-1}\) and \(s'(s-1)=s\), \(a\Lambda^{q'-1}=a^{(q-s)/(q-1)}\,b^{s/(q-1)}\). Taking the power \(1/q'=(q-1)/q\),
\[
\|\Phi\|_{q'}\le c_{s,q}\,a^{1-s/q}\,b^{s/q} .
\]

By (6.3) and Hölder, \(|y^*(Sf)|\le\|f\|_q\|\Phi\|_{q'}\) for \(f\in\mathcal P_N\). The supremum over \(y^*\) gives (6.2) for \(f\in\mathcal P_N\), with a constant independent of \(N\), so for all polynomials. By (3.2) and (3.1) it holds for all \(f\in U\). \(\square\)

## 7. Cotype 2 and the proof of Theorem 1

**Lemma 4.** Let \(2\le q<\infty\), let \(Y\) have cotype 2 and let \(S:U\to Y\) be linear with \(\|Sf\|\le L\|f\|_q\) for all \(f\in U\). Then \(S\) is 2-summing and \(\pi_2(S)\le C_2(Y)K_qL\).

*Proof.* For \(x_1,\dots,x_k\in U\), by cotype 2, the hypothesis, Jensen (\(q\ge2\)), Fubini, (Q3) and (3.1):
\[
\begin{aligned}
\Bigl(\sum_j\|Sx_j\|^2\Bigr)^{1/2}&\le C_2(Y)\Bigl(\mathbb E\Bigl\|S\Bigl(\sum_jr_jx_j\Bigr)\Bigr\|^2\Bigr)^{1/2}\le C_2(Y)L\Bigl(\mathbb E\Bigl\|\sum_jr_jx_j\Bigr\|_{q}^{q}\Bigr)^{1/q}\\
&=C_2(Y)L\Bigl(\int\mathbb E\Bigl|\sum_jr_jx_j(\zeta)\Bigr|^qdm(\zeta)\Bigr)^{1/q}\le C_2(Y)LK_q\Bigl(\int\Bigl(\sum_j|x_j|^2\Bigr)^{q/2}dm\Bigr)^{1/q}\\
&\le C_2(Y)LK_q\sup_{\zeta\in\mathbb T}\Bigl(\sum_j|x_j(\zeta)|^2\Bigr)^{1/2}\le C_2(Y)LK_q\sup_{\|x^*\|_{U^*}\le1}\Bigl(\sum_j|x^*(x_j)|^2\Bigr)^{1/2}.\qquad\square
\end{aligned}
\]

**Proof of Theorem 1.** We may assume \(S\neq0\). Then \(0<\|S\|\le\pi_2(S)<\infty\). Let \(s=2p'\), i.e. \(s=\frac{2p}{p-1}\), and \(s=2\) if \(p=\infty\). As \(p>1\), \(2\le s<\infty\).

*Step 1: (6.1) holds with \(\beta=A_s\,\pi_2(S)\,\|w\|_p^{1/2}\).* Let \(f\) be a polynomial and \(f^\star(\zeta)=\sup_{0\le n<\infty}|S_nf(\zeta)|\). By (3.5) this is a maximum of finitely many continuous functions, and \(|S_nf(\zeta)|\le f^\star(\zeta)\) for all \(n\in\mathbb N^*\), including \(n=\infty\). By (1), the definition of \(w\), Hölder with exponents \(p,p'\), and (4.1),
\[
\|Sf\|^2\le\pi_2(S)^2\int f^\star(\zeta)^2\,d\mu(n,\zeta)=\pi_2(S)^2\int(f^\star)^2w\,dm\le\pi_2(S)^2\|w\|_p\|f^\star\|_{2p'}^2\le\pi_2(S)^2\|w\|_pA_s^2\|f\|_s^2 .
\]

*Step 2.* Let \(q>s\). By Proposition 3 and Lemma 4
\[
\pi_2(S)\le C_2(Y)K_q\,c_{s,q}\,(B\|S\|)^{1-s/q}\bigl(A_s^2\,\pi_2(S)\,\|w\|_p^{1/2}\bigr)^{s/q}=D\,\|S\|^{1-s/q}\,\pi_2(S)^{s/q}\,\|w\|_p^{s/(2q)},
\]
\[
D=D(s,q,Y)=C_2(Y)\,K_q\,c_{s,q}\,B^{1-s/q}\,A_s^{2s/q} .
\]
Divide by \(\pi_2(S)^{s/q}\in(0,\infty)\) and take the power \(q/(q-s)\):
\[
\pi_2(S)\le D^{\,q/(q-s)}\,\|w\|_p^{\,s/(2(q-s))}\,\|S\|\qquad\text{for every }q>s. \tag{7.1}
\]

*Step 3.* Given \(\varepsilon>0\) take \(q=s\bigl(1+\frac1{2\varepsilon}\bigr)\). Then \(\frac s{2(q-s)}=\varepsilon\) and \(\frac q{q-s}=1+2\varepsilon\). So Theorem 1 holds with \(C(p,\varepsilon,Y)=D(s,q,Y)^{1+2\varepsilon}\), which depends only on \(p,\varepsilon\) and \(C_2(Y)\). \(\blacksquare\)

## 8. Proof of the corollaries

Put \(C_0(Y):=C(\infty,1,Y)\). By Section 7 this is an explicit function of \(C_2(Y)\) alone (\(s=2,\ q=3\)): \(C_0(Y)=36\,C_2(Y)^3K_3^3\,B\,A_2^4\).

**Proof of Corollary 2.** *Step 1: the case when \(S\) is 2-summing.* Let \(\mu\) be a probability measure with (1) (Pietsch) and let \(\mu_1\) be its image on \(\mathbb N^*\). For \(x\in U\), \(\eta\in\mathbb T\), the hypothesis, (1) and (3.3) give
\[
\|Sx\|^2=\|S(x_\eta)\|^2\le\pi_2(S)^2\int|S_nx(\eta\zeta)|^2\,d\mu(n,\zeta).
\]
Integrate over \(\eta\) with respect to \(m\) (the integrand is continuous in \((\eta,n,\zeta)\)):
\[
\|Sx\|^2\le\pi_2(S)^2\int_{\mathbb N^*}\|S_nx\|_2^2\,d\mu_1(n)=\pi_2(S)^2\int_{\mathbb N^*\times\mathbb T}|S_nx(\zeta)|^2\,d(\mu_1\otimes m)(n,\zeta). \tag{8.1}
\]
So the probability measure \(\mu_1\otimes m\) also satisfies (1). Its projection to \(\mathbb T\) is \(m\), with density \(w=1\). Theorem 1 with \(p=\infty\), \(\varepsilon=1\) gives \(\pi_2(S)\le C_0(Y)\|S\|\). Since \(\|S_nx\|_2\le\|x\|_2\), (8.1) gives \(\|Sx\|\le\pi_2(S)\|x\|_2\le C_0(Y)\|S\|\|x\|_2\).

*Step 2: general \(S\).* Let \(T_M=S\circ\sigma_M\). By (3.4) \(T_M\) is bounded with finite rank, so 2-summing (a rank one operator \(x^*\otimes y\) has \(\pi_2\le\|x^*\|\|y\|\)); \(\|T_M\|\le\|S\|\); and \(\|T_M(f_\eta)\|=\|S((\sigma_Mf)_\eta)\|=\|S\sigma_Mf\|=\|T_Mf\|\). By Step 1 \(\|S\sigma_Mf\|\le C_0(Y)\|S\|\|f\|_2\). As \(\sigma_Mf\to f\) in \(U\), \(\|Sf\|\le C_0(Y)\|S\|\|f\|_2\) for all \(f\in U\).

*Step 3.* Hence \(\sum_j\|Sx_j\|^2\le C_0(Y)^2\|S\|^2\int\sum_j|x_j|^2dm\le C_0(Y)^2\|S\|^2\sup_\zeta\sum_j|x_j(\zeta)|^2\), and by (3.1) \(\pi_2(S)\le C_0(Y)\|S\|\). So Corollary 2 holds with \(C(Y)=C_0(Y)\). \(\blacksquare\)

**Proof of Corollary 3.** For \(f\in U\) let \(\Lambda f\in L^p\) be the function with \(\widehat{\Lambda f}(k)=\lambda_k\hat f(k)\) for \(k\ge0\) and \(=0\) for \(k<0\). It exists by hypothesis and is unique; \(\Lambda\) is linear. If \(f_j\to f\) in \(U\) and \(\Lambda f_j\to g\) in \(L^p\), then \(\hat g(k)=\lim_j\widehat{\Lambda f_j}(k)=\widehat{\Lambda f}(k)\) for all \(k\), so \(g=\Lambda f\). By the closed graph theorem \(\Lambda:U\to L^p\) is bounded. Comparing coefficients, \(\Lambda(f_\eta)=(\Lambda f)_\eta\), so \(\|\Lambda(f_\eta)\|_p=\|\Lambda f\|_p\). \(L^p\) has cotype 2 by (Q4). Corollary 2 gives \(\|\Lambda f\|_p\le C\|f\|_2\) for \(f\in U\), with \(C=C_0(L^p)\|\Lambda\|\). Let now \(f\in H^2\) and let \(f_j\) be its partial sums. Then \((\Lambda f_j)\) is a Cauchy sequence in \(L^p\); let \(g\) be its limit. We get \(\hat g(k)=\lambda_k\hat f(k)\) for \(k\ge0\) and \(\hat g(k)=0\) for \(k<0\). So \(\sum\lambda_k\hat f(k)z^k\) is the Fourier series of \(g\in L^p\). \(\blacksquare\)

**Proof of Corollary 4.** Let \(Z=L^2(\mathbb T,m;Y)\) and \((\tilde Sf)(\eta)=S(f_\eta)\). By (3.3) \(\tilde Sf\) is a continuous \(Y\)-valued function and \(\|\tilde Sf\|_Z\le\|S\|\|f\|_U\), so \(\tilde S:U\to Z\) is bounded with \(\|\tilde S\|\le\|S\|\). Since \((f_\xi)_\eta=f_{\xi\eta}\) and \(m\) is rotation invariant, \(\|\tilde S(f_\xi)\|_Z^2=\int\|S(f_{\xi\eta})\|^2dm(\eta)=\|\tilde Sf\|_Z^2\). The space \(Z\) has cotype 2 with \(C_2(Z)\le C_2(Y)\): for \(F_1,\dots,F_k\in Z\),
\[
\sum_j\|F_j\|_Z^2=\int\sum_j\|F_j(\eta)\|^2dm(\eta)\le C_2(Y)^2\int\mathbb E\Bigl\|\sum_jr_jF_j(\eta)\Bigr\|^2dm(\eta)=C_2(Y)^2\,\mathbb E\Bigl\|\sum_jr_jF_j\Bigr\|_Z^2 .
\]
Corollary 2 for \(\tilde S\) gives \(\|\tilde Sf\|_Z\le C_0(Z)\|S\|\|f\|_2\). As \(C_0(\cdot)\) is an increasing function of the cotype 2 constant, \(C_0(Z)\le C_0(Y)\). This is Corollary 4 with \(C(Y)=C_0(Y)\). \(\blacksquare\)

## 9. Constants and remarks

**Where the constants come from.**

| constant | origin |
|---|---|
| \(H_s\), \(R_s\), \(A_s=H_sR_s\) | (Q1), (Q2), (4.1) |
| \(B=16(1+A_2)^2+40\) | Lemma 2; depends only on the \(L^2\) constant in Carleson's theorem |
| \(c_{s,q}=\bigl(\frac{q(q-1)}{q-s}\bigr)^{1-1/q}\) | interpolation in Proposition 3 |
| \(K_q\), \(C_2(Y)\) | (Q3), cotype 2 of \(Y\) (Lemma 4) |
| \(C(p,\varepsilon,Y)=\bigl[C_2(Y)K_qc_{s,q}B^{1-s/q}A_s^{2s/q}\bigr]^{1+2\varepsilon}\) | \(s=2p'\), \(q=s(1+\frac1{2\varepsilon})\) |
| \(C(Y)=36\,C_2(Y)^3K_3^3BA_2^4\) in Corollaries 2, 4 | \(p=\infty\), \(\varepsilon=1\) |

**Remark 1 (a stronger form of Theorem 1; not needed above).** *Under the hypotheses of Theorem 1, \(\pi_2(S)\le C(p,Y)(1+\log\|w\|_p)^{3/2}\|S\|\).* Note \(\|w\|_p\ge\|w\|_1=1\). Let \(q\ge2s\) in (7.1), and \(Y\ne\{0\}\), so \(C_2(Y)\ge1\). Then \(q-s\ge q/2\), \(1\le\frac{q(q-1)}{q-s}\le2q\), \(K_q\le\sqrt q\) (well known), \(A_s^{2s/q}\le A_s\). So \(D\le D_0q^{3/2}\) with \(D_0=2C_2(Y)BA_s\ge1\). As \(\frac q{q-s}\le1+\frac{2s}q\le2\), \(D^{q/(q-s)}\le D_0^2\,q^{3/2}\,q^{3s/q}\le D_0^2e^{3s/e}q^{3/2}\). Finally \(\|w\|_p^{s/(2(q-s))}\le\|w\|_p^{s/q}\le e^{1/2}\) for \(q=2s(1+\log\|w\|_p)\).

**Remark 2 (a second route, as a cross-check; not needed above).** Estimate \(\|\Phi\|_1\) instead of \(\|\Phi\|_{q'}\): with \(\gamma=\max(1,b/a)\) and \(\Lambda=a\gamma^s\), \(\|\Phi\|_1\le a+\int_a^\Lambda\frac a\lambda d\lambda+\int_\Lambda^\infty(\frac b\lambda)^{s'}d\lambda\le s\,a(1+\log\gamma)\). So \(S\) is bounded for the sup norm, with norm at most \(sB\|S\|\bigl(1+\log^+\frac{A_s^2\pi_2(S)\|w\|_p^{1/2}}{B\|S\|}\bigr)\), and extends to the disc algebra. Bourgain's theorem [Acta Math. 152 (1984), 1–48, Cor. 2.8: if \(Y\) has cotype 2, then every bounded operator from the disc algebra to \(Y\) is 2-summing], with the open mapping theorem for the constant, gives \(t\le C(1+\log^+(Ct\|w\|_p^{1/2}))\) for \(t=\pi_2(S)/\|S\|\) with \(C=C(p,Y)\), so even \(\pi_2(S)\le C'(p,Y)(1+\log\|w\|_p)\|S\|\). This confirms Theorem 1 by a route that does not use Proposition 3(iii) and Lemma 4.

**Remark 3 (what is not proved).** \(p>1\) is used only to have \(s=2p'<\infty\), so that (4.1) is available. The proof gives no bound \(\pi_2(S)\le C\|S\|\) that is uniform in \(w\), and nothing when the projection of \(\mu\) is singular or has a density that is only in \(L^1\).

## 10. Hostile rereading: objections checked

1. *Does \(B\) depend on \(N\)?* No. It depends only on \(A_2\), the constant for the supremum over all \(n\ge0\).
2. *The measures \(\nu_n\) depend on \(N\) and \(y^*\).* Only \(\sum\|\nu_n\|\le\|S\|\) is used, so (6.2) has a constant independent of \(N\) and \(y^*\).
3. *Mass of \(\mu\) at \(n=\infty\).* It is allowed. In Step 1 of Theorem 1, \(|S_nf|\le f^\star\) holds for \(n=\infty\) too. In Proposition 3(i) only \(n\le N\) is needed, by (3.5); the measure \(\mu\) plays no role there.
4. *Division by \(\pi_2(S)^{s/q}\).* It needs \(0<\pi_2(S)<\infty\). In Theorem 1 this is the hypothesis. In Corollary 2 it is obtained for the finite rank operators \(S\circ\sigma_M\), with a bound independent of \(M\).
5. *In Lemma 1 the functions \(g_n\) are not continuous.* The hypothesis on \(\kappa\) is required for all \(L^2\) functions, and (4.2) is proved for all \(L^2\) functions.
6. *Pointwise formula for the Riesz projection off the support.* Fact (A); there are finitely many pairs \((n,j)\), so the exceptional null sets cause no problem.
7. *Is the half-circle case \(m(I_j)=\frac12\) covered?* Then \(I_j^*=\mathbb T\) and there is nothing to estimate.
8. *Passage from polynomials to \(U\).* Both sides of (6.2) are continuous for \(\|\cdot\|_U\), and polynomials are dense in \(U\) by (3.2).
9. *In Corollary 4 the constant must depend on \(Y\), not on \(L^2(Y)\).* The constant is an increasing function of the cotype 2 constant, and \(C_2(L^2(\mathbb T;Y))\le C_2(Y)\).
10. *Corrections made in this rereading:* a clash of notation (\(\kappa\) for a constant and for measures), the wording of the application of Lemma 1, and the wording of Remark 3. No step of the argument had to be changed.

## 11. Sources and restrictions

The repository was not opened and no git command was used. No sub-agents. The web was used only to check the wording of the quoted classical theorems: Carleson–Hunt, M. Riesz, Khinchine and cotype of \(L^p\), and Bourgain's theorem for the disc algebra (Remark 2 only). I did not search for the statement or for papers on it. Lemma 2 is, as far as I remember, essentially a theorem of S. A. Vinogradov; I did not look it up, and the proof above is self-contained given (Q1). The identities (5.1) and \(\Phi=\sum P_n\nu_n\), the constant in Proposition 3(iii) and the estimate (B) were also checked numerically; this is not part of the proof.
