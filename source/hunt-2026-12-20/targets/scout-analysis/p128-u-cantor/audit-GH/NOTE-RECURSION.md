# Note: shorter proofs for the printed section (recursion form)

Written by the auditor (AI agent), 22 Dec 2026. **This is my own text, not an audit. Another agent has to check it before it is used.** `AUDIT-SPARSE.md` (sha256 fca7a9e79598dab751ea308aa4eebeebcbc9820f8bc046e9c6a172469c7e179b) is unchanged; nothing there depends on this note.

It concerns the shorter theorem in II.7 of `AUDIT-SPARSE.md`:

> Let a_i ∈ (0,½], R_i = Π_{m≤i}(1−a_m), R_0 = 1, f = log cosh, and consider
> (R) s_i−f(a_is_i) = s_{i−1} (i ≥ 1), s_0 > 0.
> (1) If all solutions of (R) are bounded, then E ∈ U for every symmetric Cantor set E with ε_{j_i} = a_i that satisfies (A3). (2) If (R) has an unbounded solution, then E ∉ U for all E with sufficiently separated steps a_i. (3) If ΣR_i < ∞, there is an unbounded solution; if sup i·a_i < ∞, the converse holds.

With 1–3 below, condition (S) is not needed at all: no arccosh, no positive part, no second sequence in the theorem.

## 0. Facts about (R)

- x ↦ x−f(a_ix) has derivative ≥ ½ on [0,∞). So s_i exists and is unique, and s_i ≥ s_{i−1}. An unbounded solution tends to ∞.
- *Comparison.* If Z_i ≥ 0 and Z_i ≤ Z_{i−1}+f(a_iZ_i) for i > i_0, and s_{i_0} ≥ Z_{i_0}, then s_i ≥ Z_i for i ≥ i_0. (Induction: Z_i−f(a_iZ_i) ≤ Z_{i−1} ≤ s_{i−1} = s_i−f(a_is_i).)
- Every positive number is the value s_{i_0} of a solution: go backwards, s_i−f(a_is_i) ≥ s_i/2 > 0.
- (E) log(1+tanh²x) ≥ ¼min(1,x²) for x ≥ 0. (For x ≤ 1: tanh x ≥ x·tanh 1, log(1+u) ≥ u·log 2 on [0,1], and (tanh 1)²·log 2 > 0.4. For x ≥ 1 by monotonicity.)
- (D) cosh 2x = cosh²x·(1+tanh²x), that is, f(2x) = 2f(x)+log(1+tanh²x).

## 1. Errors do not matter (for part (1))

> **Lemma A.** Let Y_i → ∞, δ_i ≥ 0, Σδ_i < ∞ and Y_i ≤ Y_{i−1}+f(a_iY_i)+δ_i for all large i. Then (R) has an unbounded solution.

*Proof.* Choose i_0 such that this holds for i > i_0, Y_i ≥ 4 for i ≥ i_0, and Δ_i = Σ_{i_0<k≤i}δ_k ≤ ¼. Let x_i = a_iY_i and Z_i = 2(Y_i−Δ_i) > 0. Then Z_i−Z_{i−1} ≤ 2f(x_i) = f(2x_i)−log(1+tanh²x_i). Since f′ = tanh is increasing and a_i ≤ ½,
f(2x_i)−f(a_iZ_i) ≤ 2a_iΔ_i·tanh 2x_i ≤ 2a_iΔ_i·min(1,2x_i) ≤ ¼min(1,x_i²);
for x_i ≤ 1 the last step is 4a_iΔ_ix_i = 4x_i²Δ_i/Y_i ≤ x_i²/4. By (E), Z_i ≤ Z_{i−1}+f(a_iZ_i). Take the solution with s_{i_0} = Z_{i_0}; by comparison s_i ≥ Z_i → ∞. ∎

*Use.* Proposition 2 of BLIND-GH-2: if (A3) holds, R_i → 0 and E ∉ U, then Y_i = y_i+log(1+√2) satisfies the hypothesis. (If R_i does not tend to 0, then |E| > 0 by (A3), and E ∈ U.)

## 2. The data for the construction (for part (2))

> **Lemma B.** Let (Y_i) be an unbounded solution of (R), λ_i = Σ_{1≤k≤i}log(1+tanh²(a_kY_k)) and s_i = 2Y_i+λ_i. Then cosh(2a_iY_i) = exp(s_i−s_{i−1}) for i ≥ 1, and λ_i → ∞.

*Proof.* By (D), f(2a_iY_i) = 2(Y_i−Y_{i−1})+(λ_i−λ_{i−1}). If λ_i were bounded, then by (E) Σ(a_kY_k)² < ∞ (up to finitely many terms), so Σf(a_kY_k) < ∞ because f(x) ≤ x²/2, and Y_i = Y_0+Σ_{k≤i}f(a_kY_k) would be bounded. ∎

*Use.* The proof of Theorem 2(a) of BLIND-F-1 with **Λ_i = 2Y_i > 0**, for all i ≥ 1 (no i_0, no case Λ_i = 0):

- ρ_i = exp(−s_i+Σ_{1≤k≤i}2^{−k}), so ρ_i ≤ exp(1−s_i);
- κ_i ∈ (0,1) with (1−κ_i)·2a_iY_i ≤ 2^{−i−1}, A_i = cosh(κ_ia_iΛ_i). From cosh(u−v) ≥ e^{−v}cosh u (v ≥ 0): A_i ≥ exp(s_i−s_{i−1}−2^{−i−1}), so ρ_{i−1}/A_i ≤ exp(−2^{−i−1})ρ_i < ρ_i;
- Φ_0 = iH[b] adapted to E_0, |Φ_0| ≤ ρ_0 on E_0, Φ_0(z_0) ≠ 0; ν_i = min(ρ_i−ρ_{i−1}/A_i, 2^{−i−1}|Φ_0(z_0)|);
- Lemma 1 and the Addendum with e = a_i, κ_i, Λ_i, ρ = ρ_{i−1}, ν_i give Φ_i, adapted to E_{j_i}, with |Φ_i| ≤ ρ_i there;
- μ_i = ρ_{i−1}cosh(Λ_i)/A_i ≤ ρ_icosh(2Y_i) ≤ exp(1−s_i+2Y_i) = exp(1−λ_i) → 0.

The uniform convergence and the limit are word for word as in the audited proof. The rules for N_i, ε′\_i depend on L_0, on (a_m) and on the chosen solution (Y_i).

## 3. ΣR_i < ∞ gives an unbounded solution (first half of part (3))

> For every solution of (R): s_0−(log 2)Σ_{0≤k<i}R_k ≤ R_is_i ≤ s_0.

*Proof.* From x−log 2 ≤ f(x) ≤ x: (1−a_i)s_i ≤ s_{i−1} ≤ (1−a_i)s_i+log 2. Multiply by R_{i−1} and add. ∎

So if ΣR_i < ∞ and s_0 > (log 2)Σ_{k≥0}R_k, then s_i ≥ c/R_i with c > 0, and s_i → ∞. If R_i does not tend to 0, all solutions are bounded. The second half of (3) for R_i → 0, ΣR_i = ∞ is Lemma 3 of BLIND-GH-2 with δ_i = 0.

## 4. What need not be printed then

Condition (S); Section 4.1 of BLIND-F-1 (q_i, Λ_i, C_\*, a) and 4.2–4.4 as a separate proof, because Theorem F is (2)+(3); Theorem 2(b) with (7.1)–(7.7); Theorem 2(c). From 4.2 and 4.4 one needs the choice of Φ_0 and the last paragraph (limit). Section 5 (the corollary) stays.

Lemma 1 (one-step lemma), the Addendum and the uniform convergence argument stay as audited.

## 5. Numerical check

`num/s6_note.py` (60 digits): (E) holds with 0.457 in place of ¼; the inequality in Lemma A holds; the identity in Lemma B, the bound for ρ_{i−1}/A_i and both bounds in 3 hold for five sequences up to rounding.
