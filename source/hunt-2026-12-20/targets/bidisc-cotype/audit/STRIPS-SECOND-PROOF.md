# A second proof of the strip result (written by the referee)

Purpose: to test Corollary 4.1 of `CONSTRUCTOR-2.md` (sha256 `d0d74564…`) by another route. The proof below does **not** use Theorem 4,
Lemma 7, or Sections 4.1–4.4 of that text, and it has no constants `C_3, L, N` and no small errors that must be absorbed. It shares with
the text: Step 1 (the outer function `Ψ`), Lemma 1 (Bourgain–Davis), Lemma 6, and the cotype 2 of `E = L¹/H¹_0`. The author's log
(Notes M) shows that his first version had the same idea for `σ = b`. **Unrefereed: nobody except its author has checked this page.**
Numerical checks of (S2), (S3), (S6): `scripts/strips_second_proof.py`.

## Statement

Let `b` be inner, `b(0) = 0`, `σ = b` or `σ = b̄` on `T`, `0 < δ ≤ 1`, `ϱ = 1−δ`, and

    w_x(y) = P_{ϱσ(y)}(x) = (1−ϱ²)/|e^{ix} − ϱσ(y)|².

**Proposition S.** *Let `K ≥ 1` and let `f_1, …, f_n` be represented by `F_j` with `∬|F_j|² w_x(y)^{−1} dx dy ≤ K²‖f_j‖²`.
Then `(Σ‖f_j‖²)^{1/2} ≤ C(1+log K) E‖Σε_jf_j‖` with an absolute constant `C`.*

This contains Corollary 4.1: if `F_j = 0` for `|e^{ix}−σ(y)| ≥ δ`, then `w^{−1} ≤ (2δ)²/δ = 4δ` on the support, so (1.3) gives the
hypothesis with `2K`. No support condition is needed. For `ϱ = 0` it is the case of the product density `1`.

## Proof

**Notation.** `Λ = (Σ‖f_j‖²)^{1/2}`, `M = E‖Σε_jf_j‖ > 0`. As in 3.0 of the text we may assume that the `F_j` are bounded. The bounded
functions `F(ε) = Σε_jF_j + Z(ε)`, the arcs `I ∈ 𝒟`, the functions `u, U` and the outer function `Ψ` are those of 3.0 and Step 1. We use

    (S1)  |Ψ| ≥ 1,  |Ψ| ≥ u/U,  ∫_I|Ψ| ≤ C|I|,  ∫κ|Ψ| ≤ C∫κ for regular κ ≥ 0,  |Ψ(ζ)| ≤ C for |ζ| ≤ ϱ,
          U(x) ≤ CU(x') on 3I,  ∫U ≤ CM,  ∫u ≤ 2M.

"Regular" means: `κ(x) ≤ C'κ(x')` for `x, x'` in one arc of `𝒟`, with an absolute constant `C'`.

Let `d(x,y) = δ + |e^{ix}−σ(y)|` and

    p(x,y) = e^{ix} − ϱb(y)  if σ = b,      p(x,y) = 1 − ϱe^{ix}b(y)  if σ = b̄.

Then `p ∈ H^∞(D²)`; for each `x` the function `1/p(x,·)` is in `H^∞(dy)`; `|p(x,y)| = |e^{ix}−ϱσ(y)|`, so `d/3 ≤ |p| ≤ d` and
`w_x = (1−ϱ²)/|p(x,·)|²`, `δ ≤ 1−ϱ² ≤ 2δ`. Since `b` preserves the measure, `∫w_x dy = 1`. Moreover `w_x = |G_x|²` with

    G_x(y) = (1−ϱ²)^{1/2} / (1 − ϱe^{∓ix}b(y))      (− for σ = b, + for σ = b̄),

which is bounded and analytic in `y`, has positive real part, and is positive at the centre because `b(0) = 0`. So `G_x = G_{g_0}` with
`g_0 = Re G_x ≥ 0`, and Lemmas 3 and 6 apply to `w_x`.

**The operator.** For bounded `h` let `𝓡h = Ψ^{1/2} p^{−1} R_-^x(p Ψ^{−1/2} h) ∈ L²(T²)`.

**(S2)** *If `Z ∈ 𝒵` is bounded, then `(𝓡Z)(x,·) ∈ H²_0(dy)` for a.e. `x`.* Since `pΨ^{−1/2} ∈ H^∞(D²)`, the function `pΨ^{−1/2}Z` is in
`𝒵 ∩ L²`. After `R_-^x` only frequencies `(k,l)` with `k ≤ 0` are left, and these have `l ≥ 1`. Multiplication by a function of `x` and by
`1/p(x,·) ∈ H^∞(dy)` keeps the slices in `H²_0(dy)`.

**(S3)** *If `h` represents `f`, then `𝓡h` represents `f − f∘T`, where `T = 0` for `σ = b̄`, and for `σ = b`*

    (Tg)(x,y) = Ψ^{−1/2}(e^{ix}) Ψ^{1/2}(ϱb(y)) g(ϱb(y), y).

*Proof.* `h − 𝓡h = Ψ^{1/2}p^{−1}v` with `v = (1−R_-^x)(pΨ^{−1/2}h)`, whose `x`-sections are in `H²_0`. If `σ = b̄`, then
`1/p(·,y) ∈ H^∞(dx)`, so the sections of `h − 𝓡h` are in `H²_0(dx)` and it vanishes as a functional. If `σ = b`, then
`1/p = Σ_{l≥0}(ϱb)^l e^{−i(l+1)x}`, so for `A ∈ H^∞` and `v = e^{ix}v_1`, `v_1 ∈ H²`: `∫A v/p dx = (Av_1)(ϱb) = A(ϱb)∫v/p dx`. Also
`∫v/p dx = ∫Ψ^{−1/2}h dx − ∫R_-(pΨ^{−1/2}h)/p dx = ∫Ψ^{−1/2}h dx`, because the last product has only negative frequencies. With
`A = Ψ^{1/2}g(·,y)` this gives `∬(h−𝓡h)g = ∬h·Tg`. ∎

For `σ = b`: `‖Tg‖_∞ ≤ C‖g‖_∞` by (S1), and `f_j∘T(g) = ∫n_j(y)g(ϱb(y),y)dy` with `n_j(y) = Ψ^{1/2}(ϱb(y))∫Ψ^{−1/2}F_j(t,y)dt`. As
`g(ϱb(y),y)` runs through functions of the unit ball of `H^∞` and takes every value `θ(y)`, `θ ∈ A(D)`, we have
`‖Σθ_jf_j∘T‖ = ‖Σθ_jn_j‖_E` for all scalars. The cotype 2 of `E` gives

    (Σ‖f_j∘T‖²)^{1/2} ≤ C E‖Σε_jf_j∘T‖ ≤ CM.                                                              (1)

Let `a(ε) = 𝓡F(ε)`, `c_j^x = (𝓡F_j)(x,·)`. By (S2) and (S3), for a.e. `x`

    a(ε)(x,·) − Σε_jc_j^x ∈ H¹_0(dy),        ‖f_j − f_j∘T‖ ≤ ∫‖c_j^x‖_E dx.                                (2)

**(S4) Size of the slices.** Let `N(x) = (Σ_j∫|c_j^x|²w_x^{−1}dy)^{1/2}`. By definition `|Ψ|^{−1}|c_j^x|²w_x^{−1} = (1−ϱ²)^{−1}|R_-^x(pΨ^{−1/2}F_j)|²`,
so

    ∫|Ψ|^{−1}N² dx ≤ Σ_j (1−ϱ²)^{−1}∬|p|²|F_j|² = Σ_j∬|F_j|²w^{−1} ≤ K²Λ²,     ∫N dx ≤ (∫|Ψ|)^{1/2}KΛ ≤ CKΛ.

**(S5) Fixed `x`.** Let `H ≥ 1`, `1−q = 1/(8(1+log H))`, `𝒮(x) = (E∫|a(ε)(x,y)|^q w_x(y)^{1−q}dy)^{1/q}`. As in Step 5 of the text, by (2),
Lemma 6, Kahane's inequality and the cotype 2 of `E`: `(Σ‖c_j^x‖_E²)^{1/2} ≤ C𝒮(x) + (C/H)N(x)` for a.e. `x`.

**(S6)** *For `1/2 ≤ q < 1`: `∫𝒮 dx ≤ C(1−q)^{−1}M`.* The kernel of `𝓡` is `Ψ^{1/2}(x)Ψ^{−1/2}(t) p(t,y)p(x,y)^{−1} k(x−t)`,
`k(s) = (1−e^{−is})^{−1}`. Since `p(x,y)−p(t,y)` is `e^{ix}−e^{it}` or `−ϱb(y)(e^{ix}−e^{it})`, and `k(x−t) = e^{ix}/(e^{ix}−e^{it})`,

    p(t,y)p(x,y)^{−1}k(x−t) = k(x−t) − β(x,y)/p(x,y),   |β| ≤ 1.

For `x ∈ I ∈ 𝒟` use this for `t ∈ 3I`. For `t ∉ 3I` use `|p(t,y)/p(x,y)| ≤ 3d(t,y)/d(x,y)` and `|k(x−t)| ≤ C/(δ+|x−t|_*)`. So `a = a_1+a_2+a_3`,

    a_1 = Ψ^{1/2}(x) R_-(1_{3I}Ψ^{−1/2}F(ε;·,y))(x),
    |a_2| ≤ 3|Ψ(x)|^{1/2} d(x,y)^{−1} ∫_{3I}|F(ε;t,y)|dt,
    |a_3| ≤ C|Ψ(x)|^{1/2} ∫ d(t,y) d(x,y)^{−1} (δ+|x−t|_*)^{−1} |F(ε;t,y)|dt,

and `𝒮 ≤ C(𝒮_1+𝒮_2+𝒮_3)`.

*`𝒮_1`.* For `x ∈ I` we have `w_x ≤ Cw_{x_I}`, `x_I` the centre of `I`, and `∫w_{x_I} = 1`. Lemma 1 with the fixed weight `w_{x_I}`, as in Step 6
of the text, gives `∫_I𝒮_1 ≤ C(1−q)^{−1}(∫_IU + ∫_{3I}u)`. The sum over `I` is `≤ C(1−q)^{−1}M`.

*Hölder.* Let `s = (1−q)/(2q) ≤ 1/2`, `r(x,y) = (δ/d(x,y))^s ≤ 1`. Then `r^{−q/(1−q)} = (d/δ)^{1/2}` and
`∫w_x(d/δ)^{1/2}dy ≤ C∫δ^{1/2}d^{−3/2}dy ≤ C`. By Hölder's inequality with the exponents `1/q`, `1/(1−q)`

    𝒮_i(x) ≤ E∫|a_i|r dy · (∫w_x r^{−q/(1−q)}dy)^{(1−q)/q} ≤ C E∫|a_i| r dy        (i = 2, 3).

*`𝒮_2`.* `r/d ≤ 1/δ`, so `∫_I𝒮_2 ≤ C(∫_I|Ψ|)δ^{−1}∫_{3I}u ≤ C∫_{3I}u`, and the sum is `≤ CM`.

*`𝒮_3`.* For fixed `(t,y)` the function `κ(x) = d(t,y)d(x,y)^{−1}(δ+|x−t|_*)^{−1}(δ/d(x,y))^s` is regular, so `∫|Ψ|^{1/2}κ ≤ ∫|Ψ|κ ≤ C∫κ`.
Let `D = d(t,y)`. If `|x−t|_* ≤ D/2`, then `d(x,y) ≥ D/2` and `κ ≤ C(δ/D)^s(δ+|x−t|_*)^{−1}`; the integral over this set is
`≤ C(δ/D)^s(1+log(D/δ)) ≤ C/s`. If `|x−t|_* > D/2`, then `κ ≤ 2δ^sd(x,y)^{−1−s}`, whose integral is `≤ C/s`. As `1/s = 2q/(1−q)`,
`∫𝒮_3 ≤ C(1−q)^{−1}E‖F(ε)‖_1 ≤ C(1−q)^{−1}M`. ∎

**(S7) End.** By (2), Minkowski's inequality, (S5), (S6), (S4): `(Σ‖f_j−f_j∘T‖²)^{1/2} ≤ C(1+log H)M + (C_2K/H)Λ`. Let
`H = max(1, 2C_2K)`. With (1), and since `Λ < ∞`, `Λ ≤ CM + C(1+log K)M + Λ/2`, so `Λ ≤ C(1+log K)M`. ∎

## Comments

* For `σ = b̄` there is no part on the graph at all. The reason is that then `(1−ϱ²)^{1/2}/p` and its inverse are in `H^∞(D²)`: the antidiagonal
  strip has an outer majorant of mass 1. For `σ = b` the function `1/p` has its pole inside the bidisc, and the pole gives the term `f_j∘T`.
* The new point in comparison with Section 4 of `CONSTRUCTOR.md` is the same as in Theorem 4 of the text: the kernel of `𝓡` decays faster than
  `1/|x−t|` away from the strip, so that the weight may move with `x`.
* Theorem 4 is more general (arbitrary regular densities) and is not proved here.
