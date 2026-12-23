# AUDIT7-KAM: independent hostile audit of Theorem F (tori of full dimension, all modes excited, p = 1)

Independent sub-agent, 22 December 2026. AI audit of an AI-generated proof; no person has checked this text. FINAL VERSION (the first version, sha256 89bca78b..., is `audit7-kam/AUDIT7-KAM.first-version.md`; the changes are listed in Section 11).

Audited text: `audit7/CONSTRUCTOR5-section12-frozen-1732.md` (sha256 5f43fcbcccf08677440954eac184a5f64e34b07c95f1eae664ad9a9986d7d765), Section 12, read three times completely; every estimate was derived again by hand.
Also used:
- `audit5/CONSTRUCTOR5-frozen-1410.md` (Sections 1, 2, 5), `audit5/CONSTRUCTOR5-section10-frozen-1500.md`, `audit5/CONSTRUCTOR5-section11-frozen-1623.md`: Lemmas 1, 2, 5, 5', 20, 21, 23, (2.1)-(2.3), Prop. 24, 26, 27, (10.5). I audited them for AUDIT5D-KAM.md and AUDIT5E-KAM.md and read the parts used here again.
- the source of (P5), `papers/p218-eigenvalues-anderson-model-nonresonance.tex` (sha256 bf9d1e51...), Theorem 3(iv). I read its proof twice for AUDIT5E-KAM.md; here I checked only that its hypotheses hold for tuples of length 2602.

Before the first version I had not read `AUDIT7.md`, the folder `audit7b/` or any paper draft of Theorem F. Afterwards I read `AUDIT7.md` (Section 11). My scripts and outputs are in `audit7-kam/scripts/`, the literature notes in `audit7-kam/refs/LITERATURE-F.md`. No file of the author was changed.

## 0. Verdict in short

**Theorem F is VALID WITH MINOR FIXES**, given (P5) and the audited Sections 1, 2, 10, 11. I assumed that the proof contains an error and looked for it at the eleven places of the order and elsewhere. I found no error and no gap. The fixes (Section 7) concern one missing clause (simple spectrum, the same as for Theorem E) and the presentation. None of them changes the statement.

The three most serious points (none is an error):
1. **Everything rests on (P5)** for linear forms in up to 2602 eigenvalues, and on the lemmas of Sections 1, 2, 10, 11. All of this is AI-generated, audited by AI agents, not refereed.
2. **The scope is narrow, and the solutions are extremely small.** Only p = 1, only |eps| <= eps_0, no statement about typical initial data or about positive measure in phase space. With the constants of the text and beta = 1/2 the first box has side at least 10^{42}, and sup|u| is at most about 10^{-10^{20}} (script h).
3. **Priority needs a person.** Froehlich, Spencer and Wayne (1986) treat the random nonlinear Schroedinger equation in their Section 4.2, and the secondary sources contradict each other about what is proved there: Yuan (2012) writes that their theorem "can also be applied" to this equation with the operator -Delta+v; Aubry (2022) writes that they "conjecture" it; Bourgain (2006) states the theorem for eps = 0 and asks for eps != 0 (Section 8). Nobody in this project has read Section 4.2, nor pages 3 ff. of Cong-Liu-Zhang-Zhao (2026), as far as I know.

What the theorem answers: for small hopping, the last item of problem (b) of Bourgain's paper of 2006 for his equation (1.1). Exact sentences are in Section 2.

## 1. Claim as stated (shortened)

i du_x/dt = eps(Delta u)_x+V_xu_x+lam|u_x|^2u_x on Z^d; V_x independent, density <= D_0, |V_x| <= V_*; H = eps Delta+V.
There is eps_0(d,D_0,V_*) > 0 such that for 0 < |eps| <= eps_0, lam != 0, beta in (0,1), almost every V and all large L = 2^i there are A = A(beta), finite sets S^{(1)}, S^{(2)},... with disjoint union S, and an orthonormal basis (psi_n)_{n in S} of l^2(Z^d), such that with R_m = A^mL, ell_m = R_m^{(1+beta)/2}:
(i) psi_n, n in S^{(m)}, lives in {R_{m-2} < |x|_inf <= R_m}, ||(H-E_n)psi_n|| <= e^{-ell_{m-1}}; there is a bijection n -> phi_n onto ALL eigenfunctions of H with ||psi_n-phi_n|| <= e^{-ell_{m-1}/3};
(ii) for tau in a set T_V of product measure >= 1-L^{-1/2} in [1,2]^S and rho_n = tau_n exp(-R_m^beta) > 0 for every n in S^{(m)}, there are omega in R^S and a continuous injective U : T^S -> l^2 with
(iii) k.omega != 0 for all finitely supported k != 0, |omega_n-E_n| <= exp(-R_{m-1}^beta/2);
(iv) U(theta+t omega) solves the equation, is Bohr almost periodic, and its orbit closure U(T^S) is homeomorphic to T^S;
(v) the Fourier-Bohr coefficient of <psi_n,u> at e^{-i omega_n t} is rho_n^{1/2}e^{-i theta_n}(1+O(1/100)), the one of <phi_n,u> the same with 1/50; |U(theta)_x| <= C exp(-|x|_inf^beta/3); sup||U|| -> 0 as L -> infinity.

## 2. Does it answer the question? Wording that I accept

| Question | Theorem F |
|---|---|
| Bourgain, Illinois J. Math. 50 (2006), p. 184, problem (b): "Suppose eps != 0 in (1.1) and (1.2). Construct time periodic solutions (1 dimensional tori), quasi-periodic solutions (finite dimensional tori), almost-periodic solutions (on a full set of frequencies)". For eps = 0 he explains the words: "invariant tori of full dimension (i.e., almost periodic solutions on the full set of frequencies)" | **The last item is answered for his equation (1.1) with small hopping**: cubic, d = 1, and in fact every d. There is one independent frequency and one positive action for every eigenfunction of H, and the parametrization by the infinite torus is a homeomorphism. This is what "full dimension" means in the theorem of Froehlich-Spencer-Wayne that he quotes |
| the same for (1.2) (finite-range gauge invariant interactions, random or small lambda_j) | not answered; the proof uses the quartic form of the on-site cubic term |
| the same for large eps in d = 1, where H is localized for every eps | not answered |
| Bourgain-Wang 2008, almost-periodic solutions with "infinite number of frequencies" | yes (already by Theorems A, D, E) |
| Johansson-Kopidakis-Aubry 2010: tori with positive probability in the space of initial data | not answered |

**The public sentence that I accept** (both auditors have now given a positive verdict; until a person has read Section 4.2 of Froehlich-Spencer-Wayne 1986, see Section 8, nothing may be added that claims priority):

> For the cubic equation on Z^d with independent bounded V_x that have bounded densities, small hopping 0 < |eps| <= eps_0 and lambda != 0, almost every V has the following property. There are exact solutions, very small and almost periodic in time, on invariant tori of full dimension: every eigenfunction of H = eps Delta+V has a positive action and its own frequency, the frequencies are rationally independent, and the actions decay like exp(-c|x|^beta), where beta < 1 can be chosen. For small hopping this answers the last item of problem (b) in Bourgain's paper of 2006, almost-periodic solutions "on a full set of frequencies", for his equation (1.1). The proof was found and checked by AI systems; no mathematician has checked it. It uses another result of this project, a quantitative non-resonance theorem for the eigenvalues of the Anderson model.

It is correct to add: "for most choices of the amplitudes in a product set" (this is (ii)), and "the mode n carries, besides its own oscillation, a forced oscillation with the frequencies of the inner modes, which can be larger".

**Sentences that must not be used:** "solves Bourgain's problem" without "small hopping" and "equation (1.1)"; "for every hopping"; "for every nonlinearity |u|^{2p}u" (this needs Section 13); "for Bourgain's model (1.2)"; "for all, typical or generic initial data"; "a set of positive measure in phase space"; "nonlinear Anderson localization"; "all solutions stay localized"; "|<phi_n,u(t)>| stays bounded below" (false in general for shell modes, see place 8); "first full-dimensional tori for a lattice Schroedinger equation" (Froehlich-Spencer-Wayne and Poeschel have them without hopping).

## 3. The eleven places of the order

**Place 1, the KAM step with two radii (Prop. 29): OK.**
- *Small radius.* |P^high|_{s,r,w} <= (r/rhob)|P^high|_{s,rhob,w} <= e by (2.2), so |P|_{s,r,w} <= 2e = eh, and Prop. 24 applies word for word with eh in the place of e. Its R is exactly P^low (all terms of degree <= 2, no truncation in k). Therefore the terms of degree <= 2 in {P^high,F} are included in its bound: the bracket is <= C Q sig^{-2}|F|_r|P^high|_r <= C Q sig^{-2}eh^{0.9}e at the radius r. Test with a cubic term c z^3 of P^high and a linear term f z of F: the bracket is a multiple of cf z^2, its norm is of the size cf at every radius, and |P^high|_r|F|_r is of the size (cr)(f/r) = cf. So the scaling is right.
- *Large radius.* F has degree <= 2, so none of the four terms of its norm grows with the radius: |F|_{rhob,w} <= |F|_{r,w} <= eh^{0.9}. Lemma 5' holds for every F, every radius and every weight with 𝔣 <= 1/2; at the radius rhob it gives |P_+-P^high| <= 4𝔣|P^high|+8𝔣|P^low| <= 12𝔣 <= eh^{0.85}. In the KAM steps the weights are 1 and w_{m+1}; w^{3/2} is needed only before the opening.
- *Actions.* On the large domain |y_c| < rhob^2 <= rho^2, much less than rho tau_c, so (rho tau_c+y_c)^{1/2} is analytic there in all N steps. The terms y_ly_{l'} have coefficients <= R^Cr_f^{-2} and norm <= R^Cr_f^{-2}rho^2 = rho^{1.99} at the radius rho. They have degree 4, so they stay in P^high.
- *All N steps.* r_{nu+1} = eh_nu^{0.3}r_nu <= (1/2)eh_nu^{1.3}rhob_nu <= eh_nu^{1.25}(1-sig)rhob_nu = e_{nu+1}rhob_{nu+1}. P^high changes by sum eh_nu^{0.85} <= rho^{250}, so |P^high| <= rho^{1.9}+rho^{250} <= 1 always.

**Place 2, order of the choices and numbers: OK.** The order is J = 1300 (absolute); A, N (depend on beta); C, b, s of (P5) for M = 2602 (depend on M, d, D_0, V_*, eps, not on A); kap_2; kap_3; kap_1; kap_0; L_0. No constant uses a later one. eps_0 comes only from Lemma 2 (and from (P2)-(P4) in (i)) and does not depend on M. Script a checks 45 inequalities with exact exponents for A^beta = 10^7, N = 102. All hold. The smallest A^beta for which all of them hold is 5.2*10^6. The tightest:

| statement | exact exponent of rho = rho_{m+1} (before losses R^C) |
|---|---|
| r_f = rho_m^{26002} >= rho^{0.005} | 0.0026 |
| (A), (B), order >= 2 of (D): <= rho^{1.95} | 2(1-0.0026) = 1.9948 |
| (E) at r = rho^{310}: <= rho^{366} | 0.38*2598-620 = 367.2 (the text rounds to 987-621) |
| (E) at r = rho: <= rho^{980} | 985.2 |
| P^{sm,1} after the opening: <= rho^{1100} | 1800-620 = 1180 |
| second order in Lemma 31(c): <= rho^{1.9} | 2(1-0.0052) = 1.99 |
| rho/r_f^4 <= rho^{0.75}; r_f^{-2}(q_*/r_f)^2 <= rho^{0.76} | 0.989; 0.79 |
| eh_N <= rho_{m+2}^{2990} | 300(6/5)^{102} = 3.56*10^{10} against 2.99*10^{10} |

Strips: the total loss for theta_l, l in S^{(q)}, is sum_m 2N_*sigma_l^{(m)} = Str_q pi^2/24 = 0.41 Str_q. For the old angles in stage m the quantity 𝓛_m is <= exp(R_m^{beta/2}), by the proof of (10.5): only O(m^{C}) factors can be larger than 1.

**Place 3, the normal form of order 2602 around the torus of stage m (Prop. 30): OK.**
- *All k.* The generator chi_D is a full Fourier series in the old angles. The divisors rho_m^3/W_k are compensated by 𝓛_m and one loss sigma^{(m)} per step; Q_m𝓛_mrho_m^{-6} <= rho_m^{-6.1}. So (12.5) is needed for all k != 0, as stated, and its measure is estimated for all k in place 7.
- *Gauge.* Under u -> e^{-ia}u the monomial e^{ik.theta}y^lq^alpha conj(q)^beta gets the factor exp(ia(sum k_l-|alpha|+|beta|)). For k = 0 this gives |alpha| = |beta|, so only differences of eigenvalues of one ring pair occur, and Lemma 28(a) applies. For k != 0 no relation is needed.
- *What is not removed.* chi_D contains only active q_n and |l| <= 1. A bracket of chi_D with a term of degree D'' has degree D+D''-2 >= D+1 (D'' >= 3). So the terms of degree <= D are final after step D, whatever the terms with |l| >= 2 or with inactive variables produce; new terms of higher degree are treated in their own step. A factor q_a with a inactive cannot disappear, because chi_D does not contain it. So (b) holds for all degrees <= 2J+2.
- *Do they change the coefficients of y_lI_n, I_nI_{n'}?* Only the step D = 3 changes terms of degree 4, by kap_4 = {K_3,chi_3}-{K_3',chi_3}/2. K_3 comes only from P_3, which is <= rho_m^{200}; so all coefficients of kap_4 are <= rho_m^{300}, and kap_4 contains only theta, y and shell modes q_{(m+1,c)^*}.
- *Radii.* rhob_{2J+3} = r_0((1-sig_m)rho_m^{10})^{2J} >= (7/8)rho_m^{26001.1} >= r_f. The sum of the 2600 errors 16𝔣 is <= 2600*16*rho_m^{3.4} <= rho_m.

**Place 4, the opening (Lemma 31): OK.** From the definition of the norm: |||q_c||| <= (2rho)^{1/2}rho^{-1/10}(1+small)+Lipschitz part rho^{1/2}/2, together <= 1.93rho^{0.4} <= q_* = 3rho^{0.4}. All terms of the norm of M∘Op are at most those in (12.6). I checked each of them: d_{y_l}, d_{y_c} (extra factor r^2/rho <= 1), r^{-2}d_{theta_l} (loss 2sigma), r^{-2}d_{theta_c}, r^{-1}w_ad_a, w_aw_bd_ad_b.
- (A), (B): 2|l|+j >= 4, so the power of r/r_f is >= 2; the result has degree >= 4 and norm <= R^C(rho/r_f)^2 at r = rho.
- (C): yes, it is small only because K^f is controlled with w^{3/2}: then b(M) <= 2Q^2e^{-1.5g(M)} with g(M) >= h_1 >= ell_{m+1}/2, while the KAM norm costs at most e^{g(M)}. The gain e^{-ell_{m+1}/4} beats (r_f/r)^2 <= rho^{-620}, since ell_{m+1} is much larger than R_{m+1}^beta. This includes the terms with nu = 0, that is, one inactive z_a and only old angles, for example e^{ik.theta}y_lz_a. (They are small for a simple reason: an inactive mode lives at the outer boundary of B_{m+1}, and the old torus is coupled to the new ring only at the inner boundary.)
- (D): Z is expanded around y = 0, I_c = rho tau_c, I_a = 0. Order 0 is a constant, order 1 gives the frequencies, order >= 2 has degree >= 4 in (y,z) and norm <= R^C(r/r_f)^2.
- (E): D >= 2J+3 gives nu >= 2J+3-2-3 = 2598.
So P°^low <= 2rho^{366}+rho^{1100} <= rho^{360} at r_{m+1} = rho^{310}. The degree 3 part comes only from (C), (E), P^{sm,1} and is <= rho^{800}.

**Place 5, the coefficients (Prop. 30(e), (E_m)(c)), the heart: OK.**
- *y_lI_n, l in S_m, n = (m+1,c)^*.* P^high contributes sum_{a,b in out_m}c_{lab}eta_c(a)eta_c(b), c_{lab} = 2lam delta_{ab}T_{la}+O(rho_m^{0.7}). In T_{ln} = sum_xpsi_l^2(sum_aeta_c(a)psi_a)^2 there are also mixed terms a != b. They are negligible: if a or b is inactive, psi_lpsi_a is exponentially small; if both are active, eta_c(a)eta_c(b) is, by Lemma 28(b). So the coefficient is 2lam T_{ln}+O(rho_m^{0.65}).
- *I_nI_{n'}.* The ring B_{m+1} gives lam(2T-delta T) with T restricted to B_{m+1}. The ring B_m gives the same expression with T restricted to B_m, because (E_m)(c) contains the full quartic form (lam/2)sum_{x in B_m}|sum_apsi_az_a|^4 and this form is invariant under the rotation. The sum is T over Bh_{m+1}. This is why the full form, and not only its average, has to be carried in (E_m)(c).
- *The missing monomials 𝒜* (removed at stage m; active, alpha != beta). For active a, z_a = ±q_{c(a)}+O(e^{-ell_m}), with c(.) injective because the gaps of the block are >= g_{m+1}/2. So alpha != beta stays alpha' != beta', and 𝒜 adds only O(e^{-ell_m}) to I_nI_{n'}. If c(.) were not injective, z_a^2conj(z_b)^2 would produce I_c^2 and the result would be wrong; for good V this cannot happen.
- *Diagonal terms.* The average of |sum psi_nq_n|^4 is 2(sum psi_n^2I_n)^2-sum psi_n^4I_n^2, so C_{nn} = lam T_{nn} = 2lam(1-1/2)T_{nn}, and C_{nc} does not depend on tau_c.
- *One stage later* the l in S^{(m+1)} and the a in out_{m+1} get C_{la} = 2lam T_{la} from the same quartic form, without any contribution of kap_4. So (E_{m+1})(c) holds with rho^{0.75}, and the KAM steps change it by <= 4rho^{248}.
- *Numerical check.* Script f carries out this scheme on chains with two and three rings and resonant shell pairs. In case B (three rings) the worst deviation is 2*10^{-8} for C_{nn'} and 1.5*10^{-9} for C_{ln} (largest entry 2lam T = 2*10^{-5}). Script g checks the identity with the set 𝒜 (9810 index tuples, largest removed coefficient 0.24) and random diagonal perturbations: error 4*10^{-12}.

**Place 6, the twist (Prop. 33, (12.2), (12.7), (12.8)): OK.**
- *V_x, x in B_{q'}, q' in {q-1,q}.* delta_{q''}(n) depends on V_x only for q'' >= q'-1. d(E_n)/dV_x = psi_n(x)^2 exactly for ring modes and up to e^{-ell_{q(n)-1}} for shell modes. So the speed of k.omega+j.Omega in V_x is D_x+O(kap rho_{q'-1}^{0.7}), for x in either ring; both contributions delta_{q(n)-1}(n), delta_{q(n)}(n) of a shell mode are in the error. For q = 1 only q' = 1 occurs, delta_0 = 0, and rho_0 = exp(-L^beta) is smaller than every fixed power of L^{-1}.
- *tau_{n_0}, n_0 in S^{(q)}.* It enters delta_{q''}(n) only for q'' >= q. The modes n with T_{nn_0} != 0 have q(n) in {q-1,q,q+1}; for them delta_q(n) has the speed 2lam rho_q(1-delta/2)T_{nn_0}, up to rho_qrho_{q-1}^{1/2}. For the shell modes n with q(n) = q+1 this is the chain rule for the eigenvalues of the block together with Lemma 28(c). For modes with q(n) >= q+2, and for all contributions q'' > q, the speed is at most rho_{q+1}^{0.9}, which is far below rho_qrho_{q-1}^{0.4}. The sum over the modes costs only R^C. So (12.8) holds, also for normal modes in X and for shell modes n_0. Then sum_nc_nT_{nn_0} = sum_xpsi_{n_0}(x)^2D_x is an identity.
- *Constants.* Case 2: the bracket is >= kap T_{n_0n_0}-2kap/(3.9|Bh_q|) >= 0.487kap/|Bh_q|, and 0.487 minus the error is >= 1/3. Case 1: 1/4.1 minus the error is >= 1/6.
- *What the choice depends on.* D_x(V*) at one fixed point V* of the cell, and (k,j). On the cell D_x varies by at most C kap R_{q-1}^{-3d-9} <= kap R_q^{-2d-1}, because R_{q-1} = R_q/A with a constant A. The direction does not depend on tau or on V inside the cell. This is what the Fubini argument needs.
- *Numerical check.* d omega_n/d tau_{n_0}/(lam rho_{n_0}) minus (2T-diag T)_{nn_0}: at most 1.2*10^{-5} in case B and 2.4*10^{-5} in case G, for all n, n_0 including shell modes (entries 0.54 and 0.92). d omega_n/dV_x-psi_n(x)^2: at most 5*10^{-5}, and 7*10^{-3} for a pair of modes of ring 1 with gap 10^{-2} (this is the size rho/gap that one expects).

**Place 7, the measure (Prop. 34): OK.** All thresholds are <= 2rho_m^3/W_k, the twist is >= |lam|rho_mR^{-C}. For fixed k the number of steps and of vectors j is <= R_{m+1}^{C(J)}. The bad set of one condition has diameter <= R^Crho_m^2/(|lam|W_k) in tau_{n_0}, or <= R^Crho_m^3/W_k in V_x on each of <= R^C cells. sum_k1/W_k <= 2 over all labels in 𝒰, also the labels that do not occur for the given V. So stage m fails with probability <= R_{m+1}^Crho_m^2. The two-point inequalities hold on the arbitrary set Pi of parameters that reach the step, so it does not matter that Pi has holes. "First violated condition" gives a union of measurable sets. The conditional density of V_x is <= D_0 by independence.

**Place 8, the limit (12.7): OK.**
- *Domains.* With t starting at 3/4 the strips grow by sum 2chi_* < 1/8. (12.9): |y'_l| <= rho^2+r_*^2chi_* <= rho^{1.4} is far inside |y| < rho_m^2/4, and |z'_a| <= rho^{0.49} < rho_m/2.
- *Convergence.* Cauchy's estimate on |t| <= rho_{m+1}^{-0.4} is correct: the three conditions are 2rho_m^{180}rho_{m+1}^{0.1} <= 1/4, rho_{m+1}^{1.0} <= rho_m^2/4, rho_{m+1}^{0.09} <= rho_m/2; the last one needs 0.09A^beta > 1.
- *Equation.* At (theta,0,0) with u = 0 outside Lam_m the vector fields of the terms of degree >= 3, of Gam_m and of the outer Hamiltonian vanish. The remaining errors tend to 0. OK.
- *Independence for every k.* The threshold rho_m^3/W_k is not uniform in k and m, but it does not have to be. For fixed k != 0 the number W_k is fixed, and |k.omega| >= rho_m^3/W_k-2|k|rho_{m+1}^{0.9} for all large m, with rho_{m+1}^{0.9} = rho_m^{9*10^6}. So k.omega != 0 for every k.
- *(12.12).* For a shell mode <psi_n,u> = g_n(old angles)+rho_n^{1/2}(e^{-i theta_n}+h_n). The claim f_a = z_a+f_a^1 with small derivatives is correct: only the maps of stage q-1 act on <psi_a,u>, a in out_{q-1}; the normal form moves q_a by rho_{q-1}^{0.9} on discs of radius rho_{q-1}^{1/2}. g_n does not depend on theta_n, so it does not touch the Fourier coefficient at e^{-i theta_n}. In script f, case G, g_n = 9.65rho_n^{1/2} for one shell mode, and the coefficient is still rho_n^{1/2}(1+10^{-9}). In this case |<psi_n,u(t)>| cannot be bounded below in general, and the text does not claim it.
- *Injectivity, homeomorphism.* Uniqueness in l^2 (bounded H, locally Lipschitz nonlinearity), Kronecker's theorem on T^S with (iii), and the non-zero Fourier coefficients give theta = theta'. This argument is shorter than the one of Theorem E and does not need lower bounds. Compactness gives the homeomorphism. Bohr almost periodicity in l^2 follows from the continuity of U on the compact group T^S.

**Place 9, all eigenfunctions (Lemma 35): OK.** (a) holds with room. (b) Existence and uniqueness of j(n): the modes with |mu_j-E_n| >= delta^{1/2} carry at most delta, those with centre beyond 4dR_m at most e^{-mu_1R_m}, and by (P4) for pairs at most one other j is left when gam_V(1+4dR_m)^{-tau_*} > 2delta^{1/2}; this is true for all m if L >= L_1(V). Injective: two orthonormal vectors cannot both be close to one line. Surjective: a missing phi_j would have sum_n<phi_j,psi_n>^2 <= sum_n||psi_n-phi_{j(n)}||^2 < 1, a contradiction because (psi_n) is a basis. The sum over all m converges since |S^{(m)}|e^{-ell_{m-1}} is summable. So every eigenfunction is reached exactly once. In script g (d = 1, three true rings) the map is injective, every eigenfunction away from the outer boundary is reached, and the distance is <= 8*10^{-8}.

**Place 10, hypotheses on V: OK.** Nothing uses equal laws or a density that is positive somewhere. (P5) is used only for the sets B_m and Bh_m. Each site lies in a box inside the set with all sides >= min(R_{m-1},R_m-R_{m-1}) >= L, so the sets are regular in the sense of the eigenvalue paper. Its Theorem 3(iv) holds for every fixed eps, every number of eigenvalues, and all choices of different indices at once; the set of coefficient vectors k, |k|_1 <= 2602, is finite. (P2)-(P4) enter only in Lemma 35.

**Place 11, attempts to break the statement:** Section 5.

## 4. Step-by-step check

| # | Step | Result |
|---|---|---|
| 1 | 12.1 scales; R_{m+2}^C <= rho_m^{-1/1000}, rho_{m+2}^{-C} <= exp(ell_m/10) for L >= L_0; needs beta < 1 | OK |
| 2 | (G2'), (G3') by (P5); P(not good) <= C/L | OK, fix 1 |
| 3 | Lemmas 20(a), 23(a),(b) with R_{m+1} = AR_m instead of 2R_m: the proofs use only ||Err|| <= R^Ce^{-4ell_{m-1}}, |D| <= rho_{m-1}^{1/2}, small cells | OK, fix 5 |
| 4 | (psi_n)_{n in S} is an orthonormal basis; every mode is opened exactly once, out_m one stage later as shell modes | OK |
| 5 | Lemma 28(a)-(d) | OK; numerically confirmed (g), (d) needs decay rate > 3/2, true for eps <= eps_0 |
| 6 | Prop. 29 | OK (place 1) |
| 7 | 12.3: strips, 𝓛_m, (E_0) | OK |
| 8 | (12.3): the form of Gam_m in the block, Y, G_{m+1} | OK |
| 9 | delta_m(n) for shell modes, exponent 0.55 -> 1/2 | OK, fix 3 |
| 10 | (12.4) with w^{3/2} | OK: two weights in the numerator are compensated by the decay of two eigenfunctions |
| 11 | Prop. 30(a)-(d) | OK (place 3); (d): at most 4^{2J}rho_m^{-40J} <= r_f^{-3} |
| 12 | Prop. 30(e) | OK (place 5) |
| 13 | (12.6), classes (A)-(E) | OK (place 4) |
| 14 | Lemma 31(a)-(c) | OK |
| 15 | N KAM steps; (11.8) with k = 0 | OK: |Omega_a-Omega_b| >= g_{m+1}/2-2rho^{0.9} |
| 16 | Lemma 32 (boundary terms) | OK: |psi_a(x)|/w(a) <= R^Ce^{-ell_{m+1}} |
| 17 | (E_{m+1})(a)-(d) | OK |
| 18 | Prop. 33 | OK (place 6) |
| 19 | Prop. 34 | OK (place 7) |
| 20 | (12.9)-(12.11), equation, independence | OK (place 8) |
| 21 | (12.12), (v), injectivity, (iv) | OK (place 8) |
| 22 | Lemma 35, (i) | OK (place 9) |
| 23 | the transfer of (v) to phi_n: ||psi_n-phi_n|| ||u|| <= rho_n^{1/2}/200 | OK, since rho_m^{-1} <= exp(ell_{m-1}/10) |
| 24 | 12.9, Remark 1 (ordering, size of the actions) | OK |
| 25 | 12.9, Remark 3 (other nonlinearities) | plausible, not proved; must not be claimed from this text (fix 6) |

## 5. Attempts to break the claim

1. *A resonant pair of sites on the two sides of a ring boundary.* Then the shell modes are strongly mixed and the ring modes are useless. Cases A, B, D of script f have such pairs (potentials that differ by 3*10^{-3} to 5*10^{-3}, hopping 5*10^{-3}): the tori exist, error of the solution <= 9*10^{-9} (relative to the own amplitude of each mode) up to t = 3000.
2. *A resonant pair inside the first ring together with a shell block of four modes* (case C): the torus is there. The error 10^{-5} occurs only in the two resonant modes of ring 1 (gap 10^{-2}, truncated normal form); in all other modes it is <= 2*10^{-9}.
3. *Outer amplitudes much smaller than the influence of the inner torus* (case G, actions 10^{-3} against 10^{-14}): the forced oscillation is 10 times the own amplitude. The own frequency is present with the predicted coefficient. Error <= 8*10^{-9}.
4. *Extremely close eigenvalues* E_n, E_{n'} against actions exp(-R^beta). Inside Bh_m all gaps are >= R_m^{-kap_2} for good V. For modes in distant rings the difference omega_n-omega_{n'} is covered by (12.5), (11.8) with thresholds rho_m^3/W_k: k = e_n-e_{n'}, kap = 1, D_x = psi_n(x)^2-psi_{n'}(x)^2, which is not small near the inner mode. So such pairs are excluded with probability R^Crho_m^2, summable. OK.
5. *Higher resonances with large k.* The twist grows with kap = max|k_n|, W_k beats the number of k. OK.
6. *The case of the dichotomy where all D_x vanish,* k = e_1-e_2 for a symmetric resonant pair: 2T-diag T has the entries 1/2 (diagonal) and 1 (off the diagonal), so the twist in tau_{n_0} is |1/2-1|lam rho. It is not zero. A linear program over all real (k,j) on true rings gives a worst value of 26 in units in which the proof needs 1.
7. *Structured potentials.* For V = 0 and d >= 3 all small solutions disperse, so there is no torus at all. No contradiction: such V form a null set, and (G1), (G2') fail for them.
8. *Conserved quantities.* The l^2-norm of U(theta) must be constant; so ||U(theta)||^2 must be sum rho_n+corrections independent of theta. In script f the solution agrees with the exact flow, which conserves it.
9. *beta -> 1.* A, L_0 -> infinity, and for beta >= 1 the construction fails, because exp(-ell_m) with ell_m << R_m is no longer smaller than the actions. The theorem excludes beta = 1. OK.
10. *Infinite product of tori.* Is U really defined on the whole infinite torus for one parameter tau? Yes: (E_m) holds for all m at the same (V,tau), and the convergence is uniform.

## 6. Computations (all my own; 1 core)

| Script | What it does | Result |
|---|---|---|
| a_exponents | 45 inequalities of Section 12 as inequalities between exponents | all hold for A^beta = 10^7; the smallest admissible A^beta is 5.2*10^6 |
| f_full_torus (C++ and Python) | the scheme of Section 12 on a finite chain: rings, shell blocks, normal form around the old torus, opening of all modes, KAM steps with two radii; comparison with an ODE solver, test of Prop. 30(e), (E_m)(c), (12.12), twist in tau and V | full tori of dimension 6, 9, 8, 8, 10, 10. Errors <= 9*10^{-9} (A, B, D, G), 1.3*10^{-5} (C). Coefficients and twists as predicted (places 5, 6, 8) |
| g_rings | true rings, d = 1 (R = 36, 108, 324) and d = 2: basis, Lemma 28, the quartic identity with 𝒜, Lemma 35, dichotomy by linear programming | everything as claimed for eps = 0.05. For eps = 0.4 Lemma 28(d) fails, as expected |
| h_sizes | lower bounds for L_0 and the size of the solutions | beta = 1/2: L_0 >= 2^{94} and R_1 >= 10^{42} even without the constants of (P5); |u| <= 10^{-10^{20}} |

Limits: the toy runs do not have the ratio ell_m >> R_m^beta of the theorem (rings of 3 to 5 sites). In case D (a ring of two sites) this is visible: a linear coupling 3*10^{-5} between opened and outer modes changes C_{ln} by 2*10^{-4}. In the text such terms are <= exp(-ell_m/2) (this is (E_m)(b) and P^{sm}). In the first run of case G the twist of the modes with actions 10^{-14} is below the cut-off; the second run (actions 10^{-10}) resolves it.

## 7. Fixes and remarks for the author

*Fixes:*
1. After (G3'): "Almost surely H_{B_m} and H_{Bh_m} have simple spectrum (Minami's estimate), so (P5) applies to all tuples of different indices." (Same as fix 1 for Theorem E.)
2. Statement: the null set of V depends on eps, lam, beta. S, psi_n, E_n, T_V, omega, U depend on V and L; S, psi_n, E_n do not depend on tau and lam; A only on beta.
3. 12.4, formula for delta_m(n)-delta_m(n)': eta_c^t are the eigenvectors of 𝔅^0+D'+t(D-D').
4. (E_m): say on which domain Psi_m is defined. It appears only in 12.7 (D'_m(t,rho_m/2), values controlled by (12.10)).
5. "Lemma 20(a) and Lemma 23(a),(b) hold with the same proofs": true (I checked it), but a paper must state them with the new scales. The same for "as Prop. 27", "as in Section 5", "see the proof of Lemma 21".
6. Remark 3 of 12.9 (other nonlinearities) must stay a remark until it is written; Section 13 may replace it.
7. Say once how large the numbers are (A >= 10^{7/beta}, tuples of 2602 eigenvalues, script h), so that nobody looks for physical sizes.

*Remarks:*
8. Class (C): the sentence "By gauge invariance [...] but this is not needed" can be deleted.
9. In (E_m)(c) define 𝒜 as the sum of these monomials with their coefficients in the first term.
10. In Prop. 33 the letter kap again has two meanings.
11. Tell the reader why the full quartic form is carried in (E_m)(c) and not only its average (place 5, second item). This is the main new idea after the two radii, and it is easy to miss.

## 8. Literature

Table with what I read: `audit7-kam/refs/LITERATURE-F.md`. Summary:
- *Full dimension without hopping:* Froehlich-Spencer-Wayne 1986 (actions exp(-|j|^{1+delta}) for d = 1), Poeschel 1990 (exp(-|j|), exp(-log^gamma|j|)), Cong-Shi-Zhang 2023 (eps = 0), Cong-Liu-Zhang-Zhao 2026 (short range, every fixed potential; I read only two pages and saw no hopping). In these works the linear part is diagonal in the sites. Poeschel and Cong et al. reach actions that decay like exp(-log^gamma|j|), more slowly than the actions in Theorem F; in this respect their results are stronger.
- *Full dimension on the circle:* Bourgain 2005 (random Fourier multiplier, exp(-|n|^{1/2})) and his Theorem 4.1 of 2006 (exp(-|n|^alpha), 0 < alpha <= 1); Bernier-Procesi 2026. No localization problem.
- *Full dimension with decaying couplings:* Tong-Li, arXiv:2508.13501: chain of oscillators with couplings eps_n that must decay fast in n.
- *Hopping, but finitely many frequencies:* Bourgain-Wang 2008, Geng-Zhao (random V, hopping eps e^{-c|n|}), Shi-Wang 2024, Liu-Wang. A search summary attributes full-dimensional tori to Geng-Zhao; I opened the paper, and its Theorem 1 has b frequencies, b finite.
- *What Froehlich, Spencer and Wayne say about hopping.* This is the most important open point. Their abstract: tori "for some models of classical, disordered anharmonic crystal lattices"; "our general concepts and techniques extend to other systems, such as disordered, nonlinear Schroedinger equations". Yuan (arXiv:1212.4559, pages 1-3; I read them): their theorem needs frequencies that are "weakly correlated, e.g., to be i.i.d. random variables", and actions about exp(-|j|^{d+alpha}); it "can also be applied to the discrete nonlinear Schroedinger equation with a random potential", written with (-Delta+v) and a convolution type cubic term; "See Section 4.2 in [9] for details". Aubry (arXiv:2212.05771, Section 3.1): "They also conjecture that their theorem remains still valid in general for lattice Hamiltonian where the linear spectrum exhibits complete Anderson localization". Bourgain (2006) states the theorem for eps = 0 and lists eps != 0 as open.
  If Section 4.2 is a conjecture, or a theorem under an assumption on the eigenvalues, then Theorem F proves it for the cubic equation with small hopping, and the paper must say so and cite it. If it is a complete proof, Theorem F is not the first torus of full dimension with hopping; then new are the slow decay exp(-|x|^beta), beta < 1, almost every V, and the proof from (P5). A person must read Section 4.2 before anything is said about "first" or "open since 2006".
- I found no theorem with full-dimensional tori at fixed hopping. This is a statement about my search only.

## 9. What I could not check

- FSW 1986 Section 4.2 (I found no legal open copy; I know only the abstract, the first pages and quotations in later papers); pages 3 ff. of Cong-Liu-Zhang-Zhao 2026.
- (P5) beyond the reading of its proof for AUDIT5E-KAM.md.
- (P2)-(P4) in the form in which the author received them (standard facts for small hopping; (P4) for pairs is Minami's estimate with Borel-Cantelli).
- The regime L >= L_0 by computation.

## 10. Verdict

**VALID WITH MINOR FIXES** (fixes 1-7 of Section 7; all of presentation). The result is conditional only on (P5), which is a theorem of this project, and on standard facts about localization for the identification with the eigenfunctions of H.

Three most serious issues: (1) dependence on (P5) for 2602 eigenvalues and on the earlier AI-audited sections; (2) narrow scope (p = 1, small hopping, extremely small solutions, no phase-space measure), so the public sentence must contain "small hopping" and "his equation (1.1)"; (3) priority: FSW 1986 Section 4.2 and Cong-Liu-Zhang-Zhao 2026 must be read by a person before anything is said about novelty.

*Theorem E is closed:* `AUDIT5E-KAM.md`, final version, sha256 b6793011d00191f42be714ba29995aa4756f2152b25388fe4496b26ad7d384cb, verdict unchanged (VALID WITH MINOR FIXES).

## 11. After the first version: the other audit

I read `AUDIT7.md` (other auditor, final version) after my first verdict was sent. **The verdicts agree** (VALID WITH MINOR FIXES), and so do the main required change (simple spectrum before (P5) is used), the accepted public sentence in its content, and the tightest constants (A^beta >= 5.2*10^6; exponent 367.2 for class (E); 1.99 for the second order in Lemma 31(c)). We found the same formula lam(2T-diag T) by different numerical methods: he solves for complete tori by a fixed point iteration in Fourier space, I carry out the scheme of the text itself. I found no contradiction between the two reports. From his list I take over:
- his required change 2: replace "your first message" by exact references with numbers for (P2)-(P5), and say why B_m and Bh_m are regular sets, also for d = 1;
- his wording for Lemma 35(a): the centres of the modes in out_{m-1} are at distance <= ell_{m-1} (not ell_m) from the surface;
- his remark on polynomial decay: Tong and Li (arXiv:2610.22072v4) have full tori with actions that decay like a power for the quintic equation on the circle, so "polynomial decay is open" must name the equation;
- Johansson-Kopidakis-Aubry 2010 must be quoted next to the theorem.

*Changes against the first version:* this section; the condition before the public sentence in Section 2; the third serious point, the item on Froehlich, Spencer and Wayne in Section 8 and the first item of Section 9 (now with what Yuan writes, which I had not seen); the row on Poeschel in `LITERATURE-F.md`. The check of the proof, the computations, the fixes and the verdict are unchanged. A side result of the audit of Theorem G (AUDIT8-KAM.md): Section 13 treats all p >= 1, so fix 6 above (Remark 3 of 12.9) is settled there.
