# P047 (cotype of the dual of the bidisc algebra) — constructor report

Date: 2026-12-22. Written by an AI constructor. **Unrefereed**; every step below was derived in this session and checked only by its author.

**Verdict: PARTIAL-CLAIM.** Questions (a) (finite cotype of $A(\mathbb D^2)^*$) and (b) (cotype 2) both stay **open**. What is proved:

* **Theorem 1.** The cotype-2 inequality holds in $A(\mathbb D^2)^*$ for all finite families of functionals of tensor rank $\le k$, with constant $C(1+\log k)$, $C$ absolute. In particular ($k=1$) it holds with an absolute constant for all families of elementary tensors $a_j\otimes b_j$, $a_j,b_j\in A(\mathbb D)^*$. More generally the $j$-th functional may be taken in $A(\mathbb D)^*\otimes W_j$, where $W_j\subset A(\mathbb D)^*$ may depend on $j$ and is only assumed to be "$s$-summing with constant $K$"; the constant is then $Cs(1+\log K)$.
* **Theorem 2.** The same for functionals that are represented by a function dominated, in an $L^r$-sense, $r>1$, by a product density $u_j(x)V_j(y)$ (depending on $j$); constant $C_r(1+\log K)$.
* **Theorem 3.** For $1<p<\infty$ the 2-fold Riesz projection satisfies the square-function inequality that (b) asks for at $p=1$: $\|(\sum|F_j|^2)^{1/2}\|_{L^p(\mathbb T^2)}\le C_p\|\mathbf E|H(\varepsilon)|\,\|_{L^p(\mathbb T^2)}$ if the projection of $H(\varepsilon)$ is $\sum\varepsilon_jF_j$. Hence the cotype-2 inequality holds for all families that have liftings with an outer majorant.

The logarithm in Theorems 1 and 2 cannot simply be ignored: a constant independent of $k$ (or of $K$) would be a positive answer to (b), because functionals of finite rank are dense.

---

## 1. Notation and statements

$\mathbb T=\mathbb R/2\pi\mathbb Z$ with normalised Lebesgue measure; all integrals over $\mathbb T$, $\mathbb T^2$ are with respect to it. $A(\mathbb D)$ is the disc algebra, $A(\mathbb D^2)$ the bidisc algebra, i.e. the closure in $C(\mathbb T^2)$ of the span of $e^{i(mx+ny)}$, $m,n\ge0$. Pairings are bilinear, $\langle f,g\rangle=\int fg$. $H^p=\{f\in L^p(\mathbb T):\hat f(m)=0\ \forall m<0\}$, $H^p_0=\{f\in L^p(\mathbb T):\hat f(m)=0\ \forall m\le0\}$. $R_-$ is the projection onto the frequencies $\le0$; $R_-^x,R_-^y$ act in the variable $x$, $y$, and $\mathcal K=R_-^xR_-^y$. $\mathbf E$ is the expectation over independent symmetric signs $\varepsilon=(\varepsilon_1,\dots,\varepsilon_n)$. $C,c$ are positive absolute constants which may change from line to line; $C_r$ etc. depend on the indicated parameters only.

For $c\in L^1(\mathbb T)$ put $\|c\|_E=\sup\{|\int cg|:g\in A(\mathbb D),\|g\|_\infty\le1\}$, the norm of $c$ in $E=L^1/H^1_0\subset A(\mathbb D)^*$; $E^*=H^\infty$. For $f\in L^1(\mathbb T^2)$ let $\|f\|_*$ be the norm of the functional $g\mapsto\iint fg$ on $A(\mathbb D^2)$, and
$$\mathcal Z=\{h\in L^1(\mathbb T^2):\hat h(-m,-n)=0\ \ \forall m,n\ge0\},$$
the set of $h$ that vanish as functionals on $A(\mathbb D^2)$.

For $a,b\in A(\mathbb D)^*$ the elementary tensor $a\otimes b\in A(\mathbb D^2)^*$ is the functional with $(a\otimes b)(g\otimes h)=a(g)b(h)$; it is represented by the product of representing measures, and $\|a\otimes b\|=\|a\|\|b\|$. A functional has *rank* $\le k$ if it is a sum of $k$ elementary tensors.

**Definition 1.** Let $1<s<\infty$, $K\ge1$. A linear subspace $W\subset A(\mathbb D)^*$ is $(s,K)$-*summing* if there is a probability measure $\nu$ on $\mathbb T$ with
$$|b(g)|\le K\|b\|\Big(\int|g|^s\,d\nu\Big)^{1/s}\qquad(b\in W,\ g\in A(\mathbb D)).\tag{1.1}$$
(By Pietsch's theorem this says that the restriction operator $A(\mathbb D)\to W^*$ is $s$-summing with constant $\le K$.)

**Theorem 1.** *There is an absolute constant $C$ such that the following holds. Let $1<s<\infty$, $K\ge1$, let $W_1,\dots,W_n\subset A(\mathbb D)^*$ be $(s,K)$-summing subspaces, and let $f_j\in A(\mathbb D)^*\otimes W_j$ (finite sums of elementary tensors), $j=1,\dots,n$. Then*
$$\Big(\sum_{j=1}^n\|f_j\|^2\Big)^{1/2}\le Cs(1+\log K)\;\mathbf E\Big\|\sum_{j=1}^n\varepsilon_jf_j\Big\|_{A(\mathbb D^2)^*}.$$

**Corollary 1.1 (elementary tensors).** *For all $a_j,b_j\in A(\mathbb D)^*$:* $\big(\sum_j\|a_j\|^2\|b_j\|^2\big)^{1/2}\le C\,\mathbf E\big\|\sum_j\varepsilon_ja_j\otimes b_j\big\|_{A(\mathbb D^2)^*}$, *$C$ absolute.*

**Corollary 1.2 (rank $\le k$).** *If each $f_j\in A(\mathbb D^2)^*$ has rank $\le k$, then $(\sum\|f_j\|^2)^{1/2}\le C(1+\log k)\,\mathbf E\|\sum\varepsilon_jf_j\|$.*

*Proof of the corollaries from Theorem 1.* If $\dim W=k$, take an Auerbach basis $e_1,\dots,e_k$ of $W$ with biorthogonal functionals $e_i^*\in W^*$, $\|e_i\|=\|e_i^*\|=1$, and measures $\nu_i$ representing $e_i$, $\|\nu_i\|=1$. For $b\in W$, $|b(g)|\le\sum_i|e_i^*(b)||e_i(g)|\le\|b\|\sum_i\int|g|d|\nu_i|=k\|b\|\int|g|\,d\nu$ with $\nu=k^{-1}\sum|\nu_i|$. So $W$ is $(2,k)$-summing. A functional of rank $\le k$ belongs to $A(\mathbb D)^*\otimes W$ with $\dim W\le k$. Use $s=2$. For $k=1$ we get $K=1$. $\square$

**Corollary 1.3 (what copies of $\ell_\infty^n$ would look like).** *Let $\|f_j\|\ge1$ $(1\le j\le n)$ and $\mathbf E\|\sum\varepsilon_jf_j\|\le C_0$. Then more than $n/2$ of the $f_j$ have rank larger than $\exp(c\sqrt n/C_0-1)$.*

*Proof.* If at least $n/2$ of them, $j\in J$, had rank $\le k$, then $(n/2)^{1/2}\le C(1+\log k)\mathbf E\|\sum_J\varepsilon_jf_j\|\le C(1+\log k)C_0$. $\square$

**Definition 2.** Let $1<r<\infty$, $K\ge1$. A functional $f\in A(\mathbb D^2)^*$ is $(r,K)$-*dominated* if there are a probability measure $\nu$ and a finite positive measure $m$ on $\mathbb T$ and a Borel function $\psi$ on $\mathbb T^2$ with
$$f(g)=\iint g(x,y)\psi(x,y)\,d\nu(y)\,dm(x)\ \ (g\in A(\mathbb D^2)),\qquad \int\Big(\int|\psi(x,y)|^rd\nu(y)\Big)^{1/r}dm(x)\le K\|f\|,$$
or if this holds with the roles of $x$ and $y$ interchanged.

Examples: (i) $f(g)=\iint gF\,dx\,dy$ with $|F(x,y)|\le K\|f\|\,u(x)V(y)$, $u,V$ probability densities: $(r,K)$-dominated for every $r$. (ii) Rank $\le k$: $(r,k^2)$-dominated for every $r$ (Section 6).

**Theorem 2.** *Let $1<r<\infty$. There is $C_r$ such that, if $f_1,\dots,f_n\in A(\mathbb D^2)^*$ are $(r,K)$-dominated, $K\ge1$, then $(\sum\|f_j\|^2)^{1/2}\le C_r(1+\log K)\,\mathbf E\|\sum\varepsilon_jf_j\|$.*

**Corollary 2.1.** *Let $F(\varepsilon)\in L^1(\mathbb T^2)$ represent $\sum_{j\le n}\varepsilon_jf_j$, and suppose $\|f_j\|\ge1$ and $\mathbf E|F(\varepsilon;x,y)|\le C_0K\,u(x)V(y)$ with probability densities $u,V$, $K\ge1$. If also $\mathbf E\|F(\varepsilon)\|_1\le C_0$, $C_0\ge1$, then $n\le C\,C_0^2(1+\log (C_0K))^2$.* (Indeed $F_j=\mathbf E\varepsilon_jF(\varepsilon)$ represents $f_j$ and $|F_j|\le C_0K\,u\otimes V$; use Theorem 2 with $r=2$.)

**Theorem 3.** *Let $1<p<\infty$. Let $H(\varepsilon)$, $\varepsilon\in\{-1,1\}^n$, be trigonometric polynomials on $\mathbb T^2$ with $\mathcal KH(\varepsilon)=\sum_j\varepsilon_jF_j$ for all $\varepsilon$. Then*
$$\Big\|\Big(\sum_j|F_j|^2\Big)^{1/2}\Big\|_{L^p(\mathbb T^2)}\le C_p\big\|\mathbf E|H(\varepsilon)|\big\|_{L^p(\mathbb T^2)}.$$

**Corollary 3.1 (outer majorants).** *Let $f_j$ be trigonometric polynomials on $\mathbb T^2$, $F(\varepsilon)-\sum\varepsilon_jf_j\in\mathcal Z$, and $\mathbf E|F(\varepsilon)|\le|\Phi|^2$ a.e. on $\mathbb T^2$, where $\Phi,1/\Phi\in H^\infty(\mathbb D^2)$. Then there are $\psi_j\in f_j+\mathcal Z$ with $\iint(\sum|\psi_j|^2)^{1/2}\le C\iint|\Phi|^2$; in particular $(\sum\|f_j\|_*^2)^{1/2}\le C\iint|\Phi|^2$.*

---

## 2. Tools

**2.0. Duality facts.** (i) For $c\in L^1(\mathbb T)$ there is $\psi\in H^\infty$, $\|\psi\|_\infty\le1$, with $\int c\psi=\|c\|_E$ (weak$^*$ compactness of the ball of $H^\infty$; by Fejér means the supremum over the ball of $A(\mathbb D)$ equals the supremum over the ball of $H^\infty$).

(ii) *Let $J$ be finite, $c_j\in L^1(\mathbb T)$, $j\in J$. There are $\kappa_j\in c_j+H^1_0$ and $\varphi_j\in H^\infty$ with $\sum_J|\varphi_j|^2\le1$ a.e. and $\sum_J\kappa_j\varphi_j=|\kappa|:=(\sum_J|\kappa_j|^2)^{1/2}$ a.e.* Proof: let $N=\inf\{\int(\sum|c_j-h_j|^2)^{1/2}:h_j\in H^1_0\}$. A minimising sequence is bounded in $M(\mathbb T;\ell^2_J)$; a weak$^*$ cluster point $\mu=(\mu_j)$ has $\|\mu\|\le N$, and $\mu_j-c_jdy$ has vanishing Fourier coefficients of index $\le0$, so by F. and M. Riesz it is absolutely continuous with density in $H^1_0$. Let $\kappa_j=d\mu_j/dy$; then $\int|\kappa|=N$. The dual of $L^1(\ell^2_J)/H^1_0(\ell^2_J)$ is $H^\infty(\ell_J^2)$, so Hahn–Banach gives $\varphi=(\varphi_j)$ with $\sum|\varphi_j|^2\le1$ a.e. and $\sum\int c_j\varphi_j=N$. As $\kappa_j-c_j\in H^1_0$, $N=\int\sum\kappa_j\varphi_j\le\int|\kappa|=N$, which forces $\sum\kappa_j\varphi_j=|\kappa|$ a.e. $\square$

**2.1. The Bourgain–Davis inequality.** Let $X$ be a Banach space. For bounded measurable $g:\mathbb T\to X$ with finite-dimensional range, $R_-g$ is defined coordinatewise. We say that $X$ has *constant* $A$ if $|\{\|R_-g\|_X>t\}|\le\frac At\int\|g\|_X$ for all such $g$ and all $t>0$. For $X=\mathbb C$ this is Kolmogorov's theorem ($A$ absolute). For $X=L^r(\mu)$, $1<r<\infty$, $R_-$ is bounded on $L^r(\mathbb T;L^r(\mu))$ by M. Riesz and Fubini, and the Calderón–Zygmund decomposition gives $A=A_r$.

**Lemma 1** (Bourgain–Davis, Trans. AMS 294 (1986), Section 2, in the form needed here, with the dependence on $q$). *Let $1<P<\infty$, $\frac12\le q<1$, let $(S,m)$ be a probability space and $X_\sigma$, $\sigma\in S$, Banach spaces with constants $\le A$. Let $F(x,\sigma)\in X_\sigma$ be such that $F(\cdot,\sigma)$ is bounded, measurable, with finite-dimensional range for each $\sigma$ (and all functions of $(x,\sigma)$ below are measurable). Then with $U(x)=\int\|F(x,\sigma)\|\,dm(\sigma)$*
$$\Big(\int_{\mathbb T}\Big(\int_S\|R_-F(x,\sigma)\|^q\,dm(\sigma)\Big)^{P/q}dx\Big)^{1/P}\le\frac{C(P,A)}{1-q}\,\|U\|_{L^P(\mathbb T)} .$$

*Proof.* Let $\Phi(x)=\int\|R_-F(x,\sigma)\|^qdm(\sigma)$ and let $\mathcal M$ be the Hardy–Littlewood maximal operator. If $g$ is as above and $I$ is an arc, integration of the weak type inequality gives, with $B=A|I|^{-1}\int\|g\|$,
$$\frac1{|I|}\int_I\|R_-g\|^q\le\int_0^\infty qt^{q-1}\min(1,B/t)\,dt=\frac{B^q}{1-q}.\tag{2.1}$$
Let $I$ be an arc with centre $x_I$, $2I$ the concentric arc of double length ($2I=\mathbb T$ if $|I|\ge\frac12$), $F_1=F1_{2I}$, $F_2=F-F_1$, $c_I(\sigma)=R_-F_2(x_I,\sigma)$. The kernel of $R_-$ is $k(x-t)$, $k(s)=(1-e^{-is})^{-1}$, $|k'(s)|\le C|s|^{-2}$. For $x\in I$, by $|\alpha^q-\beta^q|\le|\alpha-\beta|^q$,
$$\big|\|R_-F(x,\sigma)\|^q-\|c_I(\sigma)\|^q\big|\le\|R_-F_1(x,\sigma)\|^q+\|R_-F_2(x,\sigma)-c_I(\sigma)\|^q .$$
By (2.1) and Jensen's inequality in $\sigma$ (here $q<1$ and $m(S)=1$ are used),
$$\frac1{|I|}\int_I\int_S\|R_-F_1\|^qdm\,dx\le\frac{1}{1-q}\int_S\Big(\frac A{|I|}\int_{2I}\|F(t,\sigma)\|dt\Big)^qdm\le\frac1{1-q}\Big(\frac A{|I|}\int_{2I}U\Big)^q\le\frac{C(A)}{1-q}\inf_I(\mathcal MU)^q,$$
and, for $x\in I$,
$$\int_S\|R_-F_2(x,\sigma)-c_I(\sigma)\|^qdm\le\int_S\Big(C\int_{\mathbb T\setminus2I}\frac{|I|}{|t-x_I|^2}\|F(t,\sigma)\|dt\Big)^qdm\le\Big(C\int_{\mathbb T\setminus2I}\frac{|I|}{|t-x_I|^2}U(t)dt\Big)^q\le C\inf_I(\mathcal MU)^q .$$
Hence the sharp function satisfies $\Phi^\#\le\frac{C(A)}{1-q}(\mathcal MU)^q$. By (2.1) with $I=\mathbb T$ and Jensen, $\int\Phi\le\frac{C(A)}{1-q}(\int U)^q$. The Fefferman–Stein inequality $\|\Phi\|_\varrho\le C_\varrho(\|\Phi^\#\|_\varrho+\|\Phi\|_1)$ with $\varrho=P/q\in[P,2P]$ and the maximal theorem in $L^P$ give $\|\Phi\|_{P/q}\le\frac{C(P,A)}{1-q}\|U\|_P^q$. Take $q$-th roots and note $(1-q)^{-1/q}=(1-q)^{-1}\big((1-q)^{-(1-q)}\big)^{1/q}\le C(1-q)^{-1}$. $\square$

**2.2. Rademacher liftings in $H^\infty$ (Bourgain 1984).**

**Lemma 2.** *There is an absolute constant $C_0$: if $J$ is finite, $\varphi_j\in H^\infty(\mathbb T)$ and $\sum_J|\varphi_j|^2\le1$ a.e., then there are $U_\varepsilon\in H^\infty$, $\varepsilon\in\{-1,1\}^J$, with $\|U_\varepsilon\|_\infty\le C_0$ and $\mathbf E\,\varepsilon_jU_\varepsilon=\varphi_j$ for all $j\in J$.*

*Proof.* (This is a dual form of the cotype-2 property of $L^1/H^1_0$; we give a proof from Lemma 1.) First let $b_j$ be polynomials in $e^{-iy}$ and $\mu=\mathbf E\|\sum\varepsilon_jb_j\|_E>0$. Choose trigonometric polynomials $G_\varepsilon$ with $G_\varepsilon-\sum\varepsilon_jb_j\in H^1_0$, $\mathbf E\|G_\varepsilon\|_1\le2\mu$. Let $u=\mathbf E|G_\varepsilon|$, let $\Theta$ be outer with $|\Theta|=u+\mu$ (a continuous function $\ge\mu$), and $B_j=\Theta^{1/2}R_-(\Theta^{-1/2}b_j)$. Since $\Theta^{-1/2}H^1_0$-polynomials are killed by $R_-$, $\Theta^{1/2}R_-(\Theta^{-1/2}G_\varepsilon)=\sum\varepsilon_jB_j$; and $B_j-b_j=-\Theta^{1/2}(1-R_-)(\Theta^{-1/2}b_j)\in H^1_0$. By Khinchin–Kahane and Lemma 1 ($P=2,q=\frac12$, $X_\sigma=\mathbb C$, $S=\{\pm1\}^J$)
$$\int|\Theta|^{-1}\sum|B_j|^2\le C\int\big(\mathbf E|R_-(\Theta^{-1/2}G_\varepsilon)|^{1/2}\big)^4\le C\int|\Theta|^{-1}u^2\le C\mu,$$
so $\int(\sum|B_j|^2)^{1/2}\le(\int|\Theta|)^{1/2}(C\mu)^{1/2}\le C\mu$. Consequently
$$\Big|\sum_j\int b_j\varphi_j\Big|=\Big|\int\sum_jB_j\varphi_j\Big|\le C_0\,\mathbf E\Big\|\sum\varepsilon_jb_j\Big\|_E ,$$
and by density this holds for all $b_j\in E$. So $\sum\varepsilon_jb_j\mapsto\sum\langle b_j,\varphi_j\rangle$ is a functional of norm $\le C_0$ on a subspace of $L^1(\{\pm1\}^J;E)$. A Hahn–Banach extension is given by some $(U_\varepsilon)\in L^\infty(\{\pm1\}^J;H^\infty)$, and testing on $\varepsilon_jb$, $b\in E$, gives $\mathbf E\varepsilon_jU_\varepsilon=\varphi_j$. $\square$

**2.3. Analytic cutoffs relative to a weight $w=|G|^2$.** For $0\le g\in L^2(\mathbb T)$, $g\not\equiv0$, let $G_g$ be the analytic function in $\mathbb D$ with $\operatorname{Re}G_g=$ Poisson integral of $g$ and $\operatorname{Im}G_g(0)=0$. So $G_g\in H^2$, $\operatorname{Re}G_g>0$ in $\mathbb D$, $G_g(0)>0$, $|G_g|\ge g$ a.e. on $\mathbb T$, and $\int|G_g|^2\le2\int g^2$.

**Lemma 3.** *Let $G=G_{g_0}$ for some $0\le g_0\in L^2(\mathbb T)$, $g_0\not\equiv0$, and $w=|G|^2$ on $\mathbb T$. Let $X\ge0$ be measurable with $\int Xw<\infty$ and let $T>0$. There are $\rho,\vartheta\in H^\infty$ and a measurable $Z\ge0$ on $\mathbb T$ such that a.e. on $\mathbb T$*
$$|\rho|\le C\min(1,T/X),\qquad|1-\rho|\le C\min(1,Z^2),\tag{2.2}$$
$$|\vartheta|\le\min(1,(T/X)^{1/4}),\qquad\operatorname{Re}\vartheta\ge(1+Z^{1/2})^{-2},\tag{2.3}$$
$$\int Z^{7/4}w\le C\int_{\{X>T\}}(X/T)^{7/8}\,w .\tag{2.4}$$

*Proof.* Let $f=|G|(X/T)^{1/2}1_{\{X>T\}}\in L^2(\mathbb T)$. If $f=0$ a.e. take $\rho=\vartheta=1$, $Z=0$. Otherwise $G_f/G$ is a quotient of two analytic functions with positive real part, so it has values in $\mathbb C\setminus(-\infty,0]$, and $z=(G_f/G)^{1/2}$ (principal branch) is analytic in $\mathbb D$ with $\operatorname{Re}z>0$. Put
$$\vartheta=\frac1{1+z},\qquad\zeta=\frac z{1+z}=1-\vartheta,\qquad\rho=(1-\zeta^4)^4 .$$
As $|1+z|^2\ge1+|z|^2$, we have $|\vartheta|\le\min(1,|z|^{-1})$, $|\zeta|\le\min(1,|z|)$; these are bounded analytic functions, and the inequalities pass to the nontangential boundary values, where $|z|^2=Z:=|G_f|/|G|$ a.e. Moreover $\operatorname{Re}\vartheta=(1+\operatorname{Re}z)|1+z|^{-2}\ge(1+|z|)^{-2}$. From $1-\zeta^4=(1-\zeta)(1+\zeta+\zeta^2+\zeta^3)$ we get $|1-\zeta^4|\le4\min(1,|z|^{-1})$, so $|\rho|\le4^4\min(1,|z|^{-4})=4^4\min(1,Z^{-2})$. From $1-(1-\eta)^4=\eta(4-6\eta+4\eta^2-\eta^3)$ with $\eta=\zeta^4$: $|1-\rho|\le15|\zeta|^4\le15\min(1,Z^2)$. Finally $Z\ge f/|G|=(X/T)^{1/2}$ on $\{X>T\}$. This proves (2.2), (2.3).

For (2.4) consider $\Xi=G_f^{7/4}G^{1/4}$ (principal branches). $|\Xi|\le|G_f|^2+|G|^2$, so $\Xi\in H^1$ and $\int_{\mathbb T}\operatorname{Re}\Xi=\Xi(0)>0$. On $\mathbb T$ write $\alpha=\arg G_f$, $\beta=\arg G\in[-\frac\pi2,\frac\pi2]$, so $\arg\Xi=\frac74\alpha+\frac14\beta$. If $|\alpha|\ge\frac{3\pi}7$ then $\frac{5\pi}8\le|\arg\Xi|\le\pi$, hence $\operatorname{Re}\Xi\le-\sin(\frac\pi8)|\Xi|$. If $|\alpha|<\frac{3\pi}7$ then $|G_f|\le f/\cos\frac{3\pi}7\le5f$. Therefore
$$\sin(\tfrac\pi8)\int_{|\alpha|\ge3\pi/7}|\Xi|\le\int_{|\alpha|<3\pi/7}|\Xi|\le5^{7/4}\int f^{7/4}|G|^{1/4},$$
so $\int|G_f|^{7/4}|G|^{1/4}\le C\int f^{7/4}|G|^{1/4}$. Since $Z^{7/4}w=|G_f|^{7/4}|G|^{1/4}$ and $f^{7/4}|G|^{1/4}=(X/T)^{7/8}1_{\{X>T\}}w$, this is (2.4). $\square$

*Remark.* No Muckenhoupt condition is imposed on $w$; (2.4) is a weighted estimate which is true for every weight of the form $|G_{g_0}|^2$, and every $v\in L^1_+$ has such a majorant with integral $\le2\int v$, namely $w=|G_{\sqrt v}|^2$. This replaces the "nice" $A_\infty$ majorants, which do not exist for general $L^1$ functions with uniform constants.

---

## 3. The one-variable proposition

**Proposition 4.** *There are absolute constants $c>0$, $C_1\ge1$ with the following property. Let $1<r<\infty$, $r'=\frac r{r-1}$, $K\ge1$, $\frac{63}{64}\le q<1$. Let $G=G_{g_0}$, $w=|G|^2$ be as in Lemma 3, $w>0$ a.e., $\int w\le4$. Let $J\ne\emptyset$ be finite and, for $j\in J$, $\lambda_j>0$, $0\le V_j\in L^1(\mathbb T)$, $c_j,C_j\in L^1(\mathbb T)$ with*
$$p:=\sum_J\lambda_j^2\le1,\qquad\sum_J\lambda_j^2V_j\le w\ \text{ a.e.},\qquad\|c_j\|_E\ge\lambda_j,\tag{3.1}$$
$$C_j-c_j\in H^1_0,\qquad C_j=0\text{ on }\{V_j=0\},\qquad\Big(\int_{V_j>0}|C_j|^rV_j^{1-r}dy\Big)^{1/r}\le K\lambda_j.\tag{3.2}$$
*Let $\Omega$ be a finite probability space carrying independent symmetric signs $(\varepsilon_j)_{j\in J}$, and let $a_\omega\in L^1(\mathbb T)$ satisfy $a_\omega-\sum_J\varepsilon_j(\omega)c_j\in H^1_0$ for every $\omega\in\Omega$. Then*
$$S:=\mathbf E\int|a_\omega|^qw^{1-q}\,dy\ \ge\ c\,\Big(\frac p{(C_1K)^{r'}}\Big)^{4(1-q)}p^{1/2}.\tag{3.3}$$

*Proof.* **Step 1 (truncated mass).** Let $\kappa=(\kappa_j)$, $\varphi=(\varphi_j)$ be given by 2.0(ii) for $(c_j)_{j\in J}$, $|\kappa|=(\sum|\kappa_j|^2)^{1/2}$, $N=\int|\kappa|\in(0,\infty)$. For $s>0$ put
$$D(s)=\int\min(|\kappa|,sw)\,dy,\qquad h(s)=\int_{\{|\kappa|>sw\}}w\,dy .$$
$D$ is nondecreasing, $D\le N$, and $s\,h(s)\le D(s)$. By the layer-cake formula, for $t>0$,
$$\int_{\{|\kappa|>tw\}}\Big(\frac{|\kappa|}{tw}\Big)^{7/8}w\,dy=h(t)+\frac78t^{-7/8}\int_t^\infty s^{-1/8}h(s)\,ds.\tag{3.4}$$

**Step 2 (some mass at bounded or growing height).** Let $s_0=(C_1K)^{r'}/p\ge1$. *Claim: if $C_1$ is a large and $c_1\in(0,1]$ a small absolute constant, there is $s\ge s_0$ with $D(s)\ge c_1(s/s_0)^{1/16}p^{1/2}$.*

Suppose not. Then $h(s)\le D(s)/s\le c_1p^{1/2}s^{-1}(s/s_0)^{1/16}$ for all $s\ge s_0$, and (3.4) with $t=s_0$ gives
$$\int_{\{|\kappa|>s_0w\}}\Big(\frac{|\kappa|}{s_0w}\Big)^{7/8}w\le\frac{c_1p^{1/2}}{s_0}\Big(1+\frac78\int_1^\infty\tau^{-\frac18-1+\frac1{16}}d\tau\Big)=\frac{15c_1p^{1/2}}{s_0}\le\frac{15}{s_0}.$$
Apply Lemma 3 with $X=|\kappa|/w$, $T=s_0$: we get $\rho\in H^\infty$ with $|\kappa||\rho|\le C\min(|\kappa|,s_0w)$, $|1-\rho|\le15\min(1,Z^2)$, $\int Z^{7/4}w\le C_4/s_0$, $C_4\ge1$ absolute. Let $\psi_j\in H^\infty$, $\|\psi_j\|_\infty\le1$, $\int c_j\psi_j=\|c_j\|_E$, and consider
$$B=\sum_J\lambda_j\int\kappa_j\psi_j\rho\,dy .$$
On the one hand $|B|\le\int(\sum\lambda_j^2|\psi_j|^2)^{1/2}|\kappa||\rho|\le p^{1/2}C_5D(s_0)<C_5c_1p$. On the other hand $\kappa_j-C_j\in H^1_0$ and $\psi_j\rho\in H^\infty$, so
$$B=\sum_J\lambda_j\int C_j\psi_j\rho=\sum_J\lambda_j\|c_j\|_E-\sum_J\lambda_j\int C_j\psi_j(1-\rho).$$
The first sum is $\ge\sum\lambda_j^2=p$. By (3.2) and Hölder, $\int|C_j||1-\rho|\le K\lambda_j(\int|1-\rho|^{r'}V_j)^{1/r'}$; so, by Hölder for the weights $\lambda_j^2$, and since $\min(1,Z^2)^{r'}\le Z^{7/4}$,
$$\Big|\sum_J\lambda_j\int C_j\psi_j(1-\rho)\Big|\le K\sum_J\lambda_j^2\Big(\int|1-\rho|^{r'}V_j\Big)^{1/r'}\le Kp^{1/r}\Big(\int|1-\rho|^{r'}\sum_J\lambda_j^2V_j\Big)^{1/r'}\le15Kp^{1/r}\Big(\int Z^{7/4}w\Big)^{1/r'}$$
$$\le15Kp^{1/r}\Big(\frac{C_4p}{(C_1K)^{r'}}\Big)^{1/r'}=\frac{15C_4^{1/r'}}{C_1}\,p\le\frac p2\qquad\text{if }C_1=30C_4 .$$
Hence $\frac p2\le|B|<C_5c_1p$, a contradiction if $c_1=\min(1,1/(2C_5))$. This proves the claim.

**Step 3 (choice of the height $R$).** $s\mapsto(s_0/s)^{1/16}D(s)$ is bounded by $N$ on $[s_0,\infty)$. Choose $R\ge s_0$ where it is at least one half of its supremum. Then by Step 2
$$D(R)\ge\frac{c_1}2\Big(\frac R{s_0}\Big)^{1/16}p^{1/2},\qquad D(s)\le2\Big(\frac sR\Big)^{1/16}D(R)\quad(s\ge R).\tag{3.5}$$
So $h(s)\le D(s)/s\le2D(R)R^{-1/16}s^{-15/16}$ for $s\ge R$, and (3.4) gives for $t\ge R$
$$\int_{\{|\kappa|>tw\}}\Big(\frac{|\kappa|}{tw}\Big)^{7/8}w\,dy\le30\Big(\frac Rt\Big)^{15/16}\frac{D(R)}R.\tag{3.6}$$

**Step 4 (two cutoffs in $\kappa$).** Let $\vartheta$ and $Z_1$ come from Lemma 3 with $X=|\kappa|/w$, $T=R$, and $\rho$ (now a new function), $Z_2$ from Lemma 3 with $X=|\kappa|/w$, $T=LR$, where $L\ge1$ is an absolute constant. *Claim: for suitable absolute $L$ and $c_2>0$*
$$\operatorname{Re}\int|\kappa|\,\vartheta\rho\,dy\ge c_2D(R).\tag{3.7}$$
By (2.4) and (3.6), $\int Z_1^{7/4}w\le CD(R)/R$, so for $L_1\ge 1$: $\int_{\{Z_1>L_1\}}\min(|\kappa|,Rw)\le R\int_{\{Z_1>L_1\}}w\le CL_1^{-7/4}D(R)\le\frac12D(R)$ if $L_1$ is a suitable absolute constant. Hence by (2.3)
$$\operatorname{Re}\int|\kappa|\vartheta\ge(1+L_1^{1/2})^{-2}\int_{\{Z_1\le L_1\}}\min(|\kappa|,Rw)\ge2c_2D(R),\qquad c_2:=\tfrac14(1+L_1^{1/2})^{-2}.$$
It remains to bound $\int|\kappa||\vartheta||1-\rho|$. On $\{|\kappa|\le L^{1/2}Rw\}$ we use $|\vartheta|\le1$, $|1-\rho|\le CZ_2^{7/4}$, (2.4) and (3.6) with $t=LR$:
$$\int_{\{|\kappa|\le L^{1/2}Rw\}}|\kappa||\vartheta||1-\rho|\le CL^{1/2}R\int Z_2^{7/4}w\le CL^{\frac12-\frac{15}{16}}D(R).$$
On $\{|\kappa|>L^{1/2}Rw\}$ we use $|1-\rho|\le C$ and $|\vartheta|\le(Rw/|\kappa|)^{1/4}$. For $s=2^iL^{1/2}R$, $i\ge0$, $\int_{\{sw<|\kappa|\le2sw\}}|\kappa|\le D(2s)\le2(2s/R)^{1/16}D(R)$, so
$$\int_{\{|\kappa|>L^{1/2}Rw\}}|\kappa||\vartheta||1-\rho|\le C\sum_{i\ge0}(2^iL^{1/2})^{-\frac14}(2^{i+1}L^{1/2})^{\frac1{16}}D(R)\le CL^{-\frac3{32}}D(R).$$
For $L$ a large absolute constant the sum of the two bounds is $\le c_2D(R)$, and (3.7) follows. $L$ is now fixed.

**Step 5 (cutoffs in $a_\omega$).** If $S\ge1$ there is nothing to prove (take $c\le1$ in (3.3)). Let $S<1$ and $T\ge1$. For each $\omega$ apply Lemma 3 with $X=|a_\omega|/w$ (note $\int Xw=\int|a_\omega|<\infty$) and height $T$; call the result $\tau_\omega$ (the function $\rho$ of the lemma) and $Z_\omega$. Then $|a_\omega||\tau_\omega|\le C\min(|a_\omega|,Tw)$, and since $q\ge\frac78$
$$\mathbf E\int Z_\omega^{7/4}w\le C\,\mathbf E\int_{\{|a_\omega|>Tw\}}\Big(\frac{|a_\omega|}{Tw}\Big)^{7/8}w\le C\,\mathbf E\int\Big(\frac{|a_\omega|}{Tw}\Big)^qw=CT^{-q}S\le CT^{-7/8}.\tag{3.8}$$

**Step 6 (test function).** Let $(U_\varepsilon)_{\varepsilon\in\{\pm1\}^J}$ be the functions of Lemma 2 for $(\varphi_j)$, $U_\omega:=U_{(\varepsilon_j(\omega))_J}$. Consider
$$\mathcal I=\mathbf E\int a_\omega\,U_\omega\,\vartheta\rho\,\tau_\omega\,dy .$$
*Upper bound:* $|\mathcal I|\le C\,\mathbf E\int\min(|a_\omega|,Tw)\le C\,\mathbf E\int|a_\omega|^q(Tw)^{1-q}=CT^{1-q}S.$

*Lower bound:* $a_\omega-\sum_J\varepsilon_j\kappa_j\in H^1_0$ and $U_\omega\vartheta\rho\tau_\omega\in H^\infty$, so $a_\omega$ may be replaced by $\sum_J\varepsilon_j\kappa_j$:
$$\mathcal I=\mathbf E\int\Big(\sum_J\varepsilon_j\kappa_j\Big)U_\omega\,\vartheta\rho\,dy-\mathbf E\int\Big(\sum_J\varepsilon_j\kappa_j\Big)U_\omega\,\vartheta\rho\,(1-\tau_\omega)\,dy=:\mathcal I_1-\mathcal I_2 .$$
$\mathcal I_1=\int\sum_J\kappa_j\varphi_j\,\vartheta\rho=\int|\kappa|\vartheta\rho$, so $\operatorname{Re}\mathcal I_1\ge c_2D(R)$. For $\mathcal I_2$ use Cauchy–Schwarz in $\omega$ ($\mathbf E|\sum\varepsilon_j\kappa_j|^2=|\kappa|^2$), $|\kappa||\rho|\le CLRw$, Cauchy–Schwarz in $y$, $|1-\tau_\omega|^2\le CZ_\omega^{7/4}$ and (3.8):
$$|\mathcal I_2|\le C\int|\kappa||\rho|\big(\mathbf E|1-\tau_\omega|^2\big)^{1/2}dy\le CR\Big(\int w\Big)^{1/2}\Big(\mathbf E\int|1-\tau_\omega|^2w\Big)^{1/2}\le C_6RT^{-7/16}.$$
By (3.5) and $R\ge s_0\ge1/p$, $D(R)\ge\frac{c_1}2p^{1/2}\ge\frac{c_1}2R^{-1/2}$. Hence $|\mathcal I_2|\le\frac{c_2}2D(R)$ if $T=C_7R^4$ with a suitable absolute $C_7\ge1$ (because $R\cdot R^{-7/4}=R^{-3/4}\le R^{-1/2}$). With this $T$,
$$CT^{1-q}S\ge|\mathcal I|\ge\tfrac{c_2}2D(R)\ge c\Big(\frac R{s_0}\Big)^{1/16}p^{1/2},\qquad\text{so}\qquad S\ge c\,R^{-4(1-q)}\Big(\frac R{s_0}\Big)^{1/16}p^{1/2}.$$
Since $4(1-q)\le\frac1{16}$ and $R\ge s_0$, $R^{-4(1-q)}(R/s_0)^{1/16}\ge s_0^{-4(1-q)}$. As $s_0^{-1}=p/(C_1K)^{r'}$, this is (3.3). $\square$

*Comment.* The height $R$ produced in Step 3 need not be bounded in terms of $K$ and $p$; what makes the argument work is that the main term grows like $(R/s_0)^{1/16}$, which pays for the loss $R^{4(1-q)}$ of the $L^q$ truncation.

---

## 4. Proof of Theorem 1

**4.0. Reduction to polynomials.** Let $F_N\ge0$ be the Fejér kernel, $\int F_N=1$, and for $g\in A(\mathbb D^2)$ let $\sigma_Ng$ be the convolution of $g$ with $F_N(x)F_N(y)$; $\sigma_N$ is a contraction of $A(\mathbb D^2)$ and $\sigma_Ng\to g$ uniformly. Use the same letter for the one-variable operator on $A(\mathbb D)$. For a functional $f$ put $f^N(g)=f(\sigma_Ng)$. Then $\|\sum\varepsilon_jf_j^N\|\le\|\sum\varepsilon_jf_j\|$ and $\|f_j^N\|\to\|f_j\|$; $(a\otimes b)^N=a^N\otimes b^N$; and $f^N$ is given by integration against the trigonometric polynomial $\sum_{0\le k,l<N}(1-\frac kN)(1-\frac lN)f(e^{i(kx+ly)})e^{-i(kx+ly)}$, with which we identify it. So it suffices to prove the inequality for the $f^N_j$, $N$ large, with a constant $Cs(1+\log K)$ independent of $N$.

We may assume $f_j\ne0$. Write $f_j=\sum_{i\le d_j}a_{ji}\otimes b_{ji}$, $b_{ji}\in W_j$, and let $W_j'=\operatorname{span}_ib_{ji}$, a finite-dimensional subspace of $W_j$. By compactness of its unit sphere there is $N_0$ with $\|b\|\le2\|b^N\|$ for all $b\in W_j'$, $N\ge N_0$. Let $\nu_j$ be the measure from (1.1) for $W_j$ and
$$V_j=\tfrac12(1+F_N*\nu_j),$$
a trigonometric polynomial with $V_j\ge\frac12$, $\int V_j=1$. By (1.1) and Jensen, for $b\in W'_j$, $g\in A(\mathbb D)$,
$$|b^N(g)|=|b(\sigma_Ng)|\le K\|b\|\Big(\int|F_N*g|^sd\nu_j\Big)^{1/s}\le K\|b\|\Big(\int|g|^s(F_N*\nu_j)\,dy\Big)^{1/s}\le4K\|b^N\|\Big(\int|g|^sV_j\,dy\Big)^{1/s}.$$
By Hahn–Banach in $L^s(V_jdy)$ there is $\eta\in L^{r}(V_jdy)$, $r=\frac s{s-1}$, of norm $\le4K\|b^N\|$ with $b^N(g)=\int g\eta V_j\,dy$ for $g\in A(\mathbb D)$. Put $C=\eta V_j\in L^1(\mathbb T)$. Thus:

> (4.1) every $c\in W_j'^N:=\{b^N:b\in W_j'\}$ (a space of polynomials in $e^{-iy}$) has a lift $C\in c+H^1_0$ with $\big(\int|C|^rV_j^{1-r}dy\big)^{1/r}\le4K\|c\|_E$, $\ r=s'$.

*From now on we write $f_j$ for $f_j^N$ and $W_j$ for $W_j'^N$.* So $f_j(x,y)=\sum_ia_{ji}(x)b_{ji}(y)\neq0$, with polynomials $a_{ji}$ in $e^{-ix}$, $b_{ji}\in W_j$ in $e^{-iy}$.

**4.1. Normalisation and projection in $x$.** Let
$$\Lambda=\Big(\sum\|f_j\|_*^2\Big)^{1/2},\qquad\lambda_j=\|f_j\|_*/\Lambda,\qquad\sum\lambda_j^2=1,\qquad M=\mathbf E\Big\|\sum\varepsilon_jf_j\Big\|_*>0 .$$
For each $\varepsilon$ there is a trigonometric polynomial $F(\varepsilon)=F(\varepsilon;x,y)$ with $F(\varepsilon)-\sum\varepsilon_jf_j\in\mathcal Z$ and $\|F(\varepsilon)\|_{L^1(\mathbb T^2)}\le2\|\sum\varepsilon_jf_j\|_*$: represent the functional by a measure of the same norm (Hahn–Banach, Riesz) and convolve it with a product of two de la Vallée-Poussin kernels of $L^1$-norm $\le\sqrt2$ whose Fourier coefficients are $1$ on the frequencies occurring in the $f_j$. Let
$$U_0(x)=\mathbf E\int|F(\varepsilon;x,y)|\,dy,\qquad\int U_0\le2M,$$
and let $\Psi$ be the outer function on $\mathbb D$ with $|\Psi|=U_0+M$ on $\mathbb T$. $|\Psi|$ is continuous and $\ge M$, so $\Psi^{\pm1/2}\in H^\infty$; $\int|\Psi|\le3M$. For a function $h(x,y)=\sum_nh_n(x)e^{iny}$ (finite sum, $h_n$ bounded) put
$$\mathcal R h=\Psi^{1/2}(x)\,R_-^x\big(\Psi^{-1/2}h\big).$$
Let $a(\varepsilon)=\mathcal RF(\varepsilon)$ and $c_j^x=(\mathcal Rf_j)(x,\cdot)$. For a.e. $x$ these are trigonometric polynomials in $y$, and
$$a(\varepsilon)(x,\cdot)-\sum_j\varepsilon_jc_j^x\in H^1_0(dy),\qquad c_j^x\in W_j,\qquad\int\|c_j^x\|_E\,dx\ge\|f_j\|_* .\tag{4.2}$$
*Proof of (4.2).* If $h=\sum_nh_n(x)e^{iny}\in\mathcal Z$ is a trigonometric polynomial, then for $n\le0$ the function $h_n$ has only frequencies $\ge1$; so $\Psi^{-1/2}h_n\in H^\infty_0$, $R_-(\Psi^{-1/2}h_n)=0$, and $\mathcal Rh=\sum_{n\ge1}(\dots)e^{iny}$. Apply this to $h=F(\varepsilon)-\sum\varepsilon_jf_j$. Next, $\mathcal Rf_j=\sum_i(\Psi^{1/2}R_-(\Psi^{-1/2}a_{ji}))(x)\,b_{ji}(y)$, so $c_j^x\in W_j$. Finally $f_j-\mathcal Rf_j=\sum_i\Psi^{1/2}(1-R_-)(\Psi^{-1/2}a_{ji})(x)\,b_{ji}(y)$ has $x$-coefficients in $\Psi^{1/2}H^2_0\subset H^2_0$, so for every polynomial $g\in A(\mathbb D^2)$, $\|g\|_\infty\le1$,
$$\Big|\iint f_jg\Big|=\Big|\iint(\mathcal Rf_j)\,g\Big|\le\int\Big|\int c_j^x(y)g(x,y)dy\Big|dx\le\int\|c_j^x\|_Edx.\qquad\square$$

**4.2. One weight in $y$ for all $x$.** Put
$$v=1+\sum_j\lambda_j^2V_j,\qquad g_0=v^{1/2},\qquad G=G_{g_0},\qquad w=|G|^2\ge v .$$
Then $w\ge1$, $\sum\lambda_j^2V_j\le w$ and $\int w\le2\int v=4$. *The weight $w$ does not depend on $x$.* For $\frac12\le q<1$ let
$$\mathcal S(x)=\Big(\mathbf E\int|a(\varepsilon)(x,y)|^qw(y)^{1-q}dy\Big)^{1/q}.$$
**Claim:**
$$\int_{\mathbb T}\mathcal S(x)\,dx\le\frac{C}{1-q}\,M.\tag{4.3}$$
*Proof.* Let $W_0=\int w\in[1,4]$, and apply Lemma 1 in the variable $x$ with $P=2$, $X_\sigma=\mathbb C$, $S=\{-1,1\}^n\times\mathbb T\ni(\varepsilon,y)$, $m=\mathbf P\otimes W_0^{-1}w\,dy$, to the function $\hat F(x;\varepsilon,y)=\Psi(x)^{-1/2}F(\varepsilon;x,y)/w(y)$. We have $\int|\hat F|dm=W_0^{-1}|\Psi|^{-1/2}U_0$ and $R_-^x\hat F=\Psi^{-1/2}a(\varepsilon)/w$, whose $L^q(m)$-norm is $W_0^{-1/q}|\Psi|^{-1/2}\mathcal S$. Hence
$$\int|\Psi|^{-1}\mathcal S^2dx\le W_0^{\frac2q-2}\Big(\frac C{1-q}\Big)^2\int|\Psi|^{-1}U_0^2dx\le\Big(\frac C{1-q}\Big)^2\int U_0\le\Big(\frac C{1-q}\Big)^22M,$$
and $\int\mathcal S\le(\int|\Psi|)^{1/2}(\int|\Psi|^{-1}\mathcal S^2)^{1/2}\le\frac{C}{1-q}M$. $\square$

**4.3. The pointwise inequality.** Let $1-q=\big(192\,s(1+\log K)\big)^{-1}$. **Claim:** for a.e. $x$
$$\sum_j\lambda_j\|c_j^x\|_E\le C\,\mathcal S(x),\qquad C\text{ absolute}.\tag{4.4}$$
*Proof.* Fix $x$ outside the null set where (4.2) fails; write $\alpha_j=\|c_j^x\|_E$, $a_\varepsilon=a(\varepsilon)(x,\cdot)$. For $m\in\mathbb Z$ let $J_m=\{j:2^m\lambda_j\le\alpha_j<2^{m+1}\lambda_j\}$, $p_m=\sum_{J_m}\lambda_j^2$; $\sum_mp_m\le1$. Let $J_m\ne\emptyset$. For $\varepsilon\in\{\pm1\}^n$ let $\varepsilon'_j=\varepsilon_j$ for $j\in J_m$, $\varepsilon'_j=-\varepsilon_j$ for $j\notin J_m$, and put
$$a'_\varepsilon=2^{-m}\tfrac12(a_\varepsilon+a_{\varepsilon'}),\qquad\text{so that}\qquad a'_\varepsilon-\sum_{J_m}\varepsilon_j2^{-m}c_j^x\in H^1_0 .$$
Since $\varepsilon\mapsto\varepsilon'$ preserves the measure, $\mathbf E\int|a'_\varepsilon|^qw^{1-q}\le2\cdot2^{-mq}\mathcal S(x)^q$. Apply Proposition 4 with $J=J_m$, $r=s'$ (so $r'=s$), $\lambda_j$, $V_j$, $c_j=2^{-m}c_j^x$, the lifts $C_j$ from (4.1), and $K$ replaced by $8K$: indeed $\|2^{-m}c^x_j\|_E\ge\lambda_j$ and $4K\|2^{-m}c_j^x\|_E\le8K\lambda_j$. As $1-q\le\frac1{192}\le\frac1{64}$,
$$2\cdot2^{-mq}\mathcal S(x)^q\ge c\,\Big(\frac{p_m}{(8C_1K)^s}\Big)^{4(1-q)}p_m^{1/2}\ge c'p_m^{9/16},$$
because $4(1-q)\le\frac1{48}$ and $(8C_1K)^{4s(1-q)}=\exp\frac{\log(8C_1)+\log K}{48(1+\log K)}\le C$. Since $\frac9{16q}\le\frac47$ and $p_m\le1$, we obtain $2^mp_m^{4/7}\le C_8\mathcal S(x)$ for every $m$. Therefore
$$\sum_j\lambda_j\alpha_j\le\sum_m2^{m+1}p_m\le2\sum_m2^m\min\Big(1,\Big(\frac{C_8\mathcal S(x)}{2^m}\Big)^{7/4}\Big)\le C\,\mathcal S(x).\qquad\square$$

**4.4. End of the proof.** By (4.2), (4.4), (4.3) and the choice of $q$,
$$\Lambda=\sum_j\lambda_j\|f_j\|_*\le\int\sum_j\lambda_j\|c_j^x\|_E\,dx\le C\int\mathcal S(x)\,dx\le\frac C{1-q}M=C's(1+\log K)\,M.\qquad\blacksquare$$

---

## 5. Proof of Theorem 2

The scheme is that of Section 4. The difference is that the lifts of $c_j^x$ are not controlled by $\|c_j^x\|_E$ for each $x$; their size is controlled on the average over $j$ and $x$ by a vector-valued Bourgain–Davis inequality.

**5.0. Reductions.** For $J\subset\{1,\dots,n\}$, $\mathbf E\|\sum_J\varepsilon_jf_j\|\le\mathbf E\|\sum\varepsilon_jf_j\|$. So we may treat separately the $f_j$ for which Definition 2 holds as displayed and those for which it holds with $x,y$ interchanged; by symmetry assume that all are of the first kind, with $\nu_j,m_j,\psi_j$. Assume $f_j\ne0$.

Let $f_j^N$ be as in 4.0. It is represented by the trigonometric polynomial
$$\psi_j^N(x,y)=\iint F_N(x-t)F_N(y-u)\psi_j(t,u)\,d\nu_j(u)\,dm_j(t),$$
because $\iint g\psi_j^N=\iint(\sigma_Ng)\psi_jd\nu_jdm_j=f_j(\sigma_Ng)$. Let $V_j=\frac12(1+F_N*\nu_j)\ge\frac12$, $\int V_j=1$. By Hölder with respect to $F_N(y-u)d\nu_j(u)$,
$$\Big|\int F_N(y-u)\psi_j(t,u)d\nu_j(u)\Big|^r\le\big(2V_j(y)\big)^{r-1}\int F_N(y-u)|\psi_j(t,u)|^rd\nu_j(u),$$
so the norm $\|\eta\|_{(j)}:=(\int|\eta|^rV_j^{1-r}dy)^{1/r}$ of the inner integral is $\le2\|\psi_j(t,\cdot)\|_{L^r(\nu_j)}$, and by Minkowski $\int\|\psi^N_j(x,\cdot)\|_{(j)}dx\le2\int\|\psi_j(t,\cdot)\|_{L^r(\nu_j)}dm_j(t)\le2K\|f_j\|\le4K\|f_j^N\|$ for large $N$. As in 4.0 it suffices to prove the inequality for the $f_j^N$. *From now on $f_j,\psi_j$ stand for $f_j^N,\psi_j^N$*: $f_j\ne0$ is a trigonometric polynomial with spectrum in $\{(-m,-n):m,n\ge0\}$, $\psi_j$ is a trigonometric polynomial, $\psi_j-f_j\in\mathcal Z$, and
$$k_j(x):=\|\psi_j(x,\cdot)\|_{(j)}\ \text{ is continuous},\qquad\int k_j\,dx\le4K\|f_j\|_* .\tag{5.1}$$

**5.1. The function $\Psi$.** Define $\Lambda,\lambda_j,M,F(\varepsilon),U_0$ as in 4.1, and put
$$\mathfrak k(x)=\frac1{4K\Lambda}\sum_j\lambda_jk_j(x),\qquad\int\mathfrak k\le\sum\lambda_j^2=1 ;$$
let $\Psi$ be outer with $|\Psi|=U_0+M(1+\mathfrak k)$. Then $|\Psi|$ is continuous, $\ge M$, and $\int|\Psi|\le4M$. With this $\Psi$ define $\mathcal R$, $a(\varepsilon)$, $c_j^x$ as in 4.1 and $C_j^x=(\mathcal R\psi_j)(x,\cdot)$. As in the proof of (4.2), for a.e. $x$
$$a(\varepsilon)(x,\cdot)-\sum\varepsilon_jc_j^x\in H^1_0,\qquad C_j^x-c_j^x\in H^1_0,\qquad\int\|c_j^x\|_Edx\ge\|f_j\|_* .$$
Let $K_j(x)=\|C_j^x\|_{(j)}$ and $\mathcal N(x)=\big(\sum_j\lambda_j^2(K_j(x)/\lambda_j)^{1/2}\big)^2$. **Claim:**
$$\int\mathcal N(x)\,dx\le C_rK\Lambda .\tag{5.2}$$
*Proof.* Apply Lemma 1 with $P=2$, $q=\frac12$, $S=\{1,\dots,n\}$, $m(\{j\})=\lambda_j^2$, $X_j=L^r(\mathbb T,V_jdy)$ (constants $\le A_r$) to $\hat F(x,j)=\Psi(x)^{-1/2}\psi_j(x,\cdot)/(\lambda_jV_j)$. Since $\|\eta/V_j\|_{L^r(V_jdy)}=\|\eta\|_{(j)}$, we have $\int\|\hat F(x,j)\|dm=|\Psi|^{-1/2}\sum\lambda_jk_j=4K\Lambda|\Psi|^{-1/2}\mathfrak k$, and $\|R_-^x\hat F(x,j)\|=|\Psi|^{-1/2}K_j(x)/\lambda_j$. So
$$\int|\Psi|^{-1}\mathcal N^2dx\le C_r\int|\Psi|^{-1}(4K\Lambda\mathfrak k)^2dx\le C_r\frac{(K\Lambda)^2}M\int\mathfrak k\le C_r\frac{(K\Lambda)^2}M,$$
because $|\Psi|\ge M\mathfrak k$. By Cauchy–Schwarz $\int\mathcal N\le(\int|\Psi|)^{1/2}(\int|\Psi|^{-1}\mathcal N^2)^{1/2}\le C_rK\Lambda$. $\square$

**5.2. The weight and $\mathcal S$.** Define $v,G,w$ and $\mathcal S$ as in 4.2 (with the present $V_j$ and $a(\varepsilon)$). The proof of (4.3) used only $|\Psi|\ge U_0$ and $\int|\Psi|\le CM$, so (4.3) holds.

**5.3. Pointwise inequality.** Let $H\ge1$ and $1-q=\big(192\,r'(1+\log H)\big)^{-1}$. **Claim:** for a.e. $x$
$$\sum_j\lambda_j\|c_j^x\|_E\le C\,\mathcal S(x)+\frac2H\,\mathcal N(x),\qquad C\text{ absolute}.\tag{5.3}$$
*Proof.* Fix $x$, and let $\alpha_j=\|c_j^x\|_E$, $J_m$, $p_m$ be as in 4.3. If $2^m<\mathcal N(x)/H$, then $\sum_{J_m}\lambda_j\alpha_j\le2^{m+1}p_m\le\frac{2}{H}\mathcal N(x)p_m$; the sum over these $m$ is at most $\frac2H\mathcal N(x)$.

Let $2^m\ge\mathcal N(x)/H$, $J_m\ne\emptyset$. If $\mathcal N(x)=0$, all $C_j^x$ vanish, so all $\alpha_j=0$ and there is nothing to prove; let $\mathcal N(x)>0$. Since $\sum_j\lambda_j^2(K_j/\lambda_j)^{1/2}=\mathcal N^{1/2}$, Chebyshev's inequality shows that the set of $j$ with $(K_j(x)/\lambda_j)^{1/2}>\frac2{p_m}\mathcal N(x)^{1/2}$ has $\lambda_j^2$-mass $<\frac{p_m}2$. Hence
$$J_m'=\Big\{j\in J_m:K_j(x)\le\frac4{p_m^2}\mathcal N(x)\lambda_j\Big\}\quad\text{satisfies}\quad p'_m:=\sum_{J'_m}\lambda_j^2\ge\frac{p_m}2 .$$
For $j\in J'_m$ the function $2^{-m}C_j^x$ is a lift of $2^{-m}c_j^x$ with $\|2^{-m}C_j^x\|_{(j)}\le\frac{4}{p_m^2}2^{-m}\mathcal N(x)\lambda_j\le\frac{4H}{p_m^2}\lambda_j$. Form $a'_\varepsilon$ as in 4.3 with $J'_m$ instead of $J_m$ and apply Proposition 4 with $J=J_m'$ and $4H/p_m^2$ in place of $K$:
$$2\cdot2^{-mq}\mathcal S(x)^q\ge c\Big(\frac{p_m}2\Big(\frac{p_m^2}{4C_1H}\Big)^{r'}\Big)^{4(1-q)}\Big(\frac{p_m}2\Big)^{1/2}\ge c'p_m^{4(1-q)(1+2r')+\frac12}\ge c'p_m^{9/16};$$
here $(4C_1H)^{4r'(1-q)}=\exp\frac{\log(4C_1)+\log H}{48(1+\log H)}\le C$ and $4(1-q)(1+2r')\le12r'(1-q)\le\frac1{16}$. As in 4.3, $2^mp_m^{4/7}\le C\mathcal S(x)$ for all these $m$, and the sum of $2^{m+1}p_m$ over them is $\le C\mathcal S(x)$. $\square$

**5.4. End of the proof.** Integrating (5.3) and using (4.3), (5.2),
$$\Lambda\le\int\sum_j\lambda_j\|c_j^x\|_Edx\le\frac{C}{1-q}M+\frac{2C_rK}{H}\Lambda .$$
Choose $H=\max(1,4C_rK)$: $\Lambda\le\frac{2C}{1-q}M=C'r'(1+\log H)M\le C'_r(1+\log K)M$. $\blacksquare$

---

## 6. The examples after Definition 2

(i) is clear with $m=u\,dx$, $\nu=V\,dy$, $\psi=F/(u\otimes V)$ (and $\psi=0$ where $uV=0$).

(ii) Let $f$ have rank $\le k$, $f\in A(\mathbb D)^*\otimes W$, $\dim W=d\le k$, with Auerbach basis $(e_i)$ and $e_i^*$ as in Section 1. Then $f=\sum_{i\le d}a_i\otimes e_i$ with $a_i(g)=e_i^*(f(g\otimes\cdot))$, so $\|a_i\|\le\|f\|$. Let $\mu_i$, $\nu_i$ represent $a_i$, $e_i$, $\|\mu_i\|\le\|f\|$, $\|\nu_i\|=1$; $m=\sum|\mu_i|$, $\nu=d^{-1}\sum|\nu_i|$, $\psi=\sum_i\frac{d\mu_i}{dm}(x)\frac{d\nu_i}{d\nu}(y)$. As $|\frac{d\nu_i}{d\nu}|\le d$, $\int\|\psi(x,\cdot)\|_{L^r(\nu)}dm\le d\sum\|\mu_i\|\le d^2\|f\|$.

Thus Corollary 1.2 also follows from Theorem 2; Theorem 1 is not contained in Theorem 2, because for infinite-dimensional $W$ a functional in $A(\mathbb D)^*\otimes W$ need not have a representing measure of comparable norm with "slices" in $W$.

---

## 7. Proof of Theorem 3 and Corollary 3.1

**Lemma 5.** *Let $1<p<\infty$ and let $a_\varepsilon$, $\varepsilon\in\{-1,1\}^n$, be trigonometric polynomials on $\mathbb T$ with $R_-a_\varepsilon=\sum_j\varepsilon_jS_j$ for all $\varepsilon$. Then $\|(\sum|S_j|^2)^{1/2}\|_{L^p(\mathbb T)}\le C_p\|A\|_{L^p(\mathbb T)}$, $A:=(\mathbf E|a_\varepsilon|^{7/8})^{8/7}$.*

*Proof.* The $S_j$ are polynomials in $e^{-iy}$. Let $|S|=(\sum|S_j|^2)^{1/2}$, $\sigma=\|S\|_{L^p}$; assume $\sigma>0$ (then $A\not\equiv0$) and $\|A\|_p=1$. There are $b_j\in L^{p'}$ with $\|(\sum|b_j|^2)^{1/2}\|_{p'}=1$ and $\sum\int S_jb_j=\sigma$. Let $q_j$ be the projection of $b_j$ onto the frequencies $\ge0$. Then $\sum\int S_jq_j=\sigma$, and $|\mathbf q|:=(\sum|q_j|^2)^{1/2}$ satisfies $\|\mathbf q\|_{p'}\le C_p$ (M. Riesz, Marcinkiewicz–Zygmund). As $q_j\in H^{p'}$ are not all $0$, $\log|\mathbf q|\in L^1$; let $O\in H^{p'}$ be outer with $|O|=|\mathbf q|$ and $\varphi_j=q_j/O\in H^\infty$, $\sum|\varphi_j|^2=1$ a.e. Let $U_\varepsilon$ be the functions of Lemma 2 for $(\varphi_j)$.

Put $g_0=(|O|^{p'}+A^p)^{1/2}$, $G=G_{g_0}$, $w=|G|^2$. Then $w\ge|O|^{p'}$, $w\ge A^p$, $\int w\le C_p$, $w>0$ a.e. Let $X_\varepsilon=|a_\varepsilon|w^{-1/p}$. Then
$$\mathbf E X_\varepsilon^{7/8}=(Aw^{-1/p})^{7/8}\le1\ \text{ a.e.},\qquad\int X_\varepsilon w=\int|a_\varepsilon|w^{1/p'}<\infty .$$
For $T\ge1$ let $\tau_\varepsilon$ (the function $\rho$) and $Z_\varepsilon$ be given by Lemma 3 for $X=X_\varepsilon$ and height $T$. By (2.4), $\mathbf E\int Z_\varepsilon^{7/4}w\le C\,\mathbf E\int(X_\varepsilon/T)^{7/8}w\le C_pT^{-7/8}$. Consider $\mathcal I=\mathbf E\int a_\varepsilon\,OU_\varepsilon\tau_\varepsilon\,dy$. As $OU_\varepsilon\tau_\varepsilon\in H^{p'}$, $a_\varepsilon$ may be replaced by $R_-a_\varepsilon$:
$$\mathcal I=\mathbf E\int\sum\varepsilon_jS_j\,OU_\varepsilon-\mathbf E\int\sum\varepsilon_jS_j\,OU_\varepsilon(1-\tau_\varepsilon)=\sigma-\mathcal I_2 .$$
With $\xi=\mathbf E|1-\tau_\varepsilon|^2\le C$, Cauchy–Schwarz in $\varepsilon$ and Hölder in $y$,
$$|\mathcal I_2|\le C\int|S||O|\xi^{1/2}\le C\sigma\Big(\int|O|^{p'}\xi^{p'/2}\Big)^{1/p'}\le C\sigma\Big(\int w\,\xi^{p'/2}\Big)^{1/p'}.$$
Since $\int w\xi\le C\mathbf E\int Z_\varepsilon^{7/4}w\le C_pT^{-7/8}$, $\int w$ is bounded and $\xi\le C$, we get $\int w\xi^{p'/2}\le C_pT^{-\delta}$ with $\delta=\delta(p)>0$. Hence $|\mathcal I_2|\le\sigma/2$ for $T=T(p)$ large. On the other hand
$$|\mathcal I|\le C\,\mathbf E\int|a_\varepsilon||\tau_\varepsilon||O|\le C\int w^{1/p}|O|\,\mathbf E\min(X_\varepsilon,T)\,dy\le CT\Big(\int w\Big)^{1/p}\|O\|_{p'}\le C_p .$$
So $\sigma\le2C_p$. $\square$

**Proof of Theorem 3.** Let $a(\varepsilon)=R_-^xH(\varepsilon)$. For fixed $y$, Lemma 1 with $P=p$, $q=\frac78$, $S=\{\pm1\}^n$, $X_\sigma=\mathbb C$ gives $\int(\mathbf E|a|^{7/8})^{8p/7}dx\le C_p\int(\mathbf E|H|)^pdx$; integrate in $y$. For fixed $x$, $R_-^ya(\varepsilon)(x,\cdot)=\sum\varepsilon_jF_j(x,\cdot)$, and Lemma 5 gives $\int(\sum|F_j|^2)^{p/2}dy\le C_p\int(\mathbf E|a|^{7/8})^{8p/7}dy$; integrate in $x$. $\square$

*Remark.* By Fejér means Theorem 3 extends to all $H(\varepsilon)\in L^p(\mathbb T^2)$.

**Proof of Corollary 3.1.** Let $H(\varepsilon)=\Phi^{-1}F(\varepsilon)\in L^2(\mathbb T^2)$. Multiplication by $\Phi^{-1}\in H^\infty(\mathbb D^2)$ maps $\mathcal Z\cap L^2$ into $\mathcal Z$ (if a frequency has a positive coordinate, it keeps one after addition of an element of $\mathbb Z_+^2$). So $\mathcal KH(\varepsilon)=\sum\varepsilon_j\mathcal K(\Phi^{-1}f_j)$, and Theorem 3 with $p=2$ gives
$$\iint\sum|\mathcal K(\Phi^{-1}f_j)|^2\le C\iint(\mathbf E|\Phi^{-1}F(\varepsilon)|)^2\le C\iint|\Phi|^2 .$$
Let $\psi_j=\Phi\,\mathcal K(\Phi^{-1}f_j)=f_j-\Phi(1-\mathcal K)(\Phi^{-1}f_j)\in f_j+\mathcal Z$. Then $\iint(\sum|\psi_j|^2)^{1/2}\le\|\Phi\|_2\,\|(\sum|\mathcal K(\Phi^{-1}f_j)|^2)^{1/2}\|_2\le C\iint|\Phi|^2$, and $(\sum\|f_j\|_*^2)^{1/2}\le(\sum\|\psi_j\|_1^2)^{1/2}\le\iint(\sum|\psi_j|^2)^{1/2}$. $\square$

---

## 8. What this does and does not settle

**8.1. Not settled.** Neither (a) nor (b). For general $f_1,\dots,f_n\in A(\mathbb D^2)^*$ the theorems give nothing, because approximation by functionals of finite rank (or by polynomials) makes $k$ (or $K$) tend to infinity. More precisely, *(b) is equivalent to Corollary 1.2 with a constant independent of $k$, and also to Theorem 2 (for one fixed $r$) with a constant independent of $K$*: by 4.0 it is enough to consider polynomials $f_j$, and these have finite rank and are $(r,K)$-dominated for some finite $K$. I do not know whether the logarithm is an artefact of the method.

**8.2. What is new information about (a).** Suppose $A(\mathbb D^2)^*$ has no finite cotype, i.e. for some $C_0$ and all $n$ there are $f_1,\dots,f_n$ with $\|f_j\|\ge1$ and $\sup_\pm\|\sum\pm f_j\|\le C_0$. By Corollary 1.3 and Theorem 2, for each $n$ more than half of the $f_j$ must have rank $>\exp(c\sqrt n/C_0-1)$, and must fail to be $(r,\exp(c_r\sqrt n/C_0-1))$-dominated. In particular no lifting $F(\varepsilon)$ of $\sum\varepsilon_jf_j$ with $\mathbf E\|F(\varepsilon)\|_1\le C_0$ can satisfy $\mathbf E|F(\varepsilon;x,y)|\le e^{c\sqrt n/C_0-C}\,u(x)V(y)$ with probability densities $u,V$. So a counterexample cannot be built from functionals of moderate complexity: the variables $x$ and $y$ must be strongly coupled under the density $\mathbf E|F(\varepsilon)|$ (for instance concentrated near a diagonal, at a scale exponentially small in $\sqrt n$).

**8.3. Relation to known results.**

* *Bourgain's remark* (Trans. AMS 286 (1984), Section 6, after Problem 1): the cotype-2 inequality holds for elements $\sum_\alpha x_\alpha\otimes y_\alpha$ with all $y_\alpha$ in one *fixed reflexive subspace* of $A(\mathbb D)^*$ (with a constant depending on it). Theorem 1 allows a different subspace $W_j$ for each $j$. By Bourgain, Acta Math. 152 (1984), Corollary 2.8, every operator from $A(\mathbb D)$ into a space $Y$ of finite cotype is $s$-summing for some $s<\infty$; hence (by a direct sum argument for the uniformity) if $W_j^*$ has cotype $q<\infty$ with constant $\le B$ for all $j$, then all $W_j$ are $(s,K)$-summing with $s,K$ depending on $q,B$ only, and Theorem 1 gives a constant $C(q,B)$.
* *$\ell^1$-multipliers of $A(\mathbb D^2)$.* If $\sum|\lambda_{mn}||\hat g(m,n)|\le\|g\|_\infty$ for all $g\in A(\mathbb D^2)$, then all signed sums of the elementary tensors $\lambda_{mn}e^{-imx}\otimes e^{-iny}$ have norm $\le1$, so Corollary 1.1 gives $(\sum|\lambda_{mn}|^2)^{1/2}\le C$. This is Kislyakov's theorem (another proof is in Section 6 of the paper of Bourgain just quoted). Corollary 1.1 extends it from characters to arbitrary elementary tensors.
* *Corollary 1.1 is not a formal consequence of properties of the factors.* Kislyakov (ESI preprint 711, Section 11) considers $C_E(\mathbb T)$ with $E=\mathbb Z_+\cup\{-2^n:n>0\}$. Both $A(\mathbb D)$ and $C_E(\mathbb T)$ satisfy Grothendieck's theorem and have duals of cotype 2, but in the dual of $A(\mathbb D)\otimes_\varepsilon C_E(\mathbb T)=C_{\mathbb Z_+\times E}(\mathbb T^2)$ the functionals $g\mapsto\hat g(2^n,-2^n)$, which are elementary tensors of norm 1, satisfy $\|\sum\pm\cdot\|\le C$ for all choices of signs (restriction of the spectrum to the antidiagonal is a convolution with a measure, and $\{2^n\}$ is a Sidon set). So the analogue of Corollary 1.1 fails for the pair $(A(\mathbb D),C_E(\mathbb T))$.
* I have not found Theorems 1–3 or Corollary 1.1 in the literature that I could access (list in `NOTE.md`); this is not a proof of novelty.

**8.4. Where the method stops.** The proof projects first in $x$ with values in $L^q(\Omega\times\mathbb T_y,w\,dy)$, $q<1$. The Bourgain–Davis inequality requires that the reference measure $w(y)dy$ be the same for all $x$; the log-loss is the price for replacing the true density $\mathbf E|F(\varepsilon;x,\cdot)|$, which varies with $x$, by a fixed one. For the densities $\delta^{-1}1_{\{|x-y|<\delta\}}$ the price is $\log(1/\delta)$. Multiplying instead by functions analytic in both variables (Corollary 3.1) does not help for such densities: if $\Phi^{\pm1}\in H^\infty(\mathbb D^2)$ and $|\Phi|^2\ge\delta^{-1}1_{\{|x-y|<\delta\}}$, then $\iint|\Phi|^2\ge\delta^{-1}$. (On each slice $\zeta\mapsto\Phi(\zeta e^{ix},\zeta e^{iy})$ the function $\log|\Phi|$ is bounded and harmonic, so its mean over almost every slice is $\log|\Phi(0)|$; the slices with $|x-y|<\delta$ give $|\Phi(0)|^2\ge\delta^{-1}$, and $\iint|\Phi|^2\ge|\Phi(0)|^2$.) See `NOTE.md` for further obstacles.

---

## 9. For the referee: delicate points, and the strongest reasons to doubt

1. *Lemma 1 with the constant $C/(1-q)$.* The whole logarithm in Theorems 1, 2 comes from here. The point is Jensen's inequality for the concave function $t^q$ on the probability space $S$, after (2.1).
2. *Lemma 3, (2.4).* It uses that $\arg(G_f^{7/4}G^{1/4})\in[\frac{5\pi}8,\pi]$ in absolute value when $|\arg G_f|\ge\frac{3\pi}7$. It is what makes cutoffs available for weights without any doubling or $A_\infty$ property. (`num/check_cutoff.py` tested (2.4) on random rough data: largest ratio about 6.5, the proof gives about 60. This is a sanity check, not a part of the proof.)
3. *Proposition 4, Steps 2–4.* $R$ may be arbitrarily large; the growth condition (3.5) is used three times (lower bound, tail of $h$, tail of $|\kappa|$). The order of choice of constants is $C_4,C_5,c_1,C_1$; then $L_1,c_2$; then $L$; then $C_7$. None of them depends on $r,K,q,J$.
4. *Independence of $w$ of $x$* in 4.2, and the fact that $c_j^x\in W_j$ for a.e. $x$, are the only places where the tensor structure of $f_j$ is used.
5. *Strongest reason to doubt the value of the result:* the constant deteriorates exactly where the open problem begins. *Strongest reason to doubt its correctness:* Proposition 4 is a new argument that was checked by nobody but its author; the reader should verify Step 6, in particular the replacement of $a_\omega$ by $\sum\varepsilon_j\kappa_j$ under the integral against $U_\omega\vartheta\rho\tau_\omega\in H^\infty$ and the bound of $\mathcal I_2$.

---

## 10. Sources used in proofs or comparisons (all read at the places quoted, copies in `refs/`)

* J. Bourgain, *Some results on the bidisc algebra*, Astérisque 131 (1985), 279–298: the problem.
* J. Bourgain, *New Banach space properties of the disc algebra and $H^\infty$*, Acta Math. 152 (1984), 1–48: cotype 2 of $L^1/H^1_0$, Corollary 2.8.
* J. Bourgain, *Bilinear forms on $H^\infty$ and bounded bianalytic functions*, Trans. AMS 286 (1984), 313–337: Section 6 (Problem 1, the remark following it, $\ell^1$-multipliers).
* J. Bourgain, W. J. Davis, *Martingale transforms and complex uniform convexity*, Trans. AMS 294 (1986): Section 2 (Lemma 1 here; a complete proof is given above).
* S. V. Kislyakov, ESI preprint 711, Section 11 (the example in 8.3).
* Standard facts used without proof: Kolmogorov and M. Riesz theorems, Calderón–Zygmund decomposition, Fefferman–Stein inequality, Marcinkiewicz–Zygmund and Khinchin–Kahane inequalities, F. and M. Riesz theorem, Auerbach's lemma, Hahn–Banach.
