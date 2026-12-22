# P128, class U: the regular critical case ε_j = 1/(j+1) and its neighbours. NO CLAIM

22 December 2026, 19:14 UTC. These are notes on heuristics. Nothing in this file is proved, except where a proof is quoted.

**Question.** ε_j = 1/j+γ/(j log j) for large j, 0 ≤ γ ≤ 1, so P_k ~ c/(k(log k)^γ), kP_k is bounded and ΣP_k = ∞. Is E ∈ U? (AUDIT.md, Section 6.4.)

**Where the method of Theorems D and E stops.** It gives |Φ_k| ≤ C·exp(−c/h_k) on most of E_k with a small absolute constant c. If kP_k is bounded, then Jensen's inequality gains only a bounded factor for each k, and there is no contradiction.

**What is known now for irregular sequences.** For large steps e_i at sparse places the answer is the convergence or divergence of ΣR_i, R_i = Π_{m≤i}(1−e_m) (THEOREM-F.md, THEOREM-G.md, THEOREM-H.md). In particular e_i = 1/i gives E ∈ U there.
The reason is the loss of a fixed amount in Jensen's inequality for each large step: at a height between two separated scales the function Φ is almost real above E_k, and a function that is real on E_k cannot have constant modulus and rotate at the same time (Lemma 1 of THEOREM-G.md).

**Why this argument does not work for regular sequences.** If all scales are present, Φ need not be almost real at the height |I| above an arc I. Only one real condition for each gap remains, roughly "the phase of Φ at one point w_ℓ above the gap ℓ is a multiple of π" (saddle point for ∫_ℓ Im Φ = 0). The natural candidates are Φ = S_μ·F, S_μ a singular inner function with μ = K·(Cantor measure), F outer or a correction factor.

**A linear model (heuristic, points to E ∉ U).** Dyadic model without gaps; unknown coefficients u_I of Haar functions h_I on dyadic intervals; the condition for the interval I′ is the value of the conjugate Poisson extension of Σu_Ih_I at c_{I′}+iτ|I′|. The matrix A of this system is not uniformly invertible in ℓ^∞ (its inverse grows geometrically with the number of generations),
but in the factorization A = L·U by generations, from the largest intervals down, the norm of U^{−1} in ℓ^∞ stays small. `lu_test.py`, `lu_test.txt`, 9 generations: 2.25, 2.11, 2.41, 2.75, 3.03 for τ = 0.2, 0.3, 0.5, 0.8, 1.2; for τ = 0.1 it is 4.69 and still increasing. If this is true for all generations, one can choose the phases generation by generation (rounding to multiples of π) with bounded coefficients.
This would suggest that Φ exists for β = 1, that is E ∉ U, if K is large.

**What is missing for a proof of E ∉ U.**
1. The exact conditions ∫_ℓ Im Φ = 0 instead of values at one point, uniformly, also for small gaps next to much larger ones.
2. Control of the accumulated changes of the density of μ: bounded coefficients u_I in every generation still allow changes of the density by a factor k^{±δ} at exceptional points of generation k. There |Φ| may not tend to 0.
3. The singular measure has to stay on E.

**What is missing for a proof of E ∈ U.** A definite loss in Jensen's inequality for regular sequences, for example a loss of c·P_k in every generation k (this is what happens for separated scales). The model above suggests that there is no such loss.

So for regular sequences I do not know which direction is true. The two heuristics above point in different directions: separated scales give E ∈ U for β = 1, the linear model for adjacent scales suggests E ∉ U.
