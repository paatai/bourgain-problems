*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Its theorem is Theorem 1.1 of Z. Wang's preprint; the proof is independent of his. Another AI agent audited this text in a hostile way (`AUDIT-VARYING-SLOPE.md`: valid with minor fixes) and proved the critical step again (`SECOND-DERIVATION-VARYING-SLOPE.md`). The corrections F1 to F4 of the audit, which concern the credit and one sentence on the norm, are made in the text. The text is not refereed, and no human has checked it. The line numbers in the audits refer to the text without this heading (two lines less). sha256 of the audited version: 09aea4da54bc6073e662a80b58d4d94f648dab35600e0997e05d3e2dffb21630.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# For which curves is the bilinear average compact? A second proof of a theorem of Z. Wang

**Status.** The equivalence of (i), (ii) and (iii) in Theorem 1 is Theorem 1.1 of Z. Wang, *Compactness of bilinear averages along smooth curves*, Hexagon 2612.09441 (version 1 of 27 December 2026, not refereed).
This text gives a second proof by a different method; its author knew the statement but not the proof. Statement (iv) and weights in $`L^2`$ are added. The proof is self-contained (textbook
Fourier analysis and measure theory only) and needs only $`\alpha\in C^1`$.

## 0. Setting, theorem, idea

$`e(t)=e^{2\pi i t}`$, $`\hat f(\xi)=\int f(x)e(-x\xi)\,dx`$, $`\|\cdot\|`$ is the norm of $`L^2(ℝ)`$, $`|S|`$ is the
Lebesgue measure of $`S`$. "$`\hat f=0`$ on $`S`$" means almost everywhere on $`S`$.

Let $`\alpha:ℝ\toℝ`$ be of class $`C^1`$, let $`w\in L^2(ℝ)`$ be complex valued with compact support,
and $`U=\{y:w(y)\ne 0\}`$. Put
```math
\Lambda_w(f,g,h)=\iint f(x+\alpha(y))\,g(x+y)\,h(x)\,w(y)\,dy\,dx .
```
The Cauchy-Schwarz inequality for the functions $`f(x+\alpha(y))w(y)`$ and $`g(x+y)h(x)`$ of $`(x,y)`$ gives
```math
\iint |f(x+\alpha(y))\,g(x+y)\,h(x)\,w(y)|\,dy\,dx\le \|w\|\,\|f\|\,\|g\|\,\|h\| .\qquad(0.1)
```
Hence $`T_w(f,g)(x)=\int f(x+\alpha(y))g(x+y)w(y)\,dy`$ converges absolutely for a.e. $`x`$,
$`\|T_w(f,g)\|\le\|w\|\|f\|\|g\|`$, and $`\Lambda_w(f,g,h)=\int T_w(f,g)\,h`$.

For $`N\ge1`$ let $`\varepsilon_w(N)`$ be the supremum of $`|\Lambda_w(f,g,h)|`$ over all $`f,g,h`$ in the unit ball of
$`L^2(ℝ)`$ for which **at least one** of $`\hat f,\hat g,\hat h`$ vanishes on $`(-N,N)`$.

**Theorem 1.** Assume

(H) $`|\{y\in U:\alpha'(y)=a\}|=0`$ for every real $`a`$.

Then the following are equivalent:

- (i) (D): for every compact interval $`Q`$, $`\sup\{\|T_w(f,g)\|_{L^2(Q)}:\|f\|,\|g\|\le1,\ \hat f=0\text{ on }(-N,N)\}\to0`$ as $`N\to\infty`$;
- (ii) (K): $`\{T_w(f,g)|_{[0,1]}:\|f\|,\|g\|\le1\}`$ is relatively compact in $`L^2[0,1]`$;
- (iii) there are no real $`c,A,B`$ with $`cAB\ne0`$ such that $`e^{c\alpha(y)}=Ae^{cy}+B`$ for all $`y`$ in a subset of $`U`$ of positive measure;
- (iv) $`\varepsilon_w(N)\to0`$ as $`N\to\infty`$.

For $`w=\tau\in C_c^\infty(ℝ)`$, $`\tau\not\equiv0`$, the equivalence of (i), (ii), (iii) is Theorem 1.1 of Wang.

**Idea.** At frequency $`\lambda`$ look at the functions at a scale $`r`$ with $`1/\lambda\ll r\ll 1`$ that is so small that
$`\alpha`$ is affine up to $`o(1/\lambda)`$ at this scale. There the form is explicit: the local frequencies
$`\xi_1,\xi_2,\xi_3`$ of $`f,g,h`$ at the points $`x+\alpha(y)`$, $`x+y`$, $`x`$ must be in the ratio
$`1:-\alpha'(y):\alpha'(y)-1`$. One application of Cauchy-Schwarz removes one of the three functions. With only two
functions left one can pass to the limit $`\lambda\to\infty`$ in the sense of measures, because the product of two weakly
convergent sequences of measures converges weakly. If there is no decay, the limit measures have atoms, and the atoms give
measurable functions that satisfy the frequency relation exactly on a set of positive measure. This is a functional
equation of Cauchy type; its solutions are exponentials, and this is the relation in (iii). Sets on which only a part of the
relation holds are cut off, which is possible because the weight may be any $`L^2`$ function.

The implications: Section 1: (iv) ⟹ (i), (ii). Section 2: (i) ⟹ (iii) and (ii) ⟹ (iii). Sections 3-8: (iii) ⟹ (iv).

## 1. (iv) implies (i) and (ii)

If $`\hat f=0`$ on $`(-N,N)`$ then
$`\|T_w(f,g)\|_{L^2(Q)}\le\|T_w(f,g)\|=\sup_{\|h\|\le1}|\Lambda_w(f,g,h)|\le\varepsilon_w(N)`$. This gives (i).

Let $`P^N`$ be the Fourier projection $`\widehat{P^NF}=1_{(-N,N)}\hat F`$. For $`\|f\|,\|g\|\le1`$ and $`F=T_w(f,g)`$,
```math
\|F-P^NF\|=\sup\Big\{\Big|\int Fh\Big|:\|h\|\le1,\ \hat h=0\text{ on }(-N,N)\Big\}\le\varepsilon_w(N).
```
The operator $`F\mapsto1_{[0,1]}P^NF`$ is Hilbert-Schmidt, hence compact, and $`\|F\|\le\|w\|`$. So the set in (K) lies in the
$`\varepsilon_w(N)`$-neighbourhood of a relatively compact set, for every $`N`$. As $`\varepsilon_w(N)\to0`$, it is totally
bounded. This gives (ii).

## 2. (i) implies (iii), and (ii) implies (iii)

((H) is not used here.) Suppose that (iii) fails: there are real $`c,A,B`$, $`cAB\neq0`$, such that
$`P=\{y\in U:e^{c\alpha(y)}=Ae^{cy}+B\}`$ has positive measure. For $`\phi_1,\phi_2,\phi_3\in C_c^\infty(ℝ)`$ and
$`t>0`$ let
```math
f_t(x)=\phi_1(x)e(te^{cx}),\quad g_t(x)=\phi_2(x)e(-tAe^{cx}),\quad h_t(x)=\phi_3(x)e(-tBe^{cx}).
```
With $`\sigma(y)=e^{c\alpha(y)}-Ae^{cy}-B`$,
```math
\Lambda_w(f_t,g_t,h_t)=\int w(y)\Big[\int\phi_1(x+\alpha(y))\phi_2(x+y)\phi_3(x)\,e\big(t\,\sigma(y)e^{cx}\big)\,dx\Big]dy .
```
If $`\sigma(y)\ne0`$, the inner integral tends to $`0`$ as $`t\to\infty`$ (substitute $`z=e^{cx}`$ and use the
Riemann-Lebesgue lemma). It is bounded uniformly in $`y,t`$, and $`w\in L^1`$. By dominated convergence
```math
\Lambda_w(f_t,g_t,h_t)\to\ell:=\iint\phi_1(x+\alpha(y))\phi_2(x+y)\phi_3(x)\,w(y)1_P(y)\,dy\,dx .
```

*One can choose $`\phi_1,\phi_2\in C_c^\infty(ℝ)`$, $`\phi_3\in C_c^\infty(0,1)`$ with $`\ell\ne0`$.* Let $`\phi_1=1`$ on the
compact set $`\{x+\alpha(y):x\in[0,1],y\in\mathrm{supp}\,w\}`$. If $`\ell=0`$ for all $`\phi_2,\phi_3`$, then for every
$`\phi_2`$ the continuous function $`x\mapsto\int\phi_2(x+y)w(y)1_P(y)dy`$ vanishes on $`(0,1)`$, in particular at $`x=1/2`$. As
$`\phi_2`$ is arbitrary, $`w1_P=0`$ a.e., which contradicts $`P\subset U`$, $`|P|>0`$.

Fix such $`\phi_1,\phi_2,\phi_3`$. For each $`\xi`$, $`\hat f_t(\xi)\to0`$ and $`\hat h_t(\xi)\to0`$ as $`t\to\infty`$ (same
substitution, $`B\ne0`$), and $`|\hat f_t|\le\|\phi_1\|_1`$.

*(D) fails.* Fix $`N`$. By dominated convergence $`\int_{-N}^N|\hat f_t|^2\to0`$. Let $`f_t^N`$ be $`f_t`$ with the frequencies in
$`(-N,N)`$ removed. By (0.1), $`\Lambda_w(f_t^N,g_t,h_t)-\Lambda_w(f_t,g_t,h_t)\to0`$, so
$`\Lambda_w(f^N_t,g_t,h_t)\to\ell`$. As $`h_t`$ vanishes outside $`[0,1]`$, the supremum in (D) with $`Q=[0,1]`$ is at least
$`|\ell|/(\|\phi_1\|\|\phi_2\|\|\phi_3\|)>0`$ for every $`N`$. As $`|h_t|\le\|\phi_3\|_\infty`$, the same functions give $`\sup\|T_w(f,g)\|_{L^1([0,1])}\ge|\ell|/(\|\phi_1\|\|\phi_2\|\|\phi_3\|_\infty)`$ for every $`N`$. The other direction is the Cauchy-Schwarz inequality on $`Q`$. So Theorem 1 remains true with $`L^1(Q)`$ in place of $`L^2(Q)`$ in (i).

*(K) fails.* If (K) holds, there are $`t_n\to\infty`$ such that $`T_w(f_{t_n},g_{t_n})`$ converges in $`L^2[0,1]`$. The
functions $`h_{t_n}`$ are bounded in $`L^2[0,1]`$ and tend to $`0`$ weakly (Riemann-Lebesgue). Hence
$`\Lambda_w(f_{t_n},g_{t_n},h_{t_n})=\int_0^1T_w(f_{t_n},g_{t_n})h_{t_n}\to0`$, which contradicts $`\ell\ne0`$. $`\square`$

## 3. The class 𝒲; one frequency scale

Let 𝒲 be the set of all $`w\in L^2(ℝ)`$ with compact support such that $`\varepsilon_w(N)\to0`$. By (0.1)
```math
\varepsilon_{w+v}\le\varepsilon_w+\varepsilon_v,\qquad \varepsilon_w(N)\le\varepsilon_v(N)+\|w-v\| .\qquad(3.1)
```
So 𝒲 is a linear space, and if $`w_k\in𝒲`$, $`\|w-w_k\|\to0`$ and $`w`$ has compact support, then $`w\in𝒲`$.

For $`\lambda\ge1`$ let $`\sigma_w(\lambda)`$ be the supremum of $`|\Lambda_w(f,g,h)|`$ over $`f,g,h`$ in the unit ball of $`L^2`$ such
that $`\hat f,\hat g,\hat h`$ vanish outside $`[-\lambda,\lambda]`$ and at least one of them vanishes on
$`(-\lambda/2,\lambda/2)`$.

**Lemma 1.** For $`N\ge1`$, $`\varepsilon_w(N)\le16\sup\{\sigma_w(2^m):m\inℕ,\ 2^m>N\}`$. In particular, if
$`\sigma_w(2^m)\to0`$ as $`m\to\infty`$, then $`w\in𝒲`$.

*Proof.* Let $`D_0=\{|\xi|<1\}`$, $`D_j=\{2^{j-1}\le|\xi|<2^j\}`$ for $`j\ge1`$; for a set $`S`$ of integers $`\geq0`$ let $`P_S`$ be the
Fourier projection onto $`\bigcup_{j\in S}D_j`$. By continuity we may assume that $`\hat f,\hat g,\hat h`$ have compact
support, so that $`f=\sum_jP_{\{j\}}f`$ is a finite sum, and likewise for $`g,h`$.

*Claim:* $`\Lambda_w(P_{\{j_1\}}f,P_{\{j_2\}}g,P_{\{j_3\}}h)=0`$ unless at least two of $`j_1,j_2,j_3`$ are
$`\ge\max(j_1,j_2,j_3)-1`$. For $`u,v,z\in L^2`$ whose Fourier transforms have compact support, and for every $`y`$,
```math
\int u(x+\alpha(y))v(x+y)z(x)\,dx=\iint\hat u(\xi_1)\hat v(\xi_2)\hat z(-\xi_1-\xi_2)\,e(\xi_1\alpha(y)+\xi_2y)\,d\xi_1d\xi_2 .
```
So the form vanishes unless there are $`\xi_i\in D_{j_i}`$ with $`\xi_1+\xi_2+\xi_3=0`$. If the maximum $`m`$ is attained by $`j_1`$,
say, and $`j_2,j_3\le m-2`$, then $`|\xi_2+\xi_3|<2\cdot2^{m-2}=2^{m-1}\le|\xi_1|`$, which is impossible.

Fix $`m\ge1`$. The triples with maximum $`m`$ and at least two entries $`\ge m-1`$ form the disjoint union of $`16`$ product
sets $`S_1\times S_2\times S_3`$, where each $`S_i`$ is $`\{m\}`$, $`\{m-1\}`$ or $`\{0,\dots,m-2\}`$, at least one $`S_i`$ is
$`\{m\}`$ and at most one is $`\{0,\dots,m-2\}`$ (there are $`2^3-1`$ choices without and $`3(2^2-1)`$ with a factor of the third
kind). For each of them
$`|\Lambda_w(P_{S_1}f,P_{S_2}g,P_{S_3}h)|\le\sigma_w(2^m)\|P_{S_1}f\|\|P_{S_2}g\|\|P_{S_3}h\|`$. For a fixed kind of product set
two of the $`S_i`$ are of the form $`\{m\}`$ or $`\{m-1\}`$; by Cauchy-Schwarz the sum over $`m`$ of the products of the three norms is
at most $`\|f\|\|g\|\|h\|`$. If one of $`\hat f,\hat g,\hat h`$ vanishes on $`(-N,N)`$, only the $`m`$ with $`2^m>N`$ contribute (and
$`m\ge1`$ for them, as $`N\ge1`$). Summation over the $`16`$ kinds gives the lemma. $`\square`$

## 4. Notation; reduction to bounded functions

**In Sections 4-7**, $`I`$ is a compact interval such that $`\alpha'(y)\notin\{0,1\}`$ for $`y\in I`$, and $`w`$ is a bounded
measurable function with $`w=0`$ outside $`I`$. Put
```math
\begin{aligned} &\pi_1(x,y)=x+\alpha(y),\quad \pi_2(x,y)=x+y,\quad \pi_3(x,y)=x,\\ &\kappa_1(y)=1,\quad \kappa_2(y)=-\alpha'(y),\quad \kappa_3(y)=\alpha'(y)-1,\qquad \gamma_{ij}(y)=\pi_i(x,y)-\pi_j(x,y)\quad(i\ne j). \end{aligned}
```
So $`\gamma_{23}(y)=y`$, $`\gamma_{21}(y)=y-\alpha(y)`$, $`\gamma_{13}(y)=\alpha(y)`$, $`\gamma_{ji}=-\gamma_{ij}`$, and
$`\kappa_1+\kappa_2+\kappa_3=0`$. There are constants with $`0<\kappa_-\le|\kappa_i(y)|\le\kappa_+`$ for $`y\in I`$. If
$`\{i,j,k\}=\{1,2,3\}`$, then $`|\gamma_{ij}'|=|\kappa_k|`$, so $`\gamma_{ij}`$ is strictly monotone on $`I`$; the map
$`(x,y)\mapsto(\pi_i(x,y),\pi_j(x,y))`$ is injective on $`ℝ\times I`$ and its Jacobian determinant is $`\pm\kappa_k(y)`$.
We write $`F^1,F^2,F^3`$ for $`f,g,h`$.

$`C`$ denotes constants that depend only on $`\alpha,I,w`$, on the interval $`J`$ of Lemma 2, and on fixed auxiliary functions; never on
$`n`$, $`\lambda`$, $`r`$, or on the functions $`F^i`$.

**The $`L^{3/2}`$ bound.** For nonnegative numbers
$`F^1F^2F^3=\prod_{i<j}\big((F^i)^{3/2}(F^j)^{3/2}\big)^{1/3}`$. By Hölder's inequality with exponents $`(3,3,3)`$ and the changes of
variables $`(x,y)\mapsto(\pi_i,\pi_j)`$,
```math
|\Lambda_w(F^1,F^2,F^3)|\le\|w\|_\infty\prod_{i< j}\Big(\int_I\!\int|F^i(\pi_i)|^{3/2}|F^j(\pi_j)|^{3/2}dx\,dy\Big)^{1/3} \le C\prod_{i=1}^3\|F^i\|_{L^{3/2}} .\qquad(4.1)
```

**Multipliers.** Fix $`\chi_0,\chi_1\in C_c^\infty(ℝ)`$ with $`\chi_0=1`$ on $`[-1,1]`$, $`\chi_0=0`$ outside $`[-2,2]`$,
$`\chi_1=1`$ on $`\{\frac12\le|\xi|\le1\}`$, $`\chi_1=0`$ outside $`\{\frac14\le|\xi|\le2\}`$. For $`\lambda\ge1`$ let $`Q_\lambda`$ and
$`Q_\lambda'`$ be the operators with Fourier multipliers $`\chi_0(\xi/\lambda)`$ and $`\chi_1(\xi/\lambda)`$. They are convolutions
with $`k_\lambda(x)=\lambda k(\lambda x)`$ and $`k'_\lambda(x)=\lambda k'(\lambda x)`$, where $`k,k'`$ are Schwartz functions. So
```math
\|k_\lambda\|_{L^1}+\|k_\lambda'\|_{L^1}\le C,\qquad |k_\lambda(x)|+|k'_\lambda(x)|\le C\lambda^{-3}|x|^{-4}\quad(x\ne0,\ \lambda\ge1).\qquad(4.2)
```

**Lemma 2.** Suppose $`w\notin𝒲`$. Then there are $`\delta>0`$, a compact interval $`J`$, an index $`i_0\in\{1,2,3\}`$, numbers
$`\lambda_n\to\infty`$ and measurable functions $`f_n^i`$ ($`i=1,2,3`$) with $`|f_n^i|\le1`$, $`f_n^i=0`$ outside $`J`$, such that the
functions $`F_n^i=Q_n^if_n^i`$, with $`Q_n^i=Q_{\lambda_n}`$ for $`i\ne i_0`$ and $`Q_n^{i_0}=Q'_{\lambda_n}`$, satisfy
$`|\Lambda_w(F_n^1,F_n^2,F_n^3)|\ge\delta`$ for all $`n`$.

*Proof.* *Step 1.* By Lemma 1 there are $`\delta_0>0`$, $`\lambda_n\to\infty`$ and $`g_n^1,g_n^2,g_n^3`$ in the unit ball of
$`L^2`$, with frequencies in $`[-\lambda_n,\lambda_n]`$, one of them with no frequencies in $`(-\lambda_n/2,\lambda_n/2)`$, such that
$`|\Lambda_w(g_n^1,g_n^2,g_n^3)|\ge\delta_0`$. After passing to a subsequence the index of that one is a fixed $`i_0`$. Then
$`g_n^i=Q_n^ig_n^i`$.

*Step 2 (localization in space).* Let $`L\ge1`$ be an integer with $`|y|\le L`$, $`|\alpha(y)|\le L`$ for $`y\in I`$. For
$`m\inℤ`$ put $`g^i_{n,m}=1_{[m,m+1)}g_n^i`$ and $`G^i_{n,m}=Q_n^ig^i_{n,m}`$. By (4.2),
$`|G^i_{n,m}(x)|\le C\,\mathrm{dist}(x,[m,m+1))^{-4}\|g^i_{n,m}\|`$ outside $`[m,m+1]`$, so for $`d\ge1`$
```math
\Big(\int_{\mathrm{dist}(x,[m,m+1))\ge d}|G^i_{n,m}|^2dx\Big)^{1/2}\le Cd^{-3}\|g^i_{n,m}\| .
```
Consider a triple $`(m_1,m_2,m_3)`$ with $`D:=\max(|m_1-m_3|,|m_2-m_3|)\ge2L+4`$, and let $`i\in\{1,2\}`$ with $`|m_i-m_3|=D`$. For
$`y\in I`$ we have $`|\pi_i-\pi_3|\le L`$. Hence $`\pi_i`$ and $`\pi_3`$ cannot both have distance $`<D/4`$ from $`[m_i,m_i+1)`$ and
$`[m_3,m_3+1)`$ respectively: otherwise $`D<L+1+D/2`$, that is $`D<2L+2`$. So (0.1) gives
```math
|\Lambda_w(G^1_{n,m_1},G^2_{n,m_2},G^3_{n,m_3})|\le CD^{-3}\prod_i\|g^i_{n,m_i}\| .
```
For fixed integers $`a,b`$ we have $`\sum_m\|g^1_{n,m+a}\|\|g^2_{n,m+b}\|\|g^3_{n,m}\|\le1`$, by Cauchy-Schwarz and
$`\sum_m\|g^i_{n,m}\|^2\le1`$. There are $`8D`$ pairs $`(a,b)`$ with $`\max(|a|,|b|)=D`$. So the triples with $`D\ge R`$ contribute at
most $`C\sum_{D\ge R}D^{-2}\le C/R`$, and we fix an integer $`R\ge2L+4`$, independent of $`n`$, for which this is $`\le\delta_0/2`$. The
remaining triples also give an absolutely convergent sum, and by continuity of $`\Lambda_w`$ and of $`Q_n^i`$ the sum over all triples is
$`\Lambda_w(g_n^1,g_n^2,g_n^3)`$. Therefore
```math
\sum_{|a|,|b|< R}\ \sum_m|\Lambda_w(G^1_{n,m+a},G^2_{n,m+b},G^3_{n,m})|\ge\delta_0/2 .
```
There are fewer than $`4R^2`$ pairs $`(a,b)`$. Hence for each $`n`$ there are $`a,b,m`$ such that
$`|\Lambda_w(G^1_{n,m+a},G^2_{n,m+b},G^3_{n,m})|\ge\delta_1\|g^1_{n,m+a}\|\|g^2_{n,m+b}\|\|g^3_{n,m}\|>0`$ with
$`\delta_1=\delta_0/(8R^2)`$. The form $`\Lambda_w`$ does not change if its three arguments are translated by the same amount, and the operators
$`Q_n^i`$ commute with translations. We translate by $`-m`$ and normalize, and get functions $`\tilde f_n^i`$ with $`\|\tilde f_n^i\|=1`$,
$`\tilde f_n^i=0`$ outside $`J:=[-R,R+1]`$ and
$`|\Lambda_w(Q_n^1\tilde f^1_n,Q_n^2\tilde f^2_n,Q_n^3\tilde f^3_n)|\ge\delta_1`$.

*Step 3 (truncation).* For $`A\ge1`$ let $`\tilde f_n^{i,A}=\tilde f_n^i1_{\{|\tilde f_n^i|\le A\}}`$. Then
$`\|\tilde f_n^i-\tilde f_n^{i,A}\|_{3/2}\le\big(A^{-1/2}\int|\tilde f_n^i|^2\big)^{2/3}=A^{-1/3}`$, and
$`\|\tilde f_n^i\|_{3/2}\le|J|^{1/6}`$. By (4.1) and (4.2), replacing the $`\tilde f_n^i`$ by the $`\tilde f_n^{i,A}`$ changes the
value of the form by at most $`CA^{-1/3}`$. Fix $`A`$ with $`CA^{-1/3}\le\delta_1/2`$. The functions
$`f_n^i=A^{-1}\tilde f_n^{i,A}`$ have the required properties with $`\delta=\delta_1/(2A^3)`$. $`\square`$

By (4.2), the functions of Lemma 2 satisfy:

- (P1) $`\|F_n^i\|_\infty\le C`$ and $`\|F_n^i\|\le C`$;
- (P2) $`\hat F_n^i=0`$ outside $`[-2\lambda_n,2\lambda_n]`$, and $`\hat F_n^{i_0}=0`$ on $`(-\lambda_n/4,\lambda_n/4)`$;
- (P3) $`\int_{\mathrm{dist}(x,J)\ge1}|F_n^i(x)|^2dx\to0`$ as $`n\to\infty`$.

## 5. Averaging over small translations

Fix $`\theta\in C_c^\infty(ℝ)`$, $`\theta\ge0`$, $`\theta(0)>0`$, $`\mathrm{supp}\,\theta\subset[-1,1]`$. For $`r>0`$ and
$`F\in L^2\cap L^\infty`$ put
```math
V_rF(p,\zeta)=\int F(p+rs)\,\theta(s)\,e(-\zeta s)\,ds .
```
By Plancherel's theorem in $`\zeta`$, and by $`V_rF(p,\zeta)=\int\hat F(\xi)\hat\theta(\zeta-r\xi)e(p\xi)d\xi`$ and Plancherel's theorem in $`p`$,
```math
|V_rF|\le C\|F\|_\infty,\qquad \int|V_rF(p,\zeta)|^2d\zeta=\int|F(p+rs)|^2\theta(s)^2ds\le C\|F\|_\infty^2,\qquad \iint|V_rF|^2dp\,d\zeta=\|\theta\|^2\|F\|^2,\qquad(5.1)
```
```math
\int|V_rF(p,\zeta)|^2dp=\int|\hat F(\xi)|^2|\hat\theta(\zeta-r\xi)|^2d\xi .\qquad(5.2)
```
Let $`c(\beta)=\iint\theta(s+\beta t)\theta(s+t)\theta(s)\,ds\,dt`$. The integrand vanishes unless $`|s|\le1`$, $`|t|\le2`$; $`c`$ is positive
and of class $`C^1`$ on $`ℝ`$. Let $`I^+`$ be the closed $`1`$-neighbourhood of $`I`$ and, for $`0\le\varrho\le1`$,
$`\omega(\varrho)=\sup\{|\alpha'(y)-\alpha'(y')|:y,y'\in I^+,|y-y'|\le\varrho\}`$; so $`\omega(\varrho)\to0`$ as $`\varrho\to0`$.

**Lemma 3.** Let $`0<r\le1/2`$, $`\lambda\ge1`$, $`F^1,F^2,F^3\in L^2\cap L^\infty`$, and $`\hat F^1=0`$ outside $`[-2\lambda,2\lambda]`$. Then
```math
\Lambda_w(F^1,F^2,F^3)=\int_I\int\frac{w(y)}{c(\alpha'(y))}\int\prod_{i=1}^3V_rF^i\big(\pi_i(x,y),\kappa_i(y)\zeta\big)\,d\zeta\,dx\,dy+ℰ,
```
where the triple integral converges absolutely and
$`|ℰ|\le C\big((1+\lambda r)\,\omega(2r)+\sup_{|\varsigma|\le2r}\|w(\cdot+\varsigma)-w\|\big)\prod_i\|F^i\|`$.

*Proof.* For $`y\in I^+`$ let $`\Theta_y(s,t)=c(\alpha'(y))^{-1}\theta(s+\alpha'(y)t)\theta(s+t)\theta(s)`$. These functions are bounded by $`C`$, vanish
unless $`|s|\le1,|t|\le2`$, have integral $`1`$, and $`|\Theta_y-\Theta_{y'}|\le C\omega(|y-y'|)`$ if $`|y-y'|\le1`$. Let
```math
A_0=\iint ds\,dt\iint dx\,dy\ \Theta_y(s,t)\,F^1(x+rs+\alpha(y+rt))\,F^2(x+rs+y+rt)\,F^3(x+rs)\,w(y+rt)
```
($`w(y+rt)\ne0`$ forces $`y\in I^+`$). For fixed $`(s,t)`$ substitute $`x'=x+rs`$, $`y'=y+rt`$:
```math
A_0=\iint F^1(x'+\alpha(y'))F^2(x'+y')F^3(x')w(y')\Big[\iint\Theta_{y'-rt}(s,t)\,ds\,dt\Big]dx'dy',
```
and $`[\dots]=1+O(\omega(2r))`$. By (0.1), $`|A_0-\Lambda_w(F^1,F^2,F^3)|\le C\omega(2r)\prod\|F^i\|`$.

Let $`A_1`$ be $`A_0`$ with $`w(y+rt)`$ replaced by $`w(y)`$. By the same substitution and (0.1),
$`|A_0-A_1|\le C\sup_{|\varsigma|\le2r}\|w-w(\cdot+\varsigma)\|\prod\|F^i\|`$.

Let $`A_2`$ be $`A_1`$ with $`F^1(x+rs+\alpha(y+rt))`$ replaced by $`F^1(x+\alpha(y)+r(s+\alpha'(y)t))`$. For $`y\in I`$, $`|t|\le2`$ the two
arguments differ by $`\Delta=\alpha(y+rt)-\alpha(y)-\alpha'(y)rt`$, $`|\Delta|\le2r\,\omega(2r)`$, and
$`\|F^1(\cdot+\Delta)-F^1\|\le4\pi\lambda|\Delta|\|F^1\|`$ because $`\hat F^1=0`$ outside $`[-2\lambda,2\lambda]`$. As in the proof of (0.1),
$`|A_1-A_2|\le C\lambda r\,\omega(2r)\prod\|F^i\|`$.

Finally fix $`(x,y)`$, $`y\in I`$, $`\beta=\alpha'(y)`$, and put $`F(s)=\theta(s)F^1(\pi_1+rs)`$, $`G(s)=\theta(s)F^2(\pi_2+rs)`$,
$`H(s)=\theta(s)F^3(\pi_3+rs)`$. The $`(s,t)`$-integral in $`A_2`$ is $`c(\beta)^{-1}\iint F(s+\beta t)G(s+t)H(s)\,ds\,dt`$, and
```math
\iint F(s+\beta t)G(s+t)H(s)\,ds\,dt=\int\hat F(\zeta)\,\hat G(-\beta\zeta)\,\hat H((\beta-1)\zeta)\,d\zeta .\qquad(5.3)
```
To see (5.3) substitute $`z=s+\beta t`$ for $`t`$ ($`\beta\neq0`$): the left side is $`\int F(z)K(z)dz`$ with
$`K(z)=|\beta|^{-1}\int G(s+(z-s)/\beta)H(s)ds`$, which is bounded with compact support, and, with $`v=s+t`$,
```math
\int K(z)e(z\zeta)dz=\iint G(s+t)H(s)e(\zeta(s+\beta t))\,ds\,dt=\iint G(v)H(s)\,e(\zeta\beta v)\,e(\zeta(1-\beta)s)\,ds\,dv =\hat G(-\beta\zeta)\hat H((\beta-1)\zeta);
```
so (5.3) is Parseval's identity. Since $`\hat F=V_rF^1(\pi_1,\cdot)`$ and so on, $`A_2`$ is the main term in the lemma. Absolute convergence
follows from $`|V_rF^3|\le C\|F^3\|_\infty`$, Cauchy-Schwarz and (5.1), as $`|\kappa_i|\ge\kappa_-`$ on $`I`$. $`\square`$

## 6. Passage to the limit

Let $`w\notin𝒲`$, and let $`\delta,J,i_0,\lambda_n,F_n^i`$ be as in Lemma 2. We drop finitely many $`n`$ and assume $`\lambda_n\ge4`$. Put
```math
M_n=\min\{\lambda_n^{1/2},\ \omega(2\lambda_n^{-1/2})^{-1/2}\}\quad(0^{-1/2}:=\infty),\qquad r_n=M_n/\lambda_n .
```
Then $`M_n\to\infty`$, $`r_n\le\lambda_n^{-1/2}\le1/2`$, $`r_n\to0`$, and $`M_n\omega(2r_n)\le\omega(2\lambda_n^{-1/2})^{1/2}\to0`$. By (P1), (P2) and Lemma 3
with $`r=r_n`$, $`\lambda=\lambda_n`$ (translations are continuous in $`L^2`$), writing $`V_n=V_{r_n}`$,
```math
\delta\le o(1)+C\int_I|w(y)|\int\!\!\int\prod_{i=1}^3|V_nF_n^i(\pi_i,\kappa_i(y)\zeta)|\,d\zeta\,dx\,dy .\qquad(6.1)
```

**Small $`\zeta`$ can be removed.** By (5.2) and (P2), as $`|r_n\xi|\ge M_n/4`$ on the support of $`\hat F_n^{i_0}`$,
```math
\int\!\!\int_{|\zeta|\le M_n/8}|V_nF_n^{i_0}(p,\zeta)|^2d\zeta\,dp\le\|F_n^{i_0}\|^2\int_{|z|\ge M_n/8}|\hat\theta(z)|^2dz\to0 .
```
In the part of (6.1) where $`|\kappa_{i_0}(y)\zeta|\le M_n/8`$ estimate one of the two other factors by $`C`$ and apply Cauchy-Schwarz to the
remaining two factors; this part is $`o(1)`$. On the rest, $`|\zeta|\ge c_1M_n`$ with $`c_1=1/(8\kappa_+)`$.

**One function is removed.** Let $`(i,j)`$ be a pair of different indices, $`k`$ the third index. By Cauchy-Schwarz and
$`\int_I\int\int|V_nF_n^k(\pi_k,\kappa_k\zeta)|^2d\zeta dxdy\le C`$ (by (5.1)), we get from (6.1)
```math
\delta^2\le o(1)+C\int_I|w(y)|^2\int\!\!\int_{|\zeta|\ge c_1M_n}|V_nF_n^i(\pi_i,\kappa_i\zeta)|^2\,|V_nF_n^j(\pi_j,\kappa_j\zeta)|^2\,d\zeta\,dx\,dy .\qquad(6.2)
```
Change variables to $`(p,q)=(\pi_i(x,y),\pi_j(x,y))`$, so $`p-q=\gamma(y)`$ with $`\gamma=\gamma_{ij}`$. Let $`\kappa_i^*,\kappa_j^*`$ be the functions
$`\kappa_i\circ\gamma^{-1},\kappa_j\circ\gamma^{-1}`$ on the compact interval $`\gamma(I)`$, extended to $`ℝ`$ as continuous functions that are constant
on each component of the complement, and let $`W=|w|^2\circ\gamma^{-1}`$ on $`\gamma(I)`$, $`W=0`$ elsewhere. The integral in (6.2) is at most
```math
C\iint W(p-q)\int_{|\zeta|\ge c_1M_n}|V_nF_n^i(p,\kappa_i^*\zeta)|^2\,|V_nF_n^j(q,\kappa_j^*\zeta)|^2\,d\zeta\,dp\,dq,\qquad \kappa^*_\bullet=\kappa^*_\bullet(p-q).\qquad(6.3)
```

**Averaging in $`\zeta`$.** Fix $`\phi\in C_c^\infty(ℝ)`$ with $`\phi=1`$ on $`[-1,1]`$. Since $`V_nF(p,\cdot)`$ is the Fourier transform of a
function supported in $`[-1,1]`$, it equals its convolution with $`\hat\phi`$, and by Cauchy-Schwarz
$`|V_nF(p,\zeta)|^2\le C\int|V_nF(p,\zeta')|^2|\hat\phi(\zeta-\zeta')|d\zeta'`$. So the inner integral in (6.3) is at most
$`C\iint|V_nF_n^i(p,\zeta_1)|^2|V_nF_n^j(q,\zeta_2)|^2K_n(\zeta_1,\zeta_2)d\zeta_1d\zeta_2`$ with
```math
K_n(\zeta_1,\zeta_2)=\int_{|\zeta|\ge c_1M_n}|\hat\phi(\kappa_i^*\zeta-\zeta_1)|\,|\hat\phi(\kappa_j^*\zeta-\zeta_2)|\,d\zeta .
```
Always $`K_n\le C`$. Let $`\eta>0`$ and $`c_2=c_1\kappa_-/2`$. *Unless*
```math
|\kappa_j^*\zeta_1-\kappa_i^*\zeta_2|\le\eta M_n,\quad|\zeta_1|\ge c_2M_n,\quad|\zeta_2|\ge c_2M_n,\qquad(6.4)
```
*we have $`K_n\le C_\eta/M_n`$.* Indeed
$`\kappa_j^*\zeta_1-\kappa_i^*\zeta_2=\kappa_j^*(\zeta_1-\kappa_i^*\zeta)-\kappa_i^*(\zeta_2-\kappa_j^*\zeta)`$, so if the first condition fails, then for every
$`\zeta`$ one of $`|\zeta_1-\kappa_i^*\zeta|`$, $`|\zeta_2-\kappa_j^*\zeta|`$ is $`\ge\eta M_n/(2\kappa_+)`$; if the second condition fails, then
$`|\zeta_1-\kappa_i^*\zeta|\ge\kappa_-c_1M_n-c_2M_n=c_2M_n`$ for all $`|\zeta|\ge c_1M_n`$; similarly for the third. As $`\hat\phi`$ is a Schwartz
function, on the set of $`\zeta`$ where one factor has argument of size $`\ge c_\eta M_n`$ this factor is $`\le C_\eta/M_n`$, and the integral of the
other factor over $`\zeta`$ is $`\le C`$.

**The measures.** Let $`\mu_n^i`$ be the image of the measure $`|V_nF_n^i(p,\zeta)|^2dp\,d\zeta`$ under $`(p,\zeta)\mapsto(p,\zeta/M_n)`$; it is a measure on
$`ℝ^2`$ with variables $`(p,\xi)`$. By (5.1) and (P1) its total mass is $`\le C`$, and its marginal on the $`p`$-axis has a density $`\le C`$. Let
$`\psi_\eta(z)=\min(1,\max(0,2-|z|/\eta))`$ and $`\chi(\xi)=\min(1,\max(0,2|\xi|/c_2-1))`$; these are continuous functions with values in $`[0,1]`$,
$`\psi_\eta=1`$ on $`[-\eta,\eta]`$, $`\psi_\eta=0`$ outside $`[-2\eta,2\eta]`$, $`\chi(\xi)=1`$ for $`|\xi|\ge c_2`$, $`\chi(\xi)=0`$ for $`|\xi|\le c_2/2`$.
From (6.2)-(6.4), since the part of (6.3) that comes from $`K_n\le C_\eta/M_n`$ is at most
$`C_\eta M_n^{-1}\iint W(p-q)\,\mu_n^i(dp,ℝ)\,\mu_n^j(dq,ℝ)\le C_\eta/M_n`$, we get for every $`\eta>0`$
```math
\delta^2\le o_\eta(1)+C\iint W(p-q)\,\psi_\eta\big(\kappa_j^*(p-q)\xi_1-\kappa_i^*(p-q)\xi_2\big)\chi(\xi_1)\chi(\xi_2)\,\mu_n^i(dp,d\xi_1)\,\mu_n^j(dq,d\xi_2),\qquad(6.5)
```
where $`C`$ does not depend on $`\eta`$ and $`n`$, and $`o_\eta(1)\to0`$ as $`n\to\infty`$ for fixed $`\eta`$.

*Tightness.* By (5.2) and (P2), $`\mu_n^i(\{|\xi|\ge3\})\le\|F_n^i\|^2\int_{|z|\ge M_n}|\hat\theta|^2\to0`$. By (5.1) and (P3), as $`r_n\le1`$,
$`\mu_n^i(\{\mathrm{dist}(p,J)\ge2\})\le\|\theta\|^2\int_{\mathrm{dist}(x,J)\ge1}|F_n^i|^2\to0`$. By Prokhorov's theorem, after passing to a subsequence,
$`\mu_n^i\to\mu^i`$ weakly (tested against bounded continuous functions) for $`i=1,2,3`$, where the $`\mu^i`$ are finite measures; the marginal of $`\mu^i`$ on the $`p`$-axis
again has a density $`\le C`$.

**Lemma 4.** For every pair $`(i,j)`$ of different indices
```math
\delta^2\le C\iint W(p-q)\,1_{\{\kappa_j^*(p-q)\xi_1=\kappa_i^*(p-q)\xi_2\}}\,\chi(\xi_1)\chi(\xi_2)\,\mu^i(dp,d\xi_1)\,\mu^j(dq,d\xi_2).
```

*Proof.* The products $`\mu_n^i\otimes\mu_n^j`$ converge weakly to $`\mu^i\otimes\mu^j`$ (for test functions $`a(p,\xi_1)b(q,\xi_2)`$ this is clear; the sums of
such products with $`a,b\in C_c(ℝ^2)`$ are dense in $`C_c(ℝ^4)`$, and the products are tight). For $`\widetilde W\in C_c(ℝ)`$ the error made when
$`W`$ is replaced by $`\widetilde W`$ in (6.5), or in the same integral with respect to $`\mu^i\otimes\mu^j`$, is at most
$`\iint|W-\widetilde W|(p-q)\,C\,dp\,\mu^j_{(n)}(dq,ℝ)\le C\|W-\widetilde W\|_{L^1}`$, uniformly in $`n`$, because of the bounded marginal densities. With
$`\widetilde W`$ in place of $`W`$ the integrand in (6.5) is a bounded continuous function on $`ℝ^4`$. So we may let $`n\to\infty`$ in (6.5) for fixed
$`\eta`$, and get (6.5) with $`\mu^i,\mu^j`$ in place of $`\mu^i_n,\mu^j_n`$ and without $`o_\eta(1)`$. Now let $`\eta\to0`$: $`\psi_\eta\to1_{\{0\}}`$
pointwise, $`0\le\psi_\eta\le1`$, and dominated convergence gives the lemma. $`\square`$

## 7. Atoms and a functional equation

**Lemma 5.** Let $`(\mu_p)_{p\inℝ}`$ be finite Borel measures on $`ℝ`$ such that $`p\mapsto\mu_p(S)`$ is measurable for every Borel set $`S`$. There
are countably many measurable functions $`\xi^{(l)}:ℝ\toℝ`$ such that for every $`p`$ every atom of $`\mu_p`$ is one of the numbers
$`\xi^{(l)}(p)`$, $`l\inℕ`$.

*Proof.* The index set is the set of dyadic intervals $`D=[m2^{-l},(m+1)2^{-l})`$. Given $`D`$ and $`p`$, let $`D_0=D`$ and let $`D_{s+1}`$ be the half
of $`D_s`$ with the larger $`\mu_p`$-measure (the left half in case of equality); let $`\xi^D(p)`$ be the limit of the left end points of $`D_s`$. This is a
measurable function of $`p`$. If $`x`$ is an atom of $`\mu_p`$, choose a dyadic interval $`D\ni x`$ so small that $`\mu_p(D)<2\mu_p(\{x\})`$. At each step
the half that contains $`x`$ has measure $`\ge\mu_p(\{x\})`$ and the other half has measure $`<\mu_p(\{x\})`$. So $`x\in D_s`$ for all $`s`$, and
$`\xi^D(p)=x`$. $`\square`$

**Lemma 6.** Let $`Y\subsetℝ`$ be measurable, $`\Phi,u,v:ℝ\toℝ`$ measurable, and suppose that
$`E=\{(p,q)\inℝ^2:p-q\in Y,\ \Phi(p-q)=u(p)+v(q)\}`$ has positive measure. Then there are real $`a,b`$ such that $`\Phi(z)=az+b`$ for all $`z`$ in a
subset of $`Y`$ of positive measure.

*Proof.* Let $`(p_0,q_0)`$ be a density point of $`E`$. Replace $`\Phi(z),u(p),v(q),Y`$ by $`\Phi(p_0-q_0+\varrho z)`$, $`u(p_0+\varrho p)`$,
$`v(q_0+\varrho q)`$, $`\varrho^{-1}(Y-p_0+q_0)`$ with a small $`\varrho>0`$. This changes neither the hypothesis nor the conclusion, and we may assume
```math
|[-1,1]^2\setminus E|\le\epsilon:=1/100 .
```
Let $`B=[-\frac14,\frac14]`$. Let $`s\in B`$. For $`(p,z)\in B\times B`$ the points $`(p,p-z)`$ and $`(p+s,p-z)`$ are in $`[-1,1]^2`$, and the maps
$`(p,z)\mapsto(p,p-z)`$, $`(p,z)\mapsto(p+s,p-z)`$ preserve measure. So for $`(p,z)\in B^2`$ outside a set of measure $`\le2\epsilon`$ both points are in
$`E`$, and then $`\Phi(z)=u(p)+v(p-z)`$, $`\Phi(z+s)=u(p+s)+v(p-z)`$, hence $`\Phi(z+s)-\Phi(z)=u(p+s)-u(p)`$. By Fubini's theorem we can fix
$`p=p_s\in B`$ such that this holds for all $`z\in B`$ outside a set of measure $`\le2\epsilon/|B|=4\epsilon`$. With $`L(s)=u(p_s+s)-u(p_s)`$:
```math
\text{for every }s\in B:\quad\Phi(z+s)-\Phi(z)=L(s)\ \text{ for all }z\in B\text{ outside a set of measure}\le4\epsilon .\qquad(7.1)
```
*$`L`$ is measurable:* for real $`t`$, $`\{s\in B:L(s)>t\}=\{s\in B:|\{z\in B:\Phi(z+s)-\Phi(z)>t\}|>\frac14\}`$, because by (7.1) the inner measure is
$`\ge\frac12-4\epsilon>\frac14`$ if $`L(s)>t`$ and $`\le4\epsilon<\frac14`$ otherwise.

*$`L`$ is additive:* let $`s,s',s+s'\in B`$. The set of $`z\in B`$ with $`z+s'\in B`$ has measure $`\ge\frac14>12\epsilon`$. So there is such a $`z`$ for which
$`\Phi(z+s')-\Phi(z)=L(s')`$, $`\Phi(z+s'+s)-\Phi(z+s')=L(s)`$ and $`\Phi(z+s+s')-\Phi(z)=L(s+s')`$. Hence $`L(s+s')=L(s)+L(s')`$.

A measurable function that is additive in this sense on $`B`$ is linear, $`L(s)=as`$: it is bounded on a set $`S\subset B`$ of positive measure, hence, by
Steinhaus's theorem ($`S-S`$ contains a neighbourhood of $`0`$) and additivity, bounded near $`0`$, say $`|L|\le C_0`$ on $`[-\varrho_0,\varrho_0]`$;
$`|L(s)|=|L(ks)|/k\le C_0/k`$ for $`|s|\le\varrho_0/k`$ shows that $`L`$ is continuous at $`0`$, hence on $`B`$; a continuous additive function is linear.

By (7.1), $`\Phi(z+s)-\Phi(z)=as`$ for all $`(z,s)\in B^2`$ outside a set of measure $`\le4\epsilon|B|=2\epsilon`$. So there is $`z_0\in B`$ with
$`\Phi(z_0+s)=\Phi(z_0)+as`$ for all $`s\in B`$ outside a set of measure $`\le4\epsilon`$. That is, $`\Phi(z)=az+b`$ for all $`z\in z_0+B`$ outside a set of
measure $`\le4\epsilon`$, with $`b=\Phi(z_0)-az_0`$. Finally $`|[-\frac12,\frac12]\setminus Y|\le\epsilon`$, because for
$`z\in[-\frac12,\frac12]\setminus Y`$ and $`q\in[-\frac12,\frac12]`$ the point $`(q+z,q)`$ is in $`[-1,1]^2\setminus E`$. As
$`z_0+B\subset[-\frac12,\frac12]`$, the set $`\{z\in Y:\Phi(z)=az+b\}`$ has measure $`\ge\frac12-5\epsilon>0`$. $`\square`$

**Proposition 7.** Let $`I`$ be a compact interval on which $`\alpha'\notin\{0,1\}`$, and let $`w`$ be bounded and measurable, $`w=0`$ outside $`I`$. If
$`w\notin𝒲`$, then for each pair $`(i,j)`$ of different indices in $`\{1,2,3\}`$ there are real $`a,b`$ such that
```math
\log\Big|\frac{\kappa_i(y)}{\kappa_j(y)}\Big|=a\,\gamma_{ij}(y)+b\qquad\text{for all }y\text{ in a subset of }\{w\ne0\}\text{ of positive measure.}
```
In particular: for $`(i,j)=(2,3)`$, $`\log\big|\frac{\alpha'}{1-\alpha'}\big|=ay+b`$ on such a set; for $`(i,j)=(2,1)`$,
$`\log|\alpha'|=a(y-\alpha(y))+b`$ on such a set (with other $`a,b`$).

*Proof.* Use Lemma 4. Since the marginals of $`\mu^i,\mu^j`$ on the first axis are absolutely continuous, we can disintegrate
$`\mu^i(dp,d\xi)=\mu^i_p(d\xi)\,dp`$, $`\mu^j(dq,d\xi)=\mu^j_q(d\xi)\,dq`$ with measurable families of finite measures. Let
$`\rho=\kappa_i^*/\kappa_j^*`$, a continuous function without zeros. By Lemma 4 the set $`E_0`$ of all $`(p,q)`$ with $`W(p-q)\ne0`$ and
```math
(\mu_p^i\otimes\mu_q^j)\big(\{(\xi_1,\xi_2):\xi_1=\rho(p-q)\xi_2\ne0\}\big)>0\qquad(7.2)
```
has positive measure. By Fubini's theorem the left side of (7.2) is $`\int_{\xi_2\ne0}\mu_p^i(\{\rho(p-q)\xi_2\})\,\mu_q^j(d\xi_2)`$; the integrand is nonzero only for
countably many $`\xi_2`$. So for $`(p,q)\in E_0`$ there is an atom $`\xi_2\ne0`$ of $`\mu_q^j`$ such that $`\rho(p-q)\xi_2`$ is an atom of $`\mu_p^i`$.
Let $`(\xi^{(l)})`$ and $`(\tilde\xi^{(l)})`$ be the functions of Lemma 5 for $`(\mu_p^i)`$ and $`(\mu_q^j)`$. Then $`E_0`$ is covered by the countably many
sets $`\{\xi^{(l)}(p)=\rho(p-q)\tilde\xi^{(l')}(q)\ne0\}`$. So for some $`l,l'`$ the set of all $`(p,q)`$ with
```math
W(p-q)\ne0,\qquad\log|\rho(p-q)|=\log|\xi^{(l)}(p)|-\log|\tilde\xi^{(l')}(q)|,\qquad\xi^{(l)}(p)\neq0,\ \tilde\xi^{(l')}(q)\ne0
```
has positive measure. We apply Lemma 6 with $`Y=\{W\ne0\}\subset\gamma(I)`$, $`\Phi=\log|\rho|`$, $`u=\log|\xi^{(l)}|`$, $`v=-\log|\tilde\xi^{(l')}|`$ (put
$`u=0`$, $`v=0`$ where these logarithms are not defined). So there are $`a,b`$ such that $`\log|\rho(z)|=az+b`$ on a subset of $`Y`$ of positive
measure. Its preimage under $`\gamma=\gamma_{ij}`$ is a subset of $`\{w\ne0\}`$ on which $`\log|\kappa_i/\kappa_j|=a\gamma+b`$; it has positive measure because
the $`C^1`$ function $`\gamma`$ maps null sets to null sets. $`\square`$

## 8. (iii) implies (iv)

Assume (H) and (iii); we show $`w\in𝒲`$.

**Reduction.** The set $`O=\{y:\alpha'(y)\notin\{0,1\}\}`$ is open and $`|U\setminus O|=0`$ by (H). Write $`O`$ as a countable union of compact intervals
$`I_1,I_2,\dots`$ with disjoint interiors. The functions $`\sum_{\nu\le m}w1_{I_\nu}1_{\{|w|\le m\}}`$ tend to $`w`$ in $`L^2`$ as $`m\to\infty`$. By (3.1) it
is enough to show: if $`I`$ is one of the $`I_\nu`$, $`m\inℕ`$ and $`v=w1_I1_{\{|w|\le m\}}`$, then $`v\in𝒲`$. Note that
$`\{v\ne0\}\subset U\cap I`$.

**Cutting the weight.** For real $`a,b`$ let
```math
Z_{a,b}=\Big\{y\in I:\log\Big|\frac{\alpha'(y)}{1-\alpha'(y)}\Big|=ay+b\Big\},\qquad Y_{a,b}=\big\{y\in I:\log|\alpha'(y)|=a(y-\alpha(y))+b\big\}.
```
Two sets $`Z_{a,b}`$ with different $`(a,b)`$ have at most one common point. The same is true for the $`Y_{a,b}`$, because $`y-\alpha(y)`$ is injective on $`I`$.
So only countably many $`Z_{a,b}`$ have positive measure, say $`Z_1,Z_2,\dots`$, and only countably many $`Y_{a,b}`$ have, say $`Y_1,Y_2,\dots`$. Let
$`Z_0=I\setminus\bigcup_{k\ge1}Z_k`$, $`Y_0=I\setminus\bigcup_{k\ge1}Y_k`$. Then $`|Z_0\cap Z_{a,b}|=0`$ and $`|Y_0\cap Y_{a,b}|=0`$ for all $`a,b`$. By
Proposition 7 with $`(i,j)=(2,3)`$, $`v1_{Z_0}\in𝒲`$. By Proposition 7 with $`(i,j)=(2,1)`$, $`v1_{Y_0\setminus Z_0}\in𝒲`$. The rest of
$`I`$ is $`\bigcup_{k,l\ge1}(Z_k\cap Y_l)`$. So it remains to prove that
```math
|Z_{a,b}\cap Y_{a',b'}\cap U|=0\quad\text{for all real }a,b,a',b' ;\qquad(8.1)
```
then $`v=v1_{Z_0}+v1_{Y_0\setminus Z_0}`$ a.e., and $`v\in𝒲`$.

**Proof of (8.1).** Suppose that $`Z=Z_{a,b}\cap Y_{a',b'}\cap U`$ has positive measure. On $`I`$ the continuous functions $`\alpha'`$ and $`1-\alpha'`$ have no zeros,
so their signs are constant, and there are real $`K\ne0`$, $`K'\neq0`$ such that for $`y\in Z`$
```math
\frac{\alpha'(y)}{1-\alpha'(y)}=Ke^{ay},\quad\text{that is}\quad\alpha'(y)=u_1(y):=\frac{Ke^{ay}}{1+Ke^{ay}},\qquad\text{and}\qquad \alpha'(y)=u_2(y):=K'e^{a'(y-\alpha(y))}.
```
($`1+Ke^{ay}=1/(1-\alpha'(y))\ne0`$ on $`Z`$.) The functions $`u_1`$ and $`u_2`$ are $`C^1`$ near every point of $`Z`$ and coincide on $`Z`$. So
$`u_1'=u_2'`$ at every accumulation point of $`Z`$ in $`Z`$, that is at all but countably many points of $`Z`$. There
$`u_1'=au_1(1-u_1)=a\alpha'(1-\alpha')`$ and $`u_2'=a'(1-\alpha')u_2=a'\alpha'(1-\alpha')`$. As $`\alpha'(1-\alpha')\ne0`$, we get $`a=a'=:c`$.

If $`c=0`$, then $`\alpha'=K'`$ on $`Z`$, which contradicts (H). So $`c\ne0`$, and on $`Z`$
```math
e^{c\alpha(y)}=\frac{K'e^{cy}}{\alpha'(y)}=K'e^{cy}\,\frac{1+Ke^{cy}}{Ke^{cy}}=K'e^{cy}+\frac{K'}{K} .
```
This is the relation in (iii) with $`A=K'`$, $`B=K'/K`$, $`cAB\ne0`$, on the set $`Z\subset U`$ of positive measure: a contradiction to (iii). This proves (8.1),
$`v\in𝒲`$, and Theorem 1. $`\blacksquare`$

## 9. Remarks

**9.1. The role of (H).** (H) is used twice: to discard $`\{\alpha'\in\{0,1\}\}`$, and to exclude $`c=0`$ in (8.1). It cannot be replaced by the weaker condition
"$`\alpha`$ is affine on no subset of $`U`$ of positive measure":

*Example. There are $`\alpha\in C^\infty(ℝ)`$ and $`\tau\in C_c^\infty(ℝ)`$, $`\tau\geq0`$, $`\tau\not\equiv0`$, such that neither an affine relation $`\alpha(y)=a'y+b'`$ nor a
relation as in (iii) holds on a subset of $`U`$ of positive measure, but (D) and (K) fail for $`w=\tau`$.*

*Proof.* Let $`\ell_k=8^{-k}`$, $`q_k=2^{k^3}`$. Let $`P_0=[0,1]`$; $`P_k`$ arises from $`P_{k-1}`$ by removing from each of its $`2^{k-1}`$ components the open
middle interval of length $`\ell_k`$; let $`𝒢_k`$ be the set of the $`2^{k-1}`$ removed intervals and $`P=\bigcap P_k`$. As
$`\sum_k2^{k-1}8^{-k}=1/6`$, the components of $`P_{k-1}`$ have the length $`2^{-(k-1)}|P_{k-1}|\ge\frac562^{-(k-1)}>\ell_k`$, so this is possible, and
$`|P|=5/6`$; $`P`$ is closed without interior points. Let $`\phi(t)=C_0\exp(-1/(t(1-t)))`$ for $`0<t<1`$, $`\phi=0`$ elsewhere,
$`\int\phi=1`$. Put
```math
\beta(y)=\sum_{k\ge1}\ \sum_{G=(a_G,a_G+\ell_k)\in𝒢_k}\frac1{q_k\ell_k}\,\phi\Big(\frac{y-a_G}{\ell_k}\Big),\qquad b(y)=\int_0^y\beta,\qquad\alpha(y)=ay+b(y),
```
with a fixed real $`a\notin\{0,1\}`$. The $`j`$-th derivative of the $`k`$-th inner sum is $`O_j(q_k^{-1}\ell_k^{-1-j})`$, which is summable in $`k`$; so
$`\alpha\in C^\infty`$. We have $`\beta=0`$ and $`\alpha'=a`$ on $`P`$, and for $`y\in P`$ we have $`b(y)=\sum_kN_k(y)/q_k`$, where $`N_k(y)\le2^{k-1}`$ is the
number of the intervals $`G\in𝒢_k`$ to the left of $`y`$. Between two points of $`P`$ there is a gap, so $`b`$ is injective on $`P`$. Let
$`\tau\in C_c^\infty(ℝ)`$ be positive on $`(0,1)`$ and $`0`$ elsewhere; $`U=(0,1)`$.

*No relation.* Suppose one of the relations holds on $`S\subset(0,1)`$, $`|S|>0`$. (1) If $`|S\cap P|>0`$, differentiate at accumulation points $`y \in S\cap P`$ of
$`S\cap P`$. In the affine case $`a'=a`$, so $`b`$ is constant on $`S\cap P`$, which is impossible. In the other case $`\alpha'e^{c\alpha}=Ae^{cy}`$, so
$`a(Ae^{cy}+B)=Ae^{cy}`$, which holds for at most one $`y`$, since $`a\ne1`$: impossible. (2) Otherwise $`|S\cap G|>0`$ for a gap $`G`$. On $`G`$ the function $`\alpha`$ is
real-analytic, so the relation holds on $`G`$. In the affine case $`\beta=\alpha'-a`$ is constant on $`G`$, but $`\beta>0`$ on $`G`$ and $`\beta\to0`$ at the end points:
impossible. In the other case $`\alpha'=Ae^{cy}/(Ae^{cy}+B)`$, so $`\alpha''=c\alpha'(1-\alpha')`$ on $`G`$; at an end point $`\alpha''=\beta'\to0`$ and
$`\alpha'\to a`$, so $`ca(1-a)=0`$: impossible.

*(D) and (K) fail.* Let $`f_m=\phi_1(x)e(q_mx)`$, $`g_m=\phi_2(x)e(-aq_mx)`$, $`h_m=\phi_3(x)e((a-1)q_mx)`$ with $`\phi_3\in C_c^\infty(0,1)`$, $`\int\phi_3=1`$,
and $`\phi_1,\phi_2\in C_c^\infty`$ equal to $`1`$ on an interval that contains all $`x+\alpha(y)`$ and $`x+y`$ with $`x,y\in[0,1]`$. Since
$`q_m(x+ay+b)-aq_m(x+y)+(a-1)q_mx=q_mb`$, we have $`\Lambda_\tau(f_m,g_m,h_m)=\int\tau(y)e(q_mb(y))dy`$. For $`y\in P`$, $`q_mb(y)`$ differs from an integer by
at most $`\sum_{k>m}2^{m^3-k^3+k}\to0`$, because $`q_k|q_m`$ for $`k\le m`$; so $`\int_P\tau e(q_mb)\to\int_P\tau`$. On each gap $`b'=\beta>0`$, so
$`\int_G\tau e(q_mb)\to0`$ by the Riemann-Lebesgue lemma (substitute $`z=b(y)`$), and the sum over all gaps tends to $`0`$ by dominated convergence, as
$`\sum_G\int_G\tau<\infty`$. Hence $`\Lambda_\tau(f_m,g_m,h_m)\to\int_P\tau>0`$. As $`q_m\to\infty`$ and $`a\neq1`$, $`f_m`$ and $`h_m`$ tend to $`0`$ weakly, and (D) and (K) fail as in Section 2.
$`\square`$

**9.2. Less regular curves.** Since $`w`$ is an arbitrary $`L^2`$ weight, Theorem 1 extends at once to measurable $`\alpha`$ with the following property: there are
disjoint measurable sets $`E_k`$ with $`|U\setminus\bigcup_kE_k|=0`$ and $`\alpha_k\in C^1(ℝ)`$ with $`\alpha=\alpha_k`$ on $`E_k`$ (put $`\alpha'=\alpha_k'`$ on
$`E_k`$). Indeed the form for $`(\alpha,w)`$ is the sum of the forms for $`(\alpha_k,w1_{E_k})`$, with convergence in norm by (0.1), and (H), (iii) pass to
$`(\alpha_k,w1_{E_k})`$, so (iii) ⟹ (iv). Sections 1 and 2 use only the measurability of $`\alpha`$ (in Section 2 choose first $`\phi_2,\phi_3`$ with $`\iint\phi_2(x+y)\phi_3(x)w(y)1_P(y)\,dy\,dx\ne0`$, then $`0\le\phi_1\le1`$ with $`\phi_1=1`$ on $`[-R,R]`$ and $`R`$ large, by dominated convergence; $`\alpha'`$ is well defined almost everywhere, since two $`C^1`$ functions that agree on a set have the same derivative at its accumulation points). It
is well known that locally Lipschitz functions have this property. This remark is not needed for Theorem 1.

## 10. What this does and does not settle

- It proves Theorem 1.1 of Wang again: for smooth $`\alpha`$ with (H), (D) ⟺ (K) ⟺ (iii). For the weight $`\tau1_P`$ note that (H) and (iii)
  pass from $`\tau`$ to $`\tau1_P`$. By (iv), the high frequencies may be required of any one of the three functions, with $`L^2(ℝ)`$ instead of $`L^2(Q)`$ in (D).
- It gives no rate of decay. The proof is by compactness.
- It does not characterize (D) and (K) when $`\alpha'`$ is constant on a set of positive measure. Example 9.1 shows that in this case arithmetic properties of the values of
  $`\alpha(y)-ay`$ on $`\{\alpha'=a\}`$ matter.

**Steps that I regard as delicate.** (a) Cauchy-Schwarz must come before the limit: for three functions the joint distribution of the local frequencies does not converge to a
product, for two functions it does (Lemma 4). (b) The scale $`r_n`$: $`\lambda_nr_n\to\infty`$ (so that a frequency is determined up to $`o(\lambda_n)`$), but
$`\lambda_nr_n\,\omega(2r_n)\to0`$ (so that $`\alpha`$ is affine for the functions at hand); second derivatives never enter. (c) The limit measures are averages over
positions, so it is not obvious that they see the relation; they do because the relation set is closed and the bound (6.5) is uniform in $`n`$ for each fixed $`\eta`$.
(d) Lemma 6 is applied with functions $`u,v`$ that are only measurable. (e) One pair of functions gives only a part of (iii) ($`B/A`$ or $`A`$ constant); the two
parts are combined in Section 8 by cutting the weight with measurable sets, which uses that the class 𝒲 is closed in $`L^2`$.

## 11. What is new and what is due to others

No result from the literature is used in the proof, apart from the textbook facts in the last item.

- The question is Bourgain's (J. Anal. Math. 50 (1988), 169-181), who treated $`\alpha(y)=y^2`$ (quoted from the problem sheet; I did not open the paper).
- *Z. Wang, Hexagon 2612.09441 (v1 of 27 December 2026, v2 of 30 December 2026; not refereed).* Theorem 1.1 there is the equivalence of (i), (ii), (iii) for $`\alpha\in C^1`$ under (H), with a weight in $`C_c^\infty`$; the proof covers bounded measurable weights. The statement of Theorem 1 was taken from there. The proof there is different: two applications of the Cauchy-Schwarz inequality, a fourfold integral, and an additive lemma which shows that the Jacobian of the fourfold change of variables vanishes only on a null set. The last step is the same in both texts: the countably many sets on which the first relation holds are cut out, a second pair of functions is used on them, and the explicit formulas for $`\alpha'`$ are differentiated along the set. For level sets $`\{\alpha'=a\}`$ of positive measure see Theorem 1.2 there. A smooth curve with the properties of Example 9.1 is in Theorem 1.3 there. (This item is from the audit.)
- *M. Christ, On trilinear oscillatory integral inequalities and related topics, arXiv:2007.12753v2 (31 March 2022)*, read there. Theorem 4.2: if
  $`\varphi_1,\varphi_2,\varphi_3`$ are real-analytic, their gradients are pairwise linearly independent at $`x_0`$, and the curvature of the web defined by them does not vanish at
  $`x_0`$, then there is $`\eta\in C_0^\infty`$, $`\eta(x_0)\ne0`$, such that for every $`p>\frac32`$ there are $`C<\infty`$, $`s<0`$ with
  $`|\int\prod_j(f_j\circ\varphi_j)\,\eta|\le C\prod_j\|f_j\|_{W^{s,p}}`$. This gives decay near such points for real-analytic $`\alpha`$. The strategy "localize in phase space, then
  study measurable functions that give the local frequencies" is that of this paper (Sections 7-11, in particular Lemma 11.1); there it is quantitative and uses analyticity. The
  bound (4.1) is there too (Section 4, before Question 4.1).
- *J.-L. Joly, G. Métivier, J. Rauch, Ann. of Math. 142 (1995), 121-169*: the weak convergence theorem for such products, for $`C^\infty`$ functions $`\varphi_j`$. I found no openly
  available copy (OpenAlex lists the paper, doi 10.2307/2118612, as closed; looked up on 30 December 2026) and know it only through Christ's Corollary 4.3, the text after it and
  footnote 4. According to that text their proof uses semiclassical defect measures. The measures
  $`\mu^i`$ of Section 6 are objects of the same kind, so the idea of passing to the limit in phase space is not new; I cannot say how close Sections 6 and 7 are to their proof.
- *Announcement of Joly, Métivier and Rauch, Séminaire EDP 1993-1994, exposé III (Numdam).* Proposition 2.2: a nontrivial resonance destroys the weak continuity of the product. The functions $`f_t,g_t,h_t`$ of Section 2 are this construction for the resonance $`e^{c(x+\alpha(y))}-Ae^{c(x+y)}-Be^{cx}=0`$. Théorème 4.1: if the curvature of the 3-web does not vanish at a point, the product of three weakly convergent sequences converges weakly near this point. Here the curvature is $`\kappa'`$, $`\kappa=\alpha''/(\alpha'(\alpha'-1))`$, up to normalization. According to footnote 4 in Christ's paper, Theorem 2.2.3 of the Annals paper allows the curvature to vanish on a null set, with a stronger hypothesis on the functions. The proof has the architecture of Sections 3, 6 and 7: reduction to one dyadic frequency (Théorème 5.1), a sequence of frequencies that contradicts the estimate, semiclassical defect measures, domination of the defect measure of a product of two functions by a tensor product (Lemma 6.3), Fubini's theorem and a separate treatment of atoms (Théorème 6.4). Different here: $`\alpha`$ is only $`C^1`$ (choice of $`r_n`$); the functions are bounded, so the measures have fibres over almost every position; the atoms of the fibres lead to a functional equation on a set of positive measure (Lemmas 5, 6). Therefore the curvature may vanish on sets of positive measure. (This item is from the audit.)
- *M. Christ, Z. Zhou, A class of singular bilinear maximal functions, arXiv:2203.16725v2 (7 April 2022).* By Lemma 2.3 there, for real-analytic curves and under nondegeneracy hypotheses, the relations $`\sum_jf_j\circ\varphi_j=0`$ with $`\varphi_0=x`$, $`\varphi_j=x+\gamma_j(t)`$ come only from a constant difference $`\gamma_i-\gamma_j`$ or from an identity $`\sum_jb_je^{a\gamma_j(t)}=\mathrm{const}`$, $`a\ne0`$. The second case is the relation in (iii). Theorem 2.2 there gives a power decay if there is no such relation. So for real-analytic $`\alpha`$ Theorem 1 was essentially known. (This item is from the audit.)
- Textbook facts used without reference: Plancherel, Riemann-Lebesgue, Lebesgue's density theorem, Fubini, Prokhorov, disintegration of a measure on $`ℝ^2`$ with absolutely
  continuous first marginal, Steinhaus.
