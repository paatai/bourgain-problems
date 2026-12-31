*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It proves necessary conditions for sets with A(Λ) = B_0(Λ) in every discrete abelian group: for every number L ≥ 1 there is K such that, for every finite subgroup W and every finite set X that is quasi-independent modulo W, at most (1/L) log |W| of the cosets x + W, x in X, contain K or more elements of the set (Corollary E1). Theorem E is a more general statement on "layered sets". For groups of bounded exponent the question of P034 is answered in `NOTE-BOUNDED-EXPONENT.md`, with the help of this result. For all other groups, in particular for sets of integers, the question stays open. Three other AI agents, who had no part in writing the text, audited it in a hostile way, each of them a part: Sections 0, 2 and 3 (`AUDIT-LAYERED-SETS-A.md`); Sections 4 and 5 (`AUDIT-LAYERED-SETS-B.md`); Sections 1, 6 and 7, the logic of the whole, the literature, and the use of Corollary E1 in `NOTE-BOUNDED-EXPONENT.md` (`AUDIT-LAYERED-SETS-C.md`). The verdicts are VALID (reports A and B) and VALID WITH MINOR FIXES (report C): no error and no gap in a statement or a proof. The findings concern credits and wording; they are corrected here. The critical steps have second derivations in the reports, written with knowledge of this text: the case of two sets in the counting theorem (Theorem 3.2) in all three reports, by methods that differ from the one here; the estimate of the coefficients in Section 5 in report B; and Corollary E1 for vector spaces over the field with two elements in report C, as a complete proof from Lemma 0.1 on. There is no independent (blind) reconstruction of the theorems. The text is not refereed, and no human has checked it. sha256 of the audited version: e98a6d052a84c3a6ddc6617f3e29879b70e8a76da3d4c1eba3c9dc12765bc164.*

*Added on 31 December 2026: the paper [`papers/p034-pigno-saeki-question-groups-of-bounded-exponent.pdf`](../../../../papers/p034-pigno-saeki-question-groups-of-bounded-exponent.pdf) contains Theorem E and Corollary E1 of this note with complete proofs (Sections 5 to 7 there), but not Corollaries E2 and E3. Four AI agents audited the paper (`AUDIT-PAPER-QUESTION-OF-PIGNO-AND-SAEKI-1.md` to `-4.md`). It is not refereed, and no human has checked it.*

# Layered sets with $`A(\Lambda)=B_0(\Lambda)`$

**Summary.** Let Λ be a set in the dual group Γ of a compact abelian group *G* such that every Fourier–Stieltjes transform $`\hat\mu\in c_0(\Gamma)`$ coincides on Λ with the transform of an integrable function: $`A(\Lambda)=B_0(\Lambda)`$. We call this property (S). Pigno and Saeki asked whether every set with (S) is a Sidon set. We prove a necessary condition for (S), for arbitrary Γ. Suppose that Λ contains finite sets $`x+H_x`$, *x* ∈ *X*, where the elements *x* are quasi-independent modulo a subgroup Γ₁ and the fibres $`H_x\subset\Gamma_1`$ are arbitrary and may differ from *x* to *x* (a "layered" set). If all fibres have at least $`K(\Lambda,L)`$ elements, then more than $`e^{L|X|}`$ points of *G* are needed to norm, up to a factor 2, the trigonometric polynomials with spectrum in $`\bigcup H_x`$ (Theorem E). It follows that for every finite subgroup *W* and every finite set *X* that is quasi-independent modulo *W* at most $`\frac1L\log|W|`$ of the cosets $`x+W`$, *x* ∈ *X*, contain $`K(\Lambda,L)`$ or more elements of Λ (Corollary E1). The main tool is an estimate of the number of solutions of linear equations in finite sets which have no short relations, apart from those that come from a common order of their elements, and of which no two overlap much after a translation and a possible change of sign (Theorem 3.2). The proofs of these statements are complete. In particular two facts on sets with (S) are proved here: a quantitative form of (S), which goes back to Bourgain (Lemma 0.1), and the fact that Λ contains no sum of two large sets (Lemma 4.3).

This is a continuation of the note `NOTE-SETS-WITH-PROPERTY-S.md` (in the same folder), which is quoted as [N]; the letter of the theorem continues those of [N]. The proofs of Theorem E and Corollaries E1 and E2 do not depend on [N].

## 0. Conventions and tools

*G* is a compact abelian group (Hausdorff, not necessarily metrizable) with dual Γ (written additively), *dg* is the normalised Haar measure, $`\hat\nu(\gamma)=\int\overline\gamma\,d\nu`$, and $`𝕋=\{|z|=1\}`$. The elements of Γ are regarded as functions on *G*; so $`(\gamma+\gamma')(g)=\gamma(g)\gamma'(g)`$, $`(-\gamma)(g)=\overline{\gamma(g)}`$, and $`0\in\Gamma`$ is the constant function 1. $`C_F`$ is the space of trigonometric polynomials with spectrum in the finite set $`F\subset\Gamma`$, with the supremum norm. For $`u\inℂ`$ put $`u^{(1)}=u`$, $`u^{(-1)}=\bar u`$, and $`\psi(u)=u/\max(1,|u|)`$; so $`|\psi|\le1`$ and $`\psi(\zeta u)=\zeta\psi(u)`$ for $`|\zeta|=1`$. $`\log`$ is the natural logarithm, $`\mathrm i`$ is the imaginary unit, and $`ℙ`$, $`𝔼`$ denote probability and expectation. The number of elements of a finite set *F* is $`|F|`$.

$`\Lambda\subset\Gamma`$ has property **(S)** if for every complex regular Borel measure μ on *G* with $`\hat\mu\in c_0(\Gamma)`$ there is $`f\in L^1(G)`$ with $`\hat f=\hat\mu`$ on Λ. Λ is a **Sidon set** if there is a constant *C* with $`\sum|a_\gamma|\le C\|\sum a_\gamma\gamma\|_\infty`$ for all finite sums over Λ.

**Quasi-independence.** If $`\Gamma_1\subset\Gamma`$ is a subgroup, a finite set $`X\subset\Gamma`$ is called *quasi-independent modulo* $`\Gamma_1`$ if $`\sum_{x\in X}n_xx\in\Gamma_1`$, $`n\in\{-1,0,1\}^X`$, implies $`n=0`$. Then the elements of *X* are pairwise distinct modulo Γ₁. For $`\Gamma_1=\{0\}`$ we say *quasi-independent*; an infinite set is quasi-independent if its finite subsets are. Let $`\Gamma_1^\perp=\{g\in G:\gamma(g)=1\text{ for all }\gamma\in\Gamma_1\}`$; then $`(\Gamma_1^\perp)^\perp=\Gamma_1`$, and $`\Gamma/\Gamma_1`$ is the dual of the compact group $`\Gamma_1^\perp`$. For $`n\inℤ^X`$ let $`|n|=\sum_x|n_x|`$.

**Norming number.** For a finite set $`F\subset\Gamma`$ let $`n(F)`$ be the minimum of $`\log|𝒩|`$ over all finite nonempty $`𝒩\subset G`$ with
```math
\|q\|_\infty\le2\max_{g\in𝒩}|q(g)|\qquad(q\in C_F).\qquad(0.1)
```
Clearly $`n(F')\le n(F)`$ for $`F'\subset F`$. If *F* is contained in a finite subgroup $`W\subset\Gamma`$, then $`n(F)\le\log|W|`$, because the elements of $`C_F`$ are constant on the cosets of $`W^\perp`$, and $`G/W^\perp`$ has $`|W|`$ elements. In general $`n(F)\le2|F|\log5`$: take a $`\frac12`$-net of the unit sphere of $`C_F`$ with at most $`5^{2|F|}`$ elements, and for each *q* in the net a point where $`|q|=1`$.

The number $`n(F)`$ is a variant of a classical quantity, the *arithmetical diameter*. Let $`d(F)`$ be the smallest *N* such that $`C_F`$ is isomorphic, up to a factor 2, to a subspace of $`\ell_\infty^N`$. Evaluation at the points of $`𝒩`$ shows $`\log d(F)\le n(F)`$. What is known about $`d(F)`$ for Sidon sets and for sets with (S) is in Section 7, item [B].

**Three elementary facts.**

* If $`B\subset\Gamma`$ is finite and quasi-independent modulo Γ₁, then
```math
\sum_{n\in\{-1,0,1\}^B,\ \sum n_bb\,\in\,\chi+\Gamma_1}2^{-|n|}\le1\qquad(\chi\in\Gamma).\qquad(0.2)
```
Indeed, on the compact group $`\Gamma_1^\perp`$ the function $`\prod_{b\in B}(1+\mathrm{Re}\,b)\ge0`$ has integral 1, and the left side of (0.2) is its Fourier coefficient at the restriction of χ to $`\Gamma_1^\perp`$.
* If $`\zeta_1,\dots,\zeta_n`$ are independent and uniformly distributed on 𝕋 and $`|u_i|=1`$, then
```math
ℙ\Bigl(\Bigl|\sum_iu_i\zeta_i\Bigr|\ge s\Bigr)\le4e^{-s^2/(2n)}\qquad(s\ge0).\qquad(0.3)
```
Indeed, $`𝔼 e^{\lambda\,\mathrm{Re}\,\zeta_1}=\sum_k(\lambda/2)^{2k}/(k!)^2\le e^{\lambda^2/4}`$, and so $`ℙ(\mathrm{Re}(\mathrm i^l\sum_ju_j\zeta_j)\ge s/\sqrt2)\le e^{-s^2/(2n)}`$ for $`l=0,1,2,3`$ (take $`\lambda=\sqrt2\,s/n`$).
* For $`s\ge0`$
```math
\min(s,s^2)\ge s^2-s^4/4 .\qquad(0.4)
```
For $`s\ge1`$ the function $`s-s^2+s^4/4`$ has the derivative $`(s-1)(s^2+s-1)\ge0`$ and the value $`\frac14`$ at $`s=1`$.

**Lemma 0.1 (quantitative form of (S)).** Let $`\Lambda\subset\Gamma`$ have (S). For every $`c>0`$ there are $`\delta\in(0,1)`$ and a finite set $`\Phi\subset\Lambda`$ such that
```math
\Bigl|\int p\,d\nu\Bigr|\le c\,\|p\|_\infty\qquad(0.5)
```
for every trigonometric polynomial *p* with spectrum in $`\Lambda\setminus\Phi`$ and every probability measure ν on *G* with $`|\hat\nu(\chi)|\le\delta`$ for all $`\chi\in\Gamma\setminus\{0\}`$.

This is a version of Lemma 6 in Bourgain's preprint [B]; it is Lemma 1 of [N]. We repeat the proof.

*Proof.* Suppose that the assertion fails for some *c*. Then $`c<1`$, since $`|\int p\,d\nu|\le\|p\|_\infty`$, and for all $`\delta\in(0,1)`$ and all finite $`\Phi\subset\Lambda`$ there are a finite set $`F\subset\Lambda\setminus\Phi`$, $`p\in C_F`$ with $`\|p\|_\infty\le1`$ and a probability measure ν with $`|\hat\nu|\le\delta`$ on $`\Gamma\setminus\{0\}`$ and $`|\int p\,d\nu|>c`$. We may replace ν by a trigonometric polynomial. To see this we use that for every finite set $`E\subset\Gamma`$ and every $`\varepsilon>0`$ there is a trigonometric polynomial $`k\ge0`$ with $`\int k\,dg=1`$, $`0\le\hat k\le1`$ and $`\hat k\ge1-\varepsilon`$ on *E*: the group generated by *E* is a finitely generated abelian group, so it contains a finite nonempty set *H* with $`|H\cap(H+\gamma)|\ge(1-\varepsilon)|H|`$ for all $`\gamma\in E`$, and $`k=|H|^{-1}|\sum_{\chi\in H}\chi|^2`$ has the coefficients $`\hat k(\gamma)=|H\cap(H+\gamma)|/|H|`$. With $`E=-F`$ and small ε we get $`|\int p\,d(\nu*k)|>c`$, and $`|(\nu*k)^\wedge|\le|\hat\nu|`$. So, after multiplying *p* by a unimodular constant, we have found: a trigonometric polynomial $`u\ge0`$ with $`\int u\,dg=1`$, $`|\hat u|\le\delta`$ on $`\Gamma\setminus\{0\}`$ and $`\int pu\,dg>c`$.

We construct inductively trigonometric polynomials $`U_J\ge0`$ $`(J\ge0)`$, $`U_0=1`$, pairwise disjoint finite sets $`F_J\subset\Lambda`$ and $`p_J\in C_{F_J}`$ with $`\|p_J\|_\infty\le1`$ $`(J\ge1)`$. Let $`U_0,\dots,U_J`$ and $`F_i,p_i`$ $`(1\le i\le J)`$ be given, with $`\int U_J\,dg\ge\frac78`$. Put
```math
\delta_{J+1}=\frac{c\,2^{-J-4}}{\|\hat U_J\|_{\ell^1}\,m_J},\qquad m_J=\max\bigl(\{1\}\cup\{1+\|\hat p_i\|_{\ell^1}:1\le i\le J\}\bigr),\qquad\Phi_{J+1}=F_1\cup\dots\cup F_J .
```
As $`\|\hat U_J\|_{\ell^1}\ge\hat U_J(0)\ge\frac78`$, we have $`\delta_{J+1}\in(0,1)`$. Choose $`F_{J+1},p,u`$ as above for $`\delta_{J+1},\Phi_{J+1}`$. For $`t\in G`$ let $`p_t(g)=p(g-t)`$ and $`u_t(g)=u(g-t)`$. Then
```math
\int_G\Bigl(\int_GU_Jp_tu_t\,dg\Bigr)dt=\int U_J\,dg\cdot\int pu\,dg>c\int U_J\,dg ,
```
so there is *t* with $`\mathrm{Re}\int U_Jp_tu_t\,dg\ge c\int U_J\,dg`$. Put $`U_{J+1}=U_Ju_t`$ and $`p_{J+1}=p_t\in C_{F_{J+1}}`$. Since $`\hat u_t(0)=1`$ and $`|\hat u_t|=|\hat u|`$, we have for all $`\chi\in\Gamma`$
```math
\bigl|\hat U_{J+1}(\chi)-\hat U_J(\chi)\bigr|=\Bigl|\sum_{\chi'\ne\chi}\hat U_J(\chi')\,\hat u_t(\chi-\chi')\Bigr|\le\delta_{J+1}\|\hat U_J\|_{\ell^1}=\frac{c\,2^{-J-4}}{m_J} .\qquad(0.6)
```
For $`\chi=0`$ this gives $`|\hat U_{J+1}(0)-1|\le\sum_{i\ge0}c\,2^{-i-4}=\frac c8`$; so $`\int U_{J+1}\,dg\in[\frac78,\frac98]`$, and the construction can be continued.

By (0.6) $`\hat U_J`$ converges uniformly on Γ. The $`\hat U_J`$ have finite supports, so the limit is in $`c_0(\Gamma)`$. Let $`\mu\ge0`$ be a weak* cluster point of the measures $`U_J\,dg`$. Then $`\hat\mu=\lim\hat U_J\in c_0(\Gamma)`$. For $`j\ge1`$ we have $`\mathrm{Re}\int p_jU_j\,dg\ge c\int U_{j-1}\,dg\ge\frac c2`$. For $`J\ge j`$ we have $`\|\hat p_j\|_{\ell^1}\le m_J`$, and (0.6) gives
```math
\Bigl|\int p_jU_{J+1}\,dg-\int p_jU_J\,dg\Bigr|=\Bigl|\sum_{\gamma\in F_j}\hat p_j(\gamma)\bigl(\hat U_{J+1}(-\gamma)-\hat U_J(-\gamma)\bigr)\Bigr|\le c\,2^{-J-4} .
```
Therefore $`|\int p_j\,d\mu|\ge\frac c2-\frac c8>\frac c4`$ for all $`j\ge1`$.

The measure $`\tilde\mu(E)=\mu(-E)`$ has the transform $`\gamma\mapsto\hat\mu(-\gamma)=\int\gamma\,d\mu`$, which is in $`c_0(\Gamma)`$. By (S) there is $`f\in L^1(G)`$ with $`\hat f(\gamma)=\int\gamma\,d\mu`$ for all $`\gamma\in\Lambda`$. As $`F_j\subset\Lambda`$, $`\int p_j\,d\mu=\sum_\gamma\hat p_j(\gamma)\hat f(\gamma)=\int f(g)p_j(-g)\,dg`$. Let *h* be a trigonometric polynomial with $`\|f-h\|_1<c/8`$. The sets *F*ⱼ are pairwise disjoint; so for large *j* the spectrum of *h* does not meet *F*ⱼ, $`\int h(g)p_j(-g)\,dg=\sum_\gamma\hat p_j(\gamma)\hat h(\gamma)=0`$ and $`|\int p_j\,d\mu|\le\|f-h\|_1<c/8`$. This is a contradiction. □

## 1. Results

**Theorem E.** Let $`\Lambda\subset\Gamma`$ have property (S). For every real number $`L\ge1`$ there is an integer $`K\ge1`$ with the following property; we write $`K(\Lambda,L)`$ for the smallest one. Let $`\Gamma_1\subset\Gamma`$ be a subgroup, let $`X\subset\Gamma`$ be finite, nonempty and quasi-independent modulo Γ₁, and for every *x* ∈ *X* let $`H_x\subset\Gamma_1`$ be a finite set with
```math
|H_x|\ge K,\qquad x+H_x\subset\Lambda .
```
Then $`n\bigl(\bigcup_{x\in X}H_x\bigr)>L|X|`$.

There is no condition on the structure of the fibres *H*ₓ, and they may be different for different *x*. (The theorem is empty if $`|\Gamma_1|<K`$. If *X* has only one element, it is trivial for $`K>e^L`$, since $`n(H)\ge\log|H|`$.) The number $`K(\Lambda,L)`$ depends only on Λ and *L*, and not on Γ₁, *X* and the *H*ₓ.

**Corollary E1.** Let Λ have (S), $`L\ge1`$, $`K=K(\Lambda,L)`$. If $`W\subset\Gamma`$ is a finite subgroup and $`X\subset\Gamma`$ is finite and quasi-independent modulo *W*, then
```math
|\{x\in X:|\Lambda\cap(x+W)|\ge K\}|\le\tfrac1L\log|W| .
```

*Proof.* Let *X*₀ be the set on the left. If it is empty, there is nothing to prove. Otherwise let $`H_x=(\Lambda-x)\cap W`$ for $`x\in X_0`$; this is a finite subset of *W* with $`|H_x|=|\Lambda\cap(x+W)|\ge K`$ and $`x+H_x\subset\Lambda`$. As a subset of *X*, *X*₀ is quasi-independent modulo *W*. So Theorem E with $`\Gamma_1=W`$ and with *X*₀ in place of *X* gives $`L|X_0|<n(\bigcup_{x\in X_0}H_x)\le\log|W|`$, the last inequality by the remark after (0.1). □

If Γ is torsion-free, for example $`\Gamma=ℤ`$, then $`\{0\}`$ is the only finite subgroup, and Corollary E1 says nothing. Theorem E still has a content. Let $`\Gamma=ℤ`$, $`\Gamma_1=Nℤ`$ and $`H_x\subset\{N,2N,\dots,MN\}`$. By Bernstein's inequality $`8M`$ points norm the polynomials with spectrum in $`\{N,2N,\dots,MN\}`$ up to the factor 2. So, if Λ has (S) and *X* is quasi-independent modulo $`Nℤ`$, fewer than $`\frac1L\log(8M)`$ of the sets $`x+\{N,2N,\dots,MN\}`$, *x* ∈ *X*, contain $`K(\Lambda,L)`$ or more elements of Λ. (Added on 30 December 2026: a form of Corollary E1 for translates of an arbitrary finite set *A* that is not much smaller than *A* + *A*, for example of an interval of integers, is Theorem 1 in `NOTE-SETS-OF-SMALL-DOUBLING.md`.)

**Corollary E2 (Cantor group).** Let $`G=\{1,-1\}^{ℕ}`$, so $`\Gamma=𝔽_2^{(ℕ)}`$, and let $`\Lambda\subset\Gamma`$ have (S). For every $`\varepsilon>0`$ there is *K* such that every finite subspace $`W\subset\Gamma`$ is contained in a subspace $`W''`$ with $`\dim W''\le(1+\varepsilon)\dim W`$ and
```math
|\Lambda\cap(y+W)|\le K\qquad\text{for all }y\in\Gamma\setminus W''.
```

*Proof.* In Γ "quasi-independent modulo *W*" means "linearly independent modulo *W*". Let $`L=1/\varepsilon`$ (we may assume $`\varepsilon\le1`$), $`K=K(\Lambda,L)`$, and consider the finite sets $`X\subset\Gamma`$ which are linearly independent modulo *W* and consist of elements *y* with $`|\Lambda\cap(y+W)|\ge K`$. By Corollary E1 they have at most $`\varepsilon\log|W|\le\varepsilon\dim W`$ elements; let *X* be one with the largest number of elements. Then $`W''=W+\mathrm{span}\,X`$ has the required properties: an element $`y\notin W''`$ with $`|\Lambda\cap(y+W)|\ge K`$ could be added to *X*. □

**Corollary E3 (sets $`\bigcup(E_n+W_n)`$).** Let $`W_1,W_2,\dots`$ be finite subgroups of Γ, let Γ₁ be the subgroup generated by them, and let $`E_1,E_2,\dots`$ be pairwise disjoint finite nonempty sets such that every finite subset of $`\bigcup E_n`$ is quasi-independent modulo Γ₁. Suppose that $`|E_n|\ge c\log|W_n|`$ for all *n* with some $`c>0`$. Let $`\Lambda\subset\bigcup_n(E_n+W_n)`$ be a set whose fibres in the *n*-th block are comparable:
```math
k_n\le|\Lambda\cap(x+W_n)|\le C_0k_n\qquad(x\in E_n)
```
with integers $`k_n\ge0`$ and a constant *C*₀. Then the following are equivalent: Λ has (S); Λ is a Sidon set; $`\sup k_n<\infty`$.

*Proof.* The following facts are well known (see [N], Section 7 and Theorem B with $`r=1`$): Sidon sets have (S), quasi-independent sets are Sidon sets, and finite unions of Sidon sets are Sidon sets (Drury). We may assume $`\Lambda\ne\emptyset`$. Let Λ have (S), let $`L=\max(1,2/c)`$ and $`K=K(\Lambda,L)`$. Each *E*ₙ is quasi-independent modulo *W*ₙ, since $`W_n\subset\Gamma_1`$. If $`k_n\ge K`$ and $`|W_n|>1`$, then Corollary E1 with $`X=E_n`$, $`W=W_n`$ gives $`|E_n|\le\frac1L\log|W_n|\le\frac c2\log|W_n|<c\log|W_n|`$, a contradiction. If $`|W_n|=1`$, then $`k_n\le1`$. Hence $`k_n<\max(2,K)`$ for all *n*. If $`k=\sup k_n<\infty`$, then Λ is the union of at most *C*₀*k* sets which have at most one element in every coset $`x+\Gamma_1`$, $`x\in\bigcup E_n`$. (For $`x\in E_n`$ all elements of $`\Lambda\cap(x+\Gamma_1)`$ are in $`x+W_n`$, because the elements of $`\bigcup E_n`$ are distinct modulo Γ₁.) A set $`\{x+h_x\}`$, $`h_x\in\Gamma_1`$, with at most one element in each coset $`x+\Gamma_1`$, $`x\in\bigcup E_n`$, is quasi-independent (if $`\sum n_x(x+h_x)=0`$, then $`\sum n_xx\in\Gamma_1`$), hence a Sidon set. So Λ is a Sidon set, and Sidon sets have (S). □

*Example.* Let *W*ₙ have order $`2^n`$ and $`|E_n|=n`$ (so $`|E_n|\ge\log|W_n|`$), with the other hypotheses of E3, and let $`\Lambda\cap(x+W_n)`$, $`x\in E_n`$, be arbitrary sets with exactly *k*ₙ elements. If $`k_n\to\infty`$, however slowly, then (S) fails. The position of the *k*ₙ elements in the cosets plays no role.

*Plan of the proof of Theorem E.* Suppose that the conclusion fails for a layered set with very large fibres. In Section 2 every fibre is replaced by a translate of a subset with *d* elements that has no relations with small integer coefficients, apart from those which come from a common order *q* of its elements. If the fibres *H*ₓ, *x* ∈ *X*, were pairwise "different" in the sense that translates of *H*ₓ and of $`\pm H_{x'}`$ have few common elements, then the functions $`S_x=d^{-1/2}\sum_{h\in H_x}\varepsilon_{xh}h`$ would be almost independent in the sense of moments; this is the counting theorem of Section 3 and Lemma 4.1. Large overlaps can be avoided, because otherwise Λ would contain a sum of two large sets, and this is impossible by Lemma 4.3. Then the products $`\prod_x(1+\frac12\mathrm{Re}(t_x\,x\,\psi(S_x)))`$, $`|t_x|=1`$, are densities of probability measures with small coefficients, and for some *t* the polynomial $`\sum_{x,h}t_x\varepsilon_{xh}(x+h)`$ has an integral of modulus at least $`c_0\sqrt d\,|X|`$ against the measure with the same *t*, where $`c_0>0`$ is an absolute constant. As few points are enough to norm $`C_F`$, $`F=\bigcup H_x`$, the norms of these polynomials are at most $`C\sqrt d\,|X|`$ for suitable $`\varepsilon_{xh}`$, where *C* depends only on *L*. This contradicts Lemma 0.1 (Section 5).

## 2. Free sets

Let $`m\ge2`$ be an integer. A finite set $`H\subset\Gamma`$ is called *$`m`$-free of type* $`q`$, where $`q\in\{2,\dots,m\}\cup\{\infty\}`$, if

* (F1) $`\sum_{h\in H}c_hh=0`$ with integers $`|c_h|\le m`$ implies $`q\mid c_h`$ for all *h* (for $`q=\infty`$ this means $`c_h=0`$),
* (F2) if $`q<\infty`$, then $`qh=0`$ for all $`h\in H`$.

We write $`q\mid c`$ in this sense also for $`q=\infty`$, i.e. $`\infty\mid c`$ means $`c=0`$. For $`\Gamma=𝔽_2^{(ℕ)}`$ the *m*-free sets are the linearly independent sets, $`q=2`$. An *m*-free set is quasi-independent, since $`q\nmid\pm1`$. Applying (F1) to one element we see: if $`H\ne\emptyset`$ is *m*-free of type *q*, then $`0\notin H`$, and every $`h\in H`$ has order exactly *q* if $`q<\infty`$, and order greater than *m* if $`q=\infty`$. So the type is determined by *H*, and nonempty subsets of *H* are *m*-free of the same type.

**Lemma 2.1.** For $`m\ge2`$, $`d\ge1`$ there is $`K_0(m,d)`$ such that every finite $`H\subset\Gamma`$ with $`|H|\ge K_0(m,d)`$ contains a subset *H*′ with $`|H'|=d`$ and an element $`v\in H`$ such that $`H'-v`$ is *m*-free.

*Proof.* We construct sets $`H=H_0\supset H_1\supset\dots`$, elements $`v_i\in H`$ and $`q_i\in\{1,\dots,m\}\cup\{\infty\}`$ such that $`q_i(h-v_i)=0`$ for $`h\in H_i`$ if $`q_i<\infty`$. Start with any $`v_0\in H`$ and $`q_0=\infty`$. Let $`H_i,v_i,q_i`$ be given. If there is $`c\in\{1,\dots,m\}`$ with $`q_i\nmid c`$ such that the map $`h\mapsto c(h-v_i)`$ has on *H*ᵢ a fibre with more than $`|H_i|^{1/2}`$ elements, let $`H_{i+1}`$ be this fibre, $`v_{i+1}\in H_{i+1}`$, and $`q_{i+1}=c`$ if $`q_i=\infty`$, $`q_{i+1}=\gcd(c,q_i)`$ if $`q_i<\infty`$. For $`h\in H_{i+1}`$ we have $`c(h-v_{i+1})=0`$, and $`q_i(h-v_{i+1})=q_i(h-v_i)-q_i(v_{i+1}-v_i)=0`$ if $`q_i<\infty`$; hence $`q_{i+1}(h-v_{i+1})=0`$. If $`q_i<\infty`$, then $`q_{i+1}`$ is a proper divisor of *q*ᵢ. If $`q_i=1`$, there is no further step. So the construction stops after at most $`t=2+\lfloor\log_2m\rfloor`$ steps, with a set $`H^*=H_i`$, $`v=v_i`$, $`q=q_i`$ such that $`|H^*|\ge|H|^{2^{-t}}`$ (each step replaces a set with *n* elements by one with more than $`n^{1/2}`$ elements) and

(2.1) for each $`c\in\{1,\dots,m\}`$ with $`q\nmid c`$ every fibre of $`h\mapsto c(h-v)`$ on $`H^*`$ has at most $`|H^*|^{1/2}`$ elements.

Let $`|H|`$ be so large that $`|H|^{2^{-t}}>(m(2m+1)^d)^2`$. Then $`|H^*|>1`$, so $`q\ne1`$. Choose successively $`h_1,\dots,h_d\in H^*`$ such that, with $`g_j=h_j-v`$,
```math
cg_i\ne\sum_{j< i}c_jg_j\qquad\text{for all }c\in\{1,\dots,m\},\ q\nmid c,\text{ and all integers }|c_j|\le m .
```
This is possible: for each of the at most $`m(2m+1)^{d}`$ choices of $`c,(c_j)`$ at most $`|H^*|^{1/2}`$ elements are forbidden by (2.1), and $`m(2m+1)^d|H^*|^{1/2}<|H^*|`$. The case $`c=1`$ shows that $`h_1,\dots,h_d`$ are distinct. (F2) holds for $`H'-v=\{g_1,\dots,g_d\}`$. If (F1) fails, let $`\sum_jc_jg_j=0`$, $`|c_j|\le m`$, and let *i* be the largest index with $`q\nmid c_i`$. The terms with $`j>i`$ vanish, so $`|c_i|g_i=\sum_{j<i}(\mp c_j)g_j`$, which was excluded. □

**Lemma 2.2.** Let $`m\ge2`$, let *H* be *m*-free of type *q*, $`|H|=d\ge1`$, $`\varepsilon_h\in𝕋`$ and $`S=d^{-1/2}\sum_{h\in H}\varepsilon_hh`$.

(a) $`\int_Ge^{|S|^2/8}dg\le5`$; hence $`\int|S|^{2k}\le5\cdot8^kk!`$ for $`k=0,1,2,\dots`$. This holds for every quasi-independent set *H* with *d* elements.

(b) $`\int|S|^2=1`$, $`\int|S|^4\le3`$ and $`\int\min(|S|,|S|^2)\ge\frac14`$.

(c) If *c* is an integer, $`|c|\le m`$, $`q\nmid c`$, then the elements $`ch`$ $`(h\in H)`$ are pairwise distinct and form a quasi-independent set.

*Proof.* (a) For $`\lambda\ge0`$ and $`|t|\le1`$ we have $`e^{\lambda t}\le\cosh\lambda+t\sinh\lambda`$ by convexity. So for $`|u_h|=1`$
```math
\int\exp\Bigl(\lambda\,\mathrm{Re}\sum_hu_hh\Bigr)dg\le(\cosh\lambda)^d\int\prod_h\bigl(1+\tanh\lambda\ \mathrm{Re}(u_hh)\bigr)dg=(\cosh\lambda)^d\le e^{\lambda^2d/2},
```
because *H* is quasi-independent. With $`\lambda=s/\sqrt d`$ this gives $`ℙ(\mathrm{Re}(\zeta S)\ge s)\le e^{-s^2/2}`$ for $`|\zeta|=1`$, $`s\ge0`$. If $`|S|\ge s`$ then $`\mathrm{Re}(\mathrm i^kS)\ge s/\sqrt2`$ for some $`k\in\{0,1,2,3\}`$, so $`ℙ(|S|\ge s)\le4e^{-s^2/4}`$, and
```math
\int e^{|S|^2/8}=1+\int_0^\infty\tfrac s4e^{s^2/8}ℙ(|S|\ge s)\,ds\le1+\int_0^\infty se^{-s^2/8}ds=5 .
```
(b) $`\int|S|^2=1`$ since the *h* are distinct. $`\int|S|^4`$ is at most $`d^{-2}`$ times the number of $`(h_1,\dots,h_4)\in H^4`$ with $`h_1+h_2-h_3-h_4=0`$. For such a quadruple the sum of the signs over the positions which carry the same element *h* is in $`\{-2,\dots,2\}`$, and by (F1) (note $`m\ge2`$) it is divisible by *q*. So no element occurs at exactly one position. Then no element occurs at exactly three positions (the fourth would be single), and the four positions can be paired in such a way that paired positions carry the same element. There are three pairings, so the number is at most $`3d^2`$. Hence $`\int\min(|S|,|S|^2)\ge1-\frac34=\frac14`$ by (0.4).
(c) If $`ch=ch'`$, $`h\ne h'`$, then $`ch-ch'=0`$ and $`q\mid c`$ by (F1). If $`\sum_hn_hch=0`$, $`n_h\in\{-1,0,1\}`$, then $`q\mid n_hc`$ by (F1), so $`n_h=0`$. □

## 3. A counting theorem

For finite sets $`H,H'\subset\Gamma`$ let
```math
\mathrm{ov}(H,H')=\max_{v\in\Gamma,\ s=\pm1}|(H+v)\cap sH'| ,
```
the largest *overlap* of a translate of *H* with *H*′ or −*H*′. It is symmetric in $`H,H'`$ and does not change if *H* or *H*′ is translated.

Let *I* be a finite set and let *H*ₓ $`(x\in I)`$ be *m*-free sets with $`|H_x|=d`$; let *q*ₓ be the type of *H*ₓ. A *system* $`\Sigma=(B,x,c)`$ consists of a finite nonempty set *B* and of maps $`b\mapsto x(b)\in I`$, $`b\mapsto c_b\inℤ`$, such that $`|c_b|\le m`$ and $`q_{x(b)}\nmid c_b`$. For $`u\in\Gamma`$ let $`r_\Sigma(u)`$ be the number of families $`(h_b)_{b\in B}`$ with
```math
h_b\in H_{x(b)},\qquad h_b\ne h_{b'}\text{ if }b\ne b',\ x(b)=x(b'),\qquad\sum_{b\in B}c_bh_b=u .
```
$`C(a)`$ denotes constants depending only on *a*, which may change from line to line.

**Lemma 3.1.** Let Σ be a system with $`|B|=a`$. (i) $`r_\Sigma(u)\le C(a)\,d^{a/2}`$ for all $`u\in\Gamma`$. (ii) If all $`x(b)`$ are equal and all $`c_b=\pm1`$, then $`r_\Sigma(u)\le a!`$ for all *u*.

*Proof.* (i) Let $`T_b=\sum_{h\in H_{x(b)}}(c_bh)`$, a trigonometric polynomial. Then $`r_\Sigma(u)\le\int\bar u\prod_bT_b\,dg\le\prod_b\|T_b\|_{L^a}`$, and $`\|T_b\|_{L^a}\le C(a)d^{1/2}`$ by Lemma 2.2 (c) and (a).
(ii) Let *x* be the common value of the $`x(b)`$, let $`H=H_x`$, $`q=q_x`$, and let $`(h_b)`$ and $`(h'_b)`$ be two solutions. The functions $`n=\sum_bc_b𝟏_{\{h_b\}}`$ and $`n'=\sum_bc_b𝟏_{\{h'_b\}}`$ on *H* have values in $`\{-1,0,1\}`$ and $`\sum_h(n_h-n'_h)h=0`$. Since $`|n_h-n'_h|\le2\le m`$, (F1) gives $`q\mid n_h-n'_h`$; as $`q\nmid\pm1`$, $`n_h\ne0`$ if and only if $`n'_h\neq0`$. Hence $`\{h_b\}=\{h'_b\}`$. □

**Theorem 3.2.** For $`a\ge2`$ and $`\eta\in(0,1)`$ there are $`\theta=\theta(a,\eta)\in(0,1)`$ and $`d_0=d_0(a,\eta)`$ with the following property. Let $`m\ge m(a):=2^aa+2`$, $`d\ge d_0`$, let *H*ₓ $`(x\in I)`$ be *m*-free sets with $`|H_x|=d`$ and $`\mathrm{ov}(H_x,H_{x'})<\theta d`$ for all $`x\ne x'`$ in *I*. Then every system $`\Sigma=(B,x,c)`$ with $`|B|=a`$, with $`c_b=\pm1`$ for all *b* and with at least two different values $`x(b)`$ satisfies
```math
r_\Sigma(u)\le\eta\,d^{a/2}\qquad(u\in\Gamma).
```
The numbers θ and *d*₀ depend only on *a* and η, not on Γ, *m*, *I* or the types.

(The hypothesis $`c_b=\pm1`$ cannot be dropped: if $`m\ge2`$ and $`A\subsetℤ`$ is $`2m`$-free of type ∞ with *d* elements, then *A* and $`B=\{2h:h\in A\}`$ are *m*-free and $`\mathrm{ov}(A,B)=1`$, but the equation $`2h-g=0`$ has *d* solutions $`h\in A`$, $`g\in B`$.)

The proof is by induction on the number *s* of different values $`x(b)`$. For $`2\le s\le a`$ and $`\eta\in(0,1)`$ let $`T(s,a,\eta)`$ be the following assertion: *there are $`\theta_s(a,\eta)\in(0,1)`$ and $`d_s(a,\eta)\ge1`$ such that $`r_\Sigma(u)\le\eta d^{a/2}`$ for all $`m\ge2^sa+2`$, all $`d\ge d_s(a,\eta)`$, all finite families of $`m`$-free sets $`H_x`$ $`(x\in I)`$ with $`|H_x|=d`$ and $`\mathrm{ov}(H_x,H_{x'})<\theta_s(a,\eta)d`$ for $`x\ne x'`$, all systems Σ with $`|B|=a`$, with all $`c_b=\pm1`$ and with exactly $`s`$ different values $`x(b)`$, and all $`u\in\Gamma`$.* The theorem follows from $`T(2,a,\eta),\dots,T(a,a,\eta)`$ with $`\theta=\min_s\theta_s(a,\eta)`$ and $`d_0=\max_sd_s(a,\eta)`$. In 3.1 and 3.2 we prove $`T(2,a,\eta)`$ for all $`a\ge2`$; this is the essential case. In 3.3 we prove $`T(s,a,\eta)`$ for $`s\ge3`$, using $`T(s',p,\eta')`$ for $`s'<s`$.

### 3.1 Two sets with different numbers of slots

Let $`s=2`$ and let the two values $`x_1,x_2`$ be taken by *k* and by *l* elements *b*, $`k<l`$, $`k+l=a`$. If the $`h_b`$ with $`x(b)=x_1`$ are fixed, there are at most $`l!`$ choices for the others by Lemma 3.1 (ii). So $`r_\Sigma(u)\le l!\,d^k\le a!\,d^{-1/2}d^{a/2}`$, which is at most $`\eta d^{a/2}`$ if $`d\ge(a!/\eta)^2`$.

### 3.2 Two sets with equal numbers of slots

Let $`s=2`$, $`a=2k`$, and write $`H=H_{x_1}`$, $`H'=H_{x_2}`$, $`q'=q_{x_2}`$. The equation is
```math
\sum_{i=1}^kc_ih_i+\sum_{j=1}^kc'_jg_j=u,\qquad h_i\in H\text{ distinct},\ g_j\in H'\text{ distinct},\ c_i,c'_j\in\{1,-1\}.\qquad(3.1)
```
For a function $`n:H'\toℤ`$ put $`\langle n\rangle=\sum_gn_gg`$ and let $`\mathrm{supp}\,n`$ be its support. By (F1) for *H*′:
```math
\text{if }\langle n\rangle=\langle n'\rangle\text{ and }|n_g-n'_g|\le m\text{ for all }g,\text{ then }q'\mid n_g-n'_g\text{ for all }g.\qquad(3.2)
```
Suppose that (3.1) has more than $`\eta d^k`$ solutions. Let Ω be the set of all $`(h_1,\dots,h_k)\in H^k`$ which occur in solutions. By Lemma 3.1 (ii), $`|\Omega|\ge\eta_1d^k`$ with $`\eta_1=\eta/k!`$.

*Step 1: finitely many translates.* For $`z\in\Gamma`$ let $`A_z`$ be the set of all $`h\in H`$ such that $`h=z+\langle n\rangle`$ for some $`n:H'\to\{-1,0,1\}`$ with $`|\mathrm{supp}\,n|\le k`$. If $`(h_1,\dots,h_k)\in\Omega`$, then $`h_i\in A_z`$ for $`z=c_i(u-\sum_{i'\ne i}c_{i'}h_{i'})`$: by (3.1) $`h_i=z+\langle n\rangle`$ with $`n=-c_i\sum_jc'_j𝟏_{\{g_j\}}`$, which has values in $`\{-1,0,1\}`$ because the *g*ⱼ are distinct. Choose $`z_1,z_2,\dots`$ in Γ successively, as long as possible, such that $`C_j:=A_{z_j}\setminus(A_{z_1}\cup\dots\cup A_{z_{j-1}})`$ has at least $`\frac{\eta_1}{4k}d`$ elements. The sets *C*ⱼ are disjoint, so there are $`J\le4k/\eta_1`$ steps. Let $`U=C_1\cup\dots\cup C_J=A_{z_1}\cup\dots\cup A_{z_J}`$. For every *z* we have $`|A_z\setminus U|<\frac{\eta_1}{4k}d`$. Therefore, for each *i*, the number of $`(h_1,\dots,h_k)\in\Omega`$ with $`h_i\notin U`$ is at most $`d^{k-1}\cdot\frac{\eta_1}{4k}d`$, and
```math
|\Omega\cap U^k|\ge\tfrac34\eta_1d^k .
```

*Step 2: splitting.* A *class* is a triple $`(C,z,(n_h)_{h\in C})`$ with $`C\subset H`$, $`z\in\Gamma`$, $`n_h:H'\to\{-1,0,1\}`$, $`|\mathrm{supp}\,n_h|\le k`$ and $`h=z+\langle n_h\rangle`$ for $`h\in C`$. For every *j* and every $`h\in C_j`$ we fix one function $`n_h`$ with $`h=z_j+\langle n_h\rangle`$ as in the definition of $`A_{z_j}`$; then the *C*ⱼ with $`z=z_j`$ are classes. Let $`\sigma,\tau\in(0,1)`$. We say that $`(g,e)\in H'\times\{1,-1\}`$ is *popular* in the class if $`n_h(g)=e`$ for at least $`\sigma|C|`$ elements $`h\in C`$. If $`|C|>\tau d`$ and $`(g,e)`$ is popular, we replace the class by two classes:
```math
C^{yes}=\{h\in C:n_h(g)=e\}\ \text{ with }\ z+eg\ \text{ and }\ n_h-e𝟏_{\{g\}},\qquad C^{no}=C\setminus C^{yes}\ \text{ with }\ z\ \text{ and }\ n_h .
```
(If $`C^{no}=\emptyset`$, the class is replaced by $`C^{yes}`$ alone. $`C^{yes}`$ is never empty, since $`|C^{yes}|\ge\sigma|C|>0`$.) Start with $`C_1,\dots,C_J`$ and repeat this as long as there is a class with $`|C|>\tau d`$ in which some pair is popular. Consider the history of a class. Every *yes* step diminishes $`|\mathrm{supp}\,n_h|`$ by one, so there are at most *k* of them. Every *no* step multiplies the number of elements by at most $`1-\sigma`$, so if ν is an integer with $`\nu\ge\sigma^{-1}\log(1/\tau)`$, a class whose history contains ν *no* steps has at most $`e^{-\sigma\nu}d\le\tau d`$ elements and is not split any more. So the process ends, every history has at most *k* *yes* steps and at most ν *no* steps, and the number of final classes is at most $`J(k+\nu+1)^{k+1}`$. (A final class is determined by the initial class and by its history. The number of sequences of *yes* and *no* which contain *yes* at most *k* times and *no* at most ν times is at most $`(\nu+1)\sum_{i\le k}\binom{k+\nu}i\le(k+\nu+1)^{k+1}`$.) The final classes are disjoint and their union is *U*. Those with at most τ*d* elements contain together at most
```math
\tau d\,J\,(k+\nu+1)^{k+1}\qquad(3.3)
```
elements. We choose first
```math
\sigma=\frac{\eta_1}{96k^3}
```
and then τ, depending on $`k,\eta_1,\sigma`$, so small that (3.3), with *J* replaced by its bound $`4k/\eta_1`$ and with $`\nu=\lceil\sigma^{-1}\log(1/\tau)\rceil`$, is at most $`\frac{\eta_1}{4k}d`$. This is possible because $`\tau\,(k+2+\sigma^{-1}\log(1/\tau))^{k+1}\to0`$ for $`\tau\to0`$. Then at most $`k\cdot d^{k-1}\cdot\frac{\eta_1}{4k}d`$ elements of $`\Omega\cap U^k`$ have a coordinate in a small final class. So at least $`\frac{\eta_1}2d^k`$ elements of Ω lie in the products $`C^{(1)}\times\dots\times C^{(k)}`$ of final classes with more than τ*d* elements. These products are pairwise disjoint subsets of $`H^k`$, so the sum of their cardinalities is at most $`d^k`$, and for at least one of them
```math
|\Omega\cap𝒫|\ge\tfrac{\eta_1}2|𝒫|,\qquad𝒫=C^{(1)}\times\dots\times C^{(k)} .\qquad(3.4)
```
In each of the classes $`C^{(i)}`$, with $`h=z^{(i)}+\langle n^{(i)}_h\rangle`$, no pair is popular, because $`|C^{(i)}|>\tau d`$ and the process has ended.

*Step 3: disjoint supports.* For $`(h_1,\dots,h_k)\in\Omega\cap𝒫`$ choose $`g_1,\dots,g_k`$ with (3.1). Then
```math
\Bigl\langle\sum_jc'_j𝟏_{\{g_j\}}+\sum_ic_in^{(i)}_{h_i}\Bigr\rangle=u-\sum_ic_iz^{(i)}=:z^* .\qquad(3.5)
```
Let $`n^*`$ be the function in brackets on the left for one fixed element of $`\Omega\cap𝒫`$. Then $`|n^*_g|\le k+1`$ and $`|\mathrm{supp}\,n^*|\le k+k^2`$. Comparing (3.5) for an arbitrary element of $`\Omega\cap𝒫`$ with $`\langle n^*\rangle=z^*`$, and using (3.2) (the coefficients differ by at most $`2(k+1)=a+2\le m`$), we get
```math
\sum_jc'_j𝟏_{\{g_j\}}\equiv n^*-\sum_ic_in^{(i)}_{h_i}\pmod{q'}\quad\text{on }H'\qquad(3.6)
```
(equality if $`q'=\infty`$). The left side is $`\not\equiv0`$ at exactly *k* points. Let $`N^*`$ be the set of all *g* with $`n^*_g\not\equiv0`$.
Choose $`(h_1,\dots,h_k)\in𝒫`$ at random, uniformly. As no pair is popular, $`ℙ(g\in\mathrm{supp}\,n^{(i)}_{h_i})\le2\sigma`$ for every $`g\in H'`$ and every *i*, and $`\sum_gℙ(g\in\mathrm{supp}\,n^{(i)}_{h_i})\le k`$. By independence of *h*ᵢ and $`h_{i'}`$, for $`i\ne i'`$,
```math
ℙ\bigl(\mathrm{supp}\,n^{(i)}_{h_i}\cap\mathrm{supp}\,n^{(i')}_{h_{i'}}\ne\emptyset\bigr)\le2\sigma k,\qquad ℙ\bigl(\mathrm{supp}\,n^{(i)}_{h_i}\cap N^*\ne\emptyset\bigr)\le2\sigma(k+k^2),\qquad ℙ\bigl(n^{(i)}_{h_i}=0\bigr)\le\frac1{\tau d},
```
the last inequality because $`n^{(i)}_h=0`$ only for $`h=z^{(i)}`$. The probability that one of these events happens for some *i* or some pair $`i<i'`$ is at most $`k^2\cdot2\sigma k+k\cdot2\sigma(k+k^2)+k/(\tau d)\le6k^3\sigma+k/(\tau d)\le\eta_1/8`$, if $`d\ge16k/(\tau\eta_1)`$. Hence, by (3.4), at least $`\frac{\eta_1}4|𝒫|`$ elements of $`\Omega\cap𝒫`$ have none of these properties. For them the sets $`N^*,\mathrm{supp}\,n^{(1)}_{h_1},\dots,\mathrm{supp}\,n^{(k)}_{h_k}`$ are pairwise disjoint. Modulo *q*′ the right side of (3.6) is $`n^*_g\not\equiv0`$ on $`N^*`$; it is $`-c_in^{(i)}_{h_i}(g)=\pm1\not\equiv0`$ on $`\mathrm{supp}\,n^{(i)}_{h_i}`$, since there $`n^*_g\equiv0`$ and the other terms vanish; and it is $`\equiv0`$ at all other points. Therefore
```math
k=|N^*|+\sum_{i=1}^k|\mathrm{supp}\,n^{(i)}_{h_i}| .
```
As all terms of the sum are at least 1, they are equal to 1. The good *k*-tuples are at least $`\frac{\eta_1}4|𝒫|`$ in number, so their first coordinates take at least $`\frac{\eta_1}4|C^{(1)}|`$ values. So for at least $`\frac{\eta_1}4|C^{(1)}|`$ elements $`h\in C^{(1)}`$ we have $`h=z^{(1)}+e_hg_h`$ with $`g_h\in H'`$, $`e_h=\pm1`$. For one sign *e* this holds for at least $`\frac{\eta_1}8|C^{(1)}|\ge\frac{\eta_1\tau}8d`$ elements *h*, and so
```math
\mathrm{ov}(H,H')\ge|(H-z^{(1)})\cap eH'|\ge\frac{\eta_1\tau}8d .
```
This contradicts the hypothesis $`\mathrm{ov}(H,H')<\theta d`$ if $`\theta\le\eta_1\tau/8`$. Only $`m\ge2(k+1)=a+2`$ was used. So for systems with equal numbers of slots $`T(2,2k,\eta)`$ holds with $`\theta_2(2k,\eta)=\eta_1\tau/8`$ and $`d_2(2k,\eta)=16k/(\tau\eta_1)`$. Therefore $`T(2,a,\eta)`$ holds for all $`a\ge2`$ and $`\eta\in(0,1)`$ (by 3.1 if the numbers of slots are different, by 3.2 if they are equal).

A second, complete proof for equal numbers of slots, by another method (density increment and cubes), is in Section 6 of the report `AUDIT-LAYERED-SETS-A.md`; see also the remark on the size of *m* at the end of that section.

### 3.3 At least three sets

Let $`s\ge3`$, let $`\Sigma=(B,x,c)`$ have *s* different values $`x(b)`$ and $`|B|=a`$ (so $`a\ge3`$), let $`m\ge2^sa+2`$, and suppose that $`T(s',p,\eta')`$ holds for all $`2\le s'\le s-1`$, all $`p\ge s'`$ and all $`\eta'\in(0,1)`$. We prove $`T(s,a,\eta)`$. Let *x*₀ be a value which is taken by the smallest number *b*₀ of elements *b*, $`B_0=\{b:x(b)=x_0\}`$, $`B_1=B\setminus B_0`$, $`b_1=|B_1|=a-b_0`$. Then $`b_0\le a/3\le(a-1)/2`$. Let $`\rho_0,\rho_1`$ be the counting functions $`r_\Sigma`$ of the systems with *B*₀ and *B*₁ in place of *B*. As $`h_b\ne h_{b'}`$ is required only for $`x(b)=x(b')`$,
```math
r_\Sigma(u)=\sum_{w\in\Gamma}\rho_0(u-w)\rho_1(w).
```
The *w* with $`\rho_1(w)\le2b_1!`$ contribute at most $`2b_1!\,d^{b_0}\le2a!\,d^{-1/2}d^{a/2}`$. For the others we use the Cauchy–Schwarz inequality. By Lemma 3.1 (ii), $`\sum_w\rho_0(w)^2\le b_0!\sum_w\rho_0(w)\le a!\,d^{b_0}`$. So
```math
r_\Sigma(u)\le2a!\,d^{-1/2}d^{a/2}+\Bigl(a!\,d^{b_0}\sum_{w:\,\rho_1(w)>2b_1!}\rho_1(w)^2\Bigr)^{1/2},\qquad(3.7)
```
and it suffices to show that for every $`\eta'>0`$
```math
\sum_{w:\,\rho_1(w)>2b_1!}\rho_1(w)^2\le\eta'd^{b_1}\qquad(3.8)
```
if θ is small and *d* is large, depending on *a* and η′.

$`\rho_1(w)^2`$ is the number of pairs $`(h,h')`$ of families $`h=(h_b)_{b\in B_1}`$, $`h'=(h'_b)_{b\in B_1}`$ counted by $`\rho_1(w)`$. For such a pair, join $`(b,1)`$ and $`(b',2)`$ if $`x(b)=x(b')`$ and $`h_b=h'_{b'}`$. Since the $`h_b`$ with the same $`x(b)`$ are distinct, and likewise the $`h'_b`$, every element of $`B_1\times\{1,2\}`$ is joined with at most one other element. So $`B_1\times\{1,2\}`$ is decomposed into *pairs* and *singles*. We give the coefficient $`c_b-c_{b'}\in\{0,2,-2\}`$ to a pair $`\{(b,1),(b',2)\}`$, and $`c_b`$ to a single $`(b,1)`$, $`-c_{b'}`$ to a single $`(b',2)`$. A pair is *inert* if $`q_{x(b)}`$ divides its coefficient; then its coefficient times $`h_b`$ is 0. The equation $`\sum c_bh_b=\sum c_bh'_b`$ says that
```math
\text{the sum of coefficient times element over all pairs and singles which are not inert is }0.\qquad(3.9)
```
If all of $`B_1\times\{1,2\}`$ consists of inert pairs, then *h*′ is determined by *h* and the bijection $`b\mapsto b'`$. So there are at most $`b_1!\,\rho_1(w)`$ such $`(h,h')`$. Let $`\beta(w)`$ be the number of the other $`(h,h')`$. If $`\rho_1(w)>2b_1!`$, then $`\beta(w)\ge \rho_1(w)^2-b_1!\,\rho_1(w)\ge\frac12\rho_1(w)^2`$. Hence the left side of (3.8) is at most $`2\sum_w\beta(w)`$.

To estimate $`\sum_w\beta(w)`$, fix the decomposition into pairs and singles; there are at most $`C(a)`$ possibilities. Which pairs are inert is determined by the decomposition, because this depends only on $`x(b)`$, $`c_b`$ and $`c_{b'}`$. Let there be *i* inert pairs, *p*₂ other pairs and *p* singles; $`p+p_2\ge1`$ and $`2i+2p_2+p=2b_1`$. There are at most $`d^i`$ choices of the elements for the inert pairs. The others satisfy (3.9), elements belonging to different pairs or singles with the same *x* are distinct, and the coefficients are not divisible by the type. So their number is at most $`r_{\Sigma'}(0)`$ for a system Σ′ with $`p+p_2`$ elements.

* If $`p_2\ge1`$, then by Lemma 3.1 (i) the number of $`(h,h')`$ is at most $`C(a)d^{i+(p+p_2)/2}\le C(a)d^{b_1-1/2}`$.
* If $`p_2=0`$, all coefficients of Σ′ are ±1, and $`p=2(b_1-i)\ge2`$ is even. If Σ′ has only one value *x*, the number is at most $`p!\,d^i\le C(a)d^{b_1-1}`$ by Lemma 3.1 (ii). Otherwise Σ′ has between 2 and $`s-1`$ different values and $`p\le2a`$ elements. We use $`T(s',p,\eta'')`$ with $`2\le s'\le s-1`$ and $`s'\le p\le2b_1\le2a`$; these are finitely many pairs $`(s',p)`$, depending only on *a*, and $`2^{s'}p+2\le2^{s-1}\cdot2a+2=2^sa+2\le m`$. So for every $`\eta''\in(0,1)`$ the number is at most $`d^i\eta''d^{p/2}=\eta''d^{b_1}`$ if θ is small and *d* is large, depending on *a* and $`\eta''`$.

Altogether $`\sum_w\beta(w)\le C(a)(d^{-1/2}+\eta'')d^{b_1}`$, which proves (3.8). By (3.7) and $`b_0+b_1=a`$ the proof of Theorem 3.2 is complete. □ (The constants, for the record: let $`C\ge1`$ be the constant $`C(a)`$ in the last estimate of $`\sum_w\beta(w)`$. Take $`\eta'=\eta^2/(4a!)`$ and $`\eta''=\eta'/(4C)`$, let $`\theta_s(a,\eta)`$ be the minimum of the $`\theta_{s'}(p,\eta'')`$, and let $`d_s(a,\eta)`$ be the maximum of $`(4a!/\eta)^2`$, $`(4C/\eta')^2`$ and the $`d_{s'}(p,\eta'')`$, over the finitely many pairs $`2\le s'\le s-1`$, $`s'\le p\le2a`$. Then the two terms of (3.7) are at most $`\frac\eta2d^{a/2}`$ each.)

(Some bound for the overlaps is necessary: for $`a=2`$ and two values $`x\ne x'`$ the maximum of $`r_\Sigma(u)`$ over *u* and over the signs $`c_b=\pm1`$ is equal to $`\mathrm{ov}(H_x,H_{x'})`$.)

## 4. Mixed moments

**Lemma 4.1.** For every $`\delta\in(0,1)`$ there are an integer $`m\ge2`$, $`\theta\in(0,1)`$ and *d*₀, depending only on δ, with the following property. Let $`(H_x)_{x\in I}`$ be a finite family of *m*-free sets in Γ with $`|H_x|=d\ge d_0`$ and $`\mathrm{ov}(H_x,H_{x'})<\theta d`$ for $`x\ne x'`$. Let $`\varepsilon_{xh}\in𝕋`$ be arbitrary and $`S_x=d^{-1/2}\sum_{h\in H_x}\varepsilon_{xh}h`$. Then for every nonempty $`I_0\subset I`$, all $`e\in\{1,-1\}^{I_0}`$ and all $`\chi\in\Gamma`$
```math
2^{-|I_0|}\Bigl|\int_G\chi\prod_{x\in I_0}\psi(S_x)^{(e_x)}dg\Bigr|\le\delta .
```

*Proof.* Let $`r_0`$ be the smallest integer $`r\ge1`$ with $`2^{-r}\le\delta`$. As $`|\psi|\le1`$ we may assume $`1\le|I_0|<r_0`$.

*Step 1.* For every $`\eta_0\in(0,1)`$ there is a polynomial *P* with real coefficients, depending only on η₀ and *r*₀, such that $`\|\psi(S)-SP(|S|^2)\|_{L^{r_0}(G)}\le\eta_0`$ for all *S* as in Lemma 2.2 (it is enough that *H* is quasi-independent, since only part (a) of this lemma will be used). To see this, let $`\omega(t)=1/\max(1,\sqrt t)`$ and $`\alpha=1/(16r_0)`$. For every $`\eta>0`$ there is a real polynomial *P* with $`|\omega(t)-P(t)|\le\eta e^{\alpha t}`$ for all $`t\ge0`$. (Otherwise, by the Hahn–Banach theorem in the space of all $`f\in C[0,\infty)`$ with $`f(t)e^{-\alpha t}\to0`$, there is a finite complex measure $`\mu\ne0`$ on $`[0,\infty)`$ with $`\int t^ke^{-\alpha t}d\mu(t)=0`$ for $`k=0,1,2,\dots`$. The function $`z\mapsto\int e^{-zt}e^{-\alpha t}d\mu(t)`$ is holomorphic for $`\mathrm{Re}\,z>-\alpha`$ and all its derivatives at 0 vanish. So it is 0; in particular $`\int e^{-kt}e^{-\alpha t}d\mu(t)=0`$ for $`k=1,2,\dots`$. The functions $`e^{-kt}`$, $`k\ge1`$, span a dense subalgebra of $`C_0[0,\infty)`$ by the Stone–Weierstrass theorem, hence $`\mu=0`$, a contradiction. A complex polynomial that is obtained in this way can be replaced by its real part.) As $`\psi(S)=S\omega(|S|^2)`$, we get with this *P*
```math
\int|\psi(S)-SP(|S|^2)|^{r_0}\le\eta^{r_0}\int|S|^{r_0}e^{\alpha r_0|S|^2}\le\eta^{r_0}\Bigl(\int|S|^{2r_0}\Bigr)^{1/2}\Bigl(\int e^{|S|^2/8}\Bigr)^{1/2}\le\eta^{r_0}\,5\,(8^{r_0}r_0!)^{1/2}
```
by Lemma 2.2 (a). If η is small enough, depending only on η₀ and *r*₀, the right side is at most $`\eta_0^{r_0}`$; so *P* depends only on these two numbers.

*Step 2.* We replace the factors $`\psi(S_x)^{(e_x)}`$ one after the other by $`(S_xP(|S_x|^2))^{(e_x)}`$. By Hölder's inequality with exponents *r*₀ (there are fewer than *r*₀ factors, whose norms in $`L^{r_0}`$ are at most 2) the integral changes by at most $`r_02^{r_0}\eta_0`$. We fix η₀ with $`r_02^{r_0}\eta_0\le\delta/2`$; then *P* depends only on δ. The new integral is a sum of at most $`C(\delta)`$ terms, each of them a coefficient bounded by $`C(\delta)`$ times an integral
```math
𝒥=\int_G\chi\prod_{x\in I_0}S_x^{\alpha_x}\overline{S_x}^{\,\beta_x}dg,\qquad|\alpha_x-\beta_x|=1\ (x\in I_0),\qquad a_0:=\sum_{x\in I_0}(\alpha_x+\beta_x)\le r_1(\delta):=(r_0-1)(2\deg P+1).
```

*Step 3.* We claim: for every $`\eta\in(0,1)`$ there are $`\theta,d_0`$, depending on η and *r*₁, such that
```math
|𝒥|\le C(r_1)(\eta+d^{-1/2})\qquad\text{if }m\ge m(r_1)=2^{r_1}r_1+2,\ d\ge d_0,\ \mathrm{ov}(H_x,H_{x'})<\theta d\ (x\ne x').\qquad(4.1)
```
Let *T* be a set of *a*₀ slots τ with elements $`x(\tau)\in I_0`$ and signs $`s(\tau)=\pm1`$, such that for each *x* there are αₓ slots with $`x(\tau)=x`$, $`s(\tau)=1`$, and βₓ slots with $`x(\tau)=x`$, $`s(\tau)=-1`$. Expanding the product we get $`|𝒥|\le d^{-a_0/2}N`$, where *N* is the number of families $`(h_\tau)_{\tau\in T}`$ with $`h_\tau\in H_{x(\tau)}`$ and $`\chi+\sum_\tau s(\tau)h_\tau=0`$. Such a family decomposes *T* into *blocks*: τ and τ′ are in the same block if $`x(\tau)=x(\tau')`$ and $`h_\tau=h_{\tau'}`$. Fix the decomposition (at most $`C(r_1)`$ possibilities). A block *b* has an element $`x(b)\in I_0`$, an element $`h_b\in H_{x(b)}`$ and the coefficient $`c_b=\sum_{\tau\in b}s(\tau)`$, $`|c_b|\le a_0\le m`$. It is *inert* if $`q_{x(b)}\mid c_b`$; then $`c_bh_b=0`$, and $`|b|\ge2`$. The other blocks are *active*. For every $`x\in I_0`$ there is an active block with $`x(b)=x`$; otherwise $`\alpha_x-\beta_x=\sum_{x(b)=x}c_b`$ would be divisible by *q*ₓ, but it is ±1. Let *i* be the number of inert blocks, *B* the set of active blocks, $`a=|B|\ge1`$ and $`l=\sum_{b\in B}|b|`$; so $`2i+l\le a_0`$. The number of families with this decomposition is at most $`d^i\max_ur_\Sigma(u)`$ for the system $`\Sigma=(B,x,c)`$. So its contribution to $`d^{-a_0/2}N`$ is at most $`d^{-l/2}\max_ur_\Sigma(u)`$.

* If $`l>a`$, this is at most $`C(r_1)d^{(a-l)/2}\le C(r_1)d^{-1/2}`$ by Lemma 3.1 (i).
* If $`l=a`$, all active blocks are single slots and $`c_b=\pm1`$. If only one *x* occurs in Σ, the contribution is at most $`a!\,d^{-1/2}`$ by Lemma 3.1 (ii).
* If $`l=a`$ and at least two different *x* occur, then $`2\le a\le r_1`$, and by Theorem 3.2 the contribution is at most η, if $`\theta\le\min_{2\le a\le r_1}\theta(a,\eta)`$ and $`d\ge\max_{2\le a\le r_1}d_0(a,\eta)`$. (If $`r_1\le1`$, this case does not occur.)

This proves (4.1). *Conclusion:* the integral in the lemma is at most $`\delta/2+C(\delta)(\eta+d^{-1/2})`$; choose $`m=m(r_1(\delta))`$, then η small, then θ and *d*₀. □

**Lemma 4.2 (one set, orthogonal coefficients).** For $`k\ge1`$ let $`\varepsilon_{xy}=e^{2\pi\mathrm ixy/k}`$ $`(1\le x,y\le k)`$ and
```math
S_x(u)=k^{-1/2}\sum_{y=1}^k\varepsilon_{xy}u_y\qquad(u\in𝕋^k,\ 1\le x\le k).
```
For every $`\delta\in(0,1)`$ there is an integer $`k_0(\delta)\ge1`$ such that for all $`k\ge k_0(\delta)`$, all nonempty $`I_0\subset\{1,\dots,k\}`$, all $`e\in\{1,-1\}^{I_0}`$ and all $`n\inℤ^k`$
```math
2^{-|I_0|}\Bigl|\int_{𝕋^k}u^n\prod_{x\in I_0}\psi(S_x(u))^{(e_x)}du\Bigr|\le\delta\qquad\Bigl(u^n=\prod_{y=1}^ku_y^{n_y}\Bigr).
```

*Proof.* The coordinate functions $`u_1,\dots,u_k`$ form a quasi-independent set with *k* elements in the dual group $`ℤ^k`$ of $`𝕋^k`$. So Lemma 2.2 (a) holds for the functions *S*ₓ on the group $`𝕋^k`$, with $`d=k`$, and Steps 1 and 2 of the preceding proof can be used, because they depend only on this. Let *r*₀, *P* and $`r_1=r_1(\delta)`$ be as there. It follows that we may assume $`1\le|I_0|<r_0`$, and that it is enough to show
```math
|𝒥|\le C(r_1)\,k^{-1/2},\qquad𝒥=\int_{𝕋^k}u^n\prod_{x\in I_0}S_x^{\alpha_x}\overline{S_x}^{\,\beta_x}du ,\qquad(4.2)
```
whenever $`|\alpha_x-\beta_x|=1`$ for $`x\in I_0`$ and $`a_0:=\sum_{x\in I_0}(\alpha_x+\beta_x)\le r_1`$; then the left side of the inequality in the lemma is at most $`\frac\delta2+C(\delta)k^{-1/2}`$, and this is at most δ for all $`k\ge k_0(\delta)`$, if $`k_0(\delta)`$ is chosen large enough. Let *T* be a set of *a*₀ slots τ with $`x(\tau)\in I_0`$ and $`s(\tau)=\pm1`$, as in Step 3. Expanding the product we get
```math
𝒥=k^{-a_0/2}\sum\ \prod_{\tau\in T}\varepsilon_{x(\tau)y_\tau}^{(s(\tau))},
```
where the sum is taken over all families $`(y_\tau)_{\tau\in T}`$ in $`\{1,\dots,k\}`$ with $`n+\sum_\tau s(\tau)𝐞_{y_\tau}=0`$; here $`𝐞_1,\dots,𝐞_k`$ are the unit vectors of $`ℤ^k`$. Such a family decomposes *T* into blocks: τ and τ′ are in the same block if $`y_\tau=y_{\tau'}`$. Fix the decomposition; there are at most $`C(r_1)`$ possibilities. A block *b* has a number $`y_b\in\{1,\dots,k\}`$, and different blocks have different numbers. Let $`c_b=\sum_{\tau\in b}s(\tau)`$. The condition on the family says that $`n_{y_b}=-c_b`$ for all blocks and $`n_y=0`$ for all other *y*. So, if there is such a family at all, the support of *n* has at most *a*₀ elements, and $`y_b`$ belongs to it whenever $`c_b\ne0`$. If $`c_b=0`$, then *b* has at least two elements. Let *f* be the number of blocks with $`c_b=0`$; then $`2f\le a_0`$, and at most $`a_0^{a_0}k^f`$ families have the given decomposition.

If $`2f\le a_0-1`$, the contribution of these families to $`𝒥`$ is at most $`C(r_1)k^{-1/2}`$. Let $`2f=a_0`$. Then $`c_b=0`$ for all blocks, every block consists of two slots $`\tau_b,\tau'_b`$ with $`s(\tau_b)=1`$, $`s(\tau'_b)=-1`$, and $`n=0`$. The families with this decomposition are obtained by choosing for the *f* blocks numbers $`y_b`$ which are different from each other. If we drop the condition that they are different, we add at most $`C(r_1)k^{f-1}`$ terms of modulus 1, and the sum becomes
```math
\prod_b\Bigl(\sum_{y=1}^k\varepsilon_{x(\tau_b)y}\,\overline{\varepsilon_{x(\tau'_b)y}}\Bigr).
```
For $`x\in I_0`$ there are αₓ slots with $`x(\tau)=x`$, $`s(\tau)=1`$ and $`\beta_x\ne\alpha_x`$ slots with $`x(\tau)=x`$, $`s(\tau)=-1`$. So $`x(\tau_b)=x(\tau'_b)`$ cannot hold for all blocks, and the product is 0, because $`\sum_{y=1}^ke^{2\pi\mathrm i(x-x')y/k}=0`$ for $`x\ne x'`$ in $`\{1,\dots,k\}`$. Hence these families contribute at most $`C(r_1)k^{-1}`$. This proves (4.2). □

**Lemma 4.3 (sums of two sets).** Let $`\Lambda\subset\Gamma`$ have (S). There is an integer $`N_1=N_1(\Lambda)\ge1`$ such that Λ contains no set $`A_1+A_2=\{a_1+a_2:a_1\in A_1,\,a_2\in A_2\}`$ with $`|A_1|\ge N_1`$ and $`|A_2|\ge N_1`$.

There are no conditions on *A*₁ and *A*₂. The lemma is contained in Corollary C of [N], which is deduced there from a more general theorem. Here is a direct proof.

*Proof.* Let $`\delta,\Phi`$ be as in Lemma 0.1 for $`c=\frac1{33}`$, let $`k=k_0(\delta)`$ be the number of Lemma 4.2, and let $`N_1=(1+|\Phi|)\,3^{2k}`$. Suppose that $`A_1+A_2\subset\Lambda`$ and $`|A_1|,|A_2|\ge N_1`$. We may assume that *A*₁ and *A*₂ are finite.

(i) *Choice of the letters.* Choose $`A'_2\subset A_2`$ with $`3^{2k}`$ elements, and let $`A'_1=\{a\in A_1:(a+A_2')\cap\Phi=\emptyset\}`$. This set has at least $`N_1-|\Phi|\,3^{2k}=3^{2k}`$ elements, and $`A'_1+A'_2\subset\Lambda\setminus\Phi`$. For a finite set $`M\subset\Gamma`$ let $`M_*=\{\sum_{b\in M}n_bb:n\in\{-1,0,1\}^M\}`$; then $`M\subset M_*`$ and $`|M_*|\le3^{|M|}`$. If *M* is quasi-independent, $`a\in\Gamma\setminus M`$ and $`M\cup\{a\}`$ is not quasi-independent, then $`a\in M_*`$, since *a* occurs in a relation of $`M\cup\{a\}`$ with the coefficient 1 or −1. So a maximal quasi-independent subset *M* of $`A'_2`$ satisfies $`A'_2\subset M_*`$, hence $`|M|\ge2k`$. Let $`Y\subset M`$ be a set with *k* elements. Let *M*′ be a maximal subset of $`A'_1\setminus Y`$ for which $`M'\cup Y`$ is quasi-independent. Then $`A'_1\subset(M'\cup Y)_*`$, so $`2k\le|M'|+k`$. Let $`X\subset M'`$ be a set with *k* elements. Then $`X\cap Y=\emptyset`$, the set $`V_0=X\cup Y`$ is quasi-independent and has 2*k* elements, and $`x+y\in\Lambda\setminus\Phi`$ for *x* ∈ *X*, $`y\in Y`$.

(ii) *A measure on a torus.* We number the elements of *X* from 1 to *k*, and those of *Y*, too, and write $`\varepsilon_{xy}`$ and *S*ₓ for the numbers and functions of Lemma 4.2 which belong to the numbers of *x* ∈ *X* and $`y\in Y`$. The points of $`𝕋^{V_0}`$ are written $`w=(z,u)`$ with $`z\in𝕋^X`$, $`u\in𝕋^Y`$. Let σ be the measure on $`𝕋^{V_0}`$ with the density
```math
\prod_{x\in X}\bigl(1+\mathrm{Re}(z_x\,\psi(S_x(u)))\bigr)\ge0
```
with respect to Haar measure. For fixed *u* the integral over *z* is 1; so σ is a probability measure. For $`|s|\le1`$ we have $`\int_{𝕋}\bar z\,(1+\mathrm{Re}(zs))\,dz=\frac12s`$ and $`\int_{𝕋}z\,(1+\mathrm{Re}(zs))\,dz=\frac12\bar s`$. Hence for $`n=(a,b)\in\{-1,0,1\}^X\times\{-1,0,1\}^Y`$ and $`I_0=\{x\in X:a_x\ne0\}`$
```math
\int\overline{w^n}\,d\sigma=2^{-|I_0|}\int_{𝕋^Y}\overline{u^b}\prod_{x\in I_0}\psi(S_x(u))^{(a_x)}du .
```
If $`I_0\ne\emptyset`$, this is at most δ in modulus by Lemma 4.2. If $`I_0=\emptyset`$ and $`n\ne0`$, then $`b\ne0`$, and it is 0. So
```math
\Bigl|\int\overline{w^n}\,d\sigma\Bigr|\le\delta\qquad\text{for all }n\in\{-1,0,1\}^{V_0}\setminus\{0\}.\qquad(4.3)
```

(iii) *Measures on $`G`$.* For $`t\in𝕋^{V_0}`$ and $`g\in G`$ let
```math
N^t(g)=\int_{𝕋^{V_0}}\prod_{v\in V_0}\bigl(1+\mathrm{Re}(t_v\,v(g)\,\overline{w_v})\bigr)d\sigma(w)=\sum_{n\in\{-1,0,1\}^{V_0}}2^{-|n|}\,t^n\Bigl(\int\overline{w^n}\,d\sigma\Bigr)\Bigl(\sum_{v\in V_0}n_vv\Bigr)(g)\ \ge0 .\qquad(4.4)
```
As *V*₀ is quasi-independent, $`\int N^t\,dg=1`$. For $`\chi\in\Gamma\setminus\{0\}`$ only the *n* with $`\sum n_vv=\chi`$ contribute to $`\widehat{N^t}(\chi)`$, and $`n\ne0`$ for them. So by (4.3) and (0.2) (with $`\Gamma_1=\{0\}`$)
```math
|\widehat{N^t}(\chi)|\le\delta\sum_{\sum n_vv=\chi}2^{-|n|}\le\delta .
```
Hence (0.5) holds for the probability measure $`\nu=N^t\,dg`$, with $`c=\frac1{33}`$.

(iv) *Conclusion.* Let $`p^t=\sum_{x\in X}\sum_{y\in Y}\varepsilon_{xy}\,t_xt_y\,(x+y)`$. The spectrum of $`p^t`$ is contained in $`\Lambda\setminus\Phi`$. The matrix $`k^{-1/2}(\varepsilon_{xy})`$ is unitary. So
```math
\|p^t\|_\infty\le\sup_{u\in𝕋^Y}\sum_{x\in X}\Bigl|\sum_{y\in Y}\varepsilon_{xy}u_y\Bigr|\le\sup_{u\in𝕋^Y}k^{1/2}\Bigl(\sum_{x\in X}\Bigl|\sum_{y\in Y}\varepsilon_{xy}u_y\Bigr|^2\Bigr)^{1/2}=k^{1/2}(k\cdot k)^{1/2}=k^{3/2}.
```
If we multiply $`p^t`$ by (4.4) and integrate over $`t\in𝕋^{V_0}`$, then for the summand $`\varepsilon_{xy}t_xt_y(x+y)`$ only the term with $`n_x=n_y=-1`$ and $`n_v=0`$ for $`v\ne x,y`$ survives. Hence
```math
\int_{𝕋^{V_0}}\int_Gp^tN^t\,dg\,dt=\frac14\sum_{x\in X}\sum_{y\in Y}\varepsilon_{xy}\int z_xu_y\,d\sigma=\frac{\sqrt k}4\sum_{x\in X}\int z_xS_x(u)\,d\sigma=\frac{\sqrt k}8\sum_{x\in X}\int_{𝕋^Y}S_x\overline{\psi(S_x)}\,du .
```
Here $`S_x\overline{\psi(S_x)}=\min(|S_x|,|S_x|^2)`$. The coordinate functions on $`𝕋^Y`$ form a set with *k* elements which is 2-free of type ∞; so by Lemma 2.2 (b) the last integrals are at least $`\frac14`$, and the whole expression is at least $`\frac1{32}k^{3/2}`$. So there is *t* with $`|\int p^tN^t\,dg|\ge\frac1{32}k^{3/2}`$. But (0.5) gives $`|\int p^tN^t\,dg|\le\frac1{33}\|p^t\|_\infty\le\frac1{33}k^{3/2}`$, a contradiction. □

## 5. Proof of Theorem E

Let Λ have (S) and let $`L\ge1`$.

**Constants.** Let $`A=4(L+4)^{1/2}`$ and $`c_*=1/(32A)`$. Let $`\delta\in(0,1)`$ and the finite set $`\Phi\subset\Lambda`$ be such that (0.5) holds with $`c=c_*`$ (Lemma 0.1). Let $`m,\theta,d_0`$ be the numbers of Lemma 4.1 for this δ, and let *N*₁ be the number of Lemma 4.3: Λ contains no set $`A_1+A_2`$ with $`|A_1|,|A_2|\ge N_1`$. Put $`\theta_1=\theta^2/9`$ and $`M=2N_1(2/\theta_1)^{N_1}`$. Let $`d\ge d_0`$ be an integer so large that
```math
\theta d\ge2N_1,\qquad 81\,M\,\theta^{-2}d^2e^{-\theta d}\le\tfrac1{16},\qquad(5.1)
```
let $`d_1=\lceil8d/\theta\rceil`$ (so $`d_1\le9d/\theta`$), and finally
```math
K=K_0(m,d_1)+|\Phi| .
```
Suppose that $`\Gamma_1,X,(H_x)`$ are as in the theorem, with this number *K* in place of $`K(\Lambda,L)`$, but $`n(F)\le L|X|`$ for $`F=\bigcup_xH_x`$. We shall derive a contradiction.

**5.1 Free subsets of the fibres.** For each *x* omit from *H*ₓ the elements *h* with $`x+h\in\Phi`$; at least $`K_0(m,d_1)`$ elements remain. By Lemma 2.1 there are $`H^1_x\subset H_x`$ and $`v_x\in H_x\subset\Gamma_1`$ such that
```math
|H_x^1|=d_1,\qquad x+H^1_x\subset\Lambda\setminus\Phi,\qquad H_x^1-v_x\ \text{is }m\text{-free}.
```

**5.2 Partners.** Call $`x\ne x'`$ in *X* *partners* if $`\mathrm{ov}(H^1_x,H^1_{x'})\ge\theta d`$. We claim that every $`x_0\in X`$ has fewer than *M* partners. Let $`x_1,\dots,x_l`$ be partners of *x*₀. For each *i* there are $`v_i\in\Gamma`$ and $`s_i=\pm1`$ such that $`Q_i=\{h\in H^1_{x_0}:h+v_i\in s_iH^1_{x_i}\}`$ has at least θ*d* elements; as $`Q_i\ne\emptyset`$, $`v_i\in\Gamma_1`$. We have $`|Q_i|\ge\theta d\ge\theta_1d_1`$ and $`|Q_i|\ge2N_1`$. So (as $`d_1\ge|Q_i|\ge2N_1`$, there are *N*₁-element subsets) the proportion of the *N*₁-element subsets of $`H^1_{x_0}`$ which are contained in *Q*ᵢ is
```math
\prod_{j< N_1}\frac{|Q_i|-j}{d_1-j}\ge\Bigl(\frac{|Q_i|-N_1}{d_1}\Bigr)^{N_1}\ge\Bigl(\frac{\theta_1}2\Bigr)^{N_1}.
```
Counting the pairs $`(Q,i)`$ with $`Q\subset Q_i`$ in two ways we see that some *N*₁-element set $`Q\subset H^1_{x_0}`$ is contained in *Q*ᵢ for at least $`l(\theta_1/2)^{N_1}`$ indices *i*, and for at least half of these *s*ᵢ has the same value *s*. Let *i* run through this set *R* of indices. Then $`sQ+sv_i\subset H^1_{x_i}`$, so $`x_i+sv_i+sQ\subset\Lambda`$. The elements $`x_i+sv_i`$, $`i\in R`$, are pairwise distinct, because the *x*ᵢ are distinct modulo Γ₁. So Λ contains the sumset $`\{x_i+sv_i:i\in R\}+sQ`$. By the choice of *N*₁ we have $`|R|<N_1`$, i.e. $`\frac l2(\theta_1/2)^{N_1}<N_1`$ and $`l<M`$.

Note that *M* depends only on *N*₁ and θ, i.e. only on Λ and *L*; *d* is chosen after *M* in (5.1).

**5.3 Random choice.** For each *x* ∈ *X* let $`H''_x`$ be a random subset of $`H^1_x`$, uniformly distributed among the subsets with *d* elements, and let $`\varepsilon_{xh}`$ $`(x\in X,h\in H^1_x)`$ be uniformly distributed on 𝕋; all these variables independent.

*Overlaps.* Let $`x,x'`$ be partners. For $`v\in\Gamma`$, $`s=\pm1`$ the set $`(H''_x+v)\cap sH''_{x'}`$ can be nonempty only if $`v\in sH^1_{x'}-H^1_x`$; these are at most $`2d_1^2`$ pairs $`(v,s)`$. Fix $`(v,s)`$ and $`H''_{x'}`$. The set $`R_{v,s}=\{h\in H^1_x:h+v\in sH''_{x'}\}`$ has at most *d* elements. Let $`j=\lceil\theta d\rceil`$. A given set $`T\subset H^1_x`$ with *j* elements is contained in $`H''_x`$ with probability $`\prod_{i<j}\frac{d-i}{d_1-i}\le(d/d_1)^j`$. Hence
```math
ℙ(|H''_x\cap R_{v,s}|\ge j)\le\binom dj\Bigl(\frac d{d_1}\Bigr)^j\le\Bigl(\frac{ed}j\cdot\frac d{d_1}\Bigr)^j\le\Bigl(\frac e\theta\cdot\frac\theta8\Bigr)^j\le e^{-\theta d},
```
since $`e/8<e^{-1}`$. So $`ℙ(\mathrm{ov}(H''_x,H''_{x'})\ge\theta d)\le2d_1^2e^{-\theta d}`$. There are at most $`\frac12M|X|`$ pairs of partners. The expected number of pairs of partners with $`\mathrm{ov}(H''_x,H''_{x'})\ge\theta d`$ is therefore at most $`M|X|d_1^2e^{-\theta d}\le\frac1{16}|X|`$ by (5.1), and by Markov's inequality with probability at least $`\frac34`$ there are at most $`\frac14|X|`$ such pairs. If $`x\ne x'`$ are not partners, then $`\mathrm{ov}(H''_x,H''_{x'})\le\mathrm{ov}(H^1_x,H^1_{x'})<\theta d`$.

*Norm.* Let $`S_x=d^{-1/2}\sum_{h\in H''_x}\varepsilon_{xh}h`$. We claim that with probability at least $`\frac34`$
```math
\sum_{x\in X}|S_x(g)|\le A|X|\qquad\text{for all }g\in G .\qquad(5.2)
```
The following holds for every fixed choice of the sets $`H''_x`$; so the two events of this section occur together with probability at least $`\frac12`$. Fix a set $`𝒩\subset G`$ with $`|𝒩|\le e^{L|X|}`$ and $`\|q\|_\infty\le2\max_{𝒩}|q|`$ for $`q\in C_F`$. For $`g\in G`$ the variables $`S_x(g)`$, *x* ∈ *X*, are independent, and $`ℙ(|S_x(g)|\ge s)\le4e^{-s^2/2}`$ by (0.3). So $`𝔼e^{|S_x(g)|^2/4}\le1+\int_0^\infty\frac s2e^{s^2/4}4e^{-s^2/2}ds=5`$. Since $`\sum_x|S_x|\le(|X|\sum_x|S_x|^2)^{1/2}`$, Markov's inequality for $`\prod_xe^{|S_x(g)|^2/4}`$ gives
```math
ℙ\Bigl(\sum_{x\in X}|S_x(g)|\ge\tfrac A2|X|\Bigr)\le ℙ\Bigl(\sum_{x\in X}|S_x(g)|^2\ge\tfrac{A^2}4|X|\Bigr)\le5^{|X|}e^{-A^2|X|/16}=e^{(\log5-L-4)|X|} .
```
So with probability at least $`1-e^{(\log5-4)|X|}\ge\frac34`$ we have $`\sum_x|S_x(g)|\le\frac A2|X|`$ for all $`g\in𝒩`$. If this holds, then for $`b\in𝕋^X`$ the polynomial $`\sum_xb_xS_x`$ belongs to $`C_F`$ and its norm is at most $`2\max_{𝒩}\sum_x|S_x|\le A|X|`$. Taking the supremum over *b* we get (5.2).

We fix a choice for which both events occur, and omit from *X* one element of each pair $`x\ne x'`$ with $`\mathrm{ov}(H''_x,H''_{x'})\ge\theta d`$. The remaining set *X*′ satisfies $`|X'|\ge\frac34|X|>0`$,
```math
\mathrm{ov}(H''_x,H''_{x'})<\theta d\quad(x\ne x'\text{ in }X'),\qquad\sum_{x\in X'}|S_x(g)|\le\tfrac43A|X'|\quad(g\in G).\qquad(5.3)
```

**5.4 The measures.** For $`t\in𝕋^{X'}`$ let
```math
p^t=\sqrt d\sum_{x\in X'}t_x\,x\,S_x=\sum_{x\in X'}\sum_{h\in H''_x}t_x\varepsilon_{xh}\,(x+h),\qquad N^t=\prod_{x\in X'}\Bigl(1+\tfrac12\mathrm{Re}\bigl(t_x\,x\,\psi(S_x)\bigr)\Bigr)\ge0 .
```
The spectrum of $`p^t`$ is contained in $`\Lambda\setminus\Phi`$, and $`\|p^t\|_\infty\le\frac43A\sqrt d\,|X'|`$ by (5.3). Expanding the product,
```math
N^t=\sum_{e\in\{-1,0,1\}^{X'}}4^{-|e|}\Bigl(\sum_xe_xx\Bigr)\prod_{x:e_x\ne0}\bigl(t_x\psi(S_x)\bigr)^{(e_x)} .\qquad(5.4)
```
($`\sum_xe_xx\in\Gamma`$ is regarded as a function on *G*.) The functions *S*ₓ are constant on the cosets of $`\Gamma_1^\perp`$, hence so are the functions $`\psi(S_x)`$ and their products; the Fourier coefficients of such functions vanish outside Γ₁.

*Coefficients.* Let $`\chi\in\Gamma`$. In $`\widehat{N^t}(\chi)`$ only the terms with $`\chi-\sum_xe_xx\in\Gamma_1`$ do not vanish. For $`\chi=0`$ this is only the term $`e=0`$, since *X* is quasi-independent modulo Γ₁; so $`\int N^t=1`$. For $`\chi\ne0`$ the term $`e=0`$ vanishes, and for $`e\ne0`$, with $`I_0=\{x:e_x\ne0\}`$ and $`\chi'=\sum_xe_xx-\chi`$, the term is bounded by
```math
4^{-|e|}\Bigl|\int_G\chi'\prod_{x\in I_0}\psi(S_x)^{(e_x)}dg\Bigr|\le2^{-|e|}\delta .
```
Indeed, $`S_x=v_xS^\circ_x`$ with $`S^\circ_x=d^{-1/2}\sum_{h\in H''_x}\varepsilon_{xh}(h-v_x)`$ and $`\psi(S_x)=v_x\psi(S_x^\circ)`$; the sets $`H''_x-v_x`$ are *m*-free, as subsets of $`H^1_x-v_x`$, they have $`d\geq d_0`$ elements and by (5.3) their overlaps are less than θ*d*. So the inequality follows from Lemma 4.1, applied to the sets $`H''_x-v_x`$ and the character $`\chi'+\sum_{x\in I_0}e_xv_x`$. By (0.2) the sum of $`2^{-|e|}`$ over all $`e\in\{-1,0,1\}^{X'}`$ with $`\sum_xe_xx\in\chi+\Gamma_1`$ is at most 1. Hence
```math
|\widehat{N^t}(\chi)|\le\delta\qquad(\chi\ne0,\ t\in𝕋^{X'}).
```

*The integral of $`p^t`$.* If we multiply $`p^t`$ by (5.4) and integrate over $`t\in𝕋^{X'}`$, then for the summand $`\sqrt dt_xxS_x`$ of $`p^t`$ only the term with $`e_x=-1`$ and $`e_{x'}=0`$ for $`x'\ne x`$ survives. Hence
```math
\int_{𝕋^{X'}}\int_Gp^tN^t\,dg\,dt=\sqrt d\sum_{x\in X'}\frac14\int_GS_x\overline{\psi(S_x)}\,dg=\frac{\sqrt d}4\sum_{x\in X'}\int_G\min(|S_x|,|S_x|^2)dg\ge\frac{\sqrt d}{16}|X'|
```
by Lemma 2.2 (b), applied to $`S_x^\circ`$. So there is *t* with $`|\int p^tN^tdg|\ge\frac1{16}\sqrt d|X'|`$. But (0.5) with $`\nu=N^tdg`$ gives
```math
\Bigl|\int p^tN^tdg\Bigr|\le c_*\cdot\tfrac43A\sqrt d\,|X'|=\tfrac1{24}\sqrt d\,|X'| ,
```
a contradiction. This proves Theorem E. □

## 6. Remarks

1. Theorem E is a necessary condition for (S). It is valid for every Λ with (S) in every discrete abelian group, but it does not settle the problem of Pigno and Saeki, whether (S) implies that Λ is a Sidon set. For the class of sets in Corollary E3 the answer is yes. (Added on 31 December 2026: a more general form of Theorem E, for words of bounded length, is Theorem 2 in `NOTE-BOUNDED-WORDS-AND-SMALL-DOUBLING.md`.) (Added on 31 December 2026: in Theorem 5 (a) of `NOTE-SOFT-LAYERS.md` the largest number of elements of a quasi-independent subset of $`\bigcup_xH_x`$ takes the place of the norming number $`n(\bigcup_xH_x)`$. For the sets $`x+H_x`$ in place of $`H_x`$ such a statement follows already from Theorem E′ and Theorem 2 of `NOTE-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md`.)

2. Corollary E1 excludes "two-level structures" of the following kind. Let $`L\ge1`$, let $`W\subset\Gamma`$ be a finite subgroup, and let $`x_1,\dots,x_r`$, $`r\ge1`$, be different elements which form a set that is quasi-independent modulo *W*, with $`\log|W|\le Lr`$. If Λ has (S), then at least one of the cosets $`x_i+W`$ contains fewer than $`K(\Lambda,L)`$ elements of Λ. The condition on $`|W|`$ cannot be omitted: an infinite linearly independent set in $`𝔽_2^{(ℕ)}`$ is a Sidon set, and for all *r* and *k* it contains *k* elements in each of *r* cosets $`x_i+W`$ of this kind, with $`|W|=2^{r(k-1)}`$. In this form the corollary is used in `NOTE-BOUNDED-EXPONENT.md` (Fact 2 and Section 5), where the question of Pigno and Saeki is answered for groups of bounded exponent. The present note does not depend on that note.

3. Property (S) enters the proof of Theorem E only through Lemma 0.1, and this lemma is used only for the two values $`c=\frac1{33}`$ (Lemma 4.3) and $`c=\frac1{128}(L+4)^{-1/2}`$ (Section 5). So $`K(\Lambda,L)`$ has an upper bound that depends only on *L* and on the numbers δ and $`|\Phi|`$ which belong to these two values of *c* in Lemma 0.1. If a finite set Λ satisfies (0.5) with $`\Phi=\emptyset`$ and with numbers $`\delta_1,\delta_2`$ for these two values of *c*, then the conclusion of Theorem E holds for it with a number *K* that depends only on $`L,\delta_1,\delta_2`$.

4. Sections 2 and 3 and Lemmas 4.1 and 4.2 do not use (S). Lemma 3.1 and Theorem 3.2 are statements on arbitrary finite families of *m*-free sets (with small overlaps in the case of Theorem 3.2).

## 7. Sources, and what is due to others

The sources [N] and [B] were read for this note, at the places indicated.

* [N] The first note on this problem in this collection, `NOTE-SETS-WITH-PROPERTY-S.md` (in the same folder), 30 December 2026. Lemma 0.1 is Lemma 1 there. Lemma 4.3 is contained in Corollary C there; classical forms of this statement are in D. L. Salinger and N. Th. Varopoulos, *Convolutions of measures and sets of analyticity*, Math. Scand. 25 (1969), 5–18 (for Helson sets), and C. C. Graham, *Non-Sidon sets in the support of a Fourier–Stieltjes transform*, Colloq. Math. 36 (1976), 269–273 (for Sidon sets); for two infinite sets also in B. Host, J.-F. Méla and F. Parreau, *Analyse harmonique des mesures*, Astérisque 135–136 (1986), Chapter II, Proposition 11. All three are quoted after [N]. The scheme of the proofs of Theorem E and of Lemma 4.3 (measures $`N^t`$ that are built from the truncated sums $`\psi(S_x)`$, averaging over *t*, and in Theorem E the choice of the coefficients by a net) is the one of [N], and so is Step 1 of the proof of Lemma 4.1. New here are the treatment of arbitrary fibres (Sections 2 and 3 and Lemma 4.1) and the removal of large overlaps with the help of Lemma 4.3.
* [B] J. Bourgain, *Subspaces of $`\ell_N^\infty`$, arithmetical diameter and Sidon sets*, preprint IHES/M/85/11, February 1985 (published in Lecture Notes in Mathematics 1153 (1985), 96–127; only the preprint was seen, in the text form contained in the index of a search engine, with garbled formulas). Read: the introduction and Section 6. The problem is attributed there to Pigno and Saeki. Lemma 0.1 is a version of Lemma 6 there. The idea to test (S) with products $`\prod(1+\varrho\,\gamma_j\otimes\varphi_j)`$ is in Section 6 there. Layered sets whose fibres change from letter to letter occur there after Proposition 15, for subsets of a product $`D_1\times D_2`$ of dissociate sets; the fibres $`A_j\subset D_2`$ consist of letters. For a fixed pair $`D_1,D_2`$ with dissociate union an estimate like Corollary E1 for such fibres follows from Lemma 6 and Propositions 14 and 15 there. New here is that the fibres are arbitrary.
  The arithmetical diameter $`d(F)`$ (Section 0) is defined in Definition 1 there, with a reference to C. C. Graham and O. C. McGehee, *Essays in Commutative Harmonic Analysis*, p. 403. According to D. L. Salinger, *Large squares and sets of analyticity in tensor algebras*, Studia Math. 36 (1970), 259–267, Section 3, the notion goes back to Y. Katznelson and P. Malliavin, *Un critère d'analyticité pour les algèbres de restriction*, C. R. Acad. Sci. Paris 261 (1965), 4964–4967 (not read). By Theorem 1 there Λ is a Sidon set if and only if there is $`c>0`$ with $`\log d(F)\ge c|F|`$ for all finite $`F\subset\Lambda`$. By Proposition 16 there every set Λ with (S) satisfies $`\log d(F)>\exp(c(\log|F|)^{1/2})`$ for all sufficiently large finite $`F\subset\Lambda`$, with some $`c>0`$. So Theorem E is a lower bound for a quantity of the same kind. (These places were read by one of the auditors, see `AUDIT-LAYERED-SETS-C.md`.)
* L. Pigno and S. Saeki, *Fourier–Stieltjes transforms which vanish at infinity*, Math. Z. 141 (1975), 83–91, is the source of the problem (Remark (1) on p. 91). It was not read for this note, and is quoted after [N]. The property (S) itself is already in their note *Measures whose transforms vanish at infinity*, Bull. Amer. Math. Soc. 79 (1973), 800–801: a set with property (a), that is (S), is called a "Riesz set of type 0" there, and they note "that every Sidon set (or Helson set) has property (a)" (read by one of the auditors).
* The third note on this problem in this collection, `NOTE-FINITE-FORM.md` (30 December 2026, same folder as [N]). Its Theorem B is a finite form of Theorem E for the case that Γ is a vector space over $`𝔽_2`$ and Γ₁ is a finite subspace (with $`\log|\Gamma_1|`$ in place of the norming number), and its Corollary B1 is Corollary E1 for these groups. It was found independently, and its proof has a similar structure. Theorem A there is a finite form of the problem of Pigno and Saeki.
* Used as well known: the facts that Sidon sets have (S) and that quasi-independent sets are Sidon sets, and Drury's theorem on finite unions of Sidon sets (all three only in Corollary E3); the inequalities of Hölder and Markov, the existence of Følner sets in finitely generated abelian groups, the weak* compactness of balls in $`M(G)`$, the density of the trigonometric polynomials in $`L^1(G)`$, and the theorems of Hahn–Banach and Stone–Weierstrass.

No computer calculation is used in the proofs.
