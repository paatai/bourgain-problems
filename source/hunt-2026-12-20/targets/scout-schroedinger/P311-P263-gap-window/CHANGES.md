# P311/P263: changes and additions to CONSTRUCTOR.md

CONSTRUCTOR.md is frozen since 22 December 2026, 13:08 UTC (sha256 434ecc04f1cd6b8db62f92b8ea2859e3ada9132913d8aa999200bdf2bcb8fc29). This file contains everything that came later. AI-generated text.

## 1. Addition (13:25 UTC): all frequencies, with a logarithmic loss

**Corollary A'.** Let 0 < τ < 1 and m = ⌈8/τ⌉ + 3. There is λ_0(τ) > 0 such that for all 0 < λ < λ_0, all real E, all N_2 ≥ λ^{-m} and all f with spectrum in λ^{-m} ≤ |n| ≤ N_2:

  ‖f − ρ_{g_+}f‖ + ‖f − ρ_{g_-}f‖ ≥ λ^τ (log N_2)^{-5} ‖f‖.

So for each fixed small λ there is a lower bound for all frequencies above λ^{-m}, with a loss that depends only on the logarithm of the largest frequency. The constant λ^τ and the cut-off λ^{-m} do not depend on N_2.

*Proof.* Notation of Section 5 of CONSTRUCTOR.md; s = 2λ, A = log 5/log(3/2) < 3.97. Let f_l = χ_l(D)f. If f_l ≠ 0, then λ^{-m}/4 ≤ 2^l ≤ N_2; for small λ this holds for at most 2 log N_2 numbers l ≥ 0. Put d_l = 2^{-l-1}, and let w_{l,X}, w_{l,Y} be the words of the paragraph "One scale" for N = 2^l: ‖w_{l,Z} − exp(d_l Z)‖ ≤ d_l^{3/2} ≤ c_2 d_l and |w_{l,Z}| ≤ W := C s^{-τ/2}(log N_2)^A. By Lemma 2, c_1‖f_l‖² ≤ Σ_Z ‖f_l − ρ_{w_{l,Z}} f_l‖².

We have w_{l,Z} = exp(M) with M in sl_2(R), ‖M‖ ≤ 3d_l. Lemma 3 holds for ρ_{exp(M)} with ‖M‖ instead of s, with the same proof, because the vector field of exp(tM) is a trigonometric polynomial with frequencies 0, ±2 and coefficients O(‖M‖). In particular ‖[ρ_{w_{l,Z}}, χ_l(D)]f‖ ≤ C d_l ‖f‖. (No condition on the spectrum of f is needed here.) Since f_l − ρ_w f_l = χ_l(D)(f − ρ_w f) − [ρ_w, χ_l(D)]f, we get

  c_1‖f_l‖² ≤ 2 Σ_Z ‖f − ρ_{w_{l,Z}} f‖² + C d_l²‖f‖² ≤ 4W² D(f)² + C d_l²‖f‖².

Sum over l. As Σ_l ‖f_l‖² = ‖f‖² and Σ_l d_l² ≤ Cλ^{2m}, we get (c_1 − Cλ^{2m})‖f‖² ≤ 8 (log N_2) W² D(f)², so D(f) ≥ c s^{τ/2} (log N_2)^{-A-1/2} ‖f‖ for small λ. Here A + 1/2 < 5. With (5.1) the claim follows for small λ. ∎

*Remark.* This contains the first part of Theorem A: for N_2 = exp(λ^{-a}) with a = τ/16 the bound D(f) ≥ c s^{τ/2} λ^{4.47a}‖f‖ is ≥ 2λ^τ‖f‖ for small λ. The reason for the better result is that every dyadic block is compared with its own words, which are so close to 1 that they almost commute with the projection to the block. In CONSTRUCTOR.md the blocks are compared with u and v themselves, and this costs Cλ² for the commutators.

## 2. Places that deserve the most care in an audit

- Proposition 1, Step 3: the choice of the odd number k and the use of Step 2 with k + 1 for the direction H; this fixes ρ_0 = 4/τ_1 and so the exponent m = 8/τ + 3.
- Lemma 2 (iii): the vector-valued commutator estimate Σ_j‖[χ_j, B]f‖² ≤ CN^{-1}‖f‖².
- Section 6: the comparison (6.1) of P_1 with the unitary average Q costs O(λ) in each step, and so the gain λ^{2τ/3} must beat λ; and Lemma 4 uses the gap for ρ_{k_E}G, not for G.
- Theorem D(b): the parameters N, R, L and the counting (7.2). Theorem D(a): the order of the choices (first ε, then the finite set A, then λ → 0).
- Lemma 7(d) was changed at 13:05 UTC (continuation of the identity around the pole of the Möbius map in the complex plane).

## 3. Corrections after the audit (22 December 2026, 14:53 UTC)

AUDIT.md is final since 14:33 UTC: VALID WITH MINOR FIXES for Theorems A to D, A', E and F; no gap and no error in any proof. I accept all fixes M1 to M11 (Sections 7 and 15 there). CONSTRUCTOR.md, CONSTRUCTOR-2 and CONSTRUCTOR-3 are frozen; please read them together with M1 to M6 and M8 to M11. The paper (version 3, PAPER-VERSION.txt) and SHEET-TEXT.md (fifth version) contain the corresponding corrections in the form of the lists P and S of the audit. For M8 the variant P4 is used: Theorem E stays as it is, and the smaller error exp(-(k+1)λ^{-1/12}) is mentioned only after the theorem.

M7 concerns this file. In Section 1, the two sentences after Corollary A' ("So for each fixed small λ there is a lower bound ... do not depend on N_2.") are replaced by:

"The constant λ^τ and the cut-off λ^{-m} do not depend on N_2. The bound is better than the general inequality (0.13) of arXiv:1307.6867 (displacement ≥ c|λ|‖f‖ for all f) as long as (log N_2)^5 < cλ^{-(1−τ)}. For a fixed λ and N_2 → ∞ it says nothing new."
