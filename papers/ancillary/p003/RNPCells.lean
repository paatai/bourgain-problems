import Mathlib
import RNPMart

/-!
Lemma 8 of the paper and the inequality after it, for vector measures instead of operators on `L₁`.
A vector measure without density gives a family of cells: the sets of averages of the measure over the
measurable subsets of a set of positive measure. No cell is small, and every cell can be pushed into every
half space that it meets.
-/

set_option autoImplicit false

open MeasureTheory Set Filter Topology
open scoped ENNReal

namespace P003

universe u v

variable {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X]

/-- the properties of the family of cells that are used in the construction -/
structure Cells (𝒞 : Set (Set X)) (κ : ℝ) : Prop where
  ne : 𝒞.Nonempty
  pos : 0 < κ
  nonempty : ∀ C ∈ 𝒞, C.Nonempty
  convex : ∀ C ∈ 𝒞, Convex ℝ C
  ball : ∀ C ∈ 𝒞, ∀ x ∈ C, ‖x‖ ≤ 1
  sep : ∀ C ∈ 𝒞, ∃ x ∈ C, ∃ y ∈ C, κ < ‖x - y‖
  push : ∀ C ∈ 𝒞, ∀ (f : StrongDual ℝ X) (β : ℝ), (∃ x ∈ C, β < f x) → ∃ C' ∈ 𝒞, C' ⊆ C ∧ ∀ y ∈ C', β ≤ f y

section
variable {Ω : Type v} [MeasurableSpace Ω]

omit [NormedSpace ℝ X] in
/-- partition into countably many pieces, for vector measures -/
lemma vm_norm_le_of_partition {S : Type*} [Countable S] (H : VectorMeasure Ω X) (ν : Measure Ω)
    [IsFiniteMeasure ν] (π : Ω → S) (hπ : ∀ s, MeasurableSet (π ⁻¹' {s})) {ρ : ℝ} {A : Set Ω}
    (hA : MeasurableSet A) (h : ∀ s, ‖H (A ∩ π ⁻¹' {s})‖ ≤ ρ * ν.real (A ∩ π ⁻¹' {s})) :
    ‖H A‖ ≤ ρ * ν.real A := by
  have hU : A = ⋃ s, A ∩ π ⁻¹' {s} := by ext ω; simp
  have hd : Pairwise (Function.onFun Disjoint fun s => A ∩ π ⁻¹' {s}) := by
    intro s t hst
    refine Set.disjoint_left.mpr fun ω h1 h2 => hst ?_
    exact h1.2.symm.trans h2.2
  have h1 := H.hasSum_of_disjoint_iUnion (fun s => hA.inter (hπ s)) hd
  have h2 := hasSum_integral_iUnion (μ := ν) (f := fun _ => (1 : ℝ)) (fun s => hA.inter (hπ s)) hd
    (integrable_const _).integrableOn
  rw [← hU] at h1 h2
  simp only [setIntegral_const, smul_eq_mul, mul_one] at h2
  rw [← h1.tsum_eq]
  exact tsum_of_norm_bounded (h2.mul_left ρ) h

/-- on the set `A` the measure `G` is close to a multiple of its variation -/
def Flat (G : VectorMeasure Ω X) (κ : ℝ) (A : Set Ω) : Prop :=
  MeasurableSet A ∧ ∃ x : X, ‖x‖ ≤ 1 ∧ ∀ B ⊆ A, MeasurableSet B →
    ‖G B - G.variation.real B • x‖ ≤ κ * G.variation.real B

lemma flat_empty (G : VectorMeasure Ω X) (κ : ℝ) : Flat G κ ∅ := by
  refine ⟨MeasurableSet.empty, 0, by simp, fun B hB _ => ?_⟩
  rw [subset_empty_iff.mp hB]
  simp

/-- a countable cover by flat sets gives an approximate density -/
lemma approx_density [CompleteSpace X] (G : VectorMeasure Ω X) [IsFiniteMeasure G.variation] {κ : ℝ}
    (h : ∃ D ⊆ {A | Flat G κ A}, D.Countable ∧ G.variation (⋃₀ D)ᶜ = 0) :
    ∃ g : Ω → X, StronglyMeasurable g ∧ (∀ ω, ‖g ω‖ ≤ 1) ∧
      ∀ B, MeasurableSet B → ‖G B - ∫ ω in B, g ω ∂G.variation‖ ≤ κ * G.variation.real B := by
  classical
  obtain ⟨D, hD, hDc, h0⟩ := h
  obtain ⟨A, hA⟩ := (hDc.insert ∅).exists_eq_range (insert_nonempty _ _)
  have hAf : ∀ i, Flat G κ (A i) := by
    intro i
    have : A i ∈ insert ∅ D := by rw [hA]; exact mem_range_self i
    rcases this with h | h
    · rw [h]; exact flat_empty G κ
    · exact hD h
  have hUA : ⋃ i, A i = ⋃₀ D := by
    rw [← sUnion_range, ← hA, sUnion_insert, empty_union]
  choose hAm x hx1 hx using hAf
  let π : Ω → Option ℕ := fun ω => if h : ∃ i, ω ∈ A i then some (Nat.find h) else none
  have hπs : ∀ i, π ⁻¹' {some i} = A i \ ⋃ j < i, A j := by
    intro i
    ext ω
    simp only [π, mem_preimage, mem_singleton_iff, Set.mem_sdiff, mem_iUnion, exists_prop, not_exists, not_and]
    split_ifs with h
    · rw [Option.some.injEq, Nat.find_eq_iff]
    · simp only [false_iff, not_and]
      exact fun h' => absurd ⟨i, h'⟩ h
  have hπn : π ⁻¹' {none} = (⋃ i, A i)ᶜ := by
    ext ω
    simp only [π, mem_preimage, mem_singleton_iff, mem_compl_iff, mem_iUnion]
    split_ifs with h <;> simp [h]
  have hπm : ∀ s, MeasurableSet (π ⁻¹' {s}) := by
    rintro (_ | i)
    · rw [hπn]; exact (MeasurableSet.iUnion hAm).compl
    · rw [hπs]
      exact (hAm i).diff (MeasurableSet.iUnion fun j => MeasurableSet.iUnion fun _ => hAm j)
  let x' : Option ℕ → X := fun o => o.elim 0 x
  have hg : StronglyMeasurable fun ω => x' (π ω) := by
    let _ : MeasurableSpace (Option ℕ) := ⊤
    have h1 : Measurable π := measurable_to_countable' fun s => hπm s
    exact (StronglyMeasurable.of_discrete (f := x')).comp_measurable h1
  have hg1 : ∀ ω, ‖x' (π ω)‖ ≤ 1 := by
    intro ω
    rcases h : π ω with _ | i
    · simp [x']
    · exact hx1 i
  have hgi : Integrable (fun ω => x' (π ω)) G.variation :=
    Integrable.of_bound hg.aestronglyMeasurable 1 (ae_of_all _ hg1)
  refine ⟨fun ω => x' (π ω), hg, hg1, fun B hB => ?_⟩
  have h1 := vm_norm_le_of_partition (G - G.variation.withDensityᵥ fun ω => x' (π ω)) G.variation π hπm hB
    (ρ := κ) (by
      intro s
      have hBs := hB.inter (hπm s)
      rw [sub_apply, withDensityᵥ_apply hgi hBs]
      have h2 : ∫ ω in B ∩ π ⁻¹' {s}, x' (π ω) ∂G.variation =
          G.variation.real (B ∩ π ⁻¹' {s}) • x' s := by
        rw [← setIntegral_const]
        refine setIntegral_congr_fun hBs fun ω hω => ?_
        have : π ω = s := hω.2
        simp only [this]
      rw [h2]
      rcases s with _ | i
      · have h3 : G.variation (B ∩ π ⁻¹' {none}) = 0 := by
          refine measure_mono_null inter_subset_right ?_
          rw [hπn, hUA]; exact h0
        have h4 := (VectorMeasure.variation_apply_eq_zero hBs).mp h3 _ subset_rfl hBs
        rw [h4]
        simp [x', measureReal_def, h3]
      · refine hx i _ ?_ hBs
        rw [hπs]
        exact inter_subset_right.trans sdiff_subset)
  rwa [sub_apply, withDensityᵥ_apply hgi hB] at h1

/-- approximate densities for all errors give a density with respect to the variation -/
lemma density_of_approx [CompleteSpace X] (G : VectorMeasure Ω X) [IsFiniteMeasure G.variation]
    (h : ∀ k : ℕ, ∃ g : Ω → X, StronglyMeasurable g ∧ (∀ ω, ‖g ω‖ ≤ 1) ∧
      ∀ B, MeasurableSet B → ‖G B - ∫ ω in B, g ω ∂G.variation‖ ≤ (1 / 2 : ℝ) ^ k * G.variation.real B) :
    ∃ g : Ω → X, Integrable g G.variation ∧ ∀ B, MeasurableSet B → G B = ∫ ω in B, g ω ∂G.variation := by
  choose g hg hg1 hgG using h
  have hgi : ∀ k, Integrable (g k) G.variation := fun k =>
    Integrable.of_bound (hg k).aestronglyMeasurable 1 (ae_of_all _ (hg1 k))
  let F : ℕ → Ω →₁[G.variation] X := fun k => (hgi k).toL1 (g k)
  have hd : ∀ k, dist (F k) (F k.succ) ≤ (2 * G.variation.real univ) * (1 / 2 : ℝ) ^ k := by
    intro k
    have h1 : dist (F k) (F k.succ) = ∫ ω, ‖g k ω - g k.succ ω‖ ∂G.variation := by
      rw [dist_eq_norm, ← Integrable.toL1_sub, L1.norm_of_fun_eq_integral_norm]
      rfl
    have h2 := lintegral_enorm_le le_rfl (μ := G.variation) ((hg k).sub (hg k.succ))
      ((hgi k).sub (hgi k.succ)) (ENNReal.ofReal (2 * (1 / 2 : ℝ) ^ k) • G.variation) (by
        intro B hB
        rw [smul_apply, smul_eq_mul, ← ofReal_norm, ← ENNReal.ofReal_toReal (measure_ne_top G.variation B),
          ← ENNReal.ofReal_mul (by positivity)]
        refine ENNReal.ofReal_le_ofReal ?_
        change ‖∫ ω in B, (g k ω - g k.succ ω) ∂G.variation‖ ≤ 2 * (1 / 2 : ℝ) ^ k * G.variation.real B
        rw [integral_sub (hgi k).integrableOn (hgi k.succ).integrableOn]
        have h3 := hgG k B hB
        have h4 := hgG k.succ B hB
        have h5 : (1 / 2 : ℝ) ^ k.succ ≤ (1 / 2 : ℝ) ^ k :=
          pow_le_pow_of_le_one (by norm_num) (by norm_num) (Nat.le_succ k)
        have h6 : 0 ≤ G.variation.real B := measureReal_nonneg
        calc _ = ‖(G B - ∫ ω in B, g k.succ ω ∂G.variation) - (G B - ∫ ω in B, g k ω ∂G.variation)‖ := by
              congr 1; abel
          _ ≤ (1 / 2 : ℝ) ^ k.succ * G.variation.real B + (1 / 2 : ℝ) ^ k * G.variation.real B :=
              (norm_sub_le _ _).trans (add_le_add h4 h3)
          _ ≤ (1 / 2 : ℝ) ^ k * G.variation.real B + (1 / 2 : ℝ) ^ k * G.variation.real B := by gcongr
          _ = _ := by ring)
    have h3 : ∫⁻ ω, ‖(g k - g k.succ) ω‖ₑ ∂G.variation =
        ENNReal.ofReal (∫ ω, ‖g k ω - g k.succ ω‖ ∂G.variation) :=
      (ofReal_integral_norm_eq_lintegral_eNorm ((hgi k).sub (hgi k.succ))).symm
    rw [h3, smul_apply, smul_eq_mul, ← ENNReal.ofReal_toReal (measure_ne_top G.variation univ),
      ← ENNReal.ofReal_mul (by positivity), ENNReal.ofReal_le_ofReal_iff (by positivity)] at h2
    rw [h1]
    calc _ ≤ _ := h2
      _ = _ := by rw [measureReal_def]; ring
  obtain ⟨F0, hF0⟩ := cauchySeq_tendsto_of_complete (cauchySeq_of_dist_le_of_summable _ hd
    ((summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_left _))
  refine ⟨F0, L1.integrable_coeFn F0, fun B hB => ?_⟩
  have h1 := ((continuous_setIntegral (μ := G.variation) (E := X) B).tendsto F0).comp hF0
  have h2 : ∀ k, ∫ ω in B, F k ω ∂G.variation = ∫ ω in B, g k ω ∂G.variation := fun k =>
    integral_congr_ae (ae_restrict_of_ae ((hgi k).coeFn_toL1))
  have h3 : Tendsto (fun k => ∫ ω in B, g k ω ∂G.variation) atTop (𝓝 (G B)) := by
    rw [tendsto_iff_norm_sub_tendsto_zero]
    refine squeeze_zero (fun _ => norm_nonneg _) (fun k => ?_)
      (((tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0 : ℝ) ≤ 1 / 2) (by norm_num)).mul_const
        (G.variation.real B)).trans_eq (by rw [zero_mul]))
    rw [norm_sub_rev]
    exact hgG k B hB
  refine tendsto_nhds_unique h3 (h1.congr fun k => ?_)
  exact h2 k

/-- the averages of `G` over subsets of `A` -/
def avg (G : VectorMeasure Ω X) (A : Set Ω) : Set X :=
  {z | ∃ B ⊆ A, MeasurableSet B ∧ G.variation.real B ≠ 0 ∧ (G.variation.real B)⁻¹ • G B = z}

lemma avg_ball (G : VectorMeasure Ω X) [IsFiniteMeasure G.variation] (A : Set Ω) :
    ∀ z ∈ avg G A, ‖z‖ ≤ 1 := by
  rintro _ ⟨B, _, hB, h0, rfl⟩
  have h1 : 0 < G.variation.real B := lt_of_le_of_ne measureReal_nonneg (Ne.symm h0)
  have h2 : ‖G B‖ ≤ G.variation.real B := G.norm_measure_le_variation
  rw [norm_smul, norm_inv, Real.norm_eq_abs, abs_of_pos h1, inv_mul_le_iff₀ h1, mul_one]
  exact h2

/-- **Cells.** A space without the RNP has a family of cells. -/
theorem exists_cells [CompleteSpace X] (hX : ¬ RNP.{u, v} X) : ∃ (𝒞 : Set (Set X)) (κ : ℝ), Cells 𝒞 κ := by
  unfold RNP at hX
  push Not at hX
  obtain ⟨Ω, _, μ, _, G, hGμ, hGv, hno⟩ := hX
  have hfin : IsFiniteMeasure G.variation := ⟨lt_top_iff_ne_top.mpr hGv⟩
  have hac : G.variation ≪ μ := by
    refine Measure.AbsolutelyContinuous.mk fun s hs h0 => ?_
    refine (VectorMeasure.variation_apply_eq_zero hs).mpr fun t hts ht => hGμ ?_
    rw [Measure.toENNRealVectorMeasure_apply_measurable ht]
    exact measure_mono_null hts h0
  -- no density with respect to the variation
  have hno' : ¬ ∃ g : Ω → X, Integrable g G.variation ∧
      ∀ B, MeasurableSet B → G B = ∫ ω in B, g ω ∂G.variation := by
    rintro ⟨g, hg, hgB⟩
    obtain ⟨A, hA, hne⟩ := hno (fun ω => (G.variation.rnDeriv μ ω).toReal • g ω)
      ((integrable_rnDeriv_smul_iff hac).mpr hg)
    exact hne (by rw [setIntegral_rnDeriv_smul hac hA]; exact hgB A hA)
  -- a set without flat subsets
  have hB0 : ∃ (κ : ℝ) (B₀ : Set Ω), 0 < κ ∧ MeasurableSet B₀ ∧ G.variation.real B₀ ≠ 0 ∧
      ∀ A ⊆ B₀, G.variation.real A ≠ 0 → ¬ Flat G κ A := by
    by_contra hcon
    push Not at hcon
    refine hno' (density_of_approx G fun k => ?_)
    refine approx_density G ?_
    obtain ⟨D, hD, hDc, hDa⟩ := Measure.exists_ae_subset_biUnion_countable G.variation
      (C := {A | Flat G ((1 / 2 : ℝ) ^ k) A}) fun s hs => hs.1
    refine ⟨D, hD, hDc, ?_⟩
    by_contra h0
    have hm : MeasurableSet (⋃₀ D)ᶜ := (MeasurableSet.sUnion hDc fun t ht => (hD ht).1).compl
    obtain ⟨A, hA, hA0, hAf⟩ := hcon ((1 / 2 : ℝ) ^ k) (⋃₀ D)ᶜ (by positivity) hm (by
      rw [measureReal_def, Ne, ENNReal.toReal_eq_zero_iff]
      exact not_or.mpr ⟨h0, measure_ne_top _ _⟩)
    refine hA0 ?_
    rw [measureReal_def, ENNReal.toReal_eq_zero_iff]
    left
    have h1 : G.variation (A \ ⋃₀ D) = 0 := ae_subset.mp (hDa A hAf)
    refine measure_mono_null (fun ω hω => ?_) h1
    exact ⟨hω, hA hω⟩
  obtain ⟨κ, B₀, hκ, hB₀, hB₀0, hflat⟩ := hB0
  have hsep : ∀ A ⊆ B₀, MeasurableSet A → G.variation.real A ≠ 0 →
      ∃ x ∈ avg G A, ∃ y ∈ avg G A, κ < ‖x - y‖ := by
    intro A hA hAm hA0
    have h1 := hflat A hA hA0
    have h2 : (G.variation.real A)⁻¹ • G A ∈ avg G A := ⟨A, subset_rfl, hAm, hA0, rfl⟩
    unfold Flat at h1
    push Not at h1
    obtain ⟨B, hBA, hB, h3⟩ := h1 hAm _ (avg_ball G A _ h2)
    have h4 : G.variation.real B ≠ 0 := by
      intro h0
      have h5 : ‖G B‖ ≤ G.variation.real B := G.norm_measure_le_variation
      rw [h0] at h3 h5
      rw [norm_le_zero_iff.mp h5] at h3
      simp at h3
    refine ⟨_, ⟨B, hBA, hB, h4, rfl⟩, _, h2, ?_⟩
    have h5 : 0 < G.variation.real B := lt_of_le_of_ne measureReal_nonneg (Ne.symm h4)
    have h6 : G B - G.variation.real B • (G.variation.real A)⁻¹ • G A =
        G.variation.real B • ((G.variation.real B)⁻¹ • G B - (G.variation.real A)⁻¹ • G A) := by
      rw [smul_sub, smul_inv_smul₀ h4]
    rw [h6, norm_smul, Real.norm_eq_abs, abs_of_pos h5, mul_comm κ] at h3
    exact lt_of_mul_lt_mul_left h3 h5.le
  refine ⟨{C | ∃ A ⊆ B₀, MeasurableSet A ∧ G.variation.real A ≠ 0 ∧ C = convexHull ℝ (avg G A)}, κ,
    ⟨_, B₀, subset_rfl, hB₀, hB₀0, rfl⟩, hκ, ?_, ?_, ?_, ?_, ?_⟩
  · rintro _ ⟨A, hA, hAm, hA0, rfl⟩
    exact ⟨_, subset_convexHull ℝ _ ⟨A, subset_rfl, hAm, hA0, rfl⟩⟩
  · rintro _ ⟨A, hA, hAm, hA0, rfl⟩
    exact convex_convexHull ℝ _
  · rintro _ ⟨A, hA, hAm, hA0, rfl⟩ x hx
    have h1 : convexHull ℝ (avg G A) ⊆ Metric.closedBall 0 1 :=
      convexHull_min (fun z hz => mem_closedBall_zero_iff.mpr (avg_ball G A z hz)) (convex_closedBall _ _)
    exact mem_closedBall_zero_iff.mp (h1 hx)
  · rintro _ ⟨A, hA, hAm, hA0, rfl⟩
    obtain ⟨x, hx, y, hy, h⟩ := hsep A hA hAm hA0
    exact ⟨x, subset_convexHull ℝ _ hx, y, subset_convexHull ℝ _ hy, h⟩
  · rintro _ ⟨A, hA, hAm, hA0, rfl⟩ f β ⟨x, hx, hxβ⟩
    have h1 : ∃ z ∈ avg G A, β < f z := by
      by_contra hcon
      push Not at hcon
      have h2 : convexHull ℝ (avg G A) ⊆ {z | f z ≤ β} :=
        convexHull_min hcon (convex_halfSpace_le f.toLinearMap.isLinear β)
      exact absurd (h2 hx) (not_le.mpr hxβ)
    obtain ⟨_, ⟨B, hBA, hB, hB0, rfl⟩, hBβ⟩ := h1
    let s : SignedMeasure Ω := β • G.variation.toSignedMeasure -
      G.mapRange f.toLinearMap.toAddMonoidHom f.continuous
    have hs : ∀ E, MeasurableSet E → s E = β * G.variation.real E - f (G E) := by
      intro E hE
      simp only [s, sub_apply, smul_apply, Measure.toSignedMeasure_apply_measurable hE, smul_eq_mul]
      rfl
    have hBp : 0 < G.variation.real B := lt_of_le_of_ne measureReal_nonneg (Ne.symm hB0)
    have hsB : s B < 0 := by
      rw [hs B hB]
      rw [map_smul, smul_eq_mul, ← div_eq_inv_mul, lt_div_iff₀ hBp] at hBβ
      linarith
    obtain ⟨j, hj, hjB, hj1, hj2⟩ := SignedMeasure.exists_subset_restrict_nonpos hsB
    have hj0 : G.variation.real j ≠ 0 := by
      intro h0
      have h5 : ‖G j‖ ≤ G.variation.real j := G.norm_measure_le_variation
      rw [h0] at h5
      rw [hs j hj, h0, norm_le_zero_iff.mp h5] at hj2
      simp at hj2
    refine ⟨_, ⟨j, hjB.trans (hBA.trans hA), hj, hj0, rfl⟩, ?_, ?_⟩
    · refine convexHull_mono ?_
      rintro _ ⟨E, hE, h⟩
      exact ⟨E, hE.trans (hjB.trans hBA), h⟩
    · have h2 : convexHull ℝ (avg G j) ⊆ {z | β ≤ f z} := by
        refine convexHull_min ?_ (convex_halfSpace_ge f.toLinearMap.isLinear β)
        rintro _ ⟨E, hE, hEm, hE0, rfl⟩
        have hEp : 0 < G.variation.real E := lt_of_le_of_ne measureReal_nonneg (Ne.symm hE0)
        have h3 := VectorMeasure.subset_le_of_restrict_le_restrict _ _ hj hj1 hE
        rw [hs E hEm] at h3
        simp only [FunLike.coe_zero, Pi.zero_apply] at h3
        change β ≤ f ((G.variation.real E)⁻¹ • G E)
        rw [map_smul, smul_eq_mul, ← div_eq_inv_mul, le_div_iff₀ hEp]
        linarith
      exact fun y hy => h2 hy

end

end P003

#print axioms P003.exists_cells
