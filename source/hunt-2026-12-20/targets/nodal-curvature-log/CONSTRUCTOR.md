# P257: total curvature of nodal lines, the bound K_phi <= C_M E on real-analytic surfaces

Curated by Paata Ivanisvili

**Status: proved, checked by AI agents only; no human has checked it.** `AUDIT.md` (final, 12:49 UTC): VALID WITH MINOR FIXES, no gap. `BLIND.md`: RECONSTRUCTED, with a different proof, for Theorem 1, the bound \(K_\varphi\le C_ME\) of Theorem 2, and Theorem 3 for harmonic functions. The bound for inscribed polygons (Lemma 14), Theorem 3 with \(V\ne0\), Proposition 13 and the example in 9.3 passed the audit only. Written by an AI worker (Grok Build), 22 December 2026. Numerics are sanity checks only and are not used in the proof.

**Changed after the audited version 5** (11:40 UTC, sha256 `2a19b6213f3ec892975cec623b9cb39eb2d4cb906a6cfda4551db8dc9648e579`): the status line above, this paragraph, and one side remark, which stands in item 2 of the next list and in the last lines of section 8 before the corollary. For the supremum (1.14) the formula "integral of \(|k_g|\) plus exterior angles" is false in general, not only if the curvature of \(M\) is positive; a closed geodesic on a flat torus is an example, too. No statement and no proof was changed. `CONSTRUCTOR-after-audit.diff` is the exact difference. The credits that the audit asks for are in the paper (`papers/p257-total-curvature-nodal-lines-linear-bound.pdf`, 1.3 and 1.4): Donnelly and Fefferman 1990, Corollary 3.4, for \(S_\varphi\le C_ME\), and Zelditch's manuscript of 2017, Section 13.2, for the relation between the curvature of nodal lines and Dong's function.

The target of this folder was \(K_\varphi\le C_M\,E\log(2+E)\). The local bound \(C(1+N)\log(2+N)\) that was asked for is proved (Theorem 3). It comes in a sharper form, with the number of critical points inside the logarithmic term, and a global argument (section 6) then removes the logarithm. The final bound is \(K_\varphi\le C_M\,E\), the estimate of Bourgain and Rudnick for the torus.

**Changes since 09:45** (for the auditor, who has the version of 09:45). No step of the proof of Theorems 1, 2, 3 and Proposition 13 was changed. The differences are:

1. Section 0, after Theorem 1: a remark on the lower bound for \(\mathcal H^1(Z)\). Not used.
2. *Correction of a side statement (found by the auditor).* The version of 09:45 said that the polygonal version of the total curvature is at most \(K_\varphi+\pi S_\varphi\). This is right for the limit (1.15) of Bourgain and Rudnick and false in general for the supremum (1.14). The bound \(\le C_ME\) is true for both. It is now proved for both in Lemma 14 at the end of section 8, and the last sentence of Theorem 2 is changed.
3. Sections 0 and 8: remarks on \(C^\infty\) metrics (length bounds of Logunov and Malinnikova, and of a recent unrefereed manuscript). Not used.
4. Section 8: a corollary at the end, \(|\{\nu>s\}|\le Cs^{-3/2}\). Not used.
5. New sections 10 (numerical tests), 11 (hostile reading) and 12 (sources, what is new, doubts).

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

## 3. The functional \(\mathcal Q\)

This section is about one complex variable only. Let \(n\ge0\), let \(\zeta_1,\dots,\zeta_n\in\bar D_2\) (repetitions allowed), let \(H\ge\max(1,n)\), let \(h\) be holomorphic in \(D_{3/2}\) with \(|h|+|h'|\le H\), and put
\[
W(z)=\sum_{j=1}^n\frac1{z-\zeta_j}+h(z),\qquad D^*=D_{3/2}\setminus\{\zeta_1,\dots,\zeta_n\}.
\]
For \(z\in D^*\) put \(a_j=1/(z-\zeta_j)\) and
\[
A_0=\sum_j|a_j|,\quad A_1=A_0+H,\quad S_0=\sum_j|a_j|^2,\quad S=S_0+H,\quad T=\sum_{j,k}|a_j-a_k|\,|a_j|\,|a_k|,
\]
\[
\mathcal Q=\frac{T+HS_0}{A_1}+H .
\]
We have \(W=\sum a_j+h\) and \(W'=-\sum a_j^2+h'\), so
\[
|W|\le A_1,\qquad|W'|\le S,\qquad S_0\le A_0^2 . \tag{3.1}
\]
Since \(a_j-a_k=(\zeta_j-\zeta_k)a_ja_k\), also
\[
T=\sum_{j,k}|\zeta_j-\zeta_k|\,|a_j|^2|a_k|^2 . \tag{3.2}
\]

**Lemma 4 (integral bound).** \(\displaystyle\int_{D_{3/2}}\mathcal Q\,dA\le C\big(n\log(n+H)+H\big)\le C'\big(n\log(2+n)+H\big).\)

*Proof.* Fix \(j\), put \(c=\zeta_j\), and for \(\rho>0\) define
\[
M(\rho)=\sum_k\min\Big(1,\frac\rho{|c-\zeta_k|}\Big)+H\rho,\qquad R(\rho)=\sum_{|c-\zeta_k|>\rho}\frac\rho{|c-\zeta_k|}+H\rho,\qquad B(\rho)=\sum_{|c-\zeta_k|\le\rho}\frac{|c-\zeta_k|}\rho
\]
(the terms with \(\zeta_k=c\) count \(1\) in \(M\) and \(0\) in \(B\)). Put \(\mathcal E_j(\rho)=\big(B(\rho)+R(\rho)\big)/M(\rho)\).

*Step 1: \(\int_0^{7/2}\mathcal E_j(\rho)\frac{d\rho}\rho\le2\log(n+4H)\).* The function \(M\) is continuous and piecewise \(C^1\), and \(\rho M'(\rho)=R(\rho)\) except at finitely many \(\rho\). So
\[
\int_0^{7/2}\frac RM\frac{d\rho}\rho=\int_0^{7/2}\frac{M'}M\,d\rho=\log\frac{M(7/2)}{M(0+)}\le\log(n+4H),
\]
because \(M(0+)=\#\{k:\zeta_k=c\}\ge1\). The function \(m_*(\rho)=\sum_{|c-\zeta_k|\le\rho}\big(1-\frac{|c-\zeta_k|}\rho\big)\) is also continuous and piecewise \(C^1\), \(\rho m_*'(\rho)=B(\rho)\), and \(1\le m_*\le M\), \(m_*\le n\). So
\[
\int_0^{7/2}\frac BM\frac{d\rho}\rho\le\int_0^{7/2}\frac{m_*'}{m_*}\,d\rho\le\log n .
\]

*Step 2: pointwise bound.* Let \(z\in D^*\) and \(\rho=|z-\zeta_j|<\frac72\). Let \(k\) be such that \(|a_k|\le|a_j|\), i.e. \(|z-\zeta_k|\ge\rho\). Then \(|z-\zeta_k|\ge|c-\zeta_k|-\rho\) too, so \(|z-\zeta_k|\ge\frac12\max(\rho,|c-\zeta_k|)\), and
\[
\sum_{k:|a_k|\le|a_j|}|\zeta_j-\zeta_k||a_k|^2\le4\sum_k\frac{|c-\zeta_k|}{\max(\rho,|c-\zeta_k|)^2}\le\frac4\rho\big(B(\rho)+R(\rho)\big).
\]
For all \(k\), \(|z-\zeta_k|\le\rho+|c-\zeta_k|\le2\max(\rho,|c-\zeta_k|)\), so \(A_1\ge\frac1{2\rho}M(\rho)\). Also \(H\le R(\rho)/\rho\). Hence
\[
\frac1{A_1}\Big(2\sum_{k:|a_k|\le|a_j|}|\zeta_j-\zeta_k||a_k|^2+H\Big)\le\frac{2\rho}{M(\rho)}\cdot\frac{8(B+R)+R}{\rho}\le18\,\mathcal E_j(\rho).
\]
By the symmetry of (3.2), \(T\le2\sum_j|a_j|^2\sum_{k:|a_k|\le|a_j|}|\zeta_j-\zeta_k||a_k|^2\). So
\[
\mathcal Q(z)\le18\sum_{j=1}^n\frac{\mathcal E_j(|z-\zeta_j|)}{|z-\zeta_j|^2}+H .
\]

*Step 3.* Integrate in polar coordinates about each \(\zeta_j\):
\[
\int_{D_{3/2}}\mathcal Q\,dA\le18\sum_{j=1}^n2\pi\int_0^{7/2}\mathcal E_j(\rho)\frac{d\rho}\rho+\tfrac94\pi H\le72\pi\,n\log(n+4H)+\tfrac94\pi H .
\]
If \(n\le\sqrt H\), then \(n\log(n+4H)\le\sqrt H\log(5H)\le CH\). If \(n>\sqrt H\), then \(\log(n+4H)\le\log(5n^2)\le C\log(2+n)\). ∎

*Remark.* The number of scales that carry critical points does not enter, only \(\log M(7/2)-\log M(0+)\). This is the "telescoping lemma" of the notes as an identity.

For \(z\in D^*\) with \(W(z)\ne0\) let \(Y=1/W\), so \(Y'=-W'/W^2\). Fix \(\delta=\frac1{100}\).

**Lemma 5 (pointwise dichotomy).** Let \(z\in D^*\).

(a) If \(\mathcal Q(z)<\delta S_0(z)\), then \(|W|\ge\frac12A_1\), \(|W|^2\ge\frac34S\) and \(\operatorname{Re}Y'>0\) at \(z\).

(b) If \(W(z)\ne0\), then \(|W|^2\,|\operatorname{Im}Y'|\le101\,\mathcal Q\) at \(z\).

*Proof.* (a) The hypothesis implies \(n\geq1\) and, by the definition of \(\mathcal Q\),
\[
H<\delta S_0,\qquad H<\delta A_1,\qquad T<\delta S_0A_1 .
\]
So \(A_1<A_0/(1-\delta)\) and \(T<2\delta S_0A_0\). Since \(T=\sum_k|a_k|\big(\sum_j|a_j||a_j-a_k|\big)\), there is an index \(k\) such that \(a:=a_k\) satisfies
\[
\sum_j|a_j||a_j-a|\le\frac T{A_0}<2\delta S_0 . \tag{3.3}
\]
Hence \(S_0\le\sum_j|a_j|(|a|+|a_j-a|)\le A_0|a|+2\delta S_0\), so \(A_0|a|\ge(1-2\delta)S_0\).

Put \(e=a/|a|\), \(e_j=a_j/|a_j|\). Then \(|e_j-e|\le2|a_j-a|/|a|\) and \(|e_j-e|\le2|a_j-a|/|a_j|\). With (3.3),
\[
\sum_j|a_j||e_j-e|\le\frac{4\delta S_0}{|a|}\le\frac{4\delta}{1-2\delta}A_0\le5\delta A_0,\qquad
\sum_j|a_j|^2|e_j^2-e^2|\le4\sum_j|a_j||a_j-a|\le8\delta S_0 .
\]
As \(|h|\le H<\delta A_1\le2\delta A_0\) and \(|h'|\le H<\delta S_0\), we get
\[
W=A_0e(1+\eta_1),\ |\eta_1|\le7\delta,\qquad W'=-S_0e^2(1+\eta_2),\ |\eta_2|\le9\delta .
\]
So \(|W|\ge0.93A_0\ge0.93\cdot0.99A_1\), and \(|W|^2\ge0.86A_0^2\ge0.86S_0\ge\frac{0.86}{1.01}S\ge\frac34S\). Finally \(Y'=\frac{S_0}{A_0^2}\cdot\frac{1+\eta_2}{(1+\eta_1)^2}\), and the argument of the last fraction is at most \(\arcsin(0.09)+2\arcsin(0.07)<\frac\pi2\) in modulus.

(b) We have \(|W|^2|\operatorname{Im}Y'|=|\operatorname{Im}(W'\bar W^2)|/|W|^2\). If \(\mathcal Q\ge\delta S_0\), this is at most \(|W'|\le S_0+H\le(\delta^{-1}+1)\mathcal Q\). Let now \(\mathcal Q<\delta S_0\). Put \(\alpha_j=\operatorname{Re}(a_j\bar W)\). Then
\[
\operatorname{Im}\Big(\sum_ja_j^2\,\bar W^2\Big)=2\sum_j\alpha_j\operatorname{Im}(a_j\bar W)=2\sum_{j,k}\alpha_j\operatorname{Im}(a_j\bar a_k)+2\sum_j\alpha_j\operatorname{Im}(a_j\bar h).
\]
\(\operatorname{Im}(a_j\bar a_k)\) is antisymmetric in \(j,k\), so the first term equals \(\sum_{j,k}(\alpha_j-\alpha_k)\operatorname{Im}(a_j\bar a_k)\), which is at most \(|W|T\) in modulus. The second term is at most \(2|W|HS_0\). With \(|h'|\le H\) and (a),
\[
|W|^2|\operatorname{Im}Y'|\le\frac{T+2HS_0}{|W|}+H\le\frac{2(T+2HS_0)}{A_1}+H\le4\mathcal Q .\qquad∎
\]

**The good set and the bad set.** Put
\[
\mathfrak B=\{z\in D^*:\ \mathcal Q\ge\delta S_0\ \text{ and }\ |W|^2\le2S\},\qquad\mathfrak G=D^*\setminus\mathfrak B .
\]
By Lemma 5(a) and (3.1):
\[
\text{on }\mathfrak G:\quad|W|^2\ge\tfrac34S\quad\text{and}\quad1+\operatorname{Re}Y'\ge\tfrac12;\qquad\text{on }\mathfrak B:\quad|W|^2\le2S,\quad S\le101\,\mathcal Q . \tag{3.4}
\]
Indeed, at a point of \(\mathfrak G\) either \(\mathcal Q<\delta S_0\), and Lemma 5(a) applies, or \(|W|^2>2S\), and then \(|Y'|\le S/|W|^2<\frac12\). On \(\mathfrak B\), \(S=S_0+H\le\delta^{-1}\mathcal Q+\mathcal Q\).

## 4. Cells

Now we return to (S), assume \(Z\cap D_1\ne\emptyset\), and use section 3 with the \(\zeta_j\), \(h\), \(H\) of Lemma 2. So \(W=F'/F\). Put
\[
\rho(z)=\frac1{|W(z)|+\sqrt{S(z)}}\quad(z\in D^*),\qquad\rho(\zeta_j)=0 .
\]

**Lemma 6.** (a) \(\rho\) is \(2\)-Lipschitz on \(D_{3/2}\), \(\rho\le1\), and \(\rho(z)\le|z-\zeta_j|\) for all \(j\).

(b) There is an absolute \(c_1\in(0,\frac18]\) such that for all \(z\in D^*\cap D_{11/8}\) the set \(Z\cap D(z,c_1\rho(z))\) has length at most \(3c_1\rho(z)\).

(c) If \(z\in D_{5/4}\cap D^*\) and \(|z'-z|\le\frac14\rho(z)\), then \(\mathcal Q(z')\ge\frac14\mathcal Q(z)\) and \(\frac12\rho(z)\le\rho(z')\le\frac32\rho(z)\).

(d) For every measurable \(\Psi\ge0\) on \(D_{3/2}\), with \(B(z)=D(z,\tfrac14c_1\rho(z))\),
\[
\int_{Z_{reg}\cap D_{5/4}}\frac1{\rho(z)}\Big(\int_{B(z)}\Psi\,dA\Big)d\ell(z)\le C\int_{D_{3/2}}\Psi\,dA .
\]

*Proof.* (a) \(|W|\) is locally Lipschitz in \(D^*\) with constant \(|W'|\le S\). Also \(|\nabla S_0|\le2\sum_j|a_j|^3\le2S_0^{3/2}\), since \(|a_j|\le S_0^{1/2}\), so \(|\nabla\sqrt S|\le S_0^{3/2}/\sqrt S\le S\). Hence \(|\nabla(1/\rho)|\le2S\le2\rho^{-2}\) and \(|\nabla\rho|\le2\) a.e. in \(D^*\). As \(\rho\) is continuous on \(D_{3/2}\) (it tends to \(0\) at \(\zeta_j\)), it is \(2\)-Lipschitz on the convex set \(D_{3/2}\). \(\rho\le H^{-1/2}\le1\), and \(\rho(z)\le S_0^{-1/2}\le1/|a_j|\).

(b) Let \(B=D(z,c_1\rho(z))\subset D_{3/2}\). By (a), \(B\) contains no \(\zeta_j\) and \(\rho\ge\frac34\rho(z)\) on \(B\), so \(|W|\le\frac4{3\rho(z)}\) on \(B\). So \(\arg F\) has a branch on \(B\) that differs from its value at \(z\) by at most \(\frac43c_1\), and by (2.5) \(\arg g=\operatorname{Im}s+\arg F\) differs from \(\beta:=\arg g(z)\) by at most \(\frac43c_1+B_0c_1^{1/2}\le\frac12\), if \(c_1\) is small. Along every segment in \(B\) with direction \(e^{-i\beta}\) the derivative of \(w\) is \(\operatorname{Re}(ge^{-i\beta})\geq|g|\cos\frac12>0\). So each such segment contains at most one point of \(Z\). \(Z\cap B\) is a \(C^1\) curve (\(g\neq0\) on \(B\)). Its unit tangent \(\tau\) satisfies \(g\tau=\pm i|g|\), so \(\tau\) makes an angle at most \(\frac12\) with the line \(\mathbb Rie^{-i\beta}\). So the orthogonal projection of \(Z\cap B\) to this line is injective, with derivative at least \(\cos\frac12>0.87\), and its image has length at most \(2c_1\rho(z)\).

(c) For \(|z'-z|\le\frac14\rho(z)\le\frac14|z-\zeta_j|\) we have \(\frac45|a_j(z)|\le|a_j(z')|\le\frac43|a_j(z)|\). By (3.2) \(T(z')\ge(\frac45)^4T(z)\), \(S_0(z')\ge(\frac45)^2S_0(z)\), \(A_1(z')\le\frac43A_1(z)\). So \(\mathcal Q(z')\ge(\frac45)^4\frac34\mathcal Q(z)\ge\frac14\mathcal Q(z)\). The claim about \(\rho\) is (a).

(d) If \(z'\in B(z)\), then \(|\rho(z)-\rho(z')|\le\frac12c_1\rho(z)\le\frac1{16}\rho(z)\), so \(|z-z'|<c_1\rho(z')\) and \(\rho(z)\ge\frac12\rho(z')\), and \(z'\in D_{11/8}\). By Tonelli and (b) the left side is at most
\[
\int_{D_{11/8}}\Psi(z')\Big(\int_{Z\cap D(z',c_1\rho(z'))}\frac{2\,d\ell(z)}{\rho(z')}\Big)dA(z')\le6c_1\int_{D_{3/2}}\Psi\,dA .\qquad∎
\]

## 5. Proof of Theorem 3

If \(Z\cap D_1=\emptyset\) there is nothing to prove. Otherwise we are in the situation of section 4, and \(n\le H=C_0(1+N)\).

**5.1 The curvature and the angle \(\arg P\).** On \(Z_{reg}\) we have \(w=0\) and \(\nabla u=p\nabla w\), so \(g\neq0\), \(F\ne0\), \(s\) is \(C^1\) near \(Z_{reg}\), and \(\bar g/|g|\) is the unit normal. So \(|k_0|d\ell=|d\arg g|\), and with \(\arg g=\operatorname{Im}s+\arg F\)
\[
|k_0|\,d\ell\le|d\arg F|+|\nabla s|\,d\ell,\qquad|\nabla s|:=|\partial s|+|\bar\partial s| . \tag{5.1}
\]
Orient each component of \(Z_{reg}\cap D_{5/4}\) so that its unit tangent \(\tau\) satisfies \(g\tau=i|g|\). A dot denotes \(d/d\ell\). At points with \(W\neq0\) put \(P=g/W\). This is a non-zero complex number, and \(|g|/|P|=|W|\). We have
\[
\frac{d}{d\ell}\arg F=\operatorname{Im}(W\tau)=\operatorname{Im}\Big(\frac{i|g|W}g\Big)=|g|\operatorname{Re}\frac1P . \tag{5.2}
\]
From \(\dot g/g=W\tau+\dot s\) and \(\dot W/W=W'\tau/W=-Y'W\tau\),
\[
\frac{\dot P}P=(1+Y')W\tau+\dot s=\frac{i|g|}P(1+Y')+\dot s,
\]
so
\[
\frac d{d\ell}\arg P=|g|(1+\operatorname{Re}Y')\operatorname{Re}\frac1P-|g|\operatorname{Im}Y'\operatorname{Im}\frac1P+\operatorname{Im}\dot s . \tag{5.3}
\]

Define \(\mathcal A:\mathbb C\setminus\{0\}\to[-\frac\pi2,\frac\pi2]\) by \(\mathcal A(P)=\arctan\frac{\operatorname{Im}P}{|\operatorname{Re}P|}\), and \(\mathcal A(P)=\pm\frac\pi2\) if \(\operatorname{Re}P=0\), \(\pm\operatorname{Im}P>0\). As a function of \(\arg P\) it is \(1\)-Lipschitz: it is \(\arg P\) on \([-\frac\pi2,\frac\pi2]\) and \(\pi-\arg P\) on \([\frac\pi2,\frac{3\pi}2]\). So \(\mathcal A(P)\) is locally Lipschitz along \(Z_{reg}\cap\{W\ne0\}\), and where \(\operatorname{Re}P\neq0\) its derivative is \(\operatorname{sgn}(\operatorname{Re}P)\frac{d}{d\ell}\arg P\). As \(\operatorname{sgn}\operatorname{Re}P=\operatorname{sgn}\operatorname{Re}\frac1P\), (5.2) and (5.3) give
\[
\frac d{d\ell}\mathcal A(P)\ge(1+\operatorname{Re}Y')\Big|\frac d{d\ell}\arg F\Big|-|W||\operatorname{Im}Y'|-|\nabla s|\qquad\text{for a.e. }\ell . \tag{5.4}
\]
(On the set of \(\ell\) with \(\operatorname{Re}P=0\) the first term on the right is \(0\) by (5.2), and \(\frac{d}{d\ell}\mathcal A(P)=0\) at almost every point of this set, because \(\mathcal A(P)\) has an extreme value there. So (5.4) holds there too.)

**5.2 Cut-off near the zeros of \(W\).** Let \(\chi_0(x)=0\) for \(x\le\frac14\), \(\chi_0(x)=4x-1\) for \(\frac14\le x\le\frac12\), \(\chi_0(x)=1\) for \(x\ge\frac12\), and \(\chi=\chi_0(|W|^2/S)\) on \(D^*\). By (3.4), \(\{\chi<1\}\subset\mathfrak B\). On \(\{\frac14S\le|W|^2\le\frac12S\}\), by \(|W'|\le S\) and \(|\nabla S|\le2S_0^{3/2}\le2S^{3/2}\),
\[
|\nabla\chi|\le4\Big(\frac{2|W|S}S+\frac{|W|^2\,2S^{3/2}}{S^2}\Big)\le12\sqrt S,
\]
and \(\nabla\chi=0\) a.e. elsewhere. On \(\{\chi>0\}\) we have \(|W|^2>\frac14S\), so \(|Y'|\le4\).

Let \(\mathcal A^\chi=\chi\,\mathcal A(P)\) on \(Z_{reg}\cap D_{5/4}\), \(\mathcal A^\chi=0\) where \(\chi=0\). It is locally Lipschitz along \(Z_{reg}\), \(|\mathcal A^\chi|\le\frac\pi2\). (On \(\{\chi>0\}\) the derivatives of \(\mathcal A(P)\) and \(\chi\) are bounded by \(5|W|+|\nabla s|\) and \(12\sqrt S\), which are locally bounded on \(Z_{reg}\), and \(\mathcal A^\chi\to0\) at the boundary points of \(\{\chi>0\}\).)

*Claim.* For a.e. \(\ell\) along \(Z_{reg}\cap D_{5/4}\)
\[
\tfrac12\Big|\frac{d}{d\ell}\arg F\Big|\le\frac d{d\ell}\mathcal A^\chi+2|\nabla s|+\mathbf 1_{\mathfrak G}|W||\operatorname{Im}Y'|+\mathbf 1_{\mathfrak B}\frac{25}\rho . \tag{5.5}
\]
*Proof.* On \(\mathfrak G\) we have \(\chi=1\), so \(\frac{d}{d\ell}\mathcal A^\chi=\frac d{d\ell}\mathcal A(P)\) a.e., and (5.5) follows from (5.4) and \(1+\operatorname{Re}Y'\ge\frac12\). On \(\mathfrak B\) we have \(|\frac d{d\ell}\arg F|\le|W|\) and \(|\frac d{d\ell}\mathcal A^\chi|\le5|W|+|\nabla s|+\frac\pi2\cdot12\sqrt S\), and \(6|W|+6\pi\sqrt S\le25/\rho\). ∎

**5.3 Integration.** Let \(\Theta\in C_c^\infty(D_{5/4})\), \(0\le\Theta\le1\), \(\Theta=1\) on \(D_1\), \(|\nabla\Theta|\le8\). Multiply (5.5) by \(\Theta\) and use \(\Theta\frac{d}{d\ell}\mathcal A^\chi=\frac d{d\ell}(\Theta\mathcal A^\chi)-\mathcal A^\chi\dot\Theta\).

Let \(\gamma\) be a component of \(Z_{reg}\cap D_{5/4}\). If \(\gamma\) is a closed curve, then \(\int_\gamma d(\Theta\mathcal A^\chi)=0\). Otherwise \(\gamma\) is an open arc. It is a closed subset of \(D_{5/4}\setminus\mathrm{Sing}\), so each of its two ends leaves every compact subset of \(D_{5/4}\setminus\mathrm{Sing}\), and the limit set of an end is a connected subset of \(\partial D_{5/4}\cup\mathrm{Sing}\). \(\mathrm{Sing}\cap D_2\) is finite (Lemma 3), so either the end converges to a singular point, or \(\Theta\to0\) along the end. So the integral of \(d(\Theta\mathcal A^\chi)\) over compact sub-arcs that exhaust \(\gamma\) has upper limit at most \(\frac\pi2\) times the number of ends of \(\gamma\) at singular points. By Lemma 3 the total number of ends at singular points in \(D_{5/4}\) is \(\sum2k_p\le4\sum(k_p-1)\le4n\). All other terms on the right side are \(\ge0\). Summing over \(\gamma\) we get
\[
\tfrac12\int_{Z_{reg}\cap D_1}|d\arg F|\le2\pi n+13\,|Z_{reg}\cap D_{5/4}|+\int_{Z_{reg}\cap D_{5/4}}\Big(2|\nabla s|+\mathbf 1_{\mathfrak G}|W||\operatorname{Im}Y'|+\mathbf 1_{\mathfrak B}\frac{25}\rho\Big)d\ell . \tag{5.6}
\]

**5.4 Four estimates.** \(B(z)\) is the disc of Lemma 6(d). Its area is \(c\rho(z)^2\) with an absolute \(c>0\).

(i) *Length.* \(|Z_{reg}\cap D_{5/4}|\le CH\). Apply Lemma 6(d) with \(\Psi=1/\rho\). By Lemma 6(c) the inner integral is at least \(c\rho(z)\). Since \(1/\rho=|W|+\sqrt S\le2A_1\), and \(\int_{D_{3/2}}|z-\zeta_j|^{-1}dA\le C\), we get \(|Z_{reg}\cap D_{5/4}|\le C\int_{D_{3/2}}A_1dA\le C(n+H)\).

(ii) *The term \(\nabla s\).* \(\int_{Z_{reg}\cap D_{5/4}}|\nabla s|\,d\ell\le CH\). First,
\[
|\partial s(z)|\le C+\frac C{\rho(z)^2}\int_{B(z)}|\partial s|\,dA\qquad(z\in Z_{reg}\cap D_{5/4}). \tag{5.7}
\]
*Proof of (5.7).* Let \(B=B(z)\), and \(\rho=\rho(z)\). For \(\xi\in B\) the proof of Lemma 6(b) gives \(|\arg g(\xi)-\arg g(z)|\le\frac{4|\xi-z|}{3\rho}+B_0|\xi-z|^{1/2}\). Since \(\bar g/g=e^{-2i\arg g}\) and \(A\) is Lipschitz on \(D_2\), \(|q(\xi)-q(z)|\le C\big(|\xi-z|^{1/2}+|\xi-z|/\rho\big)\) on \(B\). Put
\[
s_1(z')=\frac1\pi\int_B\frac{q(\xi)-q(z)}{z'-\xi}\,dA(\xi)+q(z)\,\overline{(z'-z)} .
\]
Then \(\bar\partial s_1=q\) in \(B\), so \(s-s_1\) is holomorphic in \(B\). At the centre, \(|\partial s_1(z)|\le\frac1\pi\int_B\frac{|q(\xi)-q(z)|}{|\xi-z|^2}dA\le C(\rho^{1/2}+1)\le C\). By the \(L^2\) isometry of the Beurling transform and Cauchy–Schwarz, \(\int_B|\partial s_1|dA\le|B|^{1/2}\|(q-q(z))\mathbf 1_B\|_{L^2}\le C|B|\). By the mean value property for \((s-s_1)'\), \(|\partial s(z)|\le|\partial s_1(z)|+|B|^{-1}\int_B(|\partial s|+|\partial s_1|)dA\), which is (5.7).

Now \(|\bar\partial s|=|q|\le C\). By (5.7), (i), Lemma 6(c) and Lemma 6(d) with \(\Psi=|\partial s|/\rho\),
\[
\int_{Z_{reg}\cap D_{5/4}}|\nabla s|d\ell\le CH+C\int_{D_{3/2}}\frac{|\partial s|}\rho dA\le CH+C\,\|\partial s\|_{L^3(D_{3/2})}\,\|A_1\|_{L^{3/2}(D_{3/2})}\le CH,
\]
because \(\||z-\zeta_j|^{-1}\|_{L^{3/2}(D_{3/2})}\le C\) and so \(\|A_1\|_{L^{3/2}}\le C(n+H)\).

(iii) *The good set.* \(\int_{Z_{reg}\cap D_{5/4}\cap\mathfrak G}|W||\operatorname{Im}Y'|d\ell\le C\int_{D_{3/2}}\mathcal Q\,dA\). Let \(z\) be in the domain of integration and \(\rho=\rho(z)\). By (3.4) \(1/\rho\le(1+\frac2{\sqrt3})|W(z)|\le2.2|W(z)|\). On \(B(z)\), \(|W'|\le S\le\rho(\cdot)^{-2}\le4\rho^{-2}\), so \(|W-W(z)|\le\frac{c_1}4\rho\cdot4\rho^{-2}\le\frac1{8\rho}\le\frac12|W(z)|\). So \(W\) has no zeros in \(B(z)\), \(Y\) is holomorphic there and \(\operatorname{Im}Y'\) is harmonic. By the mean value property, Lemma 5(b) and \(|W|\ge\frac12|W(z)|\) on \(B(z)\),
\[
|W(z)||\operatorname{Im}Y'(z)|\le\frac{|W(z)|}{|B(z)|}\int_{B(z)}\frac{101\,\mathcal Q}{|W|^2}dA\le\frac{C}{\rho^2|W(z)|}\int_{B(z)}\mathcal Q\,dA\le\frac C\rho\int_{B(z)}\mathcal Q\,dA .
\]
Apply Lemma 6(d) with \(\Psi=\mathcal Q\).

(iv) *The bad set.* \(\int_{Z_{reg}\cap D_{5/4}\cap\mathfrak B}\rho^{-1}d\ell\le C\int_{D_{3/2}}\mathcal Q\,dA\). By (3.4), on \(\mathfrak B\) we have \(\rho^{-2}\le2|W|^2+2S\le6S\le606\,\mathcal Q\). By Lemma 6(c) \(\mathcal Q(z)\le C\rho(z)^{-2}\int_{B(z)}\mathcal Q\,dA\). So \(\rho(z)^{-1}\le606\,\rho(z)\mathcal Q(z)\le C\rho(z)^{-1}\int_{B(z)}\mathcal Q\,dA\). Apply Lemma 6(d) with \(\Psi=\mathcal Q\).

**5.5 Conclusion.** By (5.1), (5.6), the four estimates, \(n\le H\) and Lemma 4,
\[
\int_{Z_{reg}\cap D_1}|k_0|\,d\ell\le CH+C\int_{D_{3/2}}\mathcal Q\,dA\le C\big(H+n\log(2+n)\big),\qquad H=C_0(1+N).
\]
Since \(n\le H\), this is Theorem 3. ∎

## 6. Global part: discs with many critical points are rare

From here on \(C\) and \(c>0\) depend only on \((M,ds^2)\), including the charts and \(\kappa\), \(\theta\). \(N(z_0)\) denotes the number \(N\) of (S) for \(u(\zeta)=\varphi(z_0+r\zeta)\), \(z_0\in D_2\):
\[
N(z_0)=\log\frac{\max_{\bar D(z_0,8r)}|\varphi|}{\max_{\bar D(z_0,r)}|\varphi|}.
\]
It is a continuous function of \(z_0\).

### 6.1 Dong's function

On \(M\) put \(\Lambda=|\nabla\varphi|^2+\frac E2\varphi^2\) (metric gradient) and \(v=\log\Lambda\). \(\Lambda=0\) exactly on \(\mathrm{Sing}\), which is finite by Lemma 3 and compactness. Let \(k_M\) be the maximum of the absolute value of the Gauss curvature \(K\).

**Lemma 7.** \(v\in L^1(M)\), and in the sense of distributions on \(M\)
\[
\Delta v\ge-(E+2k_M).
\]
\(\Delta v\) is a measure with atoms \(4\pi(k_p-1)\) at \(p\in\mathrm{Sing}\) and with total mass \(0\). Consequently \(4\pi S_\varphi\le(E+2k_M)\operatorname{Area}(M)\le CE\).

*Proof.* *Off \(\mathrm{Sing}\).* Write \(\nabla^2\varphi=-\frac E2\varphi\,I+B\) with \(B\) symmetric and trace-free, so \(|\nabla^2\varphi|^2=\frac{E^2}2\varphi^2+|B|^2\) and \(|BX|^2=\frac12|B|^2|X|^2\). Bochner's formula gives
\[
\tfrac12\Delta\Lambda=|\nabla^2\varphi|^2-E|\nabla\varphi|^2+K|\nabla\varphi|^2+\tfrac E2\big(|\nabla\varphi|^2-E\varphi^2\big)=|B|^2-\big(\tfrac E2-K\big)|\nabla\varphi|^2 ,
\]
and \(\nabla\Lambda=2\nabla^2\varphi\nabla\varphi+E\varphi\nabla\varphi=2B\nabla\varphi\), so \(|\nabla\Lambda|^2=2|B|^2|\nabla\varphi|^2\). Hence
\[
\Delta v=\frac{\Delta\Lambda}\Lambda-\frac{|\nabla\Lambda|^2}{\Lambda^2}=\frac{2|B|^2}{\Lambda^2}\big(\Lambda-|\nabla\varphi|^2\big)-\frac{(E-2K)|\nabla\varphi|^2}\Lambda\ge-(E+2k_M).
\]
*Near \(p\in\mathrm{Sing}\).* In a chart, scaled as in section 1 so that Lemma 3 applies, the proof of Lemma 3 gives \(|\nabla w|=|b||z-p|^{k_p-1}(1+o(1))\) and \(w=O(|z-p|^{k_p})\), so \(\Lambda=c|z-p|^{2k_p-2}(1+o(1))\) with \(c>0\), and \(v=2(k_p-1)\log|z-p|+O(1)\). So \(v\in L^1\). Let \(\beta\) be a smooth function with flat Laplacian \((E+2k_M)e^{2\psi}\) near \(p\). Then \(v+\beta\) is subharmonic in a punctured neighbourhood of \(p\) and tends to \(-\infty\) at \(p\). So it is subharmonic in the full neighbourhood (upper semicontinuity and the sub-mean value property at \(p\) are trivial). This is the asserted inequality near \(p\). The atom of its Riesz measure at \(p\) is \(2\pi\cdot2(k_p-1)\). The total mass is \(\int_Mv\,\Delta1=0\). The last claim follows, since \(\Delta v+(E+2k_M)\ge0\) has total mass \((E+2k_M)\operatorname{Area}(M)\). ∎

(The inequality for \(\Delta\log\Lambda\) is Theorem 3.3, and the bound for \(S_\varphi\) is Corollary 3.6, of R.-T. Dong, J. Differential Geom. 36 (1992), 493–506. The short proof is included to make the text complete.)

**In a chart.** Let \(C_3=(1+2k_M)e^{2A_0}\). The measure \(\Delta v\,dA_{ds^2}\) is conformally invariant, so on \(D_{5/2}\) it is the flat Laplacian of \(v\). Put
\[
\mu=\Delta v+C_3E\,dA\ \ge0\qquad\text{on }D_{5/2}\ \text{(flat Laplacian)}.
\]
By Lemma 7
\[
\mu(D_{5/2})\le CE . \tag{6.1}
\]
\(v\) is smooth off the finite set \(\mathrm{Sing}\), and \(\nabla v\) always denotes the classical gradient there. If \(\bar D(y,t)\subset D_{5/2}\) and \(\partial D(y,t)\) does not meet \(\mathrm{Sing}\), then
\[
\int_{\partial D(y,t)}\partial_\nu v\,d\ell=(\Delta v)(D(y,t))=\mu(D(y,t))-\pi C_3E\,t^2 . \tag{6.2}
\]
(Test the distribution \(\Delta v\) with radial cut-off functions \(\eta_\varepsilon\), \(\eta_\varepsilon=1\) in \(D(y,t)\), \(\eta_\varepsilon=0\) outside \(D(y,t+\varepsilon)\): \(\int\eta_\varepsilon\,d(\Delta v)=-\int\nabla v\cdot\nabla\eta_\varepsilon\,dA\), since \(v\) is smooth on the support of \(\nabla\eta_\varepsilon\), and let \(\varepsilon\to0\).)

**Scaling.** For \(z_0\in D_2\) let \(\hat v(\zeta)=v(z_0+r\zeta)\), and let \(\hat\mu\) be the image of \(\mu\) under \(z\mapsto(z-z_0)/r\). As \(r^2E=\kappa^2\), we have \(\Delta\hat v=\hat\mu-C_3\kappa^2dA\) in \(D_{12}\). Since \(|\nabla\varphi|^2=e^{-2\psi}r^{-2}|\nabla u|^2\) and \(\frac E2\varphi^2=e^{-2\psi}r^{-2}\frac V2u^2\),
\[
\hat v=\log\Big(|\nabla u|^2+\frac V2u^2\Big)-2\psi(z_0+r\,\cdot)-2\log r .
\]
Put \(b=2\psi(z_0)+2\log r\). Because \(\theta\le V\le\frac1{400}\), \(u=pw\) and \(|\nabla p|\le C\), the quantities \(|\nabla u|^2+\frac V2u^2\) and \(|\nabla w|^2+w^2\) are comparable on \(D_{11}\). So
\[
\big|\hat v+b-\log(|g|^2+w^2)\big|\le C\quad\text{on }D_{11}. \tag{6.3}
\]

### 6.2 Critical points and mass

**Lemma 8.** Let \(z_0\in D_2\) and \(Z\cap D(z_0,r)\neq\emptyset\), and let \(n(z_0)\) be the number \(n\) of Lemma 2 for \(u(\zeta)=\varphi(z_0+r\zeta)\). Then \(n(z_0)\le C\big(1+\mu(D(z_0,5r))\big)\).

*Proof.* Let \(G(z,\zeta)=\log\big|\frac{25-\bar\zeta z}{5(z-\zeta)}\big|\) on \(D_5\times D_5\) and let \(\mathcal P\) be the Poisson integral on \(D_5\). We have \(0\le G(z,\zeta)\le\log\frac{10}{|z-\zeta|}\). If \(|z|,|\zeta|\le2\), then \(\big|\frac{5(z-\zeta)}{25-\bar\zeta z}\big|\le\frac{2/5+2/5}{1+4/25}=\frac{20}{29}\), so \(G(z,\zeta)\ge\log\frac{29}{20}>\frac13\).

By the Poisson–Jensen formula for \(F\) in \(D_5\), \(\log|g|^2=2\log|F|+2\operatorname{Re}s\), \(|s|\le B_0\) and (6.3),
\[
\log|g|^2\le\mathcal P[\log|g|^2]+4B_0-2\sum_{j\le n}G(\cdot,\zeta_j)\le\mathcal P[\hat v+b]+C-2\sum_{j\le n}G(\cdot,\zeta_j)\quad\text{in }D_5 .
\]
The Riesz formula for \(\hat v+b\) in \(D_5\), with \(\Delta\hat v\le\hat\mu\), gives
\[
\hat v+b\ge\mathcal P[\hat v+b]-U,\qquad U(z)=\frac1{2\pi}\int_{D_5}\log\frac{10}{|z-\zeta|}\,d\hat\mu(\zeta).
\]
\(\mathcal P[\hat v+b]\) is finite in \(D_5\). So for \(|z|\le2\) with \(U(z)<\infty\) we have \(\hat v(z)>-\infty\), hence \(|g|^2+w^2>0\) at \(z\), and by (6.3)
\[
\log(|g|^2+w^2)-\log|g|^2\ge\tfrac23n-C_4-U(z)\qquad(\text{the left side is }+\infty\text{ if }g(z)=0). \tag{6.4}
\]
For \(1<t<2\) let \(U_1(t)=\frac1{2\pi}\int_{D_5}\log\frac{10}{|t-|\zeta||}d\hat\mu(\zeta)\). Then \(U\le U_1(t)\) on \(\partial D_t\), and
\[
\int_1^2U_1(t)\,dt\le\frac{\hat\mu(D_5)}{2\pi}\sup_{a\ge0}\int_1^2\log\frac{10}{|t-a|}dt=\frac{\hat\mu(D_5)}{2\pi}(\log10+1+\log2)\le\hat\mu(D_5).
\]
So there is \(t\in(1,2)\) with \(U\le\hat\mu(D_5)\) on \(\partial D_t\). Suppose that \(\frac23n>C_4+\hat\mu(D_5)\). Then the left side of (6.4) is positive on \(\partial D_t\), so \(w\ne0\) on \(\partial D_t\). By the maximum principle (section 2) \(w\neq0\) in \(D_t\supset D_1\), so \(Z\cap D(z_0,r)=\emptyset\), a contradiction. Hence \(n\le\frac32(C_4+\hat\mu(D_5))\), and \(\hat\mu(D_5)=\mu(D(z_0,5r))\). ∎

### 6.3 The gradient of \(v\)

**Lemma 9.** \(\int_{D(z_0,r)}|\nabla v|\,dA\le C\,r\,(1+N(z_0))\) for \(z_0\in D_2\).

*Proof.* By scaling we have to show \(\int_{D_1}|\nabla\hat v|\,dA\le C(1+N)\). Let \(G_7(z,\zeta)=\log\big|\frac{49-\bar\zeta z}{7(z-\zeta)}\big|\) and let \(\mathcal P_7\) be the Poisson integral on \(D_7\). Take \(x_1\in\bar D_1\) with \(|u(x_1)|=m(1)\). By (2.3), \(\hat v+b\le2\log m(8)+C\) on \(D_7\), and since \(V\ge\theta\), \(\hat v(x_1)+b\ge2\log m(1)-C\). So with \(M_7=\sup_{D_7}(\hat v+b)\)
\[
M_7-(\hat v+b)(x_1)\le2N+C .
\]
The Riesz formula in \(D_7\) reads
\[
\hat v+b=M_7-L-\frac1{2\pi}\int_{D_7}G_7(\cdot,\zeta)\,d\hat\mu(\zeta)+C_3\kappa^2\frac{49-|z|^2}4,\qquad L=M_7-\mathcal P_7[\hat v+b]\ge0 .
\]
(\(\hat v\) is the logarithm of a continuous function, so its supremum over \(\bar D_7\) is \(M_7\) too, and \(L\ge0\).) At \(x_1\) the formula gives \(L(x_1)+\frac1{2\pi}\int G_7(x_1,\zeta)d\hat\mu(\zeta)\le2N+C\), and both terms are \(\geq0\). \(L\) is harmonic and \(\ge0\) in \(D_7\), so by Harnack \(|\nabla L|\le CL(x_1)\le C(1+N)\) on \(D_1\). By Tonelli the distributional gradient of the potential is the locally integrable function \(\int\nabla_zG_7(z,\zeta)\,d\hat\mu(\zeta)\), and off the finite set \(\mathrm{Sing}\) the distributional gradient of \(\hat v\) is the classical one. So for almost every \(z\in D_1\)
\[
|\nabla\hat v(z)|\le C(1+N)+\frac1{2\pi}\int_{D_7}|\nabla_zG_7(z,\zeta)|\,d\hat\mu(\zeta).
\]
It remains to show
\[
\int_{D_1}|\nabla_zG_7(z,\zeta)|\,dA(z)\le C\,G_7(x_1,\zeta)\qquad(\zeta\in D_7). \tag{6.5}
\]
If \(|\zeta|\le5\), then \(\big|\frac{7(x_1-\zeta)}{49-\bar\zeta x_1}\big|\le\frac{1/7+5/7}{1+5/49}=\frac79\), so \(G_7(x_1,\zeta)\ge\log\frac97\), and \(|\nabla_zG_7(z,\zeta)|\le\frac1{|z-\zeta|}+\frac5{44}\) for \(z\in D_1\), so the left side is at most \(C\). If \(5<|\zeta|<7\), then \(G_7(\cdot,\zeta)\) is positive and harmonic in \(D_5\), and \(|\nabla_zG_7(z,\zeta)|\le C\,G_7(x_1,\zeta)\) on \(D_1\) by Harnack. Now integrate (6.5) with respect to \(\hat\mu\). ∎

### 6.4 Concentrated mass is rare

**Lemma 10.** Put \(\nu(z_0)=\mu(D(z_0,5r))\) and \(I=\int_{D_2}(1+N(z_0))\,dA(z_0)\). Then
\[
\int_{D_{5/4}}\nu\log(2+\nu)\,dA\le C\,I .
\]

*Proof.* Choose \(c_2\in(0,1]\) with \(16\pi C_3\kappa^2c_2^2\le\frac12\), and let \(k_0\ge1\) be the least integer with \(c_22^{k_0/2}\ge5\). Both depend only on \(M\). For \(k\ge k_0\) put
\[
T_k=\{z_0\in D_{5/4}:2^k\le\nu(z_0)<2^{k+1}\},\qquad R_k=\min\big(c_22^{k/2}r,\tfrac1{16}\big).
\]
Since \(5r\le\frac1{16}\) (see (1.1)), \(R_k\ge5r\).

*Step 1.* Let \(y\in D_{5/4+R_k}\) and suppose that \(T_k\cap D(y,R_k)\) contains a point \(z_0\). Then \(\mu(D(y,2R_k))\ge\mu(D(z_0,5r))\ge2^k\). On the other hand \(\pi C_3E(4R_k)^2\le16\pi C_3E\,c_2^22^kr^2=16\pi C_3\kappa^2c_2^22^k\le2^{k-1}\). So by (6.2), for all \(t\in(2R_k,4R_k)\) with finitely many exceptions,
\[
\int_{\partial D(y,t)}|\nabla v|\,d\ell\ge\mu(D(y,t))-\pi C_3Et^2\ge\mu(D(y,2R_k))-2^{k-1}\ge\tfrac12\mu(D(y,2R_k)).
\]
Integrate over \(t\): \(\int_{D(y,4R_k)}|\nabla v|\,dA\ge R_k\,\mu(D(y,2R_k))\). By Tonelli
\[
\int_{T_k\cap D(y,R_k)}\nu\,dA\le\int_{D(y,R_k)}\mu(D(z_0,5r))\,dA(z_0)\le25\pi r^2\mu(D(y,R_k+5r))\le\frac{25\pi r^2}{R_k}\int_{D(y,4R_k)}|\nabla v|\,dA .
\]
This is trivially true if \(T_k\cap D(y,R_k)=\emptyset\).

*Step 2.* Integrate over \(y\in D_{5/4+R_k}\). As \(\frac54+\frac1{16}+\frac14<\frac74\),
\[
\pi R_k^2\int_{T_k}\nu\,dA\le\frac{25\pi r^2}{R_k}\,16\pi R_k^2\int_{D_{7/4}}|\nabla v|\,dA .
\]
By Lemma 9 and Tonelli \(\pi r^2\int_{D_{7/4}}|\nabla v|\,dA\le\int_{D_2}\int_{D(z_0,r)}|\nabla v|\,dA\,dA(z_0)\le C\,r\,I\). So
\[
\int_{T_k}\nu\,dA\le C\,\frac r{R_k}\,I\le C\,(2^{-k/2}+r)\,I .
\]

*Step 3.* By (6.1) \(\nu\le CE\), so \(T_k=\emptyset\) for \(k>k_1\), where \(k_1\le C\log(2+E)\). The set \(\{\nu<2^{k_0}\}\) contributes at most \(C\le CI\) to the integral in the lemma. Therefore
\[
\int_{D_{5/4}}\nu\log(2+\nu)\,dA\le CI+C\sum_{k=k_0}^{k_1}(k+2)(2^{-k/2}+r)\,I\le C\big(1+r\,(2+k_1)^2\big)I\le CI,
\]
because \(r\le E^{-1/2}\) and \(E^{-1/2}\log^2(2+E)\le C\). ∎

*Remark.* Step 2 is where the logarithm disappears: the part of the mass in discs with \(\nu\approx s\) is \(O(s^{-1/2})\), and \(\sum_kk2^{-k/2}<\infty\).

## 7. The growth is bounded by the length

This is known. The averaged statement that is needed in section 8, \(\sqrt E\) times the mean of the growth exponent at scale \(\approx E^{-1/2}\) is at most \(C\,\mathcal H^1(Z)\), is half of Theorem 1 of G. Roy-Fortin, Anal. PDE 8 (2015), 223–255 (arXiv:1408.7101); it was conjectured by Nazarov, Polterovich and Sodin. His growth exponents are defined with other radii. Therefore a complete proof is given here. It is the proof of `../nodal-curvature/BLIND.md` with other radii.

**Lemma 11.** Let \(\Phi\not\equiv0\) be holomorphic in \(D_1\) and continuous on \(\bar D_1\). Suppose \(\operatorname{Re}\Phi\) has finitely many zeros on \(|z|=1\) and changes sign at exactly \(2m\) of them. Then for \(0<a<\beta<1\)
\[
\max_{\bar D_\beta}|\Phi|\le\Big(\frac2{1-\beta}+2m\Big)\Big(\frac4a\Big)^m(1-\beta)^{-2m}\max_{\bar D_a}|\Phi| .
\]

*Proof.* Let \(e^{i\theta_j}\), \(1\le j\le2m\), be the points of sign change. For \(z=e^{i\alpha}\), \(z-e^{i\theta_j}=2i\,e^{i(\alpha+\theta_j)/2}\sin\frac{\alpha-\theta_j}2\). So for a suitable constant \(|c|=1\) the function \(Q(z)=c\,z^{-m}\prod_j(z-e^{i\theta_j})\) is real on \(|z|=1\), changes sign there exactly at the \(e^{i\theta_j}\), and \(Q\operatorname{Re}\Phi\ge0\) on \(|z|=1\). Let \(\Psi=Q\Phi=\sum_{k\ge-m}d_kz^k\), \(R(z)=\sum_{k=1}^md_{-k}z^{-k}\), \(\Psi_1(z)=\Psi(z)-R(z)+\overline{R(1/\bar z)}\). \(\Psi_1\) is holomorphic in \(D_1\), continuous on \(\bar D_1\), and \(\Psi_1(0)=d_0\). On \(|z|=1\), \(-R+\bar R\) is imaginary, so \(\operatorname{Re}\Psi_1=Q\operatorname{Re}\Phi\ge0\). So \(\operatorname{Re}\Psi_1\ge0\) in \(D_1\) and, by the Herglotz (Carathéodory) inequality,
\[
|\Psi_1(z)|\le|\operatorname{Im}d_0|+\frac{1+|z|}{1-|z|}\operatorname{Re}d_0\le\frac{2|d_0|}{1-|z|}.
\]
Let \(\lambda=\max_{|z|=a}|\Psi|\). Cauchy's estimates give \(|d_0|\le\lambda\), \(|d_{-k}|\le a^k\lambda\). So on \(|z|=\beta\)
\[
|\Psi|\le|\Psi_1|+\sum_{k=1}^m|d_{-k}|(\beta^{-k}+\beta^k)\le\lambda\Big(\frac2{1-\beta}+2m\Big).
\]
Finally \(|Q|\le a^{-m}2^{2m}\) on \(|z|=a\) and \(|Q|\ge(1-\beta)^{2m}\) on \(|z|=\beta\). ∎

**Lemma 12.** In (S), \(N\le C(1+|Z\cap D_{11}|)\) with an absolute constant \(C\).

*Proof.* We may assume \(|Z\cap D_{11}|<\infty\). By (2.2) there is a real \(\tilde w\in C^\infty(D_{12})\) with \(\tilde w_x=-p^2w_y\), \(\tilde w_y=p^2w_x\), \(\tilde w(0)=0\). Then \(\bar\partial\tilde w=ip^2\bar\partial w\). Put \(f=pw+\frac ip\tilde w=u+\frac ip\tilde w\). Then
\[
\bar\partial f=w\bar\partial p+p\bar\partial w+\frac ip\,ip^2\bar\partial w-\frac{i\tilde w}{p^2}\bar\partial p=(\bar\partial\log p)\Big(pw-\frac ip\tilde w\Big)=(\bar\partial\log p)\,\bar f .
\]
By the coarea (Eilenberg) inequality for the \(1\)-Lipschitz function \(|z|\), \(\int_{10}^{11}\#(Z\cap\partial D_R)\,dR\le|Z\cap D_{11}|\). Fix \(R\in(10,11)\) with \(\#(Z\cap\partial D_R)\le|Z\cap D_{11}|\). Let \(q_1=(\bar\partial\log p)\bar f/f\) where \(f\ne0\) and \(q_1=0\) where \(f=0\), so \(\bar\partial f=q_1f\), \(|q_1|\le C\) on \(D_R\), and let
\[
\mathcal T(z)=\frac1\pi\int_{D_R}\frac{q_1(\xi)}{z-\xi}dA(\xi),\qquad\sigma(z)=\mathcal T(z)+\overline{\mathcal T(R^2/\bar z)}\quad(z\in\bar D_R).
\]
\(\mathcal T\) is bounded by \(C\) and continuous on \(\mathbb C\), holomorphic outside \(\bar D_R\), and tends to \(0\) at infinity. So the second term of \(\sigma\) is holomorphic in \(D_R\) and continuous on \(\bar D_R\). Hence \(\bar\partial\sigma=q_1\) in \(D_R\), \(|\sigma|\le C\), and on \(|z|=R\), where \(R^2/\bar z=z\), \(\sigma=2\operatorname{Re}\mathcal T\) is real. As for \(F\) in section 2, \(\Phi=e^{-\sigma}f\) is holomorphic in \(D_R\). It is continuous on \(\bar D_R\), and \(\operatorname{Re}\Phi=e^{-\sigma}u\) on \(\partial D_R\). So \(\operatorname{Re}\Phi\) has on \(\partial D_R\) the zeros and signs of \(u\), with \(2m\le|Z\cap D_{11}|\) sign changes, and \(\Phi\not\equiv0\), because \(\operatorname{Re}f=u\not\equiv0\). Apply Lemma 11 to \(\Phi(Rz)\) with \(a=\frac1{2R}\), \(\beta=\frac8R\le\frac45\):
\[
m(8)\le\max_{\bar D_8}|f|\le C\max_{\bar D_8}|\Phi|\le C^{1+m}\max_{\bar D_{1/2}}|\Phi|\le C^{1+m}\max_{\bar D_{1/2}}|f| .
\]
By (2.3) \(|\tilde w|\le\frac12\max_{\bar D_{1/2}}p^2|\nabla w|\le Cm(1)\) on \(\bar D_{1/2}\), so \(|f|\le Cm(1)\) there. Hence \(N\le C(1+m)\). ∎

## 8. End of the proof

**Proof of Theorem 1.** The bound for \(S_\varphi\) is in Lemma 7. Fix a chart. Let \(z_0\in D_{5/4}\). By Theorem 3 for \(u(\zeta)=\varphi(z_0+r\zeta)\), scaling invariance of \(\int|k_0|d\ell\), Lemma 8 and monotonicity of \(x\log(2+x)\),
\[
\int_{Z_{reg}\cap D(z_0,r)}|k_0|\,d\ell\le C\big(1+N(z_0)+\nu(z_0)\log(2+\nu(z_0))\big),\qquad\nu(z_0)=\mu(D(z_0,5r)). \tag{8.1}
\]
(If \(Z\cap D(z_0,r)=\emptyset\), the left side is \(0\).) Integrate over \(z_0\in D_{5/4}\). For \(z\in D_1\) the disc \(D(z,r)\) is in \(D_{5/4}\), so by Tonelli and Lemma 10
\[
\pi r^2\int_{Z_{reg}\cap D_1}|k_0|\,d\ell\le C\,I,\qquad I=\int_{D_2}(1+N)\,dA .
\]
Lemma 12, scaled back, reads \(N(z_0)\le C(1+r^{-1}|Z\cap D(z_0,11r)|)\). Since \(11r<\frac12\), Tonelli gives
\[
I\le C\big(1+r^{-1}\cdot121\pi r^2\,|Z\cap D_{5/2}|\big)\le C\big(1+E^{-1/2}\mathcal H^1(Z)\big).
\]
With \(r^{-2}=E/\kappa^2\) we obtain
\[
\int_{Z_{reg}\cap D_1}|k_0|\,d\ell\le C\big(E+\sqrt E\,\mathcal H^1(Z)\big).
\]
*Geodesic curvature.* For \(ds^2=e^{2\psi}|dz|^2\) and a curve with Euclidean unit normal \(\mathbf n\) one has \(|k_g|\,d\mathcal H^1=|k_0-\partial_{\mathbf n}\psi|\,d\ell\le(|k_0|+A_0)\,d\ell\). The extra term contributes at most \(A_0|Z\cap D_1|\le C\mathcal H^1(Z)\). The sets \(\chi_i^{-1}(D_1)\) cover \(M\), and there are finitely many charts. ∎

**Proof of Theorem 2.** We may assume that \(M\) is connected. By Theorem 1.2 of H. Donnelly and C. Fefferman (Invent. Math. 93 (1988), p. 161: for a compact connected real-analytic manifold with real-analytic metric, \(c_1\sqrt\lambda\le\mathcal H^{n-1}(\{F=0\})\le c_2\sqrt\lambda\)), \(\mathcal H^1(Z)\le C\sqrt E\). So \(K_\varphi\le C(E+\sqrt E\cdot\sqrt E)\le CE\).

(In their section 7 they assume that \(\lambda\) is large. For \(E\le E_0\) the bound \(\mathcal H^1(Z)\le C\) also follows directly. Cover \(D_1\) in each chart by boundedly many discs \(D(z_0,r)\), \(z_0\in\bar D_1\), and use estimate (i) of section 5.4 in each of them. It remains to see that \(N(z_0)\) is bounded. There are finitely many eigenvalues in \([1,E_0]\), the unit sphere of each eigenspace is compact, and \(N(z_0)\) is a continuous function of \(z_0\in\bar D_1\) and of \(\varphi\) in this sphere, because \(\max_{\bar D(z_0,r)}|\varphi|>0\).)

*Smooth metrics.* A. Logunov and E. Malinnikova (*Nodal sets of Laplace eigenfunctions: estimates of the Hausdorff measure in dimensions two and three*, Oper. Theory Adv. Appl. 261 (2018), 333–344, arXiv:1605.02595, inequality (1.1)) prove \(\mathcal H^1(Z)\le C_ME^{3/4-\beta}\) on every compact smooth Riemannian surface without boundary, with a universal \(\beta\in(0,\frac14)\). (The exponent \(\frac34\) is due to Donnelly and Fefferman, and also to Dong, Theorem 4.2 of his paper.) So Theorem 1 gives \(K_\varphi\le C_M\,E^{5/4-\beta}\) for every \(C^\infty\) metric. The manuscript *Sharp nodal length on smooth surfaces* (OpenAI, 23 September 2026, github.com/openai/math, AI-generated, unrefereed) claims \(\mathcal H^1(Z)\le C\sqrt E\) for every closed connected \(C^\infty\) surface (Theorem 1.1). If this is correct, then Theorem 1 gives \(K_\varphi\le C_ME\) for every \(C^\infty\) metric. (These remarks are not used.)

*Inscribed polygons.* Bourgain and Rudnick also define total curvature by inscribed polygons: as a supremum in (1.14), as a limit for mesh tending to \(0\) in (1.15). For a closed geodesic polygon \(P\) with minimising sides let \(K(P)\) be the sum of its exterior angles.

**Lemma 14.** Let \(\Gamma\) be a closed curve in \(M\) that consists of finitely many arcs, each \(C^2\) in its interior, \(C^1\) up to its end points and with \(\int|k_g|<\infty\), and let \(\omega_1,\dots,\omega_q\in[0,\pi]\) be the exterior angles at the corners. Then for every closed geodesic polygon \(P\) with minimising sides that is inscribed in \(\Gamma\)
\[
K(P)\le C\Big(\int_\Gamma(|k_g|+1)\,d\mathcal H^1+\sum_i\omega_i\Big).
\]

*Proof.* Let \(\varepsilon_M>0\) be so small that every ball \(B(x,\varepsilon_M)\) in \(M\) is contained in one of the sets \(\chi_i^{-1}(D_2)\). The vertices \(x_1,\dots,x_m\) divide \(\Gamma\) into arcs \(\gamma_j\) from \(x_j\) to \(x_{j+1}\). Let \(\sigma_j\) be the side of \(P\) from \(x_j\) to \(x_{j+1}\), and let \(\alpha_j\), \(\alpha_j'\) be the angles between \(\gamma_j\) and \(\sigma_j\) at the first and at the last point. The exterior angle of \(P\) at \(x_j\) is at most \(\alpha_{j-1}'+\omega(x_j)+\alpha_j\), where \(\omega(x_j)\) is the exterior angle of \(\Gamma\) at \(x_j\) (\(0\) if \(x_j\) is not a corner).

If \(\gamma_j\) is longer than \(\varepsilon_M\), we use \(\alpha_j+\alpha_j'\le2\pi\). There are at most \(\mathcal H^1(\Gamma)/\varepsilon_M\) such \(j\). Otherwise \(\gamma_j\) and \(\sigma_j\) lie in one set \(\chi_i^{-1}(D_2)\). The chart is conformal, so the angles may be measured in the chart. For an arc \(\tau\) in the chart let \(t(\tau)\) be its Euclidean total curvature, corners included. By the formula for the geodesic curvature above, \(t(\gamma_j)\le\int_{\gamma_j}(|k_g|+C)d\mathcal H^1+\sum\omega_i\), the sum over the corners inside \(\gamma_j\), and \(t(\sigma_j)\le C\mathcal H^1(\sigma_j)\le C\mathcal H^1(\gamma_j)\), since \(\sigma_j\) is a geodesic and not longer than \(\gamma_j\).

*A plane arc \(\tau\) makes at each end an angle at most \(2t(\tau)\) with its chord.* This is clear if \(t(\tau)\ge\frac\pi2\). If \(t(\tau)<\frac\pi2\), then all tangent vectors of \(\tau\) lie in the convex cone of vectors that make an angle at most \(t(\tau)\) with the tangent vector at the chosen end. The chord is an integral of tangent vectors, so it lies in this cone.

\(\gamma_j\) and \(\sigma_j\) have the same chord. So \(\alpha_j+\alpha_j'\le4t(\gamma_j)+4t(\sigma_j)\). Sum over \(j\). ∎

Write \(Z\) in any way as a union of closed curves \(\Gamma_i\) that together pass every regular point exactly once. Near \(p\in\mathrm{Sing}\) the set \(Z\) consists of \(2k_p\) arcs that leave \(p\) at equal angles \(\pi/k_p\) (Lemma 3), and they are \(C^1\) up to \(p\) (by the formula for \(g\) in the proof of Lemma 3, \(\arg g\) converges along each arc). So there are \(k_p\) passages through \(p\), each with exterior angle between \(0\) and \(\pi-\pi/k_p\), and all exterior angles together are at most \(\sum_pk_p(\pi-\pi/k_p)=\pi S_\varphi\). By Lemma 14 polygons \(P_i\) inscribed in \(\Gamma_i\) satisfy
\[
\sum_iK(P_i)\le C\big(K_\varphi+S_\varphi+\mathcal H^1(Z)\big)\le CE .
\]
This is the bound for both definitions. (For the limit (1.15) there is an exact formula, \(\int|k_g|\) plus the exterior angles: M. Castrillón López, V. Fernández Mateos, J. Muñoz Masqué, *Total curvature of curves in Riemannian manifolds*, Differential Geom. Appl. 28 (2010), 140–147, Corollary 3.6. For the supremum (1.14) this formula is false in general. Their example is a small circle on the round sphere. Another example is a closed geodesic on a flat torus: there \(\int|k_g|=0\), but an inscribed triangle with vertices close to each other runs forward and back, so two of its exterior angles are \(\pi\).) ∎

**Corollary (tail of the number of critical points; not used).** If \(M\) is real-analytic, then in every chart \(|\{z_0\in D_{5/4}:\nu(z_0)>s\}|\le C\,s^{-3/2}\) for all \(s\ge1\). By Lemma 8 the same holds for \(n(z_0)\) in place of \(\nu(z_0)\), on the set where \(Z\cap D(z_0,r)\ne\emptyset\).

*Proof.* \(I\le C\) by Lemma 12 and the length bound. Step 2 of Lemma 10 gives \(|T_k|\le2^{-k}\int_{T_k}\nu\le C2^{-k}(2^{-k/2}+r)\) for \(k\ge k_0\). If \(T_k\neq\emptyset\), then \(2^k\le CE\) by (6.1), so \(r\le E^{-1/2}\le C2^{-k/2}\) and \(|T_k|\le C2^{-3k/2}\). Sum over \(2^{k+1}>s\). ∎

## 9. The harmonic model, and why the logarithm has to be removed globally

**9.1 The harmonic model.** Let \(u=\operatorname{Re}f\) be harmonic near \(\bar D_{12}\), \(u\not\equiv0\), and let \(n\) be the number of zeros of \(f'\) in \(\bar D_2\), if \(Z\cap D_1\ne\emptyset\). Theorem 3 with \(V=0\) says
\[
\int_{Z_{reg}\cap D_1}|k_0|\,d\ell\le C\big(1+N+n\log(2+n)\big)\le C'(1+N)\log(2+N).
\]
In this case sections 2 to 5 become shorter: \(p=1\), \(w=u\), \(A=q=s=0\), \(F=g=f'\), \(W=f''/f'\), Lemma 3 is Taylor's formula, and estimate (ii) of section 5.4 is void. No separate treatment of a "WKB region", of a "pure power regime" or of U-turns is needed. Everything is contained in the angle function \(\mathcal A(P)\), \(P=f'^2/f''\), and in the functional \(\mathcal Q\). (In the notation of the coordinator's notes \(P=f-c_0\).)

*Test on the pure power.* Let \(f=z^m-a\), \(a>0\). Then \(P=\frac m{m-1}z^m\), \(Y=\frac z{m-1}\), \(Y'=\frac1{m-1}\), and (5.3) reads \(d\arg P=\frac m{m-1}d\arg F\) exactly. On the lines \(\operatorname{Re}z^m=a\) the angle \(\arg P\) runs from \(-\frac\pi2\) to \(\frac\pi2\), so each of the \(m\) lines has total curvature \(\frac{m-1}m\pi\) and the sum is \(\pi(m-1)\), which is the exact value. So the main term of the method loses nothing but the factor \(2\) in \(1+\operatorname{Re}Y'\ge\frac12\).

**9.2 The logarithm in the local bound is necessary.**

**Proposition 13.** There are an absolute \(c>0\) and harmonic functions \(u\) of the form \(u=\operatorname{Re}\big(e^{i\theta}e^{\lambda z}\prod_{j\le n}(z-\xi_j)\big)\), \(n\to\infty\), such that \(\int_{Z_{reg}\cap D_1}|k_0|\,d\ell\ge c\,(1+N)\log(2+N)\) and \(N\to\infty\).

*Proof.* Let \(\xi_1,\dots,\xi_n\) be the points of the grid \(s\mathbb Z^2\) in \(D_{1/4}\), \(s\) small, so \(n\approx s^{-2}\). Let \(f=e^{\lambda z}\prod_j(z-\xi_j)\) with \(\lambda=C_5n\), \(u_\theta=\operatorname{Re}(e^{i\theta}f)\), \(Z_\theta=\{u_\theta=0\}\), \(K_\theta=\int_{Z_\theta\cap D_1}|k_0|d\ell\) over the regular part.

*An identity.* Where \(f\ne0\), \(L=\log f\) is locally holomorphic, and \(Z_\theta\) is given by \(\operatorname{Im}L=\frac\pi2-\theta\) mod \(\pi\). By (5.2) with \(s=0\), the level lines of \(\operatorname{Re}f_1\) have curvature \(|f_1'||\operatorname{Re}(f_1''/f_1'^2)|\). For \(f_1=-iL\) this is \(|L'||\operatorname{Im}(L''/L'^2)|\). The coarea formula for \(\operatorname{Im}L\), \(|\nabla\operatorname{Im}L|=|L'|\), gives
\[
\int_0^\pi K_\theta\,d\theta=\int_{D_1}\Big|\operatorname{Im}\Big(L''\,\frac{\overline{L'}}{L'}\Big)\Big|\,dA,\qquad L'=\lambda+\sum_j\frac1{z-\xi_j},\quad L''=-\sum_j\frac1{(z-\xi_j)^2}.
\]

*Lower bound.* Fix \(j\) and let \(d=|z-\xi_j|\), \(\frac1n<d<c_5(n\log n)^{-1/2}\). For small \(c_5\) this is less than \(s/2\), so \(|z-\xi_k|\ge\frac12|\xi_j-\xi_k|\) for \(k\ne j\), and
\[
\sum_{k\ne j}\frac1{|z-\xi_k|}\le Cn,\qquad\sum_{k\neq j}\frac1{|z-\xi_k|^2}\le Cn\log n .
\]
If \(C_5\) is large and \(c_5\) is small, then \(|L'-\lambda|\le\frac\lambda{100}\) and \(|L''+(z-\xi_j)^{-2}|\le\frac1{100}d^{-2}\). So \(\big|\overline{L'}/L'-1\big|\le0.03\), and with \(z-\xi_j=de^{i\alpha}\)
\[
\Big|\operatorname{Im}\Big(L''\frac{\overline{L'}}{L'}\Big)\Big|\ge\big(|\sin2\alpha|-0.05\big)d^{-2}.
\]
Since \(\int_0^{2\pi}(|\sin2\alpha|-0.05)d\alpha>3\), the integral over this annulus is at least \(3\log\big(c_5n^{1/2}(\log n)^{-1/2}\big)\ge\frac34\log n\) for large \(n\). The \(n\) annuli are disjoint subsets of \(D_1\). So \(\int_0^\pi K_\theta d\theta\ge\frac34n\log n\), and there is \(\theta\) with \(K_\theta\ge\frac3{4\pi}n\log n\).

*Growth.* \(|f|\le e^{8\lambda}9^n\) on \(D_8\). Let \(a=\max_{\bar D_1}|u_\theta|\). By the Borel–Carathéodory inequality \(|f(\frac12)-f(0)|\le4a\). As \(|f(0)|\le1\) and \(|f(\frac12)|\ge e^{\lambda/2}4^{-n}\ge2\), we get \(a\ge\frac14\). So \(N\le8\lambda+n\log9+\log4\le Cn\), and \((1+N)\log(2+N)\le Cn\log n\le CK_\theta\). Since \(K_\theta\to\infty\), also \(N\to\infty\) by Theorem 3. ∎

So a bound \(C(1+N)\) for a single disc is false, and the target \(C(1+N)\log(2+N)\) is the best possible local bound. The logarithm in \(K_\varphi\) can be removed only by an argument that uses the distribution of the critical points over \(M\). This is section 6.

**9.3 The order \(E\) is attained.** On the flat torus \((\mathbb R/2\pi\mathbb Z)^2\) let \(\varphi_\varepsilon=\sin ax\sin(a-1)y+\varepsilon\sin(a-1)x\sin ay\), \(E=a^2+(a-1)^2\). The set \(\{\varphi_0=0\}\) has \(4a(a-1)\) crossing points \(\big(\frac{\pi j}a,\frac{\pi k}{a-1}\big)\). The second function vanishes there only if \(a\mid j\) or \((a-1)\mid k\), that is, at \(O(a)\) of them. At every other crossing point the nodal lines of \(\varphi_\varepsilon\), for \(\varepsilon\to0\), are two arcs that turn by an angle tending to \(\frac\pi2\) each. So \(K_{\varphi_\varepsilon}\ge\pi(4a^2-O(a))\ge cE\) for small \(\varepsilon=\varepsilon(a)\). So the order in Theorem 2 cannot be improved in general. (For special surfaces and eigenfunctions \(K_\varphi\) can of course be much smaller.)

## 10. Numerical tests (not used in the proof)

All programs are in `scripts/`. They test the statements and also the intermediate inequalities.

**10.1 The local bound, harmonic model.** `trace.c` follows every nodal line of \(u=\operatorname{Re}f\) in \(D_1\) for \(f'=e^{i\theta}e^{\lambda z}\prod_{j\le n}(z-\zeta_j)\), measures the total curvature \(K\), the length and \(N\), and compares both sides of (5.5) at every step. The last column says that the left side of (5.5) never exceeded the right side. `run_families.py` runs it on random and on hierarchical configurations. In 212 runs no arc was lost. The 16 tree configurations with \(n\le32\) were repeated in quadruple precision: the same arcs, and \(K\) agrees with relative error \(1.3\cdot10^{-5}\).

| family | \(n\) | max of \(K/(1+N+n\log(2+n))\), one value for each \(n\) | max \(K/(\pi n)\) | (5.5) violated |
|---|---|---|---|---|
| uniform in \(D_1\) | 3, 5, 10, 20, 40, 80, 160 | 0.51, 0.75, 0.57, 0.61, 0.61, 0.61, 0.52 | 1.25 | never |
| level very close to a critical value | 5, 10, 20, 40 | 0.73, 0.72, 0.69, 0.66 | 1.22 | never |
| lacunary polynomials | 7, 8, 15, 26, 31 | 0.69, 0.73, 0.69, 0.63, 0.71 | 1.28 | never |
| one critical point per scale | 6, 10, 15, 20, 30, 40 | 0.95, 0.92, 0.90, 0.82, 0.78, 0.75 | 1.46 | never |
| multiple critical points at several scales | 8, 9, 15, 24, 40 | 0.88, 0.92, 0.75, 0.72, 0.55 | 1.34 | never |
| trees (clusters of clusters) | 9, 16, 27, 32, 64, 81 | 0.61, 0.55, 0.65, 0.72, 0.64, 0.60 | 1.28 | never |

In a strong field, \(\lambda=n,3n,8n\le32\) with a grid of \(n\) critical points (21 runs, quadruple precision), the first quotient was at most \(0.31\). There \(K/(\pi n)\) reaches \(3.4\), because \(\lambda\) produces curvature too; it is part of \(N\).

For the pure powers \(f=z^m-a\), \(m=2,3,5,9\), the tracer gives \(3.139630\), \(6.283181\), \(12.566371\), \(25.132741\). The exact values are \(\pi(m-1)\) (9.1).

**10.2 Lemmas 4 and 5.** `check_pointwise.py`, 1 600 188 random points in 6 families of configurations with a random \(h\). The quotient \(|W|^2|\operatorname{Im}Y'|/\mathcal Q\) was at most \(2.49\) (Lemma 5(b) allows 101). At the 790 344 points with \(\mathcal Q<\delta S_0\) the least values were \(|W|^2/S\ge0.98\), \(|W|/A_1\ge0.98\) and \(\operatorname{Re}Y'\ge0.0043>0\). The quotient of the two sides of Lemma 4, \(\int\mathcal Q/(H+n\log(n+4H))\), was at most \(10.6\).

**10.3 Lemmas 7, 8, 9, 12.** `check_global.py`, 400 exact solutions of \(\Delta u+k^2u=0\), \(k=0.05\) (sums of Bessel functions, five families). The formula for \(\Delta v\) in the proof of Lemma 7 agrees with finite differences (median error \(2\cdot10^{-7}\)), and its least value is \(-0.0025=-k^2\), the bound of Lemma 7. The largest quotients were \(n/(1+\nu)=0.08\) (Lemma 8), \(\int_{D_1}|\nabla v|/(1+N)=5.3\) (Lemma 9), \(N/(1+|Z\cap D_{11}|)=0.10\) (Lemma 12).

**10.4 Proposition 13.** `check_prop13.py`, output in `check_prop13_out.txt`. Part A compares the mean of \(K_\theta\) over 24 values of \(\theta\), found by the tracer, with \(\frac1\pi\) times the area integral: 39.533 and 39.497, 44.368 and 44.346, 60.125 and 60.136, 94.282 and 94.253 for \((n,\lambda)=(12,6),(12,10),(16,12),(24,16)\). Part B computes the area integral for the grid with \(n\) points in \(D_{1/4}\) and \(\lambda=n\):

| \(n\) | 12 | 52 | 216 | 872 | 3480 |
|---|---|---|---|---|---|
| mean of \(K_\theta/(1+N)\) | 0.509 | 0.620 | 0.730 | 0.819 | 0.913 |
| mean of \(K_\theta/(n\log n)\) | 1.876 | 1.428 | 1.234 | 1.099 | 1.017 |

The first quotient grows by about 0.1 when \(n\) is multiplied by 4, so it grows like \(\log n\). The logarithm is visible, with a small coefficient. With \(\lambda=3n\) the picture is the same (0.229, 0.269, 0.306, 0.352, 0.390).

**10.5 Extremal search.** `search.py`, output in `search_out.txt`: a random search over the critical points, \(\lambda\), the phase and the level. The largest values found, traced again with a finer step:

| \(n\) | 5 | 10 | 20 | 40 |
|---|---|---|---|---|
| \(K/(1+N+n\log(2+n))\) | 0.988 | 1.047 | 0.805 | 0.661 |
| \(K/(1+N)\) | 1.872 | 2.164 | 2.266 | 2.125 |
| evaluations (first row, second row) | 8318, 8416 | 3615, 1422 | 552, 535 | 72, 240 |

For \(n=20\) and \(n=40\) the search was too short to be near the maximum. (5.5) was never violated, and no arc was lost.

**10.6 The versions of Lemmas 4 and 5 in the paper.** The paper uses \(A=\sum|a_j|+H\), \(S=\sum|a_j|^2+H\), \(\mathcal Q=(T+HS)/A+H\) and one function \(L_j\) in place of a sum over dyadic scales. `check_paper_sec3.py`, 22 154 random points: \(\mathcal Q\) divided by the right side of (3.6) of the paper was at most \(0.983\). At the 3783 points with \(\mathcal Q<\frac1{100}S\) the least values were \(|W|/A\ge0.987\), \(|W|^2/S\ge0.991\) and \(\operatorname{Re}Y'\ge0.247\). The largest value of \(|W|^2|\operatorname{Im}Y'|/\mathcal Q\) was \(1.79\) (the paper allows 100).

`check_paper_sec4.py` tests the inequality (4.8) of the paper, which replaces (5.5), at 335 322 random points with a random direction of the nodal line (harmonic model). 102 617 of these points are in the bad set. The difference of the two sides, multiplied by \(\rho\), was at most \(-4\cdot10^{-6}\), so (4.8) was never violated. \(|\nabla\chi|/\sqrt S\) was at most \(8.63\) (the paper allows 10). The two statements (3.8) of the paper held at every point.


## 11. Hostile reading: places where a gap could hide

1. *Regularity along the nodal line.* (5.1)–(5.3) differentiate \(s\) along \(Z_{reg}\). \(s\) is only Hölder continuous near the zeros of \(g\), but on \(Z_{reg}\) we have \(w=0\) and \(\nabla u\neq0\), so \(g\ne0\), \(q\) is smooth near the point and \(s\) is \(C^1\) there. No bound for \(\nabla s\) that is uniform on \(Z_{reg}\) is claimed. The only estimate used is the integral estimate 5.4(ii).
2. *Points with \(\operatorname{Re}P=0\).* There \(\operatorname{sgn}\operatorname{Re}P\) is not defined. At such a point \(\frac{d}{d\ell}\arg F=0\) by (5.2), and \(\mathcal A(P)=\pm\frac\pi2\) is an extreme value, so its derivative is \(0\) wherever it exists. (5.4) then says \(0\ge-(\ldots)\).
3. *Zeros of \(W\) on the nodal line.* \(P\) is not defined there. The cut-off \(\chi\) vanishes near them, and \(\{\chi<1\}\) is contained in the bad set \(\mathfrak B\), where only \(|W|\le1/\rho\) is used.
4. *Sign of \(1+\operatorname{Re}Y'\).* (5.4) holds for either sign. A lower bound is needed only on \(\mathfrak G\), and (3.4) gives it in both cases of the definition of \(\mathfrak G\).
5. *Clusters and multiple critical points.* No separation of the \(\zeta_j\) is assumed anywhere. If \(\zeta_k=\zeta_j\), then \(a_j-a_k=0\), and the pair contributes to \(M(0+)\ge1\) and not to \(B\) or \(R\). Zeros of \(F\) slightly outside \(\bar D_2\) are inside \(h\). They have distance at least \(\frac12\) from \(D_{3/2}\), and \(|h|+|h'|\le H\) comes from Harnack's inequality, not from their number.
6. *Mean values over \(B(z)\).* In 5.4(iii) \(Y=1/W\) must be holomorphic in \(B(z)\). \(B(z)\) contains no \(\zeta_j\) because \(\rho(z)\le|z-\zeta_j|\), and \(|W|\ge\frac12|W(z)|>0\) in \(B(z)\) is proved there. For points of \(\mathfrak B\) this can fail, and there it is not used.
7. *Components of \(Z_{reg}\cap D_{5/4}\).* There may be closed curves, arcs that end at singular points and arcs that leave \(D_{5/4}\), and a priori infinitely many of them. Only ends at singular points give a boundary term, and there are at most \(4n\) of them.
8. *Exceptional points in Lemma 8.* \(\hat v=-\infty\) at singular points, and \(U=\infty\) is possible. The circle \(\partial D_t\) is chosen with \(U\le U_1(t)<\infty\) on it, so \(\hat v>-\infty\) on it. If \(g=0\) at a point of the circle, then \(|g|^2+w^2>0\) still gives \(w\ne0\).
9. *Atoms in Lemma 9.* \(\hat\mu\) has atoms at singular points, also in \(D_1\). The gradient of the potential of an atom is \(O(1/|z-\zeta|)\), which is integrable, and (6.5) is uniform in \(\zeta\).
10. *Lemma 10.* All discs \(D(y,4R_k)\) lie in \(D_{7/4}\), because \(R_k\le\frac1{16}\). When \(R_k=\frac1{16}\), the factor \(r/R_k=16r\) is summed over at most \(C\log(2+E)\) values of \(k\) with weight \(k+2\). This is harmless since \(r\le E^{-1/2}\). No doubling bound \(N\le C\sqrt E\) is used.
11. *Positivity.* (6.1) needs the total mass of \(\Delta v\) on \(M\), which is \(0\), and positivity of \(\Delta v+(E+2k_M)\) on all of \(M\), not only in the chart.
12. *Constants.* In sections 2 to 5 and 7 the constants are absolute, and only \(0\le V\le\frac1{400}\), \(|\nabla V|\le1\) are used. The lower bound \(V\ge\theta(M)\) enters only through (6.3), so in Lemmas 8 and 9. The constants of section 6 and 8 depend on \(A_0,\kappa,\theta,k_M\), the number of charts and \(\operatorname{Area}(M)\). Real analyticity is used only for \(\mathcal H^1(Z)\le C\sqrt E\).
13. *Measurability.* \(N\) is continuous in \(z_0\) and \(\nu\) is lower semicontinuous. The sets \(\mathfrak G\), \(\mathfrak B\) are defined by continuous functions on \(D^*\).
14. *Is the result too good?* It agrees with the torus (Bourgain–Rudnick), the order \(E\) is attained (9.3), and the local logarithm is really there (Proposition 13), so section 6 is not superfluous. For \(f=z^m-a\) the method gives the exact value up to the factor \(2\) (9.1).

## 12. Sources, what is new, doubts

**Quoted.**
- H. Donnelly, C. Fefferman, *Nodal sets of eigenfunctions on Riemannian manifolds*, Invent. Math. 93 (1988), 161–183, refereed. Theorem 1.2 (p. 161) read. It is the only non-textbook statement that the proof uses, and it is used only for Theorem 2.
- R.-T. Dong, *Nodal sets of eigenfunctions on Riemann surfaces*, J. Differential Geom. 36 (1992), 493–506, refereed. Read in a text conversion of the paper: Theorem 2.2, Theorem 3.3 with its proof, Corollary 3.6, Theorem 4.2. The function \(v\) and Lemma 7 are his. Lemma 7 is proved here. Theorem 4.2 (exponent \(\frac34\) for smooth metrics) is only mentioned.
- A. Logunov, E. Malinnikova, *Nodal sets of Laplace eigenfunctions: estimates of the Hausdorff measure in dimensions two and three*, Oper. Theory Adv. Appl. 261 (2018), 333–344, refereed. Introduction, inequality (1.1), and section 5.2 read in arXiv:1605.02595v2. Used only in the remark on smooth metrics.
- G. Roy-Fortin, *Nodal sets and growth exponents of Laplace eigenfunctions on surfaces*, Anal. PDE 8 (2015), 223–255, refereed. Theorem 1 read in arXiv:1408.7101. Lemma 12 is a version of one half of it, and it is proved here.
- OpenAI, *Sharp nodal length on smooth surfaces*, manuscript of 23 September 2026, github.com/openai/math. AI-generated, unrefereed. Theorem 1.1 and the introduction read. Used only in the remark on smooth metrics. The repository contains a Lean formalization of the theorem, which I have not checked.
- M. Castrillón López, V. Fernández Mateos, J. Muñoz Masqué, *Total curvature of curves in Riemannian manifolds*, Differential Geom. Appl. 28 (2010), 140–147, refereed. Corollary 3.6 and the example after Theorem 4.5 read in the text of the UCM repository. Used only for a comparison in section 8.
- J. Bourgain, Z. Rudnick, *On the geometry of the nodal lines of eigenfunctions of the two-dimensional torus*, arXiv:1012.3843, section 1.2 and Remark (3) in section 1.3 read: "it is not clear to us if there is an estimate of the type (1.16) for general real-analytic surfaces, or even, more modestly, any explicit bound". Used only for the question.
- Textbook facts: isothermal coordinates, unique continuation, interior and Harnack estimates, Jensen and Poisson–Jensen formulas, Riesz representation of subharmonic functions, Cauchy and Beurling transforms, Weyl's lemma, coarea formula, Carathéodory's inequality.

**From this project.** `../nodal-curvature/BLIND.md` has the set-up with \(p\), \(s\), \(F\) (section 2), Lemma 12 with its proof, and the averaging in section 8. The coordinator's notes suggested the local target \((1+N)\log(2+N)\), the quantity \(|\operatorname{Im}(W'\bar W/W)|\) and a telescoping of scales.

**New here, as far as I know.**
- The angle function \(\mathcal A(P)\), \(P=g/W\), with the differential inequality (5.4), (5.5). It replaces the counting of U-turns and the separate treatment of regimes.
- The functional \(\mathcal Q\) with Lemmas 4 and 5, valid for every configuration of critical points.
- Theorem 3 with \(n\log(2+n)\), and Proposition 13, which shows that the logarithm in it is necessary.
- Lemma 8 (critical points against the mass of Dong's function), Lemma 9 and Lemma 10 (large mass is rare), which remove the logarithm in the sum.
- Theorems 1 and 2. I searched for earlier bounds \(K_\varphi\le K(E)\) on general surfaces and found none, but a search of this kind is never complete.

**What this does and does not settle.** It settles the question of Bourgain and Rudnick for every compact real-analytic surface, if the proof is correct, with the order \(E\) that they have on the torus. Not settled is the tail of \(N\) itself. The corollary in section 8 gives \(|\{n>s\}|\le Cs^{-3/2}\), but for \(N\) I have only \(|\{N>s\}|\le Cs^{-1}\) from \(I\le C\). The question was asked as a way to remove the logarithm, and the proof does not need it. The sharp dependence of \(C_M\) on \(M\) is not studied.

**Doubts.** I know of no gap. The steps that an auditor should check first are (5.3)–(5.5) with the choice of \(\mathfrak G\) and \(\mathfrak B\), Lemma 5(a), the use of (6.3)–(6.4) in Lemma 8, and Steps 1 and 2 of Lemma 10. These are the steps without a model in the literature that I know. All of them were tested numerically (section 10).
