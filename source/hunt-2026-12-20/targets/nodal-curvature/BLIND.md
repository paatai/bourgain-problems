# BLIND.md

Statement copied at: 2026-12-22 06:23:38 UTC (Tuesday), before any other work.
Write-up finished at: 2026-12-22 07:25:33 UTC.

## Statement to decide (word for word)

Definitions. (M, g) is a compact real-analytic Riemannian surface without boundary, phi a real, non-constant eigenfunction, Delta phi + E phi = 0, E >= 1. The nodal set Z = {phi = 0} is a finite union of real-analytic arcs; its singular points (where the gradient of phi also vanishes) are finite in number. K_phi is the total curvature of the nodal lines: the integral over the regular part of Z of the absolute value of the geodesic curvature with respect to arc length.

STATEMENT TO DECIDE (it may be true or false; find out which): "For every compact real-analytic Riemannian surface (M, g) there is a constant C = C(M, g) such that K_phi <= C E^{3/2} for every real eigenfunction phi with eigenvalue E >= 1."

(Background: Bourgain and Rudnick proved K_phi << E for the flat torus and remarked that for general real-analytic surfaces no explicit bound K(E) was known to them.)

## Verdict

**RECONSTRUCTED.** The statement is true. The proof is in sections 1 to 3. It uses two published theorems of Donnelly and Fefferman (the doubling estimate and the upper bound for the length of the nodal set). Everything else is proved here from textbook facts.

## 0. Idea

Write \(\varphi\) for the eigenfunction. Work in discs of radius \(r=\kappa E^{-1/2}\) with a small constant \(\kappa=\kappa(M,g)\). For a centre \(z_0\) let \(N(z_0)\ge 0\) be the logarithm of the ratio of \(\max|\varphi|\) on the disc of radius \(40r\) to \(\max|\varphi|\) on the disc of radius \(r\). Three facts are combined.

1. The total curvature of \(Z\) in the disc of radius \(r\) is at most \(C(1+N)^2\) (Proposition 6).
2. \(N\le C(1+r^{-1}\cdot\text{length of }Z\text{ in the disc of radius }50r)\) (Proposition 8).
3. \(N\le C\sqrt E\) (Donnelly–Fefferman doubling).

By fact 2 and the bound \(\text{length}(Z)\le C\sqrt E\), the average of \(N\) over \(M\) is bounded. With fact 3, the average of \((1+N)^2\) is at most \(C\sqrt E\). There are about \(E\) discs, so \(K_\varphi\le C\,E\cdot\sqrt E\).

## 1. Results used

**(DF1) Doubling.** H. Donnelly, C. Fefferman, *Nodal sets of eigenfunctions on Riemannian manifolds*, Invent. Math. 93 (1988), 161–183, Theorem 4.2(ii), p. 174. Let \(M\) be a compact connected \(C^\infty\) Riemannian manifold and \(\Delta F=-\lambda F\). For every \(x\in M\) and every \(\delta<a_6h\),
\[
\max_{B(x,\delta)}|F|\ \ge\ e^{-C_9\sqrt\lambda-C_{10}}\max_{B(x,2\delta)}|F| .
\]
The \(B\) are geodesic balls, \(h=b_1C_1^{-1/2}\) where \(C_1\) bounds the absolute values of the sectional curvatures (p. 173), and the constants depend only on \(C_1\) and the diameter of \(M\). The radius \(\delta\) may be arbitrarily small. For surfaces there is also an elementary proof in F. Nazarov, L. Polterovich, M. Sodin, *Sign and area in nodal geometry of Laplace eigenfunctions*, Amer. J. Math. 127 (2005), 879–910, arXiv:math/0402412, Theorem 4.1.

**(DF2) Length.** Same paper of Donnelly and Fefferman, Theorem 1.2, p. 161: if \(M\) (compact, connected) and its metric are real-analytic, then \(c_1\sqrt\lambda\le\mathcal H^{n-1}(\{F=0\})\le c_2\sqrt\lambda\). Only the upper bound is used. Their section 7 (p. 180) says "We may assume \(\lambda\) is sufficiently large"; for bounded \(\lambda\) the upper bound also follows from the lemmas below (Step 4 of section 3).

I read both statements in the scan of the original article. Their hypotheses hold here: \(M\) is compact, the metric is real-analytic, and we reduce to connected \(M\) in Step 0.

**Context, not used as an input.** That the mean growth at wavelength scale is comparable to \(\lambda^{-1/2}\text{length}(Z)\) was sketched in section 7.3, formula (7.1), of Nazarov–Polterovich–Sodin and proved by G. Roy-Fortin, *Nodal sets and growth exponents of Laplace eigenfunctions on surfaces*, Analysis & PDE 8 (2015), 223–255, arXiv:1408.7101, Theorem 1. Proposition 8 below is the direction I need, with my own proof, so no comparison of normalisations is necessary. The question itself is in J. Bourgain, Z. Rudnick, Ann. Henri Poincaré 12 (2011), arXiv:1012.3843, formula (1.16) and Remark (3) of section 1.3.

**Textbook facts used without proof:** formulas of Jensen and Poisson–Jensen, Harnack's inequality, Cauchy's estimates, the Herglotz representation, Weyl's lemma, the Crofton, area and coarea formulas, the Cauchy–Kovalevskaya theorem.

## 2. Local part

### 2.1 Conventions and a lemma on one complex variable

\(D(a,\rho)\) is the open disc, \(\bar D(a,\rho)\) the closed disc, \(D_\rho=D(0,\rho)\). \(|\Gamma|\) is Euclidean length, \(|dz|\) Euclidean arc length, \(dA\) area, \(\log^+x=\max(\log x,0)\). \(\partial=\partial_z\), \(\bar\partial=\partial_{\bar z}\), so \(\Delta=4\partial\bar\partial\). In section 2, \(C\ge1\) denotes absolute constants that may change from line to line.

**Lemma 0.** Let \(G\) be holomorphic near \(\bar D_{2T}\), \(|G|\le1\) there, \(G(0)\ne0\), and \(S=\log(1/|G|)\ge0\).

(i) \(G\) has at most \(S(0)/\log 2\) zeros in \(\bar D_T\), counted with multiplicity.

(ii) \(\int_{-T}^{T}S(t)\,dt\le 14\,T\,S(0)\).

*Proof.* (i) Jensen's formula gives \(\sum_{|a_k|<2T}\log(2T/|a_k|)\le S(0)\) for the zeros \(a_k\), and each zero in \(\bar D_T\) contributes at least \(\log2\).

(ii) By Poisson–Jensen, \(S=P+\sum_kg(\cdot,a_k)\) in \(D_{2T}\), with \(P\ge0\) harmonic and \(g(z,a)=\log\frac{|4T^2-\bar az|}{2T|z-a|}\) the Green function of \(D_{2T}\). It is enough to bound the integral of each term by \(14T\) times its value at \(0\).

- Harnack gives \(P(t)\le3P(0)\) for \(|t|\le T\), so \(\int_{-T}^TP\le6T\,P(0)\).
- If \(|a|\ge3T/2\), then \(g(\cdot,a)\) is positive and harmonic in \(D_{3T/2}\), so \(g(t,a)\le5g(0,a)\) for \(|t|\le T\), and the integral is at most \(10T\,g(0,a)\).
- If \(|a|<3T/2\), then \(g(0,a)=\log(2T/|a|)\ge\log(4/3)>0.2876\). Also \(|4T^2-\bar at|\le\frac{11}2T^2\), so \(g(t,a)\le\log\frac{11T/4}{|t-a|}\le\log\frac{11T/4}{|t-\operatorname{Re}a|}\). The integral of the last function over \([-T,T]\) is largest for \(\operatorname{Re}a=0\), where it equals \(2T(1+\log\frac{11}4)<4.024\,T<14T\cdot0.2876\). ∎

### 2.2 The setting (S)

Put \(\varepsilon_1=10^{-4}\). Let \(\mathcal V\) be holomorphic on \(D_{60}\times D_{60}\) with \(|\mathcal V|\le\varepsilon_1\), and let \(V(z)=\mathcal V(z,\bar z)\) be real. Let \(u\) be real, \(C^2\) in a neighbourhood of \(\bar D_{60}\), not identically zero in \(D_{60}\), and
\[
\Delta u+Vu=0\quad\text{in }D_{60}.
\]
Put \(m(\rho)=\max_{\bar D_\rho}|u|\), \(Z=\{z\in D_{60}:u(z)=0\}\), \(Z_{reg}=\{z\in Z:\nabla u(z)\ne0\}\) and
\[
N=\log\frac{m(40)}{m(1)}\ \ge0 .
\]
By Lemma 1(ii) below \(u\) is real-analytic in \(D_{60}\), so \(m(1)>0\). Points of \(Z\setminus Z_{reg}\) are isolated. Indeed, let \(P\) be the lowest-order homogeneous Taylor polynomial of \(u\) at such a point \(z_1\), of degree \(k\ge2\). Since \(\Delta u=-Vu=O(|z-z_1|^k)\), \(P\) is harmonic, so \(P=\operatorname{Re}(c(z-z_1)^k)\) with \(c\neq0\), and \(|\nabla u|\ge\frac12k|c||z-z_1|^{k-1}\) near \(z_1\). Hence \(Z\) is a countable union of real-analytic arcs up to a countable set.

**Lemma 1.** Let \(D=D(a,R)\subset D_{60}\).

(i) For every real \(\beta\in C(\partial D)\) there is exactly one real \(v\in C(\bar D)\cap C^2(D)\) with \(\Delta v+Vv=0\) in \(D\) and \(v=\beta\) on \(\partial D\).

(ii) There is a holomorphic \(\mathcal U\) on \(D(a,R)\times D(\bar a,R)\) with \(v(z)=\mathcal U(z,\bar z)\), and \(|\mathcal U|\le8\max_{\partial D}|v|\) on \(\bar D(a,R/2)\times\bar D(\bar a,R/2)\).

(iii) \(|\partial^i\bar\partial^jv(a)|\le8\,i!\,j!\,(2/R)^{i+j}\max_{\partial D}|v|\).

*Proof.* Replacing \(\mathcal V(z,w)\) by \(\mathcal V(a+z,\bar a+w)\) we may take \(a=0\). Note \(\varepsilon_1R^2\le0.36\).

*Harmonic functions.* Let \(h\) be real, harmonic in \(D_R\), continuous on \(\bar D_R\), \(\|h\|=\max|h|\). Put
\[
f_h(z)=\frac1{4\pi}\int_0^{2\pi}\frac{Re^{i\tau}+z}{Re^{i\tau}-z}\,h(Re^{i\tau})\,d\tau ,\qquad h=f_h+\overline{f_h}.
\]
With \(x=|z|/R\) and \(c_k=4^{-k}\binom{2k}k\le(\pi k)^{-1/2}\), Parseval applied to \((1-xe^{i\tau})^{-1/2}=\sum c_kx^ke^{ik\tau}\) gives
\[
|f_h(z)|\le\|h\|\,\frac1{2\pi}\int_0^{2\pi}\frac{d\tau}{|e^{i\tau}-x|}=\|h\|\sum_{k\ge0}c_k^2x^{2k}\le\|h\|\Big(1+\log\frac1{1-x}\Big).
\]
Put \(H(z,w)=f_h(z)+\overline{f_h(\bar w)}\). It is holomorphic on \(D_R\times D_R\), \(H(z,\bar z)=h(z)\), \(\partial_z\partial_wH=0\), and
\[
|H(z,w)|\le\|h\|\Big(2+\log\frac1{1-|z|/R}+\log\frac1{1-|w|/R}\Big).
\]

*Integral operator.* Put
\[
T[W](z,w)=-\frac{zw}4\int_0^1\!\!\int_0^1(\mathcal VW)(xz,yw)\,dx\,dy ,\qquad\text{so that}\quad\partial_z\partial_wT[W]=-\tfrac14\mathcal VW .
\]
Since \(\int_0^1\log\frac1{1-x}dx=1\), we get \(|T[H]|\le\frac{R^2}4\varepsilon_1\cdot4\|h\|\le0.36\|h\|\), and \(T[H]\) extends continuously to the closed bidisc by dominated convergence. For bounded holomorphic \(W\), \(|T[W]|\le\frac{\varepsilon_1R^2}4\sup|W|\le0.09\sup|W|\), again with continuous extension. So \(\mathcal U_h=\sum_{n\ge0}T^n[H]\) converges, \(\sum_{n\ge1}|T^n[H]|\le\frac{0.36}{0.91}\|h\|<\frac12\|h\|\), and \(\partial_z\partial_w\mathcal U_h=-\frac14\mathcal V\mathcal U_h\). Therefore \(v_h(z)=\mathcal U_h(z,\bar z)\) belongs to \(C(\bar D_R)\) and solves \(\Delta v_h+Vv_h=0\) in \(D_R\).

*Reality.* For a function \(W\) put \(W^\star(z,w)=\overline{W(\bar w,\bar z)}\). Since \(V\) is real, \(\mathcal V^\star=\mathcal V\) on \(\{w=\bar z\}\), hence everywhere. Also \(H^\star=H\) and \((T[W])^\star=T[W^\star]\). So \(\mathcal U_h^\star=\mathcal U_h\), and \(v_h\) is real.

*Dirichlet problem.* The map \(h|_{\partial D}\mapsto v_h|_{\partial D}\) on the real space \(C(\partial D)\) is \(I+K\) with \(\|K\|\le\frac12\), so it is bijective and its inverse has norm at most \(2\). This gives existence, with \(\|h\|\le2\max_{\partial D}|v|\). For uniqueness let \(d\) be the difference of two solutions. Then \(|\Delta d|\le\varepsilon_1\max|d|\) and \(d=0\) on \(\partial D\), so comparison with \(\frac14\varepsilon_1\max|d|\,(R^2-|z|^2)\) gives \(\max|d|\le0.09\max|d|\), and \(d=0\).

*Bounds.* On the half bidisc \(|H|\le2(1+\log2)\|h\|\le3.4\|h\|\), so \(|\mathcal U|\le3.9\|h\|\le8\max_{\partial D}|v|\). This is (ii). (iii) is Cauchy's estimate on the half bidisc, because \(\partial^i\bar\partial^jv(a)=(\partial_z^i\partial_w^j\mathcal U)(a,\bar a)\). ∎

**Lemma 2.** There is a real-analytic \(p\) on \(D_{60}\) with \(\Delta p+Vp=0\), \(0.9\le p\le1.1\), and \(|\nabla\log p|+|D^2\log p|\le C\) on \(D_{55}\). The function \(w=u/p\) satisfies
\[
\Delta w+2\nabla\log p\cdot\nabla w=0,\qquad\text{i.e.}\qquad\operatorname{div}(p^2\nabla w)=0\quad\text{in }D_{60}.
\]

*Proof.* Let \(p\) be the solution on \(D_{60}\) with boundary values \(1\). Since \(|\Delta(p-1)|\le\varepsilon_1\max|p|\), comparison with \((3600-|z|^2)/4\) gives \(|p-1|\le900\,\varepsilon_1\max|p|=0.09\max|p|\). So \(\max|p|\le1/0.91<1.099\) and \(|p-1|<0.099\). The derivative bounds are Lemma 1(iii) on the discs \(D(a,5)\), \(a\in D_{55}\). Finally \(0=\Delta(pw)+Vpw=p\Delta w+2\nabla p\cdot\nabla w\). ∎

**Lemma 3.** If \(a\in\bar D_{50}\), \(0<\rho\le5\) and \(c\in\mathbb R\), then \(\rho|\nabla w(a)|+\rho^2|D^2w(a)|\le C\max_{\bar D(a,\rho)}|w-c|\).

*Proof.* \(v=u-cp=p(w-c)\) solves \(\Delta v+Vv=0\). Lemma 1(iii) on \(D(a,\rho)\) bounds \(\rho|\nabla v(a)|+\rho^2|D^2v(a)|\) by \(C\max_{\bar D(a,\rho)}|v|\). Divide by \(p\) and use Lemma 2 and \(\rho\le5\). ∎

### 2.3 Nodal set and lines

For \(\zeta\in\bar D_2\), \(\theta\in[0,\pi)\), \(|\sigma|\le1\) let \(\ell_{\theta,\sigma}=\{\zeta+(t+i\sigma)e^{i\theta}:t\in\mathbb R\}\) and let \(n_\zeta(\theta,\sigma)\in[0,\infty]\) be the number of points of \(Z\cap D_1\cap\ell_{\theta,\sigma}\).

**Lemma 4.** For all \(\zeta\in\bar D_2\):

(a) \(\int_{D_6}\log\frac{8m(40)}{|u|}\,dA\le C(1+N)\).

(b) \(\int_0^\pi n_\zeta(\theta,\sigma)\,d\theta\le C(1+N)\) for every \(|\sigma|\le1\).

(c) \(|Z\cap D_1\cap D(\zeta,\rho)|\le C(1+N)\rho\) for \(0<\rho\le1\). In particular \(|Z\cap D_1|\le C(1+N)\).

(d) \(\int_{Z_{reg}\cap D_1}|d\arg(z-\zeta)|\le C(1+N)\).

(e) \(\int_{Z\cap D_1}\log^+\frac1{|z-\zeta|}\,|dz|\le C(1+N)\).

*Proof.* By Lemma 1(ii) with \(a=0\), \(R=40\), we have \(u(z)=\mathcal U(z,\bar z)\) with \(|\mathcal U|\le8m(40)\) on \(\bar D_{20}\times\bar D_{20}\).

(a) Choose \(x_0\in\bar D_1\) with \(|u(x_0)|=m(1)\). For fixed \(\theta\) put \(G_\theta(t)=\mathcal U(x_0+te^{i\theta},\bar x_0+te^{-i\theta})/(8m(40))\). It is holomorphic for \(|t|<19\), bounded by \(1\), and \(\log(1/|G_\theta(0)|)=N+\log8\). For real \(t\) it equals \(u(x_0+te^{i\theta})/(8m(40))\). Lemma 0(ii) with \(T=7\) and polar coordinates about \(x_0\) give
\[
\int_{D(x_0,7)}\log\frac{8m(40)}{|u|}dA=\int_0^\pi\!\!\int_{-7}^7\log\frac1{|G_\theta(t)|}\,|t|\,dt\,d\theta\le7\pi\cdot98\,(N+\log8).
\]
The integrand is \(\ge0\) and \(D_6\subset D(x_0,7)\).

(b) Put \(G_\theta(t)=\mathcal U(\zeta+(t+i\sigma)e^{i\theta},\bar\zeta+(t-i\sigma)e^{-i\theta})/(8m(40))\). It is holomorphic for \(|t|<17\), bounded by \(1\), and for real \(t\) it equals \(u/(8m(40))\) at the point \(\zeta+(t+i\sigma)e^{i\theta}\) of \(\ell_{\theta,\sigma}\). Points of \(Z\cap D_1\cap\ell_{\theta,\sigma}\) are zeros with \(|t|<3\). For \(t_0\in[1,3]\) we have \((-3,3)\subset\{|t-t_0|\le6\}\) and \(\{|t-t_0|\le12\}\subset\{|t|\le15\}\). So Lemma 0(i), centred at \(t_0\) with \(T=6\), gives \(n_\zeta(\theta,\sigma)\le\frac1{\log2}\log\frac1{|G_\theta(t_0)|}\), which is trivially true when \(G_\theta(t_0)=0\). Average over \(t_0\in[1,3]\) and integrate over \(\theta\):
\[
\int_0^\pi n_\zeta(\theta,\sigma)d\theta\le\frac1{2\log2}\int_0^\pi\!\!\int_1^3\log\frac{8m(40)}{|u(\zeta+(t+i\sigma)e^{i\theta})|}\,dt\,d\theta .
\]
The map \((t,\theta)\mapsto\xi=(t+i\sigma)e^{i\theta}\) is injective on \([1,3]\times[0,\pi)\), has Jacobian \(t\ge1\), and \(|\xi|\le\sqrt{10}<4\). So the right side is at most \(\frac1{2\log2}\int_{D(\zeta,4)}\log\frac{8m(40)}{|u|}dA\), and \(D(\zeta,4)\subset D_6\). Use (a).

(c) Crofton: \(|\Gamma|=\frac12\int_0^\pi\int_{\mathbb R}\#(\Gamma\cap\ell_{\theta,\sigma})\,d\sigma\,d\theta\). Take \(\Gamma=Z\cap D_1\cap D(\zeta,\rho)\). Lines with \(|\sigma|\ge\rho\) miss \(D(\zeta,\rho)\). So \(|\Gamma|\le\frac12\int_{-\rho}^{\rho}\int_0^\pi n_\zeta\,d\theta\,d\sigma\le C(1+N)\rho\). For the last claim take \(\zeta=0\), \(\rho=1\).

(d) By the area formula for the function \(\arg(z-\zeta)\) mod \(\pi\) on \(Z_{reg}\cap D_1\setminus\{\zeta\}\), the integral is at most \(\int_0^\pi n_\zeta(\theta,0)\,d\theta\).

(e) \(\log^+(1/x)=\int_0^1\mathbf 1_{x<\rho}\,\frac{d\rho}\rho\). By Fubini and (c) the integral is \(\int_0^1|Z\cap D_1\cap D(\zeta,\rho)|\frac{d\rho}\rho\le C(1+N)\). ∎

### 2.4 The complex gradient of w

Assume in this subsection that \(Z\cap D_1\ne\emptyset\). Put \(g=2\partial w=w_x-iw_y\), so \(|g|=|\nabla w|\), and \(A=-\bar\partial\log p\). By Lemma 2,
\[
\bar\partial g=\tfrac12\Delta w=-\nabla\log p\cdot\nabla w=Ag+\bar A\bar g .
\]
Let \(q=A+\bar A\,\bar g/g\) where \(g\ne0\) and \(q=0\) where \(g=0\). Then \(\bar\partial g=qg\) and \(|q|\le2|A|\le C\) in \(D_{55}\). Put
\[
s(z)=\frac1\pi\int_{D_8}\frac{q(\xi)}{z-\xi}\,dA(\xi),\qquad F=e^{-s}g\quad\text{in }D_8 .
\]
The function \(s\) is continuous, \(|s|\le B_0\) with an absolute constant \(B_0\), and \(\bar\partial s=q\) in \(D_8\) in the sense of distributions.

*\(F\) is holomorphic in \(D_8\).* Choose smooth compactly supported \(q_k\) with \(|q_k|\le\sup|q|\) and \(q_k\to q\) in \(L^3(D_8)\), and let \(s_k\) be their Cauchy transforms. By Hölder \(s_k\to s\) uniformly. Also \(\bar\partial(e^{-s_k}g)=e^{-s_k}(q-q_k)g\to0\) in \(L^3(D_8)\). So \(\bar\partial F=0\) in the sense of distributions, and Weyl's lemma applies.

**Lemma 5.** Suppose \(Z\cap D_1\ne\emptyset\).

(5a) \(F\not\equiv0\), and the number \(n\) of zeros \(\zeta_1,\dots,\zeta_n\) of \(F\) in \(\bar D_2\) (with multiplicity) is at most \(C(1+N)\).

(5b) In \(D_2\) we have \(F=e^{h}\prod_{j=1}^n(z-\zeta_j)\) with \(h\) holomorphic and \(|h'|\le C(1+N)\) on \(\bar D_{3/2}\).

(5c) Let \(z\in D_1\), \(F(z)\ne0\) and \(\delta(z)=\min(1,\min_j|z-\zeta_j|)\). Then \(s\) is smooth near \(z\) and \(|\nabla s(z)|\le C\big(1+\log(1+N)+\log\frac1{\delta(z)}\big)\).

*Proof.* (5a) Take \(x_1\in\bar D_1\) with \(|u(x_1)|=m(1)\) and \(x_2\in Z\cap D_1\). Then \(|w(x_1)|\ge m(1)/1.1\) and \(w(x_2)=0\). The segment from \(x_2\) to \(x_1\) lies in \(\bar D_1\) and has length at most \(2\), so \(\max_{\bar D_1}|g|\ge\frac12m(1)/1.1\ge m(1)/3\). In particular \(F\not\equiv0\). By Lemma 3 with \(\rho=1\), \(c=0\), \(\max_{\bar D_7}|g|\le Cm(40)\). Let \(x_*\in\bar D_1\) be a point with \(|F(x_*)|=\max_{\bar D_1}|F|\) and let \(M_F=\max_{\bar D_7}|F|\). Since \(|s|\le B_0\),
\[
\log\frac{M_F}{|F(x_*)|}\le N+C .
\]
As \(\bar D_2\subset\bar D(x_*,3)\) and \(\bar D(x_*,6)\subset\bar D_7\subset D_8\), Lemma 0(i) for \(F(x_*+\cdot)/M_F\) with \(T=3\) gives \(n\le C(1+N)\).

(5b) \(H_1=F/\prod(z-\zeta_j)\) is holomorphic in \(D_8\) and has no zeros in \(\bar D_2\). On \(|z|=7\) all \(|z-\zeta_j|\ge5\), so \(|H_1|\le M_F\) on \(\bar D_7\) by the maximum principle. Since \(|x_*-\zeta_j|\le3\), \(|H_1(x_*)|\ge3^{-n}|F(x_*)|\). So \(L=\log(M_F/|H_1|)\) is \(\ge0\), harmonic near \(\bar D_2\), and \(L(x_*)\le N+C+n\log3\le C(1+N)\). Harnack gives \(L\le C(1+N)\) on \(\bar D_{7/4}\), and then \(|\nabla L|\le C(1+N)\) on \(\bar D_{3/2}\). With \(H_1=e^h\) in \(D_2\) we have \(|h'|=|\nabla\operatorname{Re}h|=|\nabla L|\).

(5c) Write \(\delta=\delta(z)\). The disc \(D(z,\delta)\subset D_2\) contains no zero of \(F\). By (5a) and (5b), on \(D(z,\delta/2)\subset D_{3/2}\)
\[
\Big|\frac{F'}F\Big|\le\frac{2n}\delta+C(1+N)\le\frac{C_3(1+N)}\delta
\]
with an absolute \(C_3\ge1\). Put \(\rho=\delta/(4C_3(1+N))\le\frac14\). Any two points of \(D(z,2\rho)\) have distance at most \(4\rho\), so \(\log|F|\) varies by at most \(1\) on \(D(z,2\rho)\). Hence \(|g|=|e^sF|\) varies there at most by a constant factor. For \(\xi\in D(z,\rho)\), Lemma 3 with radius \(\rho\) and \(c=w(\xi)\) gives
\[
\rho^2|D^2w(\xi)|\le C\max_{\bar D(\xi,\rho)}|w-w(\xi)|\le C\rho\max_{\bar D(\xi,\rho)}|g|\le C\rho|g(\xi)| .
\]
So \(|\nabla g|/|g|\le C/\rho\), and with \(|\nabla A|\le C\) also \(|\nabla q|\le C/\rho\) on \(D(z,\rho)\).

Split \(s=s_1+s_2+s_3\), the Cauchy transforms of \(q(z)\mathbf 1_{D(z,\rho)}\), of \((q-q(z))\mathbf 1_{D(z,\rho)}\) and of \(q\,\mathbf 1_{D_8\setminus D(z,\rho)}\). For \(z'\in D(z,\rho)\):

- \(s_1(z')=q(z)\,\overline{(z'-z)}\).
- \(|s_2(z')-s_2(z)|\le\frac{|z'-z|}\pi\int_{D(z,\rho)}\frac{|q(\xi)-q(z)|}{|\xi-z||\xi-z'|}dA(\xi)\le\frac{C|z'-z|}\rho\int_{D(z,\rho)}\frac{dA(\xi)}{|\xi-z'|}\le C|z'-z|\), because the last integral is at most \(2\pi\rho\).
- \(s_3\) is holomorphic in \(D(z,\rho)\) and \(|s_3'(z)|\le\frac{\sup|q|}\pi\int_{\rho<|\xi-z|<9}\frac{dA(\xi)}{|\xi-z|^2}=2\sup|q|\log\frac9\rho\).

Near \(z\) both \(g\) and \(F\) are smooth and non-zero, so \(s=\log(g/F)\) is smooth. The three bounds give \(|\nabla s(z)|\le C(1+\log\frac1\rho)\), which is (5c). ∎

**Proposition 6 (local curvature bound).** In the setting (S), with \(k_0\) the Euclidean curvature of \(Z_{reg}\),
\[
\int_{Z_{reg}\cap D_1}|k_0|\,|dz|\le C(1+N)^2 .
\]

*Proof.* If \(Z\cap D_1=\emptyset\) there is nothing to prove. Otherwise use Lemma 5. On \(Z_{reg}\) we have \(w=0\) and \(\nabla u=p\nabla w\), so \(g\ne0\), \(F\ne0\), and \(\bar g=w_x+iw_y=|\nabla w|e^{i\nu}\), where \(\nu\) is the angle of the unit normal \(\nabla u/|\nabla u|\). The tangent is the normal turned by a right angle, so \(|k_0||dz|=|d\nu|=|d\arg g|\) along \(Z_{reg}\). Locally on \(Z_{reg}\cap D_1\)
\[
\arg g=\operatorname{Im}s+\operatorname{Im}h+\sum_{j=1}^n\arg(z-\zeta_j)\pmod{2\pi}.
\]
We bound the three contributions.

- By (5c) and \(\log\frac1{\delta(z)}\le\sum_j\log^+\frac1{|z-\zeta_j|}\), then Lemma 4(c), 4(e) and (5a),
\[
\int_{Z_{reg}\cap D_1}|ds|\le C(1+\log(1+N))\,|Z\cap D_1|+C\sum_{j=1}^n\int_{Z\cap D_1}\log^+\frac1{|z-\zeta_j|}|dz|\le C(1+N)^2 .
\]
- By (5b) and Lemma 4(c), \(\int_{Z_{reg}\cap D_1}|h'||dz|\le C(1+N)\,|Z\cap D_1|\le C(1+N)^2\).
- By Lemma 4(d) and (5a), \(\sum_j\int_{Z_{reg}\cap D_1}|d\arg(z-\zeta_j)|\le n\,C(1+N)\le C(1+N)^2\). ∎

### 2.5 Growth is bounded by nodal length

**Lemma 7.** Let \(\Phi\not\equiv0\) be holomorphic in \(D_1\) and continuous on \(\bar D_1\). Suppose \(\operatorname{Re}\Phi\) has finitely many zeros on \(|z|=1\) and changes sign at exactly \(2m\) of them. Then for \(0<a<b<1\)
\[
\max_{\bar D_b}|\Phi|\le\Big(\frac2{1-b}+2m\Big)\Big(\frac4a\Big)^m(1-b)^{-2m}\max_{\bar D_a}|\Phi| .
\]

*Proof.* Let \(\zeta_j=e^{i\theta_j}\), \(1\le j\le2m\), be the points of sign change. Put \(Q(z)=c\,z^{-m}\prod_{j=1}^{2m}(z-\zeta_j)\) with \(|c|=1\). For \(z=e^{i\theta}\) we have \(z-\zeta_j=2i\,e^{i(\theta+\theta_j)/2}\sin\frac{\theta-\theta_j}2\). So for a suitable \(c\) the function \(Q\) is real on \(|z|=1\), changes sign exactly at the \(\zeta_j\), and \(Q\operatorname{Re}\Phi\ge0\) on \(|z|=1\).

Let \(\Psi=Q\Phi=\sum_{k\ge-m}d_kz^k\), \(R(z)=\sum_{k=1}^md_{-k}z^{-k}\) and \(\Psi_1(z)=\Psi(z)-R(z)+\overline{R(1/\bar z)}\). Then \(\Psi_1\) is holomorphic in \(D_1\), continuous on \(\bar D_1\), and \(\Psi_1(0)=d_0\). On \(|z|=1\) the added terms \(-R+\bar R\) are imaginary, so \(\operatorname{Re}\Psi_1=Q\operatorname{Re}\Phi\ge0\). Hence \(\operatorname{Re}\Psi_1\ge0\) in \(D_1\), and Herglotz gives
\[
|\Psi_1(z)|\le|\operatorname{Im}d_0|+\frac{1+|z|}{1-|z|}\operatorname{Re}d_0\le\frac{2|d_0|}{1-|z|}.
\]
Let \(\mu=\max_{|z|=a}|\Psi|\). Cauchy's estimates give \(|d_0|\le\mu\) and \(|d_{-k}|\le a^k\mu\). On \(|z|=b\)
\[
|\Psi|\le|\Psi_1|+\sum_{k=1}^m|d_{-k}|(b^{-k}+b^k)\le\mu\Big(\frac2{1-b}+2m\Big).
\]
Finally \(|Q|\le a^{-m}2^{2m}=(4/a)^m\) on \(|z|=a\) and \(|Q|\ge(1-b)^{2m}\) on \(|z|=b\). ∎

**Proposition 8.** In the setting (S), \(N\le C(1+|Z\cap D_{50}|)\).

*Proof.* We may assume \(|Z\cap D_{50}|<\infty\).

*Stream function.* Since \(\operatorname{div}(p^2\nabla w)=0\) there is a real \(\tilde w\) on \(D_{60}\) with \(\tilde w_x=-p^2w_y\), \(\tilde w_y=p^2w_x\), \(\tilde w(0)=0\). Then \(\bar\partial\tilde w=ip^2\bar\partial w\). Put
\[
f=pw+\frac ip\tilde w=u+\frac ip\tilde w .
\]
A direct computation gives
\[
\bar\partial f=w\bar\partial p+p\,\bar\partial w+\frac ip\cdot ip^2\bar\partial w-\frac{i\tilde w}{p^2}\bar\partial p=\frac{\bar\partial p}p\Big(pw-\frac ip\tilde w\Big)=(\bar\partial\log p)\,\bar f .
\]

*Choice of a circle.* By the coarea inequality for \(|z|\), \(\int_{45}^{50}\#(Z\cap\partial D_\rho)\,d\rho\le|Z\cap D_{50}|\). Fix \(\rho\in(45,50)\) with \(\nu:=\#(Z\cap\partial D_\rho)\le\frac15|Z\cap D_{50}|\).

*Reduction to a holomorphic function.* Let \(q_1=(\bar\partial\log p)\bar f/f\) where \(f\neq0\) and \(q_1=0\) where \(f=0\). So \(\bar\partial f=q_1f\) and \(|q_1|\le C\) on \(D_\rho\). Let
\[
\mathcal T(z)=\frac1\pi\int_{D_\rho}\frac{q_1(\xi)}{z-\xi}dA(\xi),\qquad\sigma(z)=\mathcal T(z)+\overline{\mathcal T(\rho^2/\bar z)} .
\]
\(\mathcal T\) is bounded and continuous on \(\mathbb C\), holomorphic outside \(\bar D_\rho\), and tends to \(0\) at infinity. So the second term of \(\sigma\) is holomorphic in \(D_\rho\) and continuous on \(\bar D_\rho\). Hence \(\bar\partial\sigma=q_1\) in \(D_\rho\), \(|\sigma|\le C\), and on \(|z|=\rho\), where \(\rho^2/\bar z=z\), \(\sigma=2\operatorname{Re}\mathcal T\) is real. As in 2.4, \(\Phi=e^{-\sigma}f\) is holomorphic in \(D_\rho\). It is continuous on \(\bar D_\rho\), and \(\operatorname{Re}\Phi=e^{-\sigma}u\) on \(\partial D_\rho\). In particular \(\Phi\not\equiv0\), because \(f\) has real part \(u\not\equiv0\). The zeros and signs of \(\operatorname{Re}\Phi\) on \(\partial D_\rho\) are those of \(u\), so there are \(2m\le\nu\) sign changes.

*Conclusion.* Apply Lemma 7 to \(\Phi(\rho z)\) with \(a=\frac1{2\rho}\) and \(b=\frac{40}\rho<\frac89\). Here \(1-b\ge\frac19\) and \(\frac4a=8\rho\le400\), so
\[
m(40)\le\max_{\bar D_{40}}|f|\le C\max_{\bar D_{40}}|\Phi|\le C^{1+m}\max_{\bar D_{1/2}}|\Phi|\le C^{1+m}\max_{\bar D_{1/2}}|f| .
\]
On \(\bar D_{1/2}\), Lemma 3 with radius \(\frac12\) and \(c=0\) gives \(|\tilde w|\le\frac12\max_{\bar D_{1/2}}p^2|\nabla w|\le Cm(1)\), so \(|f|\le Cm(1)\) there. Therefore \(N\le C(1+m)\le C(1+\nu)\le C(1+|Z\cap D_{50}|)\). ∎

## 3. Global part

From now on \(C\) denotes constants that depend only on \((M,g)\).

**Step 0. Connected surface.** If \(M\) is not connected, treat its finitely many components separately. On a component where \(\varphi\equiv0\) there are no regular nodal points, so it contributes \(0\) to \(K_\varphi\). On any other component \(\varphi\) is an eigenfunction with the same \(E\ge1\), hence not constant. So let \(M\) be connected.

**Step 1. Charts.** *Real-analytic isothermal coordinates exist near every point.* In local analytic coordinates \(z\) write \(g=\lambda|dz+\mu\,d\bar z|^2\) with real-analytic \(\lambda>0\), \(|\mu|<1\). Extend \(\mu\) to a holomorphic function \(\mu(z,w)\) near \((z_1,\bar z_1)\) and solve \(\zeta_w=\mu\zeta_z\), \(\zeta(z,\bar z_1)=z\), by Cauchy–Kovalevskaya. On \(w=\bar z\) this gives \(d\zeta=\zeta_z(dz+\mu\,d\bar z)\), so \(g=\lambda|\zeta_z|^{-2}|d\zeta|^2\), and \(\zeta\) is a local diffeomorphism near \(z_1\) because \(\zeta_z(z_1,\bar z_1)=1\) and \(|\mu|<1\).

By scaling the coordinate and by compactness there are finitely many real-analytic charts \(\chi_i:U_i\to\mathbb C\) with \(\chi_i(U_i)\supset\bar D_3\), \(M=\bigcup_i\chi_i^{-1}(D_1)\), and \(g=e^{2\psi_i}|dz|^2\) with \(\psi_i\) real-analytic near \(\bar D_3\). By compactness there are \(A_0\ge1\) and \(\sigma_0\in(0,1)\) such that, for every \(i\), \(|\psi_i|+|\nabla\psi_i|\le A_0\) on \(D_{5/2}\), and \(\psi_i(z)=\Psi_i(z,\bar z)\) with \(\Psi_i\) holomorphic and \(|\Psi_i|\le A_0\) on \(\{z\in D_{5/2},\ |w-\bar z|<\sigma_0\}\).

Fix one chart, drop the index, and write \(\varphi\) and \(Z\) also for their images in the chart. The equation becomes \(\Delta\varphi+Ee^{2\psi}\varphi=0\) with the flat Laplacian.

**Step 2. Rescaling.** Let \(r=\kappa E^{-1/2}\le\kappa\), where \(\kappa=\kappa(M,g)\in(0,1)\) is so small that
\[
61\kappa<\tfrac12,\qquad120\kappa<\sigma_0,\qquad\kappa^2e^{2A_0}\le10^{-4},\qquad2^{J}\kappa<a_6h .
\]
Here \(J\) is the least integer with \(2^{J}\ge41e^{2A_0}\), and \(a_6h\) is from (DF1). For \(z_0\in D_2\) put \(u(\zeta)=\varphi(z_0+r\zeta)\). Then \(\Delta u+Vu=0\) with \(V(\zeta)=\mathcal V(\zeta,\bar\zeta)\) and
\[
\mathcal V(\zeta,\eta)=r^2E\,e^{2\Psi(z_0+r\zeta,\ \bar z_0+r\eta)}=\kappa^2e^{2\Psi(z_0+r\zeta,\ \bar z_0+r\eta)} .
\]
For \(\zeta,\eta\in D_{60}\) the arguments lie in the domain of \(\Psi\), because \(|z_0+r\zeta|<\frac52\) and \(r|\eta-\bar\zeta|\le120\kappa<\sigma_0\). So \(|\mathcal V|\le10^{-4}\). Also \(u\) is real-analytic near \(\bar D_{60}\), and \(u\not\equiv0\) because \(\varphi\not\equiv0\) is real-analytic on the connected \(M\). So the setting (S) holds, with
\[
N=N(z_0)=\log\frac{\max_{\bar D(z_0,40r)}|\varphi|}{\max_{\bar D(z_0,r)}|\varphi|} ,
\]
a continuous function of \(z_0\in D_2\).

**Step 3. Supremum: \(1+N(z_0)\le C\sqrt E\).** On \(D_{5/2}\), \(e^{-A_0}|dz|\le ds_g\le e^{A_0}|dz|\). Let \(P=\chi^{-1}(z_0)\). Comparing lengths of curves in \(D(z_0,41r)\subset D_{5/2}\) we get, in the chart, \(\bar D(z_0,40r)\subset B(P,41e^{A_0}r)\subset B(P,2^{J}e^{-A_0}r)\) and \(B(P,e^{-A_0}r)\subset D(z_0,r)\). Apply (DF1) \(J\) times, with \(\delta=2^je^{-A_0}r<a_6h\) for \(j=0,\dots,J-1\):
\[
\max_{\bar D(z_0,40r)}|\varphi|\le e^{J(C_9\sqrt E+C_{10})}\max_{\bar D(z_0,r)}|\varphi| .
\]
Since \(E\ge1\), the claim follows.

**Step 4. Mean: \(\int_{D_2}(1+N(z_0))\,dA(z_0)\le C\).** Proposition 8, scaled back, reads \(N(z_0)\le C(1+r^{-1}|Z\cap D(z_0,50r)|)\). By Fubini and \(50r<\frac12\),
\[
\int_{D_2}|Z\cap D(z_0,50r)|\,dA(z_0)\le\pi(50r)^2\,|Z\cap D_{5/2}| .
\]
By (DF2), \(|Z\cap D_{5/2}|\le e^{A_0}\mathcal H^1_g(Z)\le C\sqrt E\). So the integral in the claim is at most \(C(1+r\sqrt E)=C(1+\kappa)\).

*(DF2) for bounded \(E\).* By Lemma 4(c), scaled back, and Step 3, \(|Z\cap D(z_0,r)|\le Cr(1+N(z_0))\le Cr\sqrt E\). Cover \(D_1\) by at most \(Cr^{-2}\) such discs. This gives \(|Z\cap D_1|\le Cr^{-1}\sqrt E=CE/\kappa\) in every chart, so \(\mathcal H^1_g(Z)\le CE\le C\sqrt{E_0}\sqrt E\) if \(E\le E_0\).

**Step 5. Curvature in the chart.** \(\int|k_0||dz|\) is invariant under scaling, so Proposition 6 gives \(\int_{Z_{reg}\cap D(z_0,r)}|k_0||dz|\le C(1+N(z_0))^2\). For \(z\in D_1\) the disc \(D(z,r)\) lies in \(D_2\). By Fubini and Steps 3 and 4,
\[
\pi r^2\int_{Z_{reg}\cap D_1}|k_0||dz|\le\int_{D_2}\Big(\int_{Z_{reg}\cap D(z_0,r)}|k_0||dz|\Big)dA(z_0)\le C\int_{D_2}(1+N)^2dA\le C\sup_{D_2}(1+N)\int_{D_2}(1+N)\,dA\le C\sqrt E .
\]
Since \(r^{-2}=E/\kappa^2\),
\[
\int_{Z_{reg}\cap D_1}|k_0||dz|\le C\,E^{3/2}.
\]

**Step 6. Geodesic curvature.** For \(g=e^{2\psi}|dz|^2\) the connection is \(\nabla_XY=D_XY+X(\psi)Y+Y(\psi)X-\langle X,Y\rangle\nabla\psi\). If \(T\) is the Euclidean unit tangent, \(\mathbf n\) the Euclidean unit normal and \(D_TT=k_0\mathbf n\), the normal component of \(\nabla_TT\) is \(k_0-\partial_{\mathbf n}\psi\). Passing to unit vectors of \(g\) gives \(|k_g|\,ds_g=|k_0-\partial_{\mathbf n}\psi|\,|dz|\le(|k_0|+A_0)|dz|\). The extra term contributes at most \(A_0|Z\cap D_1|\le C\sqrt E\) by (DF2). The sets \(\chi_i^{-1}(D_1)\) cover \(M\), so summing over the finitely many charts,
\[
K_\varphi\le\sum_i\int_{Z_{reg}\cap D_1}(|k_0|+A_0)\,|dz|\le C\,E^{3/2}+C\sqrt E\le C(M,g)\,E^{3/2}.\qquad\blacksquare
\]

## 4. What the proof really gives, and where a power is lost

The proof shows, with \(N_i\) the function \(N\) in the chart \(i\),
\[
K_\varphi\le C\,E\sum_i\int_{D_2}(1+N_i)^2\,dA+C\sqrt E .
\]
The factor \(\sqrt E\) is lost in one place only, \(\int(1+N)^2\le\sup(1+N)\cdot\int(1+N)\). I do not claim that \(3/2\) is sharp, and I know no example with \(K_\varphi\gg E\).

*Not proved and not used:* the numerics below suggest that the local exponent 2 is not sharp and that \(C(1+N)\log(2+N)\) may be the truth. With such a local bound the same global argument would give \(K_\varphi\le CE\log(2+E)\). I have only heuristics for this.

## 5. Numerical check

Method: contour lines on fine grids, projected to the zero set by Newton steps; curvature as the total turning of the normal \(\nabla u/|\nabla u|\); on curved surfaces with the correction of Step 6. The checks are sanity tests in double precision, not part of the proof. In the local tests the outer radius in \(N\) is smaller than \(40\): \(N\) compares \(D_4\) with \(D_1\) for Lemma 4 and for the solutions with \(V=k^2\) in Proposition 6, \(D_8\) with \(D_1\) for Lemma 5, and \(D_2\) with \(D_1\) for harmonic polynomials. This makes \(N\) smaller, so these upper bounds are tested in a stricter form. Proposition 8 is tested in a scaled-down form, with radii \(1,4,5\) instead of \(1,40\) and \(45\) to \(50\).

**Code checks with known answers.**

- \(u=\operatorname{Re}z^m-10^{-4}\) in \(D_1\): \(K=3.1414,\ 6.2828,\ 12.5656,\ 21.9897\) for \(m=2,3,5,8\); the limit value \(\pi(m-1)\) is \(3.1416,\ 6.2832,\ 12.5664,\ 21.9911\).
- Zonal harmonics on the sphere, \(l=5,10,20\): \(K=18.154,\ 38.964,\ 78.913\), equal to the exact \(2\pi\sum_j|\cos\theta_j|\) in all digits shown.
- Sectoral harmonics (all nodal lines are geodesics, exact \(K=0\)), \(l=10,20,40\), region \(|z|>0.3\) in both stereographic charts: \(K\le5\cdot10^{-11}\). My first run with \(|z|>0.05\) gave a wrong \(K\approx20\) for \(l=20,40\), because the grid did not resolve the lines near the poles.

**Local lemmas.** Largest value found:

| Statement | Quantity | Largest value | Allowed by the proof |
|---|---|---|---|
| Lemma 0(ii) | integral of the Green function over [-T,T], divided by T times its value at 0 | 2.99 | 14 |
| Lemma 0(ii) | same for the harmonic part | 2.39 | 6 |
| Lemma 1(ii) | max of the extension on the half bidisc / max of v (400 random solutions, V = 1e-4, R = 60) | 1.06 | 8 |
| Lemma 2 | range of p for V = 1e-4 | 1 to 1.0965 | 0.9 to 1.1 |
| Lemma 4(b) | integral of n over theta / (1+N) | 1.25 | C |
| Lemma 4(c) | length in D_1 / (1+N) | 0.92 | C |
| Lemma 4(c) | length in D(zeta,rho) / (rho(1+N)) | 0.54 | C |
| Lemma 4(d) | visual angle / (1+N) | 0.92 | C |
| (5a) | n / (1+N) | 0.51 | C |
| (5c) | gradient of s / (1+log(1+N)+log(1/delta)), on Z where delta > 0.12 | 0.016 | C |
| Prop. 6 | K / (1+N)^2, solutions with V = k^2, k = 0.02 and 0.3 | 0.29 | C |
| Prop. 6 | K / (1+N)^2, random harmonic polynomials, degree 4 to 183 | 0.69 (0.036 with radii 40 and 1 as in (S)) | C |
| Prop. 6 | K / (1+N)^2, maximised by hill climbing, degree 2 to 12 | 1.13 (degree 4), 0.65 (degree 12) | C |
| Lemma 7 | log of left side / log of right side, 4000 random trials | 0.28 | 1 |
| Prop. 8 | N / (1 + number of sign changes on a circle) | 0.63 | C |

**Similarity principle.** For \(V=k^2\), \(k=0.1,0.2,0.25\) on \(D_8\) (18 solutions), Cauchy's integral formula reproduces \(F=e^{-s}g\) with relative error between \(8\cdot10^{-7}\) and \(4\cdot10^{-4}\); for \(g\) itself it fails by \(4\cdot10^{-2}\) to \(3\cdot10^{-1}\). For Proposition 8 (three solutions): \(\bar\partial f=(\bar\partial\log p)\bar f\) holds up to \(1.6\cdot10^{-5}\), \(\Phi\) is holomorphic up to \(1.3\cdot10^{-5}\), \(\sigma\) is real on the circle up to \(4.4\cdot10^{-3}\) (grid error), and \(\operatorname{Re}\Phi\) has the sign of \(u\) there.

**Is the local exponent 2 attained?** For \(u=\operatorname{Re}f\), \(f\) a polynomial whose \(n=2,4,8,16,32\) zeros form nested pairs of clusters (each scale 12 times smaller than the previous one): \(K=2.87,\ 10.67,\ 31.1,\ 83.1,\ 208\). So \(K/n^2\) falls from \(0.72\) to \(0.20\), while \(K/(n\log_2(2n))\) stays between \(0.72\) and \(1.08\). This is the basis of the unproved remark in section 4.

**Global.** \(N\) is sampled at random centres with \(r=0.7E^{-1/2}\) and radii \(4r\) and \(r\), so the maxima of \(N\) are sampled maxima.

| Surface and eigenfunctions | K/E | K/E^{3/2} | mean of N | max N / sqrt(E) |
|---|---|---|---|---|
| Sphere, random, l = 5, 10, 20, 40 | 1.32, 1.46, 1.37, 1.40 | 0.240, 0.139, 0.067, 0.035 | 0.45 to 0.48 | 0.32, 0.17, 0.09, 0.04 |
| Sphere, sectoral or tesseral plus small perturbation, l = 10, 20, 40 | 0.34 to 1.69 | at most 0.16 | 0.37 to 0.91 | at most 0.39 |
| Sphere, pure sectoral, l = 10, 20, 40 | 0 | 0 | 1.02, 1.43, 1.63 | up to 1.26 |
| Flat torus, E = 25, 65, 325, 1105 (two choices of coefficients) | 4.4 to 5.8 | from 1.16 down to 0.13 | 0.49 to 0.54 | 0.49 down to 0.06 |
| Torus with the metric of a generic trigonometric polynomial psi, 112 eigenfunctions, E from 1.7 to 94.6 | 6.06 at most | maxima 4.17, 1.68, 0.99, 0.67 on E in [1,10), [10,30), [30,60), [60,95) | at most 0.59 | from 1.47 down to 0.28 |

This agrees with the proof: the mean of \(N\) stays bounded, \(\sup N\) can be of order \(\sqrt E\) (sectoral harmonics at the poles), and \(K/E^{3/2}\) stays bounded. In all examples even \(K/E\) stays bounded.

The quantity that the proof bounds by \(C\sqrt E\) is the mean of \((1+N)^2\). For pure sectoral harmonics, the worst case here, it was \(5.8,\ 10.8,\ 12.1\) for \(l=10,20,40\), against \(\sqrt E=10.5,\ 20.5,\ 40.5\). In all other rows it was at most \(4.8\).

## 6. Reading as a hostile referee

1. *Why divide by \(p\)?* For \(\partial u\) one has \(\bar\partial(2\partial u)=-\frac12Vu\), which is not a bounded multiple of \(\partial u\) at critical points off \(Z\). After division by \(p\) the zero-order term is gone and \(\bar\partial g=qg\) with bounded \(q\).
2. *Room for the discs.* The base point \(x_*\) of (5a) can lie on \(|z|=1\), so \(\bar D(x_*,6)\) reaches \(|z|=7\). An earlier version had \(F\) only on \(D_4\), which is not enough. It is now defined on \(D_8\).
3. *Truncation \(\delta\le1\).* It keeps \(D(z,\delta)\) inside \(D_2\), where all zeros of \(F\) are among the \(\zeta_j\). It also covers \(n=0\).
4. *Is \(s\) differentiable?* Not at critical points in general. (5c) is used only on \(Z_{reg}\), where \(F\ne0\), and the logarithm in it is integrable along \(Z\) by Lemma 4(e).
5. *Lines contained in \(Z\).* There \(n_\zeta=\infty\). The estimate in 4(b) holds with values in \([0,\infty]\), and the finite right side shows that such directions form a null set.
6. *Multiplicity.* \(n_\zeta\) counts points, Lemma 0 counts zeros with multiplicity; the inequality goes the right way.
7. *Singular points of \(Z\).* Only \(Z_{reg}\) is integrated, and singular points are isolated. No smoothness of \(\varphi\)'s nodal set is assumed, and no perturbation argument is used.
8. *Small radii in (DF1).* Step 3 uses balls of radius about \(E^{-1/2}\). Theorem 4.2(ii) allows every \(\delta<a_6h\), and its constants do not depend on \(\delta\). It is used a fixed number \(J\) of times.
9. *Large \(\lambda\) in (DF2).* Covered for bounded \(E\) in Step 4.
10. *Is Step 4 circular?* No. Proposition 8 bounds \(N\) by the length, and the length bound is (DF2), whose proof does not use curvature.
11. *Uniformity.* \(A_0,\sigma_0,\kappa,J\) and the number of charts depend only on \((M,g)\); the constants of section 2 are absolute because \(\varepsilon_1=10^{-4}\) is fixed.
12. *Where is \(E\ge1\) used?* For \(r\le\kappa\) and for absorbing constants into \(\sqrt E\).
13. *Where is analyticity used?* For the holomorphic extension \(\mathcal V\) (Lemma 1(ii), Lemma 4) and in (DF2).
14. *Orientability.* Not needed: all estimates are local and use absolute values.

I found no remaining gap. The constant \(C(M,g)\) is not computed.

## 7. Verdict line

**RECONSTRUCTED** (the full bound \(K_\varphi\le C(M,g)\,E^{3/2}\) is proved).