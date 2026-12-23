import Mathlib
import RNPCaseA
import RNPMart
import Final3

/-!
Case B (Section 4.3 of the paper): for some node `u` the averages `mart n u` do not form a Cauchy sequence in `L₁`.  Then `X` contains
`ℓ₁ⁿ` uniformly, and the increments can be placed, up to small errors, into finite blocks with basis constant
`14` (Lemma 5).
-/

set_option autoImplicit false

open MeasureTheory Set Filter Topology
open scoped ENNReal

namespace P003

universe u

variable {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X] {κ : ℝ}

namespace TreeData

variable (T : TreeData X κ)

/-- the descendants of `u` in the generation `k` -/
def gen (ω : Om) : ℕ → ℕ → Finset ℕ
  | 0, u => {u}
  | k + 1, u => gen ω k (T.cc ω u false) ∪ gen ω k (T.cc ω u true)

lemma gen_sub (ω : Om) (k u : ℕ) : ∀ t ∈ T.gen ω k u, T.a^[k] u ≤ t ∧ t < T.a^[k] (u + 1) := by
  induction k generalizing u with
  | zero => intro t ht; simp only [gen, Finset.mem_singleton] at ht; simp [ht]
  | succ k ih =>
    intro t ht
    rcases Finset.mem_union.mp ht with h | h
    · obtain ⟨h1, h2⟩ := ih _ t h
      exact ⟨(T.it_ch_ge k u _ _).trans h1, h2.trans_le (T.it_ch_lt k u _ _)⟩
    · obtain ⟨h1, h2⟩ := ih _ t h
      exact ⟨(T.it_ch_ge k u _ _).trans h1, h2.trans_le (T.it_ch_lt k u _ _)⟩

lemma gen_disj (ω : Om) (k u : ℕ) :
    Disjoint (T.gen ω k (T.cc ω u false)) (T.gen ω k (T.cc ω u true)) := by
  rw [Finset.disjoint_left]
  intro t h1 h2
  obtain ⟨h3, h4⟩ := T.gen_sub ω k _ t h1
  obtain ⟨h5, h6⟩ := T.gen_sub ω k _ t h2
  rcases Nat.lt_or_gt_of_ne (T.cc_ne ω u) with h | h
  · have := (T.it_strict k).monotone (show T.cc ω u false + 1 ≤ T.cc ω u true from h)
    omega
  · have := (T.it_strict k).monotone (show T.cc ω u true + 1 ≤ T.cc ω u false from h)
    omega

lemma gen_card (ω : Om) (k u : ℕ) : (T.gen ω k u).card = 2 ^ k := by
  induction k generalizing u with
  | zero => simp [gen]
  | succ k ih =>
    simp only [gen]
    rw [Finset.card_union_of_disjoint (T.gen_disj ω k u), ih, ih, pow_succ]
    ring

lemma mart_gen (ω : Om) (k n m u : ℕ) : T.mart (k + n) u ω - T.mart (k + m) u ω =
    ((1 / 2 : ℝ) ^ k) • ∑ t ∈ T.gen ω k u, (T.mart n t ω - T.mart m t ω) := by
  induction k generalizing u with
  | zero => simp [gen]
  | succ k ih =>
    rw [show k + 1 + n = (k + n) + 1 by omega, show k + 1 + m = (k + m) + 1 by omega, mart_succ, mart_succ]
    simp only [gen]
    rw [Finset.sum_union (T.gen_disj ω k u), pow_succ, mul_comm, mul_smul, smul_add ((1 / 2 : ℝ) ^ k),
      ← ih, ← ih]
    module

/-- without the spaces `ℓ₁ⁿ` the averages converge uniformly -/
lemma uniform (hL : ¬ HasL1n X) (u : ℕ) : T.L1C u := by
  have hκ := T.κ0
  obtain ⟨k, hk1, hk2⟩ := T.Qavg hL
  intro ε hε
  obtain ⟨r, hr⟩ := exists_nat_one_div_lt (half_pos hε)
  have hr0 : (0 : ℝ) < (r : ℝ) + 1 := by positivity
  have her : 4 * er κ r ≤ 1 / ((r : ℝ) + 1) := by
    have h1 : (r : ℝ) + 1 ≤ 2 ^ r := by exact_mod_cast Nat.lt_two_pow_self (n := r)
    have h2 : (1 / 2 : ℝ) ^ r ≤ 1 / ((r : ℝ) + 1) := by
      rw [one_div_pow]
      exact one_div_le_one_div_of_le hr0 h1
    have h3 : 4 * er κ r = κ / 16 * (1 / 2) ^ r := by unfold er; ring
    have h4 := T.κ2
    have h5 : (0 : ℝ) < (1 / 2) ^ r := by positivity
    rw [h3]
    nlinarith
  have key : ∀ n' m' ω, ‖T.mart (k r + n') u ω - T.mart (k r + m') u ω‖ ≤ ε := by
    intro n' m' ω
    obtain ⟨j, hj⟩ : ∃ j, k r = j + 1 := ⟨k r - 1, by have := hk1 r; omega⟩
    have hjr : r ≤ j := by have := hk1 r; omega
    have h1 := T.it_ge j (u + 1)
    obtain ⟨s, hs⟩ : ∃ s, T.a^[j] (u + 1) = s + 1 := ⟨T.a^[j] (u + 1) - 1, by omega⟩
    have hsub : T.gen ω (k r) u ⊆ Finset.Ico (s + 1) (T.a (s + 1)) := by
      intro t ht
      obtain ⟨h2, h3⟩ := T.gen_sub ω _ _ t ht
      rw [hj] at h2 h3
      rw [Function.iterate_succ_apply', hs] at h3
      have h4 := T.it_next j u
      rw [hs] at h4
      exact Finset.mem_Ico.mpr ⟨h4.trans h2, h3⟩
    have h2 := hk2 s r (by omega) _ hsub (T.gen_card ω _ _) (fun t => T.xav n' t ω) (fun t => T.xav m' t ω)
      (fun t _ => T.xav_mem n' t ω) (fun t _ => T.xav_mem m' t ω)
    have h3 : ‖∑ t ∈ T.gen ω (k r) u, ((T.mart n' t ω + T.x t - T.xav n' t ω) -
        (T.mart m' t ω + T.x t - T.xav m' t ω))‖ ≤ 1 / ((r : ℝ) + 1) * 2 ^ k r := by
      calc _ ≤ ∑ t ∈ T.gen ω (k r) u, ‖(T.mart n' t ω + T.x t - T.xav n' t ω) -
              (T.mart m' t ω + T.x t - T.xav m' t ω)‖ := norm_sum_le _ _
        _ ≤ ∑ t ∈ T.gen ω (k r) u, 1 / ((r : ℝ) + 1) := by
            refine Finset.sum_le_sum fun t ht => ?_
            have h4 := T.it_ge (k r) u
            have h5 := (T.gen_sub ω _ _ t ht).1
            have h6 : er κ t ≤ er κ r := er_anti hκ (by omega)
            have h7 := norm_sub_le (T.mart n' t ω + T.x t - T.xav n' t ω) (T.mart m' t ω + T.x t - T.xav m' t ω)
            linarith [T.mart_xav n' t ω, T.mart_xav m' t ω]
        _ = _ := by
            rw [Finset.sum_const, T.gen_card, nsmul_eq_mul, mul_comm]
            push_cast
            ring
    rw [T.mart_gen]
    have h4 : ∑ t ∈ T.gen ω (k r) u, (T.mart n' t ω - T.mart m' t ω) =
        ∑ t ∈ T.gen ω (k r) u, (T.xav n' t ω - T.xav m' t ω) +
        ∑ t ∈ T.gen ω (k r) u, ((T.mart n' t ω + T.x t - T.xav n' t ω) -
          (T.mart m' t ω + T.x t - T.xav m' t ω)) := by
      rw [← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun t _ => by abel
    rw [h4, norm_smul, Real.norm_eq_abs, abs_of_pos (by positivity)]
    have h5 := norm_add_le (∑ t ∈ T.gen ω (k r) u, (T.xav n' t ω - T.xav m' t ω))
      (∑ t ∈ T.gen ω (k r) u, ((T.mart n' t ω + T.x t - T.xav n' t ω) -
          (T.mart m' t ω + T.x t - T.xav m' t ω)))
    have h6 : (1 / 2 : ℝ) ^ k r * 2 ^ k r = 1 := by rw [← mul_pow]; norm_num
    calc _ ≤ (1 / 2 : ℝ) ^ k r * (1 / ((r : ℝ) + 1) * 2 ^ k r + 1 / ((r : ℝ) + 1) * 2 ^ k r) := by
          gcongr
          exact h5.trans (add_le_add h2 h3)
      _ = ((1 / 2 : ℝ) ^ k r * 2 ^ k r) * (2 * (1 / ((r : ℝ) + 1))) := by ring
      _ ≤ ε := by rw [h6]; linarith
  refine ⟨k r, fun n hn m hm => ?_⟩
  obtain ⟨n', rfl⟩ := Nat.exists_eq_add_of_le hn
  obtain ⟨m', rfl⟩ := Nat.exists_eq_add_of_le hm
  calc ∫ ω, ‖T.mart (k r + n') u ω - T.mart (k r + m') u ω‖ ∂T.PP ≤ ∫ _, ε ∂T.PP :=
        integral_mono ((T.mart_int _ _).sub (T.mart_int _ _)).norm (integrable_const _) (key n' m')
    _ = ε := by simp

/-- **the blocks**: the increment of generation `n`, up to an error `4·2⁻ⁿ`, lies in the span of a finite
sequence with basis constant `14` -/
lemma block (hL : HasL1n X) (n u : ℕ) : ∃ (B : List X) (H : Om → X), B ≠ [] ∧ BasicList 14 B ∧
    lspan B ≤ RU T.U (2 * T.a^[n] u) (2 * T.a^[n + 1] u) ∧ (∀ ω, H ω ∈ lspan B) ∧
    (∀ ω, ‖H ω - T.inc n u ω‖ ≤ 4 * (1 / 2) ^ n) ∧
    (∀ ω ω', (∀ i ∈ crd (T.a^[n + 1] u), ω i = ω' i) → H ω = H ω') := by
  classical
  have hnext := T.it_next n u
  have hAA : T.a^[n] u < T.a^[n] (u + 1) := T.it_strict n (Nat.lt_succ_self u)
  have hprt_sum := fun ω => T.prt_sum n u ω (Finset.Ico (T.a^[n] u) (T.a^[n] (u + 1)))
    fun s h1 h2 => Finset.mem_Ico.mpr ⟨h1, h2⟩
  have hprt_dep := T.prt_dep n u
  obtain ⟨s, hs⟩ : ∃ s, T.a^[n] (u + 1) = s + 1 := ⟨T.a^[n] (u + 1) - 1, by omega⟩
  generalize T.a^[n] u = A at *
  rw [hs] at hnext hAA hprt_sum hprt_dep
  obtain ⟨q', hq'⟩ : ∃ q', s + 1 = A + (q' + 1) := ⟨s - A, by omega⟩
  obtain ⟨q, hq⟩ : ∃ q, q = q' + 1 := ⟨_, rfl⟩
  have hb : ∀ t < s + 1, T.K t ≤ T.a (s + 1) := by
    intro t ht
    have h1 := T.as t
    have h2 : T.a (t + 1) ≤ T.a (s + 1) := T.a_strict.monotone (by omega)
    omega
  have hb0 : 0 < T.a (s + 1) := lt_of_le_of_lt (Nat.zero_le _) (T.lt_a (s + 1))
  obtain ⟨p, hp⟩ : ∃ p, p = T.a (s + 1) ^ (2 * (s + 1)) := ⟨_, rfl⟩
  have hp0 : 0 < p := by rw [hp]; positivity
  have hcard : Fintype.card (Fin (s + 1) × Bool → Fin (T.a (s + 1))) = p := by
    rw [hp]
    simp [mul_comm]
  let e := Fintype.equivFinOfCardEq hcard
  let rep : ℕ → Om := fun i tb => if hi : i < p then
    (if ht : tb.1 < s + 1 then (e.symm ⟨i, hi⟩ (⟨tb.1, ht⟩, tb.2) : ℕ) else 0) else 0
  let restr : Om → (Fin (s + 1) × Bool → Fin (T.a (s + 1))) := fun ω tb =>
    ⟨ω (tb.1, tb.2) % T.K tb.1, (Nat.mod_lt _ (T.K1 _)).trans_le (hb _ tb.1.2)⟩
  let idx : Om → ℕ := fun ω => (e (restr ω) : ℕ)
  have hidx : ∀ ω, idx ω < p := fun ω => (e (restr ω)).2
  have hrep : ∀ ω, T.prt n u (rep (idx ω)) = T.prt n u ω := by
    intro ω
    refine hprt_dep _ _ fun t ht i => ?_
    have h1 : rep (idx ω) (t, i) = ω (t, i) % T.K t := by
      have h2 : e.symm ⟨idx ω, hidx ω⟩ = restr ω := e.symm_apply_apply (restr ω)
      simp only [rep]
      rw [dite_eq_left (hidx ω), dite_eq_left ht, h2]
    rw [h1, Nat.mod_mod]
  let h : ℕ → ℕ → X := fun i t => T.prt n u (rep i) (A + t)
  let z : ℕ → ℕ → X := fun i t => T.ζ s (t * p + i)
  let η : ℝ := 4 * (1 / 2) ^ n
  have hη : 0 < η := by positivity
  have hhU : ∀ i t, h i t ∈ T.U (2 * (A + t)) := fun i t => T.prt_mem n u _ _
  have hzU : ∀ i t, z i t ∈ T.U (2 * s + 1) := fun i t => T.ζU s _
  have hmono : ∀ w : ℕ → X, (∀ t < q, w t ∈ T.U (2 * (A + t))) → ∀ z ∈ T.U (2 * s + 1), ∀ m ≤ q,
      ‖∑ t ∈ Finset.range m, w t‖ ≤ 2 * ‖∑ t ∈ Finset.range q, w t + z‖ := by
    intro w hw z hz m hm
    rcases Nat.eq_zero_or_pos m with rfl | hm0
    · rw [Finset.range_zero, Finset.sum_empty, norm_zero]; positivity
    have h1 : ∑ t ∈ Finset.range q, w t + z =
        ∑ t ∈ Finset.range m, w t + (∑ t ∈ Finset.Ico m q, w t + z) := by
      rw [← Finset.sum_range_add_sum_Ico _ hm, add_assoc]
    rw [h1]
    refine T.mono (2 * (A + m) - 1) (2 * s + 2) (by omega) _ (Submodule.sum_mem _ fun t ht => ?_) _
      (Submodule.add_mem _ (Submodule.sum_mem _ fun t ht => ?_) (le_RU T.U (by omega) (by omega) hz))
    · have ht := Finset.mem_range.mp ht
      exact le_RU T.U (Nat.zero_le _) (by omega) (hw t (by omega))
    · have ht := Finset.mem_Ico.mp ht
      exact le_RU T.U (by omega) (by omega) (hw t ht.2)
  have hN : Finset.range (q * p) ⊆ Finset.range (Nz s (T.a (s + 1))) := by
    refine Finset.range_subset_range.mpr ?_
    unfold Nz
    rw [← hp]
    exact Nat.mul_le_mul_right p (by omega)
  have hζ2 : ∀ a : ℕ → ℝ, 1 / 2 * ∑ i ∈ Finset.range (q * p), |a i| ≤
      ‖∑ i ∈ Finset.range (q * p), a i • T.ζ s i‖ ∧
      ‖∑ i ∈ Finset.range (q * p), a i • T.ζ s i‖ ≤ ∑ i ∈ Finset.range (q * p), |a i| := by
    intro a
    have h1 := T.l1n hL s fun k => if k < q * p then a k else 0
    have h2 : ∑ i ∈ Finset.range (Nz s (T.a (s + 1))), |if i < q * p then a i else 0| =
        ∑ i ∈ Finset.range (q * p), |a i| := by
      rw [← Finset.sum_subset hN fun i _ hi => by
        rw [ite_eq_right fun h => hi (Finset.mem_range.mpr h), abs_zero]]
      exact Finset.sum_congr rfl fun i hi => by rw [ite_eq_left (Finset.mem_range.mp hi)]
    have h3 : ∑ i ∈ Finset.range (Nz s (T.a (s + 1))), (if i < q * p then a i else 0) • T.ζ s i =
        ∑ i ∈ Finset.range (q * p), a i • T.ζ s i := by
      rw [← Finset.sum_subset hN fun i _ hi => by
        rw [ite_eq_right fun h => hi (Finset.mem_range.mpr h), zero_smul]]
      exact Finset.sum_congr rfl fun i hi => by rw [ite_eq_left (Finset.mem_range.mp hi)]
    rw [h2, h3] at h1
    exact h1
  have hl1 : ∀ a : ℕ → ℕ → ℝ,
      1 / 2 * ∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, |a i t| ≤
        ‖∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, a i t • z i t‖ ∧
      ‖∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, a i t • z i t‖ ≤
        ∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, |a i t| := by
    intro a
    have h1 := hζ2 fun n => a (n % p) (n / p)
    rw [sum_range_pairs, sum_range_pairs, Finset.sum_comm] at h1
    rw [Finset.sum_comm (s := Finset.range q) (t := Finset.range p)
      (f := fun t i => a ((t * p + i) % p) ((t * p + i) / p) • T.ζ s (t * p + i))] at h1
    have h2 : ∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q,
        |a ((t * p + i) % p) ((t * p + i) / p)| =
        ∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, |a i t| := by
      refine Finset.sum_congr rfl fun i hi => Finset.sum_congr rfl fun t _ => ?_
      rw [pair_mod (Finset.mem_range.mp hi), pair_div (Finset.mem_range.mp hi)]
    have h3 : ∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q,
        a ((t * p + i) % p) ((t * p + i) / p) • T.ζ s (t * p + i) =
        ∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, a i t • z i t := by
      refine Finset.sum_congr rfl fun i hi => Finset.sum_congr rfl fun t _ => ?_
      rw [pair_mod (Finset.mem_range.mp hi), pair_div (Finset.mem_range.mp hi)]
    rw [h2, h3] at h1
    exact h1
  have hζn : ∀ j < q * p, ‖T.ζ s j‖ ≤ 1 := by
    intro j hj
    have h1 := (hζ2 fun n => if n = j then 1 else 0).2
    have h2 : ∑ n ∈ Finset.range (q * p), (if n = j then (1 : ℝ) else 0) • T.ζ s n = T.ζ s j := by
      rw [Finset.sum_eq_single j]
      · simp
      · intro n _ hn; simp [hn]
      · intro h; exact absurd (Finset.mem_range.mpr hj) h
    have h3 : ∑ n ∈ Finset.range (q * p), |if n = j then (1 : ℝ) else 0| = 1 := by
      rw [Finset.sum_eq_single j]
      · simp
      · intro n _ hn; simp [hn]
      · intro h; exact absurd (Finset.mem_range.mpr hj) h
    rwa [h2, h3] at h1
  have hbasic := lemma5 hη (U := fun t => T.U (2 * (A + t))) hmono h z (fun i _ t _ => hhU i t)
    (fun i _ t _ => T.prt_norm n u _ _) (fun i _ t _ => hzU i t) hl1
  refine ⟨_, fun ω => ∑ t ∈ Finset.range q, tele h z η (idx ω) t, ?_, hbasic, ?_, fun ω => ?_, fun ω => ?_,
    fun ω ω' hω => ?_⟩
  · intro h0
    have h1 := congrArg List.length h0
    simp only [List.length_map, List.length_range, List.length_nil] at h1
    have : 0 < q * p := Nat.mul_pos (by omega) hp0
    omega
  · refine Submodule.span_le.mpr fun v hv => ?_
    obtain ⟨k, hk, rfl⟩ := List.mem_map.mp hv
    have hk := List.mem_range.mp hk
    have ht : k / p < q := (Nat.div_lt_iff_lt_mul hp0).mpr hk
    have hz1 : ∀ i t, z i t ∈ RU T.U (2 * A) (2 * T.a^[n + 1] u) := fun i t =>
      le_RU T.U (by omega) (by omega) (hzU i t)
    refine Submodule.add_mem _ (le_RU T.U (Nat.mul_le_mul_left 2 (Nat.le_add_right A (k / p))) (by omega)
      (hhU _ _)) (Submodule.smul_mem _ _
      (Submodule.sub_mem _ (hz1 _ _) ?_))
    split_ifs
    · exact Submodule.zero_mem _
    · exact hz1 _ _
  · refine Submodule.sum_mem _ fun t ht => Submodule.subset_span ?_
    have ht := Finset.mem_range.mp ht
    refine List.mem_map.mpr ⟨t * p + idx ω, List.mem_range.mpr ?_, ?_⟩
    · have := hidx ω
      calc t * p + idx ω < t * p + p := by omega
        _ = (t + 1) * p := by ring
        _ ≤ q * p := Nat.mul_le_mul_right p ht
    · rw [pair_mod (hidx ω), pair_div (hidx ω)]
  · have h1 : ∑ t ∈ Finset.range q, tele h z η (idx ω) t = T.inc n u ω + η • z (idx ω) q' := by
      rw [hq, sum_tele]
      congr 1
      rw [← hprt_sum ω, Finset.sum_Ico_eq_sum_range, show s + 1 - A = q' + 1 by omega]
      refine Finset.sum_congr rfl fun t _ => ?_
      simp only [h]
      rw [hrep ω]
    simp only
    rw [h1, add_sub_cancel_left, norm_smul, Real.norm_eq_abs, abs_of_pos hη]
    have h2 : ‖z (idx ω) q'‖ ≤ 1 := by
      refine hζn _ ?_
      have := hidx ω
      calc q' * p + idx ω < q' * p + p := by omega
        _ = q * p := by rw [hq]; ring
    calc η * ‖z (idx ω) q'‖ ≤ η * 1 := by gcongr
      _ = _ := mul_one _
  · have h1 : restr ω = restr ω' := by
      funext tb
      apply Fin.ext
      simp only [restr]
      rw [hω (tb.1, tb.2) (lt_of_lt_of_le tb.1.2 hnext)]
    simp only [idx]
    rw [h1]

/-- **Case B** -/
theorem caseB [CompleteSpace X] (hC : ∃ u, ¬ T.L1C u) : ∃ e : ℕ → X, IsBasic 58 e ∧
    ¬ RNP.{u, 0} (Submodule.span ℝ (range e)).topologicalClosure := by
  have hκ := T.κ0
  obtain ⟨u, hu⟩ := hC
  have hL : HasL1n X := by
    by_contra h
    exact hu (T.uniform h u)
  choose B H hB1 hB2 hB3 hB4 hB5 hB6 using fun n => T.block hL n u
  obtain ⟨e, he, hspan⟩ := glue T.mono (β := 14) (by norm_num) B (fun n => 2 * T.a^[n] u)
    (fun n => Nat.mul_le_mul_left 2 (T.it_mono (Nat.le_succ n) u)) hB1 hB2 hB3
  rw [show (2 + 4 * 14 : ℝ) = 58 by norm_num] at he
  refine ⟨e, he, fun hY => hu ?_⟩
  set W := Submodule.span ℝ (range e) with hW
  have hHW : ∀ n ω, H n ω ∈ W.topologicalClosure := fun n ω =>
    W.le_topologicalClosure (hspan n (hB4 n ω))
  let HY : ℕ → Om → W.topologicalClosure := fun n ω => ⟨H n ω, hHW n ω⟩
  let MY : ℕ → Om → W.topologicalClosure := fun n ω => ∑ k ∈ Finset.range n, HY k ω
  have hMY : ∀ n ω, MY (n + 1) ω = MY n ω + HY n ω := fun n ω => Finset.sum_range_succ _ _
  -- the difference of the two sequences
  let E : ℕ → Om → X := fun n ω => (MY n ω : X) - T.mart n u ω
  have hE : ∀ N n, N ≤ n → ∀ ω, ‖E n ω - E N ω‖ ≤ 8 * (1 / 2) ^ N - 8 * (1 / 2) ^ n := by
    intro N n hn ω
    induction n, hn using Nat.le_induction with
    | base => simp
    | succ n _ ih =>
      have h1 : E (n + 1) ω - E N ω = (E n ω - E N ω) + (H n ω - T.inc n u ω) := by
        simp only [E]
        rw [hMY, inc_eq, Submodule.coe_add]
        simp only [HY]
        abel
      rw [h1]
      calc _ ≤ _ := norm_add_le _ _
        _ ≤ (8 * (1 / 2) ^ N - 8 * (1 / 2) ^ n) + 4 * (1 / 2) ^ n := add_le_add ih (hB5 n ω)
        _ = _ := by rw [pow_succ]; ring
  have hMYn : ∀ n ω, ‖MY n ω‖ ≤ 11 := by
    intro n ω
    have h1 := hE 0 n (Nat.zero_le _) ω
    have h2 : E 0 ω = 0 := by simp [E, MY, mart]
    have h3 : (MY n ω : X) = (E n ω - E 0 ω) + T.mart n u ω := by rw [h2]; simp [E]
    have h4 := norm_add_le (E n ω - E 0 ω) (T.mart n u ω)
    rw [← h3] at h4
    have h5 : (0 : ℝ) < (1 / 2) ^ n := by positivity
    rw [pow_zero] at h1
    have h6 : ‖MY n ω‖ = ‖(MY n ω : X)‖ := rfl
    rw [h6]
    linarith [T.mart_norm n u ω]
  have hdep : ∀ n k, k < n → ∀ ω ω' : Om, (∀ i ∈ crd (T.a^[n] u), ω i = ω' i) → HY k ω = HY k ω' :=
    fun n k hk ω ω' h => Subtype.ext (hB6 k ω ω' fun i hi => h i (crd_mono (T.it_mono hk u) hi))
  have hmeas : ∀ n, StronglyMeasurable[cyl (crd (T.a^[n] u))] (MY n) := fun n =>
    stronglyMeasurable_of_dep (crd_finite _) _ fun ω ω' h =>
      Finset.sum_congr rfl fun k hk => hdep n k (Finset.mem_range.mp hk) ω ω' h
  have hHYm : ∀ n, StronglyMeasurable[cyl (crd (T.a^[n + 1] u))] (HY n) := fun n =>
    stronglyMeasurable_of_dep (crd_finite _) _ (hdep (n + 1) n (Nat.lt_succ_self n))
  have hHYb : ∀ n ω, ‖HY n ω‖ ≤ 22 := by
    intro n ω
    have h1 : HY n ω = MY (n + 1) ω - MY n ω := by rw [hMY]; abel
    rw [h1]
    linarith [norm_sub_le (MY (n + 1) ω) (MY n ω), hMYn (n + 1) ω, hMYn n ω]
  have hHYi : ∀ n, Integrable (HY n) T.PP := fun n =>
    Integrable.of_bound ((hHYm n).mono (cyl_le _)).aestronglyMeasurable 22 (ae_of_all _ (hHYb n))
  have hMYi : ∀ n, Integrable (MY n) T.PP := fun n =>
    Integrable.of_bound ((hmeas n).mono (cyl_le _)).aestronglyMeasurable 11 (ae_of_all _ (hMYn n))
  have hHi : ∀ n, Integrable (H n) T.PP := fun n => by
    have := (W.topologicalClosure.subtypeL).integrable_comp (hHYi n)
    exact this
  have hcau := RNP.cauchy hY T.PP (fun n => cyl (crd (T.a^[n] u)))
    (fun n m h => cyl_mono (crd_mono (T.it_mono h u))) (fun n => cyl_le _)
    (le_iSup_cyl fun i => ⟨i.1 + 1, by
      have := T.it_ge (i.1 + 1) u
      change i.1 < T.a^[i.1 + 1] u
      omega⟩) MY hmeas hMYn (ρ := fun n => 2 * er κ (u + n) + 4 * (1 / 2) ^ n)
    (fun n => by have := er_pos hκ (u + n); positivity) (by
      have h1 : Summable fun n : ℕ => (1 / 2 : ℝ) ^ n := summable_geometric_two
      have h2 : ∀ n : ℕ, 2 * er κ (u + n) + 4 * (1 / 2 : ℝ) ^ n =
          (2 * (κ / 64 * (1 / 2) ^ u) + 4) * (1 / 2) ^ n := fun n => by unfold er; rw [pow_add]; ring
      simp_rw [h2]
      exact h1.mul_left _) (by
      intro n A hA
      have hAm := cyl_le _ _ hA
      have h1 : ∀ ω, MY (n + 1) ω - MY n ω = HY n ω := fun ω => by rw [hMY]; abel
      simp_rw [h1]
      have h2 : ‖∫ ω in A, HY n ω ∂T.PP‖ = ‖∫ ω in A, H n ω ∂T.PP‖ := by
        have h3 := (W.topologicalClosure.subtypeL).integral_comp_comm (μ := T.PP.restrict A)
          (hHYi n).integrableOn
        have h4 : ∫ ω in A, H n ω ∂T.PP = ((∫ ω in A, HY n ω ∂T.PP : W.topologicalClosure) : X) := h3
        rw [h4]
        rfl
      rw [h2]
      have h3 : ∫ ω in A, H n ω ∂T.PP = ∫ ω in A, T.inc n u ω ∂T.PP + ∫ ω in A, (H n ω - T.inc n u ω) ∂T.PP := by
        rw [integral_sub (hHi n).integrableOn (T.inc_int n u).integrableOn]
        abel
      have h4 : ‖∫ ω in A, (H n ω - T.inc n u ω) ∂T.PP‖ ≤ 4 * (1 / 2) ^ n * T.PP.real A :=
        norm_setIntegral_le_of_norm_le_const (measure_lt_top _ _) fun ω _ => hB5 n ω
      rw [h3, add_mul]
      exact (norm_add_le _ _).trans (add_le_add (T.cond_mean n u A hA) h4))
  intro ε hε
  obtain ⟨N₁, hN₁⟩ := hcau (ε / 2) (half_pos hε)
  obtain ⟨N₂, hN₂⟩ := exists_pow_lt_of_lt_one (show 0 < ε / 32 by positivity)
    (show (1 / 2 : ℝ) < 1 by norm_num)
  refine ⟨max N₁ N₂, fun n hn m hm => ?_⟩
  have hn1 := (le_max_left _ _).trans hn
  have hn2 := (le_max_right _ _).trans hn
  have hm1 := (le_max_left _ _).trans hm
  have hm2 := (le_max_right _ _).trans hm
  have hpt : ∀ ω, ‖T.mart n u ω - T.mart m u ω‖ ≤ ‖MY n ω - MY m ω‖ + ε / 2 := by
    intro ω
    have h1 : T.mart n u ω - T.mart m u ω = ((MY n ω - MY m ω : W.topologicalClosure) : X) -
        ((E n ω - E N₂ ω) - (E m ω - E N₂ ω)) := by
      simp only [E]
      rw [Submodule.coe_sub]
      abel
    have h2 := norm_sub_le ((MY n ω - MY m ω : W.topologicalClosure) : X)
      ((E n ω - E N₂ ω) - (E m ω - E N₂ ω))
    have h3 := norm_sub_le (E n ω - E N₂ ω) (E m ω - E N₂ ω)
    have h4 := hE N₂ n hn2 ω
    have h5 := hE N₂ m hm2 ω
    have h6 : (0 : ℝ) < (1 / 2) ^ n := by positivity
    have h7 : (0 : ℝ) < (1 / 2) ^ m := by positivity
    have h8 : ‖((MY n ω - MY m ω : W.topologicalClosure) : X)‖ = ‖MY n ω - MY m ω‖ := rfl
    rw [h1]
    linarith
  calc ∫ ω, ‖T.mart n u ω - T.mart m u ω‖ ∂T.PP ≤ ∫ ω, (‖MY n ω - MY m ω‖ + ε / 2) ∂T.PP :=
        integral_mono ((T.mart_int _ _).sub (T.mart_int _ _)).norm
          (((hMYi n).sub (hMYi m)).norm.add (integrable_const _)) hpt
    _ = ∫ ω, ‖MY n ω - MY m ω‖ ∂T.PP + ε / 2 := by
        have h := integral_add (μ := T.PP) (f := fun ω => ‖MY n ω - MY m ω‖) (g := fun _ => ε / 2)
          ((hMYi n).sub (hMYi m)).norm (integrable_const _)
        rw [h]
        simp
    _ ≤ ε / 2 + ε / 2 := add_le_add (hN₁ n hn1 m hm1) le_rfl
    _ = ε := by ring

end TreeData

end P003

#print axioms P003.TreeData.caseB
