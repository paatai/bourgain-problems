import Mathlib
import RNPCaseB
import RNPBush
import RNPCells
import Final3

/-!
# Theorem 1 of the paper, for real scalars

* `theorem1_basic`: if a real Banach space `X` fails the Radon-Nikodym property, then there is a basic sequence in
  `X` with constant at most `58` whose closed linear span fails the Radon-Nikodym property.
* `theorem1`: the same with the Schauder bases of Mathlib.
* `theorem1_first`: if every closed subspace of `X` with a Schauder basis has the Radon-Nikodym property, then `X`
  has it.

The definition of the Radon-Nikodym property (`RNP` in `RNPMart.lean`) speaks about all finite measure spaces in a
universe.  This universe is arbitrary, and it may be different in the hypothesis and in the conclusion.  Tests of the
definition are in `Remarks.lean`.
-/

set_option autoImplicit false

open MeasureTheory Set Filter Topology
open scoped ENNReal

namespace P003

universe u v w

/-- The RNP for the measure spaces of an arbitrary universe implies the RNP for the measure spaces in `Type`. -/
lemma RNP.down {Y : Type u} [NormedAddCommGroup Y] [NormedSpace ℝ Y] (h : RNP.{u, w} Y) : RNP.{u, 0} Y := by
  intro Ω _ μ _ G hac hvar
  have hup : Measurable (ULift.up : Ω → ULift.{w} Ω) := measurable_up
  obtain ⟨g, hg, hG⟩ := h (ULift.{w} Ω) (μ.map ULift.up) (G.map ULift.up) (by
      intro s hs
      by_cases hsm : MeasurableSet s
      · rw [Measure.toENNRealVectorMeasure_apply_measurable hsm, Measure.map_apply hup hsm] at hs
        rw [VectorMeasure.map_apply _ hup hsm]
        refine hac ?_
        rw [Measure.toENNRealVectorMeasure_apply_measurable (hup hsm)]
        exact hs
      · exact VectorMeasure.not_measurable _ hsm) (by
      refine ne_top_of_le_ne_top hvar ?_
      refine (VectorMeasure.variation_map_le univ).trans ?_
      rw [Measure.map_apply hup MeasurableSet.univ, preimage_univ])
  refine ⟨fun ω => g (ULift.up ω), hg.comp_measurable hup, fun A hA => ?_⟩
  have hA' : MeasurableSet (ULift.down ⁻¹' A : Set (ULift.{w} Ω)) := measurable_down hA
  have h1 := hG _ hA'
  rw [VectorMeasure.map_apply _ hup hA'] at h1
  have h2 := (MeasurableEquiv.ulift : ULift.{w} Ω ≃ᵐ Ω).symm.measurableEmbedding.setIntegral_map (μ := μ) g
    (ULift.down ⁻¹' A)
  exact h1.trans h2

variable {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X]

/-- Theorem 1 for spaces with the convex point of continuity property -/
theorem theorem1_of_cpcp [CompleteSpace X] (hX : ¬ RNP.{u, v} X) (hc : CPCP X) :
    ∃ e : ℕ → X, IsBasic 58 e ∧ ¬ RNP.{u, 0} (Submodule.span ℝ (range e)).topologicalClosure := by
  obtain ⟨𝒞, κ, h⟩ := exists_cells hX
  obtain ⟨T⟩ := exists_tree h hc
  by_cases hA : ∀ u, T.L1C u
  · exact T.caseA hA
  · push Not at hA
    exact T.caseB hA

/-- Theorem 1 for spaces without the convex point of continuity property; this is contained in Theorem 2 -/
theorem theorem1_of_not_cpcp [CompleteSpace X] (hc : ¬ CPCP X) :
    ∃ e : ℕ → X, IsBasic 58 e ∧ ¬ RNP.{u, 0} (Submodule.span ℝ (range e)).topologicalClosure := by
  unfold CPCP at hc
  push Not at hc
  obtain ⟨A, hAconv, hAne, hAb, Δ, hΔ, hA⟩ := hc
  obtain ⟨e, he, hP⟩ := main' (P := HasL1n X) id (fun h _ _ _ hD hθ hDκ hD1 => stepC' h hD hθ hDκ hD1)
    (fun _ => hAconv) hAne hAb hΔ hA
  exact ⟨e, he, fun h => hP h.smallSlices.pcp⟩

/-- **Theorem 1 for real scalars**, with the definition of a basic sequence in Section 1.2.  If the Banach space `X`
fails the RNP, then there is a sequence `(e_n)` of nonzero vectors in `X` with
`‖∑_{n<m} a_n e_n‖ ≤ 58 ‖∑_{n<m'} a_n e_n‖` for all `m ≤ m'` and all real `a_n` (this is `IsBasic 58 e`) whose closed
linear span fails the RNP. -/
theorem theorem1_basic [CompleteSpace X] (hX : ¬ RNP.{u, v} X) :
    ∃ e : ℕ → X, IsBasic 58 e ∧ ¬ RNP.{u, w} (Submodule.span ℝ (range e)).topologicalClosure := by
  by_cases hc : CPCP X
  · obtain ⟨e, he, hY⟩ := theorem1_of_cpcp hX hc
    exact ⟨e, he, fun h => hY h.down⟩
  · obtain ⟨e, he, hY⟩ := theorem1_of_not_cpcp hc
    exact ⟨e, he, fun h => hY h.down⟩

/-- **Theorem 1, second sentence, for real scalars.**  If the Banach space `X` fails the RNP, then `X` has a closed
subspace `Y` that fails the RNP and has a Schauder basis with constant at most `58`. -/
theorem theorem1 [CompleteSpace X] (hX : ¬ RNP.{u, v} X) :
    ∃ (Y : Submodule ℝ X) (b : SchauderBasis ℝ Y),
      IsClosed (Y : Set X) ∧ (∀ n, ‖b.proj n‖ ≤ 58) ∧ ¬ RNP.{u, w} Y := by
  obtain ⟨e, he, hY⟩ := theorem1_basic.{u, v, w} hX
  obtain ⟨b, -, hb⟩ := he.exists_schauderBasis
  exact ⟨_, b, Submodule.isClosed_topologicalClosure _, hb, hY⟩

/-- **Theorem 1, first sentence, for real scalars.**  If every closed subspace of the Banach space `X` with a Schauder
basis has the RNP, then `X` has the RNP. -/
theorem theorem1_first [CompleteSpace X]
    (h : ∀ Y : Submodule ℝ X, IsClosed (Y : Set X) → Nonempty (SchauderBasis ℝ Y) → RNP.{u, w} Y) :
    RNP.{u, v} X := by
  by_contra hX
  obtain ⟨Y, b, hY, _, hYn⟩ := theorem1.{u, v, w} hX
  exact hYn (h Y hY ⟨b⟩)

end P003

#print axioms P003.theorem1_basic
#print axioms P003.theorem1
#print axioms P003.theorem1_first
