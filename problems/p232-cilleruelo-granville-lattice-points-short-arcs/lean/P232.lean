import ChordGeometry
import ChordObstruction

/-! Cilleruelo–Granville, Close lattice points on circles, Conjecture 12.1. -/
namespace ShortArc

theorem cilleruelo_granville : CillerueloGranville :=
  Rational.of_rational_bound Rational.rational_bound

/-- An expanded statement to make the exact quantifiers easy to inspect. -/
theorem short_arcs :
    ∀ δ : ℝ, 0 < δ → δ < 1 →
      ∃ B : ℕ, ∀ R : ℝ, 1 ≤ R → ∀ a : ℝ, ∀ S : Finset GaussianInt,
        (∀ z ∈ S, ∃ t ∈ Set.Icc a (a + R ^ (δ - 1)),
          GaussianInt.toComplex z = R * Complex.exp (Complex.I * t)) → S.card ≤ B :=
  cilleruelo_granville

/-- Original formulation using integer pairs, a starting angle a and the
arc length L. Finiteness is included explicitly because ncard alone would
not rule out an infinite set. The same B works for all R, a and L. -/
theorem integer_pairs :
    ∀ δ : ℝ, 0 < δ → δ < 1 → ∃ B : ℕ, ∀ R : ℝ, 1 ≤ R →
      ∀ a L : ℝ, 0 ≤ L → L ≤ R ^ δ →
        let T : Set (ℤ × ℤ) := {p | ∃ t ∈ Set.Icc a (a + L/R),
          (p.1 : ℝ) = R * Real.cos t ∧ (p.2 : ℝ) = R * Real.sin t}
        T.Finite ∧ T.ncard ≤ B := by
  classical
  intro δ hδ hδ'
  obtain ⟨B,hB⟩ := short_arcs δ hδ hδ'
  refine ⟨B, ?_⟩
  intro R hr a L _ hL T
  have hR : 0 < R := by linarith
  let f : ℤ × ℤ → GaussianInt := fun p ↦ ⟨p.1, p.2⟩
  have hf : Function.Injective f :=
    fun _ _ he ↦ Prod.ext (congrArg Zsqrtd.re he) (congrArg Zsqrtd.im he)
  have hall (U : Finset (ℤ × ℤ)) (hu : (U : Set (ℤ × ℤ)) ⊆ T) : U.card ≤ B := by
    rw [← Finset.card_image_of_injective U hf]
    apply hB R hr a
    intro z hz
    obtain ⟨p,hp,rfl⟩ := Finset.mem_image.mp hz
    obtain ⟨t, ⟨ht, ht'⟩, hx, hy⟩ := hu hp
    refine ⟨t, ⟨ht, ?_⟩, ?_⟩
    · rw [Real.rpow_sub_one hR.ne']
      exact ht'.trans (add_le_add_right (div_le_div_of_nonneg_right hL hR.le) _)
    · rw [mul_comm Complex.I]
      apply Complex.ext
      · rw [← GaussianInt.intCast_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero, Complex.exp_ofReal_mul_I_re]
        exact hx
      · rw [← GaussianInt.intCast_im, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, zero_mul, add_zero, Complex.exp_ofReal_mul_I_im]
        exact hy
  have hfin : T.Finite := by
    by_contra hinf
    obtain ⟨U,hu,hc⟩ := Set.Infinite.exists_subset_card_eq hinf (B+1)
    have := hall U hu
    omega
  refine ⟨hfin, ?_⟩
  rw [Set.ncard_eq_toFinset_card T hfin]
  exact hall _ hfin.coe_toFinset.subset

end ShortArc
