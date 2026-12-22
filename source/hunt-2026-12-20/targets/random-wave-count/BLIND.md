<!-- Blind reconstruction for P318. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-7eb83c23-b844-5517-ae44-a7c0c1c6ec38) that saw only
the statement, not our proof; final message of 12:45 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

RECONSTRUCTED

All three parts are true. Part (2) holds even without its hypothesis on the second derivatives. For (3) I prove \(4\pi c(0)\le 0.19137\) with a six-line table of elementary integrals, and \(4\pi c(0)\le 0.18946\) with a short program in integer arithmetic. Both are below 0.1924.

## 0. The statement, copied word for word

```
SETTING. f is a real, centred, stationary Gaussian field on R^2 that is almost surely of class C^2, and grad f(0) is a nondegenerate Gaussian vector. For a real number l let Z = {f = l}. Almost surely Z is a C^2 curve whose components are closed curves ("loops") and curves that go to infinity at both ends. Z is oriented by its unit tangent tau so that (tau, grad f/|grad f|) is positively oriented, s is arc length, k is the signed curvature, S_t x is the point reached from x in Z after arc length t. For a function F(x) = F(f(x + .)) on Z put <F> = E int_{Z cap [0,1]^2} F ds. Let c(l) be the mean number of loops of Z per unit area (that is, lim E N_R / R^2, where N_R is the number of loops contained in [0,R]^2).

THE STATEMENT (it may be true or false; find out which).

(1) For T > 0 and x in Z let theta_T(x) = int_0^T k(S_u x) du. Then 2 pi c(l) <= < |theta_T| > / T for every T > 0, and < |theta_T| > / T converges to < |k| > for T -> 0 and to 2 pi c(l) for T -> infinity.

(2) If the vector (f_11, f_12, f_22)(0) of second derivatives is nondegenerate, then 2 pi c(l) < < |k| > (strict inequality) for every level l.

(3) Let f be the random plane wave, E f(x) f(y) = J_0(|x-y|), and l = 0. (Here < |k| >/(2 pi) = 1/(4 pi * sqrt(2) pi), that is 4 pi < |k| >/(2 pi) = 1/(sqrt(2) pi) = 0.2251.) Then 4 pi c(0) < 0.1924.
```

Output of `date -u` when the copy was made: `Tue Dec 22 12:08:56 PM UTC 2026`

## 1. Preliminaries

**Notation.** \(n=\nabla f/|\nabla f|\), and \(\tau\) is \(n\) rotated by \(-90^\circ\). \(X=d/ds\) is the derivative along \(Z\), \(Q_R=[0,R]^2\), \(\sigma^2=E f(0)^2\), and \(p_0\) is the density of \(f(0)\). We have \(\sigma>0\), since \(\sigma=0\) would give \(f\equiv 0\). Differentiating \(f=l\) twice along \(Z\) gives

\[ k=-D^2f(\tau,\tau)/|\nabla f|. \qquad (1.1) \]

Almost surely \(\nabla f\ne 0\) on \(Z\) (Bulinskaya's lemma, part of the setting). \(S_t\) is the flow of the \(C^1\) field \(\tau\). It is defined on \(Z\) for all \(t\), preserves arc length on \(Z\), and moves points by at most \(|t|\). By stationarity \(B\mapsto E\int_{Z\cap B}F\,ds\) is a translation invariant measure, so

\[ E\int_{Z\cap B}F\,ds=|B|\,\langle F\rangle \qquad (F\ge 0,\ B \text{ a square or a disc}). \qquad (1.2) \]

**Theorem of turning tangents (Hopf).** For a simple closed regular \(C^2\) plane curve, \(\oint k\,ds=\pm 2\pi\).

**Lemma 1 (Rice formula, upper bound).** Let \(F(x)=F(f(x+\cdot))\ge 0\) be a.s. continuous on the open set \(O=\{\nabla f\neq 0\}\). Suppose that \(G(\lambda)=p_0(\lambda)\,E[\,F(0)|\nabla f(0)|\ |\ f(0)=\lambda\,]\) is finite and continuous for \(\lambda\) near \(l\). Then \(\langle F\rangle\le G(l)\).

*Proof.* Let \(U\supset[0,1]^2\) be open and bounded and \(I(\lambda)=E\int_{\{f=\lambda\}\cap U\cap O}F\,dH^1\). The coarea formula says \(\int\chi|\nabla f|\,dx=\int_{\mathbb R}\int_{\{f=\lambda\}}\chi\,dH^1\,d\lambda\) for locally Lipschitz \(f\) and Borel \(\chi\ge 0\). Apply it to \(\chi=1_{U\cap O}F\,\varphi(f)\) with \(0\le\varphi\in C_c(\mathbb R)\) supported near \(l\), and take expectations: \(\int\varphi I\,d\lambda=|U|\int\varphi G\,d\lambda\). So \(I=|U|G\) for almost every \(\lambda\) near \(l\). Choose such \(\lambda_j\to l\). Almost surely \(Z\subset O\), and then near every point of \(Z\cap U\) the sets \(\{f=\lambda_j\}\) are \(C^1\) graphs converging in \(C^1\) to \(Z\) (implicit function theorem). A finite partition of unity on the compact set \(Z\cap[0,1]^2\) gives \(\int_{Z\cap[0,1]^2}F\,ds\le\liminf_j\int_{\{f=\lambda_j\}\cap U\cap O}F\,dH^1\). By Fatou's lemma \(\langle F\rangle\le\lim_j|U|G(\lambda_j)=|U|G(l)\). Let \(|U|\to 1\). ∎

(In fact equality holds, by the Rice formula for level sets. Only "\(\le\)" is used below.)

**Finiteness.** By stationarity \(\nabla f(0)\) is independent of \((f(0),D^2f(0))\), and \(D^2f(0)=-\sigma^{-2}f(0)\,C+\tilde D\), where \(C\) is the covariance matrix of \(\nabla f(0)\) and \(\tilde D\) is independent of \(f(0)\). Extend \(k\) to \(O\) by (1.1). Then \(G(\lambda)=p_0(\lambda)E|\nabla f(0)|\) for \(F=1\), and \(G(\lambda)=p_0(\lambda)E|\tilde D(\tau,\tau)-\lambda\sigma^{-2}C(\tau,\tau)|\) for \(F=|k|\), with \(\tau=\tau(0)\) independent of \(\tilde D\). Both are finite and continuous, so

\[ \langle 1\rangle<\infty,\qquad \langle|k|\rangle<\infty. \qquad (1.3) \]

**Lemma 2 (invariance).** \(\langle F\circ S_t\rangle=\langle F\rangle\) for measurable \(F\ge 0\) and \(t\in\mathbb R\).

*Proof.* \(S_t\) is an arc length preserving bijection of \(Z\), and \(S_t(Z\cap Q_R)\subset Z\cap[-|t|,R+|t|]^2\). With (1.2), \(R^2\langle F\circ S_t\rangle\le(R+2|t|)^2\langle F\rangle\). Let \(R\to\infty\): \(\langle F\circ S_t\rangle\le\langle F\rangle\). Apply this to \(F\circ S_t\) and \(-t\) for the converse. ∎

**The flow as a measure preserving flow.** Let \(\mathcal X\) be the set of \(\omega\in C^2(\mathbb R^2)\) with \(\omega(0)=l\) and \(\nabla\omega\ne 0\) on \(\{\omega=l\}\). It is a \(G_\delta\) set in the Polish space \(C^2(\mathbb R^2)\). \(\Phi_t\omega=\omega(S_t0+\cdot)\) is a flow on \(\mathcal X\), jointly continuous in \((t,\omega)\), because solutions of an ODE depend continuously on the \(C^1\) vector field. The measure \(\mu(A)=\langle 1_A\rangle\) on \(\mathcal X\) is finite by (1.3) and \(\Phi_t\)-invariant by Lemma 2, and \(\int F\,d\mu=\langle F\rangle\).

**Lemma 3.** Let \(\Lambda(x)\) be the length of the component of \(Z\) through \(x\) if it is a loop, and \(\Lambda(x)=\infty\) otherwise. Then \(\lim E N_R/R^2\) exists and \(c(l)=\langle 1_{\Lambda<\infty}/\Lambda\rangle<\infty\).

*Proof.* A loop contained in \(Q_R\) contributes exactly 1 to \(\int_{Z\cap Q_R}1_{\Lambda<\infty}\Lambda^{-1}ds\), so \(E N_R\le R^2\langle 1_{\Lambda<\infty}/\Lambda\rangle\). Conversely let \(D>0\), \(R>2D\), and let \(\mathrm{diam}\) be the diameter of the component through \(x\). A loop of diameter \(\le D\) that meets \([D,R-D]^2\) lies in \(Q_R\). Hence \(N_R\ge\int_{Z\cap[D,R-D]^2}1_{\mathrm{diam}\le D}\,\Lambda^{-1}ds\) and \(E N_R\ge(R-2D)^2\langle 1_{\mathrm{diam}\le D}/\Lambda\rangle\). Let \(R\to\infty\), then \(D\to\infty\) (monotone convergence). Finiteness: \(2\pi N_R\le\int_{Z\cap Q_R}|k|\,ds\) by Hopf's theorem, so \(2\pi E N_R\le R^2\langle|k|\rangle\). ∎

## 2. Proof of (1): TRUE

**(a) The inequality.** Let \(\gamma\subset Z\) be a loop. By Fubini, and since \(S_u\) preserves arc length on \(\gamma\), \(\oint_\gamma\theta_T\,ds=\int_0^T\oint_\gamma k(S_ux)\,ds(x)\,du=\pm2\pi T\). Hence
\[ 2\pi T\,N_R\le\sum_{\gamma\subset Q_R}\oint_\gamma|\theta_T|\,ds\le\int_{Z\cap Q_R}|\theta_T|\,ds. \]
Take expectations, divide by \(TR^2\) and let \(R\to\infty\): \(2\pi c(l)\le\langle|\theta_T|\rangle/T\) for every \(T>0\).

**(b) \(T\to 0\).** Since \(f\in C^2\), \(k\) is continuous along \(Z\), so \(k\circ S_u\to k\) pointwise as \(u\to 0\). By Lemma 2, \(\langle|k\circ S_u|\rangle=\langle|k|\rangle<\infty\). Pointwise convergence together with convergence of the \(L^1\) norms implies \(L^1\) convergence (Scheffé–Riesz), so \(\langle|k\circ S_u-k|\rangle\to 0\). Therefore
\[ \big|\langle|\theta_T|\rangle/T-\langle|k|\rangle\big|\le\frac1T\int_0^T\langle|k\circ S_u-k|\rangle\,du\to 0. \]

**(c) Lemma 4 (embedded rays).** Let \(\gamma:[0,\infty)\to\mathbb R^2\) be injective and \(C^1\) with \(|\gamma'|=1\) and \(|\gamma(t)|\to\infty\). Let \(\theta\) be a continuous angle of \(\gamma'\). Then there are \(T_j\to\infty\) with \((\theta(T_j)-\theta(0))/T_j\to 0\).

*Proof.* On \(\Delta=\{0\le s\le t<\infty\}\) let \(e(s,t)=\frac{\gamma(t)-\gamma(s)}{|\gamma(t)-\gamma(s)|}\) for \(s<t\) and \(e(s,s)=\gamma'(s)\). This is well defined because \(\gamma\) is injective, and continuous because \(\gamma\) is \(C^1\). \(\Delta\) is convex, so \(e=e^{i\Theta}\) with a continuous \(\Theta:\Delta\to\mathbb R\), and \(\Theta(s,s)\) is a continuous angle of \(\gamma'(s)\). So
\[ \theta(T)-\theta(0)=[\Theta(T,T)-\Theta(0,T)]+[\Theta(0,T)-\Theta(0,0)]. \]
*First bracket.* For \(R>|\gamma(0)|\) let \(T=T_R\) be the first time with \(|\gamma(T)|=R\). Then \(T_R\ge R-|\gamma(0)|\to\infty\). For \(s<T\) we have \(|\gamma(s)|<R\), so \((\gamma(T)-\gamma(s))\cdot\gamma(T)>0\). Thus \(e(s,T)\), \(0\le s\le T\), stays in a closed half circle, and the first bracket is at most \(\pi\) in absolute value.
*Second bracket.* Let \(\varepsilon>0\) and choose \(t_\varepsilon>0\) with \(|\gamma(t)-\gamma(0)|\ge 1/\varepsilon\) for \(t\ge t_\varepsilon\). \(\Theta(0,t)\) is an angle of \(\gamma(t)-\gamma(0)\), so \(|\partial_t\Theta(0,t)|\le 1/|\gamma(t)-\gamma(0)|\le\varepsilon\) for \(t\ge t_\varepsilon\). So the second bracket is at most \(\text{const}(\varepsilon)+\varepsilon T\) in absolute value, hence \(o(T)\). ∎

**(d) \(T\to\infty\).** Birkhoff–Khinchin theorem: if \((\Phi_t)\) is a measurable measure preserving flow on a finite measure space and \(k\in L^1(\mu)\), then \(\frac1T\int_0^Tk\circ\Phi_u\,du\) converges \(\mu\)-a.e. and in \(L^1(\mu)\) as \(T\to\infty\). By section 1 it applies to \((\mathcal X,\mu,\Phi_t)\). So \(\theta_T/T\to\bar k\) a.e. and in \(L^1(\mu)\), and \(\langle|\theta_T|\rangle/T\to\langle|\bar k|\rangle\). No ergodicity is used. It remains to find \(\bar k\).

- On a loop, \(\theta_{j\Lambda}=\pm2\pi j\) for \(j=1,2,\dots\), so \(|\bar k|=2\pi/\Lambda\).
- On a component that goes to infinity at both ends, \(u\mapsto S_ux\), \(u\ge 0\), satisfies the hypotheses of Lemma 4. So \(\bar k=0\) wherever the limit exists.

Hence \(\langle|\bar k|\rangle=2\pi\langle 1_{\Lambda<\infty}/\Lambda\rangle=2\pi c(l)\) by Lemma 3. This proves (1). ∎

## 3. Proof of (2): TRUE, for every field of the setting

For \(T>0\) let \(\Psi_T(x)=\int_0^T|k(S_ux)|\,du-\big|\int_0^Tk(S_ux)\,du\big|\ge 0\). By Lemma 2, \(\langle\Psi_T\rangle=T\langle|k|\rangle-\langle|\theta_T|\rangle\). By (1), \(2\pi c(l)\le\langle|\theta_T|\rangle/T=\langle|k|\rangle-\langle\Psi_T\rangle/T\). So it suffices to show \(\langle\Psi_T\rangle>0\) for one \(T\). I only use that \(\nabla f(0)\) is nondegenerate.

**Step 1 (a model function with an inflection point).** By Bochner's theorem \(E f(x)f(y)=\int e^{i(x-y)\cdot\xi}d\rho(\xi)\) with a finite symmetric measure \(\rho\), and \(\mathrm{Var}(\nu\cdot\nabla f(0))=\int(\nu\cdot\xi)^2d\rho\) for \(\nu\in\mathbb R^2\). This is positive for all \(\nu\ne 0\), so \(\rho\) is not carried by a line through 0. Hence \(\operatorname{supp}\rho\) contains two linearly independent vectors \(\xi_1,\xi_2\). Choose a unit vector \(e\) not orthogonal to any of \(\xi_1,\ \xi_2,\ \xi_1-\xi_2,\ \xi_1+\xi_2\), and put \(t_j=\xi_j\cdot e\). Then \(t_1t_2\ne 0\) and \(t_1^2\ne t_2^2\). Let
\[ \omega_0(x)=\frac{l}{t_1^2-t_2^2}\big(t_1^2\cos(\xi_2\cdot x)-t_2^2\cos(\xi_1\cdot x)\big)+t_2\sin(\xi_1\cdot x)-t_1\sin(\xi_2\cdot x). \]
Then \(\omega_0(0)=l\), \(\nabla\omega_0(0)=t_2\xi_1-t_1\xi_2\ne 0\), \(\partial_e\omega_0(0)=0\), \(\partial_e^2\omega_0(0)=0\) and \(\partial_e^3\omega_0(0)=-t_1t_2(t_1^2-t_2^2)\ne 0\). So the level line \(\{\omega_0=l\}\) passes through 0 with tangent \(\pm e\). Its curvature vanishes at 0 by (1.1). Since \(d\tau/ds=kn=0\) at 0, the derivative of the curvature there is \(\mp\partial_e^3\omega_0(0)/|\nabla\omega_0(0)|\ne 0\). So \(k\) changes sign at 0. For small \(\delta>0\), \(T=2\delta\) and \(x_0=S_{-\delta}0\), we get \(\Psi_T(x_0)>0\) for the field \(\omega_0\).

**Step 2 (stability).** For \(\omega\in C^2\) and \(y\) with \(\nabla\omega(y)\neq 0\), let \(S_uy\) be the flow of \(\nabla\omega/|\nabla\omega|\) rotated by \(-90^\circ\) (it stays on the level line of \(\omega\) through \(y\)), and define \(k\) and \(\Psi_T(\omega,y)\) by (1.1) and the formula above. Let \(\mathcal K\) be a closed disc containing a neighbourhood of the arc \(\{S_ux_0:0\le u\le T\}\) of \(\omega_0\). By continuous dependence of ODE solutions, \(\Psi_T(\omega,y)\) is continuous in \((\omega,y)\in C^2(\mathcal K)\times\mathbb R^2\) near \((\omega_0,x_0)\). So there are \(\varepsilon,\eta>0\) with \(\Psi_T(\omega,y)>0\) whenever \(\|\omega-\omega_0\|_{C^2(\mathcal K)}<\varepsilon\) and \(|y-x_0|<\eta\). As \(\nabla\omega_0(x_0)\ne 0\), \(\omega_0-l\) has opposite signs at two points of the disc \(B(x_0,\eta)\). After decreasing \(\varepsilon\), the same holds for \(\omega-l\), so \(\{\omega=l\}\) meets \(B(x_0,\eta)\).

If \(\|f-\omega_0\|_{C^2(\mathcal K)}<\varepsilon\), then a.s. \(Z\cap B(x_0,\eta)\) contains a \(C^2\) arc of positive length, and \(\Psi_T>0\) on it. So if this event has positive probability, then by stationarity \(\pi\eta^2\langle\Psi_T\rangle=E\int_{Z\cap B(x_0,\eta)}\Psi_T\,ds>0\), and (2) is proved.

**Step 3 (\(P(\|f-\omega_0\|_{C^2(\mathcal K)}<\varepsilon)>0\)).** Write \(\omega_0(x)=\sum_{j=1,2}\alpha_j\cos(\xi_j\cdot x)+\beta_j\sin(\xi_j\cdot x)\). For \(r>0\) let \(B_j=B(\xi_j,r)\), \(m_j=\rho(B_j)>0\), and
\[ \omega_r(x)=\sum_{j=1,2}\frac1{m_j}\int_{B_j}\big(\alpha_j\cos(\xi\cdot x)+\beta_j\sin(\xi\cdot x)\big)d\rho(\xi)=\int a(\xi)e^{-i\xi\cdot x}d\rho(\xi), \]
\[ a=\sum_{j=1,2}\frac1{2m_j}\big[\alpha_j(1_{B_j}+1_{-B_j})+i\beta_j(1_{B_j}-1_{-B_j})\big],\qquad a(-\xi)=\overline{a(\xi)}. \]
As \(r\to 0\), \(\omega_r\to\omega_0\) in \(C^2(\mathcal K)\), because the \(x\)-derivatives of order \(\le2\) of \(\cos(\xi\cdot x)\) and \(\sin(\xi\cdot x)\) are uniformly continuous in \((x,\xi)\) on compact sets. Fix \(r\) with \(\|\omega_r-\omega_0\|_{C^2(\mathcal K)}<\varepsilon/2\) and \(\omega_r\not\equiv 0\).

Let \(\mathcal H\) be the closed real linear span of \(\{f(x)\}\) in \(L^2(P)\). The map \(f(x)\mapsto e^{ix\cdot\xi}\) extends to an isometry of \(\mathcal H\) into the real Hilbert space of all \(b\in L^2(\rho;\mathbb C)\) with \(b(-\xi)=\overline{b(\xi)}\). It is onto: if such a \(b\) is orthogonal to all \(e^{ix\cdot\xi}\), then \(\int b(\xi)e^{-ix\cdot\xi}d\rho=0\) for all \(x\), so \(b\rho=0\) by uniqueness of Fourier transforms of finite measures. The function \(a\) belongs to this space. Hence there is \(Y\in\mathcal H\) (the preimage of \(a\)) with \(E[Yf(x)]=\omega_r(x)\) for all \(x\). Let \(\kappa=EY^2>0\). The field \(\tilde f=f-\kappa^{-1}Y\omega_r\) is uncorrelated with \(Y\), hence independent of \(Y\), and
\[ P\big(\|f-\omega_r\|_{C^2(\mathcal K)}<\tfrac\varepsilon2\big)\ \ge\ P\big(\|\tilde f\|_{C^2(\mathcal K)}<\tfrac\varepsilon4\big)\;P\big(|\kappa^{-1}Y-1|\,\|\omega_r\|_{C^2(\mathcal K)}<\tfrac\varepsilon4\big). \]
The second factor is positive because \(Y\sim N(0,\kappa)\). The first factor is positive for every centred Gaussian field with paths in the separable Banach space \(C^2(\mathcal K)\). Indeed, let \(\tilde f'\) be an independent copy. Then \(\tilde f-\tilde f'\) has the law of \(\sqrt2\tilde f\). For every \(\delta>0\) countably many balls of radius \(\delta\) cover \(C^2(\mathcal K)\), so some ball \(B(b,\delta)\) has positive probability, and \(P(\|\sqrt2\tilde f\|<2\delta)\ge P(\tilde f\in B(b,\delta))^2>0\). ∎

## 4. Proof of (3): TRUE

### 4.1 Adding a derivative

Let \(g(x)=g(f(x+\cdot))\) be a function on \(Z\) that is a.s. \(C^1\) along \(Z\). For a loop \(\gamma\) we have \(\oint_\gamma Xg\,ds=0\), so \(2\pi=|\oint_\gamma(k+Xg)\,ds|\le\oint_\gamma|k+Xg|\,ds\). Sum over the loops in \(Q_R\), take expectations, divide by \(R^2\) and let \(R\to\infty\):
\[ 2\pi c(l)\le\langle|k+Xg|\rangle\qquad\text{for every such } g. \qquad (4.1) \]
(The inequality in (1) is the case \(g(x)=\frac1T\int_0^T\theta_u(x)\,du\), for which \(k+Xg=\theta_T/T\).) I now choose a \(g\) that depends only on the first and third derivatives of \(f\) at \(x\). Then \(\langle|k+Xg|\rangle\) is an explicit integral.

### 4.2 The derivatives of \(f\) along a nodal line

Let \(f\) be the random plane wave and \(l=0\). Its covariance is smooth, so \(f\in C^\infty\) a.s. Moreover \(\Delta f=-f\), because \(E(\Delta f(x)+f(x))^2=0\). Let \(\partial=\partial_1+i\partial_2\), so \(\partial\bar\partial f=\Delta f=-f\). On \(O\) let \(\psi\) be the angle of \(\tau\), and
\[ F_m=e^{-im\psi}\,\partial^mf\quad(m\ge 0). \]
This is \((\partial_\tau+i\partial_n)^mf\) at \(x\) with the frame \((\tau,n)\) held fixed. In particular \(F_1=ip\) with \(p=|\nabla f|>0\). Write \(F_2=u+iv\), \(F_3=q+ir\), \(F_4=s+it\). On \(Z\) we have \(F_0=f=0\) and \(X\psi=k\), so \(XF_m=-imkF_m+e^{-im\psi}\partial_\tau\partial^mf\). Since \(\partial_\tau=\frac12(e^{-i\psi}\partial+e^{i\psi}\bar\partial)\) and \(\bar\partial\partial^mf=-\partial^{m-1}f\),
\[ XF_m=\tfrac12(F_{m+1}-F_{m-1})-imk\,F_m\qquad(m\ge 1)\ \text{ on } Z. \qquad (4.2) \]
The case \(m=1\) gives \(k=-u/(2p)\) and \(Xp=v/2\). The case \(m=3\) gives \(Xq=\frac{s-u}2-\frac{3ur}{2p}\) and \(Xr=\frac{t-v}2+\frac{3uq}{2p}\). So for \(g=g(p,q,r)\) of class \(C^1\) on \(\{p>0\}\), on \(Z\):
\[ 2(k+Xg)=-uM_1+vM_2+sM_3+tM_4, \qquad (4.3) \]
\[ M_1=\tfrac1p+\big(1+\tfrac{3r}p\big)g_q-\tfrac{3q}p\,g_r,\quad M_2=g_p-g_r,\quad M_3=g_q,\quad M_4=g_r. \]

### 4.3 The Gaussian law

\(E f(x)f(y)=J_0(|x-y|)=\frac1{2\pi}\int_0^{2\pi}e^{i(x-y)\cdot(\cos\varphi,\sin\varphi)}d\varphi\), and \(\partial\) multiplies \(e^{ix\cdot(\cos\varphi,\sin\varphi)}\) by \(ie^{i\varphi}\). So for \(m,j\ge 0\), at the point 0,
\[ E\big[\partial^mf\,\overline{\partial^jf}\big]=\delta_{mj},\qquad E\big[\partial^mf\,\partial^jf\big]=\delta_{m+j,0}. \]
Hence \(f(0)\sim N(0,1)\), and \(\partial^mf(0)\), \(m\ge 1\), are standard complex Gaussian variables (real and imaginary part independent \(N(0,\frac12)\)); all these variables are independent. Such a law does not change under multiplication by a number of modulus 1. So, conditionally on \(\partial f(0)\), the variables \(F_2,F_3,F_4\) at 0 are independent standard complex Gaussian. Therefore \(f(0),p,u,v,q,r,s,t\) at 0 are independent, \(p\) has density \(2pe^{-p^2}\), and the other six are \(N(0,\frac12)\).

Apply Lemma 1 to \(F=\frac12|-uM_1+vM_2+sM_3+tM_4|\), which is continuous on \(O\) and equals \(|k+Xg|\) on \(Z\). Here \(G(\lambda)=(2\pi)^{-1/2}e^{-\lambda^2/2}E[pF]\), so \(\langle|k+Xg|\rangle\le(2\pi)^{-1/2}E[pF]\). Given \((p,q,r)\), the sum in \(F\) is \(N(0,M/2)\) with \(M=M_1^2+M_2^2+M_3^2+M_4^2\), and \(E|N(0,M/2)|=\sqrt{M/\pi}\). With (4.1),
\[ 4\pi c(0)\le 2\langle|k+Xg|\rangle\le\frac1{\sqrt2\,\pi}\,E\big[p\sqrt M\big]. \qquad (4.4) \]
(For \(g=0\) the right side is \(1/(\sqrt2\pi)=0.2251\), the number in the statement.)

### 4.4 Reduction to the unit disc

Let \(\varrho=\sqrt{p^2+q^2+r^2}\), \((x,y,z)=(q,r,p)/\varrho\), and \(g=\Gamma(x,y)\) with a polynomial \(\Gamma\). Then \(g\) is homogeneous of degree 0 in \((p,q,r)\) and its derivatives are homogeneous of degree \(-1\), so \(p\sqrt M\) depends only on \((x,y,z)\). The density of \((p,q,r)\) is \(\frac2\pi p\,e^{-\varrho^2}\) on \(\{p>0\}\), \(\int_0^\infty\varrho^3e^{-\varrho^2}d\varrho=\frac12\), and \(z\,d\omega=dx\,dy\) on the half sphere \(z>0\). So \((x,y)\) is uniformly distributed in the unit disc, and
\[ 4\pi c(0)\le\frac J{\sqrt2\,\pi},\qquad J=\frac1\pi\iint_{x^2+y^2<1}S\,dx\,dy,\qquad S=p\sqrt M,\quad z=\sqrt{1-x^2-y^2}. \qquad (4.5) \]
Let \(H=x\Gamma_x+y\Gamma_y\) and \((a_q,a_r,a_p)=\varrho\,(g_q,g_r,g_p)\). Then \(a_q=\Gamma_x-xH\), \(a_r=\Gamma_y-yH\), \(a_p=-zH\). Moreover \(pM_1=1+(z+3y)a_q-3xa_r\), \(ya_q-xa_r=y\Gamma_x-x\Gamma_y\), \(pM_2=z(a_p-a_r)\), \(pM_3=za_q\) and \(pM_4=za_r\). Hence
\[ S^2=\big[1+za_q+3(y\Gamma_x-x\Gamma_y)\big]^2+z^2\big[(a_p-a_r)^2+a_q^2+a_r^2\big]. \qquad (4.6) \]
\(S\) is bounded, so \(E[pF]<\infty\) in 4.3.

### 4.5 The choice of \(g\)

Take \(\Gamma=-\frac x5(2-y)\), that is
\[ g=-\frac{q}{5\varrho}\Big(2-\frac r\varrho\Big). \]
Put \(W=2(1-y)\), \(K=2-y-x^2W\), \(U=1+yW\), \(L=5-6y+3y^2-3x^2\). Then \(a_q=-\frac K5\), \(a_r=\frac{xU}5\), \(a_p=\frac{xzW}5\), and
\[ 25\,S^2=(L-zK)^2+z^2\big[K^2+x^2U^2+x^2(U-zW)^2\big]. \qquad (4.7) \]
We need \(J/(\sqrt2\pi)<0.1924\), that is \(J<0.85481\).

### 4.6 The bound with a table

For fixed \(y\) put \(h=\sqrt{1-y^2}\), \(x=h\sin\alpha\), \(z=h\cos\alpha\). Then \(\int_{-h}^hx^iz^jdx=b_{ij}h^{i+j+1}\) with \(b_{ij}=\int_{-\pi/2}^{\pi/2}\sin^i\alpha\,\cos^{j+1}\alpha\,d\alpha\):
\(b_{00}=2\), \(b_{20}=\frac23\), \(b_{40}=\frac25\), \(b_{02}=\frac43\), \(b_{22}=\frac4{15}\), \(b_{42}=\frac4{35}\), \(b_{24}=\frac{16}{105}\), \(b_{01}=\frac\pi2\), \(b_{21}=\frac\pi8\), \(b_{41}=b_{23}=\frac\pi{16}\).
By (4.7), \(25S^2=L^2-2zLK+2z^2K^2+2x^2z^2U^2-2x^2z^3UW+x^2z^4W^2\). With \(L_0=5-6y+3y^2\) and \(K_0=2-y\), so \(L=L_0-3x^2\) and \(K=K_0-Wx^2\), we get
\[ \int_{-h}^h25S^2dx=h\Big[2L_0^2-4L_0h^2+\tfrac83K_0^2h^2+\big(\tfrac{18}5-\tfrac{16}{15}K_0W+\tfrac8{15}U^2\big)h^4+\tfrac8{21}W^2h^6\Big] \]
\[ \qquad-\pi\Big[L_0K_0h^2-\tfrac14(L_0W+3K_0)h^4+\tfrac18W(3+U)h^6\Big]=h\,\mathcal E(y)-\pi\,\mathcal O(y), \qquad (4.8) \]
\[ 105\,\mathcal E=4416-10624y+13344y^2-10240y^3+3528y^4+832y^5-352y^6-128y^7+64y^8, \]
\[ 4\,\mathcal O=28-45y+6y^2+20y^3-4y^4+13y^5-34y^6+14y^7+4y^8-2y^9. \]
Cut \((-1,1)\) into intervals \(I_i\). Cauchy–Schwarz in \(x\) on each chord, and then in \(y\) on each \(I_i\), gives
\[ J\le\frac1{5\pi}\int_{-1}^1\sqrt{2h}\,\sqrt{h\mathcal E-\pi\mathcal O}\,dy\le\frac1{5\pi}\sum_i\sqrt{w_iT_i},\qquad w_i=\int_{I_i}2h\,dy,\quad T_i=\int_{I_i}(h\mathcal E-\pi\mathcal O)\,dy. \]
These integrals are elementary: \(\int h\,dy=\frac12(yh+\arcsin y)\), \(\int yh\,dy=-\frac13h^3\), and \((n+2)\int y^nh\,dy=-y^{n-1}h^3+(n-1)\int y^{n-2}h\,dy\).

| \(I_i\) | \(w_i\) | \(T_i\) | \(\sqrt{w_iT_i}\) |
|---|---|---|---|
| \([-1,-3/4]\) | 0.226655877 | 28.0172311 | 2.51997422 |
| \([-3/4,-1/2]\) | 0.387528972 | 25.8912517 | 3.16758744 |
| \([-1/2,-1/4]\) | 0.461869763 | 15.4363841 | 2.67013091 |
| \([-1/4,0]\) | 0.494741714 | 7.65416417 | 1.94597901 |
| \([0,3/10]\) | 0.590874414 | 3.83356289 | 1.50504293 |
| \([3/10,1]\) | 0.979921912 | 2.43955798 | 1.54614887 |

The last column sums to 13.354863…, so \(J\le13.354864/(5\pi)<0.850198\) and
\[ 4\pi c(0)\le J/(\sqrt2\pi)<0.191362<0.1924. \]
The expansion (4.8) was checked by program P1, and the table was computed in ball arithmetic by program P2. ∎

### 4.7 Second, independent evaluation of \(J\)

Program P3 bounds \(J\) without (4.8). It covers the half disc \(x\ge 0\) by squares of side \(1/N\) and bounds (4.7) from above on each square by interval arithmetic with integers only, rounding outward (\(S\) is even in \(x\)). For \(N=2048\) it proves \(J\le0.84170995\) and \(4\pi c(0)\le0.18945131\). Already \(N=256\) gives \(0.19163234<0.1924\).

Program P4 is a third check, in ball arithmetic, with other coordinates and the unsimplified formula (4.6). It gives \(4\pi c(0)\le0.18964\) for the same \(g\). With other polynomials \(\Gamma\) it gives slightly smaller rigorous numbers, for example \(4\pi c(0)\le0.18574\) for \(\Gamma=\frac x{100}(-43+32y-34y^2+21y^3)\). This is not needed for (3).

## 5. Programs and their output

Python 3.12.3, sympy 1.14.0, python-flint 0.9.0. P1 checks the algebra in exact arithmetic. P2 or P3 alone completes the proof of (3).

**P1: the identities (4.3), (4.7), (4.8).** Every printed difference must be 0.

```python
import sympy as sp
R=sp.Rational; p,q,r=sp.symbols('p q r',positive=True); u,v,s,t=sp.symbols('u v s t',real=True)
rho=sp.sqrt(p**2+q**2+r**2); x,y,z=q/rho,r/rho,p/rho
g=-(x/5)*(2-y); k=-u/(2*p)
F=[0,sp.I*p,u+sp.I*v,q+sp.I*r,s+sp.I*t]                       # F_0..F_4 on Z
XF=lambda m: sp.expand((F[m+1]-F[m-1])/2-sp.I*m*k*F[m])        # (4.2)
re=lambda e: sp.expand(e).as_real_imag()[0]; im=lambda e: sp.expand(e).as_real_imag()[1]
assert sp.simplify(re(XF(1)))==0                               # X f_tau = 0
Xp,Xq,Xr=im(XF(1)),re(XF(3)),im(XF(3))
M1=1/p+(1+3*r/p)*sp.diff(g,q)-3*q/p*sp.diff(g,r); M2=sp.diff(g,p)-sp.diff(g,r); M3=sp.diff(g,q); M4=sp.diff(g,r)
lhs=2*(k+sp.diff(g,p)*Xp+sp.diff(g,q)*Xq+sp.diff(g,r)*Xr)
print("(4.3) :",sp.simplify(sp.expand(lhs-(-u*M1+v*M2+s*M3+t*M4))))
def N(x2,y,z):                                                 # 25 S^2, x2=x^2
    W=2*(1-y); K=2-y-x2*W; U=1+y*W; L=5-6*y+3*y**2-3*x2
    return (L-z*K)**2+z**2*(K**2+x2*U**2+x2*(U-z*W)**2)
print("(4.7) :",sp.simplify(sp.expand(p**2*(M1**2+M2**2+M3**2+M4**2)-N(x**2,y,z)/25)))
a,Y,Z,C,h=sp.symbols('a Y Z C h')                              # chord x=C sin h, z=C cos h, C^2=1-Y^2
P=sp.Poly(sp.expand(N(a**2,Y,Z)),a,Z)
chord=sum(c*C**(i+j+1)*sp.integrate(sp.sin(h)**i*sp.cos(h)**(j+1),(h,-sp.pi/2,sp.pi/2)) for (i,j),c in P.terms())
E=sum(R(c,105)*Y**n for n,c in enumerate((4416,-10624,13344,-10240,3528,832,-352,-128,64)))
O=sum(R(c,4)*Y**n for n,c in enumerate((28,-45,6,20,-4,13,-34,14,4,-2)))
odd=sum(c*C**n for (n,),c in sp.Poly(sp.expand(chord),C).terms() if n%2); even=sp.expand(chord-odd)
sub=lambda e: sp.expand(sp.expand(e).subs(C,sp.sqrt(1-Y**2)))
print("(4.8) :",sp.simplify(sub(sp.expand(odd/C))-E),sp.simplify(sub(even)+sp.pi*O))
```

Output:

```
(4.3) : 0
(4.7) : 0
(4.8) : 0 0
```

**P2: the table in 4.6.**

```python
from flint import arb, fmpq as q, ctx                 # python-flint 0.9.0, ball arithmetic
ctx.prec = 200; pi = arb.pi()
E = [q(c,105) for c in (4416,-10624,13344,-10240,3528,832,-352,-128,64)]
O = [q(c,4) for c in (28,-45,6,20,-4,13,-34,14,4,-2)]
def A(y):   # A_n' = y^n sqrt(1-y^2); A_0=(y c+asin y)/2, A_1=-c^3/3, A_n=(-y^(n-1) c^3+(n-1)A_(n-2))/(n+2), c=sqrt(1-y^2)
    y = arb(y); c = (1-y*y).sqrt() if abs(y) != 1 else arb(0)
    a = [(y*c+y.asin())/2, -c**3/3]
    for n in range(2,9): a.append((-y**(n-1)*c**3+(n-1)*a[n-2])/(n+2))
    return a
def bound(edges, show):
    tot = arb(0)
    for l,h in zip(edges, edges[1:]):
        a, b = A(l), A(h); w = 2*(b[0]-a[0])
        T = sum((arb(E[n])*(b[n]-a[n]) for n in range(9)), arb(0)) \
            - pi*sum((arb(O[n]/(n+1))*(arb(h)**(n+1)-arb(l)**(n+1)) for n in range(10)), arb(0))
        s = (w*T).sqrt(); tot += s
        if show: print(f"[{l},{h}]  w={w.str(9,radius=False)}  T={T.str(9,radius=False)}  sqrt(wT)={s.str(9,radius=False)}")
    J = tot/(5*pi); v = J/(arb(2).sqrt()*pi)
    print("sum =",tot.str(10)," J <=",J.str(10)," 4 pi c(0) <=",v.str(10)," certified < 0.1924:",bool(v < arb("0.1924")))
bound([q(-1),q(-3,4),q(-1,2),q(-1,4),q(0),q(3,10),q(1)], True)
print("the same with 200 strips of width 1/100:"); bound([q(i,100) for i in range(-100,101)], False)
```

Output:

```
[-1,-3/4]  w=0.226655877  T=28.0172311  sqrt(wT)=2.51997422
[-3/4,-1/2]  w=0.387528972  T=25.8912517  sqrt(wT)=3.16758744
[-1/2,-1/4]  w=0.461869763  T=15.4363841  sqrt(wT)=2.67013091
[-1/4,0]  w=0.494741714  T=7.65416417  sqrt(wT)=1.94597901
[0,3/10]  w=0.590874414  T=3.83356289  sqrt(wT)=1.50504293
[3/10,1]  w=0.979921912  T=2.43955798  sqrt(wT)=1.54614887
sum = [13.35486338 +/- 4.48e-9]  J <= [0.8501970082 +/- 1.25e-11]  4 pi c(0) <= [0.1913615596 +/- 1.05e-11]  certified < 0.1924: True
the same with 200 strips of width 1/100:
sum = [13.27688160 +/- 3.22e-9]  J <= [0.8452325340 +/- 1.05e-11]  4 pi c(0) <= [0.1902441603 +/- 2.44e-11]  certified < 0.1924: True
```

**P3: integer interval arithmetic for (4.7).**

```python
import sys
from math import isqrt
Q = 1 << 40                      # the pair of integers (a,b) means the real interval [a/Q, b/Q]
add = lambda X,Y: (X[0]+Y[0], X[1]+Y[1])
sub = lambda X,Y: (X[0]-Y[1], X[1]-Y[0])
times = lambda n,X: (n*X[0], n*X[1])                     # n > 0
con = lambda n: (n*Q, n*Q)
def mul(X,Y):
    P = (X[0]*Y[0], X[0]*Y[1], X[1]*Y[0], X[1]*Y[1]); return (min(P)//Q, -((-max(P))//Q))
def sqr(X):
    a,b = X; lo = 0 if a <= 0 <= b else min(a*a,b*b); return (lo//Q, -((-max(a*a,b*b))//Q))
def run(N):                      # squares [i,i+1]x[j,j+1]/N, 0<=i<N, -N<=j<N, N a power of 2
    h = Q//N; total = cells = 0
    for j in range(-N,N):
        y = (j*h,(j+1)*h); m, M = min(abs(j),abs(j+1)), max(abs(j),abs(j+1))
        W = times(2,sub(con(1),y)); U = add(con(1),mul(y,W)); K0 = sub(con(2),y)
        L0 = add(sub(con(5),times(6,y)),times(3,sqr(y)))
        for i in range(N):
            hi = N*N-i*i-m*m; lo = max(0,N*N-(i+1)**2-M*M)      # N^2 z^2 lies in [lo,hi]
            if hi <= 0: break                                   # square does not meet the open disc
            z = (isqrt(lo*h*h), isqrt(hi*h*h)+1); z2 = (lo*h*h//Q, -((-hi*h*h)//Q))
            x2 = sqr((i*h,(i+1)*h)); K = sub(K0,mul(x2,W)); L = sub(L0,times(3,x2))
            B = add(sqr(K),mul(x2,add(sqr(U),sqr(sub(U,mul(z,W))))))
            s = add(sqr(sub(L,mul(z,K))),mul(z2,B))             # encloses 25 S^2
            total += isqrt(s[1]*Q)+1; cells += 1                # >= Q*sup 5S
    return 2*total*10**9, 5*N*N*Q*3141592653, cells             # J <= num/den, uses pi > 3.141592653
for N in map(int,sys.argv[1:]):
    n,d,cells = run(N); n2,d2 = n*10**16, d*14142135*3141592653 # uses sqrt 2 > 1.4142135
    print(f"N={N}: {cells} squares, J <= {-((-n*10**8)//d)/10**8}, 4 pi c(0) <= {-((-n2*10**8)//d2)/10**8}, < 0.1924: {n2*10**4 < 1924*d2}", flush=True)
```

Output (arguments 256 512 1024 2048):

```
N=256: 103440 squares, J <= 0.85140002, 4 pi c(0) <= 0.19163234, < 0.1924: True
N=512: 412758 squares, J <= 0.84582693, 4 pi c(0) <= 0.19037796, < 0.1924: True
N=1024: 1649094 squares, J <= 0.84308564, 4 pi c(0) <= 0.18976095, < 0.1924: True
N=2048: 6592458 squares, J <= 0.84170995, 4 pi c(0) <= 0.18945131, < 0.1924: True
```

**P4: ball arithmetic for (4.6), other coordinates.**

```python
import sys                                     # x=sin(a)cos(b), y=sin(a)sin(b), z=cos(a); 0<a<pi/2, |b|<pi/2, doubled
from flint import arb, ctx
ctx.prec = 53; pi = arb.pi(); unit = arb(0,1)
def run(c, n1, n2):                            # Gamma = x*(c0+c1 y+c2 y^2+...)
    tot = arb(0); ang = [pi*(arb(2*j+1)/(2*n2)-arb(1)/2)+unit*(pi/(2*n2)).upper() for j in range(n2)]
    ang = [(b.cos(),b.sin()) for b in ang]
    for i in range(n1):
        a = pi*arb(2*i+1)/(4*n1)+unit*(pi/(4*n1)).upper(); sa, z = a.sin(), a.cos(); row = arb(0)
        weight = ((pi*arb(i+1)/(2*n1)).sin()**2-(pi*arb(i)/(2*n1)).sin()**2)/n2
        for cb,sb in ang:
            x, y = sa*cb, sa*sb; q = c[-1]; dq = arb(0)
            for e in c[-2::-1]: dq = dq*y+q; q = q*y+e
            Gx, Gy = q, x*dq; H = x*Gx+y*Gy; A, B, C = Gx-x*H, Gy-y*H, -z*H      # rho*(g_q,g_r,g_p)
            S2 = (1+z*A+3*(y*Gx-x*Gy))**2+z**2*((C-B)**2+A**2+B**2)              # (4.6)
            row += arb(S2.upper()).sqrt().upper()
        tot += weight*row
    return tot/(arb(2).sqrt()*pi)
for c,n in (((-2,1,5),800), ((-4,3,-2,9),1000), ((-43,32,-34,21,100),1000)):
    v = run([arb(e)/c[-1] for e in c[:-1]], n, 2*n)
    print(f"Gamma=x*{c[:-1]}/{c[-1]}, grid {n}x{2*n}: 4 pi c(0) <= {v.upper().str(7,radius=False)}", flush=True)
```

Output:

```
Gamma=x*(-2, 1)/5, grid 800x1600: 4 pi c(0) <= 0.1896389
Gamma=x*(-4, 3, -2)/9, grid 1000x2000: 4 pi c(0) <= 0.1866624
Gamma=x*(-43, 32, -34, 21)/100, grid 1000x2000: 4 pi c(0) <= 0.1857345
```

## 6. Rereading as a hostile referee

- **Is the Rice formula used at a fixed level with an unbounded integrand?** Yes. That is why Lemma 1 is proved here from the coarea formula and Fatou's lemma. Only the upper bound is needed: for finiteness in (1) and for (4.4).
- **Is ergodicity used?** No. \(\bar k\) may be random, and only \(|\bar k|\) on each component matters.
- **Could an unbounded component turn at a linear rate?** No, by Lemma 4. It gives a small mean turning only along the times \(T_R\), which is enough because the full limit exists a.e. by Birkhoff–Khinchin.
- **Is \(g\) single valued and smooth on a loop?** Yes. \(e^{i\psi}=-i\,\partial f/|\partial f|\) is single valued, and \(p>0\) on \(Z\).
- **On other levels \(\{f=\lambda\}\) formula (4.3) is not \(k+Xg\).** This does not matter. Lemma 1 only needs a continuous function on \(O\) that equals \(|k+Xg|\) on \(Z=\{f=0\}\).
- **\(z=\sqrt{1-x^2-y^2}\) is not smooth at the boundary of the disc.** Neither the Cauchy–Schwarz bound nor the interval bound needs smoothness.
- **The hypothesis in (2)** is not needed: nondegeneracy of \(\nabla f(0)\), which is part of the setting, is enough.

**Floating point checks (a guide only, not part of the proof).** I simulated random plane waves directly.
- Along traced nodal loops, finite differences of \(g\) agreed with (4.2)–(4.3), and the total turning was \(\pm2\pi\) to about three digits or better.
- The mean of \(|k+Xg|\) over nodal lines was \(0.2677\pm0.0018\). The theory gives \(J/\pi=0.2675\).
- A Monte Carlo run with the independent Gaussian variables of 4.3 gave \(2\langle|k+Xg|\rangle=0.18914\pm0.00006\). Numerical quadrature of (4.5) gives 0.18914.
