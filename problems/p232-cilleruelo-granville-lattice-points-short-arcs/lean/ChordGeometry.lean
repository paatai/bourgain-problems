import ArcGeometry
import ChordData

/-! From normalized squared chord lengths to an arc bound. -/
noncomputable section
namespace ShortArc.Rational
open Finset
local notation "ιℂ" => GaussianInt.toComplex

def denom (w : GaussianInt) : ℤ := 4 * w.norm

def dist (w z : GaussianInt) : ℚ := ((z-w).norm : ℚ) / denom w

def cross (w z : GaussianInt) : ℤ := z.re * w.im - z.im * w.re

lemma denom_eq {R δ a : ℝ} {w : GaussianInt} (hr : 0 < R) (hw : OnArc R δ a w) :
    (denom w : ℝ) = 4 * R^2 := by
  simp only [denom, Int.cast_mul, Int.cast_ofNat, GaussianInt.intCast_real_norm,
    Complex.normSq_eq_norm_sq, hw.radius hr]

lemma same_norm {R δ a : ℝ} {w z : GaussianInt} (hr : 0 < R)
    (hw : OnArc R δ a w) (hz : OnArc R δ a z) : z.norm = w.norm := by
  apply Int.cast_injective (α := ℝ)
  rw [GaussianInt.intCast_real_norm, GaussianInt.intCast_real_norm,
    Complex.normSq_eq_norm_sq, Complex.normSq_eq_norm_sq, hw.radius hr, hz.radius hr]

private lemma sub_re (x y : GaussianInt) : (x-y).re = x.re-y.re := rfl
private lemma sub_im (x y : GaussianInt) : (x-y).im = x.im-y.im := rfl

lemma area_identity (w z : GaussianInt) (h : z.norm = w.norm) :
    (z-w).norm * (denom w - (z-w).norm) = (2 * cross w z)^2 := by
  simp only [denom, cross, Zsqrtd.norm_def, sub_re, sub_im] at *
  linear_combination
    -(z.re*z.re + z.im*z.im + 3*w.re*w.re + 3*w.im*w.im -
      4 * (z.re*w.re + z.im*w.im)) * h

lemma dist_square (w z : GaussianInt) (h : z.norm = w.norm) (hw : 0 < denom w) :
    dist w z * (1 - dist w z) = ((2 * (cross w z : ℚ)) / denom w)^2 := by
  have hd : (denom w : ℚ) ≠ 0 := by exact_mod_cast hw.ne'
  have he : ((z-w).norm : ℚ) * ((denom w : ℚ) - (z-w).norm) =
      (2 * (cross w z : ℚ))^2 := by exact_mod_cast area_identity w z h
  unfold dist
  field_simp
  linarith

lemma dist_integral (w z : GaussianInt) (hw : 0 < denom w) :
    IsIntegral ℤ (dist w z * (denom w : ℚ)) := by
  have hd : (denom w : ℚ) ≠ 0 := by exact_mod_cast hw.ne'
  rw [dist, div_mul_cancel₀ _ hd]
  exact isIntegral_intCast _

/-- A squared chord and the sign of the oriented area recover the point. -/
lemma recover {w z u : GaussianInt} (hw : 0 < denom w) (hz : z.norm = w.norm)
    (hu : u.norm = w.norm) (he : dist w z = dist w u)
    (hs : 0 ≤ cross w z ↔ 0 ≤ cross w u) : z = u := by
  have hd : (denom w : ℚ) ≠ 0 := by exact_mod_cast hw.ne'
  have hn : (z-w).norm = (u-w).norm := by
    exact_mod_cast (div_left_inj' hd).mp he
  have hc : cross w z = cross w u := by
    have hh := area_identity w z hz
    rw [hn, area_identity w u hu] at hh
    rcases eq_or_eq_neg_of_sq_eq_sq _ _ hh with h | h <;> omega
  have hd' : w.norm ≠ 0 := by unfold denom at hw; omega
  have hdot : z.re*w.re + z.im*w.im = u.re*w.re + u.im*w.im := by
    have hzu := hz.trans hu.symm
    simp only [Zsqrtd.norm_def, sub_re, sub_im] at hn hzu
    linarith
  unfold cross at hc
  apply Zsqrtd.ext
  · apply mul_left_cancel₀ hd'
    rw [Zsqrtd.norm_def]
    linear_combination w.re * hdot + w.im * hc
  · apply mul_left_cancel₀ hd'
    rw [Zsqrtd.norm_def]
    linear_combination w.im * hdot - w.re * hc

lemma image_card {w : GaussianInt} (hw : 0 < denom w)
    (U : Finset GaussianInt) (hU : ∀ z ∈ U, z.norm = w.norm) :
    U.card ≤ (U.image (dist w)).card * 2 := by
  classical
  have h : U.card ≤ (U.image (dist w) ×ˢ (univ : Finset Bool)).card := by
    apply card_le_card_of_injOn (fun z ↦ (dist w z, decide (0 ≤ cross w z)))
    · intro z hz
      exact mem_product.mpr ⟨mem_image_of_mem _ hz, mem_univ _⟩
    · intro z hz u hu he
      apply recover hw (hU z hz) (hU u hu) (congrArg Prod.fst he)
      simpa using congrArg Prod.snd he
  simpa using h

/-- The normalized length x is at most 1/4. The real ratio (1-x)/x
is large in terms of the common integer denominator 4R². -/
lemma dist_small {R δ a : ℝ} {w z : GaussianInt} (hr : 2 ≤ R) (hδ : δ < 1)
    (hw : OnArc R δ a w) (hz : OnArc R δ a z) (hne : z ≠ w) :
    0 < (dist w z : ℝ) ∧ (dist w z : ℝ) < 1 ∧
    (1-δ)/4 * Real.log (denom w) ≤
      (Real.log (1 - (dist w z : ℝ)) - Real.log (dist w z : ℝ)) / 2 := by
  have hR : 0 < R := by linarith
  let d := ‖ιℂ z - ιℂ w‖
  have hd : 0 < d := norm_pos_iff.mpr (sub_ne_zero.mpr (GaussianInt.toComplex_injective.ne hne))
  have hdR : d < R^δ := hz.chord hw hR
  have hr' : 1 ≤ R := by linarith
  have hd' : d < R := hdR.trans_le (by simpa using
    (Real.rpow_le_rpow_of_exponent_le hr' hδ.le))
  have he : (dist w z : ℝ) = d^2 / (4*R^2) := by
    unfold dist d
    rw [Rat.cast_div, Rat.cast_intCast, Rat.cast_intCast, GaussianInt.intCast_real_norm,
      Complex.normSq_eq_norm_sq, map_sub, denom_eq hR hw]
  have hx : (dist w z : ℝ) < 1/4 := by
    rw [he, div_lt_div_iff₀ (by positivity) (by norm_num)]
    nlinarith
  refine ⟨by rw [he]; positivity, by linarith, ?_⟩
  have h1 := Real.log_le_log (by norm_num : (0 : ℝ) < 1/4)
    (by linarith : 1/4 ≤ 1 - (dist w z : ℝ))
  have h2 := Real.log_le_log hd hdR.le
  rw [Real.log_rpow hR] at h2
  have h3 := Real.log_le_log (by norm_num : (0 : ℝ) < 4)
    (by nlinarith : 4 ≤ R^2)
  rw [Real.log_pow, Nat.cast_ofNat] at h3
  rw [Real.log_div (by norm_num) (by norm_num), Real.log_one] at h1
  have hl : Real.log (dist w z : ℝ) = 2*Real.log d - (Real.log 4 + 2*Real.log R) := by
    rw [he, Real.log_div (by positivity) (by positivity),
      Real.log_mul (by norm_num) (by positivity), Real.log_pow, Real.log_pow, Nat.cast_ofNat]
  rw [denom_eq hR hw, Real.log_mul (by norm_num) (by positivity),
    Real.log_pow, Nat.cast_ofNat, hl]
  nlinarith [mul_le_mul_of_nonneg_left h3 (sub_nonneg.mpr hδ.le)]

lemma grid_bound {R δ a : ℝ} (hr : 2 ≤ R) (hδ : δ < 1)
    (S : Finset GaussianInt) (hS : ∀ z ∈ S, OnArc R δ a z)
    {m : ℕ} (P : MvPolynomial (Fin m) ℚ) (hp : P ≠ 0) (B : ℝ)
    (hB : B ≤ Real.log (4*R^2))
    (h : ∀ s : Sample m ((1-δ)/4), B ≤ s.H → MvPolynomial.eval s.x P = 0) :
    S.card ≤ 2*P.totalDegree+1 := by
  classical
  by_contra! hcard
  have hR : 0 < R := by linarith
  obtain ⟨w, hw⟩ := card_pos.mp (by omega : 0 < S.card)
  have he := denom_eq hR (hS _ hw)
  have hd : 0 < denom w := by
    have hh : (0 : ℝ) < denom w := by rw [he]; positivity
    exact_mod_cast hh
  let T := (S.erase w).image (dist w)
  have hT : P.totalDegree < T.card := by
    have hc := image_card hd (S.erase w) (fun z hz ↦
      same_norm hR (hS w hw) (hS z (mem_erase.mp hz).2))
    rw [card_erase_of_mem hw] at hc
    unfold T
    omega
  apply hp
  apply MvPolynomial.eq_zero_of_eval_zero_at_prod_finset P (fun _ ↦ T)
    (fun i ↦ (P.degreeOf_le_totalDegree i).trans_lt hT)
  intro x hx
  choose z hz hxz using fun i ↦ mem_image.mp (hx i)
  have hzi (i) := hS (z i) (mem_erase.mp (hz i)).2
  have hg (i) := dist_small hr hδ (hS _ hw) (hzi i) (mem_erase.mp (hz i)).1
  let s : Sample m ((1-δ)/4) := {
    L := denom w
    pos := hd
    x := fun i ↦ dist w (z i)
    r := fun i ↦ (2 * (cross w (z i) : ℚ)) / denom w
    xpos := fun i ↦ (hg i).1
    xlt := fun i ↦ (hg i).2.1
    denom := fun i ↦ dist_integral w _ hd
    square := fun i ↦ dist_square _ _ (same_norm hR (hS _ hw) (hzi i)) hd
    close := fun i ↦ (hg i).2.2
  }
  have hx' : x = s.x := funext fun i ↦ (hxz i).symm
  rw [hx']
  exact h s (by change B ≤ Real.log (denom w); rw [he]; exact hB)

theorem of_rational_bound (h : RationalBound) : CillerueloGranville := by
  intro δ _ hδ
  let η := (1-δ)/4
  have hp : 0 < η := by unfold η; linarith
  obtain ⟨m, hm⟩ := exists_nat_gt (1/η)
  have hm' : 0 < m := Nat.cast_pos.mp ((div_pos one_pos hp).trans hm)
  obtain ⟨P, B, hP, hB⟩ := h m hm' η ((div_lt_iff₀ hp).mp hm)
  obtain ⟨M, hM⟩ := exists_nat_gt (max 2 (Real.exp B))
  refine ⟨max (2 * P.totalDegree + 1)
    ((Icc (-(M : ℤ)) M) ×ˢ (Icc (-(M : ℤ)) M)).card, ?_⟩
  intro R hR a S hS
  rcases le_or_gt R M with hr|hr
  · exact (box_bound (by linarith) M hr S hS).trans (le_max_right _ _)
  have hr' : 2 ≤ R := (le_max_left _ _).trans (hM.trans hr).le
  have hb : Real.exp B ≤ R := (le_max_right _ _).trans (hM.trans hr).le
  have hl : B ≤ Real.log (4*R^2) := by
    have hh := Real.log_le_log (Real.exp_pos B) (hb.trans (by nlinarith : R ≤ 4*R^2))
    rwa [Real.log_exp] at hh
  exact (grid_bound hr' hδ S hS P hP B hl hB).trans (le_max_left _ _)

end ShortArc.Rational
