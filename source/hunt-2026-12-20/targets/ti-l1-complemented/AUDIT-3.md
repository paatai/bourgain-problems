# AUDIT-3 of the paper on P010 (translation invariant subspaces of L^1(G) isomorphic to L^1(G))

Auditor: AI worker (hostile audit, working alone), 22 December 2026.
Audited file: `papers/p010-translation-invariant-subspaces-isomorphic-l1.tex`, sha256 `3f228b4025529e6e1eb39d992fb511656ed4dcee7a4418a53a82053d444dcac8`, frozen copy `audit3/paper-frozen-1531.tex` (15:31 UTC).
**Final version of the paper: sha256 `4f9c12ce8cb1d097458c7b7724c727b9bcf42adfb03bd69249d4315e089c80e1`** (saved 16:30 UTC; PDF `0ebee5d4…`). Compared with `3f228b40…` at 16:32 UTC: byte for byte the audited file with Fixes 1, 2 and 3(a) and one changed passage in the Provenance ("This audit covered the first version of the proof and the final one. A second AI auditor checked the whole paper line by line and gave its verdict before it had opened the first audit. Both found no error."; this is right). Sections 2 to 6, all statements and the bibliography are unchanged, so the verdict VALID holds for this version too. It compiles without warnings to 9 pages, and the PDF in `papers/` has the same text.
Not opened before the first verdict: AUDIT.md, AUDIT-2.md, BLIND*.md, NOTE*.md, CHANGES-PAPER.md, and also CONSTRUCTOR*.md, LOG.md and the scripts and notes in audit/ and audit2/. From these folders I use only downloaded sources (refs/).
Numbers as printed: Theorems 1 to 3, Lemmas 4 to 6, Propositions 7 (criterion), 8 (sequence), 9 (second dual), Theorem 10 (GT implies quasi-Cohen), Remarks 11 to 14.

## Final verdict (16:19 UTC)

**VALID. No error and no gap; no change is required.** The comparison with the first audit and with the two blind reconstructions (Section 10) changed nothing in the first verdict below. The statements in the Provenance are right, but "a hint of one line" understates the help that the first reconstruction had (Fix 3(a)). Section 7 lists two small recommended changes (Fix 1 in the introduction, Fix 3(a) in the Provenance) and optional ones. None concerns a theorem or a proof. Fixes 1 to 4 together keep the paper at 9 pages.

## First verdict (16:03 UTC, before the earlier audits were opened)

**VALID. I found no error and no gap.** Every lemma, proposition and theorem was derived again line by line, in three readings, the last one from the printed PDF. Theorem 1 answers Bourgain's Problem 5 (p. 142) with yes for every compact abelian group; the form of the question on the sheet and in the paper is the original one, word for word.

- The end of the proof of Proposition 7 and the whole proof of Proposition 9 are correct. These two passages need no measurable choice, no weak* limit and no metrizability, and there is no step from finite pieces to an infinite set.
- The quoted theorems are used with their exact hypotheses. Theorem 1 depends only on textbook theorems and on what is proved in the paper; KP97 is needed only for (2)⇒(1) in Theorem 3.
- One small fix in the introduction (a remark on 1 < p < 2, "a set of positive integers") and one optional change of wording: Fixes 1 and 2 in Section 7. Neither concerns a proof.


## 1. Does it answer the question?

Yes, completely.

- Bourgain, Compositio Math. 43 (1981), p. 142 (page image read): "PROBLEM 5: Let G be an uncountable compact abelian group and E a translation invariant subspace of L^1(G), such that E is isomorphic to L^1(G). Must E be complemented?" The paper and the sheet quote this word for word.
- Theorem 1 says yes for every compact abelian group G. It needs no assumption on metrizability, connectedness or torsion. For compact G "uncountable" means the same as "infinite", and for finite G there is nothing to prove.
- "Subspace" needs no closedness assumption: a space isomorphic to L^1(G) is complete, so it is closed.
- "Isomorphic" is used only through two isomorphism invariants of L^1(G): it is a GT space, and it is complemented in its second dual. No bound for the isomorphism constant is needed, and none is claimed for the projection (Remark 14(3) shows that ||μ|| alone gives no bound).
- The scalars do not matter. For real scalars take the projection P onto E + iE and then f ↦ Re Pf for real f.
- Bourgain's Problem 6 (Pisier) is a different question. It was answered by Kalton and Pełczyński, and the paper does not claim it.


## 2. Step-by-step check

| No. | Statement | Result |
|---|---|---|
| 1 | Section 1: closed translation invariant subspaces are the spaces L^1_Λ(G); real scalars by complexification | OK |
| 2 | T is a compact semigroup with separately continuous product; φ(e_x) = μ^(x); gap (2.1) | OK |
| 3 | the equivalence relation is a congruence; S is compact, Hausdorff, with a base of clopen sets | OK |
| 4 | the algebra 𝒜, [E], translations, [B] | OK |
| 5 | (2.2) | OK |
| 6 | Lemma 4(a), (b) | OK |
| 7 | rank, Lemma 5(a), (b), (c) | OK |
| 8 | Lemma 6 | OK |
| 9 | (3.1) | OK |
| 10 | Proposition 7, choice of C, ρ(p+p) > α | OK |
| 11 | Proposition 7, end of the proof (p ∈ [B]) | OK |
| 12 | Proposition 8 | OK |
| 13 | Riesz products, P_a, (4.2) | OK |
| 14 | Theorem 2 | OK |
| 15 | Proposition 9 | OK |
| 16 | Theorem 10 | OK |
| 17 | Theorem 3 | OK, (2)⇒(1) depends on the quoted results of Kalton and Pełczyński |
| 18 | Theorem 1 | OK |
| 19 | Remarks 11 to 14 | OK |

### Details (second and third reading, every line derived again by hand)

**Section 1.** A subspace E isomorphic to L^1(G) is complete, hence closed, hence E = L^1_Λ(G). GT is defined here with all Hilbert spaces and in KP97 with ℓ^2; this is the same, because the 1-summing property is tested on finite sets: restrict to a separable subspace and compose with the orthogonal projection onto the closed span of its image.

**Semigroup.** T is weak* compact; for fixed g the maps h ↦ gh and h ↦ h̄ are weak* continuous. φ(h) = ∫ h̄ dμ takes values in the closed set {0} ∪ {|z| ≥ 1} on the characters, so also on T. The relation ~ is a congruence: with a net e_{y_i} → f, the value φ(e_x h e_{y_i}) is 0 for all large i or nonzero for all large i, by the gap. The sets that define ~ are clopen and saturated and separate classes, so S is compact and Hausdorff. (2.2): two values of φ on T with distance < 1 are both zero or both nonzero.

**Lemma 4.** (a) |h|^{2k} → 1_{|h|=1} in L^1(|μ|) by dominated convergence, then (2.2). (b) Zorn: for a chain of closed sets L_i with π(L_i) = K the sets L_i ∩ π^{-1}(s) are nonempty and compact, so the intersection still maps onto K. N is a supremum of weak* continuous functions, so it is lower semicontinuous, and by Baire (L is compact Hausdorff; no metrizability) it has a point of continuity. Then h_i → h in L^2(|μ|), and (2.2) makes π constant on a neighbourhood W. Minimality gives π(L∖W) = K∖{π(h)}, a closed set. OK.

**Lemma 5.** (a), (b), (c) follow as written. In (c) the first empty level is a successor by compactness.

**Lemma 6.** y_i + p has rank α and converges to p+p, which has rank α by assumption; so p = −y_i + (p+p) for all large i, and in the limit p = p + e. Then e + e = e, ρ(e) = α, p = y + e. V = {q : q+e = e} is the inverse image of the isolated point e of S^(α) under q ↦ q+e, a map into S^(α), so V is clopen. For q ∈ V with ρ(q) = α, the nets z_i + q and z_i + e both converge to e and are both equal to e for large i, so q = e. OK. No choice of y_i depends on countability.

**(3.1).** Both sides commute with Boolean operations, because [·] is an isomorphism of Boolean algebras. For a coset C the converse uses that [C] is open, that the sets [K] of different cosets are disjoint and closed. OK.

**Proposition 7.** The pairs (α, d) are well-ordered (ordinals times N, lexicographic). If ρ(p+p) = α, then C△H lies in 𝒞, and E△H is nonempty because B ∉ R(Γ); its pair is (α, d−1) or has a smaller first entry. So ρ(p+p) > α and p+p+q ∉ [E] for all q. For p' = p + k(p−p) = p + p + (−p + (k−1)(p−p)) this gives p' ∉ [B]△[C], p ∈ [B]△[C], and by (3.1) exactly one of p, p' is in [B], for every k ≥ 1.
*End of the proof.* If p ∉ [B], then all p + k(p−p), k ≥ 1, are in [B], so ∫ h̄ |h|^{2k} dμ = 0 for all k ≥ 1. The polynomial 1 − (1−t)^n has no constant term. The functions h̄(1 − (1−|h|^2)^n) are bounded by 1 and converge to h̄ everywhere, also where h = 0. So ∫ h̄ dμ = 0. There is no choice, no measurability question and no uniformity in this step: h is one fixed element of L^∞(|μ|). This is the only place where μ^ = 0 exactly on B is used.

**Proposition 8.** Q_0 = {(t+1)p − tp : t ≥ 1} = {p + t(p−p)}. In the induction the points q = sp − tp depend on s−t (finitely many values) and on a multiple of p−p (finitely many by Lemma 4(a)). Each map r ↦ x_ε + ηr + q sends p into Q_n. So one neighbourhood U ⊂ [B] of p works for all of them. p is no point ẏ, F_n is finite, S is Hausdorff and the points ẋ are dense, so x_{n+1} exists. (a) and (b) follow as written. Only a sequence of choices is needed, and Γ may be uncountable, connected or not (that is, torsion or torsion-free).

**Riesz products.** The expansion is formal in the variables, so elements with 2x_j = 0 make no difference. ∫R_a = 1 by (a); ||P_a||_1 ≤ (1/π)·2π = 2; the coefficient at x_j is 2·a_j/2; if σ(ε) = 1 and ε is no unit vector, then |ε| ≥ 3 and x_ε ∈ Λ by (b).

**Theorem 2.** If (i) fails, then Λ ∉ R(Γ) (easy direction only). (ii) follows from (4.2) and the functionals f ↦ f^(x_i). (i) and (ii) exclude each other, because L^1(G) is weakly sequentially complete for every G.

**Proposition 9.** F ∩ E** = E by Hahn–Banach, so τ is well defined; ||τ(z)|| ≤ (1 + 2||π||)(||z|| + δ) is right as written. For g ∈ E^⊥ and |θ_k| = 1 we have Σ θ_k ∫ u_k g = ⟨g, Σ_k θ_k Σ_{j∈I_k} Q(e_{x_j})⟩, so Σ_k |∫ u_k g| ≤ 2||g||_∞. The operator E^⊥ → ℓ^1 → ℓ^2 is 2-summing and extends to L^∞(G) by Pietsch's factorization. W*δ_k − u_k annihilates E^⊥, so it lies in E**. f_k = τ(W*δ_k) is the image of a weakly null sequence under one bounded operator ℓ^2 → L^1(G), so it is weakly null and equi-integrable (Dunford–Pettis). With |∫ f_k ψ_k| ≤ ∫_{|f_k|>M} |f_k| + M k^{−1/2} the limit is 0, but the value is 1. OK.
- *Choices:* the sets I_k and one extension W are chosen; nothing has to be measurable. *Weak\* limits:* none is used. *Uniformity:* one operator W serves for all k. *Finite to infinite:* the step uses the infinite sequence x_1, x_2, … of (ii) with the constant 2 for all n; the spaces ℓ_∞^n alone would not suffice for this proof, and the paper does not claim that (in Remark 13 it uses KP97 instead). *Metrizability:* not used, only L^1(G)* = L^∞(G).

**Theorem 10.** The closed graph theorem gives K. The estimate ||u||^2 ≤ ||Σ c_γ e_γ||_Y holds for all h with h^ = c on Λ. The convex hull of the classes of e_γ, γ ∈ Λ, stays outside the open ball of radius K^{−2}, and Hahn–Banach gives τ in the annihilator, that is, a measure with ∫ e_γ dτ = 0 for γ ∉ Λ and Re ∫ e_γ dτ ≥ 1 for γ ∈ Λ. For Λ = ∅ the statement is trivial. OK for all compact G.

**Theorem 3, Theorem 1.** As written. Theorem 1 uses (3)⇒(1), so it does not depend on the results quoted from KP97. (2)⇒(1) uses KP97, Theorem 3.1 (surjection from any 𝓛_1-space, no separability) and Corollary 4.4 (E contains ℓ_∞^n uniformly); both hypotheses hold.

**Remarks.** 11: φ(h) = 0 iff φ(h') = 0 follows in one direction from the end of the proof of Proposition 7 and in the other by taking the largest k where the value changes. 12: the function φ_ν vanishes exactly where φ_μ does not, by density and the gap; right. 13: right; the compactness argument works with an ultrafilter over the finite subgroups, because the size of the decompositions in CHZZ24 depends only on ||μ|| and k. 14(1): S = Z ∪ {n ± p} ∪ {e, 1+e}, ranks 0, 1, 2, p−p = e, p + k(p−p) = 1+e ∉ [B]. 14(2): right. 14(3): right, see Section 4.

**Two further examples** (by hand, p of rank 2): B = {3^i + 3^j : i < j} in Z, and B = {A : |A| = 2} in the group of finite subsets of N. Here the point of Proposition 7 is 2p with p = lim 3^j or p = lim {j}, and one can take x_j = 3^{2j} + 3^{2j+1} or x_j = {2j, 2j+1}. The case B = {A : |A| even, |A| ≠ 2} shows why the end of the proof of Proposition 7 is needed. Here 1_B is a uniform limit of Fourier transforms of measures, so everything before the end of the proof works with a gap in place of exact zeros; it gives a point p ∉ [B] with all p + k(p−p) ∈ [B]. And indeed this Λ is not quasi-Cohen (average over permutations, use the moments of a measure on [0,1] and Müntz's theorem).

### Assumptions on the group

- *Compact, abelian:* used throughout (Fourier transform on the discrete group Γ, finite Haar measure). *Metrizable:* never assumed. The quoted results that assume it (Or81, Exposé 6; LL01) are marked in the paper or replaced by Theorem 10. *Torsion-free, connected, countable:* never assumed. *Bohr compactification:* not used; the compact object is T ⊂ L^∞(|μ|).


## 3. Quoted theorems, compared with the sources (page images or text files)

| Place in the paper | Source | Result |
|---|---|---|
| Problem 5, p. 142; Dor's result, p. 133 | Bourgain 1981, page images | word for word; right |
| open in 1981, "Exposé 2, p. II.6" | Orsay 81-08, image of p. II.6: "Le problème invariant correspondant à 3.3 est ouvert." | right; the authors of Exposé 2 are Déchamps and Queffélec, as the paper says |
| Exposé 2, Théorème 3.3 | same page | right |
| Exposé 3, Théorème 2.3 (complemented iff in the coset ring, p = 1, compact G) | p. III.2 | right |
| Exposé 3, Exemple 6 (1 < p < 4/3) | p. III.6 | right |
| Exposé 6, Théorème IV.1 | pp. VI.13 to VI.15 | right: a GT space satisfies condition (iii) (multipliers into l^2), and (iii) gives (iv), which is "quasi-Cohen" for B = L^1_Λ |
| [LL01, p. 170], Theorem 2.1 | Colloq. Math. 89, text | right; Theorem 2.1(iii) applies with Y = L^2_Λ, Z = L^1_Λ |
| [HP78a, Proposition 5], Corollaire 1 | page images, pp. 9 and 12 of the exposé | right; Proposition 7 of the paper follows from Proposition 5 by η^(χ|χ|^{2k}) = η^(χ) and the last step of its proof |
| [HP78b], theorem on closed range, Section 2 with a proof of Cohen's theorem, Riesz products over a sequence that converges to χ | Ann. Inst. Fourier 28, Théorème 1, 2.5, Lemme 1 | right |
| [HMP86], p. 87 (estimate, notation), p. 88 (Lemme 2, Méla), p. 158 (Lemme 10), p. 163 (Corollaire) | page images | right |
| [CHZZ24, Theorem 2], p. 4 | arXiv:2409.10634 | right; "not k-affine connected" is by Remark 1 there exactly the configuration b_0, ..., b_k of Remark 13 |
| [Co21, p. 2] stable in G | arXiv:1902.07194v3, p. 2 | right (there the index set is any infinite linear order; for abelian groups this is the same) |
| [Sa20, Theorem 1.8] | arXiv:1810.10461v5 | right |
| [Zi06, Theorem 1] | arXiv:math/0608433v1 ("part of the folklore") | right |
| [KP97], pp. 1, 10 to 12, Proposition 2.2, Theorem 3.1, Corollaries 4.4 and 5.1 | arXiv version | right |
| "open", [Qu89, p. IV.44], Théorème 2 | Orsay 89-02, image of p. IV.44: "Rappelons que le cas p = 1 est ouvert dans le théorème 2 ..." | right; but the proof there takes F ⊂ {1, 2, ...} (see fix 1) |
| [Ki99, Theorem 19], contents of the survey | ESI preprint 711 (downloaded, audit3/refs/) | right; (ii) => (iii) => (i) there is the proof of Theorem 10; the survey has Cohen's theorem, Theorem 15 (Kalton, Pełczyński), quasi-Cohen sets, and no mention of Problem 5 |
| bibliographic data | Crossref: Do75 (vol. 102, no. 3, first page 463), Ru62, LL01, HP78b, KwP80, KP97, Co21, Sa20; title pages: CHZZ24, Or81, Qu89, HP78a, HMP86 | right |


## 4. Computations (scripts and output in audit3/checks/; one core, each run under 3 seconds)

*c1_riesz.py*
- B = 2Z ∪ {3^j : j ≥ 1}, x_j = 3^j, n ≤ 9, all vectors ε: (a) and (b) of Proposition 8 hold.
- P_a by FFT for n ≤ 7 and random complex a with |a_j| ≤ 1: the coefficient at 3^j is a_j (error < 1e-12), all other coefficients on B are 0 (< 1e-12), and the largest norm found is 1.77 (bound in the paper: 2).
- Remark 14(3), a = (1, ..., 1), n ≤ 7: the other coefficients lie in [0, 1/4]; ||g||_4^4 = 2n^2 − n; ||g||_1 ≥ sqrt(n/2).
- Remark 13, k ≤ 8: ||R_t||_1 = 1, the coefficients at b_0 and b_i are 1 and t_i, and only sums with |J| odd occur.

*c2_rank2.py* (examples in which the point of Proposition 7 has rank 2)
- B = {3^i + 3^j : i < j}, x_j = 3^{2j} + 3^{2j+1}, n ≤ 8, all vectors ε: (a) and (b) of Proposition 8 hold.
- Γ = F_2^m, m = 2n ≤ 8, B = {A : |A| = 2}: the measure 8(ρ − δ_0/4), where ρ^(A) = 2^{−|A|}, satisfies (1.1). The quotient norm in (1.2) was computed exactly by linear programming for x_j = {2j, 2j+1} and several real a: it is max|a_j| each time (claimed: between max|a_j| and 2 max|a_j|).

*Compilation:* the frozen file compiles without errors, undefined references or overfull boxes, 9 pages; the text of the PDF in papers/ is identical with the text of my PDF.


## 5. Credit paragraphs and novelty

- The criterion (Proposition 7) is credited to Host and Parreau in the abstract, in the title of the proposition, in the introduction and in Remark 11. This is right and necessary: HP78a, Proposition 5, and HMP86, Lemme 10, p. 158, contain it. The claim "as far as we know, new" is made only for the proof by ranks.
- The argument with c_0 is credited to Kalton and Pełczyński, and the proof of Proposition 9 to Kwapień (KP97, pp. 10 to 12). I compared the two texts: the map τ, the 2-summing extension and the weakly null sequence are Kwapień's; the averages over the blocks I_k replace his convex combinations. "A simple form of an argument of Kwapień" is right.
- Theorem 10 is credited to Kwapień–Pełczyński and Lust-Piquard; right.
- The case of exponent 2 is credited to CHZZ24 in the introduction and in Remark 13; right, and important, because for the Cantor group Theorem 1 follows from known results.
- "Problem 5 is not mentioned in these papers, and they contain no statement about c_0 and L^1(G)/L^1_Λ(G)": the texts of HP78a, HP78b, HMP86, Me80 and CHZZ24 contain neither "Bourgain" nor "c_0" in this sense. HMP86, Chapitre III, Section 5 (pp. 111 to 115) treats quasi-Cohen sets and invariant subspaces of C(G), and leaves another question open.
- LL01, Section 4, treats quotients L^1(G)/L^1_Λ(G) that embed in an L^1 space (Theorem 4.1, Corollary 4.3: then Γ∖Λ is quasi-Cohen). It does not mention c_0 or Problem 5, so it does not anticipate Theorem 2.
- Search on 22 December 2026 (arXiv by keywords, web search, papers that cite Bourgain 1981, KwP80 and HP78b in OpenAlex): I found no earlier answer to Problem 5 and no earlier form of Theorem 2 or Theorem 3. The survey of Martínez-Abejón, Odell and Popov, "Some open problems on the classical function space L_1", Mat. Stud. 24 (2005), 173–191, recalls Bourgain's Problem 6 and its answer, but not Problem 5. MathSciNet was not available to me either.
- Consistency with two recent preprints: Speckhofer (arXiv:2609.16735) shows that the span of infinitely many Haar levels with infinite complement is not isomorphic to L^1, and Dilworth, Kutzarova, Ostrovskii and Speckhofer (arXiv:2609.31542) show that the quotient of L^1 by it has cotype 2. For the corresponding Λ = {A : max A ∈ S} this agrees with Theorems 1 and 2: Λ is not stable (take x_i = {s_i} and y_j = {t_j} with s_i ∈ S, t_j ∉ S and t_1 < s_1 < t_2 < s_2 < ...; then max(x_i △ y_j) ∈ S if and only if j ≤ i), so it is not quasi-Cohen and not in the coset ring, and the quotient contains no c_0.
- Provenance: compared with the files after the first verdict; right, one wording should be changed (Section 10, Fix 3(a)).

## 6. The problem sheet

`problems/p010-translation-invariant-l1-isomorphs-complemented/problem.tex`, sha256 `d63a8920bb8d216d5bfe2c49469515a0d36ffc3f1cb4c4f301498b821c21c8e9`. The quotation of Problem 5 is right. Theorems 1, 2 and 3 are stated there exactly as in the paper. The idea of the proof, the paragraph on known results, the restriction to complex scalars, the number of pages (9), the title and the reference to Remark 13 agree with the paper. "What stays open" is right: no explicit bound for the norm of the projection is proved.

I also compared the partial results that are only on the sheet with their sources: HMP86, pp. 86–87 (Théorème 2 with Remarque 1.4.1; "in this case the result is due to Glicksberg" is right) and pp. 115–116; Godefroy–Kalton–Li, Theorem II.3 (Dor's theorem with the constant √2, for L^1[0,1], by another argument); Lefèvre–Matheron–Ramaré, Theorem (2); Speckhofer, Theorem 1.1, Corollary 3.4 and his statement on the use of ChatGPT and Lean. All are quoted correctly. No change needed.

## 7. Fixes

No fix concerns a theorem or a proof.

**Fix 1 (small, recommended).** Section 1, paragraph "For 1 < p < 2 the answer to the corresponding question is no".

OLD: `One takes for $E$ the union of $\{n\in\Z:n\le0\}$ and a set that is $\Lambda(s)$ but not $\Lambda(q)$, where $\frac1p+\frac1q=1$ and $2<s<q$.`

NEW: `One takes for $E$ the union of $\{n\in\Z:n\le0\}$ and a set of positive integers that is $\Lambda(s)$ but not $\Lambda(q)$, where $\frac1p+\frac1q=1$ and $2<s<q$.`

Reason: for a set contained in {n ≤ 0} the union is {n ≤ 0}, and this space is complemented. Queffélec writes "soit F un vrai Λ(s) avec F ⊂ N* = {1, 2, ...}" (Qu89, p. IV.44, read twice). The remark is not used in any proof.

**Fix 2 (optional).** Section 1, "How close known results come".

OLD: `If one quotes it, then the proof of Theorem~\ref{thm:dich} consists of Section~\ref{sec:riesz}.`

NEW: `If one quotes it, then the proof of Theorem~\ref{thm:dich} consists of Section~\ref{sec:riesz} and the part of Section~\ref{sec:semigroup} up to Lemma~\ref{lem:basic}(a).`

Reason: Section 4 uses S, the gap (2.1) and Lemma 4(a).

**Fix 3 (Provenance; (a) recommended, (b) to (d) optional).** Four places.

(a) OLD: `one with a hint of one line and one without a hint, gave complete proofs`

NEW: `one with a one-sentence outline of the proof and one without a hint, gave complete proofs`

Reason: the hint in BLIND-2.md is headed "HINT (one line)", but it is a sentence of 73 words that names the main steps of the proof (uniform limit, weakly almost periodic function, orbit closure as a compact semigroup, Cantor–Bendixson rank, correction by a set of the coset ring, Riesz products). "A hint of one line" says too little about the help. The other reconstruction had no hint; this is right.

(b) OLD: `gave complete proofs of Theorems~\ref{thm:main} and~\ref{thm:dich}. Then the text was simplified.`

NEW: `gave complete proofs of Theorems~\ref{thm:main} and~\ref{thm:dich} (quoting Theorem~\ref{thm:lp} and \cite[Proposition~2.2]{KP97}). Then the text was simplified.`

Reason: the task of the reconstructions contained these two results as published facts. So Theorem 10 and Proposition 9 were not reconstructed.

(c) OLD: `The use of the semigroup $T$ and the proof of Proposition~\ref{prop:seq}, which work for all $\Gamma$ and not only for countable $\Gamma$, are taken from the second one.`

NEW: `The use of the semigroup $T$ and the proof of Proposition~\ref{prop:seq}, which work for all $\Gamma$ and not only for countable $\Gamma$, and the proof with idempotents in Remark~\ref{rem:hp} are taken from the second one.`

Reason: Remark 11 says "There is also a proof with idempotents" and gives no source. It is Section 4 of BLIND-2B.md.

(d) OLD: `This audit covered the first version of the proof and the present text, and it found no error. The two passages that it had proposed were also checked by other AI agents.`

NEW: `This audit and an independent second audit by another AI agent found no error in the present text.`

Reason: the second audit covers the whole text with these two passages. The old text stays right without this change.

**Fix 4 (optional; proposed by the first auditor, I agree).** Remark 12. The old words can be read in two ways.

OLD: `we do not claim that this one is simpler.`

NEW: `we do not claim that ours is simpler.`

**Fix 5 (optional; literature; item N8 of the first audit, with exact wording).** Section 1, "What was known". Two partial results are on the sheet and not in the paper. This change makes 10 pages.

OLD: `So a counterexample to Problem~5 would need a quasi-Cohen set outside the coset ring.`

NEW: `So a counterexample to Problem~5 would need a quasi-Cohen set outside the coset ring. For some special sets $\Lambda$ it was known that $L^1_\Lambda(G)$ is not isomorphic to $L^1(G)$: for the set of all primes in $\Z$ \cite{LMR14}, and, in a recent preprint, for sets $\Lambda$ such that $L^1_\Lambda(G)$ is the span of infinitely many levels of the Haar system and infinitely many levels are left out \cite{Sp26}.`

New items in the bibliography:

`\bibitem[LMR14]{LMR14} P.~Lef\`evre, E.~Matheron and O.~Ramar\'e, \emph{A remark on the geometry of spaces of functions with prime frequencies}, Acta Math. Hungar. \textbf{143} (2014), 75--80.`

`\bibitem[Sp26]{Sp26} T.~Speckhofer, \emph{Subspaces of $L^1$ spanned by the even and odd levels of the Haar system}, arXiv:2609.16735 (2026).`

**The sheet** (goes with Fix 3(a) and (d)).

OLD: `Two other AI agents, one with a hint of one line and one without a hint, gave complete proofs of Theorems 1 and 2. A hostile audit by a further AI agent found no error.`

NEW: `Two other AI agents, one with a one-sentence outline of the proof and one without a hint, gave complete proofs of Theorems 1 and 2. Two hostile audits by two further AI agents, made independently of each other, found no error.`

**Test.** I applied the fixes to a copy outside the repository and compiled it: Fix 1 alone, and Fixes 1 to 4 together, give 9 pages without warnings, and so do Fixes 1 and 3(a) alone; with Fix 5 there are 10 pages. The sheet with the new sentence has 5 pages, as before. The page is full, so other wordings of Fix 3 easily give a tenth page. A diff of Fixes 1 to 4 against the version `3f228b40…` is in `audit3/fixes-1-to-4.diff`.

## 8. Not checked

- The originals of Do75, KwP80 and Ru62 (the paper says that it cites them after other sources); MathSciNet; the last page (474) of Do75.
- The published versions of Ki99, CHZZ24, Co21, Sa20 and KP97 (I read the arXiv or preprint versions, which the paper names as cited versions). For KP97 the first auditor compared Proposition 2.2 with the journal: same number and statement.
- Textbook theorems were used without proof: Grothendieck, Pietsch, Dunford–Pettis, Wendel, Baire, weak sequential completeness of L^1, Drury's theorem.
- The proof of the structure theorem in CHZZ24 (only its statement is used, and only in Remark 13).
- The theorems that KP97 quotes for its Corollary 4.4 (Enflo–Lindenstrauss–Pisier, Dvoretzky, Pisier on K-convexity, Maurey–Pisier, Maurey's extension theorem). They matter only for (2)⇒(1) in Theorem 3, not for Theorem 1.
- On the sheet: the page numbers of the paper of Godefroy, Kalton and Li (Crossref gives only volume 49, 2000), and the Lean formalization of Speckhofer's results.
- BYPRODUCTS-2.md and Section 12.9 of AUDIT-2.md (not part of the paper).

## 9. Log (22 December 2026, UTC)

- 15:31 frozen copy. 15:31 to 15:47 first reading of all proofs; sources compared (page images of Bourgain 1981, Orsay 81-08 and 89-02, HP78a, HMP86; texts of the others).
- 15:48 to 16:03 computations c1 and c2, second reading, literature search, the sources that only the sheet quotes, third reading from the printed PDF (all 9 pages).
- 16:03 first verdict written and sent. AUDIT.md, AUDIT-2.md, BLIND*.md, NOTE*.md and CHANGES-PAPER.md had not been opened until then (copy of this state: `audit3/AUDIT-3-first-verdict.md`).
- 16:04 to 16:19 the earlier audit, the change log, the notes and both reconstructions read; fourth reading of the paper; KP97, Section 3 and Section 4 up to Corollary 4.4, read again; fixes tested on a copy; fifth reading of Sections 1 to 6 of the paper; this report completed.
- 16:27 to 16:32 the final version `4f9c12ce…` compared with `3f228b40…` and compiled. While I waited for it, I derived the proofs of the audited text once more, with the same result.

## 10. Comparison with the earlier audit and the reconstructions (after the first verdict)

Read: AUDIT-2.md, CHANGES-PAPER.md, NOTE-2.md, BLIND-2.md and BLIND-2B.md (all proofs), NOTE.md and AUDIT.md in part (they are about an older text with partial results, not about this proof).

- **No contradiction.** AUDIT-2.md gives VALID for the same file (sha256 `3f228b40…`). It names no error that I missed. My Fixes 1 and 2 are not in it.
- **Fourth and fifth reading.** After the first verdict I read the frozen text twice more and derived every step again. Same result.
- **The two passages that the first auditor had proposed himself** (end of the proof of Proposition 7, proof of Proposition 9) needed another reader. I checked them before I knew where they came from: correct.
- **BLIND-2.md, checked line by line:** a complete proof of Theorem 2, first for countable Γ, then for all Γ (Lemma 12 there), and of Theorem 1. In place of the constant 2 in (1.2) it has 2‖κ‖, which depends on Λ. For Theorem 1 it quotes Theorem 10 and Proposition 2.2 of KP97, which were given in the task as published facts.
- **BLIND-2B.md, checked line by line:** a complete proof of Theorem 2 for all Γ with the constant 2, and of Theorem 1 with the same two quoted facts. Section 4 there (idempotents of T, the groups {h ∈ T : |h| = r}) is the proof that Remark 11 announces with "There is also a proof with idempotents that stays in T and uses no ranks". The paper gives no source for this sentence, so I checked the proof completely: it is correct, and the sentence is true.
- **Provenance, sentence by sentence:** right, with one wording that says too little ("a hint of one line", Fix 3(a)). Lemma 6 = Lemmas 7 and 8 of BLIND-2.md. Choice of C = Lemma 9 there. Use of T and proof of Proposition 8 = Section 2 and Proposition 2(b) of BLIND-2B.md. End of the proof of Proposition 7 = AUDIT-2.md, 6.2, and with another argument Lemma 1 of BLIND-2B.md. Proposition 9 = AUDIT-2.md, Section 4. "It found no error": AUDIT-2.md found missing credit and wording points, all of them are in the present text. Fix 3 makes these sentences more exact.
- **KP97 for (2)⇒(1) of Theorem 3:** I read the proofs of Proposition 3.3, Theorem 3.1, Lemma 4.1, Theorem 4.1 and Corollary 4.4. They are correct relative to the theorems that they quote. In the last line of the proof of Corollary 4.4, "Lemma 4.2" must be "Lemma 4.1" (also noted by the first auditor). This has no consequence for the paper.
- **Bibliography:** volumes, years and pages of Co21, Do75, HP78b, KP97, Ki99, KwP80, LL01, Me80, Ru62 and Sa20 compared with Crossref, and those of Bo81 with the title page in Numdam: all agree.
