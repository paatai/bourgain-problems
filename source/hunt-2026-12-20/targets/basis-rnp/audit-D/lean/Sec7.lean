import Mathlib
import Sec6

/-!
Section 7 of the paper (frozen text 9d15ef1e), for a general constant `β` in (g3); the paper has
`β = 14` and `2 + 4β = 58`.  The finite tree of a stage is obtained by induction over the smallest
closed set `forced N T` (no ordinals), which is an independent check of the ranks and of the use of
König's lemma.  The basis constant is carried along step by step.
-/

set_option autoImplicit false

open Set Filter Topology

namespace P003

variable {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]

/-- partial sums of `∑ a_i L_i` -/
def psum (L : List X) (a : ℕ → ℝ) (m : ℕ) : X := ∑ i ∈ Finset.range m, a i • L.getD i 0

/-- `L` consists of nonzero vectors and is a basic sequence with constant at most `C` -/
def BasicList (C : ℝ) (L : List X) : Prop :=
  (∀ v ∈ L, v ≠ 0) ∧ ∀ (a : ℕ → ℝ) (m : ℕ), ‖psum L a m‖ ≤ C * ‖psum L a L.length‖

/-- the linear span of a finite sequence -/
def lspan (L : List X) : Submodule ℝ X := Submodule.span ℝ {v | v ∈ L}

/-- `H` has a (finite) basis with constant at most `β` -/
def HasBasis (β : ℝ) (H : Submodule ℝ X) : Prop := ∃ B : List X, BasicList β B ∧ lspan B = H

lemma getD_mem_lspan (L : List X) (i : ℕ) : L.getD i 0 ∈ lspan L := by
  by_cases h : i < L.length
  · rw [List.getD_eq_getElem _ _ h]
    exact Submodule.subset_span (List.getElem_mem h)
  · rw [List.getD_eq_default _ _ (not_lt.mp h)]
    exact Submodule.zero_mem _

lemma psum_mem (L : List X) (a : ℕ → ℝ) (m : ℕ) : psum L a m ∈ lspan L :=
  Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (getD_mem_lspan L i)

lemma psum_append_left (L B : List X) (a : ℕ → ℝ) {m : ℕ} (hm : m ≤ L.length) :
    psum (L ++ B) a m = psum L a m := by
  refine Finset.sum_congr rfl fun i hi => ?_
  rw [List.getD_append _ _ _ _ (lt_of_lt_of_le (Finset.mem_range.mp hi) hm)]

lemma psum_append_right (L B : List X) (a : ℕ → ℝ) (k : ℕ) :
    psum (L ++ B) a (L.length + k) =
      psum L a L.length + psum B (fun i => a (L.length + i)) k := by
  unfold psum
  rw [Finset.sum_range_add]
  congr 1
  · refine Finset.sum_congr rfl fun i hi => ?_
    rw [List.getD_append _ _ _ _ (Finset.mem_range.mp hi)]
  · refine Finset.sum_congr rfl fun i _ => ?_
    rw [List.getD_append_right _ _ _ _ (Nat.le_add_right _ _), Nat.add_sub_cancel_left]

lemma lspan_mono_append (L L' : List X) : lspan L ≤ lspan (L ++ L') :=
  Submodule.span_mono fun _ hv => List.mem_append_left _ hv

lemma lspan_append_right (L L' : List X) : lspan L' ≤ lspan (L ++ L') :=
  Submodule.span_mono fun _ hv => List.mem_append_right _ hv

instance (L : List X) : FiniteDimensional ℝ (lspan L) :=
  FiniteDimensional.span_of_finite ℝ (List.finite_toSet L)

/-- (2.1): finite norming sets -/
lemma exists_norming (E : Submodule ℝ X) [FiniteDimensional ℝ E] {θ : ℝ} (hθ : 1 < θ) :
    ∃ Γ : Set (X →L[ℝ] ℝ), Γ.Finite ∧ (∀ g ∈ Γ, ‖g‖ ≤ 1) ∧ ∀ u ∈ E, ∃ g ∈ Γ, ‖u‖ ≤ θ * g u := by
  have : ProperSpace E := FiniteDimensional.proper ℝ E
  have hS : IsCompact ((Subtype.val : E → X) '' Metric.sphere (0 : E) 1) :=
    (isCompact_sphere (0 : E) 1).image continuous_subtype_val
  have hg : ∀ u : X, ∃ g : X →L[ℝ] ℝ, ‖g‖ ≤ 1 ∧ g u = ‖u‖ := by
    intro u
    obtain ⟨g, h1, h2⟩ := exists_dual_vector'' ℝ u
    exact ⟨g, h1, by simpa using h2⟩
  choose g hg1 hg2 using hg
  obtain ⟨t, _, ht⟩ := hS.elim_nhds_subcover (fun u => {v | 1 < θ * g u v}) (by
    rintro _ ⟨u, hu, rfl⟩
    refine (isOpen_lt continuous_const (continuous_const.mul (g u).continuous)).mem_nhds ?_
    have h1 : ‖(u : X)‖ = 1 := by simpa using hu
    show 1 < θ * g (u : X) (u : X)
    rw [hg2, h1]
    linarith)
  refine ⟨insert 0 (g '' (t : Set X)), (t.finite_toSet.image g).insert 0, ?_, ?_⟩
  · rintro f (rfl | ⟨u, _, rfl⟩)
    · simp
    · exact hg1 u
  · intro u hu
    by_cases h0 : u = 0
    · exact ⟨0, mem_insert _ _, by simp [h0]⟩
    have hn : 0 < ‖u‖ := norm_pos_iff.mpr h0
    have hmem : ‖u‖⁻¹ • u ∈ ((Subtype.val : E → X) '' Metric.sphere (0 : E) 1) := by
      refine ⟨⟨‖u‖⁻¹ • u, E.smul_mem _ hu⟩, ?_, rfl⟩
      simp [norm_smul, hn.ne']
    obtain ⟨w, hw, hw'⟩ := mem_iUnion₂.mp (ht hmem)
    refine ⟨g w, mem_insert_of_mem _ ⟨w, hw, rfl⟩, ?_⟩
    have hw' : 1 < θ * g w (‖u‖⁻¹ • u) := hw'
    rw [map_smul, smul_eq_mul] at hw'
    have h3 : ‖u‖ * 1 < ‖u‖ * (θ * (‖u‖⁻¹ * g w u)) := mul_lt_mul_of_pos_left hw' hn
    have h4 : ‖u‖ * (θ * (‖u‖⁻¹ * g w u)) = θ * g w u := by field_simp
    linarith

/-- the numbers `t_m = 1 + 2^{-m}`; the factors `1 + ε_m` of the paper are `t_{m-1}/t_m` -/
noncomputable def tt (m : ℕ) : ℝ := 1 + (1 / 2 : ℝ) ^ m

lemma tt_gt (m : ℕ) : 1 < tt m := by unfold tt; linarith [pow_pos (by norm_num : (0 : ℝ) < 1 / 2) m]
lemma tt_le (m : ℕ) : tt m ≤ 2 := by
  unfold tt; linarith [pow_le_one₀ (n := m) (by norm_num : (0 : ℝ) ≤ 1 / 2) (by norm_num)]
lemma tt_succ (m : ℕ) : tt (m + 1) < tt m := by
  unfold tt
  have : (0 : ℝ) < (1 / 2) ^ m := by positivity
  rw [pow_succ]; linarith

/-- admissible finite sequences after `m` steps -/
def Adm (β : ℝ) (m : ℕ) (L : List X) : Prop := BasicList ((2 + 4 * β) / tt m) L

/-- one step of the construction: (7.3), (2.4) and Lemma 4 -/
lemma adm_step {β : ℝ} (hβ : 0 ≤ β) {m : ℕ} {L : List X} (h : Adm β m L) :
    ∃ Γ : Set (X →L[ℝ] ℝ), Γ.Finite ∧ (∀ g ∈ Γ, ‖g‖ ≤ 1) ∧
      ∀ B, BasicList β B → (∀ g ∈ Γ, ∀ v ∈ lspan B, g v = 0) → Adm β (m + 1) (L ++ B) := by
  have t0 : 0 < tt m := by linarith [tt_gt m]
  have t1 : 0 < tt (m + 1) := by linarith [tt_gt (m + 1)]
  have hθ : 1 < tt m / tt (m + 1) := by rw [one_lt_div t1]; exact tt_succ m
  set θ := tt m / tt (m + 1) with hθdef
  obtain ⟨Γ, hΓ, hΓ1, hn⟩ := exists_norming (lspan L) hθ
  refine ⟨Γ, hΓ, hΓ1, fun B hB hv => ⟨?_, ?_⟩⟩
  · intro v hv'
    rcases List.mem_append.mp hv' with h' | h'
    · exact h.1 v h'
    · exact hB.1 v h'
  intro a k
  have hC : 0 ≤ (2 + 4 * β) / tt m := by positivity
  set u := psum L a L.length with hu
  set w := psum B (fun i => a (L.length + i)) B.length with hw
  have hx : psum (L ++ B) a (L ++ B).length = u + w := by
    rw [List.length_append, psum_append_right]
  have hu1 : ‖u‖ ≤ θ * ‖u + w‖ := by
    obtain ⟨g, hg, hgu⟩ := hn u (psum_mem L a _)
    have h1 : g w = 0 := hv g hg w (psum_mem B _ _)
    have h2 : g u ≤ ‖u + w‖ := by
      calc g u = g (u + w) := by rw [map_add, h1, add_zero]
        _ ≤ |g (u + w)| := le_abs_self _
        _ ≤ ‖g‖ * ‖u + w‖ := by simpa using g.le_opNorm (u + w)
        _ ≤ 1 * ‖u + w‖ := by gcongr; exact hΓ1 g hg
        _ = ‖u + w‖ := one_mul _
    calc ‖u‖ ≤ θ * g u := hgu
      _ ≤ θ * ‖u + w‖ := by gcongr
  have hw1 : ‖w‖ ≤ (1 + θ) * ‖u + w‖ := by
    calc ‖w‖ = ‖(u + w) - u‖ := by congr 1; abel
      _ ≤ ‖u + w‖ + ‖u‖ := norm_sub_le _ _
      _ ≤ (1 + θ) * ‖u + w‖ := by linarith
  rw [hx]
  have hx0 := norm_nonneg (u + w)
  rcases le_total k L.length with hk | hk
  · rw [psum_append_left _ _ _ hk]
    calc ‖psum L a k‖ ≤ (2 + 4 * β) / tt m * ‖u‖ := h.2 a k
      _ ≤ (2 + 4 * β) / tt m * (θ * ‖u + w‖) := by gcongr
      _ = (2 + 4 * β) / tt (m + 1) * ‖u + w‖ := by rw [hθdef]; field_simp
  · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hk
    rw [psum_append_right]
    have h5 : θ + β * (1 + θ) ≤ (2 + 4 * β) / tt (m + 1) := by
      rw [hθdef, le_div_iff₀ t1]
      have : (tt m / tt (m + 1) + β * (1 + tt m / tt (m + 1))) * tt (m + 1) =
          tt m + β * (tt (m + 1) + tt m) := by field_simp
      rw [this]
      nlinarith [tt_le m, tt_le (m + 1)]
    calc ‖u + psum B (fun i => a (L.length + i)) j‖
        ≤ ‖u‖ + ‖psum B (fun i => a (L.length + i)) j‖ := norm_add_le _ _
      _ ≤ θ * ‖u + w‖ + β * ‖w‖ := add_le_add hu1 (hB.2 _ j)
      _ ≤ θ * ‖u + w‖ + β * ((1 + θ) * ‖u + w‖) := by gcongr
      _ = (θ + β * (1 + θ)) * ‖u + w‖ := by ring
      _ ≤ (2 + 4 * β) / tt (m + 1) * ‖u + w‖ := by gcongr

/-- finitely many tasks can be done one after the other -/
lemma iterate {β : ℝ} {ι : Type*} (s : Set ι) (hs : s.Finite) (Base Q : ι → List X → Prop)
    (hBase : ∀ i L L', Base i L → Base i (L ++ L')) (hQ : ∀ i L L', Q i L → Q i (L ++ L'))
    (h : ∀ i ∈ s, ∀ m L, Adm β m L → Base i L → ∃ m' L', Adm β m' (L ++ L') ∧ Q i (L ++ L')) :
    ∀ m L, Adm β m L → (∀ i ∈ s, Base i L) →
      ∃ m' L', Adm β m' (L ++ L') ∧ ∀ i ∈ s, Q i (L ++ L') := by
  induction s, hs using Set.Finite.induction_on with
  | empty => exact fun m L hL _ => ⟨m, [], by simpa using hL, by simp⟩
  | @insert i s _ _ ih =>
    intro m L hL hB
    obtain ⟨m₁, L₁, h1, h2⟩ := ih (fun j hj => h j (mem_insert_of_mem _ hj)) m L hL
      (fun j hj => hB j (mem_insert_of_mem _ hj))
    obtain ⟨m₂, L₂, h3, h4⟩ := h i (mem_insert _ _) m₁ (L ++ L₁) h1
      (hBase i L L₁ (hB i (mem_insert _ _)))
    refine ⟨m₂, L₁ ++ L₂, by simpa [List.append_assoc] using h3, ?_⟩
    rintro j (rfl | hj)
    · simpa [List.append_assoc] using h4
    · have := hQ j (L ++ L₁) L₂ (h2 j hj)
      simpa [List.append_assoc] using this

/-- what the finite tree of a node `(x,b,z)` achieves: the end nodes `(x',b',z')` have states in `T`,
the second inequality of (7.4) is passed on, and (7.6) holds for `p` functionals.
The offset `a` stands for the translation of `K` after which `x₀ = 0` in the paper. -/
def Reached (a : X) (T : Set (X × ℝ)) (p : ℕ) (ν : X × ℝ × X) (L : List X) : Prop :=
  ∃ E : Set (X × ℝ × X), E.Finite ∧
    (∀ e ∈ E, (e.1, e.2.1) ∈ T ∧ e.2.2 ∈ lspan L ∧
      ‖e.2.2 - (e.1 - a)‖ ≤ ‖ν.2.2 - (ν.1 - a)‖ + (ν.2.1 - e.2.1)) ∧
    ∀ f : Fin p → (X →L[ℝ] ℝ), (∀ j, ‖f j‖ ≤ 1) →
      ∃ e ∈ E, ∀ j, |f j (e.2.2 - ν.2.2)| ≤ ν.2.1 - e.2.1

lemma Reached.append {a : X} {T : Set (X × ℝ)} {p : ℕ} {ν : X × ℝ × X} {L : List X} (L' : List X)
    (h : Reached a T p ν L) : Reached a T p ν (L ++ L') := by
  obtain ⟨E, hE, h1, h2⟩ := h
  exact ⟨E, hE, fun e he => ⟨(h1 e he).1, lspan_mono_append L L' (h1 e he).2.1, (h1 e he).2.2⟩, h2⟩

/-- the finite tree of a node whose state lies in `forced N T` -/
theorem tree {K : Set X} {β : ℝ} (hβ : 0 ≤ β) {N T : Set (X × ℝ)} (hT : T ⊆ N) (p : ℕ)
    (a : X) : ∀ q ∈ forced K (HasBasis β) N T, ∀ z m L, Adm β m L → z ∈ lspan L →
      ∃ m' L', Adm β m' (L ++ L') ∧ Reached a T p (q.1, q.2, z) (L ++ L') := by
  let F : Set (X × ℝ) := {q | q ∈ N ∧ ∀ z m L, Adm β m L → z ∈ lspan L →
      ∃ m' L', Adm β m' (L ++ L') ∧ Reached a T p (q.1, q.2, z) (L ++ L')}
  suffices hF : T ⊆ F ∧ ClosedIn K (HasBasis β) N F from fun q hq => (hq F hF).2
  refine ⟨?_, fun q hq => hq.1, ?_⟩
  · -- states in `T`: the node itself is the only end node
    intro q hq
    refine ⟨hT hq, fun z m L hL hz => ⟨m, [], by simpa using hL, {(q.1, q.2, z)}, finite_singleton _,
      ?_, ?_⟩⟩
    · rintro e rfl
      exact ⟨hq, by simpa using hz, by simp⟩
    · intro f _
      exact ⟨_, rfl, fun j => by simp⟩
  · rintro ⟨x, b⟩ hq ⟨ε, h0, h1, h2⟩
    refine ⟨hq, fun z m L hL hz => ?_⟩
    simp only at h1 h2
    obtain ⟨Γ, hΓ, _, hstep⟩ := adm_step hβ hL
    -- a good `(Γ,p,ε)`-step from `x` into `F`
    have h3 : ∃ s, GoodStep K (HasBasis β) Γ p ε x s ∧
        ∀ y ∈ s, y.1 ∈ K ∧ (y.1, b - ε) ∈ F := by
      by_contra hcon
      refine h2 ⟨Γ, p, hΓ, fun s hs h => hcon ⟨s, hs, fun y hy => h y hy⟩⟩
    obtain ⟨s, hs, hsF⟩ := h3
    obtain ⟨H, ⟨B, hB, rfl⟩, hv, hH⟩ := hs.g3
    have hL1 := hstep B hB hv
    obtain ⟨m', L', h4, h5⟩ := iterate (β := β) s hs.fin (fun y L => z + y.2 ∈ lspan L)
      (fun y L => Reached a T p (y.1, b - ε, z + y.2) L)
      (fun y L L' h => lspan_mono_append L L' h) (fun y L L' h => h.append L')
      (fun y hy m L hL h => (hsF y hy).2.2 (z + y.2) m L hL h) (m + 1) (L ++ B) hL1
      (fun y hy => Submodule.add_mem _ (lspan_mono_append L B hz) (lspan_append_right L B (hH y hy)))
    refine ⟨m', B ++ L', by simpa [List.append_assoc] using h4, ?_⟩
    rw [← List.append_assoc]
    choose! E hE1 hE2 hE3 using h5
    refine ⟨⋃ y ∈ s, E y, hs.fin.biUnion hE1, ?_, ?_⟩
    · intro e he
      obtain ⟨y, hy, he⟩ := mem_iUnion₂.mp he
      obtain ⟨h6, h7, h8⟩ := hE2 y hy e he
      refine ⟨h6, h7, h8.trans ?_⟩
      have h9 := hs.g1 y hy
      have h10 : ‖z + y.2 - (y.1 - a)‖ ≤ ‖z - (x - a)‖ + ‖x + y.2 - y.1‖ := by
        calc ‖z + y.2 - (y.1 - a)‖ = ‖(z - (x - a)) + (x + y.2 - y.1)‖ := by congr 1; abel
          _ ≤ _ := norm_add_le _ _
      simp only
      linarith
    · intro f hf
      obtain ⟨y, hy, hy'⟩ := hs.g2 f hf
      obtain ⟨e, he, he'⟩ := hE3 y hy f hf
      refine ⟨e, mem_iUnion₂.mpr ⟨y, hy, he⟩, fun j => ?_⟩
      have h11 := hy' j
      have h12 := he' j
      simp only at h12 ⊢
      have : f j (e.2.2 - z) = f j (e.2.2 - (z + y.2)) + f j y.2 := by
        rw [← map_add]; congr 1; abel
      rw [this]
      calc _ ≤ |f j (e.2.2 - (z + y.2))| + |f j y.2| := abs_add_le _ _
        _ ≤ b - e.2.1 := by linarith

/-- Sections 6 and 7 together: if the statement of Proposition 14 holds for a complete nonempty set
`K` with `diam K ≤ 1` and with the constant `β` in (g3), then there are a sequence `e` of nonzero
vectors with basis constant at most `2 + 4β`, a nonempty bounded set `A₀` in its linear span and
`δ > 0` such that every basic weak neighbourhood of every `z ∈ A₀` contains a point of `A₀` whose
distance from `z` is at least `δ`. -/
theorem construction {K : Set X} (hKc : IsComplete K) (hKne : K.Nonempty)
    (hdiam : ∀ x ∈ K, ∀ y ∈ K, ‖x - y‖ ≤ 1) {β : ℝ} (hβ : 0 ≤ β) {ℓ : X → ℝ}
    (hℓ : LocalSteps K (HasBasis β) ℓ) :
    ∃ (e : ℕ → X) (A₀ : Set X) (δ R : ℝ), (∀ i, e i ≠ 0) ∧
      (∀ (a : ℕ → ℝ) (m n : ℕ), m ≤ n →
        ‖∑ i ∈ Finset.range m, a i • e i‖ ≤ (2 + 4 * β) * ‖∑ i ∈ Finset.range n, a i • e i‖) ∧
      A₀.Nonempty ∧ A₀ ⊆ Submodule.span ℝ (range e) ∧ (∀ z ∈ A₀, ‖z‖ ≤ R) ∧ 0 < δ ∧
      ∀ z ∈ A₀, ∀ (k : ℕ) (f : Fin k → (X →L[ℝ] ℝ)) (τ : ℝ), 0 < τ →
        ∃ z' ∈ A₀, (∀ j, |f j (z' - z)| ≤ τ) ∧ δ ≤ ‖z' - z‖ := by
  obtain ⟨N, x₀, b₀, ρ, hN, h0, hρ, hreach⟩ := prop18 hKc hKne hdiam hℓ
  have hb₀ : 0 < b₀ := (hN.1 _ h0).2
  have hx₀ : x₀ ∈ K := (hN.1 _ h0).1
  -- (7.1); stages are numbered from 0, so `c p = 2^{-(p+1)} min(b₀/4, ρ/16)`
  set c₀ := min (b₀ / 4) (ρ / 16) with hc₀
  have hc₀pos : 0 < c₀ := by positivity
  let c : ℕ → ℝ := fun p => (1 / 2 : ℝ) ^ (p + 1) * c₀
  have hcpos : ∀ p, 0 < c p := fun p => by positivity
  -- `sc p` is the sum of the `c i`, `i < p`
  let sc : ℕ → ℝ := fun p => (1 - (1 / 2 : ℝ) ^ p) * c₀
  have hsc : ∀ p, sc (p + 1) = sc p + c p := by intro p; simp only [sc, c]; ring
  have hscle : ∀ p, sc p + c p < c₀ := by
    intro p
    have : (0 : ℝ) < (1 / 2) ^ p := by positivity
    simp only [sc, c, pow_succ]
    nlinarith
  -- the start is the node `(x₀, b₀, 0)`.  The paper translates `K` such that `x₀ = 0`; here the
  -- offset `x₀` is written explicitly.
  let St := {q : (ℕ × List X) × Set (X × ℝ × X) // Adm β q.1.1 q.1.2 ∧ q.2.Finite ∧ q.2.Nonempty}
  let Inv : ℕ → St → Prop := fun p q => ∀ ν ∈ q.1.2, (ν.1, ν.2.1) ∈ N ∧ b₀ - sc p ≤ ν.2.1 ∧
    ν.2.2 ∈ lspan q.1.1.2 ∧ ‖ν.2.2 - (ν.1 - x₀)‖ ≤ b₀ - ν.2.1
  have hstage : ∀ p, ∀ q : St, Inv p q → ∃ q' : St, Inv (p + 1) q' ∧
      (∃ L', q'.1.1.2 = q.1.1.2 ++ L') ∧ q.1.2 ⊆ q'.1.2 ∧
      ∀ ν ∈ q.1.2, ∀ f : Fin p → (X →L[ℝ] ℝ), (∀ j, ‖f j‖ ≤ 1) →
        ∃ ν' ∈ q'.1.2, (∀ j, |f j (ν'.2.2 - ν.2.2)| ≤ c p) ∧ 7 * ρ / 8 ≤ ‖ν'.2.2 - ν.2.2‖ := by
    rintro p ⟨⟨⟨m, L⟩, M⟩, hL, hM, hMne⟩ hI
    simp only [Inv] at hI hL hM hMne ⊢
    have hc1 : c₀ ≤ b₀ / 4 := min_le_left _ _
    have hc2 : c₀ ≤ ρ / 16 := min_le_right _ _
    have hcp := hcpos p
    have hs1 := hscle p
    have hs2 := hsc p
    obtain ⟨m', L', hL', hR⟩ := iterate (β := β) M hM (fun ν L => ν.2.2 ∈ lspan L)
      (fun ν L => Reached x₀ (target N ν.1 ν.2.1 ρ (c p)) p ν L)
      (fun ν L L' h => lspan_mono_append L L' h) (fun ν L L' h => h.append L')
      (fun ν hν m L hL h => by
        obtain ⟨h1, h2, h3, h4⟩ := hI ν hν
        have h5 := hreach ν.1 ν.2.1 h1 (by linarith) (c p) hcp (by linarith)
        exact tree hβ (fun q (hq : q ∈ target N ν.1 ν.2.1 ρ (c p)) => hq.1) p x₀ (ν.1, ν.2.1) h5
          ν.2.2 m L hL h)
      m L hL (fun ν hν => (hI ν hν).2.2.1)
    choose! E hE1 hE2 hE3 using hR
    refine ⟨⟨⟨⟨m', L ++ L'⟩, M ∪ ⋃ ν ∈ M, E ν⟩, hL', hM.union (hM.biUnion hE1),
      hMne.mono subset_union_left⟩, ?_, ⟨L', rfl⟩, subset_union_left, ?_⟩
    · rintro ν (hν | hν)
      · obtain ⟨h1, h2, h3, h4⟩ := hI ν hν
        exact ⟨h1, by linarith, lspan_mono_append L L' h3, h4⟩
      · obtain ⟨μ, hμ, hν⟩ := mem_iUnion₂.mp hν
        obtain ⟨h1, h2, h3, h4⟩ := hI μ hμ
        obtain ⟨⟨h5, h6, h7⟩, h8, h9⟩ := hE2 μ hμ ν hν
        simp only at h7
        exact ⟨h5, by linarith, h8, by linarith⟩
    · intro ν hν f hf
      obtain ⟨h1, h2, h3, h4⟩ := hI ν hν
      obtain ⟨e, he, he'⟩ := hE3 ν hν f hf
      obtain ⟨⟨h5, h6, h7⟩, h8, h9⟩ := hE2 ν hν e he
      simp only at h6 h7
      refine ⟨e, Or.inr (mem_iUnion₂.mpr ⟨ν, hν, he⟩), fun j => (he' j).trans (by linarith), ?_⟩
      have h10 : ‖e.1 - ν.1‖ ≤ ‖e.2.2 - ν.2.2‖ + ‖e.2.2 - (e.1 - x₀)‖ + ‖ν.2.2 - (ν.1 - x₀)‖ := by
        calc ‖e.1 - ν.1‖ = ‖(e.2.2 - ν.2.2) - (e.2.2 - (e.1 - x₀)) + (ν.2.2 - (ν.1 - x₀))‖ := by
              congr 1; abel
          _ ≤ ‖(e.2.2 - ν.2.2) - (e.2.2 - (e.1 - x₀))‖ + ‖ν.2.2 - (ν.1 - x₀)‖ := norm_add_le _ _
          _ ≤ _ := by gcongr; exact norm_sub_le _ _
      linarith
  -- the infinite construction
  let q₀ : St := ⟨⟨⟨0, []⟩, {(x₀, b₀, 0)}⟩, ⟨by simp, by intro a m; simp [psum]⟩, finite_singleton _,
    singleton_nonempty _⟩
  have hq₀ : Inv 0 q₀ := by
    rintro ν rfl
    simp [sc, h0]
  choose! nxt hn1 hn2 hn3 hn4 using hstage
  let sq : ℕ → St := fun n => Nat.rec q₀ (fun p q => nxt p q) n
  have hsq : ∀ n, sq (n + 1) = nxt n (sq n) := fun n => rfl
  have hInv : ∀ n, Inv n (sq n) := by
    intro n
    induction n with
    | zero => exact hq₀
    | succ n ih => exact hn1 n (sq n) ih
  set L : ℕ → List X := fun n => (sq n).1.1.2 with hLdef
  set M : ℕ → Set (X × ℝ × X) := fun n => (sq n).1.2 with hMdef
  have hLadm : ∀ n, BasicList (2 + 4 * β) (L n) := by
    intro n
    have h := (sq n).2.1
    refine ⟨h.1, fun a m => (h.2 a m).trans ?_⟩
    have ht := tt_gt (sq n).1.1.1
    gcongr
    rw [div_le_iff₀ (by linarith)]
    nlinarith
  have hLext : ∀ n m, n ≤ m → ∃ D, L m = L n ++ D := by
    intro n m hnm
    induction m, hnm using Nat.le_induction with
    | base => exact ⟨[], by simp⟩
    | succ m _ ih =>
      obtain ⟨D, hD⟩ := ih
      obtain ⟨D', hD'⟩ := hn2 m (sq m) (hInv m)
      exact ⟨D ++ D', by rw [← List.append_assoc, ← hD]; exact hD'⟩
  have hMmono : Monotone M := monotone_nat_of_le_succ fun n => hn3 n (sq n) (hInv n)
  have hMstep : ∀ p, ∀ ν ∈ M p, ∀ f : Fin p → (X →L[ℝ] ℝ), (∀ j, ‖f j‖ ≤ 1) →
      ∃ ν' ∈ M (p + 1), (∀ j, |f j (ν'.2.2 - ν.2.2)| ≤ c p) ∧ 7 * ρ / 8 ≤ ‖ν'.2.2 - ν.2.2‖ :=
    fun p => hn4 p (sq p) (hInv p)
  have hc0 : Tendsto c atTop (𝓝 0) := by
    have : Tendsto (fun p : ℕ => (1 / 2 : ℝ) ^ (p + 1) * c₀) atTop (𝓝 (0 * c₀)) :=
      ((tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)).comp
        (tendsto_add_atTop_nat 1)).mul_const c₀
    rw [zero_mul] at this
    exact this
  set A₀ : Set X := {z | ∃ p, ∃ ν ∈ M p, z = ν.2.2} with hA₀
  -- weak neighbourhoods of points of `A₀`
  have hweak : ∀ z ∈ A₀, ∀ (k : ℕ) (f : Fin k → (X →L[ℝ] ℝ)) (τ : ℝ), 0 < τ →
      ∃ z' ∈ A₀, (∀ j, |f j (z' - z)| ≤ τ) ∧ 7 * ρ / 8 ≤ ‖z' - z‖ := by
    rintro _ ⟨p₀, ν, hν, rfl⟩ k f τ hτ
    set C : ℝ := 1 + ∑ j, ‖f j‖ with hC
    have hCpos : 0 < C := by positivity
    have hfC : ∀ j, ‖f j‖ ≤ C := fun j => by
      have := Finset.single_le_sum (f := fun j => ‖f j‖) (fun i _ => norm_nonneg _) (Finset.mem_univ j)
      linarith
    obtain ⟨p, hp1, hp2, hp3⟩ : ∃ p, p₀ ≤ p ∧ k ≤ p ∧ c p < τ / C := by
      have h1 := hc0.eventually (gt_mem_nhds (show (0 : ℝ) < τ / C by positivity))
      obtain ⟨p, h2, h3⟩ := (h1.and (eventually_ge_atTop (max p₀ k))).exists
      exact ⟨p, (le_max_left _ _).trans h3, (le_max_right _ _).trans h3, h2⟩
    obtain ⟨ν', hν', h1, h2⟩ := hMstep p ν (hMmono hp1 hν)
      (fun i => if h : i.val < k then C⁻¹ • f ⟨i.val, h⟩ else 0) (by
        intro i
        by_cases h : i.val < k
        · simp only [h, dite_true, norm_smul, norm_inv, Real.norm_eq_abs, abs_of_pos hCpos]
          rw [inv_mul_le_iff₀ hCpos, mul_one]
          exact hfC _
        · simp [h])
    refine ⟨ν'.2.2, ⟨p + 1, ν', hν', rfl⟩, fun j => ?_, h2⟩
    have h3 := h1 ⟨j.val, lt_of_lt_of_le j.isLt hp2⟩
    simp only [j.isLt, dite_true, Fin.eta, FunLike.coe_smul, Pi.smul_apply, smul_eq_mul, abs_mul,
      abs_inv, abs_of_pos hCpos] at h3
    rw [inv_mul_le_iff₀ hCpos] at h3
    have h4 : c p * C < τ := by rwa [lt_div_iff₀ hCpos] at hp3
    linarith
  have hA₀span : ∀ p, ∀ ν ∈ M p, ν.2.2 ∈ lspan (L p) := fun p ν hν => (hInv p ν hν).2.2.1
  -- the lengths are unbounded, because `A₀` has the property `hweak`
  have hlen : ∀ n, ∃ p, n ≤ (L p).length := by
    by_contra hcon
    push Not at hcon
    obtain ⟨n, hn⟩ := hcon
    obtain ⟨_, ⟨p₀, rfl⟩, hmin⟩ := (wellFounded_lt (α := ℕ)).has_min
      (range fun p => n - (L p).length) (range_nonempty _)
    have hmax : ∀ p, (L p).length ≤ (L p₀).length := by
      intro p
      have h1 := hmin _ ⟨p, rfl⟩
      have h2 := hn p
      have h3 := hn p₀
      simp only at h1
      omega
    have hall : ∀ z ∈ A₀, z ∈ lspan (L p₀) := by
      rintro _ ⟨p, ν, hν, rfl⟩
      have h1 := hA₀span p ν hν
      rcases le_total p p₀ with h | h
      · obtain ⟨D, hD⟩ := hLext p p₀ h
        rw [hD]
        exact lspan_mono_append _ _ h1
      · obtain ⟨D, hD⟩ := hLext p₀ p h
        have h2 := hmax p
        rw [hD, List.length_append] at h2
        have h3 : D = [] := List.length_eq_zero_iff.mp (by omega)
        rw [hD, h3, List.append_nil] at h1
        exact h1
    obtain ⟨Γ, hΓ, _, hnorm⟩ := exists_norming (lspan (L p₀)) (θ := 2) (by norm_num)
    obtain ⟨k, f, hf⟩ := hΓ.fin_embedding
    obtain ⟨ν, hν⟩ := (sq 0).2.2.2
    have hz : ν.2.2 ∈ A₀ := ⟨0, ν, hν, rfl⟩
    obtain ⟨z', hz', h1, h2⟩ := hweak _ hz k f (ρ / 8) (by positivity)
    obtain ⟨g, hg, hg'⟩ := hnorm (z' - ν.2.2) (Submodule.sub_mem _ (hall _ hz') (hall _ hz))
    rw [← hf] at hg
    obtain ⟨j, rfl⟩ := hg
    have h3 := (le_abs_self _).trans (h1 j)
    linarith
  -- the infinite sequence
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
  refine ⟨e, A₀, 7 * ρ / 8, 1 + c₀, ?_, ?_, ?_, ?_, ?_, by positivity, hweak⟩
  · intro i
    have hi' : i < (L (pp i)).length := hpp i
    simp only [e]
    rw [List.getD_eq_getElem _ _ hi']
    exact (hLadm (pp i)).1 _ (List.getElem_mem hi')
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
    exact (hLadm p).2 a' m
  · obtain ⟨ν, hν⟩ := (sq 0).2.2.2
    exact ⟨ν.2.2, 0, ν, hν, rfl⟩
  · rintro _ ⟨p, ν, hν, rfl⟩
    refine (Submodule.span_mono ?_) (hA₀span p ν hν)
    intro v hv
    obtain ⟨i, hi, rfl⟩ := List.mem_iff_getElem.mp hv
    exact ⟨i, by rw [← he p i hi, List.getD_eq_getElem _ _ hi]⟩
  · rintro _ ⟨p, ν, hν, rfl⟩
    obtain ⟨h1, h2, h3, h4⟩ := hInv p ν hν
    have h5 : ‖ν.1 - x₀‖ ≤ 1 := hdiam _ (hN.1 _ h1).1 _ hx₀
    have h6 : ‖ν.2.2‖ ≤ ‖ν.2.2 - (ν.1 - x₀)‖ + ‖ν.1 - x₀‖ := by
      calc ‖ν.2.2‖ = ‖(ν.2.2 - (ν.1 - x₀)) + (ν.1 - x₀)‖ := by congr 1; abel
        _ ≤ _ := norm_add_le _ _
    have h7 := hscle p
    have h8 := hcpos p
    linarith

end P003

#print axioms P003.construction
