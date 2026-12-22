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
| P371 | strong-elton | Bourgain-Lewko Problem 10.5: Rademacher-l1 unit vectors partition into M(gamma) l1 pieces? | bc-0484b80f | PARTIAL-CLAIM (unaudited): L1 case proved, general C(K) open |
| P372 | rs-tensor | Rademacher-Sidon implies 2- or 3-fold tensor Sidon? | bc-69071bb6 | SOLVED-CLAIM (unaudited): RS => tensor^3-Sidon; RS does not imply tensor^2-Sidon |
| P010 | ti-l1-complemented | Translation-invariant L^1-isomorph in L^1(G) complemented? | bc-d9d39072 | PARTIAL-CLAIM (unaudited) |
| P273 | hsp-deterministic | Deterministic hidden shifted power algorithm faster than interpolation | bc-04a34bce | NOT ATTEMPTED (worker and relaunch blocked by content safeguards) |
| P246 | sphere-parallels | Do parallels of S^2 (other than the equator) lie on nodal sets of infinitely many eigenfunctions? | bc-3d59c45c | PARTIAL-CLAIM (unaudited): rational t0^2 and cone xi = 2 |
| P358 | coalitions-delta | Largest density with no influential (1/2 - delta)n coalition | bc-48ede5d7 | PARTIAL-CLAIM (unaudited): reduction to a Kahn-Kalai boosting statement |
| P028 | sign-converse | Converse of Bourgain's sign-sequence theorem (launched 19:23 PT) | bc-950b55cd | PARTIAL-CLAIM (unaudited): the sheet's Key Lemma KL is false (Theorem K) |
| P231 | uniform-l2-restriction-curves | Uniform L^2 restriction on T^2 for every C^2 curve (from literature batch L03) | constructor L03; audit bc-552f1a0d; blind bc-1b8d4f4b | AUDIT VALID + BLIND RECONSTRUCTED; disk decision with the owner |

## P010 (Bourgain 1981, Problem 5) -- transl-invariant L^1 isomorphs [bc-d9d39072]
Verdict PARTIAL-CLAIM (no counterexample). Output: targets/ti-l1-complemented/CONSTRUCTOR.md (Thms 1-9). Problem 5 answered YES for every non-quasi-Cohen Lambda (Thm1+Cor1.1, known in substance = Lefevre-Li Colloq.Math.89(2001) Thm2.1) and 9 explicit classes (radial/Cantor/F_q/product/random/Fourier-uniform/Paley/edge-criterion). Open part: quasi-Cohen but not Cohen sets outside these classes; a full positive answer follows from CONJECTURE (*) (L^1/L^1_Lambda contains l^n_inf uniformly). Stays OPEN. Auditor TODO: check Kwapien-Pelczynski 1980 overlap with Thm1/Prop2.1/Thms7-8.

## Final verdicts (recorded 21 Dec, 20:15 PT, after the window closed at 19:05 PT)
The reports below reached the coordinator only after the window closed (they were queued while the coordinator was
waiting for the owner's decision on P231). No audit or blind reconstruction was launched after the deadline.

### P231 -- uniform L^2 restriction on T^2 for every C^2 curve [CONSTRUCTOR L03, AUDIT bc-552f1a0d, BLIND bc-1b8d4f4b]
Theorem A: for a C^2 arc of length L and curvature at most K, the L^2 norm of every eigenfunction on the arc is at most
C(L,K) times its L^2 norm on T^2, for every eigenvalue. The reduction "restriction <= C M_n (...)" (M_n = largest number
of lattice points of the circle on an arc of length lambda^{3/4}) is proved unconditionally; M_n = O(1) is Radomskii's
Cor 1.2 (arXiv:2612.26799, unrefereed, resting on an AI Lean lemma; already the basis of the yellow P232, P315, P316).
Hostile audit: VALID WITH MINOR FIXES (fixes applied: Bourgain-Rudnick GAFA 2012 sec. 11 already has almost every
eigenvalue; conditionality stated; numerics corrected). Blind reconstruction: RECONSTRUCTED by a different route (no
stationary phase, covers C^{1,1} curves, constant 91). Both green gates passed. The disk (green, half, yellow or red)
was put to the owner on 20 Dec 21:35 PT; not applied pending the answer. Precedent found afterwards: P252 and P410 are
green with the same profile (our deduction + an unrefereed 2026 input checked by our audit).

### P372 -- Rademacher-Sidon versus tensor Sidon [bc-69071bb6]
SOLVED-CLAIM, unaudited (targets/rs-tensor/CONSTRUCTOR.md). Theorem 1 / Corollary 2: for uniformly bounded orthonormal
systems, RS implies tensor^3-Sidon, so RS <=> tensor^k-Sidon for every k >= 3 (Pisier had k >= 4). Theorem 5: an
explicit real orthonormal system with |psi| <= sqrt 2 that is RS but not tensor^2-Sidon (Walsh-based); this also
answers Pisier's Remark 2.8 (tensor^4 does not imply tensor^2) negatively. Constructor's own hostile re-read found no
error. NEEDS hostile audit + blind reconstruction before any disk change; disk stays red.

### P371 -- Bourgain-Lewko Problem 10.5 (StrongElton) [bc-0484b80f]
PARTIAL-CLAIM, unaudited (targets/strong-elton/CONSTRUCTOR.md). Proved: the L_1 case (RS_gamma unit vectors in L_1 split
into ceil(8/gamma^2) sets, each gamma^2/4-good; order gamma^-2 optimal); subspaces of L_1 / zonoid bodies; sign sets
of density delta (O(log 1/delta) shattered pieces, sharp); bodies of large volume; bounded-Lipschitz selections; an
exact reformulation of 10.5 by pattern density. Obstruction: the L_1/zonoid route cannot prove 10.5 (projective-plane
systems). General C(K) case open, no counterexample; nothing on 10.4 (P370). Disk stays red.

### P028 -- converse of Bourgain's sign-sequence theorem [bc-950b55cd]
PARTIAL-CLAIM, unaudited (targets/sign-converse/CONSTRUCTOR.md). Theorem K (checked by one read-only referee
subagent, not by the audit protocol): the Key Lemma KL recorded on the sheet as a conditional route is FALSE; the
largest sign-shattered subset of {-1,0,1}^D has order D log D (Hadamard rows plus random rows). Also: an independent,
sharper proof of Lewko's counting bound (Theorem 1); three equivalent reformulations of the converse (Theorem 3);
several routes shown closed (Propositions Z2, Z3). The converse itself is not decided. The half disk (Dec 5-11
reduction) is unchanged; the sheet's KL remark should be corrected once Theorem K is audited.

### P246 -- parallels of S^2 on nodal sets [bc-3d59c45c]
PARTIAL-CLAIM, unaudited (targets/sphere-parallels/CONSTRUCTOR.md). Theorem A: every parallel with t0^2 rational
(t0 != 0) lies on nodal sets of only finitely many eigenvalues (ineffective; prime-by-prime valuation argument).
Theorem E (computer-assisted): Z(1/3) = {(2,0),(5,2)}, so a harmonic polynomial divisible by x^2+y^2-2z^2 has degree 2
or 5. Literature: W. Xie, Zenodo 24433335 / 25076675 (unrefereed, suspected paper mill, no formal proof) claims the
full latitude question; our Theorems A and E independently confirm its rational-square case and its cone result, but
its key Proposition 5.4 (j >= 2) is unchecked. Not applied. Disk unchanged.

### P358, P010 -- see LOG.md (20 Dec); both PARTIAL-CLAIM, unaudited, disks unchanged.
### P273 -- not attempted (both workers blocked by content safeguards); literature batch L06 has it open.
