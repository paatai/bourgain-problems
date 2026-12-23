<!-- P218, Section 15 of the text of the independent constructor (AI agent bc-052f9c76-043b-5583-90f3-8a7c7588e2ab, Claude Opus 5.6, Grok Build cloud agent), constants in the order of their choice, overview, proof of Remark 1 in 11.9. Received as message(s) 22 between 17:32 and 18:15 UTC, 22 December 2026; joined without changes by the coordinator. Not audited when this file was written. No human has checked this text. -->

MESSAGE 22. Section 15 (priority (4)): constants in the order of their choice for Sections 12, 13, 11; half-page overview; and a written proof of Remark 1 in 11.9 (you said that it is missing). ADDITION, complete.

## 15. Constants in the order of their choice; overview; eigenfunctions of H in Theorem E

### 15.1 Constants of Section 12 (Theorem F, p = 1), in the order of their choice

Data: d, D_0, V_*. Then
1. eps with 0 < |eps| <= eps_0 := e^{-10}(2d(1+4D_0))^{-2} [Lemma 2: q = 2d(1+4D_0)|eps|^{1/2} <= e^{-5}; this implies 2d|eps| <= 1]; or, by Section 14, d = 1 and any eps != 0; then also mu, ν = min(mu,4)/4. Then lam != 0, beta in (0,1).
2. J := 1300 (absolute). All divisors k.omega+j.Omega with |j|_1 <= 2J+2 = 2602 are controlled. Reason: after the normal form the bad monomials contain at least 2J-2 factors q_c^±, each of relative size q_*/r_f <= rho^{0.39} (rho = rho_{m+1}), and one needs 0.38(2J-2)-2*310-1 >= 361.
3. A = A(beta) := least integer with A^beta >= 10^7. Reason: the normal form loses r_f = rho_m^{20J+2} = rho_m^{26002}, and one needs r_f >= rho_{m+1}^{0.005}, where rho_{m+1} = rho_m^{A^beta}.
4. N = N(beta) := least integer with (6/5)^N >= 10A^beta (number of KAM steps in a stage). Reason: (2rho_{m+1}^{300})^{(6/5)^N} <= rho_{m+2}^{2990}. N_* := N+2J+1 (number of losses in the strips per stage).
5. The constants C, b, s of (P5) for tuples of length <= 2J+2.
6. kap_2 (g_m = R_m^{-kap_2}, lower bound of the linear divisors k.E): kap_2 >= (db+1)/s; so (G2'), (G3') fail with probability <= CR_m^{-1}.
7. kap_3 (h_m = R_m^{-kap_3}, size of the cells): large compared with kap_2 and d, such that on a cell psi_n^2 changes by at most R_m^{-4d-10} and the eigenvalues change by much less than g_m (Lemmas 20, 23, 28).
8. kap_1 (Q_m = R_{m+1}^{kap_1}): Q_m is larger than the number of all variables and than |.|^* of all frequencies in the stages m, m+1; these are powers of R_{m+1} whose exponents depend on kap_2, kap_3.
9. kap_0 (smallness condition eh <= (sig/(Q𝓛))^{kap_0} in Prop. 24, 29): absolute for p = 1.
10. L_0: such that for L >= L_0 and all m >= 0: R_{m+2}^C <= rho_m^{-1/1000}, rho_{m+2}^{-C} <= exp(ell_m/10), 𝓛_m <= exp(R_m^{beta/2}), 2rho_{m+1}^{300} <= (sig_{m+1}/(Q_{m+1}𝓛_{m+1}))^{kap_0}, sum_k1/W_k <= 2, for the finitely many constants C which occur. (Possible because log R << R^{beta/2} << R^beta << R^{(1+beta)/2}.)
11. L(V) >= L_0 for almost every V: from Borel-Cantelli (Prop. 34) and, only for (i), from (P2)-(P4) (Lemma 35). Then L = 2^i >= L(V), and then tau in T_V.
C always depends only on the data and on constants chosen before, never on L, m, k.

*Quantities of stage m (all are determined by 1-10).* R_m = A^mL, ell_m = R_m^{(1+beta)/2} (width of the shells), rho_m = exp(-R_m^beta) (size of the actions), e_m = rho_m^{300}. Strips: Str_q = R_q^beta/10 (so e^{Str_q} = rho_q^{-1/10}), sigma_l^{(m)} = Str_q/(8N_*(m-q+1)^2) for l in S^{(q)}, total loss <= Str_q/2; sig_m = 1/(16N_*(m+1)^2). W_k = prod_n(1+k_n^2R_{q(n)}^{d+1}). Thresholds of the divisors: rho_m^3/W_k in (12.5), eh_nu^{1/100}/W_k <= 2rho_{m+1}^3/W_k in the KAM steps of stage m+1. KAM steps of stage m+1: e_{m+1,0} = rho_{m+1}^{300}, eh_nu = 2e_{m+1,nu}, e_{m+1,nu+1} = eh_nu^{5/4}; radii r_{m+1,0} = rho_{m+1}^{310}, r_{m+1,nu+1} = eh_nu^{0.3}r_{m+1,nu} and rhob_nu = (1-sig_{m+1})^nurho_{m+1}.

*One stage in a table* (rho := rho_{m+1}; "size" = norm on the domain with this radius):
- end of stage m: P^{low}: size rho^{2000} for every radius in [rho^{2000},1]. P^{high}: radius rho_m/2, size 1; its part of degree 3: rho_m^{200}. P^{bd}: radius rho_m/2, size e^{-ell_m/2}.
- after Rot, (12.4): radius r_0 = rho_m^{1.1}; K: 1; P^{sm}: rho^{1900}.
- after Phi^{nf}, Prop. 30: radius r_f = rho_m^{26002}; K^f: 2; P^{sm,1}: rho^{1800}; P^{e,1}: e^{-1.5ell_{m+1}}. Generating functions for r <= r_f: chi_D <= (r/r_f)^{D-2}, chi_3 <= rho_m^{190}r.
- after Op, Lemma 31: P°^{low}: radius rho^{310}, size rho^{360}. P°^{high}: radius rho, size rho^{1.9}; its part of degree 3: rho^{800}. P^{e,2}: radius rho, size e^{-ell_{m+1}}.
- after N KAM steps: P^{low}: rho_{m+2}^{2000} for every radius in [rho_{m+2}^{2000},1]; P^{high}: radius rho/2, size 1; P^{bd}: radius rho/2, size e^{-ell_{m+1}/2}.
- frequencies: stage m changes them by <= rho_m^{0.95} (modes with q(n) <= m), <= rho_m^{0.9} (shell modes in 𝒴_{m+1}^*). Measure: stage m costs <= R_{m+1}^Crho_m^2.

### 15.2 Changes in Section 13 (Theorem G, p >= 1)

Order: p; P_0 := (p+1)(p+2) [exponent lost in one division: threshold rho_m^{p+2}, |1/d|^* costs its power p+1]; b_0 := P_0+4 [in each step D the radius shrinks by rho_m^{b_0}; needed: b_0-P_0-0.1 > 3.5]; M := 100p^2P_0 [needed: M/2-2p(P_0+1)-4p^2b_0 >= 1 and M/2-2p(P_0+1)-2pb_0 >= M/4]; J := 5M [needed: 0.38(2J-2p)-2(M+10)-1 >= M+60]; A^beta >= 10^4p(2Jb_0+2) [r_f = rho_m^{2Jb_0+2} >= rho_{m+1}^{1/(10^4p)}]; N, N_*, (P5), kap_2, kap_3 (exponent -(p+4)d-10), kap_1, kap_0 (depends on p), L_0, L(V) as before.
In the table: 300 -> M, 310 -> M+10, 2000 -> 4M, 1900 -> 4M-1/2, 1800 -> 4M-1, 360 -> M+50, 26002 -> 2Jb_0+2; the bound for the part of degree 3 is replaced by (c1): the parts of the degrees 3,...,2p+1 are functions of the actions up to rho_m^{M/2}. Thresholds: rho_m^{p+2}/W_k and eh^{1/(50(p+1))}/W_k, W_k := prod_n(1+k_n^2R_{q(n)}^{d+1})^p. Measure of stage m: R_{m+1}^C(rho_m^{p+2}+rho_m^{2/p}).

### 15.3 Constants of Section 11 (Theorem E, p = 1), in the order of their choice

1. eps, lam, beta as above. 2. N := least integer with (5/4)^N >= 2^{1+beta} (so N <= 7). 3. v_* := max(2,4/(1-2^{-beta})) [(11.9): e_m^{v_*} <= r_m <= e_m^{1.8}]. 4. J := least integer with 0.79J >= 600v_*+302 [Lemma 22(a): r^{-2}(Gq^2)^J <= rho_m^{0.79J-600v_*} <= rho_m^{302}]. 5. The constants of (P5) for tuples of length <= 2J. 6. kap_2 (g_m = R_m^{-kap_2}; probability of (G2), (G3)). 7. kap_3 (h_m = R_m^{-kap_3}, cells). 8. kap_5 (G = R_m^{kap_5} bounds the coefficients of the normal form in Lemma 21; G >= (16J G_{J+1})^2; depends on J, kap_2, kap_3). 9. kap_4 (r_{m+1} = R_{m+1}^{-kap_4}r_{m,N}; loss of radius in the rotations of the shell blocks, |eta_c(a)|^* <= R_{m+1}^C). 10. kap_1 (Q_m = R_m^{kap_1}). 11. kap_0 (Prop. 24; absolute). 12. L_0, L(V).
*Quantities:* R_m = 2^mL, ell_m = R_m^{(1+beta)/2}, rho_m = exp(-R_m^beta/300), e_m = rho_m^{300} = exp(-R_m^beta), e_{m,nu} = e_m^{(5/4)^nu}, r_1 = e_1^2, r_{m,0} = r_m, r_{m,nu+1} = e_{m,nu}^{0.3}r_{m,nu}, gam_{m,nu} = e_{m,nu}^{1/100} <= rho_m^3, Str_m = R_m^beta/3000, sigma_n^{(m)} = Str_q/(100(m-q+1)^2) (n in S^{(q)}), sig_m = 1/(100m^2), W_k as in 15.1 (n in 𝒩_{q(n)}).

### 15.4 Overview of the proof of Theorem F (half a page, for readers who are not KAM experts)

Without the nonlinearity every eigenfunction phi_n of H is an independent oscillator; fixing its action |c_n|^2 = rho_n > 0 for every n gives an invariant torus with one angle for each eigenfunction. We show that this infinite dimensional torus survives, slightly deformed, for most choices of sufficiently decaying actions.

We cut Z^d into rings with radii R_m = A^mL and construct the torus ring by ring. By localization the modes of a ring are exponentially concentrated; the modes near the boundary of two rings are taken from both rings together and are treated one stage later. So each stage uses finitely many modes and finitely many V_x. The actions in the m-th ring have the size rho_m = exp(-R_m^beta), beta < 1. Then powers of R_m (numbers of modes, inverse spectral gaps) are negligible against 1/rho_m; boundary effects exp(-R_m^{(1+beta)/2}) are smaller than all powers of rho_m and rho_{m+1}; and rho_{m+1} = rho_m^{A^beta} is such a high power of rho_m that the smallness of the next ring pays for all losses rho_m^{-C} of a stage.

In one stage we diagonalize the quadratic energy of the new modes, remove by explicit changes of variables all terms up to degree 2602 which are not functions of the actions (Birkhoff normal form), give the new modes their actions, and reduce the remaining error by finitely many Newton steps (KAM steps) below a high power of rho_{m+2}.

Here one divides by integer combinations d = sum k_nomega_n+sum j_nOmega_n of the frequencies, and one must show that they are rarely small. If V_x varies, d moves with the speed D_x = sum_n c_npsi_n(x)^2, c = (k,j). If all D_x are small (this happens, e.g., for two resonant sites), we vary the action of the mode n_0 with the largest |k_n|: because of the nonlinearity d then moves with the speed lam(2sum_xpsi_{n_0}(x)^2D_x-k_{n_0}sum_xpsi_{n_0}(x)^4), and the second term dominates. So for every k != 0 one of the parameters moves d, and |d| < delta holds only on a set of measure <= delta R_m^C/rho_m. For k = 0, d is a combination of at most 2602 eigenvalues of H in a ring (up to small errors), and the Wegner type estimate (P5) suffices. This is all the arithmetic information on the spectrum that is needed.

Stage m+1 changes the torus in the earlier rings only by the relative amount rho_{m+1}^{0.3}. So the tori converge, and the limit solves (NLS). Every mode n keeps its own frequency omega_n, with a Fourier coefficient of modulus rho_n^{1/2} up to one per cent; the frequencies are rationally independent, and the modes correspond one to one to the eigenfunctions of H on Z^d.

### 15.5 Written proof of Remark 1 in 11.9 (Theorem E: almost all eigenfunctions of H are excited)

**Lemma 43.** Let V, L, S be as in Theorem E, and assume (P2), (P3) and (P4) for pairs (true for a.e. V). Let phi_j be the eigenfunctions of H with the centres x_j. For L >= L_1(V) there is an injective map n -> j(n) from S into the set of all j with ||psi_n-(±phi_{j(n)})|| <= e^{-ell_m} for n in S n 𝒩_m, and #{j : j is not in j(S), |x_j|_inf <= R} <= C_VR^{-(1-beta)/2}#{j : |x_j|_inf <= R} for all large R.
Proof. (1) Let n be in S n 𝒩_m. (H-E_n)psi_n consists of the hopping terms from B_m to its complement; so its norm is <= delta := R_m^Ce^{-4ell_m}. The first part of the proof of Lemma 35(b) uses only this and (P2)-(P4). It gives exactly one j(n) with ||psi_n-(±phi_{j(n)})||^2 <= 2(delta+e^{-mu_1R_m}) <= e^{-2ell_m}, and n -> j(n) is injective.
(2) |x_{j(n)}-x_n| <= C_Vlog R_m: we have |phi_{j(n)}(x_n)| >= |psi_n(x_n)|-e^{-ell_m} >= R_m^{-C}, and by (P3) |phi_j(x_n)| <= C(1+|x_n|)^{A_0}(1+|x_n-x_j|)^{A_0}e^{-mu_1|x_n-x_j|}.
(3) Let Lam_R := {|x|_inf <= R}, N(R) := #{j : |x_j|_inf <= R}. If K = K_V is large, (P3) gives sum_{y not in Lam_{R+K log R}}phi_j(y)^2 <= R^{-2d-2} for all j with |x_j|_inf <= R. Since sum_jphi_j(y)^2 = 1 for every y, N(R)(1-R^{-2d-2}) <= |Lam_{R+K log R}|. As N(R) <= CR^{2d+1} by (P2), N(R) <= |Lam_R|+C_VR^{d-1}log R.
(4) By Theorem E(i), S contains at least |Lam_R|(1-CR^{-(1-beta)/2}) elements n with |x_n|_inf <= R-C_Vlog R. By (2) their images have centres in Lam_R, and they are different. So with (3) at most C_VR^{d-(1-beta)/2} of the j with x_j in Lam_R are not in j(S), and N(R) >= |Lam_R|/2. []

(End of Section 15.) All points of your list of 17:45 are now answered: (2) = messages 18-20 and the top of 21; (3) = message 21; (4) = this message. Until 19:45 I reread Sections 12-14 once more as a referee and send errata if I find any. Questions of the auditors have priority.
