<!-- P218, Section 14 of the text of the independent constructor (AI agent bc-052f9c76-043b-5583-90f3-8a7c7588e2ab, Claude Opus 5.6, Grok Build cloud agent), Theorem H: exact localization hypothesis; d = 1 and every eps != 0. Received as message(s) 21 between 17:32 and 18:15 UTC, 22 December 2026; joined without changes by the coordinator. Not audited when this file was written. No human has checked this text. -->

MESSAGE 21. (A) The five-line statement for p >= 2. (B) Section 14 (Theorem H: d = 1 and every eps != 0; exact hypothesis for d >= 2), complete, as an ADDITION.

(A) p >= 2: yes, for ALL modes. The complete proof is Section 13 = messages 18-20 (sent before your message arrived).
Theorem G. Let p >= 1, f real analytic near 0, f(t) = lam t^p+O(t^{p+1}), lam != 0 (e.g. f(t) = lam t^p), 0 < |eps| <= eps_0(d,D_0,V_*). Then Theorem F holds word for word for i u_t = (eps Delta+V)u+f(|u|^2)u: every beta in (0,1), a.e. V, all large L = 2^i, ALL modes excited, rho_n = tau_nexp(-R_m^beta), tau in a subset of [1,2]^S of measure >= 1-L^{-1/2}, R_m = A^mL, A = A(beta,p).
Dichotomy (Prop. 40) for EVERY k != 0: let kap = max|k_n| = |k_{n_0}|, n_0 in S^{(q)}, d = k.omega+j.Omega. Either d moves with speed >= kap/(6|Bh_q|^p) in one V_x, x in Bh_q; or the p-th divided difference of d in the single amplitude tau_{n_0} has modulus >= |lam|rho_q^p kap/(3|Bh_q|^p). In the second case {|d| < delta} has measure O((delta/rho_q^p)^{1/p}) R_q^C in tau_{n_0}, and this is enough.

(B)
## 14. Theorem H: no smallness of eps. The exact localization hypothesis; d = 1 and every eps != 0

### 14.1 Statement

In Sections 11-13 |eps| <= eps_0 was used only in Lemma 2, i.e. for (G1), and through (P2)-(P4) for (i). Now let eps != 0 be arbitrary, I := [-V_*-2d|eps|,V_*+2d|eps|] (so spec(H_Lam) is in I). The hypothesis is

(Loc) There are C, mu > 0 such that for every cube Lam = {|x|_inf <= R} and every ring Lam = {R < |x|_inf <= R'} the real normalized eigenfunctions psi_n of H_Lam satisfy E sum_n|psi_n(x)||psi_n(y)| <= C e^{-mu|x-y|} for all x,y in Lam. (C, mu do not depend on R, R'.)

It is used only for the rings B_m (B_1 is a cube), not for Bh_m, and only in the following weaker form; ν := min(mu,4)/4:
(G1_ν) sum_n|psi_n(x)||psi_n(y)| <= R_m^{2d+2}e^{-4ν|x-y|} for all x,y in B_m; and P((G1_ν) is false for B_m) <= CR_m^{-1}.
(Loc) implies this by Chebyshev's inequality: the probability is <= |B_m|^2CR_m^{-2d-2} <= CR_m^{-2}.

**Theorem H.** (a) Let d >= 1, eps != 0, lam != 0, V_x independent with densities <= D_0 and |V_x| <= V_*, and let (Loc) hold. Then Theorem F and Theorem G (every p >= 1, every beta in (0,1), almost every V) are true for this eps. The only change is in (i): e^{-ell_{m-1}} and e^{-ell_{m-1}/3} are replaced by e^{-ν ell_{m-1}} and e^{-ν ell_{m-1}/3}. (Other inputs as before: (P5), which needs no localization, and (P2)-(P4) for (i).) Theorem E is also true for this eps, with |psi_n(x)| <= R_m^Ce^{-4ν|x-x_n|}.
(b) If d = 1, then (Loc) holds for every eps != 0. So for d = 1 Theorems E, F and G are true for every eps != 0 and every lam != 0. The V_x need not be identically distributed.

*Rings for d = 1.* A ring is a pair of intervals. H_Lam is the direct sum of the operators of the two intervals, and its spectrum is almost surely simple; so every psi_n lives on one of the two intervals, and (Loc) for pairs is the same as (Loc) for intervals. (P5) for pairs also follows from (P5) for intervals: fix V on one interval and use (P5) for the other one with a constant c_0. No proof in Sections 11-13 uses that a ring is connected.

### 14.2 Proof of (a)

We replace every exponential of a distance by its ν-th power. In detail: the weights are w_m(n) := e^{ν h(n)}, h as before (in Section 11: exp(ν max(ell_m-d^+,0)), and exp(3ν diam) in |||.|||; in Section 13: e^{ν sp(M)}); and for L >= L_0(ν,...) the relations between the scales are
 R_{m+2}^C <= rho_m^{-1/1000}, rho_{m+2}^{-C} <= exp(ν ell_m/10) (true because beta < (1+beta)/2).
R_m, ell_m, rho_m, out_m, in_m, 𝒴_m, active/inactive are not changed. The estimates in which distances occur are now:
- Lemma 20(a): |psi_n(x)|^* <= R^Ce^{-4ν|x-x_n|} (the proof uses only (G1_ν) and a Neumann series). Lemma 23: ||Err|| <= R^Ce^{-4ν ell_{m-1}}; in (b), (c) e^{-ν ell} instead of e^{-ell}.
- Lemma 28: (a) delta = rho_m^{1/2}+R^Ce^{-4ν ell_m}+R^Ch_{m+1}; (b) |psi_a| <= R^Ce^{-2ν ell_m} next to B_{m+1}, |eta_c(a)| <= e^{-ν ell_m}; (c) T_{la} <= e^{-ν ell_m}; (d) with e^{±3ν h(x)/2}, because |h(n)-h(x)| <= |x-x_n|, and |psi_n^D(x)|^* <= e^{-ν R_{m+1}/2} for shell modes and h(x) > 0.
- (E_m)(b): |P^{bd}| <= e^{-ν ell_m/2}. (12.4): for x' next to Lam_m, w(n)|psi_n(x')|^* <= R^Ce^{-2.5ν(ell_{m+1}-1)} (n in 𝒩_{m+1}\in_{m+1}). Prop. 30(d): |P^{e,1}| <= e^{-1.5ν ell_{m+1}}. Lemma 31: |P^{e,2}| <= e^{-ν ell_{m+1}}, class (C) <= e^{-ν ell_{m+1}/5}. Lemma 32: |psi_a(x)|^*/w_{m+1}(a) <= R^Cexp(ν(-4d^+(a)+4-ell_{m+1}+d^+(a))) <= R^Ce^{-ν ell_{m+1}}.
- Prop. 33: the error in dE_n/dV_x for shell modes is e^{-ν ell_{q(n)-1}}, still smaller than all powers of rho_{q(n)}. Lemma 35: (a) e^{-2ν ell_{m-1}}, e^{-ν ell_1}; (b) with these exponents divided by 4.
- Section 13: (13.4) with e^{-ν ell_m}; in (13.6) all exponents are multiplied by ν; class (C) in Lemma 39: e^{-ν ell_{m+1}/2}.
- Section 11: Lemma 22: e^{-1.5ν ell_m}, e^{-ν ell_m/2}; (J_m): |P_m^e| <= e^{-ν ell_m}; Lemma 25, Prop. 26 in the same way.
The inequalities between exponents of this kind are homogeneous in ν; so they remain true. In all other places e^{-cν ell_m} is compared with powers of R_{m+2} and rho_{m+2}, and this is the relation between the scales above. Everything else (Birkhoff normal form, KAM steps, twist, measure, convergence) contains no distances and uses no bound for |eps|; the constants C, kap_i, L_0 depend on eps anyway. []

### 14.3 Proof of (b)

**Lemma 42.** Let d = 1, eps != 0. There are C, mu > 0, depending only on eps, D_0, V_*, such that E sum_n|psi_n(x)||psi_n(y)| <= Ce^{-mu|x-y|} for every finite interval Lam in Z and all x,y in Lam (psi_n the real normalized eigenfunctions of H_Lam).

Proof. (The operators T_r are those of Kunz and Souillard.) *Step 1: a contraction.* Let D := |eps|D_0, M_0 := (2V_*+2|eps|)/|eps|, and let 𝓡 be the set of all probability densities r on R with r <= D and r = 0 outside of [-M_0,M_0]. For r in 𝓡, g in L^2(R) put
 (T_rg)(u) := int r(v)|v-u|^{-1}g(1/(v-u))dv = int r(u+t)(𝖩g)(t)dt, (𝖩g)(t) := |t|^{-1}g(1/t).
𝖩 is unitary on L^2(R), 𝖩^2 = 1. Let g^(xi) := int e^{-i xi t}g(t)dt. C_rg := int r(.+t)g(t)dt satisfies |(C_rg)^(xi)| = |r^(xi)||g^(-xi)|, and |r^| <= 1; so T_r = C_r𝖩 has norm <= 1. We claim: there is kap < 1, depending only on D and M_0, with
(14.1) ||T_{r_1}T_{r_2}|| <= kap for all r_1,r_2 in 𝓡.
(i) Let xi_0 := 1/10. There is eta_0 in (0,1), depending only on D and M_0, with |r^(xi)|^2 <= 1-eta_0 for |xi| >= xi_0, r in 𝓡. Indeed |r^(xi)| = int r(t)cos(xi t-phi)dt for some phi. If this is > 1-eta_0, then int r(t)(1-cos(xi t-phi))dt < eta_0; so the set {1-cos(xi t-phi) < 2eta_0} has r-measure > 1/2, and its part in [-M_0,M_0] has Lebesgue measure > 1/(2D). But this measure is <= (M_0|xi|/pi+2)*2arccos(1-2eta_0)/|xi| <= 2(M_0/pi+20)arccos(1-2eta_0), and this is < 1/(2D) if eta_0 is small.
(ii) Let ||f|| = 1, g := 𝖩f, h := C_{r_2}g, h' := 𝖩h, and suppose ||T_{r_1}T_{r_2}f||^2 = ||C_{r_1}h'||^2 > 1-eta_0/100. For G in L^2 let hi(G) := (1/2pi)int_{|xi|>=xi_0}|G^|^2. By (i), 1-eta_0/100 < ||h'||^2-eta_0hi(h') and 1-eta_0/100 < ||h||^2 <= 1-eta_0hi(g). So hi(h') <= 1/100 and hi(h) <= hi(g) <= 1/100. If ||G|| <= 1 and hi(G) <= 1/100, then the part G_1 of G with the frequencies |xi| < xi_0 satisfies |G_1(t)| <= (1/2pi)(2xi_0)^{1/2}(2pi)^{1/2} = (xi_0/pi)^{1/2}; so (int_{-1}^1|G|^2)^{1/2} <= (2xi_0/pi)^{1/2}+1/10 < 0.36. We use this for G = h and for G = h' = 𝖩h. As int_{|t|>1}|h|^2 = int_{-1}^1|𝖩h|^2, we get ||h||^2 <= 2(0.36)^2 < 0.3, a contradiction. This proves (14.1) with kap^2 = 1-eta_0/100.

*Step 2: Green's functions.* Let E in I and v_j := (V_j-E)/eps; its density r_j is in 𝓡. Let a <= y <= b, u_j := eps G_{[j,b]}(j,j;E) (a <= j <= b), u_{b+1} := 0. By the Schur complement u_j = 1/(v_j-u_{j+1}), and G_{[j,b]}(j,y) = -eps G_{[j,b]}(j,j)G_{[j+1,b]}(j+1,y) for j < y; so
 |eps G_{[a,b]}(a,y;E)| = prod_{j=a}^y|u_j|.
u_{y+1} depends only on the V_j with j > y. With (A_rg)(u) := int r(v)|v-u|^{-1/2}g(1/(v-u))dv we have
 E(prod_{j=a}^y|u_j|^{1/2} | u_{y+1} = u) = (A_{r_y}A_{r_{y-1}}...A_{r_a}1)(u).
By the Cauchy-Schwarz inequality A_r(g^{1/2}) <= (T_rg)^{1/2} for g >= 0. The function phi := A_{r_a}1 satisfies phi <= 1+4D, and phi(u) <= (2/|u|)^{1/2} for |u| >= 2M_0; so g_0 := phi^2 is in L^2(R) with a norm <= C. For y > a the operators A_r are monotone on non-negative functions, and by (14.1)
 A_{r_{y-1}}...A_{r_{a+1}}phi <= g^{1/2}, g := T_{r_{y-1}}...T_{r_{a+1}}g_0, ||g|| <= C kap^{(y-a-2)/2}; (A_{r_y}g^{1/2})^2 <= T_{r_y}g <= ||r_y||_2||𝖩g||_2 <= D^{1/2}||g||.
Hence, uniformly in E in I, a, y, b,
(14.2) E|eps G_{[a,b]}(a,y;E)|^{1/2} <= C e^{-mu(y-a)}, mu := (1/4)log(1/kap)
(for y = a this is phi <= 1+4D). By reflection the same holds for the right end point.

*Step 3: eigenfunctions.* Let x < y be in Lam = [a,b]. In the proof of Lemma 2 the smallness of eps is used only in the last inequality. With K = H_{Lam\x} = H_{[a,x-1]}⊕H_{[x+1,b]} we have ((K-E)^{-1}chi)(y) = G_{[x+1,b]}(x+1,y;E), and so by that proof and (14.2)
 E sum_n|psi_n(x)|^{3/2}|psi_n(y)|^{1/2} <= D_0int_IE|eps G_{[x+1,b]}(x+1,y;E)|^{1/2}dE <= Ce^{-mu|x-y|}.
By reflection this is true also for x > y. The Cauchy-Schwarz inequality (for the sum and for E) gives the bound for sum_n|psi_n(x)||psi_n(y)|. []

This proves (b). [(P2)-(P4) for (i): (Loc) for the intervals [-R,R] gives (L) of your first message by the usual limit R -> infinity.] []

### 14.4 References and remarks

1. *References (checked today on arXiv).* For i.i.d. V_x, (14.2) at every energy and every disorder, uniformly in the intervals [a,b], is known: N. Minami, Comm. Math. Phys. 177 (1996), 709-725, Prop. A.1; E. Hamza, R. Sims, G. Stolz, J. Math. Anal. Appl. 365 (2010), 435-446 (arXiv:0907.4771), Theorem 4.1. (Minami's appendix I know only through its citation there and in Hamza-Sims-Stolz, arXiv:1108.3811.) For independent V_x which are NOT identically distributed: D. Damanik, A. Gorodetski, An extension of the Kunz-Souillard approach to localization in one dimension and applications to almost-periodic Schroedinger operators, arXiv:1510.07349 (Adv. Math. 297 (2016)); their Lemma 2.3 is an exact formula for E sum_n|psi_n(x)||psi_n(y)| on [-L,L] with different densities r_j and an arbitrary bounded background, and their Lemma 2.4(e) is the contraction (14.1), stated for densities which are rescalings of one density. In infinite volume: A. Gorodetski, V. Kleptsyn, Non-stationary Anderson localization, Comm. Amer. Math. Soc. 5 (2025), 81-143 (arXiv:2403.15970). I found no reference which states Lemma 42 exactly (finite intervals, uniform constants, arbitrary densities <= D_0); so the paper should contain the proof above.
2. *Numerical check of (14.1):* V_x uniform on [-1,1], eps = 0.2, 1, 5: a discretization (Fourier basis on the circle u = tan(phi/2), cut-offs 20, 40, 80, stable to three digits) gives ||T_r|| = 1.000 and ||T_r^2|| = 0.634, 0.963, 0.998. (The norm in (14.1) does not depend on E, because a translation of r_1 or r_2 is only a unitary factor.) The product formula in Step 2 was compared with a direct computation of the resolvent (15 digits).
3. For d >= 2, (Loc) is proved here for |eps| <= eps_0 (Lemma 2). For larger |eps|, (Loc) concerns ALL eigenfunctions, also those in the middle of the spectrum; so it is not known, and for d >= 3 and large |eps| it is expected to be false.
4. The decay |U(theta)_x| <= C exp(-|x|_inf^beta/3) and the bounds for omega_n do not depend on ν. L_0 and L(V) depend also on eps, C, mu.

(End of Section 14.) Next: the list of constants in the order of their choice for Sections 11, 12 (and 13), and the half-page overview. Questions of the auditors have priority.
