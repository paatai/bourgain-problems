*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-LAYERED-SETS.md`: Sections 1, 6 and 7, the logic of the whole, the literature, and the use of Corollary E1 in `NOTE-BOUNDED-EXPONENT.md`. Its verdict on this part is VALID WITH MINOR FIXES: no error and no gap in a statement or a proof, and Corollary E1 is used in `NOTE-BOUNDED-EXPONENT.md` as it is proved. The findings F1 to F9 concern credits and wording; they are carried out in the published versions (for F6 the thresholds in Section 3.2 are called σ and τ; F5 is about a proposal for the problem sheet, and the sheet has the corrected text in a shorter form). The report contains second derivations of the critical steps, written with knowledge of the text; they are not an independent proof of the theorem: Section 4 is a complete second proof of Corollary E1 for vector spaces over the field with two elements, and Section 5 treats, for all groups, the case of two sets with equal numbers of slots in the counting theorem (Theorem 3.2). sha256 of the original report: 6a3970fc14ffa74c3b339fc0accdc0de109f69bc138f8077fe51f0e5acedb0f8.*

# Audit C of `NOTE-LAYERED-SETS.md`: Sections 1, 6 and 7, the logic of the whole, and the use of Corollary E1

**Object.** The audited version of `NOTE-LAYERED-SETS.md` (61320 bytes, sha256 `e98a6d05…5bc164`); a proposed text for the problem sheet; the audited version of `NOTE-BOUNDED-EXPONENT.md` (sha256 `fbd64c76…648f2f`), as far as it uses Corollary E1. The size and the hash of the first one were checked.

**My part.** Sections 1, 6 and 7, the proposed text for the problem sheet, the logic of the whole, and the use of Corollary E1 in `NOTE-BOUNDED-EXPONENT.md`. I also checked every step of Sections 0 and 2 to 5, because the verdict on Theorem E rests on them. These sections are the parts of the reports A and B, and I give no separate verdicts for their lemmas; I found no error there.

## 1. Result

I found no mathematical error. Theorem E, Corollaries E1, E2, E3 and the example are correct as stated, and `NOTE-BOUNDED-EXPONENT.md` uses Corollary E1 exactly as it is proved. The changes I ask for concern credits and wording. The most important one is F1: the norming number $`n(F)`$ is a variant of the classical *arithmetical diameter*, the key notion of the source [B], and the note does not say so.

| Item | Verdict |
|---|---|
| Theorem E (statement; all of its proof was read and checked) | **VALID** |
| Corollary E1 | **VALID** |
| Corollary E2 | **VALID** |
| Corollary E3 | **VALID** |
| Example after Corollary E3 | **VALID** |
| Section 6, Remarks 1 to 4 | **VALID WITH MINOR FIXES** (F3, F4, F6, F9) |
| Section 7, sources and credits | **VALID WITH MINOR FIXES** (F1, F2, F7) |
| Proposed text for the sheet | **VALID WITH MINOR FIXES** (F5, F9) |
| Logic of the whole | **VALID** |
| Use of Corollary E1 in `NOTE-BOUNDED-EXPONENT.md` | **VALID** (tiny points in F8) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

There is no gap, so no repair was necessary. F1 to F5 and F9 should be done before publication; F6 to F8 are small.

## 2. Findings

### F1. The norming number is a variant of the classical arithmetical diameter

*Place:* Section 0, "Norming number"; Section 7, item [B]; the definition of $`n(F)`$ on the sheet. *Seriousness:* no effect on any proof; as a matter of credit the most important point of this report.

*What is wrong.* $`n(F)`$ is introduced as if it were a new quantity. The arithmetical diameter $`d(F)`$ is the smallest $`N`$ such that $`C_F`$ is isomorphic, up to a factor 2, to a subspace of $`\ell_\infty^N`$. It is in the title of [B] and is called "our key notion" there (Definition 1); it is also used in `NOTE-TILDE-PROBLEM.md`, Section 4, and on the present problem sheet. Evaluation at the points of $`𝒩`$ shows $`\log d(F)\le n(F)`$. Without the name the reader does not see two facts.

* [B], Theorem 1 and the remark before it: Λ is a Sidon set if and only if there is $`c>0`$ with $`\log d(F)\ge c|F|`$ for all finite $`F\subset\Lambda`$. So Theorem E is a lower bound for a quantity of the kind by which Bourgain characterises Sidon sets.
* [B], Proposition 16: if Λ has (S), then $`\log d(F)>\exp(c(\log|F|)^{1/2})`$ for all sufficiently large finite $`F\subset\Lambda`$. (For groups of bounded order this is already in his paper of 1984, see the review Zbl 0565.43006.) This is an earlier lower bound of the same kind for sets with (S).

*Corrected text* (after (0.1), or in Section 7): "The number $`n(F)`$ is a variant of a classical quantity, the arithmetical diameter $`d(F)`$: the smallest $`N`$ such that $`C_F`$ is isomorphic, up to a factor 2, to a subspace of $`\ell_\infty^N`$ ([B], Definition 1, with a reference to Graham and McGehee, *Essays in Commutative Harmonic Analysis*, p. 403; according to D. L. Salinger, Studia Math. 36 (1970), Section 3, the notion goes back to Katznelson and Malliavin, C. R. Acad. Sci. Paris 261 (1965), 4964–4967). Evaluation at the points of $`𝒩`$ shows $`\log d(F)\le n(F)`$. By [B], Theorem 1, Λ is a Sidon set if and only if $`\log d(F)\ge c|F|`$ for all finite $`F\subset\Lambda`$ with some $`c>0`$. By [B], Proposition 16, every set with (S) satisfies $`\log d(F)>\exp(c(\log|F|)^{1/2})`$ for all sufficiently large finite $`F\subset\Lambda`$."

*Why "variant".* If the factor 2 in (0.1) is replaced by 3, the norming number is at most $`C\log d(F)`$. Proof: let $`N=d(F)\ge2`$. There are functionals $`\varphi_1,\dots,\varphi_N`$ of norm at most 1 on $`C_F`$ with $`\|q\|_\infty\le2\max_j|\varphi_j(q)|`$. Extend them to measures of norm at most 1, apply the inequality to all translates of $`q`$, take $`p`$-th powers and integrate over the translations: $`\|q\|_\infty\le2N^{1/p}\|q\|_p`$. For $`p=9\log N`$ and $`\|q\|_\infty=1`$ this gives $`|q|>0.4`$ on a set of measure at least $`\frac12N^{-8}`$. As $`|F|=\dim C_F\le N`$, a net in the unit sphere of $`C_F`$ and $`CN^9`$ random points give a set $`𝒩`$ with $`\log|𝒩|\le C\log N`$ and $`\|q\|_\infty\le3\max_{𝒩}|q|`$.

*Comparison with Proposition 16.* Let $`|X|=m`$, let each coset $`x+W`$, $`x\in X`$, contain at least $`k`$ elements of Λ, and $`\log|W|\le Lm`$. Since $`n(X+W)\le\log|W|+2m\log5`$ (take representatives of $`G/W^\perp`$, and on $`W^\perp`$ a norming set for the $`m`$ characters $`x`$), Proposition 16 excludes only $`k>\exp(C(\log((L+4)m))^2)`$. Corollary E1 excludes all $`k\ge K(\Lambda,L)`$, whatever $`m`$ is. On the other hand Proposition 16 needs no layered structure. For groups of bounded exponent $`\log d(F)`$ is comparable with $`\log|\langle F\rangle|`$ (`NOTE-TILDE-PROBLEM.md`, Section 4), so there Theorem E and Corollary E1 are equivalent up to constants; in general Theorem E says more (see F9).

*Optional remark.* The proof of Theorem E also gives $`\log d\bigl(\bigcup_x(x+H_x)\bigr)>L|X|`$, a statement on finite subsets of Λ itself. In 5.3 replace the evaluations at the points of $`𝒩`$ by functionals $`\varphi_j`$ as above for the set $`\bigcup_x(x+H_x)`$, and $`S_x(g)`$ by $`d^{-1/2}\sum_h\varepsilon_{xh}\varphi_j(x+h)`$; (0.3) holds for $`|u_i|\le1`$, and (5.2) follows as before.

### F2. Layered sets with varying fibres are already in [B]

*Place:* Section 7, item [B]. *Seriousness:* small (credit).

*What is wrong.* As to layered structures the note credits [B] only with "the idea to test (S) with products $`\prod(1+\varrho\,\gamma_j\otimes\varphi_j)`$". But layered sets with fibres that change from letter to letter are there as well. After Proposition 15 Λ is a subset of $`D_1\times D_2`$ with dissociate $`D_1,D_2`$, and the functions $`\varphi_j`$ are built with finite sets $`A_j\subset D_2`$ such that $`\bigcup_j(\{j\}\times A_j)\subset\Lambda`$. Bourgain adds: "This amounts to a combinatorial problem in which the special choice of the sets $`A_j`$ plays a role." `NOTE-FINITE-FORM.md`, Section 7, says this; the present note does not.

*Corrected text* (add to the item): "Layered sets whose fibres change from letter to letter occur there after Proposition 15, for subsets of a product $`D_1\times D_2`$ of dissociate sets; the fibres $`A_j\subset D_2`$ consist of letters. For a fixed pair $`D_1,D_2`$ with dissociate union an estimate like Corollary E1 for such fibres follows from Lemma 6 and Propositions 14 and 15 of [B]. New here is that the fibres are arbitrary."

(Reason for the last but one sentence: these results give $`|\Lambda\cap(A_1+A_2)|\le C(|A_1|+|A_2|)`$ for finite $`A_i\subset D_i`$. If $`|A_1|=m`$, $`A_2\subset W`$ and every fibre has at least $`K`$ elements, then $`Km\le C(m+\log|W|/\log2)`$.)

### F3. "contains no large two-level structures" is false without the condition on $`|W|`$

*Place:* Section 6, Remark 2, first sentence; the same in the summary of `NOTE-BOUNDED-EXPONENT.md` ("two-level structures in sets with $`A(\Lambda)=B_0(\Lambda)`$ have been excluded"). *Seriousness:* small; the exact statement that follows in Remark 2 is correct.

*What is wrong.* "Large" can only refer to the number of cosets and to the number of elements in them, but the condition on $`|W|`$ is essential. Let $`x_i,w_{ij}`$ $`(i\le r,\ j\le k)`$ be linearly independent in $`𝔽_2^{(ℕ)}`$. The elements $`x_i+w_{ij}`$ are independent, and they form a two-level structure over $`W=\mathrm{span}\{w_{ij}\}`$ with $`r`$ cosets and $`k`$ elements in each. Every infinite independent set contains such structures for all $`r`$ and $`k`$; but it is a Sidon set and has (S). Here $`\log|W|=rk\log2`$. (The same example shows $`K(\Lambda,L)>\lfloor L/\log2\rfloor`$ for this Λ; so the growth of $`K`$ with $`L`$ cannot be avoided.)

*Corrected text of Remark 2:* "Corollary E1 excludes 'two-level structures' of the following kind. Let $`L\ge1`$, let $`W\subset\Gamma`$ be a finite subgroup, and let $`x_1,\dots,x_r`$, $`r\ge1`$, be different elements which form a set that is quasi-independent modulo $`W`$, with $`\log|W|\le Lr`$. If Λ has (S), then at least one of the cosets $`x_i+W`$ contains fewer than $`K(\Lambda,L)`$ elements of Λ. The condition on $`|W|`$ cannot be omitted: an infinite linearly independent set in $`𝔽_2^{(ℕ)}`$ is a Sidon set and contains, for all $`r`$ and $`k`$, sets $`\{x_i+w_{ij}:i\le r,\ j\le k\}`$ with linearly independent $`x_i,w_{ij}`$." ("$`\le`$" is enough, because the inequality of Theorem E is strict.) Then the sentences on the use of the corollary as in F4.

### F4. References that a public reader cannot resolve

*Place:* Remark 2, last two sentences; header. *Seriousness:* small.

* "In this form the corollary is used in other texts of this collection from the same day" names no text. *Corrected text:* "In this form the corollary is used in `NOTE-BOUNDED-EXPONENT.md` (Fact 2 and Section 5), which treats the problem for groups of bounded exponent. The present note does not depend on it." If that text is not published together with this one, delete the sentence.
* "(Version 1 of the same day differs only in …)": delete it unless Version 1 is public.

All other references can be resolved: [N] and `NOTE-FINITE-FORM.md` are public in the folder that is named; [B] and the paper in Math. Z. are identified completely. (In the other direction: the public reports `AUDIT-FINITE-FORM-A.md`, F5, and `-B.md`, F6, mention a "Theorem E in the text on layered sets" as unresolvable; this is Theorem E here.)

### F5. The proposed text for the problem sheet

*Seriousness:* small. The proposal claims nothing beyond the note. Points to change: (i) $`𝒩`$ must be finite and nonempty, and the arithmetical diameter should be named. (ii) Item 2 uses $`L`$ without introducing it. (iii) For torsion-free groups item 2 is empty (F9). (iv) "random subsets without short relations": the subsets have no short relations only after a translation, and apart from those that come from a common order; the random choice is a second step. (v) Overlaps with the negatives of the fibres matter, too. (vi) The products are *densities* of probability measures, and the integrals are large in comparison with the norms.

*Corrected text* (complete; it was compiled with `amsmath` and `amssymb` only):

```latex
\textbf{Layered sets with \(A(\Lambda)=B_0(\Lambda)\).}
Let \(\Gamma\) be any discrete abelian group, \(G\) its compact dual, and let \(\Lambda\subset\Gamma\) satisfy \(A(\Lambda)=B_0(\Lambda)\).
A finite set \(X\subset\Gamma\) is called quasi-independent modulo a subgroup \(\Gamma_1\) if \(\sum_{x\in X}n_xx\in\Gamma_1\) with \(n_x\in\{-1,0,1\}\) holds only for \(n=0\).
For a finite set \(F\subset\Gamma\) let \(n(F)\) be the smallest value of \(\log|\mathcal N|\) for finite nonempty sets \(\mathcal N\subset G\) such that \(\|q\|_\infty\le2\max_{\mathcal N}|q|\) for all trigonometric polynomials \(q\) with spectrum in \(F\). (This is a variant of the logarithm of the arithmetical diameter of \(F\).)
\begin{enumerate}
\item For every \(L\ge1\) there is \(K=K(\Lambda,L)\) such that the following holds. Let \(\Gamma_1\subset\Gamma\) be a subgroup, let \(X\) be finite, nonempty and quasi-independent modulo \(\Gamma_1\), and for \(x\in X\) let \(H_x\subset\Gamma_1\) be a finite set with \(|H_x|\ge K\) and \(x+H_x\subset\Lambda\).
Then \(n(\bigcup_xH_x)>L|X|\). The fibres \(H_x\) are arbitrary and may be different for different \(x\).
\item Let \(L\ge1\) and let \(K(\Lambda,L)\) be the number in the first item. For every finite subgroup \(W\) and every finite set \(X\) that is quasi-independent modulo \(W\), at most \(\frac1L\log|W|\) of the cosets \(x+W\), \(x\in X\), contain \(K(\Lambda,L)\) or more elements of \(\Lambda\). (If \(\Gamma\) is torsion-free, for example \(\Gamma=\mathbb Z\), this says nothing. For vector spaces over \(\mathbb F_2\) it is Corollary~B1 of the note on the finite form.)
\end{enumerate}
\emph{Method.} The fibres are replaced by subsets which after a translation have no short relations, except those that come from a common order of the elements, and then by random subsets of these. If too many pairs of fibres had a large overlap after a translation and a possible change of sign, then \(\Lambda\) would contain a sum of two large sets, and this is impossible.
A counting theorem for the solutions of linear equations in such sets shows that suitable products of random functions are densities of probability measures with small Fourier coefficients outside \(0\). Against these measures certain polynomials with spectrum in \(\Lambda\) have integrals that are large in comparison with their norms. This contradicts a quantitative form of the hypothesis, which goes back to Bourgain.
\emph{Open here:} the statements are necessary conditions for \(A(\Lambda)=B_0(\Lambda)\). They do not settle the problem of Pigno and Saeki, whether this property implies that \(\Lambda\) is a Sidon set.
```

### F6. Small points of notation and wording

* Theorem E: say that $`L\ge1`$ is a *real* number. Corollary E2 uses $`L=1/\varepsilon`$, and `NOTE-BOUNDED-EXPONENT.md` uses $`L=C+1`$.
* Remark 1: "It is valid for every Λ in every discrete abelian group" should be "for every Λ with (S) in every discrete abelian group".
* Remark 4: Lemmas 4.1 and 4.2 do not use (S) either.
* Section 3.2: $`\theta_2,\theta_3`$ clash with $`\theta_s(a,\eta)`$ for $`s=2,3`$. Use other letters, for example $`\kappa_2,\kappa_3`$.
* Remark 2: the letter $`m`$ (number of cosets) clashes with "$`m`$-free".

### F7. Two more credits

*Place:* Section 7. *Seriousness:* small.

* The property itself is already in L. Pigno and S. Saeki, *Measures whose transforms vanish at infinity*, Bull. Amer. Math. Soc. 79 (1973), 800–801 (this is [19] of [B]): a set with property (a), that is (S), is called a "Riesz set of type 0", and they note "that every Sidon set (or Helson set) has property (a)". The question whether the converse holds is in the paper of 1975. Add this reference to the item on Pigno and Saeki, and quote it for "Sidon sets have (S)".
* "classical forms of this statement [Lemma 4.3] for Helson sets and Sidon sets are named in the sources of [N]": name them here, as the problem sheet does: D. L. Salinger and N. Th. Varopoulos, Math. Scand. 25 (1969), 5–18; C. C. Graham, Colloq. Math. 36 (1976), 269–273; for infinite sets also Host, Méla and Parreau, Astérisque 135–136 (1986), Chapter II, Proposition 11. (I did not read the first two papers.)

### F8. Tiny points in `NOTE-BOUNDED-EXPONENT.md` (only what concerns this note)

* Section 7, item [LS]: "Theorem E and Corollary E1, proved in Sections 2 to 5 there" should be "Theorem E, proved in Sections 0 and 2 to 5 there, and Corollary E1, proved in Section 1 there".
* Section 7: [FF] and [TP] carry the date 30 December 2026, not 31 December.
* Section 7, last but one item: "Proposition 9 in the draft of [TP] that I have read" does not exist in the public version of [TP]. Quote Pisier's theorem from a paper, or from [B], Theorem 4.
* Summary: see F3. *Corrected text:* "… and two-level structures with $`\log|V|\le Cm`$, where $`m`$ is the number of cosets, have been excluded in the note on layered sets".

### F9. The corollaries say nothing for torsion-free groups

*Place:* Summary ("for arbitrary Γ"), Section 1, item 2 of the sheet. *Seriousness:* small, but it concerns $`\Gamma=ℤ`$, the case which most readers have in mind.

*What is missing.* If Γ is torsion-free, the only finite subgroup is $`\{0\}`$, and Corollaries E1 and E3 are trivial. `NOTE-TILDE-PROBLEM.md` and the public problem sheet say this for the quadratic bound; it should be said here as well. Theorem E itself is not empty for $`ℤ`$.

*Suggested text* (after Corollary E1, or in Remark 1): "If Γ is torsion-free, for example $`\Gamma=ℤ`$, then $`\{0\}`$ is the only finite subgroup, and Corollary E1 says nothing. Theorem E still has a content. Let $`\Gamma=ℤ`$, $`\Gamma_1=Nℤ`$ and $`H_x\subset\{N,2N,\dots,MN\}`$. By Bernstein's inequality $`8M`$ points norm, up to a factor 2, the polynomials with spectrum in $`\{N,2N,\dots,MN\}`$. So, if Λ has (S) and $`X`$ is quasi-independent modulo $`Nℤ`$, fewer than $`\frac1L\log(8M)`$ of the sets $`x+\{N,2N,\dots,MN\}`$, $`x\in X`$, contain $`K(\Lambda,L)`$ or more elements of Λ."

(Check: take $`J=\lceil2\pi M\rceil\le8M`$ equidistant points of one period. A point where $`|q|`$ is maximal has distance at most $`\frac1{2J}`$ from one of them, and $`2\pi M\cdot\frac1{2J}\le\frac12`$. If no $`x`$ has the property, the number is 0 and $`\log(8M)>0`$.)

## 3. What was checked

### 3.1 Theorem E and its corollaries

*Theorem E.* If $`K`$ is admissible, so is every larger number; so "the smallest one" makes sense. For $`K>e^{L|X|}`$ the conclusion is trivial, since $`n(F)\ge\log|F|`$. The content of the theorem is that $`K`$ does not depend on $`|X|`$. If Λ has an element $`\gamma\ne0`$, then $`K(\Lambda,L)\ge2`$ (take $`\Gamma_1=\{0\}`$, $`X=\{\gamma\}`$, $`H_\gamma=\{0\}`$).

*E1.* The case $`X_0=\emptyset`$ is treated. $`H_x=(\Lambda-x)\cap W`$ is finite, $`|H_x|=|\Lambda\cap(x+W)|`$, $`x+H_x\subset\Lambda`$, and a subset of a set that is quasi-independent modulo $`W`$ has the same property. $`n(\bigcup H_x)\le\log|W|`$: the elements of $`C_W`$ are constant on the cosets of $`W^\perp`$, and there are $`|W|`$ of them; one point in each gives (0.1) even with the factor 1.

*E2.* Over $`𝔽_2`$ a relation with coefficients $`-1,0,1`$ is a linear relation, so the two notions agree. For $`\varepsilon>1`$ use $`\varepsilon=1`$. $`|X|\le\varepsilon\log|W|=\varepsilon\log2\cdot\dim W`$, so a set $`X`$ with the largest number of elements exists. If $`y\notin W+\mathrm{span}\,X`$, then $`X\cup\{y\}`$ is independent modulo $`W`$. For $`W=\{0\}`$ the corollary is correct, too (then $`X=\emptyset`$ by E1).

*E3.* Facts quoted: Sidon sets have (S), quasi-independent sets are Sidon sets, finite unions of Sidon sets are Sidon sets (Drury). They are in [N], Section 7 and Theorem B with $`r=1`$, and are used within their hypotheses. $`k_n=0`$ makes no difficulty: E1 is applied only where $`k_n\ge K\ge1`$, and $`\sup k_n\ge1`$ if $`\Lambda\ne\emptyset`$. $`E_n`$ is quasi-independent modulo $`W_n`$, because $`W_n\subset\Gamma_1`$. If $`k_n\ge K`$ and $`|W_n|>1`$, then $`|E_n|\le\frac1L\log|W_n|\le\frac c2\log|W_n|<c\log|W_n|\le|E_n|`$, a contradiction. If $`|W_n|=1`$, then $`k_n\le1`$, as $`E_n\ne\emptyset`$. In the converse direction a coset $`x+\Gamma_1`$, $`x\in E_n`$, contains no other elements of Λ than those of $`\Lambda\cap(x+W_n)`$, at most $`C_0k`$. So Λ is a union of at most $`C_0k`$ sets with at most one element in each coset, and these are quasi-independent.

*Example.* $`n\ge\log2^n`$, so $`c=1`$; $`C_0=1`$; E3 applies. It is enough that $`\sup k_n=\infty`$.

### 3.2 Attempts to break the statements

* *Sidon sets.* Let Λ be a Sidon set with constant $`S`$, let the elements of $`X`$ be distinct modulo $`\Gamma_1`$, $`|H_x|=k`$ and $`n(\bigcup H_x)\le L|X|`$. The part "Norm" of 5.3 alone gives $`\varepsilon_{xh}\in𝕋`$ with $`\|\sum_{x,h}\varepsilon_{xh}(x+h)\|_\infty\le\sqrt k\,A|X|`$, $`A=4(L+4)^{1/2}`$. Hence $`k|X|\le S\sqrt k\,A|X|`$ and $`k\le16S^2(L+4)`$. So for Sidon sets Theorem E holds with $`K=\lfloor16S^2(L+4)\rfloor+1`$, and no Sidon set (independent sets, finite unions, perturbations by elements of $`W`$, lacunary sets) can contradict Theorem E or Corollary E1.
* *Independent sets over $`𝔽_2`$.* If each of $`m`$ different cosets of $`W`$ contains $`k`$ elements $`\lambda_{i1},\dots,\lambda_{ik}`$ of an independent set, then the $`m(k-1)`$ elements $`\lambda_{i1}+\lambda_{ij}\in W`$ $`(j\ge2)`$ are independent. So $`m(k-1)\le\dim W`$, and E1 holds with every $`K\ge1+L/\log2`$. By the example in F3 this order of growth in $`L`$ is right.
* *Degenerate cases:* $`X=\emptyset`$, $`W=\{0\}`$, $`\Lambda=\emptyset`$, $`\Lambda\subset\{0\}`$, $`\Gamma_1=\Gamma`$ (then no nonempty $`X`$ exists), equal fibres, fibres that are subgroups or cosets. No contradiction.

### 3.3 Remarks 1 to 4

1: correct up to the wording in F6. 2: the exact statement is correct, the slogan is not (F3). 3: correct. (S) enters only through Lemma 0.1; $`c_*=1/(32A)=\frac1{128}(L+4)^{-1/2}`$; for $`\Phi=\emptyset`$ all numbers in the proof depend only on $`L,\delta_1,\delta_2`$. 4: correct.

### 3.4 The use of Corollary E1 in `NOTE-BOUNDED-EXPONENT.md`

| | Corollary E1 | Fact 2 and Section 5 of the other text |
|---|---|---|
| Λ | (S), Γ arbitrary | the same; used for Γ of bounded exponent |
| $`L`$ | every $`L\ge1`$ | the same; used with $`L=C+1`$, $`C\ge1`$ |
| $`K`$ | depends only on Λ and $`L`$ | the same number; $`K_*=K(\Lambda,C+1)`$ is chosen after $`C`$, then $`K_0=\max(1/\rho,K_*/c)`$ |
| subgroup | $`W`$ finite | $`V`$ finite, given by Theorem 3 there |
| $`X`$ | finite, quasi-independent modulo $`W`$ | $`x_1,\dots,x_m`$ distinct, quasi-independent modulo $`V`$, $`m\ge1`$ |
| elements counted | $`\lvert\Lambda\cap(x+W)\rvert\ge K`$ | all $`x_i`$: $`\lvert\Lambda\cap(x_i+V)\rvert\ge cK\ge K_*`$, as $`K>K_0`$ (here $`K`$ is the ratio of Section 5 there) |
| conclusion | at most $`\frac1L\log\lvert W\rvert`$ | $`m\le\frac1{C+1}\log\lvert V\rvert\le\frac C{C+1}m<m`$ |

Hypotheses, quantifiers and the definition of quasi-independence are the same, and nothing is circular: $`c,C`$ depend on the exponent and on $`\rho`$; $`\rho`$ depends on the exponent and on the δ of Fact 1; $`K_*`$ depends on Λ and $`C`$; $`K_0`$ comes last. It is also true that for vector spaces over $`𝔽_2`$ Theorem B and Corollary B1 of [FF] can be used instead. (Theorems 2 and 3 of that text were not checked by me.)

### 3.5 Credits and literature up to December 2026

*What is due to whom.*

* Property (S) and "Sidon sets have (S)": Pigno and Saeki 1973; the question: Pigno and Saeki 1975, Remark (1) on p. 91; see also Graham and McGehee 1979, Chapter 13, and [B], Section 6.
* Lemma 0.1: [B], Lemma 6 (there with a finite partition of Λ instead of a finite exceptional set).
* Test measures $`\prod(1+\varrho\,\gamma_j\otimes\varphi_j)`$, layered sets whose fibres are sets of letters and vary from letter to letter: [B], after Proposition 15 (F2).
* The arithmetical diameter, its linear growth on the finite subsets as a characterisation of Sidon sets, and a lower bound for sets with (S): [B], Definition 1, Theorem 1, Proposition 16 (F1).
* No sums of two large sets: for Sidon and Helson sets Salinger and Varopoulos 1969, Graham 1976 (F7); for sets with (S) [N], Corollary C.
* Truncated sums $`\psi(S_x)`$, average over $`t`$, choice of the coefficients by a finite set of points, polynomial approximation by Hahn–Banach: [N], as the note says.
* Corollary E1 for vector spaces over $`𝔽_2`$: `NOTE-FINITE-FORM.md`, Theorem B and Corollary B1 (30 December 2026), as the note says.

*Is Theorem E or Corollary E1 known in another form?* For general sets with (S) I found no earlier form. Known special cases: Sidon sets (3.2); fibres of letters of a fixed dissociate set (F2); vector spaces over $`𝔽_2`$. If `NOTE-BOUNDED-EXPONENT.md` is accepted, then for groups of bounded exponent every set with (S) is a Sidon set, and E1 becomes a special case of the estimate for Sidon sets; but the proof of that theorem uses E1. `NOTE-TILDE-PROBLEM.md`, Theorem 2 ($`|\Lambda\cap W|\le C(1+\log|W|)^2`$), is not comparable with E1.

*Read* (as text in the index of a search engine, if nothing else is said): [B], preprint IHES/M/85/11, February 1985, complete; the reviews Zbl 0583.43008 (G. Pisier, on the published version of [B]), Zbl 0565.43006 (S. Hartman, on Bourgain's paper of 1984) and Zbl 0625.43006 (on Bourgain's paper of 1987); Graham and McGehee, Chapter 13; Salinger 1970, Sections 1 to 3; S. V. Kislyakov, ESI preprint 711 (1999), Section 18; Pigno and Saeki 1973; L. T. Ramsey, Colloq. Math. 70 (1996), 103–132 (p. 108: it is not known whether the sets with $`A(E)=B_0(E)`$ form an $`F_\sigma`$ in $`2^\Gamma`$, as the Sidon sets do); Fournier and Pigno, Pacific J. Math. 105 (1983); K. E. Hare, Pacific J. Math. 131 (1988); Host, Méla and Parreau, Astérisque 135–136 (1986); I. D. Shkredov, arXiv:0712.1074 (nearest in spirit to Theorem 3.2: equations in subsets of sums of dissociate sets; a different statement).

*From 2026:* M. Lewko, arXiv:2606.06669v1, and Y. Yu, Zenodo 10.5281/zenodo.25136561 (12 December), on Sidon sets as finite unions of quasi-independent sets; M. Lupini, Zenodo 10.5281/zenodo.25598614 (24 December), on Bohr closures of Sidon sets; A. Uyar, Zenodo 10.5281/zenodo.25705883 (28 December), on $`A(E)=c_0(E)`$ or $`A(E)`$ analytic for $`E\subsetℤ`$; D. J. Altschuler and K. Tikhomirov, arXiv:2612.36542v1 (21 December), and L. Eriksson, Zenodo 10.5281/zenodo.25721255 (27 December, abstract only), on the number of functionals that norm a finite-dimensional space of finite cotype; A. T.-M. Lau and A. Ülger, arXiv:2606.30570v2; P. Ohrysko, arXiv:2609.12628 and arXiv:2611.21340; P. Ohrysko, T. Sanders and M. Wojciechowski, arXiv:2612.03824. None of them treats the property $`A(\Lambda)=B_0(\Lambda)`$ or contains a statement like E or E1. The results on finite cotype cannot be applied to a non-Sidon set Λ, because by [B], Theorem 2, $`C_\Lambda`$ has finite cotype only if Λ is a Sidon set. Automatic summaries of search engines claim that results of 2026 settle the question of Pigno and Saeki; none of the papers named there does.

### 3.6 Logic of the whole

| Result | uses |
|---|---|
| Lemma 0.1 | (S); Følner sets, weak* compactness |
| (0.2), (0.3), (0.4), remark after (0.1) | elementary |
| Lemma 2.1 | elementary |
| Lemma 2.2 | (F1), (0.4) |
| Lemma 3.1 | (F1), Lemma 2.2 (a), (c) |
| Theorem 3.2 | (F1), (F2), Lemma 3.1 |
| Lemma 4.1 | (F2), Lemma 2.2 (a), Lemma 3.1, Theorem 3.2 |
| Lemma 4.2 | Lemma 2.2 (a), Steps 1 and 2 of the proof of Lemma 4.1 |
| Lemma 4.3 | Lemma 0.1 with $`c=\frac1{33}`$, (0.2), Lemma 2.2 (b), Lemma 4.2 |
| Theorem E | Lemma 0.1 with $`c=c_*`$, (0.2), (0.3), Lemmas 2.1, 2.2 (b), 4.1, 4.3 |
| E1 | Theorem E, remark after (0.1) |
| E2 | E1 |
| E3 | E1; "Sidon sets have (S)", "quasi-independent sets are Sidon sets", Drury's theorem |

[N], [FF] and [B] are not used in the proofs of Theorem E, E1 and E2, as the note says.

*Order of the constants.* Theorem E: $`L\to A,c_*\to\delta,\Phi`$ (Lemma 0.1) $`\to m,\theta,d_0`$ (Lemma 4.1). Independently of this $`c=\frac1{33}\to`$ another pair $`\delta,\Phi\to k\to N_1`$ (Lemma 4.3). Then $`\theta_1,M\to d`$ by (5.1) $`\to d_1\to K=K_0(m,d_1)+|\Phi|`$. Only after that $`\Gamma_1,X,(H_x)`$ are given. Lemma 4.1: $`\delta\to r_0\to\eta_0\to P\to r_1\to m\to\eta\to\theta,d_0`$. Section 3.2: $`\eta\to\eta_1\to\theta_2\to\theta_3\to\theta,d_2`$. Section 3.3: $`\eta\to\eta'\to\eta''\to\theta,d_s`$. No number is used before it is chosen, and none depends on $`X`$, $`\Gamma_1`$ or the fibres. The last comparison is $`\frac1{16}>\frac1{24}`$. Unresolvable references: F4.

### 3.7 The proposed text for the sheet, sentence by sentence

| Sentence | Result |
|---|---|
| Γ, $`G`$, Λ | agrees |
| definition of quasi-independence modulo $`\Gamma_1`$ | agrees |
| definition of $`n(F)`$ | $`𝒩`$ finite and nonempty is missing; name the arithmetical diameter (F1, F5) |
| item 1 | Theorem E, same hypotheses and quantifiers |
| "The fibres $`H_x`$ are arbitrary …" | agrees |
| item 2 | Corollary E1; $`L`$ is not introduced (F5); empty for torsion-free Γ (F9) |
| Method, first sentence | imprecise (F5) |
| Method, second sentence | correct up to the change of sign (F5) |
| Method, third sentence | "densities of"; "large in comparison with their norms" (F5) |
| Method, fourth sentence | agrees (Lemma 0.1) |
| "Open here" | agrees with Remark 1 |

## 4. A second proof of Corollary E1 for vector spaces over $`𝔽_2`$

**Statement.** Let Γ be a vector space over $`𝔽_2`$, let $`\Lambda\subset\Gamma`$ have (S), and $`L\ge1`$. There is $`K`$ such that $`|\{x\in X:|\Lambda\cap(x+W)|\ge K\}|\le\frac1L\log|W|`$ for every finite subspace $`W`$ and every finite $`X\subset\Gamma`$ that is linearly independent modulo $`W`$.

*Conventions.* The elements of Γ are functions on $`G`$ with values $`\pm1`$. $`\sigma(B)`$ is the sum of the elements of the finite set $`B\subset\Gamma`$; as a function on $`G`$ it is the product of the $`b\in B`$. "Independent" means linearly independent; the elements of an independent set are independent random variables on $`G`$, uniformly distributed on $`\{1,-1\}`$. $`P_\delta`$ is the set of all probability measures ν on $`G`$ with $`|\hat\nu|\le\delta`$ on $`\Gamma\setminus\{0\}`$. Only Lemma 0.1 is taken from the note, for the single number $`c=\frac15(3L+4)^{-1/2}`$. It gives $`\delta\in(0,1)`$ and a finite $`\Phi\subset\Lambda`$ with
```math
\Bigl|\int p\,d\nu\Bigr|\le c\,\|p\|_\infty\qquad(\nu\in P_\delta,\ p\text{ with spectrum in }\Lambda\setminus\Phi).\qquad(1)
```

**A. The test measures.** Let $`H\subset\Gamma`$ be independent, $`|H|=d`$, $`\varepsilon_h=\pm1`$, $`S=d^{-1/2}\sum_{h\in H}\varepsilon_hh`$ and $`\alpha=d^{-1/2}`$. Since $`\varepsilon_hh=\pm1`$, we have $`e^{\mathrm iS}=\prod_h(\cos\alpha+\mathrm i\,\varepsilon_hh\sin\alpha)`$, and the imaginary part is
```math
\sin S=\sum_{B\subset H,\ |B|\text{ odd}}(-1)^{(|B|-1)/2}(\sin\alpha)^{|B|}(\cos\alpha)^{d-|B|}\Bigl(\prod_{h\in B}\varepsilon_h\Bigr)\sigma(B).\qquad(2)
```
So the coefficient of $`\sin S`$ at $`\sigma(B)`$ is at most $`d^{-|B|/2}`$ in modulus, and 0 if $`|B|`$ is even. The coefficient at $`h\in H`$ is $`\varepsilon_h\kappa_dd^{-1/2}`$ with $`\kappa_d=\sqrt d\sin\alpha(\cos\alpha)^{d-1}\ge\frac12`$ (for $`d=1`$ it is $`\sin1`$; for $`d\ge2`$ use $`\sqrt d\sin\alpha\ge1-\frac1{6d}`$ and $`(\cos\alpha)^{d-1}\ge(1-\frac1{2d})^{d-1}\ge e^{-1/2}`$).

Let $`W`$ be a subspace, $`X`$ finite and independent modulo $`W`$, $`H_x\subset W`$ independent with $`|H_x|=d`$ and $`\varepsilon_{xh}=\pm1`$ $`(x\in X,h\in H_x)`$, $`S_x=d^{-1/2}\sum_h\varepsilon_{xh}h`$. Put
```math
d\nu=\prod_{x\in X}\bigl(1+\tfrac12\,x\sin S_x\bigr)dg,\qquad p=\sum_{x\in X}\sum_{h\in H_x}\varepsilon_{xh}(x+h).
```
The density is positive. The $`\sigma(J)`$, $`J\subset X`$, are distinct modulo $`W`$, and the $`\sin S_x`$ have spectrum in $`W`$. So
```math
\hat\nu(\sigma(J)+T)=2^{-|J|}\int T\prod_{x\in J}\sin S_x\,dg\qquad(J\subset X,\ T\in W),\qquad(3)
```
and all other coefficients are 0. For $`J=\emptyset`$ we get $`\hat\nu(0)=1`$ and $`\hat\nu(T)=0`$ for $`T\in W\setminus\{0\}`$. For $`J=\{x\}`$, $`T=h`$ we get
```math
\int p\,d\nu=\sum_{x,h}\tfrac12\kappa_dd^{-1/2}=\tfrac12\kappa_d\sqrt d\,|X|\ge\tfrac14\sqrt d\,|X|.\qquad(4)
```
Let $`h_0`$ be an integer with $`2^{-h_0}\le\delta`$. By (2) and (3) the coefficients with $`|J|=1`$ are at most $`d^{-1/2}`$, and those with $`|J|\ge h_0`$ at most δ. So, if $`d\ge\delta^{-2}`$,
```math
\nu\in P_\delta\quad\text{if}\quad\Bigl|\int T\prod_{x\in J}\sin S_x\,dg\Bigr|\le\delta\ \text{ for all }T\in W,\ J\subset X,\ 2\le|J|< h_0.\qquad(5)
```

**B. Λ contains no sum of two large sets:** *there is $`N_1=N_1(\delta,|\Phi|)`$ such that Λ contains no $`A_1+A_2`$ with $`|A_1|,|A_2|\ge N_1`$.* Let $`r`$ be a power of 2, $`N_1=(1+|\Phi|)2^{2r}`$, and suppose that $`A_1+A_2\subset\Lambda`$ with $`|A_i|\ge N_1`$. Choose $`A_2'\subset A_2`$ with $`2^{2r}`$ elements and let $`A_1'=\{a\in A_1:(a+A_2')\cap\Phi=\emptyset\}`$. Every pair in $`\Phi\times A_2'`$ excludes at most one $`a`$, so $`|A_1'|\ge2^{2r}`$. A set with $`2^{2r}`$ elements spans a space of dimension at least $`2r`$. So there are independent $`c_1,\dots,c_r\in A_2'`$, and $`w_1,\dots,w_r\in A_1'`$ that are independent modulo $`V=\mathrm{span}\{c_1,\dots,c_r\}`$. Let $`(\theta_{jl})`$ be a matrix of order $`r`$ with entries $`\pm1`$ and orthogonal rows (Sylvester), and $`p=\sum_{j,l}\theta_{jl}(w_j+c_l)`$. The spectrum of $`p`$ is in $`\Lambda\setminus\Phi`$, and by the Cauchy–Schwarz inequality $`|p|\le\sum_j|\sum_l\theta_{jl}c_l|\le r^{1/2}(r\cdot r)^{1/2}=r^{3/2}`$. Let ν be the measure of A for $`X=\{w_j\}`$, $`W=V`$, $`H_{w_j}=\{c_1,\dots,c_r\}`$, $`\varepsilon=\theta`$, $`d=r`$. By (4) $`\int p\,d\nu\ge\frac14r^{3/2}`$. As $`c<\frac14`$, this contradicts (1) if $`\nu\in P_\delta`$. To verify this for large $`r`$ we use (5). Let $`J\ne\emptyset`$, $`h=|J|<h_0`$, $`T=\sigma(D)`$, $`D\subset\{c_1,\dots,c_r\}`$. With $`S_j=r^{-1/2}\sum_l\theta_{jl}c_l`$
```math
\prod_{j\in J}\sin S_j=(2\mathrm i)^{-h}\sum_{\tau\in\{1,-1\}^J}\Bigl(\prod_{j\in J}\tau_j\Bigr)\exp\Bigl(\mathrm i\,r^{-1/2}\sum_lm_lc_l\Bigr),\qquad m_l=\sum_{j\in J}\tau_j\theta_{jl},
```
$`|m_l|\le h`$ and $`\sum_lm_l^2=hr`$ by orthogonality. Because the $`c_l`$ are independent, the integral of $`T`$ times the exponential is $`\prod_{c_l\in D}\mathrm i\sin(m_lr^{-1/2})\prod_{c_l\notin D}\cos(m_lr^{-1/2})`$. If $`D\ne\emptyset`$, its modulus is at most $`hr^{-1/2}`$. If $`D=\emptyset`$, it is $`e^{-h/2}+O(h^3/r)`$ for *every* τ, since $`\log\cos t=-t^2/2+O(t^4)`$; and because $`\sum_\tau\prod_j\tau_j=0`$, the main terms cancel. So all these integrals are at most δ if $`r\ge r(\delta)`$. This proves B.

**C. Counting.** *For $`a\ge2`$, $`\eta\in(0,1)`$ there are $`\theta\in(0,1)`$ and $`d_0`$ with the following property. Let $`d\ge d_0`$, $`2\le s\le a`$, let $`H_1,\dots,H_s\subset\Gamma`$ be independent sets with $`d`$ elements and*
```math
|H_i\cap(z+H_j)|<\theta d\qquad(i\ne j,\ z\in\Gamma),\qquad(6)
```
*and let $`l_1,\dots,l_s\ge1`$, $`\sum l_i=a`$. Then for every $`T\in\Gamma`$ the number $`N`$ of families $`(B_i)`$ with $`B_i\subset H_i`$, $`|B_i|=l_i`$, $`\sum_i\sigma(B_i)=T`$ is at most $`\eta d^{a/2}`$.* Induction on $`s`$.

*$`s=2`$, $`l_1\ne l_2`$.* The smaller set determines the other one; $`N\le d^{(a-1)/2}`$.

*$`s=2`$, $`l_1=l_2=k`$.* Write $`H=H_1`$, $`H'=H_2`$ and suppose $`N>\eta d^k`$. Let Ω be the set of all $`h=(h_1,\dots,h_k)\in H^k`$ with different entries for which there is $`P\subset H'`$, $`|P|=k`$, with $`T+\sum h_i=\sigma(P)`$. This $`P=P(h)`$ is unique, Ω is invariant under permutations of the coordinates, and $`|\Omega|=k!\,N\ge\eta d^k`$.

(i) For $`g\in H'`$ at most $`k\,d^{k-1}`$ elements $`h\in\Omega`$ have $`g\in P(h)`$: there are $`\binom{d-1}{k-1}`$ sets $`P\ni g`$, and $`P`$ determines the set $`\{h_1,\dots,h_k\}`$.

(ii) For $`x,x'\in H`$ let $`\lambda(x,x')`$ be the proportion of the $`y\in H^{k-1}`$ with $`(x,y)\in\Omega`$ and $`(x',y)\in\Omega`$. For such $`y`$ we have $`x+x'=\sigma(P(x,y)\triangle P(x',y))`$. So the set $`D(x,x')=P(x,y)\triangle P(x',y)\subset H'`$ is the same for all these $`y`$; it has at most $`2k`$ elements. Put $`\beta=\frac\eta2(\frac\eta{2k})^k`$, $`\lambda_0=\frac\beta{4k}`$, and call $`(x,x')`$ *linked* if $`\lambda(x,x')\ge\lambda_0`$. If $`(x,x')`$ is linked and $`g\in D(x,x')`$, then for a proportion of at least $`\lambda_0`$ of the $`y`$ we have $`(x,y)\in\Omega`$, $`g\in P(x,y)`$ or $`(x',y)\in\Omega`$, $`g\in P(x',y)`$. So for random $`x,x'`$, independent and uniform in $`H`$, (i) gives
```math
ℙ\bigl((x,x')\text{ linked},\ g\in D(x,x')\bigr)\le\frac{2k}{\lambda_0d}\quad(g\in H'),\qquad(7)
```
and the sum of these probabilities over $`g`$ is at most $`2k`$.

(iii) Let $`h_1,\dots,h_k,h_1',\dots,h_k'`$ be independent and uniform in $`H`$, and let $`h^{(i)}`$ arise from $`h=(h_1,\dots,h_k)`$ when $`h_i`$ is replaced by $`h_i'`$. *The probability that $`h\in\Omega`$ and $`h^{(i)}\in\Omega`$ for all $`i`$ is at least β.* Indeed, for given $`h`$ the events $`h^{(i)}\in\Omega`$ are independent, with probabilities $`p_i(h)`$ say; $`p_i(h)`$ depends only on the coordinates other than $`h_i`$ and is the conditional probability of $`h\in\Omega`$ for given other coordinates. So $`ℙ(h\in\Omega,\,p_i(h)<\frac\eta{2k})\le\frac\eta{2k}`$ and $`ℙ(h\in\Omega,\,p_i(h)\ge\frac\eta{2k}\text{ for all }i)\ge\frac\eta2`$. Remove from this event the cases where some $`(h_i,h_i')`$ is not linked (probability at most $`k\lambda_0=\frac\beta4`$), where all of them are linked but $`D(h_i,h_i')\cap D(h_j,h_j')\ne\emptyset`$ for some $`i<j`$ (at most $`k^2\cdot\frac{2k}{\lambda_0d}\cdot2k`$ by (7) and independence), and where $`h_i=h_i'`$ for some $`i`$ (at most $`\frac kd`$). For large $`d`$ an event of probability at least $`\frac\beta2`$ remains. In it $`P(h^{(i)})=P(h)\triangle D_i`$ with $`D_i=D(h_i,h_i')\ne\emptyset`$. Both sets have $`k`$ elements, so exactly half of the elements of $`D_i`$ belong to $`P(h)`$. The $`k`$ sets $`D_i`$ are pairwise disjoint and $`|P(h)|=k`$. So each $`D_i`$ has exactly one element in $`P(h)`$, and $`|D_i|=2`$.

(iv) So for at least $`\frac\beta2d^2`$ pairs $`(x,x')\in H^2`$ we have $`x+x'=g+g'`$ with two different $`g,g'\in H'`$. By the Cauchy–Schwarz inequality there are, for large $`d`$, elements $`x'\ne x''`$ of $`H`$ and at least $`\frac{\beta^2}8d`$ elements $`x`$ such that $`(x,x')`$ and $`(x,x'')`$ are pairs of this kind. The set $`f=D(x,x')\triangle D(x,x'')`$ is determined by $`\sigma(f)=x'+x''`$, so it does not depend on $`x`$, and $`1\le|f|\le4`$. $`D(x,x')`$ meets $`f`$, since otherwise $`|D(x,x'')|=2+|f|>2`$. So there is one $`g\in f`$ which belongs to $`D(x,x')`$ for at least $`\frac{\beta^2}{32}d`$ of these $`x`$, and for them $`x\in(x'+g)+H'`$. This contradicts (6) if $`\theta\le\frac{\beta^2}{32}`$.

*$`s\ge3`$.* Let $`l_1`$ be the smallest of the $`l_i`$, so $`l_1\le\frac a3`$, and suppose $`N>\eta d^{a/2}`$. By the Cauchy–Schwarz inequality at least $`N^2d^{-l_1}-N\ge\frac12N^2d^{-l_1}\ge\frac12\eta^2d^{a-l_1}`$ pairs of *different* solutions $`(B_i),(B_i')`$ have $`B_1=B_1'`$, if $`d`$ is large (note $`Nd^{-l_1}\ge\eta d^{a/6}`$). Let $`E_i=B_i\triangle B_i'`$ $`(i\ge2)`$. Then $`\sum_{i\ge2}\sigma(E_i)=0`$, $`e_i=|E_i|`$ is even, $`e_i\le2l_i`$, and not all $`e_i`$ are 0. A given family $`(E_i)`$ comes from at most $`\prod_{i\ge2}2^{e_i}d^{\,l_i-e_i/2}`$ pairs ($`B_1`$ is determined by the other sets). There are at most $`(a+1)^{s-1}`$ vectors $`e`$. So for some $`e\ne0`$ there are at least $`\eta'd^{|e|/2}`$ families $`(E_i)`$ with $`\sum\sigma(E_i)=0`$, where $`\eta'\in(0,1)`$ depends only on $`a`$ and η. At least two of the $`e_i`$ are positive, because $`\sigma(E)\ne0`$ for a nonempty subset $`E`$ of an independent set, and at most $`s-1`$. This contradicts the assertion for fewer than $`s`$ sets, with $`\frac12\eta'`$ and $`|e|\le2a`$ in place of η and $`a`$, if θ is small and $`d`$ is large. This proves C.

**D. Small overlaps give $`\nu\in P_\delta`$ for all signs:** *there are $`\theta\in(0,1)`$ and $`d_0`$, depending only on δ, such that in the situation of A $`\nu\in P_\delta`$ for all choices of the signs $`\varepsilon_{xh}`$, if $`d\ge d_0`$ and $`|H_x\cap(z+H_{x'})|<\theta d`$ for all $`x\ne x'`$ and $`z\in\Gamma`$.* We use (5). Let $`2\le h=|J|<h_0`$. By (2) the integral in (5) is at most $`\sum d^{-\sum_x|B_x|/2}`$, where the sum is over all families of nonempty sets $`B_x\subset H_x`$ $`(x\in J)`$ with $`\sum\sigma(B_x)=T`$. Let $`q\ge1`$ be an integer.

*Families with $`|B_{x_0}|>q`$ for some $`x_0`$.* Let $`g_{x,t}=\prod_{b\in H_x}(1+td^{-1/2}b)=\sum_{B\subset H_x}t^{|B|}d^{-|B|/2}\sigma(B)`$ for $`t=1,2`$; this is nonnegative if $`d\ge4`$, and $`\|g_{x,t}\|_{L^h}\le(\cosh(htd^{-1/2}))^{d/h}\le e^{ht^2/2}`$. By Hölder's inequality these families contribute at most $`h\,2^{-q}\max_{x_0}\int T\,g_{x_0,2}\prod_{x\ne x_0}g_{x,1}\,dg\le h\,2^{-q}e^{2h+h^2/2}`$.

*Families with $`|B_x|\le q`$ for all $`x`$.* There are at most $`q^h`$ vectors $`(|B_x|)_{x\in J}`$, and by C each of them contributes at most η, if θ is small and $`d`$ is large.

Choose first $`q`$, then η, then θ and $`d_0`$. This proves D.

**E. The end of the proof.** Let $`N_1`$ be the number of B, θ and $`d_0`$ those of D, $`\theta_1=\theta^2/9`$ and $`M=N_1(2/\theta_1)^{N_1}`$. Choose $`d\ge d_0`$ with $`\theta d\ge2N_1`$ and $`2Md_1^2e^{-\theta d}\le1`$, where $`d_1=\lceil8d/\theta\rceil\le9d/\theta`$. Let $`K=2^{d_1}+|\Phi|`$. Suppose that the assertion is false for this $`K`$. Then there are a finite subspace $`W`$ and a set $`X`$, independent modulo $`W`$, with $`m=|X|\ge1`$, $`\log|W|<Lm`$ and $`|\Lambda\cap(x+W)|\ge K`$ for all $`x\in X`$.

For $`x\in X`$ the set $`((\Lambda\setminus\Phi)-x)\cap W`$ has at least $`2^{d_1}`$ elements, so it contains an independent set $`H_x^1`$ with $`d_1`$ elements. Call $`x\ne x'`$ partners if $`|H_x^1\cap(z+H^1_{x'})|\ge\theta d`$ for some $`z`$. *Every $`x_0`$ has fewer than $`M`$ partners.* Let $`x_1,\dots,x_l`$ be partners of $`x_0`$ and $`Q_i=H^1_{x_0}\cap(z_i+H^1_{x_i})`$, $`|Q_i|\ge\theta d\ge\theta_1d_1`$. Then $`z_i\in W`$. The proportion of the $`N_1`$-element subsets of $`H^1_{x_0}`$ that lie in $`Q_i`$ is at least $`((|Q_i|-N_1)/d_1)^{N_1}\ge(\theta_1/2)^{N_1}`$. So some $`Q`$ with $`N_1`$ elements lies in at least $`l(\theta_1/2)^{N_1}`$ of the $`Q_i`$. For these $`i`$ we have $`x_i+z_i+Q\subset\Lambda`$, and the $`x_i+z_i`$ are different, because the $`x_i`$ are different modulo $`W`$. By B $`l(\theta_1/2)^{N_1}<N_1`$, that is $`l<M`$.

Let $`H_x\subset H_x^1`$ be random subsets with $`d`$ elements, uniform and independent. For partners $`x,x'`$ and fixed $`z`$ and $`H_{x'}`$ the set $`R=H^1_x\cap(z+H_{x'})`$ has at most $`d`$ elements, and for $`j=\lceil\theta d\rceil`$ we get $`ℙ(|H_x\cap R|\ge j)\le\binom dj(\frac d{d_1})^j\le(\frac{ed}j\cdot\frac\theta8)^j\le(\frac e8)^j\le e^{-\theta d}`$. At most $`d_1^2`$ values of $`z`$ matter. There are at most $`\frac12Mm`$ pairs of partners. So the expected number of pairs with $`|H_x\cap(z+H_{x'})|\ge\theta d`$ for some $`z`$ is at most $`\frac12Mm\,d_1^2e^{-\theta d}\le\frac m4`$. Fix a choice with at most $`\frac m4`$ such pairs and omit one element of each of them. There remains $`X'\subset X`$ with $`m'=|X'|\ge\frac34m`$, and D applies to $`X'`$ and the $`H_x`$.

Finally let the signs $`\varepsilon_{xh}`$ be random. $`p=\sum_{x\in X'}\sum_{h\in H_x}\varepsilon_{xh}(x+h)`$ has its spectrum in the space $`W+\mathrm{span}X'`$ with $`|W|2^{m'}`$ elements; so its norm is the maximum of its modulus over $`|W|2^{m'}`$ points. At each point $`p`$ is a sum of $`dm'`$ independent random signs. By Hoeffding's inequality
```math
ℙ\bigl(\|p\|_\infty\ge\sqrt d\,m'(3L+4)^{1/2}\bigr)\le2|W|2^{m'}e^{-m'(3L+4)/2}\le2e^{-m'(\frac L6+2-\log2)}<1,
```
because $`\log|W|<Lm\le\frac43Lm'`$. Fix signs with $`\|p\|_\infty\le\sqrt d\,m'(3L+4)^{1/2}`$. By D $`\nu\in P_\delta`$, and the spectrum of $`p`$ is in $`\Lambda\setminus\Phi`$. So (4) and (1) give $`\frac14\sqrt d\,m'\le\int p\,d\nu\le\frac15\sqrt d\,m'`$, a contradiction. $`\square`$

*What is different from the note, and what is not.* The plan is that of the note. Different are $`\sin S_x`$ in place of $`\psi(S_x)`$, so that no polynomial approximation is needed; the direct computation in B; the bound by the $`g_{x,t}`$ in D; and the counting argument in C for two sets with equal numbers of slots. A disclosure: I had read `NOTE-FINITE-FORM.md` before. Its Section 4 proves this case of E1 with functions $`\frac12\sin(\cdot)`$, orthogonal matrices with entries $`\pm1`$, a Hölder estimate and the same reduction for three or more sets; so A, B, D and the case $`s\ge3`$ of C are close to it. Its proof for two sets uses a theorem of Erdős on hypergraphs and sunflowers; the argument (i) to (iv) is mine and different. After my proof was written I opened `AUDIT-FINITE-FORM-B.md` (public), which contains yet another proof for two sets over $`𝔽_2`$.

## 5. The most critical step: a second derivation for arbitrary Γ

The most critical step of the note is Section 3.2, the counting theorem for two sets with equal numbers of slots: there many solutions must be turned into a large overlap. The argument (i) to (iv) works for arbitrary Γ and gives a proof that is independent of the one in the note.

**Claim.** *$`T(2,2k,\eta)`$ holds, and $`m\ge4`$ is enough.* Let $`H,H'`$ be $`m`$-free, $`m\ge4`$, $`|H|=|H'|=d`$, let $`q'`$ be the type of $`H'`$, and suppose that (3.1) has more than $`\eta d^k`$ solutions. Let Ω be as in the note, $`|\Omega|\ge\eta_1d^k`$, $`\eta_1=\eta/k!`$. For functions $`n:H'\toℤ`$ we consider the classes modulo $`q'`$ (for $`q'=\infty`$ the functions themselves). By (F2) $`\langle n\rangle`$ depends only on the class. By (F1) and $`m\ge4`$

(U) two functions with values in $`\{-2,\dots,2\}`$ and the same $`\langle n\rangle`$ belong to the same class.

For $`h\in\Omega`$ let $`P(h)`$ be the class of $`\sum_jc_j'𝟏_{\{g_j\}}`$ for a solution of (3.1). By (U) it depends only on $`h`$. It is $`\not\equiv0`$ at exactly $`k`$ points, with values $`\pm1`$.

(i) For $`g\in H'`$ at most $`C_kd^{k-1}`$ elements $`h\in\Omega`$ have $`P(h)(g)\not\equiv0`$, $`C_k=k\cdot k!`$: at most $`kd^{k-1}`$ families $`(g_j)`$ contain $`g`$, and by Lemma 3.1 (ii) each belongs to at most $`k!`$ elements $`h`$.

(ii) If $`h,h'\in\Omega`$ differ only in the position $`i`$, where they have $`x`$ and $`x'`$, then $`x-x'=\langle D\rangle`$ with $`D=c_i(P(h')-P(h))`$. By (U) the class $`D=D(x,x')`$ depends only on $`x`$ and $`x'`$, and not on $`i`$ or the other coordinates. Its support has at most $`2k`$ points. Let $`\beta=\frac{\eta_1}2(\frac{\eta_1}{2k})^k`$, $`\lambda_0=\frac\beta{4k}`$, and call $`(x,x')`$ $`i`$-linked if for a proportion of at least $`\lambda_0`$ of the other coordinates both tuples are in Ω. As in (7), the probability that $`(x,x')`$ is $`i`$-linked and $`D(x,x')(g)\not\equiv0`$ is at most $`\frac{2C_k}{\lambda_0d}`$, and the sum over $`g`$ is at most $`2k`$.

(iii) With probability at least β we have $`h\in\Omega`$ and $`h^{(i)}\in\Omega`$ for all $`i`$, by the same computation. Put $`D_i=D(h_i,h_i')`$. We remove the cases where some $`(h_i,h_i')`$ is not $`i`$-linked (at most $`\frac\beta4`$); where all are linked but the supports of $`D_i`$ and $`D_j`$ meet for some $`i<j`$ (at most $`k^2\cdot\frac{2C_k}{\lambda_0d}\cdot2k`$); where $`h_i=h_i'`$ for some $`i`$ (at most $`\frac kd`$); and, this is new, where $`\mathrm{supp}\,D_i\subset\mathrm{supp}\,P(h)`$ for some $`i`$ (at most $`\frac{k5^k}d`$: for given $`h`$ there are at most $`5^k`$ such classes $`D_i`$, and each determines $`h_i'=h_i-\langle D_i\rangle`$). For large $`d`$ an event of probability at least $`\frac\beta2`$ remains. In it $`P(h^{(i)})=P(h)+c_iD_i`$ again has exactly $`k`$ points in its support. So the number of points of $`\mathrm{supp}\,D_i`$ outside $`\mathrm{supp}\,P(h)`$ is equal to the number of points of $`\mathrm{supp}\,P(h)`$ at which $`P(h)+c_iD_i\equiv0`$. The first number is at least 1. So every $`\mathrm{supp}\,D_i`$ meets $`\mathrm{supp}\,P(h)`$. These $`k`$ supports are pairwise disjoint and $`|\mathrm{supp}\,P(h)|=k`$, so each has exactly one point in $`\mathrm{supp}\,P(h)`$, and then exactly one point outside. At each of these two points one of the classes $`P(h)`$, $`P(h^{(i)})`$ is $`\equiv0`$ and the other one $`\pm1`$, so the values of $`D_i`$ there are $`\pm1`$.

(iv) So for at least $`\frac\beta2d^2`$ pairs $`(x,x')`$ the class $`D(x,x')`$ has exactly two points in its support, with values $`\pm1`$. As above there are $`x'\ne x''`$ with at least $`\frac{\beta^2}8d`$ common $`x`$, if $`d`$ is large. The class $`f=D(x,x')-D(x,x'')`$ has values in $`\{-2,\dots,2\}`$ and $`\langle f\rangle=x''-x'\ne0`$. By (U) it does not depend on $`x`$; it is not 0, its support has at most 4 points, and $`\mathrm{supp}\,D(x,x')`$ meets it (otherwise $`D(x,x'')`$ would have more than two points in its support). Fix the common point (at most 4 possibilities), the value of $`D(x,x')`$ there (2) and the value at the other point (2). For at least $`\frac{\beta^2}{128}d`$ elements $`x\in H`$ we get $`x\in z+eH'`$ with the same $`z\in\Gamma`$ and $`e=\pm1`$. Hence $`\mathrm{ov}(H,H')\ge\frac{\beta^2}{128}d`$. This proves $`T(2,2k,\eta)`$ with $`\theta=\beta^2/128`$. $`\square`$

The case of different numbers of slots (Section 3.1) and the reduction for $`s\ge3`$ sets (Section 3.3) were checked in the form given in the note; they are correct.

## 6. Numerical checks (evidence only, not a part of any proof)

The program is `numcheck.py` in the folder `checks/layered-sets-c/`.

* Formula (2) for $`d\le10`$: exact up to rounding errors of $`10^{-16}`$; $`\kappa_d\ge0.606`$ for $`d\le10^5`$.
* Lemma 2.2 (b) for a few independent elements of order 2, 3, 4, 5, by exact enumeration: $`\int\min(|S|,|S|^2)\ge0.706`$ (claimed $`\frac14`$), $`\int|S|^4\le2.28`$ (claimed 3).
* Theorem 3.2 for $`a=4`$ over $`𝔽_2`$ with a planted overlap $`t`$, $`d\le64`$: the number of solutions grows like $`2(t/d)^2d^2`$; it is small exactly if the overlap is small.
* The mechanism of E1 over $`𝔽_2`$ with 8 cosets and $`\dim W=16`$, for different, equal and nested fibres: the largest coefficient of ν outside 0 falls from 0.25 to 0.08 when $`d`$ grows from 2 to 15, while $`\int p\,d\nu/\|p\|_\infty`$ stays between 0.15 and 0.5.
* Independent sets over $`𝔽_2`$: 2375 random tests of $`m(k-1)\le\dim W`$, no violation.
* Constants of Section 5: $`5e^{-4}<0.092`$, $`e/8<1/e`$, $`c_*\cdot\frac43A=\frac1{24}<\frac1{16}`$.

## 7. Limits of this audit

* Not read, because not openly available to me: Pigno and Saeki, Math. Z. 141 (1975); Bourgain 1984 and 1987; the published version of [B]; Katznelson and Malliavin 1965; Salinger and Varopoulos 1969; Graham 1976. They are quoted from reviews, from the public notes of this collection, or from the papers named above.
* The archive page of the IHES asks for a proof of being human. I did not go around it and used the text in the index of a search engine; displayed formulas are partly garbled there. The Zenodo page of Eriksson's preprint was not accessible (error 403); I used the abstract in OpenAlex.
* Theorems 2 and 3 of `NOTE-BOUNDED-EXPONENT.md` are not a part of this report.
* I did not look for reports of other agents on these texts.
