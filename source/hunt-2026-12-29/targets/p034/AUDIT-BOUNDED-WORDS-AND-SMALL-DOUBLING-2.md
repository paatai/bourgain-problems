*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-BOUNDED-WORDS-AND-SMALL-DOUBLING.md`: Sections 2 and 3, that is, Proposition 1, Lemma 1 and the proof of Theorem 2, and Corollary 2 as second reader. Its verdict on this part is VALID in every point: no error and no gap. The first two of the three editorial findings are carried out in the published version; the third concerns a text that was proposed for the problem sheet, and the sheet has a shorter text. Section 3 contains an example which shows that the conclusions are real restrictions; the note has a similar example of the first auditor (Remark 4). Section 7 contains second derivations of three steps: the estimate (3.3) of [D] in the proof of Proposition 1, Step 4 of the proof of Theorem 2, and the bound for quasi-independent sets in the proof of Corollary 2. The appendix is an addition by the auditor; no verdict depends on it, and nobody else has checked it. sha256 of the original report: 005c4282e5d66737667462043f1e5fd74bb1f140a1ad3230fd5031bed1ce1b77.*

# Audit 2 of `NOTE-BOUNDED-WORDS-AND-SMALL-DOUBLING.md`

Auditor 2 of 2, an AI agent.

**Object.** `NOTE-BOUNDED-WORDS-AND-SMALL-DOUBLING.md`, 27218 bytes, sha256 `5b05e873274409474921e0cafed905234d3c685bfc4a6932585a68d740f1167b`; the text that was proposed for the problem sheet, 940 bytes, sha256 `1f795744295c97d6c9b57b1df2f5ce25b54b9e7003e5c84e5167c310accc9887`. Both hashes agree. [D], [L], [N], [T] are the same notes as in the text; line numbers of [D] refer to the version with sha256 `3558e815…3ef5c`.

**My part.** Sections 2 and 3 line by line, Corollary 2 (Section 4) as second reader, the whole text read once. I opened no other report on this text.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Definition of $`n^*_M(F)`$ and $`n^*_M(F)\le n_M(F)`$ (Section 2) | VALID |
| Proposition 1 | VALID |
| Lemma 1 | VALID |
| Theorem 2 (constants and each of the Steps 1 to 5 in Section 3) | VALID |
| Corollary 2 (second reader) | VALID |
| **My part as a whole** | **VALID** |

I found no mathematical error and no gap. The three findings in Section 2 are editorial. In the other parts of the text, which I read once, I found no error either.

**First question.** Each of the three conclusions is a real restriction. One explicit set of integers violates Theorem 1, Corollary 2 and Corollary 3, for every $`r\ge1`$ (Section 3).

## 2. Findings (all editorial; no proof is affected)

1. **Section 2, statement of Proposition 1.** The dependence of $`K`$ is stated only inside the proof, but Section 3 needs it. The order of the quantifiers implies it, so nothing is wrong. Suggested text: "There is an integer $`K\ge1`$, depending only on $`\Lambda,L,M,\beta`$, with the following property."
2. **Section 3, Step 1.** After "It remains to show that $`|B_0|\le\frac1Ln_M(F)`$" the text continues with "Let $`B_0\ne\emptyset`$". Suggested text: "For $`B_0=\emptyset`$ this is clear, since $`n_M(F)\ge0`$. Let $`B_0\ne\emptyset`$."
3. **Sheet (part of auditor 1).** "Sums of at least one and at most $`r`$ different letters $`\pm b`$, $`b\in B`$" can be read as admitting $`b`$ and $`-b`$ together. Suggested text: "the set of all sums $`\pm b_1\pm\dots\pm b_s`$ with $`1\le s\le r`$ and different $`b_1,\dots,b_s\in B`$".

## 3. First question: is each conclusion a real restriction?

**3.1. One set that violates all three conclusions, for all $`r\ge1`$, $`L\ge1`$, $`D\ge2`$.** Let
```math
\Lambda^*=\{3^j+3^i:\ j\ge2,\ 0\le i<\log_2j\}.
```
Let $`m\ge4`$, $`N=\frac12(3^m-1)`$, $`A=\{0,\dots,N\}`$ and $`B=\{3^j:m\le j<m^2\}`$. As in the proof of Corollary 1, $`|A+A|\le2|A|`$, and $`B`$ is quasi-independent modulo $`2A-2A`$. For $`m\le j<m^2`$ and $`i<\log_2j`$ we have $`i<2\log_2m\le m`$, so $`3^i\le N`$ and $`3^j+3^i\in[B]_1+A-A`$. By the uniqueness of the ternary digits this element belongs to $`[B_0]_r+A-A`$ only if $`3^j\in B_0`$. For each $`j`$ there are at least $`\log_2m`$ exponents $`i`$. (That $`\Lambda^*`$ does not have (S) follows already from Theorem 1 of [D].)

* *Theorem 1 fails.* $`|B_0|\le\frac1L\log|A|\le m\log3<m^2-m=|B|`$, so $`B\setminus B_0\ne\emptyset`$, and there are at least $`\log_2m\cdot|B\setminus B_0|`$ exceptional elements. This is more than $`K|B\setminus B_0|`$ for $`m>2^K`$.
* *Corollary 2 fails.* There are at least $`(m^2-m)\log_2m`$ elements, and the bound is $`C(m^2-m+(m\log3)^2)\le3Cm^2`$.
* *Corollary 3 fails.* For $`t=m^2`$ there are at least $`(m^2-m)\log_2m`$ elements, and the bound is $`C(t+m^2)=2Cm^2`$.

**3.2. Corollary 3 is weaker than the other two.** Let $`\Lambda_1=\bigcup_{k\ge1}\{3^{k^2}+1,\dots,3^{k^2}+k\}`$. It contains $`k`$ consecutive integers for every $`k`$, so it does not have (S) ([T], Corollary 3 (b)).

* The elements with $`n_j=0`$ for $`j\ge t`$ have $`k^2<t`$, so there are at most $`t`$ of them. The conclusion of Corollary 3 holds with $`C=1`$.
* Theorem 1 and Corollary 2 fail for $`\Lambda_1`$. Take $`A=\{0,\dots,N\}`$ and $`B=\{3^{k^2}:N\le k<N+n\}`$. For every $`B_0\subset B`$ at least $`N|B\setminus B_0|`$ elements are exceptional. Use $`N=K+1`$ and $`n>\log(N+1)`$ for Theorem 1, and $`n=N\to\infty`$ for Corollary 2.

In general the conclusion of Corollary 3 holds trivially for every set with at most $`Ct`$ elements in $`[-3^t,3^t]`$ for all $`t\ge1`$. This is not an error, since the text does not claim more.

**3.3. Cases in which Theorem 1 says nothing.** If $`|B|\le\frac1L\log|A|`$, one can take $`B_0=B`$. If $`\Gamma`$ is torsion-free, $`D<2`$ and $`r=1`$, then $`2|A|-1\le|A+A|`$ gives $`|A|\le1/(2-D)`$, and the conclusion holds for every set. For $`D\ge2`$ it is a real restriction by 3.1, and for $`r\ge2`$ even with $`A=\{0\}`$, as the set $`\{3^i+3^j:i<j\}`$ shows.

**3.4. Is $`r\ge2`$ more than the known special cases?** Yes. The appendix gives a set $`\Lambda\subsetℤ`$ which violates Theorem 1 and Corollary 2 for $`r=2`$, $`D=2`$. It satisfies the conclusion of special case (a) for all $`r`$ (even for translates $`\gamma+[B]_r`$), the conclusion of Theorem 1 for $`r=1`$ and all $`L,D`$, and the quadratic estimate of [T]. This is an addition of mine. No verdict depends on it, and nobody else has checked it.

## 4. Section 2 line by line

**(a) Definition of $`n^*_M`$.** A norming set $`𝒩`$ gives the functions $`v(f)=f(g)`$, $`g\in𝒩`$, of modulus 1, and $`\sum_f\hat q(f)f(g)=q(g)`$. So $`n^*_M(F)\le n_M(F)<\infty`$, and the minimum exists.

**(b) Proposition 1.**

*Where the norming number is used in [D].* I read Section 3 of [D] completely.

* The norming number occurs only in the assumption that is led to a contradiction (line 88 of the file).
* The net $`𝒩`$ and the space $`C_F`$ occur only in the part "Norm" of Step 3 (lines 123 and 127), which proves (3.3). The elements $`z_x`$ occur only in $`F`$ and there.
* Apart from these places the constants $`L`$ and $`B`$ (here $`M`$) enter only through $`P=2B(L+4)^{1/2}`$.
* Norms are estimated for one random choice only, that of the numbers $`\varepsilon_b`$ for fixed sets $`A''_x`$. The random choice of the sets $`A''_x`$ needs no norm.
* (L1) to (L6) contain no norming number.

So the claim of the text is right, and the same $`K`$ works for $`n^*_M`$.

*The new proof of (3.3).*

* $`b-z_x\in F`$ for $`b\in A''_x`$, so $`v(b-z_x)`$ is defined and $`|u_bv(b-z_x)|\le1`$. In [D] the inequality (L6) is stated for complex coefficients of modulus at most 1.
* For fixed $`v`$ the variable $`S^u_x[v]`$ depends only on the $`\varepsilon_b`$ with $`b\in A''_x`$. These sets are disjoint, so the variables are independent.
* As in [D], $`𝔼\exp(|S^u_x[v]|^2/4)\le5`$ and $`P^2/(4M^2)=L+4`$. So $`\sum_x|S^u_x[v]|\ge\frac PM|X|`$ has probability at most $`\mathrm e^{(\log5-L-4)|X|}`$. The sum over at most $`\mathrm e^{L|X|}`$ functions $`v`$ is at most $`5\mathrm e^{-4}<\frac14`$.
* Elements $`b-z_x`$ and $`b'-z_{x'}`$ may coincide for $`x\ne x'`$. This does no harm: $`q\mapsto\sum_f\hat q(f)v(f)`$ is linear and has the value $`c\,v(b-z_x)`$ on the single term $`c\,(b-z_x)`$. So the formula $`\sum_f\hat q(f)v(f)=\sum_x\eta_xS^u_x[v]`$ holds.
* The event does not depend on $`\eta`$. For fixed $`g`$ one chooses $`\eta_x`$ with $`\eta_x\overline{z_x(g)}S^u_x(g)=|S^u_x(g)|`$. This gives (3.3) with the same $`P=2M(L+4)^{1/2}`$.

**(c) Lemma 1.**

* $`R`$ is affine in each variable, so $`|R|\le m`$ on $`Q^N`$, one variable after the other. The distance of the sides of $`Q`$ from $`0`$ is $`2^{-1/2}`$.
* If $`R=\sum_ac_az^a`$ with $`a\in\{0,1\}^N`$, $`|a|\le l`$, then $`z^lR(\zeta/z)=\sum_ac_a\zeta^az^{l-|a|}`$ is a polynomial. Its modulus is at most $`2^{l/2}m`$ for $`|z|=2^{1/2}`$, and $`z=1`$ lies inside.
* The cases $`l=0`$, $`N=0`$ and $`N>l`$ are covered, since only $`|a|\le l`$ is used.

## 5. Section 3 line by line

**(d) Constants and Step 1.**

* $`\beta\in(0,1]`$, $`M_1\ge2`$ and $`L_1\ge1`$ are admissible in Proposition 1. $`K_1`$ and $`K`$ depend only on $`\Lambda,r,L,D,M`$ and are chosen before $`J,F,B`$.
* Each removal takes away one letter and fewer than $`K`$ elements, so the process ends and at most $`K|B\setminus B_0|`$ elements are removed.
* When a letter goes, all remaining elements in which it occurs go too. So every remaining element is a word over $`B_0`$ plus an element of $`F`$, for the representation fixed at the beginning.
* A removed element may have another representation over $`B_0`$. This does no harm, because only an upper bound is claimed.
* At the end every letter of $`B_0`$ occurs in at least $`K`$ elements of $`ℰ_0`$. For $`B_0=\emptyset`$ see finding 2.

**(e) Sign change and Step 2.**

* If $`s_bb=s_{b'}b'`$ for $`b\ne b'`$, then $`b\mp b'=0\in V`$, which is excluded. So the new letters are different and quasi-independent modulo $`V`$. The sets $`[B_0]_r`$, $`F`$, $`V`$ and the numbers $`|n^e|`$ do not change. Letters of order 2 cause no problem.
* The number of $`e`$ with $`n^e_b=1`$ is an integer $`\ge K/2`$, hence $`\ge k`$.
* Given $`x\in X_0`$, $`e\inℰ_x`$ belongs to $`A_x`$ with probability $`(1-\frac1r)^{|n^e|-1}\ge\frac1{\mathrm e}`$, also for $`r=1`$.
* If $`p`$ is the conditional probability of $`|A_x|\ge k/(2\mathrm e)`$, then $`k/\mathrm e\le pk+k/(2\mathrm e)`$, so $`p\ge\frac1{2\mathrm e}`$. This gives (3.1), and $`|A_x|\ge K/(4\mathrm e)\ge K_1`$.

**(f) Step 3.**

* $`1+\mathrm{Re}(\overline{w_x}x)=\sum_{n\in\{-1,0,1\}}2^{-|n|}w_x^{-n}\,(nx)`$, and $`(\gamma J)^\wedge(\chi)=\hat J(\chi-\gamma)`$. This gives the formula for $`\hat T_w`$.
* $`\hat T_w(0)=1`$, because $`\sum n_bb\in-V=V`$ only for $`n=0`$.
* $`T_w`$ is positive. $`w\mapsto\hat T_w(\chi)`$ is a trigonometric polynomial, hence measurable.
* $`\int w_x\prod_{x'}w_{x'}^{-n_{x'}}dw`$ is 1 if $`n_x=1`$ and $`n_{x'}=0`$ for the other $`x'\in X`$, and 0 otherwise. This agrees with the definition of $`a(b,x)`$ in [D], which has $`w_x`$ and not $`\overline{w_x}`$.
* All terms are nonnegative, since $`\hat J\ge0`$. The term $`n=n^e`$ is at least $`2^{-r}/D`$, since $`h_e\in F`$.

**(g) Step 4.**

* For $`e\in A_x`$ we have $`e-x=\sum_{y\in Y}n^e_yy+h_e`$ with at most $`r-1`$ letters. If different $`x`$ give the same $`f`$, one representation is chosen.
* $`R_q`$ has degree at most 1 in each of the $`2|Y|`$ variables and total degree at most $`r-1`$. For $`u_y=y(g)`$, $`v_y=\overline{y(g)}`$ it is $`q(g)`$.
* Lemma 1 is used for fixed $`g`$, and then the norming set for the fixed $`u,v`$ which it gives. For these $`u,v`$ the function belongs to $`C_F`$.
* The functions $`v'`$ do not depend on $`q`$. There are at most $`4^{2|Y|}|𝒩|`$ of them, and $`2\log4=2.7726<3`$.

**(h) Step 5.**

* Proposition 1 does not require disjoint sets $`A_x`$. Here they are disjoint anyway: $`e\in A_x\cap A_{x'}`$ would give $`n^e_{x'}=0`$ and $`n^e_{x'}=1`$.
* Its hypotheses hold with $`L_1,M_1,\beta`$, $`z_x=x`$ and $`|A_x|\ge K_1`$.
* $`L_1|X|\ge(3+L)|B_0|`$ by (3.1). So $`(3+L)|B_0|<3|B_0|+n_M(F)`$, which is the assertion.

## 6. Corollary 2 (second reader)

**(i)**

* For $`|A|=1`$ we have $`|B_0|\le0`$, so $`E=\emptyset`$.
* $`0\notin E`$: from $`0=w+h`$ we get $`w=-h\in A-A\subset2A-2A`$, which is excluded for a word $`w`$. So [T], Theorem 2, applies to $`E\subset\Lambda\setminus\{0\}`$.
* (4.1) is Step 4 with at most $`r`$ letters and $`2|B_0|`$ variables. It uses $`|B_0|\le\log|A|`$ and, for $`|A|\ge2`$, Lemma 1 of [D].
* Upper bound: $`4\mathrm e^{-s^2/2}|𝒱|=\frac14`$ for $`s^2=2\log(16|𝒱|)`$. With $`\|p\|_\infty\le q`$ this gives $`𝔼\|p\|_\infty\le M's\sqrt q+\frac q4`$.
* Lower bound: $`\int P\,dg=1`$ by quasi-independence, and $`𝔼(\mathrm{Re}(p(g))P(g))=\sum_\gamma𝔼(\xi_\gamma+\xi_\gamma^2)=\frac q2`$.
* So $`q\le32M'^2\log(16|𝒱|)`$, and $`\log16\le4\log|A|`$. All constants depend only on $`\Lambda,r,D`$.

## 7. Second derivations

**7.1. Proposition 1: another proof of (3.3) from $`n^*_M(F)\le L|X|`$.** Let $`U=\{1,i,-1,-i\}`$. For $`s\inℂ^X`$ we have $`\sum_x|s_x|\le\sqrt2\max_{\eta\in U^X}\mathrm{Re}\sum_x\eta_xs_x`$, because for every $`s_x`$ some $`\eta_x\in U`$ gives $`|\arg(\eta_xs_x)|\le\pi/4`$. For fixed $`v\in𝒱`$ and $`\eta\in U^X`$ let
```math
Z=\mathrm{Re}\sum_x\eta_xS^u_x[v]=\sum_x\sum_{b\in A''_x}\mathrm{Re}(\alpha_b\varepsilon_b),\qquad|\alpha_b|\le d^{-1/2}.
```
This is a sum of $`d|X|`$ independent terms, and $`𝔼\,\mathrm e^{t\,\mathrm{Re}(\alpha\varepsilon)}=\sum_k(t|\alpha|/2)^{2k}/(k!)^2\le\mathrm e^{t^2|\alpha|^2/4}`$. So $`𝔼\,\mathrm e^{tZ}\le\mathrm e^{t^2|X|/4}`$, and with $`t=2\tau`$ we get $`ℙ(Z\ge\tau|X|)\le\mathrm e^{-\tau^2|X|}`$. There are at most $`\mathrm e^{L|X|}4^{|X|}`$ pairs $`(v,\eta)`$. For $`\tau^2=L+2\log4`$ the probability that $`Z\ge\tau|X|`$ for some pair is at most $`4^{-|X|}\le\frac14`$. Otherwise we have for all $`v\in𝒱`$
```math
\sum_x|S^u_x[v]|\le\sqrt2\,\tau|X|=(2L+8\log2)^{1/2}|X|\le2(L+4)^{1/2}|X|=\tfrac PM|X|.
```
The rest is as in the text, with the same $`P`$. This proof uses the independence of the $`\varepsilon_b`$ directly. It needs neither (L6) nor the estimate $`𝔼\exp(|S^u_x[v]|^2/4)\le5`$.

**7.2. Step 4 with one variable for each letter.** Let $`\omega`$ be uniformly distributed on $`U^Y`$, let $`\zeta\in𝕋^Y`$ and $`-\frac12\le\rho\le\frac12`$, and put $`k(\omega)=\prod_{y\in Y}(1+2\rho\,\mathrm{Re}(\zeta_y\overline{\omega_y}))\ge0`$. The means of $`\omega_y`$ and $`\omega_y^2`$ over $`U`$ are 0. So $`𝔼k=1`$ and $`𝔼\,\omega^nk(\omega)=\rho^{|n|}\zeta^n`$ for $`n\in\{-1,0,1\}^Y`$. Fix $`g`$, let $`\zeta_y=y(g)`$, and put
```math
R(\omega)=\sum_{f\in F_1}c_fh_f(g)\,\omega^{n^f},\qquad p(\rho)=\sum_{f\in F_1}c_fh_f(g)\,\rho^{|n^f|}\zeta^{n^f}=𝔼\,k(\omega)R(\omega).
```
Then $`|p(\rho)|\le\max_{U^Y}|R|`$ for $`|\rho|\le\frac12`$, $`p`$ is a polynomial of degree at most $`r-1`$, and $`p(1)=q(g)`$. By Chebyshev's inequality $`|q(g)|\le T_{r-1}(2)\max_{U^Y}|R|`$, where $`T_l`$ is the Chebyshev polynomial. For fixed $`\omega`$ the function $`g\mapsto R`$ belongs to $`C_F`$. Hence
```math
n^*_{M''}(F_1)\le|Y|\log4+n_M(F),\qquad M''=T_{r-1}(2)M.
```
So (3.2) holds with $`M''`$ in place of $`M_1`$, and Theorem 2 follows with the number $`K_1`$ for $`M''`$. With $`r`$ in place of $`r-1`$ this also gives (4.1).

**7.3. Corollary 2: another proof of $`q\le C_2\log|A|`$, without norming sets and random polynomials.** Let $`|A|\ge2`$, $`\lambda=\log|A|`$, $`p=|B_0|\ge1`$, so $`p\le\lambda`$, and let $`Q\subset[B_0]_r+A-A`$ be quasi-independent with $`q`$ elements. The $`2^q`$ sums over subsets of $`Q`$ are different. Each of them has the form $`\sum_{b\in B_0}m_bb+h`$ with integers $`m_b`$, $`\sum|m_b|\le rq`$, and $`h\in q(A-A)`$, where $`s(A-A)`$ denotes the $`s`$-fold sum set. The number of such $`m`$ is at most $`2^p\binom{rq+p}p\le(2\mathrm e(rq+p)/p)^p`$.

By the inequality of Plünnecke and Ruzsa and Ruzsa's covering lemma, $`2A-2A\subset\Xi+A-A`$ with a set $`\Xi\subset\Gamma`$, $`|\Xi|\le|3A-2A|/|A|\le D^5`$. So $`s(A-A)\subset(s-1)\Xi+A-A`$, and
```math
|s(A-A)|\le s^{D^5}D^2|A|\qquad(s\ge1).\qquad(1)
```
Together
```math
q\log2\le p\log\frac{2\mathrm e(rq+p)}p+D^5\log q+2\log D+\lambda.
```
The first term on the right increases with $`p`$. With $`p\le\lambda`$ and $`q=y\lambda`$ we get
```math
y\log2\le\log(2\mathrm e(ry+1))+1+\frac{D^5\log(y\lambda)+2\log D}\lambda.
```
As $`\lambda\ge\log2`$, the right side is at most $`C(r,D)(1+\log^+y)`$. So $`y\le C_2(r,D)`$.

## 8. Computer tests (evidence only, not proof)

The programs are in the folder `checks/bounded-words-2/`; their outputs are not published.

| Test | Result |
|---|---|
| Kernel of Step 3 on $`ℤ_N`$, $`9\le N\le63`$, exact arithmetic in cyclotomic fields: density of $`T_w`$ on the group, transform by summation, average over $`w\in\{1,i,-1,-i\}^X`$ | 60 instances (3 with a letter of order 2), 52786 identities exact; $`T_w\ge0`$, $`\hat T_w(0)=1`$, the formulas for $`\hat T_w`$ and $`a(\chi,x)`$ and 485 lower bounds $`2^{-r}/D`$ hold |
| Steps 1 to 4 as an algorithm over $`ℤ`$, $`r=1,2,3`$ | 2122 instances, 1557 with $`B_0\ne\emptyset`$, 900 of these with $`B_0\ne B`$; all counting bounds hold, as do the lower bound for the exact expectation of $`\lvert X\rvert`$, 5626 exact influences, and in 1500 instances the norm inequality of Step 4 for six random polynomials each, also in the form 7.2 |
| Identity $`\sum_f\hat q(f)v(f)=\sum_x\eta_xS^u_x[v]`$ | 3000 cases with 3640 coincidences $`b-z_x=b'-z_{x'}`$, error below $`10^{-13}`$ |
| Tails of $`\sum_x\lvert S^u_x[v]\rvert`$ (simulation), Lemma 1 for $`N\le5`$, $`0\le l\le N+1`$, Chebyshev step in 7.2, lower bound in Corollary 2 | no violation; the largest quotient found in Lemma 1 is 1.21 (allowed: $`2^{l/2}`$) |
| The sets $`\Lambda^*`$ ($`m=4`$, all admissible $`B_0`$; counts up to $`m=2048`$) and $`\Lambda_1`$ | as stated in Section 3 |
| Elementary parts of the appendix | no violation |

## 9. The rest of the text, quotations, limits

**Read once, no error found.** Theorem 1 from Theorem 2; special cases (a), (b); Corollaries 1 and 3; the special case with a subgroup; Remarks 1 to 3; the sheet.

**Quotations.** I compared the statements quoted from [D] (Theorem 2, Lemma 1, (L6), Section 4), [L] (Theorem E, Corollary E1), [N] (Theorem A, Lemma 3), [T] (Theorem 2, Corollary 3), `NOTE-BOUNDED-EXPONENT.md` and `NOTE-TRANSFERENCE-AND-FINITE-GROUPS.md` with the files. They are quoted correctly and used within their hypotheses.

**Limits.** The numbered statements of the background notes are taken as given. I audited the proof of Theorem 2 of [D] earlier; here I read it again and checked only what Proposition 1 needs. Property (S) itself cannot be tested by a computer.

## Appendix (for 3.4). A set which violates the conclusion of Theorem 1 for $`r=2`$, but not those of its special cases (a) and (b)

No verdict depends on this appendix, and nobody else has checked it. As before, $`q(E)`$ is the largest number of elements of a quasi-independent subset of $`E`$.

**Claim.** There is a set $`\Lambda`$ of positive integers with the following properties.

1. For every $`r\ge1`$ there is $`C_r`$ with $`|\Lambda\cap(\gamma+[B]_r)|\le C_r|B|`$ for all $`\gamma\inℤ`$ and all finite nonempty $`B\subsetℤ`$.
2. The conclusion of Theorem 1 holds for $`\Lambda`$ with $`r=1`$ and all $`L,D\ge1`$.
3. $`|E|\le q(E)^2`$ for all finite $`E\subset\Lambda`$.
4. For $`r=2`$, $`D=2`$ the conclusions of Theorem 1 (for every $`L\ge1`$) and of Corollary 2 fail for $`\Lambda`$.

**Construction.** For $`k=1,2,\dots`$ we choose one after the other an integer $`m_k\ge k`$, increasing in $`k`$, put $`n_k=m_k^2`$ and $`N_k=\frac12(3^{m_k}-1)`$, and choose

* a set $`B_k`$ of $`2n_k`$ powers of 3 ("letters"), divided into two halves of $`n_k`$ elements;
* a $`k`$-regular bipartite graph between the two halves;
* for every edge $`\{b,b'\}`$ an integer $`h(b,b')\in[0,N_k]`$.

Let $`E_k`$ be the set of the numbers $`b+b'+h(b,b')`$ for the edges of the $`k`$-th graph, $`\Lambda=\bigcup_kE_k`$ and $`S_k=|E_1|+\dots+|E_k|`$. Let $`Z_1<Z_2<\dots`$ be all letters, first those of $`B_1`$, then those of $`B_2`$, and so on, and let $`k(a)`$ be the number with $`Z_a\in B_{k(a)}`$. We require
```math
\min B_k\ge16S_kN_k,\qquad Z_{a+1}\ge16\mathrm e^{k(a)^2}Z_a.
```
An element $`b+b'+h(b,b')`$ *contains* the letters $`b,b'`$. For $`e\ne e'`$ in $`\Lambda`$ let $`Z_a`$ be the largest letter contained in exactly one of them. We write $`a=\mathrm{top}(e,e')`$. Then $`|e-e'|`$ differs from $`Z_a`$ by at most $`3Z_{a-1}+N_{k(a)}\le\frac14Z_a`$ (with $`Z_0=0`$). In particular different edges give different numbers, and exactly $`k(a)`$ elements of $`\Lambda`$ contain $`Z_a`$.

**Proof of 4.** Let $`A=\{0,\dots,N_k\}`$, $`B=B_k`$. The letters in $`B_k`$ are at least $`16N_k\ge3^{m_k}`$, so they are multiples of $`3^{m_k}`$. Hence $`B`$ is quasi-independent modulo $`2A-2A`$, and by the uniqueness of the ternary digits an element of $`E_k\subset[B]_2+A-A`$ belongs to $`[B_0]_2+A-A`$ only if both of its letters are in $`B_0`$. So at least $`\frac k2|B\setminus B_0|`$ elements are exceptional, and $`|B_0|\le\log|A|\le m_k\log3<|B|`$. This contradicts Theorem 1 for $`k>2K`$. Corollary 2 would give $`kn_k\le C(2n_k+(m_k\log3)^2)\le4Cn_k`$.

**Proof of 3.** Regard $`E`$ as a graph on the letters, and let $`E''\subset E`$ be a maximal forest, $`f=|E''|`$. A component with $`v`$ vertices has at most $`v^2/4\le(v-1)^2`$ edges, so $`|E|\le f^2`$. It remains to show that $`E''`$ is quasi-independent. Let $`\sum_{e\in E''}c_ee=0`$ with $`c_e\in\{-1,0,1\}`$, not all 0, and let $`M_a`$ be the sum of the $`c_e`$ over all $`e\in E''`$ which contain $`Z_a`$. So $`|M_a|\le k(a)`$. A nonempty forest has a leaf. So there is a largest $`a`$ with $`M_a\ne0`$, and all $`e`$ with $`c_e\ne0`$ belong to the blocks $`E_j`$, $`j\le k(a)`$. Hence
```math
Z_a\le\sum_{a'< a}k(a')Z_{a'}+S_{k(a)}N_{k(a)}\le\bigl(\tfrac1{15}+\tfrac1{16}\bigr)Z_a,
```
a contradiction.

**Proof of 2.** Let $`L,D\ge1`$, $`|A+A|\le D|A|`$, let $`B`$ be quasi-independent modulo $`2A-2A`$, and let $`B_0`$ be the set of all $`b\in B`$ for which one of the sets $`\Lambda\cap(\pm b+A-A)`$ has more than $`K`$ elements. Then at most $`2K|B\setminus B_0|`$ elements are exceptional. We show $`|B_0|\le\frac1L\log|A|`$ if $`K`$ is large enough, depending on $`\Lambda,L,D`$. Let $`B_0\ne\emptyset`$.

* For $`b\in B_0`$ let $`t_b`$ be one of these sets with more than $`K`$ elements. The sets $`t_b`$ are disjoint. Let $`T_b=\{\mathrm{top}(e,e'):e\ne e'\text{ in }t_b\}`$. An element $`e\in t_b`$ is determined by the letters $`Z_a`$, $`a\in T_b`$, which it contains, and these are at most two. So $`K<1+|T_b|^2`$, that is, $`|T_b|\ge\sqrt K`$.
* Let $`\bigcup_bT_b=\{a_1<\dots<a_\mu\}`$, $`\kappa=\lceil D^5\rceil`$, $`\sqrt K>\kappa`$ and $`\mu'=\mu-\kappa`$. For every $`i`$ there is $`\delta_i=e-e'\in2A-2A`$ with $`\mathrm{top}(e,e')=a_i`$. Let $`\gamma_i=k(a_i)^2`$ for $`i\le\mu'`$, $`\gamma_i=\gamma_{\mu'}`$ for $`i>\mu'`$, and $`C_i=\lfloor\mathrm e^{\gamma_i}\rfloor`$. The sums $`\sum_ic_i\delta_i`$ with integers $`0\le c_i\le C_i`$ are different, because $`\frac54\sum_{i'<i}C_{i'}Z_{a_{i'}}\le\frac1{12}Z_{a_i}<\frac34Z_{a_i}`$. They belong to $`s(A-A)`$ with $`s=2\sum_iC_i\le2\mu\,\mathrm e^{\gamma_{\mu'}}`$. The number of these sums is at least $`\mathrm e^{\sum_i\gamma_i}`$. By (1) in 7.3 $`\sum_i\gamma_i\le D^5\log(2\mu)+D^5\gamma_{\mu'}+2\log D+\log|A|`$. As $`\kappa\ge D^5`$, it follows that
```math
\log|A|\ge\sum_{i\le\mu'}k(a_i)^2-D^5\log(2\mu)-2\log D.
```
* For $`b\in B_0`$ let $`a=\min T_b`$. At least $`\kappa`$ elements of $`\bigcup T_b`$ are larger, so $`a\in\{a_1,\dots,a_{\mu'}\}`$, and some element of $`t_b`$ contains $`Z_a`$. The sets $`t_b`$ are disjoint, so $`|B_0|\le\sum_{i\le\mu'}k(a_i)`$.
* Let $`W`$ be the number of letters in the sets $`B_k`$ with $`k<2L`$. Then $`\sum_{i\le\mu'}k(a_i)^2\ge2L\sum_{i\le\mu'}k(a_i)-4L^2W`$. So
```math
\log|A|-L|B_0|\ge L\mu'-4L^2W-D^5\log(2\mu'+2\kappa)-2\log D.
```
As $`\mu'\ge\sqrt K-\kappa`$, the right side is nonnegative if $`K`$ is large enough.

**Proof of 1.** Here the numbers $`h`$ are chosen at random, independently and uniformly in $`[0,N_k]\capℤ`$. Let $`\gamma\inℤ`$, let $`B`$ be finite and nonempty, and put $`\Lambda'=\Lambda\cap(\gamma+[B]_r)`$. For $`e\in\Lambda'`$ fix $`n^e\in\{-1,0,1\}^B`$ with $`e=\gamma+\sum_bn^e_bb`$ and $`|n^e|\le r`$. Order $`\Lambda`$ by blocks. Call $`e\in\Lambda'`$ *dependent* if the vector $`(1,n^e)`$ is a rational linear combination of the vectors $`(1,n^f)`$ for the $`f\in\Lambda'`$ before $`e`$. At most $`|B|+1`$ elements of $`\Lambda'`$ are not dependent.

Let $`r\le k`$, and suppose that $`E_k\cap\Lambda'`$ has $`s\ge1`$ elements, at least $`s/2`$ of them dependent. In the first $`k`$ blocks at most $`rS_k`$ elements of $`B`$ occur. If we number them, there are at most $`2^{S_{k-1}}|E_k|^s(2rS_k+1)^{r(S_{k-1}+s)}`$ possibilities for the edges which belong to elements of $`\Lambda'`$ in these blocks, together with their vectors. For fixed data every dependent $`e\in E_k`$ is a combination $`\sum_ft_ff`$ of earlier elements with coefficients determined by the data. So $`h(e)`$ is determined by the data and by earlier values of $`h`$. This has probability at most $`(N_k+1)^{-s/2}`$. So the probability that such $`\gamma`$ and $`B`$ exist is at most
```math
\sum_{s\ge1}2^{S_{k-1}}|E_k|^s(2rS_k+1)^{r(S_{k-1}+s)}(N_k+1)^{-s/2}.
```
For fixed $`k`$ and $`S_{k-1}`$ and all $`r\le k`$ this tends to 0 as $`m_k\to\infty`$, because $`|E_k|=km_k^2`$ and $`N_k+1>\frac12 3^{m_k}`$. So we can choose the $`m_k`$ such that with positive probability this happens for no $`k`$ and no $`r\le k`$. Fix such numbers $`h`$. Then for $`k\ge r`$ more than half of the elements of $`E_k\cap\Lambda'`$ are not dependent, if there are any. Hence $`|\Lambda'|\le S_{r-1}+2(|B|+1)`$, with $`S_0=0`$. $`\square`$
