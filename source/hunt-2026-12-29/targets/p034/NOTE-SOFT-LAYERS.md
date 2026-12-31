*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). This note does not answer the question of P034, whether every set Λ with A(Λ) = B_0(Λ) is a Sidon set, for the integers or for any other group in which it was open, and it does not prove statement (II) of `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md`, on finite sets with many relations; both stay open. What is proved are necessary conditions. Two other AI agents, who had no part in writing the text, audited its first version, each of them a part: Sections 0 to 4 (`AUDIT-SOFT-LAYERS-1.md`), and Sections 5 to 8, the paragraph "Norm" in Section 2, Theorem 2 and the sources (`AUDIT-SOFT-LAYERS-2.md`). Both verdicts are VALID WITH MINOR FIXES: no error and no gap in a statement or a proof. The findings concern a credit to L. Rodríguez-Piazza, references, sentences of the summary, the finiteness of the set E in Corollaries 2 and 4, and the quantifiers and the range of the sufficient condition (7.3); they are corrected here, and the corrections were not audited again. The reports contain second derivations of the paragraph "Norm", of Theorems 1 and 2, of Corollary 4 and of Lemma 5 (a), written with knowledge of this text; there is no independent reconstruction. Before the audits the text was checked by another AI agent, whom the author had asked to look for errors; Section 8 says what is due to this agent. The results depend on `NOTE-LAYERED-SETS.md` (Lemmas 0.1, 2.1, 2.2, 4.1 and 4.3 there) and, for the numbers of elements in Corollaries 2 and 4, on Theorem 2 of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`. The text is not refereed, and no human has checked it. sha256 of the audited version: 2d00554b1c9277f2ec22047f5584faa92840232d57640cc6a310a4501075f0e2.*

# Soft layers: the theorem on layered sets with a probability measure in place of a subgroup

**Summary.** Let $`\Lambda`$ be a set in the dual $`\Gamma`$ of a compact abelian group $`G`$ with $`A(\Lambda)=B_0(\Lambda)`$ (property (S)). For a probability measure $`J`$ on $`G`$ with a bounded density let $`\mathrm{cl}_\tau(J)=\{\chi:|\hat J(\chi)|\ge\tau\}`$. We prove a form of the theorem on layered sets ([L], Corollary E1) in which the finite subgroup $`V`$ is replaced by $`\mathrm{cl}_\tau(J)`$ and $`\log|V|`$ by $`\log\|J\|_\infty`$: if a finite set $`X\subset\Gamma`$ is independent relative to $`J`$ in a weak sense, which allows relations, and if all translates $`x+\mathrm{cl}_\tau(J)`$, $`x\in X`$, contain $`K(\Lambda,L,\tau)`$ or more elements of $`\Lambda`$, then $`|X|\le\frac1L\log\|J\|_\infty`$ (Theorem 1). For the "soft closure" $`\mathrm{cl}_\tau(Y)`$ of a finite sequence $`Y`$ this gives the bound $`|X|\le|Y|/L`$ for such sets $`X`$, without any condition on $`Y`$ (Corollary 1; here $`K`$ depends also on a parameter in the definition of the closure). If $`X`$ is quasi-independent and all translates $`x+\mathrm{cl}_\tau(J)`$, $`x\in X`$, contain $`K(\Lambda,1,\tau)`$ or more elements of $`\Lambda`$, then $`|X|\le256\,\tau^{-2}\log\|J\|_\infty`$, whatever the relations between $`X`$ and $`J`$ are (Theorem 2). The set of all $`\chi`$ for which $`\chi+\mathrm{cl}_\tau(J)`$ is rich lies in the soft closure of a measure which is not much larger than $`J`$ (Theorem 3). For sets of integers with (S) we get: for every $`N\ge2`$ at most $`C(\Lambda)(\log N)^2`$ elements of $`\Lambda`$ lie in intervals of length $`N`$ with $`K(\Lambda)`$ or more elements of $`\Lambda`$ (Corollary 2). More generally, let $`q(H)`$ be the largest number of elements of a quasi-independent subset of $`H`$; then for every finite set $`H\not\subset\{0\}`$ the set of all elements of $`\Lambda`$ which lie in translates of $`H`$ with $`K(\Lambda)`$ or more elements of $`\Lambda`$ has at most $`C(\Lambda)q(H)^2`$ elements, and each of its finite quasi-independent subsets has at most $`2^{13}q(H)`$ elements (Corollary 4). All this follows from a theorem on probability kernels (Theorem 4) and, for the numbers of elements in Corollaries 2 and 4, from Theorem 2 of [T]. Theorem 4 also shows: if $`A\subset\Lambda\setminus\{0\}`$ is finite and nonempty, then for every probability kernel from a torus $`𝕋^X`$ to $`G`$ fewer than $`\frac1Lq(A)`$ letters $`x\in X`$ have an influence of modulus at least $`\beta`$ on $`K(\Lambda,L,\beta)`$ or more elements of $`A`$ (Theorem 5). **The text does not prove statement (II) of [W], and it does not answer the question of Pigno and Saeki.** Section 7 shows that (II) would follow from a statement in which neither (S) nor the constants $`N_\delta(A)`$ of [W] occur, and says what is missing.

## 0. Conventions and quoted facts

$`G`$ is a compact abelian group with normalised Haar measure $`dg`$, and $`\Gamma`$ is its discrete dual, written additively. The elements of $`\Gamma`$ are functions on $`G`$, $`(\gamma+\gamma')(g)=\gamma(g)\gamma'(g)`$. Measures on $`G`$ are regular Borel measures, and $`\hat\nu(\chi)=\int\bar\chi\,d\nu`$; so $`\hat\nu(-\chi)=\overline{\hat\nu(\chi)}`$ for $`\nu\ge0`$. If a probability measure $`J`$ has a bounded density with respect to $`dg`$, then $`\|J\|_\infty\ge1`$ is the essential supremum of this density. In this case $`\sum_\chi|\hat J(\chi)|^2\le\|J\|_\infty`$; so for $`0<\tau\le1`$ the set
```math
\mathrm{cl}_\tau(J)=\{\chi\in\Gamma:|\hat J(\chi)|\ge\tau\}
```
has at most $`\tau^{-2}\|J\|_\infty`$ elements. It is symmetric and contains $`0`$. $`\Lambda\subset\Gamma`$ has property (S) if for every measure $`\mu`$ with $`\hat\mu\in c_0(\Gamma)`$ there is $`f\in L^1(G)`$ with $`\hat f=\hat\mu`$ on $`\Lambda`$. For a finite set $`X\subset\Gamma`$ and $`n\inℤ^X`$ let $`|n|=\sum_x|n_x|`$ and $`n\cdot X=\sum_xn_xx\in\Gamma`$. $`X`$ is *quasi-independent modulo* a set $`V\ni0`$ if $`n\cdot X\in V`$ with $`n\in\{-1,0,1\}^X`$ holds only for $`n=0`$, and *quasi-independent* if this holds for $`V=\{0\}`$.

*Facts from* [L]. For $`u\inℂ`$ put $`u^{(1)}=u`$, $`u^{(-1)}=\bar u`$ and $`\psi(u)=u/\max(1,|u|)`$; so $`\psi(\zeta u)=\zeta\psi(u)`$ for $`|\zeta|=1`$. For finite $`H,H'\subset\Gamma`$ let $`\mathrm{ov}(H,H')`$ be the maximum of $`|(H+v)\cap sH'|`$ over all $`v\in\Gamma`$ and $`s=\pm1`$, where $`sH'=\{sh:h\in H'\}`$; this number does not change if $`H`$ and $`H'`$ are translated. For an integer $`m\ge2`$ a finite set $`H\subset\Gamma`$ is called *$`m`$-free* if there is $`q\in\{2,\dots,m\}\cup\{\infty\}`$ such that $`\sum_{h\in H}c_hh=0`$ with integers $`|c_h|\le m`$ holds only if $`q`$ divides all $`c_h`$ ($`c_h=0`$ if $`q=\infty`$), and $`qh=0`$ for all $`h\in H`$ if $`q<\infty`$. Subsets of $`m`$-free sets are $`m`$-free.

* **(L1)** ([L], Lemma 0.1) If $`\Lambda`$ has (S), then for every $`c>0`$ there are $`\delta\in(0,1)`$ and a finite set $`\Phi\subset\Lambda`$ such that $`|\int p\,d\nu|\le c\|p\|_\infty`$ for every trigonometric polynomial $`p`$ with spectrum in $`\Lambda\setminus\Phi`$ and every probability measure $`\nu`$ on $`G`$ with $`|\hat\nu(\chi)|\le\delta`$ for all $`\chi\ne0`$.
* **(L2)** ([L], Lemma 4.3) If $`\Lambda`$ has (S), then there is an integer $`N_1\ge1`$ such that $`\Lambda`$ contains no set $`A_1+A_2`$ with $`|A_1|\ge N_1`$ and $`|A_2|\ge N_1`$.
* **(L3)** ([L], Lemma 2.1) For all integers $`m\ge2`$, $`d\ge1`$ there is an integer $`K_0(m,d)\ge1`$ such that every finite $`H\subset\Gamma`$ with $`|H|\ge K_0(m,d)`$ contains a set $`H'`$ with $`d`$ elements such that $`H'-v`$ is $`m`$-free for some $`v\in\Gamma`$.
* **(L4)** ([L], Lemma 2.2 (b)) If $`H`$ is $`m`$-free, $`|H|=d\ge1`$, $`|\varepsilon_h|=1`$ and $`S=d^{-1/2}\sum_{h\in H}\varepsilon_hh`$, then $`\int\min(|S|,|S|^2)\,dg\ge\frac14`$.
* **(L5)** ([L], Lemma 4.1) For every $`\delta\in(0,1)`$ there are an integer $`m\ge2`$, $`\theta\in(0,1)`$ and $`d_0`$, depending only on $`\delta`$, such that the following holds. Let $`(H_x)_{x\in I}`$ be a finite family of $`m`$-free sets with $`|H_x|=d\ge d_0`$ and $`\mathrm{ov}(H_x,H_{x'})<\theta d`$ for $`x\ne x'`$; let $`|\varepsilon_{xh}|=1`$ and $`S_x=d^{-1/2}\sum_{h\in H_x}\varepsilon_{xh}h`$. Then $`2^{-|I_0|}|\int\chi\prod_{x\in I_0}\psi(S_x)^{(\sigma_x)}dg|\le\delta`$ for every nonempty $`I_0\subset I`$, all $`\sigma\in\{1,-1\}^{I_0}`$ and all $`\chi\in\Gamma`$.
* **(L6)** ([L], (0.3)) If $`\zeta_1,\dots,\zeta_n`$ are independent and uniformly distributed on $`𝕋=\{|z|=1\}`$ and $`u_i\inℂ`$, $`|u_i|\le1`$, then $`ℙ(|\sum_iu_i\zeta_i|\ge s)\le4e^{-s^2/(2n)}`$ for $`s\ge0`$. (In [L] for $`|u_i|=1`$; the proof is the same, since $`𝔼e^{\lambda\mathrm{Re}(u\zeta_1)}=\sum_k(\lambda|u|/2)^{2k}/(k!)^2\le e^{\lambda^2/4}`$ for $`|u|\le1`$, $`\lambda\ge0`$.)

(L4) and (L5) also hold if only translates $`H-v`$, $`H_x-v_x`$ of the sets are $`m`$-free: we have $`S_x=v_xS_x^\circ`$ with $`S_x^\circ=d^{-1/2}\sum_h\varepsilon_{xh}(h-v_x)`$, so $`|S_x|=|S_x^\circ|`$ and $`\psi(S_x)=v_x\psi(S_x^\circ)`$, and in (L5) only the character $`\chi`$ changes.

## 1. Results

Let $`\mu_4=\{1,i,-1,-i\}`$. For a finite $`X\subset\Gamma`$ let $`\Omega_X=\mu_4^X`$, let $`\mathrm u`$ be the uniform probability on $`\Omega_X`$, and for a probability measure $`J`$ on $`G`$ let
```math
P(g,w)=\prod_{x\in X}\bigl(1+\mathrm{Re}(\overline{w_x}\,x(g))\bigr)\ge0,\qquad\varphi_X(w)=\int P(g,w)\,dJ(g),\qquad D_J(X)=\sum_{w\in\Omega_X}\mathrm u(w)\,\varphi_X(w)\log\varphi_X(w)
```
$`(0\log0=0`$, $`D_J(\emptyset)=0)`$. In words: $`g`$ has the law $`J`$, and given $`g`$ the $`w_x`$ are independent noisy copies of the values $`x(g)`$. Then $`w`$ has the law $`\varphi_X\mathrm u`$, and $`D_J(X)`$ is the relative entropy of this law with respect to the uniform distribution. Since $`1+\mathrm{Re}(\bar wz)=\sum_{\nu\in\{-1,0,1\}}2^{-|\nu|}w^{-\nu}z^\nu`$ for $`|w|=|z|=1`$, with $`w^{-n}=\prod_xw_x^{-n_x}`$
```math
P(g,w)=\sum_{n\in\{-1,0,1\}^X}2^{-|n|}w^{-n}\,(n\cdot X)(g),\qquad\varphi_X(w)=\sum_{n\in\{-1,0,1\}^X}2^{-|n|}w^{-n}\,\overline{\hat J(n\cdot X)}.\qquad(1.1)
```
The functions $`w\mapsto w^{-n}`$, $`n\in\{-1,0,1\}^X`$, are different characters of the finite group $`\Omega_X`$, hence orthonormal in $`L^2(\mathrm u)`$. In particular $`\sum\mathrm u\varphi_X=1`$.

**Lemma 1.** *(a) $`D_J(X)\ge0`$, and $`D_J(X)=0`$ if and only if $`X`$ is quasi-independent modulo $`\{\chi:\hat J(\chi)\ne0\}`$.*
*(b) $`D_J(X)\le\log\bigl(1+\sum_{n\ne0}4^{-|n|}|\hat J(n\cdot X)|^2\bigr)`$, where $`n`$ runs through $`\{-1,0,1\}^X\setminus\{0\}`$.*
*(c) $`D_J(X_0)\le D_J(X)`$ for $`X_0\subset X`$.*
*(d) If $`X`$ is quasi-independent and $`J`$ has a bounded density, then $`D_J(X)\le\log\|J\|_\infty`$.*

*Proof.* (a) A relative entropy is $`\ge0`$, and it is $`0`$ only if $`\varphi_X=1`$, that is, by (1.1), if $`\hat J(n\cdot X)=0`$ for all $`n\ne0`$. (b) As $`\log`$ is concave and $`\sum\mathrm u\varphi_X=1`$, $`D_J(X)\le\log\sum\mathrm u\varphi_X^2`$; use (1.1) and the orthonormality. (c) Since $`\sum_{\zeta\in\mu_4}\mathrm{Re}(\bar\zeta z)=0`$, $`\varphi_{X_0}(w')`$ is the mean of $`\varphi_X(w',w'')`$ over $`w''\in\Omega_{X\setminus X_0}`$; and $`t\log t`$ is convex. (d) By (1.1) $`\int P(g,w)\,dg=\sum_{n\cdot X=0}2^{-|n|}w^{-n}=1`$ for every $`w`$. So $`\varphi_X\le\|J\|_\infty`$, and $`\sum\mathrm u\varphi_X=1`$. $`\square`$

**Theorem 1.** *Let $`\Lambda\subset\Gamma`$ have (S), $`L\ge1`$, $`\tau\in(0,1]`$. There is an integer $`K\ge1`$, depending only on $`\Lambda,L,\tau`$, with the following property. Let $`J`$ be a probability measure on $`G`$ with a bounded density, and let $`X\subset\Gamma`$ be a finite set with*
```math
|\Lambda\cap(x+\mathrm{cl}_\tau(J))|\ge K\ \text{ for all }x\in X\qquad\text{and}\qquad D_J(X)\le\tfrac{\tau^2}{256}|X| .
```
*Then $`|X|\le\frac1L\log\|J\|_\infty`$. Consequently, for every finite* $`X\subset\Gamma`$
```math
\bigl|\{x\in X:|\Lambda\cap(x+\mathrm{cl}_\tau(J))|\ge K\}\bigr|\le\max\Bigl(\frac{256}{\tau^2}D_J(X),\ \frac1L\log\|J\|_\infty\Bigr).\qquad(1.2)
```

(1.2) follows from the first statement: let $`X_0`$ be the set on the left side. If $`|X_0|>256\,\tau^{-2}D_J(X)`$, then $`D_J(X_0)\le D_J(X)<\frac{\tau^2}{256}|X_0|`$ by Lemma 1 (c), and we can use the first statement for $`X_0`$.

*Example.* If $`V\subset\Gamma`$ is a finite subgroup and $`J`$ is the Haar measure of $`V^\perp=\{g:\gamma(g)=1\text{ for }\gamma\in V\}`$, then $`\hat J=1_V`$ and $`\|J\|_\infty=|V|`$, and $`D_J(X)=0`$ means that $`X`$ is quasi-independent modulo $`V`$. With $`\tau=1`$ we get Corollary E1 of [L], up to the value of $`K`$.

**Theorem 2.** *Let $`\Lambda`$ have (S), $`\tau\in(0,1]`$, and let $`K`$ be the number of Theorem 1 for $`L=1`$. Let $`J`$ be a probability measure on $`G`$ with a bounded density. Then every quasi-independent finite set of elements $`\chi\in\Gamma`$ with $`|\Lambda\cap(\chi+\mathrm{cl}_\tau(J))|\ge K`$ has at most $`256\,\tau^{-2}\log\|J\|_\infty`$ elements.*

*Proof.* (1.2) with $`L=1`$ and Lemma 1 (d). $`\square`$

**Theorem 3.** *Let $`\Lambda`$ have (S), $`L\ge1`$, $`\tau\in(0,1]`$, and let $`K`$ be the number of Theorem 1. For every probability measure $`J`$ on $`G`$ with a bounded density there is a probability measure $`J'`$ on $`G`$ with a bounded density and the following properties: $`\hat J'\ge|\hat J|^2`$ on $`\Gamma`$; $`\log\|J'\|_\infty\le(1+\frac1L)\log\|J\|_\infty`$; and*
```math
\hat J'(\chi)\ge\tfrac{\tau^2}{128}\qquad\text{for all }\chi\in\Gamma\text{ with }|\Lambda\cap(\chi+\mathrm{cl}_\tau(J))|\ge K .
```
*In particular there are at most $`2^{14}\tau^{-4}\|J\|_\infty^{1+1/L}`$ such $`\chi`$.*

*Soft closures.* Let $`b>0`$, and let $`Y=(y_1,\dots,y_m)`$, $`m\ge1`$, be a sequence in $`\Gamma`$; we write $`|Y|=m`$. For $`k\inℤ^m`$ let $`k\cdot Y=\sum_ik_iy_i`$ and $`|k|_2^2=\sum_ik_i^2`$, and let
```math
f(\chi)=\sum_{k\inℤ^m,\ k\cdot Y=\chi}e^{-b|k|_2^2},\qquad\rho_Y(\chi)=\frac{f(\chi)}{f(0)},\qquad S(Y)=\sum_{\chi\in\Gamma}\rho_Y(\chi),\qquad\mathrm{cl}_\tau(Y)=\{\chi:\rho_Y(\chi)\ge\tau\}.
```
Then $`f(0)\ge1`$ and $`S(Y)=\theta_b^m/f(0)\le\theta_b^{|Y|}`$ with $`\theta_b=\sum_{j\inℤ}e^{-bj^2}>1`$. The functions $`\rho_Y`$ (with $`b=\log2`$) are from [Q].

**Proposition 1.** *There is a probability measure $`J_Y`$ on $`G`$ with $`\hat J_Y=\rho_Y`$. It has a continuous density with values in $`[0,S(Y)]`$.*

**Corollary 1.** *Let $`\Lambda\subset\Gamma`$ have (S), $`L\ge1`$, $`b>0`$, $`\tau\in(0,1]`$. There is an integer $`K`$, depending only on $`\Lambda,L,b,\tau`$, such that the following holds for all finite nonempty sequences $`Y`$ in $`\Gamma`$.*
*(a) For every finite set $`X\subset\Gamma`$ at most $`\max(256\,\tau^{-2}D_{J_Y}(X),\,\frac1L|Y|)`$ elements $`x\in X`$ satisfy $`|\Lambda\cap(x+\mathrm{cl}_\tau(Y))|\ge K`$. In particular, if $`X`$ is quasi-independent modulo the subgroup generated by $`Y`$, there are at most $`\frac1L|Y|`$ such elements $`x\in X`$.*
*(b) Every quasi-independent finite set of elements $`\chi\in\Gamma`$ with $`|\Lambda\cap(\chi+\mathrm{cl}_\tau(Y))|\ge K`$ has at most $`256\,\tau^{-2}\log(\theta_b)\,|Y|`$ elements.*

By Lemma 1 (b), $`D_{J_Y}(X)\le\log(1+\sum_{n\ne0}4^{-|n|}\rho_Y(n\cdot X)^2)`$. So relations between $`X`$ and $`Y`$ are allowed in (a), as long as their total weight is not too large. No condition on $`Y`$ is needed; $`Y`$ may have many relations, and $`\Gamma`$ need not contain any finite subgroup except $`\{0\}`$.

**Corollary 2.** *Let $`\Lambda\subset\Gamma`$ have (S) and let $`D\ge1`$. There are $`K`$ and $`C`$, depending only on $`\Lambda`$ and $`D`$, such that the following holds for every finite set $`A\subset\Gamma`$ with $`|A|\ge2`$ and $`|A+A|\le D|A|`$. Let $`E`$ be the set of all elements of $`\Lambda`$ which lie in a translate $`y+A`$, $`y\in\Gamma`$, with $`|\Lambda\cap(y+A)|\ge K`$. Then every finite quasi-independent subset of $`E`$ has at most $`C\log|A|`$ elements, and $`|E|\le C(\log|A|)^2`$. In particular at most $`C(\log|A|)^2`$ pairwise disjoint translates of $`A`$ contain $`K`$ or more elements of $`\Lambda`$.*

*Comments.* (1) For $`\Gamma=ℤ`$ and $`A=\{0,\dots,N-1\}`$, $`N\ge2`$, $`D=2`$: the intervals $`[y,y+N)`$, $`y\inℤ`$, with at least $`K`$ elements of $`\Lambda`$ contain together at most $`C(\log N)^2`$ elements of $`\Lambda`$. Corollary 2 of [D] has the bound $`C(\log|A|\cdot\log(2+\log|A|))^2`$ for the number of disjoint translates. (2) Theorem 1 of [D] has the bound $`\frac1L\log|A|`$ for sets $`X`$ which are quasi-independent modulo $`2A-2A=A+A-A-A`$; it follows, up to the value of $`K`$, from Theorem 1 with $`(1+\frac{\log D}{\log2})L`$ in place of $`L`$ and with the measure $`J`$ in Section 5 below $`(|A|\ge2)`$. The proof of Corollary 2 shows that for quasi-independent $`X`$ one still has the bound $`C(D)\log|A|`$. (3) In a finite group every set has (S), and $`K`$ depends on $`\Lambda`$. A uniform version, which is not trivial there, is in Section 7.

## 2. A kernel theorem

A *probability kernel* from $`𝕋^X`$ to $`G`$ ($`X`$ a finite nonempty set) is a family $`(T_w)_{w\in𝕋^X}`$ of probability measures on $`G`$ for which all functions $`w\mapsto\hat T_w(\chi)`$, $`\chi\in\Gamma`$, are Borel functions; $`a(b,x)=\int_{𝕋^X}w_x\hat T_w(b)\,dw`$ is the *influence* of $`x\in X`$ on $`b\in\Gamma`$ (normalised Haar measure $`dw`$).

**Theorem 4.** *Let $`\Lambda\subset\Gamma`$ have (S), $`L\ge1`$, $`\tau,\beta\in(0,1]`$. There is an integer $`K_1\ge1`$, depending only on $`\Lambda,L,\tau,\beta`$, with the following property. Let $`X`$ be a finite nonempty set, $`(T_w)`$ a probability kernel from $`𝕋^X`$ to $`G`$, $`J`$ a probability measure on $`G`$ with a bounded density, and for every $`x\in X`$ let $`z_x\in\Gamma`$ and let $`A_x\subset\Lambda`$ be a finite set with*
```math
|A_x|\ge K_1,\qquad|a(b,x)|\ge\beta\ \text{ and }\ |\hat J(b-z_x)|\ge\tau\quad(b\in A_x).
```
*Then $`\log\|J\|_\infty>L|X|`$.*

This is a variant of Theorem 2 of [D], where the conclusion is a lower bound for a norming number of $`\bigcup_x(A_x-z_x)`$. The proof is that of [D], Section 3; only the constants and the paragraph "Norm" in Step 3 are different. We give the whole proof.

*Constants.* Let $`N_1`$ be as in (L2). Put $`C_0=50\sqrt L/\tau`$ and $`c_*=\beta^2/(32C_0)`$. Let $`\delta,\Phi`$ be as in (L1) for $`c=c_*`$, and let $`m,\theta,d_0`$ be as in (L5) for this $`\delta`$. Put $`\theta_1=\theta^2/9`$ and $`M=2N_1(2/\theta_1)^{N_1}`$. Let $`d\ge d_0`$ be an integer so large that
```math
\theta d\ge2N_1,\qquad81\,M\,\theta^{-2}d^2e^{-\theta d}\le\tfrac1{16},\qquad(2.1)
```
let $`d_1=\lceil8d/\theta\rceil`$ (so $`d_1\le9d/\theta`$), and $`K_1=\lceil\beta^{-2}\rceil(K_0(m,d_1)+|\Phi|)`$. Suppose that $`X,(T_w),J,z_x,A_x`$ satisfy the hypotheses with this number $`K_1`$, but $`\log\|J\|_\infty\le L|X|`$. We derive a contradiction.

*Step 0: disjoint sets.* For $`\chi\in\Gamma`$ and $`n\inℤ^X`$ let $`a(\chi,n)=\int_{𝕋^X}w^n\hat T_w(\chi)\,dw`$; so $`a(b,x)=a(b,𝟏_x)`$, where $`𝟏_x\inℤ^X`$ is the unit vector. These are the Fourier coefficients of the function $`w\mapsto\hat T_w(\chi)`$, whose modulus is at most $`1`$; so
```math
\hat T_w(\chi)=\sum_na(\chi,n)w^{-n}\ \text{ in }L^2(𝕋^X),\qquad\sum_{n\inℤ^X}|a(\chi,n)|^2\le1 .\qquad(2.2)
```
Hence every $`b`$ belongs to at most $`\beta^{-2}`$ of the sets $`A_x`$. So for every $`X_1\subset X`$ the union of the $`A_x`$, $`x\in X_1`$, has at least $`\beta^2\sum_{x\in X_1}|A_x|\ge(K_0(m,d_1)+|\Phi|)|X_1|`$ elements. By Hall's theorem (applied to $`K_0(m,d_1)+|\Phi|`$ copies of every $`x`$) there are pairwise disjoint sets $`A^0_x\subset A_x`$ with $`K_0(m,d_1)+|\Phi|`$ elements.

*Step 1: free subsets.* $`A_x^0\setminus\Phi`$ has at least $`K_0(m,d_1)`$ elements. By (L3) there are $`A^1_x\subset A^0_x\setminus\Phi`$ and $`v_x\in\Gamma`$ such that $`|A^1_x|=d_1`$ and $`A_x^1-v_x`$ is $`m`$-free. The sets $`A_x^1`$ are pairwise disjoint subsets of $`\Lambda\setminus\Phi`$.

*Step 2: partners.* Call $`x\ne x'`$ in $`X`$ *partners* if $`\mathrm{ov}(A^1_x,A^1_{x'})\ge\theta d`$. We claim that every $`x_0\in X`$ has fewer than $`M`$ partners. Let $`x_1,\dots,x_l`$ be partners of $`x_0`$. For each $`i`$ there are $`v'_i\in\Gamma`$ and $`s_i=\pm1`$ such that $`Q_i=\{b\in A^1_{x_0}:b+v'_i\in s_iA^1_{x_i}\}`$ has at least $`\theta d`$ elements. We have $`|Q_i|\ge\theta d\ge\theta_1d_1`$ and $`|Q_i|\ge2N_1`$. So the proportion of the $`N_1`$-element subsets of $`A^1_{x_0}`$ which are contained in $`Q_i`$ is
```math
\prod_{j< N_1}\frac{|Q_i|-j}{d_1-j}\ge\Bigl(\frac{|Q_i|-N_1}{d_1}\Bigr)^{N_1}\ge\Bigl(\frac{\theta_1}2\Bigr)^{N_1}.
```
Hence some $`N_1`$-element set $`Q\subset A^1_{x_0}`$ is contained in $`Q_i`$ for at least $`l(\theta_1/2)^{N_1}`$ indices $`i`$, and for at least half of these $`s_i`$ has the same value $`s`$. Let $`I`$ be this set of indices. For $`i\in I`$ we have $`sv'_i+sQ\subset A^1_{x_i}`$. The elements $`sv'_i`$, $`i\in I`$, are pairwise distinct, because the sets $`A^1_{x_i}`$ are pairwise disjoint and $`Q\ne\emptyset`$. So $`\Lambda`$ contains the set $`\{sv'_i:i\in I\}+sQ`$. By the choice of $`N_1`$ we have $`|I|<N_1`$, that is $`\frac l2(\theta_1/2)^{N_1}<N_1`$ and $`l<M`$.

*Step 3: random choice.* Put $`u_b=\beta^2/|a(b,x)|^2\in(0,1]`$ for $`b\in A_x^1`$. For each $`x\in X`$ let $`A''_x`$ be a random subset of $`A^1_x`$, uniformly distributed among the subsets with $`d`$ elements, and let $`\varepsilon_b`$ $`(b\in\bigcup_xA_x^1)`$ be uniformly distributed on $`𝕋`$, all these variables being independent. Let
```math
S_x=d^{-1/2}\sum_{b\in A''_x}\varepsilon_bb,\qquad S^u_x=d^{-1/2}\sum_{b\in A''_x}u_b\varepsilon_bb .
```

*Overlaps.* Let $`x,x'`$ be partners. For $`v\in\Gamma`$, $`s=\pm1`$ the set $`(A''_x+v)\cap sA''_{x'}`$ can be nonempty only if $`v\in sA^1_{x'}-A^1_x`$; these are at most $`2d_1^2`$ pairs $`(v,s)`$. Fix $`(v,s)`$ and $`A''_{x'}`$. The set $`B=\{b\in A^1_x:b+v\in sA''_{x'}\}`$ has at most $`d`$ elements. Let $`j=\lceil\theta d\rceil`$. A given set of $`j`$ elements of $`A_x^1`$ is contained in $`A''_x`$ with probability $`\prod_{i<j}\frac{d-i}{d_1-i}\le(d/d_1)^j`$. Hence
```math
ℙ(|A''_x\cap B|\ge j)\le\binom dj\Bigl(\frac d{d_1}\Bigr)^j\le\Bigl(\frac{ed}j\cdot\frac d{d_1}\Bigr)^j\le\Bigl(\frac e\theta\cdot\frac\theta8\Bigr)^j\le e^{-\theta d},
```
since $`e/8<e^{-1}`$. So $`ℙ(\mathrm{ov}(A''_x,A''_{x'})\ge\theta d)\le2d_1^2e^{-\theta d}`$. There are at most $`\frac12M|X|`$ pairs of partners. So the expected number of pairs of partners with $`\mathrm{ov}(A''_x,A''_{x'})\ge\theta d`$ is at most $`M|X|d_1^2e^{-\theta d}\le\frac1{16}|X|`$ by (2.1), and with probability at least $`\frac34`$ there are at most $`\frac14|X|`$ such pairs. If $`x\ne x'`$ are not partners, then $`\mathrm{ov}(A''_x,A''_{x'})\le\mathrm{ov}(A^1_x,A^1_{x'})<\theta d`$.

*Norm.* We claim that with probability at least $`\frac34`$
```math
\sum_{x\in X}|S^u_x(g)|\le C_0|X|\qquad\text{for all }g\in G .\qquad(2.3)
```
This will be shown for every fixed choice of the sets $`A''_x`$; so both events occur together with probability at least $`\frac12`$. Let
```math
\tilde S_x=d^{-1/2}\sum_{b\in A''_x}\frac{u_b}{\hat J(b-z_x)}\,\varepsilon_b\,(b-z_x),\qquad\Sigma(y)=\sum_{x\in X}|\tilde S_x(y)|\quad(y\in G).
```
For $`h\in\Gamma`$ we have $`\int h(g-y)\,dJ(y)=\hat J(h)h(g)`$. So $`S^u_x(g)=z_x(g)\int\tilde S_x(g-y)\,dJ(y)`$. Let $`r=L|X|\ge1`$. By Hölder's inequality for the probability measure $`J`$ and the assumption $`\log\|J\|_\infty\le r`$
```math
\sum_{x\in X}|S_x^u(g)|\le\int\Sigma(g-y)\,dJ(y)\le\Bigl(\int\Sigma(g-y)^r\,dJ(y)\Bigr)^{1/r}\le\|J\|_\infty^{1/r}\|\Sigma\|_{L^r(G)}\le e\,\|\Sigma\|_{L^r(G)}\qquad(g\in G).\qquad(2.4)
```
Fix $`y\in G`$. The variables $`\tilde S_x(y)`$, $`x\in X`$, are independent, because the sets $`A''_x`$ are disjoint. The coefficients of $`\varepsilon_b`$ in $`\tau\sqrt d\,\tilde S_x(y)`$ have modulus at most $`1`$; so $`ℙ(\tau|\tilde S_x(y)|\ge s)\le4e^{-s^2/2}`$ by (L6), and $`𝔼\exp(\frac{\tau^2}4|\tilde S_x(y)|^2)\le1+\int_0^\infty\frac s2e^{s^2/4}\,4e^{-s^2/2}ds=5`$. Let $`Z=\tau^2\sum_x|\tilde S_x(y)|^2`$. Then $`𝔼e^{Z/4}\le5^{|X|}`$ and $`\Sigma(y)\le\tau^{-1}(|X|Z)^{1/2}`$. As $`z^{r/2}\le(2r/e)^{r/2}e^{z/4}`$ for $`z\ge0`$,
```math
𝔼\,\Sigma(y)^r\le\bigl(\tau^{-2}|X|\tfrac{2r}e\bigr)^{r/2}5^{|X|}\le\bigl(5\,(2L/e)^{1/2}\tau^{-1}|X|\bigr)^r,
```
since $`r=L|X|\ge|X|`$. By Fubini's theorem $`𝔼\|\Sigma\|^r_{L^r(G)}`$ has the same bound. By Markov's inequality $`\|\Sigma\|_{L^r(G)}\le4^{1/r}\cdot5\,(2L/e)^{1/2}\tau^{-1}|X|`$ with probability at least $`\frac34`$. With (2.4) this gives (2.3), because $`e\cdot4\cdot5\cdot(2/e)^{1/2}<47`$.

We fix a choice for which both events occur, and omit from $`X`$ one element of each pair $`x\ne x'`$ with $`\mathrm{ov}(A''_x,A''_{x'})\ge\theta d`$. The remaining set $`X'`$ satisfies $`|X'|\ge\frac34|X|>0`$ and
```math
\mathrm{ov}(A''_x,A''_{x'})<\theta d\quad(x\ne x'\text{ in }X'),\qquad\sum_{x\in X'}|S^u_x(g)|\le\tfrac43C_0|X'|\quad(g\in G).\qquad(2.5)
```

*Step 4: measures on $`G\times𝕋^X`$.* For $`t\in𝕋^{X'}`$ let
```math
N^t(y,w)=\prod_{x\in X'}\Bigl(1+\tfrac12\mathrm{Re}\bigl(t_xw_x\psi(S_x(y))\bigr)\Bigr)=\sum_{n\in\{-1,0,1\}^{X'}}4^{-|n|}\,t^nw^n\prod_{x:n_x\ne0}\psi(S_x(y))^{(n_x)}\qquad(y\in G,\ w\in𝕋^X).
```
This is nonnegative. The dual group of $`G\times𝕋^X`$ is $`\Gamma\timesℤ^X`$. We regard $`\{-1,0,1\}^{X'}`$ as a subset of $`ℤ^X`$ (with $`n_x=0`$ for $`x\notin X'`$). The Fourier coefficient $`\hat N^t(\chi,n)=\int_G\int_{𝕋^X}\overline{\chi(y)}\,w^{-n}N^t(y,w)\,dw\,dy`$ is $`0`$ for $`n\notin\{-1,0,1\}^{X'}`$, and otherwise
```math
\hat N^t(\chi,n)=4^{-|n|}\,t^n\int_G\overline\chi\prod_{x:n_x\ne0}\psi(S_x)^{(n_x)}\,dy .\qquad(2.6)
```
For $`n=0`$ this is $`1`$ if $`\chi=0`$, and $`0`$ if $`\chi\ne0`$. So $`N^t`$ is a probability density. For $`n\ne0`$ it is at most $`2^{-|n|}\delta`$ in modulus by (L5), because the sets $`A''_x-v_x`$ are $`m`$-free with $`d\ge d_0`$ elements and (2.5) holds. Hence
```math
|\hat N^t(\chi,n)|\le\delta\qquad\text{for all }(\chi,n)\ne(0,0),\ t\in𝕋^{X'} .\qquad(2.7)
```

*Step 5: transport to $`G`$.* For a trigonometric polynomial $`f`$ on $`G`$ let
```math
I^t(f)=\int_G\int_{𝕋^X}\int_{𝕋^X}\Bigl(\int_G\int_Gf(y+s-s')\,dT_{wW}(s)\,dT_W(s')\Bigr)N^t(y,w)\,dW\,dw\,dy ,
```
where $`wW=(w_xW_x)_x`$. For $`f=\overline\chi`$ the bracket is $`\overline{\chi(y)}\,\hat T_{wW}(\chi)\,\overline{\hat T_W(\chi)}`$; so the integrand is measurable and bounded for every trigonometric polynomial. The functional $`I^t`$ is linear, $`I^t(1)=1`$ and $`|I^t(f)|\le\|f\|_\infty`$. The trigonometric polynomials are dense in $`C(G)`$; so $`I^t(f)=\int f\,d\nu^t`$ with a measure $`\nu^t`$ on $`G`$ with $`\|\nu^t\|\le1=\nu^t(G)`$, that is, a probability measure. By (2.2) and Parseval's formula $`\int\hat T_{wW}(\chi)\overline{\hat T_W(\chi)}\,dW=\sum_n|a(\chi,n)|^2w^{-n}`$, and therefore
```math
\hat\nu^t(\chi)=I^t(\overline\chi)=\sum_{n\inℤ^X}|a(\chi,n)|^2\,\hat N^t(\chi,n)\qquad(\chi\in\Gamma).\qquad(2.8)
```
By (2.6) only the finitely many $`n\in\{-1,0,1\}^{X'}`$ contribute. For $`\chi\ne0`$ we get $`|\hat\nu^t(\chi)|\le\delta`$ from (2.7) and (2.2).

*Step 6: conclusion.* Let $`p^t=\sqrt d\sum_{x\in X'}t_xS_x^u=\sum_{x\in X'}\sum_{b\in A''_x}t_xu_b\varepsilon_b\,b`$ for $`t\in𝕋^{X'}`$. The spectrum of $`p^t`$ is contained in $`\Lambda\setminus\Phi`$, and $`\|p^t\|_\infty\le\frac43C_0\sqrt d\,|X'|`$ by (2.5). So (L1) gives
```math
\Bigl|\int p^t\,d\nu^t\Bigr|\le c_*\cdot\tfrac43C_0\sqrt d\,|X'|=\tfrac{\beta^2}{24}\sqrt d\,|X'|\qquad(t\in𝕋^{X'}).\qquad(2.9)
```
On the other hand, for $`x\in X'`$ and $`b\in A''_x`$ we have by (2.8)
```math
\int_{𝕋^{X'}}t_x\int b\,d\nu^t\,dt=\int_{𝕋^{X'}}t_x\,\hat\nu^t(-b)\,dt=\sum_n|a(-b,n)|^2\int_{𝕋^{X'}}t_x\hat N^t(-b,n)\,dt .
```
By (2.6) $`\hat N^t(-b,n)`$ is $`t^n`$ times a number which does not depend on $`t`$, or $`0`$. So only $`n=-𝟏_x`$ gives a contribution, and for this $`n`$ the last integral is $`\frac14\int_Gb\,\overline{\psi(S_x)}\,dy`$. As $`\hat T_w(-b)=\overline{\hat T_w(b)}`$, we have $`a(-b,-𝟏_x)=\overline{a(b,𝟏_x)}`$ and $`u_b|a(-b,-𝟏_x)|^2=\beta^2`$. Hence
```math
\int_{𝕋^{X'}}\int p^t\,d\nu^t\,dt=\frac{\beta^2}4\sum_{x\in X'}\sum_{b\in A''_x}\varepsilon_b\int_Gb\,\overline{\psi(S_x)}\,dy=\frac{\beta^2\sqrt d}4\sum_{x\in X'}\int_GS_x\overline{\psi(S_x)}\,dy .
```
Here $`S_x\overline{\psi(S_x)}=\min(|S_x|,|S_x|^2)`$, and by (L4) the integrals on the right are at least $`\frac14`$. So there is $`t`$ with $`|\int p^td\nu^t|\ge\frac{\beta^2}{16}\sqrt d\,|X'|`$. This contradicts (2.9). $`\square`$

*Remark (dependence on $`\Lambda`$).* (S) is used only through (L1) for $`c=c_*`$ and through (L2). By the proof of Lemma 4.3 in [L] one can take $`N_1=(1+|\Phi|)\,3^{2k_0(\delta)}`$ in (L2), with the numbers $`\delta,|\Phi|`$ in (L1) for $`c=\frac1{33}`$ and the function $`k_0`$ of Lemma 4.2 there. So $`K_1`$ depends on $`\Lambda`$ only through the numbers $`\delta`$ and $`|\Phi|`$ which belong in (L1) to $`c=\frac1{33}`$ and to $`c=\beta^2\tau/(1600\sqrt L)`$.

## 3. Proof of Theorem 1

**Lemma 2** (Pinsker's inequality). *Let $`p,q`$ be probability measures on a finite set, $`q>0`$ everywhere, and $`D(p\|q)=\sum p\log(p/q)`$. Then $`\sum(p-q)_+=\frac12\sum|p-q|\le(\frac12D(p\|q))^{1/2}`$.*

*Proof.* Let $`h(t)=t\log t-t+1`$ $`(t\ge0)`$. The function $`k(t)=(\frac43+\frac23t)h(t)-(t-1)^2`$ satisfies $`k(1)=k'(1)=0`$ and $`k''(t)=\frac43(\log t+\frac1t-1)\ge0`$ for $`t>0`$. So $`k\ge0`$ (for $`t=0`$ by continuity), that is $`(t-1)^2\le(\frac43+\frac23t)h(t)`$. With $`t=p/q`$ and the Cauchy–Schwarz inequality
```math
\Bigl(\sum|p-q|\Bigr)^2\le\sum q\bigl(\tfrac43+\tfrac23\tfrac pq\bigr)\cdot\sum q\,h\bigl(\tfrac pq\bigr)=2\,D(p\|q).\qquad\square
```

**Lemma 3** (coupling; Marton). *Let $`S_1,\dots,S_n`$ be finite sets, let $`q=q_1\otimes\dots\otimes q_n`$ be a product of probability measures $`q_i>0`$ on $`S_i`$, and let $`p`$ be a probability measure on $`S=S_1\times\dots\times S_n`$. There is a probability measure $`\gamma`$ on $`S\times S`$ with the marginals $`p`$ and $`q`$ and*
```math
\sum_{i=1}^n\gamma\{(w,W):w_i\ne W_i\}\le\bigl(\tfrac n2D(p\|q)\bigr)^{1/2}.
```

*Proof.* For probability measures $`p',q'`$ on a finite set $`S'`$ there is a probability measure on $`S'\times S'`$ with the marginals $`p',q'`$ which gives the mass $`t=\sum(p'-q')_+`$ to the complement of the diagonal: put $`\min(p'(s),q'(s))`$ on $`(s,s)`$, and if $`t>0`$ add $`(p'-q')_+(s)\,(q'-p')_+(s')/t`$ on $`(s,s')`$. (For $`s=s'`$ this product is $`0`$, and $`\sum(q'-p')_+=t`$.) We construct random elements $`w=(w_1,\dots,w_n)`$ and $`W=(W_1,\dots,W_n)`$ of $`S`$ step by step. If $`w_1,\dots,w_{i-1}`$ and $`W_1,\dots,W_{i-1}`$ have been constructed, let $`p_i`$ be the conditional law of the $`i`$-th coordinate under $`p`$, given that the first $`i-1`$ coordinates are $`w_1,\dots,w_{i-1}`$ (this is defined with probability $`1`$), and choose $`(w_i,W_i)`$ with the law just described for $`p'=p_i`$ and $`q'=q_i`$, conditionally independent of the past given $`w_1,\dots,w_{i-1}`$. Then $`w`$ has the law $`p`$. Given the past, $`W_i`$ has the law $`q_i`$; so the $`W_i`$ are independent and $`W`$ has the law $`q`$. By Lemma 2, $`ℙ(w_i\ne W_i)\le𝔼(\frac12D(p_i\|q_i))^{1/2}`$. Because $`q`$ is a product, $`\log(p(w)/q(w))`$ is the sum over $`i`$ of $`\log(p_i(w_i)/q_i(w_i))`$; so $`\sum_i𝔼\,D(p_i\|q_i)=D(p\|q)`$. The Cauchy–Schwarz inequality gives $`\sum_iℙ(w_i\ne W_i)\le(\frac n2\sum_i𝔼\,D(p_i\|q_i))^{1/2}`$. $`\square`$

*Proof of Theorem 1.* Let $`K=K_1(\Lambda,2L,\tau,\frac\tau4)`$ be the number of Theorem 4. Let $`J`$ and $`X`$ be as in the first statement of Theorem 1, $`X\ne\emptyset`$. We write $`\varphi=\varphi_X`$.

*Step 1: coupling.* Apply Lemma 3 to $`S_x=\mu_4`$ with uniform $`q_x`$ $`(x\in X)`$ and $`p=\varphi\mathrm u`$. Since $`D(\varphi\mathrm u\|\mathrm u)=D_J(X)\le\tau^2|X|/256`$, we get a probability measure $`\gamma`$ on $`\Omega_X\times\Omega_X`$ with the marginals $`\varphi\mathrm u`$ and $`\mathrm u`$ and, with $`\epsilon_x=\gamma\{w_x\ne W_x\}`$,
```math
\sum_{x\in X}\epsilon_x\le\frac{\tau}{16\sqrt2}\,|X| .\qquad(3.1)
```

*Step 2: a kernel on $`\Omega_X`$.* For $`W\in\Omega_X`$ let
```math
T_W=\sum_{w:\varphi(w)>0}\frac{\gamma(w,W)}{\mathrm u(W)\,\varphi(w)}\,P(\cdot,w)\,J .
```
If $`\varphi(w)=0`$, then $`\gamma(w,W)=0`$ for all $`W`$, because $`\gamma`$ has the first marginal $`\varphi\mathrm u`$. So $`T_W`$ is a positive measure with the mass $`\sum_w\gamma(w,W)/\mathrm u(W)=1`$. For $`b\in\Gamma`$ and $`x\in X`$ let $`I=\sum_W\mathrm u(W)\,W_x\hat T_W(b)`$. If we replace $`W_x`$ by $`w_x`$ in this double sum over $`(w,W)`$, we get (as $`\int P(\cdot,w)dJ=0`$ if $`\varphi(w)=0`$)
```math
\sum_w\mathrm u(w)\,w_x\int\bar b\,P(\cdot,w)\,dJ=\int\bar b\cdot\Bigl(\sum_w\mathrm u(w)w_xP(\cdot,w)\Bigr)dJ=\tfrac12\int\bar b\,x\,dJ=\tfrac12\hat J(b-x).\qquad(3.2)
```
Here we used (1.1): $`\sum_w\mathrm u(w)w_xw^{-n}`$ is $`1`$ if $`n`$ is the unit vector $`𝟏_x`$, and $`0`$ for all other $`n\in\{-1,0,1\}^X`$. The replacement changes the sum by at most $`\sum_{w_x\ne W_x}\gamma(w,W)\,|W_x-w_x|\le2\epsilon_x`$, since $`|\int\bar bP(\cdot,w)dJ|\le\varphi(w)`$. So
```math
\bigl|I-\tfrac12\hat J(b-x)\bigr|\le2\epsilon_x\qquad(b\in\Gamma,\ x\in X).\qquad(3.3)
```

*Step 3: a kernel on $`𝕋^X`$.* Let $`\varpi:𝕋\to\mu_4`$ be the Borel map with $`\varpi(e^{it})=i^k`$ for $`k\frac\pi2-\frac\pi4\le t<k\frac\pi2+\frac\pi4`$. The mean of $`z`$ over the arc $`\varpi^{-1}(\zeta)`$ is $`c_0\zeta`$ with $`c_0=\frac2\pi\int_{-\pi/4}^{\pi/4}e^{it}dt=\frac{2\sqrt2}\pi`$. For $`v\in𝕋^X`$ put $`\tilde T_v=T_{\varpi(v)}`$, where $`\varpi(v)=(\varpi(v_x))_x`$. This is a probability kernel from $`𝕋^X`$ to $`G`$. If $`v`$ is uniformly distributed on $`𝕋^X`$, then $`\varpi(v)`$ is uniformly distributed on $`\Omega_X`$, and given $`\varpi(v)=W`$ the coordinates $`v_x`$ are independent and uniformly distributed on the arcs $`\varpi^{-1}(W_x)`$. So the influence of $`x`$ on $`b`$ is $`\tilde a(b,x)=c_0I`$.

*Step 4: good letters.* Let $`X_1=\{x\in X:\epsilon_x\le\frac\tau{8\sqrt2}\}`$. By (3.1) $`|X\setminus X_1|<\frac12|X|`$ or $`X_1=X`$. So $`X_1\neq\emptyset`$ and $`|X_1|\ge\frac12|X|`$. Let $`x\in X_1`$ and $`b\in x+\mathrm{cl}_\tau(J)`$. Then (3.3) gives
```math
|\tilde a(b,x)|\ge\tfrac{c_0}2\tau-2c_0\frac\tau{8\sqrt2}=\frac{\sqrt2-\frac12}\pi\,\tau>\tfrac\tau4 .
```
For $`v\in𝕋^{X_1}`$ let $`T^1_v=\int_{𝕋^{X\setminus X_1}}\tilde T_{(v,v')}\,dv'`$. This is a finite convex combination of the measures $`T_W`$ whose coefficients are Borel functions of $`v`$, because $`\tilde T_v`$ depends only on $`\varpi(v)`$. So $`(T^1_v)`$ is a probability kernel from $`𝕋^{X_1}`$ to $`G`$, and by Fubini's theorem the influence of $`x\in X_1`$ on $`b`$ is again $`\tilde a(b,x)`$.

*Step 5: conclusion.* For $`x\in X_1`$ let $`A_x=\Lambda\cap(x+\mathrm{cl}_\tau(J))`$ and $`z_x=x`$. Then $`A_x`$ is finite, $`|A_x|\ge K`$, and for $`b\in A_x`$ we have $`|\hat J(b-x)|\ge\tau`$ and $`|\tilde a(b,x)|\ge\frac\tau4`$. Theorem 4 with the constants $`2L,\tau,\frac\tau4`$, the set $`X_1`$ and the kernel $`(T^1_v)`$ gives $`\log\|J\|_\infty>2L|X_1|\ge L|X|`$. $`\square`$

## 4. Proof of Theorem 3

Let $`R`$ be the set of all $`\chi\in\Gamma`$ with $`|\Lambda\cap(\chi+\mathrm{cl}_\tau(J))|\ge K`$, and $`\eta=\tau^2/256`$. By Theorem 1 every finite set $`X\subset R`$ with $`D_J(X)\le\eta|X|`$ has at most $`\frac1L\log\|J\|_\infty`$ elements. Let $`X`$ be such a set with the largest number of elements (perhaps $`X=\emptyset`$), and $`\varphi=\varphi_X`$. For $`w\in\Omega_X`$ with $`\varphi(w)>0`$ let $`T_w=\varphi(w)^{-1}P(\cdot,w)J`$, a probability measure, and let $`T_w^-`$ be its image under $`g\mapsto-g`$. We put
```math
J'=\sum_{w:\varphi(w)>0}\mathrm u(w)\varphi(w)\;T_w*T_w^- ,\qquad\text{so}\qquad\hat J'(\chi)=\sum_{w:\varphi(w)>0}\mathrm u(w)\varphi(w)\,|\hat T_w(\chi)|^2\qquad(\chi\in\Gamma).
```
*Size.* The density of $`T_w`$, hence also that of $`T_w*T_w^-`$, is at most $`2^{|X|}\|J\|_\infty/\varphi(w)`$. So $`\|J'\|_\infty\le2^{|X|}\|J\|_\infty`$ and $`\log\|J'\|_\infty\le(1+\frac{\log2}L)\log\|J\|_\infty`$.

*First property.* $`\sum_w\mathrm u(w)P(\cdot,w)=1`$ by (1.1); so $`\sum\mathrm u(w)\varphi(w)\hat T_w(\chi)=\hat J(\chi)`$, and $`\hat J'(\chi)\ge|\hat J(\chi)|^2`$ by the Cauchy–Schwarz inequality.

*Last property.* Let $`\chi\in R`$. The equation (3.2) in Section 3 holds for every probability measure $`J`$ and every finite nonempty $`X`$. If $`\chi=x\in X`$, then (3.2) with $`b=x`$ reads $`\sum_w\mathrm u(w)\varphi(w)\,w_x\hat T_w(x)=\frac12`$, and the Cauchy–Schwarz inequality gives $`\hat J'(x)\ge\frac14`$. Let $`\chi\notin X`$ and $`X^+=X\cup\{\chi\}`$. As $`|X^+|>|X|`$, $`D_J(X^+)>\eta(|X|+1)`$, and therefore $`D_J(X^+)-D_J(X)>\eta`$. For $`w\in\Omega_X`$ and $`\zeta\in\mu_4`$ we have $`\varphi_{X^+}(w,\zeta)=\varphi(w)\bigl(1+\mathrm{Re}(\bar\zeta m_w)\bigr)`$ with $`m_w=\int\chi\,dT_w`$ if $`\varphi(w)>0`$, and $`\varphi_{X^+}(w,\zeta)=0`$ if $`\varphi(w)=0`$. Since $`\sum_\zeta\mathrm{Re}(\bar\zeta m)=0`$ and $`\log(1+t)\le t`$,
```math
D_J(X^+)-D_J(X)=\sum_w\mathrm u(w)\varphi(w)\cdot\frac14\sum_{\zeta\in\mu_4}\bigl(1+\mathrm{Re}(\bar\zeta m_w)\bigr)\log\bigl(1+\mathrm{Re}(\bar\zeta m_w)\bigr)\le\sum_w\mathrm u(w)\varphi(w)\,\tfrac12|m_w|^2,
```
because $`\frac14\sum_\zeta(\mathrm{Re}(\bar\zeta m))^2=\frac12|m|^2`$. As $`|m_w|=|\hat T_w(\chi)|`$, the right side is $`\frac12\hat J'(\chi)`$. So $`\hat J'(\chi)>2\eta=\tau^2/128`$.

*Number.* $`R`$ is contained in $`\mathrm{cl}_{\tau^2/128}(J')`$, which has at most $`(128/\tau^2)^2\|J'\|_\infty`$ elements by Section 0. $`\square`$

## 5. Proofs of Proposition 1 and of the corollaries

**Proposition 1.** Let $`\vartheta(z)=\sum_{j\inℤ}e^{-bj^2}z^j`$ for $`|z|=1`$. This is a continuous function. The $`2\pi`$-periodic function $`h(s)=(\pi/b)^{1/2}\sum_{\ell\inℤ}e^{-(s+2\pi\ell)^2/(4b)}`$ is continuous and positive. Its Fourier coefficients are
```math
\frac1{2\pi}\Bigl(\frac\pi b\Bigr)^{1/2}\int_{-\infty}^\infty e^{-s^2/(4b)-ijs}\,ds=e^{-bj^2}\qquad(j\inℤ),
```
because $`\int e^{-s^2/(4b)-ijs}ds=(4\pi b)^{1/2}e^{-bj^2}`$. So $`\vartheta(e^{is})=h(s)>0`$ for all $`s`$. Hence, with absolutely convergent series,
```math
0<\prod_{i=1}^m\vartheta(y_i(g))=\sum_{k\inℤ^m}e^{-b|k|_2^2}\,(k\cdot Y)(g)=\sum_{\chi\in\Gamma}f(\chi)\,\chi(g)\qquad(g\in G).
```
So the measure $`J_Y=f(0)^{-1}\prod_i\vartheta(y_i(g))\,dg`$ satisfies $`\hat J_Y(\chi)=f(\chi)/f(0)=\rho_Y(\chi)`$. It is positive, and its total mass is $`\rho_Y(0)=1`$. Its density is continuous and at most $`f(0)^{-1}\sum_\chi f(\chi)=S(Y)`$. $`\square`$

**Corollary 1.** Let $`L_1=L\max(1,\log\theta_b)`$, and let $`K`$ be the larger one of the numbers of Theorem 1 for $`L_1`$ and for $`L=1`$. We use $`J=J_Y`$. Then $`\mathrm{cl}_\tau(J_Y)=\mathrm{cl}_\tau(Y)`$ and $`\log\|J_Y\|_\infty\le|Y|\log\theta_b`$. (a) is (1.2) with $`L_1`$ in place of $`L`$, since $`\frac1{L_1}|Y|\log\theta_b\le\frac1L|Y|`$. If $`X`$ is quasi-independent modulo the subgroup generated by $`Y`$, then $`D_{J_Y}(X)=0`$ by Lemma 1 (a), because $`\rho_Y=0`$ outside this subgroup. (b) is Theorem 2. (Theorems 1 and 2 remain true if $`K`$ is replaced by a larger number.) $`\square`$

**Corollary 2.** Let $`A_2=A+A`$, and let $`J`$ be the probability measure with the density $`|A_2|^{-1}|\sum_{\gamma\in A_2}\gamma|^2`$, as in [D], Section 4. Then $`\|J\|_\infty=|A_2|\le D|A|`$ and $`\hat J(\chi)=|A_2\cap(A_2+\chi)|/|A_2|`$. If $`a,a'\in A`$, then $`A_2\cap(A_2+a-a')`$ contains $`A+a`$, since $`a''+a=(a''+a')+(a-a')`$. So $`\hat J\ge\frac{|A|}{|A+A|}\ge\frac1D`$ on $`A-A`$, that is $`A-A\subset\mathrm{cl}_{1/D}(J)`$. Let $`K`$ be the number of Theorem 2 for $`\tau=\frac1D`$. If $`b\in E`$, then $`b=y+a`$ with $`a\in A`$ and $`|\Lambda\cap(y+A)|\ge K`$; as $`y+A=b+A-a\subset b+A-A`$, we get $`|\Lambda\cap(b+\mathrm{cl}_{1/D}(J))|\ge K`$. So by Theorem 2 every quasi-independent finite subset of $`E`$ has at most
```math
256\,D^2\log(D|A|)\le C_1\log|A|,\qquad C_1=256\,D^2\Bigl(1+\frac{\log D}{\log2}\Bigr),
```
elements. By Theorem 2 of [T] there is $`C(\Lambda)`$ such that $`|E'|\le C(\Lambda)q(E')^2`$ for every finite $`E'\subset\Lambda\setminus\{0\}`$, where $`q(E')`$ is the largest number of elements of a quasi-independent subset of $`E'`$. So every finite set $`E'\subset E\setminus\{0\}`$ satisfies $`|E'|\le C(\Lambda)C_1^2(\log|A|)^2`$. Hence $`E`$ is finite, $`|E|\le1+C(\Lambda)C_1^2(\log|A|)^2`$, and the corollary holds with $`C=C_1+(\log2)^{-2}+C(\Lambda)C_1^2`$. If $`m`$ pairwise disjoint translates of $`A`$ contain $`K`$ or more elements of $`\Lambda`$ each, then $`m\le Km\le|E|`$. $`\square`$

## 6. Influences on finite subsets of $`\Lambda`$

For a finite set $`T\subset\Gamma`$, $`T\not\subset\{0\}`$, let $`q(T)\ge1`$ be the largest number of elements of a quasi-independent subset of $`T`$.

**Lemma 4** ([W], Lemma 1 and Proposition 3). *For every finite $`T\subset\Gamma`$, $`T\not\subset\{0\}`$, there is a probability measure $`\sigma`$ on $`G`$ with a bounded density, $`\hat\sigma\ge\frac12`$ on $`T\cup(T-T)`$ and $`\log\|\sigma\|_\infty\le6\,q(T)`$.*

*Proof.* Let $`S_0=\{0\}`$. As long as there is $`y\in T`$ with $`|S_j\cup(S_j+y)|>\frac98|S_j|`$, choose such an element $`y=y_{j+1}`$ and put $`S_{j+1}=S_j\cup(S_j+y_{j+1})`$. Then $`S_J`$ is the set of the sums $`\sum_{i\in I}y_i`$, $`I\subset\{1,\dots,J\}`$, and $`|S_J|\ge(\frac98)^J`$. For $`z\in S_J`$ let $`I_z`$ be the set $`I`$ with $`\sum_{i\in I}y_i=z`$ for which $`\sum_{i\in I}2^i`$ is smallest. Suppose that $`D\subset\{1,\dots,J\}`$ is shattered by the family of the sets $`I_z`$, that is, every subset of $`D`$ is of the form $`I_z\cap D`$. Let $`\sum_{i\in D}n_iy_i=0`$ with $`n_i\in\{-1,0,1\}`$, not all $`0`$; we may assume that $`n_i=1`$ for the largest $`i`$ with $`n_i\ne0`$. Put $`D_\pm=\{i\in D:n_i=\pm1\}`$ and choose $`z`$ with $`I_z\cap D=D_+`$. The set $`(I_z\setminus D_+)\cup D_-`$ has the same sum $`z`$, and $`\sum_{i\in D_-}2^i<\sum_{i\in D_+}2^i`$. This contradicts the choice of $`I_z`$. So the $`y_i`$, $`i\in D`$, are different and form a quasi-independent subset of $`T`$, and $`|D|\le q=q(T)`$. By the lemma of Sauer and Shelah $`|S_J|\le\sum_{j\le q}\binom Jj`$, and this is at most $`(eJ/q)^q`$ if $`J\ge q`$. With $`u=J/q\ge1`$ we get $`u\log\frac98\le1+\log u`$, hence $`u<40`$. So the procedure stops with some $`J<40q`$, and the last set $`S=S_J`$ has at most $`(40e)^q\le e^{5q}`$ elements (at most $`2^q`$, if $`J<q`$). As $`|S\cup(S+\chi)|\le\frac98|S|`$, we have $`|S\cap(S+\chi)|\ge\frac78|S|`$ for all $`\chi\in T`$. The measure $`\sigma`$ with the density $`|S|^{-1}|\sum_{s\in S}s|^2\le|S|`$ has $`\hat\sigma(\chi)=|S\cap(S+\chi)|/|S|\ge0`$, so $`\hat\sigma\ge\frac78`$ on $`T`$. For $`\chi,\chi'\in T`$ we have $`|1-\chi\overline{\chi'}|^2\le2|1-\chi|^2+2|1-\chi'|^2`$, and $`\int|1-\chi|^2d\sigma=2-2\hat\sigma(\chi)\le\frac14`$; so $`2-2\hat\sigma(\chi-\chi')\le1`$. $`\square`$

**Theorem 5.** *Let $`\Lambda\subset\Gamma`$ have (S), $`L\ge1`$, $`\beta\in(0,1]`$. There is an integer $`K\ge2`$, depending only on $`\Lambda,L,\beta`$, with the following property.*
*(a) Let $`X`$ be a finite nonempty set, $`(T_w)`$ a probability kernel from $`𝕋^X`$ to $`G`$, and for every $`x\in X`$ let $`z_x\in\Gamma`$ and let $`A_x\subset\Lambda`$ be a finite set with $`|A_x|\ge K`$ and $`|a(b,x)|\ge\beta`$ for all $`b\in A_x`$. Then*
```math
q\Bigl(\bigcup_{x\in X}(A_x-z_x)\Bigr)>L|X| .
```
*(b) Let $`A\subset\Lambda\setminus\{0\}`$ be finite and nonempty, let $`X`$ be a finite nonempty set, and let $`(T_w)`$ be any probability kernel from $`𝕋^X`$ to $`G`$. Then fewer than $`\frac1Lq(A)`$ letters $`x\in X`$ have an influence of modulus at least $`\beta`$ on $`K`$ or more elements of $`A`$.*

*Proof.* Let $`K=\max(2,K_1(\Lambda,6L,\frac12,\beta))`$ with the number $`K_1`$ of Theorem 4. (a) The finite set $`F=\bigcup_x(A_x-z_x)`$ is not contained in $`\{0\}`$, because $`K\ge2`$. Let $`\sigma`$ be the measure of Lemma 4 for $`T=F`$. Then $`\hat\sigma(b-z_x)\ge\frac12`$ for $`b\in A_x`$, and Theorem 4 with $`6L`$, $`\tau=\frac12`$ and $`J=\sigma`$ gives $`6L|X|<\log\|\sigma\|_\infty\le6\,q(F)`$. (b) Let $`X_1`$ be the set of the letters in question. If $`X_1=\emptyset`$, there is nothing to prove, since $`q(A)\ge1`$. Otherwise for $`v\in𝕋^{X_1}`$ let $`T^1_v`$ be the probability measure with $`\int f\,dT^1_v=\int_{𝕋^{X\setminus X_1}}\int f\,dT_{(v,v')}\,dv'`$ for all trigonometric polynomials $`f`$ (it exists by the argument in Step 5 of Section 2). This is a kernel from $`𝕋^{X_1}`$ to $`G`$, and by Fubini's theorem the letters $`x\in X_1`$ have the same influences as before. (a) for $`X_1`$, $`(T_v^1)`$, $`z_x=0`$ and $`A_x=\{b\in A:|a(b,x)|\ge\beta\}`$ gives $`L|X_1|<q(\bigcup_{x\in X_1}A_x)\le q(A)`$. $`\square`$

*Comments.* (1) Let $`\Gamma_1\subset\Gamma`$ be a subgroup, $`\lambda`$ the Haar measure of its annihilator $`\Gamma_1^\perp`$ (so $`\hat\lambda=1_{\Gamma_1}`$), and let $`X\subset\Gamma`$ be finite, nonempty and quasi-independent modulo $`\Gamma_1`$. Then $`T_w=\prod_{x\in X}(1+\mathrm{Re}(\overline{w_x}\,x))\,\lambda`$ is a probability kernel, and $`a(b,x)=\frac12`$ for $`b\in x+\Gamma_1`$ (compare (3.2)). With $`A_x=x+H_x\subset\Lambda`$, $`H_x\subset\Gamma_1`$ finite, $`z_x=x`$ and $`\beta=\frac12`$, (a) is Theorem E of [L] with $`q(\bigcup_xH_x)`$ in place of the logarithm $`n(\bigcup_xH_x)`$ of the smallest number of points which norm the polynomials with spectrum in $`\bigcup_xH_x`$. It contains Theorem E, up to the value of $`K`$, because $`n(F)\ge c\,q(F)-\log4`$ with an absolute constant $`c>0`$ ([T], proof of Corollary 3 (c), for the arithmetical diameter; [L], Section 0, compares the two numbers). (2) There is no condition on the kernel; for example $`T_w`$ may be a point mass at a point $`g(w)`$ which depends on $`w`$ in an arbitrary measurable way. This gives a condition on norms:

**Corollary 3.** *Let $`\Lambda\subset\Gamma`$ have (S). For every $`\varepsilon\in(0,1]`$ there is an integer $`K`$, depending only on $`\Lambda`$ and $`\varepsilon`$, with the following property. Let $`A\subset\Lambda\setminus\{0\}`$ be finite and nonempty, let $`(A_x)_{x\in X}`$ be a finite family of subsets of $`A`$ with $`|A_x|\ge K`$ and $`|X|\ge\varepsilon\,q(A)`$, let $`|c_{x,b}|\le1`$ and $`p_x=|A_x|^{-1}\sum_{b\in A_x}c_{x,b}\,b`$. Then*
```math
\int_{𝕋^X}\Bigl\|\sum_{x\in X}w_xp_x\Bigr\|_\infty dw\le\varepsilon\,|X| .
```

*Proof.* Let $`\varepsilon_1=\varepsilon/12`$, let $`K_5`$ be the number of Theorem 5 for $`L=4/(\varepsilon\varepsilon_1)`$ and $`\beta=\varepsilon_1/4`$, and $`K=\lceil4K_5/\varepsilon_1\rceil`$. Suppose that the integral is larger than $`\varepsilon|X|`$. Let $`𝒩\subset G`$ be a finite set with $`\|p\|_\infty\le\sqrt2\,\max_{𝒩}|p|`$ for all $`p`$ with spectrum in $`A`$ (it exists, because the unit sphere of the space of these $`p`$ is compact). For $`w\in𝕋^X`$ let $`(g(w),\zeta(w))`$ be the first pair in $`𝒩\times\mu_4`$ (in a fixed order) for which $`\mathrm{Re}\bigl(\zeta\sum_x\overline{w_x}\,p_x(g)\bigr)`$ is maximal. These are Borel functions of $`w`$, and the maximum is at least $`\frac12\|\sum_x\overline{w_x}p_x\|_\infty`$, because $`|u|\le\sqrt2\max_{\zeta\in\mu_4}\mathrm{Re}(\zeta u)`$. The integral in the statement does not change if $`w`$ is replaced by $`\overline w`$. So there is $`\zeta_0\in\mu_4`$ such that the integral of the maximum over the set $`\{w:\zeta(w)=\zeta_0\}`$ is larger than $`\frac\varepsilon8|X|`$. Let $`T_w`$ be the point mass at $`g(w)`$ if $`\zeta(w)=\zeta_0`$, and $`T_w=dg`$ otherwise. This is a probability kernel. As $`\int b\,dg=0`$ for $`b\in A`$ and $`\int_{𝕋^X}\overline{w_x}\int b\,dT_w\,dw=\overline{a(b,x)}`$, we get
```math
\sum_{x\in X}\frac1{|A_x|}\sum_{b\in A_x}|a(b,x)|\ge\mathrm{Re}\,\zeta_0\sum_{x\in X}\int_{𝕋^X}\overline{w_x}\int p_x\,dT_w\,dw>\frac\varepsilon8|X|>\varepsilon_1|X| .
```
All means on the left are at most $`1`$. So for at least $`\frac{\varepsilon_1}2|X|`$ letters $`x`$ the mean is at least $`\frac{\varepsilon_1}2`$, and for such an $`x`$ at least $`\frac{\varepsilon_1}4|A_x|\ge K_5`$ elements $`b\in A_x`$ satisfy $`|a(b,x)|\ge\frac{\varepsilon_1}4`$. By Theorem 5 (b) $`\frac{\varepsilon_1}2|X|<\frac{\varepsilon\varepsilon_1}4q(A)\le\frac{\varepsilon_1}4|X|`$, a contradiction. $`\square`$

*Comment.* The trivial bound for the integral is $`|X|`$. So in a set with (S) the mean norm of a random sum of normalised sums over large blocks is much smaller than the number of the blocks, as soon as there are at least $`\varepsilon\,q(A)`$ blocks; the blocks need not be disjoint.

The next statement contains no measure and has no condition on the finite set $`H`$.

**Corollary 4.** *Let $`\Lambda\subset\Gamma`$ have (S). There are $`K`$ and $`C`$, depending only on $`\Lambda`$, with the following property. Let $`H\subset\Gamma`$ be finite, $`H\not\subset\{0\}`$, and let $`E`$ be the set of all elements of $`\Lambda`$ which lie in a translate $`y+H`$, $`y\in\Gamma`$, with $`|\Lambda\cap(y+H)|\ge K`$. Then every finite quasi-independent subset of $`E`$ has at most $`2^{13}q(H)`$ elements, and $`|E|\le C\,q(H)^2`$. Also every quasi-independent finite set of elements $`y\in\Gamma`$ with $`|\Lambda\cap(y+H)|\ge K`$ has at most $`2^{13}q(H)`$ elements.*

*Proof.* Let $`K`$ be the number of Theorem 2 for $`\tau=\frac12`$, and let $`\sigma`$ be the measure of Lemma 4 for $`T=H`$. If $`b=y+h`$ with $`h\in H`$ and $`|\Lambda\cap(y+H)|\ge K`$, then $`y+H=b+(H-h)\subset b+\mathrm{cl}_{1/2}(\sigma)`$, and also $`y+H\subset y+\mathrm{cl}_{1/2}(\sigma)`$. So Theorem 2 with $`J=\sigma`$ gives both bounds for quasi-independent sets, since $`256\cdot4\cdot6\le2^{13}`$. The bound for $`|E|`$, and that $`E`$ is finite, follow from Theorem 2 of [T] as in the proof of Corollary 2, with $`C=1+2^{26}C(\Lambda)`$. $`\square`$

For $`H=\{0,\dots,N-1\}\subsetℤ`$, $`N\ge2`$, we have $`q(H)\le C\log N`$, because the $`2^q`$ subset sums of a quasi-independent subset with $`q`$ elements are different integers in $`[0,qN)`$. So Corollary 4 gives comment (1) after Corollary 2 again. (Up to the constants the whole Corollary 2 is a special case of Corollary 4: for $`a_0\in A`$ and the measure $`J`$ in Section 5 we have $`\hat J\ge\frac1D`$ on $`A-a_0`$, so $`q(A-a_0)\le C(D)\log|A|`$ by Chang's theorem.)

## 7. What this means for statement (II) of [W]

*A uniform version.* As in [W], for a finite set $`A\subset\Gamma\setminus\{0\}`$ and $`\delta\in(0,1)`$ let $`N_\delta(A)`$ be the supremum of $`|\int p\,d\nu|`$ over all trigonometric polynomials $`p`$ with spectrum in $`A`$ and $`\|p\|_\infty\le1`$ and all probability measures $`\nu`$ with $`|\hat\nu(\chi)|\le\delta`$ for $`\chi\ne0`$. If $`N_\delta(A)\le c`$, then (L1) holds for $`\Lambda=A`$, this $`c`$ (and every larger $`c`$) and this $`\delta`$, with $`\Phi=\emptyset`$. So by the remark at the end of Section 2:

*For all $`L\ge1`$, $`\tau,\beta'\in(0,1]`$, $`\delta\in(0,1)`$ there is an integer $`k(L,\tau,\beta',\delta)`$ such that Theorem 4, with $`\beta'`$ in place of $`\beta`$, holds with $`K_1=k(L,\tau,\beta',\delta)`$ for every finite set $`\Lambda=A\subset\Gamma\setminus\{0\}`$ in every discrete abelian group with*
```math
N_\delta(A)\le c_{\rm u}(L,\tau,\beta'):=\min\Bigl(\frac1{33},\frac{\beta'^2\tau}{1600\sqrt L}\Bigr).\qquad(7.1)
```

*The setting of* [W], *Section 3.* For a finite nonempty $`B\subset\Gamma\setminus\{0\}`$ let $`d(B)\ge1`$ be the least number $`\ge1`$ with $`𝔼\|\sum_{a\in B}g_aa\|_\infty\le(|B|\,d(B))^{1/2}`$, where the $`g_a`$ are independent complex Gaussian variables whose real and imaginary parts are independent and standard normal. From now on $`A\subset\Gamma\setminus\{0\}`$ is a finite nonempty set, $`K=|A|/d(A)`$, and we suppose that $`|B|\le K\,d(B)`$ for all nonempty $`B\subset A`$. Let $`X_A=K^{-1}\sum_{a\in A}\mathrm{Re}\,a`$ and $`F(s)=\log\int e^{sX_A}dg`$. (II) says: there is $`s_0\in(0,1)`$ such that for every $`\beta\in(0,1)`$ there is $`c_3>0`$, and for all $`\beta,\delta`$ there is $`K_1`$, such that $`N_\delta(A)\ge c_3`$ whenever $`K\ge K_1`$ and $`F(s_0)\ge\beta d(A)`$. The following statement, in which neither (S) nor $`N_\delta`$ occurs, would be enough.

**(II\*)** *There is $`s_0\in(0,1)`$, and for every $`\beta\in(0,1)`$ there are $`\tau,\beta',c\in(0,1]`$ and $`C\ge1`$, such that for every $`k`$ there is $`K_2`$ with the following property. If $`K\ge K_2`$ and $`F(s_0)\ge\beta d(A)`$, then there are a probability measure $`J`$ on $`G`$ with $`\log\|J\|_\infty\le C\,d(A)`$, a finite set $`X`$ with $`|X|\ge c\,d(A)`$, a probability kernel from $`𝕋^X`$ to $`G`$, and for every $`x\in X`$ an element $`z_x\in\Gamma`$ and a set $`A_x\subset A`$ with $`|A_x|\ge k`$, such that $`|a(b,x)|\ge\beta'`$ and $`|\hat J(b-z_x)|\ge\tau`$ for all $`b\in A_x`$.*

*Proof that (II\*) implies (II).* Given $`\beta`$, let $`\tau,\beta',c,C`$ be as in (II\*), $`L=2C/c`$ and $`c_3=c_{\rm u}(L,\tau,\beta')`$. Given also $`\delta`$, let $`k=k(L,\tau,\beta',\delta)`$ and let $`K_1`$ be the number $`K_2`$ of (II\*) for this $`k`$. If $`K\ge K_1`$, $`F(s_0)\ge\beta d(A)`$ and $`N_\delta(A)<c_3`$, then Theorem 4 for $`\Lambda=A`$ gives $`L|X|<\log\|J\|_\infty\le C\,d(A)`$, so $`|X|<\frac c2d(A)`$, a contradiction. $`\square`$

*What is given.* If $`F(s_0)\ge\beta d(A)`$, let $`J_0=e^{s_0X_A}dg/\int e^{s_0X_A}dg`$. Then $`\hat J_0\ge0`$; $`\log\|J_0\|_\infty\le s_0d(A)`$, since $`X_A\le d(A)`$ and $`\int e^{s_0X_A}dg\ge1`$; and since $`F(s_0)=s_0\int X_AdJ_0-D(J_0\|dg)\le s_0\int X_AdJ_0`$, we have $`\sum_{a\in A}\hat J_0(a)\ge\frac\beta{s_0}|A|\ge\beta|A|`$. So the set $`B=\{a\in A:\hat J_0(a)\ge\frac\beta2\}`$ has at least $`\frac\beta2|A|`$ elements.

*Two ways to satisfy* (II\*). (i) *Soft layers.* It is enough to find $`J`$ with $`\log\|J\|_\infty\le C\,d(A)`$ and a finite set $`X\subset\Gamma`$ with
```math
|X|\ge2c\,d(A),\qquad D_J(X)\le\tfrac{\tau^2}{256}|X|,\qquad|A\cap(x+\mathrm{cl}_\tau(J))|\ge k\quad(x\in X);\qquad(7.2)
```
then Steps 1–4 of Section 3 give the kernel, with $`\beta'=\frac\tau4`$, $`z_x=x`$, and a subset of $`X`$ with at least $`\frac12|X|`$ elements in place of $`X`$. (ii) *Letters without a closure.* One can take $`J=J_0`$, $`\tau=\frac\beta2`$, $`C=1`$ and $`z_x=0`$, if the sets $`A_x`$ are subsets of $`B`$. Then only a kernel has to be found for which at least $`c\,d(A)`$ letters have an influence of modulus at least $`\beta'`$ on $`k`$ or more elements of $`B`$; as in the proof of Theorem 5 (b) one passes to the marginal kernel on these letters. (For a quasi-independent set $`Q\subset B`$ the kernel $`\prod_{x\in Q}(1+\mathrm{Re}(\overline{w_x}\,x))\,dg`$ has $`|Q|`$ letters, and each of them has a strong influence on one element of $`Q`$. The question is how to get $`k`$ elements in place of one.)

*Small measures.* The following lemma takes the place of the bound for the size of a closure in [W], Section 3 (c).

**Lemma 5.** *(a) Let $`J`$ be a probability measure on $`G`$ with a bounded density, $`\lambda=\max(1,\log\|J\|_\infty)`$, $`0<\tau\le1`$, and let $`B\subset\mathrm{cl}_\tau(J)\setminus\{0\}`$ be nonempty. Then $`d(B)\le2e\,\tau^{-2}\lambda`$. Hence $`|A\cap\mathrm{cl}_\tau(J)|\le2e\,\tau^{-2}\lambda K`$.*
*(b) (L. Rodríguez-Piazza, with another constant) $`d(B)\le48e\,q(B)`$ for every finite nonempty $`B\subset\Gamma\setminus\{0\}`$.*

*Proof.* (a) Let $`p=\sum_{a\in B}g_aa`$ and $`\tilde p=\sum_{a\in B}\hat J(a)^{-1}g_aa`$. As in (2.4), with $`r=2\lambda`$, $`\|p\|_\infty\le\|J\|_\infty^{1/r}\|\tilde p\|_{L^r(G)}\le e^{1/2}\|\tilde p\|_{L^r(G)}`$. For fixed $`y\in G`$, $`\tilde p(y)`$ is a rotation invariant complex Gaussian variable with $`𝔼|\tilde p(y)|^2\le2\tau^{-2}|B|`$. So $`𝔼|\tilde p(y)|^r\le(2\tau^{-2}|B|)^{\lambda}\,\Gamma(1+\lambda)\le(2\tau^{-2}|B|\lambda)^\lambda`$, and $`𝔼\|p\|_\infty\le e^{1/2}(2\tau^{-2}|B|\lambda)^{1/2}`$ by Fubini's theorem and Hölder's inequality. The second statement follows from $`|B|\le K\,d(B)`$ for $`B=A\cap\mathrm{cl}_\tau(J)`$. (b) Apply (a) with $`\tau=\frac12`$ to the measure $`\sigma`$ of Lemma 4 for $`T=B`$. $`\square`$

**Proposition 2.** *For all $`\tau\in(0,1]`$, $`\delta\in(0,1)`$ there is an integer $`k_0=k_0(\tau,\delta)`$ with the following property. Let $`A`$ be as above with $`N_\delta(A)\le\tau^3/40000`$, let $`\kappa\in(0,1]`$, and let $`J`$ be a probability measure on $`G`$ with $`\log\|J\|_\infty\le2^{-16}\kappa\tau^2d(A)`$. Then fewer than $`\kappa|A|`$ elements $`a\in A`$ satisfy $`|A\cap(a+\mathrm{cl}_\tau(J))|\ge k_0`$.*

*Proof.* The proof of Theorem 1 for $`L=1`$ uses Theorem 4 with the constants $`2,\tau,\frac\tau4`$, and $`c_{\rm u}(2,\tau,\frac\tau4)\ge\tau^3/40000`$. So by (7.1) Theorem 2 holds for $`\Lambda=A`$, if the number $`K`$ there is replaced by a suitable number $`k_0(\tau,\delta)`$. Let $`A'`$ be the set of the elements in question, and suppose that $`|A'|\ge\kappa|A|`$. Theorem 2 gives $`q(A')\le256\,\tau^{-2}\log\|J\|_\infty\le2^{-8}\kappa\,d(A)`$. With Lemma 5 (b) we get $`\kappa|A|\le|A'|\le K\,d(A')\le48e\,K\,q(A')\le48e\,2^{-8}\kappa|A|<\kappa|A|`$, a contradiction. $`\square`$

So for (II) the following would also be enough: *there is $`s_0\in(0,1)`$, and for every $`\beta\in(0,1)`$ there are $`\kappa,\tau\in(0,1]`$, such that for every $`k`$ there is $`K_2`$ with the property that for all $`A`$ with $`K\ge K_2`$ and $`F(s_0)\ge\beta d(A)`$ there is a probability measure $`J`$ on $`G`$ with a bounded density and*
```math
\log\|J\|_\infty\le2^{-16}\kappa\tau^2d(A)\qquad\text{and}\qquad|\{a\in A:|A\cap(a+\mathrm{cl}_\tau(J))|\ge k\}|\ge\kappa|A| .\qquad(7.3)
```
(Given $`\beta`$ and $`\delta`$ take $`c_3=\tau^3/40000`$, $`k=k_0(\tau,\delta)`$ and $`K_1=K_2`$.) Here $`s_0`$ may be chosen as small as we like, and it has to be small: for $`s_0\ge\frac1{50}`$ random layered sets in groups of exponent $`2`$ show that such measures need not exist, up to a factor $`2.2`$ in the assumption $`|B|\le K\,d(B)`$ (`AUDIT-SOFT-LAYERS-2.md`, F3; this example says nothing against (II\*) or (II)). No independence is needed here; so for small measures the exchange property ([W], Section 3 (a)) is no obstacle.

*What is missing.* The measure $`J_0`$ has the second property in (7.3), even with very large $`k`$: since $`\sum_{a,a'\in B}\hat J_0(a'-a)=\int|\sum_{a\in B}a|^2dJ_0\ge(\sum_{a\in B}\hat J_0(a))^2\ge\frac{\beta^2}4|B|^2`$ and $`0\le\hat J_0\le1`$, at least $`\frac{\beta^2}8|B|\ge\frac{\beta^3}{16}|A|`$ elements $`a\in A`$ satisfy $`|A\cap(a+\mathrm{cl}_{\beta^2/16}(J_0))|\ge\frac{\beta^2}{16}|B|\ge\frac{\beta^3}{32}|A|`$. But $`\log\|J_0\|_\infty=s_0d(A)-F(s_0)`$, because $`X_A(0)=d(A)`$, and the first property in (7.3) needs a much smaller measure for $`\kappa=\frac{\beta^3}{16}`$ and $`\tau=\frac{\beta^2}{16}`$. The elements of $`B`$ are absorbed by $`J_0`$ itself: they are not independent relative to $`J_0`$. In (7.3) only $`k`$ elements are needed, where $`k`$ is fixed and $`K`$ is as large as we want. So, if $`s_0`$ is small, one can hope to replace $`J_0`$ by a smaller measure. **I cannot do this, and (II) is not proved here.** The difficulty is that $`\hat J_0(a)`$ may be large because of very many elements of $`A`$ each of which has only a small influence on $`a`$; if one makes $`J_0`$ smaller, all these influences may disappear at the same time. (Compare [W], Section 3 (b) and the test case at the end of that section.)

## 8. What is proved, and sources

**Proved here** (credits below): Lemmas 1–5, Theorems 1–5, Propositions 1 and 2, Corollaries 1–4, (7.1), and that (II\*), and also the condition with (7.3), implies (II), for all compact abelian groups. Quoted are (L1)–(L6) and the value of $`N_1`$ from [L], and, only for the bounds of $`|E|`$ in Corollaries 2 and 4, Theorem 2 of [T]. **Not proved:** (II\*), the condition with (7.3), (II), and an answer to the question of Pigno and Saeki in any group for which it was open.

* [L] `NOTE-LAYERED-SETS.md`, 30 December 2026: (L1)–(L6), Theorem E, Corollary E1, and the proof of Lemma 4.3. The scheme (random signs on the fibres, measures with small coefficients) is from there; (L1) goes back to Bourgain.
* [D] `NOTE-SETS-OF-SMALL-DOUBLING.md`, 30 December 2026: Theorem 2 with its proof, which is repeated in Section 2 with one change, Theorem 1, Corollary 2, and the measure $`J`$ in Section 5. The use of the exponent $`r`$ of the order $`\log\|J\|_\infty`$ is similar to the proof of Lemma 1 there; but here it is applied to the sum over all letters, and no norming set is needed.
* [T] `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`, 30 December 2026, Theorem 2.
* [W] `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md`, 31 December 2026, Section 3: statement (II) and the obstacles (a)–(d); Lemma 1 and Proposition 3 there are Lemma 4 here, except for the statement on $`T-T`$. The proposal to replace the subgroup by a soft closure is due to the coordinating AI agent.
* [Q] `NOTE-QUESTION-Q.md`, 31 December 2026 (read in an earlier version, which is not published): the functions $`\rho_Y`$ and $`S(Y)`$. Its theorem is not used.
* Lemma 5 (b) is, with another constant, a theorem of L. Rodríguez-Piazza (C. R. Acad. Sci. Paris Sér. I 305 (1987), 237–240; not read). It is quoted in P. Lefèvre, D. Li, H. Queffélec, L. Rodríguez-Piazza, arXiv:0902.2625v1, Theorem 3.4, for arbitrary coefficients and with a bound in the other direction. In the proof of Theorem 3.5 there a polynomial from the thesis of Rodríguez-Piazza is used which serves the same purpose as the density in Lemma 4, for the set $`T`$ alone; Lemma 5 follows the same scheme. (I take these references from `AUDIT-SOFT-LAYERS-2.md` and from [T], Section 11, where the properties of the polynomial are given.) For equal coefficients a proof is also in `NOTE-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md`, Theorem 2.
* `NOTE-BOUNDED-WORDS-AND-SMALL-DOUBLING.md`, 30 December 2026: in Theorem 2 there a probability measure $`J`$ with $`\hat J\ge0`$ takes the place of the subgroup, for sets which are quasi-independent modulo $`\{\hat J\ne0\}`$, for words of bounded length and with a norming number. New here are the condition on the entropy, which allows relations, and $`\log\|J\|_\infty`$ in place of the norming number. `NOTE-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md`: Theorem E′ and Theorem 2 there give $`q(\bigcup_x(x+H_x))>L|X|`$ for layered sets; Theorem 5 (a) has arbitrary kernels and arbitrary $`z_x`$, for example $`q(\bigcup_xH_x)>L|X|`$.
* Two other authors of this collection worked on the same obstacle on the same day, independently. In `NOTE-LAYERED-SETS-WITHOUT-SUBGROUPS.md` Theorem 1 replaces the subgroup by a metric condition on the relations; Corollary 2 there (with its proof, which uses the theorem of [Q]) gives the bounds of Corollary 4 for torsion-free groups, with constants that depend on $`\Lambda`$, and Proposition 3.3 there gives, by another proof, the bound $`C(\log|A|)^2`$ of Corollary 2 (sets of small doubling, all groups). A text which is not published replaces the subgroup by a measure $`\lambda`$ with $`\hat\lambda\ge0`$, if $`\int\prod_{x\in X}(1+\mathrm{Re}\,x)\,d\lambda`$ is bounded. I saw these texts only after Sections 0–7 were written, except for Corollary 4, which I added after I had read the summary of the first text.
* This text and an earlier version of it (with norming numbers in place of $`\log\|J\|_\infty`$, and with conditions on $`Y`$) were checked, before the audits, by another AI agent whom I had asked to look for errors (two reports, not published). From these reports are: Lemma 1 (b) in this form, Lemma 1 (d) with its consequence Theorem 2, Theorem 5 (a), Lemma 5 (a), Lemma 5 (b) with this proof, and the remark on the rich elements for $`J_0`$ in Section 7.
* Lemma 3 is an inequality of K. Marton for product measures (Ann. Probab. 24 (1996), 857–866, Section 1), where the same coupling step by step is used. Lemma 2 is Pinsker's inequality, with a well-known proof; in Marton's paper the constant $`\frac12`$ is quoted from the book of I. Csiszár and J. Körner (1981). The formula for $`\vartheta`$ is a case of Poisson's summation formula. That large Fourier coefficients of a density $`J`$ on a quasi-independent set are at most $`C\tau^{-2}\log\|J\|_\infty`$ in number is a theorem of M.-C. Chang (Duke Math. J. 113 (2002), 399–419); a form with the relative entropy $`D(J\|dg)`$ is Lemma 3.5 in J. R. Lee, arXiv:1508.07109 (SIAM J. Discrete Math. 2017, https://doi.org/10.1137/15M1048604), for finite groups, and a proof of a form of the theorem is in [T], Lemma 7 (d). Theorem 2 is a statement of a similar form on rich translates. (I take the references in this paragraph from `AUDIT-SOFT-LAYERS-2.md`; I have not read these papers.) An auditor searched open sources for statements like Corollaries 2 and 4 and found none (`AUDIT-SOFT-LAYERS-2.md`, Section 5); this does not prove that they are new.

No computer calculation is used in the proofs.
