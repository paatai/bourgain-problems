# NLS on the circle without parameters: all small analytic data are stable beyond every power of \(1/\varepsilon\) only if the nonlinearity is affine

Curated by Paata Ivanisvili

**Status: continuation of P191, the case \(\varphi''(0)=0\). Audited by a second AI agent (`AUDIT.md`: valid with minor fixes, no gap, all fixes in the text around the theorems) and proved a second time by a third AI agent that saw the statement and a hint of one sentence (`BLIND-B.md`). No human has checked it.** Written by an AI worker (Grok Build), 22 December 2026. The audited version is `frozen/CONSTRUCTOR-frozen-1528.md` (sha256 1ccd5ebe…). Sections 1 to 7 are identical to it; all changes are listed in section 11. The public text is the shorter note `papers/p191-stability-small-data-affine-nonlinearity.tex`. The proof uses one published theorem as a black box (Maspero, Nonlinearity 31 (2018), Theorems 1.1 and 1.2: Birkhoff coordinates of the cubic equation near 0 in \(\ell^1\)). Everything else is proved here. The computations in section 10 are sanity checks and are not used.

## 0. Results

\(\mathbb T=\mathbb R/2\pi\mathbb Z\), \(u=\sum_nu_ne^{inx}\), \(\varphi\) is real-valued and real analytic in a neighbourhood of \(0\in\mathbb R\), and
\[
iu_t+u_{xx}=\varphi(|u|^2)u,\qquad x\in\mathbb T. \tag{NLS}
\]
Norms: \(\|u\|_{a,s,p}=\|(e^{a|n|^s}u_n)_n\|_{\ell^p(\mathbb Z)}\), \(a>0\), \(0<s\le1\), \(1\le p\le\infty\). We have \(\|\cdot\|_{a,s,\infty}\le\|\cdot\|_{a,s,p}\le\|\cdot\|_{a,s,1}\).

*Affine* means \(\varphi(y)=\varphi(0)+\varphi'(0)y\) near 0 (the linear equation with a constant, or the cubic equation). If \(\varphi\) is not affine, let
\[
q=q(\varphi)=\min\{j\ge2:\varphi^{(j)}(0)\ne0\}.
\]

**Theorem 1.** (A) *Let \(\varphi\) be affine. For every \(A>1\) there is \(\varepsilon_0>0\), depending only on \(\varphi\) and \(A\), such that for all \(a>0\), \(0<s\le1\), \(0<\varepsilon\le\varepsilon_0\): if \(\|u_0\|_{a,s,1}\le\varepsilon\), then the solution is global and \(\|u(t)\|_{a,s,1}\le A\varepsilon\) for all \(t\in\mathbb R\).*

(B) *Let \(\varphi\) be not affine, \(q=q(\varphi)\).*

(B1) *For every \(A>1\) there are \(c,\varepsilon_0>0\), depending only on \(\varphi\) and \(A\), such that for all \(a>0\), \(0<s\le1\), \(0<\varepsilon\le\varepsilon_0\): if \(\|u_0\|_{a,s,1}\le\varepsilon\), then \(\|u(t)\|_{a,s,1}\le A\varepsilon\) for \(|t|\le c\,\varepsilon^{-2q}\).*

(B2) *For all \(a>0\), \(0<s\le1\), \(\vartheta\in(0,1)\), \(B>0\), \(\delta>0\) there is \(\varepsilon_1>0\) such that for every \(0<\varepsilon<\varepsilon_1\) there are a trigonometric polynomial \(u_0\) with \(\|u_0\|_{a,s,1}\le\varepsilon\) and a time \(0<T\le\varepsilon^{-2q-\delta}\) such that the solution exists on \([0,T]\), \(\sum_n|u_n(t)|\le\varepsilon\) for \(0\le t\le T\), and*
\[
\|u(T)\|_{\vartheta a,s,\infty}\ge\varepsilon^{-B}.
\]

(B3) *Let in addition \(\varphi'(0)=0\). For all \(a>0\), \(0<s\le1\), \(\vartheta\in(0,1)\), \(A>1\) there are \(C,\varepsilon_2>0\) such that for every \(0<\varepsilon<\varepsilon_2\) there are a trigonometric polynomial \(u_0\) with \(\|u_0\|_{a,s,1}\le\varepsilon\) and a time \(0<T\le C\varepsilon^{-2q}\) such that the solution exists on \([0,T]\), \(\sum_n|u_n(t)|\le\varepsilon\) there, and \(\|u(T)\|_{\vartheta a,s,\infty}\ge A\varepsilon\).*

"Solution" means a solution in \(C([0,T];\ell^1)\) (section 1.3); it is unique. In (B2) and (B3) the data are measured in the largest of the norms and the solution in the smallest one, so they hold for \(\|u_0\|_{a,s,p}\) and \(\|u(T)\|_{\vartheta a,s,p}\) with every \(1\le p\le\infty\), and also for \(\|u(T)\|_{a,s,p}\).

**Corollary.** *Fix \(a>0\) and \(0<s\le1\). Let \(T_\varphi(\varepsilon)\in(0,\infty]\) be the supremum of all \(T\) such that all data with \(\|u_0\|_{a,s,1}\le\varepsilon\) satisfy \(\|u(t)\|_{a,s,1}\le2\varepsilon\) for \(|t|\le T\).*

- *If \(\varphi\) is affine, then \(T_\varphi(\varepsilon)=\infty\) for small \(\varepsilon\).*
- *If \(\varphi\) is not affine, then for every \(\delta>0\) and small \(\varepsilon\): \(c\,\varepsilon^{-2q}\le T_\varphi(\varepsilon)\le\varepsilon^{-2q-\delta}\). If in addition \(\varphi'(0)=0\), then \(c\,\varepsilon^{-2q}\le T_\varphi(\varepsilon)\le C\varepsilon^{-2q}\).*

*So all small data are stable beyond every power of \(1/\varepsilon\) if and only if \(\varphi\) is affine near 0; and \(\log T_\varphi(\varepsilon)/\log(1/\varepsilon)\to2q(\varphi)\) if \(\varphi\) is not affine.*

So for no \(\varphi\) except the affine ones can a theorem with a stability time longer than every power of \(1/\varepsilon\) (for example the time \(\exp(c|\log\varepsilon|^2/\log|\log\varepsilon|)\) of Bourgain's conjecture) hold for *all* small data in these norms. For \(q=2\), that is \(\varphi''(0)\ne0\), (B1) is contained in the first paper on P191, and (B2) also, after a small change of \(\vartheta\) and \(B\) (there also for odd and even data, with a proof that does not use Birkhoff coordinates); (B3) is stated there only for \(\vartheta=1\). Section 8 says which parts are new.

**Idea.** For \(q=2\) the frequency shifts of order \(\rho^2\) of the cubic term cancel if the low modes have equal amplitudes \(\rho\), and the next corrections, of order \(\rho^4\), are as large as the coupling. For \(q\ge3\) these corrections are larger than the coupling \(\rho^{2q}\). For \(q\ge5\) the usual normal form of the cubic term also contains resonant couplings which are formally larger than \(\rho^{2q}\); the first ones have degree 10 (computer calculation in `AUDIT.md`, section 4, item 6). Both difficulties disappear in the Birkhoff coordinates of the cubic equation: there the cubic part is a function of the actions, so (i) the only couplings come from \(\mu y^q\), and (ii) the frequencies are functions of the actions, and the amplitudes of the low modes can be tuned such that the combinations of frequencies which belong to the resonances of the chain vanish exactly at time 0. They stay small as long as the high modes have an amplitude \(\eta\ll\rho^q\). This is allowed, because the weight of the high modes is much larger than the weight of the low modes.

## 1. Conventions

**1.1.** Replacing \(u\) by \(e^{i\varphi(0)t}u\) we may assume \(\varphi(0)=0\). Put \(\lambda=\varphi'(0)\). If \(\varphi\) is not affine,
\[
\varphi(y)=\lambda y+\sum_{j\ge q}\varphi_jy^j,\qquad\mu:=\varphi_q\ne0 .
\]
Fix \(r_\varphi\in(0,1]\) with \(\sum_j|\varphi_j|(2r_\varphi)^{2j}<\infty\).

**1.2 Weights.** \(\mathcal W\) is the set of all \(w:\mathbb Z\to[1,\infty)\) with \(w_{-n}=w_n\) and \(w_{m+n}\le w_mw_n\). For \(w\in\mathcal W\) let \(\|u\|_w=\sum_nw_n|u_n|\) and \(\ell^1_w=\{\|u\|_w<\infty\}\). For \(w\equiv1\) we write \(\|\cdot\|_1\) and \(\ell^1\). Then \(\|u\|_1\le\|u\|_w\), \(\|\bar u\|_w=\|u\|_w\) and \(\|uv\|_w\le\|u\|_w\|v\|_w\). Examples: \(e^{a|n|^s}\), \((1+|n|)^2\), and
\[
b_n:=e^{|n|}.
\]
If \(w\in\mathcal W\) and \(k\ge1\) is an integer, then \(w^{(k)}_n:=w_{kn}\) is in \(\mathcal W\). Products of elements of \(\mathcal W\) are in \(\mathcal W\).

**1.3 The equation with a factor \(k^2\).** If \(U(t,\theta)\) solves
\[
iU_t+k^2U_{\theta\theta}=\varphi(|U|^2)U \tag{1.1}
\]
with an integer \(k\ge1\), then \(u(t,x)=U(t,kx)\) solves (NLS), \(u_{km}=U_m\), all other \(u_n\) vanish, and \(\|u(t)\|_w=\|U(t)\|_{w^{(k)}}\).

The linear group of (1.1) is isometric in \(\ell^1_w\), and \(U\mapsto\varphi(|U|^2)U\) is Lipschitz on \(\{\|U\|_w\le r_\varphi\}\), with a constant that does not depend on \(w\in\mathcal W\) and \(k\). So for \(\|U(0)\|_w<r_\varphi/2\) there is a unique local solution in \(C(I;\ell^1_w)\); it can be continued as long as \(\|U(t)\|_w<r_\varphi/2\), and on compact intervals on which it stays in this set it depends continuously on \(U(0)\in\ell^1_w\). *Regularity:* put \(w^\sharp_n=(1+|n|)^2w_n\). Since \((1+|n_1+\dots+n_d|)^2\le d\sum_i(1+|n_i|)^2\), we have \(\||U|^{2j}U\|_{w^\sharp}\le(2j+1)^2\|U\|_w^{2j}\|U\|_{w^\sharp}\). So if \(U(0)\in\ell^1_{w^\sharp}\), then by Gronwall's inequality \(U\) stays in \(\ell^1_{w^\sharp}\) as long as \(\|U(t)\|_w<r_\varphi/2\), and then \(U\in C^1(I;\ell^1)\).

**1.4 Phase space.** For \(w\in\mathcal W\) let \(E_w=\ell^1_w\times\ell^1_w\ni\zeta=(\xi,\eta)\), \(\|\zeta\|_w=\max(\|\xi\|_w,\|\eta\|_w)\), \(E=E_1\) (\(w\equiv1\)). A pair is called *real* if \(\eta=\bar\xi\); we identify the sequence \(u\) with the real pair \((u,\bar u)\), so that the two meanings of \(\|u\|_w\) agree. Let
\[
\sigma(\zeta,\zeta')=i\sum_n(\xi_n\eta'_n-\eta_n\xi'_n) .
\]
For a complex-valued analytic function \(F\) near a point \(\zeta\) of \(E_w\) let \(X_F(\zeta)=\big((-i\,\partial F/\partial\eta_n)_n,(i\,\partial F/\partial\xi_n)_n\big)\). Then
\[
dF(\zeta)[\zeta']=\sigma(X_F(\zeta),\zeta')\qquad(\zeta'\in E_w), \tag{1.2}
\]
where the sum converges absolutely, because \(|\partial F/\partial\xi_n|,|\partial F/\partial\eta_n|\le C w_n\).

An analytic function \(F\) (with values in \(\mathbb C\) or in \(E\)), bounded by \(M\) on the ball \(\|\zeta\|_1<r\) of \(E\), is the sum of its homogeneous Taylor polynomials, \(F=\sum_dF_d\), \(F_d(\zeta)=\tilde F_d(\zeta,\dots,\zeta)\) with a symmetric \(d\)-linear map \(\tilde F_d\) and \(\|\tilde F_d\|\le(e/r)^dM\). Let \(\beta\) run through the unit vectors \((\delta_n,0)\), \((0,\delta_n)\) of \(E\), and let \(\zeta_\beta\in\{\xi_n,\eta_n\}\) be the coordinates. Then
\[
F_d(\zeta)=\sum_{\beta_1,\dots,\beta_d}\tilde F_d(\beta_1,\dots,\beta_d)\,\zeta_{\beta_1}\cdots\zeta_{\beta_d}\quad\text{(absolutely convergent)},\qquad\sum_\beta|\zeta_\beta|\le2\|\zeta\|_1. \tag{1.3}
\]
So \(F_d\) is a sum of monomials. The same holds in \(E_w\) with unit vectors divided by \(w_n\). A monomial \(\prod_{i\le l}\xi_{n_i}\prod_{i\le l'}\eta_{n_i'}\) has the *charge* \(l-l'\) and the *momentum* \(\sum n_i-\sum n_i'\). A map \(F=(F^{(1)},F^{(2)})\) into \(E\) is called *equivariant* if \(F^{(1)}_n\) contains only monomials of charge \(1\) and momentum \(n\), and \(F^{(2)}_n\) only monomials of charge \(-1\) and momentum \(-n\). Compositions and inverses of equivariant maps are equivariant, and if \(F\) is a function which contains only monomials of charge 0 and momentum 0 and \(\Psi\) is equivariant, then \(F\circ\Psi\) contains only such monomials.

**Lemma 1.** *Let \(F\) be an equivariant analytic map from the ball \(\|\zeta\|_1<r\) of \(E\) to \(E\), bounded by \(M\). Then \(\|F_d(\zeta)\|_w\le M(2e/r)^d\|\zeta\|_w^d\) for all \(w\in\mathcal W\), \(d\ge1\), \(\zeta\in E_w\). So \(F\) is analytic from \(\{\|\zeta\|_w<r/(4e)\}\subset E_w\) to \(E_w\), with bounds that do not depend on \(w\).*

*Proof.* \(\tilde F_d(\beta_1,\dots,\beta_d)\) has at most one non-zero component in each half, at an index \(\pm n\) with \(n=\sum\pm n_{\beta_i}\), and its modulus is at most \(\|\tilde F_d\|\). Since \(w_{\pm n}\le\prod_iw_{n_{\beta_i}}\), (1.3) gives \(\|F_d(\zeta)\|_w\le\|\tilde F_d\|\big(\sum_\beta w_{n_\beta}|\zeta_\beta|\big)^d\le\|\tilde F_d\|(2\|\zeta\|_w)^d\). \(\square\)

## 2. Birkhoff coordinates of the cubic equation

Let
\[
H^c(\zeta)=\sum_nn^2\xi_n\eta_n+\frac\lambda2\sum_{n_1+n_3=n_2+n_4}\xi_{n_1}\eta_{n_2}\xi_{n_3}\eta_{n_4}\qquad(\zeta\in E_b).
\]
It is analytic on \(E_b\), because \(n^2\le b_n^2\). For a real pair, \(X_{H^c}(u)_n=-i\big(n^2u_n+\lambda(|u|^2u)_n\big)\); so \(u'=X_{H^c}(u)\) is the cubic equation.

**Proposition 2.** *Let \(\lambda\in\mathbb R\). There are \(r_1\in(0,1)\), \(C_1\ge1\), depending only on \(\lambda\), and equivariant analytic maps \(\Phi,\Psi:\{\zeta\in E:\|\zeta\|_1<2r_1\}\to E\) such that*

(a) *\(\|\Phi(\zeta)-\zeta\|_w\le C_1\|\zeta\|_w^3\) and \(\|\Psi(\zeta)-\zeta\|_w\le C_1\|\zeta\|_w^3\) for all \(w\in\mathcal W\), \(\zeta\in E_w\), \(\|\zeta\|_w\le r_1\); and \(\Psi(\Phi(\zeta))=\Phi(\Psi(\zeta))=\zeta\) for \(\|\zeta\|_1\le r_1\);*

(b) *\(\Phi\) and \(\Psi\) map real pairs to real pairs;*

(c) *\(\sigma(d\Phi(\zeta)\zeta',d\Phi(\zeta)\zeta'')=\sigma(\zeta',\zeta'')\) for \(\|\zeta\|_1<r_1\), \(\zeta',\zeta''\in E\);*

(d) *the function \(h:=H^c\circ\Psi\), which is analytic on \(\{\zeta\in E_b:\|\zeta\|_b<r_1\}\), contains only monomials of the form \(\prod_n(\xi_n\eta_n)^{a_n}\).*

*Proof.* For \(\lambda=0\) take \(\Phi=\Psi=\mathrm{id}\).

*Case \(\lambda>0\).* Maspero considers \(i\phi_t=-\phi_{xx}+2|\phi|^2\phi\) on \(\mathbb R/\mathbb Z\) with the coordinates \(\phi=\sum\xi_je^{-2\pi ijx}\), \(\bar\phi=\sum\eta_je^{2\pi ijx}\). In these coordinates his Hamiltonian is \(H_{NLS}=4\pi^2\sum j^2\xi_j\eta_j+\sum_{j_1+j_3=j_2+j_4}\xi_{j_1}\eta_{j_2}\xi_{j_3}\eta_{j_4}\), and his symplectic form \(\omega_0(\xi^1,\xi^2)=2\,\mathrm{Re}\sum i\xi^1_j\overline{\xi^2_j}\) is \(\sigma\) on real pairs. Let \(\Phi^M\) be his map and \(\Psi^M\) its inverse. With \(\kappa=\pi\sqrt{2\lambda}\) we have \(H^c(\zeta)=(4\pi^2\kappa^2)^{-1}H_{NLS}(\kappa\zeta)\). Put \(\Phi(\zeta)=\kappa^{-1}\Phi^M(\kappa\zeta)\), \(\Psi(\zeta)=\kappa^{-1}\Psi^M(\kappa\zeta)\).

By [M, Theorem 1.1] \(\Phi^M\) is real analytic near 0 on real pairs in \(\ell^2\), real, and canonical. By [M, Theorem 1.2] with \(p=1\), \(s=0\) and \(a\in\{0,1\}\), \(\Phi^M-1\) and \(\Psi^M-1\) are analytic from complex balls around 0 of \(E\) and of \(E_b\) to \(E\) and \(E_b\), and they are \(O(\|\zeta\|^3)\) there. This gives (b), and (c) for real \(\zeta,\zeta',\zeta''\); both sides of (c) are analytic in \(\zeta\) and complex bilinear in \(\zeta',\zeta''\), so (c) holds for complex arguments.

*Equivariance.* Let \(L(\zeta)=\sum_nl_n\xi_n\eta_n\) with \(l_n=1\) for all \(n\), or \(l_n=n\) for all \(n\). By [M, Theorem 1.1(iv)] the mass and the momentum are \(\sum|z_n|^2\) and \(\sum n|z_n|^2\) in the coordinates \(z=\Phi(u)\) (up to a factor \(2\pi\) for the momentum, see the remark below), so \(L\circ\Phi=L\) on a small ball of \(E_b\), first for real pairs and then for all pairs by analytic continuation. Let \(\zeta\) have finite support and let \(\|\zeta\|_b\) be small. By (1.2) and (c), for all \(\zeta'\in E_b\),
\[
\sigma(d\Phi(\zeta)X_L(\zeta),d\Phi(\zeta)\zeta')=\sigma(X_L(\zeta),\zeta')=dL(\zeta)[\zeta']=dL(\Phi(\zeta))[d\Phi(\zeta)\zeta']=\sigma(X_L(\Phi(\zeta)),d\Phi(\zeta)\zeta').
\]
\(d\Phi(\zeta)\) maps \(E_b\) onto \(E_b\), because \(\|d\Phi(\zeta)-1\|_{E_b\to E_b}<1\). So \(d\Phi(\zeta)X_L(\zeta)=X_L(\Phi(\zeta))\). The flow of \(X_L\) is \(R_\tau(\xi,\eta)=((e^{-i\tau l_n}\xi_n)_n,(e^{i\tau l_n}\eta_n)_n)\), it preserves the norm and the support, and \(\frac d{d\tau}\Phi(R_\tau\zeta)=X_L(\Phi(R_\tau\zeta))\), that is \(\Phi(R_\tau\zeta)=R_\tau\Phi(\zeta)\). Comparing the coefficients of the monomials (in finitely many variables) we see that \(\Phi\) is equivariant. Then \(\Psi\) is equivariant too.

*Remark on the factor \(2\pi\).* With the definition \(\int\bar\phi\,i\partial_x\phi\,dx\) in [M] the momentum is \(2\pi\sum n|z_n|^2\); the factor is missing in the printed formula, but it must be there, because \(d\Phi^M(0)=1\), so that the quadratic parts of the momentum in both coordinate systems agree. One can also deduce \(L\circ\Phi=L\) from the first statement of (iv) alone: \(L\circ\Psi\) is an analytic function \(f\) of the actions \(I_n=|z_n|^2\), its flow \(z_n\mapsto e^{-i\tau\partial f/\partial I_n}z_n\) has the period \(2\pi\) like the flow of \(L\), so \(\partial f/\partial I_n\) is an integer where \(z_n\ne0\); by continuity it is constant, equal to its value \(l_n\) at 0.

Now (a) follows from Lemma 1, applied to \(\Phi-1\) and \(\Psi-1\), whose Taylor polynomials of degree \(1\) and \(2\) vanish, if \(r_1\) is small. (d) By (a) \(h\) is analytic on the ball. By [M, Theorem 1.1(iv)] \(h(z,\bar z)\) is a function of the \(|z_n|^2\) for small real pairs, so \(h\) is invariant under \((\xi_n,\eta_n)\mapsto(e^{i\alpha_n}\xi_n,e^{-i\alpha_n}\eta_n)\) for all real \(\alpha_n\), first for real pairs and then, by analytic continuation, for all pairs in the ball. So only the monomials in (d) occur.

*Case \(\lambda<0\).* Let \(S(\xi,\eta)=(\xi,-\eta)\), and let \(\Phi_+,\Psi_+,H^c_+,h_+\) belong to \(|\lambda|\). Put \(\Phi=S\Phi_+S\), \(\Psi=S\Psi_+S\). Equivariance and (a) are clear. (c) holds, because \(\sigma(S\zeta',S\zeta'')=-\sigma(\zeta',\zeta'')\). The quartic term contains two factors \(\eta\), so \(H^c_+\circ S=-H^c\), hence \(H^c\circ\Psi=-H^c_+\circ\Psi_+\circ S=-h_+\circ S\), which gives (d). (b): since \(\Phi_+\) is real, \(\Phi_+^{(2)}(\xi,\eta)=\overline{\Phi_+^{(1)}(\bar\eta,\bar\xi)}\) for all pairs (both sides are analytic and they agree for \(\eta=\bar\xi\)); and \(\Phi_+(-\zeta)=-\Phi_+(\zeta)\), because all monomials in \(\Phi_+\) have odd degree (charge \(\pm1\)). So
\[
\Phi(u,\bar u)=\big(\Phi_+^{(1)}(u,-\bar u),-\Phi_+^{(2)}(u,-\bar u)\big),\qquad-\Phi_+^{(2)}(u,-\bar u)=-\overline{\Phi_+^{(1)}(-u,\bar u)}=\overline{\Phi_+^{(1)}(u,-\bar u)} .
\]
This is a real pair. \(\square\)

For \(k\ge1\) let \(\Phi_k(\zeta)=k\Phi(\zeta/k)\), \(\Psi_k(\zeta)=k\Psi(\zeta/k)\). They satisfy (a), (b), (c) with the same \(r_1,C_1\) for every \(k\), because \(k\,C_1\|\zeta/k\|_w^3\le C_1\|\zeta\|_w^3\). By (a) and Cauchy's estimate there is \(r_2\in(0,r_1/4]\), depending only on \(\lambda\), such that for all \(w\in\mathcal W\) and \(k\ge1\)
\[
\|d\Phi_k(\zeta)-1\|_{E_w\to E_w}\le\tfrac12\qquad(\|\zeta\|_w\le2r_2). \tag{2.1}
\]

**Lemma 3.** *Let \(w=1\) or \(w=b\), \(k\ge1\), \(\zeta\in E_w\), \(\|\zeta\|_w<r_2\), let \(F\) be a complex-valued analytic function in a neighbourhood of \(\zeta\) in \(E_w\), and suppose \(X_F(\zeta)\in E\). Then \(F\circ\Psi_k\) is analytic near \(\Phi_k(\zeta)\) in \(E_w\), and \(d\Phi_k(\zeta)[X_F(\zeta)]=X_{F\circ\Psi_k}(\Phi_k(\zeta))\) (equality of all components).*

*Proof.* By (a) \(\Psi_k\) is analytic near \(\Phi_k(\zeta)\) in \(E_w\) and maps this point to \(\zeta\). Near \(\zeta\) we have \(F=(F\circ\Psi_k)\circ\Phi_k\). So for \(\zeta'\in E_w\), by (c) and (1.2),
\[
\sigma(d\Phi_k(\zeta)X_F(\zeta),d\Phi_k(\zeta)\zeta')=\sigma(X_F(\zeta),\zeta')=dF(\zeta)[\zeta']=d(F\circ\Psi_k)(\Phi_k(\zeta))[d\Phi_k(\zeta)\zeta']=\sigma(X_{F\circ\Psi_k}(\Phi_k(\zeta)),d\Phi_k(\zeta)\zeta').
\]
By (2.1) \(d\Phi_k(\zeta)\) maps \(E_w\) onto \(E_w\). So \(d\Phi_k(\zeta)\zeta'\) can be any unit vector. \(\square\)

**Lemma 4 (frequencies).** *For every \(n\in\mathbb Z\) there is an analytic function \(\omega_n\) on \(\{\zeta\in E_b:\|\zeta\|_b<2r_2\}\), real for real pairs, which contains only monomials \(\prod_m(\xi_m\eta_m)^{a_m}\), with \(\partial h/\partial\eta_n=\omega_n\xi_n\) and*
\[
\omega_n(\zeta)=n^2+\lambda\Big(2\sum_m\xi_m\eta_m-\xi_n\eta_n\Big)+\omega_n^\ast(\zeta),\qquad|\omega_n^\ast(\zeta)|\le C_n\|\zeta\|_b^4 . \tag{2.2}
\]

*Proof.* By (d) every monomial of \(\partial h/\partial\eta_n\) contains the factor \(\xi_n\), and the quotient contains only products \(\xi_m\eta_m\). So \(\omega_n(\zeta)=\int_0^1(\partial_{\xi_n}\partial_{\eta_n}h)(\zeta|_{\xi_n\to\tau\xi_n})d\tau\) has the required properties, and it is bounded on the ball by a constant that depends on \(n\). \(\omega_n\) is real for real pairs because \(h\) is. It remains to compute the parts \(h_2\), \(h_4\) of degree 2 and 4 of \(h\). Let \(H_2=\sum n^2\xi_n\eta_n\), \(H_4=H^c-H_2\), and let \(\Phi_3\) be the part of degree 3 of \(\Phi\). From \(H^c=h\circ\Phi\) we get \(h_2=H_2\) and
\[
H_4(\zeta)=h_4(\zeta)+dH_2(\zeta)[\Phi_3(\zeta)] .
\]
Put \(\chi(\zeta)=\frac14\sigma(\Phi_3(\zeta),\zeta)\). The terms of order two in (c) give \(\sigma(d\Phi_3(\zeta)\zeta',\zeta'')+\sigma(\zeta',d\Phi_3(\zeta)\zeta'')=0\). With \(\zeta''=\zeta\) and \(d\Phi_3(\zeta)\zeta=3\Phi_3(\zeta)\) we get \(\sigma(d\Phi_3(\zeta)\zeta',\zeta)=3\sigma(\Phi_3(\zeta),\zeta')\), so \(d\chi(\zeta)[\zeta']=\sigma(\Phi_3(\zeta),\zeta')\). Let \(\zeta\) have finite support and let \(R_t\zeta=((e^{-in^2t}\xi_n),(e^{in^2t}\eta_n))\), the flow of \(X_{H_2}\). Then
\[
\frac d{dt}\chi(R_t\zeta)=\sigma(\Phi_3(R_t\zeta),X_{H_2}(R_t\zeta))=-dH_2(R_t\zeta)[\Phi_3(R_t\zeta)]=h_4(\zeta)-H_4(R_t\zeta),
\]
because \(h_4\circ R_t=h_4\) by (d). We integrate over \([0,2\pi]\), a period of \(R_t\): \(h_4(\zeta)=\frac1{2\pi}\int_0^{2\pi}H_4(R_t\zeta)dt\) is the sum of the terms of \(H_4\) with \(n_1^2+n_3^2=n_2^2+n_4^2\). With \(n_1+n_3=n_2+n_4\) this means \(\{n_1,n_3\}=\{n_2,n_4\}\). So
\[
h_4=\frac\lambda2\Big(2\big(\sum_n\xi_n\eta_n\big)^2-\sum_n(\xi_n\eta_n)^2\Big),
\]
and this gives (2.2). \(\square\)

## 3. The full equation in Birkhoff coordinates

Let \(\varphi\) be not affine. (If \(\varphi\) is affine, then \(P=0\), \(G=0\) in what follows.) Put
\[
H^c_k(\zeta)=k^2\sum_mm^2\xi_m\eta_m+\frac\lambda2\sum_{m_1+m_3=m_2+m_4}\xi_{m_1}\eta_{m_2}\xi_{m_3}\eta_{m_4}=k^4H^c(\zeta/k),
\]
\[
P(\zeta)=\sum_{j\ge q}\frac{\varphi_j}{j+1}\sum_{n_1+\dots+n_{j+1}=n_1'+\dots+n'_{j+1}}\prod_i\xi_{n_i}\prod_i\eta_{n_i'},\qquad P_k:=P\circ\Psi_k,\qquad G:=X_{P_k}.
\]
For a real pair, \(X_P(u)_n=-i\sum_{j\ge q}\varphi_j(|u|^{2j}u)_n\), so (1.1) is the equation \(U'=X_{H^c_k}(U)+X_P(U)\). For real pairs \(Z\) we write \(Z_m,\bar Z_m\) for \(\xi_m,\eta_m\), and \(G_m(Z)=-i\,\partial P_k/\partial\bar Z_m\).

**Lemma 5.** *There are \(r_3\in(0,\frac12\min(r_2,r_\varphi)]\) and \(C\ge1\), depending only on \(\varphi\), such that for all \(k\ge1\) and \(w\in\mathcal W\):*

(a) *\(G\) is analytic from \(\{\zeta\in E_w:\|\zeta\|_w<2r_3\}\) to \(E_w\), \(\|G(\zeta)\|_w\le C\|\zeta\|_w^{2q+1}\), \(\|dG(\zeta)\|_{E_w\to E_w}\le C\|\zeta\|_w^{2q}\);*

(b) *\(P_k\) is real for real pairs, \(|P_k|\le C\) for \(\|\zeta\|_1<2r_3\), \(P_k\) contains only monomials of charge 0 and momentum 0 and of degree \(\ge2q+2\), and its part of degree \(2q+2\) is the part of degree \(2q+2\) of \(P\) (the term \(j=q\));*

(c) *if \(U\in C([0,T];\ell^1_b)\) solves (1.1) and \(\|U(t)\|_b<r_3\) on \([0,T]\), then \(Z=\Phi_k(U)\) satisfies for all \(m\in\mathbb Z\)*
\[
Z_m'=-i\,\omega_{k,m}(Z)\,Z_m+G_m(Z),\qquad\omega_{k,m}(\zeta):=k^2\omega_m(\zeta/k); \tag{3.1}
\]

(d) *if \(U\in C([0,T];\ell^1)\) solves (1.1), \(\sum_mm^2|U_m(0)|<\infty\) and \(\|U(t)\|_1<r_3\) on \([0,T]\), then \(Z=\Phi_k(U)\) satisfies*
\[
|Z_m(t)|\le|Z_m(0)|+\int_0^t|G_m(Z(t'))|dt'\qquad(m\in\mathbb Z,\ 0\le t\le T). \tag{3.2}
\]

*Proof.* (a) \(\|X_P(\zeta)\|_w\le\sum_{j\ge q}|\varphi_j|\|\zeta\|_w^{2j+1}\le C\|\zeta\|_w^{2q+1}\) for \(\|\zeta\|_w\le r_\varphi\). By Lemma 3 with \(w=1\), \(F=P\), at the point \(\Psi_k(\zeta)\),
\[
G(\zeta)=d\Phi_k(\Psi_k(\zeta))\big[X_P(\Psi_k(\zeta))\big]\qquad(\|\zeta\|_1\text{ small}).
\]
If \(\zeta\in E_w\) and \(\|\zeta\|_w\) is small, then the right-hand side is in \(E_w\), it is analytic in \(\zeta\in E_w\), and the bound for \(G\) follows from Proposition 2(a) and (2.1). The bound for \(dG\) is Cauchy's estimate on balls of radius \(\|\zeta\|_w\).

(b) \(P\) is real for real pairs, contains only monomials of charge and momentum 0, and \(\Psi_k\) is real and equivariant, \(\Psi_k(\zeta)=\zeta+O(\|\zeta\|_1^3)\).

(c) \(U\) is in \(C^1([0,T];\ell^1)\), because \(\sum_mm^2|U_m|\le2\|U\|_b\). So \(Z'=d\Phi_k(U)[X_{H^c_k}(U)]+d\Phi_k(U)[X_P(U)]\). By Lemma 3 with \(w=b\), the first term is \(X_{h_k}(Z)\) with \(h_k=H^c_k\circ\Psi_k=k^4h(\cdot/k)\), and \(\partial h_k/\partial\eta_m=k^3(\partial h/\partial\eta_m)(\cdot/k)=k^2\omega_m(\cdot/k)\,\xi_m\). The second term is \(X_{P_k}(Z)\).

(d) We claim that for every sequence \(U\) with \(\|U\|_1<r_3\) and \(\sum m^2|U_m|<\infty\)
\[
\mathrm{Re}\Big(\overline{\Phi_{k,m}(U)}\;\big(d\Phi_k(U)[X_{H^c_k}(U)]\big)_m\Big)=0\qquad(m\in\mathbb Z). \tag{3.3}
\]
If \(\|U\|_b\) is small, then \((d\Phi_k(U)[X_{H^c_k}(U)])_m=-i\omega_{k,m}(Z)Z_m\) with \(Z=\Phi_k(U)\), as in (c), and (3.3) holds because \(\omega_{k,m}(Z)\) is real. Let \(\mathcal V_N\) be the space of sequences with support in \([-N,N]\). \(X_{H^c_k}\) is a polynomial map from \(\mathcal V_N\) to \(\mathcal V_{3N}\). So the left-hand side of (3.3) is a real analytic function on the convex open set \(\{U\in\mathcal V_N:\|U\|_1<r_3\}\). It vanishes near 0, so it vanishes identically. For general \(U\) let \(U^N\) be the truncations. Then \(U^N\to U\) and \(X_{H^c_k}(U^N)\to X_{H^c_k}(U)\) in \(\ell^1\), and (3.3) follows by continuity.

By 1.3 the solution in (d) has \(\sum m^2|U_m(t)|<\infty\) on \([0,T]\) and is in \(C^1([0,T];\ell^1)\). By (3.3) and Lemma 3 (\(w=1\), \(F=P\)), \(\frac d{dt}|Z_m|^2=2\,\mathrm{Re}(\bar Z_mG_m(Z))\). This implies (3.2). \(\square\)

*Uniformity in \(k\).* From (2.2) we get for \(\|\zeta\|_b<2r_2\) and all \(k\ge1\)
\[
\omega_{k,m}(\zeta)=k^2m^2+\lambda\Big(2\sum_l\xi_l\eta_l-\xi_m\eta_m\Big)+\omega_{k,m}^\ast(\zeta),\qquad|\omega_{k,m}^\ast(\zeta)|\le C_mk^{-2}\|\zeta\|_b^4 . \tag{3.4}
\]

## 4. Stability: proof of (A) and (B1)

Let \(w\in\mathcal W\) (for example \(w_n=e^{a|n|^s}\)) and \(k=1\). We may assume \(1<A\le2\). In this section \(C\) depends only on \(\varphi\). Let \(\|u_0\|_w\le\varepsilon\), where \(2\varepsilon<r_3\).

*Trigonometric polynomials.* Let \(u_0\) be a trigonometric polynomial, and let \([0,T_*)\) be the maximal interval on which the solution exists in \(\ell^1_w\) and satisfies \(\|u(t)\|_w<A\varepsilon\). For small \(\varepsilon\), \(z=\Phi(u)\) satisfies there \(\|z\|_w\le\|u\|_w+C\varepsilon^3\) and \(\|u\|_w\le\|z\|_w+C\varepsilon^3\). Lemma 5(d) applies, because \(\|u\|_1\le\|u\|_w<r_3\). We multiply (3.2) by \(w_m\) and sum. By Lemma 5(a)
\[
\|u(t)\|_w\le\|z(0)\|_w+C\int_0^t\|z\|_w^{2q+1}dt'+C\varepsilon^3\le\varepsilon+C\varepsilon^3+C\,t\,\varepsilon^{2q+1}\qquad(0\le t<T_*), \tag{4.1}
\]
and the term with \(t\) is absent if \(\varphi\) is affine. If \(\varepsilon\) is small and \(t\le c\varepsilon^{-2q}\) with \(Cc<\frac12(A-1)\), the right-hand side is at most \(A'\varepsilon\) with a constant \(A'<A\) that depends only on \(A\). So \(T_*>c\varepsilon^{-2q}\), and \(T_*=\infty\) if \(\varphi\) is affine.

*General data.* Let \(u_0\in\ell^1_w\), \(\|u_0\|_w\le\varepsilon\), and let \(u\) be the solution. On every interval \([0,T]\) with \(T\le c\varepsilon^{-2q}\) (any \(T\) if \(\varphi\) is affine) on which \(\|u(t)\|_w<r_\varphi/2\), \(u\) is the limit in \(C([0,T];\ell^1_w)\) of the solutions whose data are the truncations of \(u_0\) (section 1.3), so \(\|u(t)\|_w\le A'\varepsilon\) on \([0,T]\). Therefore the solution can be continued up to the time \(c\varepsilon^{-2q}\) (for all times) with this bound. Negative times follow, because \(\overline{u(-t)}\) is a solution too. \(\square\)

*Remark.* The proof gives (A) and (B1) for every weight \(w\in\mathcal W\), with \(c\) and \(\varepsilon_0\) independent of \(w\).

## 5. Arithmetic

**5.1 Chains.** Let \(J\ge1\), \(\xi_1,\dots,\xi_J>1\) (from now on \(\xi_j\) denotes these parameters), \(M_0=1\) and for \(1\le j\le J\)
\[
\alpha_j=\frac{M_{j-1}}{\xi_j-1},\qquad\beta_j=-\frac{M_{j-1}}{\xi_j},\qquad M_j=M_{j-1}+\alpha_j+\beta_j .
\]
Then \(|\beta_j|<\alpha_j\), \(1=M_0<M_1<\dots<M_J\) and
\[
\alpha_j\beta_j=-M_{j-1}(\alpha_j+\beta_j),\qquad M_j^2=M_{j-1}^2+\alpha_j^2+\beta_j^2 . \tag{5.1}
\]
(\(\alpha_j+\beta_j=\frac{M_{j-1}}{\xi_j(\xi_j-1)}\) gives the first relation, and \((\alpha_j+\beta_j)^2+2M_{j-1}(\alpha_j+\beta_j)=\alpha_j^2+\beta_j^2\) by the first one.) Let \(\mathcal L\) be the set of the \(2J+1\) labels \(0\), \((j,1)\), \((j,2)\), and \(f_0=0\), \(f_{(j,1)}=\alpha_j\), \(f_{(j,2)}=\beta_j\). We call \(j\) the index of \((j,1)\) and \((j,2)\). \(\alpha_j,\beta_j,M_j\) are rational functions of \(\xi_1,\dots,\xi_j\).

**Lemma 6.** *\(1,\alpha_1,\beta_1,\dots,\alpha_J,\beta_J\) are linearly independent functions. So \(M_i=1+\sum_{j\le i}(\alpha_j+\beta_j)\) is not a linear combination of the \(f_\ell\).*

*Proof.* In a non-trivial relation let \(i\) be the largest index for which \(\alpha_i\) or \(\beta_i\) has a non-zero coefficient. As a function of \(\xi_i\), \(\alpha_i\) has a pole at \(1\) and \(\beta_i\) at \(0\), and all other terms do not depend on \(\xi_i\). Contradiction. \(\square\)

**Lemma 7.** *Let \(1\le i\le J\), \(p,p'\in\mathbb Z\), and let \(Q,D\) be functions of \(\xi_1,\dots,\xi_{i-1}\) with \((Q+p\alpha_i+p'\beta_i)^2=D+p\alpha_i^2+p'\beta_i^2\) identically. Then*
\[
p,p'\in\{0,1\},\qquad p\,(Q-p'M_{i-1})=0,\qquad p'\,(Q-pM_{i-1})=0,\qquad Q^2=D .
\]

*Proof.* As functions of \(\xi_i\), \(\alpha_i\) has a simple pole at \(1\), \(\beta_i\) a simple pole at \(0\). The terms of order two at the poles give \(p^2=p\), \(p'^2=p'\). By (5.1) the rest is \(2p(Q-p'M_{i-1})\alpha_i+2p'(Q-pM_{i-1})\beta_i+Q^2-D=0\), and \(1,\alpha_i,\beta_i\) are linearly independent functions of \(\xi_i\). \(\square\)

**Lemma 8.** *Let \(e_\ell\in\mathbb Z\) (\(\ell\in\mathcal L\)).*

(a) *If \(\sum e_\ell=1\) and \((\sum e_\ell f_\ell)^2=\sum e_\ell f_\ell^2\) identically, then \(e\) is a unit vector (one \(e_\ell\) is 1, the others are 0).*

(b) *Let \(0\le j\le J\), \(\sum e_\ell=0\) and \((M_j+\sum e_\ell f_\ell)^2=M_j^2+\sum e_\ell f_\ell^2\) identically. Then there is \(i\in\{0,\dots,J\}\) with \(M_j+\sum e_\ell f_\ell=M_i\). If \(i>j\), then \(e_{(r,1)}=e_{(r,2)}=1\) for \(j<r\le i\), \(e_0=-2(i-j)\), and the other \(e_\ell\) vanish. If \(i<j\), then \(e_{(r,1)}=e_{(r,2)}=-1\) for \(i<r\le j\), \(e_0=2(j-i)\), and the other \(e_\ell\) vanish. If \(i=j\), then \(e=0\).*

*Proof.* (a) If \(e_\ell=0\) for all \(\ell\ne0\), then \(e_0=1\). Otherwise let \(i\) be the largest index with \((p,p'):=(e_{(i,1)},e_{(i,2)})\ne(0,0)\), and let \(Q,D\) be the sums of \(e_\ell f_\ell\) and \(e_\ell f_\ell^2\) over the labels of smaller index and the label 0. By Lemma 7 \(p,p'\in\{0,1\}\). If \(p=p'=1\), then \(Q=M_{i-1}\), which contradicts Lemma 6. So exactly one of them is 1, and \(Q=0\). By Lemma 6 all \(e_\ell\) of index less than \(i\) vanish, and \(e_0=0\) because of \(\sum e_\ell=1\).

(b) *Case 1: \((e_{(i,1)},e_{(i,2)})\ne(0,0)\) for some \(i>j\).* Take the largest such \(i\). \(M_j\) does not depend on \(\xi_i\), so Lemma 7 applies with \(Q=M_j+\sum'e_\ell f_\ell\) and \(D=M_j^2+\sum'e_\ell f_\ell^2\) (sums over the labels of index less than \(i\)). If only one of \(p,p'\) is 1, then \(Q=0\), which contradicts Lemma 6. So \(p=p'=1\), \(Q=M_{i-1}\), that is \(\sum'e_\ell f_\ell=\sum_{j<r<i}(\alpha_r+\beta_r)\). By Lemma 6 \(e_{(r,1)}=e_{(r,2)}=1\) for \(j<r<i\) and \(e_\ell=0\) for the labels of index \(1,\dots,j\). \(\sum e_\ell=0\) gives \(e_0\).

*Case 2: \(e_\ell=0\) for all labels of index greater than \(j\).* Induction on \(j\). For \(j=0\) all \(e_\ell\) with \(\ell\ne0\) vanish, so \(e=0\) and \(i=0\). Let \(j\ge1\) and \((p,p')=(e_{(j,1)},e_{(j,2)})\). By (5.1) the identity is
\[
\big(Q+(1+p)\alpha_j+(1+p')\beta_j\big)^2=D+(1+p)\alpha_j^2+(1+p')\beta_j^2,\qquad Q=M_{j-1}+\sum{}'e_\ell f_\ell,\quad D=M_{j-1}^2+\sum{}'e_\ell f_\ell^2,
\]
with sums over the labels of index less than \(j\). By Lemma 7 \(1+p,1+p'\in\{0,1\}\). If both are 1, then \(Q=M_{j-1}\), \(\sum'e_\ell f_\ell=0\), and \(e=0\) by Lemma 6 and \(\sum e_\ell=0\); so \(i=j\). If exactly one is 1, then \(Q=0\), which contradicts Lemma 6. If both are 0, then \(p=p'=-1\) and \(Q^2=D\). This is the identity for \(j-1\) and the integers \(e'_\ell=e_\ell\) (index \(1,\dots,j-1\)), \(e'_0=e_0-2\), \(e'_\ell=0\) (index \(\ge j\)), whose sum is 0; the change of \(e_0\) plays no role in the identity because \(f_0=0\). By induction there is \(i\le j-1\) such that \(e'\) has the form in (b) for \((j-1,i)\) (Case 2 applies to \(e'\)). So \(e\) has the form in (b) for \((j,i)\), and \(M_j+\sum e_\ell f_\ell=M_{j-1}+\sum e'_\ell f_\ell=M_i\). \(\square\)

**5.2 Integer modes.** Let the \(\xi_j\) be rational, and let \(\mathsf D\ge1\) be an integer such that all \(x_\ell:=\mathsf Df_\ell\) and \(m_j:=\mathsf DM_j\) are integers. Put \(X=\{x_\ell:\ell\in\mathcal L\}\) (the low modes) and \(L_0=\max_j\alpha_j=\max_\ell|f_\ell|\). By (5.1), for \(1\le r\le J\)
\[
m_r+2x_0=m_{r-1}+x_{(r,1)}+x_{(r,2)},\qquad m_r^2+2x_0^2=m_{r-1}^2+x_{(r,1)}^2+x_{(r,2)}^2\qquad(x_0=0). \tag{5.2}
\]
A *relation of length \(l\)* is a pair of \(l\)-tuples \((n_1,\dots,n_l;n_1',\dots,n_l')\) of integers (the left and the right entries) with \(\sum n_i=\sum n_i'\) and \(\sum n_i^2=\sum n_i'^2\).

**Lemma 9.** *There are finitely many polynomials in \((\xi_1,\dots,\xi_J)\), none of them identically zero, such that the following holds for all rational \(\xi_1,\dots,\xi_J>1\) with*
\[
(q+1)L_0^2<1 \tag{5.3}
\]
*at which none of these polynomials vanishes. The \(x_\ell\) are pairwise different, and \(m_0,\dots,m_J\notin X\). Moreover:*

(R0) *\(m_J\ne\sum_\ell e_\ell x_\ell\) for all integers \(e_\ell\) with \(\sum e_\ell=1\), \(\sum|e_\ell|\le2q+1\).*

(R1) *If in a relation of length \(l\le2q\) at most one of the \(2l\) entries is not in \(X\), then all entries are in \(X\), and the right entries are a permutation of the left ones.*

(R2) *Suppose that in a relation of length \(q+1\) exactly two entries are not in \(X\), and that one of these two is \(m_j\), at the right. Then the other one is at the left, and it is \(m_i\) for some \(i\in\{0,\dots,J\}\) with \(2|i-j|\le q\). There is a multiset \(\mathcal C\) of \(q-2|i-j|\) elements of \(X\) such that the \(q\) other left entries and the \(q\) other right entries are, as multisets,*
\[
\begin{aligned}
i<j:&\quad\{x_{(r,1)},x_{(r,2)}:i<r\le j\}\cup\mathcal C\ \text{ (left)},&&\{x_0\ (2(j-i)\text{ times})\}\cup\mathcal C\ \text{ (right)},\\
i>j:&\quad\{x_0\ (2(i-j)\text{ times})\}\cup\mathcal C\ \text{ (left)},&&\{x_{(r,1)},x_{(r,2)}:j<r\le i\}\cup\mathcal C\ \text{ (right)},\\
i=j:&\quad\mathcal C\ \text{ (left)},&&\mathcal C\ \text{ (right)} .
\end{aligned}
\]
*Conversely, all these are relations of length \(q+1\).*

*Proof.* The functions below are quotients of polynomials in \((\xi_j)\) with denominators that do not vanish for \(\xi_j>1\); "we put a function on the list" means its numerator.

We put on the list the functions \(f_\ell-f_{\ell'}\) (\(\ell\ne\ell'\)) and the functions \(M_J-\sum e_\ell f_\ell\) with \(e\) as in (R0). They are not identically zero by Lemma 6. \(m_j\notin X\), because \(|f_\ell|\le L_0<1\le M_j\).

(R1) By symmetry let the entry which is perhaps not in \(X\) be \(n_l'\). Let \(e_\ell\) be the number of left entries equal to \(x_\ell\) minus the number of entries equal to \(x_\ell\) among \(n_1',\dots,n_{l-1}'\). Then \(\sum e_\ell=1\), \(\sum|e_\ell|\le2l-1\le4q-1\), \(n_l'=\mathsf D\sum e_\ell f_\ell\), \(n_l'^2=\mathsf D^2\sum e_\ell f_\ell^2\). So the function \((\sum e_\ell f_\ell)^2-\sum e_\ell f_\ell^2\) vanishes at our point. We put all functions of this form (\(\sum e_\ell=1\), \(\sum|e_\ell|\le4q-1\)) which are not identically zero on the list. So the function is identically zero, and by Lemma 8(a) \(e\) is a unit vector, \(e_{\ell_*}=1\). Then \(n_l'=x_{\ell_*}\in X\), and every \(x_\ell\) occurs equally often at the left and at the right.

(R2) If the second entry \(n'\notin X\) were at the right, then \(m_j^2\le m_j^2+n'^2\le\sum n_i^2\le(q+1)\mathsf D^2L_0^2<\mathsf D^2\le m_j^2\) by (5.3), a contradiction. So it is at the left. Let \(e_\ell\) be the number of the \(q\) other right entries equal to \(x_\ell\) minus the number of the \(q\) other left entries equal to \(x_\ell\). Then \(\sum e_\ell=0\), \(\sum|e_\ell|\le2q\), \(n'=\mathsf D(M_j+\sum e_\ell f_\ell)\) and \(n'^2=\mathsf D^2(M_j^2+\sum e_\ell f_\ell^2)\). We put on the list all functions \((M_j+\sum e_\ell f_\ell)^2-M_j^2-\sum e_\ell f_\ell^2\) with \(\sum e_\ell=0\), \(\sum|e_\ell|\le2q\), \(0\le j\le J\), which are not identically zero. So Lemma 8(b) applies, \(n'=m_i\), and \(e\) is known. The common part of the two multisets is \(\mathcal C\), and its number of elements is \(q-\sum\max(e_\ell,0)=q-2|i-j|\ge0\). The converse follows from (5.2). \(\square\)

## 6. Transfer along the chain

Fix \(J\) and a rational point as in Lemma 9, and \(\mathsf D\), \(X\), \(m_0,\dots,m_J\).

**Proposition 10.** *Let \(\varphi\) be not affine. There are \(\tau_0,c_1,\varrho\in(0,1)\) and \(C_2\ge1\), depending only on \(\varphi\) and the chosen point, such that the following holds for all integers \(k\ge1\) and all \(\rho,\eta>0\) with*
\[
\rho\le\varrho,\qquad\rho^{2q+1}\le\varrho\,\eta,\qquad\eta\le\varrho\,\rho^q . \tag{6.1}
\]
*There is a finitely supported sequence \(Z^0\) with*
\[
0<Z^0_x\le2\rho\ (x\in X),\qquad Z^0_{m_0}=\eta,\qquad Z^0_m=0\ \text{ for all other }m, \tag{6.2}
\]
*such that the solution \(U\) of (1.1) with \(U(0)=\Psi_k(Z^0)\) exists on \([0,T]\), \(T=\tau_0\rho^{-2q}\), satisfies \(\|U(t)\|_b\le C_2\rho\) there, and \(|U_{m_J}(T)|\ge c_1\eta\).*

*If \(\lambda=\varphi'(0)=0\), the same holds if (6.1) is replaced by the weaker condition*
\[
\rho\le\varrho,\qquad\rho^{2q+1}\le\varrho\,\eta,\qquad\eta\le\varrho\,\rho . \tag{6.1'}
\]

**Proof.** *Conventions.* \(C\) depends only on \(\varphi\) and the chosen point (so also on \(J,\mathsf D,X\)), not on \(k,\rho,\eta,\tau_0\in(0,1)\) and \(t\). \(o(1)\) denotes a quantity that tends to 0 when \(\rho\), \(\rho^{2q+1}/\eta\) and \(\eta/\rho^q\) (if \(\lambda=0\): \(\rho\), \(\rho^{2q+1}/\eta\) and \(\eta/\rho\)) tend to 0, for fixed \(\tau_0\), uniformly in \(k\ge1\) and \(t\in[0,T]\). In both cases \(\eta/\rho=o(1)\), and we may assume \(\rho^{2q+1}\le\eta\le\rho\). The stronger condition \(\eta\le\varrho\rho^q\) is used only once, in (6.10).

**6.1 The matrix \(\mathcal A\) and the choice of \(\tau_0\).** For \(0\le i,j\le J\) and a vector \(I=(I_x)_{x\in X}\) put
\[
s_{ji}(I)=(q+1)\sum_{\mathcal C}N_{\mathrm l}(\mathcal C)\,N_{\mathrm r}(\mathcal C)\prod_{x\in\mathcal C}I_x\quad\text{if }2|i-j|\le q,\qquad s_{ji}=0\quad\text{if }2|i-j|>q,
\]
where \(\mathcal C\) runs through the multisets of \(q-2|i-j|\) elements of \(X\), and \(N_{\mathrm l}(\mathcal C)\), \(N_{\mathrm r}(\mathcal C)\ge1\) are the numbers of different orderings of the left and of the right multiset in (R2). Let \(a_{ji}=s_{ji}(1,\dots,1)\) and \(\mathcal A=(a_{ji})_{0\le i,j\le J}\). This is a symmetric matrix with entries \(\ge0\), and \(a_{j,j\pm1}>0\), because \(q\ge2\). So \((\mathcal A^J)_{J0}>0\), and the entire function \(\tau\mapsto[\exp(-i\mu\tau\mathcal A)]_{J0}\) is not identically zero: its derivative of order \(J\) at \(0\) is \((-i\mu)^J(\mathcal A^J)_{J0}\ne0\). So we can choose \(\tau_0\) as small as we like with
\[
c_*:=\big|[\exp(-i\mu\tau_0\mathcal A)]_{J0}\big|>0 .
\]

**6.2 The data and the a priori bound.** \(Z^0\) is given by (6.2) with \(Z^0_x=\sqrt{I^0_x}\), where \(I^0_x=\rho^2(1+\nu_x)\), \(\nu_x=O(\rho^2)\), will be chosen in 6.5. Then \(\|Z^0\|_b\le C\rho\). Let \(U(0)=\Psi_k(Z^0)\). By Proposition 2 \(\Phi_k(U(0))=Z^0\) and \(\|U(0)\|_b\le2\|Z^0\|_b\). Put \(Z=\Phi_k(U)\). As in section 4, (3.2) and Lemma 5(a) with \(w=b\) give \(\|Z(t)\|_b\le\|Z^0\|_b+C\int_0^t\|Z\|_b^{2q+1}dt'\), so \(U\) exists on \([0,T]\) and
\[
\|U(t)\|_b+\|Z(t)\|_b\le C\rho\qquad(0\le t\le T),
\]
if \(\tau_0\) is smaller than a constant that depends only on \(\varphi\) and the chosen point, and \(\rho\) is small. *We fix \(\tau_0\) now*, with this property and \(c_*>0\).

By Lemma 5(c) the equations (3.1) hold. Put
\[
\Theta_m(t)=\int_0^t\omega_{k,m}(Z(t'))dt',\qquad Y_m=e^{i\Theta_m}Z_m,\qquad Y_m'=e^{i\Theta_m}G_m(Z). \tag{6.3}
\]
By Lemma 5(a) \(Y\in C^1([0,T];\ell^1_b)\) and \(\|Y'\|_b\le C\rho^{2q+1}\). Let
\[
Z_X=(Z_x)_{x\in X},\qquad Z_{\mathrm{out}}=(Z_m)_{m\notin X},\qquad y(t)=\sum_{m\notin X}b_m|Z_m(t)| .
\]
We call the indices \(m\notin X\) *outside*.

**6.3 Non-resonant monomials.** Let \(\mathfrak m(Z)=\prod_{i\le l}Z_{n_i}\prod_{i\le l}\bar Z_{n_i'}\) be a monomial of momentum 0. Then \(\mathfrak m(Z)=e^{i\Theta_{\mathfrak m}}\mathfrak m(Y)\) with \(\Theta_{\mathfrak m}=\sum_i\Theta_{n_i'}-\sum_i\Theta_{n_i}\), and by (3.4)
\[
\Theta_{\mathfrak m}'=k^2\Omega+O(\rho^2),\qquad\Omega=\sum n_i'^2-\sum n_i^2\in\mathbb Z .
\]
\(\mathfrak m\) is called resonant if \(\Omega=0\), that is, if \((n_i;n_i')\) is a relation. \(\omega_{k,m}(Z)=\omega_{k,m}(Y)\), because it contains only the products \(|Z_n|^2=|Y_n|^2\); so by (3.4), Cauchy's estimate and \(\|Y'\|_b\le C\rho^{2q+1}\) we have \(|\Theta_{\mathfrak m}''|\le C\rho^{2q+2}\). The constants here depend on the \(n_i,n_i'\), but below only finitely many monomials occur, and they depend only on \(q\) and the chosen point. If \(\Omega\ne0\), then \(|\Theta_{\mathfrak m}'|\ge\frac12\) for small \(\rho\), and integration by parts gives for every \(C^1\) function \(f\)
\[
\Big|\int_0^te^{i\Theta_{\mathfrak m}}f\,dt'\Big|\le C\big(\sup|f|+T\sup|f'|\big), \tag{6.4}
\]
because \(T\sup|\Theta''_{\mathfrak m}|\le C\).

We write \(P_k=\sum_{l\ge q+1}P_{k,2l}\) (homogeneous parts), and we split each part according to the number of outside factors (counted with multiplicity) in the monomials. By Lemma 5(b) and Cauchy's estimates the coefficients of all monomials of a given degree are bounded uniformly in \(k\). By momentum conservation, for given \(l\) there are only finitely many monomials in \(P_{k,2l}\) with no or one outside factor, and for given \(l\) and \(m\) only finitely many with two outside factors of which one is \(\bar Z_m\). By (R1):

(6.5) *a monomial of degree \(2l\le4q\) with exactly one outside factor is not resonant; a resonant monomial of degree \(2l\le4q\) without outside factors is a product of factors \(|Z_x|^2\), \(x\in X\).*

**6.4 The outside modes and the actions of the low modes.** *Claim:*
\[
y(t)\le C\eta,\qquad|I_x(t)-I_x(0)|\le C(\rho^{2q+2}+\eta^2)\quad(x\in X),\qquad I_x:=|Z_x|^2 . \tag{6.6}
\]

*The first bound.* For \(m\notin X\) we write \(G_m(Z)=G_m(Z_X)+(G_m(Z)-G_m(Z_X))\). By Lemma 5(a) \(\sum_mb_m|G_m(Z)-G_m(Z_X)|\le C\rho^{2q}y\). The parts of degree \(\ge4q+1\) of \(G(Z_X)\) have \(\|\cdot\|_b\le C\rho^{4q+1}\), and \(T\rho^{4q+1}\le\rho^{2q+1}\). The parts of degree \(2l-1\le4q-1\) of \(G_m(Z_X)=-i\,\partial P_k/\partial\bar Z_m\) are finite sums, over finitely many \(m\), of terms \(c\,\mathfrak m'(Z_X)\), where \(\bar Z_m\mathfrak m'\) is a monomial of \(P_k\) with exactly one outside factor. By (6.5) it is not resonant, and \(e^{i\Theta_m}\mathfrak m'(Z)=e^{i\Theta_{\mathfrak m}}\mathfrak m'(Y)\) with \(\mathfrak m=\bar Z_m\mathfrak m'\). We apply (6.4) with \(f=\mathfrak m'(Y)\): \(|f|\le C\rho^{2l-1}\), \(|f'|\le C\rho^{2l-2}\rho^{2q+1}\), so the integral is at most \(C\rho^{2l-1}\le C\rho^{2q+1}\). Therefore
\[
\sum_{m\notin X}b_m\sup_{t\le T}\Big|\int_0^te^{i\Theta_m}G_m(Z_X)dt'\Big|\le C\rho^{2q+1}, \tag{6.7}
\]
and \(y(t)\le b_{m_0}\eta+C\rho^{2q+1}+C\rho^{2q}\int_0^ty\,dt'\). Since \(\rho^{2q}T=\tau_0\le1\) and \(\rho^{2q+1}\le\eta\), Gronwall's inequality gives \(y\le C\eta\). It also follows that
\[
|Y_m'|\le|G_m(Z)|\le C\rho^{2q+1}\qquad(m\in\mathbb Z).
\]

*The second bound.* For \(x\in X\), \(I_x'=2\,\mathrm{Re}(\bar Z_xG_x(Z))=2\,\mathrm{Im}(\bar Z_x\,\partial P_k/\partial\bar Z_x)\). For a monomial \(\mathfrak m\), \(\bar Z_x\partial\mathfrak m/\partial\bar Z_x\) is an integer multiple of \(\mathfrak m\). We consider the monomials of \(P_k\).

- *Degree \(\le4q\), no outside factor, resonant.* By (6.5) they are products of \(|Z_x|^2\), and their coefficients are real because \(P_k\) is real. So they contribute 0 to \(I_x'\).
- *Degree \(2l\le4q\), no outside factor, not resonant.* By (6.4) with \(f=\mathfrak m(Y)\) the contribution to \(I_x(t)-I_x(0)\) is at most \(C(\rho^{2l}+T\rho^{2l-1}\rho^{2q+1})\le C\rho^{2q+2}\).
- *Degree \(2l\le4q\), exactly one outside factor.* They are not resonant. \(|f|\le C\rho^{2l-1}\eta\) and \(|f'|\le C(\rho^{2l-2}\rho^{2q+1}\eta+\rho^{2l-1}\rho^{2q+1})\le C\rho^{4q+2}\), so the contribution is at most \(C\rho^{2q+2}\).
- *At least two outside factors, all degrees.* The sum of these terms of \(\bar Z_x\partial P_k/\partial\bar Z_x\) is at most \(C\rho^{2q}y^2\) by Lemma 5(a) and Cauchy's estimates, so the contribution is at most \(C\eta^2\).
- *Degree \(>4q\), at most one outside factor.* At most \(CT\rho^{4q+2}\le C\rho^{2q+2}\).

This proves (6.6). In particular \(I_x(t)=\rho^2(1+o(1))\) on \([0,T]\), because \(I_x(0)=\rho^2(1+O(\rho^2))\).

**6.5 Tuning.** For \(1\le r\le J\) let
\[
\mathcal F_r(\zeta)=\omega_{k,m_r}(\zeta)-\omega_{k,m_{r-1}}(\zeta)+2\omega_{k,x_0}(\zeta)-\omega_{k,x_{(r,1)}}(\zeta)-\omega_{k,x_{(r,2)}}(\zeta).
\]
By (5.2) the terms \(k^2m^2\) cancel. For \(\zeta\) with support in \(X\), \(\mathcal F_r\) is a convergent power series \(F_{k,r}(I)\) in the products \(I_x=\xi_x\eta_x\), \(x\in X\), and by (3.4)
\[
F_{k,r}(I)=\lambda\big(I_{(r,1)}+I_{(r,2)}-2I_0\big)+E_{k,r}(I),\qquad E_{k,r}(I)=k^2E_{1,r}(I/k^2),\qquad|E_{k,r}(I)|\le C|I|^2,\quad|dE_{k,r}(I)|\le C|I| \tag{6.8}
\]
for small \(|I|\), uniformly in \(k\) (here \(I_0=I_{x_0}\), \(I_{(r,i)}=I_{x_{(r,i)}}\)). Moreover
\[
|\mathcal F_r(Z)-\mathcal F_r(Z_X)|\le Cy^2 , \tag{6.9}
\]
because \(\tau\mapsto\mathcal F_r(Z_X+\tau Z_{\mathrm{out}})\) is bounded and analytic for \(|\tau|\le c/y\) and even (only products \(\xi_m\eta_m\) occur).

*Choice of \(\nu\).* If \(\lambda=0\), then \(\omega_{k,m}=k^2m^2\) and \(\mathcal F_r=0\), and we take \(\nu=0\). Let \(\lambda\ne0\). We take \(\nu_x=0\) for \(x=x_0\) and \(x=x_{(r,2)}\), and look for \(\nu_{(r,1)}\), \(1\le r\le J\), with \(F_{k,r}(I^0)=0\) for \(1\le r\le J\), that is
\[
\nu_{(r,1)}=-\frac1{\lambda\rho^2}\,E_{k,r}\big((\rho^2(1+\nu_x))_{x\in X}\big)\qquad(1\le r\le J).
\]
By (6.8) for small \(\rho\) the right-hand side maps the ball \(\max|\nu_{(r,1)}|\le C\rho^2\) of \(\mathbb R^J\) (with a suitable \(C\)) into itself and is a contraction there with constant \(C\rho^2\). So there is a solution, and \(\nu=O(\rho^2)\).

(The numbers \(E_{k,r}(I)\) are real for real \(I\), because the coefficients of \(h\) are real.)

*Consequence.* Let \(\lambda\ne0\). By (6.9), (6.8), \(F_{k,r}(I(0))=0\) and (6.6), \(|\mathcal F_r(Z(t))|\le C(\rho^{2q+2}+\eta^2)\), so
\[
\int_0^T|\mathcal F_r(Z(t))|\,dt\le C(\rho^2+\eta^2\rho^{-2q})=o(1)\qquad(1\le r\le J). \tag{6.10}
\]
If \(\lambda=0\), the integral is 0.

**6.6 The phases of the low modes.** *Claim:* there is a number \(\kappa_1\), depending only on \(q\) and \(J\), with
\[
Y_x(t)=\rho\,e^{-i\mu\kappa_1\rho^{2q}t}(1+o(1))\qquad(x\in X,\ 0\le t\le T). \tag{6.11}
\]
We have \(Y_x'=-ie^{i\Theta_x}\partial P_k/\partial\bar Z_x\). By (6.5) the sum of the resonant monomials of \(P_k\) of degree \(\le4q\) without outside factor is a real polynomial \(\mathcal Q(I)\), \(I=(I_x)_{x\in X}\), whose coefficients are bounded uniformly in \(k\). By Lemma 5(b) its part of lowest degree, \(q+1\) in \(I\), does not depend on \(k\) and is
\[
\mathcal Q_{q+1}(I)=\frac\mu{q+1}\sum_{|a|=q+1}\Big(\frac{(q+1)!}{a!}\Big)^2I^a,
\]
a symmetric function of the \(I_x\). So \(\partial\mathcal Q_{q+1}/\partial I_x\) at \(I=(\rho^2,\dots,\rho^2)\) is the same number \(\mu\kappa_1\rho^{2q}\) for all \(x\in X\), and since \(I_x(t)=\rho^2(1+o(1))\) we get \(\partial\mathcal Q/\partial I_x(I(t))=\mu\kappa_1\rho^{2q}+\rho^{2q}o(1)\). The contribution of \(\mathcal Q\) to \(Y_x'\) is \(-i(\partial\mathcal Q/\partial I_x)Y_x\). We consider \(e^{i\mu\kappa_1\rho^{2q}t}Y_x\) and integrate the other terms of its derivative:

- non-resonant monomials of degree \(2l\le4q\) without outside factor: by (6.4), with \(f=e^{i\mu\kappa_1\rho^{2q}t}\,\partial\mathfrak m/\partial\bar Z_x(Y)\), at most \(C(\rho^{2l-1}+T(\rho^{2l-2}\rho^{2q+1}+\rho^{2q}\rho^{2l-1}))\le C\rho^{2q+1}\);
- all monomials with at least one outside factor: at most \(CT\rho^{2q}y\le C\eta\) (Lemma 5(a));
- monomials of degree \(>4q\) without outside factor: at most \(CT\rho^{4q+1}\le C\rho^{2q+1}\).

So \(e^{i\mu\kappa_1\rho^{2q}t}Y_x(t)=Y_x(0)+\rho\,o(1)\), and \(Y_x(0)=\sqrt{I_x(0)}=\rho(1+O(\rho^2))\).

**6.7 The chain.** Put \(V_j=Y_{m_j}\), \(0\le j\le J\). Then \(V_j(0)=\eta\delta_{j0}\), \(|V_j|\le C\eta\), \(V_j'=-ie^{i\Theta_{m_j}}\partial P_k/\partial\bar Z_{m_j}\). We integrate and consider the monomials of \(P_k\) which contain \(\bar Z_{m_j}\), according to the number of their outside factors.

- *One outside factor (this is \(\bar Z_{m_j}\)):* at most \(C\rho^{2q+1}=\eta\,o(1)\) by (6.7).
- *At least three outside factors:* at most \(CT\rho^{2q-1}y^2\le C\eta^2/\rho=\eta\,o(1)\).
- *Two outside factors, degree \(\ge2q+4\):* at most \(CT\rho^{2q+2}y\le C\rho^2\eta=\eta\,o(1)\).
- *Two outside factors, degree \(2q+2\), not resonant:* these are finitely many monomials \(\mathfrak m\) of \(P\). (6.4) with \(f=\partial\mathfrak m/\partial\bar Z_{m_j}(Y)\), \(|f|\le C\rho^{2q}\eta\), \(|f'|\le C(\rho^{2q-1}\rho^{2q+1}\eta+\rho^{2q}\rho^{2q+1})\), gives at most \(C(\rho^{2q}\eta+\rho^{2q+1})=\eta\,o(1)\). (If \(\mathfrak m\) contains \(\bar Z_{m_j}^2\), then \(f\) contains the factor \(2\bar Y_{m_j}\), and nothing changes.)
- *Two outside factors, degree \(2q+2\), resonant.* By Lemma 5(b) the part of degree \(2q+1\) of \(\partial P_k/\partial\bar Z_{m_j}\) is
\[
\mu\sum_{n_1+\dots+n_{q+1}=m_j+n_1'+\dots+n_q'}Z_{n_1}\cdots Z_{n_{q+1}}\bar Z_{n_1'}\cdots\bar Z_{n_q'} .
\]
By (R2) the resonant terms with exactly one factor outside have this factor among the \(Z_{n_i}\) (there are \(q+1\) places for it), it is \(Z_{m_i}\) with \(2|i-j|\le q\), and the sum of these terms is
\[
\mu\sum_{i=0}^J\mathcal G_{ji}(Z)\,s_{ji}(I)\,Z_{m_i},\qquad\mathcal G_{ji}(Z)=\prod_{r=i+1}^jZ_{x_{(r,1)}}Z_{x_{(r,2)}}\bar Z_{x_0}^{\,2}\ (i<j),\quad\mathcal G_{jj}=1,\quad\mathcal G_{ji}=\overline{\mathcal G_{ij}}\ (i>j).
\]

Let \(i<j\). By the definition of \(\mathcal F_r\)
\[
\Theta_{m_j}-\Theta_{m_i}-\sum_{r=i+1}^j\big(\Theta_{x_{(r,1)}}+\Theta_{x_{(r,2)}}-2\Theta_{x_0}\big)=\int_0^t\sum_{r=i+1}^j\mathcal F_r(Z)\,dt'=o(1)
\]
by (6.10). So \(e^{i\Theta_{m_j}}\mathcal G_{ji}(Z)Z_{m_i}=(1+o(1))\,\mathcal G_{ji}(Y)V_i\), and by (6.11) \(\mathcal G_{ji}(Y)=\rho^{4(j-i)}(1+o(1))\): for every \(r\) there are two factors \(Y\) and two factors \(\bar Y\), so the common phases cancel. The same holds for \(i>j\). Since \(I_x=\rho^2(1+o(1))\) and \(s_{ji}\) is homogeneous of degree \(q-2|i-j|\), \(s_{ji}(I)=\rho^{2q-4|i-j|}(a_{ji}+o(1))\). Altogether, for \(0\le j\le J\) and \(0\le t\le T\)
\[
V_j(t)=\eta\,\delta_{j0}-i\mu\rho^{2q}\int_0^t\sum_{i=0}^J(a_{ji}+o(1))V_i(t')\,dt'+\eta\,o(1). \tag{6.12}
\]
Let \(W(t)=\eta\exp(-i\mu\rho^{2q}t\mathcal A)\mathbf e_0\), which solves (6.12) without the terms \(o(1)\). Since \(|V|\le C\eta\) and \(\rho^{2q}T=\tau_0\), Gronwall's inequality gives \(|V-W|\le\eta\,o(1)\) on \([0,T]\). So
\[
|Z_{m_J}(T)|=|V_J(T)|\ge(c_*-o(1))\,\eta . \tag{6.13}
\]

**6.8 Back to \(U\).** \(U_{m_J}(T)=Z_{m_J}(T)+(\Psi_k-1)_{m_J}(Z(T))\). The first half of \(\Psi_k-1\) contains only monomials of charge 1 and odd degree \(\ge3\). A monomial of \((\Psi_k)_{m_J}\) of degree \(d\) with all factors in \(X\) gives \(m_J=\sum e_\ell x_\ell\) with \(\sum e_\ell=1\), \(\sum|e_\ell|\le d\). By (R0) there is none with \(d\le2q+1\), and those with \(d\ge2q+3\) contribute at most \(C\rho^{2q+3}\le C\rho^2\eta\). The monomials with at least one outside factor contribute at most \(C\rho^2y\le C\rho^2\eta\). So \(|U_{m_J}(T)|\ge(c_*-o(1))\eta\), and this is at least \(c_1\eta\) with \(c_1=\min(\frac12c_*,\frac12)\), if \(\varrho\) in (6.1) is small enough. \(\square\)

## 7. Proof of (B2), (B3) and the Corollary

Let \(\varphi\) be not affine, \(a>0\), \(0<s\le1\), \(\vartheta\in(0,1)\), \(B>0\), \(\delta>0\).

**7.1 The chain.** For a number \(r>1\) consider \(\xi_j=1+rM_{j-1}\), \(j=1,2,\dots\) Then \(\alpha_j=\frac1r\) for all \(j\), and
\[
M_j-M_{j-1}=\frac{M_{j-1}}{\xi_j(\xi_j-1)}=\frac1{r(1+rM_{j-1})}\ge\frac1{r(1+r)M_{j-1}},\qquad M_J^2\ge1+\frac{2J}{r(1+r)} .
\]
Put \(\gamma=1-qL_0^s\). At this point \(L_0=\frac1r\). First we fix \(r\) so large that
\[
(q+1)L_0^2<1,\qquad\gamma>\tfrac12,\qquad\frac{q(2q-1)L_0^s}\gamma<\delta . \tag{7.1}
\]
Then we fix \(J\) so large that
\[
\vartheta M_J^s>B+3 . \tag{7.2}
\]
These are finitely many strict inequalities between continuous functions of \((\xi_1,\dots,\xi_J)\). So they hold in a neighbourhood of the point, and since the zero set of a non-zero polynomial has no interior points, there is a rational point in this neighbourhood at which none of the polynomials of Lemma 9 vanishes. We fix this point, \(\mathsf D\), \(X\), \(m_j\), and the constants of Proposition 10. All this is independent of \(\varepsilon\).

**7.2 The data.** For \(k\ge1\) let \(W_m=e^{a(k|m|)^s}\), so \(W=w^{(k)}\in\mathcal W\) for \(w_n=e^{a|n|^s}\), and put \(\kappa=k\mathsf D\). For \(x\in X\) we have \(W_x\le E:=e^{a\kappa^sL_0^s}\), and \(W_{m_0}=e^{a\kappa^s}\), \(W_{m_J}=e^{a\kappa^sM_J^s}\). Let
\[
C_3=8J+6,\qquad\rho=\frac\varepsilon{C_3E},\qquad\eta=\frac\varepsilon{C_3e^{a\kappa^s}},
\]
and let \(k=k(\varepsilon)\) be the least integer \(\ge1\) with \(a\kappa^s\gamma\ge(q-\frac12)\log\frac1\varepsilon\). Since \(k^s-(k-1)^s\le1\), we have for small \(\varepsilon\)
\[
\varepsilon^{-(q-\frac12)}\le e^{a\kappa^s\gamma}\le C'\varepsilon^{-(q-\frac12)},\qquad C'=e^{a\mathsf D^s\gamma} . \tag{7.3}
\]
*The conditions (6.1).* \(\rho\le\varepsilon\). By (7.3)
\[
\frac\eta{\rho^q}=C_3^{q-1}\varepsilon^{1-q}e^{-a\kappa^s\gamma}\le C_3^{q-1}\varepsilon^{1/2},
\]
\[
\frac{\rho^{2q+1}}\eta=C_3^{-2q}\varepsilon^{2q}e^{a\kappa^s(1-(2q+1)L_0^s)}\le\varepsilon^{2q}\big(e^{a\kappa^s\gamma}\big)^{1/\gamma}\le C'^{1/\gamma}\varepsilon^{2q-(q-\frac12)/\gamma}\le C'^{1/\gamma}\varepsilon,
\]
because \(\gamma>\frac12\). So (6.1) holds for small \(\varepsilon\). Let \(Z^0\), \(U\) be as in Proposition 10. By (6.2)
\[
\|Z^0\|_W\le(2J+1)\,2\rho E+\eta W_{m_0}\le\frac{4J+3}{C_3}\varepsilon=\frac\varepsilon2 ,
\]
so \(\|U(0)\|_W\le\frac\varepsilon2+C_1\varepsilon^3\le\varepsilon\) for small \(\varepsilon\) by Proposition 2(a) for \(\Psi_k\) and the weight \(W\). The function \(u(t,x)=U(t,kx)\) solves (NLS) on \([0,T]\), \(T=\tau_0\rho^{-2q}\), and \(\|u(0)\|_{a,s,1}=\|U(0)\|_W\le\varepsilon\). Moreover \(\sum_n|u_n(t)|=\|U(t)\|_1\le C_2\rho=C_2\varepsilon/(C_3E)\le\frac\varepsilon2\) for small \(\varepsilon\), because \(E\to\infty\) as \(\varepsilon\to0\) (\(k\to\infty\), \(L_0>0\)).

**7.3 Time and growth.** By (7.3)
\[
T=\tau_0\rho^{-2q}=\tau_0C_3^{2q}\varepsilon^{-2q}\big(e^{a\kappa^s\gamma}\big)^{2qL_0^s/\gamma}\le C\,\varepsilon^{-2q-q(2q-1)L_0^s/\gamma}\le\varepsilon^{-2q-\delta}
\]
for small \(\varepsilon\), by the last (strict) inequality in (7.1). Since \(u_{km_J}=U_{m_J}\) and \(km_J=\kappa M_J\),
\[
e^{\vartheta a|km_J|^s}|u_{km_J}(T)|\ge c_1\eta\,e^{\vartheta a\kappa^sM_J^s}=\frac{c_1}{C_3}\,\varepsilon\,e^{a\kappa^s(\vartheta M_J^s-1)}\ge\frac{c_1}{C_3}\,\varepsilon\,\varepsilon^{-(q-\frac12)(B+2)/\gamma}\ge\frac{c_1}{C_3}\varepsilon^{-B-1}\ge2\varepsilon^{-B}
\]
for small \(\varepsilon\), because \(q-\frac12\ge1\ge\gamma\).

**7.4 Trigonometric polynomials.** Let \(u_0^N\) be the truncation of \(u(0)\) to the modes \(|n|\le N\). Then \(\|u_0^N\|_{a,s,1}\le\varepsilon\) and \(u_0^N\to u(0)\) in \(\ell^1\). Since \(\|u(t)\|_1\le\frac\varepsilon2\) on \([0,T]\), for fixed \(\varepsilon\) and \(N\to\infty\) the solutions \(u^N\) with data \(u_0^N\) exist on \([0,T]\) and converge to \(u\) in \(C([0,T];\ell^1)\) (section 1.3). So for large \(N\) we have \(\|u^N(t)\|_1\le\varepsilon\) on \([0,T]\), the coefficient of \(u^N(T)\) with index \(km_J\) is at least half as large as that of \(u(T)\), and \(\|u^N(T)\|_{\vartheta a,s,\infty}\ge\varepsilon^{-B}\). This proves (B2). \(\square\)

**7.5 Proof of (B3).** Let \(\lambda=0\). We take \(\xi_j=1+rM_{j-1}\) with \(r=2q\), so \(L_0=\frac1r\) and \((q+1)L_0^2<1\), then \(J\) with \(\vartheta M_J^s>1\), and then, as in 7.1, a rational point near this point with
\[
(q+1)L_0^2<1,\qquad\vartheta M_J^s>1,
\]
at which none of the polynomials of Lemma 9 vanishes. We fix it and the constants of Proposition 10. For \(k\ge1\) let \(W,\kappa,E,C_3,\rho,\eta\) be as in 7.2. Then \(\eta/\rho=e^{-a\kappa^s(1-L_0^s)}\). Since \(L_0<1\), we can fix \(k\), independent of \(\varepsilon\), so large that
\[
\frac\eta\rho\le\varrho,\qquad\frac{C_2}{C_3E}\le\frac12,\qquad\frac{c_1}{C_3}\,e^{a\kappa^s(\vartheta M_J^s-1)}\ge2A .
\]
For this \(k\), \(\rho\) and \(\eta\) are constant multiples of \(\varepsilon\). So \(\rho\le\varrho\) and \(\rho^{2q+1}\le\varrho\eta\) for small \(\varepsilon\), and (6.1') holds. As in 7.2, \(\|u(0)\|_{a,s,1}\le\varepsilon\) and \(\|u(t)\|_1\le\frac\varepsilon2\) on \([0,T]\), where \(T=\tau_0\rho^{-2q}=\tau_0(C_3E)^{2q}\varepsilon^{-2q}\). As in 7.3,
\[
e^{\vartheta a|km_J|^s}|u_{km_J}(T)|\ge c_1\eta\,e^{\vartheta a\kappa^sM_J^s}=\frac{c_1}{C_3}\,\varepsilon\,e^{a\kappa^s(\vartheta M_J^s-1)}\ge2A\varepsilon .
\]
Since \(\Psi=\mathrm{id}\) for \(\lambda=0\), \(U(0)=Z^0\) has finite support, so \(u(0)\) is a trigonometric polynomial. \(\square\)

*Remark (other weights, \(\varphi'(0)=0\)).* Let \(\varphi'(0)=0\), \(\varphi\) not affine, and let \(w\in\mathcal W\) be non-decreasing in \(|n|\) with
\[
\lim_{n\to\infty}\ \inf_{m\ge xn}\frac{w_m}{w_n}=\infty\qquad\text{for every }x>1 . \tag{7.4}
\]
*Then for every \(A>1\) there are \(C,\varepsilon_2>0\) such that for every \(0<\varepsilon<\varepsilon_2\) there are a trigonometric polynomial \(u_0\) with \(\|u_0\|_w\le\varepsilon\) and a time \(0<T\le C\varepsilon^{-2q}\) with \(\sup_nw_n|u_n(T)|\ge A\varepsilon\).* Together with section 4: for these weights the stability time of all small data has exactly the order \(\varepsilon^{-2q}\). *Proof.* As in 7.5 with \(J=1\) and a generic rational \(\xi_1\) near \(2q+1\). Let \(x_*=\mathsf DL_0<\mathsf D\) be the largest element of \(X\), \(E=w_{kx_*}\), \(\rho=\varepsilon/(C_3E)\), \(\eta=\varepsilon/(C_3w_{k\mathsf D})\). By (7.4) \(\eta/\rho=w_{kx_*}/w_{k\mathsf D}\to0\), \(w_{km_1}/w_{k\mathsf D}\to\infty\) (\(m_1=\mathsf DM_1>\mathsf D\)) and \(E\to\infty\) as \(k\to\infty\). So we can fix \(k\) with \(\eta/\rho\le\varrho\), \(C_2/(C_3E)\le\frac12\) and \(c_1w_{km_1}/(C_3w_{k\mathsf D})\ge A\), and the rest of 7.5 does not change. \(\square\) An example between Sobolev and Gevrey is \(w_n=\exp\big((\log(e^\sigma+|n|))^\sigma\big)\), \(\sigma>1\): the exponent is a concave function of \(|n|\) with a non-negative value at 0, so it is subadditive, and (7.4) holds because \((\log xn)^\sigma-(\log n)^\sigma\to\infty\). Sobolev weights \((1+|n|)^\sigma\) do not satisfy (7.4).

**7.6 Proof of the Corollary.** If \(\varphi\) is affine, use (A) with \(A=2\). Let \(\varphi\) be not affine. (B1) with \(A=2\) gives the lower bound. (B2) with \(B=1\) gives data with \(\|u_0\|_{a,s,1}\le\varepsilon\) and \(\|u(T)\|_{a,s,1}\ge\|u(T)\|_{\vartheta a,s,\infty}\ge\varepsilon^{-1}>2\varepsilon\) at a time \(T\le\varepsilon^{-2q-\delta}\). If \(\varphi'(0)=0\), use (B3) with \(A=3\). \(\square\)

## 8. What is known, what is new, what stays open

**Known.**

- (A) for \(\lambda>0\) is Maspero's Corollary 1.3 (stated for the weights \(\langle n\rangle^\sigma e^{a|n|}\) and all \(\ell^p\) norms with \(1\le p\le2\); by his Proposition 3.2(i) the weights \(\langle n\rangle^\sigma e^{a|n|^s}\), \(0<s\le1\), are also allowed in his method). For \(\lambda<0\) we deduce (A) from his map by the sign change \(S\) in Proposition 2; Birkhoff coordinates near 0 for the focusing equation were constructed by Kappeler, Lohrmann, Topalov and Zung (Comm. Math. Phys. 285 (2009), 1087–1107, Theorem 1.1 and Remark 1.1), also in Hilbert spaces with subexponential weights. Bernier and Procesi (arXiv:2610.26044, October 2026, not refereed, Section 1) write that "for algebraic reasons, in the completely integrable case" the actions "are almost preserved for all times and all sufficiently small initial data".
- (B1) is an easy consequence of his theorem; I have not seen it stated.
- Birkhoff coordinates of the cubic equation: Grébert and Kappeler (book, 2014), Kuksin and Perelman, Maspero.
- For \(\varphi'(0)\ne0\) Liu and Xiang (Nonlinearity 37 (2024) 075020, Theorem 2.1) prove \(\|u(t)\|_{a,s,2}\le2\varepsilon\) up to the time \(\varepsilon^{-|\ln\varepsilon|^\beta}\), for every \(\beta<1\) and \(0<s<1\), for data in an open set of almost full measure. There is no condition on the higher derivatives of \(\varphi\). By (B2) the exceptional set is not empty for small \(\varepsilon\) as soon as \(\varphi\) is not affine; if \(\varphi\) is affine, there are no exceptional data by (A), up to the norm (\(\ell^1\) instead of \(\ell^2\)).
- For the quintic equation, resonances of degree six and exchange of energy between four modes: Grébert and Thomann (2012), Haus and Thomann (2013), Haus and Procesi (2017). (B3) is an easy variant of the mechanism of Grébert and Thomann and is not counted as new. For two fixed non-local equations, one for each class of weights, Yu and Li (arXiv:2610.29307, unrefereed) construct unstable solutions on a logarithmic scale of times.
- That such a stability does not hold for *all* small data was expected: for Sobolev norms on tori Bernier and Camps (J. Éc. polytech. Math. 12 (2025), 713–800, Section 1) expect the corresponding statements for all data "to be false after some polynomial time scales".
- The answer depends on the norm. For Dirichlet conditions and \(\varphi'(0)\ne0\) Bambusi (Math. Z. 230 (1999), 345–387, Corollary 1.4) proves for *all* small data in certain spaces of entire functions that the actions, measured in a norm of \(H^1\) type, are almost constant for longer than every power of \(1/\varepsilon\).

**New, as far as I know:** (B2) for \(q\ge3\), above all for \(\varphi'(0)\ne0\), and with it the "only if" part of the equivalence in the Corollary if \(\varphi''(0)=0\) and \(\varphi'(0)\ne0\). (If \(\varphi'(0)=0\), then (B3) is enough for this part.) Seven searches on 22 December 2026 and the longer search of the auditor (`AUDIT.md`, section 5) gave no statement of this kind. The case \(q=2\) is in the first paper on P191.

**Not proved here, open:**

- odd and even data (Dirichlet and Neumann conditions) for \(q\ge3\) (one needs Birkhoff coordinates that commute with the reflection \(n\mapsto-n\), and the arithmetic of section 5 with a shift). `SYMMETRIC.md` contains a proof, but nobody except its author has checked it;
- Sobolev norms; and for \(\varphi'(0)\ne0\) weights between Sobolev and Gevrey (for \(\varphi'(0)=0\) see the remark in 7.5). For \(\varphi'(0)\ne0\) the proof needs \(\eta\le\varrho\rho^q\), so the weight at \(\mathsf Dk\) must be larger than the power \(q\) of the weight at the low modes; this is false for weights like \(\exp((\log n)^\sigma)\);
- \(\varphi'(0)\ne0\): whether the time in (B2) can be \(C\varepsilon^{-2q}\) for a growth by a fixed factor \(A\);
- nonlinearities that are smooth but not analytic.

**What this does not say.** It does not concern *most* data. It does not concern the equations with external parameters. The unstable solutions stay small in \(\ell^1\) (so also in \(L^\infty\)) on the whole time interval; only the tail of the Fourier coefficients grows, compared with the weight.

## 9. Sources

- [M] A. Maspero, *Tame majorant analyticity for the Birkhoff map of the defocusing nonlinear Schrödinger equation on the circle*, Nonlinearity 31 (2018), 1981–2030, arXiv:1707.01668. **Refereed.** Read in the arXiv source and compared with the published text: introduction, Theorems 1.1, 1.2, Corollary 1.3, sections 2 and 3 (statements, Proposition 3.2, and the deduction of Theorems 1.1 and 1.2 from the Kuksin–Perelman theorem), not the appendices. *Used:* Theorem 1.1(i), (ii), (iv) and Theorem 1.2 for \(p=1\), \(s=0\), \(a\in\{0,1\}\). This is the only result that is used without proof.
- Note P191 of this hunt (`../CONSTRUCTOR.md`, paper `papers/p191-…`): AI-generated, audited by another agent, not refereed. The chain and Lemmas 6 to 8 are taken from its section 8 and are proved again here in the form needed for all degrees.
- J. Liu, D. Xiang, Nonlinearity 37 (2024) 075020, arXiv:2307.12652, Theorem 2.1 (refereed; read earlier today for P191). Only quoted.
- B. Grébert, L. Thomann, Ann. Inst. H. Poincaré C Anal. Non Linéaire 29 (2012), 455–477, arXiv:1111.6827; E. Haus, L. Thomann, Dyn. Partial Differ. Equ. 10 (2013), 157–169, arXiv:1210.7291; E. Haus, M. Procesi, Comm. Math. Phys. 354 (2017), 1101–1132, arXiv:1609.01684; B. Yu, Y. Li, arXiv:2610.29307 (October 2026, not refereed). Read for P191 at the places cited there; only quoted for credit.

## 10. Sanity checks (not used in the proof)

**Lemma 9.** `scripts/check_relations.py` (exact integer arithmetic, all multisets) tests (R0), (R1), (R2), the numbers of spectators and the matrix \(\mathcal A\) at random rational points with (5.3): \(q=2\), \(J=1,2,3\); \(q=3\), \(J=1,2\); \(q=4\), \(J=1,2\); 130 points without a violation, one exceptional point (two low modes coincide, so it is a zero of a polynomial of Lemma 9). The matrix does not depend on the point; for \(q=3\), \(J=1\) it is \(\begin{pmatrix}372&96\\96&372\end{pmatrix}\), and for \(q=4\), \(J=2\) also \(a_{20}=120>0\) (two steps at once).

**Transfer for \(q=3\), \(J=1\).** \(\xi_1=4\), \(\mathsf D=12\), low modes \(0,4,-3\), chain \(12\to13\), \(k=1\). This point satisfies (5.3), (R1) and (R2), but it violates (R0): \(13=4-3\cdot(-3)+3\cdot0\), with \(\sum e_\ell=1\) and \(\sum|e_\ell|=7=2q+1\). (R0) is needed only for the last step 6.8, and only if \(\lambda\ne0\). Prediction of section 6 for tuned data: \(|u_{13}(t)|\approx\eta|\sin(96\mu\rho^6t)|\). `scripts/nls_q.c` (splitting of order 4, floating point), output `scripts/sim_q3.out`:

| \(\varphi(y)\) | \(\rho\) | \(\eta\) | predicted time of the maximum \(\pi/(192\mu\rho^6)\) | observed time | observed \(\max|u_{13}|/\eta\) (predicted 1) |
|---|---|---|---|---|---|
| \(y^3\) | 0.30 | \(10^{-4}\) | 22.4 | 22.5 | 1.42 |
| \(y^3\) | 0.20 | \(10^{-4}\) | 255.7 | 255.0 | 1.028 |
| \(y^3\) | 0.15 | \(10^{-4}\) | 1436.5 | 1436.5 | 1.004 |

The first row gives 1.42 instead of 1, because \(\rho=0.3\) violates the condition \(\rho^{2q+1}\ll\eta\) in (6.1): \(\rho^7=2.2\cdot10^{-4}\) and \(\eta=10^{-4}\). The low modes alone then force the mode 12 with an amplitude of order \(\rho^7\), and this part is transferred together with \(\eta\) (`AUDIT.md`, section 4, item 9).

*The tuning.* \(\varphi(y)=2y+0.05y^3\), \(\rho=0.25\), \(\eta=10^{-3}\), amplitude \(\rho(1+\nu')\) of the mode 4. In second order the resonance function is \(F=\lambda(I_4+I_{-3}-2I_0)-0.19677\,\lambda^2\rho^4\) (exact rational computation of the normal form, `scripts/check_cubic_nf.py`), so the tuned value is \(\nu'\approx0.0122\), and the detuned two-mode system predicts \(\max|u_{13}|/\eta=2g/\sqrt{4g^2+F^2}\) with \(g=96\mu\rho^6\) (`scripts/sim_q3_prediction.out`):

| \(\nu'\) | \(-0.03\) | \(-0.015\) | \(-0.0075\) | \(0\) | \(0.0075\) | \(0.015\) | \(0.0225\) | \(0.03\) | \(0.045\) |
|---|---|---|---|---|---|---|---|---|---|
| observed | 0.201 | 0.308 | 0.411 | 0.590 | 0.884 | 0.963 | 0.675 | 0.469 | 0.280 |
| predicted | 0.219 | 0.326 | 0.428 | 0.606 | 0.891 | 0.958 | 0.668 | 0.459 | 0.268 |

So the untuned data \(\nu'=0\) transfer less, and the maximum is at the tuned value. This agrees with 6.5.

## 11. Changes after the audit

Entered on 22 December 2026, 19:48 UTC, from `AUDIT.md`, section 6 and section 8.6. No statement and no proof was changed.

1. Head: status.
2. Section 0: the sentence on \(q=2\) and (B3); in "Idea" the sentence on the normal form of the cubic term. The old sentence claimed resonant couplings larger than \(\rho^{2q}\) for all \(q\ge3\). This is wrong for \(q=3\) and \(q=4\): the couplings of degree 6 and 8 vanish. The proof does not use it.
3. Section 8: (B3) is no longer called new, and the claim of novelty is restricted; credits to Kappeler, Lohrmann, Topalov and Zung, to Bernier and Procesi, to Bernier and Camps, and to Bambusi; Yu and Li treat two equations; pointer to `SYMMETRIC.md`.
4. Section 10: the example violates (R0), and the reason for the value 1.42.

*A smaller black box* (`AUDIT.md`, section 6, item 7; it is Remark 5 of the note): Theorem 1.2 of [M] is not needed. It is enough that near 0 there are Birkhoff coordinates which are real analytic in \(\ell^2\) and in \(\ell^{2,1}\), canonical, with derivative 1 at 0, such that the Hamiltonian, the mass and the momentum are functions of the actions; this is [M, Theorem 1.1] with \(p=2\). Lemma 1 stays true for equivariant maps that are analytic and bounded on a ball of \(\ell^2\times\ell^2\).
