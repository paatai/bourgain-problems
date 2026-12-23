import Mathlib
import RNPProd
import Final2

/-!
A bounded set without small slices gives a bounded martingale that is not a Cauchy sequence in `L₁`.
So the RNP implies the condition (R3) of Section 1.2 (`SmallSlices`).
-/

set_option autoImplicit false

open MeasureTheory Set Filter Topology
open scoped ENNReal

namespace P003

universe u

variable {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X]

/-- points of the closed convex hull are limits of finite convex combinations -/
lemma exists_convex_comb {B : Set X} {x : X} (hx : x ∈ closure (convexHull ℝ B)) {ρ : ℝ} (hρ : 0 < ρ) :
    ∃ (K : ℕ) (l : ℕ → ℝ) (y : ℕ → X), (∀ j, 0 ≤ l j) ∧ ∑ j ∈ Finset.range K, l j = 1 ∧
      (∀ j, y j ∈ B) ∧ ‖∑ j ∈ Finset.range K, l j • y j - x‖ ≤ ρ := by
  obtain ⟨z, hz, hxz⟩ := Metric.mem_closure_iff.mp hx ρ hρ
  obtain ⟨b, hb⟩ := convexHull_nonempty_iff.mp ⟨z, hz⟩
  obtain ⟨ι, _, w, v, hw0, hw1, hv, hvz⟩ := mem_convexHull_iff_exists_fintype.mp hz
  let e := Fintype.equivFin ι
  refine ⟨Fintype.card ι, fun j => if h : j < Fintype.card ι then w (e.symm ⟨j, h⟩) else 0,
    fun j => if h : j < Fintype.card ι then v (e.symm ⟨j, h⟩) else b, fun j => ?_, ?_, fun j => ?_, ?_⟩
  · dsimp only
    split_ifs
    · exact hw0 _
    · exact le_rfl
  · rw [Finset.sum_range]
    simp only [Fin.is_lt, dite_true, Fin.eta]
    rw [e.symm.sum_comp w, hw1]
  · dsimp only
    split_ifs
    · exact hv _
    · exact hb
  · rw [Finset.sum_range]
    simp only [Fin.is_lt, dite_true, Fin.eta]
    rw [e.symm.sum_comp fun i => w i • v i, hvz, ← dist_eq_norm, dist_comm]
    exact hxz.le

/-- a set without small slices -/
lemma exists_bush (h : ¬ SmallSlices X) : ∃ (A : Set X) (C ε : ℝ), A.Nonempty ∧ 0 < ε ∧ (∀ x ∈ A, ‖x‖ ≤ C) ∧
    ∀ x ∈ A, x ∈ closure (convexHull ℝ {y | y ∈ A ∧ ε ≤ ‖y - x‖}) := by
  unfold SmallSlices at h
  push Not at h
  obtain ⟨A, hne, hb, ε, hε, h⟩ := h
  obtain ⟨C, hC⟩ := hb.exists_norm_le
  refine ⟨A, C, ε / 3, hne, by positivity, hC, fun x hx => ?_⟩
  by_contra hcl
  obtain ⟨f, u, h1, h2⟩ := geometric_hahn_banach_closed_point (convex_convexHull ℝ _).closure
    isClosed_closure hcl
  have hbdd : BddAbove (f '' A) := by
    refine ⟨‖f‖ * C, ?_⟩
    rintro _ ⟨y, hy, rfl⟩
    calc f y ≤ |f y| := le_abs_self _
      _ ≤ ‖f‖ * ‖y‖ := f.le_opNorm y
      _ ≤ ‖f‖ * C := by gcongr; exact hC y hy
  have h3 : f x ≤ sSup (f '' A) := le_csSup hbdd ⟨x, hx, rfl⟩
  have h4 := h f (sSup (f '' A) - u) (by linarith)
  have h5 : ∀ y ∈ {y | y ∈ A ∧ sSup (f '' A) - (sSup (f '' A) - u) < f y}, ‖y - x‖ ≤ ε / 3 := by
    rintro y ⟨hy, hy'⟩
    by_contra hlt
    have := h1 y (subset_closure (subset_convexHull ℝ _ ⟨hy, (not_le.mp hlt).le⟩))
    linarith
  have h6 := Metric.diam_le_of_forall_dist_le (show 0 ≤ 2 * (ε / 3) by positivity)
    fun y hy z hz => by
      calc dist y z ≤ dist y x + dist z x := dist_triangle_right _ _ _
        _ ≤ ε / 3 + ε / 3 := add_le_add (by rw [dist_eq_norm]; exact h5 y hy)
            (by rw [dist_eq_norm]; exact h5 z hz)
        _ = 2 * (ε / 3) := by ring
  linarith

section tree
variable {A : Set X} (x0 : A) (K : A → ℕ → ℕ) (l : A → ℕ → ℕ → ℝ) (y : A → ℕ → ℕ → A)

/-- the points of the tree; the nodes are the finite sequences of natural numbers -/
def pt : List ℕ → A
  | [] => x0
  | j :: s => y (pt s) s.length j

/-- the random path -/
def path : ℕ → (List ℕ → ℕ) → List ℕ
  | 0, _ => []
  | n + 1, ω => ω (path n ω) :: path n ω

lemma length_path (n : ℕ) (ω : List ℕ → ℕ) : (path n ω).length = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [path, ih]

lemma measurable_path (n : ℕ) (s : List ℕ) :
    MeasurableSet[cyl {t : List ℕ | t.length < n}] (path n ⁻¹' {s}) := by
  induction n generalizing s with
  | zero =>
    by_cases h : s = []
    · have : path 0 ⁻¹' {s} = univ := by ext ω; simp [path, h]
      rw [this]; exact @MeasurableSet.univ _ (_)
    · have : path 0 ⁻¹' {s} = ∅ := by ext ω; simp [path, Ne.symm h]
      rw [this]; exact @MeasurableSet.empty _ (_)
  | succ n ih =>
    cases s with
    | nil =>
      have : path (n + 1) ⁻¹' {[]} = ∅ := by ext ω; simp [path]
      rw [this]; exact @MeasurableSet.empty _ (_)
    | cons j t =>
      by_cases ht : t.length = n
      · have h1 : path (n + 1) ⁻¹' {j :: t} = path n ⁻¹' {t} ∩ (fun ω : List ℕ → ℕ => ω t) ⁻¹' {j} := by
          ext ω
          simp only [path, mem_preimage, mem_singleton_iff, List.cons.injEq, mem_inter_iff]
          constructor
          · rintro ⟨h1, h2⟩; exact ⟨h2, by rw [← h2]; exact h1⟩
          · rintro ⟨h1, h2⟩; exact ⟨by rw [h1]; exact h2, h1⟩
        rw [h1]
        refine @MeasurableSet.inter _ (_) _ _ (cyl_mono (fun s hs => Nat.lt_succ_of_lt hs) _ (ih t)) ?_
        exact measurable_cyl (I := {t : List ℕ | t.length < n + 1}) (i := t)
          (show t.length < n + 1 by omega) (measurableSet_singleton j)
      · have : path (n + 1) ⁻¹' {j :: t} = ∅ := by
          ext ω
          simp only [path, mem_preimage, mem_singleton_iff, List.cons.injEq, mem_empty_iff_false,
            iff_false, not_and]
          rintro _ rfl
          exact ht (length_path n ω)
        rw [this]; exact @MeasurableSet.empty _ (_)

end tree

/-- a bush in a bounded set contradicts the RNP -/
theorem not_RNP_of_bush [CompleteSpace X] {A : Set X} {C ε : ℝ} (hne : A.Nonempty) (hε : 0 < ε)
    (hC : ∀ x ∈ A, ‖x‖ ≤ C) (h : ∀ x ∈ A, x ∈ closure (convexHull ℝ {y | y ∈ A ∧ ε ≤ ‖y - x‖})) :
    ¬ RNP.{u, 0} X := by
  intro hR
  obtain ⟨x0, hx0⟩ := hne
  have h' : ∀ (x : A) (n : ℕ), ∃ (K : ℕ) (l : ℕ → ℝ) (y : ℕ → A), (∀ j, 0 ≤ l j) ∧
      ∑ j ∈ Finset.range K, l j = 1 ∧ (∀ j, ε ≤ ‖(y j : X) - x‖) ∧
      ‖∑ j ∈ Finset.range K, l j • (y j : X) - x‖ ≤ (1 / 2 : ℝ) ^ n := by
    intro x n
    obtain ⟨K, l, y, h1, h2, h3, h4⟩ := exists_convex_comb (h x x.2) (ρ := (1 / 2 : ℝ) ^ n) (by positivity)
    exact ⟨K, l, fun j => ⟨y j, (h3 j).1⟩, h1, h2, fun j => (h3 j).2, h4⟩
  choose K l y hl0 hl1 hy hyx using h'
  let p : List ℕ → A := pt ⟨x0, hx0⟩ y
  let μ : List ℕ → Measure ℕ := fun s => wt (K (p s) s.length) (l (p s) s.length)
  have hμ : ∀ s, IsProbabilityMeasure (μ s) := fun s => wt_prob (fun j _ => hl0 _ _ j) (hl1 _ _)
  let P := Measure.infinitePi μ
  let M : ℕ → (List ℕ → ℕ) → X := fun n ω => (p (path n ω) : X)
  let I : ℕ → Set (List ℕ) := fun n => {t | t.length < n}
  have hMM : ∀ n ω, M (n + 1) ω - M n ω =
      (y (p (path n ω)) n (ω (path n ω)) : X) - p (path n ω) := by
    intro n ω
    simp only [M, p, path, pt, length_path]
  have hsm : ∀ n, StronglyMeasurable[cyl (I n)] (M n) := by
    intro n
    let _ : MeasurableSpace (List ℕ) := ⊤
    have h1 : Measurable[cyl (I n)] (path n) := by
      refine @measurable_to_countable' _ _ _ _ (cyl (I n)) _ fun s => ?_
      exact measurable_path n s
    exact (StronglyMeasurable.of_discrete (f := fun s => (p s : X))).comp_measurable h1
  have hint : ∀ n, Integrable (M n) P := fun n =>
    Integrable.of_bound ((hsm n).mono (cyl_le _)).aestronglyMeasurable C
      (ae_of_all _ fun ω => hC _ (p _).2)
  have hcau := hR.cauchy P (fun n => cyl (I n)) (fun n m hnm => cyl_mono fun s hs => lt_of_lt_of_le hs hnm)
    (fun n => cyl_le _) (le_iSup_cyl fun s => ⟨s.length + 1, Nat.lt_succ_self _⟩) M hsm
    (C := C) (fun n ω => hC _ (p _).2) (ρ := fun n => (1 / 2 : ℝ) ^ n) (fun n => by positivity)
    (summable_geometric_of_lt_one (by norm_num) (by norm_num)) (by
      intro n B hB
      have hB' := cyl_le _ _ hB
      refine norm_setIntegral_le_of_partition ((hint (n + 1)).sub (hint n)) (path n)
        (fun s => cyl_le _ _ (measurable_path n s)) hB' fun s => ?_
      by_cases hs : s.length = n
      · have hBs : MeasurableSet[cyl (I n)] (B ∩ path n ⁻¹' {s}) :=
          @MeasurableSet.inter _ (_) _ _ hB (measurable_path n s)
        have h1 : ∫ ω in B ∩ path n ⁻¹' {s}, (M (n + 1) ω - M n ω) ∂P =
            ∫ ω in B ∩ path n ⁻¹' {s}, ((y (p s) n (ω s) : X) - p s) ∂P := by
          refine setIntegral_congr_fun (cyl_le _ _ hBs) fun ω hω => ?_
          have h2 : path n ω = s := hω.2
          simp only [hMM, h2]
        rw [show (∫ ω in B ∩ path n ⁻¹' {s}, (M (n + 1) - M n) ω ∂P) = _ from h1,
          setIntegral_coord μ (show s ∉ I n by simp [I, hs]) hBs
          (fun j => (y (p s) n j : X) - p s) (integrable_wt _)]
        have h3 : ∫ j, ((y (p s) n j : X) - p s) ∂(μ s) =
            ∑ j ∈ Finset.range (K (p s) n), l (p s) n j • (y (p s) n j : X) - p s := by
          simp only [μ]
          rw [integral_wt fun j _ => hl0 _ _ j, hs]
          simp only [smul_sub, Finset.sum_sub_distrib]
          rw [← Finset.sum_smul, hl1, one_smul]
        rw [h3, norm_smul, Real.norm_eq_abs, abs_of_nonneg measureReal_nonneg, mul_comm]
        gcongr
        exact hyx _ _
      · have h1 : path n ⁻¹' {s} = ∅ := by
          ext ω
          simp only [mem_preimage, mem_singleton_iff, mem_empty_iff_false, iff_false]
          rintro rfl
          exact hs (length_path n ω)
        simp [h1])
  obtain ⟨N, hN⟩ := hcau (ε / 2) (half_pos hε)
  have h1 := hN (N + 1) (Nat.le_succ N) N le_rfl
  have h2 : ∫ _ω, ε ∂P ≤ ∫ ω, ‖M (N + 1) ω - M N ω‖ ∂P := by
    refine integral_mono (integrable_const _) ((hint (N + 1)).sub (hint N)).norm fun ω => ?_
    simp only [hMM]
    exact hy _ _ _
  rw [integral_const, probReal_univ, one_smul] at h2
  linarith

/-- **RNP ⇒ (R3)** -/
theorem RNP.smallSlices [CompleteSpace X] (h : RNP.{u, 0} X) : SmallSlices X := by
  by_contra hS
  obtain ⟨A, C, ε, hne, hε, hC, hA⟩ := exists_bush hS
  exact not_RNP_of_bush hne hε hC hA h

end P003

#print axioms P003.RNP.smallSlices
