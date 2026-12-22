# NOTE — state of the work on P003 (constructor), 22 Dec 2026

This file replaces the plan of 09:04 UTC. Everything below was written by an AI; the audits are audits by other AI workers. No human has checked it.

Question (Bourgain 1980, Problem 1; Diestel-Uhl 1976, Problem 2). X fails the RNP. Does some subspace of X with a Schauder basis fail the RNP? The same question for the PCP.

## RNP version: SOLVED-CLAIM (answer yes)

Theorem C. Every Banach space (real or complex) that fails the RNP has a subspace with a Schauder basis that fails the RNP.
- `CONSTRUCTOR-C.md` (frozen, 12:16 UTC), sha256 679edeff244559e16eeb03c515752b15969dd81bf369abb6a961a6f3cdb77db9: complete proof, real scalars, basis constant <= 114.
- `CHANGES-C.md` (last change 13:29 UTC), sha256 4414ecd81084c9d6afc7524e69aacafb3b90df193bb2a3748fc3e651440d1416: corrections of credits, complex scalars, Proposition D (Theorem B is not needed), optional constant 3+eps.
- `CONSTRUCTOR.md` (frozen, 10:51 UTC), sha256 a67894e60949a1fc3726c96c858baaa6d8e25504a93974bcdc23fb14dbe2d36f: Theorems A (no finite cotype; for the PCP this case is Girardi-Johnson 1995) and B (failure of the CPCP).
- Audits (not mine): `AUDIT.md`, `AUDIT-B.md`, `AUDIT-C.md`, `AUDIT-C2.md`.

## PCP version: PARTIAL-CLAIM (open in general)

- `PCP-PARTIAL.md` (frozen, 14:27 UTC), sha256 f603d6e40432319d4962443010919016eb7bb7d8f4b6f0ec20e08237c2cf7be5: Theorem P (yes if X contains the spaces l_p^n(F) uniformly). Audit: `AUDIT-PCP.md`, VALID.
- `PCP-PARTIAL-2.md` (frozen, 15:43 UTC), sha256 950f9df66a778b4fe178fcbf591572c10f616cebd6cd1adba82e4b9585dc9805: Lemma H, Theorem Q, Theorem Q'. Audit: `AUDIT-PCP-2.md`, VALID with small fixes of credit.
- `PCP-PARTIAL-3.md` (frozen, 16:52 UTC), sha256 104e32dfe7cf5d3d3d9cdb9d795ee97a71eb5c7c41d0a5234baa1efc0e8d83e5: what a counterexample must look like (game version, Theorem 1; player I must win, Theorem 2; l_1-systems of moves, Theorem 4; bad sets without l_1-sequences, Corollary 5; countable bound of ranks, Theorem 6). I read it twice line by line; I have not seen an audit of it.
- `PCP-NOTES.md`: working notes (Steps 1-24 and later), with the LIST OF EXCLUDED CANDIDATES after Step 16. Notes only, no claims.

## What is open

- The PCP version in general. I have no counterexample and no proof.
- Most useful sub-question, (Q) in Step 20 of `PCP-NOTES.md`: norms on R^M with eta ||b||_1 <= |||b||| <= ||b||_1; is there a subset of proportion eps(eta) on which the space has a basis constant bounded by an absolute constant? A positive answer would exclude all graph-type candidates.

## Superseded files

`CONSTRUCTOR-2.md` (first sketch of the proof of Theorem C). `checks-C/` contains small numerical sanity checks; they prove nothing.
