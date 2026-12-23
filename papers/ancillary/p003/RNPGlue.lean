import Mathlib
import RNPTree

/-!
Lemma 4 of the paper: basic sequences that are glued together from finite blocks.
-/

set_option autoImplicit false

open Set Filter Topology

namespace P003

universe u

variable {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X]

lemma psum_ge (L : List X) (a : ℕ → ℝ) {m : ℕ} (h : L.length ≤ m) : psum L a m = psum L a L.length := by
  unfold psum
  symm
  refine Finset.sum_subset (Finset.range_subset_range.mpr h) fun i _ hi => ?_
  have hi : L.length ≤ i := not_lt.mp fun h' => hi (Finset.mem_range.mpr h')
  rw [List.getD_eq_default _ _ hi, smul_zero]

/-- the infinite sequence that is given by a growing chain of finite basic sequences -/
lemma exists_seq_of_chain {C : ℝ} (L : ℕ → List X) (hL : ∀ n, BasicList C (L n))
    (hext : ∀ n, ∃ D, L (n + 1) = L n ++ D) (hlen : ∀ n, ∃ p, n ≤ (L p).length) :
    ∃ e : ℕ → X, IsBasic C e ∧ ∀ n, lspan (L n) ≤ Submodule.span ℝ (range e) := by
  have hLext : ∀ p p', p ≤ p' → ∃ D, L p' = L p ++ D := by
    intro p p' h
    induction p', h using Nat.le_induction with
    | base => exact ⟨[], by simp⟩
    | succ n _ ih =>
      obtain ⟨D, hD⟩ := ih
      obtain ⟨D', hD'⟩ := hext n
      exact ⟨D ++ D', by rw [hD', hD, List.append_assoc]⟩
  choose pp hpp using fun i => hlen (i + 1)
  let e : ℕ → X := fun i => (L (pp i)).getD i 0
  have he : ∀ p i, i < (L p).length → (L p).getD i 0 = e i := by
    intro p i hi
    have hi' : i < (L (pp i)).length := hpp i
    rcases le_total p (pp i) with h | h
    · obtain ⟨D, hD⟩ := hLext _ _ h
      simp only [e]
      rw [hD, List.getD_append _ _ _ _ hi]
    · obtain ⟨D, hD⟩ := hLext _ _ h
      simp only [e]
      rw [hD, List.getD_append _ _ _ _ hi']
  refine ⟨e, ⟨?_, ?_⟩, ?_⟩
  · intro i
    have hi' : i < (L (pp i)).length := hpp i
    simp only [e]
    rw [List.getD_eq_getElem _ _ hi']
    exact (hL (pp i)).1 _ (List.getElem_mem hi')
  · intro a m n hmn
    obtain ⟨p, hp⟩ := hlen n
    let a' : ℕ → ℝ := fun i => if i < n then a i else 0
    have h1 : ∑ i ∈ Finset.range m, a i • e i = psum (L p) a' m := by
      refine Finset.sum_congr rfl fun i hi => ?_
      have hi : i < m := Finset.mem_range.mp hi
      rw [he p i (by omega)]
      simp [a', show i < n by omega]
    have h2 : ∑ i ∈ Finset.range n, a i • e i = psum (L p) a' (L p).length := by
      unfold psum
      rw [← Finset.sum_subset (Finset.range_subset_range.mpr hp)]
      · refine Finset.sum_congr rfl fun i hi => ?_
        have hi : i < n := Finset.mem_range.mp hi
        rw [he p i (by omega)]
        simp [a', hi]
      · intro i _ hi
        have hi : ¬ i < n := fun h => hi (Finset.mem_range.mpr h)
        simp [a', hi]
    rw [h1, h2]
    exact (hL p).2 a' m
  · intro n
    refine Submodule.span_mono ?_
    intro v hv
    obtain ⟨i, hi, rfl⟩ := List.getElem_of_mem (show v ∈ L n from hv)
    exact ⟨i, by rw [← he n i hi, List.getD_eq_getElem _ _ hi]⟩

/-- **Gluing.** Blocks with constant `β` in successive parts of a `2`-monotone sequence of subspaces form a
basic sequence with constant `2 + 4 β`. -/
theorem glue {U : ℕ → Submodule ℝ X}
    (hmono : ∀ m n, m ≤ n → ∀ v ∈ RU U 0 m, ∀ r ∈ RU U m n, ‖v‖ ≤ 2 * ‖v + r‖)
    {β : ℝ} (hβ : 0 ≤ β) (B : ℕ → List X) (p : ℕ → ℕ) (hp : ∀ n, p n ≤ p (n + 1)) (hne : ∀ n, B n ≠ [])
    (hB : ∀ n, BasicList β (B n)) (hBU : ∀ n, lspan (B n) ≤ RU U (p n) (p (n + 1))) :
    ∃ e : ℕ → X, IsBasic (2 + 4 * β) e ∧ ∀ n, lspan (B n) ≤ Submodule.span ℝ (range e) := by
  let L : ℕ → List X := fun n => Nat.rec [] (fun k l => l ++ B k) n
  have hL0 : L 0 = [] := rfl
  have hLs : ∀ n, L (n + 1) = L n ++ B n := fun n => rfl
  have claim : ∀ n a k, ∃ i j, ∃ v ∈ RU U 0 i, ∃ v' ∈ RU U i j, ∃ r ∈ RU U j (p n), i ≤ j ∧ j ≤ p n ∧
      psum (L n) a (L n).length = v + v' + r ∧ ‖psum (L n) a k‖ ≤ ‖v‖ + β * ‖v'‖ := by
    intro n
    induction n with
    | zero =>
      intro a k
      refine ⟨0, 0, 0, Submodule.zero_mem _, 0, Submodule.zero_mem _, 0, Submodule.zero_mem _, le_rfl,
        Nat.zero_le _, ?_, ?_⟩
      · simp [hL0, psum]
      · rw [psum_ge (L 0) a (show (L 0).length ≤ k by simp [hL0])]
        simp [hL0, psum]
    | succ n ih =>
      intro a k
      have hfull : psum (L (n + 1)) a (L (n + 1)).length = psum (L n) a (L n).length +
          psum (B n) (fun i => a ((L n).length + i)) (B n).length := by
        rw [hLs, List.length_append, psum_append_right]
      have hBm : psum (B n) (fun i => a ((L n).length + i)) (B n).length ∈ RU U (p n) (p (n + 1)) :=
        hBU n (psum_mem _ _ _)
      rcases le_total k (L n).length with hk | hk
      · obtain ⟨i, j, v, hv, v', hv', r, hr, h1, h2, h3, h4⟩ := ih a k
        refine ⟨i, j, v, hv, v', hv', r + psum (B n) (fun i => a ((L n).length + i)) (B n).length,
          Submodule.add_mem _ (RU_mono U le_rfl (hp n) hr) (RU_mono U h2 le_rfl hBm), h1, h2.trans (hp n),
          ?_, ?_⟩
        · rw [hfull, h3, add_assoc]
        · rw [hLs, psum_append_left _ _ _ hk]; exact h4
      · obtain ⟨k', rfl⟩ := Nat.exists_eq_add_of_le hk
        have hmem : psum (L n) a (L n).length ∈ RU U 0 (p n) := by
          obtain ⟨i, j, v, hv, v', hv', r, hr, h1, h2, h3, _⟩ := ih a 0
          rw [h3]
          exact Submodule.add_mem _ (Submodule.add_mem _ (RU_mono U le_rfl (h1.trans h2) hv)
            (RU_mono U (Nat.zero_le _) h2 hv')) (RU_mono U (Nat.zero_le _) le_rfl hr)
        refine ⟨p n, p (n + 1), _, hmem, _, hBm, 0, Submodule.zero_mem _, hp n, le_rfl, ?_, ?_⟩
        · rw [hfull, add_zero]
        · rw [hLs, psum_append_right]
          exact (norm_add_le _ _).trans (add_le_add le_rfl ((hB n).2 _ k'))
  have hLb : ∀ n, BasicList (2 + 4 * β) (L n) := by
    intro n
    refine ⟨?_, fun a k => ?_⟩
    · induction n with
      | zero => intro v hv; simp [hL0] at hv
      | succ n ih =>
        intro v hv
        rw [hLs] at hv
        rcases List.mem_append.mp hv with h | h
        · exact ih v h
        · exact (hB n).1 v h
    · obtain ⟨i, j, v, hv, v', hv', r, hr, h1, h2, h3, h4⟩ := claim n a k
      rw [h3]
      have h5 : ‖v‖ ≤ 2 * ‖v + v' + r‖ := by
        rw [add_assoc]
        exact hmono i (p n) (h1.trans h2) v hv _ (Submodule.add_mem _ (RU_mono U le_rfl h2 hv')
          (RU_mono U h1 le_rfl hr))
      have h6 : ‖v + v'‖ ≤ 2 * ‖v + v' + r‖ := hmono j (p n) h2 _ (Submodule.add_mem _
        (RU_mono U le_rfl h1 hv) (RU_mono U (Nat.zero_le _) le_rfl hv')) r hr
      have h7 : ‖v'‖ ≤ 4 * ‖v + v' + r‖ := by
        have h8 : ‖v'‖ ≤ ‖v + v'‖ + ‖v‖ := by
          calc ‖v'‖ = ‖(v + v') - v‖ := by rw [add_sub_cancel_left]
            _ ≤ _ := norm_sub_le _ _
        linarith
      calc _ ≤ _ := h4
        _ ≤ 2 * ‖v + v' + r‖ + β * (4 * ‖v + v' + r‖) := by gcongr
        _ = _ := by ring
  have hlen : ∀ n, n ≤ (L n).length := by
    intro n
    induction n with
    | zero => exact Nat.zero_le _
    | succ n ih =>
      rw [hLs, List.length_append]
      have := List.length_pos_iff.mpr (hne n)
      omega
  obtain ⟨e, he, hspan⟩ := exists_seq_of_chain L hLb (fun n => ⟨B n, hLs n⟩) fun n => ⟨n, hlen n⟩
  refine ⟨e, he, fun n => ?_⟩
  refine le_trans ?_ (hspan (n + 1))
  rw [hLs]
  exact lspan_append_right _ _

/-- the span of two vectors has a basis with constant `1` -/
lemma exists_two_basis (v w : X) (h : v ≠ w) : ∃ L : List X, L ≠ [] ∧ BasicList 1 L ∧ v ∈ lspan L ∧
    w ∈ lspan L ∧ ∀ S : Submodule ℝ X, v ∈ S → w ∈ S → lspan L ≤ S := by
  have hone : ∀ y : X, y ≠ 0 → BasicList 1 [y] := by
    intro y hy
    refine ⟨by simpa using hy, fun a m => ?_⟩
    rcases Nat.eq_zero_or_pos m with rfl | hm
    · simp [psum]
    · rw [psum_ge [y] a (show [y].length ≤ m from hm), one_mul]
  have hs1 : ∀ y : X, y ∈ lspan [y] := fun y => Submodule.subset_span (by simp)
  by_cases hv : v = 0
  · subst hv
    refine ⟨[w], by simp, hone w (Ne.symm h), Submodule.zero_mem _, hs1 w, fun S _ h2 => ?_⟩
    refine Submodule.span_le.mpr fun y hy => ?_
    have hy : y ∈ [w] := hy
    rw [List.mem_singleton] at hy
    rw [hy]; exact h2
  · obtain ⟨g, hg1, hg2⟩ := exists_norm_one_dual v
    have hv0 : 0 < ‖v‖ := norm_pos_iff.mpr hv
    let w' : X := w - (g w / ‖v‖) • v
    have hgw : g w' = 0 := by
      simp only [w', map_sub, map_smul, smul_eq_mul, hg2]
      field_simp
      ring
    have hw : w = (g w / ‖v‖) • v + w' := by simp [w']
    by_cases hw' : w' = 0
    · refine ⟨[v], by simp, hone v hv, hs1 v, ?_, fun S h1 _ => ?_⟩
      · rw [hw, hw', add_zero]; exact Submodule.smul_mem _ _ (hs1 v)
      · refine Submodule.span_le.mpr fun y hy => ?_
        have hy : y ∈ [v] := hy
        rw [List.mem_singleton] at hy
        rw [hy]; exact h1
    · have m1 : v ∈ lspan [v, w'] := Submodule.subset_span (by simp)
      have m2 : w' ∈ lspan [v, w'] := Submodule.subset_span (by simp)
      refine ⟨[v, w'], by simp, ⟨?_, fun a m => ?_⟩, m1, ?_, fun S h1 h2 => ?_⟩
      · intro y hy
        rcases List.mem_pair.mp hy with rfl | rfl
        · exact hv
        · exact hw'
      · rcases Nat.lt_or_ge m 2 with hm | hm
        · have hfull : psum [v, w'] a [v, w'].length = a 0 • v + a 1 • w' := by
            simp [psum, Finset.sum_range_succ]
          rw [hfull, one_mul]
          interval_cases m
          · simp [psum]
          · have h1 : psum [v, w'] a 1 = a 0 • v := by simp [psum]
            rw [h1]
            have h2 : g (a 0 • v + a 1 • w') = a 0 * ‖v‖ := by
              rw [map_add, map_smul, map_smul, hgw, hg2]; simp
            calc ‖a 0 • v‖ = |g (a 0 • v + a 1 • w')| := by
                  rw [h2, norm_smul, abs_mul, abs_of_pos hv0, Real.norm_eq_abs]
              _ ≤ _ := abs_apply_le hg1 _
        · rw [psum_ge [v, w'] a (show [v, w'].length ≤ m from hm), one_mul]
      · rw [hw]; exact Submodule.add_mem _ (Submodule.smul_mem _ _ m1) m2
      · refine Submodule.span_le.mpr fun y hy => ?_
        rcases List.mem_pair.mp hy with rfl | rfl
        · exact h1
        · exact Submodule.sub_mem _ h2 (Submodule.smul_mem _ _ h1)

end P003

#print axioms P003.glue
#print axioms P003.exists_two_basis
