# Scope notes for P010, P046, P358, P406 and P407

These five sheets leave something unspecified: the scalar field, two questions under one ID, a question that asks for a value, or a reference to a withdrawn paper. We went back to the original papers to pin down the precise open question in each case. Where a precise open question remains, a Lean 4 statement is linked. Each statement compiles with the Mathlib version used by [Left to Solve](https://lefttosolve.com/) and leaves one theorem open. We will propose those statements there.

| Sheet | Resolution | Lean statement |
| --- | --- | --- |
| P010 | One question, over complex scalars. The real version is equivalent. | [bourgain-p010.lean](https://github.com/artnoage/open-math-agents/blob/e7e68ec1977b5d70f97b0d7096c543da2ff6f3fe/drafts/bourgain/statements/bourgain-p010.lean) |
| P046 | Two separate questions | [tridisc multipliers](https://github.com/artnoage/open-math-agents/blob/e7e68ec1977b5d70f97b0d7096c543da2ff6f3fe/drafts/bourgain/statements/bourgain-p046-tridisc.lean), [threefold Riesz projection](https://github.com/artnoage/open-math-agents/blob/e7e68ec1977b5d70f97b0d7096c543da2ff6f3fe/drafts/bourgain/statements/bourgain-p046-riesz.lean) |
| P358 | Two separate questions. The density bound below 1/2 is essential. | [coalitions of size n/10](https://github.com/artnoage/open-math-agents/blob/e7e68ec1977b5d70f97b0d7096c543da2ff6f3fe/drafts/bourgain/statements/bourgain-p358-coalition.lean), [polynomial density](https://github.com/artnoage/open-math-agents/blob/e7e68ec1977b5d70f97b0d7096c543da2ff6f3fe/drafts/bourgain/statements/bourgain-p358-density.lean) |
| P406 | Precise, but later work appears to settle it. Not proposed. | none |
| P407 | A research direction with no specific target. Not proposed. | none |

## P010: complemented translation-invariant isomorphs of L¹

**Source.** Bourgain, Compositio Math. 43 (1981), [§3 (Remarks and Questions), item 4, p. 142](https://numdam.org/item/CM_1981__43_1_133_0.pdf#page=11), Problem 5.

**The question.** Let G be an uncountable compact abelian group with Haar measure. Let E be a translation-invariant subspace of L¹(G) that is isomorphic to L¹(G) as a Banach space. Is E complemented in L¹(G)?

**Scalars.** The paper does not name the field. We use complex scalars, which is the usual convention for compact abelian groups and characters. Rosenthal's memoir on translation-invariant subspaces (Memoirs AMS 63, 1966) uses them, as does the only later restatement of the problem ([Kalton and Pełczyński, Math. Ann. 309 (1997), §0](https://arxiv.org/abs/math/9610211)). The choice does not change the problem:

* For each group, the complex statement implies the real one. Complexify E, then take the real part of a complex projection.
* The real statement for all groups implies the complex statement for all groups. Embed complex L¹(G × 𝕋) in real L¹(G × 𝕋 × 𝕋) by F ↦ Re(e^{iθ}F). This embedding preserves translation invariance.

**An equivalent form.** On a compact group, a closed translation-invariant subspace is L¹_Λ(G) for a set Λ of characters. It is complemented exactly when Λ lies in the coset ring of the dual group. Necessity is due to Rosenthal (1966), via Cohen's idempotent theorem (see [Brannan, Forrest and Zwarich, p. 1](https://arxiv.org/abs/1602.04778)). Sufficiency follows from idempotent measures. Problem 5 therefore asks whether L¹_Λ(G) ≅ L¹(G) forces Λ into the coset ring.

**Status.** Kalton and Pełczyński answer the neighbouring Problem 6 negatively and leave Problem 5 open. We found no later solution.

## P046: two questions on p. 283

**Source.** Bourgain, *Some results on the bidisc algebra*, Astérisque 131 (1985), [p. 283](https://numdam.org/item/AST_1985__131__279_0.pdf#page=6): "Curiously, the characterization of ℓ¹-multipliers given in Cor. 4 seems unknown for the algebra A(D³). The validity of Prop. 3 for the 3-fold Riesz-projection is not settled."

These are independent questions, so we state them separately.

1. **Tridisc multipliers.** For nonnegative λ on ℕ³: is Σ λ(a)|f̂(a)| < ∞ for every f ∈ A(D³) exactly when λ ∈ ℓ²(ℕ³)? The direction from ℓ² follows from Cauchy–Schwarz and Parseval. The converse is open.
2. **Threefold Riesz projection.** Does Proposition 3, the inequality ‖K[a]‖_p ≤ C‖a‖₁^θ ‖K[a]‖_q^{1−θ} for 1 < p < q and 1/p = θ + (1−θ)/q, hold for K = R ⊗ R ⊗ R on 𝕋³? The Lean statement takes q < ∞ and trigonometric polynomials, which loses nothing.

**Status.** Kislyakov, Ann. Inst. Fourier 38 (1988), [p. 157](https://www.numdam.org/item/AIF_1988__38_2_147_0.pdf#page=12), states the case q = 2 for n ≥ 3 tori as open. We found no later solution of either question.

## P358: two questions in Bourgain–Kahn–Kalai

**Source.** [arXiv:1409.3033](https://arxiv.org/abs/1409.3033), p. 3 and Question 2.6 on p. 7. In the journal version (Theory of Computing 20 (2024)), these are p. 3 and Question 2.1 on p. 6.

1. **Coalitions of size n/10 (p. 3).** Is there β > 0 and a family of Boolean functions f_n with n^{−β} < E f_n ≤ 1/2 such that no coalition of size n/10 has influence bounded away from 0?
2. **Polynomial density (Question 2.1).** The question asks for the largest density t with no influential coalition of size (1/2 − δ)n. It asks for a value, not yes or no. The authors note that "t > n^{−β} (with β depending on α, δ) is possible" as far as they know. Our statement is that possibility: for all α > 0 and 0 < δ < 1/2 there is β > 0 such that, for large n, some f has n^{−β} < E f < 1/2 and every coalition of size at most (1/2 − δ)n has influence below α.

**The density bound is essential.** Both questions need E f below 1/2, as the source has t ∈ (0, 1/2). Without that bound, the constant function 1 answers both: every coalition has influence 0.

**Status.** The 2024 journal version still poses both questions. Recent work on Friedgut's conjecture (arXiv:2609.16401, arXiv:2610.03086) is about small coalitions, which is a different question.

## P406: Proposition 3 of Bourgain–Watt II with the perturbed phase

**Source.** [Bourgain–Watt II, arXiv:1709.04340v1](https://arxiv.org/abs/1709.04340v1): (3.25), p. 6, and the question in §8, p. 22. [Version 2](https://arxiv.org/abs/1709.04340v2) (16 July 2023) withdraws the paper because the proofs of Propositions 2, 3 and 1′ were incomplete. We found no corrected version, and the IMRN paper is Bourgain–Watt I. We cite v1 for the mathematics.

**The question.** It is precise: does (3.25) hold with the perturbed phase ω, under Proposition 3's hypothesis 1/η ≳ K ≥ L²? The condition η > 1/(KL) belongs to Proposition 1, not Proposition 3.

**Status: probably settled, not yet refereed.** Write Z = ηK².

* For Z ≥ L², the bound follows from Theorem 6.1 of [Cen, Gao, Zhang and Zhang, arXiv:2610.21730](https://arxiv.org/abs/2610.21730) by expanding the phase.
* For Z < L², it follows from Theorem 1 of an [AI-authored note on rStation](https://rstation.ai/problems/riemann_hypothesis/papers/172), marked "independent verification pending".

Neither source is refereed. We therefore did not propose P406 as an open problem. We suggest labelling it "possibly resolved, pending verification".

## P407: the regime η < 1/K

**Source.** Bourgain–Watt II v1, [§3, p. 4](https://arxiv.org/abs/1709.04340v1): "If η < 1/K, one expects clearly better bounds for (3.2) … This is why we did not pursue this direction here".

**Status: no precise target.** The remark names no inequality, gain, exponent or range of q, and choosing one would invent a new conjecture. One natural guess also fails: a uniform power saving over the three-variable estimate as ηK → 0. The family K = L², η = 2/(KL) shows this for every 4 < q ≤ 9/2, but the upper bound in that example relies on the same Cen–Gao–Zhang–Zhang preprint (Theorem 6.1). Xiyu Hu ([arXiv:2612.02554](https://arxiv.org/abs/2612.02554), pp. 29 and 34) uses the same four coordinates in a different regime. We did not propose P407.
