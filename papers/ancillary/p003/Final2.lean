import Mathlib
import Final

/-!
A basic sequence with constant at most C (`IsBasic C e`, Section 1.2 of the paper) is a Schauder basis of its
closed linear span in the sense of Mathlib, and the partial sum projections have norm at most C.
Consequence: Theorem 2 with Mathlib's `SchauderBasis` in the conclusion.
-/

open Filter Topology Set

namespace P003

universe u

variable {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X]

lemma IsBasic.term_le {C : ℝ} {e : ℕ → X} (h : IsBasic C e) (a : ℕ → ℝ) {i n : ℕ} (hi : i < n) :
    ‖a i • e i‖ ≤ 2 * C * ‖∑ j ∈ Finset.range n, a j • e j‖ := by
  have h1 := h.2 a (i + 1) n hi
  have h2 := h.2 a i n hi.le
  have h3 : a i • e i =
      ∑ j ∈ Finset.range (i + 1), a j • e j - ∑ j ∈ Finset.range i, a j • e j := by
    rw [Finset.sum_range_succ, add_sub_cancel_left]
  rw [h3]
  calc _ ≤ ‖∑ j ∈ Finset.range (i + 1), a j • e j‖ + ‖∑ j ∈ Finset.range i, a j • e j‖ :=
        norm_sub_le _ _
    _ ≤ _ := by linarith

lemma IsBasic.linearIndependent {C : ℝ} {e : ℕ → X} (h : IsBasic C e) :
    LinearIndependent ℝ e := by
  rw [linearIndependent_iff']
  intro s g hg i hi
  obtain ⟨n, hn⟩ := s.exists_nat_subset_range
  let a : ℕ → ℝ := fun j => if j ∈ s then g j else 0
  have h1 : ∑ j ∈ Finset.range n, a j • e j = 0 := by
    rw [← hg]
    symm
    refine (Finset.sum_congr rfl fun j hj => ?_).trans
      (Finset.sum_subset hn fun j _ hj => ?_)
    · simp only [a, hj, ite_true]
    · simp only [a, hj, ite_false, zero_smul]
  have h2 := h.term_le a (Finset.mem_range.mp (hn hi))
  rw [h1, norm_zero, mul_zero] at h2
  have h3 : a i • e i = 0 := norm_le_zero_iff.mp h2
  have h4 : a i = 0 := (smul_eq_zero.mp h3).resolve_right (h.1 i)
  simpa only [a, hi, ite_true] using h4

lemma IsBasic.one_le {C : ℝ} {e : ℕ → X} (h : IsBasic C e) : 1 ≤ C := by
  have h1 := h.2 (fun _ => 1) 1 1 le_rfl
  simp only [Finset.sum_range_one, one_smul] at h1
  have h2 : 0 < ‖e 0‖ := norm_pos_iff.mpr (h.1 0)
  by_contra hC
  push Not at hC
  nlinarith

open scoped Classical in
lemma single_eq {β : Type*} (i j : β) :
    Finsupp.single j (1 : ℝ) i = (Pi.single j (1 : ℝ) : β → ℝ) i := by
  rcases eq_or_ne i j with rfl | h
  · simp
  · simp [h]

theorem IsBasic.exists_schauderBasis {C : ℝ} {e : ℕ → X} (h : IsBasic C e) :
    ∃ b : SchauderBasis ℝ (Submodule.span ℝ (range e)).topologicalClosure,
      (∀ n, ((b n : (Submodule.span ℝ (range e)).topologicalClosure) : X) = e n) ∧
        ∀ n, ‖b.proj n‖ ≤ C := by
  have hli := h.linearIndependent
  have hC : 0 ≤ C := zero_le_one.trans h.one_le
  set S := Submodule.span ℝ (range e) with hS
  have hrep : ∀ x : S, ∃ n₀, ∀ n ≥ n₀,
      (x : X) = ∑ j ∈ Finset.range n, hli.repr x j • e j := by
    intro x
    obtain ⟨n₀, hn₀⟩ := (hli.repr x).support.exists_nat_subset_range
    refine ⟨n₀, fun n hn => ?_⟩
    have h1 := hli.linearCombination_repr x
    rw [Finsupp.linearCombination_apply, Finsupp.sum] at h1
    have h2 : (∑ j ∈ (hli.repr x).support, hli.repr x j • e j) =
        ∑ j ∈ Finset.range n, hli.repr x j • e j := by
      refine Finset.sum_subset (hn₀.trans (Finset.range_mono hn)) fun j _ hj => ?_
      rw [Finsupp.notMem_support_iff.mp hj, zero_smul]
    exact h1.symm.trans h2
  have hbd : ∀ i, ∀ x : S,
      ‖((Finsupp.lapply i : (ℕ →₀ ℝ) →ₗ[ℝ] ℝ) ∘ₗ hli.repr) x‖ ≤ 2 * C / ‖e i‖ * ‖x‖ := by
    intro i x
    obtain ⟨n₀, hn₀⟩ := hrep x
    have h1 := hn₀ (max n₀ (i + 1)) (le_max_left _ _)
    have h2 := h.term_le (hli.repr x)
      (lt_of_lt_of_le (Nat.lt_succ_self i) (le_max_right n₀ (i + 1)))
    rw [← h1, norm_smul] at h2
    rw [div_mul_eq_mul_div, le_div_iff₀ (norm_pos_iff.mpr (h.1 i))]
    exact h2
  have hf : ∀ i, ∃ f : X →L[ℝ] ℝ, ∀ x : S, f x = hli.repr x i := by
    intro i
    obtain ⟨f, hf, -⟩ := exists_extension_norm_eq (𝕜 := ℝ) S (LinearMap.mkContinuous _ _ (hbd i))
    exact ⟨f, fun x => hf x⟩
  choose f hf using hf
  have hPS : ∀ n, ∀ x : S,
      ∑ i ∈ Finset.range n, f i x • e i = ∑ i ∈ Finset.range n, hli.repr x i • e i :=
    fun n x => Finset.sum_congr rfl fun i _ => by rw [hf]
  have hPY : ∀ n, ∀ x ∈ S.topologicalClosure,
      ‖∑ i ∈ Finset.range n, f i x • e i‖ ≤ C * ‖x‖ := by
    intro n x hx
    have hcl : IsClosed {x : X | ‖∑ i ∈ Finset.range n, f i x • e i‖ ≤ C * ‖x‖} :=
      isClosed_le (by fun_prop) (by fun_prop)
    refine closure_minimal (fun y hy => ?_) hcl hx
    obtain ⟨n₀, hn₀⟩ := hrep ⟨y, hy⟩
    have h1 := h.2 (hli.repr ⟨y, hy⟩) n (max n₀ n) (le_max_right _ _)
    rw [← hn₀ _ (le_max_left _ _), ← hPS n ⟨y, hy⟩] at h1
    exact h1
  have hconv : ∀ x ∈ S.topologicalClosure,
      Tendsto (fun n => ∑ i ∈ Finset.range n, f i x • e i) atTop (𝓝 x) := by
    intro x hx
    rw [Metric.tendsto_atTop]
    intro ε hε
    obtain ⟨y, hy, hxy⟩ := Metric.mem_closure_iff.mp hx (ε / (C + 1)) (by positivity)
    obtain ⟨n₀, hn₀⟩ := hrep ⟨y, hy⟩
    refine ⟨n₀, fun n hn => ?_⟩
    have h1 : ∑ i ∈ Finset.range n, f i y • e i = y := by
      rw [hPS n ⟨y, hy⟩, ← hn₀ n hn]
    have h2 := hPY n (x - y) (S.topologicalClosure.sub_mem hx (S.le_topologicalClosure hy))
    have h3 : ∑ i ∈ Finset.range n, f i (x - y) • e i =
        ∑ i ∈ Finset.range n, f i x • e i - y := by
      conv_rhs => rw [← h1]
      rw [← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun i _ => by rw [map_sub, sub_smul]
    rw [dist_eq_norm] at hxy ⊢
    rw [h3] at h2
    have h4 : ∑ i ∈ Finset.range n, f i x • e i - x =
        (∑ i ∈ Finset.range n, f i x • e i - y) - (x - y) := by abel
    rw [h4]
    rw [lt_div_iff₀ (by positivity)] at hxy
    calc _ ≤ ‖∑ i ∈ Finset.range n, f i x • e i - y‖ + ‖x - y‖ := norm_sub_le _ _
      _ < ε := by linarith
  have heY : ∀ i, e i ∈ S.topologicalClosure :=
    fun i => S.le_topologicalClosure (Submodule.subset_span ⟨i, rfl⟩)
  let b : SchauderBasis ℝ S.topologicalClosure :=
    { basis := fun i => ⟨e i, heY i⟩
      coord := fun i => (f i).comp S.topologicalClosure.subtypeL
      ortho := fun i j => by
        have h1 := hf i ⟨e j, Submodule.subset_span ⟨j, rfl⟩⟩
        rw [hli.repr_eq_single j ⟨e j, Submodule.subset_span ⟨j, rfl⟩⟩ rfl] at h1
        change f i (e j) = _
        exact h1.trans (single_eq i j)
      expansion := fun x => by
        rw [HasSum, SummationFilter.conditional_filter_eq_map_range, tendsto_map'_iff,
          tendsto_subtype_rng]
        refine (hconv x x.2).congr fun n => ?_
        simp [Function.comp] }
  refine ⟨b, fun n => rfl, fun n => ?_⟩
  refine ContinuousLinearMap.opNorm_le_bound _ hC fun x => ?_
  have h1 : ((b.proj n x : S.topologicalClosure) : X) = ∑ i ∈ Finset.range n, f i x • e i := by
    rw [SchauderBasis.proj_apply]
    simp [b]
  rw [← Submodule.norm_coe, h1]
  exact hPY n x x.2

/-- condition (R3) of Section 1.2, which is equivalent to the RNP: every nonempty bounded set has slices of
arbitrarily small diameter -/
def SmallSlices (X : Type u) [NormedAddCommGroup X] [NormedSpace ℝ X] : Prop :=
  ∀ A : Set X, A.Nonempty → Bornology.IsBounded A → ∀ ε : ℝ, 0 < ε →
    ∃ (f : X →L[ℝ] ℝ) (a : ℝ), 0 < a ∧ Metric.diam {x | x ∈ A ∧ sSup (f '' A) - a < f x} < ε

/-- RNP ⇒ PCP -/
lemma SmallSlices.pcp (h : SmallSlices X) : PCP X := by
  intro A hne hb ε hε
  obtain ⟨f, a, ha, hd⟩ := h A hne hb ε hε
  refine ⟨{x | sSup (f '' A) - a < f x}, ?_, ?_, ?_⟩
  · have h2 : Continuous fun y : WeakSpace ℝ X => f ((toWeakSpace ℝ X).symm y) :=
      WeakBilin.eval_continuous (topDualPairing ℝ X).flip f
    exact isOpen_lt continuous_const h2
  · obtain ⟨_, ⟨x, hx, rfl⟩, h3⟩ :=
      exists_lt_of_lt_csSup (hne.image f) (sub_lt_self (sSup (f '' A)) ha)
    exact ⟨x, h3, hx⟩
  · rw [inter_comm]
    exact hd

/-- **Theorem 2** of the paper with Mathlib's Schauder bases: a real Banach space that fails the CPCP has a
closed subspace that fails the PCP, and hence the RNP (in the form (R3)), and has a Schauder basis whose partial
sum projections have norm at most 58. -/
theorem theorem2_schauder [CompleteSpace X] (hR : RosenthalBFT.{u}) (hX : ¬ CPCP X) :
    ∃ (Y : Submodule ℝ X) (b : SchauderBasis ℝ Y),
      IsClosed (Y : Set X) ∧ (∀ n, ‖b.proj n‖ ≤ 58) ∧ ¬ PCP Y ∧ ¬ SmallSlices Y := by
  obtain ⟨e, he, hP⟩ := theorem2 hR hX
  obtain ⟨b, -, hb⟩ := he.exists_schauderBasis
  exact ⟨_, b, Submodule.isClosed_topologicalClosure _, hb, hP, fun h => hP h.pcp⟩

/-- The first part of Remark 19 in the same form. -/
theorem remark19_schauder [CompleteSpace X] (hR : RosenthalBFT.{u}) (hX : ¬ ContainsL1 X)
    (hP : ¬ PCP X) :
    ∃ (Y : Submodule ℝ X) (b : SchauderBasis ℝ Y),
      IsClosed (Y : Set X) ∧ (∀ n, ‖b.proj n‖ ≤ 58) ∧ ¬ PCP Y := by
  obtain ⟨e, he, hP⟩ := remark19 hR hX hP
  obtain ⟨b, -, hb⟩ := he.exists_schauderBasis
  exact ⟨_, b, Submodule.isClosed_topologicalClosure _, hb, hP⟩

end P003

#print axioms P003.theorem2_schauder
#print axioms P003.remark19_schauder
