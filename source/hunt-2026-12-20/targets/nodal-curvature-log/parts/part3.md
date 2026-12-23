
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
This is the bound for both definitions. (For the limit (1.15) there is an exact formula, \(\int|k_g|\) plus the exterior angles: M. Castrillón López, V. Fernández Mateos, J. Muñoz Masqué, *Total curvature of curves in Riemannian manifolds*, Differential Geom. Appl. 28 (2010), 140–147, Corollary 3.6. For the supremum (1.14) this formula is false if the curvature of \(M\) is positive. Their example is a small circle on the round sphere.) ∎

**Corollary (tail of the number of critical points; not used).** If \(M\) is real-analytic, then in every chart \(|\{z_0\in D_{5/4}:\nu(z_0)>s\}|\le C\,s^{-3/2}\) for all \(s\ge1\). By Lemma 8 the same holds for \(n(z_0)\) in place of \(\nu(z_0)\), on the set where \(Z\cap D(z_0,r)\ne\emptyset\).

*Proof.* \(I\le C\) by Lemma 12 and the length bound. Step 2 of Lemma 10 gives \(|T_k|\le2^{-k}\int_{T_k}\nu\le C2^{-k}(2^{-k/2}+r)\) for \(k\ge k_0\). If \(T_k\neq\emptyset\), then \(2^k\le CE\) by (6.1), so \(r\le E^{-1/2}\le C2^{-k/2}\) and \(|T_k|\le C2^{-3k/2}\). Sum over \(2^{k+1}>s\). ∎
