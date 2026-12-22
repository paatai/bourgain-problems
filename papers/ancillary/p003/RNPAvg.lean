import Mathlib
import RNPTree

/-!
Random dyadic averages on the tree (Section 4.1 of the paper).  For every node `s` and `i ∈ {0,1}` one child of `s` in the group `i` is
chosen at random with the weights `l s`; the choices are independent.  `mart n u` is the average of the points
of the `n`-th generation of the chosen dyadic subtree of `u`, minus the point of `u` (up to small corrections).
-/

set_option autoImplicit false

open MeasureTheory Set Filter Topology
open scoped ENNReal

namespace P003

universe u

variable {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X] {κ : ℝ}

lemma er_pos (hκ : 0 < κ) (s : ℕ) : 0 < er κ s := by unfold er; positivity
lemma er_succ (s : ℕ) : er κ (s + 1) = er κ s / 2 := by unfold er; rw [pow_succ]; ring
lemma er_anti (hκ : 0 < κ) {s t : ℕ} (h : s ≤ t) : er κ t ≤ er κ s := by
  unfold er
  have := pow_le_pow_of_le_one (by norm_num : (0 : ℝ) ≤ 1 / 2) (by norm_num) h
  gcongr
lemma er_le (hκ : 0 < κ) (s : ℕ) : er κ s ≤ κ / 64 := by
  have := er_anti hκ (Nat.zero_le s)
  simpa [er] using this

/-- a function on `ℕ^ι` that depends on finitely many coordinates only -/
lemma stronglyMeasurable_of_dep {ι : Type*} {Y : Type*} [TopologicalSpace Y] {I : Set ι} (hI : I.Finite)
    (f : (ι → ℕ) → Y) (h : ∀ ω ω', (∀ i ∈ I, ω i = ω' i) → f ω = f ω') : StronglyMeasurable[cyl I] f := by
  classical
  have : Finite I := hI
  let r : (ι → ℕ) → (I → ℕ) := fun ω i => ω i
  let e : (I → ℕ) → (ι → ℕ) := fun ρ i => if hi : i ∈ I then ρ ⟨i, hi⟩ else 0
  have h1 : f = (f ∘ e) ∘ r := by
    funext ω
    refine h _ _ fun i hi => ?_
    simp [e, r, hi]
  have h2 : Measurable[cyl I] r := by
    refine @Measurable.of_eval _ _ _ (cyl I) _ r fun i => ?_
    exact measurable_cyl i.2
  rw [h1]
  exact (StronglyMeasurable.of_discrete (f := f ∘ e)).comp_measurable h2

/-- the space of all choices -/
abbrev Om := ℕ × Bool → ℕ

namespace TreeData

variable (T : TreeData X κ)

/-- the children of `s` -/
def ch (s : ℕ) (i : Bool) (j : ℕ) : ℕ := T.a s + 2 * (j % T.K s) + i.toNat

lemma ch_ge (s : ℕ) (i : Bool) (j : ℕ) : T.a s ≤ T.ch s i j := by unfold ch; omega
lemma ch_lt (s : ℕ) (i : Bool) (j : ℕ) : T.ch s i j < T.a (s + 1) := by
  have h1 := Nat.mod_lt j (T.K1 s)
  have h2 := T.as s
  have h3 : i.toNat ≤ 1 := Bool.toNat_le i
  unfold ch; omega
lemma a_lt (s : ℕ) : T.a s < T.a (s + 1) := by
  have h1 := T.as s
  have h2 := T.K1 s
  omega
lemma a_strict : StrictMono T.a := strictMono_nat_of_lt_succ T.a_lt
lemma lt_a (s : ℕ) : s < T.a s := by
  induction s with
  | zero => rw [T.a0]; norm_num
  | succ s ih => have := T.a_lt s; omega
lemma lt_ch (s : ℕ) (i : Bool) (j : ℕ) : s < T.ch s i j := (T.lt_a s).trans_le (T.ch_ge s i j)

lemma it_strict (n : ℕ) : StrictMono (T.a^[n]) := T.a_strict.iterate n
lemma it_ge (n u : ℕ) : u + n ≤ T.a^[n] u := by
  induction n generalizing u with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply]
    have h1 := ih (T.a u)
    have h2 := T.lt_a u
    omega
lemma it_ch_ge (n u : ℕ) (i : Bool) (j : ℕ) : T.a^[n + 1] u ≤ T.a^[n] (T.ch u i j) := by
  rw [Function.iterate_succ_apply]
  exact (T.it_strict n).monotone (T.ch_ge u i j)
lemma it_ch_lt (n u : ℕ) (i : Bool) (j : ℕ) : T.a^[n] (T.ch u i j + 1) ≤ T.a^[n + 1] (u + 1) := by
  rw [Function.iterate_succ_apply]
  exact (T.it_strict n).monotone (T.ch_lt u i j)
lemma it_next (n u : ℕ) : T.a^[n] (u + 1) ≤ T.a^[n + 1] u := by
  rw [Function.iterate_succ_apply]
  exact (T.it_strict n).monotone (T.lt_a u)
lemma it_mono {n m : ℕ} (h : n ≤ m) (u : ℕ) : T.a^[n] u ≤ T.a^[m] u := by
  induction m, h using Nat.le_induction with
  | base => exact le_rfl
  | succ m _ ih => exact ih.trans (((T.it_strict m) (Nat.lt_succ_self u)).le.trans (T.it_next m u))

/-- the child of `s` in the group `i` that is chosen by `ω` -/
def cc (ω : Om) (s : ℕ) (i : Bool) : ℕ := T.ch s i (ω (s, i))

lemma cc_ne (ω : Om) (s : ℕ) : T.cc ω s false ≠ T.cc ω s true := by
  simp only [cc, ch, Bool.toNat_false, Bool.toNat_true]
  omega

/-- the increments of the averages -/
noncomputable def inc : ℕ → ℕ → Om → X
  | 0, u, ω => (1 / 2 : ℝ) • (T.d u (T.cc ω u false) + T.d u (T.cc ω u true))
  | n + 1, u, ω => (1 / 2 : ℝ) • (inc n (T.cc ω u false) ω + inc n (T.cc ω u true) ω)

/-- the part of the increment that belongs to the children of the node `s` -/
noncomputable def prt : ℕ → ℕ → Om → ℕ → X
  | 0, u, ω, s => if s = u then (1 / 2 : ℝ) • (T.d u (T.cc ω u false) + T.d u (T.cc ω u true)) else 0
  | n + 1, u, ω, s => (1 / 2 : ℝ) • (prt n (T.cc ω u false) ω s + prt n (T.cc ω u true) ω s)

/-- the averages -/
noncomputable def mart (n u : ℕ) (ω : Om) : X := ∑ k ∈ Finset.range n, T.inc k u ω

/-- the averages of the points `x` -/
noncomputable def xav : ℕ → ℕ → Om → X
  | 0, u, _ => T.x u
  | n + 1, u, ω => (1 / 2 : ℝ) • (xav n (T.cc ω u false) ω + xav n (T.cc ω u true) ω)

lemma mart_succ (n u : ℕ) (ω : Om) : T.mart (n + 1) u ω =
    (1 / 2 : ℝ) • ((T.d u (T.cc ω u false) + T.mart n (T.cc ω u false) ω) +
      (T.d u (T.cc ω u true) + T.mart n (T.cc ω u true) ω)) := by
  simp only [mart]
  rw [Finset.sum_range_succ']
  simp only [inc]
  rw [← Finset.smul_sum, ← smul_add, Finset.sum_add_distrib]
  congr 1
  abel

lemma norm_half_le {v w : X} {C : ℝ} (hv : ‖v‖ ≤ C) (hw : ‖w‖ ≤ C) : ‖(1 / 2 : ℝ) • (v + w)‖ ≤ C := by
  rw [norm_smul, Real.norm_eq_abs, abs_of_pos (by norm_num : (0 : ℝ) < 1 / 2)]
  have := norm_add_le v w
  linarith

lemma xav_mem (n u : ℕ) (ω : Om) : T.xav n u ω ∈ T.Q u := by
  induction n generalizing u with
  | zero => exact T.xQ u
  | succ n ih =>
    have h1 : ∀ i, T.xav n (T.cc ω u i) ω ∈ T.Q u := fun i =>
      T.Qch u _ (T.ch_ge u i _) (T.ch_lt u i _) (ih _)
    have := T.Qc u (h1 false) (h1 true) (by norm_num : (0 : ℝ) ≤ 1 / 2) (by norm_num : (0 : ℝ) ≤ 1 / 2)
      (by norm_num)
    rwa [← smul_add] at this

lemma xav_norm (n u : ℕ) (ω : Om) : ‖T.xav n u ω‖ ≤ 1 := by
  induction n generalizing u with
  | zero => exact T.x1 u
  | succ n ih => exact norm_half_le (ih _) (ih _)

lemma mart_xav (n u : ℕ) (ω : Om) : ‖T.mart n u ω + T.x u - T.xav n u ω‖ ≤ 2 * er κ u := by
  have hκ := T.κ0
  induction n generalizing u with
  | zero => simpa [mart, xav] using (er_pos hκ u).le
  | succ n ih =>
    have h1 : T.mart (n + 1) u ω + T.x u - T.xav (n + 1) u ω =
        (1 / 2 : ℝ) • (((T.d u (T.cc ω u false) - (T.x (T.cc ω u false) - T.x u)) +
          (T.mart n (T.cc ω u false) ω + T.x (T.cc ω u false) - T.xav n (T.cc ω u false) ω)) +
        ((T.d u (T.cc ω u true) - (T.x (T.cc ω u true) - T.x u)) +
          (T.mart n (T.cc ω u true) ω + T.x (T.cc ω u true) - T.xav n (T.cc ω u true) ω))) := by
      rw [mart_succ]
      simp only [xav]
      module
    rw [h1]
    have h2 : ∀ i, ‖(T.d u (T.cc ω u i) - (T.x (T.cc ω u i) - T.x u)) +
        (T.mart n (T.cc ω u i) ω + T.x (T.cc ω u i) - T.xav n (T.cc ω u i) ω)‖ ≤ 2 * er κ u := by
      intro i
      have h3 := T.dx u (T.cc ω u i) (T.ch_ge u i _) (T.ch_lt u i _)
      have h4 := ih (T.cc ω u i)
      have h5 : er κ (T.cc ω u i) ≤ er κ (u + 1) := er_anti hκ (T.lt_ch u i _)
      rw [er_succ] at h5
      calc _ ≤ _ := norm_add_le _ _
        _ ≤ er κ u + 2 * er κ (T.cc ω u i) := add_le_add h3 h4
        _ ≤ _ := by linarith
    exact norm_half_le (h2 false) (h2 true)

include T in
lemma er_small (s : ℕ) : er κ s ≤ 1 / 32 := by
  have h1 := er_le T.κ0 s
  have h2 := T.κ2
  linarith

lemma mart_norm (n u : ℕ) (ω : Om) : ‖T.mart n u ω‖ ≤ 3 := by
  have h1 := T.mart_xav n u ω
  have h2 := T.er_small u
  have h3 : T.mart n u ω = (T.mart n u ω + T.x u - T.xav n u ω) - T.x u + T.xav n u ω := by abel
  rw [h3]
  calc _ ≤ _ := norm_add_le _ _
    _ ≤ (2 * er κ u + 1) + 1 := add_le_add ((norm_sub_le _ _).trans (add_le_add h1 (T.x1 u))) (T.xav_norm n u ω)
    _ ≤ 3 := by linarith

lemma inc_eq (n u : ℕ) (ω : Om) : T.inc n u ω = T.mart (n + 1) u ω - T.mart n u ω := by
  simp [mart, Finset.sum_range_succ]

lemma inc_norm (n u : ℕ) (ω : Om) : ‖T.inc n u ω‖ ≤ 6 := by
  rw [inc_eq]
  calc _ ≤ _ := norm_sub_le _ _
    _ ≤ 3 + 3 := add_le_add (T.mart_norm _ _ _) (T.mart_norm _ _ _)
    _ = 6 := by norm_num

lemma d_norm (u : ℕ) (ω : Om) (i : Bool) : ‖T.d u (T.cc ω u i)‖ ≤ 4 := by
  have h3 := T.dx u (T.cc ω u i) (T.ch_ge u i _) (T.ch_lt u i _)
  have h2 := T.er_small u
  have h1 : T.d u (T.cc ω u i) = (T.d u (T.cc ω u i) - (T.x (T.cc ω u i) - T.x u)) +
      (T.x (T.cc ω u i) - T.x u) := by abel
  rw [h1]
  calc _ ≤ _ := norm_add_le _ _
    _ ≤ er κ u + (1 + 1) := add_le_add h3 ((norm_sub_le _ _).trans (add_le_add (T.x1 _) (T.x1 _)))
    _ ≤ 4 := by linarith

/-! ### The parts of the increments -/

lemma prt_mem (n u : ℕ) (ω : Om) (s : ℕ) : T.prt n u ω s ∈ T.U (2 * s) := by
  induction n generalizing u with
  | zero =>
    simp only [prt]
    split_ifs with h
    · subst h
      exact Submodule.smul_mem _ _ (Submodule.add_mem _ (T.dU s _ (T.ch_ge s _ _) (T.ch_lt s _ _))
        (T.dU s _ (T.ch_ge s _ _) (T.ch_lt s _ _)))
    · exact Submodule.zero_mem _
  | succ n ih => exact Submodule.smul_mem _ _ (Submodule.add_mem _ (ih _) (ih _))

lemma prt_supp (n u : ℕ) (ω : Om) (s : ℕ) (h : T.prt n u ω s ≠ 0) :
    T.a^[n] u ≤ s ∧ s < T.a^[n] (u + 1) := by
  induction n generalizing u with
  | zero =>
    simp only [prt, ne_eq, ite_eq_right_iff, Classical.not_imp] at h
    simp [h.1]
  | succ n ih =>
    have h1 : ∃ i, T.prt n (T.cc ω u i) ω s ≠ 0 := by
      by_contra hcon
      push Not at hcon
      exact h (by simp only [prt]; rw [hcon false, hcon true]; simp)
    obtain ⟨i, hi⟩ := h1
    obtain ⟨h2, h3⟩ := ih _ hi
    exact ⟨(T.it_ch_ge n u i _).trans h2, h3.trans_le (T.it_ch_lt n u i _)⟩

lemma prt_sum (n u : ℕ) (ω : Om) (S : Finset ℕ)
    (hS : ∀ s, T.a^[n] u ≤ s → s < T.a^[n] (u + 1) → s ∈ S) : ∑ s ∈ S, T.prt n u ω s = T.inc n u ω := by
  induction n generalizing u with
  | zero =>
    have : u ∈ S := hS u le_rfl (Nat.lt_succ_self u)
    simp only [prt, inc]
    rw [Finset.sum_ite_eq' S u]
    simp [this]
  | succ n ih =>
    simp only [prt, inc]
    rw [← Finset.smul_sum, Finset.sum_add_distrib]
    have h1 : ∀ i, ∑ s ∈ S, T.prt n (T.cc ω u i) ω s = T.inc n (T.cc ω u i) ω := fun i =>
      ih _ fun s h2 h3 => hS s ((T.it_ch_ge n u i _).trans h2) (h3.trans_le (T.it_ch_lt n u i _))
    rw [h1, h1]

lemma prt_norm (n u : ℕ) (ω : Om) (s : ℕ) : ‖T.prt n u ω s‖ ≤ 4 * (1 / 2) ^ n := by
  induction n generalizing u with
  | zero =>
    simp only [prt]
    split_ifs
    · simpa using norm_half_le (T.d_norm u ω false) (T.d_norm u ω true)
    · simp
  | succ n ih =>
    have h1 : T.prt n (T.cc ω u false) ω s = 0 ∨ T.prt n (T.cc ω u true) ω s = 0 := by
      by_contra hcon
      push Not at hcon
      obtain ⟨h2, h3⟩ := T.prt_supp n _ ω s hcon.1
      obtain ⟨h4, h5⟩ := T.prt_supp n _ ω s hcon.2
      rcases Nat.lt_or_gt_of_ne (T.cc_ne ω u) with h | h
      · have := (T.it_strict n).monotone (show T.cc ω u false + 1 ≤ T.cc ω u true from h)
        omega
      · have := (T.it_strict n).monotone (show T.cc ω u true + 1 ≤ T.cc ω u false from h)
        omega
    have h2 : ‖T.prt n (T.cc ω u false) ω s + T.prt n (T.cc ω u true) ω s‖ ≤ 4 * (1 / 2) ^ n := by
      rcases h1 with h | h
      · rw [h, zero_add]; exact ih _
      · rw [h, add_zero]; exact ih _
    simp only [prt]
    rw [norm_smul, Real.norm_eq_abs, abs_of_pos (by norm_num : (0 : ℝ) < 1 / 2), pow_succ]
    linarith

lemma inc_mem (n u : ℕ) (ω : Om) :
    T.inc n u ω ∈ RU T.U (2 * T.a^[n] u) (2 * T.a^[n] (u + 1)) := by
  rw [← T.prt_sum n u ω (Finset.Ico (T.a^[n] u) (T.a^[n] (u + 1)))
    fun s h1 h2 => Finset.mem_Ico.mpr ⟨h1, h2⟩]
  refine Submodule.sum_mem _ fun s hs => ?_
  obtain ⟨h1, h2⟩ := Finset.mem_Ico.mp hs
  exact le_RU T.U (by omega) (by omega) (T.prt_mem n u ω s)

lemma mart_mem (n u : ℕ) (ω : Om) : T.mart n u ω ∈ RU T.U (2 * u) (2 * T.a^[n] (u + 1)) := by
  refine Submodule.sum_mem _ fun k hk => ?_
  have hk := Finset.mem_range.mp hk
  refine RU_mono T.U ?_ ?_ (T.inc_mem k u ω)
  · have := T.it_ge k u; omega
  · have := T.it_mono hk.le (u + 1); omega

/-! ### Dependence on the coordinates -/

lemma prt_dep (n u : ℕ) (ω ω' : Om) (h : ∀ s < T.a^[n] (u + 1), ∀ i, ω (s, i) % T.K s = ω' (s, i) % T.K s) :
    T.prt n u ω = T.prt n u ω' := by
  have hu : u < T.a^[n] (u + 1) := by have := T.it_ge n (u + 1); omega
  have hc : ∀ i, T.cc ω u i = T.cc ω' u i := fun i => by simp only [cc, ch]; rw [h u hu i]
  induction n generalizing u with
  | zero => funext s; simp only [prt]; rw [hc, hc]
  | succ n ih =>
    have h1 : ∀ i, T.prt n (T.cc ω u i) ω = T.prt n (T.cc ω' u i) ω' := by
      intro i
      rw [← hc i]
      have h2 : ∀ s < T.a^[n] (T.cc ω u i + 1), ∀ i, ω (s, i) % T.K s = ω' (s, i) % T.K s :=
        fun s hs => h s (hs.trans_le (T.it_ch_lt n u i _))
      have hu' : T.cc ω u i < T.a^[n] (T.cc ω u i + 1) := by have := T.it_ge n (T.cc ω u i + 1); omega
      exact ih _ h2 hu' fun j => by
        change T.ch (T.cc ω u i) j _ = T.ch (T.cc ω u i) j _
        unfold ch
        rw [h2 _ hu' j]
    funext s
    simp only [prt]
    rw [h1, h1]

lemma inc_dep (n u : ℕ) (ω ω' : Om) (h : ∀ s < T.a^[n] (u + 1), ∀ i, ω (s, i) = ω' (s, i)) :
    T.inc n u ω = T.inc n u ω' := by
  rw [← T.prt_sum n u ω (Finset.Ico (T.a^[n] u) (T.a^[n] (u + 1))) fun s h1 h2 => Finset.mem_Ico.mpr ⟨h1, h2⟩,
    ← T.prt_sum n u ω' (Finset.Ico (T.a^[n] u) (T.a^[n] (u + 1))) fun s h1 h2 => Finset.mem_Ico.mpr ⟨h1, h2⟩,
    T.prt_dep n u ω ω' fun s hs i => by rw [h s hs i]]

/-- the coordinates of the nodes `s < m` -/
def crd (m : ℕ) : Set (ℕ × Bool) := {p | p.1 < m}

lemma crd_finite (m : ℕ) : (crd m).Finite := by
  have : crd m = (Iio m) ×ˢ (univ : Set Bool) := by ext p; simp [crd]
  rw [this]
  exact (finite_Iio m).prod finite_univ

lemma crd_mono {m n : ℕ} (h : m ≤ n) : crd m ⊆ crd n := fun p (hp : p.1 < m) => lt_of_lt_of_le hp h

lemma inc_meas (n u : ℕ) : StronglyMeasurable[cyl (crd (T.a^[n] (u + 1)))] (T.inc n u) :=
  stronglyMeasurable_of_dep (crd_finite _) _ fun ω ω' h => T.inc_dep n u ω ω' fun s hs i => h (s, i) hs

lemma mart_meas (n u : ℕ) : StronglyMeasurable[cyl (crd (T.a^[n] u))] (T.mart n u) := by
  refine stronglyMeasurable_of_dep (crd_finite _) _ fun ω ω' h => Finset.sum_congr rfl fun k hk => ?_
  refine T.inc_dep k u ω ω' fun s hs i => h (s, i) (hs.trans_le ?_)
  exact (T.it_next k u).trans (T.it_mono (Finset.mem_range.mp hk) u)

/-! ### The measure -/

/-- the distribution of the choice for the coordinate `(s,i)` -/
noncomputable def mu (p : ℕ × Bool) : Measure ℕ := wt (T.K p.1) (T.l p.1)

instance (p : ℕ × Bool) : IsProbabilityMeasure (T.mu p) := wt_prob (fun j _ => T.l0 _ j) (T.l1 _)

/-- the probability measure on the space of the choices -/
noncomputable def PP : Measure Om := Measure.infinitePi T.mu

instance : IsProbabilityMeasure T.PP := inferInstanceAs (IsProbabilityMeasure (Measure.infinitePi T.mu))

lemma inc_int (n u : ℕ) : Integrable (T.inc n u) T.PP :=
  Integrable.of_bound ((T.inc_meas n u).mono (cyl_le _)).aestronglyMeasurable 6 (ae_of_all _ (T.inc_norm n u))

lemma mart_int (n u : ℕ) : Integrable (T.mart n u) T.PP :=
  Integrable.of_bound ((T.mart_meas n u).mono (cyl_le _)).aestronglyMeasurable 3 (ae_of_all _ (T.mart_norm n u))

lemma bar_d (s : ℕ) (i : Bool) :
    ‖∑ j ∈ Finset.range (T.K s), T.l s j • T.d s (T.ch s i j)‖ ≤ 2 * er κ s := by
  have hi : i.toNat < 2 := by have := Bool.toNat_le i; omega
  have hc : ∀ j ∈ Finset.range (T.K s), T.ch s i j = T.a s + 2 * j + i.toNat := fun j hj => by
    unfold ch; rw [Nat.mod_eq_of_lt (Finset.mem_range.mp hj)]
  have h1 : ∑ j ∈ Finset.range (T.K s), T.l s j • T.d s (T.ch s i j) =
      ∑ j ∈ Finset.range (T.K s), T.l s j • (T.d s (T.ch s i j) - (T.x (T.ch s i j) - T.x s)) +
        (∑ j ∈ Finset.range (T.K s), T.l s j • T.x (T.a s + 2 * j + i.toNat) - T.x s) := by
    have h2 : ∑ j ∈ Finset.range (T.K s), T.l s j • T.x (T.a s + 2 * j + i.toNat) - T.x s =
        ∑ j ∈ Finset.range (T.K s), T.l s j • (T.x (T.ch s i j) - T.x s) := by
      simp only [smul_sub, Finset.sum_sub_distrib]
      rw [← Finset.sum_smul, T.l1, one_smul]
      congr 1
      exact Finset.sum_congr rfl fun j hj => by rw [hc j hj]
    rw [h2, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [← smul_add]; congr 1; abel
  rw [h1]
  have h3 : ‖∑ j ∈ Finset.range (T.K s), T.l s j • (T.d s (T.ch s i j) - (T.x (T.ch s i j) - T.x s))‖ ≤
      er κ s := by
    calc _ ≤ ∑ j ∈ Finset.range (T.K s), ‖T.l s j • (T.d s (T.ch s i j) - (T.x (T.ch s i j) - T.x s))‖ :=
          norm_sum_le _ _
      _ ≤ ∑ j ∈ Finset.range (T.K s), T.l s j * er κ s := by
          refine Finset.sum_le_sum fun j _ => ?_
          rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg (T.l0 s j)]
          exact mul_le_mul_of_nonneg_left (T.dx s _ (T.ch_ge s i j) (T.ch_lt s i j)) (T.l0 s j)
      _ = er κ s := by rw [← Finset.sum_mul, T.l1, one_mul]
  calc _ ≤ _ := norm_add_le _ _
    _ ≤ er κ s + er κ s := add_le_add h3 (T.bar s _ hi)
    _ = _ := by ring

/-- **the conditional mean of an increment is small** -/
lemma cond_mean [CompleteSpace X] (n v : ℕ) (A : Set Om) (hA : MeasurableSet[cyl (crd (T.a^[n] v))] A) :
    ‖∫ ω in A, T.inc n v ω ∂T.PP‖ ≤ 2 * er κ (v + n) * T.PP.real A := by
  have hκ := T.κ0
  -- two halves
  have half : ∀ (f : Bool → Om → X) (C : ℝ), (∀ i, Integrable (f i) T.PP) →
      (∀ i, ‖∫ ω in A, f i ω ∂T.PP‖ ≤ C) →
      ‖∫ ω in A, (1 / 2 : ℝ) • (f false ω + f true ω) ∂T.PP‖ ≤ C := by
    intro f C hf hC
    rw [integral_smul, integral_add (hf _).integrableOn (hf _).integrableOn]
    exact norm_half_le (hC _) (hC _)
  induction n generalizing v A with
  | zero =>
    have hint : ∀ i, Integrable (fun ω : Om => T.d v (T.cc ω v i)) T.PP := fun i =>
      Integrable.of_bound (((stronglyMeasurable_of_dep (I := {(v, i)}) (finite_singleton _)
        (fun ω : Om => T.d v (T.cc ω v i)) fun ω ω' h => by
          simp only [cc]; rw [h (v, i) rfl]).mono (cyl_le _)).aestronglyMeasurable) 4
        (ae_of_all _ fun ω => T.d_norm v ω i)
    refine half (fun i ω => T.d v (T.cc ω v i)) _ hint fun i => ?_
    have h1 : ((v, i) : ℕ × Bool) ∉ crd (T.a^[0] v) := by simp [crd]
    have h2 := setIntegral_coord T.mu h1 hA (fun j => T.d v (T.ch v i j)) (integrable_wt _)
    have h3 : ∫ j, T.d v (T.ch v i j) ∂(T.mu (v, i)) =
        ∑ j ∈ Finset.range (T.K v), T.l v j • T.d v (T.ch v i j) :=
      integral_wt (fun j _ => T.l0 v j) _
    change ‖∫ ω in A, T.d v (T.ch v i (ω (v, i))) ∂(Measure.infinitePi T.mu)‖ ≤ _
    rw [h2, h3, norm_smul, Real.norm_eq_abs, abs_of_nonneg measureReal_nonneg, mul_comm, add_zero]
    exact mul_le_mul_of_nonneg_right (T.bar_d v i) measureReal_nonneg
  | succ n ih =>
    have hAm := cyl_le _ _ hA
    have hdep : ∀ i, StronglyMeasurable[cyl (crd (T.a^[n + 1] (v + 1)))]
        (fun ω : Om => T.inc n (T.cc ω v i) ω) := fun i =>
      stronglyMeasurable_of_dep (crd_finite _) _ fun ω ω' h => by
        have hv : v < T.a^[n + 1] (v + 1) := by have := T.it_ge (n + 1) (v + 1); omega
        have hc : T.cc ω v i = T.cc ω' v i := by simp only [cc]; rw [h (v, i) hv]
        rw [← hc]
        exact T.inc_dep n _ ω ω' fun s hs j => h (s, j) (hs.trans_le (T.it_ch_lt n v i _))
    have hint : ∀ i, Integrable (fun ω : Om => T.inc n (T.cc ω v i) ω) T.PP := fun i =>
      Integrable.of_bound ((hdep i).mono (cyl_le _)).aestronglyMeasurable 6
        (ae_of_all _ fun ω => T.inc_norm n _ ω)
    refine half (fun i ω => T.inc n (T.cc ω v i) ω) _ hint fun i => ?_
    have hπ : ∀ c, MeasurableSet[cyl {((v, i) : ℕ × Bool)}] ((fun ω : Om => T.cc ω v i) ⁻¹' {c}) := by
      intro c
      have h1 : Measurable[cyl {((v, i) : ℕ × Bool)}] fun ω : Om => T.ch v i (ω (v, i)) :=
        (measurable_of_countable (T.ch v i)).comp (measurable_cyl (mem_singleton _))
      exact h1 (measurableSet_singleton c)
    refine norm_setIntegral_le_of_partition (hint i) (fun ω => T.cc ω v i) (fun c => cyl_le _ _ (hπ c)) hAm
      fun c => ?_
    rcases (A ∩ (fun ω : Om => T.cc ω v i) ⁻¹' {c}).eq_empty_or_nonempty with h0 | ⟨ω₀, h0, h0'⟩
    · rw [h0]; simp
    have hc0 : T.cc ω₀ v i = c := h0'
    have hc1 : T.a^[n + 1] v ≤ T.a^[n] c := by rw [← hc0]; exact T.it_ch_ge n v i _
    have hc2 : v < c := by rw [← hc0]; exact T.lt_ch v i _
    have hB : MeasurableSet[cyl (crd (T.a^[n] c))] (A ∩ (fun ω : Om => T.cc ω v i) ⁻¹' {c}) := by
      refine @MeasurableSet.inter _ (_) _ _ (cyl_mono (crd_mono hc1) _ hA) (cyl_mono ?_ _ (hπ c))
      rintro p rfl
      have := T.it_ge n c
      change v < T.a^[n] c
      omega
    have h1 : ∫ ω in A ∩ (fun ω : Om => T.cc ω v i) ⁻¹' {c}, T.inc n (T.cc ω v i) ω ∂T.PP =
        ∫ ω in A ∩ (fun ω : Om => T.cc ω v i) ⁻¹' {c}, T.inc n c ω ∂T.PP := by
      refine setIntegral_congr_fun (cyl_le _ _ hB) fun ω hω => ?_
      have h2 : T.cc ω v i = c := hω.2
      simp only [h2]
    rw [h1]
    refine (ih c _ hB (fun f C hf hC => by
      rw [integral_smul, integral_add (hf _).integrableOn (hf _).integrableOn]
      exact norm_half_le (hC _) (hC _))).trans ?_
    have h3 := er_anti hκ (show v + (n + 1) ≤ c + n by omega)
    gcongr

end TreeData

end P003

#print axioms P003.TreeData.cond_mean
