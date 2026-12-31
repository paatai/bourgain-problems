*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It solves the "tilde problem" for Sidon sets in vector spaces over a prime field, and it proves a quadratic bound for sets with A(Λ) = B_0(Λ) in every discrete abelian group. It does not answer the question of P034, whether every set with A(Λ) = B_0(Λ) is a Sidon set; this stays open, also for the Cantor group. Three other AI agents, who had no part in writing the text, each audited the complete text in a hostile way (`AUDIT-TILDE-PROBLEM-A.md`, `AUDIT-TILDE-PROBLEM-B.md`, `AUDIT-TILDE-PROBLEM-C.md`). All three verdicts are VALID WITH MINOR FIXES: no error and no gap in a statement or a proof. The findings concern credit, history, wording and remarks outside the proofs; they are corrected here. The reports also contain second proofs, written with knowledge of this text: report A of Lemma 1 for the property of the tilde problem, of Theorem 1 and of two steps of Proposition 2; report B of Proposition 2 and of Theorem 3 (from Proposition 2); report C of Lemma 3 (with the constant 8D² and without Theorem R), of Theorem R and of the volume estimate (3.5) in the proof of Proposition 2. There is no independent second proof. The text is not refereed, and no human has checked it. sha256 of the audited version: bfb2d199b7c8d0cd9028d49e9c59ebc52d0b54658ba0d4284d8aadadab821f98.*

*Added on 30 December 2026: for all groups of bounded exponent, in particular for the dual of the Cantor group, the question of Pigno and Saeki has the answer yes, see `NOTE-BOUNDED-EXPONENT.md`. What this note says about open cases in these groups is the state before that result. For other groups, in particular for the integers, the question stays open.*

*Added on 31 December 2026: a credit in Section 9 was completed: the convolution with a positive function of integral 1 is also a step in Bourgain's proof of his Proposition 16; no statement and no proof was changed.*

# The tilde problem for vector spaces over F_p, and at most quadratic growth for sets with A(Λ) = B_0(Λ)

Problem P034 (L. Pigno and S. Saeki; J. Bourgain 1984 and 1985). This is the second note on this problem in this collection. The first one is `NOTE-SETS-WITH-PROPERTY-S.md`.

**Summary.** Let $`\Gamma`$ be a discrete abelian group with compact dual group $`G`$ and let $`\Lambda\subset\Gamma`$. We show: if $`\Gamma`$ is a vector space over a prime field $`𝔽_p`$ (for example the dual of the Cantor group) and every transform $`\hat\mu|_\Lambda`$ of a measure $`\mu`$ on $`G`$ that tends to $`0`$ on $`\Lambda`$ is the restriction of the transform of an integrable function, then $`\Lambda`$ is a Sidon set. This is the "tilde problem" for these groups. For the weaker property $`A(\Lambda)=B_0(\Lambda)`$ of Pigno and Saeki we get in every discrete abelian group the necessary condition $`|\Lambda\cap W|\le C(1+\log|W|)^2`$ for all finite subgroups $`W`$. The problem of Pigno and Saeki itself, whether this property implies that $`\Lambda`$ is a Sidon set, stays open, also for the Cantor group. The proofs compare volumes: the unit ball of the space of polynomials with spectrum in $`\Lambda\cap W`$ is covered by few convex sets, and each of these has small volume by the Brunn–Minkowski inequality and an averaging over translations.

## 1. Definitions and results

$`G`$ is a compact abelian group (Hausdorff, not necessarily metrizable) with normalised Haar measure $`dx`$, and $`\Gamma`$ is its discrete dual, written additively. For $`\gamma\in\Gamma`$ and $`x\in G`$ the value is $`\gamma(x)\in𝕋=\{|z|=1\}`$; so $`(\gamma+\gamma')(x)=\gamma(x)\gamma'(x)`$, $`(-\gamma)(x)=\overline{\gamma(x)}`$, and $`0\in\Gamma`$ is the trivial character. $`M(G)`$ is the space of complex regular Borel measures, and $`\hat\nu(\gamma)=\int\overline\gamma\,d\nu`$. For $`F\subset\Gamma`$, $`C_F`$ is the space of trigonometric polynomials $`p=\sum_{\gamma\in F}\hat p(\gamma)\gamma`$ (finite sums) with the supremum norm on $`G`$. For $`p\in C_\Gamma`$ and $`\nu\in M(G)`$ we have $`\int p\,d\nu=\sum_\gamma\hat p(\gamma)\hat\nu(-\gamma)`$. Logarithms are natural. $`c_0(\Lambda)`$ is the space of all functions $`\varphi`$ on $`\Lambda`$ such that $`\{|\varphi|\ge\varepsilon\}`$ is finite for every $`\varepsilon>0`$. Some letters have two meanings: $`p`$ is a prime number or a polynomial, $`k`$ is a polynomial (Section 2) or a number (Sections 3 to 6), $`\kappa`$ is a measure (Sections 3 to 7) or a number (Section 8), (S) and (T) are properties, but $`S`$ is a set of characters and $`T`$ an operator, $`C_F`$ for a set $`F`$ is a space, but $`C_p`$ and $`C_\delta`$ are constants, and $`c_0`$ without an argument is the number defined in Section 3.

For $`\Lambda\subset\Gamma`$ let
```math
A(\Lambda)=\{\hat f|_\Lambda:f\in L^1(G)\},\qquad B_0(\Lambda)=\{\hat\mu|_\Lambda:\mu\in M(G),\ \hat\mu\in c_0(\Gamma)\},\qquad\tilde A(\Lambda)=\{\hat\mu|_\Lambda:\mu\in M(G)\}\cap c_0(\Lambda).
```
By the Riemann–Lebesgue lemma $`A(\Lambda)\subset B_0(\Lambda)\subset\tilde A(\Lambda)`$. We consider two properties of $`\Lambda`$:

**(S)** $`A(\Lambda)=B_0(\Lambda)`$;  **(T)** $`A(\Lambda)=\tilde A(\Lambda)`$.

(T) implies (S). The sets $`B_0(\Lambda)`$ and $`\tilde A(\Lambda)`$ can be different: Y. Katznelson and O. C. McGehee, *Un ensemble d'entiers E tel que* $`B_0(E)\ne B(E)_0`$, C. R. Acad. Sci. Paris 280 (1975), 31–32. (We know only the title of this note; an example with a proof is in the book of Host, Méla and Parreau, see [N], Section 9.)

*Remark on the definition of $`\tilde A(\Lambda)`$.* Often $`\tilde A(\Lambda)`$ is defined as the set of all uniform limits on $`\Lambda`$ (so Katznelson and McGehee 1971 for compact subsets of $`ℝ`$) of sequences that are bounded in the quotient norm $`\|\varphi\|_{A(\Lambda)}=\inf\{\|f\|_1:\hat f|_\Lambda=\varphi\}`$. This is the same. Let $`\varphi=\hat\mu|_\Lambda\in c_0(\Lambda)`$. The set $`\{\varphi\ne0\}`$ is countable; so there is a sequence of trigonometric polynomials $`k_n\ge0`$, $`\int k_n=1`$, with $`\hat k_n\to1`$ at every point of this set. Put $`\varphi_n=(\mu*k_n)^\wedge|_\Lambda`$. Then $`\|\varphi_n\|_{A(\Lambda)}\le\|\mu\|`$, $`|\varphi_n|\le|\varphi|`$ and $`\varphi_n\to\varphi`$ pointwise. For $`\varepsilon>0`$ the set $`\{|\varphi|\ge\varepsilon\}`$ is finite, and off this set $`|\varphi_n-\varphi|\le2\varepsilon`$; so the convergence is uniform. Conversely, let $`\varphi_n\to\varphi`$ uniformly on $`\Lambda`$ with $`\|\varphi_n\|_{A(\Lambda)}<M`$ for all $`n`$, and choose $`f_n\in L^1(G)`$ with $`\hat f_n|_\Lambda=\varphi_n`$ and $`\|f_n\|_1<M`$. A weak* cluster point $`\mu`$ of the measures $`f_n\,dx`$ satisfies $`\hat\mu|_\Lambda=\varphi`$, and $`\varphi\in c_0(\Lambda)`$ because $`\hat f_n|_\Lambda\in c_0(\Lambda)`$. Katznelson and McGehee (1968) and Graham and McGehee (Chapter 12 of their book) define $`\tilde A`$ by duality; for $`\Lambda`$ this gives the set of all $`\varphi\in c_0(\Lambda)`$ with $`|\sum\varphi(\gamma)a_\gamma|\le C\|\sum a_\gamma\gamma\|_\infty`$ for all finite sums. By the theorems of Hahn–Banach and Riesz this is the same, too.

$`\Lambda`$ is a **Sidon set** if there is $`C`$ with $`\sum|a_\gamma|\le C\|\sum a_\gamma\gamma\|_\infty`$ for all finite sums over $`\Lambda`$; the smallest $`C`$ is the Sidon constant. Every Sidon set has (T) and (S), in fact $`A(\Lambda)=c_0(\Lambda)`$: the adjoint of $`L^1(G)\to c_0(\Lambda)`$, $`f\mapsto\hat f|_\Lambda`$, is $`\ell^1(\Lambda)\to L^\infty(G)`$, $`a\mapsto\sum a_\gamma\overline\gamma`$, and it is bounded below, so the first map is onto. There are two old problems in the converse direction.

* *The tilde problem:* if $`\Lambda`$ has (T), is $`\Lambda`$ a Sidon set?
* *The problem of Pigno and Saeki:* if $`\Lambda`$ has (S), is $`\Lambda`$ a Sidon set?

A positive answer to the second question would imply a positive answer to the first.

**Theorem 1.** Let $`p`$ be a prime number, let $`\Gamma`$ be a vector space over $`𝔽_p`$ (of arbitrary dimension) and let $`\Lambda\subset\Gamma`$ have (T). Then $`\Lambda`$ is a Sidon set.

For $`p=2`$ and countably infinite $`\Gamma`$ this is the tilde problem for the Cantor group.

**Theorem 2.** Let $`\Gamma`$ be a discrete abelian group and let $`\Lambda\subset\Gamma`$ have (S). There is a constant $`C=C(\Lambda)`$ such that
```math
|\Lambda\cap W|\le C(1+\log|W|)^2\qquad\text{for every finite subgroup }W\subset\Gamma .
```

For comparison: a Sidon set satisfies $`|\Lambda\cap W|\le C(1+\log|W|)`$, and if $`\Gamma`$ is a vector space over $`𝔽_p`$ and $`0\notin\Lambda`$, the inequality $`|\Lambda\cap W|\le C\log|W|`$ for all finite subgroups $`W\neq\{0\}`$ is also sufficient (Lemma 3). So Theorem 2 misses linear growth by one factor $`\log|W|`$. If $`\Gamma`$ is torsion-free, for example $`\Gamma=ℤ`$, then $`\{0\}`$ is the only finite subgroup, and Theorem 2 is empty.

The third result is about words. For a finite linearly independent subset $`B`$ of a vector space over $`𝔽_2`$ and $`r\ge1`$ let $`[B]_r`$ be the set of all sums of at least one and at most $`r`$ different elements of $`B`$.

**Theorem 3.** Let $`\Gamma`$ be a vector space over $`𝔽_2`$ and let $`\Lambda\subset\Gamma`$ have (S). There is a constant $`C=C(\Lambda)`$ such that
```math
|\Lambda\cap[B]_r|\le C\,r\,|B|\log(2|B|)
```
for every integer $`r\ge1`$ and every finite nonempty linearly independent set $`B\subset\Gamma`$.

For each fixed $`r`$ there is the better bound $`|\Lambda\cap[B]_r|\le K_r(\Lambda)|B|`$. It goes back to Bourgain's theorem of 1984 that $`\Lambda\cap D^r`$ is a Sidon set if $`\Lambda`$ has (S) and $`D`$ is dissociate (see Section 9); [N], Theorem A, gives a uniform form for all discrete abelian groups. But there the dependence of $`K_r(\Lambda)`$ on $`r`$ is not controlled. In Theorem 3 one constant serves for all $`r`$.

## 2. Quantitative forms of (S) and (T)

**Lemma 1.** Let $`\Lambda`$ have (S) and put $`R=\Gamma`$, or let $`\Lambda`$ have (T) and put $`R=-\Lambda\cup\{0\}`$. For every $`c>0`$ there are $`\delta\in(0,1)`$ and finite sets $`\Phi\subset\Lambda`$ and $`\Psi\subset\Gamma`$, $`\Psi\ne\emptyset`$, such that
```math
\Bigl|\int p\,d\nu\Bigr|\le c\|p\|_\infty
```
for every $`p\in C_F`$, $`F\subset\Lambda\setminus\Phi`$ finite, and every probability measure $`\nu`$ on $`G`$ with $`|\hat\nu(\chi)|\le\delta`$ for all $`\chi\in(R+\Psi)\setminus\{0\}`$.

In the case of (S) the condition on $`\nu`$ is $`|\hat\nu|\le\delta`$ on $`\Gamma\setminus\{0\}`$. The numbers $`\delta`$ may be decreased and the sets $`\Phi`$, $`\Psi`$ may be enlarged.

*Proof.* Suppose that the assertion fails for some $`c`$. Then $`c<1`$, and for all $`\delta\in(0,1)`$ and all finite $`\Phi\subset\Lambda`$ and $`\emptyset\ne\Psi\subset\Gamma`$ there are a finite $`F\subset\Lambda\setminus\Phi`$, $`p\in C_F`$ with $`\|p\|_\infty\le1`$ and a probability measure $`\nu`$ with $`|\hat\nu|\le\delta`$ on $`(R+\Psi)\setminus\{0\}`$ and $`|\int p\,d\nu|>c`$. Let $`k\ge0`$ be a trigonometric polynomial with $`\int k=1`$ and with $`\hat k`$ so close to $`1`$ on the finite set $`-F`$ that $`|\int p\,d(\nu*k)|>c`$. Since $`|\hat k|\le1`$, the coefficients of $`\nu*k`$ satisfy the same inequalities as those of $`\nu`$. After multiplying $`p`$ by a unimodular constant we have found: a trigonometric polynomial $`g\ge0`$ with $`\int g=1`$, $`|\hat g|\le\delta`$ on $`(R+\Psi)\setminus\{0\}`$ and $`\int pg\,dx>c`$.

We construct inductively trigonometric polynomials $`G_J\ge0`$ $`(J\ge0)`$, $`G_0=1`$, pairwise disjoint finite sets $`F_J\subset\Lambda`$ and $`p_J\in C_{F_J}`$ with $`\|p_J\|_\infty\le1`$ $`(J\ge1)`$. For a trigonometric polynomial $`h`$ let $`\mathrm{spec}\,h=\{\chi:\hat h(\chi)\ne0\}`$. Let $`G_0,\dots,G_J`$ and $`F_i,p_i`$ $`(1\le i\le J)`$ be given, with $`\int G_J\ge\frac78`$. Put
```math
\delta_{J+1}=\frac{c\,2^{-J-4}}{\|\hat G_J\|_{\ell^1}\,m_J},\quad m_J=\max\bigl(\{1\}\cup\{1+\|\hat p_i\|_{\ell^1}:i\le J\}\bigr),\quad\Phi_{J+1}=F_1\cup\dots\cup F_J,\quad\Psi_{J+1}=-\,\mathrm{spec}\,G_J .
```
As $`\|\hat G_J\|_{\ell^1}\ge\hat G_J(0)\ge\frac78`$, we have $`\delta_{J+1}\in(0,1)`$ and $`\Psi_{J+1}\ne\emptyset`$. Choose $`F_{J+1},p,g`$ as above for $`\delta_{J+1},\Phi_{J+1},\Psi_{J+1}`$. For $`t\in G`$ let $`p_t(x)=p(x-t)`$ and $`g_t(x)=g(x-t)`$. Then
```math
\int_G\Bigl(\int G_Jp_tg_t\,dx\Bigr)dt=\int G_J\cdot\int pg\,dx>c\int G_J ,
```
so there is $`t`$ with $`\mathrm{Re}\int G_Jp_tg_t\,dx\ge c\int G_J`$. Put $`G_{J+1}=G_Jg_t`$ and $`p_{J+1}=p_t\in C_{F_{J+1}}`$. For $`\chi\in R`$ we have, because of $`\hat g_t(0)=1`$,
```math
\hat G_{J+1}(\chi)-\hat G_J(\chi)=\sum_{\psi\in\mathrm{spec}\,G_J,\ \psi\ne\chi}\hat G_J(\psi)\,\hat g_t(\chi-\psi),
```
and all $`\chi-\psi`$ in this sum belong to $`(R+\Psi_{J+1})\setminus\{0\}`$. Since $`|\hat g_t|=|\hat g|`$,
```math
|\hat G_{J+1}(\chi)-\hat G_J(\chi)|\le\delta_{J+1}\|\hat G_J\|_{\ell^1}=c\,2^{-J-4}/m_J\qquad(\chi\in R).\qquad(2.1)
```
As $`0\in R`$, this gives $`|\hat G_{J+1}(0)-1|\le\sum_{i\ge0}c2^{-i-4}=c/8`$, so $`\int G_{J+1}\in[\frac78,\frac98]`$ and the construction can be continued.

By (2.1) $`\hat G_J`$ converges uniformly on $`R`$. Since the $`\hat G_J`$ have finite supports, the limit is in $`c_0(R)`$. Let $`\mu\ge0`$ be a weak* cluster point of the measures $`G_J\,dx`$. Then $`\hat\mu=\lim\hat G_J`$ on $`R`$; so $`\hat\mu|_R\in c_0(R)`$. For $`j\ge1`$ we have $`\mathrm{Re}\int p_jG_j\,dx\ge c\int G_{j-1}\ge\frac c2`$. For $`J\ge j`$, since $`-F_j\subset-\Lambda\subset R`$ and $`\|\hat p_j\|_{\ell^1}\le m_J`$, (2.1) gives
```math
\Bigl|\int p_jG_{J+1}\,dx-\int p_jG_J\,dx\Bigr|=\Bigl|\sum_{\gamma\in F_j}\hat p_j(\gamma)\bigl(\hat G_{J+1}(-\gamma)-\hat G_J(-\gamma)\bigr)\Bigr|\le c\,2^{-J-4} .
```
Therefore $`|\int p_j\,d\mu|\ge\frac c2-\frac c8>\frac c4`$ for all $`j\ge1`$.

The measure $`\tilde\mu(E)=\mu(-E)`$ satisfies $`\hat{\tilde\mu}(\gamma)=\hat\mu(-\gamma)=\int\gamma\,d\mu`$. If $`\Lambda`$ has (S) and $`R=\Gamma`$, then $`\hat{\tilde\mu}\in c_0(\Gamma)`$. If $`\Lambda`$ has (T) and $`R=-\Lambda\cup\{0\}`$, then $`\hat{\tilde\mu}|_\Lambda\in c_0(\Lambda)`$. In both cases there is $`f\in L^1(G)`$ with $`\hat f(\gamma)=\int\gamma\,d\mu`$ for all $`\gamma\in\Lambda`$. As $`p_j\in C_\Lambda`$, $`\int p_j\,d\mu=\sum_\gamma\hat p_j(\gamma)\hat f(\gamma)=\int f(x)p_j(-x)\,dx`$. Let $`h`$ be a trigonometric polynomial with $`\|f-h\|_1<c/8`$. The sets $`F_j`$ are pairwise disjoint; so for large $`j`$ the finite set $`\mathrm{spec}\,h`$ does not meet $`F_j`$, $`\int h(x)p_j(-x)\,dx=\sum_\gamma\hat p_j(\gamma)\hat h(\gamma)=0`$ and $`|\int p_j\,d\mu|\le\|f-h\|_1<c/8`$. This is a contradiction. $`\square`$

## 3. The volume argument

Let $`W\subset\Gamma`$ be a finite subgroup and $`W^\perp=\{x\in G:\gamma(x)=1\text{ for }\gamma\in W\}`$. Then $`H=G/W^\perp`$ is a finite group with $`|W|`$ elements, and its dual is $`W`$. The functions in $`C_W`$ are functions on $`H`$, and for $`\chi\in W\setminus\{0\}`$ the mean value of $`\chi`$ over $`H`$ is $`0`$. For a measure $`\sigma`$ on $`H`$ and $`\chi\in W`$ let $`\hat\sigma(\chi)=\sum_{h\in H}\sigma(\{h\})\overline{\chi(h)}`$. Every probability measure $`\sigma`$ on $`H`$ is the image of exactly one probability measure $`\nu`$ on $`G`$ with $`\hat\nu=0`$ on $`\Gamma\setminus W`$ (distribute the mass of each point of $`H`$ uniformly over the coset); then $`\hat\nu=\hat\sigma`$ on $`W`$ and $`\int p\,d\nu=\int p\,d\sigma`$ for $`p\in C_W`$. We shall identify $`\sigma`$ and $`\nu`$. Let
```math
c_0=\frac{e^{-2}}{3\sqrt2} .
```

**Proposition 2.** Let $`W\subset\Gamma`$ be a finite subgroup, $`N=|W|`$, $`A,S\subset W\setminus\{0\}`$ and $`\delta\in(0,1]`$, and let $`\kappa`$ be a probability measure on $`H=G/W^\perp`$ with $`|\hat\kappa(-\gamma)|\ge\frac12`$ for all $`\gamma\in A`$. Suppose that
```math
\Bigl|\int p\,d(\sigma*\kappa)\Bigr|\le c_0\|p\|_\infty\qquad\text{for all }p\in C_A\text{ and all probability measures }\sigma\text{ on }H\text{ with }|\hat\sigma|\le\delta\text{ on }S.\qquad(3.1)
```
Then
```math
|A|\le2k\log\bigl(e(1+4|S|/k)\bigr),\qquad\text{where }k\text{ is the smallest integer greater than }32\,\delta^{-2}\log(4N).
```

In the proofs of Theorems 1 and 2 $`\kappa`$ is the unit mass $`\varepsilon_0`$ at the point $`0`$ of $`H`$; then $`\hat\kappa=1`$ and $`\sigma*\kappa=\sigma`$. In the proof of Theorem 3 $`\kappa`$ is a Riesz product.

*Proof.* We may assume $`n:=|A|\ge1`$. All functions are considered on $`H`$. For $`p\in C_A`$ let
```math
Tp(h)=\int p(h+y)\,d\kappa(y)=\sum_{\gamma\in A}\hat p(\gamma)\,\hat\kappa(-\gamma)\,\gamma(h) .
```
So $`Tp\in C_A`$, $`\|Tp\|_\infty\le\|p\|_\infty`$ and $`\int Tp\,d\sigma=\int p\,d(\sigma*\kappa)`$ for every measure $`\sigma`$ on $`H`$.

*Step 1 (duality). For every $`p\in C_A`$ with $`\|p\|_\infty\le1`$ there is $`g=\sum_{\chi\in S}a_\chi\overline\chi`$ with $`\mathrm{Re}\,Tp\le2c_0+\mathrm{Re}\,g`$ on $`H`$ and $`\sum_\chi|a_\chi|\le2c_0/\delta`$.* Let $`\Delta`$ be the simplex of all probability measures on $`H`$, and for $`\sigma\in\Delta`$ and $`a\inℂ^S`$ let $`g_a=\sum_{\chi\in S}a_\chi\overline\chi`$ and
```math
L(\sigma,a)=\int\mathrm{Re}\,Tp\,d\sigma+\sum_{\chi\in S}\bigl(\delta|a_\chi|-\mathrm{Re}(a_\chi\hat\sigma(\chi))\bigr)=\int\bigl(\mathrm{Re}\,Tp-\mathrm{Re}\,g_a\bigr)d\sigma+\delta\sum_{\chi\in S}|a_\chi| .
```
$`L`$ is continuous, affine in $`\sigma`$ and convex in $`a`$, and $`\Delta`$ is compact and convex. By the minimax theorem (in Sion's form, since $`ℂ^S`$ is not compact) $`\inf_a\max_\sigma L=\max_\sigma\inf_aL`$. If $`|\hat\sigma(\chi)|\le\delta`$ for all $`\chi\in S`$, then $`\inf_aL(\sigma,a)=L(\sigma,0)=\mathrm{Re}\int p\,d(\sigma*\kappa)\le c_0`$ by (3.1); otherwise $`\inf_aL(\sigma,a)=-\infty`$. So $`\inf_a\max_\sigma L\le c_0`$, and there is $`a`$ with
```math
\lambda+\delta\sum_\chi|a_\chi|\le2c_0,\qquad\lambda=\max_{h\in H}\bigl(\mathrm{Re}\,Tp(h)-\mathrm{Re}\,g_a(h)\bigr).
```
Since $`0\notin A`$ and $`0\notin S`$, the mean values of $`Tp`$ and of $`g_a`$ over $`H`$ are $`0`$. So $`\lambda\ge0`$, and both assertions follow with $`g=g_a`$.

*Step 2 (discretisation; Maurey's method).* Let $`\beta=2\sqrt2\,c_0/\delta`$, and let $`𝒵`$ be the finite set consisting of the function $`0`$ and of the functions $`\beta i^j\overline\chi`$ $`(\chi\in S,\ 0\le j\le3)`$. Let $`𝒢`$ be the set of all functions $`\frac1k(z_1+\dots+z_k)`$ with $`z_1,\dots,z_k\in𝒵`$. Every function in $`𝒢`$ has mean value $`0`$ over $`H`$. It is determined by a multiset of $`k`$ elements of $`𝒵`$, and $`|𝒵|\le4|S|+1`$; so
```math
|𝒢|\le\binom{4|S|+k}k\le\Bigl(\frac{e(4|S|+k)}k\Bigr)^k ,\qquad\log|𝒢|\le k\log\bigl(e(1+4|S|/k)\bigr).\qquad(3.2)
```
We claim: *for every $`p\in C_A`$ with $`\|p\|_\infty\le1`$ there is $`g'\in𝒢`$ with $`\mathrm{Re}\,Tp\le3c_0+\mathrm{Re}\,g'`$ on $`H`$.* Let $`g=\sum a_\chi\overline\chi`$ be as in Step 1. Write $`a_\chi=\sum_{j=0}^3i^jb_{\chi j}`$, where the $`b_{\chi j}\ge0`$ are the positive and negative parts of the real and the imaginary part; then $`\sum_jb_{\chi j}\le\sqrt2|a_\chi|`$ and $`\sum_{\chi,j}b_{\chi j}\le\beta`$. Let $`Z`$ be a random element of $`𝒵`$ which is $`\beta i^j\overline\chi`$ with probability $`b_{\chi j}/\beta`$ and $`0`$ with the remaining probability. Its expectation is $`g`$. Let $`Z_1,\dots,Z_k`$ be independent copies of $`Z`$ and $`g'=\frac1k\sum_lZ_l\in𝒢`$. For fixed $`h\in H`$, $`\mathrm{Re}(g'(h)-g(h))`$ is a sum of $`k`$ independent random variables with mean $`0`$ and with values in intervals of length $`2\beta/k`$. By Hoeffding's inequality
```math
P\bigl(|\mathrm{Re}(g'(h)-g(h))|\ge c_0/\sqrt2\bigr)\le2\exp\Bigl(-\frac{2\,(c_0^2/2)}{k\,(2\beta/k)^2}\Bigr)=2\exp\Bigl(-\frac{kc_0^2}{4\beta^2}\Bigr)=2\exp(-k\delta^2/32),
```
and the same holds for the imaginary part. So the probability that $`|g'(h)-g(h)|>c_0`$ for some $`h\in H`$ is at most $`4Ne^{-k\delta^2/32}<1`$. Hence there is $`g'\in𝒢`$ with $`\|g'-g\|_\infty\le c_0`$ on $`H`$, and $`\mathrm{Re}\,Tp\le2c_0+\mathrm{Re}\,g\le3c_0+\mathrm{Re}\,g'`$.

*Step 3 (volume).* Identify $`C_A`$ with $`ℂ^A=ℝ^{2n}`$ by means of the coefficients, and let $`\mathrm{vol}`$ be Lebesgue measure. The set $`ℬ=\{p\in C_A:\|p\|_\infty\le1\}`$ is compact, convex and a neighbourhood of $`0`$, so $`0<\mathrm{vol}\,ℬ<\infty`$. For functions $`g_0,\dots,g_3`$ on $`H`$ let
```math
K(g_0,g_1,g_2,g_3)=\{q\in C_A:\ \mathrm{Re}(i^jq)\le3c_0+\mathrm{Re}\,g_j\ \text{ on }H,\ j=0,1,2,3\} .
```
These are compact convex sets, since on $`H`$ we have $`|\mathrm{Re}\,q|,|\mathrm{Im}\,q|\le3c_0+\max_j\|g_j\|_\infty`$ for $`q`$ in this set. Applying the claim of Step 2 to $`p,ip,-p,-ip`$ and using $`T(i^jp)=i^jTp`$ we see that $`Tℬ\subset\bigcup K(g_0,\dots,g_3)`$, the union being taken over all $`(g_0,\dots,g_3)\in𝒢^4`$. $`T`$ is diagonal over $`ℂ`$, and as a real-linear map of $`ℂ^A`$ it multiplies volumes by $`\prod_{\gamma\in A}|\hat\kappa(-\gamma)|^2\ge4^{-n}`$. Hence
```math
4^{-n}\,\mathrm{vol}\,ℬ\le\mathrm{vol}\,Tℬ\le|𝒢|^4\max_{g_0,\dots,g_3\in𝒢}\mathrm{vol}\,K(g_0,\dots,g_3).\qquad(3.3)
```
Let $`K_0=K(0,0,0,0)`$. If $`q\in K_0`$, then $`|\mathrm{Re}\,q|\le3c_0`$ and $`|\mathrm{Im}\,q|\le3c_0`$ on $`H`$, so $`\|q\|_\infty\le3\sqrt2c_0=e^{-2}`$. Therefore $`K_0\subset e^{-2}ℬ`$ and
```math
\mathrm{vol}\,K_0\le e^{-4n}\,\mathrm{vol}\,ℬ .\qquad(3.4)
```
We claim that
```math
\mathrm{vol}\,K(g_0,\dots,g_3)\le\mathrm{vol}\,K_0\qquad\text{if the functions }g_0,\dots,g_3\text{ have mean value }0\text{ over }H.\qquad(3.5)
```
Let $`K=K(g_0,\dots,g_3)\ne\emptyset`$. For $`y\in H`$ and a function $`q`$ on $`H`$ let $`\tau_yq(h)=q(h-y)`$. On $`C_A`$ the map $`\tau_y`$ multiplies the coefficient of $`\gamma\in A`$ by $`\overline{\gamma(y)}`$; so it is an orthogonal map of $`ℝ^{2n}`$ and preserves volumes. Let
```math
\overline K=\frac1N\sum_{y\in H}\tau_yK=\Bigl\{\frac1N\sum_{y\in H}q_y:\ q_y\in\tau_yK\Bigr\} .
```
By the Brunn–Minkowski inequality (for the convex combination of the $`N`$ nonempty compact convex sets $`\tau_yK`$)
```math
(\mathrm{vol}\,\overline K)^{1/(2n)}\ge\frac1N\sum_{y\in H}(\mathrm{vol}\,\tau_yK)^{1/(2n)}=(\mathrm{vol}\,K)^{1/(2n)} .
```
On the other hand $`\overline K\subset K_0`$: if $`q=\frac1N\sum_yq_y`$ with $`q_y\in\tau_yK`$, then for $`h\in H`$ and $`0\le j\le3`$
```math
\mathrm{Re}(i^jq(h))\le3c_0+\mathrm{Re}\,\frac1N\sum_{y\in H}g_j(h-y)=3c_0 ,
```
because $`g_j`$ has mean value $`0`$. This proves (3.5).

From (3.3), (3.4) and (3.5) we get $`4^{-n}\le|𝒢|^4e^{-4n}`$, i.e. $`(4-\log4)n\le4\log|𝒢|`$. As $`4-\log4>2`$, $`n\le2\log|𝒢|`$, and (3.2) gives the assertion. $`\square`$

## 4. Proof of Theorem 2

Let $`\Lambda`$ have (S), and let $`\delta`$ and $`\Phi`$ be as in Lemma 1 for $`R=\Gamma`$ and $`c=c_0`$. Let $`W\subset\Gamma`$ be a finite subgroup, $`A=(\Lambda\cap W)\setminus(\Phi\cup\{0\})`$, $`S=W\setminus\{0\}`$ and $`\kappa=\varepsilon_0`$. A probability measure $`\sigma`$ on $`H`$ with $`|\hat\sigma|\le\delta`$ on $`S`$, considered as a measure on $`G`$, has $`|\hat\sigma|\le\delta`$ on $`\Gamma\setminus\{0\}`$. So (3.1) holds by Lemma 1, and Proposition 2 gives
```math
|\Lambda\cap W|\le|\Phi|+1+2k\log\bigl(e(1+4|W|/k)\bigr),\qquad1\le k\le C_\delta(1+\log|W|).
```
As $`k\ge1`$, the last logarithm is at most $`C(1+\log|W|)`$, and the assertion follows. $`\square`$

**Remark (groups of bounded exponent).** For a finite set $`\Lambda_0\subset\Gamma`$ let $`d(\Lambda_0)`$ be the arithmetical diameter, that is, the smallest $`d`$ such that $`C_{\Lambda_0}`$ is isomorphic up to a factor $`2`$ to a subspace of $`\ell_\infty^d`$ (Bourgain, see Section 9), and let $`\langle\Lambda_0\rangle`$ be the subgroup generated by $`\Lambda_0`$. *If $`q\gamma=0`$ for all $`\gamma\in\Gamma`$, where $`q\ge2`$ is an integer, then $`\log d(\Lambda_0)\ge c_q\log|\langle\Lambda_0\rangle|`$ for all finite $`\Lambda_0\subset\Gamma`$ with at least two elements. If moreover $`\Lambda`$ has (S), then by Theorem 2 $`\log d(\Lambda_0)\ge c(\Lambda)|\Lambda_0|^{1/2}`$ for all large finite $`\Lambda_0\subset\Lambda`$.*

*Proof.* Let $`W=\langle\Lambda_0\rangle`$, and let $`I`$ be a maximal quasi-independent subset of $`\Lambda_0\setminus\{0\}`$; quasi-independent means that $`\sum_{\gamma\in I}\varepsilon_\gamma\gamma=0`$ with $`\varepsilon_\gamma\in\{-1,0,1\}`$ holds only if all $`\varepsilon_\gamma`$ are $`0`$. For $`\gamma\in\Lambda_0\setminus(I\cup\{0\})`$ there is a relation of this kind in $`I\cup\{\gamma\}`$ in which $`\gamma`$ has the coefficient $`\pm1`$; so $`\Lambda_0\subset\langle I\rangle`$ and $`|W|\le q^{|I|}`$. $`I`$ is a Sidon set with constant at most $`16`$: take the Riesz products $`R_b=\prod_{\gamma\in I}(1+\frac14\mathrm{Re}(b_\gamma\gamma))`$ and $`\frac12(R_b-iR_{ib})`$ for $`b\in𝕋^I`$, as in the proof of Theorem R in Section 8; the coefficient at $`\gamma\in I`$ is $`b_\gamma/8`$ up to an error of at most $`\frac1{16}`$, because the terms with at least two factors are at most $`(\frac14)^2`$ times those of $`\prod_{\gamma\in I}(1+\mathrm{Re}\,\gamma)\ge0`$, whose coefficients are at most $`1`$. So the average of $`\|\sum_{\gamma\in I}\pm\gamma\|_\infty`$ over all signs is at least $`|I|/16`$. On the other hand $`C_I\subset C_{\Lambda_0}`$ is isomorphic up to a factor $`2`$ to a subspace of $`\ell_\infty^d`$, $`d=d(\Lambda_0)`$, and therefore this average is at most $`C(|I|\log(2d))^{1/2}`$. Hence $`\log(2d)\ge c|I|\ge c\log|W|/\log q`$ with an absolute constant $`c>0`$. Since $`d\ge|\Lambda_0|\ge2`$, we have $`\log(2d)\le2\log d`$, and the first assertion follows. The second one follows from $`|\Lambda_0|\le|\Lambda\cap W|\le C(\Lambda)(1+\log|W|)^2`$. $`\square`$

The inequality $`\log d(\Lambda_0)\ge c|I|`$ for a maximal dissociate set $`I\subset\Lambda_0`$ is also used in Bourgain's proof of Proposition 16 of his preprint, see Section 9. The remark is due to two of the auditors (`AUDIT-TILDE-PROBLEM-B.md`, F1, with the proof given here, and `AUDIT-TILDE-PROBLEM-C.md`, F11).

## 5. Proof of Theorem 1

In this section $`p`$ is a prime number and $`\Gamma`$ is a vector space over $`𝔽_p`$. Span and dimension are taken over $`𝔽_p`$. The finite subgroups of $`\Gamma`$ are the finite-dimensional subspaces.

**Lemma 3.** Let $`\Lambda\subset\Gamma\setminus\{0\}`$ and $`D\ge1`$ be such that $`|A|\le D\dim\mathrm{span}\,A`$ for all finite nonempty $`A\subset\Lambda`$. Then $`\Lambda`$ is a Sidon set with Sidon constant at most $`4(\pi D/2)^4`$.

Over $`𝔽_p`$ this is known (the sources are in Section 9). Without an explicit constant it is a corollary in Benke (1972), and according to Pisier (1983) a complete arithmetic characterization of Sidon sets in this case was given already by M.-P. Malliavin-Brameret and P. Malliavin (1967). It also follows from the theorem of Rado and Horn, by which $`\Lambda`$ is a union of at most $`\lceil D\rceil`$ linearly independent sets, and from Drury's theorem (1970) that finite unions of Sidon sets are Sidon sets. Conversely every Sidon set in $`\Gamma\setminus\{0\}`$ is a finite union of linearly independent sets (Malliavin-Brameret and Malliavin). Pisier's theorem extends the criterion to all discrete abelian groups. Here is a short proof with the help of Rider's theorem (Theorem R in Section 8).

*Proof.* Let $`A\subset\Lambda`$ be finite and nonempty and $`(c_g)\inℂ^A`$. Enumerate $`A`$ in such a way that $`|c_g|`$ does not increase, and let $`E`$ be the set of all $`g\in A`$ which are not in the span of the preceding elements. For $`s>0`$ the set $`A_s=\{g\in A:|c_g|\ge s\}`$ is an initial segment of the enumeration, so $`E\cap A_s`$ is a basis of $`\mathrm{span}\,A_s`$ and $`|E\cap A_s|=\dim\mathrm{span}\,A_s\ge|A_s|/D`$. Integration over $`s\in(0,\infty)`$ gives
```math
\sum_{g\in E}|c_g|\ge\frac1D\sum_{g\in A}|c_g| .
```
Since $`p\Gamma=0`$, the elements of $`\Gamma`$ take values in the group $`U_p`$ of the $`p`$-th roots of unity. $`E`$ is linearly independent; so the homomorphism $`G\to U_p^E`$, $`x\mapsto(g(x))_{g\in E}`$, is onto (otherwise some nontrivial character of $`U_p^E`$ would be trivial on its image, and this would be a nontrivial linear relation between the elements of $`E`$). For $`z\inℂ`$ let $`m(z)=\max_{\zeta\in U_p}\mathrm{Re}(\zeta z)`$. For given $`\omega\in𝕋^A`$ we find $`x\in G`$ with $`\mathrm{Re}(g(x)\omega_gc_g)=m(\omega_gc_g)`$ for all $`g\in E`$. Hence $`\|\sum_{g\in E}\omega_gc_gg\|_\infty\ge\sum_{g\in E}m(\omega_gc_g)`$. If $`\omega`$ is uniformly distributed on $`𝕋`$, then
```math
\int_{𝕋}m(\omega z)\,d\omega=|z|\,\frac p{2\pi}\int_{-\pi/p}^{\pi/p}\cos\theta\,d\theta=|z|\,\frac{\sin(\pi/p)}{\pi/p}\ge\frac2\pi|z| ,
```
because $`\sin(t)/t`$ is decreasing on $`(0,\frac\pi2]`$. Integrating inside the norm over the variables $`\omega_g`$, $`g\notin E`$, we get
```math
\int_{𝕋^A}\Bigl\|\sum_{g\in A}\omega_gc_gg\Bigr\|_\infty d\omega\ge\int_{𝕋^A}\Bigl\|\sum_{g\in E}\omega_gc_gg\Bigr\|_\infty d\omega\ge\frac2\pi\sum_{g\in E}|c_g|\ge\frac2{\pi D}\sum_{g\in A}|c_g| .
```
By Theorem R the Sidon constant of $`A`$ is at most $`4(\pi D/2)^4`$. This holds for every finite $`A\subset\Lambda`$. $`\square`$

*Adding finitely many elements.* If $`\Lambda'\subset\Gamma`$ is a Sidon set with constant $`C'`$ and $`\varphi\in\Gamma\setminus\Lambda'`$, then $`\Lambda'\cup\{\varphi\}`$ is a Sidon set: for $`q=a\varphi+\sum_{\gamma\in\Lambda'}a_\gamma\gamma`$ we have $`|a|=|\int q\overline\varphi\,dx|\le\|q\|_\infty`$, so $`\sum_{\Lambda'}|a_\gamma|\le C'\|q-a\varphi\|_\infty\le2C'\|q\|_\infty`$. By induction finitely many elements can be added.

*Proof of Theorem 1.* Let $`\Lambda`$ have (T), and let $`\delta,\Phi,\Psi`$ be as in Lemma 1 for $`R=-\Lambda\cup\{0\}`$ and $`c=c_0`$. Put $`\Lambda'=\Lambda\setminus(\Phi\cup\{0\})`$. We show that there is a number $`D_0`$ such that
```math
|A|\le D_0\dim\mathrm{span}\,A\qquad\text{for all finite nonempty }A\subset\Lambda' .
```
By Lemma 3 $`\Lambda'`$ is then a Sidon set, and so is $`\Lambda`$, because $`\Lambda\setminus\Lambda'`$ is finite.

Let $`D\ge p-1`$ and suppose that $`|A_0|>D\dim\mathrm{span}\,A_0`$ for some finite nonempty $`A_0\subset\Lambda'`$. Among all finite-dimensional subspaces $`U\subset\Gamma`$ with $`|\Lambda'\cap U|>D\dim U`$ (such as $`\mathrm{span}\,A_0`$) let $`W`$ be one of smallest dimension $`m`$. As $`0\notin\Lambda'`$, we have $`|\Lambda'\cap U|\le p-1\le D`$ if $`\dim U=1`$ and $`\Lambda'\cap U=\emptyset`$ if $`U=\{0\}`$; so $`m\ge2`$. By the choice of $`W`$
```math
|\Lambda'\cap U|\le D\dim U\qquad\text{for every subspace }U\subset\Gamma\text{ with }\dim U< m.\qquad(5.1)
```

*(a) For $`\psi\in\Gamma`$ and $`V_\psi=W+𝔽_p\psi`$ we have $`|\Lambda'\cap V_\psi|\le(p^2+p+1)Dm`$.* Let $`M=\dim V_\psi\in\{m,m+1\}`$, and let $`U`$ be a uniformly distributed random subspace of $`V_\psi`$ of dimension $`m-1`$. Since the linear automorphisms of $`V_\psi`$ act transitively on $`V_\psi\setminus\{0\}`$, every $`v\in V_\psi\setminus\{0\}`$ belongs to $`U`$ with probability $`(p^{m-1}-1)/(p^M-1)`$. Taking expectations in (5.1) and using $`0\notin\Lambda'`$ we get
```math
|\Lambda'\cap V_\psi|\,\frac{p^{m-1}-1}{p^M-1}\le D(m-1),\qquad|\Lambda'\cap V_\psi|\le D(m-1)\,\frac{p^{m+1}-1}{p^{m-1}-1}\le(p^2+p+1)D(m-1),
```
because $`\frac{p^{m+1}-1}{p^{m-1}-1}=p^2+\frac{p^2-1}{p^{m-1}-1}\le p^2+p+1`$ for $`m\ge2`$.

*(b)* Let $`A=\Lambda'\cap W`$, so $`n:=|A|>Dm`$, and
```math
S=\Bigl(\bigl((-\Lambda\cup\{0\})+\Psi\bigr)\cap W\Bigr)\setminus\{0\} .
```
If $`\lambda\in\Lambda`$, $`\psi\in\Psi`$ and $`-\lambda+\psi\in W`$, then $`\lambda\in\psi+W\subset V_\psi`$. Since $`\Lambda\subset\Lambda'\cup\Phi\cup\{0\}`$, (a) gives
```math
|S|\le\sum_{\psi\in\Psi}\bigl(|\Lambda'\cap V_\psi|+|\Phi|+1\bigr)\le|\Psi|\bigl((p^2+p+1)Dm+|\Phi|+1\bigr).
```

*(c)* Let $`\sigma`$ be a probability measure on $`H=G/W^\perp`$ with $`|\hat\sigma|\le\delta`$ on $`S`$. Considered as a measure on $`G`$ it satisfies $`|\hat\sigma(\chi)|\le\delta`$ for all $`\chi\in((-\Lambda\cup\{0\})+\Psi)\setminus\{0\}`$, either because $`\chi\in S`$ or because $`\chi\notin W`$ and $`\hat\sigma(\chi)=0`$. By Lemma 1 $`|\int q\,d\sigma|\le c_0\|q\|_\infty`$ for $`q\in C_A`$. So (3.1) holds with $`\kappa=\varepsilon_0`$, and Proposition 2 can be applied to $`W,A,S`$ with $`N=p^m`$. Its number $`k`$ satisfies
```math
m\le32\,\delta^{-2}\,m\log2\le k\le32\,\delta^{-2}(m\log p+\log4)+1\le C_p\,\delta^{-2}m ,
```
where $`C_p`$ depends only on $`p`$. In particular $`|S|/k\le|S|/m\le|\Psi|((p^2+p+1)D+|\Phi|+1)`$, and we get
```math
Dm< n\le2C_p\,\delta^{-2}\,m\,\log\Bigl(e\bigl(1+4|\Psi|\,((p^2+p+1)D+|\Phi|+1)\bigr)\Bigr).
```
After division by $`m`$ the right side grows only logarithmically in $`D`$. So the inequality is false for all $`D\ge D_0`$, where $`D_0\ge p-1`$ depends only on $`p`$, $`\delta`$, $`|\Phi|`$ and $`|\Psi|`$. Hence for $`D=D_0`$ our assumption leads to a contradiction. $`\square`$

**Remark.** The proof uses (T) only through Lemma 1. The point is the number of the characters $`\chi`$ on which the coefficients of the test measures have to be small: in the subspace $`W`$ the number of these characters is at most $`C(p,\Phi,\Psi)\,D\,m`$. So $`D`$ appears on the right side of the last inequality only in a logarithm, and $`Dm<n`$ becomes false for large $`D`$. For (S) all $`p^m-1`$ nontrivial characters of $`W`$ have to be admitted, and the same argument gives only Theorem 2.

## 6. Proof of Theorem 3

Let $`\Gamma`$ be a vector space over $`𝔽_2`$; so all $`\gamma\in\Gamma`$ have values in $`\{1,-1\}`$ and $`-\gamma=\gamma`$. Let $`\Lambda`$ have (S), and let $`\delta`$ and $`\Phi`$ be as in Lemma 1 for $`R=\Gamma`$ and $`c=c_0`$; we may assume $`\delta\le\frac12`$. Let $`B`$ be linearly independent, $`M=|B|\ge1`$, $`W=\mathrm{span}\,B`$, $`N=2^M`$, and $`A=(\Lambda\cap[B]_r)\setminus\Phi`$. Then $`0\notin A`$, since $`B`$ is independent. Let $`\rho=1-\frac1{2r}\in[\frac12,1)`$, and let $`\kappa`$ be the measure on $`H=G/W^\perp`$ with the density $`\prod_{b\in B}(1+\rho b)\ge0`$ with respect to the uniform probability measure on $`H`$. Every $`\chi\in W`$ is a sum $`\chi=\sum_{b\in Q}b`$ for precisely one set $`Q\subset B`$, and expanding the product we get $`\hat\kappa(\chi)=\rho^{|Q|}`$. In particular $`\kappa`$ is a probability measure, and for $`\gamma\in A`$ we have $`\hat\kappa(-\gamma)=\hat\kappa(\gamma)\ge\rho^r\ge1-\frac r{2r}=\frac12`$ by Bernoulli's inequality.

Let $`S=\{\chi\in W\setminus\{0\}:\hat\kappa(\chi)>\delta\}`$. If $`\chi=\sum_{b\in Q}b\in S`$, then $`|Q|<\log(1/\delta)/\log(1/\rho)\le l:=2r\log(1/\delta)`$, since $`\log(1/\rho)\ge1-\rho=\frac1{2r}`$. The number of subsets of $`B`$ with at most $`l`$ elements is at most $`(M+1)^l`$. So $`|S|\le(M+1)^l`$.

Let $`\sigma`$ be a probability measure on $`H`$ with $`|\hat\sigma|\le\delta`$ on $`S`$. Then $`\nu=\sigma*\kappa`$ satisfies $`|\hat\nu|=|\hat\sigma||\hat\kappa|\le\delta`$ on $`W\setminus\{0\}`$: on $`S`$ because $`|\hat\kappa|\le1`$, and on the other $`\chi\in W\setminus\{0\}`$ because $`0\le\hat\kappa(\chi)\le\delta`$ and $`|\hat\sigma|\le1`$. Considered as a measure on $`G`$, $`\nu`$ has $`|\hat\nu|\le\delta`$ on $`\Gamma\setminus\{0\}`$. By Lemma 1 (3.1) holds, and Proposition 2 gives, because of $`1\le k\le C_\delta M`$,
```math
|A|\le2k\log\bigl(e(1+4|S|)\bigr)\le C'_\delta M\bigl(1+l\log(M+1)\bigr)\le C''_\delta\,r\,M\log(2M).
```
Finally $`|\Lambda\cap[B]_r|\le|\Phi|+|A|`$. $`\square`$

## 7. What this does and does not settle

*Settled.* The tilde problem has a positive answer for all vector spaces over $`𝔽_p`$, $`p`$ prime, in particular for the Cantor group. The case of other groups is not treated in this note. (Added on 30 December 2026: the answer is yes in every discrete abelian group, see `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`.) This includes the group $`ℤ`$, for which Graham and McGehee (1979) state the problem. Blei (1974) asks the question for subsets of all discrete abelian groups (see Section 9).

*Not settled.* The problem of Pigno and Saeki remains open, also for the Cantor group. (Added on 30 December 2026: for the Cantor group and for all groups of bounded exponent it is settled now, see `NOTE-BOUNDED-EXPONENT.md`.) By Lemma 3 one would have to show for sets $`\Lambda`$ with (S) in a vector space over $`𝔽_2`$ that $`|\Lambda\cap W|\le C(\Lambda)\dim W`$ for all finite-dimensional subspaces $`W\ne\{0\}`$, while Theorem 2 gives $`C(\Lambda)(1+\dim W)^2`$. The factor $`\dim W`$ is lost at one definite point. The functions $`g'`$ in the proof of Proposition 2 are combinations of about $`m=\dim W`$ characters $`\chi`$ from the set $`S`$ of all those characters on which the coefficients of the test measures have to be small. If $`|S|\le C|\Lambda\cap W|`$ with a constant $`C`$ independent of $`W`$, as in the proof of Theorem 1, the logarithm of the number of these functions is $`O(m\log(2+|\Lambda\cap W|/m))`$, and this gives $`|\Lambda\cap W|=O(m)`$. For (S) one has $`S=W\setminus\{0\}`$, each $`\chi`$ can be chosen in $`2^m-1`$ ways, and the logarithm is of the order $`m^2`$. By Proposition 2 the loss can be reduced if there is a probability measure $`\kappa`$ with $`|\hat\kappa|\ge\frac12`$ on a fixed proportion of $`\Lambda\cap W`$ for which the set $`S`$ of all $`\chi\in W\setminus\{0\}`$ with $`|\hat\kappa(\chi)|>\delta`$ is small: then $`|\Lambda\cap W|\le C(1+m\log(e(1+|S|/m)))`$ for $`m=\dim W\ge1`$, with $`C`$ independent of $`W`$. One cannot ask for $`|S|=O(m)`$: as $`\delta<\frac12`$, the characters with $`|\hat\kappa|\ge\frac12`$ belong to $`S`$, so this would already contain the bound; and it fails already for linearly independent $`\Lambda`$. I do not know measures with small $`S`$ for general $`\Lambda`$.

## 8. A theorem of Rider

The following is Rider's theorem (Sidon in the sense of random signs implies Sidon), for signs uniformly distributed on $`𝕋`$. The proof is repeated from the first note [N], Section 6; the idea (averaging over $`G`$ and a Riesz product in the auxiliary group) is the well-known one of Drury and Rider.

**Theorem R.** Let $`A\subset\Gamma\setminus\{0\}`$ be finite, $`\kappa\in(0,1]`$ and suppose
```math
\int_{𝕋^A}\Bigl\|\sum_{g\in A}\omega_gc_g\,g\Bigr\|_\infty d\omega\ \ge\ \kappa\sum_{g\in A}|c_g|\qquad\text{for all }(c_g)\inℂ^A.\qquad(8.1)
```
Then $`\sum|c_g|\le4\kappa^{-4}\|\sum c_gg\|_\infty`$ for all $`(c_g)\inℂ^A`$. (Here $`\Gamma`$ is an arbitrary discrete abelian group.)

*Proof.* Let $`\Omega=𝕋^A`$, $`\omega^m=\prod_g\omega_g^{m_g}`$ for $`m\inℤ^A`$, and for $`F\in C(\Omega\times G)`$ let $`|||F|||=\int_\Omega\sup_{x\in G}|F(\omega,x)|\,d\omega\le\|F\|_\infty`$. Let $`F_g(\omega,x)=\overline{\omega_g}g(x)`$. By (8.1) (and $`\omega\mapsto\overline\omega`$) the functional $`\sum c_gF_g\mapsto\kappa\sum c_g`$ on the span of the $`F_g`$ is bounded by $`|||\cdot|||`$. By the Hahn–Banach theorem there is a linear functional $`L_0`$ on $`C(\Omega\times G)`$ with $`|L_0(F)|\le|||F|||`$ and $`L_0(F_g)=\kappa`$ for $`g\in A`$. For $`t\in G`$ let $`\tau_t(\omega,x)=((g(t)\omega_g)_g,x+t)`$. Then $`|||F\circ\tau_t|||=|||F|||`$, $`F_g\circ\tau_t=F_g`$, and $`t\mapsto F\circ\tau_t`$ is continuous in the uniform norm. So $`L(F)=\int_GL_0(F\circ\tau_t)\,dt`$ satisfies
```math
|L(F)|\le|||F|||,\qquad L(F_g)=\kappa\ (g\in A),\qquad L(F\circ\tau_t)=L(F).
```
Put $`\varphi_\chi(m)=L(\overline{\omega^m}\chi(x))`$ for $`\chi\in\Gamma`$, $`m\inℤ^A`$. Composition with $`\tau_t`$ multiplies $`\overline{\omega^m}\chi(x)`$ by $`(\chi-\sum_gm_gg)(t)`$. Therefore
```math
\varphi_\chi(m)=0\ \text{ unless }\ \sum_gm_gg=\chi;\qquad\varphi_g(e_g)=\kappa\ (g\in A);\qquad\sum_m|\varphi_\chi(m)|^2\le1 .\qquad(8.2)
```
($`e_g`$ is the unit vector. The last inequality follows from $`|\sum_mq_m\varphi_\chi(m)|\le\int_\Omega|\sum_mq_m\overline{\omega^m}|\,d\omega\le(\sum|q_m|^2)^{1/2}`$ for finite sequences $`q`$.)

Let $`0<\tau\le\frac12`$ and for $`b\in𝕋^A`$ let $`R_b(\omega)=\prod_{g\in A}(1+2\tau\,\mathrm{Re}(b_g\omega_g))\ge0`$, $`\int R_b=1`$, and $`K_b=\frac12(R_b-iR_{ib})`$, where $`(ib)_g=ib_g`$. Then $`\|K_b\|_{L^1(\Omega)}\le1`$ and $`K_b=\sum_{m\in\{-1,0,1\}^A}k_b(m)\omega^m`$ with $`k_b(m)=\frac12\tau^{|m|}b^m(1-i\cdot i^{\sum m_g})`$, $`|m|=\sum|m_g|`$; so
```math
k_b(e_g)=\tau b_g,\qquad k_b(-e_g)=0,\qquad|k_b(m)|\le\tau^2\ \text{ if }|m|\ge2 .
```
$`L`$ is given by a measure $`\varphi`$ on $`\Omega\times G`$ with $`\|\varphi\|\le1`$. For $`h\in C(G)`$ put
```math
\lambda_b(h)=\iint h(x+x')\,K_b(\overline{\omega\omega'})\,d\varphi(\omega,x)\,d\varphi(\omega',x').
```
For fixed $`(\omega',x')`$ the inner integral is $`L`$ applied to a function $`F`$ with $`|||F|||\le\|h\|_\infty\|K_b\|_{L^1}`$. So $`|\lambda_b(h)|\le\|h\|_\infty`$. For $`h=g\in A`$ we get $`\lambda_b(g)=\sum_mk_b(m)\varphi_g(m)^2`$. Here only $`m`$ with $`\sum_{g'}m_{g'}g'=g`$ occur. Since $`g\ne0`$, $`m\ne0`$. If $`|m|=1`$, then $`m=e_g`$, or $`m=-e_{g'}`$ with $`g'=-g`$, and in the second case $`k_b(m)=0`$. Hence by (8.2)
```math
|\lambda_b(g)-\tau\kappa^2b_g|\le\tau^2\qquad(g\in A).
```
Given $`(c_g)`$ choose $`b_g\in𝕋`$ with $`b_gc_g=|c_g|`$, and $`\tau=\kappa^2/2`$. Then
```math
\Bigl\|\sum c_gg\Bigr\|_\infty\ge\Bigl|\lambda_b\Bigl(\sum c_gg\Bigr)\Bigr|\ge(\tau\kappa^2-\tau^2)\sum|c_g|=\tfrac14\kappa^4\sum|c_g|.\qquad\square
```

## 9. Sources, and what is due to others

The following sources were read for this note or by the auditors, at the places indicated; it is said where a source was not read.

* [N] The first note on this problem in this collection: `NOTE-SETS-WITH-PROPERTY-S.md` (in the same folder), 30 December 2026. Lemma 1 for (S) is Lemma 1 there; the version for (T) is added here, with the same proof. Theorem R is Theorem R there.
* The problem: L. Pigno and S. Saeki, *Fourier–Stieltjes transforms which vanish at infinity*, Math. Z. 141 (1975), 83–91. (S) is property (α) there (p. 90), and Remark (1) on p. 91 reads: "We do not know whether or not property (α) characterizes Sidon sets if $`G`$ is compact." (Read by one of the auditors, pp. 83, 90 and 91.) Bourgain's preprint, Section 6, refers for this question also to J. M. López and K. A. Ross, *Sidon sets*, Marcel Dekker 1975, p. 165, and to p. 409 of the book of Graham and McGehee.
* J. Bourgain, *Subspaces of $`\ell_N^\infty`$, arithmetical diameter and Sidon sets*, preprint IHES/M/85/11, February 1985; published in Lecture Notes in Math. 1153 (1985), 96–127. The preprint was read in the text form that is contained in the index of a search engine, in which displayed formulas are partly garbled; the file itself and the published version were not available. The following is taken from the preprint.
  - Introduction and Section 6: the problem of Pigno and Saeki, and the remark that a positive answer to it would solve the tilde problem. Lemma 6 there is the quantitative form of (S), stated without proof; Lemma 1 above is a version of it. Lemma 6 has a finite partition of $`\Lambda`$ where Lemma 1 has a finite exceptional set $`\Phi`$.
  - Definition 1 and Proposition 16: if $`\Lambda`$ has (S), then the arithmetical diameter $`d(\Lambda_0)`$ of finite subsets $`\Lambda_0`$ satisfies $`\log d(\Lambda_0)\ge\exp(c(\log|\Lambda_0|)^{1/2})`$ if $`|\Lambda_0|`$ is large. For $`\Lambda_0\subset W`$ we have $`d(\Lambda_0)\le|W|`$, so this gives $`|\Lambda\cap W|\le\exp(C(\log\log|W|)^2)`$ for large finite subgroups $`W`$, while Theorem 2 gives a power of $`\log|W|`$. If $`\Gamma`$ has bounded exponent $`q`$, then $`\log d(\Lambda_0)\ge c_q\log|\langle\Lambda_0\rangle|`$ if $`\Lambda_0`$ has at least two elements, because $`\Lambda_0`$ contains a quasi-independent set that generates $`\langle\Lambda_0\rangle`$, and such a set is a Sidon set with an absolute constant (see the remark in Section 4). So for these groups Theorem 2 gives $`\log d(\Lambda_0)\ge c(\Lambda)|\Lambda_0|^{1/2}`$ for all large finite $`\Lambda_0\subset\Lambda`$; it contains Proposition 16 and improves the estimate of the paper of 1984. For groups of unbounded exponent it does not contain Proposition 16: there $`d(\Lambda_0)`$ can be much smaller than $`|W|`$, or there is no finite subgroup $`W\ne\{0\}`$.
  - The duality of Step 1 of Proposition 2 (either $`\mathrm{Re}\,p`$ is dominated by a combination of characters with bounded coefficient sum, or a separation argument gives a measure with small coefficients), and the idea to replace such a combination by one with few characters, are in his proof of Proposition 16. So is the convolution with a positive function of integral 1 whose Fourier transform has a small support (Lemma 11 there); here it corresponds to the measure κ in Proposition 2. The comparison of volumes in Step 3 was not found in the sources read.
  - Theorem 4, (3) $`\Rightarrow`$ (1), attributed there to Pisier: $`\Lambda`$ is a Sidon set if there is $`\delta>0`$ such that each finite $`A\subset\Lambda`$ contains a dissociate subset with at least $`\delta|A|`$ elements. Lemma 3 is a special case. Corollary 6 there is Rider's theorem.
  - Proposition 2: in vector spaces over $`𝔽_p`$ Sidon sets without $`0`$ are finite unions of linearly independent sets. This is attributed there, as in Chapter 13 of the book of Graham and McGehee ("Characterizing Sidon sets in certain groups"), to M.-P. Malliavin-Brameret and P. Malliavin.
  - Proposition 14, together with Lemma 6 and Drury's theorem on finite unions of Sidon sets, which the text after Theorem 4 names: if $`\Lambda`$ has (S) and $`D`$ is dissociate, then $`\Lambda\cap D^r`$ is a Sidon set for every $`r`$ (for words of distinct letters, see [N], Section 8). This is the theorem of the paper of 1984, see the review below. The bound $`|\Lambda\cap[B]_r|\le K_r(\Lambda)|B|`$ in Section 1 is in substance a consequence of it.
* Sources of the criterion of Lemma 3 over $`𝔽_p`$:
  - M.-P. Malliavin-Brameret and P. Malliavin, *Caractérisation arithmétique d'une classe d'ensembles de Helson*, C. R. Acad. Sci. Paris Sér. A 264 (1967), 192–193. Not read; quoted from the sources named here and above.
  - G. Benke, *Arithmetic structure and lacunary Fourier series*, Proc. Amer. Math. Soc. 34 (1972), 128–132. If all elements of the group have the same prime order, linear growth in the finite subgroups is equivalent to the Sidon property; the proof starts from Horn's theorem on unions of independent sets and refers for comparison to the paper of 1967. One of the auditors read an excerpt with this corollary.
  - G. Pisier, *Arithmetic characterizations of Sidon sets*, Bull. Amer. Math. Soc. 8 (1983), 87–89. On p. 89 he writes that in this case "a positive answer (as well as a complete arithmetic characterization)" was given in the paper of 1967. Read by one of the auditors.
  - S. W. Drury, *Sur les ensembles de Sidon*, C. R. Acad. Sci. Paris Sér. A 271 (1970), 162–163. Not read.
  - M. Déchamps, *Sur les compacts associés aux ensembles lacunaires, les ensembles de Sidon et quelques problèmes ouverts*, Publ. Math. Orsay 84-01 (1984), exposé 7, Section 6: the Sidon sets $`\Lambda`$ of $`(ℤ/pℤ)^{(ℕ)}`$ are characterised by $`|\Lambda\cap W|\le K\dim W`$ for all finite subspaces $`W`$. Read by one of the auditors as text in the index of a search engine.
* For Theorem R: D. Rider, *Randomly continuous functions and Sidon sets*, Duke Math. J. 42 (1975), 759–764, and the paper of Drury just named. Only the bibliographic data were checked.
* C. C. Graham and O. C. McGehee, *Essays in commutative harmonic analysis*, Springer 1979, Chapter 13 ("Unsolved problems"), "Questions on subsets $`E`$ of the integer group": the tilde problem, "$`A(E)=C_0(E)`$ whenever $`A(E)=\tilde A(E)`$". Read as text in the index of a search engine. The book treats the algebras $`\tilde A(E)`$ in Chapter 12 ("Tilde Algebras", pp. 362–401); Section 12.2 there has the title "Subsets of Discrete Groups". Of this chapter only the abstract was available; so a solution of the tilde problem in a source that is not open cannot be excluded. L. T. Ramsey (see below) cites p. 369 of the book, in this chapter, for two open questions with the numbers (1) and (1′); from the context they are the tilde problem and the problem of Pigno and Saeki.
* A forerunner for compact subsets of $`ℝ`$: Y. Katznelson and C. McGehee, *Measures and pseudomeasures on compact subsets of the line*, Math. Scand. 23 (1968), 57–68. They ask for countable compact sets $`E\subsetℝ`$ whether $`A(E)=\tilde A(E)`$ implies that $`E`$ is a Helson set, and prove it if $`E`$ has finitely many accumulation points. In this paper $`\tilde A(E)`$ is defined by duality; the definition by uniform limits is in their paper *Some Banach algebras associated with quotients of* $`L^1(ℝ)`$, Indiana Univ. Math. J. 21 (1971), 419–436. One of the auditors read the paper of 1968 and the introduction of the paper of 1971.
* R. C. Blei, *Some thin sets in discrete abelian groups*, Trans. Amer. Math. Soc. 193 (1974), 55–65. Only the abstract was read. According to it, in every discrete abelian group $`\Gamma`$ the equality $`\tilde A(E)=A(E)`$ holds only for Sidon sets $`E`$ within the class of all $`E\subset\Gamma`$ such that $`(\Delta+E)\cap E`$ is finite for every finite $`\Delta\subset\Gamma`$ with $`0\notin\Delta`$. So Theorem 1 for sets of this class is due to Blei. According to the other part of the abstract $`E`$ is a Sidon set if all subsets of $`E`$ that belong to this class are Sidon sets. Together: if all subsets of $`\Lambda`$ have (T), then $`\Lambda`$ is a Sidon set, in every discrete abelian group. So the hereditary form of the tilde problem is also due to Blei. But it is not clear that (T) passes from a set to its subsets, and in Theorem 1 only $`\Lambda`$ itself is assumed to have (T). In the introduction, which the auditors read in part as text in the index of a search engine, the question of the tilde problem is asked for every discrete abelian group, with the definition of $`\tilde A(E)`$ used here, and called open.
* L. T. Ramsey, *Comparisons of Sidon and $`I_0`$ sets*, Colloq. Math. 70 (1996), 103–132, p. 108 (read in a manuscript of 23 May 1995 and, by one of the auditors, in the published version): "Whether $`A=\tilde A`$ sets are $`F_\sigma`$ in $`2^\Gamma`$ is not known. Equally unknown is the status of sets $`E`$ such that $`A(E)=B_0(E)`$." So the tilde problem was regarded as open in 1996. No later source that settles it was found, but the search was limited to open sources.
* S. Hartman, review Zbl 0565.43006 of J. Bourgain, *Some properties of sets satisfying* $`A(E)=B_0(E)`$, Bull. Soc. Math. Belg. Sér. B 36 (1984), 171–191 (zbMATH Open). According to the review the paper contains the estimate $`d(F)\ge\exp\exp c(\log|F|)^{1/2}`$ for finite subsets $`F`$, of sufficiently large cardinality, of sets with (S) if $`G`$ is of bounded order; it adds that according to the author the proof works also for $`G=𝕋`$. If $`\Gamma`$ has bounded exponent, Theorem 2 gives more, namely $`\log d(F)\ge c|F|^{1/2}`$; see the remark in Section 4. The paper itself was not available.
* A neighbouring result on the same groups: J. Bourgain, *A density condition for analyticity of the restriction algebra*, Lecture Notes in Math. 1267 (1987), 151–156. If $`G`$ is of bounded order, then $`A(\Lambda)`$ is analytic, or there is $`c>0`$ such that every finite $`A\subset\Lambda`$ with at least two elements contains a dissociate set with at least $`|A|^c`$ elements. It is quoted here from the review Zbl 0625.43006; the paper was not read.
* Used as well known: the minimax theorem of Sion, Hoeffding's inequality, Maurey's empirical method, the Brunn–Minkowski inequality.

There are no computations in the proofs.
