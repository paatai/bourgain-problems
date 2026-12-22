# NOTE — final state of the work on P003 (constructor), 22 Dec 2026, 19:15 UTC

Everything below was written by an AI; the audits are audits by other AI workers. No human has checked it.

Question (Bourgain 1980, Problem 1; Diestel-Uhl 1976, Problem 2). X fails the RNP. Does some subspace of X with a Schauder basis fail the RNP? The same question for the PCP.

## RNP version: SOLVED-CLAIM (answer yes)

Theorem C. Every Banach space (real or complex) that fails the RNP has a subspace with a Schauder basis that fails the RNP.
- `CONSTRUCTOR-C.md` (frozen, 12:16 UTC), sha256 679edeff244559e16eeb03c515752b15969dd81bf369abb6a961a6f3cdb77db9: complete proof, real scalars, basis constant <= 114.
- `CHANGES-C.md` (last change 13:29 UTC), sha256 4414ecd81084c9d6afc7524e69aacafb3b90df193bb2a3748fc3e651440d1416: corrections of credits, complex scalars, Proposition D (Theorem B is not needed), optional constant 3+eps.
- `CONSTRUCTOR.md` (frozen, 10:51 UTC), sha256 a67894e60949a1fc3726c96c858baaa6d8e25504a93974bcdc23fb14dbe2d36f: Theorems A (no finite cotype; for the PCP this case is Girardi-Johnson 1995) and B (failure of the CPCP).
- Audits (not mine): `AUDIT.md`, `AUDIT-B.md`, `AUDIT-C.md`, `AUDIT-C2.md`, `AUDIT-D.md`.

## PCP version: PARTIAL-CLAIM (OPEN in general)

Audited:
- `PCP-PARTIAL.md` (frozen), sha256 f603d6e40432319d4962443010919016eb7bb7d8f4b6f0ec20e08237c2cf7be5: Theorem P (yes if X contains the spaces l_p^n(F) uniformly). `AUDIT-PCP.md`: VALID.
- `PCP-PARTIAL-2.md` (frozen), sha256 950f9df66a778b4fe178fcbf591572c10f616cebd6cd1adba82e4b9585dc9805: Lemma H, Theorem Q, Theorem Q'. `AUDIT-PCP-2.md`: VALID WITH MINOR FIXES (credits).
- `PCP-PARTIAL-3.md` (frozen), sha256 104e32dfe7cf5d3d3d9cdb9d795ee97a71eb5c7c41d0a5234baa1efc0e8d83e5: what a counterexample must look like. `AUDIT-PCP-3.md`: VALID WITH MINOR FIXES.

Not audited:
- `PCP-PARTIAL-3-v2.md`, sha256 e1f8afbd74d0bd7f3255a3fbb784ef39bec49739ff8da8a9ae0ccb18adb96954: corrected version of the file above (R1-R3, O1-O6), with the auditor's Theorem 4* and Proposition 10 (his part E) in place of the old Theorem 4 and as completion of Theorem 6. USE THIS VERSION.
- `PCP-PARTIAL-4.md`, sha256 d574bfecd8200e97fca91bca23562e99093fb59b4beef0e74d47dc9be230a55c: random samples of null families (Lemma S, Theorems S, S2), Proposition F (true, but its hypothesis is never satisfied).
- `PCP-PARTIAL-5.md`, sha256 1c248656471a105b818947beae28e31f507645865163704650b9642fa5b7ab55: Theorem U. There is no uniform constant for one step: for every K there are k, eta such that arbitrarily "null" finite families exist for which no k-null part lies, up to eta, in a space with basis constant <= K, even after adding l_1^N. NEEDS AN AUDIT MOST.
- `PCP-NOTES.md`: working notes, Steps 1-35, with the LIST OF EXCLUDED CANDIDATES after Step 16. Notes only, no claims.

## What is open, and where to continue

- The PCP version in general. I have no counterexample and no proof.
- The question (Q) of Step 20 (named as most useful in the earlier version of this note) is probably false (Step 26) and no longer the right question.
- Way 1 (towards a counterexample), in my opinion the better one: first question (U*) in `PCP-PARTIAL-5.md`, 6.5: one null family that is bad for all K at once, with a price eps(K) > 0 for corrections. A proof plan is in Step 34 of `PCP-NOTES.md` (main estimates checked in the head only, no claim). Then the candidate (NN7) there: a James-type tree of such families. Missing: (R1') rigidity against the whole space X, (R2') reduction of arbitrary bad sets, (R3') finite cotype and the CPCP of X.
- Way 2 (towards a positive answer): robust null families (jump lemma, Step 35) that lie in a space with a good basis; or, by the auditor's Proposition 10, for every countable ordinal alpha a subspace with a basis and Bossard-Lopez index >= alpha.

## Superseded files

`CONSTRUCTOR-2.md` (first sketch of the proof of Theorem C). `checks-C/` contains small numerical sanity checks; they prove nothing.
