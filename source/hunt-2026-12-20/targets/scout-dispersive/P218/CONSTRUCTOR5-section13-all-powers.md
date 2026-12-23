<!-- P218, Section 13 of the text of the independent constructor (AI agent bc-052f9c76-043b-5583-90f3-8a7c7588e2ab, Claude Opus 5.6, Grok Build cloud agent), Theorem G: all modes for every p >= 1 and every nonconstant analytic nonlinearity. Received as message(s) 18, 19, 20 between 17:32 and 18:15 UTC, 22 December 2026; joined without changes by the coordinator. Not audited when this file was written. No human has checked this text. -->

MESSAGE 18 (Section 13 = Theorem G: ALL modes for every p >= 1, part 1 of 3; an ADDITION, the frozen texts do not change). Priority 3 of your list: p >= 2 works. Same notation as Sections 11, 12.

## 13. Theorem G: all modes for every power p >= 1 and for every analytic nonlinearity

**Theorem G.** Let f be real analytic in a neighbourhood of 0 in R, f(t) = lam t^p+O(t^{p+1}), lam != 0, p in {1,2,3,...}. Then Theorem F is true, with the same text, for the equation
(13.1) i du_x/dt = eps(Delta u)_x+V_xu_x+f(|u_x|^2)u_x;
only A = A(beta,p) depends now also on p, and L(V) also on f. In particular it is true for (1) with every p >= 1.
(A constant f(0) != 0 would only be added to V. So all functions f which are analytic near 0 and not constant are covered. The solutions have small sup_{x,t}|u_x|, so f is used only near 0. Inputs: (P5) for tuples of length <= 2J+2, J = 500p^2(p+1)(p+2); (P2)-(P4) only for (i).)

**New points compared with Section 12.**
(1) An identity for the averaged term of degree 2p+2 (13.1 below): if all speeds D_x are small, then k.omega, as a function of ONE amplitude tau_{n_0}, contains tau_{n_0}^p with a coefficient which is not small. So the p-th divided difference of k.omega in tau_{n_0} is bounded below, and |k.omega| < delta holds only on a set of measure O(delta^{1/p}).
(2) For this all functions of the parameters are estimated with their divided differences up to the order p in every single tau_n.
(3) For p >= 2 the old torus produces terms of the degrees 3,...,2p+1 in the new variables (for p = 2 e.g. rho_mI_cI_{c'}). One has to know that they are functions of the actions only, up to very small errors. Then they are polynomials of degree < p in tau_{n_0}, and the p-th divided difference does not see them; and they do not spoil the terms of degree 2p+2 of the normal form.

We go through Sections 11 and 12 and describe all changes. What is not mentioned is unchanged. 𝓗(u) = <u,Hu>+sum_xg(|u_x|^2), g(t) = int_0^tf = lam t^{p+1}/(p+1)+sum_{i>=p+2}g_it^i, |g_i| <= C^i.

### 13.1 The identity

Let T^{(p)}_{nn_0} := sum_xpsi_n(x)^2psi_{n_0}(x)^{2p}. The monomials with alpha = beta of (lam/(p+1))|sum_na_nq_n|^{2p+2} (a_n real) are (lam/(p+1))sum_{|gam|=p+1}((p+1)!/gam!)^2prod_n(a_n^2I_n)^{gam_n}, I_n = |q_n|^2, because (sum a_nq_n)^{p+1} = sum_gam((p+1)!/gam!)prod(a_nq_n)^{gam_n}. Let Z_0(I) be the sum of these terms with a_n = psi_n(x), summed over x. The power I_{n_0}^p occurs in dZ_0/dI_n only through gam = p e_{n_0}+e_n; the factor ((p+1)!/gam!)^2 is (p+1)^2 for n != n_0 and 1 for n = n_0, and in the second case dI_{n_0}^{p+1}/dI_{n_0} = (p+1)I_{n_0}^p. So
(13.2) the coefficient of I_{n_0}^p in dZ_0/dI_n is lam(p+1-p delta_{nn_0})T^{(p)}_{nn_0},
and for real numbers c_n and D_x := sum_nc_npsi_n(x)^2
(13.3) the coefficient of I_{n_0}^p in sum_nc_ndZ_0/dI_n is lam[(p+1)sum_xpsi_{n_0}(x)^{2p}D_x-p c_{n_0}T^{(p)}_{n_0n_0}], where T^{(p)}_{n_0n_0} = sum_xpsi_{n_0}(x)^{2p+2} >= |supp psi_{n_0}|^{-p} (Hoelder), sum_xpsi_{n_0}(x)^{2p} <= 1.
For p = 1 this is the old identity. (Checked also numerically for p = 1,2,3.)

### 13.2 Constants

 P_0 := (p+1)(p+2), b_0 := P_0+4, M := 100p^2P_0, J := 5M; A := least integer with A^beta >= 10^4p(2Jb_0+2); N := least integer with (6/5)^N >= 10A^beta; N_* := N+2J+1.
R_m, ell_m, rho_m, Lam_m, B_m, g_m, h_m, Str_q, sigma^{(m)}, sig_m are defined with these constants as in Section 12, but now e_m := rho_m^M, and in 12.5 r_{m+1} := rho_{m+1}^{M+10}. (G2'), (G3') are used with the new J. The number W_k is replaced by its p-th power, W_k := prod_n(1+k_n^2R_{q(n)}^{d+1})^p; so sum_kW_k^{-1/p} <= 2. In (11.8), Prop. 24 and Prop. 29 we take gam := eh^{1/(50(p+1))} (eh is e in Prop. 24) and 𝓛 := sup_k(1+|k|)^pW_k^{p+1}exp(-sum sigma_l|k_l|); again 𝓛_m <= exp(R_m^{beta/2}) (the proof works for all fixed exponents). kap_0 depends now also on p. In Lemma 20(a), 23(b) the exponent -4d-10 is replaced by -(p+4)d-10 (kap_3 is large). w^{3/2} is not needed any more.

### 13.3 The norm |.|^* with divided differences

Let F be a function on a set Pi of parameters (V,tau), V in a cell. If t_0,...,t_i are different values of tau_n and the i+1 points with these values and with the same other parameters are in Pi, let F[t_0,...,t_i]_n be the divided difference (F[t_0] = F(t_0), F[t_0,...,t_i] = (F[t_1,...,t_i]-F[t_0,...,t_{i-1}])/(t_i-t_0)). Put
 |F|^* := max{sup|F|+Lip_V(F), max_nsum_{i=0}^psup|F[t_0,...,t_i]_n|}, Lip_V(F) := sup|F-F'|/|V_x-V_x'| over the pairs of points of Pi which differ only in one V_x.

**Lemma 36.** (a) |FG|^* <= |F|^*|G|^*. (b) If |F| >= 1/a on Pi, then |1/F|^* <= a(1+a|F|^*)^p. (c) |(rho tau_n)^i|^* <= (3rho)^i for i >= 1; if F is a polynomial of degree < p in tau_n (other parameters fixed), then F[t_0,...,t_p]_n = 0, and (tau_n^p)[t_0,...,t_p]_n = 1. (d) Let E in [1,2] be measurable, |F| <= delta on E and |F[t_0,...,t_p]| >= c > 0 for all different t_0,...,t_p in E. Then |E| <= (2p+1)((p+1)delta/c)^{1/p}.
Proof. (a) (FG)[t_0,...,t_i] = sum_{h=0}^iF[t_0,...,t_h]G[t_h,...,t_i]. (b) F*(1/F) = 1 gives (1/F)[t_0,...,t_i] = -F(t_0)^{-1}sum_{h=1}^iF[t_0,...,t_h](1/F)[t_h,...,t_i]. So the sums sig_i := sum_{h<=i}sup|(1/F)[t_0,...,t_h]| satisfy sig_0 <= a, sig_i <= a+a|F|^*sig_{i-1}. The Lipschitz part is clear. (c) |(t^i)[t_0,...,t_h]| <= binom(i,h)2^{i-h} on [1,2]. (d) Let |E| > 0. We divide E into 2p+1 consecutive parts of equal measure and take one point in the 1st, 3rd, ..., (2p+1)th part; so |t_i-t_j| >= |E|/(2p+1), and c <= |F[t_0,...,t_p]| = |sum_iF(t_i)/prod_{j != i}(t_i-t_j)| <= (p+1)delta((2p+1)/|E|)^p. []

Section 2 uses only (a) and sup|F| <= |F|^*. So all norms and Lemmas 5, 5' keep their meaning. *Prop. 24, 29:* the divisors d in (11.8) satisfy |d|^* <= (2+|k|)Q, so |1/d|^* <= (W_k/gam)^{p+1}(3Q(1+|k|))^p by (b), and |F|_{s-sigma,r,w} <= (3Q)^p𝓛gam^{-p-1}|P|_{s,r,w} = (3Q)^p𝓛eh^{-1/50}|P|_{s,r,w} <= eh^{0.9} as before.

**Lemma 23'.** Let V be in an admissible cell of Bh_{m+1}, 𝔅 = 𝔅^0_{m+1}+diag(D), D_a functions on Pi with del := max_a|D_a|^* <= rho_m^{1/2}. With suitable signs |eta_c(a)|^* <= R_{m+1}^C, |eta_c(a)-eta_c^0(a)|^* <= R_{m+1}^Cdel, |mu_c-mu_c^0-sum_aeta_c^0(a)^2D_a|^* <= R_{m+1}^Cdel^2.
Proof. Let V° be a point of the cell and Gam the circle |E-mu_c^0(V°)| = g_{m+1}/8. By Lemma 23(a) and the smallness of the cell the entries of (𝔅^0-E)^{-1}, E on Gam, are <= R_{m+1}^C in |.|^* (they do not depend on tau). So the series (𝔅-E)^{-1} = sum_i(-1)^i(𝔅^0-E)^{-1}(D(𝔅^0-E)^{-1})^i converges in |.|^*, and its i-th term is <= R_{m+1}^C(R_{m+1}^Cdel)^i. We integrate over Gam: P_c = eta_ceta_c^T = -(1/2pi i)∮(𝔅-E)^{-1}dE, mu_c = -(1/2pi i)∮E tr(𝔅-E)^{-1}dE. The term of first order in mu_c is (1/2pi i)∮E tr(D(𝔅^0-E)^{-2})dE = -(1/2pi i)∮tr(D(𝔅^0-E)^{-1})dE = sum_aD_aeta_c^0(a)^2. Finally eta_c(a) = P_c(a,a_c)P_c(a_c,a_c)^{-1/2} with a maximum point a_c of |eta_c^0| at V°; P_c^0(a_c,a_c) >= 1/(2|𝒴_{m+1}|), and the root is expanded in powers of P_c(a_c,a_c)-P_c^0(a_c,a_c). []

*Lemma 28.* (a), (d) are unchanged. (b) holds in the stronger form: c(a) depends only on the cell, and |eta_c(a)|^* <= e^{-ell_m} for active a in out_m and c != c(a). [The entries (a,a'), a' != a, of 𝔅 are <= R_{m+1}^Ce^{-2ell_m} in |.|^*. Let 𝔅_1 be 𝔅 without these entries (and without the entries (a',a)). By the last proof and a Neumann series the entries of (𝔅-E)^{-1}, (𝔅_1-E)^{-1}, E on Gam, are <= R_{m+1}^C in |.|^*, and (𝔅_1-E)^{-1}(a,a') = 0 for a' != a. So |(𝔅-E)^{-1}(a,a')|^* and |P_c(a,a')|^* are <= R_{m+1}^Ce^{-2ell_m} for a' != a. If c != c(a), then a_c != a, and eta_c(a) = P_c(a,a_c)P_c(a_c,a_c)^{-1/2}. c(a) is constant on the cell, since eta_c(a)^2 changes there by at most R_{m+1}^C(h_{m+1}+del).] In (c) we need: for n_0 in S^{(m)}, n = (m+1,c)^*
(13.4) T^{(p)}_{an_0} <= e^{-ell_m} for inactive a in out_m; |sum_{a in out_m}eta_c^0(a)^2T^{(p)}_{an_0}-T^{(p)}_{nn_0}| <= e^{-ell_m/2}; also |psi_l(x)psi_a(x)| <= e^{-ell_m} for l in S_m, inactive a in out_m.
The proof is that of Lemma 28(c): the difference consists of the terms eta^0_c(a)eta^0_c(b)sum_xpsi_apsi_bpsi_{n_0}^{2p}, a != b.

### 13.4 The norm with the spread

Fix the stage m+1. For the old variables theta_l, y_l (l in S_m) put h := 0; for q_n, n in 𝒲_{m+1}, h(n) is as in 12.1 (h = 0 on 𝒴^*_{m+1} and on S^{(m+1)}; h(n) >= ell_{m+1}/2 iff n is inactive). For a monomial M = e^{ik.theta}y^lq^alpha conj(q)^beta let sp(M) be the maximum minus the minimum of h over the variables which occur in M (theta_l occurs if k_l != 0). For f = sum coef_M M put f^{sp} := sum|coef_M|^*e^{sp(M)}M and |f|^{sp}_{s,r,w} := |f^{sp}|_{s,r,w} >= |f|_{s,r,w}.

**Lemma 37.** Lemma 5' is true with |.|^{sp}_{s,r,w} instead of |.|_{s,r,w}.
Proof. A term of {F,G} comes from a monomial M of F and a monomial M' of G with a common variable q_n, or such that one of them contains theta_l and the other one y_l. In both cases the sets of the values of h on the variables of M and of M' have a common element, and all variables of the result occur in M or in M'; so sp <= sp(M)+sp(M') for the result. Hence {F,G}^{sp} is majorized by the bracket of F^{sp} and G^{sp} in which all terms are taken with positive signs. The proof of Lemma 5 is a proof for such majorants. []

(End of part 1 of Section 13; part 2: induction hypothesis and normal form.)

MESSAGE 19 (Section 13 = Theorem G, part 2 of 3).

### 13.5 The induction hypothesis

(E_m) is as in 12.3 with the following changes. In (a), rho_{m+1}^{2000} is replaced by rho_{m+1}^{4M}. (b) is unchanged. In (d) we have moreover |delta_q(a)|^* <= rho_q^{p-0.05} for a in out_q, and (12.2) is replaced by: let n_0 in S^{(q)}, q(n) <= q+1, let p+1 points of Pi_m^{fin} differ only in tau_{n_0}, and let Delta^p be the p-th divided difference with respect to tau_{n_0} at these points; then
(13.5) |Delta^p delta_q(n)-lam rho_q^p(p+1-p delta_{nn_0})T^{(p)}_{nn_0}| <= rho_q^p rho_{q-1}^{1/2}, and even <= rho_q^p rho_{q-1}^{0.55} if q >= q(n).
(c) is replaced by (c1)-(c3), where v_x := sum_{a in out_m}psi_a(x)z_a:
 (c1) For 3 <= D <= 2p+1 the sum of all monomials of P^{high} of degree D with |l| <= 1 (k arbitrary) is Z_D+Err_D, where Z_D is a linear combination of monomials y^lprod_a|z_a|^{2gam_a} with active a, and |Err_D|_{s,rho_m/2,1} <= rho_m^{M/2}.
 (c2) The sum of the monomials of P^{high} of degree 2p+2 with k = 0, |l| = 1 is lam(p+1)sum_{l in S_m}y_lsum_xpsi_l(x)^2|v_x|^{2p}-𝒜_1+Err.
 (c3) The sum of those with k = 0, l = 0 is (lam/(p+1))sum_x|v_x|^{2p+2}-𝒜_2+Err'.
Here 𝒜_i consists of all monomials of the preceding expression which contain only active z_a^± and have alpha != beta, and all coefficients of Err, Err' are <= rho_m^{0.7}.

### 13.6 Normal form around the torus of stage m

We follow 12.4. (12.3) holds with K = K_old+K_new, K_old := P^{high}∘Rot, K_new := sum_{x in B_{m+1}}g(|sum_{n in 𝒲_{m+1}}psi_n^D(x)q_n|^2). We call theta_l, y_l (l in S_m) and q_n^± (n in 𝒴^*_{m+1}) *old variables*; K_old depends only on them; h = 0 for all of them. K_new has only terms of degree >= 2p+2 and does not contain theta, y.

*(d) for delta_m(n), n = (m+1,c)^*.* D_a = delta_m(a) for a in out_m; so del <= rho_m^{p-0.05}, and by Lemma 23' |delta_m(n)|^* <= R_{m+1}^Cdel <= rho_m^{0.9}, Delta^p delta_m(n) = sum_aeta_c^0(a)^2Delta^p delta_m(a)+O(R_{m+1}^Cdel^2) for n_0 in S^{(m)}, because eta_c^0 does not depend on tau. As R_{m+1}^Cdel^2 <= rho_m^{p+0.8}, (13.5) for the a in out_m (exponent 0.55) and (13.4) give (13.5) for n and q = m (exponent 1/2).

*Sizes.* Let r_0 := rho_m^{1.1}. For w in {1,w_{m+1}}
(13.6) |K|^{sp}_{s,r_0,w} <= 1, |P^{sm}|_{s,r_0,w} <= rho_{m+1}^{4M-1/2}.
K_old: sp = 0, w = 1 for all its variables, and |K_old|_{s,r_0,1} <= R_{m+1}^Crho_m^{0.1}. P^{sm}: as in 12.4. K_new: consider a monomial of degree 2i >= 2p+2 which comes from the site x, with the factors q_{n_1}^±,...,q_{n_{2i}}^±; its coefficient is bounded by C^iprod|psi^D_{n_j}(x)|^*. Let h(x) be as in Lemma 28(d). For n in 𝒩_{m+1}\in_{m+1} put delta_n := |x-x_n|; then |psi_n(x)|^* <= R_{m+1}^Ce^{-4delta_n}, |h(n)-h(x)| <= delta_n. For n in 𝒴^*_{m+1}: h(n) = 0, |psi_n^D(x)|^* <= R_{m+1}^C, and <= e^{-R_{m+1}/2} if h(x) > 0; put delta_n := 0. Let Sig := sum_jdelta_{n_j}. The weights in |.|_{s,r,w} give at most the factor e^g, g := the maximum of h(n_j)+h(n_{j'})-sum_{i' != j,j'}h(n_{i'}) and of h(n_j)-sum_{i' != j}h(n_{i'}).
 If h(x) = 0, then h(n_j) <= delta_{n_j}, so sp <= Sig, g <= Sig. If h(x) > 0 and no n_j is in 𝒴^*_{m+1}, then sp <= Sig and g <= Sig, because there are at least 4 factors. In both cases e^{sp+g-4Sig} <= 1. If h(x) > 0 and some n_j is in 𝒴^*_{m+1}, then e^{sp+g} <= e^{3ell_{m+1}} is compensated by e^{-R_{m+1}/2}.
So |K_new|^{sp}_{s,r_0,w} <= sum_{i >= p+1}(R_{m+1}^C)^{2i}r_0^{2i-2} <= R_{m+1}^Cr_0^{2p}.

**Proposition 38.** Assume in addition that
(13.7) |k.omega+j.Omega| >= rho_m^{p+2}/W_k for all k in Z^{S_m}\{0}, j in Z^{𝒲_{m+1}}, |j|_1 <= 2J+2.
Let s' := s-4J sigma^{(m)}, r_f := rho_m^{2Jb_0+2} (>= rho_{m+1}^{1/(10^4p)}). There are chi_3,...,chi_{2J+2} as in Prop. 30, such that Phi^{nf} := X^1_{chi_3}∘...∘X^1_{chi_{2J+2}} has the following properties for w in {1,w_{m+1}}.
 (a) (𝒩_0+K)∘Phi^{nf} = 𝒩_0+K^f, K^f has only terms of degree >= 3, real coefficients, |K^f|^{sp}_{s',r_f,w} <= 2.
 (b) = Prop. 30(b). (b') All monomials of K^f of degree <= 2p+1 contain only old variables.
 (c) For r <= r_f: |chi_D|_{s',r,1} <= (r/r_f)^{D-2}, and |chi_D|_{s',r,1} <= rho_m^{M/4}r if 3 <= D <= 2p+1.
 (d) = Prop. 30(d) with |P^{sm,1}|_{s',r_f,w} <= rho_{m+1}^{4M-1}.
 (e) Let n_0 in 𝒲_{m+1} be active. For n in S_m let C_{nn_0} be the coefficient of y_nI_{n_0}^p in K^f; for active n in 𝒲_{m+1} let C_{nn_0} be the coefficient of I_{n_0}^p in dZ^f/dI_n, Z^f := sum of the terms const*I^gam, |gam| = p+1, of K^f. Then |C_{nn_0}-lam(p+1-p delta_{nn_0})T^{(p)}_{nn_0}| <= rho_m^{0.6}. The monomials of degree 2p+2 of K^f which contain a variable q_n^± with n in 𝒩_{m+1}\in_{m+1} are exactly the monomials with this property of (lam/(p+1))sum_{x in B_{m+1}}|sum_npsi_n^D(x)q_n|^{2p+2}, without those which contain only active variables and have alpha != beta.
Proof. *Step D.* We proceed as in the proof of Prop. 30, with rhob_3 := r_0, rhob_{D+1} := (1-sig_m)rho_m^{b_0}rhob_D, rhob' := rho_m^{b_0}rhob_D and |.|^{sp} instead of |.| (Lemma 37). By (13.7), Lemma 28(a) and Lemma 36(b) the inverse of the divisor has |.|^* <= (W_k/rho_m^{p+2})^{p+1}(C(J)Q_m(1+|k|))^p for k != 0, and <= R_{m+1}^C for k = 0. As (p+1)(p+2) = P_0,
(13.8) |chi_D|^{sp}_{s_D-sigma^{(m)},rhob',w} <= rho_m^{-P_0-0.1}|K'_D|^{sp}_{s_D,rhob',w} <= rho_m^{-P_0-0.1}*2rho_m^{b_0(D-2)} <= rho_m^{3.5} (K'_D := the removed part).
As before |K^{(D)}|^{sp}_{s_D,rhob_D,w} <= 1+(D-3)rho_m for all D. Since rhob_{2J+3} >= r_f, we get (a), (b), the first part of (c), and (d) as in Prop. 30.
*The degrees <= 2p+2.* A bracket with chi_D raises the degree by D-2 >= 1. By induction on D: K^{(D)} has the property (b'), and in the degrees <= 2p+2
 K^{(D)} = K-sum_{D'<D}K'_{D'}+X_D, X_3 = 0, where X_D contains only old variables.
Indeed, for D <= 2p+1, chi_D contains only old variables by (b'), and only the parts of degree <= 2p+1 of K^{(D)} enter in the brackets which contribute to the degrees <= 2p+2; for D >= 2p+2 the brackets have degree >= 2p+3. This proves (b') and the last statement of (e).
*Size of X_D.* Let kap_D := |X_D|_{s_D,rhob_D,1}, 3 <= D <= 2p+2, and D <= 2p+1 for the moment. K'_D is a part of the sum of the terms with |l| <= 1 of X_D and of the part of degree D of K_old, which is (Z_D+Err_D)∘Rot by (c1). By Lemma 28(b) (13.3), for active a in out_m, z_a = eta_{c(a)}(a)q_{(m+1,c(a))^*}+(a combination of the q's with coefficients <= e^{-ell_m} in |.|^*); so Z_D∘Rot is a function of y and of the |q_n|^2 plus terms of norm <= R_{m+1}^Ce^{-ell_m}. Therefore |K'_D|_{s_D,rhob_D,1} <= rho_m^{M/2-0.1}+kap_D, and by (13.8) and Lemma 5' kap_{D+1} <= kap_D+rho_m^{-P_0-0.4}(rho_m^{M/2-0.1}+kap_D). Hence kap_D <= rho_m^{M/2-(D-3)(P_0+1)-0.1}, and |chi_D|_{.,rhob',1} <= rho_m^{M/2-2p(P_0+1)} for D <= 2p+1. For these D, rhob' >= rho_m^{2pb_0}; so for r <= r_f by homogeneity |chi_D|_{s',r,1} <= (r/rhob')|chi_D|_{.,rhob',1} <= rho_m^{M/2-2p(P_0+1)-2pb_0}r <= rho_m^{M/4}r, because M/4 = 25p^2P_0, P_0 >= 6. This is (c).
(e) As rhob_{2p+2} >= rho_m^{2pb_0}, the coefficients of the monomials of degree 2p+2 of X_{2p+2} are <= kap_{2p+2}rhob_{2p+2}^{-2p} <= rho_m^{M/2-2p(P_0+1)-4p^2b_0} <= rho_m. The parts K'_D contain no terms with k = 0, alpha = beta. So it is enough to compute the terms in question of the part of degree 2p+2 of K_old+K_new.
 *n in S_m.* Only n_0 = (m+1,c)^* occurs (otherwise C_{nn_0} = 0 = T^{(p)}_{nn_0}). For x in B_m, v_x = sum_c'psi^D_{(m+1,c')^*}(x)q_{(m+1,c')^*}. So by (c2) the first term gives lam(p+1)sum_xpsi_n(x)^2psi^D_{n_0}(x)^{2p}, and Err gives O(R_{m+1}^Crho_m^{0.7}). A monomial y_nz^alpha conj(z)^beta of 𝒜_1 becomes a multiple of y_nq^{alpha'}conj(q)^{beta'} with alpha' != beta' (a -> c(a) is injective) plus terms with coefficients <= R_{m+1}^Ce^{-ell_m}; so 𝒜_1 contributes O(R_{m+1}^Ce^{-ell_m}).
 *n in 𝒲_{m+1}.* In the same way, by (c3) and the definition of K_new, Z^f is up to coefficients O(rho_m^{0.65}) the sum of the monomials with alpha = beta of (lam/(p+1))sum_{x in Bh_{m+1}}|sum_npsi_n^D(x)q_n|^{2p+2}, and we use (13.2).
Finally |psi_n^D-psi_n| <= R_{m+1}^Cdel <= rho_m^{0.8} by Lemma 23'. []

(End of part 2 of Section 13; part 3: opening, KAM steps, measure, end of the proof.)

MESSAGE 20 (Section 13 = Theorem G, part 3 of 3; the proof is complete with this message).

### 13.7 Opening of the new modes; KAM steps

As 12.5: rho := rho_{m+1}, r_{m+1} := rho^{M+10}, Op and the strips s^{(m+1)} are unchanged; (13.7) is assumed.

**Lemma 39.** The formula of Lemma 31 holds, with the norms |.|_{s^{(m+1)},.,.}, and
 (a) |P°^{low}|_{r_{m+1},w} <= rho^{M+50}, |P°^{high}|_{rho,w} <= rho^{1.9} (w = 1,w_{m+1}); P^{e,2} as in Lemma 31(a);
 (b) P° satisfies (c1)-(c3) for m+1, with |Err_D|_{rho,1} <= rho^{2M}, and with rho^{0.75} instead of rho^{0.7};
 (c) let d_n := omega°_n-omega_n (n in S_m), omega°_n-Omega_n (n in S^{(m+1)}), Omega°_n-E_n (n in out_{m+1}). Then |d_n|^* <= rho^{0.96}; |d_n|^* <= rho^{p-0.04} for n in out_{m+1}; d_n = 0 for inactive n in out_{m+1}; for all other n, all n_0 in S^{(m+1)} and p+1 points which differ only in tau_{n_0}: |Delta^pd_n-rho^pC_{nn_0}| <= rho^{p+0.9}.
Proof. b(M), om_w(M), M^ = M∘Op and (12.6) are as in the proof of Lemma 31, with q_* := C_prho^{0.4}, q_*/r_f <= rho^{0.39}. (|(rho tau_c)^{1/2-i}|^* <= C_p(1+i)^prho^{1/2-i}, so |||q_c^±|||, |||dq_c^±/dtheta_c|||, rho|||dq_c^±/dy_c||| <= q_*.) As there, sum_Mb(M)e^{sp(M)}om_w(M) <= Q_{m+1}^2|K^f|^{sp}_{s',r_f,w}. The classes of the monomials M of K^f are now
 (A) |l| >= 2; (B) |l| <= 1, j >= 2p+2; (C) |l| <= 1, j <= 2p+1, an inactive variable occurs; (D) |l| <= 1, j <= 2p+1, only active variables, k = 0, alpha = beta; (E) |l| <= 1, j <= 2p+1, only active variables, (k,alpha-beta) != (0,0).
 (A), (B): 2|l|+j >= 4. As before the M^ have only terms of degree >= 4, and their sum is <= R_{m+2}^C(r/r_f)^2 for r <= rho.
 (C): deg M = 2|l|+nu+j >= 2p+2 by Prop. 38(b'); so |l| = 1 or nu >= 1, and M contains some y_l or some q_c^±, c in S^{(m+1)}. There h = 0, while h >= ell_{m+1}/2 for the inactive variable. So sp(M) >= ell_{m+1}/2, and the sum of the M^ is <= R_{m+2}^C(r_f/r)^2e^{-ell_{m+1}/2} <= e^{-ell_{m+1}/4} for r_{m+1} <= r <= rho, w = 1, w_{m+1}.
 (E): deg M >= 2J+3 by (b), so nu >= 2J-2p = 10M-2p, and the sum of the M^ is <= R_{m+2}^C(r_f/r)^2rho^{0.38(10M-2p)} <= (r_f/r)^2rho^{3.7M}: this is <= rho^{M+60} for r = r_{m+1} and <= rho^{3M} for r = rho.
 P^{sm,1}∘Op is <= R_{m+2}^C(r_f/r)^2rho^{4M-1}: this is <= rho^{M+60} for r = r_{m+1}, <= rho^{3M} for r = rho. P^{e,2} is as before.
 (D): Z(y,I) := sum of these monomials, a function of y_l, I_c, I_a (a active) of degree <= 1 in y. As before we insert I_c = rho tau_c+y_c, I_a = |z_a|^2 and expand at I^0 = ((rho tau_c)_c,0). The terms of order >= 2 in (y_l,y_c,|z_a|^2) have degree >= 4, and their sum is <= R_{m+2}^C(r/r_f)^2 for r <= rho. The terms of order <= 1 are const+sum d_ny_n+sum d_a|z_a|^2.
(a) follows as in Lemma 31.
(c) d_n = Z_{y_n}(0,I^0) or Z_{I_n}(0,I^0) is a sum of terms const*(rho tau)^gam, and the constants do not depend on the tau_c, c in S^{(m+1)}. By Lemma 36(c) the terms with |gam| = i contribute <= R_{m+2}^C(3rho/r_f^2)^i in |.|^*. i >= 1, since K^f has degree >= 3; and i >= p for n in out_{m+1}, by (b'). This gives the bounds for |d_n|^*. The terms with |gam| <= p, gam != p e_{n_0}, are polynomials of degree < p in tau_{n_0}, so Delta^p annihilates them; the term with gam = p e_{n_0} is C_{nn_0}(rho tau_{n_0})^p and gives rho^pC_{nn_0}; the terms with |gam| >= p+1 give <= R_{m+2}^C(3rho/r_f^2)^{p+1} <= rho^{p+0.9}.
(b) (c1): the monomials of P° of degree <= 2p+1 with |l| <= 1 (l in N^{S_{m+1}}) come only from (D), and then they have the form required for Z_D, or from (C), (E), P^{sm,1}∘Op, which are <= rho^{2M} together at r = rho.
 (c2), (c3): let k = 0, |l| <= 1, degree 2p+2. (C), (E), P^{sm,1}∘Op give coefficients <= rho^{2M-2p} <= rho; (A) gives nothing.
 *|l| = 1.* (B) gives nothing (the degree would be >= 2p+4). (D) gives the terms y_lprod|z_a|^{2gam_a}, |gam| = p, a active. If l is in S_m, the coefficient is the one of y_lI^gam in K^f, which is 0 by Prop. 38(e), plus O(rho r_f^{-2p-2}) = O(rho^{0.9}); and psi_l = 0 on B_{m+1}. If l is in S^{(m+1)}, it is the one of I_lI^gam in K^f plus O(rho^{0.9}); by Prop. 38(e) the first number is the coefficient of I^gam in lam(p+1)sum_xpsi_l^D(x)^2|v_x|^{2p} (now v_x = sum_{a in out_{m+1}}psi_a(x)z_a). Here psi_l^D may be replaced by psi_l: they are equal for l in 𝒩_{m+1}; for l in 𝒴^*_{m+1} both products psi_l^Dpsi_a, psi_lpsi_a (a in out_{m+1}) are <= e^{-ell_{m+1}} on B_{m+1} (the first factor is small if dist(x,Lam_m) >= 2ell_{m+1} by Lemma 23(b), the second one otherwise). All other monomials of lam(p+1)y_lsum_xpsi_l^2|v_x|^{2p} belong to 𝒜_1, or contain an inactive variable and have coefficients <= e^{-ell_{m+1}/2} (13.4). This is (c2).
 *l = 0.* (D) gives nothing. (B) with j = 2p+2, nu = 0, k = 0 gives, by Prop. 38(e), exactly (lam/(p+1))sum_{x in B_{m+1}}|v_x|^{2p+2}-𝒜_2. If nu >= 1, the monomial must contain at least two factors q_c^± (no dependence on theta_c), and the coefficients are <= R_{m+2}^Cr_f^{-2p}(q_*/r_f)^2 <= rho^{0.76}. []

*KAM steps.* They are as in 12.5 with e_{m+1} = rho^M, r_{m+1} = rho^{M+10} <= e_{m+1}rhob_0, gam = eh_nu^{1/(50(p+1))}. At the end eh_N <= (2rho^M)^{(6/5)^N} <= rho_{m+2}^{9M}; this gives (E_{m+1})(a). (b) is Lemma 32. P^{high} changes by at most sum eh_nu^{0.85} <= rho^{0.84M} in the norm with the radius 7rho/8; so (c1) holds (rho^{2M}+rho^{0.84M} <= rho^{M/2}), and the coefficients in (c2), (c3) change by at most rho^{0.84M-2p-1} <= rho. (d): delta_{m+1}(n) := d_n+(sum of the changes of the frequency in the KAM steps, which is <= 2rho^M in |.|^*). So |delta_{m+1}(n)|^* <= rho^{0.95}, and <= rho^{p-0.05} for n in out_{m+1}; and (13.5) for q = m+1 (exponent 0.55) follows from Lemma 39(c) and Prop. 38(e); for inactive n in out_{m+1} both Delta^p delta_{m+1}(n) and T^{(p)}_{nn_0} (13.4) are small enough. delta_m(n), n in 𝒲_{m+1}, was treated in 13.6 (for n in 𝒩_{m+1}\in_{m+1}: delta_m(n) = 0 = T^{(p)}_{nn_0}, n_0 in S^{(m)}). This proves (E_m) => (E_{m+1}).

### 13.8 Twist and measure

The notation is that of 12.6; (13.7) replaces (12.5).

**Proposition 40.** Let L >= L_0, kap := max|k_n|, n_0 the first index with |k_{n_0}| = kap, q := q(n_0) <= m. Then (V) or (tau) holds; which one, and the site x, depend only on 𝒞 and 𝔡 = (k,j):
 (V) for some x in Bh_q: |d-d'| >= kap|V_x-V_x'|/(6|Bh_q|^p) for any two points of Pi which differ only in V_x;
 (tau) |Delta^pd| >= |lam|rho_q^pkap/(3|Bh_q|^p) for any p+1 points of Pi which differ only in tau_{n_0}.
Proof. With c_n as in the proof of Prop. 33, d = sum_nc_n(E_n+sum_{q''>=q(n)-1}delta_{q''}(n)). The proof of (12.7) is unchanged, and |D_x(V)-D_x(V*)| <= kap R_q^{-(p+2)d-1} on 𝒞. *Dependence on tau_{n_0}:* E_n does not depend on it; delta_{q''}(n) only if q'' >= q. For q'' > q, |Delta^p delta_{q''}(n)| <= rho_{q''}^{0.9} <= rho_q^{p+1}rho_{q''}^{1/2}, because A^beta >= 10(p+1). For q'' = q we have q(n) <= q+1 and use (13.5). If q(n) >= q+2, only q'' > q occurs, and T^{(p)}_{nn_0} = 0. By 13.1
(13.9) |Delta^pd-lam rho_q^p[(p+1)sum_{x in Bh_q}psi_{n_0}(x)^{2p}D_x-p k_{n_0}T^{(p)}_{n_0n_0}]| <= kap rho_q^prho_{q-1}^{0.4}.
Fix V* in 𝒞. If |D_x(V*)| >= kap/(4|Bh_q|^p) for some x in Bh_q, we take the first one; then D_x has constant sign and |D_x| >= kap/(4.1|Bh_q|^p) on 𝒞, and (12.7) gives (V). Otherwise |D_x| <= kap/(3.9|Bh_q|^p) on 𝒞 for all x in Bh_q, and since T^{(p)}_{n_0n_0} >= |Bh_q|^{-p}, sum_xpsi_{n_0}(x)^{2p} <= 1, the modulus of [...] is at least kap|Bh_q|^{-p}(p-(p+1)/3.9) >= 0.48kap|Bh_q|^{-p}; so (13.9) gives (tau). []

**Proposition 41.** Prop. 34 is true with (13.7) instead of (12.5).
Proof. As Prop. 34. Now thr <= 2rho_m^{p+2} (for the KAM steps of stage m: gam <= (2rho_m^M)^{1/(50(p+1))} <= 2rho_m^{p+2}, since M/(50(p+1)) = 2p^2(p+2)). For the direction V_x nothing changes: the exceptional set of V_x meets at most R_{m+1}^C cells, in each of them it has diameter <= R_m^Crho_m^{p+2}/W_k. For the direction tau_{n_0} we fix V and the other tau_n and apply Lemma 36(d) to E := {tau_{n_0} : the point is in Pi, |d| < thr/W_k}, delta = thr/W_k, c = |lam|rho_q^p/(3|Bh_q|^p), rho_q >= rho_m:
 |E| <= R_m^C(rho_m^{p+2}/(rho_m^pW_k))^{1/p} = R_m^Crho_m^{2/p}W_k^{-1/p}.
There are at most R_{m+1}^C possibilities for the step and j, and sum_kW_k^{-1/p} <= 2, sum_kW_k^{-1} <= 2. So the conditions which belong to m fail with probability <= R_{m+1}^C(rho_m^{p+2}+rho_m^{2/p}) <= R_m^{-1}. []

### 13.9 End of the proof of Theorem G

12.7 and 12.8 can now be repeated word for word, with dd_m := rho_m^{M/2} (sum|F_nu| <= sum eh_nu^{0.9} <= rho_m^{0.89M}), and with chi_* := rho_m^{M/5}rho_{m+1}^{1/2}: by Prop. 38(c), for r_* = 8rho_{m+1}^{1/2},
 sum_D|chi_D|_{s',r_*,1} <= 2p rho_m^{M/4}r_*+2(r_*/r_f)^{2p} <= chi_* (for p = 1, D >= 4 gives (r_*/r_f)^2).
As M >= 600, dd_m <= rho_m^{300} and chi_* <= rho_m^{120}rho_{m+1}^{1/2}; this suffices in all places of 12.7 (in *Fourier coefficients* the error rho_{q-1}^{100} is used, not more). The lower bound in *Independence* is rho_m^{p+2}/W_k-2|k|rho_{m+1}^{0.9} > 0 for m large. In *Injectivity* the nonlinearity is locally Lipschitz in the region |u_x| < const, in which our solutions stay. []

### 13.10 Remarks

1. *Where (c1) is needed.* For p >= 2 the opened modes of the stage m produce in K_old terms of the degrees 4,...,2p of size rho_m^{p-1},..., e.g. rho_mI_cI_{c'} for p = 2. If they were not functions of the actions up to errors rho_m^{M/2}, then dividing by the divisors rho_m^{p+2} would destroy the information on the terms of degree 2p+2, and also the statement that d_n is a polynomial of degree < p in tau_{n_0} plus rho^pC_{nn_0}tau_{n_0}^p plus smaller terms.
2. *Why not a Lipschitz twist in tau.* For p >= 2 the derivative of k.omega with respect to tau_{n_0} can vanish for some tau; only the p-th divided difference is bounded below. This costs the power 1/p in the measure, and is the reason for W_k = (...)^p.
3. *What is proved for the equation (1):* for every p >= 1, 0 < |eps| <= eps_0(d,D_0,V_*), lam != 0, almost every V: invariant tori of full dimension (all eigenmodes excited), for a set of actions rho_n = tau_nexp(-R_{m(n)}^beta) of measure >= 1-L^{-1/2} in tau, for every beta in (0,1).
4. *What an auditor should check first:* Lemma 36(b),(d); Lemma 37 and (13.6) (this replaces the weight w^{3/2}); Prop. 38(b'),(e) (sizes of X_D; which monomials of degree 2p+2 survive); Lemma 39(c) and (b); (13.9).

(End of Section 13. I go on with d = 1, every eps != 0; interim word at 18:15 UTC.)
