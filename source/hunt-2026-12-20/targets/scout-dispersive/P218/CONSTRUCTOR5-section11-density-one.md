<!-- P218, Section 11 (Theorem E, density one, p = 1). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-052f9c76-043b-5583-90f3-8a7c7588e2ab), the author of CONSTRUCTOR5-independent.md;
sent in four messages, 16:21 UTC, 22 December 2026 to 16:23 UTC, 22 December 2026, joined here without changes by the coordinator. Not audited. No human has checked this text. -->

MESSAGE 9 (Section 11, part 1 of 4). RESULT: Theorem E with density ONE, not only 1-C|eps|^K, for the cubic equation (p = 1). All eigenmodes of the ring operators are excited, except those centred in thin shells of total density 0. The proof uses your fact (P5) as a black box (tuples of a fixed length 2J(beta)); everything else is proved in the text. The new idea is a dichotomy for the twist: from V, or else from one amplitude (point (2) below). Parts 2-4 follow at once.

## 11. Theorem E: all modes except a set of density zero (p = 1)

In this section p = 1, lam != 0 and H := eps Delta+V on l^2(Z^d). Notation of Sections 1, 2 and 10. The only input which is not proved in this text is fact (P5) of your first message:

(P5) For every M >= 2 there are C, b, s > 0 (depending on M, d, D_0, V_*, eps) such that for every cube or cubic annulus Lam, every c in R^j, j <= M, |c| >= 1, and every eta > 0: P(|c_1E_{i_1}+...+c_jE_{i_j}| <= eta for some j different eigenvalues of H_Lam) <= C|Lam|^b eta^s.

It is used only for j <= 2J, J = J(beta) a fixed number, and only with polynomial losses.

**Rings.** They are now defined with the maximum norm |x|_inf (|x-y| and dist are still the l^1 ones), and they are a partition of Z^d: R_m = 2^mL, Lam_m = {|x|_inf <= R_m}, Lam_0 = empty, B_m = Lam_m\Lam_{m-1}; Bh_m := B_{m-1} u B_m (m >= 2); ell_m = R_m^{(1+beta)/2}. 𝒩_m = {(m,i) : 1 <= i <= |B_m|}, 𝒩 = union of the 𝒩_m. For n = (m,i) let E_n be the i-th eigenvalue of H_{B_m} (increasing order) and psi_n a real normalized eigenfunction, extended by 0. So (psi_n)_{n in 𝒩} is an orthonormal basis of l^2(Z^d).

**Theorem E.** There is eps_0(d,D_0,V_*) > 0 such that for p = 1, 0 < |eps| <= eps_0, lam != 0, every beta in (0,1) and almost every V the following holds for all sufficiently large L = 2^i. There are sites x_n with |psi_n(x)| <= R_m^Ce^{-4|x-x_n|} (n in 𝒩_m). Let S be the set of all n in 𝒩_m, m >= 1, with dist(x_n,Z^d\B_m) > ell_m, and rho_n^0 := exp(-R_m^beta/300) for n in S n 𝒩_m.
 (i) S has density one: #{n in S : |x_n|_inf <= R}/#{x : |x|_inf <= R} = 1+O(R^{-(1-beta)/2}) for R -> infinity.
 (ii) There is a set T_V in [1,2]^S of product Lebesgue measure >= 1-L^{-1/2} such that for tau in T_V, with rho_n := tau_n rho_n^0, there are omega in R^S and a continuous injective map U : T^S -> l^2(Z^d) with
 (iii) k.omega != 0 for every finitely supported k in Z^S\{0}; |omega_n-E_n| <= (rho_n^0)^{1/2};
 (iv) for every theta in T^S, u(t) = U(theta+t omega) solves (1); u is Bohr almost periodic, and the closure of its orbit is U(T^S), homeomorphic to T^S;
 (v) |<psi_n,u(t)>| >= rho_n^{1/2}/2 for all t in R and all n in S, and the Fourier-Bohr coefficient of <psi_n,u(t)> at e^{-i omega_n t} is not zero; |U(theta)_x| <= C exp(-|x|_inf^beta/601); sup_theta||U(theta)|| -> 0 as L -> infinity.

So all eigenmodes (of the ring operators; they are eigenfunctions of H on Z^d up to errors e^{-ell_m}) are excited at the same time, except those centred in thin shells near |x|_inf = 2^mL. There are no "bad sites" any more.

**New points compared with Theorem D.**
(1) We open eigenfunctions, not sites. No smallness of eps is needed for the twist (eps_0 is used only in Lemma 2).
(2) *Twist from V or from the amplitudes.* Let T_{nn'} = sum_x psi_n(x)^2psi_{n'}(x)^2. If V_x moves, k.E moves with speed D_x = sum_n k_n psi_n(x)^2. All D_x can vanish although k != 0 (resonant pairs of sites), and so V alone does not give a twist. But for p = 1 the averaged nonlinearity is (lam/2)<I,(2T-diag T)I>, I = actions; so if the action I_{n_0} moves, k.omega moves with speed lam times
 ((2T-diag T)k)_{n_0} = 2 sum_x psi_{n_0}(x)^2D_x - T_{n_0n_0}k_{n_0}, T_{n_0n_0} >= 1/|B_m|.
If all |D_x| are small, the second term dominates. So for every k != 0 there is a twist: either in one V_x with speed >= |k_{n_0}|/(6|B_m|), or in one amplitude with speed >= |lam|rho|k_{n_0}|/(3|B_m|). Normal frequencies only add terms to D_x.
(3) The second twist is of the size of the actions. So the perturbation must be made smaller than rho^{300} before the KAM iteration starts. This is done by a Birkhoff normal form of a fixed order J(beta) in each ring; (P5) gives divisors >= R_m^{-C}, and rho = exp(-R_m^beta/300) beats all powers of R_m.
(4) Discrete choices are made on small cells of potentials (a simpler version of the "histories").

### 11.1 Good potentials and cells

*Constants.* beta, lam, eps are fixed. v_* := max(2,4/(1-2^{-beta})); J := least integer with 0.79J >= 600v_*+302. The constants kap_2 (depending on J and (P5)), kap_3, kap_5, kap_4, kap_1, kap_0, L_0 are chosen in this order. C denotes constants which may depend on d, D_0, V_*, eps, beta, lam and on the kap_i chosen before, never on L or m; R_m^C stands for a power whose exponent is such a constant.
 rho_m := exp(-R_m^beta/300), e_m := rho_m^{300} = exp(-R_m^beta).
As beta < (1+beta)/2 < 1, for L >= L_0 every power R_{m+1}^C is <= rho_{m-1}^{-1/1000}, and every e_{m+1}^{-C} is <= exp(ell_{m-1}/10) (index 0 is to be read as 1). This is used without comment.

g_m := R_m^{-kap_2}. V is called *good* if for all m
(G1) sum_{n in 𝒩_m}|psi_n(x)||psi_n(y)| <= R_m^{2d+2}e^{-4|x-y|} for x,y in B_m;
(G2) |k.E| >= g_m for all k in Z^{𝒩_m} with sum_n k_n = 0, 0 < |k|_1 <= 2J (in particular the eigenvalues of H_{B_m} have gaps >= g_m);
(G3) (m >= 2) the eigenvalues of H_{Bh_m} have gaps >= g_m.
By the proof of Lemma 2 (delta' = R_m^{-1}) and by (P5) (finitely many vectors c, |c|_1 <= 2J), P(V is not good) <= sum_m CR_m^{-1} <= C/L, if kap_2 is large.

*Cells.* h_m := R_m^{-kap_3}, kap_3 a natural number. For x in B_q we round V_x down to a multiple of h_{q+1}. A *cell* of a union Y of rings is the set of all potentials on Y, |V_x| <= V_*, with given rounded values; it is a product of intervals of length <= h_{q+1} (x in B_q). A cell of B_m is admissible if it contains some V° with (G1), (G2); a cell of Bh_m if it contains some V° with (G3); a cell of Lam_m if its restrictions to all B_q (q <= m) and Bh_q (2 <= q <= m) are admissible. All cells of a good V are admissible. |f|^* = sup+Lip for functions on a cell, with the l^1-distance.

**Lemma 20.** Let L >= L_0 and let 𝒞 be an admissible cell of B_m. (a) There are sites x_n in B_m (depending only on 𝒞) and a choice of the signs of psi_n such that on 𝒞: |psi_n(x)|^* <= R_m^Ce^{-4|x-x_n|} with C = C(d,kap_2); dE_n/dV_x = psi_n(x)^2; |k.E| >= g_m/2 for all k as in (G2); |psi_n(x)^2(V)-psi_n(x)^2(V')| <= R_m^{-4d-10} for V,V' in 𝒞.
(b) For Y in B_m: |Y_-|-1 <= #{n in 𝒩_m : x_n in Y} <= 2|Y_+|, where Y_+ = {x in B_m : dist(x,Y) <= C log R_m}, Y_- = {x in Y : dist(x,B_m\Y) > C log R_m}.
Proof. (a) Let V° in 𝒞 satisfy (G1), (G2), with E_n°, psi_n°. |V-V°| <= h_m, so |E_n-E_n°| <= h_m on 𝒞 (Weyl), which gives the third claim. On the circle |E-E_n°| = g_m/4 we have |(H°_{B_m}-E)^{-1}(x,y)| <= a e^{-4|x-y|}, a := 4g_m^{-1}R_m^{2d+2}, by (G1). By the Neumann series |(H_{B_m}-E)^{-1}(x,y)| <= a e^{-4|x-y|}sum_i(a|B_m|h_m)^i <= 2ae^{-4|x-y|} for all V in 𝒞, if kap_3 is large. By the resolvent identity the resolvents of V, V' in 𝒞 differ by at most 4a^2|V-V'|_1e^{-4|x-y|}. We integrate over the circle: P_n(x,y) = psi_n(x)psi_n(y) satisfies |P_n(x,y)|^* <= R_m^{C(d,kap_2)}e^{-4|x-y|} and |P_n(x,y)(V)-P_n(x,y)(V')| <= R_m^{C(d,kap_2)}h_m <= R_m^{-4d-10}. Let x_n be a maximum point of |psi_n°|. Then P_n(x_n,x_n) >= 1/|B_m|-R_m^{-4d-10} >= 1/(2|B_m|) on 𝒞, and psi_n(x) := P_n(x,x_n)P_n(x_n,x_n)^{-1/2} has all properties.
(b) If x_n in Y, then sum_{x in Y_+}psi_n(x)^2 >= 1/2. As sum_n psi_n(x)^2 = 1, #{n : x_n in Y}/2 <= |Y_+|. If x_n is not in Y and x in Y_-, then psi_n(x)^2 <= R_m^{-3d}; so |Y_-| = sum_{x in Y_-}sum_n psi_n(x)^2 <= #{n : x_n in Y}+1. []

*Types of modes.* For n in 𝒩_m let d^+(n) := dist(x_n,Z^d\Lam_m), d^-(n) := dist(x_n,Lam_{m-1}) (:= infinity if m = 1);
 out_m := {d^+ <= ell_m}, in_m := {d^- <= ell_m}, S^{(m)} := 𝒩_m\(out_m u in_m) (the modes which will be opened), S_m := S^{(1)} u...u S^{(m)};
 n is *active* if d^+(n) > ell_m/2 and d^-(n) > ell_m/2; 𝒜_m := set of the active n in 𝒩_m; so S^{(m)} is in 𝒜_m;
 w_m(n) := exp(max(ell_m-d^+(n),0)) for n in 𝒩_m; w_m := 1 for all modes of earlier rings. So w_m = 1 on S^{(m)} u in_m and
(11.1) w_m(a) <= w_m(b)e^{|x_a-x_b|} for a,b in 𝒩_m.

### 11.2 Birkhoff normal form in a ring

Fix m and an admissible cell 𝒞 of B = B_m. Put u|_B = sum_{n in 𝒩_m}q_n psi_n, so i q_n' = d/d conj(q_n) of
 𝓗_B = H_2+K_4, H_2 = sum_nE_n|q_n|^2, K_4 = (lam/2)sum_{x in B}|sum_n psi_n(x)q_n|^4; {F,G} = -i sum_n(F_{q_n}G_{conj q_n}-F_{conj q_n}G_{q_n}).
q and conj q are treated as independent variables. For polynomials f = sum f_{alpha beta}q^alpha conj(q)^beta with coefficients depending on V in 𝒞 let
 |||f||| := sum|f_{alpha beta}|^*exp(3 diam(alpha,beta)), diam(alpha,beta) := diameter of {x_n : alpha_n+beta_n > 0};
|||f|||_{(n)} is defined in the same way with the diameter of {x_n} u {x_l : alpha_l+beta_l > 0}.

**Lemma 21.** There are kap_5 and real, gauge invariant polynomials chi_2,...,chi_J (chi_j homogeneous of degree 2j, depending only on q_n, conj q_n with n active) such that with G := R_m^{kap_5} and Phi^B := X^1_{chi_2}∘...∘X^1_{chi_J}, defined for |q_n|,|conj q_n| <= G^{-1}, the following holds.
(a) 𝓗_B∘Phi^B = H_2+Z+𝓡, Z = sum_{i=2}^J Z_{2i}, 𝓡 = sum_{i>=2}𝓡_{2i} (homogeneous of degree 2i), |||Z_{2i}|||, |||𝓡_{2i}||| <= G^{i-1}. Z depends only on I_n = |q_n|^2, n active. Every monomial of 𝓡_{2i}, i <= J, contains a variable q_n^± with n not active. Z_4 = (lam/2)sum_{n,n' active}(2T_{nn'}-delta_{nn'}T_{nn})I_nI_{n'}.
(b) q_n∘Phi^B = q_n if n is not active; q_n∘Phi^B = q_n+h_n, h_n = sum_{i>=1}h_{n,2i+1}, |||h_{n,2i+1}|||_{(n)} <= G^i, if n is active.
All coefficients of Z, 𝓡 are real.
Proof. *Brackets.* If f, g are homogeneous of degrees D, D', then |||{f,g}||| <= DD'|||f||| |||g|||, because a term of {f,g} comes from two monomials with a common index n, and sum_n(alpha_n beta'_n+beta_n alpha'_n) <= DD'; the diameters add. The same holds with |||f|||_{(n)}, |||{f,g}|||_{(n)}. Let ad f := {f,chi}, chi homogeneous of degree 2j (2 <= j <= J), |||chi||| <= X, and D' := the least integer >= D/2. Then
(11.2) |||ad^lf|||/l! <= (1/l!)prod_{i=0}^{l-1}[2j(D+2i(j-1))]X^l|||f||| <= (4j^2X)^l binom(D'+l-1,l)|||f||| <= 2^{D'+l-1}(4j^2X)^l|||f|||.
*Start.* |x-x_{n_1}|+...+|x-x_{n_4}| >= diam; so by Lemma 20(a) |||K_4||| <= R_m^C.
*Induction.* Let K^{(2)} = 𝓗_B. Assume that K^{(j)} = H_2+sum_{i>=2}K^{(j)}_{2i} with |||K^{(j)}_{2i}||| <= G_j^{i-1}, G_j >= 1, where for i < j K^{(j)}_{2i} is a function of the I_n, n active, plus monomials which contain a non-active variable. Let K' be the sum of the monomials of K^{(j)}_{2j} which contain only active variables and have alpha != beta, and chi_j := sum i((alpha-beta).E)^{-1}K'_{alpha beta}q^alpha conj(q)^beta. As {H_2,q^alpha conj(q)^beta} = i((alpha-beta).E)q^alpha conj(q)^beta, we have {H_2,chi_j} = -K'. By gauge invariance and Lemma 20(a) |(alpha-beta).E| >= g_m/2, so X := |||chi_j||| <= R_m^CG_j^{j-1}. K^{(j+1)} := K^{(j)}∘X^1_{chi_j} = sum_l ad^lK^{(j)}/l!. The parts of degree 2i, i < j, do not change; the part of degree 2j becomes K^{(j)}_{2j}-K'. For i > j the part of degree 2i is the sum of ad^lK^{(j)}_{2i'}/l!, i' >= 2, i'+l(j-1) = i, and of -ad^{l-1}K'/l!, j+(l-1)(j-1) = i. By (11.2) its norm is at most
 2 sum_{i'+l(j-1)=i}2^{i'+l-1}(4j^2X)^lG_j^{i'-1} = 2 sum(2G_j)^{i'-1}(8j^2X)^l <= 2(i-1)(G_{j+1}/4)^{i-1} <= G_{j+1}^{i-1},
if G_{j+1} := R_m^CG_j is such that 2G_j <= G_{j+1}/4 and 8j^2X <= (G_{j+1}/4)^{j-1}. This is the induction step. After the step j = J we have (a) with every kap_5 such that G >= G_{J+1}. Z_4 is the part of K_4 with alpha = beta and active indices; for complex a_n the mean of |sum_n a_ne^{i phi_n}|^4 over the phases is 2(sum|a_n|^2)^2-sum|a_n|^4.
(b) Apply the operators exp(ad_{chi_2}), exp(ad_{chi_3}),... to f = q_n (D = 1). If |||f_{2i+1}|||_{(n)} <= G_j^i for i >= 0, then after the next step the norm of the part of degree 2i+1 is <= sum_{i'+l(j-1)=i}2^{i'+l}(4j^2X)^lG_j^{i'} <= (i+1)(G_{j+1}/4)^i <= G_{j+1}^i. chi_j does not depend on q_n if n is not active.
*Flows.* We choose kap_5 so large that G >= (16J G_{J+1})^2. On |q_n|,|conj q_n| <= 2G^{-1} the vector field of chi_j is at most 2jX(2G^{-1})^{2j-1} <= G^{-1}/(4J). So the composition of the flows exists for complex times |t| <= 2 and stays in this polydisc if it starts in |q_n|,|conj q_n| <= G^{-1}, and the Lie series converge to the compositions. []
(The coefficients of chi_j are i times real numbers; so all K^{(j)} have real coefficients.)

(End of part 1; part 2: opening of a ring, shell blocks, KAM step.)

MESSAGE 10 (Section 11, part 2 of 4).

### 11.3 Opening of a ring

tau in [1,2]^𝒩 is given; the parameters are (V,tau); |f|^* = sup+Lip with the l^1-distance in (V,tau), V in a cell. In the ring B_m, V in an admissible cell, we put
(11.3) u|_{B_m} = sum_{n in 𝒩_m}psi_n (q_n∘Phi^B), q_n = (rho_m tau_n+y_n)^{1/2}e^{-i theta_n} for n in S^{(m)}, q_a = z_a for a in in_m u out_m.
Let I^0_n := rho_m tau_n (n in S^{(m)}), I^0_a := 0 (other active a), Z_n := dZ/dI_n(I^0) (:= 0 if n is not active), omega^0_n := E_n+Z_n (n in S^{(m)}), Omega^0_a := E_a+Z_a (a in in_m u out_m). From Lemma 21(a), at I = I^0:
(11.4) |Z_n|^* <= R_m^C rho_m; sum_n|d^2(Z-Z_4)/dI_ndI_{n'}| <= R_m^C rho_m for every n'.
If x in B_m has a neighbour outside Lam_m, we write u_x = sum_{a in out_m}psi_a(x)z_a+v_x; if x in B_m has a neighbour in Lam_{m-1}, we write u_x = sum_{a in in_m}psi_a(x)z_a+v_x. By (11.3) v_x is a sum of terms psi_n(x)q_n and psi_n(x)h_n, and |x-x_n| >= ell_m/2-1 for all n which occur (h_n occurs only for active n).
Strips: s_n := Str_m := (1/10)log(1/rho_m) = R_m^beta/3000 for n in S^{(m)}.

**Lemma 22.** Let L >= L_0, e_m^{v_*} <= r <= e_m^{1.7}, s = Str_m, w in {1,w_m}. 
(a) 𝓗_{B_m} = const+sum_n omega^0_ny_n+sum_a Omega^0_a|z_a|^2+P', |P'|_{s,r,w} <= e_m rho_m.
(b) Let z' be a further variable of weight 1. Then |z'v_x|_{s,r,1} <= e^{-1.5ell_m} for every x in B_m next to Z^d\Lam_m or to Lam_{m-1}, and |z'v_x|_{s,r,w_m} <= e^{-ell_m/2} if x is next to Lam_{m-1}.
Proof. || || = || ||_{s,r,w}. As r^2 <= rho_m/4 and e^{Str_m} = rho_m^{-1/10}, with q := C rho_m^{0.4}
(11.5) ||q_n||, ||dq_n/dtheta_n|| <= q, ||dq_n/dy_n|| <= rho_m^{-1}q (n in S^{(m)}); ||z_a|| = r/w(a) <= q.
Let f be homogeneous of degree D >= 4 in the variables q_n^± (q_n^+ = q_n, q_n^- = conj q_n), and let |||f|||' be the norm with exp(2diam) instead of exp(3diam). Then
(11.6) |f|_{s,r,w} <= D^2r^{-2}q^{D-2}|||f|||'.
This is clear for the derivatives in y_n, theta_n. For derivatives in z_a^± we use: if in a monomial a factor z_b^± remains, then w(a)||z_b|| <= e^{diam}r by (11.1); if a factor q_n^±, n in S^{(m)}, remains, then w(a)||q_n|| <= e^{diam}q. After two derivatives at least two factors remain; so all weights are compensated by exp(2diam).
(a) *𝓡_{2i}, i > J:* by (11.6) the sum is <= Cr^{-2}(Gq^2)^J <= rho_m^{0.79J-600v_*} <= rho_m^{302}. *𝓡_{2i}, i <= J:* each monomial contains a non-active z_b^±. If it contains also some q_n^± with n in S^{(m)}, then diam >= |x_b-x_n| >= ell_m/2, exp(3diam) >= exp(2diam+ell_m/2), and by (11.6) these monomials contribute <= R_m^Cr^{-2}e^{-ell_m/2}. If it contains only variables z^±, the derivatives in theta, y vanish, and by the same argument with r instead of q the contribution is <= R_m^Cr^2. *Z:* insert I_n = rho_m tau_n+y_n, I_a = |z_a|^2 and expand. The terms of order <= 1 in (y_n)_n, (|z_a|^2)_a are const+sum Z_ny_n+sum Z_a|z_a|^2. Every other term contains at least two factors y_n, |z_a|^2 and contributes <= R_m^Cr^2 (e.g. w(a)^2||y_n|| <= e^{2diam}r^2, w(a)^2|| |z_b|^2 || <= e^{2diam}r^2). The sum of all these numbers is <= e_m rho_m.
(b) A term psi_n(x)h_{n,2i+1} (or psi_n(x)q_n, i = 0) of v_x: |psi_n(x)|^* <= R_m^Ce^{-4|x-x_n|}. For w = 1 we get |z'v_x| <= R_m^Cr^{-2}exp(-4(ell_m/2-1)) (sum over i with Gq^2 <= 1/4). For w = w_m and x next to Lam_{m-1}: w_m(b) <= e^{|x_b-x|} <= exp(|x-x_n|+diam({x_n,x_b,...})), because dist(x,Z^d\Lam_m) >= ell_m; at most two such weights occur; so |z'v_x| <= R_m^Cr^{-2}exp(-2(ell_m/2-1)). []

### 11.4 Shell blocks

Let m >= 2 and 𝒴_m := out_{m-1} u in_m. V is in an admissible cell 𝒞 of Bh_m (whose restrictions to B_{m-1}, B_m are admissible). 𝔅^0 := (<psi_a,H psi_{a'}>)_{a,a' in 𝒴_m}: this matrix has the diagonal entries E_a, the entries eps g_{aa'}, g_{aa'} = sum_{|x-x'|=1}psi_a(x)psi_{a'}(x'), if a, a' belong to different rings, and 0 otherwise. For a real diagonal matrix D = diag(D_a), |D_a| <= rho_{m-1}^{1/2}, let 𝔅 := 𝔅^0+D, mu_1 < mu_2 < ... its eigenvalues, eta_c the real unit eigenvectors. For D = 0 we write mu^0_c, eta^0_c, and psi_c := sum_{a in 𝒴_m}eta^0_c(a)psi_a in l^2(Bh_m); |psi_c| = 1.

**Lemma 23.** Let L >= L_0. (a) The eigenvalues of 𝔅 have gaps >= g_m/2. With a suitable choice of signs, eta_c(a) is a Lipschitz function of (V,D) with constant R_m^C, d mu_c/dD_a = eta_c(a)^2, and |mu_c-mu_c^0|^* <= R_m^C|D|^* if D depends on parameters.
(b) |d mu^0_c/dV_x-psi_c(x)^2| <= e^{-ell_{m-1}} (x in Bh_m); |psi_c(x)^2(V)-psi_c(x)^2(V')| <= R_m^{-4d-10} for V,V' in 𝒞; |psi_c(x)| <= e^{-ell_m} if x in B_m, dist(x,Lam_{m-1}) >= 2ell_m or x in B_{m-1}, dist(x,B_m) >= 2ell_m.
(c) Let q in {m-1,m}, n_0 in S^{(q)}. Then |sum_{a in 𝒴_m active, a in 𝒩_q}eta_c(a)^2T_{an_0}-sum_{x in B_q}psi_c(x)^2psi_{n_0}(x)^2| <= rho_{m-1}^{1/3}.
Proof. (a) In the orthonormal basis psi_n, n in 𝒩_{m-1} u 𝒩_m, of l^2(Bh_m), H_{Bh_m} = 𝔅^0 ⊕ diag(E_n)_{n not in 𝒴_m}+Err, where Err consists of the entries eps g_{nn'} with n not in out_{m-1} or n' not in in_m. For these, |x-x_n| >= ell_{m-1}-1 or |x'-x_{n'}| >= ell_m-1 in the sum; so ||Err|| <= R_m^Ce^{-4ell_{m-1}}. By Weyl's inequality the i-th eigenvalue of 𝔅 ⊕ diag(E_n) differs from the i-th eigenvalue of H_{Bh_m} at the point V° of the cell with (G3) by at most rho_{m-1}^{1/2}+||Err||+h_m <= g_m/4. This gives the gaps. The entries of 𝔅^0 are Lipschitz with constant R_m^{C(kap_2)} (Lemma 20). On the convex set of all (V,D) the spectral projection P_c = eta_c eta_c^T has derivatives ||dP_c|| <= 4g_m^{-1}||d𝔅||. So P_c is Lipschitz with constant R_m^{C(kap_2)} and changes by at most R_m^{C(kap_2)}(h_m+rho_{m-1}^{1/2}) on this set. We choose signs as in Lemma 20. The formula for d mu_c/dD_a is standard; mu_c-mu^0_c = int_0^1sum_aeta_c^{(t)}(a)^2D_adt, eta_c^{(t)} for 𝔅^0+tD.
(b) Let eta = eta^0_c. d mu^0_c/dV_x is the derivative of <sum eta(a)psi_a,H sum eta(a)psi_a> for fixed numbers eta(a), i.e. psi_c(x)^2+2<sum eta(a)dpsi_a/dV_x,H psi_c>. By (a) (the bound of Err) H_{Bh_m}psi_c = mu^0_c psi_c+O(R_m^Ce^{-4ell_{m-1}}), and <sum eta(a)dpsi_a/dV_x,psi_c> = (1/2)d|sum eta(a)psi_a|^2/dV_x = 0. The second claim follows from the Lipschitz constants R_m^{C(kap_2)} of eta^0_c, psi_a, if kap_3 is large. The third claim follows from |x-x_a| >= ell_m for all a in 𝒴_m with psi_a(x) != 0.
(c) By (a) we may replace eta_c by eta^0_c, with an error <= R_m^Crho_{m-1}^{1/2}. For x in B_q, psi_c(x) = sum_{a in 𝒴_m n 𝒩_q}eta^0_c(a)psi_a(x). So the difference consists of the terms eta^0_c(a)eta^0_c(a')sum_{x in B_q}psi_a(x)psi_{a'}(x)psi_{n_0}(x)^2 with a not active, or a' not active, or a != a' both active. If a is not active, |x_a-x_{n_0}| >= ell_q/2 and |psi_a(x)psi_{n_0}(x)| <= R_m^Ce^{-2ell_q}. If a is active, then |g_{aa''}| <= R_m^Ce^{-ell_q} for all a'', and the eigenvalue equation gives |E_a-mu^0_c||eta^0_c(a)| <= R_m^Ce^{-ell_q}. If a != a' are both active, then |E_a-E_{a'}| >= g_q/2; so one of |E_a-mu^0_c|, |E_{a'}-mu^0_c| is >= g_q/4, and |eta^0_c(a)eta^0_c(a')| <= R_m^Ce^{-ell_q}. []

### 11.5 The KAM step with diagonal normal operator

For k in Z^𝒩 with finite support let W_k := prod_n(1+k_n^2R_{q(n)}^{d+1}), where n in 𝒩_{q(n)}. As sum_nR_{q(n)}^{-d-1} <= 3^dsum_qR_q^{-1} <= C/L, we have for L >= L_0
(11.7) sum_k1/W_k <= exp(4sum_nR_{q(n)}^{-d-1}) <= 2.

**Proposition 24.** Let S, 𝒳 be finite sets, 𝒩_0 = omega.y+sum_{a in 𝒳}Omega_a|z_a|^2 with real functions omega_l, Omega_a on a parameter set Pi, |omega_l|^*, |Omega_a|^* <= Q, 1+2|S|+2|𝒳| <= Q. Let P be real, gauge invariant with real coefficients, |P|_{s,r,w} <= e for all w in a finite set 𝒲 of weights with 1 in 𝒲. Let 0 < r <= 1, 0 < sig <= 1/4, sig <= sigma_l, 2sigma_l < s_l (l in S), 𝓛 := sup_{k in Z^S}(1+|k|)^2W_k^6exp(-sum sigma_l|k_l|), e <= (sig/(Q𝓛))^{kap_0}, gam := e^{1/100}, eta := e^{0.3}. Let Pi_+ be the set of all parameters in Pi with
(11.8) |k.omega+s_1Omega_a+s_2Omega_b| >= gam/W_k for all k in Z^S\{0}, s_1,s_2 in {0,1,-1}, a,b in 𝒳; |Omega_a-Omega_b| >= gam for all a != b in 𝒳.
Then for parameters in Pi_+ there is a real gauge invariant F of degree <= 2 with |F|_{s-sigma,r,w} <= e^{0.9} and (𝒩_0+P)∘X_F^1 = const+omega_+.y+sum_a Omega_{+,a}|z_a|^2+P_+, |omega_{+,l}-omega_l|^*, |Omega_{+,a}-Omega_a|^* <= e, |P_+|_{s-2sigma,eta r,w} <= e^{5/4} (w in 𝒲); P_+ is real, gauge invariant, with real coefficients.
Proof. Let R be the sum of the terms of P of degree <= 2, [R] the sum of the terms const, y_l, |z_a|^2 of R with k = 0. By (2.1) the terms of R-[R] with k = 0 are z_a conj(z_b), a != b. For a monomial, {𝒩_0,e^{ik.theta}y^lz^alpha conj(z)^beta} = i(-k.omega+(alpha-beta).Omega)e^{ik.theta}y^lz^alpha conj(z)^beta. So {𝒩_0,F}+R = [R] is solved by dividing each coefficient of R-[R] by a divisor whose modulus is >= gam/W_k (W_0 = 1). The inverse divisor has |.|^* <= W_k/gam+(W_k/gam)^2(2+|k|)Q <= 3Q(1+|k|)W_k^2gam^{-2}. Since every term of |F| is a weighted sum of the coefficients of F, |F|_{s-sigma,r,w} <= 6Q𝓛gam^{-2}|P|_{s,r,w} <= e^{0.9}. The rest is as in Prop. 15: P_+ = int_0^1{(1-t)[R]+tR,F}∘X_F^tdt+(P-R)∘X_F^1, and by Lemma 5' and (2.2) |P_+|_{s-2sigma,eta r,w} <= eta^{-2}8C_1Q sig^{-2}e^{1.9}+eta e <= e^{5/4}, if kap_0 is large. []

(End of part 2; part 3: the scheme, twist and measure.)

MESSAGE 11 (Section 11, part 3 of 4).

### 11.6 The scheme

N := least integer with (5/4)^N >= 2^{1+beta}; e_{m,nu} := e_m^{(5/4)^nu}, so e_{m,N} <= e_{m+1}^2; gam_{m,nu} := e_{m,nu}^{1/100} <= gam_{m,0} = rho_m^3; r_1 := e_1^2, r_{m,0} := r_m, r_{m,nu+1} := e_{m,nu}^{0.3}r_{m,nu}, r_{m+1} := R_{m+1}^{-kap_4}r_{m,N}. As in (10.1) (now with an additional term kap_4 log R_{m+1}/R_{m+1}^beta <= 1/100 in the recursion of v_m)
(11.9) e_m^{v_*} <= r_m <= e_m^{1.8}.
Strips: for n in S^{(q)} and m >= q: s_n^{(q)} := Str_q, sigma_n^{(m)} := Str_q/(100(m-q+1)^2), s_n^{(m+1)} := s_n^{(m)}-3N sigma_n^{(m)}; so s_n^{(m)} >= Str_q/2 >= 2; sig_m := 1/(100m^2). The quantity 𝓛_m of Prop. 24 for sigma^{(m)} is <= exp(R_m^{beta/2}); the proof is that of (10.5), with <j> replaced by R_q for n in S^{(q)}.

*Normal modes.* 𝒴_q^* := {(q,c) : 1 <= c <= |𝒴_q|}; 𝒳_m := 𝒴_2^* u ... u 𝒴_m^* u out_m. For a = (q,c) in 𝒴_q^* let psi_a := psi_c, mu_a^0 := mu_c^0 of Lemma 23 for Bh_q; for a in out_m mu^0_a := E_a. w_m := 1 on all 𝒴_q^*.

**Induction hypothesis (J_m).** For every admissible cell 𝒞 of Lam_m there are a set Pi_m in 𝒞 x [1,2]^{S_m} and, for the parameters in Pi_m, a canonical gauge equivariant map Psi_m^0 with
(11.10) 𝓗∘Psi_m^0 = const+omega.y+sum_{a in 𝒳_m}Omega_a|z_a|^2+P_m+Gam_m+P_m^e+𝓗_{Lam_m^c}. Here
 P_m depends on theta, y (indices in S_m) and z_a, a in 𝒳_m, is real, gauge invariant, with real coefficients, |P_m|_{s^{(m)},r_m,w} <= e_m for w = 1 and w = w_m;
 Gam_m = 2eps Re sum_{x in B_m,x' in B_{m+1},|x-x'|=1}sum_{a in out_m}psi_a(x)conj(z_a)u_{x'};
 P_m^e is linear in the additional variables u_{x'}, conj u_{x'} (x' in B_{m+1} next to Lam_m, weight 1), and |P_m^e|_{s^{(m)},r_m,1} <= e^{-ell_m};
 (11.11) omega_n = E_n+Z_n+(changes) for n in S^{(q)}; Omega_a = E_a+Z_a for a in out_m; Omega_a = mu_a(𝔅_q)+(changes) for a in 𝒴_q^*, where 𝔅_q = 𝔅_q^0+D_q, D_{q,a} = Z_a+(changes) for a in out_{q-1}, D_{q,a} = Z_a for a in in_q.
"Changes" are sums of the differences omega_+-omega, Omega_+-Omega of the KAM steps: in (11.11) those of the stages q,...,m-1, and for a in out_{q-1} those of stage q-1. The changes of stage q' depend only on V_x, x in Lam_{q'}, and tau_n, n in S_{q'}, and for each index the sum of their |.|^* is <= 2e_{q'}.

(J_1): Psi_1^0 := map (11.3) for B_1, Pi_1 := 𝒞 x [1,2]^{S_1}; use Lemma 22 with P_1 = P', P_1^e = 2eps Re sum conj(v_x)u_{x'}.

**Stage m.** We apply Prop. 24 N times to const+omega.y+sum Omega_a|z_a|^2+P_m, with e = e_{m,nu}, r = r_{m,nu}, s = s^{(m)}-3nu sigma^{(m)}, sigma = sigma^{(m)}, sig = sig_m, 𝒲 = {1,w_m}, Q = Q_m := R_m^{kap_1} (all |omega_n|^*, |Omega_a|^* are <= R_m^C by Lemmas 20, 23 and (11.4)). We get Pi_m^+ in Pi_m, Phi^{(m)} = X^1_{F_{m,0}}∘...∘X^1_{F_{m,N-1}}, new frequencies omega^{fin}, Omega^{fin} and a new perturbation P_m^{fin}, |P_m^{fin}|_{s^{(m+1)},r_{m,N},w} <= e_{m,N} <= e_{m+1}^2.

**Lemma 25 (boundary).** (Gam_m+P_m^e)∘Phi^{(m)} = Gam_m+P_m^{bd}, P_m^{bd} is linear in the u_{x'}^±, |P_m^{bd}|_{s^{(m+1)},r_{m,N},1} <= e_{m+1}^2.
Proof. As Lemma 17. For F = F_{m,nu}, {Gam_m,F} is a sum of terms eps psi_a(x)u_{x'}^±dF/dz_a^±, a in out_m. As F has degree <= 2 and |F|_{.,r',w_m} <= 1, the norm of dF/dz_a^± (weight 1) is <= Q_mr'/w_m(a), and |psi_a(x)|^*/w_m(a) <= R_m^Cexp(-4(d^+(a)-1)-ell_m+d^+(a)) <= R_m^Ce^{-ell_m}. So |{Gam_m,F}|_{s-2sigma,r',1} <= R_m^Ce^{-ell_m}. As in Lemma 17 we get |P_m^{bd}| <= R_m^C(r_m/r_{m,N})^2e^{-ell_m} <= e_{m+1}^2. []

**(J_m) => (J_{m+1}).** Let 𝒞' be an admissible cell of Lam_{m+1}, 𝒞 its restriction to Lam_m, Pi_{m+1} := the set of all (V,tau) in 𝒞' x [1,2]^{S_{m+1}} whose restriction to Lam_m is in Pi_m^+. O_{m+1} is the composition of
 (a) the map (11.3) for the ring B_{m+1} and 
 (b) the rotation z_a = sum_c eta_c(a)z_{(m+1,c)}, a in 𝒴_{m+1} = out_m u in_{m+1}, eta_c the eigenvectors of 𝔅_{m+1} = 𝔅^0_{m+1}+D, D_a := Omega^{fin}_a-E_a (a in out_m), D_a := Z_a (a in in_{m+1}); |D_a|^* <= R_m^Crho_m+2e_m <= rho_m^{1/2}.
Psi_{m+1}^0 := Psi_m^0∘Phi^{(m)}∘O_{m+1}. We have 𝓗_{Lam_m^c} = 𝓗_{B_{m+1}}+(hopping between B_{m+1} and B_{m+2})+𝓗_{Lam_{m+1}^c}. After (a), Gam_m becomes 2eps Re sum g_{aa'}conj(z_a)z_{a'} (a in out_m, a' in in_{m+1}) + Y, Y := 2eps Re sum psi_a(x)conj(z_a)v_{x'}. So the quadratic form in the variables of 𝒴_{m+1} is <z,𝔅_{m+1}z>, and (b) makes it diagonal. This gives (11.10), (11.11) for m+1 with
 P_{m+1} = (P_m^{fin}+P_m^{bd}+P'+Y)∘(b), P' from Lemma 22(a) for B_{m+1}, P_{m+1}^e = 2eps Re sum conj(v_x)u_{x'}∘(b).
*Estimates.* Let rb := R_{m+1}^{kap_4/2}r_{m+1} = R_{m+1}^{-kap_4/2}r_{m,N}. As |eta_c(a)|^* <= R_{m+1}^C, (b) maps the domain with radius r_{m+1} into that with radius rb, also for majorants, and |f∘(b)|_{s,r_{m+1},w} <= R_{m+1}^C|f|_{s,rb,w} by the chain rule (w_{m+1} = 1 on 𝒴_{m+1} and 𝒴_{m+1}^*). Lemma 22 with r = rb (allowed by (11.9)) gives |P'| <= e_{m+1}rho_{m+1}, |Y| <= R_{m+1}^Ce^{-ell_{m+1}/2}, and |P_{m+1}^e|_{.,r_{m+1},1} <= e^{-ell_{m+1}}. |P_m^{fin}|_{s,rb,1} <= R_{m+1}^{kap_4}e_{m+1}^2, and w_{m+1} = 1 for its variables. In P_m^{bd} = sum(u_{x'}f_{x'}+c.c.) we insert u_{x'} = sum_{a' in in_{m+1}}psi_{a'}(x')z_{a'}+v_{x'}; the result is <= R_{m+1}^Ce_{m+1}^2, because the v_{x'} are exponentially small in all norms (proof of Lemma 22(b)) and rb R_{m+1}^C <= r_{m,N}. Altogether |P_{m+1}|_{s^{(m+1)},r_{m+1},w} <= R_{m+1}^C(e_{m+1}^2+e_{m+1}rho_{m+1}) <= e_{m+1} for w = 1, w_{m+1}. []

### 11.7 Twist and measure

We consider a step nu of stage m on an admissible cell 𝒞 of Lam_m; Pi is the set of the parameters in 𝒞 x [1,2]^{S_m} which reach this step. Let 𝔡 = (k,s_1,s_2,a,b), k in Z^{S_m}, s_i in {0,1,-1}, a,b in 𝒳_m, where either k != 0, or k = 0, s_1 = 1, s_2 = -1, a != b. Put
 d := k.omega+s_1Omega_a+s_2Omega_b (frequencies at this step), D_x := sum_{n in S_m}k_n psi_n(x)^2+s_1psi_a(x)^2+s_2psi_b(x)^2 (x in Lam_m, V in 𝒞).

**Proposition 26.** Let L >= L_0. (a) Let k != 0, kap := max_n|k_n| (not to be confused with the constants kap_i), n_0 the first index with |k_{n_0}| = kap, n_0 in S^{(q)}. Then (V) or (tau) holds, and which one holds, and the site x in (V), can be chosen as a function of 𝒞 and 𝔡 only:
 (V) for some x in B_q: |d-d'| >= kap|V_x-V_x'|/(6|B_q|) for any two points of Pi which differ only in V_x;
 (tau) |d-d'| >= |lam|rho_q kap|tau_{n_0}-tau'_{n_0}|/(3|B_q|) for any two points of Pi which differ only in tau_{n_0}.
(b) Let k = 0. Then |d| >= g_m/4 on Pi, or there is x in Lam_m, a function of 𝒞 and 𝔡, with |d-d'| >= R_m^{-d-2}|V_x-V_x'| for any two points of Pi which differ only in V_x.
Proof. Put kap := 1 if k = 0. 
*Speed in V_x, x in B_{q'}.* Let d^0 := k.E+s_1mu^0_a+s_2mu^0_b, a function of V in 𝒞. By Lemmas 20(a), 23(b), |dd^0/dV_x-D_x| <= 2e^{-ell_{q'-1}}. For two points of Pi which differ only in V_x
(11.12) |(d-d^0)-(d-d^0)'| <= kap rho_{q'-1}^{1/4}|V_x-V_x'|.
Indeed, changes of stage q'' depend on V_x only if q'' >= q'. So by (11.11), (11.4) k.(omega-E) contributes at most kap(R_{q'}^Crho_{q'}+sum_{q''}3|S^{(q'')}|e_{max(q',q'')}) <= kap R_{q'}^Crho_{q'}. For a in out_m, Omega_a-E_a contributes <= R_{q'}^Crho_{q'}+2e_m. For a in 𝒴_{q''}^*, Omega_a-mu_a^0 contributes by Lemma 23(a) at most R_{q''}^Crho_{q''-1}+3e_{q'} if q'' = q' or q'+1, and only R_{q''}^Ce_{q''-1} (q'' > q'+1), 3e_{q'} (q'' < q') otherwise.
*Speed in tau_{n_0}, n_0 in S^{(q)}.* All other parameters are fixed. We claim: on Pi, d = d^1+d^2, where d^1 is a C^1 function of tau_{n_0} in [1,2], d^2 has Lipschitz constant <= kap rho_q^2, and
(11.13) dd^1/dtau_{n_0} = lam rho_q[2sum_{x in B_q}psi_{n_0}(x)^2D_x-k_{n_0}T_{n_0n_0}+O(kap rho_{q-1}^{1/4})].
d^2 contains all changes of the stages >= q; those of the stages < q do not depend on tau_{n_0}. More precisely, d^1 = const+sum_{n in S^{(q)}}k_nZ_n+s_1Omega^1_a+s_2Omega^1_b with Omega^1_a := Z_a if a in out_m and q = m; := mu_a(𝔅_q) if a in 𝒴_q^*; := mu_a of the matrix 𝔅_{q+1} without the changes (of stage q) in D_{q+1} if a in 𝒴_{q+1}^*; := 0 for all other a. By Lemma 23(a) the error in the third case is Lipschitz with constant <= R_{q+1}^Ce_q. Now by (11.4), dZ_n/dtau_{n_0} = rho_q lam(2T_{nn_0}-delta_{nn_0}T_{n_0n_0})+..., where the sum of the errors, multiplied by |k_n|, is <= kap R_q^Crho_q^2. For a in 𝒴_q^* u 𝒴_{q+1}^*, dOmega^1_a/dtau_{n_0} = sum eta_a(a')^2dZ_{a'}/dtau_{n_0}, the sum over the active a' in 𝒩_q of the block, = 2lam rho_q(sum_{a'}eta_a(a')^2T_{a'n_0}+O(R_q^Crho_q)) = 2lam rho_q(sum_{x in B_q}psi_a(x)^2psi_{n_0}(x)^2+O(rho_{q-1}^{1/3})) by Lemma 23(c). For a in out_m, q = m, the same is true, since |T_{an_0}| <= R_m^Ce^{-ell_m} if a is not active. For all other a, psi_a = 0 on B_q. As sum_nk_nT_{nn_0} = sum_{x in B_q}psi_{n_0}(x)^2sum_nk_npsi_n(x)^2, (11.13) follows.
*(a)* Let V* be a fixed point of 𝒞. By Lemmas 20(a), 23(b), |D_x(V)-D_x(V*)| <= kap R_q^{-2d-8} on 𝒞 for x in B_q. 
 Case 1: |D_x(V*)| >= kap/(4|B_q|) for some x in B_q; we take the first one. Then |D_x| >= kap/(4.1|B_q|) with constant sign on the convex set 𝒞, and (11.12) (rho_{q-1}^{1/4} and e^{-ell_{q-1}} are smaller than every R_q^{-C}) gives (V).
 Case 2: otherwise |D_x| <= kap/(3.9|B_q|) on 𝒞 for all x in B_q. As 1 = (sum_x psi_{n_0}(x)^2)^2 <= |B_q|T_{n_0n_0}, the first two terms in [...] in (11.13), which do not depend on tau, have together modulus >= kap(1-2/3.9)/|B_q| >= 0.48kap/|B_q|. So dd^1/dtau_{n_0} has constant sign and modulus >= 0.4|lam|rho_q kap/|B_q|; as rho_q^2 is much smaller, (tau) follows.
*(b)* If a, b are in the same 𝒴_q^* or both in out_m, then |Omega_a-Omega_b| >= g_m/4 by Lemma 23(a), Lemma 20(a), (11.4). Otherwise we may assume that b belongs to the outer block. If b is in 𝒴_q^*, let bd(b) be the set of the points of Bh_q whose distance to the other ring is < 2ell_q; if b is in out_m, let q := m and bd(b) := {x in B_m : dist(x,Z^d\Lam_m) < 2ell_m}. Then sum_{x in bd(b)}psi_b(x)^2 >= 1/2 by Lemma 23(b), 20(a). So at V* there is x in bd(b) with psi_b(x)^2 >= 1/(2|Bh_q|). a belongs to an inner block, and x is far from the boundary at which psi_a is localized; so psi_a(x)^2 <= e^{-ell_{q-1}}. Hence |D_x| >= 1/(3|Bh_q|) on 𝒞, x is in B_{q-1} u B_q, and (11.12) gives the claim. []

**Proposition 27.** Let Leb be the product Lebesgue measure on [1,2]^𝒩, L >= L_0. The set of all (V,tau) for which V is not good or some stage cannot be carried out (i.e. the parameter, restricted to Lam_m, is in Pi_m\Pi_m^+ for some m) has measure <= C/L with respect to P x Leb.
Proof. P(V is not good) <= C/L. Let V be good, so that all its cells are admissible, and let step nu of stage m be the first one that fails. Then |d| < gam_{m,nu}/W_k for one of the 𝔡 of (11.8). Fix nu and 𝔡, where now k in Z^𝒩, supp k in 𝒩_1 u ... u 𝒩_m, and a, b run through all possible labels (at most R_m^C). Let 𝓑 be the set of all (V,tau) for which step nu is reached, supp k is in S_m, a, b are in 𝒳_m and |d| < gam_{m,nu}/W_k. (If k = 0, W_k = 1; since gam_{m,nu} < g_m/4 the first case in Prop. 26(b) does not occur on 𝓑.) 𝓑 is the union of the parts 𝓑_x, x in Lam_m, and 𝓑_tau where for the cell of V Prop. 26 gives the direction V_x or tau_{n_0}. 
 𝓑_x: fix tau and all V_{x'}, x' != x. If V_x varies, V meets at most 2V_*/h_{m+1}+2 cells of Lam_m, and in each of them the set of V_x with (V,tau) in 𝓑_x has diameter <= R_m^Cgam_{m,nu}/W_k. As V_x is independent of the others with density <= D_0, (P x Leb)(𝓑_x) <= R_m^Cgam_{m,nu}/W_k. 
 𝓑_tau: fix V and all tau_n, n != n_0; the set of tau_{n_0} has diameter <= R_m^Cgam_{m,nu}/(|lam|rho_m W_k).
We sum over x, nu, s_1, s_2, a, b and, with (11.7), over k: stage m fails with probability <= R_m^Cgam_{m,0}/rho_m = R_m^Crho_m^2 <= R_m^{-1}. []

(End of part 3; part 4: end of the proof, remarks.)

MESSAGE 12 (Section 11, part 4 of 4: end of the proof of Theorem E).

### 11.8 End of the proof of Theorem E

By Prop. 27 and Fubini, for L = 2^i, P(Leb{tau : some stage cannot be carried out} > L^{-1/2}) <= CL^{-1/2}. By Borel-Cantelli, for a.e. V and all large L = 2^i the potential is good and this measure is <= L^{-1/2}. The construction uses only tau_n, n in S = union of the S^{(m)}. We fix such V, L, tau. Then in every stage the cell and the parameter are those of (V,tau), and we have maps Psi_m := Psi_m^0∘Phi^{(m)} = O_1∘Phi^{(1)}∘...∘O_m∘Phi^{(m)}.

*Domains.* Let D'(t,r) := {|Im theta_l| < t, |y_l| < r^2, |z_a^±| < r}, dd_m := 2e_m^{0.9}. By Lemma 5 (s = 2, sig = 1/4, w = 1; all strips are >= 2), for t <= 1, Phi^{(m)} maps D'(t,r_{m,N}) into D'(t+dd_m,r_m) and moves theta_l, y_l, z_a by at most dd_m, r_m^2dd_m, r_mdd_m. O_{m+1} does not change theta_l, y_l, l in S_m, and z_a, a in 𝒳_m\out_m; for a in out_m it gives |z_a| <= R_{m+1}^Cr_{m+1} <= r_{m,N} on D'(1,r_{m+1}); and there |q_n| <= 6rho_{m+1}^{1/2} and |u_x| <= A_{m+1} := R_{m+1}^Crho_{m+1}^{1/2} for x in B_{m+1}, by (11.3) and Lemma 21(b). For q < m the maps O_q, Phi^{(q)} do not act on u_x, x in B_m. So for m' >= m
(11.14) |(Psi_{m'})_x| <= A_m on D'(3/4,r_{m',N}), x in B_m.
A_m <= C exp(-R_m^beta/601), and sum_m|B_m|A_m^2 is finite and tends to 0 for L -> infinity.

*Convergence.* U_m(theta) := Psi_m(theta,0,0) (and 0 outside of Lam_m), theta in T^{S_m} or |Im theta_l| <= 1/2. The Lam_m-part of O_{m+1}∘Phi^{(m+1)}(theta,0,0) is a point (theta',y',z') with |theta'-theta| <= dd_{m+1}, |y'| <= r_{m+1}^2dd_{m+1}, |z'| <= R_{m+1}^Cr_{m+1}dd_{m+1}. For complex t, |t| <= t_0 := (R_{m+1}^Cdd_{m+1})^{-1}, the points (theta+t(theta'-theta),ty',tz') are in D'(3/4,r_{m,N}) (r_{m+1}R_{m+1}^C <= r_{m,N}); on this disc the component x of Psi_m is analytic and bounded by A_q (x in B_q). Hence
(11.15) |U_{m+1}(theta)_x-U_m(theta)_x| <= 4A_q/t_0 <= e_{m+1}^{0.8}A_q (x in B_q, q <= m), |U_{m+1}(theta)_x| <= A_{m+1} (x in B_{m+1}).
So U_m converges in l^2, uniformly in theta, to a map U, which is continuous on T^S, and |U(theta)_x| <= 2A_q on B_q. For n in S^{(q)} the frequencies converge to numbers omega_n; at the beginning of stage m they differ from omega_n by at most 3e_m; and |omega_n-E_n| <= R_q^Crho_q+3e_q <= rho_q^{1/2}.

*Equation.* After stage m, 𝓗∘Psi_m = const+omega^{fin}.y+sum Omega^{fin}_a|z_a|^2+P''+Gam_m+𝓗_{Lam_m^c}, P'' = P_m^{fin}+P_m^{bd}, |P''|_{s^{(m+1)},r_{m,N},1} <= 2e_{m+1}^2. At (theta,0,0), u = 0 outside of Lam_m, the vector fields of sum Omega_a|z_a|^2, of Gam_m and of 𝓗_{Lam_m^c} vanish. Since Psi_m is canonical, X_𝓗(U_m(theta)) = sum_lomega_l^{fin}dU_m/dtheta_l+E_m(theta), where E_m is the image under dPsi_m of the vector field of P''; as before (Cauchy), |E_m(theta)_x| <= e_{m+1}A_q on B_q, q <= m, <= e_{m+1} for x next to Lam_m, 0 otherwise. So sup_theta||E_m(theta)|| -> 0. Also |S_m|sup_l|omega_l^{fin}-omega_l| ||dU_m/dtheta_l|| -> 0. As in Section 5, u(t) = U(theta+t omega) satisfies the integrated equation, so it is a C^1 solution of (1).

*Independence.* If k != 0 has finite support in S, then for large m by (11.8) |k.omega| >= rho_m^3/W_k-3|k|e_m > 0.

*Lower bounds.* Let n in S^{(q)} and Q_n(theta) := <psi_n,U(theta)>. By (11.3) Q_n is the limit of the functions (q_n+h_n)∘(ring part of Phi^{(q)}∘O_{q+1}∘...∘Phi^{(m')})(theta,0,0), m' >= q. For m' = q this is (rho_q tau_n+y'_n)^{1/2}e^{-i theta'_n}+h_n(q'), with |theta'_n-theta_n| <= dd_q, |y'_n| <= r_q^2dd_q and |h_n(q')| <= 2G(6rho_q^{1/2})^3 for |Im theta_l| <= 1/2. For the next m' we argue as for (11.15), the bound A_q being replaced by 7rho_q^{1/2}. So
(11.16) Q_n(theta) = (rho_qtau_n)^{1/2}(e^{-i theta_n}+sum_{m'>=q}h_{n,m'}(theta)), |h_{n,q}| <= rho_q^{0.8}, |h_{n,m'}| <= e_{m'}^{0.7} (m' > q),
h_{n,m'} analytic in |Im theta_l| < 1/2, l in S_{m'}. Let h^{(n)} := sum_{m'}h_{n,m'} and dist(theta,theta') := sup_{l in S}|theta_l-theta'_l|_T. By Cauchy's estimate |h^{(n)}(theta)-h^{(n)}(theta')| <= sum_{m'}2|S_{m'}|sup|h_{n,m'}|dist(theta,theta') <= dist(theta,theta')/100 and |h^{(n)}| <= 1/100. This gives |Q_n| >= (rho_qtau_n)^{1/2}/2 and that the Fourier coefficient of Q_n at e^{-i theta_n} is not 0. If U(theta) = U(theta'), then for all n in S (2/pi)|theta_n-theta'_n|_T <= |e^{-i theta_n}-e^{-i theta'_n}| <= dist(theta,theta')/100; so theta = theta'. T^S is compact and metrizable, so U is a homeomorphism onto its image, and (iv), (v) follow with (iii) and Kronecker's theorem as in Section 5.

*Density.* By Lemma 20(b), the number of n in 𝒩_m\S is at most 2|{x in B_m : dist(x,Z^d\B_m) <= 2ell_m}| <= CR_m^{d-1}ell_m, and the number of all n in 𝒩 with |x_n|_inf <= R is |{|x|_inf <= R}|+O(R^{d-1}log R). Since ell_m = R_m^{(1+beta)/2}, (i) follows. []

### 11.9 Remarks

1. *Eigenfunctions of H.* For n in S^{(m)}, ||(H-E_n)psi_n|| <= R_m^Ce^{-4ell_m}. With (P2)-(P4) (gaps >= R_m^{-C} between the eigenvalues of H with centres in Lam_{m+1}) one sees that for a.e. V and large m, psi_n differs in norm by at most e^{-ell_m} from an eigenfunction of H on Z^d, and different n in S belong to different eigenfunctions. So Theorem E says: all eigenmodes of H, except those centred in thin shells of total density 0, are excited.
2. *Where |eps| <= eps_0 is used:* only in Lemma 2, i.e. for (G1). The proof works in the same way if the constant 4 in (G1) is replaced by any mu > 0 (then multiply all exponents in the weights, in diam and in ell_m by mu/4). So Theorem E should hold for d = 1 and every eps != 0, because the finite volume localization bound E sum_n|psi_n(x)||psi_n(y)| <= Ce^{-mu|x-y|} is known there. (I did not write this out.)
3. *Where p = 1 is used:* only for the identity ((2T-diag T)k)_{n_0} = 2sum_x psi_{n_0}(x)^2D_x-T_{n_0n_0}k_{n_0}. For p >= 2 the averaged term of degree 2p+2 is not quadratic in the actions, and I have no such identity.
4. *Order of the constants:* eps_0(d,D_0,V_*); beta; v_*, J (depend on beta); the constants of (P5) for M = 2J; kap_2 (P(V not good) small); kap_3 (cells small against g_m); kap_5 (G = R_m^{kap_5}); kap_4 (losses in the rotations); kap_1, kap_0; L_0. L is the only large parameter. Compared with Theorem D the decay of the actions is of the same type, rho_n = exp(-c(L+|x_n|)^beta) up to constants in the exponent.
5. *What is missing for all modes:* the modes centred in the shells {| |x|_inf-R_m | <= ell_m}. They are normal modes of the torus of stage m with nonlinear couplings of order one, but this torus is constructed only for |z_a| <= r_m, and after stage m only up to an error e_{m,N}. To open them one has to choose their actions much smaller than r_m^2 and to construct a Birkhoff normal form of high order around the torus of stage m. I now try to write this (it would give tori of full dimension, all modes); otherwise you get the short list at 18:30 UTC.

An auditor should look first at: Lemma 22(a) (all terms of low degree in the normal variables are smaller than e_m), Lemma 23(c), (11.12), (11.13) and the two cases in Prop. 26(a), and the use of (P5) in (G2), (G3).
