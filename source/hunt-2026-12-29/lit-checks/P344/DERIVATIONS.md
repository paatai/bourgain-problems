# Derivations for the audit of arXiv:2612.48329v1 (reader F)

*This text was written by an AI agent (Grok Bot using Grok Build). No human has checked it.*

This file belongs to `reader-F.md`. It contains my own derivations of the critical steps, in the order of the paper. The numbers in brackets are the step numbers of the table in `reader-F.md`; "l." means a line of the TeX file. $`A\lesssim B`$ means $`A\le CB`$ with $`C`$ depending only on $`d,a,q,A,\lambda,\Lambda,C_0,C_1,B,C,\kappa`$. I use the notation of the paper: $`F=\sum f_i`$, $`W=\sum W_i`$, $`\mu_i=(\int|f_i|^{2a}W_i^{q-a})^{1/q}`$, and (5) is $`\int|F|^{2a}W^{q-a}\le K(\sum\mu_i)^q`$ with $`1<q\le a<\min(2,1+2/d)`$.

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

## A. Weighted tools [3-5]

**(10).** Write $`X_i=[X_im_i^{(1-q)/a}W_i^{-(a-q)/a}]\cdot m_i^{(q-1)/a}\cdot W_i^{(a-q)/a}`$. The exponents $`\frac1a,\frac{q-1}a,\frac{a-q}a`$ sum to 1, so $`\big(\sum X_i\big)^a\le\sum m_i^{1-q}X_i^aW_i^{q-a}\cdot(\sum m_i)^{q-1}\cdot(\sum W_i)^{a-q}`$. This is (10).

**Averages.** By (4) with the roles of the two points exchanged, $`W_i(z')^{q-a}\le C\,W_i(z)^{q-a}(1+\dots)^{B(a-q)}`$. So $`P_i(W_i^{q-a})\lesssim W_i^{q-a}`$ if $`L>d+1+B(a-q)`$. By Jensen and Fubini $`\int(P_i|F_i|^2)^aW_i^{q-a}\le\int|F_i|^{2a}P_i(W_i^{q-a})\lesssim\int|F_i|^{2a}W_i^{q-a}`$.

**(9).** Let $`H(x+y,t)\lesssim(1+s|y|)^CH(x,t)`$. Then $`\int H|F|^2\lesssim\int H(x,t)\,\mathrm{av}_{B(x,1/s)}|F(\cdot,t)|^2`$. The average is majorized by a kernel with Fourier support in $`|h|\le s`$. Only pairs with $`|c_i-c_{i'}|\lesssim s`$ survive, and each centre has $`O(1)`$ such neighbours. This gives $`\int H(w_{1/s}*_x\sum|f_i|^2)\lesssim\int H\sum|f_i|^2`$ because $`w_{1/s}`$ decays faster than $`H`$ grows.

**(11).** Put $`V_i=(T_i^{A-a}W_i^{a-q})^{1/(A-q)}`$. Since $`\frac{A-a}{A-q}+\frac{a-q}{A-q}=1`$, Hölder gives $`(\sum V_i)^{A-q}\le T^{A-a}W^{a-q}`$. Since $`|f_i|^2\lesssim T_i`$, we have $`|f_i|^{2A}V_i^{-(A-q)}\lesssim|f_i|^{2a}W_i^{q-a}`$. So the masses for the pair $`(A,q)`$ are $`\lesssim\mu_i`$, and (5) at $`(A,q)`$ gives (11).

**(13).** With $`\vartheta=\frac{a(A-a)}{2A(a-1)}`$ the three exponents are $`\frac a{2A},\ \frac12-\frac\vartheta a,\ \vartheta`$. Their sum is 1 because $`\frac a{2A}-\frac12+\vartheta\frac{a-1}a=\frac a{2A}-\frac12+\frac{A-a}{2A}=0`$. The power of $`|V|`$ is $`2a(\frac12-\frac\vartheta a)+2\vartheta=a`$. The power of $`T_U`$ is $`-(A-a)\frac a{2A}+(a-1)\vartheta=0`$. The second exponent is positive iff $`A<\frac a{2-a}`$, and this value is larger than $`a`$ since $`a>1`$.

**(14).** For $`2a\ge2`$ we have $`|U+V|^{2a}\le|U|^{2a}+|V|^{2a}+C_a|UV|(|U|^{2a-2}+|V|^{2a-2})`$. Hölder with $`\frac1a`$ and $`\frac{a-1}a`$ gives (14). If $`m_1+m_2\le1`$ and $`m_1,m_2\ge c`$, then $`m_1^q+m_2^q\le1-c'(c,q)`$ because $`q>1`$.

**Lemma 2.1.** On $`L^u(\pi\times dz)`$ the map $`(g_i)\mapsto\sum\pi_iR_ig_i`$ has norm $`O(1)`$ by the triangle inequality and $`\sum\pi_i\le1`$. On $`L^2`$ the inequality of Cauchy-Schwarz at each frequency and Plancherel give the norm $`O(\eta^{1/2})`$. With $`\frac1a=\frac{1-t}u+\frac t2`$ we have $`t=\frac{2(a-u)}{a(2-u)}`$, so the $`a`$-th power of the norm is $`O(\eta^{ta/2})=O(\eta^{(a-u)/(2-u)})`$. For $`u=\frac{1+a}2`$ the exponent is $`\frac{a-1}{3-a}`$.

## B. The bilinear Lemma 2.2 [8-10]

Setting: centres within $`B_0s_*`$ of a $`d_0`$-plane $`L`$; two groups of radius $`C\ell`$ at distance $`D\ge10C\ell`$; $`s_*\le\ell`$.

1. If $`D\le4B_0s_*`$, then $`\ell\lesssim s_*`$, each group has $`O(1)`$ caps, and the claim is trivial. Otherwise take one centre in each group and project it to $`L`$: points $`c,c'`$. The projection moves a centre by at most $`B_0s_*\le D/4`$, and the chosen centres are within $`C\ell\le D/10`$ of the centres of the balls. So $`0.3D\le|c-c'|\le1.7D`$.
2. Put $`\Delta=\nabla\phi(c')-\nabla\phi(c)`$. Since $`c'-c`$ is parallel to $`L`$, $`\lambda|c'-c|^2\le\Delta\cdot(c'-c)=\pi\Delta\cdot(c'-c)`$. Hence $`|\pi\Delta|\sim D`$. Let $`v=\pi\Delta/|\pi\Delta|`$; it is parallel to $`L`$.
3. Shear with the velocity $`\nabla\phi(c)`$ and remove the frequencies $`(c,\phi(c))`$ and $`(c',\phi(c'))`$. A frequency of the first group becomes $`(\xi,\tau)`$ with $`|\xi|\lesssim\ell`$ and $`\tau=\phi(c+\xi)-\phi(c)-\nabla\phi(c)\cdot\xi+O(s_*^2)=O(\ell^2)`$. A frequency of the second group becomes $`(\xi',\tau')`$ with $`\tau'=\Delta\cdot\xi'+O(\ell^2)`$.
4. In the strip $`j`$ we have $`v\cdot\xi'=js_*+O(s_*)`$. The point $`c'+\xi'`$ is within $`O(s_*)`$ of $`L`$, so $`|\xi'-\pi\xi'|\lesssim s_*`$. Hence $`\Delta\cdot\xi'=|\pi\Delta|\,v\cdot\xi'+O(Ds_*)=js_*|\pi\Delta|+O(Ds_*)`$.
5. So $`F_iG_j`$ has its frequencies $`(v\cdot(\xi+\xi'),\tau+\tau')`$ in a rectangle around $`((i+j)s_*,\,js_*|\pi\Delta|)`$ of size $`O(s_*)\times O(b)`$, $`b=Ds_*+\ell^2`$. A second pair $`(i',j')`$ meets an enlarged rectangle only if $`|i+j-i'-j'|\lesssim1`$ and $`|j-j'|\lesssim\frac b{Ds_*}`$. The overlap is $`O(\frac b{Ds_*})`$.
6. Let $`\eta`$ be a nonnegative kernel on the two variables, adapted to the dual rectangle, with compact Fourier support. Expanding $`\eta*|fg|^2`$, only pairs with intersecting enlarged rectangles survive, so $`\eta*|fg|^2\lesssim\frac b{Ds_*}\sum_{i,j}\eta*|F_iG_j|^2`$. Up to a modulation $`F_i`$ and $`G_j`$ have bandwidths $`O(s_*),O(b)`$. So $`|F_i(z-w)|^2\lesssim(1+s_*|y|+b|u|)^{L'}(P*|F_i|^2)(z)`$ for $`w=(y,u)`$, the same holds for $`G_j`$, and $`\eta`$ absorbs both factors.
7. The sheared velocities are $`O(D)`$. For an increment $`(yv,u)`$ the metric in (4) is $`\le s_*|y|+C(Ds_*+s_*^2)|u|\lesssim s_*|y|+b|u|`$. So the weights are comparable on translates of the dual rectangle, with polynomial loss on dilates.
8. Average the left side of (17) over a small central part of the dual rectangle. Since $`a\le2`$, the mean of $`|fg|^a`$ is $`\lesssim(\eta*|fg|^2)^{a/2}`$. By 6, Cauchy-Schwarz in $`z`$, Jensen for $`P`$ and 7 one gets (18).
9. A centre $`\xi_0`$ in the strip $`i`$ of the first group has $`v\cdot(\xi_0-c)\in[is_*,(i+1)s_*)`$. Its projection to $`L`$ has the same value, because $`v`$ is parallel to $`L`$. Moving it by at most $`s_*`$ along $`v`$ gives a point of the $`(d_0-1)`$-plane $`L\cap\{v\cdot(\xi-c)=is_*\}`$. So the strip is within $`(B_0+1)s_*`$ of this plane. The estimate for $`(d_0-1)`$-planes gives $`\int|F_i|^{2a}W_{F_i}^{q-a}\lesssim m_i^q`$, and (10) gives $`\int(\sum|F_i|^2)^aW_f^{q-a}\lesssim\sum m_i\le1`$.

The result is $`(\frac b{Ds_*})^{a/2}=(1+\frac{\ell^2}{Ds_*})^{a/2}`$. No constant depends on $`D,\ell,s_*`$ or on the plane. If $`f`$ and $`W_f`$ are translated together, nothing changes, because only Fourier supports, (4) and the masses were used.

*Example.* Two blocks of $`n^d`$ lattice caps with $`s_*=1`$, $`\ell=n`$, $`D=N`$: the bound is $`(1+n^2/N)^{a/2}`$. The numerical ratios in `tests/bilinear.out` stay below 2.

## C. From pairs of groups to tube averages: (19), (20), (22) [12, 14]

**(19).** Since $`Z_i^r=|G_i|^{2a}w_i^{-(a-q)}`$, we have $`|G_i|^2=Z_i^{r/a}w_i^{(a-q)/a}`$. Write $`Z_i^{r/a}=Z_i^{r\gamma/a}\cdot(Z_i^r)^{(1-\gamma)/a}`$. The three exponents $`\frac{r\gamma}a,\frac{1-\gamma}a,\frac{a-q}a`$ sum to 1 because $`r\gamma+1-\gamma=\gamma(r-1)+1=q`$. Hölder in the auxiliary variable gives
$`(𝐄_i|G_i|^2)^{a/r}\le(𝐄_iZ_i)^\gamma(𝐄_iZ_i^r)^{(1-\gamma)/r}(𝐄_iw_i)^{(a-q)/r}`$. Multiply over $`i`$, divide by $`W^{a-q}`$, and use Hölder in $`z`$ with the exponents $`\gamma`$ and $`r`$ times $`\frac{1-\gamma}r`$.

**(20).** For the group $`j`$ use $`G=F_j(\cdot-y)/\sqrt{m_j}`$, $`w=W_j(\cdot-y)/m_j`$ and the measure $`m_jP_j(y)dy`$. Then $`𝐄|G|^2=T_U`$ and $`𝐄w=\sum P_jW_j\lesssim W`$. Further $`𝐄\int Z^2=\sum_jm_j\cdot m_j^{-a+(a-q)}\int|F_j|^{2a}W_j^{q-a}\le\sum_jm_j^{1-q}Km_j^q\le K`$. The integral $`\int𝐄_1Z_1𝐄_2Z_2`$ is an average, with a total weight at most 1, of the left sides of (17) for translated pairs. So it is $`\le D_0`$. With $`r=2`$, $`\gamma=q-1`$, the result is $`\int(T_UT_V)^{a/2}W^{q-a}\lesssim D_0^{q-1}K^{2-q}`$.

**(22).** Here $`\ell^2=ss_*`$ and the distance of two groups is $`D\ge\kappa_0s`$. So $`\frac{\ell^2}{Ds_*}=\frac sD\le\frac1{\kappa_0}`$ and $`D_0\lesssim\kappa_0^{-a/2}`$. The condition $`D\ge10C\ell`$ holds because $`\ell\le c\kappa_0s`$. Put $`t=\frac{2(a-1)}a`$; $`0<t<1`$ since $`1<a<2`$. Then $`T_U^{a-1}T_V=\big((T_UT_V)^{a/2}\big)^t(T_V^a)^{1-t}`$: the power of $`T_V`$ is $`(a-1)+a-2(a-1)=1`$. Since $`\int T_V^aW^{q-a}\lesssim K`$, Hölder gives
```math
\int\frac{T_U^{a-1}T_V}{W^{a-q}}\lesssim(\kappa_0^{-a(q-1)/2}K^{2-q})^tK^{1-t}=\kappa_0^{-(a-1)(q-1)}K^{1-2(a-1)(q-1)/a}.
```
At fixed time $`T_U^{a-1}W^{q-a}`$ is comparable on spatial balls of radius $`1/\ell`$. So $`|V|^2`$ may be replaced by $`T_V`$. This uses only spatial translations, for which the velocities play no role. So the diameter of $`V`$ does not matter.

The point of the whole paper is this gain: (22) is smaller than the trivial bound $`K`$ by the factor $`(\kappa_0^{a/2}K)^{-2(a-1)(q-1)/a}`$, and no scale was summed.

## D. The splitting at one mass scale [13]

$`K=K(N)`$ is the best constant for at most $`N`$ caps; it is finite, because the triangle inequality gives $`N^{2a-q}`$. Suppose $`K\to\infty`$. Take $`F`$ with mass 1 and $`\int|F|^{2a}W^{q-a}\ge(1-o(1))K`$.

*No large mass.* Since $`W\ge W_i`$ and $`W\ge W-W_i`$, the triangle inequality in $`L^{2a}(W^{q-a})`$ gives $`(1-o(1))K^{1/2a}\le\mu_i^{q/2a}+K^{1/2a}(1-\mu_i)^{q/2a}`$. So $`\max\mu_i\to0`$.

*Choice of $`s`$.* Let $`s`$ be the smallest radius of a ball with at least half of the mass. A ball of radius $`Rs_*`$ contains $`O(R^d)`$ centres, so $`s/s_*\to\infty`$. Cut with a random grid of side $`s/(10\sqrt d)`$ and remove the centres within $`\kappa_0s`$ of the walls. The removed mass is $`\le C_d\kappa_0`$ for a good translation. One grid cube contains a part $`U`$ of mass $`\ge c_d`$. Its diameter is $`\le s/10`$, so its mass is $`<\frac12`$. The rest $`V`$ has mass $`\ge\frac12-C_d\kappa_0`$ and is at distance $`\ge\kappa_0s`$ from $`U`$.

*Conclusion.* If $`\int|UV|^aW^{q-a}=o(K)`$, then (14) gives $`\int|U+V|^{2a}W^{q-a}\le(m_1^q+m_2^q+o(1))K`$ with $`m_1^q+m_2^q\le1-c'(d,q)`$. The removed part has norm $`\le(K(C_d\kappa_0)^q)^{1/2a}`$. So $`1-o(1)\le(1-c')^{1/2a}+(C_d\kappa_0)^{q/2a}`$, which is false for small $`\kappa_0`$.

## E. Caps near a proper plane, Lemma 2.5 [15]

Let $`L=𝐑^{d_0}\times\{0\}`$, $`d_0<d`$, $`\nabla\phi(0)=0`$, $`\phi(0)=0`$. On the support of $`\widehat U`$: $`|\xi'|\lesssim s`$, $`|\xi''|\lesssim s_*`$, so $`|\phi(\xi)-\phi(\xi',0)|\lesssim(s+s_*)s_*`$ and $`|\tau-\phi(\xi',0)|\lesssim ss_*=\ell^2`$. So at width $`\ell`$ (but not at width $`s_*`$) the slices $`x''=`$ const of $`U`$ have caps for the phase $`\phi(\cdot,0)`$ in dimension $`d_0`$. The velocity of a cube $`H`$ with centre $`w`$ is $`v_H=(\nabla'\phi(w,0),0)`$. The true velocities differ from $`v_H`$ by $`O(s)`$, and $`s_*\cdot O(s)|u|=O(\ell^2|u|)`$, so $`W_H`$ satisfies (4) at width $`\ell`$ with $`v_H`$. The weights $`(T_H^{A-a}W_H^{a-q})^{1/(A-q)}`$ satisfy (4) on each slice because $`v_H`$ has no component in the direction $`x''`$. Prop. 1.3 in dimension $`d_0`$ at $`(A,q)`$, Minkowski in $`L^q(dx'')`$ and the definition of $`K`$ for each $`F_H`$ give
```math
\int\frac{|U|^{2A}}{T_U^{A-a}W^{a-q}}\lesssim\Big(\sum_H(Km_H^q)^{1/q}\Big)^q\le K.
```
With (13) and (22): $`\int|UV|^aW^{q-a}\lesssim K^{\frac a{2A}+\frac12-\frac\vartheta a+\vartheta(1-\frac{2(a-1)(q-1)}a)}C(\kappa_0)=C(\kappa_0)K^{1-2\vartheta(a-1)(q-1)/a}=o(K)`$. The exponents are admissible: $`A<1+\frac2d<1+\frac2{d_0}`$ and $`A<2`$.

## F. The extremizing sequence, Lemmas 3.1 and 3.2, (25) [16-19]

**(23).** $`\alpha=\limsup\log K(M)/\log M>0`$. Take $`N`$ along the limsup and let $`M\le N`$ maximize $`K(\cdot)(\cdot)^{-\alpha/2}`$ on $`[1,N]`$. Then $`N^{\alpha/2-o(1)}\le K(N)N^{-\alpha/2}\le K(M)M^{-\alpha/2}`$. The left side tends to infinity, so $`M\to\infty`$ and $`K(M)\le M^{\alpha+o(1)}`$. So $`N^{\alpha/2-o(1)}\le M^{\alpha/2+o(1)}`$ and $`\log M/\log N\to1`$. This gives $`K(M)=M^{\alpha+o(1)}`$. The second line of (23) is the maximality. The third line: for each $`\delta>0`$, $`K(m)\le C_\delta m^{\alpha+\delta}\le C_\delta(CM)^\delta m^\alpha`$ for all $`m\le CM`$, so it is uniform in $`m`$.

**Lemma 3.1.** For a cube $`v`$ below $`u`$ with $`M(v)\ge m`$, the labels below $`v`$ belong to hyperplanes $`\Pi`$ with $`\mathrm{dist}(\nabla\phi(c),\Pi)\le C_1s_*`$ for a terminal centre $`c`$ in $`v`$. So $`\mathrm{dist}(\nabla\phi(c_v),\Pi)\le C_1s_*+\Lambda\sqrt d(s_v-s_*)/2\le C_1s_v`$. So the set of labels that cover $`v`$ has uniform measure $`\ge\frac m{M(u)}>\varepsilon=\frac m{2M(u)}`$, and an $`\varepsilon`$-net contains one of them. For a point $`p`$ and a number $`\varrho`$ the set of parameters $`(\nu,o)`$ with $`|p\cdot\nu-o|\le\varrho`$ is an intersection of two half-spaces in $`𝐑^{d+1}`$. So the dimension of the range space is $`O_d(1)`$.

**Lemma 3.2.** Let $`U`$ be the part $`S(j)\le\eta`$ and $`V`$ the part $`S(j)\ge\eta_0`$. The cubes of $`U`$ have $`M(v)\ge M^{1-\eta}`$, so $`O(M^\eta\log2M)`$ hyperplanes cover them. For one hyperplane, 2.2.3 at $`(A,q)`$, (11) and the definition of $`K(M)`$ inside each cube give $`\int|U_\Pi|^{2A}T^{-(A-a)}W^{q-a}\lesssim K(M)`$. In $`V`$ each cube has at most $`M^{1-\eta_0}`$ labels, so its constant is $`\le M^{-\alpha\eta_0/2}K(M)`$ by (23). By (9), (10) and Hölder $`\int|V|^2T_{U_\Pi}^{a-1}W^{q-a}\lesssim(M^{-\alpha\eta_0/2}K(M))^{1/a}K(M)^{1-1/a}`$. By (13) $`\int|U_\Pi V|^aW^{q-a}\lesssim M^{-\alpha\eta_0\vartheta/(2a)}K(M)`$. The sum over $`\Pi`$ costs $`M^{a\eta+o(1)}`$. So the mixed term is $`o(K(M))`$ if $`a\eta<\alpha\eta_0\vartheta/(2a)`$. Let $`\rho>0`$ be the atom at 0 of the limit law. The omitted mass is at most the limit mass of $`(0,\eta_0]`$ plus $`o(1)`$. With (14), and (24) for the omitted part, let first $`M\to\infty`$ and then $`\eta_0\to0`$. This gives $`1\le(\rho^q+(1-\rho)^q)^{1/2a}`$, so $`\rho=1`$.

**(25).** At depth $`j_0-1`$ a ball of radius $`2\sqrt d\,2^{-j_0}`$ has mass $`>\frac12`$. It meets $`O(1)`$ cubes of depth $`j_0+C'`$. Those with at most $`M^{1-\eta_0}`$ labels are together covered by $`O(M^{1-\eta_0})`$ hyperplanes, so their mass is $`o(1)`$ by (24). So every weak limit of the laws of $`S(j_0+C')`$ has an atom $`\ge\frac12`$ at 0, and Lemma 3.2 applies.

## G. Lemma 3.3: paths, gap case, interval case [20-24]

**Paths.** By the minimality of $`R`$, $`\Pr\{S_R(\frac9{10})\le\frac12\}\ge\frac12`$. If (26) fails, the limit law at $`\frac45`$ is not $`\delta_0`$, so it has no atom at 0 by Lemma 3.2, and $`\Pr\{S_R(\frac45)\ge a_0\}>\frac78`$. Together with (25) the retained probability is $`\ge\frac38-o(1)`$. There are $`(n+1)^{9n+1}=e^{O(\sqrt{\log M}\log\log M)}=M^{o(1)}`$ classes. So one class $`E`$ has mass $`\ge M^{-o(1)}`$, and on it $`S_R(x)=\nu([0,x])+o(1)`$ uniformly, at continuity points $`x`$.

**(27).** By (24) with $`q=a`$ the integral of $`|F_E|^{2a}`$ is $`\ge K(M)(\mu(E)/2-O(M^{-100}))^{2a}\ge M^{\alpha-o(1)}`$, since $`1-\sqrt{1-\mu}\ge\mu/2`$. The cubes $`w`$ at the starting depth are covered by $`M^{v+o(1)}`$ hyperplanes, so $`\int|F_E|^{2a}\le M^{\alpha v+o(1)}(\sum_wK_w^{1/a}m_w)^a`$. Here the waves $`F_{E,w}`$ satisfy (3) with the original $`C_0\ge\sqrt d`$, and no weights occur. So some $`K_w\ge M^{\alpha(1-v)-o(1)}`$. The upper bound holds because $`w`$ has $`M^{1-v+o(1)}`$ labels.

**Gap case.** Notation: $`\overline K_s=M^{\alpha(1-v-h)+o(1)}`$, so $`\overline K_s/K_*=M^{-\alpha h+o(1)}`$, with $`h>0`$ and $`v+h\le\frac12`$.
- *Mass near one hyperplane.* $`(1-M^{-100})^{1/2a}\le C(M^{-\alpha h/a+o(1)}\Omega)^{1/2}+(1-\Omega)^{1/2}`$. So $`\frac\Omega2\le M^{-\alpha h/2a+o(1)}\Omega^{1/2}+O(M^{-100})`$ and $`\Omega\lesssim M^{-\alpha h/a+o(1)}+M^{-100}`$.
- *(28).* At frequencies $`|\xi|\lesssim s_*`$ only products $`f_i\bar f_{i'}`$ of neighbours occur, and $`\sum\|f_if_{i'}\|_a\lesssim\sum\|f_i\|_{2a}^2=1`$. At $`|\xi|\gtrsim s_*`$ we have $`s_*^2\lesssim s|\xi|`$, so all contributing velocities are within $`C's`$ of $`\{v\cdot\xi=\tau\}`$. Lemma 2.1 with $`\pi_u=m_u`$ gives $`\|\cdot\|_a^a\lesssim\Omega^{(a-1)/(3-a)}\sum m_u^{1-a}\|F_u\|_{2a}^{2a}\le\Omega^{(a-1)/(3-a)}\overline K_s`$.
- *Localization.* On balls of radius $`1/s`$ the window thickens the support by $`O(s)`$, which is $`\le C_0r_1^2`$ for $`r_1\sim C\sqrt s`$ with $`C`$ large. In space, $`\frac{\sqrt d}2r_1+C_0s_*+O(s)\le C_0r_1`$ because $`C_0\ge1+\sqrt d`$. So (23) applies with the original parameters and costs $`M^{\alpha h+o(1)}`$ down to width $`r_1`$. Inside a cube of width $`r_1`$ only $`M^{o(1)}`$ hyperplanes are needed.
- *One group $`j`$.* $`|F_j|^{2a}=(|F_j|^{2A}T_j^{-(A-a)})^\beta(|F_j|^2T_j^{a-1})^{1-\beta}`$ with $`\beta=\frac{a-1}{A-1}`$. This gives the bound of l. 1606-1610. The sum over the groups by Hölder with $`\frac\beta a,\ 1-\beta,\ \frac{\beta(a-1)}a`$ and $`\sum_jm_j^{1-a}\int I_j\lesssim\sum_jm_j^{1-a}\overline K_sm_j^a=\overline K_s`$ give $`K_*\lesssim M^{\alpha h+o(1)}\overline K_s^\beta\|T\|_a^{a(1-\beta)}`$.
- *End.* Divide by $`K_*`$: $`1\lesssim M^{o(1)}(\overline K_s^{-1}+\Omega^{ac})^{1-\beta}`$, $`c=\frac{a-1}{a(3-a)}<\frac12`$. Now $`\overline K_s^{-1}=M^{-\alpha(1-v-h)+o(1)}\le M^{-\alpha h+o(1)}`$ and $`\Omega^{ac}\le M^{-\alpha hc+o(1)}+M^{-100ac}`$, and $`\alpha h\le a`$. So the right side is $`\le M^{-\alpha hc(1-\beta)+o(1)}`$. This is a contradiction.

**Interval case.** $`k_i=(3\cdot2^i+1)D`$ solves $`k_0=4D`$, $`k_{i+1}=2k_i-D`$. With $`r=\frac c{(3\cdot2^J+1)d}`$ and $`j_*=\lfloor rR\rfloor`$ the depths are $`k_0=4drR+O(1)`$ and $`k_J=cR+O(1)`$. By Fubini the mean of $`\nu((y,y+4dr])`$ over $`y\in[x_*,x_*+\frac c2]`$ is $`\le\frac{8dr}c\cdot\frac12=\frac4{3\cdot2^J+1}`$. So $`\nu((x,x+4dr])\le3\cdot2^{-J}`$ outside a set of proportion $`<\frac49`$. Prop. 3.4 gives
```math
1\le CM^{-\alpha\nu_x(r/2)+o(1)}+C_JM^{3C'2^{-J}-\alpha\beta_*^J\nu_x(c)+o(1)}.
```
$`J`$ was chosen such that $`\alpha(2\beta_*)^J\nu((x_*+\frac c2,x_*+c))>6C'`$. This is possible only because $`2\beta_*>1`$. So the second exponent is $`\le-3C'2^{-J}+o(1)`$. The first exponent is negative because $`x`$ is an inner point of the support. $`J`$, $`r`$ and $`x`$ are fixed before $`M\to\infty`$, and $`C`$, $`C_J`$, $`C'`$ do not depend on $`j_*`$.

## H. One transverse tuple, Prop. 3.6 [26-28]

All $`T_\theta`$ (width $`2^{-k_0}`$) are comparable on balls of radius $`2^{j_*}`$, because $`k_0\ge j_*`$ and the velocities are bounded.

**(32).** $`|F_I|^{2a}\le H^{2a-1}\sum_j|F_j|^{2a}`$ and $`|F_j|^{2a}=(|F_j|^{2A}T_j^{-(A-a)})^{a/A}(T_j^a)^{1-a/A}`$. Hölder in $`j`$ and on $`E`$ with $`\sum_j\int|F_j|^{2A}T_j^{-(A-a)}\lesssim K_*\sum m_j^a\le K_*`$ and $`\sum_jT_j^a\le T_I^a`$ gives (32).

**Discard.** Where $`\sum m_\theta^{1-a}T_\theta^a>L_0T^a`$ at the centre, the integral of $`T^a`$ is $`\lesssim K_*/L_0`$. By (32) the $`ℰ`$-mass there is $`\lesssim H^{2a-1}L_0^{-(1-a/A)}K_*`$. This is $`\le K_*/8`$ if $`L_0`$ is a fixed power of $`2H`$.

**One choice.** Let the retained balls have $`ℰ`$-mass $`\ge(2H)^{-C}K_*`$. Let $`\Pi`$ contain the velocities chosen before. On a broad ball $`ℰ(B)\le2^{2a}\int_B|F_{I_\Pi}|^{2a}`$. The balls with $`T_{I_\Pi}\le\sigma T`$ at the centre have $`ℰ`$-mass $`\lesssim H^{2a-1}K_*^{a/A}(\sigma^aK_*)^{1-a/A}`$. With $`\sigma`$ a small power of $`(2H)^{-1}`$ this is at most half of the retained mass. On the other balls the caps with $`T_\theta\ge\frac\sigma2m_\theta T`$ satisfy $`\frac\sigma2T\le\sum_{𝒢}T_\theta\le(\sum_{𝒢}m_\theta)^{1-1/a}L_0^{1/a}T`$. So $`\sum_{𝒢}m_\theta\ge(\frac\sigma2)^{a/(a-1)}L_0^{-1/(a-1)}=:p`$. Averaging over $`\theta`$ with the probabilities $`m_\theta`$ gives one cap that is good on balls of $`ℰ`$-mass $`\ge p\cdot`$(retained mass). It lies in $`I_\Pi`$, so its velocity has distance $`\ge(C_1-\frac{\Lambda\sqrt d}2)r\ge r\ge s`$ from $`\Pi`$. After $`d+1`$ choices all losses are powers of $`2H`$ whose exponents depend only on $`d,a,A`$. The scale $`s`$ enters only through the distance, not through the exponent. This is the point where the price of the transversality is separated from the number of steps in Prop. 3.4.

**(31).** On the final balls (32) with all caps gives $`\int T^a\gtrsim H^{-C}K_*`$, and $`T_{\theta_i}/m_{\theta_i}\gtrsim H^{-C}T`$ there. So $`\int\prod(T_{\theta_i}/m_{\theta_i})^{a/(d+1)}\gtrsim H^{-C}K_*`$. By (19) with $`r=d+1`$, $`q=a`$, $`\gamma=\frac{a-1}d`$, this is $`\le K_*^{1-\gamma}(\text{mean over the translations})^\gamma`$. So the mean is $`\gtrsim H^{-C/\gamma}K_*`$, and some choice of the translations is at least as good.

## I. The iteration, Prop. 3.4 [25, 29-31]

**Narrow balls.** $`r=2^{-\lfloor j_*/2\rfloor}`$, so $`s\le r^2\le2s`$. The window $`\chi_B`$ thickens by $`O(s)=O(r^2)`$, so 2.2.3 at width $`r`$ applies to $`\chi_BF_\Pi`$ with fixed enlarged parameters (this is a statement in dimension $`d-1`$). For each $`B`$ and each $`\Pi`$: $`(\int_B|F_\Pi|^{2a})^{1/a}\lesssim\sum_Q\|\chi_BF_Q\|_{2a}^2`$ with all $`Q`$ on the right. Minkowski in $`\ell^a(B)`$ gives $`\lesssim\sum_Q\|F_Q\|_{2a}^2`$. If the narrow balls carry $`\frac14K_*`$, then $`K_*\lesssim(\sum_QK_Q^{1/a}m_Q)^a\le\max K_Q`$.

**Coordinates.** $`ℬ`$ has the columns $`(-\nabla\phi(c_{\theta_i}),1)`$. Its determinant is the product of the $`d`$ distances to the affine spans, so $`|\detℬ|\ge s^d`$ and $`\|ℬ^{-1}\|\lesssim s^{-d}\le2^D`$. With $`z=ℬy`$ a frequency $`\zeta`$ in $`z`$ becomes $`ℬ^T\zeta`$.

**Ends.** (i) $`F_{\theta_i}(ℬ\cdot)`$ has bandwidth $`O(2^{-k_0})`$, so $`|F_{\theta_i}(ℬy)|\lesssim\langle F_{\theta_i}\rangle_{2,2^{k_0}}(y)`$ and $`X_2(k_0,2^{k_0})\gtrsim H^{-C}`$ by (31). (ii) Hölder with $`d+1`$ factors, Minkowski in $`L^a`$ and $`\int|F_\omega(ℬy)|^{2a}dy=|\detℬ|^{-1}\|F_\omega\|_{2a}^{2a}`$ give $`X_{2a}(j,r)\le K_*^{-1}\prod_i(\sum_{\omega\subset\theta_i}\|F_\omega\|_{2a}^2)^{a/(d+1)}\le\max_\omega K_\omega/K_*\le1`$. The determinant cancels.

**Ball inflation (34).** Let $`\omega`$ have depth $`j`$, $`\rho=2^{2j}`$, $`v_\omega=ℬ^{-1}(-\nabla\phi(c_\omega),1)`$.
- $`|v_\omega-e_i|\le\|ℬ^{-1}\|\cdot O(2^{-k_0})=O(2^{-3D})`$.
- The frequency along $`v_\omega`$ is $`v_\omega\cdotℬ^T\zeta=(ℬv_\omega)\cdot\zeta=(-\nabla\phi(c_\omega),1)\cdot\zeta`$. After modulation this is $`\tau-\phi(c_\omega)-\nabla\phi(c_\omega)\cdot(\xi-c_\omega)=O(2^{-2j}+s_*^2)=O(\rho^{-1})`$. There is no factor $`2^D`$.
- So $`H_\omega=w_r*|F_\omega(ℬ\cdot)|^u`$ is bounded by its average along $`v_\omega`$ over length $`\rho`$, and, since $`w_r`$ is slowly varying, also by its average over the transverse $`r`$-disk. For $`y\in B(y_0,\rho)`$: $`H_\omega(y)\lesssim(\rho/r)^d\int_{|\pi_\omega(y-z)|\le r}H_\omega(z)w_\rho(z-y_0)dz`$. This is a sum of $`r`$-tubes in direction $`v_\omega`$ with total weight $`\lesssim(\rho/r)^dA_\omega`$, $`A_\omega=(w_\rho*|F_\omega(ℬ\cdot)|^u)(y_0)`$.
- For $`u\ge2`$, Hölder with $`\frac u2`$ and $`\frac u{u-2}`$: $`\sum H_\omega^{2/u}=\sum(A_\omega^{2/u-1}H_\omega)^{2/u}A_\omega^{(1-2/u)\cdot2/u}\le(\sum A_\omega^{2/u-1}H_\omega)^{2/u}(\sum A_\omega^{2/u})^{1-2/u}`$. So $`g_i:=(\sum_{\omega\subset\theta_i}H_\omega^{2/u})^{u/2}`$ is a sum of $`r`$-tubes of total weight $`\lesssim(\rho/r)^d(\sum A_\omega^{2/u})^{u/2}`$.
- Guth: $`\mathrm{av}_{B(y_0,\rho)}\prod g_i^{1/d}\lesssim\rho^{-(d+1)}r^{d+1}\prod_i[(\rho/r)^d(\sum A_\omega^{2/u})^{u/2}]^{1/d}=\prod_i(\sum A_\omega^{2/u})^{u/(2d)}`$, because the $`d+1`$ factors $`\rho/r`$ cancel $`(r/\rho)^{d+1}`$. Since $`\frac{2a}{(d+1)u}\le\frac1d`$, Jensen on the ball gives the same with the exponent $`\frac{2a}{(d+1)u}`$. Integration in $`y_0`$ is (34). No power of $`\rho/r`$, $`2^D`$ or $`s`$ is lost.

**One step.** $`u=\max(2,\frac{2ad}{d+1})`$. If $`u>2`$, then $`\frac1u=\frac{1+\beta_*(a-1)}{2a}`$ means $`\beta_*(a-1)=\frac{d+1}d-1=\frac1d`$. So $`\beta_*=\frac1{d(a-1)}<1`$. Interpolation of the local means gives $`X_u\le X_2^{\beta_*}X_{2a}^{1-\beta_*}`$. On balls of radius $`r_{i+1}=2^{2k_i}`$ in $`y`$ the frequency uncertainty in the old variables is $`\lesssim2^{D-2k_i}=2^{-k_{i+1}}`$, so local $`L^2`$ orthogonality holds for the cubes of depth $`k_{i+1}`$ with $`O(1)`$ neighbours. So $`X_2(k_i,r_i)\le C\,X_2(k_{i+1},r_{i+1})^{\beta_*}`$, with $`C`$ independent of $`i`$, $`D`$ and $`j_*`$. After $`J`$ steps $`H^{-C'}\lesssim C_J(\max_\omega K_\omega/K_*)^{\beta_*^J}`$.

*Where strict subcriticality enters.* The depth, measured from $`D`$, doubles in each step, and the exponent of the linear constant is multiplied by $`\beta_*`$. So the gain after $`J`$ steps is about $`(2\beta_*)^J`$ times the initial depth, and $`2\beta_*>1`$ iff $`a<1+\frac2d`$.

## J. Equal widths: end of the proof [32-34]

*Two widths.* We need widths $`s>\ell>h`$ with $`S\to0`$ at $`\ell`$ and no atom of $`S`$ at 0 at $`h`$, and with $`\ell^2=O(sh)`$. For $`q=a`$ this is Lemma 3.3: $`\ell^2/(sh)\sim2^{-3R/5}\to0`$. For $`q<a`$ take $`h=s_*`$, $`\ell^2\le2ss_*`$. Suppose $`S\ge\eta_0`$ at width $`\ell`$ on a set of paths of mass $`\ge c`$, with $`S\le\eta`$ at width $`s`$. On balls of radius $`s/s_*`$ (after rescaling the $`s`$-cube $`w`$ to size 1) the terminal weights are constant up to $`C`$. The unweighted estimate at $`q=a`$, which is already known, gives $`\|\chi_BF_w\|_{2a}^{2a}\le M^{o(1)}(\sum_v\|\chi_BF_v\|_{2a}^2)^a`$ for the cubes $`v`$ of width $`\ell`$. Then (10) with the masses $`m_v/m_w`$ gives $`\int|F_w|^{2a}W_w^{q-a}\le M^{o(1)}\sum_v(\frac{m_v}{m_w})^{1-q}K(M^{1-\eta_0})m_v^q=M^{o(1)}K(M^{1-\eta_0})m_w^q`$. The $`s`$-cubes are covered by $`M^{\eta+o(1)}`$ hyperplanes. For the cubes of one hyperplane 2.2.3 applies at width $`s`$; the triangle inequality over $`N_h`$ hyperplanes costs $`N_h^{2a-q}`$. So the integral of this part is $`\le M^{(2a-q)\eta-\alpha\eta_0/2+o(1)}K(M)`$. For small $`\eta`$ this contradicts (24).

*Gain for pairs.* Let $`D_0`$ be the bound for two retained $`\ell`$-cubes at distance $`\ge\kappa_0s`$. For $`q=a`$, Lemma 2.3 at width $`h`$ with $`K_1=K(M^{1-\eta_0})`$ gives $`D_0\lesssim M^{-\alpha\eta_0/2}K(M)`$. For $`q<a`$, Lemma 2.2 gives $`D_0\lesssim\kappa_0^{-a/2}`$. In both cases $`D_0\le M^{-\alpha\eta_0/4}K(M)`$.

*(35).* $`|UV|^a=(|U|^{2A}T_U^{-(A-a)})^{\beta/2}(|V|^{2A}T_V^{-(A-a)})^{\beta/2}(|UV|(T_UT_V)^{(a-1)/2})^{1-\beta}`$: the power of $`|U|`$ is $`A\beta+1-\beta=a`$, the power of $`T_U`$ is $`\frac12(-(A-a)\beta+(a-1)(1-\beta))=0`$. The two first factors are $`\lesssim K(M)^{\beta/2}`$ by (11) for one hyperplane. In the last one replace $`|UV|`$ by $`(T_UT_V)^{1/2}`$ on spatial balls of radius $`1/\ell`$. With (20): $`\int|UV|^aW^{q-a}\lesssim K^\beta(D_0^{q-1}K^{2-q})^{1-\beta}=K(D_0/K)^{(q-1)(1-\beta)}`$.

*Splitting.* A random grid of side $`s=2^{-j_0}`$; by the choice of $`j_0`$ each group has mass $`\le\frac12`$. Collect groups until the mass is $`\ge\frac14`$. Both sides then have mass in $`[\frac18,\frac34]`$. The $`\ell`$-cubes of each side are covered by $`M^{\eta+o(1)}`$ hyperplanes. So the mixed term is $`\le M^{2a\eta-\alpha\eta_0(q-1)(1-\beta)/4+o(1)}K(M)=o(K(M))`$. The end is $`1\le(\frac34)^{(q-1)/2a}+\tau^{q/2a}+o(1)`$, false for small $`\tau`$. The order of the choices is: $`\tau`$, $`\kappa_0`$, $`\eta_0`$ (possible since the limit law at $`h`$ has no atom at 0), $`\eta`$ (possible since $`S\to0`$ at $`\ell`$), then $`M\to\infty`$.

## K. Unequal widths [35-37]

**(36).** Let $`g`$ be supported in $`E=B\cap\{W_U\le u\}`$. $`Q_i`$ has a real symbol supported in the cube of $`f_i`$ and fixes $`f_i`$, so $`\langle U,g\rangle=\sum\langle f_i,Q_ig\rangle`$. At a point $`x`$ take the group $`1+s_i\,\mathrm{dist}(x,E)\sim2^j`$. Comparing all weights with one point $`y\in E`$ gives $`\sum W_i(x)\lesssim2^{Bj}W_U(y)\le2^{Bj}u`$. Hölder with $`\frac1{2a},\frac{q-1}{2a},\frac{a-q}{2a},\frac12`$ gives $`\sum|f_iQ_ig|\le G_U^{1/2a}(\sum\mu_i)^{(q-1)/2a}(\sum W_i)^{(a-q)/2a}(\sum|Q_ig|^2)^{1/2}`$. For $`j=0`$ the square function is bounded on $`L^2`$ since the cubes are disjoint. For $`j\ge1`$ the widths of the group at $`x`$ lie in an interval of ratio $`\le3`$, so there are at most two. For one width $`s`$ and centres $`c_i=s(n_i+\alpha)`$, $`Q_ig(x)`$ is a Fourier coefficient of the periodization of $`\check\chi(v)e^{2\pi i\alpha\cdot v}g(x-v/s)`$. Parseval and the decay of $`\check\chi`$ give $`\sum|Q_ig(x)|^2\lesssim_N\sum_k2^{-2Nk}\mathrm{av}_{x+(2^k/s)Q}|g|^2`$, and only $`k\ge j-O(1)`$ contribute. So the square function is $`\lesssim2^{-Nj}ℳ(|g|^2)^{1/2}`$. The set of $`x`$ is contained in $`C2^jB`$ because $`s_i\ge r`$. The weak $`L^2`$ bound and $`(2a)'<2`$ give a bound in $`L^{(2a)'}(C2^jB)`$ with the factor $`|2^jB|^{\frac12-\frac1{2a}}`$. The sum over $`j`$ converges for large $`N`$. Duality gives (36).

**Mixed term.** $`\int_0^\infty𝟏_{\{W_U\le u\}}(a-q)(u+w)^{q-a-1}du=(W_U+w)^{q-a}`$ and $`\int_0^\infty u^{(a-q)/a}(a-q)(u+w)^{q-a-1}du=c\,w^{(q-a)(1-1/a)}`$; the last integral converges since $`\frac{a-q}a<a-q`$. With $`w=W_V(x_B)`$, the slow variation of $`T_V,W_V`$ on spatial balls of radius $`1/r`$ and Hölder: $`\int|U|^2T_V^{a-1}W^{q-a}\lesssim(\int G_U)^{1/a}(\int T_V^aW_V^{q-a})^{1-1/a}\lesssim J^{1-1/a}`$. (13) with the higher moment on $`V`$ gives $`\int|UV|^aW^{q-a}\lesssim J^{\frac a{2A}+\frac12-\frac\vartheta a+\vartheta(1-\frac1a)}=J^{1-\vartheta/a}`$.

**End.** $`r`$ is the median width, so both masses are $`\le\frac12`$ and $`m_1^q+m_2^q\le2^{1-q}`$. For $`M=1`$: the level $`r`$ gives $`O(1)`$, the mixed term is $`o(J)`$, so $`1\le2^{(1-q)/2a}+o(1)`$, which is false. So $`J(1)<\infty`$ and $`J(M)\lesssim M^{2a-q}`$. For general $`M`$ take record values. The ancestors with $`\le M^{1-\eta}`$ labels give $`\le M^{o(1)}J(M^{1-\eta})\le M^{-\alpha\eta/2+o(1)}J(M)`$. The others are covered by $`M^{\eta+o(1)}`$ hyperplanes, and the mixed term is $`\le M^{a\eta+o(1)}J^{1-\vartheta/a}=o(J)`$ if $`a^2\eta<\alpha\vartheta`$.

## L. Removal of the loss, Prop. 4.1 [38-45]

Let $`X=\kappa_0^{a/2}K>2`$, $`m=1`$, $`W=W_U+W_V`$, $`\ell=(ss_*)^{1/2}\le C^{-1/2}\kappa_0s`$. All velocities of $`U`$ are $`O(s)`$ after subtraction of a tangent plane.

**(37).** $`R=\lceil(C/\sigma)^d\rceil`$ classes at most, each of size $`<2N_0/R`$; a hyperplane $`H`$ crosses $`O(R^{1-1/d})`$ simplices, so the points in crossed simplices are a part $`O(R^{-1/d})\le\frac\sigma2`$ of all points. If a full-dimensional simplex $`\triangle`$ is not crossed, $`H\cap\triangle=\emptyset`$. The segment from $`x\in\triangle`$ to its projection on $`H`$ leaves $`\triangle`$ through a facet, so $`\mathrm{dist}(x,\Gamma)\le\mathrm{dist}(x,H)`$. For a lower-dimensional simplex $`\mathrm{dist}(x,\Gamma)=0`$. Moving the points back changes both distances by at most $`\ell/4`$; the rational approximation costs $`\frac\sigma2`$ of mass.

**Widths.** For a centre $`c`$ in $`U`$ with the chosen width $`r>\ell`$: $`C_*r\le\mathrm{dist}(\nabla\phi(c),\Gamma)<2C_*r`$. If a cube of width $`r`$ contains a cube of width $`r'\le r/4`$ of the same colour, the two assigned velocities have distances to $`\Gamma`$ that are $`\ge C_*r`$ and $`<2C_*r'\le\frac12C_*r`$. But they differ by at most $`\Lambda\sqrt d\,r<\frac12C_*r`$. So this is impossible and the cubes of one colour are disjoint. The centre velocity of $`D`$ is within $`(2C_*+\Lambda\sqrt d)r_D`$ of $`\Gamma`$, so the $`M\lesssim\sigma^{-d}`$ hyperplanes of $`\Gamma`$ cover all $`D`$ at their own widths.

**Higher moment.** Prop. 1.4 for unequal widths at $`(A,q)`$, with waves $`U_D`$ and weights $`(Y_D^{A-a}W_D^{a-q})^{1/(A-q)}`$. The masses are $`\lesssim(\int|U_D|^{2a}W_D^{q-a})^{1/q}\le K^{1/q}m_D`$. So $`\int|U|^{2A}Y^{-(A-a)}W^{q-a}\lesssim_\varepsilon M^\varepsilon K`$.

**High part (38).** On a rectangle $`B`$ ($`s_*^{-1}`$ in space, $`(ss_*)^{-1}`$ in time) all weights of $`U`$ are constant up to $`C`$. Put $`\pi_D=m_D^{(q-1)/(a-1)}(W_D/W_U)^{(a-q)/(a-1)}`$ at $`z_B`$. The exponents sum to 1, so $`\sum\pi_D\le1`$, and for each subfamily $`\sum\pi_D\le(\sum m_D)^{(q-1)/(a-1)}`$. For a frequency $`(h,\tau)`$ of $`\chi_B\Pi Y_D`$:
```math
|\tau-\nabla\phi(c_D)\cdot h|\lesssim r_D|h|+s_*^2+(s+r_D)s_*\lesssim r_D|h|+\ell^2+r_D\ell\lesssim r_D|h|,
```
because $`|h|\gtrsim\ell`$, $`ss_*=\ell^2\le r_D\ell`$ and $`s_*\le\ell`$. So for given $`(h,\tau)`$ all contributing $`D`$ have $`\mathrm{dist}(\nabla\phi(c_D),H)\le2C_3r_D`$ with $`H=\{v\cdot h=\tau\}`$. Each terminal velocity $`v`$ of such a $`D`$ has $`\mathrm{dist}(v,H)+\ell\le(2C_3+\Lambda\sqrt d+1)r_D<C_*r_D\le\mathrm{dist}(v,\Gamma)`$. By (37) these $`D`$ have total mass $`\le\sigma`$. Here it is used that the width of $`D`$ is proportional to the distance to $`\Gamma`$, and that (37) holds for all $`H`$ at the same time. Lemma 2.1 with $`\eta=\sigma^{(q-1)/(a-1)}`$ gives the factor $`\sigma^{(q-1)/(3-a)}`$, and $`\pi_D^{1-a}W_U^{q-a}=m_D^{1-q}W_D^{q-a}`$ gives $`\sum_Dm_D^{1-q}\int|\Pi Y_D|^aW_D^{q-a}\lesssim\sum_Dm_D^{1-q}Km_D^q\le K`$.

**Low part (39).** $`(1-\Pi)Y_D=P_D(1-\Pi)|U_D|^2`$, and $`|(1-\Pi)|U_D|^2|\lesssim\sum_{H\subset D}P_H|U_H|^2`$ as in (9). The metric of $`H`$ is bounded by that of $`D`$, since $`\ell\le r_D`$ and $`\ell\cdot O(r_D)|u|\le O(r_D^2|u|)`$. So $`P_DP_H\lesssim P_H`$ on $`|U_H|^2`$ if $`P_D`$ has the higher order of decay.

**Balance.** With $`0<a-1<1`$, (22) and (38):
```math
\int\frac{Y^{a-1}|V|^2}{W^{a-q}}\lesssim K\big(X^{-2(a-1)(q-1)/a}+\sigma^{(q-1)(a-1)/(a(3-a))}\big).
```
For $`\sigma=X^{-2(3-a)}`$ both terms are equal. (13) gives the factor $`(M^\varepsilon)^{a/2A}\cdot X^{-2\vartheta(a-1)(q-1)/a}=M^{a\varepsilon/2A}X^{-2\delta}`$ with $`\delta=\frac{(q-1)(A-a)}{2A}`$. Since $`M\lesssim X^{2d(3-a)}`$ and $`\varepsilon=\frac{(q-1)(A-a)}{2da(3-a)}`$, the first factor is $`\lesssim X^\delta`$. So $`\int|UV|^aW^{q-a}\lesssim KX^{-\delta}`$. $`\varepsilon`$ depends only on $`d,a,q,A`$, so $`C_\varepsilon`$ is an admissible constant.

## M. The critical exponent

Take all $`N^d`$ lattice caps with $`s_*=\frac1N`$ and equal waves of size 1 on a common large ball of volume $`𝒱`$. Then $`|F|\sim N^d`$ on balls of radius $`c`$ around the points of a lattice with the spacing $`N`$ in each space variable and $`N^2`$ in time. So $`\int|F|^{2A}\gtrsim𝒱 N^{2Ad-d-2}`$, and $`(\sum\|f_i\|_{2A}^2)^A=𝒱N^{dA}`$. The ratio is $`N^{d(A-1-2/d)}`$. The velocities lie on $`M=N`$ parallel hyperplanes. So for $`A>1+\frac2d`$ Prop. 1.4 fails with the power $`M^{d(A-1-2/d)}`$. If $`a=1+\frac2d`$, then every $`A>a`$ is of this kind. In Section 4 the loss would be at least $`\sigma^{-d\cdot d(A-a)\cdot\frac a{2A}}`$, and the gain from (38) is $`\sigma^{\vartheta(q-1)(a-1)/(a(3-a))}=\sigma^{(q-1)(A-a)/(2A(3-a))}`$. Since $`d^2a>1>\frac{q-1}{3-a}`$, the loss is larger. So the proof does not reach the critical exponent, where the statement is false.

## N. Corollary 1.6 (waveguides) and Yang's Theorem 3.3

This part is not needed for P344. Source of the theorem: K. Yang, arXiv:2612.31158v1 (18 December 2026, unrefereed), Theorem 3.3 (p. 12) and its proof in Section 4 (pp. 16-21). I read pp. 11-22 completely.

**Theorem 3.3 of Yang.** Let $`2<p\le4`$, $`\tau=\frac{p-2}4`$, $`H`$ a finite-dimensional Hilbert space, $`V(t):H\to\{\text{functions on }Y\}`$ linear, $`V=0`$ outside a bounded time interval, and $`\int_{I\times Y}|V(t)b|^p\le|I|^\tau\|b\|^p`$ for all bounded intervals $`I`$. Then $`\|V(t)S(t)f\|_{L^p(dt\,dx\,dy)}\le C_p\|f\|_{L^2(ℝ;H)}`$, $`S(t)=e^{it\partial_x^2}`$.

*My check of the proof.*
1. (Finite constant.) For $`Y`$ of finite measure and bounded $`V(t)e_i`$ the best constant $`A`$ is finite by the $`L^6`$ Strichartz inequality and Hölder. The general case follows by truncation with one common indicator and monotone convergence.
2. (Normalization.) $`V_{new}(s)=T^{(1-\tau)/p}V(t_0+Ts)`$ and $`f_{new}(X)=T^{1/4}(S(t_0)f)(\sqrt TX)`$ change the $`p`$-th power of the output by $`T^{1-\tau+p/4-3/2}=1`$ and keep the hypothesis. $`2T`$ is the smallest length of an interval with output share $`c`$. So $`|t|\le1`$ has the share $`c`$ and $`|t|\ge2`$ has at least $`1-3c`$. For small $`c`$: $`\kappa^2=c^{2/p}+(1-3c)^{2/p}>1`$, because $`\frac2p<1`$.
3. (Two charts.) $`\psi_{z,v}=e^{ivx}\varphi(x-z)`$, $`(z,v)\inℤ^2`$, is a tight frame. For $`|t|\ge2`$ put $`s=-1/t`$, $`X=sx`$. The factor $`|s|^{p/2-3}ds=|t|^{-2\tau}dt`$ and the hypothesis on the shells $`|t|\sim2^k`$ give $`\sum_k2^{-2k\tau}2^{k\tau}<\infty`$. By the explicit kernel, the packet in the second chart has the centre $`-2v+sz`$ and the frequency $`z/2`$; in the first chart $`z+2sv`$ and $`v`$.
4. (Transversality.) $`(z,v)\mapsto(z+2sv,-2v+s'z)`$ has the determinant $`-2(1+ss')`$, $`|ss'|\le\frac12`$. So $`\sum_ah^1_{aQ}h^2_{aQ'}\lesssim1`$ for one cell in each chart.
5. (One cell.) $`\|\sum c_aP_a(s,\cdot)\|_{L^p([j,j+1])}\lesssim(\sum_ah_{aQ}|c_a|^{p'})^{1/p'}`$: trivial for $`p=\infty`$, Gram matrix for $`p=2`$, then Riesz-Thorin with the measure $`h_{aQ}`$ on the coefficients.
6. (Allocation.) $`\Gamma_l(Q)=\sum_ah^l_{aQ}b_a^2\int_Y|V_l(s)u_a|^p`$, $`D^l_a=\int h^l_{aQ}\Gamma_l`$, $`D_a=D^1_a+D^2_a`$. The part $`f_l`$ has the coefficients $`\frac{D^l_a}{D_a}b_a`$, so $`\|f_1\|^2+\|f_2\|^2\le1`$. The error in chart $`l`$ has the factors $`d_a=D^{3-l}_a/D_a`$. With $`W_Q=\sum_ah^l_{aQ}b_a^2/D_a`$ one has $`\int\Gamma_lW\le1`$ and, by 4, $`\sum_ah^l_{aQ}D_a^{3-l}\lesssim1`$. Hölder with $`p-1`$ and $`\frac{p-1}{p-2}`$, then $`d_a^{p/(p-2)}\le d_a^{1/2}`$ (since $`p\le4`$) and Cauchy-Schwarz give the error $`\lesssim\Gamma_l(Q)W_Q^{(p-2)/2}`$ on the cell. Since $`\frac{p-2}2\le1`$, its integral is $`\lesssim1`$.
7. (End.) For a unit datum with output norm $`B`$: $`\kappa B\le(\sum_l(A\|f_l\|+C)^2)^{1/2}\le A+\sqrt2C`$. So $`A\le\sqrt2C/(\kappa-1)`$.

All steps are right. The constant depends only on $`p`$.

**Corollary 1.6.** Let $`d=d_1+d_2`$, $`p=2+\frac4d`$, so $`\frac12-\frac1p=\frac1{d+2}`$, $`pd=2(d+2)`$, $`\tau=\frac1d`$, and $`p\le4`$ as $`d\ge2`$. Write $`ℳ=\min\{N,M_G\}`$.
- *$`j=0`$.* Rescaling $`J`$ to length 1 replaces $`G`$ by $`|J|G`$. Cor. 1.5 in dimension $`d_2`$ applies since $`p<2+\frac4{d_2}`$ (and $`p\le4`$ if $`d_2=1`$). $`M_{|J|G}\lesssim|J|^{-d_2/2}M_G`$ gives the power $`\frac1p-\frac{d_2}{2(d+2)}=\frac{d_1}{pd}`$ of $`|J|`$.
- *Short intervals, $`j-1\to j`$.* $`w=𝟏_J`$: $`\int_{I\times X_{j-1}}w|U_{j-1}g|^p\le Cℳ^{p/(d+2)}|I\cap J|^{(d_1-j+1)/d}`$ and $`|I\cap J|^{(d_1-j+1)/d}\le|J|^{(d_1-j)/d}|I|^{1/d}`$. This is the hypothesis with $`\tau=\frac1d`$.
- *All unit intervals, $`j-1\to j`$.* Weights $`w_\gamma`$ with $`\|w\|_{\ell^{d/(d-j)}}=1`$; $`j\le d_1<d`$. For $`|I|\le1`$ use the short bound and $`d_1-j+1\ge1`$. For $`|I|>1`$ at most $`3|I|`$ unit intervals meet $`I`$, and Hölder with $`\frac{d-j}d+\frac{j-1}d+\frac1d=1`$ gives $`(3|I|)^{1/d}`$. Duality between $`\ell^{d/(d-j)}`$ and $`\ell^{d/j}`$.
- *$`j=d_1`$.* $`\ell^{d/d_1}`$ of the $`p`$-th powers is $`\ell^q`$ of the norms, $`q=\frac{pd}{d_1}=\frac{2(d+2)}{d_1}`$. General data: finite sums of tensors, truncation in $`k`$, Fatou.
- *Lower bound.* A Gaussian in $`ℝ^{d_1}`$ times the example of Cor. 1.5 on $`0\le t\le\frac1{16}`$, where all phases are $`\le\frac\pi4`$.

So Corollary 1.6 is right.
