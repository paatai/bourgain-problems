import P232

/-! The exponent and radius conventions in Cilleruelo–Granville, Conjecture 12.1. -/
namespace ShortArc

private lemma small_radius {R t : ℝ} (hR : 0 < R) (hr : R < 1)
    {p : ℤ × ℤ} (hx : (p.1 : ℝ) = R * Real.cos t)
    (hy : (p.2 : ℝ) = R * Real.sin t) : False := by
  have hn : (p.1 : ℝ)^2 + (p.2 : ℝ)^2 = R^2 := by
    rw [hx, hy, mul_pow, mul_pow, ← mul_add, add_comm (Real.cos t ^ 2),
      Real.sin_sq_add_cos_sq, mul_one]
  have hpos : (0 : ℤ) < p.1 ^ 2 + p.2 ^ 2 := by
    have hh : (0 : ℝ) < (p.1 : ℝ)^2 + (p.2 : ℝ)^2 := by rw [hn]; positivity
    exact_mod_cast hh
  have hlt : p.1 ^ 2 + p.2 ^ 2 < (1 : ℤ) := by
    have hh : (p.1 : ℝ)^2 + (p.2 : ℝ)^2 < (1 : ℝ) := by rw [hn]; nlinarith
    exact_mod_cast hh
  omega

/-- For every positive ε, a bound uniform in every positive radius, every
starting angle, and every closed arc of length at most R^(1-ε). -/
theorem conjecture_12_1 :
    ∀ ε : ℝ, 0 < ε → ∃ B : ℕ, ∀ R : ℝ, 0 < R →
      ∀ a L : ℝ, 0 ≤ L → L ≤ R ^ (1-ε) →
        let T : Set (ℤ × ℤ) := {p | ∃ t ∈ Set.Icc a (a + L/R),
          (p.1 : ℝ) = R * Real.cos t ∧ (p.2 : ℝ) = R * Real.sin t}
        T.Finite ∧ T.ncard ≤ B := by
  intro ε he
  let δ := max (1-ε) (1/2)
  have hδ : 0 < δ := lt_max_of_lt_right (by norm_num)
  have hδ' : δ < 1 := max_lt (by linarith) (by norm_num)
  obtain ⟨B,hB⟩ := integer_pairs δ hδ hδ'
  refine ⟨B, ?_⟩
  intro R hR a L hL hL' T
  rcases le_or_gt 1 R with hr | hr
  · exact hB R hr a L hL (hL'.trans (Real.rpow_le_rpow_of_exponent_le hr (le_max_left _ _)))
  have ht : T = ∅ := by
    apply Set.eq_empty_of_forall_notMem
    rintro p ⟨t, _, hx, hy⟩
    exact small_radius hR hr hx hy
  simp [ht]

end ShortArc
