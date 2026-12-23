# Ancillary files for "The Radon–Nikodým property is determined by subspaces with a Schauder basis"

Formal proofs of Theorem 1 for real scalars and of Theorem 2 of the paper, in Lean 4 with Mathlib. The files were written by an AI system. No human has read them. Theorem 1 for complex scalars has not been formalized.

**Theorem 1, real scalars.** Let X be a real Banach space. If every subspace of X with a Schauder basis has the RNP, then X has the RNP. More precisely, if X fails the RNP, then X has a subspace that fails the RNP and has a Schauder basis with constant at most 58.

**Theorem 2.** Let X be a real Banach space that fails the convex point of continuity property (CPCP). Then X has a subspace that fails the point of continuity property (PCP), and hence the RNP, and has a Schauder basis with constant at most 58.

## The formal statements

Here X is a real normed space, and `CompleteSpace X` says that it is complete.

**Theorem 1** is at the end of `Theorem1.lean`. The definition of the RNP is at the beginning of `RNPMart.lean`.

```
def RNP (X : Type u) [NormedAddCommGroup X] [NormedSpace ℝ X] : Prop :=
  ∀ (Ω : Type v) [MeasurableSpace Ω] (μ : Measure Ω) [IsFiniteMeasure μ] (G : VectorMeasure Ω X),
    G ≪ᵥ μ.toENNRealVectorMeasure → G.variation univ ≠ ∞ →
    ∃ g : Ω → X, Integrable g μ ∧ ∀ A, MeasurableSet A → G A = ∫ ω in A, g ω ∂μ

theorem theorem1_first [CompleteSpace X]
    (h : ∀ Y : Submodule ℝ X, IsClosed (Y : Set X) → Nonempty (SchauderBasis ℝ Y) → RNP.{u, w} Y) :
    RNP.{u, v} X

theorem theorem1 [CompleteSpace X] (hX : ¬ RNP.{u, v} X) :
    ∃ (Y : Submodule ℝ X) (b : SchauderBasis ℝ Y),
      IsClosed (Y : Set X) ∧ (∀ n, ‖b.proj n‖ ≤ 58) ∧ ¬ RNP.{u, w} Y
```

`theorem1_first` is the first sentence of Theorem 1, and `theorem1` is the second one. `theorem1_basic` is the second sentence with the definition of a basic sequence in Section 1.2 instead of the Schauder bases of Mathlib.

**Theorem 2** is at the end of `Final3.lean`.

```
theorem theorem2_unconditional [CompleteSpace X] (hX : ¬ CPCP X) :
    ∃ (Y : Submodule ℝ X) (b : SchauderBasis ℝ Y),
      IsClosed (Y : Set X) ∧ (∀ n, ‖b.proj n‖ ≤ 58) ∧ ¬ PCP Y ∧ ¬ SmallSlices Y
```

`SmallSlices` is the condition (R3) of Section 1.2. `theorem2_RNP` at the end of `Remarks.lean` is the same theorem with `¬ RNP Y` instead of `¬ SmallSlices Y`.

`no_l1n_unconditional` is an additional statement: if X fails the PCP and does not contain the spaces ℓ₁ⁿ uniformly (`HasL1n`, `Sec5d.lean`), then X has a subspace that fails the PCP and has a Schauder basis with constant at most 58. This is a special case of the first part of Remark 19.

There are no other hypotheses. In particular, no classical theorem is assumed: the RNP is defined by vector measures, as in the paper, and the equivalent conditions (R1), (R2) and (R3) are not used as definitions or hypotheses in Theorem 1. The axioms are the three standard axioms of Lean (`propext`, `Classical.choice`, `Quot.sound`); `sorry` does not occur.

## Comparison with the paper

Lean checks the proofs, but not that the definitions have the intended meaning. A reader has to compare them with Section 1.2 of the paper. The author of these files and one more AI worker, who had no part in the proofs, have compared them. Definitions without a file name are those of Mathlib.

| Paper | Lean |
|---|---|
| real Banach space X | `NormedAddCommGroup X`, `NormedSpace ℝ X`, `CompleteSpace X` |
| subspace (closed and linear) | `Y : Submodule ℝ X` with `IsClosed (Y : Set X)`; the norm of Y is the norm of X |
| X has the RNP | `RNP X` (`RNPMart.lean`), with the notions of the next six lines |
| finite measure space (Ω, 𝒜, μ) | `MeasurableSpace Ω`, `μ : Measure Ω`, `IsFiniteMeasure μ` |
| countably additive G : 𝒜 → X | `G : VectorMeasure Ω X`; by convention G A = 0 if A is not measurable |
| G is μ-continuous | `G ≪ᵥ μ.toENNRealVectorMeasure`, that is, μ(A) = 0 implies G(A) = 0; for G of bounded variation this is the same as G(A) → 0 for μ(A) → 0, see `RNP_iff` below |
| G has bounded variation | `G.variation univ ≠ ∞`; `G.variation univ` is the supremum of the sums Σ‖G(A_i)‖ over the finite partitions of Ω into measurable sets |
| Bochner integrable g | `Integrable g μ` |
| G(A) = ∫_A g dμ for all A ∈ 𝒜 | `∀ A, MeasurableSet A → G A = ∫ ω in A, g ω ∂μ` |
| Schauder basis of Y | `b : SchauderBasis ℝ Y`: vectors b₀, b₁, … in Y and continuous linear functionals b₀*, b₁*, … on Y with b_i*(b_i) = 1 and b_i*(b_j) = 0 for i ≠ j, such that for every y ∈ Y the partial sums Σ_{i<n} b_i*(y) b_i converge to y |
| with constant at most 58 | `∀ n, ‖b.proj n‖ ≤ 58`, where `b.proj n` is the partial sum projection y ↦ Σ_{i<n} b_i*(y) b_i onto the span of the first n vectors |
| basic sequence with constant at most β | `IsBasic β e` (`Final.lean`): the inequality of Section 1.2 for infinite sequences e₀, e₁, …, and all vectors are different from 0 |
| closed linear span of (e_n) | `(Submodule.span ℝ (range e)).topologicalClosure` |
| PCP, CPCP | `PCP X`, `CPCP X`, with `WeakOpen` (`Final.lean`) |
| condition (R3) | `SmallSlices X` (`Final2.lean`) |

Four remarks.

* All spaces in Theorems 1 and 2 are complete, because a closed subspace of a Banach space is complete. (In an incomplete space the integral of Mathlib is 0 by convention.)
* The words "for every finite measure space" mean in Lean: for every type Ω in some universe `v`. In Theorem 1 this universe is arbitrary, and it may be different for X and for the subspaces. `RNP_universe` shows that for Banach spaces the property does not depend on it.
* A `SchauderBasis` is always an infinite sequence. So `theorem1_first` needs the hypothesis only for subspaces with an infinite basis.
* `Remarks.lean` contains tests of the definition of the RNP. `RNP_iff` shows that `RNP` is equivalent to a form in which countable additivity, μ-continuity (with ε and δ) and bounded variation are written out as in the books. The real line has the RNP (`RNP_real`), and ℓ_∞ does not have it (`not_RNP_linfty`). The RNP passes to closed subspaces (`RNP.subspace`), so Theorem 1 gives an equivalence (`theorem1_iff`).

`statements.txt` contains the definitions and the final statements as they were printed by the type checker nanoda (version 0.4.17); the universes are not printed. This program is independent of the kernel of Lean. It checked the final theorems and everything on which they depend, including the part of Mathlib that is used. The type checker con-ron did the same.

## The files

They are listed in the order in which they are compiled. The first table belongs to Theorem 2.

| File | Part of the paper |
|---|---|
| `Sec6.lean` | Lemma 13(b); Section 6: Lemmas 15, 16, 17 and Proposition 18 |
| `Sec7.lean` | (2.1), Lemma 4; the construction of Section 7 |
| `Sec5a.lean` | Lemma 3, Lemma 13(a), Step A |
| `Sec5b.lean` | the two properties (I) and (II), Step B |
| `Sec5c.lean` | Step C as it is printed, with a consequence of the theorem of Rosenthal and of Bourgain, Fremlin and Talagrand as a hypothesis; Case 1 |
| `Sec5d.lean` | Lemma 5, Lemma 6, Case 2 |
| `Final.lean` | the definitions; Theorem 2 and the first part of Remark 19 with this quoted theorem as a hypothesis |
| `Final2.lean` | a basic sequence is a Schauder basis in the sense of Mathlib; the RNP in the form (R3) implies the PCP |
| `StepC2.lean` | the argument of Remark 20, which replaces Step C; a finite form of an argument of James, which replaces Pisier's theorem |
| `Final3.lean` | Theorem 2 without a hypothesis |
| `Sec44c.lean` | Section 4.4(c), a step for complex scalars in the proof of Theorem 1; it is not used in the other files |

The second table belongs to Theorem 1. The proof also uses Lemmas 5 and 6 from `Sec5d.lean`, and Theorem 2.

| File | Part of the paper |
|---|---|
| `RNPMart.lean` | the definition of the RNP; in a space with the RNP bounded approximate martingales are Cauchy sequences in L₁ |
| `RNPProd.lean` | Section 4.1: independent random choices |
| `RNPBush.lean` | the RNP implies the condition (R3) |
| `RNPCells.lean` | Section 3.4: Lemma 8 and (3.8) |
| `RNPCalc.lean` | Lemmas 9 and 10 |
| `RNPSigns.lean` | the argument that replaces type and Pisier's theorem in Lemmas 6 and 11 |
| `RNPStep.lean` | Section 3.5: one step of the construction |
| `RNPTree.lean` | Section 3.5: the tree with the properties of Proposition 7 |
| `RNPAvg.lean` | Section 4.1: the averages over random dyadic subtrees |
| `RNPGlue.lean` | Lemma 4, for blocks that are given as finite sequences; the basis of a two-dimensional space in Section 4.2 |
| `RNPCaseA.lean` | Section 4.2 |
| `RNPCaseB.lean` | Section 4.3 |
| `Theorem1.lean` | Theorem 1 |
| `Remarks.lean` | the remarks above; Theorem 2 with the RNP by vector measures |

## Differences from the printed proofs

**Theorem 1.**

* Spaces that fail the CPCP are treated by Theorem 2, as mentioned in Remark 12. So Section 3.3 is not formalized. For the other spaces the construction of Section 3.5 is used. The paper distinguishes spaces without and with the PCP; the formal proof distinguishes spaces without and with the CPCP. Section 3.5 uses only the CPCP.
* The sets C(A) of Section 3.4 are the convex hulls of the averages of a vector measure without density. So operators on L₁ and the condition (R1) do not occur.
* Type and Pisier's theorem are replaced by an elementary argument with signs. It distinguishes whether or not X contains, for every n, vectors e₁, …, e_n with ½Σ|a_k| ≤ ‖Σa_k e_k‖ ≤ Σ|a_k| for all real a_k. If X does not contain such vectors for every n, then the cells are also made smaller during the construction, such that the average over 2^k nodes hardly depends on the choice of the points in their cells (`Cells.avg`, and `Qavg` in `RNPTree.lean`). This takes the place of Lemma 11.
* Convergence in L₁ replaces convergence almost everywhere. The statement that takes the place of (R2) is proved in `RNPMart.lean`.
* In Section 4.2 the limits of the averages give a bounded set and an ε > 0 such that every point of the set belongs to the closed convex hull of the points of the set that have distance at least ε from it. By `RNPBush.lean` a space with the RNP does not contain such a set. This replaces the martingale of that section.
* The nodes of the tree are numbered in the order of the construction, and there is a space Z after every node instead of every level.

**Theorem 2.** Step C and Pisier's theorem are replaced as in the first table, and the ranks and König's lemma in Section 7.2 are replaced by an induction (`tree` in `Sec7.lean`). The comments in these files refer to an earlier version of the paper ("frozen text 9d15ef1e"). The theorems, sections and formulas that they mention have the same numbers in the present version.

## How to check

One needs Lean 4.36.0 and a compiled copy of Mathlib with the tag v4.36.0 (commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`):

```
git clone --branch v4.36.0 --depth 1 https://github.com/leanprover-community/mathlib4
cd mathlib4 && lake exe cache get && cd ..
./check.sh mathlib4
```

The last command compiles all files and prints the axioms of the main results. It takes about four minutes on one core.

```
./check.sh mathlib4 independent
```

does the same. Then it checks the compiled files again with `leanchecker`, which uses the kernel of Lean, and the final theorems with two other type checkers, nanoda and con-ron. It compares the theorems that nanoda prints with `statements.txt`. The three programs belong to Lean 4.36.0. This takes about five more minutes.

`check_out.txt` is the output of the second command on our computer. The two warnings concern old names in Mathlib.
