# AUDIT-SPARSE: hostile audit of the two blind proofs that the paper may print (P128, class U, sparse sequences)

Auditor: AI agent bc-d8bf68b0 (not the author of any of these proofs). 22 December 2026, begun 19:43 UTC (machine clock). No human has checked the proofs or this report. My verdicts on our own first proofs of Theorems F, G, H (`AUDIT-F.md`, `AUDIT-GH.md`) were final before I opened any blind file.

**Files read** (frozen in `audit-GH/`):
- `BLIND-GH-2-frozen.md`, sha256 `65ebee09d629d5c5412d0eb6cd3ac43f8fa1d916e89da55ebe6f5bc59771b563` (audited: Sections 3–7, remark 10(c); read: the rest);
- `BLIND-GH-1-frozen.md`, sha256 `b5b98bbd4a47882e6de3cfa47677fe5adc516655e7a9c719617d3faf973d59c0` (comparison only);
- `BLIND-F-1-frozen.md`, sha256 `4c0adb1b5880da0875e9fa54ad99988881469550b7789a9350ff588b722d7f3f` (Part II).

The space J_E and the class U in these files are the ones of the paper: J_E in Section 2, and Lemma `lem:reform`(b), "E ∈ U iff Φ ↦ Re Φ|\_E is injective on J_E".

# Part I. BLIND-GH-2.md: the explicit criterion (Theorem A)

## I.1 Verdict

**VALID.** I derived every step of Sections 3–7 again and found no error, no gap and no hidden hypothesis. The changes in I.6 are for the printed text; none of them is needed for correctness.

**"Explicit thresholds" may now be claimed for the direction E ∈ U** (Theorems G and H): n_i = 2+⌈8i/(R_i log 2)⌉, ν_i = ½exp(−8i/R_i). They may not be claimed for the direction E ∉ U (Theorem F).

## I.2 Statement

*Theorem A.* Let 0 = j_0 < j_1 < … be integers, e_i = ε_{j_i} ≤ ½, R_0 = 1, R_i = Π_{m≤i}(1−e_m), s_i = 2^{1−(j_i−j_{i−1})}+Σ_{j_{i−1}<j<j_i}ε_j. Assume (A1) C_0 = sup_i i·e_i < ∞; (A2) R_i → 0 and ΣR_i = ∞; (A3) Σ_i s_i^{1/8}exp(A/R_i) < ∞ for every A > 0. Then |E| = 0 and E ∈ U.

The numbers j_i are part of the hypothesis, not of E: E ∈ U as soon as *one* choice of (j_i) satisfies (A1)–(A3).

## I.3 Step by step

| No. | Step | Result |
|---|---|---|
| 1 | Theorem A ⇒ Theorem G | OK. 2^{1−(j_i−j_{i−1})} ≤ 2^{1−n_i} ≤ ν_i and Σε_j ≤ ν_iΣ_{p≥1}2^{−p} = ν_i, so s_i ≤ 2ν_i = exp(−8i/R_i) and s_i^{1/8}exp(A/R_i) ≤ exp(−(i−A)/R_i) ≤ exp(−(i−A)) for i ≥ A. n_i and ν_i depend only on i and R_i. The least n with 2^{1−n} ≤ ½exp(−8i/R_i) is 2+⌈8i/(R_i log 2)⌉, so "n_i ≥ 2" is automatic |
| 2 | Example e_i = min(½,β/i), β ≤ 1 | OK: R_i ≥ ½·Π_{m=2}^i(1−1/m) = 1/(2i) |
| 3 | Theorem A ⇒ Theorem H | OK. With j_i = 2^{i+1} (i ≥ 1) one has e_i = β/(i+1) ≤ ½, i·e_i ≤ 1, R_i ≥ 1/(i+1); the steps 1, 2, 3 are small steps (ε = ½, ¼, ⅛) and give s_1 = 1, one harmless term. For i ≥ 2: s_i < 2^{1−2^i}+2^{−2^i} = 3·2^{−2^i}, and 2^{−2^{i−3}}e^{A(i+1)} is summable for each A |
| 4 | Remark 10(c), ε_{i³} = β/i | OK. j_i = (i+1)³, e_i = β/(i+1), s_i ≤ 2^{−3i²−3i}+2^{−i³}, 1/R_i ≤ i+1. The general sentence there is right too (β ≤ 1 gives 1/R_i ≤ Ci) |
| 5 | (4.1) | OK. \|E\| = L_0lim P_k ≤ L_0lim R_i = 0. For b ∈ E the set [a,b]∖E is a union of whole gaps, so v(b) = 0; v is C¹ and E is perfect |
| 6 | (4.2) Poisson kernel | OK, all three bounds, with sin²(x/2) ≥ x²/π², 4r ≥ 2, 1−r² ≤ 2h |
| 7 | (4.3) g = log\|W\| | OK. g is continuous, harmonic off [−1,1], and at points of [−1,1] the mean value inequality is trivial (g = 0 there, g ≥ 0 everywhere). So g is subharmonic in ℂ |
| 8 | (g1), (g2), (g3) | OK. (g2): \|W\| ≤ \|ζ\|+(\|ζ\|²+1)^{1/2} ≤ (1+√2)/m needs m ≤ 1. (g3): with S = sinh²g the ellipse gives S²+(1−a²−b²)S = b², so S ≤ \|b\| |
| 9 | Lemma 1 | OK. ρ < 1, so F is continuous on the closed disc \|z\| ≤ ρ and there is no question at the boundary: the continuous function g(F/m), subharmonic inside, is at most the Poisson integral of its boundary values. For this B needs only to be measurable. On B only \|F\| ≤ 1 is used, by (g2). cosh is increasing on [0,∞), so (g1) gives the claim |
| 10 | (5.1) | OK. In step j the part of I that is removed has length ≤ ε_jl′\_{i−1}. A gap in I of a step ≥ j_i lies in one arc J, and l_i ≤ 2^{1−n}l′\_{i−1} |
| 11 | Set-up of the levels, i_0 | OK. (A3) gives Σs_i^{1/8} < ∞, so q_i → 0. h_i < 2π/16 < ½. m_i > 0, because Φ has only finitely many zeros on \|z\| = 1−h_i |
| 12 | (5.2) | OK |
| 13 | (5.3) Jensen | OK. The sign of k·log 2 is right (1−h_i ≥ ½). \|Good_i\| = (1−2κ_i)L_0P_{j_i} exactly. The product over j ∉ {j_1,…} is positive because Σs_i < ∞. A depends on Φ and E, not on i |
| 14 | (5.4) Φ almost real | OK, see I.4 |
| 15 | Proposition 2, choice of r and h′ | OK. h_i ≤ q_i²h_{i−1}/32, h′ = (h_{i−1}−h_i)/(1−h_i) ∈ [h_{i−1}/2,h_{i−1}] (the upper bound is h_{i−1} ≤ 1), r ≥ ½ |
| 16 | Estimate of ω | OK. (α) T∖I contains all neighbouring arcs, good points included; mass ≤ πh_{i−1}/(κ_{i−1}l′\_{i−1}) = πq_i. (β) (2/π)σ_i/q_i². (γ) \|J∖Good_i\| = l_i(1−(1−2κ_i)(1−e_i)) ≤ b·l_i, and l_i·max_JP_r ≤ ∫\_JP_r+l_iVar_J(P_r); the sum over J is ≤ b+(4/π)2^{1−n}/q_i². (α), (β), (γ) cover B. Sum: e_i+2q_{i+1}+πq_i+(4/π)q_i², and (4/π)q_i² ≤ 0.32q_i |
| 17 | (6.1) | OK. η^{1/2} = 2(q_{i+1}/m_i)^{1/2} = 2q_{i+1}^{1/2}e^{y_i/2}; log((1+√2)/m_i) = Y_i; f is 1-Lipschitz; the constant log(1+√2) is added on both sides |
| 18 | Σδ_i < ∞ for every Φ | OK. δ_i ≤ C(A)[s_{i+1}^{1/8}e^{(A+1)/R_{i+1}}+s_i^{1/8}e^{1/R_i}]. The order is (e_m) → n_i, ν_i → E → Φ → A → N. (A3) is assumed for every A before Φ is chosen, and A enters only the constant and the index from which the errors are small |
| 19 | Lemma 3, Case A | OK. Y_i ≤ 2(Y_{i−1}+δ_i) ≤ 2a(i−¾); x_i ≤ 2C_0a; f(x_i) ≤ C_0²aY_i/i ≤ Y_i/(8i); (1+1/(4i))(i−¾) ≤ i. Then Y_i = O(i^{1/4}), f(e_iY_i) = O(i^{−3/2}), Y_i bounded |
| 20 | Lemma 3, Case B | OK. x−f(x) ≥ c·min(x,1) by concavity, c = 1−log cosh 1 = 0.566; (1−e_i)R_{i−1} = R_i; min(x_i,1) ≥ min(a,1/C_0)·i·e_i; Σ_{i≥1}i(R_{i−1}−R_i) = Σ_{k≥0}R_k = ∞ by Tonelli and R_i → 0. Cases A and B exclude each other and cover everything |
| 21 | Y_i on both sides of (6.1) | OK. (6.1) is an inequality between numbers that are already defined by Φ. It is solved for Y_i only through f(x) ≤ x and e_i ≤ ½ (Case A) and by moving e_iY_i to the left (Case B) |
| 22 | Contradiction | OK: Y_i is bounded by Lemma 3, Y_i → ∞ by (5.2) |

## I.4 The points of the order that need a sentence

- *(5.4), gaps at the end points.* The end points of an arc I of K_i belong to E. So a gap (an open arc of T∖E) is contained in I or disjoint from I. The two gaps that end at the end points of I are outside, in T∖I. Inside I no gap touches an end point of I.
- *(5.4), later steps.* Every gap in I, of any step > j_i, has length ≤ s_{i+1}l′\_i, and its integral of Im Φ is exactly 0. So |Σ_ℓ∫\_ℓP·Im Φ| ≤ max|ℓ|·Var(P) = (2/π)q_{i+1}². With the part πq_{i+1} from T∖I the sum is ≤ 3.31q_{i+1} ≤ 4q_{i+1}. |E| = 0 is used only to write the Poisson integral as a sum over gaps; Im Φ = 0 on E would be enough. All estimates are for absolute values, so there is no sign to check.
- *Silent hypotheses.* e_i ≤ ½ is used twice, openly: b ≤ 1 in (γ) and Y_i ≤ 2(Y_{i−1}+δ_i) in Case A. By (A1) it is automatic for i ≥ 2C_0, and the proof uses only large i, so it could be dropped from Theorem A. **Φ(0) = 0 is not used** ((5.3) works for every order k ≥ 0 of the zero), and **the condition for the outer gap T∖E_0 is not used**. L_0 < 2π is used only so that E_0 is an arc with two end points in E. sup i·e_i < ∞ is used in both cases of Lemma 3, ΣR_i = ∞ only in Case B, continuity of Φ on the circle only in (4.1) and (5.2).
- *(A1) cannot be omitted.* Take a set E ∉ U of Theorem F with e_l = 2/(l+3) and count, between the l-th and the next large step, about 1/R_l of the tiny steps as "large", too. Then ΣR_i = ∞. The new numbering i is fixed in advance, and so are the new numbers R_i up to a factor 2; in Theorem F the j_l may be taken as far apart and the tiny steps as small as one likes. So one can satisfy (A2) and (A3), but E ∉ U. *(A2) cannot be omitted* because of Theorem F.

## I.5 Comparison with BLIND-GH-1.md

Theorem A of GH-1 has the same (A1), (A2) and, in the present notation, the condition s_i ≤ exp(−2i/R_i) for all large i.

1. **GH-1's criterion is contained in GH-2's.** If s_i ≤ exp(−2i/R_i), then s_i^{1/8}exp(A/R_i) ≤ exp(−(i/4−A)/R_i) ≤ exp(−(i/4−A)) for i ≥ 4A. The converse is false: for e_i = 1/(i+1) GH-1 needs j_i−j_{i−1} ≥ 2i²/log 2, GH-2 only (j_i−j_{i−1})/i → ∞ (and small sums of the ε_j in between). GH-1's weaker condition in its remark (R1) (s_i ≤ exp(−M_i/R_i), M_i → ∞, R_i·log i bounded) is contained in (A3), too.
2. **The two one-cell lemmas are compatible.** For η = 0 and m ≤ ⅓ the bound of GH-2, m·cosh(ω·log((1+√2)/m)), is smaller than the bound of GH-1, m·cosh(ωlog(1/m))+(2ωm/(1−m²))·sinh(ωlog(1/m)) (by hand: cosh(ωlog(1+√2)) ≤ 1+0.42ω², sinh(ωlog(1+√2)) ≤ ω, and 0.42ω ≤ tanh(ωlog(1/m))). I checked GH-1's lemma line by line as well; it is right.
3. **They agree at β = 1.** Both get Y_i ≤ Y_{i−1}+log cosh(e_iY_i)+O(e_i·tanh(e_iY_i))+(summable), and both conclude that Y_i is bounded. In GH-2 the middle term is hidden in the shift Y_i = y_i+log(1+√2) (constant log(1+√2) = 0.88), in GH-1 it is written out (constant 9/4).

So two agents found the same mechanism independently, with different proofs of the one-cell lemma (subharmonic function g in GH-2, a bounded multiplier in GH-1). Ours (THEOREM-G.md) is a third proof.

## I.6 Changes for the printed text

1. *Formula.* Print n_i = 2+⌈8i/(R_i log 2)⌉ instead of "the least integer ≥ 2 with 2^{1−n_i} ≤ ν_i".
2. *Letters.* In the paper P_k is the product Π(1−ε_j) and p_r is the Poisson kernel without the factor 1/(2π). The file uses P_r for the kernel with this factor, in the same formulas as P_{j_i}. Print p_r/(2π). The file also uses e both for Euler's number and for e_i (for example e^{y_i/2}, e^{A/R_i}); write exp(·) or another letter for the relative lengths.
3. *Statement.* Say "Suppose that there are integers 0 = j_0 < j_1 < … such that …".
4. *Remark 10(b), if it is printed.* "Optimal up to replacing 1+√2 by 2" is right only in the limit m → 0. Exact version: "For η = 0 the function F = m·cosh(y(q+iq̃)), where q is the harmonic measure of the arc and cosh y = 1/m, satisfies the hypotheses, and |F(0)| = m·cosh(ω·arccosh(1/m)); here arccosh(1/m) = log((1+√(1−m²))/m)."
5. *Remark 10(d)* is only a sketch. Do not print it. The sentence on (A1) in I.4 can be printed instead.
6. *Credit.* "This proof was found by an AI agent that had seen the statement and a one-sentence hint, but not our first proof."

**Text that may be printed for the criterion.**

> **Theorem.** Let E be a symmetric Cantor set with relative lengths ε_j ∈ (0,1). Suppose that there are integers 0 = j_0 < j_1 < j_2 < … such that the numbers a_i = ε_{j_i}, R_i = Π_{m≤i}(1−a_m) and s_i = 2^{1−(j_i−j_{i−1})}+Σ_{j_{i−1}<j<j_i}ε_j satisfy a_i ≤ ½, sup_i i·a_i < ∞, R_i → 0, Σ_iR_i = ∞ and Σ_is_i^{1/8}exp(A/R_i) < ∞ for every A > 0. Then |E| = 0 and E ∈ U.
>
> **Corollary.** The last condition holds if j_i−j_{i−1} ≥ 2+8i/(R_i log 2) and ε_j ≤ ½·2^{j−j_i}exp(−8i/R_i) for j_{i−1} < j < j_i. For 0 < β ≤ 1 it holds for ε_{2^i} = β/i (i ≥ 2) and for ε_{i³} = β/i (i ≥ 2), with ε_j = 2^{−j} for all other j. So these sets are in U.

**Must not be said:** that the criterion is necessary, that (A3) is optimal, or that it covers ε_j = 1/(j+1). For this sequence (A3) fails for every choice of (j_i): it would give j_i−j_{i−1} ≥ 2 for all large i and Σ1/(j+1) < ∞ over all j ∉ {j_1,j_2,…}, but these j contain j_i−1 for every large i, so this sum is infinite. The case stays open.

## I.7 Numerical tests (not part of the verdict)

`audit-GH/num/s1_gh2.py`, `s2_compare.py` (outputs `*.out.txt`; together under two minutes, one core).
- (g1)–(g3) on 10⁶ points: no violation.
- Lemma 1 against linear programs (14 random sets B of 1–3 arcs, 0.0026 ≤ m ≤ 0.37, 0 ≤ η ≤ 0.5): largest value/bound 0.970. The programs use polynomials of degree 60, so they are weak for small m.
- Lemma 1 against the exact value for one arc and η = 0 (elliptic function of `AUDIT-GH.md`, Section 6): for 0.02 ≤ e ≤ 0.75 and 10^{−16} ≤ m ≤ 0.3 always cosh(e·arccosh(1/m)) ≤ value/m ≤ cosh(e·log((1+√2)/m)); for m = 10^{−8} the first inequality is an equality to 7 digits.
- ω and (5.4) for five explicit configurations with n = 12, …, 16 (one of them the steps 17–32 of Theorem H), at five points each, with the worst Im Φ that has mean 0 on every gap: ω is below the bound by a factor ≥ 2.6, |Im Φ| by a factor ≥ 9.
- Recursion with equality at β = 1, start 100 at i = 100: GH-2 levels off at 187.8, GH-1 at 193.0.

# Part II. BLIND-F-1.md: Theorem F and the exact criterion for separated steps

## II.1 Verdict

- **Section 3 (Lemma 1 and Addendum), Section 4 (Theorem F), Section 5 (corollary): VALID.** Every step derived again, no error, no gap.
- **Section 7, Theorem 2 (a), (b), (c): VALID WITH MINOR FIXES.** The proofs are complete and right. The definition of "sufficiently separated" must say that the rules may depend on L_0 and on the whole sequence (e_m) (exact text in II.6).
- **The coordinator's addition is right:** if sup i·e_i < ∞ and R_i → 0, then (S) holds if and only if ΣR_i < ∞ (exact text in II.4).
- **One may print one sentence:** "for all E with sufficiently separated steps, E ∉ U if and only if (S) holds" (II.3).

Theorem F remains without explicit thresholds: the numbers N_i come from constants of functions that are constructed step by step.

## II.2 Step by step

| No. | Step | Result |
|---|---|---|
| 1 | Section 2: H[f], (2.1)–(2.5) | OK. H is the paper's H. (2.2): \|f(x−s)−f(x)\|·(2/\|s\|) ≤ 2max\|f′\|. (2.4): integration by parts with the periodic primitive |
| 2 | Lemma 1, Step 0 | OK. ψ_l, v, then δ, then η are chosen before n. J_r are disjoint because every old gap is longer than 8δ. For j = 0 there is one old gap, T∖E_0 |
| 3 | Step 1, pattern χ_0 | OK. eh/2 ≤ h/4 because e ≤ ½; the mean of p_r is κe = q; χ_0 = p_r on J_r ∩ F_δ |
| 4 | Claim 1 (i), (ii) | OK. (2.4) with g(s) = η(s)cot((x−s)/2), which is 0 at the end points of J_r; \|x−s\| ≥ δ |
| 5 | Claim 1 (iii) | OK. For \|s−c\| ≤ δ the point s is in J_r ∩ F_δ, also if c is the first or last centre; f_1 is even about c on the whole circle; for f_2 the kernel is smooth, \|c+t−s\| ≥ δ/4 |
| 6 | Step 2, Claim 2 | OK. (i) holds for all ε_j ∈ (0,1). At the end points of I_r χ vanishes on both sides (h/4 ≤ δ outside, (1−e)h′/2 inside). (ii) is for fixed n |
| 7 | (3.4), (3.5) | OK. χ = 0 on F outside the new gaps, so Q = cos(Λχ̃)/A is real there, on the small gaps too |
| 8 | (3.6)–(3.8), order n, then ε | OK. C_1, C_2, C_φ do not depend on n; h·log(MN) → 0 |
| 9 | (3.9), (3.10) | OK. Σβ_l = 2πIm Ψ(0) = 0 since Im Ψ = 0 on F⁺. l∩F_{3δ} has length 6δ. v\|β_l\| ≤ ν/16+ν/8 |
| 10 | (3.11) | OK. \|sin x+sin y\| ≤ \|x+y\|, \|Φ(c′)\| ≤ ρ, \|l\|/2 ≤ δ/4 |
| 11 | Claim 3, (3.12) | OK. All new gaps have the same length ≤ h′/2; two directions, the m-th centre is at distance ≥ (m−1)h′ |
| 12 | (3.13), Φ⁺ is adapted | OK, (A1), (A2), (A3) hold exactly |
| 13 | (3.1), (3.2), (3.3) | OK. First alternative of (3.2) off F_{3δ}, second one on F_{3δ} |
| 14 | Addendum | OK. (3.6) holds for all n ≥ n_1, and (3.7), (3.8) for all small ε |
| 15 | 4.1, (4.1)–(4.3) | OK. 1−q_k ≤ (1−e_k)(1+2^{−k}) by e_k ≤ ½; R′\_is_i = R′\_{i−1}s_{i−1}−(R′\_{i−1}−R′\_i)λ_i−R′\_i log 3; s_{i−1} ≥ a·i/S > 2i·log 2 ≥ λ_i, so Λ_i > 0 |
| 16 | 4.2, 4.3 | OK. Φ_0 = iH[b] is adapted to E_0; 1/cosh x ≤ 2e^{−x} gives ⅔ρ_i+⅓ρ_i = ρ_i |
| 17 | 4.4, limit | OK. \|Φ_i−Φ_{i−1}\| ≤ 2ρ_{i−1}+4(i+1)^{−2}+ρ_i; Φ = 0 on E, Φ(z_0) ≠ 0, all gap integrals 0 |
| 18 | Section 5 | OK. R_i = 6/((i+2)(i+3)), ΣR_i = 2, D_iR_{i−1} ≥ 1, P_k ≥ ½R_{i−1} for j_{i−1} ≤ k < j_i |
| 19 | 7 (a), choice of ρ_i, Λ_i, κ_i | OK. (S) gives s_i ≥ λ_i. cosh(a−b) ≥ e^{−b}cosh a gives ρ_{i−1}/A_i ≤ exp(−2^{−i−1})ρ_i. If Λ_i = 0, then s_i ≤ s_{i−1} and Φ_i = Φ_{i−1} is allowed. The steps before i_0 are arbitrary |
| 20 | 7 (a), uniform convergence | OK, see II.3 |
| 21 | 7 (b), (g1)–(g3) | OK. (g2) for \|w\| < ρ: arcsinh 1 < log 3. (g3): \|Im w\| ≥ sinh u·tanh u, cosh u ≤ (1+√5)/2 |
| 22 | (7.1)–(7.3) | OK, no circle: y_{i−1} → n_i → ε_j (j_{i−1} < j < j_i) → ℓ_i → y_i → n_{i+1}. They depend on L_0 = ℓ_0 and on the e_m, not on Φ |
| 23 | (7.4), (7.5) | OK. All pieces have length ≤ h_{i+1}. G_i, T∖E_{j_{i−1}}, the small gaps and E_{j_i}∖B_i are estimated with the constants of the text |
| 24 | (7.6) | OK. w_i/(4u_i) ≤ 2^{−i−2}(1−e_i) by e_i ≤ ½; Π(1−2^{−k−2}) ≥ ¾; s_i ≤ 2s_0/R_i. Only here Φ enters, and only through s_0 |
| 25 | (7.7) | OK. ⅓w_i+4w_i/16 ≤ w_i; M′ → 0, so λ_i → ∞; s_i−λ_i ≥ log 3 > 0 |
| 26 | 7 (c), both parts | OK. e^x/3 ≤ cosh x; (S) is preserved if e_i is replaced by a larger number, since s_i−λ_i ≥ 0; the argument with v_i = s_i/(i+1) and Kronecker's lemma is right |

## II.3 The points of the order

- *First and last step in which the first alternative of (3.2) fails.* Let k′ be the first and k the last such step in (m,n], for a fixed point x. Before k′ and after k the sum of the changes is ≤ Σν_i. In step k′ the second alternative gives |Φ_{k′−1}(x)| ≤ 2ρ_{k′−1}, in step k it gives |Φ_k(x)| ≤ 2μ_k+ν_k. So |Φ_n(x)−Φ_m(x)| ≤ 2sup_{i≥m}ρ_i+2sup_{i>m}μ_i+2Σ_{i>m}ν_i, uniformly in x. This needs only ρ_i → 0 and μ_i → 0, not Σμ_i < ∞. Nothing is claimed about the steps between k′ and k, and nothing is needed.
- *Same kind of condition in (a) and (b)?* **Yes.** In both parts N_i is a function of the steps up to j_{i−1}, and ε′\_i a function of the same data and of n_i. In (a) the rules depend also on L_0 and on the whole sequence (e_m) (through ρ_i, Λ_i, Φ_{i−1}); in (b) on L_0 and e_1,…,e_i. For given L_0 and (e_m) either (S) holds or it fails, and one uses the rules of (a) or of (b). So the sentence with "if and only if" is right.
- *Attempts to break it.* (1) (S) forces R_i → 0: it gives (1−e_i)s_i ≤ s_{i−1} for large i, so R_is_i is bounded. (2) If Σe_i² = ∞, then E ∈ S_3 by Theorem 4(a) of the paper, so E ∉ U without any separation. By II.5 (S) holds in this case, too: solutions of the recursion (R) with start a > 0 grow in every step at least by log cosh(e_ia) ≥ c(a)e_i². No conflict. (3) If (S) holds and one counts, in addition, many tiny steps as large steps, (S) still holds (take s_i and λ_i constant there), but ΣR_i can become infinite. So (S), not ΣR_i < ∞, is the right condition without e_i = O(1/i). (4) For e_i = O(1/i), ΣR_i = ∞, part (b) agrees with Part I.

## II.4 The coordinator's addition

It is right. Text:

> Let sup i·e_i < ∞ and R_i → 0. Then (S) holds if and only if ΣR_i < ∞. *Proof.* If ΣR_i < ∞, this is Theorem 2(c). Conversely let (S) hold and suppose that ΣR_i = ∞. For large i we have λ_i ≥ 0, s_i ≥ 0 and, by (S), s_i ≥ λ_i. So (S) gives exp((s_i−s_{i−1})⁺) ≤ cosh(e_i(s_i−λ_i)) ≤ cosh(e_is_i), that is, s_i ≤ s_{i−1}+log cosh(e_is_i). By Lemma 3 of Part I (with Y_i = s_i and δ_i = 0) s_i is bounded, a contradiction.

This contains the second half of Theorem 2(c). The separate argument there (with v_i) need not be printed.

## II.5 Optional simplification (my own; I cannot audit it myself)

*Two observations that would shorten the printed section. I am the author of this subsection, so somebody else has to check it before it is used. The verdicts above do not depend on it.*

Let f(x) = log cosh x, e_i ∈ (0,½], and consider the recursion

(R) s_i−f(e_is_i) = s_{i−1} (i > i_0), s_{i_0} > 0.

x ↦ x−f(e_ix) is increasing from 0 to ∞ on [0,∞), so s_i exists, is unique, and s_i ≥ s_{i−1}. A solution is bounded or tends to ∞.

> **Lemma R.** Equivalent are: (i) (S); (ii) (R) has an unbounded solution; (iii) there are Y_i → ∞ and δ_i ≥ 0 with Σδ_i < ∞ and Y_i ≤ Y_{i−1}+f(e_iY_i)+δ_i for all large i.

*Proof.* (i) ⇒ (ii): By II.4, s_i ≤ s_{i−1}+f(e_is_i) for i > i_0, with s_{i_0} > 0. Let s\*\_i be the solution of (R) with the same start. By induction s_i−f(e_is_i) ≤ s_{i−1} ≤ s\*\_{i−1} = s\*\_i−f(e_is\*\_i), so s_i ≤ s\*\_i. (ii) ⇒ (iii) is trivial.
(iii) ⇒ (i): Choose i_0 so that the inequality holds for i ≥ i_0, Σ_{i≥i_0}δ_i ≤ ¼ and Y_i ≥ 5 for i ≥ i_0−1. For i ≥ i_0 let Δ_i = Σ_{i_0≤k≤i}δ_k, x_i = e_iY_i, t_i = min(x_i²,1)/5, λ_i = Σ_{i_0≤k≤i}t_k, s_i = 2(Y_i−Δ_i)+λ_i (and Δ = λ = 0 for i_0−1). Then s_i−s_{i−1} ≤ 2f(x_i)+t_i. We show 2f(x_i)+t_i ≤ f(2x_i−2e_iΔ_i) = f(e_i(s_i−λ_i)); this is the inequality in (S).
We have f(2x)−2f(x) = log(1+tanh²x), and f(2x_i)−f(2x_i−2e_iΔ_i) ≤ 2e_iΔ_i·min(1,2x_i). If x_i ≥ 1, the first number is ≥ 0.45 and the second is ≤ ¼. If x_i ≤ 1, the first is ≥ 0.45x_i² (concavity of tanh and log), and the second is ≤ 4x_i²Δ_i/Y_i ≤ x_i²/5. In both cases the difference is ≥ min(x_i²,1)/5 = t_i.
Finally λ_i → ∞: otherwise Σmin(x_i²,1) < ∞, so x_i → 0, Σf(x_i) ≤ ½Σx_i² < ∞ (up to finitely many terms), and Y_i would be bounded. And s_i ≥ 2(Y_i−¼) → ∞. ∎

*Consequences.*
1. The numbers λ_i in (S) can be dropped: "(S)" can be replaced by "**the recursion s_i−log cosh(e_is_i) = s_{i−1} has an unbounded solution**".
2. **Explicit thresholds for every sequence (e_i).** Sections 4–6 of BLIND-GH-2 use e_i ≤ ½, R_i → 0 and (A3), but neither sup i·e_i < ∞ nor ΣR_i = ∞. They show: if (A3) holds and E ∉ U, then (iii) holds with Y_i = y_i+log(1+√2). So: **if (A3) holds and every solution of (R) is bounded, then E ∈ U.** Then Theorem 2(b) with (7.1)–(7.7) need not be printed, and Theorem A of Part I is the special case in which Lemma 3 shows that all solutions are bounded.

## II.6 Fixes (exact text) and letters

**1. Section 7, definition.** Old: ""For all E with sufficiently separated steps" means: there are rules which assign a number N_i to the data (j_1,...,j_{i-1}; eps_1,...,eps_{j_{i-1}}) and a number eps'\_i > 0 to these data and n_i, such that the assertion holds for all E with eps_{j_i} = e_i, …"
New: "Let L_0 and the sequence (e_m) be given. "For all E with sufficiently separated steps" means: there are rules, which may depend on L_0 and on the whole sequence (e_m), that assign a number N_i to the data (j_1,…,j_{i−1}; ε_1,…,ε_{j_{i−1}}) and a number ε′\_i > 0 to these data and n_i, such that the assertion holds for all E with |E_0| = L_0, ε_{j_i} = e_i, …"

**2. Addendum.** Old: "and for every n >= n_1 a number eps(n) > 0 such that". New: "and for every n ≥ n_1 a number ε(n) > 0 (depending on n, on σ and on the same data) such that".

**3. Proof of (a), first sentence.** Old: "Let lam_i >= 0 for i >= i_0." New: "Increasing i_0, we may assume that λ_i ≥ 0 for i ≥ i_0."

**4. Letters, if both proofs are printed in one section.** The two files use the same letters for different things: (A1)–(A3) (hypotheses of Theorem A / "adapted"); s_i (separation number / −log ρ_i); A (constant from Jensen / cosh(qΛ)); y_i (−log m_i / height); h_i (height / length of an arc); κ_i (margin / mean value of the bump); ρ (radius / bound for |Φ|); n (j_i−j_{i−1} / j_i−j_{i−1}−1); p_r (Poisson kernel in the paper / pattern on J_r). The paper uses r for the restriction map.

**5. Not for print:** Section 1 (heuristics) and the first version of Section 8. The corrected Section 8 is honest about what was tested.

## II.7 Sentences

**Your sentence is right.** I suggest two small changes: "e_i ≤ ½", and "depends only on" instead of "is decided by a condition on" (the condition (S) is itself a statement about a nonlinear recursion):

> For symmetric Cantor sets whose large steps have relative lengths e_i ≤ ½ and are sufficiently separated by very small steps, membership in U depends only on the sequence (e_i). If e_i = O(1/i), such a set is in U if and only if Σ_iΠ_{m≤i}(1−e_m) = ∞. Sequences that are not sparse, in particular ε_j = 1/(j+1), stay open.

(If Π(1−e_i) > 0 and the other ε_j have a finite sum, then |E| > 0 and E ∈ U by the lemma on sets of positive length, and the sum is ∞. So the sentence is right in this case, too.)

**Theorem for print** (exactly what was audited):

> Let a_i ∈ (0,½] and R_i = Π_{m≤i}(1−a_m) → 0. For all symmetric Cantor sets E with sufficiently separated steps a_i: E ∉ U if and only if there are real sequences s_i → ∞ and λ_i → ∞ with arccosh(exp((s_i−s_{i−1})⁺)) ≤ a_i(s_i−λ_i) for all large i. This condition holds if ΣR_i < ∞. If sup i·a_i < ∞, it holds only if ΣR_i < ∞; so in this case E ∈ U if and only if ΣR_i = ∞.

**Shorter version, only after an independent check of II.5:**

> Let a_i ∈ (0,½], R_i = Π_{m≤i}(1−a_m) → 0, and consider the recursion s_i−log cosh(a_is_i) = s_{i−1} (i ≥ 1) with a start s_0 > 0. (1) If all its solutions are bounded, then E ∈ U for every symmetric Cantor set E with ε_{j_i} = a_i that satisfies the explicit condition (A3). (2) If it has an unbounded solution, then E ∉ U for all E with sufficiently separated steps a_i. (3) If ΣR_i < ∞, there is an unbounded solution; if sup i·a_i < ∞, the converse holds.

(Starts at i = 0 are enough: x−log cosh(a_ix) > 0 for x > 0, so a solution that starts at i_0 can be continued backwards. In this version R_i → 0 is not needed. If R_i does not tend to 0, then (1−a_i)s_i ≤ s_{i−1} shows that all solutions are bounded, (A3) gives |E| > 0, and E ∈ U by the lemma on sets of positive length.)

**Must not be said:** "characterization of U for symmetric Cantor sets"; "explicit" for the direction E ∉ U; "the example ε_{2^i} = β/i with β > 1 is not in U" (still open: the rules in (a) are not explicit); "E ∈ U iff ΣR_i = ∞" without e_i = O(1/i).

**Label:** partial results; AI-generated; the proof was found by an AI agent that had seen only the statement; audited by a second AI agent; not checked by a human.

## II.8 Numerical tests (not part of the verdict)

- `audit-GH/num/s5_f1_unsym.py` (with the code of `s3_f1.py`): own implementation of one step of Lemma 1, L_0 = 3, e = ½, κ = 0.8, Λ = 3, δ = 0.05, Φ_0 without symmetry, n = 3, …, 9, FFT with 2²¹ points. Run A (ε_j = 10⁻⁵/n): max|Φ⁺| on F⁺ tends to ρ/A = 0.5523 (0.5544 for n = 9); the change off F_{3δ} and at z_0 tends to 0 (4·10⁻⁴ and 6·10⁻⁵ for n = 9); |β_l| ≤ 0.9h|l| on the new gaps; |Φ⁺| on F_{3δ} stays below the bound in (3.2). Run B (ε_j = 0.02 for all n): the identities (Im Φ⁺ = 0 on F⁺ and on the small gaps, integral 0 over the old gap and over every new gap, Φ⁺(0) = 0) hold up to rounding, but |β_l|/(h|l|) grows (0.3 for n = 3, 117 for n = 9) and the change off F_{3δ} does not tend to 0. So the order "first n, then ε_j" is needed in this construction.
- `s3_f1.py`, part (1), is a first version of this test. It is weaker: the old gap is symmetric there, and |Φ_0| ≤ 2ρ on F_{3δ} is violated.
- `s3_f1.py`, part (3): solutions of (R) with start 60 at i = 10, up to i = 3·10⁵. For e_i = 0.9/i and 1/i they level off (2.4·10³ and 2.7·10⁴ at i = 3·10⁵, growing by less than 10 % after i = 10⁵); for 1.3/i, 1/i+2/(i log i), i^{−1/2} and for a sequence with ΣR_i = ∞, sup i·e_i = ∞ (tiny steps counted) they are still growing at i = 3·10⁵ like a power of i or faster.
- `s4_reduction.py`: the construction in the proof of Lemma R for seven sequences, with and without errors δ_i: no violation.
