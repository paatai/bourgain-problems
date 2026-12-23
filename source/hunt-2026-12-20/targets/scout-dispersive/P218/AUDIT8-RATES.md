# P218, audit of Section 16: Theorem I (other rates of decay of the actions) and Corollary 44

Status: FINAL, 22 December 2026, 19:15 UTC (first verdict 18:56 UTC; the verdict is the same). **Verdict (Section 9): VALID WITH MINOR FIXES.** I assumed that the proof contains an error and looked for it at the six places of the order and elsewhere. I found no error and no gap in Theorem I: every comparison of scales in Sections 12 and 13 follows from (S1)-(S6). Corollary 44 is proved, but the sentence that explains it says more than it gives.

Object: `audit8/CONSTRUCTOR5-section16-rates-of-decay-frozen-1830.md`, sha256 871c412f1c38f3d82888fe913c37d13f4f2f72e45c801ac37f83717450810539 (checked).
Read with it, line by line: Section 12 (`audit7/...section12-frozen-1732.md`, 5f43fcbc...), Section 13 (`audit8/...section13...`, b6e47cfe...), Section 14 (6d90359b...), Section 17 (59462284...), Sections 11 and 15, the parts of Sections 1, 2, 5, 10 that they quote, and the eigenvalue paper `papers/p218-eigenvalues-anderson-model-nonresonance.tex` (bf9d1e51...) for (P5). After my own list was complete I compared it with AUDIT7.md, AUDIT7-KAM.md, AUDIT8-LOC.md, and at the end with AUDIT8.md and AUDIT8-KAM.md (the audits of Section 13). None of them changes a relation between the scales. Fix 3 of AUDIT8-KAM.md (for p > 1000 one needs R_{m+1}^C <= rho_m^{-1/(1000p)}) is contained in (S3).
Taken as given, as ordered: Theorems F, G, H (Sections 12-14). So this audit answers only one question: are the relations (S1)-(S6) between the scales all that these sections use?
Written by an AI agent (hostile referee). No human has checked this audit.

Notation: λ_m = -log rho_m; "S12 l. 31" is line 31 of the frozen Section 12, and so on. "Room" is the factor by which an inequality between exponents holds in the worst case.

## 1. Claim as stated

A scale is R_0 = L < R_1 < ... (natural numbers), ell_m, λ_m > 0, rho_m = exp(-λ_m). The relations (S16 l. 12-17), in short:
(S1) 100R_m <= R_{m+1} <= R_m^a, 2ell_m <= ell_{m+1}, ell_m <= R_m/20. (S2) A_0λ_m <= λ_{m+1} <= A_1λ_m. (S3) for every C: C log R_{m+2} <= λ_m if L >= L_0(C). (S4) λ_{m+2} <= c_p nu ell_m, c_p = 1/(100M). (S5) there are losses with sum a_j <= 1/(4N_*) and 𝓛_m <= exp(λ_m/C) for every C. (S6) 2nu ell_{m-1} <= mu_1R_m (only for the eigenfunctions of H).

**Theorem I.** Under (S1)-(S6) Theorems F, G, H hold with rho_n^0 = exp(-λ_m), n in S^(m), with |omega_n-E_n| <= exp(-λ_{m-1}/2) and |U(theta)_x| <= exp(-λ_q/3) for x in B_q. The relations hold for
(1) λ_m = (log R_m)^κ, κ > 2, R_m = L^{a^m}, ell_m = R_m^{1/2}: then exp(-a^{2κ}(log|x_n|)^κ) <= rho_n^0 <= exp(-(log|x_n|)^κ) for m >= 3;
(2) λ_m = R_m^beta (Theorems F, G);
(3) λ_m = c_0R_m, R_m = A^mL, ell_m = R_m/20, A >= max(A_0,nu/mu_1), 0 < c_0 <= c_p nu/(20A^2): then |U(theta)_x| <= exp(-c_0|x|_inf/3).

**Corollary 44.** sup_t ||u(t)-sum_n rho_n^{1/2}e^{-i(theta_n+omega_nt)}phi_n|| <= 3rho_0^{1/10}(sum_n rho_n)^{1/2}.

## 2. Does it answer the sheet's question?

The sheet quotes Bourgain-Wang (2008): "In order to construct almost-periodic solutions, we will need more informations on the spectrum of the linear operator H = eps Delta+V." Theorem F already treats this. Theorem I changes only the actions: it shows that the rate exp(-|x|^beta) was a choice and not a limit.

For Bourgain's list of 2006 (Illinois J. Math. 50, p. 184) Theorem I is the version *with hopping* of a remark that he makes in problem (a) for eps = 0. There the theorem of Froehlich-Spencer-Wayne has actions exp(-|j|^{1+delta}); Poeschel reached exponential decay, and "we may go up to decay I_j < exp -(log|j|)^{1+delta}, but the case of polynomial decay rate remains open" (quoted from AUDIT5D-KAM.md, item 8.1, whose author read the page). With hopping one now has: exponential decay (case 3), and slow decay for κ > 2. The range 1 < κ <= 2 and polynomial decay are not reached. The text should say this.

## 3. Step-by-step check

### Place 1. Every comparison between R_m, ell_m, λ_m, numbers of modes, strips, thresholds, probabilities

I read Sections 12 and 13 three times with this question only. All exponents are checked with exact fractions in `relations.py` (42 rows for Section 12, 35 for Section 13 and each p = 1,...,30, 6 for Corollary 44): the forms are minimised over all scales allowed by (S2), (S4), and R_{m+2}^C, constants, Q_m, 𝓛_m, 1/sig_m are counted as rho_m^{-1/1000}. No row fails. Negative controls fail as they should.

**Section 12.**

| # | Line | What is compared | Follows from | Result |
|---|---|---|---|---|
| 1 | 31 | R_{m+2}^C <= rho_m^{-1/1000} | (S3) | OK |
| 2 | 31 | rho_{m+2}^{-C} <= exp(nu ell_m/10), "used without comment" | (S4), but in case (3) *only for* C <= 10M | OK, see item 33 |
| 3 | 33-36 | abs(Bh_m) <= CR_m^d; probability sum_m CR_m^{-1} <= C/L; (P5) for the sets B_m, Bh_m with uniform constants | (S1); item 35 | OK |
| 4 | 36, 179 | cells: psi_n(x)^2 changes by at most R_{q(n)+1}^{-(p+4)d-10} on a cell | R_{m+1} <= R_m^a; item 36 | OK, the changed exponent is right |
| 5 | 38-41 | out_m and in_m disjoint; T_nn >= 1/abs(Bh) | (S1): 0.99-0.10 > 0 | OK |
| 6 | 51 | rho_m^{1/2}+R^Ce^{-4nu ell_m}+R^Ch_{m+1} << g_{m+1} | (S3), (S4), kap_3 >> kap_2 | OK |
| 7 | 52, 53, 117 | R^Ce^{-2nu ell_m}/g_{m+1} <= e^{-nu ell_m} | (S3), (S4) | OK |
| 8 | 53, 54, 114, 150 | distance of a mode in one layer from the other layer: at least 0.86R_m, 0.89R_m; e^{-nu R/2} beats e^{1.5nu ell} | (S1) | OK, no relation between ell_m and R_{m-1} is used |
| 9 | 71 | total loss of the strips; Str_q/2 >= 2; sum_l R_{q(l)}^{-d-1} <= C/L; 𝓛_m; Q_m, 1/sig_m | (S5), (S3), (S1) | OK |
| 10 | 101 | R^Crho_m^{0.1} <= 1; 2000 -> 1900; e^{-nu ell_m/2}rho_m^{-0.3} <= rho_{m+1}^{1900}; e^{-2.5nu ell_{m+1}} | (S3); (S4) | OK; this is the strongest use of (S4): nu ell_m >= 3800λ_{m+1}+0.6λ_m |
| 11 | 105-117 | r_f = rho_m^{26002} >= rho_{m+1}^{0.005}; r_f^{-3} against 100λ_{m+1} and nu ell_{m+1}/2; Q_m𝓛_m <= rho_m^{-0.1} | (S2) lower; (S4); (S3), (S5) | OK, needs A_0 >= 5.2*10^6 |
| 12 | 136-151 | classes (A)-(E), P^{sm,1}, P^{e,2} | (S2) lower; for (C) and P^{e,2}: (S4) | OK; tightest: 0.38*2598-620 = 367.2 >= 366 |
| 13 | 153-159 | eh_0 <= (sig/(Q𝓛))^{kap_0}; g_{m+1} >= rho^{0.9}; eh_N <= rho_{m+1}^{2990A_1} <= rho_{m+2}^{2990}; Lemma 32 | (S3), (S5); (S2) *upper*: only here | OK |
| 14 | 177-183 | sum of R^Crho_{q''}^{0.9}; R^Ce^{-nu ell_{q'-1}} <= rho_{q'-1}^{0.7}; rho_{q'-1}^{0.7} <= R_q^{-C} with q <= (q'-1)+2; R_{q+1}^Crho_{q-1}^{0.1} <= 1 | (S3) *with shift 2*; (S4); (S2) | OK; shift 3 never occurs |
| 15 | 187 | number of cells R_{m+1}^{C(a)}; R_{m+1}^Crho_m^2 <= R_m^{-1}; sum over m | (S3), (S1) | OK |
| 16 | 194-201 | chi_*; domains; t_0 = rho_{m+1}^{-0.4}; A_q <= exp(-λ_q/3) | (S2) lower, (S3) | OK |
| 17 | 204-206 | rho_{m+1}^{1000}; independence: rho_m^3/W_k > 2abs(k)rho_{m+1}^{0.9} for large m | (S4); (S2) | OK |
| 18 | 210-215 | R_q^Crho_{q+1}^{0.3} <= rho_q^{10}; rho_{q-1}^{-3}rho_q^{1.4} | (S2), (S3) | OK |
| 19 | 229-233 | hopping out of Bh_m; gaps of (P4); e^{-mu_1R_m}; ell_1/4 >= ell_0/3; rho_m^{-1} <= exp(nu ell_{m-1}/10) | (S1), (S3), (S4); (S6) | OK, item 30 |

**Section 13** (only what is new).

| # | Line | What is compared | Follows from | Result |
|---|---|---|---|---|
| 20 | 30, 40 | sum_k W_k^{-1/p} <= 2; divisors with the power p+1 in Prop. 24, 29 | (S1); (S3), (S5) | OK |
| 21 | 45-46, 98 | off-diagonal terms e^{-2nu ell_m} -> e^{-nu ell_m} -> e^{-nu ell_m/2} | (S3), (S4) | OK |
| 22 | 77-80 | (13.6): 4M-1/2; e^{3nu ell} against e^{-nu R/2} | (S4): nu ell_m >= (8M-1)λ_{m+1}+0.6λ_m; (S1) | OK, room 7.5*10^9 for p = 1 |
| 23 | 84-98 | r_f >= rho_{m+1}^{1/(10^4p)}; sizes of X_D; e^{-nu ell_m} <= rho_m^{M/2} | (S2) lower: A_0 is exactly this number; (S4) | OK |
| 24 | 114-126 | classes (A)-(E); (3rho/r_f^2)^p <= rho^{p-0.04} | (S2) lower; (S4) for (C) | OK |
| 25 | 128 | eh_N <= rho_{m+2}^{9M} | (S2) upper | OK |
| 26 | 137-138 | rho_{q''}^{0.4} <= rho_q^{p+1}; (13.9) | (S2) lower; (S3) shift 2 | OK |
| 27 | 142-144 | R_{m+1}^C(rho_m^{p+2}+rho_m^{2/p}) <= R_m^{-1} | (S3), C depends on p | OK |
| 28 | 148-150 | chi_* = rho_m^{M/5}rho_{m+1}^{1/2} | (S2) lower, (S3) | OK |

Items that need words:

29. **Is something used that holds only for R_m = A^mL? No.** I looked for each of the following. *Geometric growth in sums over m or q:* only sum R_q^{-1} <= C/L, sum_q rho_q^{c} and sum_m abs(S^(m))e^{-nu ell_{m-1}} occur, all from (S1), (S3), (S4). *R_{m+1}/R_m bounded:* occurs once, in S12 l. 179 (row 4, item 36). *abs(Bh_q) against abs(B_{q-1}):* the twist uses only T_nn >= 1/abs(Bh_q) and powers R_q^C. *Supports in two rings:* the inner ring may be a tiny fraction of the outer one; nothing changes. *Volume of the thin shells:* used only for the density in Theorem E, not here. *Sums over k with W_k:* sum_q abs(Bh_q)R_q^{-d-1} <= C sum_q R_q^{-1}.
30. **ell_{m+1} > R_m is new and harmless.** In case (1) with a > 2 and in case (3) the inner layer in_{m+1} is wider than the whole cube Lam_m (in case (3) ell_{m+1}/R_m = A/20 >= 5*10^5). In Theorem F this does not happen for large L. No place needs ell_{m+1} <= R_m. Two sentences must be read with care: (i) S12 l. 229 bounds the hopping out of Bh_m by the distance of "the surface between the two rings" from the complement of Bh_m; for the modes a in in_m the right reason is that psi_a = 0 on B_{m-1} and that the distance to the outer boundary is at least R_m-R_{m-1}-ell_m >= 0.94R_m. (ii) In Lemma 23(b) the alternative "x in B_{m-1}, dist(x,B_m) >= 2ell_m" becomes empty. Sections 12, 13 use only the other alternative (x in B_m; S12 l. 53, S13 l. 126), so nothing is lost.
31. **The list of 16.2 is complete up to four harmless omissions:** (11.7) (from (S1)); regularity of the rings for (P5) (item 35); t_0 and *Independence* in 12.7 (from (S2), covered by the sentence "only rho_{m+1} <= rho_m^{A_0}"); (11.8) with k = 0 (from (S3)). So "Nothing else is used" (l. 37) is right. (The independent list of all exponentials in `audit8-loc/t0_exponentials.txt` agrees with mine.)

### Place 2. Case (3): λ_m = c_0R_m, ell_m = R_m/20

32. **There is much room in (S4). OK.** (S4) is written with shift 2, but no step needs shift 2. Every comparison of an exponential e^{-c nu ell_m} is with rho_{m+1}, never with rho_{m+2}. The exact need is nu ell_m >= Xλ_{m+1} with X = 3801 for Section 12 and X = 8M for Section 13 (`relations.py`), while (S4) and (S2) give nu ell_m >= 100MA_0λ_{m+1}. The factor between them is 7.9*10^7 (Section 12), 7.5*10^9 (Section 13, p = 1). With nu ell_m >= 3800λ_{m+1} the row (12.4) fails, so the script does see the limit.
33. **The standing relation of Section 12 is false in case (3), but this does no harm.** "rho_{m+2}^{-C} <= exp(ell_m/10) for L >= L_0" (S12 l. 31, used there "without comment", for every C) becomes c_0A^2C <= nu/200; with the largest c_0 = c_p nu/(20A^2) it holds only for C <= 10M, and L does not help. So one cannot say "Section 12 holds by its own relations". One needs the list of the exponents which really occur, and all of them are explicit (rows 7, 10-14, 17, 19): the largest is X. This is the only place where the text relies on the reader. The paper needs (S4) with an explicit constant from the beginning.
34. The single points of your list. *Class (C):* (r_f/r)^2e^{-nu ell_{m+1}/4} <= e^{-nu ell_{m+1}/5} needs nu ell_{m+1}/20 >= 620λ_{m+1}: room 2*10^{14}. OK. *P^{e,2}:* nu ell_{m+1}/2 >= 2λ_{m+1}. OK. *Lemma 32:* 5^NR^Ce^{-nu ell_{m+1}/2} <= 1. OK. *Boundary terms:* the text says "e^{-nu ell_m/2} <= rho_{m+1}^{5M} in (12.4), (13.6)". For Section 12, M = 300, so 5M = 1500, but (12.4) needs 1900. **Slip**, harmless: (S4) gives rho_{m+2}^{50M}. *Layers of width 2ell_m:* 0.99R_m-4ell_m >= 0.79R_m. OK. *c_p = 1/(100M):* enough. *The rate:* c_0 = c_p nu/(20A^2) is 1.7*10^{-20}nu for Section 12; by item 32 the proof allows about nu/(20XA) = 1.3*10^{-12}nu.

### Place 3. Case (1): R_m = L^{a^m}, λ_m = (log R_m)^κ

35. **(P5) and (Loc) for rings of very different size. OK.** (P5) is proved in the eigenvalue paper for every finite set which is a union of boxes with sides >= L_0, with constants that do not depend on the set (Theorem on linear forms (iv), and the finite volume theorem (iii)). For R_m-R_{m-1} >= L_0 and R_{m-1} >= L_0 the sets B_m and Bh_m are of this kind, whatever R_m/R_{m-1} is. The union bound costs R_m^C at stage m, and sum_m CR_m^{-1} <= C/L. (Loc) is a hypothesis for all rings; for small eps and for d = 1 it is proved for all of them. One sentence on this should be added.
36. **Cells. OK.** D_x, x in Bh_q, contains modes with q(n) = q-1, which are controlled only up to a power of R_{q-1}; before, R_{q-1} = R_q/A. With R_q = R_{q-1}^a the old exponent 4d+10 would not be enough. The new condition is kap_3 >= C(kap_2)+a((p+4)d+10), and it is enough: the sum over at most CR_{q+1}^d modes gives kap R_q^{-(p+2)d-1}. No circle: κ, p -> A_0 -> a -> A_1 = a^κ -> N, N_* -> delta, a_j -> constants of (P5) -> kap_2 -> kap_3 -> kap_1 -> kap_0 -> L_0. The number of cells is R_{m+1}^{C(a)}, absorbed by (S3).
37. **(S5). OK, each line of 16.3 checked.** log(1+j^2R^{d+1}) <= (d+1)log R+2log(1+j); so the supremum over k splits into one-angle terms. If λ_qa_{m-q+1}/10 >= 2C_1log R_q, the bracket is <= C_1(log R_q(1-2j)+j) <= 0. Otherwise it is <= C_1log R_q+C_1log(1+10C_1/(λ_qa)). This gives Bad_m with C_2 = 160C_1N_*/delta. In case (1), q in Bad_m means (log R_q)^{κ-1} < C_2(m-q+1)^{1+delta}, so log R_q <= Cm^theta with theta = (1+delta)/(κ-1); for κ <= 4 this is κ/(2(κ-1)), and it is < 1 exactly for κ > 2. The sum over Bad_m is <= exp(C'm^theta), and λ_m >= a^{κm}. If Bad_m is not empty, m >= c(log L)^{1/theta}, which is large. sigma >= sig_m for λ_q >= 5/delta. 300 random small cases, computed by brute force, agree with the splitting and with the closed form (`s5.py`).
38. **How large must L be?** By (S5) alone (Section 12, d = 1, C = 1000): log L_0 about 10^{7.5} for κ = 3, 10^{19} for κ = 2.5, 10^{126} for κ = 2.1, 10^{1497} for κ = 2.01. So (S5) is true, and near κ = 2 it is the condition that decides. This does not touch the theorem.
39. (S1), (S2), (S3), (S4), (S6) in the three cases: OK. (S3): λ_m >= (log L)^{κ-1}log R_m and log R_{m+2} = a^2log R_m. (S4): a^{2κ}(log R_m)^κ <= c_p nu R_m^{1/2}. (S6): R_{m-1}^{1/2} against R_m.

### Place 4. The lower bound for the actions in case (1)

40. **OK for m >= 3.** supp psi_n is in {R_{m-2} < |x| <= R_m}; so (log|x_n|)^κ <= λ_m = (a^2log R_{m-2})^κ < a^{2κ}(log|x_n|)^κ. The constant is large: a^{2κ} >= A_0^2 = 10^{14}. A cleaner and stronger sentence follows at once, if one uses a κ' in (2,κ): *for every κ > 2 there are such tori with rho_n >= exp(-(log|x_n|)^κ) for all but finitely many n.*
41. x_n may be a maximum point of |phi_n| instead of |psi_n|: ||psi_n-phi_n|| <= e^{-nu ell_{m-1}/3} is smaller than cR_m^{-d/2}, so every maximum point of |phi_n| lies in supp psi_n. This should be said, because the reader knows phi_n and not psi_n.
42. In case (3) the actions are constant, up to the factor tau_n, on rings with R_m/R_{m-1} = A >= 10^7; so exp(-c_0A^2|x_n|) <= rho_n^0 <= exp(-c_0|x_n|). "Actions exp(-c|x|)" is right only up to this factor A^2 in the exponent.

### Place 5. Corollary 44

43. **The proof is correct.** |h_n| <= rho_{q-1}^{1/10}: the three errors are rho_q^{9.5}, rho_{q-1}^{99}, rho_{q-1}^{0.15} up to constants (S12 l. 210-216). |g_n| <= R_q^C*2rho_{q-1}^{0.9} <= rho_{q-1}^{0.8}, and sum|g_n|^2 <= rho_1^{1.5} <= rho_0^{1/5}rho_1. ||psi_n-phi_n|| <= e^{-nu ell_{m-1}/3} gives the last term. 1+1+1 = 3.
44. **The interpretation is misleading.** (vi) is an estimate in l^2 with the relative error rho_0^{1/10}. The part of the sum over n outside of S^(1) has norm <= rho_2^{0.49}, and this is far below rho_0^{1/10}rho_1^{1/2}. So (vi) stays true, with 4 instead of 3, if the sum runs only over the modes of the *first cube*; it cannot distinguish u from a solution in which only these modes are excited. "Uniformly in time, u differs from a superposition of ALL eigenmodes [...] only by a relative error which tends to 0" is formally true but contains no information about the modes outside of the first cube. The information on all modes is in (v).
45. **What the same proof gives, mode by mode** (and what should be stated instead): for every n in S
 sup_t|<psi_n,u(t)>-g_n(t)-rho_n^{1/2}e^{-i(theta_n+omega_nt)}| <= rho_0^{1/10}rho_n^{1/2}, g_n = 0 if n is not a shell mode;
hence for every n that is not a shell mode sup_t|<phi_n,u(t)>-rho_n^{1/2}e^{-i(theta_n+omega_nt)}| <= 2rho_0^{1/10}rho_n^{1/2} (use ||psi_n-phi_n|| <= e^{-nu ell_{m-1}/3} and (S4)). For these modes the proof gives even more: for n in S^(q), not a shell mode, the relative error is <= rho_{q-1}^{90} instead of 2rho_0^{1/10} (S12 l. 210-212: <psi_n,U_q> = q'_n = rho_n^{1/2}(e^{-i theta_n}+O(rho_{q-1}^{100})), the later stages change this by rho_q^{10}, and phi_n against psi_n costs e^{-nu ell_{q-1}/3} <= rho_{q+1}^{100M/3}). So these modes keep their amplitude *at all times*, with an error that tends to 0 when n goes to infinity. For shell modes this is false in general: g_n can be much larger than rho_n^{1/2} (157 times in the runs of AUDIT7, 10 times in AUDIT7-KAM).
46. *How many shell modes?* In Theorem F they have density 0. With the ell_m of the cases (1), (3) they do not: by item 30, for r = R_{m-1}+ell_m almost all modes in |x| <= r are shell modes. In case (1) this can be avoided by a smaller choice, for example ell_m := (log R_m)^{2κ}: (S1), (S4), (S6) hold, and the shell modes have density 0 again. In case (3) ell_m := (eta/A)R_m with c_0 <= c_p nu eta/A^3 gives density <= C eta. I recommend this if item 45 is stated.
47. The remark on time averages (S16 l. 56) is right: by Bessel's inequality the mean of |<phi_n,u>|^2 is >= (49/50)^2rho_n, and since ||psi_n-phi_n|| ||u|| <= rho_n^{1/2}/200, there is a site x in supp psi_n where the mean of |u_x|^2 is >= cR_m^{-d}rho_n. "Not faster" is meant in this sense: at one site for each n, not at every site.

### Place 6. The remarks 16.5

48. **Polynomial decay: right as a statement on the method, two additions.** (i) (S5) fails: with λ_q = K log R_q and summable a_j every ring q <= m-m_0(K) contributes >= cR_q^dlog R_q to log𝓛_m, and λ_m = K log R_m is smaller. OK, and this holds for every choice of summable losses. (ii) To be added: (S3) as it is written fails too, for every K, because it is required for *every* C. This alone would not be fatal: the proof needs (S3) only for finitely many constants C, which do not depend on the actions, so a large K could satisfy it. (S5) is the real obstruction. (iii) It must be said that this is a statement about this proof, not about the equation.
49. **"In the same way (S5) fails for κ <= 2": right for (S5) as formulated,** i.e. with one sequence a_j for all rings: ring q needs a_j >= c(log R_q)^{1-κ} for all j <= c'log R_q, so a_j >= cj^{1-κ}, and this is summable only for κ > 2. If the losses may depend on q, the condition is λ_q >= C(log R_q)^2 with a large constant C; so exp(-K(log|x|)^2), K large, looks possible (I did not check the details), and κ < 2 is impossible with this scheme.
50. **Consequence for the plan at the end of Section 17** ("whether κ > 2 can be replaced by κ > 1 [...] with faster growing radii"). As long as (11.7), (11.8) and 𝓛 are not changed, the radii do not help: while log(1/eh) < cR_q^d, each KAM step needs a loss >= c log R_q in the angles of the ring q, and it takes >= c log R_q steps to bring log(1/eh) from λ_q to R_q^d, because each step multiplies it by a constant. So λ_q >= c(log R_q)^2 is necessary for this scheme with any radii. (`steps.py`: with the constants of Section 12, kap_0 = 1 and the best choice of the losses in every step, one ring alone needs λ_q >= about 1300(log R_q)^2 for d = 1; with a factor 2 instead of 6/5 per step about 340(log R_q)^2.) For 1 < κ <= 2 one must change the small divisor condition, so that a power of R_q is paid once for each set of neighbouring modes and not once for each mode (this is what is done for short range couplings in the diagonal case). If an extension to κ > 1 arrives which changes only the radii, look for the error at this point. (This is my remark on the method, not part of the object.)
51. **Faster than exponential decay is not covered: right,** since ell_m <= R_m/20 and (S4) give λ_{m+2} <= c_p nu R_m/20.
52. **16.5.3 (use (S1)-(S6) from the beginning): I support it.** It removes the problem of item 33.

## 4. Attempts to break the statement

- *A mode next to the inner boundary of a ring in case (3).* The modes of ring m have actions exp(-c_0AR_{m-1}), their neighbours inside have exp(-c_0R_{m-1}). The amplitude must fall from rho_{m-1}^{1/2} to rho_m^{1/2} inside the layer of width ell_{m-1} = R_{m-1}/20. This needs the slope λ_m/(2ell_{m-1}) = 10c_0A, and the linear operator allows 4nu. Here c_0A <= 10^{-12}nu, so there is no conflict. If c_0A were of the order nu, the proof would break down, and for such step-like actions probably also the bound for U_x. So a condition of the form c_0 <= c nu/A is natural.
- *Forced oscillations.* In case (3) the bound for the forced part of a shell mode is rho_{m-1}^{0.9} (its natural size is rho_{m-1}^{3/2} times an overlap); both are much larger than rho_m^{1/2}. This does not contradict |U_x| <= exp(-λ_m/3) on B_m: the forced part lives in the coordinates z_a, a in out_{m-1}, i.e. on B_{m-1} (S12 l. 212-215).
- *Uncoupled case.* For eps = 0 and the on-site cubic term every sequence of actions gives an exact solution; there is no condition on the actions. So the conditions in Theorem I come from the hopping and from the method.
- *κ close to 2:* item 38. *κ very large:* a = 2 is allowed as soon as 2^κ >= A_0; (S1) needs only L >= 400 (for R_m^{1/2} <= R_m/20). OK.
- *L = 2^i:* Theorem I inherits "for all large L = 2^i"; in case (1) R_m = L^{a^m} is a natural number. Borel-Cantelli over i needs only the bound C/L. OK.

## 5. Computations (`audit8-rates/`, own code, one core, seconds)

| Script | What | Result |
|---|---|---|
| `relations.py`, `relations.txt` | all inequalities between exponents of Sections 12, 13 (p = 1,...,30) and Corollary 44, exact fractions, worst case over all scales with (S2), (S4); geometry with ell_m = R_m/20, R_{m-1} = R_m/100; the smallest X of item 32; negative controls | no violation. Smallest room in the rows that compare nu ell with λ: 7.9*10^7. The rows with (S2) are tight by design (for p = 1: 1.02 and more, and exactly 1 for r_f in Section 13, because A_0 is defined by it) |
| `steps.py`, `steps.txt` | item 50: the smallest λ_q/(log R_q)^2 for which the strip of one ring pays for all KAM steps, if the losses are chosen freely; log R_q = 50, 100, 300, 1000, d = 1, 2 | increases to the limit 120d(d+1)/log(6/5), i.e. 1316 for d = 1, 3949 for d = 2 |
| `s5.py`, `s5.txt` | (S5): brute force test of the splitting; threshold for log L in case (1) for nine κ and d = 1, 3; failure for κ <= 2 (up to log R = 10^{200}); cases (2), (3) | as in items 37, 38, 49; case (3): L >= 10^{22} from (S5) |

The author gives no scripts for Section 16.

## 6. Literature check

- **H. Cong, arXiv:2103.14777** (Math. Ann. 390 (2024)), abstract and introduction read today: NLS on the circle with a convolution potential, I_n ~ exp(-(log|n|)^σ), every σ > 2. So the comparison in 16.5.1 is right. The same introduction says that Poeschel (1990) has σ > 2 for short range couplings on connected sets, and σ > 1 for nearest neighbour couplings. So "κ > 2 is also the condition in Cong" is only half of the truth: with free frequencies and nearest neighbour coupling κ > 1 is known. The paper should say this.
- **Kuksin's question** is Problem 7.1 of his list for *PDEs* (I_n ~ |n|^{-C}). **Tong-Li, arXiv:2610.22072v4** (20 December 2026, abstract read): for the periodic quintic NLS and actions with a prescribed power decay M > 4, a full torus persists for almost every Fourier multiplier, and for one multiplier it does not. So "Kuksin's question [...] is open there and here" (Section 17, 17.3 item 5) is out of date for the circle. Never write "polynomial decay is open" without naming the equation.
- Bourgain 2006, p. 184, problem (a): see Section 2. Cong-Liu-Zhang-Zhao (J. Stat. Phys. 193 (2026) 132), after AUDIT7: diagonal linear part, short range, decay exp(-(log|j|)^σ), σ > 1.
- Geng-Sun-Wang, Potential Anal. 65 (2026) 5 (abstract): quasi-periodic solutions only, hopping which decays in n. No overlap.
- *Reservation.* Section 4.2 of Froehlich-Spencer-Wayne (1986) must be read by a person before any claim of priority (AUDIT7.md, AUDIT8.md, AUDIT8-KAM.md). This holds for Theorem I too; my sentences in Section 8 claim no priority.
- I found no paper with almost-periodic solutions in which all modes are excited, with fixed hopping, and with exponential localization uniformly in time. This is a statement about my search only.

## 7. Fixes

*Required:*

**R1 (item 34), l. 33.** Old: "e^{-nu ell_m/2} <= rho_{m+1}^{5M} in (12.4), (13.6) and in *Equation*". New: "e^{-nu ell_m/2} <= rho_{m+2}^{50M}; so it is <= rho_{m+1}^{5M} in (13.6), <= rho_{m+1}^{2000} in (12.4) and in *Equation*".

**R2 (item 33), after the list of 16.2.** Add: "In Section 12 the relation rho_{m+2}^{-C} <= exp(ell_m/10) is quoted for every C. In case (3) it follows from (S4) only for C <= 10M, and larger L do not help. In all places where it is used the exponent is explicit, and nu ell_m >= 8Mλ_{m+1} (Section 12: 3801λ_{m+1}) is enough; this follows from (S4) and (S2)."

**R3 (item 44), l. 54.** Old: "So, uniformly in time, u differs from a superposition of ALL eigenmodes of H with slightly shifted frequencies only by a relative error which tends to 0 for L -> infinity." New: the estimates of item 45 (for all n with g_n; for the modes that are not shell modes without g_n and with the relative error rho_{q-1}^{90}), and "In l^2 the solution is close to the superposition of the modes of the first cube; the other modes are much smaller than the error in (vi)."

**R4 (items 48, 49), 16.5.1.** Add that (S3) as written fails too (this could be repaired for large K, (S5) could not), that the statement on κ <= 2 is for one sequence a_j for all rings, that all this concerns the present proof, and that with free frequencies and nearest neighbour coupling κ > 1 is known (Poeschel). Do not call the polynomial case open without naming the equation (Section 6).

*Recommended:*

M1. Items 31, 35: add (11.7) and the sentence on regular sets ("B_m, Bh_m are unions of boxes with sides >= L_0; the constants in (P5) do not depend on the set, so they do not depend on R_m/R_{m-1}").
M2. Item 30: say in 16.2 why the hopping out of Bh_m is small for the modes a in in_m also when ell_m > R_{m-1}.
M3. Items 40-42: the sentence with "all but finitely many n", with maximum points of |phi_n|; give the factors a^{2κ} >= 10^{14} and A^2 >= 10^{14}.
M4. Item 34: say how small c_0 is (10^{-20}nu), or use nu ell_m >= Xλ_{m+1} in the place of (S4).
M5. Item 46: the smaller ell_m, if the statement for all times is used.

## 8. Public sentences

*Exponential localization (case 3), accepted:* "For small hopping (for d = 1: for every eps != 0), every lam != 0 and almost every V, the equation has almost-periodic solutions in which every eigenfunction of H = eps Delta+V is excited and which are exponentially localized in space, uniformly in time: |u_x(t)| <= Ce^{-c|x|} for all x and t, with some (very small) c > 0."

*Slow decay (case 1), accepted:* "The actions can also decay much more slowly: for every κ > 2 there are almost-periodic solutions in which every eigenfunction phi_n of H is excited, with actions rho_n >= exp(-(log|x_n|)^κ) for all but finitely many n, where x_n is a maximum point of |phi_n|. Polynomial decay is not reached." (Do not write "such solutions" directly after the first sentence: these solutions are not exponentially localized.)

To be said with both: AI-written and AI-checked; conditional on the companion theorem on the eigenvalues; existence only, extremely small solutions, nothing on typical data.

*Not accepted:* "for every rate c"; "actions exp(-(log|x|)^κ)" or "exp(-c|x|)" without "up to constants in the exponent"; "optimal"; "uniformly in time a superposition of all eigenmodes" without the statement of item 45; "polynomial decay is an open problem" without the equation.

## 9. Verdict

**Theorem I: VALID, relative to Theorems F, G, H. Corollary 44: VALID, its interpretation must be changed. Together: VALID WITH MINOR FIXES** (R1-R4; no step of the proof changes).

The three most serious points:
1. In case (3) the relation that Section 12 uses "without comment" for every C is false. The theorem is saved by the explicit exponents, which have much room (item 32), but the text must say so (R2).
2. Corollary 44 is an l^2 statement that sees only the first cube. The statement on all modes is the one of item 45, and it excludes the shell modes (R3).
3. The remarks on the limits of the method and on the literature are incomplete: κ > 1 is known for free frequencies with nearest neighbour coupling, the polynomial case is no longer simply "open", and faster growing radii alone cannot give κ < 2 (items 48-50, R4).

**The most doubtful step** is "Nothing else is used" (S16 l. 37): the whole theorem is this sentence. I confirm it by my own list. Outside of the object, everything rests on Theorems F, G, H and on (P5), which have only AI audits.

## 10. Limits

One AI auditor. Theorems F, G, H and (P5) were taken as given; I did not look for errors in them which have nothing to do with the scales. The numbers of item 38 use only (S5) and are not a value of L_0. Literature: as far as stated in Section 6.
