import DPPDuals.Weak

/-!
# Functionals on `ℓ_∞`-sums: replacement for the control measure

`Big φ M γ` says `|φ|(M) > γ` in the notation of `CONSTRUCTOR.md` 5.0: some `x` in the unit ball that
is supported on the set of coordinates `M` has `φ x > γ`.

* `lemma7`: if `φ k → 0` weakly and `Big (φ k) (N k) γ` for all `k`, then some ultrafilter contains
  `N k` for infinitely many `k`. This replaces the control measure `ν` and Lemma 7.
* `lemmaB`: if `ξ i → 0` weakly in `lp E ∞` and `φ i → 0` weakly in the dual, then `φ i (K (ξ i)) → 0`
  for operators `(K x) n = T n (x n) • b n` of rank one in every coordinate. This replaces
  Grothendieck's theorem (Fact B).
-/

open Filter Topology
open scoped ENNReal

set_option linter.unusedSectionVars false

namespace DPPDuals

/-! ### Extraction of subsequences -/

lemma exists_strictMono_pairs (P : ℕ → ℕ → ℕ → Prop) (h : ∀ l j, ∀ᶠ k in atTop, P l j k) :
    ∃ g : ℕ → ℕ, StrictMono g ∧ ∀ j l, j < l → P l (g j) (g l) := by
  have h' : ∀ l m, ∃ K, ∀ k, K ≤ k → ∀ j, j ≤ m → P l j k := by
    intro l m
    have : ∀ᶠ k in atTop, ∀ j ∈ Finset.range (m + 1), P l j k :=
      (Finset.eventually_all _).2 fun j _ => h l j
    obtain ⟨K, hK⟩ := eventually_atTop.1 this
    exact ⟨K, fun k hk j hj => hK k hk j (Finset.mem_range.2 (by omega))⟩
  choose K hK using h'
  let g : ℕ → ℕ := fun n => Nat.rec 0 (fun l gl => max (gl + 1) (K (l + 1) gl)) n
  have hg : ∀ l, g (l + 1) = max (g l + 1) (K (l + 1) (g l)) := fun l => rfl
  have hmono : StrictMono g := strictMono_nat_of_lt_succ fun l => by
    rw [hg]; exact lt_of_lt_of_le (Nat.lt_succ_self _) (le_max_left _ _)
  refine ⟨g, hmono, fun j l hjl => ?_⟩
  obtain ⟨l', rfl⟩ : ∃ l', l = l' + 1 := ⟨l - 1, by omega⟩
  exact hK (l' + 1) (g l') _ (by rw [hg]; exact le_max_right _ _) _
    (hmono.monotone (by omega))

lemma sum_half_pow_le (A : Finset ℕ) : ∑ k ∈ A, (1 / 2 : ℝ) ^ k ≤ 2 := by
  have h := summable_geometric_two.sum_le_tsum A fun k _ => by positivity
  rwa [tsum_geometric_two] at h

variable {E : ℕ → Type*} [∀ n, NormedAddCommGroup (E n)] [∀ n, NormedSpace ℝ (E n)]

/-! ### Elements of `lp E ∞` -/

/-- The element of `lp E ∞` with the given coordinates. -/
noncomputable def mkLp (x : ∀ n, E n) (C : ℝ) (h : ∀ n, ‖x n‖ ≤ C) : lp E ∞ :=
  ⟨x, memℓp_infty ⟨C, by rintro _ ⟨n, rfl⟩; exact h n⟩⟩

lemma mkLp_apply (x : ∀ n, E n) (C : ℝ) (h : ∀ n, ‖x n‖ ≤ C) (n : ℕ) : mkLp x C h n = x n := rfl

lemma norm_coord_le (x : lp E ∞) (n : ℕ) : ‖x n‖ ≤ ‖x‖ :=
  lp.norm_apply_le_norm ENNReal.top_ne_zero x n

lemma norm_mkLp_le {x : ∀ n, E n} {C : ℝ} (h : ∀ n, ‖x n‖ ≤ C) (hC : 0 ≤ C) : ‖mkLp x C h‖ ≤ C :=
  lp.norm_le_of_forall_le hC h

open Classical in
/-- Restriction to a set of coordinates. -/
noncomputable def res (M : Set ℕ) (x : lp E ∞) : lp E ∞ :=
  mkLp (fun n => if n ∈ M then x n else 0) ‖x‖ (fun n => by
    split_ifs
    · exact norm_coord_le x n
    · simp)

lemma res_mem {M : Set ℕ} (x : lp E ∞) {n : ℕ} (h : n ∈ M) : res M x n = x n := by
  simp [res, mkLp_apply, h]

lemma res_notMem {M : Set ℕ} (x : lp E ∞) {n : ℕ} (h : n ∉ M) : res M x n = 0 := by
  simp [res, mkLp_apply, h]

lemma norm_res_le (M : Set ℕ) (x : lp E ∞) : ‖res M x‖ ≤ ‖x‖ :=
  norm_mkLp_le _ (norm_nonneg _)

lemma res_add_res_compl (M : Set ℕ) (x : lp E ∞) : res M x + res Mᶜ x = x := by
  apply lp.ext
  funext n
  rw [lp.coeFn_add, Pi.add_apply]
  by_cases h : n ∈ M
  · rw [res_mem x h, res_notMem x (by simpa using h), add_zero]
  · rw [res_notMem x h, res_mem x (by simpa using h), zero_add]

/-- `|φ|(M) > γ`. -/
def Big (φ : lp E ∞ →L[ℝ] ℝ) (M : Set ℕ) (γ : ℝ) : Prop :=
  ∃ x : lp E ∞, ‖x‖ ≤ 1 ∧ (∀ n, n ∉ M → x n = 0) ∧ γ < φ x

lemma le_of_not_big {φ : lp E ∞ →L[ℝ] ℝ} {M : Set ℕ} {γ : ℝ} (h : ¬ Big φ M γ) (y : lp E ∞)
    (hy : ∀ n, n ∉ M → y n = 0) : |φ y| ≤ γ * ‖y‖ := by
  have key : ∀ y : lp E ∞, (∀ n, n ∉ M → y n = 0) → φ y ≤ γ * ‖y‖ := by
    intro y hy
    rcases eq_or_ne y 0 with h0 | h0
    · simp [h0]
    · have hpos : 0 < ‖y‖ := norm_pos_iff.2 h0
      by_contra hcon
      push Not at hcon
      apply h
      refine ⟨‖y‖⁻¹ • y, ?_, fun n hn => ?_, ?_⟩
      · rw [norm_smul, norm_inv, norm_norm, inv_mul_cancel₀ hpos.ne']
      · rw [lp.coeFn_smul, Pi.smul_apply, hy n hn, smul_zero]
      · rw [map_smul, smul_eq_mul, lt_inv_mul_iff₀ hpos, mul_comm]; exact hcon
  rw [abs_le]
  constructor
  · have := key (-y) (fun n hn => by rw [lp.coeFn_neg, Pi.neg_apply, hy n hn, neg_zero])
    rw [map_neg, norm_neg] at this
    linarith
  · exact key y hy

lemma not_big_empty (φ : lp E ∞ →L[ℝ] ℝ) {γ : ℝ} (hγ : 0 ≤ γ) : ¬ Big φ ∅ γ := by
  rintro ⟨x, -, hx, h⟩
  have : x = 0 := by
    apply lp.ext
    funext n
    exact hx n (by simp)
  rw [this, map_zero] at h
  linarith

/-- If no ultrafilter contains infinitely many `N k`, then `|φ|(N k) → 0` for every single `φ`. -/
lemma eventually_not_big (N : ℕ → Set ℕ) (hN : ∀ U : Ultrafilter ℕ, ∀ᶠ k in atTop, N k ∉ U)
    (φ : lp E ∞ →L[ℝ] ℝ) {γ : ℝ} (hγ : 0 < γ) : ∀ᶠ k in atTop, ¬ Big φ (N k) γ := by
  classical
  by_contra hcon
  rw [not_eventually] at hcon
  simp only [not_not] at hcon
  obtain ⟨g, hg, hbig⟩ := extraction_of_frequently_atTop hcon
  choose x hx1 hx0 hxφ using hbig
  let G : ℕ → C(Ultrafilter ℕ, ℝ) := fun k =>
    ⟨fun U => if N (g k) ∈ U then 1 else 0, by
      have h1 : IsClopen {U : Ultrafilter ℕ | N (g k) ∈ U} :=
        ⟨ultrafilter_isClosed_basic _, ultrafilter_isOpen_basic _⟩
      exact continuous_const.if (by
        intro U hU
        rw [h1.frontier_eq] at hU
        exact absurd hU (Set.notMem_empty _)) continuous_const⟩
  have hGv : ∀ k U, G k U = if N (g k) ∈ U then 1 else 0 := fun k U => rfl
  obtain ⟨A, a, ha0, ha1, ha⟩ := exists_convex_comb_le G
    (fun k U => by rw [hGv]; split_ifs <;> norm_num)
    (fun k U => by rw [hGv]; split_ifs <;> norm_num)
    (fun U => by
      apply tendsto_const_nhds.congr'
      filter_upwards [hg.tendsto_atTop.eventually (hN U)] with k hk
      rw [hGv]; simp [hk])
    (show 0 < γ / (2 * (‖φ‖ + 1)) by positivity)
  have hz : ‖∑ k ∈ A, a k • x k‖ ≤ γ / (2 * (‖φ‖ + 1)) := by
    apply lp.norm_le_of_forall_le (by positivity)
    intro n
    have h1 := ha (pure n)
    refine le_trans ?_ h1
    rw [lp.coeFn_sum, Finset.sum_apply]
    refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun k _ => ?_)
    rw [lp.coeFn_smul, Pi.smul_apply, norm_smul, Real.norm_of_nonneg (ha0 k)]
    refine mul_le_mul_of_nonneg_left ?_ (ha0 k)
    rw [hGv]
    by_cases hn : n ∈ N (g k)
    · rw [ite_eq_left (by simpa using hn)]
      exact (norm_coord_le _ n).trans (hx1 k)
    · rw [ite_eq_right (by simpa using hn), hx0 k n hn, norm_zero]
  have h2 : γ ≤ φ (∑ k ∈ A, a k • x k) := by
    rw [map_sum]
    calc γ = ∑ k ∈ A, a k * γ := by rw [← Finset.sum_mul, ha1, one_mul]
      _ ≤ _ := Finset.sum_le_sum fun k _ => by
        rw [map_smul, smul_eq_mul]
        exact mul_le_mul_of_nonneg_left (hxφ k).le (ha0 k)
  have h3 : φ (∑ k ∈ A, a k • x k) ≤ ‖φ‖ * (γ / (2 * (‖φ‖ + 1))) :=
    (le_abs_self _).trans ((φ.le_opNorm _).trans (mul_le_mul_of_nonneg_left hz (norm_nonneg _)))
  have h4 : ‖φ‖ * (γ / (2 * (‖φ‖ + 1))) < γ := by
    rw [mul_div_assoc', div_lt_iff₀ (by positivity)]
    nlinarith [norm_nonneg φ]
  linarith

/-- Fact A for bounded (hence for all) weakly null sequences. -/
lemma factA' {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F] {x : ℕ → F} (hx : WeaklyNull x)
    {δ : ℝ} (hδ : 0 < δ) :
    ∃ (A : Finset ℕ) (a : ℕ → ℝ), (∀ i, 0 ≤ a i) ∧ ∑ i ∈ A, a i = 1 ∧
      ∀ e : ℕ → ℝ, (∀ i, |e i| ≤ 1) → ‖∑ i ∈ A, (e i * a i) • x i‖ ≤ δ := by
  obtain ⟨C, hC, hb⟩ := hx.bounded
  have hx' : WeaklyNull (fun i => C⁻¹ • x i) := by
    intro φ
    have := (hx φ).const_mul C⁻¹
    simpa using this
  obtain ⟨A, a, h0, h1, h2⟩ := factA hx' (fun i => by
    rw [norm_smul, norm_inv, Real.norm_of_nonneg hC.le, inv_mul_le_iff₀ hC, mul_one]
    exact hb i) (div_pos hδ hC)
  refine ⟨A, a, h0, h1, fun e he => ?_⟩
  have h3 := h2 e he
  have h4 : ∑ i ∈ A, (e i * a i) • C⁻¹ • x i = C⁻¹ • ∑ i ∈ A, (e i * a i) • x i := by
    rw [Finset.smul_sum]
    exact Finset.sum_congr rfl fun i _ => smul_comm _ _ _
  rw [h4, norm_smul, norm_inv, Real.norm_of_nonneg hC.le, inv_mul_le_iff₀ hC,
    mul_div_cancel₀ _ hC.ne'] at h3
  exact h3

/-- Removing the coordinates in finitely many small sets, one set at a time. -/
lemma remove_sets (ψ : lp E ∞ →L[ℝ] ℝ) (N : ℕ → Set ℕ) (c : ℕ → ℝ) (B : Finset ℕ)
    (hB : ∀ b ∈ B, ¬ Big ψ (N b) (c b)) (hc : ∀ b ∈ B, 0 ≤ c b) (x : lp E ∞) (hx : ‖x‖ ≤ 1) :
    ∃ y : lp E ∞, ‖y‖ ≤ 1 ∧ (∀ n, (∃ b ∈ B, n ∈ N b) → y n = 0) ∧ (∀ n, y n = 0 ∨ y n = x n) ∧
      ψ x - ∑ b ∈ B, c b ≤ ψ y := by
  classical
  induction B using Finset.induction_on with
  | empty => exact ⟨x, hx, by simp, fun n => Or.inr rfl, by simp⟩
  | insert b B hb ih =>
    obtain ⟨y, hy1, hy0, hyx, hyψ⟩ := ih (fun b' hb' => hB b' (Finset.mem_insert_of_mem hb'))
      (fun b' hb' => hc b' (Finset.mem_insert_of_mem hb'))
    refine ⟨res (N b)ᶜ y, (norm_res_le _ _).trans hy1, ?_, ?_, ?_⟩
    · rintro n ⟨b', hb', hn⟩
      rcases Finset.mem_insert.1 hb' with h | h
      · subst h; exact res_notMem _ (by simpa using hn)
      · by_cases hnb : n ∈ (N b)ᶜ
        · rw [res_mem _ hnb]; exact hy0 n ⟨b', h, hn⟩
        · exact res_notMem _ hnb
    · intro n
      by_cases hnb : n ∈ (N b)ᶜ
      · rw [res_mem _ hnb]; exact hyx n
      · exact Or.inl (res_notMem _ hnb)
    · have h1 := le_of_not_big (hB b (Finset.mem_insert_self b B)) (res (N b) y)
        (fun n hn => res_notMem _ hn)
      have h2 : c b * ‖res (N b) y‖ ≤ c b := by
        have := mul_le_mul_of_nonneg_left ((norm_res_le (N b) y).trans hy1)
          (hc b (Finset.mem_insert_self b B))
        linarith
      have h3 : ψ y = ψ (res (N b) y) + ψ (res (N b)ᶜ y) := by
        rw [← map_add, res_add_res_compl]
      have h4 := le_abs_self (ψ (res (N b) y))
      rw [Finset.sum_insert hb]
      linarith

/-- **Replacement for Lemma 7.** If `φ k → 0` weakly and `|φ k|(N k) > γ` for all `k`, then there is an
ultrafilter that contains `N k` for infinitely many `k`. -/
lemma lemma7 {φ : ℕ → (lp E ∞ →L[ℝ] ℝ)} (hφ : WeaklyNull φ) (N : ℕ → Set ℕ) {γ : ℝ} (hγ : 0 < γ)
    (hbig : ∀ k, Big (φ k) (N k) γ) : ∃ U : Ultrafilter ℕ, ∃ᶠ k in atTop, N k ∈ U := by
  classical
  by_contra hcon
  push Not at hcon
  have hN : ∀ U : Ultrafilter ℕ, ∀ᶠ k in atTop, N k ∉ U := fun U => by
    simpa [Filter.Frequently] using hcon U
  -- a subsequence with `|φ_{g j}|(N_{g l}) ≤ γ 2^{-(l+2)}` for `j < l`
  obtain ⟨g, hg, hgbig⟩ := exists_strictMono_pairs
    (fun l j k => ¬ Big (φ j) (N k) (γ / 4 * (1 / 2) ^ l))
    (fun l j => eventually_not_big N hN (φ j) (by positivity))
  obtain ⟨A, a, ha0, ha1, ha⟩ := factA' (hφ.comp hg.tendsto_atTop) (show 0 < γ / 4 by positivity)
  choose x hx1 hx0 hxφ using hbig
  -- make the supports disjoint
  have hy : ∀ k, ∃ y : lp E ∞, ‖y‖ ≤ 1 ∧
      (∀ n, (∃ b ∈ A.filter (k < ·), n ∈ N (g b)) → y n = 0) ∧ (∀ n, y n = 0 ∨ y n = x (g k) n) ∧
      φ (g k) (x (g k)) - ∑ b ∈ A.filter (k < ·), γ / 4 * (1 / 2) ^ b ≤ φ (g k) y := fun k =>
    remove_sets (φ (g k)) (fun b => N (g b)) (fun b => γ / 4 * (1 / 2) ^ b) (A.filter (k < ·))
      (fun b hb => hgbig k b (Finset.mem_filter.1 hb).2) (fun b _ => by positivity)
      (x (g k)) (hx1 _)
  choose y hy1 hy0 hyx hyφ using hy
  have hyφ' : ∀ k, γ / 2 ≤ φ (g k) (y k) := by
    intro k
    have h1 := hyφ k
    have h2 : ∑ b ∈ A.filter (k < ·), γ / 4 * (1 / 2 : ℝ) ^ b ≤ γ / 2 := by
      rw [← Finset.mul_sum]
      have := mul_le_mul_of_nonneg_left (sum_half_pow_le (A.filter (k < ·)))
        (by positivity : 0 ≤ γ / 4)
      linarith
    have h3 := hxφ (g k)
    linarith
  -- signs
  have hsum_norm : ∀ s : Finset ℕ, ‖∑ j ∈ A, sg s j • y j‖ ≤ 1 := by
    intro s
    apply lp.norm_le_of_forall_le zero_le_one
    intro n
    rw [lp.coeFn_sum, Finset.sum_apply]
    by_cases hex : ∃ j ∈ A, y j n ≠ 0
    · obtain ⟨j, hj, hjn⟩ := hex
      rw [Finset.sum_eq_single_of_mem j hj]
      · rw [lp.coeFn_smul, Pi.smul_apply, norm_smul, Real.norm_eq_abs, abs_sg, one_mul]
        exact (norm_coord_le _ n).trans (hy1 j)
      · intro i hi hij
        rw [lp.coeFn_smul, Pi.smul_apply]
        have memN : ∀ k, y k n ≠ 0 → n ∈ N (g k) := by
          intro k hk
          by_contra hnk
          rcases hyx k n with h | h
          · exact hk h
          · exact hk (h.trans (hx0 _ n hnk))
        have hz : y i n = 0 := by
          rcases lt_or_gt_of_ne hij with h | h
          · exact hy0 i n ⟨j, Finset.mem_filter.2 ⟨hj, h⟩, memN j hjn⟩
          · by_contra hin
            exact hjn (hy0 j n ⟨i, Finset.mem_filter.2 ⟨hi, h⟩, memN i hin⟩)
        rw [hz, smul_zero]
    · push Not at hex
      rw [Finset.sum_eq_zero fun j hj => by
        rw [lp.coeFn_smul, Pi.smul_apply, hex j hj, smul_zero], norm_zero]
      exact zero_le_one
  have h1 : ∑ s ∈ A.powerset, (∑ k ∈ A, (sg s k * a k) • φ (g k)) (∑ j ∈ A, sg s j • y j)
      = 2 ^ A.card * ∑ j ∈ A, a j * φ (g j) (y j) := by
    have h2 : ∀ s : Finset ℕ, (∑ k ∈ A, (sg s k * a k) • φ (g k)) (∑ j ∈ A, sg s j • y j)
        = ∑ j ∈ A, sg s j * ∑ k ∈ A, sg s k * (a k * φ (g k) (y j)) := by
      intro s
      rw [map_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [map_smul, smul_eq_mul, sum_apply]
      congr 1
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [smul_apply, smul_eq_mul]; ring
    simp_rw [h2]
    rw [Finset.sum_comm, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j hj => ?_
    exact sum_signs_linear A (fun k => a k * φ (g k) (y j)) hj
  have h2 : ∑ s ∈ A.powerset, (∑ k ∈ A, (sg s k * a k) • φ (g k)) (∑ j ∈ A, sg s j • y j)
      ≤ 2 ^ A.card * (γ / 4) := by
    have : ∀ s ∈ A.powerset, (∑ k ∈ A, (sg s k * a k) • φ (g k)) (∑ j ∈ A, sg s j • y j)
        ≤ γ / 4 := by
      intro s _
      refine (le_abs_self _).trans ?_
      have h3 := ha (sg s) (fun i => (abs_sg s i).le)
      have h4 := ContinuousLinearMap.le_of_opNorm_le _ h3 (∑ j ∈ A, sg s j • y j)
      refine h4.trans ?_
      have := mul_le_mul_of_nonneg_left (hsum_norm s) (by positivity : 0 ≤ γ / 4)
      linarith
    have h5 := Finset.sum_le_card_nsmul _ _ _ this
    rw [Finset.card_powerset, nsmul_eq_mul, Nat.cast_pow, Nat.cast_ofNat] at h5
    exact h5
  have h3 : γ / 2 ≤ ∑ j ∈ A, a j * φ (g j) (y j) := by
    calc γ / 2 = ∑ j ∈ A, a j * (γ / 2) := by rw [← Finset.sum_mul, ha1, one_mul]
      _ ≤ _ := Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hyφ' j) (ha0 j)
  have h4 : (0 : ℝ) < 2 ^ A.card := by positivity
  rw [h1] at h2
  have h5 := le_of_mul_le_mul_left h2 h4
  linarith

/-- **Replacement for Fact B.** Operators of rank one in every coordinate. -/
lemma lemmaB {φ : ℕ → (lp E ∞ →L[ℝ] ℝ)} (hφ : WeaklyNull φ) {ξ : ℕ → lp E ∞} (hξ : WeaklyNull ξ)
    (T : ∀ n, E n →ₗ[ℝ] ℝ) {M : ℝ} (hT : ∀ n u, |T n u| ≤ M * ‖u‖) (b : ∀ n, E n) {D : ℝ}
    (hb : ∀ n, ‖b n‖ ≤ D) (z : ℕ → lp E ∞) (hz : ∀ i n, z i n = T n (ξ i n) • b n) :
    Tendsto (fun i => φ i (z i)) atTop (𝓝 0) := by
  have hD : 0 ≤ D := (norm_nonneg _).trans (hb 0)
  by_cases hE : ∀ n (u : E n), ‖u‖ = 0
  · -- all spaces are trivial
    have : ∀ i, z i = 0 := fun i => by
      apply lp.ext; funext n
      exact norm_eq_zero.1 (hE n _)
    simp [this]
  have hM : 0 ≤ M := by
    push Not at hE
    obtain ⟨n, u, hu⟩ := hE
    have h1 := (abs_nonneg _).trans (hT n u)
    have h2 : 0 < ‖u‖ := lt_of_le_of_ne (norm_nonneg _) (Ne.symm hu)
    exact nonneg_of_mul_nonneg_left h1 h2
  obtain ⟨C, hC, hφC⟩ := hφ.bounded
  obtain ⟨R, hR, hξR⟩ := hξ.bounded
  by_contra hcon
  rw [Metric.tendsto_atTop] at hcon
  push Not at hcon
  obtain ⟨δ₀, hδ₀, hcon⟩ := hcon
  have hfreq : ∃ᶠ i in atTop, δ₀ ≤ |φ i (z i)| := by
    rw [frequently_atTop]
    intro i₀
    obtain ⟨i, hi, h⟩ := hcon i₀
    exact ⟨i, hi, by simpa [Real.dist_eq] using h⟩
  -- the sets where `T n (ξ i n)` is not small
  set δ := δ₀ / (4 * C * (D + 1)) with hδ
  have hδ0 : 0 < δ := by positivity
  let B : ℕ → Set ℕ := fun i => {n | δ < |T n (ξ i n)|}
  set γ := δ₀ / (4 * (M * R * D + 1)) with hγ
  have hγ0 : 0 < γ := by positivity
  have hbig : ∃ᶠ i in atTop, Big (φ i) (B i) γ := by
    refine hfreq.mono fun i hi => ?_
    by_contra hnb
    have h1 := le_of_not_big hnb (res (B i) (z i)) (fun n hn => res_notMem _ hn)
    have h2 : ‖res (B i) (z i)‖ ≤ M * R * D := by
      refine (norm_res_le _ _).trans (lp.norm_le_of_forall_le (by positivity) fun n => ?_)
      rw [hz, norm_smul, Real.norm_eq_abs]
      refine mul_le_mul ((hT n _).trans ?_) (hb n) (norm_nonneg _) (by positivity)
      exact mul_le_mul_of_nonneg_left ((norm_coord_le _ n).trans (hξR i)) hM
    have h3 : γ * ‖res (B i) (z i)‖ ≤ δ₀ / 4 := by
      refine (mul_le_mul_of_nonneg_left h2 hγ0.le).trans ?_
      rw [hγ, div_mul_eq_mul_div, div_le_div_iff₀ (by positivity) (by norm_num)]
      nlinarith [mul_nonneg (mul_nonneg hM hR.le) hD]
    have h4 : ‖res (B i)ᶜ (z i)‖ ≤ δ * D := by
      refine lp.norm_le_of_forall_le (by positivity) fun n => ?_
      by_cases hn : n ∈ (B i)ᶜ
      · rw [res_mem _ hn, hz, norm_smul, Real.norm_eq_abs]
        have h5 : |T n (ξ i n)| ≤ δ := by simpa [B] using hn
        exact mul_le_mul h5 (hb n) (norm_nonneg _) hδ0.le
      · rw [res_notMem _ hn, norm_zero]; positivity
    have h5 : |φ i (res (B i)ᶜ (z i))| ≤ δ₀ / 4 := by
      have h6 := ContinuousLinearMap.le_of_opNorm_le _ (hφC i) (res (B i)ᶜ (z i))
      rw [Real.norm_eq_abs] at h6
      refine h6.trans ((mul_le_mul_of_nonneg_left h4 hC.le).trans ?_)
      rw [hδ, div_mul_eq_mul_div, mul_div_assoc', div_le_div_iff₀ (by positivity) (by norm_num)]
      nlinarith [mul_nonneg hC.le hD, mul_nonneg (mul_nonneg hC.le hD) hδ₀.le,
        mul_nonneg hC.le hδ₀.le]
    have h6 : φ i (z i) = φ i (res (B i) (z i)) + φ i (res (B i)ᶜ (z i)) := by
      rw [← map_add, res_add_res_compl]
    have h7 := abs_add_le (φ i (res (B i) (z i))) (φ i (res (B i)ᶜ (z i)))
    rw [← h6] at h7
    linarith
  obtain ⟨g, hg, hgbig⟩ := extraction_of_frequently_atTop hbig
  obtain ⟨U, hU⟩ := lemma7 (hφ.comp hg.tendsto_atTop) (fun k => B (g k)) hγ0 hgbig
  -- the limit functional
  let Tn : ℕ → (lp E ∞ →L[ℝ] ℝ) := fun n =>
    LinearMap.mkContinuous
      { toFun := fun x => T n (x n)
        map_add' := fun x y => by rw [lp.coeFn_add, Pi.add_apply, map_add]
        map_smul' := fun c x => by rw [lp.coeFn_smul, Pi.smul_apply, map_smul]; rfl } M
      (fun x => by
        rw [Real.norm_eq_abs]
        exact (hT n _).trans (mul_le_mul_of_nonneg_left (norm_coord_le x n) hM))
  obtain ⟨Ψ, hΨ⟩ := exists_limit_functional U Tn M (fun n => LinearMap.mkContinuous_norm_le _ hM _)
  have h1 := (hξ.comp hg.tendsto_atTop) Ψ
  have h2 : ∀ᶠ k in atTop, |Ψ (ξ (g k))| < δ := by
    have := (Metric.tendsto_atTop.1 h1) δ hδ0
    obtain ⟨k₀, hk₀⟩ := this
    refine eventually_atTop.2 ⟨k₀, fun k hk => ?_⟩
    have := hk₀ k hk
    simpa [Real.dist_eq] using this
  obtain ⟨k, hk1, hk2⟩ := (hU.and_eventually h2).exists
  have h3 := (hΨ (ξ (g k))).abs
  have h4 : δ ≤ |Ψ (ξ (g k))| := by
    apply ge_of_tendsto h3
    filter_upwards [hk1] with n hn
    exact le_of_lt hn
  linarith

end DPPDuals
