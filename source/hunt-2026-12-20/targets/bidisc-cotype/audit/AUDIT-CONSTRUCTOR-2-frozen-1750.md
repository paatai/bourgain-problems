# Hostile audit of `CONSTRUCTOR-2.md` (P047: where the logarithm comes from, and strips)

Referee: AI worker, 22 December 2026, 14:58–16:40 UTC. The same referee wrote `AUDIT.md` on the first report.
Section 13 (comparison of the final version of the paper) was added at 17:50 UTC. Sections 0–12 are unchanged.
Object: `CONSTRUCTOR-2.md`, sha256 `d0d745645b388559943006f5c74c720c6cbf7d5556d966ea45706504cb221db1`; frozen copy `audit/CONSTRUCTOR-2-frozen-1458.md`.
Base text (Lemmas 1, 3, Theorem 3, notation): `audit/CONSTRUCTOR-frozen-1323.md` (`abf176d7…`). Rules: `AUDIT_PROTOCOL.md`; no git, one core.

---

## 0. Verdict

**VALID WITH MINOR FIXES.** Theorem 4, Corollary 4.1, Theorem 5, Proposition 6 and Lemmas 6 and 7 are correct as stated, and their proofs are complete.
I derived every step again and found no gap. The fixes concern explanations, scope and credit (Section 8 of this report). None of the results answers a question of Bourgain.

The three most serious issues:

1. **Two explanations are false as printed.** 6.1 says that the price `log(1/δ)` is "an artefact of the fixed weight". By the text's own Proposition 6 the
   projection `R_-^x` loses `c·log(1/δ)` before any weight is chosen. 6.2 says that the logarithm "can only come from" scales on which the density of `y` given `x`
   changes with `x`. For a product density nothing changes with `x`, and the constant of the method is still `1+log K`. Both statements were copied into the
   draft of the paper (`draft/p047-v2.tex`, four places). They must be corrected there before publication (Section 9 of this report).
2. **Scope.** One common strip with one scale `δ` for all `f_j`; the factor `1+log K` stays, and for this method it is real. The general inequality that Theorem 4
   and Lemma 7 give together, with `log(1/δ)`, is already contained in Theorem 2. New inequalities are only Corollary 4.1 and Theorem 5.
3. **Credit.** Section 8 of the text says "No new source". The scheme of Steps 5–7 is Kislyakov's (1987), the outer function with the weighted projection is Bourgain's. Both must be named.

---

## 1. Claim as stated

Notation: `E = L¹/H¹_0`; `Λ = (Σ‖f_j‖²)^{1/2}`; `M = E‖Σε_jf_j‖` in `A(D²)*`; `(P_δg)(x,y) = g((1−δ)e^{ix},y)`.

* **Theorem 4.** `ϖ_x(y)` is a density of mass `≤ 1` for each `x`, with `ϖ_x ≤ Bϖ_{x'}` if `|e^{ix}−e^{ix'}| ≤ δ`. The `f_j` are represented by `F_j` with
  `∬|F_j|²ϖ^{−1} ≤ K²‖f_j‖²`. Then `Λ ≤ C(1+log B+log K)M + 2(Σ‖(ηf_j)∘P_δ‖²)^{1/2}` with some `η ∈ H^∞(T)`, `‖η‖_∞ ≤ C_0`.
* **Corollary 4.1.** `b` inner, `b(0) = 0`, `σ = b` or `σ = b̄`. If `F_j = 0` for `|e^{ix}−σ(y)| ≥ δ` and `(δ∬|F_j|²)^{1/2} ≤ K‖f_j‖`, then `Λ ≤ C(1+log K)M`.
  `C` does not depend on `δ`, `b`, `n`.
* **Theorem 5.** If `E|F(ε;x,y)| ≤ V(y)P_{z(y)}(x)` with `z ∈ H^∞`, `‖z‖_∞ < 1`, then `Λ ≤ C∫V`.
* **Proposition 6.** For one functional (`n = 1`) with `‖f‖ = ‖F‖_1 = 1` and `∫|F(x,y)|dy = 1` one can have `‖(R_-^xF)(x,·)‖_E ≥ c·log(1/δ)` for every `x`.

## 2. Does it answer the question of the sheet?

No. Cotype 2 and finite cotype of `A(D²)*` stay open, and the text says so. The new inequality concerns a special class. For general families nothing follows,
because the class depends on one common density with one scale. Theorem 4 alone does not give an inequality without the coarse term.

---

## 3. Step-by-step check

The places are those of `CONSTRUCTOR-2.md`. "R 4.1" means Section 4.1 of this report.

1. Section 1, Definition 3: **OK.** (1.1) forces `F ∈ L¹` and `‖f‖ ≤ ‖F‖_1 ≤ K‖f‖`. The pointwise bound implies (1.1). Norms on `A(D²)` and `H^∞(D²)` agree (`σ_NF → F` in `L¹`).
2. Theorem 4, text after it: **OK.** `E‖Σε_j(ηf_j)∘P_δ‖ ≤ C_0M`, because `g ↦ η·P_δg` has norm `≤ C_0`.
3. (1.3) from the pointwise bound: **OK.** `{x: |e^{ix}−σ| < δ}` has measure `(2/π)arcsin(δ/2) ≤ δ/3`. So (1.3) holds with `K` itself, not only with `CK`.
4. Lemma 6: **OK.** `q ≥ 7/8`. Lemma 3 needs only `∫Xw = ∫|a| < ∞`; no lower bound for `w`. With `T = (2C_1H)^{16/7}` one has `T^{1−q} ≤ exp((2/7)max(1, log 2C_1))`.
5. Lemma 7: **OK.** `F'` has `x`-frequencies `≤ 0`, `h'(x,·) ∈ H¹_0` a.e. (a) `‖κ‖_1 ≤ δ·δ^{−1/2}(2δ)^{−1/2} = 2^{−1/2}`; (b) `|κ| ≤ (1−δ)/δ ≤ 1`; (c) copy of `E`. (2.1) follows.
6. 3.0, reductions: **OK.** After truncation the functionals are `2K`-dominated. The errors are absorbed because `M > 0`. "Regular" holds with `(1+2π)² = 53 ≤ 100`.
7. Step 1: **OK.** `∫_I u/U ≤ Cδ`; (3.1) for regular `κ`; (3.2) by Jensen. `Ψ^s ∈ H^∞` for all real `s`, since `1 ≤ |Ψ| ≤ 1+‖u‖_∞/M`.
8. Step 2 (i): **OK.** See R 4.1.
9. Step 2 (ii): **OK.** See R 4.1.
10. Step 2 (iii), (3.4): **OK.** `|1−ϱe^{−is}| ≥ max(δ, |s|_*−δ) ≥ (δ+|s|_*)/3`. The constant 3 is attained for `δ = 1`, `s = π`.
11. Step 3: **OK.** See R 4.2.
12. Step 4, (3.5): **OK.** See R 4.2.
13. Step 5, (3.6): **OK.** For a.e. `x` there are finitely many `ε`. `E L_ε² = 𝔎(x)²` by orthogonality of the signs. Kahane with `q ≥ 7/8`.
14. Step 6, (3.7): **OK.** See R 4.3. No power of `B` enters.
15. Step 7: **OK.** `H` depends only on `B, K`. The factor 2 in (1.2) comes from absorbing `Λ/2`.
16. 4.0: **OK.** `b`, `b̄` preserve the measure. `ϖ` is `δ`-regular with `B = 4`. On the strip `ϖ^{−1} ≤ 4δ/c_1`.
17. 4.1, (4.3): **OK.** On the segment between the two points `|ζ| ≤ 1−Lδ`, so the gradient is `≤ 1/(Lδ)`.
18. 4.2 (`σ = b`): **OK.** `g ↦ g(z(y),y)` is a contraction into `H^∞(dy)`. The signed sums are controlled by this bounded operator.
19. 4.3, low frequencies: **OK.** See R 4.4.
20. 4.3, high frequencies: **OK.** `t(1−t)^{k−1} ≤ 1/k`, so `|m(k)−m(k−1)| ≤ C(2^iN)^{−1}` and `‖κ_i‖_1 ≤ C`. (4.7) by the maximum principle. `Σ_{i≥i_0} e^{−2^{i−1}} ≤ C/(C_3K)`.
21. 4.4: **OK.** See R 4.4.
22. Section 5: **OK.** See R 4.5.
23. Remark after Theorem 5: **OK.** For `p = e^{idx}`: the annihilator contains the functionals of degree `< d` in `x`. Fejér means give the equivalence with the cotype-2 question.
24. Proposition 6: **OK.** `R_-P_{ϱe^{iy}}(x) = φ(y−x)`; test function `e^{iNy}G(y−x)` with spectrum of `G` in `[−N,N]`; error `≤ δ^{−1}e^{−1/(2δ)} ≤ C`. The rank remark is right.
25. 6.1, first part of 6.2: **FALSE as printed.** Explanations, not used in a proof. Fixes 4, 5 in Section 8.
26. 6.3: **OK.** See R 4.6.
27. 6.4: **open, partly unproved.** (ii) asserts two cases without proof. Fix 8.
28. Header, item Theorem 5: **imprecise.** The header says "the cotype-2 inequality holds". The theorem bounds `Λ` by `C∫V`, and `∫V ≥ M`. Fix 3.

---

## 4. The six places to attack

**4.1. Step 2 and `η`.** *Does `𝓡` kill the lifting?* Yes. In (ii) the shifted radius does not occur: for a `y`-frequency `n ≤ 0` the coefficient `h_n(x)` has only
frequencies `≥ 1`, `Ψ^{−1/2} ∈ H^∞`, so `R_-(Ψ^{−1/2}h_n) = 0`. What follows are a convolution in `x` and a multiplication by a function of `x`; both act on each
`y`-frequency separately. The shifted radius enters only in (i), through `P_δ(Ψ^{1/2}g) = Ψ^{1/2}(ϱe^{ix})P_δg`. This holds because `Ψ^{1/2}g` is analytic in `x`; it would be
false for a non-analytic factor. The identity `1−(1−P_δ)R_- = (1−P_δ)(1−R_-)+P_δ` is correct. *Is `η` bounded by an absolute constant?* Yes: `|Ψ| ≥ 1` on `T` and
`|Ψ(ζ)| ≤ C` for `|ζ| ≤ ϱ` give `|η| ≤ C^{1/2}`. The bound (3.2) uses that `|Ψ|` has mean `≤ C` on every arc of length `δ`. This is the point of the definition of `U`.

**4.2. Step 3 and (3.5).** An arc `J` has normalised length `≤ δ`, so the angle from `x` to the centre is `≤ πδ`. One step of size `δ` covers an angle `≥ δ`. So four steps
are enough, and the factor is `B^{±4}`. In (3.5) the squares carry `B⁴`, hence `B²`; it enters the result only through `log H`. In the bound for `β` one writes
`r^{−2} = r^{−3/4}·r^{−5/4}`, and uses `Σ_Jr_{IJ}^{−3/2}ϖ_J ≤ w_I` and `Σ_Ir_{IJ}^{−5/2} ≤ C`. For `α` one needs `w_I ≥ cϖ_J` for the neighbours `J ⊂ 3I`; true, since `r_{IJ} ≤ 2`.
The moving weight causes no loss because the kernel of `(1−P_δ)R_-` is `O(δ/|s|²)`; with the kernel of `R_-` the sums over `J` would diverge logarithmically.

**4.3. Step 6.** On `I` the weight is the fixed function `w_I`, so Lemma 1 applies with the probability measure `P ⊗ W_I^{−1}w_Idy`. The function `F̂` is bounded, because `w_I ≥ 1` and
`|Ψ| ≥ 1`. Lemma 1 is used on all of `T` for a function supported in `3I`, and then only `x ∈ I` is kept; this is allowed. The normalisation at scale `δ` is enough:
`|Ψ|^{−1}u² ≤ Uu`, `∫_I|Ψ| ≤ Cδ`, and `U` is comparable on `3I`. The constant `C/(1−q)` is that of Lemma 1; it does not contain `B`. Check E showed a slow growth in `1/δ` for `q = 0.8`;
a longer run (`δ` down to `1/512`) shows saturation between 1.0 and 1.2.

**4.4. Corollary 4.1, order of the constants.** `c_1`, `C_0` and all constants `C` are fixed first. Then `C_3` is chosen by `2C/C_3 ≤ 1/2`. `L` and `N` depend on `C_3, K, δ`; `H` occurs only
inside Theorem 4. There is no circle, because the constant `C` in (4.2) does not depend on `C_3`. If `Lδ > 1/2`, (2.1) finishes the proof. The single errors in (4.3), (4.4), (4.7)
are used only in `ℓ²`-sums over `j`. Every bound for signed sums comes from a bounded operator on `A(D²)` (`P_δ`, `S`, `V_N`, `T_i`, multiplication by `η`) or from the test function
`e^{iNx}θ(y)`. For `σ = b̄`: `z^kb^N = (1−Lδ)^kb^{N−k}` with `N−k ≥ 1`, so the product is in `H^∞`; `|(e^{it}b)^N−1| ≤ Nδ ≤ 2/L`; and `NLδ ≥ 1` gives the decay `e^{−2^{i−1}}` for the high
frequencies. The kernels `V_{N'}` have norm `≤ 3` for every real `N' > 0`.

**4.5. Theorem 5.** *Reduction:* `V|Θ| ≤ min(V+η, R)`; `log|Θ| → 0` in `L¹` as `R → ∞`, hence `Θ → 1` in measure, and `∬|F_j||1−Θ| → 0`. *Projection:* `pΦ_0^{−1} ∈ H^∞(D²)`, so multiplication by
`Φ^{−1}` maps bounded elements of `𝒵` into `𝒵`; Theorem 3 with `p = 2` applies to bounded `H(ε)` by the remark after its proof. *"The rest lives on the graph":* `G_jp = Φ_0(1−𝒦)(Φ^{−1}F_j)`
vanishes as a functional, and `g−g(z(y),y) = p·r` with `r ∈ H^∞(D²)`. So `G_j` acts only through `g(z(y),y)`, which gives an isometric copy of a subspace of `E`. Correct. The constant does not depend on `z`.

**4.6. Section 6.3.** The argument is right. It gives more than the text says. For arbitrary `f_1, …, f_n ≠ 0` take `‖F_j‖_1 ≤ 2‖f_j‖` and `ϖ = n^{−1}Σ|F_j|/‖F_j‖_1`. Then `|F_j| ≤ 2n‖f_j‖ϖ`, so
the hypothesis gives `Λ ≤ C_{2n}M` for **every** `n` functionals. Hence `C_K = O((1+log K)^a)` would give cotype `q` for all `q > 2` (count the `f_j` with `‖f_j‖ ≥ t`). *Is it known?* I found no source with
this statement. The device (average of the densities, then a common density) is the standard change of density of Maurey. Do not claim the remark as new.

---

## 5. Second proof of Corollary 4.1

`audit/STRIPS-SECOND-PROOF.md` contains a second proof, on one page. It uses the operator `𝓡h = Ψ^{1/2}p^{−1}R_-^x(pΨ^{−1/2}h)` with `p = e^{ix}−ϱb(y)` or `p = 1−ϱe^{ix}b(y)`.
It needs neither Theorem 4 nor Lemma 7 nor the constants `C_3, L, N`, and it does not need the support condition: `∬|F_j|²P_{ϱσ(y)}(x)^{−1} ≤ K²‖f_j‖²` is enough.
This confirms the statement by another route. It is part of this audit, written with knowledge of the text (the author's log contains a similar idea for `σ = b`).
It is **not** an independent reconstruction, and nobody else has checked it.

## 6. What else I found

1. **Proposition 6 can be strengthened: no choice of `Ψ` avoids the loss.** Let `F(x,y) = P_ϱ(x−y)e^{−iNy}` be the function of Proposition 6, let `Ψ` be outer with `|Ψ| ≥ 1`, `∫|Ψ| ≤ C`, and let
   `c^x(y) = Ψ^{1/2}(x)R_-^x(Ψ^{−1/2}F)(x,y)`. Since `R_-^x(Ψ^{−1/2}(x)P_ϱ(x−y)) = Ψ^{−1/2}(ϱe^{iy})φ(y−x)` with `φ(s) = (1−ϱe^{is})^{−1}`, the proof in the text gives `∫‖c^x‖_Edx ≥ (1/3)I − C`,
   where `I = ∬|Ψ(x)|^{1/2}h(y)^{−1}|φ(y−x)|dxdy` and `h(y) = |Ψ(ϱe^{iy})|^{1/2}`.
   Since `h ≤ P_ϱ*|Ψ|^{1/2}` and `P_ϱ*|φ| ≤ C|φ|`, we have `CI ≥ ∬h(x)h(y)^{−1}|φ(y−x)|`, and by symmetry and `t+1/t ≥ 2` this is `≥ ∫|φ| ≥ c·log(1/δ)`. The choice of the lifting does not matter,
   because it changes `c^x` only by elements of `H¹_0`. The same loss occurs for the normalised indicator of the strip in place of `P_ϱ` (check (iii)).
2. **The factor `1+log K` in Theorem 4 is real for its method.** A functional of the type of Proposition 6 on a finer scale `δ' < δ` is `K`-dominated by the density of scale `δ` with `K ≈ (δ/δ')^{1/2}`.
   Its slices have `∫‖c^x‖_E ≈ log(δ/δ')` (check H, last row).
3. **The general bound with `log(1/δ)` is not new.** `δ`-regularity gives `ϖ_x(y) ≤ (πB/δ)V(y)`, `V = ∫ϖ_{x'}dx'`. So the `f_j` are `(2, K(πB/δ)^{1/2})`-dominated by a product density, and
   Theorem 2 gives `C(1+log K+log B+log(1/δ))`. The value of Theorem 4 is that it separates the scales.

## 7. Computations

One core; the first three scripts together take 41 s, and a second run gave identical output. Scripts and outputs are in `audit/scripts/`. These are sanity checks, not parts of a proof.

* `constructor2_checks.py`: (3.4) and "regular" (A: 3.000 and 51.2); Step 2 (i), (ii) (B: errors 3.2e−15, 1.7e−15); `L¹` norms in Lemma 7 and (4.6) (C: 0.54, 0.54, 0.39); the norm in (3.5) with the true moving weights for couplings on
  several scales (D: 0.78–0.92 for `δ = 1/4, …, 1/128`); (3.7) (E); 4.3 for a Blaschke product of degree 2 (F: analytic up to 3e−15, sup norm 0.48); Theorem 5 (G: 3e−17); the loss of the first step (H).
* `prop6_every_psi.py`: item 1 of Section 6 for 40 outer functions `Ψ` per `δ`: `I/∫|φ| ≥ 1.00`; the strip indicator: 1.58, 2.00, 2.43, 2.87, 3.31 for `δ = 2^{−2}, 2^{−4}, …, 2^{−10}`.
* `strips_second_proof.py`: the identities (S2), (S3) of the second proof (errors `≤ 1e−15`) and the bound (S6).
* The author's `num/check_strips.py` was run again in `/tmp`: identical output.
* `constructor2_fixes.py`: reads Sections 8 and 9 of this report and confirms that every old text occurs exactly once in its file. With D1–D7 a scratch copy of the draft compiles without errors, undefined references or overfull boxes (26 pages); with D3 and D6 the same holds for the public paper (18 pages).

---

## 8. Corrections to `CONSTRUCTOR-2.md`

Nos. 4 and 5 correct false sentences. Nos. 1, 2, 3, 7, 8 are needed for a correct description. No. 6 and the last item are optional.

1. Header, Theorem 4. Old: "The fixed weight of 4.2 in `CONSTRUCTOR.md` is replaced by a weight that moves with $x$."
   New: "Two things are changed in the proof: the fixed weight of 4.2 in `CONSTRUCTOR.md` is replaced by a weight that moves with $x$, and the projection $R_-^x$ by $(1-P_\delta)R_-^x$, whose kernel decays faster. By Proposition 6 the first change alone is not enough."
2. Header, Corollary 4.1. Old: "So for this class the loss disappears."
   New: "So for this class the loss $\log(1/\delta)$ disappears; the factor $1+\log K$ remains."
3. Header, Theorem 5. Old: "then the cotype-2 inequality holds with an absolute constant (short proof from Theorem 3)."
   New: "then $(\sum\|f_j\|^2)^{1/2}\le C\int V$ with an absolute constant $C$ (short proof from Theorem 3). This is the cotype-2 inequality if $\int V\le C\,\mathbf E\|\sum\varepsilon_jf_j\|$."
4. 6.1. Old: "Corollary 4.1 shows that this price is an artefact of the fixed weight."
   New: "Corollary 4.1 shows that this price is an artefact of the method. It has two causes: the projection $R_-^x$ on all $x$-scales at once (Proposition 6), and the fixed weight. The proof of Corollary 4.1 removes both."
5. 6.2. Old: "The logarithm can only come from those $x$-scales on which the conditional density of $y$ given $x$ changes with $x$. On such scales each dyadic scale costs at most a constant (Lemma 7)"
   New: "If the conditional density of $y$ given $x$ changes with $x$ only on scales $\ge\delta$, then the $x$-scales below $\delta$ cost only the factor $C(1+\log B+\log K)$. Each dyadic scale above $\delta$ costs at most a constant (Lemma 7)"
6. (Optional.) After Theorem 4. Old: "for special couplings it can be estimated without loss:"
   New: "the resulting inequality with $C(1+\log B+\log K+\log\frac1\delta)$ also follows from Theorem 2, because $\varpi_x(y)\le\pi B\delta^{-1}\int\varpi_{x'}(y)\,dx'$. For special couplings the last term can be estimated without loss:"
7. Section 8. Old: "No new source."
   New: "The scheme of Steps 5–7 and Lemma 6 is that of Kislyakov, Zap. Nauchn. Sem. LOMI 157 (1987) 146–150; the outer function $\Psi$ with the weighted projection goes back to Bourgain (Déchamps-Gondim, Séminaire Bourbaki, exp. 623, Astérisque 121–122 (1985), pp. 177–180). Other sources:"
8. 6.4 (ii). Old: "are fine; for alternating sets $A$ I only know a constant that grows with the number of alternations."
   New: "should be fine, and for alternating sets $A$ I expect only a constant that grows with the number of alternations; no proof of these statements is written down." Do not quote 6.4.

Also optional: in 6.3 replace the last conclusion by the stronger one of 4.6 above, and call it a standard argument.

---

## 9. The version prepared for publication (`draft/p047-v2.tex`, sha256 `022b565f…`)

I compared Section 7 of the draft (`sec-strips.tex`, `7ee08db1…`) with the audited text, statement by statement and proof by proof.

* **Statements.** Definition 3, Theorem 4, Corollary 4.1, Lemmas 6, 7, Proposition 6: the same hypotheses, constants and order of the quantifiers. (4.2) is now claimed for every `θ ∈ (0,1]` (`θ = 1/C_3`); `C` does not
  depend on `θ`, and `θ` is chosen last. This is cleaner than the audited text.
* **Proofs.** The same, with small steps written out: `M > 0`, truncation uniform in `η`, "for `x ≠ t`" at the kernel, the estimate of `‖χ‖_1`, `N` an integer. All of these are right. `i_0 ≤ C(1+log K+log(1/θ))` is weaker than before and
  sufficient. The remark on finite rank after Proposition 8 is right: the change is `≤ ϱ^{k_0}/δ ≤ δ`.
* The list in `CHANGES.md` is complete for Section 7. All labels and citations of the draft are defined.
* Outside Section 7 the draft differs from the public paper only by the sentences listed in `CHANGES.md` (I read the complete difference), and the public paper differs from the version of 15:20 UTC only by my corrections and the credit of D6.
* The abstract, the sentences in 1.5, the Provenance, and the texts Z1–Z5, W1, W2 of `SHEET-TEXT-2.md` (`26bba3a9…`) are covered by Corollary 4.1.

**Before publication:** four sentences must be changed (D1–D4; reason: issue 1 in Section 0), a pointer to the origin of the scheme is missing (D5), and the first source of Bourgain's inequality for product measures is his paper of 1984 (D6).
D3 and D6 concern also the public paper `papers/p047-cotype-dual-bidisc-algebra.tex` (`9083c297…`).

* **D1** (Section 1.4). Old: "In Section~\ref{sec:strips} we show that in our estimates only those scales of $x$ contribute to it on which the density of $y$ for given $x$ changes with $x$, and that for functionals carried by a strip of width $\delta$ around the diagonal, or around the graph of an inner function or of its complex conjugate, the constant does not depend on $\delta$ (Corollary~\ref{cor:strips})."
  New: "In Section~\ref{sec:strips} we show two things. If the density of $y$ for given $x$ changes with $x$ only on the scales above $\delta$, then the scales of $x$ below $\delta$ cost only the factor $C(1+\log B+\log K)$, where $B$ measures the regularity of the density in $x$ (Theorem~\ref{thm:local}). For functionals carried by a strip of width $\delta$ around the diagonal, or around the graph of an inner function $b$ with $b(0)=0$ or of its complex conjugate, the cotype $2$ inequality holds with the constant $C(1+\log K)$, which does not depend on $\delta$ (Corollary~\ref{cor:strips})."
* **D2** (Section 7, first paragraph). Old: "We show that only those scales of $x$ contribute to the logarithm on which the density of $y$ for given $x$ changes with $x$. For functionals that are carried by a strip of width $\delta$ around the diagonal we get the cotype $2$ inequality with a constant that does not depend on $\delta$."
  New: "We show that the scales of $x$ below $\delta$ cost only the factor $C(1+\log B+\log K)$ if the density of $y$ for given $x$ changes with $x$ only on the scales above $\delta$; here $K$ and $B$ are the constants in Definition~\ref{def:regular}. For functionals that are carried by a strip of width $\delta$ around the diagonal we get the cotype $2$ inequality with the constant $C(1+\log K)$, which does not depend on $\delta$."
* **D3** (Section 8; the same sentence is in the public paper). Old: "The logarithm is the price for replacing it by a fixed weight."
  New: "In the proofs it is replaced by a fixed weight, and the constants are logarithmic."
* **D4** (Section 8). Old: "In this example the loss comes only from the fixed weight: by Corollary~\ref{cor:strips} the inequality holds with a constant that does not depend on $\delta$."
  New: "In this example the factor $1+\log(1/\delta)$ is not needed: by Corollary~\ref{cor:strips} the inequality holds with a constant that does not depend on $\delta$. The proof of that corollary changes both the weight and the projection in $x$. A weight that changes with $x$ would not be enough, because by Proposition~\ref{prop:loss} the projection $R_-^x$ alone can lose a factor $c\log(1/\delta)$."
* **D5** (Section 7.1, credit). Old: "The idea of the proof is the following. The kernel of $R_-$ decays only like $|x-t|^{-1}$."
  New: "The scheme of the proof is that of Section~\ref{sec:proof1}, which goes back to Bourgain and Kislyakov (see the beginning of that section). The new idea is the following. The kernel of $R_-$ decays only like $|x-t|^{-1}$."
* **D6** (first source; found while I checked `NOTE-BOURGAIN-P9.md`, see `AUDIT.md`, Section 7.8). Proposition 9 of Bourgain (1985), stated there without proof, is Proposition 4.4 of Bourgain, Trans. AMS 286 (1984), pp. 327–328, with proof.
  * (a) Abstract. Old: "it follows from an inequality of Bourgain (1985)." New: "it follows from an inequality of Bourgain (1984)."
  * (b) After Corollary 1.1. Old: "it follows from an inequality of Bourgain \cite[Proposition~9]{Bo85}." New: "it follows from an inequality of Bourgain \cite[Proposition~4.4]{Bo84b}."
  * (c) Section 1.5. Old: "an inequality of Bourgain for product measures \cite[Proposition~9]{Bo85} implies" New: "an inequality of Bourgain for product measures \cite[Proposition~4.4]{Bo84b}, stated again as \cite[Proposition~9]{Bo85}, implies"
  * (d) Section 1.5. Old: "This is not stated in \cite{Bo85}, so we give the argument." New: "This is not stated in \cite{Bo84b} or \cite{Bo85}, so we give the argument; its first part is as in the proof of \cite[Proposition~5.4]{Bo84b}."
  * (e) In the sheet, `project_status.yaml`, `problems.yaml` (and `README.md`), and in W1, W2 of `SHEET-TEXT-2.md`: "an inequality of Bourgain (1985)" becomes "an inequality of Bourgain (1984)".
    In the item "Product measures" of the sheet replace "for the twofold Riesz projection and product measures" by "for product measures, with a projection that replaces the twofold Riesz projection (with proof: Proposition~4.4, pp.~327--328, of his paper in Trans.\ Amer.\ Math.\ Soc.\ 286 (1984))".
* (Optional, D7.) Section 7.1. Old: "see \eqref{eq:scales}. For strips this loss does not occur."
  New: "see \eqref{eq:scales}. The resulting inequality with the constant $C(1+\log B+\log K+\log\frac1\delta)$ also follows from Theorem~\ref{thm:dominated}, because $\varpi_x(y)\le\pi B\delta^{-1}\int\varpi_{x'}(y)\,dx'$. For strips the loss $\log\frac1\delta$ does not occur."

With D1–D6 the label "audited, not independently reconstructed" may be used for the whole paper, including Section 7. I did not look at the pages of the PDF.

---

## 10. Novelty and credit

* **Local sources** (`refs/`, `audit/refs/`) and four web searches (16:01–16:12 UTC): nothing on strips, on localisation in `x`, or on the remark in 6.3. Recent neighbouring papers, none with this statement: Rutsky, *J. Math. Sci.* 284 (2024) 836–852; Kislyakov
  (2022, doi 10.1007/s10958-022-06216-w; 2024, doi 10.1007/s10958-024-07397-2); arXiv 2609.31542. Not accessible: Kislyakov 2000, beyond the abstract.
* **Closest earlier inequality.** For `μ` = Lebesgue measure the interpolation inequality for `R_-⊗R_-` (Bourgain, Trans. AMS 286 (1984), Corollary 4.3; Astérisque 131, Proposition 3, in the section on Kislyakov's results) gives, for functionals with (1.3), the constant `C_κ(Kδ^{−1/2})^κ` for every `κ > 0`. The argument is that of
  `NOTE-BOURGAIN-P9.md`. So the earlier results give an arbitrarily small power of `1/δ`, Theorem 2 gives a logarithm, and Corollary 4.1 gives a constant that does not depend on `δ`.
* **Tools.** Lemma 1: Bourgain; Bourgain–Davis. `Ψ` and the weighted projection: Bourgain. Cutoffs and return to `L¹/H¹_0`: Kislyakov (1987). New as far as I know: the combination of `(1−P_δ)R_-` with a weight that moves with `x` (Theorem 4), the treatment of the graph
  for `b̄` by the test functions `e^{iNx}θ(y)`, and the statements Corollary 4.1 and Theorem 5.
* Wording: "We did not find this in the literature that we could access." Not more.

## 11. Label and public sentence

**Label:** "partial progress (audited, not independently reconstructed)". Both questions stay open.

**A public sentence that I accept word for word:**

> Let 0 < δ ≤ 1 and K ≥ 1. If functionals f_1, …, f_n on A(D²) are given by integration against functions F_j that all vanish outside the strip |e^{ix}−e^{iy}| < δ (or all outside the strip |e^{ix}−e^{−iy}| < δ) and satisfy |F_j| ≤ K‖f_j‖/δ, then (Σ‖f_j‖²)^{1/2} ≤ C(1+log K) E‖Σε_jf_j‖ in A(D²)*, where E is the mean over all signs ε_j = ±1 and C is an absolute constant that does not depend on δ or n; both questions of Bourgain (cotype 2 and finite cotype of A(D²)*) stay open.

The form with `|x−y| < δ`, `|x+y| < δ` (angles modulo 2π) is also covered, because these sets are contained in the strips above.

## 12. What was not checked, and the strongest reasons to doubt

* Taken as known: cotype 2 of `L¹/H¹_0`, Kahane's inequality, Löwner's lemma, Kolmogorov's theorem, Maurey–Pisier, and the parts of the first report that I audited in `AUDIT.md`.
* Not checked: 6.4 (heuristics), the author's version 1, the PDF of the draft.
* The two proofs of Corollary 4.1 share Step 1, Lemmas 1, 3, 6 and the cotype 2 of `E`. An error there would hit both. I checked Lemmas 1 and 3 in `AUDIT.md` and again for the use made of them here.
* *Reason to doubt the value:* one strip has one scale. For a coupling on many scales Theorem 4 gives a loss that may grow with the number of scales, and this is where the open questions begin.

## 13. Comparison of the final version of the paper (added on 22 December 2026, 17:50 UTC)

| file (frozen copies in `audit/final-1750/`) | sha256 |
|---|---|
| `draft/p047-v2-final.tex` | `584f2c16dc6ae027885422505d4fe767d5386dd84de9a82f18ea76e814fdd686` |
| `draft/p047-v2-final.pdf` (27 pages) | `5943ec5fd6dab56c03fb394f352b465e67841b62d8da3fbf26665146346685c3` |
| `draft/CHANGES-V2-FINAL.md` | `e9e63e36a2ee2c14aa46a0d7d1a044716d0957ed53742243b3216814933b6907` |
| `SHEET-TEXT-2.md` | `2ed0c75bda69a4f79d95309761380cb55a4d1f4aae1b6ee53bf8fb29f95ade2f` |

**Verdict for exactly this version: VALID. No correction of the paper is necessary; it may be installed as it is.**
The label "partial progress (audited, not independently reconstructed)" may be used for the whole paper. Both questions of Bourgain stay open.
Outside the paper two texts for the status files need a change (13.5).

### 13.1 What changed

The script `audit/scripts/v2_final_compare.py` takes the draft that I had compared before (`022b565f…`) and enters D1–D5, D6 (a)–(d), D7 from the frozen report and E1, E2, E3, E5 from the list of changes, word for word.
The result is identical with the final version outside Section 7.5. So the list of changes is complete. Corrections 1–6 of `AUDIT.md`, Section 7, are also present (in the paper and on the sheet).

### 13.2 Proposition 8 with the new proof (Section 7.5), line by line

1. `‖F‖_1 = 1`, `f(e^{iNy}) = 1`: **OK.**
2. `R_-^x(e^{imx}P_{ϱe^{iy}}) = (ϱe^{iy})^mφ(y−x)` for `m ≥ 0`: **OK.** Take `k = −l−m` in the Poisson series.
3. (7.21): **OK.** The series of `Ψ^{−1/2}` converges in `L²`, `P_{ϱe^{iy}}` is bounded, `R_-` is continuous in `L²`. The formula shows `|𝓡F| ≤ |Ψ|^{1/2}/δ`, so `𝓡F` is integrable.
4. The first statement is the case `A = 1`: **OK.** A translation in `y` changes `e^{−iNy}φ(y−x)` only by a constant of modulus 1, so the norm does not depend on `x`.
5. Test function `g`: **OK.** Its frequencies lie between `1` and `2N−1`, and `‖𝓥_N‖ ≤ 3`. The multiplier is even, so `𝓥_N` can be moved to `φ_x`.
6. Coefficients `≤ (l+1)ϱ^l`: **OK**, because the coefficients of `Ψ^{−1/2}` have absolute value `≤ 1`. The sum is `≤ e^{−δN/4}(1−e^{−δ/2})^{−2}`, and `δ^{−2}e^{−1/(4δ)} ≤ 64e^{−2}`.
7. (7.22): **OK.** `|φ_x(y)| = ω(y)^{−1}|φ(y−x)|`. All terms are finite, because `ω ≥ 1`.
8. `P_ϱ*|φ| ≤ 3|φ|`: **OK**, every step; `‖φ‖_2² = (1−ϱ²)^{−1}`.
9. `ω ≤ P_ϱ*|Ψ|^{1/2}`: **OK.** This is the Poisson formula for `Ψ^{1/2} ∈ H²`.
10. Lower bound for `3I`: **OK.** Convolution is associative; then exchange the names of `x` and `y`. `∫|φ| ≥ (1/π)log(1/δ)`.
11. `𝓡F` represents `f`: **OK.** `F−𝓡F` is integrable, and for a.e. `y` it lies in `Ψ^{1/2}H²_0 ⊂ H¹_0`.
12. End: **OK.** The two bounds give `c_A = c·A^{−1/2}`.
13. Text after the proof: **OK.** `𝓡` does not change under `Ψ → Ψ/M`, and `∫|Ψ/M| ≤ 3`. For bounded `h ∈ 𝒵` and a `y`-frequency `≤ 0` the coefficient is a bounded function of `x` with frequencies `≥ 1`, so `𝓡` kills it.
    Therefore neither the choice of the lifting nor the choice of the representing function matters. The rank is `≤ N+1`; for rank `≤ k` choose `δ ≈ k^{−1/2}`.

The proof is complete. One limit must be named: the idea of the second statement comes from this audit (Section 6, item 1). The author wrote the proof and checked it, and I checked the written text. So I am not an independent referee for this statement.
No statement about cotype depends on it.

Numerical sanity check (`audit/scripts/prop8_final_check.py`, 6 s): the displayed steps for outer functions that are constant, smooth, have peaks, or have jumps, `δ = 1/2, …, 1/16`. No bound is violated. The largest value of `P_ϱ*|φ|/|φ|` is 1.26.
(7.21) holds up to `1e−14` for smooth `Ψ`. For `Ψ` with jumps the discrete function is not exactly analytic, and the difference decreases as the grid gets finer.

### 13.3 Text outside the proofs

* Abstract, 1.4, 1.5, first paragraph of Section 7, 7.1, Section 8, Provenance: every sentence is covered. The Provenance describes the audits correctly.
* The inequality with the factor `n^κ` is credited to Bourgain (1984), Proposition 4.4, in the abstract, after Corollary 1.1 and in 1.5. The paper of 1985 is named for it only as the place where the proposition is stated again. This is right.
  All other places with "1985" concern the questions and other results.

### 13.4 Compilation

`pdflatex` in a scratch folder: 27 pages, no warnings, no overfull boxes. The text of my PDF is identical with the text of the given PDF. I looked at the layout of all pages, and I read pages 1, 4, 5, 18, 19, 25–27 on the page image.

### 13.5 Sheet and status files

Z1–Z8 and W1 are covered. Every old text occurs exactly once in the installed file (17:47 UTC). Z1 contains the public sentence of Section 11 word for word. With Z1–Z8 the sheet has 5 pages and no overfull boxes; both YAML files parse. Two changes are needed:

**(1) W2.** `scripts/render_readme.py` replaces every `|` by `/`. The README would show "/x-y/ < δ" and "/F_j/ ≤ K‖f_j‖/δ". I overlooked this when I accepted W2 in Section 9. Other entries write `abs(...)`. Replace the new text of W2 in `SHEET-TEXT-2.md` by this one:

```yaml
    for n tensors, κ > 0, it follows from an inequality of Bourgain (1984). For the special class of functionals
    given by functions F_j that all vanish outside the strip abs(x-y) < δ and satisfy abs(F_j) ≤ K‖f_j‖/δ the cotype 2
    inequality holds with the constant C(1+log K), which does not depend on δ (added later, audited separately)'
```

**(2) `scripts/target_pages.py`, line 17** (this place is missing in `SHEET-TEXT-2.md`). `scripts/generate_collection.py` rebuilds `problems.yaml` from this file. Its entry P047 is older than `problems.yaml` and has no credit to Bourgain for the inequality with `n^κ`.
The next complete run would remove this credit and the sentence on strips. Old text (end of the line, exactly once in the file):

```python
(Bourgain, 1984 and 1985)",
```

New text:

```python
(Bourgain, 1984 and 1985). With an additional factor C_κ n^κ for n tensors, κ > 0, it follows from an inequality of Bourgain (1984). For the special class of functionals given by functions F_j that all vanish outside the strip abs(x-y) < δ and satisfy abs(F_j) ≤ K‖f_j‖/δ the cotype 2 inequality holds with the constant C(1+log K), which does not depend on δ (added later, audited separately)",
```

With these two changes both files contain the same text, and a scratch README shows the sentence correctly.

### 13.6 Not checked

The same as in Section 12, and: Kislyakov 2000 beyond the abstract; the paper of Bourgain of 1984 only as OCR.
