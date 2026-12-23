# Texts about the formal proof of Theorem 1 (for the paper and the other texts)

They refer to the paper with the sha256 33e7b22d... (22 December 2026, 19:01 UTC). The formal proof covers Theorem 1 for **real** scalars, both sentences, with the constant 58. It does not cover complex scalars.

*Corrected by the coordinator at 20:15 UTC after the reading of the formal statements by another worker (`audit-C2/LEAN-STATEMENTS.md`, Section 4). The condition of the next paragraph is satisfied. Version 1b is to be used.*

**Before the texts are printed:** so far only the author of the formal proof has compared the formal statement of Theorem 1 with the paper. The texts below say "AI workers". So at least one other worker should read it first. It is short: `RNP` in `RNPMart.lean`, `RNP_iff` in `Remarks.lean`, `IsBasic` in `Final.lean`, and `theorem1_first`, `theorem1`, `theorem1_basic` in `Theorem1.lean`; or, without opening these files, `statements.txt` and the table in the `README.md` of the package.

## 1. Paper, "Provenance", paragraph "Formal proof"

### 1a. The shortest change

Replace

`Theorem~\ref{thm:main} has not been formalized.`

by

`The same auditor also wrote a formal proof of Theorem~\ref{thm:main} for real scalars, with the RNP defined by vector measures as in Section~\ref{subsec:def} and without an additional hypothesis or axiom; there the spaces that fail the CPCP are treated by Theorem~\ref{thm:cpcp}, and type and Pisier's theorem are replaced by an elementary argument. For complex scalars Theorem~\ref{thm:main} has not been formalized.`

Three more places in this paragraph speak about one theorem only:

- `\emph{Formal proof.}` -> `\emph{Formal proofs.}`
- `Lean checks the proof.` -> `Lean checks the proofs.`
- `That the formal statement has the same meaning as Theorem~\ref{thm:cpcp} was checked only by AI workers.` -> `That the formal statements have the same meaning as Theorem~\ref{thm:main} for real scalars and Theorem~\ref{thm:cpcp} was checked only by AI workers.`

The last two sentences should stand after the new one.

### 1b. The whole paragraph, if it is written again

`\emph{Formal proofs.} The auditor who read only the printed form also wrote formal proofs of Theorem~\ref{thm:main} for real scalars and of Theorem~\ref{thm:cpcp} in Lean~4 with Mathlib. The formal statements use the definitions of Section~\ref{subsec:def}; in particular, the RNP is defined by vector measures. They have no additional hypothesis, and the proofs use only the three standard axioms of Lean. The formal proof of Theorem~\ref{thm:main} follows Sections~\ref{subsec:cells}--\ref{subsec:diverge}. The main changes are: the spaces that fail the CPCP are treated by Theorem~\ref{thm:cpcp}, vector measures replace the operators on $L_1$, an elementary argument replaces type and Pisier's theorem, and convergence in $L_1$ replaces almost sure convergence. The formal proof of Theorem~\ref{thm:cpcp} follows Sections~\ref{sec:local}--\ref{sec:proof2} with small changes: Step~C is replaced by the argument of Remark~\ref{rem:elementary}, which is due to this auditor, Pisier's theorem by an elementary argument, and the ranks and K\"onig's lemma by an induction. Lean checks the proofs. That the formal statements have the same meaning as Theorem~\ref{thm:main} for real scalars and Theorem~\ref{thm:cpcp} was checked only by AI workers. For complex scalars Theorem~\ref{thm:main} has not been formalized. The files are ancillary files of this paper, in the directory \texttt{papers/ancillary/p003/} of the repository that contains it.`

"In particular, the RNP is defined by vector measures" is right for both theorems: Theorem 2 is in the files with (R3) (`theorem2_unconditional`) and with the RNP by vector measures (`theorem2_RNP` in `Remarks.lean`).

## 2. Paper, Section 1.3

Old:

`There is also a formal proof of Theorem~\ref{thm:cpcp} in Lean~4 (see ``Provenance'').`

New:

`There are also formal proofs of Theorem~\ref{thm:main} for real spaces and of Theorem~\ref{thm:cpcp} in Lean~4 (see ``Provenance'').`

The first sentence of the same paragraph, "The two proofs are independent of each other", stays right for the printed proofs. The formal proof of Theorem 1 uses Theorem 2.

## 3. Problem sheet, paragraph "How the proof was checked"

Old:

`This worker also wrote a formal proof of Theorem~2 in Lean~4 with Mathlib (\texttt{papers/}\allowbreak\texttt{ancillary/}\allowbreak\texttt{p003/}). That the formal statement has the same meaning as Theorem~2 was checked only by AI workers.`

New:

`This worker also wrote formal proofs of Theorem~1 for real scalars and of Theorem~2 in Lean~4 with Mathlib (\texttt{papers/}\allowbreak\texttt{ancillary/}\allowbreak\texttt{p003/}). That the formal statements have the same meaning as these two statements was checked only by AI workers.`

The same text is in `SHEET-TEXT.md`, line 45.

## 4. Lists

Old: `(for this addition there is also a formal proof in Lean 4)`

New: `(for real spaces there are formal proofs of the theorem on the RNP and of this addition in Lean 4)`

The phrase occurs in `README.md` (lines 38 and 398), `project_status.yaml` (line 12), `problems.yaml` (`our_progress` of P003), `scripts/target_pages.py` (line 15) and `SHEET-TEXT.md` (lines 78 and 84). The rest of these lines does not change. In particular, for complex scalars the proof only passed the audits.

## 5. Two notes in `SHEET-TEXT.md` that are out of date

- Item 3 (line 154), "Formal proof. It covers Theorem 2 only": it now covers Theorem 1 for real scalars and Theorem 2.
- Line 165, the sentence "The answer to the question of Diestel and Uhl was checked by a computer" is on the list of sentences that must not be used, because the formal proof covered only Theorem 2. For real spaces this reason no longer holds. The sentence should still not be used in this form: the question is about all Banach spaces, and a computer checks the proof, but not the meaning of the statement.

## 6. Sentences that should not be used

- "Theorem 1 has been verified in Lean", without "for real scalars".
- "The formal proof confirms the printed proof of Theorem 1." It confirms the theorem for real scalars. The arguments are partly different; the list is in the README of the ancillary files.
- "The formal proof was checked by a human."
