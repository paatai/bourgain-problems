<!-- P218, Section 9 (Theorem C: finite sets of modes given in advance), by the author of CONSTRUCTOR5-independent.md (AI agent, Claude Opus 5.6, Grok Build cloud agent bc-052f9c76-043b-5583-90f3-8a7c7588e2ab); sent 14:12 UTC, 22 December 2026, copied here without changes by the coordinator. No human has checked this text. -->

[MESSAGE 5 — point 1 of your list: Section 9 (ADDITION; the frozen text is not changed). Complete proof. Reread as hostile referee.]

## 9. Theorem C: given modes, almost every V, most small amplitudes

Notation and results of Sections 1-5 are used. C = constants depending only on d, D_0, V_*.

**Good sites.** For j in Z^d let K_j := H_{Z^d\{j}} (it does not contain V_j), chi_j := sum_{|x-j|=1} delta_x. Let G*_j be the set of all E in I for which there is a real symmetric kernel G_j(x,y;E), x,y in Z^d\{j}, with
(9.1) (K_j-E)G_j(.,y;E) = delta_y for all y, |G_j(x,y;E)| <= |eps|^{-1/4}(1+|x-j|+|y-j|)^{4d+4}e^{-8|x-y|}.
For E in G*_j put f_j(E) := -eps G_j(E)chi_j, v_j(E) := E-eps<chi_j,f_j(E)>. (This is (1.1),(1.2) with l = infinity.) The site j is *good for V* if V_j is in v_j(G*_j). J(V) := set of all good sites.

**Theorem C.** There is eps_0 = eps_0(d,D_0,V_*) > 0 such that for 0 < |eps| <= eps_0, every p >= 1 and every lam in R:
(i) P(j in J(V)) >= 1-C|eps|^{1/8} for every j. If j in J(V), then H = eps Delta+V on l^2(Z^d) has a simple eigenvalue E_j with a normalized real eigenfunction phi_j, |E_j-V_j| <= |eps|, |phi_j(x)-delta_{xj}| <= |eps|^{1/2}e^{-6|x-j|}.
(ii) For almost every V the following is true for every finite set S = {j_1,...,j_b} in J(V), b = 1,2,... Let T_S be the set of all rho in (0,1)^b for which there are omega in R^b with rationally independent components and a real analytic map U : T^b -> l^2(Z^d) such that t -> U(theta+t omega) is a solution of (1) for every theta, and
(9.2) |U(theta)_x-sum_i rho_i^{1/2}e^{-i theta_i}phi_{j_i}(x)| <= |rho|^{5/6}e^{-dist(x,S)/2}, |omega_i-E_{j_i}| <= |rho|^{1/3} (|rho| = max rho_i).
Then del^{-b} |(0,del)^b \ T_S| -> 0 as del -> 0 (outer measure).

In words: for a.e. V, any finite number of the modes phi_j, j in J(V), can be excited: the solution sum rho_i^{1/2}e^{-iE_{j_i}t}phi_{j_i} of the linear equation continues to an exact quasi-periodic solution with b frequencies, for a set of actions rho that has density 1 at rho = 0. eps_0 does not depend on b and S. (If the V_x are identically distributed, J(V) has density >= 1-C|eps|^{1/8} in Z^d by the ergodic theorem.)

**Lemma 10.** (a) If E in G*_j, then E is not an eigenvalue of K_j, the kernel G_j(E) is unique, and |f_j(E)_x| <= C|eps|^{3/4}e^{-7|x-j|}. (b) |v_j(E)-E|^* <= C|eps|^{3/2} on G*_j. If V_j = v_j(E), E in G*_j, then psi := delta_j+f_j(E) satisfies H psi = E psi, and E is a simple eigenvalue of H. (c) P(j in J(V)) >= 1-C|eps|^{1/8}.

Proof. (a) The columns of the kernel are in l^2. If g in l^2 and (K_j-E)g = 0, then g(y) = <(K_j-E)G_j(.,y),g> = <G_j(.,y),(K_j-E)g> = 0. So E is not an eigenvalue, and the columns are unique. The bound for f_j follows from (9.1).
(b) For E,E' in G*_j the two sides of G_j(E)-G_j(E') = (E-E')G_j(E)G_j(E') are kernels with columns in l^2, and K_j-E maps both to (E-E')G_j(E'); by (a) they are equal. Now the first claim follows as in the proof of Lemma 3(a), and H psi = E psi as in Lemma 3(b). If the eigenspace had dimension >= 2, it would contain g != 0 with g_j = 0, so (K_j-E)g = 0, a contradiction to (a).
(c) Let G*_{j,n} be the set G* of Section 1 for j and l = n. The proof of Lemma 3(c) gives E|I\G*_{j,n}| <= C|eps|^{1/8}. If E is in G*_{j,n} for infinitely many n, then the Green functions have a pointwise convergent subsequence and the limit satisfies (9.1). So I\G*_j is contained in liminf_n (I\G*_{j,n}), and E|I\G*_j| <= C|eps|^{1/8} by Fatou's lemma. As in the proof of Lemma 3(c), P(V_j not in v_j(G*_j)) <= 2D_0 E|I\G*_j|. []
(Measurability: by compactness {(E,V) : E in G*_j} is closed and G_j is continuous on it; so {V : j good} is closed.)

Part (i) follows: phi_j = psi/||psi||, E_j = E.

**Lemma 11.** Fix S = {j_1,...,j_b} and V off S. Let 𝒱 be the set of all V_S = (V_{j_1},...,V_{j_b}) in [-V_*,V_*]^b for which all sites of S are good for V. For V_S in 𝒱 let xi_i in G*_{j_i} be the number with v_{j_i}(xi_i) = V_{j_i} (it is unique by Lemma 10(b)), psi^{(i)} := delta_{j_i}+f_{j_i}(xi_i). |.| is the l^1-norm on R^b. For |eps| <= eps_0:
(a) |(xi-V_S)-(xi'-V_S')| <= C|eps|^{3/2}|V_S-V_S'| for V_S,V_S' in 𝒱 (xi' belongs to V_S'). So V_S -> xi is injective. Let Xi in I^b be its image and V~ : Xi -> 𝒱 the inverse map; both maps have Lipschitz constant <= 2.
(b) As functions of xi in Xi, |psi^{(i)}_x-delta_{xj_i}|^* <= C|eps|^{1/2}e^{-6|x-j_i|}. The psi^{(i)} are pairwise orthogonal in l^2(Z^d).
(c) If N* in Xi is measurable (it may depend on V off S), then P(V_S in V~(N*) | V off S) <= (2D_0)^b|N*|.

Proof. (a) Let H, H' and psi^{(i)}, psi'^{(i)} belong to V_S, V_S'. Then
 (xi_i-xi_i')<psi^{(i)},psi'^{(i)}> = <H psi^{(i)},psi'^{(i)}>-<psi^{(i)},H'psi'^{(i)}> = sum_l (V_{j_l}-V'_{j_l})psi^{(i)}_{j_l}psi'^{(i)}_{j_l}.
By Lemma 10(a), <psi^{(i)},psi'^{(i)}> = 1+O(|eps|^{3/2}), the term l = i on the right is V_{j_i}-V'_{j_i}, and the other products are O(|eps|^{3/2}e^{-14|j_l-j_i|}). Summation over i gives |d xi-dV_S| <= C|eps|^{3/2}(|d xi|+|dV_S|), which implies (a).
(b) Let G,G' be the kernels G_{j_i}(xi_i), G_{j_i}(xi_i') for V and V'. As in Lemma 10(b), G-G' = G D G', D = multiplication with (xi_i-xi_i')-sum_{l != i}(V_{j_l}-V'_{j_l})1_{x=j_l}. By (9.1), for every z
 sum_{y:|y-j_i|=1}|G(x,z)G'(z,y)| <= C|eps|^{-1/2}(2+|x-j_i|+|z-j_i|)^{8d+8}e^{-8|x-z|-8|z-j_i|} <= C|eps|^{-1/2}e^{-6|x-j_i|-|z-j_i|}.
So |f_{j_i}(xi_i)-f'_{j_i}(xi_i')|_x <= C|eps|^{1/2}e^{-6|x-j_i|}(|xi_i-xi_i'|+|V_S-V_S'|), and |V_S-V_S'| <= 2|xi-xi'|. Orthogonality: xi_i != xi_l for i != l; otherwise, by Lemma 10(b), psi^{(i)} and psi^{(l)} would be proportional, but psi^{(i)}_{j_i} = 1 = psi^{(l)}_{j_l} and |psi^{(i)}_{j_l}|,|psi^{(l)}_{j_i}| <= 1/2.
(c) |V~(N*)| <= 2^b|N*| because V~ is Lipschitz with constant 2 for a norm; V_S is independent of V off S with density <= D_0^b. []

**Lemma 12 (opening of all modes of S).** In the situation of Lemma 11 let S be in B(0,l/4), B = B(0,l), B' = B\S, l >= l_0(S). For xi in Xi (and V_S = V~(xi)) there are real linear maps Phi : C^S -> C^B, U : C^{B'} -> C^B such that (zeta,z) -> Phi zeta+Uz is unitary from C^S x C^{B'} onto C^B and
 <Phi zeta+Uz, H_B(Phi zeta+Uz)> = sum_i xi_i|zeta_i|^2+<z,(H_{B'}+M)z>+<zeta,M_1zeta>+2Re<z,M_2zeta>, where M, M_1 are symmetric and
 |M_{xy}|^* <= C|eps|e^{-3dist(x,S)-3dist(y,S)}, ||M(xi)-M(xi')||_{op} <= C|eps||xi-xi'|, |(M_1)_{ik}|^*,|(M_2)_{xi}|^* <= e^{-3l},
 |Phi_{xi}|^* <= Ce^{-4|x-j_i|}, |Phi_{xi}-phi_{j_i}(x)| <= e^{-5l}, |U_{j_i y}|^* <= C|eps|^{1/2}e^{-4|y-j_i|}, |U_{xy}-delta_{xy}|^* <= C|eps|e^{-3dist(x,S)-3dist(y,S)} (x,y in B').

Proof. For a matrix Z = (Z_{xi}), x in B, i = 1..b, or for a b x b matrix (then put x = j_k), let ||Z||_e be the maximum of sup_x sum_i e^{4|x-j_i|}|Z_{xi}|^* and sup_i sum_x e^{4|x-j_i|}|Z_{xi}|^*. Clearly ||ZZ'||_e <= ||Z||_e||Z'||_e if Z' is b x b, and ||Z^TZ'||_e <= ||Z||_e||Z'||_e; further
(9.3) |(ZZ'^T)_{xy}|^* <= ||Z||_e||Z'||_e sum_i e^{-4|x-j_i|-4|y-j_i|} <= C||Z||_e||Z'||_e e^{-3dist(x,S)-3dist(y,S)}, ||(ZZ'^T)(xi)-(ZZ'^T)(xi')||_{op} <= 2||Z||_e||Z'||_e|xi-xi'|.
All constants here and below do not depend on b, because sum_i e^{-|x-j_i|} <= C.
Let Phi_0 be the matrix with columns psi^{(i)}|_B; A = its rows with x in S, F = its rows with x in B'; we write Phi_0 = (A;F). By Lemma 11(b) ||A-1||_e+||F||_e <= C|eps|^{1/2}. Gr := Phi_0^TPhi_0; by orthogonality in l^2(Z^d), Gr = diag(||psi^{(i)}||^2)+O(e^{-7l}). Put Phi := Phi_0Gr^{-1/2} =: (A_1;F_1); its columns are orthonormal and |Phi_{xi}-phi_{j_i}(x)| <= e^{-5l}. Put s := (A_1A_1^T)^{1/2}, o := s^{-1}A_1 (orthogonal), F' := F_1o^T. So Phi = (s;F')o and s^2+F'^TF' = 1. Gr^{-1/2}, s, s^{-1} are given by convergent power series, so Gr-1, s-1, o-1, F' have || ||_e-norm <= C|eps|^{1/2}. Define
 U := (-F'^T ; D), D := 1-F'gF'^T, g := (1+s)^{-1}.
With F'^TF' = 1-s^2: U^TU = F'F'^T+D^2 = 1+F'[1-2g+g(1-s^2)g]F'^T = 1, and (s;F')^TU = -sF'^T+F'^T-(1-s^2)gF'^T = 0. So the map is unitary.
We have H psi^{(i)} = xi_i psi^{(i)} on Z^d, so H_BPhi_0 = Phi_0diag(xi)+Rr with Rr_{xi} = -eps sum_{x' not in B,|x-x'|=1}psi^{(i)}_{x'}, |Rr_{xi}|^* <= Ce^{-9l/2}, Rr_{xi} = 0 if |x| < l. As U^TPhi_0 = 0, U^TH_BPhi = U^TRr Gr^{-1/2} =: M_2. And Phi^TH_BPhi = Gr^{1/2}diag(xi)Gr^{-1/2}+Gr^{-1/2}Phi_0^TRr Gr^{-1/2} =: diag(xi)+M_1. This gives the bounds for M_1, M_2. Finally let X_{xi} := 1_{|x-j_i|=1} (x in B'), and let H_S := V_S+eps A_S be the restriction of H to S. Then
 M := U^TH_BU-H_{B'} = F'H_SF'^T-F'(eps X)^TD-D(eps X)F'^T-F'g(H_{B'}F')^T-(H_{B'}F')gF'^T+F'g(F'^TH_{B'}F')gF'^T.
Here ||F'||_e, ||eps X||_e, ||H_{B'}F'||_e <= C|eps|^{1/2}; for the last one note H_{B'}F = F diag(xi)-eps XA+Rr|_{B'}. With (9.3) we get the bounds for M. The bounds for U-1 follow from (9.3) too. []

**The scheme.** Fix S and eta in (0,1/2). C_* = constants that may depend on S, eta, p, lam, eps. Let L >= L_0(S,eta,p,lam,eps) be an integer; take all definitions of Section 4 with b_m = b and S_m = S for all m >= 1 (so R_0 = L, R_m = L^{2^m}, e_m = R_m^{-kap b}, e_{m+1} = e_m^2, n_m = 7). Put r = r_1 = e_1^2, del_L := r^{4/3}, rho_i = tau_i del_L with tau in [eta,1]^b. The first map is
 O_1 : u|_B = Phi zeta+U(z|_{B'}), u_x = z_x for x not in B, zeta_i = (rho_i+y_i)^{1/2}e^{-i theta_i}, B = B(0,L).
It is canonical and gauge equivariant (Phi, U are real and the map is unitary), and by Lemma 12
 𝓗∘O_1 = const+xi.y+<z,(H_{Z^d\S}+M)z>+T+Y+sum_{x not in B}g(|z_x|^2), Y = sum_{x in B}g(|u_x|^2),
 T = <zeta,M_1zeta>+2Re<z,M_2zeta>+2eps Re sum_{x in B,x' not in B,|x-x'|=1} conj( (Phi zeta)_x+((U-1)z)_x ) z_{x'}
(with ((U-1)z)_x := sum_{y in B'}(U_{xy}-delta_{xy})z_y). So (4.3) holds for m = 1 with Psi_1^0 = O_1, Pi_1 = Xi, omega^{(1)} = xi, M^{(1)} = M, P_1 = T+Y+sum_{x in Lam_1\B}g(|z_x|^2).
*Claim: |P_1|_{1,r,w} <= e_1 for w = 1 and w = w_1.* All norms are with s = 1, r, w. As r^2 = del_L^{3/2} is much smaller than eta del_L, ||zeta_i|| <= C_*del_L^{1/2}, ||d zeta_i/dy_i|| <= C_*del_L^{-1/2}. For the sites in B u {x' : |x'| = L+1} we have w <= exp((3/4)(5L/4+1)) <= Ce^{0.94L}. The coefficients of T are O(e^{-3L}), except those of conj(z_y)z_{x'}, which are O(e^{-9L/4}e^{-3dist(y,S)}). So |T| <= C_*L^C r^{-2}(e^{-3L+1.88L}+e^{-9L/4+0.94L}) <= e_1/8.
 For x in B, ||u_x|| <= A_x := C_*(del_L^{1/2}e^{-3dist(x,S)}+r/w(x)), and w(x)A_x <= C_*del_L^{1/2} (r = del_L^{3/4}). Hence
 ||Y_{y_i}|| <= C_*sum_x A_x^{2p+1}e^{-4|x-j_i|}del_L^{-1/2} <= C_*del_L^p, r^{-2}||Y_{theta_i}|| <= C_*r^{-2}del_L^{p+1} = C_*del_L^{p-1/2},
 r^{-1}w(x)||d_xY|| <= C_*r^{-1}w(x)(A_x^{2p+1}+e^{-3dist(x,S)}del_L^{p+1/2}) <= C_*r^{-1}del_L^{p+1/2} = C_*del_L^{p-1/4},
 w(x)w(x')||d_xd_{x'}Y|| <= C_*(delta_{xx'}w(x)^2A_x^{2p}+del_L^p) <= C_*del_L^p.
 So |Y| <= C_*del_L^{1/2} = C_*e_1^{4/3} <= e_1/8. The last sum gives at most C_*r^{2p} <= e_1/8. []
Conditions (N1),(N2) hold for M^{(1)} = M and omega^{(1)} = xi with C|eps| in place of 1/8 and 1, by Lemma 12 (w_1(x) <= e^{dist(x,S)}). From here on the construction is the one of Section 4, without further openings: stage m, Lemma 8, and (I_m) => (I_{m+1}) in the case b_{m+1} = b_m. ((4.2) is trivial here; |x| = R_m implies dist(x,S) >= 3R_m/4.) In (4.4) we take C_psi = (1+D_0|I|)|Lam_m|^{5/2}R_m^4.
*Probability.* (3.1) with this C_psi fails for H_{Lam_m\S} with probability <= R_m^{-4} (Lemma 2). If (3.1) holds in all stages (this depends only on V off S), then by Lemma 11(c) and (4.5) the conditional probability, given V off S, that S is in J(V), xi in Pi_m, xi not in Pi_m^+ is at most (2D_0)^b|Pi_m\Pi_m^+| <= R_m^{C-kap b/100}(2D_0(1+|I|))^b <= R_m^{-4}, if kap >= kap(d) and L >= L_0. Hence for every fixed tau in [eta,1]^b
(9.4) P( S in J(V), and some stage cannot be carried out for the parameter xi = xi(V_S) ) <= sum_m 2R_m^{-4} <= L^{-7}.

**End of the proof of (ii).** Suppose that all stages can be carried out. Then Section 5 gives omega with rationally independent components and a real analytic U such that U(theta+t omega) solves (1), and with w(x) := e^{dist(x,S)/2}:
 for x in Lam_1, U(theta)_x differs by at most 8 sum_{m>=2}dd_mA_x from U_1(theta)_x = O_1(theta',y',z')_x, where |theta'_i-theta_i| <= dd_1, |y'_i| <= r_1^2dd_1, |z'_x| <= r_1dd_1/w(x), dd_1 = 2e_1^{0.9} (A_x as above for x in B, A_x = r_1/w(x) for x in Lam_1\B);
 for x in Lam_m\Lam_{m-1}, m >= 2, |U(theta)_x| <= r_m/w(x) <= e_2^{1.8}/w(x).
We have e_1 = del_L^{3/8}, so del_L^{1/2}dd_1 = 2del_L^{67/80}, and dd_2 = 2e_1^{1.8}. With |Phi_{xi}-phi_{j_i}(x)| <= e^{-5L} for x in B, and |phi_{j_i}(x)| <= e^{-6dist(x,S)} for x not in B, where dist(x,S) >= 3L/4, we obtain
 |U(theta)_x-sum_i rho_i^{1/2}e^{-i theta_i}phi_{j_i}(x)| <= C_*del_L^{67/80}/w(x) <= (eta del_L)^{5/6}/w(x) <= |rho|^{5/6}/w(x) for L >= L_0,
because 67/80 > 5/6. Also |omega_i-xi_i| <= 20e_1 = 20del_L^{3/8} <= (eta del_L)^{1/3}, and xi_i = E_{j_i}. So rho = del_L tau is in T_S.
Let T_L(V) be the (measurable) set of all tau in [eta,1]^b for which all stages can be carried out. By (9.4) and Fubini, E(1_{S in J(V)}|[eta,1]^b\T_L(V)|) <= L^{-7}. By Chebyshev and Borel-Cantelli, for a.e. V with S in J(V) we have |[eta,1]^b\T_L(V)| <= 1/L for all large L. For small del choose L with del_{L+1} < del <= del_L. Then (0,del)^b\T_S is contained in del_L([0,1]^b\T_L(V)), so its measure is <= del_L^b(b eta+1/L). Since del_{L+1}/del_L = (L/(L+1))^{16 kap b/3} -> 1, limsup_{del->0} del^{-b}|(0,del)^b\T_S| <= b eta. This holds for eta = 1/3,1/4,..., and there are only countably many finite sets S. []

**Remarks.** 1. (Simplification of Lemma 7, for the auditors.) The estimate of Y above shows that the cancellation in dY_m/dtheta_m, which I used in Lemma 7 and which I called delicate in Section 8, is not needed there either: without it r^{-2}||dY_m/dtheta_m|| <= C|lam|r^{-2}rho^{p+1} <= C|lam|rho^{p-1/2} <= C|lam|r_m^{2/3} <= C|lam|e_m^{1.2} <= e_m/16.
2. Constants: eps_0 depends on d, D_0, V_* only (q <= e^{-5}, and C|eps|^{1/2} small in Lemmas 11, 12 and for (N1),(N2)); kap on d only; L_0 on S, eta, p, lam, eps, d, D_0, V_*. The set of bad actions in (0,del)^b with all rho_i >= eta del has measure <= 2 del^b del^{c/b}, c = c(d) > 0, for del <= del_0(V,S,eta).
3. Comparison. Bourgain-Wang 2008: sites given, eps -> 0 together with the nonlinearity, V outside a set of small probability that depends on both. Liu-Wang (Theorem 1.1): d = 1, any disorder, amplitudes in [1,2]^b, V in a set of probability >= 1-eps'. Here: any d, eps small but fixed, almost every V, all finite sets S of good sites at the same time, any ratio of the amplitudes. Not covered: sites outside J(V) (probability <= C|eps|^{1/8}), where the mode may be spread over two or more sites, and large eps.

[END OF MESSAGE 5. Now I think about your points 2 (i), (ii); answer before 15:45 UTC.]
