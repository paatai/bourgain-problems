import RateWideTheorem

/-! Independent type checks using the two archived question definitions. -/

namespace SubmittedCoalition

noncomputable def cubeProb {n : ℕ} (P : (Fin n → Bool) → Prop) : ℝ := by
  classical
  exact ((Finset.univ.filter P).card : ℝ) / (2 : ℝ) ^ n

/-- `E f = μ{f = 1}` for a Boolean function on `{0,1}^n`. -/
noncomputable def expectation {n : ℕ} (f : (Fin n → Bool) → Bool) : ℝ :=
  cubeProb (fun x ↦ f x = true)

/-- `I^+_S(f)`: influence of the coalition `S` toward one. -/
noncomputable def Iplus {n : ℕ} (f : (Fin n → Bool) → Bool)
    (S : Finset (Fin n)) : ℝ :=
  cubeProb (fun x : Fin n → Bool ↦
    ∃ y : Fin n → Bool, f y = true ∧ ∀ i : Fin n, i ∉ S → x i = y i) -
    expectation f

/-- The page-3 question of P358: existence of a fixed `β > 0` and a family of
Boolean functions of density greater than `n^{-β}` such that no coalition of
size `0.1 n` has influence `Ω(1)`. -/
def LowDensityNoInfluentialCoalition : Prop :=
  ∃ β : ℝ, 0 < β ∧
    ∃ f : ∀ n : ℕ, (Fin n → Bool) → Bool, ∃ N₀ : ℕ,
      (∀ n : ℕ, N₀ ≤ n → (n : ℝ) ^ (-β) < expectation (f n) ∧ expectation (f n) ≤ 1 / 2) ∧
      ∀ c : ℝ, 0 < c → ∃ Nc : ℕ, ∀ n : ℕ, Nc ≤ n →
        ∀ S : Finset (Fin n), S.card = n / 10 → Iplus (f n) S < c

theorem negative_answer : ¬ LowDensityNoInfluentialCoalition := P358.one_tenth

end SubmittedCoalition

namespace SubmittedDensity

noncomputable def cubeProb {n : ℕ} (P : (Fin n → Bool) → Prop) : ℝ := by
  classical
  exact ((Finset.univ.filter P).card : ℝ) / (2 : ℝ) ^ n

/-- `E f = μ{f = 1}` for a Boolean function on `{0,1}^n`. -/
noncomputable def expectation {n : ℕ} (f : (Fin n → Bool) → Bool) : ℝ :=
  cubeProb (fun x ↦ f x = true)

/-- `I^+_S(f)`: influence of the coalition `S` toward one. The probability of
`u` on `[n] \ S` extends to a `1` by varying the coordinates in `S`, minus `E f`. -/
noncomputable def Iplus {n : ℕ} (f : (Fin n → Bool) → Bool)
    (S : Finset (Fin n)) : ℝ :=
  cubeProb (fun x : Fin n → Bool ↦
    ∃ y : Fin n → Bool, f y = true ∧ ∀ i : Fin n, i ∉ S → x i = y i) -
    expectation f

/-- The property that every coalition of size at most `(1/2-δ)n` has
`I^+_S(f) < α`. -/
def NoInfluentialCoalition {n : ℕ} (f : (Fin n → Bool) → Bool)
    (α δ : ℝ) : Prop :=
  ∀ S : Finset (Fin n), (S.card : ℝ) ≤ (1 / 2 - δ) * (n : ℝ) →
    Iplus f S < α

/-- The polynomial-density lower-bound question behind Question 2.1: there are
`β > 0` and Boolean functions with `E f > n^{-β}` and `I^+_S(f) < α` for every
coalition of size at most `(1/2-δ)n`. -/
def OptimalDensityPolynomialPossibility : Prop :=
  ∀ α δ : ℝ, 0 < α → 0 < δ → δ < 1 / 2 →
    ∃ β : ℝ, 0 < β ∧ ∃ N₀ : ℕ, ∀ n : ℕ, N₀ ≤ n →
      ∃ f : (Fin n → Bool) → Bool,
        (n : ℝ) ^ (-β) < expectation f ∧ expectation f < 1 / 2 ∧
          NoInfluentialCoalition f α δ

theorem negative_answer : ¬ OptimalDensityPolynomialPossibility := P358.no_polynomial_possibility

end SubmittedDensity

#print OMA.S_bourgain_p358.cubeProb
#print OMA.S_bourgain_p358.expectation
#print OMA.S_bourgain_p358.Iplus
#print OMA.S_bourgain_p358.LowDensityNoInfluentialCoalition
#print OMA.S_bourgain_p358.NoInfluentialCoalition
#print OMA.S_bourgain_p358.OptimalDensityPolynomialPossibility
#print P358.force
#check P358.Wide.local_gain
#check P358.Wide.superpolynomial
#check P358.Wide.tenth
#check P358.Wide.density_ceiling
#check P358.polynomial_coalitions
#check P358.sublinear_coalitions
#check P358.density_upper
#check P358.one_tenth
#check P358.no_polynomial_possibility
#print axioms P358.SparseLimit.ballot_step
#print axioms P358.SparseLimit.no_low_density_family
#print axioms P358.polynomial_coalitions
#print axioms P358.sublinear_coalitions
#print axioms P358.one_tenth
#print axioms P358.density_upper
#print axioms P358.no_polynomial_possibility
#print axioms SubmittedCoalition.negative_answer
#print axioms SubmittedDensity.negative_answer
#print axioms P358.Wide.local_gain
#print axioms P358.Wide.superpolynomial
#print axioms P358.Wide.tenth
#print axioms P358.Wide.density_ceiling
