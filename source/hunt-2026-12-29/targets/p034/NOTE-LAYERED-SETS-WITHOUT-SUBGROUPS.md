*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). This note does not answer the question of P034, whether every set Λ with A(Λ) = B_0(Λ) is a Sidon set, for the integers or for any other group in which it was open. Statement (II) of `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md`, on finite sets with many relations, is not proved here either; both stay open. What is proved are partial results on this second half of the problem. The theorem on layered sets (`NOTE-LAYERED-SETS.md`), in which a subgroup occurs, is proved with a metric condition in place of the subgroup (Theorem 1). It follows that in a torsion-free group a set Λ with A(Λ) = B_0(Λ) has many elements only in few pairwise disjoint translates of any given finite set (Corollary 2). (`NOTE-SOFT-LAYERS.md`, by another author of this collection, contains Corollary 2 for all groups; see Remark 1.1.) For the integers: there are K and C such that for every N ≥ 2 at most C (log N)^2 of the intervals [jN, (j+1)N) contain K or more elements of Λ; this improves Corollary 2 of `NOTE-SETS-OF-SMALL-DOUBLING.md` by the factor (log(2 + log N))^2, and Proposition 3.3 removes this factor for sets of small doubling in all groups. For certain sets of words without signs of unbounded length the answer to the question is yes (Corollary 5). Corollaries 3 and 4, on sets of integers, are not new; they follow also from Theorem 1 of `NOTE-SETS-OF-SMALL-DOUBLING.md`. The theorem of `NOTE-QUESTION-Q.md` is used only in Corollary 2 (not for intervals; the proof in `NOTE-SOFT-LAYERS.md` does not use it at all), Theorem 2, Corollary 6, Proposition 6.2 and one remark in Section 6; Theorem 1, Corollaries 1, 3, 4 and 5, Lemmas 3.1, 3.2 and 5.1 and Propositions 3.3, 5.2, 5.3 and 6.1 do not depend on it. Four other AI agents, whom the author had asked to look for errors, read parts of the text before it was audited (Section 7 says what they checked and what is due to them). Then two other AI agents, who had no part in writing the text, audited it in a hostile way: Sections 0 to 3, that is, Theorem 1 with its corollaries (`AUDIT-LAYERED-SETS-WITHOUT-SUBGROUPS-1.md`); Sections 4 to 7, that is, Theorem 2, the Gaussian clouds and what is missing for (II), and again Corollary 2 and Proposition 3.3, and the credits (`AUDIT-LAYERED-SETS-WITHOUT-SUBGROUPS-2.md`). Both verdicts are VALID WITH MINOR FIXES: no error and no gap was found in a numbered statement or in its proof. The fixes are carried out; they concern wording, a bound that was missing in the summary at the end of Section 5, references and credits. The reports contain second derivations of the critical steps, written with knowledge of the text; there is no independent (blind) reconstruction. Added after the audits, and not covered by them, are only Remark 1.1, a comparison with `NOTE-SOFT-LAYERS.md`, and the other sentences that mention that note; they contain no new result. The text is not refereed, and no human has checked it. sha256 of the audited version: 1653f278bc2e35d5333fec1bb580a70cd657f4984d14b3a1d7d7793202733e9f.*

# Layered sets without subgroups

**In plain words.** Let Λ be a set of characters with $`A(\Lambda)=B_0(\Lambda)`$ (property (S)); must it be a Sidon set? This is a question of Pigno and Saeki; for $`\Gamma=ℤ`$ it is open. In groups of bounded exponent the answer is yes, and the proof ends with "layered sets": many elements x which are independent modulo a subgroup, and for each of them many elements x+h of Λ with h in the subgroup; (S) forbids this. The only finite subgroup of ℤ is {0}. Theorem 1 replaces the subgroup by a metric condition: it is enough that no signed sum of j ≥ 1 elements x, in which an element may be repeated up to R times (with the same sign), is a sum of at most Rj elements ±h, where R is a constant (version (a) below; in version (b) no element is repeated, but Rj is replaced by $`Rj(1+\log^+(|X|/j))`$, where X is the set of the x); nothing is assumed on the structure of the set of the h.

*Consequences.* Let Λ ⊂ Γ have (S), where Γ is torsion-free, for example $`\Gamma=ℤ`$. For every finite set H the set of the x for which x+H contains at least K elements of Λ is small: its largest quasi-independent subset has at most C times as many elements as the one of H, and all these translates x+H together contain at most $`C\,q(H)^2`$ elements of Λ (Corollary 2; q(H) is the size of the largest quasi-independent subset of H). For the integers this says that at most $`C(\log N)^2`$ of the intervals $`[jN,(j+1)N)`$ contain K or more elements of Λ. Corollary 5 describes a class of sets for which the answer to the question is yes; it contains sets of words without signs of unbounded length, near the points of a random code in $`\{0,1\}^n`$. Corollaries 3 and 4 show how Theorem 1 works for sets of integers near lacunary points; they were known in this collection. Theorem 2 shows that a homomorphism transfers a finite set T with the constants 2 and 4 as soon as it is injective on the sums of $`Cq(T)`$ elements of $`T\cup(-T)\cup\{0\}`$. Section 5 discusses whether Gaussian clouds together with proportional rank are enough: two natural ways to use them fail for $`\{0,1\}^n`$ and $`\{1,\dots,N\}`$, a third one remains open.

**What is not proved:** statement (II) of [W], Section 3, and the question itself for ℤ. The first half of the method, statement (I) of [W], holds in all torsion-free groups ([SF], Theorem B, with [Q]); for all groups see `NOTE-FIRST-PART-IN-ALL-GROUPS.md`. Section 6 says what is missing for the second half; it also shows that in a counterexample in a torsion-free group a certain mass of captured elements must be spread over many elements with small correlations (Proposition 6.2).

## 0. Conventions, and the results that are used

G is a compact abelian group, Γ its discrete dual, written additively; the elements of Γ are functions on G, and 0 ∈ Γ is the constant 1. $`\hat\nu(\gamma)=\int\overline\gamma\,d\nu`$; dg is Haar measure. $`𝕋=\{|z|=1\}`$. For $`u\inℂ`$: $`u^{(1)}=u`$, $`u^{(-1)}=\bar u`$, $`\psi(u)=u/\max(1,|u|)`$. log is the natural logarithm, $`\log^+=\max(0,\log)`$, $`\log_2^+=\max(0,\log_2)`$.

(S), quasi-independent sets, q(A), P<sub>δ</sub> and $`N_\delta(F)`$ are as in [QR], Section 0; S(F) is the Sidon constant of F. $`[\![F]\!]=\int\|\sum_{\gamma\in F}\omega_\gamma\gamma\|_\infty d\omega`$ with independent ω<sub>γ</sub>, uniformly distributed on 𝕋.

For a finite set H ⊂ Γ let $`H_0=H\cup(-H)\cup\{0\}`$, and for a real number k ≥ 0 let $`kH_0`$ be the set of the sums of ⌊k⌋ elements of H<sub>0</sub>, repetitions allowed ($`0H_0=\{0\}`$). Since $`0\in H_0`$, $`kH_0`$ increases with k, and $`kH_0\pm lH_0\subset(k+l)H_0`$ for integers k, l.

For a finite set X ⊂ Γ and $`n\inℤ^X`$ let $`|n|=\sum_x|n_x|`$ and $`\sigma(n)=\sum_xn_xx`$.

For a probability measure μ on G with a bounded density f let $`D(\mu)=D(f)=\int f\log f\,dg`$ be the relative entropy; so $`0\le D(f)\le\log\|f\|_\infty`$. (The letter D has other meanings, too; they are defined where they occur.) "A reader" means in this text one of the four AI agents who read it before the audits.

The following results are used. *Facts 1 to 4 do not depend on Theorem Q.* Some other results are quoted where they are used: [SF], Facts 1 and 2, Proposition C and Theorem B; [QR], Lemmas 2.1(b) and 2.3 and (3.1); [SD], Theorem 1 and (5.2); [T], Theorem 2; [TR], Remark 2; theorems of Pisier and Drury. None of them depends on Theorem Q; where one of them is combined with it ((0.1), Theorem 2, (6.1)), this is said. (Corollaries 2 and 4 of [SL] are mentioned only for comparison; no proof uses them.)

* **Fact 1** (Bourgain; [LS], Lemma 0.1). If Λ has (S), then for every c > 0 there are $`\delta\in(0,1)`$ and a finite Φ ⊂ Λ with $`N_\delta(F)\le c`$ for all finite $`F\subset\Lambda\setminus\Phi`$.
* **Fact 2** (L. Rodríguez-Piazza; [QR], Theorem 2). $`[\![A]\!]^2\le C_2|A|\,q(A)`$ for finite nonempty $`A\subset\Gamma\setminus\{0\}`$, with an absolute constant $`C_2\ge1`$.
* **Fact 3** ([LS], Lemmas 2.1, 2.2, 4.1, 4.3 and Section 5; [QR], Section 6), as quoted in Section 2.
* **Fact 4** ([TR], Theorem 1 and Fact 3; [QR], Theorem 1), as quoted in Section 4.
* **Theorem Q** ([Q]). $`|q(T)\,T_0|\le\mathrm e^{97q(T)}`$ for every finite T ⊂ Γ with $`q(T)\ge1`$. *(By another author of this collection; two audits, `AUDIT-QUESTION-Q-1.md` and `AUDIT-QUESTION-Q-2.md`, are positive.)* **It is used only in Corollary 2 (not in the examples there), in Theorem 2, in Corollary 6, in Proposition 6.2 and in the remark that (M) would give a positive answer.** The other results, that is Theorem 1, Corollaries 1, 3, 4, 5, Lemmas 3.1, 3.2, 5.1 and Propositions 3.3, 5.2, 5.3, 6.1, do not use it. With [SF], Proposition C(a), it gives for all k ≥ 1 and $`q=q(T)\ge1`$

  $`\displaystyle |kT_0|\le\exp\bigl(97q\,(3+\log_2^+(k/q))\bigr):\qquad(0.1)`$

  for k ≤ q this is clear; for k > q let $`u=\lceil k/q\rceil\le2k/q`$; then $`|uqT_0|\le|qT_0|^{1+\lceil\log_2u\rceil}`$ and $`1+\lceil\log_2u\rceil\le2+\log_2u\le3+\log_2(k/q)`$.

## 1. Results on layered sets

**Definition.** Let R ≥ 2, X ⊂ Γ finite and nonempty, $`m=|X|`$, and H ⊂ Γ finite.

* (a) X is *R-free modulo* H if $`\sigma(n)\notin R\,|n|\,H_0`$ for all $`n\inℤ^X`$, n ≠ 0, with $`|n_x|\le R`$ for all x.
* (b) X is *R-free modulo H in the logarithmic sense* if $`\sigma(n)\notin R\,|n|\,\lambda_m(|n|)\,H_0`$ for all $`n\in\{-1,0,1\}^X`$, n ≠ 0, where $`\lambda_m(j)=1+\log^+(m/j)`$.

In (a) a signed sum of j elements of X, in which an element may be repeated up to R times, must not be a sum of Rj elements of H<sub>0</sub>. In (b) repetitions are not considered, but more is assumed on the length. Both properties pass from X to nonempty subsets, from H to subsets, and from R to smaller numbers. If H is contained in a subgroup Γ<sub>1</sub> and X is quasi-independent modulo Γ<sub>1</sub>, then (b) holds for every R; so Theorem 1 contains the theorem on layered sets in the form of [QR], Section 6. The condition (a) is meant for torsion-free groups; elements of small order are excluded by it.

**Theorem 1 (without Theorem Q).** *Let Λ ⊂ Γ have (S), and L ≥ 1. There are integers K ≥ 2 and R ≥ 2, which depend only on Λ and L, with the following property. Let X ⊂ Γ be finite and nonempty, let $`H_x\subset\Gamma`$ $`(x\in X)`$ be finite sets with $`|H_x|\ge K`$ and $`x+H_x\subset\Lambda`$, and let X be R-free modulo $`H=\bigcup_xH_x`$, in the sense (a) or in the sense (b). Then there is a nonempty set $`F'\subset\bigcup_x(x+H_x)\setminus\{0\}`$ with $`[\![F']\!]^2>L\,|X|\,|F'|`$.* (The condition of freeness for the vectors n with $`|n|=1`$ gives $`x\notin H_0`$, so $`0\notin x+H_x`$; hence "∖{0}" is automatic.)

**Corollary 1 (without Theorem Q).** *Let Λ have (S) and L ≥ 1. There are K, R, depending only on Λ and L, such that under the hypotheses of Theorem 1 $`q\bigl(\bigcup_x(x+H_x)\bigr)>L|X|`$. In particular: if A ⊂ Λ is finite, $`x+H_x\subset A`$, $`|H_x|\ge K`$ for all x ∈ X and $`|X|\ge q(A)/L`$, then X is not R-free modulo $`\bigcup H_x`$, neither in the sense (a) nor in the sense (b).*

**Corollary 2 (the number of rich translates; uses Theorem Q, except in the examples below).** *Let Λ ⊂ Γ have (S). There are integers K, B and a constant C, depending only on Λ, such that the following holds. Let H ⊂ Γ be finite with $`q(H)\ge1`$, and let X ⊂ Γ be a finite set with $`\sigma(n)\ne0`$ for all $`0\ne n\inℤ^X`$ with $`|n_x|\le B`$. If $`|\Lambda\cap(x+H)|\ge K`$ for all x ∈ X, then*
```math
|X|\le C\,q(H).
```

*If Γ is torsion-free, there are K and C, depending only on Λ, such that for every finite H ⊂ Γ with* $`q(H)\ge1`$
```math
q(Y)\le C\,q(H)\quad\text{for every finite set }Y\subset\{x\in\Gamma:|\Lambda\cap(x+H)|\ge K\},\qquad(1.1)
```
*and*
```math
|\Lambda\cap(Y+H)|\le C\,q(H)^2\quad\text{for these sets }Y.\qquad(1.2)
```
*In particular at most $`C\,q(H)^2`$ pairwise disjoint translates of H contain K or more elements of Λ.*

No relation between X (or Y) and H is assumed, and nothing is assumed on the structure of H. The number K must depend on Λ, even if Λ is a Sidon set (remark of the first auditor, with an example: `AUDIT-LAYERED-SETS-WITHOUT-SUBGROUPS-1.md`, Section 8, (4)). Examples:

*Intervals (without Theorem Q).* Let $`\Lambda\subsetℤ`$ have (S) and N ≥ 2. For $`H=\{0,\dots,N-1\}`$ we get: *those of the intervals $`[jN,(j+1)N)`$, $`j\inℤ`$, which contain K or more elements of Λ contain together at most $`C(\log N)^2`$ elements of Λ; so there are at most $`C(\log N)^2`$ such intervals. And $`q(Y)\le C\log N`$ for every finite set Y of integers x with $`|\Lambda\cap[x,x+N)|\ge K`$.* The best bounds for these numbers in this collection were $`C(\log N\cdot\log(2+\log N))^2`$ ([SD], Corollary 2 and its proof) and, implicitly in the proof there, $`C\log N\cdot\log(2+\log N)`$; in Remark 5 there it is explained why the argument used there cannot give more. For Sidon sets the number of these intervals is at most $`C\log N`$, if K is large enough ([SD], Remark 1).

*Sets of small doubling (all groups; without Theorem Q).* The same holds for the translates of a finite set A with $`|A|\ge2`$, $`|A+A|\le D|A|`$ in every discrete abelian group, with $`\log|A|`$ in place of log N and with K and constants which depend on Λ and D; the bound for the number of the translates is for pairwise disjoint translates. See Proposition 3.3 in Section 3. This removes the factor $`(\log(2+\log|A|))^2`$ from [SD], Corollary 2. It is due to a reader, and it does not use Theorem 1, but [SD], Theorem 1.

*Letters (without Theorem Q).* Let Γ be torsion-free. For n letters $`y_1,\dots,y_n\in\Gamma`$ (they need not be independent), r ≥ 1 and $`H=\{\sum c_iy_i:c\in\{-1,0,1\}^n,|c|\le r\}`$ we get $`q(Y)\le C\,n\log(2+r)`$. For instance, if $`\Lambda\subset\bigcup_n\{0,1\}^n`$ (in different groups $`ℤ^n`$) has (S), then the set of the $`a\in\Lambda\cap\{0,1\}^n`$ for which at least K elements of $`\Lambda\cap\{0,1\}^n`$ have Hamming distance at most r from a contains no quasi-independent set with more than $`C\,n\log(2+r)`$ elements, whereas for n ≥ 2 $`q(\{0,1\}^n\setminus\{0\})`$ is of the order $`n\log n`$ (see Section 5).

**Remark 1.1 (comparison with `NOTE-SOFT-LAYERS.md`; added after the audits).** On the same day another author of this collection wrote [SL]. There the subgroup is replaced by a probability measure J on G with a bounded density, the set of the h by $`\{\chi:|\hat J(\chi)|\ge\tau\}`$, and freeness by the condition that a certain relative entropy is at most $`\frac{\tau^2}{256}|X|`$; relations are allowed. The proof is different from the one in Section 2; it uses a coupling theorem of K. Marton. The two notes overlap at least in two places. [SL], Corollary 4, contains Corollary 2 (the first part with B = 1, since X is then quasi-independent): it holds in all groups, its proof does not use Theorem Q, and the constant C in (1.1) is $`2^{13}`$. It was added there after its author had seen a summary of the present note. [SL], Corollary 2, is Proposition 3.3 in another form, up to the constants; these two were found independently. ([SL] has two audits of its own, both VALID WITH MINOR FIXES.) How Theorem 1 here is related to Theorem 1 there is not discussed here.

**Corollary 3 (integers; also a consequence of [SD]; without Theorem Q).** *Let $`\Lambda\subsetℤ`$ have (S), and $`\varepsilon\in(0,1]`$. There are K and R<sub>1</sub>, depending only on Λ and ε, such that the following holds. Let N ≥ 2, and let $`x_1,\dots,x_m`$ be integers with*
```math
|x_1|\ge R_1N,\qquad|x_{i+1}|\ge3|x_i|\ (1\le i< m),\qquad|\Lambda\cap[x_i,x_i+N]|\ge K\ (1\le i\le m).
```
*Then $`m<\varepsilon\log N`$.*

Here the constant C of Corollary 2 is replaced by an arbitrary ε, at the price of lacunary x<sub>i</sub>. For a Sidon set the statement follows from $`|A|\le C_\Lambda q(A)`$ and Lemma 3.1(a) below, with K of the order 1/ε.

**Corollary 4 (a class of sets of integers; also a consequence of [SD]; without Theorem Q).** *Let $`E=\{x_1<x_2<\dots\}`$ be positive integers with $`x_{i+1}\ge3x_i`$, divided into disjoint finite nonempty sets $`E_1,E_2,\dots`$; let $`N_j\ge2`$ be integers and c > 0 with*
```math
|E_j|\ge c\log N_j\ \text{ for all }j,\qquad\frac{\min E_j}{N_j}\to\infty\quad(j\to\infty).
```
*Let $`\Lambda\subset\bigcup_j\bigcup_{x\in E_j}[x,x+N_j]`$, and suppose that there are integers $`k_j\ge0`$ and a constant C<sub>0</sub> with $`k_j\le|\Lambda\cap[x,x+N_j]|\le C_0k_j`$ for $`x\in E_j`$. Then the following are equivalent: Λ has (S); Λ is a Sidon set; $`\sup_jk_j<\infty`$.*

**Corollaries 3 and 4 are not new: they follow also from [SD], Theorem 1.** It says for $`\Gamma=ℤ`$: if X is quasi-independent modulo $`[-2N,2N]`$, then at most $`\frac1L\log(N+1)`$ elements x ∈ X satisfy $`|\Lambda\cap[x-N,x+N]|\ge K(\Lambda,L)`$. In Corollary 3 the set $`X=\{x_1,\dots,x_m\}`$ has this property already for $`R_1=5`$, because $`|\sigma(n)|\ge\frac12|x_1|>2N`$ for $`0\ne n\in\{-1,0,1\}^X`$; so for $`L=2/\varepsilon`$ we get $`m\le\frac\varepsilon2\log(N+1)<\varepsilon\log N`$. And Corollary 4 follows from Corollary 3. For intervals, and in general for sets H of small doubling, the hypothesis of [SD] is weaker than R-freeness (R ≥ 4). I give the two corollaries, with their proofs from Theorem 1, only as examples for the use of the condition (b). What Theorem 1 adds to [SD] is that nothing is assumed on the sets H<sub>x</sub>; this is needed for (1.1) and (1.2) with general H and for Corollary 5. For intervals (1.1) and (1.2) follow also from Proposition 3.3; the new point in this case is the selection of a subset of proportional size.

In Corollary 4 the position of the elements of Λ in the intervals plays no role. (For subgroups in place of the intervals this is Corollary E3 of [LS].) The rank condition of [QR] says nothing on such sets, because every nonempty subset of $`ℤ\setminus\{0\}`$ has rank 1.

**Corollary 5 (a class of sets in direct sums, and words without signs; without Theorem Q).** *Let $`\Gamma=\bigoplus_{j\ge1}\Gamma_j`$ with arbitrary abelian groups Γ<sub>j</sub>, let $`E_j,H_j\subset\Gamma_j`$ be finite nonempty sets and $`C_0\ge1`$, $`R_j\ge2`$ be such that*
```math
1\le q(H_j)\le C_0|E_j|,\qquad E_j\text{ is }R_j\text{-free modulo }H_j\text{ in the sense (a) or (b)},\qquad R_j\to\infty .
```
*Let $`\Lambda\subset\bigcup_j(E_j+H_j)`$, and suppose that there are integers $`k_j\ge0`$ with $`k_j\le|\Lambda\cap(x+H_j)|\le C_0k_j`$ for all $`x\in E_j`$. Then the following are equivalent: Λ has (S); Λ is a Sidon set; $`\sup_jk_j<\infty`$.*

*Example.* Let $`n\ge n_0`$, where n<sub>0</sub> is a (very large) number, and let $`H_n=\{h\in\{-1,0,1\}^n:|h|\le n^{1/3}\}\subsetℤ^n`$. *There is a set $`E_n\subset\{0,1\}^n`$ with $`\lfloor\frac1{20}n\log n\rfloor`$ elements which is $`(\log n)`$-free modulo H<sub>n</sub> in the sense (b)*; and $`q(H_n)\le C\,n\log n`$. So Corollary 5 applies to all sets $`\Lambda\subset\bigcup_{n\ge n_0}\{0,1\}^n`$ (in different groups $`ℤ^n`$) which consist of words with Hamming distance at most $`n^{1/3}`$ from E<sub>n</sub>, if for every n the numbers of the elements of Λ in the balls with the centres $`x\in E_n`$ and the radius $`n^{1/3}`$ are comparable, with a constant which does not depend on n. These are words without signs whose length is not bounded. The balls do not have small doubling, and no subgroup contains H<sub>n</sub> and separates the centres from the balls, because H<sub>n</sub> generates $`ℤ^n`$. (For special Λ, for instance if Λ contains the full balls, the theorem on layered sets with a subgroup is sufficient, as a reader remarked: choose subsets of the balls whose elements differ from x only in a fixed set of at most $`n^{1/3}`$ coordinates. One can perhaps treat the example also with the theorem on probability kernels in [SD], Theorem 2, and Gaussian weights; I have not worked this out.) If $`k_n\ge1`$ for infinitely many n, the rank condition of [QR] is violated, because $`\Lambda\cap\{0,1\}^n`$ then contains a quasi-independent set with $`\lfloor\frac1{20}n\log n\rfloor`$ elements (one from each ball), and the rank is at most n.

## 2. Proof of Theorem 1

The proof follows [LS], Section 5, and [QR], Section 6. New are the replacement of ψ by a polynomial and the estimate of the coefficients ((2.4) to (2.7), Lemma A). As in [LS] let $`\mathrm{ov}(H,H')`$ be the maximum of $`|(H+v)\cap sH'|`$ over v ∈ Γ, $`s=\pm1`$; "m-free" is defined in [LS], Section 2 (there m is not the number |X|; to avoid a conflict I write m<sub>1</sub> for it).

**Constants.** Let $`c_\ast=1/(50\sqrt L)`$, and let $`\delta\in(0,1)`$, Φ ⊂ Λ be as in Fact 1 for $`c=c_\ast`$; we may assume $`\Phi\supset\Lambda\cap\{0\}`$. Let $`m_1\ge2`$, $`\theta\in(0,1)`$, d<sub>0</sub> be the numbers of [LS], Lemma 4.1, for δ/3 in place of δ. This lemma says: *if $`(H_x)_{x\in I}`$ is a finite family of m<sub>1</sub>-free sets with $`|H_x|=d\ge d_0`$, $`\mathrm{ov}(H_x,H_{x'})<\theta d`$ for $`x\ne x'`$, $`\varepsilon_{xh}\in𝕋`$ and $`S_x=d^{-1/2}\sum_{h\in H_x}\varepsilon_{xh}h`$, then $`2^{-|I_0|}|\int\chi\prod_{x\in I_0}\psi(S_x)^{(e_x)}dg|\le\delta/3`$ for all nonempty $`I_0\subset I`$, $`e\in\{1,-1\}^{I_0}`$, χ ∈ Γ.* Let N<sub>1</sub> be the number of [LS], Lemma 4.3: Λ contains no set $`A_1+A_2`$ with $`|A_1|,|A_2|\ge N_1`$. Put $`\theta_1=\theta^2/9`$, $`M=2N_1(2/\theta_1)^{N_1}`$; choose an integer $`d\ge d_0`$ with $`\theta d\ge2N_1`$ and $`81M\theta^{-2}d^2\mathrm e^{-\theta d}\le\frac1{16}`$; put $`d_1=\lceil8d/\theta\rceil`$ and $`K=K_0(m_1,d_1)+|\Phi|+2`$, with K<sub>0</sub> from [LS], Lemma 2.1.

*The polynomial.* Let $`\eta=\min(\frac1{20},\frac\delta6)`$ and $`\omega(t)=1/\max(1,\sqrt t)`$; so $`\psi(u)=u\,\omega(|u|^2)`$. By the theorem of Weierstrass there is a real polynomial P<sub>1</sub> with $`|P_1-\omega|\le\eta/(2\sqrt d)`$ on $`[0,d]`$. Put $`P=P_1/(1+\eta/2)`$ and $`\tilde\psi(u)=u\,P(|u|^2)`$. For $`|u|\le\sqrt d`$ we have $`|uP_1(|u|^2)-\psi(u)|\le\eta/2`$, hence
```math
|\tilde\psi(u)|\le1,\qquad|\tilde\psi(u)-\psi(u)|\le\eta\qquad(|u|\le\sqrt d),\qquad\tilde\psi(\zeta u)=\zeta\tilde\psi(u)\quad(|\zeta|=1).\qquad(2.1)
```
Let $`D=2\deg P+1`$ and $`C_d=(2d+1)^D`$. Choose an integer ℓ ≥ 2 and then $`\alpha\in(0,\frac1{100}]`$ such that
```math
\frac{d+1}\ell\log\bigl(2\mathrm e(1+2\ell(D+1))\bigr)\le0.02,\qquad\alpha\log(2\mathrm eC_d\ell)\le0.02,\qquad\alpha\log(4\mathrm e/\alpha)\le0.01,\qquad\text{(2.1a)}
```
and let R be an integer with $`R\ge\max(2D/\alpha,\,\ell)`$; so $`R\ge200D`$. All these numbers depend only on Λ and L.

Suppose that $`X,(H_x)`$ satisfy the hypotheses with these K, R, but that
```math
[\![F']\!]^2\le L|X||F'|\qquad\text{for all nonempty }F'\subset\textstyle\bigcup_x(x+H_x)\setminus\{0\}.\qquad(2.2)
```
Let $`m=|X|`$. For $`x\ne x'`$ in X the vector $`n=𝟏_x-𝟏_{x'}`$ has $`|n|=2`$, so
```math
x-x'\notin4H_0\qquad(x\ne x'\text{ in }X),\qquad(2.3)
```
because $`2R\ge4`$.

**Choice of the fibres.** This is done as in [LS], 5.1, 5.2 and the paragraph "Overlaps" of 5.3 (see also [QR], Section 6). There X is quasi-independent modulo a subgroup Γ<sub>1</sub> which contains the H<sub>x</sub>; this is used only once, in 5.2, to see that certain elements are different. I repeat the steps.

*(a)* For each x omit from H<sub>x</sub> the elements h with $`x+h\in\Phi`$. At least $`K_0(m_1,d_1)`$ elements remain, and by [LS], Lemma 2.1, there are $`H^1_x\subset H_x`$ and $`v_x\in H_x`$ with $`|H^1_x|=d_1`$, $`x+H^1_x\subset\Lambda\setminus\Phi`$ and $`H^1_x-v_x`$ m<sub>1</sub>-free.

*(b)* Call $`x\ne x'`$ partners if $`\mathrm{ov}(H^1_x,H^1_{x'})\ge\theta d`$. *Every x<sub>0</sub> has fewer than M partners.* Let $`x_1,\dots,x_r`$ be partners of x<sub>0</sub>, and let $`v_i\in\Gamma`$, $`s_i=\pm1`$ be such that $`Q_i=\{h\in H^1_{x_0}:h+v_i\in s_iH^1_{x_i}\}`$ has at least θd elements. Then $`v_i\in2H_0`$. As in [LS], 5.2, counting the N<sub>1</sub>-element subsets gives a set $`Q\subset H^1_{x_0}`$ with N<sub>1</sub> elements, a sign s and a set J of at least $`\frac r2(\theta_1/2)^{N_1}`$ indices with $`Q\subset Q_i`$, $`s_i=s`$ for i ∈ J. Then $`x_i+sv_i+sQ\subset x_i+H^1_{x_i}\subset\Lambda`$ for i ∈ J. The elements $`x_i+sv_i`$, i ∈ J, are different: $`x_i+sv_i=x_{i'}+sv_{i'}`$ implies $`x_i-x_{i'}\in4H_0`$, so $`i=i'`$ by (2.3). Hence $`\Lambda\supset\{x_i+sv_i:i\in J\}+sQ`$, so $`|J|<N_1`$ and r < M.

*(c)* Let $`H''_x`$ be independent random subsets of $`H^1_x`$ with d elements, uniformly distributed. By [LS], 5.3, the expected number of pairs of partners $`\{x,x'\}`$ with $`\mathrm{ov}(H''_x,H''_{x'})\ge\theta d`$ is at most $`\frac1{16}|X|`$; pairs which are not partners have smaller overlaps. Fix a choice with at most $`\frac1{16}|X|`$ such pairs and omit from X one element of each such pair. The remaining set X′ satisfies $`|X'|\ge\frac{15}{16}|X|>0`$ and $`\mathrm{ov}(H''_x,H''_{x'})<\theta d`$ for $`x\ne x'`$ in X′.

**The measures.** For $`\varepsilon=(\varepsilon_{xh})`$ with $`\varepsilon_{xh}\in𝕋`$ $`(x\in X',h\in H''_x)`$ and $`t\in𝕋^{X'}`$ let $`S_x=d^{-1/2}\sum_{h\in H''_x}\varepsilon_{xh}h`$, so $`|S_x|\le\sqrt d`$, and
```math
p^t=\sqrt d\sum_{x\in X'}t_x\,x\,S_x=\sum_{x\in X'}\sum_{h\in H''_x}t_x\varepsilon_{xh}(x+h),\qquad N^t=\prod_{x\in X'}\Bigl(1+\tfrac14\mathrm{Re}\bigl(t_x\,x\,\tilde\psi(S_x)\bigr)\Bigr)\ge0 .
```
Expanding the product, with $`t^e=\prod t_x^{e_x}`$ and $`\sigma(e)\in\Gamma`$ regarded as a function on G,
```math
N^t=\sum_{e\in\{-1,0,1\}^{X'}}8^{-|e|}\,t^e\,\sigma(e)\,W_e,\qquad W_e=\prod_{x:e_x\ne0}\tilde\psi(S_x)^{(e_x)} .\qquad(2.4)
```
*Two properties of W<sub>e</sub>.* First, $`\tilde\psi(S_x)`$ is a polynomial in S<sub>x</sub> and $`\overline{S_x}`$ of degree at most D, so its spectrum is contained in $`\Omega_x:=D(H''_x)_0`$; this set is symmetric and has at most C<sub>d</sub> elements. The spectrum of W<sub>e</sub> is contained in $`\sum_{x:e_x\ne0}\Omega_x\subset D|e|H_0`$. Second, for e ≠ 0 and χ ∈ Γ
```math
2^{-|e|}\Bigl|\int\chi\,W_e\,dg\Bigr|\le\frac\delta3+|e|2^{-|e|}\eta\le\frac{5\delta}{12} .\qquad(2.5)
```
Indeed, $`S_x=v_xS_x^\circ`$ with $`S_x^\circ=d^{-1/2}\sum_{h\in H''_x}\varepsilon_{xh}(h-v_x)`$, and $`\psi(S_x)=v_x\psi(S_x^\circ)`$. The sets $`H''_x-v_x`$ are m<sub>1</sub>-free, have $`d\ge d_0`$ elements and overlaps less than θd; so [LS], Lemma 4.1, gives the bound δ/3 if ψ̃ is replaced by ψ in W<sub>e</sub>. As all factors have modulus at most 1, by (2.1) this replacement changes W<sub>e</sub> by at most $`|e|\eta`$.

*Coefficients of N<sup>t</sup>.* Let χ ∈ Γ. In $`\widehat{N^t}(\chi)`$ the term with e is $`8^{-|e|}t^e\,\widehat{W_e}(\chi-\sigma(e))`$. It vanishes unless e belongs to the set E<sub>χ</sub> of the $`e\in\{-1,0,1\}^{X'}`$ for which there is a family $`w=(w_x)_{x\in\mathrm{supp}\,e}`$ with
```math
\chi=\sum_{x\in\mathrm{supp}\,e}(e_xx+w_x),\qquad w_x\in\Omega_x .
```
For every $`e\in E_\chi`$ I fix such a family w<sup>e</sup>. Note that $`0\in E_\chi`$ if and only if χ = 0.

*χ = 0.* If $`0\ne e\in E_0`$, then $`\sigma(e)\in D|e|H_0`$, which is impossible since X is R-free modulo H and R ≥ D. So $`E_0=\{0\}`$ and $`\int N^t\,dg=1`$.

*χ ≠ 0.* **Lemma A.** *Let χ ≠ 0 and p ≥ 1. The set $`Z_p=\{e\in E_\chi:|e|=p\}`$ has at most $`2^p\,\mathrm e^{0.07p}`$ elements.*

By (2.5), Lemma A and $`\mathrm e^{0.07}/2<0.54`$,
```math
|\widehat{N^t}(\chi)|\le\sum_{e\in E_\chi}4^{-|e|}\cdot2^{-|e|}\Bigl|\int(\sigma(e)-\chi)W_e\,dg\Bigr|\le\frac{5\delta}{12}\sum_{p\ge1}4^{-p}2^p\mathrm e^{0.07p}\le\frac{5\delta}{12}\cdot\frac{0.54}{0.46}<\delta .
```
So $`N^t\,dg\in P_\delta`$ for all t and ε.

*Proof of Lemma A, common part.* If $`e,e'\in Z_p`$ and $`n=e-e'`$, the two representations of χ give
```math
\sigma(n)\in D(|e|+|e'|)H_0=2DpH_0.\qquad(2.6)
```

*Proof in the case (b).* Fix a sign $`\tau_x=\pm1`$ for every $`x\in X'`$, and let $`Z_p^\tau`$ be the set of the $`e\in Z_p`$ with $`e_x\in\{0,\tau_x\}`$ for all x. Suppose that $`Z^\tau_p\ne\emptyset`$, fix $`e'\in Z_p^\tau`$, and let $`e\in Z_p^\tau`$, $`n=e-e'`$. Then $`n\in\{-1,0,1\}^{X'}`$. If n ≠ 0, $`j=|n|`$, then (2.6) and the freeness imply $`2Dp>Rj\lambda_m(j)`$, i.e. $`j\lambda_m(j)<b:=2Dp/R\le p/100`$. The number of $`n\in\{-1,0,1\}^X`$ with $`|n|=j`$ is $`2^j\binom mj\le2^j(\mathrm em/j)^j=2^j\mathrm e^{j\lambda_m(j)}\le\mathrm e^{1.7b}`$. There are at most b possible values j, as $`1\le j<b`$. Counting also n = 0 we get $`|Z_p^\tau|\le1+b\,\mathrm e^{1.7b}\le\mathrm e^{2.7b}\le\mathrm e^{0.03p}`$. Every $`e\in Z_p`$ belongs to $`Z_p^\tau`$ for exactly the fraction $`2^{-p}`$ of all τ. Hence $`|Z_p|\le2^p\,\mathrm e^{0.03p}`$.

*Proof in the case (a).* I show $`|Z_p|\le\mathrm e^{0.06p}`$. Let $`Z_p\ne\emptyset`$ and fix $`e^0\in Z_p`$. For $`e\in Z_p`$ let $`n=e-e^0\in\{-2,\dots,2\}^{X'}`$. By (2.6) and the freeness n = 0 or $`|n|<2Dp/R\le\alpha p`$. If $`\alpha p\le1`$, then n = 0 and $`|Z_p|\le1`$. Let $`\alpha p>1`$. Write $`I=\mathrm{supp}\,e^0`$, $`|I|=p`$. I count the restrictions of e to I and to $`X'\setminus I`$ separately.

*(i) On I.* $`e|_I=e^0|_I+n|_I`$, and $`n|_I`$ has at most αp entries different from 0, all of them in $`\{\pm1,\pm2\}`$. So there are at most $`4^{\alpha p}\sum_{i\le\alpha p}\binom pi\le(4\mathrm e/\alpha)^{\alpha p}\le\mathrm e^{0.01p}`$ possibilities.

*(ii) Outside I: the sums lie in a small set.* Let $`f=e|_{X'\setminus I}`$ and $`j=|f|`$; since $`f=n|_{X'\setminus I}`$, we have $`j<\alpha p`$. Let $`T=I\cup\bigcup_{x\in I}H''_x`$; so $`|T|\le v:=p(d+1)`$. Subtracting from the representation of χ by e<sup>0</sup> the part with x ∈ I of the representation by e we get
```math
\sum_{x\in\mathrm{supp}\,f}(f_xx+w^e_x)=\sum_{x\in I}(e^0_xx+w^{e^0}_x)-\sum_{x\in I\cap\mathrm{supp}\,e}(e_xx+w^e_x)\in kT_0,\qquad k:=2(D+1)p .
```
For $`1\le j<\alpha p`$ let $`𝒱_j`$ be the set of all $`f\in\{-1,0,1\}^{X'\setminus I}`$ with $`|f|=j`$ for which there are $`w_x\in\Omega_x`$ $`(x\in\mathrm{supp}\,f)`$ with $`\sum_{x\in\mathrm{supp}\,f}(f_xx+w_x)\in kT_0`$; for each $`f\in𝒱_j`$ fix such a family w<sup>f</sup>. It is enough to show that
```math
|𝒱_j|\le\mathrm e^{0.04p}\qquad(1\le j<\alpha p).\qquad(2.7)
```
Then, with the possibility f = 0 and because of $`1+\alpha p\le\mathrm e^{\alpha p}\le\mathrm e^{0.01p}`$, we get $`|Z_p|\le\mathrm e^{0.01p}(1+\alpha p)\mathrm e^{0.04p}\le\mathrm e^{0.06p}`$.

*(iii) A common choice of signs and of the w<sub>x</sub>.* Choose for all $`x\in X'\setminus I`$ independently and uniformly a sign $`\tau_x=\pm1`$ and $`r_x\in\Omega_x`$. For a given $`f\in𝒱_j`$ the probability that $`f_x=\tau_x`$ and $`w^f_x=r_x`$ for all $`x\in\mathrm{supp}\,f`$ is at least $`(2C_d)^{-j}`$. So we can fix τ, r such that the set 𝒱′ of the $`f\in𝒱_j`$ with this property has at least $`(2C_d)^{-j}|𝒱_j|`$ elements. Put $`y_x=\tau_xx+r_x`$. Then $`\sum_{x\in\mathrm{supp}\,f}y_x\in kT_0`$ for $`f\in𝒱'`$, and $`f\in𝒱'`$ is determined by its support.

*(iv) Sums of ℓ elements.* For $`f_1,\dots,f_\ell\in𝒱'`$ let s<sub>x</sub> be the number of the i with $`x\in\mathrm{supp}\,f_i`$. Then $`0\le s_x\le\ell`$ and $`\sum_xs_xy_x\in \ell kT_0`$. *Different vectors s give different elements $`\sum s_xy_x`$:* if $`\sum s_xy_x=\sum s'_xy_x`$ and $`g=s-s'\ne0`$, then $`n=(\tau_xg_x)_x`$ satisfies $`|n_x|\le\ell\le R`$, $`|n|=|g|`$ and $`\sigma(n)=-\sum g_xr_x\in D|n|H_0`$, which is impossible since X is R-free modulo H and R ≥ D. On the other hand, for a given s all the supports of the f<sub>i</sub> are j-element subsets of the set $`\{s_x\ne0\}`$, which has at most ℓj elements; so at most $`\binom{\ell j}j^\ell\le(\mathrm e\ell)^{j\ell}`$ families $`(f_1,\dots,f_\ell)`$ belong to a given s. Hence
```math
|𝒱'|^\ell\le(\mathrm e\ell)^{j\ell}\,|\ell kT_0| .
```
*(v) Conclusion.* The elements of $`\ell kT_0`$ are of the form $`\sum_{t\in T}c_tt`$ with $`c\inℤ^T`$, $`\sum|c_t|\le\ell k`$. The number of these c increases with |T|, so it is at most $`2^v\binom{\ell k+v}v\le\bigl(2\mathrm e(1+\tfrac{\ell k}v)\bigr)^v\le\bigl(2\mathrm e(1+2\ell(D+1))\bigr)^{p(d+1)}`$. Therefore by (2.1a)
```math
|𝒱_j|\le(2C_d)^j|𝒱'|\le(2\mathrm eC_d\ell)^j\bigl(2\mathrm e(1+2\ell(D+1))\bigr)^{p(d+1)/\ell}\le\mathrm e^{0.02p}\,\mathrm e^{0.02p} ,
```
since $`j<\alpha p`$. This is (2.7). □

**The integral of $`p^tN^t`$.** If we multiply p<sup>t</sup> by (2.4) and integrate over $`t\in𝕋^{X'}`$, for the summand $`\sqrt d\,t_x\,x\,S_x`$ only the term $`e=-𝟏_x`$ survives. So
```math
\int_{𝕋^{X'}}\int_Gp^tN^t\,dg\,dt=\frac{\sqrt d}8\sum_{x\in X'}\int_GS_x\overline{\tilde\psi(S_x)}\,dg\ge\frac{\sqrt d}8\Bigl(\frac14-\eta\Bigr)|X'|\ge\frac{\sqrt d}{40}|X'| .
```
Here I used $`|S_x\overline{\tilde\psi(S_x)}-S_x\overline{\psi(S_x)}|\le\eta|S_x|`$, $`\int|S_x|\le(\int|S_x|^2)^{1/2}=1`$ and $`\int S_x\overline{\psi(S_x)}=\int\min(|S_x|,|S_x|^2)\ge\frac14`$ ([LS], Lemma 2.2(b), for $`S_x^\circ`$).

**Conclusion.** Let $`F'=\{x+h:x\in X',h\in H''_x\}`$. This is a subset of Λ∖Φ, so $`0\notin F'`$ and $`N_\delta(F')\le c_\ast`$; and $`|F'|=d|X'|`$, since $`x+h=x'+h'`$ implies $`x-x'\in2H_0`$ and $`x=x'`$ by (2.3). Hence $`|\int p^tN^tdg|\le c_\ast\|p^t\|_\infty`$ for all t, ε. Let ε be uniformly distributed. For fixed t the numbers $`t_x\varepsilon_{xh}`$ are independent and uniformly distributed on 𝕋, so the mean of $`\|p^t\|_\infty`$ over ε is [[F′]]. Integrating over t and ε and using (2.2) we get
```math
\frac{\sqrt d}{40}|X'|\le c_\ast[\![F']\!]\le c_\ast\bigl(L|X|\,d\,|X'|\bigr)^{1/2}\le\frac1{50}\Bigl(\frac{16}{15}\Bigr)^{1/2}\sqrt d\,|X'|<\frac{\sqrt d}{48}|X'| ,
```
a contradiction. □

## 3. Proofs of the corollaries

**Corollary 1.** Take the numbers K, R of Theorem 1 for $`C_2L`$ in place of L. Fact 2 gives for the set F′ of Theorem 1: $`C_2L|X||F'|<[\![F']\!]^2\le C_2|F'|\,q(F')`$, so $`q(\bigcup(x+H_x))\ge q(F')>L|X|`$. In the last assertion $`\bigcup(x+H_x)\subset A`$, so freeness would give $`q(A)>L|X|\ge q(A)`$. □

**Lemma 3.1.** *There is an absolute constant $`C_3\ge1`$ with the following properties. Let $`X,H\subset\Gamma`$ be finite and nonempty.*

*(a) If $`\Gamma=ℤ`$ and $`H\subset[0,N]`$, N ≥ 2, then $`q(H)\le C_3\log N`$ and $`q(X+H)\le C_3(|X|+\log N)`$.*

*(b) If $`q(H)\ge1`$, then $`q(X+H)\le C_3(q(X)+q(H))\le C_3(|X|+q(H))`$.*

*Proof.* (b) (Theorem Q is not needed; this proof was proposed by a reader.) Let $`E=X\cup H`$; then $`1\le q(E)\le q(X)+q(H)`$. By [SF], Fact 2, for E and $`\eta=\frac12`$, there is a probability measure σ on G with a density of at most $`4^{C'q(E)}`$, C′ absolute, with $`0\le\hat\sigma\le1`$ and $`\hat\sigma\ge\frac78`$ on E. For $`u,v\in𝕋`$ we have $`|1-uv|^2\le2|1-u|^2+2|1-v|^2`$, i.e. $`1-\mathrm{Re}(uv)\le2(1-\mathrm{Re}\,u)+2(1-\mathrm{Re}\,v)`$. So $`\mathrm{Re}\,\hat\sigma(x+h)\ge1-4\cdot\frac18=\frac12`$ for x ∈ X, h ∈ H. By [QR], Lemma 2.3, with $`\theta=\frac12`$, a quasi-independent $`Q\subset X+H`$ has at most $`8D(\sigma)\le8C'\log4\cdot q(E)`$ elements. (a) If $`Q\subset H\subset[0,N]`$ is quasi-independent and $`k=|Q|\ge1`$, the 2<sup>k</sup> sums over the subsets of Q are different numbers in $`[0,kN]`$, so $`2^k\le kN+1`$ and $`k\le C\log N`$. The rest follows from (b); if $`q(H)=0`$, then $`H=\{0\}`$ and $`q(X+H)=q(X)\le|X|`$. □

**Corollary 3.** Let K, R be the numbers of Corollary 1 for $`L=3C_3/\varepsilon`$, and $`R_1=4R`$. Suppose that $`x_1,\dots,x_m`$ satisfy the hypotheses and that $`m\ge\varepsilon\log N`$. Let $`a=\lceil\log_3(1+\log m)\rceil`$; then $`a\le m/2`$ for all m ≥ 1 (for m ≤ 7 we have a ≤ 1, and a = 0 for m = 1; for m ≥ 8 use $`a\le1+\log_3(1+\log m)`$). Let $`X=\{x_{a+1},\dots,x_m\}`$ and $`m'=|X|=m-a\ge m/2`$. We have $`|x_{a+1}|\ge3^aR_1N\ge4RN(1+\log m)`$. Let $`H_x=(\Lambda-x)\cap[0,N]`$ for x ∈ X and $`H=\bigcup H_x`$; so $`|H_x|\ge K`$ and $`kH_0\subset[-kN,kN]`$. Let $`0\ne n\in\{-1,0,1\}^X`$, and let $`x_{a+i}`$ be the element with the largest index with $`n_x\ne0`$. Then $`|n|\le i`$, $`\lambda_{m'}(|n|)\le1+\log m`$, and
```math
|\sigma(n)|\ge|x_{a+i}|\Bigl(1-\sum_{l\ge1}3^{-l}\Bigr)=\tfrac12|x_{a+i}|\ge\tfrac123^{i-1}\cdot4RN(1+\log m)>i\,RN(1+\log m)\ge R|n|\lambda_{m'}(|n|)N ,
```
since $`2\cdot3^{i-1}>i`$. So X is R-free modulo H in the sense (b). By Corollary 1 $`q(X+H)>Lm'`$, but by Lemma 3.1(a) $`q(X+H)\le C_3(m'+\log N)\le C_3(1+\frac2\varepsilon)m'\le Lm'`$, a contradiction. □

**Corollary 4.** *Known facts:* Sidon sets have (S); finite unions of Sidon sets are Sidon sets (Drury); a set of positive integers $`y_1<y_2<\dots`$ with $`y_{i+1}\ge3y_i`$ is a Sidon set. So "Sidon implies (S)" is clear.

*(S) implies $`\sup k_j<\infty`$.* Let $`K,R_1`$ be the numbers of Corollary 3 for $`\varepsilon=\min(c,1)`$. There is j<sub>0</sub> with $`\min E_j\ge R_1N_j`$ for $`j\ge j_0`$. If $`j\ge j_0`$ and $`k_j\ge K`$, then Corollary 3 for the elements of E<sub>j</sub> in increasing order and $`N=N_j`$ (the quotient of consecutive elements of E<sub>j</sub> is at least 3) gives $`|E_j|<\varepsilon\log N_j\le c\log N_j`$, a contradiction. So $`k_j<K`$ for $`j\ge j_0`$, and the finitely many other k<sub>j</sub> are finite.

*$`k=\sup k_j<\infty`$ implies that Λ is a Sidon set.* We may omit the finitely many j with $`\min E_j<N_j`$, since they contribute only finitely many elements. Each interval $`[x,x+N_j]`$, $`x\in E_j`$, contains at most $`C_0k`$ elements of Λ. So Λ is a union of at most $`C_0k`$ sets which consist of at most one element y<sub>x</sub> from each of these intervals. If $`x<x'`$ are elements of E which are not neighbours, then $`y_x\le2x`$ and $`y_{x'}\ge x'\ge9x\ge3y_x`$. So each of these sets is a union of two lacunary sets with quotient at least 3, and Λ is a Sidon set. □

**Corollary 2, first part.** Let $`L=2C_3`$, let R and K be the numbers of Corollary 1 for this L, and $`B=2R`$. They depend only on Λ. Let H, X be as in the corollary, $`q=q(H)\ge1`$, $`m_0=|X|`$ and $`H_x=(\Lambda-x)\cap H`$; so $`|H_x|\ge K`$ and $`x+H_x\subset\Lambda`$. Call $`n\inℤ^X`$, n ≠ 0, *bad* if $`|n_x|\le R`$ for all x and $`\sigma(n)\in R|n|H_0`$. If a nonempty $`X_2\subset X`$ contains the support of no bad vector, then X<sub>2</sub> is R-free modulo H in the sense (a).

*Counting.* By hypothesis σ is injective on $`\{n:|n_x|\le R\}`$, since $`B=2R`$. So the number of bad n with $`|n|=l`$ is at most $`|RlH_0|`$, and by (0.1) this is at most $`\exp(97q(3+\log_2^+(Rl/q)))`$. There is $`C_5=C_5(R)\ge1`$ such that $`97(3+\log_2^+(Ry))\le\frac{\log2}{2R}y`$ for all $`y\ge C_5`$, and such that $`\sum_{l\ge C_5}2^{-l/(2R)}<\frac14`$. Let $`l_\ast=\lceil C_5q\rceil`$. For $`l\ge l_\ast`$ there are at most $`2^{l/(2R)}`$ bad vectors with $`|n|=l`$.

*Random subset.* Let $`m_0\ge8`$, and let $`X_1\subset X`$ contain each x independently with probability $`\frac12`$. The support of a bad n has at least $`|n|/R`$ elements. So the probability that X<sub>1</sub> contains the support of a bad vector with $`|n|\ge l_\ast`$ is at most $`\sum_{l\ge l_\ast}2^{l/(2R)}2^{-l/R}<\frac14`$. By Chebyshev's inequality $`|X_1|<\frac{m_0}4`$ has probability at most $`\frac{m_0/4}{(m_0/4)^2}\le\frac12`$. So we can fix X<sub>1</sub> with $`|X_1|\ge m_0/4`$ such that every bad vector with support in X<sub>1</sub> satisfies $`|n|<l_\ast`$.

*Removal.* Let $`n_1,\dots,n_i`$ be a maximal family of bad vectors with pairwise disjoint supports in X<sub>1</sub> (i = 0 is possible), and $`n=n_1+\dots+n_i`$. If i ≥ 1, then $`|n_x|\le R`$, $`|n|=\sum|n_a|`$ and $`\sigma(n)\in\sum_aR|n_a|H_0\subset R|n|H_0`$; so n is bad and $`|n|<l_\ast`$. Hence the union of the supports has fewer than l<sub>∗</sub> elements. Let X<sub>2</sub> be X<sub>1</sub> without this union. By maximality X<sub>2</sub> contains the support of no bad vector.

*Conclusion.* Suppose $`m_0\ge8l_\ast`$ (then $`m_0\ge8`$). Then $`|X_2|\ge\frac{m_0}4-l_\ast\ge\frac{m_0}8\ge l_\ast\ge q`$, and X<sub>2</sub> is R-free modulo H. By Corollary 1 $`q(\bigcup_{x\in X_2}(x+H_x))>L|X_2|`$, but by Lemma 3.1(b) this number is at most $`C_3(|X_2|+q)\le2C_3|X_2|=L|X_2|`$, a contradiction. So $`m_0<8l_\ast\le8(C_5+1)q`$. □

**Lemma 3.2.** *Let Γ be torsion-free and B ≥ 1 an integer. There is $`c_B>0`$, which depends only on B, such that every finite nonempty quasi-independent set Q ⊂ Γ has a subset Q<sub>1</sub> with $`|Q_1|\ge c_B|Q|`$ and $`\sigma(n)\ne0`$ for all $`0\ne n\inℤ^{Q_1}`$ with $`|n_x|\le B`$.*

*Proof.* (The method is that of Bourgain and Pisier.) Let $`r=|Q|`$, and let 𝒩 be the set of the $`n\inℤ^Q`$ with $`|n_x|\le B`$ for all x and $`\sigma(n)=0`$; let s(n) be the number of the x with $`n_x\ne0`$. Since Q is quasi-independent, $`\int\exp(\lambda\sum_{a\in Q}\mathrm{Re}\,a)\,dg\le\mathrm e^{\lambda^2r/2}`$ for λ ≥ 0 ([QR], proof of Lemma 2.3). G is connected, hence divisible; so for every integer k ≥ 1 the map $`g\mapsto kg`$ preserves Haar measure, and the same inequality holds for $`\{ka:a\in Q\}`$ in place of Q. Let $`0<\theta\le1/(2B)`$. Then $`1+2\theta\sum_{k=1}^B\mathrm{Re}(ka)\ge0`$, and by $`1+u\le\mathrm e^u`$ and Hölder's inequality
```math
\sum_{n\in𝒩}\theta^{s(n)}=\int\prod_{a\in Q}\Bigl(1+2\theta\sum_{k=1}^B\mathrm{Re}(ka)\Bigr)dg\le\prod_{k=1}^B\Bigl(\int\exp\Bigl(2\theta B\sum_{a\in Q}\mathrm{Re}(ka)\Bigr)dg\Bigr)^{1/B}\le\mathrm e^{2\theta^2B^2r} .
```
Let $`\theta=1/(200B^2)`$ and $`p=\theta/\mathrm e^2`$, and let $`Q'\subset Q`$ contain each element independently with probability p. The mean number of the $`n\in𝒩`$ with $`s(n)\ge pr/8`$ and support in Q′ is
```math
\sum_{n\in𝒩,\,s(n)\ge pr/8}p^{s(n)}\le\mathrm e^{-2pr/8}\sum_{n\in𝒩}\theta^{s(n)}\le\exp\Bigl(-\frac{\theta r}{4\mathrm e^2}+\frac{\theta r}{100}\Bigr)\le\mathrm e^{-\theta r/50},
```
because $`4\mathrm e^2<30`$ and $`2\theta B^2=\frac1{100}`$. By Chebyshev's inequality $`|Q'|<pr/2`$ has probability at most $`4/(pr)`$. So there is $`r_0(B)`$ such that for $`r\ge r_0(B)`$ we can fix Q′ with $`|Q'|\ge pr/2`$ and such that every $`n\in𝒩`$ with support in Q′ satisfies $`s(n)<pr/8`$. Take a maximal family of nonzero elements of 𝒩 with pairwise disjoint supports in Q′. Their sum belongs to 𝒩; so the union of the supports has fewer than $`pr/8`$ elements. Let Q<sub>1</sub> be Q′ without this union. It has at least $`pr/4`$ elements, and it has the required property, since the family is maximal. If $`r<r_0(B)`$, let Q<sub>1</sub> consist of one element. □

**Corollary 2, second part.** Let Γ be torsion-free, let $`K,B,C`$ be as in the first part, and let Y be as in (1.1). We may assume $`q(Y)\ge1`$. Let Q ⊂ Y be quasi-independent with q(Y) elements and $`Q_1\subset Q`$ as in Lemma 3.2. The first part for $`X=Q_1`$ gives $`c_Bq(Y)\le|Q_1|\le C\,q(H)`$. This is (1.1), with $`C/c_B`$ in place of C. *Proof of (1.2).* Let $`E=\Lambda\cap(Y+H)\setminus\{0\}`$. By Lemma 3.1(b) and (1.1) $`q(E)\le q(Y+H)\le C_3(q(Y)+q(H))\le C'q(H)`$. By a theorem of this collection ([T], Theorem 2) $`|E|\le C(\Lambda)\,q(E)^2`$, because Λ has (S). So $`|\Lambda\cap(Y+H)|\le1+C(\Lambda)C'^2q(H)^2`$. If $`y_1+H,\dots,y_m+H`$ are pairwise disjoint and contain at least K ≥ 2 elements of Λ each, then $`m\le|\Lambda\cap(Y+H)|`$ for $`Y=\{y_1,\dots,y_m\}`$. □

*The examples after Corollary 2.* For $`H=\{0,\dots,N-1\}\subsetℤ`$, N ≥ 2, we have $`q(H)\le C\log N`$ by Lemma 3.1(a). Let $`H=\{\sum c_iy_i:c\in\{-1,0,1\}^n,|c|\le r\}`$ and let Q ⊂ H be quasi-independent, $`k=|Q|`$. The 2<sup>k</sup> sums over the subsets of Q are of the form $`\sum m_iy_i`$ with $`m\inℤ^n`$, $`|m|\le kr`$, and there are at most $`2^n\binom{kr+n}n\le(2\mathrm e(1+\frac{kr}n))^n`$ such m. So $`\frac kn\log2\le\log(2\mathrm e(1+\frac kn r))`$, which gives $`k\le C\,n\log(2+r)`$. (If $`q(H)=0`$, there is nothing to prove, since then $`H=\{0\}`$ and K ≥ 2.)

*In the examples of intervals and letters Theorem Q is not needed.* The proof of Corollary 2 uses Theorem Q only through (0.1) for the set H, in the step "Counting". Suppose that $`q(H)\ge1`$, $`q_1\ge q(H)`$ and
```math
|kH_0|\le\exp\bigl(C_8\,q_1(1+\log^+(k/q_1))\bigr)\qquad\text{for all integers }k\ge1.\qquad(3.1)
```
Then the same proof, with q<sub>1</sub> in place of q and with (3.1) in place of (0.1), gives $`|X|\le Cq_1`$, $`q(Y)\le Cq_1`$ and $`|\Lambda\cap(Y+H)|\le Cq_1^2`$, where C depends only on Λ and C<sub>8</sub>. For $`H=\{0,\dots,N-1\}`$, N ≥ 2, we have $`|kH_0|\le2kN+1`$, and for words of length at most r in n letters $`|kH_0|\le(2\mathrm e(1+\frac{kr}n))^n`$, as above. So (3.1) holds with absolute constants C<sub>8</sub> for $`q_1=C\log N`$ and for $`q_1=C\,n\log(2+r)`$, respectively, if C is large enough.

**Proposition 3.3 (translates of sets of small doubling, all groups; without Theorem Q).** *Let Γ be an arbitrary discrete abelian group, let Λ ⊂ Γ have (S), D ≥ 1, and let K ≥ 2 be the number in [SD], Theorem 1, for L = 1 and this D. There are C(D) and $`C(\Lambda,D)`$ such that for every finite A ⊂ Γ with $`|A|\ge2`$, $`|A+A|\le D|A|`$ and every finite* $`Y\subset\{y\in\Gamma:|\Lambda\cap(y+A)|\ge K\}`$
```math
q(Y)\le C(D)\log|A|,\qquad|\Lambda\cap(Y+A)|\le C(\Lambda,D)(\log|A|)^2 .
```
*In particular at most $`C(\Lambda,D)(\log|A|)^2`$ pairwise disjoint translates of A contain K or more elements of Λ.*

*Proof* (due to a reader). [SD], Theorem 1, says: if X ⊂ Γ is finite and quasi-independent modulo $`2A-2A`$, then at most $`\log|A|`$ elements x ∈ X satisfy $`|\Lambda\cap(x+A-A)|\ge K`$. By [SD], (5.2), $`|sA-sA|\le s^{D^5}D^2|A|`$ for s ≥ 1. In this proof $`C,C',\dots`$ depend only on D. Fix $`a_0\in A`$. For y ∈ Y and $`x=y+a_0`$ we have $`y+A\subset x+A-A`$, so $`|\Lambda\cap(x+A-A)|\ge K`$.

Let $`Q\subset Y+a_0`$ be quasi-independent with $`m_0=|Q|\ge64`$ elements. Call $`n\in\{-1,0,1\}^Q`$, n ≠ 0, *bad* if $`\sigma(n)\in2|n|A-2|n|A`$. Let $`\tau\in\{-1,1\}^Q`$. On the set of the n with $`n_x\in\{0,\tau_x\}`$ for all x the map σ is injective, because the difference of two such vectors has coefficients in $`\{-1,0,1\}`$. An n with $`|n|=l`$ belongs to this set for the fraction $`2^{-l}`$ of all τ. So there are at most $`2^l|2lA-2lA|\le2^l(2l)^{D^5}D^2|A|`$ bad n with $`|n|=l`$. Let $`Q_1\subset Q`$ contain each element independently with probability $`\frac18`$. The mean number of the bad n with $`|n|\ge l_\ast`$ and support in Q<sub>1</sub> is at most $`\sum_{l\ge l_\ast}4^{-l}(2l)^{D^5}D^2|A|<\frac14`$, if $`l_\ast=\lceil C\log|A|\rceil`$ with a large C; and $`|Q_1|<\frac{m_0}{16}`$ has probability at most $`\frac{28}{m_0}<\frac12`$ by Chebyshev's inequality. So we can fix Q<sub>1</sub> with $`|Q_1|\ge\frac{m_0}{16}`$ such that all bad n with support in Q<sub>1</sub> satisfy $`|n|<l_\ast`$. A sum of bad vectors with pairwise disjoint supports is bad. So if we remove from Q<sub>1</sub> the supports of a maximal family of bad vectors with pairwise disjoint supports, we remove fewer than l<sub>∗</sub> elements, and the rest Q<sub>2</sub> contains the support of no bad vector. As $`0\in2A-2A`$, Q<sub>2</sub> is quasi-independent modulo $`2A-2A`$, and $`|Q_2|\le\log|A|`$ by [SD], Theorem 1. Hence $`m_0\le16(l_\ast+\log|A|)`$. This shows $`q(Y+a_0)\le C'\log|A|`$. If $`a_0\ne0`$, Lemma 3.1(b) for the sets $`Y+a_0`$ and $`\{-a_0\}`$ gives $`q(Y)\le C_3(C'\log|A|+1)`$.

If Q ⊂ A is quasi-independent, $`k=|Q|\ge1`$, the 2<sup>k</sup> sums over the subsets of Q are different and lie in the union of {0} and the sets sA, $`1\le s\le k`$, and $`|sA|\le|kA-kA|`$; so $`2^k\le1+k^{1+D^5}D^2|A|`$ and $`q(A)\le C''\log|A|`$. As $`|A|\ge2`$, $`q(A)\ge1`$. The bound for $`|\Lambda\cap(Y+A)|`$ and the last statement follow as in the proof of (1.2), with A in place of H. □

**Corollary 5.** "Sidon implies (S)" is known. *Transversals.* Let $`y_x\in x+H_j`$ for $`x\in E_j`$. If $`\sum_xn_xy_x=0`$ with $`0\ne n\in\{-1,0,1\}^{E_j}`$, then $`\sigma(n)\in|n|(H_j)_0`$, against the freeness. So the y<sub>x</sub> are different from each other and from 0, and they form a quasi-independent set.

*(S) implies $`\sup k_j<\infty`$.* Let K, R be the numbers of Corollary 1 for $`L=2C_0C_3`$. If $`R_j\ge R`$ and $`k_j\ge K`$, Corollary 1 for $`X=E_j`$ and $`H_x=(\Lambda-x)\cap H_j`$ gives $`q(\bigcup_x(x+H_x))>L|E_j|`$; but by Lemma 3.1(b) this number is at most $`C_3(|E_j|+q(H_j))\le C_3(1+C_0)|E_j|\le L|E_j|`$. So $`k_j<K`$ for all j with $`R_j\ge R`$, and the finitely many other k<sub>j</sub> are finite.

*$`k=\sup k_j<\infty`$ implies that Λ is a Sidon set.* By the first step the sets $`x+H_j`$, $`x\in E_j`$, are pairwise disjoint and do not contain 0. Each set $`\Lambda\cap(x+H_j)`$ has at most $`C_0k`$ elements. So Λ is a union of at most $`C_0k`$ sets Y which contain at most one element from each $`x+H_j`$ $`(x\in E_j,j\ge1)`$. The sets $`Y\cap(E_j+H_j)`$ are quasi-independent, being subsets of transversals, and since the sum of the Γ<sub>j</sub> is direct, Y is quasi-independent. Quasi-independent sets are Sidon sets (Pisier; [QR], after Theorem 2), and finite unions of Sidon sets are Sidon sets. □

*Proof of the example.* Let $`D=\lfloor\frac1{20}n\log n\rfloor`$, $`R=\log n`$, $`r=n^{1/3}`$, and let $`x_1,\dots,x_D`$ be independent and uniformly distributed on $`\{0,1\}^n`$. For $`e\in\{-1,0,1\}^D`$ with $`|e|=j\ge1`$ let $`\sigma(e)=\sum e_ix_i`$, $`\lambda=1+\log(D/j)`$ and $`\rho_j=Rrj\lambda`$. If σ(e) is a sum of at most Rjλ elements of $`(H_n)_0`$, then $`|\sigma(e)|_1\le\rho_j`$ (norm of ℓ<sup>1</sup>). I show that with probability tending to 1 this happens for no e ≠ 0. Then the x<sub>i</sub> are different (consider $`e=𝟏_i-𝟏_{i'}`$), and $`E_n=\{x_1,\dots,x_D\}`$ has the required property. The coordinates $`S_1,\dots,S_n`$ of σ(e) are independent, and each of them plus the number of the i with $`e_i=-1`$ has the binomial distribution with parameters $`j,\frac12`$. So no value of S<sub>k</sub> has a probability larger than $`\min(\frac12,j^{-1/2})`$.

*Large j, $`j\ge n^{2/7}`$.* If $`|\sigma(e)|_1\le\rho_j`$, at least $`\frac n2`$ coordinates satisfy $`|S_k|\le2\rho_j/n`$. This has probability at most $`2^n\bigl((1+4\rho_j/n)j^{-1/2}\bigr)^{n/2}`$. Since $`\sqrt j\,\lambda\le2\sqrt D`$ for $`1\le j\le D`$, we have for large n
```math
\Bigl(1+\frac{4\rho_j}n\Bigr)j^{-1/2}=j^{-1/2}+\frac{4Rr\sqrt j\,\lambda}n\le n^{-1/7}+8(\log n)\,n^{1/3}\Bigl(\frac{n\log n}{20}\Bigr)^{1/2}n^{-1}\le2n^{-1/7}.
```
So the probability is at most $`\exp(-\frac1{14}n\log n+Cn)`$. There are at most $`3^D\le\exp(\frac{\log3}{20}n\log n)`$ vectors e, and $`\frac{\log3}{20}<0.056<0.071<\frac1{14}`$.

*Small j, $`1\le j<n^{2/7}`$.* Then $`\rho_j\le(\log n)n^{1/3+2/7}(1+\log D)<\frac n4`$ for large n. So $`|\sigma(e)|_1\le\rho_j`$ implies that at most $`\frac n4`$ of the S<sub>k</sub> are different from 0. As $`ℙ(S_k\ne0)\ge\frac12`$, this has probability at most $`\mathrm e^{-n/8}`$ by Hoeffding's inequality. The number of these e is at most $`\sum_{j<n^{2/7}}(2D)^j=\mathrm e^{o(n)}`$. □

The bound $`q(H_n)\le Cn\log(2+n^{1/3})`$ was proved above, in the examples after Corollary 2.

## 4. Kernels from sumsets

**Theorem 2 (uses Theorem Q).** *There is an absolute constant $`C_1\ge1`$ with the following property. Let T be a finite subset of a discrete abelian group Γ″ with $`q(T)\ge1`$. There is an integer $`1\le M\le C_1q(T)`$ such that for every discrete abelian group Γ and every homomorphism $`\varphi:\Gamma''\to\Gamma`$ which is injective on $`2MT_0`$ and every nonempty* F ⊂ T
```math
\tfrac12\Bigl\|\sum_{k\in F}a_kk\Bigr\|_\infty\le\Bigl\|\sum_{k\in F}a_k\varphi(k)\Bigr\|_\infty\le\Bigl\|\sum_{k\in F}a_kk\Bigr\|_\infty\quad(a\inℂ^F),\qquad S(F)\le S(\varphi(F))\le2S(F),
```
*and, if 0 ∉ F, $`N_\delta(F)\le2N_\delta(\varphi(F))`$ and $`N_\delta(\varphi(F))\le4N_\delta(F)`$ for all $`\delta\in(0,1)`$.*

*Proof.* By Theorem Q and [SF], Proposition C(b) and its proof, with $`c=\frac15`$, there is an integer $`1\le M\le C_1q(T)`$, C<sub>1</sub> absolute, such that $`S=MT_0`$ and $`S'=(M-1)T_0`$ satisfy $`|S'|\ge\frac45|S|`$. We have $`S'+T_0\subset S`$. Let G″ be the dual of Γ″, $`D_S=\sum_{s\in S}s`$ and $`D_{S'}=\sum_{s\in S'}s`$ (functions on G″), and
```math
\kappa=\frac{|D_S|^2}{|S|}\,dx,\qquad V=\frac{D_S\overline{D_{S'}}}{|S'|}\,dx .
```
κ is a probability measure with $`\hat\kappa(\chi)=|S\cap(S+\chi)|/|S|`$; it is symmetric, and $`\{\hat\kappa\ne0\}=S-S=2MT_0`$. Further $`\hat V(\chi)=|\{s'\in S':s'+\chi\in S\}|/|S'|`$, so $`\hat V=1`$ on T<sub>0</sub>. By the Cauchy–Schwarz inequality
```math
\|V-\kappa\|\le\|D_S\|_{L^2}\Bigl\|\frac{D_{S'}}{|S'|}-\frac{D_S}{|S|}\Bigr\|_{L^2}=|S|^{1/2}\Bigl(\frac1{|S'|}-\frac1{|S|}\Bigr)^{1/2}=\Bigl(\frac{|S|}{|S'|}-1\Bigr)^{1/2}\le\frac12 .
```
Hence $`\rho=\sum_{j\ge0}(V-\kappa)^{\ast j}`$ converges in $`M(G'')`$, $`\|\rho\|\le2`$, and on T<sub>0</sub> we have $`\hat\rho=(1-\hat V+\hat\kappa)^{-1}=1/\hat\kappa`$; in particular $`\hat\kappa\ne0`$ on T. So [TR], Theorem 1, can be applied with $`\Lambda''=T`$ and $`\|\rho\|\le2`$: *if φ is injective on $`\{\hat\kappa\ne0\}`$, $`\Lambda''\subset\{\hat\kappa\neq 0\}`$ and $`\hat\rho\hat\kappa=1`$ on Λ″, then (1.2) there and the inequalities for S(F) and $`N_\delta(F)`$ hold with the constants ‖ρ‖ and $`\|\rho\|^2`$.* □

**The universal group.** Let A ⊂ Γ be finite with $`q(A)\ge1`$, and s ≥ 1. Let $`ℛ_s(A)\subsetℤ^A`$ be the subgroup generated by the relations n of A (i.e. $`\sum n_aa=0`$) with $`|n|\le s`$, $`U_s(A)=ℤ^A/ℛ_s(A)`$, a″ the class of the unit vector $`𝟏_a`$, $`A''=\{a'':a\in A\}`$, and $`\varphi:U_s(A)\to\Gamma`$, $`\varphi(a'')=a`$. *If $`s\ge4C_1q(A)`$, then $`q(A'')=q(A)`$, and φ is injective on $`2MA''_0`$ for all $`M\le C_1q(A)`$; so Theorem 2 applies to $`T=A''`$.* Indeed, φ maps relations to relations, so $`q(A'')\ge q(A)`$; and if $`q(A'')>q(A)`$, there is Q ⊂ A with $`q(A)+1`$ elements such that Q″ is quasi-independent; Q has a relation with coefficients in $`\{-1,0,1\}`$, its length is at most $`q(A)+1\le s`$, so it holds in $`U_s(A)`$, a contradiction. If $`u,v\in2MA_0''`$ and $`\varphi(u)=\varphi(v)`$, then u−v is the class of some $`n\inℤ^A`$ with $`|n|\le4M\le s`$ and $`\sum n_aa=0`$; so $`n\inℛ_s(A)`$ and u = v. □

So for the norms on C<sub>A</sub>, for S(F) and for $`N_\delta(F)`$, F ⊂ A, only the relations of A of length at most $`4C_1q(A)`$ matter, up to constants which do not depend on anything.

**Corollary 6 (uses Theorem Q).** *Let Λ ⊂ Γ have (S) and let C ≥ 1. Suppose that for every finite nonempty $`A\subset\Lambda\setminus\{0\}`$ there are a discrete abelian group Γ<sub>A</sub>, a finite set $`A''\subset\Gamma_A`$ and a homomorphism $`\varphi_A:\Gamma_A\to\Gamma`$ with $`\varphi_A(A'')=A`$, such that φ<sub>A</sub> is injective on $`2C_1q(A'')\,A''_0`$ and $`q(B)\le C\,\mathrm{rank}\langle B\rangle`$ for all nonempty $`B\subset A''`$. Then Λ is a Sidon set.*

*Proof.* Suppose not. By [TR], Fact 3(a), there are finite sets $`F_i\subset\Lambda\setminus\{0\}`$ with $`S(F_i)\to\infty`$ and $`\lim_{\delta\to0}\limsup_iN_\delta(F_i)=0`$. Let $`F''_i\subset\Gamma_{F_i}`$ be the sets of the hypothesis; $`0\notin F''_i`$. By Theorem 2 with $`T=F=F_i''`$ we have $`S(F''_i)\ge\frac12S(F_i)\to\infty`$ and $`N_\delta(F''_i)\le2N_\delta(F_i)`$. By [TR], Fact 3(b), the set $`\Lambda''=\bigcup_iF''_i\subset\bigoplus_i\Gamma_{F_i}`$ has (S) and is not a Sidon set. A finite nonempty quasi-independent $`Q\subset\Lambda''`$ is the union of the sets $`Q_i=Q\cap F''_i`$, and $`\mathrm{rank}\langle Q\rangle=\sum\mathrm{rank}\langle Q_i\rangle\ge\frac1C\sum|Q_i|=\frac1C|Q|`$. As $`h_2(Q)\ge\mathrm{rank}\langle Q\rangle\log2`$ ([QR], (3.1)), the condition (R) of [QR] holds for Λ″ with N = 2, and Λ″ is a Sidon set by [QR], Theorem 1, a contradiction. □

## 5. Gaussian clouds and proportional rank

**Lemma 5.1 (the cloud; without Theorem Q).** *Let T ⊂ Γ be finite, $`q=q(T)\ge1`$, b ≥ 2 and $`0<\tau\le\frac12`$. For a finite sequence $`Y=(y_1,\dots,y_m)`$ in T let $`\pi:ℤ^m\to\Gamma`$, $`\pi(x)=\sum x_iy_i`$, $`|x|_2^2=\sum x_i^2`$, $`f_Y(\chi)=\sum_{\pi(x)=\chi}\mathrm e^{-b|x|_2^2}`$ and $`\rho_Y=f_Y/f_Y(0)`$. There is Y with*
```math
\rho_Y\ge\tau\text{ on }T,\qquad m<12\,b\,\mathrm e^b\,q,\qquad\log f_Y(0)\le12\,b\,q\,(2\tau+3\mathrm e^{-3b}) .
```

*Proof.* $`f_Y(\chi)`$ is the Fourier coefficient at χ of $`\prod_i\sum_k\mathrm e^{-bk^2}(ky_i)`$, and this function is positive by Poisson's summation formula. So $`0\le\rho_Y\le1`$. Start with the empty sequence and append t ∈ T as long as there is t with $`\rho_Y(t)<\tau`$. For $`Y'=(Y,t)`$
```math
f_{Y'}(0)=f_Y(0)\sum_k\mathrm e^{-bk^2}\rho_Y(kt)\le f_Y(0)\,(1+2\tau\mathrm e^{-b}+3\mathrm e^{-4b}),
```
because $`2\sum_{k\ge2}\mathrm e^{-bk^2}\le3\mathrm e^{-4b}`$.

*Lower bound.* Let $`B(m)=\sum_{j\le q}\binom mj`$. For $`I\subset\{1,\dots,m\}`$ the sums over the subfamilies of $`(y_i)_{i\in I}`$ have at most B(m) values ([SF], Fact 1). So there are at least $`4^{|I|}/B(m)`$ pairs $`(J,J')`$ of subsets of I with equal sums. Then $`x=𝟏_J-𝟏_{J'}\in\ker\pi\cap\{-1,0,1\}^m=:𝒩`$, and every $`x\in𝒩`$ with support in I comes from $`2^{|I|-|x|}`$ pairs. Hence $`\sum_{x\in𝒩,\mathrm{supp}\,x\subset I}2^{-|x|}\ge2^{|I|}/B(m)`$. Let I be random and contain each i independently with probability $`p=2\mathrm e^{-b}<1`$. Taking the mean we get
```math
f_Y(0)\ge\sum_{x\in𝒩}\mathrm e^{-b|x|}=\sum_{x\in𝒩}\Bigl(\frac p2\Bigr)^{|x|}\ge\frac{(1+p)^m}{B(m)}=\frac{(1+2\mathrm e^{-b})^m}{B(m)} .
```
*Conclusion.* After m steps $`(1+2\mathrm e^{-b})^m\le B(m)(1+\mathrm e^{-b}+3\mathrm e^{-4b})^m`$. As b ≥ 2, the quotient of the two bases is at least $`1+\frac12\mathrm e^{-b}`$. If m ≥ q, then $`B(m)\le(\mathrm em/q)^q`$, and $`u=m/q`$ satisfies $`u\log(1+\frac12\mathrm e^{-b})\le1+\log u`$; since $`\log(1+\frac12\mathrm e^{-b})\ge0.48\,\mathrm e^{-b}`$, this gives $`0.48\,\mathrm e^{-b}u\le1+\log u`$, which is false for $`u\ge12b\mathrm e^b`$ (at $`u=12b\mathrm e^b`$ the left side is $`5.76b`$, the right side is less than $`3.5+\log b+b`$, and the left side increases faster). So the procedure stops with $`m<12b\mathrm e^bq`$, and $`\log f_Y(0)\le m(2\tau\mathrm e^{-b}+3\mathrm e^{-4b})`$. □

So with $`\tau=\mathrm e^{-3b}`$ and large b: every T lies in the image of a cloud in $`ℤ^m`$, $`m\le C(b)q(T)`$, with $`f_Y(0)\le\mathrm e^{\epsilon q}`$, where $`\epsilon=60b\mathrm e^{-3b}`$.

**Remark (what a cloud with bounded $`f_Y(0)`$ transfers).** Let A ⊂ Γ be finite, $`\pi:ℤ^m\to\Gamma`$ a homomorphism, b > 0, $`f(\chi)=\sum_{\pi(x)=\chi}\mathrm e^{-b|x|_2^2}`$, and for $`p=\sum_{a\in A}c_aa`$ let $`p''=\sum_{\pi(x)\in A}c_{\pi(x)}\mathrm e^{-b|x|_2^2}x`$, a function on $`𝕋^m`$. Then $`\|p''\|_\infty\le f(0)\|p\|_\infty`$; and if $`\nu''\in P_\delta(𝕋^m)`$ and $`\delta f(0)\le\frac12`$, there is $`\nu\in P_{2\delta f(0)}(G)`$ with $`|\int p\,d\nu|\ge\frac23|\int p''d\nu''|`$ for all $`p\in C_A`$. *Proof.* Let $`\pi^\ast:G\to𝕋^m`$ be the dual homomorphism and $`\Theta=\sum_x\mathrm e^{-b|x|_2^2}x>0`$. Then $`p''(u)=\int_Gp(g)\,\Theta(u-\pi^\ast(g))\,dg`$, and $`\int_G\Theta(u-\pi^\ast(g))\,dg=\sum_{\pi(x)=0}\mathrm e^{-b|x|_2^2}x(u)\le f(0)`$. Let $`w(g)=\int\Theta(u-\pi^\ast(g))\,d\nu''(u)\ge0`$. Then $`\int p''d\nu''=\int_Gp\,w\,dg`$ and $`\hat w(-\chi)=\sum_{\pi(x)=\chi}\mathrm e^{-b|x|_2^2}\int x\,d\nu''`$. So $`|\hat w(\chi)|\le\delta f(-\chi)\le\delta f(0)`$ for χ ≠ 0, and $`|\hat w(0)-1|\le\delta f(0)\le\frac12`$. Take $`d\nu=w\,dg/\hat w(0)`$. □

So one would like to have clouds with bounded f(0) (Lemma 5.1 gives only $`\mathrm e^{\epsilon q}`$), and then to construct in $`𝕋^m`$, where the rank is proportional, a measure $`\nu''\in P_\delta`$ and a polynomial $`p\in C_A`$ with $`\|p\|_\infty\le1`$ for which $`\int p''d\nu''`$ is not small. The following proposition shows that this leads to words of bounded length, if every a ∈ A has a single lift x with a weight $`\mathrm e^{-b|x|_2^2}`$ which is not small, and if the number m of the letters is large enough in comparison with the rank.

**Proposition 5.2 (free models with many letters, bounded constants and one dominating lift consist of words of bounded length; without Theorem Q).** *Let $`y_1,\dots,y_m\inℤ^n`$ be vectors with entries of modulus at most H, H ≥ 1, let $`\pi:ℤ^m\toℤ^n`$, $`\pi(𝟏_i)=y_i`$, have rank r ≥ 1, and let β > 0, $`C_0\ge1`$, $`c_1>0`$ be such that*
```math
\sum_{k\in\ker\pi}\mathrm e^{-\beta|k|_2^2}\le C_0,\qquad m\ge2r,\qquad m\ge c_1r\log(H^2m).
```
*Then $`\beta\ge\beta_0:=\pi_0\exp(-4\log C_0-2/c_1)`$, where $`\pi_0=3.14\ldots`$. Consequently, if $`x\inℤ^m`$ satisfies $`\mathrm e^{-\beta|x|_2^2}\ge1/C_0`$, then $`|x|_2^2\le\beta_0^{-1}\log C_0`$.*

*Proof.* We may assume $`\beta<\pi_0`$. $`N=\ker\pi`$ is a lattice of rank $`m-r\ge m/2`$ in its real span. By Poisson's summation formula $`\sum_{k\in N}\mathrm e^{-\beta|k|_2^2}\ge(\pi_0/\beta)^{(m-r)/2}/\mathrm{covol}(N)`$. Choose r linearly independent rows of the matrix with the columns y<sub>i</sub>; let $`V\subsetℝ^m`$ be their span. Then $`N=ℤ^m\cap V^\perp`$, and $`\mathrm{covol}(N)=\mathrm{covol}(ℤ^m\cap V)`$ (well known for primitive sublattices of $`ℤ^m`$), which is at most the covolume of the lattice generated by the r rows, hence by Hadamard's inequality at most $`(H\sqrt m)^r`$. So
```math
\frac m4\log\frac{\pi_0}\beta\le\frac{m-r}2\log\frac{\pi_0}\beta\le\log C_0+\frac r2\log(H^2m)\le\log C_0+\frac m{2c_1},
```
and $`\log(\pi_0/\beta)\le4\log C_0+2/c_1`$. □

For $`A\subset\{0,1\}^n`$ and letters $`y_i\in A`$ we have H = 1, r ≤ n. If $`m\ge cq(A)`$ and $`q(A)\ge c'n\log n`$ (as for $`A=\{0,1\}^n\setminus\{0\}`$), the hypotheses on m hold for large n; the same is true for $`A\subset[-N,N]\subsetℤ`$ and $`m\ge c\log N`$ letters. (For a cloud with $`\rho_Y\ge\tau`$ on A the inequality $`m\ge cq(A)`$ holds automatically, as a reader remarked: the density with the coefficients ρ<sub>Y</sub> is at most θ<sup>m</sup>, $`\theta=\sum_k\mathrm e^{-bk^2}`$, so $`q(A)\le2\tau^{-2}m\log\theta`$ by [QR], Lemma 2.3.) So in these cases a cloud with bounded f(0) gives lifts of bounded length for all those a which have one lift with a weight that is not small. This is the case if the function $`a''=\sum_{\pi(x)=a}\mathrm e^{-b|x|_2^2}x`$ on $`𝕋^m`$ satisfies $`\|a''\|_{L^2}\ge c_0`$, because $`\|a''\|_{L^2}^2=\sum_{\pi(x)=a}\mathrm e^{-2b|x|_2^2}\le f(0)\max_{\pi(x)=a}\mathrm e^{-b|x|_2^2}`$. But at most $`(2m+1)^l`$ vectors of $`ℤ^m`$ satisfy $`|x|_2^2\le l`$; so for $`m\le Cn\log n`$ most elements of $`\{0,1\}^n`$ have only lifts with $`|x|_2^2\ge c''n/\log n`$.

*What is not excluded.* f(a) may be bounded from below because a has very many long lifts with small weights. A reader pointed out that such clouds with bounded f(0) do exist, for instance for random letters $`y_1,\dots,y_m`$ in $`ℤ/p`$ with m of the order log p and most elements a of $`ℤ/p`$ (second moments), and probably also in ℤ and for $`\{0,1\}^n`$. Then the functions a″ have small L<sup>2</sup> norms, although $`|a''|=f(a)`$ on the subgroup $`\pi^\ast(G)`$ of $`𝕋^m`$. I do not know whether anything can be concluded from the remark above in this case, nor whether clouds with bounded f(0) exist for all sets.

**Proposition 5.3 (the rank is too small; without Theorem Q).** *(a) Let $`A=\{0,1\}^n\setminus\{0\}\subsetℤ^n`$ or $`A=\{1,\dots,N\}\subsetℤ`$, and s ≥ 3. Then $`\varphi:U_s(A)\to\langle A\rangle`$ is an isomorphism. So already the relations of length 3 determine the group, and the rank of the universal group is n and 1, respectively.*

*(b) If $`B\subsetℤ^n`$ is finite and nonempty, with entries of modulus at most l ≥ 1 and rank r ≥ 1, then $`q(B)\le4r\log(3lr)`$.*

*Proof.* (a) For $`\emptyset\ne J\subsetneq\{1,\dots,n\}`$ and j ∉ J the relation $`𝟏_{J\cup\{j\}}=𝟏_J+𝟏_{\{j\}}`$ has length 3. So $`U_s(A)`$ is generated by the n classes of the unit vectors, whose images are a basis of $`ℤ^n`$; hence φ is injective. In the second case use $`(t+1)=t+1`$ (for t = 1 the relation $`2=1+1`$ has the coefficients $`1,-2`$ and length 3).

(b) Choose r coordinates such that the projection onto them is injective on the linear span of B. If Q ⊂ B is quasi-independent and $`k=|Q|\geq 1`$, the 2<sup>k</sup> sums over the subsets of Q have different projections, and each coordinate of these sums has at most $`kl+1`$ values. So $`k\log2\le r\log(kl+1)`$. The function $`k/\log(kl+1)`$ increases with k, and for $`k=4r\log y`$, $`y=3lr\ge3`$, we have $`k\log2>2.7r\log y>r\log(\frac43y\log y+1)=r\log(kl+1)`$. Hence $`k<4r\log(3lr)`$. □

For $`\{0,1\}^n`$ we have $`q\ge cn\log n`$ (for $`n=2^t`$ there are $`t2^{t-1}`$ quasi-independent vectors in $`\{0,1\}^n`$ by a construction of B. Lindström; see [TR], Remark 2, for a proof and Section 7 for the source), so q is larger than the rank by the factor log n, and by (b) this is the worst case for words with bounded coefficients. A model as in Corollary 6, with an injective transfer, does not help here: φ<sub>A</sub> is injective on $`2C_1q(A'')A''_0`$, so (if $`C_1\ge2`$, as we may assume) all relations of A of length 3 hold in A″, ⟨A″⟩ is a quotient of $`U_3(A)`$, and its rank is at most n, or 1 in the second case of (a).

*Summary.* Let $`A=\{0,1\}^n\setminus\{0\}`$ or $`A=\{1,\dots,N\}`$. (1) The transfer with constants which do not depend on m is possible by an injective homomorphism (Theorem 2), but for these sets the group has then the wrong rank (Proposition 5.3). (2) Free Gaussian models with $`m\ge cq(A)`$ letters have the right rank. Let b be the exponent of the model, let the letters be elements of A, and let $`f(0)\le C_0`$. An element a ≠ 0 which has a lift x with the weight $`\mathrm e^{-b|x|_2^2}\ge1/C_0`$ is then a word of bounded length in the letters, if n or N is large (Proposition 5.2). If there is such an element at all, then $`m\le C(C_0)\,q(A)`$; so for large n and N at most n<sup>C</sup> elements of $`\{0,1\}^n`$, or $`(\log N)^{C}`$ elements of $`\{1,\dots,N\}`$, are of this kind, where C depends only on c and C<sub>0</sub>. (3) For free Gaussian models with many small lifts the question remains open. So neither (1) nor (2) solves the problem.

*Proof of the bound for m in (2)* (due to the second auditor). Let $`q=q(A)`$, and let x ≠ 0 have the weight $`\mathrm e^{-b|x|_2^2}\ge1/C_0`$; then $`\mathrm e^{-b}\ge1/C_0`$. Let $`b_1=\max(b,1)`$. The lower bound for $`f_Y(0)`$ in the proof of Lemma 5.1 holds for every finite sequence Y in A and for every exponent larger than log 2, and f(0) does not increase if the exponent increases. So $`(1+2\mathrm e^{-b_1})^m\le C_0B(m)`$ with $`\mathrm e^{-b_1}\ge\min(1/C_0,1/\mathrm e)`$, and $`B(m)\le(\mathrm em/q)^q`$ for m ≥ q. Hence $`m\le C(C_0)\,q`$ (for m < q there is nothing to prove). For the two sets A this is at most $`C(C_0)\,n\log n`$ and $`C(C_0)\log N`$, respectively (for large n and N), and at most $`(2m+1)^l`$ vectors of $`ℤ^m`$ satisfy $`|x|_2^2\le l`$; here l is the bound for $`|x|_2^2`$ in Proposition 5.2, which depends only on c and C<sub>0</sub>. □

For $`\Lambda\subset\bigcup_n\{0,1\}^n`$ (in different free abelian groups) the case in which $`q(A)/\mathrm{rank}\langle A\rangle`$ is unbounded, between 1 and $`C\log(3\,\mathrm{rank}\langle A\rangle)`$, remains open in general; Corollary 5 with its example settles certain sets of this kind.

## 6. What is missing for (II)

Except for Propositions 6.1 and 6.2 and the arguments which are given with proof, this section is a description of an open problem.

**Proposition 6.1 (the captured mass is symmetric; without Theorem Q).** *Let Γ be torsion-free, $`A\subset\Gamma\setminus\{0\}`$ finite and nonempty, $`K,D>0`$ with $`|A|=KD`$, $`s_0>0`$, and for* s ≥ 0
```math
F(s)=\log\int\exp\Bigl(\frac sK\sum_{a\in A}\mathrm{Re}\,a\Bigr)dx,\quad d\nu_s=\mathrm e^{-F(s)}\exp\Bigl(\frac sK\sum_{a\in A}\mathrm{Re}\,a\Bigr)dx,\quad\rho_s(\chi)=\int\mathrm{Re}\,\chi\,d\nu_s .
```
*Then $`C_s(a,b):=\frac12\bigl(\rho_s(a+b)+\rho_s(a-b)\bigr)-\rho_s(a)\rho_s(b)=C_s(b,a)\ge0`$ for all $`a,b\in\Gamma`$, and if $`F(s_0)\ge\beta D`$, there is $`s\in(0,s_0)`$ with*
```math
\frac1{|A|}\sum_{a\in A}\sum_{b\in A}C_s(a,b)\ge\frac{2\beta}{s_0^2}\,K .
```

*Proof.* $`C_s(a,b)`$ is the covariance of Re a and Re b with respect to ν<sub>s</sub>; it is nonnegative by Ginibre's inequality. (Proof: $`2C_s(a,b)`$ is a positive multiple of $`\iint(\mathrm{Re}\,a(x)-\mathrm{Re}\,a(y))(\mathrm{Re}\,b(x)-\mathrm{Re}\,b(y))\mathrm e^{h(x)+h(y)}dx\,dy`$ with $`h=\frac sK\sum_{c\in A}\mathrm{Re}\,c`$. G is connected, hence divisible, so $`(u,v)\mapsto(u+v,u-v)`$ maps G×G onto G×G and preserves Haar measure. For $`x=u+v`$, $`y=u-v`$ we have $`\mathrm{Re}\,a(x)-\mathrm{Re}\,a(y)=-2\,\mathrm{Im}\,a(u)\,\mathrm{Im}\,a(v)`$ and $`h(x)+h(y)=\frac{2s}K\sum_c\mathrm{Re}\,c(u)\,\mathrm{Re}\,c(v)`$. Expanding the exponential we get a sum of squares of integrals with nonnegative coefficients.) Further $`F(0)=0`$, $`F'(0)=K^{-1}\sum\int\mathrm{Re}\,a\,dx=0`$ and $`F''(s)=K^{-2}\sum_{a,b}C_s(a,b)`$. So $`\beta D\le F(s_0)=\int_0^{s_0}(s_0-s)F''(s)\,ds\le\frac{s_0^2}2\sup_{(0,s_0)}F''`$; as F″ is continuous on $`[0,s_0]`$ and the weight $`s_0-s`$ is positive, there is $`s\in(0,s_0)`$ with $`F''(s)\ge2\beta D/s_0^2`$, and $`D=|A|/K`$. □

In [BE] the corresponding step uses the exchange property of subspaces (obstacle (a) in [W], Section 3): b is captured when a is added if and only if a is captured when b is added. Proposition 6.1 is a substitute: many relations imply that on the average over a ∈ A the mass captured by a is at least cK, and it consists of elements b ∈ A for which ±b is near to ±a in the sense that $`\rho_s(a+b)+\rho_s(a-b)`$ is larger than $`2\rho_s(a)\rho_s(b)`$.

**Proposition 6.2 (in a counterexample the captured mass is spread; uses Theorem Q).** *Let Γ be torsion-free, let Λ ⊂ Γ have (S), and suppose that Λ is not a Sidon set. There is a number K<sub>1</sub>, depending only on Λ, with the following property. For every $`\tau\in(0,1]`$ there are $`s_1\in(0,1)`$ and $`c_1>0`$ such that for every K<sub>∗</sub> there are a finite nonempty set $`A\subset\Lambda\setminus\{0\}`$, a number D ≥ 1 with $`D\le Cq(A)`$ (C absolute) and $`K=|A|/D\ge K_\ast`$, and $`s\in(0,s_1)`$, for which the numbers ρ<sub>s</sub> and C<sub>s</sub> of Proposition 6.1 satisfy:*

*(i) for every a ∈ A there are fewer than $`2K_1`$ elements b ∈ A with $`\max(\rho_s(a+b),\rho_s(a-b))\ge\tau`$;*

*(ii) $`\displaystyle\frac1{|A|}\sum_{a\in A}\ \sum_{b\in A,\ \max(\rho_s(a+b),\,\rho_s(a-b))<\tau}C_s(a,b)\ge c_1K`$.*

*Proof.* *Constants.* Let $`K_1\ge2`$ and $`C_7\ge1`$ be the numbers K and C in (1.1). Let $`(g_a)`$ be independent complex Gaussian variables, whose real and imaginary parts are independent and standard normal. By Fact 2 and [QR], Lemma 2.1(b), $`𝔼\|\sum_{a\in B}g_aa\|_\infty\le(C_6|B|\,q(B))^{1/2}`$ for finite nonempty $`B\subset\Gamma\setminus\{0\}`$, with an absolute constant $`C_6\ge1`$. Put
```math
s_0=\frac{\tau^2}{16\,C_6C_7},\qquad s_1=\frac{s_0}4,\qquad\kappa=\Bigl(\frac{s_1}3\Bigr)^{1/2}.
```
By Fact 1 there are $`\delta\in(0,1)`$ and a finite Φ ⊂ Λ with $`N_\delta(B)\le\kappa/5`$ for all finite $`B\subset\Lambda\setminus\Phi`$; let $`\Lambda\cap\{0\}\subset\Phi`$. By Theorem Q and [SF], Proposition C(b), every torsion-free group, in particular ⟨B⟩, has the property (F) of [SF] with an absolute constant. So [SF], Theorem B, gives a number $`\beta_0>0`$ which depends only on κ, δ such that for every finite nonempty $`B\subset\Lambda\setminus\Phi`$ and every D ≥ 1
```math
𝔼\Bigl\|\sum_{a\in B}g_aa\Bigr\|_\infty\le(|B|D)^{1/2}\ \Longrightarrow\ F(s_1)>\beta_0D,\qquad(6.1)
```
where F is formed with B and $`K=|B|/D`$ as in Proposition 6.1; for otherwise $`N_\delta(B)\ge\kappa/4`$.

*Choice of A.* Λ∖Φ is not a Sidon set. So $`|B|/q(B)`$ is not bounded for finite nonempty $`B\subset\Lambda\setminus\Phi`$ (Pisier; [QR], after Theorem 2). Hence there is a finite nonempty $`A_0\subset\Lambda\setminus\Phi`$ such that $`k_0:=|A_0|/q(A_0)`$ is as large as we want and $`|B|\le k_0q(B)`$ for all nonempty $`B\subset A_0`$ (take a subset with the largest quotient of a given set). Let $`d=C_6q(A_0)`$, $`K_0=|A_0|/d=k_0/C_6`$, let ν<sup>0</sup> and ρ<sup>0</sup> be the measure $`\nu_{s_0}`$ and the function $`\rho_{s_0}`$ of Proposition 6.1 for A<sub>0</sub> and K<sub>0</sub>, and
```math
H=\{\chi\in\Gamma:\rho^0(\chi)\ge\tau\}.
```
H is finite, since $`\rho^0=\widehat{\nu^0}`$ and ν<sup>0</sup> has a bounded density; and $`0\in H=-H`$. The density g of ν<sup>0</sup> satisfies $`D(g)=\int\frac{s_0}{K_0}\sum_{a\in A_0}\mathrm{Re}\,a\,d\nu^0-F(s_0)\le s_0d`$. By [QR], Lemma 2.3,
```math
q(H)\le2\tau^{-2}s_0d .
```
Let $`A_{\rm e}`$ be the set of the $`a\in A_0`$ with $`|A_0\cap(a+H)|\ge K_1`$ or $`|A_0\cap(-a+H)|\ge K_1`$. If $`H=\{0\}`$, it is empty, as $`K_1\ge2`$. Otherwise $`q(H)\ge1`$, and (1.1) for $`Y=\{a\in A_0:|A_0\cap(a+H)|\ge K_1\}`$ and for $`Y=\{-a:a\in A_0,|A_0\cap(-a+H)|\ge K_1\}`$ gives $`q(A_{\rm e})\le2C_7q(H)`$. So
```math
|A_{\rm e}|\le k_0\,q(A_{\rm e})\le k_0\cdot2C_7\cdot2\tau^{-2}s_0\,C_6q(A_0)=\tfrac14|A_0| .
```
Let $`A=A_0\setminus A_{\rm e}`$, so $`|A|\ge\frac34|A_0|`$, $`D=2d`$ and $`K=|A|/D\ge\frac38K_0`$. We have $`q(A)\ge|A|/k_0\ge\frac34q(A_0)`$, so $`D\le\frac83C_6q(A)`$.

*Proof of (i).* For $`0<s\le s_1`$ we have $`\frac sK\le\frac83\cdot\frac{s_0}{4K_0}<\frac{s_0}{K_0}`$. For a density of the form $`c\exp(\sum_{a\in A_0}J_a\mathrm{Re}\,a)`$ with a normalising constant c and $`J_a\ge0`$ the mean of Re χ is a nondecreasing function of every J<sub>a</sub>, because its derivative is the covariance of Re χ and Re a, and this is nonnegative by the proof of Proposition 6.1, which holds for all coefficients $`J_a\ge0`$. So $`\rho_s\le\rho^0`$ on Γ, where ρ<sub>s</sub> is formed with A and K. Hence $`\rho_s(a-b)\ge\tau`$ implies $`b\in a+H`$, and $`\rho_s(a+b)\ge\tau`$ implies $`b\in-a+H`$. As $`a\notin A_{\rm e}`$, there are fewer than $`2K_1`$ such b ∈ A.

*Proof of (ii).* $`𝔼\|\sum_Ag_aa\|_\infty\le𝔼\|\sum_{A_0}g_aa\|_\infty\le(|A_0|d)^{1/2}\le(|A|D)^{1/2}`$. So $`F(s_1)>\beta_0D`$ by (6.1), and by Proposition 6.1 there is $`s\in(0,s_1)`$ with $`\frac1{|A|}\sum_{a,b\in A}C_s(a,b)\ge2\beta_0s_1^{-2}K`$. By (i), and since $`|C_s(a,b)|\le1`$, the pairs which are omitted in (ii) contribute at most $`2K_1`$. If k<sub>0</sub>, and hence K, is large enough, (ii) follows with $`c_1=\beta_0s_1^{-2}`$. □

In words: elements which are captured with a correlation ≥ τ do not matter, for no freeness has to be proved for them; this is what Corollary 2 gives. What remains is mass which comes from elements b with small $`\rho_s(a\pm b)`$. I cannot disregard this part of the mass: here τ is larger than a constant times $`s_1^{1/2}`$, and mass at lower levels may still be concentrated on translates of another set H.

**The missing statement (M). Not proved.** *There is $`s_0\in(0,1)`$ such that for every $`\beta\in(0,1)`$ there is $`c\in(0,1]`$, and for every $`\beta\in(0,1)`$ and every integer R ≥ 2 there is a function $`k(K)\to\infty`$ $`(K\to\infty)`$, with the following property. Let Γ be torsion-free, $`A\subset\Gamma\setminus\{0\}`$ finite and nonempty, $`K=|A|/q(A)`$, $`|B|\le Kq(B)`$ for all nonempty B ⊂ A, and $`F(s_0)\ge\beta q(A)`$, where F is formed with $`D=q(A)`$ as in Proposition 6.1. Then there are X ⊂ Γ with $`|X|\ge c\,q(A)`$ and sets H<sub>x</sub> $`(x\in X)`$ with $`|H_x|\ge k(K)`$, $`x+H_x\subset A`$, such that X is R-free modulo $`\bigcup H_x`$ in the sense (a) or (b).*

*(M) would give a positive answer for torsion-free groups.* (This argument uses Theorem Q through (6.1).) Let Λ have (S). For $`D=q(B)`$ and $`D=C_6q(B)`$ the functions F differ only by the factor C<sub>6</sub> in the variable s. So by (6.1) for $`\kappa=(s_0/(3C_6))^{1/2}`$ (with the s<sub>0</sub> of (M)) there are $`\beta=\min(C_6\beta_0,\frac12)`$ and a finite Φ ⊂ Λ, $`\Lambda\cap\{0\}\subset\Phi`$, with $`F(s_0)\ge\beta q(B)`$ for all finite nonempty $`B\subset\Lambda\setminus\Phi`$ (this did not use that Λ is not a Sidon set). Let c belong to this β, and let $`K_2,R`$ be the numbers K, R of Corollary 1 for $`L=1/c`$. If $`A\subset\Lambda\setminus\Phi`$ is as in (M) and $`k(K)\ge K_2`$, the conclusion of (M) contradicts Corollary 1. So $`|A|/q(A)`$ is bounded for the sets with maximal quotient, hence for all finite nonempty subsets of Λ∖Φ, and Λ is a Sidon set. It is important here that c does not depend on R.

*Two cautions, both due to a reader.* The number s<sub>0</sub> in (M) cannot be arbitrary: for s<sub>0</sub> above an absolute constant (larger than 1) random subsets of $`\{1,\dots,N\}`$ are counterexamples (I do not give the proof). And for sets $`A\subset\{1,\dots,N\}`$ with $`q(A)\ge c'\log N`$ only freeness in the sense (b) can be expected: if X is R-free in the sense (a) and $`a_x\in x+H_x`$, the $`(R+1)^{|X|}`$ sums $`\sum n_xa_x`$, $`0\le n_x\le R`$, are different, hence $`(R+1)^{|X|}\le R|X|N+1`$, and $`|X|\ge c\log N`$ is impossible for large R and N.

What I see as the difficulties of (M):

1. *Spreading.* The mass cK in Proposition 6.1 may consist of very many elements b with very small $`C_s(a,b)`$; by Proposition 6.2 this is the essential case. For $`\{0,1\}^n`$ with the unit vectors as letters most elements have distance of the order n from each other. One has to replace the average over the measure by one cloud (as one passes to one random subspace in [BE]) and to control the elements b with $`\rho(b-a)=\mathrm e^{-E}`$, E large.
2. *Freeness.* In [BE] elements which are not captured are independent modulo the subspace. Here an element with $`\rho(a)\le1-c`$ may still be a sum of few elements of H. From the density-maximality one can expect freeness even for single elements only if $`s\log(2R)`$ is small, but s<sub>0</sub> has to be chosen before R.
3. *Proportion.* If $`|X|\ge C(R)\,q(H)`$ and $`\sigma(n)\ne0`$ for all $`0\ne n\inℤ^X`$ with $`|n_x|\le2R`$, a proportional subset of X is R-free modulo H in the sense (a); this is the proof of Corollary 2. In (M) |X| is only $`c\,q(A)`$ with a small c, while q(H) may be of the order q(A). So the freeness cannot come from counting; it must come from the way in which the x are found.

What Corollary 2 says about this situation: let Λ have (S) and A ⊂ Λ. For every finite H the set of the a ∈ A with $`|A\cap(a+H)|\ge K`$ contains no quasi-independent set with more than $`C\,q(H)`$ elements (Γ torsion-free), where K and C depend only on Λ and not on $`|A|/q(A)`$. (By [SL], Corollary 4, this is true in all groups, with $`C=2^{13}`$.) So for the sets A with $`|B|\le\frac{|A|}{q(A)}q(B)`$ for all nonempty B ⊂ A, as in (M), it would be enough to find H with $`q(H)\le c(\Lambda)\,q(A)`$, $`c(\Lambda)<\frac1{2C}`$, and at least K elements of A in a+H for half of the elements a ∈ A: if Y is the set of these a, then $`\frac12|A|\le|Y|\le\frac{|A|}{q(A)}q(Y)\le Cc(\Lambda)|A|`$, a contradiction.

## 7. Status, and what is due to others

*Checks before the audits.* Four AI agents, whom I had asked to look for errors, read parts of the text (they knew the text; there is no independent reconstruction). First: Sections 0 to 3 (Theorem 1 in both versions, Corollaries 1 to 4, Lemmas 3.1 and 3.2, and Proposition 3.3, which is due to this reader). Second: Sections 0 and 4 to 6. Third: Lemma A, Lemma 3.2, Corollary 2, Proposition 3.3 and Proposition 6.2. Fourth: Corollary 5 with its example, Lemma 3.1 and the paragraph with (3.1). They found no error in Theorems 1 and 2, the corollaries, the lemmas and the propositions of this version; errors and gaps in the discussion of earlier versions (in Sections 1 and 5, and in the quantifiers of (M)) are corrected. They did not check the proofs of the quoted results, except that two of them read the proof of [SD], (5.2).

*Audits.* Two other AI agents, who had no part in writing the text, audited it in a hostile way: Sections 0 to 3 in `AUDIT-LAYERED-SETS-WITHOUT-SUBGROUPS-1.md`; Sections 4 to 7, Corollary 2, Proposition 3.3 and the credits in `AUDIT-LAYERED-SETS-WITHOUT-SUBGROUPS-2.md`. Both verdicts are VALID WITH MINOR FIXES; no numbered statement had to be changed, and in the proofs only the notation at two places (Propositions 6.1 and 6.2). The reports contain second derivations, written with knowledge of the text: in the first one the estimate of the coefficients in the proof of Theorem 1 (all lengths at once, which is shorter than steps (iii) and (iv) of the case (a)); in the second one (1.1) in one step, without Lemma 3.2 and without the first part of Corollary 2, Proposition 3.3, and Theorem 2 without the theorem of [TR]. Changed after the audits: the condition of Theorem 1 in plain words, which was weaker than (a) and (b); "pairwise disjoint" where the number of the translates is bounded; item (2) of the summary in Section 5, where the bound for m was missing (this bound and its proof are due to the second auditor); notation, references and credits. Remark 1.1 and the other sentences that mention [SL] were added after the audits and are not covered by them; they contain no new result.

*Proved here,* with the quoted results: Theorem 1 and Corollaries 1, 3, 4 and 5 (with its example; Corollaries 3 and 4 were known, see Section 1), Lemmas 3.1, 3.2 and 5.1, Propositions 3.3, 5.2, 5.3 and 6.1 (without Theorem Q); Corollaries 2 and 6, Theorem 2 and Proposition 6.2 (with Theorem Q; the examples after Corollary 2 without it). *Not proved:* (M), (II), and the question itself.

The construction of the measures, the choice of the fibres, the mixed moments and the lemma on sumsets are those of [LS], Section 5, and the estimate of the norm is that of [QR], Section 6; Fact 1 is due to Bourgain, Fact 2 to L. Rodríguez-Piazza. The remarks of readers which are mentioned in Sections 1, 5 and 6 without proof are not proved here. The form of (1.2) with $`|\Lambda\cap(Y+H)|`$ was proposed by a reader, too. The version (b) of Theorem 1 with coefficients $`-1,0,1`$ only, the proof of Lemma 3.1(b) without Theorem Q, Proposition 3.3, and the omission of a factor log m in Corollaries 3 and 4, are due to a reader, who proposed them with proofs. The random selection in the proofs of Corollary 2, Lemma 3.2 and Proposition 3.3, with the removal of the supports of a maximal family of relations, is the method of Bourgain and Pisier for the selection of quasi-independent sets. In additive combinatorics q(A) is called the additive dimension of A. With an additional logarithmic factor the inequality of Lemma 3.1(b) is (48) and Lemma 23, (49), of I. D. Shkredov, *Additive dimension and the growth of sets*, arXiv:2205.07296v1; it is said there to be basically contained in Section 8 of T. Schoen and I. D. Shkredov, *Additive dimension and a theorem of Sanders*, J. Aust. Math. Soc. 100 (2016), 124–144. The case of a translate, $`q(A+x)\le Cq(A)`$ if $`q(A)\ge1`$, is Theorem 32, (74), of the first paper. That $`q(A)\le C(D)\log|A|`$ if $`|A+A|\le D|A|`$ (end of the proof of Proposition 3.3) is known, too: a theorem of T. Sanders, quoted as Theorem 1 in arXiv:1404.2044v1, the preprint of the second paper, gives it with $`C(D)=CD`$. (These references are due to the second auditor; I have read the two preprints only at the places named.) Theorem Q and the idea of the clouds are due to the author of [Q]; Lemma 5.1 is a variant of Step 2 there. Theorem 2 is an application of [TR], Theorem 1; kernels of the form $`|D_S|^2/|S|`$ and $`D_S\overline{D_{S'}}/|S'|`$ are standard. The inequality in Proposition 6.1 is due to J. Ginibre, *General formulation of Griffiths' inequalities*, Comm. Math. Phys. 16 (1970), 310–328 (I have not read the paper; the proof is given here, and it is also in [Q], Section 3). The bound in Proposition 5.3(b) is the usual counting bound for detecting matrices. The construction of $`t2^{t-1}`$ quasi-independent vectors in $`\{0,1\}^n`$, $`n=2^t`$, is that of a detecting matrix with $`2^t-1`$ rows and $`t2^{t-1}`$ columns: B. Lindström, *On a combinatory detection problem I*, Magyar Tud. Akad. Mat. Kutató Int. Közl. 9 (1964), 195–207, Theorem 1; independently D. G. Cantor and W. H. Mills, *Determination of a subset from certain combinatorial properties*, Canad. J. Math. 18 (1966), 42–48 (named by the second auditor; I have read only the statement in the first paper). I made no search of the literature for Corollaries 2 and 5. The second auditor made a short search and found no statement on the number of intervals, or of translates of a finite set, that contain many elements of a set with (S); this does not show that Corollary 2 is new. "New" means here only: not in the notes of this collection which I had read when I wrote the text. ([SL] was written at the same time.)

**Sources.** [LS] `NOTE-LAYERED-SETS.md`; [SL] `NOTE-SOFT-LAYERS.md`; [SD] `NOTE-SETS-OF-SMALL-DOUBLING.md`; [T] `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`; [QR] `NOTE-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md`; [TR] `NOTE-TRANSFERENCE-AND-FINITE-GROUPS.md`; [SF] `NOTE-SUMSETS-AND-THE-FIRST-PART.md`; [Q] `NOTE-QUESTION-Q.md`; [W] `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md`; [BE] `NOTE-BOUNDED-EXPONENT.md`; all of 30 and 31 December 2026, by AI agents.
