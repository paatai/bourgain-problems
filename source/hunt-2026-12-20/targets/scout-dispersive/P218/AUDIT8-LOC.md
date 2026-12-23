# P218, audit of Section 14 (Theorem H): the localization hypothesis; d = 1 and every eps != 0

Status: complete (22 December 2026, 18:46 UTC). **Verdict (Section 8): VALID WITH MINOR FIXES.** No error and no gap in the proof; five places of the text must be completed.

Audited text: `audit8/CONSTRUCTOR5-section14-localization-hypothesis-frozen-1830.md`,
sha256 6d90359b9b91784d9037feb9bfa3b2d63e61ead4a38782a9f6ab1856e7e8a88b (checked).
Read with it: Sections 11, 12, 13 (`audit5/CONSTRUCTOR5-section11-frozen-1623.md`, `audit7/CONSTRUCTOR5-section12-frozen-1732.md`,
`audit8/CONSTRUCTOR5-section13-all-powers-frozen-1830.md`), Lemmas 1 and 2 and the parts of Sections 2, 5, 10 that they use,
`papers/p218-eigenvalues-anderson-model-nonresonance.tex` (bf9d1e51..., "eigenvalue paper" below), AUDIT7.md.
Not read: the other audits of Sections 12 and 13.
Scope: only what changes when "|eps| <= eps_0" is replaced by (Loc). The proofs of Theorems E, F, G themselves are not audited here.
Written by an AI agent (hostile referee). No human has checked this audit.

## 1. Claim as stated

H = eps Delta + V on l^2(Z^d); V_x independent, densities <= D_0, |V_x| <= V_*, not necessarily with the same law.

(Loc) There are C, mu > 0 such that for every cube {|x|_inf <= R} and every ring {R < |x|_inf <= R'} the real normalized eigenfunctions of H_Lam satisfy
E sum_n |psi_n(x)||psi_n(y)| <= C e^{-mu|x-y|} for all x,y in Lam.

**Theorem H.** (a) Let d >= 1, eps != 0, lam != 0, and let (Loc) hold. Then Theorem F (tori of full dimension) and Theorem G (every power p >= 1) are true for this eps; in (i) the exponents are
multiplied by nu := min(mu,4)/4. Theorem E is true with |psi_n(x)| <= R_m^C e^{-4nu|x-x_n|}.
(b) For d = 1 (Loc) holds for every eps != 0 (Lemma 42). So for d = 1 Theorems E, F, G are true for every eps != 0 and every lam != 0.

## 2. Does it answer the question?

Bourgain, *Illinois J. Math.* 50 (2006), p. 183-184: "Take the one-dimensional case d = 1, and consider the nonlinear lattice Schroedinger equation
(1.1) i q_j' + V_j q_j + eps(q_{j-1}+q_{j+1}) + delta q_j|q_j|^2 = 0, where {V_j | j in Z} is a random potential. More generally, one can consider models with finite range interactions ... (1.2)".
"(b) Suppose eps != 0 in (1.1) and (1.2). Construct - time periodic solutions (1 dimensional tori), - quasi-periodic solutions (finite dimensional tori),
- almost-periodic solutions (on a full set of frequencies)."
The last words are explained in Theorem 1.1 on the same page: "invariant tori of full dimension (i.e., almost periodic solutions on the full set of frequencies)".

- **(1.1), third item: yes, in the strongest reading.** Theorem H(b) with p = 1 gives, for every fixed eps != 0 and almost every V, tori of full dimension: one independent frequency and one
  positive action for every eigenfunction of H. (The signs are different: replace V, eps, lam by -V, -eps, -delta. The class of the laws does not change.)
- The laws: Bourgain says only "random potential". The theorem needs independent V_j with bounded densities on a bounded interval. Bernoulli potentials are not covered.
- **(1.2) is not covered** (general finite range interactions; only on-site powers are treated).
- For the sheet's question (Bourgain-Wang 2008) nothing changes: it asks for small eps.

## 3. Step-by-step check

### 3.1 Where smallness of eps is used (order, question 1)

1. **Places with |eps| <= eps_0. OK.** I went through Sections 11, 12, 13 line by line. The condition occurs in the statements of the theorems and in the remarks (11.9, 12.9 remark 2, last remark of
   Section 13), and is used only through Lemma 2, i.e. (G1), and through (P2)-(P4) for statement (i). The earlier parts that these sections use (Lemma 5, Lemma 5', (2.1)-(2.3), (10.1), (10.5),
   the formula in Prop. 15, the method of Lemma 17, the limit in Section 5) contain eps only in constants C. The other smallness conditions of the old text (Lemma 3, Lemmas 13, 14, injectivity in
   Section 10) belong to Theorems A-D and are not used for E, F, G.
2. **Lemma 2. OK.** q <= e^{-5} is used only in its last inequality (q e^4 <= 1); 2d|eps| <= 1 only for I = [-V_*-1,V_*+1]. With I = [-V_*-2d|eps|,V_*+2d|eps|] the proof is valid for every eps != 0.
3. **(Loc) => (G1_nu). OK.** 4nu <= mu; Chebyshev for each pair: probability <= |B_m|^2 C R_m^{-2d-2} <= C R_m^{-2}, summable with sum <= C L^{-2}. Only the rings B_m are needed, not Bh_m.
4. **Is the list of 14.2 complete? Nearly.** I made a list of all exponentials of a distance, of ell_m, of a weight (`audit8-loc/t0_exponentials.txt`, 70 lines) and compared it with 14.2.
   Every inequality is of one of two kinds: (a) between exponentials of distances: homogeneous in nu; (b) an exponential e^{-c nu ell_m} or e^{-c nu R_m} against powers of R_{m+2}, rho_{m+2}: this is the relation
   rho_{m+2}^{-C} <= exp(nu ell_m/10), true for R_m >= (10 C A^{2beta}/nu)^{2/(1-beta)}. Additive constants give at most e^{4nu} <= e^4, and sums over x give C(d) nu^{-d}; both are absorbed in R_m^C. So **all of
   them survive.** Not in the list, but needed (all are of the same kind):

| Place (line of the frozen file) | Old | New |
|---|---|---|
| Lemma 20(b), used only for the density of S in Theorem E (Section 11, l. 48) | C log R_m | (C/nu) log R_m |
| Lemma 28(c), third case (Section 12, l. 53) | e^{-R_m/2} | e^{-nu R_m/2} |
| Prop. 30(e), contribution of the part A of the quartic term (Section 12, l. 117) | R_m^C e^{-ell_m} | R_m^C e^{-nu ell_m} |
| Lemma 31(b), Prop. 33: T_{la} for inactive a (Section 12, l. 150, 157) | e^{-ell_{m+1}} | e^{-nu ell_{m+1}} |
| Lemma 35(a), hopping from Bh_m to its complement (Section 12, l. 229) | R_m^C e^{-R_{m-1}} | R_m^C e^{-nu R_{m-1}} |
| Lemma 35(b): e^{-mu_1 R_m} <= delta, delta^{1/2} against (P4) (Section 12, l. 230) | mu_1 from (P2) | mu_1 depends on mu; L_1(V) too |
| (v) for phi_n (Section 12, l. 233) | rho_m^{-1} <= exp(ell_{m-1}/10) | rho_m^{-1} <= exp(nu ell_{m-1}/10) |
| Section 13, size of X_D, parts A_1, (c2) (l. 96, 98, 125) | e^{-ell_m}, e^{-ell_{m+1}}, e^{-ell_{m+1}/2} | the same with nu |

5. **The other entries of 14.2. OK**, each one checked in its proof: Lemmas 20(a), 21, 22, 23, 25, Prop. 26 (Section 11); Lemma 28, (E_m)(b), (12.4), Prop. 30(d), Lemmas 31, 32, Prop. 33, Lemma 35 (Section 12);
   (13.4), (13.6), Lemma 39 (Section 13). Two examples. *Lemma 32:* |psi_a(x)|/w_{m+1}(a) <= R^C exp(-4nu(d^+-1)-nu(ell_{m+1}-d^+)) <= R^C e^{-nu ell_{m+1}}, because -4d^+ + d^+ <= 0.
   *Class (C) in Lemma 31:* the gain e^{-nu ell_{m+1}/4} must beat (r_f/r)^2, a fixed power of rho_{m+1}^{-1}: this is the scale relation.
6. **Price.** nu enters only in L_0, L(V) and constants. L_0 grows by a factor of about nu^{-2/(1-beta)} (nu^{-4} for beta = 1/2). So the amplitudes get much smaller; no statement changes.

### 3.2 (P5), (P2)-(P4) and the hypothesis (L) (question 2)

7. **(P5) for every eps != 0, for pairs of intervals and for non-identical laws. OK, directly.** Theorems "linear forms" (iv) (`thm:linear`, s < 1/4) and "finite volume" (iii) (`thm:finite`, s < 1/(m^2+m+1)) assume only
   (D): V_x independent, densities <= rho, bounded support, laws may depend on x; Lam finite and L_0-regular. The paper says: "No localization is assumed here, and d and eps != 0 are arbitrary", and of Lam: "which need not be
   connected". A constant c_0 is allowed. For d = 1 the pair B_m is l-regular for l <= R_m-R_{m-1}. L_0 depends only on m, d and the exponents.
8. **I looked for a hidden use of connectedness in the proof of (P5): none.** `lem:green`, `lem:nb` use distances only inside one cube Q_y in Lam; in `lem:cube` other eigenfunctions may vanish on Q (they solve the equation there);
   `lem:minami`, `lem:gaps` hold for every finite set; in `lem:one` ordered eigenvalues of a direct sum can cross, but only Lipschitz continuity and the derivative at simple spectrum are used. eps enters as |eps|^{-n}, |eps|rho, W/|eps|:
   constants for fixed eps.
9. **"(P5) for pairs also follows from (P5) for intervals" (14.1): incomplete, not needed.** This needs (P5) with a constant c_0 (the version in Section 11, line 10 has none), the case that c is small on one of the two
   intervals, and a union bound over the at most |Lam|^J choices of the eigenvalues of the fixed interval. Then it is right. Better: cite item 7.
10. **Simple spectrum. OK, reason missing.** 14.1 says "its spectrum is almost surely simple". Reason: the discriminant of det(H_Lam-E) is a polynomial in (V_x) which is not identically 0 (take large, very different V_x). It is
   needed in three places: for the sums in (Loc) and (G1_nu), for "every psi_n lives on one of the two intervals", and for "different eigenvalues" in (P5).
11. **(P2)-(P4) need (D) and (L). (Loc) for cubes gives (L), in every dimension. OK, but the text says only "by the usual limit".** Proof: H_{Lam_R} + 0 -> H strongly, so mu^R_{xy} -> mu_{xy} weakly; |mu^R_{xy}|(R) <= sum_n|psi_n(x)||psi_n(y)|; total
   variation is lower semicontinuous; Fatou gives E|mu_{xy}|(R) <= C e^{-mu|x-y|}. As |<delta_y,e^{-itH}delta_x>| <= |mu_{xy}|(R) <= 1
   and sum_y|mu_{xy}|(R) < infinity almost surely, sum_{|y|>N}|<delta_y,e^{-itH}delta_x>|^2 -> 0 uniformly in t, and by the RAGE theorem H has pure point spectrum. The
   eigenvalues are almost surely simple (`thm:as`(a) of the eigenvalue paper, independent absolutely continuous laws), and then |mu_{xy}|(R) = sum_n|psi_n(x)||psi_n(y)|. This is (L).
   The eigenvalue paper cites (L) for d = 1 only for identical laws; Lemma 42 closes this for non-identical laws.

### 3.3 Lemma 42, line by line (question 3)

12. **Class of densities. OK.** v_j = (V_j-E)/eps has the density |eps|rho_j(E+eps v) <= |eps|D_0 = D, for both signs of eps. For E in I (d = 1) |V_j-E| <= 2V_*+2|eps|, so |v_j| <= M_0.
13. **T_r = C_r J. OK.** Substitution v = u+t. J is an isometry (t -> 1/t, dt/t^2) with J^2 = 1. (C_r g)^(xi) = r^(xi) g^(-xi); so ||C_r|| <= 1, ||T_r|| <= 1.
14. **(i) |r^(xi)|^2 <= 1-eta_0 for |xi| >= 1/10, uniformly. OK.** If |r^(xi)| > 1-eta_0, Markov's inequality gives r-measure > 1/2 for {1-cos(xi t-phi) < 2eta_0}, hence Lebesgue measure > 1/(2D) in [-M_0,M_0]. This set is contained in at
    most M_0|xi|/pi+2 intervals of length 2arccos(1-2eta_0)/|xi|; with 1/|xi| <= 10 the bound 2(M_0/pi+20)arccos(1-2eta_0) follows. It tends to 0 with eta_0. And |r^| <= 1-eta_0 implies |r^|^2 <= 1-eta_0.
15. **(ii) The contraction (14.1). OK.** hi(h') < 1/100 and hi(h) <= hi(g) < 1/100. The low part is bounded by (xi_0/pi)^{1/2}; (2xi_0/pi)^{1/2}+1/10 = 0.3523 < 0.36; ||h||^2 <= 2(0.36)^2 = 0.2592 < 0.3, but ||h||^2 >= ||h'||^2 > 0.99.
    kappa^2 = 1-eta_0/100. Nothing depends on r_1, r_2.
16. **Step 2, product formula. OK.** u_j = 1/(v_j-u_{j+1}), G_{[j,b]}(j,y) = -eps G_{[j,b]}(j,j)G_{[j+1,b]}(j+1,y). v_j != u_{j+1} almost surely (independent, density). I also checked it numerically (Section 5).
17. **Conditional expectation. OK.** Given u_{y+1} = u, u_y = 1/(v_y-u), then u_{y-1} = 1/(v_{y-1}-u_y), and so on; the operator which acts first is A_{r_a}. The order in the text is right.
18. **phi in L^4. OK.** A_{r_a}1(u) = int r(v)|v-u|^{-1/2}dv <= 1+4D, and <= (2/|u|)^{1/2} for |u| >= 2M_0. So phi^2 <= 2/|u| there and g_0 = phi^2 is in L^2.
19. **Iteration. OK.** A_r(g^{1/2}) <= (T_r g)^{1/2} is Cauchy-Schwarz with the probability measure r(v)dv, for every u. The operators are monotone, and preimages of null sets under v -> 1/(v-u) are null sets, so inequalities almost
    everywhere are enough. There are y-a-1 operators T, hence at least (y-a-2)/2 pairs, and ||g|| <= C kappa^{(y-a-2)/2}. The last operator gives a bound for *every* u, and this is needed, because u_{y+1} = 0 for y = b:
    (T_{r_y}g)(u) <= ||r_y||_2||Jg||_2 <= D^{1/2}||g||. The square root of this has the rate (1/4)log(1/kappa) = mu.
20. **Uniformity. OK.** C and kappa depend only on D and M_0, i.e. on eps, D_0, V_*; not on E in I, a, b, y.
21. **Step 3. OK.** V_x = F(E) with F' = 1/psi_n(x)^2 >= 1; eigenfunctions with psi_n(x) = 0 contribute 0 to the left side; for the others E is not in spec(K) except for finitely many V_x. All eigenvalues are in I, so the integral over I
    contains **all** eigenfunctions. For x < y only the interval to the right of x matters: ((K-E)^{-1}chi)(y) = G_{[x+1,b]}(x+1,y;E). Then (14.2) with y-(x+1). Cauchy-Schwarz: |psi(x)||psi(y)| is the geometric mean of
    |psi(x)|^{3/2}|psi(y)|^{1/2} and the same with x, y exchanged; both have the bound. x = y: the sum is 1; so C >= 1.

### 3.4 Pairs of intervals (question 4)

22. **(Loc) for pairs = (Loc) for intervals. OK.** With simple spectrum (item 10) every psi_n vanishes on one of the two intervals; for x, y on different intervals the sum is 0.
23. **Connectedness of a ring is used nowhere in Sections 11-13. OK.** d^+, d^- are distances in Z^d, so they are 1-Lipschitz functions of the site also for modes on different intervals ((11.1), Lemma 28(d)). For d = 1 the rings m-1 and m
    are joined by two bonds; the block of the shell modes is then a left and a right part with (almost) no coupling, and the gaps between eigenvalues of different parts come from (G3'), i.e. from (P5) for Bh_m (an interval for m = 2, a pair of
    intervals for m >= 3). In the twist T_{nn'} = 0 for modes on different intervals; the proofs use only T_{nn} >= 1/|Bh| and the numbers D_x.
24. **No mode needs a mirror partner. OK.** c(a) in Lemma 28(b) is found from the gaps, not from the geometry. Left and right part may contain different numbers of modes.

### 3.5 Attempts to break the statement

25. *Special energies* (E = 0, band edges, anomalies of the Lyapunov exponent at weak disorder): no effect, (14.1) is uniform in E. *Laws that move with x:* a translation of r_j is only a unitary factor. *Large eps:* D = |eps|D_0 is large,
    M_0 -> 2, eta_0 > 0 stays positive; so kappa < 1 for every eps, but 1-kappa is extremely small. *Correlated or discrete potentials* (random dimers, Bernoulli) are excluded by the hypotheses. *Intervals with one or two sites:* trivial.
26. *Order of the quantifiers.* The theorem is for a fixed eps; the null set of potentials depends on eps. "For almost every V and all eps != 0" is not proved and should not be said.
27. *Does Theorem F become empty for large eps?* No. The amplitudes are exp(-R_m^beta) with L >= L_0(eps,...): much smaller than before, but positive.
28. **Remark 3 (d >= 2). OK.** (Loc) concerns all eigenfunctions of all large cubes and rings, in the middle of the spectrum too. For d = 2 it is expected for every eps but not known; for d >= 3 and large |eps| extended states are expected, and then
    (Loc) is false. So Theorem H(a) for d >= 2 is a *conditional* theorem outside the regime of Section 4. The text does not say what is expected for d = 2; add it.

## 4. An addition that costs nothing: an explicit threshold in every dimension

Lemmas 1 and 2 of the base text prove more than they say. The proof of Lemma 1 needs only q <= 1, and Lemma 2 gives, for every finite Lam and x != y,
 E sum_n|psi_n(x)||psi_n(y)| <= D_0|I| q^{|x-y|}, |I| = 2V_*+4d|eps|.
The bound E|V_x-v|^{-1/2} <= 1+4D_0 can be replaced by (8D_0)^{1/2}: among the densities <= D_0 the integral is largest for the density D_0 on |t-v| <= 1/(2D_0). So one can take q := 2d(8D_0|eps|)^{1/2}, and
**(Loc) holds for every d >= 1 if 32 d^2 D_0|eps| < 1**, with mu = log(1/q). This condition is invariant under scaling (V, eps) -> (cV, c eps) and does not contain V_*. The condition of the base text, q <= e^{-5}, is smaller by a factor of more than e^{10}.
Example: V_x uniform on [-1,1] (D_0 = 1/2): |eps| < 1/64 for d = 2, |eps| < 1/144 for d = 3. (Test: `t4_threshold.txt`.)
With this Theorem F has a clean hypothesis without "eps_0(d,D_0,V_*)":

 *Let d >= 1, V_x independent with densities <= D_0 and |V_x| <= V_*, lam != 0, eps != 0. If d >= 2, assume also 32 d^2 D_0|eps| < 1. Then for almost every V ...*

and "more generally, for every eps for which (Loc) holds". I recommend this form for the paper.

## 5. Computations (`audit8-loc/`, own code, one core)

| Script | What | Result |
|---|---|---|
| `t1_contraction.py` | norm of T_{r_1}T_{r_2} from the Fourier representation (kernel with K_0, Y_0; not the author's method) | V uniform on [-1,1]: 0.6344, 0.9632, 0.9985 for eps = 0.2, 1, 5 (author: 0.634, 0.963, 0.998). Five laws and mixed pairs: always < 1; e.g. 0.9996 for V uniform on [0,1], eps = 5. Unchanged if r_1 is translated |
| `t2_correlator.py` A | product formula of Step 2; identity of Step 3 (sum over all eigenfunctions = sum over the roots of F(E) = V_x) | relative error <= 7e-15; 12 equal digits (eps = 1, -1, 5, laws that change with x) |
| `t2_correlator.py` B | decay rate of the mean of abs(eps G(a,y))^{1/2} | eps = 1: 0.0145 at E = 0 (the norm of T^2 gives the lower bound 0.0094), 0.028 at 1.3, 0.061 at -1.9, 0.44 at 2.95. eps = 5: 0.00055 at E = 0 (lower bound 0.00038). Similar for laws that change with x |
| `t2_correlator.py` C | the correlator of (Loc) at the distance r, mean over x | eps = 1, r = 0, 20, 60, 120, 180: 1, 0.319, 0.096, 0.022, 0.006, the same for intervals with 200 and 500 sites. eps = 5, r = 0, 100, 400, 800, 1150: 1, 0.56, 0.34, 0.20, 0.14, the same for 1200 and 2400 sites |
| `t3_pairs_p5.py` | smallest abs(k.E) with sum k = 0 and l^1 norm of k at most 2, 4, 6; one interval of 14 sites against two intervals of 7 sites | norm 4, 6: the quantiles 0.1% to 50% agree up to a factor < 2. Norm 2: the pair has no level repulsion (probability linear in eta), as it must be. No sign of extra resonances |
| `t4_threshold.py` | Section 4 at 0.9 of the threshold, d = 1, 2, 3 | sums far below the bound |

The proved rate mu is extremely small: 1.7e-7 for eps = 1 and 7e-9 for eps = 5 (V uniform on [-1,1]), while the measured rates are about 1e-2 and 1e-3. This has no effect on the theorem.

## 6. Literature (question 6; read at the source unless stated)

- **Hamza-Sims-Stolz**, arXiv:0907.4771, Theorem 4.1: i.i.d., every energy, constants independent of the interval; "first proven by Minami in an appendix". arXiv:1108.3811 cites it as "Proposition A.1 in [35]" (Minami) "or Theorem 4.1". As the text says. I did not see Minami's paper.
- **Damanik-Gorodetski**, arXiv:1510.07349: Lemma 2.3 is an integral formula for E sum_n|psi_n(n)||psi_n(0)| on [-L,L], different densities and a background; Lemma 2.4(e) is a contraction for rescalings of one density, with the proof
  referred to Simon. As the text says, except that Lemma 2.3 is for the pairs of sites (n,0), not (x,y).
- **Gorodetski-Kleptsyn**, Comm. Amer. Math. Soc. 5 (2025), 81-143, arXiv:2403.15970: infinite volume. Add their Remark 1.6(b): for absolutely continuous laws localization for non-identical laws follows from the method of Kunz and Souillard.
- Worth adding: Damanik, *A short course on one-dimensional random Schroedinger operators*, arXiv:1107.1094, Theorem 4.1 (i.i.d., finite boxes, uniform; already cited in the eigenvalue paper); Stolz, arXiv:1104.2317, Proposition 6.1 (from finite to infinite volume).
- I also found no source that states Lemma 42 exactly (finite intervals, uniform constants, arbitrary densities <= D_0). It is a routine extension; the paper should contain the proof and call it "the method of Kunz and Souillard", not a new result.

## 7. Limits

- Theorem H is only as good as its inputs: (P5), (P2)-(P4) (eigenvalue paper) and Theorems F (AUDIT7: valid with minor fixes) and G (audited by others).
- I checked that connectedness, identical laws and small eps are not used in Sections 11-13. I did not check these sections for other errors.
- AI-written and AI-checked only.

## 8. Verdict

**VALID WITH MINOR FIXES.** Lemma 42 is correct in every line, and with it (Loc) for d = 1 and every eps != 0. Theorem H(a) is correct: small eps is used only for (G1) and (P2)-(P4), and all inequalities survive with the rate nu.

### Required changes (completions, no change of the proof)

**F1. Simple spectrum (14.1, "Rings for d = 1").** Old: "H_Lam is the direct sum of the operators of the two intervals, and its spectrum is almost surely simple; so every psi_n lives on one of the two intervals, and (Loc) for pairs is the same as (Loc) for intervals."
New: "For every finite Lam the discriminant of det(H_Lam-E) is a polynomial in (V_x) which does not vanish identically; so the spectrum of H_Lam is almost surely simple. (So the sums in (Loc) and (G1_nu) are well defined, and different modes have different eigenvalues, as (P5) requires.) For a pair of intervals H_Lam is the direct sum of the operators of the two intervals; so almost surely every psi_n vanishes on one of them, and (Loc) for pairs is the same as (Loc) for intervals."

**F2. (P5) for pairs (14.1).** Old: "(P5) for pairs also follows from (P5) for intervals: fix V on one interval and use (P5) for the other one with a constant c_0."
New: "(P5) holds for pairs of intervals as well: the theorem in [companion paper] is for every finite L_0-regular set, which need not be connected, for every eps != 0 and for laws which depend on x."

**F3. From (Loc) to (L) (end of 14.3).** Old: "(Loc) for the intervals [-R,R] gives (L) of your first message by the usual limit R -> infinity."
New: "Let Lam_R := {|x|_inf <= R}, and let mu_{xy}, mu^R_{xy} be the spectral measures of H and of H_{Lam_R} for delta_x, delta_y. H_{Lam_R} (extended by 0) converges strongly to H, so mu^R_{xy} -> mu_{xy} weakly. The total variation is lower semicontinuous and |mu^R_{xy}|(R) <= sum_n|psi_n^R(x)||psi_n^R(y)|; so Fatou's lemma gives E|mu_{xy}|(R) <= C e^{-mu|x-y|}. Hence almost surely sum_y|mu_{xy}|(R) < infinity for every x. As |<delta_y,e^{-itH}delta_x>| <= |mu_{xy}|(R), the RAGE theorem shows that H has pure point spectrum. Its eigenvalues are almost surely simple [companion paper, theorem with the label `thm:as`, part (a)], so |mu_{xy}|(R) = sum_n|phi_n(x)||phi_n(y)|. This is condition (L), and it holds without identical laws."

**F4. The list of 14.2.** Add the lines of the table in item 4.

**F5. Dependence on eps (remark 4).** Add: "The theorem is for one fixed eps. C, L_0, L(V), the null set of potentials and the size of the solutions depend on eps, also through nu; the value of mu which the proof gives is extremely small (about 1e-7 for eps = 1 and V_x uniform on [-1,1])."

### Recommended

R1. The explicit condition 32 d^2 D_0|eps| < 1 for d >= 2 instead of "|eps| <= eps_0(d,D_0,V_*)" (Section 4), and nothing for d = 1.
R2. References: Remark 1.6(b) of Gorodetski-Kleptsyn, Damanik (Theorem 4.1), Stolz (Proposition 6.1); "sites (n,0)" for Lemma 2.3 of Damanik-Gorodetski.
R3. Remark 3: add "for d = 2 (Loc) is expected for every eps, but it is not known".
R4. Lemma 42 with its proof as an appendix of the paper on Theorem F.

### The three most serious points

1. Nothing in the main line. The largest omission is F3: without it the statement on *all* eigenfunctions of H (part (i)) has no proof for non-identical laws and large eps.
2. F2: the argument given for (P5) on pairs is incomplete; the direct citation is enough.
3. For d >= 2 and larger eps the theorem is conditional, and for d >= 3 its hypothesis is expected to fail. It must not be advertised as "every eps" without "d = 1".

### Public sentence for d = 1 that I would accept

"For the one-dimensional lattice equation i q_j' = V_j q_j + eps(q_{j-1}+q_{j+1}) + lam|q_j|^2 q_j, where the V_j are independent with uniformly bounded densities on a bounded interval: for every fixed eps != 0 and lam != 0 and almost every V there are arbitrarily small almost-periodic solutions on a full set of frequencies, that is, invariant tori on which every eigenfunction of the linear operator is excited and has its own frequency. The actions decay like exp(-|j|^beta), beta < 1 arbitrary. This is the last item of problem (b) in Bourgain's survey of 2006 for his equation (1.1)."

To be said with it: (1) written and checked by AI only; (2) the amplitudes are extremely small and depend on eps and V; existence only, nothing on typical initial data, on stability or on diffusion; (3) Bourgain's general finite range models (1.2) and discrete laws are not covered; (4) the reservation on Section 4.2 of Froehlich-Spencer-Wayne 1986 (AUDIT5B, literature); so no "first". "|q_j|^{2p}q_j, p >= 1" only if the audits of Theorem G are positive.
"exp(-|j|^beta)" is meant up to constants: exp(-A^{2beta}(L+|j|)^beta) <= rho^0 <= exp(-(|j|/2)^beta).
