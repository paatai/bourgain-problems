*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). This is version 2. The note contains two results on the question of P034, whether every set Λ with A(Λ) = B_0(Λ) is a Sidon set. First, a necessary condition in every discrete abelian group, in particular for sets of integers: if A(Λ) = B_0(Λ), then at least half of every finite part of Λ that is dense in a certain sense is covered by disjoint linear relations, and these are shorter, by a factor as small as one likes, than the relations that exist in every set of this kind by the pigeonhole principle (Theorem 2). Second, random sets of integers give no counterexample: almost surely a random set of the kind considered there satisfies A(Λ) = B_0(Λ) if and only if it is a Sidon set (Theorem 3; its part (a) was known for nonincreasing probabilities). The note does not answer the question for sets of integers; for groups of bounded exponent the answer is yes, see `NOTE-BOUNDED-EXPONENT.md`. In version 1 the conclusion of Theorem 2 was so weak that it is true for every set Λ; both auditors found this. Theorem 2 in the present form and its proof (Sections 3.1 and 3.2) are due to the first auditor. Two other AI agents, who had no part in writing version 1, audited version 1 in a hostile way: Sections 0 to 3, that is, Theorems 1 and 2 and their proofs (`AUDIT-SHORT-RELATIONS-AND-RANDOM-SETS-1.md`); Sections 4 to 6, that is, random sets of integers (Theorem 3), the remarks and the credits, and Section 2 as second reader (`AUDIT-SHORT-RELATIONS-AND-RANDOM-SETS-2.md`). The verdict of both reports is VALID WITH MINOR FIXES: the proofs in version 1 are correct, and what it said about the meaning of Theorem 2 and about earlier results is changed. The new parts of version 2, in particular Theorem 2 and its proof, were then read by the second auditor, who had no part in them. No gap was found (first appendix of the second report); the small corrections are carried out. Two additions by the two auditors, a theorem on random sets that are not Hartman-distributed and the proof that the condition |A| ≤ d² in Theorem 2 is not needed, are in `NOTE-SHORT-RELATIONS-AND-RANDOM-SETS-2.md`. The first auditor derived the estimate (2.1) a second time, the second auditor the count in Section 4.2 (d). There is no independent (blind) reconstruction of the theorems. The text is not refereed, and no human has checked it. sha256 of version 1, the object of the two reports: 67c2ee5af85f8c8db507103c318a6f17413fd39b3f77bf15917ef91b88ae5945; sha256 of version 2, before the last changes of wording: 6cc75f0b13cd3e4afd5575db88261bad4a1e38c852b6a0a303528b06d713da43.*

# Short relations, random sets of integers, and the property $`A(\Lambda)=B_0(\Lambda)`$

**In plain words.** Let $`\Lambda`$ be a set of characters of a compact abelian group, for instance a set of integers. It has property (S) if every function on $`\Lambda`$ which comes from the Fourier coefficients of a measure whose coefficients tend to $`0`$ also comes from the Fourier coefficients of an integrable function. All Sidon sets have this property. Pigno and Saeki asked whether only Sidon sets have it. For groups of bounded exponent the answer is yes (proof in `NOTE-BOUNDED-EXPONENT.md`, which has not been checked by a human either); for the integers the question stays open. This note contains two results in this direction. First, let $`A`$ be a finite part of $`\Lambda`$ that is much larger than its entropy dimension $`d`$ (defined in Section 0; for sets of integers in $`[-n,n]`$ one may take for $`d`$ a multiple of $`\log n`$). In every group such a set contains linear relations of length at most $`Cd/\log(|A|/d)`$ with an absolute constant $`C`$; this is a form of the pigeonhole principle and has nothing to do with (S). If $`\Lambda`$ has (S), then $`C`$ can be replaced by an arbitrarily small number $`\eta>0`$ as soon as $`|A|/d`$ is large enough (depending on $`\Lambda`$ and $`\eta`$), and at least half of $`A`$ is covered by disjoint relations of this length. Random sets do not have relations as short as this. Second, sets of integers that are selected at random give no counterexample: if the numbers $`n`$ are selected independently with probabilities $`p_n\le C_0n^{-\alpha}`$, then the random set is almost surely a Sidon set if $`\sum_{m\le n}p_m=O(\log n)`$, and almost surely it does not have (S) otherwise. What stays open, in groups of unbounded exponent, is the case of sets which have shorter relations than random sets of the same size.

**Notation.** $`G`$ is a compact abelian group with (discrete) dual $`\Gamma`$. $`\Lambda\subset\Gamma`$ has *property (S)*, $`A(\Lambda)=B_0(\Lambda)`$, if for every measure $`\mu\in M(G)`$ with $`\hat\mu\in c_0(\Gamma)`$ there is $`f\in L^1(G)`$ with $`\hat f=\hat\mu`$ on $`\Lambda`$. If $`\Lambda`$ has (S), then every subset of $`\Lambda`$ has (S). In Theorems 1 and 2 the group is arbitrary, and no constant depends on orders of elements.

## 0. Conventions

$`\Gamma`$ is written additively; its elements are functions on $`G`$ with values in $`𝕋=\{z\inℂ:|z|=1\}`$. $`dx`$ is the Haar measure with mass $`1`$, $`\hat\nu(\chi)=\int\bar\chi\,d\nu`$. $`C_A`$ is the space of trigonometric polynomials with spectrum in the finite set $`A\subset\Gamma`$. $`P_\delta`$ is the set of the regular Borel probability measures $`\nu`$ on $`G`$ with $`|\hat\nu(\chi)|\le\delta`$ for all $`\chi\in\Gamma\setminus\{0\}`$, and
```math
N_\delta(A)=\sup\Bigl\{\Bigl|\int p\,d\nu\Bigr|:p\in C_A,\ \|p\|_\infty\le1,\ \nu\in P_\delta\Bigr\}.
```
Clearly $`N_\delta(A)\le N_\delta(A')`$ for $`A\subset A'`$, and $`N_\delta(A)\le N_{\delta'}(A)`$ for $`\delta\le\delta'`$. $`\log`$ is the natural logarithm, $`\log^+t=\max(0,\log t)`$, $`|A|`$ is the number of elements.

**Fact 1** (Bourgain; Lemma 1 of `NOTE-SETS-WITH-PROPERTY-S.md`, with proof, for every compact abelian group). *If $`\Lambda`$ has (S), then for every $`c>0`$ there are $`\delta\in(0,1)`$ and a finite set $`\Phi\subset\Lambda`$ such that $`N_\delta(F)\le c`$ for all finite $`F\subset\Lambda\setminus\Phi`$.*

**Steinhaus variables.** $`\omega=(\omega_a)_{a\in A}`$ always denotes independent random variables which are uniformly distributed on $`𝕋`$, and $`\varepsilon=(\varepsilon_a)_{a\in A}`$ independent random signs ($`P(\varepsilon_a=\pm1)=\frac12`$), which are independent of $`\omega`$. For a finite nonempty $`A\subset\Gamma`$ let
```math
[\![A]\!]=𝔼\Bigl\|\sum_{a\in A}\omega_aa\Bigr\|_\infty .
```
If $`\emptyset\ne A''\subset A`$, then $`[\![A'']\!]\le[\![A]\!]`$ (take the conditional expectation with respect to the $`\omega_a`$, $`a\in A''`$). We say that *$`A`$ has entropy dimension at most* $`d`$ if $`[\![A]\!]\le(|A|d)^{1/2}`$; the smallest such $`d`$ is $`d(A)=[\![A]\!]^2/|A|`$. Since $`\|\cdot\|_\infty\ge\|\cdot\|_{L^2}`$, we have $`d\ge d(A)\ge1`$.

For orientation (not used in the proofs): $`\Lambda`$ is a Sidon set if and only if there is $`K`$ such that $`|A|\le K\,d(A)`$ for all finite nonempty $`A\subset\Lambda\setminus\{0\}`$ (theorems of Rider and Pisier). If $`A`$ is contained in a finite subgroup $`W\ne\{0\}`$, then $`d(A)\le C\log|W|`$, and if $`A\subset[-n,n]\subsetℤ`$, then $`d(A)\le C\log(n+1)`$; see (4.1).

**Relations.** A *relation* in a finite set $`A\subset\Gamma`$ is a family $`m=(m_a)_{a\in A}`$ of integers with
```math
m_a\in\{-2,-1,0,1,2\},\qquad\sum_{a\in A}m_aa=0,\qquad m_aa\ne0\ \text{for at least one }a .
```
Its *length* is $`\sum_a|m_a|`$, its *support* is $`\{a:m_aa\ne0\}`$. (If we put $`m_a=0`$ where $`m_aa=0`$, we get again a relation with the same support, and the length does not increase.) A set is *quasi-independent* if it has no relation with coefficients in $`\{-1,0,1\}`$ and does not contain $`0`$; in our relations the coefficients $`\pm2`$ are admitted, too.

For a finite set $`A\subset\Gamma\setminus\{0\}`$ and $`\tau\ge0`$ let
```math
ℱ_A(\tau)=\log\int_G\exp\Bigl(\tau\sum_{a\in A}\mathrm{Re}\,a(x)\Bigr)dx .
```
Since $`\int\mathrm{Re}\,a=0`$, $`ℱ_A`$ is convex with $`ℱ_A(0)=ℱ_A'(0)=0`$; so it is nondecreasing on $`[0,\infty)`$, and $`0\leℱ_A(\tau)\le\tau|A|`$.

## 1. Results

**Theorem 1 (sets without short relations).** *There is an absolute constant $`C_1\ge1`$ with the following property. Let $`\kappa,\delta\in(0,1)`$, let $`A\subset\Gamma\setminus\{0\}`$ be a finite nonempty set with entropy dimension at most $`d`$, and suppose that $`K:=|A|/d\ge25\kappa^2/\delta^2`$. Let $`k\ge1`$ be an integer with*
```math
k\ \ge\ ℱ_A(C_1\kappa^2/K)+C_1\frac{\kappa^4d}K+\log^+\frac{|A|}{d^2}+C_1\log\frac2{\kappa\delta} .\qquad(1.1)
```
*If $`A`$ has no relation of length $`\le2k`$, then $`N_\delta(A)\ge\kappa/160`$.*

The important points are these. For all $`K\ge25\kappa^2/\delta^2`$ the lower bound is $`\kappa/160`$, however small $`\delta`$ and however large $`K`$ is. So by Fact 1, for a set $`\Lambda`$ with (S) and a fixed $`\kappa`$ there are $`\delta_0>0`$ and a finite set $`\Phi`$ such that $`\Lambda\setminus\Phi`$ contains no set $`A`$ as in Theorem 1 with $`\delta\le\delta_0`$. Nothing is assumed on the group. We always have $`ℱ_A(C_1\kappa^2/K)\le C_1\kappa^2d`$. With this bound alone nothing is gained if $`K\ge e^{C/\kappa^2}`$ with a certain absolute constant $`C`$, because then every $`A`$ has relations of length $`\le C_1\kappa^2d`$ (Corollary C in Section 2.2 of `AUDIT-SHORT-RELATIONS-AND-RANDOM-SETS-1.md`; see "What is true for every set" below). But for sets without short relations $`ℱ_A`$ is much smaller; this is Lemma 3.1. It leads to

**Theorem 2 (a necessary condition for (S)).** *Let $`G`$ be a compact abelian group and let $`\Lambda\subset\Gamma`$ have (S). For every $`\eta\in(0,1]`$ there is a number $`K=K(\Lambda,\eta)\ge1000`$ with the following property. Let $`A\subset\Lambda\setminus\{0\}`$ be a finite nonempty set with entropy dimension at most $`d`$ and*
```math
Kd\le|A|\le d^2 .
```
*Then every subset $`A''\subset A`$ with at least $`\frac12|A|`$ elements contains a relation of length at most $`\eta d/\log(|A|/d)`$. Consequently there are relations in $`A`$ with pairwise disjoint supports and of lengths at most $`\eta d/\log(|A|/d)`$, whose supports together contain at least half of the elements of $`A`$.*

Theorem 2 and its proof (3.1, 3.2) are due to the first auditor of this note (`AUDIT-SHORT-RELATIONS-AND-RANDOM-SETS-1.md`, Section 3). In version 1 the length was $`\eta d`$ in place of $`\eta d/\log(|A|/d)`$. Both auditors found that this weaker statement holds for every set $`\Lambda`$ and therefore says nothing about (S).

*What is true for every set.* There is an absolute constant $`C`$ such that the conclusion of Theorem 2 holds with $`C`$ in place of $`\eta`$ for every finite set $`A\subset\Gamma\setminus\{0\}`$ with entropy dimension at most $`d`$ and $`|A|\ge Cd`$, with or without (S). This is a form of the pigeonhole principle; for subsets of $`𝔽_2^n`$ it is of the type of the Hamming bound of coding theory. For sets of integers $`A\subset[-n,n]`$, with $`\log n`$ in place of $`d`$, the proof is short, and it is given in 3.3. For all groups there are two proofs, which the two auditors found independently of each other: Corollary C in Section 2.2 of `AUDIT-SHORT-RELATIONS-AND-RANDOM-SETS-1.md`, and Proposition R in Section 5 of `AUDIT-SHORT-RELATIONS-AND-RANDOM-SETS-2.md`; a third one, by the second auditor, is Remark 1 in Section 2 of `NOTE-SHORT-RELATIONS-AND-RANDOM-SETS-2.md`. They are not used in this note. So the content of Theorem 2 is that for a set with (S) the constant can be made arbitrarily small. Random sets violate this; see 3.4. Another form of the condition, in which the bound for the length contains the exponential integral $`ℱ_A`$ and which says more if $`ℱ_A`$ is small, is proved in Section 5 of `AUDIT-SHORT-RELATIONS-AND-RANDOM-SETS-2.md`.

*Remark on the condition $`|A|\le d^2`$.* Here $`d`$ may be any upper bound of $`d(A)`$. If $`K\ge1`$ and $`|A|\ge K^2d(A)`$, then $`d=\max(d(A),|A|^{1/2})`$ satisfies $`Kd\le|A|\le d^2`$, because $`|A|\ge K^2`$. So Theorem 2 says something about every finite $`A\subset\Lambda\setminus\{0\}`$ for which $`|A|/d(A)`$ is large, with relations of length at most $`\eta d/\log(|A|/d)`$ for this $`d`$. The condition $`|A|\le d^2`$ can be dropped, with another number $`K(\Lambda,\eta)`$; see Section 2 of `NOTE-SHORT-RELATIONS-AND-RANDOM-SETS-2.md`. There it is also shown that for a set $`\Lambda`$ with (S) every finite nonempty $`A\subset\Lambda\setminus\{0\}`$ satisfies $`|A|\le C_6d(A)^2`$ with a number $`C_6=C_6(\Lambda)`$.

*Example.* Let $`\Lambda\subsetℤ\setminus\{0\}`$ have (S), and suppose that $`|\Lambda\cap[-n,n]|/\log n`$ is not bounded. Then for every $`\eta\in(0,1]`$ there are arbitrarily large $`n`$ and sets $`A\subset\Lambda\cap[-n,n]`$ with $`M:=|A|/\log n\ge\eta^{-1}`$, such that at least half of $`A`$ is covered by relations with disjoint supports and of length at most $`\eta\log n/\log M`$. (Take $`d=C_2\log(n+1)\le2C_2\log n`$ with $`C_2\ge1`$ from (4.1), and use the corollary in Section 2 of `NOTE-SHORT-RELATIONS-AND-RANDOM-SETS-2.md` (Theorem 2 without the condition $`|A|\le d^2`$) with $`\eta/(4C_2)`$ in place of $`\eta`$ and with a number $`K\ge4C_2`$. For suitable large $`n`$ the set $`A=\Lambda\cap[-n,n]`$ has at least $`Kd`$ and at least $`\eta^{-1}\log n`$ elements. Then $`M\ge KC_2\ge4C_2^2`$, so $`|A|/d\ge M/(2C_2)\ge M^{1/2}`$, and $`\frac\eta{4C_2}\cdot\frac d{\log(|A|/d)}\le\eta\frac{\log n}{\log M}`$.) Without (S) one has only the length $`10\log n/\log M`$; see 3.3.

**Theorem 3 (random sets of integers).** *Let $`p_1,p_2,\dots\in[0,1]`$ and $`P_n=\sum_{m\le n}p_m`$. Let $`\Lambda`$ be the random subset of $`\{1,2,\dots\}`$ which contains the numbers $`n`$ independently of each other, with the probabilities $`p_n`$. Suppose that $`p_n\le C_0n^{-\alpha}`$ for all $`n`$ with some $`C_0,\alpha>0`$, or that the sequence $`(p_n)`$ is nonincreasing.*

*(a) If $`P_n=O(\log n)`$, then $`\Lambda`$ is almost surely a Sidon set.*

*(b) If $`P_n/\log n`$ $`(n\ge2)`$ is not bounded, then almost surely $`\Lambda`$ does not have (S).*

So for these random sets the following holds almost surely: $`\Lambda`$ has (S) if and only if $`\Lambda`$ is a Sidon set. Both are true if $`P_n=O(\log n)`$, and both are false otherwise. Part (a) is known for nonincreasing $`p_n`$ (Fan, Queffélec and Queffélec 2023, Theorem 5.12) and, before that, for $`p_n=O(1/n)`$ (Kahane and Katznelson 2007); see Section 6. Part (b) applies, for instance, to $`p_n=\min(1,f(n)/n)`$ with $`0\le f(n)\le n^{1/2}`$ and $`f(n)\to\infty`$, however slowly.

The decisive quantity is $`P_n/\log n`$ and not $`np_n`$. *Example:* let $`N_j=2^{2^j}`$ $`(j\ge1)`$ and $`p_n=\max\bigl(\frac1n,\frac{\log N_j}{N_j}\bigr)`$, where $`j`$ is the smallest index with $`N_j\ge n`$. This sequence is nonincreasing, and $`np_n`$ is not bounded, because $`N_jp_{N_j}=\log N_j`$; but $`P_n=O(\log n)`$, so $`\Lambda`$ is almost surely a Sidon set. (Indeed, for $`3\le n\le N_j`$ we have $`\frac{\log N_j}{N_j}\le\frac{\log n}n`$, so the terms $`\frac{\log N_i}{N_i}`$ contribute to $`P_n`$ at most $`\log n`$ from the last block and $`\sum_{i<j}\log N_i\le\log N_j=2\log N_{j-1}\le2\log n`$ from the blocks before it, if $`j\ge2`$ and $`N_{j-1}<n\le N_j`$; for $`j=1`$ there are no blocks before it.) Essentially this example is in the paper of Fan, Queffélec and Queffélec, in the remark after Theorem 5.12.

In part (a) it is not enough that $`P_n/\log n`$ is bounded for the numbers $`n`$ of some infinite sequence, not even if $`(p_n)`$ is nonincreasing; for a Sidon set has only $`O(\log n)`$ elements in $`[1,n]`$, so $`P_n=O(\log n)`$ is also necessary (Section 6). (In Problem 8 of the arXiv version of the same paper the authors write that they do not know whether $`\liminf P_n/\log n<\infty`$ is enough in their Theorem 5.12, whose conclusion is that $`\Lambda`$ is almost surely a Sidon set and hence not Hartman-distributed. For the first assertion the following example shows that it is not enough. For the second assertion it is enough (with $`P_n\to\infty`$, which is assumed throughout that paper); see Theorem 4 in `NOTE-SHORT-RELATIONS-AND-RANDOM-SETS-2.md`.) *Example:* let $`N_0=0`$, $`N_j=2^{2^{j^2}}`$ and $`p_n=j\,\frac{\log N_j}{N_j}`$ for $`N_{j-1}<n\le N_j`$ $`(j\ge1)`$. This sequence is nonincreasing. We have $`P_{N_j}\ge\frac12j\log N_j`$, so by part (b) almost surely $`\Lambda`$ does not have (S), and in particular it is not a Sidon set. But for $`n=N_{j+1}^{1/2}=N_j^{4^j}`$ we have $`P_n\le\sum_{i\le j}i\log N_i+n(j+1)\frac{\log N_{j+1}}{N_{j+1}}\le2j\log N_j+2(j+1)\frac{\log n}n`$, and so $`P_n/\log n\le2j\,4^{-j}+2(j+1)/n\to0`$. (Another example was found at the same time by the second auditor, see Finding 9 in `AUDIT-SHORT-RELATIONS-AND-RANDOM-SETS-2.md`.)

Without a hypothesis on the size or the regularity of the $`p_n`$ the theorem fails or would contain an open question: if all $`p_n`$ are $`0`$ or $`1`$, $`\Lambda`$ is a fixed set. Then (a) is false in general, since for instance the set of all numbers $`2^{j^2}+i`$ with $`1\le i\le j`$ has $`O(\log n)`$ elements in $`[1,n]`$, but contains arbitrarily long arithmetic progressions and is not a Sidon set; and (b) would be a statement about all sets of integers which, as far as I know, is open (it is known if $`P_n/(\log n)^2`$ is not bounded: `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`, Corollary 3 (b)).

## 2. Proof of Theorem 1

Let $`A,d,K,\kappa,\delta,k`$ be as in Theorem 1, and
```math
\theta=\kappa K^{-1/2}\le\frac\delta5,\qquad\theta_1=\sqrt3\,e\,\theta<1 .
```

**2.1 The random density.** For $`a\in A`$ let $`h_a=\mathrm{Re}(\omega_aa)`$, a real function on $`G`$ with $`|h_a|\le1`$, and
```math
R=\prod_{a\in A}(1+\theta\varepsilon_ah_a)=\sum_{S\subset A}\theta^{|S|}\varepsilon_Sh_S\ \ge0,\qquad\varepsilon_S=\prod_{a\in S}\varepsilon_a,\quad h_S=\prod_{a\in S}h_a .
```
For $`\chi\in\Gamma`$ let $`c_S(\chi)=\int\bar\chi h_S\,dx`$ (it depends on $`\omega`$, not on $`\varepsilon`$; $`|c_S(\chi)|\le1`$) and
```math
f_\chi=\int\bar\chi R\,dx=f_\chi^{\le}+f_\chi^{>},\qquad f_\chi^\le=\sum_{|S|\le k}\theta^{|S|}\varepsilon_Sc_S(\chi),\quad f_\chi^>=\sum_{|S|>k}\theta^{|S|}\varepsilon_Sc_S(\chi).
```
Only finitely many $`f_\chi^>`$ are different from $`0`$. (The function $`R`$ depends only on the products $`\varepsilon_a\omega_a`$, and these have the same joint distribution as the $`\omega_a`$. The signs are needed only for Bonami's inequality in 2.2.)

**2.2 Long words.** *We have*
```math
𝔼\sum_{\chi\in\Gamma}|f_\chi^>|^4\le\exp\Bigl(ℱ_A(\theta_1^2)+\tfrac14\theta_1^4|A|-4k\Bigr).\qquad(2.1)
```

*Proof.* We use Bonami's inequality: $`𝔼_\varepsilon\bigl|\sum_S3^{-|S|/2}c_S\varepsilon_S\bigr|^4\le\bigl(\sum_S|c_S|^2\bigr)^2`$ for all complex $`c_S`$, $`S\subset A`$. For the convenience of the reader we recall the proof. Let $`T`$ be the linear operator with $`T\varepsilon_S=3^{-|S|/2}\varepsilon_S`$. For real $`c_S`$ we use induction on $`|A|`$; for $`A=\emptyset`$ both sides are equal. Fix $`b\in A`$ and write $`f=\sum c_S\varepsilon_S=g+\varepsilon_bh`$, where $`g,h`$ do not depend on $`\varepsilon_b`$. Then $`Tf=Tg+3^{-1/2}\varepsilon_bTh`$, the terms with odd powers of $`\varepsilon_b`$ have expectation $`0`$, and by the Cauchy–Schwarz inequality and the induction hypothesis
```math
𝔼(Tf)^4=𝔼(Tg)^4+2\,𝔼(Tg)^2(Th)^2+\tfrac19𝔼(Th)^4\le\bigl(\|g\|_{L^2}^2+\|h\|_{L^2}^2\bigr)^2=\|f\|_{L^2}^4 .
```
For $`c_S=u_S+iv_S`$ let $`U,V`$ be the sums $`\sum3^{-|S|/2}c_S\varepsilon_S`$ with $`u_S,v_S`$ in place of $`c_S`$; then $`\|U^2+V^2\|_{L^2}\le\|U\|_{L^4}^2+\|V\|_{L^4}^2\le\sum u_S^2+\sum v_S^2`$.

Since $`\theta=3^{-1/2}\theta_1/e`$, this gives for fixed $`\omega`$
```math
𝔼_\varepsilon|f_\chi^>|^4\le\Bigl(\sum_{|S|>k}(\theta_1/e)^{2|S|}|c_S(\chi)|^2\Bigr)^2\le e^{-4k}\rho_\omega(\chi)^2,\qquad\rho_\omega(\chi)=\sum_{S\subset A}\theta_1^{2|S|}|c_S(\chi)|^2 .
```
Since $`|c_S(\chi)|^2=\iint\bar\chi(x)\chi(y)h_S(x)h_S(y)\,dx\,dy`$, we have, with $`x=y+u`$,
```math
\rho_\omega(\chi)=\iint\bar\chi(x-y)\prod_{a\in A}\bigl(1+\theta_1^2h_a(x)h_a(y)\bigr)dx\,dy=\int\bar\chi(u)\Phi_\omega(u)\,du,\quad\Phi_\omega(u)=\int\prod_{a\in A}\bigl(1+\theta_1^2h_a(y+u)h_a(y)\bigr)dy .
```
The factors are nonnegative, as $`\theta_1<1`$. By Parseval's formula, the Cauchy–Schwarz inequality and $`(1+t)^2\le e^{2t}`$ for $`t\ge-1`$
```math
\sum_\chi\rho_\omega(\chi)^2=\int\Phi_\omega(u)^2du\le\iint\exp\Bigl(2\theta_1^2\sum_{a\in A}h_a(y+u)h_a(y)\Bigr)dy\,du .
```
From $`2\,\mathrm{Re}\,z\,\mathrm{Re}\,w=\mathrm{Re}(z\bar w)+\mathrm{Re}(zw)`$ with $`z=\omega_aa(y+u)`$, $`w=\omega_aa(y)`$ we get
```math
2h_a(y+u)h_a(y)=\mathrm{Re}\,a(u)+\mathrm{Re}\bigl(\omega_a^2\,a(2y+u)\bigr).
```
For fixed $`y,u`$ the numbers $`\omega_a^2a(2y+u)`$, $`a\in A`$, are independent and uniformly distributed on $`𝕋`$, and for such a variable $`\omega_0`$ we have $`𝔼\exp(t\,\mathrm{Re}\,\omega_0)=\sum_{j\ge0}\frac{(t/2)^{2j}}{(j!)^2}\le e^{t^2/4}`$. So
```math
𝔼_\omega\sum_\chi\rho_\omega(\chi)^2\le e^{\theta_1^4|A|/4}\int\exp\Bigl(\theta_1^2\sum_{a\in A}\mathrm{Re}\,a(u)\Bigr)du ,
```
which proves (2.1). $`\square`$

**2.3 Short words.** Let $`S\subset A`$. Expanding the product $`h_S=\prod_S\frac12(\omega_aa+\bar\omega_a\bar a)`$ we see: if $`c_S(\chi)\ne0`$, then there are signs $`\sigma_a=\pm1`$ $`(a\in S)`$ with $`\sum_{a\in S}\sigma_aa=\chi`$; we say that $`(S,\sigma)`$ represents $`\chi`$. *For every $`\chi`$ there is at most one $`S`$ with $`|S|\le k`$ which represents $`\chi`$ (with some $`\sigma`$).* Let $`(S,\sigma)`$ and $`(S',\sigma')`$ represent $`\chi`$, $`|S|,|S'|\le k`$. Put $`\sigma_a=0`$ off $`S`$, $`\sigma'_a=0`$ off $`S'`$, and $`m=\sigma-\sigma'`$. Then $`m_a\in\{-2,\dots,2\}`$, $`\sum m_aa=0`$ and $`\sum|m_a|\le2k`$. As $`A`$ has no relation of length $`\le2k`$, $`m_aa=0`$ for all $`a`$. If $`a`$ belonged to exactly one of the sets $`S,S'`$, then $`m_a=\pm1`$ and $`a=0`$, which is excluded. So $`S=S'`$.

Hence $`f^\le_\chi`$ has at most one summand. For $`\chi=0`$ it is the one with $`S=\emptyset`$; so $`f_0^\le=1`$. For $`\chi\ne0`$ it has $`S\ne\emptyset`$; so $`|f_\chi^\le|\le\theta`$. For $`\chi=a\in A`$ it is the one with $`S=\{a\}`$, and
```math
f_a^\le=\theta\varepsilon_a\int\bar a\,\mathrm{Re}(\omega_aa)\,dx=\begin{cases}\frac12\theta\varepsilon_a\omega_a&(2a\ne0),\\\theta\varepsilon_a\mathrm{Re}\,\omega_a&(2a=0),\end{cases}\qquad(2.2)
```
because the function $`a`$ is real if $`2a=0`$, and $`\int\bar a^2dx=0`$ if $`2a\ne0`$.

**2.4 Choice of $`\varepsilon`$ and $`\omega`$.** Let
```math
p=\sum_{a\in A}\varepsilon_a\omega_aa\in C_A,\qquad y_a=\tfrac12\ (2a\ne0),\quad y_a=(\mathrm{Re}\,\omega_a)^2\ (2a=0),\qquad Y=\frac1{|A|}\sum_{a\in A}y_a .
```

* The variables $`\varepsilon_a\omega_a`$ are independent and uniformly distributed on $`𝕋`$, so $`𝔼\|p\|_\infty=[\![A]\!]\le(|A|d)^{1/2}`$, and $`\|p\|_\infty\le16(|A|d)^{1/2}`$ with probability at least $`\frac{15}{16}`$.
* $`0\le Y\le1`$ and $`𝔼Y=\frac12`$; so $`\frac12\le P(Y\ge\frac14)+\frac14`$, and $`Y\ge\frac14`$ with probability at least $`\frac14`$. (This is all that we use about $`Y`$; it holds also if $`|A|`$ is small.)
* Let $`\vartheta>0`$ be defined by $`\vartheta^4=16\exp\bigl(ℱ_A(\theta_1^2)+\frac14\theta_1^4|A|-4k\bigr)`$. By (2.1) we have $`\sum_\chi|f_\chi^>|^4\le\vartheta^4`$ with probability at least $`\frac{15}{16}`$.

The complements of these events have probabilities at most $`\frac1{16},\frac34,\frac1{16}`$, and $`\frac1{16}+\frac34+\frac1{16}<1`$. So we can fix $`\varepsilon,\omega`$ such that all three events occur.

We have $`\vartheta\le\frac\delta4`$ and $`\vartheta\le\frac18\theta|A|^{1/4}`$, if $`C_1`$ is large enough ($`C_1=31`$ will do). Indeed $`\theta_1^2=3e^2\kappa^2/K`$, $`\theta_1^4|A|=9e^4\kappa^4d/K`$, and $`\theta^4|A|=\kappa^4d/K=\kappa^4d^2/|A|`$. So both inequalities follow from
```math
4k\geℱ_A(3e^2\kappa^2/K)+\frac{9e^4}4\cdot\frac{\kappa^4d}K+\log16+\max\Bigl(4\log\frac4\delta,\ \log\frac{8^4}{\kappa^4}+\log^+\frac{|A|}{d^2}\Bigr),
```
and this follows from (1.1), since $`ℱ_A`$ is nondecreasing and nonnegative.

**2.5 Conclusion.** Let $`Z=\int R\,dx=f_0=1+f_0^>`$. Then $`|Z-1|\le\vartheta\le\frac14`$, and $`\nu=Z^{-1}R\,dx`$ is a probability measure on $`G`$. For $`\chi\ne0`$
```math
|\hat\nu(\chi)|=\frac{|f_\chi|}Z\le\frac43(\theta+\vartheta)\le\frac43\Bigl(\frac\delta5+\frac\delta4\Bigr)<\delta ,
```
so $`\nu\in P_\delta`$. As $`R`$ is real, $`\int aR\,dx=\overline{f_a}`$, and by (2.2)
```math
\mathrm{Re}\int pR\,dx=\sum_{a\in A}\mathrm{Re}\bigl(\varepsilon_a\omega_a\overline{f_a}\bigr)\ge\theta\sum_{a\in A}y_a-\sum_{a\in A}|f_a^>|\ge\frac{\theta|A|}4-|A|^{3/4}\vartheta\ge\frac{\theta|A|}8
```
by Hölder's inequality. So $`\mathrm{Re}\int p\,d\nu\ge\frac45\cdot\frac18\theta|A|=\frac1{10}\theta|A|`$, and since $`\|p\|_\infty\le16(|A|d)^{1/2}`$,
```math
N_\delta(A)\ge\frac{\theta|A|}{160\,(|A|d)^{1/2}}=\frac{\theta K^{1/2}}{160}=\frac\kappa{160}.\qquad\square
```

## 3. Proof of Theorem 2, and what is true without (S)

The lemma, the proofs in 3.2 and 3.3 and the remark in 3.4 are due to the first auditor (`AUDIT-SHORT-RELATIONS-AND-RANDOM-SETS-1.md`, Sections 2 and 3).

Call a relation *balanced* if its coefficients are in $`\{-1,0,1\}`$ and if $`1`$ and $`-1`$ occur equally often. For measurable $`E\subset G`$ let $`|E|`$ be the Haar measure of $`E`$.

**3.1 Lemma.** *Let $`A\subset\Gamma\setminus\{0\}`$ be finite, $`N=|A|`$, let $`l`$ be an integer with $`1\le l\le N`$, and suppose that $`A`$ has no balanced relation of length $`\le2l`$. Let $`S=\sum_{a\in A}\mathrm{Re}\,a`$ and suppose that $`\lambda:=\log\frac N{32el}>0`$. Then*
```math
|\{x:S(x)\ge sN\}|\le e^{-sl\lambda/8}\quad(e^{-\lambda/6}\le s\le1),\qquadℱ_A(\tau)\le\log2+\tau Ne^{-\lambda/6}\quad(0\le\tau N\le\tfrac1{16}l\lambda).
```

*Proof.* Divide $`A`$ into disjoint sets $`A_1,\dots,A_l`$ with $`\frac N{2l}\le|A_j|\le\frac{2N}l`$ and put $`q_j=|A_j|^{-1}\sum_{a\in A_j}a`$. For $`J\subset\{1,\dots,l\}`$ the function $`\prod_{j\in J}q_j`$ is the mean of the characters $`\sum_{j\in J}a_j`$ with $`a_j\in A_j`$. These characters are pairwise different, because two equal ones would give a balanced relation of length $`\le2|J|\le2l`$. So
```math
\int\prod_{j\in J}|q_j|^2dx=\prod_{j\in J}|A_j|^{-1}\le\Bigl(\frac{2l}N\Bigr)^{|J|}.
```
Let $`S(x)\ge sN`$. Then $`\sum_j|A_j||q_j(x)|\ge sN`$. The $`j`$ with $`|q_j(x)|<\frac s2`$ contribute at most $`\frac12sN`$, and each of the other $`j`$ contributes at most $`\frac{2N}l`$; so $`|q_j(x)|\ge\frac s2`$ for at least $`\frac{sl}4`$ indices $`j`$. Let $`m=\lceil sl/4\rceil`$. Chebyshev's inequality for each of the $`\binom lm\le(\frac{el}m)^m\le(\frac{4e}s)^m`$ sets $`J`$ with $`m`$ elements gives
```math
|\{S\ge sN\}|\le\Bigl(\frac{4e}s\Bigr)^m\Bigl(\frac2s\Bigr)^{2m}\Bigl(\frac{2l}N\Bigr)^m=\Bigl(\frac{32el}{s^3N}\Bigr)^m=e^{-m(\lambda-3\log(1/s))}\le e^{-m\lambda/2}\le e^{-sl\lambda/8}
```
for $`s\ge s_1:=e^{-\lambda/6}`$. If $`\tau N\le\frac1{16}l\lambda`$, it follows that
```math
\int e^{\tau S}dx\le e^{\tau Ns_1}+\int_{s_1}^1\tau Ne^{\tau Ns}|\{S\ge sN\}|\,ds\le e^{\tau Ns_1}+\int_0^\infty\tau Ne^{-\tau Ns}ds\le2e^{\tau Ns_1}.\qquad\square
```

**3.2 Proof of Theorem 2.** Let $`\Lambda`$ have (S) and $`\eta\in(0,1]`$. Put $`\kappa=(\eta/(384C_1))^{1/2}\in(0,1)`$, and let $`\delta\in(0,1)`$ and the finite set $`\Phi\subset\Lambda`$ be as in Fact 1 for $`c=\kappa/400`$. Let $`K`$ be so large that
```math
K\ge1000,\qquad K\ge6|\Phi|,\qquad K\ge\frac{225\kappa^2}{\delta^2},\qquad\frac{\eta K}{40\log K}\ge\log2+C_1\log\frac2{\kappa\delta} .
```
Let $`A`$ and $`d`$ be as in Theorem 2 with this $`K`$, let $`A''\subset A`$ have at least $`\frac12|A|`$ elements, and let $`L=\log(|A|/d)`$. From $`Kd\le|A|\le d^2`$ we get $`\log K\le L\le\log d`$ and $`d\ge K`$. Suppose that $`A''`$ contains no relation of length $`\le\eta d/L`$.

Let $`A_1=A''\setminus\Phi`$ and $`N=|A_1|`$. As $`d\ge1`$, $`|A|\ge K\ge6|\Phi|`$, so $`N\ge\frac12|A|-|\Phi|\ge\frac13|A|`$. Hence $`[\![A_1]\!]\le[\![A]\!]\le(|A|d)^{1/2}\le(3Nd)^{1/2}`$, that is, $`A_1`$ has entropy dimension at most $`d_1=3d`$. Let $`K_1=N/d_1`$; so $`K_1\ge\frac19|A|/d\ge\frac19K\ge25\kappa^2/\delta^2`$. Let $`k=\lfloor\frac{\eta d}{2L}\rfloor`$. As $`\frac dL\ge\frac d{\log d}\ge\frac K{\log K}`$ (the function $`t/\log t`$ increases for $`t\ge e`$), the last condition on $`K`$ gives $`\frac{\eta d}{2L}\ge1`$; so $`k\ge1`$ and $`k\ge\frac{\eta d}{4L}\ge\frac{\eta K}{4\log K}`$. A relation in $`A_1`$ of length $`\le2k\le\eta d/L`$ would give (put $`m_a=0`$ for $`a\in A''\setminus A_1`$) a relation in $`A''`$; so $`A_1`$ has no relation of length $`\le2k`$. We check (1.1) for $`A_1,d_1,K_1,k`$.

* *First term.* Let $`\tau=C_1\kappa^2/K_1`$; so $`\tau N=C_1\kappa^2d_1=3C_1\kappa^2d=\frac{\eta d}{128}`$. Let $`\lambda=\log\frac N{32ek}`$. Since $`N\ge\frac13de^L`$ and $`k\le\frac d{2L}`$, we have $`\frac N{32ek}\ge\frac{Le^L}{48e}\ge e^{L/2}`$, because $`L\ge\log1000`$. So $`\lambda\ge\frac L2>0`$, in particular $`k\le N`$, and $`\frac{k\lambda}{16}\ge\frac{\eta d}{4L}\cdot\frac L{32}=\tau N`$. Lemma 3.1 with $`l=k`$ gives $`ℱ_{A_1}(\tau)\le\log2+\frac{k\lambda}{16}e^{-\lambda/6}\le\log2+\frac k7`$, since $`\lambda e^{-\lambda/6}\le6/e`$.
* *Second term.* $`C_1\kappa^4d_1/K_1\le27C_1\kappa^4de^{-L}\le\frac k{100}`$, since $`C_1\kappa^4\le\eta/384^2`$, $`d\le4Lk/\eta`$ and $`Le^{-L}\le1`$.
* *Third term.* It is $`0`$, since $`|A_1|\le d^2\le d_1^2`$.
* *Fourth term.* $`\log2+C_1\log\frac2{\kappa\delta}\le\frac{\eta K}{40\log K}\le\frac k{10}`$; here the number $`\log2`$ from the first term is included.

So the right side of (1.1) is at most $`\frac k7+\frac k{100}+\frac k{10}<k`$. By Theorem 1 $`N_\delta(A_1)\ge\kappa/160`$, in contradiction to $`N_\delta(A_1)\le\kappa/400`$, which holds by the choice of $`\delta`$ and $`\Phi`$. This proves the first assertion.

For the second one choose a maximal family of relations in $`A`$ of lengths $`\le\eta d/L`$ with pairwise disjoint supports, and let $`U`$ be the union of the supports. If $`|U|<\frac12|A|`$, then $`A''=A\setminus U`$ has more than $`\frac12|A|`$ elements and contains a relation of length $`\le\eta d/L`$. Its support is not empty and disjoint from $`U`$. This contradicts the maximality. $`\square`$

**3.3 What is true for every set of integers.** *Let $`n\ge8`$, and let $`A\subset[-n,n]\setminus\{0\}`$ be a set of integers with $`M:=|A|/\log n\ge e^{10}`$. Then every $`A''\subset A`$ with at least $`\frac12|A|`$ elements contains a balanced relation of length at most $`10\log n/\log M`$. So at least half of $`A`$ is covered by relations with disjoint supports and of this length.*

*Proof* (pigeonhole principle). As $`|A|\le2n`$ and $`n\ge8`$, we have $`M\le n`$. Let $`l=\lceil4\log n/\log M\rceil`$; so $`l\le5\log n/\log M\le\frac12\log n`$. As $`|A''|\ge\frac12M\log n`$, we have $`|A''|/l\ge\frac1{10}M\log M\ge M`$. So the set $`A''`$ has at least $`(|A''|/l)^l\ge M^l\ge n^4`$ subsets with $`l`$ elements. Their sums are integers in $`[-ln,ln]`$, and $`2ln+1\le n\log n+1<n^4`$. Hence two different subsets $`S,S'`$ with $`l`$ elements have the same sum, and $`\sum_{S\setminus S'}a-\sum_{S'\setminus S}a=0`$ is a balanced relation of length $`\le2l\le10\log n/\log M`$. The second assertion follows as at the end of 3.2. $`\square`$

**3.4 Random sets violate the condition.** Let $`0<\eta\le\alpha/(16C_2)`$, and consider the random sets $`A`$ of 4.2, with $`\alpha`$ and $`d=C_2\log(n+1)`$ as there and with a number $`K`$ which is large enough (depending on $`\alpha`$ and $`\eta`$). By 4.2 (a) we have $`\frac K2\le|A|/d\le2K`$ with probability at least $`\frac78`$, and then $`|A|\le d^2`$ for large $`n`$. The count in 4.2 (d), with $`s=\eta d/\log(K/2)`$ in place of $`2k`$, shows that the expected number of relations of length $`\le s`$ in $`A`$ is at most
```math
C_0n^{-\alpha/2}\Bigl(\frac{4eKd}s\Bigr)^s=C_0n^{-\alpha/2}\Bigl(\frac{4eK\log(K/2)}\eta\Bigr)^{\eta d/\log(K/2)}\le C_0n^{-\alpha/2}e^{2\eta d}\le C_0n^{-\alpha/4}
```
for large $`n`$. So there are sets $`A`$ of integers with $`d(A)\le d`$ and $`|A|\le d^2`$, for which $`|A|/d`$ is as large as one likes, and which contain no relation of length $`\le\eta d/\log(|A|/d)`$. The union of a sequence of such sets with $`|A|/d\to\infty`$ violates the conclusion of Theorem 2 for this $`\eta`$, whatever $`K`$ is. Hence Theorem 2 is a real restriction. (Theorem 2 and this count give another proof of Theorem 3 (b), without step (b) of 4.2.)

## 4. Proof of Theorem 3

**4.1 A norm estimate.** *There is an absolute constant $`C_2\ge1`$ such that for all $`n\ge1`$ and all finite nonempty* $`A\subset[-n,n]\capℤ`$
```math
[\![A]\!]\le\bigl(C_2|A|\log(n+1)\bigr)^{1/2}.\qquad(4.1)
```
*Proof.* Let $`q`$ be a trigonometric polynomial of degree at most $`n`$, and $`x_j=2\pi j/(8n)`$, $`1\le j\le8n`$. Every $`x`$ has distance at most $`\pi/(8n)`$ from some $`x_j`$ modulo $`2\pi`$, so by Bernstein's inequality $`\|q\|_\infty\le\max_j|q(x_j)|+\frac\pi8\|q\|_\infty`$, and $`\|q\|_\infty\le2\max_j|q(x_j)|\le2\sqrt2\max_{j,l}\mathrm{Re}(i^lq(x_j))`$, $`0\le l\le3`$. For $`q=\sum\omega_aa`$ each of the $`32n`$ variables $`X=\mathrm{Re}(i^lq(x_j))`$ satisfies $`𝔼e^{tX}\le e^{t^2|A|/4}`$ (see 2.2). So the expectation of their maximum is at most $`\frac1t\bigl(\log(32n)+\frac{t^2}4|A|\bigr)`$ for all $`t>0`$, that is, at most $`(|A|\log(32n))^{1/2}`$. Hence $`[\![A]\!]\le(8|A|\log(32n))^{1/2}`$, and $`32n\le(n+1)^5`$; so $`C_2=40`$ will do. $`\square`$

In 4.2 and 4.3 we suppose that $`p_n\le C_0n^{-\alpha}`$ for all $`n`$. We may assume that $`\alpha\in(0,1]`$ and $`C_0\ge1`$. Put
```math
\kappa=\Bigl(\frac\alpha{16C_1C_2}\Bigr)^{1/2}\in(0,1).
```

**4.2 Proposition.** *For every $`\delta\in(0,1)`$ there is $`K_\delta`$, which depends only on $`\delta`$ and $`\alpha`$, and for every real $`K\ge K_\delta`$ there is $`n(\delta,K)`$, which depends only on $`\delta,K,\alpha,C_0`$, with the following property. Let $`n\ge n(\delta,K)`$ be an integer, $`I=\{m\inℤ:\sqrt n<m\le n\}`$, $`d=C_2\log(n+1)`$, and let $`q_m\in[0,1]`$ $`(m\in I)`$ be numbers with*
```math
q_m\le C_0n^{-\alpha/2},\qquad\sum_{m\in I}q_m=Kd .
```
*If the random set $`A\subset I`$ contains the elements $`m`$ of $`I`$ independently with the probabilities $`q_m`$, then $`N_\delta(A)\ge\kappa/160`$ with probability at least $`\frac12`$.*

*Proof.* We assume $`K\ge\max(1,50\kappa^2/\delta^2)`$; the further conditions on $`K`$ depend only on $`\alpha`$. "For large $`n`$" means: for all $`n`$ larger than a number which depends only on $`\delta,K,\alpha,C_0`$. Note $`1\le d`$ and $`\log(n+1)\le2\log n`$ for $`n\ge2`$.

*(a) The number of elements.* $`|A|`$ has mean $`Kd`$ and variance at most $`Kd`$. By Chebyshev's inequality $`\frac12Kd\le|A|\le2Kd`$ with probability at least $`1-\frac4{Kd}\ge\frac78`$ for large $`n`$. If this holds, then $`A\neq\emptyset`$ has entropy dimension at most $`d`$ by (4.1), and $`K_A:=|A|/d`$ satisfies $`\frac12K\le K_A\le2K`$; in particular $`K_A\ge25\kappa^2/\delta^2`$.

*(b) The exponential integral.* Let $`\tau=2C_1\kappa^2/K`$; for $`K\ge2C_1`$ we have $`\tau\le1`$. If (a) holds, $`C_1\kappa^2/K_A\le\tau`$. For $`|r|\le1`$ we have $`e^{\tau r}-1\le\tau r+\tau^2`$. So, with $`Q=\sum_{m\in I}q_m\cos(mx)`$ and $`dx`$ the normalised measure on $`ℝ/2\piℤ`$,
```math
𝔼\,e^{ℱ_A(\tau)}=\int\prod_{m\in I}\bigl(1+q_m(e^{\tau\cos(mx)}-1)\bigr)dx\le e^{\tau^2Kd}\int e^{\tau Q}dx .
```
We have $`\int Q=0`$, $`\int Q^2=\frac12\sum q_m^2\le\frac12C_0n^{-\alpha/2}Kd`$ and $`\|Q\|_\infty\le Kd`$. As $`e^t\le1+t+\frac12t^2e^{|t|}`$,
```math
\int e^{\tau Q}dx\le1+\tfrac12\tau^2e^{\tau Kd}\int Q^2dx\le1+\tfrac14\tau^2C_0Kd\,n^{-\alpha/2}e^{\tau Kd},\qquad\tau Kd=2C_1C_2\kappa^2\log(n+1)\le\frac\alpha4\log n .
```
So the integral is at most $`2`$ for large $`n`$. By Markov's inequality, with probability at least $`\frac78`$,
```math
ℱ_A(\tau)\le\log16+\tau^2Kd=\log16+4C_1^2\frac{\kappa^4d}K .
```

*(c) The number $`k`$.* If (a) and (b) hold, then for large $`n`$ (when $`|A|\le2Kd\le d^2`$) the right side of (1.1), with $`K_A`$ in the place of $`K`$, is at most
```math
\log16+4C_1^2\frac{\kappa^4d}K+2C_1\frac{\kappa^4d}K+C_1\log\frac2{\kappa\delta}\le2C_3\frac{\kappa^4d}K,\qquad C_3:=4C_1^2+2C_1 .
```
Let $`k`$ be the smallest integer with $`k\ge2C_3\kappa^4d/K`$ (this number is not random). Then (1.1) holds.

*(d) Relations.* We estimate the expected number of relations of length $`\le2k`$ in $`A`$. As $`0\notin I`$ and $`ℤ`$ has no torsion, the support of a relation $`(m_a)`$ is the set of all $`a`$ with $`m_a\ne0`$. Let $`l`$ be the number of its elements; then $`2\le l\le2k`$, because $`m_1n_1=0`$ is impossible for $`m_1\ne0`$, $`n_1\in I`$. The nonzero coefficients are $`\pm1,\pm2`$. We count ordered tuples first. Let $`T_l`$ be the set of all $`(m_1,\dots,m_l;n_1,\dots,n_l)`$ with $`m_j\in\{\pm1,\pm2\}`$, different elements $`n_1,\dots,n_l`$ of $`I`$ and $`\sum m_jn_j=0`$. Every relation whose support has $`l`$ elements corresponds to exactly $`l!`$ elements of $`T_l`$: we may write the elements of the support in any order, each together with its coefficient. So the expected number of these relations in $`A`$ is
```math
\frac1{l!}\sum_{T_l}q_{n_1}q_{n_2}\cdots q_{n_l}.
```
There are $`4^l`$ choices of $`(m_1,\dots,m_l)`$. For given $`(m_1,\dots,m_l)`$ and $`n_2,\dots,n_l`$ there is at most one $`n_1`$ with $`\sum m_jn_j=0`$, and $`q_{n_1}\le C_0n^{-\alpha/2}`$. (Here $`n_1`$ is the element which comes first in the chosen order; it can be any element of the support, and nothing is said about its size.) So the sum over $`T_l`$ is at most $`4^lC_0n^{-\alpha/2}\bigl(\sum_{m\in I}q_m\bigr)^{l-1}`$, and since $`Kd\ge1`$, the expected number of relations of length $`\le2k`$ in $`A`$ is at most
```math
\sum_{l=2}^{2k}\frac{4^l}{l!}\,C_0n^{-\alpha/2}(Kd)^{l-1}\le C_0n^{-\alpha/2}\sum_{l\le2k}\frac{(4Kd)^l}{l!}.
```
Let $`x=4Kd`$ and $`s=4C_3\kappa^4d/K+2`$; so $`2k\le s`$. If $`K`$ is large enough (depending on $`\alpha`$), then $`s\le x`$ for large $`n`$. For $`0<s\le x`$ we have $`\sum_{l\le s}\frac{x^l}{l!}\le\bigl(\frac xs\bigr)^s\sum_l\frac{s^l}{l!}\le\bigl(\frac{ex}s\bigr)^s`$. Since $`s\ge4C_3\kappa^4d/K`$, we have $`\frac{ex}s\le b:=\frac{eK^2}{C_3\kappa^4}`$, where $`b\ge e`$ as $`s\le x`$ for large $`n`$, and
```math
\Bigl(\frac{ex}s\Bigr)^s\le b^s=b^2\exp\Bigl(d\cdot\frac{4C_3\kappa^4}K\log b\Bigr).
```
As $`\frac1K\log b\to0`$ for $`K\to\infty`$ and $`d\le2C_2\log n`$, the last factor is at most $`n^{\alpha/4}`$ if $`K`$ is large enough (depending on $`\alpha`$). So the expected number is at most $`C_0b^2n^{-\alpha/4}`$, and for large $`n`$ with probability at least $`\frac78`$ there is no relation of length $`\le2k`$ in $`A`$.

With probability at least $`1-\frac38\ge\frac12`$ the events in (a), (b), (d) occur together, and then Theorem 1 gives $`N_\delta(A)\ge\kappa/160`$. $`\square`$

**4.3 Proof of (b), if $`p_n\le C_0n^{-\alpha}`$.** Note $`P_n\le n`$. For $`i=1,2,\dots`$ let $`\delta_i=1/(i+1)`$, $`K_i=\max(1,K_{\delta_i})`$ and $`r_i=n(\delta_i,K_i)`$, with the numbers from 4.2. Let $`n_0=1`$. We choose integers $`n_1<n_2<\cdots`$ one after the other with
```math
n_i>n_{i-1}^2,\qquad n_i\ge\max(r_i,4),\qquad\sum_{\sqrt{n_i}< m\le n_i}p_m\ge K_iC_2\log(n_i+1).\qquad(4.2)
```
Suppose that $`n_{i-1}`$ has been chosen. Let $`B`$ be a number with $`B\log2>\max(n_{i-1}^2,r_i,3)`$ and $`B\ge4K_iC_2`$. By hypothesis there are integers $`n\ge2`$ with $`P_n\ge B\log n`$; let $`n_i`$ be the smallest one. As $`P_n\le n`$, we have $`n_i\ge B\log2`$, which gives the first two conditions in (4.2). Let $`n'=\lfloor\sqrt{n_i}\rfloor`$; so $`2\le n'<n_i`$, and by the minimality $`P_{n'}<B\log n'\le\frac12B\log n_i`$. Hence the sum in (4.2), which is $`P_{n_i}-P_{n'}`$, is at least $`\frac12B\log n_i\ge2K_iC_2\log n_i\ge K_iC_2\log(n_i+1)`$.

Let $`I_i=\{m:\sqrt{n_i}<m\le n_i\}`$; these sets are pairwise disjoint. For $`m\in I_i`$ we have $`p_m\le C_0m^{-\alpha}\le C_0n_i^{-\alpha/2}`$. Let $`\lambda_i\in(0,1]`$ be the number with $`\lambda_i\sum_{m\in I_i}p_m=K_iC_2\log(n_i+1)`$, and let $`A_i`$ be a random subset of $`\Lambda\cap I_i`$ which contains each element of $`\Lambda\cap I_i`$ with probability $`\lambda_i`$, all choices being independent of each other and of $`\Lambda`$. Then $`A_i`$ contains the elements $`m\in I_i`$ independently with the probabilities $`q_m=\lambda_ip_m`$, and by 4.2 $`N_{\delta_i}(\Lambda\cap I_i)\ge N_{\delta_i}(A_i)\ge\kappa/160`$ with probability at least $`\frac12`$. The events $`\{N_{\delta_i}(\Lambda\cap I_i)\ge\kappa/160\}`$, $`i=1,2,\dots`$, are independent, so almost surely infinitely many of them occur. Suppose that this is the case, and that $`\Lambda`$ has (S). Let $`\delta`$ and $`\Phi`$ be as in Fact 1 for $`c=\kappa/400`$. For large $`i`$ we have $`\delta_i\le\delta`$ and $`I_i\cap\Phi=\emptyset`$, so $`N_{\delta_i}(\Lambda\cap I_i)\le N_\delta(\Lambda\cap I_i)\le\kappa/400`$. This is a contradiction. $`\square`$

**4.4 Proof of (a), if $`p_n\le C_0n^{-\alpha}`$.** Again let $`\alpha\in(0,1]`$ and $`C_0\ge1`$, and let $`P_n\le C(1+\log n)`$ for all $`n\ge1`$ with some $`C>0`$. Fix an integer $`r\ge4C/\alpha`$. Give to each $`n\ge1`$ one of $`r`$ colours, uniformly at random, independently of each other and of $`\Lambda`$, and let $`\Lambda_c`$ be the set of the elements of $`\Lambda`$ with the colour $`c`$. So $`\Lambda_c`$ contains the numbers $`n`$ independently with the probabilities $`p_n/r`$. For $`M\ge1`$ let $`E_M`$ be the event that $`\Lambda_c\cap(M,\infty)`$ is not quasi-independent, that is, that there are $`l\ge1`$, elements $`n_1<\dots<n_l`$ of $`\Lambda_c\cap(M,\infty)`$ and signs $`\sigma_j=\pm1`$ with $`\sum_j\sigma_jn_j=0`$. Then $`l\ge3`$, because the $`n_j`$ are positive and different. We may assume $`\sigma_l=1`$. Then $`n_l`$ is determined by $`n_1,\dots,n_{l-1}`$ and the other $`l-1`$ signs, and $`p_{n_l}\le C_0n_l^{-\alpha}\le C_0n_{l-1}^{-\alpha}`$. We sum over $`n_1<\dots<n_{l-2}<n:=n_{l-1}`$ and use that the sum of $`p_{n_1}\cdots p_{n_{l-2}}`$ over $`n_1<\dots<n_{l-2}<n`$ is at most $`P_n^{l-2}/(l-2)!`$:
```math
P(E_M)\le\sum_{n>M}\frac{p_n}r\cdot\frac{C_0n^{-\alpha}}r\sum_{l\ge3}2^{l-1}\frac{(P_n/r)^{l-2}}{(l-2)!}\le\frac{2C_0}{r^2}\sum_{n>M}p_nn^{-\alpha}e^{2P_n/r}\le\frac{4C_0}{r^2}\sum_{n>M}p_nn^{-\alpha/2},
```
because $`2P_n/r\le\frac\alpha2(1+\log n)`$ and $`e^{\alpha/2}\le2`$. The last sum tends to $`0`$ for $`M\to\infty`$, since
```math
\sum_{2^j\le n<2^{j+1}}p_nn^{-\alpha/2}\le2^{-j\alpha/2}P_{2^{j+1}}\le2^{-j\alpha/2}C(2+j)\qquad(j\ge0).
```
The events $`E_M`$ decrease when $`M`$ increases; so almost surely one of them does not occur. This holds for each of the $`r`$ colours. Hence almost surely $`\Lambda`$ is the union of a finite set and of $`r`$ quasi-independent sets. Quasi-independent sets are Sidon sets (for instance by Theorem B of `NOTE-SETS-WITH-PROPERTY-S.md` with $`r=1`$), and a finite union of Sidon sets is a Sidon set (Drury's theorem). $`\square`$

**4.5 Nonincreasing $`p_n`$.** Let $`(p_n)`$ be nonincreasing. *(a)* If $`P_n\le C(1+\log n)`$ for all $`n`$, then $`np_n\le P_n`$, so $`p_n\le C(1+\log n)/n\le C_0n^{-1/2}`$ with some $`C_0`$, and 4.4 applies. *(b)* Let $`P_n/\log n`$ be unbounded, $`p'_n=\min(p_n,n^{-1/2})`$ and $`P'_n=\sum_{m\le n}p'_m`$. Delete each $`n\in\Lambda`$ with probability $`1-p'_n/p_n`$ (only $`n`$ with $`p_n>0`$ occur in $`\Lambda`$), independently of each other and of $`\Lambda`$. The remaining set $`\Lambda'\subset\Lambda`$ contains the numbers $`n`$ independently with the probabilities $`p'_n`$. Here $`P'_n/\log n`$ is unbounded, too: if $`p_n\ge n^{-1/2}`$ for infinitely many $`n`$, then for these $`n`$ we have $`p'_m\ge n^{-1/2}`$ for all $`m\le n`$, so $`P'_n\ge n^{1/2}`$; otherwise $`p'_n=p_n`$ for all large $`n`$. By 4.3 almost surely $`\Lambda'`$ does not have (S). Then $`\Lambda`$ does not have (S) either, since (S) passes to subsets. $`\square`$

(In Theorem 3 "almost surely" means: outside of an event of probability $`0`$. We do not discuss whether the set of all $`\Lambda`$ which have (S), or which are Sidon sets, is measurable. In 4.3 the events depend on $`\Lambda`$ only. In 4.4 and 4.5 a statement about $`\Lambda`$ was shown to hold outside of a null set of the product of two probability spaces, the one of $`\Lambda`$ and the one of the additional random choices (colours, deletions). By Fubini's theorem almost every section of this null set is a null set; so the statement holds for almost every $`\Lambda`$.)

## 5. What this does and does not settle

* Theorem 2 is a necessary condition for (S) in every compact abelian group, also in the circle group. It does not answer the question of Pigno and Saeki, neither for $`ℤ`$ nor for any other group of unbounded exponent. By the theorems of Rider and Pisier a set with (S) which is not a Sidon set would have to contain, for every $`K\ge1`$, finite nonempty sets $`A\not\ni0`$ with $`|A|\ge Kd(A)`$; all of them satisfy $`|A|\le C_6d(A)^2`$, where $`C_6`$ depends only on $`\Lambda`$ (Section 2 of `NOTE-SHORT-RELATIONS-AND-RANDOM-SETS-2.md`); and for every $`\eta`$, if $`K\ge K(\Lambda,\eta)`$ (the number from the corollary in the same section), at least half of each such $`A`$ would be covered by disjoint relations of length at most $`\eta d(A)/\log(|A|/d(A))`$. The content is the small factor $`\eta`$: with an absolute constant $`C`$ in place of $`\eta`$ this is true for every set $`\Lambda`$. I know no set with (S) for which Theorem 2 is not vacuous for large $`K`$: a Sidon set contains no such $`A`$ if $`K`$ is large, and no set with (S) is known to me which is not a Sidon set.
* In groups of bounded exponent such sets $`A`$ do not occur if $`K`$ is large, because there (S) implies that $`\Lambda`$ is a Sidon set (`NOTE-BOUNDED-EXPONENT.md`, Theorem 1). In that proof the sets $`A`$ with small $`ℱ_A`$ are excluded, although they may have many short relations (Theorem 2 there). The other sets lead to a finite subgroup $`V`$ and to many cosets $`x_i+V`$ which contain many elements of $`\Lambda`$ each, where the $`x_i`$ form a set that is quasi-independent modulo $`V`$ (Theorem 3 there), and this is excluded by Theorem E of `NOTE-LAYERED-SETS.md`. Theorem E holds in every group. What is missing in general groups is the exclusion of all sets $`A`$ with small $`ℱ_A`$, and the passage from the other sets to a subgroup (or a substitute for it) with many independent cosets. (Added on 31 December 2026: in all groups the sets $`A`$ with small $`ℱ_A`$ are excluded now, see `NOTE-FIRST-PART-IN-ALL-GROUPS.md`, and for torsion-free groups, for example for $`ℤ`$, also Theorem B in `NOTE-SUMSETS-AND-THE-FIRST-PART.md` and `NOTE-QUESTION-Q.md`; only the second point is still missing.)
* By Theorem 3 the random sets considered there almost surely give no counterexample in $`ℤ`$.
* *The obstacle in the case of few relations.* Let $`N\ge2`$, let $`\Gamma`$ have exponent dividing $`N`$, let $`\delta\in(0,1)`$, let $`A\subset\Gamma\setminus\{0\}`$ be finite and nonempty, $`\kappa\in(0,1]`$, $`d=\log|\langle A\rangle|`$ and $`K=|A|/d`$. Then $`ℱ_A(3\kappa^2/K)\le\beta d`$ with a certain $`\beta=\beta(\kappa,\delta,N)>0`$ implies $`N_\delta(A)\ge\kappa/16`$ (`NOTE-BOUNDED-EXPONENT.md`, Theorem 2). In Theorem 1 above there must be no relation of length $`\le2k`$ at all, with $`k`$ as in (1.1). The estimate (2.1) needs no hypothesis on relations: in every group the words with more than $`k`$ letters contribute little, for these $`k`$. What is not controlled are the characters which are represented by many words with at most $`k`$ letters. With respect to the measure $`R\,dx/Z`$ of Section 2 they can have large coefficients. The rest of this paragraph is heuristic. There may be many such characters, but they are generated by few, by about $`C(\delta)k`$ of them. If the group has exponent $`N`$, one can fix the values of all these characters at a cost of about $`C(\delta)k\log N`$ in the entropy. In general groups one has to know $`n`$ characters up to an error of the order $`1/n`$ in order to know all their sums with coefficients in $`\{-1,0,1\}`$ up to a small error; then the cost is of the order $`n\log n`$ in place of $`n`$, and this is too much. (Added on 31 December 2026: in all groups this obstacle is overcome by another argument, without the factor $`\log n`$; see `NOTE-FIRST-PART-IN-ALL-GROUPS.md`, and for torsion-free groups also `NOTE-SUMSETS-AND-THE-FIRST-PART.md`, Theorem B, and `NOTE-QUESTION-Q.md`.)

## 6. Sources, and what is due to others

**Fact 1** is Bourgain's lemma in the form of Lemma 1 of `NOTE-SETS-WITH-PROPERTY-S.md`; the sources are given there. **Bonami's inequality** (hypercontractivity on the discrete cube) is due to A. Bonami, *Étude des coefficients de Fourier des fonctions de* $`L^p(G)`$, Ann. Inst. Fourier 20, no. 2 (1970), 335–402 (of this paper I read only the abstract, on numdam.org); the proof in 2.2 is the well-known induction. For the theorems of Rider and Drury see the sources of `NOTE-SETS-WITH-PROPERTY-S.md`. The theorem of Pisier is in G. Pisier, *De nouvelles caractérisations des ensembles de Sidon*, Adv. Math., Suppl. Stud. 7B (1981), 685–726, and *Arithmetic characterizations of Sidon sets*, Bull. Amer. Math. Soc. 8 (1983), 87–89; see Section 11 of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`.

**Random sets of integers: what is known.** In the following results the integers $`n`$ are selected independently with probabilities $`p_n`$.

* *Nonincreasing $`p_n`$ with $`P_n=O(\log n)`$, and $`p_n=O(1/n)`$.* Then $`\Lambda`$ is almost surely a Sidon set. For $`p_n=O(1/n)`$ (without monotonicity) this is Theorem 1 of J.-P. Kahane and Y. Katznelson, *Entiers aléatoires, ensembles de Sidon, densité dans le groupe de Bohr et ensembles d'analyticité* (arXiv:0705.4261v1, 29 May 2007; C. R. Acad. Sci. Paris, Sér. I 345 (2007), 21–24, doi:10.1016/j.crma.2007.06.001; read in the arXiv version, which gives sketches of proofs; the detailed paper, *Entiers aléatoires et analyse harmonique*, J. Anal. Math. 105 (2008), 363–378, was not read). They write $`\Lambda`$ as a finite union of quasi-independent sets and show also that $`\Lambda`$ is almost surely not dense in the Bohr group. D. Li, H. Queffélec and L. Rodríguez-Piazza, *Some new thin sets of integers in harmonic analysis* (arXiv:0912.4214v1, 21 December 2009; J. Anal. Math. 86 (2002), 105–138), Remark 2 in Section 2, give a proof by a count of relations and Pisier's criterion. They attribute the result to Y. Katznelson and P. Malliavin (C. R. Acad. Sci. Paris 262 (1966), 490–492; not read); according to Kahane and Katznelson the random sets in that paper belong to another class. After this remark Li, Queffélec and Rodríguez-Piazza state a dichotomy for decreasing $`p_n`$: almost surely $`\Lambda`$ is a Sidon set if $`np_n`$ is bounded, and almost surely it is uniformly distributed, and the space of the continuous functions with spectrum in $`\Lambda`$ contains $`c_0`$, if $`np_n`$ is not bounded. The second alternative has to be read with their standing assumption $`np_n\to\infty`$: in the first example after Theorem 3 $`np_n`$ is not bounded, but $`\Lambda`$ is almost surely a Sidon set. For another model of random sets Y. Katznelson had proved before that almost surely $`\Lambda`$ is a Sidon set or almost surely it is dense in the Bohr group (*Suites aléatoires d'entiers*, Lecture Notes in Math. 336, Springer 1973, 148–152; not read, quoted there). For nonincreasing $`p_n`$ with $`P_n=O(\log n)`$ part (a) of Theorem 3 is Theorem 5.12 of A. Fan, H. Queffélec and M. Queffélec, *Old and new results on the Furstenberg sets* (arXiv:2303.06850v1, 13 March 2023; in: Recent Developments in Fractals and Related Fields, Trends in Mathematics, Birkhäuser 2025, 181–217, doi:10.1007/978-3-031-80453-3_7; read in the arXiv version), with a similar method; the first example after Theorem 3 is essentially in the remark after that theorem. For another model ($`O(\log n_j)`$ random points in progressions of length $`n_j`$) K. J. Harrison and L. T. Ramsey, *On partitioning Sidon sets with quasi-independent sets*, Colloq. Math. 69, no. 1 (1996), 117–131, doi:10.4064/cm-69-1-117-131, Theorem 1, prove that the random set is almost surely a finite union of quasi-independent sets. So part (a) of Theorem 3 is known for nonincreasing $`p_n`$. For $`p_n\le C_0n^{-\alpha}`$ without monotonicity it is a routine variant with the same ideas.
* *Larger $`p_n`$.* If $`P_n/\log n`$ is unbounded, then $`\Lambda`$ is almost surely not a Sidon set, because a Sidon set has only $`O(\log n)`$ elements in $`[1,n]`$, while by Chebyshev's inequality almost surely $`|\Lambda\cap[1,n]|\ge\frac12P_n`$ for infinitely many $`n`$ of a sequence with $`P_n/\log n\to\infty`$ (Kahane and Katznelson use this argument for $`np_n\to\infty`$). If $`np_n\to\infty`$, then $`\Lambda`$ is almost surely a set of analyticity and dense in the Bohr group (Kahane and Katznelson, Theorem 2). If $`(p_n)`$ is decreasing and $`P_n/\log n\to\infty`$, then $`\Lambda`$ is almost surely uniformly distributed (J. Bourgain, Israel J. Math. 61 (1988), 39–72, Proposition 8.2; not read, quoted from Li, Queffélec and Rodríguez-Piazza, Theorem 1.10), and then the space of the continuous functions with spectrum in $`\Lambda`$ contains $`c_0`$ by a theorem of F. Lust-Piquard (quoted there as Theorem 1.9).
* *Random sets which are close to Sidon sets.* For $`p_n=c\,(\log\log n)/n`$ $`(n\ge3)`$ with suitable $`c>0`$, $`\Lambda`$ has with positive probability all of the following properties: it is a $`p`$-Sidon set for every $`p>1`$, a $`\Lambda(q)`$ set for every $`q<\infty`$ and a set of uniform convergence, and it is uniformly distributed (Li, Queffélec and Rodríguez-Piazza, Theorem 2.2 and its proof). Here $`P_n/\log n\to\infty`$, so by Theorem 3 (b) almost surely $`\Lambda`$ does not have (S). Hence there are sets with all these properties which do not have (S). S. Neuwirth, *Two random constructions inside lacunary sets*, Ann. Inst. Fourier 49 (1999), 1853–1867 (read in part), selects random subsets of equidistributed sets which are almost surely $`\Lambda(p)`$ sets for all $`p`$ and still equidistributed (Theorem 5.5). B. S. Kashin and L. A. Tzafriri, *Random sets of uniform convergence*, Math. Notes 54 (1993), 677–687 (not read), study uniform convergence for random spectra.
* *Property (S).* In the papers that I could read I found no statement on $`A(\Lambda)=B_0(\Lambda)`$ for random sets. If $`P_n/(\log n)^2`$ is not bounded, part (b) of Theorem 3 follows from Corollary 3 (b) of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`, for arbitrary $`p_n`$. The case $`P_n=O((\log n)^2)`$ is new as far as I know.

**What comes from earlier texts of this collection, and what is new.** The earlier notes on this question in this collection and the audit reports on them were also written by AI agents. For vector spaces over $`𝔽_2`$ random sets had been considered in these reports: with normalised products $`\prod(1+\theta\varepsilon_\gamma\gamma)`$ as test measures (`AUDIT-TILDE-PROBLEM-B.md`, Section 7, item 3, with a short second moment computation for each single coefficient and for the property $`A(\Lambda)=\tilde A(\Lambda)`$; `AUDIT-TILDE-PROBLEM-A.md`, Section 5.1, numerically), and with Gibbs measures $`e^{\beta p}/Z`$ (`AUDIT-TILDE-PROBLEM-C.md`, Section 5, with a sketch of a moment computation and the remark that random sets give no counterexample; `AUDIT-TILDE-PROBLEM-B.md`, Section 7, numerically). A bound for the sum over all characters of the fourth powers of the coefficients of a random density, in terms of the exponential integral of $`A`$, is in `NOTE-BOUNDED-EXPONENT.md`, Section 2.5, for Gibbs measures. New here, as far as I know, are the following points: the restriction to words with more than $`k`$ letters, which gives the factor $`e^{-4k}`$ in (2.1); the use of Steinhaus variables, which makes the estimate independent of the group; Theorem 1; Theorem 2, which is due to the first auditor of this note; part (b) of Theorem 3 in the range $`P_n=O((\log n)^2)`$. Lemma 3.1 is also due to the first auditor; it is elementary, and no search for it was made. The statement on all sets after Theorem 2 is a form of the pigeonhole principle, and nothing new is claimed for it.

There are no computations in the proofs.
