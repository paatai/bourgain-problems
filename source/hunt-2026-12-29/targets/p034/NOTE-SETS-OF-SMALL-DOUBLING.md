*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It proves necessary conditions for sets with A(Λ) = B_0(Λ) in every discrete abelian group, in particular for sets of integers. If Λ is a set of integers with this property, then there are K and C such that, for every N ≥ 2, at most C (log N · log(2 + log N))^2 of the intervals [jN, (j+1)N), j an integer, contain K or more elements of Λ (Corollary 2). In general, translates of finite sets A with |A + A| ≤ D |A| take the place of the intervals. The proofs use `NOTE-LAYERED-SETS.md` and, for Corollary 2, Theorem 2 of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`. The note does not answer the question of P034 for sets of integers, whether every set with A(Λ) = B_0(Λ) is a Sidon set; for groups of bounded exponent the answer is yes, see `NOTE-BOUNDED-EXPONENT.md`. Two other AI agents, who had no part in writing the text, audited it in a hostile way, each of them a part: Sections 2 and 3, that is, the proof of Theorem 2, and the paragraph after Theorem 2 in Section 1 (`AUDIT-SETS-OF-SMALL-DOUBLING-1.md`); Sections 1 and 4 to 7, that is, Theorem 1, the corollaries, the remarks and the credits (`AUDIT-SETS-OF-SMALL-DOUBLING-2.md`). The verdicts are VALID (report 1) and VALID WITH MINOR FIXES (report 2): no error and no gap in a statement or a proof. The findings concern wording, sources and credit; they are corrected here. The critical steps have second derivations in the reports, written with knowledge of this text: Step 5 of the proof of Theorem 2 and the average in Step 6 (report 1); Lemma 1, as a complete proof, the kernel in the proof of Theorem 1, and the estimate of q in the proof of Corollary 2 (report 2). There is no independent (blind) reconstruction of the theorems. The text is not refereed, and no human has checked it. sha256 of the audited version: 665a5ed32f97a8c79985d34a0b5035631429c81899c4384e6bf32279dc3a7e5f.*

# Sets with $`A(\Lambda)=B_0(\Lambda)`$ and translates of sets of small doubling

**Summary.** Let $`\Lambda`$ be a set in the dual group $`\Gamma`$ of a compact abelian group $`G`$ such that every Fourier–Stieltjes transform $`\hat\mu\in c_0(\Gamma)`$ coincides on $`\Lambda`$ with the transform of an integrable function: $`A(\Lambda)=B_0(\Lambda)`$. We call this property (S). Pigno and Saeki asked whether every set with (S) is a Sidon set. We prove necessary conditions for (S) which hold in all groups $`\Gamma`$, in particular for sets of integers. Let $`A\subset\Gamma`$ be a finite set with $`|A+A|\le D|A|`$. For every $`\varepsilon>0`$ there is a number $`K`$, depending only on $`\Lambda`$, $`D`$ and $`\varepsilon`$, such that all $`y\in\Gamma`$ for which $`y+A`$ contains $`K`$ or more elements of $`\Lambda`$ lie in at most $`|A|^\varepsilon`$ translates of $`2A-2A`$ (Corollary 1). There are $`K`$ and $`C`$, depending only on $`\Lambda`$ and $`D`$, such that at most $`C(\log|A|\cdot\log(2+\log|A|))^2`$ pairwise disjoint translates of $`A`$ contain $`K`$ or more elements of $`\Lambda`$ (Corollary 2). For $`\Gamma=ℤ`$ one can take for $`A`$ an interval of any length. As a consequence, (S) and the Sidon property are equivalent for certain sets of integers $`\bigcup_j(y_j+H_j)`$, where the $`y_j`$ are lacunary and the $`H_j`$ are finite sets of arbitrary structure which are not too long and whose numbers of elements are bounded or tend to infinity (Corollary 3). Corollaries 1 and 3 follow from Theorem 1; for Corollary 2 we also use an estimate from `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`. Theorem 1 follows from a more general statement on probability kernels from a torus to $`G`$ (Theorem 2), which contains Theorem E of `NOTE-LAYERED-SETS.md`. This note does not answer the question of Pigno and Saeki.

The note `NOTE-LAYERED-SETS.md` (folder `source/hunt-2026-12-29/targets/p034` of this collection) is quoted as [L], and `NOTE-TILDE-PROBLEM-ALL-GROUPS.md` (same folder) as [T].

## 1. Results

**Notation.** $`G`$ is a compact abelian group (Hausdorff, not necessarily metrizable) with normalised Haar measure $`dg`$, and $`\Gamma`$ is its discrete dual, written additively. The elements of $`\Gamma`$ are regarded as functions on $`G`$; so $`(\gamma+\gamma')(g)=\gamma(g)\gamma'(g)`$, $`(-\gamma)(g)=\overline{\gamma(g)}`$, and $`0\in\Gamma`$ is the constant function $`1`$. $`\hat\nu(\gamma)=\int\overline\gamma\,d\nu`$. $`C_F`$ is the space of trigonometric polynomials with spectrum in the finite set $`F\subset\Gamma`$, with the norm $`\|\cdot\|_\infty`$. The number of elements of a finite set $`F`$ is $`|F|`$, $`\log`$ is the natural logarithm, and $`ℙ`$, $`𝔼`$ denote probability and expectation. A set $`\Lambda\subset\Gamma`$ has property **(S)** if for every complex regular Borel measure $`\mu`$ on $`G`$ with $`\hat\mu\in c_0(\Gamma)`$ there is $`f\in L^1(G)`$ with $`\hat f=\hat\mu`$ on $`\Lambda`$. It is a **Sidon set** if there is a constant $`S`$ with $`\sum|a_\gamma|\le S\|\sum a_\gamma\gamma\|_\infty`$ for all finite sums over $`\Lambda`$. Every Sidon set has (S) (well known).

For finite nonempty $`A\subset\Gamma`$ and integers $`s,t\ge0`$ let $`sA-tA`$ be the set of all $`a_1+\dots+a_s-a'_1-\dots-a'_t`$ with $`a_i,a'_i\in A`$. Let $`V\subset\Gamma`$ with $`0\in V=-V`$. A finite set $`X\subset\Gamma`$ is called *quasi-independent modulo* $`V`$ if $`\sum_{x\in X}n_xx\in V`$ with $`n\in\{-1,0,1\}^X`$ holds only for $`n=0`$. For $`V=\{0\}`$ we say *quasi-independent*; an infinite set is quasi-independent if its finite subsets are.

**Theorem 1.** Let $`\Lambda\subset\Gamma`$ have (S). For all $`L\ge1`$ and $`D\ge1`$ there is an integer $`K\ge2`$ with the following property. Let $`A\subset\Gamma`$ be a finite nonempty set with $`|A+A|\le D|A|`$, and let $`X\subset\Gamma`$ be finite and quasi-independent modulo $`2A-2A`$. Then at most $`\frac1L\log|A|`$ elements $`x\in X`$ satisfy
```math
|\Lambda\cap(x+A-A)|\ge K .
```

The number $`K`$ depends only on $`\Lambda,L,D`$, and not on $`A`$ and $`X`$. If $`A`$ is a finite subgroup, one can take $`D=1`$; then $`A-A=2A-2A=A`$, and Theorem 1 is Corollary E1 of [L]. For $`\Gamma=ℤ`$ and $`A=\{0,1,\dots,N\}`$ one can take $`D=2`$, and $`A-A=[-N,N]`$, $`2A-2A=[-2N,2N]`$ (intervals of integers).

**Corollary 1.** Let $`\Lambda\subset\Gamma`$ have (S), $`D\ge1`$ and $`\varepsilon\in(0,1]`$. There is $`K`$, depending only on $`\Lambda`$, $`D`$ and $`\varepsilon`$, such that for every finite nonempty $`A\subset\Gamma`$ with $`|A+A|\le D|A|`$ the set
```math
\{y\in\Gamma:|\Lambda\cap(y+A)|\ge K\}
```
is contained in the union of at most $`|A|^\varepsilon`$ translates of $`2A-2A`$.

**Corollary 2.** Let $`\Lambda\subset\Gamma`$ have (S), and let $`D\ge1`$. There are numbers $`K`$ and $`C`$, depending only on $`\Lambda`$ and $`D`$, such that the following holds. Let $`A\subset\Gamma`$ be finite, $`|A|\ge2`$, $`|A+A|\le D|A|`$, and let $`y_1+A,\dots,y_m+A`$ be pairwise disjoint translates of $`A`$, each of which contains at least $`K`$ elements of $`\Lambda`$. Then
```math
m\le C\bigl(\log|A|\cdot\log(2+\log|A|)\bigr)^2 .\qquad(1.1)
```
Consequently the set $`\{y\in\Gamma:|\Lambda\cap(y+A)|\ge K\}`$ is contained in the union of $`m`$ translates of $`A-A`$ for some $`m`$ with (1.1). (Added on 31 December 2026: the factor $`\log(2+\log|A|)`$ in (1.1) can be omitted, that is, $`m\le C(\log|A|)^2`$; see Proposition 3.3 of `NOTE-LAYERED-SETS-WITHOUT-SUBGROUPS.md` and, with another proof, Corollary 2 of `NOTE-SOFT-LAYERS.md`. Whether $`m\le C\log|A|`$ holds is open.)

For example, let $`\Lambda\subsetℤ`$ have (S), let $`N\ge2`$, and let $`K,C`$ be the numbers for $`D=2`$. Then at most $`C(\log N\cdot\log(2+\log N))^2`$ of the intervals $`[jN,(j+1)N)`$, $`j\inℤ`$, contain $`K`$ or more elements of $`\Lambda`$. All intervals $`[y,y+N)`$, $`y\inℤ`$, with $`K`$ or more elements of $`\Lambda`$ lie in the union of $`m`$ intervals of length $`3N`$, where $`m`$ has the same bound.

Corollary 2 gives more than Corollary 1, but Corollary 1 does not depend on [T], and its proof is used for Corollary 2. For Sidon sets one has $`m\le C\log|A|`$ in the situation of Corollary 2, if $`K`$ is large enough (Remark 1 in Section 6). The estimate $`|A'|\le C\,q(A')^2`$ of [T] for finite $`A'\subset\Lambda\setminus\{0\}`$, where $`q(A')`$ is the largest number of elements of a quasi-independent subset of $`A'`$, does not alone give a bound for $`m`$ (Remark 2).

**Corollary 3.** Let $`y_1,y_2,\dots`$ be nonzero integers with $`|y_{j+1}|\ge\varrho|y_j|`$ for all $`j`$, with a constant $`\varrho>1`$. Let $`N_1,N_2,\dots\ge1`$ be integers with
```math
\limsup_{j\to\infty}\frac{\log N_j}j<\liminf_{j\to\infty}\frac{\log|y_j|}j ,
```
and let $`H_j\subsetℤ\cap[-N_j,N_j]`$ be nonempty sets such that the sequence $`(|H_j|)`$ is bounded or tends to infinity. Let $`\Lambda=\bigcup_{j\ge1}(y_j+H_j)`$. Then the following are equivalent: $`\Lambda`$ has (S); $`\Lambda`$ is a Sidon set; the sequence $`(|H_j|)`$ is bounded.

The hypothesis on the $`N_j`$ is satisfied, for example, if $`\log N_j=o(j)`$, or if $`\log N_j=O(j)`$ and $`|y_{j+1}/y_j|\to\infty`$. The structure of the sets $`H_j`$ is arbitrary. The hypothesis cannot be replaced by $`N_j=o(|y_j|)`$: in Remark 3 there is a Sidon set of this form with $`|H_j|=j`$. The hypothesis that $`(|H_j|)`$ is bounded or tends to infinity cannot be omitted, either (Remark 3).

**Kernels.** Let $`X`$ be a finite nonempty set. The points of $`𝕋^X`$ $`(𝕋=\{|z|=1\})`$ are written $`w=(w_x)_{x\in X}`$, $`dw`$ is the normalised Haar measure of $`𝕋^X`$, and $`w^n=\prod_xw_x^{n_x}`$ for $`n\inℤ^X`$. A *probability kernel* from $`𝕋^X`$ to $`G`$ is a family $`(T_w)_{w\in𝕋^X}`$ of regular Borel probability measures on $`G`$ such that the function $`w\mapsto\hat T_w(\chi)`$ is Borel measurable for every $`\chi\in\Gamma`$. We call
```math
a(b,x)=\int_{𝕋^X}w_x\,\hat T_w(b)\,dw\qquad(b\in\Gamma,\ x\in X)
```
the influence of the letter $`x`$ on $`b`$. For a finite nonempty set $`F\subset\Gamma`$ and a real number $`B\ge2`$ let $`n_B(F)`$ be the minimum of $`\log|𝒩|`$ over all finite nonempty sets $`𝒩\subset G`$ with $`\|q\|_\infty\le B\max_{𝒩}|q|`$ for all $`q\in C_F`$. (Such sets exist: take a $`\frac12`$-net of the unit sphere of $`C_F`$, and for each of its elements a point where the modulus is $`1`$.) Clearly $`n_B(F')\le n_B(F)`$ for $`\emptyset\ne F'\subset F`$.

**Theorem 2.** Let $`\Lambda\subset\Gamma`$ have (S), and let $`L\ge1`$, $`B\ge2`$, $`\beta\in(0,1]`$. There is an integer $`K\ge1`$ with the following property. Let $`X`$ be a finite nonempty set, let $`(T_w)`$ be a probability kernel from $`𝕋^X`$ to $`G`$, and for every $`x\in X`$ let $`z_x\in\Gamma`$ and let $`A_x\subset\Lambda`$ be a finite set with
```math
|A_x|\ge K,\qquad|a(b,x)|\ge\beta\quad(b\in A_x).
```
Then $`n_B\bigl(\bigcup_{x\in X}(A_x-z_x)\bigr)>L|X|`$.

The number $`K`$ depends only on $`\Lambda,L,B,\beta`$, and not on $`X`$, the kernel, the $`z_x`$ and the $`A_x`$.

In particular: if $`A\subset\Lambda`$ is finite and $`(T_w)`$ is any kernel from $`𝕋^X`$ to $`G`$, then the number of letters $`x\in X`$ which have an influence of modulus at least $`\beta`$ on $`K`$ or more elements of $`A`$ is $`0`$ or smaller than $`\frac1Ln_B(A)`$. To see this let $`X_1`$ be the set of these letters, $`X_1\ne\emptyset`$. For $`v\in𝕋^{X_1}`$ let $`T^1_v`$ be the probability measure with $`\int f\,dT^1_v=\int_{𝕋^{X\setminus X_1}}\int f\,dT_{(v,v')}\,dv'`$ for all trigonometric polynomials $`f`$ (it exists by the argument in Step 5 of Section 3). This is a kernel from $`𝕋^{X_1}`$ to $`G`$, the letters $`x\in X_1`$ have the same influences as before, and we can apply the theorem with $`z_x=0`$. Theorem E of [L] is a special case, up to the value of the number $`K`$: if $`X\subset\Gamma`$ is quasi-independent modulo a subgroup $`\Gamma_1`$, $`H_x\subset\Gamma_1`$ and $`x+H_x\subset\Lambda`$, we take $`A_x=x+H_x`$, $`z_x=x`$, $`B=2`$, and for $`T_w`$ the measure with the density $`\prod_{x\in X}(1+\mathrm{Re}(\overline{w_x}\,x))`$ with respect to the Haar measure of the subgroup $`\Gamma_1^\perp=\{g:\gamma(g)=1\text{ for }\gamma\in\Gamma_1\}`$. Then $`a(x+h,x)=\frac12`$ for $`h\in\Gamma_1`$, by the calculation in the proof of Theorem 1 (Section 4).

## 2. What is used from [L]

For $`u\inℂ`$ put $`u^{(1)}=u`$, $`u^{(-1)}=\bar u`$ and $`\psi(u)=u/\max(1,|u|)`$; so $`\psi(\zeta u)=\zeta\psi(u)`$ for $`|\zeta|=1`$. For finite $`H,H'\subset\Gamma`$ let $`\mathrm{ov}(H,H')`$ be the maximum of $`|(H+v)\cap sH'|`$ over all $`v\in\Gamma`$ and $`s=\pm1`$, where $`sH'=\{sh:h\in H'\}`$. For an integer $`m\ge2`$ a finite set $`H\subset\Gamma`$ is called *$`m`$-free* if there is $`q\in\{2,\dots,m\}\cup\{\infty\}`$ such that $`\sum_{h\in H}c_hh=0`$ with integers $`|c_h|\le m`$ holds only if $`q`$ divides all $`c_h`$ ($`c_h=0`$ if $`q=\infty`$), and $`qh=0`$ for all $`h\in H`$ if $`q<\infty`$. Subsets of $`m`$-free sets are $`m`$-free. We use the following facts.

* **(L1)** ([L], Lemma 0.1) If $`\Lambda`$ has (S), then for every $`c>0`$ there are $`\delta\in(0,1)`$ and a finite set $`\Phi\subset\Lambda`$ such that $`|\int p\,d\nu|\le c\|p\|_\infty`$ for every trigonometric polynomial $`p`$ with spectrum in $`\Lambda\setminus\Phi`$ and every regular Borel probability measure $`\nu`$ on $`G`$ with $`|\hat\nu(\chi)|\le\delta`$ for all $`\chi\in\Gamma\setminus\{0\}`$.
* **(L2)** ([L], Lemma 4.3) If $`\Lambda`$ has (S), then there is an integer $`N_1\ge1`$ such that $`\Lambda`$ contains no set $`A_1+A_2`$ with $`|A_1|\ge N_1`$ and $`|A_2|\ge N_1`$.
* **(L3)** ([L], Lemma 2.1) For all integers $`m\ge2`$, $`d\ge1`$ there is an integer $`K_0(m,d)\ge1`$ such that every finite $`H\subset\Gamma`$ with $`|H|\ge K_0(m,d)`$ contains a set $`H'`$ with $`d`$ elements such that $`H'-v`$ is $`m`$-free for some $`v\in\Gamma`$.
* **(L4)** ([L], Lemma 2.2 (b)) If $`H`$ is $`m`$-free, $`|H|=d\ge1`$, $`\varepsilon_h\in𝕋`$ and $`S=d^{-1/2}\sum_{h\in H}\varepsilon_hh`$, then $`\int\min(|S|,|S|^2)\,dg\ge\frac14`$.
* **(L5)** ([L], Lemma 4.1) For every $`\delta\in(0,1)`$ there are an integer $`m\ge2`$, $`\theta\in(0,1)`$ and $`d_0`$, depending only on $`\delta`$, such that the following holds. Let $`(H_x)_{x\in I}`$ be a finite family of $`m`$-free sets with $`|H_x|=d\ge d_0`$ and $`\mathrm{ov}(H_x,H_{x'})<\theta d`$ for $`x\ne x'`$; let $`\varepsilon_{xh}\in𝕋`$ and $`S_x=d^{-1/2}\sum_{h\in H_x}\varepsilon_{xh}h`$. Then for every nonempty $`I_0\subset I`$, all $`\sigma\in\{1,-1\}^{I_0}`$ and all $`\chi\in\Gamma`$
```math
2^{-|I_0|}\Bigl|\int_G\chi\prod_{x\in I_0}\psi(S_x)^{(\sigma_x)}dg\Bigr|\le\delta .
```
* **(L6)** ([L], (0.3)) If $`\zeta_1,\dots,\zeta_n`$ are independent and uniformly distributed on $`𝕋`$ and $`u_i\inℂ`$, $`|u_i|\le1`$, then $`ℙ(|\sum_iu_i\zeta_i|\ge s)\le4e^{-s^2/(2n)}`$ for $`s\ge0`$. (In [L] this is stated for $`|u_i|=1`$. The proof is the same, since $`𝔼e^{\lambda\mathrm{Re}(u\zeta_1)}=\sum_k(\lambda|u|/2)^{2k}/(k!)^2\le e^{\lambda^2/4}`$ for $`|u|\le1`$ and $`\lambda\ge0`$.)

(L4) and (L5) also hold if only translates $`H-v`$, $`H_x-v_x`$ of the sets are $`m`$-free. Indeed, $`S_x=v_xS^\circ_x`$ with $`S_x^\circ=d^{-1/2}\sum_h\varepsilon_{xh}(h-v_x)`$, so $`|S_x|=|S_x^\circ|`$ and $`\psi(S_x)=v_x\psi(S_x^\circ)`$; in (L5) only the character $`\chi`$ changes. The numbers $`\mathrm{ov}(H_x,H_{x'})`$ do not change if the sets are translated.

## 3. Proof of Theorem 2

**Constants.** Let $`N_1`$ be as in (L2). Put
```math
P=2B(L+4)^{1/2},\qquad c_*=\frac{\beta^2}{32P} .
```
Let $`\delta,\Phi`$ be as in (L1) for $`c=c_*`$, and let $`m,\theta,d_0`$ be as in (L5) for this $`\delta`$. Put $`\theta_1=\theta^2/9`$ and $`M=2N_1(2/\theta_1)^{N_1}`$. Let $`d\ge d_0`$ be an integer so large that
```math
\theta d\ge2N_1,\qquad81\,M\,\theta^{-2}d^2e^{-\theta d}\le\tfrac1{16},\qquad(3.1)
```
let $`d_1=\lceil8d/\theta\rceil`$ (so $`d_1\le9d/\theta`$), and $`K=\lceil\beta^{-2}\rceil(K_0(m,d_1)+|\Phi|)`$. We suppose that $`X,(T_w),z_x,A_x`$ satisfy the hypotheses with this number $`K`$, but $`n_B(\bigcup_x(A_x-z_x))\le L|X|`$, and derive a contradiction.

**Step 0: disjoint sets.** For $`\chi\in\Gamma`$ and $`n\inℤ^X`$ let
```math
a(\chi,n)=\int_{𝕋^X}w^n\,\hat T_w(\chi)\,dw ;
```
so $`a(b,x)=a(b,e_x)`$, where $`e_x\inℤ^X`$ is the unit vector. These are the Fourier coefficients of the function $`w\mapsto\hat T_w(\chi)`$, whose modulus is at most $`1`$; so
```math
\hat T_w(\chi)=\sum_na(\chi,n)w^{-n}\ \text{ in }L^2(𝕋^X),\qquad\sum_{n\inℤ^X}|a(\chi,n)|^2\le1 .\qquad(3.2)
```
Hence every $`b`$ belongs to at most $`\beta^{-2}`$ of the sets $`A_x`$. So for every $`X_1\subset X`$ the union of the $`A_x`$, $`x\in X_1`$, has at least $`\beta^2\sum_{x\in X_1}|A_x|\ge(K_0(m,d_1)+|\Phi|)|X_1|`$ elements. By Hall's theorem (applied to $`K_0(m,d_1)+|\Phi|`$ copies of every $`x`$) there are pairwise disjoint sets $`A^0_x\subset A_x`$ with $`K_0(m,d_1)+|\Phi|`$ elements.

**Step 1: free subsets.** $`A_x^0\setminus\Phi`$ has at least $`K_0(m,d_1)`$ elements. By (L3) there are $`A^1_x\subset A^0_x\setminus\Phi`$ and $`v_x\in\Gamma`$ such that $`|A^1_x|=d_1`$ and $`A_x^1-v_x`$ is $`m`$-free. The sets $`A_x^1`$ are pairwise disjoint subsets of $`\Lambda\setminus\Phi`$.

**Step 2: partners.** Call $`x\ne x'`$ in $`X`$ *partners* if $`\mathrm{ov}(A^1_x,A^1_{x'})\ge\theta d`$. We claim that every $`x_0\in X`$ has fewer than $`M`$ partners. Let $`x_1,\dots,x_l`$ be partners of $`x_0`$. For each $`i`$ there are $`v'_i\in\Gamma`$ and $`s_i=\pm1`$ such that $`Q_i=\{b\in A^1_{x_0}:b+v'_i\in s_iA^1_{x_i}\}`$ has at least $`\theta d`$ elements. We have $`|Q_i|\ge\theta d\ge\theta_1d_1`$ and $`|Q_i|\ge2N_1`$. So the proportion of the $`N_1`$-element subsets of $`A^1_{x_0}`$ which are contained in $`Q_i`$ is
```math
\prod_{j< N_1}\frac{|Q_i|-j}{d_1-j}\ge\Bigl(\frac{|Q_i|-N_1}{d_1}\Bigr)^{N_1}\ge\Bigl(\frac{\theta_1}2\Bigr)^{N_1}.
```
Hence some $`N_1`$-element set $`Q\subset A^1_{x_0}`$ is contained in $`Q_i`$ for at least $`l(\theta_1/2)^{N_1}`$ indices $`i`$, and for at least half of these $`s_i`$ has the same value $`s`$. Let $`R`$ be this set of indices. For $`i\in R`$ we have $`sv'_i+sQ\subset A^1_{x_i}`$. The elements $`sv'_i`$, $`i\in R`$, are pairwise distinct, because the sets $`A^1_{x_i}`$ are pairwise disjoint and $`Q\ne\emptyset`$. So $`\Lambda`$ contains the set $`\{sv'_i:i\in R\}+sQ`$. By the choice of $`N_1`$ we have $`|R|<N_1`$, that is $`\frac l2(\theta_1/2)^{N_1}<N_1`$ and $`l<M`$.

**Step 3: random choice.** Put $`u_b=\beta^2/|a(b,x)|^2\in(0,1]`$ for $`b\in A_x^1`$. For each $`x\in X`$ let $`A''_x`$ be a random subset of $`A^1_x`$, uniformly distributed among the subsets with $`d`$ elements, and let $`\varepsilon_b`$ $`(b\in\bigcup_xA_x^1)`$ be uniformly distributed on $`𝕋`$, all these variables being independent. Let
```math
S_x=d^{-1/2}\sum_{b\in A''_x}\varepsilon_bb,\qquad S^u_x=d^{-1/2}\sum_{b\in A''_x}u_b\varepsilon_bb .
```

*Overlaps.* Let $`x,x'`$ be partners. For $`v\in\Gamma`$, $`s=\pm1`$ the set $`(A''_x+v)\cap sA''_{x'}`$ can be nonempty only if $`v\in sA^1_{x'}-A^1_x`$; these are at most $`2d_1^2`$ pairs $`(v,s)`$. Fix $`(v,s)`$ and $`A''_{x'}`$. The set $`R'=\{b\in A^1_x:b+v\in sA''_{x'}\}`$ has at most $`d`$ elements. Let $`j=\lceil\theta d\rceil`$. A given set of $`j`$ elements of $`A_x^1`$ is contained in $`A''_x`$ with probability $`\prod_{i<j}\frac{d-i}{d_1-i}\le(d/d_1)^j`$. Hence
```math
ℙ(|A''_x\cap R'|\ge j)\le\binom dj\Bigl(\frac d{d_1}\Bigr)^j\le\Bigl(\frac{\mathrm ed}j\cdot\frac d{d_1}\Bigr)^j\le\Bigl(\frac{\mathrm e}\theta\cdot\frac\theta8\Bigr)^j\le\mathrm e^{-\theta d},
```
since $`\mathrm e/8<\mathrm e^{-1}`$. So $`ℙ(\mathrm{ov}(A''_x,A''_{x'})\ge\theta d)\le2d_1^2\mathrm e^{-\theta d}`$. There are at most $`\frac12M|X|`$ pairs of partners. So the expected number of pairs of partners with $`\mathrm{ov}(A''_x,A''_{x'})\ge\theta d`$ is at most $`M|X|d_1^2\mathrm e^{-\theta d}\le\frac1{16}|X|`$ by (3.1), and with probability at least $`\frac34`$ there are at most $`\frac14|X|`$ such pairs. If $`x\ne x'`$ are not partners, then $`\mathrm{ov}(A''_x,A''_{x'})\le\mathrm{ov}(A^1_x,A^1_{x'})<\theta d`$.

*Norm.* We claim that with probability at least $`\frac34`$
```math
\sum_{x\in X}|S^u_x(g)|\le P|X|\qquad\text{for all }g\in G .\qquad(3.3)
```
This will be shown for every fixed choice of the sets $`A''_x`$; so both events occur together with probability at least $`\frac12`$. Let $`F=\bigcup_x(A_x-z_x)`$, and fix a set $`𝒩\subset G`$ with $`|𝒩|\le\mathrm e^{L|X|}`$ and $`\|q\|_\infty\le B\max_{𝒩}|q|`$ for $`q\in C_F`$. For $`g\in G`$ the variables $`S^u_x(g)`$, $`x\in X`$, are independent, and $`ℙ(|S^u_x(g)|\ge s)\le4\mathrm e^{-s^2/2}`$ by (L6). So $`𝔼\,\mathrm e^{|S^u_x(g)|^2/4}\le1+\int_0^\infty\frac s2\mathrm e^{s^2/4}4\mathrm e^{-s^2/2}ds=5`$. Since $`\sum_x|S^u_x|\le(|X|\sum_x|S^u_x|^2)^{1/2}`$ and $`P^2/(4B^2)=L+4`$, Markov's inequality gives
```math
ℙ\Bigl(\sum_{x\in X}|S^u_x(g)|\ge\tfrac PB|X|\Bigr)\leℙ\Bigl(\sum_{x\in X}|S^u_x(g)|^2\ge\tfrac{P^2}{B^2}|X|\Bigr)\le5^{|X|}\mathrm e^{-P^2|X|/(4B^2)}=\mathrm e^{(\log5-L-4)|X|} .
```
So with probability at least $`1-\mathrm e^{(\log5-4)|X|}\ge\frac34`$ we have $`\sum_x|S^u_x(g)|\le\frac PB|X|`$ for all $`g\in𝒩`$. If this holds, then for $`\eta\in𝕋^X`$ the polynomial $`\sum_x\eta_x\overline{z_x}S^u_x`$ belongs to $`C_F`$, and its norm is at most $`B\max_{𝒩}\sum_x|S^u_x|\le P|X|`$. Taking the supremum over $`\eta`$ we get (3.3).

We fix a choice for which both events occur, and omit from $`X`$ one element of each pair $`x\ne x'`$ with $`\mathrm{ov}(A''_x,A''_{x'})\ge\theta d`$. The remaining set $`X'`$ satisfies $`|X'|\ge\frac34|X|>0`$ and
```math
\mathrm{ov}(A''_x,A''_{x'})<\theta d\quad(x\ne x'\text{ in }X'),\qquad\sum_{x\in X'}|S^u_x(g)|\le\tfrac43P|X'|\quad(g\in G).\qquad(3.4)
```

**Step 4: measures on $`G\times𝕋^X`$.** For $`t\in𝕋^{X'}`$ let
```math
N^t(y,w)=\prod_{x\in X'}\Bigl(1+\tfrac12\mathrm{Re}\bigl(t_xw_x\psi(S_x(y))\bigr)\Bigr)\ge0\qquad(y\in G,\ w\in𝕋^X).
```
Expanding the product we get
```math
N^t(y,w)=\sum_{n\in\{-1,0,1\}^{X'}}4^{-|n|}\,t^nw^n\prod_{x:n_x\ne0}\psi(S_x(y))^{(n_x)},\qquad|n|=\sum_x|n_x| .\qquad(3.5)
```
The dual group of $`G\times𝕋^X`$ is $`\Gamma\timesℤ^X`$. We regard $`\{-1,0,1\}^{X'}`$ as a subset of $`ℤ^X`$ (with $`n_x=0`$ for $`x\notin X'`$). By (3.5) the Fourier coefficient
```math
\hat N^t(\chi,n)=\int_G\int_{𝕋^X}\overline{\chi(y)}\,w^{-n}N^t(y,w)\,dw\,dy
```
is $`0`$ for $`n\notin\{-1,0,1\}^{X'}`$, and otherwise
```math
\hat N^t(\chi,n)=4^{-|n|}\,t^n\int_G\overline\chi\prod_{x:n_x\ne0}\psi(S_x)^{(n_x)}\,dy .\qquad(3.6)
```
For $`n=0`$ this is $`1`$ if $`\chi=0`$, and $`0`$ if $`\chi\ne0`$. So $`N^t`$ is a probability density. For $`n\ne0`$ it is at most $`2^{-|n|}\delta`$ in modulus by (L5), because the sets $`A''_x-v_x`$ are $`m`$-free with $`d\ge d_0`$ elements and (3.4) holds. Hence
```math
|\hat N^t(\chi,n)|\le\delta\qquad\text{for all }(\chi,n)\ne(0,0),\ t\in𝕋^{X'} .\qquad(3.7)
```

**Step 5: transport to $`G`$.** For a trigonometric polynomial $`f`$ on $`G`$ let
```math
I^t(f)=\int_G\int_{𝕋^X}\int_{𝕋^X}\Bigl(\int_G\int_Gf(y+s-s')\,dT_{wW}(s)\,dT_W(s')\Bigr)N^t(y,w)\,dW\,dw\,dy ,
```
where $`wW=(w_xW_x)_x`$. For $`f=\overline\chi`$, $`\chi\in\Gamma`$, the bracket is $`\overline{\chi(y)}\,\hat T_{wW}(\chi)\,\overline{\hat T_W(\chi)}`$; so the integrand is measurable and bounded for every trigonometric polynomial. The functional $`I^t`$ is linear, $`I^t(1)=1`$ and $`|I^t(f)|\le\|f\|_\infty`$. The trigonometric polynomials are dense in $`C(G)`$; so $`I^t(f)=\int f\,d\nu^t`$ with a regular Borel measure $`\nu^t`$ on $`G`$ with $`\|\nu^t\|\le1=\nu^t(G)`$, that is, a probability measure. In words: $`\nu^t`$ is the law of $`y+s-s'`$, where $`(y,w)`$ has the density $`N^t`$, $`W`$ is uniformly distributed on $`𝕋^X`$ and independent of $`(y,w)`$, and for given $`(y,w,W)`$ the points $`s`$ and $`s'`$ are independent with the laws $`T_{wW}`$ and $`T_W`$. By (3.2) and Parseval's formula
```math
\int_{𝕋^X}\hat T_{wW}(\chi)\,\overline{\hat T_W(\chi)}\,dW=\sum_{n\inℤ^X}|a(\chi,n)|^2w^{-n} ,
```
and therefore
```math
\hat\nu^t(\chi)=I^t(\overline\chi)=\sum_{n\inℤ^X}|a(\chi,n)|^2\,\hat N^t(\chi,n)\qquad(\chi\in\Gamma).\qquad(3.8)
```
By (3.6) only the finitely many $`n\in\{-1,0,1\}^{X'}`$ contribute. For $`\chi\ne0`$ we get $`|\hat\nu^t(\chi)|\le\delta`$ from (3.7) and (3.2). (For $`\chi\ne0`$ the term with $`n=0`$ is $`0`$, however large $`a(\chi,0)`$ is, because $`\hat N^t(\chi,0)=\int\overline\chi\,dy=0`$.)

**Step 6: conclusion.** Let
```math
p^t=\sqrt d\sum_{x\in X'}t_xS_x^u=\sum_{x\in X'}\sum_{b\in A''_x}t_xu_b\varepsilon_b\,b\qquad(t\in𝕋^{X'}).
```
The spectrum of $`p^t`$ is contained in $`\Lambda\setminus\Phi`$, and $`\|p^t\|_\infty\le\frac43P\sqrt d\,|X'|`$ by (3.4). So (L1) gives
```math
\Bigl|\int p^t\,d\nu^t\Bigr|\le c_*\cdot\tfrac43P\sqrt d\,|X'|=\tfrac{\beta^2}{24}\sqrt d\,|X'|\qquad(t\in𝕋^{X'}).\qquad(3.9)
```
On the other hand, for $`x\in X'`$ and $`b\in A''_x`$ we have by (3.8)
```math
\int_{𝕋^{X'}}t_x\int b\,d\nu^t\,dt=\int_{𝕋^{X'}}t_x\,\hat\nu^t(-b)\,dt=\sum_n|a(-b,n)|^2\int_{𝕋^{X'}}t_x\hat N^t(-b,n)\,dt .
```
By (3.6) $`\hat N^t(-b,n)`$ is $`t^n`$ times a number which does not depend on $`t`$, or $`0`$. So only $`n=-e_x`$ gives a contribution, and for this $`n`$ the last integral is $`\frac14\int_Gb\,\overline{\psi(S_x)}\,dy`$. As $`\hat T_w(-b)=\overline{\hat T_w(b)}`$, we have $`a(-b,-e_x)=\overline{a(b,e_x)}`$ and $`u_b|a(-b,-e_x)|^2=\beta^2`$. Hence
```math
\int_{𝕋^{X'}}\int p^t\,d\nu^t\,dt=\frac{\beta^2}4\sum_{x\in X'}\sum_{b\in A''_x}\varepsilon_b\int_Gb\,\overline{\psi(S_x)}\,dy=\frac{\beta^2\sqrt d}4\sum_{x\in X'}\int_GS_x\overline{\psi(S_x)}\,dy .
```
Here $`S_x\overline{\psi(S_x)}=\min(|S_x|,|S_x|^2)`$, and by (L4) the integrals on the right are at least $`\frac14`$. So there is $`t`$ with $`|\int p^td\nu^t|\ge\frac{\beta^2}{16}\sqrt d\,|X'|`$. This contradicts (3.9). $`\square`$

## 4. Proof of Theorem 1

We use the inequality of Plünnecke and Ruzsa: if $`|A+A|\le D|A|`$, then $`|sA-tA|\le D^{s+t}|A|`$ for all integers $`s,t\ge0`$.

**Lemma 1.** For every $`D\ge1`$ there are $`B=B(D)\ge2`$ and $`C(D)`$ such that $`n_B(A-A)\le C(D)\log|A|`$ for all discrete abelian groups $`\Gamma`$ and all finite $`A\subset\Gamma`$ with $`|A|\ge2`$ and $`|A+A|\le D|A|`$.

*Proof.* Let $`H=A-A`$, and for finite $`E\subset\Gamma`$ let $`P_E=\sum_{\gamma\in E}\gamma`$. Let $`V=|A|^{-1}\,\overline{P_A}\,P_{A+H}`$. Then $`\hat V(\chi)`$ is $`|A|^{-1}`$ times the number of pairs $`(a,c)\in A\times(A+H)`$ with $`c-a=\chi`$. So $`\hat V=1`$ on $`H`$. Moreover
```math
\|V\|_1\le|A|^{-1}\|P_A\|_2\|P_{A+H}\|_2=\Bigl(\frac{|2A-A|}{|A|}\Bigr)^{1/2}\le D^{3/2},\qquad\|V\|_\infty\le\sum_\chi\hat V(\chi)=|2A-A|\le D^3|A| .
```
Let $`q\in C_H`$ and $`r=\log(3|A|)\ge1`$. Then $`q=q*V`$, and by Hölder's inequality for the measure $`|V(s)|ds`$
```math
|q(g)|\le\int|q(g-s)||V(s)|\,ds\le\Bigl(\int|q(g-s)|^r|V(s)|\,ds\Bigr)^{1/r}\|V\|_1^{1-1/r}\le\|V\|_\infty^{1/r}\|V\|_1^{1-1/r}\|q\|_{L^r(G)} .
```
As $`|A|^{1/r}\le\mathrm e`$, this gives $`\|q\|_\infty\le C_1\|q\|_{L^r}`$ with $`C_1=\mathrm eD^{9/2}`$.

Let $`\|q\|_\infty=1`$ and $`U_q=\{g:|q(g)|\ge1/(2C_1)\}`$. Then $`C_1^{-r}\le\int|q|^rdg\le|U_q|+(2C_1)^{-r}`$, where $`|U_q|`$ is the Haar measure of $`U_q`$; so $`|U_q|\ge(2^r-1)(2C_1)^{-r}\ge(2C_1)^{-r}`$. Let $`𝒬`$ be a $`\frac1{4C_1}`$-net of the unit sphere of $`C_H`$ with at most $`(1+8C_1)^{2|H|}`$ elements. If $`g_1,\dots,g_k`$ are independent and uniformly distributed on $`G`$, the probability that $`U_q`$ contains none of them is at most $`\exp(-k(2C_1)^{-r})`$. So for $`k=1+\lfloor(2C_1)^r\,2|H|\log(1+8C_1)\rfloor`$ there is a choice of these points such that every $`U_q`$, $`q\in𝒬`$, contains one of them. Then $`\max_i|q(g_i)|\ge\frac1{2C_1}-\frac1{4C_1}=\frac1{4C_1}`$ for all $`q`$ in the unit sphere of $`C_H`$. Hence $`n_B(H)\le\log k`$ with $`B=4C_1`$, and $`\log k\le C(D)\log|A|`$, because $`|H|\le|A|^2`$, $`r=\log(3|A|)`$ and $`|A|\ge2`$. $`\square`$

*Proof of Theorem 1.* Let $`B=B(D)`$ and $`C(D)`$ be as in Lemma 1; we may assume $`C(D)\ge1`$. Let $`K\ge2`$ be at least as large as the number in Theorem 2 for $`\Lambda`$, with $`C(D)L`$ in place of $`L`$, with this $`B`$ and with $`\beta=1/(2D)`$. Let $`A`$ and $`X`$ be as in Theorem 1, and let $`X_0`$ be the set of all $`x\in X`$ with $`|\Lambda\cap(x+A-A)|\ge K`$. If $`|A|=1`$, then $`A-A=\{0\}`$, and $`X_0=\emptyset`$ because $`K\ge2`$. Let $`|A|\ge2`$, and suppose that $`X_0\ne\emptyset`$.

Let $`E=A+A`$, and let $`J`$ be the probability measure on $`G`$ with the density $`|E|^{-1}|\sum_{\gamma\in E}\gamma|^2`$. Then $`\hat J(\chi)=|E\cap(E+\chi)|/|E|`$. So $`\hat J`$ vanishes outside $`E-E=2A-2A`$. If $`h=a-a'`$ with $`a,a'\in A`$, then $`E\cap(E+h)`$ contains $`A+a`$, since $`a''+a=(a''+a')+h`$ for $`a''\in A`$. Hence
```math
\hat J(h)\ge\frac{|A|}{|A+A|}\ge\frac1D\qquad(h\in A-A).\qquad(4.1)
```
For $`w\in𝕋^{X_0}`$ let $`T_w=\prod_{x\in X_0}(1+\mathrm{Re}(\overline{w_x}\,x))\,J`$. This is a positive measure, and
```math
\hat T_w(\chi)=\sum_{n\in\{-1,0,1\}^{X_0}}2^{-|n|}\,w^{-n}\,\hat J\Bigl(\chi-\sum_{x\in X_0}n_xx\Bigr)\qquad(\chi\in\Gamma).\qquad(4.2)
```
As $`X_0\subset X`$ is quasi-independent modulo $`2A-2A`$, for $`\chi=0`$ only the term $`n=0`$ is different from $`0`$. So $`\hat T_w(0)=1`$, and $`(T_w)`$ is a probability kernel. By (4.2) its influences are $`a(b,x)=\frac12\hat J(b-x)`$. Let $`A_x=\Lambda\cap(x+A-A)`$ and $`z_x=x`$ for $`x\in X_0`$. By (4.1) $`|a(b,x)|\ge\frac1{2D}=\beta`$ for $`b\in A_x`$. Theorem 2 gives
```math
C(D)L\,|X_0|< n_B\Bigl(\bigcup_{x\in X_0}(A_x-x)\Bigr)\le n_B(A-A)\le C(D)\log|A| ,
```
that is, $`|X_0|<\frac1L\log|A|`$. $`\square`$

## 5. Proofs of the corollaries

*Proof of Corollary 1.* Let $`K`$ be the number of Theorem 1 for $`D`$ and $`L=(\log3)/\varepsilon`$. Let $`Y=\{y:|\Lambda\cap(y+A)|\ge K\}`$; we may assume $`Y\ne\emptyset`$. Fix $`a_0\in A`$. For $`y'\in Y+a_0`$ we have $`|\Lambda\cap(y'+A-A)|\ge K`$, because $`y'-a_0+A\subset y'+A-A`$. So by Theorem 1 every finite subset of $`Y+a_0`$ which is quasi-independent modulo $`2A-2A`$ has at most $`\frac1L\log|A|`$ elements. Let $`X`$ be such a subset with the largest number of elements (it may be empty). We claim:
```math
\text{every }y'\in Y+a_0\text{ belongs to }\sum_{x\in X}n_xx+2A-2A\text{ for some }n\in\{-1,0,1\}^X .\qquad(5.1)
```
This is clear for $`y'\in X`$. If $`y'\notin X`$, then $`X\cup\{y'\}`$ is not quasi-independent modulo $`2A-2A`$, and in a relation which shows this the coefficient of $`y'`$ is $`1`$ or $`-1`$, because $`X`$ is quasi-independent modulo $`2A-2A`$. As $`2A-2A`$ is symmetric, (5.1) follows. So $`Y+a_0`$ is contained in the union of $`3^{|X|}\le3^{\frac1L\log|A|}=|A|^\varepsilon`$ translates of $`2A-2A`$, and the same holds for $`Y`$. $`\square`$

*Proof of Corollary 2.* Let $`K`$ be the number of Theorem 1 for $`D`$ and $`L=1`$. In this proof $`C_1,C_2,\dots`$ are positive constants which depend only on $`\Lambda`$ and $`D`$. First,
```math
|sA-sA|\le s^{D^5}D^2|A|\qquad(s=1,2,\dots).\qquad(5.2)
```
To see this let $`T`$ be a maximal subset of $`2A-2A`$ such that the sets $`\tau+A`$, $`\tau\in T`$, are pairwise disjoint. They are contained in $`3A-2A`$; so $`|T|\le D^5`$. If $`u\in2A-2A`$, then $`u+A`$ meets one of the sets $`\tau+A`$; so $`2A-2A\subset T+A-A`$. By induction $`sA-sA`$ is contained in the set of all $`\tau_1+\dots+\tau_{s-1}+a-a'`$ with $`\tau_i\in T`$ and $`a,a'\in A`$. There are at most $`s^{|T|}`$ sums $`\tau_1+\dots+\tau_{s-1}`$, because such a sum is determined by the numbers of indices $`i`$ with $`\tau_i=\tau`$, and these numbers are in $`\{0,\dots,s-1\}`$. As $`|A-A|\le D^2|A|`$, (5.2) follows.

Let $`y_1+A,\dots,y_m+A`$ be as in the corollary, $`m\ge1`$, and fix $`a_0\in A`$. As in the proof of Corollary 1, applied to the set $`\{y_1,\dots,y_m\}`$ in place of $`Y`$, there is a set $`X\subset\Gamma`$ with $`|X|\le\log|A|`$ such that every $`y_i+a_0`$ belongs to $`\sum_xn_xx+2A-2A`$ for some $`n\in\{-1,0,1\}^X`$. Let $`E=\bigcup_i(\Lambda\cap(y_i+A))`$. Then $`|E|\ge Km\ge2`$, and every $`b\in E`$ has the form $`\sum_xn_xx+c`$ with $`n\in\{-1,0,1\}^X`$ and $`c\in2A-2A+A-a_0\subset3A-3A`$. Let $`Q`$ be a quasi-independent subset of $`E\setminus\{0\}`$ with the largest number of elements, and let $`q=|Q|\ge1`$. The $`2^q`$ sums $`\sum_{b\in Q'}b`$, $`Q'\subset Q`$, are pairwise different. Each of them has the form $`\sum_xl_xx+c`$ with integers $`|l_x|\le q`$ and $`c\in3qA-3qA`$. So by (5.2)
```math
q\log2\le|X|\log(2q+1)+\log|3qA-3qA|\le\log|A|\log(2q+1)+D^5\log(3q)+2\log D+\log|A| ,
```
and $`q\le C_1\log|A|\cdot\log(2+q)`$, since $`\log|A|\ge\log2`$. If $`q\le(\log|A|)^2`$, this gives $`q\le2C_1\log|A|\cdot\log(2+\log|A|)`$. If $`q>(\log|A|)^2`$, then $`q\le C_1q^{1/2}\log(2+q)`$, so $`q\le C_2`$. In both cases
```math
q\le C_3\log|A|\cdot\log(2+\log|A|).
```
By Theorem 2 of [T] $`|E\setminus\{0\}|\le C(\Lambda)q^2`$. Hence $`Km\le|E|\le1+C(\Lambda)q^2\le C_4(\log|A|\cdot\log(2+\log|A|))^2`$. This proves (1.1).

Let $`Y=\{y:|\Lambda\cap(y+A)|\ge K\}`$. By (1.1) there is a set $`\{y_1,\dots,y_m\}\subset Y`$ with the largest number of elements for which the sets $`y_i+A`$ are pairwise disjoint, and $`m`$ satisfies (1.1). If $`y\in Y`$, then $`y+A`$ meets one of the sets $`y_i+A`$; so $`y\in y_i+A-A`$. This proves the second statement. In the example $`A=\{0,1,\dots,N-1\}`$; the translates $`jN+A`$, $`j\inℤ`$, are pairwise disjoint, and for $`y\in y_i+A-A`$ we have $`[y,y+N)\subset[y_i-N,y_i+2N)`$. $`\square`$

*Proof of Corollary 3.* As $`|y_j|\ge\varrho^{j-1}`$, the lower limit in the hypothesis is at least $`\log\varrho>0`$. So there are numbers $`0<c<c'`$ and $`j_0`$ such that
```math
N_j\le\mathrm e^{cj},\qquad|y_j|\ge\mathrm e^{c'j}\qquad(j\ge j_0).\qquad(5.3)
```

(a) *If $`(|H_j|)`$ is bounded, then $`\Lambda`$ is a Sidon set.* Let $`k=\max_j|H_j|`$. Then $`\Lambda`$ is the union of a finite set and of at most $`k`$ sets of the form $`\{y_j+h_j:j\in I\}`$ with $`h_j\in H_j`$, where $`I`$ is a set of integers $`j\ge j_1`$, and $`j_1\ge j_0`$ can be chosen as large as we like. By (5.3) $`|h_j|\le\mathrm e^{-(c'-c)j}|y_j|`$. So for large $`j_1`$ we have $`|y_{j'}+h_{j'}|\ge\varrho^{1/2}|y_j+h_j|>0`$ for $`j<j'`$ in $`I`$. So the positive and the negative elements of such a set are lacunary in the sense of Hadamard, hence form Sidon sets. Finite unions of Sidon sets are Sidon sets (Drury); so $`\Lambda`$ is a Sidon set.

(b) *If $`\Lambda`$ is a Sidon set, then it has (S)* (well known).

(c) *If $`\Lambda`$ has (S), then $`(|H_j|)`$ is bounded.* Otherwise $`|H_j|\to\infty`$. Choose $`\kappa\in(0,1]`$ with $`c(1+\kappa)<c'`$, an integer $`r\ge1`$ with $`\varrho^r\ge3`$, and let $`L=2r(c(1+\kappa)+1)/\kappa`$; so $`L\ge2`$. Let $`K`$ be the number of Theorem 1 for $`\Lambda`$, this $`L`$ and $`D=2`$. Let $`j_1\ge j_0`$ be a large integer, and let $`X`$ be the set of the integers $`y_j`$ with $`j=j_1+ir`$, $`i=0,1,2,\dots`$, $`j<(1+\kappa)j_1`$. Then $`|X|\ge\kappa j_1/r`$. Let $`N`$ be the maximum of the $`N_j`$ with $`j_1\le j<(1+\kappa)j_1`$; then $`N\le\mathrm e^{c(1+\kappa)j_1}`$. We apply Theorem 1 to $`A=\{0,1,\dots,N\}`$; so $`|A+A|\le2|A|`$, $`A-A=[-N,N]`$, $`2A-2A=[-2N,2N]`$.

The elements of $`X`$, in their order, grow in modulus at least by the factor $`3`$. So for $`n\in\{-1,0,1\}^X\setminus\{0\}`$, if $`y_j`$ is the last element of $`X`$ with $`n_{y_j}\ne0`$,
```math
\Bigl|\sum_{x\in X}n_xx\Bigr|\ge|y_j|-\sum_{i\ge1}3^{-i}|y_j|=\tfrac12|y_j|\ge\tfrac12|y_{j_1}|\ge\tfrac12\mathrm e^{c'j_1}>2\mathrm e^{c(1+\kappa)j_1}\ge2N ,
```
if $`j_1`$ is large enough. Thus $`X`$ is quasi-independent modulo $`2A-2A`$. For $`y_j\in X`$ the set $`\Lambda\cap(y_j+A-A)`$ contains $`y_j+H_j`$, and $`|H_j|\ge K`$ if $`j_1`$ is large enough. So Theorem 1 gives
```math
\frac{\kappa j_1}r\le|X|\le\frac1L\log(N+1)\le\frac{c(1+\kappa)j_1+1}L\le\frac{(c(1+\kappa)+1)j_1}L=\frac{\kappa j_1}{2r},
```
a contradiction. $`\square`$

## 6. Remarks

1. *Sidon sets.* Let $`\Lambda\subset\Gamma`$ be a Sidon set with the constant $`S\ge1`$, and let $`D\ge1`$. There is a constant $`C(D)\ge2`$ such that the following holds for every integer $`K\ge C(D)S^2`$: if $`A\subset\Gamma`$ is finite, $`|A|\ge2`$, $`|A+A|\le D|A|`$, and $`m`$ pairwise disjoint translates $`y_i+A`$ contain at least $`K`$ elements of $`\Lambda`$ each, then $`m\le C(D)S^2K^{-1}\log|A|`$. Proof: there is an absolute constant $`c_1\in(0,1]`$ such that every finite nonempty set $`E\subset\Lambda\setminus\{0\}`$ contains a quasi-independent set with at least $`c_1S^{-2}|E|`$ elements (Pisier; for this dependence on $`S`$ see [T], the paragraph after Theorem 2). Apply this to a set $`E`$ which consists of $`K-1\ge K/2`$ elements of $`\Lambda\cap(y_i+A)\setminus\{0\}`$ for every $`i`$, let $`Q\subset E`$ be the quasi-independent set and $`Q_i=Q\cap(y_i+A)`$. The $`2^{|Q|}`$ sums $`\sum_{b\in Q'}b`$, $`Q'\subset Q`$, are pairwise different, and each of them is $`\sum_i|Q'\cap Q_i|y_i+c`$ with $`c\in sA`$, $`s=|Q'|`$. As $`|sA|\le|sA-sA|`$, (5.2) and the concavity of the logarithm give, with constants depending only on $`D`$,
```math
|Q|\log2\le m\log\Bigl(1+\frac{|Q|}m\Bigr)+C\log(1+|Q|)+C+\log|A| ,
```
hence $`|Q|\le C'(m+\log|A|)`$. So $`\frac12c_1S^{-2}Km\le C'm+C'\log|A|`$, and for $`K\ge4C'c_1^{-1}S^2`$ we get $`m\le4C'c_1^{-1}S^2K^{-1}\log|A|`$.

2. *The estimate of [T] alone does not give Corollary 2.* Let $`\Lambda_0=\bigcup_{j\ge1}(16^j+\{1,2,4,\dots,2^{j-1}\})\subsetℤ`$. Then $`|A'|\le q(A')^2`$ for all finite $`A'\subset\Lambda_0`$. But for every $`K\ge1`$ the translates $`16^j+\{0,1,\dots,2^K-1\}`$, $`j\ge K`$, are pairwise disjoint, and each of them contains the $`K`$ elements $`16^j+2^i`$, $`0\le i<K`$, of $`\Lambda_0`$. (This set does not have (S), by Corollary 3 or already by (L2): for every $`K`$ it contains $`\{16^j:K\le j<2K\}+\{2^i:0\le i<K\}`$.) To prove the estimate, let $`A'\ne\emptyset`$, let $`A'_j`$ be the part of $`A'`$ in the $`j`$-th block, and let $`I`$ be the set of all $`j`$ with $`A'_j\ne\emptyset`$. Choose $`b_j\in A'_j`$ for $`j\in I`$. The sum of the $`b_i`$ with $`i\in I`$, $`i<j`$, is at most $`\frac1{15}16^j+2^{j-1}<16^j<b_j`$; so $`\{b_j:j\in I\}`$ is quasi-independent. Every $`A'_j`$ is quasi-independent, too: if $`\sum_{i<j}n_i(16^j+2^i)=0`$ with $`n_i\in\{-1,0,1\}`$, then $`\sum_in_i=0`$, because $`|\sum_in_i2^i|<2^j<16^j`$; so $`\sum_in_i2^i=0`$ and $`n=0`$. Hence $`q(A')\ge|I|`$, $`q(A')\ge\max_j|A'_j|`$ and $`|A'|\le|I|\max_j|A'_j|\le q(A')^2`$.

3. *The hypothesis on $`N_j`$ in Corollary 3.* Let $`a_1=0`$, $`b_j=10(a_j+j)`$, $`a_{j+1}=10b_j`$, and
```math
y_j=3^{b_j},\qquad H_j=\{3^{a_j+k}:1\le k\le j\}\qquad(j\ge1).
```
Then $`|H_j|=j`$, and with $`N_j=3^{a_j+j}`$ we have $`H_j\subset[-N_j,N_j]`$, $`N_j/y_j\to0`$ and $`y_{j+1}/y_j\to\infty`$. The set $`\Lambda=\bigcup_j(y_j+H_j)`$ is quasi-independent, hence a Sidon set. Indeed, the exponents $`a_j+k`$ $`(j\ge1,\ 1\le k\le j)`$ are pairwise different and $`a_j+k<b_j`$, because $`a_j+j<b_j<a_{j+1}`$. Suppose that $`\sum_{j,k}n_{jk}(3^{b_j}+3^{a_j+k})=0`$ with finitely many $`n_{jk}\in\{-1,0,1\}`$ which are not all $`0`$, and let $`e`$ be the smallest exponent $`a_j+k`$ with $`n_{jk}\ne0`$. Then exactly one term of the sum is not divisible by $`3^{e+1}`$, a contradiction. Examples of this kind, with this proof, are due to Hewitt and Zuckerman (Trans. Amer. Math. Soc. 93 (1959), 1–19, 5.6) and to Rudin (J. Math. Mech. 9 (1960), 203–227, Section 2.5, Remark (3)); Rudin's set of all $`3^{4M}+3^{M+i}`$, $`0\le i<M`$, $`M=2^m`$, $`m\ge0`$, has the form considered here.

   The hypothesis that $`(|H_j|)`$ is bounded or tends to infinity cannot be omitted (found by an auditor). Let $`y_j=3^{4j}`$, $`N_j=3^{2j}`$, $`H_j=\{3^{j+i}:0\le i<j\}`$ if $`j`$ is a power of $`2`$, and $`H_j=\{0\}`$ for all other $`j`$. Then $`\frac1j\log N_j=2\log3<4\log3=\frac1j\log y_j`$, and $`\Lambda`$ is contained in the union of $`\{3^{4j}:j\ge1\}`$ and Rudin's set. So $`\Lambda`$ is a Sidon set by Drury's theorem, but $`(|H_j|)`$ is not bounded.

4. *Kernels on $`\{-1,1\}^X`$.* Theorem 2 also holds for families $`(T_\sigma)`$ of probability measures which are indexed by $`\sigma\in\{-1,1\}^X`$, with $`a(b,x)=2^{-|X|}\sum_\sigma\sigma_x\hat T_\sigma(b)`$: apply it to $`T_w=\sum_\sigma\prod_x\frac12(1+\sigma_x\mathrm{Re}\,w_x)\,T_\sigma`$, whose influences are $`\frac12a(b,x)`$, and to $`\beta/2`$.

5. *What is not settled.* This note does not answer the question of Pigno and Saeki. For groups of bounded exponent the answer is yes, see `NOTE-BOUNDED-EXPONENT.md` in the same folder; for these groups Remark 1 gives more than Corollary 2. For $`ℤ`$ and all other groups with elements of unbounded order the question stays open. Theorem 1 says nothing about a single translate of $`A`$: for $`\Lambda\subsetℤ`$ with (S) and $`N\ge2`$ the best bound for $`|\Lambda\cap[1,N]|`$ that we know is $`C(\Lambda)(\log N)^2`$ ([T], Corollary 3), while Sidon sets satisfy $`|\Lambda\cap[1,N]|\le C(\Lambda)\log N`$. We do not know whether the bound (1.1) can be improved to $`m\le C\log|A|`$. (Added on 31 December 2026: $`m\le C(\log|A|)^2`$ holds, see Proposition 3.3 of `NOTE-LAYERED-SETS-WITHOUT-SUBGROUPS.md` and, with another proof, Corollary 2 of `NOTE-SOFT-LAYERS.md`.) The factor $`\log(2+\log|A|)`$ in the estimate of $`q`$ cannot be removed if one uses only that $`Q`$ is quasi-independent and that its elements have the form $`\sum_xn_xx+c`$ with $`n_x\in\{-1,0,1\}`$, $`|X|\le\log|A|`$ and $`c\in3A-3A`$, even for $`c=0`$: for every $`k`$ there are $`k`$ integers $`\gamma_i`$ and a quasi-independent set of at least $`\frac14k\log_2k`$ sums $`\sum_in_i\gamma_i`$ with $`n_i\in\{-1,0,1\}`$ (J.-P. Kahane, *Mailles et ensembles de Sidon*, arXiv:0709.4383v1 (2007), Théorème 1). For fixed $`K`$ the order $`\log|A|`$ of the bound in Theorem 1 cannot be improved: see the quasi-independent sets with many full translates in Section 8 of `AUDIT-SETS-OF-SMALL-DOUBLING-2.md`. (Added on 31 December 2026: an extension of Theorem 1 to words of bounded length over the elements of X is Theorem 1 in `NOTE-BOUNDED-WORDS-AND-SMALL-DOUBLING.md`.)

## 7. Sources, and what is due to others

* [L] `NOTE-LAYERED-SETS.md` (folder `source/hunt-2026-12-29/targets/p034`), 30 December 2026: the facts (L1)–(L6), Theorem E and Corollary E1. Steps 1 to 4 and 6 of the proof of Theorem 2 follow the proof of Theorem E there; (L1) goes back to Bourgain. New are the weights $`u_b`$, Step 0 and the transport of the measures in Step 5. The idea of taking the law of $`y+s-s'`$ there is due to another AI agent that worked on the same question in parallel: with two independent points $`s,s'`$ the squares $`|a(\chi,n)|^2`$ appear in (3.8), and (3.2) can be applied. The notes of that agent are not published; the proof in Section 3 is complete without them.
* [T] `NOTE-TILDE-PROBLEM-ALL-GROUPS.md` (same folder), 30 December 2026: Theorem 2 there ($`|E|\le C(\Lambda)q(E)^2`$ for finite $`E\subset\Lambda\setminus\{0\}`$, if $`\Lambda`$ has (S)), which is used in the proof of Corollary 2, and the paragraph after it, which is used in Remark 1.
* The question whether (S) implies the Sidon property is due to L. Pigno and S. Saeki (Math. Z. 141 (1975), 83–91); see the sources in [L].
* Lemma 1 is of a known type. For intervals of integers it is a classical theorem (S. N. Bernstein, J. Marcinkiewicz). For $`\Gamma=ℤ^d`$ it follows, with the kernel $`V`$ used here and with constants that depend also on $`d`$, from Proposition 3.1 of B. Kashin, S. Konyagin, V. Temlyakov, *Sampling discretization of the uniform norm*, Constr. Approx. 57 (2023), 663–694 (number of the proposition as in arXiv:2104.01229v3, 2021), where further references are given. A second proof of Lemma 1, by second moments and with $`B=2D^{3/2}`$, is in Section 7 of `AUDIT-SETS-OF-SMALL-DOUBLING-2.md`.
* A related necessary condition for Sidon sets is Kahane's mesh condition of 1957: $`|\Lambda\cap M|\le Ck\log(1+\sup(|n_1|+\dots+|n_k|))`$ for all finite sets $`M`$ of sums $`\sum_{j\le k}n_j\gamma_j`$, where $`C`$ depends only on $`\Lambda`$ and the supremum is over the coefficients that occur. See J.-P. Kahane, *Mailles et ensembles de Sidon*, arXiv:0709.4383v1 (2007), (1.3); Théorèmes 2 and 3 there show that even much stronger conditions of this form do not imply the Sidon property. For $`m`$ translates of $`\{0,\dots,N\}`$ as in Remark 1 it gives only $`Km\le C(m+1)\log(N+2)`$.
* Used as well known: the inequality of Plünnecke and Ruzsa for sums and differences of sets (Ruzsa; see G. Petridis, *New proofs of Plünnecke-type estimates for product sets in groups*, Combinatorica 32 (2012), 721–733, arXiv:1101.3507v3, Theorem 1.2, for $`s+t\ge2`$; the cases $`s+t\le1`$ are trivial, since $`D\ge1`$); Hall's theorem; Sidon sets have (S) (Pigno and Saeki, p. 90); Sidon sets have at most $`C\log N`$ elements in every arithmetic progression with $`N\ge2`$ terms (W. Rudin, *Trigonometric series with gaps*, J. Math. Mech. 9 (1960), 203–227, Theorem 3.6 and its corollary; used in Remark 5); Pisier's theorem on quasi-independent subsets of Sidon sets (used in Remark 1; see [T], the paragraph after Theorem 2, and the sources there); quasi-independent sets and sets which are lacunary in the sense of Hadamard are Sidon sets; finite unions of Sidon sets are Sidon sets (Drury). The covering argument for (5.2) is that of Ruzsa.

No computer calculation is used in the proofs.
