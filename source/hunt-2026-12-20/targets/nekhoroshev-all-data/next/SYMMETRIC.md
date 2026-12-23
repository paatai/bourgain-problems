# Odd and even data: the results of `CONSTRUCTOR.md` on \([0,\pi]\) with Dirichlet and Neumann conditions

Curated by Paata Ivanisvili

**Status: CLAIM; not audited, not reconstructed. Only its author has checked it (second line-by-line reading on 22 December 2026, 19:46 to 19:55 UTC, no error found).** Written by an AI worker (Grok Build), 22 December 2026. "[C]" is `next/CONSTRUCTOR.md`; its sections 1 to 7 are the audited ones (`frozen/CONSTRUCTOR-frozen-1528.md`, sha256 1ccd5ebe…, `AUDIT.md`). Its notation is used everywhere, and its section, lemma and formula numbers are quoted as [C, …]. The only black box is the same as in [C] (Maspero, Nonlinearity 31 (2018), Theorems 1.1 and 1.2, used only through [C, Proposition 2]).

## 0. Result

\(\varphi\) is real-valued and real analytic near 0, (NLS) is \(iu_t+u_{xx}=\varphi(|u|^2)u\) on \(\mathbb T=\mathbb R/2\pi\mathbb Z\), \(\|u\|_{a,s,p}=\|(e^{a|n|^s}u_n)\|_{\ell^p}\), and for \(\varphi\) not affine \(q=\min\{j\ge2:\varphi^{(j)}(0)\ne0\}\).

**Theorem 2.** *Let \(\varphi\) be not affine. In the statements (B2) and (B3) of [C, Theorem 1] one can choose \(u_0\) odd, and one can also choose \(u_0\) even.*

In full: *let \(a>0\), \(0<s\le1\), \(\vartheta\in(0,1)\), \(B>0\), \(\delta>0\), \(A>1\), and let "symmetric" mean "odd" or mean "even".*

(B2) *There is \(\varepsilon_1>0\) such that for every \(0<\varepsilon<\varepsilon_1\) there are a symmetric trigonometric polynomial \(u_0\) with \(\|u_0\|_{a,s,1}\le\varepsilon\) and a time \(0<T\le\varepsilon^{-2q-\delta}\) such that the solution exists on \([0,T]\), \(\sum_n|u_n(t)|\le\varepsilon\) there, and \(\|u(T)\|_{\vartheta a,s,\infty}\ge\varepsilon^{-B}\).*

(B3) *If \(\varphi'(0)=0\), there are \(C,\varepsilon_2>0\) such that for every \(0<\varepsilon<\varepsilon_2\) there are a symmetric trigonometric polynomial \(u_0\) with \(\|u_0\|_{a,s,1}\le\varepsilon\) and a time \(0<T\le C\varepsilon^{-2q}\) such that the solution exists on \([0,T]\), \(\sum_n|u_n(t)|\le\varepsilon\) there, and \(\|u(T)\|_{\vartheta a,s,\infty}\ge A\varepsilon\).*

**Corollary.** *Let \(T^{\rm odd}_\varphi(\varepsilon)\) and \(T^{\rm even}_\varphi(\varepsilon)\) be defined like \(T_\varphi(\varepsilon)\) in [C], but only with odd or only with even data. Then they satisfy the same estimates as \(T_\varphi(\varepsilon)\) in the Corollary of [C]. So for (NLS) on \([0,\pi]\) with Dirichlet conditions, and also with Neumann conditions (norms defined by the sine or cosine coefficients), all small data are stable beyond every power of \(1/\varepsilon\) if and only if \(\varphi\) is affine near 0.*

*Proof of the Corollary.* The lower bounds and the affine case are special cases of [C, Theorem 1 (A), (B1)]. The upper bounds follow from Theorem 2 as in [C, 7.6]. Odd \(2\pi\)-periodic functions are the Dirichlet functions on \([0,\pi]\), even ones the Neumann functions, and the equation preserves both classes. \(\square\)

**What is needed beyond [C].** (1) The Birkhoff coordinates must commute with the reflection \(n\mapsto-n\) (section 1). (2) The low modes must come in pairs \(\pm x\), so the chain has to be shifted away from 0, and the arithmetic has to be done with signs (section 2). (3) The transfer argument of [C, section 6] and the choice of constants of [C, section 7] have to be repeated with these data; there only small changes are necessary (sections 3 and 4).

## 1. Birkhoff coordinates that commute with the reflection

Let \(\mathsf R(\xi,\eta)=((\xi_{-n})_n,(\eta_{-n})_n)\). This is an isometry of all \(E_w\), \(w\in\mathcal W\), it preserves \(\sigma\), and \(H^c\circ\mathsf R=H^c\).

**Proposition 2′.** *In [C, Proposition 2] one can choose \(\Phi\) and \(\Psi\) such that in addition \(\Phi\circ\mathsf R=\mathsf R\circ\Phi\) and \(\Psi\circ\mathsf R=\mathsf R\circ\Psi\) (with a smaller \(r_1\), which still depends only on \(\lambda\)).*

*Proof.* For \(\lambda=0\), \(\Phi=\Psi=\mathrm{id}\). Let \(\lambda\ne0\), and let \(\Phi,\Psi,h\) be as in [C, Proposition 2]. "Near 0" means: on a ball \(\|\zeta\|_1<r'\) of \(E\), or on a ball \(\|\zeta\|_b<r'\) of \(E_b\) if \(h\) or \(H^c\) is involved, where \(r'>0\) depends only on \(\lambda\) and may become smaller finitely many times. \(C\) depends only on \(\lambda\). \(I_n=\xi_n\eta_n\). A *product monomial* is a monomial \(\prod_m(\xi_m\eta_m)^{a_m}\). Put
\[
T=\mathsf R\Phi\mathsf R\Psi .
\]

*Step 0: properties of \(T\).* \(T\) is analytic near 0 in \(E\) and in \(E_b\), \(\|T(\zeta)-\zeta\|_1\le C\|\zeta\|_1^3\), \(T\) is injective near 0, \(\|dT(\zeta)-1\|\le\frac12\) (in \(E\) and in \(E_b\)), \(T\) is real, equivariant ([C, 1.4]; for \(\mathsf R\Phi\mathsf R\) this is clear from the definition), and \(\sigma(dT(\zeta)\zeta',dT(\zeta)\zeta'')=\sigma(\zeta',\zeta'')\). Since \(H^c=h\circ\Phi\) and \(H^c\circ\mathsf R=H^c\),
\[
(h\circ\mathsf R)\circ T=h\circ\Phi\circ\mathsf R\circ\Psi=H^c\circ\mathsf R\circ\Psi=H^c\circ\Psi=h . \tag{1.1}
\]
As in [C, Lemma 3], for \(E_w=E\) or \(E_w=E_b\): *if \(F\) is analytic near \(T(\zeta)\) in \(E_w\) and \(X_{F\circ T}(\zeta)\in E_w\), then*
\[
dT(\zeta)\big[X_{F\circ T}(\zeta)\big]=X_F(T(\zeta)), \tag{1.2}
\]
because \(\sigma(dT(\zeta)X_{F\circ T}(\zeta),dT(\zeta)\zeta')=\sigma(X_{F\circ T}(\zeta),\zeta')=dF(T(\zeta))[dT(\zeta)\zeta']=\sigma(X_F(T(\zeta)),dT(\zeta)\zeta')\) for all \(\zeta'\in E_w\), and \(dT(\zeta)\) maps \(E_w\) onto \(E_w\).

*Step 1: \(I_n\circ T\) contains only product monomials.* Fix \(n\) and \(N\), and let \(\zeta\) have its support in \([-N,N]\) and be small. By [C, Lemma 4] \(X_h(\zeta)=((-i\omega_m\xi_m)_m,(i\omega_m\eta_m)_m)\) with \(\omega_m=\omega_m(\zeta)\); it has its support in \([-N,N]\). By (1.1) and (1.2) with \(F=h\circ\mathsf R\), \(dT(\zeta)[X_h(\zeta)]=X_{h\circ\mathsf R}(T(\zeta))\). The function \(h\circ\mathsf R\) contains only product monomials. So the two components of \(X_{h\circ\mathsf R}\) with index \(n\) are \(-i\omega'\xi_n\) and \(i\omega'\eta_n\) with the same number \(\omega'\), and \(dI_n[X_{h\circ\mathsf R}]=0\). Therefore, with \(F:=I_n\circ T\),
\[
0=dF(\zeta)[X_h(\zeta)]=-i\sum_{|m|\le N}\omega_m\,(\xi_m\partial_{\xi_m}-\eta_m\partial_{\eta_m})F(\zeta) .
\]
\(F\) is an analytic function of the \(4N+2\) variables near 0. For \(d\in\mathbb Z^{2N+1}\) let \(F_d\) be the sum of its monomials \(\prod\xi_m^{a_m}\eta_m^{b_m}\) with \(a_m-b_m=d_m\) for all \(m\). Then \((\xi_m\partial_{\xi_m}-\eta_m\partial_{\eta_m})F_d=d_mF_d\), and since the \(\omega_m\) contain only product monomials, the equation splits into
\[
\Big(\sum_md_m\omega_m\Big)F_d=0\qquad(d\in\mathbb Z^{2N+1}).
\]
By [C, (2.2)] the part of degree 2 of \(\sum_md_m\omega_m\) is \(\lambda\sum_m(2\Delta-d_m)I_m\) with \(\Delta=\sum_md_m\). If it vanishes identically, then \(d_m=2\Delta\) for all \(m\), so \(\Delta=(2N+1)2\Delta\), \(\Delta=0\) and \(d=0\). So for \(d\ne0\) the function \(\sum d_m\omega_m\) is not identically zero, and \(F_d=0\). This holds for all \(N\).

*Step 2: \(I_n\circ T=I_n\).* Let \(F=I_n\circ T\). By step 1 \(\partial F/\partial\eta_m=\nu_m\xi_m\) and \(\partial F/\partial\xi_m=\nu_m\eta_m\), where \(\nu_m\) is analytic near 0 and contains only product monomials. \(F\) is real for real pairs, so \(\nu_m\) is real for real pairs. Let \(\zeta\) be a small real pair with finite support, and let
\[
\zeta(\tau)=\big((e^{-i\tau\nu_m(\zeta)}\xi_m)_m,(e^{i\tau\nu_m(\zeta)}\eta_m)_m\big).
\]
Then \(\|\zeta(\tau)\|_1=\|\zeta\|_1\), and \(\zeta'(\tau)=X_F(\zeta(\tau))\), because \(\nu_m\) depends only on the products \(\xi_l\eta_l\), which are constant. By (1.2) with \(I_n\) in place of \(F\), \(\frac d{d\tau}T(\zeta(\tau))=X_{I_n}(T(\zeta(\tau)))\). The flow of \(X_{I_n}\) is \(\xi_n\mapsto e^{-i\tau}\xi_n\), \(\eta_n\mapsto e^{i\tau}\eta_n\) (the other components are fixed), and it has the period \(2\pi\). So \(T(\zeta(2\pi))=T(\zeta)\), and \(\zeta(2\pi)=\zeta\), because \(T\) is injective near 0. This means \(\nu_m(\zeta)\in\mathbb Z\) if \(\xi_m\ne0\). By continuity \(\nu_m(\zeta)\in\mathbb Z\) for all small real pairs \(\zeta\) with finite support, so \(\nu_m\) is constant on them, equal to \(\nu_m(0)\). Since \(F(\zeta)=I_n(\zeta)+O(\|\zeta\|_1^4)\), \(\nu_m(0)=\delta_{mn}\). \(F\) and \(I_n\) are sums of product monomials, so they are determined by their values for real pairs with finite support, and \(F=I_n\).

*Step 3: the form of \(T\).* By step 2 and (1.2) \(dT(\zeta)[X_{I_n}(\zeta)]=X_{I_n}(T(\zeta))\) for all \(\zeta\) near 0 in \(E\) and all \(n\). So \(T\) commutes with the rotation \(\xi_n\mapsto e^{-i\tau}\xi_n\), \(\eta_n\mapsto e^{i\tau}\eta_n\) of every single mode. Hence all monomials in the component \(T(\zeta)_{\xi_m}\) are products of \(\xi_m\) and a product monomial, and those in \(T(\zeta)_{\eta_m}\) are products of \(\eta_m\) and a product monomial. Together with \(I_m\circ T=I_m\):
\[
T(\zeta)=\big((\xi_mg_m(\zeta))_m,\;(\eta_mg_m(\zeta)^{-1})_m\big), \tag{1.3}
\]
where \(g_m\) is analytic near 0 (\(g_m(\zeta)=\int_0^1(\partial_{\xi_m}T_{\xi_m})(\zeta|_{\xi_m\to\tau\xi_m})\,d\tau\)) and contains only product monomials. Since \(T\) is real, \(|g_m|=1\) for real pairs. Moreover
\[
|g_m(\zeta)-1|\le C\|\zeta\|_1^2\qquad\text{with }C\text{ independent of }m. \tag{1.4}
\]
Indeed, let \(\rho=\|\zeta\|_1>0\), and replace \(\xi_m\) by a complex number of modulus \(2\rho\). The new pair has norm at most \(3\rho\), so \(2\rho|g_m-1|\le\|T-1\|\le C(3\rho)^3\) there. By the maximum principle in the variable \(\xi_m\) on the disk of radius \(2\rho\), (1.4) follows.

*Step 4: the square root.* Near 0 let \(g_m^{1/2}\) be the square root with \(|g_m^{1/2}-1|<1\), and
\[
S(\zeta)=\big((\xi_mg_m^{1/2})_m,(\eta_mg_m^{-1/2})_m\big),\qquad S^{-1}(\zeta)=\big((\xi_mg_m^{-1/2})_m,(\eta_mg_m^{1/2})_m\big).
\]
- \(S\) and \(S^{-1}\) preserve all products \(\xi_m\eta_m\), so \(g_m\circ S=g_m\), \(S^{-1}\circ S=S\circ S^{-1}=\mathrm{id}\) and \(S\circ S=T\).
- By (1.4) \(\|S(\zeta)-\zeta\|_1\le C\|\zeta\|_1^3\). \(S\) is analytic near 0 as a map into \(E\), because its components are analytic and it is bounded: for \(\zeta,\zeta'\) the components of \(S(\zeta+t\zeta')\) are power series in \(t\), by Cauchy's formula the vectors of the coefficients of \(t^j\) are in \(E\) with the usual bounds, so \(S\) is analytic on complex lines and bounded, hence analytic. The same holds for \(S^{-1}\).
- \(S\) is equivariant, because \(\xi_mg_m^{1/2}\) contains only monomials of charge 1 and momentum \(m\) and \(\eta_mg_m^{-1/2}\) only monomials of charge \(-1\) and momentum \(-m\); and \(S\) is real, because \(|g_m|=1\) for real pairs.
- \(S\) preserves \(\sigma\): write \(g_m=e^{i\theta_m}\) with \(\theta_m=-i\log g_m\), and for \(\zeta',\zeta''\in E\) let \(\theta_m'=d\theta_m(\zeta)[\zeta']\), \(I_m'=dI_m(\zeta)[\zeta']\), and \(\theta_m'',I_m''\) in the same way. Then \((dT\zeta')_{\xi_m}=g_m(\xi'_m+i\xi_m\theta'_m)\), \((dT\zeta')_{\eta_m}=g_m^{-1}(\eta'_m-i\eta_m\theta'_m)\), and a direct computation gives
\[
\sigma(dT(\zeta)\zeta',dT(\zeta)\zeta'')=\sigma(\zeta',\zeta'')+\sum_m\big(I_m'\theta_m''-I_m''\theta_m'\big). \tag{1.5}
\]
(The sum converges absolutely, because \(|\theta_m'|\le C\|\zeta'\|_1\) uniformly in \(m\) by (1.4) and Cauchy's estimate.) Since \(T\) preserves \(\sigma\), the sum is 0. For \(S\) the same formula holds with \(\frac12\theta_m\) in place of \(\theta_m\), so the sum is again 0.

*Step 5: reflection.* From the definition of \(T\), \(\mathsf RT\mathsf R=\Phi\mathsf R\Psi\mathsf R=T^{-1}\). By (1.3) \((\mathsf RT\mathsf R)(\zeta)\) has the components \(\xi_m\,g_{-m}(\mathsf R\zeta)\), \(\eta_m\,g_{-m}(\mathsf R\zeta)^{-1}\), and \(T^{-1}(\zeta)\) has the components \(\xi_mg_m(\zeta)^{-1}\), \(\eta_mg_m(\zeta)\). So \(g_{-m}(\mathsf R\zeta)=g_m(\zeta)^{-1}\), the same holds for the square roots, and \(\mathsf RS\mathsf R=S^{-1}\).

*Step 6: the new maps.* Put \(\Phi^{\rm s}=S\circ\Phi\) and \(\Psi^{\rm s}=\Psi\circ S^{-1}\). They are inverse to each other near 0. Since \(\mathsf R\Phi\mathsf R=T\Phi\),
\[
\mathsf R\Phi^{\rm s}\mathsf R=(\mathsf RS\mathsf R)(\mathsf R\Phi\mathsf R)=S^{-1}T\Phi=S\Phi=\Phi^{\rm s},
\]
and the same follows for the inverse map \(\Psi^{\rm s}\). \(\Phi^{\rm s}\) and \(\Psi^{\rm s}\) are analytic near 0 in \(E\), equivariant, real, and \(\Phi^{\rm s}\) preserves \(\sigma\): this is (b) and (c). Their Taylor polynomials of degree 1 are the identity, and there are no terms of degree 2 (charge \(\pm1\)), so (a) follows from [C, Lemma 1]. Finally \(H^c\circ\Psi^{\rm s}=h\circ S^{-1}=h\), because \(h\) contains only product monomials: this is (d), with the same function \(h\). \(\square\)

From now on \(\Phi,\Psi\) are the maps of Proposition 2′. Sections 2 (after Proposition 2), 3 and 4 of [C] use only the properties (a) to (d) and the equivariance. So all their statements hold for these maps.

*Symmetric sequences.* Let \(\epsilon\in\{1,-1\}\) and let \(\mathcal S_\epsilon\) be the set of real pairs \((u,\bar u)\) with \(u_{-n}=\epsilon u_n\) for all \(n\), that is \(\mathsf R\zeta=\epsilon\zeta\). \(\Phi_k,\Psi_k\) commute with \(\mathsf R\) and are odd maps (all monomials have charge \(\pm1\), so odd degree). So they map \(\mathcal S_\epsilon\) to \(\mathcal S_\epsilon\). By uniqueness, a solution of [C, (1.1)] with \(U(0)\in\mathcal S_\epsilon\) stays in \(\mathcal S_\epsilon\).

## 2. Arithmetic with a shift and with signs

Let \(\alpha_j,\beta_j,M_j\), the set of labels \(\mathcal L\) and \(f_\ell\) (\(f_0=0\)) be as in [C, 5.1], and \(L_0=\max|f_\ell|\). Let \(\varsigma>0\) be one more variable. Let \(\xi_1,\dots,\xi_J>1\) and \(\varsigma>0\) be rational, and let \(\mathsf D\ge1\) be an integer such that
\[
x_\ell:=\mathsf D(f_\ell+\varsigma)\ (\ell\in\mathcal L),\qquad m_j:=\mathsf D(M_j+\varsigma)\ (0\le j\le J)
\]
are integers. Put \(X=\{x_\ell,-x_\ell:\ell\in\mathcal L\}\). By [C, (5.1)], since there are three entries on both sides, for \(1\le r\le J\)
\[
m_r+2x_0=m_{r-1}+x_{(r,1)}+x_{(r,2)},\qquad m_r^2+2x_0^2=m_{r-1}^2+x_{(r,1)}^2+x_{(r,2)}^2 . \tag{2.1}
\]
(Now \(x_0=\mathsf D\varsigma\ne0\).)

**Lemma 9′.** *There are finitely many polynomials in \((\xi_1,\dots,\xi_J,\varsigma)\), none of them identically zero, such that the following holds for all rational \(\xi_1,\dots,\xi_J>1\), \(\varsigma>0\) with*
\[
(q+1)(L_0+\varsigma)^2<(1+\varsigma)^2 \tag{2.2}
\]
*at which none of these polynomials vanishes. The \(4J+2\) numbers \(\pm x_\ell\) are pairwise different, and \(\pm m_0,\dots,\pm m_J\notin X\). Moreover:*

(R0′) *\(m_J\ne\sum_\ell e_\ell x_\ell\) for all integers \(e_\ell\) with \(\sum|e_\ell|\le2q+1\).*

(R1′) *If in a relation of length \(l\le2q\) at most one of the \(2l\) entries is not in \(X\), then all entries are in \(X\), and the right entries are a permutation of the left ones.*

(R2′) *The statement (R2) of [C, Lemma 9], word for word, with the present \(x_\ell\), \(m_j\) and \(X\) (so \(\mathcal C\) is a multiset of \(q-2|i-j|\) elements of \(X\), which may have both signs).*

*Proof.* All functions below are rational functions of \((\xi_1,\dots,\xi_J,\varsigma)\), polynomial in \(\varsigma\), whose denominators do not vanish for \(\xi_j>1\); "we put a function on the list" means its numerator. By [C, Lemma 6] the functions \(1,\alpha_1,\beta_1,\dots,\alpha_J,\beta_J\) of \(\xi\) are linearly independent. We use this in the following form: (∗) *if \(\sum_\ell c_\ell f_\ell=0\) identically and \(\sum_\ell c_\ell=0\), then \(c=0\); and \(M_j\) is not a linear combination of the \(f_\ell\).*

We put on the list \(f_\ell-f_{\ell'}\) (\(\ell\ne\ell'\)) and \(f_\ell+f_{\ell'}+2\varsigma\) (all \(\ell,\ell'\)); the latter are not identically zero because of the term \(2\varsigma\). So the numbers \(\pm x_\ell\) are pairwise different, and every element of \(X\) is \(\theta x_\ell\) with a unique label \(\ell\) and a unique sign \(\theta\). \(\pm m_j\notin X\), because \(|x_\ell|\le\mathsf D(L_0+\varsigma)<\mathsf D(1+\varsigma)\le m_j\) by (2.2).

(R0′) We put on the list all functions \(M_J+\varsigma-\sum e_\ell(f_\ell+\varsigma)\) with \(\sum|e_\ell|\le2q+1\). None of them is identically zero, because otherwise (\(\varsigma=0\)) \(M_J=\sum e_\ell f_\ell\), which contradicts (∗).

(R1′) By symmetry let the entry which is perhaps not in \(X\) be \(n_l'\). Among the entries \(n_1,\dots,n_l\) and \(n_1',\dots,n_{l-1}'\) let \(c_\ell\) be the number of left entries with label \(\ell\) minus the number of right entries with label \(\ell\), and \(e_\ell\) the sum of the signs of the left entries with label \(\ell\) minus the sum of the signs of the right entries with label \(\ell\). Then \(\sum c_\ell=1\), \(\sum|c_\ell|,\sum|e_\ell|\le4q-1\), \(n_l'=\mathsf D\sum e_\ell(f_\ell+\varsigma)\), \(n_l'^2=\mathsf D^2\sum c_\ell(f_\ell+\varsigma)^2\). We put on the list all functions \(\big(\sum e_\ell(f_\ell+\varsigma)\big)^2-\sum c_\ell(f_\ell+\varsigma)^2\) with such integers \(c_\ell,e_\ell\) that are not identically zero. So we have identically
\[
\Big(\sum e_\ell f_\ell+\varsigma\sum e_\ell\Big)^2=\sum c_\ell f_\ell^2+2\varsigma\sum c_\ell f_\ell+\varsigma^2 .
\]
The coefficient of \(\varsigma^2\) gives \(\sum e_\ell=:\theta_*\in\{1,-1\}\). The coefficient of \(\varsigma\) gives \(\sum(\theta_*e_\ell-c_\ell)f_\ell=0\); since \(\sum(\theta_*e_\ell-c_\ell)=0\), (∗) gives \(e=\theta_*c\). The rest is \((\sum c_\ell f_\ell)^2=\sum c_\ell f_\ell^2\), so by [C, Lemma 8(a)] \(c\) is a unit vector, \(c_{\ell_*}=1\), and \(n_l'=\theta_*x_{\ell_*}\in X\). Now let \(v^\theta_\ell\) be the number of all left entries equal to \(\theta x_\ell\) minus the number of all right entries equal to \(\theta x_\ell\) (now with \(n_l'\)). Then \(v^{+}_\ell+v^{-}_\ell=c_\ell-\delta_{\ell\ell_*}=0\) and \(v^{+}_\ell-v^{-}_\ell=e_\ell-\theta_*\delta_{\ell\ell_*}=0\). So \(v^{+}=v^{-}=0\), and the right entries are a permutation of the left ones.

(R2′) If the second entry \(n'\notin X\) were at the right, then \(m_j^2\le\sum n_i^2\le(q+1)\mathsf D^2(L_0+\varsigma)^2<\mathsf D^2(1+\varsigma)^2\le m_j^2\), a contradiction. So it is at the left. For the \(q\) other right entries and the \(q\) other left entries let \(c_\ell\) be the number of right entries with label \(\ell\) minus the number of left entries with label \(\ell\), and \(e_\ell\) the same with the sums of the signs. Then \(\sum c_\ell=0\), \(\sum|c_\ell|,\sum|e_\ell|\le2q\), \(n'=\mathsf D(M_j+\varsigma+\sum e_\ell(f_\ell+\varsigma))\), \(n'^2=\mathsf D^2((M_j+\varsigma)^2+\sum c_\ell(f_\ell+\varsigma)^2)\). We put on the list all functions
\[
\Big(M_j+\varsigma+\sum e_\ell(f_\ell+\varsigma)\Big)^2-(M_j+\varsigma)^2-\sum c_\ell(f_\ell+\varsigma)^2
\]
with such integers and \(0\le j\le J\) that are not identically zero. So this function vanishes identically. The coefficient of \(\varsigma^2\) gives \((1+\sum e_\ell)^2=1\), so \(\sum e_\ell\in\{0,-2\}\). The coefficient of \(\varsigma\) gives
\[
\Big(1+\sum e_\ell\Big)\Big(M_j+\sum e_\ell f_\ell\Big)=M_j+\sum c_\ell f_\ell .
\]
If \(\sum e_\ell=-2\), then \(2M_j=-\sum(e_\ell+c_\ell)f_\ell\), which contradicts (∗). So \(\sum e_\ell=0\), \(\sum(e_\ell-c_\ell)f_\ell=0\), and by (∗) \(e=c\). The rest is \((M_j+\sum e_\ell f_\ell)^2=M_j^2+\sum e_\ell f_\ell^2\) with \(\sum e_\ell=0\). By [C, Lemma 8(b)] \(M_j+\sum e_\ell f_\ell=M_i\) for some \(i\), and \(e\) has the form given there. So \(n'=\mathsf D(M_i+\varsigma)=m_i\). Let \(v^\theta_\ell\) be the number of the \(q\) other right entries equal to \(\theta x_\ell\) minus the number of the \(q\) other left entries equal to \(\theta x_\ell\). Then \(v^{+}+v^{-}=c\) and \(v^{+}-v^{-}=e=c\), so \(v^{-}=0\) and \(v^{+}=e\). This is the assertion, with \(\mathcal C\) the common part of the two multisets; it has \(q-\sum\max(e_\ell,0)=q-2|i-j|\ge0\) elements. The converse follows from (2.1). \(\square\)

## 3. Transfer along the chain for symmetric data

Fix \(J\) and a rational point \((\xi_1,\dots,\xi_J,\varsigma)\) as in Lemma 9′, and \(\mathsf D,X,m_0,\dots,m_J\). Let \(\epsilon\in\{1,-1\}\).

**Proposition 10′.** *[C, Proposition 10] holds for this point with the following change of (6.2): \(Z^0\in\mathcal S_\epsilon\) and*
\[
0<Z^0_{x_\ell}\le2\rho\ (\ell\in\mathcal L),\quad Z^0_{m_0}=\eta,\quad Z^0_{-m}=\epsilon Z^0_m\ (m\in\mathbb Z),\quad Z^0_m=0\ \text{ if }m\notin X\cup\{m_0,-m_0\}. \tag{3.1}
\]
*The solution \(U\) stays in \(\mathcal S_\epsilon\).*

*Proof.* We go through [C, section 6]. The following list contains all changes.

*6.1.* \(X\) has now \(4J+2\) elements. The definitions of \(s_{ji}\), \(\mathcal A\), \(\tau_0\), \(c_*\) and their properties do not change (by (R2′)).

*6.2.* \(Z^0_{x_\ell}=\sqrt{I^0_{x_\ell}}\), \(Z^0_{-x_\ell}=\epsilon Z^0_{x_\ell}\), \(I^0_x=\rho^2(1+\nu_x)\), \(\nu_{-x}=\nu_x=O(\rho^2)\). \(U(0)=\Psi_k(Z^0)\in\mathcal S_\epsilon\), so \(U(t)\in\mathcal S_\epsilon\) and \(Z(t)=\Phi_k(U(t))\in\mathcal S_\epsilon\). The rest does not change.

*6.3.* No change; (6.5) follows from (R1′).

*6.4.* The first bound begins with \(y(t)\le(b_{m_0}+b_{-m_0})\eta+\dots\). No other change; the resonant monomials of degree \(\le4q\) without outside factors are products of \(|Z_x|^2\), \(x\in X\), by (R1′).

*6.5.* By (2.1) the terms \(k^2m^2\) in \(\mathcal F_r\) cancel. The coefficient of \(2\lambda\sum_l\xi_l\eta_l\) in \(\mathcal F_r\) is \(1-1+2-1-1=0\). So for \(\zeta\) with support in \(X\) (6.8) holds with \(I_0=I_{x_0}\), \(I_{(r,i)}=I_{x_{(r,i)}}\) and \(|I|=\max_{x\in X}|I_x|\). If \(\lambda=0\), we take \(\nu=0\). If \(\lambda\ne0\), we take \(\nu_{\pm x_0}=\nu_{\pm x_{(r,2)}}=0\) and look for \(\nu_{x_{(r,1)}}=\nu_{-x_{(r,1)}}\), \(1\le r\le J\), with \(F_{k,r}(I^0)=0\) for \(1\le r\le J\). These are \(J\) equations for \(J\) unknown numbers, of the same form as in [C], and the same contraction argument applies.

*6.6.* The claim is now \(Y_x(t)=Y_x(0)e^{-i\mu\kappa_1\rho^{2q}t}+\rho\,o(1)\) for all \(x\in X\), where \(\kappa_1\) depends only on \(q\) and \(J\), and \(Y_{x_\ell}(0)=\rho(1+O(\rho^2))\) for \(\ell\in\mathcal L\). The proof does not change (\(\mathcal Q_{q+1}\) is a symmetric function of the \(4J+2\) variables \(I_x\), \(x\in X\), and \(I_x(t)=\rho^2(1+o(1))\) for all \(x\in X\)). So (6.11) holds for \(x=x_\ell\), \(\ell\in\mathcal L\).

*6.7.* \(V_j=Y_{m_j}\) as before. In a monomial with exactly two outside factors, of degree \(2q+2\), resonant, which contains \(\bar Z_{m_j}\), the second outside factor is \(Z_{m_i}\), \(2|i-j|\le q\), by (R2′); in particular \(Z_{-m_i}\) does not occur. The products \(\mathcal G_{ji}\) contain only modes \(x_\ell\), \(\ell\in\mathcal L\), so only (6.11) for these modes is needed. The factors belonging to \(\mathcal C\) give \(\prod_{x\in\mathcal C}I_x\), also for negative \(x\). No other change.

*6.8.* A monomial of \((\Psi_k)_{m_J}\) of degree \(d\) with all factors in \(X\) has the momentum \(m_J=\sum e_\ell x_\ell\) with integers \(e_\ell\), \(\sum|e_\ell|\le d\). By (R0′) there is none with \(d\le2q+1\). No other change. \(\square\)

## 4. Proof of Theorem 2

We go through [C, section 7]. Let \(\epsilon\in\{1,-1\}\), \(a>0\), \(0<s\le1\), \(\vartheta\in(0,1)\), \(B>0\), \(\delta>0\).

**4.1 The chain.** For \(\varsigma\ge0\) let
\[
\ell_\varsigma=L_0+\varsigma,\qquad\gamma=(1+\varsigma)^s-q\,\ell_\varsigma^s .
\]
At the point \(\varsigma=0\), \(\xi_j=1+rM_{j-1}\) we have \(L_0=\frac1r\), \(\gamma=1-qr^{-s}<1\) and \(M_J^2\ge1+\frac{2J}{r(1+r)}\) ([C, 7.1]). So we can fix first \(r\) and then \(J\) such that at this point
\[
(q+1)\ell_\varsigma^2<(1+\varsigma)^2,\qquad\tfrac12(1+\varsigma)^s<\gamma<1,\qquad\frac{q(2q-1)\ell_\varsigma^s}\gamma<\delta,\qquad\vartheta(M_J+\varsigma)^s-(1+\varsigma)^s>B+2 . \tag{4.1}
\]
These are finitely many strict inequalities between continuous functions of \((\xi_1,\dots,\xi_J,\varsigma)\), \(\varsigma\ge0\). So they hold for all \((\xi,\varsigma)\) near this point with \(\varsigma>0\), and there we find a rational point with \(\varsigma>0\), \(\xi_j>1\) at which none of the polynomials of Lemma 9′ vanishes. We fix it, \(\mathsf D,X,m_j\), and the constants of Proposition 10′. All this is independent of \(\varepsilon\).

**4.2 The data.** For \(k\ge1\) let \(W_m=e^{a(k|m|)^s}\) and \(\kappa=k\mathsf D\). For \(x\in X\) we have \(W_x\le E:=e^{a\kappa^s\ell_\varsigma^s}\), and \(W_{\pm m_0}=e^{a\kappa^s(1+\varsigma)^s}\), \(W_{\pm m_J}=e^{a\kappa^s(M_J+\varsigma)^s}\). Let
\[
C_3=16J+12,\qquad\rho=\frac\varepsilon{C_3E},\qquad\eta=\frac\varepsilon{C_3W_{m_0}},
\]
and let \(k=k(\varepsilon)\) be the least integer \(\ge1\) with \(a\kappa^s\gamma\ge(q-\frac12)\log\frac1\varepsilon\). As in [C, (7.3)], for small \(\varepsilon\)
\[
\varepsilon^{-(q-\frac12)}\le e^{a\kappa^s\gamma}\le C'\varepsilon^{-(q-\frac12)} . \tag{4.2}
\]
*The conditions [C, (6.1)].* \(\rho\le\varepsilon\); \(\eta/\rho^q=C_3^{q-1}\varepsilon^{1-q}E^qW_{m_0}^{-1}=C_3^{q-1}\varepsilon^{1-q}e^{-a\kappa^s\gamma}\le C_3^{q-1}\varepsilon^{1/2}\); and
\[
\frac{\rho^{2q+1}}\eta\le\varepsilon^{2q}W_{m_0}=\varepsilon^{2q}\big(e^{a\kappa^s\gamma}\big)^{(1+\varsigma)^s/\gamma}\le C\,\varepsilon^{2q-(q-\frac12)(1+\varsigma)^s/\gamma}\le C\,\varepsilon,
\]
because \((1+\varsigma)^s/\gamma<2\). So they hold for small \(\varepsilon\). Let \(Z^0,U\) be as in Proposition 10′. Then \(\|Z^0\|_W\le(4J+2)2\rho E+2\eta W_{m_0}\le\frac{8J+6}{C_3}\varepsilon=\frac\varepsilon2\), and \(\|U(0)\|_W\le\varepsilon\) for small \(\varepsilon\) as in [C, 7.2]. The function \(u(t,x)=U(t,kx)\) solves (NLS) on \([0,T]\), \(T=\tau_0\rho^{-2q}\), it is even (\(\epsilon=1\)) or odd (\(\epsilon=-1\)), \(\|u(0)\|_{a,s,1}\le\varepsilon\), and \(\sum_n|u_n(t)|\le C_2\rho\le\frac\varepsilon2\) on \([0,T]\) for small \(\varepsilon\).

**4.3 Time and growth.** By (4.2) and (4.1)
\[
T=\tau_0C_3^{2q}\varepsilon^{-2q}E^{2q}=\tau_0C_3^{2q}\varepsilon^{-2q}\big(e^{a\kappa^s\gamma}\big)^{2q\ell_\varsigma^s/\gamma}\le C\,\varepsilon^{-2q-q(2q-1)\ell_\varsigma^s/\gamma}\le\varepsilon^{-2q-\delta},
\]
\[
e^{\vartheta a|km_J|^s}|u_{km_J}(T)|\ge c_1\eta\,e^{\vartheta a\kappa^s(M_J+\varsigma)^s}=\frac{c_1}{C_3}\,\varepsilon\,e^{a\kappa^s(\vartheta(M_J+\varsigma)^s-(1+\varsigma)^s)}\ge\frac{c_1}{C_3}\,\varepsilon^{1-(q-\frac12)(B+2)/\gamma}\ge\frac{c_1}{C_3}\varepsilon^{-B-1}\ge2\varepsilon^{-B}
\]
for small \(\varepsilon\), because \(q-\frac12\ge1>\gamma\).

**4.4 Trigonometric polynomials.** As in [C, 7.4]; the truncation of a Fourier series to \(|n|\le N\) preserves odd and even functions. This proves (B2).

**4.5 (B3).** Let \(\varphi'(0)=0\). As in [C, 7.5] we take \(r=2q\) and then \(J\) such that at the point \(\varsigma=0\), \(\xi_j=1+rM_{j-1}\)
\[
(q+1)\ell_\varsigma^2<(1+\varsigma)^2,\qquad\vartheta(M_J+\varsigma)^s>(1+\varsigma)^s,
\]
and we fix a rational point near it with \(\varsigma>0\), with these inequalities, at which none of the polynomials of Lemma 9′ vanishes. Then \(\ell_\varsigma<1+\varsigma\). With \(W,\kappa,E,C_3,\rho,\eta\) as in 4.2 we have \(\eta/\rho=e^{-a\kappa^s((1+\varsigma)^s-\ell_\varsigma^s)}\). We fix \(k\), independent of \(\varepsilon\), so large that
\[
\frac\eta\rho\le\varrho,\qquad\frac{C_2}{C_3E}\le\frac12,\qquad\frac{c_1}{C_3}\,e^{a\kappa^s(\vartheta(M_J+\varsigma)^s-(1+\varsigma)^s)}\ge2A,
\]
and the rest is as in [C, 7.5]. Since \(\Psi=\mathrm{id}\), \(u(0)\) is a trigonometric polynomial. \(\square\)

## 5. What is known, what is new, what stays open

- *The case \(q=2\)* (\(\varphi''(0)\ne0\)) is contained in the note P191 (`papers/p191-…`, Theorems 3 and 4; (B3) is stated there with \(\vartheta=1\) only). The shift \(\varsigma\) and the comparison of the powers of \(\varsigma\) in Lemma 9′ are taken from its section 8.
- *New, as far as I know:* (B2) for \(q\ge3\), and with it the "only if" part of the equivalence for Dirichlet and Neumann conditions if \(\varphi''(0)=0\) and \(\varphi'(0)\ne0\). (B3) is an easy variant of the mechanism of Grébert and Thomann (2012) and is not counted as new. The searches made for [C] gave no statement of this kind.
- *Proposition 2′.* For the defocusing equation and the Birkhoff map of Grébert and Kappeler in \(L^2\) this symmetry is known: B. Grébert, T. Kappeler, *Symmetries of the nonlinear Schrödinger equation*, Bull. Soc. Math. France 130 (2002), 603–618, Theorem 1.2: with \(\check\phi(x)=\phi(-x)\) the actions and angles satisfy \(I_k(\check\phi)=I_{-k}(\phi)\) and \(\theta_k(\check\phi)\equiv\theta_{-k}(\phi)\) mod \(2\pi\) (refereed; read at this place). They also describe the Dirichlet and Neumann subspaces in Birkhoff coordinates (their section 4.2). Here we need the symmetry for a map which is analytic in all spaces \(E_w\), and also for the focusing equation. Maspero's theorem does not mention the reflection, so we make his map symmetric. The argument works for every map with the properties (a) to (d) and \(\lambda\ne0\).
- *Open:* the questions in [C, section 8], except the first one. For Sobolev norms and \(\varphi'(0)=0\), \(\varphi''(0)\ne0\) see `GROWTH.md`.

## 6. Sanity checks (not used in the proof)

`scripts/check_relations_sym.py` (exact integers, all multisets) tests (R0′), (R1′), (R2′) and the matrix \(\mathcal A\) at random rational points with (2.2): \(q=2\), \(J=1,2,3\); \(q=3\), \(J=1,2\); \(q=4\), \(J=1\); 81 points, no violation. \(\mathcal A\) does not depend on the point; for \(q=3\), \(J=1\) it is \(\begin{pmatrix}3984&312\\312&3984\end{pmatrix}\).

**Simulation of the full equation** (`scripts/nls_sym.c`, floating point; output and prediction in `scripts/sim_sym.out`). \(q=3\), \(J=1\), \(\varphi(y)=5y+0.05y^3\), \(\rho=0.2\), \(\eta=10^{-3}\), low modes \(\pm14,\pm20,\pm9\) (\(\mathsf D=30\), \(\xi_1=6\), \(\varsigma=\frac{14}{30}\)), chain \(44\to45\). The low modes have the action \(\rho^2\) in the normal form variable \(Z\), and the modes \(\pm20\) have the action \(\rho^2(1+\nu)\). As in [C, section 10], the resonance function in second order and \(g=312\mu\rho^6\) predict the maximum of \(|u_{45}|/\eta\):

| data | \(\nu\) | predicted maximum, time | observed maximum, time |
|---|---|---|---|
| odd, not tuned | 0 | 0.551 at 867 | 0.542 at 873 |
| odd, tuned | 0.01528 | 1.000 at 1573 | 0.999 at 1588 |
| odd, too large | 0.03057 | 0.551 at 867 | 0.545 at 855 |
| even, tuned | 0.01528 | 1.000 at 1573 | 1.002 at 1588 |

With half the time step the second row does not change (0.999 at 1588). The point satisfies (2.2) and (R2′). It violates (R0′), and it violates (R1′) by the relation \(\{20,20,9,9,9,-9\}\leftrightarrow\{14,14,14,14,14,-12\}\) of length 6 and its mirror image. The corresponding terms are too small to be seen here.

## 7. Changes after the first version (16:03 UTC)

Entered at 19:54 UTC: status; section 5, second item (the claim of novelty, as in `AUDIT.md`, section 6, for [C]); the simulation in section 6. Sections 0 to 4 were not changed.
