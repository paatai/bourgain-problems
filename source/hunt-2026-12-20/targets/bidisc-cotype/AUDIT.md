# AUDIT: P047, cotype of the dual of the bidisc algebra

Hostile audit following `AUDIT_PROTOCOL.md`. Referee: AI worker (Grok Build), 22 December 2026.
Audited text: `audit/CONSTRUCTOR-frozen-1323.md`, sha256 `abf176d71313520ee6a06f65d599218de14095b029c34d542b2fbc324a4e9484` (checked).
State of this file: FINAL VERSION (14:49 UTC). A first complete version with the same verdicts was saved at 13:42 UTC.
Section 7 (comparison with the paper of 15:20 UTC) was added at 15:52 UTC. Sections 0–6 were not changed. Its result: the verdicts hold for the paper; six small corrections.
Section 7.8 (Bourgain's inequality for product measures) was added at 16:40 UTC; the former 7.8 is now 7.9. The supplement on strips has its own report, `AUDIT-CONSTRUCTOR-2.md`.
Files of the referee: `audit/PROP4-SECOND-PROOF.md`, `audit/EASY-VERSION.md`, `audit/scripts/`, `audit/refs/` (sources).

## 0. Result in brief

| Part | Verdict |
|---|---|
| Theorem 1, Corollaries 1.1, 1.2, 1.3 | **VALID WITH MINOR FIXES** (only side remarks and citations; the proof needs no change) |
| Theorem 2, Corollary 2.1 | **VALID** |
| Theorem 3, Lemma 5, Corollary 3.1 | **VALID** |

The questions on the sheet (cotype 2, finite cotype) are not answered, and the text does not claim that they are.
No error was found in any proof. The text was read five times from beginning to end. The new step, Proposition 4, was checked
line by line and also proved a second time by a different argument (`audit/PROP4-SECOND-PROOF.md`).
What is new: the inequality for a family of `n` functionals has a constant that does **not depend on `n`**, although the spaces
`W_j` change with `j`. With an additional factor `log n` it has a proof of half a page (`audit/EASY-VERSION.md`).
The scheme of the proof is not new, and the text does not say this: it is the scheme of Kislyakov (1987), after Bourgain (5.2; Section 6,
point 1).

## 1. Claim as stated

`E = L¹/H¹_0`, `‖·‖` is the norm of `A(D²)*`, `E` is the mean over signs, `C` absolute.

* **Theorem 1.** If `W_j ⊂ A(D)*` is `(s,K)`-summing and `f_j ∈ A(D)* ⊗ W_j`, then `(Σ‖f_j‖²)^{1/2} ≤ C s (1+log K) E‖Σ ε_j f_j‖`. The spaces `W_j` may depend on `j`.
* **Cor. 1.1.** Absolute constant for all families of elementary tensors `a_j ⊗ b_j`. **Cor. 1.2.** Constant `C(1+log k)` for functionals of tensor rank `≤ k`. **Cor. 1.3.** If `‖f_j‖ ≥ 1` and `E‖Σ ε_j f_j‖ ≤ C_0`, more than half of the `f_j` have rank `> exp(c√n/C_0 − 1)`.
* **Theorem 2.** Constant `C_r(1+log K)` for `(r,K)`-dominated functionals. **Cor. 2.1.** Families with a product majorant.
* **Theorem 3.** For `1 < p < ∞`: `‖(Σ|F_j|²)^{1/2}‖_p ≤ C_p ‖E|H(ε)|‖_p` if the projection of `H(ε)` to the frequencies `m,n ≤ 0` is `Σ ε_j F_j`. **Cor. 3.1.** Families with an outer majorant `|Φ|²`.

## 2. Does it answer the sheet's question?

| Sheet P047 | Text |
|---|---|
| "Cotype, or even finite cotype, of A(D²)*". Quotation: "This problem is open for A(D²)*. In fact, it seems even unknown whether or not A(D²)* has a finite cotype, which means equivalently that the space c₀ is not finitely representable in A(D²)*." | "Questions (a) (finite cotype of A(D²)*) and (b) (cotype 2) both stay **open**." Theorem 1: the cotype 2 inequality for functionals in `A(D)* ⊗ W_j`, constant `Cs(1+log K)`. |

**No.** The theorems give the cotype 2 inequality for restricted families, with constants that tend to infinity when the
restriction is removed. A constant independent of `k` in Cor. 1.2 is equivalent to cotype 2 (8.1, checked). This is partial
progress and is presented as such.

Remark on letters: the text calls finite cotype (a) and cotype 2 (b). Bourgain's Problem 1 (TAMS 286, p. 333), which the sheet
quotes, has the opposite order. In public texts use the words, not the letters.

## 3. Step-by-step check

### Section 2 (tools)

1. **2.0 (duality facts). OK.** F. and M. Riesz applies because `μ_j − c_j dy` has no frequencies `≤ 0`. The dual of `L¹(ℓ²)/H¹_0(ℓ²)` is `H^∞(ℓ²)`. The equality `N = ∫Σκ_jφ_j ≤ ∫|κ| = N` forces `Σκ_jφ_j = |κ|` a.e.
2. **Lemma 1 (Bourgain–Davis with constant `C/(1−q)`). OK.**
   * (2.1): `∫_0^B q t^{q−1}dt + B∫_B^∞ q t^{q−2}dt = B^q/(1−q)`. Correct.
   * Jensen in `σ` uses `q < 1` and `m(S) = 1`; both hold. In 5.1 the measure `m({j}) = λ_j²` is a probability measure, in 4.2 `W_0^{−1}w dy ⊗ P` is one.
   * Kernel: `|k'(s)| = 1/(4 sin²(s/2)) ≤ C s^{−2}`. For `|I| ≥ 1/2` there is no far part.
   * Fefferman–Stein on the circle with exponent `P/q ∈ [P,2P]`: the constant is bounded on this range; only `Φ ∈ L¹` is needed, and this follows from (2.1).
   * `(1−q)^{−1/q} ≤ C(1−q)^{−1}`. Correct. `C(P,A)` does not depend on `q`.
   * The order `1/(1−q)` is sharp (`F(x,σ)` = approximate unit in `x−σ`), so the logarithm cannot be removed by a better Lemma 1.
   * Citation: the inequality is Corollary 1.4 in **Section 1** of Bourgain–Davis, without explicit constant and for one target space. The text says "Section 2". As a full proof is given, this is only a wrong pointer. An earlier printed proof (scalar case) is in Déchamps-Gondim (1985), Théorème 1.9, pp. 177–179.
3. **Lemma 2. OK.** `Θ` has a continuous modulus `≥ μ`, so `Θ^{±1/2} ∈ H^∞`. `B_j − b_j ∈ H²_0`. Lemma 1 is used with `P = 2`, `q = 1/2`; no circularity. Hahn–Banach on the finite sum `L¹({±1}^J;E)`; the constant does not depend on `|J|`.
4. **Lemma 3. OK.** (2.2), (2.3): elementary, constants `4⁴`, `15`, `1`. (2.4): `Ξ ∈ H¹` because `|Ξ| ≤ |G_f|² + |G|²`, and `Re Ξ(0) > 0`. If `|α| ≥ 3π/7`, then `|arg Ξ| ∈ [3π/4 − π/8, 7π/8 + π/8] = [5π/8, π]`. If `|α| < 3π/7`, then `|G_f| ≤ f/cos(3π/7) ≤ 4.5 f`. The resulting constant is about 50. No property of the weight other than `w = |G_{g_0}|²` is used. `∫Xw < ∞` gives `f ∈ L²`; it is verified at each use.

### Section 3 (Proposition 4)

5. **Step 1. OK.** (3.4) is the layer-cake formula for `∫_{X>t}(X/t)^{7/8}w`.
6. **Step 2. OK.** `1 + (7/8)·16 = 15`. `|B| ≤ p^{1/2} C_5 D(s_0) < C_5 c_1 p`. The replacement of `κ_j` by `C_j` is allowed, since `κ_j − C_j ∈ H¹_0` and `ψ_jρ ∈ H^∞`. The two Hölder inequalities give exactly `15 C_4^{1/r'} p/C_1`, without dependence on `r` because `C_4^{1/r'} ≤ C_4`. `min(1,Z²)^{r'} ≤ Z^{7/4}` for every `r' > 1`.
7. **Step 3. OK.** The supremum is finite because `D ≤ N`. (3.6): `2 + 28 = 30`.
8. **Step 4. OK.** Powers of `L`: `1/2 − 15/16 = −7/16` and `−1/8 + 1/32 = −3/32`. `L` is absolute.
9. **Step 5. OK.** `q ≥ 7/8` is used for (3.8).
10. **Step 6. OK.** This is the step the author asks to check. `a_ω − Σε_jκ_j ∈ H¹_0` and `U_ωϑρτ_ω ∈ H^∞`, so the integral of the product of the difference is 0. `ϑ, ρ` do not depend on `ω`, so `E ε_jU_ω = φ_j` gives `𝓘_1 = ∫|κ|ϑρ`. In `𝓘_2`: `|κ||ρ| ≤ CLRw`, `|1−τ_ω|² ≤ CZ_ω^{7/4}`, so `|𝓘_2| ≤ C_6 R T^{−7/16}`. `p ≥ 1/s_0 ≥ 1/R` because `(C_1K)^{r'} ≥ 1`. With `T = C_7R⁴` one gets `C_6C_7^{−7/16}R^{−3/4} ≤ (c_2/2)D(R)`. `4(1−q) ≤ 1/16` is equivalent to `q ≥ 63/64`.
11. **Order of the constants. OK.** Constants of Lemma 3 → `C_4, C_5` → `c_1 = min(1,1/(2C_5))`, `C_1 = 30C_4` → `L_1, c_2` → `L` → `C_6` (uses `C_0`, `L`) → `C_7` → `c`. None depends on `r, K, q, J, n` or on the weight.
12. **Independent confirmation.** `audit/PROP4-SECOND-PROOF.md` proves `S ≥ c (CK)^{−r'(1−q)/q} p^{1−q/2}` for `7/8 ≤ q < 1`, which is stronger than (3.3), with Lemma 3 only (no Lemma 2, no Steps 1–4). It covers bounded data, which is what 4.3 and 5.3 need.

### Section 4 (Theorem 1)

13. **4.0. OK.** `b ↦ ‖b^N‖` is 1-Lipschitz and converges pointwise to `‖b‖`, hence uniformly on the compact unit sphere of `W'_j`. `N` depends on the data; the constants do not. (4.1): `K·2·2 = 4K`.
14. **4.1, (4.2). OK.** The coefficient functions `h_n`, `n ≤ 0`, of `h ∈ 𝒵` have only frequencies `≥ 1` in `x`, so `R_-(Ψ^{−1/2}h_n) = 0`. `c_j^x ∈ W_j` because `𝓡` acts only on the `x`-factors.
15. **4.2, (4.3). OK.** `w` does not depend on `x`. `W_0^{2/q−2} ≤ 16`.
16. **4.3, (4.4). OK.** The sign change `ε → ε'` gives the factor `2^{1−q} ≤ 2`. Proposition 4 is used with `8K`. `(8C_1K)^{4s(1−q)} ≤ C`. `1/2 + 1/48 ≤ 9/16` and `9/(16q) ≤ 4/7` for `q ≥ 63/64`. The sum over `m` converges because `7/4 > 1`.
17. **4.4. OK.** `1/(1−q) = 192 s(1+log K)`.
18. **Cor. 1.1, 1.2. OK.** Auerbach gives `|b(g)| ≤ k‖b‖∫|g|dν`, so `(2,k)`-summing. For `k = 1`: `K = 1`, `log K = 0`.
19. **Cor. 1.3. OK** (with a slightly smaller `c`).

### Sections 5 and 6 (Theorem 2)

20. **5.0. OK.** Hölder gives `2^{(r−1)/r} ≤ 2`, then Minkowski. The family is split into the two kinds of Definition 2; this costs a factor 2.
21. **5.1. OK.** `∫𝔨 ≤ 1`, `∫|Ψ| ≤ 4M`, `|Ψ| ≥ M𝔨`. Lemma 1 for `X_j = L^r(V_jdy)` has constants depending on `r` only.
22. **5.3. OK.** Chebyshev: `p'_m ≥ p_m/2`. The new constant `4H/p_m² ≥ 1` replaces `K`. Exponent: `4(1−q)(1+2r') ≤ 12r'(1−q) ≤ 1/16`.
23. **5.4. OK.** `Λ < ∞`, so the term `(2C_rK/H)Λ ≤ Λ/2` can be absorbed.
24. **Cor. 2.1 and examples (i), (ii). OK.**
25. **Last sentence of Section 6. ERROR in a side remark (not used anywhere).** See 6, point 2.

### Section 7 (Theorem 3)

26. **Lemma 5. OK.** `log|q| ∈ L¹` since some `q_j ∈ H^{p'}` is not 0. `w ≥ |O|^{p'}`, `w ≥ A^p`, `∫w ≤ C_p`. `E X_ε^{7/8} ≤ 1`. For `p' ≥ 2`: `ξ^{p'/2} ≤ C_pξ`; for `p' < 2`: Jensen. So `δ = min(7/8, 7p'/16) > 0`.
27. **Theorem 3. OK.** Lemma 1 in `x` for fixed `y`, Lemma 5 in `y` for fixed `x`, Fubini.
28. **Cor. 3.1. OK.** `|F(ε)| ≤ 2ⁿ|Φ|²` is bounded, so `H(ε) ∈ L²`. `Φ^{±1}(𝒵 ∩ L²) ⊂ 𝒵` by looking at the frequencies.

### Section 8 and introduction (remarks)

29. "because functionals of finite rank are dense" (introduction). **ERROR in a side remark.** They are not dense in norm. See 6, point 3. The correct argument is in 4.0 and 8.1.
30. **8.1. OK. 8.2. OK** with adjusted constants (one set of indices for both conditions). **8.4. OK** (`log|Φ|` is pluriharmonic; mean over slices).
31. **8.3.** The uniformity by direct sums and the example for `C_E(T)` are correct. **Credit is incomplete**, see 6, point 1.

## 4. Computations rerun

No computation is used in the proofs. The numbers below are sanity checks. Scripts and outputs are in `audit/scripts/`; each ran on one
core for less than 20 minutes. No test contradicts the text.

| Script | Test | Result |
|---|---|---|
| `rerun/check_cutoff.py` (the constructor's script, the only computation that the text cites) | (2.4) on 4000 random data sets | Same output as the constructor: largest ratio 6.549. |
| `check_exponents.py` | 25 relations between exponents (Lemma 3, Steps 2–6, 4.3, 5.3, second proof), in exact fractions | All correct. |
| `lemma1_growth.py` | Lemma 1 for `F(x,σ) = P_r(x−σ)`, `r → 1` | `(1−q)` times the left side is 0.697 for `q = 1/2`, 0.328 for `q = 191/192`, 0.319 for `q = 0.9999`. The order `1/(1−q)` is attained. |
| `check_lemma3.py`, part A | (2.2), (2.3) as functions of `z`, 4 million points | `\|ρ\| ≤ 256.0 min(1,\|z\|^{−4})` (claimed 256); `\|1−ρ\| ≤ 4.0 min(1,\|z\|⁴)` (claimed 15); the two inequalities for `ϑ` hold with constant 1. |
| `check_lemma3.py`, part B | (2.4) for sums of at most four Poisson kernels in closed form, 69808 random starts, the best ones optimised | Largest ratio 3.34. |
| `check_lemma3.py`, part C | (2.2)–(2.4) with FFT, 400 rough data sets, 2¹⁵ points | No violation. Largest ratio in (2.4): 2.50. |
| `search_cor11.py` | Search for a counterexample to Corollary 1.1, see below | None found. |

*Constant in (2.4).* The proof gives 50.1 (the text says "about 60"). The functions `G_f = Φ^a`, `G = Φ^b`, `Φ = (1+z)/(1−z)`,
`a → 5/7`, `b → −1`, give ratios up to `cos(5π/14)^{−7/4} = 4.31`, so parts B and C did not reach the supremum.

*Search against Corollary 1.1.* The program minimises `R = E‖Σ ε_ja_j⊗b_j‖ / (Σ‖a_j‖²‖b_j‖²)^{1/2}` over `a_j, b_j` of degree at most 3.
The norms are computed on a 16×16 grid with certified upper and lower bounds. There were 24 starts (random, near characters, wave packets,
diagonal). Multiples of one elementary tensor give `R = 1/√2 = 0.7071` for `n = 2`. The corollary says that `R` stays above an absolute constant.

| `n` | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| smallest `R` found | 0.7078 | 0.7074 | 0.6980 | 0.7080 | 0.7077 |
| same family on a 24×24 grid | 0.7066–0.7076 | 0.7067–0.7075 | 0.6991–0.7235 | 0.7073–0.7075 | not computed |
| trivial lower bound `n^{−1/2}` | 0.707 | 0.577 | 0.500 | 0.447 | 0.408 |
| one variable (cotype 2 of `E`), same method | 0.707 | 0.710 | 0.750 | 0.777 | 0.751 |

`R` does not decrease with `n` in this range. This is weak evidence only, because the sizes are small.

## 5. Literature check

I read the following texts at the places given. "OCR" means that I had only a machine-read text and no page image.

| Source | What it contains | Relation to the claims |
|---|---|---|
| Kislyakov, Trudy Mat. Inst. Steklov. 155 (1981) 77–94, Theorem 4, p. 87 | If `a_mn ≥ 0` and `Σa_mn² = 1`, there is `f ∈ A(D²)` with `\|f̂(m,n)\| ≥ a_mn` and `‖f‖_∞ ≤ C`. | By duality this is Cor. 1.1 (maximum over signs) for multiples of characters. |
| Bourgain, Astérisque 131 (1985), Cor. 4 (p. 283), Prop. 7 (p. 284), Prop. 8, 10 | `ℓ¹`-multipliers of `A(D²)`; criterion for `f ↦ (∫f_mb_m)_m` to map `A(D²)` into `ℓ¹`; extension of operators `Y → H^∞` for one reflexive `Y`. | Prop. 7 contains Cor. 1.1 (maximum over signs) for the tensors `e^{−imx} ⊗ b_m`, `b_m` arbitrary. |
| Bourgain, Trans. AMS 286 (1984) 313–337, Thm 5.1, Cor. 5.2, 6.1–6.3, Problem 1 and the remark after it (OCR) | Lifting theorem for one fixed reflexive subspace `Y` of `L¹/H¹_0`; the constant depends "(a priori) on the type and the type-constant" of `Y`. | Theorem 1 with one common reflexive `W`. Its method also gives Cor. 1.1, with a constant `C(K)`, if `‖a_j‖ = 1` and the `a_j` have lifts with `L²`-norm `≤ K` (`EASY-VERSION.md`, Remark F). It does not give Cor. 1.1 in general, because the spaces that occur can contain `ℓ¹_n` uniformly. |
| Bourgain, Acta Math. 152 (1984), Thm 2.5, Cor. 2.6–2.13 | Cotype 2 of `A(D)*`; Cor. 2.8 (operators into spaces of finite cotype are `s`-summing). | Used in 8.3 as the text says. |
| Bourgain–Davis, Trans. AMS 294 (1986), Section 1, Cor. 1.4 | Singular integrals from `L²(L¹)` to `L²(L^q)`, `q < 1`. | Lemma 1 without explicit constant. |
| Déchamps-Gondim, Séminaire Bourbaki 1983/84, exp. 623, Astérisque 121–122 (1985) 171–195, pp. 176–180 | Théorème 1.6, Corollaire 1.8: Bourgain's Theorem 5.1 and Corollary 6.2 (1984). Section 1.C: Théorème 1.9 and a proof of Théorème 1.4, both due to Bourgain. p. 177: it is not known whether the dual of `A(Dⁿ)`, `n > 1`, has cotype 2 or satisfies Grothendieck's theorem. | Théorème 1.9 is Lemma 1 without explicit constant. The proof on pp. 179–180 is the first half of the scheme of the text (5.2). |
| Kislyakov, Zap. Nauchn. Sem. LOMI 157 (1987) 146–150 (in Russian) | New proof of Bourgain's theorem in the dual form: for a reflexive subspace `Y` of `E` the norms of `Y ⊗̂ E` and `E ⊗̂ E` are equivalent on `Y ⊗ E`. | **The scheme of Section 4 of the text** (5.2). Not cited there. |
| Kislyakov, survey, Algebra i Analiz 3:4 (1991) 1–77, Thm 4.3.4, 4.3.5, pp. 73–75; ESI preprint 711 (1999), Section 11 | The space `C_E` with `E = Z_+ ∪ {−2ⁿ : n ≥ 0}`; the functionals `f̂(2ⁿ,−2ⁿ)` on `A(D) ⊗_ε C_E` span `c_0`. | The example in 8.3 is quoted correctly (the text has `n > 0`; this makes no difference). The survey is the first source. |
| Kislyakov, Algebra i Analiz 7:1 (1995) 62–91, pp. 64–66 (in Russian) | It is not known whether Grothendieck's theorem holds for `A(D²)`. Theorem 2 and the remark after it: `(A(D) ⊗_ε X)*` has cotype 2 if `X ⊂ C(K)` has a reflexive annihilator. | A positive result for a neighbour of `A(D²)`. It says nothing about families in `A(D²)*`. |
| Pisier, Adv. Math. 93 (1992) 61–125, Section 8, Problem 8.5 (OCR) | "For which Banach spaces X is A(X)* of cotype 2?" Here `A(X)` is the `X`-valued disc algebra. | For `X = A(D)` this is the cotype 2 question of the sheet. No answer for this case is given. |
| Pisier, Acta Math. 151 (1983), Thm 4.1, Remark 4.2 | A separable space `Z` of cotype 2 such that `L¹/H¹ ⊗̂ Z` contains `c_0`. | Cotype 2 of the second factor alone is not enough. |
| Xu, Illinois J. Math. 37 (1993) 437–454, Thm 1, Prop. 11 | `L¹(T^d)/H¹(D^d)` has cotype 2. Prop. 11: a vector-valued K-closedness of `X ⊂ L¹(μ)` implies cotype 2 of `L¹(μ)/X`. | Thm 1 is about a **different** quotient, not `A(D²)*`. For `X = 𝒵` the hypothesis of Prop. 11 is not known, as far as I found. |
| Kislyakov–Xu, Algebra i Analiz 8:4 (1996) 75–109; Anisimov–Kislyakov, ibid. 16:5 (2004) 1–33; Rutsky, Zap. Nauchn. Sem. POMI 527 (2023) 155–182 (introductions, and a text search for "cotype") | Scalar K-closedness of the Hardy spaces of the bidisc, including `p = ∞`. | Scalar statements. Cotype is not mentioned. |
| arXiv:2612.25963, arXiv:2612.23743 (December 2026, not refereed, proofs not verified by me) | `L_p ⊗̂ L_q` (`1<p<2`, `1<q<∞`) and `ℓ₂ ⊗̂ ℓ₂ ⊗̂ ℓ₂` have no finite cotype. | No contradiction to Theorem 1. I see no transfer to `E ⊗̂ E`. |

I searched the web for later work on the cotype of the dual of the bidisc algebra (names above; "bidisc algebra", "polydisc algebra",
"cotype", "Grothendieck", "K-closed"). I found no source that states or proves Theorem 1, 2 or 3, Corollary 1.1 or 1.2, or an
answer to one of the two questions. Automatic search summaries claimed that `A(D²)*` "has cotype 2"; the cited texts do not say this
(they were confused with Xu's space). Two later papers on Bourgain's theorem and on Grothendieck's theorem do not mention the bidisc
(text search): Kislyakov, Zap. Nauchn. Sem. POMI 270 (2000) 103–123, and Zlotnikov–Kislyakov, ibid. 480 (2019) 108–121.

### 5.1 Is Corollary 1.1 or 1.2 trivial or known? (attack point 10)

No, but parts of them are easy and one case is known. Proofs are in `audit/EASY-VERSION.md`.

* *Degree in place of rank.* For functionals of degree `≤ N` in `x` the constant `C(1+log N)` has a proof of five lines (convolution in `x`
  with a kernel of norm `C(1+log N)`, then cotype 2 of `E` for each `x`). So the lower bound of Corollary 1.3 is trivial for the degree.
  For the rank it is not.
* *With the number of functionals.* If one `(s,K)`-summing space `W` serves for all `j`, then Lemma 1, Lemma 3 and the cotype 2 of `E` give
  `Cs(1+log K)` in half a page, without Proposition 4. For `n` functionals of rank `≤ k` this gives `C(1+log(nk))`, and `C(1+log n)` for
  elementary tensors.
* *One family bounded in `L²`.* If `‖a_j‖ = 1` and every `a_j` has a lift with `L²`-norm `≤ K`, then Corollary 1.1 holds with the constant
  `C(1+log K)`. The method of Kislyakov (1987) gives this in half a page (Remark G). With a constant `C(K)` it also follows from
  Bourgain's Theorem 5.1 (1984) by the method of his Corollary 6.2 (Remark F).
* *What is new* is that `n` does not occur and that there is no condition on the `a_j` and `b_j`. This needs different spaces `W_j` in one
  weight, i.e. Proposition 4.
* *A shorter proof exists.* Lemma 1, Lemma 3 and Lemmas A, B of `audit/PROP4-SECOND-PROOF.md` replace Section 3 by about one page.
* *No formal proof exists* from cotype 2 and Grothendieck's theorem for the two factors. The example of Kislyakov in 8.3 excludes it.

### 5.2 Where the scheme of the proof comes from

I read the pages below as page images. The text has these steps without a reference (except the names in Lemma 1 and in the title of 2.2).

| Step in the text | Earlier source |
|---|---|
| Lemma 1, scalar case, without explicit constant | Bourgain; proof in Déchamps-Gondim (1985), Théorème 1.9, pp. 177–179; Bourgain–Davis (1986), Corollary 1.4 |
| Proof of Lemma 2: outer function `Θ`, `B_j = Θ^{1/2}R_-(Θ^{−1/2}b_j)`, Lemma 1 with `P = 2` | Déchamps-Gondim, proof of Théorème 1.4, pp. 179–180 (take for `Y` the span of the signs) |
| 4.1, (4.2), (4.3): outer function `Ψ`, operator `𝓡`, Lemma 1 with `P = 2`, Cauchy–Schwarz; what remains lies in `H^q_0(dy)` for a.e. `x` | Kislyakov (1987), pp. 147–148; again in his survey (1991), p. 71, (14)–(16). There for one fixed reflexive subspace `Y ⊂ E` |
| (4.4): for a.e. `x` return from `L^q/H^q_0` to `L¹/H¹_0` by analytic cut-offs, then integrate in `x` | Kislyakov (1987), Lemmas 2 and 3, pp. 147–149, for one `Y` |

New in the text, as far as I know: the constant `C/(1−q)` and the choice of `q`, which give `1+log K`; the weight `w(y)dy` and cut-offs for a
weight without regularity (Lemma 3), which allow every `(s,K)`-summing space; and Proposition 4 (random signs and spaces `W_j` that change
with `j`). With `n = 1`, (4.3) and (4.4) also give a quantitative form of Kislyakov's theorem, which the text does not state: on `W ⊗ E` the
norms of `W ⊗̂ E` and `E ⊗̂ E` are equivalent with the constant `C s(1+log K)`.

### 5.3 Advice for sheet P047 (attack point 11)

The statement of the problem and the label OPEN stay. I suggest these additions under "Evidence":

1. *Known special cases:* Kislyakov (1981), Theorem 4, p. 87, and Bourgain (1985), Corollary 4 (p. 283) and Proposition 7 (p. 284).
2. *Why there is no formal proof:* Kislyakov, survey (1991), Theorem 4.3.5, p. 74, and ESI 711, Section 11.
3. *A later source for the cotype 2 question:* Pisier (1992), Problem 8.5. The sheet says "none after 1985 found for the cotype question
   itself" and "No later paper addresses the cotype of duals of polydisc algebras". Problem 8.5 asks the general question for `A(X)*`; the case
   `X = A(D)` is the question of the sheet. Pisier does not name the bidisc. The first sentence should be corrected and the second one qualified.
   Before printing, compare the wording with a page image (I had only OCR and could not verify the page number).
4. *A second source of the time:* Déchamps-Gondim (1985), p. 177: "on ne sait pas si `A(Dⁿ)'`, lorsque `n > 1`, est de cotype 2 ou vérifie le
   théorème de Grothendieck."
5. *The link to Grothendieck's theorem is stronger than the sheet says.* The sheet quotes Kislyakov (1995), p. 65: the dual of a space `Y` with
   Grothendieck's theorem "very often" has cotype 2. The next sentence there says that this is certain if `Y` is isomorphic to its `c_0`-sum.
   The disc algebra has this property (Wojtaszczyk, quoted on p. 66), so `A(D²) = A(D) ⊗_ε A(D)` has it too. Hence Grothendieck's theorem for
   `A(D²)` would imply cotype 2 of `A(D²)*`. (Same argument: Bourgain, Acta Math. 152 (1984), Propositions 2.9 and 2.10.) Kislyakov says
   on p. 64 that it is not known whether the theorem holds; so in 1995 he knew no proof that cotype 2 fails.
6. *A positive neighbour:* Kislyakov (1995), Theorem 2 and the remark after it, p. 66: `(A(D) ⊗_ε X)*` has cotype 2 if the annihilator of
   `X ⊂ C(K)` is reflexive.

Items (1), (2) are in the constructor's `SHEET-TEXT.md`, section (b), and are correct there. Items (3)–(6) are missing. In the same file the
pointer "Bourgain–Davis, Section 2" must be "Section 1, Corollary 1.4".

## 6. Verdict

* **Theorem 1 with Corollaries 1.1–1.3: VALID WITH MINOR FIXES** (items 1–5 below; none concerns the proof).
* **Theorem 2 with Corollary 2.1: VALID.**
* **Theorem 3 with Lemma 5 and Corollary 3.1: VALID.**

### The three most serious points

1. **Credit, for a result and for the method.**
   * *Result.* A part of Corollary 1.1 was known and is not credited in 8.3. Bourgain, Astérisque 131 (1985), Proposition 7 (p. 284) = TAMS 286 (1984), Corollary 6.2: `f ↦ (∫f_m b_m)_m` is bounded from `A(D²)` to `ℓ¹` if and only if `inf ∫(Σ|b_m+h_m|²)^{1/2} < ∞`. This contains the inequality (with the maximum over signs) for the tensors `e^{−imx} ⊗ b_m` with **arbitrary** `b_m`. Known methods give more: Corollary 1.1 with the constant `C(1+log K)` if `‖a_j‖ = 1` and every `a_j` has a lift with `L²`-norm `≤ K` (`EASY-VERSION.md`, Remarks F, G). New is the absolute constant for two arbitrary families, and this can only be claimed "as far as we know".
   * *Method.* The scheme of Section 4 is that of Kislyakov's proof (LOMI 157, 1987) of Bourgain's extension theorem. Its first half is due to Bourgain and is printed in Déchamps-Gondim (1985), pp. 177–180. The text presents the scheme without a reference. Cite both at Lemma 1, at Lemma 2 and at the beginning of Section 4, and say what is new (5.2).
2. **False remark at the end of Section 6** ("Theorem 1 is not contained in Theorem 2, because …"). By the paper's own (4.3) and (4.4) with `n = 1`, `f` has the representation `𝓡f` with slices `c^x ∈ W` and `∫‖c^x‖_E dx ≤ C s(1+log K)‖f‖`. With (4.1) this makes `f^N` `(s', C K s(1+log K))`-dominated. The domination constant enters Theorem 2 only through its logarithm. So Theorem 1 does follow from Theorem 2, up to the explicit dependence on `s`. Delete or correct the sentence.
3. **False reason in the introduction** ("functionals of finite rank are dense"). The functional `g ↦ ∫g(x,−x)dx` corresponds to the operator `e^{imx} ↦ e^{−imy}`, which is not compact, so it is not a norm limit of functionals of finite rank. (These are dense in the subspace `L¹(T²)/𝒵`, but not in `A(D²)*`.) Replace by: "because the Fejér means `f^N` have finite rank, `‖f^N‖ ≤ ‖f‖` and `‖f^N‖ → ‖f‖`" (this is 4.0).

### Minor fixes

4. Citations. Bourgain–Davis: cite Corollary 1.4 (Section 1), and say that the constant `C/(1−q)` and the version with spaces `X_σ` are proved here. Kislyakov's example: cite also the survey (1991), Theorem 4.3.5; the set is `Z_+ ∪ {−2ⁿ : n ≥ 0}`.
5. Say that (a), (b) are in the opposite order to Bourgain's Problem 1.

### Label on the sheet

"Partial progress". The literature status stays OPEN. Both questions stay open.

### Public sentences that I accept word for word

> For all finite sequences a_j, b_j in A(D)*, (Σ‖a_j‖²‖b_j‖²)^{1/2} ≤ C E‖Σ ε_j a_j⊗b_j‖ in A(D²)*, where E is the mean over all signs ε_j = ±1 and C is an absolute constant; for functionals of tensor rank at most k the cotype 2 inequality holds with the constant C(1+log k).

> This is partial progress only: the same inequality with a constant that does not depend on k is equivalent to cotype 2 of A(D²)*, and both questions (cotype 2 and finite cotype) stay open.

Conditions for their use. The credit to Kislyakov (1981: multiples of characters) and Bourgain (1984 and 1985: point 1) must stand next to
them. The text must also say that the proof was written and checked by AI systems and that no human expert has checked it. Where the
idea of the proof is described, this sentence (or one with the same content) must be added:

> The proof follows the scheme of Kislyakov's proof (1987) of an extension theorem of Bourgain for one fixed reflexive subspace. The step that we have not found in the literature is an inequality for random signs and changing subspaces (Proposition 4).

The constructor's `SHEET-TEXT.md` (version of 13:27 UTC) describes the theorems correctly and contains the credit for the results and the
warning. It needs three changes: the credit for the scheme (paragraph "Idea of the proof"), the pointer to Bourgain–Davis (Section 1,
Corollary 1.4), and the item on Pisier (1992) from 5.3. Items (4)–(6) of 5.3 are optional.

`CHANGES.md` (13:58 UTC) has two entries, and both are correct (they are my point 3 and the set `E` in fix 4). I did not audit the paper in
`papers/` or `CONSTRUCTOR-2.md`. A text search in the paper (version of 13:37 UTC) shows that the false sentences of points 2 and 3 are not
there, but the pointer to Bourgain–Davis is still wrong, and Kislyakov (1987) and Déchamps-Gondim (1985) are not in the list of references.

### What I could not check

* Page images of Trans. AMS 286 and of Pisier (1992). The servers block automatic downloads, so I read OCR texts. The page number of
  Pisier's Problem 8.5 is not verified. For Trans. AMS 286 the statements of Theorem 5.1 (without the dependence of the constant) and of
  Corollary 6.2 are confirmed by page images of Déchamps-Gondim (1985), pp. 176–177.
* Kislyakov, "Interpolation involving bounded bianalytic functions", Oper. Theory Adv. Appl. 113 (2000) 135–149. I saw only the abstract and
  the list of references. The abstract announces applications to "free interpolation by Fourier coefficients of bounded bianalytic
  functions", so an extension of Bourgain's Corollary 6.2 could be there. **This is the source to look at before novelty is claimed.**
* Bourgain, Israel J. Math. 77 (1992) 165–185: abstract, first two pages and references only (Hardy spaces on the complex ball). Linear and
  Complex Analysis Problem Book 3 (Lecture Notes in Math. 1573), Chapter 1: list of contents only. Nothing in these parts mentions the
  cotype of `A(D²)*`.
* The proofs in the two arXiv papers of December 2026.
* Novelty in the strict sense. A search that finds nothing is not a proof.

## 7. Comparison with the paper (version of 15:20 UTC)

Added on 22 December 2026, 15:52 UTC. Sections 0–6 were not changed.
The paper and `SHEET-TEXT.md` were compared with the text that I audited (`audit/CONSTRUCTOR-frozen-1323.md`, sha256 `abf176d7…`).
Frozen copies: `audit/paper-1520/`, with the checksums in `SHA256SUMS`.

| File | sha256 |
|---|---|
| `p047-cotype-dual-bidisc-algebra.tex` | `088e241431e2c19a2753963c3f6aa627af01ab46bbee8d4c9843bcca16002d7b` |
| `p047-cotype-dual-bidisc-algebra.pdf` (17 pages) | `379f38eaf9bae1e923a88db778e165abdefb14b5ab981105a83e1ba39a496773` |
| `SHEET-TEXT.md` | `1e57a76e97b407a2f668172321f7f68237f85ae3bef9f8c58c588dea9321eeb1` |
| `CHANGES.md` | `f617069b5b0c927fbd47a9d9355899dc84cf81fa25a61b9e24c67556efa775be` |

### 7.0 Result

* **Statements and proofs.** All theorems, corollaries, lemmas and Proposition 4 have the same hypotheses, constants and order of
  quantifiers as in the audited text. Every proof as printed is correct. **The verdicts of Section 0 hold for the paper.**
* **New passages.** Section 4.6, the example for the sharpness of Lemma 1, and the sentence on the method of Kislyakov (1987) are correct.
* **One mathematical slip.** It is in the first example of Section 7. As printed, only `f_j = 0` satisfies the condition (a factor `π` is
  missing). No proof uses this example. This is Correction 1.
* **Corrections 2–5** (paper) and **Correction 6** (`SHEET-TEXT.md`) concern a pointer, one sentence on Lemma 3, and three sentences on
  sources.
* With Corrections 1–6 both texts can be used. They change no theorem, no proof and no constant, so they need no new audit.

### 7.1 How I compared

* I read the complete source twice and looked at all 17 printed pages. There are no undefined references and no overfull lines.
* A script extracted all formulas of both texts (1072 and 1298). I replaced the letters as listed in `CHANGES.md` and let the script list
  the remaining differences for Sections 1.3, 2, 3, 4.1–4.5, 5 and 6. I looked at every one of them. They are differences of notation, or
  intermediate steps that the paper writes out.
* I derived every inequality of Sections 1.3–7 again from the printed text.
* Scripts: `audit/scripts/paper_formulas.py`, `paper_compare.py`, `paper_fixes.py`. The last one checks that every old wording below
  occurs exactly once.

### 7.2 Statements and proofs, part by part

| Paper | Audited text | Result |
|---|---|---|
| Definition 1, Theorem 1, Corollaries 1.1 and 1.2 with proof | Section 1 | The same. |
| Corollary 1.3 with proof | Section 1 | The same statement. The proof is written out with an integer `k ≥ 1`, and the case without such a `k` is treated. Correct. |
| Definition 2, examples (i), (ii) | Sections 1 and 6 | The same. One wrong pointer (Correction 2). |
| Theorem 2, Corollary 2.1 with proof | Section 1 | The same. |
| Theorem 3 | Sections 1 and 7 | Now stated for all `H(ε) ∈ L^p(T²)`, as in the remark after the old proof. The step uses Fejér kernels and `E\|H∗k\| ≤ (E\|H\|)∗k` for `k ≥ 0`. Correct. |
| Corollary 3.1 | Section 1 | The same. Two inequalities are now in one line. |
| 2.1–2.4: two facts, Lemmas 1, 2, 3 | 2.0–2.3 | The same constants and exponents. |
| Section 3: Proposition 4 with proof | Section 3 | The same: `63/64 ≤ q < 1`, exponents `4(1−q)`, `1/16`, `15/16`, constants 15 and 30, `C_1 = 30C_4`, `T = C_7R⁴`. |
| 4.1–4.5: proof of Theorem 1 | 4.0–4.4 | The same choice `1−q = (192 s(1+log K))^{−1}`. The final constant is printed as `192 C s(1+log K)`. |
| 4.6: one functional | – | New, correct: 7.3 (a). |
| 5.1–5.4: proof of Theorem 2 | 5.0–5.4 | The same choice `1−q = (192 r′(1+log H))^{−1}`. The final constant is printed as `384 C r′(1+log H)`. |
| Section 6: Lemma 5, proofs of Theorem 3 and Corollary 3.1 | Section 7 | The same. |
| 1.4: what remains open | 8.1, 8.2 | Correct. The two consequences for a space without finite cotype are now stated separately (item 30 of Section 3). The second one holds for all `n`: if `B = e^{c√n/C_0−C} < C_0`, use Corollary 2.1 with `max(B,1)` in place of `C_0` and with `K = 1`. |
| Section 7: where the method stops | 8.4 | Correct except for the first example (Correction 1). |

### 7.3 Passages that I had not seen in this form

**(a) Section 4.6 (one functional). Correct.**

1. For `n = 1` we have `λ_1 = 1` and `Λ = M = ‖f‖_*`. So (4.5) and (4.4) give `∫‖c^x‖_E dx ≤ C∫𝒮 dx ≤ C(1−q)^{−1}‖f‖_*` with `(1−q)^{−1} = 192 s(1+log K)`. This is (4.6).
2. The left side of (4.6) is the norm of `𝓡f` in `L¹(T;W)`, which is the projective tensor product of `L¹(T)` and `W`. The natural map from `L¹(T)` to `A(D)*` has norm at most 1 and maps `H¹_0` to 0. So the norm of `f` in the projective tensor product of `A(D)*` and `W` is not larger.
3. The lifts of `c` with finite norm in (4.1) form a coset of `H¹_0 ∩ L^r(V^{1−r}dy)`. This subspace is closed, because the `L¹` norm is at most the norm in (4.1) (Hölder's inequality and `∫V = 1`). By (4.1) the coset depends linearly and continuously on `c ∈ W`. In a uniformly convex space the element of smallest norm in a coset of a closed subspace is unique and depends continuously on the coset. So `(x,y) ↦ c̃^x(y)` has a measurable version.
4. Definition 2 holds with `dm = dx`, `dν = V dy`, `ψ(x,y) = c̃^x(y)/V(y)` and `r = s′`. The integral there is `∫(∫|c̃^x|^r V^{1−r}dy)^{1/r}dx ≤ 4K∫‖c^x‖_E dx ≤ 4CKs(1+log K)‖f‖_*`.
5. `log K′ ≤ C_s(1+log K)`. So Theorem 2 with `r = s′` and the reduction in 4.1 give Theorem 1 with a constant `C_s(1+log K)`. The last sentence of 4.6 is right.

**(b) Sharpness of the constant in Lemma 1 (Section 7). Correct.** `R_−` keeps the terms `ϱ^k e^{−ik(x−σ)}`, `k ≥ 0`, of the Poisson kernel.
Their sum is `(1−ϱe^{−i(x−σ)})^{−1}`. The limit `ϱ → 1` is allowed, because `|1−ϱe^{is}|² ≥ ½|1−e^{is}|²` for `½ ≤ ϱ < 1`. With normalized
measure `|1−e^{is}| ≤ |s|` gives `(∫|1−e^{is}|^{−q}ds)^{1/q} ≥ π^{−1}(1−q)^{−1}`. The right side of Lemma 1 is `C(P,A)/(1−q)`, because `U ≡ 1`. So the
order `1/(1−q)` is sharp. (Exact value: `∫|1−e^{is}|^{−q}ds = Γ(1−q)/Γ(1−q/2)²`, which is about `1/(π(1−q))` for `q` near 1.)

**(c) What the method of Kislyakov (1987) gives for elementary tensors (Section 1.5, stated without proof). Correct.** The proof is Remark G in
`audit/EASY-VERSION.md`, with `a_j` and `b_j` exchanged. I read it again line by line. It gives the constant `C(1+log K)`.
There is also a short proof from Theorem 2. Let `A_j` represent `a_j` with `‖A_j‖_2 ≤ K`, and let the measure `μ_j` with `‖μ_j‖ = ‖b_j‖` represent `b_j`.
Use Definition 2 with `x` and `y` interchanged, `dν = dx`, `m = |μ_j|`, `ψ(x,y) = A_j(x)·(dμ_j/d|μ_j|)(y)`. The integral there is
`‖A_j‖_2‖b_j‖ ≤ K‖a_j⊗b_j‖`, because `‖a_j‖ = 1`. So `a_j⊗b_j` is `(2,K)`-dominated. (`K ≥ 1` holds, because `1 = ‖a_j‖ ≤ ‖A_j‖_2`.)

**(d) Three smaller passages. Correct.**

* *The statement for `p = 1` before Theorem 3.* It implies cotype 2 by Minkowski's inequality. It is indeed open; see Suggestion 1.
* *Section 1.5, uniformity by a direct sum.* The operator `(2^{−i}ρ_i)_i` is bounded. If it were `s`-summing with constant `γ`, then `4^i < π_i(ρ_i) ≤ π_s(ρ_i) ≤ 2^iγ` for all `i ≥ s`. This is false for large `i`.
* *Section 1.5, from Corollary 6.2 to an inequality with a constant.* The corollary is qualitative ("bounded if and only if"). The inequality with an absolute constant follows by the closed graph theorem.

### 7.4 Corrections (exact wording)

**Correction 1. Section 7, first paragraph.** With normalized measure the set `{|x−y|<δ}` has measure `δ/π`. So the printed condition gives
`‖f_j‖ ≤ ‖f_j‖/π`, that is, `f_j = 0`.

Old:

```latex
For example, suppose that $f_j$ is represented by a function $F_j$ with $|F_j(x,y)|\le\|f_j\|\,\delta^{-1}\one_{\{|x-y|<\delta\}}$. Then $f_j$ is $(r,\delta^{-1})$-dominated,
```

New:

```latex
For example, let $0<\delta<1$ and suppose that $f_j$ is represented by a function $F_j$ with $|F_j(x,y)|\le C\|f_j\|\,\delta^{-1}\one_{\{|x-y|<\delta\}}$. Then $f_j$ is $(r,C\delta^{-1})$-dominated,
```

**Correction 2. Example (ii) after Definition 2.** The last proof before this place is that of Corollary 1.3. The basis `e_i` is in the proof of
Corollaries 1.1 and 1.2.

Old:

```latex
be as in the last proof, with $d$ in place of $k$.
```

New:

```latex
be as in the proof of Corollary~\ref{cor:rank}, with $d$ in place of $k$.
```

**Correction 3. Section 1.6.** Lemma 3 is for the weights `w = |G_{g_0}|²`. Every weight has a majorant of this form; Section 2.4 says this correctly.
For a completely arbitrary weight the lemma is false. Example: on one half of `T` let `w = 1` and `X = 0`; on the other half let `w = η` and
`X = LT`. Let `L → ∞` and `L^{7/8}η → 0`. Then (2.3) and (2.5) give `1−ρ → 1` on the second half and `1−ρ → 0` in mean on the first half, so
`(1−ρ)(0) → ½`. But Jensen's inequality for `log|1−ρ|` gives `(1−ρ)(0) → 0`.

Old:

```latex
These cutoff functions are constructed in Lemma~\ref{lem:cutoff} for an arbitrary weight.
```

New:

```latex
Lemma~\ref{lem:cutoff} gives such functions for a majorant of any weight.
```

**Correction 4. Section 1.1.** Page 177 of Déchamps-Gondim speaks of cotype 2 and of Grothendieck's theorem, not of finite cotype.

Old:

```latex
are Problem~1 in \cite[Section~6]{Bo84b}; see also \cite[p.~177]{DG85}.
```

New:

```latex
are Problem~1 in \cite[Section~6]{Bo84b}; for cotype $2$ see also \cite[p.~177]{DG85}.
```

**Correction 5. Section 1.5, "Special elementary tensors".** Section 2 of Bourgain (1985) has the title "Results of Kisliakov on Fourier coefficients
of functions in the bidisc algebra", and p. 282 says that the theorem and its consequences "were proved by S.V. Kisliakov a few years ago". Bourgain
bases the proof on an interpolation inequality for the double Riesz projection. Kislyakov's own proof uses an inequality of the same kind (1981, Lemma 4,
p. 88). Bourgain does not say that his proof is new. The derivation in Trans. AMS 286, Section 6, from Corollary 6.2 is a different proof.

Old:

```latex
Bourgain gave other proofs in \cite[Section~6]{Bo84b} and \cite[Section~2]{Bo85}.
```

New:

```latex
Bourgain gave another proof in \cite[Section~6]{Bo84b}; see also \cite[Section~2]{Bo85}.
```

**Correction 6. `SHEET-TEXT.md`, (b3), first item.** The same reason. The inequality is derived on pp. 288–289.

Old:

```latex
Bourgain gives another proof in the paper of this sheet (Section~2, Corollary~4, pp.~282--283: the \(\ell^1\)-multipliers of \(A(D^2)\) are the square summable systems), and an extension (Proposition~7, p.~284,
```

New:

```latex
Bourgain presents this theorem in the paper of this sheet (Section~2, Corollary~4, pp.~282--283: the \(\ell^1\)-multipliers of \(A(D^2)\) are the square summable systems; the inequality on which the proof is based is derived in Section~4), and he gives an extension (Proposition~7, p.~284,
```

*Number of pages.* I compiled the paper with Corrections 1–5 in a scratch folder. It still has 17 pages, also with Suggestions 3–5. With
Suggestion 1 or 2 it has 18 pages. Then "17 pages" in `SHEET-TEXT.md` (a) must be changed.

### 7.5 Suggestions (optional)

**Suggestion 1. Before Theorem 3.** The words "it is open" have a source. By duality the statement for `p = 1` says: for all `φ_j ∈ A(D²)` with
`Σ|φ_j|² ≤ 1` there are `Φ_ε ∈ A(D²)` with `‖Φ_ε‖_∞ ≤ C` and `E ε_jΦ_ε = φ_j`. This is property (∗∗) of Kislyakov (1995), p. 65, for the span of the
Rademacher functions. By the same page it holds if and only if `A(D²)` satisfies Grothendieck's theorem and `A(D²)*` has cotype 2. For `A(D²)` the
first property implies the second (pp. 65–66). By p. 64 it is not known whether `A(D²)` satisfies Grothendieck's theorem. (Déchamps-Gondim, p. 177,
already says this in 1985.)

Old:

```latex
This would imply that $A(\D^2)^*$ has cotype $2$, and it is open.
```

New:

```latex
This would imply that $A(\D^2)^*$ has cotype $2$. By duality it is equivalent to Grothendieck's theorem for $A(\D^2)$; see \cite[pp.~65--66]{Ki95}. It is open.
```

**Suggestion 2. Section 1.5.** With 7.3 (c) the unproved sentence gets a proof.

Old:

```latex
We do not use this and omit the proof.
```

New:

```latex
We do not use this and omit the proof. The inequality also follows from Theorem~\ref{thm:dominated}, because $a_j\otimes b_j$ is then $(2,K)$-dominated.
```

**Suggestion 3. Beginning of Section 4.** In Déchamps-Gondim, pp. 179–180, the correction term is analytic in the projected variable, so it
disappears after the projection. In (4.2) it only vanishes as a functional on `A(D²)`. The observation that after the projection it lies in `H¹_0`
for each fixed value of the projected variable is due to Kislyakov (1987, p. 148, first lines).

Old:

```latex
correspond to the part of his proof that is due to Bourgain \cite[pp.~177--180]{DG85}.
```

New:

```latex
correspond to the part of his proof that goes back to Bourgain \cite[pp.~177--180]{DG85}; the first claim in \eqref{eq:slices} is due to Kislyakov \cite[p.~148]{Ki87}.
```

**Suggestion 4. Reference [Ki81].** Use the English title of Math-Net, as in `SHEET-TEXT.md`.

Old:

```latex
functions that are analytic in the disc and in the bidisc}
```

New:

```latex
functions that are analytic in the disc and bidisc}
```

**Suggestion 5. Provenance.** Only if nothing except the wording listed here is changed.

Old:

```latex
line by line, in an earlier version of this text, and found no gap.
```

New:

```latex
line by line, in an earlier version of this text, found no gap, and compared the statements and proofs of the paper with that version.
```

**Suggestion 6. `SHEET-TEXT.md`, (a), end of "More general families".** The statement for `p = 1` implies cotype 2, but by Suggestion 1 it is
formally stronger. "Corresponds" says too much.

Old:

```latex
The question on cotype 2 corresponds to \(p=1\).
```

New:

```latex
The analogous statement for \(p=1\) would imply that \(A(D^2)^*\) has cotype 2; it is open.
```

**Suggestion 7. `SHEET-TEXT.md`, (a), "Idea of the proof".** The order `1/(1−q)` is proved in the paper. The older sources give no formula for the constant.

Old:

```latex
with respect to the signs and \(y\), with a constant of order \(1/(1-q)\). This half of the scheme is due to Bourgain.
```

New:

```latex
with respect to the signs and \(y\). This half of the scheme is due to Bourgain; the paper shows that the constant is of order \(1/(1-q)\).
```

### 7.6 Credit and quotations, sentence by sentence

"Image" means that I read the place on an image of the page. "Text" means a machine-read text or the text layer of a PDF.

| Sentence in the paper | Source and place | Seen as | Result |
|---|---|---|---|
| 1.1: `A(D)*` has cotype 2 | Bourgain, Acta 152, Corollary 2.11 | text | covered |
| 1.1: quotation "This problem is open …" | Bourgain 1985, p. 285 | image | exact |
| 1.1: Problem 1 | Trans. AMS 286, Section 6 | text | covered: (a) cotype 2, (b) finite cotype |
| 1.1: "see also [DG85, p. 177]" | Déchamps-Gondim, p. 177 | image | only cotype 2: Correction 4 |
| 1.1: problem of Pisier | Adv. Math. 93, Problem 8.5 | text | covered |
| 1.5: extension theorem | Trans. AMS 286, Theorem 5.1; Déchamps-Gondim, Théorème 1.6, pp. 176–177 | text; image | covered |
| 1.5: simpler proof, dual form | Kislyakov 1987, pp. 146–148; 1991, Section 4.2 | image | covered |
| 1.5: remark after Problem 1 | Trans. AMS 286, Section 6 (it refers to Corollary 5.2) | text | covered |
| 1.5: operators into spaces of finite cotype | Acta 152, Corollary 2.8 | text | covered |
| 1.5: a reflexive subspace of `E` is isomorphic to a subspace of `L¹` and has type `p > 1` | Bourgain 1985, Proposition 13, p. 289; Déchamps-Gondim, p. 176, remark (Rosenthal) | image | covered |
| 1.5: multiples of characters | Kislyakov 1981, Theorem 4, p. 87 | image | covered |
| 1.5: "Bourgain gave other proofs" | Trans. AMS 286, Section 6; Bourgain 1985, pp. 282–283, 288–289 | text; image | Correction 5 |
| 1.5: tensors `e^{−imx}⊗b_m` | Trans. AMS 286, Corollary 6.2; Bourgain 1985, Proposition 7, p. 284; Déchamps-Gondim, Corollaire 1.8, p. 177 | text; image; image | covered |
| 1.5: example of Kislyakov | 1991, Theorem 4.3.5, pp. 74–75; ESI 711, Section 11 | image; text | covered, with all details (set `S`, norm 1, cotype 2 of the duals) |
| 1.5: Grothendieck's theorem | Kislyakov 1995, pp. 64, 65, 66 | image | covered |
| 1.5: the dual of the injective tensor product of `A(D)` and `X` has cotype 2 | Kislyakov 1995, Theorem 2 and the remark after it, p. 66 | image | covered |
| 1.5: quotation from the abstract | Kislyakov 2000, publisher's page | text | exact; I have not seen the paper itself |
| 1.6: the scheme and its first half | Kislyakov 1987, pp. 146–148; Déchamps-Gondim, pp. 177–180 | image | covered; Kislyakov himself gives this credit to Bourgain (p. 146) |
| 2.2: Lemma 1 | Déchamps-Gondim, Théorème 1.9, pp. 177–179; Bourgain–Davis, Corollary 1.4 | image; text | covered |
| 2.3: Lemma 2 and its proof | Bourgain 1985, p. 284; Déchamps-Gondim, pp. 179–180; Bourgain–Davis, Section 2 | image; image; text | covered |
| 2.4: majorants of general weights | Déchamps-Gondim, Théorème 1.2, p. 175; also Bourgain 1985, Theorem 1, p. 281 | image | covered |
| Section 4: the scheme; equivalence of the norms of `L¹/H¹_0` and `L^q/H^q_0` | Kislyakov 1987, Lemma 2, pp. 147–149; 1991, pp. 70–71 | image | covered; Suggestion 3 |

* The sentence "As far as we know, Theorems 1–3 and their corollaries are new" agrees with Section 5.
* The data of the 12 references (volume, year, pages) agree with the sources that I have.
* Déchamps-Gondim, p. 177, also says about dimension `n > 1`: "ces approches ne peuvent pas aboutir". This is about the methods of that text for the
  full statements. It does not contradict Theorems 1–3, which are for restricted families and are proved here. Nothing has to be changed.

### 7.7 Provenance, SHEET-TEXT.md, CHANGES.md

* **Provenance.** Correct as far as I can know it. The sentence on the attempt that "was stopped by the platform" is about work that I did not see. The coordinator should confirm it.
* **`SHEET-TEXT.md`, (a).** The two public sentences are word for word mine. All other sentences are covered by the theorems or by the sources in 7.6. In (1) and (2) the condition `K ≥ 1` is not written, but it holds automatically. Suggestions 6 and 7.
* **`SHEET-TEXT.md`, (b)–(e).** The French quotation in (b1) is exact (p. 177). (b1), (b2), (b4), (b5), (c), (d), (e) are covered. (b3) needs Correction 6. Its second item (complemented copy of `ℓ¹`, so the dual has no finite cotype) is Theorem 4.3.5 of the survey of 1991.
* **`CHANGES.md`.** All entries are correct, but the list is not complete. These differences from the audited text are missing:
  (i) in 1.5 the sentences with Bourgain 1985, Proposition 13, and Rosenthal's theorem, and the direct sum argument written out;
  (ii) the statement for `p = 1` before Theorem 3; (iii) the proof of Corollary 1.3 written out;
  (iv) the condition with `‖f_j‖` in the first example of Section 7 (the slip of Correction 1 came in here; the audited text has only the densities `δ^{−1}1_{|x−y|<δ}`).
  So the sentence "Section 4.6 and the example for the sharpness of Lemma 1 are the only new mathematical text" is not exact.

### 7.8 Bourgain's inequality for product measures (added on 22 December 2026, 16:40 UTC)

Objects: `NOTE-BOURGAIN-P9.md` (sha256 `0607f21e…`) and the paragraph "Product densities" in Section 1.5 of the public paper (sha256 `9083c297…`, 18 pages).
**The quotation is right:** I compared it with the page image of Astérisque 131, p. 285, where Proposition 9 is stated without proof. **The deduction is right:** the infimum in (iii) is at
most the norm of the functional, because `h/Φ` has no spectrum in `Λ` for a trigonometric polynomial `h ∈ 𝒵`; `Φα` and `ΦQα` represent the same functional; Khinchin, Minkowski and Hölder then
give `Λ ≤ C_θM^θ(KΛ)^{1−θ}`. The passage to densities that depend on `j` (factor `n²` inside `K`), Claims B and C of the note, and the cotype `q` inequality for elementary tensors, `q > 2`, are
also right. **The comparison with Theorem 2 is fair:** in Theorem 2 the densities may depend on `j`, the constant does not depend on `n`, and `K^κ` becomes `1+log K`; Corollary 1.1 is the end
point `q = 2`. No verdict changes. **The credit needs two changes.** (1) The first source is Bourgain, Trans. AMS 286 (1984), Proposition 4.4, pp. 327–328, and there the proof is given; so
"(1985)" must become "(1984)". (2) The estimate of `‖ΦQα‖_1` that the paper displays is in the proof of Proposition 5.4 of the same paper (p. 331), with the same function `Φ = Φ_1 ⊗ Φ_2`; what
the paper adds is the mean over the signs. (I read the text of 1984 as OCR. The page numbers follow from its page breaks; the printed number 336 on file page 24 confirms the count.) The exact old and new wording is D6 in Section 9 of
`AUDIT-CONSTRUCTOR-2.md`; it applies to the public paper, the sheet and the status files. **This was an omission of my audit:** the table in Section 5 lists Propositions 7, 8 and 10 of the paper of
1985, but not Proposition 9, which stands on the same page as the question.

### 7.9 What I could not check

* Page images of Trans. AMS 286, Acta Math. 152, Pisier (1992) and Bourgain–Davis (1986). I read machine-read texts of these four.
* Kislyakov (2000), except for the abstract. It is still the first source to look at before a stronger claim of novelty is made.
* Changes made to the paper or to `SHEET-TEXT.md` after 15:20 UTC. (At 15:48 UTC all four files still had the checksums above.)
