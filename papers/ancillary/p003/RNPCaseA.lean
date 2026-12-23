import Mathlib
import RNPAvg
import RNPGlue
import RNPBush

/-!
Case A (Section 4.2 of the paper): for every node `u` the averages `mart n u` form a Cauchy sequence in `L₁`.  One single choice `ω` then
gives a dyadic tree with limits, and the closed span of the differences of this tree is the subspace.
-/

set_option autoImplicit false

open MeasureTheory Set Filter Topology
open scoped ENNReal

namespace P003

universe u

variable {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X] {κ : ℝ}

omit [NormedSpace ℝ X] in
lemma ae_summable {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} (F : ℕ → Ω → X)
    (hF : ∀ j, Integrable (F j) P) (hs : Summable fun j => ∫ ω, ‖F j ω‖ ∂P) :
    ∀ᵐ ω ∂P, Summable fun j => ‖F j ω‖ := by
  have h1 : ∫⁻ ω, ∑' j, ‖F j ω‖ₑ ∂P ≠ ∞ := by
    rw [lintegral_tsum fun j => (hF j).aestronglyMeasurable.eNorm]
    simp_rw [← ofReal_integral_norm_eq_lintegral_eNorm (hF _)]
    exact hs.tsum_ofReal_ne_top
  have h0 : AEMeasurable (fun ω => ∑' j, ‖F j ω‖ₑ) P := by
    simp_rw [tsum_eq_iSup_sum]
    exact AEMeasurable.iSup fun s =>
      Finset.aemeasurable_fun_sum s fun j _ => (hF j).aestronglyMeasurable.eNorm
  have h2 := ae_lt_top' h0 h1
  filter_upwards [h2] with ω hω
  have h3 : ∑' j, ((‖F j ω‖₊ : NNReal) : ℝ≥0∞) ≠ ∞ := hω.ne
  have h4 := ENNReal.tsum_coe_ne_top_iff_summable.mp h3
  exact NNReal.summable_coe.mpr h4

namespace TreeData

variable (T : TreeData X κ)

/-- the averages of the node `u` form a Cauchy sequence in `L₁` -/
def L1C (u : ℕ) : Prop :=
  ∀ ε > 0, ∃ N, ∀ n ≥ N, ∀ m ≥ N, ∫ ω, ‖T.mart n u ω - T.mart m u ω‖ ∂T.PP ≤ ε

lemma exists_good [CompleteSpace X] (hC : ∀ u, T.L1C u) : ∃ (ω : Om) (L : ℕ → X) (nn : ℕ → ℕ),
    (∀ u, Tendsto (fun j => T.mart (nn j) u ω) atTop (𝓝 (L u))) ∧
    ∀ u, L u = (1 / 2 : ℝ) • ((T.d u (T.cc ω u false) + L (T.cc ω u false)) +
      (T.d u (T.cc ω u true) + L (T.cc ω u true))) := by
  choose N hN using fun u (j : ℕ) => hC u ((1 / 2) ^ j) (by positivity)
  let nn : ℕ → ℕ := fun j => ∑ i ∈ Finset.range (j + 1), ∑ u ∈ Finset.range (i + 1), N u i
  have h1 : ∀ j, nn j ≤ nn (j + 1) := fun j =>
    Finset.sum_le_sum_of_subset (Finset.range_subset_range.mpr (Nat.le_succ _))
  have h2 : ∀ u j, u ≤ j → N u j ≤ nn j := by
    intro u j huj
    calc N u j ≤ ∑ u ∈ Finset.range (j + 1), N u j :=
          Finset.single_le_sum (f := fun u => N u j) (fun _ _ => Nat.zero_le _)
            (Finset.mem_range.mpr (Nat.lt_succ_of_le huj))
      _ ≤ nn j := Finset.single_le_sum (f := fun i => ∑ u ∈ Finset.range (i + 1), N u i)
            (fun _ _ => Nat.zero_le _) (Finset.mem_range.mpr (Nat.lt_succ_self j))
  have hs : ∀ (a b : ℕ → ℕ), (∀ j, nn j ≤ a j) → (∀ j, nn j ≤ b j) → ∀ u, ∀ᵐ ω ∂T.PP,
      Summable fun j => ‖T.mart (a j) u ω - T.mart (b j) u ω‖ := by
    intro a b ha hb u
    refine ae_summable (fun j ω => T.mart (a j) u ω - T.mart (b j) u ω)
      (fun j => (T.mart_int _ _).sub (T.mart_int _ _)) ?_
    refine Summable.of_norm_bounded_eventually_nat (g := fun j : ℕ => (1 / 2 : ℝ) ^ j)
      summable_geometric_two ?_
    filter_upwards [eventually_ge_atTop u] with j hj
    rw [Real.norm_eq_abs, abs_of_nonneg (integral_nonneg fun ω => norm_nonneg _)]
    exact hN u j _ ((h2 u j hj).trans (ha j)) _ ((h2 u j hj).trans (hb j))
  obtain ⟨ω, hω1, hω2⟩ := ((ae_all_iff.mpr (hs nn (fun j => nn (j + 1)) (fun _ => le_rfl) h1)).and
    (ae_all_iff.mpr (hs (fun j => nn j + 1) nn (fun _ => Nat.le_succ _) fun _ => le_rfl))).exists
  have hlim : ∀ u, ∃ l, Tendsto (fun j => T.mart (nn j) u ω) atTop (𝓝 l) := fun u => by
    refine cauchySeq_tendsto_of_complete (cauchySeq_of_summable_dist ?_)
    simpa [dist_eq_norm] using hω1 u
  choose L hL using hlim
  refine ⟨ω, L, nn, hL, fun u => ?_⟩
  have h3 : Tendsto (fun j => T.mart (nn j + 1) u ω) atTop (𝓝 (L u)) := by
    have h4 := tendsto_zero_iff_norm_tendsto_zero.mpr (hω2 u).tendsto_atTop_zero
    have h5 := (hL u).add h4
    rw [add_zero] at h5
    refine h5.congr fun j => ?_
    abel
  refine tendsto_nhds_unique h3 ?_
  simp_rw [mart_succ]
  exact ((tendsto_const_nhds.add (hL _)).add (tendsto_const_nhds.add (hL _))).const_smul _

/-- the points of the dyadic tree of `ω`: the node and the sum of the differences along the path -/
inductive Reach (ω : Om) : ℕ → X → Prop
  | zero : Reach ω 0 0
  | step {v : ℕ} {y : X} (i : Bool) (h : Reach ω v y) : Reach ω (T.cc ω v i) (y + T.d v (T.cc ω v i))

lemma Reach.norm {ω : Om} {v : ℕ} {y : X} (h : T.Reach ω v y) :
    ‖y - (T.x v - T.x 0)‖ ≤ 2 * er κ 0 - 2 * er κ v := by
  have hκ := T.κ0
  induction h with
  | zero => simp
  | step i h ih =>
    rename_i v y
    have h1 := T.dx v (T.cc ω v i) (T.ch_ge v i _) (T.ch_lt v i _)
    have h2 : er κ (T.cc ω v i) ≤ er κ (v + 1) := er_anti hκ (T.lt_ch v i _)
    rw [er_succ] at h2
    have h3 : y + T.d v (T.cc ω v i) - (T.x (T.cc ω v i) - T.x 0) =
        (y - (T.x v - T.x 0)) + (T.d v (T.cc ω v i) - (T.x (T.cc ω v i) - T.x v)) := by abel
    rw [h3]
    calc _ ≤ _ := norm_add_le _ _
      _ ≤ (2 * er κ 0 - 2 * er κ v) + er κ v := add_le_add ih h1
      _ ≤ _ := by linarith

lemma sep_d (ω : Om) (s : ℕ) : κ / 8 ≤ ‖T.d s (T.cc ω s false) - T.d s (T.cc ω s true)‖ := by
  have h1 := T.sep s (ω (s, false) % T.K s) (Nat.mod_lt _ (T.K1 s)) (ω (s, true) % T.K s)
    (Nat.mod_lt _ (T.K1 s))
  have h2 : κ / 4 ≤ ‖T.x (T.cc ω s false) - T.x (T.cc ω s true)‖ := by simpa [cc, ch] using h1
  have h3 := T.dx s (T.cc ω s false) (T.ch_ge s _ _) (T.ch_lt s _ _)
  have h4 := T.dx s (T.cc ω s true) (T.ch_ge s _ _) (T.ch_lt s _ _)
  have h5 := er_le T.κ0 s
  have h6 : T.x (T.cc ω s false) - T.x (T.cc ω s true) =
      (T.d s (T.cc ω s false) - T.d s (T.cc ω s true)) -
      ((T.d s (T.cc ω s false) - (T.x (T.cc ω s false) - T.x s)) -
        (T.d s (T.cc ω s true) - (T.x (T.cc ω s true) - T.x s))) := by abel
  have h7 := norm_sub_le (T.d s (T.cc ω s false) - T.d s (T.cc ω s true))
    ((T.d s (T.cc ω s false) - (T.x (T.cc ω s false) - T.x s)) -
        (T.d s (T.cc ω s true) - (T.x (T.cc ω s true) - T.x s)))
  have h8 := norm_sub_le (T.d s (T.cc ω s false) - (T.x (T.cc ω s false) - T.x s))
    (T.d s (T.cc ω s true) - (T.x (T.cc ω s true) - T.x s))
  rw [← h6] at h7
  have := T.κ0
  linarith

/-- **Case A** -/
theorem caseA [CompleteSpace X] (hC : ∀ u, T.L1C u) : ∃ e : ℕ → X, IsBasic 58 e ∧
    ¬ RNP.{u, 0} (Submodule.span ℝ (range e)).topologicalClosure := by
  have hκ := T.κ0
  obtain ⟨ω, L, nn, hL1, hL2⟩ := T.exists_good hC
  have hne : ∀ s, T.d s (T.cc ω s false) ≠ T.d s (T.cc ω s true) := by
    intro s h
    have := T.sep_d ω s
    rw [h, sub_self, norm_zero] at this
    linarith
  choose B hB1 hB2 hB3 hB4 hB5 using fun s =>
    exists_two_basis (T.d s (T.cc ω s false)) (T.d s (T.cc ω s true)) (hne s)
  have hdU : ∀ s i, T.d s (T.cc ω s i) ∈ T.U (2 * s) := fun s i => T.dU s _ (T.ch_ge s _ _) (T.ch_lt s _ _)
  obtain ⟨e, he, hspan⟩ := glue T.mono (β := 14) (by norm_num) B (fun s => 2 * s) (fun s => by omega) hB1
    (fun s => (hB2 s).mono (by norm_num)) fun s => hB5 s _
      (le_RU T.U le_rfl (by omega) (hdU s false)) (le_RU T.U le_rfl (by omega) (hdU s true))
  rw [show (2 + 4 * 14 : ℝ) = 58 by norm_num] at he
  refine ⟨e, he, ?_⟩
  set W := Submodule.span ℝ (range e) with hW
  have hWY : W ≤ W.topologicalClosure := W.le_topologicalClosure
  have hd : ∀ s i, T.d s (T.cc ω s i) ∈ W := by
    intro s i
    cases i
    · exact hspan s (hB3 s)
    · exact hspan s (hB4 s)
  have hmart : ∀ n s, T.mart n s ω ∈ W := by
    intro n
    induction n with
    | zero => intro s; simp [mart]
    | succ n ih =>
      intro s
      rw [mart_succ]
      exact Submodule.smul_mem _ _ (Submodule.add_mem _ (Submodule.add_mem _ (hd s _) (ih _))
        (Submodule.add_mem _ (hd s _) (ih _)))
  have hLY : ∀ s, L s ∈ W.topologicalClosure := by
    intro s
    have h1 : L s ∈ closure (W : Set X) :=
      mem_closure_of_tendsto (hL1 s) (Eventually.of_forall fun j => hmart (nn j) s)
    rwa [← Submodule.topologicalClosure_coe] at h1
  have hRY : ∀ v y, T.Reach ω v y → y ∈ W := by
    intro v y h
    induction h with
    | zero => exact Submodule.zero_mem _
    | step i h ih => exact Submodule.add_mem _ ih (hd _ _)
  have hmem : ∀ v y, T.Reach ω v y → y + L v ∈ W.topologicalClosure := fun v y h =>
    Submodule.add_mem _ (hWY (hRY v y h)) (hLY v)
  let A : Set W.topologicalClosure := {z | ∃ v y, T.Reach ω v y ∧ (z : X) = y + L v}
  have hLn : ∀ v, ‖L v‖ ≤ 3 := fun v =>
    le_of_tendsto (hL1 v).norm (Eventually.of_forall fun j => T.mart_norm (nn j) v ω)
  refine not_RNP_of_bush (A := A) (ε := κ / 32) (C := 6) ⟨⟨0 + L 0, hmem 0 0 .zero⟩, 0, 0, .zero, rfl⟩
    (by positivity) ?_ ?_
  · rintro z ⟨v, y, h, hz⟩
    have h1 := h.norm
    have h2 := T.er_small 0
    have h3 := er_pos hκ v
    have h4 : (z : X) = (y - (T.x v - T.x 0)) + (T.x v - T.x 0) + L v := by rw [hz]; abel
    change ‖(z : X)‖ ≤ 6
    rw [h4]
    have h5 := norm_add_le ((y - (T.x v - T.x 0)) + (T.x v - T.x 0)) (L v)
    have h6 := norm_add_le (y - (T.x v - T.x 0)) (T.x v - T.x 0)
    have h7 := norm_sub_le (T.x v) (T.x 0)
    linarith [T.x1 v, T.x1 0, hLn v]
  · rintro z ⟨v, y, h, hz⟩
    let z' : Bool → W.topologicalClosure := fun i =>
      ⟨y + T.d v (T.cc ω v i) + L (T.cc ω v i), hmem _ _ (h.step i)⟩
    have hz' : ∀ i, z' i ∈ A := fun i => ⟨_, _, h.step i, rfl⟩
    have hmid : z = (1 / 2 : ℝ) • z' false + (1 / 2 : ℝ) • z' true := by
      apply Subtype.ext
      rw [hz, hL2 v]
      simp only [z', Submodule.coe_add, Submodule.coe_smul]
      module
    have hdist : κ / 16 ≤ ‖z' false - z' true‖ := by
      have h1 : ((z' false - z' true : W.topologicalClosure) : X) =
          (T.d v (T.cc ω v false) - T.d v (T.cc ω v true)) + (L (T.cc ω v false) - L (T.cc ω v true)) := by
        simp only [z', Submodule.coe_sub]
        abel
      have h2 : ‖T.d v (T.cc ω v false) - T.d v (T.cc ω v true)‖ ≤
          2 * ‖(T.d v (T.cc ω v false) - T.d v (T.cc ω v true)) + (L (T.cc ω v false) - L (T.cc ω v true))‖ := by
        have h3 := ((((hL1 (T.cc ω v false)).sub (hL1 (T.cc ω v true))).const_add
          (T.d v (T.cc ω v false) - T.d v (T.cc ω v true))).norm.const_mul 2)
        refine ge_of_tendsto h3 (Eventually.of_forall fun j => ?_)
        have h4 : ∀ i, T.mart (nn j) (T.cc ω v i) ω ∈ RU T.U (2 * v + 1)
            (2 * v + 1 + 2 * T.a^[nn j] (T.cc ω v false + 1) + 2 * T.a^[nn j] (T.cc ω v true + 1)) := by
          intro i
          refine RU_mono T.U ?_ ?_ (T.mart_mem (nn j) (T.cc ω v i) ω)
          · have := T.lt_ch v i (ω (v, i))
            change 2 * v + 1 ≤ 2 * T.ch v i (ω (v, i))
            omega
          · cases i <;> omega
        exact T.mono (2 * v + 1) _ (by omega) _
          (Submodule.sub_mem _ (le_RU T.U (Nat.zero_le _) (by omega) (hdU v false))
            (le_RU T.U (Nat.zero_le _) (by omega) (hdU v true))) _ (Submodule.sub_mem _ (h4 false) (h4 true))
      have h5 := T.sep_d ω v
      have h6 : ‖z' false - z' true‖ = ‖((z' false - z' true : W.topologicalClosure) : X)‖ := rfl
      rw [h6, h1]
      linarith
    have hfar : ∀ i, κ / 32 ≤ ‖z' i - z‖ := by
      intro i
      have h1 : ‖z' i - z‖ = 1 / 2 * ‖z' false - z' true‖ := by
        cases i
        · have h2 : z' false - z = (1 / 2 : ℝ) • (z' false - z' true) := by rw [hmid]; module
          rw [h2, norm_smul]; norm_num
        · have h2 : z' true - z = (-(1 / 2) : ℝ) • (z' false - z' true) := by rw [hmid]; module
          rw [h2, norm_smul]; norm_num
      rw [h1]
      linarith
    refine subset_closure ?_
    have h1 : ∀ i, z' i ∈ convexHull ℝ {w | w ∈ A ∧ κ / 32 ≤ ‖w - z‖} := fun i =>
      subset_convexHull ℝ _ ⟨hz' i, hfar i⟩
    have h2 := convex_convexHull ℝ {w | w ∈ A ∧ κ / 32 ≤ ‖w - z‖} (h1 false) (h1 true)
      (by norm_num : (0 : ℝ) ≤ 1 / 2) (by norm_num : (0 : ℝ) ≤ 1 / 2) (by norm_num)
    rwa [← hmid] at h2

end TreeData

end P003

#print axioms P003.TreeData.caseA
