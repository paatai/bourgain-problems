# P168. The spaces X with W^{1,d} ⊂ X ⊂ BMO and F = Σ R_j Y_j

Source of the question: J. Bourgain, H. Brezis, *On the equation div Y = f and application to control of phases*, J. Amer. Math. Soc. 16
(2003), 393–426, pp. 395–396: characterise the spaces $X$, $W^{1,d}\subset X\subset BMO$, such that every $F\in X$ has a decomposition

$$(1.10)\qquad F=\sum_{j=1}^d R_jY_j ,$$

(*weak form*) with $Y_j\in L^\infty$; (*strong form*) when the Riesz transforms are bounded on $X$, with $Y_j\in L^\infty\cap X$.

Everything below is for $d\ge 2$. Status words: *known* = found in a source that I read at the cited place; *new* = proved here and not found
in the sources of Section 10; this is a statement about my search and not a priority claim.

---

## 0. Conventions and the list of results

**Riesz transforms.** $R_j$ has the symbol $i\xi_j/|\xi|$, so $R_j=\partial_j(-\Delta)^{-1/2}$, $\sum_jR_j^2=-1$,
$\sum_jR_jY_j=(-\Delta)^{-1/2}\operatorname{div}Y$, $R_j(-\Delta)^{1/2}=\partial_j$ and $(-\Delta)^{1/2}=-\sum_jR_j\partial_j$. (Bourgain and
Brezis use $\xi_j/|\xi|$; this changes $Y$ by a factor $i$.) All functions are real. For $Y\in L^\infty(\mathbb R^d)$ the function $R_jY$ is an
element of $BMO/\mathbb R$, defined by $\langle R_jY,g\rangle=-\int Y\,R_jg$ for $g\in H^1$.

**"Modulo constants".** On $\mathbb R^d$ both sides of (1.10) are elements of $BMO/\mathbb R$, and (1.10) is an identity in $BMO/\mathbb R$.
On $\mathbb T^d$ the symbol of $R_j$ is $0$ at $\xi=0$, the right side of (1.10) has mean value zero, and (1.10) is an identity for
$F-\int F$. (Taken literally, (1.10) fails for $F=1$.)

**The space $\mathcal W$.**
$$\mathcal W=\Big\{F\in BMO/\mathbb R:\ F=\sum_jR_jY_j,\ Y_j\in L^\infty\Big\},\qquad \|F\|_{\mathcal W}=\inf\big\|(\textstyle\sum_jY_j^2)^{1/2}\big\|_\infty .$$
By definition $X$ has the weak form if and only if $X\subset\mathcal W$. $\mathcal W$ is a Banach space; the norm is invariant under
translations, dilations and rotations.

**Littlewood–Paley pieces.** $\Delta_jF=\varphi_j*F$, $\hat\varphi_j(\xi)=\hat\varphi(2^{-j}\xi)$, $\hat\varphi$ radial, smooth, supported in
$\{\frac12\le|\xi|\le2\}$, $\sum_{j\in\mathbb Z}\hat\varphi(2^{-j}\xi)=1$ for $\xi\ne0$.

**The critical scales.** For $1\le p<\infty$, $0<q\le\infty$, $0\le s\le d/p$ let $B^s_{p,q}$ and $F^s_{p,q}$ (in this file: always the
*critical homogeneous Morrey-type* spaces) be the spaces of all $F\in BMO/\mathbb R$ with
$$\|F\|_{B^s_{p,q}}=\sup_{B(x,r)}r^{s-\frac dp}\Big(\sum_{2^{-j}\le r}\big(2^{js}\|\Delta_jF\|_{L^p(B(x,r))}\big)^q\Big)^{1/q}<\infty,$$
$$\|F\|_{F^s_{p,q}}=\sup_{B(x,r)}r^{s-\frac dp}\Big\|\Big(\sum_{2^{-j}\le r}\big(2^{js}|\Delta_jF|\big)^q\Big)^{1/q}\Big\|_{L^p(B(x,r))}<\infty .$$
All these norms are invariant under dilations. For $s=d/p$ they are the classical homogeneous spaces $\dot B^{d/p}_{p,q}$, $\dot F^{d/p}_{p,q}$
(let $r\to\infty$). In the notation of Yang and Yuan they are $\dot B^{s,\tau}_{p,q}$, $\dot F^{s,\tau}_{p,q}$ with $\tau=\frac1p-\frac sd$. For
$d\ge2$, $0<\alpha<1$, $B^\alpha_{2,2}=F^\alpha_{2,2}=Q_\alpha(\mathbb R^d)$. For $1<p\le d$, $F^1_{p,2}$ is the Morrey–Sobolev space
$\sup_B r^{p-d}\int_B|\nabla F|^p<\infty$. $F^0_{2,2}=BMO$ and $F^{1}_{d,2}=\dot W^{1,d}$.
Always $\sup_j\|\Delta_jF\|_\infty\le C\|F\|$ (take $r=2^{-j}$ and use $\Delta_j=\tilde\Delta_j\Delta_j$). If $s>0$ the finiteness of the norm
implies $F\in BMO$ (Remark 4.6). $\dot W^{1,d}\subset B^s_{p,q}$ if $s<\min(1,\frac dp)$, or if $s=\min(1,\frac dp)$ and $q\ge d$ (Remark 4.6);
these are the spaces that are of interest for the question, but the theorems hold for all $0\le s\le d/p$.

**Results.**

* **Theorem A** (Section 1). Exact criterion for $F\in\mathcal W$ by a test on bounded open sets with smooth boundary, with equality of norms.
  (Known in substance.)
* **Theorem A′** (Section 2). Balls are not enough (the function $1_{x_1>0}$ passes the test for all balls); cubes and polytopes with at most
  $n$ faces are not enough (explicit function); no compact family of shapes, with all its similar copies, is enough if the boundaries of these copies
  miss one fixed set of finite perimeter. In the plane the star-shaped Lipschitz domains with one fixed Lipschitz constant are enough. (New, except
  the case of positive $(-\Delta)^{1/2}F$.)
* **Examples** (Section 3). Functions of fewer variables, $\log|x_1|$, $\log|x|$, sums of logarithmic singularities, characteristic functions
  and jumps, the characteristic function of the snowflake domain (which *is* in $\mathcal W$).
* **Theorem B** (Section 4). The weak form for all spaces $B^s_{p,q}$, $F^s_{p,q}$: it holds for $s>1/p$, fails for $s<1/p$, and for $s=1/p$ it
  holds exactly for $B^{1/p}_{p,q}$, $q\le1$, and $F^1_{1,q}$, all $q$. In particular $Q_\alpha$ has the weak form if and only if $\alpha>\frac12$.
* **Theorem C** (Section 5). For a rearrangement-invariant space $E$: $\dot W^1E$ has the weak form if and only if $\dot W^1E\subset BMO$, if and
  only if $E\subset L^{d,\infty}$; if the Riesz transforms are bounded on $E$, then these spaces have the strong form too. (The equivalences are known: Cianchi–Pick and Cohen–DeVore–Tadmor. New is the strong form.)
* **Theorem D** (Section 6). For $1<p<\infty$, $1\le q\le\infty$, $s>1/p$ the spaces $B^s_{p,q}$ and $F^s_{p,q}$ have the strong form. $Q_\alpha$ has the strong form if and only
  if $\alpha>\frac12$.
* **Theorem F** (Section 8). At the endpoint $s=1/p$ the spaces with the weak form ($B^{1/p}_{p,q}$, $q\le1$, and $F^1_{1,q}$) do **not** have the strong form. With Theorems B and D
  this gives the complete answer in the two scales, for all $1\le p<\infty$, $1\le q\le\infty$ with $\dot W^{1,d}\subset X$: *strong form if and only if $s>1/p$; weak form if and only if $s>1/p$, or $X=B^{1/p}_{p,1}$, or $X=F^1_{1,q}$.*
* **Theorem G** (8.8). Let $B^{s,\gamma}_{p,q}(\mathbb T^d)$, $1<p<\infty$, $1\le q\le\infty$, $0\le s<\frac dp$, be the spaces with an additional logarithmic weight of order $\gamma\in\mathbb R$. They have the strong form if and only if $s>\frac1p$, for every $\gamma$; they have the weak form if and only if $s>\frac1p$, or $s=\frac1p$ and $\gamma>1-\frac1q$, or $s=\frac1p$, $q=1$, $\gamma=0$. So a Dini condition gives the weak form, and no logarithmic gain gives the strong form.
* **Theorem E** (Section 7). There is a space $X$, invariant under translations, dilations and all Riesz transforms, with
  $\dot W^{1,d}\subset X\subset\dot B^{d/p}_{p,\infty}$ for all $p\ge d$, that has the weak form and does not have the strong form. Both ends of
  this inclusion have the strong form.

What is complete and what is not is said in Section 9.

---

## 1. Duality and the test on sets

**Proposition 1.1.** Let $F\in BMO(\mathbb R^d)$ and $C\ge0$. Then $\|F\|_{\mathcal W}\le C$ if and only if
$$(1)\qquad \Big|\int F\,(-\Delta)^{1/2}u\,dx\Big|\le C\int|\nabla u|\,dx\qquad\text{for all }u\in C_c^\infty(\mathbb R^d).$$
On $\mathbb T^d$ the same holds with $u\in C^\infty(\mathbb T^d)$.

*Proof.* For $v\in\mathcal S$ one has $|(-\Delta)^{1/2}v(x)|\le N(v)(1+|x|)^{-d-1}$ with a Schwartz seminorm $N$, and
$\int|F|(1+|x|)^{-d-1}<\infty$ for $F\in BMO$. So the integral in (1) converges absolutely; since $(-\Delta)^{1/2}u=-\sum_jR_j\partial_ju\in H^1$, it
is the $H^1$–$BMO$ pairing.

If $F=\sum R_jY_j$, then $\langle F,(-\Delta)^{1/2}u\rangle=-\sum_j\int Y_jR_j(-\Delta)^{1/2}u=-\int Y\cdot\nabla u$, and (1) holds with
$C=\||Y|\|_\infty$.

Let (1) hold. The functional $\nabla u\mapsto-\int F(-\Delta)^{1/2}u$ is well defined on the subspace $\{\nabla u:u\in C_c^\infty\}$ of
$L^1(\mathbb R^d;\mathbb R^d)$ and has norm $\le C$. By the Hahn–Banach theorem there is $Y$ with $\||Y|\|_\infty\le C$ and
$-\int F(-\Delta)^{1/2}u=\int Y\cdot\nabla u$. Put $G=F-\sum_jR_jY_j\in BMO$. Then $\int G(-\Delta)^{1/2}u=0$ for $u\in C_c^\infty$. This extends to
$u\in\mathcal S$: with a cut-off $\chi$, $N((1-\chi(\cdot/R))u)\to0$ as $R\to\infty$. If $g\in\mathcal S$ and $\hat g\in C_c^\infty(\mathbb
R^d\setminus\{0\})$, then $u=(-\Delta)^{-1/2}g\in\mathcal S$ and $\int Gg=0$. So $\hat G$ is supported in $\{0\}$, $G$ is a polynomial, and a
polynomial in $BMO$ is constant. The proof on $\mathbb T^d$ is the same and shorter. $\square$

So $\mathcal W$ is isometric to the dual of $\dot W^{1,1}$ = closure of $C_c^\infty$ for the norm $\|\nabla u\|_1$; the pairing is
$(F,u)=\int F(-\Delta)^{1/2}u=-\int Y\cdot\nabla u$. In particular bounded sets of $\mathcal W$ are relatively weak-* compact, and:

$$(2)\qquad F_n\in\mathcal W,\ \|F_n\|_{\mathcal W}\le C,\ F_n\to F\ \text{in }\mathcal S'\text{ modulo constants, }F\in BMO\ \Longrightarrow\ \|F\|_{\mathcal W}\le C .$$

(For $u\in\mathcal S$ with $\hat u\in C_c^\infty(\mathbb R^d\setminus\{0\})$ the inequality (1) passes to the limit, because
$(-\Delta)^{1/2}u\in\mathcal S$ has integral $0$. The second half of the proof above uses only these $u$: the functional is defined on
$\{\nabla u\}$ for these $u$, and $G$ is tested with $g=(-\Delta)^{1/2}u$, $\hat g\in C_c^\infty(\mathbb R^d\setminus\{0\})$.)

**The energy of a set.** Let $\rho_\varepsilon$ be a radial mollifier with support in $B(0,\varepsilon)$, $F_\varepsilon=F*\rho_\varepsilon$, and
let $c_d>0$ be the constant in $(-\Delta)^{1/2}u(x)=c_d\,\mathrm{p.v.}\!\int(u(x)-u(y))|x-y|^{-d-1}dy$. For a bounded open set $U$ with smooth
boundary put
$$E_\varepsilon(F;U)=c_d\int_U\int_{U^c}\frac{F_\varepsilon(x)-F_\varepsilon(y)}{|x-y|^{d+1}}\,dy\,dx .$$
The integral converges absolutely: $|F_\varepsilon(x)-F_\varepsilon(y)|\le C_\varepsilon\min(|x-y|,1+\log^+|x-y|)$, and the integral of this
majorant over $y$ with $|x-y|\ge\delta(x)=\operatorname{dist}(x,\partial U)$ is $\le C_\varepsilon(1+\log^+\frac1{\delta(x)})$. By antisymmetry in
$U\times U$, $E_\varepsilon(F;U)=\int_U(-\Delta)^{1/2}F_\varepsilon\,dx$: it is the "charge" of $U$ for the distribution
$T=(-\Delta)^{1/2}F$, after mollification.

**Theorem A.** For $F\in BMO(\mathbb R^d)$
$$\|F\|_{\mathcal W}=\sup_{\varepsilon>0}\ \sup_U\ \frac{|E_\varepsilon(F;U)|}{\operatorname{Per}(U)},$$
the supremum over all bounded open sets $U$ with smooth boundary. It is enough to take the sets $U$ for which $\partial U$ is connected (in the
plane: the interiors of smooth Jordan curves). If $T=(-\Delta)^{1/2}F$ is a locally integrable function, one can take $\varepsilon=0$, with
$E_0(F;U)=\int_UT$. The formula and the statement on $\varepsilon=0$ hold also on $\mathbb T^d$, with open sets $U\subset\mathbb T^d$ and with $|x-y|^{-d-1}$ replaced by $\sum_{k\in\mathbb Z^d}|x-y+2\pi k|^{-d-1}$.

*Proof.* Let $S$ be the supremum.

*$\|F\|_{\mathcal W}\le S$.* Let $u\in C_c^\infty$. Then
$$(3)\qquad \int F_\varepsilon(-\Delta)^{1/2}u\,dx=\frac{c_d}2\iint\frac{(F_\varepsilon(x)-F_\varepsilon(y))(u(x)-u(y))}{|x-y|^{d+1}}\,dx\,dy ,$$
and the right side converges absolutely. (Cut the kernel at $|x-y|>\eta$, symmetrise, which is allowed because
$\iint_{|x-y|>\eta}|F_\varepsilon(x)||u(x)-u(y)||x-y|^{-d-1}<\infty$, and let $\eta\to0$; on the left the cut integrals converge uniformly, with the
majorant $C_u(1+|x|)^{-d-1}$, because of the second differences of $u$.) Insert $u(x)-u(y)=\int_{\mathbb R}(1_{u>t}(x)-1_{u>t}(y))\,dt$. Since
$\int|1_{u>t}(x)-1_{u>t}(y)|dt=|u(x)-u(y)|$, Fubini applies. By Sard's theorem almost every $t\neq0$ is a regular value. For such $t>0$ the set
$U_t=\{u>t\}$ is bounded and open with smooth boundary and contributes $E_\varepsilon(F;U_t)$. For $t<0$ we have, up to null sets,
$1_{u>t}(x)-1_{u>t}(y)=-(1_{V_t}(x)-1_{V_t}(y))$ with the bounded open set $V_t=\{u<t\}$, and the contribution is $-E_\varepsilon(F;V_t)$. The
coarea formula gives $|\int F_\varepsilon(-\Delta)^{1/2}u|\le S\int|\nabla u|$. Finally
$\int F_\varepsilon(-\Delta)^{1/2}u=\int F(-\Delta)^{1/2}(u*\rho_\varepsilon)\to\int F(-\Delta)^{1/2}u$ as $\varepsilon\to0$, because
$N(u*\rho_\varepsilon-u)\to0$. Now use Proposition 1.1.

*$S\le\|F\|_{\mathcal W}$.* Let $u_\delta=1_U*\rho_\delta$. By (1) for $u_\delta*\rho_\varepsilon$,
$|\int F_\varepsilon(-\Delta)^{1/2}u_\delta|\le\|F\|_{\mathcal W}\|\nabla(u_\delta*\rho_\varepsilon)\|_1\le\|F\|_{\mathcal W}\operatorname{Per}(U)$.
By (3), $\int F_\varepsilon(-\Delta)^{1/2}u_\delta=\int\rho_\delta(z)E_\varepsilon(F(\cdot+z);U)\,dz$, and $z\mapsto E_\varepsilon(F(\cdot+z);U)$ is
continuous by dominated convergence (the majorant above does not depend on $z$). Let $\delta\to0$.

*Connected boundary.* $U\mapsto E_\varepsilon(F;U)=\int_UT_\varepsilon$, $T_\varepsilon=(-\Delta)^{1/2}F_\varepsilon$ bounded and smooth, is
additive. A bounded open set with smooth boundary is the disjoint union of its finitely many components; a component is $V\setminus\bigcup_k\overline{H_k}$, where $V$
is the component with its holes $H_k$ filled. The perimeters add in both steps, and $V$, $H_k$ have connected boundary [the boundary of a bounded
connected open set with connected complement is connected; here it is one closed smooth hypersurface].

*$\varepsilon=0$.* If $T\in L^1_{loc}$, then $E_\varepsilon(F;U)=\int_UT*\rho_\varepsilon\to\int_UT$ as $\varepsilon\to0$, and
$E_\varepsilon(F;U)=\int\rho_\varepsilon(z)\big(\int_{U-z}T\big)dz$ is an average of values of $\int_{U'}T$ over translates $U'$ of $U$. $\square$

**Credit.** Proposition 1.1 is the statement $\mathcal W\cong(\dot W^{1,1})^*$, i.e. $(-\Delta)^{1/2}\mathcal W=\operatorname{div}L^\infty$ = the
space $G$ of Y. Meyer; see Liu–Xiao, Theorem 4.4 for the formulation with fractional gradients. The reduction to sets is known for distributions
$T=\operatorname{div}Y$ that are measures (Phuc–Torres, Indiana Univ. Math. J. 57 (2008) 1573–1597, Theorem 3.5, and Phuc–Torres 2017, Theorem 4.4 and the introduction, where the result of 2008 is quoted) and for locally integrable $T$ (Cohen–DeVore–Tadmor,
(2.2)). The same argument (coarea formula, Sard, connected boundaries) is in Van Schaftingen, J. Funct. Anal. 236 (2006), Proposition 2.10, for the space $D_1$ below. Theorem A only
says the same without an assumption on $T$ and with the energy form. It is a reformulation; the content of this file begins when the criterion is applied.

**Proposition 1.2 (Riesz-invariant spaces and the space $D_1$ of Van Schaftingen).** Let $D_1(\mathbb R^d)$ be the space of all $F\in\mathcal D'$ with
$|\int F\,\partial_iu|\le C\int|\nabla u|$ for all $u\in C_c^\infty$ and all $i$. Then $D_1=\{F\in BMO:R_iF\in\mathcal W,\ i=1,\dots,d\}$. If $X\subset BMO$ is invariant under the Riesz transforms, then
$X$ has the weak form if and only if $X\subset D_1(\mathbb R^d)$. For such $X$ the test in Theorem A can be replaced by the test of Van Schaftingen:
$$\Big|\int_{\partial U}F\,\nu\,dH^{d-1}\Big|\le C\,H^{d-1}(\partial U)\qquad(F\in X\text{ continuous},\ \nu\text{ the normal, }U\text{ bounded with smooth connected boundary}).$$
*Proof.* $D_1\subset BMO$ is Theorem 5.3 of that paper. $(-\Delta)^{1/2}R_iF=\partial_iF$, so by Proposition 1.1 $R_iF\in\mathcal W$ if and only if $|\int F\partial_iu|\le C\int|\nabla u|$. Let $X$ be invariant. If
$X\subset\mathcal W$ and $F\in X$, then $R_iF\in X\subset\mathcal W$, so $F\in D_1$. If $X\subset D_1$ and $F\in X$, then $R_iF\in D_1$, so $R_iR_iF\in\mathcal W$ and $F=-\sum_iR_iR_iF\in\mathcal W$. The last statement is
Proposition 2.10 there. $\square$

(Neither of $\mathcal W$, $D_1$ contains the other: $\operatorname{sgn}x_1\in L^\infty\subset D_1$ is not in $\mathcal W$, and $\log|x_1|\in\mathcal W$ is not in $D_1$; see 3.2.)

---

## 2. Which test sets are enough?

We say that $F$ *passes the test* for a family $\mathcal T$ of bounded sets of finite perimeter if
$\sup_{\varepsilon>0,Q\in\mathcal T}|E_\varepsilon(F;Q)|/\operatorname{Per}(Q)<\infty$.

**Proposition 2.1 (balls are not enough).** Let $h\in BMO(\mathbb R)$ and $F(x)=h(x_1)$. Then
$|E_\varepsilon(F;B)|\le C_d\|h\|_{BMO}\operatorname{Per}(B)$ for all balls $B$ and all $\varepsilon>0$. In particular $F=1_{\{x_1>0\}}$ passes the
test for all balls, and $F\notin\mathcal W$ by Example 3.2.

*Proof.* $F_\varepsilon(x)=h_\varepsilon(x_1)$, where $h_\varepsilon$ is a mollification of $h$, and
$(-\Delta)^{1/2}F_\varepsilon(x)=(|D|h_\varepsilon)(x_1)$ with $|D|=(-d^2/dt^2)^{1/2}=-R_1\frac d{dt}$ on the line. Hence
$E_\varepsilon(F;B(x_0,r))=\int_{\mathbb R}(|D|h_\varepsilon)\beta\,dt$, where $\beta(t)=\omega_{d-1}(r^2-(t-t_0)^2)_+^{(d-1)/2}$ is the measure
of the section $\{x_1=t\}$ of the ball. Now $\beta'(t)=r^{d-2}b((t-t_0)/r)$ with $b(\tau)=-(d-1)\omega_{d-1}\tau(1-\tau^2)_+^{(d-3)/2}$, which is
supported in $[-1,1]$, is in $L^{3/2}(\mathbb R)$ also for $d=2$, and has integral $0$. So $b$ is a multiple of an atom,
$\|\beta'\|_{H^1(\mathbb R)}\le C_dr^{d-1}$, and
$$|E_\varepsilon(F;B)|=\Big|\int h_\varepsilon\,R_1\beta'\,dt\Big|\le C\|h_\varepsilon\|_{BMO}\|\beta'\|_{H^1}\le C_d\|h\|_{BMO}r^{d-1}$$
(integrate by parts first with a mollification of $\beta$). $\square$

**Proposition 2.2 (cubes, and polytopes with a bounded number of faces, are not enough).** Let $\chi\in C_c^\infty([0,2))$, $0\le\chi\le1$,
$\chi=1$ on $[0,\frac32]$, and
$$F(x)=\frac{\chi(|x|)}{\log\frac{8}{|x|-1}}\quad(|x|>1),\qquad F(x)=0\quad(|x|\le1).$$
$F$ is continuous with compact support, and $F\notin\mathcal W$. But $F$ passes the test for all cubes (with arbitrary directions of the edges), and,
for all $n$ and $c>0$, for all convex polytopes $Q$ with at most $n$ facets and $|Q|\ge c\,(\operatorname{diam}Q)^d$.

*Proof.* *$F\notin\mathcal W$.* Let $U_\tau=B(0,1-\tau)$, $0<\varepsilon<\tau<\frac12$. Then $F_\varepsilon=0$ in $U_\tau$, and as $\varepsilon\to0$
$$-E_\varepsilon(F;U_\tau)\to c_d\int F(y)\int_{U_\tau}\frac{dx}{|x-y|^{d+1}}\,dy\ge c\int_{1<|y|<3/2}\frac{F(y)\,dy}{|y|-1+\tau}\ge
c'\int_0^{1/2}\frac{dt}{(t+\tau)\log(8/t)} .$$
The right side tends to $\infty$ as $\tau\to0$, and $\operatorname{Per}(U_\tau)\le C$.

*The test for $Q$.* Let $r=\operatorname{diam}Q$. We show for $I(Q)=\int_Q\int_{Q^c}|F(x)-F(y)||x-y|^{-d-1}dy\,dx$ that $I(Q)\le Cr^{d-1}$, $C$
depending on $d,n$. This is enough, because $|E_\varepsilon(F;Q)|\le c_d\int\rho_\varepsilon(z)I(Q-z)dz$ and
$\operatorname{Per}(Q)\ge c'r^{d-1}$. Let $I_k$ be the part of $I(Q)$ with $2^{-k-1}<|x-y|\le2^{-k}$. If $2^{-k}>r$, then $I_k\le C2^k|Q|$, and the sum
over these $k$ is $\le Cr^{d-1}$. If $2^{-k}\le r$ and $k<0$, then $I_k\le C2^k$, because $F$ has its support in $B(0,2)$; the sum is
$\le C\le Cr^{d-1}$. Let $k\ge0$, $2^{-k}\le r$ and $\operatorname{osc}_k(x)=\sup_{|y-x|\le2^{-k}}|F(x)-F(y)|$. Then
$I_k\le C2^k\int_{N_k}\operatorname{osc}_k$, $N_k=\{\operatorname{dist}(x,\partial Q)\le2^{-k}\}$, and $N_k$ is covered by at most $n$ sets
$\{x'+t\nu:x'\in P\cap B(x_P,2r),|t|\le2^{-k}\}$, $P$ a hyperplane with normal $\nu$. So
$$I_k\le C\,n\sup_{P,x_0}\int_{P\cap B(x_0,2r)}\operatorname{osc}_k\,dH^{d-1},$$
the supremum over all hyperplanes. Let $\delta(x)=\big||x|-1\big|$. We have $\operatorname{osc}_k(x)\le C/(k+1)$ if $\delta(x)\le2^{1-k}$, and
$\operatorname{osc}_k(x)\le C2^{-k}\big(1+\delta(x)^{-1}\log^{-2}(8/\delta(x))\,1_{\delta(x)\le1}\big)$ if $\delta(x)>2^{1-k}$ (the gradient of $F$).
Moreover
$$(4)\qquad H^{d-1}\{x\in P\cap B(x_0,2r):\delta(x)\le\tau\}\le Cr^{d-2}\min(r,\sqrt\tau)\qquad(0<\tau\le2):$$
if $h=\operatorname{dist}(0,P)$ and $x'$ is the coordinate in $P$ with origin at the foot point, then $|x|^2=h^2+|x'|^2$, so $|x'|^2$ is in an interval of
length $6\tau$, so $|x'|$ is in an interval of length $\le\sqrt{6\tau}$, and a sphere in $P$ meets $B(x_0,2r)$ in a set of measure $\le Cr^{d-2}$.
With (4) (for $\tau=2^{1-k}$, and for $\tau=2^{-l}$, $0\le l<k$)
$$\int_{P\cap B(x_0,2r)}\operatorname{osc}_k\le Cr^{d-2}\Big[\frac{\min(r,2^{-k/2})}{k+1}+2^{-k}r+\sum_{0\le l<k}\frac{2^{-(k-l)}}{(l+1)^2}\min(r,2^{-l/2})\Big].$$
Sum over $k\ge k_r=\max(0,\log_2\frac1r)$. The second and the third term give $\le Cr^{d-1}$. The first term gives at most
$Cr^{d-1}\sum_{k_r\le k\le2k_r+2}\frac1{k+1}\le Cr^{d-1}$ and $Cr^{d-2}\sum_{k>2k_r+2}2^{-k/2}\le Cr^{d-2}2^{-k_r}\le Cr^{d-1}$. $\square$

*Meaning.* $F$ has the critical modulus of continuity $1/\log(1/t)$ on one side of the sphere. A flat piece of $\partial Q$ of size $r$ sees the
sphere only at the scales between $r$ and $r^2$, and $\sum_{k\le j\le2k}1/j$ is bounded; the sphere itself sees all scales, and $\sum1/j=\infty$.

**Theorem 2.3 (compact families of shapes whose boundaries miss one set are not enough).** Let $\mathcal K$ be a compact metric space and $\kappa\mapsto
Q_\kappa\subset B(0,1)$ a family of sets of finite perimeter such that $\kappa\mapsto1_{Q_\kappa}\in L^1$ is continuous, $\inf|Q_\kappa|>0$ and
$\sup\operatorname{Per}(Q_\kappa)<\infty$. Let $\mathcal T=\{\lambda Q_\kappa+x:\kappa\in\mathcal K,\lambda>0,x\in\mathbb R^d\}$. Suppose that there is
one bounded set $U$ of finite perimeter, $|U|>0$, with
$$H^{d-1}(\partial^*U\cap\partial^*Q)=0\qquad\text{for all }Q\in\mathcal T.$$
Then some $F\in BMO\setminus\mathcal W$ passes the test for $\mathcal T$.

(Balls: $U$ = cube. Cubes in all directions, or the polytopes of Proposition 2.2: $U$ = ball. Ellipsoids of bounded eccentricity: $U$ = cube.)

*Proof.* Let $\mathcal N$ be the space of all $F\in BMO/\mathbb R$ that pass the test for $\mathcal T$, with the norm $\|F\|_{BMO}+\sup_{\varepsilon,Q}\lambda^{1-d}
|E_\varepsilon(F;Q)|$, $Q=\lambda Q_\kappa+x$; here $E_\varepsilon(F;Q)=\langle F,(-\Delta)^{1/2}(1_Q*\rho_\varepsilon)\rangle$, a bounded functional
on $BMO$, so $\mathcal N$ is complete. By Proposition 1.1 $\mathcal W\subset\mathcal N$ with a bounded inclusion. Suppose that $\mathcal N=\mathcal W$.
By the open mapping theorem $\|F\|_{\mathcal W}\le C_0\|F\|_{\mathcal N}$ on $\mathcal W$. Consider in $\dot W^{1,1}$ the convex symmetric set
$$\mathcal C=\Big\{v+\sum_ic_i\lambda_i^{1-d}1_{Q_i}*\rho_{\varepsilon_i}:\ v\in\mathcal S,\ \hat v\in C_c^\infty(\mathbb R^d\setminus\{0\}),\
\|\nabla v\|_{H^1}\le1,\ \sum_i|c_i|\le1,\ Q_i=\lambda_iQ_{\kappa_i}+x_i,\ \varepsilon_i>0\Big\}$$
(finite sums). Since the functions $(-\Delta)^{1/2}v$ are dense in a ball of $H^1$ around $0$, $\|F\|_{\mathcal W}\le C_1\sup_{u\in\mathcal C}|(F,u)|$
for all $F\in\mathcal W=(\dot W^{1,1})^*$. By the Hahn–Banach theorem the closure of $C_1\mathcal C$ contains the unit ball of $\dot W^{1,1}$. Apply this
to $u_n=1_U*\rho_{1/n}/\operatorname{Per}(U)$: there are $v_n$ with $\|\nabla v_n\|_{H^1}\le C_1$, finite signed measures $\nu_n$ of mass $\le C_1$ on
$P=\mathcal K\times(0,\infty)\times\mathbb R^d\times(0,\infty)\ni p=(\kappa,\lambda,x,\varepsilon)$, and $e_n$ with $\|\nabla e_n\|_1\le\frac1n$, such that
$$\nabla u_n=\nabla v_n+\int_P\lambda^{1-d}\nabla(1_{\lambda Q_\kappa+x}*\rho_\varepsilon)\,d\nu_n(p)+\nabla e_n .$$
Let $\bar P=\mathcal K\times(0,\infty)\times\mathbb R^d\times[0,\infty)$, $m_p=\lambda^{1-d}\nabla(1_{\lambda Q_\kappa+x}*\rho_\varepsilon)$ for
$\varepsilon>0$ and $m_p=\lambda^{1-d}D1_{\lambda Q_\kappa+x}$ for $\varepsilon=0$. These are vector measures of mass $\le C$. For $\psi\in
C_c^\infty(\mathbb R^d;\mathbb R^d)$ the function $\Phi_\psi(p)=\int\psi\cdot dm_p=-\lambda^{1-d}\int_{\lambda Q_\kappa+x}(\operatorname{div}\psi)*\rho_\varepsilon$
is continuous on $\bar P$ and vanishes at infinity of $\bar P$: $|\Phi_\psi|\le C\lambda\|\operatorname{div}\psi\|_\infty$ (use for $\lambda\to0$);
$|\Phi_\psi|\le\lambda^{1-d}\|\operatorname{div}\psi\|_1$ (use for $\lambda\to\infty$; $d\ge2$); $|\Phi_\psi|\le C\|\psi*\rho_\varepsilon\|_\infty\le
C\varepsilon^{-d}\|\psi\|_1$ (use for $\varepsilon\to\infty$); and $\Phi_\psi(p)=0$ if $\lambda,\varepsilon$ are bounded and $|x|$ is large. So after passing
to a subsequence $\nu_n\to\nu$ weak-* in the dual of $C_0(\bar P)$, $\nabla v_n\to w$ weak-* in $H^1=VMO^*$, $w\in H^1\subset L^1$, and
$$\frac{D1_U}{\operatorname{Per}(U)}=w\,dx+\int_{\bar P}m_p\,d\nu(p) .$$
Both sides are finite measures. Since $p\mapsto\int\psi\,dm_p$ is continuous for $\psi\in C_0$, the function $p\mapsto m_p(A)$ is Borel for every Borel
set $A$, and the last integral has the value $\int m_p(A)d\nu(p)$ on $A$. Take $A\subset\partial^*U$. Then $|A|=0$, so $w$ and all $m_p$ with
$\varepsilon>0$ vanish on $A$; for $\varepsilon=0$, $|m_p|(A)\le\lambda^{1-d}H^{d-1}(\partial^*Q\cap\partial^*U)=0$. So $D1_U$ vanishes on all Borel subsets
of $\partial^*U$, which is false. $\square$

**2.4. Positive results.**

(a) *Balls are enough if $(-\Delta)^{1/2}F\ge0$* (then it is a measure $T$, and $F\in\mathcal W$ if and only if $T(B(x,r))\le Cr^{d-1}$). Known:
Meyers–Ziemer, Amer. J. Math. 99 (1977), Theorem 4.7; Phuc–Torres 2008, Theorem 3.3 (I read both in the quotation in the introduction of Phuc–Torres 2017); Meyer for $d=2$; Cohen–DeVore–Tadmor, Theorem 2.5 and Remark 2.7. The absolute condition $|T|(B(x,r))\le Cr^{d-1}$ is sufficient for signed
measures $T$ (same place); it is not necessary (Phuc–Torres, Proposition 5.1).

(b) *For functions $F(x)=h(x_1)$ the cubes with edges parallel to the axes are enough*: $E_\varepsilon(F;Q)=\ell(Q)^{d-1}\big[R_1h_\varepsilon(a)-R_1h_\varepsilon(b)\big]$
if $Q$ has the projection $[a,b]$, so the test says $R_1h\in L^\infty+\mathbb R$, which is the criterion of Example 3.2. (Balls see nothing.)

(c) **In the plane, star-shaped Lipschitz domains with one fixed constant are enough.** Call $D$ an *$M$-Lipschitz graph domain* if after a similarity
$\partial D=\{r(\theta)\theta:\theta\in S^1\}$, $\frac1{1+M}\le r\le1$, $|r(\theta)-r(\theta')|\le M|\theta-\theta'|$. There is an absolute constant $M$ such
that for $F\in BMO(\mathbb R^2)$
$$\|F\|_{\mathcal W}\le M\sup_{\varepsilon,D}\frac{|E_\varepsilon(F;D)|}{H^1(\partial D)},\qquad D\ \text{over all }M\text{-Lipschitz graph domains}.$$
*Proof.* By Theorem A it is enough to bound $E_\varepsilon(F;U)=\int_UT_\varepsilon$ for the interior $U$ of a smooth Jordan curve. By a theorem of P. Jones
(Invent. Math. 102 (1990), Theorem 2; read as Theorem 1.3 in J. Krandel, arXiv:2208.06740) there is a rectifiable curve $\Gamma$ such that
$U\setminus\Gamma$ is the disjoint union of $M$-Lipschitz graph domains $\Omega_j$ with $\sum_jH^1(\partial\Omega_j)\le MH^1(\partial U)$. Since $|\Gamma|=0$ and
$T_\varepsilon$ is bounded, $E_\varepsilon(F;U)=\sum_jE_\varepsilon(F;\Omega_j)$. $\square$

This does not contradict Theorem 2.3: modulo similarities the $M$-Lipschitz graph domains are a compact family for the $L^1$ distance, but for every
$U$ of finite perimeter some of them meet $\partial^*U$ in positive length. For $d\ge3$ I do not know whether Lipschitz domains with one fixed
constant are enough (Krandel's paper has decompositions of this kind for special domains).

---

## 3. The criterion on examples

**Proposition 3.1 (functions of fewer variables).** Let $1\le k<d$, $f\in BMO(\mathbb R^k)$, $F(x)=f(x_1,\dots,x_k)$. Then
$\|F\|_{\mathcal W(\mathbb R^d)}=\|f\|_{\mathcal W(\mathbb R^k)}$ (finite or infinite), where $\mathcal W(\mathbb R)=R_1L^\infty(\mathbb R)/\mathbb R$. The
same holds on the torus.

*Proof.* Write $x=(x',x'')\in\mathbb R^k\times\mathbb R^{d-k}$; Proposition 1.1 and its proof are valid for $k=1$. For $u\in C_c^\infty(\mathbb R^d)$ let
$\bar u(x')=\int u\,dx''$. Then $\int(-\Delta)^{1/2}u\,dx''=(-\Delta_{x'})^{1/2}\bar u$ (put $\xi''=0$), so
$\int F(-\Delta)^{1/2}u=\int f(-\Delta_{x'})^{1/2}\bar u$, and $\|\nabla\bar u\|_1\le\|\nabla u\|_1$. This gives "$\le$". For "$\ge$" take
$u(x)=v(x')N^{k-d}\psi(x''/N)$, $\psi\ge0$, $\int\psi=1$: $\bar u=v$ and $\|\nabla u\|_1\le\|\nabla v\|_1+\frac CN\|v\|_1$. $\square$ (For the spaces $D_k$ this is Theorem 3.2 of Van Schaftingen 2006; the averaging is also in Janson 1977.)

**Example 3.2 (functions of one variable).** So $F(x)=h(x_1)$, $h\in BMO(\mathbb R)$, is in $\mathcal W$ if and only if the Hilbert transform $R_1h$ is
bounded (modulo constants); indeed $R_1^2=-1$ on $BMO(\mathbb R)/\mathbb R$. Consequences:

(i) $\log|x_1|\in\mathcal W$, because it is a multiple of $R_1\operatorname{sgn}$; and $\operatorname{sgn}x_1\notin\mathcal W$, $1_{\{x_1>0\}}\notin\mathcal W$.

(ii) Let $\psi\in C_c^\infty((\frac12,2))$, $\psi\ge0$, $\psi\ne0$ (or only continuous, with $R_1\psi$ bounded), $0\le a_j\le1$ and $h(t)=\sum_{j\ge1}a_j\psi(2^jt)$. Then
$$h(x_1)\in\mathcal W\iff\sum_ja_j<\infty .$$
"$\Leftarrow$" is clear, $\|\psi(2^jx_1)\|_{\mathcal W}\le\|R_1\psi\|_\infty$. For "$\Rightarrow$": $h$ is bounded with compact support in $(0,\infty)$, and
with our sign $R_1h(t)=\frac1\pi\int\frac{h(y)}{y-t}dy$ for $t<0$. For $-2^{-N-1}<t<0$ this is $\ge\frac1{2\pi}\sum_{j\le N}a_j\int\psi(2^jy)\frac{dy}y=c_\psi\sum_{j\le
N}a_j$. So $R_1h$ is unbounded near $0^-$ if $\sum a_j=\infty$, while it tends to $0$ at infinity.

(iii) If $a_j\to0$ and $\sum a_j=\infty$ in (ii), then $h$ is continuous. Hence $BMO$, $VMO$, $L^\infty$, $L^\infty\cap VMO$ on $\mathbb R^d$ and $\mathbb T^d$, and
$C(\mathbb T^d)$, do *not* have the weak form (nor has $C_c(\mathbb R^d)$, by Proposition 2.2). In particular $\mathcal W\ne BMO$. This is known: A. Uchiyama, Acta Math. 148 (1982) 215–241, Theorem 1 and Remark 1.2, after S. Janson, Math. Scand. 41 (1977) 140–152 (proof of Theorem 5, p. 150), who uses the same averaging;
it also follows from Proposition 1.2 and Van Schaftingen 2006, Proposition 5.1. (Liu–Xiao, in their Introduction after (1.10), call it uncertain whether the inclusion $\mathcal W\subset BMO$ is strict for $d\ge2$.) The Fefferman–Stein term $Y_0$ in (1.9) cannot be dropped even for continuous functions.

**Example 3.3 (jumps).** $F$ has an approximate jump at $x_0$ if for some unit vector $n$ and $a\ne b$, $F(x_0+rz)\to a1_{z\cdot n>0}+b1_{z\cdot n<0}$ in
$L^1_{loc}(dz)$ as $r\to0$. *No $F\in\mathcal W$ has an approximate jump.* Indeed $\|F(x_0+r\cdot)\|_{\mathcal W}=\|F\|_{\mathcal W}$, the convergence holds in
$\mathcal S'$ (the tails are controlled by $\|F\|_{BMO}$), so by (2) the half-space function would be in $\mathcal W$, against 3.2(i). Consequences:

* If $E$ has locally finite perimeter and $1_E\in\mathcal W$, then $|E|=0$ or $|E^c|=0$ (De Giorgi: at every point of the reduced boundary the blow-up is a half-space).
  So no characteristic function of a smooth, Lipschitz or finite-perimeter domain is in $\mathcal W$.
* A function that is smooth on both sides of a hypersurface and has a jump there is not in $\mathcal W$.
* If $F\in BV_{loc}\cap\mathcal W$, then the jump part of $DF$ is $0$ (Federer–Vol'pert: almost every point of the jump set is an approximate jump).

**Example 3.4 (logarithms).** $\log|x|\in\mathcal W$, with $Y=c\,x/|x|$: $\operatorname{div}(x/|x|)=(d-1)/|x|=c'(-\Delta)^{1/2}\log\frac1{|x|}$ modulo constants (known; Liu–Xiao). Hence
$\int\log|x-y|\,d\nu(y)\in\mathcal W$ for every finite signed measure $\nu$, with norm $\le C\|\nu\|$.

For infinite sums let $\eta(x)=\chi_0(x)\log\frac1{|x|}$, $\chi_0\in C_c^\infty(B(0,1))$ radial, $0\le\chi_0\le1$, $\chi_0=1$ on $B(0,\frac12)$. Let the balls
$B_i=B(x_i,\rho_i)$ be pairwise disjoint, $|a_i|\le1$, and $F=\sum_ia_i\,\eta\big(\frac{x-x_i}{\rho_i}\big)$. Then $F\in BMO$ with norm $\le C$ [for a ball $B$ of radius $r$, the terms
with $\rho_i\le4r$ have a bounded mean of $|\cdot|$ on $B$; of the terms with $\rho_i>4r$ either one has $\operatorname{dist}(x_i,B)<\rho_i/8$, then $B\subset B_i$ and it is the only one,
or their sum is bounded on $B$].

(a) *If $\sum_{B_i\subset B(x,r)}\rho_i^{d-1}\le Ar^{d-1}$ for all balls, then $\|F\|_{\mathcal W}\le C(1+A)$ for every choice of the $a_i$.*

(b) *If $\sum_i\min\big(1,\frac{\rho_i}{|x-x_i|}\big)^d\le A$ for all $x$, then $\|F\|_{\mathcal W}\le CA$ for every choice of the $a_i$.*

(c) *One logarithm in every cube of a Whitney layer at a hyperplane:* $x_{j,i}=2^{-j}(1,i)$, $i\in\mathbb Z^{d-1}$, $j\ge1$, $\rho_{j,i}=2^{-j-2}$, $a_{j,i}=a_j\ge0$. *Then
$F\in\mathcal W\iff\sum_ja_j<\infty$.* So for $a_j=1$ (or $a_j=1/j$) $F$ is in $BMO$ and not in $\mathcal W$. In (a) the constant $A$ is infinite for $a_j=1$, but only
logarithmically: every scale contributes $r^{d-1}$.

*Proof.* By (2) it is enough to treat finite sums. $T_i=(-\Delta)^{1/2}[\eta((\cdot-x_i)/\rho_i)]$ is locally integrable, $|T_i(x)|\le\frac C{\rho_i}\min\big(\frac{\rho_i}{|x-x_i|},
(\frac{\rho_i}{|x-x_i|})^{d+1}\big)$, and $\int T_i=0$ (it is in $H^1$).

(a) Let $B=B(x,r)$. We show $\int_B\sum_i|T_i|\le C(1+A)r^{d-1}$; then the theorem of Cohen–DeVore–Tadmor quoted in 2.4(a) applies. The $i$ with $\rho_i\le r$ and $B_i\cap
B(x,2r)\ne\emptyset$ give $\le\sum C\rho_i^{d-1}\le CAr^{d-1}$. The $i$ with $\rho_i\le r$ and $2^lr\le|x-x_i|<2^{l+1}r$, $l\ge0$, $B_i\cap B(x,2r)=\emptyset$, give
$\le Cr^d(2^lr)^{-d-1}\sum\rho_i^d\le Cr^{d-1}2^{-l}$, because the balls are disjoint. The $i$ with $\rho_i>r$ and $B(x_i,\rho_i/2)\cap B=\emptyset$: $|T_i|\le C\rho_i^d|x-x_i|^{-d-1}$ on
$B$, and with $|x-x_i|\sim2^lr$ again $\sum\rho_i^d\le C(2^lr)^d$, total $\le Cr^{d-1}$. The $i$ with $\rho_i>r$ and $B(x_i,\rho_i/2)\cap B\ne\emptyset$: at most $C$ of them, and $\int_B\frac{dy}{|y-x_i|}\le Cr^{d-1}$.

(b) Let $U$ be bounded with smooth boundary, $\mu=H^{d-1}\lfloor\partial U$, $m_l=\min(|U\cap2^lB_i|,|2^lB_i\setminus U|)/|2^lB_i|$, and $c\in\{0,1\}$ the majority value of $1_U$ in $B_i$. As $\int T_i=0$,
$\int_UT_i=\int(1_U-c)T_i$. The set $A=\{1_U\ne c\}\cap B_i$ gives $\le C\int_A\frac{dx}{|x-x_i|}\le C|A|^{(d-1)/d}\le C\mu(B_i)$ (relative isoperimetric inequality). The mean of $|1_U-c|$ over $2^lB_i$ is
$\le C\sum_{l'\le l}m_{l'}$ (see (6) in Section 4), and $m_{l'}\le C(2^{l'}\rho_i)^{1-d}\mu(2^{l'}B_i)$, so the shells $2^lB_i\setminus2^{l-1}B_i$ give
$\le C\rho_i^{d-1}\sum_{l\ge1}2^{-l}\sum_{l'\le l}m_{l'}\le C\sum_{l'}2^{-l'd}\mu(2^{l'}B_i)$. Together $|\int_UT_i|\le C\int\min(1,\frac{\rho_i}{|y-x_i|})^dd\mu(y)$. Sum over $i$ and use Theorem A.

(c) For fixed $j$ the family satisfies (b) with $A$ independent of $j$; so $\sum a_j<\infty$ implies $F\in\mathcal W$. Let $F\in\mathcal W$. The mean of $F(x_1,x'+z)$ over
$z\in[0,1]^{d-1}$ is in $\mathcal W$ (convexity and (2)); it is $h(x_1)=\sum_ja_j\psi(2^jx_1)$ with $\psi(t)=c\int_{\mathbb R^{d-1}}\eta(4t-4,z)dz$, a non-negative Hölder continuous function supported
in $[\frac34,\frac54]$. By 3.1 and 3.2(ii) $\sum a_j<\infty$. $\square$

**Example 3.5 (a characteristic function in $\mathcal W$: the snowflake).** Let $\Omega\subset\mathbb R^2$ be a bounded open set such that $K=\partial\Omega$ is *uniformly non-flat*: there is
$\eta_0>0$ such that every line segment $I$ of length $r\le\operatorname{diam}K$ contains a point $p$ with $\operatorname{dist}(p,K)\ge\eta_0r$. Then
$$1_\Omega\in\mathcal W(\mathbb R^2),\qquad\text{and }1_{\Omega\times\mathbb R^{d-2}}\in\mathcal W(\mathbb R^d).$$
The von Koch snowflake domain is an example. Compare with 3.3: $1_\Omega\in\mathcal W$ is impossible if $\partial\Omega$ has a rectifiable piece in the sense of 3.3. What decides is not the size of
the jump and not the dimension of the jump set, but whether the jump set is flat at many scales in the same place.

*Proof.* By 3.1 let $d=2$. We show for the interior $U$ of a smooth Jordan curve $\Gamma$, $L=H^1(\Gamma)$,
$$(5)\qquad I(U)=\int_U\int_{U^c}\frac{|1_\Omega(x)-1_\Omega(y)|}{|x-y|^3}\,dy\,dx\le CL ,$$
$C$ depending only on $\Omega$. This is enough, since $|E_\varepsilon(1_\Omega;U)|\le c_2\int\rho_\varepsilon(z)I(U-z)dz$. Let $\operatorname{diam}K=1$ and let $I_k$ be the part of $I(U)$ with
$2^{-k-1}<|x-y|\le2^{-k}$.

*Large scales.* If $2^{-k}\ge\operatorname{diam}\Gamma$, then $I_k\le C2^{3k}|U|2^{-2k}$, and the sum over these $k$ is $\le C|U|/\operatorname{diam}\Gamma\le CL$. If $2^{-k}\ge1$: exactly one of $x,y$ is in
$\Omega$; the pairs with $x\in U\cap\Omega$ give $\le C2^k|U\cap\Omega|$, and the pairs with $x\in U\setminus\Omega$, $y\in\Omega$ give $\le C2^{3k}\min(|U|,2^{-2k})|\Omega|\le C2^{2k}|U|^{1/2}$. The sum over $k\le0$ is
$\le C(|U\cap\Omega|+|U|^{1/2})\le C|U|^{1/2}\le CL$, because $|\Omega|\le C$.

*Small scales, $2^{-k}<\min(1,\operatorname{diam}\Gamma)$.* If $x\in Q$, $Q$ dyadic with $\ell(Q)=2^{-k}$, the segment $[x,y]\subset3Q$ meets $\Gamma$ and $K$. So
$I_k\le C2^{-k}N_k$, where $N_k$ is the number of $Q$ in $\mathcal N_k=\{Q:\ell(Q)=2^{-k},3Q\cap\Gamma\ne\emptyset,3Q\cap K\ne\emptyset\}$. We must show $\sum_k\sum_{Q\in\mathcal N_k}\ell(Q)\le CL$. Let
$\beta(Q)$ be the number such that $\Gamma\cap9Q$ is contained in a strip of half-width $\beta(Q)\ell(Q)$, and minimal with this property. By P. Jones' theorem (Invent. Math. 102 (1990); read as (1.2) in Schul,
arXiv:math/0602675, with $3Q$; for $9Q$ pass to a dyadic ancestor) $\sum_Q\beta(Q)^2\ell(Q)\le CL$. So for each $\delta>0$ the cubes with $\beta(Q)>\delta$ give $\le C\delta^{-2}L$. Let $\delta=\eta_0/64$, $Q\in\mathcal N_k$ and $\beta(Q)\le\delta$. Take $a\in\Gamma\cap3Q$. Since
$\operatorname{diam}\Gamma>\ell(Q)$, some point of $\Gamma$ has distance $\ge\ell(Q)/2$ from $a$, so $\Gamma$ contains an arc from $a$ to a point $b$, $|a-b|=\ell(Q)/2$, inside $\bar B(a,\ell(Q)/2)\subset9Q$. The projection of this arc to the axis of the
strip contains a segment $I$ of length $\ell(Q)/4$. Let $p\in I$ with $\operatorname{dist}(p,K)\ge\eta_0\ell(Q)/4$. All points of the arc whose projection $q\in I$ satisfies $|q-p|\le\eta_0\ell(Q)/16$ have distance
$\le\frac{\eta_0\ell(Q)}{16}+\delta\ell(Q)\le\frac{\eta_0\ell(Q)}8$ from $p$. So
$$\Gamma_Q=\{z\in\Gamma\cap9Q:\ \tfrac{\eta_0}8\ell(Q)\le\operatorname{dist}(z,K)\le20\,\ell(Q)\}\quad\text{has}\quad H^1(\Gamma_Q)\ge\tfrac{\eta_0}{16}\ell(Q),$$
because projections do not increase $H^1$. A point $z$ is in $\Gamma_Q$ for at most $C(\eta_0)$ cubes $Q$, since $\ell(Q)$ is comparable with $\operatorname{dist}(z,K)$. So these cubes give $\le C(\eta_0)L$. This proves (5).

*The snowflake is uniformly non-flat.* $K$ is a union of three similar copies of the von Koch curve $\mathcal K$, and for every $m$ it is a union of $3\cdot4^m$ copies of $\mathcal K$ with diameter $c3^{-m}$, of which at most $N_0$ meet a given disc of radius $3^{-m}$ (the
corresponding triangles of the construction have disjoint interiors). If $K$ is not uniformly non-flat, there are segments $I_n$ of length $r_n\le\operatorname{diam}K$ with $\sup_{I_n}\operatorname{dist}(\cdot,K)\le r_n/n$. Rescale by $3^m\sim1/r_n$ and pass to
a limit: a segment of positive length is contained in a union of at most $CN_0$ isometric (or similar) copies of $\mathcal K$. By Baire's theorem $\mathcal K$ contains a segment $J$ of positive length. $\mathcal K$ is a simple arc, so $J$ is a subarc and contains one of the
small copies of $\mathcal K$. Then $\mathcal K$ is contained in a line, which is false. $\square$

*Remark.* This example is outside the range of Theorem B below: no non-constant characteristic function $1_E$ is in $B^s_{p,\infty}$ with $s>1/p$. [With $\frac1p<s'<\min(1,s)$, $p>1$, the norm gives
$\|1_E(\cdot+h)-1_E\|_{L^p(B)}\le C_B|h|^{s'}$ for small $h$, so $\|1_E(\cdot+h)-1_E\|_{L^1(B)}\le C|h|^{s'p}$ with $s'p>1$, so $\nabla1_E=0$; for $p=1$, $s>1$ one has $\nabla1_E\in L^1_{loc}$.] Theorem B is sharp for spaces,
not for single functions.

---

## 4. The weak form in the Besov and Triebel–Lizorkin scales

**Theorem B.** Let $d\ge2$, $1\le p<\infty$, $0<q\le\infty$, $0\le s\le d/p$.

(a) If $s>\frac1p$, then $B^s_{p,q}\subset\mathcal W$ and $F^s_{p,q}\subset\mathcal W$.

(b) If $s=\frac1p$, then $B^{1/p}_{p,q}\subset\mathcal W$ if and only if $q\le1$, and $F^{1/p}_{p,q}\subset\mathcal W$ if and only if $p=1$ (any $q$).

(c) If $s<\frac1p$, then $1_{\{x_1>0\}}$ is in $B^s_{p,q}$ and in $F^s_{p,q}$, so neither space has the weak form.

For $p=\infty$: $\dot B^0_{\infty,q}\cap BMO$ has the weak form if and only if $q\le1$. The same statements hold on $\mathbb T^d$ (with the suprema over balls of radius
$r\le1$). In all cases: *the space has the weak form if and only if every function $h(x_1)$ in it has a bounded Hilbert transform.*

(On $\mathbb R^d$, for $s>\frac1p$, the space contains no non-constant function $h(x_1)$, because $r^{s-d/p}\|h(x_1)\|_{L^p(B(0,r))}\sim r^{s-1/p}\|h\|_{L^p(-r,r)}$.)

### 4.1. Reduction to a packing inequality

For a bounded open set $U$ with smooth boundary put $J(F;U)=\sum_{j\in\mathbb Z}2^j\int|\Delta_jF|\,|\zeta_j*1_U|\,dx$, where $\hat\zeta(\xi)=|\xi|\sum_{|n|\le1}\hat\varphi(2^n\xi)$,
$\zeta_j=2^{jd}\zeta(2^j\cdot)$; $\zeta\in\mathcal S$, $\int\zeta=0$.

*If $J(F;U)\le C\operatorname{Per}(U)$ for all $U$, then $\|F\|_{\mathcal W}\le C$.* For $u\in C_c^\infty$ and $g=(-\Delta)^{1/2}u\in H^1$ the partial sums $\sum_{|j|\le N}\Delta_jg$ converge to $g$ in
$H^1$ (the multipliers satisfy the Mikhlin condition uniformly, and the convergence is trivial on a dense set). Since $\Delta_jg=\Delta_j(2^j\zeta_j*u)$, $\int Fg=\lim_N\sum_{|j|\le N}2^j\int\Delta_jF\,(\zeta_j*u)$. Insert
$u=\int_0^\infty1_{\{u>t\}}dt-\int_{-\infty}^01_{\{u<t\}}dt$: $|\int Fg|\le\int_0^\infty J(F;\{u>t\})dt+\int_{-\infty}^0J(F;\{u<t\})dt\le C\int|\nabla u|$ by Sard's theorem and the coarea formula. Use Proposition 1.1.

*A bound for $\zeta_j*1_U$.* For a ball or cube $Q$ let $m(Q)=\min(|U\cap Q|,|Q\setminus U|)/|Q|\in[0,\frac12]$. For every $N$
$$(6)\qquad|\zeta_j*1_U(x)|\le C_N\sum_{i\ge0}2^{-iN}m(B(x,2^{i-j})).$$
Proof: let $B_i=B(x,2^{i-j})$ and let $c_i\in\{0,1\}$ be the majority value of $1_U$ on $B_i$. The mean of $|1_U-c_i|$ on $B_i$ is $m(B_i)$. If $c_i\ne c_{i-1}$, then at least half of $B_{i-1}$ carries the minority
value of $B_i$, so $m(B_i)\ge2^{-d-1}$. Hence the mean of $|1_U-c_0|$ on $B_i$ is $\le C\sum_{l\le i}m(B_l)$. Since $\zeta_j*1_U=\zeta_j*(1_U-c_0)$ and $\zeta$ is rapidly decreasing, (6) follows.

*Grids.* For $\alpha\in\{0,\frac13\}^d$ let $\mathcal D^\alpha=\bigcup_k\mathcal D^\alpha_k$, $\mathcal D^\alpha_k=\{2^{-k}([0,1)^d+n+(-1)^k\alpha):n\in\mathbb Z^d\}$. Each $\mathcal D^\alpha$ is a nested dyadic grid, and every ball of radius
$\le2^{-k}/8$ is contained in a cube of $\mathcal D_k^\alpha$ for some $\alpha$ (in each coordinate the end points of the two grids have distance $\ge2^{-k}/3$). So $m(B(x,2^{i-j}))\le C\sum_\alpha m(Q)$, $x\in Q\in\mathcal D^\alpha_k$, $k=j-i-3$. We write $i$ for $i+3$ and get
$$(7)\qquad J(F;U)\le C_N\sum_\alpha\sum_{i\ge3}2^{-i(N-1)}\sum_{Q\in\mathcal D^\alpha}\ell(Q)^{d-1}g_i(Q)\,m(Q),\qquad g_i(Q)=\frac1{|Q|}\int_Q|\Delta_{k+i}F|\ \ (Q\in\mathcal D^\alpha_k).$$

### 4.2. The packing lemma

Fix one grid $\mathcal D$, a bounded open $U$ with smooth boundary, and $\mu=H^{d-1}\lfloor\partial U$. By the relative isoperimetric inequality
$m(Q)\le(c_1\ell(Q)^{1-d}\mu(Q))^{d/(d-1)}$; since $m(Q)\le\frac12$ this also gives $m(Q)\le c_1\ell(Q)^{1-d}\mu(Q)$ ($c_1\ge\frac12$). Fix $\kappa=\kappa(d)\in(0,1)$ with $\kappa_1:=(c_1\kappa)^{d/(d-1)}<2^{-d-2}$. A cube $Q$ is *heavy* if $\mu(Q)\ge\kappa\ell(Q)^{d-1}$.

**Lemma 4.1.** Let $g:\mathcal D\to[0,1]$ and $A\ge1$ be such that
$$(8)\qquad\sum_{Q\in\mathcal D,\,Q\subset R}\ell(Q)^{d-1}g(Q)m(Q)\le A\,\mu(R)\qquad\text{for all heavy }R\in\mathcal D .$$
Then $\sum_{Q\in\mathcal D}\ell(Q)^{d-1}g(Q)m(Q)\le(A+\kappa^{-1})\operatorname{Per}(U)$. (Maximal cubes of this kind also give the dyadic boxing inequality: D. Spector, C. B. Stockdale, D. Stolyarov, arXiv:2505.02053, Lemma 1.14.)

*Proof.* Heavy cubes have $\ell(Q)^{d-1}\le\kappa^{-1}\operatorname{Per}(U)$, so every heavy cube is contained in a maximal one. The maximal heavy cubes $R\in\mathcal M$ are disjoint, and $\sum_{R\in\mathcal M}\ell(R)^{d-1}\le\kappa^{-1}\operatorname{Per}(U)$. By (8) the cubes contained
in some $R\in\mathcal M$ give $\le A\sum_{\mathcal M}\mu(R)\le A\operatorname{Per}(U)$. Let $\mathcal G$ be the set of the other cubes. If $Q\in\mathcal G$, then $Q$ and all its ancestors are not heavy, so $m\le\kappa_1$ for all of them. The majority value of $1_U$ is the same for a cube of $\mathcal G$ and its parent $\hat Q$, otherwise
$m(\hat Q)\ge2^{-d}(1-\kappa_1)>\kappa_1$. For large ancestors it is $0$, because $|U|<\infty$. So $m(Q)=|U\cap Q|/|Q|$ for $Q\in\mathcal G$. If $x\in U$, then small cubes around $x$ are contained in $U$ and are not in $\mathcal G$, so $x$ is in some $R(x)\in\mathcal M$, and the cubes of $\mathcal G$ that contain $x$ are strict ancestors of $R(x)$. Therefore
$$\sum_{Q\in\mathcal G}\ell(Q)^{d-1}g(Q)m(Q)\le\int_U\sum_{Q\in\mathcal G,\,Q\ni x}\ell(Q)^{-1}dx\le\int_U\ell(R(x))^{-1}dx\le\sum_{R\in\mathcal M}\ell(R)^{d-1}\le\kappa^{-1}\operatorname{Per}(U).\qquad\square$$

### 4.3. $B^{1/p}_{p,1}\subset\mathcal W$, and part (a)

**Lemma 4.2.** Let $1\le p<\infty$ and suppose that for all $R\in\mathcal D$
$$(9)\qquad\sum_{n\ge0}2^{-n(d-1)/p}\Big(\sum_{Q\subset R,\ \ell(Q)=2^{-n}\ell(R)}g(Q)^p\Big)^{1/p}\le1 .$$
Then (8) holds with a constant $A=A(d,p)$.

*Proof.* Let $R$ be heavy, $a=\ell(R)^{1-d}\mu(R)\ge\kappa$. For the cubes $Q\subset R$ with $\ell(Q)=2^{-n}\ell(R)$ we have $\sum m(Q)^{p'}\le\sum m(Q)\le c_1\sum\ell(Q)^{1-d}\mu(Q)=c_12^{n(d-1)}a$ if $p>1$. By Hölder's inequality (for $p=1$ use $m\le\frac12$)
$$\sum_{Q}\ell(Q)^{d-1}g(Q)m(Q)\le C\,2^{-n(d-1)}\ell(R)^{d-1}\Big(\sum_Qg(Q)^p\Big)^{1/p}\big(2^{n(d-1)}a\big)^{1-1/p}=C\,\ell(R)^{d-1}a^{1-1/p}\;2^{-n(d-1)/p}\Big(\sum_Qg(Q)^p\Big)^{1/p}.$$
Sum over $n$ with (9): the result is $\le C\ell(R)^{d-1}a^{1-1/p}\le C\kappa^{-1/p}\ell(R)^{d-1}a=C\kappa^{-1/p}\mu(R)$. $\square$

*Proof of $B^{1/p}_{p,1}\subset\mathcal W$.* Let $\|F\|_{B^{1/p}_{p,1}}\le1$, $R\in\mathcal D_K$, $Q\in\mathcal D_{K+n}$, $j=K+n+i$. By Hölder's inequality $\sum_Qg_i(Q)^p\le2^{(K+n)d}\int_R|\Delta_jF|^p$, so the $n$-th term in (9) for $g=g_i$ is at most
$$2^{-n(d-1)/p}2^{(K+n)d/p}\|\Delta_jF\|_{L^p(R)}=\ell(R)^{\frac1p-\frac dp}\,2^{(K+n)/p}\|\Delta_jF\|_{L^p(R)}\le\ell(R)^{\frac1p-\frac dp}\,2^{j/p}\|\Delta_jF\|_{L^p(R)} .$$
Since $R$ is contained in a ball of radius $\sqrt d\,\ell(R)$ and $2^{-j}\le\ell(R)$, the sum over $n$ is $\le C$. Also $g_i\le\sup_j\|\Delta_jF\|_\infty\le C$. By Lemmas 4.2, 4.1 and (7) with $N=3$, $J(F;U)\le C\operatorname{Per}(U)$. $\square$

*Proof of (a), and of (b) for $B$, $q\le1$.* $B^{1/p}_{p,q}\subset B^{1/p}_{p,1}$ for $q\le1$. If $s>\frac1p$, then $B^s_{p,\infty}\subset B^{1/p}_{p,1}$:
$$r^{\frac1p-\frac dp}\sum_{2^{-j}\le r}2^{j/p}\|\Delta_jF\|_{L^p(B(x,r))}\le\sum_{2^{-j}\le r}(2^jr)^{\frac1p-s}\|F\|_{B^s_{p,\infty}}\le C\|F\|_{B^s_{p,\infty}},$$
and $B^s_{p,q},F^s_{p,q}\subset B^s_{p,\infty}$. $\square$

### 4.4. $F^1_{1,\infty}\subset\mathcal W$

This contains all $F^1_{1,q}$. Let $\|F\|_{F^1_{1,\infty}}\le1$, i.e. $\int_{B(x,r)}\sup_{2^{-j}\le r}2^j|\Delta_jF|\le r^{d-1}$. For $R\in\mathcal D_K$ and $x\in R$ let $V_R(x)=\sup_{k\ge K}2^kg_i(Q_k(x))$, $x\in Q_k(x)\in\mathcal D_k$.

**Lemma 4.3.** $\int_RV_R\le C2^{ia}\ell(R)^{d-1}$ with $a=4d+2$.

*Proof.* Let $f_j=\Delta_jF$, $b=2d+1$ and $f_j^*(x)=\sup_z|f_j(x-z)|(1+2^j|z|)^{-2b}$, which is finite. We claim
$$(10)\qquad f_j^*(x)^{1/2}\le C\int2^{jd}(1+2^j|x-y|)^{-b}|f_j(y)|^{1/2}dy .$$
By scaling $j=0$. $f_0=\theta*f_0$ with a Schwartz function $\theta$, $|\theta(w)|\le C(1+|w|)^{-2b}$, and $|f_0(y)|\le|f_0(y)|^{1/2}f_0^*(x)^{1/2}(1+|x-y|)^b$. So
$$|f_0(x-z)|(1+|z|)^{-2b}\le Cf_0^*(x)^{1/2}\int(1+|x-z-y|)^{-2b}(1+|z|)^{-2b}(1+|x-y|)^b|f_0(y)|^{1/2}dy\le Cf_0^*(x)^{1/2}\int(1+|x-y|)^{-b}|f_0(y)|^{1/2}dy ;$$
take the supremum over $z$ and divide. This proves (10). For $x\in Q\in\mathcal D_k$, $k\ge K$, $j=k+i$, we have $2^kg_i(Q)\le2^k\sup_Q|f_j|\le C2^{2bi}2^jf_j^*(x)$. Let $W=\sup_{2^{-j}\le\ell(R)}2^j|f_j|$. By (10), with the Hardy–Littlewood maximal function $\mathcal M$,
$$V_R(x)\le C2^{2bi}\Big[\mathcal M(W^{1/2}1_{3R})(x)+\sup_{2^{-j}\le\ell(R)}2^{j/2}\int_{|x-y|\ge\ell(R)}2^{jd}(2^j|x-y|)^{-b}dy\Big]^2,$$
where we used $|f_j|\le C$ outside $3R$. The supremum is $\le C\sup_j2^{j/2}(2^j\ell(R))^{d-b}\le C\ell(R)^{-1/2}$. Since $\int(\mathcal M(W^{1/2}1_{3R}))^2\le C\int_{3R}W\le C\ell(R)^{d-1}$, the lemma follows. $\square$

*Verification of (8) for $g=g_i/C$ with $A=C2^{ia}$.* For a cube $K$ let $a(K)=\ell(K)^{1-d}\mu(K)$. The cubes $Q\subset K$ with $\ell(Q)=2^{-n}\ell(K)$ satisfy $\sum|Q|m(Q)\le|K|\min(\frac12,c_12^{-n}a(K))$, hence
$$\sum_{Q\subset K}|Q|m(Q)\le C|K|(1+\log_2^+a(K))\le C|K|\Big(2+\sum_{l\ge1}1_{a(K)\ge2^l}\Big).$$
Let $R$ be heavy and, for $n\in\mathbb Z$, $\mathcal C_n=\{Q\subset R:2^n\le\ell(Q)^{-1}g_i(Q)<2^{n+1}\}$, with the maximal elements $\mathcal C_n^{\max}$. Then
$$\sum_{Q\subset R}\ell(Q)^{d-1}g_i(Q)m(Q)=\sum_n\sum_{Q\in\mathcal C_n}|Q|\frac{g_i(Q)}{\ell(Q)}m(Q)\le C\sum_n2^n\sum_{K\in\mathcal C_n^{\max}}|K|\Big(2+\sum_{l\ge1}1_{a(K)\ge2^l}\Big).$$
On $K\in\mathcal C_n$ we have $V_R\ge2^n$, and the cubes of $\mathcal C^{\max}_n$ are disjoint, so $\sum_n2^n\sum_{K\in\mathcal C_n^{\max}}|K|\le\int_R\sum_{2^n\le V_R}2^n\le2\int_RV_R\le C2^{ia}\ell(R)^{d-1}\le C\kappa^{-1}2^{ia}\mu(R)$. For $l\ge1$ let $P\subset R$ run through the maximal cubes with $a(P)\ge2^l$. They are disjoint,
$\sum_P\ell(P)^{d-1}\le2^{-l}\mu(R)$, every $K\subset R$ with $a(K)\ge2^l$ is in one $P$, and $V_P\ge2^n$ on $K\in\mathcal C_n$, $K\subset P$. So these $K$ give $\sum_n2^n\sum|K|\le\sum_P2\int_PV_P\le C2^{ia}2^{-l}\mu(R)$. Sum over $l$. $\square$

With Lemma 4.1 and (7), $N=a+3$, we get $J(F;U)\le C\operatorname{Per}(U)$, so $F^1_{1,\infty}\subset\mathcal W$.

### 4.5. The negative statements

(c) $\Delta_j1_{\{x_1>0\}}=\Theta(2^jx_1)$ with $|\Theta(t)|\le C_M(1+|t|)^{-M}$. For $2^{-j}\le r$: $\|\Delta_j1_{\{x_1>0\}}\|^p_{L^p(B(x,r))}\le C2^{-j}r^{d-1}$, so the $B^s_{p,q}$ norm is $\le C\sup_r\|((2^jr)^{s-1/p})_{2^{-j}\le r}\|_{\ell^q}<\infty$ for $s<\frac1p$ (and for $s=\frac1p$, $q=\infty$).
For $F^s_{p,q}$: $\big(\sum_{2^{-j}\le r}2^{jsq}|\Theta(2^jx_1)|^q\big)^{1/q}\le C|x_1|^{-s}$ if $s>0$ and $\le C(1+\log^+\frac r{|x_1|})^{1/q}$ if $s=0$; its $L^p(B(x,r))$ norm is $\le Cr^{d/p-s}$, since $sp<1$. By 3.2(i) the function is not in $\mathcal W$.

(b) Let $h(t)=\sum_{l\ge1}a_l\psi(2^lt)$ as in 3.2(ii), $0\le a_l\le1$. For $l\le j$, $|\Delta_j[\psi(2^l\cdot)](t)|\le C_M2^{-(j-l)M}(1+2^l|t|)^{-M}$, and for $l>j$ it is $\le C_M2^{j-l}(1+2^j|t|)^{-M}$. Therefore $2^{j/p}\|\Delta_jh\|_{L^p(\mathbb R)}\le C\sum_l2^{-|j-l|}a_l$, also for $p=\infty$.
With $F(x)=h(x_1)$, $\|\Delta_jF\|_{L^p(B(x,r))}\le Cr^{(d-1)/p}\|\Delta_jh\|_{L^p(\mathbb R)}$, so $\|F\|_{B^{1/p}_{p,q}}\le C\|(a_l)\|_{\ell^q}$. If $q>1$ take $(a_l)\in\ell^q\setminus\ell^1$. Then $F\notin\mathcal W$.

For $F^{1/p}_{p,q}$, $p>1$, take $(a_l)\in\ell^p\setminus\ell^1$. We may assume $q\le p$. If $2^{-n}\le|t|<2^{1-n}$, the bounds above ($M$ large) give $2^{j/p}|\Delta_jh(t)|\le C2^{n/p}\sum_la_l2^{-c|j-l|}2^{-|l-n|/p}$, $c=1-\frac1p>0$. Take the $\ell^q$ norm in $j$ and then use Hölder's inequality in $l$:
$\big(\sum_j2^{jq/p}|\Delta_jh(t)|^q\big)^{1/q}\le C2^{n/p}\big(\sum_la_l^p2^{-|l-n|/2}\big)^{1/p}$. The $L^p(dt)$ norm is $\le C\|(a_l)\|_{\ell^p}$. Integrate over $B(x,r)$ as before: $\|F\|_{F^{1/p}_{p,q}}\le C\|(a_l)\|_{\ell^p}$, and $F\notin\mathcal W$.

For $p=\infty$, $q\le1$: $\dot B^0_{\infty,1}\subset L^\infty$ is invariant under $R_j$, and $F=\sum R_j(-R_jF)$. $\square$

### 4.6. Remarks

(i) *$B^s_{p,q},F^s_{p,q}\subset BMO$ for $s>0$, with continuous inclusion.* $\|F\|_{BMO}^2$ is equivalent to $\sup_Br^{-d}\int_B\sum_{2^{-j}\le r}|\Delta_jF|^2$. If $p\ge2$, $\|\Delta_jF\|^2_{L^2(B)}\le|B|^{1-2/p}\|\Delta_jF\|^2_{L^p(B)}\le Cr^d(2^jr)^{-2s}\|F\|^2$. If $p<2$, $|\Delta_jF|^2\le C\|F\|^{2-p}|\Delta_jF|^p$ and
$\int_B|\Delta_jF|^p\le r^d(2^jr)^{-sp}\|F\|^p$. Sum over $j$.

(ii) *$\dot W^{1,d}\subset B^s_{p,q}$ if $s<\min(1,\frac dp)$, or $s=\min(1,\frac dp)$ and $q\ge d$.* If $p\le d$: $r^{s-d/p}2^{js}\|\Delta_jF\|_{L^p(B)}\le C(2^jr)^{s-1}2^j\|\Delta_jF\|_{L^d}$. If $p>d$: $r^{s-d/p}2^{js}\|\Delta_jF\|_p\le C(2^jr)^{s-d/p}2^j\|\Delta_jF\|_d$. And $(2^j\|\Delta_jF\|_d)_j\in\ell^d$ because $\dot F^1_{d,2}\subset\dot B^1_{d,d}$, $d\ge2$.
So for $1<p<\infty$ the threshold $s=\frac1p$ of Theorem B is in the interior of the range $0\le s<\min(1,\frac dp)$ in which $\dot W^{1,d}\subset X\subset BMO$ for all $q\le2$ (and all $q$ if $s>0$).

(iii) *The torus.* $J(F;U)=J(F;U^c)$. Use the grids $2\pi\cdot\mathcal D^\alpha_k$, $k\ge0$, of $\mathbb T^d$ with the top cube $\mathbb T^d$. Balls of radius $\ge\pi/4$ in (6) are replaced by $\mathbb T^d$; they contribute $\le C\sum_j2^{-j(N-1)}\|\Delta_jF\|_\infty m(\mathbb T^d)\le C\|F\|\operatorname{Per}(U)$. In Lemma 4.1: if $\mathbb T^d$ is heavy, use (8) for $R=\mathbb T^d$; if not,
all cubes of $\mathcal G$ have the majority value of $\mathbb T^d$, which is $0$ after exchanging $U$ and $U^c$ if necessary. The rest is unchanged.

### 4.7. Consequences

1. *All classical critical spaces have the weak form:* $\dot B^{d/p}_{p,q}$ and $\dot F^{d/p}_{p,q}$ for all $1\le p<\infty$, $0<q\le\infty$, because $\frac dp>\frac1p$. For $p>d$ the space $\dot B^{d/p}_{p,\infty}$ is not contained in $\{F:(-\Delta)^{1/2}F\in L^{d,\infty}\}$. (This case also follows from known embeddings
of $W^{1,1}$ into Besov spaces, see Section 10.)
2. *$Q_\alpha(\mathbb R^d)$, $0<\alpha<1$: the weak form holds if and only if $\alpha>\frac12$.* ($Q_\alpha=B^\alpha_{2,2}$, $\dot W^{1,d}\subset Q_\alpha\subset BMO$.) For $\alpha\le\frac12$ it fails: for $\alpha<\frac12$ by the function $1_{\{x_1>0\}}$, for $\alpha=\frac12$ by a continuous function of $x_1$.
3. *Morrey–Sobolev spaces $\{F:\int_{B(x,r)}|\nabla F|^p\le Cr^{d-p}\}$, $1\le p\le d$: the weak form holds if and only if $p>1$.* For $p>1$ the space is contained in $B^1_{p,\infty}$ ($\Delta_jF=2^{-j}\sum_m\varphi^{(m)}_j*\partial_mF$ with Schwartz functions $\varphi^{(m)}$). (For $p>1$ this also follows from Cohen–DeVore–Tadmor, Theorem 2.5, because the Riesz transforms are bounded on the Morrey spaces with $p>1$.) For $p=1$ take $F(x)=h(x_1)$, $h(t)=\chi(t)1_{t>0}/\log\frac8t$: $h'\in L^1(\mathbb R)$, so
$\int_{B(x,r)}|\nabla F|\le Cr^{d-1}$, and $h\ge c\sum_l\frac1{l+3}\psi(2^lt)$ near $0$, so $R_1h$ is unbounded. Compare: $\int_{B(x,r)}|(-\Delta)^{1/2}F|\le Cr^{d-1}$ *is* sufficient (Cohen–DeVore–Tadmor). The two conditions differ by the action of the Riesz transforms on the $L^1$ Morrey space.

---

## 5. Sobolev spaces over rearrangement-invariant spaces

Let $E$ be a rearrangement-invariant Banach function space on $\mathbb R^d$ (axioms of Bennett–Sharpley, so with the Fatou property), and $\dot W^1E=\{F\in L^1_{loc}/\mathbb R:\nabla F\in E\}$ with the norm $\|\nabla F\|_E$.
This scale contains the Lorentz–Sobolev and the Orlicz–Sobolev spaces.

**Theorem C.** The following are equivalent: (i) $\dot W^1E$ has the weak form; (ii) $\dot W^1E\subset BMO$; (iii) $E\subset L^{d,\infty}$. If they hold and if the Boyd indices satisfy $0<\underline\alpha_E\le\overline\alpha_E<1$ (so that
the Riesz transforms are bounded on $E$), then $\dot W^1E$ has the strong form: $F=\sum R_jY_j$ with $\|Y\|_\infty+\|\nabla Y\|_E\le C\|\nabla F\|_E$.

*Proof.* (i)$\Rightarrow$(ii) is trivial.

(ii)$\Rightarrow$(iii). (Known on cubes: A. Cianchi, L. Pick, Ark. Mat. 36 (1998) 317–340, Theorem 3.1(ii).) By the closed graph theorem $\|F\|_{BMO}\le C\|\nabla F\|_E$. Let $f\in E$, $f^*$ its decreasing rearrangement, and $F(x)=-\int_1^{|x|}f^*(\omega_dt^d)dt$. Since $E\subset L^1_{loc}$, $\int_0^1f^*(\omega_dt^d)t^{d-1}dt<\infty$, so $F\in W^{1,1}_{loc}$ and $|\nabla F(x)|=f^*(\omega_d|x|^d)$ is
equimeasurable with $f$. $F$ is radially decreasing, so for $r>0$ the difference of its means over $B(0,\frac r2)$ and over $B(0,2r)\setminus B(0,r)$ is at least $\int_{r/2}^rf^*(\omega_dt^d)dt\ge\frac r2f^*(\omega_dr^d)$. It is at most $C\|F\|_{BMO}\le C\|f\|_E$. So $\sup_rrf^*(\omega_dr^d)\le C\|f\|_E$.

(iii)$\Rightarrow$(i) (known). For $u\in C_c^\infty$: $|\int F(-\Delta)^{1/2}u|=|\sum_j\int\partial_jF\,R_ju|\le C\|\nabla F\|_{L^{d,\infty}}\sum_j\|R_ju\|_{L^{d',1}}\le C\|\nabla F\|_{L^{d,\infty}}\|u\|_{L^{d',1}}\le C\|\nabla F\|_{L^{d,\infty}}\|\nabla u\|_1$, $d'=\frac d{d-1}$; the last inequality is the coarea formula and
the isoperimetric inequality.

The strong form is proved in Section 6 (case (D3)). $\square$

*Consequences.* 1. *Lorentz–Sobolev:* $\dot W^1L^{p,q}\subset BMO$ only for $p=d$, and all $\dot W^1L^{d,q}$, $1\le q\le\infty$, have the weak and the strong form. $\dot W^1L^{d,\infty}$ (which contains $\log|x|$) is the largest space of this kind.
2. *Orlicz–Sobolev:* $L^A(\mathbb T^d)\subset L^{d,\infty}$ if and only if $A(t)\ge ct^d$ for large $t$ (test with $t1_S$, $|S|=1/A(t)$), that is, if and only if $L^A\subset L^d$. So the only Orlicz–Sobolev space $W^1L^A(\mathbb T^d)$ between $W^{1,d}$ and $BMO$ is $W^{1,d}$. (Also in Cianchi–Pick, Theorem 6.4(i).)
3. In this scale the weak form is nothing else than the embedding into $BMO$. This is false in the scales of Section 4.

---

## 6. The strong form

**Theorem D.** Let $X$ be one of the following spaces.

* (D1) $X=B^s_{p,q}$, $1<p<\infty$, $1\le q\le\infty$, $\frac1p<s\le\frac dp$.
* (D2) $X=F^s_{p,q}$, $1<p<\infty$, $1\le q\le\infty$, $\frac1p<s\le\frac dp$.
* (D3) $X=\dot W^1E$, $E$ as in Theorem C, $E\subset L^{d,\infty}$, $0<\underline\alpha_E\le\overline\alpha_E<1$.

Then the Riesz transforms are bounded on $X$, and every $F\in X$ is $F=\sum_jR_jY_j$ with $\|Y\|_\infty+\|Y\|_X\le C\|F\|_X$. The same holds on $\mathbb T^d$.

*With Theorem B:* for $1<p<\infty$, $1\le q\le\infty$, $0\le s\le\frac dp$, the spaces $F^s_{p,q}$, and the spaces $B^s_{p,q}$ except the case $(s,q)=(\frac1p,1)$, have the strong form if and only if they have the weak form, if and only if $s>\frac1p$. (In the exceptional case the weak form holds and the strong form fails: Theorem F.) In particular: $Q_\alpha$ has the strong form if and only if $\alpha>\frac12$; the Morrey–Sobolev spaces ($F^1_{p,2}$, $1<p\le d$) have the
strong form (see 6.6 for the norm); all $\dot B^{d/p}_{p,q}$ with $1<p<\infty$, $1\le q\le\infty$, have the strong form, also for $q=\infty$. (Known for $1<q\le\infty$: Curcă, see Section 10; for $q=1$ it is trivial, because $\dot B^{d/p}_{p,1}\subset L^\infty$.)

The proof is a version of the construction of Bourgain and Brezis: products $\prod(1-\omega_k)$ with majorants $\omega_k$ of $|\Delta_kf|$ that vary slowly in one direction. Here only one "good" direction is needed, and the majorants are smooth $L^\rho$ means.

### 6.1. The sequence norms

For a sequence $v=(v_k)_{k\in\mathbb Z}$ of functions let $N_X(v)$ be the norm of $X$ with $\Delta_kF$ replaced by $v_k$; in case (D3) let $s=1$ and $N_X(v)=\|(\sum_k2^{2k}|v_k|^2)^{1/2}\|_E$. So $\|F\|_X=N_X((\Delta_kF)_k)$ (in case (D3): equivalent norms; see 6.5). $N_X$ is a norm, monotone in $|v_k|$, with the Fatou property. In all cases $\sup_k\|\Delta_kF\|_\infty\le C\|F\|_X$ (for (D3): $\|\Delta_kF\|_\infty\le C2^k\|\Delta_kF\|_{L^{d,\infty}}\le C\|\nabla F\|_{L^{d,\infty}}$). Let
$$\varphi^*_j(x)=2^{jd}(1+2^j|x|)^{-b},\ b>2d+1,\qquad K_k(x)=2^{kd}w(2^{k-\sigma}x_1,2^kx_2,\dots,2^kx_d),\ \ w(x)=(1+|x|^2)^{-M/2},$$
where $\sigma\ge1$ is an integer parameter and $M$ is large, depending on $d,p,q$ (or $E$). $\int K_k=c2^\sigma$. In case (D1) let $\rho=p$. In case (D2) with $q\ge p$ let $1<\rho<p$ with $\frac1\rho<\min(1,s)$; the case (D2) with $q<p$ needs one more idea and is treated in 6.4. In case (D3) let $1<\rho<\min(2,1/\overline\alpha_E)$. In all cases
$$\theta:=\min(1,s)-\tfrac1\rho>0 .$$

**Lemma 6.1.** With constants independent of $n$ and $\sigma$ ((N1) and (N2) for all $X$ in Theorem D, (N3) for all $X$ except (D2) with $q<p$):

(N1) $N_X\big((\varphi^*_j*|v_{j+n}|)_j\big)\le C2^{-ns}N_X(v)$ for $n\ge-1$.

(N2) $N_X\big((\sum_{k\le j}2^{-(j-k)(s+a)}|v_k|)_j\big)\le C_a\big(N_X(v)+\sup_k\|v_k\|_\infty\big)$ for $a>0$.

(N3) $N_X\big(((K_k*|v_k|^\rho)^{1/\rho})_k\big)\le C(1+\sigma)2^{\sigma/\rho}N_X(v)$.

*Proof for (D1).* Let $B=B(x_0,r)$, $B_m=B(x_0-rm,(1+\sqrt d)r)$, $m\in\mathbb Z^d$. If $z\in r(m+[0,1)^d)$, then $B-z\subset B_m$.

(N1) If $2^{-j}\le r$, then $\int_{r(m+[0,1)^d)}\varphi_j^*\le C(1+|m|)^{d-b}$, so by Minkowski's inequality $\|\varphi^*_j*|v_{j+n}|\|_{L^p(B)}\le C\sum_m(1+|m|)^{d-b}\|v_{j+n}\|_{L^p(B_m)}$. Multiply by $2^{js}=2^{-ns}2^{(j+n)s}$, take the $\ell^q$ norm over $2^{-j}\le r$, and use that $B_m$ has a radius comparable with $r$.

(N2) $2^{js}\sum_{k\le j}2^{-(j-k)(s+a)}|v_k|=\sum_{k\le j}2^{-(j-k)a}2^{ks}|v_k|$. For the $k$ with $2^{-k}\le r$ use Young's inequality in $\ell^q$. The $k$ with $2^{-k}>r$ contribute at most $\sum_{2^k<1/r}2^{-(j-k)a}2^{ks}\sup\|v_k\|_\infty\le C(2^jr)^{-a}r^{-s}\sup_k\|v_k\|_\infty$; the $L^p(B)$ norm brings $r^{d/p}$, and
$(2^jr)^{-a}$ is in $\ell^q$ over $2^j\ge\frac1r$.

(N3) $\int_BK_k*|v_k|^p=\int K_k(z)\|v_k\|^p_{L^p(B-z)}dz\le\sum_m\kappa_{k,m}\|v_k\|^p_{L^p(B_m)}$, $\kappa_{k,m}=\int_{r(m+[0,1)^d)}K_k$, $\sum_m\kappa_{k,m}=c2^\sigma$. For the at most $2\sigma+1$ values $k$ with $1\le2^kr\le2^{2\sigma}$ this gives
$2^{ks}\|(K_k*|v_k|^p)^{1/p}\|_{L^p(B)}\le C2^{\sigma/p}r^{d/p-s}N_X(v)$; together at most $C(1+\sigma)2^{\sigma/p}r^{d/p-s}N_X(v)$. If $2^kr>2^{2\sigma}$, then $2^{k-\sigma}r\ge(2^kr)^{1/2}$, and for $|m|\ge2\sqrt d$, $\kappa_{k,m}\le C(2^kr)^d(2^{k-\sigma}r|m|)^{-M}\le C(2^kr)^{d-M/2}|m|^{-M}\le C|m|^{-M}$. So
$\kappa_{k,m}\le C2^\sigma(1+|m|)^{-M}$ for all $m$, $\|(K_k*|v_k|^p)^{1/p}\|_{L^p(B)}\le C2^{\sigma/p}\sum_m(1+|m|)^{-M/p}\|v_k\|_{L^p(B_m)}$, and the triangle inequality in $\ell^q$ gives $\le C2^{\sigma/p}r^{d/p-s}N_X(v)$ if $M>dp$.

*Proof for (D2).* Notation as before; $\mathcal M$ is the Hardy–Littlewood maximal operator; the Fefferman–Stein inequality holds in $L^p(\ell^q)$, $1<p<\infty$, $1<q\le\infty$.

(N1) On $B$, $\varphi_j^**(|v_{j+n}|1_{2B})\le C\mathcal M(v_{j+n}1_{2B})$, and the Fefferman–Stein inequality applies if $q>1$. If $q=1$, then for $u_j,g\ge0$, $\int\sum_j(\varphi_j^**u_j)g=\int\sum_ju_j(\varphi_j^**g)\le C\int(\sum_ju_j)\mathcal Mg$, so $\|\sum_j\varphi_j^**u_j\|_{L^p}\le C\|\sum_ju_j\|_{L^p}$ by duality. For the rest, on $B$,
$\varphi^*_j*(|v_{j+n}|1_{(2B)^c})\le C\sum_m2^{jd}(2^jr(1+|m|))^{-b}\int_{B_m}|v_{j+n}|\le C(2^jr)^{d-b}r^{-d/p}\sup_m\|v_{j+n}\|_{L^p(B_m)}\le C(2^jr)^{d-b}2^{-(j+n)s}r^{-s}N_X(v)$. Multiply by $2^{js}$, take the $\ell^q$ norm over $2^jr\ge1$, then the $L^p(B)$ norm.

(N2) As before, with Young's inequality in $\ell^q$ at every point.

(N3) ($q\ge p$) For the at most $2\sigma+1$ values $k$ with $1\le2^kr\le2^{2\sigma}$ use, for each $k$, Minkowski's inequality in $L^{p/\rho}$: $\|(K_k*|v_k|^\rho)^{1/\rho}\|_{L^p(B)}\le(c2^\sigma)^{1/\rho}\sup_m\|v_k\|_{L^p(B_m)}$, and add. Let $2^kr>2^{2\sigma}$. Since $w\le C\sum_{l\ge0}2^{-lM}1_{[-2^l,2^l]^d}$, $K_k*g\le C2^\sigma\mathcal M_1\cdots\mathcal M_dg$ for $g\ge0$, where $\mathcal M_i$ is the one-dimensional
maximal operator in the variable $x_i$. The Fefferman–Stein inequality in one variable and Fubini's theorem show that $\mathcal M_1\cdots\mathcal M_d$ is bounded in $L^{p/\rho}(\ell^{q/\rho})$, because $1<\frac p\rho<\infty$, $1<\frac q\rho\le\infty$. So the part with $|v_k|^\rho1_{2B}$ gives $\le C2^{\sigma/\rho}r^{d/p-s}N_X(v)$. For the part with $|v_k|^\rho1_{(2B)^c}$, on $B$:
$$K_k*(|v_k|^\rho1_{(2B)^c})\le C\sum_m2^{kd}(2^{k-\sigma}r(1+|m|))^{-M}\int_{B_m}|v_k|^\rho\le C(2^kr)^{d-\frac M2}\big(r^{-d/p}\sup_m\|v_k\|_{L^p(B_m)}\big)^\rho\le C(2^kr)^{d-\frac M2}\big(2^{-ks}r^{-s}N_X(v)\big)^\rho .$$
Take the power $\frac1\rho$, multiply by $2^{ks}$, sum over $2^kr\ge1$ ($M>2d$), and take the $L^p(B)$ norm.

*Proof for (D3).* (N2) is Young's inequality in $\ell^2$ at every point. For (N1) and (N3) we use Boyd's interpolation theorem: a sublinear operator that is bounded on $L^a(\mathbb R^d)$ for all $a\in(a_0,\infty)$ is bounded on $E$ if $0<\underline\alpha_E\le\overline\alpha_E<\frac1{a_0}$. Given $v$, put $|v|_2=(\sum2^{2k}|v_k|^2)^{1/2}$ and
$$S_vg=\Big(\sum_k2^{2k}\big(2^{-\sigma}K_k*|g\,v_k/|v|_2|^\rho\big)^{2/\rho}\Big)^{1/2}.$$
$S_v$ is sublinear, because $\rho\ge1$; by the estimate in (D2) for $L^{a/\rho}(\ell^{2/\rho})$ it is bounded on $L^a$ for $\rho<a<\infty$, uniformly in $v$ and $\sigma$; so it is bounded on $E$, uniformly in $v$, $\sigma$. Take $g=|v|_2$. This is (N3), without the factor $1+\sigma$. (N1) is proved in the same way with $\mathcal M$. $\square$

### 6.2. The construction

**Lemma 6.2.** Let $X$, $\rho$, $\theta$ be as above (in case (D2) with $q<p$: $\rho=p$, $\theta=\min(1,s)-\frac1p$). There is $C$ and for every $\sigma\ge1$ there are $c_\sigma>0$, $C_\sigma$ such that for all $f\in X$ with $\|f\|_X\le c_\sigma$ and all $i\in\{1,\dots,d\}$ there is a function $\tilde f$ with
$$\|\tilde f\|_\infty\le1,\qquad\|\tilde f\|_X\le C_\sigma\|f\|_X,\qquad\|R_i(f-\tilde f)\|_X\le C(1+\sigma)^2\,2^{-\sigma\theta}\,\|f\|_X .$$

*Proof (all cases except (D2) with $q<p$).* Let $i=1$. Fix $J$. Put $f_k=\Delta_kf$ for $|k|\le J$, $f_k=0$ for $|k|>J$, $f^{(J)}=\sum_kf_k$, and
$$\omega_k=A\,(K_k*|f_k|^\rho)^{1/\rho}$$
($\omega_k=0$ if $f_k=0$). All constants $C$ are independent of $J$ and $\sigma$. We claim that with a suitable $A=A(d,\rho,M)$:

* ($\omega$1) $|f_k|\le\omega_k$ and $|\partial^\alpha f_k|\le C_\alpha2^{k|\alpha|}\omega_k$;
* ($\omega$2) $|\partial^\alpha\omega_k|\le C_\alpha2^{k|\alpha|}2^{-\sigma\alpha_1}\omega_k$;
* ($\omega$3) $\omega_k(y)\le C(1+2^k|x-y|)^{M/\rho}\omega_k(x)$;
* ($\omega$4) $\sup_k\|\omega_k\|_\infty\le C2^{\sigma/\rho}\|f\|_X$ and $N_X(\omega)\le C(1+\sigma)2^{\sigma/\rho}\|f\|_X$.

($\omega$1): $f_k=\tilde\varphi_k*f_k$ with a Schwartz function $\tilde\varphi$, so $|\partial^\alpha f_k(x)|\le C_\alpha2^{k|\alpha|}\int2^{kd}(1+2^k|x-y|)^{-2M}|f_k(y)|dy\le C_\alpha2^{k|\alpha|}\big(\int2^{kd}(1+2^k|x-y|)^{-M}|f_k(y)|^\rho dy\big)^{1/\rho}$ by Hölder's inequality ($M>d$), and $2^{kd}(1+2^k|z|)^{-M}\le CK_k(z)$.
($\omega$2): $|\partial^\alpha w|\le C_\alpha w$, so $|\partial^\alpha K_k|\le C_\alpha2^{k|\alpha|}2^{-\sigma\alpha_1}K_k$, and $W=K_k*|f_k|^\rho$ is positive with $|\partial^\alpha W|\le C_\alpha2^{k|\alpha|}2^{-\sigma\alpha_1}W$; the chain rule for $W^{1/\rho}$ gives ($\omega$2). ($\omega$3): $w(x+z)\le C(1+|z|)^Mw(x)$. ($\omega$4): $\int K_k=c2^\sigma$,
$\|f_k\|_\infty\le C\|f\|_X$, and (N3).

Choose $c_\sigma$ so small that $\eta:=\sup_k\|\omega_k\|_\infty\le2^{-\sigma}$ if $\|f\|_X\le c_\sigma$. Define $G_{-J}=0$ and
$$G_{k+1}=f_k+(1-\omega_k)G_k\quad(-J\le k\le J),\qquad\tilde f^{(J)}=G_{J+1}=\sum_{|j|\le J}f_j\prod_{j<k\le J}(1-\omega_k).$$
Then $|G_{k+1}|\le\omega_k+(1-\omega_k)|G_k|$, so $|G_k|\le1$ for all $k$, and $\|\tilde f^{(J)}\|_\infty\le1$. Adding the equations $G_{k+1}-G_k=f_k-\omega_kG_k$ we get
$$(11)\qquad e:=f^{(J)}-\tilde f^{(J)}=\sum_{|k|\le J}\omega_kG_k .$$
Moreover $|\partial^\alpha G_k|\le C_\alpha2^{k|\alpha|}\eta$ for $|\alpha|\ge1$: differentiate the recursion; by ($\omega$1), ($\omega$2) and induction on $|\alpha|$, $|\partial^\alpha G_{k+1}|\le|\partial^\alpha G_k|+C_\alpha2^{k|\alpha|}\eta$, and $\sum_{l<k}2^{l|\alpha|}\le C2^{k|\alpha|}$.

*The error.* Let $g_k=\partial_1(\omega_kG_k)$. Every term in $\partial^\alpha g_k$ either has a derivative $\partial_1$ on $\omega_k$, which gives a factor $2^{-\sigma}$ by ($\omega$2), or at least one derivative on $G_k$, which gives $\eta\le2^{-\sigma}$. So
$$(12)\qquad|\partial^\alpha g_k|\le C_\alpha\,2^{-\sigma}\,2^{k(1+|\alpha|)}\,\omega_k .$$
Now $\Delta_jR_1=2^{-j}\Phi_j*\partial_1$, $\hat\Phi=\hat\varphi/|\xi|$, $\Phi_j=2^{jd}\Phi(2^j\cdot)$; $\Phi\in\mathcal S$ and all moments of $\Phi$ vanish. Let $L=d+1>s$.

If $k\le j$: by Taylor's formula of order $L$ at $x$, (12) and ($\omega$3),
$$2^{-j}|\Phi_j*g_k(x)|\le C2^{-j}\int|\Phi_j(x-y)||x-y|^L\,2^{-\sigma}2^{k(1+L)}(1+2^k|x-y|)^{M/\rho}\,dy\;\omega_k(x)\le C2^{-\sigma}2^{-(j-k)(L+1)}\omega_k(x).$$
If $k=j+n$, $n\ge1$: directly from (12), $2^{-j}|\Phi_j*g_k|\le C2^{n-\sigma}\varphi_j^**\omega_k$; and after moving $\partial_1$ to $\Phi_j$, $2^{-j}|\Phi_j*g_k|\le C\varphi_j^**\omega_k$. Hence
$$|\Delta_jR_1e|\le C2^{-\sigma}\sum_{k\le j}2^{-(j-k)(L+1)}\omega_k+C\sum_{n\ge1}\min(1,2^{n-\sigma})\,\varphi^*_j*\omega_{j+n} .$$
By (N2) (with $a=L+1-s$), (N1) and ($\omega$4)
$$\|R_1e\|_X\le C\Big[2^{-\sigma}+\sum_{n\ge1}2^{-ns}\min(1,2^{n-\sigma})\Big](1+\sigma)2^{\sigma/\rho}\|f\|_X\le C(1+\sigma)^2\,2^{-\sigma\min(1,s)}2^{\sigma/\rho}\|f\|_X .$$

*$\tilde f^{(J)}\in X$.* For $h_k=\omega_kG_k$ we have $|\partial^\alpha h_k|\le C2^{k|\alpha|}\omega_k$, so in the same way $|\Delta_je|\le C\sum_{k\le j}2^{-(j-k)L}\omega_k+C\sum_{n\ge1}\varphi_j^**\omega_{j+n}$, and since $L>s>0$, $\|e\|_X\le C(1+\sigma)2^{\sigma/\rho}\|f\|_X$. Also $\|f^{(J)}\|_X\le C\|f\|_X$ by (N1), because $\Delta_jf^{(J)}=\sum_{|n|\le1}\Delta_jf_{j+n}$.

*$J\to\infty$.* Let $\tilde f$ be a weak-* limit in $L^\infty$ of a subsequence of $\tilde f^{(J)}$. For fixed $j$, $\Delta_j\tilde f^{(J)}\to\Delta_j\tilde f$ and $\Delta_jR_1\tilde f^{(J)}\to\Delta_jR_1\tilde f$ at every point, because the kernels are in $L^1$, and $\Delta_jR_1f^{(J)}=\Delta_jR_1f$ for $J\ge|j|+1$. The Fatou property of $N_X$ gives the three inequalities for $\tilde f$. $\square$

### 6.3. End of the proof of Theorem D

$R_i$ is bounded on $X$, because $|\Delta_jR_if|\le C\varphi_j^**|\Delta_jf|$ and (N1). Let $C_1$ be a bound for the norms of all $R_i$ on $X$, and choose $\sigma$ with $dC_1C(1+\sigma)^22^{-\sigma\theta}\le\frac12$. Let $F\in X$, $\|F\|_X\le c_\sigma/C_1$. Apply Lemma 6.2 to $f^i=-R_iF$ and the direction $i$; call the result $\tilde f^i$. Since
$F=\sum_iR_i(-R_iF)$,
$$\Big\|F-\sum_iR_i\tilde f^i\Big\|_X\le\sum_i\|R_i(f^i-\tilde f^i)\|_X\le\tfrac12\|F\|_X .$$
By homogeneity: for every $F\in X$ there is $Y^{(1)}$ with $\|Y^{(1)}\|_\infty+\|Y^{(1)}\|_X\le C\|F\|_X$ and $\|F-\sum_iR_iY^{(1)}_i\|_X\le\frac12\|F\|_X$. Iterate with the remainder and add. The series $Y=\sum_nY^{(n)}$ converges in $L^\infty$, $\|Y\|_X\le C\|F\|_X$ by the Fatou property, and $F=\sum_iR_iY_i$ in $BMO/\mathbb R$, because $X\subset BMO$ continuously
(4.6(i), and Theorem C for (D3)). On $\mathbb T^d$ the same proof works with periodic functions ($K_k*$ and $\varphi_j^**$ are convolutions over $\mathbb R^d$, balls have radius $\le2\pi$). $\square$

### 6.4. The case $q<p$ in (D2): activity cut-offs

*Proof of Lemma 6.2 for $X=F^s_{p,q}$, $1\le q<p<\infty$, $\frac1p<s\le\frac dp$.* For $q<p$ the means $\omega_k$ are not under control in $L^p(\ell^q)$ with the loss $2^{\sigma/p}$; they are under control in $L^p(\ell^p)$. The idea: the products need the factors $1-\omega_k$ only at those $k$ where $\omega_k$ is not
small compared with the earlier ones, and for these $k$ the $\ell^q$ norm is controlled by the supremum. This idea is from Bousquet–Russ–Wang–Yung (the functions $U_j=(1-\zeta_j)\omega_j$ in (3.3)–(3.5), and Lemma 4.9 there). They split $f=g+h$ and use a second product for the scales where $\omega_k$ is small; here one product is enough.

Let $i=1$, $\rho=p$, and let $f_k$, $f^{(J)}$, $\omega_k=A(K_k*|f_k|^p)^{1/p}$ be as in 6.2. ($\omega$1)–($\omega$3) hold with the same proof. $|\cdot|_{\ell^p}\le|\cdot|_{\ell^q}$ and (N3) for the space $B^s_{p,p}=F^s_{p,p}$ (case (D1)) give
$$(\omega4')\qquad\sup_k\|\omega_k\|_\infty\le C2^{\sigma/p}\|f\|_X,\qquad N_{B^s_{p,p}}(\omega)\le C(1+\sigma)2^{\sigma/p}\|f\|_X .$$
Let $\delta=\frac s2$, $\varepsilon_1=\frac15(1-2^{-\delta})$ and
$$S_k=\sum_{l<k}2^{-(k-l)\delta}\omega_l,\qquad\text{so that}\quad S_{k+1}=2^{-\delta}(S_k+\omega_k).$$
Every $\omega_l$ is either identically $0$ or positive everywhere. Let $\zeta\in C^\infty(\mathbb R)$, $0\le\zeta\le1$, $\zeta=0$ on $(-\infty,\frac12]$, $\zeta=1$ on $[1,\infty)$, and
$$\bar\omega_k=2\,\zeta\Big(\frac{\omega_k}{\varepsilon_1S_k}\Big)\,\omega_k\quad(\bar\omega_k=2\omega_k\text{ if }S_k\equiv0),\qquad A_k=\{\omega_k\ge\tfrac12\varepsilon_1S_k\}.$$
By ($\omega$2), $|\partial^\alpha S_k|\le C_\alpha2^{k|\alpha|}2^{-\sigma\alpha_1}S_k$. So $t_k=\omega_k/(\varepsilon_1S_k)$ satisfies $|\partial^\alpha t_k|\le C_\alpha2^{k|\alpha|}2^{-\sigma\alpha_1}t_k$, and since $t^m\zeta^{(m)}(t)$ is bounded,
$$(\omega2')\qquad|\partial^\alpha\bar\omega_k|\le C_\alpha2^{k|\alpha|}2^{-\sigma\alpha_1}\,\omega_k1_{A_k}.$$

*The recursion.* Let $\eta=\sup_k\|\omega_k\|_\infty$, let $\|f\|_X\le c_\sigma$ with $c_\sigma$ so small that $\eta\le c2^{-\sigma}$, with a small $c=c(s)$. Put $G_{-J}=0$, $G_{k+1}=f_k+(1-\bar\omega_k)G_k$ for $-J\le k\le J$, $\tilde f^{(J)}=G_{J+1}$. *Claim: $\Phi_k:=|G_k|+\frac14S_k\le1$ at every point.*
$\Phi_{-J}=0$. Let $\Phi_k\le1$ at a point $x$. We have $|G_{k+1}|\le\omega_k+(1-\bar\omega_k)|G_k|$.
If $\omega_k<\varepsilon_1S_k$ at $x$, then
$$\Phi_{k+1}\le|G_k|+\omega_k+\tfrac142^{-\delta}(S_k+\omega_k)\le|G_k|+\big(\tfrac54\varepsilon_1+\tfrac142^{-\delta}\big)S_k=|G_k|+\tfrac14S_k=\Phi_k\le1 .$$
If $\omega_k\ge\varepsilon_1S_k$ at $x$, then $\bar\omega_k=2\omega_k$ and $\Phi_{k+1}\le|G_k|+\omega_k(1-2|G_k|)+\frac14(S_k+\omega_k)=\Phi_k+\omega_k(\frac54-2|G_k|)$. This is $\le\Phi_k\le1$ if $|G_k|\ge\frac58$. If $|G_k|<\frac58$, then $\Phi_{k+1}\le\frac58+\frac14S_k+\frac54\omega_k\le\frac58+C_s\eta\le1$. This proves the claim.

So $\|\tilde f^{(J)}\|_\infty\le1$, and $e:=f^{(J)}-\tilde f^{(J)}=\sum_{|k|\le J}\bar\omega_kG_k$. As in 6.2, $|\partial^\alpha G_k|\le C_\alpha2^{k|\alpha|}\eta$ for $|\alpha|\ge1$, and for $g_k=\partial_1(\bar\omega_kG_k)$, $h_k=\bar\omega_kG_k$,
$$(12')\qquad|\partial^\alpha g_k|\le C_\alpha2^{-\sigma}2^{k(1+|\alpha|)}\omega_k1_{A_k},\qquad|\partial^\alpha h_k|\le C_\alpha2^{k|\alpha|}\omega_k1_{A_k}.$$

*Pointwise estimate of $\Delta_jR_1e$.* For $0<\lambda\le1$ let $\omega_k^{[\lambda]}=\omega_k1_{\{\omega_k\ge\lambda S_k\}}$. If $z\in A_k$ and $|z-x|\le u$, then ($\omega$3) for $\omega_k$ and for all $\omega_l$, $l<k$, gives
$$\omega_k(x)\ge c(1+2^ku)^{-M/p}\omega_k(z)\ge c'(1+2^ku)^{-M/p}S_k(z)\ge c''(1+2^ku)^{-2M/p}S_k(x).$$
Let $k\le j$. In the Taylor estimate of 6.2 split the integral over $y$ into $2^j|x-y|\le1$ ($h=0$) and $2^{h-1}<2^j|x-y|\le2^h$ ($h\ge1$), and use the rapid decay of $\Phi$: for every $N$
$$2^{-j}|\Phi_j*g_k(x)|\le C_N2^{-\sigma}2^{-(j-k)(L+1)}\sum_{h\ge0}2^{-hN}\,\omega_k^{[\lambda_h]}(x),\qquad\lambda_h=c\,2^{-2hM/p}.$$
For $k=j+n$, $n\ge1$, as in 6.2, $2^{-j}|\Phi_j*g_k|\le C\min(1,2^{n-\sigma})\,\varphi_j^**(\omega_k1_{A_k})$. So
$$|\Delta_jR_1e|\le C2^{-\sigma}\sum_{h\ge0}2^{-h}\sum_{k\le j}2^{-(j-k)(L+1)}\omega_k^{[\lambda_h]}+C\sum_{n\ge1}\min(1,2^{n-\sigma})\,\varphi_j^**\omega_{j+n}^{[\varepsilon_1/2]} .$$

*The activity estimate:*
$$(12'')\qquad N_X(\omega^{[\lambda]})\le C\big(1+\log\tfrac1\lambda\big)N_{B^s_{p,p}}(\omega)\qquad(0<\lambda\le1).$$
Fix $x$ and $r$, and put $v_k=2^{ks}\omega_k(x)$, $V=\sup_{2^{-k}\le r}v_k$. Let $k_*$ be the largest $k$ with $2^{-k}\le r$ and $\omega^{[\lambda]}_k(x)>0$ (only finitely many $\omega_k$ are not $0$). For $l<k_*$, $\omega_l(x)\le2^{(k_*-l)\delta}S_{k_*}(x)\le\lambda^{-1}2^{(k_*-l)\delta}\omega_{k_*}(x)$, that is,
$v_l\le\lambda^{-1}2^{-(k_*-l)(s-\delta)}v_{k_*}$. Hence
$$\Big(\sum_{2^{-k}\le r}\big(2^{ks}\omega_k^{[\lambda]}(x)\big)^q\Big)^{1/q}\le V\Big(\sum_{m\ge0}\min\big(1,\lambda^{-1}2^{-ms/2}\big)^q\Big)^{1/q}\le C\big(1+\log\tfrac1\lambda\big)\Big(\sum_{2^{-k}\le r}v_k^p\Big)^{1/p}.$$
Take the $L^p(B)$ norm over balls $B$ of radius $r$, multiply by $r^{s-d/p}$ and take the supremum. This is $(12'')$.

*End.* By (N2), (N1) (valid for $X=F^s_{p,q}$, $q\ge1$), $(12'')$ and $(\omega4')$,
$$\|R_1e\|_X\le C\Big[2^{-\sigma}\sum_{h\ge0}2^{-h}(1+h)+\sum_{n\ge1}2^{-ns}\min(1,2^{n-\sigma})\Big](1+\sigma)2^{\sigma/p}\|f\|_X\le C(1+\sigma)^22^{-\sigma(\min(1,s)-\frac1p)}\|f\|_X .$$
In the same way, with $h_k$ in place of $g_k$, $\|e\|_X\le C(1+\sigma)2^{\sigma/p}\|f\|_X$. The limit $J\to\infty$ is as in 6.2. $\square$ Section 6.3 applies without change. This completes the proof of Theorem D.

### 6.5. The norm in case (D3)

If $0<\underline\alpha_E\le\overline\alpha_E<1$ and $E\subset L^{d,\infty}$, then $\|\nabla F\|_E\sim\|(\sum_k2^{2k}|\Delta_kF|^2)^{1/2}\|_E$ for $F\in BMO$. "$\ge$": $2^k\Delta_kF=\sum_m\mathcal P^m_k\partial_mF$ with Littlewood–Paley multipliers $\mathcal P_k^m$, and $g\mapsto(\sum_k|\mathcal P_k^mg|^2)^{1/2}$ is sublinear and bounded on $L^a$, $1<a<\infty$, so on $E$ by Boyd's theorem. "$\le$":
$\nabla\Delta_kF=2^k\mathcal Q_k\Delta_kF$, and $g\mapsto\sum_{|k|\le N}\mathcal Q_k(g\,2^k\Delta_kF/|v|_2)$, $|v|_2=(\sum2^{2k}|\Delta_kF|^2)^{1/2}$, is linear and bounded on $L^a$ uniformly in $N$; with $g=|v|_2$ this bounds $\|\nabla\sum_{|k|\le N}\Delta_kF\|_E$; let $N\to\infty$ (weak-* convergence in $L^{d,\infty}$, and $E=E''$).

### 6.6. The norm of the Morrey–Sobolev spaces

*For $1<p\le d$ and $F\in BMO$, $\|F\|_{F^1_{p,2}}$ is equivalent to $\sup_Br^{1-d/p}\|\nabla F\|_{L^p(B)}$.* Let $B=B(x_0,r)$. "$\le$": $2^k\Delta_kF=\sum_m\mathcal P^m_k\partial_mF$. For $\partial_mF1_{2B}$ use the $L^p$ Littlewood–Paley inequality. For
$\partial_mF1_{(2B)^c}$ the decay of the kernels gives on $B$ the bound $C(2^kr)^{-1}r^{-1}\sup$, as in the proof of (N1) for (D2); sum over $2^kr\ge1$. "$\ge$": let $g\in C_c^\infty(B)$, $\|g\|_{p'}\le1$. Then
$\int\partial_mF\,g=\sum_k\int\Delta_kF\;2^k\mathcal Q_kg$ with Littlewood–Paley multipliers $\mathcal Q_k$. For $2^{-k}\le r$ the integrals over $2B$ give $\le\|(\sum_{2^{-k}\le r}2^{2k}|\Delta_kF|^2)^{1/2}\|_{L^p(2B)}\|(\sum|\mathcal Q_kg|^2)^{1/2}\|_{p'}$, and outside
$2B$ the decay of $\mathcal Q_kg$ gives $\le C(2^kr)^{-1}r^{d/p-1}\|F\|_{F^1_{p,2}}$. For $2^{-k}>r$: $|\int\partial_m\Delta_kF\,g|\le C2^k\|F\|_{F^1_{p,2}}r^{d/p}$; the sum is $\le Cr^{d/p-1}\|F\|_{F^1_{p,2}}$. $\square$

---

## 7. The weak form does not imply the strong form

**7.1. Duality (the method of Bourgain and Brezis for $d=2$).** Let $\mathcal S_0=\{g\in\mathcal S:\hat g\in C_c^\infty(\mathbb R^d\setminus\{0\})\}$. Suppose that $X$ is the dual of a Banach space $X_*$ in which $\mathcal S_0$ is dense (pairing $\int Fg$), and that the $R_j$ are bounded on $X_*$. Let $Z$ be the
completion of $\mathcal S_0$ for $\|g\|_Z=\inf\{\|a\|_{L^1}+\|b\|_{X_*}:g=a+b;\ a,b\in\mathcal S_0\}$. *Then $X$ has the strong form if and only if*
$$(13)\qquad\|g\|_{X_*}\le C\sum_j\|R_jg\|_Z\qquad(g\in\mathcal S_0).$$
Indeed $Z^*=X\cap(L^\infty/\mathbb R)$, the adjoint of $T:X_*\to Z^d$, $Tg=(R_jg)_j$, is $(Y_j)\mapsto-\sum_jR_jY_j$, and $T^*$ is onto if and only if $T$ is bounded below (closed range theorem). This is a reformulation. It is used here only to explain what fails below: $R_jg$ can be a sum of an $L^1$ function and an element of $X_*$ in a way that is not compatible
for different $j$.

**Theorem E.** There is a Banach space $X$ with
$$\dot W^{1,d}\subset X\subset\bigcap_{d\le p\le\infty}\dot B^{d/p}_{p,\infty}\cap BMO ,$$
invariant under all translations and dilations (with equal norms) and under all Riesz transforms, that has the weak form but does not have the strong form.

Both ends of this inclusion have the strong form ($\dot W^{1,d}$: Bourgain–Brezis; $\dot B^{d/p}_{p,\infty}$, $d\le p<\infty$: Theorem D). So the strong form is not inherited by intermediate spaces, and, in contrast to the weak form ($X\subset\mathcal W$), *there is no space $\mathcal V$ such that the strong form is equivalent to $X\subset\mathcal V$*, not even for spaces that are
invariant under translations, dilations and Riesz transforms.

*Construction.* Let $\varphi$ be radial, $\hat\varphi\in C_c^\infty(\{1<|\xi|<2\})$, $\hat\varphi\ge0$, $\hat\varphi\ne0$ (this $\varphi$ is not the one of Section 0). Let $(q_i)_{i\ge0}$ be a sequence in $\mathbb Q^d$ in which every element of $\mathbb Q^d$ occurs infinitely often, with $|q_i|\le i$, and let $\rho_n=q_i$ for $2^i\le n<2^{i+1}$. Put
$$F_0(x)=\sum_{n\ge1}\varphi(2^nx+\rho_n).$$
One bump at every scale $2^{-n}$, near $0$, at the position $-2^{-n}\rho_n$. Let $\mathcal A$ be the algebra of all $m\in C^{d+3}(S^{d-1})$ with $m(-\xi)=\overline{m(\xi)}$, extended to $\mathbb R^d\setminus\{0\}$ as homogeneous functions of degree $0$, with a norm such that $\|mm'\|\le\|m\|\|m'\|$. The symbols $r_j=i\xi_j/|\xi|$ are in $\mathcal A$.
For $m\in\mathcal A$ let $\varphi^m=m(D)\varphi$. Integration by parts gives $|\varphi^m(x)|+|\nabla\varphi^m(x)|\le C\|m\|(1+|x|)^{-d-2}$. We have $m(D)F_0=\sum_n\varphi^m(2^nx+\rho_n)$ and
$$(14)\qquad\|m(D)F_0\|_{\dot B^{d/p}_{p,\infty}}\le C_p\|m\|\ (1\le p\le\infty),\qquad\|m(D)F_0\|_{BMO}\le C\|m\|,\qquad\sup_{|x|\ge\delta}|m(D)F_0(x)|\le C_\delta\|m\| .$$
(First: $\Delta_j$ sees only the terms with $|n-j|\le2$, and $\|\varphi^m(2^n\cdot+\rho_n)\|_p=2^{-nd/p}\|\varphi^m\|_p$. Second: 4.6(i). Third: $|\rho_n|\le\log_2n+1$, so $|2^nx+\rho_n|\ge2^{n-1}\delta$ for $n\ge n_\delta$, and the other terms are finitely many.)
Let $X$ be the set of all
$$(15)\qquad F=G+\sum_\nu c_\nu\,(m_\nu(D)F_0)\circ g_\nu,\qquad G\in\dot W^{1,d},\ g_\nu(x)=\lambda_\nu(x-b_\nu),\ \lambda_\nu>0,\ b_\nu\in\mathbb R^d,\ \sum_\nu|c_\nu|\|m_\nu\|<\infty,$$
in $BMO/\mathbb R$, with the norm $\inf\big(\|\nabla G\|_{L^d}+\sum_\nu|c_\nu|\|m_\nu\|\big)$. $X$ is a quotient of $\dot W^{1,d}\oplus\ell^1$ by a closed subspace, so it is a Banach space, and $X\subset BMO/\mathbb R$ continuously.

*Properties.* Translations and dilations act on (15) by changing $G$ and $g_\nu$. $R_j$ commutes with translations and dilations, so $R_jF=R_jG+\sum_\nu c_\nu((r_jm_\nu)(D)F_0)\circ g_\nu$, and $R_j$ is bounded on $X$. By (14) and 4.6(ii), $X\subset\dot B^{d/p}_{p,\infty}$ for $p\ge d$. By Theorem B(a) $X$ has the weak form.

*The strong form fails.* Fix $\chi\in C_c^\infty(B(0,1))$, $\int\chi=1$, and for $F\in BMO/\mathbb R$ put
$$a_t(F)=\int F(2^{-t}y)\chi(y)\,dy,\qquad D_i(F)=2^{-i}\big[a_{2^{i+1}}(F)-a_{2^i}(F)\big].$$
$|a_{t+1}(F)-a_t(F)|\le C\|F\|_{BMO}$, so $|D_i(F)|\le C\|F\|_{BMO}$ for all $i$. We compute $\lim D_i$ for the pieces of (15).

1. If $F$ is bounded near $0$, then $D_i(F)\to0$. This applies to $F\in L^\infty$, and by (14) to $F=(m(D)F_0)\circ g_\nu$ with $b_\nu\ne0$.
2. If $F\in\dot W^{1,d}$, then $|a_{t+1}(F)-a_t(F)|\le C\|\nabla F\|_{L^d(B(0,2^{-t}))}\to0$, so $D_i(F)\to0$.
3. Let $F(x)=(m(D)F_0)(\lambda x)$ and $\tau=t-\log_2\lambda\ge1$. Then $a_t(F)=\sum_{n\ge1}\int\varphi^m(2^{n-\tau}y+\rho_n)\chi(y)dy$. For $n\le\tau$ the integral is $\varphi^m(\rho_n)+O(\|m\|2^{n-\tau})$; for $n>\tau$ it is $O(\|m\|2^{-(n-\tau)d})$. So $a_t(F)=\sum_{1\le n\le\tau}\varphi^m(\rho_n)+O(\|m\|)$. Since $\rho_n=q_i$ for
$2^i\le n<2^{i+1}$, we get $D_i(F)=\varphi^m(q_i)+O\big(2^{-i}(1+|\log_2\lambda|)\|m\|\big)$.

Let $q\in\mathbb Q^d$. By 1–3 and dominated convergence in $\nu$ (the terms are $\le C|c_\nu|\|m_\nu\|$), for every $F\in X$ the limit of $D_i(F)$ along the infinitely many $i$ with $q_i=q$ exists and is
$$\sum_{\nu:\,b_\nu=0}c_\nu\varphi^{m_\nu}(q)=\varphi^{M}(q),\qquad M=\sum_{\nu:\,b_\nu=0}c_\nu m_\nu\in\mathcal A .$$
The left side depends only on $F$. $\varphi^M$ is continuous, so it is determined by its values on $\mathbb Q^d$; its Fourier transform is $M\hat\varphi$, and $\hat\varphi$ is radial and $\ne0$; so $M$ is determined. Hence $M=M(F)$ is well defined, linear in $F\in X$, and
$$M(R_jF)=r_jM(F),\qquad M(F)=0\ \text{ if }F\in X\cap L^\infty,\qquad M(F_0)=1 .$$
If $F_0=\sum_jR_jY_j$ with $Y_j\in X\cap L^\infty$, then $1=M(F_0)=\sum_jr_jM(Y_j)=0$, a contradiction. $\square$

*Remarks.* (i) By the weak form $F_0=\sum R_jY_j$ with bounded $Y_j$, and by Theorem D one can take $Y_j\in L^\infty\cap\dot B^{d/p}_{p,\infty}$. But never $Y_j\in X$. (ii) *Torus:* replace $F_0$ by $\sum_{k\in\mathbb Z^d}F_0(x+2\pi k)$ (the sum converges for every bump, $n\ge1$) and use in (15) only translations and $G\in W^{1,d}(\mathbb T^d)$. The
proof is the same, and $X$ is invariant under translations and Riesz transforms. (iii) The positions $\rho_n$ are essential: with $\rho_n=0$ only the number $\varphi^M(0)$, the mean of $M$ over the sphere, would be determined. (iv) The space $X$ is not invariant under rotations; it is generated by one function. Also $X\subset\dot W^1L^{d,\infty}$.

*Comparison.* C. Zhang (arXiv:2610.35882, Theorem 1.1; preprint) shows for $\mathbb T^N$, $N\ge2$, that $\|\phi\|_{H^{1/2}+W^{1,1}}\le C\|\nabla\phi\|_{H^{-1/2}+L^1}$ is false (a question of Bourgain and Brezis, (1.16) of their paper). By duality this says: there is
$F\in H^{1/2}\cap\mathcal W$ that is not $\sum_jR_jY_j$ with $Y_j\in H^{1/2}\cap L^\infty$. So $X=H^{1/2}\cap\mathcal W$ is a space between $W^{1,d}$ and $BMO$ with the weak form and without the decomposition with $Y_j\in L^\infty\cap X$. But this $X$ is not invariant under the
Riesz transforms: if $h\in H^{1/2}(\mathbb T)$ is unbounded with bounded conjugate function $\tilde h$, then $h(x_1)\in X$ and $\tilde h(x_1)\notin\mathcal W$. So it is outside the question of Bourgain and Brezis on the strong form. The space of Theorem E is Riesz-invariant.

---

## 8. The endpoint $s=\frac1p$: the weak form without the strong form

**Theorem F.** Let $d\ge2$ and let $X$ be one of the spaces $B^{1/p}_{p,q}$, $1\le p<\infty$, $0<q\le1$, or $F^1_{1,q}$, $0<q\le\infty$. The Riesz transforms are bounded on $X$, $X$ has the weak form (Theorem B), and $X$ does **not** have the strong form: there is $F\in X$ that is not of the form
$\sum_jR_jY_j$ with $Y_j\in L^\infty\cap X$. The same holds on $\mathbb T^d$.

**Corollary (the answer in the two scales).** Let $1\le p<\infty$, $1\le q\le\infty$, $0\le s\le\frac dp$, let $X=B^s_{p,q}$ or $X=F^s_{p,q}$, and suppose $\dot W^{1,d}\subset X$. Then

* $X$ has the strong form if and only if $s>\frac1p$;
* $X$ has the weak form if and only if $s>\frac1p$, or $X=B^{1/p}_{p,1}$ with $1<p<\infty$, or $X=F^1_{1,q}$.

So for $1<p<\infty$ there is exactly one space on the critical line $s=\frac1p$ with the weak form, $B^{1/p}_{p,1}$, and it does not have the strong form. Examples: $B^{1/2}_{2,1}(\mathbb R^2)$, which contains $\dot W^{1,2}(\mathbb R^2)$ and is contained in $Q_{1/2}(\mathbb R^2)$; and $F^1_{1,2}(\mathbb R^d)$ (the limit $p=1$ of the Morrey–Sobolev spaces $F^1_{p,2}$),
which contains $\dot W^{1,d}$ and all Morrey–Sobolev spaces with $p>1$. *Proof of the Corollary:* Theorems B, D, F; for $p=1$ the condition $\dot W^{1,d}\subset X$ gives $s\le1$ (take $\sim2^{jd}$ separated bumps of height $2^{-j}$ and width $2^{-j}$ in a ball and let $j\to\infty$), and $B^1_{1,1}\not\supset\dot W^{1,d}$ (take $\sum_ja_j2^{-j}\cos(2^jx_1)\chi(x)$ with $(a_j)\in\ell^2\setminus\ell^1$). $\square$

*Idea.* The weak form uses that the functions of $X$ have absolutely summable traces on hyperplanes ($\sum_j|\Delta_jF|$ is integrable on pieces of $H=\{x_d=0\}$ in the sense of Carleson). Let $w\ge0$ be a density on $H$ and $\nabla u=w\,dH^{d-1}\,e_d+b$. If $w$ varies slowly at every scale, then $b$ is small at every scale,
but $w$ can still concentrate on small sets when the scale decreases (a random walk with small steps). Then $b$ is negligible when it is tested with functions of $X$, and $w\,dH^{d-1}$, which has mass one, is not bounded on $X$. The strong form would bound it. (Behind this is the fact that for the martingale of a bounded function the square function is controlled, but not the variation.) A measure on a hyperplane with a multiscale density is also the test object of C. Zhang, arXiv:2610.35882, Section 2; there the density is a lacunary sum, the space is $H^{1/2}$, and variation is also compared with a square function. New here are the positive density with small relative steps, the trace property (T), and Riesz-invariant spaces.

### 8.1. Properties of the spaces

$C$ denotes constants that depend only on $d,p,q$ and on fixed auxiliary functions. Let $b_0$ be large, depending on $d,p$. For $G\in BMO$ and $x'\in\mathbb R^{d-1}$ let
$$G_j^\natural(x')=\int_{\mathbb R^d}2^{jd}(1+2^j|x'-y'|)^{-b_0}(1+2^j|y_d|)^{-b_0}|\Delta_jG(y)|\,dy .$$

(T) *For $G\in X$ and all cubes $R'\subset\mathbb R^{d-1}$: $\ \sum_{2^{-j}\le\ell(R')}\int_{R'}G_j^\natural\,dx'\le C\|G\|_X|R'|$. Moreover $G_j^\natural\le C\sup_j\|\Delta_jG\|_\infty\le C\|G\|_X$.*

*Proof for $B^{1/p}_{p,q}\subset B^{1/p}_{p,1}$.* Let $r=\ell(R')\ge2^{-j}$ and $B_m=R'\times[-\frac r2,\frac r2)+rm$, $m\in\mathbb Z^d$. By Jensen's inequality, and since $\int_{R'}(1+2^j|x'-y'|)^{-b_0}dx'\le C2^{-j(d-1)}(1+2^j\operatorname{dist}(y',R'))^{d-b_0}$,
$$\frac1{|R'|}\int_{R'}G_j^\natural\le C\Big(\frac1{|R'|}\int_{R'}(G_j^\natural)^p\Big)^{1/p}\le Cr^{-\frac{d-1}p}\,2^{j/p}\sum_m(1+|m|)^{-(b_0-d)/p}\|\Delta_jG\|_{L^p(B_m)} .$$
For each $m$, $\sum_{2^{-j}\le r}2^{j/p}\|\Delta_jG\|_{L^p(B_m)}\le Cr^{(d-1)/p}\|G\|_{B^{1/p}_{p,1}}$. Sum over $m$ ($b_0>d+dp$).

*Proof for $F^1_{1,q}\subset F^1_{1,\infty}$.* Let $\|G\|_{F^1_{1,\infty}}\le1$, $f_j=\Delta_jG$, and let $f_j^*(x)=\sup_z|f_j(x-z)|(1+2^j|z|)^{-2b}$, $b=2d+1$, be the maximal function of 4.4. If $2^{-j}\le t\le2^{1-j}$, then $|f_j(y)|\le Cf^*_j(x',t)(1+2^j|x'-y'|)^{2b}(1+2^j|y_d|)^{2b}$ for all $y$, so $G_j^\natural(x')\le Cf_j^*(x',t)$ if $b_0>2b+d$.
Average over these $t$. The layers $2^{-j}\le t\le2^{1-j}$ are disjoint for different $j$, so
$$\sum_{2^{-j}\le\ell(R')}\int_{R'}G_j^\natural\,dx'\le C\int_R\ \sup_{2^{-j}\le\ell(R')}2^jf_j^*\,dx,\qquad R\supset R'\times[0,2\ell(R')]\text{ a cube of side }2\ell(R').$$
By (10) the right side is $\le C\ell(R)^{d-1}$, exactly as in the proof of Lemma 4.3 (with $i=0$). $\square$

(R) *The Riesz transforms are bounded on $X$; $X$ is complete.* $|\Delta_jR_iF|\le C\varphi_j^**|\Delta_jF|$. For $B^{1/p}_{p,q}$ use the proof of (N1), case (D1), with $n=0$ and with the inequality $(\sum_ma_m)^q\le\sum_ma_m^q$ in place of the triangle inequality in $\ell^q$ ($b$ large). For $F^1_{1,q}$ let $0<\rho<\min(1,q)$. As for (10),
$\varphi_j^**|f_j|(x)\le C\big(\int2^{jd}(1+2^j|x-y|)^{-b}|f_j(y)|^\rho dy\big)^{1/\rho}$ for $f_j=\Delta_jF$. The part of the integral over $2B$ is $\le C\mathcal M(|f_j|^\rho1_{2B})$, and the Fefferman–Stein inequality in $L^{1/\rho}(\ell^{q/\rho})$ applies; the part outside $2B$ is, on $B=B(x_0,r)$ and for $2^{-j}\le r$, at most
$C(2^jr)^{d-b}\sup_m\big(\frac1{|B_m|}\int_{B_m}|f_j|\big)^\rho\le C(2^jr)^{d-b}(2^{-j}r^{-1}\|F\|_X)^\rho$, which is summable as in 6.1. Completeness follows from $X\subset BMO$ (4.6(i)) and the Fatou property of the quasi-norm. $\square$

### 8.2. A random walk on $N$-adic intervals

Let $L\ge2$, $n_0\ge1$ be integers, $K=16L^2n_0$, and let $N\ge64K$ be a power of $2$. $L$ is the inverse step size, $n_0$ the number of blocks. Let $h\in C_c^\infty((0,1))$ with $|h|\le1$, $h(1-y)=-h(y)$, $h=1$ on $[\frac2N,\frac12-\frac2N]$, $|h'|\le CN$. So $h=-1$ on $[\frac12+\frac2N,1-\frac2N]$ and $\int h=0$.
For an $N$-adic interval $I=[x_I,x_I+|I|)\subset[0,1)$ let $h_I(y)=h((y-x_I)/|I|)$ on $I$, $h_I=0$ elsewhere. The $N$-adic children of $I$ on which $h_I=1$ (or $h_I=-1$) are its *plus* (or *minus*) children. There are $\frac N2-4$ of each kind. Their complement in $I$, the transition set, has measure $\frac8N|I|$.

*States.* A state is a pair $(\beta,i)$, $0\le\beta<n_0$, $1\le i\le2L-1$; its value is $2^\beta i/L$. We define families $\mathcal G_m$ of *alive* intervals of length $N^{-m}$, each with a state. $\mathcal G_0=\{[0,1)\}$ with state $(0,L)$. Let $I\in\mathcal G_m$ have the state $(\beta,i)$. Its plus (minus) children get $i+1$ ($i-1$) in place of $i$, with
these rules: if $i-1=0$ the child is not alive (value $0$); if $i+1=2L$ and $\beta+1<n_0$ the child is alive with the state $(\beta+1,L)$, which has the same value $2^{\beta+1}$; if $i+1=2L$ and $\beta+1=n_0$ the child is not alive and is called a *top* interval. The intervals in the transition set are not alive. Write $\beta(I)$ for the first component. Let
$$w_0=1\ \text{ on }\mathbb R,\qquad w_{m+1}=w_m+\frac1L\sum_{I\in\mathcal G_m}2^{\beta(I)}h_I,\qquad w=w_K .$$

(w1) *$w_m$ is constant on $I\in\mathcal G_m$ and equal to the value of the state. $0\le w_{m+1}\le2w_m$ on $I$, $w=1$ outside $[0,1)$, $\int_Iw=w_m|_I\,|I|$ for $I\in\mathcal G_m$, $\int_0^1w=1$.* (Induction; $i\ge1$; all $h_{I'}$ have mean value zero.)

(w2) *For $I\in\mathcal G_m$, $n\ge0$: $\ \sum_{I'\in\mathcal G_{m+n},I'\subset I}|I'|\le3e^{-n/(4L^2)}|I|$.* Let $V(i)=\cos\big(\frac\pi{4L}(i-\frac{3L}2)\big)$, $0\le i\le2L$. Then $V\ge\cos\frac{3\pi}8>\frac13$, $V(2L)=V(L)$ and $\frac12(V(i-1)+V(i+1))=\cos(\frac\pi{4L})V(i)$. If $I\in\mathcal G_m$ has the second component $i$, then
$$\sum_{I'\in\mathcal G_{m+1},I'\subset I}|I'|V(i(I'))\le\tfrac12|I|\big(V(i-1)+V(i+1)\big)=\cos(\tfrac\pi{4L})\,|I|\,V(i),$$
because a change of the block replaces $V(2L)$ by $V(L)$, and children that are not alive are replaced by $V\ge0$. Iterate, and use $\cos x\le e^{-x^2/2}$: $\frac12(\frac\pi4)^2>\frac14$.

(w3) *For $0\le\beta<n_0$ let $\mathcal B_\beta$ be the set of the maximal alive intervals with first component $\beta$. They are disjoint, every alive $I$ with $\beta(I)=\beta$ is in one of them, and $\sum_{R\in\mathcal B_\beta}2^\beta|R|\le1$.* $\beta$ does not decrease from an interval to a child, and $w_m=2^\beta$ on $R\in\mathcal B_\beta$ (the state is $(\beta,L)$), so
$\sum_R2^\beta|R|=\sum_R\int_Rw\le1$.

(w4) *Let $q_m=\sum_{I\in\mathcal G_m}\int_Iw$. Then $\sum_{m<K}q_m\ge\frac13L^2n_0$ and $\sum_{0\le k<16n_0}q_{kL^2}\ge\frac13n_0$.* Let $U(\beta,i)=\beta+\frac{i^2}{3L^2}$, so $U(\beta,2L)=U(\beta+1,L)$. For $I\in\mathcal G_m$ with the state $(\beta,i)$ the sum of $U\int w$ over the plus and minus children is
$$\Big(1-\frac8N\Big)|I|\frac{2^\beta}L\cdot\frac12\Big[(i+1)U(\beta,i+1)+(i-1)U(\beta,i-1)\Big]=\Big(1-\frac8N\Big)\Big(U(\beta,i)+\frac1{L^2}\Big)\int_Iw ,$$
because $\frac12[(i+1)^3+(i-1)^3]=i^3+3i$. Let $p_m$ be the integral of $w$ over all top intervals of generation $\le m$. Then $\sum_{I\in\mathcal G_{m+1}}U\int_Iw+(n_0+\frac13)p_{m+1}\le\sum_{I\in\mathcal G_m}U\int_Iw+(n_0+\frac13)p_m+L^{-2}q_m$, and therefore
$(n_0+\frac13)p_K\le\frac13+L^{-2}\sum_{m<K}q_m$. Moreover $p_K\ge\frac12$: the integral of $w$ over $[0,1)$ is $1$; the minus children with value $0$ contribute $0$; the transition sets contribute at most $\sum_{m<K}\frac8N\cdot2q_m\le\frac{16K}N\le\frac14$; and $q_K\le2^{n_0}\cdot3e^{-K/(4L^2)}=3\cdot2^{n_0}e^{-4n_0}\le\frac14$. This
gives the first inequality, since $\frac12(n_0+\frac13)-\frac13\ge\frac{n_0}3$. $q_m$ is non-increasing in $m$, which gives the second one. $\square$

### 8.3. The functions in $X$

Let $\nu_k=kL^2\log_2N$, so that the intervals in $\mathcal G_{kL^2}$ have the length $2^{-\nu_k}$. Fix $\psi\in C_c^\infty((-1,2))$, $0\le\psi\le1$, $\psi=1$ on $[0,1]$; an even $\eta\in C_c^\infty((-1,1))$, $0\le\eta\le1$, $\eta(0)=1$; and $\psi_0\in C_c^\infty((-1,1))$, $\psi_0\ge0$, $\int\psi_0=1$. Let
$$\tilde F=\sum_{0\le k<16n_0}F_k,\qquad F_k(x)=\Big(\sum_{I\in\mathcal G_{kL^2}}\psi\big(\tfrac{x_1-x_I}{|I|}\big)\Big)\,\eta(2^{\nu_k}x_d)\prod_{1<i<d}\psi_0(x_i) .$$

(E) *$\|\tilde F\|_X\le C$, with $C$ independent of $L,n_0,N$.*

*Proof.* Let $E_k=\{x:x_1\in\bigcup_{I\in\mathcal G_{kL^2}}3I,\ |x_d|\le2^{-\nu_k}\}$. $F_k$ is supported in $E_k$ and $|\partial^\alpha F_k|\le C_\alpha2^{\nu_k|\alpha|}1_{E_k}$. Writing $\Delta_jF_k=2^{-2Mj}\psi^{(M)}_j*(-\Delta)^MF_k$ with a Schwartz function $\psi^{(M)}$ if $j>\nu_k$ we get
$$|\Delta_jF_k|\le C_M2^{-2M(j-\nu_k)_+}\,\varphi_j^**1_{E_k}\qquad(j\in\mathbb Z).$$
Let $r>0$, let $k_r$ be the smallest $k\ge0$ with $2^{-\nu_k}\le r$, and let $k\ge k_r$. *Then $|E_k\cap B(y,r)|\le Cr^{d-1}2^{-\nu_k}e^{-(k-k_r)/4}$ for all $y$.* If $r\ge1$, then $k_r=0$ and this is (w2) with $I=[0,1)$. If $r<1$, let $N^{-m_*}\le r<N^{1-m_*}$; then $k_rL^2\ge m_*$. The projection of $B(y,r)$ to the $x_1$-axis has the length $2r$. If $3I$ meets it,
$I\in\mathcal G_{kL^2}$, then $|I|\le r$ and $I$ is in an interval of $\mathcal G_{m_*}$ that meets a fixed interval of length $4r$. These intervals of $\mathcal G_{m_*}$ have total length $\le6r$, and each of them satisfies (w2) with $n=kL^2-m_*\ge(k-k_r)L^2$.

Let $B$ be a ball of radius $r$ and $2^{-j}\le r$. If $k\ge k_r$, then as in (N1) $\|\varphi_j^**1_{E_k}\|_{L^p(B)}\le C\sup_y|E_k\cap B(y,2\sqrt dr)|^{1/p}$, hence (with $M=2$)
$$(16)\qquad r^{\frac{1-d}p}2^{\frac jp}\|\Delta_jF_k\|_{L^p(B)}\le C2^{\frac{j-\nu_k}p-4(j-\nu_k)_+}e^{-\frac{k-k_r}{4p}}\le C2^{-|j-\nu_k|/p}e^{-\frac{k-k_r}{4p}} .$$
If $k<k_r$, then $2^{-\nu_k}>r\ge2^{-j}$ and $r^{\frac{1-d}p}2^{\frac jp}\|\Delta_jF_k\|_{L^p(B)}\le C(2^jr)^{1/p}2^{-4(j-\nu_k)}\le C2^{-3(j-\nu_k)}$. The $q$-th powers of these numbers, $q\le1$, have a sum over all $j$ with $2^{-j}\le r$ and all $k$ that is bounded by $C(p,q)$. So $\|\tilde F\|_{B^{1/p}_{p,q}}\le C$. For $F^1_{1,q}$ with $q\ge1$ use $B^1_{1,1}\subset F^1_{1,q}$. For $q<1$ let
$\lambda_{jk}$ be the right side of (16) with $p=1$ (for $k\ge k_r$), or $2^{-3(j-\nu_k)}$ (for $k<k_r$). By Hölder's inequality $\big(\sum_{j,k}a_{jk}^q\big)^{1/q}\le C_q\sum_{j,k}\lambda_{jk}^{-1/2}a_{jk}$, because $\sum\lambda_{jk}^{q/(2(1-q))}\le C_q$. Take $a_{jk}=2^j|\Delta_jF_k|$ and integrate over $B$: $\le C_q\sum\lambda_{jk}^{1/2}r^{d-1}\le C_qr^{d-1}$. $\square$

### 8.4. The test function

Let $\phi\in C_c^\infty((-1,1))$ be even, $\phi\ge0$, $\int\phi=1$, $\phi_t(y)=t^{-1}\phi(y/t)$, $W(x_1,t)=(\phi_t*w)(x_1)$ for $t>0$. Let $\chi(x)=\prod_{i=1}^d\chi_0(x_i)$ with an even $\chi_0\in C_c^\infty((-3,3))$, $0\le\chi_0\le1$, $\chi_0=1$ on $[-2,2]$. Put
$$u(x)=\tfrac12\operatorname{sgn}(x_d)\,W(x_1,|x_d|)\,\chi(x).$$
$u$ is a bounded function of bounded variation with compact support, $\|u\|_1\le C$, and
$$\nabla u=w(x_1)\chi(x',0)\,dH^{d-1}\lfloor\{x_d=0\}\,e_d+b+c,\qquad b_1=\tfrac12\operatorname{sgn}(x_d)(\partial_1W)(x_1,|x_d|)\chi,\quad b_d=\tfrac12(\partial_tW)(x_1,|x_d|)\chi,$$
$b_i=0$ for $1<i<d$, and $c=\frac12\operatorname{sgn}(x_d)W(x_1,|x_d|)\nabla\chi$. Since $w=1$ outside $[0,1)$ and $\int_0^1w=1$, we have $\int w\chi(x',0)dx'\le C$ and $\int|c|\le C$. ($\int|b|$ is large.)

*Oscillation of $w$.* $\partial_1(\phi_t*w)=t^{-1}(\phi')_t*w$ and $\partial_t(\phi_t*w)=-\partial_1(\tilde\phi_t*w)=-t^{-1}(\tilde\phi')_t*w$, where $\tilde\phi(y)=y\phi(y)$ is odd. So all derivatives of $W$ of order $l\ge1$ are of the form $t^{-l}\vartheta_t*w$ with $\vartheta\in C_c^\infty((-1,1))$, $\int\vartheta=0$. Let $\Theta$ be a finite set of such functions, large enough for the
following (depending on $b_0$, $d$), with $\tilde\phi\in\Theta$, and
$$D_i(x_1)=\sup\{|\vartheta_t*w(x_1)|:\ \vartheta\in\Theta,\ 2^{-i-1}\le t\le2^{1-i}\}.$$
$\vartheta_t*1=0$, so $D_i\le\frac1L\sum_{m<K}\sum_{I\in\mathcal G_m}2^{\beta(I)}\sup_{\vartheta,t}|\vartheta_t*h_I|$. Let $J_I=\{x_I,x_I+\frac12|I|,x_I+|I|\}$. $h_I$ has mean value zero, is constant on each component of the complement of the $\frac2N|I|$-neighbourhood of $J_I$, and $|h_I'|\le CN/|I|$. Therefore
$$(17)\qquad D_i\le\frac CL\sum_{m<K}\ \sum_{I\in\mathcal G_m}2^{\beta(I)}\lambda_{i,I},\qquad\lambda_{i,I}(x_1)=\begin{cases}(2^i|I|)^2\,1_{\{\operatorname{dist}(x_1,I)\le2^{1-i}\}}&\text{if }|I|\le2^{-i},\\1_{\{\operatorname{dist}(x_1,J_I)\le4\cdot2^{-i}\}}&\text{if }\frac{|I|}N\le2^{-i}<|I|,\\2^{-i}\frac N{|I|}\,1_{\{\operatorname{dist}(x_1,J_I)\le4|I|/N\}}&\text{if }2^{-i}<\frac{|I|}N.\end{cases}$$

### 8.5. The main estimate

Let $S_0G=G-\sum_{j\ge1}\Delta_jG$ (convolution with a Schwartz function) and $\|S_0G\|_{C^1}=\sup|S_0G|+\sup|\nabla S_0G|$.

(K) *Let $G\in L^\infty\cap X$. Then $\displaystyle\Big|\int G\,b_1\Big|+\Big|\int G\,b_d\Big|\le C\|S_0G\|_{C^1}+C\,\frac{1+\log L}L\,n_0\,\|G\|_X .$*

*Low frequencies.* $b_1=\partial_1u-c_1$ and $b_d=\partial_du-w\chi\,dH^{d-1}-c_d$. So $|\int S_0G\,b_i|\le\int|u||\partial_iS_0G|+C\sup|S_0G|\le C\|S_0G\|_{C^1}$.

*One frequency, one layer.* Let $\theta\in C_c^\infty((\frac12,2))$, $\sum_{i\in\mathbb Z}\theta(2^it)=1$ for $t>0$, and $b^{(i)}=\theta(2^i|x_d|)b$. On the support of $\chi$ only $i\ge-2$ occur. *Claim: for $j\ge1$ and $i\ge-2$*
$$(18)\qquad\Big|\int\Delta_jG\,b_1^{(i)}\Big|+\Big|\int\Delta_jG\,b_d^{(i)}\Big|\le C2^{-|i-j|}\int_{[-3,3]^{d-1}}G_j^\natural(x')\,D_i(x_1)\,dx' .$$
Let $f=\Delta_jG$ and $f^\flat(x)=\int2^{jd}(1+2^j|x-y|)^{-2b_0}|f(y)|dy$. Then $|\partial^\alpha f|\le C_\alpha2^{j|\alpha|}f^\flat$, $f^\flat(x',x_d)\le C(1+2^j|x_d|)^{2b_0}f^\flat(x',0)$ and $f^\flat(x',0)\le G_j^\natural(x')$.

$i>j$, $b_1$: $b_1^{(i)}$ is odd in $x_d$, so $\int fb_1^{(i)}=\frac12\int_{x_d>0}\big(f(x',x_d)-f(x',-x_d)\big)\theta(2^ix_d)\,\partial_1W(x_1,x_d)\,\chi\,dx$. Here $x_d\le2^{1-i}\le2^{-j}$, $|f(x',x_d)-f(x',-x_d)|\le C2^{j-i}f^\flat(x',0)$, $|\partial_1W|\le C2^iD_i$, and the layer has the thickness $2^{1-i}$. This gives (18).

$i>j$, $b_d$: $b_d^{(i)}=-\frac12\theta(2^i|x_d|)\,\partial_1\big[(\tilde\phi_t*w)(x_1)\big]_{t=|x_d|}\chi$. Integrate by parts in $x_1$: $|\partial_1(f\chi)|\le C2^jf^\flat(x',0)$ (as $j\ge1$), $|\tilde\phi_t*w|\le D_i$, and the layer has the thickness $2^{1-i}$. This gives (18).

$i\le j$: $b^{(i)}$ is smooth, and $|\partial^\alpha b^{(i)}|\le C_\alpha2^{i(1+|\alpha|)}D_i(x_1)$ on its support, which is in $\{|x_d|\le2^{1-i}\}$. Write $f=2^{-2Mj}(-\Delta)^M\tilde f$ with $|\tilde f|\le Cf^\flat$. Then
$$\Big|\int fb^{(i)}\Big|\le C2^{-2Mj}2^{i(1+2M)}\int_{|x_d|\le2^{1-i},\ x\in\operatorname{supp}\chi}f^\flat(x)D_i(x_1)dx\le C2^{-(2M-2b_0)(j-i)}\int_{[-3,3]^{d-1}}f^\flat(x',0)D_i(x_1)dx' ;$$
take $2M\ge2b_0+1$. This proves (18).

*The sum.* $G=S_0G+\lim_J\sum_{1\le j\le J}\Delta_jG$ boundedly and almost everywhere, and $b=\sum_ib^{(i)}$ in $L^1$. By (18) and (17) it is enough to show for every $n\in\mathbb Z$
$$(19)\qquad S_n:=\sum_{j\ge1}\ \sum_{m<K}\ \sum_{I\in\mathcal G_m}2^{\beta(I)}\int_{[-3,3]^{d-1}}G_j^\natural\,\lambda_{j+n,I}\,dx'\le C(1+|n|)(1+\log L)\,n_0\,\|G\|_X ,$$
because then the left side of (K) for the frequencies $j\ge1$ is $\le\frac CL\sum_n2^{-|n|}S_n$. We may assume $\|G\|_X\le1$. By (w3) it is enough to bound, for fixed $\beta$ and $R\in\mathcal B_\beta$, the part of the sum with $I\subset R$, $\beta(I)=\beta$, by $C(1+|n|)(1+\log L)2^\beta|R|$. Let $\mathcal G_m(R)$ be the set of these $I$ of generation $m$, and
$|R|=N^{-m_R}$. By (w2)
$$(20)\qquad\sum_{I\in\mathcal G_m(R)}|I|\le|R|,\qquad\sum_{m\ge m_R}\sum_{I\in\mathcal G_m(R)}|I|\le CL^2|R| .$$
Below, $j$ is a function of $m$ when $n$ and a further parameter $\nu$ are fixed, and different $m$ give different $j$. By (T), applied to $\le C|R|^{2-d}$ cubes $R'$ of side $|R|$ that cover $5R\times[-3,3]^{d-2}$ (here $5R$ is the interval with the same centre),
$$(21)\qquad\sum_{j:\,2^{-j}\le|R|}\int_{5R\times[-3,3]^{d-2}}G_j^\natural\,dx'\le C|R| .$$

(i) $|I|\le2^{-(j+n)}$; let $2^{-(j+n)}=2^\nu|I|$, $\nu\ge0$ fixed. Then $2^{-j}=2^{n+\nu}N^{-m}$ and $\lambda=2^{-2\nu}1_{\{\operatorname{dist}(x_1,I)\le2^{1+\nu}|I|\}}$. Since at most $C2^\nu$ of the sets $\{\operatorname{dist}(x_1,I)\le2^{1+\nu}|I|\}$, $I\in\mathcal G_m(R)$, contain a given point, $\sum_{I\in\mathcal G_m(R)}\lambda\le C2^{-\nu}$. For the $m$ with $2^\nu N^{-m}\le|R|$ and $2^{-j}\le|R|$ this function
lives in $5R$, and (21) gives in total $\le C2^{-\nu}|R|$. The other $m\ge m_R$ satisfy $N^{m-m_R}<2^{\nu+|n|}$; there are at most $1+\nu+|n|$ of them, and each contributes at most $C\int\sum_I\lambda\,dx_1\le C2^{-\nu}\sum_I|I|\le C2^{-\nu}|R|$, because $G_j^\natural\le C$. Sum over $\nu\ge0$: $\le C(1+|n|)|R|$.

(ii) $\frac{|I|}N\le2^{-(j+n)}<|I|$; let $2^{-(j+n)}=2^{-\nu}|I|$, $1\le\nu\le\log_2N$ fixed. Then $2^{-j}=2^{n-\nu}N^{-m}$, and $\lambda$ is the characteristic function of a subset of $5I$ of measure $\le C2^{-\nu}|I|$. Two bounds hold. First, $\sum_{I\in\mathcal G_m(R)}\lambda\le5\cdot1_{5R}$; use (21) for the $m$ with $2^{-j}\le|R|$; there are at most $1+|n|$ other $m\ge m_R$, and each of
them contributes $\le C|R|$; total $\le C(1+|n|)|R|$. Second, by $G_j^\natural\le C$ and (20), total $\le C2^{-\nu}\sum_m\sum_I|I|\le C2^{-\nu}L^2|R|$. Therefore the sum over $\nu$ is $\le C|R|\sum_{\nu\ge1}\min(1+|n|,2^{-\nu}L^2)\le C(1+|n|)(1+\log L)|R|$.

(iii) $2^{-(j+n)}<\frac{|I|}N$; let $2^{-(j+n)}=2^{-\nu}\frac{|I|}N$, $\nu\ge1$. Then $\int\lambda\,dx_1\le C2^{-\nu}\frac{|I|}N$. By $G_j^\natural\le C$ and (20) the total is $\le C2^{-\nu}\frac{L^2}N|R|\le C2^{-\nu}|R|$. Sum over $\nu$.

This proves (19) and (K). $\square$

### 8.6. End of the proof of Theorem F

Suppose that $X$ has the strong form. $(Y_j)\mapsto\sum_jR_jY_j$ is a continuous linear map from $(L^\infty\cap X)^d$, a complete metrisable space with the quasi-norm $\|Y\|_\infty+\|Y\|_X$, onto $X$. By the open mapping theorem there is $C_0$ such that every $F\in X$ is $\sum_jR_jY_j$ with $\|Y\|_\infty+\|Y\|_X\le C_0\|F\|_X$. Apply this to $F=R_d\tilde F$. For
$v\in C_c^\infty(\mathbb R^d)$ pair $R_d\tilde F=\sum_jR_jY_j$ with $(-\Delta)^{1/2}v\in H^1$. Since $R_j(-\Delta)^{1/2}=\partial_j$,
$$\int\tilde F\,\partial_dv\,dx=\int Y\cdot\nabla v\,dx .$$
Use this for mollifications of $u$ and pass to the limit. $\tilde F$ is continuous and bounded, $Y$ is bounded, and $\tilde Fc_d=0$, because $\tilde F$ is supported in $|x_d|\le1$ and $\partial_d\chi$ in $|x_d|\ge2$. So
$$\int_{\mathbb R^{d-1}}\tilde F(x',0)\,w(x_1)\chi(x',0)\,dx'\le\Big|\int\tilde F\,b_d\Big|+C\|Y\|_\infty+\Big|\int Y_1b_1\Big|+\Big|\int Y_db_d\Big| .$$
The left side is at least $\sum_{0\le k<16n_0}\sum_{I\in\mathcal G_{kL^2}}\int_Iw=\sum_kq_{kL^2}\ge\frac13n_0$ by (w4). On the right side we use (K) for $\tilde F,Y_1,Y_d$. We have $\|S_0Y\|_{C^1}\le C\|Y\|_\infty$, and $\|S_0\tilde F\|_{C^1}\le C\sum_k2^{-\nu_k}\le C$, because $|F_k|\le C$ and $F_k$ lives in $|x_d|\le2^{-\nu_k}$. By (E) and (R) $\|\tilde F\|_X+\|Y\|_X+\|Y\|_\infty\le C(1+C_0)$. Altogether
$$\tfrac13n_0\le C(1+C_0)\Big(1+\frac{1+\log L}L\,n_0\Big),$$
where $C$ does not depend on $L$, $n_0$, $N$. Choose first $L$ such that $C(1+C_0)\frac{1+\log L}L\le\frac16$, then $n_0>6C(1+C_0)$. This is a contradiction. On $\mathbb T^d=\mathbb R^d/2\pi\mathbb Z^d$ the same proof works, since $\tilde F$ and $u$ are supported in $(-3,3)^d$. $\square$

### 8.7. Remarks

1. *What was used.* $X$ is complete, $X\subset BMO$, the $R_j$ are bounded on $X$, (T) holds, and $\sup\|\tilde F\|_X<\infty$. So *no Riesz-invariant space $X$ with $B^{1/p}_{p,q}\subset X$ for some $1\le p<\infty$, $q>0$, and with (T) has the strong form.*
2. *Consistency with Theorem D.* In $B^s_{p,q}$, $s>\frac1p$, the norm of $\tilde F$ is not bounded: one plate $F_k$ has norm $\sim2^{\nu_k(s-1/p)}$. In Lemma 6.2 the gain $2^{-\sigma s}$ must beat the loss $2^{\sigma/p}$; for $s=\frac1p$ they are equal, and Theorem F shows that this is not a defect of the method.

### 8.8. Logarithmic smoothness: the gap between the two forms

On $\mathbb T^d$ let $B^{s,\gamma}_{p,q}$, $\gamma\in\mathbb R$, be the space of all $F\in BMO$ with
$$\|F\|_{B^{s,\gamma}_{p,q}}=\sup_{B(x,r),\ r\le1}r^{s-\frac dp}\Big(\sum_{j\ge0,\ 2^{-j}\le r}\big(\Gamma(\log_2(2^jr))\,2^{js}\|\Delta_jF\|_{L^p(B(x,r))}\big)^q\Big)^{1/q}<\infty,\qquad\Gamma(n)=(1+n)^\gamma .$$

**Theorem G.** Let $d\ge2$, $1<p<\infty$, $1\le q\le\infty$, $0\le s<\frac dp$, $\gamma\in\mathbb R$, and $X=B^{s,\gamma}_{p,q}(\mathbb T^d)$.

* $X$ has the strong form if and only if $s>\frac1p$, for every $\gamma$.
* $X$ has the weak form if and only if $s>\frac1p$, or $s=\frac1p$ and $\gamma>1-\frac1q$, or $s=\frac1p$, $q=1$, $\gamma=0$.

So a logarithmic gain over the critical smoothness $\frac1p$ (a Dini condition) is enough for the weak form, but no logarithmic gain is enough for the strong form.

*Proof for $s\ne\frac1p$.* For $s>\frac1p$ the proof of Theorem D (D1) works: with the weight, (N1) holds with $C(1+n)^{|\gamma|}2^{-ns}$, (N2) with a constant $C(a,\gamma)$, (N3) without change, so the last estimate in the proof of Lemma 6.2 becomes $C(1+\sigma)^{2+|\gamma|}2^{-\sigma(\min(1,s)-1/p)}\|f\|_X$. For $s<\frac1p$ the function $\operatorname{sgn}(\sin x_1)$ is in
$X$ (as in 4.5(c)) and not in $\mathcal W$.

*Weak form for $s=\frac1p$.* If $\gamma>1-\frac1q$, or $q=1$ and $\gamma=0$, then $X\subset B^{1/p}_{p,1}$ by Hölder's inequality in $j$. In the other cases let $h(t)=\sum_{l\ge1}a_l\psi(2^lt)$ (made periodic), as in 4.5(b), with $a_l=(l+1)^{-1}(\log(l+2))^{-1}$ if $q>1$, and $a_l=(l+1)^{-1}$ if $q=1$. By the estimates in 4.5(b) and because $a_l$ is decreasing,
$\|h(x_1)\|_X\le C\sup_{n\ge0}\|(\Gamma(l-n)a_l)_{l\ge n}\|_{\ell^q}\le C\|(\Gamma(l)a_{l+1})_{l\ge0}\|_{\ell^q}$ for $\gamma\ge0$ (for $\gamma<0$ use $\Gamma\le1$ if $q>1$, and $\sum_{l\ge n}(1+l-n)^\gamma a_l\le C$ if $q=1$). This is finite, since $\gamma\le1-\frac1q$ if $q>1$, and $\gamma<0$ if $q=1$. $\sum a_l=\infty$, so $h(x_1)\notin\mathcal W$.

*The strong form fails for $s=\frac1p$.* We may assume that $X$ has the weak form; so $\gamma\ge0$, $X\subset B^{1/p}_{p,1}$, and (T), (R) hold. We use 8.2, 8.4 and (18), with all generations in place of every $L^2$-th one. Write $\ell_N=\log_2N$. Let
$$\tilde F=\varepsilon\sum_{m<K}F_m,\quad F_m=\Big(\sum_{I\in\mathcal G_m}\psi\big(\tfrac{x_1-x_I}{|I|}\big)\Big)\eta(N^mx_d)\prod_{1<i<d}\psi_0(x_i),\quad\varepsilon=L^{-2/q}\,\Gamma(L^2\ell_N)^{-1},\quad\mathcal P=\varepsilon L^2n_0 .$$

(E$'$) *$\|\tilde F\|_X\le C$.* Let $r\le1$, $N^{-m_*}\le r<N^{1-m_*}$. As in 8.3, for $m\ge m_*$ and $2^{-j}\le r$, $r^{\frac{1-d}p}2^{\frac jp}\|\Delta_jF_m\|_{L^p(B)}\le C2^{-|j-m\ell_N|/p}e^{-(m-m_*)/(4pL^2)}$, and $\Gamma(\log_2(2^jr))\le C\Gamma((m-m_*+1)\ell_N)\Gamma(|j-m\ell_N|)$. For $m<m_*$ the bound is
$C2^{-3(j-m\ell_N)}$ with $\Gamma(\log_2(2^jr))\le\Gamma(j-m\ell_N)$. The matrix $2^{-|j-m\ell_N|/p}\Gamma(|j-m\ell_N|)$ is bounded on $\ell^q$. So the norm of $\sum_mF_m$ is at most $C+C\big\|\big(\Gamma((t+1)\ell_N)e^{-t/(4pL^2)}\big)_{t\ge0}\big\|_{\ell^q}\le C\,\Gamma(L^2\ell_N)L^{2/q}=C/\varepsilon$.

(K$'$) *For $G\in L^\infty\cap X$, $\|G\|_X\le1$: $\ |\int Gb_1|+|\int Gb_d|\le C\|S_0G\|_{C^1}+\frac CL(\mathcal P+L^3)$.* By (17) and (18) we have to show $\sum_n2^{-|n|}S_n\le C(\mathcal P+L^3)$, $S_n$ as in (19). As in 8.5 the function $\lambda_{j+n,I}$ is of type (i), (ii) or (iii), with a parameter $\nu$. In all three cases, with $\kappa_\nu=2^{-\nu/p'}$ ($\nu\ge0$)
and $\Lambda_m=\sum_{I\in\mathcal G_m,\,I\subset R'}2^{\beta(I)}\lambda_{j+n,I}$ for an alive interval $R'$ of generation $\le m$,
$$(22)\qquad\|\Lambda_m\|_{L^1(\mathbb R)}\le C\kappa_\nu\sum_{I\subset R'}2^{\beta(I)}|I|,\qquad\|\Lambda_m\|_{L^{p'}(\mathbb R)}\le C\kappa_\nu\Big(\sum_{I\subset R'}2^{p'\beta(I)}|I|\Big)^{1/p'},$$
and $|\log_2(2^j/N^m)|\le\nu+|n|$ for (i), $\log_2(2^j/N^m)\ge-|n|$ for (ii) and (iii).

*Moments.* The function $V'(\beta,i)=2^{p'(\beta+i/L)}$ satisfies $V'(\beta,2L)=V'(\beta+1,L)$ and $\frac12(V'(\beta,i+1)+V'(\beta,i-1))=\cosh(\frac{p'\ln2}L)V'(\beta,i)$. As in (w2): for $R'\in\mathcal G_{m'}$ and $m'\le m\le m'+2L^2$
$$(23)\qquad\sum_{I\in\mathcal G_m,\,I\subset R'}2^{p'\beta(I)}|I|\le C\,2^{p'\beta(R')}|R'| .$$

*First generations and extreme parameters.* Here we use only $G_j^\natural\le C$. Since $2^{\beta(I)}\le L\,w_m|_I$, $\sum_{I\in\mathcal G_m}2^{\beta(I)}|I|\le L$. So by (22) the part of $\sum_n2^{-|n|}S_n$ with $m<2L^2$ is $\le CL^3$. By (20) and (w3) $\sum_m\sum_{I\in\mathcal G_m}2^{\beta(I)}|I|\le CL^2n_0$. So the part with $\nu+|n|\ge\frac12L^2\ell_N-2$ in (i), or
$|n|\ge\frac12L^2\ell_N-2$ in (ii), (iii), is at most $C2^{-cL^2\ell_N}L^2n_0$ with $c=c(p)>0$. For $L\ge L_0(p)$ this is $\le CN^{-2}L^2n_0\le C$.

*The main part.* Let $m\in[(l+1)L^2,(l+2)L^2)$, $l\ge1$, let the parameters be not extreme, and let $R'\in\mathcal G_{lL^2}$. Then $\log_2(2^j|R'|)\ge L^2\ell_N-\frac12L^2\ell_N$, so $\Gamma(\log_2(2^j|R'|))\ge c\,\Gamma(L^2\ell_N)$, and $\Lambda_m$ lives in $5R'$. The proof of (T) gives, for the cubes $R''\subset\mathbb R^{d-1}$ of side $|R'|$,
$$\Big(\sum_{2^{-j}\le|R'|}\Big[\Gamma(\log_2(2^j|R'|))\Big(\frac1{|R''|}\int_{R''}(G_j^\natural)^p\Big)^{1/p}\Big]^q\Big)^{1/q}\le C .$$
Cover $5R'\times[-3,3]^{d-2}$ by such cubes $R''$. By Hölder's inequality in $x'$, (22), (23), and by Hölder's inequality in $m$ ($L^2$ values, different $m$ give different $j$),
$$\sum_{m}\int G_j^\natural\Lambda_m\,dx'\le C\kappa_\nu2^{\beta(R')}|R'|\,(L^2)^{1-\frac1q}\,\Gamma(L^2\ell_N)^{-1}=C\kappa_\nu\,\varepsilon L^2\;2^{\beta(R')}|R'| .$$
By (w2) and (w3), $\sum_l\sum_{R'\in\mathcal G_{lL^2}}2^{\beta(R')}|R'|\le\sum_\beta\sum_{R\in\mathcal B_\beta}2^\beta|R|\sum_{t\ge0}3e^{-t/4}\le Cn_0$. Sum over $\nu$ and $n$: the main part is $\le C\varepsilon L^2n_0=C\mathcal P$. This proves (K$'$).

*End.* As in 8.6, with $\int\tilde F(x',0)w\chi\,dx'\ge\varepsilon\sum_{m<K}q_m\ge\frac13\mathcal P$: if $X$ has the strong form, then $\frac13\mathcal P\le C(1+C_0)\big(1+\frac{\mathcal P+L^3}L\big)$, $C$ independent of $L,n_0,N$. Fix $L\ge L_0$ with $C(1+C_0)/L\le\frac16$. Then $\mathcal P\le C(L)$ for all $n_0$. But we can take $N\le128K=2048L^2n_0$,
and then $\mathcal P=L^{2-2/q}n_0\,(1+L^2\log_2N)^{-\gamma}\to\infty$ for $n_0\to\infty$. This is a contradiction. $\square$

---

## 9. What is complete and what is not

**Weak form.** Complete are: the criterion (Theorem A; known in substance); the role of constants; the question whether balls, cubes or other small families of sets are enough as test sets (no; Section 2); the Besov, Triebel–Lizorkin, Morrey–Campanato type scales $B^s_{p,q}$, $F^s_{p,q}$, $1\le p<\infty$, $0\le s\le d/p$,
including all classical critical spaces, $Q_\alpha$ and the Morrey–Sobolev spaces (Theorem B, "if and only if"); all Sobolev spaces over rearrangement-invariant spaces, in particular Lorentz–Sobolev and Orlicz–Sobolev spaces (Theorem C, "if and only if"); $VMO$, $L^\infty$, $L^\infty\cap VMO$, $BMO$ (3.2: no).

**Strong form.** Complete are: the spaces $B^s_{p,q}$ and $F^s_{p,q}$, $1\le q\le\infty$, for all $1\le p<\infty$, $0\le s\le\frac dp$ with $\dot W^{1,d}\subset X$ (strong form if and only if $s>\frac1p$; Theorems B, D, F), the spaces $B^{s,\gamma}_{p,q}(\mathbb T^d)$ with logarithmic smoothness, $1<p<\infty$, $0\le s<\frac dp$ (both forms; Theorem G), in particular $Q_\alpha$, the Morrey–Sobolev spaces and all classical critical spaces with
$1<p<\infty$; and the Sobolev spaces over rearrangement-invariant spaces with Boyd indices in $(0,1)$ (Theorem C, D). The strong form does not follow from the weak form: the endpoint spaces $B^{1/p}_{p,1}$ and $F^1_{1,q}$ (Theorem F), and the space of Theorem E, which is much smaller.

**Not done here.**

1. *A characterisation of the strong form for general $X$.* This part of the question remains open. For the weak form a condition on $X$ itself, and not on each $F\in X$, is also not given. What we know: (i) it is not a condition of the form $X\subset\mathcal V$ with a fixed space $\mathcal V$ (Theorem E: $X$ is between two spaces with the strong form); (ii) a
Riesz-invariant $X$ that contains one of the spaces $B^{1/p}_{p,q}$ and has property (T) of 8.1 never has the strong form (8.7).
2. $p=1$, $s>1$: $B^s_{1,q}$, $F^s_{1,q}$ have the weak form; the strong form is not decided here. They do not contain $\dot W^{1,d}$, so they are outside the literal range of the question. Also $q<1$, $s>\frac1p$ (quasi-Banach spaces) is not treated.
3. $\dot W^1E$ for rearrangement-invariant $E$ with a Boyd index $0$ or $1$ (the Riesz transforms are not bounded on $E$; the weak form is decided by Theorem C).
4. For $d\ge3$: whether Lipschitz domains with one fixed constant are enough as test sets.

So for the spaces of these scales that lie between $\dot W^{1,d}$ and $BMO$ (with $1\le q\le\infty$) it is decided which have the weak form and which have the strong form. This is partial progress on the question of Bourgain and Brezis: a characterisation of *all* spaces $X$ is not given, neither for the weak form nor for the strong form. Theorem A is a criterion for single functions, known in substance; it is a reformulation and not a condition on $X$.

---

## 10. Known results and sources

*Refereed, read at the cited place.*

* J. Bourgain, H. Brezis, J. Amer. Math. Soc. 16 (2003) 393–426: Theorem 1; (1.8)–(1.10) and the question, pp. 395–396; (1.16). Strong form for $W^{1,d}$.
* J. Van Schaftingen, *Function spaces between BMO and critical Sobolev spaces*, J. Funct. Anal. 236 (2006): Definition 2.4, Propositions 2.10, 4.3, 4.6, 4.10, 5.1, Theorem 5.3. The spaces $D_k$; $\log(\sum_{i\le l}x_i^2)\in D_k$ iff $k<l$; $VMO\not\subset D_k$. By Proposition 1.2 these are close relatives of the examples in 3.2, 3.4.
* J. Van Schaftingen, *Limiting fractional and Lorentz space estimates of differential forms*, Proc. Amer. Math. Soc. 138 (2010) 235–240 (arXiv:0903.2182), Theorems 1–3, and the survey arXiv:1311.6624 (J. Fixed Point Theory Appl. 2014), Theorem 12, Open Problems 3.1, 3.2 and the text after them: for $\ell=1$ (gradients)
  the estimates for $\dot B^{s}_{n/s,\infty}$ and $\dot W^1L^{n,\infty}$ follow from embeddings of $\dot W^{1,1}$. So for the *classical* critical spaces and for $\dot W^1L^{d,q}$ the weak form is known. The embeddings: Kolyada–Lerner 2005 and Pełczyński–Wojciechowski, quoted as Theorem 1 in arXiv:2110.12480 (Theorem 3.3 of Pełczyński–Wojciechowski, Studia Math. 107 (1993) 61–100).
* N. C. Phuc, M. Torres, Ann. Sc. Norm. Super. Pisa 17 (2017) 385–417 (read: arXiv:1503.06208), Theorem 4.4, Proposition 5.1.
* A. Cohen, R. DeVore, E. Tadmor, *Constructions of bounded solutions of div u = f in critical spaces*, in: Multiscale, Nonlinear and Adaptive Approximation II, Springer 2024, 177–200 (read: arXiv:2405.12703v1), (2.2), Theorems 2.2, 2.5, Remarks 2.4, 2.6, 2.7: $L^{d,\infty}$, the Morrey space $M^d$, positive measures.
* P. Bousquet, P. Mironescu, E. Russ, Math. Z. 274 (2013), Theorem 1.1; P. Bousquet, E. Russ, Y. Wang, P.-L. Yung, J. Funct. Anal. 276 (2019) (read: arXiv:1709.01762v3), Theorems 1.1, 1.2: strong form for $\dot F^{d/p}_{p,q}$, $1<p,q<\infty$. The construction in Section 6 is a version of theirs and of Bourgain–Brezis.
* E. Curcă, *Some Bourgain–Brezis type solutions via complex interpolation*, Ann. Sc. Norm. Super. Pisa Cl. Sci. (2025), DOI 10.2422/2036-2145.202304_002, Theorem 3: the strong form for $\dot B^{d/p}_{p,q}$, $1<p,q<\infty$ (stated there with the remark that the proof is technically the same as for Bousquet–Russ–Wang–Yung). The case $q=\infty$ is stated in his thesis (Lyon 2020, HAL tel-04798064),
  Theorem 5.42 in Remark 5.41(1), $1<p<\infty$, $1<q\le\infty$, on stratified groups, without a written proof.
* A. Cianchi, L. Pick, *Sobolev embeddings into BMO, VMO, and $L_\infty$*, Ark. Mat. 36 (1998) 317–340, Theorem 3.1(ii): on a cube $Q$, $V^1X(Q)\subset BMO(Q)$ if and only if $X(Q)\subset L_{n,\infty}(Q)$; Theorem 6.4(i): $L_n$ is the largest Orlicz space with this property.
* L. Liu, J. Xiao, *Fractional Hardy–Sobolev $L^1$-embedding per capacity-duality*, Appl. Comput. Harmon. Anal. 51 (2021) 17–55 (read: arXiv:1904.03994v2), Theorem 4.4 and Introduction: $\mathcal W=I_s([\mathring H^{s,1}_-]^*)$, $0<s<1$, and $W^{1,n}\subset I_s(L^{n/s,\infty})\subset\mathcal W\subset BMO$. They call this "a solution" of the question of Bourgain and Brezis. It is a description of $\mathcal W$ by duality (compare Proposition 1.1) and does not decide for a
  given $X$ whether $X\subset\mathcal W$. They call it uncertain whether $\mathcal W\ne BMO$; this was known, see 3.2(iii).
* S. Janson, *Characterizations of $H^1$ by singular integral transforms on martingales and $\mathbb R^n$*, Math. Scand. 41 (1977) 140–152, proof of Theorem 5 (p. 150): functions of one variable and averaging over the other variables. A. Uchiyama, Acta Math. 148 (1982) 215–241, Theorem 1 and Remark 1.2 (I did not have this text; I use the quotation in the literature notes of the project, `lit/X2.md`).
* V. Maz'ya, J. Eur. Math. Soc. 12 (2010) (read: arXiv:0808.0414v2), Theorem 3(iii), Proposition 3, and P. Mironescu, C. R. Acad. Sci. Paris 348 (2010) 513–515: the case $\dot H^{d/2}$ (strong form; a special case of the previous item).
* D. Yang, W. Yuan and coauthors: $\dot F^{\alpha,1/2-\alpha/d}_{2,2}=Q_\alpha$ (read in C. Zhuo, W. Sickel, D. Yang, W. Yuan, Canad. Math. Bull. 2017, Introduction, and arXiv:1109.0789).
* W. Yuan, W. Sickel, D. Yang, *The Haar system in Besov-type spaces* (arXiv:1808.09583, Theorem 2.3): the pairing of $B^{s,\tau}_{p,q}$ with the characteristic function of one cube is bounded iff $s>\frac1p-1$, or $s=\frac1p-1$, $q\le1$ (for $\tau\le\frac{n-1}{np}$). With $(-\Delta)^{1/2}F$ in place of $F$ this is the
  threshold of Theorem B for *one* test set. Theorem B says that the threshold is the same for all sets with a bound by the perimeter.
* T. Qian, P. Li, Q. Yang, Nonlinear Anal. 2016 (read: arXiv:1309.2029v2), Theorem 5.10: every $F\in Q_\alpha$ is $f_0+\sum R_jf_j$ with $f_0,f_j\in L^\infty\cap Q_\alpha$. Theorem D says that $f_0$ can be omitted iff $\alpha>\frac12$.
* A. Cohen, W. Dahmen, I. Daubechies, R. DeVore, Rev. Mat. Iberoam. 19 (2003), Theorem 1.3: weak type estimates for the wavelet coefficients of $BV$; the proof of its Theorem 4.5 uses a stopping rule similar to the heavy cubes of Lemma 4.1. (A weighted version: Li–Yang–Yuan–Zhang–Zhao, arXiv:2405.19790.)
* P. Jones' travelling salesman theorem, read as (1.2) in R. Schul (arXiv:math/0602675); Jones' decomposition theorem, read as Theorem 1.3 in J. Krandel, J. London Math. Soc. (arXiv:2208.06740).
* A. Baldi, B. Franchi, P. Pansu, Sci. China Math. 62 (2019) (arXiv:1902.10138): $L^1$ Poincaré inequalities for forms; no statement on intermediate spaces $X$.

*Not refereed or status unknown.*

* E. Curcă, arXiv:2604.23158, Theorem 2: real interpolation of spaces with the strong property. D. Arsénio, arXiv:2609.33876v2, Theorems 1.1, 1.2: $\dot B^{n/p}_{p,q}$, $1\le q\le p\le2$, all form degrees (for $(n-1)$-forms the strong form of $\dot B^{d/p}_{p,q}$ for these $p,q$). Dai–Deng–Shi–Wu–Yang, arXiv:2608.07845:
  $\dot W^{n/p,p}$, all degrees. C. Zhang, arXiv:2610.35882 (see Section 7 and the idea in Section 8). D. Spector, C. B. Stockdale, D. Stolyarov, arXiv:2505.02053, Lemma 1.14 (see 4.2).
* The file `targets/bb-bounded-primitives/CONSTRUCTOR.md` of this project contains $\dot B^{d/p}_{p,q}$, $1<q\le p$.

*Textbook facts used without a new reading:* the Fefferman–Stein vector-valued maximal inequality, Boyd's interpolation theorem, the Littlewood–Paley (Carleson) characterisation of $BMO$, $H^1=VMO^*$, De Giorgi's and Federer–Vol'pert's theorems on sets of finite perimeter and $BV$ functions, the relative isoperimetric inequality.

*New, as far as my search goes:* Section 2 except 2.4(a); 3.2(ii), 3.4(a)–(c), 3.5. In Theorem B: the negative statements (so the threshold $s=\frac1p$, and $Q_\alpha$ for $\alpha\le\frac12$), and the weak form for $\frac1p<s<1$, $s<\frac dp$ (so $Q_\alpha$ for $\alpha>\frac12$); for $B^{1/p}_{p,q}$, $p>1$, $q\le1$; for $F^1_{1,q}$ with $q>2$; and for $s=1<\frac dp$, $p>1$, with $q>2$ ($F$ scale) or $q>\min(p,2)$ ($B$ scale).
[For $s>1$, for $B^1_{1,q}$ with $q\le1$, for $F^1_{1,q}$ with $q\le2$, and for $s=1$, $p>1$ and the other $q$ (among them the Morrey–Sobolev spaces), $(-\Delta)^{1/2}F$ is in the Morrey space $M^d$, and the weak form is Theorem 2.5 of Cohen–DeVore–Tadmor.]
In Theorem C: only the strong form. [(ii)$\Leftrightarrow$(iii): Cianchi–Pick 1998; (iii)$\Rightarrow$(i): Cohen–DeVore–Tadmor.] Theorem D for $s<\frac dp$, for $\dot F^{d/p}_{p,q}$ with $q\in\{1,\infty\}$ (a routine end point of Bousquet–Russ–Wang–Yung), and for $\dot W^1E$, $E\ne L^d$. [$\dot B^{d/p}_{p,q}$, $1<q\le\infty$, is known: Curcă; $q=1$ is trivial.]
Theorem E (without Riesz invariance: Zhang). Theorem F with its Corollary, and Theorem G. [Classical in them: functions in $B^{1/p}_{p,1}$ have traces in $L^p$ on hyperplanes; the contrast between square function and variation of a martingale.] The cut-offs of 6.4 are those of Bousquet–Russ–Wang–Yung, (3.3)–(3.5) and Lemma 4.9; new is that one product is enough, with the bound $|G_k|+\frac14S_k\le1$,
and that they give the range $s>\frac1p$ in the Morrey-type scale.
