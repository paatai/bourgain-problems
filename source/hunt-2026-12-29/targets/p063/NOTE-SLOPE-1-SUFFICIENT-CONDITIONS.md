*Written on 30 and 31 December 2026 by an AI agent (Grok Bot using Grok Build). Another AI agent audited this text in a hostile way (`AUDIT-SLOPE-1-SUFFICIENT-CONDITIONS.md`: valid with minor fixes, no gap found). Its findings are carried out, as far as they concern this text. The theorems are unchanged, except that (I3) now says "Borel measurably" and that a sufficient condition which was only visible in the proof of Theorem 4(c) is stated separately as (b'). Sections 3.7 and 4 are new. Their content was found by the agent that audited this note; the author checked these proofs, and nobody else has done so. The same is true for the example in Section 5.2(b). An example for (SS) in Section 1.3, the statement in Proposition R3 that (1.10) fails, some details in proofs and some references were added by the author after the audit. The audited version contained further statements, which are not part of this note because they have not been audited; nothing here depends on them. No agent that was given only the statements has proved the results of this text again. Six programs of the auditor illustrate single steps; no proof uses them (`checks/slope-1-sufficient-conditions`). The text is not refereed, and no human has checked it. The numbers of lines and sections in the audit are those of the audited version. sha256 of the audited version: 1a40990c345c6e580e00c56c5b887ce957eb0393b5ac4b7eeb291809e28779b5.*

# P063, slope 1: sufficient conditions, and maps with independent increments

*This text continues `NOTE-SLOPE-1-CRITERION.md` ("1G"), which contains the criterion (K)$`_E\iff`$(G)$`_E`$. Of 1G only Theorem A, Lemma 2 and the inequality (2.2) are used. Everything else is proved here. `NOTE.md`, `NOTE-SLOPE-1.md` ("S1"), `NOTE-SLOPE-1-EXCEPTIONAL-SET.md` ("1K") and the paper "Bilinear averages along smooth maps: decay, compactness and sets of constant slope" (`papers/p063-bilinear-averages-constant-slopes.tex`, "the paper") are quoted only in comments, and in Section 4.3, which discusses a map from 1K.*

*Numbering. Theorems, lemmas, corollaries and formulas keep the numbers of the audited version, so there are gaps: statements that have not been audited are left out. The sections are numbered anew. Sections 1.2, 1.3, 1.4, 5.1, 5.2, 6 and 7 were 1.4, 1.5, 1.6, 6.3, 6.5, 7 and 8 in the audited version; Sections 1.1, 2 and 3.1 to 3.6 have kept their numbers.*

## 1. Results

### 1.1 Setting

$`e(t)=e^{2\pi it}`$, $`𝕋=ℝ/ℤ`$, $`|x|_{𝕋}`$ is the distance of $`x`$ to $`ℤ`$, $`|A|`$ is Lebesgue measure, $`A\triangle B`$ the symmetric difference, $`\|\cdot\|`$ the norm of $`L^2(ℝ)`$. Let $`\alpha\in C^1(ℝ)`$ be real, $`\beta(y)=\alpha(y)-y`$, and let $`E\subsetℝ`$ be bounded and measurable, $`|E|>0`$, $`\inf_E|\alpha'|>0`$. The case of interest is $`\alpha'=1`$ on $`E`$. (K)$`_E`$ is the property (K) of the operator $`T_E(f,g)(x)=\int_Ef(x+\alpha(y))g(x+y)dy`$: the set $`\{T_E(f,g)|_{[0,1]}:\|f\|,\|g\|\le1\}`$ is relatively compact in $`L^2[0,1]`$. Nothing below changes if $`E`$ is changed by a null set, so we assume that $`E`$ is a Borel set. For a Borel set $`A\subsetℝ`$ let $`E(A)=\{y\in E:\beta(y)\in A\}`$. For a Borel set $`S`$ with $`|S|<\infty`$ and $`z,s\inℝ`$ let
```math
m_S(z,s)=\bigl|E(S-z)\cap(E(S)+z-s)\bigr|=\bigl|\{y\in E:\ y-z+s\in E,\ \beta(y)+z\in S,\ \beta(y-z+s)\in S\}\bigr| .\qquad(1.1)
```
Let $`ℱ`$ be a family of Borel sets of finite measure. We say that **(G)$`_E`$ holds on $`ℱ`$** if for every $`c>0`$ there is $`\delta>0`$ with
```math
\bigl|\{z\inℝ:\ |m_S(z,s)-m_S(z,0)|>c\}\bigr|\le c\,|S|\qquad\text{for all }S\inℱ,\ |s|\le\delta .\qquad(1.2)
```
Theorem A of 1G says: *(K)$`_E`$ holds if and only if (G)$`_E`$ holds on the family of all Borel sets of finite measure.* We shall often use the two trivial facts
```math
|m_S(z,s)-m_S(z,0)|\le|E(S-z)|,\qquad\int_P|E(S-z)|\,dz=\int_S\bigl|\{y\in E:\ t-\beta(y)\in P\}\bigr|\,dt\quad(P\text{ Borel}).\qquad(1.3)
```

### 1.2 A sufficient condition for all maps

For $`\delta>0`$ and $`z\inℝ`$ let
```math
R_\delta(z)=\sup\bigl\{\,\bigl||E(A)\cap(E(B)+z-s)|-|E(A)\cap(E(B)+z)|\bigr|:\ |s|\le\delta,\ A,B\subsetℝ\text{ Borel}\bigr\}.\qquad(1.5)
```
This is the modulus of continuity at $`z`$ of the joint distribution of the pair $`(\beta(y),\beta(y-z))`$, $`y\in E\cap(E+z)`$, tested on rectangles $`A\times B`$. For $`c>0`$ the set $`P_\delta(c)=\{z:R_\delta(z)>c\}`$ is open.

**Theorem 3.** (a) If (K)$`_E`$ fails, then there is $`c>0`$ such that for every $`\delta>0`$ there is $`t\inℝ`$ with
```math
\bigl|\{y\in E:\ \beta(y)\in t-P_\delta(c)\}\bigr|>c^2 .\qquad(1.6)
```
(b) So (K)$`_E`$ holds if $`\ \sup_{t\inℝ}|\{y\in E:\beta(y)\in t-P_\delta(c)\}|\to0`$ as $`\delta\to0`$, for every $`c>0`$. In particular (K)$`_E`$ holds if $`|\{y\in E:\beta(y)=t\}|=0`$ for every $`t\inℝ`$ and $`\sup_{|z|\ge\eta}R_\delta(z)\to0`$ as $`\delta\to0`$ for every $`\eta>0`$.

In words: if (K) fails, then for every $`\delta>0`$ the *values* of $`\beta`$ on a set of measure $`>c^2`$ lie in one translate of $`-P_\delta(c)`$. Here $`P_\delta(c)`$ is the set of those translations $`z`$ of the *argument* for which the joint distribution of $`\beta(y)`$ and $`\beta(y-z)`$ changes by more than $`c`$ under some change of $`z`$ by at most $`\delta`$. So for these $`z`$ the pattern of $`\beta`$ and its translate by $`z`$ are correlated on some scale $`|s|\le\delta`$. In (b) no set $`S`$ and no supremum over $`L^2`$ functions is left. But for every single $`z`$ the number $`R_\delta(z)`$ is still a supremum over all pairs $`(A,B)`$ of Borel sets. (Values of $`\beta`$ that are taken on a set of positive measure can be removed before: this part of $`E`$ has no influence on (K), see 1G, Example 1, and 1K, Lemma 1(iv).)

### 1.3 Maps with independent increments

Let $`E\subset[0,1]`$ and suppose:

* (I1) $`[0,1]\supset E^{(1)}\supset E^{(2)}\supset\dots`$ are finite unions of disjoint compact intervals and $`E=\bigcap_lE^{(l)}`$.
* (I2) $`V_l\subsetℝ`$ are finite sets, $`\sum_l\max_{V_l}|v|<\infty`$, $`\varphi_l:E^{(l+1)}\to V_l`$ is constant on every component of $`E^{(l+1)}`$, and $`\beta=\sum_{l\ge1}\varphi_l`$ on $`E`$.
* (I3) There is $`l_0`$ such that for $`l\ge l_0`$ and $`w\inℝ`$ there is a probability measure $`\pi_{l,w}`$ on $`V_l\times V_l`$, depending Borel measurably on $`w`$, whose two marginals are equal to one and the same measure $`\pi_l`$, with
```math
\Bigl|\int_{E^{(l+1)}\cap(E^{(l+1)}+w)}G(𝐯_l(y),𝐯_l(y-w))\,dy-\int_{E^{(l)}\cap(E^{(l)}+w)}(𝒯_{l,w}G)(𝐯_{l-1}(y),𝐯_{l-1}(y-w))\,dy\Bigr|\le2^{-l}\qquad(1.7)
```
for all $`w`$ and all functions $`G:(V_1\times\dots\times V_l)^2\to[-1,1]`$. Here $`𝐯_l(y)=(\varphi_1(y),\dots,\varphi_l(y))`$ and $`(𝒯_{l,w}G)(𝐯,𝐯')=\sum_{a,a'\in V_l}\pi_{l,w}(a,a')\,G((𝐯,a),(𝐯',a'))`$.

So, up to small errors, the pair $`(\varphi_l(y),\varphi_l(y-w))`$ has the distribution $`\pi_{l,w}`$ and is independent of all earlier increments at $`y`$ and at $`y-w`$. Let $`r_l(w)\in[0,1]`$ be the maximal correlation of $`\pi_{l,w}`$, that is, the maximum of $`\sum_{a,a'}\pi_{l,w}(a,a')p(a)q(a')`$ over all real functions $`p,q`$ on $`V_l`$ with $`\sum\pi_lp=\sum\pi_lq=0`$ and $`\sum\pi_lp^2\le1`$, $`\sum\pi_lq^2\le1`$. This is a Borel function of $`w`$.

*Convention.* If $`|E^{(l)}\cap(E^{(l)}+w)|\le2^{-l-1}`$, in particular if $`|w|\ge1`$, then both integrals in (1.7) have absolute value at most $`2^{-l-1}`$, so (1.7) is true with every probability measure in the place of $`\pi_{l,w}`$. The set of these $`w`$ is closed. So we may take $`\pi_{l,w}=\pi_l\otimes\pi_l`$ for these $`w`$, and we do so; then $`r_l(w)=0`$. (Otherwise a bad choice of $`\pi_{l,w}`$ for these $`w`$ could destroy (1.8) or (1.9) for no reason.)

We say that the $`l`$-th increment is a *fair bit* if $`V_l=\{0,\omega_l\}`$, $`\omega_l>0`$, $`\pi_l(0)=\pi_l(\omega_l)=\frac12`$. Then $`\pi_{l,w}(a,a')=\frac14(1\pm\bar r_l(w))`$ with $`+`$ if $`a=a'`$, $`-`$ if $`a\ne a'`$, where $`\bar r_l(w)\in[-1,1]`$, and $`r_l(w)=|\bar r_l(w)|`$. We say that the increments are *fair bits with separated scales* if for $`l\ge l_0`$ the $`l`$-th increment is a fair bit and there are $`\kappa_l\inℝ`$ with
```math
\sup_{y\in E}\bigl|\kappa_l\beta(y)-\varphi_l(y)/(2\omega_l)\bigr|_{𝕋}\to0\qquad(l\to\infty).\qquad(SS)
```
For fair bits this holds for example if $`\omega_l=1/Q_l`$ with integers $`Q_l`$ such that $`2Q_{l-1}`$ divides $`Q_l`$ and $`Q_{l+1}/Q_l\to\infty`$; take $`\kappa_l=Q_l/2`$. It is a real restriction. For $`\omega_l=2^{-l}`$ it fails: (SS) would imply $`\kappa_l\omega_{l+1}\to0`$ and hence $`\kappa_l\omega_l=2\kappa_l\omega_{l+1}\to0`$ mod 1, but also $`\kappa_l\omega_l\to\frac12`$ mod 1.

**Theorem 4.** Let (I1)–(I3) hold.

(a) Let $`ℱ`$ be a translation-invariant family of Borel sets $`S`$ with $`0<|S|<\infty`$ such that
```math
\lim_{l\to\infty}\ \sup_{S\inℱ}\ \frac1{|S|}\int_{Z_c(S)}r_l(z)^2dz=0\quad\text{for every }c>0,\qquad Z_c(S)=\{z:|E(S-z)|\ge c\} .\qquad(1.8)
```
Then (G)$`_E`$ holds on $`ℱ`$.

(b) (K)$`_E`$ holds if
```math
\lim_{l\to\infty}\ \sup_{t\inℝ}\ \bigl|\{y\in E:\ r_l(t-\beta(y))\ge c\}\bigr|=0\quad\text{for every }c>0 .\qquad(1.9)
```

(b') More generally, (K)$`_E`$ holds if
```math
\lim_{l\to\infty}\ \sup_{S}\ \frac1{|S|}\int_{Z'_c(S)}r_l(z)^2dz=0\quad\text{for every }c>0,\qquad Z'_c(S)=\bigl\{z:\ |\{y\in E\cap(E+z):\beta(y)+z\in S\}|\ge c\bigr\},\qquad(1.10)
```
where $`S`$ runs through all Borel sets with $`0<|S|<\infty`$.

(c) If the increments are fair bits with separated scales, then (1.10) is also necessary: (K)$`_E`$ holds *if and only if* (1.10) holds.

(b') contains (b): we have $`Z'_c(S)\subset Z_c(S)`$, and the proof of (b) shows that (1.9) implies (1.8) for the family of all Borel sets of finite positive measure. In (b') neither fair bits nor (SS) are needed.

In (c) a failure of (K) is always caused by single increments: contributions of different scales $`l`$ cannot add up to a failure if each of them tends to 0. (In the example of 1K, Theorem 5, this does happen. Its increments have two values as well, but they are not fair bits: the non-zero value of $`\varphi_l`$ has the probability $`1/(l+2)`$, which tends to 0.)

**Corollary 4.1 (random flat maps with two-valued increments have (K), if the meshes decrease fast enough).** Let $`0<\varepsilon\le1`$ and let $`M_1<M_2<\dots`$ be integers with $`M_l\ge\bigl(2^{l+12}\varepsilon^{-1}(1+M_1+\dots+M_{l-1})\bigr)^4`$. Let $`\xi_{l,j}`$ ($`l\ge1`$, $`0\le j<M_l`$) be independent random variables with $`ℙ(\xi_{l,j}=0)=ℙ(\xi_{l,j}=1)=\frac12`$, and let $`a_l(y)=\xi_{l,j}`$ for $`y\in[\frac j{M_l},\frac{j+1}{M_l})`$, $`a_l(y)=0`$ for $`y\notin[0,1)`$. Let $`\rho_l=\varepsilon2^{-l-5}/M_l`$ and let $`E`$ be the set of all $`y\in[0,1]`$ which have, for every $`l`$, distance $`\ge\rho_l`$ from all points $`j/M_l`$, $`j\inℤ`$. Then $`|E|\ge1-\varepsilon`$, and with probability $`\ge1-\varepsilon`$ the following is true: for all numbers $`\omega_l`$ with $`0<\omega_l\le4^{-l}\rho_l^l`$, $`\omega_{l+1}\le\frac14\omega_l`$ there is $`\alpha\in C^\infty(ℝ)`$ with $`\alpha(y)=y+\sum_l\omega_la_l(y)`$ and $`\alpha'(y)=1`$ for all $`y\in E`$, and (K)$`_E`$ holds.

The words "two-valued" cannot be omitted. If the $`\xi_{l,j}`$ are uniformly distributed on $`[0,1]`$, then almost surely (K)$`_E`$ *fails* for suitable admissible $`\omega_l`$ (Proposition R1 in Section 4). The condition on the $`M_l`$ is not optimal, but some condition is used: for example $`M_l=2^l`$ is not covered.

### 1.4 What a reader can do with a concrete map

Let $`\alpha'=1`$ on $`E`$, $`|E|>0`$, and let $`\mu`$ be the image of $`1_Edy`$ under $`\beta`$.

1. *Trivial part.* If $`\beta`$ has at most countably many values on $`E`$, then (K)$`_E`$ holds. In general one can remove from $`E`$ the set on which $`\beta`$ takes values of positive $`\mu`$-measure (1G, Example 1; 1K, Lemma 1).
2. *Necessary* is $`(*)_1`$: $`\sup_{\lambda\inℝ}|\int_Ee(\lambda\beta(y)+my)dy|\to0`$ as $`|m|\to\infty`$ (`NOTE.md`, Lemma 1.2). It is not sufficient (`NOTE.md`, Theorem B). A more general obstruction is the structure of Example 3 in 1G.
3. *Sufficient* are the conditions in Theorem 3(b) and, for independent increments, (1.9) and (1.10). For fair bits with separated scales (1.10) is necessary and sufficient. For a class of periodic increments there is the explicit criterion of 1K, Theorem 3. If $`\alpha\in C^\infty`$ and $`\mu`$ is a Rajchman measure (its Fourier transform tends to 0 at infinity), then $`(*)_1`$ is necessary and sufficient (S1, Theorem D and the proof of Theorem E(ii)); this includes injective $`\beta`$.
4. *The image measure $`\mu`$.* Since $`\beta'=0`$ on $`E`$, we have $`|\beta(E)|\le\int_E|\beta'|=0`$. So $`\mu`$ is singular. If $`\alpha\in C^\infty`$, then at all points of $`E`$ with countably many exceptions all derivatives of $`\beta`$ vanish, and the image under $`\beta`$ of the set of these points has upper box dimension $`0`$; so for $`\alpha\in C^\infty`$ a Hölder condition for $`\mu`$ never holds. For $`\alpha\in C^1`$ the measure $`\mu`$ can have dimension 1 (Section 5.2 for both statements). Two conditions on $`\mu`$ are useful: if $`\mu`$ is purely atomic, then (K)$`_E`$ holds (item 1), and if $`\mu`$ is a Rajchman measure, then (K)$`_E`$ is equivalent to $`(*)_1`$ (item 3).
5. *Limits of Theorems 3 and 4.* If $`\beta`$ is injective on $`E`$ (for instance strictly monotone), then every Borel subset of $`E`$ is of the form $`E(A)`$, because $`\beta`$ is continuous and injective on the Borel set $`E`$ and therefore maps Borel subsets of $`E`$ to Borel sets (Lusin and Souslin). Then $`R_\delta(z)\ge\frac12|E\cap(E+z)|`$ for all $`z`$ and $`\delta`$, and Theorem 3(b) says nothing. (Take $`B`$, $`A`$ with $`E(B)=\{y\in E:\{y/(2s)\}<\frac12\}`$, $`E(A)=E\cap(E(B)+z)`$, $`s\to0`$. The two measures in (1.5) are then $`0`$ and $`\frac12|E\cap(E+z)|+o(1)`$. So for $`c<\frac12|E|`$ the set $`P_\delta(c)`$ contains an interval around 0 that does not depend on $`\delta`$.) Theorem 4 cannot be applied to such maps, since (I1)–(I3) exclude injective $`\beta`$ (Proposition R2). Injective maps are not the only limit: there is a map with (I1)–(I3) and (K)$`_E`$ for which the conditions in Theorem 3(b), (1.8) and (1.9) fail (Proposition R3). (A heuristic comment: for injective $`\beta`$ the additive structure of the values of $`\beta`$ seems to be decisive, and in (G)$`_E`$ it is seen only by the sets $`S`$.)

## 2. Proof of Theorem 3

For fixed $`A,B`$ the function $`w\mapsto|E(A)\cap(E(B)+w)|`$ is continuous. So $`R_\delta`$ is a supremum of continuous functions of $`z`$, and $`P_\delta(c)`$ is open. Suppose that (K)$`_E`$ fails. By Theorem A of 1G there is $`c>0`$ such that for every $`\delta>0`$ there are a Borel set $`S`$, $`|S|<\infty`$, and $`|s|\le\delta`$ with $`|Z|>c|S|`$, $`Z=\{z:|m_S(z,s)-m_S(z,0)|>c\}`$. Then $`|S|>0`$, since $`|S|=0`$ implies $`m_S(z,\cdot)=0`$ for almost all $`z`$ by (1.3). By (1.1) and (1.5) with $`A=S-z`$, $`B=S`$ we have $`Z\subset P_\delta(c)`$, and $`|E(S-z)|>c`$ on $`Z`$ by (1.3). Hence, again by (1.3),
```math
c^2|S|< c\,|Z|\le\int_Z|E(S-z)|\,dz=\int_S|\{y\in E:t-\beta(y)\in Z\}|\,dt\le|S|\,\sup_t|\{y\in E:\ t-\beta(y)\in P_\delta(c)\}| .
```
This is (a), and the first statement of (b) is (a) read backwards. For the second statement let $`c,\eta>0`$. If $`\delta`$ is small, then $`P_\delta(c)\subset(-\eta,\eta)`$, and the supremum in (b) is at most $`\sup_t\mu((t-\eta,t+\eta))`$, where $`\mu`$ is the image of $`1_Edy`$ under $`\beta`$. $`\mu`$ has compact support and no atoms, so this tends to 0 as $`\eta\to0`$. $`\square`$

## 3. Independent increments: proof of Theorem 4 and Corollary 4.1

### 3.1 The joint law of the increments

Let (I1)–(I3) hold. Let $`\Omega=\prod_{l\ge1}V_l`$ (compact), $`𝐯(y)=(\varphi_l(y))_{l\ge1}\in\Omega`$ for $`y\in E`$. For $`w\inℝ`$ let $`\lambda_w`$ be the image of the measure $`1_{E\cap(E+w)}(y)dy`$ under $`y\mapsto(𝐯(y),𝐯(y-w))\in\Omega^2`$. For $`k\ge l_0`$ let $`\lambda_w^{(k)}`$ be the product of the image of $`1_{E^{(k)}\cap(E^{(k)}+w)}(y)dy`$ under $`y\mapsto(𝐯_{k-1}(y),𝐯_{k-1}(y-w))`$ and of the measures $`\pi_{l,w}`$, $`l\ge k`$.

**Lemma L1.** $`\bigl|\int G\,d\lambda_w-\int G\,d\lambda_w^{(k)}\bigr|\le2^{1-k}`$ for all $`k\ge l_0`$, $`w\inℝ`$ and all Borel functions $`G:\Omega^2\to[-1,1]`$.

*Proof.* First let $`G`$ depend only on the coordinates with index $`\le K`$ of the two sequences, $`K\ge k`$. For $`k\le l\le K`$ we apply (1.7) to the function $`𝒯_{l+1,w}\cdots𝒯_{K,w}G`$, whose values are in $`[-1,1]`$, and obtain $`|\int Gd\lambda_w^{(l)}-\int Gd\lambda_w^{(l+1)}|\le2^{-l}`$. So $`|\int Gd\lambda_w^{(k)}-\int Gd\lambda_w^{(K+1)}|\le2^{1-k}`$. Moreover $`\int Gd\lambda_w^{(K+1)}=\int_{E^{(K+1)}\cap(E^{(K+1)}+w)}G(𝐯_K(y),𝐯_K(y-w))dy`$ differs from $`\int Gd\lambda_w`$ by at most $`2|E^{(K+1)}\setminus E|`$. As $`G`$ also depends only on the coordinates with index $`\le K'`$ for every $`K'\ge K`$, we can let $`K\to\infty`$. This proves the claim for these $`G`$. They are uniformly dense in the unit ball of $`C(\Omega^2)`$, and for a finite signed measure on a compact metric space the suprema of the integrals over continuous and over Borel functions with values in $`[-1,1]`$ are equal. $`\square`$

### 3.2 A bilinear form

Fix $`k\ge l_0`$ and $`w`$. Let $`H`$ be the real space $`L^2`$ of the product measure $`\pi_{\ge k}=\bigotimes_{l\ge k}\pi_l`$ on $`\Omega_{\ge k}=\prod_{l\ge k}V_l`$. For $`p,q\in H`$ let $`ℬ_w(p,q)=\int p(𝐚)q(𝐚')\,d\bigotimes_{l\ge k}\pi_{l,w}(𝐚,𝐚')`$. As the marginals are $`\pi_l`$, $`|ℬ_w(p,q)|\le\|p\|_H\|q\|_H`$. Let $`\Delta_lp`$, $`l\ge k`$, be the martingale differences: $`\Delta_lp`$ is the conditional expectation of $`p`$ given the coordinates $`k,\dots,l`$ minus the one given the coordinates $`k,\dots,l-1`$ (for $`l=k`$: minus the mean $`\int p`$). Then $`p=\int p+\sum_{l\ge k}\Delta_lp`$ is an orthogonal expansion in $`H`$, and
```math
ℬ_w(p,q)=\int p\int q+\sum_{l\ge k}ℬ_w(\Delta_lp,\Delta_lq),\qquad|ℬ_w(\Delta_lp,\Delta_lq)|\le r_l(w)\,\|\Delta_lp\|_H\|\Delta_lq\|_H .\qquad(3.1)
```
*Proof.* Let $`l<l'`$. $`\Delta_{l'}q`$ depends only on the coordinates up to $`l'`$ and has mean 0 with respect to the $`l'`$-th one, and $`\Delta_lp`$ does not depend on the $`l'`$-th coordinate. Integrating first over the $`l'`$-th pair we see that $`ℬ_w(\Delta_lp,\Delta_{l'}q)=0`$. In the same way $`ℬ_w(\Delta_{l'}p,\Delta_lq)=0`$, and $`ℬ_w`$ of a constant and a martingale difference is 0. In $`ℬ_w(\Delta_lp,\Delta_lq)`$ we integrate first over the $`l`$-th pair. By the definition of $`r_l(w)`$ this integral is at most $`r_l(w)`$ times the product of the $`L^2(\pi_l)`$-norms of the two functions of the $`l`$-th coordinate. Then we apply the Cauchy–Schwarz inequality to the remaining integration. $`\square`$

(3.1) is known. It is the main step in the proof that the maximal correlation of independent pairs is the supremum of the single maximal correlations. This theorem and the same proof with telescoping sums are in R. Peyre, *Tensorizing maximal correlations*, arXiv:1004.1602v2 (30 December 2010), Theorem 1.1.19 and formulas (AV) to (BA). He attributes the theorem to P. Csáki and J. Fischer, *On the general notion of maximal correlation*, Magyar Tud. Akad. Mat. Kutató Int. Közl. 8 (1963), 27–51, Theorem 6.2 (I have read only Peyre). For finite products see also E. Mossel, *Gaussian bounds for noise correlation of functions*, arXiv:math/0703683v6 (1 June 2009), Propositions 2.11 to 2.13.

### 3.3 The main estimate

Let $`S`$ be a Borel set, $`0<|S|<\infty`$, and let $`f_z(𝐯)=1_S(z+\sum_lv_l)`$ for $`z\inℝ`$, $`𝐯\in\Omega`$. By (1.1), $`m_S(z,s)=M(z,z-s)`$ with
```math
M(z,w)=\int_{E\cap(E+w)}1_S(z+\beta(y))\,1_S(\beta(y-w))\,dy=\int f_z(𝐯)f_0(𝐯')\,d\lambda_w(𝐯,𝐯') .
```
For $`k\ge l_0`$, $`y\in E^{(k)}`$ we consider $`f_z(𝐯_{k-1}(y),\cdot)`$ as an element of $`H`$ and put, for $`l\ge k`$,
```math
F_z(y)=\int f_z(𝐯_{k-1}(y),\cdot)\,d\pi_{\ge k}\in[0,1],\qquad P_l(z)=\int_{E^{(k)}}\|\Delta_lf_z(𝐯_{k-1}(y),\cdot)\|_H^2\,dy .
```
By Lemma L1, $`|M(z,w)-\int f_z\otimes f_0\,d\lambda_w^{(k)}|\le2^{1-k}`$. By (3.1), and by the Cauchy–Schwarz inequality for the integration over $`y`$,
```math
\int f_z\otimes f_0\,d\lambda_w^{(k)}=\int_{E^{(k)}\cap(E^{(k)}+w)}ℬ_w\bigl(f_z(𝐯_{k-1}(y),\cdot),f_0(𝐯_{k-1}(y-w),\cdot)\bigr)dy=\Phi(z,w)+ℛ(z,w),
```
```math
\Phi(z,w)=\int_{E^{(k)}\cap(E^{(k)}+w)}F_z(y)F_0(y-w)\,dy,\qquad|ℛ(z,w)|\le\sum_{l\ge k}r_l(w)\,P_l(z)^{1/2}P_l(0)^{1/2} .
```
Let $`n_k`$ be an upper bound for the number of components of $`E^{(k)}`$. The function $`1_{E^{(k)}}F_0`$ is constant on each of these components, with values in $`[0,1]`$, and vanishes off $`E^{(k)}`$. So $`|\Phi(z,w)-\Phi(z,w')|\le2n_k|w-w'|`$. With $`w=z-s`$ and $`w'=z`$ we obtain
```math
|m_S(z,s)-m_S(z,0)|\le2^{2-k}+2n_k|s|+\sum_{l\ge k}\bigl(r_l(z)+r_l(z-s)\bigr)P_l(z)^{1/2}P_l(0)^{1/2} .\qquad(3.2)
```
By orthogonality $`\sum_{l\ge k}P_l(z)\le\int_{E^{(k)}}\int f_z(𝐯_{k-1}(y),\cdot)^2d\pi_{\ge k}\,dy`$. For $`z=0`$ this is at most $`|E^{(k)}|\le1`$. If we integrate over $`z\inℝ`$, then the right side becomes $`|E^{(k)}||S|`$, since $`\int f_z(𝐯)dz=|S|`$ for every $`𝐯`$. So
```math
\sum_{l\ge k}P_l(0)\le1,\qquad\sum_{l\ge k}\int_{ℝ}P_l(z)\,dz\le|S| .\qquad(3.3)
```
It is essential here that the second factor $`P_l(0)`$ in (3.2) does not depend on $`z`$.

### 3.4 Proof of Theorem 4

*A consequence of (3.2) and (3.3).* Let $`c>0`$, $`k\ge l_0`$ with $`2^{2-k}\le c/4`$, $`\delta_0>0`$ with $`2n_k\delta_0\le c/4`$, $`|s|\le\delta_0`$, let $`S`$ be a Borel set with $`0<|S|<\infty`$ and $`Z=\{z:|m_S(z,s)-m_S(z,0)|>c\}`$. On $`Z`$ the sum in (3.2) is $`>c/2`$. So for every measurable $`Z^*\supset Z`$, by the Cauchy–Schwarz inequality in $`z`$ and then in $`l`$ and by (3.3),
```math
\frac c2|Z|\le\sum_{l\ge k}P_l(0)^{1/2}\int_{Z^*}\bigl(r_l(z)+r_l(z-s)\bigr)P_l(z)^{1/2}dz\le|S|^{1/2}\ \sup_{l\ge k}\Bigl[\Bigl(\int_{Z^*}r_l(z)^2dz\Bigr)^{1/2}+\Bigl(\int_{Z^*-s}r_l(z)^2dz\Bigr)^{1/2}\Bigr] .\qquad(3.4)
```

*(a).* Let $`c>0`$ and let $`q_l`$ be the supremum in (1.8). First we choose $`k\ge l_0`$ so large that $`2^{2-k}\le\frac c4`$ and $`\frac4c\sup_{l\ge k}q_l^{1/2}\le c`$; $`k`$ depends only on $`c`$ and $`ℱ`$. Then we choose $`\delta_0>0`$ with $`2n_k\delta_0\le\frac c4`$. Let $`S\inℱ`$, $`|s|\le\delta_0`$. In (3.4) we take $`Z^*=Z_c(S)`$. This is possible by (1.3), and $`Z_c(S)-s=Z_c(S-s)`$ with $`S-s\inℱ`$, $`|S-s|=|S|`$. So $`|Z|\le\frac4c\sup_{l\ge k}q_l^{1/2}|S|\le c|S|`$. This is (1.2).

*(b').* Let $`c>0`$ and let $`q'_l`$ be the supremum in (1.10) for $`\frac c2`$ in the place of $`c`$. We choose $`k`$ and then $`\delta_0`$ as in (a), with $`q'_l`$ in the place of $`q_l`$, and $`\delta_0`$ in addition so small that $`|E\triangle(E+s)|\le c/4`$ for $`|s|\le\delta_0`$. We take $`Z^*=Z'_{3c/4}(S)`$. If $`z\in Z`$, then $`m_S(z,0)>c`$ or $`m_S(z,s)>c`$. In the first case $`|\{y\in E\cap(E+z):\beta(y)+z\in S\}|>c`$, in the second case this holds with $`E+z-s`$ in the place of $`E+z`$. In both cases $`z\in Z^*`$, since $`|(E+z-s)\triangle(E+z)|\le c/4`$. If $`z\in Z^*-s`$, then $`|\{y\in E\cap(E+z+s):\beta(y)+z\in S-s\}|\ge3c/4`$, so $`z\in Z'_{c/2}(S-s)`$. So (3.4) gives (1.2) as before, now for all Borel sets $`S`$, and (K)$`_E`$ holds by Theorem A of 1G.

*(b).* Let $`c,\eta>0`$, $`P=\{r_l\ge\eta\}`$ and $`\vartheta=\sup_t|\{y\in E:t-\beta(y)\in P\}|`$. $`P`$ is a Borel set. By (1.3) $`|Z_c(S)|\le c^{-1}|E||S|`$ and $`|Z_c(S)\cap P|\le c^{-1}\int_P|E(S-z)|dz\le c^{-1}\vartheta|S|`$. So $`\int_{Z_c(S)}r_l^2\le c^{-1}(\eta^2|E|+\vartheta)|S|`$ for all Borel sets $`S`$. By (1.9) the upper limit of the supremum in (1.8) over all $`S`$ is $`\le c^{-1}\eta^2|E|`$ for every $`\eta>0`$. So (a) applies to the family of all Borel sets of finite positive measure.

*The "only if" part of (c).* (The "if" part is (b').) Let $`a_l=\varphi_l/\omega_l\in\{0,1\}`$ on $`E^{(l+1)}`$ and $`h_l(x)=1_E(-x)(2a_l(-x)-1)`$. We show that $`h_l\to0`$ weakly in $`L^2`$. By (1.7) with $`w=0`$ and $`G=(2a_{l'}-1)(2a_l-1)`$, $`l_0\le l'<l`$, for which $`𝒯_{l,0}G=0`$, we have $`|\langle h_l,h_{l'}\rangle|\le2^{-l}+|E^{(l+1)}\setminus E|=:\sigma_l`$, and $`\sigma_l\to0`$. If $`\langle h_l,\psi\rangle\ge b>0`$ for infinitely many $`l`$ and some $`\psi\in L^2`$, then for every $`n`$ we choose $`n`$ of these $`l`$ so large that $`\sigma_l\le1/n`$; the sum $`h`$ of these $`h_l`$ satisfies $`nb\le\langle h,\psi\rangle\le\|\psi\|(n+n)^{1/2}`$, which is impossible for large $`n`$. The same holds for $`-\psi`$.

Let (K)$`_E`$ hold and $`\Lambda(f,g,h)=\int T_E(f,g)h\,dx=\int\int_Ef(z+\beta(y))g(z)h(z-y)\,dy\,dz`$. Then
```math
\theta_l:=\sup\{|\Lambda(f,g,h_l)|:\|f\|,\|g\|\le1\}\to0 .\qquad(3.5)
```
Indeed, let $`P_N`$ be the projection onto the frequencies in $`[-N,N]`$. By (2.2) and Lemma 2 of 1G, $`\theta_l\le\mathrm{tail}(N)+|E|^{1/2}\|P_Nh_l\|`$ with $`\mathrm{tail}(N)\to0`$, and $`\|P_Nh_l\|\to0`$ as $`l\to\infty`$ for fixed $`N`$, since $`h_l\to0`$ weakly and all $`h_l`$ vanish off one bounded interval.

Now let $`S`$ be a Borel set, $`0<|S|<\infty`$, $`c>0`$, $`Z'=Z'_c(S)`$, $`f(t)=1_S(t)e(\kappa_lt)`$, $`g(z)=1_{Z'}(z)\bar r_l(z)e(-\kappa_lz)`$. Since $`e(a/2)=-(2a-1)`$ for $`a\in\{0,1\}`$, (SS) gives $`e(\kappa_l\beta(y))=-(2a_l(y)-1)+O(\epsilon_l)`$ on $`E`$ with $`\epsilon_l\to0`$. So
```math
\Lambda(f,g,h_l)=-\int_{Z'}\bar r_l(z)\int_{E\cap(E+z)}1_S(z+\beta(y))(2a_l(y)-1)(2a_l(y-z)-1)\,dy\,dz+O(\epsilon_l|Z'|) .
```
By Lemma L1 with $`k=l`$ the inner integral is, up to an error $`2^{1-l}`$, the integral of $`f_z(𝐯)(2a_l-1)(2a_l'-1)`$ with respect to $`\lambda_z^{(l)}`$. Under $`\pi_{l,z}`$ the conditional mean of $`2a_l'-1`$ for given $`a_l`$ is $`\bar r_l(z)(2a_l-1)`$. So this integral equals $`\bar r_l(z)\int f_z(𝐯)d\lambda_z^{(l)}`$, and by Lemma L1 this is $`\bar r_l(z)|\{y\in E\cap(E+z):\beta(y)+z\in S\}|+O(2^{1-l})`$. The measure in this formula is $`\ge c`$ for $`z\in Z'`$. Hence
```math
c\int_{Z'}r_l(z)^2dz\le|\Lambda(f,g,h_l)|+O(\epsilon_l+2^{-l})|Z'|\le\theta_l|S|^{1/2}|Z'|^{1/2}+O(\epsilon_l+2^{-l})|Z'| .
```
As $`|Z'|\le|Z_c(S)|\le c^{-1}|E||S|`$, this proves (1.10). $`\square`$

(The report of the agent that audited this note contains a second derivation of (3.4), in which the expansion into martingale differences is replaced by the finer expansion into products of functions of mean 0 of the single coordinates.)

### 3.5 Smooth extension, and one level of random bits

**Lemma L2.** For $`l\ge1`$ let $`\rho_l\in(0,1]`$, $`0<\omega_l\le4^{-l}\rho_l^l`$, let $`D_l\subsetℝ`$ be closed and let $`a_l:ℝ\to[0,1]`$ be measurable and constant on every component of $`ℝ\setminus D_l`$. Let $`E\subsetℝ`$ be a set all of whose points have distance $`\ge\rho_l`$ from $`D_l`$, for every $`l`$. Then there is $`\tilde\beta\in C^\infty(ℝ)`$ with $`\tilde\beta=\sum_l\omega_la_l`$ on $`E`$ and $`\tilde\beta^{(j)}=0`$ on $`E`$ for all $`j\ge1`$. So $`\alpha(y)=y+\tilde\beta(y)`$ is in $`C^\infty(ℝ)`$ and $`\alpha'=1`$ on $`E`$.

*Proof.* Let $`\psi\in C_c^\infty((-\frac12,\frac12))`$, $`\psi\ge0`$, $`\int\psi=1`$, $`\psi_\rho(x)=\rho^{-1}\psi(x/\rho)`$, and $`\tilde\beta=\sum_l\omega_l\,(a_l*\psi_{\rho_l})`$. Then $`|(a_l*\psi_{\rho_l})^{(j)}|\le\rho_l^{-j}\|\psi^{(j)}\|_{L^1}`$ and $`\omega_l\rho_l^{-j}\le4^{-l}`$ for $`l\ge j`$. So all differentiated series converge uniformly and $`\tilde\beta\in C^\infty`$. If $`y\in E`$, then $`a_l`$ is constant on $`(y-\rho_l,y+\rho_l)`$, so $`a_l*\psi_{\rho_l}`$ is constant, equal to $`a_l(y)`$, near $`y`$. $`\square`$

**Lemma L3.** Let $`M\ge2^{12}`$ be an integer, let $`\xi_j`$, $`0\le j<M`$, be independent with $`ℙ(\xi_j=0)=ℙ(\xi_j=1)=\frac12`$, and $`a(y)=\xi_j`$ for $`y\in[\frac jM,\frac{j+1}M)`$. For $`w\inℝ`$ put $`\bar r(w)=(1-M|w|)_+`$. With probability at least $`1-e^{-\sqrt M}`$ we have
```math
\bigl|\,|\{y\in J:\ a(y)=\sigma,\ a(y-w)=\sigma'\}|-\tfrac14(1\pm\bar r(w))\,|J|\,\bigr|\le3M^{-1/4}\qquad(+\text{ if }\sigma=\sigma',\ -\text{ if }\sigma\ne\sigma')
```
for all $`w\inℝ`$, all intervals $`J`$ with $`J\cup(J-w)\subset[0,1)`$ and all $`\sigma,\sigma'\in\{0,1\}`$.

*Proof.* The substitution $`y\mapsto y-w`$ exchanges $`w`$ and $`-w`$, so let $`w=(q+\theta)/M`$ with an integer $`q\ge0`$ and $`0\le\theta<1`$. If $`y`$ is in the $`j`$-th cell $`[\frac jM,\frac{j+1}M)`$, then $`y-w`$ is in the cell with number $`j-q`$ or $`j-q-1`$; the corresponding parts of the cell have the measures $`(1-\theta)/M`$ and $`\theta/M`$. $`J`$ is the union of the cells with numbers in an interval $`A`$ of integers and of a set of measure $`\le2/M`$. So the measure in question is
```math
\frac1M\sum_{j\in A}\bigl[(1-\theta)1(\xi_j=\sigma,\xi_{j-q}=\sigma')+\theta\,1(\xi_j=\sigma,\xi_{j-q-1}=\sigma')\bigr]+O_1(2/M),\qquad(3.6)
```
where $`O_1(x)`$ denotes a number of absolute value $`\le x`$. For $`q'\ge1`$ let $`X=\sum_{j\in A}(1(\xi_j=\sigma,\xi_{j-q'}=\sigma')-\frac14)`$. We divide the sum into two parts according to the parity of $`\lfloor j/q'\rfloor`$. If $`j`$ and $`j_1`$ are different indices in the same part, then the pairs $`\{j,j-q'\}`$ and $`\{j_1,j_1-q'\}`$ are disjoint, because $`\lfloor(j-q')/q'\rfloor=\lfloor j/q'\rfloor-1`$. So each part is a sum of at most $`M`$ independent variables of mean 0 with values in an interval of length 1, and by Hoeffding's inequality it exceeds $`M^{3/4}`$ in absolute value with probability at most $`2e^{-2\sqrt M}`$. The same is true for $`\sum_{j\in A}(1(\xi_j=\sigma)-\frac12)`$. There are at most $`16M^3`$ such sums ($`A`$, $`q'\in\{0,\dots,M\}`$, $`\sigma,\sigma'`$, parity). So with probability at least $`1-32M^3e^{-2\sqrt M}\ge1-e^{-\sqrt M}`$ all the sums $`X`$ are at most $`2M^{3/4}`$ in absolute value. Then (3.6) differs from $`\frac{|A|}M[(1-\theta)c_q+\frac\theta4]`$ by at most $`2M^{-1/4}+2/M`$, where $`c_q=\frac14`$ if $`q\ge1`$ and $`c_0=\frac12`$ or $`0`$ if $`\sigma=\sigma'`$ or $`\sigma\ne\sigma'`$. The bracket is $`\frac14`$ if $`q\ge1`$ and $`\frac14(1\pm(1-\theta))`$ if $`q=0`$, that is, $`\frac14(1\pm\bar r(w))`$. Finally $`||J|-|A|/M|\le2/M`$ and $`4/M\le M^{-1/4}`$. $`\square`$

### 3.6 Proof of Corollary 4.1

Let $`E^{(1)}=[0,1]`$ and let $`E^{(l+1)}`$ be the set of the points of $`E^{(l)}`$ with distance $`\ge\rho_l`$ from $`M_l^{-1}ℤ`$. $`E^{(l)}`$ has at most $`n_l:=2(1+M_1+\dots+M_{l-1})`$ components, and $`|E^{(l)}\setminus E^{(l+1)}|\le(M_l+1)2\rho_l\le\varepsilon2^{-l-3}`$. So $`|E|\ge1-\varepsilon`$, and (I1), (I2) hold with $`\varphi_l=\omega_la_l`$, $`V_l=\{0,\omega_l\}`$. By Lemma L3 and since $`\sum_le^{-\sqrt{M_l}}\le\sum_l\varepsilon2^{-l}`$, with probability $`\ge1-\varepsilon`$ the estimate of Lemma L3 holds for $`a=a_l`$, $`M=M_l`$ and all $`l\ge1`$. Suppose that this is the case. Let $`w\inℝ`$. $`E^{(l)}\cap(E^{(l)}+w)`$ is the union of at most $`2n_l`$ intervals $`J`$, on each of which $`𝐯_{l-1}(y)`$ and $`𝐯_{l-1}(y-w)`$ are constant (the point $`1`$ can be neglected). We apply Lemma L3 to every $`J`$ and to the four pairs $`(\sigma,\sigma')`$ and see that (1.7), with $`\pi_{l,w}(a,a')=\frac14(1\pm(1-M_l|w|)_+)`$, holds with the error
```math
2n_l\cdot4\cdot3M_l^{-1/4}+2|E^{(l)}\setminus E^{(l+1)}|\le24n_l\,\frac{\varepsilon}{2^{l+11}n_l}+\varepsilon2^{-l-2}\le2^{-l} .
```
So (I3) holds with fair bits and $`r_l(w)=(1-M_l|w|)_+`$, for all numbers $`\omega_l>0`$ with $`\sum\omega_l<\infty`$. Now let $`0<\omega_l\le4^{-l}\rho_l^l`$ and $`\omega_{l+1}\le\frac14\omega_l`$. Lemma L2, with $`D_l=M_l^{-1}ℤ\cap[0,1]`$, gives $`\alpha\in C^\infty(ℝ)`$ with $`\alpha(y)=y+\sum\omega_la_l(y)`$ and $`\alpha'(y)=1`$ on $`E`$.

*$`\beta`$ has no value on a set of positive measure.* The map $`(a_l)\mapsto\sum\omega_la_l`$ is injective on $`\{0,1\}^{ℕ}`$: if $`l`$ is the first index with $`a_l\ne a_l'`$, then $`|\sum\omega_j(a_j-a_j')|\ge\omega_l-\sum_{j>l}\omega_j>0`$. So $`\{y\in E:\beta(y)=t\}`$ is contained in the set of all $`y\in E`$ with $`𝐯(y)=𝐯^t`$ for one point $`𝐯^t\in\Omega`$. This point has $`\lambda_0^{(k)}`$-measure 0 (first marginal), as $`\prod_{l\ge k}\frac12=0`$. So by Lemma L1 $`|\{y\in E:\beta(y)=t\}|\le2^{1-k}`$ for every $`k`$.

So $`\mu`$ has no atoms, and $`\{y\in E:r_l(t-\beta(y))\ge c\}\subset\{y\in E:|\beta(y)-t|<1/M_l\}`$ has a measure that tends to 0 as $`l\to\infty`$, uniformly in $`t`$. This is (1.9), and (K)$`_E`$ holds by Theorem 4(b). $`\square`$

### 3.7 A second proof of (K)$`_E`$ in Corollary 4.1

*(Found by the agent that audited this note. It uses Lemmas L1, L2, L3 and Theorem 3, but not Sections 3.2 to 3.4.)* Let the estimate of Lemma L3 hold for all $`l`$, as in 3.6. Let $`\eta>0`$, $`|z|\ge\eta`$, $`|s|\le\delta\le\eta/2`$, and let $`k`$ be so large that $`M_k\ge2/\eta`$. For $`w\in\{z,z-s\}`$ and $`l\ge k`$ we have $`|w|\ge\eta/2\ge1/M_l`$, so $`\pi_{l,w}=\pi_l\otimes\pi_l`$. By Lemma L1, for all Borel sets $`A,B`$ and these two $`w`$,
```math
|E(A)\cap(E(B)+w)|=\int_{E^{(k)}\cap(E^{(k)}+w)}F_A(y)F_B(y-w)\,dy+O_1(2^{1-k}),\qquad F_A(y)=\pi_{\ge k}\Bigl(\sum_{i< k}\varphi_i(y)+\sum_{l\ge k}v_l\in A\Bigr)\in[0,1].
```
$`1_{E^{(k)}}F_B`$ is constant on each of at most $`n_k`$ intervals and vanishes off their union. So $`R_\delta(z)\le2^{2-k}+2n_k\delta`$ for all $`|z|\ge\eta`$. If we choose first $`k`$ and then $`\delta`$, we see that $`\sup_{|z|\ge\eta}R_\delta(z)\to0`$ as $`\delta\to0`$. Since $`\mu`$ has no atoms (3.6), (K)$`_E`$ holds by Theorem 3(b), second statement. $`\square`$

## 4. The scope of Theorems 3 and 4

*The three propositions of this section and their proofs were found by the agent that audited this note.*

### 4.1 Increments with continuous distributions

**Proposition R1.** In Corollary 4.1 let the $`\xi_{l,j}`$ be replaced by independent random variables $`U_{l,j}`$ with the uniform distribution on $`[0,1]`$, that is, $`a_l(y)=U_{l,j}`$ for $`y\in[\frac j{M_l},\frac{j+1}{M_l})`$. Then almost surely there are numbers $`\omega_l`$ with $`0<\omega_l\le4^{-l}\rho_l^l`$, $`\omega_{l+1}\le\frac14\omega_l`$ such that $`(*)_1`$ and (K)$`_E`$ fail for the map $`\alpha\in C^\infty(ℝ)`$ of Lemma L2, for which $`\alpha(y)=y+\sum_l\omega_la_l(y)`$ and $`\alpha'(y)=1`$ on $`E`$. One can choose the $`\omega_l`$ such that $`\beta`$ is injective on $`E`$.

*Proof.* Almost surely the numbers $`U_{l,j}`$ are linearly independent over $`ℚ`$, since each of the countably many non-trivial relations has probability 0. We fix such values. We shall choose *rational* numbers $`\omega_l`$; then the numbers $`\omega_iU_{i,j}`$ are linearly independent over $`ℚ`$ as well. If $`\omega_1,\dots,\omega_l`$ are chosen, then by Kronecker's theorem there is $`\lambda_l>0`$ with
```math
|\lambda_l\omega_iU_{i,j}|_{𝕋}\le2^{-l}/l\quad(i< l,\ j< M_i),\qquad|\lambda_l\omega_lU_{l,j}+lj/M_l|_{𝕋}\le2^{-l}\quad(j< M_l).
```
Then we choose $`\omega_{l+1}\le2^{-l}/\lambda_l`$, small enough for the two other conditions. Let $`y\in E`$ be in the cell $`j`$ of level $`l`$. Modulo 1, $`\lambda_l\beta(y)+ly`$ is the sum of the terms $`\lambda_l\omega_ia_i(y)`$ with $`i<l`$, of $`\lambda_l\omega_lU_{l,j}+lj/M_l`$, of $`l(y-j/M_l)\in[0,l/M_l]`$ and of $`\lambda_l\sum_{i>l}\omega_ia_i(y)\le\frac43\lambda_l\omega_{l+1}`$. So $`|\lambda_l\beta(y)+ly|_{𝕋}\le4\cdot2^{-l}+l/M_l\to0`$ uniformly on $`E`$, and $`|\int_Ee(\lambda_l\beta(y)+ly)\,dy|\to|E|>0`$. So $`(*)_1`$ fails. Let $`f_l(u)=1_{[-3,3]}(u)e(\lambda_lu)`$ and $`g_l(u)=1_{[-3,3]}(u)e((l-\lambda_l)u)`$. As $`0\le\beta\le1`$ on $`E`$, we have $`T_E(f_l,g_l)(x)=e(lx)\int_Ee(\lambda_l\beta(y)+ly)\,dy`$ for $`x\in[0,1]`$. These functions converge weakly to 0 in $`L^2[0,1]`$, but their norms tend to $`|E|`$. So (K)$`_E`$ fails.

If we require in addition $`4\omega_{l+1}\le\omega_l\min_{j\ne j'}|U_{l,j}-U_{l,j'}|`$, then $`\beta`$ is injective on $`E`$: let $`l`$ be the first level at which two points of $`E`$ lie in different cells $`j`$, $`j'`$; then their values differ by at least $`\omega_l|U_{l,j}-U_{l,j'}|-\sum_{i>l}\omega_i\ge4\omega_{l+1}-\frac43\omega_{l+1}>0`$. $`\square`$

So for increments with continuous distributions the statement of Corollary 4.1 "for all admissible $`\omega_l`$" is false. On the other hand (K) can hold for such maps: for $`\sum_l2^{-l^2}U_{l,\lfloor2^ly\rfloor}`$ it holds almost surely (the paper, Section "Examples and remarks", example (4), with another set $`E`$). So for continuous distributions both cases occur, while for two-valued increments and rapidly growing $`M_l`$ the size of the $`\omega_l`$ has no influence.

### 4.2 (I1)–(I3) exclude injective maps

**Proposition R2.** If (I1)–(I3) hold (and $`|E|>0`$), then $`\beta`$ is not injective on $`E`$.

*Proof.* Suppose that $`\beta`$ is injective on $`E`$. Let $`l\ge l_0`$. $`C`$ denotes numbers that do not depend on $`l`$.

*Step 1: a translation acts on each increment separately.* Let $`\eta\in(0,1)`$ with $`|E\cap(E+w)|\ge\frac12|E|`$ for $`|w|<\eta`$. The point $`𝐯(y)`$ determines $`\beta(y)`$ and hence $`y`$. So for $`|w|<\eta`$ the compact set $`\Gamma_w=\{(𝐯(y),𝐯(y-w)):y\in E\cap(E+w)\}`$, which carries $`\lambda_w`$, contains for every $`𝐯\in\Omega`$ at most one point $`(𝐯,𝐯')`$. By Lemma L1 with $`k=l`$ we have $`\lambda_w^{(l)}(\Omega^2\setminus\Gamma_w)\le2^{1-l}`$. We fix all coordinates of $`𝐯`$ and $`𝐯'`$ except the $`l`$-th ones. The section of $`\Gamma_w`$ contains for every $`a\in V_l`$ at most one pair $`(a,a')`$, so its $`\pi_{l,w}`$-measure is at most $`\sum_a\max_{a'}\pi_{l,w}(a,a')=:1-e_l(w)`$. Under $`\lambda_w^{(l)}`$, whose total mass is $`\ge\frac12|E|`$, the $`l`$-th pair is independent of the other coordinates. So $`\frac12|E|\,e_l(w)\le2^{1-l}`$. Let $`\tau_{l,w}(a)`$ be a value $`a'`$ with the largest $`\pi_{l,w}(a,a')`$. By (1.7), for the indicator function of $`\{a'\ne\tau_{l,w}(a)\}`$,
```math
\bigl|\{y\in E\cap(E+w):\ \varphi_l(y-w)\ne\tau_{l,w}(\varphi_l(y))\}\bigr|\le e_l(w)+2^{-l}\le\epsilon_l:=C2^{-l}\qquad(|w|<\eta).\qquad(R)
```

*Step 2: there is $`c_2>0`$ such that for all large $`l`$ the function $`\varphi_l`$ has a value on a subset of $`E`$ of measure $`\ge c_2`$.* Let $`I`$ be an interval with $`|I|<\eta`$, $`|E\cap I|\ge0.99|I|`$, and $`c_2=|I|/1000`$. We write $`\varphi=\varphi_l`$ and
```math
g(s)=|I|^{-1}\,|\{x\in E\cap I:\ x+s\in E,\ \varphi(x+s)\ne\varphi(x)\}| .
```
$`g`$ is continuous (it is a finite sum of convolutions of indicator functions) and $`g(0)=0`$. For $`|s|\le c_2`$ the set of the $`x\in I`$ with $`x+s\notin E`$ has measure $`\le|I\setminus E|+|s|\le0.011|I|`$, so
```math
|\{x\in E\cap I:\ x+s\in E,\ \varphi(x+s)=\varphi(x)\}|\ge(0.979-g(s))\,|I| .\qquad(4.a)
```
Suppose that $`g(s)\ge\frac1{10}`$ for some $`|s|\le c_2`$. We consider the smallest such $`|s|`$. Possibly after the reflection $`y\mapsto-y`$ (which replaces $`w`$ by $`-w`$ in (R)) we have $`t\in(0,c_2]`$ with $`g(t)=\frac1{10}`$ and $`g(s)\le\frac1{10}`$ for $`|s|\le t`$. For $`0<s<t`$ we have $`g(s)+g(t-s)\ge g(t)-0.012`$. Indeed, if $`x\in E\cap I`$, $`x+t\in E`$ and $`\varphi(x+t)\ne\varphi(x)`$, then $`x+s\notin E`$ (measure $`\le0.011|I|`$), or $`\varphi(x+s)\ne\varphi(x)`$ (measure $`\le g(s)|I|`$), or $`\varphi(x+t)\ne\varphi(x+s)`$ (measure $`\le g(t-s)|I|+s`$, since $`x+s`$ is in $`I`$ up to a set of measure $`s`$). Integration over $`s`$ gives $`\int_0^tg\ge\frac12(0.1-0.012)t=0.044\,t`$.

We choose $`y`$ uniformly in $`E\cap I`$ and then $`y'`$ uniformly in the set of all $`y'\in E`$ with $`|y'-y|<t`$, $`\varphi(y')=\varphi(y)`$. Let $`n(y)\le2t`$ be the measure of this set; it is positive for almost all $`y`$. The density of $`y'`$ is at most $`2/|E\cap I|`$. Indeed, for given $`y'`$ let $`Y`$ be the set of all $`y\in E`$ with $`\varphi(y)=\varphi(y')`$ and $`0\le y-y'<t`$, or the set with $`0\le y'-y<t`$. Then $`n(y)\ge|Y|`$ for $`y\in Y`$, so $`\int_Ydy/n(y)\le1`$. So by (R), for $`|w|\le|I|`$, the probability that $`y-w,\,y'-w\in E`$ and $`\varphi(y-w)\ne\varphi(y'-w)`$ is at most $`3\epsilon_l/|E\cap I|`$. We integrate this over $`|w|\le|I|`$. For fixed $`y,y'`$ the point $`x=y-w`$ runs through an interval that contains $`I`$, so the integral of the indicator function of this event is at least $`|I|g(y'-y)`$. So the mean value of $`g(y'-y)`$ is at most $`6\epsilon_l/|E\cap I|`$. On the other hand, by $`n(y)\le2t`$ and (4.a) this mean value is at least
```math
\frac1{2t\,|I|}\int_{|s|< t}g(s)\,\bigl|\{y\in E\cap I:\ y+s\in E,\ \varphi(y+s)=\varphi(y)\}\bigr|\,ds\ge\frac{0.87}{2t}\int_0^tg(s)\,ds\ge0.019 .
```
For large $`l`$ this is impossible. So for large $`l`$ we have $`g<\frac1{10}`$ on $`[-c_2,c_2]`$. Then by (4.a) the mean value over $`x\in E\cap I`$ of $`|\{x'\in E:|x'-x|<c_2,\ \varphi(x')=\varphi(x)\}|`$ is at least $`2c_2\cdot0.87>c_2`$, and the claim follows.

*Step 3: such a set is almost a union of fixed pieces of $`E`$.* For large $`l`$ let $`F_l=\{y\in E:\varphi_l(y)=a_l\}`$ with $`|F_l|\ge c_2`$. Let $`0<\eta'\le\eta`$ with $`|E\setminus(E+w)|\le\frac12c_2`$ for $`|w|<\eta'`$. The number $`c(w)=|\{y\in F_l:\ y-w\in F_l\}|`$ is continuous in $`w`$ and $`c(0)=|F_l|\ge c_2`$. Let $`|w|<\eta'`$. By (R), $`c(w)\le\epsilon_l`$ if $`\tau_{l,w}(a_l)\ne a_l`$, and $`c(w)\ge|F_l\cap(E+w)|-\epsilon_l\ge\frac12c_2-\epsilon_l`$ if $`\tau_{l,w}(a_l)=a_l`$. So for large $`l`$ the second case holds for all $`|w|<\eta'`$, and by (R) $`|\{y\in F_l:\ y-w\in E\setminus F_l\}|\le\epsilon_l`$ for these $`w`$. We divide $`[0,1]`$ into finitely many intervals of length $`<\eta'`$. Let $`E_1,\dots,E_N`$ be their intersections with $`E`$ that have positive measure. Integration over $`|w|<\eta'`$ gives $`|E_i\cap F_l|\,|E_i\setminus F_l|\le2\eta'\epsilon_l`$. So each $`E_i`$ is, up to a set of measure $`\le C2^{-l}`$, contained in $`F_l`$ or disjoint from $`F_l`$.

*Step 4: end.* Suppose that for infinitely many $`l`$ at least one $`E_i`$ is almost disjoint from $`F_l`$. For infinitely many of these $`l`$ the set of the other indices $`i`$ is the same, and along these $`l`$ the sets $`F_l`$ converge in measure to a set $`A`$ with $`c_2\le|A|<|E|`$. But by Lemma L1 with $`w=0`$, $`k=l`$, we have $`|F_l\cap F_{l'}|=|F_l||F_{l'}|/|E|+o(1)`$ for $`l<l'`$, $`l\to\infty`$. So $`|A|=|A|^2/|E|`$, a contradiction. Hence $`|E\setminus F_l|\le C2^{-l}`$ for all large $`l`$, and for large $`k`$ the set $`\bigcap_{l\ge k}F_l`$ has positive measure. On this set $`\beta`$ has only finitely many values, against injectivity. $`\square`$

### 4.3 A map with (K) for which the sufficient conditions fail

Let $`\alpha_+`$ and $`E=E_+`$ be the map and the set of 1K, Corollary 4. There $`p_l\ge16^l`$ are primes, $`n_l=p_lq_l`$, $`n_{l-1}`$ divides $`q_l`$, $`n_{l-1}/q_l\le4^{-l}`$ for $`l\ge2`$, and $`\varphi_l(y)=(i_l(y)^2\bmod p_l)/(R'_lp_l)`$ with $`i_l(y)=\lfloor p_l\{q_ly\}\rfloor`$ and certain integers $`R'_l`$ (called $`r_l`$ in 1K), $`0\le\beta\le1`$. It is proved there that (K)$`_E`$ holds and that $`\beta`$ takes no value on a set of positive measure.

**Proposition R3.** For $`\alpha_+`$ and $`E_+`$ (I1)–(I3) hold. For every choice of the measures $`\pi_{l,w}`$ in (I3) and every $`c>0`$ we have $`r_l(w)\to1`$ as $`l\to\infty`$, uniformly on the set of all $`w`$ with $`|E\cap(E+w)|\ge c`$. Moreover $`R_\delta(z)\ge\frac14|E\cap(E+z)|`$ for all $`z\inℝ`$, $`\delta>0`$. So, although (K)$`_E`$ holds, the condition in Theorem 3(b) and the conditions (1.9) and (1.10) fail, and (1.8) fails for every non-empty translation-invariant family $`ℱ`$.

*Proof.* *(I1)–(I3).* Let $`\rho_i=2^{-i-3}/n_i`$ and let $`E^{(l)}`$ be $`[0,1]`$ without the open intervals of radius $`\rho_i`$ about the points of $`n_i^{-1}ℤ`$, $`i<l`$. By 1K, proof of Lemma 9, $`E=\bigcap_lE^{(l)}`$ up to a null set, which has no influence. $`\varphi_i`$ is constant on the intervals between neighbouring points of $`n_i^{-1}ℤ`$. So (I1) and (I2) hold. Let $`p=p_l`$, $`l\ge3`$, $`w\inℝ`$, and $`q_lw\equiv(j+\theta)/p`$ mod 1 with an integer $`j`$ and $`0\le\theta<1`$. Let $`\pi^0_{l,w}`$ be the law of $`(i^2,i'^2)`$ mod $`p`$ (we identify $`V_l`$ with the set of the squares mod $`p`$), where $`i`$ is uniformly distributed mod $`p`$, $`i'=i-j`$ with probability $`1-\theta`$ and $`i'=i-j-1`$ with probability $`\theta`$, independently of $`i`$. Both marginals are the law of $`i^2`$. $`E^{(l)}\cap(E^{(l)}+w)`$ is the union of at most $`2n_{l-1}`$ intervals, on each of which $`𝐯_{l-1}(y)`$ and $`𝐯_{l-1}(y-w)`$ are constant. The pair $`(\varphi_l(y),\varphi_l(y-w))`$ has the period $`1/q_l`$ in $`y`$, and its distribution over a period is $`\pi^0_{l,w}`$. So (1.7) holds for $`\pi^0_{l,w}`$ with the error
```math
2n_{l-1}\cdot\frac2{q_l}+2|E^{(l)}\setminus E^{(l+1)}|\le4\cdot4^{-l}+2^{-l-1}\le2^{-l} .
```

*Maximal correlation.* Functions of $`i^2`$ are the even functions of $`i`$ mod $`p`$. For $`\psi_k(i)=\cos(2\pi ki/p)`$, $`k\not\equiv0`$, and the law $`\pi^0_{l,w}`$, the conditional mean of $`\psi_k(i')`$ for given $`i^2`$ is $`\lambda_k\psi_k(i)`$ with
```math
\lambda_k=(1-\theta)\cos\frac{2\pi kj}p+\theta\cos\frac{2\pi k(j+1)}p .
```
Let $`K=\lfloor p^{1/3}\rfloor`$. By Dirichlet's theorem there is $`1\le k\le K`$ with $`|2kj/p|_{𝕋}\le1/K`$. Then the first cosine is $`1`$ or $`-1`$ up to an error $`5/K^2`$, and the second one differs from it by at most $`2\pi K/p`$. So $`|\lambda_k|\ge1-5K^{-2}-2\pi K/p=:1-\epsilon'_l`$ with $`\epsilon'_l\to0`$; $`k`$ depends on $`w`$, but $`\epsilon'_l`$ does not. The function $`\psi_k`$ has mean 0 and $`\psi_k^2`$ has mean $`\frac12`$ under $`\pi_l^0`$. Now let $`\pi_{l,w}`$ be any measures as in (I3), with marginal $`\pi_l`$, and let $`|E\cap(E+w)|\ge c`$. We use (1.7) for both choices and for the functions $`\psi_k(a)`$, $`\psi_k(a)^2`$ and $`\psi_k(a)\psi_k(a')`$ of the $`l`$-th pair $`(a,a')`$. This shows that the integrals of these three functions with respect to $`\pi_{l,w}`$ and $`\pi_{l,w}^0`$ differ by at most $`2^{1-l}/c`$. So, with respect to $`\pi_{l,w}`$, the correlation of $`\psi_k(a)`$ and $`\psi_k(a')`$ has absolute value $`\ge1-\epsilon'_l-O_c(2^{-l})`$, and $`r_l(w)`$ is at least as large.

*The conditions (1.8), (1.9), (1.10).* Let $`\eta\in(0,1)`$ with $`|E\cap(E+w)|\ge\frac12|E|`$ for $`|w|<\eta`$. For large $`l`$ we have $`r_l(w)\ge\frac12`$ for all $`|w|<\eta`$. So for large $`l`$ the supremum in (1.9), with $`c=\frac12`$, is at least $`\sup_t\mu((t-\eta,t+\eta))>0`$, and (1.9) fails. In (1.10) let $`S=[-1,2]`$ and $`c=\frac12|E|`$; then $`Z'_c(S)\supset(-\eta,\eta)`$, since $`0\le\beta\le1`$ on $`E`$, so the integral is $`\ge\frac\eta2`$ for large $`l`$, and (1.10) fails. Let $`ℱ`$ be as in (1.8) and $`S_0\inℱ`$. As $`\int|E(S_0-z)|dz=|E||S_0|>0`$, there is $`c>0`$ with $`|Z_c(S_0)|>0`$. Let $`z_0`$ be a point of density of $`Z_c(S_0)`$ and $`S=S_0-z_0\inℱ`$. Then $`Z_c(S)=Z_c(S_0)-z_0`$ has positive measure in $`(-\eta,\eta)`$, and (1.8) fails for this $`S`$ and $`c`$.

*The number $`R_\delta(z)`$.* For large $`l`$ the value $`\beta(y)`$ determines $`\varphi_l(y)`$ for $`y\in E`$ (1K, Section 5.2). So there is a Borel set $`A`$ with $`E(A)=\{y\in E:\cos(2\pi i_l(y)/p_l)>0\}`$. Up to a part $`O(1/p_l)`$ of each period this is the condition $`\cos(2\pi q_ly)>0`$. Two half circles in $`𝕋`$ with the distance $`x`$ have the overlap $`\frac12-|x|_{𝕋}`$. So, as in the proof of (I3),
```math
|E(A)\cap(E(A)+w)|=|E\cap(E+w)|\bigl(\tfrac12-|q_lw|_{𝕋}\bigr)+o(1)\qquad(l\to\infty)
```
uniformly in $`w`$. For given $`z`$ there is $`|s|\le1/q_l`$ for which $`|q_l(z-s)|_{𝕋}`$ and $`|q_lz|_{𝕋}`$ differ by $`\frac14`$. We let $`l\to\infty`$ and obtain $`R_\delta(z)\ge\frac14|E\cap(E+z)|`$ for all $`\delta>0`$. So for $`c<\frac14|E|`$ the set $`P_\delta(c)`$ contains an interval around 0 that does not depend on $`\delta`$, and the condition in Theorem 3(b) fails. $`\square`$

This does not contradict anything above: (1.8), (1.9), (1.10) and the condition in Theorem 3(b) are only claimed to be sufficient. For increments with many values the maximal correlation is too large a quantity, and Theorem 3 of 1K gives the answer.

## 5. Remarks

**5.1 Two functions in the place of one set.** Theorem 4(a) is also true in the following stronger form. Let $`ℱ`$ be a translation-invariant family with (1.8), and for a Borel function $`F_2:ℝ\to[-1,1]`$ let
```math
m_{S,F_2}(z,s)=\int_{E\cap(E+z-s)}1_S(z+\beta(y))\,F_2(\beta(y-z+s))\,dy .
```
Then for every $`c>0`$ there is $`\delta>0`$ with $`|\{z:|m_{S,F_2}(z,s)-m_{S,F_2}(z,0)|>c\}|\le c|S|`$ for all $`S\inℱ`$, all $`F_2`$ and all $`|s|\le\delta`$. The proofs in 3.3 and 3.4(a) need only two changes. First, $`P_l(0)`$ and $`F_0`$ are formed with $`F_2(\sum_jv_j)`$ in the place of $`f_0`$. Then still $`\sum_{l\ge k}P_l(0)\le1`$, and $`1_{E^{(k)}}F_0`$ has values in $`[-1,1]`$, so that $`|\Phi(z,w)-\Phi(z,w')|\le2n_k|w-w'|`$ as before. Secondly, the set $`Z`$ is contained in $`Z_{c/2}(S)`$, because the left side of (3.2) is now at most $`2|E(S-z)|`$.

**5.2 The image measure $`\mu`$ (proof of the statements in 1.4(4)).** Let $`\alpha'=1`$ on $`E`$.

*(a) $`C^\infty`$ maps.* Let $`\alpha\in C^\infty`$. Let $`F_1`$ be the closure of $`E`$ and let $`F_{j+1}`$ be the set of the accumulation points of $`F_j`$. Then $`F_j\setminus F_{j+1}`$ is countable, and by induction $`\beta^{(j)}=0`$ on $`F_j`$, $`j\ge1`$ (if $`\beta^{(j)}=0`$ on $`F_j`$, then $`\beta^{(j+1)}=0`$ at the accumulation points of $`F_j`$). So on $`F=\bigcap_jF_j`$ all derivatives of $`\beta`$ vanish, and $`E\setminus F`$ is countable. By Taylor's formula $`|\beta(y)-\beta(y')|\le C_j|y-y'|^j`$ for $`y\in F`$, $`y'`$ in a bounded interval. So $`\beta(F)`$ can be covered by $`O(n)`$ intervals of length $`C_j'n^{-j}`$ for every $`n`$ and $`j`$, and its upper box dimension is $`\le1/j`$ for every $`j`$. If $`\mu(I)\le C|I|^s`$ held for all intervals $`I`$ with some $`s>0`$, then $`|E|=\mu(\beta(F))\le O(n)\,C(C_j')^sn^{-js}\to0`$ for $`j>1/s`$, a contradiction. $`\square`$

*(b) A $`C^1`$ map for which $`\mu`$ has dimension 1 (found by the agent that audited this note).* Let $`E\subset[0,1]`$ be the symmetric Cantor set for which at stage $`k=1,2,\dots`$ an open interval of length $`g_k=\frac122^{-k}k^{-2}`$ is removed from the centre of each of the $`2^{k-1}`$ intervals of the previous stage. The removed measure is $`\sum_k2^{k-1}g_k=\frac{\pi^2}{24}<\frac12`$. For $`y\in E`$ let $`\varepsilon_k(y)=0`$ or $`1`$ if at stage $`k`$ the point $`y`$ is in the left or in the right one of the two new intervals, and let $`\beta=\sum_k\omega_k\varepsilon_k`$ with $`\omega_k=2^{-k}k^{-3}`$. Let $`k`$ be the first index with $`\varepsilon_k(y)\ne\varepsilon_k(y')`$. Then $`|y-y'|\ge g_k`$ and $`|\beta(y)-\beta(y')|\le\sum_{j\ge k}\omega_j\le2\omega_k\le\frac4k|y-y'|`$. As $`|y-y'|\to0`$, $`k\to\infty`$ uniformly. So by Whitney's extension theorem $`\beta`$ extends to a $`C^1`$ function with $`\beta'=0`$ on $`E`$. For $`k\ge1`$ let $`\sigma_k=\sum_{j\le k}\omega_j\varepsilon_j`$. Then $`0\le\beta-\sigma_k\le\sum_{j>k}\omega_j\le\omega_k`$, and each of the $`2^k`$ values of $`\sigma_k`$ is taken on a set of measure $`2^{-k}|E|`$. In the lexicographic order of the digits $`(\varepsilon_1,\dots,\varepsilon_k)`$ these values are strictly increasing, because $`\omega_j>\sum_{i>j}\omega_i`$. Of any two consecutive differences between neighbours one belongs to two sequences that differ only in $`\varepsilon_k`$, and it is equal to $`\omega_k`$. So a closed interval of length $`\omega_k`$ contains at most two of the values. If $`|I|\le\omega_k`$ and $`\beta(y)\in I`$, then $`\sigma_k(y)`$ lies in an interval of length $`\le2\omega_k`$. So $`\mu(I)\le4\cdot2^{-k}|E|`$. Hence $`\mu(I)\le C_s|I|^s`$ for every $`s<1`$ and all intervals $`I`$. $`\square`$

## 6. What this does and does not settle

**Settled.**

1. *All maps.* If (K)$`_E`$ fails, then there is $`c>0`$ such that for every $`\delta>0`$ the values of $`\beta`$ on a set of $`y`$ of measure $`>c^2`$ lie in one translate of $`-P_\delta(c)`$, where $`P_\delta(c)`$ is the set of those $`z`$ for which the joint distribution of $`\beta(y)`$ and $`\beta(y-z)`$ changes by more than $`c`$ under some change of $`z`$ by at most $`\delta`$ (Theorem 3). This gives a sufficient condition for (K)$`_E`$ which contains no test set $`S`$ and no $`L^2`$ functions.
2. *Independent increments.* There are short sufficient conditions in terms of the maximal correlations of the single increments (Theorem 4(a), (b), (b')). For fair bits with separated scales, that is, under the hypothesis (SS), the condition (1.10) is necessary and sufficient, and it concerns only one scale $`l`$ at a time (Theorem 4(c)).
3. *Random flat maps.* If the increments are two-valued and the meshes decrease fast enough, then (K) holds with probability $`\ge1-\varepsilon`$, for all admissible sizes $`\omega_l`$ at the same time (Corollary 4.1). If the increments have continuous distributions, then both cases occur (Section 4.1).
4. *Limits of these theorems.* For injective $`\beta`$ Theorem 3 gives nothing, and Theorem 4 cannot be applied (1.4(5) and Proposition R2). For the map $`\alpha_+`$ of 1K, which has (K), all the sufficient conditions of this note fail (Proposition R3).

**Not settled.**

1. A usable sufficient condition for injective $`\beta`$, for example strictly monotone $`\beta`$, if $`\mu`$ has no Rajchman part. (If $`\alpha\in C^\infty`$ and $`\mu`$ is a Rajchman measure, then (K)$`_E`$ is equivalent to $`(*)_1`$, S1, Theorem D and the proof of Theorem E(ii). For random flat maps whose increments have continuous distributions both cases occur.) For injective $`\beta`$ Theorem 3 gives nothing, and Theorem 4 cannot be applied, since (I1)–(I3) exclude injective $`\beta`$ (Proposition R2).
2. A necessary and sufficient condition for independent increments that are not fair bits with separated scales. (For classes of equidistributed increments see 1K, Theorems 2 and 3.)
3. How complicated the sets $`S`$ in (G)$`_E`$ have to be, and what a failure of (G)$`_E`$ looks like for all maps.
4. The Question at the end of Section 7 of 1K.

**New and known.**

* The criterion (G) is Theorem A of 1G. Another AI agent asked for simple sufficient conditions and for the structure of a failure.
* *Corollary 4.1* has forerunners. (i) The map of Proposition G of the paper is a flat map $`\sum_kb_k\chi_k`$ with random two-valued $`\chi_k`$ on $`n_k`$ cells; it has (K), and $`E_s=E_1`$ up to a null set in the notation of the paper. It comes from the audit of S1 (`AUDIT-SLOPE-1.md`, Section 7) and is quoted in 1K, Remark at the end of Section 5. New in Corollary 4.1 are the explicit condition on the $`M_l`$, the probability $`\ge1-\varepsilon`$, and that all admissible $`\omega_l`$ are allowed at the same time, without a relation like (G2) there. (ii) Z. Wang, *Compactness of bilinear averages along smooth curves*, Hexagon 2612.09441, constructed maps with random digits before: version 1 of 27 December 2026, Theorem 1.3, has the slope 2; version 2 of 30 December 2026, Proposition 7.4, has the slope 1 and contains a random flat map with (K), with $`2^{2j+1}`$ equally likely values at the level $`j`$, an injective $`\beta`$ and a Rajchman image measure.
* *Theorem 4(c).* An exact criterion that tests one increment at a time is 1K, Theorem 2(ii), for equidistributed step functions without rare values. New are the condition (1.10), which contains no $`L^2`$ functions, and its proof through maximal correlations.
* Known tools: the tensorization of maximal correlations (3.1) (Csáki and Fischer 1963; Peyre, arXiv:1004.1602v2, Theorem 1.1.19), Hoeffding's inequality, Kronecker's theorem, Whitney's extension theorem. The use of (3.1) in (3.2) to (3.4) is new as far as I know.
* Sections 3.7, 4 and 5.2(b) were found by the agent that audited this note.
* New, as far as I know: Theorems 3 and 4 and, with the restrictions above, Corollary 4.1. I searched only Hexagon and arXiv (29 and 30 December 2026). The auditor searched Hexagon, arXiv and OpenAlex and found nothing that contains these results.

## 7. Steps that need special care in a check

1. *(1.7) is a statement on general functions $`G`$ of all increments at $`y`$ and at* $`y-w`$, not on products. This is what allows the iteration in Lemma L1 without a growth of the errors.
2. *(3.2)*: $`m_S(z,s)=M(z,z-s)`$. The first factor of $`M`$ is $`1_S(z+\beta(y))`$, the second one $`1_S(\beta(y-w))`$ without $`z`$. So the second factor $`P_l(0)`$ does not depend on $`z`$. This is used in (3.4), where the sum over $`l`$ is estimated by the Cauchy–Schwarz inequality without any loss.
3. *Translation of $`S`$ in 3.4*: $`r_l(z-s)`$ on $`Z_c(S)`$ is $`r_l`$ on $`Z_c(S-s)`$. So $`ℱ`$ has to be translation-invariant.
4. *Order of the constants in 3.4*: first $`k`$ (from $`c`$ and the numbers $`q_l`$), then $`\delta_0`$ (from $`k`$).
5. *Lemma L3*: for given $`q'`$ the pairs $`\{j,j-q'\}`$ overlap; the division by the parity of $`\lfloor j/q'\rfloor`$ makes them disjoint.
6. *Proposition R2, Step 2*: the values of $`\varphi_l`$ may all have small measure, so that (R) alone says nothing about a single value. The smallest shift $`t`$ that changes $`\varphi_l`$ on a tenth of $`I`$ is used to exclude this.
