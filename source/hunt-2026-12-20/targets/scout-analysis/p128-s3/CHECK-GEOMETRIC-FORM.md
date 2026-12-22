# Check of `audit-part2/GEOMETRIC-FORM.md`, `audit-part2/LEMMA9-SECOND-PROOF.md` and of the statement for all pairs

Reader: the writer of the paper P128. 22 December 2026, 18:00 UTC. I had no part in finding these texts. I read every line and derived all constants again by hand.

**Verdict.**

| Text | Verdict |
|---|---|
| Statement of Theorem C for all pairs x ≠ y in E | **RIGHT** |
| `GEOMETRIC-FORM.md`: Remark, Proposition (G), Consequences 1 and 2, Consistency | **RIGHT**, no gap; explicit constants below |
| `LEMMA9-SECOND-PROOF.md`, case w = 0 and case w > 0 | **RIGHT**, no gap; it may replace Step 3(iii) and the end of Step 4 |

What the verdict does not cover: Theorem C itself (audited in `AUDIT-PART2.md`; its two reconstructions are running). The consequences 1 and 2 use Theorem C.

**Notation.** I use the normalization of the paper: f_x(θ) = dist(θ,E) sin^{−2}((x−θ)/2), D_E(x,y) = ‖f_x − f_y‖_{L¹(T)}. Both are twice the ones of PART2.md. |x − y| ∈ [0,π] is the distance on T, and
t_R(x) = ∫_{|θ−x|<R} f_x dθ. Used all the time: 2s/π ≤ sin s ≤ s on [0,π/2], so 4/s² ≤ sin^{−2}(s/2) ≤ π²/s² for 0 < s ≤ π.

## 1. All pairs

Let x ≠ y in E, x ∉ E_*, r = |x − y|/2. For |θ − x| ≥ r we have f_x ≤ π sin^{−2}(r/2). So the integral of f_x over {|θ − x| < r} is infinite. On this set |θ − y| ≥ r, so f_y ≤ π sin^{−2}(r/2) is bounded there.
Hence D_E(x,y) = ∞. The integrand of D_E is defined for all θ ≠ x, y, so D_E(x,y) ∈ [0,∞] has a meaning for all x ≠ y in E. The infimum over the pairs in E is the infimum over the pairs in E_* (inf ∅ = ∞ if E_* has at
most one point). Therefore

> E ∈ S_3 if and only if |E| = 0 and there is c > 0 with D_E(x,y) ≥ c for all x ≠ y in E.

In the same way t_R(x) = ∞ for x ∈ E∖E_* and all R > 0. So (G) may also be required for all x ≠ y in E.

*Remark (mine, new).* The condition |E| = 0 is needed for the definition of the class of sets, but it follows from the metric condition: let |E| > 0. By Fubini ∫_E M_E(x)dx = ∫_{T∖E} dist(θ,E) ∫_E sin^{−2}((x−θ)/2)dx dθ ≤ ∫_{T∖E} 2π² dθ < ∞,
because ∫_{|x−θ|≥δ} π²|x−θ|^{−2}dx ≤ 2π²/δ. So M_E < ∞ almost everywhere on E, and E_* is uncountable. As L¹(T) is separable, the points f_x, x ∈ E_*, cannot have mutual distances ≥ c > 0. So inf D_E = 0.

## 2. The geometric form

**Statement.** inf{D_E(x,y): x ≠ y in E} > 0 if and only if there are A < ∞ and c > 0 with

    t_{A|x−y|}(x) + t_{A|x−y|}(y) ≥ c      for all x ≠ y in E.                                                  (G)

Let x ≠ y in E_* and d = |x − y|. The proof uses only 0 ≤ dist(θ,E) ≤ min(|θ − x|,|θ − y|). It does not use |E| = 0.

**(a) D_E ≥ δ implies (G).** Let A ≥ 2 and |θ − x| ≥ Ad. Then |θ − y| ≥ |θ − x|/2. The function s(t) = sin^{−2}(t/2) has |s'(t)| ≤ sin^{−3}(t/2) ≤ π³t^{−3}, and the two distances differ by at most d. So
|f_x − f_y| ≤ |θ − x|·d·8π³|θ − x|^{−3}, and the integral over |θ − x| ≥ Ad is ≤ 16π³/A. Hence D_E(x,y) ≤ t_{Ad}(x) + t_{(A+1)d}(y) + 16π³/A. With A = 2 + 32π³/δ this is (G) with A + 1 and c = δ/2.

**(b) (G) implies D_E ≥ c'.** Let m be the midpoint of the shorter arc from x to y. From sin²α − sin²β = sin(α−β)sin(α+β):

    |f_x − f_y| = f_x·sin(d/2)|sin(θ − m)| / sin²((y − θ)/2).

Let |θ − x| < Ad, so |θ − y| ≤ (A+1)d, and 0 < ζ ≤ ¼.
- If dist(θ,{m,m+π}) ≥ ζd, then the quotient is ≥ (d/π)(2ζd/π)·4/((A+1)²d²) = 8ζ/(π²(A+1)²) ≥ ζ/(2(A+1)²).
- The other θ form a set of measure ≤ 4ζd. There |θ − x| ≥ d/4: near m because |m − x| = d/2, and near m + π because |m + π − x| = π − d/2 ≥ d/2 (d ≤ π). So f_x ≤ π²/|θ − x| ≤ 4π²/d.

Hence t_{Ad}(x) ≤ 2(A+1)²ζ^{−1}D_E(x,y) + 16π²ζ, and the same for y. If (G) holds, then c ≤ 4(A+1)²ζ^{−1}D_E(x,y) + 32π²ζ. With ζ = min(¼, c/(64π²)) we get **D_E(x,y) ≥ cζ/(8(A+1)²)**. ∎

So the implication is quantitative; the argument by contradiction with η = min(¼, D^{1/2}) in the note is also right. (It needs D_E(x_n,y_n) > 0. This is true: by the identity the integrand vanishes only for θ ∈ E ∪ {m, m+π}, and |T∖E| > 0.)

**(c) Bi-Lipschitz maps.** Let K^{−1}|x − y| ≤ |φ(x) − φ(y)| ≤ K|x − y|, F = φ(E). Then |F| = 0. With ω = φ(θ): dist(ω,F) ≥ K^{−1}dist(θ,E); sin^{−2}((φ(x) − ω)/2) ≥ 4K^{−2}|x − θ|^{−2} ≥ (4/(π²K²)) sin^{−2}((x − θ)/2); |φ(B)| ≥ K^{−1}|B| for Borel sets B,
because φ^{−1} is K-Lipschitz; and {|ω − φ(x)| < R} contains φ({|θ − x| < R/K}). So

    t^F_R(φ(x)) ≥ (4/(π²K⁴))·t^E_{R/K}(x).

With R = K²A|φ(x) − φ(y)| ≥ KA|x − y| condition (G) for E with (A,c) gives (G) for F with (K²A, 4c/(π²K⁴)). The same holds for φ^{−1}. So E ∈ S_3 ⇔ φ(E) ∈ S_3 (with Theorem C). ∎

**(d) Consistency.** For a disc automorphism ψ and u ∈ 𝓗¹ we have D_n(u∘ψ) = |ψ'|·(D_nu)∘ψ on T, so S_3 is invariant under ψ by its definition. ψ is bi-Lipschitz on T, so this is a special case of (c). No contradiction.

**(e) Numerical test (one core).** Random weights 0 ≤ w ≤ min(|θ−x|,|θ−y|) in place of dist(·,E), 1500 weights, d from 10^{−5} to π, A ∈ {2,…,1000}, ζ ∈ {10^{−4},…,¼}. Largest quotient left side/right side: 0.974 in (a), 0.027 in (b) (108000 tests). The identity in (b) holds up to
a relative error of 5·10^{−7} (rounding). This is no proof, only a protection against a wrong constant.

## 3. The second proof of "τ = 0" (Lemma 9, Steps 3 and 4)

**Case w = 0.** (1) ∫η_j(s)(t−s)^{−3}ds = (−1)^n∫jρ(js)∂_s^n(t−s)^{−3}ds, and ∂_s^n(t−s)^{−3} = ½(n+2)!(t−s)^{−3−n}. For |t| ≥ α and |s| ≤ C/j the difference to s = 0 is O(j^{−1}|t|^{−4−n}), for the t-derivative O(j^{−1}|t|^{−5−n}).
The norm of 𝒳 needs decay |t|^{−2} for the function and |t|^{−3} for the derivative at most, so χ_0G_{η_j} → c_nχ_0t^{−3−n} in 𝒳, c_n ≠ 0. The supports of η_j lie in W_0, so (ii) applies, and ⟨τ,G_{η_j}⟩ = ⟨τ,χ_0G_{η_j}⟩ is the convention in (iii). Right for all n ≥ 0.
(2) g(y) = y^{−3}G(1/y) vanishes near y = 0 because G has compact support, so g ∈ C^∞. Polynomials are dense in C¹([−1/α,1/α]) (integrate an approximation of g'). For h = p_m − g: |t^{−3}h(1/t)| ≤ |t|^{−3}‖h‖_∞ and |(t^{−3}h(1/t))'| ≤ 3|t|^{−4}‖h‖_∞ + |t|^{−5}‖h'‖_∞.
So the approximation is in 𝒳. This gives ⟨τ,G⟩ = 0 for G ∈ C_c^∞(R), and these functions suffice for the end of Lemma 9 (the kernel of a far arc is reached in the same way, because g(y) = y^{−3}G(1/y) is C¹ up to y = 0 for every G ∈ C^∞ with
an expansion in t^{−3}, t^{−4}, … at infinity; or by density of C_c^∞ in 𝒳, which PART2.md proves). Right.

**Case w > 0.** s = cot(x/2): 1 + s² = sin^{−2}(x/2), ds/dx = −½(1+s²). q_{n+1} = −½((1+s²)q_n)' has degree n + 1 with leading coefficient −½(n+2)·lead(q_n) ≠ 0. So q_0,…,q_n span the polynomials of degree ≤ n. On {α ≤ |x| ≤ π} the variable s runs through the compact interval
[−cot(α/2),cot(α/2)], both signs of x meet at x = π, s = 0, and x ↦ s is a diffeomorphism there. So C¹-approximation in s is C¹-approximation in x. Right.

The second proof is shorter than the first one: it needs no Poisson kernel, no harmonic extension and no power series. I use it in the paper in place of Step 3(iii) and the end of Step 4.

## 4. Small remarks (no change of a statement)

1. In the note, part (b), "ϰ(…)·dist(θ,{m,m+π})/((A+1)²d)": the constant is 8/π² (see above).
2. (G) with sin^{−2}((x−θ)/2) and (G) with |x−θ|^{−2} are the same condition up to c (factor between 4 and π²). In the paper I use |x−θ|^{−2}. Then the factor in (c) is K^{−4}.
3. *Form with gaps (mine, new, not audited).* (G) is equivalent to: there are A < ∞, c > 0 such that for all x ≠ y in E

       Σ_{ℓ: dist(x,ℓ)<A|x−y|} min(1, |ℓ|/dist(x,ℓ))² + the same sum for y ≥ c,       ℓ = gaps of E.

   Proof: let δ = dist(x,ℓ) and I(ℓ) = ∫_ℓ dist(θ,E)|θ−x|^{−2}dθ. If |ℓ| ≤ δ, then (|ℓ|/δ)²/16 ≤ I(ℓ) ≤ (|ℓ|/δ)²/4. If |ℓ| > δ > 0, then the part of ℓ at distances < 2δ from x gives ≥ 1/16; if δ = 0, then I(ℓ) = ∞, also for the part of ℓ near x.
   So the integral over {|θ−x| < 2R} is ≥ 1/16 of the sum over dist(x,ℓ) < R. Conversely, let the sum over dist(x,ℓ) < R be s. If s < 1, then |ℓ| ≤ δ for all these ℓ, and the integral over {|θ−x| < R} is ≤ s/4. ∎
