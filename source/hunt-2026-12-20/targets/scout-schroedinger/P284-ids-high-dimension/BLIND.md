<!-- Blind reconstruction for P284, first result. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-715337b6-b3eb-579b-89a7-5908e804cee1) that saw only
the statement, not our proof; final message of 09:59 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

## 0. The statement, copied word for word

Copied on Tue Dec 22 09:25:53 AM UTC 2026 (`date -u`), before any work on it.

> Notation. d >= 2. V_0 is a real bounded measurable function on R^d, |V_0| <= K_0. V_omega is one of the following.
> Model A (alloy type): V_omega = V_0 + sum_{j in Z^d} omega_j u_j, where 0 <= u_j <= u_+ (measurable), u_j = 0 outside the ball B(j,R_0), and u_j >= u_- > 0 on some ball B(y_j,delta_0) with |y_j - j| <= R_0 (u_+, u_-, R_0, delta_0 do not depend on j). The omega_j are independent real random variables with the same law mu; mu has bounded support and is not a point mass. Nothing else is assumed about mu (for example omega_j may take only the values 0 and 1).
> Model B (repulsive Poisson): V_omega = V_0 + sum_{z in X} u(. - z), X a Poisson process on R^d with intensity rho > 0, 0 <= u <= u_+, u = 0 outside B(0,R_0), u >= u_- > 0 on B(0,delta_0).
> Let Lambda_M = [0,M)^d with M a positive integer, and let H^M_omega = -Delta + V_omega on L^2(Lambda_M) with periodic boundary conditions (V_omega is restricted to Lambda_M and continued periodically).
>
> Theorem 1. For every E_0 >= 1 there are C, b and eps_0 > 0, depending only on d, E_0 and the data of the model, such that for all E <= E_0, 0 < eps <= eps_0 and M >= C log(1/eps)
>     E[ number of eigenvalues of H^M_omega in [E-eps, E], counted with multiplicity ]  <=  C M^d (log 1/eps)^{-d/4} (loglog 1/eps)^b.
>
> Corollary 2. Suppose in addition that V_0 is Z^d-periodic and, in Model A, u_j = u(. - j). Let N(E) = E tr( chi 1_{(-infinity,E]}(H_omega) chi ), where H_omega = -Delta + V_omega on L^2(R^d) and chi is the indicator function of [0,1)^d (the integrated density of states). Then N is a continuous function on R, in every dimension d >= 2, and N(E) - N(E-eps) <= C (log 1/eps)^{-d/4} (loglog 1/eps)^b for E <= E_0 and eps <= eps_0.
>
> (For laws mu without atoms, and for d <= 3, continuity is known. The point is d >= 4 and laws with atoms.)

## 1. Answer

**Theorem 1 is true and Corollary 2 is true.** Complete proofs follow. More precisely:

* Theorem 1 holds with \(b=3d/4\) in Model A and \(b=5d/4\) in Model B, and for \(\varepsilon\le\varepsilon_0\) the condition \(M\ge2\log(1/\varepsilon)\) is enough.
* Corollary 2 holds in every dimension \(d\ge2\), at all energies, for every law \(\mu\) of bounded support that is not a point mass (Bernoulli included), and for the Poisson model.

The only deep input is the quantitative unique continuation theorem of Bourgain and Klein (quoted in Section 2).

**Plan.** Put \(T:=\log(1/\varepsilon)\).

1. *Proposition A.* Raising the potential by any \(W\ge0\) supported in a box of side \(\le3T\) pushes at most \(CT^d\) eigenvalues through \(E\), if energies are resolved only up to \(\varepsilon\). (Heat semigroup at time \(T\).)
2. *Proposition C.* If a function in the spectral window \([E-\varepsilon,E]\) has some mass in a cube \(Q\) of side \(R\approx T^{3/4}\) (up to powers of \(\log T\)), then each of the \(\sim R^d\) bumps in \(Q\) acts on it with strength \(\gg\varepsilon\). (Unique continuation.)
3. *Proposition B* (deterministic, the key point). A level on which \(W\) acts strongly need not leave the window, because of nearly degenerate levels just above \(E\) (example in Section 4). Averaging over all scales between \(\varepsilon\) and \(\varepsilon^{1/2}\) cures this: a smoothed counting function at \(E\) drops by at least \(D/30\), where \(D\) is the number of levels in the window on which \(W\) acts with strength \(\ge w\), as soon as \(T\ge C\log(\|W\|/w)\).
4. *Covariance.* For a block of side \(\sim T\), the sum over its sites of the mean discrete derivatives of a function with oscillation \(\le CT^d\) is at most \(CT^d\cdot T^{d/2}\) (Cauchy–Schwarz against a sum of independent centred variables). By 2 and 3 it is at least \(cR^d\) times the expected number of window levels in the block. So the expected number per unit volume is at most \(CT^{d/2}R^{-d}=CT^{-d/4}(\log T)^b\).

All eigenvalues are treated together, with multiplicity. No restriction on \(d\) or on the energy appears.

## 2. Conventions and quoted results

\(0<\varepsilon<1\), \(T=\log(1/\varepsilon)\). \(\mathbf P,\mathbf E\): probability, expectation. \(\mathbb T=\mathbb R^d/M\mathbb Z^d\), \(M\ge1\) an integer, is identified with \(\Lambda_M\). For a real bounded measurable \(V\) on \(\mathbb T\), \(H=-\Delta+V\) on \(L^2(\mathbb T)\) with domain \(H^2(\mathbb T)\); this is \(-\Delta+V\) on \(\Lambda_M\) with periodic boundary conditions, and it has compact resolvent. \(N(H,\lambda)\) is the number of eigenvalues \(\le\lambda\). For a self-adjoint operator \(A\), \(\#\{A\ge w\}\) is the number of eigenvalues \(\ge w\), similarly \(\#\{A<-1\}\) etc. Eigenvalues are always counted with multiplicity. \(\lambda_m(A)\) is the \(m\)-th eigenvalue from below. \(\chi_G\) is the indicator function of \(G\). \(s_1\ge s_2\ge\dots\) are singular values; I use \(s_{m+n-1}(X+Y)\le s_m(X)+s_n(Y)\), \(s_n(X+Y)\le\|X\|+s_n(Y)\), \(s_n(XY)\le\|X\|s_n(Y)\) and \(s_n(XY)\le s_n(X)\|Y\|\). \(C,c>0\) depend only on \(d\), \(E_0\) and the data of the model; they may change from line to line.

A *box* in \(\mathbb T\) is a product of \(d\) arcs of the circle \(\mathbb R/M\mathbb Z\) (an arc may be the whole circle). \(\operatorname{dist}_\infty\) is the sup-norm distance on \(\mathbb T\). For a box \(B\) with side lengths \(\ell_i\) and \(r>0\), \(B_r:=\{x:\operatorname{dist}_\infty(x,B)<r\}\) is an open box and \(|B_r|\le\prod_i(\ell_i+2r)\). For an open box \(U\), \(H_U\) is the Dirichlet realization of \(-\Delta+V\) on \(L^2(U)\) (\(H_{\mathbb T}=H\)); \(e^{-tH_U}\) is extended by \(0\) to \(L^2(\mathbb T)\).

**(Q1) Unique continuation.** J. Bourgain, A. Klein, Invent. Math. 194 (2013), Theorem 3.4 (text of arXiv:1112.1716; notation there: \(\varphi_A=\varphi\chi_A\), \(\varphi_{x,\delta}=\varphi_{B(x,\delta)}\)):

> Let \(\Omega\) be an open subset of \(\mathbb R^d\) and consider a real measurable function \(V\) on \(\Omega\) with \(\|V\|_\infty\le K<\infty\). Let \(\psi\in H^2(\Omega)\) be real valued and let \(\zeta\in L^2(\Omega)\) be defined by \(-\Delta\psi+V\psi=\zeta\) a.e. on \(\Omega\). Let \(\Theta\subset\Omega\) be a bounded measurable set where \(\|\psi_\Theta\|_2>0\). Set \(Q(x,\Theta):=\sup_{y\in\Theta}|y-x|\) for \(x\in\Omega\). Consider \(x_0\in\Omega\setminus\overline\Theta\) such that \(Q=Q(x_0,\Theta)\ge1\) and \(B(x_0,6Q+2)\subset\Omega\). Then, given \(0<\delta\le\min\{\operatorname{dist}(x_0,\Theta),\tfrac1{24}\}\), we have
> \[\Big(\frac\delta Q\Big)^{m(1+K^{2/3})\left(Q^{4/3}+\log\frac{\|\psi_\Omega\|_2}{\|\psi_\Theta\|_2}\right)}\|\psi_\Theta\|_2^2\le\|\psi_{x_0,\delta}\|_2^2+\delta^2\|\zeta_\Omega\|_2^2,\]
> where \(m>0\) is a constant depending only on \(d\).

**(Q2) Feynman–Kac formula.** Let \(\xi\) be Brownian motion on \(\mathbb T\) with generator \(\Delta\) (the projection of a process on \(\mathbb R^d\), the *lifted path*, whose coordinates are independent Brownian motions with variance \(2t\) at time \(t\)). For bounded \(V\), an open box \(U\), \(t>0\), \(f\in L^2(\mathbb T)\) and a.e. \(x\)
\[(e^{-tH_U}f)(x)=\mathbf E_x\Big[e^{-\int_0^tV(\xi_s)ds}\,1\{\xi_s\in U\ \forall s\le t\}\,f(\xi_t)\Big]\]
(for \(V=0\) this is the Dirichlet heat semigroup of a box, for \(V\ne0\) use Trotter's product formula; see Simon, *Functional Integration and Quantum Physics*, or Sznitman, *Brownian Motion, Obstacles and Random Media*, Ch. 1). If \(V\ge-K\), then \(0\le e^{-tH_U}f\le e^{Kt}e^{t\Delta}f\) for \(f\ge0\), so \(e^{-tH_U}\) has an integral kernel with values in \([0,e^{Kt}h_t(x,y)]\), \(h_t(x,y)=\sum_{k\in\mathbb Z^d}(4\pi t)^{-d/2}e^{-|x-y+Mk|^2/4t}\). By the reflection principle, for every coordinate of the lifted path
\[\mathbf P\big(\sup_{s\le t}|\xi^{(i)}_s-\xi^{(i)}_0|\ge a\big)\le2e^{-a^2/4t}.\tag{2.1}\]

**(Q3) Slivnyak–Mecke formula.** For a Poisson process \(X\) of intensity \(\rho\) and measurable \(f\ge0\): \(\mathbf E\sum_{z\in X}f(z,X)=\rho\int_{\mathbb R^d}\mathbf E f(z,X\cup\{z\})\,dz\).

**(Q4) Fatou's theorem.** A bounded harmonic function in the upper half-plane has boundary values a.e. on \(\mathbb R\) and is their Poisson integral.

Besides this only the min–max principle, Weyl's inequality for finite rank perturbations and the Kato–Rellich theorem on analytic families are used.

## 3. How many eigenvalues can be moved by a change in a box of side \(T\)?

**Lemma 1.** Let \(V\ge-K\), \(K\ge0\).

(a) For measurable \(G\subset\mathbb T\) and \(\lambda\le E_0+1\): \(\operatorname{tr}(\chi_G1_{(-\infty,\lambda]}(H)\chi_G)\le C_1|G|\) with \(C_1=e^{K+E_0+1}4^d(4\pi)^{-d/2}\). In particular \(N(H,\lambda)\le C_1M^d\).

(b) There are \(a_d,c_d>0\), depending only on \(d\), with \(\lambda_m(H_U)\ge c_d(m/|U|)^{2/d}-K\) for every open box \(U\subset\mathbb T\) and every integer \(m\ge a_d|U|\).

*Proof.* For \(0<t\le1\le M\): \(h_t(x,x)=(4\pi t)^{-d/2}\big(\sum_{k\in\mathbb Z}e^{-M^2k^2/4t}\big)^d\le4^d(4\pi t)^{-d/2}\), because \(\sum_{k\in\mathbb Z}e^{-k^2/4}<4\). The kernel bound in (Q2) gives
\[\operatorname{tr}(\chi_Ge^{-tH_U}\chi_G)=\|e^{-tH_U/2}\chi_G\|_{HS}^2\le e^{Kt}\int_G\int_{\mathbb T}h_{t/2}(x,y)^2dy\,dx=e^{Kt}\int_Gh_t(x,x)dx\le e^{Kt}4^d(4\pi t)^{-d/2}|G|.\tag{3.1}\]
(a) follows from \(1_{(-\infty,\lambda]}(x)\le e^{\lambda-x}\) and (3.1) with \(t=1\), \(U=\mathbb T\). (b) By min–max \(\lambda_m(H_U)\ge\lambda_m(-\Delta_U)-K\), so let \(V=0\), \(K=0\). By (3.1) with \(G=U\), \(me^{-t\lambda_m}\le4^d(4\pi t)^{-d/2}|U|\) for \(0<t\le1\). Let \(a_d:=2e4^d(4\pi)^{-d/2}\). If \(\lambda_m\le1\), then \(t=1\) gives \(m\le\frac12a_d|U|\), a contradiction. So \(\lambda_m>1\), and \(t=1/\lambda_m\) gives \(m\le e4^d(\lambda_m/4\pi)^{d/2}|U|\), which is the claim with \(c_d=4\pi(e4^d)^{-2/d}\). ∎

**Lemma 2 (locality).** Let \(V\ge-K\), \(K\ge0\), \(W\ge0\) bounded, \(W=0\) a.e. outside a box \(B\), \(H'=H+W\). Let \(r,t>0\), \(U=B_r\). Then

(a) \(\big\|(e^{-tH}-e^{-tH'})-(e^{-tH_U}-e^{-tH'_U})\big\|\le2d\,e^{Kt-r^2/16t}\);

(b) \(\big\|\chi_B(e^{-tH}-e^{-tH_U})\big\|\le(2d)^{1/2}e^{Kt-r^2/8t}\).

*Proof.* (a) Let \(O\) be the operator on the left. By (Q2), for \(f\ge0\)
\[(Of)(x)=\mathbf E_x\Big[e^{-\int_0^tV(\xi_s)ds}\Big(1-e^{-\int_0^tW(\xi_s)ds}\Big)1\{\exists s\le t:\xi_s\notin U\}f(\xi_t)\Big]\ge0.\]
Almost surely the integrand vanishes unless the path visits \(B\) and also leaves \(U\). Then two points of the path have \(\operatorname{dist}_\infty\ge r\), so some coordinate of the lifted path gets at least \(r/2\) away from its starting value; by (2.1) the probability of this is \(\le2d\,e^{-r^2/16t}\). So \(\|O\|_{L^\infty\to L^\infty}\le2d\,e^{Kt-r^2/16t}\). \(O\) is symmetric; the same bound holds on \(L^1\) by duality and on \(L^2\) by interpolation. (b) For \(f\ge0\): \(0\le\chi_B(e^{-tH}-e^{-tH_U})f(x)\le\chi_B(x)e^{Kt}\mathbf E_x[1\{\exists s\le t:\xi_s\notin U\}f(\xi_t)]\). A path which starts in \(B\) and leaves \(U\) has a coordinate that gets \(\ge r\) away from its starting value, so the \(L^\infty\)-norm is \(\le2d\,e^{Kt-r^2/4t}\). The \(L^1\)-norm equals the \(L^\infty\)-norm of the adjoint \((e^{-tH}-e^{-tH_U})\chi_B\), which is \(\le e^{Kt}\). Interpolation gives the geometric mean. ∎

**Lemma 3.** Let \(V\ge-K\), \(K\ge0\).

(a) Let \(T\ge1\), let \(B\) be a box with side lengths \(\le3T\), and let \(W,H'\) be as in Lemma 2. There are \(A_0,c_1>0\) depending only on \(d\) such that
\[s_n(e^{-TH}-e^{-TH'})\le(2d+2)e^{KT-c_1n^{1/d}}\qquad\text{for all }n\ge(A_0T)^d.\]

(b) Let \(R\ge1\), let \(Q\) be a box with side lengths \(\le2R\), \(E\le E_0\), \(P=1_{[E-\varepsilon,E]}(H)\), \(\eta_0:=e^{-R^{4/3}}\). Then
\[\operatorname{tr}(\chi_QP)\le\#\{P\chi_QP\ge\eta_0\}+\tau_R,\qquad\tau_R:=CR^{2d}e^{-cR^{4/3}}\quad(C,c\text{ depend on }d,K,E_0).\]

*Proof.* (a) Let \(A_0\ge9\), \(n\ge(A_0T)^d\), \(r:=T^{1/2}n^{1/(2d)}\), \(U:=B_r\). Since \(n^{1/(2d)}\ge3T^{1/2}\) we have \(3T\le r\), the side lengths of \(U\) are \(\le3r\), and \(|U|\le3^dT^{d/2}n^{1/2}\). Let \(m:=\lceil n/2\rceil\). Then \(m/|U|\ge\frac123^{-d}(n/T^d)^{1/2}\ge\frac123^{-d}A_0^{d/2}\ge a_d\) if \(A_0=A_0(d)\) is large. Lemma 1(b), for \(H_U\) and for \(H'_U\), gives \(T\lambda_m\ge c_d2^{-2/d}3^{-2}n^{1/d}-KT\). As \(2m-1\le n\),
\[s_n(e^{-TH_U}-e^{-TH'_U})\le s_m(e^{-TH_U})+s_m(e^{-TH'_U})\le2e^{KT-c_dn^{1/d}/(9\cdot2^{2/d})}.\]
By Lemma 2(a) with \(t=T\) (\(r^2/16T=n^{1/d}/16\)), the rest of \(e^{-TH}-e^{-TH'}\) has norm \(\le2d\,e^{KT-n^{1/d}/16}\). So (a) holds with \(c_1=\min(\frac1{16},c_d/(9\cdot2^{2/d}))\).

(b) Let \(\kappa_1\ge\kappa_2\ge\dots\) be the eigenvalues of \(P\chi_QP\); \(\kappa_n=s_n(\chi_QP)^2\le1\), \(\sum\kappa_n=\operatorname{tr}(\chi_QP)\). Since \(\chi_QP=\chi_Qe^{-H}\cdot e^HP\) and \(\|e^HP\|\le e^{E_0}\), \(s_n(\chi_QP)\le e^{E_0}s_n(\chi_Qe^{-H})\). For \(n\ge n_1:=\lceil(2R)^{2d}\rceil+\lceil9^da_d^2\rceil\) let \(r:=n^{1/(2d)}\ge2R\) and \(U:=Q_r\): side lengths \(\le3r\), \(|U|\le3^dn^{1/2}\), \(n/|U|\ge3^{-d}n^{1/2}\ge a_d\), hence \(\lambda_n(H_U)\ge c_dn^{1/d}/9-K\) and, by Lemma 2(b) with \(t=1\),
\[s_n(\chi_Qe^{-H})\le\|\chi_Q(e^{-H}-e^{-H_U})\|+s_n(e^{-H_U})\le(2d)^{1/2}e^{K-n^{1/d}/8}+e^{K-c_dn^{1/d}/9}.\]
So \(\kappa_n\le Ce^{-2c_2n^{1/d}}\) for \(n\ge n_1\), \(c_2=\min(\frac18,\frac{c_d}9)\), and
\[\sum_{n:\kappa_n<\eta_0}\kappa_n\le n_1\eta_0+C\sum_{n>n_1}e^{-2c_2n^{1/d}}\le n_1\eta_0+Ce^{-c_2n_1^{1/d}}\sum_{n\ge1}e^{-c_2n^{1/d}}\le CR^{2d}e^{-R^{4/3}}+Ce^{-4c_2R^2}\le\tau_R.\]
The \(\kappa_n\ge\eta_0\) contribute at most their number. ∎

**Lemma 4.** Let \(A_1,A_2\ge0\) be self-adjoint trace class operators, \(n(A,\mu):=\#\{A\ge\mu\}\), \(n_0\in\mathbb N\). Then
\[\int_0^\infty\big(|n(A_1,\mu)-n(A_2,\mu)|-n_0\big)_+d\mu\le\sum_{n>n_0}s_n(A_1-A_2).\]

*Proof.* Let \(S=A_1-A_2\), let \(Z\) be the part of \(S\) on the span of eigenvectors for its \(n_0\) largest \(|\text{eigenvalues}|\), and \(A_3=A_2+Z\). As \(\operatorname{rank}Z\le n_0\), \(|n(A_2,\mu)-n(A_3,\mu)|\le n_0\), so the integrand is \(\le|n(A_1,\mu)-n(A_3,\mu)|\). Let \(\Delta=A_1-A_3=S-Z\), \(\|\Delta\|_1=\sum_{n>n_0}s_n(S)\), and \(A_4:=A_3+\Delta_+=A_1+\Delta_-\). Then \(A_4\ge A_1\), \(A_4\ge A_3\), so \(|n(A_1,\mu)-n(A_3,\mu)|\le[n(A_4,\mu)-n(A_1,\mu)]+[n(A_4,\mu)-n(A_3,\mu)]\). Now \(\int_0^\infty n(X,\mu)d\mu=\operatorname{tr}X_+\), and \(\operatorname{tr}(X+Y)_+\le\operatorname{tr}X_++\operatorname{tr}Y\) for \(Y\ge0\) (because \(X+Y\le X_++Y\), and \(X_1\le X_2\), \(X_2\ge0\) imply \(\operatorname{tr}(X_1)_+=\operatorname{tr}(1_{X_1>0}X_1)\le\operatorname{tr}(1_{X_1>0}X_2)\le\operatorname{tr}X_2\)). So the integral is \(\le\operatorname{tr}\Delta_-+\operatorname{tr}\Delta_+=\|\Delta\|_1\). ∎

**Proposition A.** Let \(T\ge1\), \(E\le E_0\), \(V\ge-K\), \(K\ge0\), let \(W\ge0\) be bounded with \(W=0\) a.e. outside a box \(B\) with side lengths \(\le3T\), \(H'=H+W\). Let \(p:[E-1,E+1]\to[0,e^T]\) be measurable with \(\int p\le1\). Then
\[0\le\int_{E-1}^{E+1}\big(N(H,\lambda)-N(H',\lambda)\big)p(\lambda)d\lambda\le C_2T^d,\]
where \(C_2\) depends only on \(d,E_0,K\) (not on \(M\), \(E\), \(\|W\|\), \(\sup V\)).

*Proof.* \(r(\lambda):=N(H,\lambda)-N(H',\lambda)\ge0\) by min–max, and \(r(\lambda)=n(e^{-TH},\mu)-n(e^{-TH'},\mu)\) with \(\mu=e^{-T\lambda}\). Both semigroup operators are trace class by (3.1) and \(\operatorname{tr}e^{-TH}\le\|e^{-(T-1)H}\|\operatorname{tr}e^{-H}\). Let \(A:=\max(A_0,2(E_0+2+K)/c_1)\), \(n_0:=\lceil(AT)^d\rceil\). On the range of integration \(d\lambda=d\mu/(T\mu)\le e^{T(E_0+1)}d\mu\). By Lemma 4 and Lemma 3(a)
\[\int_{E-1}^{E+1}rp\,d\lambda\le n_0+e^T\int_{E-1}^{E+1}(r-n_0)_+d\lambda\le n_0+e^{T(E_0+2)}\sum_{n>n_0}(2d+2)e^{KT-c_1n^{1/d}},\]
and \(\sum_{n>n_0}e^{-c_1n^{1/d}}\le e^{-c_1AT/2}\sum_{n\ge1}e^{-c_1n^{1/d}/2}\). By the choice of \(A\) the last term is \(\le C(d)\). ∎

## 4. The key inequality

*Why one energy scale is not enough.* Take \(E=0\), \(H=\operatorname{diag}(-\varepsilon,\varepsilon^2)\), \(W=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}\). The level \(-\varepsilon\) lies in the window \([-\varepsilon,0]\) and \(W\) acts on it with strength \(\frac12\). But the eigenvalues of \(H+W\) are \(\approx1\) and \(\approx-\varepsilon/2\). So \(N(H,0)=N(H+W,0)=1\) and the window is still occupied: the level just above \(E\) has absorbed the push. On scales \(\eta\gg\varepsilon\) the two levels are one group, and this group does lose a member. This is the reason for averaging over \(\eta\).

**Proposition B.** Let \(H\) be self-adjoint, bounded below, with compact resolvent, \(W\ge0\) bounded, \(H'=H+W\), \(E\in\mathbb R\), \(0<\varepsilon<1\), \(T=\log(1/\varepsilon)\), \(P=1_{[E-\varepsilon,E]}(H)\), \(w>0\), \(D:=\#\{PWP\ge w\}\). Let
\[p(\lambda)=p_{E,\varepsilon}(\lambda):=\frac2T\int_{-T}^{-T/2}\frac1\pi\,\frac{e^\rho}{(\lambda-E)^2+e^{2\rho}}\,d\rho\qquad\Big(0<p\le\tfrac1\pi e^T,\ \int_{\mathbb R}p=1\Big).\]
If \(T\ge8\log\frac{2\|W\|}w+2\log^+\frac2w+10\), then
\[\int_{E-1}^{E+1}\big(N(H,\lambda)-N(H',\lambda)\big)p(\lambda)\,d\lambda\ \ge\ \frac D{30}.\tag{4.1}\]

*Proof.* The integrand is \(\ge0\), so let \(D\ge1\); then \(w\le\|W\|\). The non-zero eigenvalues of \(PWP=(PW^{1/2})(PW^{1/2})^*\) and of \(W^{1/2}PW^{1/2}\) are the same. Let \(\mathcal D\) be the \(D\)-dimensional span of the eigenvectors of \(W^{1/2}PW^{1/2}\) with eigenvalues \(\ge w\), and \(\Pi\) the orthogonal projection onto \(\mathcal D\). As \(\mathcal D\subset\operatorname{Ran}W^{1/2}\perp\ker W^{1/2}\), \(W^{1/2}\) is injective on \(\mathcal D\). For bounded functions \(f\) on \(\sigma(H)\) let
\[\langle f\rangle:=\Pi W^{1/2}f(H)W^{1/2}\Pi\big|_{\mathcal D},\]
a \(D\times D\) matrix which is linear in \(f\) and positive for \(f\ge0\) (strictly positive if \(f>0\) everywhere on \(\sigma(H)\)). By construction \(\langle1_{[E-\varepsilon,E]}\rangle\ge w\) and \(\langle1\rangle\le\|W\|\). Let \(\Gamma(z):=\langle(\cdot-z)^{-1}\rangle\), \(z\notin\sigma(H)\).

*Step 1 (Birman–Schwinger).* For real \(\lambda\notin\sigma(H)\) let \(K_\lambda:=W^{1/2}(H-\lambda)^{-1}W^{1/2}\), compact and self-adjoint. Claim: for \(\lambda\notin\sigma(H)\cup\sigma(H')\)
\[N(H,\lambda)-N(H',\lambda)=\#\{K_\lambda<-1\}.\tag{4.2}\]
For \(t\in(0,1]\) the map \(\psi\mapsto W^{1/2}\psi\) is a bijection from \(\ker(H+tW-\lambda)\) onto \(\ker(1+tK_\lambda)\), with inverse \(\phi\mapsto-t(H-\lambda)^{-1}W^{1/2}\phi\). So there are only finitely many \(t\in(0,1]\) with \(\lambda\in\sigma(H+tW)\); away from them \(t\mapsto N(H+tW,\lambda)\) is constant. Let \(t_0\) be one of them and \(m=\dim\ker(H+t_0W-\lambda)\). By Kato–Rellich the \(m\) eigenvalues of \(H+tW\) near \(\lambda\), for \(t\) near \(t_0\), are analytic functions \(\mu_i(t)\) with \(\mu_i(t_0)=\lambda\) and \(\mu_i'(t_0)=(\psi_i,W\psi_i)\), \(0\ne\psi_i\in\ker(H+t_0W-\lambda)\). If \((\psi_i,W\psi_i)=0\), then \(W\psi_i=0\) and \(\lambda\in\sigma(H)\), which is excluded. So \(\mu_i'(t_0)>0\) and \(N(H+tW,\lambda)\) drops by exactly \(m\) at \(t_0\). Summing over \(t_0\in(0,1)\) (\(t_0=1\) is excluded by \(\lambda\notin\sigma(H')\)) gives (4.2), since the eigenvalues \(-1/t_0\) with \(t_0\in(0,1)\) are those below \(-1\).

\(\Gamma(\lambda)\) is the compression of \(K_\lambda\) to \(\mathcal D\). By min–max
\[r_{\mathcal D}(\lambda):=\#\{\Gamma(\lambda)<-1\}\le N(H,\lambda)-N(H',\lambda)\qquad\text{for }\lambda\notin\sigma(H)\cup\sigma(H').\tag{4.3}\]

*Step 2 (phase).* For \(\operatorname{Im}z>0\), \(\operatorname{Im}\Gamma(z)=\langle\operatorname{Im}z\,|\cdot-z|^{-2}\rangle>0\). So the eigenvalues \(\zeta_i(z)\) of \(1+\Gamma(z)\) lie in the open upper half-plane, and
\[\Phi(z):=\sum_{i=1}^D\arg\zeta_i(z)=\operatorname{Im}\operatorname{tr}\log(1+\Gamma(z)),\qquad\arg\in(0,\pi),\]
is harmonic in \(\operatorname{Im}z>0\) with \(0<\Phi<\pi D\). \(\Gamma\) is analytic in the connected set \(\mathbb C\setminus\sigma(H)\) and \(\det(1+\Gamma)\not\equiv0\) there. So for all real \(\lambda\) outside a countable set, \(\Gamma(\lambda)\) is defined, self-adjoint and has no eigenvalue \(-1\); as \(z\to\lambda\) from the upper half-plane, the \(\zeta_i(z)\) tend to the real non-zero eigenvalues of \(1+\Gamma(\lambda)\), and \(\Phi(z)\to\pi r_{\mathcal D}(\lambda)\). By (Q4)
\[\frac1\pi\Phi(E+i\eta)=\int_{\mathbb R}r_{\mathcal D}(\lambda)\,\frac1\pi\,\frac\eta{(\lambda-E)^2+\eta^2}\,d\lambda\qquad(\eta>0).\tag{4.4}\]

*Step 3 (one scale).* For \(s,\eta>0\) let
\[Y(s):=\Big\langle\frac{s^2}{(\cdot-E)^2+s^2}\Big\rangle,\qquad\widetilde Y(\eta):=\eta\int_\eta^\infty Y(s)\frac{ds}{s^2}.\]
\(Y\) is non-decreasing in \(s\), \(Y\le\|W\|\), and \(Y(s)\ge\frac12\langle1_{[E-\varepsilon,E]}\rangle\ge\frac w2\) for \(s\ge\varepsilon\). As \(\eta\int_\eta^\infty s^{-2}ds=1\),
\[\frac w2\le Y(\eta)\le\widetilde Y(\eta)\le\|W\|\qquad(\eta\ge\varepsilon).\tag{4.5}\]
Fix \(\eta\in[\varepsilon,e^{-T/2}]\). Then \(\operatorname{Im}\Gamma(E+i\eta)=Y(\eta)/\eta\) and \(\operatorname{Re}\Gamma(E+i\eta)=\big\langle\frac{\cdot-E}{(\cdot-E)^2+\eta^2}\big\rangle\). For all real \(x\)
\[\frac x{x^2+\eta^2}\le\frac4\pi\int_\eta^\infty\frac{ds}{x^2+s^2}.\tag{4.6}\]
(Clear for \(x\le0\). For \(x>0\) the integral is \(\frac1x\arctan\frac x\eta\), and with \(y=x/\eta\) (4.6) says \(\frac{y^2}{1+y^2}\le\frac4\pi\arctan y\); for \(y\ge1\) the right side is \(\ge1\), for \(0<y\le1\) it is \(\ge y\ge\frac{y^2}{1+y^2}\) by concavity of \(\arctan\).) Hence \(\operatorname{Re}\Gamma(E+i\eta)\le\frac4\pi\widetilde Y(\eta)/\eta\).

Write \(1+\Gamma(E+i\eta)=a+ib\) with \(a,b\) self-adjoint, \(b=Y(\eta)/\eta>0\), and let \(g_1\le\dots\le g_D\) be the eigenvalues of \(G:=b^{-1/2}ab^{-1/2}\). Then
\[\Phi(E+i\eta)=\sum_i\operatorname{arccot}g_i,\qquad\operatorname{arccot}:\mathbb R\to(0,\pi)\text{ decreasing}.\tag{4.7}\]
Indeed, for \(\tau\in[0,1]\) the matrix \(b^{-\tau/2}(a+ib)b^{-\tau/2}\) has imaginary part \(b^{1-\tau}>0\) and determinant \((\det b)^{-\tau}\det(a+ib)\). So the sum of the arguments (in \((0,\pi)\)) of its eigenvalues is continuous in \(\tau\) and constant modulo \(2\pi\), hence constant. For \(\tau=0\) it is \(\Phi\); for \(\tau=1\) the matrix is \(G+i\).

With \(Y,\widetilde Y\) taken at \(\eta\) and \(Z:=Y^{-1/2}\widetilde YY^{-1/2}\),
\[G\le b^{-1}+\frac4{\pi\eta}b^{-1/2}\widetilde Yb^{-1/2}=\eta Y^{-1}+\frac4\pi Z\le1+\frac4\pi Z,\]
because \(\eta Y^{-1}\le2\eta/w\le2e^{-T/2}/w\le1\) by \(T\ge2\log\frac2w\). Let \(\beta(\eta):=\#\{Z>2\}\). By min–max at least \(D-\beta(\eta)\) of the \(g_i\) are \(\le1+\frac8\pi\), so
\[\Phi(E+i\eta)\ge(D-\beta(\eta))\operatorname{arccot}(1+\tfrac8\pi).\tag{4.8}\]

*Step 4 (average over the scales).* Let \(\eta=e^\rho\). By definition \(\frac{d}{d\rho}\widetilde Y=\widetilde Y-Y\ge0\). An eigenvalue of \(Z\) is \(>2\) iff the corresponding eigenvalue of \(Z^{-1}=Y^{1/2}\widetilde Y^{-1}Y^{1/2}\), equivalently of \(\widetilde Y^{-1/2}Y\widetilde Y^{-1/2}\), is \(<\frac12\). So \(\beta\) is the number of eigenvalues \(>\frac12\) of the non-negative matrix \(1-\widetilde Y^{-1/2}Y\widetilde Y^{-1/2}\), and
\[\beta\le2\operatorname{tr}\big(1-\widetilde Y^{-1/2}Y\widetilde Y^{-1/2}\big)=2\operatorname{tr}\big(\widetilde Y^{-1}(\widetilde Y-Y)\big)=2\frac d{d\rho}\log\det\widetilde Y.\]
Integrate and use (4.5):
\[\int_{-T}^{-T/2}\beta(e^\rho)d\rho\le2D\Big(\log\|W\|-\log\frac w2\Big)\le\frac{DT}4.\tag{4.9}\]

*Step 5 (end).* By (4.8), (4.9): \(\frac2T\int_{-T}^{-T/2}\frac1\pi\Phi(E+ie^\rho)d\rho\ge\frac1\pi\operatorname{arccot}(1+\frac8\pi)\cdot\frac D2\ge0.0437D\). By (4.4) the left side is \(\int_{\mathbb R}r_{\mathcal D}p\,d\lambda\). As \(0\le r_{\mathcal D}\le D\) and \(\int_{|\lambda-E|>1}p\,d\lambda\le\frac2\pi e^{-T/2}\le\frac2\pi e^{-5}<0.0044\), we get \(\int_{E-1}^{E+1}r_{\mathcal D}p\,d\lambda\ge0.039D\ge D/30\). With (4.3) this is (4.1). ∎

## 5. Unique continuation in the form needed

**Proposition C.** There is \(C_3\ge1\), depending only on \(d\) and \(\delta_0\), with the following property. Let \(R\ge3\), \(M\ge27\sqrt dR\), \(Q\subset\Lambda_M\) a cube of side \(R'\in[R,2R)\), \(B(x_0,\delta_0)\subset Q\), \(v\ge0\) bounded on \(\mathbb T\) with \(v\ge u_->0\) a.e. on \(B(x_0,\delta_0)\). Let \(V\) be bounded, \(E\in\mathbb R\), and \(|V-E|\le K_*\) a.e. on \(\{x\in\mathbb T:\operatorname{dist}(x,Q)\le13\sqrt dR\}\). Let \(P=1_{[E-\varepsilon,E]}(H)\), \(\eta_0=e^{-R^{4/3}}\) and
\[L:=C_3(1+K_*^{2/3})R^{4/3}\log R,\qquad w_1:=\tfrac12u_-e^{-L}.\]
If \(L\le T\) and \(T\ge1\), then \(\#\{PvP\ge w_1\}\ge\#\{P\chi_QP\ge\eta_0\}\).

*Proof.* \(P\), \(\chi_Q\), \(v\) commute with complex conjugation, so all counting may be done in the real space \(L^2(\mathbb T;\mathbb R)\). Let \(\mathcal U\subset\operatorname{Ran}P\) be the real span of the real eigenvectors of \(P\chi_QP\) with eigenvalues \(\ge\eta_0\). Let \(\psi\in\mathcal U\), \(\|\psi\|=1\). Then \(\|\chi_Q\psi\|^2\ge\eta_0\). It is enough to show \((\psi,v\psi)\ge w_1\), by min–max.

Let \(\delta:=\min(\delta_0,\frac1{24})\) and \(\Theta:=Q\setminus B(x_0,\delta)\). If \(\|\chi_{B(x_0,\delta)}\psi\|^2\ge\eta_0/2\), then \((\psi,v\psi)\ge\frac12u_-e^{-R^{4/3}}\ge w_1\). Otherwise \(\|\psi_\Theta\|^2\ge\eta_0/2\), and I apply (Q1). Let \(q:=\sup_{y\in\Theta}|y-x_0|\). Since \(x_0\in Q\), \(1\le R'/2\le q\le\sqrt dR'\le2\sqrt dR\). Let \(\Omega:=B(x_0,6q+2)\subset\mathbb R^d\); its radius is \(\le13\sqrt dR<M/2\), so \(\Omega\) is mapped injectively into \(\mathbb T\). Lift \(\psi\) and \(V\) (periodic continuation). Then \(\psi\in H^2(\Omega)\) is real, \(-\Delta\psi+(V-E)\psi=\zeta\) on \(\Omega\) with \(\zeta=(H-E)\psi\), \(\|\zeta_\Omega\|\le\|(H-E)P\|\le\varepsilon\), \(\|\psi_\Omega\|\le1\), and \(|V-E|\le K_*\) on \(\Omega\). Moreover \(x_0\notin\overline\Theta\), \(\operatorname{dist}(x_0,\Theta)\ge\delta\), \(\delta\le\frac1{24}\), \(q\ge1\), \(\Theta\subset\Omega\). All hypotheses of (Q1) hold (potential \(V-E\), constant \(K_*\)), and \(\log(\|\psi_\Omega\|/\|\psi_\Theta\|)\le\frac12\log(2/\eta_0)\le R^{4/3}\). Hence
\[\|\chi_{B(x_0,\delta)}\psi\|^2\ge\exp\Big(-m(1+K_*^{2/3})\big((2\sqrt dR)^{4/3}+R^{4/3}\big)\log\frac{2\sqrt dR}\delta\Big)\frac{\eta_0}2-\delta^2\varepsilon^2\ge e^{-L}-\varepsilon^2,\]
if \(C_3(d,\delta_0)\) is large enough. Since \(L\le T\), \(\varepsilon^2=e^{-2T}\le\frac12e^{-L}\). So \((\psi,v\psi)\ge u_-\|\chi_{B(x_0,\delta)}\psi\|^2\ge w_1\). ∎

## 6. Proof of Theorem 1

### 6.0 Geometry and notation

\(T\ge T_0\) throughout; \(T_0\) is chosen last and depends only on \(d,E_0\) and the data. \(R=R(T)\) will be chosen with \(R\to\infty\) and \(R\le T^{3/4}\). Let \(M\ge2T\); then \(M\ge27\sqrt dR\) and \(2R\le T\).

*Small cubes.* Let \(m_1=\lfloor M/R\rfloor\), \(R'=M/m_1\in[R,2R)\). Divide \(\Lambda_M\) into \(m_1^d\) half-open cubes \(Q\) of side \(R'\).

*Blocks.* Let \(k_1=\lceil T/R'\rceil\). Then \(k_1\le T/R'+1\le2T/R'\le m_1\). Cut \(\{1,\dots,m_1\}\) into \(\lfloor m_1/k_1\rfloor\) consecutive intervals of lengths between \(k_1\) and \(2k_1-1\) and take products. So \(\Lambda_M\) is a disjoint union of at most \((m_1/k_1)^d\le(M/T)^d\) boxes \(B\) ("blocks"), each a union of small cubes, with side lengths at most \((2k_1-1)R'\le2T+R'\le3T\).

Write \(H_\omega=H_\omega^M\), \(P_\omega=1_{[E-\varepsilon,E]}(H_\omega)\), \(D_Q(\omega)=\#\{P_\omega\chi_QP_\omega\ge\eta_0\}\) with \(\eta_0=e^{-R^{4/3}}\), and with \(p=p_{E,\varepsilon}\) from Proposition B
\[F(\omega):=\int_{E-1}^{E+1}N(H_\omega,\lambda)p(\lambda)d\lambda,\qquad0\le F\le C_1M^d.\]
\(F\) does not increase if the potential is raised. (Measurability: \(H_\omega\) depends only on finitely many of the variables \(\omega_j\), respectively on the finitely many points of \(X\) within distance \(R_0\) of \(\Lambda_M\). Its resolvent is norm continuous in these parameters; in Model B because \(z\mapsto u(\cdot-z)\) is strongly continuous as a multiplication operator and the resolvent is compact. So \(N(H_\omega,\lambda)\), \(P_\omega\), \(D_Q\) and \(F\) are measurable in \(\omega\).) The number in Theorem 1 is \(\operatorname{tr}P_\omega=\sum_Q\operatorname{tr}(\chi_QP_\omega)\). By Lemma 3(b) and Lemma 1(a)
\[\operatorname{tr}(\chi_QP_\omega)\le D_Q(\omega)+\tau_R,\qquad\operatorname{tr}(\chi_QP_\omega)\le C_1(2R)^d.\tag{6.1}\]

### 6.1 Model A

Let \(m_-<m_+\) be the minimum and maximum of \(\operatorname{supp}\mu\). Choose \(\alpha<\beta\) with \(\mu_-:=\mu((-\infty,\alpha])>0\) and \(\mu_+:=\mu([\beta,\infty))>0\); this is possible because \(\mu\) is not a point mass. Let \(K:=K_0+\max(|m_-|,|m_+|)u_+(2R_0+1)^d\); then \(|V_\omega|\le K\) a.s. If \(E<-K\) there is no eigenvalue in \([E-\varepsilon,E]\). So let \(-K\le E\le E_0\); then \(|V_\omega-E|\le K_*:=2K+E_0\). Let
\[R:=\kappa(T/\log T)^{3/4},\]
with \(\kappa\in(0,1]\) so small that \(L=C_3(1+K_*^{2/3})R^{4/3}\log R\le C_3(1+K_*^{2/3})\kappa^{4/3}T\le T/20\).

For a small cube \(Q\) let \(\mathcal J_Q:=\{j\in\mathbb Z^d:j+[-R_0,R_0]^d\subset Q\}\). For large \(T\), \((R/2)^d\le|\mathcal J_Q|\le(3R)^d\). For \(j\in\mathcal J_Q\) the bump \(u_j\) vanishes outside \(Q\), so it is not touched by the restriction to \(\Lambda_M\). Also \(B(y_j,\delta_0)\subset\overline{B(j,R_0)}\subset Q\), because \(u_j>0\) on \(B(y_j,\delta_0)\). All other sites (near \(\partial Q\) or outside \(\Lambda_M\)) are treated as background.

**Single-site inequality.** Let \(j\in\mathcal J_Q\), \(\omega_j\le\alpha\), and let \(\omega^{(j)}\) be \(\omega\) with \(\omega_j\) replaced by some \(\omega_j'\in[\beta,m_+]\). Then
\[F(\omega)-F(\omega^{(j)})\ge\tfrac1{30}D_Q(\omega).\tag{6.2}\]
*Proof.* \(H_{\omega^{(j)}}=H_\omega+W\) with \(W=(\omega_j'-\omega_j)u_j\), \((\beta-\alpha)u_j\le W\le(m_+-m_-)u_+\). By Proposition C with \(v=u_j\), \(x_0=y_j\): \(\#\{P_\omega u_jP_\omega\ge w_1\}\ge D_Q(\omega)\). So \(\#\{P_\omega WP_\omega\ge w\}\ge D_Q(\omega)\) with \(w:=(\beta-\alpha)w_1=\frac12(\beta-\alpha)u_-e^{-L}\). The hypothesis of Proposition B holds: \(8\log\frac{2\|W\|}w+2\log^+\frac2w+10\le10L+C\le\frac T2+C\le T\). Proposition B gives (6.2). ∎

**Lower bound.** Let \(g_j:=\frac{1\{\omega_j\le\alpha\}}{\mu_-}-\frac{1\{\omega_j\ge\beta\}}{\mu_+}\). The \(g_j\) are independent, \(\mathbf Eg_j=0\), \(\mathbf Eg_j^2=\frac1{\mu_-}+\frac1{\mu_+}\). Let \(\omega_j'\) be independent of everything with law \(\mu(\cdot\,|\,[\beta,\infty))\). Then
\[\mathbf E[F1\{\omega_j\ge\beta\}]/\mu_+=\mathbf E[F(\omega^{(j)})]=\mathbf E[F(\omega^{(j)})1\{\omega_j\le\alpha\}]/\mu_-,\]
since \(\omega^{(j)}\) is independent of \(\omega_j\). With (6.2), for \(j\in\mathcal J_Q\),
\[\mathbf E[Fg_j]=\frac1{\mu_-}\mathbf E\big[1\{\omega_j\le\alpha\}(F(\omega)-F(\omega^{(j)}))\big]\ge\frac1{30\mu_-}\mathbf E\big[1\{\omega_j\le\alpha\}D_Q(\omega)\big].\]
Let \(S_Q:=\#\{j\in\mathcal J_Q:\omega_j\le\alpha\}\), a binomial variable with parameters \(|\mathcal J_Q|,\mu_-\). Summing over \(j\in\mathcal J_Q\),
\[\sum_{j\in\mathcal J_Q}\mathbf E[Fg_j]\ge\frac1{30\mu_-}\mathbf E[S_QD_Q]\ge\frac{|\mathcal J_Q|}{60}\,\mathbf E\big[D_Q1\{S_Q\ge\tfrac12\mu_-|\mathcal J_Q|\}\big].\]
By Chernoff \(\mathbf P(S_Q<\frac12\mu_-|\mathcal J_Q|)\le e^{-\mu_-|\mathcal J_Q|/8}\). With (6.1) and \(|\mathcal J_Q|\ge(R/2)^d\)
\[\mathbf E\operatorname{tr}(\chi_QP_\omega)\le\frac{60\cdot2^d}{R^d}\sum_{j\in\mathcal J_Q}\mathbf E[Fg_j]+e_R,\qquad e_R:=\tau_R+C_1(2R)^de^{-\mu_-(R/2)^d/8}.\tag{6.3}\]

**Upper bound.** Let \(B\) be a block, \(\mathcal J_B:=\bigcup_{Q\subset B}\mathcal J_Q\) (disjoint union), \(|\mathcal J_B|\le(4T)^d\). Let \(F_B(\omega)\) be the value of \(F\) after replacing \(\omega_j\) by \(m_+\) for all \(j\in\mathcal J_B\). This raises the potential by \(W=\sum_{j\in\mathcal J_B}(m_+-\omega_j)u_j\ge0\), which vanishes outside \(B\). So \(0\le F-F_B\le C_2T^d\) by Proposition A (note \(p\le e^T/\pi\le e^T\)). \(F_B\) is independent of \((\omega_j)_{j\in\mathcal J_B}\), hence \(\mathbf E[F_Bg_j]=0\) for \(j\in\mathcal J_B\), and by Cauchy–Schwarz
\[\sum_{j\in\mathcal J_B}\mathbf E[Fg_j]=\mathbf E\Big[(F-F_B)\sum_{j\in\mathcal J_B}g_j\Big]\le C_2T^d\Big(|\mathcal J_B|\big(\tfrac1{\mu_-}+\tfrac1{\mu_+}\big)\Big)^{1/2}\le CT^{3d/2}.\tag{6.4}\]

**Conclusion.** Sum (6.3) over the \(Q\subset B\), insert (6.4), and sum over the at most \((M/T)^d\) blocks:
\[\mathbf E\operatorname{tr}P_\omega\le\Big(\frac MT\Big)^d\frac C{R^d}T^{3d/2}+\Big(\frac MR\Big)^de_R\le CM^d\big(T^{d/2}R^{-d}+e_R\big).\]
Here \(T^{d/2}R^{-d}=\kappa^{-d}T^{-d/4}(\log T)^{3d/4}\), and \(e_R\le T^{-d}\) for large \(T\), since \(R^{4/3}=\kappa^{4/3}T/\log T\). So for \(M\ge2T\), \(T\ge T_0\)
\[\mathbf E\operatorname{tr}P_\omega\le CM^d\,T^{-d/4}(\log T)^{3d/4}.\]
This is Theorem 1 for Model A, with \(b=3d/4\). ∎

### 6.2 Model B

Now \(\omega=X\), \(V_X\ge-K\) with \(K:=K_0\); \(V_X\) is a.s. bounded on \(\Lambda_M\), but not uniformly. Let \(-K_0\le E\le E_0\) (otherwise there is nothing to prove). Let \(k_T:=\lceil\log T\rceil\),
\[K_*:=2K_0+E_0+u_+(2R_0+2)^dk_T\le C\log T,\qquad R:=\kappa T^{3/4}(\log T)^{-5/4}.\]
Then \(L=C_3(1+K_*^{2/3})R^{4/3}\log R\le C(\log T)^{2/3}\kappa^{4/3}T(\log T)^{-5/3}\log T=C\kappa^{4/3}T\le T/20\) for small \(\kappa\).

*Good event.* Let \(\mathcal G_Q\) be the event that every unit cell \(y+[0,1)^d\), \(y\in\mathbb Z^d\), which meets the \(R_0\)-neighbourhood in \(\mathbb R^d\) of \(\{x\in\Lambda_M:\operatorname{dist}_{\mathbb T}(x,Q)\le13\sqrt dR\}\), contains at most \(k_T\) points of \(X\). At most \(CR^d\) cells are involved, and a ball of radius \(R_0\) meets at most \((2R_0+2)^d\) cells. So on \(\mathcal G_Q\) we have \(|V_X-E|\le K_*\) on \(\{x\in\mathbb T:\operatorname{dist}(x,Q)\le13\sqrt dR\}\). A Poisson variable \(\nu\) with mean \(\rho\) satisfies \(\mathbf P(\nu\ge k)\le(e\rho/k)^k\); for \(k=k_T+1\ge\log T\) this is \(\le e^{-k(\log k-1-\log\rho)}\le T^{-2d}\) for large \(T\). Hence \(\mathbf P(\mathcal G_Q^c)\le CR^dT^{-2d}\le CT^{-5d/4}\).

*Single-site inequality.* Let \(Q^-:=\{z\in Q:z+[-R_0,R_0]^d\subset Q\}\), \(|Q^-|\ge(R/2)^d\). For \(z\in Q^-\), \(H_{X\cup\{z\}}=H_X+W\) with \(W=u(\cdot-z)\), \(\|W\|\le u_+\), \(W\ge u_-\) on \(B(z,\delta_0)\subset Q\). Exactly as for (6.2), with \(v=W\), \(x_0=z\), \(w=w_1\),
\[F(X)-F(X\cup\{z\})\ge\tfrac1{30}D_Q(X)\quad\text{if }X\in\mathcal G_Q,\ z\in Q^-,\tag{6.5}\]
and the left side is \(\ge0\) for all \(X\).

*Upper bound.* Let \(B\) be a block, \(B^-:=\bigcup_{Q\subset B}Q^-\), \(\nu:=|X\cap B^-|\), \(\mathbf E\nu=\operatorname{Var}\nu=\rho|B^-|\). By (Q3) \(\mathbf E[\nu F(X)]=\rho\int_{B^-}\mathbf E F(X\cup\{z\})dz\). \(F(X\setminus B^-)\) is independent of \(\nu\), and \(0\le F(X\setminus B^-)-F(X)\le C_2T^d\) by Proposition A with \(W=\sum_{z\in X\cap B^-}u(\cdot-z)\) (\(C_2\) does not depend on \(\|W\|\)). Therefore
\[\rho\int_{B^-}\mathbf E[F(X)-F(X\cup\{z\})]dz=-\mathbf E[(\nu-\mathbf E\nu)F(X)]=\mathbf E\big[(\nu-\mathbf E\nu)(F(X\setminus B^-)-F(X))\big]\le(\rho|B^-|)^{1/2}C_2T^d\le CT^{3d/2}.\]

*Conclusion.* By (6.5) the left side is \(\ge\frac\rho{30}(R/2)^d\sum_{Q\subset B}\mathbf E[D_Q1_{\mathcal G_Q}]\). By (6.1) \(\mathbf E\operatorname{tr}(\chi_QP_X)\le\mathbf E[D_Q1_{\mathcal G_Q}]+\tau_R+C_1(2R)^d\mathbf P(\mathcal G_Q^c)\). Summing over \(Q\subset B\) and over the at most \((M/T)^d\) blocks,
\[\mathbf E\operatorname{tr}P_X\le CM^d\big(T^{d/2}R^{-d}+\tau_R+T^{-5d/4}\big)\le CM^dT^{-d/4}(\log T)^{5d/4}.\]
This is Theorem 1 for Model B, with \(b=5d/4\). ∎

## 7. Proof of Corollary 2

In both models \(V_\omega\ge-K\) and \(V_\omega\) is a.s. locally bounded, so \(H_\omega\) is essentially self-adjoint on \(C_c^\infty(\mathbb R^d)\) (Kato), (Q2) holds for it and for its Dirichlet restrictions to boxes (for potentials that are unbounded above apply (Q2) to \(\min(V_\omega,n)\) and let \(n\to\infty\), by monotone convergence of the quadratic forms and of the path integrals), and by the argument of (3.1) \(\operatorname{tr}(\chi e^{-tH_\omega}\chi)\le e^{Kt}(4\pi t)^{-d/2}\). Hence \(N(E)<\infty\), and \(N(E)=\nu((-\infty,E])\) for a measure \(\nu\) on \([-K,\infty)\) with \(\int e^{-t\lambda}d\nu=\mathbf E\operatorname{tr}(\chi e^{-tH_\omega}\chi)<\infty\), \(t>0\). Let \(\nu_M:=M^{-d}\mathbf E\operatorname{tr}1_{(\cdot)}(H^M_\omega)\).

**Step 1.** \(\int e^{-t\lambda}d\nu_M\to\int e^{-t\lambda}d\nu\) as \(M\to\infty\), for every \(t>0\).

For \(x\in\mathbb Z^d\) let \(\chi_x\) be the indicator function of \(x+[0,1)^d\). The law of \(V_\omega\) is invariant under \(\mathbb Z^d\)-translations, so \(\mathbf E\operatorname{tr}(\chi_xe^{-tH_\omega}\chi_x)=\int e^{-t\lambda}d\nu\) for all \(x\). Let \(x\in\Lambda_M\cap\mathbb Z^d\), \(r>0\), and let \(U:=\{y:\operatorname{dist}_\infty(y,x+[0,1)^d)<r\}\) be contained in \(\Lambda_M\). On \(U\) the potentials of \(H_\omega^M\) and \(H_\omega\) coincide, so both have the same Dirichlet restriction \(H_U\). Let \(H\) be one of them, \(g\) and \(g_U\) the kernels of \(e^{-tH/2}\) and \(e^{-tH_U/2}\), so \(0\le g_U\le g\le e^{Kt/2}\sup_{x,y}h_{t/2}(x,y)\le C_t\), for \(\mathbb T\) and for \(\mathbb R^d\), uniformly in \(M\ge1\) (in each coordinate at most two terms of the sum defining \(h\) have \(|x_i-y_i+Mk_i|<M\), the others are bounded by a convergent series that decreases in \(M\)). Then
\[0\le\operatorname{tr}\chi_x(e^{-tH}-e^{-tH_U})\chi_x=\int_{x+[0,1)^d}\!\int(g^2-g_U^2)(y,z)\,dz\,dy\le2C_t\sup_{y\in x+[0,1)^d}\int(g-g_U)(y,z)dz\le2C_te^{Kt/2}\,2d\,e^{-r^2/2t},\]
by (2.1) at time \(t/2\). So \(|\mathbf E\operatorname{tr}(\chi_xe^{-tH^M_\omega}\chi_x)-\int e^{-t\lambda}d\nu|\le C_t'e^{-r^2/2t}\) for all but at most \(C(r+1)M^{d-1}\) of the \(M^d\) cells of \(\Lambda_M\), and for the others the difference is \(\le C_t'\). Average over the cells (\(\int e^{-t\lambda}d\nu_M=M^{-d}\sum_{x\in\Lambda_M\cap\mathbb Z^d}\mathbf E\operatorname{tr}(\chi_xe^{-tH^M_\omega}\chi_x)\)), let \(M\to\infty\), then \(r\to\infty\).

**Step 2.** \(\int f\,d\nu_M\to\int f\,d\nu\) for \(f\in C_c(\mathbb R)\). Let \(\sigma_M,\sigma\) be the images of the finite measures \(e^{-\lambda}d\nu_M,e^{-\lambda}d\nu\) under \(\lambda\mapsto s=e^{-\lambda}\in[0,e^K]\). By Step 1 with \(t=1,2,3,\dots\) all moments \(\int s^kd\sigma_M\), \(k\ge0\), converge to \(\int s^kd\sigma\). By Weierstrass \(\int h\,d\sigma_M\to\int h\,d\sigma\) for all \(h\in C([0,e^K])\). Take \(h(s)=f(-\log s)/s\), \(h(0)=0\).

**Step 3.** Let \(E\le E_0\), \(3\varepsilon\le\varepsilon_0'\), where \(\varepsilon_0'\) belongs to \(E_0+1\) in Theorem 1. Choose \(f\in C_c(\mathbb R)\) with \(1_{[E-\varepsilon,E]}\le f\le1_{[E-2\varepsilon,E+\varepsilon]}\). By Step 2 and Theorem 1 (window \([E-2\varepsilon,E+\varepsilon]\) of length \(3\varepsilon\))
\[N(E)-N(E-\varepsilon)\le\int f\,d\nu=\lim_{M\to\infty}\int f\,d\nu_M\le\limsup_{M\to\infty}M^{-d}\,\mathbf E\#\{\text{eigenvalues of }H^M_\omega\text{ in }[E-2\varepsilon,E+\varepsilon]\}\le C\Big(\log\frac1{3\varepsilon}\Big)^{-d/4}\Big(\log\log\frac1{3\varepsilon}\Big)^b.\]
This is the claimed modulus (\(\log\frac1{3\varepsilon}\ge\frac12\log\frac1\varepsilon\) for \(\varepsilon\le\frac19\)). It tends to \(0\) with \(\varepsilon\), uniformly in \(E\le E_0\), and \(N\) is non-decreasing. So \(N\) is uniformly continuous on \((-\infty,E_0]\) for every \(E_0\), i.e. continuous on \(\mathbb R\), for every \(d\ge2\). ∎

## 8. Numerical sanity checks (Python: numpy, scipy, mpmath)

1. *Proposition B, random tests* (70–80 digits, \(E=0\), \(\varepsilon=10^{-12},\dots,10^{-45}\); 1–3 levels in the window, 1–9 levels outside, placed at all scales and with larger weights, \(\operatorname{rank}W\le4\), \(w=2e^{-T/8}\|W\|\)). Let \(J\) be the left side of (4.1). The smallest \(J/D\) in about 1900 trials was 0.41; proved is \(\ge1/30=0.033\). In 8–20% of the trials (depending on \(\varepsilon\)) no eigenvalue crosses the energy \(E\) itself, so the averaging over scales is really needed. A hill-climbing search that tries to minimise \(J/D\) stopped at 0.386.
2. *The identities inside the proof of Proposition B* (300 random matrices): (4.2), (4.3), (4.4), \(\operatorname{Re}\Gamma\le\frac4\pi\widetilde Y/\eta\), (4.5), (4.7), the formula for \(\frac d{d\rho}\log\det\widetilde Y\), and \(\beta\le2\frac d{d\rho}\log\det\widetilde Y\). Largest error \(1.3\cdot10^{-10}\) (the numerical derivative), otherwise \(<10^{-12}\); no violation of an inequality.
3. *Proposition A and Lemma 3(a)*. \(-\Delta\) + random 0/2 potential, discretised, on a circle of length 60 and on a torus of side 14 in \(d=2\); \(W=1\) or \(1000\) times the indicator function of a box of side \(T\), \(3\le T\le10\) for \(d=1\), \(2\le T\le5\) for \(d=2\). (number of singular values of \(e^{-TH}-e^{-TH'}\) above \(e^{-3T}\))/\(T^d\) was between 1.0 and 2.5. (left side in Proposition A, maximum over several \(E\))/\(T^d\) was between 0.10 and 0.85; for the strong \(W\) it was 0.75–0.85 in \(d=1\) and 0.58–0.62 in \(d=2\), without growth in \(T\).
4. *The chain of Section 6* by enumeration of all \(2^{10}\) and \(2^{12}\) Bernoulli configurations on a lattice ring, at the energies that are hit most often: the formula \(\mathbf E[Fg_j]=\mu_-^{-1}\mathbf E[1\{\omega_j\le\alpha\}(F(\omega)-F(\omega^{(j)}))]\), the bound of \(\sum_j\mathbf E[Fg_j]\) by oscillation \(\times\,(4M)^{1/2}\), and the single-site inequality (smallest jump of \(F\) when the window level has weight \(\ge w\) at the site: 0.50; proved: 1/30).
5. *\(d=2\)*, \(16\times16\) lattice torus, Bernoulli potential 0/2, 1500 samples: \(\mathbf E[n]/M^2\) at \(E=1,\dots,8\) is \(\approx10^{-2}\) for \(\varepsilon=0.1\), \(\approx10^{-3}\) for \(10^{-2}\), \(\approx10^{-5}\) for \(10^{-4}\), and no eigenvalue was found for \(\varepsilon\le10^{-6}\); \((\log1/\varepsilon)^{-1/2}\) is 0.66, 0.47, 0.33, 0.27. No conflict (and, of course, no proof).

6. *Lemmas 2 and 4.* Lemma 4 on 20047 random instances (matrices of size 2–8, all \(n_0\)): no violation, equality occurs. Lemma 2 in \(d=1\) (circle of length 20, 500 grid points, random potential in \([-1,2]\), \(W\) up to 500, \(t\in\{0.1,0.3,1\}\), \(r\in[0.5,4]\)): (left side)/(right side) \(\le0.14\) in (a) and in (b).

Compact script for check 1:

```python
import random, mpmath as mp
mp.mp.dps = 70
rng = random.Random(1)

def G(b, T, n=120):                       # primitive of p on [-1,1] (E = 0), midpoint rule in rho
    b = max(min(b, mp.mpf(1)), mp.mpf(-1))
    h = mp.mpf(T) / 2 / n
    return sum(mp.atan(b / mp.e ** (-T + h * (i + mp.mpf(1) / 2))) for i in range(n)) * h * 2 / T / mp.pi

def eig(A): return sorted(mp.eigsy(A, eigvals_only=True))

for k in (12, 20, 30):                    # eps = 10^-k
    T, eps, worst, stuck, cnt = float(k * mp.log(10)), mp.mpf(10) ** (-k), 9, 0, 0
    for trial in range(150):
        n_in, n_out, rk = rng.choice([1, 2, 3]), rng.choice([1, 3, 6]), rng.choice([1, 2, 3])
        n = n_in + n_out                  # n_in levels in [-eps,0], n_out levels above, at all scales
        lam = [-eps * rng.random() for _ in range(n_in)] + [mp.mpf(10) ** (-1.3 * k * rng.random()) for _ in range(n_out)]
        A = mp.matrix(n, rk)
        for i in range(n):                # the levels in the window get the small weights
            for j in range(rk):
                A[i, j] = mp.mpf(10) ** (-(1.2 if i < n_in else 0.3) * rng.random()) * rng.gauss(0, 1)
        W = A * A.T
        W = W / eig(W)[-1]
        w = 2 * mp.e ** (-mp.mpf(T) / 8)  # smallest w allowed by T >= 8 log(2||W||/w)
        D = sum(1 for x in (eig(W[:n_in, :n_in]) if n_in > 1 else [W[0, 0]]) if x >= w)
        if D == 0: continue
        old, new = sorted(lam), eig(mp.diag(lam) + W)
        J = sum(G(y, T) - G(x, T) for x, y in zip(old, new))
        cnt += 1
        stuck += (sum(x <= 0 for x in old) == sum(y <= 0 for y in new))
        worst = min(worst, J / D)
    print("eps=1e-%d: %d trials, min J/D = %.3f (claimed >= 0.0333), no eigenvalue crosses E itself in %d trials" % (k, cnt, worst, stuck))
# output:
# eps=1e-12: 104 trials, min J/D = 0.427 (claimed >= 0.0333), no eigenvalue crosses E itself in 17 trials
# eps=1e-20: 134 trials, min J/D = 0.435 (claimed >= 0.0333), no eigenvalue crosses E itself in 21 trials
# eps=1e-30: 150 trials, min J/D = 0.443 (claimed >= 0.0333), no eigenvalue crosses E itself in 28 trials
```

## 9. Second reading as a hostile referee

I re-read Sections 2–7 line by line, trying to break them. What I attacked, and the outcome:

1. *Is the key inequality true at all?* With one energy scale it is false (example in Section 4: \(\det(H+W)=-\frac\varepsilon2+\frac{\varepsilon^2}2-\varepsilon^3\), trace \(\approx1\), so one eigenvalue stays at \(\approx-\varepsilon/2\)). Proposition B survives because of the average over \(\rho\in[-T,-T/2]\). The hypothesis on \(T\) is used in three places only: (4.9), \(\eta Y^{-1}\le1\), and the tail \(\frac2\pi e^{-T/2}\). Constants: \(\operatorname{arccot}(1+\frac8\pi)=0.2748\), divided by \(2\pi\): \(0.0437\); tail \(0.0043\); the difference \(0.0394\) is \(>\frac1{30}\).
2. *Multiplicities, near-degeneracies.* No eigenvalue is assumed to be simple or isolated. \(D\) is a dimension. Non-normal matrices occur only in (4.7), where the homotopy in \(\tau\) keeps the determinant's argument and the eigenvalues stay in the open upper half-plane.
3. *Poisson formula (4.4).* \(\Phi\) is bounded, so there is no linear term and no singular part. Boundary values are computed outside a countable set (\(\sigma(H)\) and the zeros of \(\det(1+\Gamma)\) in the connected set \(\mathbb C\setminus\sigma(H)\)).
4. *Hypotheses of (Q1).* \(\psi\) must be real: the spectral subspaces are complexifications of real ones. \(\delta\le\frac1{24}\) and \(\delta\le\operatorname{dist}(x_0,\Theta)\): by the choice of \(\delta\), \(\Theta\). \(B(x_0,6q+2)\subset\Omega\): \(\Omega\) is this ball, and it is mapped injectively into the torus because \(13\sqrt dR<M/2\); without injectivity \(\|\psi_\Omega\|\le1\) could fail. The potential is \(V-E\), hence \(K_*\) and not \(K\). \(\psi\) is only an approximate solution, \(\|\zeta\|\le\varepsilon\); this is why \(L\le T\) is needed. The ratio of norms is controlled by \(\eta_0\), which costs only \(R^{4/3}\) again. The base \(\delta/q\) gives the factor \(\log R\).
5. *Uniformity in \(M\).* Discarding all eigenvalues of \(P\chi_QP\) below \(\eta_0\) by the trivial bound (rank of \(P\)) \(\times\,\eta_0\) would be useless for huge \(M\). Lemma 3(b) avoids this: its error \(\tau_R\) does not depend on \(M\). Lemma 1 needs only \(t\le1\le M\). Proposition A does not contain \(M\).
6. *The bound \(T^d\) in Proposition A.* It must be \(T^d\), not a larger power: with \(e^{-H}\) in place of \(e^{-TH}\) one resolves the scale \(\varepsilon\) only after \(\sim T^{3d/2}\) singular values, and the final power of \(T\) would be \(T^{+d/4}\). With time \(T\), the box \(B\) enlarged by \(r\sim T^{1/2}n^{1/(2d)}\) has volume \(\sim T^{d/2}n^{1/2}\), and both errors are \(e^{-cn^{1/d}}\), which beats \(e^{CT}\) for \(n\ge(AT)^d\). Rechecked with all constants.
7. *Strength of \(W\).* In Model B, \(\|W\|\) in Proposition A is a random number without upper bound. Proposition A uses only \(V\ge-K\), \(W\ge0\) and the support of \(W\). In Proposition B, \(\|W\|\) does enter, but there \(W\) is a single bump.
8. *Covariance step.* \(F_B\) does not depend on the variables of the block, so \(\mathbf E[F_Bg_j]=0\); the variables outside the block are not frozen, but this is not needed. \(\mathbf E[Fg_j]\ge0\) for every \(j\), so \(|\mathcal J_Q|\) may be replaced by its lower bound in (6.3). (6.2) is applied to the configuration before the change, whose window projection is \(P_\omega\). In Model B the same with (Q3); \(\nu\) and \(X\setminus B^-\) are independent.
9. *Boundary.* Bumps near \(\partial Q\) and bumps cut by \(\partial\Lambda_M\) are never moved; they belong to the background, on which nothing but the bounds \(|V|\le K\) (Model A), \(V\ge-K\) and \(|V-E|\le K_*\) near \(Q\) (Model B) is used. A block may be the whole torus if \(M<4T\); the lemmas allow this.
10. *Energies.* \(E\to-\infty\) is harmless (\(E<-K\) is trivial). Only \(E\le E_0\) enters the constants. Nothing about localization, spectral edges or Lifshitz tails is used.
11. *Order of the constants.* \(C_3(d,\delta_0)\), \(K_*\) (Model A) or its growth rate (Model B), then \(\kappa\), then \(C_1,C_2\) (which do not depend on \(\kappa\)), then \(T_0\). No circularity.
12. *Where could \(d\ge4\) or atoms make trouble?* Differences of resolvents are not trace class for \(d\ge4\), so no spectral shift function of the resolvent is used: Proposition A works with \(e^{-TH}\), Proposition B with \(D\times D\) matrices, and compactness of the resolvent is enough there. Of \(\mu\) only \(\mu((-\infty,\alpha])>0\) and \(\mu([\beta,\infty))>0\) with \(\alpha<\beta\) is used.
13. *Is the bound plausible?* For a constant potential \(-\Delta\) on \(\mathbb T\) has eigenvalues of multiplicity \(\sim M^{d-2}\) (\(d\ge5\)); for \(M\sim T\) and \(d>8\) this exceeds the bound in Theorem 1. No contradiction: such configurations have probability \(\le e^{-cM^d}\). It shows that the average over \(\omega\) is really used; it enters through the Cauchy–Schwarz inequality.
14. *Exponents.* \(T^dT^{d/2}\) per block of volume \(T^d\), divided by \(R^d\) bumps per small cube: \(T^{d/2}R^{-d}\) with \(R=T^{3/4}\) up to logarithms, i.e. \(T^{-d/4}\). A unique continuation bound \(e^{-R^\theta}\) with any \(\theta<2\) would still give continuity; \(\theta=\frac43\) gives \(d/4\).
15. *Corollary 2.* \(H^M_\omega\) is not stationary near \(\partial\Lambda_M\), because the bumps are cut off there. Only cells at distance \(\ge r\) from the boundary are compared; the others are \(O((r+1)M^{d-1})\) of \(M^d\). Theorem 1 is used with \(E_0+1\) and \(3\varepsilon\), at fixed \(\varepsilon\) and \(M\to\infty\).
16. *Not claimed:* optimality of \(d/4\) or of \(b\); anything for \(M<2\log(1/\varepsilon)\).

I found no gap. What the proof takes from the literature is (Q1)–(Q4) and the textbook facts named in Section 2, plus Kato's theorem on essential self-adjointness in Section 7.

## 10. Verdict

**Theorem 1: RECONSTRUCTED** (true as stated; full proof for Model A with \(b=3d/4\) and for Model B with \(b=5d/4\); all \(d\ge2\), all \(E\le E_0\), \(M\ge2\log(1/\varepsilon)\)).

**Corollary 2: RECONSTRUCTED** (true as stated; \(N\) is continuous on \(\mathbb R\) for every \(d\ge2\), at all energies, also for laws with atoms and for the Poisson model, with the stated modulus and the same \(b\)).

Finished on Tue Dec 22 09:52:02 AM UTC 2026 (`date -u`). No file of the repository was opened, no git command was run, nobody was asked, no sub-agent was used; the only source opened was arXiv:1112.1716 (for the exact text of (Q1)).
