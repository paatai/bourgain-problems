# Hostile audit: P334, model (1.2), Theorem 3 and Corollary 4

Auditor: an AI worker (hostile referee) that had no part in finding the proof. 22 December 2026. No human has checked this report.

Object: `P334_TORAL_THEOREM.tex`, sha256 `49d8a4f09fc5b14624084d8e0d4926ce24f4b8fc722ef06643cfbdb2333f6353`, and the pdf (19 pages,
sha256 `7a188626798b5ee7de54d983bdd2a67d09d17423a4568a7fb33cfc857cd3e31f`). I audited copies in `audit/`. The pdf is what the tex gives (I compiled
it; the text is identical, no undefined references).

Order of work: statement and proof first, own verdict in `audit/own-verdict-before-comparison.md` (12:20 UTC), then own programs and numerics,
and only at 13:12 UTC the scripts of the author. Log: `audit/LOG.md`.

**Result: I found no error and no gap in the theorem, the corollary or their proofs. Verdict: (a), (b), (c), (d) and Corollary 4 are VALID. Two sentences of the introduction (Sections 1.3 and 1.4) are
wrong as written; nothing uses them. The text needs minor fixes (Section 9).**

## 1. Claim as stated

A in SL_2(Z) hyperbolic, eigenvalues mu, 1/mu with |mu| > 1, sigma = sign of mu, eigenvectors v^u, v^s. f a non-constant real trigonometric
polynomial on T^2 with coefficients c_k. k_u, k_s = the frequencies of f with the largest k.v^u and k.v^s. L_lambda(E) = Lyapunov exponent for
V_x(j) = lambda f(A^j x).

- (a) L_lambda(E) > 0 for every real E and every real lambda except 0 and +-1/|c_{k_u}|.
- (b) If L_lambda(E) = 0 with lambda != 0, then |lambda c_{k_u}| = |lambda c_{k_s}| = 1, |k_u.v^s| <= |mu|^{-1} k_s.v^s, |k_s.v^u| <= |mu|^{-1} k_u.v^u,
  and k_s - k_u or k_s + k_u is in Z^2(A - sigma I). If tr A > 0, then also lambda c_{k_u} = lambda c_{k_s} in {1,-1} and 2k_u in Z^2(A - I).
- (c) For lambda != 0: L_lambda(E) = 0 if and only if U(Ax) + U(A^{-1}x) = eps (E - lambda f(x)) U(x) has a solution with eps = +-1 and a real
  exponential polynomial U != 0 with rational frequencies. For given f, lambda there are finitely many such E, and linear algebra finds them.
- (d) If Lambda_0 is closed in R, 0 not in Lambda_0, and L_lambda(E) > 0 for all lambda in Lambda_0 and all E, then the infimum of L over
  Lambda_0 x R is positive.
- Corollary 4: if |c_{k_u}| != |c_{k_s}|, or one of the inequalities or the lattice condition in (b) fails, then L > 0 for all lambda != 0 and all E,
  uniformly for |lambda| >= lambda_1. Cases: (i) k_s = +-k_u, for example cos 2 pi x_1 and the cat map; (ii) generic coefficients;
  (iii) f fixed and A^n with n >= n_0(f,A).

## 2. Does it answer the question of the sheet?

| Sheet p334 (quotation from Bourgain and Bourgain-Chang) | Theorem 3 |
|---|---|
| "For small coupling lambda != 0, positivity of the Lyapunov exponents was established in [C-S] ..." "if we assume for instance f a non-constant trigonometric polynomial and \|lambda\| > lambda_f, M. Herman subharmonicity technique applies ..." "These seemed to be the only available strategies, which do not cover intermediate ranges of lambda" | f a non-constant real trigonometric polynomial, model (1.2), every lambda except 0 and +-1/\|c_{k_u}\|, every E. No perturbative or numerical input. |
| Question: "Positive Lyapunov exponents at intermediate coupling for weakly expanding deterministic potentials" | Any hyperbolic A in SL_2(Z), so also the cat map. No condition that A is strongly expanding. |

**Yes, for model (1.2) and trigonometric polynomials**, the class of functions that the source names. It answers the question "at which couplings and
for which f does positivity at every energy fail" up to a finite computation for each f at two couplings. It also answers what our paper (Section 1.5) and
the sheet ("the functions f and couplings lambda of the second model that have exceptional energies") call open, in this sense: the couplings are
determined; for f there is a finite test, not a list.

What it does not answer: explicit lower bounds (part (d) is by compactness); functions f that are not trigonometric polynomials (for these the statement is
false in general, Bjerkloev's formula); the numerical criterion at a scale N_0 that the source proposes in its Section 6; Anderson localization; tori of
higher dimension. Model (1.1) is a different theorem (Theorem 1 of our paper), which I did not audit here.

## 3. Step-by-step check

I read the complete proof five times (12:12-12:18, 12:28-12:30, 13:30-13:36, 15:13-15:18, 15:22-15:28; the last three times with Appendix A and with every formula derived again), Sections 4 and 6-9 once more
(13:15-13:20) and Section 9 once more (14:23). The last three readings gave no new remark on the proof. In the last one I also compared the sentences outside of the proofs (quotations, attributions, the identity
after Theorem 3, Section 10, items (1)-(5)) with their sources. Line numbers are those of the tex.

| No. | Place | What I checked | Mark |
|---|---|---|---|
| 1 | Section 2, lines 114-152 | kA.v^u = mu k.v^u; J S^{-1} J = S and formula (2.5); density of g_*theta at g.v is \|g v\|^2, so (2.4); k.v^u != 0 for rational k != 0; under time reversal \|a_u\| and \|a_s\| exchange their roles; identity theorem on sets of positive measure | OK |
| 2 | Lemma 5 (Herman), 154-160 | the entry P has one top frequency, coefficient \|a_u\|^n; p(t) - 2 pi t kappa.v^u is convex with a finite limit at +infinity, so non-increasing. Also for mu < 0 | OK |
| 3 | Lemma 6 (large deviations), 164-185 | averaging over the N residues gives the sum of phi, not N times it; majorant P; split into q residue classes and I harmonics; with \|mu\|^q >= 3 the last non-zero term is larger than the sum of the others, so no resonance and the Riesz product has integral 1; e^y <= (1+y) e^{y^2} for \|y\| <= 1/2 is true; union over qI pairs | OK |
| 4 | Lemma 7 (holonomies), 187-206 | H_{n+1} = H_n (I + B_n), norm of B_n <= C \|mu\|^{-n/2} for n >= N(x); for complex r the orbit stays in a strip; N(x) has an exponential tail, so N and log norm of H are integrable; relation (3.1); X^s is saturated | OK |
| 5 | Prop. 8, Step 1 | fibre measures of F^j_*(Leb x theta) are (M_{-j}(x)^{-1})_*theta; weak* limits in the dual of L^1(T^2; C(P^1)); limit is F-invariant | OK |
| 6 | Step 2 | G_j(x + s v^u) G_j(x)^{-1} tends to H^u_x(s) for a.e. x; the error is bounded by sup_v \|Phi(x, g_j v) - Phi(x, g v)\|, so dominated convergence applies although the measures are only weak* convergent | OK |
| 7 | Direction | Invariance along v^u is the automatic one (the measures come from the past). It needs L = 0 only for the existence of H^u. Invariance along v^s needs L = 0 through the entropy. This is the standard direction | OK |
| 8 | Step 3 | J is contained in AJ, so A xi(x) is contained in xi(Ax) and A^{-1}B in B; the conditional expectations are means over segments of length <= C \|mu\|^{-n}; martingale convergence (4.2) | OK |
| 9 | Step 4 | S^(x) = H_{Ap(x),p(Ax)} S(p(x)) depends on the segment only; formula (4.3) is the tower property for A^{-1}B in B | OK |
| 10 | Step 5 | I_0 <= 2 int log norm of H^; compensation identity D(beta\|theta) = D(beta\|beta-bar) + D(beta-bar\|theta) (no integrability problem, t log t >= -1/e); I_{j+1} <= I_j + 2 int log norm of S^ < infinity by induction; telescoping gives at most 6 int log norm of H^ + 2 int log norm of M_n = o(n); both measures in E(m') are affine and continuous in m' for the convergence of Step 1, so E is convex and lower semicontinuous | OK |
| 11 | Step 6 | E[m^\|A^n B] = nu for all n, so m^ = nu; extension from the segments to the leaf by Borel-Cantelli with d(A^n x) >= n^{-2} against \|mu\|^{-n} | OK |
| 12 | Lemma 9, 297-321 | I read the arXiv version v2 of Jarnicki-Pflug 2003 completely and compared Theorem 1.3 with the journal version: Theorem 1.3 with N = 2, M empty, discrete fibres. Its hypothesis (*) (the sets of points with non-pluripolar fibre are pluripolar) holds because these sets are empty; then the extension equals phi on all of X \ Sigma. The number and the text agree in the arXiv version v2 and in the journal version. Remark 2.1(d) (not thin implies locally regular) is quoted correctly. (Jarnicki-Pflug report a gap in the original proof of Sakai 1957. The object only names Sakai and does not use him.) Density points are not thin: the estimate -C min(1, rho^2/\|w\|^2) is right. omega = 0 by Liouville. Lusin-Souslin, continuity on the closed cross, gluing over n: correct | OK |
| 13 | Prop. 10, Step 1 | choice of psi_0 by Fubini. The joint measurability is not mentioned; it is easy (fix F2) | OK, one line missing |
| 14 | Step 2 | reality on R^2 gives real phi_k and signs eps_k, so the cocycle is additive without a Chern class; g_0(x+k) - g_0(x) = phi_k(x) is right; the dbar equation is solved on (C\{0})^2, a Stein manifold | OK |
| 15 | Step 3 | rho(S) is invertible over the entire functions, so both sides are reduced lifts; h^2 = e(kappa.x) e^{g_2}; the mean of log\|h\| is affine in y; iteration along both axes and convexity give P(y) <= C(1+\|y\|) | OK |
| 16 | Step 4 | convexity and monotone convergence give (6.6) for a.e. x_2; Jensen bounds the number of zeros of l_b modulo 1 by C(x_2)/pi for every b; Picard excludes essential singularities at 0 and infinity | OK |
| 17 | Step 5 | determinants vanish on a set of positive measure, so identically; the interpolation with 2D+1 points gives gamma = -p/p' in C(q_1,q_2) | OK |
| 18 | Prop. 11, equation (7.2) | elimination; l_1 = (kappa_1 + kappa_2 A)(A^2 - I)^{-1}, l_2 = l_1 A - kappa_2; t^2 = c_1/c_2, c = c_2 t = c_1/t; the case w_1 + w_2 = 0 gives -c. All exponential factors cancel | OK |
| 19 | (i), (ii) | mu > 0: M_+ <= 0 is impossible; mu < 0: M_- < 0 < M_+, and the top term comes from kappa_- A. The product of the two coefficient equations gives c^2 = 1/\|a_u\|^2 > 0. A, c replaced by A^{-1}, 1/c gives the statement on a_s | OK |
| 20 | (iii), (iv) | recurrence of \|W(A^n x)\| >= delta and Oseledets; kappa_0' = -k_s - k_s(sigma A - I)^{-1}; the coset argument for mu > 0 gives 2k_u in Z^2(A - I) | OK |
| 21 | Section 8.1 | the three cases are exhaustive and exclusive; equivariance of the barycenter; "depends measurably on nu" has no reason (fix F1) | OK, one line missing |
| 22 | Section 8.2 | formula (8.1); alpha = 0 forces beta = gamma = 0; the affine map k -> kA - 2 kappa permutes the frequencies of the discriminant and a power of it has one fixed point, so the discriminant is a monomial and has a square root in half-integer frequencies; if A exchanges the two roots, (R_+, R_-) satisfies (7.1); (b) follows with (1 - 1/\|mu\|)/(\|mu\| - 1) = 1/\|mu\|; index = \|2 - \|tr A\|\| | OK |
| 23 | Section 8.3 | the part of U with frequencies in Gamma is real and non-zero; at most 2\|Gamma_0\| energies; the converse uses only Prop. 11(iii) | OK |
| 24 | Lemma 13 | three omitted points with uniform distances, Montel, finite area excludes essential singularities; lower semicontinuity of the area | OK |
| 25 | Lemma 14 | pi_j(b) <= \|mu\|^{-1} pi_{j-1}(b) + 2C_1(1+\|b\|) with one constant for the whole bounded set, so C_R does not depend on a, although L(a) may be arbitrarily small. Measurability of the area is not mentioned (fix F2) | OK |
| 26 | Prop. 15, reduction and Step 1 | at most one t > 0 with L(t a_n) = 0; upper semicontinuity; the limit measure has weights 1/2, 1/2; Leb(B_n) -> 1/2 | OK |
| 27 | Step 2 | 3/10 - 1/20 = 1/4; limsup sets; the limit map agrees with E^s on a set of s of measure >= R/2 and with E^u nowhere (up to countably many s); the sets Y'_R decrease, their measurability is not mentioned (fix F2); ergodicity of the flow | OK |
| 28 | Step 3 | R = 0 and R = infinity are excluded; W(x) spans E^s, so \|c\| = e^{L_0}, \|a_s\| = e^{L_0}, \|a_u\| = e^{-L_0}; time reversal gives the opposite; contradiction | OK |
| 29 | Proof of (d) | large \|lambda\| by Lemma 5, large \|E\| by the cone \|v_1\| >= \|v_2\| | OK |
| 30 | Corollary 4 | (i) \|k_u.v^s\| = w_s > w_s/\|mu\|; (ii) the exceptional set is closed and null; (iii) k_u.v^s != 0 and A^n has the same eigenvectors | OK |
| 31 | Section 10, items (1)-(5) | recomputed by hand; all correct | OK |
| 32 | Appendix A | bi-orthogonal expansion with the bound (A.1); Lipschitz radius and recurrence; union of polydiscs with corners on \|s\|\|r\| = delta_0^2, logarithmic convexity; tube theorem. This is a second, independent proof of Step 1 of Prop. 10, so the theorem does not depend on Lemma 9 | OK |
| 33 | Introduction, Section 1.3, line 107 | "these are the end of the range of Herman's method" is false if \|c_{k_s}\| > \|c_{k_u}\| (fix F3). No theorem and no proof uses it | ERROR in the text only |
| 34 | Introduction, Section 1.4, line 112 | "an equation of the form (1.2) with a constant c in place of eps" is not the equation that is proved and used, which is (7.2) (fix F6). I had missed this; it was found by another reader | ERROR in the text only |

Not verified at the source: Douady-Earle 1986 (I read the statement in the arXiv source of Avila-Damanik-Zhang; for the journal version I checked only that its number is Prop. 4.10), and the
textbook theorems on envelopes (Bochner, extension of meromorphic functions to envelopes of holomorphy).

## 4. Attacks tried

1. **Holonomy directions exchanged** (the usual error in this type of argument): not the case, see 7.
2. **Entropy step**: infinite I_j, wrong sign in the telescoping sum, E not lower semicontinuous because S^ and H^ are only measurable: none of these. The
   test functions are in L^1(T^2; C(P^1)), and measurable dependence on x is allowed there.
3. **Hidden topological obstruction** in the lift (a line bundle on (C\{0})^2 can be non-trivial): excluded by reality of the section, not by assumption.
4. **mu < 0**: signs, k_+ from kappa_- A, sigma in kappa_0, lattice A + I. Checked by hand and by computation (T1 and the enumeration for -A are exact, T5 is floating point).
5. **Two exchanged sections** (period 2 behaviour that is invisible for A but not for A^2): covered by R_1 != R_2 in (7.1).
6. **Solutions outside of the box or of the cosets of (c)**: floating-point search with larger boxes and more cosets, none found (T3, T4).
7. **(a) far from Herman's range**: small coupling with vanishing spectral density, and potentials for which L is of a very high order (S5, S6, S7 below).
8. **(d)**: loss of holomorphy or of area in the limit (bubbles), constants that depend on L(a_n): no, see 24-27.
9. **A zero that a grid does not see**: narrow cusps of the type 1/log, and a direct minimization of L over all coefficients: no zero outside of (b), (c) (S8-S10).
10. **Known facts**: Herman's bound, discreteness of the zero set (Avila-Damanik-Zhang), Bjerkloev's functions, Theorem 2 of our paper: no contradiction.

## 5. My numerics

All programs are my own and are in `audit/`. `crit.py` is exact (comparisons in Q(sqrt D), linear algebra over Q); `critf.py` is a second, floating point
implementation with complex coefficients; `lyap.c` uses exact orbits modulo the prime 2^62 - 57. None of this is part of the proof.

**Corollary 4 (i), cat map, 2 cos(2 pi x_1) (|lambda c| = 1, the end of Herman's range).** L = 0.2268, 0.2066, 0.2219, 0.2309, 0.2826, 0.3951, 0.4426, 0.6841, 1.2153 at
E = 0, 0.25, 0.5, 0.75, 1, 1.5, 2, 3, 4 (errors about 0.0002; `cos_table.py`). Minimum over all E of L for lambda cos 2 pi x_1: 0.0145, 0.0547, 0.1090, 0.2062, 0.3378 for
lambda = 0.5, 1, 1.5, 2, 2.5. No sign of a zero.

**Random potentials with |lambda c_{k_u}| = |lambda c_{k_s}| = 1 that satisfy all conditions in (b)** (`randtest.py`, 9 matrices, 3 of them with negative trace; the other
coefficients are random rationals):

| | number | minimum of L over E |
|---|---|---|
| (c) predicts no zero | 54 | between 0.2696 and 1.04 |
| (c) predicts a zero | 19 | at most 0.000016 at the predicted energy; the minimum over the grid is there |

(The order asked for 5 and 5.) The value 0.00001 is the finite-length effect of a bounded product (about log N / N).

**Algebra of (c)** (`test_algebra2.py`, `enum_small.py`; T1, one side of T2 and the enumeration are exact, T3-T5 are floating point):

- T1: 360 potentials of Theorem 2 of our paper (180 with negative trace) satisfy (b); (c) finds E = 0 for 60 of 60.
- T2: exact against floating point, 3000 potentials, 94 with a zero, no difference.
- T3: 1778 random potentials that violate (b): equation (1.2) has no solution. The search was not restricted to the cosets +-kappa_0 + Z^2 of (c): all cosets in (1/2)Z^2, (1/3)Z^2, Z^2(A-I)^{-1}, Z^2(A+I)^{-1}
  were allowed, and the box was taken twice as large when this gave at most 400 (second round: 160) frequencies.
- T4: 35 potentials of Theorem 2 of our paper: a box larger by the factor 3/2 and the additional cosets of T3 give no further energies.
- T5: 96 translates with negative trace: the zero stays, and the extreme coefficients have modulus 1 but are in general not real. (For even f the operators for A and -A are the same, so only
  tests with non-real coefficients say something new about negative trace: T5, S8, S9.)
- All potentials with at most four cosines, coefficients +-1, |k_i| <= 3, cat map: 187360 potentials, 35064 satisfy (b), exactly 8 have a zero.
  For -A: 70128 satisfy (b), twice as many, because (b) has the condition lambda c_{k_u} = lambda c_{k_s} only for tr A > 0. Exactly the same 8 have a zero, as it must be for even f.

**Attacks on (a), (b) where no zero is allowed** (`randtest2.py`, `small_coupling.py`, `elliptic_trunc.py`, `bjerkloev_trunc.py`):

- S1: the eight sign patterns of v = 2[cos x_1 + cos x_2 + cos(2x_1+x_2) + cos(3x_1+2x_2)]: a zero only for the known pattern; the others have minimum >= 0.363.
- S2: |c_{k_u}| != |c_{k_s}|: minimum >= 0.158 (moduli 1 and 0.9).
- S3: 36 potentials with coefficients +-1 that violate (b): minimum >= 0.206.
- S4: complex phases, positive trace: minimum >= 0.454.
- S5: vanishing spectral density at the energy (the second order term is zero), cat map and (2,1;3,2): L is positive for lambda = 0.05 to 1.9. For the cat map, 8 seeds:
  L/lambda^4 = 0.256 +- 0.003, 0.250 +- 0.002, 0.233 +- 0.001 at lambda = 0.05, 0.1, 0.2 for one potential (L = 1.6 10^{-6} at lambda = 0.05, the finite-length effect is 5 10^{-8}).
- S6: potentials for which L is of very high order. a = rho o A cos(th o A) + cos(th)/rho with rho = exp(chi o A - chi), sin th = 0.4 exp(-(chi o A + chi)), chi = t cos 2 pi x_1, has the exact elliptic section
  z = rho e^{i th} (z o A = a - 1/z), so L(a) = 0, but a is not a trigonometric polynomial. The Taylor polynomials a_M of a in t are trigonometric polynomials with 3, 10 and 19 or 20 cosines (M = 1, 2, 3)
  and small extreme coefficients, so (a) says L > 0. Found (minimum over a window of energies near 0, two maps, t = 0.2, 0.3, 0.4, 6 seeds): L > 0 in every case, of the expected size t^{2M+2}. The smallest
  value is 2.5 10^{-6} +- 0.1 10^{-6} for M = 3, t = 0.2, with extreme coefficients of modulus 2 10^{-4}. This is the hardest numerical test of (a): the exponent is almost zero, far away from |lambda c| = 1.
- S7: Fourier partial sums f_N of Bjerkloev's function exp(phi o A) + exp(-phi), phi = t cos 2 pi x_1 (t = 1 and 0.5, cat map). At lambda = 1 the extreme coefficients are I_N(t) < 1, so (a) says L > 0. Found: the
  minimum over E is 0.279, 0.179, 0.155, 0.113, 0.094 for N = 1,...,5 and 0.028 for N = 14 (t = 1). It decreases to the value 0 of the limit, as it must, but very slowly.
- Calibration (`dip_shape.py`). This slow decrease is important for the value of all grid searches. At a zero of the kind (c) L grows like a power: for v at E = 1 + h it is 0.108, 0.047, 0.021 at h = 10^{-2}, 10^{-3},
  10^{-4}; a grid of step 0.01 with refinement finds such a zero. At the zero of Bjerkloev's function L grows only like 1/log(1/h): 0.167, 0.133, 0.106 at the same distances, and rounding errors of size 10^{-16}
  already give L = 0.028. A zero of this second kind is a narrow cusp, and L is not small on a grid. So "L is not small on the grid" is evidence only together with the shape of the minima. The next tests look at the shape.
- Shape of the minima (`shape_old.py`, `shape_s4.py`). For all 110 potentials of the tests above for which the theorem says "no zero" (the 54 of the table, S1-S4, and 2 cos 2 pi x_1) I computed how much L increases at
  distance 0.002 from its minimum, in lambda and in E. (In the first run three of the six potentials of S4 had a wrong sign of a phase, my mistake; `shape_s4.py` has the right ones.) The increase is at most 0.0006 L in every case. At a zero of either kind it is of the size of L or larger. So none of these minima is close to a zero.
- S8 (`scan2d.py`): 40 random potentials (8 matrices, half of them with complex coefficients), normalized to |c_{k_u}| = 1, all lambda in [0.3, 2] and all E. All refined minima are smooth, no zero. For the four
  control potentials with a zero the program finds it at lambda = 1.0000.
- S10 (`cusp_scan.py`): 45 random potentials, search for narrow cusps in the same (lambda, E) rectangle. At the zeros of the two control potentials the cusp index is 0.15 and 0.20. For the random potentials it is at most 0.031,
  L >= 0.58 at all refined points, and L is smooth there. No cusp that goes to zero.
- S9 (`minimize_L2.py`): search for a counterexample without use of the theorem: L (divided by its typical size for the norm of f) is minimized over all coefficients, real or complex, and E, for random frequency sets.
  166 starts, 6 maps. In 14 of them the search ran away to norms above 10^6 (10 without a finite value of L); 152 gave a result, 76 of these with extreme frequencies as in (b), 71 with complex coefficients.
  Five end points have L < 0.02. At all five |c_{k_u}| and |c_{k_s}| are 1 up to 0.0002, and with the
  coefficients rounded to 0 and +-1 they are exactly zeros predicted by (c), at E = 0 (`check_s9b.py`). So the search finds zeros by itself, and only those that the theorem allows. The smallest exponent at another end point is
  0.023; there the two coefficients are 0.50 and 0.49 (norm 0.70, the lower end of the allowed range), and L has the size that is normal for small coupling. (A first version, `minimize_L.py`, came back to the zero of v from six starts up to
  40 per cent away; its 135 random starts have little force, because they ran to the bound for the norm.)

## 6. The author's computations

I reran the six scripts (copies and outputs in `audit/author/`) and compared them with Section 10 of the object and with my programs. Everything agrees.

- `check_example5.py`: residual 1.3 10^{-14}, coefficient e(-4/5) confirmed.
- `zeros.py`: same energies as my `crit.py` in seven cases.
- `check_conditions.py`: 2500 pairs (A,w), no violation; 895 of 3992, 179 of 3990 and 8 of 3994 random potentials satisfy (b), as stated.
- `explore_zeros.py`: 35064 and 8 for the cat map, 70128 and the same 8 for -A, as in my `enum_small.py`.
- `test_dichotomy.py 60`: 300 potentials. 14 have a predicted zero, and the minimum of L is at most 0.000015; the other 286 have a minimum of at least 0.260.
- `lt.c`: the minima in Section 10 against my `lyap.c` (other prime, other orbits, my own code; `cos_table.py`, `v_table.py`, `check_minima.py`):

| Potential | Object | Mine |
|---|---|---|
| cat map, lambda v, lambda = 0.9, 0.95, 1, 1.05, 1.1 | 0.127, 0.098, 0.000008, 0.118, 0.181 | 0.1272, 0.0974, 0.000015, 0.1180, 0.1809 |
| cat map, c cos 2 pi x_1, c = 0.5, 1, 1.5, 2, 2.5 | 0.015, 0.055, 0.109, 0.206, 0.339 | 0.0145, 0.0547, 0.1090, 0.2062, 0.3378 |
| (2,1;3,2), first potential, lambda = 0.9, 1, 1.1 | 0.313, 0.368, 0.423 | 0.3146, 0.3693, 0.4239 |
| (2,1;3,2), 4 cos cos, lambda = 0.9, 1, 1.1 | 0.057, 0.000004, 0.141 | 0.0569, 0.0000066, 0.1414 |

## 7. Literature

**Known before.**

- Herman 1983: positivity for |lambda| large (Lemma 5).
- Small coupling: Chulaevsky-Spencer 1995 (energies away from 0, +-2, positive spectral density; as quoted in Sadel-Schulz-Baldes); Bourgain-Schlag 2000 (localization on Z
  for lambda F(A^n x), A a hyperbolic toral automorphism, F in C^1 with mean 0, lambda small, energies with non-zero spectral density); Sadel-Schulz-Baldes 2008 (band edges and
  centre; the cat map is named in Remark 1; the uniform statement on the whole spectrum is sketched, not proved in detail).
- Bourgain-Bourgain-Chang 2015, Theorem 2: A sufficiently mixing, depending on the oscillation and the C^1 norm of the potential.
- Avila-Damanik-Zhang I (Invent. Math. 231, 2023), Theorem 7.1: for non-constant Hoelder f over a hyperbolic toral automorphism the zero set is discrete, empty for generic f, finite
  for small f. They ask: "How large is Z_f? In particular, when is it discrete, finite, or even empty?" Theorem 3 answers this for trigonometric polynomials on T^2 up to the finite test.
- Avila-Damanik-Zhang II (arXiv 2402.00215, large deviations and localization). I searched it by keywords and did not read it completely. Its corollary on the doubling map and the cat map gives localization for
  non-constant Hoelder f and 0 < lambda <= lambda_0. I found nothing on exact zero sets or on trigonometric polynomials in it.
- Damanik-Fillman, One-Dimensional Ergodic Schroedinger Operators II (GSM 249, 2024): only the table of contents seen. Chapters on random, almost-periodic, periodic, limit-periodic, quasi-periodic and subshift
  potentials; none on toral automorphisms.
- Shamis 2610.35583 (26 October 2026): finite-step non-degeneracy of Schroedinger cocycles over mixing systems, and trigonometric potentials over rotations. Only the abstract, the beginning of the introduction and
  passages found by keywords read. It has no theorem on positivity or on zeros of L for hyperbolic toral automorphisms. No overlap.
- Bjerkloev 2020 (explicit functions with L(0) = 0); Theorem 2 of our paper (trigonometric examples).
- Chiem 2502.18628 (ETDS 2026) and 2606.10033 (2026), Zhang 1610.02137: monotone, discontinuous functions, large coupling. No overlap. Peng-Wang-Piao 2604.02839 (doubling map, monotone functions), Li-Wang-Zhang
  2608.22626 (doubling map, bottom of the spectrum), Lin-Guo-Piao 2406.05449 (CMV matrices over a toral automorphism), a paper in Nonlinearity 2022 (doi 10.1088/1361-6544/aca5e2, strongly expanding torus endomorphisms,
  large coupling): abstracts only. No overlap.
- The invariance principle (Ledrappier; Bonatti-Gomez-Mont-Viana; Avila-Viana; ADZ I, Prop. 4.8), the conformal barycenter, limits of measures on Oseledets directions (Viana-Yang).
- For the scalar cohomological equation over hyperbolic systems it is a known pattern that a solution which is analytic along both foliations is analytic (Livsic 1972;
  de la Llave-Marco-Moriyon 1986; de la Llave, ETDS 17 (1997), 649-662; I know these from abstracts and from the survey part of Laureano, arXiv 2411.18757). The object does not mention this (fix F4).
- Continuity of measurable invariant sub-bundles and conformal structures: Kalinin-Sadovskaya (arXiv 1111.3400, fiber bunched cocycles with one exponent), Butler (arXiv 1510.07719, Hoelder cocycles over hyperbolic
  systems). Abstracts only. They concern continuity, not analytic or rational sections, and as far as the abstracts say, not Schroedinger cocycles. Neither the object nor the combined paper cites them; a mention would be good.

**New, as far as I can see:** positivity at every energy for all couplings below Herman's range for a fixed weakly expanding A (also for cos 2 pi x_1 over the cat map with intermediate
lambda); the exact exceptional couplings; the criterion (c); the uniform bound (d); the rationality of the invariant section and the comparison of extreme frequencies.

**Searches:** about 100 arXiv API queries up to 22 December 2026 (toral automorphism, cat map, doubling map, trigonometric polynomial, uniform positivity, invariance principle, holonomies, Livsic, Mahler
equations; the papers of Avila, Damanik, Fillman, Zhang, Bjerkloev, Sadovskaya; for several key words all entries in math.SP) and 11 web searches. I found no earlier proof of any of (a)-(d). A search cannot prove novelty.

**Could not read in full:** Chulaevsky-Spencer 1995, Bourgain-Schlag 2000 (abstract and review only), Herman 1983, Douady-Earle 1986, de la Llave 1997 (abstract only), Livsic 1972, Sakai 1957,
Damanik-Fillman II (table of contents only), Avila-Damanik-Zhang II (keywords only), Kalinin-Sadovskaya and Butler (abstracts only).

## 8. Verdict

| Part | Verdict on the statement and its proof | Lines to add in the proof |
|---|---|---|
| (a) | VALID | F1, F2 (measurability, one line each) |
| (b) | VALID | F1, F2 |
| (c) | VALID | F1, F2 |
| (d) | VALID | F1, F2 |
| Corollary 4 (i), (ii), (iii) | VALID | none of its own |
| The document as a text | VALID WITH MINOR FIXES | F1-F4, F6 |

**The three most serious issues** (none of them touches the truth of the theorem):

1. (F3, F6) Two sentences of the introduction are wrong. F3, Section 1.3: "the end of Herman's range" is described with c_{k_u} only. Lemma 5 gives L >= log max(|lambda c_{k_u}|, |lambda c_{k_s}|). If |c_{k_u}| < |c_{k_s}|, the couplings
   +-1/|c_{k_u}| are inside of Herman's range, not at its end, and part of the range 0 < |lambda| < 1/|c_{k_u}| was known. By (b) a zero needs |c_{k_u}| = |c_{k_s}|, and then the sentence is right.
   F6, Section 1.4: the sketch of the proof names the wrong equation; the proof itself uses the right one, (7.2). Both corrections of the author (`CHANGES.md`) are right.
2. Measurability is used without a reason at four places (F1, F2). All these statements are true and need one line each.
3. Credit: small coupling is not mentioned in Section 1.1, although the source quotes it in the same paragraph, and the analytic Livsic theory is not mentioned as a precedent for the
   step "holomorphic along both foliations implies jointly meromorphic" (F4).

## 9. Required fixes

- F1 (line 459). Say why q(nu) depends measurably on nu. For example: the measures that have an atom of mass >= 1/2 form a closed set, on which the atoms depend measurably on nu; on the open complement b(nu) is
  the only zero of a vector field that is continuous in (nu, b), so its graph is closed there and b is measurable.
- F2 (line 337, and two smaller places). Before Fubini: the set of all (x, psi_0) for which psi_0 vanishes on Phi^s_x is measurable, because it is the set where psi_0(Psi(x + r v^s)) = 0 for a.e. r. In Lemma 14
  (lines 534-535) the function x -> area(Phi_x|D_R) is integrated: use the measurable majorant liminf_j area(Phi_{j,x}|D_R). In Proposition 15, Step 2 (line 560) the sets Y'_R must be measurable for the statement on
  their intersection: this follows from the Lusin-Souslin argument of Lemma 9 (line 316), with D_R and (-R,R) in place of C and R.
- F3 (line 107, and the sheet text). Replace "By Herman's bound ... these are the end of the range of Herman's method" by a sentence with the maximum of the two coefficients, for example: "Herman's bound gives positivity
  for |lambda| max(|c_{k_u}|, |c_{k_s}|) > 1. By (b) a zero is possible only if |c_{k_u}| = |c_{k_s}|, and then only at the end of this range."
- F3 and F6 are items 1 and 2 of `CHANGES.md` (sha256 `2ff82397c7d2378d928f375b3b94cb10f936175ed7fed9d41c7827442ca873bb`), which the coordinator sent me at 15:11 UTC. F3 was in my draft before; F6 was not, I had missed it. The
  author names another auditor as the finder of both. I checked both items by hand, also the example cat map, f = 2 cos 2 pi x_1 + 6 cos 2 pi x_2 (k_u = (1,0), coefficient 1; k_s = (0,-1), coefficient 3; Herman's range is
  |lambda| > 1/3, the values are +-1). The new wordings are correct. The combined version (tex sha256 `61abe1df...`, lines 142 and 207) has them. After this I read Sections 1, 8.3 (remark), 10 and 11 again, only for
  sentences of this kind, and found no other wrong one.
- F4 (lines 62 and 594). Add what was known at small coupling (Chulaevsky-Spencer, Bourgain-Schlag, Sadel-Schulz-Baldes) and the precedent from the analytic Livsic theory (Section 7; there also two papers on the continuity of
  measurable invariant sub-bundles, which are worth a mention).
- F6 (line 112, Section 1.4). Equation (1.2) with a constant c in place of eps is U(Ax) + U(A^{-1}x) = c (E - lambda f(x)) U(x). Comparing the extreme frequencies in this equation gives
  |lambda c_{k_u}| = |lambda c_{k_s}| = 1/|c|, not the relation |lambda c_{k_s}| = |c| = 1/|lambda c_{k_u}| of the same sentence. The right equation is (7.2), (E - lambda f) U = c^{-1} U(Ax) + c U(A^{-1}x); for c = eps = +-1 the
  two are the same. The proof (Section 7) uses (7.2) everywhere, so nothing else changes.
- F5 (optional). State in (a) that there is no exception at all if |c_{k_u}| != |c_{k_s}|. This is in Corollary 4 but it makes (a) stronger at no cost.

## 10. Label advice

- After F1-F4 and F6 the correct label for Theorem 3 and Corollary 4 is: "passed one hostile audit by another AI worker". The label of the sheet, "verified (passed hostile audit and blind reconstruction)", may be used
  for Theorem 3 only when the blind reconstruction of Theorem 3 is finished and agrees.
- This report is on the text with the hash above. It does not cover the combined paper in `next/`.
  For information: I compared the combined version of 14:40 UTC (tex sha256 `61abe1dff364fc47d3ee5367104af2da31d09ed4b3fa71f186bd97592ca0337f`) with the audited text by tokens (`audit/out_compare_combined_1440.txt`). Theorem 3, Corollary 4, the
  notation, all proofs and the second proof in the appendix are the same up to changes of letters and moved definitions. F3 and F6 are already repaired there (lines 142 and 207), and small coupling is discussed (line 188), so of F4 only the remark on the
  Livsic theory is left. F1 (line 1031) and F2 (lines 909, 1106, 1132) are still open there. I did not audit the merged introduction, the common notation, the examples, the credit and the provenance of that paper.
- No human has checked the theorem or this report.

## 11. Public sentences

**I accept:**

> For every hyperbolic A in SL_2(Z) and every non-constant real trigonometric polynomial f on T^2, the Lyapunov exponent of the Schroedinger operators with potential lambda f(A^j x) is positive at every real
> energy for every coupling lambda other than 0 and +-1/|c|, where c is the coefficient of f at its extreme frequency in the expanding direction; at these two couplings it can vanish, for some f, but at most
> at finitely many energies, which for given A and f are found by linear algebra. (AI-generated proof; not checked by a human.)

**I do not accept:**

- "The question of Bourgain and Bourgain-Chang is solved." (Only for trigonometric polynomials; no numerical criterion, no general f.)
- "The exponent is positive for all lambda != 0" for model (1.2) without the exception, or without a condition on f such as those of Corollary 4.
- "We give explicit lower bounds" or "effective bounds". Part (d) is by compactness.
- "Anderson localization holds for all couplings."
- "For analytic f ..." or "for all smooth f". This is false in general.
- "The exceptional couplings are the end of Herman's range" without the condition |c_{k_u}| = |c_{k_s}|.
- "All potentials with a zero are classified." There is a finite test for each f, not a list.
- "Verified by blind reconstruction" before that is done, and any sentence that says or suggests that a human has checked the proof.

## 12. Combined version, 16:39 UTC

Added on request of the coordinator (16:27 UTC). Sections 1-11 above are unchanged; without this section the file has the sha256 `2b92f81c224c4d0750a6b44b80b5a3af9be27f06589990af70b326eb7a3d663a`.

**Object.** `next/p334-lyapunov-exponent-trigonometric-polynomials.tex`, sha256 `814869788f52900a5f26750f95270ced0b292a7acd6d95fc6f90dd9c45ad44a8`, with the pdf (35 pages, sha256
`29b60b78fde79adc12e2f592efe502d25f139f1535b30e4416ff36c82949fcae`) and `CHANGES-AFTER-d47ed5e1.md` (sha256 `f296f0d869ab1def6ae2c3d4d3d9254a4ebba21757762bc6c75fe8042f12c2ac`). Frozen copies:
`audit/refs/combined_1551.tex`, `audit/refs/CHANGES-AFTER-d47ed5e1_1551.md`.

**Result.** F1 and F2 are repaired; the new sentences are right. In F4 nothing is wrong, but one sentence of credit has to be added (wording below). No statement has changed. The version compiles.

| Place in the combined version | Verdict | Check |
|---|---|---|
| F1, Section 14.1 (tex line 1031, p. 26) | right | The pairs (nu,p) with nu({p}) >= 1/2 form a closed set, so its projection is closed (P^1(R) is compact). The measures with one such atom and those with two form Borel sets, and on each of them the atoms depend continuously on nu. For abs(w) < 1 the integrand is continuous in zeta, uniformly for w in a compact subset of the disc, so the integral is continuous in (nu,w). A map with closed graph into the disc, which is a countable union of compact sets, is Borel. If all atoms are < 1/2, there is exactly one zero in the disc: Cantarella-Schumacher, Sections 2 and 5.1 of the arXiv version, read (uniqueness is proved there, existence is quoted from Douady-Earle and Kapovich-Millson). Own numerical check (`audit/check_f1_barycenter.py`): 149 random measures with atoms < 0.47 have exactly one zero in the disc, 100 measures with an atom >= 0.55 have none; the equivariance holds up to 1e-14. |
| F2a, Prop. 25, Step 1 (line 909, p. 23) | right | The set of all (x,psi,r) with psi(Psi(x+r v^s)) != 0 is measurable, so by Tonelli the set of all (x,psi) for which this happens only for a null set of r is measurable. For a.e. x it is the set in the text, by the identity theorem. A proper complex subspace contains only a null set of real forms. |
| F2b, end of the proof of Lemma 29 (line 1106, p. 29) | right | x -> E^u(x + . v^u) is measurable into L^0(R; P^1(C)); Lusin-Souslin gives the measurability of x -> Phi_x. If maps converge locally uniformly on C, the spherical derivatives converge uniformly on the closed disc of radius R, so the area is continuous. Then Fatou. This also covers the sets Y_n in Proposition 30. |
| F2c, Prop. 30, Step 2 (line 1132, p. 29) | right | The restriction Hol(D_R, P^1(C)) -> L^0((-R,R); P^1(C)) is continuous and injective, so its image is Borel, and Y'_R is the preimage of the image under a measurable map. |
| F4, Section 16 (lines 1149-1151, p. 30) | nothing wrong; needs one more sentence | Every sentence compared with its source: Wilkinson, Theorem 0.1 (part IV) and Section 8; de la Llave 1997, Theorem 1.3 and Lemma 2.5; Butler, Theorem 1.6; Kalinin-Sadovskaya, Theorem 3.3. The conditions named in the text (continuous solution; fiber bunched, one exponent) are those of the sources. |
| Five new references | right | Volume, year and pages: Crossref for But18, CS22, KS13, Lla97, Numdam for Wil13. The arXiv versions named are the newest ones. |

**F4, the sentence that is needed.** The text says: "If g and phi are analytic, then Phi is analytic. This was proved by de la Llave [Lla97]". This is true for all analytic Anosov diffeomorphisms. But the maps of this paper are toral
automorphisms, whose foliations are straight lines, and for analytic foliations the lemma and the result are older. De la Llave says so himself (Section 2, p. 651): "Such a result was proved in [LMM] under the - rather restrictive -
hypothesis that the stable and unstable foliations are analytic." Marco and Moriyon (Comm. Math. Phys. 112 (1987), p. 320) use it for exactly the foliations of a toral automorphism, with the same reference, and the survey part of
Laureano's article (arXiv 2411.18757, Section 3, Theorem 3) states the result with this condition. My Section 7 had named the paper of 1986. After "... analytic along the leaves of both foliations." insert:

```latex
If both foliations are analytic, as they are for a toral automorphism, such a lemma is already in the paper of de la Llave, Marco and Moriy\'on \cite{LMM86}, who also proved the smooth case; see \cite[Section~2]{Lla97}.
```

and in the last parenthesis "(Of \cite{Lla97} we have seen only the abstract and the first pages, and we know \cite{LMM86} only through \cite{Lla97}. ...". Reference (zbMATH 0603.58016):

```latex
\bibitem[LMM86]{LMM86} R.~de la Llave, J.~M.~Marco and R.~Moriy\'on, \emph{Canonical perturbation theory of Anosov systems and regularity results for the Livsic cohomology equation}, Ann. of Math. (2) \textbf{123} (1986), no.~3, 537--611.
```

**Optional.**

1. F1: "is the only zero $w$ with $|w|<1$ of the integral". As a function on the plane the integral has a second zero, at 1/conj(w), if w != 0. "In the disc model" says the same less directly.
2. F4: "the section is at first only measurable" reads like a difference to the classical theory. For the scalar equation the measurable case is classical too. One could insert after "which goes back to Livsic.":
   "If $g$ is smooth and preserves a volume, then a measurable solution $\Phi$ is equal a.e.\ to a continuous one \cite[Theorem~0.1]{Wil13}." (Part III of that theorem.)
3. F4: for certain linear maps of the torus the analytic case is already in Livsic's paper of 1972 (Math. USSR Izv. 6 (1972), no. 6, 1278-1301), by the decay of Fourier coefficients. I know this only from Laureano, Section 3.

With the needed sentence and the options 1 and 2 a copy compiles (`audit/compile_f4_wording/`): 35 pages, no warnings.

**Statements** (`audit/compare_statements_1551.py`, `audit/out_compare_statements_1551.txt`; white space and labels normalized). Word for word the audited ones: Lemmas 20, 21, 22, Proposition 23, Lemma 24, Proposition 25, Remark 27, Lemma 29,
Proposition 30, Proposition 33. The only differences in the others: Theorem 3 has the additional sentence "For the potentials (1.2) the following holds", Corollary 4 the additional sentence "Let A and f be as in Theorem 3"; in Proposition 26 the
letters w_u, w_s are now d_u, d_s, in Lemma 28 the letter Z is now Sigma. None of this changes the meaning. The definitions before Theorem 3 (mu, sigma, v^u, v^s, k_u, k_s) are the same.

**Proofs** (`audit/out_compare_combined_1551.txt`). Compared with the version of 14:40 UTC only F1, F2a, F2b, F2c, F4 and the five references have changed. Compared with the audited text there are, besides F1 and F2, only new letters and
standard facts that were moved to Section 2.1. I have read Section 2.1 and Section 8 now; they are right. All new wordings quoted in the changes file,
and the old wordings of F1, F2 and F4, are the actual ones (`audit/check_changes_file_1551.py`). The old wordings of O1-O4 belong to the version `d47ed5e1...`, which I did not compare.

**Compilation.** Three runs of pdflatex, no error, no warning, no undefined reference, 35 pages; the text of the pdf is that of the writer's pdf.

**F5** (optional) was not taken. I agree with the reason: it is contained in (b) and Corollary 4.

**What this section replaces.** Section 10: "F1 ... and F2 ... are still open there" and "of F4 only the remark on the Livsic theory is left" are out of date. Section 7: of de la Llave 1997, Kalinin-Sadovskaya and Butler I had seen only
the abstracts; now I have read the introductions and the quoted theorems. De la Llave-Marco-Moriyon 1986 and Livsic 1972 I have still not seen.

**Provenance.** The sentence "The auditor has read these corrections as well." (placeholder READ in `next/variants.py`) is true now for F1, F2, F3, F4 and F6. In the sentence after it, "apart from the corrections of the audit and the notation they are
the same" should be "apart from the corrections of the audit, the notation and some standard facts that were moved to Section 2.1 they are the same".

**Not covered.** The merged introduction as a whole, Sections 3-7 (first model and Theorem 2; another worker audited them), the rest of Section 16 and the Provenance.

**Label.** As in Section 10: "passed one hostile audit by another AI worker", until the blind reconstruction of Theorem 3 is finished and agrees. No human has checked the theorem, the combined paper or this report.
