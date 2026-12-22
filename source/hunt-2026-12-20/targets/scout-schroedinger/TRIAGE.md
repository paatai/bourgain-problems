# TRIAGE, pool "Schroedinger operators" (scout-schroedinger)

Written 22 December 2026, 07:55 UTC. Columns: (a) is the question precise? (b) famous or niche;
(c) chance of a short complete answer / of a clean partial answer; (d) idea in one line.

| Problem | (a) precise? | (b) type | (c) complete / partial | (d) idea |
|---|---|---|---|---|
| P412 FIKS (delocalisation created by interaction, almost Mathieu) | semi ("some regimes ... delocalised states") | niche, physics origin | 15% / **70%** | For theta_2 = theta_1 + 1/2 the doublon state (-1)^m delta_{nm} is an exact generalized eigenfunction with E = u; the functional sum_n (-1)^n psi(n,n) is conserved, so dynamical localisation fails near E = u for all u outside a countable set. Second stage: absolutely continuous spectrum for large u (announced as [BJK], never published). |
| P413 localisation at the excluded energies inside the non-interacting spectrum | yes, for a fixed notion of localisation | niche | 10% / **70%** | Same mechanism: the exclusion of a neighbourhood of E = U_j is necessary for *dynamical* localisation, also inside the non-interacting spectrum. |
| P411 decoupling for small U (quasi-periodic) | semi | niche | 3% / **60%** (negative side) | Same mechanism: on the line theta_2 = theta_1 + 1/2 an arbitrarily small contact interaction destroys dynamical localisation. |
| P185 skew shift: L > 0 and localisation for all couplings | yes | famous | 0% / **45%** | Negative side result: for generic irrational frequencies no lower bound for L(lambda, E=0) that depends on lambda only (so no Figotin-Pastur law ~ c lambda^2), via rational frequencies with odd denominator, Avila's quantised acceleration and Baire. |
| P192 is the spectrum of the skew-shift model an interval? | yes | famous-ish | 2% / 25% | Equivalent to the statement at rational frequencies (Hausdorff continuity); S(p/3), S(p/5) are intervals for all couplings; numerics for q <= 25 (q odd) and q <= 16 (all q) show no common gap. No quick counterexample. |
| P311 restricted spectral gap (Anderson-Bernoulli), without arithmetic | yes after choice of space | niche | 10% / 35% | L^2 gap from almost invariant vectors -> almost invariant measures |f|^2 dtheta. Need to see which gap (which exponent tau) the paper wants. |
| P263 uniform contraction (5.6) for small coupling | yes | niche | 5% / 15% | contraction in o(lambda^{-2}) steps; hard. |
| P284 continuity of the IDS in dimension d >= 4 | yes | niche (known in d <= 3) | 3% / 40% | separable potentials V_1(x') + V_2(x'') with one factor of dimension <= 3 (convolution); potentials periodic in all but <= 3 directions (Floquet). Easy classes, small value. |
| P258 Delta + lambda mu(n) | yes | niche on top of Chowla | 2% / 15% | generic boundary conditions give singular continuous spectrum (already in lit/X2.md); localisation out of reach. |
| P183 Lipschitz IDS for Anderson-Bernoulli at small coupling | yes | famous | 1% / 15% | threshold lambda_0 must depend on the Bernoulli parameter p (Halperin argument with p -> 1). |
| P147 sharp Hoelder exponent of the IDS | yes | famous | 1% / 10% | a potential on T^d may depend on one angle only: the known one-frequency counterexample (Ye-You, preprint) transfers. Trivial remark. |
| P156 | not precise | - | 1% / 5% | - |
| P308 polynomial lower bound for strip Lyapunov exponents (Bernoulli) | yes | known to experts | 2% / 10% | literature states Gaussian case; Bernoulli needs quantitative Goldsheid-Margulis. |
| P319 smoothness of the IDS | mostly settled (Han 2026, preprint) | - | - | only differentiability is left. |
| P322 anticoncentration for eigenvalues | semi | niche | 2% / 10% | - |
| P296, P334, P262 | background only | - | - | - |

**Choice.** (1) P412/P413/P411 by the doublon conservation law (one common theorem). (2) P185 generic frequencies at
zero energy. (3) P412 second stage: absolutely continuous spectrum near E = u for large u. (4) P311 or P284 classes.
