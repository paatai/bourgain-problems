import Mathlib

/-! The Cilleruelo–Granville conjecture and the elementary geometry of a short arc. -/

open Finset
noncomputable section
namespace ShortArc

local notation "ιℂ" => GaussianInt.toComplex

/-- Gaussian integers on the closed arc that starts at angle a and has length R^δ. -/
def OnArc (R δ a : ℝ) (z : GaussianInt) : Prop :=
  ∃ t ∈ Set.Icc a (a + R ^ (δ - 1)), ιℂ z = R * Complex.exp (Complex.I * t)

/-- The full question at one exponent. -/
def UniformBound (δ : ℝ) : Prop :=
  ∃ B : ℕ, ∀ R : ℝ, 1 ≤ R → ∀ a : ℝ, ∀ S : Finset GaussianInt,
    (∀ z ∈ S, OnArc R δ a z) → S.card ≤ B

def CillerueloGranville : Prop := ∀ δ : ℝ, 0 < δ → δ < 1 → UniformBound δ

lemma OnArc.radius {R δ a : ℝ} {z : GaussianInt} (h : OnArc R δ a z) (hR : 0 < R) :
    ‖ιℂ z‖ = R := by
  obtain ⟨t, _, ht⟩ := h
  rw [ht, norm_mul, Complex.norm_exp_I_mul_ofReal, mul_one, Complex.norm_real,
    Real.norm_eq_abs, abs_of_pos hR]

lemma OnArc.chord {R δ a : ℝ} {z w : GaussianInt}
    (hz : OnArc R δ a z) (hw : OnArc R δ a w) (hR : 0 < R) :
    ‖ιℂ z - ιℂ w‖ < R ^ δ := by
  obtain ⟨t, ⟨ht, ht'⟩, hzt⟩ := hz
  obtain ⟨s, ⟨hs, hs'⟩, hws⟩ := hw
  rw [hzt, hws, ← mul_sub, norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hR]
  have key : Complex.exp (Complex.I * t) - Complex.exp (Complex.I * s) =
      Complex.exp (Complex.I * s) * (Complex.exp (Complex.I * ↑(t - s)) - 1) := by
    rw [mul_sub, ← Complex.exp_add, Complex.ofReal_sub, mul_one]
    congr 2
    ring
  have he : R ^ δ = R * R ^ (δ - 1) := by
    rw [Real.rpow_sub hR, Real.rpow_one, mul_div_cancel₀ _ hR.ne']
  rw [key, norm_mul, Complex.norm_exp_I_mul_ofReal, one_mul, he]
  apply mul_lt_mul_of_pos_left _ hR
  by_cases h : t - s = 0
  · simp [h, Real.rpow_pos_of_pos hR]
  rw [Complex.norm_exp_I_mul_ofReal_sub_one, Real.norm_eq_abs, abs_mul, abs_of_pos
    (show (0 : ℝ) < 2 by norm_num)]
  have hsine := Real.abs_sin_lt_abs (div_ne_zero h (two_ne_zero : (2 : ℝ) ≠ 0))
  rw [abs_div, abs_of_pos (show (0 : ℝ) < 2 by norm_num)] at hsine
  have hd : |t - s| ≤ R ^ (δ - 1) := abs_le.mpr ⟨by linarith, by linarith⟩
  linarith

lemma box_bound {R δ t : ℝ} (hr : 0 < R) (B : ℕ) (hB : R ≤ B)
    (S : Finset GaussianInt) (hS : ∀ z ∈ S, OnArc R δ t z) :
    S.card ≤ ((Icc (-(B : ℤ)) B) ×ˢ (Icc (-(B : ℤ)) B)).card := by
  apply card_le_card_of_injOn (fun z ↦ (z.re, z.im))
  · intro z hz
    have h := (hS z hz).radius hr
    have hx : |(z.re : ℝ)| ≤ B := by rw [GaussianInt.intCast_re]; exact
      (Complex.abs_re_le_norm _).trans (h.le.trans hB)
    have hy : |(z.im : ℝ)| ≤ B := by rw [GaussianInt.intCast_im]; exact
      (Complex.abs_im_le_norm _).trans (h.le.trans hB)
    exact mem_product.mpr ⟨mem_Icc.mpr (by exact_mod_cast abs_le.mp hx),
      mem_Icc.mpr (by exact_mod_cast abs_le.mp hy)⟩
  · exact fun _ _ _ _ h ↦ Zsqrtd.ext (congrArg Prod.fst h) (congrArg Prod.snd h)

end ShortArc
