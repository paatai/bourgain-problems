# AUDIT: P047, cotype of the dual of the bidisc algebra

Hostile audit following `AUDIT_PROTOCOL.md`. Referee: AI worker (Grok Build), 22 December 2026.
Audited text: `audit/CONSTRUCTOR-frozen-1323.md`, sha256 `abf176d71313520ee6a06f65d599218de14095b029c34d542b2fbc324a4e9484` (checked).
State of this file: FINAL VERSION (14:49 UTC). A first complete version with the same verdicts was saved at 13:42 UTC.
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
