import Mathlib
import Theorem1

/-!
Remarks on the definition `RNP` and on the theorems.  They are not used in the proofs.

* `RNP_iff`: an equivalent form of `RNP` in which the notions of Mathlib for vector measures are written out as in
  the books: `G` is a function on sets that is countably additive on the measurable sets; it is `μ`-continuous, that
  is, `G(A)` is small if `μ(A)` is small; and the sums `∑ ‖G(A)‖` over finite families of disjoint measurable sets
  are bounded.
* `RNP_real`: the real line has the RNP.
* `not_RNP_linfty`: the space `ℓ_∞` of bounded real sequences does not have the RNP.
* `RNP.subspace`: the RNP passes to closed subspaces.
* `theorem1_iff`: a Banach space has the RNP if and only if every closed subspace with a Schauder basis has it.
* `RNP_universe`: for a Banach space it does not matter in which universe the measure spaces are.
* `theorem2_RNP`: Theorem 2 with the definition of the RNP by vector measures.  (In `Final3.lean` the RNP has the
  form (R3) of Section 1.2.)
-/

set_option autoImplicit false

open MeasureTheory Set Filter Topology
open scoped ENNReal

namespace P003

universe u v w

/-- the definition of the RNP, written out with a set function `G` -/
theorem RNP_iff {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X] : RNP.{u, v} X ↔
    ∀ (Ω : Type v) [MeasurableSpace Ω] (μ : Measure Ω) [IsFiniteMeasure μ] (G : Set Ω → X),
      -- `G` is countably additive
      (∀ A : ℕ → Set Ω, (∀ n, MeasurableSet (A n)) → (∀ m n, m ≠ n → Disjoint (A m) (A n)) →
        HasSum (fun n => G (A n)) (G (⋃ n, A n))) →
      -- `G` is `μ`-continuous
      (∀ ε > 0, ∃ δ > 0, ∀ A, MeasurableSet A → μ.real A < δ → ‖G A‖ < ε) →
      -- `G` has bounded variation
      (∃ C : ℝ, ∀ P : Finset (Set Ω), (∀ A ∈ P, MeasurableSet A) →
        (∀ A ∈ P, ∀ B ∈ P, A ≠ B → Disjoint A B) → ∑ A ∈ P, ‖G A‖ ≤ C) →
      ∃ g : Ω → X, Integrable g μ ∧ ∀ A, MeasurableSet A → G A = ∫ ω in A, g ω ∂μ := by
  classical
  constructor
  · intro h Ω _ μ _ G hadd hcont ⟨C, hC⟩
    have h0 : G ∅ = 0 := by
      have h1 := hadd (fun _ => ∅) (fun _ => MeasurableSet.empty) (fun _ _ _ => disjoint_bot_left)
      exact tendsto_nhds_unique tendsto_const_nhds h1.summable.tendsto_atTop_zero
    let G' : VectorMeasure Ω X :=
      { measureOf' := fun A => if MeasurableSet A then G A else 0
        empty' := by simp [h0]
        not_measurable' := fun A hA => by simp [hA]
        m_iUnion' := fun A hA hd => by
          simp only [hA, MeasurableSet.iUnion hA, ite_true]
          exact hadd A hA fun m n hmn => hd hmn }
    have hG' : ∀ A, MeasurableSet A → G' A = G A := fun A hA => by
      change (if MeasurableSet A then G A else 0) = G A
      simp [hA]
    obtain ⟨g, hg, hgG⟩ := h Ω μ G' (by
      intro A hA
      by_cases hAm : MeasurableSet A
      · rw [Measure.toENNRealVectorMeasure_apply_measurable hAm] at hA
        rw [hG' A hAm, ← norm_le_zero_iff]
        refine le_of_forall_pos_lt_add fun ε hε => ?_
        obtain ⟨δ, hδ, h1⟩ := hcont ε hε
        rw [zero_add]
        exact h1 A hAm (by rw [measureReal_def, hA]; simpa using hδ)
      · exact G'.not_measurable hAm) (by
      intro htop
      obtain ⟨P, _, hd, hm, hP⟩ := G'.exists_lt_sum_of_lt_variation MeasurableSet.univ
        (show ENNReal.ofReal C < G'.variation univ by rw [htop]; exact ENNReal.ofReal_lt_top)
      refine absurd hP (not_lt.mpr ?_)
      calc ∑ A ∈ P, ‖G' A‖ₑ = ENNReal.ofReal (∑ A ∈ P, ‖G A‖) := by
            rw [ENNReal.ofReal_sum_of_nonneg fun A _ => norm_nonneg _]
            exact Finset.sum_congr rfl fun A hA => by rw [hG' A (hm A hA), ofReal_norm]
        _ ≤ ENNReal.ofReal C := ENNReal.ofReal_le_ofReal (hC P hm fun A hA B hB hAB => hd hA hB hAB))
    exact ⟨g, hg, fun A hA => by rw [← hG' A hA]; exact hgG A hA⟩
  · intro h Ω _ μ _ G hac hvar
    have : IsFiniteMeasure G.variation := ⟨lt_top_iff_ne_top.mpr hvar⟩
    have hac' : G.variation ≪ μ := by
      refine Measure.AbsolutelyContinuous.mk fun s hs h0 => ?_
      rw [VectorMeasure.variation_apply_eq_zero hs]
      intro t hts ht
      refine hac ?_
      rw [Measure.toENNRealVectorMeasure_apply_measurable ht]
      exact measure_mono_null hts h0
    refine h Ω μ G (fun A hA hd => G.hasSum_of_disjoint_iUnion hA fun m n hmn => hd m n hmn) ?_ ?_
    · intro ε hε
      obtain ⟨δ, hδ, h1⟩ := exists_pos_setLIntegral_lt_of_measure_lt (μ := μ) (f := G.variation.rnDeriv μ)
        (Measure.lintegral_rnDeriv_lt_top _ _).ne (ENNReal.ofReal_pos.mpr hε).ne'
      have htop : min δ 1 ≠ ∞ := (min_lt_of_right_lt ENNReal.one_lt_top).ne
      refine ⟨(min δ 1).toReal, ENNReal.toReal_pos (lt_min hδ one_pos).ne' htop, fun A hA hlt => ?_⟩
      have h2 : μ A < δ := by
        have h3 := (ENNReal.lt_ofReal_iff_toReal_lt (measure_ne_top μ A)).mpr hlt
        rw [ENNReal.ofReal_toReal htop] at h3
        exact h3.trans_le (min_le_left _ _)
      have h3 := h1 A h2
      rw [Measure.setLIntegral_rnDeriv hac'] at h3
      have h4 := (G.eNorm_measure_le_variation A).trans_lt h3
      rw [← ofReal_norm] at h4
      exact (ENNReal.ofReal_lt_ofReal_iff hε).mp h4
    · refine ⟨(G.variation univ).toReal, fun P hP hd => ?_⟩
      have h1 := G.le_variation (P := P) MeasurableSet.univ (fun t _ => subset_univ t)
        (fun A hA B hB hAB => hd A hA B hB hAB)
      have h2 := ENNReal.toReal_mono hvar h1
      rw [ENNReal.toReal_sum fun A _ => by finiteness] at h2
      simpa using h2

/-- the classical Radon-Nikodym theorem: `ℝ` has the RNP -/
theorem RNP_real : RNP.{0, v} ℝ := by
  intro Ω _ μ _ G hac _
  have h : G ≪ᵥ μ.toENNRealVectorMeasure := hac
  refine ⟨SignedMeasure.rnDeriv G μ, SignedMeasure.integrable_rnDeriv G μ, fun A hA => ?_⟩
  have h1 := (SignedMeasure.absolutelyContinuous_iff_withDensityᵥ_rnDeriv_eq G μ).mp h
  rw [← withDensityᵥ_apply (SignedMeasure.integrable_rnDeriv G μ) hA, h1]

/-- `ℓ_∞` does not have the RNP -/
theorem not_RNP_linfty : ¬ RNP.{0, 0} (lp (fun _ : ℕ => ℝ) ∞) := by
  classical
  let e : ℕ → lp (fun _ : ℕ => ℝ) ∞ := fun n => lp.single ∞ n (1 : ℝ)
  have he : ∀ n k, (e n : ℕ → ℝ) k = if k = n then 1 else 0 := by
    intro n k
    simp only [e, lp.single_apply]
    by_cases h : k = n
    · subst h; simp
    · simp [h]
  let A : Set (lp (fun _ : ℕ => ℝ) ∞) :=
    {x | (∀ k, |(x : ℕ → ℝ) k| ≤ 1) ∧ ∃ n, ∀ k ≥ n, (x : ℕ → ℝ) k = 0}
  have hen : ∀ n, 1 ≤ ‖e n‖ := by
    intro n
    have h1 := lp.norm_apply_le_norm (by simp : (∞ : ℝ≥0∞) ≠ 0) (e n) n
    rw [he n n] at h1
    simpa using h1
  refine not_RNP_of_bush (A := A) (ε := 1) (C := 1) ⟨0, fun k => by simp, 0, fun k _ => by simp⟩ one_pos ?_ ?_
  · rintro x ⟨hx, _⟩
    exact lp.norm_le_of_forall_le zero_le_one fun k => by simpa using hx k
  · rintro x ⟨hx, n, hn⟩
    have key : ∀ s : ℝ, |s| = 1 → x + s • e n ∈ {y | y ∈ A ∧ 1 ≤ ‖y - x‖} := by
      intro s hs
      refine ⟨⟨fun k => ?_, n + 1, fun k hk => ?_⟩, ?_⟩
      · rw [lp.coeFn_add, Pi.add_apply, lp.coeFn_smul, Pi.smul_apply, he]
        by_cases h : k = n
        · subst h; rw [hn k le_rfl]; simp [hs]
        · simpa [h] using hx k
      · rw [lp.coeFn_add, Pi.add_apply, lp.coeFn_smul, Pi.smul_apply, he, hn k (by omega)]
        simp [show k ≠ n by omega]
      · rw [add_sub_cancel_left, norm_smul, Real.norm_eq_abs, hs, one_mul]
        exact hen n
    refine subset_closure ?_
    have h1 := convex_convexHull ℝ {y | y ∈ A ∧ 1 ≤ ‖y - x‖}
      (subset_convexHull ℝ _ (key 1 (by simp))) (subset_convexHull ℝ _ (key (-1) (by simp)))
      (by norm_num : (0 : ℝ) ≤ 1 / 2) (by norm_num : (0 : ℝ) ≤ 1 / 2) (by norm_num)
    have h2 : (1 / 2 : ℝ) • (x + (1 : ℝ) • e n) + (1 / 2 : ℝ) • (x + (-1 : ℝ) • e n) = x := by module
    rwa [h2] at h1

variable {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X]

/-- the RNP passes to closed subspaces -/
theorem RNP.subspace [CompleteSpace X] (h : RNP.{u, v} X) (Y : Submodule ℝ X) (hY : IsClosed (Y : Set X)) :
    RNP.{u, v} Y := by
  classical
  intro Ω _ μ _ G hac hvar
  have hc : CompleteSpace Y := hY.completeSpace_coe
  let G' : VectorMeasure Ω X := G.mapRange Y.subtype.toAddMonoidHom continuous_subtype_val
  have hG' : ∀ A, G' A = (G A : X) := fun A => VectorMeasure.mapRange_apply G continuous_subtype_val
  obtain ⟨g, hg, hgG⟩ := h Ω μ G' (fun A hA => by rw [hG', hac hA]; rfl) (by
    refine ne_top_of_le_ne_top hvar ?_
    refine VectorMeasure.variation_le_of_forall_eNorm_le (fun A _ => ?_) univ
    rw [hG']
    exact G.eNorm_measure_le_variation A)
  -- the values of `g` belong to `Y`
  have hgY : ∀ᵐ ω ∂μ, g ω ∈ Y := by
    have hq : Integrable (fun ω => Y.mkQL (g ω)) μ := Y.mkQL.integrable_comp hg
    have h1 := hq.ae_eq_zero_of_forall_setIntegral_eq_zero fun A hA _ => by
      rw [Y.mkQL.integral_comp_comm hg.integrableOn, ← hgG A hA, hG']
      exact (Submodule.Quotient.mk_eq_zero Y).mpr (G A).2
    filter_upwards [h1] with ω hω
    exact (Submodule.Quotient.mk_eq_zero Y).mp hω
  let g' : Ω → Y := fun ω => if hω : g ω ∈ Y then ⟨g ω, hω⟩ else 0
  have hg' : (fun ω => (g' ω : X)) =ᵐ[μ] g := by
    filter_upwards [hgY] with ω hω
    simp [g', hω]
  have hgi : Integrable g' μ := by
    refine ⟨(Topology.IsEmbedding.subtypeVal.aestronglyMeasurable_comp_iff).mp
      (hg.aestronglyMeasurable.congr hg'.symm), ?_⟩
    exact ((hasFiniteIntegral_congr hg').mpr hg.2 : HasFiniteIntegral (fun ω => (g' ω : X)) μ)
  refine ⟨g', hgi, fun A hA => Subtype.ext ?_⟩
  have h1 := Y.subtypeL.integral_comp_comm (hgi.integrableOn (s := A))
  rw [← hG', hgG A hA]
  exact (setIntegral_congr_ae hA (hg'.mono fun ω h _ => h)).symm.trans h1

/-- Theorem 1 as an equivalence -/
theorem theorem1_iff [CompleteSpace X] : RNP.{u, v} X ↔
    ∀ Y : Submodule ℝ X, IsClosed (Y : Set X) → Nonempty (SchauderBasis ℝ Y) → RNP.{u, v} Y :=
  ⟨fun h Y hY _ => h.subspace Y hY, theorem1_first⟩

/-- the RNP of a Banach space does not depend on the universe of the measure spaces -/
theorem RNP_universe [CompleteSpace X] : RNP.{u, v} X ↔ RNP.{u, w} X :=
  ⟨fun h => theorem1_first fun Y hY _ => h.subspace Y hY, fun h => theorem1_first fun Y hY _ => h.subspace Y hY⟩

/-- **Theorem 2**, with the definition of the RNP by vector measures: a Banach space without the CPCP has a closed
subspace that fails the PCP and the RNP and has a Schauder basis with constant at most `58`. -/
theorem theorem2_RNP [CompleteSpace X] (hX : ¬ CPCP X) :
    ∃ (Y : Submodule ℝ X) (b : SchauderBasis ℝ Y),
      IsClosed (Y : Set X) ∧ (∀ n, ‖b.proj n‖ ≤ 58) ∧ ¬ PCP Y ∧ ¬ RNP.{u, v} Y := by
  obtain ⟨Y, b, hY, hb, hP, hS⟩ := theorem2_unconditional hX
  exact ⟨Y, b, hY, hb, hP, fun h => hS h.down.smallSlices⟩

end P003

#print axioms P003.RNP_iff
#print axioms P003.RNP_real
#print axioms P003.not_RNP_linfty
#print axioms P003.RNP.subspace
#print axioms P003.theorem1_iff
#print axioms P003.RNP_universe
#print axioms P003.theorem2_RNP
