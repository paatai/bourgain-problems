*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-TILDE-PROBLEM.md`, the complete text. Its verdict is VALID WITH MINOR FIXES: every theorem, lemma and proof is VALID, there is no gap. The findings F1 to F6 are corrected in the published version; for the last sentence of Section 7 (F1) the text of report C (F3) is used. sha256 of the original report: 6ec15d327826ab8599370e45ef0dc550e90282336cb42e02c6d87d6ada8cb54d.*

# Audit A of `NOTE-TILDE-PROBLEM.md` (complete note)

**Object.** The audited version, 35872 bytes, sha256 bfb2d199b7c8d0cd9028d49e9c59ebc52d0b54658ba0d4284d8aadadab821f98 (checked before reading).

**Independence.** I read no other report on this text and no other material of its author. Before this audit I had audited a part of the first note [N]. Nothing is taken over from there without a proof.

**Result.** I found no error in any proof. Theorems 1, 2 and 3 are proved as stated. The corrections concern the text around the proofs: one remark on further work is empty as it stands (F1), and two statements on credit and history are incomplete or not supported by the sources (F2, F3). The other findings are cosmetic.

## 1. Verdicts

| Item | Verdict | Findings |
|---|---|---|
| Section 1: definitions, remark on $`\tilde A(\Lambda)`$ | VALID | F4, cosmetic |
| Lemma 1, for (S) and for (T) | VALID | second proof in 4.1 |
| Proposition 2 | VALID | second proofs of Steps 1 and 3 in 4.3 |
| Theorem 2 | VALID | |
| Lemma 3, and adding finitely many elements | VALID | credit: F2 |
| Theorem 1 | VALID | second proof in 4.2; remark after the proof: F1 |
| Theorem 3 | VALID | |
| Theorem R | VALID | |
| Section 7 | VALID WITH MINOR FIXES | F1, F3 |
| Section 9 | VALID WITH MINOR FIXES | F2, F3, F5 |
| **The note as a whole** | **VALID WITH MINOR FIXES** | |

There is no gap. No estimate, constant or logical step of a proof has to be changed.

## 2. Findings

**F1 (minor). Section 7, last sentence, and two related sentences: the condition already contains what it should give.**

*Place.* "By Proposition 2 this loss can be avoided if there is a probability measure $`\kappa`$ with $`|\hat\kappa|\ge\frac12`$ on a large part of $`\Lambda\cap W`$ and with only $`O(m)`$ coefficients larger than $`\delta`$."

*What is wrong.* Let $`A'`$ be that part of $`\Lambda\cap W`$. We may take $`\delta<\frac12`$. Then $`A'\subset\{|\hat\kappa|>\delta\}`$, so $`|A'|=O(m)`$ at once, without Proposition 2. The sentence is true but empty. The same slip occurs twice more. Section 7 says "If $`S`$ has $`O(m)`$ elements, as in the proof of Theorem 1", and the remark after that proof says "in the subspace $`W`$ these are only $`O(m)`$ characters". In the proof the bound is $`|S|\le|\Psi|((p^2+p+1)Dm+|\Phi|+1)`$. This is $`O(Dm)`$, and $`D`$ is not bounded at that point. If $`0\in\Psi`$, then $`S\supset-A`$ and $`|S|>Dm`$. The proof works because $`D`$ enters only through a logarithm.

*How serious.* No theorem is affected. It should be corrected, because the sentence is offered as a direction for further work.

*Corrected text, remark in Section 5:* "in the subspace $`W`$ these are only $`O(Dm)`$ characters, with a constant that does not depend on $`D`$; so $`D`$ enters the right side of the last inequality only through a logarithm."

*Corrected text, Section 7:* "If $`|S|\le C|\Lambda\cap W|`$ with a constant $`C`$ independent of $`W`$, as in the proof of Theorem 1, the logarithm of the number of these functions is $`O(m\log(2+|\Lambda\cap W|/m))`$, and this gives $`|\Lambda\cap W|=O(m)`$." The last sentence should read: "By Proposition 2 this loss can be avoided if there is a probability measure $`\kappa`$ with $`|\hat\kappa|\ge\frac12`$ on a fixed proportion of $`\Lambda\cap W`$ and with only $`O(|\Lambda\cap W|)`$ coefficients larger than $`\delta`$; I do not know such measures for general $`\Lambda`$."

*Proof of the corrected statement.* Let $`n=|\Lambda\cap W|`$, $`y=n/m`$, $`|A'|\ge\eta n`$, $`A=A'\setminus(\Phi\cup\{0\})`$, $`S=\{\chi\in W\setminus\{0\}:|\hat\kappa(\chi)|>\delta\}`$ and $`|S|\le C_1n`$. As in Section 6, (3.1) holds, and $`m\le k\le C_\delta m`$. So $`\eta y\le|\Phi|+1+2C_\delta\log(e(1+4C_1y))`$, and $`y`$ is bounded.

**F2 (minor, credit). Section 5, sentence after Lemma 3, and Section 9, item on Bourgain's Theorem 4.**

*What is wrong.* Lemma 3 is presented only as a special case of a theorem of Pisier. Over $`𝔽_p`$ it is older. By the Rado–Horn theorem the hypothesis with an integer $`D`$ says exactly that $`\Lambda`$ is a union of $`D`$ linearly independent sets. Such sets are Sidon sets, and finite unions of Sidon sets are Sidon sets (Drury 1970). The fact that conversely every Sidon set in $`\Gamma`$ is a finite union of independent sets is due to M.-P. Malliavin-Brameret and P. Malliavin (C. R. Acad. Sci. Paris 264 (1967), 192–193). Two sources that the note itself quotes say so: Bourgain's preprint, Proposition 2 (and the text after Theorem 4 for Drury), and Graham–McGehee, Chapter 13, "Characterizing Sidon sets in certain groups". I read these two places, not the papers of 1967 and 1970.

*Corrected text after Lemma 3:* "Over $`𝔽_p`$ this is known: by the Rado–Horn theorem $`\Lambda`$ is a union of at most $`\lceil D\rceil`$ independent sets, and finite unions of Sidon sets are Sidon sets (Drury). Conversely every Sidon set in $`\Gamma`$ is a finite union of independent sets (Malliavin-Brameret and Malliavin 1967). For general groups the corresponding theorem is due to Pisier (see Section 9). Here is a short proof with the help of Rider's theorem."

**F3 (minor, history). Section 7: "the group $`ℤ`$, for which the problem was stated originally".**

*What is wrong.* The sources do not support this. The earliest statement of the problem that I could read is in the introduction of Blei's paper of 1974 (received 1972), and it is for every discrete abelian group $`\Gamma`$: "A natural question, the answer to which is still not known, is the following: Can we have a non-Sidon set $`E\subset\Gamma`$, and $`A(E)=\tilde A(E)`$?" The book of Graham and McGehee is from 1979.

*Corrected text:* "This includes the group $`ℤ`$, for which the problem is stated in the book of Graham and McGehee. Blei (1974) states it for all discrete abelian groups." In Section 9 add to the item on Blei: "In the introduction the question is asked for every discrete abelian group, with the definition of $`\tilde A(E)`$ used here."

**F4 (cosmetic). Section 1, remark, second half.** The infimum in the quotient norm need not be attained, so $`\|f_n\|_1\le M`$ needs a word. Corrected text: "Conversely, let $`\varphi_n\to\varphi`$ uniformly on $`\Lambda`$ with $`\|\varphi_n\|_{A(\Lambda)}<M`$ for all $`n`$, and choose $`f_n\in L^1(G)`$ with $`\hat f_n|_\Lambda=\varphi_n`$ and $`\|f_n\|_1<M`$."

**F5 (cosmetic). Section 9, two items.** (i) Hartman's review states the estimate for finite subsets "of sufficiently large cardinality", and adds that according to the author the proof works also for $`G=𝕋`$. Add both. (ii) Bourgain's Lemma 6 has a finite partition of $`\Lambda`$ where Lemma 1 has a finite exceptional set $`\Phi`$. Add this difference.

**F6 (cosmetic). Title.** "Quadratic growth" can be read as a statement that the growth is quadratic. Better: "at most quadratic growth".

Remarks that need no action:

* $`c_0`$ is a number and, with an argument, a space; $`\kappa`$ is a measure in Sections 3 and 6 and a number in Section 8; $`p`$ is a prime and a polynomial. I found no place where this leads to an error.
* Step 1 of Proposition 2 also holds with $`c_0`$ and $`c_0/\delta`$ in place of $`2c_0`$ and $`2c_0/\delta`$ (see 4.3).
* Lemma 1 applies the hypothesis to one positive measure only.

## 3. Line by line

### 3.1 Section 1

* (T) is the property of the literature. Blei defines $`\tilde A(E)=c(E)\cap B(E)`$, where $`c(E)`$ is the space of functions on $`E`$ that vanish at infinity and $`B(E)=M(G)^\wedge|_E`$. Katznelson and McGehee (Indiana Univ. Math. J. 21 (1971), 419–436) define the corresponding algebra for compact subsets of $`ℝ`$ by uniform limits of bounded sequences. The remark proves that both definitions agree.
* First half of the remark: $`\{\varphi\ne0\}`$ is a countable union of finite sets, so sequences suffice. $`|\hat k_n|\le1`$ gives $`|\varphi_n|\le|\varphi|`$, and off the finite set $`\{|\varphi|\ge\varepsilon\}`$ the difference is at most $`2\varepsilon`$.
* Second half: a bounded sequence in $`M(G)=C(G)^*`$ has a weak* cluster point by compactness. Metrizability is not needed. $`c_0(\Lambda)`$ is closed under uniform limits. Quotient norm: F4.
* "Sidon set" has one meaning throughout, and $`0\in\Lambda`$ is allowed. Only Lemma 3 and Theorem R exclude $`0`$, and they say so. In the proof of Theorem 1 the element $`0`$ is put back as one of finitely many elements.
* Sidon sets have (T): the adjoint is computed correctly, and a map whose adjoint is bounded below is onto.
* The comparison after Theorem 2 is right: $`|A|\le|\Lambda\cap\mathrm{span}\,A|\le C\log p\cdot\dim\mathrm{span}\,A`$, so Lemma 3 applies with $`D=\max(1,C\log p)`$.

### 3.2 Lemma 1

* **Negation.** It is exact: for every triple $`(\delta,\Phi,\Psi)`$ there are $`F`$, $`p`$, $`\nu`$, and $`\nu`$ is small on $`(R+\Psi)\setminus\{0\}`$ and nowhere else. $`c<1`$, because $`|\int p\,d\nu|\le\|p\|_\infty`$. Passing to $`\nu*k`$ keeps all bounds, since $`|\hat k|\le1`$.
* **Order of choices.** $`\delta_{J+1},\Phi_{J+1},\Psi_{J+1}`$ depend only on $`G_J`$ and $`p_1,\dots,p_J`$. Then come $`F_{J+1},p,g`$, and $`t`$ comes last. $`|\hat g_t|`$, $`\|\hat p_t\|_{\ell^1}`$ and $`F_{J+1}`$ do not depend on $`t`$. Nothing is used before it is chosen. $`m_0=1`$ covers $`J=0`$.
* **Choice of $`t`$.** The mean over $`t`$ is the real number $`\int G_J\cdot\int pg>c\int G_J`$.
* **Difference formula.** The term $`\psi=\chi`$ gives $`\hat G_J(\chi)`$, because $`\hat g_t(0)=1`$; it is $`0`$ if $`\chi\notin\mathrm{spec}\,G_J`$. For $`\chi\in R`$ and $`\psi\in\mathrm{spec}\,G_J`$, $`\psi\ne\chi`$, we have $`\chi-\psi\in(R+\Psi_{J+1})\setminus\{0\}`$. For $`\chi\notin R`$ nothing is claimed, and there the bound is false in general (Section 5.3, test 1).
* **Convergence.** The changes on $`R`$ add up to at most $`c/8`$. $`0\in R`$ gives the mass in $`[\frac78,\frac98]`$. The limit on $`R`$ is a uniform limit of finitely supported functions, so it is in $`c_0(R)`$. Every weak* cluster point has these coefficients on $`R`$.
* **Signs.** $`\int p_jG_J=\sum\hat p_j(\gamma)\hat G_J(-\gamma)`$ and $`-F_j\subset-\Lambda\subset R`$. The transform of $`\tilde\mu`$ on $`\Lambda`$ is $`\hat\mu`$ on $`-\Lambda`$. (T) needs exactly $`\hat{\tilde\mu}|_\Lambda\in c_0(\Lambda)`$, so nothing is needed about $`\hat\mu`$ outside $`R`$.
* **Contradiction.** The later changes of $`\int p_jG_J`$ are at most $`\sum_{J\ge j}c2^{-J-4}\le c/16`$, so $`|\int p_j\,d\mu|>c/4`$ for all $`j`$. One $`f`$ serves on all of $`\Lambda`$, and the disjointness of the $`F_j`$ gives $`|\int p_j\,d\mu|<c/8`$ for large $`j`$.

### 3.3 Proposition 2

* **No hidden dependence.** $`c_0=e^{-2}/(3\sqrt2)=0.0319`$ is absolute. The order is: $`c=c_0`$, then $`\delta,\Phi,\Psi`$ from Lemma 1, then $`W`$, then $`k`$.
* **Lifting to $`G`$.** A character $`\chi\notin W`$ is nontrivial on $`W^\perp`$, so its integral over every coset is $`0`$. The coefficients outside $`W`$ are really $`0`$.
* **Step 1.** Sion's theorem applies: $`\Delta`$ is compact and convex, $`L`$ is affine and continuous in $`\sigma`$, convex and continuous in $`a`$. If $`|\hat\sigma(\chi)|>\delta`$ for some $`\chi\in S`$, a large multiple $`a_\chi`$ of $`\overline{\hat\sigma(\chi)}`$ gives $`-\infty`$. Otherwise the infimum is $`L(\sigma,0)\le c_0`$. The value of the game is finite, since the uniform measure is admissible ($`0\notin S`$). The mean values of $`Tp`$ ($`0\notin A`$) and of $`g_a`$ ($`0\notin S`$) vanish, so $`\lambda\ge0`$. Both assertions follow.
* **Step 2.** The number of multisets of size $`k`$ from $`4|S|+1`$ elements is $`\binom{4|S|+k}k`$. The four parts of $`a_\chi`$ add up to at most $`\sqrt2|a_\chi|`$, so $`\beta=2\sqrt2c_0/\delta`$ suffices. Hoeffding with $`k`$ intervals of length $`2\beta/k`$ and deviation $`c_0/\sqrt2`$ gives the exponent $`kc_0^2/(4\beta^2)=k\delta^2/32`$. There are $`N`$ points, two parts and two signs: $`4Ne^{-k\delta^2/32}<1`$ by the choice of $`k`$. All functions in $`𝒢`$ have mean $`0`$.
* **Step 3.** $`T`$ multiplies the coordinate of $`\gamma`$ by $`\hat\kappa(-\gamma)`$. Its real determinant is $`\prod|\hat\kappa(-\gamma)|^2\ge4^{-n}`$. The four functions $`p,ip,-p,-ip`$ give $`Tℬ\subset\bigcup K(g_0,\dots,g_3)`$, with at most $`|𝒢|^4`$ sets. $`K_0\subset e^{-2}ℬ`$ in real dimension $`2n`$ gives $`e^{-4n}`$. $`\tau_y`$ is orthogonal on $`ℝ^{2n}`$. $`\overline K\subset K_0`$, because the average of the translates of $`g_j`$ is its mean $`0`$. Brunn–Minkowski for $`N`$ nonempty compact convex sets follows from two sets by induction. The end is $`(4-\log4)n\le4\log|𝒢|`$ with $`4-\log4=2.61\ldots>2`$.
* The cases $`A=\emptyset`$ and $`S=\emptyset`$ do no harm.

### 3.4 Theorems 2 and 1

* **Theorem 2.** $`S=W\setminus\{0\}`$, so the lifted measure is small on $`\Gamma\setminus\{0\}`$. The bound for $`k`$ and the last step are right. $`C`$ depends only on $`\delta`$ and $`|\Phi|`$.
* **Minimal $`W`$ and (5.1).** Dimensions are natural numbers, so $`W`$ exists. $`D\ge p-1`$ excludes dimension $`1`$, and $`0\notin\Lambda'`$ excludes dimension $`0`$. So $`m\ge2`$, and $`p^{m-1}-1>0`$.
* **(a).** A nonzero $`v`$ lies in $`U`$ with probability $`(p^{m-1}-1)/(p^M-1)`$. This is right for $`\psi\in W`$ ($`M=m`$) and for $`\psi\notin W`$ ($`M=m+1`$). $`\frac{p^{m+1}-1}{p^{m-1}-1}=p^2+\frac{p^2-1}{p^{m-1}-1}\le p^2+p+1`$.
* **(b).** If $`-\lambda+\psi\in W`$, then $`\lambda\in\psi+W`$. For each $`\psi`$ the elements come from $`\Lambda'\cap V_\psi`$, from $`\Phi`$, and from $`0`$. The "$`+1`$" covers both $`0\in R`$ and a possible $`0\in\Lambda`$, since both give the element $`\psi`$.
* **(c).** A character in $`(R+\Psi)\setminus\{0\}`$ is in $`S`$ or outside $`W`$. $`A\subset\Lambda\setminus\Phi`$, so Lemma 1 applies to all of $`C_A`$. $`m\le k\le C_p\delta^{-2}m`$ is right, because $`32\log2>1`$ and $`m\ge1`$.
* **$`D_0`$.** After division by $`m`$ the inequality contains only $`D,p,\delta,|\Phi|,|\Psi|`$. So $`D_0`$ does not depend on $`W`$ or $`A_0`$. The contradiction holds for every $`A_0`$, so $`|A|\le D_0\dim\mathrm{span}\,A`$ for all finite nonempty $`A\subset\Lambda'`$, and $`D_0\ge p-1\ge1`$ as Lemma 3 requires.
* **Size of $`\Gamma`$.** Only finite-dimensional subspaces occur, and Lemma 1 needs no countability. (T) is never applied to a subset of $`\Lambda`$.

### 3.5 Lemma 3 and Theorem R

* **Greedy basis.** For each $`s`$ the set $`E\cap A_s`$ is a basis of $`\mathrm{span}\,A_s`$. Integration over $`s`$ gives $`\sum_E|c_g|\ge\frac1D\sum_A|c_g|`$.
* **Simultaneous choice.** $`E`$ is independent, so $`x\mapsto(g(x))_{g\in E}`$ maps $`G`$ onto $`U_p^E`$. All maxima $`m(\omega_gc_g)`$ are attained at one $`x`$.
* **Mean of $`m(\omega z)`$.** It is $`|z|\sin(\pi/p)/(\pi/p)`$. For $`p=2`$ this is $`\frac2\pi|z|`$, for odd $`p`$ it is larger.
* **Use of Theorem R.** The $`\omega_g`$ with $`g\notin E`$ are removed by Jensen's inequality. $`\kappa=2/(\pi D)\le1`$ gives $`4(\pi D/2)^4`$.
* **$`L_0`$ and $`L`$.** By (8.1) the functional is dominated by the norm $`|||\cdot|||`$. $`t\mapsto F\circ\tau_t`$ is continuous, so the average exists. $`F_g\circ\tau_t=F_g`$ is right.
* **(8.2).** Composition with $`\tau_t`$ gives the factor $`(\chi-\sum m_gg)(t)`$. The $`\ell^2`$ bound follows from the bound by $`|||\cdot|||`$.
* **Kernel.** $`k_b(m)=\frac12\tau^{|m|}b^m(1-i\cdot i^{\sum m_g})`$. So $`k_b(e_g)=\tau b_g`$ and $`k_b(-e_g)=0`$.
* **$`g=-g'`$.** If $`|m|=1`$ and $`\sum m_{g'}g'=g`$, then $`m=e_g`$ or $`m=-e_{-g}`$. Over $`𝔽_2`$ the second case is $`m=-e_g`$, where $`\varphi_g(-e_g)`$ need not vanish. The kernel is $`0`$ there, so the case is treated correctly.
* **Final estimate.** $`\tau=\kappa^2/2\le\frac12`$ gives $`\tau\kappa^2-\tau^2=\kappa^4/4`$.

### 3.6 Theorem 3

* $`\hat\kappa(\chi)=\rho^{|Q|}`$, because $`Q`$ is unique. $`\rho^r\ge1-\frac r{2r}=\frac12`$ by Bernoulli.
* $`\chi\in S`$ means $`|Q|\log(1/\rho)<\log(1/\delta)`$, so $`|Q|<l`$. For non-integral $`l`$ the number of sets with at most $`\lfloor l\rfloor`$ elements is at most $`(M+1)^{\lfloor l\rfloor}\le(M+1)^l`$.
* On $`W\setminus(S\cup\{0\})`$ we have $`0\le\hat\kappa\le\delta`$, so $`|\hat\nu|\le\delta`$ on $`W\setminus\{0\}`$.
* $`1+4|S|\le5(M+1)^l`$, $`M+1\le2M`$ and $`r\log(2M)\ge\log2`$ give the final form. The constant depends only on $`\delta`$ and $`|\Phi|`$, not on $`r`$ or $`B`$.

## 4. Second derivations

### 4.1 Lemma 1 for (T)

In the note the translations are chosen one after another, together with the polynomials. Here all polynomials are chosen first, and then all translations at random.

Let $`\Lambda`$ have (T) and $`R=-\Lambda\cup\{0\}`$. For $`\mu\in M(G)`$ and finite $`\Phi\subset\Lambda`$ let $`t_\Phi(\mu)=\sup\{|\int p\,d\mu|:p\in C_{\Lambda\setminus\Phi},\ \|p\|_\infty\le1\}`$.

**(A) Tail form of (T).** *If $`\gamma\mapsto\int\gamma\,d\mu`$ is in $`c_0(\Lambda)`$, then $`\inf_\Phi t_\Phi(\mu)=0`$.* The reflected measure has the transform $`\gamma\mapsto\int\gamma\,d\mu`$. By (T) there is $`f\in L^1(G)`$ with $`\hat f(\gamma)=\int\gamma\,d\mu`$ on $`\Lambda`$. Let $`\varepsilon>0`$, let $`h`$ be a trigonometric polynomial with $`\|f-h\|_1<\varepsilon`$, and let $`\Phi=\Lambda\cap\mathrm{spec}\,h`$. For $`p\in C_{\Lambda\setminus\Phi}`$ with $`\|p\|_\infty\le1`$ we get $`\int p\,d\mu=\sum\hat p(\gamma)(\hat f-\hat h)(\gamma)=\int(f-h)(x)p(-x)\,dx`$, and this is at most $`\varepsilon`$ in modulus.

**(B) Choice of the polynomials.** Suppose the lemma fails for $`c`$. Then $`c<1`$. Put $`E_0=\{0\}`$ and $`P_0=Q_0=1`$. For $`j\ge1`$ let
```math
\delta_j=\frac{c\,2^{-j-3}}{P_{j-1}Q_{j-1}},\qquad\Phi_j=F_1\cup\dots\cup F_{j-1},\qquad\Psi_j=-E_{j-1}.
```
Since the lemma fails, there are a finite $`F_j\subset\Lambda\setminus\Phi_j`$, $`p_j\in C_{F_j}`$ with $`\|p_j\|_\infty\le1`$, and a trigonometric polynomial $`g_j\ge0`$ with $`\int g_j=1`$, $`|\hat g_j|\le\delta_j`$ on $`(R+\Psi_j)\setminus\{0\}`$ and $`\int p_jg_j\,dx>c`$ (smoothing by $`k`$ and a unimodular factor, as in the note). Put $`E_j=E_{j-1}+\mathrm{spec}\,g_j`$, $`P_j=P_{j-1}\|\hat g_j\|_{\ell^1}`$ and $`Q_j=\max(Q_{j-1},\|\hat p_j\|_{\ell^1})`$. As $`\hat g_j(0)=1`$, $`E_j`$ and $`P_j`$ increase.

**(C) All translations.** For $`t\in G^{ℕ}`$ let $`G^t_J(x)=\prod_{j\le J}g_j(x-t_j)`$, $`G^t_0=1`$. For every $`t`$ we have $`\mathrm{spec}\,G^t_J\subset E_J`$ and $`\|\hat G^t_J\|_{\ell^1}\le P_J`$. For $`\chi\in R`$ and $`\psi\in E_{J-1}`$, $`\psi\ne\chi`$, we have $`\chi-\psi\in(R+\Psi_J)\setminus\{0\}`$. So
```math
|\hat G^t_J(\chi)-\hat G^t_{J-1}(\chi)|\le\delta_JP_{J-1}=\frac{c\,2^{-J-3}}{Q_{J-1}}\qquad(\chi\in R,\ J\ge1,\ t\in G^{ℕ}).\qquad(4.1)
```
The sum over $`J`$ is at most $`c/8`$. Hence for every $`t`$ the coefficients converge uniformly on $`R`$, and $`\int G^t_J\in[\frac78,\frac98]`$. Let $`\mu_t\ge0`$ be a weak* cluster point of the measures $`G^t_J\,dx`$. Its mass is at most $`\frac98`$, and $`\hat\mu_t|_R\in c_0(R)`$. As $`-\Lambda\subset R`$, (A) applies to $`\mu_t`$.

**(D) Mean over $`t`$.** Let $`X_j(t)=\int p_j(x-t_j)\,d\mu_t(x)`$. This involves $`\hat\mu_t`$ only on $`-F_j\subset R`$. So it does not depend on the choice of the cluster point, and it is the uniform limit for $`J\to\infty`$ of the continuous functions $`X_{j,J}(t)=\int p_j(x-t_j)G^t_J(x)\,dx`$. By (4.1) and $`\|\hat p_j\|_{\ell^1}\le Q_{J-1}`$ for $`J>j`$,
```math
|X_j-X_{j,j}|\le\sum_{J>j}c\,2^{-J-3}=c\,2^{-j-3}\le\frac c{16}.
```
Take the Haar probability measure on $`G^{ℕ}`$. The coordinates are independent, so
```math
𝔼 X_{j,j}=\int_G𝔼\bigl[(p_jg_j)(x-t_j)\bigr]\prod_{i< j}𝔼\bigl[g_i(x-t_i)\bigr]dx=\int p_jg_j\,dx>c .
```
Hence $`𝔼|X_j|>\frac{15}{16}c`$. Let $`\Omega_j=\{|X_j|\ge c/4\}`$. As $`|X_j|\le\frac98`$, we get $`\frac{15}{16}c\le\frac c4+\frac98P(\Omega_j)`$, so $`P(\Omega_j)\ge\frac{11}{18}c>\frac c2`$.

**(E) End.** By Fatou's lemma the set of $`t`$ that lie in infinitely many $`\Omega_j`$ has probability at least $`c/2`$. Fix such a $`t`$. The functions $`p_j(\cdot-t_j)`$ are in $`C_{F_j}`$ and have norm at most $`1`$, and the $`F_j`$ are pairwise disjoint. So for every finite $`\Phi\subset\Lambda`$ there is $`j`$ with $`F_j\cap\Phi=\emptyset`$ and $`|X_j(t)|\ge c/4`$. Hence $`t_\Phi(\mu_t)\ge c/4`$ for all finite $`\Phi`$, against (A). $`\square`$

For (S) the same proof works with $`R=\Gamma`$; in (A) one assumes $`\hat\mu\in c_0(\Gamma)`$.

### 4.2 Theorem 1 from Lemma 1 and Proposition 2

No minimal counterexample is used here, and the bound is explicit. Let $`\delta,\Phi,\Psi`$ be as in Lemma 1 for $`R=-\Lambda\cup\{0\}`$ and $`c=c_0`$. Put $`\Lambda'=\Lambda\setminus(\Phi\cup\{0\})`$ and, for $`1\le m\le\dim\Gamma`$,
```math
f(m)=\max\{|\Lambda'\cap U|:\dim U=m\}\le p^m-1 .
```

**(A) One dimension more.** *$`f(m+1)\le(p+1)f(m)`$ for $`m\ge1`$.* Let $`\dim V=m+1`$ and $`|\Lambda'\cap V|=f(m+1)`$. Every nonzero element of $`V`$ lies in the same proportion $`(p^m-1)/(p^{m+1}-1)`$ of all hyperplanes of $`V`$, and each hyperplane contains at most $`f(m)`$ elements of $`\Lambda'`$. So $`f(m+1)\le f(m)\frac{p^{m+1}-1}{p^m-1}`$, and the quotient is $`p+\frac{p-1}{p^m-1}\le p+1`$.

**(B) The set $`S`$.** Let $`\dim W=m`$ and $`n:=|\Lambda'\cap W|=f(m)`$. Let $`A=\Lambda'\cap W`$ and $`S=((R+\Psi)\cap W)\setminus\{0\}`$. An element of $`S`$ is $`\psi-\lambda`$ with $`\psi\in\Psi`$, $`\lambda\in\Lambda\cup\{0\}`$ and $`\lambda\in\psi+W`$. The space $`W+𝔽_p\psi`$ has dimension $`m`$ or $`m+1`$, so it contains at most $`(p+1)n`$ elements of $`\Lambda'`$. As $`\Lambda\cup\{0\}\subset\Lambda'\cup\Phi\cup\{0\}`$,
```math
|S|\le|\Psi|\bigl((p+1)n+|\Phi|+1\bigr).
```

**(C) Proposition 2.** A probability measure $`\sigma`$ on $`H=G/W^\perp`$ with $`|\hat\sigma|\le\delta`$ on $`S`$ has, lifted to $`G`$, coefficients at most $`\delta`$ on $`(R+\Psi)\setminus\{0\}`$, because they vanish outside $`W`$. So (3.1) holds with $`\kappa=\varepsilon_0`$, by Lemma 1. Here $`N=p^m`$. Since $`\log4\le2m\log p`$ and $`1\le1.45\,m\log p`$,
```math
22\,m\le32\,\delta^{-2}m\log2\le k\le32\,\delta^{-2}(m\log p+\log4)+1\le98\,\delta^{-2}m\log p .
```

**(D) The inequality for $`x=n/m`$.** Proposition 2 gives $`n\le2k\log(e(1+4|S|/k))`$. With $`4|S|/k\le\frac2{11}|S|/m`$ we get
```math
x\le\alpha\log(\beta+\gamma x),\qquad\alpha=196\,\delta^{-2}\log p,\quad\beta=e\bigl(1+\tfrac2{11}|\Psi|(|\Phi|+1)\bigr),\quad\gamma=\tfrac{2e}{11}(p+1)|\Psi| .
```
This gives $`x\le D_0:=2\alpha\log(\beta+2\alpha\gamma)`$. For $`x\le2\alpha`$ it is clear, since $`\beta\ge e`$. For $`x>2\alpha`$ we have $`\beta+\gamma x\le(\beta+2\alpha\gamma)\frac x{2\alpha}`$, and $`\log u\le u`$ gives $`x\le\alpha\log(\beta+2\alpha\gamma)+\frac x2`$.

**(E) End.** So $`|\Lambda'\cap W|\le D_0\dim W`$ for all finite-dimensional $`W\ne\{0\}`$, and $`D_0\ge1`$ depends only on $`p,\delta,|\Phi|,|\Psi|`$. For finite nonempty $`A\subset\Lambda'`$ take $`W=\mathrm{span}\,A`$. By Lemma 3 the Sidon constant of $`\Lambda'`$ is at most $`4(\pi D_0/2)^4`$. $`\Lambda`$ has at most $`|\Phi|+1`$ further elements, and each of them changes the constant from $`C`$ to at most $`2C+1`$. $`\square`$

### 4.3 Proposition 2, Steps 1 and 3

I regard these two steps as the critical ones.

**Step 1 by separation, without the minimax theorem.** Let $`p\in C_A`$, $`\|p\|_\infty\le1`$ and $`u=\mathrm{Re}\,Tp`$. Let $`𝒟\subsetℝ^H`$ be the set of all $`w+\mathrm{Re}\,g_a`$ with $`w\le c_0`$ on $`H`$ and $`\sum|a_\chi|\le c_0/\delta`$. It is convex, and it is closed as the sum of a closed and a compact set. *Claim: $`u\in𝒟`$.* Otherwise there is a real measure $`\theta`$ on $`H`$ with $`\int u\,d\theta>\sup_{v\in𝒟}\int v\,d\theta`$. Since $`w`$ can be lowered at any point, $`\theta\ge0`$, and we may take $`\theta`$ to be a probability measure. With $`M=\max_S|\hat\theta|`$ (and $`M=0`$ if $`S=\emptyset`$) this says $`\int u\,d\theta>c_0+\frac{c_0}\delta M`$. If $`M\le\delta`$, then (3.1) gives $`\int u\,d\theta\le c_0`$, a contradiction. If $`M>\delta`$, let $`s=\delta/M`$ and $`\theta'=(1-s)\cdot\text{uniform}+s\theta`$. Since $`0\notin S`$, $`|\hat\theta'|\le\delta`$ on $`S`$. Since $`u`$ has mean $`0`$, (3.1) gives $`s\int u\,d\theta=\int u\,d\theta'\le c_0`$, so $`\int u\,d\theta\le\frac{c_0}\delta M`$, again a contradiction. This gives Step 1 with $`c_0`$ and $`c_0/\delta`$ in place of $`2c_0`$ and $`2c_0/\delta`$.

**Step 3 by concavity.** For $`g=(g_0,\dots,g_3)`$ let $`V(g)=(\mathrm{vol}\,K(g))^{1/(2n)}`$. Clearly $`(1-s)K(g)+sK(g')\subset K((1-s)g+sg')`$. By Brunn–Minkowski $`V`$ is concave on the convex set of all $`g`$ with $`K(g)\neq\emptyset`$. Also $`V(\tau_yg)=V(g)`$, because $`K(\tau_yg)=\tau_yK(g)`$ and $`\tau_y`$ is orthogonal. If all $`g_j`$ have mean $`0`$, then $`\frac1N\sum_y\tau_yg=0`$, so $`V(0)\ge\frac1N\sum_yV(\tau_yg)=V(g)`$. This is (3.5).

## 5. Attempts at refutation

### 5.1 Sets that are not Sidon sets

For these families over $`𝔽_2`$ there are probability measures $`\sigma`$ for which *all* nontrivial coefficients are small, and $`p`$ with spectrum in $`\Lambda`$ and $`\int p\,d\sigma\ge c\|p\|_\infty`$ with a fixed $`c`$. So already the conclusion of Lemma 1 for (S) fails, and with it the one for (T): these sets have neither property, in agreement with the theorems. The first two items are proofs, the third is numerical evidence.

* **Subspaces of unbounded dimension.** On $`𝔽_2^{2h}`$ let $`q(x,y)=(-1)^{x\cdot y}`$. All $`|\hat q|=2^{-h}`$. Let $`\sigma`$ have the density $`(1+q)/(1+2^{-h})`$ and $`p=q-2^{-h}`$. The nontrivial coefficients are at most $`2^{-h}`$, and $`\int p\,d\sigma/\|p\|_\infty=(1-2^{-h})/(1+2^{-h})\to1`$.
* **Sum sets $`\{e_i+f_j\}`$, $`e_i,f_j`$ independent.** Let $`a`$ be an $`h\times h`$ Hadamard matrix, $`x\in\{1,-1\}^h`$ uniform, and $`y_j=\eta_j\,\mathrm{sgn}((a^Tx)_j)`$ with independent signs $`\eta_j`$ of mean $`\frac12`$ (a fair coin if $`(a^Tx)_j=0`$). Let $`p=h^{-3/2}\sum a_{ij}x_iy_j`$. Then $`\|p\|_\infty\le1`$ and $`\int p\,d\sigma\to\frac12\sqrt{2/\pi}=0.399`$. The coefficient at $`\sum_{i\in Q}e_i+\sum_{j\in R}f_j`$ is $`0`$ for $`R=\emptyset\ne Q`$. For $`Q\ne\emptyset`$ it is $`O(|R|2^{-|R|}h^{-1/2})`$, because changing one $`x_i`$ matters only if some $`|(a^Tx)_j|\le2`$. For $`Q=\emptyset`$ it is at most $`2^{-|R|}`$ and tends to $`0`$ for fixed $`|R|`$ by the central limit theorem. For $`h=16`$ the computed values are: all coefficients at most $`0.098`$, $`\int p\,d\sigma\ge0.393\|p\|_\infty`$.
* **Density growing slowly, for instance like $`\log\dim W`$.** Bipartite graphs $`\{e_i+f_j:(i,j)\inℰ\}`$ of degree $`D`$ with random signs, same construction: for $`D=4,6,8`$ the coefficients are at most $`0.188,0.156,0.137`$, and $`\int p\,d\sigma\ge0.24\|p\|_\infty`$ (computed for $`h=12,14,16`$). Random sets $`A\subset𝔽_2^m`$ with $`|A|=Dm`$, $`p=\sum\varepsilon_\gamma\gamma`$ and $`\sigma`$ the normalised product $`\prod(1+\theta\varepsilon_\gamma\gamma)`$ with $`\theta=\frac12D^{-1/2}`$: for $`D=8,16,32,64`$ the largest coefficients are $`0.31,0.22,0.18,0.14`$, and $`\int p\,d\sigma\ge0.38\|p\|_\infty`$ ($`m=10,12,13,14`$, one sample each).

### 5.2 Does the argument prove too much?

* Theorem 1 uses (T) for one positive measure only. I know no non-Sidon set over $`𝔽_p`$ that has (T), not even for positive measures.
* Proposition 2 is not too strong. Let $`A`$ have the Sidon constant $`C`$, $`\delta=c_0/C`$, $`S=-A`$. Then (3.1) holds, since $`|\int p\,d\sigma|\le\delta\sum|\hat p|\le c_0\|p\|_\infty`$. The proposition gives $`|A|\le10k=O(C^2\log(4|W|))`$. This is the classical bound for Sidon sets, with the right power of $`C`$: random sets with $`|A|=Dm`$ have Sidon constant at least $`c\sqrt D`$.
* For (S) the argument gives only $`m^2`$, as the note says. Sum sets have quadratic growth, so Theorem 2 alone does not exclude them.

### 5.3 Numerical tests

They are no proof; the verdicts rest on the derivations. The scripts are in the folder `checks/tilde-problem-a/`.

| Test | Result |
|---|---|
| 1. Lemma 1, one step, on $`ℤ_2^4,ℤ_3^2,ℤ_5^2,ℤ_7,ℤ_{12}`$ | difference formula correct up to $`2\cdot10^{-15}`$; on $`R`$ the change is never above $`\delta\lVert\hat G_J\rVert_{\ell^1}`$; off $`R`$ it can be more than 800 times larger |
| 2. Proposition 2, Step 1, 180 linear programs | no duality gap, $`\lambda\ge0`$ |
| 3. Step 2, 800 random samples with $`k`$ as in the text | largest error $`0.86\,c_0`$, no failure |
| 4. Step 3, 280 random polytopes, 129 not empty | largest $`\mathrm{vol}\,K(g)/\mathrm{vol}\,K_0`$ is $`0.971`$ |
| 5. Theorem 1, (a) and (b), all subspaces of $`𝔽_2^4,𝔽_2^5,𝔽_3^3,𝔽_3^4,𝔽_5^2`$, 2204 cases of a minimal $`W`$ | both hold; equality occurs in (a); $`f(m+1)\le(p+1)f(m)`$ holds, with equality |
| 6. Theorem R: $`k_b(m)`$, (8.2), final estimate on finite models, also with $`g,-g\in A`$ and over $`𝔽_2`$ | all hold |
| 7. Theorem 3: $`\lvert S\rvert\le(M+1)^l`$ for $`M\le12`$, also for non-integral $`l`$ | no violation |
| 8. Largest $`\lvert\int p\,d\sigma\rvert`$ for $`\lVert p\rVert_\infty\le1`$ and $`\delta=0.1`$ (lower bounds, $`𝔽_2`$ and $`𝔽_3`$) | about $`\delta`$ for a basis, about $`9\delta`$ for dense sets; it grows with $`\lvert A\rvert/\dim W`$ |

The final inequality of Proposition 2 cannot be tested in small cases, because its right side is larger than $`44\dim W`$.

## 6. Literature

* The quotations in Section 9 agree with the texts that I could read: Bourgain's preprint IHES/M/85/11 (Introduction, Section 6, Lemma 6, Definition 1, Proposition 16, Theorem 4, Corollary 6), Graham–McGehee Chapter 13, the abstract of Blei, Ramsey's manuscript of 1995, and the review Zbl 0565.43006. What is missing there is listed in F2, F3 and F5. I read the review through the public interface of zbMATH Open and the other texts in the index of a search engine.
* I found no volume argument in Bourgain's preprint. The credit for the duality and for the passage to few characters is given correctly.
* I found no published solution of the tilde problem, neither for the Cantor group nor in general, and no solution of the problem of Pigno and Saeki. I searched for the tilde problem, for $`A(E)=\tilde A(E)`$, for $`A(E)=B_0(E)`$ and for the problem of Pigno and Saeki.
* Not available to me: Bourgain's paper of 1984, the book of Graham and Hare (*Interpolation and Sidon Sets for Compact Groups*, Springer 2013), and most of Blei's paper. I cannot exclude that something relevant is there. The book of 2013 would be the first place to look.

## 7. Limits of this audit

* Taken as known, with hypotheses checked at the place of use: the theorems of Sion, Hahn–Banach, Hoeffding and Brunn–Minkowski.
* The site of the AMS (Blei's PDF) and the page of the review at zbmath.org could not be opened.
* I did not try to improve constants or results.
