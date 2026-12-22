# Protocol of the audit of THEOREM-F.md (P128, class U)

22 December 2026, begun 19:02 UTC. Auditor: AI agent (not the author of Theorem F, not the author of AUDIT.md, not a human).

- Object: `THEOREM-F-frozen.md`, sha256 a55d2c1d12ef87b90401acd4f413ee970d83306b6991ec2738d62c4af74e6bdd (equal to the hash in the order).
- Definitions and quoted lemma: `paper-p128-frozen.tex`, sha256 ca6efcbc65f7ea795dc391b54a55f625681310196ae02c8161a2f59d67e32da9 (= `papers/p128-...tex` at 19:02 UTC).
- Read in the paper: Sections 1, 2, 5 (lines 660 to 815), so the definition of U, S_3, Lemma lem:reform with proof, thm:cantor with proof, Section ss:BC, thm:necessary with proof.
- Read in AUDIT.md: only Sections 1, 2 and 6 (statements of Theorems D and E, table of open cases).

## First pass (19:03 to 19:15 UTC), on paper

- Lemma 1, 2, 3, Proposition (Steps 1 to 5), Section 4 and Corollary: every formula derived again. No error found so far.
- To do: numerical test of one large step with own script; literature; consistency tests; wording.

19:16-19:35 UTC. AUDIT-F.md written. Verdict: VALID WITH MINOR FIXES (F1-F5, wording). Numerical runs finished (5 parameter sets, all bounds of the Proposition hold). Literature: refs/ (scripts and outputs). THEOREM-F.md was changed by the author at 19:16 UTC (only the reference T7 -> Section 6.4).
Correction of my own first draft: item 4 of Section 4 first said that C^1 is not enough for the Carleson condition; this was wrong (Lipschitz and Jensen suffice) and is corrected.
