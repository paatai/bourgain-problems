# P128, class U: a stronger uniqueness theorem for symmetric Cantor sets

Constructor: scout-analysis. 22 December 2026. **NOT AUDITED.** Status: PARTIAL-CLAIM.

## 0. The question and what is proved

**Question** (Aleksandrov, Bourgain, Giesecke, Havin, Vymenets 1995, p. 533, as quoted in the paper of this project): "The structure of
sets of classes U and S_3 remains rather unclear." To be described: the closed sets E ⊂ T in the class U.

I use the notation of `papers/p128-null-sets-uniqueness-harmonic-functions.tex` (called "the paper" below; version with sha256 ca6efcbc…32da9):
J_E, κ_x(θ) = cot((x − θ)/2), H[·], generations of arcs and gaps, L_j, P_j, I_j(x), ℓ_j(x) (Section `sec:cantor` there).
E is the symmetric Cantor set of Theorem `thm:cantor`: in step j the open middle arc of relative length ε_j is removed from each of the
2^{j−1} arcs, P_k = Π_{j≤k}(1 − ε_j) → 0, so |E| = 0. Let

    η_k = Σ_{j>k} ε_j²,    ε̄_k = sup_{j>k} ε_j.

**Theorem D.** *If Σ_j ε_j² < ∞ and*

    limsup_{k→∞} P_k (η_k + ε̄_k)^{−1/2} = ∞,                                                    (0.1)

*then E ∈ U.*

*Comparison.* Theorem `thm:cantor`(b) of the paper has the hypothesis limsup P_k log(1/η_k) = ∞. As ε̄_k ≤ η_k^{1/2}, we have
(η_k + ε̄_k)^{−1/2} ≥ cη_k^{−1/4}, which is much larger than log(1/η_k). So Theorem D contains (b), with a power in place of the logarithm.

**Corollary.** *Let ε_j = β/(j+1) with 0 < β < 1/2. Then E ∈ U.* Indeed P_k ≥ ck^{−β}, and η_k + ε̄_k ≤ C/k, so the expression in (0.1) is at
least ck^{1/2−β}. For these sets (b) gives nothing, because P_k log(1/η_k) → 0. For β > 1 (and j so large that ε_j < 1) one has ΣP_k < ∞, so E is a
Beurling–Carleson set and E ∉ U by Carleson's theorem (paper, Section `ss:BC`). For 1/2 ≤ β ≤ 1, in particular for the example ε_j = 1/(j+1) of
the paper, the question stays open here. All these sets are outside S_3.

**The new idea.** The proof of (b) estimates the contribution of a small gap ℓ to Re Φ(b) by |ℓ|²sup|Im Φ|/dist(b,ℓ)² and uses sup|Im Φ| ≤ 1. But
∫_ℓ Im Φ(θ)(θ − θ_ℓ)dθ is also a contour integral of Φ over a circle around ℓ of radius R|ℓ|, and there Φ is already known to be small. So
the estimate can be fed into itself, and the smallness improves from a power of η_k to exp(−R) with R = c(η_k + ε̄_k)^{−1/2}.

C, C_1, … are absolute constants ≥ 1, c, c_1, … absolute constants in (0,1).

## 1. Notation

Let Φ ∈ J_E with Re Φ = 0 on E. We may assume |Φ| ≤ 1. Let g = Im Φ on T. We have to prove Φ = 0.

We use the variable w with z = e^{iw}; the disc D corresponds to the half-plane H = {Im w > 0} modulo 2π. Functions of w are 2π-periodic, and
Φ(w) stands for Φ(e^{iw}). |x − y| is the distance on T for real x, y; for complex w, |w − y|² = |Re w − y|² + (Im w)². For real t and
u = t/2 with |Re u| ≤ π/2 we have |sin u|² = sin²(Re u) + sinh²(Im u) ≥ (4/π²)|u|². Hence

    |∂_θκ_w(θ)| = |2 sin²((w − θ)/2)|^{−1} ≤ C|w − θ|^{−2}.                                      (1.1)

For a gap ℓ of E with centre θ_ℓ put

    q_ℓ(w) = −(1/2π)∫_ℓ g(θ)κ_w(θ)dθ,     w ∉ cl ℓ.

This is analytic, real for real w, and q_ℓ(w̄) is the conjugate of q_ℓ(w). As ∫_ℓ g = 0 we may subtract κ_w(θ_ℓ) in the integral. So by (1.1)

    |q_ℓ(y)| ≤ C|ℓ|²/|y − θ_ℓ|²     for y ∈ T, |y − θ_ℓ| ≥ |ℓ|.                                  (1.2)

In the coordinate w the function iH[h] is w ↦ −(1/2π)∫h(θ)κ_w(θ)dθ, because (e^{iθ} + e^{iw})/(e^{iθ} − e^{iw}) = iκ_w(θ). As Φ = iH[g] and |E| = 0,

    Φ(w) = Σ_ℓ q_ℓ(w)   (w ∈ H).

If b ∈ E is not an end point of a gap and Σ_ℓ|ℓ|²/dist(b,ℓ)² < ∞, then 0 = Re Φ(b) = Σ_ℓ q_ℓ(b): apply Lemma `lem:balanced` of the paper with
G_1 = the union of the gaps of generation > N and let N → ∞.

For i ≥ 0 let

    Φ_i(w) = −(1/2π)∫_{T∖E_i} g(θ)κ_w(θ)dθ = Σ_{ℓ ⊄ E_i} q_ℓ(w)

(the sum over the gaps of generation ≤ i and the gap T∖E_0). Φ_i is analytic outside the closure of T∖E_i, in particular in a neighbourhood of
the interior E_i° of E_i in **C**, it is real on E_i°, and Φ_i(w̄) is the conjugate of Φ_i(w).

**Parameters.** κ, c_0 ∈ (0,1) are small absolute constants; κ is chosen in Section 4 and then c_0 in Sections 3–5. For given k let

    R = c_0(η_k + ε̄_k)^{−1/2},  so  R²η_k ≤ c_0²,  R²ε̄_k ≤ c_0²,  R⁴ε̄_k² ≤ c_0⁴.                   (1.3)

Let k be so large that R ≥ 100/c_0 and ε̄_k ≤ 1/100. We fix k. The gaps of generation > k (that is, the gaps in E_k) are called *small*.
For i ≥ k we have L_{i+1} = ½(1 − ε_{i+1})L_i ∈ [0.49L_i, 0.5L_i].

## 2. Good points

**Lemma 1.** *Let i ≥ k, let I be an arc of generation i, x an interior point of I, d = dist(x,∂I), and let 100ε̄_k ≤ τ ≤ 1/4. There is a point
b ∈ E ∩ I, not an end point of a gap, with |b − x| ≤ τd such that for all gaps ℓ ⊂ E_i, with j > i the generation of ℓ,*

    dist(b,ℓ) ≥ c_1τL_{j−1},                                                                     (2.1)
    Σ_{ℓ⊂E_i} |ℓ|²/dist(b,ℓ)² ≤ C(η_k + ε̄_k²τ^{−2}).                                             (2.2)

*Proof.* *Choice of b.* If x ∈ E let x' = x. Otherwise x lies in a gap ℓ' ⊂ I of a generation j > i. The arc of generation j−1 that contains ℓ'
is contained in I, so d ≥ L_j and |ℓ'| = ε_jL_{j−1} ≤ 2.1ε̄_kd. Let x' be an end point of ℓ'; then |x − x'| ≤ 2.1ε̄_kd ≤ τd/40. Let m be the
smallest integer ≥ i with L_m ≤ τd/4. As L_i ≥ 2d, we have m > i, L_{m−1} > τd/4 and L_m ≥ τd/9. Let Q_0 = I_m(x'), let Q_1 be the left one
of the two arcs of the next generation in Q_0, Q_2 the right one in Q_1, Q_3 the left one in Q_2, and so on, alternately, and
{b} = ∩Q_n. Then |b − x| ≤ τd/40 + τd/4 ≤ τd. By (eq:twelve) of the paper (which needs only ε_j ≤ 1/8 for the generations concerned)

    dist(b,ℓ_{m+n+1}(b)) ≥ |Q_n|/12,   dist(b,∂Q_n) ≥ |Q_n|/12    (n ≥ 0).                         (2.3)

So b is not an end point of a gap.

*The gaps ℓ_j(b), j > i.* (1) For j > m: ℓ_j(b) is the gap of generation j in Q_{j−1−m}, so dist(b,ℓ_j(b)) ≥ L_{j−1}/12.
(2) For i < j ≤ m the arc Q_0 is contained in I_j(b), and ℓ_j(b) does not meet I_j(b). So dist(b,ℓ_j(b)) ≥ dist(b,∂Q_0) ≥ L_m/12 ≥ τd/108.
If L_{j−1} < 10d, this is at least τL_{j−1}/1080.
(3) Let i < j ≤ m and L_{j−1} ≥ 10d. Let e be the end point of I with |x − e| = d. So |b − e| ≤ 1.25d. The arc of generation j−1 in I with the
end point e contains all points of E ∩ I at distance ≤ L_{j−1} from e, hence b, so it is I_{j−1}(b). Its gap ℓ_j(b) has the distance L_j from e.
So dist(b,ℓ_j(b)) ≥ L_j − 1.25d ≥ 0.49L_{j−1} − 0.125L_{j−1} ≥ L_{j−1}/3.

*The other gaps.* Let j > i, and let J ≠ I_{j−1}(b) be an arc of generation j−1 in E_i. The gap of generation j in J has distance L_j from ∂J.
If J is the n-th of these arcs to the left of b (or to the right), then the distance of its gap from b is at least
(n − 1)L_{j−1} + L_j ≥ (n − 9/16)L_{j−1}. This proves (2.1). The sum of (n − 9/16)^{−2} over n ≥ 1, for both sides, is at most 16.

*Sum.* The gaps in (1) and (3) and the other gaps contribute at most CΣ_{j>i}ε_j² ≤ Cη_k to (2.2). The gaps in (2) with L_{j−1} < 10d contribute at
most Σ_jε̄_k²L_{j−1}²(108/(τd))², where the sum is over j with L_{j−1} < 10d. As L_j ≤ ½L_{j−1}, the sum of L_{j−1}² is at most (4/3)(10d)². ∎

## 3. Bounds for Φ_i

**Lemma 2.** *|Φ_i(w)| ≤ C_2 for all i ≥ k and w ∈ H, and |Φ_i| ≤ C_2 on E_i°.*

*Proof.* *On T∖E_i.* Here Φ_i = Φ − Σ_{ℓ⊂E_i}q_ℓ almost everywhere. Let x ∈ T∖E_i and j > i. For the n-th arc of generation j−1 in E_i on one side of
x the gap of generation j in it has distance ≥ (n − 9/16)L_{j−1} from x. By (1.2) the sum is at most CΣ_{j>i}ε_j² ≤ Cη_k ≤ 1. (Note that
|x − θ_ℓ| ≥ dist(x,ℓ) ≥ (7/16)L_{j−1} ≥ |ℓ|.) So |Φ_i| ≤ 2 almost everywhere on T∖E_i.

*On E_i°.* Let x ∈ I and d be as in Lemma 1, and take τ = 1/4 and b from Lemma 1. As b ∈ E, 0 = Re Φ(b) = Φ_i(b) + Σ_{ℓ⊂E_i}q_ℓ(b), and by
(1.2), (2.1), (2.2) |Φ_i(b)| ≤ C(η_k + ε̄_k²) ≤ C. (By (2.1), |b − θ_ℓ| ≥ c_1L_{j−1}/4 ≥ ε̄_kL_{j−1} ≥ |ℓ| if ε̄_k ≤ c_1/4, which we may assume.) The
points y between x and b have distance ≥ 3d/4 from T∖E_i, so |Φ_i'(y)| ≤ C∫_{|θ−y|≥3d/4}|θ − y|^{−2}dθ ≤ C/d. Hence |Φ_i(x)| ≤ C.

*In H.* Φ_i = iH[g1_{T∖E_i}] is in the Hardy space H²(D), and its boundary values are bounded by C a.e. ∎

**Lemma 3.** *Let ω_i(w), w ∈ H, be the harmonic measure of T∖E_i, that is, the Poisson integral of 1_{T∖E_i}. Put S_i = sup_{E_i°}|Φ_i| and
B_i = max(S_i, C_2e^{−R}). Then |Φ_i(w)| ≤ B_i exp(Rω_i(w)) for w ∈ H.*

*Proof.* We may assume Φ_i ≠ 0. The function u = log|Φ_i| − Rω_i is subharmonic in D and bounded above. At a point ξ ∈ E_i° the function Φ_i is
continuous and ω_i → 0, so limsup_{w→ξ}u ≤ log S_i. At a point ξ of the open set T∖E_i we have ω_i → 1 and |Φ_i| ≤ C_2, so
limsup_{w→ξ}u ≤ log(C_2e^{−R}). The other points of T are finitely many. By the maximum principle (which allows a finite exceptional set for subharmonic
functions that are bounded above) u ≤ log B_i. ∎

## 4. The first inequality: B_i is controlled by the small gaps

Let 𝒜 be the smallest number such that for all small gaps ℓ

    |q_ℓ(y)| ≤ 𝒜R²|ℓ|²/|y − θ_ℓ|²     for all y ∈ T with |y − θ_ℓ| ≥ 2R|ℓ|.                     (4.1)

By (1.2) 𝒜 ≤ C/R² < ∞.

**Lemma 4.** *For all i ≥ k: B_i ≤ max( C_2e^{−R}, C_3𝒜(R²η_k + R⁴ε̄_k²) ).*

*Proof.* Let x ∈ E_i°, I the arc of generation i that contains x, and d = dist(x,∂I). The harmonic function ω_i satisfies 0 ≤ ω_i ≤ 1 in
{|w − x| < d} ∩ H and has boundary values 0 on (x − d, x + d). By reflection it extends to a harmonic function in |w − x| < d with values in [−1,1]. So
its gradient is at most C/d in |w − x| ≤ d/2, and ω_i(w) ≤ C_4 Im w/d there. Let r = d/(2C_4R). Then Rω_i ≤ 1 for |w − x| ≤ r, Im w > 0, and
Lemma 3 gives |Φ_i| ≤ 3B_i there; by symmetry and continuity this holds in the whole disc |w − x| ≤ r. By Cauchy's estimate |Φ_i'| ≤ 6B_i/r for
|w − x| ≤ r/2.

Let κ = 1/(24C_4) and τ = κ/R. So τd = r/12. By (1.3) 100ε̄_k ≤ 100c_0²/R² ≤ κ/R = τ, if 100c_0² ≤ κ. So Lemma 1 gives a point b, and

    |Φ_i(x) − Φ_i(b)| ≤ (r/12)(6B_i/r) = B_i/2.

As in the proof of Lemma 2, Φ_i(b) = −Σ_{ℓ⊂E_i}q_ℓ(b), and all gaps ℓ ⊂ E_i are small. By (2.1) and (1.3), for ℓ of generation j,

    |b − θ_ℓ| ≥ c_1τL_{j−1} = c_1κL_{j−1}/R ≥ 2Rε̄_kL_{j−1} ≥ 2R|ℓ|,

if 2c_0² ≤ c_1κ. So (4.1) can be used, and with (2.2)

    |Φ_i(b)| ≤ 𝒜R² Σ_{ℓ⊂E_i}|ℓ|²/|b − θ_ℓ|² ≤ C𝒜R²(η_k + ε̄_k²R²/κ²).

Taking the supremum over x we get S_i ≤ C𝒜(R²η_k + R⁴ε̄_k²) + B_i/2. If B_i = S_i, then B_i ≤ 2C𝒜(R²η_k + R⁴ε̄_k²); otherwise B_i = C_2e^{−R}. ∎

## 5. The second inequality: the small gaps are controlled by B_i

**Lemma 5.** *𝒜 ≤ C_5 sup_{i>k} B_i.*

*Proof.* Let ℓ be a small gap of generation i > k, and ρ = R|ℓ|. Then |ℓ| = ε_iL_{i−1}, and by (1.3) ρ ≤ Rε̄_kL_{i−1} ≤ c_0²R^{−1}L_{i−1} ≤ L_i/8. The gap ℓ
lies between two arcs of generation i of length L_i. So the other gaps that are not contained in E_i have distance ≥ L_i from ℓ, and
Φ_i − q_ℓ is analytic in |ζ − θ_ℓ| < L_i. Let 𝒞 be the circle |ζ − θ_ℓ| = ρ.

*Φ_i on 𝒞.* Let ζ ∈ 𝒞 ∩ H. The Poisson kernel at ζ is ≤ C Im ζ/|ζ − θ|². The part ℓ of T∖E_i contributes at most C|ℓ|ρ/(ρ/2)² ≤ C/R to ω_i(ζ), because
|ζ − θ| ≥ ρ − |ℓ|/2 ≥ ρ/2 for θ ∈ ℓ. The rest lies in |θ − θ_ℓ| ≥ L_i and contributes at most Cρ/L_i ≤ 3CRε̄_k. So Rω_i(ζ) ≤ C + 3CR²ε̄_k ≤ C, and
Lemma 3 gives |Φ_i(ζ)| ≤ CB_i. By symmetry and continuity this holds on all of 𝒞.

*From 𝒞 to y.* Let y ∈ T with |y − θ_ℓ| ≥ 2ρ. For θ ∈ ℓ Cauchy's formula gives

    κ_y(θ) = (1/2πi)∮_𝒞 κ_y(ζ)·½cot((ζ − θ)/2)dζ,

because κ_y is analytic in |ζ − θ_ℓ| ≤ ρ and ½cot((ζ − θ)/2) has there only the pole ζ = θ, with residue 1. Multiply by −g(θ)/2π and
integrate over ℓ:

    q_ℓ(y) = (1/4πi)∮_𝒞 κ_y(ζ)q_ℓ(ζ)dζ.

In the same way ∮_𝒞 q_ℓ(ζ)dζ = −(1/2π)∫_ℓ g(θ)·4πi dθ = 0. Since Φ_i − q_ℓ is analytic inside 𝒞, we may replace q_ℓ by Φ_i in both integrals. So

    q_ℓ(y) = (1/4πi)∮_𝒞 (κ_y(ζ) − κ_y(θ_ℓ))Φ_i(ζ)dζ.

By (1.1) |κ_y(ζ) − κ_y(θ_ℓ)| ≤ Cρ/|y − θ_ℓ|². Hence |q_ℓ(y)| ≤ C·ρ·(ρ/|y − θ_ℓ|²)·B_i = CB_iR²|ℓ|²/|y − θ_ℓ|². ∎

## 6. End of the proof

By Lemmas 4 and 5 and (1.3)

    𝒜 ≤ C_5 max( C_2e^{−R}, C_3(c_0² + c_0⁴)𝒜 ).

We choose c_0 so small that C_5C_3(c_0² + c_0⁴) ≤ ½. As 𝒜 < ∞, it follows that 𝒜 ≤ C_5C_2e^{−R}. Now Lemma 4 with i = k gives B_k ≤ C_6e^{−R}. So

    |Φ_k| ≤ C_6e^{−R} on E_k°,     |Φ_k| ≤ C_2 on T∖E_k (a.e.).                                 (6.1)

Let α ∈ D and p = (1 − |α|)/(1 + |α|), so P_α ≥ p for the Poisson kernel. By Jensen's inequality, and since C_6 ≥ 1 and C_2 ≥ 1 may be assumed,

    log|Φ_k(α)| ≤ (1/2π)∫_T P_α log|Φ_k| dθ ≤ log(C_2C_6) − (p/2π)|E_k|R = log(C_2C_6) − c_0(p/2π)L_0P_k(η_k + ε̄_k)^{−1/2}.

By (0.1) the right side tends to −∞ along a sequence of indices k. So Φ_k(α) → 0 along this sequence. On the other hand

    |Φ(α) − Φ_k(α)| = |H[g1_{E_k}](α)| ≤ |E_k|/(π(1 − |α|)) → 0.

Hence Φ(α) = 0 for all α ∈ D, and E ∈ U by Lemma `lem:reform`(b) of the paper. ∎

## 7. Consistency checks

* *E ∈ U implies ΣP_k = ∞.* The paper shows ΣP_n ≥ cP_k/η_k for large k if Σε_j² < ∞. Under (0.1) P_k/η_k ≥ P_kη_k^{−1/2} is unbounded, so ΣP_k = ∞, as it must
  be by Carleson's theorem.
* *E ∈ S_3 ⟺ Σε_j² = ∞* (paper). Theorem D assumes Σε_j² < ∞, and S_3 ∩ U = ∅.
* *Where the hypothesis enters.* R²η_k small: the sum of the fields of all small gaps at b. R²ε̄_k small: on the circle of radius R|ℓ| around ℓ the
  harmonic measure of the other large gaps, times R, must be bounded.

## 8. What this does and does not settle

**Settled (if the audit confirms it).** For symmetric Cantor sets of length zero with Σε_j² < ∞ the condition limsup P_k(η_k + ε̄_k)^{−1/2} = ∞ is sufficient for
E ∈ U. This contains Theorem `thm:cantor`(b) of the paper. For ε_j = β/(j+1), 0 < β < ½, the set E is in U.

**Not settled.**
- Whether E ∈ U for the other symmetric Cantor sets with Σε_j² < ∞ and ΣP_k = ∞, for example ε_j = β/(j+1) with ½ ≤ β ≤ 1. A heuristic argument
  (not a proof) suggests that the exponent ½ in (0.1) is not the natural limit and that (η_k + ε̄_k)^{−1} is.
- A description of U for general closed sets.

**Credit.** The scheme (split Φ into the large and the small gaps, good points b, Jensen's inequality) and (2.3) are those of the proof of
Theorem `thm:cantor`(b) in the paper (agent bc-97d0c454). New here are Lemmas 3–5, that is, the use of contour integrals and harmonic
measure to feed the estimate into itself.
