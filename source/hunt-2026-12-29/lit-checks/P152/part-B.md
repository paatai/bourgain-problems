# Part B audit (P152): TeX lines 1765-3712 of NLS-Escape-Xi-Chen.tex, Sections 4, 5, 6

*This part of the check was made by an AI agent (Grok Bot using Grok Build). No human has checked it.*

Auditor B, 29 December 2026 (16:11-17:29 UTC).
Paper: Xi Chen, "Escape of kinetic energy for the defocusing cubic Schroedinger equation on the square torus",
hexagon:2612.07792v1, 25 December 2026, 106 pp. (preprint, unrefereed, no formal proof).
Printed numbers come from compiling the TeX source. Lines refer to NLS-Escape-Xi-Chen.tex. The slow functions F, U and the
scales are those of Section 4; "for n_0 large" is always allowed.

## VERDICT: CHECKED, SMALL FIXES

I re-derived every definition, statement, proof step and estimate of lines 1765-3712 by hand. I found no error and no missing step.
One place needs a sentence of explanation (point 1); no estimate changes. The result is conditional on the inputs of section 3(i):
Lemmas 2.1 and 2.2 (Part A) and the axial facts (6.1)-(6.3), the vacant-site expansion and the tree expansion (Appendix A, Part F).
The computations of section 2 support the hand check on small cases; no mark rests on them alone.

The three most notable points (none is serious, none affects the main theorem):
1. Section 4.1, order of choices (1811-1855). Thresholds for a fixed length parameter B are fixed before the slow function F, but some
   of the estimates concerned contain F (1930, 3242, 3591-3597, 3651, 3661). Fix: say that these thresholds are uniform over all
   F with dF/d(log log x) <= 1. This is true: in each of these estimates F enters only through an upper bound.
2. Proposition 5.2(iii) is a statement about CHOSEN offsets, and the choice is really needed. My exact check over a complete small box
   found special offsets where its conclusion fails, for each of the 12 values of n tested (40 to 201; section 2, b4). At n = 80, 81,
   where I classified them, all lie on proper algebraic subsets that the proof discards, and their density falls as the box grows. So
   this is no counterexample; but the conclusion must not be quoted for arbitrary offsets. The uses I read (Part E) are for the
   chosen offsets.
3. Proposition 5.2(ii). If the cut lies below the index 2 floor(n_0/20) of the isolated site k_\*, the one surviving upper class can be
   k_\* itself (x = k_\*, D = y = 0). The statement covers this (2488-2490, 2729), and Part D allows for it ("allowing the probe", 5271-5330).

## 1. Statements

### Section 4.1, slow functions and scales (1774-1855), (4.1) line 1793, (4.2) line 1850 -- OK AFTER A SMALL FIX
Claim. U = F^{F^30} = x^{o(1)}; F and U are nearly constant on [x^{1/2},x^2] and [x/U^100, xU^100]; P_N = 2^{floor(N/F^3)},
V_N = floor(exp(N/F^5)), Q_N = 2^{floor(N/C_N)}, S_N = Q_N^{-B_N}; B_N >= U(2N)^{10000}, C_N >= (1+B_N+d(B_N))^{100}, C_{2N}/C_N in [1,11/10],
C_N = N^{o(1)}; log Q_{N/2} <= 0.6 log Q_N; (4.2) B_{N(j)} >= U(n)^{1000} for n^{1/2} <= j <= n^2.
Uses. Lemma 2.1 (809-819) for k_0; otherwise self-contained.
Checks.
- log Q_{N/2}/log Q_N = C_N/(2C_{N/2}) (1+o(1)) <= 0.55+o(1).
- s = log log x, dF/ds <= 1: F = O(log log x), nF'(n) <= 1/log n, variation of F on [x^{1/2},x^2] at most 2 log 2. log U = F^30 log F has
  s-derivative <= C F^29 log F, and [x/U^100, xU^100] has s-length about 200 log U/log x, so log U varies by o(1).
- (4.2): B is nondecreasing and U(x)^{1000} <= B is imposed at the block containing floor(sqrt(x)/2).
- Order of choices is acyclic: small amplitudes; graphs and k_0; for each fixed B the patch, constants and threshold; the schedule of B_N, C_N;
  F below all required upper bounds; n_0 last (this gives the lower bounds on F).
Fix. Add: "The thresholds for fixed B are taken uniformly over all F with dF/d(log log x) <= 1; in the estimates with constants
depending on B, F occurs only through upper bounds." Reason: (4.4) and 3242 need F^{20} = n^{o(1)}, uniform for F = O(log log x);
3591-3597, 3651 and 3661 need F^3 (B+1)d(B) << C_N, an upper bound on F implied by B_N >= U(2N)^{10000} and C_N >= B_N^{100}.
Lower bounds on F (such as F^2 > 693 below) do not involve B.

### Section 4.2, lists, costs, counts (1857-1978), (4.3) line 1913, (4.4) line 1930, (4.5) line 1950 -- OK
Claim. A copy consists of 13 core sites with signed moments p_e-p_i', g_e-g_i' and d(B_N) tuning sites with moments p_i', g_i'. Signed lists of
cost <= nF^20 number at most exp(n^{1-1/200}); their tuning contributions and core targets are at most exp(n/U^{500}).
Uses. (2.3) line 675 (parity), rows and copies of Section 2.2, (4.1), (4.2).
Checks.
- Packet charge 1, moments p_e, g_e; p_e = g_e mod 2 because q^2 = q mod 2.
- Costs (4.3) against (8.1) line 4102: 0.3 < (log 2)/2; 1/5000 < 1/1000; 0.97 < 0.98; Q^{B/2} * 2Q^{-B} = 2Q^{-B/2}; 0.02 < (log 2)/20.
- (4.4): at most C j^20 positions at index j, each of cost >= j^{0.99}, so the support lies in j <= n^2. Part j <= n^{1/50}: C n^{21/50} positions,
  at most n^2 counts each. Rest: at most n^{1-0.99/50}F^20 occurrences with O(log n) bits.
- (4.5): j < sqrt n is trivial; j >= sqrt n: B log Q/2 <= nF^20 and (4.2) give log Q <= 2nF^20/U^{1000}. Core targets: j <= 5000nF^20F(j) <= nF^23
  and log Q <= Cj/B^{100}.

### Section 5.1, core set (1992-2050), (5.1) line 1997, (5.2) line 2009 -- OK
Claim. There is an open set of 13-entry lists near the cone s.c = s.c^2 = 0 with distinct nonzero entries, W(c) != 0 and sum s_a/c_a != 0,
away from the leading first coordinates of the classes and from k_*.
Uses. Nothing outside; (5.1) is the case of (A.13) line 8519 needed later.
Checks. Five entries: moments 0, reciprocal sum -97/60, contributions -1/36, -1/18, -1/36, total W = -1/9. Insertion of (x+u, x): interior ratio
(1/2)(1/(x-p)-1/(x-v)), end ratio 1/(2(x-p)), each old vertex in two half terms, so the 1/u coefficient is W(c) sum s_a/(x-c_a). Jacobian of the
two adjusted coordinates is 2(c_b-c_a) up to sign. Four insertions give 13 entries. The dilation avoids finitely many orbits under multiplication by 2.

### Section 5.2, two integer directions (2052-2209), (5.3) line 2062, (5.4) line 2184 -- OK
Claim. For J >= 1 there are independent integral null vectors u, v in V = s^perp, orthogonal for q, of size (2+J)^{O(1)}, the line of u meeting the patch,
such that for l not in Zs, |l|\_1 <= J: l.u != 0; 2 sum l_i u_i^2 != (l.u)^2 unless l = as+2e_i; sum l_i z_i^2 is proportional to (l.z)^2 on <u,v>
only for l = as+re_i, with ratio 1/r. There are integral null u', v' orthogonal to u, v with q(u',v') = 1. Then
k = p 1 + u' + (g-p^2)/2 v' + z_1 u + z_2 v has signed moments (p, g).
Uses. Patch of 5.1; J = ceil(U(n)^50); (4.1), (4.5).
Checks. Basis a_i, b_i, Gram matrices, triangular correction to q = 2x.y. A form vanishing on the cone is a multiple of q. diag(l_i-as_i) has rank <= 1
on s^perp, hence <= 3 nonzero entries, hence <= 1 (the others are free since some entry vanishes). Passage to planes through a third null vector.
Product of O((2J+1)^13) nonzero polynomials of bounded degree on a rational grid. u', v' by a unimodular change (Tx, T^{-t}y) and Bezout.
q(1) = 1 and 1 is orthogonal to V, so s.k = p, q(k) = p^2+(g-p^2) = g. The first three terms of (5.4) are o(P_N); the two z-intervals have length
\>= P_N/n^2 and are fixed before targets and offsets.

### Lemma 5.1 (2224-2481), (5.5)-(5.8) lines 2233, 2298, 2313, 2339 -- OK
Claim. R = 2^N, X integral, v(X) = N+O(1), |X| ~ R, T | X a power of 2 with log_2 T = (1-o(1))N, Q = az^2+bz+c and t (degree <= 1) integral with
coefficients 2^{o(N)}, alpha -> 0, 1/alpha = N^{o(1)}. On an interval of length 2^{alpha N} the fraction of z for which V^2 = Q(z)+2Xt(z) mod T^2 has a
solution |V| <= CR is at most 2^{-alpha^9 N} if (i) a != 0, v(a) <= alpha^12 N, and disc Q != 0 or t != 0 at the double root; or (ii) a = 0, b != 0; or
(iii) a = b = 0, v(c) <= alpha^3 N, slope of t nonzero of valuation o(N); or (iv) Q = C_1 t^2, C_1 a nonzero rational nonsquare of height 2^{o(N)},
slope of t nonzero of valuation o(N).
Uses. Nothing outside (elementary 2-adic analysis).
Checks, with f = Q+2Xt:
- Interpolation: values of valuation > v+dr lie in at most d classes mod 2^{r+1}.
- Square roots exist iff v(f) is even and the odd part is 1 mod 8; every V agrees with a branch to precision 2 log_2 T - 1 - v(f)/2.
- (i) v(Delta) = o(N) or N+o(N). (sqrt f)'' = -Delta/(4f^{3/2}) gives (5.7); the polynomial f^{3/2+k}[u^k]f^{-3/2} has degree <= k and leading
  coefficient binom(-3,k)a^k; hence (5.8). H = ceil(1.4/alpha) or ceil(0.45/alpha). Higher terms of the divided difference gain >= alpha N/2;
  replacement precision (2-H alpha-o(1))N exceeds (5.8). Determinant: (lower bound of valuation - log_2 of size)/N tends to
  1.4-1.4^2/200-1 = 0.3902 or 0.45-0.45^2/200 = 0.4490, both positive, so at most H points per branch and class.
- (ii) v([u^h]sqrt f) = w/2+h(u_0-w)+O(h(1+alpha^6N)), H = ceil(1.4/(alpha+(u_0-w)/N)), margin again 0.3902.
- (iii) H = 1, first coefficient of valuation N-O(1+alpha^3N) at least; V_2-V_1 would have valuation > N+O(1).
- (iv) V = +-(sqrt(C_1)t+X/sqrt(C_1)) mod 2^{(2-o(1))N}; two points of one sign give a rational whose square is (t_2-t_1)^2/C_1, so C_1 would be a square.
- Total fraction C H(2^{-alpha^2N/100}+2^{-floor(alpha^7N)}) <= 2^{-alpha^9N}.

### Proposition 5.2 (2531-3026), (5.9)-(5.15) lines 2503, 2507, 2552, 2574, 2620, 2718, 2753 -- OK
Claim. The offsets and core positions can be chosen, for any rule for the targets depending on earlier fixed labels of index < N/4, so that:
(i) positions are distinct and separated by N^{-100}P_N in a core block; (ii) one output: x^2+y^2 = G+D leaves either one upper class with count 1
(x = xi_v, y^2 = Y_v^2+D) or D = y = 0 with |x| <= exp(2j_0) or x an extra core site; (iii) two outputs with heights divisible by
2^{floor(n/2-100n/F)}: either g = p^2 and the sites have first coordinates xi_h, p and heights Y_h, 0 in either order, or h is the head of a row e,
(p,g) = (p_e,g_e) and the sites are its donors, possibly with heights exchanged.
Uses. Lemma 2.1 (809-819); Lemma 2.2 (1035-1112) including its last assertion; (2.3) line 675; (2.6) line 1141; rows (i)-(v) (686-719); v_2 of
leading components (741-747); offsets as integral forms in neighboring parameters (790-801); (4.1)-(4.5); (5.3), (5.4); Lemma 5.1.
Checks, set-up.
- Cut: at most CFU^2 <= U^4 upper occurrences, excluded length O(U^4 log n).
- Tests (5.13) against grids of log-length >= cj_0/F^5 >= cF^15 rn >= cF^15 n/U^2. Dependence of the targets on parameters is removed by enumerating them.
- Zero probability d/M for a nonzero polynomial of degree d on grids of length >= M.
Checks, (i). Slope of a position in z_1 is a nonzero integer by (5.3); failure C N^{-98} per pair, C N^{42} pairs.
Checks, (ii).
- Nonwhole upper core: sum l_iz_i^2 = (l.z)^2 on its plane, so l = as+e_i; two such cores give a mixed term; coefficient 2x' of the extra site forces x' = 0.
- Upper classes: (sum c_id_i)^2 = sum c_id_i^2 and (x_0+sum c_iX_i)sum c_id_i = sum c_iX_id_i; Lemma 2.2 gives all c_i = 0, or one count 1 and x_0 = 0.
- (5.14): the left side is O(2^{j_0}n^{-10}) and divisible by 2^{floor(j_0)-2}, hence 0; without a surviving class y^2 = D, impossible for D != 0 as
  |D| = 5\*4^k or 24\*4^k.
Checks, (iii) (alpha = F^{-9}, N' = floor(n/2), T = 2^{min(v(X), floor(n/2-100n/F))}).
- V^2 = X^2+2Xt+Q+4y_1y_2 with t = d-p, Q = (d-p)^2+2(g-p^2).
- Losses per test: 2^{-alpha^9 N'}, O(2^{-c alpha^20 n}) for valuations, exp(-cn/F^5) for ends of lines; at most exp(n/F^{900}) tests. Summable.
- Nonwhole upper core: quadratic part 2 sum l_iz_i^2-(l.z)^2. Not proportional to t^2: 5.1(i). Proportional: l = a_0s+re_i, ratio 2/r-1; negative for
  r != 0,1,2: 5.1(iv); r = 1: g = p^2. l = a_0s+2e_i: Q = 2(d^2+g_1)-(d+p_1)^2-4(d+p_1)f, so 5.1(ii), or 5.1(iii) if d+p_1 = 0; the quadratic part of
  d^2+g_1 is nonzero since rows have zero signed sum of leading first coordinates and X_h != 0.
- Whole upper cores: at most one at steps >= 0.8n, since 2\*0.776 > 1.06. No row through h: disc_d Q = -8(g-p^2), 5.1(i) unless g = p^2.
- Row through h, offsets r+z, r-rho z, r, d = r+kappa z. Sign +1: slope -4p_1 in r (5.1(ii)); if p_1 = 0, Q = ((kappa-1+rho)^2+4rho)z^2+2g_1, 5.1(i) for
  g_1 != 0; for g_1 = 0 and h a donor Q/t^2 is a nonsquare, 5.1(iv); the survivor kappa = 0, p_1 = g_1 = 0 is the actual row. Sign -1: slope
  4(kappa-1+rho)z in r (5.1(ii)), except kappa = 0, rho = 1 with Q = -4z^2+2g_1-p_1^2, t = 2r-p_1 (5.1(iii)).
- Recovery: factor V^2-(X+d-p)^2, or V^2-V_0^2 with V_0 the donors' difference; one factor has valuation o(n), the other must vanish.
- Final choice: total failure probability < 1, finite products, diagonal subsequence.

### Section 6.1, vacant frequencies (3040-3152), (6.1)-(6.4) lines 3047, 3069, 3076, 3109 -- OK (given Appendix A)
Claim. |chi_j| <= C/\<j>^2 for actions with bounded second moment; Q^2 chi_{Qv} = kappa v^{-2}+O(Q^{-1/4}) in C^p on ratio intervals away from occupied labels,
-C <= kappa <= -c < 0.
Uses. (6.1)-(6.3), the vacant-site expansion (A.14) line 8544, the tree expansion with two inverse differences per unequal edge (Appendix A).
Checks. Integration of (6.2) along the segment. Labels |j| <= Q^{1/4}: remainder (Q^{1/4}/Q)^3 Q^2 = Q^{-1/4}; kappa = A-B = <|U_o|^4>/2-M^2 =
-(1/2) sum I_j^2 to leading order, bounded away from 0 by I_0 = eps_0^2. Omitted labels: mass C Q^{-1/2}, edge at the marked leaf costs C Q^{-2}.
First moments of cores are small when F^2 > 693.

### Section 6.2, tuning patch (3154-3233), (6.5) line 3157 -- OK
Claim. For each B an even d(B) = 4k and an open patch of the hypersurface sum t_iv_i^{-2} = 0 with J(v) != 0, sum t_iv_i != 0, away from cores and classes, and a
grid direction in each quadruple with nonvanishing derivatives.
Uses. 5.1; dilation by powers of 2.
Checks. Start (1,-1): J = 1, first moment 2. Insertion residue J_old sum t_i/(x-v_i), in both sign orders. K = 2B+10, theta = 1/(32(K+1)),
gamma = theta 2^{-K-5}, k >= 4, k gamma > K+3. u = (b,b,-a,-a), a = v_1-v_2, b = v_3-v_4, preserves both signed moments; derivatives
(-1)^m(m+1)! sum t_ju_j^mv_j^{-m-2}, not identically zero because of the pole at v_1 = 0.

### Section 6.3, integer targets (3235-3325), (6.6) line 3240, (6.7) line 3304 -- OK
Claim. Centers can be chosen so that a zero horizontal sum of cost <= NF(N)^10 with highest uncancelled tuning block N is impossible when all fixed nonzero labels have
index < N/4; the grid (6.7) is integral and keeps p_i', g_i' fixed.
Uses. (4.1), (4.4), (6.5); labels of index < N/4 only.
Checks. Sublevel bound C_B sqrt h (at a critical point the second differential is a multiple of diag(t_iv_i^{-4}), of rank >= d-2 on the tangent space).
omega = exp(-N^{1-eta_0/2}), failure C_B omega^{1/6} against exp(O(N^{1-eta_0})) tests; smaller blocks O(N^2Q_{N/2}/Q_N). J = least power of 2 >= omega^{-2}
divides Q. Separations Q omega^{1/3}/2 between copies and c_BQ within a copy.

### Section 6.4, approximation on the grids (3326-3463), (6.8) line 3334, (6.9) line 3363 -- OK
Claim. For every admissible background each copy has a grid point with |sum t chi| <= Q^{-2B-4}.
Uses. (6.4), (6.7), (4.1).
Checks. j = floor(log_Q|xi|) <= K differencing steps with H = Q^theta; lambda in [Q^{-2+theta/3}, Q^{-7/8}]; bound Q^{-theta/6+o(1)}, after at most K squarings
Q^{-gamma}. Smoothing at h = Q^{-2B-5}, hQ^K = Q^5; middle range Q^{K-k gamma} <= Q^{-3}; continuous average >= c_B/w. Result Q^{-2B-7}.

### Section 6.5, Proposition 6.1 (3465-3711), (6.10)-(6.13) lines 3472, 3502, 3506, 3605 -- OK
Claim. For all terminal class actions and controls there are weights lambda_i >= 0 with sum 1 for each (e,l), grid choices and terminal amplitudes with (6.11), (6.12); active
tuning radii are S_N(1+O(Q_N^{-1/2})); lambda_i and the nonclass terminal amplitudes depend continuously on the data.
Uses. (3.1) line 1206, giving (T_nA_n)^{-1} <= (2/eps) sqrt(h_n) g_n; (3.2) line 1228; (6.2), (6.3), (6.8); (4.1)-(4.3); separations of 6.3.
Checks.
- At most N^2 Taylor coefficients, N^4 copies for m+1 colors, open stars of one color disjoint, denominator >= 1/2, lambda_i > 0 => kappa_i = 1 => sigma_i = 1.
- log|b_i| <= -(1-12/1000)n/F+d_0 log P_N+(B+1)d log Q_N+O_B(1+log n) <= -0.98n/F.
- Contraction constant C|I|_inf(1+dQ^{-9/10}+d_0P^{-1}+R^{-1}) < 1/2.
- Starting discrepancy <= S_N^2Q_N^{-1}: old equations C d N^{21}S^2Q^{-2} plus core mass CN^{21}exp(-cN/F); new equations Q^{-2B-3}, P^{-2}+n^{10}/R_n,
  N^{21}S^2Q^{-1.8}, S^2Q^{-2} and N^{42}S^4.
- Total later change <= 3S_N^2Q_N^{-1}. Amplitudes vanish before a grid choice changes; uniform tails give continuity and the limit N -> infinity.

## 2. Exact computations (part-B-scripts/)
All arithmetic is exact (integers, fractions, sympy rationals). They support the hand proofs on small cases and are not proofs of the asymptotic statements.
- b1_core_patch: the five-entry example; the insertion residue for lengths 1->3, 3->5, 5->7; an explicit rational 13-entry cone point with W != 0 and
  nonzero reciprocal sum.
- b2_plane (J = 3 and J = 5): u, v, u', v' built by the paper's recipe. All l with |l|_1 <= 5 (62,257 up to sign, both signs tested) satisfy (5.3) and the
  plane property; exceptional l have ratio exactly 1/r. Moments of (5.4) correct in 2,000 random cases.
- b2_special_u: genericity of u is needed. For a cone point with small half-integer entries, l.u = 0 for 83 of the 11,284 l with |l|_1 <= 4 (up to
  sign), and the second inequality of (5.3) fails in 8 cases.
- b3_congruence: interpolation principle (7,200 cases); all square roots mod T^2 for T = 2^4,...,2^7 and v(f) <= 2 log_2 T-4; the coefficient identities
  for k <= 8, h <= 7; binom(-3/2,j), j <= 30; divided differences; v(binom(1/2,h)), h <= 300; the discriminant identity. Sample counts for N = 40, |V| <= 4R:
  at most 3 of 16,384 z pass in the examples of (i)-(iv), and all pass for Q = t^2.
- b3_extra: with t' = 0 (Q = 1, t = 5) no z passes for |V| <= 4R, but all 4,096 pass for |V| <= 8R, because the root is 1+5X. So t' != 0 is needed in (iii).
- b4_two_outputs: the algebra of (5.15) and of the row cases; the ratios of all rows for n = 40, 41 are exactly 1, +-3/2, +-5 and reciprocals, and the
  numerators 5, 33, -15, 45, 5 / 5, 28, -20, 21, -19 are nonsquares. Toy check of (iii) with one row through h at n = 40, for 7,978 RANDOM offsets (r,z):
  only the donors of the row occur, and only for h = head, sign +1, p_1 = g_1 = 0.
- b4_box: the same toy check for ALL (r,z) with 1 <= r <= 20, z = den*k, 1 <= |k| <= 6 (322,560 configurations). Besides the donors (15,360) and the pair g = p^2
  (1,032) there are 444 other solutions. So the conclusion of (iii) fails at special offsets.
- b4_density: what these other solutions are (solver cross-checked against brute force on 53,760 configurations, no difference).
  - Growing n, fixed box: those with Q(r,z) not a square occur at n = 40, 41 (40 and 32) and never for n = 50,...,201. Those with Q a square persist
    (216 for n = 80, 120, 200; 172-176 for n = 81, 121, 201).
  - At n = 80, 81 each of them has Q = 0 or lies on a curve Q = t^2/c_0^2 with |c_0| in {1/5, 2/3, 3/2, 7/5, 5}. This is what the leading-order equation gives:
    V = c_0X+c_1 with c_1^2 = Q, c_0c_1 = t.
  - Growing box: the density falls from 1.7e-3 to 1.3e-4 (n = 80) and from 1.3e-3 to 1.0e-4 (n = 81) when both sides grow by a factor 8. No line is exceptional:
    at most 8 of 80 values of r, at most 2 of 48 values of z.
  - For a row through h, Q = C_1t^2 holds identically in (r,z) only for sign +1 and p_1 = g_1 = 0: C_1 is a nonsquare when h is a donor and a square
    when h is the head and rho != 1, which is the actual row. For the head with rho = 1 the actual row has t = 0, Q = 4z^2 instead. It never
    holds for sign -1. This agrees with the case analysis of the paper.
  Conclusion: at n = 80, 81 the exceptional offsets lie on proper algebraic subsets, which the proof discards through Lemma 5.1 and the valuation bounds;
  the remaining accidental ones at n = 40, 41 belong to the small fraction that Lemma 5.1 allows.
- b5_tuning: moments along the grid direction; derivative formula for m <= 8 and nonvanishing for m <= 60 at an explicit quadruple; residue of J for d = 2->4 and
  4->6; rational patch points for d = 4, 6, 8, 12 with tangent rank d-2; the exponent inequalities of 6.4 for B = 1, 2, 5, 20, 100, 1000 (for all B by hand).

## 3. Interface
(i) Taken from other parts, with the hypotheses needed
- Lemma 2.1 (809-819): for at most k_0(m) classes of index >= m the offset projection is that of a forest of O(k_0^2) rows with only (2.2) imposed; at most
  k_0(m) rows of index >= m are acyclic. Needed for up to U^5 classes, with U^{100} <= k_0.
- Lemma 2.2 (1035-1112): offset squares independent; the two identities allow only a zero list or a single count 1 with x_0 = 0; an offset outside a row is
  independent of the two row parameters, also with an isolated class adjoined. I re-read its proof: correct.
- (2.3); (2.6) with |D| in {5,24} times powers of 4; rows (i)-(v); |l| ~ R_n and v_2(l) in [floor(n/2), floor(n/2)+3]; polynomially bounded integral offset forms.
- (3.1), (3.2) and profile coefficients bounded polynomially in n, with |l| <= n^{10}.
- Appendix A: (6.1)-(6.3); ordered coefficients <= C^d; (A.14) with remainder O((K_o/|n|)^3); at least two inverse differences per edge joining unequal labels.
(ii) Supplied, in the form verified, and where it is quoted
- (4.1), (4.3), (4.5), (4.2): 4096-4121, 4441-4442, 4973-4974, 5423. Consistent.
- (5.1), (6.5): 4176, 4243-4252, 8533. (5.4), (6.6): 4480-4496 (cost <= 100 log P+dB log Q, fixed labels of index < N/4, as required). Consistent.
- Proposition 5.2(ii): 4445-4465 (x = y = D = 0, p_0 = 0, |g_0| = |Delta| <= exp(sqrt(n+O(1))), cut in [n/4,n/3]); 5271-5330 (parameter m = max(n_0,floor(n/20)),
  rm = 10 max{m/U(m),u}, u <= b/F(b)^{2000}, so U^{-2} <= r <= F^{-80}; budget nF(n)^{10} <= mF(m)^{20}); 5545 (parameter j, cut in [j/4,j/3]). Consistent.
- Proposition 5.2(iii): 6389-6410 (errors e^{sqrt l}, horizontal mark, divisibility 2^{floor(j/2-100j/F(j))}) and 6440-6480 (g = p^2 with exchanged heights is the
  glancing pair; donors with exchanged heights). Consistent.
- (6.10)-(6.12): 4147, 4249, 4625-4632, 4777-4785. (6.10) equals 2 (8.10)(8.5). Consistent. The separations of 6.3: 4588-4592.
- Proposition 6.1: 5010-5018, 7200. Consistent.
- (6.1), (6.2) and |chi_j| <= C/\<j>^2 (facts of Appendix A with labels in Section 6): 6743, 6791, 6853-6855, 7605-7608, 8881, 8917. Consistent.

## 4. Parameters and inequalities used (compatible for n_0 large)
1. dF/d(log log x) <= 1; F = O(log log x); F(n_0) large, e.g. F^2 > 693.
2. U = F^{F^30} = x^{o(1)}; U^{100} <= k_0.
3. B_N >= U(2N)^{10000}; B_{N(j)} >= U(n)^{1000} for sqrt n <= j <= n^2.
4. C_N >= (1+B_N+d(B_N))^{100}; C_{2N}/C_N in [1,11/10]; C_N = N^{o(1)}; constants for fixed B are N^{o(1)}.
5. (B+1)d(B)/C_N << 1/F^3 << 1/F.
6. eta_0 = 1/200; omega_N = exp(-N^{1-eta_0/2}); J = least power of 2 >= omega_N^{-2}; J | Q_N.
7. (ii): U^{-2} <= r <= F^{-80}, budget nF^20, gap 100 log n, F^20 rn <= j_0 <= 2F^20 rn or j_0 in [n/4,n/3].
8. (iii): budget 1.06n/F, errors exp(n/F^{1000}), alpha = F^{-9}; alpha^9, alpha^12, alpha^20 = F^{-81}, F^{-108}, F^{-180}, all larger than F^{-900};
   intervals n/(2F^9) below grid lengths cn/F^5; 2*(0.97*0.8) > 1.06.
9. K = 2B+10, theta = 1/(32(K+1)), gamma = theta 2^{-K-5}, d = 4k, k >= 4, k gamma > K+3, h = Q^{-2B-5}.
10. m <= N^2 Taylor coefficients, m+1 <= N^4 colors, mesh Q^{-2B-6}, star bound Q^{-2B-3}.
11. Cost margins 0.3 < (log 2)/2, 1/5000 < 1/1000, 0.97 < 0.98, 1/2 for tuning sites, 0.02 < (log 2)/20.
12. Order: small amplitudes; graphs, k_0; per-B data and thresholds; B_N, C_N; F; n_0.

## 5. Attempts to break the argument
- Uniformity in n: vectors u, v, u', v' and all line directions have size exp(n^{o(1)}); all probability bounds are summable in n, with sum -> 0 as n_0 -> infinity.
- Targets depending on the parameters being varied: removed by enumeration; core intervals are fixed before targets and offsets.
- Unlisted resonances in (iii): see b4 above. The only identities Q = C_1t^2 with C_1 a square are the pair g = p^2 and the actual row.
- Case list of (iii): several nonwhole cores, r = 2 with d+p_1 = 0, rows through h with either sign, rho = 1 where t vanishes identically: all covered.
- Order of choices B, C, F: see point 1.
- Sums over infinitely many blocks in Proposition 6.1: later changes sum to 3S_N^2Q_N^{-1}. Discontinuity of grid choices: hidden by the cutoffs.
- Small divisors in the fit: only K_i is divided by; it is bounded below on the patches for fixed B.

## 6. Remarks (not needed for correctness)
- 2641-2642: "the sum tends to zero with n_0" means as n_0 -> infinity.
- 3510: the proof gives the radius S_N(1+O(Q_N^{-1})) (3692-3694); the stated O(Q_N^{-1/2}) is weaker and is the form used at 4778.

## 7. What was read
My part (1765-3712) completely. Outside it: 1-1764, 3713-5680, 6290-6620, 6735-6860, 7140-7300, 7590-7615, 7716-8806, 8865-8930.
Not read: 5681-6289, 6621-6734, 6861-7139, 7301-7589, 7616-7715, 8807-8864, 8931-9199. A search for the labels of Sections 4-6 finds no reference in these lines;
a use without a label would not be found this way.
