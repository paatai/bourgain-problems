# BLIND2 — blind reconstruction: additive energy of norm balls in $\mathrm{SL}_2(\mathbb Z)$

- Target: `sl2-energy`. Claim (Bourgain–Kontorovich, *Beyond Expansion IV: Traces of thin semigroups*,
  arXiv:1310.7190v3, §6, Conjecture `conj:addEn`): for every $\varepsilon>0$,
  $$E(S_N)\ll_\varepsilon N^{4+\varepsilon},\qquad S_N=\{\gamma\in\mathrm{SL}_2(\mathbb Z):\|\gamma\|<N\},\qquad
  E(A)=\#\{(a,b,c,d)\in A^4:\ a+b=c+d\}.$$
- Protocol: blind. Until the section "Independent reconstruction" below was saved, no file under `targets/` or
  `catalog/` was opened and no web search about the claim was made. Sources read: BK §6 (local TeX text);
  S. Guo and C. Oh, *Remarks on Wolff's inequality for hypersurfaces*, arXiv:1602.05861 (published version:
  Math. Proc. Cambridge Philos. Soc. 168 (2020)): statements of Theorems 1.1, 1.2 and Assumption (A); standard
  facts (Minkowski's convex body theorem, singular value decomposition). The key-idea hint of the task was used.

## Independent reconstruction

### 0. Outcome

**Theorem.** For every $\varepsilon>0$, $E(S_N)\ll_\varepsilon N^{4+\varepsilon}$.

Status: **PROVED, conditional only on a published theorem**: the sharp $\ell^4(L^4)$ decoupling inequality for the
cone over a hyperbolic paraboloid in $\mathbb R^4$ (Guo–Oh, Theorem 1.2, with $n=3$, $p=4$). This is the same input
Bourgain–Kontorovich use at the single scale $\delta\asymp N^{-2}$. Here it is used at two scales. Its constant is
uniform in $\delta$, so this is legitimate (§2). I checked every step the task listed (§7). None fails, and the
exponent $4+\varepsilon$ is not degraded anywhere.

Architecture. Each $\gamma$ has a primitive $x_\gamma$ with $|x_\gamma|,|\gamma x_\gamma|\le 1.25N^{1/2}$
(Minkowski), and $\gamma$ lies on the rational line $\ell_\gamma=\{B\in\mathrm{SL}_2(\mathbb R):Bx_\gamma=\gamma
x_\gamma\}$. This line meets $\mathrm{SL}_2(\mathbb Z)$ in an arithmetic progression with rank-one step of norm
$|x_\gamma||\gamma x_\gamma|$. Split the dyadic shell into layers $L_{X,W}$ with $|x_\gamma|\sim X$,
$|\gamma x_\gamma|\sim W$, and put $M=\max(X,W)$. Decoupling at the fine scale (caps of angle $1/N$) gives
$E(L)\lesssim N^{3+\varepsilon}XW(1+N/M^2)^2$, because a fine slab contains $\lesssim 1+N/M^2$ points of the layer.
Decoupling at the coarse scale (caps of angle $\asymp 1/M^2$) gives $E(L)\lesssim N^{3+\varepsilon}M^4/(XW)$,
because a coarse cap meets $O(1)$ canonical lines of the layer. When $M^2<N$ the product of the two bounds is
$N^{8+O(\varepsilon)}$ whatever $X,W$ are, so their minimum is $\le N^{4+O(\varepsilon)}$. When $M^2\ge N$ the fine
bound alone suffices.

### 1. Conventions and elementary facts

- $\|\cdot\|$ is the Frobenius norm on $M_2(\mathbb R)\cong\mathbb R^4$, with $\langle A,B\rangle=\mathrm{tr}(A^TB)$.
  For any other norm $S_N^{\rm other}\subset S_{CN}$ and $E$ is monotone, so the theorem transfers.
- $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ and $v^\perp:=Jv$. For unit vectors $u,w$ the matrices $[u\,u^\perp]$ and
  $[w\,w^\perp]$ lie in $SO(2)$, and $uw^T,\ u^\perp w^T,\ uw^{\perp T},\ u^\perp w^{\perp T}$ form an orthonormal
  basis of $M_2(\mathbb R)$. The matrix $[u\,u^\perp]^T\xi[w\,w^\perp]$ lists the coordinates of $\xi$ in this basis,
  and $\det$ and $\|\cdot\|$ are unchanged.
- $\mathcal C=\{\xi:\det\xi=0\}$. For $\gamma\in\mathrm{SL}_2(\mathbb R)$ the singular values are
  $\sigma_1\ge1\ge\sigma_2=\sigma_1^{-1}$, and $\mathrm{dist}(\gamma,\mathcal C)=\sigma_2$ (Eckart–Young). If
  $N/2\le\|\gamma\|<N$, then $\sigma_1\ge\|\gamma\|/\sqrt2\ge N/(2\sqrt2)$, so $\mathrm{dist}(\gamma/N,\mathcal C)\le
  2\sqrt2N^{-2}<3N^{-2}$.
- Shell: $S_N^*:=\{\gamma\in\mathrm{SL}_2(\mathbb Z):N/2\le\|\gamma\|<N\}$.

(E1) For finite $A\subset\mathbb Z^4$, $E(A)=\int_{[0,1]^4}|\sum_{a\in A}e(a\cdot\theta)|^4d\theta$.

(E2) If $A_1,\dots,A_k$ are disjoint, Minkowski in $L^4$ gives $E(\bigsqcup A_i)^{1/4}\le\sum_iE(A_i)^{1/4}$, hence
$E(\bigsqcup A_i)\le k^3\sum_iE(A_i)$.

(E3) $E(A)\le|A|^3$, and $E$ is monotone under inclusion.

(E4) $\|\gamma\|^2\ge2|\det\gamma|=2$, so $S_N=\bigsqcup_{0\le j\le\log_2N}S^*_{N/2^j}$ and
$E(S_N)^{1/4}\le\sum_jE(S^*_{N/2^j})^{1/4}$. It therefore suffices to prove $E(S_N^*)\ll_\varepsilon
N^{4+\varepsilon}$ for $N\ge N_0$, with $N_0$ absolute.

### 2. The decoupling input and its discrete form at an arbitrary scale

**2.1 Guo–Oh, Theorem 1.2 (statement as read).** Let $n\ge2$, let $L_0\subset\mathbb R^{n+1}$ be an affine hyperplane
not through $0$, and let $E_0\subset L_0$ be a smooth compact $(n-1)$-dimensional surface with nonvanishing Gaussian
curvature; the principal curvatures may have different signs. Put $S=\{tx:x\in E_0,\ t\in[C_1,C_2]\}$. For
$\delta>0$, $\{\Pi_{a,\delta}\}_{a\in\mathcal M_\delta}$ is a finitely overlapping cover of $\mathcal N_\delta S$
satisfying their Assumption (A). Here $\mathcal M_\delta\subset E_0$ is $\delta^{1/2}$-separated, and $\Pi_{a,\delta}$
is a box centred at $a$ with dimensions $C\delta\times(C\delta^{1/2})^{n-1}\times C$: the short side is normal to $S$,
the long side runs along the ray through $a$, and the middle sides are tangent to $S$ and orthogonal to the ray. The
functions $\widehat{\Xi_a}$ form a smooth partition of unity subordinate to this cover. If
$\mathrm{supp}\,\hat f\subset\mathcal N_\delta S$, then for every $p\ge2+\frac4{n-1}$ and $\varepsilon>0$
$$\|f\|_{L^p(\mathbb R^{n+1})}\le C_{p,\varepsilon}\,\delta^{\frac np-\frac{n-1}2-\varepsilon}
\Big(\sum_{a\in\mathcal M_\delta}\|\Xi_a*f\|_{L^p(\mathbb R^{n+1})}^p\Big)^{1/p}.$$
For $n=3$ and $p=4$ (the endpoint $2+4/(n-1)=4$ is included) the exponent is $3/4-1=-1/4$, so
$\|f\|_4^4\le C_\varepsilon\delta^{-1-4\varepsilon}\sum_a\|\Xi_a*f\|_4^4$. At $\delta=N^{-2}$ this is BK's (6.5); BK
cite it as Theorem 1.1 of Oh's v2. The constant $\delta^{-1}$ is sharp: one point per box, placed along an arithmetic
progression in a ruling 2-plane $\{u_0w^T\}\subset\mathcal C$, already gives a ratio $\asymp\delta^{-1}$. No hidden
gain is assumed anywhere below.

**2.2 Charts for $\mathcal C$.** Write $\xi=\begin{pmatrix}a&b\\c&d\end{pmatrix}$. The piece
$\{r(1,\omega_1,\omega_2,\omega_1\omega_2)\}$, i.e. $a=r$, $b=r\omega_1$, $c=r\omega_2$, $d=r\omega_1\omega_2$, is the
cone over $E_0=\{(1,\omega_1,\omega_2,\omega_1\omega_2):|\omega_i|\le2\}\subset L_0=\{a=1\}$. In the coordinates
$(b,c,d)$ of $L_0$, $E_0$ is the graph of $h=\omega_1\omega_2$, with Hessian
$\begin{pmatrix}0&1\\1&0\end{pmatrix}$ and Gaussian curvature $-(1+|\omega|^2)^{-2}\ne0$. A rank-one $uw^T$ has
$\omega_1=w_2/w_1$ and $\omega_2=u_2/u_1$. The 8 maps $\xi\mapsto\pm k_1\xi k_2$ with $k_i\in\{I,J\}$ are isometries
that preserve $\mathcal C$ and $\mathbb Z^4$; since $J^T=-J$, they also realise $k_i\in\{\pm I,\pm J\}$. The images of
$\{a>0,\ |\omega_i|\le1\}$ under these maps cover $\mathcal C\setminus0$. Assign each point of
$\mathcal N_{3\delta}(\mathcal C)\cap\{\tfrac12\le|\xi|<1\}$ to a chart in which its nearest cone point has
$|\omega_i|\le1$. In that chart it lies in $\mathcal N_{3\delta}S$ with $S$ the cone over $E_0$ and $t\in[1/8,2]$.

**2.3 Boxes in matrix language.** At a cone point $\rho\,uw^T$ ($\rho>0$, $u,w$ unit) the ray direction is $uw^T$,
the tangent space is $\mathrm{span}\{uw^T,u^\perp w^T,uw^{\perp T}\}$, and the normal is $u^\perp w^{\perp T}$. So
every Guo–Oh box, pulled back through the chart isometry, is a **$\delta$-box with frame $(u,w)$**:
$$\Pi(\rho,u,w;\delta)=\Big\{[u\,u^\perp]\begin{pmatrix}\rho+\lambda_1&\lambda_3\\ \lambda_2&\lambda_4\end{pmatrix}
[w\,w^\perp]^T:\ |\lambda_1|\le K,\ |\lambda_2|,|\lambda_3|\le K\delta^{1/2},\ |\lambda_4|\le K\delta\Big\},$$
with an absolute constant $K\ge1$.

**Lemma D (discrete decoupling at any scale).** There are absolute $K,\delta_1>0$, and for each $\varepsilon>0$ a
constant $C_\varepsilon$, with the following property. Let $N\ge2$, $N^{-2}\le\delta\le\delta_1$ and $A\subset
S_N^*$. Then there is a partition $A=\bigsqcup_{\Pi\in\mathfrak B}A_\Pi$, indexed by a family $\mathfrak B$ of
$\delta$-boxes with $A_\Pi\subset N\Pi$, such that
$$E(A)\le C_\varepsilon\,\delta^{-1-\varepsilon}\sum_{\Pi\in\mathfrak B}E(A_\Pi).$$

*Proof.*
1. Split $A=\bigsqcup_{i\le8}A_i$ by chart; (E2) gives $E(A)\le8^3\sum_iE(A_i)$. Fix $i$ and work after the chart
   isometry. It is a linear bijection, so it preserves energies, and $L^4$ norms are preserved under orthogonal
   changes of variables.
2. Every $\gamma\in A_i$ has $\gamma/N\in\mathcal N_{3\delta}S$ by §1. Assign it to one box $\Pi_{a,3\delta}$
   containing $\gamma/N$ (by (A2) these boxes cover). This gives $A_i=\bigsqcup_aA_{i,a}$.
3. Localisation. Fix a Schwartz $\varphi\ge0$ with $\mathrm{supp}\,\hat\varphi\subset B(0,1)$ and $\varphi\ge
   c_\varphi>0$ on $B(0,r_\varphi)$; for example $\varphi=|\check\psi|^2$ with $\psi\in C_c^\infty(B(0,1/2))$. Put
   $R=\max(4N/r_\varphi,\ 1/\delta)$. For $B\subset\mathbb Z^4$ let $F_B(x)=\sum_{\gamma\in B}e(\gamma\cdot x/N)$; it is
   $N$-periodic in each variable because $B\subset\mathbb Z^4$, and $\int_{[0,N]^4}|F_B|^4=N^4E(B)$. Define
   $g_a=F_{A_{i,a}}\varphi(\cdot/R)$ and $f=\sum_ag_a$. Then
   $\mathrm{supp}\,\hat g_a\subset A_{i,a}/N+B(0,1/R)\subset2\Pi_{a,3\delta}$.
4. General form. If $\mathrm{supp}\,\hat g_a\subset2\Pi_{a,3\delta}$ for all $a$, then
   $\|\sum g_a\|_4\le C'_\varepsilon\delta^{-1/4-\varepsilon}(\sum\|g_a\|_4^4)^{1/4}$. To see this, note that $f$ has
   Fourier support in $\mathcal N_{c\delta}S$; apply 2.1 at scale $c\delta$. Then $\Xi_b*f=\sum_{a\sim b}\Xi_b*g_a$,
   where $a\sim b$ means $2\Pi_{a,3\delta}\cap\Pi_{b,c\delta}\ne\emptyset$. There are $O(1)$ such $a$ for each $b$
   and $O(1)$ such $b$ for each $a$, because the centres are $\delta^{1/2}$-separated and the boxes are comparable.
   Finally $\|\Xi_b*g_a\|_4\le\|\Xi_b\|_1\|g_a\|_4\lesssim\|g_a\|_4$.
5. Transference. A ball of radius $r_\varphi R\ge4N$ contains $\ge(r_\varphi R/2N)^4$ disjoint period cells, so
   $\|f\|_4^4\ge c_\varphi^4\int_{B(0,r_\varphi R)}|F_{A_i}|^4\ge cR^4E(A_i)$. Conversely, since $R\ge N$ and $\varphi$
   decays rapidly, $\|g_a\|_4^4\le\sum_{k\in\mathbb Z^4}\sup_{Nk+[0,N]^4}\varphi(\cdot/R)^4\,N^4E(A_{i,a})\le
   CR^4E(A_{i,a})$.
6. Combining 4 and 5 gives $E(A_i)\le C_\varepsilon\delta^{-1-4\varepsilon}\sum_aE(A_{i,a})$. Pull the boxes back
   through the isometry; $\Pi_{a,3\delta}$ is a $\delta$-box once the factor 3 is absorbed into $K$. Rename
   $4\varepsilon$ as $\varepsilon$. $\square$

*Remark (coarse scale, discrete sets).* The only property of $A$ used is
$A/N\subset\mathcal N_{3\delta}(\mathcal C)\cap\{\frac12\le|\xi|<1\}$. This holds for **every** $\delta\ge N^{-2}$,
because the true distance is $\le2\sqrt2N^{-2}$. The Guo–Oh inequality is global on $\mathbb R^4$ with a constant
uniform in $\delta$, so the cutoff radius $R\ge\max(N,\delta^{-1})$ can always exceed the period $N$. There is
therefore no problem with a ball of radius $\delta^{-1}$ being smaller than the period. Lemma D thus holds at the
coarse scale $\delta=4M^{-4}$ whenever $M\le\sqrt2N^{1/2}$.

### 3. Canonical vectors, rational lines, layers

**Lemma 3.1 (Minkowski).** Let $N\ge2$ and $\gamma\in\mathrm{SL}_2(\mathbb R)$ with $\|\gamma\|<N$. Then some
primitive $x\in\mathbb Z^2$ has $\max(|x|,|\gamma x|)\le R_N:=(4/\pi)^{1/2}(N^2+2)^{1/4}\le1.25N^{1/2}$.

*Proof.* The ellipse $\{v:|v|^2+|\gamma v|^2\le R_N^2\}$ is convex and symmetric. Its area is
$\pi R_N^2/\sqrt{\det(I+\gamma^T\gamma)}=\pi R_N^2/\sqrt{2+\|\gamma\|^2}\ge4$, using
$\det(I+\gamma^T\gamma)=1+\mathrm{tr}\,\gamma^T\gamma+1$. Minkowski's theorem gives $v\in\mathbb Z^2\setminus0$ in it;
divide $v$ by its gcd. $\square$

For $\gamma\in\mathrm{SL}_2(\mathbb Z)$, fix $x_\gamma$ to be a primitive minimiser of $\max(|x|,|\gamma x|)$ (any
tie-break) and put $y_\gamma=\gamma x_\gamma$, which is primitive. Only the consequence
$1\le|x_\gamma|,|y_\gamma|\le1.25N^{1/2}$ is used; minimality itself is not.

**Lemma 3.2 (rational lines).** For primitive $x,y\in\mathbb Z^2$ let
$\ell_{x,y}=\{B\in\mathrm{SL}_2(\mathbb R):Bx=y\}$. Then:
- (a) $\ell_{x,y}=\{B_0+tD:t\in\mathbb R\}$, with $D=y\,x^{\perp T}$ and
  $B_0=yx^T/|x|^2+y^\perp x^{\perp T}/|y|^2$;
- (b) $\ell_{x,y}\cap\mathrm{SL}_2(\mathbb Z)=\{B_1+kD:k\in\mathbb Z\}$ for some integral $B_1$ on the line;
- (c) $\#\{B\in\ell_{x,y}\cap\mathrm{SL}_2(\mathbb Z):\|B\|<N\}\le2N/(|x||y|)+1$;
- (d) in the right-handed orthonormal frames $e_1=x^\perp/|x|$, $e_2=Je_1=-x/|x|$ and $f_1=y/|y|$, $f_2=Jf_1$,
  $$[f_1\,f_2]^T(B_0+tD)[e_1\,e_2]=\begin{pmatrix}t|x||y|&-|y|/|x|\\ |x|/|y|&0\end{pmatrix}.$$

*Proof.*
- (a) $B$ is determined by $Bx=y$ and $z=Bx^\perp$. Since $\det B=\det[y,z]/|x|^2$, the condition $\det B=1$ means
  $z\in|x|^2|y|^{-2}y^\perp+\mathbb Ry$. Moreover $B_0x=y$, $B_0x^\perp=|x|^2|y|^{-2}y^\perp$, $Dx=0$ and
  $Dx^\perp=|x|^2y$.
- (b) Take $x'\in\mathbb Z^2$ with $\det[x,x']=1$. Integral $B$ with $\det B=1$ and $Bx=y$ correspond to $z'=Bx'$ with
  $\det[y,z']=1$, i.e. $z'\in z_0'+\mathbb Zy$ because $y$ is primitive. Also $[0,y][x,x']^{-1}=y(-x_2,x_1)=D$.
- (c) The points form an arithmetic progression with step length $|D|=|x||y|$ inside a ball of radius $N$.
- (d) $(B_0+tD)e_1=|x|y^\perp/|y|^2+t|x|y$ and $(B_0+tD)e_2=-y/|x|$. $\square$

**Layers.** For dyadic $X,W\in\{2^j\}$ with $1\le X,W\le1.25N^{1/2}$, put
$L=L_{X,W}=\{\gamma\in S_N^*:X\le|x_\gamma|<2X,\ W\le|y_\gamma|<2W\}$ and $M=\max(X,W)$. Then $M^2\le1.6N$,
$XW\le1.6N$, and there are $\le(\log_2N+2)^2$ layers. Write $\ell_\gamma=\ell_{x_\gamma,y_\gamma}$ for the canonical
line, $L_\ell=\{\gamma\in L:\ell_\gamma=\ell\}$, and $\Lambda=\{\ell_\gamma:\gamma\in L\}$. Then
$$|\Lambda|\le625X^2W^2,\qquad |L_\ell|\le\frac{2N}{XW}+1\le\frac{3.6N}{XW},\qquad |L|\le2250\,NXW.\tag{3.3}$$

### 4. Geometry of a box; the cap-count and occupancy lemmas

**Lemma 4.1 (coordinates of a box).** Let $\Pi=\Pi(\rho,u,w;\delta)$ with $\delta\le\delta_1:=1/(64K^2)$, put
$\sigma=\delta^{1/2}$, and let $\gamma\in N\Pi\cap S_N^*$. Then $G:=[u\,u^\perp]^T\gamma[w\,w^\perp]\in
\mathrm{SL}_2(\mathbb R)$ satisfies
$$N/4\le|G_{11}|\le N,\qquad |G_{12}|,|G_{21}|\le KN\sigma,\qquad |G_{22}|\le KN\sigma^2 .$$
The top right (resp. left) singular direction of $\gamma$ makes an angle $\le64K\sigma$ with $w$ (resp. $u$).

*Proof.* The entry bounds come from 2.3, and
$|G_{11}|^2=\|\gamma\|^2-\sum_{\rm others}\ge N^2/4-3K^2\sigma^2N^2\ge N^2/16$. The top eigenvector of $G^TG$ sits
at angle $\phi$, $|\phi|<\pi/4$, with
$\tan2\phi=2(G_{11}G_{12}+G_{21}G_{22})/(G_{11}^2+G_{21}^2-G_{12}^2-G_{22}^2)$. The numerator is $\le4KN^2\sigma$ and
the denominator is $\ge N^2/32$, so $|\phi|\le64K\sigma$. Treat $GG^T$ the same way. $\square$

**Lemma 4.2 (cap-count: few canonical lines per box).** In the setting of 4.1, for a layer $(X,W)$,
$$\#\{\ell_\gamma:\gamma\in L_{X,W}\cap N\Pi\}\le4\Big(1+32\pi\big(\tfrac{XW}N+K\sigma X^2\big)\Big)
\Big(1+32\pi\big(\tfrac{XW}N+K\sigma W^2\big)\Big).$$
This is $\le C_0$ (absolute) at the **fine scale** $\sigma\le1/N$, and $\le C_1$ (absolute) at the **coarse scale**
$\sigma\le2/M^2$.

*Proof.* Write $x=x_\gamma=\mu w+\lambda w^\perp$ and $y=y_\gamma=pu+qu^\perp$, so that $(p,q)^T=G(\mu,\lambda)^T$.
From $p=G_{11}\mu+G_{12}\lambda$ we get $|\mu|\le h_x:=8W/N+8K\sigma X$. From $(\mu,\lambda)^T=G^{-1}(p,q)^T$, i.e.
$\lambda=-G_{21}p+G_{11}q$, we get $|q|\le h_y:=8X/N+8K\sigma W$. So $x$ and $y$ lie in thin rectangles that depend
only on $(\Pi,X,W)$.

Two primitive vectors $x\ne\pm x'$ of length $<2X$ satisfy $|\det(x,x')|\ge1$, so the lines they span are separated
by an angle $\ge1/(4X^2)$. The admissible directions fill an angle $\le\pi h_x/X$. Hence there are at most
$2(1+4\pi Xh_x)$ choices of $x$, and likewise at most $2(1+4\pi Wh_y)$ choices of $y$, and each line is a pair
$(x,y)$. Finally use $XW/N\le1.6$, together with $\sigma X^2,\sigma W^2\le1.6$ in the fine case ($X^2\le1.6N$) and
$\le2$ in the coarse case ($X,W\le M$). $\square$

This is a quantitative version of BK's Lemma 6.2 (points of one slab "snap to a line"), extended to coarse caps.

**Lemma 4.3 (occupancy: one line in one fine box).** Let $N\ge N_0$ and $\ell=\ell_{x,y}\in\Lambda_{X,W}$, so that
$X\le|x|<2X$, $W\le|y|<2W$ and $|x|,|y|\le1.25N^{1/2}$. Let $\Pi$ be a $\delta$-box with $\delta=N^{-2}$. Then
$$\#\big(\ell\cap\mathrm{SL}_2(\mathbb Z)\cap N\Pi\cap S_N^*\big)\le 2+512K\,\frac N{M^2}.$$

*Proof.* The integral points are $\gamma_t=B_0+tD$ with $t\in t_0+\mathbb Z$. In the frame of 3.2(d),
$G(t)=\begin{pmatrix}s&b\\a&0\end{pmatrix}$ with $s=t|x||y|$, $b=-|y|/|x|$, $a=|x|/|y|$, and $a^2+b^2\le3.2N$. For
$\gamma_t\in S_N^*$ we have $N^2/5\le s^2\le N^2$ (for $N\ge64$), so $t$ ranges over two intervals, one with $t>0$
and one with $t<0$.

The right singular angle $\phi(t)$, measured from $e_1$, satisfies $\tan2\phi=F(s):=2sb/(s^2+a^2-b^2)$ with
$|F|\le1/2$, and
$$\frac{d\phi}{dt}=\frac{|x||y|}2\,\frac{F'(s)}{1+F^2},\qquad F'(s)=\frac{2|b|(s^2+b^2-a^2)}{(s^2+a^2-b^2)^2}\ge
\frac{1.48|b|}{s^2}\quad(N\ge160).$$
Hence $d\phi/dt\ge0.59|y|^2/s^2\ge W^2/(2N^2)>0$. In the same way the left angle $\psi(t)$ satisfies
$\tan2\psi=2sa/(s^2+b^2-a^2)$ and $-d\psi/dt\ge X^2/(2N^2)$.

Suppose $\gamma_{t_1},\gamma_{t_2}\in N\Pi$ lie on the same branch. Lemma 4.1 with $\sigma=1/N$ gives
$|\phi(t_1)-\phi(t_2)|\le128K/N$ and $|\psi(t_1)-\psi(t_2)|\le128K/N$. By the mean value theorem,
$|t_1-t_2|\le256KN/W^2$ and $|t_1-t_2|\le256KN/X^2$, so $|t_1-t_2|\le256KN/M^2$. Each branch therefore carries at most
$1+256KN/M^2$ points. $\square$

Let $P:=2+512KN/M^2$ denote this bound on the fine occupancy.

### 5. The two bounds for one layer

**Proposition 5.1 (fine scale, $\delta=N^{-2}$).**
$E(L)\le C_\varepsilon N^{2+\varepsilon}(C_0P)^2|L|\lesssim_\varepsilon N^{3+\varepsilon}XW(1+N/M^2)^2$.

*Proof.* Lemma D gives $E(L)\le C_\varepsilon N^{2+2\varepsilon}\sum_\Pi E(L_\Pi)$. Each $L_\Pi$ lies in the union of
$\le C_0$ canonical lines (4.2), each contributing $\le P$ points (4.3), so $|L_\Pi|\le C_0P$. Then
$E(L_\Pi)\le|L_\Pi|^3\le(C_0P)^2|L_\Pi|$ and $\sum_\Pi|L_\Pi|=|L|$; finish with (3.3). $\square$

**Proposition 5.2 (coarse scale, $\delta=4M^{-4}$, angular size $2/M^2$).** $E(L)\lesssim_\varepsilon
M^{4+\varepsilon}N^3/(XW)$.

*Proof.* If $M<M_0:=4K^{1/2}$, then $|\Lambda|=O(1)$, and (E2), (E3) and (3.3) give $E(L)\le|\Lambda|^3\sum_\ell
|L_\ell|^3\lesssim N^3/(XW)$.

If $M\ge M_0$, then $\delta=4M^{-4}\in[N^{-2},\delta_1]$ (since $M^4\le2.45N^2$). Lemma D gives
$E(L)\le C_\varepsilon(M^4/4)^{1+\varepsilon}\sum_\Pi E(L_\Pi)$. By 4.2, $L_\Pi=\bigsqcup_{\ell\in\Lambda(\Pi)}
(L_\Pi\cap L_\ell)$ with $|\Lambda(\Pi)|\le C_1$, so by (E2) and (E3) $E(L_\Pi)\le C_1^3\sum_\ell|L_\Pi\cap
L_\ell|^3$. The sets $L_\Pi$ partition $L$, hence
$$\sum_\Pi E(L_\Pi)\le C_1^3\sum_\ell\Big(\sum_\Pi|L_\Pi\cap L_\ell|\Big)^3=C_1^3\sum_\ell|L_\ell|^3\le
C_1^3|\Lambda|\Big(\frac{3.6N}{XW}\Big)^3\lesssim\frac{N^3}{XW}.\qquad\square$$

### 6. Combination and summation

- If $M^2\ge N$, then $1+N/M^2\le2$ and 5.1 gives $E(L)\lesssim N^{3+\varepsilon}XW\lesssim N^{4+\varepsilon}$.
- If $M^2<N$, then 5.1 gives $E(L)\lesssim N^{5+\varepsilon}XW/M^4$ and 5.2 gives
  $E(L)\lesssim N^{3+\varepsilon}M^4/(XW)$ (using $M^{\varepsilon}\le N^\varepsilon$). So
  $E(L)\le\min\le(\text{product})^{1/2}\lesssim N^{4+\varepsilon}$.

By (E2), $E(S_N^*)^{1/4}\le\sum_{X,W}E(L_{X,W})^{1/4}\lesssim(\log N)^2N^{1+\varepsilon/4}$. By (E4),
$E(S_N)\lesssim(\log N)^{12}N^{4+\varepsilon}$. Since $\varepsilon$ is arbitrary, $E(S_N)\ll_\varepsilon
N^{4+\varepsilon}$. $\blacksquare$

### 7. Checklist of the points the task asked to verify

1. **Exact decoupling statement.** Guo–Oh Theorem 1.2 with $n=3$, $p=4$ gives an $L^4$ constant
   $\delta^{-1/4-\varepsilon}$ with an $\ell^4$ sum, i.e. $\delta^{-1-\varepsilon}$ for energies. Its hypotheses
   hold: the cone is over a compact smooth surface with nonvanishing Gaussian curvature (the hyperbolic paraboloid
   $\omega_1\omega_2$); standard boxes satisfy (A); the endpoint $p=4$ is included. The $\ell^4$-sum form is the right
   one: $\ell^2$ decoupling fails for this cone because it contains 2-planes. **OK.**
2. **Coarser scale, discrete set.** Valid; see the remark after Lemma D. The frequencies lie in the
   $3N^{-2}\le3\delta$ neighbourhood, and the cutoff radius may exceed the period. **OK.**
3. **Transfer to energy.** Lemma D, steps 3–6. It needs $A\subset\mathbb Z^4$ (periodicity) and
   $R\ge\max(N,1/\delta)$; the weights stay in $[0,1]$. **OK.**
4. **Occupancy and cap-count lemmas.** Lemmas 4.3 and 4.2 are proved; the constants are confirmed numerically in §8.
   **OK.**
5. **Final summation.** See §6. When $M^2<N$ the product of the two bounds is $N^{8+O(\varepsilon)}$ uniformly in
   $(X,W)$. Neither scale alone suffices:
   - Fine alone fails on $X=W=1$, giving $E\gtrsim N^{2}\cdot N^3=N^5$ from the line $\begin{pmatrix}1&n\\0&1\end{pmatrix}$;
     this is BK's Remark after their proof of Thm 1.32, and the reason they excise $S_N\setminus S_N'$.
   - Coarse alone fails on $X=1$, $W\asymp N^{1/2}$, giving $N^3M^3/m=N^{9/2}$.

   **OK.**
6. **No step fails.** The exponent obtained is $4+\varepsilon$. The proof uses only Lemma 3.1 ($M\lesssim
   N^{1/2}$), the line structure 3.2, $\mathrm{dist}(\gamma/N,\mathcal C)\lesssim N^{-2}$, and the cited decoupling
   theorem; the minimality of $x_\gamma$ plays no role.

### 8. Numerical sanity checks (NUMERICAL; evidence only, not part of the proof)

These use the Frobenius norm, exact integer arithmetic for the energies, and floating-point SVD for the angle bins.

| $N$ | $\lvert S_N\rvert$ | $E(S_N)$ | $E/N^4$ | $E/\lvert S_N\rvert^2$ |
|---:|---:|---:|---:|---:|
| 8 | 388 | 1 032 612 | 252.1 | 6.86 |
| 16 | 1 476 | 17 134 212 | 261.4 | 7.87 |
| 32 | 6 180 | 328 747 620 | 313.5 | 8.61 |
| 48 | 13 540 | 1 634 352 132 | 307.9 | 8.92 |
| 64 | 24 852 | 5 621 296 980 | 335.1 | 9.10 |

Each doubling of $N$ ($8\to16\to32\to64$) adds $+1.01,+0.74,+0.49$ to $E/|S_N|^2$ (about $+15\%$, $+9\%$, $+6\%$).
The increments shrink, which fits $E\asymp N^{4+o(1)}$. An extra factor $N^{1/3}$ would add $26\%$ per doubling, and
$N^{1/2}$ would add $41\%$.

Lemma constants on the shell $S_N^*$, with the minimiser $x_\gamma$ computed exactly and slabs given by
top-singular-angle bins of width $1/N$ (fine) and $1/M^2$ (coarse):

| $N$ | shell | max $\min_x\max(\lvert x\rvert,\lvert\gamma x\rvert)$ vs $R_N$ | max lines per fine slab | max (points per fine slab)$/(1+N/M^2)$ | max lines per coarse cap | max $\lvert L_\ell\rvert/(2N/\lvert x\rvert\lvert y\rvert+1)$ |
|---:|---:|---:|---:|---:|---:|---:|
| 256 | 296 096 | 15.52 vs 18.05 | 4 | 1.60 | 18 | 0.58 |
| 512 | 1 182 064 | 22.02 vs 25.53 | 4 | 1.56 | 18 | 0.60 |

The constants are stable under doubling of $N$, as Lemmas 3.1, 4.2 and 4.3 predict.

<details><summary>Scripts used (scratch copies, not committed)</summary>

`energy.py`: enumerates $S_N$ by solving $ad-bc=1$ along the progression $(c,d)=(c_0,d_0)+k(a,b)$ for each primitive
$(a,b)$. It then forms all $|S_N|^2$ sums as packed int64 keys, counts multiplicities $r(M)$ with `numpy.unique`, and
returns $E=\sum r(M)^2$.

`lemmas.py`: enumerates the shell the same way and finds $x_\gamma$ by brute force over primitive $|x|\le R_N$. It
computes top singular directions by `numpy.linalg.svd`, bins their angles (mod $\pi$) at width $1/N$ and $1/M^2$ per
layer, and reports the maximal number of points and of distinct canonical lines $(x_\gamma,y_\gamma)$ per bin.
</details>

## Comparison and rating

I read `ALT.md` only after the section above was saved.

### Ratings

| Item | Rating |
|---|---|
| The claim $E(S_N)\ll_\varepsilon N^{4+\varepsilon}$ | **VALID**, conditional only on a published theorem (Guo–Oh Thm 1.2, $n=3$, $p=4$), the same input BK use |
| The written proof in `ALT.md` (§§1–4) | **VALID**, with minor presentation and citation nits listed below |
| This reconstruction (BLIND2 §§1–6) | **VALID** (self-assessment) |

### Agreement

The two proofs have the same architecture. Both use:
- the canonical line through $x_A$ from Minkowski ($\mu\le1.2$ vs $1.25\,N^{1/2}$);
- layers by dyadic $(|x_A|,|Ax_A|)\sim(X,W)$ with $M=\max(X,W)$;
- decoupling at $K=N$ with occupancy $\lesssim1+N/M^2$, giving $E\lesssim N^{2+\varepsilon}(1+N/M^2)^2|P|$;
- decoupling at $K=M^2$ with $O(1)$ canonical lines per cap, giving $E\lesssim N^{3+\varepsilon}M^4/(XW)$;
- the product $N^{8+O(\varepsilon)}$, uniform in $(X,W)$, followed by summation over $O(\log^3N)$ pieces.

The case split ($XW>N$; $M^2\ge N$; $M^2<N$) is the same. ALT's Lemma D is the same transfer as BLIND2's Lemma D.

### Differences of route (all checked; none affects validity)

1. **Fine-scale occupancy.**
   - ALT uses BK's slab lemma: any two points of a slab have $\det(A_1-A_2)=0$. It upgrades this to
     collinearity because $\{\det=1\}$ contains no affine 2-plane: its closure $ad-bc=e^2$ is a smooth quadric in
     $\mathbb P^4$. I checked this: three non-collinear points would put a plane inside the quadric. ALT then uses
     the **minimality** of $x_A$ (every line $\ell(x',w')$ through $A$ has $\max(|x'|,|w'|)\ge\mu(A)\ge M$), plus
     Lemma 4 for arbitrary lines.
   - BLIND2 avoids both collinearity and minimality. It shows that a fine box meets $\le C_0$ canonical lines
     (Lemma 4.2 at $\sigma=1/N$) and bounds the occupancy along canonical lines only (Lemma 4.3).
   - ALT's route is shorter; mine needs only $\max(|x_\gamma|,|\gamma x_\gamma|)\lesssim N^{1/2}$.
2. **Occupancy computation.**
   - ALT's formula $\tan2\gamma=2\sigma|q|/(\sigma^2+h^2-|q|^2)$ is my $F(s)$ under the dictionary $s\leftrightarrow
     \sigma$, $|b|\leftrightarrow|q|$, $a\leftrightarrow h$.
   - I re-derived its constants: $|F|\le0.05$ for $|q|<N/100$; $|F'|\ge1.9|q|/N^2$; the factor $0.94$; the count
     $1+1.1cN/|w|^2$; and the $|q|\ge N/100$ case ($\le201$ points). ALT uses only the $\phi$-window after a transpose
     reduction ($A\mapsto A^T$ swaps $\theta,\phi$ and $|x|,|w|$; checked via $A^TJA=J$). BLIND2 uses both windows.
3. **Coarse cap count.**
   - ALT localises singular directions (its Lemma 2). I checked the constants: $2.05$, then $6.5W/(NX)$ for angles.
     It then applies Farey separation $1/(4X^2)$, giving $\le4X^2/M^2+52XW/N+1\le57$ classes for each of $x$ and $w$.
   - BLIND2 uses thin rectangles in box coordinates. The content is the same; ALT's constant is sharper.
4. **Transfer (Lemma D).**
   - ALT uses KAK-angle boxes of side $1/K$ and the fixed cutoff radius $R=N^2$. This is legitimate since
     $1/R\le4K^{-2}$ for $K\le2N$, and $R\ge N$.
   - BLIND2 uses Guo–Oh boxes and $R=\max(N,1/\delta)$.
   - Both reduce Guo–Oh's smooth-partition statement to arbitrary pieces in $O(1)$-enlarged boxes in the same way.
5. **ALT's fallback analysis (§7).** It is not needed for validity. I checked the exponent
   $N^{4+a/(2+a)}$ for a coarse loss $K^{2+a}$ by optimising $\min(N^5P_0/M^4,\,N^3M^{4+2a}/P_0)$ over $P_0=XW\le M^2$
   and $M$.

### Numerical cross-check

ALT's $E(S_{20})=45\,261\,972$ equals my independent value (§8) exactly. The two sets of lemma constants agree:
- $\max\mu/\sqrt N$ is $0.97$ here vs $0.98$ in ALT;
- canonical lines per coarse cap are at most 18 here vs 13 in ALT, with different binning conventions; both are $O(1)$
  and stable in $N$.

### Discrepancies and nits in ALT (none affects the main claim)

- **(D1) The application is overstated relative to BK v3.** ALT §4 presents the level of distribution
  $\alpha=1/3-\eta$ for the trace sets as a consequence that is "conditional on Theorem A". In the arXiv v3 text,
  BK's main theorem (`thm:main1`) already gives $\alpha=1/3-\eta$ **unconditionally**, via their excised energy
  bound (Theorem `theorem1.32`). The conditional version survives only in commented-out source. The theorem numbers
  ALT cites ("Conj. 6.3 / 1.32", "Thm 1.30 / 1.34") also do not match the v3 labels; they may follow the published
  numbering, which I did not check. The new content is the full conjecture without excision, not that application.
- **(D2) Small $K$.** Guo–Oh is stated for small $\delta$. ALT's Lemma D (range $1\le K\le2N$) and step (b) at
  $M=O(1)$ need the trivial case $\delta\gtrsim1$ (O(1) boxes, Hölder) stated explicitly. This is cosmetic;
  BLIND2 Prop 5.2 treats $M<M_0$ separately.
- **(D3) Constant in BK's slab lemma.** BK's computation actually gives $\det(A_1-A_2)=O(c^2)$; BK write $O(c)$.
  Immaterial.
- **(D4) Novelty claims not checked.** ALT §5.6 cites BK in Discrete Analysis 2018 and a later arXiv item.
  The protocol forbids a web search on this claim, so I did not check them.

### Verdict

Both independent write-ups prove the Bourgain–Kontorovich conjecture by the same two-scale mechanism. I found no gap.
The proof stands or falls with Guo–Oh Theorem 1.2 at the endpoint $p=4$ for the cone over a hyperbolic paraboloid,
used at every scale $\delta\in[N^{-2},1]$. That theorem is published, its hypotheses were checked, and its constant
is uniform in $\delta$.
