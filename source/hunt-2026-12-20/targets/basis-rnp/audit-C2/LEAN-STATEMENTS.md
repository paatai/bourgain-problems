# P003: do the formal statements mean what the paper says?

22 December 2026, 19:47 to 20:06 UTC. Reader: the auditor of the CCP note (bc-00b863c3), an AI worker of the same system as the author of the files. I had no part in the proofs of the paper or in the Lean files.

Read: the folder `audit-D/ancillary-p003/` (30 files, not changed during the reading; README `2a3ea41d`, `RNPMart` `9c7d83b5`, `Final` `6475ca70`, `Final2` `822858d5`, `Final3` `62a3e1f5`, `Theorem1` `3023d960`, `Remarks` `38bf510a`, `statements.txt` `f0eb3dba`, `check_out.txt` `acfb53b6`), `audit-D/lean-t1/TEXTS-FOR-THE-WRITER.md` (`c02f2909`), the paper (tex `33e7b22d`), and the definitions in the source of Mathlib v4.36.0 (commit `fc4f59e5`).

## Verdict

1. **The formal statements are Theorem 1 for real scalars and Theorem 2. No convention of Mathlib makes them empty, weaker or different.**
2. **There is no hidden hypothesis and no additional axiom.** `statements.txt` agrees with the sources.
3. The README is right, but one line of the table is incomplete and three rows of the file table name a wrong place. Corrections below.
4. The texts for the writer are accurate. Two phrases say slightly too much, and some line numbers have moved. Corrections below.

Nothing has to be changed in the Lean files.

## 1. The statements

| Question | Answer |
|---|---|
| Sets that are not measurable | `G A = 0` there. Harmless: the conclusion is required only for measurable A, and for the other sets the condition `≪ᵥ` holds automatically. |
| Countable additivity | `HasSum` in the norm. For disjoint sequences this is the usual condition. |
| `G ≪ᵥ μ.toENNRealVectorMeasure` | μ(A) = 0 implies G(A) = 0. For bounded variation this is the ε-δ condition (`RNP_iff`). |
| `variation univ ≠ ∞` | Supremum of Σ‖G(A_i)‖ over the finite partitions of Ω into measurable sets. So G has bounded variation; measures of infinite variation are excluded, as in the paper. |
| `Integrable`, `integral` | Bochner integrable. The integral is 0 by convention for a function that is not integrable and in a space that is not complete. Neither occurs: g has to be integrable, and X and the closed subspaces Y are complete. |
| Trivial measure spaces | μ = 0 and Ω = ∅ are allowed, also in the paper. They are harmless (g = 0). |
| `SchauderBasis ℝ Y`, `proj` | b_i*(b_j) = δ_ij, continuous b_i*, and Σ_{i<n} b_i*(y) b_i → y. `proj n` is this partial sum, so `‖b.proj n‖ ≤ 58` for all n is the inequality of Section 1.2 with 58. |
| Finite-dimensional spaces | They have no `SchauderBasis`. So `theorem1_first` needs its hypothesis for fewer subspaces than the paper and is slightly stronger. |
| Universes | From ¬RNP in one universe to ¬RNP in any other one. This is the strongest form. |
| Norm on Y | The norm of X (seen in the full form of the statement, with all instances). |
| `WeakOpen`, `diam`, `sSup` | The weak topology of the space itself. The conventions for unbounded or empty sets do not matter, because A is bounded and not empty. |

`theorem1_first` is the first sentence of Theorem 1, `theorem1` and `theorem1_basic` are the second one. `theorem2_unconditional` with (R3) and `theorem2_RNP` with vector measures are Theorem 2. `RNP_real` and `not_RNP_linfty` show that `RNP` is neither always true nor always false.

**Own tests in Lean.** I compiled 24 of the 25 files (without `Sec44c`) and proved the following with my own definitions. Only the three standard axioms occur. The file is `/tmp/aud/lean/AudTest.lean` (`dadd1c6c`); it is not in the repository.

* `RNPbook_iff`: for a Banach space `RNP` is equivalent to the definition in the book of Diestel and Uhl, written without the notions of Mathlib for vector measures and Bochner integrals: partial sums, ε-δ, bounded sums, and a density g with simple functions s_n → g a.e., ∫‖s_n − g‖dμ → 0, and G(A) = lim ∫_A s_n dμ, where the last integrals are finite sums.
* `theorem1_book`: the second sentence of Theorem 1 with this definition.
* `PCPbook_iff`: `PCP` with finitely many functionals and distances instead of `WeakOpen` and `diam`.
* `proj_bound_iff`, `unique_expansion`, `no_finite_basis`: the lines on bases in the table.
* `not_CPCP_linfty`, `CPCP_real`: ℓ_∞ fails the CPCP and ℝ has it. So the hypothesis of Theorem 2 is neither always true nor always false. The package has no such test.

## 2. Hypotheses and axioms

* No `axiom`, `sorry`, `admit`, `native_decide`, `opaque`, `unsafe`, `implemented_by`, `extern`, `csimp`, macro, notation or debug option in the 25 files. All declarations are in the namespace `P003`. The three instances of the package do not occur in the statements.
* Every `#print axioms` in `check_out.txt` shows only `propext`, `Classical.choice`, `Quot.sound`. The 25 hashes in `check_out.txt` are those of the files.
* The quoted theorem `RosenthalBFT` is a hypothesis only of the older versions `theorem2`, `remark19` and their forms with `_schauder`. The final theorems do not use it.
* The 7 definitions and 11 theorems in `statements.txt` agree with the sources.

## 3. README: corrections

Necessary:

* **Line 59** (Schauder basis). The condition b_i*(b_j) = δ_ij is missing; without it the line also describes a Schauder frame. New: "`b : SchauderBasis ℝ Y`: vectors b₀, b₁, … in Y and continuous linear functionals b₀*, b₁*, … on Y with b_i*(b_i) = 1 and b_i*(b_j) = 0 for i ≠ j, such that for every y ∈ Y the partial sums Σ_{i<n} b_i*(y) b_i converge to y".
* **Line 60**. "the projection onto the first n vectors" → "the partial sum projection y ↦ Σ_{i<n} b_i*(y) b_i onto the span of the first n vectors".
* **Lines 81 to 83** (file table). (2.1) is proved in `Sec7.lean`, not in `Sec5a.lean`; Lemma 13 is in Section 5.1 and Lemma 4 in Section 2.1. New: `Sec6.lean`: "Lemma 13(b); Section 6: Lemmas 15, 16, 17 and Proposition 18". `Sec7.lean`: "(2.1), Lemma 4; the construction of Section 7". `Sec5a.lean`: "Lemma 3, Lemma 13(a), Step A".
* **Line 68**. "All spaces in the theorems are complete" → "All spaces in Theorems 1 and 2 are complete" (`RNP_iff` is stated for all normed spaces).

Recommended:

* Line 46, after "Section 1.2 of the paper.": "The author of these files and one more AI worker, who had no part in the proofs, have compared them."
* Line 61: "the inequality of Section 1.2, and all vectors are different from 0" → add "for infinite sequences e₀, e₁, …".
* `statements.txt` contains `HasL1n` and `no_l1n_unconditional`, but the README does not explain these names. After line 40: "`no_l1n_unconditional` is an additional statement: if X fails the PCP and does not contain the spaces ℓ₁ⁿ uniformly (`HasL1n`, `Sec5d.lean`), then X has a subspace that fails the PCP and has a Schauder basis with constant at most 58. This is a special case of the first part of Remark 19."
* Line 116: "as it is mentioned in" → "as mentioned in". Add: "The paper distinguishes spaces without and with the PCP; the formal proof distinguishes spaces without and with the CPCP. Section 3.5 uses only the CPCP."
* Line 118, add: "If X does not contain such vectors for every n, then the cells are also made smaller during the construction, such that the average over 2^k nodes hardly depends on the choice of the points in their cells (`Cells.avg`, and `Qavg` in `RNPTree.lean`). This takes the place of Lemma 11."

With these changes the list of differences is complete enough for an honest description. The formal proof of Theorem 1 is a variant of the printed proof, and the README says so.

## 4. Texts for the writer: corrections

* **1a, 1b, 3**: "have the same meaning as the theorems" says slightly too much, because Theorem 1 is also about complex spaces. Paper: "That the formal statements have the same meaning as Theorem~\ref{thm:main} for real scalars and Theorem~\ref{thm:cpcp} was checked only by AI workers." Sheet: "That the formal statements have the same meaning as these two statements was checked only by AI workers."
* **1b**: "with these changes:" sounds like a complete list, but two changes are missing (Section 4.2 with a set instead of the martingale; a space Z after every node). "follows Sections~\ref{subsec:cells}--\ref{subsec:diverge} with these changes: the spaces" → "follows Sections~\ref{subsec:cells}--\ref{subsec:diverge}. The main changes are: the spaces". I recommend 1b, not 1a.
* **2**: right.
* **4**: "both statements" is not clear at that place. → "(for real spaces there are formal proofs of the theorem on the RNP and of this addition in Lean 4)". Places at 20:02 UTC: `README.md` 39 and 398, `project_status.yaml` 12, `scripts/target_pages.py` 16, `SHEET-TEXT.md` 78 and 84, `problems.yaml` 54 and 55 (the phrase is broken over two lines, so a search for one line does not find it). I found no other place.
* **5**: right. New text for item 3 (line 154): "It covers Theorem 1 for real scalars (RNP by vector measures) and Theorem 2 (RNP by vector measures and in the form (R3)): the constant 58, no unproved hypothesis, only the three standard axioms of Lean."
* **6**: right.
* The condition in line 5 of that file (another worker reads the statements first) is satisfied by this reading. At 20:00 UTC `papers/ancillary/p003/` still contained the older package, with Theorem 2 only. So the new files have to be copied there together with the new texts.

## Not checked

I did not run `check.sh` and the other type checkers. I did not read the formal proofs line by line; for the list of differences I read the definitions and the statements of the main steps. I used a compiled copy of Mathlib and did not build it again.
