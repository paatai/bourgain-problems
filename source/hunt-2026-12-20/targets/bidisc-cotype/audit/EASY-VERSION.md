# What is easy and what is new in Theorem 1 (written by the referee)

Purpose: attack point 10 ("is it trivial or known?"). Two weaker versions of Corollary 1.2 are easy, and one case of Corollary 1.1
follows from published theorems or from their proofs.

1. *Degree in place of rank* (Remark D): constant `C(1+log N)` for functionals of degree `≤ N` in one variable. Five lines.
2. *One space `W` for all `j`* (Proposition E): constant `C(1+log(nk))` for `n` functionals of rank `≤ k`. Half a page.
3. *One of the two families is bounded in `L²`* (Remarks F and G): Corollary 1.1 with the constant `C(1+log K)`, where `K` is this bound.
   With a constant `C(K)` it follows from Bourgain, Trans. AMS 286 (1984), Theorem 5.1, by the method of his Corollary 6.2.

The proofs of Proposition E and Remark G follow the scheme of S. V. Kislyakov, "A simplified proof of a theorem of J. Bourgain on
extension of operators", Zap. Nauchn. Sem. LOMI 157 (1987) 146–150 (in Russian), pp. 147–149. I found this note after I had written
Proposition E. Section 4 of the audited text has the same scheme (see `AUDIT.md`, 5.2).

The new content of Theorem 1 and of Corollaries 1.1 and 1.2 is therefore that the space `W_j` may **change with `j`**, that the
constant does **not depend on the number `n` of functionals**, and that there is **no condition on the elements** `a_j, b_j`.
Proposition E is also a fallback: it does not use Proposition 4. Unrefereed.

Notation is that of `CONSTRUCTOR-frozen-1323.md`. `C, c` are absolute constants.

## Remark D (degree; trivial)

*Let `N ≥ 1` and let the `f_j` be polynomials whose `x`-frequencies lie in `{−N, …, 0}`. Then
`(Σ‖f_j‖²)^{1/2} ≤ C(1+log N) E‖Σ ε_j f_j‖`.*

*Proof.* Let `F(ε)` be polynomial lifts of `Σε_jf_j` as in 4.1, and let `V_N` be a de la Vallée-Poussin kernel, `V̂_N(m) = 1` for
`|m| ≤ N`, `= 0` for `|m| ≥ 2N`. The kernel `R_-V_N` has `L¹`-norm `≤ C(1+log N)`. Put `F'(ε) = (R_-V_N) *_x F(ε)`. Then
`‖F'(ε)‖_1 ≤ C(1+log N)‖F(ε)‖_1`, and for **every** `x` the function `F'(ε)(x,·)` is a lift of `Σε_jf_j(x,·)`, because an element of
`𝒵` with `x`-frequencies `≤ 0` has only `y`-frequencies `≥ 1`. The cotype 2 of `E` gives
`E∫|F'(ε)(x,y)|dy ≥ c(Σ‖f_j(x,·)‖_E²)^{1/2}`. Integrate in `x` and use Minkowski's inequality and `∫‖f_j(x,·)‖_E dx ≥ ‖f_j‖`. ∎

Consequence: the lower bound `exp(c√n/C_0 − 1)` in Corollary 1.3 is trivial for the *degree* of the `f_j` (in each variable).
Corollary 1.3 says it for the *rank*, which is stronger.

## Proposition E

*Let `W ⊂ A(D)*` be `(s,K)`-summing, `1 < s < ∞`, `K ≥ 1`, and let `f_1, …, f_n ∈ A(D)* ⊗ W` (the same `W` for all `j`).
Then `(Σ‖f_j‖²)^{1/2} ≤ C s (1+log K) E‖Σ ε_j f_j‖`. Consequently, for functionals of rank `≤ k` the constant
`C(1+log(nk))` holds.*

*Proof.* **Reductions.** By 4.0 we may assume that the `f_j` are polynomials and that `W` is a finite-dimensional space of
polynomials in `e^{−iy}`. There is a trigonometric polynomial `V ≥ 1/2` with `∫V = 1` such that every `c ∈ W` has a lift
`C_c ∈ c + H¹_0` with `(∫|C_c|^r V^{1−r})^{1/r} ≤ 4K‖c‖_E`, `r = s'`; this is (4.1). Let `w = |G_{√V}|²`. Then `w ≥ V`,
`∫w ≤ 2`, and `(∫|C_c|^r w^{1−r})^{1/r} ≤ 4K‖c‖_E` because `1−r < 0`. Let `1−q = (16 s(1+log K))^{−1}`, so `q ≥ 15/16`.

**Step 1.** *For `c ∈ W` and every bounded `a ∈ c + H¹_0`: `∫|a|^q w^{1−q} ≥ c_0 ‖c‖_E^q`, `c_0 > 0` absolute.*

Let `‖c‖_E = 1` and `σ = ∫|a|^q w^{1−q} ≤ 1`. Choose `ψ ∈ H^∞`, `‖ψ‖_∞ ≤ 1`, `∫cψ = 1`. Let `T ≥ 1` and let `τ, Z` be given by
Lemma 3 (`τ` is its `ρ`) for `w`, `X = |a|/w` and the height `T`. Then `|aτ| ≤ C min(|a|, Tw)`, `|1−τ| ≤ 15 min(1,Z²)` and
`∫Z^{7/4}w ≤ C ∫_{X>T}(X/T)^q w ≤ C T^{−7/8}`. As `C_c − a ∈ H¹_0` and `ψτ ∈ H^∞`,

    1 = ∫C_cψ = ∫aψτ + ∫C_cψ(1−τ),
    |∫aψτ| ≤ C T^{1−q} σ,
    |∫C_cψ(1−τ)| ≤ 4K (∫|1−τ|^s w)^{1/s} ≤ 60K (∫Z^{7/4}w)^{1/s} ≤ C_1 K T^{−7/(8s)}.

For `T = (2C_1K)^{8s/7}` the last line is `≤ 1/2`, so `σ ≥ c T^{−(1−q)} = c (2C_1K)^{−1/(14(1+log K))} ≥ c_0`.

**Step 2.** Define `M, F(ε), U_0, Ψ, 𝓡, a(ε), c_j^x` as in 4.1 and `𝓢(x) = (E∫|a(ε)(x,·)|^q w^{1−q}dy)^{1/q}`. The weight `w`
does not depend on `x`, so (4.3) holds: `∫𝓢 dx ≤ C(1−q)^{−1}M`. For a.e. `x` the function `a(ε)(x,·)` is a lift of
`Σ ε_jc_j^x`, and this sum lies in `W` **because `W` is the same for all `j`**. By Step 1, Kahane's inequality and the cotype 2
of `E`,

    𝓢(x) ≥ c (E‖Σ ε_jc_j^x‖_E^q)^{1/q} ≥ c (Σ‖c_j^x‖_E²)^{1/2}.

**Step 3.** By (4.2) and Minkowski's inequality

    (Σ‖f_j‖²)^{1/2} ≤ (Σ(∫‖c_j^x‖_E dx)²)^{1/2} ≤ ∫(Σ‖c_j^x‖_E²)^{1/2}dx ≤ C∫𝓢 dx ≤ C'(1−q)^{−1}M = C'' s(1+log K) M.

For rank `≤ k` let `W = Σ_jW_j`, `dim W ≤ nk`. By Auerbach `W` is `(2,nk)`-summing. ∎

## Remark F (what Bourgain's Theorem 5.1 gives)

*Let `a_j, b_j ∈ E`, `‖a_j‖_E = 1`, and suppose that every `a_j` has a lift `A_j ∈ L²(T)` with `‖A_j‖_2 ≤ K`. The `b_j` are arbitrary.
Then `(Σ‖b_j‖²)^{1/2} ≤ C(K) E‖Σ ε_j a_j ⊗ b_j‖`.*

*Proof.* Let `Ω = {±1}ⁿ` and `Y = span{ε_j ⊗ a_j} ⊂ L¹(Ω;E)`. For all scalars `c_j`

    c(Σ|c_j|²)^{1/2} ≤ E‖Σ c_jε_ja_j‖_E ≤ (E‖Σ c_jε_jA_j‖_2²)^{1/2} ≤ K(Σ|c_j|²)^{1/2}.

The first inequality is the cotype 2 of `E`. So `Y` is `CK`-isomorphic to `ℓ²_n`, and its type 2 constant is `≤ CK`. Theorem 5.1 says
that every operator `u: Y → H^∞` extends to the whole space with norm `≤ C(K)‖u‖`. Bourgain states it for `Y ⊂ E`; it holds for
`Y ⊂ L¹(Ω;E)` as well, because `E` is isomorphic to its infinite `ℓ¹`-sum (this is the first step of his proof of Corollary 6.2).
Choose `φ_j ∈ H^∞`, `‖φ_j‖_∞ ≤ 1`, `⟨φ_j,b_j⟩ = ‖b_j‖`, and `λ_j ≥ 0`, `Σλ_j² = 1`. Let `u(ε_j ⊗ a_j) = λ_jφ_j`. By the first inequality
`‖u‖ ≤ C`. The extension of `u` is given by operators `U_ε: E → H^∞`, `‖U_ε‖ ≤ C(K)`, with `E ε_jU_ε(a_j) = λ_jφ_j`. Each `U_ε` is a
functional on `E ⊗̂ E` of norm `≤ C(K)`. Hence

    Σλ_j‖b_j‖ = E⟨U_ε, Σ_jε_ja_j ⊗ b_j⟩ ≤ C(K) E‖Σ ε_ja_j ⊗ b_j‖.

Take the supremum over `λ`. ∎

For `a_j = e^{−ijx}` one has `K = 1`; this is Bourgain's Corollary 6.2 (1984) and Proposition 7 (1985). The proof uses only the first
inequality and that `Y` has some type `p > 1` with a constant that does not depend on `n`. For general normalised `a_j` this is false: if
the `a_j` are approximate point masses at different points, the spaces `Y` contain `ℓ¹_n` uniformly, and Theorem 5.1 cannot be applied.
By symmetry the roles of `a_j` and `b_j` can be exchanged. So Corollary 1.1 goes beyond Theorem 5.1 only when the type condition fails
for the normalised `a_j` and also for the normalised `b_j`. I read Theorem 5.1 and the proof of Corollary 6.2 in an OCR text only. Page
images confirm the statements (without the dependence of the constant): M. Déchamps-Gondim, Séminaire Bourbaki 1983/84, exp. 623,
Astérisque 121–122 (1985), Théorème 1.6 and Corollaire 1.8, pp. 176–177. Kislyakov (1987) proves the theorem again. Remark G does not
use it.

## Remark G (a direct proof with an explicit constant, by the method of 1987)

*Let `a_j, b_j ∈ E`, `‖b_j‖_E = 1`, and suppose that every `b_j` has a lift `B_j ∈ L²(T)` with `‖B_j‖_2 ≤ K`, `K ≥ 1`. The `a_j` are
arbitrary. Then `(Σ‖a_j‖²)^{1/2} ≤ C(1+log K) E‖Σ ε_j a_j ⊗ b_j‖`.* (The roles of `a_j` and `b_j` can be exchanged.)

*Proof.* By 4.0 we may assume that `a_j, b_j` are polynomials and `1/2 ≤ ‖b_j‖_E ≤ 1` (Fejér means; the lift `F_N * B_j` has `L²`-norm
`≤ K`). Let `M, F(ε), U_0, Ψ, 𝓡, a(ε)` be as in 4.1 for `f_j = a_j ⊗ b_j`, and `α_j = Ψ^{1/2}R_-(Ψ^{−1/2}a_j)`. Then
`𝓡(a_j ⊗ b_j) = α_j ⊗ b_j`, so `a(ε)(x,·) − Σ ε_jα_j(x)b_j ∈ H¹_0` for a.e. `x`. Also `α_j − a_j ∈ H¹_0`, so `∫|α_j|dx ≥ ‖a_j‖_E`.

**Step 1.** Let `1−q = (16(1+log K))^{−1}` and `𝓢(x) = (E∫|a(ε)(x,y)|^q dy)^{1/q}`. The proof of (4.3) with `w = 1` gives
`∫𝓢 dx ≤ C(1−q)^{−1}M`.

**Step 2.** *For a.e. `x`: `(Σ|α_j(x)|²)^{1/2} ≤ C𝓢(x)`.* Fix `x`. By homogeneity let `Σ|α_j|² = 1`. We may assume `𝓢 < 1`. Put
`f_ε = Σ ε_jα_jB_j` and `a_ε = a(ε)(x,·)`. Then `f_ε − a_ε ∈ H¹_0` and `E‖f_ε‖_2² = Σ|α_j|²‖B_j‖_2² ≤ K²`. Choose `ψ_ε ∈ H^∞`,
`‖ψ_ε‖_∞ ≤ 1`, with `∫f_εψ_ε = ‖Σ ε_jα_jb_j‖_E`. By the cotype 2 of `E`, `E∫f_εψ_ε ≥ c_1` with an absolute constant `c_1 > 0`. Let
`T ≥ 1` and let `ρ_ε, Z_ε` be the functions `ρ, Z` of Lemma 3 for `G = w = 1`, `X = |a_ε|` and the height `T`. As `q ≥ 7/8`,

    |a_ερ_ε| ≤ C min(|a_ε|,T) ≤ C T^{1−q}|a_ε|^q,   |1−ρ_ε|² ≤ C Z_ε^{7/4},   ∫Z_ε^{7/4} ≤ C ∫_{|a_ε|>T}(|a_ε|/T)^{7/8} ≤ C T^{−q}∫|a_ε|^q.

Since `f_ε − a_ε ∈ H¹_0` and `ψ_ερ_ε ∈ H^∞`, we have `∫f_εψ_ε = ∫a_εψ_ερ_ε + ∫f_εψ_ε(1−ρ_ε)`. Take the mean over `ε` and use the
Cauchy–Schwarz inequality:

    c_1 ≤ C T^{1−q}𝓢^q + C K (T^{−q}𝓢^q)^{1/2} ≤ C T^{1−q}𝓢^q + C_2 K T^{−7/16}.

For `T = (2C_2K/c_1)^{16/7}` the last term is `c_1/2`, and `T^{1−q} ≤ C`. So `𝓢 ≥ c`.

**Step 3.** By Minkowski's inequality
`(Σ‖a_j‖²)^{1/2} ≤ (Σ(∫|α_j|dx)²)^{1/2} ≤ ∫(Σ|α_j|²)^{1/2}dx ≤ C∫𝓢 dx ≤ C(1+log K)M`. ∎

*Arbitrary `b_j`.* Let `λ_j = ‖a_j‖(Σ‖a_i‖²)^{−1/2}`. The indices with `λ_j² < 1/(4n)` carry at most a quarter of `Σ‖a_j‖²` and can be
dropped. With the weight `w` of 4.2 in place of 1 the other `b_j` have lifts with `(∫|B_j|²w^{−1})^{1/2} ≤ C/λ_j ≤ C√n`, and the same
proof gives the constant `C(1+log n)`. Proposition 4 removes the `n`.

## Comments

* With one common `W` this is a quantitative form of Bourgain, Trans. AMS 286 (1984), Theorem 5.1 and Corollary 5.2 (one fixed
  reflexive subspace; there the dependence of the constant on the subspace is not computed). Step 2 of Proposition E is the argument
  of Kislyakov (1987), pp. 147–148, with the weight `w(y)dy` in place of `dy`. Step 1 takes the place of his Lemmas 2 and 3.
* For elementary tensors (`k = 1`) Proposition E gives `C(1+log n)`. Corollary 1.1 has no `n`. This needs an inequality that treats
  different spaces `W_j` in one weight, with a loss that can be summed over the level sets `J_m`. That is Proposition 4.
* Using the weight of 4.2 (`v = 1+Σλ_j²V_j`) and Step 1 separately for each `j` gives only `K_j = Kλ_j^{−2/s}` in place of `K`,
  and again a factor `log n` for very different or very small `λ_j`.
