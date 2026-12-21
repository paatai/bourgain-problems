# ti-l1-complemented: CONSTRUCTOR report (P010, Bourgain 1981, Problem 5)

Role: constructor, hunt of 20-21 December 2026. Written Monday 2026-12-21 (UTC times in `LOG.md`).
Read before writing: `NOTE.md`, the sheet, and the sources listed in Section 8 (all in `refs/`).
Script: `scripts/sanity_checks.py` with output `scripts/sanity_checks.out` (exact arithmetic; it checks identities
used in examples; no proof depends on it).

**Tags.** PROVED = complete proof in this file (subject to the hostile audit). CITED = published theorem, read at
the place given. KNOWN IN SUBSTANCE = follows at once from a published theorem; a self-contained proof is given
anyway. NUMERICAL = computation, evidence only.

---------------------------------------------------------------------------------------------------------------

## 0. Summary

**Problem 5** (Bourgain, Compositio Math. 43 (1981), p. 142): $G$ an uncountable compact abelian group, $E$ a
translation invariant subspace of $L^1(G)$ isomorphic to $L^1(G)$; must $E$ be complemented? As recalled in
`NOTE.md`, closed translation invariant subspaces are the spaces $L^1_\Lambda(G)$, $\Lambda\subset\Gamma=\widehat G$, and
$L^1_\Lambda$ is complemented iff $1_\Lambda$ is a Fourier-Stieltjes transform (iff $\Lambda$ is in the coset ring).

| id | statement | tag |
|----|-----------|-----|
| T1 | If $L^1_\Lambda(G)$ is a GT space (e.g. isomorphic to $L^1(G)$), then $\Lambda$ is quasi-Cohen: some $\mu\in M_\Lambda(G)$ has $\widehat\mu\ge1$ on $\Lambda$. Any compact abelian $G$. | KNOWN IN SUBSTANCE (Lefevre-Li 2001, Thm 2.1, (iii)$\Rightarrow$(i), for metrizable $G$); proof given, no metrizability needed |
| C1.1 | Problem 5 has a positive answer for every $\Lambda$ that is not quasi-Cohen. Every counterexample is quasi-Cohen and not Cohen. Infinite Riesz sets are not quasi-Cohen. | PROVED (from T1) |
| P1.2 | **Relatively co-Sidon sets**: if $1_R$ is a Fourier-Stieltjes transform and $B\subset R$ is an infinite Sidon set, then $L^1/L^1_{R\setminus B}$ contains $c_0$, so $L^1_{R\setminus B}$ is not GT. These sets are quasi-Cohen and not Cohen. | PROVED (immediate from Kalton-Pelczynski) |
| P2.1, P2.5 | Finite-subgroup test: quasi-Cohen with constant $C$ implies $\lvert\Lambda\cap F\rvert\le C\,\theta(\Lambda\cap F)$ for every finite subgroup $F\subset\Gamma$ ($\theta$ = Nikolskii constant); circle version with de la Vallee Poussin kernels. | PROVED (elementary) |
| T3 | **Radial sets in the Cantor group.** For $\Lambda_D=\{w_S:\lvert S\rvert\in D\}$: $L^1_{\Lambda_D}$ is GT iff it is complemented iff $\Lambda_D$ is in the coset ring iff $D\cap2\mathbb N_0\in\{\emptyset,\{0\},2\mathbb N_0\setminus\{0\},2\mathbb N_0\}$ and $D\cap(2\mathbb N_0+1)\in\{\emptyset,2\mathbb N_0+1\}$. So Problem 5 has a positive answer for all radial $\Lambda$. The same holds in $\{-1,1\}^I$ for any infinite $I$ (Remark 3.6). | PROVED (uses T1 and Kalton-Pelczynski Thm 3.1 + Cor 4.4) |
| T4 | **Product sets** $A^{(\mathbb N)}\subset\bigoplus\widehat H$ with $0\in A$, $A$ not a subgroup (more generally $\prod A_n$ with $\sum\log(\lvert A_n\rvert/\theta(A_n))=\infty$) are not quasi-Cohen, so their $L^1$ spaces are not GT. | PROVED |
| T5 | **Random sets** (independent inclusion with probability $p\in(0,1)$) in a countable locally finite $\Gamma$, or in $\mathbb Z$, are almost surely not quasi-Cohen, so $L^1_\Lambda$ is a.s. not GT. | PROVED |
| T6 | **Fourier-uniform sets in $\mathbb Z$**: if $\sup_t\lvert\sum_{\lvert n\rvert\le L}(1_\Lambda(n)-\delta)e^{int}\rvert=o(L)$ for some $\delta\in(0,1)$, then $\Lambda$ is not quasi-Cohen. Example: $\{n:\{n^2\alpha\}<\beta\}$, $\alpha$ irrational. | PROVED |
| T7 | **Edge criterion** (any $G$): if for every $n$ some progression $\gamma_0-j\gamma_1$ ($1\le j\le n$) lies in $\Lambda$ while $\gamma_0+j\gamma_1$ ($1\le j\le n$) lies outside, then $\Lambda$ is not quasi-Cohen. In $\mathbb Z$: unions of Littlewood-Paley blocks $\bigcup_{k\in E}\{2^k\le\lvert m\rvert<2^{k+1}\}$ give GT iff $E$ is finite or cofinite (iff complemented). Linear Bohr sets $\{m:\{m\alpha\}\in[a,b)\}$ and the squarefree numbers are not quasi-Cohen. | PROVED |
| T8 | **Paley level sets** in the Cantor group, $\{w_S:\max S\in E\}$ (spans of the Haar generations in $E$; these are exactly the sets invariant under unitriangular automorphisms): GT iff quasi-Cohen iff $E$ finite or cofinite iff complemented. The same holds in $(\mathbb Z/p)^{\mathbb N}$, $p$ prime (Remark 8.1). | PROVED |
| T9 | **Hamming-radial sets over $\mathbb F_q$, $q\ge3$**: for $\Lambda_D=\{\chi\in\bigoplus_{\mathbb N}\widehat{\mathbb F_q}:\lvert\operatorname{supp}\chi\rvert\in D\}$, $L^1_{\Lambda_D}$ is GT iff it is complemented iff $D\in\{\emptyset,\{0\},\mathbb N,\mathbb N_0\}$. Same for any infinite index set (Remark 9.1). | PROVED (same tools as T3) |
| N | Exact checks: Muntz distance formula; Nikolskii constants in Examples 2.3; mod-3 kernel (Example 2.4); finite de Finetti bound (Lemma 3.2, and its $\mathbb F_q$ version in Theorem 9); norm formula in the proof of Theorem 8. | NUMERICAL (exact arithmetic) |

No counterexample was found. What remains open of Problem 5 is exactly the class of quasi-Cohen sets that are not
Cohen sets (Section 7). The co-Sidon sets of Kalton-Pelczynski, and the sets of P1.2, are of this kind. T1 says
nothing about them; they are handled by the $c_0$-in-the-quotient argument instead.

---------------------------------------------------------------------------------------------------------------

## 1. Setting, conventions, tools

$G$ is a compact abelian group with normalized Haar measure $dx$; $\Gamma=\widehat G$ is discrete, written additively
when convenient, with $\bar\gamma=-\gamma$. For $\mu\in M(G)$, $\widehat\mu(\gamma)=\int_G\overline{\gamma(x)}\,d\mu(x)$;
$(\mu*\nu)^\wedge=\widehat\mu\,\widehat\nu$. For $E\subset\Gamma$: $L^p_E$, $M_E$, $C_E$ are the elements of $L^p(G)$,
$M(G)$, $C(G)$ with $\widehat{\ \cdot\ }=0$ off $E$. $\overline E=\{\bar\gamma:\gamma\in E\}$. $\operatorname{span}(E)$ =
trigonometric polynomials with spectrum in $E$. For $\zeta\in M(G)$ put $\tilde\zeta(B)=\overline{\zeta(-B)}$; then
$\widehat{\tilde\zeta}=\overline{\widehat\zeta}$ and $\lVert\tilde\zeta\rVert=\lVert\zeta\rVert$.

**Density fact.** For $E\subset\Gamma$, $C_E$ is the uniform closure of $\operatorname{span}(E)$. (If $f\in C_E$ and $e\ge0$ is
supported in a small neighbourhood of $0$ with $\int e=1$, then $\lVert f*e-f\rVert_\infty$ is small; choose a
trigonometric polynomial $k$ with $\lVert k-e\rVert_1$ small; $f*k\in\operatorname{span}(E)$ and
$\lVert f*k-f*e\rVert_\infty\le\lVert f\rVert_\infty\lVert k-e\rVert_1$.) Trigonometric polynomials are dense in $C(G)$
(Stone-Weierstrass).

**GT spaces.** A Banach space $X$ is GT with constant $K$ if $\pi_1(u)\le K\lVert u\rVert$ for every bounded
$u:X\to H$, $H$ a Hilbert space. A space in which every such $u$ is 1-summing is GT with some constant (closed
graph theorem applied to the inclusion $B(X,\ell_2)\to\Pi_1(X,\ell_2)$). Facts used:

- (G1) $L^1(\mu)$ is GT. CITED: Kalton-Pelczynski, statement (G) in Section 3 (Grothendieck's theorem): for $X$ a
  closed subspace of an $\mathcal L_1$-space $F$, an operator $u:X\to\ell_2$ that extends to $F$ is $p$-summing for
  $p\in[0,2]$; take $X=F$.
- (G2) If $X$ is GT with constant $K$ and $J:Y\to X$ is an isomorphism onto, $Y$ is GT with constant
  $K\lVert J\rVert\lVert J^{-1}\rVert$ (write $u=(uJ^{-1})J$).
- (G3) If $X$ is GT with constant $K$ and $P:X\to Y$ is a bounded projection onto a subspace $Y$, then $Y$ is GT with
  constant $K\lVert P\rVert$: for $u:Y\to H$, $uP$ is 1-summing with $\pi_1(uP)\le K\lVert u\rVert\lVert P\rVert$, and
  $\pi_1(u)\le\pi_1(uP)$ because norm-one functionals on $Y$ extend to norm-one functionals on $X$.
- (G4) $\pi_2\le\pi_1$.

**Quasi-Cohen sets** (Kwapien-Pelczynski 1980, as defined in Lefevre-Li, Def. 1.2). $\Lambda\subset\Gamma$ is
*quasi-Cohen with constant $C$* if there is $\mu\in M_\Lambda(G)$ with $\lVert\mu\rVert\le C$ and $\widehat\mu(\gamma)\ge1$
for all $\gamma\in\Lambda$. (Lefevre-Li require $\lvert\widehat\mu\rvert\ge1$; replacing $\mu$ by $\mu*\tilde\mu$ gives
$\widehat\mu\ge1$, so the two notions agree, with $C$ replaced by $C^2$.) $\Lambda$ is a *Cohen set* if $1_\Lambda=\widehat\mu$ for
some $\mu\in M(G)$; this is the case iff $L^1_\Lambda$ is complemented (`NOTE.md`, items 2-3).

**Two results of Kalton-Pelczynski** (refs/kp1996.txt; CITED).
- (KP-A) [Thm 3.1 with Cor 4.4] Let $Q$ be a linear surjection from an $\mathcal L_1$-space $F$ onto a Banach space $E$.
  If $E$ contains $\ell^n_\infty$ uniformly isomorphically ($n=1,2,\dots$), then $\ker Q$ is not a GT space.
  (Cor 4.4 gives a non-split twisted sum $\ell_2\oplus_\sim E$; Thm 3.1 says that $\ker Q$ is GT iff every twisted sum
  $\ell_2\oplus_\sim E$ splits.)
- (KP-B) [Prop 2.2] If $Q:L^1(\mu)\to E$ ($\mu$ finite) is onto and $E\supset c_0$, then $\ker Q$ is uncomplemented in its
  bidual.

We apply (KP-A) with $F=L^1(G)$, $E=L^1(G)/L^1_\Lambda$ and $Q$ the quotient map, so $\ker Q=L^1_\Lambda$. A space
containing $c_0$ contains $\ell^n_\infty$ uniformly.

---------------------------------------------------------------------------------------------------------------

## 2. Theorem 1: GT implies quasi-Cohen

**Theorem 1** [KNOWN IN SUBSTANCE; PROVED here]. Let $G$ be a compact abelian group and $\Lambda\subset\Gamma$. If
$L^1_\Lambda(G)$ is GT with constant $K$, then $\Lambda$ is quasi-Cohen with constant $K^2$. In particular, if
$L^1_\Lambda(G)$ is isomorphic to $L^1(\nu)$ for some measure $\nu$ (for instance to $L^1(G)$), via an isomorphism
$J$, then $\Lambda$ is quasi-Cohen with constant $(K_G\lVert J\rVert\lVert J^{-1}\rVert)^2$, $K_G$ the Grothendieck constant.

*Attribution.* For metrizable $G$ this follows at once from Lefevre-Li, Colloq. Math. 89 (2001), Theorem 2.1,
(iii)$\Rightarrow$(i): the injection $C_\Lambda\hookrightarrow L^1_\Lambda$ factors as
$C_\Lambda\hookrightarrow L^2_\Lambda\hookrightarrow L^1_\Lambda$, where $(L^2_\Lambda)^*$ has cotype 2 and $L^1_\Lambda$ is GT. Their
proof of (iii)$\Rightarrow$(iv) uses Pisier's characterization of GT spaces (their Remark 1.4, quoting Pisier's CBMS
book, Prop. 6.2, which I have not read). The proof below replaces that step by a direct computation (Step 2); Steps
3-4 are their (iv)$\Rightarrow$(i) (Pietsch domination, credited by them to Pisier). Metrizability is not used.

*Proof.* **Step 0 (a predual of $M_\Lambda$).** Let $Y=C(G)/C_{\Gamma\setminus\overline\Lambda}$ with the bilinear pairing
$\langle\dot f,\zeta\rangle=\int f\,d\zeta$. Then $Y^*=M_\Lambda$ isometrically. Indeed $Y^*$ is the annihilator of
$C_{\Gamma\setminus\overline\Lambda}$ in $M(G)$. By the density fact, $\zeta$ annihilates $C_{\Gamma\setminus\overline\Lambda}$ iff
$\int\chi\,d\zeta=0$ for all $\chi\in\Gamma\setminus\overline\Lambda$, and $\int\chi\,d\zeta=\widehat\zeta(\bar\chi)$; so the
condition says $\widehat\zeta(\gamma)=0$ for $\gamma\notin\Lambda$.

**Step 1 (the operator $\psi$).** Let $P$ be the orthogonal projection of $L^2(G)$ onto $L^2_{\overline\Lambda}$ and define
$\psi:Y\to L^2(G)$, $\psi(\dot f)=Pf$. This is well defined because $P$ vanishes on $C_{\Gamma\setminus\overline\Lambda}$.
Claim: $\lVert\psi\rVert\le1$. Let $h=Pf$ and $\zeta=\bar h\,dx$. Then
$\widehat\zeta(\gamma)=\int\bar\gamma\bar h\,dx=\overline{\widehat h(\bar\gamma)}$, which vanishes unless $\bar\gamma\in\overline\Lambda$,
i.e. $\gamma\in\Lambda$. So $\zeta\in M_\Lambda=Y^*$, with $\lVert\zeta\rVert=\lVert h\rVert_1\le\lVert h\rVert_2$, and
$\langle\dot f,\zeta\rangle=\int f\bar h\,dx=\langle f,Pf\rangle_{L^2}=\lVert Pf\rVert_2^2$. Hence
$\lVert Pf\rVert_2^2\le\lVert\dot f\rVert_Y\lVert Pf\rVert_2$, which proves the claim.

**Step 2 ($\pi_2(\psi)\le K$).** Let $y_1,\dots,y_n\in Y$ with $\sup_{\zeta\in B_{M_\Lambda}}\sum_i\lvert\langle y_i,\zeta\rangle\rvert^2\le1$.
Define $T:L^1_\Lambda\to\ell_2^n$, $T\varphi=(\langle y_i,\varphi\,dx\rangle)_{i\le n}$. Since $\varphi\mapsto\varphi\,dx$ embeds
$L^1_\Lambda$ isometrically into $M_\Lambda$, $\lVert T\rVert\le1$, so by hypothesis and (G4) $\pi_2(T)\le\pi_1(T)\le K$.
Write $y_i=\dot f_i$. By Parseval in $L^2_{\overline\Lambda}$ (orthonormal basis $\overline\Lambda$),
$$\lVert\psi y_i\rVert_2^2=\sum_{\chi\in\overline\Lambda}\lvert\widehat{f_i}(\chi)\rvert^2,\qquad
\widehat{f_i}(\chi)=\int f_i\,\bar\chi\,dx=\langle y_i,\bar\chi\,dx\rangle,$$
and $\bar\chi$ runs through $\Lambda$ as $\chi$ runs through $\overline\Lambda$. Hence
$\sum_i\lVert\psi y_i\rVert_2^2=\sum_{\gamma\in\Lambda}\lVert T\gamma\rVert^2$ (here $\gamma\in L^1_\Lambda$ is the character). For a
finite $\Lambda'\subset\Lambda$, the family $(\gamma)_{\gamma\in\Lambda'}$ in $L^1_\Lambda$ has weak-2 norm at most 1: a norm-one
functional on $L^1_\Lambda$ extends (Hahn-Banach) to $f\mapsto\int f\varphi\,dx$ with $\lVert\varphi\rVert_\infty\le1$, and
$\sum_{\gamma\in\Lambda'}\lvert\int\gamma\varphi\,dx\rvert^2=\sum_{\gamma\in\Lambda'}\lvert\widehat\varphi(\bar\gamma)\rvert^2\le\lVert\varphi\rVert_2^2\le1$
(Bessel). So $\sum_{\gamma\in\Lambda'}\lVert T\gamma\rVert^2\le\pi_2(T)^2\le K^2$. Letting $\Lambda'\uparrow\Lambda$ gives
$\sum_i\lVert\psi y_i\rVert^2\le K^2$, i.e. $\pi_2(\psi)\le K$.

**Step 3 (Pietsch).** By the Pietsch domination theorem there is a regular Borel probability measure $\nu$ on the
weak*-compact ball $B=B_{Y^*}=B_{M_\Lambda}$ with $\lVert\psi y\rVert_2^2\le K^2\int_B\lvert\langle y,\zeta\rangle\rvert^2\,d\nu(\zeta)$ for
all $y\in Y$. Take $y=\dot\chi$ with $\chi\in\overline\Lambda$: $\psi(\dot\chi)=\chi$ has norm 1, and
$\langle\dot\chi,\zeta\rangle=\widehat\zeta(\bar\chi)$. With $\gamma=\bar\chi$ this reads
$$1\le K^2\int_B\lvert\widehat\zeta(\gamma)\rvert^2\,d\nu(\zeta)\qquad(\gamma\in\Lambda).\tag{2.1}$$

**Step 4 (the measure).** For $f\in C(G)$ put $L(f)=\int_B\langle f,\zeta*\tilde\zeta\rangle\,d\nu(\zeta)$. The integrand is
continuous on $B$. For a character $f=\chi$ it equals $(\zeta*\tilde\zeta)^\wedge(\bar\chi)=\lvert\widehat\zeta(\bar\chi)\rvert^2$, and
$\zeta\mapsto\widehat\zeta(\bar\chi)=\langle\dot\chi,\zeta\rangle$ is weak* continuous. For a general $f$, take trigonometric
polynomials $f_n\to f$ uniformly; then
$\lvert\langle f-f_n,\zeta*\tilde\zeta\rangle\rvert\le\lVert f-f_n\rVert_\infty$ on $B$, a uniform limit of continuous functions.
Since $\lvert L(f)\rvert\le\lVert f\rVert_\infty$, the Riesz representation theorem gives $\mu\in M(G)$ with
$\lVert\mu\rVert\le1$ and $L(f)=\int f\,d\mu$. Then $\widehat\mu(\gamma)=L(\bar\gamma)=\int_B\lvert\widehat\zeta(\gamma)\rvert^2\,d\nu$,
which is $0$ for $\gamma\notin\Lambda$ (each $\zeta\in M_\Lambda$) and at least $K^{-2}$ for $\gamma\in\Lambda$ by (2.1). So
$K^2\mu\in M_\Lambda$, $\lVert K^2\mu\rVert\le K^2$ and $(K^2\mu)^\wedge\ge1$ on $\Lambda$. The last sentence of the theorem follows
from (G1)-(G2). $\square$

**Corollary 1.1** [PROVED]. (a) If $\Lambda$ is not quasi-Cohen, then $L^1_\Lambda(G)$ is not GT. In particular it is
not isomorphic to $L^1(G)$, to any $L^1(\nu)$, or to any complemented subspace of a GT space. So for such
$\Lambda$ the hypothesis of Problem 5 never holds, and Problem 5 has a positive answer. (b) A counterexample to
Problem 5 must be $L^1_\Lambda$ with $\Lambda$ quasi-Cohen and not Cohen. (c) An infinite Riesz set ($M_\Lambda=L^1_\Lambda$) is not
quasi-Cohen.

*Proof.* (a), (b): Theorem 1 with (G1)-(G3). (c): if $\mu\in M_\Lambda=L^1_\Lambda$ then $\widehat\mu(\gamma)\to0$ as $\gamma\to\infty$
in $\Gamma$ (Riemann-Lebesgue), which is incompatible with $\widehat\mu\ge1$ on an infinite $\Lambda$. $\square$

*Remark.* (c) strengthens Lust-Piquard's obstruction (refs/lustpiquard1978.txt, Thm 1.1: $L^1_\Lambda$ has the RNP iff
$\Lambda$ is Riesz, so $L^1_\Lambda\not\cong L^1$ for infinite Riesz $\Lambda$) to "$L^1_\Lambda$ is not GT".

**Proposition 1.2 (relatively co-Sidon sets)** [PROVED; an immediate extension of Kalton-Pelczynski Cor. 5.1]. Let
$R\subset\Gamma$ be a Cohen set, $1_R=\widehat{\mu_R}$, and $B\subset R$ an infinite Sidon set. Then $L^1(G)/L^1_{R\setminus B}$ contains a
subspace isomorphic to $c_0$. Hence $L^1_{R\setminus B}$ is not GT (KP-A), not isomorphic to $L^1(G)$, and uncomplemented in
its bidual (KP-B). If $\Gamma\setminus B$ is quasi-Cohen (by Kalton-Pelczynski (5.1) this holds for every Sidon set $B$), so is
$R\setminus B$. So these are quasi-Cohen, non-Cohen sets for which statement (*) of Section 7 holds.

*Proof.* By the classical characterization quoted by Kalton-Pelczynski (Section 5, statement (*)), $T:L^1\to c_0(B)$,
$Tf=(\widehat f(\gamma))_{\gamma\in B}$, is onto. Let $P f=\mu_R*f$, a bounded projection of $L^1$ onto $L^1_R$. Since $\widehat{\mu_R}=1$ on $B$,
$TP=T$, so $T|_{L^1_R}$ is onto, with kernel $L^1_{R\setminus B}$. Hence $L^1_R/L^1_{R\setminus B}\cong c_0(B)$. The map
$f+L^1_{R\setminus B}\mapsto f+L^1_{R\setminus B}$ from $L^1_R/L^1_{R\setminus B}$ to $L^1/L^1_{R\setminus B}$ is an isomorphic embedding: $P$
maps $L^1_{R\setminus B}$ into itself, so for $f\in L^1_R$ and $g\in L^1_{R\setminus B}$, $\lVert f-g\rVert_1\ge\lVert f-Pg\rVert_1/\lVert\mu_R\rVert$. For
the quasi-Cohen statement, if $\mu\in M_{\Gamma\setminus B}$ has $\widehat\mu\ge1$ on $\Gamma\setminus B$, then $\mu_R*\mu\in M_{R\setminus B}$ has transform
$\ge1$ on $R\setminus B$. Finally, $R\setminus B$ is not Cohen because $L^1_{R\setminus B}$ is not GT. $\square$

---------------------------------------------------------------------------------------------------------------

## 3. A finite-subgroup test for quasi-Cohen sets

For a finite set $A\subset\Gamma$ let
$$\theta(A)=\sup\{\lVert f\rVert_\infty/\lVert f\rVert_1:\ 0\ne f\in\operatorname{span}(A)\}$$
(the Nikolskii constant of $A$; norms on $G$). If $A$ lies in a finite subgroup $F\subset\Gamma$, functions in
$\operatorname{span}(A)$ are $F^\perp$-periodic, so $\theta(A)$ can be computed on the finite group $G/F^\perp$ (dual $F$),
with normalized counting measure.

**Proposition 2.1** [PROVED]. Let $\Lambda$ be quasi-Cohen with constant $C$ and $F\subset\Gamma$ a finite subgroup. Then
$$\lvert\Lambda\cap F\rvert\le C\,\theta(\Lambda\cap F).$$
Moreover, for any finite $A\subset\Gamma$ and any $\Phi\in L^\infty(G)$ with $\widehat\Phi=1$ on $A$, $\theta(A)\le\lVert\Phi\rVert_\infty$.
In particular, if $A\subset F$ and $A\ne F$, then with $\delta=\lvert A\rvert/\lvert F\rvert$ and $D_A=\sum_{\gamma\in A}\gamma$,
$$\theta(A)\le(1-\delta)^{-1}\max_{x\notin F^\perp}\lvert D_A(x)\rvert .$$

*Proof.* Let $\mu\in M_\Lambda$, $\lVert\mu\rVert\le C$, $\widehat\mu\ge1$ on $\Lambda$. Let $m$ be the Haar probability of the
closed subgroup $F^\perp=\{x:\gamma(x)=1\ \forall\gamma\in F\}$; $\widehat m=1_F$ (a nontrivial character of the compact group
$F^\perp$ has integral $0$, and $\gamma\in\Gamma$ is trivial on $F^\perp$ iff $\gamma\in F^{\perp\perp}=F$). Then $f=\mu*m$ has
$\widehat f=\widehat\mu 1_F$, finitely supported in $\Lambda\cap F$, so $f$ is the trigonometric polynomial
$\sum_{\gamma\in\Lambda\cap F}\widehat\mu(\gamma)\gamma$ (uniqueness of Fourier-Stieltjes transforms), $\lVert f\rVert_1\le\lVert\mu\rVert\le C$,
and $f(0)=\sum_{\gamma\in\Lambda\cap F}\widehat\mu(\gamma)\ge\lvert\Lambda\cap F\rvert$. So $\theta(\Lambda\cap F)\ge\lvert\Lambda\cap F\rvert/C$.
If $\widehat\Phi=1$ on $A$ and $f\in\operatorname{span}(A)$, then $f*\Phi=f$ and $\lvert f*\Phi(x)\rvert\le\lVert f\rVert_1\lVert\Phi\rVert_\infty$.
For the last claim take $\Phi=(1-\delta)^{-1}(D_A-\delta D_F)$. Here $D_F=\lvert F\rvert 1_{F^\perp}$ (orthogonality of
characters on $G/F^\perp$), $\widehat\Phi=(1-\delta)^{-1}(1_A-\delta1_F)=1$ on $A$, $\Phi=(1-\delta)^{-1}(\lvert A\rvert-\delta\lvert F\rvert)=0$ on
$F^\perp$, and $\Phi=(1-\delta)^{-1}D_A$ off $F^\perp$. $\square$

Combined with Theorem 1: if $L^1_\Lambda$ is GT with constant $K$, then $\lvert\Lambda\cap F\rvert\le K^2\theta(\Lambda\cap F)$ for every
finite subgroup $F$. (I first found this inequality directly, by a 2-summing argument with translates of $D_{\Lambda\cap F}$;
see `LOG.md`, ~03:48. It is a corollary of Theorem 1, hence not new in substance.)

**Lemma 2.2** [PROVED]. Let $H$ be a finite abelian group (normalized counting measure) and $\emptyset\ne A\subset\widehat H$.
(a) $\theta(A)=\min\{\lVert\Phi\rVert_\infty:\Phi:H\to\mathbb C,\ \widehat\Phi=1\text{ on }A\}$, and the minimum is attained.
(b) $\lvert A\rvert^{1/2}\le\theta(A)\le\lvert A\rvert$, with $\theta(A)=\lvert A\rvert$ iff $A$ is a coset of a subgroup of $\widehat H$.
(c) For finite abelian $H_1,\dots,H_N$ and $\emptyset\ne A_i\subset\widehat H_i$: $\theta(A_1\times\dots\times A_N)\le\prod_i\theta(A_i)$ (on
$H_1\times\dots\times H_N$).

*Proof.* (a) "$\le$" is in Proposition 2.1. For "$\ge$": $\operatorname{span}(A)$ and both norms are translation invariant,
so $\theta(A)=\sup\{\lvert f(0)\rvert/\lVert f\rVert_1\}$, i.e. $\theta(A)$ is the norm of $\ell(f)=f(0)$ on
$(\operatorname{span}A,\lVert\cdot\rVert_1)$. Extend $\ell$ by Hahn-Banach to $L^1(H)$ with the same norm. It has the form
$\ell(f)=\mathbb E_y f(y)\Phi(-y)=(f*\Phi)(0)$ with $\lVert\Phi\rVert_\infty=\theta(A)$. For $\gamma\in A$, $\gamma*\Phi=\widehat\Phi(\gamma)\gamma$,
so $1=\gamma(0)=\ell(\gamma)=\widehat\Phi(\gamma)$.
(b) $f=D_A$ has $\lVert f\rVert_\infty=\lvert A\rvert$ and $\lVert f\rVert_1\le\lVert f\rVert_2=\lvert A\rvert^{1/2}$; and
$\Phi=D_A$ gives $\theta(A)\le\lvert A\rvert$. If $A=\gamma_0+B$ with $B$ a subgroup, $D_A=\gamma_0\lvert B\rvert1_{B^\perp}$ has
$\lVert D_A\rVert_\infty/\lVert D_A\rVert_1=\lvert B\rvert/(\lvert B\rvert\cdot\lvert B^\perp\rvert/\lvert H\rvert)=\lvert B\rvert=\lvert A\rvert$.
Conversely let $\theta(A)=\lvert A\rvert$. By compactness of the unit sphere of the finite-dimensional space
$\operatorname{span}(A)$, and translation invariance, there is $f\in\operatorname{span}(A)$ with $\lVert f\rVert_1=1$ and
$\lvert f(0)\rvert=\lvert A\rvert$. Since $f=f*D_A$,
$$\lvert A\rvert=\lvert f(0)\rvert=\Bigl\lvert\mathbb E_y f(y)D_A(-y)\Bigr\rvert\le\mathbb E_y\lvert f(y)\rvert\,\lvert D_A(-y)\rvert\le\lvert A\rvert\,\mathbb E\lvert f\rvert=\lvert A\rvert .$$
So $\lvert D_A(-y)\rvert=\lvert A\rvert$ whenever $f(y)\ne0$. Equality in the triangle inequality for the unit complex
numbers $\gamma(-y)$, $\gamma\in A$, means that they are all equal, i.e. $y\in(A-A)^\perp=B^\perp$ with $B$ the subgroup generated by
$A-A$. So $f$ is supported in $B^\perp$, hence $\widehat f(\gamma+b)=\widehat f(\gamma)$ for $b\in B$ ($\bar b=1$ on $B^\perp$). Pick
$\gamma_0\in A$ with $\widehat f(\gamma_0)\ne0$. Then $\gamma_0+B\subset\{\widehat f\ne0\}\subset A\subset\gamma_0+(A-A)\subset\gamma_0+B$, so $A=\gamma_0+B$.
(c) If $\Phi_i$ attains (a) for $A_i$, then $\Phi(x_1,\dots,x_N)=\prod_i\Phi_i(x_i)$ has $\widehat\Phi=\prod_i\widehat\Phi_i=1$ on
$\prod_iA_i$ and $\lVert\Phi\rVert_\infty=\prod_i\theta(A_i)$; apply (a). $\square$

**Examples 2.3** [PROVED; exact check in `scripts/sanity_checks.out`, part 2].
(i) $H=(\mathbb Z/2)^2$, $\widehat H=\{00,10,01,11\}$, $A=\{00,10,01\}$: $\theta(A)=2<3=\lvert A\rvert$. The function $f=1+\tfrac12r_1+\tfrac12r_2$
has values $2,1,1,0$, so the ratio is $2/1=2$. The kernel $\Phi=1+r_1+r_2-r_1r_2$ has $\widehat\Phi=1$ on $A$ and values
$2,2,2,-2$.
(ii) $H=\mathbb Z/3$ (points $z\in\{1,\omega,\omega^2\}$), $A=\{0,1\}$: $\theta(A)=3/2<2$. The function $f=(1+z)/2$ has
$\lvert f\rvert=1,\tfrac12,\tfrac12$, and $\Phi=1+z-\tfrac12z^2$ has $\lvert\Phi\rvert\equiv\tfrac32$.

**Example 2.4 (the set $\lvert S\rvert\equiv0\bmod3$)** [PROVED]. Cantor group $G=\{-1,1\}^{\mathbb N}$, Walsh functions $w_S$,
$\Lambda^{(3)}=\{w_S:\lvert S\rvert\equiv0\bmod3\}$, $F_N=\{w_S:S\subset[N]\}$. With $\omega=e^{2\pi i/3}$ and
$\sum_{S\subset[N]}z^{\lvert S\rvert}w_S(x)=\prod_{j\le N}(1+zx_j)$,
$$D_N(x):=\sum_{S\subset[N],\,3\mid\lvert S\rvert}w_S(x)=\tfrac13\textstyle\sum_{l=0}^2\prod_{j\le N}(1+\omega^lx_j).$$
If $x\notin F_N^\perp$, i.e. $m\ge1$ of $x_1,\dots,x_N$ equal $-1$, the term $l=0$ vanishes, and
$\lvert1+\omega^{\pm1}\rvert=1$, $\lvert1-\omega^{\pm1}\rvert=\sqrt3$ give $\lvert D_N(x)\rvert\le\tfrac23 3^{m/2}\le\tfrac23 3^{N/2}$. Also
$a_N:=\lvert\Lambda^{(3)}\cap F_N\rvert=\tfrac13\sum_l(1+\omega^l)^N\in[\tfrac{2^N-2}3,\tfrac{2^N+2}3]$. If $\Lambda^{(3)}$ were
quasi-Cohen with constant $C$, Proposition 2.1 would give $a_N\le C(1-a_N2^{-N})^{-1}\tfrac23 3^{N/2}$, i.e.
$C\ge c\,(2/\sqrt3)^N$ for all $N$: impossible. So $L^1_{\Lambda^{(3)}}$ is not GT. (This is also a case of Theorem 3. The
kernel identity and bound are checked exactly for $N\le24$ in `scripts/sanity_checks.out`, part 3.)

**Proposition 2.5 (circle group)** [PROVED]. Let $\Lambda\subset\mathbb Z$ be quasi-Cohen (for $G=\mathbb T$) with constant $C$.
Then for every $M\ge1$,
$$\lvert\Lambda\cap[-M,M]\rvert\le3C\,\theta(\Lambda\cap[-2M,2M]).$$
*Proof.* Let $K_n(t)=\frac1n\lvert\sum_{j=0}^{n-1}e^{ijt}\rvert^2\ge0$ (Fejer), so $\widehat K_n(k)=(1-\lvert k\rvert/n)_+$ and
$\lVert K_n\rVert_1=1$. Put $V_M=2K_{2M}-K_M$: $\lVert V_M\rVert_1\le3$, and $\widehat V_M(k)=1$ for $\lvert k\rvert\le M$,
$\widehat V_M(k)=2-\lvert k\rvert/M\in[0,1]$ for $M\le\lvert k\rvert\le2M$, $\widehat V_M(k)=0$ for $\lvert k\rvert\ge2M$. With
$\mu\in M_\Lambda$, $\widehat\mu\ge1$ on $\Lambda$, $\lVert\mu\rVert\le C$, the trigonometric polynomial $f=V_M*\mu$ has spectrum in
$\Lambda\cap(-2M,2M)$ and $\widehat f\ge0$, with $\widehat f\ge1$ on $\Lambda\cap[-M,M]$. Hence $f(0)=\sum_k\widehat f(k)\ge\lvert\Lambda\cap[-M,M]\rvert$,
while $\lVert f\rVert_1\le3C$. $\square$

---------------------------------------------------------------------------------------------------------------

## 4. Theorem 3: radial sets in the Cantor group

$G=\{-1,1\}^{\mathbb N}$ with coordinates $x_j$, Rademacher functions $r_j(x)=x_j$, Walsh functions
$w_S=\prod_{j\in S}r_j$ for finite $S\subset\mathbb N=\{1,2,\dots\}$. Then $\Gamma=\{w_S\}$ and $w_Sw_T=w_{S\triangle T}$. For
$D\subset\mathbb N_0=\{0,1,2,\dots\}$ put $\Lambda_D=\{w_S:\lvert S\rvert\in D\}$ and $D'=\mathbb N_0\setminus D$. These are exactly the
subsets of $\Gamma$ invariant under all finitary permutations of coordinates. Write $\mathbb E=2\mathbb N_0$, $\mathbb O=2\mathbb N_0+1$.

**Theorem 3** [PROVED]. For $D\subset\mathbb N_0$ the following are equivalent:
1. $L^1_{\Lambda_D}(G)$ is a GT space;
2. $\Lambda_D$ is quasi-Cohen and $L^1(G)/L^1_{\Lambda_D}$ contains no subspace isomorphic to $c_0$;
3. $D\cap\mathbb E\in\{\emptyset,\{0\},\mathbb E\setminus\{0\},\mathbb E\}$ and $D\cap\mathbb O\in\{\emptyset,\mathbb O\}$;
4. $\Lambda_D$ belongs to the coset ring $\mathcal R(\Gamma)$;
5. $L^1_{\Lambda_D}$ is complemented in $L^1(G)$.

Moreover $L^1_{\Lambda_D}$ is isomorphic to $L^1(G)$ iff (3) holds and $D\not\subset\{0\}$. Consequently, *Problem 5 has a
positive answer for every radial translation invariant subspace of $L^1$ of the Cantor group*: if $L^1_{\Lambda_D}\cong
L^1(G)$, then (1) holds, hence (5).

Moreover, when (3) fails, at least one of the following holds: $\Lambda_D$ is not quasi-Cohen, or
$L^1/L^1_{\Lambda_D}$ contains $c_0$. In the second case $L^1_{\Lambda_D}$ is also uncomplemented in its bidual (KP-B).

Examples. $D=3\mathbb N_0$ (Example 2.4) and $D=\bigcup_m[4^m,2\cdot4^m]$ fail (3) and are not quasi-Cohen. $D=\{k\ge2\}$ (the
set of Bourgain's Problem 6) and $D=\mathbb N_0\setminus\{1\}$ (Pisier's set) fail (3) through $c_0$; these two are the cases
covered by Kalton-Pelczynski's Cor. 5.1. $D=\mathbb N_0\setminus\{2\}$, $D=\mathbb N_0\setminus\{2^m:m\ge1\}$ fail (3) through $c_0$.
The first two examples are not Riesz sets, so Lust-Piquard's argument does not reach them. Take disjoint blocks
$T_k\subset\mathbb N$ of size $3$, resp. $4^k$. Every finite union of blocks has size in $D\cup\{0\}$ ($4^r$ plus distinct smaller
powers of $4$ is $<\tfrac43 4^r$), so the subgroup generated by the $w_{T_k}$ lies in $\Lambda_D\cup\{w_\emptyset\}$. Hence the Haar measure
$m_H$ of $H=\{x:w_{T_k}(x)=1\ \forall k\}$, which is singular since $H$ has infinite index, gives $m_H-c\,dx\in
M_{\Lambda_D}\setminus L^1$, with $c=0$ if $0\in D$ and $c=1$ otherwise.

### 4.1 Lemmas

**Lemma 3.1 (Riesz products)** [PROVED]. For $\epsilon\in[-1,1]$ let $R_\epsilon$ be the product probability on $G$ under which
the coordinates are independent with $P(x_j=1)=(1+\epsilon)/2$. Then $\widehat R_\epsilon(w_S)=\epsilon^{\lvert S\rvert}$, and
$\epsilon\mapsto\int f\,dR_\epsilon$ is continuous for $f\in C(G)$. For a finite complex Borel measure $\nu$ on $[-1,1]$,
$\int f\,d\mu_\nu:=\int\!\!\int f\,dR_\epsilon\,d\nu(\epsilon)$ defines $\mu_\nu\in M(G)$ with $\lVert\mu_\nu\rVert\le\lVert\nu\rVert$ and
$\widehat\mu_\nu(w_S)=\int\epsilon^{\lvert S\rvert}d\nu(\epsilon)$. If $\nu$ is real, so is $\mu_\nu$.

*Proof.* $w_S$ is real and $\int w_S\,dR_\epsilon=\prod_{j\in S}\mathbb E x_j=\epsilon^{\lvert S\rvert}$. For Walsh polynomials $f$,
$\int f\,dR_\epsilon$ is a polynomial in $\epsilon$; Walsh polynomials are uniformly dense in $C(G)$ and $\lVert R_\epsilon\rVert=1$,
which gives continuity. The rest is the Riesz representation theorem. $\square$

**Lemma 3.2 (signed de Finetti, finite version)** [PROVED]. Let $\mu\in M(G)$ be invariant under every finitary
permutation of coordinates (for a bijection $\pi$ of $\mathbb N$ moving finitely many points, $(\alpha_\pi x)_j=x_{\pi(j)}$,
$(\alpha_\pi)_*\mu=\mu$). Then $\widehat\mu(w_S)=g(\lvert S\rvert)$ for a function $g$ on $\mathbb N_0$, and there is a finite
measure $\nu$ on $[-1,1]$, real if $\mu$ is real, with $\lVert\nu\rVert\le\lVert\mu\rVert$ and $g(k)=\int\epsilon^kd\nu(\epsilon)$ for
all $k$.

*Proof.* Since $w_T\circ\alpha_\pi=w_{\pi(T)}$, invariance gives $\widehat\mu(w_T)=\widehat\mu(w_{\pi(T)})$, and any two sets of the
same size are related by a finitary permutation. Fix $N$. Let $\mu_N$ be the image of $\mu$ on $\{-1,1\}^N$ (first $N$
coordinates). It is $S_N$-invariant, so $\mu_N(\{x\})$ depends only on $j(x)=\#\{i\le N:x_i=-1\}$. Let $m_{N,j}$ be the
$\mu_N$-mass of $\{j(x)=j\}$; then $\sum_j\lvert m_{N,j}\rvert\le\lVert\mu\rVert$. For $S\subset[N]$ with $\lvert S\rvert=k$,
$$g(k)=\sum_x\mu_N(\{x\})w_S(x)=\sum_{j=0}^Nm_{N,j}\,h_{N,j}(k),\qquad h_{N,j}(k)=\mathbb E\Bigl[\prod_{l\le k}X_l\Bigr],$$
where $X$ is uniform on $\{j(x)=j\}$ (by symmetry $S$ may be replaced by $[k]$).

Claim: $\lvert h_{N,j}(k)-(1-2j/N)^k\rvert\le k^2/N$. Fix $z\in\{-1,1\}^N$ with $j(z)=j$, and let $I_1,\dots,I_k$ be i.i.d. uniform in
$[N]$. Then $z_{I_1},\dots,z_{I_k}$ are i.i.d. with $P(-1)=j/N$, so $\mathbb E\prod z_{I_l}=(1-2j/N)^k$. Conditionally on
the event $A$ that the $I_l$ are distinct, $(I_1,\dots,I_k)$ is a uniform injective tuple, so $(z_{I_1},\dots,z_{I_k})$ has
the law of $(X_1,\dots,X_k)$ ($X=z\circ\sigma$ with $\sigma$ a uniform random permutation). For a variable $Z$ with
$\lvert Z\rvert\le1$, $\lvert\mathbb EZ-\mathbb E[Z\mid A]\rvert\le2P(A^c)$, and $P(A^c)\le\binom k2/N$. This proves the claim (exact check
for $N\le14$ in `scripts/sanity_checks.out`, part 4).

Let $\nu_N=\sum_jm_{N,j}\delta_{1-2j/N}$. Then $\lVert\nu_N\rVert\le\lVert\mu\rVert$ and
$\lvert g(k)-\int\epsilon^kd\nu_N\rvert\le\lVert\mu\rVert k^2/N$. A weak* limit point $\nu$ of $(\nu_N)$ in $C[-1,1]^*$ satisfies
$\lVert\nu\rVert\le\lVert\mu\rVert$ and $g(k)=\int\epsilon^kd\nu$. If $\mu$ is real, all $m_{N,j}$ are real. $\square$

**Lemma 3.3 (quasi-Cohen radial sets give a moment problem)** [PROVED]. If $\Lambda_D$ is quasi-Cohen, there is a finite
real measure $\nu_0$ on $[-1,1]$ with $\int\epsilon^kd\nu_0=0$ for $k\in D'$ and $\int\epsilon^kd\nu_0\ge1$ for $k\in D$.

*Proof.* Let $\mu_0\in M_{\Lambda_D}$ with $\widehat\mu_0\ge1$ on $\Lambda_D$. Since the $w_S$ are real, $\mu_1=\operatorname{Re}\mu_0$ has
$\widehat\mu_1=\operatorname{Re}\widehat\mu_0$: zero off $\Lambda_D$ and $\ge1$ on $\Lambda_D$. Let
$\mu^{(N)}=\frac1{N!}\sum_{\pi\in S_N}(\alpha_\pi)_*\mu_1$. Since $((\alpha_\pi)_*\mu_1)^\wedge(w_S)=\widehat\mu_1(w_{\pi(S)})$ and
$\lvert\pi(S)\rvert=\lvert S\rvert$, $\widehat{\mu^{(N)}}$ is again $\ge1$ on $\Lambda_D$ and $0$ off it, and $\lVert\mu^{(N)}\rVert\le\lVert\mu_1\rVert$. Let
$\mu_\infty$ be a weak* limit point. Then $\widehat\mu_\infty$ has the same two properties (each $w_S$ is continuous). For a
finitary $\pi$ moving only points of $[M]$, $(\alpha_\pi)_*\mu^{(N)}=\mu^{(N)}$ for $N\ge M$, since $\{\alpha_\sigma:\sigma\in S_N\}$ is a
group containing $\alpha_\pi$. Hence $(\alpha_\pi)_*\mu_\infty=\mu_\infty$ (push-forward by a homeomorphism is weak* continuous).
Apply Lemma 3.2 to $\mu_\infty$. $\square$

**Lemma 3.4 ($c_0$ in the quotient)** [PROVED]. Let $d'\in D'$, $d'\ge1$, and suppose there is a finite real measure $\nu$
on $[-1,1]$ with $\int\epsilon^kd\nu=0$ for all $k\in D'\setminus\{d'\}$ and $\int\epsilon^{d'}d\nu=1$. Then
$L^1(G)/L^1_{\Lambda_D}$ contains a subspace isomorphic to $c_0$. Hence (KP-A) $L^1_{\Lambda_D}$ is not GT, and (KP-B) it is
uncomplemented in its bidual.

*Proof.* Let $Q:L^1\to L^1/L^1_{\Lambda_D}$ be the quotient map, $B=\{1,\dots,d'-1\}$ ($B=\emptyset$ if $d'=1$),
$S_j=B\cup\{j\}$ for $j\ge d'$ (so $\lvert S_j\rvert=d'$), and $y_j=Q(w_{S_j})$.
*Lower bound.* For each $j$, $f\mapsto\widehat f(w_{S_j})$ has norm $\le1$ on $L^1$ and vanishes on $L^1_{\Lambda_D}$ (since
$d'\in D'$), so it defines a functional of norm $\le1$ on the quotient. Hence $\lvert a_j\rvert\le\lVert\sum_ia_iy_i\rVert$.
*Upper bound.* Let $J=\{d',\dots,d'+n-1\}$, real $a_j\in[-1,1]$ ($j\in J$), and
$h=w_B\prod_{j\in J}(1+a_jr_j)$. The product is $\ge0$ with integral $1$ (independence) and $\lvert w_B\rvert=1$, so
$\lVert h\rVert_1=1$. Also $h=\sum_{T\subset J}(\prod_{j\in T}a_j)\,w_{B\cup T}$. Let $g=\mu_\nu*h$ (Lemma 3.1). Then
$\widehat g(w_S)=(\int\epsilon^{\lvert S\rvert}d\nu)\,\widehat h(w_S)$ is supported on $\{B\cup T\}$, with $\lvert B\cup T\rvert=d'-1+\lvert T\rvert$:
- if $\lvert B\cup T\rvert\in D'\setminus\{d'\}$, then $\widehat g=0$;
- if $\lvert B\cup T\rvert=d'$, then $T=\{j\}$ and $\widehat g(w_{S_j})=a_j$;
- the remaining $S$ have $\lvert S\rvert\in D$.

So $g-\sum_{j\in J}a_jw_{S_j}\in L^1_{\Lambda_D}$, and $\lVert\sum a_jy_j\rVert\le\lVert g\rVert_1\le\lVert\nu\rVert$. For complex $a_j$ with
$\lvert a_j\rvert\le1$, split into real and imaginary parts: $\lVert\sum a_jy_j\rVert\le2\lVert\nu\rVert$. So $(y_j)$ is equivalent
to the unit vector basis of $c_0$. $\square$

**Lemma 3.5 (Muntz)** [PROVED; classical]. Let $K\subset\mathbb N_0$.
(a) If $\sum_{k\in K,k\ge1}1/k=\infty$, then every finite real measure $\rho$ on $[0,1]$ with $\int t^kd\rho=0$ for all
$k\in K\setminus\{0\}$ is a multiple of $\delta_0$.
(b) If $\sum_{k\in K,k\ge1}1/k<\infty$ and $m\in\mathbb N\setminus K$ ($m\ge1$), then $t^m$ is not in the uniform closure of
$\operatorname{span}\{t^k:k\in K\}$ in $C[0,1]$.

*Proof.* For distinct reals $b_1,\dots,b_n>-\tfrac12$ and $a>-\tfrac12$, $a\notin\{b_i\}$,
$$\operatorname{dist}_{L^2[0,1]}\bigl(t^a,\operatorname{span}\{t^{b_1},\dots,t^{b_n}\}\bigr)=(2a+1)^{-1/2}\prod_{i=1}^n\frac{\lvert a-b_i\rvert}{a+b_i+1}.\tag{4.1}$$
Indeed the squared distance is $\det\mathcal G(b_1,\dots,b_n,a)/\det\mathcal G(b_1,\dots,b_n)$ for the Gram matrix
$\mathcal G(c)_{ij}=\langle t^{c_i},t^{c_j}\rangle=1/(c_i+c_j+1)$. Cauchy's determinant
$\det[1/(x_i+y_j)]=\prod_{i<j}(x_j-x_i)(y_j-y_i)/\prod_{i,j}(x_i+y_j)$ with $x_i=y_i=c_i+\tfrac12$ gives
$\det\mathcal G(c)=\prod_{i<j}(c_j-c_i)^2/\prod_{i,j}(c_i+c_j+1)$, and the ratio is $\prod_i(a-b_i)^2/((2a+1)\prod_i(a+b_i+1)^2)$.
(Exact check on four cases: `scripts/sanity_checks.out`, part 1.)
(a) Fix an integer $m\ge1$, $m\notin K$. Let $k_1<k_2<\dots$ be the elements of $K\setminus\{0\}$. By (4.1) with $a=m-1$,
$b_i=k_i-1$, $\operatorname{dist}_{L^2}(t^{m-1},\operatorname{span}\{t^{k_i-1}:i\le n\})=(2m-1)^{-1/2}\prod_{i\le n}\lvert m-k_i\rvert/(m+k_i-1)$.
For $k_i>m$ the factor is $1-(2m-1)/(m+k_i-1)\le\exp(-(2m-1)/(m+k_i-1))$, and $\sum_i1/k_i=\infty$, so this tends to $0$.
Given $\eta>0$, choose $c_i$ with $\lVert t^{m-1}-\sum_ic_it^{k_i-1}\rVert_{L^2}<\eta$. Integrating from $0$ to $t$ and using
Cauchy-Schwarz on $[0,1]$: $\sup_t\lvert t^m/m-\sum_ic_it^{k_i}/k_i\rvert<\eta$. So $t^m$ is in the uniform closure of
$\operatorname{span}\{t^k:k\in K\setminus\{0\}\}$, and $\int t^md\rho=0$ for every integer $m\ge1$. Polynomials vanishing at $0$
are dense in $\{f\in C[0,1]:f(0)=0\}$, so $\rho$ annihilates this space, hence $\lvert\rho\rvert((0,1])=0$ and
$\rho=\rho(\{0\})\delta_0$.
(b) Let $k_1<k_2<\dots$ enumerate $K$. By (4.1), for every $n$,
$\operatorname{dist}_{L^2}(t^m,\operatorname{span}\{t^{k_i}:i\le n\})\ge(2m+1)^{-1/2}\prod_{i=1}^\infty\lvert m-k_i\rvert/(m+k_i+1)=:c$. Each
factor lies in $(0,1)$ since $m\notin K$, and $\sum_i(1-\text{factor})<\infty$ because the factor is
$1-(2m+1)/(m+k_i+1)$ for $k_i>m$. So $c>0$. Since $\lVert\cdot\rVert_{L^2[0,1]}\le\lVert\cdot\rVert_{C[0,1]}$, the uniform distance from
$t^m$ to $\operatorname{span}\{t^k:k\in K\}$ is at least $c$. $\square$

### 4.2 Proof of Theorem 3

**(1)$\Rightarrow$(2).** Theorem 1 gives quasi-Cohen. If the quotient contained $c_0$, it would contain $\ell^n_\infty$
uniformly, and (KP-A) would contradict (1).

**(2)$\Rightarrow$(3).** Assume (2). Let $\nu_0$ be as in Lemma 3.3. Let $\rho_e$ be the image of $\nu_0$ under
$\epsilon\mapsto\epsilon^2$, and $\rho_o$ the image of the real measure $\epsilon\,d\nu_0(\epsilon)$ under $\epsilon\mapsto\epsilon^2$. These are finite
real measures on $[0,1]$ with
$$\int t^jd\rho_e=\int\epsilon^{2j}d\nu_0,\qquad\int t^jd\rho_o=\int\epsilon^{2j+1}d\nu_0,\qquad\rho_o(\{0\})=\int_{\{0\}}\epsilon\,d\nu_0=0 .$$

*Step A: every $d'\in D'$ with $d'\ge1$ is approximable.* By (2) and Lemma 3.4, for such $d'$ there is no real $\nu$ with
$\int\epsilon^kd\nu=0$ ($k\in D'\setminus\{d'\}$) and $\int\epsilon^{d'}d\nu=1$. By the Hahn-Banach theorem in the real space
$C_{\mathbb R}[-1,1]$ and the Riesz representation theorem, $\epsilon^{d'}$ lies in the uniform closure of
$\operatorname{span}\{\epsilon^k:k\in D'\setminus\{d'\}\}$. The parity projection $f\mapsto(f(\epsilon)+(-1)^{d'}f(-\epsilon))/2$ has norm $1$, fixes
$\epsilon^{d'}$, fixes $\epsilon^k$ for $k\equiv d'\pmod 2$ and kills the other monomials. So $\epsilon^{d'}$ is in the closure of
$\operatorname{span}\{\epsilon^k:k\in D'\setminus\{d'\},\ k\equiv d'\pmod2\}$, and restricting to $[0,1]$, Lemma 3.5(b) gives
$$\sum_{k\in D',\ k\equiv d'\,(2),\ k\ne d',\ k\ge1}\frac1k=\infty .\tag{4.2}$$

*Step B: even levels.* Suppose $D'$ contains an even $d'\ge2$. By (4.2), $\sum_{j\ge1:\,2j\in D'}1/j=\infty$. Since
$\int t^jd\rho_e=0$ whenever $2j\in D'$, Lemma 3.5(a) (with $K=\{j:2j\in D'\}$) gives $\rho_e=c\delta_0$. So
$\int\epsilon^{2j}d\nu_0=0$ for all $j\ge1$, and no even $k\ge2$ lies in $D$: $D\cap\mathbb E\subset\{0\}$. If $D'$ contains no even
$d'\ge2$, then $D\supset\mathbb E\setminus\{0\}$. In both cases $D\cap\mathbb E$ is one of the four sets in (3).

*Step C: odd levels.* Suppose $D'$ contains an odd $d'$. By (4.2), $\sum_{k\in D'\cap\mathbb O}1/k=\infty$, hence
$\sum_{j\ge1:\,2j+1\in D'}1/j=\infty$. Lemma 3.5(a) applied to $\rho_o$ (with $K=\{j:2j+1\in D'\}$) gives $\rho_o=c\delta_0$, and
$c=\rho_o(\{0\})=0$. So $\int\epsilon^{2j+1}d\nu_0=0$ for all $j\ge0$, and $D\cap\mathbb O=\emptyset$. If $D'$ contains no odd number,
then $D\supset\mathbb O$.

**(3)$\Rightarrow$(4) and (3)$\Rightarrow$(5).** $\Gamma_e=\{w_S:\lvert S\rvert\text{ even}\}$ is a subgroup of index 2 (since
$\lvert S\triangle T\rvert\equiv\lvert S\rvert+\lvert T\rvert$), $\Gamma_o=\Gamma\setminus\Gamma_e$ is its coset, and $\{w_\emptyset\}$ is the trivial
subgroup. Under (3), $\Lambda_D$ is a union of one of $\emptyset,\{w_\emptyset\},\Gamma_e\setminus\{w_\emptyset\},\Gamma_e$ with one of
$\emptyset,\Gamma_o$, so $\Lambda_D\in\mathcal R(\Gamma)$. Explicitly, with $e=(1,1,\dots)$, $-e=(-1,-1,\dots)\in G$:
$\widehat\delta_e(w_S)=1$, $\widehat\delta_{-e}(w_S)=(-1)^{\lvert S\rvert}$ and $\widehat{dx}=1_{\{w_\emptyset\}}$, so
$1_{\Gamma_e}=((\delta_e+\delta_{-e})/2)^\wedge$, $1_{\Gamma_o}=((\delta_e-\delta_{-e})/2)^\wedge$, and $1_{\Lambda_D}=\widehat\mu$ for a combination
$\mu$ of $\delta_e,\delta_{-e},dx$. Then $f\mapsto\mu*f$ is a bounded projection onto $L^1_{\Lambda_D}$.

**(4)$\Rightarrow$(5).** The indicator of a coset $\gamma_0+H$ is the transform of $\gamma_0\,m_{H^\perp}$ ($m_{H^\perp}$ the Haar
probability of $H^\perp$). Transforms of measures form an algebra containing $1$, and Boolean operations are
$1_{A\cap B}=1_A1_B$, $1_{\Gamma\setminus A}=1-1_A$. So $1_\Lambda=\widehat\mu$ for $\Lambda\in\mathcal R(\Gamma)$, and $f\mapsto\mu*f$ is a projection.

**(5)$\Rightarrow$(1).** (G1) and (G3).

**The isomorphism statement.** If $L^1_{\Lambda_D}\cong L^1(G)$, then (1) holds by (G1)-(G2), so (3) holds; and
$D\not\subset\{0\}$ since $L^1_{\Lambda_D}$ is infinite-dimensional. Conversely, the six sets allowed by (3) with
$D\not\subset\{0\}$ give $L^1_\Gamma=L^1(G)$; $L^1_{\Gamma_e}$, the functions with $f(-x)=f(x)$, which is isometric to
$L^1(G/\{e,-e\})$, the $L^1$ space of a non-atomic separable probability space, hence isometric to $L^1[0,1]\cong
L^1(G)$; $L^1_{\Gamma_o}=r_1L^1_{\Gamma_e}$ (multiplication by $r_1$ is an isometry of $L^1$ exchanging parities); and the
hyperplanes $L^1_{\Gamma\setminus\{w_\emptyset\}}$, $L^1_{\Gamma_e\setminus\{w_\emptyset\}}$ and the space
$L^1_{\Gamma_o\cup\{w_\emptyset\}}=L^1_{\Gamma_o}\oplus\mathbb C$. These are isomorphic to $L^1$ because $L^1\cong L^1\oplus\mathbb C$
($L^1\cong Z\oplus\ell_1$ for some $Z$, since $L^1$ contains a complemented copy of $\ell_1$; and $\ell_1\cong\ell_1\oplus\mathbb C$),
and any two closed hyperplanes of a Banach space are isomorphic. $\square$

*Where the two obstructions come from.* Step B/C uses the obstruction "not quasi-Cohen" (Theorem 1) exactly when
$D'$ is Muntz-dense in a parity class in which $D$ has a level $\ge2$ (even) or $\ge1$ (odd). Lemma 3.4 uses the
obstruction "$c_0$ in the quotient" (Kalton-Pelczynski) when some level $d'\ge1$ of $D'$ is Muntz-isolated in its
parity class. Theorem 3 says that these two cases cover every radial set outside the coset ring.

**Remark 3.6 (any infinite index set)** [PROVED]. Theorem 3, with the same list (1)-(5), the same condition (3) and the
same isomorphism statement, holds for $G_I=\{-1,1\}^I$ with $I$ any infinite set; there $\Gamma_I=\{w_S:S\subset I\text{ finite}\}$
and $\Lambda_D=\{w_S:\lvert S\rvert\in D\}$. *Proof.* The proofs of (3)$\Rightarrow$(4)$\Rightarrow$(5)$\Rightarrow$(1) and of the isomorphism
statement use nothing about $I$ beyond infiniteness ($G_I/\{\pm e\}$ need not be metrizable, but $L^1_{\Gamma_e}\cong L^1(G_I)$
still holds: $f\mapsto f\circ\tau$, with $\tau(x)=(x_{i_0}x_i)_{i\ne i_0}$ for a fixed $i_0\in I$, is an isometry of $L^1(G_{I\setminus\{i_0\}})$
onto the even functions $L^1_{\Gamma_e}(G_I)$, because $\tau$ pushes Haar measure to Haar measure and $f\circ\tau$ is even;
and $G_{I\setminus\{i_0\}}\cong G_I$). For (1)$\Rightarrow$(3), fix a countably infinite $I_0\subset I$ and let $m$ be the Haar
probability of the subgroup $\{x:x_i=1\ (i\in I_0)\}$, so $\widehat m=1_{\Gamma_{I_0}}$. Then $f\mapsto f*m$ is a norm-one projection of
$L^1_{\Lambda_D}(G_I)$ onto $L^1_{\Lambda_D\cap\Gamma_{I_0}}(G_I)$, and the latter is isometric to $L^1_{\Lambda_D^{(I_0)}}(G_{I_0})$ (functions of
the $I_0$-coordinates), where $\Lambda_D^{(I_0)}$ is the radial set of the same $D$ in $G_{I_0}\cong\{-1,1\}^{\mathbb N}$. By (G3) and (G2) it
is GT, and Theorem 3 for $\{-1,1\}^{\mathbb N}$ gives (3). For (2)$\Rightarrow$(3) reduce in the same way. If $\mu\in M_{\Lambda_D}$ has
$\widehat\mu\ge1$ on $\Lambda_D$, then $\mu*m$ does the same for $\Lambda_D\cap\Gamma_{I_0}$. Moreover $f\mapsto f+L^1_{\Lambda_D}$ maps
$L^1(G_I)*m$ into $L^1(G_I)/L^1_{\Lambda_D}$ with kernel $L^1_{\Lambda_D}*m$, and it induces an isometric embedding of the quotient
$L^1(G_I)*m\,/\,L^1_{\Lambda_D}*m$, which is isometric to $L^1(G_{I_0})/L^1_{\Lambda_D^{(I_0)}}$. (For $f=f*m$ and $g\in L^1_{\Lambda_D}$,
$\lVert f-g\rVert_1\ge\lVert f-g*m\rVert_1$.) So (2) for $I$ gives (2) for $I_0$. $\square$

---------------------------------------------------------------------------------------------------------------

## 5. Theorem 4: product sets

**Theorem 4** [PROVED]. Let $H_n$ ($n\ge1$) be finite abelian groups, $G=\prod_nH_n$, $\Gamma=\bigoplus_n\widehat H_n$, and
$0\in A_n\subset\widehat H_n$. Let $\Lambda=\{\gamma\in\Gamma:\gamma_n\in A_n\ \forall n\}$. If
$\sum_n\log(\lvert A_n\rvert/\theta(A_n))=\infty$ (with $\theta$ computed on $H_n$), then $\Lambda$ is not quasi-Cohen; hence
$L^1_\Lambda(G)$ is not GT and not isomorphic to $L^1(G)$. This applies whenever $A_n=A$ for all $n$, with $0\in A\subset\widehat H$
and $A$ not a subgroup.

*Proof.* $F_N=\{\gamma:\gamma_n=0\ (n>N)\}$ is a finite subgroup with $G/F_N^\perp=\prod_{n\le N}H_n$ and
$\Lambda\cap F_N=A_1\times\dots\times A_N$. If $\Lambda$ were quasi-Cohen with constant $C$, Proposition 2.1 and Lemma 2.2(c) would
give $\prod_{n\le N}\lvert A_n\rvert\le C\prod_{n\le N}\theta(A_n)$ for all $N$, contradicting the divergence. If $A_n=A$, Lemma
2.2(b) gives $\theta(A)<\lvert A\rvert$, because a coset containing $0$ is a subgroup. $\square$

Examples (Examples 2.3). (i) $H=(\mathbb Z/2)^2$: $G=H^{\mathbb N}$ is the Cantor group with coordinates paired, and
$\Lambda=\{w_S:\lvert S\cap\{2i-1,2i\}\rvert\le1\ \forall i\}$ is not quasi-Cohen ($\lvert A\rvert/\theta(A)=3/2$). (ii) $G=(\mathbb Z/3)^{\mathbb N}$,
$\Lambda=\{\gamma\in\bigoplus\mathbb Z/3:\gamma_n\in\{0,1\}\}$ ($\lvert A\rvert/\theta(A)=4/3$).

These are the "products of independent pieces" suggested as candidates in the kickoff. Since $L^1_\Lambda$ is built from
the finite-dimensional spaces $L^1_A(H)$ in a tensor-product fashion, one might hope that it is isomorphic to $L^1$.
Theorem 4 shows that none of these is a counterexample.

---------------------------------------------------------------------------------------------------------------

## 6. Theorems 5-9: random sets, Fourier-uniform sets, edges, Paley level sets, Hamming-radial sets

**Theorem 5** [PROVED]. Fix $p\in(0,1)$.
(a) Let $\Gamma$ be a countable abelian group that is the union of finite subgroups $F_1\subsetneq F_2\subsetneq\cdots$ (for
example $\bigoplus_n\mathbb Z/q_n$; $G=\widehat\Gamma$, e.g. the Cantor group). Let $\Lambda\subset\Gamma$ contain each $\gamma$ independently
with probability $p$. Then almost surely $\Lambda$ is not quasi-Cohen, so $L^1_\Lambda(G)$ is not GT.
(b) The same holds for $\Gamma=\mathbb Z$, $G=\mathbb T$.

*Proof.* (a) Let $n_N=\lvert F_N\rvert$; then $n_N\ge2^{N-1}$. Put $\xi_\gamma=1_\Lambda(\gamma)-p$: independent, mean $0$, with
values in an interval of length $1$. Let $\Phi_N=(1-p)^{-1}\sum_{\gamma\in F_N}\xi_\gamma\gamma$, so $\widehat\Phi_N=1$ on $\Lambda\cap F_N$.
For each of the $n_N$ points $x$ of $G/F_N^\perp$, Hoeffding's inequality applied to the real and imaginary parts of
$\sum_\gamma\xi_\gamma\gamma(x)$ (coefficients of modulus $\le1$) gives
$P(\lvert\sum_\gamma\xi_\gamma\gamma(x)\rvert\ge\sqrt2s)\le4e^{-2s^2/n_N}$. With $s^2=n_N\log n_N$ and a union bound,
$P(\lVert(1-p)\Phi_N\rVert_\infty\ge\sqrt{2n_N\log n_N})\le4/n_N$, which is summable. Also
$P(\lvert\Lambda\cap F_N\rvert<pn_N/2)\le e^{-p^2n_N/2}$, also summable. By Borel-Cantelli, almost surely for all large $N$:
$\lvert\Lambda\cap F_N\rvert\ge pn_N/2$ and $\theta(\Lambda\cap F_N)\le\lVert\Phi_N\rVert_\infty\le(1-p)^{-1}\sqrt{2n_N\log n_N}$ (Proposition
2.1). If $\Lambda$ were quasi-Cohen with some constant $C$, Proposition 2.1 would give
$pn_N/2\le C(1-p)^{-1}\sqrt{2n_N\log n_N}$ for all large $N$, which is false. The exceptional event does not depend on $C$.
(b) Let $L=2M$ and $\Phi_M=(1-p)^{-1}\sum_{\lvert k\rvert\le L}\xi_ke_k$, $\xi_k=1_\Lambda(k)-p$; $\widehat\Phi_M=1$ on $\Lambda\cap[-L,L]$.
$P_M=\sum_{\lvert k\rvert\le L}\xi_ke_k$ has $\lVert P_M'\rVert_\infty\le\sum\lvert k\rvert\le3L^2$, so on a grid of $10L^2$ equally
spaced points the maximum of $\lvert P_M\rvert$ is at least $\lVert P_M\rVert_\infty-1$. As in (a), with
$s^2=2(2L+1)\log L$, $P(\max_{\rm grid}\lvert P_M\rvert\ge\sqrt2s)\le40L^2\cdot L^{-4}$, summable in $M$. Also
$\lvert\Lambda\cap[-M,M]\rvert\ge pM$ eventually, almost surely. Proposition 2.5 then gives, for a quasi-Cohen constant $C$,
$pM\le3C(1-p)^{-1}(2\sqrt{(2L+1)\log L}+1)$ for all large $M$, which is false. $\square$

The proof of (a) shows more generally: if along finite subgroups $F_N$ with $\lvert F_N\rvert\to\infty$ one has
$\lvert\Lambda\cap F_N\rvert\ge c\lvert F_N\rvert$ and $\inf\{\lVert\Phi\rVert_\infty:\widehat\Phi=1\text{ on }\Lambda\cap F_N\}=o(\lvert F_N\rvert)$, then $\Lambda$ is not
quasi-Cohen. By the last part of Proposition 2.1, the second condition holds if
$\lvert\Lambda\cap F_N\rvert\le(1-c)\lvert F_N\rvert$ and $\max_{x\notin F_N^\perp}\lvert D_{\Lambda\cap F_N}(x)\rvert=o(\lvert F_N\rvert)$ (Fourier uniformity).

### 6.1 Fourier-uniform sets in $\mathbb Z$

**Theorem 6** [PROVED]. Let $\Lambda\subset\mathbb Z$ and $\delta\in(0,1)$, and suppose
$$\varepsilon(L):=\frac1L\sup_{t\in\mathbb R}\Bigl\lvert\sum_{\lvert n\rvert\le L}(1_\Lambda(n)-\delta)e^{int}\Bigr\rvert\longrightarrow0\qquad(L\to\infty).$$
Then $\Lambda$ is not quasi-Cohen (for $G=\mathbb T$). Hence $L^1_\Lambda(\mathbb T)$ is not GT, not isomorphic to $L^1$, and Problem 5
has a positive answer for $\Lambda$. The hypothesis holds for $\Lambda=\{n\in\mathbb Z:\{n^2\alpha\}<\beta\}$ whenever $\alpha$ is irrational and
$\beta\in(0,1)$, with $\delta=\beta$ (Example 6.2).

*Proof.* Taking $t=0$: $\lvert\Lambda\cap[-M,M]\rvert\ge\delta(2M+1)-M\varepsilon(M)$. Let $L=2M$ and
$\Phi=(1-\delta)^{-1}\sum_{\lvert n\rvert\le L}(1_\Lambda(n)-\delta)e_n$. Then $\widehat\Phi(n)=1$ for $n\in\Lambda\cap[-L,L]$ and
$\lVert\Phi\rVert_\infty\le(1-\delta)^{-1}L\varepsilon(L)$, so $\theta(\Lambda\cap[-2M,2M])\le(1-\delta)^{-1}2M\varepsilon(2M)$ by Proposition 2.1.
If $\Lambda$ were quasi-Cohen with constant $C$, Proposition 2.5 would give
$\delta(2M+1)-M\varepsilon(M)\le3C(1-\delta)^{-1}2M\varepsilon(2M)$ for all $M$. Dividing by $M$ and letting $M\to\infty$ gives
$2\delta\le0$, a contradiction. The rest follows from Corollary 1.1. $\square$

**Lemma 6.1 (van der Corput)** [PROVED; classical]. Let $a\in\mathbb R$ with $2a\notin\mathbb Q$. Then
$\sup_{\tau\in\mathbb R}\lvert\sum_{\lvert n\rvert\le L}e(an^2+n\tau)\rvert=o(L)$, where $e(x)=e^{2\pi ix}$.

*Proof.* Let $S$ be the sum. Writing $n=m+h$,
$$\lvert S\rvert^2=\sum_{\lvert h\rvert\le2L}e(ah^2+h\tau)\sum_{m\in I_h}e(2ahm),$$
where $I_h=\{m:\lvert m\rvert\le L,\ \lvert m+h\rvert\le L\}$ is a set of at most $2L+1$ consecutive integers. A geometric sum over
consecutive integers satisfies $\lvert\sum_me(\vartheta m)\rvert\le\min(\#,1/\lvert\sin\pi\vartheta\rvert)\le\min(\#,1/(2\lVert\vartheta\rVert))$, with
$\lVert\cdot\rVert$ the distance to $\mathbb Z$. So
$$\lvert S\rvert^2\le W(L):=\sum_{\lvert h\rvert\le2L}\min\bigl(2L+1,\ 1/(2\lVert2ah\rVert)\bigr),$$
which does not depend on $\tau$. Fix $\eta\in(0,1/2)$. Since $2a$ is irrational, $(2ah)_h$ is equidistributed mod 1 (Weyl), so the
number of $h\in[-2L,2L]$ with $\lVert2ah\rVert<\eta$ is $(4L+1)(2\eta+o(1))$. These $h$ contribute at most
$(4L+1)(2\eta+o(1))(2L+1)$ to $W(L)$, and the other $h$ at most $(4L+1)/(2\eta)$. Hence
$\limsup_LW(L)/L^2\le16\eta$ for every $\eta$, so $W(L)=o(L^2)$. $\square$

**Example 6.2** [PROVED]. Let $\alpha\notin\mathbb Q$, $\beta\in(0,1)$, $x_n=\{n^2\alpha\}$, $I=[0,\beta)\subset\mathbb R/\mathbb Z$ and
$\Lambda=\{n:x_n\in I\}$. Then $\varepsilon(L)\to0$ with $\delta=\beta$.

*Proof.* Fix $\eta\in(0,\min(\beta,1-\beta)/2)$. Let $\varphi$ be the continuous 1-periodic function equal to $1$ on
$[\eta,\beta-\eta]$ and to $0$ on $[\beta+\eta,1-\eta]$, and linear on $[-\eta,\eta]$ (from $0$ to $1$) and on $[\beta-\eta,\beta+\eta]$
(from $1$ to $0$). Then $\int_0^1\varphi=\beta$. Let $\psi$ be the sum of the two 1-periodic tents of height $1$ and half-width
$\eta$ centred at $0$ and at $\beta$; then $\int_0^1\psi=2\eta$ and $\lvert1_I-\varphi\rvert\le\psi$ pointwise. (For $x\in(-\eta,0)$:
$\lvert1_I-\varphi\rvert=(x+\eta)/(2\eta)\le(x+\eta)/\eta=\psi(x)$; for $x\in[0,\eta)$: $\lvert1_I-\varphi\rvert=(\eta-x)/(2\eta)\le\psi(x)$; the same at
$\beta$; elsewhere $1_I=\varphi$.) By Fejer's theorem choose trigonometric polynomials $P,R$ with $\lVert\varphi-P\rVert_\infty\le\eta$ and
$\lVert\psi-R\rVert_\infty\le\eta$; then $\lvert\widehat P(0)-\beta\rvert\le\eta$ and $\widehat R(0)\le3\eta$. For $\lvert c_n\rvert\le1$,
$$\Bigl\lvert\sum_{\lvert n\rvert\le L}(1_I(x_n)-\beta)c_n\Bigr\rvert\le\Bigl\lvert\sum_n(P(x_n)-\widehat P(0))c_n\Bigr\rvert+2\eta(2L+1)+\sum_n\bigl(R(x_n)+\eta\bigr).$$
Since $e(jx_n)=e(jn^2\alpha)$,
$\sum_n(P(x_n)-\widehat P(0))c_n=\sum_{j\ne0}\widehat P(j)\sum_ne(jn^2\alpha)c_n$ and
$\sum_nR(x_n)=(2L+1)\widehat R(0)+\sum_{j\ne0}\widehat R(j)\sum_ne(jn^2\alpha)$. Both $j$-sums are finite. Take $c_n=e^{int}$. By Lemma 6.1
with $a=j\alpha$, each inner sum is $o(L)$ uniformly in $t$. Hence $\limsup_L\varepsilon(L)\le(2+3+1)\cdot2\eta=12\eta$ for every $\eta$. $\square$

*Remark.* Linear Bohr sets $\{n:\{n\alpha\}<\beta\}$ do not satisfy the hypothesis of Theorem 6 (the sum has peaks of size
$\asymp L$ at some $t\in2\pi\alpha\mathbb Z$), but they are covered by Theorem 7.

### 6.2 Theorem 7: an edge criterion

**Theorem 7** [PROVED]. Let $G$ be a compact abelian group and $\Lambda\subset\Gamma$ (written additively). Let $n\ge1$ and
$\gamma_0,\gamma_1\in\Gamma$ with
$$\gamma_0-j\gamma_1\in\Lambda\quad\text{and}\quad\gamma_0+j\gamma_1\notin\Lambda\qquad(j=1,\dots,n).$$
(This forces $\gamma_1$ to have order $>2n$: if $k\gamma_1=0$ with $1\le k\le2n$, then $j=\lceil k/2\rceil$ and $j'=k-j$ satisfy
$\gamma_0-j\gamma_1=\gamma_0+j'\gamma_1$; if $j'\ge1$ this point would be both in and out of $\Lambda$, and if $j'=0$, i.e. $k=1$, then
$\gamma_1=0$ and $\gamma_0-\gamma_1=\gamma_0+\gamma_1$.) Then every $\mu\in M_\Lambda$ with $\widehat\mu\ge1$ on $\Lambda$ has
$\lVert\mu\rVert\ge H_n/(2(1+\pi))$, where $H_n=\sum_{j\le n}1/j$. Hence, if such $\gamma_0,\gamma_1$ exist for every $n$, then $\Lambda$ is not
quasi-Cohen, $L^1_\Lambda(G)$ is not GT, and Problem 5 has a positive answer for $\Lambda$.

*Proof.* Let $\psi(t)=\sum_{j=1}^n\frac{e^{-ijt}-e^{ijt}}{2j}=-i\sum_{j=1}^n\frac{\sin jt}{j}$ and $\kappa=\sup_t\lvert\psi(t)\rvert$.
Claim: $\kappa\le1+\pi$. By oddness and periodicity take $t\in(0,\pi)$, and let $m=\lfloor1/t\rfloor$. Then
$\lvert\sum_{j\le\min(m,n)}\sin(jt)/j\rvert\le mt\le1$. For $j>m$ use Abel summation with $B_k=\sum_{j=m+1}^k\sin jt$, which
satisfies $\lvert B_k\rvert\le1/\sin(t/2)\le\pi/t$:
$\lvert\sum_{j=m+1}^n\sin(jt)/j\rvert\le(\pi/t)\bigl(\tfrac1n+\sum_{j=m+1}^{n-1}(\tfrac1j-\tfrac1{j+1})\bigr)=\frac{\pi}{t(m+1)}<\pi$.
Now put $\Phi=\sum_{j=1}^n\frac1{2j}\bigl[(\gamma_0-j\gamma_1)-(\gamma_0+j\gamma_1)\bigr]$, a trigonometric polynomial on $G$ (each
bracket is a difference of two characters). Writing $\gamma_1(x)=e^{it}$ gives $(\gamma_0\mp j\gamma_1)(x)=\gamma_0(x)e^{\mp ijt}$, so
$\Phi(x)=\gamma_0(x)\psi(t)$ and $\lVert\Phi\rVert_\infty\le\kappa$. Since $\int\bar\chi\,d\mu=\widehat\mu(\chi)$ for every character $\chi$ and the
coefficients $1/(2j)$ are real,
$$\int\overline\Phi\,d\mu=\sum_{j=1}^n\frac{\widehat\mu(\gamma_0-j\gamma_1)-\widehat\mu(\gamma_0+j\gamma_1)}{2j}=\sum_{j=1}^n\frac{\widehat\mu(\gamma_0-j\gamma_1)}{2j}\ge\frac{H_n}2 .$$
Hence $H_n/2\le\kappa\lVert\mu\rVert$. Since $H_n\to\infty$, no single $\mu$ works for all $n$. The rest is Corollary 1.1. $\square$

**Corollary 7.1** [PROVED]. Let $G=\mathbb T$, $\Gamma=\mathbb Z$.
(a) If for every $n$ there are $B,d\in\mathbb Z$, $d\ne0$, with $B-jd\in\Lambda$ and $B+jd\notin\Lambda$ for $1\le j\le n$, then $\Lambda$ is not
quasi-Cohen. In particular this holds if for every $n$ there is $B$ with $[B-n,B-1]\subset\Lambda$ and $[B+1,B+n]\cap\Lambda=\emptyset$
($d=1$), or with $[B+1,B+n]\subset\Lambda$ and $[B-n,B-1]\cap\Lambda=\emptyset$ ($d=-1$); the point $B$ itself is unrestricted.
(b) *Littlewood-Paley unions.* For $E\subset\mathbb N_0$ let $\Lambda_E=\{m\in\mathbb Z:2^k\le\lvert m\rvert<2^{k+1}\text{ for some }k\in E\}$. Then
$L^1_{\Lambda_E}(\mathbb T)$ is GT iff $\Lambda_E$ is quasi-Cohen iff $E$ is finite or cofinite iff $\Lambda_E\in\mathcal R(\mathbb Z)$ iff $L^1_{\Lambda_E}$ is
complemented. It is isomorphic to $L^1$ iff $E$ is cofinite.
(c) *Linear Bohr sets.* If $\alpha\notin\mathbb Q$ and $0\le a<b\le1$ with $b-a<1$, then $\Lambda=\{m\in\mathbb Z:\{m\alpha\}\in[a,b)\}$ is not
quasi-Cohen. So $L^1_\Lambda(\mathbb T)$ is not GT.

*Proof.* (a) Theorem 7 with $\gamma_0=B$, $\gamma_1=d$.
(b) If $E$ is finite, $\Lambda_E$ is finite; if $E$ is cofinite, $\mathbb Z\setminus\Lambda_E$ is finite. In both cases $\Lambda_E\in\mathcal R(\mathbb Z)$, and
$L^1_{\Lambda_E}$ is complemented, hence GT by (G1), (G3). It is finite-dimensional in the first case. In the second it has
finite codimension in $L^1$, hence is isomorphic to $L^1$ (closed hyperplanes of $L^1\cong L^1\oplus\mathbb C$ are isomorphic to
$L^1$, see the proof of Theorem 3). If $E$ is infinite and co-infinite, there are infinitely many $k\in E$ with $k+1\notin E$.
Given $n$, pick such a $k$ with $2^k>n$. Then $B=2^{k+1}$ and $d=1$ satisfy (a): $[B-n,B-1]\subset[2^k,2^{k+1})\subset\Lambda_E$ and
$[B+1,B+n]\subset[2^{k+1},2^{k+2})$, which is disjoint from $\Lambda_E$ because $k+1\notin E$. So $\Lambda_E$ is not quasi-Cohen, and $L^1_{\Lambda_E}$ is not GT
(Theorem 1), hence not complemented and not isomorphic to $L^1$.
(c) Fix $n$. Choose $\eta>0$ with $(n+1)\eta<\min(b-a,\,1-(b-a))$. Since $\{d\alpha\}_{d\ge1}$ is dense in $[0,1)$, there is
$d\ge1$ with $\eta':=\{d\alpha\}\in(0,\eta)$. Then there is $B$ with $B\alpha\equiv b+\vartheta\pmod1$ for some $\vartheta\in[0,\eta'/2)$. Modulo 1,
$(B-jd)\alpha\equiv b+\vartheta-j\eta'$, which lies in $[b-n\eta',b)\subset[a,b)$ for $1\le j\le n$. Also $(B+jd)\alpha\equiv b+\vartheta+j\eta'$,
which lies in $[b,b+(n+1)\eta')$. Modulo 1 this interval is disjoint from $[a,b)$ because $(n+1)\eta'<1-(b-a)$. So
$B-jd\in\Lambda$ and $B+jd\notin\Lambda$ for $1\le j\le n$; apply (a). $\square$

**Example 7.2 (squarefree numbers)** [PROVED]. Let $\mathcal Q=\{m\in\mathbb Z:\lvert m\rvert\text{ squarefree}\}$ ($0\notin\mathcal Q$). Then $\mathcal Q$
satisfies Corollary 7.1(a), so $\mathcal Q$ is not quasi-Cohen and $L^1_{\mathcal Q}(\mathbb T)$ is not GT.

*Proof.* Fix $n\ge1$. Let $d=\prod_{q\le n}q^2$ (over primes $q$; $d=1$ if $n=1$), choose distinct primes $p_1,\dots,p_n>2n$, put
$P=\prod_jp_j^2$, and by the Chinese remainder theorem choose $B_0$ with $B_0\equiv-jd\pmod{p_j^2}$ for $j=1,\dots,n$. For every
$B\equiv B_0\pmod P$, $p_j^2\mid B+jd$, so $B+jd\notin\mathcal Q$. It remains to find $B\equiv B_0\pmod P$ with $B>nd$ and $B-jd$
squarefree for $j=1,\dots,n$. For $B\equiv B_0\pmod P$ and a prime $q$:
- if $q\le n$, then $q^2\mid d$, so $q^2\mid B-jd$ iff $q^2\mid B$: one residue class mod $q^2$ is excluded;
- if $q=p_i$, then $B-jd\equiv-(i+j)d\pmod{p_i^2}$ with $0<i+j\le2n<p_i$ and $p_i\nmid d$, so $p_i\nmid B-jd$: nothing is excluded;
- otherwise ($q>n$, $q\notin\{p_i\}$), $q^2\mid B-jd$ for some $j$ iff $B$ lies in one of at most $n$ classes mod $q^2$, and $n<q^2$.

Let $c=\prod_{q\le n}(1-q^{-2})\prod_{q>n}(1-nq^{-2})>0$ (convergent product of positive factors) and fix $z>n$ with
$n\sum_{q>z}q^{-2}<c/2$. Let $M=P\prod_{q\le z,\,q\notin\{p_i\}}q^2$. By the Chinese remainder theorem, the residues mod $M$
that are $\equiv B_0\pmod P$ and avoid the excluded classes for all primes $q\le z$, $q\notin\{p_i\}$, number at least
$(M/P)\,c$. Hence, for $X\to\infty$, at least $(X/P)c-M$ integers $B\in(nd,nd+X]$ satisfy these conditions. Among them,
those with $q^2\mid B-jd$ for some $j\le n$ and some prime $q>z$ (necessarily $q^2\le B\le nd+X$) number at most
$\sum_{z<q\le\sqrt{nd+X}}n\bigl(X/(Pq^2)+1\bigr)\le(X/P)\,c/2+n\sqrt{nd+X}$. For large $X$ this leaves some $B$, and for it every
$B-jd$ ($1\le j\le n$) is a positive squarefree integer. $\square$

The edge criterion is empty in groups of exponent 2 (every $\gamma_1$ has order $\le2$), which is why the Cantor group
needs the arguments of Theorems 3 and 8.

### 6.3 Theorem 8: Paley level sets in the Cantor group

$G=\{-1,1\}^{\mathbb N}$ as in Section 4. For $E\subset\mathbb N$ and $\varepsilon\in\{0,1\}$ let
$$\Lambda_{E,\varepsilon}=\{w_S:S\ne\emptyset,\ \max S\in E\}\cup\{w_\emptyset:\varepsilon=1\}.$$
For $n\ge1$, $\operatorname{span}\{w_S:\max S=n\}=\{r_n\varphi:\varphi\text{ a function of }x_1,\dots,x_{n-1}\}$ is the space of $n$-th martingale
differences for the coordinate filtration. Under the binary-digit identification of $G$ with $[0,1]$ it is the span of the
Haar functions $h_I$ with $\lvert I\rvert=2^{1-n}$. View $\Gamma$ as the $\mathbb F_2$-vector space with basis $e_j=w_{\{j\}}$, and let
$U_N$ be the finite group of automorphisms $T$ of $\Gamma$ with $Te_j=e_j$ for $j>N$ and $Te_j\in e_j+\operatorname{span}\{e_i:i<j\}$ for $j\le N$.
Put $U=\bigcup_NU_N$.

**Theorem 8** [PROVED]. The $U$-invariant subsets of $\Gamma$ are exactly the sets $\Lambda_{E,\varepsilon}$. For $\Lambda=\Lambda_{E,\varepsilon}$ the following
are equivalent: (1) $L^1_\Lambda(G)$ is GT; (2) $\Lambda$ is quasi-Cohen; (3) $E$ is finite or cofinite; (4) $\Lambda\in\mathcal R(\Gamma)$; (5) $L^1_\Lambda$
is complemented. Moreover $L^1_\Lambda\cong L^1(G)$ iff $E$ is cofinite. Equivalently: for $E\subset\mathbb N$ infinite and co-infinite,
the closed span in $L^1[0,1]$ of the Haar functions of the generations $\lvert I\rvert=2^{1-n}$, $n\in E$ (with or without the
constants), is not a GT space. Hence it is neither isomorphic to $L^1$ nor complemented.

*Proof.* *Orbits.* Each $T\in U$ preserves $\max S$. The top index $n=\max S$ of $S=\sum_{i\in S}e_i$ occurs only in
$Te_n\in e_n+\operatorname{span}\{e_i:i<n\}$ (or $Te_n=e_n$), and every other $Te_i$, $i\in S$, involves only indices $\le i<n$. Conversely,
if $\max S=n\le N$, the $T\in U_N$ whose $n$-th column is $S$ and whose other columns are those of the identity maps $e_n$
to $S$. So the $U$-orbits are $\{\emptyset\}$ and the level sets $\{\max S=n\}$.

(1)$\Rightarrow$(2) is Theorem 1. (3)$\Rightarrow$(4): $\Lambda$ or $\Gamma\setminus\Lambda$ is finite. (4)$\Rightarrow$(5)$\Rightarrow$(1): as in Theorem 3. The
isomorphism statement follows as in Corollary 7.1(b).

(2)$\Rightarrow$(3). Let $\mu_0\in M_\Lambda$ with $\widehat\mu_0\ge1$ on $\Lambda$, $\lVert\mu_0\rVert\le C$. Each $T\in\mathrm{Aut}(\Gamma)$ is dual to a continuous
automorphism $\alpha_T$ of $G$ with $((\alpha_T)_*\mu)^\wedge(\gamma)=\widehat\mu(T\gamma)$. Let $\mu^{(N)}=\lvert U_N\rvert^{-1}\sum_{T\in U_N}(\alpha_T)_*\mu_0$. Since $T$
preserves $\Lambda$, $\widehat{\mu^{(N)}}$ is $\ge1$ on $\Lambda$ and $0$ off $\Lambda$, and $\lVert\mu^{(N)}\rVert\le C$. Let $\mu$ be a weak* limit point. Then
$\widehat\mu\ge1$ on $\Lambda$, $\widehat\mu=0$ off $\Lambda$, and $\widehat\mu(T\gamma)=\widehat\mu(\gamma)$ for $T\in U$, because $U_M\subset U_N$ for $M\le N$ and
averaging over the group $U_N$ is $U_M$-invariant. By the orbit description, $\widehat\mu(w_S)=c(\max S)$ for $S\ne\emptyset$ and
$\widehat\mu(w_\emptyset)=c_0$, with real $c(p)\ge1$ for $p\in E$, $c(p)=0$ for $p\notin E$, and $c_0\ge1$ if $\varepsilon=1$, $c_0=0$ if $\varepsilon=0$.

Let $\pi_N\mu$ be the image of $\mu$ on $\{-1,1\}^N$, so $\lVert\pi_N\mu\rVert\le C$. Its density with respect to the uniform probability is
$$g_N(x)=c_0+\sum_{n=1}^Nc(n)\sum_{\max S=n}w_S(x)=c_0+\sum_{n=1}^Nc(n)\,x_n\prod_{j<n}(1+x_j).$$
Let $p(x)=\min\{j\le N:x_j=-1\}$ ($p=N+1$ if there is none); $P(p=j)=2^{-j}$ for $j\le N$. Since $\prod_{j<n}(1+x_j)=2^{n-1}$ if $n\le p$
and $0$ otherwise, $g_N=s_j-c(j)2^{j-1}$ on $\{p=j\}$ ($j\le N$) and $g_N=s_{N+1}$ on $\{p=N+1\}$, where
$s_j=c_0+\sum_{n<j}c(n)2^{n-1}$. Put $t_j=2^{1-j}s_j$. Then $t_1=c_0$, $t_{j+1}=(t_j+c(j))/2$, and $s_j-c(j)2^{j-1}=2^j(t_j-t_{j+1})$. So
$$\lVert\pi_N\mu\rVert=\sum_{j=1}^N\lvert t_j-t_{j+1}\rvert+\lvert t_{N+1}\rvert\le C\qquad\text{for all }N.$$
(The identity is checked exactly against the Walsh expansion for $N\le8$ in `scripts/sanity_checks.out`, part 5.)
All $t_j\ge0$, since $t_1\ge0$ and $c\ge0$. If $E$ were infinite and co-infinite, there would be infinitely many $j\in E$ with
$j+1\notin E$. For each of them $t_{j+1}=(t_j+c(j))/2\ge\frac12$ and $t_{j+2}=t_{j+1}/2$, so $\lvert t_{j+1}-t_{j+2}\rvert\ge\frac14$, contradicting
$\sum_j\lvert t_j-t_{j+1}\rvert\le C$. $\square$

*Remarks.* (i) The finite-subgroup test (Proposition 2.1) cannot detect this: $\Lambda_{E,\varepsilon}\cap F_N\supset\{S:\max S=N\}$ for $N\in E$, a
coset of the index-2 subgroup $F_{N-1}$. So $\theta(\Lambda\cap F_N)\ge\lvert F_N\rvert/2$. (ii) The same norm formula with $c=1_E$ shows
directly that $1_\Lambda$ is a Fourier-Stieltjes transform only if $E$ is finite or cofinite. (iii) Corollary 7.1(b) and Theorem 8
are the trigonometric and the dyadic forms of the same statement about Littlewood-Paley pieces. I have not searched the
literature on Haar subspaces of $L^1$ for Theorem 8.

**Remark 8.1 ($(\mathbb Z/p)^{\mathbb N}$, $p$ prime)** [PROVED]. Let $G=(\mathbb Z/p)^{\mathbb N}$, $\Gamma=\bigoplus_{\mathbb N}\mathbb F_p$, and for $E\subset\mathbb N$,
$\varepsilon\in\{0,1\}$ let $\Lambda_{E,\varepsilon}=\{\gamma\ne0:\max\operatorname{supp}\gamma\in E\}\cup\{0:\varepsilon=1\}$. These are the subsets invariant under the
groups $B_N$ of automorphisms with $Te_j=e_j$ ($j>N$) and $Te_j\in\mathbb F_p^*e_j+\operatorname{span}\{e_i:i<j\}$ ($j\le N$). Theorem 8 holds for them
word for word. The proof is the same: $B_N$ preserves $\max\operatorname{supp}$ and is transitive on each level (send $e_n$ to any
$ce_n+v$). For a measure with $\widehat\mu(\gamma)=c(\max\operatorname{supp}\gamma)$ ($\gamma\ne0$) and $\widehat\mu(0)=c_0$, the density on $(\mathbb Z/p)^N$ is
$c_0+\sum_nc(n)\bigl(\sum_{a\ne0}a(x_n)\bigr)\prod_{i<n}\bigl(\sum_bb(x_i)\bigr)$, where $\sum_{a\ne0}a(y)=p\,1_{\{y=0\}}-1$ and
$\sum_bb(y)=p\,1_{\{y=0\}}$ ($a,b$ running over $\widehat{\mathbb Z/p}$). The first non-zero coordinate $x_j$ has probability
$(p-1)p^{-j}$, and on that event the density is $s_j-c(j)p^{j-1}$ with $s_j=c_0+\sum_{n<j}c(n)(p-1)p^{n-1}$. With $t_j=p^{1-j}s_j$ one
gets $t_{j+1}=(t_j+(p-1)c(j))/p$ and again $\lVert\pi_N\mu\rVert=\sum_{j\le N}\lvert t_j-t_{j+1}\rvert+\lvert t_{N+1}\rvert$. A step $j\in E$, $j+1\notin E$
gives $t_{j+1}\ge(p-1)/p\ge\frac12$ and $\lvert t_{j+1}-t_{j+2}\rvert=t_{j+1}(p-1)/p\ge\frac14$.

### 6.4 Theorem 9: Hamming-radial sets over a finite field with $q\ge3$ elements

Let $A$ be the additive group of the field $\mathbb F_q$, $q\ge3$ a prime power, $G=A^{\mathbb N}$, $\Gamma=\bigoplus_{\mathbb N}\widehat A$. For
$\chi=(\chi_i)_i\in\Gamma$ let $\operatorname{supp}\chi=\{i:\chi_i\ne1\}$, and for $D\subset\mathbb N_0$ let
$\Lambda_D=\{\chi:\lvert\operatorname{supp}\chi\rvert\in D\}$, $D'=\mathbb N_0\setminus D$. These are the subsets of $\Gamma$ invariant under finitary
coordinate permutations and coordinatewise multiplications $x\mapsto(c_ix_i)_i$, $c_i\in\mathbb F_q^*$ (by (ii) below). Put
$a=1/(q-1)\in(0,\tfrac12]$.

**Theorem 9** [PROVED]. The following are equivalent: (1) $L^1_{\Lambda_D}(G)$ is GT; (2) $\Lambda_D$ is quasi-Cohen and
$L^1/L^1_{\Lambda_D}$ contains no subspace isomorphic to $c_0$; (3) $D\in\{\emptyset,\{0\},\mathbb N,\mathbb N_0\}$, i.e.
$\Lambda_D\in\{\emptyset,\{1\},\Gamma\setminus\{1\},\Gamma\}$; (4) $\Lambda_D\in\mathcal R(\Gamma)$; (5) $L^1_{\Lambda_D}$ is complemented in $L^1(G)$.
Moreover $L^1_{\Lambda_D}\cong L^1(G)$ iff $D\in\{\mathbb N,\mathbb N_0\}$. So Problem 5 has a positive answer for these sets. Unlike the
case $q=2$ (Theorem 3), where the index-2 subgroup $\Gamma_e$ gives further sets in the coset ring, for $q\ge3$ only the
trivial sets remain. When (3) fails, $\Lambda_D$ is not quasi-Cohen or the quotient contains $c_0$. Examples: $D=2\mathbb N_0+1$
and $D=3\mathbb N_0$ give non-quasi-Cohen sets (for them (4.2) holds outright for $d'=2$, so Step B below needs only the
quasi-Cohen measure), and $D=\mathbb N_0\setminus\{1\}$ gives $c_0$ in the quotient ((4.2) fails for $d'=1$).

*Proof.* (3)$\Rightarrow$(4) is clear, and (4)$\Rightarrow$(5)$\Rightarrow$(1)$\Rightarrow$(2) are as in Theorem 3. For the isomorphism
statement: $L^1_{\Gamma\setminus\{1\}}$ is a hyperplane of $L^1$, hence $\cong L^1$ (end of Section 4.2), and for $D\subset\{0\}$ the space has
dimension $\le1$. It remains to prove (2)$\Rightarrow$(3). Section 4 carries over with three changes.

(i) *Product measures.* For $\epsilon\in[-a,1]$, $\rho_\epsilon=\epsilon\delta_0+(1-\epsilon)m_A$ ($m_A$ the uniform probability on $A$) is a
probability measure on $A$ with $\widehat{\rho_\epsilon}(\xi)=\epsilon$ for $\xi\ne1$. With $R_\epsilon=\rho_\epsilon^{\otimes\mathbb N}$, Lemma 3.1 holds for
measures $\nu$ on $[-a,1]$, with the same proof: $\widehat{\mu_\nu}(\chi)=\int\epsilon^{\lvert\operatorname{supp}\chi\rvert}d\nu(\epsilon)$ and $\lVert\mu_\nu\rVert\le\lVert\nu\rVert$.

(ii) *Averaging and de Finetti.* Identify $\widehat A$ with $\mathbb F_q$ via $\xi_b(x)=e^{2\pi i\operatorname{Tr}(bx)/p}$ ($p$ the characteristic).
Then $\xi_b(cx)=\xi_{bc}(x)$, so $\mathbb F_q^*$ acts transitively on $A\setminus\{0\}$ and on $\widehat A\setminus\{1\}$. Let $\mathcal H_N$ be
the finite group of maps $x\mapsto(c_ix_{\pi(i)})_i$ with $\pi\in S_N$ (fixing $i>N$), $c_i\in\mathbb F_q^*$ and $c_i=1$ for $i>N$. Its
orbits on the characters supported in $[N]$ are the sets $\{\lvert\operatorname{supp}\chi\rvert=k\}$; its orbits on $A^N$ are the sets
$\{x:j(x)=j\}$, $j(x)=\#\{i\le N:x_i\ne0\}$. Lemma 3.3 holds with the same proof, averaging over $\mathcal H_N$ instead of
$S_N$. For the reality of the measure, take the real part at the end instead of the start: $c_i=-1$ gives
$\widehat{\mu_\infty}(\bar\chi)=\widehat{\mu_\infty}(\chi)$, so $(\mu_\infty+\overline{\mu_\infty})/2$ is real with transform $\operatorname{Re}\widehat{\mu_\infty}$. Lemma 3.2
holds with $\nu$ on $[-a,1]$. In its proof take $\operatorname{supp}\chi=[k]$ and
$h_{N,j}(k)=\mathbb E\prod_{l\le k}\overline{\chi_l(X_l)}$, with $X$ uniform on $\{j(x)=j\}$. In the coupling replace $z_{I_l}$ by $c_lz_{I_l}$, with
$c_l$ i.i.d. uniform in $\mathbb F_q^*$ and independent of the $I_l$. These variables are i.i.d. with law $\rho_{\epsilon_j}$, where
$\epsilon_j=1-\frac q{q-1}\frac jN\in[-a,1]$: the value $0$ has probability $1-j/N$, and otherwise the value is uniform on
$A\setminus\{0\}$. Hence $\mathbb E\prod_l\overline{\chi_l(c_lz_{I_l})}=\epsilon_j^k$. Conditionally on distinct $I_l$ they have the law of
$(X_1,\dots,X_k)$, and the integrand has modulus $\le1$. So $\lvert h_{N,j}(k)-\epsilon_j^k\rvert\le k^2/N$, and
$\nu_N=\sum_jm_{N,j}\delta_{\epsilon_j}$ works as before. (Exact check for $q\in\{3,4,5,7,9\}$, $N\le14$: `scripts/sanity_checks.out`, part 6.)

(iii) *$c_0$ in the quotient.* Lemma 3.4 holds for $\nu$ on $[-a,1]$. Fix $\xi\in\widehat A\setminus\{1\}$, let $\xi_{(j)}\in\Gamma$ be $\xi$ in
coordinate $j$, and $\chi_B=\prod_{i\in B}\xi_{(i)}$. Replace $w_{S_j}$ by $u_j=\chi_B\operatorname{Re}\xi_{(j)}=\tfrac12\chi_B(\xi_{(j)}+\overline{\xi_{(j)}})$
and $h$ by $\chi_B\prod_{j\in J}(1+a_j\operatorname{Re}\xi_{(j)})$, $a_j\in[-1,1]$. The product is $\ge0$ with integral $1$, so
$\lVert h\rVert_1=1$, and every character in the expansion of $\chi_B\prod_{j\in T}\operatorname{Re}\xi_{(j)}$ has support $B\cup T$. As before
$g-\sum_ja_ju_j\in L^1_{\Lambda_D}$, so $y_j=Q(u_j)$ satisfies $\lVert\sum a_jy_j\rVert\le2\lVert\nu\rVert\max_j\lvert a_j\rvert$ for complex $a_j$. The
functional $f\mapsto\widehat f(\chi_B\xi_{(j)})$ vanishes on $L^1_{\Lambda_D}$ and takes the value $a_j/2$ (or $a_j$ if $\xi$ is real) on
$\sum_ia_iu_i$, so $\lvert a_j\rvert\le2\lVert\sum_ia_iy_i\rVert$.

*(2)$\Rightarrow$(3).* By (ii) there is a real measure $\nu_0$ on $[-a,1]$ with $m_k:=\int\epsilon^kd\nu_0=0$ for $k\in D'$ and
$m_k\ge1$ for $k\in D$. By (iii), Step A of Section 4.2 goes through. Use Hahn-Banach in $C_{\mathbb R}[-a,1]$, restrict to
$[-a,a]$, apply the parity projection there, restrict to $[0,a]$ and substitute $\epsilon=at$. This gives (4.2) for every
$d'\in D'$ with $d'\ge1$. Write $\nu_+=\nu_0|_{(0,1]}$, $\nu_-=\nu_0|_{[-a,0)}$, $\check\nu_-$ for the reflection of $\nu_-$ (a measure on
$(0,a]$), and $\rho_\pm=\nu_+\pm\check\nu_-$ (measures on $(0,1]$ without mass at $0$). For $k\ge1$, $m_k=\int t^kd\rho_+$ if $k$ is
even and $m_k=\int t^kd\rho_-$ if $k$ is odd.

*Step B.* Suppose $D'$ contains an even $d'\ge2$. By (4.2), $\sum_{k\in D'\cap\mathbb E,\,k\ge2}1/k=\infty$, and $\int t^kd\rho_+=0$
for these $k$. Lemma 3.5(a) gives $\rho_+=0$, i.e. $\nu_+=-\check\nu_-$, which lives on $(0,a]$. Hence $m_k=0$ for all even
$k\ge2$. For odd $k$, $m_k=2\int_{(0,a]}t^kd\nu_+$, so $\lvert m_k\rvert\le2a^k\lVert\nu_0\rVert\to0$. So $D\cap\mathbb E\subset\{0\}$ and $D\cap\mathbb O$
is finite. If $D\cap\mathbb O\neq\emptyset$, then $D'\cap\mathbb O$ is cofinite in $\mathbb O$, Lemma 3.5(a) gives $\rho_-=0$, and all odd $m_k$
vanish, a contradiction. So $D\subset\{0\}$.

*Step C.* Suppose $D'$ contains no even $d'\ge2$ but contains an odd $d'$. By (4.2), $\sum_{k\in D'\cap\mathbb O}1/k=\infty$, and
Lemma 3.5(a) gives $\rho_-=0$. So $\nu_+=\check\nu_-$ lives on $(0,a]$, and $m_k=2\int_{(0,a]}t^kd\nu_+\to0$ along even $k$. This
contradicts $m_k\ge1$ for every even $k\ge2$ (all of them lie in $D$). So this case does not occur.

Otherwise $D'\subset\{0\}$, i.e. $D\in\{\mathbb N,\mathbb N_0\}$. $\square$

The only place where $q\ge3$ enters is $a<1$, in the bounds $\lvert m_k\rvert\le2a^k\lVert\nu_0\rVert$. For $q=2$ ($a=1$) these steps
fail, and Theorem 3 shows that the classification is then larger.

**Remark 9.1** [PROVED]. Theorem 9 holds for $A^I$, $I$ any infinite set, by the reduction in the proof of Remark 3.6
(the implications (3)$\Rightarrow$(4)$\Rightarrow$(5)$\Rightarrow$(1)$\Rightarrow$(2) and the isomorphism statement do not depend on $I$).

---------------------------------------------------------------------------------------------------------------

## 7. What this does and does not settle

**Settled (positive answer to Problem 5):**
- every $\Lambda$ that is not quasi-Cohen, for every compact abelian $G$ (Corollary 1.1). This rests on Theorem 1,
  which is known in substance (Lefevre-Li 2001). What is new here is reading it as a reduction of Problem 5;
- the quasi-Cohen sets $R\setminus B$, with $1_R$ a Fourier-Stieltjes transform and $B\subset R$ an infinite Sidon set (Proposition 1.2, an
  immediate extension of Kalton-Pelczynski's co-Sidon case $R=\Gamma$);
- all radial $\Lambda$ in the Cantor group, and in $\{-1,1\}^I$ for any infinite $I$ (Theorem 3, Remark 3.6), including sets such as $\lvert S\rvert\equiv0\bmod3$ (Example 2.4), to
  which the $c_0$ argument of Lemma 3.4 does not apply and where the obstruction used is "not quasi-Cohen". In this
  class, GT, complementation and membership in the coset ring coincide. I did not find Theorem 3 in the literature I
  could access;
- all product sets $A^{(\mathbb N)}$ with $0\in A$ not a subgroup, and more general products (Theorem 4);
- almost every random set, in the Cantor group and in $\mathbb Z$ (Theorem 5);
- Fourier-uniform sets of density in $(0,1)$ in $\mathbb Z$, for example $\{n:\{n^2\alpha\}<\beta\}$ with $\alpha$ irrational (Theorem 6);
- every $\Lambda$ with arbitrarily long "edges" along progressions (Theorem 7). In $\mathbb Z$ this includes unions of
  Littlewood-Paley blocks (GT iff complemented iff $E$ finite or cofinite), linear Bohr sets $\{m:\{m\alpha\}\in[a,b)\}$ and
  the squarefree numbers (Example 7.2);
- all Paley level sets $\{w_S:\max S\in E\}$ in the Cantor group, i.e. all sets invariant under the unitriangular group
  (Theorem 8), and the analogous sets in $(\mathbb Z/p)^{\mathbb N}$ (Remark 8.1). In particular the span in $L^1[0,1]$ of the Haar
  functions of an infinite, co-infinite set of generations is not isomorphic to $L^1$;
- all sets in $\bigoplus_{\mathbb N}\widehat{\mathbb F_q}$, $q\ge3$, invariant under coordinate permutations and coordinatewise
  multiplication by $\mathbb F_q^*$, i.e. $\{\chi:\lvert\operatorname{supp}\chi\rvert\in D\}$ (Theorem 9, Remark 9.1). Only the four trivial sets are
  complemented.

**Not settled:**
- Problem 5 itself. By Corollary 1.1, the open part is exactly: *if $\Lambda$ is quasi-Cohen but not Cohen, can
  $L^1_\Lambda$ be isomorphic to $L^1$?* Theorem 1 gives nothing there. The only general tool I know for such sets is
  Kalton-Pelczynski's: $\ell^n_\infty$ uniformly in $L^1/L^1_\Lambda$ implies $L^1_\Lambda$ is not GT. A positive answer to
  Problem 5 would follow from: (*) *if $\Lambda$ is quasi-Cohen and not Cohen, then $L^1/L^1_\Lambda$ contains $\ell^n_\infty$
  uniformly.* (*) holds for co-Sidon sets (Kalton-Pelczynski), for the sets $R\setminus B$ of Proposition 1.2, and, by
  Theorems 3 and 9, for radial and Hamming-radial sets (there a quasi-Cohen non-Cohen set has $c_0$ in the quotient). I do not know whether
  it holds in general. It is a CONJECTURE, not a claim.
- Quasi-Cohen non-Cohen sets that are neither (relatively) co-Sidon nor (Hamming-)radial, e.g. $\Gamma\setminus B$ with $B$ an infinite non-Sidon subset
  of a $\Lambda(2)$ set such that $\Gamma\setminus B$ is quasi-Cohen. Lefevre-Li (Remark 3.5), quoting Kwapien-Pelczynski,
  Thm 3.2, say that for non-Sidon $\Lambda(1)$ sets $A$ some subset $B$ has non-quasi-Cohen complement; for the other
  subsets nothing is decided here.
- Permutation-invariant sets in $\bigoplus\mathbb Z/q$, $q\ge3$, other than products and other than the sets of Theorem 9.
  Examples are sets not invariant under multiplication by units, and the sets $\{\lvert\operatorname{supp}\chi\rvert\in D\}$ when $q$ is not prime.
  (Theorem 9 needs a group of automorphisms acting transitively on $\widehat A\setminus\{1\}$. Without it, the averaging gives a
  moment problem in several variables. The edge criterion needs elements of order $>2n$ for every $n$, which
  $\bigoplus\mathbb Z/q$ lacks.)
- No counterexample. Known constraints on a counterexample $\Lambda$: quasi-Cohen and not Cohen (Theorem 1);
  $L^1/L^1_\Lambda$ without uniform $\ell^n_\infty$ (KP-A); $L^1/L^1_\Lambda$ not an $\mathcal L_1$-space (Lindenstrauss lifting,
  Kalton-Pelczynski Prop. 2.1, as noted in their paper); $\Lambda$ not Riesz. By Lefevre-Li Cor. 4.3, if $L^1/L^1_\Lambda$ embeds
  into an $L^1$-space then $\Gamma\setminus\Lambda$ is quasi-Cohen. Lefevre-Li (p. 170) report Dechamps-Gondim's observation
  (from Host-Parreau) that $\Lambda$ and $\Gamma\setminus\Lambda$ both quasi-Cohen implies $\Lambda$ Cohen. I have not read Host-Parreau
  or Kwapien-Pelczynski 1980, so this is second-hand. If correct, $L^1/L^1_\Lambda$ would not embed into any
  $L^1$-space for a counterexample.

**Novelty caveat.** Kwapien-Pelczynski, Math. Nachr. 94 (1980) 303-340, introduced quasi-Cohen sets and
characterized them by absolutely summing operators on $C_\Lambda$, $L^1_\Lambda$, $L^2_\Lambda$ (Lefevre-Li, Introduction). I could
not access that paper (paywall). The auditor should check whether Theorem 1, Proposition 2.1, the edge criterion
(Theorem 7) or any of the examples appear there. Theorems 7 and 8 use only classical tools (conjugate Dirichlet kernel,
averaging over a group of automorphisms), so they may be folklore. Theorem 9 follows the proof of Theorem 3. Lefevre-Li
give as examples of non-quasi-Cohen sets only $\mathbb N$ (a Riesz set) and complements of subsets of non-Sidon
$\Lambda(1)$ sets (their Remark 3.5).

---------------------------------------------------------------------------------------------------------------

## 8. Sources (all in `refs/`)

- J. Bourgain, Compositio Math. 43 (1981) 133-144 (`bourgain1981.*`): Problem 5 (p. 142) and Problem 6.
- N.J. Kalton, A. Pelczynski, Math. Ann. 309 (1997), arXiv:math/9610211 (`kp1996.*`): Prop. 2.1, 2.2; statement (G),
  Thm 3.1 (Section 3); Cor. 4.4, 4.5 (Section 4); Cor. 5.1, Cor. 5.2, Thm 5.1, statements (*) and (5.1) (Section 5).
- P. Lefevre, D. Li, Colloq. Math. 89 (2001) 169-178 (`lefevre-li-2001.pdf`, `.txt`; web copy `lefevre-li-2001-webtext.txt`):
  Def. 1.2, Thm 2.1 and its proof, Remark 3.5, Thm 4.1, Cor. 4.3, Introduction (p. 170).
- F. Lust-Piquard, Sem. Maurey-Schwartz 1977-78, exp. 26 (`lustpiquard1978.*`): Thm 1.1.
- G. Pisier, Compositio Math. 37 (1978) 3-19 (`pisier1978.*`): Section 3, Lemma 3.2 (averaged Pietsch measure).
- Not accessible / not read: Kwapien-Pelczynski 1980; Host-Parreau 1978; Cohen's idempotent theorem (used only for
  the reformulation in `NOTE.md`, never in a proof); Drury 1970; Pisier's CBMS book.
- Standard tools used without a specific reference: Hahn-Banach, Riesz representation, Pietsch domination theorem,
  Stone-Weierstrass, Cauchy's determinant, Hoeffding's inequality, Borel-Cantelli, the isomorphism of $L^1$ of a
  separable non-atomic probability space with $L^1[0,1]$, Fejer's theorem (uniform convergence of Fejer means of
  continuous functions), Weyl's equidistribution theorem for $(h\vartheta)_h$, $\vartheta$ irrational, the Chinese remainder
  theorem, Abel summation.
