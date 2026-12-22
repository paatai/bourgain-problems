import Mathlib

/-!
The Radon-Nikodym property (Section 1.2 of the paper) and martingales.

* `RNP`: the definition by vector measures.
* `RNP.cauchy`: in a space with the RNP every bounded approximate martingale is a Cauchy sequence in `L₁`.
  The paper uses the corresponding statement (R2) on almost sure convergence.
-/

set_option autoImplicit false

open MeasureTheory Set Filter Topology
open scoped ENNReal

namespace P003

universe u v w

/-- **Radon-Nikodym property** (Section 1.2): for every finite measure space `(Ω, 𝒜, μ)` and every countably
additive, `μ`-continuous `G : 𝒜 → X` of bounded variation there is a Bochner integrable function `g` with
`G(A) = ∫_A g dμ` for all `A ∈ 𝒜`. -/
def RNP (X : Type u) [NormedAddCommGroup X] [NormedSpace ℝ X] : Prop :=
  ∀ (Ω : Type v) [MeasurableSpace Ω] (μ : Measure Ω) [IsFiniteMeasure μ] (G : VectorMeasure Ω X),
    G ≪ᵥ μ.toENNRealVectorMeasure → G.variation univ ≠ ∞ →
    ∃ g : Ω → X, Integrable g μ ∧ ∀ A, MeasurableSet A → G A = ∫ ω in A, g ω ∂μ

section aux
variable {Ω : Type*} {Y : Type*} [NormedAddCommGroup Y] [NormedSpace ℝ Y]

/-- if `‖∫_A h‖ ≤ ν(A)` for all `A` in a σ-algebra for which `h` is measurable, then `∫ ‖h‖ ≤ ν(Ω)` -/
lemma lintegral_enorm_le [CompleteSpace Y] {m m0 : MeasurableSpace Ω} (hm : m ≤ m0)
    {μ : Measure Ω} [IsFiniteMeasure μ] {h : Ω → Y} (hh : StronglyMeasurable[m] h)
    (hi : Integrable h μ) (ν : Measure Ω)
    (H : ∀ A, MeasurableSet[m] A → ‖∫ ω in A, h ω ∂μ‖ₑ ≤ ν A) :
    ∫⁻ ω, ‖h ω‖ₑ ∂μ ≤ ν univ := by
  have h1 : Integrable h (μ.trim hm) := hi.trim hm hh
  have h2 : ((μ.trim hm).withDensityᵥ h).variation ≤ ν.trim hm := by
    refine VectorMeasure.variation_le_of_forall_eNorm_le fun A hA => ?_
    rw [withDensityᵥ_apply h1 hA, ← setIntegral_trim hm hh hA, trim_measurableSet_eq hm hA]
    exact H A hA
  rw [Measure.variation_withDensityᵥ h1] at h2
  have h3 := h2 univ
  rw [withDensity_apply _ MeasurableSet.univ, Measure.restrict_univ, lintegral_trim hm hh.eNorm,
    trim_measurableSet_eq hm MeasurableSet.univ] at h3
  exact h3

/-- partition into countably many pieces -/
lemma norm_setIntegral_le_of_partition {S : Type*} [Countable S] {m0 : MeasurableSpace Ω}
    {P : Measure Ω} [IsFiniteMeasure P] {f : Ω → Y} (hf : Integrable f P) (π : Ω → S)
    (hπ : ∀ s, MeasurableSet (π ⁻¹' {s})) {A : Set Ω} (hA : MeasurableSet A) {ρ : ℝ}
    (h : ∀ s, ‖∫ ω in A ∩ π ⁻¹' {s}, f ω ∂P‖ ≤ ρ * P.real (A ∩ π ⁻¹' {s})) :
    ‖∫ ω in A, f ω ∂P‖ ≤ ρ * P.real A := by
  have hU : A = ⋃ s, A ∩ π ⁻¹' {s} := by ext ω; simp
  have hd : Pairwise (Function.onFun Disjoint fun s => A ∩ π ⁻¹' {s}) := by
    intro s t hst
    refine Set.disjoint_left.mpr fun ω h1 h2 => hst ?_
    exact h1.2.symm.trans h2.2
  have h1 := hasSum_integral_iUnion (μ := P) (f := f) (fun s => hA.inter (hπ s)) hd hf.integrableOn
  have h2 := hasSum_integral_iUnion (μ := P) (f := fun _ => (1 : ℝ)) (fun s => hA.inter (hπ s)) hd
    (integrable_const _).integrableOn
  rw [← hU] at h1 h2
  simp only [setIntegral_const, smul_eq_mul, mul_one] at h2
  rw [← h1.tsum_eq]
  exact tsum_of_norm_bounded (h2.mul_left ρ) h

end aux

section mart
variable {Y : Type u} [NormedAddCommGroup Y] [NormedSpace ℝ Y]

omit [NormedSpace ℝ Y] in
/-- integrable functions can be approximated by functions that are measurable for one of the σ-algebras `ℱ n` -/
lemma exists_approx {Ω : Type v} [m0 : MeasurableSpace Ω] (P : Measure Ω) [IsFiniteMeasure P]
    (ℱ : ℕ → MeasurableSpace Ω) (hmono : Monotone ℱ) (hle : ∀ n, ℱ n ≤ m0)
    (hring : IsSetRing {A : Set Ω | ∃ n, MeasurableSet[ℱ n] A})
    (hgen : m0 = MeasurableSpace.generateFrom {A : Set Ω | ∃ n, MeasurableSet[ℱ n] A})
    {g : Ω → Y} (hg : Integrable g P) :
    ∀ ε > 0, ∃ (k : ℕ) (φ : Ω → Y), StronglyMeasurable[ℱ k] φ ∧ Integrable φ P ∧
      ∫ ω, ‖g ω - φ ω‖ ∂P ≤ ε := by
  refine Integrable.induction (fun g => ∀ ε > 0, ∃ (k : ℕ) (φ : Ω → Y), StronglyMeasurable[ℱ k] φ ∧
    Integrable φ P ∧ ∫ ω, ‖g ω - φ ω‖ ∂P ≤ ε) ?_ ?_ ?_ ?_ hg
  · intro c s hs _ ε hε
    have hD : ∃ D : Set (Set Ω), D.Countable ∧ D ⊆ {A : Set Ω | ∃ n, MeasurableSet[ℱ n] A} ∧
        P (⋃₀ D)ᶜ = 0 :=
      ⟨{univ}, countable_singleton _, by
        rintro _ rfl; exact ⟨0, @MeasurableSet.univ _ (ℱ 0)⟩, by simp⟩
    obtain ⟨t, ⟨k, hk⟩, ht⟩ := exists_measure_symmDiff_lt_of_generateFrom_isSetRing (μ := P) hring hD hgen hs
      (ε := ENNReal.ofReal (ε / (‖c‖ + 1))) (by simp; positivity)
    have hkm := hle k _ hk
    refine ⟨k, t.indicator fun _ => c, stronglyMeasurable_const.indicator hk,
      (integrable_const c).indicator hkm, ?_⟩
    have h1 : ∀ ω, ‖s.indicator (fun _ => c) ω - t.indicator (fun _ => c) ω‖ =
        (symmDiff t s).indicator (fun _ => ‖c‖) ω := by
      intro ω
      by_cases h1 : ω ∈ s <;> by_cases h2 : ω ∈ t <;> simp [h1, h2, Set.mem_symmDiff]
    simp only [h1]
    rw [integral_indicator (hkm.symmDiff hs), setIntegral_const, smul_eq_mul]
    have h2 : P.real (symmDiff t s) ≤ ε / (‖c‖ + 1) :=
      ENNReal.toReal_le_of_le_ofReal (by positivity) ht.le
    calc _ ≤ ε / (‖c‖ + 1) * (‖c‖ + 1) := by gcongr; linarith
      _ = ε := by field_simp
  · intro f f' _ hf hf' h1 h2 ε hε
    obtain ⟨k, φ, a1, a2, a3⟩ := h1 (ε / 2) (half_pos hε)
    obtain ⟨k', φ', b1, b2, b3⟩ := h2 (ε / 2) (half_pos hε)
    refine ⟨max k k', φ + φ', (a1.mono (hmono (le_max_left _ _))).add
      (b1.mono (hmono (le_max_right _ _))), a2.add b2, ?_⟩
    calc ∫ ω, ‖(f + f') ω - (φ + φ') ω‖ ∂P ≤ ∫ ω, (‖f ω - φ ω‖ + ‖f' ω - φ' ω‖) ∂P := by
          refine integral_mono ((hf.add hf').sub (a2.add b2)).norm
            ((hf.sub a2).norm.add (hf'.sub b2).norm) fun ω => ?_
          have : (f + f') ω - (φ + φ') ω = (f ω - φ ω) + (f' ω - φ' ω) := by
            simp only [Pi.add_apply]; abel
          simp only [this]
          exact norm_add_le _ _
      _ = _ := integral_add (hf.sub a2).norm (hf'.sub b2).norm
      _ ≤ ε := by linarith
  · refine isClosed_of_closure_subset fun F hF => ?_
    intro ε hε
    obtain ⟨F', hF', hd⟩ := Metric.mem_closure_iff.mp hF (ε / 2) (half_pos hε)
    obtain ⟨k, φ, a1, a2, a3⟩ := hF' (ε / 2) (half_pos hε)
    refine ⟨k, φ, a1, a2, ?_⟩
    have hFi := L1.integrable_coeFn F
    have hFi' := L1.integrable_coeFn F'
    have h1 : ∫ ω, ‖F ω - F' ω‖ ∂P = dist F F' := by
      rw [dist_eq_norm, L1.norm_eq_integral_norm]
      refine integral_congr_ae ?_
      filter_upwards [Lp.coeFn_sub F F'] with ω hω
      rw [hω]; rfl
    calc ∫ ω, ‖F ω - φ ω‖ ∂P ≤ ∫ ω, (‖F ω - F' ω‖ + ‖F' ω - φ ω‖) ∂P := by
          refine integral_mono (hFi.sub a2).norm ((hFi.sub hFi').norm.add (hFi'.sub a2).norm)
            fun ω => ?_
          have : F ω - φ ω = (F ω - F' ω) + (F' ω - φ ω) := by abel
          simp only [this]
          exact norm_add_le _ _
      _ = _ := integral_add (hFi.sub hFi').norm (hFi'.sub a2).norm
      _ ≤ ε := by rw [h1]; linarith
  · intro f f' hff _ h1 ε hε
    obtain ⟨k, φ, a1, a2, a3⟩ := h1 ε hε
    refine ⟨k, φ, a1, a2, le_trans (le_of_eq ?_) a3⟩
    refine integral_congr_ae ?_
    filter_upwards [hff] with ω hω
    rw [hω]

/-- In a space with the RNP every bounded approximate martingale is a Cauchy sequence in `L₁`. -/
theorem RNP.cauchy [CompleteSpace Y] (hY : RNP.{u, v} Y)
    {Ω : Type v} [m0 : MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (ℱ : ℕ → MeasurableSpace Ω) (hmono : Monotone ℱ) (hle : ∀ n, ℱ n ≤ m0) (hgen : m0 ≤ ⨆ n, ℱ n)
    (M : ℕ → Ω → Y) (hM : ∀ n, StronglyMeasurable[ℱ n] (M n)) {C : ℝ} (hC : ∀ n ω, ‖M n ω‖ ≤ C)
    {ρ : ℕ → ℝ} (hρ0 : ∀ n, 0 ≤ ρ n) (hρ : Summable ρ)
    (hmart : ∀ n A, MeasurableSet[ℱ n] A →
      ‖∫ ω in A, (M (n + 1) ω - M n ω) ∂P‖ ≤ ρ n * P.real A) :
    ∀ ε > 0, ∃ N, ∀ n ≥ N, ∀ m ≥ N, ∫ ω, ‖M n ω - M m ω‖ ∂P ≤ ε := by
  have hΩ : Nonempty Ω := P.nonempty_of_neZero
  have hC0 : 0 ≤ C := (norm_nonneg _).trans (hC 0 hΩ.some)
  have hint : ∀ n, Integrable (M n) P := fun n =>
    Integrable.of_bound ((hM n).mono (hle n)).aestronglyMeasurable C (ae_of_all _ (hC n))
  set r : ℕ → ℝ := fun n => ∑' k, ρ (k + n) with hr
  have hr0 : ∀ n, 0 ≤ r n := fun n => tsum_nonneg fun k => hρ0 _
  let L : Set Ω → Y := fun A => limUnder atTop fun k => ∫ ω in A, M k ω ∂P
  have hlim : ∀ n A, MeasurableSet[ℱ n] A →
      Tendsto (fun k => ∫ ω in A, M k ω ∂P) atTop (𝓝 (L A)) ∧
        ‖∫ ω in A, M n ω ∂P - L A‖ ≤ r n * P.real A := by
    intro n A hA
    have hd : ∀ k, dist (∫ ω in A, M (k + n) ω ∂P) (∫ ω in A, M (k.succ + n) ω ∂P) ≤
        ρ (k + n) * P.real A := by
      intro k
      rw [dist_comm, dist_eq_norm, show k.succ + n = k + n + 1 by omega,
        ← integral_sub (hint _).integrableOn (hint _).integrableOn]
      exact hmart (k + n) A (hmono (by omega) _ hA)
    have hs : Summable fun k => ρ (k + n) * P.real A :=
      ((summable_nat_add_iff n).mpr hρ).mul_right _
    obtain ⟨a, ha⟩ := cauchySeq_tendsto_of_complete (cauchySeq_of_dist_le_of_summable _ hd hs)
    have ha' : Tendsto (fun k => ∫ ω in A, M k ω ∂P) atTop (𝓝 a) :=
      (tendsto_add_atTop_iff_nat n).mp ha
    have hLa : L A = a := ha'.limUnder_eq
    refine ⟨hLa ▸ ha', ?_⟩
    have h1 := dist_le_tsum_of_dist_le_of_tendsto₀ _ hd hs ha
    rw [tsum_mul_right, dist_eq_norm, zero_add] at h1
    rw [hLa]
    exact h1
  have hring : IsSetRing {A : Set Ω | ∃ n, MeasurableSet[ℱ n] A} :=
    { empty_mem := ⟨0, @MeasurableSet.empty _ (ℱ 0)⟩
      union_mem := by
        rintro s t ⟨n, hn⟩ ⟨m, hm⟩
        exact ⟨max n m, (hmono (le_max_left n m) _ hn).union (hmono (le_max_right n m) _ hm)⟩
      sdiff_mem := by
        rintro s t ⟨n, hn⟩ ⟨m, hm⟩
        exact ⟨max n m, (hmono (le_max_left n m) _ hn).diff (hmono (le_max_right n m) _ hm)⟩ }
  have hgen' : m0 = MeasurableSpace.generateFrom {A : Set Ω | ∃ n, MeasurableSet[ℱ n] A} := by
    refine le_antisymm (hgen.trans (iSup_le fun n A hA => ?_)) (MeasurableSpace.generateFrom_le ?_)
    · exact MeasurableSpace.measurableSet_generateFrom ⟨n, hA⟩
    · rintro A ⟨n, hn⟩
      exact hle n _ hn
  let κ : AddContent Y {A : Set Ω | ∃ n, MeasurableSet[ℱ n] A} :=
    hring.addContent_of_union L (by
      have h1 := (hlim 0 ∅ (@MeasurableSet.empty _ (ℱ 0))).1
      simp only [Measure.restrict_empty, integral_zero_measure] at h1
      exact (tendsto_nhds_unique h1 tendsto_const_nhds)) (by
      rintro s t ⟨n, hn⟩ ⟨m, hm⟩ hst
      have h1 := (hlim n s hn).1.add (hlim m t hm).1
      have h2 := (hlim (max n m) (s ∪ t)
        ((hmono (le_max_left n m) _ hn).union (hmono (le_max_right n m) _ hm))).1
      refine tendsto_nhds_unique h2 (h1.congr fun k => ?_)
      exact (setIntegral_union hst (hle m _ hm) (hint k).integrableOn (hint k).integrableOn).symm)
  have hκ : ∀ A ∈ {A : Set Ω | ∃ n, MeasurableSet[ℱ n] A},
      ‖κ A‖ₑ ≤ (ENNReal.ofReal C • P) A := by
    rintro A ⟨n, hn⟩
    have h1 : ‖L A‖ ≤ C * P.real A :=
      le_of_tendsto (hlim n A hn).1.norm (Eventually.of_forall fun k =>
        norm_setIntegral_le_of_norm_le_const (measure_lt_top _ _) fun ω _ => hC k ω)
    change ‖L A‖ₑ ≤ _
    rw [smul_apply, smul_eq_mul, ← ofReal_norm,
      ← ENNReal.ofReal_toReal (measure_ne_top P A), ← ENNReal.ofReal_mul hC0]
    exact ENNReal.ofReal_le_ofReal h1
  have hfin : IsFiniteMeasure (ENNReal.ofReal C • P) := P.smul_finite ENNReal.ofReal_ne_top
  obtain ⟨G, hG1, hG2⟩ :=
    VectorMeasure.exists_extension_of_isSetSemiring_of_le_measure_of_generateFrom
      (μ := ENNReal.ofReal C • P) hring.isSetSemiring hκ hgen'
  obtain ⟨g, hg, hgA⟩ := hY Ω P G
    (VectorMeasure.AbsolutelyContinuous.mk fun s hs h0 => by
      rw [Measure.toENNRealVectorMeasure_apply_measurable hs] at h0
      have h1 := hG2 s
      rw [smul_apply, h0, smul_zero] at h1
      simpa using h1)
    (ne_top_of_le_ne_top (measure_ne_top (ENNReal.ofReal C • P) univ)
      (VectorMeasure.variation_le_of_forall_eNorm_le (fun A _ => hG2 A) univ))
  have hMg : ∀ n A, MeasurableSet[ℱ n] A → ‖∫ ω in A, (M n ω - g ω) ∂P‖ ≤ r n * P.real A := by
    intro n A hA
    rw [integral_sub (hint n).integrableOn hg.integrableOn, ← hgA A (hle n _ hA)]
    have h1 : G A = L A := hG1 A ⟨n, hA⟩
    rw [h1]
    exact (hlim n A hA).2
  intro ε hε
  obtain ⟨k, φ, hφ, hφi, hφg⟩ := exists_approx P ℱ hmono hle hring hgen' hg (ε / 4) (by positivity)
  have hr1 : Tendsto r atTop (𝓝 0) := tendsto_sum_nat_add ρ
  obtain ⟨N, hN⟩ := (hr1.eventually (gt_mem_nhds (show (0 : ℝ) < ε / 4 by positivity))).exists_forall_of_atTop
  have key : ∀ n ≥ max N k, ∫ ω, ‖M n ω - φ ω‖ ∂P ≤ ε / 2 := by
    intro n hn
    have hnk : k ≤ n := (le_max_right _ _).trans hn
    have h1 := lintegral_enorm_le (hle n) (μ := P) (h := fun ω => M n ω - φ ω)
      ((hM n).sub (hφ.mono (hmono hnk))) ((hint n).sub hφi)
      (P.withDensity (fun ω => ‖g ω - φ ω‖ₑ) + ENNReal.ofReal (r n) • P) (by
        intro A hA
        have hA' := hle n _ hA
        rw [add_apply, withDensity_apply _ hA', smul_apply, smul_eq_mul]
        have h2 : ∫ ω in A, (M n ω - φ ω) ∂P =
            ∫ ω in A, (g ω - φ ω) ∂P + ∫ ω in A, (M n ω - g ω) ∂P := by
          refine (integral_congr_ae (ae_of_all _ fun ω => ?_)).trans
            (integral_add (hg.sub hφi).integrableOn ((hint n).sub hg).integrableOn)
          abel
        rw [h2]
        refine (eNorm_add_le _ _).trans (add_le_add (eNorm_integral_le_lintegral_eNorm _) ?_)
        rw [← ofReal_norm, ← ENNReal.ofReal_toReal (measure_ne_top P A),
          ← ENNReal.ofReal_mul (hr0 n)]
        exact ENNReal.ofReal_le_ofReal (hMg n A hA))
    rw [add_apply, withDensity_apply _ MeasurableSet.univ, Measure.restrict_univ,
      smul_apply, measure_univ, smul_eq_mul, mul_one] at h1
    have h3 : ∫⁻ ω, ‖g ω - φ ω‖ₑ ∂P = ENNReal.ofReal (∫ ω, ‖g ω - φ ω‖ ∂P) :=
      (ofReal_integral_norm_eq_lintegral_eNorm (hg.sub hφi)).symm
    have h3' : ∫⁻ ω, ‖M n ω - φ ω‖ₑ ∂P = ENNReal.ofReal (∫ ω, ‖M n ω - φ ω‖ ∂P) :=
      (ofReal_integral_norm_eq_lintegral_eNorm ((hint n).sub hφi)).symm
    rw [h3, h3', ← ENNReal.ofReal_add (integral_nonneg fun _ => norm_nonneg _) (hr0 n)] at h1
    have h4 := (ENNReal.ofReal_le_ofReal_iff (add_nonneg (integral_nonneg fun _ => norm_nonneg _)
      (hr0 n))).mp h1
    have h5 := hN n ((le_max_left _ _).trans hn)
    calc _ ≤ _ := h4
      _ ≤ ε / 2 := by linarith
  refine ⟨max N k, fun n hn m hm => ?_⟩
  calc ∫ ω, ‖M n ω - M m ω‖ ∂P ≤ ∫ ω, (‖M n ω - φ ω‖ + ‖M m ω - φ ω‖) ∂P := by
        refine integral_mono ((hint n).sub (hint m)).norm
          (((hint n).sub hφi).norm.add ((hint m).sub hφi).norm) fun ω => ?_
        have : M n ω - M m ω = (M n ω - φ ω) - (M m ω - φ ω) := by abel
        simp only [this]
        exact norm_sub_le _ _
    _ = _ := integral_add ((hint n).sub hφi).norm ((hint m).sub hφi).norm
    _ ≤ ε := by linarith [key n hn, key m hm]

end mart

end P003

#print axioms P003.RNP.cauchy
