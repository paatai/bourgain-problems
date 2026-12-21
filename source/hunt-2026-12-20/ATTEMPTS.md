# Solution attempts, hunt of 20-21 December 2026

Protocols: ATTACK_PROTOCOL.md (constructors), AUDIT_PROTOCOL.md (hostile audit),
BLIND_PROTOCOL.md (blind reconstruction). Work files: targets/<slug>/.
Green requires: audit VALID (or VALID WITH MINOR FIXES, fixes applied) and blind RECONSTRUCTED.

## Why these targets
Chosen on 20 December, 19:30-20:10 PT, from the 255 non-green sheets: questions with a
yes/no or structural answer where a counterexample or a clean new case looks reachable in a
day, avoiding constant-only questions and the targets that failed in the Dec 5-11 hunt
(P020, P127, P145 third round, P243, P275 O(log p), P295, P296 nu = 3).

| Target | Slug | Question | Worker | Status |
|---|---|---|---|---|
| P371 | strong-elton | Bourgain-Lewko Problem 10.5: Rademacher-l1 unit vectors partition into M(gamma) l1 pieces? | bc-0484b80f | running |
| P372 | rs-tensor | Rademacher-Sidon implies 2- or 3-fold tensor Sidon? | bc-69071bb6 | running |
| P010 | ti-l1-complemented | Translation-invariant L^1-isomorph in L^1(G) complemented? | bc-d9d39072 | running |
| P273 | hsp-deterministic | Deterministic hidden shifted power algorithm faster than interpolation | bc-04a34bce | running |
| P246 | sphere-parallels | Do parallels of S^2 (other than the equator) lie on nodal sets of infinitely many eigenfunctions? | bc-3d59c45c | running |
| P358 | coalitions-delta | Largest density with no influential (1/2 - delta)n coalition | bc-48ede5d7 | running |

## P010 (Bourgain 1981, Problem 5) -- transl-invariant L^1 isomorphs [bc-d9d39072]
Verdict PARTIAL-CLAIM (no counterexample). Output: targets/ti-l1-complemented/CONSTRUCTOR.md (Thms 1-9). Problem 5 answered YES for every non-quasi-Cohen Lambda (Thm1+Cor1.1, known in substance = Lefevre-Li Colloq.Math.89(2001) Thm2.1) and 9 explicit classes (radial/Cantor/F_q/product/random/Fourier-uniform/Paley/edge-criterion). Open part: quasi-Cohen but not Cohen sets outside these classes; a full positive answer follows from CONJECTURE (*) (L^1/L^1_Lambda contains l^n_inf uniformly). Stays OPEN. Auditor TODO: check Kwapien-Pelczynski 1980 overlap with Thm1/Prop2.1/Thms7-8.
