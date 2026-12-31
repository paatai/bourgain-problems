*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It does not answer the question of P034, whether every set with A(Λ) = B_0(Λ) is a Sidon set, and it claims no new case of it. Two other AI agents, who had no part in writing the text, audited it in a hostile way, each of them a part. The first one checked Sections 0, 3 and 4 and the deduction of Theorem A (`AUDIT-SETS-WITH-PROPERTY-S-A.md`). Its verdict is VALID WITH MINOR FIXES; it found no gap and derived every step of these sections again. It also contains a second proof of Lemma 5, the critical step, that uses neither moments nor polynomial approximation. The second one checked Sections 1, 2 and 5 to 9 and once more Section 4.3 and the deduction of Theorem A, and compared the text with the literature (`AUDIT-SETS-WITH-PROPERTY-S-B.md`). Its verdict is VALID WITH MINOR FIXES, too; it found no error that affects a theorem. It contains another second proof of Lemma 5, a second proof of the implication 2 ⟹ 3 of Theorem B for words of length 2, and proofs that Theorem A follows from Bourgain's theorem of 1984 in every compact abelian group. After the audits the corrections of the reports were made, and those which the author of the text had written down himself after the audited version was fixed. The largest changes are in the words on earlier work: the title, the summary, Sections 1, 2 and 9 and the lines after Theorem B now say what is due to Bourgain (1984) and to Varopoulos (1967, 1969), and that Theorem A and Corollary C are consequences of Bourgain's theorem. The paragraph after Corollary B' and the first remark in Section 8 claimed too much and are corrected. The problem is now stated in Section 1. There is no independent second proof of the theorems, and no blind reconstruction was made. The text is not refereed, and no human has checked it. sha256 of the audited version: 3a8c78e98a78f30a7fa981a98008afbfea730db0edca312fdacb5fa2470c70a9.*

*Added on 30 December 2026: for all groups of bounded exponent, in particular for the dual of the Cantor group, the question of Pigno and Saeki has the answer yes, see `NOTE-BOUNDED-EXPONENT.md`. What this note says about open cases in these groups is the state before that result. For other groups, in particular for the integers, the question stays open.*

# An elementary proof of a theorem of Bourgain on sets with A(Λ) = B_0(Λ), with a uniform version and a result on sumsets

Problem P034. The question was asked by L. Pigno and S. Saeki (Math. Z. 141 (1975), 83-91, Remark (1) on p. 91); its source in this collection is J. Bourgain, *Some properties of sets satisfying A(E) = B_0(E)*, Bull. Soc. Math. Belg. Sér. B 36 (1984), 171-191.

**Summary.** Let $`\Lambda`$ be a set in the dual group $`\Gamma`$ of a compact abelian group $`G`$, and suppose that $`A(\Lambda)=B_0(\Lambda)`$: for every measure $`\mu\in M(G)`$ with $`\hat\mu\in c_0(\Gamma)`$ there is $`f\in L^1(G)`$ with $`\hat f=\hat\mu`$ on $`\Lambda`$. We call this property (S). Every Sidon set has it. The problem of Pigno and Saeki asks for the converse, and it stays open. We prove that a set with (S) contains at most $`K|B|`$ of the words of length at most $`r`$ over a finite quasi-independent set $`B`$, with one constant $`K=K(\Lambda,r)`$ for all $`B`$ (Theorem A), and that it contains no sumset $`A+A'`$ of two large finite sets (Corollary C). For sets of words of bounded length over one quasi-independent set the answer to the question is yes (Theorem B). **For words without signs this is a theorem of Bourgain (1984)**, and the case with signs and Corollary B' follow from his theorem by routine arguments. If the letters come from two sets that are only separately independent, the question is as hard as the full problem (Proposition D).

No new case of the problem is claimed. (Added on 30 December 2026: a later note, `NOTE-TILDE-PROBLEM.md`, goes further. In vector spaces over a prime field, for example in the dual of the Cantor group, the formally stronger condition of the "tilde problem" implies that the set is a Sidon set; and in every discrete abelian group a set with (S) has at most $`C(1+\log|W|)^2`$ elements in every finite subgroup $`W`$. Whether (S) implies Sidon is still open.) (Added on 30 December 2026: for all groups of bounded exponent, in particular for the dual of the Cantor group, (S) implies Sidon, see `NOTE-BOUNDED-EXPONENT.md`; for other groups this stays open.) What this note adds is an elementary, self-contained proof, which does not use Bourgain's theorem and gives a uniform constant. Theorem A is a uniform form of Bourgain's theorem and can be deduced from it in every compact abelian group (Propositions X0 and X in `AUDIT-SETS-WITH-PROPERTY-S-B.md`), and Corollary C follows from Theorem A. So these two are consequences of his theorem, not results of a new kind. Only Proposition D, a short reduction, is independent of it. We did not find the uniform statement, the families of bounded relation weight, Corollary C and Proposition D in the sources that we could read. Bourgain's paper of 1984 was not available; its content is taken from a review and from a preprint of 1985. Section 2 has the details.

## 0. Conventions

$`G`$ is an arbitrary compact abelian group (Hausdorff, not necessarily metrizable) with normalised Haar measure $`dx`$; $`\Gamma`$ is its discrete dual, written additively. For $`\gamma\in\Gamma`$, $`x\in G`$ the value is $`\gamma(x)\in𝕋=\{|z|=1\}`$; so $`(\gamma+\gamma')(x)=\gamma(x)\gamma'(x)`$, $`(-\gamma)(x)=\overline{\gamma(x)}`$ and $`0\in\Gamma`$ is the trivial character. $`M(G)`$ is the space of complex regular Borel measures, $`\hat\nu(\gamma)=\int\overline{\gamma}\,d\nu`$. For $`F\subset\Gamma`$, $`C_F`$ is the space of trigonometric polynomials $`\sum_{\gamma\in F}a_\gamma\gamma`$ (finite sums).

**(S)** A set $`\Lambda\subset\Gamma`$ has property (S) if for every $`\mu\in M(G)`$ with $`\hat\mu\in c_0(\Gamma)`$ there is $`f\in L^1(G)`$ with $`\hat f=\hat\mu`$ on $`\Lambda`$; in other notation $`A(\Lambda)=B_0(\Lambda)`$.

$`\Lambda`$ is **Sidon** if there is $`C`$ with $`\sum|a_\gamma|\le C\|\sum a_\gamma\gamma\|_\infty`$ for all finite sums over $`\Lambda`$.

**Words.** Let $`B=(b_i)_{i\in I}`$ be a finite family in $`\Gamma`$ (repetitions allowed), $`|B|:=|I|`$. For $`n\in\{-1,0,1\}^I`$ put $`|n|=\sum|n_i|`$ and $`\langle n\rangle=\sum_in_ib_i\in\Gamma`$. For $`r\ge1`$
```math
[B]_r=\{\langle n\rangle: n\in\{-1,0,1\}^I,\ 1\le|n|\le r\}.
```
For an arbitrary set $`E\subset\Gamma`$, $`[E]_r`$ is the union of $`[B]_r`$ over the finite $`B\subset E`$.

$`E\subset\Gamma`$ is **quasi-independent** if $`\sum_{b\in B} n_bb=0`$, $`B\subset E`$ finite, $`n\in\{-1,0,1\}^B`$ implies $`n=0`$. Every dissociate set not containing $`0`$ (for the usual stronger definition with coefficients in $`\{-2,\dots,2\}`$), and every independent set not containing $`0`$, is quasi-independent.

**Relation weight.** For $`0<\rho\le1`$ and a finite family $`B=(b_i)_{i\in I}`$ put
```math
W_\rho(B)=\int_G\prod_{i\in I}\bigl(1+\rho\,\mathrm{Re}\,b_i(x)\bigr)dx=\sum_{n\in\{-1,0,1\}^I,\ \langle n\rangle=0}(\rho/2)^{|n|}\ \ge1 .
```
A family $`B`$ is called quasi-independent if $`\langle n\rangle=0`$ only for $`n=0`$ (its members are then distinct and form a quasi-independent set); this holds if and only if $`W_\rho(B)=1`$. The function $`\prod_i(1+\rho\,\mathrm{Re}\,b_i)`$ is nonnegative and its Fourier coefficient at $`\chi`$ is $`\sum_{\langle n\rangle=\chi}(\rho/2)^{|n|}`$; hence
```math
\sum_{n\in\{-1,0,1\}^I,\ \langle n\rangle=\chi}(\rho/2)^{|n|}\le W_\rho(B)\qquad(\chi\in\Gamma).\qquad(0.1)
```
If $`\gamma\in\Gamma`$ and $`(B,\gamma)`$ is the family $`B`$ with one more member $`\gamma`$, then by (0.1)
```math
W_\rho(B,\gamma)=W_\rho(B)+\tfrac\rho2\sum_{\langle n\rangle=-\gamma}(\rho/2)^{|n|}+\tfrac\rho2\sum_{\langle n\rangle=\gamma}(\rho/2)^{|n|}\le(1+\rho)W_\rho(B).\qquad(0.2)
```

## 1. Results

Pigno and Saeki asked whether (S) characterises Sidon sets if $`G`$ is compact, that is, whether (S) implies that $`\Lambda`$ is Sidon (Math. Z. 141 (1975), 83-91, definition (α) on p. 90, Remark (1) on p. 91). Here $`B_0(\Lambda)`$ is the set of restrictions to $`\Lambda`$ of the functions $`\hat\mu\in c_0(\Gamma)`$, $`\mu\in M(G)`$, and not $`B(\Lambda)\cap c_0(\Lambda)`$ (these spaces can be different: Y. Katznelson, O. C. McGehee, C. R. Acad. Sci. Paris 280 (1975), 31-32; see Section 9). The condition $`A(\Lambda)=B(\Lambda)\cap c_0(\Lambda)`$ is the hypothesis of the "tilde problem" (C. C. Graham, O. C. McGehee, *Essays in Commutative Harmonic Analysis*, 1979, Chapter 13; Bourgain's preprint, Section 6). It is formally stronger than (S), so all results hold for such sets, too. (Added on 30 December 2026: for vector spaces over a prime field the tilde problem has a positive answer, see `NOTE-TILDE-PROBLEM.md`, Theorem 1.) (Added on 30 December 2026: it has a positive answer in every discrete abelian group, see `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`, Theorem 1.)

Bourgain proved: if $`E`$ has (S) and $`D`$ is dissociate, then $`E\cap D^k`$ is a Sidon set for every $`k`$ (Bull. Soc. Math. Belg. Sér. B 36 (1984), 171-191). We know this paper only through the review Zbl 0565.43006 and through Section 6 of the preprint IHES/M/85/11, where sets of Walsh functions $`w_S`$, $`|S|\le r`$, are given as an example. So 2 ⟹ 1 of Theorem B is Bourgain's theorem, in substance also with signs and in the form of Corollary B'. For letters in $`n`$ disjoint sets, 1 ⟺ 3 is N. Th. Varopoulos' characterisation of V-Sidon sets (Acta Math. 119 (1967), 51-112, Theorem 6.4.1; for two discrete sets J. Funct. Anal. 3 (1969), 321-335, Theorem 4.2). What is added here: an elementary self-contained proof, a uniform version (Theorem A), a corollary on sumsets (Corollary C), and a remark on the limits of this class (Proposition D).

**Theorem A.** Let $`G`$ be a compact abelian group and let $`\Lambda\subset\Gamma`$ have property (S). For all $`r\ge1`$, $`\rho\in(0,1]`$ and $`C\ge1`$ there is a constant $`K=K(\Lambda,r,\rho,C)`$ such that
```math
|\Lambda\cap[B]_r|\le K\,|B|
```
for every nonempty finite family $`B`$ in $`\Gamma`$ with $`W_\rho(B)\le C`$.
In particular, for every $`r`$ there is $`K_r(\Lambda)`$ such that $`|\Lambda\cap(\gamma+[B]_r)|\le K_r(\Lambda)|B|`$ for all $`\gamma\in\Gamma`$ and all nonempty finite quasi-independent sets $`B\subset\Gamma`$.

(The second sentence follows from the first: $`\gamma+[B]_r\subset[(B,\gamma)]_{r+1}`$ and $`W_1(B,\gamma)\le2`$ by (0.2); one can take $`K_r(\Lambda)=2K(\Lambda,r+1,1,2)`$, since the family $`(B,\gamma)`$ has $`|B|+1\le2|B|`$ members.) The set $`\Lambda`$ is not assumed to have any relation to the sets $`B`$; the constant is uniform over all $`B`$. Theorem A can also be deduced from Bourgain's theorem for free letters together with Lemmas 1 and 6, in every compact abelian group (Proposition X in `AUDIT-SETS-WITH-PROPERTY-S-B.md`); the proof that is given here does not use his theorem.

**Theorem B.** Let $`E\subset\Gamma`$ be quasi-independent, $`r\ge1`$ and $`\Lambda\subset[E]_r`$. The following are equivalent.

1. $`\Lambda`$ is a Sidon set.
2. $`\Lambda`$ has property (S), i.e. $`A(\Lambda)=B_0(\Lambda)`$.
3. $`\sup\{|\Lambda\cap[B]_r|/|B|:\ B\subset E\text{ finite, nonempty}\}<\infty`$.

If the supremum in 3 is $`K`$, the Sidon constant of $`\Lambda`$ is at most $`C_r\max(K,1)^4`$ with $`C_r`$ depending only on $`r`$.

For words without signs the implication 2 ⟹ 1 is a theorem of Bourgain (1984), for every $`r`$. The case with signs, and Corollary B' below, follow from his theorem by routine arguments; see Section 2. For letters in $`n`$ disjoint sets, 1 ⟺ 3 is due to Varopoulos (1967, 1969). The proof that is given here is elementary and does not use Bourgain's theorem.

**Corollary B'.** If $`\Lambda\subset\bigcup_{i=1}^k(\gamma_i+[E_i]_r)`$ with finitely many quasi-independent sets $`E_i\subset\Gamma`$ and $`\gamma_i\in\Gamma`$, then $`\Lambda`$ has (S) if and only if $`\Lambda`$ is Sidon.

So (S) implies Sidon, in every compact abelian group, for subsets of $`E_1+\dots+E_d`$, where $`E_1,\dots,E_d`$ are pairwise disjoint and $`E_1\cup\dots\cup E_d`$ is quasi-independent; for sets of sums $`\pm e\pm e'`$ with $`e\ne e'`$ in one quasi-independent set; and for finite unions of translates of such sets. (The letters of a word are always distinct, see the first remark in Section 8.) Examples: all sets of Walsh functions $`w_S`$ with $`1\le|S|\le r`$ (every set of edges of an $`r`$-uniform hypergraph; settled by Bourgain, 1984, and named as an example in Section 6 of his preprint); in $`ℤ`$ all sets of integers $`\pm q^{a_1}\pm\dots\pm q^{a_s}`$, $`1\le s\le r`$, $`0\le a_1<\dots<a_s`$, for a fixed integer $`q\ge2`$. Below, sets $`E_1,\dots,E_d`$ are called *jointly quasi-independent* if they are pairwise disjoint and their union is quasi-independent.

**Corollary C (sumsets).** Let $`\Lambda\subset\Gamma`$ have (S). For every $`\eta>0`$ there is $`N=N(\Lambda,\eta)`$ such that
```math
|\{(a,b)\in A\times A': a+b\in\Lambda\}|\le\eta|A||A'|
```
for all finite sets $`A,A'\subset\Gamma`$ with $`|A|,|A'|\ge N`$. In particular there is $`N`$ such that $`\Lambda`$ contains no sumset $`A+A'`$ with $`|A|,|A'|\ge N`$. There are no conditions on $`A`$ and $`A'`$.

For Sidon sets this is classical: a Sidon set contains no sets $`A+A'`$ with arbitrarily large finite $`A`$ and $`A'`$ (D. L. Salinger, N. Th. Varopoulos, 1969; C. C. Graham, 1976), and no set $`A+A'`$ with two infinite sets $`A`$, $`A'`$ (B. Host, J.-F. Méla, F. Parreau, *Analyse harmonique des mesures*, 1986, Chapter II, Proposition 11); see Section 9.

**Proposition D (the limit of this class).** Joint quasi-independence of the letters cannot be replaced by separate independence: the statement "for every compact abelian $`G`$ and all independent sets $`E_1,E_2\subset\Gamma`$, each $`\Lambda\subset E_1+E_2`$ with (S) is Sidon" is equivalent to the full problem (a positive answer for all sets in all compact abelian groups). The same is true for subsets of $`S+S`$ with $`S`$ a Sidon set.

## 2. What this does and does not settle

* Theorem B and Corollary B' give a self-contained proof of the positive answer for subsets of sums of $`d`$ dissociate sets ($`d`$-uniform hypergraphs), also with signs, in every compact abelian group, when these sets are pairwise disjoint and their union is quasi-independent; for words without signs this is Bourgain's theorem of 1984. By Proposition D this hypothesis cannot be dropped without solving the whole problem.
* Theorem A is a necessary condition for (S) valid for every $`\Lambda`$: linear growth along all words of bounded length over all (almost) quasi-independent sets, with a uniform constant. Corollary C is a consequence without any structural hypothesis.
* It does **not** settle the problem of Pigno and Saeki. For a general set the condition of Theorem A (linear growth for words of each bounded length $`r`$, with constants $`K_r`$) is formally weaker than the known arithmetic characterisations of Sidon sets, in which words of unbounded length enter. In fact it is strictly weaker; the example is in Section 6.9 of `AUDIT-SETS-WITH-PROPERTY-S-B.md`. (Added on 30 December 2026: `NOTE-TILDE-PROBLEM.md` has necessary conditions for (S) without a bound for the length of the words: Theorem 2 there for all finite subgroups, and Theorem 3 there for words over an independent set in a vector space over the field with two elements, with one constant for all lengths.)

**What is due to Bourgain.** The main source is J. Bourgain, *Some properties of sets satisfying A(E) = B_0(E)*, Bull. Soc. Math. Belg. Sér. B 36 (1984), 171-191. The paper itself was not available. According to the review Zbl 0565.43006 by S. Hartman (read on 30 December 2026) it contains the following.

* (a) If $`E`$ has property (S) and $`D`$ is a dissociated set in $`\Gamma`$, then $`E\cap D^k`$ is a Sidon set for every $`k`$.
* (b) A "Theorem 2", which together with a "Proposition 1" implies that (S) forces sidonicity for subsets of $`D_1\times\dots\times D_k`$ with $`D_1,\dots,D_k`$ disjoint and $`D_1\cup\dots\cup D_k`$ a Kronecker set; with the remark that some of the assumptions can be weakened. The tools named in the review are estimates of pseudo-measures and random functions, Dudley's majoration, and Varopoulos' characterisation of Sidon sets in products.
* (c) If $`G`$ is of bounded order and $`E`$ has (S), then $`d(F)\ge\exp\exp\bigl(c(\log|F|)^{1/2}\bigr)`$ for finite $`F\subset E`$ with $`|F|`$ large ($`d`$ is the arithmetical diameter). According to the review the author claims that the proof also works for the circle, with some complication.

The review does not say what "dissociated" means. In Bourgain's preprint IHES/M/85/11 of 1985 it means quasi-independent (Definition 4), and (a) is contained there, too (Section 6, Proposition 14 with Lemma 6 and Drury's theorem), with a sketch of the proof for $`k=2`$; sets of Walsh functions of bounded length are named there as a case that is settled. We read (a) in this sense, for words with distinct letters (see the first remark in Section 8). The proof that the review describes is for the case (b). This makes no difference here, because (b) alone implies Theorem A, and with it Theorem B and Corollary B' (see below).

This means for the present note:

* **The implication 2 ⟹ 1 of Theorem B for words without signs is Bourgain's theorem of 1984**, for every length $`r`$.
* The case with signs and Corollary B' follow from it by routine arguments, so they are not new in substance either. *Signs.* We may assume that $`E`$ is countable, because $`\Lambda`$ is Sidon if all its countable subsets are. For every $`g\in\Lambda`$ fix a word $`n^g`$ over $`E`$ with $`\langle n^g\rangle=g`$ and $`1\le|n^g|\le r`$. For $`s\in\{1,-1\}^E`$ let $`\Lambda_s`$ be the set of the $`g\in\Lambda`$ whose word $`n^g`$ has the sign $`s_b`$ at every letter $`b`$ of its support. The set $`D_s=\{s_bb:b\in E\}`$ is quasi-independent, and $`\Lambda_s`$ is a finite union of subsets of the sets $`\Lambda\cap D_s^k`$, $`k\le r`$; so it is Sidon by (a) and Drury's theorem. The sets of all $`s`$ for which $`\Lambda_s`$ has Sidon constant at most $`C`$ are closed and increase to $`\{1,-1\}^E`$, so for some $`C`$ this set has measure at least $`1-2^{-r-1}`$. Hence every finite $`A\subset\Lambda`$ has a subset with at least $`2^{-r-1}|A|`$ elements and Sidon constant at most $`C`$, and $`\Lambda`$ is Sidon by Theorem 4 of the preprint (Pisier's criterion), or by Theorem R in Section 6. *Translates and finite unions.* (S) is invariant under translations, and finite unions of Sidon sets are Sidon (Drury).
* Theorem A for the subsets $`B`$ of one fixed quasi-independent set $`E`$, with a constant that depends on $`E`$, also follows from (a): $`\Lambda\cap[E]_r`$ is Sidon by the two points above, and 1 ⟹ 3 of Theorem B applies.
* **Theorem A is a uniform form of Bourgain's theorem.** For quasi-independent $`B`$ it can be deduced from his theorem in every compact abelian group: if there were no uniform constant, there would be quasi-independent sets $`B_m`$ with $`|\Lambda\cap[B_m]_r|/|B_m|\to\infty`$; put suitable finite parts of $`(\Lambda\setminus\Phi_m)\cap[B_m]_r`$, where $`\Phi_m`$ is the exceptional set of Lemma 1 for $`c=1/m`$, into the $`m`$-th coordinate of the group $`G^{ℕ}`$; by Lemma 1 the union has (S), but it is not Sidon (Proposition X0 in `AUDIT-SETS-WITH-PROPERTY-S-B.md`). For families of bounded relation weight one uses free letters and Lemma 6 in addition; his theorem for free letters, a case of (b), is enough for this (Proposition X there). The proof given here does not use his theorem. So Theorem A and Corollary C are a new proof and a quantitative form of consequences of Bourgain's theorem, not results of a new kind.

**What is due to Varopoulos.** For letters in $`n`$ disjoint sets the equivalence 1 ⟺ 3 of Theorem B is the characterisation of V-Sidon sets by N. Th. Varopoulos (1967, Theorem 6.4.1; for two discrete sets 1969, Theorem 4.2; see Section 9). The ordering of the letters in Section 7 is the argument of his proof.

**What we did not find.** In the sources that could be read we did not find: the uniform statement of Theorem A, in arbitrary compact abelian groups and for families of bounded relation weight; Corollary C as a statement on sets with (S); Proposition D; and the elementary proof (sunflowers, moments, transference) in place of the entropy method. The proof below is self-contained.

## 3. The quantitative form of (S)

For finite $`F\subset\Gamma`$ and $`\delta>0`$ let $`N_\delta(F)`$ be the supremum of $`|\int p\,d\nu|`$ over $`p\in C_F`$ with $`\|p\|_\infty\le1`$ and all Borel probability measures $`\nu`$ on $`G`$ with $`|\hat\nu(\chi)|\le\delta`$ for all $`\chi\in\Gamma\setminus\{0\}`$.

**Lemma 1** (cf. Lemma 6 of Bourgain's preprint, where a finite partition of $`\Lambda`$ appears in place of a finite exceptional set). If $`\Lambda`$ has (S), then for every $`c>0`$ there are $`\delta>0`$ and a finite $`\Phi\subset\Lambda`$ such that $`N_\delta(F)\le c`$ for all finite $`F\subset\Lambda\setminus\Phi`$.

*Proof.* For $`c\ge1`$ there is nothing to prove, because $`N_\delta(F)\le1`$. Suppose this fails for some $`c\in(0,1)`$: for every $`\delta>0`$ and every finite $`\Phi\subset\Lambda`$ there are a finite $`F\subset\Lambda\setminus\Phi`$, $`p\in C_F`$ with $`\|p\|_\infty\le1`$ and a probability measure $`\nu`$ with $`|\hat\nu|\le\delta`$ off $`0`$ and $`|\int p\,d\nu|>c`$. Convolving $`\nu`$ with a trigonometric polynomial $`k\ge0`$, $`\int k=1`$, with $`\hat k`$ close to $`1`$ on the finite set $`-F`$, we may replace $`\nu`$ by $`g\,dx`$ with a trigonometric polynomial $`g\ge0`$, $`\int g=1`$, $`|\hat g|\le\delta`$ off $`0`$, and $`|\int pg\,dx|>c`$. After multiplying $`p`$ by a unimodular constant, $`\int pg\,dx>c`$.

We construct inductively trigonometric polynomials $`G_J\ge0`$ ($`G_0=1`$), pairwise disjoint finite sets $`F_J\subset\Lambda`$ and $`p_J\in C_{F_J}`$, $`\|p_J\|_\infty\le1`$ ($`J\ge1`$). Let $`G_0,\dots,G_J`$, $`F_i,p_i`$ $`(i\le J)`$ be given. Put
```math
\delta_{J+1}=\frac{c\,2^{-J-4}}{\|\hat G_J\|_{\ell^1}\,\max_{i\le J}(1+\|\hat p_i\|_{\ell^1})},\qquad \Phi_{J+1}=F_1\cup\dots\cup F_J,
```
(for $`J=0`$ the maximum is replaced by $`1`$) and choose $`F_{J+1}\subset\Lambda\setminus\Phi_{J+1}`$, $`p`$, $`g`$ as above for $`\delta_{J+1},\Phi_{J+1}`$. For $`t\in G`$ let $`p_t(x)=p(x-t)`$, $`g_t(x)=g(x-t)`$. Then $`\int_G\bigl(\int G_Jp_tg_t\,dx\bigr)dt=\int G_J\cdot\int pg>c\int G_J`$, so there is $`t`$ with $`\mathrm{Re}\int G_Jp_tg_t\,dx\ge c\int G_J`$. Put $`G_{J+1}=G_Jg_t`$ and $`p_{J+1}=p_t\in C_{F_{J+1}}`$.

Since $`\hat G_{J+1}(\chi)-\hat G_J(\chi)=\sum_{\psi\ne\chi}\hat G_J(\psi)\hat g_t(\chi-\psi)`$, we have $`\|\hat G_{J+1}-\hat G_J\|_\infty\le\delta_{J+1}\|\hat G_J\|_{\ell^1}\le c2^{-J-4}`$. Hence $`\hat G_J`$ converges uniformly on $`\Gamma`$, the limit is in $`c_0(\Gamma)`$, and $`\int G_J=\hat G_J(0)\in[\frac12,\frac32]`$ for all $`J`$. Every weak* limit point $`\mu\ge0`$ of $`(G_Jdx)`$ satisfies $`\hat\mu=\lim\hat G_J\in c_0(\Gamma)`$. For $`j\ge1`$ we have $`\mathrm{Re}\int p_jG_jdx\ge c/2`$, and for $`J\ge j`$
```math
\Bigl|\int p_jG_{J+1}-\int p_jG_J\Bigr|\le\|\hat p_j\|_{\ell^1}\|\hat G_{J+1}-\hat G_J\|_\infty\le c2^{-J-4},
```
so $`|\int p_jd\mu|\ge c/2-c/8>c/4`$ for every $`j\ge1`$.

Let $`\tilde\mu(A)=\mu(-A)`$. Its transform $`\gamma\mapsto\int\gamma\,d\mu=\hat\mu(-\gamma)`$ is in $`c_0(\Gamma)`$, so by (S) there is $`f\in L^1(G)`$ with $`\hat f(\gamma)=\int\gamma\,d\mu`$ for $`\gamma\in\Lambda`$. As $`p_j\in C_\Lambda`$, $`\int p_jd\mu=\sum_\gamma\hat p_j(\gamma)\hat f(\gamma)=\int f(x)p_j(-x)dx`$. Let $`h`$ be a trigonometric polynomial with $`\|f-h\|_1<c/8`$. The sets $`F_j`$ are pairwise disjoint, so for large $`j`$ the spectrum of $`h`$ does not meet $`F_j`$, $`\int h(x)p_j(-x)dx=\sum_\gamma\hat p_j(\gamma)\hat h(\gamma)=0`$, and $`|\int p_jd\mu|\le c/8`$. This is a contradiction. $`\square`$

(Only positive measures $`\mu`$ were used.)

## 4. The finite statement

Let $`V=(v)`$ be a finite family in $`\Gamma`$ (we write $`v`$ both for the index and for the character), partitioned into $`V_1,\dots,V_j`$. A *transversal* is a set $`e\subset V`$ of indices with $`|e\cap V_i|=1`$ for $`i=1,\dots,j`$; $`\gamma_e=\sum_{v\in e}v\in\Gamma`$.

**Proposition 2.** For $`j\ge1`$ and $`\rho\in(0,1]`$ there is $`c=c(j,\rho)>0`$, and for $`C\ge1`$, $`\delta\in(0,1)`$ there is $`D=D(j,\rho,C,\delta)`$ with the following property. If $`V=V_1\sqcup\dots\sqcup V_j`$ is a finite family in $`\Gamma`$ with $`W_\rho(V)\le C`$ and $`ℋ`$ is a set of transversals with $`|ℋ|>D|V|`$, then there is $`F\subset\{\gamma_e:e\inℋ\}`$ with $`N_\delta(F)\ge c`$.

*Theorem A follows from Proposition 2 and Lemma 1.* Let $`\Lambda`$ have (S) and let $`r,\rho,C`$ be given. Put $`c(1,\rho)=1`$, $`D(1,\rho,C,\delta)=1`$. Let $`c_*=\frac12\min_{j\le r}c(j,\rho)`$, take $`\delta,\Phi`$ from Lemma 1 for $`c_*`$ (we may take $`\delta<1`$, since $`N_\delta(F)`$ is nondecreasing in $`\delta`$) and let $`D_*=\max_{j\le r}D(j,\rho,C,\delta)`$. Let $`B=(b_i)_{i\in I}`$ be a finite nonempty family with $`W_\rho(B)\le C`$ and suppose that $`|\Lambda\cap[B]_r|>K|B|`$. For each $`g\in(\Lambda\setminus\Phi)\cap[B]_r`$ fix one $`n^g\in\{-1,0,1\}^I`$ with $`\langle n^g\rangle=g`$, $`1\le|n^g|\le r`$. For some $`j\le r`$ at least $`(K-|\Phi|)|B|/r`$ of these $`g`$ have $`|n^g|=j`$. Choose independently for each $`i\in I`$ a uniformly random class $`\kappa(i)\in\{1,\dots,j\}`$ and a uniformly random sign $`s_i=\pm1`$. For $`g`$ with $`|n^g|=j`$, the probability that $`\kappa`$ is injective on the support of $`n^g`$ and $`n^g_i=s_i`$ on this support is $`j!/(2j)^j`$. So for some choice of $`\kappa,s`$ at least $`\frac{j!}{r(2j)^j}(K-|\Phi|)|B|`$ of the $`g`$ have this property. Let $`V=(s_ib_i)_{i\in I}`$, $`V_l=\{i:\kappa(i)=l\}`$. Then $`W_\rho(V)=W_\rho(B)`$, because $`\mathrm{Re}(-b)(x)=\mathrm{Re}\,b(x)`$, and the supports of the words $`n^g`$ of these $`g`$ are distinct transversals $`e`$ with $`\gamma_e=g`$. If $`K`$ is so large that $`\frac{j!}{r(2j)^j}(K-|\Phi|)>D_*`$ for all $`j\le r`$, Proposition 2 gives $`F\subset\Lambda\setminus\Phi`$ with $`N_\delta(F)\ge c(j,\rho)>c_*`$, in contradiction to Lemma 1. $`\square`$

For $`j=1`$ Proposition 2 is empty ($`|ℋ|\le|V|`$; take $`D=1`$). From now on $`j\ge2`$. Constants $`C(\cdot)`$ depend only on the displayed arguments and may change from line to line.

### 4.1 Many sunflowers

**Sunflower lemma** (Erdős–Rado). A family of more than $`k!(d-1)^k`$ sets of size $`k\geq 1`$ contains $`d`$ distinct sets $`A_1,\dots,A_d`$ and a set $`c`$ with $`A_i\cap A_{i'}=c`$ for $`i\ne i'`$. (Induction on $`k`$: if there are no $`d`$ pairwise disjoint members, the union of a maximal disjoint subfamily has at most $`k(d-1)`$ points and meets every member, so some point lies in more than $`(k-1)!(d-1)^{k-1}`$ members; remove it from them.)

Let $`d\ge2`$ be an integer and $`D=D_0(j,d):=(j-1)!(d-1)^{j-1}`$. Let $`|ℋ|>D|V|`$. Remove successively from $`V`$ vertices which lie in at most $`D`$ of the remaining edges, together with these edges. In this way at most $`D|V|`$ edges are removed. So we arrive at a nonempty $`V'\subset V`$ and a nonempty set $`ℋ'`$ of edges $`e\subset V'`$, $`e\inℋ`$, such that every $`v\in V'`$ lies in more than $`D`$ edges of $`ℋ'`$. After renumbering the classes let $`X=V'\cap V_1`$ be the largest of the sets $`V'\cap V_i`$ and $`Y=V'\setminus X`$; so
```math
X\neq\emptyset,\qquad |Y|\le(j-1)|X|.
```
For $`x\in X`$ the sets $`e\setminus\{x\}`$, $`x\in e\inℋ'`$, are more than $`D`$ distinct subsets of $`Y`$ of size $`j-1`$. By the sunflower lemma there are $`c_x\subset Y`$ and a set $`P_x`$ of $`d`$ pairwise disjoint nonempty subsets of $`Y\setminus c_x`$ (petals) with
```math
\{x\}\cup c_x\cup p\inℋ\quad(p\in P_x),\qquad |p|\le j-1.\qquad(4.1)
```
(The petals are nonempty since the $`d\ge2`$ sets are distinct and have the same size.)

For $`y\in𝕋^Y`$ and $`p\subset Y`$ write $`p(y)=\prod_{v\in p}y_v`$.

### 4.2 Choice of signs

**Lemma 3.** Let $`R`$ be a polynomial in $`N`$ complex variables, of degree at most $`1`$ in each variable and of total degree at most $`j`$. Then $`\sup_{𝕋^N}|R|\le2^{j/2}\max_{\{1,i,-1,-i\}^N}|R|`$.

*Proof.* Let $`m_*`$ be the maximum on the right. As $`R`$ is affine in each variable, $`|R|\le m_*`$ on $`Q^N`$, $`Q=\mathrm{conv}\{1,i,-1,-i\}`$, and $`Q`$ contains the disc $`|z|\le2^{-1/2}`$. For $`\zeta\in𝕋^N`$ the polynomial $`q(t)=R(t\zeta)`$ has degree at most $`j`$ and $`|q|\le m_*`$ for $`|t|\le2^{-1/2}`$. So the polynomial $`q^*(t)=t^jq(1/t)`$ satisfies $`|q^*(t)|\le2^{j/2}m_*`$ for $`|t|=2^{1/2}`$, and by the maximum principle $`|R(\zeta)|=|q^*(1)|\le2^{j/2}m_*`$. $`\square`$

**Tail bound.** Let $`\zeta_1,\dots,\zeta_n`$ be independent and uniform on $`𝕋`$, $`|u_i|=1`$. Then $`𝔼 e^{\lambda\mathrm{Re}\,\zeta_1}=\sum_k(\lambda/2)^{2k}/(k!)^2\le e^{\lambda^2/4}`$, hence $`P(\mathrm{Re}\sum u_i\zeta_i\ge s)\le e^{-s^2/n}`$ and
```math
P\Bigl(\bigl|\sum u_i\zeta_i\bigr|\ge s\Bigr)\le4e^{-s^2/(2n)}\qquad(s\geq 0).\qquad(4.2)
```

**Lemma 4.** There is $`C_j`$ depending only on $`j`$, and for all $`\delta_1\in(0,1)`$ and $`d_1\ge1`$ there is $`d=d(j,\delta_1,d_1)\geq 2`$ such that the following holds. Let $`X\ne\emptyset`$, $`Y`$ be finite disjoint sets, $`|Y|\le(j-1)|X|`$, and for $`x\in X`$ let $`P_x`$ be a set of $`d`$ pairwise disjoint nonempty subsets of $`Y`$ of size at most $`j-1`$. Then there are a nonempty $`X'\subset X`$, an integer $`d'\ge d_1`$, sets $`P'_x\subset P_x`$ with $`|P'_x|=d'`$ $`(x\in X')`$ and numbers $`\varepsilon_{xp}\in𝕋`$ $`(x\in X',p\in P'_x)`$ with
```math
\Bigl|\sum_{p\in P'_x\cap P'_{x'}}\varepsilon_{xp}\overline{\varepsilon_{x'p}}\Bigr|\le\delta_1d'\qquad(x,x'\in X',\ x\ne x'),\qquad(4.3)
```
```math
\sum_{x\in X'}\Bigl|\sum_{p\in P'_x}\varepsilon_{xp}\,p(y)\Bigr|\le C_j\sqrt{d'}\,|X'|\qquad(y\in𝕋^Y).\qquad(4.4)
```

*Proof.* Choose $`\theta\in(0,\delta_1]`$ with $`\theta\log(2/\theta)\le\delta_1^2/16`$ and put $`M=\exp(\delta_1^2d/8)`$; $`d`$ is chosen large at the end, depending on $`j,\delta_1,\theta,d_1`$. Call $`x\ne x'`$ in $`X`$ *partners* if $`|P_x\cap P_{x'}|\ge\theta d`$.

*A general estimate for (4.4).* Let $`X_1\subset X`$ be nonempty, $`P^1_x\subset P_x`$ with $`|P^1_x|=d_2`$ for $`x\in X_1`$, let $`Y_1=\bigcup_{x\in X_1}\bigcup P^1_x`$ and suppose $`|Y_1|\le(j-1)|X_1|`$. Let $`\varepsilon_{xp}`$ ($`x\in X_1`$, $`p\in P_x^1`$) be independent and uniform on $`𝕋`$. Then with probability at least $`3/4`$
```math
\sum_{x\in X_1}\Bigl|\sum_{p\in P^1_x}\varepsilon_{xp}p(y)\Bigr|\le C'_j\sqrt{d_2}\,|X_1|\quad\text{for all }y\in𝕋^{Y},\qquad C'_j=2^{j/2}(2j\log4+2\log16)^{1/2}.\qquad(4.5)
```
Indeed, the left side is the supremum over $`a\in𝕋^{X_1}`$ of $`|R(a,y)|`$, $`R(a,y)=\sum_{x}a_x\sum_{p}\varepsilon_{xp}p(y)`$. $`R`$ is a polynomial in at most $`j|X_1|`$ variables, of degree at most $`1`$ in each of them and of total degree at most $`j`$. For a fixed point $`(a,y)`$, $`R(a,y)`$ is a sum of $`d_2|X_1|`$ independent uniform variables with unimodular coefficients. So by (4.2) the probability that $`|R|\ge A\sqrt{d_2}|X_1|`$ at some of the at most $`4^{j|X_1|}`$ points with coordinates in $`\{1,i,-1,-i\}`$ is at most $`4\exp((j\log4-A^2/2)|X_1|)\le1/4`$ for $`A^2=2j\log4+2\log16`$. Now apply Lemma 3.

*Case A: every $`x\in X`$ has at most $`M`$ partners.* Let $`\varepsilon_{xp}`$, $`x\in X`$, $`p\in P_x`$, be independent and uniform. For partners $`x,x'`$ the numbers $`\varepsilon_{xp}\overline{\varepsilon_{x'p}}`$, $`p\in P_x\cap P_{x'}`$, are independent and uniform, so (4.3) (with $`d'=d`$, $`P'=P`$) fails for them with probability at most $`4\exp(-\delta_1^2d/2)`$. There are at most $`|X|M/2`$ pairs of partners. The expected number of pairs of partners for which (4.3) fails is therefore at most $`2|X|\exp(-3\delta_1^2d/8)\le|X|/16`$ if $`d`$ is large, and with probability at least $`3/4`$ there are at most $`|X|/4`$ such pairs. For $`x\ne x'`$ which are not partners (4.3) holds trivially, since $`\theta\le\delta_1`$. Fix $`\varepsilon`$ such that this and (4.5) with $`X_1=X`$, $`P^1=P`$ hold. Remove from $`X`$ one element of each pair for which (4.3) fails. The remaining set $`X'`$ has $`|X'|\ge\frac34|X|>0`$ and, with $`d'=d`$, $`P'_x=P_x`$, it satisfies (4.3), and (4.4) with $`C_j=\frac43C'_j`$.

*Case B: some $`x_0\in X`$ has more than $`M`$ partners.* Let $`a=\lceil\theta d\rceil`$, $`k=\lceil\theta d/2\rceil`$. For each partner $`x`$ of $`x_0`$ there are at least $`\binom ak`$ sets $`Q\subset P_x\cap P_{x_0}`$ with $`|Q|=k`$. There are $`\binom dk`$ sets $`Q\subset P_{x_0}`$ of size $`k`$. So some $`Q\subset P_{x_0}`$, $`|Q|=k`$, is contained in $`P_x`$ for at least
```math
M\binom ak\Big/\binom dk=M\prod_{i< k}\frac{a-i}{d-i}\ \ge\ M(\theta/2)^k\ \ge\ \exp\Bigl(\tfrac{\delta_1^2d}8-\bigl(\tfrac{\theta d}2+1\bigr)\log\tfrac2\theta\Bigr)\ \ge\ \exp\Bigl(\tfrac{3\delta_1^2d}{32}-\log\tfrac2\theta\Bigr)
```
elements $`x\in X`$ (here $`a-i\ge a-k+1\ge\theta d/2`$). If $`d`$ is large this is at least $`jk`$. Let $`X'`$ be a set of exactly $`jk`$ such $`x`$, $`P'_x=Q`$ and $`d'=k`$. Let $`\varepsilon_{xp}`$, $`x\in X'`$, $`p\in Q`$, be independent and uniform. By (4.2) the probability that (4.3) fails for some pair is at most $`\frac12(jk)^2\cdot4\exp(-\delta_1^2k/2)\le1/4`$ if $`k`$ is large. The set $`\bigcup Q`$ has at most $`(j-1)k\le(j-1)|X'|`$ elements, so (4.5) can be applied with $`X_1=X'`$, $`P^1_x=Q`$. Hence some choice satisfies (4.3) and (4.4).

Finally $`d`$ is taken so large that all the conditions "$`d`$ large" hold and $`\lceil\theta d/2\rceil\ge d_1`$. $`\square`$

### 4.3 The measure on the torus

Let $`V_0=X'\sqcup Y`$, and let $`w=(z,y)`$, $`z\in𝕋^{X'}`$, $`y\in𝕋^Y`$, be the coordinates on $`𝕋^{V_0}`$. For $`n\inℤ^{V_0}`$ put $`w^n=\prod w_v^{n_v}`$. Given $`X',d',P'_x,\varepsilon`$ as in Lemma 4 let
```math
S_x(y)=\frac1{\sqrt{d'}}\sum_{p\in P'_x}\varepsilon_{xp}\,p(y),\qquad c_x(y)=\prod_{v\in c_x}y_v,\qquad \psi(s)=\frac{s}{\max(1,|s|)}\ (s\inℂ),
```
```math
\tilde p(z,y)=\sum_{x\in X'}\sum_{p\in P'_x}\varepsilon_{xp}\,z_x\,c_x(y)\,p(y)=\sqrt{d'}\sum_{x\in X'}z_xc_x(y)S_x(y),
```
and let $`\sigma`$ be the measure on $`𝕋^{V_0}`$ with density
```math
N(z,y)=\prod_{x\in X'}\bigl(1+\mathrm{Re}\,(z_x\,c_x(y)\,\psi(S_x(y)))\bigr)\ge0
```
with respect to Haar measure. For fixed $`y`$ the integral of $`N`$ over $`z`$ is $`1`$; so $`\sigma`$ is a probability measure. For $`u\inℂ`$, $`|u|\le1`$, and $`k\inℤ`$, $`\int_{𝕋}z^k(1+\mathrm{Re}(zu))dz`$ equals $`1`$ for $`k=0`$, $`\frac12\bar u`$ for $`k=1`$, $`\frac12u`$ for $`k=-1`$ and $`0`$ for $`|k|\ge2`$.

**The variables $`S_x`$.** For fixed $`x\in X'`$ the functions $`\varepsilon_{xp}p(y)`$, $`p\in P_x'`$, on the probability space $`𝕋^Y`$ are independent and uniformly distributed on $`𝕋`$, since the petals are nonempty and pairwise disjoint. Hence, for every integer $`k\ge0`$,
```math
𝔼|S_x|^{2k}=d'^{-k}\sum_{|\alpha|=k}\Bigl(\frac{k!}{\alpha!}\Bigr)^2\le d'^{-k}k!\sum_{|\alpha|=k}\frac{k!}{\alpha!}=k!,\qquad 𝔼|S_x|^2=1 .\qquad(4.6)
```

**(a)** $`\|\tilde p\|_\infty\le C_j\sqrt{d'}|X'|`$ by (4.4).

**(b)** $`\int\tilde p\,d\sigma\ge\frac14\sqrt{d'}\,|X'|`$. Indeed, integrating first over $`z`$,
```math
\int\tilde p\,d\sigma=\sqrt{d'}\sum_{x\in X'}\int c_xS_x\cdot\tfrac12\overline{c_x\psi(S_x)}\,dy=\frac{\sqrt{d'}}2\sum_{x\in X'}\int\min(|S_x|,|S_x|^2)\,dy,
```
and $`\min(s,s^2)\ge s^2-s^4/4`$ for $`s\ge0`$ (for $`s\ge1`$ the function $`s-s^2+s^4/4`$ has derivative $`(s-1)(s^2+s-1)\ge0`$ and the value $`1/4`$ at $`s=1`$), so by (4.6) each integral is at least $`1-\frac24=\frac12`$.

**(c)** This is the main point.

**Lemma 5.** For every $`\delta_2\in(0,1)`$ there are $`\delta_1\in(0,1)`$ and $`d_1\ge1`$, depending only on $`\delta_2`$ and $`j`$, such that the measure $`\sigma`$ built from a nonempty $`X'`$, an integer $`d'\ge d_1`$, sets $`P'_x`$ of $`d'`$ pairwise disjoint nonempty subsets of $`Y`$ with at most $`j-1`$ elements, unimodular $`\varepsilon_{xp}`$ with (4.3) for this $`\delta_1`$, and arbitrary sets $`c_x\subset Y`$ $`(x\in X')`$ satisfies
```math
\Bigl|\int w^n\,d\sigma\Bigr|\le\delta_2\qquad\text{for all }n\inℤ^{V_0}\setminus\{0\}.
```
(Of the signs only (4.3) is used.)

*Proof.* Write $`w^n=z^ay^b`$, $`a\inℤ^{X'}`$, $`b\inℤ^Y`$. If $`|a_x|\ge2`$ for some $`x`$, the integral is $`0`$. Otherwise let $`I=\{x:a_x\ne0\}`$ and write $`u^{(1)}=u`$, $`u^{(-1)}=\bar u`$. Then
```math
\int w^nd\sigma=2^{-|I|}\int_{𝕋^Y}y^b\prod_{x\in I}\bigl(c_x\psi(S_x)\bigr)^{(-a_x)}dy=2^{-|I|}\int_{𝕋^Y}y^{b'}\prod_{x\in I}\psi(S_x)^{(-a_x)}dy\qquad(4.7)
```
with some $`b'\inℤ^Y`$. If $`I=\emptyset`$ then $`b\ne0`$ and the integral vanishes. As $`|\psi|\le1`$, (4.7) is at most $`2^{-|I|}`$ in modulus. Fix an integer $`r_0\geq 1`$ with $`2^{-r_0}\le\delta_2`$. It remains to consider $`1\le|I|<r_0`$.

*Step 1: polynomial approximation.* Let $`\eta_0\in(0,1)`$. We claim that there is a polynomial $`P`$ with real coefficients (it has nothing to do with the sets $`P_x`$) such that for $`h(s)=sP(|s|^2)`$
```math
\|\psi(S_x)-h(S_x)\|_{L^{r_0}(𝕋^Y)}\le\eta_0\qquad(4.8)
```
for all systems, all $`d'\ge1`$ and all $`x\in X'`$. We have $`\psi(s)=s\,\omega(|s|^2)`$ with $`\omega(t)=1/\max(1,\sqrt t)`$. Let $`\alpha=1/(8r_0)`$. For each $`\eta>0`$ there is a real polynomial $`P`$ with $`|\omega(t)-P(t)|\le\eta e^{\alpha t}`$ for all $`t\ge0`$. For otherwise, by the Hahn–Banach theorem in the space of the $`f\in C[0,\infty)`$ with $`f(t)e^{-\alpha t}\to0`$ (isometric to $`C_0[0,\infty)`$), there is a finite complex measure $`m\ne0`$ on $`[0,\infty)`$ with $`\int t^ke^{-\alpha t}dm(t)=0`$ for $`k=0,1,2,\dots`$. The function $`L(s)=\int e^{-st}e^{-\alpha t}dm(t)`$ is holomorphic for $`\mathrm{Re}\,s>-\alpha`$ and all its derivatives at $`0`$ vanish; so $`L=0`$, in particular $`\int e^{-kt}e^{-\alpha t}dm(t)=0`$ for $`k=1,2,\dots`$. The functions $`e^{-kt}`$, $`k\ge1`$, span a dense subalgebra of $`C_0[0,\infty)`$ (Stone–Weierstrass), hence $`e^{-\alpha t}dm=0`$ and $`m=0`$, a contradiction. By (4.6), $`𝔼 e^{\beta|S_x|^2}\le\sum_k\beta^k=(1-\beta)^{-1}`$ for $`0\le\beta<1`$. So, with this $`P`$,
```math
𝔼|\psi(S_x)-h(S_x)|^{r_0}\le\eta^{r_0}\,𝔼|S_x|^{r_0}e^{\alpha r_0|S_x|^2}\le\eta^{r_0}\bigl(𝔼|S_x|^{2r_0}\bigr)^{1/2}\bigl(𝔼e^{|S_x|^2/4}\bigr)^{1/2}\le\eta^{r_0}\bigl(\tfrac43\,r_0!\bigr)^{1/2},
```
and (4.8) holds for suitable $`\eta=\eta(\eta_0,r_0)`$.

*Step 2: replacing $`\psi`$ by $`h`$.* Let $`1\le|I|<r_0`$. Replace in $`\prod_{x\in I}\psi(S_x)^{(-a_x)}`$ the factors one after the other by $`h(S_x)^{(-a_x)}`$. Since $`\|\psi(S_x)\|_{L^{r_0}}\le1`$ and $`\|h(S_x)\|_{L^{r_0}}\le1+\eta_0\le2`$, Hölder's inequality on the probability space $`𝕋^Y`$ gives
```math
\Bigl|\int y^{b'}\prod_{x\in I}\psi(S_x)^{(-a_x)}dy-\int y^{b'}\prod_{x\in I}h(S_x)^{(-a_x)}dy\Bigr|\le r_02^{r_0}\eta_0 .
```
Fix $`\eta_0`$ with $`r_02^{r_0}\eta_0\le\delta_2/2`$, and then $`P(t)=\sum_{k\le\kappa}\pi_kt^k`$. So $`r_0,\kappa`$ and the $`\pi_k`$ depend only on $`\delta_2`$. Since $`h(s)=\sum_{k\leq\kappa}\pi_ks^{k+1}\bar s^k`$, the last integral is a sum of at most $`(\kappa+1)^{r_0}`$ terms, each of them a coefficient bounded by $`\max(1,\max|\pi_k|)^{r_0}`$ times an integral of the form considered in the next step with $`m\le r_0(2\kappa+1)`$.

*Step 3: moments.* Let $`\emptyset\ne I\subset X'`$, let $`\alpha_x,\beta_x\ge0`$ be integers with $`|\alpha_x-\beta_x|=1`$ for $`x\in I`$, $`m=\sum_{x\in I}(\alpha_x+\beta_x)`$ and $`b\inℤ^Y`$. We claim
```math
\Bigl|\int_{𝕋^Y}y^b\prod_{x\in I}S_x^{\alpha_x}\overline{S_x}^{\,\beta_x}\,dy\Bigr|\le C(m,j)\bigl(\delta_1+d'^{-1/2}\bigr).\qquad(4.9)
```
Expand the product. Let $`T`$ be a set of $`m`$ *slots*; each slot $`\tau`$ has an element $`x(\tau)\in I`$ and a sign $`s(\tau)\in\{1,-1\}`$, and for each $`x\in I`$ there are $`\alpha_x`$ slots with $`x(\tau)=x`$, $`s(\tau)=1`$ and $`\beta_x`$ slots with $`x(\tau)=x`$, $`s(\tau)=-1`$. The integral equals
```math
d'^{-m/2}\sum_{(p_\tau)}\ \prod_{\tau\in T}\varepsilon_{x(\tau)p_\tau}^{(s(\tau))}\cdot𝟏\Bigl[b+\sum_{\tau}s(\tau)𝟏_{p_\tau}=0\text{ in }ℤ^Y\Bigr],\qquad(4.10)
```
where $`(p_\tau)_{\tau\in T}`$ runs through all tuples with $`p_\tau\in P'_{x(\tau)}`$. Consider only tuples for which the bracket holds. Then $`\mathrm{supp}\,b\subset\bigcup p_\tau`$, so $`|\mathrm{supp}\,b|\le m(j-1)`$. Join two slots $`\tau,\tau'`$ if $`p_\tau\cap p_{\tau'}\ne\emptyset`$, and call a connected component of this graph on $`T`$ *free* if none of its petals meets $`\mathrm{supp}\,b`$. A free component has at least two slots: if $`\{\tau\}`$ were a free component, the exponent of $`y_v`$, $`v\in p_\tau`$, would be $`s(\tau)\ne0`$.

*Counting.* Fix a partition of $`T`$ into sets (the components), a spanning tree for each of them and the subset of free components; the number of such choices is at most $`C(m)`$. Let $`f`$ be the number of free components. In a free component one petal can be chosen in $`d'`$ ways; every further petal, along the tree, has to meet a petal already chosen, which has at most $`j-1`$ points, and since the petals of one $`P'_x`$ are pairwise disjoint there are at most $`j-1`$ possibilities. In a component which is not free some petal meets $`\mathrm{supp}\,b`$; there are at most $`m`$ choices of its slot and at most $`m(j-1)`$ choices of this petal, and again at most $`j-1`$ choices for every further one. So there are at most $`C(m,j)d'^f`$ tuples. As free components have at least two slots, $`f\le m/2`$, and the tuples with $`f\le(m-1)/2`$ contribute at most $`C(m,j)d'^{-1/2}`$ to (4.10).

Let $`f=m/2`$. Then all components are free and have exactly two slots. As $`\mathrm{supp}\,b`$ is covered by the petals, $`b=0`$. For a component $`\{\tau,\tau'\}`$ the exponents vanish only if $`p_\tau=p_{\tau'}`$ and $`s(\tau)=-s(\tau')`$. So these tuples belong to perfect matchings $`ℳ`$ of $`T`$ in pairs $`\{\tau,\tau'\}`$ with $`s(\tau)=1`$, $`s(\tau')=-1`$; the tuples belonging to $`ℳ`$ are obtained by choosing for each pair a petal in $`P'_{x(\tau)}\cap P'_{x(\tau')}`$ such that the petals for different pairs are disjoint. Without the last restriction there are at most $`C(m,j)d'^{m/2-1}`$ further choices, and the sum over all choices factorises. So the contribution of $`ℳ`$ to (4.10) is
```math
\prod_{\{\tau,\tau'\}\inℳ}\Bigl(\frac1{d'}\sum_{p\in P'_{x(\tau)}\cap P'_{x(\tau')}}\varepsilon_{x(\tau)p}\overline{\varepsilon_{x(\tau')p}}\Bigr)+O\bigl(C(m,j)/d'\bigr).
```
Every factor has modulus at most $`1`$. For $`x\in I`$ the numbers $`\alpha_x,\beta_x`$ of slots of $`x`$ with sign $`1`$ and $`-1`$ are different; so $`ℳ`$ cannot match the slots of $`x`$ among themselves, and there is a pair with $`x(\tau)\ne x(\tau')`$. By (4.3) its factor is at most $`\delta_1`$. There are at most $`m!`$ matchings. This proves (4.9).

*Conclusion.* By Steps 2 and 3, (4.7) is bounded by $`\delta_2/2+C(\delta_2,j)(\delta_1+d_1^{-1/2})`$ for $`1\le|I|<r_0`$. Choose $`\delta_1`$ small and $`d_1`$ large. $`\square`$

### 4.4 Transference to $`G`$ and end of the proof of Proposition 2

Let $`V_0`$ be a finite family in $`\Gamma`$ and $`\sigma`$ a probability measure on $`𝕋^{V_0}`$. For $`t\in𝕋^{V_0}`$ let $`\sigma^t`$ be the image of $`\sigma`$ under $`w\mapsto(w_v\overline{t_v})_v`$, so that $`\int w^nd\sigma^t=\overline{t^n}\int w^nd\sigma`$, and let
```math
N^t(g)=\int_{𝕋^{V_0}}\prod_{v\in V_0}\bigl(1+\rho\,\mathrm{Re}(v(g)\overline{w_v})\bigr)d\sigma^t(w)=\sum_{n\in\{-1,0,1\}^{V_0}}(\rho/2)^{|n|}\,\langle n\rangle(g)\int\overline{w^n}\,d\sigma^t(w)\qquad(g\in G).\qquad(4.11)
```
This is a nonnegative trigonometric polynomial on $`G`$.

**Lemma 6.** Suppose $`|\int w^nd\sigma|\le\delta_2`$ for all $`n\in\{-1,0,1\}^{V_0}\setminus\{0\}`$. Then for every $`t`$
```math
\Bigl|\int_GN^tdg-1\Bigr|\le W_\rho(V_0)\,\delta_2,\qquad|\widehat{N^t}(\chi)|\le W_\rho(V_0)\,\delta_2\quad(\chi\in\Gamma\setminus\{0\}).
```
Let moreover $`e_1,\dots,e_L\subset V_0`$, $`|e_l|=j`$, $`\varepsilon_l\inℂ`$, $`\gamma_{e}=\sum_{v\in e}v`$, $`w^{e}=\prod_{v\in e}w_v`$, $`\tilde p(w)=\sum_l\varepsilon_lw^{e_l}`$ and $`p^t=\sum_l\varepsilon_l\,t^{e_l}\gamma_{e_l}`$. Then $`\|p^t\|_{C(G)}\le\|\tilde p\|_{C(𝕋^{V_0})}`$ and
```math
\int_{𝕋^{V_0}}\Bigl(\int_Gp^tN^tdg\Bigr)dt=(\rho/2)^j\int\tilde p\,d\sigma .
```

*Proof.* By (4.11), $`\widehat{N^t}(\chi)=\sum_{\langle n\rangle=\chi}(\rho/2)^{|n|}\int\overline{w^n}d\sigma^t`$. For $`\chi=0`$ the term $`n=0`$ is $`1`$. All other terms, for every $`\chi`$, are bounded by $`(\rho/2)^{|n|}\delta_2`$. So the first claim follows from (0.1). For $`g\in G`$ we have $`p^t(g)=\tilde p(w)`$ with $`w_v=t_vv(g)`$; this gives the second claim. Finally, by (4.11), and replacing $`n`$ by $`-n`$,
```math
\int_Gp^tN^tdg=\sum_l\varepsilon_lt^{e_l}\sum_{\langle n\rangle=\gamma_{e_l}}(\rho/2)^{|n|}\,\overline{t^n}\int w^nd\sigma .
```
Integrating over $`t`$ leaves only the terms with $`n=𝟏_{e_l}`$, and $`|𝟏_{e_l}|=j`$. $`\square`$

*Proof of Proposition 2 for $`j\ge2`$.* Let $`\rho,C,\delta`$ be given. Put $`\delta_2=\delta/(2C)`$, take $`\delta_1,d_1`$ from Lemma 5, $`d=d(j,\delta_1,d_1)`$ from Lemma 4 and $`D=D_0(j,d)`$ from Section 4.1. Let $`V`$, $`ℋ`$ be as in the proposition, $`|ℋ|>D|V|`$. Section 4.1 gives $`X,Y,c_x,P_x`$, Lemma 4 gives $`X',d',P'_x,\varepsilon`$, and Section 4.3 gives the measure $`\sigma`$ and the polynomial $`\tilde p`$ on $`𝕋^{V_0}`$, $`V_0=X'\sqcup Y\subset V`$. The monomials of $`\tilde p`$ are $`w^e`$ with $`e=\{x\}\cup c_x\cup p\inℋ`$, by (4.1), and $`|e|=j`$. Since all terms in the definition of $`W_\rho`$ are nonnegative, $`W_\rho(V_0)\le W_\rho(V)\le C`$. By Lemma 5 and Lemma 6, for every $`t`$ we have $`|\int N^t-1|\le\delta/2\le1/2`$ and $`|\widehat{N^t}(\chi)|\le\delta/2`$ for $`\chi\ne0`$. So the probability measure $`\nu^t=N^tdg/\int N^t`$ satisfies $`|\widehat{\nu^t}(\chi)|\le\delta`$ for all $`\chi\ne0`$. By Lemma 6 and (b) there is $`t`$ with
```math
\mathrm{Re}\int_Gp^tN^tdg\ge(\rho/2)^j\,\tfrac14\sqrt{d'}\,|X'| ,
```
and $`\|p^t\|_\infty\le C_j\sqrt{d'}|X'|`$ by (a). The spectrum of $`p^t`$ is contained in $`F=\{\gamma_e:e\inℋ\}`$, and $`\int N^t\le3/2`$. Hence
```math
N_\delta(F)\ge\frac{|\int p^td\nu^t|}{\|p^t\|_\infty}\ge\frac{(\rho/2)^j}{6\,C_j}=:c(j,\rho).\qquad\square
```

This completes the proof of Theorem A.

## 5. Sumsets: proof of Corollary C

Let $`\Lambda`$ have (S), let $`K=K(\Lambda,2,1,1)`$ be the constant of Theorem A, fix an integer $`k>2K`$ and put $`q=3^{2k}`$.

*(i) $`\Lambda`$ contains no $`A+A'`$ with $`|A|,|A'|\ge q`$.* For a finite quasi-independent $`M\subset\Gamma`$ and $`a\in\Gamma\setminus M`$ with $`M\cup\{a\}`$ not quasi-independent we have $`a\in\{\langle n\rangle:n\in\{-1,0,1\}^M\}`$; this set has at most $`3^{|M|}`$ elements (and contains $`M`$). So a maximal quasi-independent subset of $`A'`$ has at least $`\log_3|A'|\ge k`$ elements; let $`B'\subset A'`$ be quasi-independent with $`|B'|=k`$. Let $`B\subset A\setminus B'`$ be a maximal set for which $`B\cup B'`$ is quasi-independent. Then $`A\subset\{\langle n\rangle:n\in\{-1,0,1\}^{B\cup B'}\}`$, so $`|A|\le3^{k+|B|}`$ and $`|B|\ge k`$. Let $`B_1\subset B`$, $`|B_1|=k`$. Then $`B_1\cup B'`$ is quasi-independent with $`2k`$ elements, and the $`k^2`$ sums $`b+b'`$, $`b\in B_1`$, $`b'\in B'`$, are distinct elements of $`\Lambda\cap[B_1\cup B']_2`$. Theorem A gives $`k^2\le2kK`$, a contradiction.

*(ii) The density statement.* Let $`\eta>0`$; we may assume $`\eta\le1`$, and one can take $`N=\max\{2q/\eta,\,q(2/\eta)^q\}`$. Suppose $`|\{(a,b)\in A\times A':a+b\in\Lambda\}|>\eta|A||A'|`$ with $`|A|\ge2q/\eta`$. For $`b\in A'`$ let $`\deg(b)`$ be the number of $`a\in A`$ with $`a+b\in\Lambda`$. By convexity of $`t\mapsto\binom tq`$ (put equal to $`0`$ for $`t\le q-1`$),
```math
\sum_{b\in A'}\binom{\deg(b)}q\ge|A'|\binom{\eta|A|}q\ge|A'|\,(\eta/2)^q\binom{|A|}q ,
```
because $`\eta|A|-i\ge\frac\eta2|A|\ge\frac\eta2(|A|-i)`$ for $`0\le i<q`$. So some $`q`$-element set $`A_1\subset A`$ satisfies $`A_1+b\subset\Lambda`$ for at least $`(\eta/2)^q|A'|`$ elements $`b\in A'`$. If $`|A'|\ge q(2/\eta)^q`$ this contradicts (i). $`\square`$

## 6. A theorem of Rider

The following is Rider's theorem (Sidon in the sense of random signs implies Sidon), for signs uniformly distributed on $`𝕋`$. It is quoted in Bourgain's preprint as Corollary 6. A proof is included to keep the text self-contained; the idea (averaging over $`G`$ and a Riesz product in the auxiliary group) is the well-known one of Drury and Rider.

**Theorem R.** Let $`A\subset\Gamma\setminus\{0\}`$ be finite, $`\kappa\in(0,1]`$ and suppose
```math
\int_{𝕋^A}\Bigl\|\sum_{g\in A}\omega_gc_g\,g\Bigr\|_\infty d\omega\ \ge\ \kappa\sum_{g\in A}|c_g|\qquad\text{for all }(c_g)\inℂ^A.\qquad(6.1)
```
Then $`\sum|c_g|\le4\kappa^{-4}\|\sum c_gg\|_\infty`$ for all $`(c_g)\inℂ^A`$.

*Proof.* Let $`\Omega=𝕋^A`$, $`\omega^m=\prod_g\omega_g^{m_g}`$ for $`m\inℤ^A`$, and for $`F\in C(\Omega\times G)`$ let $`|||F|||=\int_\Omega\sup_{x\in G}|F(\omega,x)|d\omega\le\|F\|_\infty`$. Let $`F_g(\omega,x)=\overline{\omega_g}g(x)`$. By (6.1) (and $`\omega\mapsto\bar\omega`$) the functional $`\sum c_gF_g\mapsto\kappa\sum c_g`$ on the span of the $`F_g`$ is bounded by $`|||\cdot|||`$. By the Hahn–Banach theorem there is a linear functional $`L_0`$ on $`C(\Omega\times G)`$ with $`|L_0(F)|\le|||F|||`$ and $`L_0(F_g)=\kappa`$ for $`g\in A`$. For $`t\in G`$ let $`\tau_t(\omega,x)=((g(t)\omega_g)_g,x+t)`$. Then $`|||F\circ\tau_t|||=|||F|||`$, $`F_g\circ\tau_t=F_g`$, and $`t\mapsto F\circ\tau_t`$ is continuous in the uniform norm. So $`L(F)=\int_GL_0(F\circ\tau_t)dt`$ satisfies
```math
|L(F)|\le|||F|||,\qquad L(F_g)=\kappa\ (g\in A),\qquad L(F\circ\tau_t)=L(F).
```
Put $`\varphi_\chi(m)=L(\overline{\omega^m}\chi(x))`$ for $`\chi\in\Gamma`$, $`m\inℤ^A`$. Composition with $`\tau_t`$ multiplies $`\overline{\omega^m}\chi(x)`$ by $`(\chi-\sum_gm_gg)(t)`$. Therefore
```math
\varphi_\chi(m)=0\ \text{ unless }\ \sum_gm_gg=\chi;\qquad\varphi_g(e_g)=\kappa\ (g\in A);\qquad\sum_m|\varphi_\chi(m)|^2\le1 .\qquad(6.2)
```
($`e_g`$ is the unit vector. The last inequality follows from $`|\sum_mq_m\varphi_\chi(m)|\le\int_\Omega|\sum_mq_m\overline{\omega^m}|d\omega\le(\sum|q_m|^2)^{1/2}`$ for finite sequences $`q`$.)

Let $`0<\tau\le\frac12`$ and for $`b\in𝕋^A`$ let $`R_b(\omega)=\prod_{g\in A}(1+2\tau\,\mathrm{Re}(b_g\omega_g))\ge0`$, $`\int R_b=1`$, and $`K_b=\frac12(R_b-iR_{ib})`$, where $`(ib)_g=ib_g`$. Then $`\|K_b\|_{L^1(\Omega)}\le1`$ and $`K_b=\sum_{m\in\{-1,0,1\}^A}k_b(m)\omega^m`$ with $`k_b(m)=\frac12\tau^{|m|}b^m(1-i\cdot i^{\sum m_g})`$; so
```math
k_b(e_g)=\tau b_g,\qquad k_b(-e_g)=0,\qquad|k_b(m)|\le\tau^2\ \text{ if }|m|\ge2 .
```
$`L`$ is given by a measure $`\varphi`$ on $`\Omega\times G`$ with $`\|\varphi\|\le1`$. For $`H\in C(G)`$ put
```math
\lambda_b(H)=\iint H(x+x')\,K_b(\overline{\omega\omega'})\,d\varphi(\omega,x)\,d\varphi(\omega',x').
```
For fixed $`(\omega',x')`$ the inner integral is $`L`$ applied to a function $`F`$ with $`|||F|||\le\|H\|_\infty\|K_b\|_{L^1}`$. So $`|\lambda_b(H)|\le\|H\|_\infty`$. For $`H=g\in A`$ we get $`\lambda_b(g)=\sum_mk_b(m)\varphi_g(m)^2`$. Here only $`m`$ with $`\sum_{g'}m_{g'}g'=g`$ occur. Since $`g\ne0`$, $`m\ne0`$. If $`|m|=1`$, then $`m=e_g`$, or $`m=-e_{g'}`$ with $`g'=-g`$, and in the second case $`k_b(m)=0`$. Hence by (6.2)
```math
|\lambda_b(g)-\tau\kappa^2b_g|\le\tau^2\qquad(g\in A).
```
Given $`(c_g)`$ choose $`b_g\in𝕋`$ with $`b_gc_g=|c_g|`$, and $`\tau=\kappa^2/2`$. Then
```math
\Bigl\|\sum c_gg\Bigr\|_\infty\ge\Bigl|\lambda_b\Bigl(\sum c_gg\Bigr)\Bigr|\ge(\tau\kappa^2-\tau^2)\sum|c_g|=\tfrac14\kappa^4\sum|c_g|.\qquad\square
```

## 7. Proof of Theorem B and Corollary B'

**1 ⟹ 2** (well known). Let $`\Lambda`$ be Sidon with constant $`C`$ and $`R:L^1(G)\to c_0(\Lambda)`$, $`Rf=\hat f|_\Lambda`$. The adjoint $`R^*:\ell^1(\Lambda)\to L^\infty(G)`$ is $`a\mapsto\sum a_\gamma\overline\gamma`$, and $`\|R^*a\|_\infty\ge C^{-1}\|a\|_1`$. So $`R`$ is onto. If $`\hat\mu\in c_0(\Gamma)`$ then $`\hat\mu|_\Lambda\in c_0(\Lambda)=R(L^1(G))`$.

**2 ⟹ 3** is Theorem A with $`\rho=C=1`$.

**3 ⟹ 1.** Let $`K\ge1`$ and $`|\Lambda\cap[B]_r|\le K|B|`$ for all finite nonempty $`B\subset E`$. Let $`A\subset\Lambda`$ be finite; $`0\notin A`$ because $`E`$ is quasi-independent. For $`g\in A`$ fix a word $`n^g\in\{-1,0,1\}^{B_A}`$, $`\langle n^g\rangle=g`$, $`1\le|n^g|\le r`$, where $`B_A\subset E`$ is a finite set containing all letters used.

*Ordering* (the argument is that of Varopoulos, 1967, Theorem 6.4.1). There is an enumeration $`b_1,\dots,b_N`$ of $`B_A`$ such that for each $`k`$ at most $`rK`$ elements $`g\in A`$ have $`b_k`$ as their *last letter* (the letter $`b_i`$ in the support of $`n^g`$ with the largest $`i`$). To see this choose $`b_N,b_{N-1},\dots`$ successively: if $`B_k=B_A\setminus\{b_N,\dots,b_{k+1}\}`$ has $`k`$ elements, then at most $`Kk`$ elements $`g\in A`$ have the support of $`n^g`$ inside $`B_k`$, these supports have together at most $`rKk`$ incidences with the $`k`$ points of $`B_k`$, and so some $`b_k\in B_k`$ lies in at most $`rK`$ of them. Consequently $`A`$ is the disjoint union of $`L=\lfloor rK\rfloor`$ sets $`A_1,\dots,A_L`$, such that for each $`l`$ different elements of $`A_l`$ have different last letters.

*One set $`A_l`$.* We claim
```math
\int_{𝕋^{A_l}}\Bigl\|\sum_{g\in A_l}\omega_gc_g\,g\Bigr\|_\infty d\omega\ge2^{-r-1}\sum_{g\in A_l}|c_g|\qquad((c_g)\inℂ^{A_l}).\qquad(7.1)
```
We may assume $`c_g\ge0`$. If $`\sum_{g\in A_l}m_gn^g=0`$ in $`ℤ^{B_A}`$ with $`m_g\inℤ`$, then $`m=0`$: otherwise take $`g`$ with $`m_g\ne0`$ whose last letter has the largest index; this letter occurs in no other $`n^{g'}`$ with $`m_{g'}\ne0`$. So for $`a\in𝕋^{A_l}`$
```math
\prod_{g\in A_l}\bigl(1+\mathrm{Re}(\overline{a_g}w^{n^g})\bigr)
```
is the density of a probability measure $`\sigma_a`$ on $`𝕋^{B_A}`$, and $`\int w^{n^g}d\sigma_a=\frac12a_g`$. Use (4.11) with $`V_0=B_A`$, $`\rho=1`$, $`\sigma=\sigma_a`$. As $`B_A`$ is quasi-independent, $`\int_GN^tdg=1`$. Exactly as in the proof of Lemma 6 (only the terms $`n=n^g`$ survive the integration over $`t`$),
```math
\int_{𝕋^{B_A}}\int_G\Bigl(\sum_{g\in A_l}\overline{a_g}\,t^{n^g}c_g\,g(x)\Bigr)N^t(x)\,dx\,dt=\sum_{g\in A_l}\overline{a_g}c_g2^{-|n^g|}\tfrac12a_g\ \ge\ 2^{-r-1}\sum_{g\in A_l}c_g .
```
Hence $`\int\|\sum_g\overline{a_g}t^{n^g}c_gg\|_\infty dt\ge2^{-r-1}\sum c_g`$ for every $`a\in𝕋^{A_l}`$. Integrate over $`a`$. For fixed $`t`$ the vector $`(\overline{a_g}t^{n^g})_g`$ is uniformly distributed on $`𝕋^{A_l}`$. This gives (7.1).

*End.* For $`(c_g)\inℂ^A`$ choose $`l`$ with $`\sum_{A_l}|c_g|\ge L^{-1}\sum_A|c_g|`$. Integrating inside the norm over the variables $`\omega_g`$, $`g\notin A_l`$, we get
```math
\int_{𝕋^A}\Bigl\|\sum_{g\in A}\omega_gc_gg\Bigr\|_\infty d\omega\ge\int_{𝕋^{A_l}}\Bigl\|\sum_{g\in A_l}\omega_gc_gg\Bigr\|_\infty d\omega\ge\frac1{2^{r+1}rK}\sum_{g\in A}|c_g| .
```
By Theorem R the Sidon constant of $`A`$ is at most $`4(2^{r+1}rK)^4`$, for every finite $`A\subset\Lambda`$. $`\square`$

**Corollary B'.** Sidon sets have (S), as shown above. Let $`\Lambda\subset\bigcup_{i\le k}(\gamma_i+[E_i]_r)`$ have (S). Property (S) passes to subsets, and to translates: if $`\hat\mu\in c_0(\Gamma)`$ and $`f\in L^1(G)`$ satisfies $`\hat f=(\gamma\mu)^\wedge`$ on $`\Lambda`$, then $`(\overline\gamma f)^\wedge=\hat\mu`$ on $`\Lambda-\gamma`$. So the sets $`(\Lambda-\gamma_i)\cap[E_i]_r`$ are Sidon by Theorem B, and so are their translates $`\Lambda\cap(\gamma_i+[E_i]_r)`$. A finite union of Sidon sets is Sidon (Drury). This also follows from Theorem R: if $`A\subset\Gamma\setminus\{0\}`$ is a finite disjoint union of sets $`A_1,\dots,A_k`$ with Sidon constants at most $`C`$, then as above (6.1) holds with $`\kappa=1/(kC)`$; and adding the element $`0`$ to a Sidon set $`\Lambda'`$ with constant $`C'`$ gives a Sidon set, because $`|\int q|\le\|q\|_\infty`$ and $`\|q-\int q\|_\infty\le2\|q\|_\infty`$. $`\square`$

## 8. Proof of Proposition D

A positive answer to the full problem trivially implies the statement. Conversely, suppose the statement holds. Let $`G_0`$ be a compact abelian group with dual $`\Gamma_0`$, and let $`\Lambda_0=\{h_i:i\in J\}\subset\Gamma_0`$ ($`h_i`$ distinct) have (S). Let $`G=G_0\times𝕋^J`$, $`\Gamma=\Gamma_0\oplusℤ^{(J)}`$ with unit vectors $`e_i`$, and
```math
E_1=\{-e_i:i\in J\},\qquad E_2=\{h_i+e_i:i\in J\}.
```
Both sets are independent (even free): $`\sum m_i(h_i+e_i)=0`$ with $`m_i\inℤ`$ gives $`m_i=0`$ for all $`i`$. And $`h_i=-e_i+(h_i+e_i)`$, so $`\Lambda_0\subset E_1+E_2`$. As a subset of $`\Gamma`$, $`\Lambda_0`$ has (S): if $`\mu\in M(G)`$, $`\hat\mu\in c_0(\Gamma)`$, then its image $`\mu_0`$ under the projection $`G\to G_0`$ has $`\hat\mu_0(\gamma)=\hat\mu(\gamma,0)`$, which is in $`c_0(\Gamma_0)`$; there is $`f_0\in L^1(G_0)`$ with $`\hat f_0=\hat\mu_0`$ on $`\Lambda_0`$, and $`f(x,s)=f_0(x)`$ has $`\hat f=\hat\mu`$ on $`\Lambda_0`$. By assumption $`\Lambda_0`$ is Sidon in $`\Gamma`$, and hence in $`\Gamma_0`$, since the supremum norms on $`G`$ and $`G_0`$ of polynomials with spectrum in $`\Lambda_0`$ agree. The set $`S=E_1\cup E_2`$ is a union of two independent sets, hence Sidon, and $`E_1+E_2\subset S+S`$. $`\square`$

For $`G_0=\{1,-1\}^{ℕ}`$ one can use $`\{1,-1\}^J`$ in place of $`𝕋^J`$. So the full problem for the Cantor group is equivalent to the problem for subsets of $`E_1+E_2`$, $`E_1,E_2`$ independent, in the Cantor group. (Added on 30 December 2026: the answer for the Cantor group is yes, see `NOTE-BOUNDED-EXPONENT.md`.)

**Remark (distinct letters).** In $`[E]_r`$ the letters of a word are distinct. For the implication 3 ⟹ 1 this cannot be omitted, and without it 2 ⟹ 1 would contain the full problem for $`ℤ`$: in $`\bigoplus_iℤ/2\oplusℤ`$ with unit vectors $`u_i`$ the set $`E=\{(u_i,f_i)\}`$ is quasi-independent for arbitrary integers $`f_i`$, and $`\{e+e:e\in E\}=\{(0,2f_i)\}`$ is an arbitrary set of even integers. So Proposition 14 of Bourgain's preprint has to be read with distinct letters $`\gamma_1,\dots,\gamma_r`$ (or for sets $`D`$ such that $`\sum n_\gamma\gamma=0`$ with $`|n_\gamma|\le r`$ implies $`n_\gamma\gamma=0`$ for all $`\gamma`$; for $`r=2`$ these are the usual dissociate sets). Coefficients in $`\{-2,\dots,2\}`$ are not enough for $`r=3`$: in $`\bigoplus_iℤ/3\oplusℤ`$ take $`E=\{(u_i,f_i)\}`$; then $`e+e+e=(0,3f_i)`$.

**Remark (blocks; not used elsewhere).** Let $`E=\bigsqcup_kQ_k`$ with $`|Q_k|\le q`$ and call a word admissible if it uses at most one letter of each block $`Q_k`$. Suppose that $`\langle n\rangle=0`$ only for $`n=0`$ among admissible words. Then Theorem B holds for sets $`\Lambda`$ of admissible words of length at most $`r`$ (constants depending on $`r`$ and $`q`$); in condition 3, $`[B]_r`$ has to be replaced by the set of admissible words over $`B`$ of length at most $`r`$. In the proof one has to replace the product in (4.11) by $`\prod_k\bigl(1+\frac1q\sum_{v\in Q_k}\mathrm{Re}(v(g)\overline{w_v})\bigr)`$ and $`\rho`$ by $`1/q`$; only admissible $`n`$ occur in its expansion, and (0.1) holds for the sum over admissible $`n`$, with $`1`$ on the right side. The transversals in the proof are supports of admissible words, and changing the signs of letters respects the blocks. This covers, for a fixed integer base $`q'\geq 2`$, sets of integers $`\sum_{k\in M}a_kq'^k`$ with $`|M|\le r`$ and digits $`a_k\in\{1,\dots,q'-1\}`$, with arbitrary signs of the summands (the leading term is larger than the sum of the others in modulus, so no admissible word $`\ne0`$ vanishes; here $`q=q'-1`$).

## 9. Sources, and what is due to others

* J. Bourgain, *Some properties of sets satisfying A(E) = B_0(E)*, Bull. Soc. Math. Belg. Sér. B 36 (1984), 171-191. Not available; its content is taken from the review Zbl 0565.43006 by S. Hartman (zbMATH Open), see Section 2. The implication 2 ⟹ 1 of Theorem B for words without signs is due to this paper.
* J. Bourgain, *Subspaces of $`\ell^\infty_N`$, arithmetical diameter and Sidon sets*, preprint IHES/M/85/11, February 1985 (published in Lecture Notes in Math. 1153). The preprint was read only in the text form that is contained in the index of a search engine; displayed formulas are partly garbled there. Used or quoted: Definition 4 (dissociated = quasi-independent; his definition allows $`0`$ in a dissociated set, the condition there is $`\varepsilon_\gamma=0`$ for $`\gamma\ne0`$), Theorem 4 and the remark on Drury's theorem after it, Corollary 6 (Rider's theorem), Section 6: Lemma 6, Propositions 14, 15, 16. Lemma 1 above should be compared with his Lemma 6. The hypothesis of his Proposition 14 is the condition of his Lemma 6 for a small $`\varepsilon`$, not (S); (S) enters through Lemma 6 and Drury's theorem. The idea to test (S) with measures of density $`\prod(1+\rho(\gamma_j\otimes\varphi_j))`$ is his (Section 6, after Proposition 15), as is the assertion of Theorem B, 2 ⟹ 1, for words without signs. His Proposition 16 is much stronger than Corollary C for subsets of subgroups and of arithmetic progressions, but does not contain it.
* L. Pigno, S. Saeki, *Fourier-Stieltjes transforms which vanish at infinity*, Math. Z. 141 (1975), 83-91: definition (α) on p. 90, which is property (S), and Remark (1) on p. 91, which is the question: "We do not know whether or not property (α) characterizes Sidon sets if G is compact."
* N. Th. Varopoulos, *Tensor algebras and harmonic analysis*, Acta Math. 119 (1967), 51-112, Theorem 6.4.1, and *Tensor algebras over discrete spaces*, J. Funct. Anal. 3 (1969), 321-335, Theorem 4.2: the equivalence 1 ⟺ 3 of Theorem B for letters in $`n`$ disjoint sets, in the language of tensor algebras, with the ordering argument of Section 7.
* D. L. Salinger, N. Th. Varopoulos, *Convolutions of measures and sets of analyticity*, Math. Scand. 25 (1969), 5-18, proof of Theorem 2: a Helson set contains no arbitrarily large sets $`A+A'`$. The same for Sidon sets: C. C. Graham, *Non-Sidon sets in the support of a Fourier-Stieltjes transform*, Colloq. Math. 36 (1976), 269-273. The combination with the argument of Kővári, Sós and Turán, as in Section 5, is in D. L. Salinger, *Large squares and sets of analyticity in tensor algebras*, Studia Math. 36 (1970), 259-267, Theorem 2.2, for tensor algebras. For two infinite sets $`A`$ and $`A'`$ see also B. Host, J.-F. Méla, F. Parreau, *Analyse harmonique des mesures*, Astérisque 135-136 (1986), Chapter II, Proposition 11. These are the classical forms of Corollary C.
* $`B_0(\Lambda)`$ and $`B(\Lambda)\cap c_0(\Lambda)`$ can be different: Y. Katznelson, O. C. McGehee, C. R. Acad. Sci. Paris 280 (1975), 31-32. We did not read this note; the example is in Chapter VI, 2.2, of the book of Host, Méla and Parreau, with a proof for every infinite compact abelian group.
* Rider's theorem: D. Rider, *Randomly continuous functions and Sidon sets*, Duke Math. J. 42 (1975), 759-764. Finite unions of Sidon sets: S. W. Drury, *Sur les ensembles de Sidon*, C. R. Acad. Sci. Paris 271 (1970), 162-163. Both theorems are used as quoted by Bourgain; proofs are included.
* The sunflower lemma (Erdős–Rado), the Kővári–Sós–Turán argument in Section 5, the closed range theorem, the Hahn–Banach theorem and the Stone–Weierstrass theorem are standard; the first two are proved in the text.
