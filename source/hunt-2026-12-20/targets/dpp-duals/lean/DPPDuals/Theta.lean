import DPPDuals.Big
import DPPDuals.Tree

/-!
# The control function `θ`

`Y L` is the `ℓ_∞`-sum of the spaces `X (L n)`.

* `lemma6`: a positive sequence that does not tend to zero along an ultrafilter (on which
  `L n → ∞`) has a subsequence with a lower `ℓ_1`-estimate (Lemma 6 of `CONSTRUCTOR.md`).
* `lemma8`: the control function `θ` (Lemma 8).
-/

open Filter Topology
open scoped ENNReal

namespace DPPDuals

/-! ### The spaces `X L` as lattices -/

section X
variable {L : ℕ}

lemma X.add_apply (f g : X L) (t : Fin L → Bool) : (f + g) t = f t + g t := rfl
lemma X.sub_apply (f g : X L) (t : Fin L → Bool) : (f - g) t = f t - g t := rfl
lemma X.smul_apply (c : ℝ) (f : X L) (t : Fin L → Bool) : (c • f) t = c * f t := rfl
lemma X.zero_apply (t : Fin L → Bool) : (0 : X L) t = 0 := rfl

lemma X.sum_apply {ι : Type*} (A : Finset ι) (f : ι → X L) (t : Fin L → Bool) :
    (∑ i ∈ A, f i) t = ∑ i ∈ A, f i t := by
  classical
  induction A using Finset.induction_on with
  | empty => rfl
  | insert a A ha ih => rw [Finset.sum_insert ha, Finset.sum_insert ha, X.add_apply, ih]

lemma X.norm_mono {f g : X L} (h : ∀ t, |f t| ≤ |g t|) : ‖f‖ ≤ ‖g‖ :=
  V_mono L [] (by simp) fun t _ => h t

lemma X.norm_congr {f g : X L} (h : ∀ t, |f t| = |g t|) : ‖f‖ = ‖g‖ :=
  le_antisymm (X.norm_mono fun t => (h t).le) (X.norm_mono fun t => (h t).ge)

/-- Pointwise absolute value. -/
def X.abs (f : X L) : X L := fun t => |f t|

lemma X.abs_apply (f : X L) (t : Fin L → Bool) : X.abs f t = |f t| := rfl

lemma X.norm_abs (f : X L) : ‖X.abs f‖ = ‖f‖ := X.norm_congr fun _ => abs_abs _

/-- The constant function `1`. -/
def X.one (L : ℕ) : X L := fun _ => 1

lemma X.norm_one : ‖X.one L‖ = 1 := V_one L []

lemma X.norm_le_of_abs_le {f : X L} {C : ℝ} (hC : 0 ≤ C) (h : ∀ t, |f t| ≤ C) : ‖f‖ ≤ C := by
  have h1 : ‖f‖ ≤ ‖C • X.one L‖ := X.norm_mono fun t => by
    rw [X.smul_apply, X.one, mul_one, abs_of_nonneg hC]; exact h t
  rwa [norm_smul, X.norm_one, mul_one, Real.norm_of_nonneg hC] at h1

lemma X.abs_apply_le (f : X L) (t : Fin L → Bool) : |f t| ≤ 2 ^ L * ‖f‖ := by
  have h1 := V_le_norm f (d := 0) (s := List.ofFn t) (by simp)
  have h2 : V f 0 (List.ofFn t) = |f t| := congrArg (fun u => |f u|) (leaf_ofFn t)
  rwa [h2, List.length_ofFn] at h1

end X

/-! ### The space `Y` -/

/-- The `ℓ_∞`-sum of the spaces `X (L n)`. -/
noncomputable abbrev Y (L : ℕ → ℕ) := lp (fun n => X (L n)) ∞

variable {L : ℕ → ℕ}

lemma Y.add_apply (x y : Y L) (n : ℕ) (t : Fin (L n) → Bool) :
    (x + y : Y L) n t = x n t + y n t := by rw [lp.coeFn_add]; rfl

lemma Y.smul_apply (c : ℝ) (x : Y L) (n : ℕ) (t : Fin (L n) → Bool) :
    (c • x : Y L) n t = c * x n t := by rw [lp.coeFn_smul]; rfl

lemma Y.sum_apply {ι : Type*} (A : Finset ι) (x : ι → Y L) (n : ℕ) (t : Fin (L n) → Bool) :
    (∑ i ∈ A, x i : Y L) n t = ∑ i ∈ A, x i n t := by
  rw [lp.coeFn_sum, Finset.sum_apply, X.sum_apply]

/-- Evaluation at a leaf of the `n`-th tree. -/
noncomputable def Y.ev (n : ℕ) (t : Fin (L n) → Bool) : Y L →L[ℝ] ℝ :=
  LinearMap.mkContinuous
    { toFun := fun x => x n t
      map_add' := fun x y => Y.add_apply x y n t
      map_smul' := fun c x => Y.smul_apply c x n t } (2 ^ L n)
    (fun x => (X.abs_apply_le (x n) t).trans
      (mul_le_mul_of_nonneg_left (norm_coord_le x n) (by positivity)))

lemma Y.ev_apply (n : ℕ) (t : Fin (L n) → Bool) (x : Y L) : Y.ev n t x = x n t := rfl

/-- In a fixed coordinate (a finite dimensional space) weakly null sequences are norm null. -/
lemma coord_tendsto_zero {x : ℕ → Y L} (hx : WeaklyNull x) (n : ℕ) :
    Tendsto (fun i => ‖x i n‖) atTop (𝓝 0) := by
  have h1 : Tendsto (fun i => ∑ t, |x i n t|) atTop (𝓝 0) := by
    have : Tendsto (fun i => ∑ t, |x i n t|) atTop (𝓝 (∑ t : Fin (L n) → Bool, |(0 : ℝ)|)) :=
      tendsto_finsetSum _ fun t _ => (hx (Y.ev n t)).abs
    simpa using this
  refine squeeze_zero (fun i => norm_nonneg _) (fun i => ?_) h1
  exact X.norm_le_of_abs_le (Finset.sum_nonneg fun t _ => abs_nonneg _) fun t =>
    Finset.single_le_sum (f := fun t => |x i n t|) (fun t _ => abs_nonneg _) (Finset.mem_univ t)

/-! ### Lemma 6 -/

lemma exists_lim {ι : Type*} (U : Ultrafilter ι) (u : ι → ℝ) {a b : ℝ}
    (h : ∀ᶠ i in U, u i ∈ Set.Icc a b) : ∃ l, Tendsto u U (𝓝 l) := by
  obtain ⟨l, -, hl⟩ := (isCompact_Icc (a := a) (b := b)).ultrafilter_le_nhds (U.map u) (by
    rw [le_principal_iff]; exact h)
  exact ⟨l, hl⟩

lemma F_tendsto {ι : Type*} {l : Filter ι} {u v : ι → ℝ} {a b : ℝ} (e : ℝ) (hu : Tendsto u l (𝓝 a))
    (hv : Tendsto v l (𝓝 b)) : Tendsto (fun i => F e (u i) (v i)) l (𝓝 (F e a b)) := by
  unfold F
  exact ((hu.add hv).div_const 2).add (((hu.sub hv).abs.const_mul e).div_const 2)

/-- **Lemma 6.** -/
lemma lemma6 (U : Ultrafilter ℕ) (hU : ∀ m, ∀ᶠ n in U, m ≤ L n) (h : ℕ → Y L)
    (h0 : ∀ k n t, 0 ≤ h k n t) (h1 : ∀ k, ‖h k‖ ≤ 1) {ε : ℝ}
    (hε : ∀ k, ∀ᶠ n in U, ε < ‖h k n‖) :
    ∃ g : ℕ → ℕ, StrictMono g ∧ ∀ (A : Finset ℕ) (a : ℕ → ℝ), (∀ i, 0 ≤ a i) →
      ∑ i ∈ A, a i = 1 → ∀ c, c < ε / 2 → ∃ n, c < ‖(∑ i ∈ A, a i • h (g i) : Y L) n‖ := by
  classical
  -- the functionals `V_s` along the ultrafilter
  have hex : ∀ (s : List Bool) (x : Y L), ∃ l, Tendsto (fun n => V (x n) (L n - s.length) s) U (𝓝 l) := by
    intro s x
    refine exists_lim U _ (a := 0) (b := 2 ^ s.length * ‖x‖) ?_
    filter_upwards [hU s.length] with n hn
    refine ⟨V_nonneg _ _ _, (V_le_norm (x n) (by omega)).trans ?_⟩
    exact mul_le_mul_of_nonneg_left (norm_coord_le x n) (by positivity)
  choose v hv using hex
  have v_nonneg : ∀ s x, 0 ≤ v s x := fun s x =>
    ge_of_tendsto' (hv s x) fun n => V_nonneg _ _ _
  have v_le : ∀ s x, v s x ≤ 2 ^ s.length * ‖x‖ := fun s x => by
    refine le_of_tendsto (hv s x) ?_
    filter_upwards [hU s.length] with n hn
    refine (V_le_norm (x n) (by omega)).trans ?_
    exact mul_le_mul_of_nonneg_left (norm_coord_le x n) (by positivity)
  have v_rec : ∀ s x, v s x = F (η (s.length + 1)) (v (s ++ [false]) x) (v (s ++ [true]) x) := by
    intro s x
    refine tendsto_nhds_unique (hv s x) ?_
    refine (F_tendsto (η (s.length + 1)) (hv (s ++ [false]) x) (hv (s ++ [true]) x)).congr' ?_
    filter_upwards [hU (s.length + 1)] with n hn
    have e1 : L n - s.length = (L n - (s.length + 1)) + 1 := by omega
    have e2 := V_succ (x n) (L n - (s.length + 1)) s
    rw [← e1] at e2
    have e3 : ∀ b : Bool, (s ++ [b]).length = s.length + 1 := fun b => by simp
    rw [e3, e3]
    exact e2.symm
  have v_smul : ∀ (s : List Bool) (c : ℝ) (x : Y L), 0 ≤ c → v s (c • x) = c * v s x := by
    intro s c x hc
    refine tendsto_nhds_unique (hv s (c • x)) (((hv s x).const_mul c).congr fun n => ?_)
    rw [lp.coeFn_smul, Pi.smul_apply]
    have := V_smul c (x n) (L n - s.length) s
    rw [abs_of_nonneg hc] at this
    exact this.symm
  have v_zero : ∀ s, v s 0 = 0 := fun s => by
    have := v_smul s 0 0 le_rfl
    rwa [zero_smul, zero_mul] at this
  have v_root : ∀ x : Y L, Tendsto (fun n => ‖x n‖) U (𝓝 (v [] x)) := fun x => hv [] x
  have v_add : ∀ (s : List Bool) (x y : Y L), (∀ n t, 0 ≤ x n t) → (∀ n t, 0 ≤ y n t) →
      1 ≤ s.length → ∀ e : ℝ, 0 < e → 1 / (16 * (s.length : ℝ)) ≤ e ^ 2 →
      (1 - 4 * e) * (v s x + v s y) ≤ v s (x + y) := by
    intro s x y hx hy hs e he he2
    refine le_of_tendsto_of_tendsto' (((hv s x).add (hv s y)).const_mul (1 - 4 * e))
      (hv s (x + y)) fun n => ?_
    rw [lp.coeFn_add]
    exact lemma4 (hx n) (hy n) _ hs he he2
  -- the limits `H s` of `v s (h k)`
  have hexH : ∀ s : List Bool, ∃ l, Tendsto (fun k => v s (h k)) (hyperfilter ℕ) (𝓝 l) := fun s =>
    exists_lim _ _ (a := 0) (b := 2 ^ s.length) (Eventually.of_forall fun k =>
      ⟨v_nonneg _ _, (v_le _ _).trans (by
        have := mul_le_mul_of_nonneg_left (h1 k) (by positivity : (0 : ℝ) ≤ 2 ^ s.length)
        linarith)⟩)
  choose H hH using hexH
  have H_nonneg : ∀ s, 0 ≤ H s := fun s => ge_of_tendsto' (hH s) fun k => v_nonneg _ _
  have H_rec : ∀ s, H s = F (η (s.length + 1)) (H (s ++ [false])) (H (s ++ [true])) := by
    intro s
    refine tendsto_nhds_unique (hH s) ?_
    exact (F_tendsto (η (s.length + 1)) (hH (s ++ [false])) (hH (s ++ [true]))).congr
      fun k => (v_rec s (h k)).symm
  have H_root : ε ≤ H [] := by
    refine ge_of_tendsto' (hH []) fun k => ?_
    refine ge_of_tendsto (v_root (h k)) ?_
    filter_upwards [hε k] with n hn using hn.le
  -- going from level `m` to the lower levels
  have descend : ∀ (x : Y L) (κ : ℝ), 0 ≤ κ → ∀ (e : ℕ) (m : ℕ),
      (∀ s : List Bool, s.length = m → κ * H s ≤ v s x) →
      ∀ s : List Bool, s.length + e = m → κ * H s ≤ v s x := by
    intro x κ hκ e
    induction e with
    | zero => intro m hm s hs; exact hm s (by simpa using hs)
    | succ e ih =>
      intro m hm s hs
      rw [v_rec, H_rec, ← F_smul hκ]
      exact F_mono (η_nonneg _) (η_le_one _) (ih m hm _ (by simp; omega)) (ih m hm _ (by simp; omega))
  -- the subsequence
  let m : ℕ → ℕ := fun j => 64 * 4 ^ j
  have hfreq : ∀ j, ∃ᶠ k in atTop, ∀ s ∈ {s : List Bool | s.length = m j}, 3 / 4 * H s ≤ v s (h k) := by
    intro j
    have hev : ∀ᶠ k in (hyperfilter ℕ : Filter ℕ), ∀ s ∈ {s : List Bool | s.length = m j},
        3 / 4 * H s ≤ v s (h k) := by
      refine (eventually_all_finite (List.finite_length_eq Bool (m j))).2 fun s _ => ?_
      rcases eq_or_lt_of_le (H_nonneg s) with h2 | h2
      · exact Eventually.of_forall fun k => by rw [← h2, mul_zero]; exact v_nonneg _ _
      · exact ((hH s).eventually (lt_mem_nhds (by linarith : 3 / 4 * H s < H s))).mono
          fun k hk => hk.le
    exact hev.frequently.filter_mono Nat.hyperfilter_le_atTop
  obtain ⟨g, hg, hgH⟩ := extraction_forall_of_frequently hfreq
  refine ⟨g, hg, fun A a ha0 ha1 c hc => ?_⟩
  -- the constants `c_j`
  let cc : ℕ → ℝ := fun j => 3 / 4 - (1 / 2) ^ j / 4
  have hcc0 : ∀ j, 0 ≤ cc j := fun j => by
    have : (1 / 2 : ℝ) ^ j ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
    simp only [cc]; linarith
  have hcc1 : ∀ j, cc j ≤ 3 / 4 := fun j => by
    have : (0 : ℝ) ≤ (1 / 2 : ℝ) ^ j := by positivity
    simp only [cc]; linarith
  have hcc2 : ∀ j, cc j ≤ (1 - 4 * ((1 / 2) ^ j / 32)) * cc (j + 1) := fun j => by
    have h3 : (0 : ℝ) ≤ (1 / 2 : ℝ) ^ j := by positivity
    have h4 := hcc1 (j + 1)
    have h5 : cc (j + 1) = cc j + (1 / 2) ^ j / 8 := by simp only [cc, pow_succ]; ring
    have h6 := mul_le_mul_of_nonneg_left h4 h3
    nlinarith
  let b : ℕ → ℝ := fun i => if i ∈ A then a i else 0
  have hb0 : ∀ i, 0 ≤ b i := fun i => by simp only [b]; split_ifs <;> simp [ha0]
  have hpos : ∀ (B : Finset ℕ) n t, 0 ≤ (∑ i ∈ B, b i • h (g i) : Y L) n t := fun B n t => by
    rw [Y.sum_apply]
    exact Finset.sum_nonneg fun i _ => by
      rw [Y.smul_apply]; exact mul_nonneg (hb0 i) (h0 _ _ _)
  have claim : ∀ r j (s : List Bool), s.length = m j →
      cc j * (∑ i ∈ Finset.Ico j (j + r), b i) * H s ≤
        v s (∑ i ∈ Finset.Ico j (j + r), b i • h (g i)) := by
    intro r
    induction r with
    | zero => intro j s _; simp [v_zero]
    | succ r ih =>
      intro j s hs
      have hlt : j < j + (r + 1) := by omega
      have e1 : j + (r + 1) = (j + 1) + r := by omega
      rw [Finset.sum_eq_sum_Ico_succ_bot hlt, Finset.sum_eq_sum_Ico_succ_bot hlt, e1]
      set x : Y L := ∑ i ∈ Finset.Ico (j + 1) (j + 1 + r), b i • h (g i) with hx
      set β := ∑ i ∈ Finset.Ico (j + 1) (j + 1 + r), b i with hβ
      have hβ0 : 0 ≤ β := Finset.sum_nonneg fun i _ => hb0 i
      have hm1 : m j ≤ m (j + 1) := by simp only [m, pow_succ]; omega
      have h3 : cc (j + 1) * β * H s ≤ v s x :=
        descend x _ (mul_nonneg (hcc0 _) hβ0) (m (j + 1) - m j) (m (j + 1)) (ih (j + 1)) s
          (by omega)
      have h4 : 3 / 4 * H s ≤ v s (h (g j)) := hgH j s hs
      have h5 := v_add s (b j • h (g j)) x (fun n t => by
          rw [Y.smul_apply]; exact mul_nonneg (hb0 j) (h0 _ _ _)) (hpos _)
        (by rw [hs]; simp only [m]; have := Nat.one_le_pow j 4 (by norm_num); omega)
        ((1 / 2) ^ j / 32) (by positivity) (by
          rw [hs]
          simp only [m]
          push_cast
          have h6 : (1 / 2 : ℝ) ^ j = 1 / 2 ^ j := by rw [one_div_pow]
          have h7 : (4 : ℝ) ^ j = 2 ^ j * 2 ^ j := by rw [← mul_pow]; norm_num
          rw [h6, h7]
          apply le_of_eq
          field_simp
          norm_num)
      rw [v_smul _ _ _ (hb0 j)] at h5
      refine le_trans ?_ h5
      have h6 : cc (j + 1) * (b j + β) * H s ≤ b j * v s (h (g j)) + v s x := by
        have h7 := mul_le_mul_of_nonneg_left h4 (hb0 j)
        have h8 := mul_le_mul_of_nonneg_right (hcc1 (j + 1)) (mul_nonneg (hb0 j) (H_nonneg s))
        nlinarith
      have h9 : (0 : ℝ) ≤ 1 - 4 * ((1 / 2) ^ j / 32) := by
        have : (1 / 2 : ℝ) ^ j ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
        linarith
      have h10 := mul_le_mul_of_nonneg_left h6 h9
      have h11 := mul_le_mul_of_nonneg_right (hcc2 j)
        (mul_nonneg (add_nonneg (hb0 j) hβ0) (H_nonneg s))
      nlinarith
  -- apply the claim to all of `A`
  obtain ⟨r, hr⟩ : ∃ r, A ⊆ Finset.range r := A.exists_nat_subset_range
  have hsum1 : ∑ i ∈ Finset.Ico 0 (0 + r), b i = 1 := by
    rw [zero_add, ← Finset.range_eq_Ico, ← ha1]
    simp only [b]
    rw [Finset.sum_ite_mem, Finset.inter_eq_right.2 hr]
  have hsum2 : (∑ i ∈ Finset.Ico 0 (0 + r), b i • h (g i) : Y L) = ∑ i ∈ A, a i • h (g i) := by
    rw [zero_add, ← Finset.range_eq_Ico]
    simp only [b, ite_smul, zero_smul]
    rw [Finset.sum_ite_mem, Finset.inter_eq_right.2 hr]
  have hfin := descend _ _ (mul_nonneg (hcc0 0) (Finset.sum_nonneg fun i _ => hb0 i)) (m 0) (m 0)
    (claim r 0) [] (by simp)
  rw [hsum1, hsum2] at hfin
  have h12 : ε / 2 ≤ v [] (∑ i ∈ A, a i • h (g i)) := by
    have : cc 0 = 1 / 2 := by simp only [cc]; norm_num
    rw [this] at hfin
    linarith
  exact ((v_root _).eventually (lt_mem_nhds (lt_of_lt_of_le hc h12))).exists

/-! ### Lemma 8 -/

/-- `|x| 1_{|x| > θ}` in every coordinate. -/
noncomputable def excess (x θ : Y L) : Y L :=
  mkLp (fun n => (fun t => if θ n t < |x n t| then |x n t| else 0 : X (L n))) ‖x‖ (fun n =>
    (X.norm_mono fun t => by
      dsimp only
      split_ifs
      · rw [abs_abs]
      · rw [abs_zero]; exact abs_nonneg _).trans (norm_coord_le x n))

lemma excess_apply (x θ : Y L) (n : ℕ) (t : Fin (L n) → Bool) :
    excess x θ n t = if θ n t < |x n t| then |x n t| else 0 := rfl

lemma norm_excess_le (x θ : Y L) : ‖excess x θ‖ ≤ ‖x‖ := norm_mkLp_le _ (norm_nonneg _)

/-- Pointwise absolute value. -/
noncomputable def Y.abs (x : Y L) : Y L :=
  mkLp (fun n => X.abs (x n)) ‖x‖ (fun n => by rw [X.norm_abs]; exact norm_coord_le x n)

lemma Y.abs_apply (x : Y L) (n : ℕ) (t : Fin (L n) → Bool) : Y.abs x n t = |x n t| := rfl

/-- The constant function `1`. -/
noncomputable def Y.one (L : ℕ → ℕ) : Y L := mkLp (fun n => X.one (L n)) 1 (fun _ => X.norm_one.le)

lemma Y.one_apply (n : ℕ) (t : Fin (L n) → Bool) : Y.one L n t = 1 := rfl

/-- The pointwise inequality in the proof of Lemma 8. -/
lemma lemma8_real (A : Finset ℕ) (a z c : ℕ → ℝ) (P : ℕ → Prop) [DecidablePred P]
    (ha0 : ∀ i, 0 ≤ a i) (ha1 : ∑ i ∈ A, a i = 1) (hc : ∀ k, 0 ≤ c k)
    (hP : ∀ j k, j < k → P k → |z j| ≤ c k * |z k|) :
    ∑ k ∈ A, a k * (if P k then |z k| else 0) ≤
      (1 / 2 ^ A.card) * ∑ s ∈ A.powerset, |∑ k ∈ A, (sg s k * a k) * z k| + ∑ k ∈ A, c k * |z k| := by
  have hsum0 : 0 ≤ ∑ k ∈ A, c k * |z k| :=
    Finset.sum_nonneg fun k _ => mul_nonneg (hc k) (abs_nonneg _)
  have havg0 : 0 ≤ (1 / 2 ^ A.card) * ∑ s ∈ A.powerset, |∑ k ∈ A, (sg s k * a k) * z k| :=
    mul_nonneg (by positivity) (Finset.sum_nonneg fun s _ => abs_nonneg _)
  by_cases hne : (A.filter P).Nonempty
  · set K := (A.filter P).max' hne with hK
    have hKmem := Finset.max'_mem _ hne
    rw [← hK, Finset.mem_filter] at hKmem
    obtain ⟨hKA, hPK⟩ := hKmem
    have h1 : a K * |z K| ≤
        (1 / 2 ^ A.card) * ∑ s ∈ A.powerset, |∑ k ∈ A, (sg s k * a k) * z k| := by
      have h2 := sum_signs_linear A (fun k => a k * z k) hKA
      have h3 : 2 ^ A.card * (a K * |z K|) ≤ ∑ s ∈ A.powerset, |∑ k ∈ A, (sg s k * a k) * z k| := by
        calc 2 ^ A.card * (a K * |z K|) = |2 ^ A.card * (a K * z K)| := by
              rw [abs_mul, abs_mul, abs_of_nonneg (ha0 K),
                abs_of_nonneg (by positivity : (0 : ℝ) ≤ 2 ^ A.card)]
          _ = |∑ s ∈ A.powerset, sg s K * ∑ i ∈ A, sg s i * (a i * z i)| := by rw [h2]
          _ ≤ ∑ s ∈ A.powerset, |sg s K * ∑ i ∈ A, sg s i * (a i * z i)| :=
              Finset.abs_sum_le_sum_abs _ _
          _ = _ := Finset.sum_congr rfl fun s _ => by
              rw [abs_mul, abs_sg, one_mul]
              congr 1
              exact Finset.sum_congr rfl fun i _ => by ring
      rw [one_div, ← div_eq_inv_mul, le_div_iff₀ (by positivity)]
      linarith
    have h4 : ∑ k ∈ A.erase K, a k * (if P k then |z k| else 0) ≤ c K * |z K| := by
      have h5 : ∀ k ∈ A.erase K, a k * (if P k then |z k| else 0) ≤ a k * (c K * |z K|) := by
        intro k hk
        refine mul_le_mul_of_nonneg_left ?_ (ha0 k)
        have hkK := Finset.ne_of_mem_erase hk
        have hkA := Finset.mem_of_mem_erase hk
        split_ifs with hPk
        · have : k ≤ K := Finset.le_max' _ _ (Finset.mem_filter.2 ⟨hkA, hPk⟩)
          exact hP k K (lt_of_le_of_ne this hkK) hPK
        · exact mul_nonneg (hc K) (abs_nonneg _)
      refine (Finset.sum_le_sum h5).trans ?_
      rw [← Finset.sum_mul]
      have h6 : ∑ k ∈ A.erase K, a k ≤ 1 := by
        rw [← ha1]
        exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.erase_subset _ _) fun i _ _ => ha0 i
      have := mul_le_mul_of_nonneg_right h6 (mul_nonneg (hc K) (abs_nonneg (z K)))
      linarith
    have h7 : c K * |z K| ≤ ∑ k ∈ A, c k * |z k| :=
      Finset.single_le_sum (f := fun k => c k * |z k|)
        (fun k _ => mul_nonneg (hc k) (abs_nonneg _)) hKA
    rw [← Finset.add_sum_erase A _ hKA, ite_eq_left hPK]
    linarith
  · rw [Finset.not_nonempty_iff_eq_empty] at hne
    have : ∑ k ∈ A, a k * (if P k then |z k| else 0) = 0 := by
      refine Finset.sum_eq_zero fun k hk => ?_
      have : ¬ P k := fun h => by
        have : k ∈ A.filter P := Finset.mem_filter.2 ⟨hk, h⟩
        rw [hne] at this
        exact absurd this (Finset.notMem_empty _)
      rw [ite_eq_right this, mul_zero]
    rw [this]
    linarith

/-- **Lemma 8.** The control function `θ`: outside a set `M_i` of coordinates with `|φ_i|(M_i) ≤ γ`
the part of `ξ_i` where `|ξ_i| > θ` has norm at most `ε`. -/
lemma lemma8 (hL : Tendsto L atTop atTop) {ξ : ℕ → Y L} (hξ : WeaklyNull ξ) (hξ1 : ∀ i, ‖ξ i‖ ≤ 1)
    {φ : ℕ → (Y L →L[ℝ] ℝ)} (hφ : WeaklyNull φ) {ε γ : ℝ} (hε : 0 < ε) (hε1 : ε ≤ 1) (hγ : 0 < γ) :
    ∃ θ : Y L, (∀ n t, 1 ≤ θ n t) ∧ ∀ i, ¬ Big (φ i) {n | ε < ‖excess (ξ i) θ n‖} γ := by
  classical
  by_contra hcon
  have hcon' : ∀ θ : Y L, ∃ i, (∀ n t, 1 ≤ θ n t) → Big (φ i) {n | ε < ‖excess (ξ i) θ n‖} γ := by
    intro θ
    by_contra h
    push Not at h
    exact hcon ⟨θ, (h 0).1, fun i => (h i).2⟩
  choose I hI using hcon'
  -- the inductive choice: `S k = ∑_{j < k} |ξ_{i j}|`, `θ k = 1 + 2^{k+4} ε⁻¹ S k`, `i k = I (θ k)`
  let S : ℕ → Y L := fun k => Nat.rec (0 : Y L)
    (fun k S => S + Y.abs (ξ (I (Y.one L + (2 ^ (k + 4) / ε) • S)))) k
  let θ : ℕ → Y L := fun k => Y.one L + (2 ^ (k + 4) / ε) • S k
  let i : ℕ → ℕ := fun k => I (θ k)
  have hS0 : S 0 = 0 := rfl
  have hSs : ∀ k, S (k + 1) = S k + Y.abs (ξ (i k)) := fun k => rfl
  have hSnn : ∀ k n t, 0 ≤ S k n t := by
    intro k
    induction k with
    | zero => intro n t; rw [hS0]; exact le_rfl
    | succ k ih =>
      intro n t
      rw [hSs, Y.add_apply, Y.abs_apply]
      exact add_nonneg (ih n t) (abs_nonneg _)
  have hSge : ∀ j k, j < k → ∀ n t, |ξ (i j) n t| ≤ S k n t := by
    intro j k hjk
    induction k with
    | zero => omega
    | succ k ih =>
      intro n t
      rw [hSs, Y.add_apply, Y.abs_apply]
      rcases Nat.lt_succ_iff_lt_or_eq.1 hjk with h | h
      · have := ih h n t
        have := abs_nonneg (ξ (i k) n t)
        linarith
      · subst h
        have := hSnn j n t
        linarith
  have hθ : ∀ k n t, θ k n t = 1 + 2 ^ (k + 4) / ε * S k n t := fun k n t => by
    simp only [θ]
    rw [Y.add_apply, Y.smul_apply, Y.one_apply]
  have hθ1 : ∀ k n t, 1 ≤ θ k n t := fun k n t => by
    rw [hθ]
    have := mul_nonneg (by positivity : (0 : ℝ) ≤ 2 ^ (k + 4) / ε) (hSnn k n t)
    linarith
  -- (5.2)
  have h52 : ∀ j k, j < k → ∀ n t, θ k n t < |ξ (i k) n t| →
      |ξ (i j) n t| ≤ ε * (1 / 2) ^ (k + 4) * |ξ (i k) n t| := by
    intro j k hjk n t h
    have h2 := hSge j k hjk n t
    rw [hθ] at h
    have h3 : 2 ^ (k + 4) / ε * S k n t ≤ |ξ (i k) n t| := by linarith
    have h4 : S k n t = ε * (1 / 2) ^ (k + 4) * (2 ^ (k + 4) / ε * S k n t) := by
      rw [one_div_pow]; field_simp
    rw [h4] at h2
    exact h2.trans (mul_le_mul_of_nonneg_left h3 (by positivity))
  have hbig : ∀ k, Big (φ (i k)) {n | ε < ‖excess (ξ (i k)) (θ k) n‖} γ := fun k => hI (θ k) (hθ1 k)
  -- the indices are different
  have hinj : Function.Injective i := by
    refine Function.Injective.of_lt_imp_ne fun j k hjk heq => ?_
    have hempty : {n | ε < ‖excess (ξ (i k)) (θ k) n‖} = ∅ := by
      rw [Set.eq_empty_iff_forall_notMem]
      intro n hn
      have h2 : ‖excess (ξ (i k)) (θ k) n‖ ≤ 0 := X.norm_le_of_abs_le le_rfl fun t => by
        rw [excess_apply, ite_eq_right, abs_zero]
        intro h
        have h3 := h52 j k hjk n t h
        rw [heq] at h3
        have h4 := hθ1 k n t
        have h5 : ε * (1 / 2) ^ (k + 4) ≤ 1 / 2 := by
          have h6 : (1 / 2 : ℝ) ^ (k + 4) ≤ 1 / 2 := by
            rw [pow_succ]
            have : (1 / 2 : ℝ) ^ (k + 3) ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
            linarith
          calc ε * (1 / 2) ^ (k + 4) ≤ 1 * (1 / 2) :=
                mul_le_mul hε1 h6 (by positivity) zero_le_one
            _ = _ := one_mul _
        have h7 := mul_le_mul_of_nonneg_right h5 (abs_nonneg (ξ (i k) n t))
        linarith
      have h3 : ε < ‖excess (ξ (i k)) (θ k) n‖ := hn
      linarith
    have := hbig k
    rw [hempty] at this
    exact not_big_empty _ hγ.le this
  have hi : Tendsto i atTop atTop := hinj.nat_tendsto_atTop
  obtain ⟨U, hU⟩ := lemma7 (hφ.comp hi) (fun k => {n | ε < ‖excess (ξ (i k)) (θ k) n‖}) hγ hbig
  -- `U` is free
  have hUfree : (U : Filter ℕ) ≤ atTop := by
    rcases U.le_cofinite_or_eq_pure with h | ⟨n, h⟩
    · rwa [Nat.cofinite_eq_atTop] at h
    · exfalso
      have h2 := ((coord_tendsto_zero (hξ.comp hi) n).eventually (gt_mem_nhds hε))
      obtain ⟨k, hk1, hk2⟩ := (hU.and_eventually h2).exists
      rw [h] at hk1
      have hk1' : ε < ‖excess (ξ (i k)) (θ k) n‖ := by simpa using hk1
      have h3 : ‖excess (ξ (i k)) (θ k) n‖ ≤ ‖ξ (i k) n‖ := X.norm_mono fun t => by
        rw [excess_apply]
        split_ifs
        · rw [abs_abs]
        · rw [abs_zero]; exact abs_nonneg _
      have hk2' : ‖ξ (i k) n‖ < ε := hk2
      linarith
  have hUL : ∀ m, ∀ᶠ n in U, m ≤ L n := fun m => hUfree (hL.eventually_ge_atTop m)
  obtain ⟨κ, hκ, hκU⟩ := extraction_of_frequently_atTop hU
  obtain ⟨g, hg, hglow⟩ := lemma6 U hUL (fun k => excess (ξ (i (κ k))) (θ (κ k)))
    (fun k n t => by
      rw [excess_apply]; split_ifs
      · exact abs_nonneg _
      · exact le_rfl)
    (fun k => (norm_excess_le _ _).trans (hξ1 _)) (ε := ε) (fun k => hκU k)
  have hlmono : StrictMono (κ ∘ g) := hκ.comp hg
  obtain ⟨A, a, ha0, ha1, ha⟩ := factA' (hξ.comp (hi.comp hlmono.tendsto_atTop))
    (show 0 < ε / 4 by positivity)
  obtain ⟨n, hn⟩ := hglow A a ha0 ha1 (3 * ε / 8) (by linarith)
  -- the upper estimate
  let ζ : ℕ → Y L := fun k => ξ (i (κ (g k)))
  have hζ : ∀ k, ‖ζ k‖ ≤ 1 := fun k => hξ1 _
  let w : X (L n) := (1 / 2 ^ A.card : ℝ) •
      ∑ s ∈ A.powerset, X.abs ((∑ k ∈ A, (sg s k * a k) • ζ k : Y L) n)
    + ∑ k ∈ A, (ε * (1 / 2) ^ (k + 4)) • X.abs (ζ k n)
  have hw : ‖w‖ ≤ 3 * ε / 8 := by
    refine (norm_add_le _ _).trans ?_
    have h2 : ‖(1 / 2 ^ A.card : ℝ) •
        ∑ s ∈ A.powerset, X.abs ((∑ k ∈ A, (sg s k * a k) • ζ k : Y L) n)‖ ≤ ε / 4 := by
      rw [norm_smul, Real.norm_of_nonneg (by positivity), one_div, inv_mul_le_iff₀ (by positivity)]
      refine (norm_sum_le _ _).trans ?_
      have h3 : ∀ s ∈ A.powerset, ‖X.abs ((∑ k ∈ A, (sg s k * a k) • ζ k : Y L) n)‖ ≤ ε / 4 :=
        fun s _ => by
          rw [X.norm_abs]
          exact (norm_coord_le _ n).trans (ha (sg s) fun k => (abs_sg s k).le)
      have h4 := Finset.sum_le_card_nsmul _ _ _ h3
      rw [Finset.card_powerset, nsmul_eq_mul, Nat.cast_pow, Nat.cast_ofNat] at h4
      exact h4
    have h5 : ‖∑ k ∈ A, (ε * (1 / 2) ^ (k + 4)) • X.abs (ζ k n)‖ ≤ ε / 8 := by
      refine (norm_sum_le _ _).trans ?_
      calc ∑ k ∈ A, ‖(ε * (1 / 2) ^ (k + 4)) • X.abs (ζ k n)‖ ≤ ∑ k ∈ A, ε / 16 * (1 / 2) ^ k := by
            refine Finset.sum_le_sum fun k _ => ?_
            rw [norm_smul, Real.norm_of_nonneg (by positivity), X.norm_abs]
            have h6 := (norm_coord_le (ζ k) n).trans (hζ k)
            have h7 : ε * (1 / 2) ^ (k + 4) = ε / 16 * (1 / 2) ^ k := by rw [pow_add]; ring
            rw [h7]
            have := mul_le_mul_of_nonneg_left h6 (by positivity : 0 ≤ ε / 16 * (1 / 2) ^ k)
            linarith
        _ = ε / 16 * ∑ k ∈ A, (1 / 2) ^ k := by rw [Finset.mul_sum]
        _ ≤ ε / 16 * 2 := mul_le_mul_of_nonneg_left (sum_half_pow_le A) (by positivity)
        _ = ε / 8 := by ring
    linarith
  have hle : ‖(∑ k ∈ A, a k • excess (ξ (i (κ (g k)))) (θ (κ (g k))) : Y L) n‖ ≤ ‖w‖ := by
    refine X.norm_mono fun t => ?_
    have h2 : (∑ k ∈ A, a k • excess (ξ (i (κ (g k)))) (θ (κ (g k))) : Y L) n t =
        ∑ k ∈ A, a k * (if θ (κ (g k)) n t < |ζ k n t| then |ζ k n t| else 0) := by
      rw [Y.sum_apply]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [Y.smul_apply, excess_apply]
    have h3 : w t = (1 / 2 ^ A.card) * ∑ s ∈ A.powerset, |∑ k ∈ A, (sg s k * a k) * ζ k n t|
        + ∑ k ∈ A, (ε * (1 / 2) ^ (k + 4)) * |ζ k n t| := by
      simp only [w]
      rw [X.add_apply, X.smul_apply, X.sum_apply, X.sum_apply]
      congr 1
      congr 1
      refine Finset.sum_congr rfl fun s _ => ?_
      rw [X.abs_apply, Y.sum_apply]
      exact congrArg _ (Finset.sum_congr rfl fun k _ => Y.smul_apply _ _ _ _)
    have h4 := lemma8_real A a (fun k => ζ k n t) (fun k => ε * (1 / 2) ^ (k + 4))
      (fun k => θ (κ (g k)) n t < |ζ k n t|) ha0 ha1 (fun k => by positivity) (by
        intro j k hjk hk
        refine (h52 _ _ (hlmono hjk) n t hk).trans ?_
        refine mul_le_mul_of_nonneg_right ?_ (abs_nonneg _)
        refine mul_le_mul_of_nonneg_left ?_ hε.le
        exact pow_le_pow_of_le_one (by norm_num) (by norm_num)
          (by have := hlmono.id_le k; simp only [id, Function.comp] at this ⊢; omega))
    rw [h2, h3]
    have h5 : 0 ≤ ∑ k ∈ A, a k * (if θ (κ (g k)) n t < |ζ k n t| then |ζ k n t| else 0) :=
      Finset.sum_nonneg fun k _ => mul_nonneg (ha0 k) (by
        split_ifs
        · exact abs_nonneg _
        · exact le_rfl)
    rw [abs_of_nonneg h5]
    exact h4.trans (le_abs_self _)
  linarith

end DPPDuals
