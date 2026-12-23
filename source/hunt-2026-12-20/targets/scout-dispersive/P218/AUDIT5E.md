# P218: hostile audit of Theorem E (tori with density one of excited modes, cubic equation)

22 December 2026, from 16:36 UTC (end time: last line). Auditor: an AI agent. No person has checked this text or the proof.

Audited version: `audit5/CONSTRUCTOR5-section11-frozen-1623.md`, sha256 `d7c6877c9582bc4380c77e7afa7311e8bfd546bc069e4696c00ac59307aa51b9` (220 lines): all of it, with Remarks 1 to 5.
It uses Sections 1, 2 and 10 of the same author (audited by me in `AUDIT5.md` and `AUDIT5D.md`, both VALID) and one theorem from outside, (P5) (see item 1).

Own scripts, outputs and log: folder `audit5e/`. Literature that I opened: `audit5e/refs/LITERATURE.md`.

What I knew before: I audited Theorems A and D of the same author and part 2 of the theorem on linear forms (`AUDIT-R0.md`). I read `AUDIT5E-KAM.md` (second auditor of this section) only after the first verdict. I have not read `CONSTRUCTOR4.md`, `CONSTRUCTOR6.md`, `AUDIT4*.md`, `AUDIT5B.md`, `AUDIT5D-KAM.md`, `AUDIT6.md` or `BLIND8.md`.

STATUS: FINAL. The text below is the first verdict of 17:26 UTC; what changed afterwards is in Section 10. At 17:34 UTC the coordinator gave priority to Theorem F, so there was no further round on Theorem E.

## 0. Verdict

**VALID WITH MINOR FIXES**, given (P5) (first verdict: VALID; only the label changed, see Section 10). I went through every formula of 11.1 to 11.8 three times by hand (the third time against the draft of this report) and tested the new steps by computer. I found no error and no gap. (P5) is Theorem "finite volume" (iii) of `papers/p218-eigenvalues-anderson-model-nonresonance.tex`; it is used within its hypotheses.

Two things must be settled before anything is said in public (Section 7): Remark 1 (ring modes and eigenfunctions of H on Z^d) is only sketched and needs a proof, which I give in Section 3, place 9; and the density in (i) needs one more line.

## 1. The claim as stated

Equation: i du_x/dt = eps (Delta u)_x + V_x u_x + lam |u_x|^2 u_x on Z^d. The V_x are independent, bounded by V_*, with densities bounded by D_0.

Rings B_m = {R_{m-1} < |x|_inf <= R_m}, R_m = 2^m L (B_1 is the full cube). (psi_n, E_n) are the eigenfunctions and eigenvalues of H = eps Delta+V restricted to the rings, x_n is a centre of psi_n, ell_m = R_m^{(1+beta)/2}.

**Theorem E.** There is eps_0(d,D_0,V_*) > 0 such that for 0 < |eps| <= eps_0, lam != 0, every beta in (0,1) and almost every V the following holds for all large L = 2^i. Let S be the set of all n whose centre has distance > ell_m from the complement of its ring.
- (i) S has density one, with error O(R^{-(1-beta)/2}).
- (ii) For most tau in [1,2]^S (product measure >= 1 - L^{-1/2}) and rho_n = tau_n exp(-R_m^beta/300) there are omega in R^S and a continuous injective map U : T^S -> l^2 such that
- (iii) omega is rationally independent and |omega_n - E_n| <= exp(-R_m^beta/600);
- (iv) u(t) = U(theta+t omega) solves the equation, is Bohr almost periodic, and the closure of its orbit is U(T^S);
- (v) |<psi_n,u(t)>| >= rho_n^{1/2}/2 for all t and all n in S; |U_x| <= C exp(-|x|_inf^beta/601); sup||U|| -> 0 as L -> infinity.

## 2. What does it answer?

| Source | Text | Theorem E |
|---|---|---|
| Bourgain and Wang, JEMS 10 (2008), end of Section 1 | their method "does not yet extend to a construction of almost-periodic solutions" | Already answered by Theorem A for small hopping |
| Bourgain, Illinois J. Math. 50 (2006), p. 184, problem (b), eps != 0 | "almost-periodic solutions (on a full set of frequencies)"; same page: "invariant tori of full dimension" | **Not answered.** The modes in the shells {\| \|x\|_inf - 2^m L \| <= ell_m}, m >= 1, are not excited. They have density zero, but there are infinitely many of them |

What is better than in Theorem D: there are no "bad sites" any more. For fixed eps the density is 1, not 1 - C|eps|^{1/8}. The modes are described by eigenfunctions, not by perturbed sites.

A fact that the text does not mention and that should be said: for a fixed eigenmode of H and all large L the mode lies well inside the first cube Lam_1 = {|x|_inf <= 2L}, so it is excited (by place 9). So **every single mode is excited in some of the tori (in all of them with L large enough), but no torus excites all modes**.

Where it is weak:
1. p = 1 only (Theorem D has all p >= 1).
2. The actions are at most exp(-(2L)^beta/300) with an enormous L. The order J of the normal form is about 1e4 (7e3 for beta = 0.95, 9e4 for beta = 0.05). With generic constants my script needs log L >= 194 for beta = 1/2 (5.4).
3. eps_0 comes only from Lemma 2 and is extremely small as written (q <= e^{-5}: |eps| <= 1.3e-6 for d = 1 and V uniform on [-1,1]). But see place 10: here the twist does not need small eps, so eps_0 can be replaced by the usual condition for exponential localization in finite volume.
4. Existence only. Nothing follows for typical data, spreading or stability.
5. The null set of V depends on eps, beta and lam. S and the tori depend on V and L.

## 3. Step-by-step check (the ten places of the order)

### Place 1: (P5) in (G2), (G3), and the rate in (G1)

1. **Regular sets. OK.** The theorem needs finite L_0-regular sets (every point lies in a cube of side L_0 inside the set). The paper itself lists cubes, the rings {R/2 < |x|_inf <= R} with R >= 2l, and unions of regular sets. I checked this again: B_1 and Bh_2 are full cubes, B_m (m >= 2) is such a ring, Bh_m is a union of two of them. So all sets are l-regular for l <= R_m/2. For d = 1 the rings are two intervals; this is allowed, because regular sets need not be connected.
2. **Hypotheses. OK.** The theorem assumes independent V_x with densities <= rho and supports in [-W,W], W >= 1 (take W = max(V_*,1)), and every eps != 0. Identical laws are not needed.
3. **Finitely many vectors. OK.** For fixed c the theorem already contains the union over all tuples of eigenvalues. (G2) needs only the finitely many integer vectors c with at most 2J components and |c|_1 <= 2J, and (G3) needs c = (1,-1). So P(V not good) <= sum_m 3R_m^{-1} <= C/L, if kap_2 >= ((8J+1)d+1)/s and a little more. This is summable along L = 2^i.
4. **(P5) does not hang on one proof.** Theorem "linear forms" (iv) of the same paper gives the same bound with C(|Lam|^b eta)^s, s < 1/4, b > 2m+5, also for all finite L_0-regular sets. It has another proof and gives a much smaller kap_2, about (4J+6)d+5 instead of about 32 J^3 d.
   For (G3) Minami's estimate would be enough. (P5) is essential only in (G2) for |k|_1 >= 4.
5. **Rate 4 in (G1). OK.** Lemmas 1 and 2 hold for every finite set, connected or not. |x-y| is the l^1-distance in Z^d, and it is not larger than the path distance inside a ring. q e^4 <= 1 is all that is used; the factor is (1+D_0|I|)|B_m|^2R_m <= R_m^{2d+2}.

### Place 2: the new twist

6. **Identity. OK.** The resonant part of (lam/2) sum_x |u_x|^4 is (lam/2)(2 sum_{n != n'} T_{nn'}I_nI_{n'} + sum_n T_{nn}I_n^2), so dZ_4/dI = lam (2T - diag T)I. Since T_{nn_0} = sum_x psi_n(x)^2psi_{n_0}(x)^2, the component n_0 of (2T - diag T)k is 2 sum_x psi_{n_0}(x)^2D_x - T_{n_0n_0}k_{n_0}. Checked by hand, exactly (5.2) and by finite differences (5.1).
7. **Normal frequencies. OK.** d Omega_a/d tau_{n_0} = sum eta_a(a')^2dZ_{a'}/d tau_{n_0}, a' != n_0, so there is no diagonal correction, and it is 2 lam rho_q sum_x psi_a(x)^2psi_{n_0}(x)^2. This is exactly what the term s_1psi_a(x)^2 in D_x gives. If the block lies in two rings, only the components in ring q contribute, and psi_a restricted to B_q is built from these. For Omega_a+Omega_a (a = b) the term is counted twice, as it must be.
8. **The two cases. OK, with explicit constants.** Case 1: |D_x| >= kap/(4|B_q|) at V*, so >= kap/(4.1|B_q|) with fixed sign on the cell, and the errors rho_{q-1}^{1/4}, e^{-ell_{q-1}} leave kap/(6|B_q|). Case 2: |D_x| <= kap/(3.9|B_q|) on B_q, T_{n_0n_0} >= 1/|B_q| by Cauchy-Schwarz, so |[...]| >= (1-2/3.9)kap/|B_q| = 0.487 kap/|B_q|; after the errors 0.4, after d^2 (Lipschitz constant kap rho_q^2) 1/3.
9. **n_0 in an old ring, equal components. OK.** Only |k_n| <= kap and |k_{n_0}| = kap are used. n_0 may be any index with this property; "the first" makes the choice unique. For q < m the quantities of the later rings enter only through the changes of the stages >= q, which are in d^2.
10. **The choice depends only on the cell and on (k,s_1,s_2,a,b). OK.** D_x is defined with the psi_c for D = 0, so it is a function of V alone, without tau and without the KAM corrections. It is evaluated at a fixed point V* of the cell. The index n_0 depends on k only.

### Place 3: thresholds against the second twist

11. **OK.** gam_{m,nu} <= gam_{m,0} = e_m^{1/100} = rho_m^3 for every step nu, and rho_q >= rho_m, |B_q| <= |B_m| for q <= m. So for fixed V and fixed other tau_n the bad set of tau_{n_0} has length at most 6|B_m|rho_m^2/(|lam|kap W_k). The weights: sum_k 1/W_k <= exp(3.3 sum_n R_{q(n)}^{-d-1}) <= 2, the sum over all k in Z^N with finite support. The twist does not depend on k except through kap >= 1, which only helps. Stage m fails with probability <= R_m^C rho_m^2.
12. **Why J must be large. OK.** The threshold must be below the twist: e_m^{1/100} << rho_m. So the perturbation must be about rho_m^{300} when the ring is opened, while the quartic term is about rho_m^2. This is the reason for the normal form. v_* depends only on beta (through N), J on v_*, kap_2 on J. There is no circle, because (11.9) is independent of the kap_i for L >= L_0.

### Place 4: Lemmas 21 and 22

13. **Lemma 21. OK.** DD' is a sharp bound for the bracket. (11.2): 2j(D+2i(j-1)) <= 4j^2(D'+i). In degree 2i there are at most i-1 pairs (i',l), and 2(i-1)4^{-(i-1)} <= 1. The terms from H_2 are ad^{l-1}(-K')/l!, they are the second half of the factor 2. The divisors are |(alpha-beta).E| >= g_m/2 with |alpha-beta|_1 <= 2j <= 2J, sum = 0, all in one ring; no condition between different rings is needed, because the nonlinearity is local. chi_j is real valued, so Phi^B is canonical. The number of modes enters only through |||K_4||| <= R_m^C.
14. **(11.6). OK.** I checked the four kinds of terms in the norm. The factor r^{-2} pays for d/dy_n (q^2/rho_m = C rho_m^{-1/5} <= r^{-2}) and d/dtheta_n. For d/dz_a^± the weight w(a) is paid by a remaining factor through (11.1); D >= 4 guarantees that two factors remain after two derivatives.
15. **Lemma 22 (a), all terms of low degree in the normal variables. OK.** Four groups:
    - degree > 2J: r^{-2}(Gq^2)^J <= rho_m^{0.79J-600v_*} <= rho_m^{302};
    - degree <= 2J with a non-active shell mode b and an opened mode n: the centres have distance >= ell_m/2, so e^{-ell_m/2} beats r^{-2} = exp(O(R_m^beta));
    - degree <= 2J with shell modes only: R_m^Cr^2 <= R_m^Ce_m^{3.4};
    - Z beyond first order in (y_n), (|z_a|^2): at least two such factors, R_m^Cr^2.
    The target is e_m rho_m = rho_m^{301}. The terms of first order are in the normal form, with all orders of Z (not only Z_4). So no term of low degree is forgotten. The reason that this works: a shell mode that is active was treated in the normal form, and one that is not active is far from all opened modes.
16. **Window for r. OK.** r_m = e_m^{v_m} with v_{m+1} = 2^{-beta}(v_m+1.2((5/4)^N-1)) + small. This gives 1.8 <= v_m <= v_*, and the radius rb of the next ring lies between e^{v_*} and e^{1.7}. Computed for seven values of beta (5.4).
17. **Lemma 22 (b). OK.** Exponents -4(ell_m/2-1) and -2(ell_m/2-1), against r^{-2}.

### Place 5: shell blocks (Lemma 23)

18. **(a). OK.** ||Err|| <= R_m^Ce^{-4ell_{m-1}}: a term that is dropped has a centre at distance > ell from the interface. Weyl's inequality compares with H on the double ring at the point V° with (G3). The set of all (V,D) is convex, so the derivative bound of P_c gives a Lipschitz bound.
19. **(b). OK.** For fixed coefficients eta(a) the vector sum_a eta(a)psi_a keeps norm 1, so the term with dpsi_a/dV_x pairs with H psi_c - mu psi_c = O(||Err||). The dpsi_a/dV_x are at most R_m^C. The error is e^{-4ell_{m-1}}R_m^C, far below rho_m, e_m and every threshold: e_{m+1}^{-C} <= exp(ell_{m-1}/10).
20. **(c). OK.** The three cases (a not active; a active; a, a' both active) are complete. The gap |E_a-E_{a'}| >= g_q/2 comes from (G2) for one ring, the gaps of the block from (G3).

### Place 6: dependence, cells, measure

21. **"Changes of stage q' depend only on V_x, x in Lam_{q'}, and tau_n, n in S_{q'}". OK.** P_{q'} is built from the rings 1,...,q' only; u_{x'} with x' outside enters only the boundary terms, which do not change the frequencies of stage q'.
22. **(11.12). OK.** I checked the four relations between the ring q' of x and the block q'': q'' = q', q'' = q'+1, q'' > q'+1 (only changes of stage q''-1 in D), q'' < q' (only changes of the stages >= q').
23. **(11.13). OK.** d^1 is defined for all tau_{n_0} in [1,2], although the parameter set Pi has holes, because it contains only changes of the stages < q, which do not depend on tau_{n_0}. All changes of the stages >= q are in d^2, with Lipschitz constant <= R^Ce_q kap <= kap rho_q^2.
24. **Prop. 26 (b). OK.** Two different blocks: x near the interface of the outer block; the inner eigenfunction is exponentially small there. Same block or both in out_m: gaps.
25. **Prop. 27. OK.** V_x meets at most 2V_*/h_{m+1}+2 cells. In one cell the direction (V_x or tau_{n_0}) is fixed, and two points of the bad set differ by at most 2gam/W_k divided by the speed. For the direction tau one cell is enough, because V is fixed. All sums cost powers of R_m. The labels (q,c) are given by the order of the eigenvalues, so they make sense in all cells.

### Place 7: boundary terms

26. **Lemma 25. OK.** |psi_a(x)|/w_m(a) <= R_m^C exp(-4(d^+-1)-(ell_m-d^+)) <= R_m^Ce^{-ell_m}. The norm with weight 1 of dF/dz_a follows from the norm with weight w_m, because F has degree <= 2. The square (r_m/r_{m,N})^2 and e_{m+1}^2 are exp(O(R_m^beta)).
27. **Rotation. OK.** |eta_c|^* <= R_{m+1}^C is a loss of a power for every variable of the block. It is paid by R_{m+1}^{-kap_4/2} between rb and r_{m+1}, and in P' by the spare factor rho_{m+1}. kap_4 is chosen after the constants of Lemmas 20 to 23. The weight w_{m+1} is 1 on both sides of the rotation.

### Place 8: end of the proof

28. **(11.14), (11.15), (11.16). OK.** The complex-time argument needs r_{m+1}R_{m+1}^C <= r_{m,N}, which is the definition of r_{m+1}. h_{n,m'} is analytic in all angles of S_{m'}, so its Lipschitz constant in the sup-distance is at most 2|S_{m'}| sup|h|. The sum over m' is far below 1/100.
29. **Injectivity, independence, Kronecker. OK.** (2/pi)|theta_n-theta_n'| <= dist/100 for every n gives dist = 0. |k.omega| >= rho_m^3/W_k - 3|k|e_m > 0 for large m.
30. **Almost every V. OK.** P x Leb(failure) <= C/L, so P(Leb(failure) > L^{-1/2}) <= CL^{-1/2}, summable along L = 2^i.
31. **Density. Correct, one line is missing.** Lemma 20 (b) gives #{x_n in Y} <= 2|Y_+|. With the factor 2 one gets #(N_m \ S) <= CR_m^{d-1}ell_m, which is enough for the shells. But "the number of all n with |x_n|_inf <= R is |{|x|_inf <= R}|+O(R^{d-1}log R)" needs an upper bound without the factor 2: apply the lower bound to the complement, #{x_n in Y} = |B_m| - #{x_n in B_m\Y} <= |B_m|-|(B_m\Y)_-|+1.

### Place 9: Remark 1 (excited modes are eigenmodes of H on Z^d)

32. **True, but not proved in the text.** It says "one sees that". For a public statement about "the modes of H" a proof is needed. It is short. Let phi_j be the eigenfunctions of H on Z^d with eigenvalues e_j and centres y_j.
    - Input, for almost every V: (a) |phi_j(x)| <= C(V)(1+|y_j|)^Ae^{-mu|x-y_j|} for an A and a mu > 0, and at most C(V)(1+R)^A of the y_j lie in {|x|_inf <= R}; (b) |e_j-e_l| >= gamma(V)(1+R)^{-A} for all j != l with centres in this cube. These are (P1), (P2) and (P3) with r = 1 of the companion paper, Proposition "good". It assumes localization on Z^d in the form (L); for the V of Theorem E this follows from the bound of Lemma 2 for cubes and Fatou's lemma.
    - ||(H-E_n)psi_n|| <= R_m^Ce^{-4ell_m} for n in S^(m), because psi_n is that small at the boundary of its ring. Expand psi_n in the phi_j. By (b) at most one j_0 with centre in Lam_{m+1} has |e_{j_0}-E_n| < gamma R_{m+1}^{-A}/2; the other j with centre in Lam_{m+1} have together coefficients <= R_m^Ce^{-4ell_m}. The j with centre outside Lam_{m+1} have distance >= R_m from B_m and coefficients that sum up to at most e^{-mu R_m/2}.
    - So ||psi_n -+ phi_{j_0}|| <= e^{-ell_m} for all m >= 1, if L is large (depending on V). Two different n cannot belong to the same j_0, because the psi_n are orthogonal.
    - Conversely, if y_j is in B_m with distance > C ell_m from its complement, C = 1+4/mu, the same argument in B_m with (G2) gives n with ||phi_j -+ psi_n|| <= e^{-ell_m}, and n is in S. So the modes that are not excited have their centres in shells of thickness C ell_m, and these have density zero.
    - Finally |<phi_{j_0},u(t)>| >= rho_n^{1/2}/2 - e^{-ell_m}||u|| >= rho_n^{1/2}/3, since ell_m is much larger than R_m^beta. This last line is also missing in the text: without it "excited" is proved for psi_n only.
    Numerically confirmed for d = 1 and d = 2 (5.6).

### Place 10: Remark 2 (d = 1, every eps != 0)

33. **I see no obstacle.** (P5) holds for every eps != 0. Small eps is used only in (G1). With a rate mu instead of 4 one multiplies the exponents in |||.|||, w_m and in the statements of Lemmas 22, 23, 25 by mu/4; R_m^beta << ell_m stays true. What is needed is E sum_n|psi_n(x)||psi_n(y)| <= Ce^{-mu|x-y|} for all intervals, uniformly in their length, for these V_x (independent, not necessarily identically distributed). This is the finite volume form of the Kunz-Souillard bound. For identically distributed V_x with a bounded density of compact support the companion paper quotes it from Damanik's survey (Section 4.1), uniformly in the size of the box; I have not opened the survey. For V_x with different laws a source must be found, or the laws must be assumed identical. Not proved in the text, so not to be claimed yet. A numerical test of Lemma 23 (b) at eps = 0.5 agrees (5.3).
34. **More than Remark 2.** The same holds in every dimension: Theorem E is true for all (eps, law of V) for which the bound in 33 holds uniformly in all cubes and in all rings B_m, Bh_m. This is the usual regime of the fractional moment method for all energies. It is much larger than the regime q <= e^{-5} of the text. I recommend to state the theorem in this way, after a check.

## 4. Attempts to break it

| Attempt | What happens |
|---|---|
| Resonant pair: psi_1^2 = psi_2^2 = 1/2 on two sites, k = e_1 - e_2 | All D_x = 0, no twist from V. The second twist is lam rho (2T - diag T)k = -+ lam rho/2, not zero. This is the case for which Theorem D had to give up sites |
| Integer k close to the null vectors of the matrix psi_n(x)^2 | Case 2 takes over; the maximum of the two normalized speeds was >= 3 in 5415 vectors (5.1) |
| V = 0 (no localization) | The dichotomy still holds (then the second twist does all the work), but (G1) fails. This is necessary: small solutions disperse for d >= 3 |
| lam = 0 | The second twist vanishes and the proof stops. Theorem E excludes lam = 0 |
| p >= 2 | Z_{2p+2} is not quadratic in I; the second twist depends on tau and can vanish. The proof stops here, as the author says |
| Fixed V instead of random V | Not possible: (G2), (G3) and case 1 use randomness |
| Open the shell modes in the same way | Stops at Lemma 22 (a): then a quartic term could contain an opened mode and a non-active mode at distance O(1), without a normal form |
| Resonances between modes of different rings | They occur only through the hopping, that is, in the blocks and in the KAM steps. The normal form of a ring does not see them |
| Very large k near the origin at a late stage | Covered by the strips: the bound for L_m was computed (5.4) |

The proof does not prove too much.

## 5. Computations (one core, scripts and outputs in `audit5e/`)

1. `twist.py`. (A) Three rings, d = 1 (33 to 96 modes per ring) and d = 2 (81, 208, 800), blocks over two rings, exact Z_4, without KAM corrections. For 203 functions d = k.omega+s_1Omega_a+s_2Omega_b I compared the derivatives in tau_{n_0} and in one V_x (finite differences) with (11.13) and with D_x. Errors divided by kap: 2e-4 and 9e-4 for d = 1; 3e-6 and 7e-2 for d = 2, where the shells are only 2 or 3 sites wide. (B) 5415 vectors k, among them rounded null vectors of psi_n(x)^2, four potentials (one with V = 0, one symmetric): the larger of the two speeds, divided by the bounds in Prop. 26 (a), is at least 3.0.
2. `birkhoff.py`. Exact polynomial arithmetic in rings of 3, 4 and 5 sites, J = 2 and 3. No resonance is left up to degree 2J (1e-16), Z_4 is as stated, all coefficients are real, the bracket bound is sharp, (11.2) is far from sharp. Dynamics (3 and 4 sites): the ring equation started at Phi^B(q) follows Phi^B(q e^{-it dZ/dI}) up to an error of order 5.00 (J = 2) and 7.00 (J = 3) in the amplitude for T = 20. This tests signs, order of the maps and the frequencies together.
3. `blocks.py` to `blocks4.py`. Lemma 23 for shells of growing width. For (b) I computed d mu_c/dV_x - psi_c(x)^2 for all c and x from the exact perturbation formula. The maximum falls exponentially with ell: d = 1, eps = 0.05: 3e-3 at ell = 2, 4e-11 at ell = 8; d = 2, eps = 0.01: 4e-2, 4e-3, 2e-4, 6e-7 at ell = 1, 2, 3, 4. For d = 1 and eps = 0.5 the shells must be wider than the localization length: 1.5 at ell = 20, 8e-3 at 40, 5e-7 at 80. The eigenvalues in (a) and the sums in (c) behave in the same way, with visible single resonant pairs at small width. (My first version used finite differences and gave a constant error 0.24 in one case. The step was larger than a gap of the block; that column of `blocks.txt` and `blocks2.txt` must not be used.)
4. `paramsE.py`. All conditions "for L >= L_0" in double logarithms with J(beta), v_*, N as in the text, all exponents and factors replaced by C = 1e3(d+1)J^4 (4e18 to 3e23), kap_0 = 1e6; d = 1, 2, 3, seven values of beta, m = 1 to 20 and a geometric grid up to 14000. They hold together for L >= L_0 with log L_0 = 1.6e3, 194, 1.9e3 for beta = 0.05, 1/2, 0.95, also for the larger L that I tried. The last conditions to become true are the smallness in Prop. 24 (beta <= 1/4) and e_{m+1}^{-C} <= exp(ell_{m-1}/10) (beta >= 1/2).
5. `kamdiag.py`. Prop. 24 with exact algebra, 2 angles, 3 normal modes, weights 1, 3, 10: the homological equation also for the terms z_a conj z_b with k = 0; P_+ of degree <= 2 is quadratic in e; real coefficients and gauge invariance are kept. (11.6) for 4000 random monomials: never violated, but the test is weak (the bound is far from sharp there).
6. `remark1.py`. Ring modes against eigenfunctions of H on a box twice as large. d = 1, eps = 0.05 and 0.02; d = 2, 21 x 21 sites in a box of 41 x 41, eps = 0.02 and 0.005. The distance falls exponentially with ell (d = 2, eps = 0.02: 0.37, 8e-4, 2e-4, 4e-6 for ell = 2, 4, 6, 8), no eigenfunction is used twice, and none that is centred farther than 2 ell from the boundary is missed. In a smaller d = 2 example (L = 3, two rings, ell <= 3) one resonant pair is not yet resolved (distance 0.76), and one eigenfunction is missed at ell = 1.

These tests cannot reach the scales of the proof. They test identities, signs, exponents and uniformity.

## 6. Literature

**Cong, Liu, Zhang, Zhao, J. Stat. Phys. 193 (2026) 132** (published 23 September 2026). Public are the abstract, the references and the appendix; I found no arXiv version. Abstract: "We prove that, for any fixed potential V, there are plenty of full-dimensional KAM tori in infinite-dimensional Hamiltonian systems with short-range interactions." The appendix works with variables (J,theta) at the sites and with J_j of size about exp(-2w ln^sigma|j|). No hopping, no Anderson operator and no localized eigenfunctions are visible, and Bourgain and Wang 2008 is not in the reference list. The companion preprint arXiv:2607.10259 (three of the four authors) has H = sum omega_jI_j+P(theta,I), an uncoupled unperturbed system.

My inference (not a statement of the paper): a theorem for *every* fixed V cannot cover small solutions of our equation with a fixed hopping, because for V = 0 and d >= 3 small solutions disperse. So there is no conflict and, as far as one can see, no overlap: they have full dimension, every V, twist from the amplitudes only, but no fixed linear hopping; Theorem E has fixed hopping and almost every V, but density one instead of full dimension. A person with access must read the article before the word "first" is used.

**Other recent results on tori of full dimension without external parameters**, all with an uncoupled (or translation invariant) linear part:
- Dolgopyat, Fayad, Paradela, arXiv:2605.15928 (May 2026): infinitely many particles, decaying masses, all-to-all interactions.
- Bottini, Corsi, arXiv:2612.20670 (13 December 2026): h(I)+eps f(theta,I) on the lattice Z.
- Bernier, Procesi, arXiv:2610.26044 (October 2026): NLS on the circle, every infinite set of tangential sites, also all of Z; twist from the amplitudes only. This is the closest relative of the second twist; quote it, with Kuksin and Poeschel 1996 (finitely many amplitudes as parameters; from memory).

**Random equation with hopping:** only finitely many frequencies: Bourgain and Wang 2008; Geng, Sun, Wang, J. Math. Phys. 64 (2023) and Potential Anal. 2026 (the second with hopping that decays in n); Wang, Canad. Math. Bull., November 2026 (solutions of order one). The authors of arXiv:2603.09243 (March 2026) name almost periodic states as later work. I found no earlier or parallel result with infinitely many frequencies at fixed hopping.

The older credits of `AUDIT5D.md`, Section 6, stay: Froehlich, Spencer, Wayne 1986 (Section 4.2 must be read by a person), Vittot and Bellissard, Poeschel 1990 and 2002, Bourgain 2005, Cong, Liu, Shi, Yuan 2018, Cong 2024. Without hopping, full dimension and slower decay of the actions are known.

New here, as far as I can see: the dichotomy "twist from V or from one amplitude" for the eigenfunctions of a random operator, and with it density one at fixed hopping.

## 7. Changes

**Required before publication (the proof of Theorem E is not affected)**

1. Remark 1: either write the proof (place 9; it needs (P1) to (P3) of the companion paper and the last line on <phi,u(t)>), or state the theorem and all public texts for the modes of the ring operators only.
2. Density: add the line of item 31.
3. (P5): quote the theorem with its number and its hypotheses (finite L_0-regular sets, independent V_x, m <= 2J), say in one sentence that B_m and Bh_m are regular (also for d = 1), and add "linear forms" (iv) as a second source.
4. Say next to the theorem what it does not give: infinitely many modes in the shells are not excited, so Bourgain's question of 2006 is open; p = 1 only; tiny actions; existence only.
5. "To our knowledge" instead of "first", until a person has read Cong, Liu, Zhang, Zhao 2026 and Section 4.2 of Froehlich, Spencer, Wayne 1986.

**Recommended**

1. Say that every fixed mode is excited for all large L (Section 2).
2. State the theorem under a localization hypothesis for finite volume instead of |eps| <= eps_0 (item 34); then Remark 2 becomes an example.
3. Give J: "about 10^4 for beta = 1/2", so that nobody looks for physical sizes.
4. Rename kap = max|k_n|; the letter is used for the constants kap_i.
5. Prop. 26: write that d^1 is defined on all of [1,2] although Pi has holes (item 23), and that Z contains all orders up to 2J, not only Z_4 (item 15).
6. Lemma 21: say that no non-resonance condition between different rings is needed, and why.

## 8. Public sentence that I accept

> For the cubic random Schroedinger equation on Z^d with small fixed hopping, almost every potential admits arbitrarily small almost-periodic solutions in which all eigenmodes of the linear operator are excited at the same time, except a set of modes of density zero (those centred in thin shells). The actions decay like a stretched exponential. Bourgain's question of 2006 about a full set of frequencies stays open.

It must be accompanied by: "The proof was written and checked by AI agents; no person has checked it. The hopping and the solutions must be extremely small, and nothing is said about typical initial data."

"All eigenmodes of the linear operator" may be used only when the proof of Remark 1 is in the text. Without it: "all eigenmodes of the linear operator restricted to a sequence of rings".

I do not accept: "tori of full dimension", "all modes", "almost all modes" without "density", "answers Bourgain's question of 2006", "the first ...", "nonlinear Anderson localization".

## 9. Limits of this audit

- One AI auditor, after long audits of the earlier sections by the same auditor. A blind reconstruction of Prop. 26 with (11.12), (11.13) and of Lemma 22 (a) is worthwhile. If there is an error, I would look for it there.
- (P5) was checked for its use, not proved again here. I audited the proof of Theorem "linear forms" today (`AUDIT-R0.md`, part 2), not the one of Theorem "finite volume" (iii).
- Constants were followed as powers. In `paramsE.py` they are replaced by one large number.
- Cong, Liu, Zhang, Zhao 2026: abstract, references and appendix only.

## 10. Final note (after the first verdict)

I read `AUDIT5E-KAM.md` after 17:27 UTC. The two audits were made independently and agree on all ten places; neither found an error. What I take over, after a check of my own:

1. **Label.** Two lines are missing in the proof of the theorem itself: the density count (item 31) and the clause in point 2. By the protocol this is VALID WITH MINOR FIXES. No new error was found.
2. **Simple spectrum. Required.** (P5) speaks of *different* eigenvalues. Before it is used for (G2), (G3) the text must say that almost surely all eigenvalues of H_{B_m} and H_{Bh_m} are simple. This is part of the lemma "minami" of the companion paper.
3. **A simpler proof of Remark 1** (second auditor; I checked the argument). It needs only localization on Z^d and the gaps of the H_{B_m}, not the gaps on Z^d: psi_n lies up to e^{-3ell_m} in the spectral window of H of width g_m/5 around E_n; the phi_j in this window with |y_j-x_n| > ell_m/2 have together a very small overlap with psi_n; each of the others is, restricted to B_m, an approximate eigenfunction of H_{B_m}, so by the gaps it is close to psi_n, and two orthogonal functions cannot both be close to it. I prefer it to the proof in place 9.
4. **Place 10.** Both audits recommend to replace |eps| <= eps_0 by the finite volume bound E sum_n|psi_n(x)||psi_n(y)| <= Ce^{-mu|x-y|} for the sets B_m, Bh_m. For d = 1 and V_x with different laws the second auditor gives a source (Damanik and Gorodetski, arXiv:1510.07349, Section 2) and a contraction argument; I checked only the contraction step.
5. **Size of L_0.** With the exponents of "linear forms" (iv) instead of "finite volume" (iii), and C = 3 kap_2, my script gives L_0 = 2^87 for d = 1, beta = 1/2 (`audit5e/paramsE2.py`), the same number as the second auditor. The largest action is then about 10^(-3e10).
6. **Cong, Liu, Zhang, Zhao 2026, pages 1-2** (public preview). Their Hamiltonian is sum v_jI_j+sum I_j^2+P(I,theta), P of short range and small in a weighted norm; no assumption on v; tori of full dimension for most initial actions, which decay like exp(-ln^sigma|j|), sigma > 1. So there is no linear hopping of fixed size, and there is no overlap as far as these pages show.
7. **A credit that is missing.** Aubry, arXiv:2212.05771, Section 3.1, writes about Froehlich, Spencer and Wayne 1986: "They also conjecture that their theorem remains still valid in general for lattice Hamiltonian where the linear spectrum exhibits complete Anderson localization". I checked this sentence in Aubry's text, not in the original. The introduction should quote it.
8. "Dispersion for V = 0, d >= 3" (Section 4): Stefanov and Kevrekidis, Nonlinearity 18 (2005), Theorem 3 (exponent sigma >= 3/d, so the cubic case for d >= 3).
9. "Not excited" means: no action and no frequency of its own. It does not mean amplitude zero: an active shell mode next to opened modes is driven by them.

The required changes are those of Section 7 and point 2. The accepted sentence (Section 8) is unchanged.

First verdict: 17:26 UTC. Final note: 17:35 UTC, 22 December 2026.
