# A second, independent proof of Proposition 4 (written by the referee)

Purpose: Proposition 4 is the new step on which Theorems 1 and 2 rest. This file proves it again, in a slightly
stronger form, by an argument that does not use Lemma 2, Step 1, Step 2, Step 3 or Step 4 of the audited text.
Only Lemma 3 (analytic cut-offs) is used. It is a check, not a repair: the constructor's own proof was found
correct as well (see `../AUDIT.md`, section 3). Unrefereed.

Notation is that of `CONSTRUCTOR-frozen-1323.md`. `H_0` denotes the bounded analytic functions with mean zero.
`|κ| = (Σ_j |κ_j|²)^{1/2}`. `C, c` are absolute constants.

**Setting.** `w = |G_{g_0}|²` is bounded above and below and `∫w ≤ 4`. The functions `a_ω`, `c_j` are bounded.
This is the situation in 4.3 and 5.3: there `a'_ε` and `c_j^x` are trigonometric polynomials in `y`, and
`g_0 = v^{1/2}` with a trigonometric polynomial `v ≥ 1`, so `G_{g_0}` is continuous on the closed disc and `w ≥ 1`.

## Lemma A (strong cotype 2 in weighted L^q, 7/8 ≤ q ≤ 1)

*Let `J` be finite, `Ω` a finite probability space with independent symmetric signs `(ε_j)_{j∈J}`, and
`a_ω − Σ_j ε_j(ω) c_j ∈ H_0` for every `ω`. Put `S = E ∫ |a_ω|^q w^{1−q}`. Then there are `κ_j ∈ c_j + H_0` with
`∫ |κ|^q w^{1−q} ≤ C S`.*

*Proof.* Let `N` be the infimum of `∫|κ|^q w^{1−q}` over all `κ_j ∈ c_j + H_0`. It is finite.
If `S = 0`, then `a_ω = 0` for all `ω`, so `c_j = E ε_j Σ_i ε_i c_i ∈ H_0` and `N = 0` (take `κ = 0`). If `N = 0 < S` there is
nothing to prove. Let `N > 0`, `S > 0`, and choose `κ_j ∈ c_j + H_0` with `∫|κ|^q w^{1−q} ≤ 2N`. Put

    g_1² = S^{−1} E|a_ω|^q w^{1−q} + N^{−1} |κ|^q w^{1−q} + 1,      W = |G_{g_1}|².

Then `W ≥ g_1² ≥ 1` and `∫W ≤ 2∫g_1² ≤ 8`. Let `X_ω = |a_ω| (w^{1−q}/(S W))^{1/q}`, a bounded function; `E X_ω^q ≤ 1` a.e.
Let `T ≥ 1`. Lemma 3 for the weight `W`, the function `X_ω` and the height `T` gives `τ_ω ∈ H^∞` (the `ρ` of the lemma) and `Z_ω` with

    |τ_ω| ≤ C min(1, T/X_ω),   |1−τ_ω| ≤ C min(1, Z_ω²),
    E∫ Z_ω^{7/4} W ≤ C E∫_{X_ω>T} (X_ω/T)^{7/8} W ≤ C E∫ (X_ω/T)^q W ≤ C T^{−q}      (here q ≥ 7/8 is used).

Put `κ'_j = E ε_j a_ω τ_ω` and `κ''_j = E ε_j (Σ_i ε_i κ_i)(1−τ_ω)`. Since `(a_ω − Σ_i ε_i κ_i) τ_ω ∈ H_0`, the function
`κ'_j − (κ_j − κ''_j)` lies in `H_0`. So `κ'_j + κ''_j ∈ c_j + H_0`, and, as `q ≤ 1`,

    N ≤ ∫ |κ'|^q w^{1−q} + ∫ |κ''|^q w^{1−q}.

*First term.* By Bessel's inequality `|κ'| ≤ (E|a_ω τ_ω|²)^{1/2}`, and `|a_ω τ_ω| = (S W)^{1/q} w^{−(1−q)/q} X_ω|τ_ω| ≤ C T (S W)^{1/q} w^{−(1−q)/q}`.
So the first term is `≤ C T^q S ∫W ≤ C T S`.

*Second term.* By Bessel, Cauchy–Schwarz and Khinchin,
`|κ''| ≤ (E|Σ ε_iκ_i|⁴)^{1/4} (E|1−τ_ω|⁴)^{1/4} ≤ 2|κ| ξ^{1/4}` with `ξ = E|1−τ_ω|⁴ ≤ C E Z_ω^{7/4}`. Since `|κ|^q w^{1−q} ≤ N W`,
Hölder's inequality gives

    ∫|κ''|^q w^{1−q} ≤ 2N ∫ W ξ^{q/4} ≤ 2N (∫W)^{1−q/4} (∫Wξ)^{q/4} ≤ C N T^{−q²/4} ≤ C_9 N T^{−1/6}.

Fix the absolute constant `T` so that `C_9 T^{−1/6} ≤ 1/2`. Then `N ≤ C S + N/2`, so `N ≤ C S`. ∎

(For `q = 1` this is Bourgain's theorem that `L¹/H¹_0` has cotype 2, in the strong form with a simultaneous lifting.)

## Lemma B (one function)

*Let `0 < p ≤ 1`, `1 < r < ∞`, `K ≥ 1`, `7/8 ≤ q < 1`. Let `g_0 ∈ L¹` with `|∫g_0| ≥ p` and `(∫|g_0|^r w^{1−r})^{1/r} ≤ K p^{1/r}`.
If `g − g_0 ∈ H¹_0`, then `σ := ∫|g|^q w^{1−q} ≥ c (C K)^{−r'(1−q)/q} p`.*

*Proof.* We may assume `σ ≤ p`. Let `T ≥ 1` and let `τ`, `Z` be given by Lemma 3 for the weight `w`, `X = |g|/w` and height `T`. Then
`∫Z^{7/4}w ≤ C T^{−q} σ ≤ C T^{−q} p`. Since `∫g_0 τ = ∫ g τ`,

    |∫g_0 τ| ≤ C ∫ min(|g|, T w) ≤ C T^{1−q} σ,
    |∫g_0 (1−τ)| ≤ (∫|g_0|^r w^{1−r})^{1/r} (∫|1−τ|^{r'} w)^{1/r'} ≤ K p^{1/r} · 15 (∫Z^{7/4} w)^{1/r'} ≤ C_{10} K p T^{−q/r'} .

For `T = (2C_{10}K)^{r'/q}` the last quantity is `≤ p/2`, so `p/2 ≤ C T^{1−q} σ`. ∎

## Proposition 4'

*Under the hypotheses (3.1), (3.2) of Proposition 4, in the setting above and for `7/8 ≤ q < 1`,*

    S = E∫|a_ω|^q w^{1−q} ≥ c (C K)^{−r'(1−q)/q} p^{1−q/2}.

*Proof.* Take `κ` from Lemma A and `ψ_j ∈ H^∞`, `‖ψ_j‖_∞ ≤ 1`, `∫c_jψ_j = ‖c_j‖_E`. Let `g = Σ λ_jκ_jψ_j` and `g_0 = Σ λ_jC_jψ_j`.
Then `g − g_0 ∈ H¹_0`, `∫g_0 = Σ λ_j‖c_j‖_E ≥ p`, and `|g| ≤ p^{1/2}|κ|`, so `∫|g|^q w^{1−q} ≤ C p^{q/2} S`. By Hölder,

    |g_0|^r ≤ (Σ λ_j^{2−r} |C_j|^r V_j^{1−r}) (Σ λ_j² V_j)^{r−1},   so   ∫|g_0|^r w^{1−r} ≤ Σ λ_j^{2−r} (Kλ_j)^r = K^r p.

Lemma B gives `C p^{q/2} S ≥ c (CK)^{−r'(1−q)/q} p`. ∎

**Comparison with (3.3).** `p^{1−q/2} = p^{1/2 + (1−q)/2} ≥ p^{1/2 + 4(1−q)}` and `(CK)^{−r'(1−q)/q} ≥ (CK)^{−4r'(1−q)}`. So Proposition 4'
contains (3.3) for the data that occur in 4.3 and 5.3. The rest of Sections 4 and 5 is unchanged. The resulting
bounds are again `C s (1+log K)` and `C_r (1+log K)`: the logarithm comes from the constant `1/(1−q)` in Lemma 1,
not from Proposition 4.
