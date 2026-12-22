# Ancillary files for "The Radon–Nikodým property is determined by subspaces with a Schauder basis"

A formal proof of Theorem 2 of the paper in Lean 4 with Mathlib. The files were written by an AI system. No human has read them. Theorem 1 has not been formalized.

**Theorem 2.** Let X be a real Banach space that fails the convex point of continuity property (CPCP). Then X has a subspace that fails the point of continuity property (PCP), and hence the RNP, and has a Schauder basis with constant at most 58.

**Formal statement** (end of `Final3.lean`):

```
theorem theorem2_unconditional [CompleteSpace X] (hX : ¬ CPCP X) :
    ∃ (Y : Submodule ℝ X) (b : SchauderBasis ℝ Y),
      IsClosed (Y : Set X) ∧ (∀ n, ‖b.proj n‖ ≤ 58) ∧ ¬ PCP Y ∧ ¬ SmallSlices Y
```

Here X is a real normed space, and `CompleteSpace X` says that it is complete. There is no other hypothesis. The axioms are the three standard axioms of Lean (`propext`, `Classical.choice`, `Quot.sound`); `sorry` does not occur.

**What a reader has to compare with the paper.** Lean checks the proof, but not that the definitions have the intended meaning. They are:

* `WeakOpen`, `PCP`, `CPCP` (`Final.lean`): the definitions of Section 1.2, with the weak topology of Mathlib.
* `SmallSlices` (`Final2.lean`): the condition (R3) of Section 1.2, which is equivalent to the RNP. The equivalence is a quoted theorem and is not formalized.
* `SchauderBasis` and `proj` (Mathlib, `Mathlib/Analysis/Normed/Module/Bases.lean`): a sequence of vectors with continuous coordinate functionals such that the partial sums converge to x for every x; `b.proj n` is the projection onto the first n vectors.

`statements.txt` contains these definitions and the final statements as they were printed by the external type checker nanoda (version 0.4.17). This program is independent of the kernel of Lean. It checked the final theorems and everything on which they depend, including the part of Mathlib that is used.

**Files**, in the order in which they are compiled:

| File | Part of the paper |
|---|---|
| `Sec6.lean` | Section 6: Lemmas 13(b), 15, 16, 17 and Proposition 18 |
| `Sec7.lean` | Section 7: Lemma 4 and the construction |
| `Sec5a.lean` | (2.1), Lemma 3, Lemma 13(a), Step A |
| `Sec5b.lean` | the two properties (I) and (II), Step B |
| `Sec5c.lean` | Step C as it is printed, with a consequence of the theorem of Rosenthal and of Bourgain, Fremlin and Talagrand as a hypothesis; Case 1 |
| `Sec5d.lean` | Lemma 5, Lemma 6, Case 2 |
| `Final.lean` | the definitions; Theorem 2 and the first part of Remark 19 with this quoted theorem as a hypothesis |
| `Final2.lean` | a basic sequence is a Schauder basis in the sense of Mathlib; the RNP in the form (R3) implies the PCP |
| `StepC2.lean` | the argument of Remark 20, which replaces Step C; a finite form of an argument of James, which replaces Pisier's theorem |
| `Final3.lean` | Theorem 2 without a hypothesis |
| `Sec44c.lean` | Section 4.4(c), a step for complex scalars in the proof of Theorem 1; not used for Theorem 2 |

The formal proof differs from the printed one at a few places: Step C and Pisier's theorem as in the table, and the ranks and König's lemma in Section 7.2 are replaced by an induction (`tree` in `Sec7.lean`). The comments in the files refer to an earlier version of the paper ("frozen text 9d15ef1e"). The theorems, sections and formulas that they mention have the same numbers in the present version.

**How to check.** One needs Lean 4.36.0 and a compiled copy of Mathlib with the tag v4.36.0:

```
git clone --branch v4.36.0 --depth 1 https://github.com/leanprover-community/mathlib4
cd mathlib4 && lake exe cache get && cd ..
./check.sh mathlib4
```

The last command takes about two minutes on one core. For every main result it prints the axioms. `check_out.txt` is the output on our computer. The two warnings concern old names in Mathlib.
