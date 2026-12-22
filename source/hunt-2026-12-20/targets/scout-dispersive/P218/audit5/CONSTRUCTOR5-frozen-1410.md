<!-- P218: exact almost-periodic solutions, INDEPENDENT proof. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-052f9c76-043b-5583-90f3-8a7c7588e2ab)
that did not see CONSTRUCTOR4.md; sent in four messages between 13:50 and 14:00 UTC, 22 December 2026, joined here without changes by the coordinator.
No human has checked this text. -->

[MESSAGE 1 of 4 — COMPLETE PROOF: almost-periodic solutions with infinitely many frequencies for the random NLS on Z^d, every d, small |eps|. Messages 2, 3 (proof, continued) and 4 (constants, sources, comparison, comments on your sketch) follow at once. I have reread everything as a hostile referee and know of no gap.]

# Almost-periodic solutions of the nonlinear random Schroedinger equation on Z^d

## 0. Results

|x| = |x_1|+...+|x_d| on Z^d, (Delta u)_x = sum_{|y-x|=1} u_y, B(x,R) = {y : |y-x| <= R}. The potential V = (V_x) is a family of independent real random variables; V_x has a density bounded by D_0 and |V_x| <= V_*. (They need not be identically distributed.) Let p in {1,2,...}, lam in R and

(1)  i du_x/dt = eps (Delta u)_x + V_x u_x + lam |u_x|^{2p} u_x ,  x in Z^d.

T = R/2piZ; T^N (N = {1,2,...}) is the infinite torus with the product topology.

**Theorem A (almost-periodic solutions).** There is eps_0 = eps_0(d,D_0,V_*) > 0 such that for 0 < |eps| <= eps_0, every lam in R and every p >= 1 the following holds for almost every V. There are distinct sites j_1, j_2, ... , numbers rho_i > 0, a vector omega in R^N with k.omega != 0 for every finitely supported k in Z^N\{0}, and a continuous injective map U : T^N -> l^2(Z^d) such that
 (a) for every theta in T^N the function u(t) = U(theta + t omega) is a solution of (1) in C^1(R; l^2). It is Bohr almost periodic, the closure of its orbit is U(T^N), a set homeomorphic to T^N, and for every i its Fourier-Bohr coefficient lim_T (1/T) int_0^T u_{j_i}(t) e^{i omega_i t} dt is not zero. So its frequency module contains all omega_i and has infinite rank: u is almost periodic and not quasi-periodic.
 (b) U(theta)_{j_i} = rho_i^{1/2} (c_i e^{-i theta_i} + h_i(theta)) with 9/10 <= c_i <= 1, |h_i| <= 1/100; |omega_i - V_{j_i}| <= |eps|; sup_theta sum_x (1+|x|)^K |U(theta)_x|^2 < infinity for every K.
 (c) sup_theta ||U(theta)|| can be made arbitrarily small.
 (d) (Most amplitudes.) For almost every V and every kap > 0 there are sites j_i and numbers rho_i^0 > 0 and a set T_V in [1,2]^N of product Lebesgue measure >= 1-kap such that (a), (b) hold with these j_i and with rho_i = tau_i rho_i^0 for every tau in T_V.

**Theorem B (b frequencies).** The same is true, for every b >= 1, with T^N, omega in R^N, tau in [1,2]^N replaced by T^b, omega in R^b, tau in [1,2]^b and j_1,...,j_b. In this case U is real analytic on T^b and |U(theta)_x| <= C e^{-|x|/2}.

The proof is complete and self-contained: from localization theory only the fractional moment bound for small |eps| is used, and it is proved in Lemma 1. None of (P1)-(P7) is used.

**Ideas.** (i) The parameters are the potentials at the excited sites j_i. The operator that governs the normal modes is H_{Z^d \ S}, S = {j_i}; it does not contain these parameters. More precisely the parameter is the eigenvalue xi_i near V_{j_i} of H in a box around j_i. So the frequencies move with speed about 1 in the parameters and the normal frequencies almost do not move. ALL resonance conditions with k != 0 can then be imposed by removing small sets of parameters; this includes 2 omega_new - Omega_n - Omega_m, which is only the case k = 2 e_new. No arithmetic information on the eigenvalues of H and no twist is needed. (ii) By gauge invariance k = 0 occurs only in terms conj(z_x) z_y, and these are kept in the normal form. (iii) Stage m of the construction takes place in a finite box Lam_m = B(0,R_m) and uses only V in Lam_m. The error caused by the boundary is exponentially small in R_m, while the smallness needed for the next stage (one more frequency, new constants, box R_{m+1} = R_m^2) is only a power of R_m. So there is no circle in the choice of constants. The new site is taken outside Lam_m, where V is fresh and where the old transformations are the identity.

**Conventions.** Pi always denotes a set of parameters xi in some R^b, with the distance |xi-xi'| = sum |xi_i-xi_i'|. For a function f on Pi, |f|^* := sup|f| + Lip(f). Then |fg|^* <= |f|^*|g|^*. For a set A in R^b, |A| is Lebesgue measure. I := [-V_*-1, V_*+1]. <a,b> = sum conj(a_x) b_x. C denotes constants that depend only on d, D_0, V_* (from Lemma 7 on also on p).

## 1. Linear estimates

For finite Lam in Z^d let H_Lam be the restriction of eps Delta + V to l^2(Lam), G_Lam(E) = (H_Lam - E)^{-1}. Put A_0 := 1 + 4D_0, q := 2d A_0 |eps|^{1/2}. We assume always q <= e^{-5} and 2d|eps| <= 1; so spec(H_Lam) is in I.

**Lemma 1.** Let Lam be finite, E real, x,y in Lam. Almost surely H_Lam - E is invertible, and E|G_Lam(x,y;E)|^{1/2} <= A_0 q^{|x-y|}.

Proof. det(H_Lam-E) is a non-zero polynomial in (V_x), so it is almost surely not 0. For v real, E|V_x-v|^{-1/2} <= 1 + D_0 int_{-1}^{1}|t|^{-1/2}dt = A_0. By the Schur complement
 G_Lam(x,x) = (V_x - E - eps^2 sum_{x',x''} G_{Lam\x}(x',x''))^{-1}, G_Lam(x,y) = - eps G_Lam(x,x) sum_{x'} G_{Lam\x}(x',y) (y != x),
where x', x'' run over the neighbours of x in Lam. G_{Lam\x} does not depend on V_x. So E|G_Lam(x,x)|^{1/2} <= A_0 and, for x != y, E|G_Lam(x,y)|^{1/2} <= A_0|eps|^{1/2} sum_{x'} E|G_{Lam\x}(x',y)|^{1/2}. By induction on |Lam| the last expression is <= A_0|eps|^{1/2} 2d A_0 q^{|x-y|-1} = A_0 q^{|x-y|} (note |x'-y| >= |x-y|-1 and q <= 1). []

**Lemma 2.** Let Lam be finite and 0 < delta' < 1. With probability >= 1-delta' there are a real orthonormal eigenbasis (psi_n) of H_Lam and sites x_n in Lam with
 |psi_n(x)| <= C_psi e^{-4|x-x_n|} for all x in Lam and all n,  C_psi := (1+D_0|I|)|Lam|^{5/2}/delta'.

Proof. Let x != y be in Lam and fix V off x; let K = H_{Lam\x} and chi = sum of delta_{x'} over the neighbours x' of x in Lam. If E is not in spec(K), then E is an eigenvalue of H_Lam iff V_x = F(E) := E + eps^2<chi,(K-E)^{-1}chi>; then it is simple with eigenvector psi, psi|_{Lam\x} = -eps psi(x)(K-E)^{-1}chi, and F'(E) = 1+eps^2||(K-E)^{-1}chi||^2 = |psi(x)|^{-2} for normalized psi. If E is in spec(K) and H_Lam has an eigenvector psi for E with psi(x) != 0, then V_x is determined by E (if psi, psi' belong to V_x, V_x' and the same E, then (V_x-V_x') conj(psi'(x)) psi(x) = 0); this happens only for finitely many V_x. Hence for a.e. V_x
 sum_n |psi_n(x)|^{3/2}|psi_n(y)|^{1/2} = sum_{E: F(E)=V_x} F'(E)^{-1} |eps((K-E)^{-1}chi)(y)|^{1/2},
and integrating over V_x (density <= D_0) and changing variables on the intervals between the poles of F, then taking the expectation over the other V's and using Lemma 1,
 E sum_n |psi_n(x)|^{3/2}|psi_n(y)|^{1/2} <= D_0 int_I E|eps (G_{Lam\x}(E)chi)(y)|^{1/2} dE <= D_0|I| |eps|^{1/2} 2d A_0 q^{|x-y|-1} = D_0|I| q^{|x-y|}.
By the Cauchy-Schwarz inequality (for the sum and for E) and symmetry in x,y the same bound holds for E S(x,y), S(x,y) := sum_n|psi_n(x)||psi_n(y)|. S(x,x) = 1. So the probability that S(x,y) > t e^{-4|x-y|} for some x,y in Lam is, for t > 1, at most |Lam|^2 D_0|I|/t, because q e^4 <= 1. Take t = (1+D_0|I|)|Lam|^2/delta' and let x_n be a maximum point of |psi_n|; then |psi_n(x_n)| >= |Lam|^{-1/2} and |psi_n(x)| <= |Lam|^{1/2} t e^{-4|x-x_n|}. []

**Good sites.** Let j in Z^d, l >= 2, B = B(j,l), B' = B\{j}, chi = sum_{|x-j|=1} delta_x. Let G* = G*_{j,l}(V_{B'}) be the set of all E in I \ spec(H_{B'}) with
(1.1) |G_{B'}(x,y;E)| <= |eps|^{-1/4}(1+|x-j|+|y-j|)^{4d+4} e^{-8|x-y|} for all x,y in B'.
For E in G* put
(1.2) f = f(E) = -eps G_{B'}(E)chi (real, in l^2(B')), v_j(E) = E - eps<chi,f>, c = (1+||f||^2)^{-1/2}, phi = c(delta_j + f).
The site j is called good (at scale l) if V_j in v_j(G*).

**Lemma 3.** For |eps| <= eps_0(d,D_0,V_*):
 (a) |f_x|^* <= C|eps|^{1/2}e^{-6|x-j|}, |c-1|^* <= C|eps|, |v_j(E)-E|^* <= C|eps|^{3/2} on G*; c >= 9/10.
 (b) If V_j = v_j(E), E in G*, then H_B phi = E phi and |phi| = 1.
 (c) (1/2)|E-E'| <= |v_j(E)-v_j(E')| <= 2|E-E'| on G*. For measurable N* = N*(V_{B'}) in G*, P(V_j in v_j(N*) | V_{B'}) <= 2D_0|N*|. And P(j is good) >= 1/2.

Proof. (a) (1.1) gives |f_x| <= C|eps|^{3/4}(2+|x-j|)^{4d+4}e^{-8|x-j|}. For E,E' in G*, f(E)-f(E') = -eps(E-E')G_{B'}(E)G_{B'}(E')chi, and by (1.1) this is at most |eps||E-E'||eps|^{-1/2} C sum_y (1+|x-j|+|y-j|)^{8d+8} e^{-8|x-y|-8|y-j|} <= C|eps|^{1/2}|E-E'|e^{-6|x-j|} at x. The rest of (a) follows from (1.2) and |fg|^* <= |f|^*|g|^*.
(b) (H_{B'}-E)f = -eps chi, so (H_B phi)_x = c(eps chi_x + (H_{B'}f)_x) = cEf_x for x in B', and (H_B phi)_j = c(V_j + eps<chi,f>) = cE.
(c) v_j = id + h with Lip(h) <= C|eps|^{3/2} <= 1/2, |h| <= 1/2. This gives the first two statements (V_j is independent of V_{B'}). Extend h to I with the same bounds; then id+h is an increasing Lipschitz map of I onto an interval that contains [-V_*,V_*]. So [-V_*,V_*] \ v_j(G*) is contained in the image of I\G*, and P(V_j not in v_j(G*)) <= 2D_0 E|I\G*|. By Lemma 1 and Chebyshev's inequality for |G|^{1/2},
 E|I\G*| <= sum_{x,y in B'} |I| |eps|^{1/8}(1+|x-j|+|y-j|)^{-2d-2}e^{4|x-y|}A_0q^{|x-y|} <= C|eps|^{1/8},
because qe^4 <= 1 and the sum over (x,y) in Z^{2d} converges. []

**Lemma 4 (rotation).** Let E in G*, V_j = v_j(E). Define U : C^{B'} -> C^B by (Uz)_j = -c<f,z>, (Uz)_x = z_x - (c^2/(1+c))<f,z>f_x (x in B'). Then (zeta,z) -> zeta phi + Uz is a unitary map from C x C^{B'} onto C^B and
 <zeta phi+Uz, H_B(zeta phi+Uz)> = E|zeta|^2 + <z,(H_{B'} + M^{[j]})z>, 
 M^{[j]} := -(eps c/(1+c))(f chi^T + chi f^T) + (c/(1+c))^2 (V_j-E) f f^T, |M^{[j]}_{xy}|^* <= C|eps|^{3/2}e^{-5(|x-j|+|y-j|)}.

Proof. Let e = delta_j, t = <f,z>. Then Uz = z - (ct/(1+c))(e+phi). Since ||f||^2 = (1-c^2)/c^2: <phi,Uz> = c[-ct + t - (c^2/(1+c))t(1-c^2)/c^2] = 0 and |Uz|^2 = |z|^2 + |t|^2[c^2 - 2c^2/(1+c) + c^2(1-c)/(1+c)] = |z|^2. So the map is unitary. As (H_B-E)phi = 0, we may add multiples of phi: <Uz,(H_B-E)Uz> = <z-ae,(H_B-E)(z-ae)> with a = ct/(1+c), and this equals <z,(H_{B'}-E)z> - 2 eps Re(conj(a)<chi,z>) + |a|^2(V_j-E). There is no cross term between zeta phi and Uz because H_B phi = E phi. The bound follows from Lemma 3(a), V_j - E = v_j(E)-E. [] (I also checked the formula for M^{[j]} numerically.)

[END OF MESSAGE 1 of 4]

[MESSAGE 2 of 4 — Sections 2 and 3: Hamiltonian formalism, one KAM step in a finite box]

## 2. Hamiltonian formalism

(1) is i du_x/dt = d𝓗/d conj(u_x) with 𝓗(u) = <u,(eps Delta+V)u> + sum_x g(|u_x|^2), g(t) := lam t^{p+1}/(p+1). 𝓗 is invariant under u -> e^{-i a}u.

Let 𝒳 be a finite subset of Z^d and b >= 1. Phase space: theta in T^b, y in R^b, z in C^𝒳. For functions of (theta,y,z,conj z) put
 {F,G} = sum_i (F_{theta_i}G_{y_i} - F_{y_i}G_{theta_i}) - i sum_x (F_{z_x}G_{conj z_x} - F_{conj z_x}G_{z_x}).
The equations of motion for a Hamiltonian H are F' = {F,H}: theta' = H_y, y' = -H_theta, i z_x' = H_{conj z_x}. If zeta = (rho+y)^{1/2}e^{-i theta}, then the equations for (theta,y) are equivalent to i zeta' = H_{conj zeta} (check: H = omega|zeta|^2 gives theta' = omega). X_F^t is the flow of F, d/dt G∘X_F^t = {G,F}∘X_F^t.

We consider series P = sum P_{kl alpha beta}(xi) e^{ik.theta} y^l z^alpha conj(z)^beta, with coefficients depending on xi in Pi; z and conj z are independent complex variables. All our Hamiltonians are real (for real theta, y and conj z = complex conjugate of z), gauge invariant, i.e. invariant under theta_i -> theta_i + a, z -> e^{-ia}z:
(2.1) P_{kl alpha beta} = 0 unless k_1+...+k_b = |alpha|-|beta|,
and have real coefficients (this comes from the time reversal u -> conj u; it is only used to have real symmetric matrices below).

**Norms.** Let s,r > 0 and w : 𝒳 -> [1,infinity) (a weight). Put
 ||P||_{s,r,w} = sum |P_{kl alpha beta}|^* e^{s|k|} r^{2|l|} prod_x (r/w_x)^{alpha_x+beta_x},
 |P|_{s,r,w} = max{ max_i ||P_{y_i}||, r^{-2}max_i ||P_{theta_i}||, r^{-1}max_x w_x||d_x P||, max_{x,x'} w_x w_{x'}||d_x d_{x'}P|| } (all norms || || with s,r,w),
where d_x stands for d/dz_x or d/d conj z_x (the maxima are over both). || || is submultiplicative. If a monomial has degree m = 2|l|+|alpha|+|beta|, its contribution to every term of |P|_{s,r,w} is a constant times r^{m-2}. So for 0 < eta < 1:
(2.2) |P|_{s,eta r,w} <= eta^{-2}|P|_{s,r,w}, and |P|_{s,eta r,w} <= eta |P|_{s,r,w} if P has only terms of degree >= 3.
Also: if w = w_0^t with a fixed w_0 >= 1, then each term is a sum of exponentials c e^{at} with c >= 0, so it is a convex function of t. Hence
(2.3) |P|_{s,r,w_0^t} <= max(|P|_{s,r,1}, |P|_{s,r,w_0}) for 0 <= t <= 1.
D_w(s,r) := {|Im theta_i| < s, |y_i| < r^2, |z_x|,|conj z_x| < r/w_x} (complex domain).

**Lemma 5.** Let 0 < sig <= 1/4 and N := 1+b+2|𝒳|. There is an absolute constant C_1 >= 1 with the following property. Let F satisfy 𝔣 := C_1 N sig^{-2}|F|_{s,r,w} <= 1/2. Then for |t| <= 1 the map X_F^t is defined on D_w(s-sig,(1-sig)r), maps it into D_w(s,r), and moves theta_i, y_i, z_x by at most |F|, r^2|F|, (r/w_x)|F| (|F| = |F|_{s,r,w}). For every G with |G|_{s,r,w} < infinity
 |G∘X_F^t - G|_{s-sig,(1-sig)r,w} <= 4𝔣|G|_{s,r,w}, |G∘X_F^t|_{s-sig,(1-sig)r,w} <= 4|G|_{s,r,w},
 |int_0^1 {G_t,F}∘X_F^t dt|_{s-sig,(1-sig)r,w} <= 4𝔣 sup_t|G_t|_{s,r,w}.

Proof. Write || ||_tau, | |_tau for the norms with s-tau, (1-tau)r instead of s, r.
(i) For 0 <= tau < tau+kap <= 1/4 put r'' = (1-tau-kap)r. Since (1-tau-kap) <= (1-tau)e^{-kap}, a monomial contributes to
 sum_i ||f_{theta_i}||_{tau+kap} + r''^2 sum_i||f_{y_i}||_{tau+kap} + sum_x (r''/w_x)(||f_{z_x}||_{tau+kap}+||f_{conj z_x}||_{tau+kap})
at most (|k|+|l|+|alpha|+|beta|)e^{-kap(|k|+2|l|+|alpha|+|beta|)} <= 1/kap times its contribution to ||f||_tau. So this sum is <= kap^{-1}||f||_tau.
(ii) From (i) and the definition of | |: ||{f,G}||_{tau+kap} <= 2kap^{-1}||f||_tau |G|_{tau'} for every 0 <= tau' <= tau+kap (note r^2 <= (16/9)r''^2).
(iii) Let sig/2 <= tau < tau+kap <= sig. Then |{G,F}|_{tau+kap} <= C N(kap sig)^{-1}|G|_tau |F|_0. For the first derivatives d = d_{y_i}, d_{theta_i}, d_x use d{G,F} = {dG,F}+{G,dF} and (ii): for {dG,F} with f = dG, which is known at the level tau (loss kap), for {G,dF} with f = dF, which is known at the level 0 (loss tau+kap >= sig/2). For second derivatives d_xd_{x'}{G,F} = {d_xd_{x'}G,F}+{G,d_xd_{x'}F}+{d_xG,d_{x'}F}+{d_{x'}G,d_xF}; the first two are treated in the same way. In {d_xG,d_{x'}F} the (theta,y) part is, by (i), at most 2 kap^{-1}||d_xG||_tau (sig/2)^{-1}||d_{x'}F||_0 (4/3)^2 r^{-2} <= C(kap sig)^{-1}(w_xw_{x'})^{-1}|G|_tau|F|_0, and the z part is at most sum_{x'',±} (w_xw_{x''})^{-1}(w_{x''}w_{x'})^{-1}|G|_tau|F|_0 <= 2|𝒳|(w_xw_{x'})^{-1}|G|_tau|F|_0.
(iv) Let ad^nG = {...{G,F},...,F} (n brackets). Apply (iii) n times with kap = sig/(2n), starting from tau = sig/2: |ad^nG|_sig <= (2CNn sig^{-2}|F|_0)^n |G|_{sig/2}; as n^n <= e^n n! and |G|_{sig/2} <= 2|G|_0, we get |ad^nG|_sig/n! <= 2𝔣^n|G|_0 with C_1 = 2eC.
(v) As long as the (complex time) flow stays in D_w(s-sig/2,(1-sig/2)r), the velocities of theta_i,y_i,z_x are at most |F|, r^2|F|, (r/w_x)|F|; since |F| <= sig/8, orbits starting in D_w(s-sig,(1-sig)r) exist for complex times |t| <= 2 and stay in D_w(s,r). So G∘X_F^t = sum_n t^n ad^nG/n! for |t| <= 1 on this domain, and the estimates follow by summation (for the last one: int_0^1 t^n/n! dt = 1/(n+1)!). []

## 3. One KAM step in a finite box

Data: a finite set Lam in Z^d, S in Lam with |S| = b, 𝒳 := Lam\S, H_0 := H_𝒳 with eigenvalues E_n and a real orthonormal eigenbasis psi_n, and sites x_n with
(3.1) |psi_n(x)| <= C_psi e^{-4|x-x_n|};
a weight w(x) = exp(a dist(x,S)), 0 < a <= 1; a set Pi in I^b of parameters xi. H_0 does not depend on xi. Let
 𝒩 = omega(xi).y + <z,(H_0+M(xi))z>, M real symmetric,
(N1) if xi, xi' in Pi differ only in the coordinate xi_i, then sum_l |(omega_l-xi_l)(xi)-(omega_l-xi_l)(xi')| <= |xi_i-xi_i'|/8 and ||M(xi)-M(xi')||_{op} <= |xi_i-xi_i'|/8;
(N2) |omega_l-xi_l|^* <= 1, w_xw_{x'}|M_{xx'}|^* <= 1.
Let P be real, gauge invariant with real coefficients. We write |P|_{s,r} := max(|P|_{s,r,1}, |P|_{s,r,w}). Q is a number >= 2 with Q >= 1+b+2|Lam|+C_psi+|I|.

**Proposition 6.** There is a constant kap_0 (depending only on d) such that the following is true. Let 1/2 <= s <= 1, 0 < r <= 1, 0 < sig <= 1/4,
 |P|_{s,r} <= e <= (sig/Q)^{kap_0}, K := sig^{-1}log(1/e), gam := e^{1/100}, eta := e^{0.3}.
There is a set Pi_+ in Pi, relatively closed, with
(3.2) |Pi \ Pi_+| <= 84 |Lam|^2 (2K+1)^b gam |I|^{b-1},
and for xi in Pi_+ there is a real gauge invariant F (of degree <= 2 in the sense above) with |F|_{s,r} <= e^{0.9}, Q^{kap_0/100}|F|_{s,r} <= e^{0.8}, and such that (𝒩+P)∘X_F^1 = const + 𝒩_+ + P_+ with
 𝒩_+ = omega_+.y + <z,(H_0+M_+)z>, |omega_{+,l}-omega_l|^* <= e, w_xw_{x'}|(M_+-M)_{xx'}|^* <= e, |P_+|_{s-sig,eta r} <= e^{5/4}.
On Pi_+: |k.omega| >= gam for 0 < |k| <= K.

Proof. *Homological equation.* Let R be the sum of the terms of P with degree <= 2 and |k| <= K, [R] the sum of its terms with k = 0. By (2.1), [R] = const + omega^.y + <z,M^ z>. We solve {𝒩,F} + R = [R]. Let A = H_0+M. As {𝒩,F} = -omega.F_theta + i sum_x((Az)_x F_{z_x} - (A conj z)_x F_{conj z_x}), the equation splits, for every k with 0 < |k| <= K, into (up to factors ±i, and with F_k := 0 for k = 0)
 (k.omega) F_k = R_k for the terms without z (coefficients of 1 and of y_i),
 (-k.omega + s_1 A) g = Y for the terms g.z (s_1 = 1), g.conj z (s_1 = -1),
 -k.omega B + s_1 AB + s_2 BA = Y for the quadratic terms (z,Bz), (z,B conj z), (conj z,B conj z), s_1,s_2 in {1,-1}; here (a,b) = sum a_xb_x.
*Small divisors.* Let mu_1 <= mu_2 <= ... be the eigenvalues of A, E_1 <= E_2 <= ... those of H_0. Pi_+ is the set of xi in Pi with
(3.3) |k.omega| >= gam, |k.omega+s_1 nu| >= gam, |k.omega+s_1 nu+s_2 nu'| >= gam for 0 < |k| <= K, s_1,s_2 = ±1, nu, nu' in {mu_a} u {E_n}.
These are at most 21|Lam|^2 functions for each k. Let d(xi) be one of them, and |k_i| = max_l|k_l| >= 1. If only xi_i changes, by Delta, then k.xi changes by k_i Delta, k.(omega-xi) by at most |k_i||Delta|/8 (N1), each mu_a by at most |Delta|/8 (Weyl's inequality and (N1)), and E_n does not change. So d changes by at least (7/8)|k_i||Delta|-(1/4)|Delta| >= (5/8)|Delta|. Hence {xi_i : |d| < gam} (other coordinates fixed) has diameter <= 4gam. Fubini gives (3.2).
*Weighted bounds.* Let D_k be the maximum of r^{-2}|R_k|^* (term 1), |R_k|^* (terms y_i), r^{-1}w_x|Y_x|^*, w_xw_{x'}|Y_{xx'}|^* over all terms of R with this k (k != 0). Because P_{theta_i} contains the factor k_i, and by the definition of the norm, sum_k D_k e^{s|k|} <= CQ^2 e. We show that the corresponding maximum for F_k is at most K Q^C gam^{-6}D_k.
We use: w_x <= w_{x'}e^{|x-x'|}. Let w_n := w(x_n). If w_x|Y_x| <= D for all x, then by (3.1) w_n|<psi_n,Y>| <= Q^C D for all n; conversely, if w_n|<psi_n,g>| <= D for all n, then w_x|g_x| <= Q^C D for all x; in the same way for matrices with weights w_xw_{x'} and w_nw_m. By (N2), w_n||M psi_n|| <= Q^C, and |(Mg)_x| <= w_x^{-1}Q||g||.
 Vectors: ||g|| <= gam^{-1}||Y|| <= gam^{-1}Q D. (-k.omega+s_1E_n)<psi_n,g> = <psi_n,Y> - s_1<psi_n,Mg>. So w_n|<psi_n,g>| <= gam^{-1}(Q^C D+Q^C||g||) <= Q^C gam^{-2}D.
 Matrices: (1) in the eigenbasis of A we see ||B||_{HS} <= gam^{-1}||Y||_{HS} <= gam^{-1}QD. (2) (-k.omega+s_2E_m+s_1A)B psi_m = Y psi_m - s_2 BM psi_m, so w_m||B psi_m|| <= gam^{-1}(Q^C D+||B||Q^C) <= Q^C gam^{-2}D. (3) In the same way w_n||B^T psi_n|| <= Q^C gam^{-2}D. (4) (-k.omega+s_1E_n+s_2E_m)(psi_n,B psi_m) = (psi_n,Y psi_m) - s_1(M psi_n,B psi_m) - s_2(B^T psi_n,M psi_m), so w_nw_m|(psi_n,B psi_m)| <= Q^C gam^{-3}D.
 Here D is the bound for the weighted entries of Y. For the Lipschitz constants take the difference of the equations at xi and xi': for matrices, with B' = B(xi'),
 -k.omega dB + s_1 A dB + s_2 dB A = dY + (k.d omega)B' - s_1 (dM)B' - s_2 B'dM.
 By (N2) the right side has weighted entries <= Q^C K gam^{-3}D|xi-xi'|, and the previous argument gives Q^C K gam^{-6}D|xi-xi'| for dB. The other terms are treated in the same way.
Since F has degree <= 2 and |k| <= K, we get |F|_{s,r,1}, |F|_{s,r,w} <= CKQ^2 sum_k e^{s|k|}(maximum for F_k) <= K^2 Q^C gam^{-6}e = K^2Q^C e^{0.94}. (w >= 1, so the bounds with w imply those with 1 for the coefficients of F.) If kap_0 is large, this gives the bounds stated for F. F is real because the equation has real data and a unique solution with F_0 = 0; it is gauge invariant because R is. Its coefficients are i times real numbers, so P_+ below has again real coefficients.
*The new Hamiltonian.* By Taylor's formula and {𝒩,F} = [R]-R,
 (𝒩+P)∘X_F^1 = 𝒩+[R]+P_+, P_+ = int_0^1 {(1-t)[R]+tR, F}∘X_F^t dt + (P-R)∘X_F^1.
|R|, |[R]|, |P-R| <= |P| <= e, since they are parts of the series P. By Lemma 5 (for w and for 1) and (2.2), with 𝔣 = C_1 N sig^{-2}|F|_{s,r},
 |P_+|_{s-sig,eta r} <= eta^{-2}(4𝔣e+4𝔣e) + |P-R|_{s-sig,eta r}.
P-R consists of terms with |k| > K, which give at most eta^{-2}e^{-sig K}e = eta^{-2}e^2, and of terms of degree >= 3, which give at most eta e. So |P_+| <= 8e^{-0.6}C_1Q sig^{-2}K^2Q^C e^{1.94} + e^{1.4} + e^{1.3} <= e^{1.25}, if kap_0 is large. The statements on omega_+ = omega+omega^ and M_+ = M+M^ follow from |P| <= e. []

[END OF MESSAGE 2 of 4]

[MESSAGE 3 of 4 — Sections 4 and 5: the scheme, probability, convergence, end of the proof of Theorems A and B. G* = set of good energies of Section 1.]

## 4. The scheme

**Scales.** L is a large integer (the only large parameter; L_0 denotes lower bounds for L which depend on d,D_0,V_*,p,lam,eps). R_0 = L, R_m = R_{m-1}^2 = L^{2^m}; Lam_0 = empty, Lam_m = B(0,R_m) for m >= 1, Lam_m^+ = B(0,R_m+1). Number of modes in stage m: b_m = m for Theorem A, b_m = min(m,b) for Theorem B. Further, with kap_1, kap depending only on d (kap_1 first, then kap),
 a_m = 1/2+2^{-m-1}, s_m = 3/4+2^{-m-2} (m >= 0), sig_m = 2^{-m-6}, Q_m = R_m^{kap_1}, e_m = R_m^{-kap b_m},
 e_{m,nu} = e_m^{(5/4)^nu}, n_m = min{nu : e_{m,nu} <= e_{m+1}^2}.
As e_m^8 <= e_{m+1}^2 (b_{m+1} <= 2b_m), we have 1 <= n_m <= 10, and e_{m+1}^{2.5} < e_{m,n_m} <= e_{m+1}^2. Radii: r_1 = e_1^2, r_{m,0} = r_m, r_{m,nu+1} = e_{m,nu}^{0.3} r_{m,nu}, r_{m+1} = r_{m,n_m} = r_m (e_{m,n_m}/e_m)^{1.2}. Since e_{m+1} <= e_m^2, induction gives
(4.1) e_m^6 <= r_m <= e_m^{1.8}.
Amplitudes: rho_m = tau_m r_m^{4/3}, with arbitrary numbers tau_m in [1,2]. Note that s_{m-1}-s_m = 16 sig_m >= n_m sig_m. All quantities R_m^C, Q_m^C, e_m^{-C}, e_{m+1}^{-C} are at most exp(C' m log R_{m-1}), so for L >= L_0 they are negligible against exp(-R_{m-1}) and exp(-2^{-m-3}R_m); this is used below without comment.

**Sites.** For i = 1,2,... (i <= b in Theorem B) the candidates for j_i are 10kR_{i-1}e_1, k = 1,...,N_i := [R_{i-1}/40] (e_1 = first unit vector). j_i is the first candidate which is good at scale R_{i-1} (Section 1). B_i := B(j_i,R_{i-1}), B_i' = B_i\{j_i}, S_m = {j_1,...,j_{b_m}}, S = union of the S_m. For any choice of candidates: |j_i| <= R_i/4, B_i is in Lam_i, dist(B_i,Lam_{i-1}^+) >= 7R_{i-1} (i >= 2), and
(4.2) dist(x,S_{m'}) = dist(x,S_m) if x in Lam_m^+, m' >= m >= 1; dist(x,S_m) = |x-j_i| if dist(x,B_i) <= 1, i <= b_m.
(If x in Lam_m^+ and i > m then |x-j_i| >= 10R_m-R_m-1, but dist(x,S_m) <= |x|+|j_1| <= 2R_m. The second statement is similar.)
Weights: w_m(x) = exp(a_m dist(x,S_m)). By (4.2), on Lam_m^+ we have w_{m+1} = w_m^{t}, t = a_{m+1}/a_m < 1.

**Parameters.** Consider first a fixed (deterministic) choice of candidates j_1,j_2,... Let G*_i in I be the set G* of Section 1 for j = j_i, l = R_{i-1}; it depends only on V_{B_i'}. The functions v_i := v_{j_i}, c_i, f^{(i)}, phi^{(i)}, U^{(i)}, M^{[i]} := M^{[j_i]} are functions of xi_i in G*_i. If all j_i are good, then xi_i := v_i^{-1}(V_{j_i}) is defined. We regard V off S as fixed and xi as parameter. *The operators H_{Lam_m\S_m} do not depend on xi.*

**Opening maps.** If b_m = b_{m-1}+1 (then b_m = m), O_m maps (theta,y,z) in T^m x R^m x C^{Z^d\S_m} to (theta_1..theta_{m-1}, y_1..y_{m-1}, z^) with z^_x = z_x for x not in B_m,
 z^|_{B_m} = (rho_m+y_m)^{1/2}e^{-i theta_m} phi^{(m)} + U^{(m)}(z|_{B_m'}).
By Lemma 4 and Section 2, O_m is canonical and commutes with the gauge transformations. If b_m = b_{m-1}, then O_m = id. For Y in Z^d let 𝓗_Y(z) = <z_Y,H_Y z_Y>+sum_{x in Y} g(|z_x|^2), and Gam_m = 2 eps Re sum conj(z_x) z_{x'}, the sum over x in Lam_m, x' not in Lam_m, |x-x'| = 1.

**Induction hypothesis (I_m), m >= 1.** There are a set Pi_m in G*_1 x...x G*_{b_m}, and for xi in Pi_m a canonical, gauge equivariant map Psi_m^0 with
(4.3) 𝓗∘Psi_m^0 = const + omega^{(m)}.y + <z,(H_{Lam_m\S_m}+M^{(m)})z> + P_m + Gam_m + 𝓗_{Lam_m^c},
M^{(m)} is a real symmetric matrix on Lam_m\S_m; P_m depends on theta,y and z_x, x in Lam_m\S_m, is real, gauge invariant with real coefficients, and |P_m|_{s_{m-1},r_m,w} <= e_m for w = 1 and w = w_m. Moreover omega^{(m)}-xi = sum of the omega^, M^{(m)} = M^{[1]}+...+M^{[b_m]}+ sum of the M^, where omega^, M^ are the changes made in all the KAM steps of the stages m' < m.

**Lemma 7 (opening).** Let b_m = m. For L >= L_0 the function P_m^{op} := T_m + Y_m + sum_{x in Lam_m\(Lam_{m-1} u B_m)} g(|z_x|^2), where Y_m = sum_{x in B_m} g(|z^_x|^2) and
 T_m = 2 eps Re sum_{x in B_m, x' not in B_m, |x-x'|=1} conj( zeta phi_x - (c^2/(1+c))<f,z>f_x ) z_{x'}, zeta = (rho_m+y_m)^{1/2}e^{-i theta_m},
(index m omitted at phi,f,c) satisfies |P_m^{op}|_{s_{m-1},r_m,w} <= e_m/2 for w = 1 and w = w_m.

Proof. Write r = r_m, rho = rho_m, j = j_m, l = R_{m-1}; || || is the norm with s_{m-1} <= 1, r, w. By (4.2) w(x) <= e^{|x-j|} on B_m and w(x') <= e^{l+1} for the x' above. As r^2 <= rho^{3/2} <= rho/2, the power series of (rho+y_m)^{1/2} gives ||zeta|| <= 6rho^{1/2}, ||d zeta/dy_m|| <= 3rho^{-1/2}. By Lemma 3(a) |phi_x|^* <= 2e^{-6|x-j|}, |f_x|^* <= e^{-6|x-j|}. Thus ||<f,z>|| <= Cr.
T_m: x runs over sites with |x-j| = l, so every term contains the factor e^{-6l}; the four parts of | | are bounded by R_m^C(rho^{1/2}r^{-1}+1)e^{-6l}e^{l+1} <= R_m^C r^{-1/3}e^{-5l} <= e_m/8, by (4.1).
Y_m: put v_x = z^_x = zeta phi_x + h_x, h = U^{(m)}z. By Lemma 4, ||h_x|| <= Cr/w(x), so ||v_x||, ||conj v_x|| <= A_x := C(rho^{1/2}e^{-6|x-j|}+r/w(x)), and w(x)A_x <= C rho^{1/2}. g(|v|^2) = lam (v conj v)^{p+1}/(p+1).
 ||d Y_m/dy_m|| <= C|lam| sum_x A_x^{2p+1}rho^{-1/2}e^{-6|x-j|} <= C|lam|rho^p.
 |zeta|^2 = rho+y_m does not depend on theta, so d|v_x|^2/dtheta_m = d(2Re zeta phi_x conj h_x)/dtheta_m has norm <= C rho^{1/2}e^{-6|x-j|}r, and r^{-2}||dY_m/dtheta_m|| <= C|lam|r^{-2}rho^p rho^{1/2}r = C|lam|rho^{p+1/2}r^{-1}.
 |d_{x_1}v_x|^* <= delta_{x x_1}+C e^{-6|x-j|-6|x_1-j|}. So r^{-1}w(x_1)||d_{x_1}Y_m|| <= C|lam|r^{-1}(w(x_1)A_{x_1}^{2p+1}+rho^{p+1/2}) <= C|lam|rho^{p+1/2}r^{-1}, and w(x_1)w(x_2)||d_{x_1}d_{x_2}Y_m|| <= C|lam|(delta_{x_1x_2} w(x_1)^2A_{x_1}^{2p} + rho^p) <= C|lam|rho^p.
 As rho^{1/2}r^{-1} <= 2rho^{-1/4}: |Y_m| <= C|lam|rho^{p-1/4} <= C|lam|rho^{3/4} <= C|lam|r <= C|lam|e_m^{1.8} <= e_m/8.
The remaining terms give at most C|lam|r^{2p} <= e_m/8. []

**(I_1).** Put Psi_1^0 = O_1, Pi_1 = G*_1, omega^{(1)} = xi_1, M^{(1)} = M^{[1]}, P_1 = P_1^{op}. By Lemma 4, <u,Hu> = xi_1(rho_1+y_1)+<z,(H_{Z^d\S_1}+M^{[1]})z>+T_1. This is (4.3), and Lemma 7 gives the estimate.

**Stage m.** Assume (I_m), and that (3.1) holds for H_{Lam_m\S_m} with
(4.4) C_psi = (1+D_0|I|)|Lam_m|^{5/2}R_m^2.
We apply Proposition 6 n_m times (nu = 0,...,n_m-1) with Lam = Lam_m, S = S_m, w = w_m, Q = Q_m, sig = sig_m, e = e_{m,nu}, r = r_{m,nu}, s = s_{m-1}-nu sig_m, to the part of (4.3) that contains only the variables in Lam_m. We choose kap_1 such that Q_m satisfies the condition in Section 3 also with Lam_m^+ in place of Lam_m, and kap >= kap_0(kap_1+1); then e_m <= (sig_m/Q_m)^{kap_0}. Conditions (N1), (N2): the matrices M^{[i]} have disjoint supports B_i' x B_i', M^{[i]} depends only on xi_i, and by Lemma 4 their contributions to the left sides of (N1), (N2) are at most C|eps|^{3/2} times the allowed quantities (w_m(x) <= e^{|x-j_i|} on B_i); all previous changes omega^, M^ contribute at most sum_{m'} 10 Q_{m'}e_{m'} (note that w_m <= w_{m'} on Lam_{m'} for m' <= m), which is small for L >= L_0. So (N1), (N2) hold if |eps| <= eps_0 and L >= L_0. We obtain a set Pi_m^+ in Pi_m, functions F_{m,nu}, the map Phi^{(m)} = X^1_{F_{m,0}}∘...∘X^1_{F_{m,n_m-1}} and on Pi_m^+
 (the part of (4.3) in Lam_m)∘Phi^{(m)} = const + omega^{m,fin}.y + <z,(H_{Lam_m\S_m}+M^{m,fin})z> + P_m^{fin}, |P_m^{fin}|_{s_m,r_{m+1},w} <= e_{m,n_m} <= e_{m+1}^2 for w = 1, w_m,
(4.5) |Pi_m\Pi_m^+| <= sum_{nu<10} 84|Lam_m|^2(2K_{m,nu}+1)^{b_m}e_{m,nu}^{1/100}|I|^{b_m-1}, K_{m,nu} = sig_m^{-1}log(1/e_{m,nu}).
Phi^{(m)} does not act on z_x, x not in Lam_m, and does not change 𝓗_{Lam_m^c}.

**Lemma 8 (boundary terms).** For L >= L_0: Gam_m∘Phi^{(m)} = Gam_m + P_m^{bd}, where P_m^{bd} depends on theta,y and z_x, x in Lam_m^+\S_m, and |P_m^{bd}|_{s_m,r_{m+1},w} <= e_{m+1}^2 for w = 1 and w = w_{m+1}.

Proof. Let F = F_{m,nu}, r' = r_{m,nu}, s' = s_{m-1}-nu sig_m, 𝔭 := max(|F|_{s',r',1},|F|_{s',r',w_m}); so Q_m^{kap_0/100}𝔭 <= 1. We have
 {Gam_m,F} = -i eps sum (conj(z_{x'}) F_{conj z_x} - z_{x'}F_{z_x}), the sum over x in Lam_m, x' not in Lam_m, |x-x'| = 1.
F has degree <= 2. Hence {Gam_m,F} is a sum of terms z_{x'}^± (coefficient, a function of theta, of size <= |eps|r'𝔭/w_m(x)) and z_{x'}^± z_{x_1}^±, x_1 in Lam_m (coefficient <= |eps|𝔭/(w_m(x)w_m(x_1))), with |k| <= K_{m,nu}. Let w = 1 or w = w_{m+1}; then w <= w_m on Lam_m. We insert this in the definition of | | and find
 |{Gam_m,F}|_{s',r',w} <= C K_{m,nu}|Lam_m^+|^2 𝔭 max w(x')/w_m(x) <= max w(x')/w_m(x)
if kap_0 is large. Here |x| = R_m, so dist(x,S_m) >= 3R_m/4, dist(x',S_{m+1}) <= dist(x,S_m)+1, and a_m-a_{m+1} = 2^{-m-2}. So the last maximum is at most e*exp(-2^{-m-2}(3/4)R_m) <= vth_m := exp(-2^{-m-3}R_m).
By (2.3) |F|_{s',r',w} <= 𝔭 for our w, and Lemma 5 can be applied with 𝒳 = Lam_m^+\S_m. We have Gam_m∘X_F^1-Gam_m = int_0^1{Gam_m,F}∘X_F^t dt. Let P_{(nu)} be defined by Gam_m∘X^1_{F_{m,0}}∘...∘X^1_{F_{m,nu-1}} = Gam_m+P_{(nu)}. Then P_{(nu+1)} = P_{(nu)}∘X_F^1+(Gam_m∘X_F^1-Gam_m), so by Lemma 5 and (2.2), with the norms at (s_{m-1}-nu sig_m, r_{m,nu}),
 |P_{(nu+1)}| <= 4(r_{m,nu}/r_{m,nu+1})^2 (|P_{(nu)}|+vth_m).
After n_m <= 10 steps |P_m^{bd}| <= 10*4^{10}(r_m/r_{m+1})^2 vth_m <= 10*4^{10}e_{m+1}^{-12}vth_m <= e_{m+1}^2. []

**(I_m) => (I_{m+1}).** Put Psi_{m+1}^0 = Psi_m^0∘Phi^{(m)}∘O_{m+1}; Pi_{m+1} = Pi_m^+ x G*_{m+1}, omega^{(m+1)} = (omega^{m,fin},xi_{m+1}), M^{(m+1)} = M^{m,fin}+M^{[m+1]} if b_{m+1} = b_m+1, and Pi_{m+1} = Pi_m^+ etc. otherwise. Before O_{m+1} the quadratic terms in z are <z,(H_{Z^d\S_m}+M^{m,fin})z>. B_{m+1} does not meet Lam_m^+, so O_{m+1} changes neither P_m^{fin}, P_m^{bd} nor M^{m,fin}, and by Lemma 4 these quadratic terms become xi_{m+1}(rho_{m+1}+y_{m+1})+<z,(H_{Z^d\S_{m+1}}+M^{(m+1)})z>+T_{m+1}. So (4.3) holds for m+1 with P_{m+1} = P_m^{fin}+P_m^{bd}+P_{m+1}^{op} (in the other case P_{m+1} = P_m^{fin}+P_m^{bd}+sum_{x in Lam_{m+1}\Lam_m}g(|z_x|^2)). By (2.3) and (4.2), |P_m^{fin}|_{s_m,r_{m+1},w_{m+1}} <= e_{m+1}^2. With Lemmas 7 and 8 |P_{m+1}|_{s_m,r_{m+1},w} <= 2e_{m+1}^2+e_{m+1}/2 <= e_{m+1} for w = 1, w_{m+1}. []

**Proposition 9 (probability).** Let |eps| <= eps_0, L >= L_0. For every fixed tau in [1,2]^N, with probability >= 1-C/L the following is true: j_1,j_2,... exist, and with these sites and tau all stages m = 1,2,... can be carried out for the parameter xi = (v_i^{-1}(V_{j_i})), i.e. (xi_1..xi_{b_m}) in Pi_m^+ for all m.

Proof. (F1) For fixed i the balls B(10kR_{i-1}e_1,R_{i-1}), k <= N_i, are disjoint, so the events "k-th candidate is good" are independent, with probability >= 1/2 (Lemma 3). So j_i does not exist with probability <= 2^{-N_i}; the sum over i is <= 1/L.
(F2) The number of possible sets S_m is <= N_1...N_{b_m} <= L^{1+2+...+2^{m-1}} <= R_m. For each of them, (3.1) for H_{Lam_m\S_m} with (4.4) fails with probability <= R_m^{-2} (Lemma 2). The sum over all S_m and m is <= sum R_m^{-1} <= 2/L.
(F3) Fix a possible S_m. Condition on V off S_m (such that (3.1),(4.4) hold for the stages <= m; this depends only on V off S_m). By Lemma 3(c), applied to the independent variables V_{j_i}, i <= b_m, the probability that j_1..j_{b_m} are good, xi in Pi_m, but xi not in Pi_m^+, is at most (2D_0)^{b_m}|Pi_m\Pi_m^+|. For L >= L_0, 2K_{m,nu}+1 <= 2^{m+7}*8 kap m log R_m+1 <= R_m. So by (4.5) this probability is at most R_m^{C b_m}e_m^{1/100} = R_m^{(C-kap/100)b_m} <= R_m^{-2}, if kap is large (depending on d; the factors (2D_0)^{b_m}|I|^{b_m} are <= R_m^{b_m} for L >= L_0). The sum over the at most R_m sets S_m and over m is <= 2/L.
If none of these events happens, then the construction works for the sites j_i that were actually chosen. (All sets are given by countably many inequalities between measurable functions of V, xi and tau.) []

## 5. Proof of the theorems

Let L >= L_0 and let V, tau be such that all stages can be carried out. S = {j_i}. We use the single weight w(x) := exp(dist(x,S)/2). By (4.2), on Lam_m^+ it is a power w_m^t, t = 1/(2a_m) < 1, and also a power w_{m+1}^{t'}, t' < 1. So by (2.3) *all estimates of Section 4 hold with this w.* In particular |F_{m,nu}|_{.,.,w} <= e_{m,nu}^{0.9}, and by Lemma 5 Phi^{(m)} maps D_w(s_m,r_{m+1}) into D_w(s_{m-1},r_m) and moves theta_i, y_i, z_x by at most dd_m, r_m^2 dd_m, (r_m/w(x))dd_m, where dd_m := 2e_m^{0.9} (only variables of Lam_m^+ are considered in D_w). Let Psi_m = Psi_m^0∘Phi^{(m)} = O_1∘Phi^{(1)}∘...∘O_m∘Phi^{(m)}, and
 A_x := C_2(rho_m^{1/2}e^{-6|x-j_m|}+r_m e^{-|x-j_m|/2}) for x in B_m, A_x := r_m/w(x) for x in Lam_m\(Lam_{m-1} u B_m) (B_m := empty if no mode is opened in stage m).

(5.1) If x in Lam_m\Lam_{m-1} and m' >= m, then |(Psi_{m'})_x| <= A_x on D_w(s_{m'},r_{m'+1}).
Indeed the maps O_i, Phi^{(i)} with i < m do not act on the variable with index x. So (Psi_{m'})_x = (O_m∘Phi^{(m)}∘O_{m+1}∘...∘Phi^{(m')})_x. O_{i+1} does not change the variables of stage i in Lam_i^+, so Phi^{(m)}∘O_{m+1}∘... takes values in D_w(s_{m-1},r_m), and (5.1) follows from the definition of O_m (as in the proof of Lemma 7).
By (4.1), sum_x A_x^2 <= sum_m (C rho_m + |Lam_m|r_m^2) < infinity, and this tends to 0 as L -> infinity.

**Convergence.** Let U_m(theta) := Psi_m(theta,0,0) for |Im theta_i| < s_m, i <= b_m; (U_m)_x = 0 for x not in Lam_m. We claim, for |Im theta_i| <= 1/2,
(5.2) |U_{m+1}(theta)_x-U_m(theta)_x| <= 8 dd_{m+1} A_x for x in Lam_m, |U_{m+1}(theta)_x| <= A_x for x in Lam_{m+1}\Lam_m.
The second part is (5.1). For the first let (theta',y',z') be the stage m part of O_{m+1}(Phi^{(m+1)}(theta,0,0)): |theta_i'-theta_i| <= dd_{m+1}, |y_i'| <= r_{m+1}^2dd_{m+1}, |z_x'| <= (r_{m+1}/w(x))dd_{m+1}. The function h(t) = Psi_m((1-t)(theta,0,0)+t(theta',y',z'))_x is analytic and bounded by A_x for |t| <= 1/(4dd_{m+1}), because 1/2+1/4 <= s_m; so |h(1)-h(0)| <= 8dd_{m+1}A_x by Cauchy's estimate.
So U_m converges, uniformly in theta in T^N (T^b for Theorem B) in the norm of l^2, to a continuous map U with |U(theta)_x| <= A_x. In Theorem B it converges uniformly for |Im theta_i| <= 1/2, so U is real analytic, and A_x <= C e^{-dist(x,S)/2} <= C'e^{-|x|/2}. In Theorem A, for x in Lam_m\Lam_{m-1}, A_x <= C(rho_m^{1/2}+r_m) <= C e_m^{1.2} = C R_m^{-1.2 kap m} <= C(1+|x|)^{-kap m}; since m -> infinity as |x| -> infinity, sup_x (1+|x|)^K A_x < infinity for every K.

**Equation.** Let omega^m := omega^{m,fin}. Then omega^m -> omega, |omega_i-xi_i| <= sum_m 10e_m <= |eps|/2 for L >= L_0 and |xi_i-V_{j_i}| <= C|eps|^{3/2} <= |eps|/2. We have 𝓗∘Psi_m = const+omega^m.y+<z,(..)z>+P'+Gam_m+𝓗_{Lam_m^c}, P' = P_m^{fin}+P_m^{bd}, with |P'|_{s_m,r_{m+1},w} <= 2e_{m+1}^2 =: e'. At (theta,0,0) the gradient of all terms except omega^m.y and P' is zero. As Psi_m is canonical (it is the identity for all but finitely many variables),
 X_𝓗(U_m(theta)) = DPsi_m(theta,0,0)(omega^m,0,0) + DPsi_m(theta,0,0)X_{P'}(theta,0,0) = sum_i omega^m_i dU_m/dtheta_i + E_m(theta).
The components of X_{P'} are at most e', r_{m+1}^2e', (r_{m+1}/w(x))e'. As above by Cauchy's estimate in t for Psi_m((theta,0,0)+tX_{P'}), |t| < 1/(2e'): |E_m(theta)_x| <= 2e'A_x for x in Lam_m, <= r_{m+1}e' for x in Lam_m^+\Lam_m, and 0 otherwise. So sup_theta||E_m(theta)||_{l^2} -> 0. Hence u_m(t) := U_m(theta+t omega^m) satisfies u_m(t)-u_m(0) = int_0^t (X_𝓗(u_m)-E_m)dt', X_𝓗(u) = -i(eps Delta u+Vu+lam|u|^{2p}u), which is locally Lipschitz on l^2. Since U_m -> U uniformly, U is continuous on the compact group and omega^m_i -> omega_i, u_m(t) -> u(t) = U(theta+t omega) locally uniformly in t. So u is a C^1 solution of (1).

**Independence of the frequencies.** Let k != 0 be an integer vector supported in {1,...,n}. Take m with b_m >= n and |k| <= K_{m,0} = sig_m^{-1}log(1/e_m). In the first step of stage m we have |k.omega^{(m)}| >= e_m^{1/100}, and all later changes of the omega_i are at most 20e_m. So |k.omega| >= e_m^{1/100}-20K_{m,0}e_m > 0.

**Coefficients; injectivity.** At x = j_i, Psi_i^0 is given by O_i, so U_i(theta)_{j_i} = c_i((rho_i+y')^{1/2}e^{-i theta_i'}-<f^{(i)},z'>) with |theta_i'-theta_i| <= dd_i, |y'| <= r_i^2dd_i, |z_x'| <= r_i dd_i. With (5.2) and A_{j_i} <= C rho_i^{1/2} we get U(theta)_{j_i} = rho_i^{1/2}(c_ie^{-i theta_i}+h_i(theta)), h_i = sum_{m>=i}h_{i,m}, where h_{i,m} depends only on theta_l, l <= b_m, is analytic for |Im theta_l| < 1/2 and |h_{i,m}| <= C dd_m there. So for L >= L_0 |h_i| <= 1/100, and by Cauchy's estimate, with |.|_T the distance on T,
(5.3) |h_i(theta)-h_i(theta')| <= C sum_{m>=i} m dd_m sup_l|theta_l-theta_l'|_T <= (1/100) sup_l |theta_l-theta_l'|_T.
If U(theta) = U(theta') and M := sup_l|theta_l-theta_l'|_T > 0, take i with |theta_i-theta_i'|_T >= M/2. Then c_i|e^{-i theta_i}-e^{-i theta_i'}| >= (9/10)(2/pi)(M/2) > M/100, a contradiction to (5.3). So U is injective, and a homeomorphism onto its image. By Kronecker's theorem {theta+t omega} is dense and equidistributed in T^N. So the closure of the orbit is U(T^N), u is Bohr almost periodic (U is continuous on the compact group T^N), and
 lim (1/T)int_0^T u_{j_i}(t)e^{i omega_i t}dt = e^{-i theta_i} int_{T^N} U(theta')_{j_i}e^{i theta_i'}dtheta' , which has modulus >= rho_i^{1/2}(9/10-1/100) > 0.
If u were quasi-periodic, its frequency module would be finitely generated; but it contains the infinitely many rationally independent numbers omega_i.

**Almost every V, most amplitudes.** Take L = L_n = 4^n, n >= n_0. By Proposition 9 the scheme with L_n and tau = (1,1,...) works with probability >= 1-C4^{-n}; so for almost every V it works for all large n. This gives (a), (b), and (c) because sum_x A_x^2 -> 0 as L -> infinity. For (d) let mu be the product Lebesgue measure on [1,2]^N and T_n(V) the set of the tau for which the scheme with L_n works. By Proposition 9 and Fubini, E mu([1,2]^N\T_n(V)) <= C4^{-n}, so P(mu([1,2]^N\T_n(V)) > 2^{-n}) <= C2^{-n}, and by Borel-Cantelli, for almost every V, mu(T_n(V)) >= 1-2^{-n} for all large n. The sites j_i and the numbers rho_i^0 = r_i^{4/3} depend on V and n, but not on tau. []

[END OF MESSAGE 3 of 4]

[MESSAGE 4 of 4 — constants, sources, comparison, comments on your sketch]

## 6. Dependence of the constants

- eps_0 depends only on d, D_0, V_*: it must give q = 2d(1+4D_0)|eps|^{1/2} <= e^{-5}, C|eps|^{1/8} <= 1/2 (good sites have probability >= 1/2) and C|eps|^{3/2} <= 1/100 (twist, (N1), (N2)). It does not depend on lam, p or the number b of frequencies.
- kap_0, kap_1, kap depend only on d. L_0 depends on d, D_0, V_*, p, lam, eps (not on b). The only large parameter is L; P(scheme fails) <= C/L.
- Actions: e_m^8 <= rho_m <= 2e_m^{2.4}, e_m = L^{-kap m 2^m}; sites: 10R_{m-1} <= |j_m| <= R_m/4, R_m = L^{2^m}. So rho_m is smaller than any power of |j_m|, but it is not exponentially small in |j_m| (log(1/rho_m) is of the order log|j_m| * loglog|j_m|).
- Smallness of the solution replaces a small coupling constant. For a.e. V there are uncountably many almost-periodic solutions accumulating at 0: tau -> (Fourier-Bohr coefficients at omega_i) = rho_i^{1/2}(c_i+O(dd_i)) with dd_i -> 0, and a set of positive product measure cannot be covered by countably many sets on which all tau_i are fixed up to O(dd_i).

## 7. Sources and comparison

Read in the text:
- Bourgain-Wang, JEMS 10 (2008) 1-45 (arXiv:0805.4632), introduction and theorem. Theorem: j_1..j_nu fixed, finitely many frequencies, probability -> 1 as eps+delta -> 0, parameters V_{j_k}. End of Section 1: "the present method, as it stands, does not yet extend to a construction of almost-periodic solutions ... In order to construct almost-periodic solutions, we will need more information on the spectrum of the linear operator H"; and the remark "no Diophantine property of the eigenvalues seems to be known at present. So a possible extension of the standard KAM method, as outlined in, e.g., [FSW] is not feasible." Theorem A answers this for small |eps| and every d. The way out: use V at the excited sites as parameters also for infinitely many modes, and open the modes one at a time in growing boxes; then no Diophantine property of the spectrum is needed. In Theorem B new compared with [BW]: eps_0 does not depend on the number of frequencies, and the statement is for a.e. V (small amplitudes instead of small eps+delta). But there the sites are arbitrary, here they are chosen depending on V (for given sites see the end).
- W. Liu, W.-M. Wang, CMP 405 (2024) (arXiv:2201.00173), Theorem 1.1: d = 1, any disorder, b finite, V in a set of probability >= 1-eps', amplitudes in a subset of [1,2]^b of measure >= 1-exp(-|log delta|^{1/2}). Finitely many frequencies. Not covered by my method: large eps in d = 1.
- Hu-Sun, arXiv:2603.09243 (2026): finite b, random potential plus Stark term; they write that "the existence of time almost-periodic localized states could then also be investigated", i.e. it was open for them.
- Shi-Wang, arXiv:2405.17513 (Forum Math. Sigma 2026), Theorem 1.1: quasi-periodic potential, finite b. W.-M. Wang, Canad. Math. Bull. 2026 (doi 10.4153/S0008439526102884), Theorem 1.1: random V, solutions of order one, finite b. Geng-You-Zhao, GAFA 24 (2014), Theorem 1: d = 1, quasi-periodic potential, finite b.
- Johansson-Kopidakis-Aubry, arXiv:1007.1912: empirical and numerical evidence for infinite dimensional tori in the random DNLS; they say that Froehlich-Spencer-Wayne proved the existence of such tori "only in a special family of modified random DNLS-type systems not including" the equation with hopping. Theorem A proves the existence of such tori (not that they have positive measure in the set of initial data).
Known to me only through abstracts and quotations in the papers above: Froehlich-Spencer-Wayne, J. Stat. Phys. 42 (1986) 247 and Poeschel, CMP 127 (1990) 351: infinite dimensional tori for perturbations, of short range and of higher order, of integrable systems, i.e. without the quadratic hopping term. Poeschel, ETDS 22 (2002) 1537 (abstract): almost-periodic solutions for an NLS on a finite interval, for almost all potentials, by iterating a KAM theorem about quasi-periodic solutions. The idea to open the modes one after the other with rapidly decreasing amplitudes comes from there (and from Bourgain, GAFA 6 (1996), quoted in [BW]). There the linear operator has discrete spectrum with known asymptotics and is diagonal for the unperturbed problem; here the spectrum is dense and the operator is not explicit. New ingredients: parameters V_{j_i} together with normal operators H_{Lam_m\S_m} that do not contain them; exact opening of a mode (Lemma 4) outside the old box; two-sided exponential weights obtained by a bootstrap (proof of Prop. 6) without diagonalizing or following the normal operator; boundary terms exp(-c R_m) against powers of R_m.
- Geng-Sun-Wang, Potential Analysis 2026 (doi 10.1007/s11118-026-10279-8), abstract only: fixed V, finitely many frequencies, hopping eps_n with |eps_n| <= eps e^{-rho|n|}.
I searched today for almost-periodic solutions / infinite dimensional tori for the random NLS with hopping and found no proof.

## 8. Comments on your sketch

1. Twist by amplitudes is not needed and would be harmful: it has the size of the actions rho_i, and the conditions that involve old and new modes would have to be of this size. With xi_i ~ V_{j_i} as parameter all frequencies move with speed 1, also for infinitely many modes.
2. Gauge invariance is used exactly as you propose (k = 0 only in conj(z_x)z_y).
3. The near/far block argument is replaced by the bootstrap (1)-(4) in the proof of Prop. 6 (it needs only lower bounds for divisors built from A and H_0), and by working in finite boxes.
4. (P4), (P6) and the new non-degeneracy statement are not needed. The case 2 omega_new - Omega_n - Omega_m is an ordinary condition with k = 2e_new, which moves with speed 2 when xi_new moves and Omega_n, Omega_m do not move.
5. The change of the normal operator from box to box is harmless: at stage m+1 all conditions are imposed again, with new smaller constants, for the new operator. Nothing about the relation of the old and new eigenvalues is used.
6. Not proved here: (i) d = 1 with arbitrary eps: the proof needs eigenfunctions with |phi(j)|^2 close to 1 for the twist and for the choice of good sites. (ii) Positive measure in the set of initial data. (iii) In Theorem B the sites are chosen (first good candidate). The version "every suitable finite set S given in advance, a.e. V, most small amplitudes" (your Theorem 1 in its literal form) is a modification in which all b modes are opened at once; I am writing it now and will send it separately.

The most delicate points for an auditor: (a) in Prop. 6 the monotonicity in xi_i (H_0 does not depend on xi, (N1)); (b) in Lemma 7 that the theta-derivative of Y_m has only the size rho^{p+1/2}r, because |zeta|^2 does not depend on theta; (c) in Lemma 8 the comparison of e_{m+1}^{-14} (a power of R_{m+1}) with exp(-2^{-m-3}R_m); (d) the conditioning in (F3).

[END OF MESSAGE 4 of 4]
