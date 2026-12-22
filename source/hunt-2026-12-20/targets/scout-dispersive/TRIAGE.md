# TRIAGE, scout-dispersive (22 December 2026, written 07:45 UTC)

Read for each problem: `problems/pNNN-*/problem.tex`, the entry in `lit/X2.md`, the helper notes `lit/refs/X2/notes/{b06,b07,c5,c6,c7}.md`
where they mention the problem, and the source when the wording matters (PMIHES S88 1998 completely, RMS 2004 Section 3).

(a) precise as stated? (b) famous or niche? (c) chance of a short complete answer / of a clean partial answer; (d) idea in one line.

| P | (a) precise? | (b) famous? | (c) complete / partial | (d) idea |
|---|---|---|---|---|
| P122 | no ("is exponential growth true?" depends on the equation) | famous (growth of Sobolev norms) | 3 % / 10 % | refereed examples of exponential growth exist for other equations (Xu 2014, Thirouin 2019); for NLS nothing short |
| P133 | yes | famous (mass quantization) | 1 % / 3 % | nothing beyond Merle-Raphael near the ground-state mass |
| P136 | yes in Kuksin's form (Problem 7.5) | known | 2 % / 5 % | question "is convexity needed" is not a short one: Bambusi-Gerard 2024 is the state of the art |
| P138 | no (needs a clause "non-trivial") | well known | 5 % / 15 % | trivial through one-dimensional invariant subspaces; helper b07 (B) already has a sketch by damping |
| P139 | yes, only 3D cubic NLS dynamics left | famous | 1 % / 2 % | none |
| P141 | "we believe the present work will produce examples": yes, once "NLS of type (3.9)" is fixed | niche | 25 % / 60 % | (3.9) with V^(n) != 0 chosen inductively: finite-dimensional KAM on the first N modes, next mode coupled so weakly that most tori survive; solvable coupling G(int \|u*V\|^2) as a base case |
| P151 | yes | famous (unbounded orbits, cubic NLS) | 1 % / 2 % | none |
| P152 | partly | famous | 1 % / 3 % | none |
| P164 | no | famous (McKean-Vaninsky) | 2 % / 5 % | none beyond P141 (a non-ergodic example) |
| P165 | yes, mostly answered | known | 3 % / 5 % | none |
| P189 | no | famous (nonlinear localization) | 1 % / 40 % | all-time localization at the initial site for strong nonlinearity from energy + mass conservation (self-trapping); likely folklore |
| P190 | "has not been explored": yes as a task | niche | 10 % / 45 % | two-phase waves with independent wave vectors translate rigidly in 2D, so persistence is a relative-equilibrium problem; for suitable speeds the linear operator has no small divisors at all |
| P191 | "most" versus "all" data, optimality | niche | 10 % / 40 % | Grebert-Thomann beating for quintic NLS on T: "all data" is false for the parameter-free equation |
| P218 | yes | known | 3 % / 10 % | none short; full-dimensional tori for random DNLS need a real KAM |
| P301 | yes, n >= 4 open | known | 5 % / 55 % | decoupling (Bourgain-Demeter) at q = 2(n+2)/n with loss N^eps: potentials with any positive smoothness are admissible perturbations of trigonometric polynomials in the quadratic form norm |
| P302 | yes; p < d/2 done by Kerdelhue, p >= d/2 on T^d open | niche | 20 % / 70 % | scaling V(mx) keeps the L^p norm and turns the propagator difference into exp(-it P_E W P_E) - 1; at p = d/2 this needs only unbounded L^{2d/(d-2)} eigenfunction ratios, true for d = 3, 4 |
| P112 | yes | famous (restriction to curves/surfaces) | 1 % / 5 % | none |
| P113 | yes | famous | 1 % / 5 % | none |
| P233 | yes, d >= 4 | famous (L^p of toral eigenfunctions) | 1 % / 3 % | none |
| P304 | yes | niche, hard | 3 % / 10 % | helper c7: spectral gap condition o(log 1/max) is enough; nothing complete |
| P306 | no (which manifolds, which eigenfunctions) | niche | 25 % / 65 % | deterministic sums of zonal harmonics with explicit poles on S^2 follow the random wave model: phases (l+1/2) d(x,y_j) equidistribute |
| P307 | constants | niche | 3 % / 5 % | explicit constants: excluded by the rules |
| P318 | constants / true value | niche | 2 % / 5 % | rigorous 0.2251 exists; below it is constant chasing |
| P168 | "characterize" | niche | 5 % / 10 % | BMO line of the sheet is wrong (Janson); nothing short |
| P178 | yes | niche | 5 % / 40 % | weighted version of Sandier 2001 for nice data (helper c6), needs writing and audit |
| P181 | yes | niche | 5 % / 45 % | OP 4 for nice data with any number of singular points from Sandier 2001, Theorems 0.4 and 0.5 (helper c6) |

Order of attack: P302 (scaling idea), P306 (zonal sums), P301 (decoupling), then P190 or P141; P189 and P191 as short additions; P181/P178 only
as a fallback, because the deduction already exists in helper c6.
