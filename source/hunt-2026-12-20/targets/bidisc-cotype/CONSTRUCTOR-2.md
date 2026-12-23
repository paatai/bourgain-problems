# P047, second report: where the logarithm comes from, and strips

Date: 2026-12-22. Written by an AI constructor. **Unrefereed**; checked only by its author. Supplement to `CONSTRUCTOR.md` (frozen version of 13:23 UTC). Used from there: the notation, Lemma 1 (Bourgain–Davis), Lemma 3 (analytic cutoffs), Theorem 3; and the fact that $E=L^1/H^1_0$ has cotype 2 (Bourgain). Proposition 4 is **not** used. New theorems are numbered 4 and 5.

**Verdict: PARTIAL-CLAIM.** Both questions of Bourgain (cotype 2, finite cotype) stay open. New here:

* **Theorem 4 (localisation of the loss).** Let the $f_j$ have densities $\le K\|f_j\|\varpi_x(y)$, where $\varpi_x$, $x\in\mathbb T$, are *arbitrary* densities in $y$ of mass $\le1$ which change with $x$ only on scales $\ge\delta$. Then the $x$-scales finer than $\delta$ cost only a factor $C(1+\log K)$ in the cotype-2 inequality, whatever the dependence of $\varpi_x$ on $x$ is on the coarser scales. The fixed weight of 4.2 in `CONSTRUCTOR.md` is replaced by a weight that moves with $x$.
* **Corollary 4.1 (strips).** For functionals carried by the diagonal strip $\{|x-y|<\delta\}$, by the antidiagonal strip $\{|x+y|<\delta\}$, or by a strip around the graph of an inner function or of its complex conjugate, with densities $\le K\|f_j\|\delta^{-1}$ there, the cotype-2 inequality holds with the constant $C(1+\log K)$, **independent of $\delta$**. There is no bound for the rank of such functionals, and Theorem 2 gives only $C(1+\log K+\log(1/\delta))$. So for this class the loss disappears.
* **Theorem 5.** If $\mathbf E|F(\varepsilon;x,y)|\le V(y)P_{z(y)}(x)$ with $z$ analytic, $|z|<1$, then the cotype-2 inequality holds with an absolute constant (short proof from Theorem 3).
* **Proposition 6.** The loss $\log k$ is real *for the method* of `CONSTRUCTOR.md`: already for one functional ($n=1$) of rank about $k$ the first step (projection in $x$ and passage to the slices) loses the factor $c\log k$.

---

## 1. Statements

$P_\zeta(x)=\frac{1-|\zeta|^2}{|e^{ix}-\zeta|^2}$ is the Poisson kernel of $\zeta\in\mathbb D$. For $0<\delta\le1$ and $g\in H^\infty(\mathbb D^2)$ let $(P_\delta g)(x,y)=g((1-\delta)e^{ix},y)$; this is the convolution in $x$ with the kernel $P_{1-\delta}$, a contraction. All functionals below are given by $L^1$ functions; so they act on $H^\infty(\mathbb D^2)$, with the same norm as on $A(\mathbb D^2)$ (Fejér means). For $\eta\in H^\infty(\mathbb T)$ and a functional $f$ represented by $F$, $\eta f$ is the functional $g\mapsto f(\eta(x)g)$, represented by $\eta(x)F$.

**Definition 3.** Let $0<\delta\le1$, $B\ge1$. A measurable function $\varpi_x(y)\ge0$ on $\mathbb T^2$ is a *$\delta$-regular density* with constant $B$ if $\int\varpi_x(y)dy\le1$ for every $x$, and $\varpi_x(y)\le B\varpi_{x'}(y)$ for all $y$ whenever $|e^{ix}-e^{ix'}|\le\delta$. A functional $f$ is *$K$-dominated by $\varpi$* if it is represented by a function $F$ that vanishes where $\varpi$ vanishes, and
$$\iint|F(x,y)|^2\,\varpi_x(y)^{-1}\,dx\,dy\le K^2\|f\|^2 .\tag{1.1}$$
(This holds if $|F(x,y)|\le K\|f\|\,\varpi_x(y)$.)

**Theorem 4 (localisation).** *There are absolute constants $C,C_0$ with the following property. Let $\varpi$ be a $\delta$-regular density with constant $B$, let $K\ge1$ and let $f_1,\dots,f_n$ be $K$-dominated by $\varpi$. Then there is $\eta\in H^\infty(\mathbb T)$ with $\|\eta\|_\infty\le C_0$ and*
$$\Big(\sum_j\|f_j\|^2\Big)^{1/2}\le C(1+\log B+\log K)\,\mathbf E\Big\|\sum_j\varepsilon_jf_j\Big\|+2\Big(\sum_j\big\|(\eta f_j)\circ P_\delta\big\|^2\Big)^{1/2}.\tag{1.2}$$

The functionals $(\eta f_j)\circ P_\delta$ see only the $x$-scales $\ge\delta$: the coefficient of $\hat g(k,l)$ has a factor $(1-\delta)^k$. Moreover $\mathbf E\|\sum\varepsilon_j(\eta f_j)\circ P_\delta\|\le C_0\mathbf E\|\sum\varepsilon_jf_j\|$. By Lemma 7 below the last term in (1.2) is always $\le C(1+\log\frac1\delta)\,\mathbf E\|\sum\varepsilon_jf_j\|$; for special couplings it can be estimated without loss:

**Corollary 4.1 (strips).** *There is an absolute constant $C$ with the following property. Let $b$ be an inner function with $b(0)=0$, let $\sigma=b$ or $\sigma=\bar b$ on $\mathbb T$ (for instance $\sigma(y)=e^{iy}$ or $\sigma(y)=e^{-iy}$), $0<\delta\le1$, $K\ge1$. Let $f_1,\dots,f_n$ be represented by functions $F_j$ with*
$$F_j(x,y)=0\ \text{ if }\ |e^{ix}-\sigma(y)|\ge\delta,\qquad\Big(\delta\iint|F_j|^2\,dx\,dy\Big)^{1/2}\le K\|f_j\| .\tag{1.3}$$
*Then* $\big(\sum_j\|f_j\|^2\big)^{1/2}\le C(1+\log K)\,\mathbf E\big\|\sum_j\varepsilon_jf_j\big\|_{A(\mathbb D^2)^*}$. *In particular, if $\|f_j\|\ge1$ and $\mathbf E\|\sum\varepsilon_jf_j\|\le C_1$, then $n\le C\,C_1^2(1+\log K)^2$ for every $\delta$.*

(1.3) holds, with $CK$ in place of $K$, if $|F_j(x,y)|\le K\|f_j\|\,\delta^{-1}1_{\{|e^{ix}-\sigma(y)|<\delta\}}$.

**Theorem 5 (majorants with an analytic pole).** *Let $z\in H^\infty(\mathbb T)$, $\|z\|_\infty<1$, $0\le V\in L^1(\mathbb T)$. For $\varepsilon\in\{-1,1\}^n$ let $F(\varepsilon)\in L^1(\mathbb T^2)$ represent $\sum_j\varepsilon_jf_j$, and suppose*
$$\mathbf E|F(\varepsilon;x,y)|\le V(y)\,P_{z(y)}(x)\qquad\text{a.e.}\tag{1.4}$$
*Then $(\sum_j\|f_j\|^2)^{1/2}\le C\int V$ with an absolute constant $C$ (independent of $z$).*

For $z=0$ the majorant is the product density $1\otimes V$; for $z=(1-\delta)b$ it is $V(y)$ times a density of width $\delta$ around the graph of $b$. In Theorem 5 the hypothesis is on the liftings $F(\varepsilon)$, in Theorem 4 and Corollary 4.1 only on the single $f_j$.

**Proposition 6 (the loss is real for the method).** *Let $0<\delta\le\frac12$, $\varrho=1-\delta$, $N\ge\delta^{-2}$, $F(x,y)=P_{\varrho e^{iy}}(x)e^{-iNy}$, and let $f$ be the functional represented by $F$. Then $\|f\|_*=\|F\|_1=1$ and $\int|F(x,y)|dy=1$ for all $x$, but*
$$\|(R_-^xF)(x,\cdot)\|_E\ \ge\ c\log(1/\delta)\qquad\text{for every }x .$$

In Section 4 of `CONSTRUCTOR.md` take $n=1$, $f_1=f$ and the lifting $F(\varepsilon)=\varepsilon_1F$. Then $U_0\equiv1$, $\Psi$ is constant, $c_1^x=(R_-^xF)(x,\cdot)$, and the inequality $\|f\|\le\int\|c_1^x\|_E\,dx$, which is the basis of the method, loses the factor $c\log(1/\delta)$. Here $f(g)=\sum_{k+l=N}\varrho^k\hat g(k,l)$; up to an error of norm $\le\sum_{k\ge k_0}\varrho^k=\varrho^{k_0}/\delta$ this is a functional of rank $\le k_0$, so $k_0\approx2\delta^{-1}\log(1/\delta)$ and $\log k_0\approx\log(1/\delta)$.

*Proof of Proposition 6.* $\|F\|_1=1$ is clear, and $g(x,y)=e^{iNy}$ gives $f(g)=1$. We have $R_-P_{\varrho e^{iy}}(x)=\sum_{l\ge0}\varrho^le^{-il(x-y)}=(1-\varrho e^{i(y-x)})^{-1}$. Let $G\in L^\infty$, $\|G\|_\infty\le1$, have its spectrum in $[-N,\infty)$. Then $g(y)=e^{iNy}G(y-x)$ belongs to the unit ball of $H^\infty$ and, with $\phi(s)=(1-\varrho e^{is})^{-1}$, $\int(R_-^xF)(x,y)g(y)dy=\int\phi G\,ds$. Let $G=\frac13\,\overline{\operatorname{sgn}\phi}*\mathcal V$, where $\mathcal V$ is an even de la Vallée-Poussin kernel with $\|\mathcal V\|_1\le3$, $\hat{\mathcal V}=1$ on $[-\frac N2,\frac N2]$, $0\le\hat{\mathcal V}\le1$, $\hat{\mathcal V}=0$ outside $[-N,N]$. As $\int\phi G=\frac13\int\overline{\operatorname{sgn}\phi}\,(\phi*\mathcal V)$ and $\|\phi-\phi*\mathcal V\|_\infty\le\sum_{l>N/2}\varrho^l\le\delta^{-1}e^{-\delta N/2}\le\delta^{-1}e^{-1/(2\delta)}\le C$, we get $\|(R^x_-F)(x,\cdot)\|_E\ge\frac13\int|\phi|-C\ge c_1\log(1/\delta)-C$. The choice $g(y)=e^{iNy}$ gives the lower bound $\int\phi=1$. Together these give the claim for all $\delta\le\frac12$. $\square$

---

## 2. Two lemmas

**Lemma 6.** *There is an absolute constant $C$ with the following property. Let $w=|G_{g_0}|^2$ be a weight as in Lemma 3, $H\ge1$, $1-q=\frac1{8(1+\log H)}$. Let $a,c\in L^1(\mathbb T)$, $a-c\in H^1_0$ and $(\int|c|^2w^{-1}dy)^{1/2}\le H\|c\|_E$. Then $\|c\|_E\le C\big(\int|a|^qw^{1-q}dy\big)^{1/q}$.*

*Proof.* Let $\|c\|_E=1$ and $\sigma=\int|a|^qw^{1-q}$; assume $\sigma\le1$. Take $\psi\in H^\infty$, $\|\psi\|_\infty\le1$, $\int c\psi=1$. For $T\ge1$ let $\tau$ (the $\rho$ of Lemma 3) and $Z$ be given by Lemma 3 for $w$, $X=|a|/w$ and the height $T$. Since $q\ge\frac78$,
$$\int Z^{7/4}w\le C\int_{\{X>T\}}(X/T)^{7/8}w\le C\int(X/T)^qw=CT^{-q}\sigma\le CT^{-7/8}.$$
Because $c-a\in H^1_0$ and $\psi\tau\in H^\infty$, $1=\int c\psi=\int a\psi\tau+\int c\psi(1-\tau)$. Here
$$\Big|\int a\psi\tau\Big|\le C\int\min(|a|,Tw)\le CT^{1-q}\sigma,\qquad\Big|\int c\psi(1-\tau)\Big|\le H\Big(\int|1-\tau|^2w\Big)^{1/2}\le CH\Big(\int Z^{7/4}w\Big)^{1/2}\le C_1HT^{-7/16}.$$
For $T=(2C_1H)^{16/7}$ the last quantity is $\le\frac12$, so $\sigma\ge cT^{-(1-q)}=c(2C_1H)^{-\frac{16}7(1-q)}\ge c'$ and $\sigma^{1/q}\ge c''$. $\square$

(This lemma and Step 5 below follow the referee's text on the case of one common summing space. They are simpler than the use of Proposition 4, which is needed when the reference densities depend on $j$.)

**Lemma 7 (one scale costs a constant).** *There is an absolute constant $C$ with the following property. Let $\kappa\in H^1(\mathbb T)$ and $(Tg)(x,y)=\int\kappa(t)g(x-t,y)\,dt$. Then $\big(\sum_j\|f_j\circ T\|^2\big)^{1/2}\le C\|\kappa\|_1\,\mathbf E\big\|\sum_j\varepsilon_jf_j\big\|$ for all functionals $f_1,\dots,f_n$ represented by $L^1$ functions $F_j$.*

*Proof.* Let $M=\mathbf E\|\sum\varepsilon_jf_j\|>0$ and let $F(\varepsilon)\in L^1$ represent $\sum\varepsilon_jf_j$ with $\mathbf E\|F(\varepsilon)\|_1\le2M$. If $F$ represents $f$, then $F'(x,y)=\int\kappa(t)F(x+t,y)dt$ represents $f\circ T$, and $F'$ has only $x$-frequencies $\le0$. Let $h=F(\varepsilon)-\sum\varepsilon_jF_j\in\mathcal Z$. For $l\ge0$ the function $\int h(x,y)e^{ily}dy$ of $x$ has only frequencies $\ge1$; so $\int h'(x,y)e^{ily}dy=0$ for a.e. $x$. Thus $F'(\varepsilon)(x,\cdot)-\sum\varepsilon_jF_j'(x,\cdot)\in H^1_0$ for a.e. $x$, and the cotype 2 of $E$ and Minkowski's inequality give
$$2\|\kappa\|_1M\ge\int\mathbf E\Big\|\sum\varepsilon_jF_j'(x,\cdot)\Big\|_Edx\ge c\int\Big(\sum\|F_j'(x,\cdot)\|_E^2\Big)^{1/2}dx\ge c\Big(\sum\Big(\int\|F_j'(x,\cdot)\|_Edx\Big)^2\Big)^{1/2}\ge c\Big(\sum\|f_j\circ T\|^2\Big)^{1/2}.\ \square$$

(This is the referee's remark on functionals of bounded degree, in a slightly more general form.) *Examples.* (a) $T=P_\delta-P_{2\delta}$, $2\delta\le1$: on $H^\infty(\mathbb D^2)$ this is given by $\kappa(x)=\frac1{1-(1-\delta)e^{ix}}-\frac1{1-(1-2\delta)e^{ix}}=\frac{\delta e^{ix}}{(1-(1-\delta)e^{ix})(1-(1-2\delta)e^{ix})}$, and $\|\kappa\|_1\le C$. (b) $T=P_\delta-P_1$, $\frac12\le\delta\le1$: $\kappa(x)=\frac{(1-\delta)e^{ix}}{1-(1-\delta)e^{ix}}$, $|\kappa|\le1$. (c) $(P_1g)(x,y)=g(0,y)$. If $m_j(y)=\int F_j(x,y)dx$, then $f_j\circ P_1(g)=\int m_j(y)g(0,y)dy$, so $\|\sum\theta_jf_j\circ P_1\|=\|\sum\theta_jm_j\|_E$ for all scalars, and the cotype 2 of $E$ gives $(\sum\|f_j\circ P_1\|^2)^{1/2}\le C\,\mathbf E\|\sum\varepsilon_jf_j\|$. By (a)–(c) and the triangle inequality,
$$\Big(\sum_j\|f_j\circ(P_\delta-P_{2^i\delta})\|^2\Big)^{1/2}\le C\,i\,M\ \ (2^i\delta\le1),\qquad\Big(\sum_j\|f_j\circ P_\delta\|^2\Big)^{1/2}\le C\Big(1+\log\frac1\delta\Big)M .\tag{2.1}$$

---

## 3. Proof of Theorem 4

**3.0. Notation and reductions.** We may assume $f_j\ne0$. $\Lambda=(\sum\|f_j\|^2)^{1/2}$, $M=\mathbf E\|\sum\varepsilon_jf_j\|>0$. Replacing $F_j$ by $F_j1_{\{|F_j|\le R\}}$, $R$ large, changes all $f_j$ and all $(\eta f_j)\circ P_\delta$, $\|\eta\|_\infty\le C_0$, by an amount in norm that is as small as we please; so we may assume that the $F_j$ are bounded (with $2K$ in place of $K$). Let $\varrho=1-\delta$ and $|s|_*=|e^{is}-1|$. Divide $\mathbb T$ into $\lceil1/\delta\rceil$ arcs of equal normalised length $|I|\in[\delta/2,\delta]$; $\mathcal D$ is the set of these arcs. For $I,J\in\mathcal D$ let $r_{IJ}=1+(\text{distance of }I\text{ and }J\text{ in the cyclic order})$; $3I$ is the union of the $J$ with $r_{IJ}\le2$. Then
$$\sum_{J\in\mathcal D}r_{IJ}^{-s}\le\frac C{s-1}\ (1<s\le3);\qquad|x-t|_*\ge c\,\delta\,r_{IJ}\ \text{ for }x\in I,\ t\in J\not\subset3I;\qquad|x-t|_*\le C\delta\ \text{ for }x,t\in3I .$$
A function $\kappa\ge0$ on $\mathbb T$ is called *regular* if $\kappa(x)\le100\,\kappa(x')$ for $x,x'$ in the same arc of $\mathcal D$. For example $P_\zeta(x)$, $|\zeta|\le1-\delta$, and $\delta(\delta+|x-t|_*)^{-2}$ are regular functions of $x$.

*Lifting.* For $P\in L^1(\mathbb T^2)$ the norm of the functional represented by $P$ is $\inf\{\|P+h\|_1:h\in\mathcal Z\}$ (Hahn–Banach in $L^1$; the annihilator of $\mathcal Z$ in $L^\infty$ is $H^\infty(\mathbb D^2)$), and trigonometric polynomials are dense in $\mathcal Z$ (Fejér means). So there are trigonometric polynomials $Z(\varepsilon)\in\mathcal Z$ such that
$$F(\varepsilon):=\sum_j\varepsilon_jF_j+Z(\varepsilon)\quad\text{satisfies}\quad\mathbf E\|F(\varepsilon)\|_1\le2M .$$
All functions $F(\varepsilon)$, $F_j$ are bounded.

**Step 1 (the outer function $\Psi$).** Let $u(x)=\mathbf E\int|F(\varepsilon;x,y)|dy$, so $\int u\le2M$, and $U(x)=M+\int\delta^{-1}(1+\delta^{-1}|x-t|_*)^{-2}u(t)\,dt$. Then $\int U\le CM$; $U(x)\le CU(x')$ for $x,x'\in3I$, $I\in\mathcal D$; and $U\ge c\delta^{-1}\int_Iu$ on $I$. Let $\Psi$ be the outer function with $|\Psi|=1+u/U$ on $\mathbb T$. As $u$ is bounded and $U\ge M$, $\Psi^{s}\in H^\infty$ for all real $s$. We have $|\Psi|\ge1$, $|\Psi|\ge u/U$, and $\int_I|\Psi|\le|I|+C\delta\le C|I|$ for $I\in\mathcal D$. Therefore
$$\int\kappa|\Psi|\,dx\le C\int\kappa\,dx\qquad\text{for every regular }\kappa,\tag{3.1}$$
in particular $\int|\Psi|\le C$. As $\Psi$ is outer, (3.1) with $\kappa=P_\zeta$ gives
$$1\le|\Psi(\zeta)|=\exp\int P_\zeta\log|\Psi|\le\int P_\zeta|\Psi|\le C\qquad(|\zeta|\le1-\delta).\tag{3.2}$$
Let $\eta(x)=\Psi^{1/2}(\varrho e^{ix})\,\Psi^{-1/2}(e^{ix})$. Then $\eta\in H^\infty$, and $\|\eta\|_\infty\le C_0$ with an absolute constant $C_0$.

**Step 2 (the operator $\mathcal R$).** On functions of $x$ let $P_\delta$ also denote the convolution with the (even) Poisson kernel $P_{1-\delta}$; it has the multiplier $\varrho^{|k|}$. For bounded $F$ put
$$\mathcal RF=\Psi^{1/2}(x)\,(1-P_\delta)R_-^x\big(\Psi^{-1/2}F\big)\in L^2(\mathbb T^2).$$
*(i) If $F$ represents $f$, then $\mathcal RF$ represents $f-(\eta f)\circ P_\delta$.* Indeed $1-(1-P_\delta)R_-=(1-P_\delta)(1-R_-)+P_\delta$. The $x$-sections of $\Psi^{1/2}(1-P_\delta)(1-R_-^x)(\Psi^{-1/2}F)$ are in $\Psi^{1/2}H^2_0\subset H^2_0$, so this function vanishes as a functional, and for $g\in A(\mathbb D^2)$
$$\iint Fg-\iint(\mathcal RF)g=\iint\Psi^{1/2}P_\delta(\Psi^{-1/2}F)\,g=\iint\Psi^{-1/2}F\,P_\delta(\Psi^{1/2}g)=\iint F\,\eta\,P_\delta g ,$$
because $P_\delta(\Psi^{1/2}g)(x,y)=\Psi^{1/2}(\varrho e^{ix})g(\varrho e^{ix},y)$.

*(ii)* Let $a(\varepsilon)=\mathcal RF(\varepsilon)$, $c_j^x=(\mathcal RF_j)(x,\cdot)$. *For a.e. $x$*
$$a(\varepsilon)(x,\cdot)-\sum_j\varepsilon_jc_j^x\in H^1_0(dy),\qquad\text{and}\qquad\big\|f_j-(\eta f_j)\circ P_\delta\big\|\le\int\|c_j^x\|_E\,dx .\tag{3.3}$$
The difference is $(\mathcal RZ(\varepsilon))(x,\cdot)$. If $Z(\varepsilon)=\sum_nh_n(x)e^{iny}$, then for $n\le0$ the function $h_n$ has only frequencies $\ge1$, so $R_-(\Psi^{-1/2}h_n)=0$ and $\mathcal RZ(\varepsilon)=\sum_{n\ge1}(\dots)e^{iny}$. The second claim follows from (i).

*(iii) The kernel.* $R_-$ has the kernel $k(s)=(1-e^{-is})^{-1}$, $P_\delta R_-$ has the kernel $(1-\varrho e^{-is})^{-1}$, which is bounded by $\delta^{-1}$, and $(1-P_\delta)R_-$ has the kernel
$$k^{(\delta)}(s)=\frac1{1-e^{-is}}-\frac1{1-\varrho e^{-is}}=\frac{\delta e^{-is}}{(1-e^{-is})(1-\varrho e^{-is})},\qquad|k^{(\delta)}(s)|\le\frac{3\delta}{|s|_*(\delta+|s|_*)} ,\tag{3.4}$$
since $|1-\varrho e^{-is}|\ge\max(\delta,|s|_*-\delta)\ge\frac13(\delta+|s|_*)$. **The decay $\delta/|s|_*^2$ is what makes a moving weight possible.**

**Step 3 (the weight that moves with $x$).** Let $x_J$ be the centre of $J\in\mathcal D$ and $\varpi_J=\varpi_{x_J}$. By regularity (at most four steps of size $\delta$) $B^{-4}\varpi_J\le\varpi_x\le B^4\varpi_J$ for $x\in J$. For $I\in\mathcal D$ put
$$v_I(y)=1+\sum_{J\in\mathcal D}r_{IJ}^{-3/2}\varpi_J(y),\qquad w_I=|G_{g_I}|^2\ \text{ with }\ g_I=v_I^{1/2}$$
($G_g$ as in 2.3 of `CONSTRUCTOR.md`). Then $w_I\ge v_I\ge1$, $1\le\int w_I\le2\int v_I\le C$, and Lemmas 3 and 6 apply to $w_I$. For $x\in I$ let $w_x=w_I$.

**Step 4 (size of the $c_j^x$).** Let $\mathfrak K(x)=\big(\sum_j\int|c_j^x(y)|^2w_x(y)^{-1}dy\big)^{1/2}$. **Claim:**
$$\int\mathfrak K(x)\,dx\le CB^2K\Lambda .\tag{3.5}$$
*Proof.* Fix $j$ and $y$. Let $\mu(t)=\Psi^{-1/2}(t)F_j(t,y)$, so $|\mu|\le|F_j(\cdot,y)|$, and $A_J^2=\int_J|F_j(t,y)|^2\varpi_t(y)^{-1}dt$, so $\int_J|\mu|^2\le B^4\varpi_J(y)A_J^2$. For $x\in I$ write $c_j^x(y)=\Psi^{1/2}(x)[\alpha(x)+\beta(x)]$ with
$$\alpha=(1-P_\delta)R_-(\mu1_{3I}),\qquad\beta(x)=\int_{\mathbb T\setminus3I}k^{(\delta)}(x-t)\mu(t)\,dt .$$
$(1-P_\delta)R_-$ is a contraction of $L^2$, and $w_I\ge v_I\ge c\,\varpi_J$ for $J\subset3I$. Hence $\int_I|\alpha|^2w_I^{-1}dx\le w_I(y)^{-1}\sum_{J\subset3I}B^4\varpi_JA_J^2\le CB^4\sum_{J\subset3I}A_J^2$. By (3.4), for $x\in I$,
$$|\beta(x)|\le C\sum_Jr_{IJ}^{-2}\,\delta^{-1}\int_J|\mu|\le CB^2\delta^{-1/2}\sum_Jr_{IJ}^{-2}\varpi_J^{1/2}A_J\le CB^2\delta^{-1/2}\Big(\sum_Jr_{IJ}^{-3/2}\varpi_J\Big)^{1/2}\Big(\sum_Jr_{IJ}^{-5/2}A_J^2\Big)^{1/2},$$
so $|\beta(x)|^2w_I^{-1}\le CB^4\delta^{-1}\sum_Jr_{IJ}^{-5/2}A_J^2$. Integrate over $I$ (of length $\le\delta$), sum over $I$, and integrate in $y$:
$$\iint|\Psi(x)|^{-1}|c_j^x(y)|^2w_x(y)^{-1}dy\,dx\le CB^4\int\sum_JA_J^2\,dy=CB^4\iint|F_j|^2\varpi^{-1}\le CB^4K^2\|f_j\|^2 .$$
Sum over $j$: $\int|\Psi|^{-1}\mathfrak K^2\le CB^4K^2\Lambda^2$. Finally $\int\mathfrak K\le(\int|\Psi|)^{1/2}(\int|\Psi|^{-1}\mathfrak K^2)^{1/2}$. $\square$

**Step 5 (the inequality for fixed $x$).** Let $H\ge1$, $1-q=\frac1{8(1+\log H)}$ and $\mathcal S(x)=\big(\mathbf E\int|a(\varepsilon)(x,y)|^qw_x(y)^{1-q}dy\big)^{1/q}$. **Claim:** for a.e. $x$
$$\Big(\sum_j\|c_j^x\|_E^2\Big)^{1/2}\le C\,\mathcal S(x)+\frac CH\,\mathfrak K(x).\tag{3.6}$$
*Proof.* Fix $x$ outside a null set, and let $c_\varepsilon=\sum\varepsilon_jc_j^x$, $a_\varepsilon=a(\varepsilon)(x,\cdot)$, $N_\varepsilon=\|c_\varepsilon\|_E$, $L_\varepsilon=(\int|c_\varepsilon|^2w_x^{-1})^{1/2}$. If $L_\varepsilon\le HN_\varepsilon$, then (3.3) and Lemma 6 give $N_\varepsilon^q\le C\int|a_\varepsilon|^qw_x^{1-q}$; otherwise $N_\varepsilon<L_\varepsilon/H$. So in all cases $N_\varepsilon^q\le C\int|a_\varepsilon|^qw_x^{1-q}+(L_\varepsilon/H)^q$. Take the mean over $\varepsilon$; $\mathbf EL_\varepsilon^q\le(\mathbf EL_\varepsilon^2)^{q/2}=\mathfrak K(x)^q$. Hence $(\mathbf EN_\varepsilon^q)^{1/q}\le C(\mathcal S(x)+\mathfrak K(x)/H)$. By Kahane's inequality ($q\ge\frac78$) and the cotype 2 of $E$ the left side is $\ge c(\sum\|c_j^x\|_E^2)^{1/2}$. $\square$

**Step 6 (the integral of $\mathcal S$).** **Claim:** for $\frac12\le q<1$
$$\int\mathcal S(x)\,dx\le\frac C{1-q}\,M .\tag{3.7}$$
*Proof.* Let $\mu(t)=\mu_{\varepsilon,y}(t)=\Psi^{-1/2}(t)F(\varepsilon;t,y)$. For $x\in I\in\mathcal D$ write $a(\varepsilon)=a_1+a_2$ with $a_1=\Psi^{1/2}(x)R_-(\mu1_{3I})(x)$ and
$$a_2=\Psi^{1/2}(x)\Big[\int_{\mathbb T\setminus3I}k^{(\delta)}(x-t)\mu(t)dt-\int_{3I}\frac{\mu(t)\,dt}{1-\varrho e^{-i(x-t)}}\Big],\qquad|a_2|\le C|\Psi(x)|^{1/2}\int\frac{\delta}{(\delta+|x-t|_*)^2}|F(\varepsilon;t,y)|\,dt ,$$
by (3.4) and (iii). Let $\mathcal S_i$ be defined like $\mathcal S$ with $a_i$; $\mathcal S\le2(\mathcal S_1+\mathcal S_2)$.

*$\mathcal S_2$.* By Hölder's inequality $\mathcal S_2(x)\le(\int w_x)^{(1-q)/q}\,\mathbf E\int|a_2|dy\le C|\Psi(x)|^{1/2}\int\delta(\delta+|x-t|_*)^{-2}u(t)dt$. Integrate in $x$ and use $|\Psi|^{1/2}\le|\Psi|$ and (3.1): $\int\mathcal S_2\le C\int u\le CM$.

*$\mathcal S_1$.* On $I$ the weight is $w_I$. Let $W_I=\int w_I\in[1,C]$. Apply Lemma 1 with $P=2$, $X_\sigma=\mathbb C$, $S=\{\pm1\}^n\times\mathbb T$, $m=\mathbf P\otimes W_I^{-1}w_Idy$ to the bounded function $\hat F(t;\varepsilon,y)=1_{3I}(t)\Psi^{-1/2}(t)F(\varepsilon;t,y)/w_I(y)$. As in the proof of (4.3) in `CONSTRUCTOR.md` this gives
$$\int_I|\Psi|^{-1}\mathcal S_1^2dx\le\Big(\frac C{1-q}\Big)^2\int_{3I}|\Psi|^{-1}u^2dx\le\Big(\frac C{1-q}\Big)^2\int_{3I}Uu\,dx,$$
because $|\Psi|\ge u/U$. Since $\int_I|\Psi|\le C\delta$ and $\delta\sup_{3I}U\le C\int_IU$,
$$\int_I\mathcal S_1\le\Big(\int_I|\Psi|\Big)^{1/2}\Big(\int_I|\Psi|^{-1}\mathcal S_1^2\Big)^{1/2}\le\frac C{1-q}\Big(\delta\,\sup_{3I}U\int_{3I}u\Big)^{1/2}\le\frac C{1-q}\Big(\int_IU+\int_{3I}u\Big),$$
and the sum over $I\in\mathcal D$ is $\le\frac C{1-q}M$. $\square$

**Step 7 (end).** By (3.3), Minkowski's inequality, (3.6), (3.7) and (3.5)
$$\Big(\sum_j\big\|f_j-(\eta f_j)\circ P_\delta\big\|^2\Big)^{1/2}\le\int\Big(\sum_j\|c_j^x\|_E^2\Big)^{1/2}dx\le C(1+\log H)M+\frac{C_2B^2K}H\Lambda .$$
Choose $H=\max(1,2C_2B^2K)$. Since $\Lambda<\infty$, the triangle inequality gives $\frac12\Lambda\le C(1+\log B+\log K)M+(\sum\|(\eta f_j)\circ P_\delta\|^2)^{1/2}$. $\blacksquare$

---

## 4. Proof of Corollary 4.1

**4.0. Reduction.** As $b$ is inner and $b(0)=0$, the maps $b,\bar b$ preserve the normalised measure of $\mathbb T$ (Löwner's lemma). Hence, with a suitable absolute constant $c_1>0$,
$$\varpi_x(y)=c_1\delta^{-1}\big(1+\delta^{-1}|e^{ix}-\sigma(y)|\big)^{-2}$$
is a $\delta$-regular density with constant $B=4$, and by (1.3) the $f_j$ are $CK$-dominated by $\varpi$. Moreover $\|F_j\|_1\le(\iint|F_j|^2\varpi^{-1})^{1/2}(\iint\varpi)^{1/2}\le CK\|f_j\|$. With $\eta$ from Theorem 4 let $f_j'=\eta f_j$; it is represented by $F'_j=\eta(x)F_j$, which vanishes for $|e^{ix}-\sigma(y)|\ge\delta$, and
$$\|F'_j\|_1\le CK\|f_j\|,\qquad\mathbf E\Big\|\sum_j\varepsilon_jf_j'\Big\|\le C_0M .\tag{4.1}$$
By (1.2) it suffices to show, for a suitable absolute constant $C_3$ which is chosen at the end,
$$\Big(\sum_j\|f_j'\circ P_\delta\|^2\Big)^{1/2}\le C(1+\log K+\log C_3)M+\frac C{C_3}\Lambda ,\tag{4.2}$$
where $C$ does not depend on $C_3$. Let $L$ be the largest power of $2$ with $L\le C_3K$ and $L\delta\le1$. By (2.1) and (4.1) the family $f_j'\circ(P_\delta-P_{L\delta})$ contributes at most $C(1+\log K+\log C_3)M$. If $L\delta>\frac12$, then by (2.1) (with $L\delta$ in place of $\delta$) the family $f_j'\circ P_{L\delta}$ contributes at most $CM$, and (4.2) is proved. Let $L\delta\le\frac12$ from now on; then $2L>C_3K$.

**4.1. Passage to the graph.** Let $z(y)=(1-L\delta)\sigma(y)$, $m_j(y)=\int F_j'(t,y)dt$ and $\tilde f_j(g)=\int m_j(y)\,g(z(y),y)\,dy$, $g\in A(\mathbb D^2)$. If $\|g\|_\infty\le1$, then $|\partial_\zeta g(\zeta,y)|\le(1-|\zeta|)^{-1}$, so for $|e^{it}-\sigma(y)|<\delta$ we have $|g((1-L\delta)e^{it},y)-g(z(y),y)|\le\delta/(L\delta)=1/L$. Therefore
$$\big\|f_j'\circ P_{L\delta}-\tilde f_j\big\|\le L^{-1}\|F_j'\|_1\le\frac{CK}L\|f_j\|\le\frac C{C_3}\|f_j\| .\tag{4.3}$$

**4.2. The case $\sigma=b$.** Here $z\in H^\infty(\mathbb T)$, so $g\mapsto Sg$, $(Sg)(x,y)=g(z(y),y)$, is a contraction from $A(\mathbb D^2)$ into $\{\theta(y):\theta\in H^\infty(\mathbb T)\}$. Hence $\tilde f_j=f_j'\circ S$, and $\|\sum\theta_j\tilde f_j\|=\|\sum\theta_jm_j\|_E$ for all scalars $\theta_j$ ("$\ge$" by taking $g$ independent of $x$). The cotype 2 of $E$ gives $(\sum\|\tilde f_j\|^2)^{1/2}\le C\,\mathbf E\|\sum\varepsilon_jf_j'\circ S\|\le CM$. Together with (4.3) this proves (4.2).

**4.3. The case $\sigma=\bar b$.** Now $g(z(y),y)$ is not analytic in $y$. Let $N=\lceil1/(L\delta)\rceil$, so $1\le NL\delta\le2$.

*Low frequencies.* For $\theta\in A(\mathbb D)$, $\|\theta\|_\infty\le1$, use the test function $e^{iNx}\theta(y)$: as $e^{iNt}=(e^{it}b(y))^N\,\bar b(y)^N$,
$$\Big(\sum\varepsilon_jf_j'\Big)(e^{iNx}\theta)=\int\sum\varepsilon_j\,\bar b^N m_j'\,\theta\,dy,\qquad m_j'(y)=\int F_j'(t,y)\,(e^{it}b(y))^N\,dt .$$
So $\mathbf E\|\sum\varepsilon_j\bar b^Nm_j'\|_E\le C_0M$, and the cotype 2 of $E$ gives $(\sum\|\bar b^Nm_j'\|_E^2)^{1/2}\le CM$. If $|e^{it}-\bar b(y)|<\delta$, then $|(e^{it}b(y))^N-1|\le N\delta\le2/L$, hence $\|m_j-m_j'\|_1\le\frac2L\|F_j'\|_1\le\frac C{C_3}\|f_j\|$. We get
$$\Big(\sum_j\|\bar b^Nm_j\|_E^2\Big)^{1/2}\le CM+\frac C{C_3}\Lambda .\tag{4.4}$$
For $N'\ge1$ let $V_{N'}$ be the operator on $A(\mathbb D^2)$ with the multiplier $v_{N'}(k)=\min(1,2(1-k/N')_+)$, $k\ge0$, in the variable $x$ (de la Vallée-Poussin kernel; the norm is $\le3$). If $\|g\|_\infty\le1$ and $V_Ng=\sum_{0\le k<N}e^{ikx}g_k(y)$, then
$$b(y)^N(V_Ng)(z(y),y)=\sum_{0\le k<N}(1-L\delta)^k\,b(y)^{N-k}g_k(y)\in H^\infty,\qquad\text{with sup-norm}\le3 .$$
So $|\tilde f_j(V_Ng)|=|\int\bar b^Nm_j\cdot b^N(V_Ng)(z(y),y)dy|\le3\|\bar b^Nm_j\|_E$, and with (4.3), (4.4)
$$\Big(\sum_j\|f_j'\circ P_{L\delta}\circ V_N\|^2\Big)^{1/2}\le CM+\frac C{C_3}\Lambda .\tag{4.5}$$

*High frequencies.* $1-V_N=\sum_{i\ge0}(V_{2^{i+1}N}-V_{2^iN})$ on $A(\mathbb D^2)$. Let $T_i=P_{L\delta}\circ(V_{2^{i+1}N}-V_{2^iN})$. It has the multiplier $(1-L\delta)^k\tau_i(k)$, where $\tau_i$ is piecewise linear, supported in $[2^{i-1}N,2^{i+1}N]$, with $0\le\tau_i\le1$ and slopes $\le C(2^iN)^{-1}$. So $T_i$ is of the form considered in Lemma 7 with some $\kappa=\kappa_i$: the multiplier $m$ satisfies $0\le m\le1$ and $|m(k)-m(k-1)|\le C(2^iN)^{-1}$ (for $k\ge2^{i-1}N$ we have $L\delta(1-L\delta)^{k-1}\le Ck^{-1}$), hence $\|\kappa\|_1\le C\|\kappa\|_2^{1/2}\|(1-e^{ix})\kappa\|_2^{1/2}\le C$. Therefore
$$\Big(\sum_j\|f_j'\circ T_i\|^2\Big)^{1/2}\le CM\qquad(i\ge0).\tag{4.6}$$
On the other hand, if $\|g\|_\infty\le1$, then $g_i=(V_{2^{i+1}N}-V_{2^iN})g$ has only $x$-frequencies $\ge2^{i-1}N$ and $\|g_i\|_\infty\le6$; by the maximum principle for $\zeta\mapsto\zeta^{-\lceil2^{i-1}N\rceil}g_i(\zeta,y)$, $\|P_{L\delta}g_i\|_\infty\le6(1-L\delta)^{2^{i-1}N}\le6e^{-2^{i-1}}$. So
$$\|f_j'\circ T_i\|\le6e^{-2^{i-1}}\|F_j'\|_1\le CKe^{-2^{i-1}}\|f_j\| .\tag{4.7}$$
Let $i_0\ge1$ be the smallest integer with $e^{-2^{i_0-1}}\le(C_3K)^{-1}$. Then $i_0\le C(1+\log(1+\log(C_3K)))$. Use (4.6) for $i<i_0$ and (4.7) for $i\ge i_0$:
$$\Big(\sum_j\|f_j'\circ P_{L\delta}\circ(1-V_N)\|^2\Big)^{1/2}\le Ci_0M+\sum_{i\ge i_0}CKe^{-2^{i-1}}\Lambda\le C(1+\log K+\log C_3)M+\frac C{C_3}\Lambda .$$
With (4.5) this proves (4.2).

**4.4. End.** By (1.2), $\Lambda\le C(1+\log K)M+2\cdot[\text{right side of (4.2)}]$. Choose the absolute constant $C_3$ such that $2C/C_3\le\frac12$. As $\Lambda<\infty$, $\Lambda\le C(1+\log K)M$. If $\|f_j\|\ge1$ and $M\le C_1$, then $\sqrt n\le\Lambda\le C(1+\log K)C_1$. $\blacksquare$

---

## 5. Proof of Theorem 5

**Reduction to bounded $V$.** $F_j=\mathbf E\varepsilon_jF(\varepsilon)$ represents $f_j$, and $F(\varepsilon)-\sum\varepsilon_jF_j\in\mathcal Z$. Note that $h\varphi\in\mathcal Z$ for $h\in\mathcal Z$, $\varphi\in H^\infty(\mathbb D^2)$ (a subsequence of the Fejér means of $\varphi$ converges boundedly a.e.). Let $\eta>0$, $R>\eta$ and let $\Theta(y)$ be outer with $|\Theta|=\min(1,R/(V+\eta))$, $\Theta(0)>0$. Then $F(\varepsilon)\Theta$ represents $\sum\varepsilon_jf_j^\Theta$, $f_j^\Theta(g)=\iint F_j\Theta g$, and $\mathbf E|F(\varepsilon)\Theta|\le\min(V+\eta,R)P_z$. For $R\to\infty$, $\log|\Theta|\to0$ in $L^1$, so $\Theta\to1$ in measure (Kolmogorov) and $\|f_j-f_j^\Theta\|\le\iint|F_j||1-\Theta|\to0$. Then let $\eta\to0$. So we may assume that $V$ and $1/V$ are bounded.

**Projection.** Let $\Phi_0(y)$ be outer with $|\Phi_0|^2=V(1-|z|^2)$, $p(x,y)=e^{ix}-z(y)$, $\Phi=\Phi_0/p$ on $\mathbb T^2$. Since $\|z\|_\infty<1$, all of $\Phi_0^{\pm1},p,1/p$ are bounded on $\mathbb T^2$; $\Phi_0^{\pm1},p\in H^\infty(\mathbb D^2)$, but $1/p\notin H^\infty(\mathbb D^2)$. We have $|\Phi|^2=V(y)P_{z(y)}(x)$ and $\iint|\Phi|^2=\int V$. Let $H(\varepsilon)=\Phi^{-1}F(\varepsilon)=p\Phi_0^{-1}F(\varepsilon)$, a bounded function. As $p\Phi_0^{-1}\in H^\infty(\mathbb D^2)$, $H(\varepsilon)-\sum\varepsilon_j\Phi^{-1}F_j\in\mathcal Z$, so $\mathcal KH(\varepsilon)=\sum\varepsilon_j\mathcal K(\Phi^{-1}F_j)$. Theorem 3 with $p=2$ (and the remark after its proof) gives
$$\iint\sum_j|\mathcal K(\Phi^{-1}F_j)|^2\le C\iint(\mathbf E|H(\varepsilon)|)^2\le C\iint|\Phi|^2=C\int V .$$
Let $\psi_j=\Phi\,\mathcal K(\Phi^{-1}F_j)$. By Cauchy–Schwarz $\iint(\sum|\psi_j|^2)^{1/2}\le C\int V$, so $(\sum\|\psi_j\|_1^2)^{1/2}\le C\int V$ and $\mathbf E\|\sum\varepsilon_j\psi_j\|_1\le C\int V$.

**The rest lives on the graph of $z$.** Let $G_j=F_j-\psi_j=\Phi(1-\mathcal K)(\Phi^{-1}F_j)$. For $r\in H^\infty(\mathbb D^2)$ we have $\iint G_j\,p\,r=\iint(1-\mathcal K)(\Phi^{-1}F_j)\,\Phi_0r=0$. If $g$ is a polynomial in $A(\mathbb D^2)$, then $g(x,y)-g(z(y),y)=p(x,y)r(x,y)$ with $r\in H^\infty(\mathbb D^2)$ (because $e^{ikx}-z^k=(e^{ix}-z)\sum_{i<k}e^{i(k-1-i)x}z^i$). Hence
$$\iint G_jg=\int\gamma_j(y)\,g(z(y),y)\,dy,\qquad\gamma_j(y)=\int G_j(x,y)dx .$$
As in 4.2, $\|\sum\theta_jG_j\|_*=\|\sum\theta_j\gamma_j\|_E$ for all scalars $\theta_j$, and the cotype 2 of $E$ gives
$$\Big(\sum\|G_j\|_*^2\Big)^{1/2}\le C\,\mathbf E\Big\|\sum\varepsilon_jG_j\Big\|_*\le C\Big(\mathbf E\|F(\varepsilon)\|_1+\mathbf E\Big\|\sum\varepsilon_j\psi_j\Big\|_1\Big)\le C\int V .$$
Finally $\|f_j\|\le\|\psi_j\|_1+\|G_j\|_*$. $\blacksquare$

*Remark.* The same proof works when $|\Phi_0/p|^2$ is a majorant with $\Phi_0^{\pm1}\in H^\infty(\mathbb D^2)$ and any $p\in A(\mathbb D^2)$ for which the annihilator of $pA(\mathbb D^2)$ in $A(\mathbb D^2)^*$ has cotype 2. For $p=e^{ix}-z(y)$ this annihilator is an isometric copy of $E$ (more precisely of $A(\mathbb D)^*$). For $p=e^{idx}$ it contains all functionals of degree $<d$ in $x$, so in this case a bound for its cotype-2 constant that does not depend on $d$ is again equivalent to the cotype-2 question.

---

## 6. What this settles and what it does not

**6.1.** Neither of Bourgain's two questions. In 8.4 of `CONSTRUCTOR.md` it was said that for the densities $\delta^{-1}1_{\{|x-y|<\delta\}}$ the price of the method is $\log(1/\delta)$. Corollary 4.1 shows that this price is an artefact of the fixed weight.

**6.2. Meaning of Theorem 4.** The logarithm can only come from those $x$-scales on which the conditional density of $y$ given $x$ changes with $x$. On such scales each dyadic scale costs at most a constant (Lemma 7), and for the synchronous coupling $x\approx y$ and for the antisynchronous coupling $x\approx-y$ all of them together cost only the factor $C(1+\log K)$, because there the coarse functionals live on a copy of $E$ (up to a shift of the spectrum). By symmetry the theorem holds with $x$ and $y$ exchanged.

**6.3. What uniformity in the coupling would give.** Suppose that there are constants $C_K=o(\sqrt K)$ such that for every probability density $\varpi$ on $\mathbb T^2$ and all $f_1,\dots,f_n$ with representing functions $|F_j|\le K\|f_j\|\varpi$ one has $(\sum\|f_j\|^2)^{1/2}\le C_K\mathbf E\|\sum\varepsilon_jf_j\|$. *Then $A(\mathbb D^2)^*$ has finite cotype.* Indeed, otherwise (Maurey–Pisier and 4.0 of `CONSTRUCTOR.md`) there are for each $n$ trigonometric polynomials $f_j$ with $1\le\|f_j\|\le2$ and $\|\sum\pm f_j\|\le2$; take $F_j$ representing $f_j$, $\|F_j\|_1\le2\|f_j\|$, and $\varpi=\frac1n\sum_j|F_j|/\|F_j\|_1$. Then $|F_j|\le2n\|f_j\|\varpi$, hence $\sqrt n\le2C_{2n}$, a contradiction for large $n$. Theorem 2 gives $C(1+\log K)$ for product densities $\varpi$, Corollary 4.1 for the densities of strips. General couplings $\varpi$ are open.

**6.4. The next cases (open; not claims).** (i) $\varpi(x,y)=\rho(x-y)$ with an arbitrary probability density $\rho$ on $\mathbb T$, constant independent of $\rho$. If $\rho$ is spread over many scales (e.g. $\rho(s)\approx1/(m|s|)$ for $2^{-m}<|s|<1$), the conditional density changes on all $m$ scales, and one would like to subtract the coarse part at a scale that depends on $|x-y|$; but cutoffs in $x-y$ are not analytic. (ii) In a martingale model with $x=(x_i)$, $y=(y_i)$: $x_i=y_i$ for $i$ in a set $A$ of times, $x_i,y_i$ independent for the other $i$. The cases "$A$ is an initial segment" (this corresponds to diagonal strips) and "$A$ is a final segment" (this reduces to a product density) are fine; for alternating sets $A$ I only know a constant that grows with the number of alternations.

---

## 7. For the referee

1. *Delicate points of Theorem 4.* (3.3), first claim: it uses only that $\mathcal R$ consists of multiplications by functions of $x$ and a convolution in $x$ with frequencies $\le0$. Step 2 (i): the algebra $1-(1-P_\delta)R_-=(1-P_\delta)(1-R_-)+P_\delta$ and $P_\delta(\Psi^{1/2}g)=\Psi^{1/2}(\varrho e^{ix})P_\delta g$ for analytic $g$. Step 6: Lemma 1 is applied on each arc $I$ separately with the weight $w_I$; $\Psi$ is normalised at the scale $\delta$ only ((3.1), (3.2)).
2. *Delicate points of Corollary 4.1.* The individual errors (4.3), (4.4), (4.7) are small for each single $f_j$ (relative to $\|f_j\|$), not for the signed sums. They are therefore used only in $\ell^2$-sums over $j$ and absorbed into $\Lambda$; all bounds for signed sums come from bounded operators on $A(\mathbb D^2)$ or from test functions. This order must not be mixed up.
3. *Constants.* $c_1$, $C_0$, $C_2$, $C_3$ and all $C$ are absolute; $1-q$ depends only on $H$, and $H$ only on $B,K$. $n$, $\delta$, $b$ and the bounds of $F(\varepsilon)$ do not enter.
4. `num/check_strips.py` tests the identities of Step 2 and the boundedness of the ratios in (3.5), (3.7) as $\delta\to0$ on examples. This is a sanity check, not a part of the proof.
5. *Strongest reason to doubt the correctness:* nobody except the author has checked Sections 3 and 4. *Strongest reason to doubt the value:* strips have only one scale, and the critical configurations for the cotype questions may couple $x$ and $y$ on many scales.

## 8. Sources

No new source. Bourgain, Acta Math. 152 (1984) (cotype 2 of $L^1/H^1_0$); Bourgain–Davis, Trans. AMS 294 (1986) (Lemma 1; proof in `CONSTRUCTOR.md`); standard: Löwner's lemma for inner functions, Kahane's inequality, Maurey–Pisier theorem, Kolmogorov's theorem.
