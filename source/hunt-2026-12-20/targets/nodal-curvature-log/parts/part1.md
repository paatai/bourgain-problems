# P257: total curvature of nodal lines, the bound K_phi <= C_M E on real-analytic surfaces

Curated by Paata Ivanisvili

**Status: SOLVED-CLAIM, not audited, not reconstructed.** Written by an AI worker (Grok Build), 22 December 2026. Numerics are sanity checks only and are not used in the proof.

The target of this folder was \(K_\varphi\le C_M\,E\log(2+E)\). The local bound \(C(1+N)\log(2+N)\) that was asked for is proved (Theorem 3). It comes in a sharper form, with the number of critical points inside the logarithmic term, and a global argument (section 6) then removes the logarithm. The final bound is \(K_\varphi\le C_M\,E\), the estimate of Bourgain and Rudnick for the torus.

## 0. Results

\(M\) is a compact surface without boundary with a \(C^\infty\) Riemannian metric \(ds^2\), \(\Delta\) is its Laplacian, \(\varphi\) a real eigenfunction, \(\Delta\varphi+E\varphi=0\), \(E\ge1\). \(Z=\{\varphi=0\}\), \(\mathrm{Sing}=\{\varphi=0,\ \nabla\varphi=0\}\), \(Z_{reg}=Z\setminus\mathrm{Sing}\). For \(p\in\mathrm{Sing}\) let \(k_p\ge2\) be the order of vanishing of \(\varphi\) at \(p\). \(\mathcal H^1\) is length, and
\[
K_\varphi=\int_{Z_{reg}}|k_g|\,d\mathcal H^1 ,\qquad S_\varphi=\sum_{p\in\mathrm{Sing}}(k_p-1),
\]
with \(k_g\) the geodesic curvature.

**Theorem 1 (smooth metrics).** There is a constant \(C_M\) depending only on \((M,ds^2)\) such that for every real eigenfunction with \(E\ge1\)
\[
K_\varphi\le C_M\big(E+\sqrt E\;\mathcal H^1(Z)\big),\qquad S_\varphi\le C_M\,E .
\]

(It is known that \(\mathcal H^1(Z)\ge c_M\sqrt E\) on every surface; Dong's paper quoted below attributes this to Brüning and to Yau. So Theorem 1 says that the mean value of \(|k_g|\) over the nodal set is at most \(C\sqrt E\). This remark is not used.)

**Theorem 2 (real-analytic metrics; the question of Bourgain and Rudnick).** If \(M\) and \(ds^2\) are real-analytic, then for every real eigenfunction with \(E\ge1\)
\[
K_\varphi\le C_M\,E .
\]
The same bound, with another \(C_M\), holds for the total curvature in the sense of inscribed polygons, both for the supremum (1.14) and for the limit (1.15) of the paper of Bourgain and Rudnick (Lemma 14 in section 8). \(C_M\) is not computed.

Theorem 2 follows from Theorem 1 and the upper bound \(\mathcal H^1(Z)\le C_M\sqrt E\) of Donnelly and Fefferman (real-analytic case). This is the only non-textbook result that is used. (For \(C^\infty\) metrics the best refereed upper bound for the length that I know is \(\mathcal H^1(Z)\le CE^{3/4-\beta}\) with a universal \(\beta\in(0,\frac14)\), by Logunov and Malinnikova. It gives \(K_\varphi\le C_ME^{5/4-\beta}\). A recent unrefereed manuscript claims \(\mathcal H^1(Z)\le C\sqrt E\) for all smooth surfaces. If it is correct, then \(K_\varphi\le C_ME\) for every \(C^\infty\) metric. See section 8.)

**Theorem 3 (local bound).** Let \(u\) be a real solution of \(\Delta u+Vu=0\) near \(\bar D_{12}\), with \(V\) as in (S) of section 1, for instance \(u\) harmonic. Put \(N=\log\big(\max_{\bar D_8}|u|/\max_{\bar D_1}|u|\big)\). If \(u\) has a zero in \(D_1\), let \(n\) be the number of critical points, with multiplicity, of \(u/p\) in \(\bar D_2\), where \(p\) is the positive solution of Lemma 1 (\(p=1\) if \(V=0\)). Then \(n\le C(1+N)\), and the curvature \(k_0\) of the nodal lines satisfies
\[
\int_{Z_{reg}\cap D_1}|k_0|\,d\mathcal H^1\le C\big(1+N+n\log(2+n)\big)\le C'(1+N)\log(2+N),
\]
with absolute constants.

**Idea.** *Local part.* On a nodal line of \(u=\operatorname{Re}f\) put \(g=f'\), \(W=g'/g\), \(P=g/W\). The curvature is \(|g||\operatorname{Re}(1/P)|\), and \(\arg P\) satisfies a differential equation along the line. It shows that the curvature is at most \(2\,d(\text{bounded angle})\) plus an error \(2|W||\operatorname{Im}(1/W)'|\), as long as \(1+\operatorname{Re}(1/W)'\ge\frac12\). The error and the set where the condition fails are both controlled by one functional \(\mathcal Q\) of the critical points \(\zeta_j\): with \(a_j=1/(z-\zeta_j)\),
\[
\mathcal Q\approx\frac{\sum_{j,k}|a_j-a_k||a_j||a_k|}{\sum_j|a_j|} .
\]
\(\mathcal Q\) vanishes for a multiple critical point, and \(\iint\mathcal Q\,dA\le C\,n\log n\) for every configuration, because of two exact identities in the scale variable (Lemma 4). *Global part.* Up to \(O(1)\) per disc, \(n\) is bounded by the mass of \(\Delta\log(|\nabla\varphi|^2+\frac E2\varphi^2)+CE\) (Dong's function). A concentration of this mass produces a large gradient of Dong's function in a much larger disc, and the \(L^1\) norm of this gradient is bounded by \(CE^{1/2}\) times the mean of \(1+N\). So large \(n\) is rare: the part of the mass in discs with \(n\approx s\) is only \(O(s^{-1/2})\) of the total. Hence \(\sum n\log(2+n)\le CE\), where the sum is over \(\approx E\) discs of radius \(\approx E^{-1/2}\).

## 1. Conventions, charts, scaling

\(D(a,\rho)\) is an open disc in \(\mathbb C\), \(D_\rho=D(0,\rho)\), \(dA\) is area, \(d\ell\) is Euclidean arc length and \(|\Gamma|\) Euclidean length. \(\partial=\partial_z\), \(\bar\partial=\partial_{\bar z}\), and \(\Delta=4\partial\bar\partial\) in the plane. \(C\) denotes constants \(\ge1\) that may change from line to line. In sections 2 to 5 and in section 7 they are absolute. In sections 6 and 8 they depend only on \((M,ds^2)\).

\(M\) may be assumed connected: on a component where \(\varphi\equiv0\) there is nothing to prove (we put \(Z=\emptyset\) there), and on any other component \(\varphi\) is an eigenfunction with the same \(E\).

**Charts.** By the existence of isothermal coordinates (textbook) and compactness there are finitely many smooth charts \(\chi_i:U_i\to\mathbb C\) with \(\chi_i(U_i)\supset\bar D_3\), \(M=\bigcup_i\chi_i^{-1}(D_1)\), and \(ds^2=e^{2\psi_i}|dz|^2\), with \(|\psi_i|+|\nabla\psi_i|\le A_0\) on \(D_{5/2}\). Fix a chart, drop the index and write \(\varphi\), \(Z\) also for the images in the chart. Then \(\Delta\varphi+Ee^{2\psi}\varphi=0\) with the flat Laplacian.

**Scaling.** Let \(r=\kappa E^{-1/2}\le\kappa\), where \(\kappa=\kappa(M)\in(0,1)\) is fixed so small that
\[
100\kappa\le1,\qquad \kappa^2e^{2A_0}\le\tfrac1{400},\qquad 2A_0\kappa\le1 . \tag{1.1}
\]
For \(z_0\in D_2\) put \(u(\zeta)=\varphi(z_0+r\zeta)\). For \(|\zeta|\le12\) the point \(z_0+r\zeta\) is in \(D_{5/2}\), and \(\Delta u+Vu=0\) with \(V(\zeta)=\kappa^2e^{2\psi(z_0+r\zeta)}\). So the following holds.

**(S)** \(V\) is real and \(C^\infty\) near \(\bar D_{12}\), \(0\le V\le\frac1{400}\), \(|\nabla V|\le1\). \(u\) is real and \(C^\infty\) near \(\bar D_{12}\), \(\Delta u+Vu=0\), and \(m(1)>0\), where \(m(\rho)=\max_{\bar D_\rho}|u|\).

For the functions \(u\) above, \(m(1)>0\) because \(\varphi\) does not vanish on an open set (unique continuation, textbook), and moreover \(V\ge\theta:=\kappa^2e^{-2A_0}>0\). In (S) put
\[
N=\log\frac{m(8)}{m(1)}\ge0,\qquad Z=\{u=0\},\qquad Z_{reg}=\{u=0,\nabla u\ne0\}.
\]

## 2. Local set-up

Throughout sections 2 to 5 we assume (S). We use the textbook interior estimate
\[
|\nabla f(a)|\le C\big(R^{-1}\sup_{D(a,R)}|f|+R\sup_{D(a,R)}|\Delta f|\big). \tag{2.1}
\]

**Lemma 1.** There is a real \(p\in C^\infty(D_{12})\) with \(\Delta p+Vp=0\), \(0.9\le p\le1.1\), and \(|\nabla\log p|+|\nabla^2\log p|\le C\) on \(D_{11}\). (\(p=1\) if \(V=0\).)

*Proof.* Let \(\mathcal Gf\) be the Green potential of \(f\) in \(D_{12}\): \(-\Delta\mathcal Gf=f\), \(\mathcal Gf=0\) on \(\partial D_{12}\). Since \(\mathcal G1=(144-|z|^2)/4\le36\), the map \(f\mapsto\mathcal G(Vf)\) has norm at most \(0.09\) on \(C(\bar D_{12})\). So there is \(p\in C(\bar D_{12})\) with \(p=1+\mathcal G(Vp)\), \(\max|p|\le1/0.91<1.1\) and \(|p-1|\le0.09\max|p|<0.1\). By elliptic regularity \(p\) is smooth in \(D_{12}\) and \(\Delta p=-Vp\). By (2.1), \(|\nabla p|\le C\) on \(D_{11.5}\). The derivatives \(\partial_ip\) satisfy \(\Delta\partial_ip=-\partial_i(Vp)=O(1)\) there, and (2.1) again gives \(|\nabla^2p|\le C\) on \(D_{11}\). ∎

Put \(w=u/p\) in \(D_{12}\). From \(0=\Delta(pw)+Vpw=p\Delta w+2\nabla p\cdot\nabla w\) we get
\[
\Delta w+2\nabla\log p\cdot\nabla w=0,\qquad\text{i.e.}\quad\operatorname{div}(p^2\nabla w)=0. \tag{2.2}
\]
\(w\) has the zeros and signs of \(u\). By the maximum principle, *if \(w\ne0\) on a circle \(\partial D_t\), \(t<12\), then \(w\neq0\) in \(D_t\)*. By (2.1), applied to \(u\), and Lemma 1,
\[
|\nabla u|+|\nabla w|\le C\,m(8)\ \text{ on }\bar D_7,\qquad |\nabla w|\le C\,m(1)\ \text{ on }\bar D_{1/2}. \tag{2.3}
\]

**The complex gradient.** Put \(g=2\partial w=w_x-iw_y\), so \(|g|=|\nabla w|\) and \(dw=\operatorname{Re}(g\,dz)\). Put \(A=-\bar\partial\log p\). For real functions \(\nabla\alpha\cdot\nabla\beta=2(\partial\alpha\,\bar\partial\beta+\bar\partial\alpha\,\partial\beta)\), so (2.2) gives
\[
\bar\partial g=\tfrac12\Delta w=-\nabla\log p\cdot\nabla w=Ag+\bar A\bar g . \tag{2.4}
\]
Let \(q=A+\bar A\,\bar g/g\) where \(g\ne0\), and \(q=0\) where \(g=0\). Then \(\bar\partial g=qg\) and \(|q|\le2|A|\le C\) in \(D_{11}\). Put
\[
s(z)=\frac1\pi\int_{D_8}\frac{q(\xi)}{z-\xi}\,dA(\xi),\qquad F=e^{-s}g\ \text{ in }D_8 .
\]
By the standard estimates for the Cauchy transform of a bounded function there is an absolute \(B_0\) with
\[
|s(z)|\le B_0,\qquad|s(z)-s(z')|\le B_0|z-z'|^{1/2}\qquad(z,z'\in D_8), \tag{2.5}
\]
and \(\bar\partial s=q\) in \(D_8\) in the sense of distributions. Moreover \(\|\partial s\|_{L^3(\mathbb C)}\le C\), because \(\partial s\) is, up to sign, the Beurling transform of \(q\mathbf 1_{D_8}\), which is bounded on \(L^3\) and is an isometry on \(L^2\) (textbook). *\(s\) is \(C^1\) near every point where \(g\ne0\)*, because \(q\) is smooth there.

*\(F\) is holomorphic in \(D_8\).* \(s\) is continuous with derivatives in \(L^2_{loc}\) and \(g\) is smooth, so \(\bar\partial F=e^{-s}(\bar\partial g-qg)=0\) in the sense of distributions, and Weyl's lemma applies. (If \(V=0\) then \(p=1\), \(A=q=s=0\) and \(F=g=f'\) for \(u=\operatorname{Re}f\).)

**Lemma 2.** Suppose \(Z\cap D_1\neq\emptyset\). Then \(F\not\equiv0\). Let \(\zeta_1,\dots,\zeta_n\) be the zeros of \(F\) in \(\bar D_2\), with multiplicity. There is an absolute constant \(C_0\ge1\) such that with \(H:=C_0(1+N)\)
\[
n\le H,\qquad \frac{F'}F=\sum_{j=1}^n\frac1{z-\zeta_j}+h\ \text{ in }D_2,\qquad h\text{ holomorphic},\quad|h|+|h'|\le H\ \text{ on }D_{3/2}.
\]

*Proof.* Take \(x_1\in\bar D_1\) with \(|u(x_1)|=m(1)\) and \(x_2\in D_1\) with \(w(x_2)=0\). The segment \([x_2,x_1]\subset\bar D_1\) has length at most \(2\) and \(|w(x_1)|\ge m(1)/1.1\), so \(\max_{\bar D_1}|g|\ge m(1)/2.2\). By (2.3), \(\max_{\bar D_7}|g|\le Cm(8)\). Let \(M_F=\max_{\bar D_7}|F|\) and let \(x_*\in\bar D_1\) be a point where \(|F|\) is maximal on \(\bar D_1\). By (2.5)
\[
\log\frac{M_F}{|F(x_*)|}\le N+C .
\]
Jensen's formula in \(D(x_*,6)\subset D_7\) gives \(\sum\log\frac6{|x_*-\zeta_j|}\le N+C\), and \(|x_*-\zeta_j|\le3\), so \(n\le C(1+N)\). Let \(F_1=F/\prod_j(z-\zeta_j)\). It is holomorphic in \(D_8\) and has no zeros in a neighbourhood of \(\bar D_2\). On \(|z|=7\) all \(|z-\zeta_j|\ge5\), so \(|F_1|\le M_F\) on \(\bar D_7\) by the maximum principle, and \(|F_1(x_*)|\ge3^{-n}|F(x_*)|\). So \(L=\log(M_F/|F_1|)\) is \(\ge0\) and harmonic near \(\bar D_2\), and \(L(x_*)\le C(1+N)\). By Harnack's inequality \(L\le C(1+N)\) on \(D_{15/8}\), so \(|\nabla L|+|\nabla^2L|\le C(1+N)\) on \(D_{3/2}\). With \(h=F_1'/F_1\) we have \(|h|=|\nabla L|\) and \(|h'|\le|\nabla^2L|\). Choose \(C_0\) larger than the constants that occurred. ∎

**Lemma 3 (singular points).** Suppose \(Z\cap D_1\ne\emptyset\), and let \(\zeta\in D_2\) with \(u(\zeta)=0\), \(\nabla u(\zeta)=0\). Then \(F(\zeta)=0\). If \(k-1\) is the order of this zero of \(F\), then \(\zeta\) has a neighbourhood \(U\) such that \(Z_{reg}\cap U\) consists of \(2k\) disjoint \(C^1\) arcs, each with one end at \(\zeta\) and the other end on \(\partial U\), and \(k\) is the order of vanishing of \(u\) at \(\zeta\).

*Proof.* \(\nabla u=p\nabla w+w\nabla p\), so \(w(\zeta)=0\), \(g(\zeta)=0\), \(F(\zeta)=0\). By continuity of \(s\), \(g(\zeta+te^{i\alpha})=bt^{k-1}(e^{i(k-1)\alpha}+o(1))\) as \(t\to0\), uniformly in \(\alpha\), with \(b\neq0\). From \(\partial_tw=\operatorname{Re}(ge^{i\alpha})\) and \(t^{-1}\partial_\alpha w=\operatorname{Re}(ig e^{i\alpha})\),
\[
w=\tfrac{t^k}k\big(\operatorname{Re}(be^{ik\alpha})+o(1)\big),\qquad\partial_\alpha w=t^k\big(-\operatorname{Im}(be^{ik\alpha})+o(1)\big).
\]
So for \(0<t<t_0\) the zeros of \(w\) on the circle \(|z-\zeta|=t\) lie close to the \(2k\) angles with \(\operatorname{Re}(be^{ik\alpha})=0\), there is exactly one zero near each of them, and \(\partial_\alpha w\ne0\) there. By the implicit function theorem \(Z\cap\{0<|z-\zeta|<t_0\}\) consists of \(2k\) arcs \(\alpha=\alpha_i(t)\), \(0<t<t_0\). The first formula also gives the order of vanishing. ∎
