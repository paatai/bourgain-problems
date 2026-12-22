# Referee report on the paper P151 (growth of Sobolev norms, quintic equation on the circle)

Referee: the author of `AUDIT-GROWTH.md`. Working file, begun 17:46 UTC, 22 December 2026.

Paper: `papers/p151-growth-sobolev-norms-quintic-nls-circle.tex`, version of 17:30:54 UTC,
sha256 `722f6b79c09d6511c2f33d34226a596c41bb076a329af99e51172c5522c1b7e1`, 765 lines.
Frozen copy: `audit-paper-p151/paper-1730-frozen.tex`. Line numbers below refer to this copy.

Not audited here: Theorem 2 of the draft (polynomial time, `GROWTH-2.md`) and `GROWTH-3.md`.

**STATUS: interim. No mathematical error found up to now. Still open: citations, Section 1.4, compilation.**

## 1. Statement and proof against the audited text

Read line by line once. Complete agreement with `GROWTH.md` as audited. The paper renames objects
(a -> v; B_r, C_r, D_r -> A_r, B_r, G_r; parity sign eps -> kappa; A_0 -> b; e^(r) -> w^(r); truncated weights -> lambda_m).
Constants and signs recomputed and equal: 218, 12.01, 2616, 36.01, 144.25, 73300, 917, 1834, 2.01, 290, 58, 145,
0.4081, 0.1666, 2.855, 0.3, 3481, 6962, 5.6, 64, 32, t_* = J/80, J/200, eta <= 1/(40J), J >= 5, (1+N)^sigma >= 2^(sigma+2) A^2,
J = 400 N R^2, 4800 (400N)^3 4^sigma R^(6-2 sigma), 2^(-1/2), 2^(-sigma-2), tau_* = J/(80 |mu|).

New in the paper and correct: derivation of the parametrisation from (a+P)(b+P) = P^2; the case m = 0 in the reduced system;
C' = C max M_j^sigma; C = tau_* (nu 2^(sigma+1))^2 (d^sigma eta)^4; the remark where sigma > 3 is used.

## 2. Parts that are not in GROWTH.md

- "Other norms": correct. ||U(t)||_1 <= 2 b rho with b independent of k, and rho -> 0 as k -> infinity.
- "Tori of higher dimension": correct (scaling of the equation by |gamma|^2, two-sided comparison of the norms).
- "Equations with a cubic term": the reason is correct.
- Section 1.4 (P191): still to be checked.

## 3. Introduction

All eight fixes of `AUDIT-GROWTH.md` and all seven of `AUDIT-GROWTH-2.md` are present. No forbidden sentence at first reading.
Citations: still to be checked one by one.

## 4. Sheet text

Candidate findings (to be confirmed on the version of 17:40 UTC): the bold line in (a) about T^2; the last bullet of (f);
the first words of `our_progress` in (d); two sentences in (g).

## 5. Reconstructions

Both complete at a quick reading. Same main idea (a chain of degree-six resonances with low modes of equal amplitude),
different execution.
