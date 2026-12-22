import Mathlib
import Sec5d

/-!
Section 4.4 (c) of the paper: complex scalars in Lemma 6.
Input: for every n the real space X_ℝ contains vectors e_1, …, e_n of the unit ball with
‖∑ θ_k e_k‖ ≥ n - 1/200 for all signs θ_k (this is what Pisier's theorem gives for X_ℝ).
Output: Lemma 6 with complex coefficients and complex functionals, with the same constant 1/2.
The paper takes the mean value 2/π of |cos|; here four directions are enough: (1+√2)/4 - 1/10 > 1/2.
-/

open Finset

namespace P003

section complexcase

variable {X : Type*} [NormedAddCommGroup X] [NormedSpace ℂ X]

lemma four_dir (x y : ℝ) :
    (1 + √2) * √(x ^ 2 + y ^ 2) ≤ |x| + |y| + (|x + y| + |x - y|) / √2 := by
  have h2 : (√2) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have h0 : 0 < √2 := Real.sqrt_pos.mpr (by norm_num)
  have hm : |x + y| + |x - y| = 2 * max |x| |y| := by
    rcases abs_cases x with ⟨h, h'⟩ | ⟨h, h'⟩ <;> rcases abs_cases y with ⟨k, k'⟩ | ⟨k, k'⟩ <;>
    rcases abs_cases (x + y) with ⟨l, l'⟩ | ⟨l, l'⟩ <;>
    rcases abs_cases (x - y) with ⟨m, m'⟩ | ⟨m, m'⟩ <;>
    rcases max_cases |x| |y| with ⟨n, n'⟩ | ⟨n, n'⟩ <;> linarith
  have hdiv : (|x + y| + |x - y|) / √2 = √2 * max |x| |y| := by
    rw [hm, div_eq_iff h0.ne']
    linear_combination (-(max |x| |y|)) * h2
  rw [hdiv]
  have key : ∀ a b : ℝ, 0 ≤ b → b ≤ a → (1 + √2) * √(a ^ 2 + b ^ 2) ≤ a + b + √2 * a := by
    intro a b hb hab
    have ha : 0 ≤ a := hb.trans hab
    have h3 : √(a ^ 2 + b ^ 2) ≤ (a + b + √2 * a) / (1 + √2) := by
      apply Real.sqrt_le_iff.mpr
      refine ⟨by positivity, ?_⟩
      rw [div_pow, le_div_iff₀ (by positivity)]
      have h4 : (a + b + √2 * a) ^ 2 - (a ^ 2 + b ^ 2) * (1 + √2) ^ 2 =
          2 * (1 + √2) * (b * (a - b)) := by
        linear_combination (-(b ^ 2)) * h2
      have h5 : 0 ≤ 2 * (1 + √2) * (b * (a - b)) := by
        have := mul_nonneg hb (sub_nonneg.mpr hab)
        positivity
      linarith
    rw [le_div_iff₀ (by positivity)] at h3
    linarith
  have hxy : x ^ 2 + y ^ 2 = |x| ^ 2 + |y| ^ 2 := by rw [sq_abs, sq_abs]
  rw [hxy]
  rcases le_total |y| |x| with h | h
  · rw [max_eq_left h]
    exact key _ _ (abs_nonneg y) h
  · rw [max_eq_right h, add_comm (|x| ^ 2)]
    have := key _ _ (abs_nonneg x) h
    linarith

/-- almost isometric real copies of ℓ_1^n -/
def HasL1nC (X : Type*) [NormedAddCommGroup X] [NormedSpace ℂ X] : Prop :=
  ∀ n : ℕ, ∃ e : ℕ → X, (∀ k, ‖e k‖ ≤ 1) ∧ ∀ θ : ℕ → ℝ, (∀ k, θ k = 1 ∨ θ k = -1) →
    (n : ℝ) - 1 / 200 ≤ ‖∑ k ∈ range n, (θ k : ℂ) • e k‖

lemma one_dir {n : ℕ} {e : ℕ → X} (he : ∀ k, ‖e k‖ ≤ 1)
    (hs : ∀ θ : ℕ → ℝ, (∀ k, θ k = 1 ∨ θ k = -1) →
      (n : ℝ) - 1 / 200 ≤ ‖∑ k ∈ range n, (θ k : ℂ) • e k‖)
    (a : ℕ → ℂ) {u : ℂ} (hu : ‖u‖ = 1) :
    ∑ k ∈ range n, |(u * a k).re| - 1 / 10 * ∑ k ∈ range n, ‖a k‖ ≤
      ‖∑ k ∈ range n, a k • e k‖ := by
  let θ : ℕ → ℝ := fun k => if 0 ≤ (u * a k).re then 1 else -1
  have hθ : ∀ k, θ k = 1 ∨ θ k = -1 := by
    intro k
    simp only [θ]
    split_ifs
    exacts [Or.inl rfl, Or.inr rfl]
  have hθabs : ∀ k, θ k * (u * a k).re = |(u * a k).re| := by
    intro k
    simp only [θ]
    split_ifs with h
    · rw [one_mul, abs_of_nonneg h]
    · rw [abs_of_neg (not_le.mp h)]
      ring
  have hθsq : ∀ k, θ k ^ 2 = 1 := by
    intro k
    rcases hθ k with h | h <;> rw [h] <;> norm_num
  obtain ⟨g, hg1, hg2⟩ := exists_dual_vector'' ℂ (∑ k ∈ range n, (θ k : ℂ) • e k)
  have hgb : ∀ v, ‖g v‖ ≤ ‖v‖ := fun v => by
    calc ‖g v‖ ≤ ‖g‖ * ‖v‖ := g.le_opNorm v
      _ ≤ 1 * ‖v‖ := by gcongr
      _ = ‖v‖ := one_mul _
  have hr1 : ∀ k, θ k * (g (e k)).re ≤ 1 := by
    intro k
    have h1 : |(g (e k)).re| ≤ 1 := (Complex.abs_re_le_norm _).trans ((hgb _).trans (he k))
    have h2 := (abs_le.mp h1).1
    have h3 := (abs_le.mp h1).2
    rcases hθ k with h | h <;> rw [h] <;> linarith
  have hsum : ∑ k ∈ range n, θ k * (g (e k)).re = ‖∑ k ∈ range n, (θ k : ℂ) • e k‖ := by
    have h1 := congrArg Complex.re hg2
    rw [map_sum] at h1
    simp only [map_smul, smul_eq_mul, Complex.re_sum, Complex.re_ofReal_mul] at h1
    rw [h1]
    exact Complex.ofReal_re _
  have hdef : ∀ k ∈ range n, 1 - θ k * (g (e k)).re ≤ 1 / 200 := by
    intro k hk
    have h1 : ∑ j ∈ range n, (1 - θ j * (g (e j)).re) ≤ 1 / 200 := by
      rw [Finset.sum_sub_distrib, hsum]
      simp only [Finset.sum_const, card_range, nsmul_eq_mul, mul_one]
      have := hs θ hθ
      linarith
    exact (Finset.single_le_sum (f := fun j => 1 - θ j * (g (e j)).re)
      (fun j _ => sub_nonneg.mpr (hr1 j)) hk).trans h1
  have hclose : ∀ k ∈ range n, ‖g (e k) - (θ k : ℂ)‖ ≤ 1 / 10 := by
    intro k hk
    have h1 := hdef k hk
    have h2 : ‖g (e k)‖ ≤ 1 := (hgb _).trans (he k)
    have h3 : ‖g (e k) - (θ k : ℂ)‖ ^ 2 ≤ (1 / 10) ^ 2 := by
      have h4 : ‖g (e k) - (θ k : ℂ)‖ ^ 2 =
          ‖g (e k)‖ ^ 2 + θ k ^ 2 - 2 * (θ k * (g (e k)).re) := by
        rw [← Complex.normSq_eq_norm_sq, ← Complex.normSq_eq_norm_sq, Complex.normSq_apply,
          Complex.normSq_apply, Complex.sub_re, Complex.sub_im, Complex.ofReal_re,
          Complex.ofReal_im]
        ring
      rw [h4, hθsq]
      have h5 : ‖g (e k)‖ ^ 2 ≤ 1 := by
        have := norm_nonneg (g (e k))
        nlinarith
      linarith
    exact (pow_le_pow_iff_left₀ (norm_nonneg _) (by norm_num) two_ne_zero).mp h3
  have hlow : ∑ k ∈ range n, |(u * a k).re| ≤ ‖∑ k ∈ range n, a k * (θ k : ℂ)‖ := by
    have h1 : (u * ∑ k ∈ range n, a k * (θ k : ℂ)).re = ∑ k ∈ range n, |(u * a k).re| := by
      rw [Finset.mul_sum, Complex.re_sum]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [← hθabs k, ← mul_assoc, mul_comm _ (θ k : ℂ), Complex.re_ofReal_mul]
    rw [← h1]
    calc _ ≤ ‖u * ∑ k ∈ range n, a k * (θ k : ℂ)‖ := Complex.re_le_norm _
      _ = _ := by rw [norm_mul, hu, one_mul]
  have herr : ‖∑ k ∈ range n, a k * (θ k : ℂ) - g (∑ k ∈ range n, a k • e k)‖ ≤
      1 / 10 * ∑ k ∈ range n, ‖a k‖ := by
    rw [map_sum, ← Finset.sum_sub_distrib, Finset.mul_sum]
    refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun k hk => ?_)
    rw [map_smul, smul_eq_mul, ← mul_sub, norm_mul, norm_sub_rev, mul_comm]
    exact mul_le_mul_of_nonneg_right (hclose k hk) (norm_nonneg _)
  have h6 := hgb (∑ k ∈ range n, a k • e k)
  have h7 := norm_add_le (∑ k ∈ range n, a k * (θ k : ℂ) - g (∑ k ∈ range n, a k • e k))
    (g (∑ k ∈ range n, a k • e k))
  rw [sub_add_cancel] at h7
  linarith

/-- the lower estimate in Section 4.4 (c), for complex coefficients -/
theorem complex_half {n : ℕ} {e : ℕ → X} (he : ∀ k, ‖e k‖ ≤ 1)
    (hs : ∀ θ : ℕ → ℝ, (∀ k, θ k = 1 ∨ θ k = -1) →
      (n : ℝ) - 1 / 200 ≤ ‖∑ k ∈ range n, (θ k : ℂ) • e k‖) (a : ℕ → ℂ) :
    1 / 2 * ∑ k ∈ range n, ‖a k‖ ≤ ‖∑ k ∈ range n, a k • e k‖ := by
  have hs2 : (√2) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hs0 : 0 < √2 := Real.sqrt_pos.mpr (by norm_num)
  have hinv : (1 / √2) ^ 2 + (1 / √2) ^ 2 = 1 := by
    rw [div_pow, hs2]
    norm_num
  have n3 : ‖(⟨1 / √2, -(1 / √2)⟩ : ℂ)‖ = 1 := by
    rw [Complex.norm_eq_sqrt_sq_add_sq]
    simp only [neg_sq]
    rw [hinv, Real.sqrt_one]
  have n4 : ‖(⟨1 / √2, 1 / √2⟩ : ℂ)‖ = 1 := by
    rw [Complex.norm_eq_sqrt_sq_add_sq]
    simp only
    rw [hinv, Real.sqrt_one]
  have h1 := one_dir he hs a (u := 1) (by simp)
  have h2 := one_dir he hs a (u := -Complex.I) (by simp)
  have h3 := one_dir he hs a n3
  have h4 := one_dir he hs a n4
  have h5 : (1 + √2) * ∑ k ∈ range n, ‖a k‖ ≤
      ∑ k ∈ range n, |((1 : ℂ) * a k).re| + ∑ k ∈ range n, |(-Complex.I * a k).re| +
      ∑ k ∈ range n, |((⟨1 / √2, -(1 / √2)⟩ : ℂ) * a k).re| +
      ∑ k ∈ range n, |((⟨1 / √2, 1 / √2⟩ : ℂ) * a k).re| := by
    rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib,
      Finset.mul_sum]
    refine Finset.sum_le_sum fun k _ => ?_
    have h := four_dir (a k).re (a k).im
    rw [← Complex.norm_eq_sqrt_sq_add_sq] at h
    have e1 : ((1 : ℂ) * a k).re = (a k).re := by rw [one_mul]
    have e2 : (-Complex.I * a k).re = (a k).im := by simp
    have e3 : ((⟨1 / √2, -(1 / √2)⟩ : ℂ) * a k).re = ((a k).re + (a k).im) / √2 := by
      rw [Complex.mul_re]
      ring
    have e4 : ((⟨1 / √2, 1 / √2⟩ : ℂ) * a k).re = ((a k).re - (a k).im) / √2 := by
      rw [Complex.mul_re]
      ring
    rw [e1, e2, e3, e4, abs_div, abs_div, abs_of_pos hs0]
    have e5 : (|(a k).re + (a k).im| + |(a k).re - (a k).im|) / √2 =
        |(a k).re + (a k).im| / √2 + |(a k).re - (a k).im| / √2 := add_div _ _ _
    linarith
  have h6 : (7 / 5 : ℝ) ≤ √2 := Real.le_sqrt_of_sq_le (by norm_num)
  have h7 : 0 ≤ ∑ k ∈ range n, ‖a k‖ := Finset.sum_nonneg fun k _ => norm_nonneg _
  nlinarith [mul_le_mul_of_nonneg_right h6 h7]

/-- Lemma 6 for complex scalars: the dimension count with complex functionals -/
theorem lemma6_complex (hX : HasL1nC X) {Γ : Set (X →L[ℂ] ℂ)} (hΓ : Γ.Finite) (N : ℕ) :
    ∃ ζ : ℕ → X, (∀ j < N, ∀ g ∈ Γ, g (ζ j) = 0) ∧ ∀ a : ℕ → ℂ,
      1 / 2 * ∑ i ∈ range N, ‖a i‖ ≤ ‖∑ i ∈ range N, a i • ζ i‖ ∧
      ‖∑ i ∈ range N, a i • ζ i‖ ≤ ∑ i ∈ range N, ‖a i‖ := by
  have := hΓ.fintype
  set d := Fintype.card Γ + 1 with hd
  obtain ⟨e, he, hs⟩ := hX (N * d)
  have hc : ∀ j : ℕ, ∃ c : ℕ → ℂ, ∑ i ∈ range d, ‖c i‖ = 1 ∧
      ∀ g ∈ Γ, g (∑ i ∈ range d, c i • e (j * d + i)) = 0 := by
    intro j
    let φ : (Fin d → ℂ) →ₗ[ℂ] (Γ → ℂ) :=
      (LinearMap.pi fun g : Γ => (g : X →L[ℂ] ℂ).toLinearMap) ∘ₗ
        (Fintype.linearCombination ℂ fun i : Fin d => e (j * d + i))
    have hker : LinearMap.ker φ ≠ ⊥ := LinearMap.ker_ne_bot_of_finrank_lt (by simp [hd])
    obtain ⟨c, hcker, hc0⟩ := (Submodule.ne_bot_iff _).mp hker
    set s := ∑ i, ‖c i‖ with hsdef
    have hspos : 0 < s := by
      obtain ⟨i, hi⟩ := Function.ne_iff.mp hc0
      have h1 : 0 < ‖c i‖ := norm_pos_iff.mpr hi
      exact lt_of_lt_of_le h1 (Finset.single_le_sum (f := fun i => ‖c i‖)
        (fun i _ => norm_nonneg _) (Finset.mem_univ i))
    have hsn : ‖((s : ℂ))⁻¹‖ = s⁻¹ := by
      rw [norm_inv, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hspos]
    refine ⟨fun i => if h : i < d then (s : ℂ)⁻¹ * c ⟨i, h⟩ else 0, ?_, fun g hg => ?_⟩
    · rw [Finset.sum_range]
      simp only [Fin.is_lt, dite_true, Fin.eta, norm_mul, hsn]
      rw [← Finset.mul_sum, inv_mul_cancel₀ hspos.ne']
    · rw [Finset.sum_range]
      simp only [Fin.is_lt, dite_true, Fin.eta, mul_smul]
      rw [← Finset.smul_sum, map_smul]
      have h1 := congrFun (LinearMap.mem_ker.mp hcker) ⟨g, hg⟩
      have h1 : g (∑ i : Fin d, c i • e (j * d + i)) = 0 := h1
      rw [h1, smul_zero]
  choose c hc1 hc2 using hc
  refine ⟨fun j => ∑ i ∈ range d, c j i • e (j * d + i), fun j _ g hg => hc2 j g hg,
    fun a => ?_⟩
  have h0 := complex_half he hs fun n => a (n / d) * c (n / d) (n % d)
  have h0' : ‖∑ k ∈ range (N * d), (a (k / d) * c (k / d) (k % d)) • e k‖ ≤
      ∑ k ∈ range (N * d), ‖a (k / d) * c (k / d) (k % d)‖ := by
    refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun k _ => ?_)
    rw [norm_smul]
    exact mul_le_of_le_one_right (norm_nonneg _) (he k)
  rw [sum_range_pairs, sum_range_pairs] at h0 h0'
  have h2 : ∑ t ∈ range N, ∑ i ∈ range d,
      ‖a ((t * d + i) / d) * c ((t * d + i) / d) ((t * d + i) % d)‖ =
      ∑ t ∈ range N, ‖a t‖ := by
    refine Finset.sum_congr rfl fun t _ => ?_
    calc _ = ∑ i ∈ range d, ‖a t‖ * ‖c t i‖ := by
          refine Finset.sum_congr rfl fun i hi => ?_
          rw [pair_mod (Finset.mem_range.mp hi), pair_div (Finset.mem_range.mp hi), norm_mul]
      _ = _ := by rw [← Finset.mul_sum, hc1, mul_one]
  have h3 : ∑ t ∈ range N, ∑ i ∈ range d,
      (a ((t * d + i) / d) * c ((t * d + i) / d) ((t * d + i) % d)) • e (t * d + i) =
      ∑ t ∈ range N, a t • ∑ i ∈ range d, c t i • e (t * d + i) := by
    refine Finset.sum_congr rfl fun t _ => ?_
    rw [Finset.smul_sum]
    refine Finset.sum_congr rfl fun i hi => ?_
    rw [pair_mod (Finset.mem_range.mp hi), pair_div (Finset.mem_range.mp hi), mul_smul]
  rw [h2, h3] at h0 h0'
  exact ⟨h0, h0'⟩

end complexcase

end P003

#print axioms P003.lemma6_complex
