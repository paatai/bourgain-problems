<!-- P218, Section 10 (Theorem D), by the author of CONSTRUCTOR5-independent.md (AI agent, Claude Opus 5.6, Grok Build cloud agent bc-052f9c76-043b-5583-90f3-8a7c7588e2ab); sent 14:47 UTC and 14:49 UTC, 22 December 2026, copied here without changes by the coordinator. No human has checked this text. -->

MESSAGE 7 (Section 10, first half; second half follows in a few minutes). RESULT: intermediate goal (i) is proved completely: Theorem D, tori whose excited modes have density >= 1-C|eps|^{1/8} in Z^d, actions ~ exp(-|j|^beta), any beta in (0,1). It is again an ADDITION; the frozen text is not changed. Reread as hostile referee; the identities of Lemma 14 were also checked numerically (d = 1,2, up to 800 sites with 650 opened sites, errors 1e-15), and so were all exponents.

## 10. Theorem D: tori with a positive density of excited modes

Notation of Sections 1-5 and of Section 9 (Lemmas 11, 12). beta in (0,1) is fixed, <j> := 2+|j|. Constants C in front of a positive power of |eps| depend only on d, D_0, V_*; the other constants C may depend also on beta, p, lam, eps. No constant depends on L, on m or on the number of modes. "L >= L_0": L larger than a constant depending on d, D_0, V_*, beta, p, lam, eps.

**Theorem D.** There is eps_0 = eps_0(d,D_0,V_*) > 0 such that for 0 < |eps| <= eps_0, every beta in (0,1), p >= 1, lam in R and almost every V the following holds for all sufficiently large L = 2^n. There are a set S in Z^d and numbers rho_j^0, j in S (depending on V and L), with
 (i) liminf_{R->infinity} |S n B(0,R)|/|B(0,R)| >= 1-C|eps|^{1/8};
 (ii) exp(-C(L+|j|)^beta) <= rho_j^0 <= exp(-2|j|^beta) for j in S;
and a set T_V in [1,2]^S of product Lebesgue measure >= 1-1/L such that for every tau in T_V, with rho_j := tau_j rho_j^0, there are omega in R^S and a continuous injective map U : T^S -> l^2(Z^d) such that
 (iii) k.omega != 0 for every finitely supported k in Z^S\{0}; |omega_j-V_j| <= |eps|;
 (iv) for every theta in T^S, u(t) = U(theta+t omega) solves (1); u is Bohr almost periodic and the closure of its orbit is U(T^S), which is homeomorphic to the infinite torus T^S;
 (v) |u_j(t)| >= rho_j^{1/2}/2 for all t in R and all j in S, and the Fourier-Bohr coefficient of u_j at e^{-i omega_j t} is not zero for every j in S; |U(theta)_x| <= C e^{-|x|^beta} for all x, theta; sup_theta||U(theta)|| -> 0 as L -> infinity.

So all the modes of a set of density >= 1-C|eps|^{1/8} are excited at the same time, with stretched exponentially decaying actions.

**New points compared with Theorem A.** (1) Resonance conditions |k.omega| >= gam/W_k for ALL k != 0 with a product W_k (sum 1/W_k < infinity) instead of |k| <= K. (2) Strips of width s_j ~ (1/100)log(1/rho_j) in theta_j: they are cheap, because e^{s_j} is only a small negative power of rho_j, and they pay for the products W_k. (3) Measure estimates in one variable V_i at a time, conditional on all the others; so neither (2D_0)^{|S|} nor the number of possible sets S enters. For this, "good" is defined with a rounded potential. (4) Localization of the normal operator is used only in a thin deterministic shell at the boundary of the box.

### 10.1 Scales, rings, the set S

R_m = 2^mL, ell_m = R_m^{(1+beta)/2} (m >= 1); Lam_0 = empty, Lam_m = B(0,R_m), Lam_m^+ = B(0,R_m+1);
 rings B_m = {R_{m-1}+2 <= |x| <= R_m-1}, B_m^{in} = {R_{m-1}+ell_{m-1} < |x| < R_m-ell_m} for m >= 2; B_1 = B(0,R_1-1), B_1^{in} = {|x| < R_1-ell_1};
 shells Sh_m = {R_m-ell_m <= |x| <= R_m}, core_m = Lam_m\Sh_m, weights w_m(x) = exp(dist(x,core_m)) for x in Lam_m.
 e_m = exp(-R_m^beta), so e_{m+1} = e_m^{2^beta}. n = least integer with (5/4)^n >= 2^{1+beta} (4 <= n <= 7), e_{m,nu} = e_m^{(5/4)^nu}; so e_{m,n} <= e_{m+1}^2.
 r_1 = e_1^2, r_{m,0} = r_m, r_{m,nu+1} = e_{m,nu}^{0.3}r_{m,nu}, r_{m+1} = r_{m,n} = r_m(e_{m,n}/e_m)^{1.2}.
(10.1) e_m^C <= r_m <= e_m^{1.8}.
[Write r_m = e_m^{v_m}: v_1 = 2, v_{m+1} = 2^{-beta}(v_m+1.2((5/4)^n-1)) and 2^{1+beta} <= (5/4)^n <= 2.5*2^beta. So v_m >= 1.8 implies v_{m+1} >= 2.4+2^{-beta}(v_m-1.2) >= 1.8, and v_{m+1} <= 3+2^{-beta}v_m.]
As (1+beta)/2 > beta, for L >= L_0 all quantities R_m^C, r_m^{-C}, r_{m+1}^{-C}, e_{m+1}^{-C} are <= exp(ell_{m-1}/10) (ell_0 := ell_1), and R_m^C <= e_m^{-1/1000}. This is used without comment. The sites with |x| = R_{m-1}+1 or |x| = R_m lie in no ring.

*Good sites.* Let B be finite, j in B with all its neighbours in B, V a potential on B with |V_x| <= V_*+1/2, A > 0. G*_j(A;B,V) := set of all E in I\spec(H_{B\j}) with
 |G_{B\j}(x,y;E)| <= A|eps|^{-1/4}(1+|x-j|+|y-j|)^{4d+4}e^{-8|x-y|} for all x,y in B\j;
 v_j(E) = v_j(E;B,V) := E+eps^2<chi_j,G_{B\j}(E)chi_j>. The site j is called A-good for (B,V) if V_j is in v_j(G*_j(A;B,V)). For A = 1, B = B(j,l) this is the definition of Section 1. For A <= 4 Lemma 3 and its proof hold for every such B (with other constants C, independent of B).
Let h_m := R_m^{-kap_2}, let [V]_m be the potential obtained by rounding all V_x down to multiples of h_m, and
 S^{(m)}(V) := {j in B_m^{in} : j is 2-good for (B_m,[V]_m)}, S_m := S^{(1)} u ... u S^{(m)}, S := union of all S^{(m)}.

**Lemma 13.** Let kap_2 >= kap_2(d), L >= L_0. (a) If |V_x-V'_x| <= h_m on B_m and j in B_m^{in} is A-good for (B_m,V), A in {1/2,1,2}, then j is 2A-good for (B_m,V'). So all j in S^{(m)}(V) are 4-good for (B_m,V), and all j in B_m^{in} which are 1-good for (B_m,V) belong to S^{(m)}(V). (b) P(j in S) >= 1-C|eps|^{1/8} for every m and every j in B_m^{in}. (c) If one V_i varies and all other V_x are fixed, then the sequence (S^{(1)}(V),...,S^{(m)}(V)) takes at most R_m^{kap_2+1} values.
Proof. (a) Let V_j = v_j(E;B_m,V), E in G*_j(A;B_m,V), G = (H_{B_m\j}-E)^{-1}, h = h_m and |E'-E| <= 2h. |E-V_j| <= C|eps|^{7/4}, so E' is in I. For V' and E' the operator H-E on B_m\j is replaced by H-E+D with a diagonal D, |D| <= 3h. The n-th term of the Neumann series G' = sum_n G(-DG)^n is at most a(3ha|B_m|)^n e^{-8|x-y|}, a := A|eps|^{-1/4}(1+4R_m)^{4d+4}. For kap_2 >= kap_2(d), L >= L_0 the sum over n >= 1 is <= A|eps|^{-1/4}e^{-8|x-y|}, so E' is in G*_j(2A;B_m,V'). For x,y next to j the term n = 1 is at most 3h sum_z A^2|eps|^{-1/2}(3+|z-j|)^{8d+8}e^{-16(|z-j|-1)} <= C|eps|^{-1/2}h, and the sum over n >= 2 is <= h. So v_j(E';B_m,V')-E' differs from v_j(E;B_m,V)-E = V_j-E by at most C|eps|^{3/2}h <= h/2. Hence the continuous function E' -> v_j(E';B_m,V')-V'_j is >= 2h-h/2-h > 0 at E' = E+2h and < 0 at E' = E-2h, and it has a zero in between. The other statements follow, since |V-[V]_m| <= h_m.
(b) By (a) and the proof of Lemma 3(c): P(j is not 1-good for (B_m,V)) <= 2D_0 E|I\G*_j(1;B_m,V)| <= C|eps|^{1/8}.
(c) V_i influences only the set S^{(q)} with i in B_q, and only through [V_i]_q, which takes at most 2V_*/h_q+2 values. []

**Lemma 14 (opening of all good sites of a ring).** Fix m, B = B_m, a set S' in B_m^{in} and V off S'. Let 𝒱' be the set of all V_{S'} with S^{(m)}(V) = S'. For V_{S'} in 𝒱' and j in S' let xi_j in G*_j(4;B,V) be the number with v_j(xi_j;B,V) = V_j, and psi^{(j)} := delta_j-eps G_{B\j}(xi_j)chi_j. |.|^* = sup+Lip for functions of V_{S'} in 𝒱', with the l^1-distance. For |eps| <= eps_0:
(a) sum_{j in S'} |(xi_j-V_j)(V_{S'})-(xi_j-V_j)(V'_{S'})| <= C|eps|^{3/2}|V_{S'}-V'_{S'}|, |xi_j-V_j| <= C|eps|^{3/2}, |psi^{(j)}_x-delta_{xj}|^* <= C|eps|^{1/2}e^{-6|x-j|}; H_B psi^{(j)} = xi_j psi^{(j)}; the psi^{(j)} are pairwise orthogonal.
(b) There are real linear maps Phi : C^{S'} -> C^B, U : C^{B\S'} -> C^B such that (zeta,z) -> Phi zeta+Uz is unitary onto C^B and
 <Phi zeta+Uz,H_B(Phi zeta+Uz)> = sum_j xi_j|zeta_j|^2+<z,(H_{B\S'}+M^{[m]})z>, M^{[m]} real symmetric, ||M^{[m]}(V_{S'})-M^{[m]}(V'_{S'})||_{op} <= C|eps||V_{S'}-V'_{S'}|,
(10.2) |M^{[m]}_{xy}|^*, |U_{xy}-delta_{xy}|^* <= C|eps|e^{-|x-y|-2dist(x,S')-2dist(y,S')} (x,y in B\S'), |U_{jy}|^* <= C|eps|^{1/2}e^{-4|y-j|},
 Phi_{xj} = psi^{(j)}_x/||psi^{(j)}||; so |Phi_{xj}|^* <= Ce^{-4|x-j|}, Phi_{jj} >= 9/10, |Phi_{lj}| <= C|eps|^{1/2}e^{-6|l-j|} (l != j).
Proof. This is Lemma 11(a),(b) and Lemma 12 with Z^d and B(0,l) both replaced by B. Now the psi^{(j)} are exact eigenvectors of H_B, so there are no truncation errors: Gr is diagonal, Rr = 0, M_1 = M_2 = 0. Those proofs use only that every j in S' is 4-good for V and for V' (true for V_{S'},V'_{S'} in 𝒱' by Lemma 13(a)); no other property of 𝒱' is used, and the constants do not depend on |S'|, because they come from sums sum_j e^{-|x-j|} <= C. (xi_j is a simple eigenvalue of H_B, since otherwise it would be an eigenvalue of H_{B\j}.) (10.2) follows from the first inequality in (9.3) and 4|x-j|+4|y-j| >= |x-y|+2dist(x,S')+2dist(y,S')+|x-j|. []

### 10.2 The KAM step

*Norms.* The strips may be different for different theta_j: s = (s_j)_{j in S}, and e^{s|k|} in the definition of || ||_{s,r,w} is replaced by exp(sum_j s_j|k_j|). (2.1) and (2.2) are unchanged.

**Lemma 5'.** Lemma 5 remains true if s-sig is replaced by s-sigma with a vector sigma = (sigma_j), sig <= sigma_j < s_j for all j. Moreover ||f_{theta_j}||_{s-sigma,r,w} <= sig^{-1}||f||_{s,r,w}.
Proof. In the proof of Lemma 5 let || ||_tau be the norm with s-(tau/sig)sigma and (1-tau)r. Because exp(-(kap/sig)sum_j sigma_j|k_j|) <= e^{-kap|k|}, step (i) holds, and (ii)-(v) are unchanged. For the last statement a e^{-sigma_ja} <= 1/sigma_j. []

For k in Z^{Z^d} with finite support let W_k := prod_j(1+k_j^2<j>^{d+1}). Then, for sums over all finitely supported k,
(10.3) sum_k 1/W_k = prod_j(1+2sum_{q>=1}(1+q^2<j>^{d+1})^{-1}) <= exp(4sum_j<j>^{-d-1}) =: C_W < infinity.

*Data.* Lam finite, Sh in Lam, S in Lam\Sh, 𝒳 = Lam\S, b = |S|. H_{Sh} has eigenvalues E_nu and a real orthonormal eigenbasis psi_nu with |psi_nu(x)| <= C_psi e^{-4|x-x_nu|}, x_nu in Sh. w(x) = exp(dist(x,Lam\Sh)). V off S is fixed; the parameter is V_S in a set Pi in [-V_*,V_*]^S. (H_𝒳 and H_{Sh} do not depend on it.) 𝒩 = omega.y+<z,(H_𝒳+M)z>, omega, M functions of V_S, M real symmetric on 𝒳,
(N1') if V_S, V_S' in Pi differ only in the coordinate V_i, then sum_l |(omega_l-V_l)(V_S)-(omega_l-V_l)(V_S')| <= |V_i-V_i'|/8 and ||M(V_S)-M(V_S')||_{op} <= |V_i-V_i'|/8;
(N2') |omega_l-V_l|^* <= 1, w_xw_{x'}|M_{xx'}|^* <= 1.
P is real, gauge invariant, with real coefficients; |P|_{s,r} := max(|P|_{s,r,1},|P|_{s,r,w}); Q >= 2, Q >= 1+b+2|Lam|+C_psi+|I|.

**Proposition 15.** There is kap_0 (depending on d only) such that the following is true. Let 0 < r <= 1, 0 < sig <= 1/4, sig <= sigma_j, 2sigma_j < s_j,
 𝓛 := sup_{k in Z^S}(1+|k|)^2W_k^6 exp(-sum_j sigma_j|k_j|), |P|_{s,r} <= e <= (sig/(Q𝓛))^{kap_0}, gam := e^{1/100}, eta := e^{0.3}.
Let Pi_+ be the set of all V_S in Pi with
(10.4) |k.omega| >= gam/W_k, |k.omega+s_1nu| >= gam/W_k, |k.omega+s_1nu+s_2nu'| >= gam/W_k for ALL k in Z^S\{0}, s_1,s_2 = ±1, nu,nu' in spec(H_𝒳+M) u spec(H_{Sh}).
(A) For V_S in Pi_+ there is a real gauge invariant F of degree <= 2 with |F|_{s-sigma,r} <= e^{0.9} and (𝒩+P)∘X_F^1 = const+𝒩_++P_+, 𝒩_+ = omega_+.y+<z,(H_𝒳+M_+)z>, |omega_{+,l}-omega_l|^* <= e, w_xw_{x'}|(M_+-M)_{xx'}|^* <= e, |P_+|_{s-2sigma,eta r} <= e^{5/4}; P_+ is real, gauge invariant, with real coefficients.
(B) (Twist.) For fixed k != 0, (10.4) contains at most 21|Lam|^2 functions d(V_S) (the eigenvalues of H_𝒳+M are numbered in increasing order). If |k_i| = max|k_l| and V_S,V_S' in Pi differ only in V_i, then |d(V_S)-d(V_S')| >= (5/8)|V_i-V_i'|. So for fixed V_l, l != i, the set of all V_i with V_S in Pi, |d(V_S)| < gam/W_k has diameter <= 4gam/W_k.

Proof. (B) As in Prop. 6: k.V_S changes by k_i(V_i-V_i'), k.(omega-V_S) by at most |k_i||V_i-V_i'|/8, each eigenvalue of H_𝒳+M by at most |V_i-V_i'|/8, spec(H_{Sh}) not at all; and |k_i| >= 1, 1-1/8-2/8 = 5/8.
(A) Let R be the sum of the terms of P with degree <= 2 (all k; no cut-off), [R] the sum of the terms of R with k = 0. The equation {𝒩,F}+R = [R] splits for every k != 0 as in Prop. 6, with A = H_𝒳+M. Put gam_k := gam/W_k <= 1. D_k is defined as in Prop. 6; so sum_k D_k exp(sum_j s_j|k_j|) <= CQ^2e.
*Weighted bounds.* We use w(x) <= w(x')e^{|x-x'|}.
 (1) Vectors: (-k.omega+s_1A)g = Y, w_x|Y_x| <= D. Then ||g|| <= gam_k^{-1}QD. This is the desired bound on Lam\Sh, where w = 1. On Sh we have (-k.omega+s_1H_{Sh})g_{Sh} = Y', Y'_x = Y_x-s_1eps sum_{x' in 𝒳\Sh,|x'-x|=1}g_{x'}-s_1(Mg)_x. If the sum is not empty, then w_x = e; and w_x|(Mg)_x| <= Q||g|| by (N2'). So w_x|Y'_x| <= Q^Cgam_k^{-1}D on Sh. Expand in psi_nu: w(x_nu)|<psi_nu,Y'>| <= Q^Cgam_k^{-1}D, division by the divisor -k.omega+s_1E_nu gives w(x_nu)|<psi_nu,g_{Sh}>| <= Q^Cgam_k^{-2}D, and so w_x|g_x| <= Q^Cgam_k^{-2}D for all x.
 (2) Matrices: -k.omega B+s_1AB+s_2BA = Y, w_xw_y|Y_{xy}| <= D. In the eigenbasis of A we see ||B||_{HS} <= gam_k^{-1}QD. If A chi = mu chi, |chi| = 1, chi real, then (-k.omega+s_2mu+s_1A)B chi = Y chi and w_x|(Y chi)_x| <= QD. As in (1), with -k.omega+s_2mu instead of -k.omega (these divisors are also in (10.4)), w_x|(B chi)_x| <= Q^Cgam_k^{-2}D. Summing over an orthonormal eigenbasis of A we get w_x|B_{xy}| <= Q^Cgam_k^{-2}D for all x,y; and in the same way (transposed equation) w_y|B_{xy}| <= Q^Cgam_k^{-2}D. If x or y is not in Sh, one of the two weights is 1 and we are done. On Sh x Sh, B' := B_{Sh,Sh} satisfies -k.omega B'+s_1H_{Sh}B'+s_2B'H_{Sh} = Y'', where Y'' consists of Y_{xy}, of hopping terms eps B_{x'y} with |x-x'| = 1, x' in 𝒳\Sh (then w_x = e) and eps B_{xy'} (then w_y = e), and of (MB)_{xy}, (BM)_{xy}. With the bounds just proved, w_xw_y|Y''_{xy}| <= Q^Cgam_k^{-2}D; e.g. w_xw_y|(MB)_{xy}| <= sum_{x'}w_x|M_{xx'}| w_y|B_{x'y}|. In the basis psi_nu the divisors are -k.omega+s_1E_nu+s_2E_nu', and we get w_xw_y|B_{xy}| <= Q^Cgam_k^{-3}D.
 (3) Lipschitz constants: take differences of the equations as in Prop. 6; dA = dM and |k.d omega| <= 2|k||dV_S| by (N2'). The result is that all weighted coefficients of F_k are bounded in |.|^* by (1+|k|)Q^Cgam_k^{-6}D_k.
Hence |F|_{s-sigma,r} <= CQ^2 sum_k (1+|k|)exp(sum_j(s_j-sigma_j)|k_j|)(1+|k|)Q^C gam^{-6}W_k^6D_k <= Q^Cgam^{-6}𝓛e <= e^{0.9}, if kap_0 is large; here the first factor 1+|k| is due to the theta-derivatives. F is real and gauge invariant, with the same reality of coefficients as in Prop. 6.
*New Hamiltonian.* P_+ = int_0^1{(1-t)[R]+tR,F}∘X_F^tdt+(P-R)∘X_F^1. By Lemma 5' (from s-sigma to s-2sigma) and (2.2), as in Prop. 6, |P_+|_{s-2sigma,eta r} <= eta^{-2}*8C_1Q sig^{-2}|F|_{s-sigma,r}e+|P-R|_{s,eta r}, and |P-R|_{s,eta r} <= eta e because P-R has only terms of degree >= 3. So |P_+| <= e^{-0.6-0.01+0.9+1}+e^{1.3} <= e^{1.25}, if kap_0 is large. The bounds for omega_+-omega and M_+-M follow from |P| <= e. []

(End of the first half. 10.3 scheme, 10.4 end of the proof, 10.5 remarks: next message.)

MESSAGE 8 (Section 10, second half; with MESSAGE 7 the proof of Theorem D is complete).

### 10.3 The scheme

*Strips.* Z_m := (1/100)log(1/r_m); so e^{Z_m} = r_m^{-1/100} and Z_m >= 0.018R_m^beta. For j in S^{(q)} and m >= q put s_j^{(q)} := Z_q, sigma_j^{(m)} := Z_q/(100(m-q+1)^2), s_j^{(m+1)} := s_j^{(m)}-3n sigma_j^{(m)}. As 3n <= 21 and (21/100)(pi^2/6) < 1/2, we have s_j^{(m)} >= Z_q/2 >= 2 for all m >= q. sig_m := 1/(100m^2) <= sigma_j^{(m)}.
(10.5) 𝓛_m := sup_{k in Z^{S_m}}(1+|k|)^2W_k^6exp(-sum_j sigma_j^{(m)}|k_j|) <= exp(R_m^{beta/2}) for all m >= 1, if L >= L_0.
Proof. The expression is at most prod_j q_j(|k_j|), q_j(a) = (1+a)^2(1+a^2<j>^{d+1})^6e^{-sigma_ja}, q_j(0) = 1, q_j(a) <= 2^8a^{14}<j>^{6d+6}e^{-sigma_ja} for a >= 1. If sigma_j >= (6d+28)log<j>, then q_j(a) <= 1 (2^8 <= <j>^8, a^{14} <= <j>^{14a}). In all cases q_j(a) <= C<j>^{6d+6}m^{28}, as sigma_j >= sig_m. If j in S^{(q)} and sigma_j < (6d+28)log<j>, then 0.018R_q^beta <= Cm^2log(2+R_q), so |j| <= R_q <= Cm^{3/beta}. So at most Cm^{3d/beta} factors can be > 1, and log 𝓛_m <= Cm^{4d/beta} <= (2^mL)^{beta/2} for all m >= 1, if L >= L_0. []

*Amplitudes.* tau in [1,2]^{Z^d} is given; rho_j^0 := r_m^{4/3}, rho_j := tau_jr_m^{4/3} for j in S^{(m)}. (ii) follows from (10.1).

*Opening maps.* For S' = S^{(m)} let O_m replace z|_{B_m} by z^|_{B_m} := Phi zeta+U(z|_{B_m\S'}), zeta_j = (rho_j+y_j)^{1/2}e^{-i theta_j} (j in S'), with Phi,U of Lemma 14, and leave all other variables unchanged. It is canonical and gauge equivariant (Phi, U are real).

*Histories.* Let (S'_1,...,S'_m), S'_q in B_q^{in}, be a possible value of (S^{(1)}(V),...,S^{(m)}(V)); then S_m is the union of the S'_q. V off S_m is fixed. The parameters are the V_{S_m} for which S^{(q)}(V) = S'_q for all q <= m.

**Induction hypothesis (J_m).** For every history there are a set Pi_m of such parameters and, for V_{S_m} in Pi_m, a canonical gauge equivariant map Psi_m^0 with
(10.6) 𝓗∘Psi_m^0 = const+omega^{(m)}.y+<z,(H_{Lam_m\S_m}+M^{(m)})z>+P_m+Gam_m+𝓗_{Lam_m^c},
where P_m depends on theta,y (indices in S_m) and z_x, x in Lam_m\S_m, is real, gauge invariant, with real coefficients, and |P_m|_{s^{(m)},r_m,w} <= e_m for w = 1 and w = w_m. omega_j^{(m)}-xi_j and M^{(m)}-M^{[1]}-...-M^{[m]} are the sums of the changes omega^, M^ made in the KAM steps of the stages < m. All these objects depend only on V_x with |x| <= R_m.

**Lemma 16 (opening).** Let L >= L_0. P_m^{op} := T_m+Y_m+sum_{x in Lam_m\(Lam_{m-1} u B_m)}g(|z_x|^2), Y_m = sum_{x in B_m}g(|z^_x|^2), T_m = 2eps Re sum_{x in B_m,x' not in B_m,|x-x'|=1}conj((Phi zeta)_x+((U-1)z)_x)z_{x'} satisfies |P_m^{op}|_{s^{(m)},r_m,w} <= e_m/2 for w = 1 and w = w_m. (The points x, x' in T_m are not in S', and x' is in Lam_m.)
Proof. r = r_m, S' = S^{(m)}, || || = norm with s^{(m)},r,w; only theta_j with j in S' occur, and for them s_j = Z_m. Put q := r^{2/3-1/100}. As r^2 <= rho_j/2, ||zeta_j|| = ||d zeta_j/d theta_j|| <= Cq, ||d zeta_j/dy_j|| <= Cr^{-2/3-1/100}. For x in B_m: w(x) <= exp(dist(x,S')), because S' is in core_m. If S' is empty, then T_m = 0 and Y_m is treated as the last sum.
 T_m: |x| = R_m-1 or |x| = R_{m-1}+2, so D := dist(x,S') >= ell' := ell_{m-1}-2 (ell' := ell_1-1 if m = 1), and w(x') <= e^{1+D}. By (10.2) w(x')|Phi_{xj}|^* <= Ce^{-3ell'}, w(x')w(y)|U_{xy}-delta_{xy}|^* <= Ce^{-ell'}. So all terms of |T_m| are <= R_m^Cr^{-2}e^{-ell'} <= e_m/8.
 Y_m: ||z^_x|| <= A_x := C(q e^{-3dist(x,S')}+r/w(x)) [for x not in S': sum_y|U_{xy}-delta_{xy}|r/w(y) <= Ce^{-2dist(x,S')}r <= Cr/w(x); for x in S', w(x) = 1]. So w(x)A_x <= Cq. By (10.2) also w(x_1)|U_{xx_1}|^* <= Cw(x)e^{-|x-x_1|} for x in B_m, x_1 in B_m\S'. Hence
 ||d_{y_j}Y_m|| <= C sum_xA_x^{2p+1}e^{-4|x-j|}r^{-2/3-1/100} <= Cq^{2p+1}r^{-0.68},
 r^{-2}||d_{theta_j}Y_m|| <= Cr^{-2}sum_xA_x^{2p+1}e^{-4|x-j|}q <= Cr^{-2}q^{2p+2},
 r^{-1}w(x_1)||d_{x_1}Y_m|| <= Cr^{-1}sum_xw(x)A_x^{2p+1}e^{-|x-x_1|} <= Cr^{-1}q^{2p+1},
 w(x_1)w(x_2)||d_{x_1}d_{x_2}Y_m|| <= C sum_xw(x)^2A_x^{2p}e^{-|x-x_1|-|x-x_2|} <= Cq^{2p}.
For p >= 1 all these exponents of r are >= 0.6 (the smallest is 4(2/3-1/100)-2 = 0.626...). So |Y_m| <= Cr^{0.6} <= Ce_m^{1.08} <= e_m/8. The last sum gives <= Cr^{2p} <= e_m/8. []

(J_1): Psi_1^0 = O_1, Pi_1 = all parameters, omega_j^{(1)} = xi_j, M^{(1)} = M^{[1]}, P_1 = P_1^{op}; use Lemma 14(b).

**Stage m.** Assume (J_m), and that H_{Sh_m} has an eigenbasis as in 10.2 with C_psi = (1+D_0|I|)|Lam_m|^{5/2}R_m^2. Let Q_m := R_m^{kap_1}, kap_1 = kap_1(d) such that Q_m >= 1+|S_m|+2|Lam_m^+|+C_psi+|I|. We apply Prop. 15 n times (nu = 0,...,n-1) to the part of (10.6) that contains only variables in Lam_m, with Lam = Lam_m, Sh = Sh_m, S = S_m, w = w_m, s = s^{(m)}-3nu sigma^{(m)}, sigma = sigma^{(m)}, sig = sig_m, r = r_{m,nu}, e = e_{m,nu}, Q = Q_m. The condition e_m <= (sig_m/(Q_m𝓛_m))^{kap_0} holds by (10.5) for L >= L_0.
(N1'),(N2'): the M^{[q]} live on the disjoint rings B_q and depend only on V_{S'_q} (V off S_m being fixed). So by Lemma 14 the contributions of xi_j-V_j and of the M^{[q]} are at most C|eps| times the allowed ones; note w_m = 1 on B_q for q < m and w_m(x) <= exp(dist(x,S'_m)) on B_m. All changes omega^, M^ contribute at most sum_{q<=m} 7Q_q^2e_q; those of the stages q < m are supported in Lam_q, where w_m = 1. So (N1'),(N2') hold for |eps| <= eps_0, L >= L_0.
We obtain Pi_m^+ in Pi_m (the parameters for which all conditions (10.4) hold in all n steps), Phi^{(m)} = X^1_{F_{m,0}}∘...∘X^1_{F_{m,n-1}}, and the part of (10.6) in Lam_m is transformed into const+omega^{m,fin}.y+<z,(H_{Lam_m\S_m}+M^{m,fin})z>+P_m^{fin} with |P_m^{fin}|_{s^{(m+1)},r_{m+1},w} <= e_{m,n} <= e_{m+1}^2 for w = 1, w_m (indices j in S_m). Phi^{(m)} does not act on z_x, x not in Lam_m.

**Lemma 17 (boundary).** For L >= L_0, Gam_m∘Phi^{(m)} = Gam_m+P_m^{bd}, where P_m^{bd} depends on theta,y,z_x, x in Lam_m^+\S_m, and |P_m^{bd}|_{s^{(m+1)},r_{m+1},1} <= e_{m+1}^2.
Proof. Let F = F_{m,nu}, r' = r_{m,nu}, s = s^{(m)}-3nu sigma^{(m)}, 𝔭 = max(|F|_{s-sigma,r',1},|F|_{s-sigma,r',w_m}) <= e_m^{0.9}. {Gam_m,F} = -i eps sum(conj(z_{x'})F_{conj z_x}-z_{x'}F_{z_x}), the sum over |x| = R_m, |x'| = R_m+1, |x-x'| = 1. Here dist(x,core_m) >= ell_m, so w_m(x) >= e^{ell_m}. F has degree <= 2; hence {Gam_m,F} is a sum of terms z_{x'}^± and z_{x'}^± z_{x_1}^±, x_1 in Lam_m, whose coefficients are functions of theta with norm (strips s-sigma) at most r'𝔭e^{-ell_m} and 𝔭e^{-ell_m}. With the last statement of Lemma 5' for the theta-derivatives, |{Gam_m,F}|_{s-2sigma,r',1} <= C sig_m^{-1}|Lam_m^+|^2𝔭e^{-ell_m} <= e^{-ell_m}. Define P_{(nu)} as in the proof of Lemma 8. Lemma 5' (from s-2sigma to s-3sigma, 𝒳 = Lam_m^+\S_m, w = 1) and (2.2) give |P_{(nu+1)}| <= 4(r_{m,nu}/r_{m,nu+1})^2(|P_{(nu)}|+e^{-ell_m}), with the norms at (s^{(m)}-3nu sigma^{(m)},r_{m,nu}) and at the next values. So |P_m^{bd}| <= 7*4^7(r_m/r_{m+1})^2e^{-ell_m} <= e_{m+1}^2. []

**(J_m) => (J_{m+1}).** Let S'_{m+1} be the next set of a history. Psi_{m+1}^0 := Psi_m^0∘Phi^{(m)}∘O_{m+1}; Pi_{m+1} := {V_{S_{m+1}} : V_{S_m} in Pi_m^+, S^{(m+1)}(V) = S'_{m+1}} (Pi_m^+ does not depend on V_x, |x| > R_m; S^{(m+1)}(V) depends only on V in B_{m+1}). B_{m+1} does not meet Lam_m^+. So O_{m+1} changes neither P_m^{fin}, P_m^{bd} nor M^{m,fin}, and by Lemma 14(b) the quadratic form <z,(H_{Z^d\S_m}+M^{m,fin})z> becomes sum_{j in S'_{m+1}}xi_j(rho_j+y_j)+<z,(H_{Z^d\S_{m+1}}+M^{m,fin}+M^{[m+1]})z>+T_{m+1}. So (10.6) holds for m+1 with P_{m+1} = P_m^{fin}+P_m^{bd}+P_{m+1}^{op}. Since Lam_m^+ is in core_{m+1}, w_{m+1} = 1 there. So |P_{m+1}|_{s^{(m+1)},r_{m+1},w} <= 2e_{m+1}^2+e_{m+1}/2 <= e_{m+1} for w = 1, w_{m+1}. []

**Proposition 18 (probability).** Let |eps| <= eps_0, L >= L_0. For every fixed tau in [1,2]^{Z^d}, with probability >= 1-CL^{-2} all stages can be carried out for V: for all m the operator H_{Sh_m} has the required eigenbasis, and V_{S_m} is in Pi_m^+ for the history S'_q = S^{(q)}(V), q <= m.
Proof. By Lemma 2 (Lam = Sh_m, delta' = R_m^{-2}) the first property fails with probability <= sum_mR_m^{-2}. It depends only on V in the shells, and these contain no point of S.
Suppose that the first property holds and that stage m is the first one that fails: V_{S_m} in Pi_m\Pi_m^+. Then in some step nu < n, for some k in Z^{S_m}\{0} and for one of the at most 21|Lam_m|^2 functions d of Prop. 15(B), |d(V_{S_m})| < e_{m,nu}^{1/100}/W_k. Fix nu, k in Z^{Lam_m}\{0} and the number of d. Let i be the first site with |k_i| = max|k_l|, and fix all V_x, x != i. By Lemma 13(c) there are at most R_m^{kap_2+1} different histories when V_i varies. Consider one of them with supp k in S_m (so i in S_m). The set of all V_i which have this history, for which step nu is reached, and for which |d| < e_{m,nu}^{1/100}/W_k, has diameter <= 4e_{m,nu}^{1/100}/W_k by Prop. 15(B) (applied with Pi = set of the parameters of this history which reach step nu). As V_i is independent of the V_x, x != i, with density <= D_0, the probability of our event for fixed nu, k, d is <= 4D_0R_m^{kap_2+1}e_m^{1/100}/W_k. The sum over k is controlled by (10.3); summing also over d and nu we get <= 7*21|Lam_m|^2*4D_0C_WR_m^{kap_2+1}exp(-R_m^beta/100) <= R_m^{-2}. The sum over m gives the claim. []
(All sets are Borel sets in (V,tau): they are given by countably many inequalities between measurable functions.)

### 10.4 End of the proof of Theorem D

Let V, tau be such that all stages can be carried out, S = union of the S^{(m)}(V), Psi_m = Psi_m^0∘Phi^{(m)} = O_1∘Phi^{(1)}∘...∘O_m∘Phi^{(m)}, dd_m := 2e_m^{0.9}, D'(t,r) := {|Im theta_j| < t for all j, |y_j| < r^2, |z_x|,|conj z_x| < r}. All strips in 10.3 are >= 2. So by Lemma 5 (s = 2, sig = 1/4, w = 1) Phi^{(m)} is defined on D'(t,r_{m+1}) for t <= 1, maps it into D'(t+dd_m,r_m) and moves theta_j, y_j, z_x by at most dd_m, r_m^2dd_m, r_mdd_m.
(10.7) If x in Lam_m\Lam_{m-1} and m' >= m, then |(Psi_{m'})_x| <= A_m := C_3r_m^{2/3} on D'(3/4,r_{m'+1}).
Indeed the maps O_q, Phi^{(q)}, q < m, do not act on the variable with index x, so (Psi_{m'})_x = (O_m∘Phi^{(m)}∘O_{m+1}∘...∘Phi^{(m')})_x. O_{q+1} does not change the variables with indices in S_q u Lam_q^+. So the variables of stage m in the argument of O_m lie in D'(1,r_m); there |zeta_j| <= Cr_m^{2/3}, and (10.7) follows from (10.2).
sum_x sup|(Psi_{m'})_x|^2 <= sum_m|Lam_m|A_m^2, which is finite and tends to 0 as L -> infinity; and A_m <= Ce_m^{1.2} <= Ce^{-|x|^beta} for x in Lam_m\Lam_{m-1}.

*Convergence.* Let U_m(theta) := Psi_m(theta,0,0); it depends on theta_j, j in S_m, and (U_m)_x = 0 for x not in Lam_m. As in Section 5 (Cauchy's estimate for h(t), |t| <= 1/(4dd_{m+1})), for |Im theta_j| <= 1/2:
(10.8) |U_{m+1}(theta)_x-U_m(theta)_x| <= 8dd_{m+1}A_q for x in Lam_q\Lam_{q-1}, q <= m; |U_{m+1}(theta)_x| <= A_{m+1} for x in Lam_{m+1}\Lam_m.
So U_m converges uniformly on T^S in l^2 to a continuous map U, |U(theta)_x| <= A_q on Lam_q\Lam_{q-1}. For j in S^{(q)} the limit omega_j := lim_m omega_j^{(m)} exists, |omega_j^{(m)}-omega_j| <= 10e_m for m >= q, |omega_j-xi_j| <= 10e_q; so |omega_j-V_j| <= C|eps|^{3/2}+10e_1 <= |eps|.

*Equation.* As in Section 5, with P' = P_m^{fin}+P_m^{bd}, e' = 2e_{m+1}^2: X_𝓗(U_m(theta)) = sum_{j in S_m}omega_j^{m,fin}dU_m/dtheta_j+E_m(theta), |E_m(theta)_x| <= 2e'A_q for x in Lam_q\Lam_{q-1}, q <= m, <= r_{m+1}e' for |x| = R_m+1, and 0 otherwise. So sup_theta||E_m(theta)|| -> 0, and as in Section 5 u(t) = U(theta+t omega) is a C^1 solution of (1).

*Independence.* Let k != 0 have finite support in S. For all large m, supp k is in S_m, and by (10.4) in the first step of stage m, |k.omega| >= e_m^{1/100}/W_k-10|k|e_m, which is > 0 for m large, because k is fixed.

*Lower bounds, injectivity.* Let j in S^{(m)}. (U_m(theta))_j is the component j of O_m at a point with |theta'_l-theta_l| <= dd_m, |y'_l| <= r_m^2dd_m, |z'_x| <= r_mdd_m. So with (10.8)
 U(theta)_j = rho_j^{1/2}(Phi_{jj}e^{-i theta_j}+h_j^0(theta)+h_j^1(theta)), h_j^0 = sum_{l in S^{(m)},l != j}Phi_{jl}(rho_l/rho_j)^{1/2}e^{-i theta_l}, h_j^1 = sum_{m'>=m}h_{j,m'},
where h_{j,m'} depends on theta_l, l in S_{m'}, is analytic for |Im theta_l| < 1/2, and |h_{j,m'}| <= Cdd_{m'} there. Let |.|_T be the distance on T and dist(theta,theta') := sup_{l in S}|theta_l-theta_l'|_T. As rho_l/rho_j <= 2, Lemma 14(b) gives |h_j^0| <= C|eps|^{1/2}, |h_j^0(theta)-h_j^0(theta')| <= C|eps|^{1/2}dist(theta,theta'), and Cauchy's estimate gives |h_j^1(theta)-h_j^1(theta')| <= C sum_{m'}|S_{m'}|dd_{m'}dist(theta,theta'). So for |eps| <= eps_0, L >= L_0, h_j := h_j^0+h_j^1 satisfies |h_j| <= 1/100, |h_j(theta)-h_j(theta')| <= dist(theta,theta')/100 for all j in S. As Phi_{jj} >= 9/10, |U(theta)_j| >= rho_j^{1/2}/2, the Fourier coefficient of U_j at e^{-i theta_j} has modulus >= rho_j^{1/2}(9/10-1/100), and U is injective by the last argument in Section 5 (after (5.3)). T^S is compact and metrizable; so U is a homeomorphism onto U(T^S), and by Kronecker's theorem and (iii) the statements on almost periodicity, closure of the orbit and Fourier-Bohr coefficients follow as in Section 5.

*Almost every V, most tau.* Let mu be the product Lebesgue measure on [1,2]^{Z^d}. By Prop. 18 and Fubini the expectation of mu{tau : some stage cannot be carried out} is <= CL^{-2}. So this measure is > 1/L with probability <= C/L, and by Borel-Cantelli for L = 2^n, for a.e. V it is <= 1/L for all large L = 2^n. The construction uses only tau_j, j in S. This proves (ii)-(v).

**Lemma 19 (density).** For every fixed L >= L_0, (i) holds almost surely.
Proof. For j in B_m^{in} let l = l_m := R_m^{1/4} (integer part); then B(j,l+1) is in B_m. Let Loc_j be the event that j is 1/4-good for (B(j,l),V). By the proof of Lemma 3(c), P(Loc_j fails) <= p_0 := C|eps|^{1/8}.
(1) *P(Loc_j, j not in S) <= C/l_m.* Let N* be the set of all E in I\spec(H_{B_m\j}) with |G_{B_m\j}(x,y;E)| <= (1/4)|eps|^{-1/4}(1+|x-j|+|y-j|)^{4d+4}e^{-8|x-y|} for all x,y in B_m\j with |x-j|+|y-j| > l/2. As in the proof of Lemma 3(c), E|I\N*| <= C sum(1+|x-j|+|y-j|)^{-2d-2}e^{-|x-y|} over these pairs, which is <= C/l. If Loc_j holds, V_j = v_j(E_0;B(j,l),V) with E_0 in G*_j(1/4;B(j,l),V), and P(Loc_j, E_0 not in N*) <= 2D_0E|I\N*| <= C/l by Lemma 3(c), because N* does not depend on V_j. Let E_0 be in N*. If |x-j|+|y-j| <= l/2, then
 G_{B_m\j}(x,y;E_0) = G_{B(j,l)\j}(x,y;E_0)-eps sum G_{B(j,l)\j}(x,z;E_0)G_{B_m\j}(z',y;E_0), the sum over |z-j| = l, |z'-j| = l+1, |z-z'| = 1,
and |x-z|,|z'-y| >= l/2, |x-y| <= l/2. So the sum is at most Cl^C|eps|^{1/2}e^{-8l} <= (1/4)|eps|^{-1/4}e^{-8|x-y|}. Hence E_0 is in G*_j(1/2;B_m,V). For x,y next to j the sum is <= Cl^Ce^{-16l}; so V'_j := v_j(E_0;B_m,V) satisfies |V'_j-V_j| <= h_m. By Lemma 13(a), applied to the potential which is V'_j at j and V elsewhere, and to V: j is 1-good for (B_m,V). So j is in S.
(2) By (1) the expected number of the j in B_m^{in} for which Loc_j holds and j is not in S is <= CR_m^{d-1/4}. By Markov's inequality and Borel-Cantelli (sum_mR_m^{-1/8} < infinity) this number is a.s. <= R_m^{d-1/8} for all large m.
(3) Loc_j depends only on V in B(j,l_m). So the events Loc_j, j in B_m^{in} in a fixed residue class modulo 2l_m+3, are independent. Let kap > 0, R_{m-1} < R <= R_m. By Hoeffding's inequality the number of the j in this class with |j| <= R for which Loc_j fails exceeds p_0 times the number of all such j by more than kap(R/l_m)^d with probability <= exp(-c kap^2(R/l_m)^d). The sum of this over the (2l_m+3)^d classes, R and m is finite. So a.s., for all large R, the number of the j in B(0,R) which lie in one of the B_m^{in} and for which Loc_j fails is <= p_0|B(0,R)|+C kap R^d.
(4) The number of the sites of B(0,R) which lie in no B_m^{in} is O(R^{d-1+(1+beta)/2}) = o(R^d).
Since kap is arbitrary, (i) follows. []

### 10.5 Remarks

1. *Order of the constants.* eps_0(d,D_0,V_*): q <= e^{-5}, and C|eps|^{1/2} small in Lemmas 3, 13, 14, in (N1'),(N2') and in the injectivity. Then kap_2, kap_1, kap_0, which depend on d only. Then L_0(d,D_0,V_*,beta,p,lam,eps). L is the only large parameter.
2. *What is excited:* all sites which are good in their ring, except those in the thin shells near |x| = 2^mL. *What is not excited:* the bad sites (density <= C|eps|^{1/8}) and the good sites in the shells (density 0). So this answers intermediate goal (i); it is not yet a torus of full dimension. P(j in S) >= 1-C|eps|^{1/8} for every j outside the shells.
3. *Where the decay of rho_j is used.* (10.5) needs s_j ~ log(1/rho_j) >= C(m-q+1)^2log<j> for all modes except a number which is a small power of log(1/e_m); and Lemma 17 needs log(1/e_{m+1}) << ell_m. So every rate exp(-|j|^beta), 0 < beta < 1, is possible, and faster decay is possible as well with other scales.
4. *Comparison.* Products like W_k and strips adapted to the actions are used by Bourgain, J. Funct. Anal. 229 (2005), for full-dimensional tori of a NLS on the circle with a random Fourier multiplier (no hopping between the modes in the linear part). Froehlich-Spencer-Wayne (1986) and Poeschel (1990) treat infinitely many random oscillators with short range nonlinear coupling, without the hopping term eps Delta. (I quote these three papers from memory and from quotations in other papers; I did not open them today.) For the equation with hopping I know no earlier result with infinitely many frequencies.

STATUS: Theorem D is, to my knowledge, complete; weakest points to audit first: Lemma 13 (rounding, histories), the one-variable measure argument in Prop. 18, (10.5), and Lemma 14 (global Lipschitz bounds on the set of parameters with a fixed history). I now use the remaining time for (ii), all modes; if I find a way I will send it before 18:45 UTC, otherwise the appendix (intuition, constants).
