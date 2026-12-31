# Part F audit (P152): Appendix A of X. Chen, hexagon:2612.07792v1 (axial / Birkhoff coordinates)

*This part of the check was made by an AI agent (Grok Bot using Grok Build). No human has checked it.*

Auditor F. TeX lines 7716-8806 of `refs/P152/NLS-Escape-Xi-Chen.tex`. All line numbers are lines of that file.
Started 29 December 2026, 16:11 UTC, finished 17:03 UTC. Scripts and outputs: `part-F-scripts/` (exact rational arithmetic unless marked "numerical").
For comparison I also read Section 3 of the earlier paper (`hex_2612.00529v2.txt`, Prop. 3.1, 3.2 and their proofs): same argument, same formulas.

## 0. Verdict

**CHECKED, NO GAP** in lines 7716-8806. Every numbered statement and every step of the proofs was recomputed by hand; the identities, the
coefficients of orders 3, 5 and 7, the frequency map, canonicity and the large-frequency expansions were confirmed by an independent exact
computation. The appendix is self-contained: it takes only definitions from the rest of the paper. The statements it supplies are quoted by
Sections 5-9, 11, 12 and Appendix B in the form in which they are proved. Six remarks on wording (Section 7); none changes a statement.
Effect on Theorem 1: none. Appendix A can be used as stated; this says nothing about the parts of the proof that start from it.

The special questions of the assignment:

| Question | Answer |
|---|---|
| Convergence in absolute Fourier norms with infinitely many occupied modes? | Yes. The ordered coefficient of every monomial of degree d is at most C_0^d with C_0 independent of the labels and of their number; momentum fixes the output, so \|\|Psi_d(z)\|\|_A <= C_0^d (2\|\|z\|\|_1)^d. The ball depends on C_0 only: not on the list, not on p in A^p or H^p, not on n or n_0. No small divisor occurs: the only denominators are differences of distinct integer labels (at least 1 in modulus). |
| Decay in the distances between indices, in the form used by Sections 6, 8, 9, 10, 11? | Yes. Two forms are used. (1) (tu:tw)/(tu:vac): each edge between different labels in the tree expansion of the gauged Hamiltonian carries at least two inverse differences. (2) Each ordered coefficient of Psi of degree 2h+1 is a sum of products of exactly 2h inverse differences of distinct input labels, total numerical weight C_0^d. The representation depends only on the coincidence pattern of the labels, so the labels may be moved or complexified (needed in Prop. ax:separation, Lemma co:gaps, (tu:interpolation)). See the table in Section 4(ii). Section 10 uses the appendix only through Prop. ca:nf, Prop. co:row and the phases. |
| Frequency map? | Omega_a = a^2+chi_a(I), chi analytic from a small l^1 ball to l^infinity, d chi = -Id+E, \|E_ab\| <= C\|\|I\|\|\_inf (1+\|a-b\|)^{-2}, also for the inverse of every principal submatrix. Independent value: chi_a = -I_a - sum_{c != a}(I_aI_c+I_c^2/2)/(a-c)^2 + O(I^3), so d chi_a/d I_b = -(I_a+I_b)/(a-b)^2+O(I^2) for b != a and d chi_a/d I_a = -1-sum_{c != a}I_c/(a-c)^2+O(I^2): the exponent 2 in (tu:tw) and (tu:vac) is attained. |
| Reality and symplectic form? | Yes. Each step is the time-one flow of a real Hamiltonian with purely imaginary coefficients; Psi has real coefficients; {W_k,W_k'} = 0, {W_k,conj W_k'} = -i delta checked exactly through degree 4 (all coincidence patterns) and on samples of degree 6. |
| Orders 3 and 5 by computer algebra? | Done with symbolic labels by a method that does not use the paper's residue calculus (Section 3). Orders 3, 5, 7 agree with the paper's recursion in all 4+16+57 coincidence patterns. |

## 1. Statement-by-statement check: construction of the chart (Prop. ax:chart)

Notation: q_a = (zeta-a)^{-1}, E = sum I_a d/dI_a, <.> = average over space **and** all angles.

**F1. Conventions (7728-7739).** Independent variables W, Wbar; N(beta) = d!/prod beta_i! with z_a and zbar_a counted separately; ordered coefficient = ordinary/N. For
action monomials the ordering is that of the actions. Uses 3056-3064. **OK**, consistent with Section 6.

**F2. Proposition ax:chart (7741-7774).** On a fixed small l^1(Z) ball there is a real analytic canonical Psi, tangent to the Fourier map, real coefficients; every term preserves charge and
momentum; mass (and momentum on H^{1/2}) preserved; conjugacy (tu:axial) with chi_a = -I_a+O(\|I\|_1^2); (tu:tw), (tu:vac), also (tu:tw) for inverses of principal restrictions; ordered
coefficients of Psi, Psi^{-1}, chi at most C_0^d; the representation by 2h (for chi: 2h-2) inverse differences; (ax:moment) on a ball independent of p. Uses only the definitions 3047-3064. **OK**, by F3-F22.

**F3. Riccati series and first variation (7783-7828).** (zeta-sigma D)R_s = W_s+W_{-s}R_s^2/2, C = int W R_-, p_s = R_s/G, delta C = int(p_- dW+p_+ dWbar), H_r = [zeta^{-r-1}]C real. **OK.**
With r = R_+R_-: DG = (WR_- - Wbar R_+)(1/2-r/4) = (1/2)(WR_- - Wbar R_+)G; D(R_+/G) = [zeta R_+ - W - (W/2)R_+R_-]/G and W(1+r/2) = WG+SR_+, hence A^t p_+ = W; R+p_+R^2/2 = R(G+r/2)/G = p_-.

**F4. Commutation (7830-7855).** B = sqrt(1+2p_+p_-) = 1+p_+R; Dp_s = s(zeta p_s-BW_s); DB = p_+Wbar-p_-W; two-parameter identity (7838-7842); {H_r,H_s} = 0; Q_r = sum a^r I_a; H_0, H_1, H_2. **OK.**
1+2r/(1-r/2)^2 = ((1+r/2)/(1-r/2))^2. In the two-parameter identity all eight potential terms cancel in pairs. Also verified by CAS through zeta^{-7} (T7).

**F5. Simultaneous normalization (7857-7891).** Induction on the degree 2h; generator coefficient iA_r/d_r for any r with d_r != 0. **OK.** Commutation at degree 2h gives d_rA_s = d_sA_r because lower terms
are functions of the actions; Vandermonde on supp l gives such an r; the result does not depend on r, and {Q_s,G} = -A_s for every s, including those with d_s = 0. No divisor estimate is needed here (this step is formal).
Reality: A_r real, so the generators are real Hamiltonians with imaginary coefficients and real vector-field coefficients. d_0 = d_1 = 0 on the support, so charge, momentum, Q_0, Q_1 are preserved. On the infinite
lattice each fixed coefficient is a finite sum (the contracted label is fixed by momentum).

**F6. Angular identity (ax:primitive) (7893-7918).** p_s = s sum_a Theta_a E_a W_s and sum_l l_a int\|W_{+,l}\|^2 = I_a. **OK**, signs included: {W,C} = -i p_+ and {z_a,C} = -i Theta_a z_a give the first; the one-form
alpha pulls back to sum I_a d phi_a + dg; on d/d phi_a and averaged in the angles this is the second.

**F7. Rationality and (ax:res) (7920-7951).** **OK.** (zeta-sk)q_a = 1+(a-sk)q_a and sum l_a = s. For l = s e_a the left side vanishes, and the degree h coefficient of Theta_a is [(B-1)W_s]\_mon/(zeta-a) minus terms with lower degrees of
Theta. At this degree (B-1)W_s is a polynomial in p_+, p_- of lower degree, which are proper with poles at input labels by induction; hence so is Theta_a. No circularity: the field coefficients used are already constructed formally.

**F8. (ax:local) and one mode (7953-7975).** Res_{zeta=a}C = I_a; (zeta-a-C)^2 regular at a. **OK** by F9, F10. One mode: C = x-sqrt(x^2-2m), x = zeta-a.

**F9. The residue (7977-8070).** **OK**, each line recomputed:
1. (ax:derivatives): AR_z = -R, A^tDp_+ = DW+(DS)p_+ (R_z = d R/d zeta).
2. C_z = <WR_z> = -<p_+R>; E C = <Wp_-> from F6.
3. (ax:TR), both lines; the displays 8011-8027 hold line by line (T7, item 9), the last expression vanishes by the Riccati equation.
4. 0 = <iT(p_+R_z)>: second derivatives cancel; 2u-2M-u+2M = u; <p_+R D(WR_z)> = -<(Wbar p_+ - Wp_-)WR_z>; so <(DS)p_+R_z> = 0. **The average over the angles is needed here** (the text says so at 7978): the space
   average alone is not zero from order zeta^{-5} on (T7).
5. <R_zDW> = -<RDp_+> = zC_z+<S(1+p_+R)> = zC_z+2E C-C, and -d/dz<S^2/2> = 2(E-1)C. In action degree h >= 2 the factor is 2(h-1), a derivative has no residue, so only sum I_aq_a contributes.

**F10. Regularity of the square (8072-8106).** **OK.** (1,R)^t exp((i/2)int(zeta-S)) solves the system; multiplier e^{i pi(zeta-C)}; determinant 1; half-trace cos(pi(zeta-C)), whose coefficients are entire in zeta.
g(v) = cos(pi sqrt v) is entire, g'(0) = -pi^2/2, so v = (zeta-a-C)^2 = g^{-1}((-1)^a half-trace) has coefficients regular at a. Confirmed numerically (T9b): the actions computed from the period matrix agree with \|z_a\|^2.

**F11. (ax:C) (8107-8117).** C_a = q_a(I_a+PP_a(C^2/2)). **OK.** T4: equals [zeta^{-r-1}]C for H_r o Psi, r = 0..6.

**F12. (ax:F) and the shifts (8119-8166).** **OK.** Residue substitution: C C_z is a derivative; the logarithmic term changes by d log(1-C/(zeta-a)). (xi-a)^{2m-1}d xi = d(zeta-a-C)^{2m}/(2m) with phi = zeta, zeta^2 gives P_aF = 0 and
P_a(2 xi F+F^2) = 0. At infinity F = M/xi+H_1/xi^2+(H_2-M^2)/xi^3+...; [xi^{-3}]q_a = a^2, [xi^{-3}]q_a^3 = 1, no q_a^2 occurs. T8: (ax:C) and (ax:F) give the same gauged Hamiltonian up to action degree 7.

**F13. Weights and products (8168-8190).** Weight 4^p for q_a^p. **OK.** For a != b the two principal parts have weights 4^u(4/3)^v and 4^v(4/3)^u, at most (1/3+1/3)4^{u+v}; equal labels: exactly 4^{u+v}.

**F14. Counting (8191-8210).** At degree h: ordered binary trees, at most 4^h shapes, 2h-1 factors, bound C_1^h; chi at action degree h: 2(h+1)-1-3 = 2h-2 inverse differences, derivative costs h+1; poles of Theta_a in positive action
degree have order >= 2. **OK** (T8: count confirmed by homogeneity, pole orders up to action degree 7).

**F15. Hessian, (tu:tw), inverses (8211-8266).** **OK.** At a vertex with a != b: u, v odd, u-j positive and even, so j odd, v+j >= 2, \|a-b\|^{-v-j} <= 4w(a-b), w(a) = (1+\|a\|)^{-2}. The edges form a tree on the h occurrences.
Descriptions: weak compositions of at most 2h-1 into h-1 parts <= 2^{3h}; binomials <= 2^{2h}. (w*w)(a-b) <= 8\|w\|_1w(a-b): half of the sum has \|a-c\| >= \|a-b\|/2, where w <= 4w(a-b). Two marked leaves: (ax:hessian)
r^2C_2^r eps_I^{r-2}w(a-b). Only eps_I = sup\|I_a\| has to be small here. Neumann series with \|(E^j)_ab\| <= (C eps_I)^jw(a-b), restrictions only shorten the sums.
Consistency remark: h^{[r]} has 2r-4 inverse differences on r-1 edges, so at least one edge is an equality edge; the coefficient of a product of r distinct actions is zero (confirmed: no triple term in h^{[3]}).

**F16. Solving for finitely many actions (8267-8277).** Contraction I' -> R(I)-s', derivative of R at most 1/2 in l^1 and l^inf, uniform in the group. **OK.**

**F17. (tu:vac) (8279-8284).** I_a = 0, occupied labels at distance >= D_0: in every tree of degree >= 3 with both marks at a, some edge joins a mark to an unmarked, occupied leaf; bound 4(1+D_0)^{-2}. **OK.**

**F18. Field coefficients, more than one net label (8285-8360).** X_h bounds L times the numerical sum of the ordered coefficient, L = \|l\|\_1. (ax:recover); (ax:maj); exactly 2h inverse differences. **OK.**
L_+-L_- = s, both positive, so L >= 3 and L_{+-} >= L/3; averaging with weights \|l_al_b\|/(L_+L_-) gives L\|U\| <= 3 sum\|r_a\|: the angular derivative E_a costs nothing. No factor k: F_rem has no simple poles, so the residue of
(zeta-sk)F_rem at a is the q_a^2 coefficient of F_rem. Convexity of the ordering normalization (Vandermonde) and h!/prod m_i! <= number of orders of the 2h signed letters: checked.
Counts: Theta of action degree k' has 2k'+1 factors, F_rem 2h+1, minus 2 (double pole) plus 1; (B-1)W: 2h, minus 1 plus 1.

**F19. A single net label (8362-8405).** 2U(z_aI^m) = -(products with both degrees >= 3) in the coefficient of I_aI^m of (ax:primitive). **OK.** \|l_a\| <= beta_{a,-} on the shorter factor;
N(beta) = (d'/beta_{a,-})N(beta-e_{a,-}); sum over nu of N(nu)N(alpha'-nu) = N(alpha'); alpha' is the signed list of z_aI^m, so N(alpha') is the right normalization. Result (2min(j,k)+1)X_jX_k, j+k = h, j,k >= 1.

**F20. Summation (8407-8428).** Norm sup(1+h)^3t^h\|a_h\|; first delta, then t. **OK.** (ax:maj) at order h uses X_j with j <= h-1 only, and so does F19, so the induction on truncations is legitimate.
T11: the scalar system with all constants written out has X_h/X_{h-1} increasing to a finite limit (about 1.2*10^3): geometric, not factorial.

**F21. Convergence, moments, inverse (8429-8446).** **OK.** \|\|Psi_d(z)\|\|\_{A^p} <= d^{p+1}C_0^d2^d\|\|z\|\|\_{A^p}\|\|z\|\|\_1^{d-1}, the same in H^p by l^2\*l^1\*...\*l^1. For \|\|z\|\|\_1 <= 1/(4C_0) the sum over d converges for every p.
Inverse: scalar majorant Y = s+sum_{d>=3}C_5^dY^d.

**F22. From formal to actual identities (8448-8463).** **OK.** Smooth inputs with two extra moments; canonicity and momentum by density; for an arbitrary z in l^1 finite truncations z^N: actions converge in l^1, chi(I^N) -> chi(I) in l^inf, so the
rotations converge in l^1 uniformly on compact time intervals, and the Duhamel formula passes to the limit in A (an algebra). The Laurent parameter is never evaluated at an integer.

## 2. Statement-by-statement check: several separated labels (Prop. ax:separation), sign of the shift

**F23. Set-up (8475-8500).** Old labels \|k\| <= K_o-2, new labels n_i = c_i/t, eta = min(1,\|c_i\|,\|c_i-c_j\|), b_s(l) = \|l\|_1+\|q-s\|-1 with q = sum l_i. **OK.**

**F24. Holomorphy, dependence on c, remainder (8502-8510, 8555-8573).** **OK.** For \|t\| <= eta/(2K_o): \|c_i-tk\| >= eta/2, so \|t/(c_i-tk)\| <= 1/K_o and \|t/(c_i-c_j)\| <= 1/(2K_o); new and old labels never coincide.
t/(c_i-tk) = sum k^{j-1}c_i^{-j}t^j gives the span. Cauchy per ordered tensor: remainder 2C^d(2K_o\|t\|/eta)^j on the half disc. Extraction of b letters costs C_b(1+d)^b. The constant therefore depends on j and on b.

**F25. Fixed old velocities (8510-8513, 8575-8593).** **OK**, and **not used in this paper** (searched; the earlier paper used it, lines 2457-2458 and 2709-2711 of its text file). At t = 0 every mixed tree has an edge new-old and vanishes to order 2, so the linearized problem is the old one.

**F26. Vanishing order (8515-8517, 8595-8649).** Order at least b_s(l) in t, also with matched new pairs. **OK.** d_s(l) = sum l_ic_i^2-s(l.c)^2 vanishes identically only for l = 0, l = s e_i, where b = 0. All other linear terms carry
t or t^2 and keep l. 2+sum_a b_{s_a}(l^{(a)}) >= b_s(l) with (s_1,s_2,s_3) = (s,-s,s). Induction on the Taylor order, then rationality in c (poles only at c_i = 0, c_i = c_j) covers d_s(l;c) = 0. Exact tests T6, T10: no violation.

**F27. Vacant column (ax:vac), (ax:vaccol) (8536-8552, 8651-8714).** **OK**, each order recomputed: Df^(0) = 0; chi^(0) = 0, f^(0) independent of the angles because l_o.Omega is not identically zero (F15) and coefficients are analytic;
<\|f_n\|^2-\|h_n\|^2> = 1 gives f^(0) = 1, Re<f^(1)> = 0; f^(1) = -D^{-1}V/2; chi^(1) = <V f^(1)> = 0; h^(2) = -conj(U_o)^2/2; chi_n = <(D log f_n)^2+U_o^2h_n/f_n> = (A-B)/n^2+... T6: 241 coefficients exact.

**F28. Leading coefficient (ax:string), (ax:edges) (8517-8534, 8716-8769).** **OK.** (ax:edges) by induction on h; the double sum over the two cuts is a bijection with ordered triples of alternating lists; (-2)(-1/2)^h = (-1/2)^{h-1}; reversing all
differences in the middle list is an even number of sign changes. Repeated entries of one sign: distinct multiset orders, correct. For lists without old letters and without matched pairs the formula is exact (homogeneity -2h).
T1: orders 3, 5, 7. T6: 2234 coefficients with old factors U_o, conj U_o, both signs s.

**F29. kappa (ax:kappa) (8771-8805).** kappa = A-B = B-M^2 = (E-1)h = -(1/2)sum I_a^2+O(\|I\|\_inf sum I_a^2) < 0. **OK.** A = 2B-M^2 because int\|U_o\|^2 = M for all angles; sum I_aOmega_a = <\|dU_o\|^2+\|U_o\|^4>-2M^2.
Exact next term: -sum_{a != b}I_aI_b^2/(a-b)^2 (T6), of the claimed size.

## 3. Orders 3 and 5, independent computation

Method D (`nlsnf.py`, functions `U`, `chi`, `norm_coeff`): solve i W_t = -W_xx+(\|W\|^2-2M)W, i z_a' = (a^2+chi_a)z_a monomial by monomial; for z_aI^m, where the equation has no divisor, use sum_l l_a int\|W_l\|^2 = I_a. No generating function, no residues.
Method P: the paper's recursions (ax:C), (ax:F), (ax:res), (ax:recover), single-net formula. With symbolic labels (T2), a, b, c, d, e distinct, ordinary coefficients of W:

Order 3: z_a z_b zbar_c: -1/((a-c)(b-c)); z_a^2 zbar_c: -1/(2(a-c)^2); z_aI_b, z_aI_a: 0. That is, W_3 = -(1/2) sum_{a,b != c} z_az_b zbar_c e^{i(a+b-c)x}/((a-c)(b-c)).

Order 5:

| monomial | coefficient |
|---|---|
| z_a z_b z_c zbar_d zbar_e | (ab+ac+bc-(a+b+c)(d+e)+3de)/((a-d)(a-e)(b-d)(b-e)(c-d)(c-e)) = (ax:string) |
| z_a z_b z_c zbar_d^2 | (ab+ac+bc-2d(a+b+c)+3d^2)/(2(a-d)^2(b-d)^2(c-d)^2) |
| z_a^2 z_b zbar_c zbar_d | (a^2+2ab-2ac-2ad-bc-bd+3cd)/(2(a-c)^2(a-d)^2(b-c)(b-d)) |
| z_a^2 z_b zbar_c^2 | (a+2b-3c)/(4(a-c)^3(b-c)^2) |
| z_a^3 zbar_b zbar_c ; z_a^3 zbar_b^2 | 1/(2(a-b)^2(a-c)^2) ; 1/(4(a-b)^4) |
| z_b z_c zbar_d I_a | -(a-b-c+d)/((a-b)(a-c)(a-d)(b-d)(c-d)) |
| z_a z_b zbar_c I_a | -1/(2(a-b)(a-c)^3) |
| z_b z_c zbar_a I_a | (a^2+b^2+c^2-ab-ac-bc)/(2(a-b)^3(a-c)^3) |
| z_a^2 zbar_b I_a ; z_a^2 zbar_b I_b | 1/(2(a-b)^4) ; 1/(4(a-b)^4) |
| z_a^2 zbar_c I_b | (2a-b-c)/(2(a-b)^2(a-c)^2(b-c)) |
| z_c I_aI_b ; z_a I_aI_b ; z_b I_a^2 ; z_a I_a^2 | -1/((a-b)^2(a-c)(b-c)) ; -1/(4(a-b)^4) ; 1/(8(a-b)^4) ; 0 |

All denominators are products of differences of labels of the monomial, and all coefficients are homogeneous of degree -4 (that is, 2h). Shifts: chi_a = -I_a - sum_{b != a}(I_aI_b+I_b^2/2)/(a-b)^2+O(I^3); h^{[2]} = -(1/2)sum I_a^2,
h^{[3]} = -(1/2)sum_{a != b}I_aI_b^2/(a-b)^2. Action degree 3 of chi: both methods agree for all patterns.

## 4. Interfaces

### (i) What this part takes from other parts

Only definitions: gauge and sign (tu:axial) 3047; canonical = preserves d alpha, alpha = (i/2)int(Wbar dW-W dWbar) 3052-3056; ordered coefficients 3056-3064; the bracket 3823-3828. No estimate, no parameter, no property of the sequence of scales.
(tu:tw) and (tu:vac) are proved here, not assumed; there is no circular use.

### (ii) What this part supplies

| Supplied (form verified here) | Quoted at | Agrees? |
|---|---|---|
| (ax:string) for h+1 positive, h negative distinct entries | (ar:W) 1993-2000; J in (tu:W) 3157-3163 | yes |
| Psi real analytic, canonical, mass preserving, tangent to the identity on a fixed l^1 ball; ordered coefficients of Psi^{+-1}, chi at most C^d | 3051-3067, 3790-3819, 6524-6528, 7451-7474, 7579-7601 | yes |
| (tu:tw) on a small complex l^1 ball of actions; hence \|chi_j(I)\| <= C/\<j>^2 if I >= 0 and sum\<j>^2I_j is bounded (3080-3084, rechecked) | 3069-3084, 3615-3637, 3647, 3660-3667, 6508-6510, 6575-6577, 6791, 6853-6855, 7213, 7608 | yes |
| Row sums over \|a-b\| >= D of w are O(1/D) | 3622-3637 | yes |
| (tu:vac) at distance D from the support | 3075-3079, 3667-3670 | yes; at 3667 the tuning site is vacant at distance >= cQ_N, error O(Q_N^{-2}) |
| Tree expansion of h: the queried vacant label is one marked leaf, each edge between unequal labels has >= 2 inverse differences | 3130-3148 (tu:interpolation) | yes; the edge at the marked leaf stays <= CQ^{-2} for complex v near the interval, all other edges join integer labels |
| chi_n = kappa/n^2+O((K_o/\|n\|)^3), kappa = -(1/2)sum I_j^2+O(\|I\|_inf sum I_j^2) | 3118-3129 with K_o = Q^{1/4}+2: O(Q^{-9/4}) | yes; \|kappa\| >= c from I_0 = eps_0^2 |
| Remainder C_{j,b}(K_o\|t\|/eta)^j on the half disc \|t\| <= eta/(4K_o), b extracted letters | (co:next) 4161-4236 (L eta > 4K_o), (co:neutral) 4238-4252, 4569-4572, 4618-4622 | yes; T6 confirms the leading and the first correction term exactly for d = 1, 3 (both signs) and (co:neutral) for d = 2, 4 |
| Vanishing order, also for clusters of labels, matched pairs allowed | 4202-4216; (co:cluster) 4331-4377 proves the cluster form from the field equation and the representation | yes; T10 exact for three clusters of two labels |
| Universal representation: labels as variables with coincidences kept, inverse differences only between distinct labels, total weight C^{D_0} | Lemma co:gaps 4284-4293, 4312-4329 | yes |
| Vacant column f_n = 1+O(K_o/\|n\|), h_n = O((K_o/\|n\|)^2) in absolute norm | 4504-4522 (K_o = R_n^{o(1)}), 6581-6593 (K_o = K^{1/2}+2), 6826-6832 (R^{.2}+2), 7555-7565 (R_n^{1/2}+2) | yes; in each case \|n\| >= 4K_o |
| \|\|chi(I)-chi(I')\|\|_inf <= C\|\|I-I'\|\|_inf | Lemma we:basic 5183-5190; 7213-7215 | yes |
| (ax:moment) with p = 0, 1, 2 and every fixed p | 6520-6536, 7213-7220, 7592-7602, 7676-7683, 7699-7701 | yes |
| h_{I_a} = a^2+chi_a, V = 2(\|W\|^2-M_z) has zero space mean for every subset of the inputs | 3802-3819, 8871 | yes (mass identity holds coefficientwise) |
| Truncated lists rotate with the shifts of the truncated actions and solve (tu:axial) | 7604-7612, 8877-8882 | yes |

Section 10 (5193-6105) does not quote Appendix A, (tu:tw), (tu:vac) or (tu:axial); it depends on them only through Prop. ca:nf, Prop. co:row and the phases of Section 9.
Comparison with the other reports (state of 17:00 UTC): part C (its interface table) and part E (its items F1, F2, B3) ask for exactly the statements above, in this form. Parts A and G need nothing from Appendix A. Parts B and D had not yet
saved their interface lists; what the text of their sections quotes is covered by the rows for lines 1993-5190.

## 5. Parameters and constants used in this part

1. Radius of the l^1 ball: absolute (depends on C_0 only), the same for all p; in F20 first delta, then t.
2. eps_I = sup\|I_a\| small: C_2eps_I <= 1/2 and C eps_I\|w\|_1 <= 1/2 (Neumann series, contraction).
3. 0 < eta <= 1, K_o >= 2, old labels <= K_o-2; holomorphy for \|t\| <= eta/(2K_o), remainders for \|t\| <= eta/(4K_o); in Section 8: L eta > 4K_o; vacant column: \|n\| >= 4K_o.
4. C_{j,b}: depends on the Taylor order j and the number b of extracted letters, not on the ratios c, on K_o, or on the number of labels. In Sections 6 and 8 one has j, b <= d(B_N)+1 with d(B_N) -> infinity; this is covered only by
   the convention 1811-1821 (constants for fixed B are fixed first, then the starting threshold of that B). No estimate of Appendix A is uniform in b, and none is claimed.
5. kappa < 0 needs C\|I\|_inf < 1/2 (C from (ax:kappa)); with C\|I\|_inf <= 1/4 one has \|kappa\| >= (1/4)sum I_a^2 >= I_0^2/4 = eps_0^4/4.
6. C_p in (ax:moment) depends on p only.
7. Nothing here depends on n, n_0, F, U, B_N, C_N.

## 6. Attempts to break the argument

* **Resonances / small divisors.** The kinetic divisor sum p^2-sum v^2-k^2 vanishes for infinitely many quintic and higher monomials (e.g. 0+4+5 = 1+2+6 with equal squares). The construction never divides by it: (ax:recover) divides by a-b. T4: all 10
  exactly resonant sextic monomials with labels in [-2,6] have zero coefficient in H_0,...,H_4 o Psi (48 coefficients of Psi with zero divisor were used); T3: brackets with such coefficients vanish.
* **Infinitely many modes.** The number of labels never enters: sums over labels occur only through \|w\|_1, \|\|I\|\|_1, \|\|z\|\|_1. T9 (numerical): 7 modes at once, l^1 norm 0.2-1.6; the defect of the truncated chart along the flow scales as eps^3, eps^5, eps^7
  for truncation at order 1, 3, 5 (observed 2.99, 4.99, 7.00).
* **Loss of derivatives.** Possible losses: the factor l_a (absorbed, F18-F19), the factor k (absent, F18), the factor h+1 for d/dI (geometric). T11: no factorial growth.
* **Hidden dependence of the representation on the values of the labels.** The averaging weights in F18 depend on net counts only, the partial fractions on coincidences only. So the coefficient is one rational function for each coincidence pattern. This is
  what allows complex t, complex clusters, and evaluation at d_s(l;c) = 0. Tested by comparison with method D at random rational labels.
* **Fixed occupied sites 0 and k_*.** Could they multiply the leading coefficients by 1+O(eps_0)? No: at order b_s(l) the coefficient contains no old letters when q = s; the first correction contains only D^{-1}(\|W_o\|^2-M_o). Confirmed exactly (T6).
* **Zero radii.** E_a, l_a, f_n, h_n are defined by monomials; no division by a radius occurs outside F25.
* **Angle average in the residue identity.** The identity fails with the space average alone; the text uses the right average.
* **Decay 1/L instead of 1/L^2 in (tu:tw).** T8: for all label multisets of action degree up to 6 split into two clusters at distance L, the coefficients of h are O(L^{-2}).

## 7. Remarks on wording (no statement changes)

1. 8168-8175, 8556-8560: it would help to say explicitly that the representation depends only on the coincidence pattern of the labels, so that it is an identity of rational functions. Prop. ax:separation and Lemma co:gaps use this. The construction gives it.
2. 8506-8510: C_j also depends on the number of extracted variables (write C_{j,b}).
3. 8510-8513, 8575-8593: the variant with fixed old velocities is not used in this paper and could be omitted.
4. 7978 and 8047: recall at 8047 that the average includes the angles.
5. 8234-8235: the total exponent is even at most 2h-2, since one pole power survives.
6. 7738: for shifts "ordered coefficient" refers to the ordering of the actions, for fields to the signed letters; 8293-8297 gives the comparison.

## 8. Scripts (folder `part-F-scripts/`, outputs `*.out`)

| Script | Content | Result |
|---|---|---|
| `nlsnf.py`, `t1_patterns.py` | library: methods D and P in exact arithmetic | |
| `t1_orders357.py` | orders 3, 5, 7, all 4, 16, 57 coincidence patterns, random rational labels | 214 comparisons D = P; (ax:res) checked at every label; (ax:string) for unmatched lists; homogeneity -2h |
| `t2_symbolic_orders35.py` | symbolic labels: table of Section 3; chi through action degree 3 | agrees; denominators are label differences only |
| `t3_canonical.py` | brackets of W_k, conj W_k' | 680+542+800 identities through degree 4, 24 of degree 6 |
| `t4_hamiltonians.py` | H_r o Psi against (ax:C); vanishing for l != 0; exact resonances | 385+1330+1300 identities, degree 8 sample |
| `t6_large_frequency.py` | (ax:vac), (ax:kappa), (ax:string) with old fields, (co:next), (co:neutral) | 241+2234+152+30 coefficients exact, 1386 further vanishing orders |
| `t7_differential_identities.py` | all identities of F3, F4, F9 as differential polynomials through zeta^{-7} | agree |
| `t8_localisation_growth.py` | O(L^{-2}) for two clusters; (ax:C) against (ax:F) to action degree 7; sizes of coefficients | agree |
| `t9_numeric_many_modes.py` | **numerical**: chart against a time integration; actions from the period matrix | defect powers 2.99, 4.99, 7.00; actions 7.87 (expected 8) |
| `t10_clusters.py` | vanishing orders for clusters, fields and \|W\|^2 | no violation in 1839 monomials |
| `t11_majorant.py` | **numerical**: scalar majorant system with explicit constants | geometric growth |
| `t12_report_table.py` | reads the table of Section 3 from this file and compares it with method D | all 20 printed entries (4+16 patterns) agree, 120 exact comparisons |

What is proved and what is only computed: the verdict rests on the hand check of the proofs (Sections 1, 2). T1-T4, T6-T8, T10, T12 are exact but cover finitely many monomials. T9 and T11 are numerical illustrations.

## 9. Coverage

All of 7716-8806 is covered; nothing is left open in this part. Not checked by me: the arguments in the other sections that start from the statements of Section 4(ii).
