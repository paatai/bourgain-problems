*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-LAYERED-SETS-WITHOUT-SUBGROUPS.md`: Sections 4 to 7, the credits, and second derivations of Corollary 2 and Proposition 3.3. The verdict is VALID WITH MINOR FIXES: no gap and no error in a theorem, a proposition, a lemma or a corollary. The findings F1 to F6 (sentences which say more than is proved, a reference to a text that was not public, credits, wording) are carried out in the published version; F7 and Section 5 concern the problem sheet and two other notes. The AI agents whom the author had asked to look for errors are called "referees" in the audited version and readers in the published version. Sections 3.1 to 3.3 contain second derivations of (1.1), of Proposition 3.3 and of Theorem 2, written with knowledge of the text. The programs are in `checks/layered-sets-without-subgroups-2/`. sha256 of the original report: 638c92cb55759ced67df0ed51604dc892615115f838d803fe587c12a03e6cc74.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit 2 of `NOTE-LAYERED-SETS-WITHOUT-SUBGROUPS.md`: Sections 4 to 7, Corollary 2, Proposition 3.3, credits, proposed sentences

**Object.** `NOTE-LAYERED-SETS-WITHOUT-SUBGROUPS.md` ("the note"; 76922 bytes, sha256 `1653f278bc2e35d5333fec1bb580a70cd657f4984d14b3a1d7d7793202733e9f`) and a file of the author with proposed sentences for the problem sheet and for two other notes ("the proposal"; it is not published). The sources [LS], [SD], [T], [QR], [TR], [SF], [Q], [W] were read at the quoted places in their public versions of 31 December 2026; of [BE] I searched only for the exchange step. Their theorems are taken as given. I read the whole note, and my own part line by line. I have not looked at the report of the other auditor or at the reports of the AI agents whom the author had asked before the audits.

## 0. Verdict

| Item | Verdict |
|---|---|
| Theorem 2 (kernels, constants, injectivity) | **VALID** |
| The universal group $`U_s(A)`$ | **VALID** |
| Corollary 6 | **VALID** |
| Lemma 5.1 (the cloud) and the Remark after it | **VALID** |
| Proposition 5.2 and the two paragraphs after it | **VALID** |
| Proposition 5.3 and the paragraph after it | **VALID** |
| Summary at the end of Section 5 | **VALID WITH MINOR FIXES** (F3; complete repair given) |
| Proposition 6.1 | **VALID** |
| Proposition 6.2 | **VALID** |
| "(M) would give a positive answer for torsion-free groups" | **VALID** (the implication; (M) itself is not proved, and the note says so) |
| The two cautions after (M) | second: **VALID**; first: not proved, and marked as not proved |
| Corollary 2 with (1.1), (1.2) and the example of intervals; Lemmas 3.1, 3.2 | **VALID** (second derivation in 3.1) |
| Proposition 3.3 | **VALID** (second derivation in 3.2) |
| Head of the note, "In plain words", "What is not proved" | **VALID WITH MINOR FIXES** (F1, F2, F4, F6) |
| Section 7, credits | **VALID WITH MINOR FIXES** (F5) |
| The proposal | **VALID WITH MINOR FIXES** (F1, F2, F7; corrected sentences in Section 5) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

Because Corollary 2 rests on it, I also re-derived the proof of Theorem 1 with both cases of Lemma A. I found no error there; the verdict on it belongs to the other auditor.

## 1. Findings

**F1. The condition of Theorem 1 in plain words is weaker than what is proved to be enough (must be changed; wording).** *Places:* "In plain words", first paragraph; the proposal, Section 1, both versions. The sentence is: it is enough that "no signed sum of j elements x is a sum of at most Rj elements ±h". For j different elements x this is the condition $`\sigma(n)\notin R|n|H_0`$ for all $`0\ne n\in\{-1,0,1\}^X`$. It is weaker than (a), where coefficients up to R are admitted, and weaker than (b), where the length is $`Rj\,\lambda_m(j)`$. So the sentence states a stronger theorem than Theorem 1. The proof does not give it: step (iv) of case (a) needs coefficients up to $`\ell`$, and case (b) needs the factor $`\lambda_m`$ to count the vectors $`n`$ with $`|n|=j`$. The note adds that two precise versions follow, and the LaTeX text points to the note; but a reader of the sheet will take the sentence as the theorem. *Corrected text:*

> it is enough that no signed sum of j ≥ 1 elements x, in which an element may be repeated up to R times, is a sum of at most Rj elements ±h, where R is a constant (version (a) below; in version (b) no element is repeated, but Rj is replaced by Rj(1 + log⁺(|X|/j)))

**F2. "Few translates": the translates must be pairwise disjoint (must be changed; wording).** *Places:* head of the note ("has many elements only in few translates of any given finite set"); the proposal ("The same holds in all groups for the translates ..."; in LaTeX "the same holds for the translates of every finite set"). For overlapping translates such a bound for their number is false. Let $`\Lambda=\{2^i:i\ge0\}`$, a Sidon set, so it has (S), and $`H=\{0,\dots,2^n-1\}`$. For every $`y`$ with $`-2^{n-1}<y\le0`$ the set $`y+H`$ contains the $`n`$ elements $`2^0,\dots,2^{n-1}`$. These are $`2^{n-1}`$ translates, while $`q(H)\le Cn`$. What is proved is a bound for the quasi-independent sets of such $`y`$, for the number of the elements of $`\Lambda`$ in all these translates together, and for the number of pairwise disjoint translates. Corollary 2, Proposition 3.3 and the paragraph "Consequences" say this correctly. *Corrected text for the head:* "has many elements only in few pairwise disjoint translates of any given finite set". In the proposal it must also be said that $`|A|\ge2`$ and that for sets of small doubling K and C depend on D, too.

**F3. Section 5, Summary, item (2): a bound for m is missing (must be changed; a complete repair follows).** "(2) ... if f(0) is bounded, an element a ... which has one dominating lift is a word of bounded length in the letters (Proposition 5.2), and most elements of {0,1}ⁿ have no lift of bounded length." The last clause was shown before only for $`m\le Cn\log n`$, and this hypothesis is not repeated. Without it the clause is false: take all $`m=2^n-1`$ elements of $`\{0,1\}^n\setminus\{0\}`$ as letters and $`b=n+2`$. Vectors $`x\ne0`$ in the kernel have $`|x|_2^2\ge3`$, at most $`(2m+1)^k`$ vectors have $`|x|_2^2=k`$, so $`f(0)\le1+\sum_{k\ge3}(2^{n+1}\mathrm e^{-b})^k\le2`$; but every element has a lift of length 1.

*Repair.* The intended statement is true, because the bound for m is automatic. Let $`q=q(A)\ge1`$, let the letters be in $`A`$, let $`f(0)\le C_0`$, and suppose that some $`x\ne0`$ has the weight $`\mathrm e^{-b|x|_2^2}\ge1/C_0`$. Then $`\mathrm e^{-b}\ge1/C_0`$. Let $`b'=\max(b,1)`$. The lower bound in the proof of Lemma 5.1 holds for every sequence of letters and every exponent larger than $`\log2`$, and $`f(0)`$ decreases if the exponent increases; so
```math
\frac{(1+2\mathrm e^{-b'})^m}{B(m)}\le C_0,\qquad\mathrm e^{-b'}\ge\min(1/C_0,1/\mathrm e),\qquad B(m)\le(\mathrm em/q)^q\ \ (m\ge q),
```
and hence $`m\le C(C_0)\,q`$. For $`A=\{0,1\}^n\setminus\{0\}`$ this gives $`m\le C'n\log n`$, and for $`A=\{1,\dots,N\}`$ it gives $`m\le C'\log N`$. If $`m\ge cq(A)`$ and n or N is large, the lifts of weight at least $`1/C_0`$ have $`|x|_2^2\le l`$ with a constant $`l`$ (Proposition 5.2), and there are at most $`(2m+1)^l`$ of them. *Corrected text:*

> (2) Free Gaussian models with m ≥ cq(A) letters have the right rank. Let f(0) ≤ C₀. An element a ≠ 0 which has a lift of weight at least 1/C₀ is a word of bounded length in the letters (Proposition 5.2). If there is such an element at all, then m ≤ C(C₀)q(A), by the lower bound for f(0) in the proof of Lemma 5.1; so for large n or N at most n^C elements of {0,1}ⁿ, or (log N)^C elements of {1,…,N}, are of this kind, where C depends on c and C₀. (3) For free Gaussian models with many small lifts the question remains open. So neither (1) nor (2) solves the problem.

The present sentence "So the clouds and the proportional rank do not solve the problem by themselves" says a little too much, since (3) is open.

**F4. A reference to a text that is not public.** "What is not proved": "for all groups see `NOTE-FIRST-PART-IN-ALL-GROUPS.md`". When this report was written, this file was not public, and the public notes [W] and [Q] said that statement (I) was open for groups which are neither torsion-free nor of bounded exponent. Either that note appears at the same time, or the half sentence has to be omitted. (The proposal, Section 4, says the same.)

**F5. Credits (should be added).**

1. *Lemma 3.1(b), the rank of a sumset.* In additive combinatorics $`q(A)`$ is called the additive dimension $`\dim(A)`$. With an additional factor $`\log\dim(A+B)`$ the inequality $`\dim(A+B)\ll\dim(A)+\dim(B)`$ is in I. D. Shkredov, *Additive dimension and the growth of sets*, arXiv:2205.07296v1, (48) and Lemma 23, (49), where it is said to be basically contained in Section 8 of T. Schoen and I. D. Shkredov, *Additive dimension and a theorem of Sanders*, J. Aust. Math. Soc. 100 (2016), 124–144. The case of one element, $`\dim(A+x)\sim\dim(A)`$, which is used at the end of the first part of the proof of Proposition 3.3, is Theorem 32, (74), there. Lemma 3.1(b) has no logarithm. (For a sum of many sets Shkredov remarks that the logarithm is needed; this does not contradict Lemma 3.1(b), which is for two sets.) That a set with $`|A+A|\le D|A|`$ has $`\dim(A)\le C(D)\log|A|`$ is known, too (Theorem 1.1 of Schoen and Shkredov, Theorem 1 in arXiv:1404.2044v1, quoted there from earlier work).
2. *The selection in the proofs of Corollary 2 and Proposition 3.3.* A random subset, from which the support of a maximal system of relations is removed, is the method of Bourgain and Pisier. Section 7 says this only for Lemma 3.2.
3. *Lindström's construction.* The name is right, but [TR], Remark 2, does not mention it, and the note gives no source: B. Lindström, *On a combinatory detection problem I*, Magyar Tud. Akad. Mat. Kutató Int. Közl. 9 (1964), 195–207 (open access at real.mtak.hu/189070): a detecting matrix with $`2^k-1`$ rows and $`k2^{k-1}`$ columns. Independently: D. G. Cantor, W. H. Mills, Canad. J. Math. 18 (1966), doi:10.4153/CJM-1966-007-2.
4. *Ginibre's inequality.* The same proof is in Section 3 of [Q]; Section 5 there has the reference (Comm. Math. Phys. 16 (1970), 310–328).

**F6. Small points of wording.**

1. Section 5, last sentence: the case of unbounded $`q(A)/\mathrm{rank}\langle A\rangle`$ "remains open". Say "remains open in general": Corollary 5 with its example settles certain sets of exactly this kind. In the same sentence "free groups" should be "free abelian groups".
2. "In plain words": "In ℤ there are no finite subgroups" should be "no finite subgroup except {0}".
3. "What is not proved", last sentence: "in a counterexample" should be "in a counterexample in a torsion-free group" (Proposition 6.2).
4. Section 0, "The following results are used": the list is not complete. Also used are [SF], Facts 1 and 2, Proposition C and Theorem B; [QR], Lemmas 2.1(b) and 2.3 and (3.1); [SD], Theorem 1 and (5.2); [T], Theorem 2; the theorems of Pisier and Drury. They are quoted where they are used; one sentence should say so. None of them depends on Theorem Q; where one of them is combined with it ((0.1), Theorem 2, (6.1)), the note says this.
5. Proposition 6.1, proof: the letter $`a`$ is used for the fixed character and for the summation index in $`h`$.
6. "In plain words", on Theorem 2: "injective on the sums of $`Cq(T)`$ elements" of $`T\cup(-T)\cup\{0\}`$.
7. The file uses `$…$`, with 61 lines that contain `\{`. The public notes use the form with backticks, because GitHub removes such backslashes. The file has to be converted before publication.

**F7. The proposal for the sheet** needs F1 and F2. In addition the present item on sets of small doubling should point to the new one, since its bound is improved. Corrected sentences are in Section 5.

## 2. The critical points

**(a) Theorem 2.** From $`T`$ alone one gets $`M\le C_1q(T)`$ with $`|(M-1)T_0|\ge\frac45|MT_0|`$: this is the proof of [SF], Proposition C(b), with $`c=\frac15`$, where $`S'=jT_0`$, $`S=(j+1)T_0`$, $`0\le j<uq`$. I recomputed: $`\int|D_S|^2=|S|`$; $`\hat\kappa(\chi)=|S\cap(S+\chi)|/|S|`$, with $`\hat\kappa(0)=1`$; $`\{\hat\kappa\ne0\}=S-S=2MT_0`$, because $`S=-S`$; $`\hat V=1`$ on $`T_0`$; $`\|D_{S'}/|S'|-D_S/|S|\|_2^2=\frac1{|S'|}-\frac1{|S|}`$ because $`S'\subset S`$; $`\|V-\kappa\|\le\frac12`$, $`\|\rho\|\le2`$, $`\hat\rho=1/\hat\kappa`$ on $`T_0`$. Only $`\kappa`$ has to be positive (transport of $`P_\delta`$); $`V`$ and $`\rho`$ are not. The hypotheses of [TR], Theorem 1, hold with $`\Lambda''=T`$. Transferred are the maximum norm on $`C_F`$, the Sidon constant and $`N_\delta`$, in both directions; $`N_\delta`$ loses 2 in one direction and 4 in the other. Injectivity is needed on $`2MT_0`$, and this is what is assumed. The paragraph on $`U_s(A)`$ is right: $`q(A)+1\le s`$ and $`4M\le4C_1q(A)\le s`$. Corollary 6: [TR], Fact 3, and [QR], Theorem 1, are used correctly; $`C/\log2\ge1`$ is the constant in (R).

**(b) Section 5.** *Lemma 5.1.* All numerical inequalities hold for $`b\ge2`$, $`0<\tau\le\frac12`$. The lower bound for $`f_Y(0)`$ is the pair count of [Q], Step 2, averaged over a random index set with $`p=2\mathrm e^{-b}<1`$. The count of steps and the bound for $`\log f_Y(0)`$ follow as stated. *Remark:* the formulas for $`p''`$ and $`w`$ are right, and $`\hat w(0)\in[\frac12,\frac32]`$ gives the factors 2 and $`\frac23`$. *Proposition 5.2:* Poisson summation on the lattice $`N`$ of rank $`m-r`$, the equality of the covolumes of $`ℤ^m\cap V`$ and $`ℤ^m\cap V^\perp`$, and Hadamard's inequality are used correctly; $`m\ge2r`$ gives $`m-r\ge m/2`$, and $`m\ge1`$ is used in the last line. The hypotheses hold in the two cases named after the proposition for large n and N. *What is not proved there is marked:* the claim on random letters in $`ℤ/p`$ is quoted from one of the AI agents whom the author had asked ("a referee" in the audited version). It is correct. With $`\theta=\sum_k\mathrm e^{-bk^2}`$, $`\theta_2=\sum_k\mathrm e^{-2bk^2}`$ and $`\theta^m\approx p`$ one has $`𝔼 f(0)\approx1+\theta^m/p`$, and for $`a\ne0`$ $`𝔼 f(a)\approx\theta^m/p`$ and $`\mathrm{Var}f(a)\lesssim\theta_2^m/p\to0`$, because for $`a\ne0`$ two vectors which are linearly dependent mod p can both represent $`a`$ only if they are equal mod p. *Proposition 5.3:* right, with $`k\log2>2.7\,r\log y>r\log(\frac43y\log y+1)`$ for $`y\ge3`$. The paragraph after it needs only $`2C_1q(A'')\ge3`$.

**(c) Proposition 6.1.** $`\Gamma`$ torsion-free is equivalent to $`G`$ divisible, so $`(u,v)\mapsto(u+v,u-v)`$ is onto and preserves Haar measure. The expansion gives squares with nonnegative coefficients for all $`J_a\ge0`$, so the monotonicity used in Proposition 6.2 is covered. $`F'(0)=0`$ needs $`0\notin A`$, and this is assumed. If $`F''<2\beta D/s_0^2`$ on $`(0,s_0)`$, then $`F(s_0)<\beta D`$; so $`s`$ exists in the open interval.

**(d) Proposition 6.2.** The order of the choices is $`\Lambda\to(K_1,C_7)`$; $`\tau\to s_0,s_1,\kappa\to(\delta,\Phi)\to\beta_0\to c_1=\beta_0s_1^{-2}`$; $`K_\ast\to k_0\to A_0\to H\to A_{\rm e}\to A\to s`$. No constant is used before it is chosen, and $`K_1`$ does not depend on $`\tau`$. [SF], Theorem B, is quoted correctly: the normalisation of the Gaussian variables is the same (real and imaginary parts standard normal, so $`\sigma=1`$ in [QR], Lemma 2.1(b), and $`C_6=25C_2`$), $`d\ge1`$ is arbitrary, $`3\kappa^2=s_1`$, and (F) holds for $`\langle B\rangle`$ with an absolute constant. [QR], Lemma 2.3, is quoted correctly and gives $`q(H)\le2\tau^{-2}s_0d`$, since $`D(g)\le s_0d-F(s_0)\le s_0d`$. $`|A_{\rm e}|\le\frac14|A_0|`$, $`K\ge\frac38K_0`$, $`\frac sK\le\frac23\frac{s_0}{K_0}`$ and $`D\le\frac83C_6q(A)`$ are exact. In (ii) one needs $`K\ge2K_1s_1^2/\beta_0`$, and $`|C_s|\le1`$ holds because it is a covariance of functions with values in $`[-1,1]`$.

**(e) (M).** The implication is right. $`F`$ formed with $`D=C_6q(B)`$ at $`s_0/C_6`$ equals $`F`$ formed with $`D=q(B)`$ at $`s_0`$, so (6.1) gives $`F(s_0)>C_6\beta_0\,q(B)`$. The order $`s_0\to\beta\to c\to L=1/c\to(K_2,R)\to k(\cdot)`$ is consistent exactly because $`c`$ does not depend on $`R`$, as the note says. *Second caution:* right. *First caution:* it is marked as not proved. It is plausible, also with "larger than 1": for every $`A\subset\{1,\dots,N\}`$ and $`sq(A)\ge1`$ one has $`F(s)\ge sq(A)-\log N-\frac12\log(sq(A))-C`$ (integrate only over $`|x|\le(sq(A))^{-1/2}/N`$), and for random sets of $`K\log N`$ elements one expects $`q(A)\approx\log N/\log3`$, which leads to the constant $`\log3=1.09\ldots`$. I have no proof of the last point.

**(f) Summaries.** "This improves Corollary 2 of `NOTE-SETS-OF-SMALL-DOUBLING.md` by the factor (log(2+log N))²" is correct: (1.1) there is $`m\le C(\log|A|\cdot\log(2+\log|A|))^2`$. "Corollaries 3 and 4 are not new" is correct: for $`R_1=5`$ the set $`X`$ is quasi-independent modulo $`[-2N,2N]`$, and $`\log(N+1)<2\log N`$ for $`N\ge2`$. The list of the places where Theorem Q is used is correct. For the rest see F1, F2, F4 and F6.

## 3. Second derivations

### 3.1 The inequality (1.1) in one step, without Lemma 3.2 and without the first part of Corollary 2

Let $`\Gamma`$ be torsion-free, let $`K,R`$ be the numbers of Corollary 1 for $`L=2C_3`$, $`q=q(H)\ge1`$, $`Y`$ as in (1.1), and $`Q\subset Y`$ quasi-independent with $`r=q(Y)\ge1`$ elements. For $`n\inℤ^Q`$ let $`s(n)`$ be the number of the $`x`$ with $`n_x\ne0`$. Call $`n\ne0`$ *bad* if $`|n_x|\le R`$ for all $`x`$ and $`\sigma(n)\in R|n|H_0`$; relations $`\sigma(n)=0`$ are included.

*Step 1 (weighted count).* Let $`0<\theta\le1/(2R)`$. The function $`\prod_{a\in Q}(1+2\theta\sum_{k=1}^R\mathrm{Re}(ka))`$ is nonnegative, so its Fourier coefficient at any $`w\in\Gamma`$ is at most its integral. As in the proof of Lemma 3.2 (Hölder, and $`g\mapsto kg`$ preserves Haar measure) the integral is at most $`\exp(2\theta^2R^2r)`$. Hence
```math
\sum_{|n_x|\le R,\ \sigma(n)=w}\theta^{s(n)}\le\mathrm e^{2\theta^2R^2r}\quad(w\in\Gamma),\qquad\sum_{n\text{ bad},\ |n|=l}\theta^{s(n)}\le|RlH_0|\,\mathrm e^{2\theta^2R^2r}.
```

*Step 2 (random subset).* By (0.1) there is $`C_R\ge1`$ with $`|RlH_0|\le\mathrm e^{l/R}`$ for $`l\ge C_Rq`$. Let $`\theta=1/(240R^3)`$, $`p=\theta/\mathrm e^2`$, and let $`Q'\subset Q`$ contain each element independently with probability $`p`$. Suppose $`r\ge8C_Rq/p`$ and put $`l_0=pr/8\ge C_Rq`$. As $`s(n)\ge|n|/R`$, the mean number of the bad $`n`$ with $`|n|\ge l_0`$ and support in $`Q'`$ is
```math
\sum p^{s(n)}\le\mathrm e^{2\theta^2R^2r}\sum_{l\ge l_0}\mathrm e^{-2l/R}\mathrm e^{l/R}\le2R\exp\Bigl(\frac{\theta r}R\Bigl(\frac1{120}-\frac1{8\mathrm e^2}\Bigr)\Bigr)\le2R\,\mathrm e^{-0.008\,\theta r/R},
```
which is smaller than $`\frac14`$ for $`r\ge r_1(R)`$. By Chebyshev's inequality $`|Q'|<pr/2`$ has probability at most $`4/(pr)\le\frac12`$, if $`r_1(R)\ge8/p`$. Fix $`Q'`$ with $`|Q'|\ge pr/2`$ such that all bad $`n`$ with support in $`Q'`$ satisfy $`|n|<pr/8`$.

*Step 3 (a longest bad vector).* Let $`n`$ be a bad vector with support in $`Q'`$ and $`|n|`$ maximal ($`n=0`$ if there is none), and $`Q_2=Q'\setminus\mathrm{supp}\,n`$. If $`n'`$ is bad with support in $`Q_2`$, then $`n+n'`$ is bad and longer, a contradiction. So $`Q_2`$ is $`R`$-free modulo $`H`$ in the sense (a), and $`|Q_2|\ge\frac38pr\ge q`$.

*Step 4.* With $`H_x=(\Lambda-x)\cap H`$ Corollary 1 gives $`q(\bigcup_{x\in Q_2}(x+H_x))>2C_3|Q_2|`$. Lemma 3.1(b) bounds the same number by $`C_3(|Q_2|+q)\le2C_3|Q_2|`$. This is a contradiction. Hence $`q(Y)\le\max(r_1(R),8C_R/p)\,q(H)`$. $`\square`$

*Lemma 3.1(b) once more, with Theorem Q:* if $`Q\subset X+H`$ is quasi-independent, $`k=|Q|`$ and $`E=X\cup H`$, the $`2^k`$ subset sums lie in $`2kE_0`$; so $`k\log2\le97q(E)(3+\log_2^+(2k/q(E)))`$ and $`k\le Cq(E)\le C(q(X)+q(H))`$. (1.2) follows from (1.1), this lemma and [T], Theorem 2, which is quoted correctly. For intervals (3.1) replaces (0.1): $`|kH_0|\le2kN+1`$ gives it with $`q_1=C\log N`$.

### 3.2 Proposition 3.3

Let $`V=2A-2A`$, $`Q\subset Y+a_0`$ quasi-independent, $`r=|Q|\ge64`$. Call $`0\ne n\in\{-1,0,1\}^Q`$ bad if $`\sigma(n)\in2|n|A-2|n|A`$. The Riesz product $`\prod_{a\in Q}(1+\mathrm{Re}\,a)\ge0`$ has integral 1, so its coefficients $`\sum_{\sigma(n)=w}2^{-|n|}`$ are at most 1 for all $`w\in\Gamma`$. With [SD], (5.2), this gives $`\sum_{n\text{ bad},|n|=l}2^{-|n|}\le(2l)^{D^5}D^2|A|`$. If $`Q'\subset Q`$ contains each element with probability $`\frac18`$, the mean number of the bad $`n`$ with $`|n|\ge l_0`$ and support in $`Q'`$ is at most $`\sum_{l\ge l_0}4^{-l}(2l)^{D^5}D^2|A|<\frac14`$ for $`l_0=\lceil C(D)\log|A|\rceil`$, and $`|Q'|<\frac r{16}`$ has probability at most $`\frac{28}r<\frac12`$. Remove from a good $`Q'`$ the support of a longest bad vector; it has fewer than $`l_0`$ elements. The rest $`Q_2`$ supports no bad vector (as in Step 3 above). As $`0\in V`$, it is quasi-independent modulo $`V`$, and [SD], Theorem 1, for $`L=1`$ gives $`|Q_2|\le\log|A|`$. So $`r\le16(l_0+\log|A|)`$. The passage from $`Y+a_0`$ to $`Y`$, the bound $`q(A)\le C(D)\log|A|`$ and the end are as in the note. $`\square`$

### 3.3 Theorem 2 without [TR], Theorem 1

*Norms.* Let $`p=\sum_{k\in F}a_kk`$, $`f=\sum_{k\in F}a_k\varphi(k)`$, and for $`y\in G''`$, $`g\in G`$ let $`A_y(g)=\sum_{s\in S}s(y)\overline{\varphi(s)(g)}`$ and $`B_y(g)=\sum_{s\in S'}s(y)\overline{\varphi(s)(g)}`$. Then $`|S'|^{-1}A_y\overline{B_y}=\sum_{k\in S-S'}\hat V(k)\,k(y)\,\overline{\varphi(k)}`$. As $`\hat V=1`$ on $`F`$ and $`\varphi`$ is injective on $`2MT_0\supset S-S'`$, $`p(y)=\int_Gf\,|S'|^{-1}A_y\overline{B_y}\,dg`$. As $`\varphi`$ is injective on $`S`$, $`\|A_y\|_2\|B_y\|_2=(|S||S'|)^{1/2}`$. So $`\|p\|_\infty\le(|S|/|S'|)^{1/2}\|f\|_\infty\le\frac{\sqrt5}2\|f\|_\infty`$. The other inequality is trivial.

*Measures.* For $`\nu\in P_\delta(G'')`$ let $`w(g)=|S|^{-1}\int|\sum_{s\in S}\overline{s(y)}\varphi(s)(g)|^2d\nu(y)\ge0`$. Its coefficient at $`\chi`$ is the sum of $`\hat\kappa(k)\hat\nu(k)`$ over the $`k\in2MT_0`$ with $`\varphi(k)=\chi`$; by injectivity this is at most one term, it is 1 for $`\chi=0`$ and at most $`\delta`$ in modulus for $`\chi\ne0`$. So $`w\,dg\in P_\delta(G)`$. For $`p\in C_F`$, $`\|p\|_\infty\le1`$, the polynomial $`\sum a_k\hat\kappa(k)^{-1}\varphi(k)`$ has norm at most $`\|\rho\ast p\|_\infty\le2`$, and its integral against $`w\,dg`$ is $`\int p\,d\nu`$. This is $`N_\delta(F)\le2N_\delta(\varphi(F))`$. In the same way $`\nu\in P_\delta(G)`$ gives the density $`\sum_k\hat\kappa(k)\hat\nu(\varphi(k))k\ge0`$ in $`P_\delta(G'')`$, and with $`\rho\ast p`$, whose norm is at most $`2\cdot\frac{\sqrt5}2\|f\|_\infty`$, one gets $`N_\delta(\varphi(F))\le\sqrt5\,N_\delta(F)\le4N_\delta(F)`$. $`\square`$

## 4. Literature

*What I searched:* web searches (31 December 2026) for the numbers of elements of sets with A(E) = B₀(E), of Sidon, Λ(p), p-Sidon, UC, Rosenthal and Riesz sets in intervals, progressions, cosets and translates; for the mesh condition; for the additive dimension of sumsets; for detecting matrices. I read the following only at the places named.

* *Sidon sets:* at most $`8\mathrm eB^2\log N`$ elements in every arithmetic progression with $`N\ge2`$ terms, B being the Sidon constant (W. Rudin, *Trigonometric series with gaps*, J. Math. Mech. 9 (1960), 203–227, Theorem 3.6 and its corollary; he names S. B. Stečkin and H. Helson, too). With Pisier's theorem this type of argument gives the bound $`C\log N`$ for the number of rich intervals ([SD], Remark 1). The mesh condition: J.-P. Kahane, arXiv:0709.4383v1, (1.3).
* *Sets with (S):* J. Bourgain, preprint IHES/M/85/11 (1985), Section 6, Proposition 16, on the arithmetical diameter of finite subsets. It limits the number of elements in one interval; for one interval [T], Corollary 3, is better. Nothing there on the number of intervals.
* *Λ(p) sets:* K. E. Hare, *Arithmetic properties of thin sets*, Pacific J. Math. 131 (1988), 143–155, Corollary 2.3. *p-Rider sets:* D. Li, H. Queffélec, L. Rodríguez-Piazza, arXiv:0912.4214v1, Proposition 1.6(c): $`|\Lambda\cap[1,N]|\le C(\log N)^{p/(2-p)}`$.
* *Rosenthal and Riesz sets:* no bound is possible. The positive integers are a Riesz set, and Rosenthal sets may contain arbitrarily long intervals (stated in S. Neuwirth, *Two random constructions inside lacunary sets*, Ann. Inst. Fourier 49 (1999), 1853–1867, Section 1, with a reference to H. P. Rosenthal).

I found no statement on the number of intervals, or of translates of a finite set, that contain many elements of a set with (S). This does not prove that Corollary 2 is new. The restriction in Section 7 of the note ("new" means: not in the notes of this collection) should stay; F5.1 can be added.

## 5. The proposal, sentence by sentence

*Introduction ("Why not Corollaries 3 and 4")*: correct.

*Section 1, in words.* Sentences 1 to 3 (integers) are correct; for Sidon sets add "if K is large enough" ([SD], Remark 1). "The same holds ..." is not correct as it stands (F2). "no signed sum of j of the elements x is a sum of Rj elements ±h" is not the proved condition (F1). The remaining sentences are correct. *Corrected text from the bracket on:*

> (For Sidon sets there are at most C log N, if K is large enough; the bound known here before had an additional factor (log(2 + log N))².) In all groups the same bounds hold for pairwise disjoint translates of a finite set A with |A| ≥ 2 and |A+A| ≤ D|A|, with log|A| in place of log N; here K and C depend on Λ and D. In torsion-free groups they hold for pairwise disjoint translates of any finite set H that contains an element different from 0, with K and C depending only on Λ and with q(H) in place of log N, where q(H) is the largest number of elements of a quasi-independent subset of H (no sum with coefficients −1, 0, 1, not all 0, is 0). The last statement uses a theorem on layered sets in which the subgroup is replaced by a condition on lengths: no signed sum of j ≥ 1 of the elements x, in which an element may be repeated up to R times, is a sum of at most Rj elements ±h (a second version has no repetitions, but a longer length). By the same theorem (S) implies the Sidon property for some sets of 0-1 words of unbounded length near the points of a random code. The question for the integers stays open; what is missing is the second half of the method, on sets with many relations.

*Section 1, LaTeX.* The same two corrections (I could not compile it here):

```latex
\item\label{i:rich} \emph{Intervals with many elements} (\texttt{NOTE-}\allowbreak\texttt{LAYERED-}\allowbreak\texttt{SETS-}\allowbreak\texttt{WITHOUT-}\allowbreak\texttt{SUBGROUPS.md}, Corollary~2 and Proposition~3.3). Let \(\Lambda\subset\Z\) have (S). There are \(K\) and \(C\) such that for every \(N\ge2\) those of the intervals \([jN,(j+1)N)\), \(j\in\Z\), that contain \(K\) or more elements of \(\Lambda\) contain together at most \(C(\log N)^2\) elements of \(\Lambda\); so there are at most \(C(\log N)^2\) such intervals (for Sidon sets at most \(C\log N\), if \(K\) is large enough). Likewise the factor \(\log(2+\log|A|)\) in (\ref{i:doubling}) can be omitted, in all groups. If \(\Gamma\) is torsion-free, there are \(K\) and \(C\), depending only on \(\Lambda\), such that for every finite \(H\subset\Gamma\) with \(q(H)\ge1\) all translates \(x+H\) that contain \(K\) or more elements of \(\Lambda\) contain together at most \(C\,q(H)^2\) elements of \(\Lambda\), and at most \(C\,q(H)^2\) of them are pairwise disjoint; \(q(H)\) is the largest size of a quasi-independent subset of \(H\). The proof of this statement uses a form of (\ref{i:layered}) without a subgroup: it is enough that no signed sum of \(j\ge1\) elements of \(X\), in which an element may be repeated up to \(R\) times, is a sum of at most \(Rj\) elements \(\pm h\) (a second version has no repetitions, but a longer length; the exact conditions are in the note). For certain sets of words in \(\{0,1\}^n\), \(n\to\infty\), of unbounded length, near the points of a random code, (S) implies the Sidon property.
```

In item (\ref{i:doubling}) of the sheet add after the bound: "(the factor $`\log(2+\log|A|)`$ can be omitted, see (\ref{i:rich}))".

*Section 2* (for [W], end of Section 3 (d)): correct. "its Section 6 states what would be enough" should be "its Section 6 states what would be enough for torsion-free groups", since (M) is formulated for these.

*Section 3* (for [SD]): correct; C depends on Λ and D as in Corollary 2 there. It does not contradict Remark 5 there, which speaks only of arguments that use nothing but the form of the elements of Q.

*Section 4*: see F4.

## 6. Computations (evidence, not part of a proof)

* Lemma 5.1: greedy clouds for 60 random sets in ℤ/p, b = 2 and 3, three values of τ; the three inequalities hold (largest m/(12b e^b q): 0.034). The lower bound for f(0) was also tested for arbitrary sequences of letters in {0,1}³.
* Proposition 5.2: 437 cases with exact kernel lattices: covolumes, Hadamard's bound, the Poisson lower bound and the conclusion. Proposition 5.3(b): the elementary inequality for r < 400 and eight values of l; q({0,1}³) = 4.
* Proposition 6.1: covariances for 300 random measures on 𝕋, monotonicity in the coefficients, existence of s in 50 cases. Proposition 6.2: the chain of constants in exact rational arithmetic.
* Theorem 2: 40 random sets in ℤ and ℤ² with homomorphisms to ℤ/p that are injective on 2MT₀; smallest quotient of the norms 0.99.
* Section 3.1, Step 1: 993 cases by complete enumeration. Random letters in ℤ/p, p up to 10⁶: f(0) between 1.9 and 2.4, and f(a) close to its mean for most a. The examples in F2 (n ≤ 20) and F3 (bound for n < 40, kernel sums for n = 2, 3).

## 7. What I did not check

The proofs of the quoted theorems of the other notes. The first caution after (M). The example after Corollary 5 and Corollaries 3 to 5 were read, but belong to the other auditor. The papers in Section 4 were read only at the places named; the search was short.
