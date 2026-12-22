# Own verdict before comparison

Auditor: hostile referee (AI worker), 22 December 2026, about 12:20 UTC.
Object: audit/P334_TORAL_THEOREM.tex, sha256 49d8a4f0...2f6353.

What I had read when I wrote this file: AUDIT_PROTOCOL.md, the object (statement, proof, appendix, and
Section 10 as text), the sheet problem.tex, our paper p334, the arXiv source of Jarnicki-Pflug (JP03, v2)
and the parts of Avila-Damanik-Zhang I (arXiv v1 source) on the invariance principle, the barycenter
and the applications. I had NOT opened check_conditions.py, check_example5.py, explore_zeros.py, lt.c,
test_dichotomy.py, zeros.py, and I had run no numerics.

## Preliminary verdict (by hand)

(a) VALID, (b) VALID, (c) VALID, (d) VALID, Corollary 4 VALID. I found no gap in the proof.
What I have so far are small omissions that a careful reader can fill (list below). This verdict is
provisional until my own numerical attack on (b), (c) and Corollary 4 is done.

## What I rederived, and the result

1. Conventions. kA.v^u = mu k.v^u, reversal J S^{-1} J = S, density of g_*theta at g.v is |g v|^2,
   formula (2.4). All correct. Index of Z^2(A - sigma I) is |2 - |tr A|| = |tr A| - 2. Correct.
2. Lemma 5 (Herman). The top frequency of the (1,1) entry is a single one with coefficient of modulus
   |a_u|^n; convexity in the imaginary direction gives the bound. Correct, also for mu < 0.
3. Lemma 6. Averaging over the N residues gives sum of phi (not N phi); trigonometric majorant; Riesz
   product with |mu|^q >= 3 on each residue class: the sum of eta_j kappa_j is non-zero because the last term
   dominates (3^J > (3^J - 1)/2 + ...). log(1+y) >= y - y^2 on |y| <= 1/2 is true. Correct.
4. Lemma 7. H_{n+1} = H_n (I + B_n) with |B_n| <= C e^{2 eps n} |mu|^{-n}, eps = log|mu|/8. Correct for
   complex r because A^n y = A^n x + mu^{-n} r v^s stays in a strip. log|H| <= C(1 + N(x)), and N has an
   exponential tail. Correct.
5. Proposition 8. Direction: the fibre measures of F^j_*(Leb x theta) are (M_{-j}(x)^{-1})_* theta. So
   invariance along v^u is automatic once the limits H^u exist (they exist because L = 0), and invariance
   along v^s is the part that needs L = 0 through the entropy. This is the standard direction. Correct.
   Partition: A xi(x) is contained in xi(Ax) because J is contained in A J; so A^{-1}B is a sub-sigma-algebra
   of B. Correct. Step 4: S^(x) = H_{Ap(x),p(Ax)} S(p(x)), constant on xi(x). Correct.
   Step 5: I_0 <= 2 int log|H^|; chain rule for D(beta|theta) with a conditional expectation (the needed
   integrability of log of the density follows from I_j < infinity); I_{j+1} <= I_j + 2 int log|S^| < infinity;
   telescoping gives I_0 - I_n + 2 int int log|S^_n v| <= 6 int log|H^| + 2 int log|M_n| = o(n). Convexity
   and lower semicontinuity by Donsker-Varadhan: the first term is affine, minus log of an affine functional is
   convex, both are continuous for the convergence of Step 1. Correct.
   Step 6: E[m^|A^n B] = nu for all n, martingale (4.2), then extension to the whole leaf with
   Borel-Cantelli, d(A^n x) >= n^{-2} against |mu|^{-n}. Correct.
6. Lemma 9. JP03, Theorem 1.3 with N = 2, M empty: the hypothesis (*) is that the sets Sigma_j(S) of points
   with non-pluripolar fibre are pluripolar; here they are empty. So f^ = f on X \ S. The quotation is right.
   Remark 2.1(d) of JP03 says "not thin at a implies locally regular at a" in C. The density point argument
   gives non-thinness. omega = 0 by Liouville. Correct.
7. Proposition 10. Reality of the lift kills the topological obstruction (the Chern class of the periodic
   line bundle on (C^*)^2); the cocycle is then trivial up to signs. Growth P(y) <= C(1+|y|) by iteration along
   the two axes and convexity. Rationality in q_1 for a.e. x_2 by Jensen and Picard, rationality in (q_1,q_2) by
   the determinant argument. Correct.
8. Proposition 11. I redid the elimination, the choice of l_1, l_2, t, the cases M_+ <= 0 (mu > 0) and
   M_- >= 0 (mu < 0), and (iv). All correct. (iii) by recurrence. Correct.
9. Section 8. The three cases for the quadratic form are exhaustive and exclusive. The equations (8.1), alpha
   not identically 0, the discriminant (affine map k -> kA - 2 kappa has at most one periodic point), and the case
   of exchanged roots are correct. (b): |k_u.v^s| <= (1 - 1/|mu|) w_s/(|mu| - 1) = w_s/|mu|. Correct.
10. Section 8.3. The converse uses only Proposition 11(iii). The finite set of energies: correct.
11. Section 9. Lemma 13: standard bubbling; no essential singularity because of finite area. Lemma 14: the
   constant is uniform because pi_j(b) <= |mu|^{-1} pi_{j-1}(b) + 2C_1(1+|b|). Proposition 15: limit measure has
   weights 1/2, 1/2; on a set of leaves of positive measure the limit map has to jump to E^s; ergodicity of the
   flow; then rationality of E^s gives |a_s| = e^{L_0}, |a_u| = e^{-L_0}, and time reversal gives the opposite.
   Correct. (d) follows, large |lambda| by Lemma 5, large |E| by the cone.
12. Corollary 4 (i), (ii), (iii). Correct consequences of (b) and (d).
13. Appendix A. Correct: bi-orthogonal expansion with the Remez-type bound, union of polydiscs with corners
   on |s||r| = delta_0^2, logarithmic convexity, tube theorem.

## Small omissions that I noted at this stage

- Section 8.1 says "depends measurably on nu" without a reason (one line: the barycenter is the unique zero of
  a function that is Borel in (nu, b), or it is continuous on the open set of measures with atoms < 1/2).
- Lemma 9/Proposition 10, Step 1: joint measurability of the set of (x, psi_0) used in Fubini is not mentioned.
- "The end of the range of Herman's method" is stated with c_{k_u} only. By time reversal Herman's bound is
  L >= log max(|lambda c_{k_u}|, |lambda c_{k_s}|). So for |c_{k_u}| < |c_{k_s}| a part of the couplings below
  1/|c_{k_u}| was also reached by Herman's method. This concerns the description, not the theorem.
- The exclusion in (a) names only 1/|c_{k_u}|, although by (b) a zero needs |c_{k_u}| = |c_{k_s}|. (a) is true but
  weaker than (b).

## What could still change my mind

- a numerical zero at a potential for which (c) predicts none, or a positive exponent where (c) predicts zero;
- a violation of the bounds in (b) by an exact solution;
- a hypothesis of a cited theorem that is not met (JP03 checked; ADZ barycenter checked).
