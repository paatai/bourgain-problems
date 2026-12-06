# bb-singular: AUDIT RECORD (coordinator; updated as verdicts arrive)

Claim T1 (Bourgain-Brezis JEMS 2007 Open Problem 3): r(n) = max(n#n, n+1) for every n >= 2.

| Check | Agent | Object | Verdict | Date (PT) |
|---|---|---|---|---|
| Killer | bc-ba0978b2-45a4-517f-8740-458733a45b99 | STATUS sketch, certificates | all claims SURVIVE; r(10)=16 certified | 12-05 13:02 |
| Independent certifier | bc-0c889953-52aa-573d-a127-29684ad57fbd | own exact-arithmetic code (code/numerics/), written blind to other scripts | r(2..10) = 3,4,5,8,8,8,9,16,16 certified; (N) by 2-3 independent methods; byte-identical reruns | 12-05 14:01 |
| Hostile audit 1 | bc-11d52ea7-5b39-5f58-97df-4e1dba26913a | ALT.md (elementary proof) | VALID WITH FIXES (8 minor, no fatal/serious) | 12-05 13:31 |
| Blind reconstruction 1 | bc-0a7d892d-7449-56fa-b5e7-0c2d9f757768 | T1 from hypotheses only | VALID (own proof saved before reading ours); ALT and CONSTRUCTOR (main + Appendix) VALID | 12-05 13:24 |
| Hostile audit 2 | bc-b5a4fb76-352a-518f-8de4-3a9a6ecffac8 | CONSTRUCTOR.md (T1 minors proof, T2, T3, T4 citations) | T1, T1', App. A VALID; T2, T3, T4 VALID WITH FIXES (M1-M12, all minor) | 12-05 13:57 |
| Blind reconstruction 2 | bc-00685a5f-b00d-5edf-b311-8b25146e0792 | T2 (l*(n,m)) and T3 (OP4 partial answers) | VALID for T2 (all parts), O1, O2 over R, O3, O6; cited parts (O2 general fields + boundary classification; B(v) min(n,m) <= 9; B(vi)) UNSURE; gaps: written l*(4,6) check omits k=6; O3 corollary false for n=1 | 12-05 13:51 |

## Status
- T1: PROVED (hostile audit VALID WITH FIXES + blind reconstruction VALID). Three independent proofs exist
  (ALT.md smooth-point/perturbation; CONSTRUCTOR.md maximal-minors identity; CONSTRUCTOR.md Appendix A Bertini).
- T2 (l*(n,m) = max(n#m, m+1), first-order operators; l*(4,6) = 8; l*(n,m) = n#m for m < n) and T3 (O1; O2 over R
  incl. sharpness; O3 for odd n >= 3; O6): PROVED (audit 2 VALID WITH FIXES + blind 2 VALID).
- T4 (value table, Cor. 8.1-8.3): VALID WITH FIXES as CITED results (rows match Adem 1971 and Davis tables; original
  nonimmersion papers, Lam 1967/1968, Milgram not seen: mark as secondary/table-only). Exact (in-project) values:
  r(2..10) = 3,4,5,8,8,8,9,16,16 (certificates + Hopf-Stiefel).

## Fixes required in any write-up (from AUDITOR1.md)
M1 'k <= n+1 <= n^2' false when n#n > n+1 (logic fine). M2 cite Bott-Milnor (Bull. AMS 64 (1958)), Milnor (Ann. of
Math. 68 (1958)), Kervaire (PNAS 44 (1958)) or Adams (Ann. of Math. 72 (1960)) for n#n = n iff n in {1,2,4,8}, plus the
unitalization step. M3 r(9)=16 follows from Hurwitz-Radon (9#9 <= 16) + Hopf-Stiefel. M4 the 'common vector'
criterion (ALT Sec. 6.3) is Van Schaftingen JEMS 15 (2013) Prop. 6.2: cite, not new. M5 the dim = n+1 minors criterion
needs (N) (counterexample without it). M6-M8 script/wording issues.
From KILLER.md: write-ups must say 'first-order' for l*; Baum-Browder attribution (only non-immersion RP^10 in R^15).
Framing: T1 makes OP3 equivalent to computing n#n (unknown in general); r(2) = 3 already follows from BB's bounds.

## Fixes from AUDITOR2.md (main write-up)
M1 Remark 5.6: replace n=3 example by the verified n=7 example (R I + W_7 plus M = I + K', dim 9, not generated).
M2 l* must be a minimum over FIRST-ORDER operators ((Delta u, d_1^2 u) gives l*(3,1) <= 2 otherwise). M3 O3 for odd
n >= 3 (fails n = 1). M4 O2(iii) general fields: cite de Seguins Pazzis trivial-spectrum property. M5 rows n = 27, 29:
upper bounds 49, 51 (Dominguez-Lam 2021 Prop. 6.2). M6 mention Cassese Table 2 (n = 25: 40 vs Davis 39). M7 tag Lam
1968 facts CITED (secondary). M8 disclose table-only upper bounds for n >= 11 (Adem constructions unchecked; Milgram
n = 32 'left as exercise'). M9-M10 script asserts. M11 remove publisher names from references. M12 4 o 6 check.

## FINAL STATUS (13:58 PT): T1, T2, T3 PROVED; T4 cited table verified against sources (secondary where noted).
