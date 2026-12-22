<!-- P218, Section 16 of the text of the independent constructor (AI agent bc-052f9c76-043b-5583-90f3-8a7c7588e2ab, Claude Opus 5.6, Grok Build cloud agent), Theorem I: other rates of decay of the actions; comparison with the linear equation. Received as message(s) 23 between 17:32 and 18:15 UTC, 22 December 2026; joined without changes by the coordinator. Not audited when this file was written. No human has checked this text. -->

MESSAGE 23. OPTIONAL ADDITION (not in your list): Section 16, Theorem I + Corollary 44. The texts of Sections 1-15 do not change. Content: (a) Theorems F, G, H hold also for actions exp(-(log|x|)^κ), κ > 2, and for actions exp(-c|x|); the second case gives full-dimensional tori whose solutions are EXPONENTIALLY localized in space, uniformly in time; (b) uniformly in t the solution is a superposition of ALL eigenmodes of H up to a small relative error (useful for the introduction). If there is no time to audit it, leave it out.

## 16. Theorem I: other rates of decay of the actions. Comparison with the linear equation

In Theorems F, G the actions are exp(-R_m^beta), 0 < beta < 1. The proof uses only a few relations between the scales, and they hold also for much slower and for faster decay: from exp(-(log|x|)^κ), κ > 2, to exp(-c|x|).

### 16.1 Statement

Fix p >= 1 and J, M, b_0 as in 13.2 (for p = 1 one can also take Section 12). ν := 1 if |eps| <= eps_0, and ν as in Section 14 otherwise. A *scale* consists of natural numbers R_0 = L < R_1 < R_2 < ... and of numbers ell_m, λ_m > 0; rho_m := exp(-λ_m). We require:
(S1) 100R_m <= R_{m+1} <= R_m^a with a constant a; 2ell_m <= ell_{m+1}; ell_m <= R_m/20.
(S2) A_0λ_m <= λ_{m+1} <= A_1λ_m, A_0 := 10^4p(2Jb_0+2) (Section 12: 10^7), A_1 a constant. N := least integer with (6/5)^N >= 10A_1, N_* := N+2J+1. (A_0 is not the exponent in (P3).)
(S3) For every C: C log R_{m+2} <= λ_m for all m >= 0, if L >= L_0(C).
(S4) λ_{m+2} <= c_pν ell_m for all m >= 0, if L >= L_0; c_p := 1/(100M) (M = 300 for Section 12).
(S5) There are a_1,a_2,... > 0 with sum_ja_j <= 1/(4N_*) such that for Str_q := λ_q/10 and the new losses sigma_l^{(m)} := Str_qa_{m-q+1} (l in S^{(q)}, q <= m) we have: sigma_l^{(m)} >= sig_m = 1/(16N_*(m+1)^2), and for every C: 𝓛_m <= exp(λ_m/C) for all m >= 1, if L >= L_0(C).
(S6) (only for (i)) 2ν ell_{m-1} <= mu_1R_m for all m >= 1, mu_1 the rate of decay in your fact (P3).
In Sections 12, 13: λ_m = R_m^beta, ell_m = R_m^{(1+beta)/2}, R_m = A^mL, a_j = 1/(8N_*j^2).

**Theorem I.** Let d, eps, lam, V be as in Theorem G or as in Theorem H, f as in Theorem G, and let (S1)-(S6) hold. Then Theorem G (for p = 1: Theorem F) is true with rho_n^0 := exp(-λ_m) for n in S^{(m)}, with |omega_n-E_n| <= exp(-λ_{m-1}/2) for n in S^{(m)}, and with |U(theta)_x| <= exp(-λ_q/3) for x in B_q. In particular ALL eigenmodes of H are excited in the following cases:
(1) λ_m = (log R_m)^κ, κ > 2 arbitrary, R_m := L^{a^m} with a natural number a >= 2, a^κ >= A_0, ell_m := R_m^{1/2}. Here |U(theta)_x| <= exp(-(log|x|_inf)^κ/3) for |x|_inf >= 1, and for n in S^{(m)}, m >= 3, with a maximum point x_n of |psi_n|: exp(-a^{2κ}(log|x_n|_inf)^κ) <= rho_n^0 <= exp(-(log|x_n|_inf)^κ). So the actions decay more slowly than exp(-|x_n|^beta) for every beta > 0.
(2) λ_m = R_m^beta, 0 < beta < 1 (Theorems F, G).
(3) λ_m = c_0R_m, R_m := A^mL, ell_m := R_m/20, where A is a natural number >= max(A_0,ν/mu_1) and 0 < c_0 <= c_pν/(20A^2). Here |U(theta)_x| <= exp(-c_0|x|_inf/3): these almost periodic solutions, in which all modes are excited, are exponentially localized in space, uniformly in time. (For d = 1 this holds for every eps != 0.)

### 16.2 Proof: where the scales are used

We go through Sections 12, 13 (with e^{-ν(...)} as in Section 14) and list all places where R_m, ell_m, rho_m are compared.
- *Good potentials.* P(V is not good) <= sum_mCR_m^{-1} <= C/L by (S1). g_m = R_m^{-kap_2}, h_m = R_m^{-kap_3} as before, but kap_3 depends now also on a: on a cell psi_n(x)^2 must change by at most R_{q(n)+1}^{-(p+4)d-10}. [In Prop. 33, 40 the functions D_x, x in Bh_q, contain modes with q(n) = q-1, and D_x must be known up to kap R_q^{-(p+2)d-1}. psi_n depends only on V_x with x in Bh_{q(n)}, rounded to multiples of h_{q(n)} or h_{q(n)+1}; so kap_3 >= C(kap_2)+a((p+4)d+10) suffices.]
- *Lemmas 20, 23, 28; (12.4), (13.6).* Powers of R_{m+1} and rho_m^{1/2} against e^{-cν ell_m}, and R_{m+1}^C against rho_m^{-1/1000}: (S3), (S4). Distances: by (S1) the layers {d^+ <= 2ell_m}, {d^- <= 2ell_m} of B_m have a distance >= 0.99R_m-4ell_m >= 0.79R_m. So a mode centred in one layer is <= R_m^Ce^{-3ν R_m} on the other one; this is <= e^{-ν R_m/2}e^{-3ν ell_m}, as needed in Lemma 28(c),(d), in (13.6), and in the proofs of Lemma 31(b), 39(b). In Lemma 35(a) the distances are >= 0.99R_{m-1}-ell_{m-1} >= 0.9R_{m-1}.
- *Strips.* The total loss is <= 2N_*Str_qsum_ja_j <= Str_q/2 by (S5); Str_q >= 40 for L >= L_0; 1/sig_m <= R_m^C.
- *Small divisors.* In Prop. 24, 29 (stage m+1) and in Prop. 30, 38 one needs log Q_m+log𝓛_m+log(1/sig_m) <= λ_m/C, Q_m = R_{m+1}^{kap_1}, for m and for m+1: (S3), (S5).
- *Loss of one stage.* r_f = rho_m^{2Jb_0+2} >= rho_{m+1}^{1/(10^4p)}: (S2), lower bound. Number of KAM steps: eh_N <= (2rho_{m+1}^M)^{(6/5)^N} <= rho_{m+1}^{9MA_1} <= rho_{m+2}^{9M}: (S2), upper bound.
- *Boundary terms.* e^{-ν ell_m/2} <= rho_{m+1}^{5M} in (12.4), (13.6) and in *Equation* in 12.7; r_f^{-3}e^{-2ν ell_{m+1}} <= e^{-1.5ν ell_{m+1}} in Prop. 30(d); r_{m+1}^{-2}e^{-ν ell_{m+1}/20} <= 1 for class (C), P^{e,2} and Lemma 32: (S4), (S3).
- *Twist and measure.* rho_{q'-1}^{0.7}, q' >= q-1, against R_q^{-C}: (S3); rho_{q''}^{0.9} <= rho_q^{p+1}rho_{q''}^{1/2} for q'' > q: (S2); sum_mR_{m+1}^C(rho_m^{p+2}+rho_m^{2/p}) <= sum_mR_m^{-1} <= C/L: (S3), (S1).
- *End of the proof (12.7, 13.9).* Only rho_{m+1} <= rho_m^{A_0} and R_{m+1}^C <= rho_m^{-1/1000}. |U(theta)_x| <= 2A_q = R_q^Crho_q^{1/2} <= exp(-λ_q/3): (S3).
- *Eigenfunctions of H (12.8).* e^{-2ν ell_{m-1}} against the gaps R_m^{-C} of (P4), against R_m^C and rho_m: (S3), (S4); against e^{-mu_1R_m}: (S6). For m = 1: ||psi_n-phi_n||^2 <= 2(e^{-ν ell_1}+e^{-mu_1R_1}) <= 4e^{-2ν ell_0}.
Nothing else is used. []

### 16.3 Proof: (S1)-(S6) in the cases (1), (3)

(S1), (S2), (S6) are clear: λ_{m+1}/λ_m = a^κ, resp. A. (S3): in case (1) log R_{m+2} = a^2log R_m and λ_m >= (log L)^{κ-1}log R_m. (S4): in case (1) λ_{m+2} = a^{2κ}(log R_m)^κ <= c_pν R_m^{1/2} for L >= L_0; in case (3) λ_{m+2} = c_0A^2R_m <= c_pν R_m/20.
(S5): Let 0 < δ <= 1, a_j := δ/(8N_*j^{1+δ}). As sum_jj^{-1-δ} <= 2/δ, sum_ja_j <= 1/(4N_*). sigma_l^{(m)} >= sig_m if λ_q >= 5/δ. Since 1+|k| <= prod(1+|k_l|), there is C_1 = C_1(p,d) with
 log𝓛_m <= sum_{q<=m}sum_{l in S^{(q)}}max(0,sup_{j>=1}[C_1log R_q+C_1log(1+j)-λ_qa_{m-q+1}j/10]).
If λ_qa_{m-q+1}/10 >= 2C_1log R_q, then [...] <= 0 for all j >= 1, because log(1+j) <= j. Otherwise [...] <= C_1log R_q+C_1log(1+10C_1/(λ_qa_{m-q+1})) <= C(log R_q+log(m+1)). Therefore, with C_2 := 160C_1N_*/δ,
 log𝓛_m <= Csum_{q in Bad_m}R_q^d(log R_q+log(m+1)), Bad_m := {1 <= q <= m : λ_q/log R_q < C_2(m-q+1)^{1+δ}}.
Case (1): let δ := min(1,(κ-2)/2) and θ := (1+δ)/(κ-1); κ > 2 gives θ < 1. If q is in Bad_m, then (log R_q)^{κ-1} < C_2m^{1+δ}, so log R_q <= Cm^θ. Hence log𝓛_m <= exp(Cm^θ), and log𝓛_m = 0 if Bad_m is empty. If Bad_m is not empty, then log L <= log R_1 <= Cm^θ; so m is large if L is large, and then exp(Cm^θ) <= a^{κm}/C' <= λ_m/C', because θ < 1.
Case (3) (and (2)): δ := 1. If q is in Bad_m, then R_q <= Cm^C, so log𝓛_m <= Cm^C; and m >= (R_1/C)^{1/C} is large, so this is <= λ_m/C'. This proves (S5).
The bounds in (1): for x in B_q, |x|_inf <= R_q. For n in S^{(m)}, m >= 3, supp psi_n is in {R_{m-2} < |x|_inf <= R_m} and log R_m = a^2log R_{m-2}. []

### 16.4 Comparison with the linear equation

**Corollary 44.** In Theorems F, G, H, I let phi_n be the eigenfunctions of H from (i), rho_0 := exp(-λ_0) (= exp(-L^beta) in Theorem F). Then for every theta in T^S and u(t) = U(theta+t omega)
 (vi) sup_{t in R}||u(t)-sum_{n in S}rho_n^{1/2}e^{-i(theta_n+omega_nt)}phi_n|| <= 3rho_0^{1/10}(sum_{n in S}rho_n)^{1/2}.
So, uniformly in time, u differs from a superposition of ALL eigenmodes of H with slightly shifted frequencies only by a relative error which tends to 0 for L -> infinity.
Proof. By (12.12), U(theta)-sum_nrho_n^{1/2}e^{-i theta_n}psi_n = sum_n(g_n+rho_n^{1/2}h_n)psi_n. For n in S^{(q)} the proof of (12.12) gives |h_n| <= rho_{q-1}^{1/10} <= rho_0^{1/10} (the errors there are, relative to rho_q^{1/2}: rho_q^9, rho_{q-1}^{99}, rho_{q-1}^{0.15}, up to constants). g_n = 0 if n is not a shell mode; for n = (q,c)^*, q >= 2, |g_n| <= R_q^Cmax_a|f_a(theta,0,0)| <= rho_{q-1}^{0.8}. So ||sum_ng_npsi_n||^2 <= sum_{q>=2}R_q^Crho_{q-1}^{1.6} <= rho_1^{1.5} <= rho_0^{1/5}rho_1 <= rho_0^{1/5}sum_nrho_n. Finally ||sum_nrho_n^{1/2}e^{-i theta_n}(psi_n-phi_n)|| <= (sum_nrho_n)^{1/2}(sum_n||psi_n-phi_n||^2)^{1/2}, and by (i) the last factor is <= (sum_mR_m^Ce^{-2ν ell_{m-1}/3})^{1/2} <= rho_0^{1/10}. []
By (v) the time average of |<phi_n,u(t)>|^2 is >= (49/50)^2rho_n for EVERY n. So in case (1) the solutions themselves decay, in the time average, not faster than exp(-C(log|x|)^κ).

### 16.5 Remarks

1. *Where the method stops.* For actions |x_n|^{-K} (a question of Kuksin for PDEs) (S5) fails for every K: the strips have the width (K/10)log R_q and their losses sigma^{(m)} must be summable in m; but every angle of the ring q contributes >= c log R_q to log𝓛_m as soon as sigma^{(m)} is much smaller than log R_q. So at stage m all modes of the rings q <= m-m_0(K) contribute, and log𝓛_m >= cR_{m-m_0}^d is larger than λ_m = K log R_m. In the same way (S5) fails for κ <= 2. The condition κ > 2 is also the one in H. Cong, arXiv:2103.14777 (NLS on the circle, convolution potential as parameter, I_n ~ exp(-(log|n|)^σ), σ > 2; abstract checked today).
2. Actions which decay faster than exponentially are not covered: (S4) fails, because the rings are coupled by terms of the size e^{-C ell_m}.
3. *For the paper:* one can use (S1)-(S6) from the beginning instead of the special scales; nothing becomes longer except the proof of (S5).

(End of Section 16. End of message 23.)
