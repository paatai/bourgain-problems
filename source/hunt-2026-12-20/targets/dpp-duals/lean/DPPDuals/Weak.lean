import DPPDuals.Statement

/-!
# General facts about weakly null sequences

* `exists_convex_comb_le`: a pointwise null sequence of continuous functions `0 ≤ G k ≤ 1` on a compact
  space has convex combinations with small supremum (Hahn-Banach, Riesz representation, dominated
  convergence).
* `factA`: Fact A of `CONSTRUCTOR.md` (5.0).
* sums over signs.
* `exists_limit_functional`: limits of functionals along an ultrafilter.
* `weaklyNull_of_avg`: criterion (3.2).
-/

open Filter Topology MeasureTheory
open scoped ENNReal

namespace DPPDuals

/-! ### Convex combinations of pointwise null sequences -/

section core
variable {K : Type*} [TopologicalSpace K] [CompactSpace K] [T2Space K]

open CompactlySupportedContinuousMap in
/-- A positive functional on `C(K)` is an integral, so it is small on pointwise null sequences. -/
lemma tendsto_of_positive (f : C(K, ℝ) →L[ℝ] ℝ) (hf : ∀ p : C(K, ℝ), (∀ x, 0 ≤ p x) → 0 ≤ f p)
    (G : ℕ → C(K, ℝ)) (h0 : ∀ k x, 0 ≤ G k x) (h1 : ∀ k x, G k x ≤ 1)
    (hG : ∀ x, Tendsto (fun k => G k x) atTop (𝓝 0)) :
    Tendsto (fun k => f (G k)) atTop (𝓝 0) := by
  let _ : MeasurableSpace K := borel K
  have : BorelSpace K := ⟨rfl⟩
  let e : CompactlySupportedContinuousMap K ℝ →ₗ[ℝ] C(K, ℝ) :=
    { toFun := fun g => g.toContinuousMap
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  let Λ : CompactlySupportedContinuousMap K ℝ →ₚ[ℝ] ℝ :=
    PositiveLinearMap.mk₀ (f.toLinearMap.comp e) (by
      intro g hg
      exact hf _ (fun x => hg x))
  have hΛ : ∀ g : C(K, ℝ), f g = ∫ x, g x ∂(RealRMK.rieszMeasure Λ) := by
    intro g
    have := RealRMK.integral_rieszMeasure Λ (continuousMapEquiv g)
    exact this.symm
  simp_rw [hΛ]
  have := tendsto_integral_of_dominated_convergence (μ := RealRMK.rieszMeasure Λ)
    (F := fun k x => G k x) (f := fun _ => (0 : ℝ)) (fun _ => (1 : ℝ))
    (fun k => (G k).continuous.aestronglyMeasurable) (integrable_const _)
    (fun k => Eventually.of_forall fun x => by
      rw [Real.norm_eq_abs, abs_of_nonneg (h0 k x)]; exact h1 k x)
    (Eventually.of_forall hG)
  simpa using this

/-- Pointwise null sequences in `C(K)`, `0 ≤ G k ≤ 1`, have uniformly small convex combinations. -/
lemma exists_convex_comb_le (G : ℕ → C(K, ℝ)) (h0 : ∀ k x, 0 ≤ G k x) (h1 : ∀ k x, G k x ≤ 1)
    (hG : ∀ x, Tendsto (fun k => G k x) atTop (𝓝 0)) {δ : ℝ} (hδ : 0 < δ) :
    ∃ (A : Finset ℕ) (a : ℕ → ℝ), (∀ i, 0 ≤ a i) ∧ ∑ i ∈ A, a i = 1 ∧
      ∀ x, ∑ i ∈ A, a i * G i x ≤ δ := by
  by_contra hcon
  let s : Set C(K, ℝ) := {h | ∀ x, h x < δ}
  let t : Set C(K, ℝ) := convexHull ℝ (Set.range G)
  have hs1 : Convex ℝ s := by
    intro g hg h hh a b ha hb hab x
    have hg' := hg x
    have hh' := hh x
    simp only [ContinuousMap.add_apply, ContinuousMap.smul_apply, smul_eq_mul]
    rcases eq_or_lt_of_le ha with ha0 | ha0
    · have hb1 : b = 1 := by linarith
      subst ha0; subst hb1; simpa using hh'
    · nlinarith [mul_lt_mul_of_pos_left hg' ha0, mul_le_mul_of_nonneg_left hh'.le hb]
  have hs2 : IsOpen s := by
    have := ContinuousMap.isOpen_setOfPred_mapsTo (X := K) (Y := ℝ) isCompact_univ
      (isOpen_Iio (a := δ))
    convert this using 1
    ext h; simp [s, Set.MapsTo]
  have hdisj : Disjoint s t := by
    rw [Set.disjoint_left]
    intro h hs ht
    apply hcon
    obtain ⟨ι, _, w, z, hw0, hw1, hz, hzh⟩ := mem_convexHull_iff_exists_fintype.1 ht
    choose k hk using hz
    classical
    refine ⟨Finset.univ.image k, fun n => ∑ i with k i = n, w i,
      fun n => Finset.sum_nonneg fun i _ => hw0 i, ?_, fun x => ?_⟩
    · rw [← hw1]
      exact Finset.sum_fiberwise_of_maps_to (fun i _ => Finset.mem_image_of_mem k (Finset.mem_univ i)) _
    · have h2 : ∑ n ∈ Finset.univ.image k, (∑ i with k i = n, w i) * G n x = h x := by
        rw [← hzh]
        simp only [ContinuousMap.coe_sum, Finset.sum_apply, ContinuousMap.smul_apply, smul_eq_mul]
        rw [← Finset.sum_fiberwise_of_maps_to (s := Finset.univ) (t := Finset.univ.image k) (g := k)
          (fun i _ => Finset.mem_image_of_mem k (Finset.mem_univ i))]
        refine Finset.sum_congr rfl fun n _ => ?_
        rw [Finset.sum_mul]
        refine Finset.sum_congr rfl fun i hi => ?_
        rw [Finset.mem_filter] at hi
        rw [← hk i, hi.2]
      rw [h2]; exact (hs x).le
  obtain ⟨f, u, hfs, hft⟩ := geometric_hahn_banach_open hs1 hs2 (convex_convexHull ℝ _) hdisj
  have hu : 0 < u := by
    have := hfs 0 (fun x => by simpa using hδ)
    simpa using this
  have hpos : ∀ p : C(K, ℝ), (∀ x, 0 ≤ p x) → 0 ≤ f p := by
    intro p hp
    by_contra hneg
    push Not at hneg
    obtain ⟨n, hn⟩ := exists_nat_gt (u / (-(f p)))
    have h3 := hfs (-((n : ℝ) • p)) (fun x => by
      simp only [ContinuousMap.neg_apply, ContinuousMap.smul_apply, smul_eq_mul]
      have := mul_nonneg (Nat.cast_nonneg (α := ℝ) n) (hp x)
      linarith)
    rw [map_neg, map_smul, smul_eq_mul] at h3
    rw [div_lt_iff₀ (by linarith)] at hn
    linarith
  have hlim := tendsto_of_positive f hpos G h0 h1 hG
  have hge : ∀ k, u ≤ f (G k) := fun k => hft _ (subset_convexHull ℝ _ (Set.mem_range_self k))
  exact absurd (ge_of_tendsto' hlim hge) (not_le.mpr hu)

end core

/-! ### Fact A -/

section factA
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

lemma WeaklyNull.comp {x : ℕ → E} (hx : WeaklyNull x) {g : ℕ → ℕ} (hg : Tendsto g atTop atTop) :
    WeaklyNull (x ∘ g) := fun φ => (hx φ).comp hg

/-- Weakly null sequences are bounded. -/
lemma WeaklyNull.bounded {x : ℕ → E} (hx : WeaklyNull x) : ∃ C, 0 < C ∧ ∀ i, ‖x i‖ ≤ C := by
  obtain ⟨C, hC⟩ := banach_steinhaus (g := fun i => NormedSpace.inclusionInDoubleDualLi (E := E) ℝ (x i))
    (fun φ => by
      obtain ⟨C, hC⟩ := (hx φ).norm.bddAbove_range
      exact ⟨C, fun i => hC ⟨i, rfl⟩⟩)
  refine ⟨max C 1, by positivity, fun i => ?_⟩
  have := hC i
  simp only [LinearIsometry.norm_map] at this
  exact this.trans (le_max_left _ _)

/-- **Fact A.** A weakly null sequence has convex combinations that are small for all choices of
signs (even for all coefficients `|e i| ≤ 1`). -/
lemma factA {x : ℕ → E} (hx : WeaklyNull x) (hx1 : ∀ i, ‖x i‖ ≤ 1) {δ : ℝ} (hδ : 0 < δ) :
    ∃ (A : Finset ℕ) (a : ℕ → ℝ), (∀ i, 0 ≤ a i) ∧ ∑ i ∈ A, a i = 1 ∧
      ∀ e : ℕ → ℝ, (∀ i, |e i| ≤ 1) → ‖∑ i ∈ A, (e i * a i) • x i‖ ≤ δ := by
  let B : Set (WeakDual ℝ E) := WeakDual.toStrongDual ⁻¹' Metric.closedBall 0 1
  have : CompactSpace B := isCompact_iff_compactSpace.mp (WeakDual.isCompact_closedBall (𝕜 := ℝ) (E := E) 0 1)
  have hB : ∀ (φ : B) (y : E), |φ.1 y| ≤ ‖y‖ := by
    intro φ y
    have h1 : ‖WeakDual.toStrongDual φ.1‖ ≤ 1 := by
      have := φ.2
      rw [Set.mem_preimage, mem_closedBall_zero_iff] at this
      exact this
    have h2 := (WeakDual.toStrongDual φ.1).le_of_opNorm_le h1 y
    rw [one_mul] at h2
    exact h2
  let G : ℕ → C(B, ℝ) := fun i =>
    ⟨fun φ => |φ.1 (x i)|, ((WeakDual.eval_continuous (x i)).comp continuous_subtype_val).abs⟩
  obtain ⟨A, a, ha0, ha1, ha⟩ := exists_convex_comb_le G (fun k φ => abs_nonneg _)
    (fun k φ => (hB φ _).trans (hx1 k)) (fun φ => by
      have := (hx (WeakDual.toStrongDual φ.1)).abs
      rw [abs_zero] at this
      exact this) hδ
  refine ⟨A, a, ha0, ha1, fun e he => ?_⟩
  obtain ⟨g, hg1, hg2⟩ := exists_dual_vector'' ℝ (∑ i ∈ A, (e i * a i) • x i)
  have hgB : StrongDual.toWeakDual g ∈ B := by simpa [B] using hg1
  have h3 := ha ⟨_, hgB⟩
  have h4 : ‖∑ i ∈ A, (e i * a i) • x i‖ = ∑ i ∈ A, (e i * a i) * g (x i) := by
    have : (‖∑ i ∈ A, (e i * a i) • x i‖ : ℝ) = g (∑ i ∈ A, (e i * a i) • x i) := hg2.symm
    rw [this, map_sum]
    simp only [map_smul, smul_eq_mul]
  rw [h4]
  refine le_trans (Finset.sum_le_sum fun i _ => ?_) h3
  have h5 : (e i * a i) * g (x i) ≤ |(e i * a i) * g (x i)| := le_abs_self _
  refine h5.trans ?_
  rw [abs_mul, abs_mul, abs_of_nonneg (ha0 i)]
  have h6 : |e i| * a i ≤ a i := by nlinarith [he i, ha0 i]
  exact mul_le_mul_of_nonneg_right h6 (abs_nonneg _)

/-! ### Limits of functionals along an ultrafilter -/

/-- A bounded family of functionals has a limit functional along every ultrafilter. -/
lemma exists_limit_functional {ι : Type*} (U : Ultrafilter ι) (T : ι → (E →L[ℝ] ℝ)) (C : ℝ)
    (hT : ∀ i, ‖T i‖ ≤ C) :
    ∃ Ψ : E →L[ℝ] ℝ, ∀ x, Tendsto (fun i => T i x) U (𝓝 (Ψ x)) := by
  have hc := WeakDual.isCompact_closedBall (𝕜 := ℝ) (E := E) 0 C
  have hmem : ((U.map (fun i => StrongDual.toWeakDual (T i)) : Ultrafilter (WeakDual ℝ E)) :
      Filter (WeakDual ℝ E)) ≤ 𝓟 (WeakDual.toStrongDual ⁻¹' Metric.closedBall 0 C) := by
    rw [le_principal_iff, Ultrafilter.coe_map, mem_map]
    refine univ_mem' fun i => ?_
    simpa using hT i
  obtain ⟨Ψ, -, hΨ⟩ := hc.ultrafilter_le_nhds _ hmem
  refine ⟨WeakDual.toStrongDual Ψ, fun x => ?_⟩
  have h2 : Tendsto (fun φ : WeakDual ℝ E => φ x) (𝓝 Ψ) (𝓝 (Ψ x)) :=
    (WeakDual.eval_continuous x).tendsto Ψ
  exact h2.comp hΨ

/-- **(3.2)** A sequence whose large averages are uniformly small is weakly null. -/
lemma weaklyNull_of_avg {x : ℕ → E}
    (h : ∀ δ : ℝ, 0 < δ → ∃ n₀ : ℕ, ∀ A : Finset ℕ, n₀ ≤ A.card → ‖∑ i ∈ A, x i‖ ≤ δ * A.card) :
    WeaklyNull x := by
  -- it suffices to bound `φ (x i)` from above
  have key : ∀ (φ : E →L[ℝ] ℝ) (c : ℝ), 0 < c → ∀ᶠ i in atTop, φ (x i) < c := by
    intro φ c hc
    by_contra hcon
    rw [not_eventually] at hcon
    have hinf : {i | c ≤ φ (x i)}.Infinite := by
      rw [← Nat.frequently_atTop_iff_infinite]
      exact hcon.mono fun i hi => not_lt.mp hi
    obtain ⟨n₀, hn₀⟩ := h (c / (2 * (‖φ‖ + 1))) (by positivity)
    obtain ⟨A, hA, hAc⟩ := hinf.exists_subset_card_eq (n₀ + 1)
    have h1 := hn₀ A (by omega)
    have h2 : c * A.card ≤ φ (∑ i ∈ A, x i) := by
      rw [map_sum, mul_comm, ← nsmul_eq_mul]
      exact Finset.card_nsmul_le_sum _ _ _ fun i hi => hA hi
    have h3 : φ (∑ i ∈ A, x i) ≤ ‖φ‖ * ‖∑ i ∈ A, x i‖ := (le_abs_self _).trans (φ.le_opNorm _)
    have h4 : (0 : ℝ) < A.card := by rw [hAc]; positivity
    have h5 : ‖φ‖ * ‖∑ i ∈ A, x i‖ ≤ ‖φ‖ * (c / (2 * (‖φ‖ + 1)) * A.card) :=
      mul_le_mul_of_nonneg_left h1 (norm_nonneg _)
    have h6 : ‖φ‖ * (c / (2 * (‖φ‖ + 1)) * A.card) ≤ c / 2 * A.card := by
      have h7 : ‖φ‖ * (c / (2 * (‖φ‖ + 1))) ≤ c / 2 := by
        rw [mul_div_assoc', div_le_div_iff₀ (by positivity) (by norm_num)]
        nlinarith [norm_nonneg φ]
      calc _ = ‖φ‖ * (c / (2 * (‖φ‖ + 1))) * A.card := by ring
        _ ≤ _ := mul_le_mul_of_nonneg_right h7 h4.le
    nlinarith
  intro φ
  rw [Metric.tendsto_nhds]
  intro c hc
  filter_upwards [key φ c hc, key (-φ) c hc] with i h1 h2
  rw [Real.dist_eq, sub_zero, abs_lt]
  rw [neg_apply] at h2
  constructor <;> linarith

end factA

/-! ### Sums over signs -/

section signs

/-- The signs that belong to a finite set `s`: `+1` on `s` and `-1` outside. -/
noncomputable def sg (s : Finset ℕ) (i : ℕ) : ℝ := if i ∈ s then 1 else -1

lemma abs_sg (s : Finset ℕ) (i : ℕ) : |sg s i| = 1 := by unfold sg; split_ifs <;> simp

lemma sg_mem {s : Finset ℕ} {i : ℕ} (h : i ∈ s) : sg s i = 1 := by simp [sg, h]
lemma sg_not_mem {s : Finset ℕ} {i : ℕ} (h : i ∉ s) : sg s i = -1 := by simp [sg, h]
lemma sg_insert {s : Finset ℕ} {i a : ℕ} (h : i ≠ a) : sg (insert a s) i = sg s i := by
  simp [sg, h]

lemma sum_signs_prod (A : Finset ℕ) (c : ℕ → ℝ) :
    ∑ s ∈ A.powerset, ∏ i ∈ A, (1 + sg s i * c i) = 2 ^ A.card := by
  induction A using Finset.induction_on with
  | empty => simp
  | insert a A ha ih =>
    rw [Finset.sum_powerset_insert ha, Finset.card_insert_of_notMem ha, pow_succ, ← ih,
      ← Finset.sum_add_distrib, Finset.sum_mul]
    refine Finset.sum_congr rfl fun s hs => ?_
    have has : a ∉ s := fun h => ha (Finset.mem_powerset.mp hs h)
    rw [Finset.prod_insert ha, Finset.prod_insert ha, sg_not_mem has,
      sg_mem (Finset.mem_insert_self a s)]
    have : ∏ i ∈ A, (1 + sg (insert a s) i * c i) = ∏ i ∈ A, (1 + sg s i * c i) :=
      Finset.prod_congr rfl fun i hi => by rw [sg_insert (ne_of_mem_of_not_mem hi ha)]
    rw [this]; ring

/-- The Riesz product identity: the mean of `e_j ∏ (1 + e_i c_i)` over all signs is `c_j`. -/
lemma sum_signs_riesz (A : Finset ℕ) (c : ℕ → ℝ) {j : ℕ} (hj : j ∈ A) :
    ∑ s ∈ A.powerset, sg s j * ∏ i ∈ A, (1 + sg s i * c i) = 2 ^ A.card * c j := by
  induction A using Finset.induction_on with
  | empty => simp at hj
  | insert a A ha ih =>
    rw [Finset.sum_powerset_insert ha, Finset.card_insert_of_notMem ha, pow_succ,
      ← Finset.sum_add_distrib]
    have hprod : ∀ s : Finset ℕ, ∏ i ∈ A, (1 + sg (insert a s) i * c i)
        = ∏ i ∈ A, (1 + sg s i * c i) := fun s =>
      Finset.prod_congr rfl fun i hi => by rw [sg_insert (ne_of_mem_of_not_mem hi ha)]
    by_cases hja : j = a
    · subst hja
      have h1 := sum_signs_prod A c
      calc _ = ∑ s ∈ A.powerset, 2 * c j * ∏ i ∈ A, (1 + sg s i * c i) := by
            refine Finset.sum_congr rfl fun s hs => ?_
            have has : j ∉ s := fun h => ha (Finset.mem_powerset.mp hs h)
            rw [Finset.prod_insert ha, Finset.prod_insert ha, sg_not_mem has,
              sg_mem (Finset.mem_insert_self j s), hprod]
            ring
        _ = _ := by rw [← Finset.mul_sum, h1]; ring
    · have hjA : j ∈ A := (Finset.mem_insert.mp hj).resolve_left hja
      calc _ = ∑ s ∈ A.powerset, 2 * (sg s j * ∏ i ∈ A, (1 + sg s i * c i)) := by
            refine Finset.sum_congr rfl fun s hs => ?_
            have has : a ∉ s := fun h => ha (Finset.mem_powerset.mp hs h)
            rw [Finset.prod_insert ha, Finset.prod_insert ha, sg_not_mem has,
              sg_mem (Finset.mem_insert_self a s), hprod, sg_insert hja]
            ring
        _ = _ := by rw [← Finset.mul_sum, ih hjA]; ring

lemma sum_signs_one (A : Finset ℕ) {j : ℕ} (hj : j ∈ A) :
    ∑ s ∈ A.powerset, sg s j = 0 := by
  have := sum_signs_riesz A (fun _ => 0) hj
  simpa using this

/-- The mean of `e_j ∑ e_i c_i` over all signs is `c_j`. -/
lemma sum_signs_linear (A : Finset ℕ) (c : ℕ → ℝ) {j : ℕ} (hj : j ∈ A) :
    ∑ s ∈ A.powerset, sg s j * ∑ i ∈ A, sg s i * c i = 2 ^ A.card * c j := by
  induction A using Finset.induction_on with
  | empty => simp at hj
  | insert a A ha ih =>
    rw [Finset.sum_powerset_insert ha, Finset.card_insert_of_notMem ha, pow_succ,
      ← Finset.sum_add_distrib]
    have hsum : ∀ s : Finset ℕ, ∑ i ∈ A, sg (insert a s) i * c i
        = ∑ i ∈ A, sg s i * c i := fun s =>
      Finset.sum_congr rfl fun i hi => by rw [sg_insert (ne_of_mem_of_not_mem hi ha)]
    by_cases hja : j = a
    · subst hja
      calc _ = ∑ s ∈ A.powerset, 2 * c j := by
            refine Finset.sum_congr rfl fun s hs => ?_
            have has : j ∉ s := fun h => ha (Finset.mem_powerset.mp hs h)
            rw [Finset.sum_insert ha, Finset.sum_insert ha, sg_not_mem has,
              sg_mem (Finset.mem_insert_self j s), hsum]
            ring
        _ = _ := by rw [Finset.sum_const, Finset.card_powerset, nsmul_eq_mul]; push_cast; ring
    · have hjA : j ∈ A := (Finset.mem_insert.mp hj).resolve_left hja
      calc _ = ∑ s ∈ A.powerset, 2 * (sg s j * ∑ i ∈ A, sg s i * c i) := by
            refine Finset.sum_congr rfl fun s hs => ?_
            have has : a ∉ s := fun h => ha (Finset.mem_powerset.mp hs h)
            rw [Finset.sum_insert ha, Finset.sum_insert ha, sg_not_mem has,
              sg_mem (Finset.mem_insert_self a s), hsum, sg_insert hja]
            ring
        _ = _ := by rw [← Finset.mul_sum, ih hjA]; ring

end signs

end DPPDuals
