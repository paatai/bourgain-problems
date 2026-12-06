# monotone-pnt: AUDIT RECORD (coordinator; updated as verdicts arrive)

Claim (Theorem A, CONDITIONAL on Bourgain's Proposition 2 [J. Anal. Math. 124 (2014); arXiv:1211.6760 (2.4)]):
for every monotone f supported on odd numbers in [0, 2^n), with mean mu over the full cube,
sum_{0<x<2^n} Lambda(x) f(x) = 2^{n+1} mu + o(2^n) uniformly in f (answering, modulo Prop. 2, the open problem on
p. 298 of the journal version). Theorem A' (unconditional reduction to low-level Walsh mass of Lambda).

| Check | Agent | Object | Verdict | Date (PT) |
|---|---|---|---|---|
| Killer | bc-b29c309d-ef7b-5771-8622-c7eabd5de07a | all load-bearing steps; adversarial numerics to n = 25 | all SURVIVE (conditional on Prop. 2) | 12-05 13:03 |
| Hostile audit 1 | bc-efbff80f-83d1-5d94-9e15-6591e4e731a6 | CONSTRUCTOR.md + ALT.md | Theorem A' VALID; Theorem A VALID as 'Prop. 2 => A'; 8 minor issues | 12-05 13:39 |
| Blind reconstruction 1 | bc-73dfb0c6-077c-57c1-926d-9d3bd3c89f9d | claim under (P2) from Bourgain's paper only | VALID; independent random-restriction proof with error O(2^n n^{-1/14}(log n)^3) using only P2 + PNT; CONSTRUCTOR and ALT VALID | 12-05 13:22 |
| Hostile audit 2 | bc-0eb54576-50eb-5ab5-b42f-123709aeffe8 | random-restriction proof in BLIND1.md (primary proof) | VALID (explicit constant 6; 7 minor/wording issues; effectivity inherits Prop. 2's threshold) | 12-05 13:51 |

## Status
- Theorem A (conditional on Prop. 2): PROVED as a conditional (audit 1 VALID + blind VALID). It is exactly as
  conditional as Bourgain's own Theorem 1 (same Proposition, same normalization), and needs only a weak polynomial
  form of Prop. 2 at one level. Prop. 2 itself has only a sketch in print (journal pages 299-307 not accessible to us).
- Unconditional content: Theorem A' (shadow route) and the decorrelation inequality of the random-restriction proof
  (|E[GF] - E G E F| <= (1/2) E G ((1+delta^2)^{n-1} - 1)^{1/2} + (1/2)(sum_{T != {}} (1-delta)^{|T|} hat G(T)^2)^{1/2}
  for G >= 0 and monotone F with values in [0,1]) -- VALID (audit 2; reconstructed blind).
- Extensions (ALT.md: unate functions; k alternations; circuits with t NOT gates) VALID (conditional) per audit 1;
  not blind-reconstructed: present as remarks/corollaries with proofs, or omit.

## Fixes required in any write-up (AUDITOR1.md)
C-1 mu^{1/4} chain needs mu <= 1/4 (use I <= sqrt n directly). C-2 one version of the weak hypothesis. C-3 constant
C+1 at threshold. C-4 cite the uniform prime-pair sieve properly: Halberstam-Richert Thm 3.11; Iwaniec-Kowalski
Thm 6.7 (as restated by Banks-Shparlinski Lemma 2.2); Ramachandra-Sankaranarayanan-Srinivas (Acta Arith. 1996)
Lemma 2.5; Bombieri-Davenport (1966). C-5 p_{k+1} <= (k+1)^2 false at k = 0. C-6 constant naming. C-7 threshold
(log n)^{4/3}. A-1 Corollary A3 needs Corollary A2's refined error.
Also: Bourgain's arXiv (3.9) should read (n+1)/2; his per-pair bound (3.4) is not uniform (only its average holds).

## Fixes from AUDITOR2.md (random-restriction proof)
(1) '<= delta sqrt n' needs delta^2 (n-1) <= 1. (2) 'monotone F with values in [0,1]'. (3) only C absolute; n_1 inherits
Prop. 2's (possibly ineffective) threshold; asymptotic regime astronomically large (beats trivial from ~e^258).
(4) robust to log base in Prop. 2 and to the weaker n^{4/7-eps} form. (5) keep the Prop. 2 caveat. (6) adversarial
numerics: 'prime layer' monotone f has ratio 1.28 at n = 22 (finite-size effect). (7) O(.) for n >= n_1.
Unaudited side remark (AUDITOR2, KILLER): under PNT alone the error cannot be o(2^n / sqrt(n log n)) -> exponent
theta in [1/14, 1/2] under Prop. 2. Present only as a remark if at all.

## FINAL STATUS (13:52 PT): Theorem A (conditional on Prop. 2) PROVED with the random-restriction proof
(error 6 * 2^n n^{-1/14}(log n)^3) and, independently, the shadow proof (error C 2^n sqrt(I) n^{-2/7} log n).

## Paper (paper/monotone_pnt/monotone_pnt.pdf, 13 pp) -- FINAL 15:27 PT
- Paper audit (bc-cc102f74-889c-5fea-af48-4448ac587d82): VALID WITH FIXES (R1-R4 applied); re-audit of revised version
  VALID; R5 (product hint at i = 1) applied by coordinator; recompiled cleanly.
- New Proposition 6.2 (elementary error floor: one of two explicit monotone sets has error >= C(n-1,k-1) - pi*(2^n)
  >= (1+o(1)) 2^n/sqrt(2 pi n); > 2^n/(10 sqrt n) for n >= 250): hostile re-audit VALID + independent blind
  reconstruction (BLIND_FLOOR.md Route A, derived before it entered the paper) VALID => PROVED.
