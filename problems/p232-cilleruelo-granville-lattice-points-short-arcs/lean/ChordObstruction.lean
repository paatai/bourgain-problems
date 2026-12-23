import ChordLocal
import Access
import OAI.NumberTheory.Transcendence.Shared.FieldDerivation

/-!
# An algebraic obstruction to large rational chord grids

We use OpenAI's logarithmic Jacobian theorem via the public wrapper in
max-otc/crx-erdos-782. The ultrafilter construction is inspired by the
generic-specialization argument of GridDescent and GridVojta there.
Our charts are independent coordinate translations, so their logarithmic
Jacobians are just products of reciprocals. See README for the exact versions.
-/

noncomputable section
namespace ShortArc.Rational
open OAI.NumberTheory.Transcendence.Arith
open OAI.NumberTheory.Vojta.Geometry.Boundary
open MvPolynomial Filter

variable {m : ℕ} {η : ℝ}

def Generic (μ : Scale (Sample m η)) : Prop :=
  ∀ P : MvPolynomial (Fin m) ℚ, P ≠ 0 → ∀ᶠ s in μ.l, eval s.x P ≠ 0

/-- Direct the samples simultaneously by the polynomial constraints and
by a lower bound for the logarithm of their common denominator. -/
lemma generic_scale (h : ¬ Obstruction m η) :
    ∃ μ : Scale (Sample m η), μ.H = Sample.H ∧ Generic μ := by
  classical
  let Pol := {P : MvPolynomial (Fin m) ℚ // P ≠ 0}
  let J := Finset Pol × ℝ
  have choose_sample (j : J) : ∃ s : Sample m η, j.2 ≤ s.H ∧
      ∀ p ∈ j.1, eval s.x p.val ≠ 0 := by
    let P := ∏ p ∈ j.1, p.val
    have hn : P ≠ 0 := Finset.prod_ne_zero_iff.mpr (fun p _ ↦ p.property)
    by_contra hn'
    apply h
    refine ⟨P, j.2, hn, ?_⟩
    intro s hs
    by_contra he
    unfold P at he
    rw [map_prod] at he
    exact hn' ⟨s, hs, Finset.prod_ne_zero_iff.mp he⟩
  choose f hf hg using choose_sample
  let l := Filter.map f (atTop : Filter J)
  let u := Ultrafilter.of l
  have hm : (u : Filter (Sample m η)) ≤ l := Ultrafilter.of_le l
  have ht : Tendsto Sample.H (u : Filter (Sample m η)) atTop := by
    apply tendsto_atTop.mpr
    intro b
    apply Filter.Eventually.filter_mono hm
    change ∀ᶠ j in (atTop : Filter J), b ≤ (f j).H
    filter_upwards [eventually_ge_atTop ((∅, b) : J)] with j hj
    exact hj.2.trans (hf j)
  refine ⟨⟨u, Sample.H, ht⟩, rfl, ?_⟩
  intro P hp
  apply Filter.Eventually.filter_mono hm
  let p : Pol := ⟨P, hp⟩
  change ∀ᶠ j in (atTop : Filter J), eval (f j).x P ≠ 0
  filter_upwards [eventually_ge_atTop (({p}, 0) : J)] with j hj
  exact hg j p (hj.1 (Finset.mem_singleton_self _))

variable (μ : Scale (Sample m η))

def t (i : Fin m) : μ.K := μ.q (fun s ↦ s.x i)

lemma independent (hg : Generic μ) : AlgebraicIndependent ℚ (t μ) := by
  let F : MvPolynomial (Fin m) ℚ →+* (Sample m η → ℚ) :=
    RingHom.pi (f := fun _ ↦ ℚ) fun s ↦ eval s.x
  have h : (aeval (R := ℚ) (t μ)).toRingHom = μ.q.comp F := by
    apply MvPolynomial.ringHom_ext
    · intro a
      have hh : (aeval (R := ℚ) (t μ)).toRingHom.comp C = (μ.q.comp F).comp C :=
        Subsingleton.elim _ _
      exact DFunLike.congr_fun hh a
    · intro i
      have he : F (X i) = fun s ↦ s.x i := by
        funext s
        exact eval_X i
      change aeval (R := ℚ) (t μ) (X i) = μ.q (F (X i))
      rw [aeval_X, he]
      rfl
  apply algebraicIndependent_iff.mpr
  intro P hzero
  by_contra hn
  change (aeval (R := ℚ) (t μ)).toRingHom P = 0 at hzero
  rw [h, RingHom.comp_apply] at hzero
  exact (Scale.q_ne_zero (μ := μ) (x := F P)).mpr (hg P hn) hzero

lemma out_q (a : Chart m) (i : Fin m) :
    μ.q (out a i) = if a i then t μ i - 1 else t μ i := by
  by_cases h : a i = true
  · have he : out a i = (fun s : Sample m η ↦ s.x i) - 1 := by
      funext s
      simp [out, h]
    rw [he, map_sub, map_one, ite_eq_left h]
    rfl
  · have he : out a i = (fun s : Sample m η ↦ s.x i) := by
      funext s
      simp [out, h]
    rw [he, ite_eq_right h]
    rfl

lemma jac_q (a : Chart m) :
    μ.q (jacVal a) = ∏ i, (μ.q (out a i))⁻¹ := by
  have he : (jacVal a : Sample m η → ℚ) = ∏ i, (out a i)⁻¹ := by
    funext s
    rw [Finset.prod_apply]
    rfl
  rw [he, map_prod]
  apply Finset.prod_congr rfl
  intro i _
  simpa using μ.q_zpow (out a i) (-1)

lemma make_menu (hg : Generic μ) (hH : μ.H = Sample.H) :
    ∃ M : Menu μ (Fin m) (Chart m), M.y = out ∧ M.j = jacVal := by
  have hi := independent μ hg
  choose D hD using fun i : Fin m ↦
    OAI.NumberTheory.Transcendence.FieldDerivation.derivation_of_independent hi
      (fun j ↦ if i = j then 1 else 0)
  let base : Chart m := fun _ ↦ false
  refine ⟨{ D := D, y := out, j := jacVal, base := base
            jacobian := ?_, j_ne := ?_, moderate := ?_, generates := ?_ }, rfl, rfl⟩
  · intro a
    rw [jac_q, jac]
    have hmat : (Matrix.of fun i j ↦ ld (D i) (μ.q (out a j))) =
        Matrix.diagonal (fun j ↦ (μ.q (out a j))⁻¹) := by
      ext i j
      simp only [Matrix.of_apply, ld, out_q]
      have hd : D i (if a j then t μ j - 1 else t μ j) = if i = j then 1 else 0 := by
        split <;> simp [hD, Derivation.map_one_eq_zero]
      rw [hd]
      by_cases he : i = j
      · subst j
        simp
      · simp [he]
    rw [hmat, Matrix.det_diagonal]
  · intro a
    rw [jac_q]
    exact Finset.prod_ne_zero_iff.mpr fun i _ ↦ inv_ne_zero
      (Scale.q_ne_zero.mpr (Eventually.of_forall fun s ↦ out_ne s a i))
  · intro a i
    apply Scale.moderate_of_bound
    refine ⟨1, Eventually.of_forall fun s ↦ ?_⟩
    rw [hH, one_mul]
    exact height_le s a i
  · intro a i
    have hmem : t μ i ∈ IntermediateField.adjoin ℚ (Set.range fun j ↦ μ.q (out base j)) := by
      apply IntermediateField.subset_adjoin
      exact ⟨i, by simp only [out_q, base, Bool.false_eq_true, ite_false]⟩
    rw [out_q]
    split
    · exact IntermediateField.sub_mem _ hmem (IntermediateField.one_mem _)
    · exact hmem

/-- A direct application of the proved rational logarithmic Jacobian inequality. -/
theorem rational_bound : RationalBound := by
  intro m hm η he
  have : Nonempty (Fin m) := ⟨⟨0, hm⟩⟩
  by_contra hn
  obtain ⟨μ, hH, hg⟩ := generic_scale hn
  obtain ⟨M, hy, hj⟩ := make_menu μ hg hH
  choose c hc using fun s : Sample m η ↦ lower s
  have hu := grid_bound_charge M c (show 0 < (m * η - 1)/2 by linarith)
  obtain ⟨s, hs, hbig⟩ := (hu.and (μ.tends.eventually (eventually_gt_atTop 0))).exists
  have heq : M.gain charge s (c s) = fun w ↦ fee s (c s w) w := by
    funext w
    unfold Menu.gain Menu.values fee
    rw [hy, hj]
  rw [heq, hH] at hs
  rw [hH] at hbig
  nlinarith [hc s, mul_pos (sub_pos.mpr he) hbig]

end ShortArc.Rational
