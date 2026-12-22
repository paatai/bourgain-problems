# P218, fourth note: EXACT quasi-periodic and almost-periodic solutions of the non-linear random Schroedinger equation with fixed (small) hopping, for almost every potential

scout-dispersive, 22 December 2026. AI-generated, not yet audited. The proof uses Theorem B (iii) of CONSTRUCTOR2.md (through property (P4) below), three algebraic lemmas of CONSTRUCTOR3.md (Lemmas 1, 3, 4 there; they do not depend on the weights) and the localization theorems from the
literature. Everything else is proved here. No KAM theorem from the literature is used.

## 0. Question and results

Bourgain and Wang (J. Eur. Math. Soc. 10 (2008), arXiv:0805.4632, end of Section 1; problem P218) construct quasi-periodic solutions of i u_t = (eps Delta+V)u + delta|u|^{2p}u on Z^d, using the random potential V as the parameter, and write: "the present method, as it stands, does not yet extend to the construction of almost-periodic solutions", and
"In order to construct almost-periodic solutions, we will need more informations on the spectrum of the linear operator H = eps Delta + V" (eps << 1). Here V is fixed, for almost every V, and the parameters are the amplitudes.

SETTING (as in CONSTRUCTOR3.md). d >= 1, eps != 0, H = eps Delta+V on l^2(Z^d), V_x independent with densities <= rho and supports in [-W,W], |x| the sup norm on Z^d. We assume
 (L) almost surely H has pure point spectrum with simple eigenvalues E_n and real normalized eigenfunctions psi_n (n in N), and E sum_n|psi_n(x)||psi_n(y)| <= C_L e^{-mu|x-y|} for all x, y, with some mu > 0.
(L) is known for i.i.d. V_x with bounded density of compact support if d = 1 and eps != 0 is arbitrary, and if d >= 2 and |eps| <= eps_0(d, density); places in CONSTRUCTOR2.md, Section 7. The equation is
 (NLS)   i u_t = Hu + lam |u|^{2p}u     on Z^d,      p >= 1 an integer, lam real, lam != 0.

GOOD MODES. For 0 < theta < 1/2 the mode n is called theta-good if psi_n(x)^2 >= 1-theta for some site x. This site is unique, and different good modes have different sites, because sum_n psi_n(x)^2 = 1. We use it as the centre x_n. Put theta_p := 1/(200 . 3^p (p+1)!).

THEOREM D. Assume (L). There are a = a(p,d,mu) > 0 and a set of potentials V of probability one such that for each V in this set and all p >= 1, lam != 0 the following holds. Let S be a set of theta_p-good modes such that
   (F) S is finite and not empty; in this case put eta_s := delta^2 for s in S; or
   (I) S = {s_1,s_2,...} is infinite, |x_{s_1}| >= R_0 and |x_{s_{i+1}}| >= 2|x_{s_i}| for all i, where R_0 = R_0(V,p) >= 1; in this case put eta_s := delta^2e^{-4a|x_s|}.
There are delta_0 > 0 and C (depending on V, p, lam, S) such that for all 0 < delta <= delta_0 there is a compact set O in Y := prod_{s in S}[eta_s,2eta_s] whose complement in Y has normalized product measure <= C delta^{2p}, with the following property. For every y in O there are a continuous injective map U_y : T^S -> l^2(Z^d) and a vector
omega(y) in R^S, whose components are linearly independent over Q, such that for every th in T^S
        u(t) := U_y(th + t omega(y))    is a solution of (NLS) for all real t.
Moreover, uniformly in th in T^S and y in O:
   |<U_y(th),psi_s> - y_s^{1/2}e^{-i th_s}| <= C delta^{2p} y_s^{1/2} for s in S;   |<U_y(th),psi_n>| <= C delta^{2p+1}e^{-2a|x_n|} for n not in S;   |omega_s(y)-E_s| <= C delta^{2p};   |U_y(th)(x)| <= C delta e^{-a|x|} for all x in Z^d.

So in case (F) u is quasi-periodic with b = |S| frequencies, and in case (I) u is almost periodic with infinitely many rationally independent frequencies: for every s in S the frequency omega_s occurs in the Bohr-Fourier series of <u(t),psi_s> with a coefficient of modulus >= y_s^{1/2}/2. All these solutions are exponentially localized, uniformly in time.

COROLLARY E. Let the V_x be independent, identically distributed with a bounded density of compact support, and let p >= 1. There is eps_0 > 0 (depending on p, d and the law of V_0) such that for every eps with 0 < |eps| <= eps_0 the following holds for almost every V. The centres of the theta_p-good modes of H have density >= 1/2 in Z^d; in particular
there are infinitely many. For every lam != 0, (NLS) has solutions that are almost periodic in time with infinitely many rationally independent frequencies and satisfy sup_t|u(t,x)| <= Ce^{-a|x|}; and for every finite set S of theta_p-good modes (no condition on the distances) and small delta it has solutions with |S| rationally independent frequencies near E_s, s in S,
for all amplitudes (y_s) in [delta^2,2delta^2]^S outside a set of relative measure <= C delta^{2p}.

(If u solves (NLS), then kap^{-1}u solves (NLS) with lam kap^{2p} in the place of lam. So the small solutions of Theorem D correspond to solutions of size 1 of the equation with a small coupling, as in the paper of Bourgain and Wang; the admissible coupling depends on V.)

Idea. (1) By (P4) the Birkhoff normal form can be computed to any fixed order J for all modes at once. (2) The amplitudes decay like e^{-2a|x|} with a small rate a, and the remainder R of the normal form has degree 2M = 2(J+1)p+2. The coefficients decay fast in the diameter of the set of centres, so the part of R that contains a mode with |x_n| > L is at most
e^{-kap L}, kap = 4a(M-1): much smaller than the amplitudes e^{-2a|x|} themselves. So a step of the KAM iteration with error e needs only the modes with |x_n| <= L = (C/kap)log(1/e), and on this set all weights are >= e^{small power}. Each step is finite-dimensional, with sup norms and Cauchy's estimates. (3) The solutions live on a lower-dimensional torus (dimension |S|, with
infinitely many normal modes). Gauge invariance implies that the terms of order <= 2 in the normal modes z with k = 0 are only z_n conj(z_m); all of them are kept in the normal form, which is a non-diagonal Hermitian matrix. So there is no condition on differences of eigenvalues E_n-E_m. (4) For k != 0 the frequencies move with the amplitudes. For good modes the
twist is diagonally dominant for ALL second Melnikov conditions at once, so the exceptional sets of amplitudes are small.

Conventions. C, c > 0 are constants that may depend on V, p, d, lam, S and the fixed numbers J, a, but not on delta, not on the step nu of the iteration and not on the modes. "For small delta" means for delta <= delta_0 with such a constant delta_0; finitely many such conditions are imposed.

## 1. The modes of H

Almost surely (CONSTRUCTOR3.md, Section 1): 
 (P1) (psi_n) is a real orthonormal basis, the E_n are simple. Every psi_n has a centre x_n, that is |psi_n(x_n)|^2 >= c_d(1+|x_n|)^{-d-1} (for good modes the site above, which satisfies this inequality because c_d < 1/2).
 (P2) #{n : |x_n-x| <= j} <= C(1+|x|)^{2d+1}(1+j)^{2d+1};  hence sum_n(1+|x_n-x|)^Ae^{-c|x_n-x|} <= C(1+|x|)^{2d+1} for x in Z^d, and sum_n e^{-c|x_n|} < infinity (c > 0).
 (P3) for every mu_1 < mu: |psi_n(y)| <= C(1+|x_n|)^{A_0}e^{-mu_1|y-x_n|}.
 (P4) for every r >= 1 there are gamma_r > 0, tau_r with |E_{n_1}+...+E_{n_r}-E_{m_1}-...-E_{m_r}| >= gamma_r(1+max|x|)^{-tau_r} for all n, m in N^r that are different as multisets (max over the 2r centres).
We fix V with these properties. (P4) for all r is Theorem B (iii) of CONSTRUCTOR2.md.

LEMMA 1 (good modes exist). Let V_x be i.i.d. with density <= rho and support in [-W,W], and 0 < theta < 1/2. There is C = C(d,rho,W) such that for |eps| <= 1/C, with E mu_0 denoting the mean of the spectral measure of delta_0,
   E sum{ psi_n(0)^2 : psi_n(0)^2 < 1/(1+theta) } <= C theta^{-1/4}|eps|^{1/2}.
If the right side is <= 1/2, then almost surely the set of sites x for which there is a mode n with psi_n(x)^2 >= 1-theta has density >= 1/2.
Proof. (Fractional moments.) For a set Lam in Z^d let H_Lam be the restriction and G_Lam(x,y;z) its Green function, Im z != 0. G_Lam(x,x;z) = (V_x-beta)^{-1} with beta independent of V_x, so E(|G_Lam(x,x;z)|^{1/2} | V_{x'}, x' != x) <= sup_beta int rho_0(v)|v-beta|^{-1/2}dv <= 1+4rho =: C_1. For x != y
G_Lam(x,y;z) = -eps G_Lam(x,x;z) sum_{|e|_1=1}G_{Lam\{x}}(x+e,y;z), where the last Green function does not depend on V_x (terms with x+e not in Lam are 0). Let A_j be the supremum of E|G_Lam(x,y;z)|^{1/2} over all Lam and all x, y in Lam with |x-y|_1 >= j (z fixed; it is finite). Then A_j <= 2dC_1|eps|^{1/2}A_{j-1} for j >= 1 and A_0 <= max(C_1,A_1).
If 2dC_1|eps|^{1/2} <= 1/2, then A_0 <= C_1 and E|G_Lam(x,y;z)|^{1/2} <= C_1 2^{-|x-y|_1} for all Lam, x, y, z.
(The function F.) Let Lam = Z^d\{0}, H' = H_Lam, chi = sum_{|e|_1=1}delta_e, mu' the spectral measure of H' for chi, and F(E) := eps^2 int (t-E)^{-2}mu'(dt) in [0,infinity]. By monotone convergence F(E) = lim_{k->0} eps^2||(H'-E-ik)^{-1}chi||^2. Since (sum_y a_y^2)^{1/4} <= sum_y a_y^{1/2} for a_y >= 0, Fatou's lemma and the first part give
E F(E)^{1/4} <= |eps|^{1/2} liminf_k sum_y sum_e E|G_Lam(y,e;E+ik)|^{1/2} <= C|eps|^{1/2} for every real E.
(Eigenfunctions of H.) Let E be a simple eigenvalue of H with normalized eigenfunction psi, psi(0) != 0, F(E) < infinity. Then phi := (H'-E)^{-1}chi exists in l^2 (chi is in the domain of the inverse on the orthogonal complement of the kernel, as mu'({E}) = 0), and ||phi||^2 = eps^{-2}F(E). Let psi' be the restriction of psi to Lam. (H'-E)psi' = -eps psi(0)chi, so
zeta := psi'+eps psi(0)phi is in ker(H'-E). <chi,zeta> = <(H'-E)phi,zeta> = 0. The equation of psi at the site 0 is (V_0-E)psi(0)+eps<chi,psi'> = 0, so (V_0-E)-eps^2<chi,phi> = 0, and the function with value 1 at 0 and -eps phi on Lam is an eigenfunction of H for E. As E is simple, it is psi/psi(0). Hence psi(0)^{-2} = 1+eps^2||phi||^2 = 1+F(E).
(End.) So the sum in the lemma is at most mu_0({E : F(E) > theta}), where mu_0 = sum_n psi_n(0)^2delta_{E_n}. F depends only on (V_x), x != 0. By spectral averaging (CONSTRUCTOR2.md, Lemma 1 with m = 1) its expectation is at most rho E|{E in [-W-2d,W+2d] : F(E) > theta}| <= rho theta^{-1/4} int E F(E)^{1/4}dE <= C theta^{-1/4}|eps|^{1/2}.
If this is <= 1/2, then sum{psi_n(0)^2 : psi_n(0)^2 >= 1/(1+theta)} has expectation >= 1/2, and it is <= 1; so with probability >= 1/2 there is a mode with psi_n(0)^2 >= 1/(1+theta) >= 1-theta. The event is covariant under translations, and the ergodic theorem for the i.i.d. field V gives the density. QED

## 2. The normal form; strong smoothing

Fix J := 999, iota := 1/(J+1) = 1/1000, M := (J+1)p+1, so M-1 = p/iota. For r >= 2, b in (0,mu), A >= 0, Pol_r(b,A) is the set of the polynomials F(q,qt) = sum_{n,m in N^r}F_{n,m}q_{n_1}...q_{n_r}qt_{m_1}...qt_{m_r} with F_{n,m} symmetric in n and in m, F_{m,n} = conj F_{n,m}, |F_{n,m}| <= C(1+max|x|)^Ae^{-b diam}, where max and diam refer to the
2r centres. (qt = conj q on the real subspace; we need complex independent variables q, qt.) {G,F} := -i sum_n(dG/dq_n dF/dqt_n - dG/dqt_n dF/dq_n); the Hamiltonian vector field is X_F = (-i dF/dqt_n, i dF/dq_n)_n. From CONSTRUCTOR3.md:
 (2.a) (Lemma 1) (NLS) is the Hamiltonian system of H_0+P, H_0 = sum E_nq_nqt_n, P = (lam/(p+1)) sum_x|u(x)|^{2p+2} in Pol_{p+1}(b,(2p+2)A_0) for every b < mu, u = sum q_npsi_n;
 (2.b) (Lemma 3) F in Pol_r(b,A), G in Pol_{r'}(b,A'), b' < b  =>  {G,F} in Pol_{r+r'-1}(b',A+A'+2d+1);
 (2.c) (Lemma 4) for G in Pol_r(b,A) there are F in Pol_r(b,A+tau_r) and Z in Pol_r(b,A) with {H_0,F}+G = Z, and Z is a polynomial with real coefficients in the actions I_n = q_nqt_n. Z contains exactly the terms of G with {n} = {m}.
All these polynomials are gauge invariant (equal numbers of q and qt).

Fix r_+ := (J+1)^2p+1 and a_* := mu/(32 r_+). For 0 < a <= a_* let X_a be the Banach space of pairs v = (q,qt) of complex sequences with norm ||v||_a = sup_n e^{2a|x_n|}max(|q_n|,|qt_n|) < infinity. The index k of v_k runs over N x {q,qt}; x_k is the centre of its mode; d_k is the derivative with respect to v_k. Let Mat be the Banach algebra of matrices with
||M|| := max( sup_k sum_l, sup_l sum_k )|M_{kl}|e^{mu|x_k-x_l|/4} < infinity. If |v_k| <= c e^{-beta|x_k|} for all k and |beta| <= mu/4, then |(Mv)_k| <= ||M|| c e^{-beta|x_k|}.

LEMMA 2. Let 2 <= r <= r_+, F in Pol_r(b,A), b >= mu/2, 0 < a <= a_*. Then F is analytic on X_a, and for ||v||_a <= 1
 (2.1)  |d_kF(v)| <= C||v||_a^{2r-1}e^{-2a(2r-2)|x_k|};       (2.2)  the Hessian (d_kd_lF(v)) is in Mat with norm <= C||v||_a^{2r-2}.
Proof. Let l be the 2r-1 other indices of a monomial that contains v_k, and D the diameter of all centres. bD >= (mu/(4r_+)) sum_i|x_k-x_{l_i}| and |x_{l_i}| >= |x_k|-|x_k-x_{l_i}|, 2a <= mu/(16r_+), so e^{-bD}prod_ie^{-2a|x_{l_i}|} <= e^{-2a(2r-1)|x_k|}prod_ie^{-c|x_k-x_{l_i}|}. Also 1+max|x| <= (1+|x_k|)prod_i(1+|x_k-x_{l_i}|).
Sum over the l_i with (P2): |d_kF| <= C||v||_a^{2r-1}(1+|x_k|)^{A'}e^{-2a(2r-1)|x_k|}, which gives (2.1). For (2.2) let l be a second fixed index and l_1,...,l_{2r-2} the others. bD >= (mu/4)|x_k-x_l|+(mu/4)D and (mu/4)D >= (mu/(8r_+))(|x_k-x_l|+sum_i|x_k-x_{l_i}|), so in the same way
sum_l|d_kd_lF|e^{mu|x_k-x_l|/4} <= C||v||_a^{2r-2}(1+|x_k|)^{A'}e^{-2a(2r-2)|x_k|} <= C||v||_a^{2r-2}. The Hessian is symmetric. The series converge locally uniformly, so F is analytic. QED

LEMMA 3 (flows). Let F be as in Lemma 2 and real. For small ||v||_a the flow Phi^t(v) of X_F, |t| <= 1, exists in X_a, is analytic in v, real, commutes with the gauge action (q,qt) -> (e^{i phi}q,e^{-i phi}qt), and
 (2.3)  |Phi^t(v)_k-v_k| <= C||v||_a^{2r-1}e^{-4a|x_k|};      (2.4)  DPhi^t(v)-1 is in Mat with norm <= C||v||_a^{2r-2} <= 1/2;       (2.5)  DPhi^t JJ (DPhi^t)^T = JJ,
where JJ is the matrix of the symplectic structure (X_F = JJ grad F). In particular, if g is differentiable and v' = X_{g o Phi^t}(v), then w = Phi^t(v) solves w' = X_g(w).
Proof. By (2.1), as 2r-2 >= 2, X_F maps small balls of X_a analytically to X_a with |X_F(v)_k| <= C||v||_a^{2r-1}e^{-4a|x_k|}. This gives the flow and (2.3). By (2.2) DX_F(v) = JJ Hess F(v) is in Mat with norm <= C||v||^{2r-2}; the linearized equation A' = DX_F(Phi^t)A, A(0) = 1, can be solved in 1+Mat, and the solution, which acts on X_a since 2a <= mu/4, is DPhi^t. This is (2.4).
JJ^T = -JJ, and d/dt(A JJ A^T) = JJ Hess (A JJ A^T) - (A JJ A^T) Hess JJ; the constant function JJ solves this linear equation, so A JJ A^T = JJ. X_{g o Phi} = JJ A^T (grad g)oPhi, hence A X_{g o Phi} = X_g o Phi. QED

PROPOSITION 4. There are r_* in (0,1] and an analytic real map Phi, defined on {||v||_{a_*/2} < r_*}, commuting with the gauge action, such that for a = a_* and for a = a_*/2, on {||v||_a < r_*}:
 (i) |Phi(v)_k-v_k| <= C||v||_a^{2p+1}e^{-4a|x_k|} and ||DPhi(v)-1||_{Mat} <= 1/2; and if v' = X_{(H_0+P)oPhi}(v) then w = Phi(v) solves w' = X_{H_0+P}(w);
 (ii) (H_0+P)oPhi = H_0+Z(I)+R, where I_n = q_nqt_n, Z = Z_1+...+Z_J, Z_i in Pol_{ip+1}(mu/2,A) for some A is a polynomial with real coefficients in I, homogeneous of degree ip+1, and
 (2.6)   Z_1(I) = (lam/(p+1)) sum_x sum_{|al|=p+1} binom(p+1,al)^2 prod_n (I_npsi_n(x)^2)^{al_n}        (binom = multinomial coefficient);
 (iii) R is analytic with |R(v)| <= C||v||_a^{2M} and
 (2.7)   |d_kR(v)| <= C||v||_a^{2M-1}e^{-kap_a|x_k|},   kap_a := 4a(M-1);
 (2.8)   |R(Pi'v)-R(Pi v)| <= C||v||_a^{2M}e^{-kap_aL}, if Pi, Pi' are the projections onto two sets of modes A in A' such that |x_n| > L for all n in A'\A.
Proof. As in CONSTRUCTOR3.md, Proposition 5, with Hamiltonians in the place of vector fields. A polynomial in Pol_{ip+1} has index i. We construct F_1,...,F_J, F_j of index j, with time-one maps Phi_j, such that
   (H_0+P)oPhi_1o...oPhi_j = H_0+Z_1+...+Z_j+P_{j,j+1}+...+P_{j,J}+R_j,     P_{j,i} of index i.
j = 0: P_{0,1} = P, the other P_{0,i} and R_0 are 0. Step: let {H_0,F_j}+P_{j-1,j} = Z_j as in (2.c). For G in {H_0,Z_1,...,Z_{j-1},P_{j-1,j},...,P_{j-1,J}} and ad G = {G,F_j}
   GoPhi_j = sum_{i<=J}(1/i!)ad^iG + int_0^1((1-t)^J/J!)(ad^{J+1}G)oPhi_j^t dt.
ad H_0 = Z_j-P_{j-1,j} has index j, ad^i raises the index by ij. The terms of index j are Z_j (from ad H_0 and P_{j-1,j}), the terms of index j+1,...,J are P_{j,j+1},...,P_{j,J}. All other terms are put into R_j: polynomials of index > J, integrals of polynomials of index >= J+1 composed with Phi_j^t, and R_{j-1}oPhi_j. The indices that occur are <= J+(J+1)J, so all degrees r are
<= r_+. The number of operations is bounded in terms of J, so we may start with b close to mu and keep b >= mu/2 throughout, and all exponents A stay bounded.
(2.7) for a polynomial of index >= J+1 is (2.1), as then r >= M. It is stable under composition with maps Phi that satisfy ||Phi(v)||_a <= 2||v||_a and ||DPhi||_{Mat} <= 2: d_k(goPhi) = sum_l(d_lg)oPhi.(DPhi)_{lk}, and |(d_lg)oPhi| <= C2^{2M-1}||v||^{2M-1}e^{-kap_a|x_l|}; use the action of Mat with beta = kap_a <= 4a_*r_+ <= mu/8. So (2.7) holds for R = R_J; |R| <= C||v||^{2M} follows in the
same way (|g(v)| <= C||v||^{2r} for g of degree 2r), or by integrating (2.7) from 0. (2.8): R(Pi'v)-R(Pi v) = int_0^1 sum_{k in A'\A}(d_kR)(Pi v+t(Pi'-Pi)v)v_kdt is at most C||v||^{2M}sum_{|x_k|>L}e^{-kap_a|x_k|}e^{-2a|x_k|} <= C||v||^{2M}e^{-kap_aL}. (i) follows from Lemma 3 (F_j has degree r = jp+1 >= p+1 >= 2).
Z_1 is the resonant part of P; |u|^{2p+2} = u^{p+1}conj(u)^{p+1} and u^{p+1} = sum_al binom(p+1,al)prod(q_npsi_n)^{al_n} give (2.6). The maps are the same for a_* and a_*/2, because X_{a_*} is contained in X_{a_*/2} and the flows are unique. QED

From now on a := a_*, kap := kap_a = 4a(M-1) = 4ap/iota <= mu/8, w_n := e^{-2a|x_n|}, ||.|| := ||.||_a.

LEMMA 5 (derivatives of Z). Let I = (I_n) be a complex sequence with |I_n| <= h e^{-4a|x_n|}, 0 < h <= 1. Then for all modes n, m (the lemma and its proof hold for every a <= a_*, and will also be used with a/2 in the place of a)
 (Z1) |d_nd_mZ(I)| <= C(1+|x_n|)^Ae^{-mu|x_n-x_m|/4};      (Z2) sum_n|d_nd_mZ(I)| <= C;       (Z3) |d_nZ(I)| <= Ch^p;
 (Z4) sum_n|d_nd_mZ_i(I)| <= C(1+|x_m|)^A(he^{-4a|x_m|})^{ip-1}  for 2 <= i <= J.
(d_n = derivative with respect to I_n; the numbers d_nd_mZ are symmetric in n, m.)
Proof. Z_i = sum_{l in N^r}zeta_lI_{l_1}...I_{l_r}, r = ip+1, |zeta_l| <= C(1+max|x|)^Ae^{-(mu/2)diam}. If r >= 3: |d_nd_mZ_i| <= C sum_{l in N^{r-2}}(1+max|x|)^Ae^{-(mu/2)D}prod_jhe^{-4a|x_{l_j}|}, D the diameter of the centres of n, m, l. As in the proof of (2.2), (mu/2)D >= (mu/4)|x_n-x_m|+(mu/(4r_+))(|x_n-x_m|+sum_j|x_m-x_{l_j}|), and 4a <= mu/(8r_+). So
|d_nd_mZ_i| <= C(1+|x_m|)^A(he^{-4a|x_m|})^{r-2}e^{-(mu/4)|x_n-x_m|-c|x_n-x_m|} with a new A. This gives (Z1), (Z4), and (Z2) for these terms (they also hold for i = 1 if p >= 2). If r = 2, then p = i = 1, d_nd_mZ_1 = 2lam T_{nm} for n != m and lam T_{nn} for n = m, T_{nm} = sum_xpsi_n(x)^2psi_m(x)^2, sum_nT_{nm} = 1; this is (Z2), and (Z1) follows from the bound for zeta.
(Z3): d_nZ_i(I) = int_0^1sum_md_md_nZ_i(tI)I_mdt, |I_m| <= h, and sum_m|d_md_nZ_i| <= Ch^{ip-1}. QED

LEMMA 6 (twist). Let S, eta_s, Y be as in Theorem D. There is R_0 = R_0(V,p) such that for small delta the following holds. For y in Y and any subset S' of S let I = I^{S'}(y) be the sequence with I_s = y_s for s in S' and I_n = 0 for all other modes. For j in S'
   sgn(lam) d_j^2Z(I) >= (p|lam|/2) eta_j^{p-1},        sum_{n != j}|d_nd_jZ(I)| <= (p|lam|/32) eta_j^{p-1}         (sum over ALL modes n != j of H, in S or not).
Consequently, for every k in Z^{S'}\{0}, j in S' with |k_j| = max|k_s|, all modes n, m and s_1, s_2 in {-1,0,1} (n, m not equal to j if s_1, s_2 are not 0)
 (2.9)   sgn(lam k_j) d/dy_j [ sum_{s in S'}k_s(d_sZ)(I(y)) + s_1(d_nZ)(I(y)) + s_2(d_mZ)(I(y)) ] >= (p|lam|/4) |k_j| eta_j^{p-1}.
Proof. Let theta = theta_p, g(x) = sum_{s in S'}y_spsi_s(x)^2. In (2.6) all terms have the sign of lam. The term al = (p+1)e_j gives sgn(lam)d_j^2Z_1(I) >= |lam|p y_j^{p-1}sum_xpsi_j(x)^{2p+2} >= |lam|p(1-theta)^{p+1}eta_j^{p-1} >= 0.99p|lam|eta_j^{p-1}. As binom(p+1,al)^2 <= (p+1)!binom(p+1,al), the inner sum in (2.6) is, coefficient by coefficient, at most
(p+1)!(sum_nI_npsi_n(x)^2)^{p+1}. So |d_nd_jZ_1(I)| <= |lam|p(p+1)! sum_xpsi_n(x)^2psi_j(x)^2g(x)^{p-1} for n != j, and since sum_npsi_n(x)^2 = 1
   sum_{n != j}|d_nd_jZ_1(I)| <= |lam|p(p+1)! Sig,       Sig := sum_xpsi_j(x)^2(1-psi_j(x)^2)g(x)^{p-1}.
We have sum_xpsi_j(x)^2(1-psi_j(x)^2) <= 2theta (the site x_j contributes at most theta, the other sites together at most theta). Claim: Sig <= 3^p theta eta_j^{p-1}. Then the sum is at most |lam|p(p+1)!3^p theta_p eta_j^{p-1} = (p|lam|/200)eta_j^{p-1}.
Proof of the claim. If p = 1 it is clear. In case (F) g(x) <= 2delta^2 = 2eta_j, clear. Let p >= 2 and let S be as in (I). By (P3) with mu_1 = mu/2, psi_s(x)^2 <= C(1+|x_s|)^{2A_0}e^{-mu|x-x_s|}. For s != j in S, |x_s-x_j| >= (1/2)max(|x_s|,|x_j|). If |x-x_j| <= |x_j|/4, then |x-x_s| >= (1/4)max(|x_s|,|x_j|), so
g(x) <= 2eta_j+2delta^2 sum_{s != j}C(1+|x_s|)^{2A_0}e^{-(mu/4)max(|x_s|,|x_j|)} <= 2eta_j+C'delta^2e^{-(mu/8)|x_j|} <= 3eta_j if |x_j| >= R_0, because eta_j = delta^2e^{-4a|x_j|} and 4a < mu/16. These x contribute at most 2theta(3eta_j)^{p-1}. For |x-x_j| > |x_j|/4 use g <= 2delta^2 and sum_{|x-x_j|>|x_j|/4}psi_j(x)^2 <= C(1+|x_j|)^{2A_0}e^{-(mu/8)|x_j|}:
these x contribute at most C delta^{2(p-1)}(1+|x_j|)^{2A_0}e^{-(mu/8)|x_j|} <= theta eta_j^{p-1} if |x_j| >= R_0, because 4a(p-1) < mu/16. R_0 depends on V and p only. This proves the claim.
For 2 <= i <= J, (Z4) with h = C_w^2.2delta^2 (C_w = 1 in case (I), C_w = max_Se^{2a|x_s|} in case (F)) gives sum_n|d_nd_jZ_i(I)| <= C(1+|x_j|)^A(C_w^2 2delta^2e^{-4a|x_j|})^{ip-1} <= C delta^{2p}eta_j^{p-1}: in case (I), because ip-1 >= (p-1)+p and (1+|x_j|)^Ae^{-4ap|x_j|} is bounded; in case (F) because S is finite and C may depend on S. So for small delta all i >= 2 together
contribute at most (p|lam|/100)eta_j^{p-1}. This proves the two inequalities. (2.9): the derivative of the bracket is k_jd_j^2Z+sum_{s != j}k_sd_jd_sZ+s_1d_jd_nZ+s_2d_jd_mZ, |k_s| <= |k_j|, |k_j| >= 1; so its product with sgn(lam k_j) is at least (p|lam|)|k_j|eta_j^{p-1}(1/2-1/32-2/32). QED

## 3. Coordinates, parameters, domains

Let S be as in Theorem D. For s in S put q_s = y_s^{1/2}e^{-i th_s}, qt_s = y_s^{1/2}e^{i th_s} (so I_s = y_s), for n not in S put z_n = q_n, zt_n = qt_n. Then {G,F} = sum_{s in S}(dG/dth_s dF/dy_s - dG/dy_s dF/dth_s) - i sum_{n not in S}(dG/dz_n dF/dzt_n - dG/dzt_n dF/dz_n): indeed {th_s,y_s} = 1 for th_s = (1/2i)log(qt_s/q_s).
The gauge action is th_s -> th_s-phi, z -> e^{i phi}z, zt -> e^{-i phi}zt. So in a gauge invariant function a monomial e^{ik.th}z^al zt^be occurs only if sum_s k_s = |al|-|be|. A function is called real if it is real for real y, th and zt = conj z.

Parameters (nu = 0,1,2,...; delta is small):
   eps_0 := delta^{2M-1},  eps_{nu+1} := eps_nu^{6/5};      r_nu := eps_nu^{3/8};      al_nu := eps_nu^{8 iota} (small divisors);      rho_nu := eps_nu^{9 iota} (relative radius in y);
   sig_nu := 1/(20(nu+1)^2);  vs_0 := 1,  vs_{nu+1} := vs_nu-5sig_nu,  so 1/2 < vs_nu <= 1;      K_nu := (2/sig_nu)log(1/eps_nu);      L_nu := (12/(5kap))log(1/eps_nu),  so e^{-kap L_nu} = eps_nu^{12/5} = eps_{nu+1}^2.
(The hopping eps and the density bound rho are not used any more, so there is no danger of confusion with eps_nu and rho_nu.)
Modes: S_nu := {s in S : |x_s| <= 2L_nu},   A_nu := {n not in S : |x_n| <= L_nu} united with S_nu,   A'_nu := A_nu\S_nu (normal modes).  In case (F) let delta be so small that S_0 = S, in case (I) so small that S_0 is not empty.  b_nu := #S_nu, N_nu := #A_nu.  Kk_nu := {k in Z^{S_nu} : 0 < |k|_1 <= K_nu}.  Pi_nu is the projection onto the modes of A_nu.

(3.1) For n in A'_nu: w_n^2 = e^{-4a|x_n|} >= e^{-4aL_nu} = eps_nu^{12iota/(5p)} >= eps_nu^{3iota}.   For s in S_nu: eta_s >= delta^2e^{-8aL_nu} = delta^2eps_nu^{24iota/(5p)} >= eps_nu^{6iota/p}, because delta^2 = eps_0^{2/(2M-1)} >= eps_0^{iota/p}. In particular eta_s^p >= eps_nu^{6iota}, and rho_nu eta_s >= eps_nu^{15iota}.
(3.2) A family of numbers X_nu = X_nu(delta) > 0 is called slow if sup_nu X_nu eps_nu^c -> 0 as delta -> 0 for every c > 0. Sums, products and powers of slow families are slow. Slow are: constants, log(1/eps_nu), L_nu, nu+1 (since (6/5)^nu <= log(1/eps_nu)), 1/sig_nu, K_nu, N_nu (by (P2)), and
      Th_nu := sum_{k in Z^{S_nu}}e^{-sig_nu|k|_1/2} <= (5/sig_nu)^{b_nu},     #Kk_nu <= (2K_nu+1)^{b_nu},
   because b_nu <= C(1+log L_nu) (in case (I) by |x_{s_{i+1}}| >= 2|x_{s_i}|; in case (F) b_nu = b), so that their logarithms are <= C(loglog(1/eps_nu))^2 for small delta. Below we use without further comment inequalities X_nu eps_nu^c <= 1 (X slow, c > 0 fixed) for small delta; finitely many families X occur.

Domains. Y_nu := prod_{s in S_nu}[eta_s,2eta_s]; pi_nu is the restriction to the modes in A_nu (or S_nu). For O in Y_nu and 0 < rho' <= 1/2 let U(O;rho') := {y in C^{S_nu} : there is y' in O with |y_s-y'_s| < rho'eta_s for all s}, and let D_nu(O;rho',vs,r) be the set of all points (y,th,z,zt), y in U(O;rho'), th in C^{S_nu}, |Im th_s| < vs,
z, zt in C^{A'_nu}, |z_n|, |zt_n| < rw_n. Functions on such domains are 2pi-periodic in th. Let D_nu^{big} := D_nu(Y_nu;1/2,1,r_0). For small delta the points of D_nu^{big} have ||(q,qt)|| <= 5C_w delta < r_*, because |q_s| <= (5/2 eta_s)^{1/2}e <= 5C_w delta w_s, C_w := 1 in case (I) and max_S 1/w_s in case (F), and r_0 <= delta. Put
   H_nu := (H_0+Z+R)(Pi_nu v)   (v = (q,qt)),   a real, gauge invariant, analytic function on D_nu^{big}.
For y in C^{S_nu} let I(y) be the sequence with I_s = y_s (s in S_nu) and all other entries 0.

Cauchy's estimates. If f is analytic with |f| <= B on D_nu(O;rho',vs',r'), then on D_nu(O;rho'-rho_nu/8,vs'-sig_nu,r'-r_nu/8):
 (3.3)   |df/dy_s| <= 8B/(rho_nu eta_s) <= 8B eps_nu^{-15iota},     |df/dth_s| <= B/sig_nu,     |df/dz_n|, |df/dzt_n| <= 8B/(r_nuw_n).

## 4. The iteration

PROPOSITION 7. For small delta there are compact sets O_nu in Y_nu, O_0 = Y_0, pi_nuO_{nu+1} in O_nu, and, with D_nu := D_nu(O_nu;rho_nu,vs_nu,r_nu), analytic, real, gauge equivariant, canonical maps Psi_nu : D_nu -> D_nu^{big}, Psi_0 = id, such that
 (4.1)   H_nu o Psi_nu = N_nu^{nf}+P_nu,     |P_nu| <= eps_nu on D_nu,       N_nu^{nf} = h_nu(y)+<zt,Q_nu(y)z>,     <zt,Qz> := sum_{n,m in A'_nu}zt_nQ_{nm}z_m,
         h_nu(y) = sum_{s in S_nu}E_sy_s+Z(I(y))+sum_{nu' < nu}g_{nu'}(pi_{nu'}y),      Q_nu(y) = diag_{n in A'_nu}(E_n+(d_nZ)(I(y)))+sum_{nu' < nu}Qh_{nu'}(pi_{nu'}y).
Here g_{nu'}(y) and the matrix Qh_{nu'}(y) = (Qh_{nu',nm}), n, m in A'_{nu'} (extended by 0), are the mean values over th in T^{S_{nu'}} of P_{nu'} and of d^2P_{nu'}/dzt_ndz_m at z = zt = 0. Moreover Psi_{nu+1} = Psi_nu o Phi_nu, where Phi_nu acts on the modes of A_nu only and has the properties (4.9), (4.10) below.

Start. For nu = 0, P_0 = [Z(Pi_0I)-Z(I(y))-sum_{n in A'_0}(d_nZ)(I(y))z_nzt_n]+R(Pi_0v). By Taylor's formula and (Z2) the bracket is at most C sup_n|z_nzt_n| sum_m|z_mzt_m| <= Cr_0^4 = C eps_0^{3/2}; and |R| <= C(5C_w delta)^{2M} = C' delta eps_0. So |P_0| <= eps_0 for small delta.
Now suppose that everything is constructed up to nu. We write P, Q, h for P_nu, Q_nu, h_nu, and om := grad_y h_nu = (om_{nu,s})_{s in S_nu}.

Step 1 (the normal form). Let nu' <= nu. On U(O_{nu'};rho_{nu'}) we have |g_{nu'}| <= eps_{nu'} and |Qh_{nu',nm}| <= eps_{nu'}/(r_{nu'}^2w_nw_m) <= eps_{nu'}^{1/4-3iota} (Cauchy, (3.1)). So on U(O_{nu'};rho_{nu'}/2): |dg_{nu'}/dy_s| <= 2eps_{nu'}^{1-15iota} and, in the Hilbert-Schmidt norm, ||Qh_{nu'}|| <= eps_{nu'}^{1/4-4iota}, ||dQh_{nu'}/dy_s|| <= eps_{nu'}^{1/4-19iota}.
Let m_{nu'}(y,y') := max_{s in S_{nu'}}|y_s-y'_s|/eta_s. Then for ANY two points y, y' of U(O_{nu'};rho_{nu'}/8)
 (4.2)   |dg_{nu'}/dy_s(y)-dg_{nu'}/dy_s(y')| <= eps_{nu'}^{1-25iota}m_{nu'}(y,y'),        ||Qh_{nu'}(y)-Qh_{nu'}(y')|| <= eps_{nu'}^{1/4-14iota}m_{nu'}(y,y').
(Let f be one of these functions, |f| <= B on U(O_{nu'};rho_{nu'}/2). If m := m_{nu'}(y,y') >= rho_{nu'}/4, then |f(y)-f(y')| <= 2B <= 8Bm/rho_{nu'}. If m < rho_{nu'}/4, then f is analytic and bounded by B on the points y+t(y'-y)/m, |t| < 3rho_{nu'}/8, and Schwarz's lemma gives |f(y)-f(y')| <= 2Bm/(3rho_{nu'}/8).)
For nu' < nu we have rho_nu <= rho_{nu'}/8 for small delta, so pi_{nu'} maps U(O_nu;rho_nu) into U(O_{nu'};rho_{nu'}/8). So om and Q are analytic on U(O_nu;rho_nu). By (Z2) (the segment between two points of U(Y_nu;1/2) consists of sequences as in Lemma 5) and (4.2), with a constant C_1,
 (4.3)   |om_{nu,s}(y)-om_{nu,s}(y')| <= C_1m_nu(y,y'),    ||Q_nu(y)-Q_nu(y')||_{op} <= C_1m_nu(y,y'),    ||dQ_nu/dy_s||_{op} <= C_1       on U(O_nu;rho_nu).
For real y, om is real and Q is Hermitian, since N^{nf} is real.

Step 2 (small divisors). For k in Z^{S_nu} and y in U(O_nu;rho_nu) consider the linear operators (T = transposed)
   L_0 = k.om on C;   L_1f = (k.om)f-Q^Tf,  L_2f = (k.om)f+Qf  on C^{A'_nu};
   L_3X = (k.om)X+QX-XQ,   L_4X = (k.om)X-Q^TX-XQ,   L_5X = (k.om)X+QX+XQ^T   on the matrices C^{A'_nu x A'_nu} with the Hilbert-Schmidt norm.
For real y all of them are self-adjoint. Define
 (4.4)   O_{nu+1} := { y in Y_{nu+1} : pi_nuy in O_nu, and for all k in Kk_nu all eigenvalues of L_0,...,L_5 at pi_nuy have modulus >= al_nu }.
This set is compact. If y in U(pi_nuO_{nu+1};rho_nu), there is y' in pi_nuO_{nu+1} with m_nu(y,y') < rho_nu, and by (4.3) ||L_i(y)-L_i(y')|| <= (K_nu+2)C_1rho_nu <= al_nu/2 for k in Kk_nu (rho_nu = al_nu eps_nu^{iota}). Hence
 (4.5)   ||L_i(y)^{-1}|| <= 2/al_nu     for all y in U(pi_nuO_{nu+1};rho_nu), k in Kk_nu, i = 0,...,5.

Step 3 (homological equation). Let D^{(j)} := D_nu(pi_nuO_{nu+1};(1-j/8)rho_nu,vs_nu-j sig_nu,(1-j/8)r_nu), j = 0,...,4; D^{(0)} is in D_nu. Decompose P = P^{[0]}+P^{[1]}+P^{[2]}+P^{[>=3]} according to the degree in (z,zt). Each part of fixed degree is bounded by eps_nu on D_nu (mean value over the rotations (z,zt) -> e^{i phi}(z,zt)), and
 (4.6)   |P^{[>=3]}| <= 2t^3eps_nu   if |z_n|, |zt_n| < t r_nuw_n, 0 < t <= 1/2.
Fourier coefficients are denoted by an index k; shifting the contour, |P^{[i]}_k| <= eps_nue^{-vs_nu|k|_1}. Let P^{low} := P^{[0]}+P^{[1]}+P^{[2]}, and let P^{low}_K be the sum of its Fourier modes with |k|_1 <= K_nu. By gauge invariance the k = 0 part of P^{low} is
   Nh := g_nu(y)+<zt,Qh_nu(y)z>;   the terms of degree 1 and the terms zz, zt zt have no k = 0 part.
We look for F = F^{[0]}+F^{[1]}+F^{[2]}, containing only modes k in Kk_nu, with
 (4.7)   {N^{nf},F}+P^{low}_K = Nh+Er,       Er := -sum_{s in S_nu}<zt,(dQ/dy_s)z> d(F^{[1]}+F^{[2]})/dth_s   (degree >= 3 in (z,zt)).
We have {h(y),F} = -om.dF/dth and {<zt,Qz>,F} = -sum_s<zt,(dQ/dy_s)z>dF/dth_s - i[(Q^Tzt).dF/dzt - (Qz).dF/dz]. So (4.7) is equivalent to three equations, which are solved one after the other.
 Degree 0: F^{[0]}_k = P^{[0]}_k/(i k.om).
 Degree 1: write P^{[1]}_k = p_k.z+pt_k.zt, F^{[1]}_k = f_k.z+ft_k.zt. Then L_1f_k = -ip_k, L_2ft_k = -ipt_k.
 Degree 2: put P' := P^{[2]}-sum_s<zt,(dQ/dy_s)z>dF^{[0]}/dth_s (the added term has no k = 0 part), P'_k = (1/2)<z,A'_kz>+<zt,B'_kz>+(1/2)<zt,C'_kzt> with symmetric A'_k, C'_k, and F^{[2]}_k = (1/2)<z,A_kz>+<zt,B_kz>+(1/2)<zt,C_kzt>. Then L_4A_k = -iA'_k, L_3B_k = -iB'_k, L_5C_k = -iC'_k. (L_4, L_5 commute with the transposition, so A_k, C_k are symmetric.)
 By (4.5) these equations have unique solutions for y in U(pi_nuO_{nu+1};rho_nu), analytic in y. By uniqueness F is real and gauge invariant.
 Bounds on D^{(1)}: let c_nu denote slow factors. |F^{[0]}| <= (2/al_nu)eps_nu sum_ke^{-sig_nu|k|_1} <= eps_nu^{1-9iota}. By Cauchy |p_{k,n}| <= eps_nue^{-vs_nu|k|_1}/(r_nuw_n), so with (3.1) |f_k|_{l^2} <= (2/al_nu)N_nu^{1/2}eps_nu^{1-2iota}r_nu^{-1}e^{-vs_nu|k|_1}; |z|_{l^2} <= N_nu^{1/2}r_nu; hence |F^{[1]}| <= c_nu eps_nu^{1-10iota}.
 The k-th coefficient of the added term in P' is at most b_nuK_nu.C_1N_nur_nu^2.(2/al_nu)eps_nue^{-vs_nu|k|_1} <= eps_nue^{-vs_nu|k|_1} (r_nu^2 = eps_nu^{3/4}). So the matrix elements of A'_k, B'_k, C'_k are at most 4eps_nue^{-vs_nu|k|_1}/(r_nu^2w_nw_m), and |F^{[2]}| <= sum_k(2/al_nu)c_nu eps_nu^{1-3iota}r_nu^{-2}e^{-sig_nu|k|_1}r_nu^2 <= c_nu' eps_nu^{1-11iota}. Together
 (4.8)   |F| <= eps_nu^{1-12iota}   on D^{(1)}.

Step 4 (the map Phi_nu). By (3.3) and (3.1), on D^{(2)} (hence on D^{(3)})
   |dF/dth_s| <= eps_nu^{1-13iota},    |dF/dy_s| <= 8eps_nu^{1-27iota},    |dF/dz_n|, |dF/dzt_n| <= 8eps_nu^{1-12iota}/(r_nuw_n).
The distances from D^{(4)} to the complement of D^{(3)} are rho_nu eta_s/8 >= eps_nu^{15iota}/8 in y_s, sig_nu in th_s, r_nuw_n/8 in z_n, zt_n, and 8eps_nu^{1-12iota}/(r_nuw_n) <= r_nuw_n/8 because r_nu^2w_n^2 >= eps_nu^{3/4+3iota}. So the flow Phi^t of F maps D^{(4)} into D^{(3)} for |t| <= 1. Let Phi_nu := Phi^1. It is analytic, real, canonical, gauge equivariant, and on D^{(4)}
 (4.9)   |y_soPhi_nu-y_s| <= eps_nu^{1-13iota},   |th_soPhi_nu-th_s| <= 8eps_nu^{1-27iota},   |z_noPhi_nu-z_n|, |zt_noPhi_nu-zt_n| <= 8eps_nu^{1-12iota}/(r_nuw_n);     so |I_noPhi_nu-I_n| <= eps_nu^{1-14iota} for all n in A_nu
(for n in A'_nu: I_n = z_nzt_n and |z_n|, |zt_n| <= r_nuw_n on D^{(3)}).
We use the norm |(y,th,z,zt)|_* := max{ sup_s|y_s|/eta_s, sup_s|th_s|, sup_n|z_n|/w_n, sup_n|zt_n|/w_n }. By (4.9) and (3.1), |Phi_nu-id|_* <= 8eps_nu^{5/8-15iota} <= eps_nu^{3/5} on D^{(4)}. The set D_{nu+1}' := D_nu(pi_nuO_{nu+1};rho_{nu+1},vs_{nu+1},r_{nu+1}) satisfies rho_{nu+1} <= rho_nu/4, vs_{nu+1} = vs_nu-5sig_nu, r_{nu+1} <= r_nu/4, so the |.|_*-ball of radius
min(rho_nu/4,sig_nu,r_nu/4) >= eps_nu^{3/8}/4 around each of its points is in D^{(4)}. By Cauchy's estimate
 (4.10)   |D Phi_nu-1|_{*->*} <= 4eps_nu^{3/5-3/8} <= eps_nu^{1/5}   on D_{nu+1}'.

Step 5 (the new perturbation on the old modes). By Taylor's formula and (4.7)
   (N^{nf}+P)oPhi_nu = N^{nf}+Nh+P^+,     P^+ := P^{[>=3]}+(P^{low}-P^{low}_K)+Er+int_0^1{G_t,F}oPhi^tdt,     G_t := (1-t)(Nh-P^{low}_K+Er)+P.
On D_{nu+1}': |P^{[>=3]}| <= 2(r_{nu+1}/r_nu)^3eps_nu = 2eps_nu^{1+9/40} by (4.6). |P^{low}-P^{low}_K| <= 3eps_nu sum_{|k|_1 > K_nu}e^{-sig_nu|k|_1} <= 3eps_nue^{-sig_nuK_nu/2}Th_nu = 3Th_nu eps_nu^2. |Er| <= b_nuC_1N_nur_nu^2.2eps_nu^{1-13iota} <= eps_nu^{3/2} on D^{(2)}. So |G_t| <= c_nu eps_nu <= eps_nu^{1-iota} on D^{(2)}, and by (3.3), (3.1) and (4.8) on D^{(3)}
   |{G_t,F}| <= 2b_nu.8eps_nu^{-15iota}sig_nu^{-1}eps_nu^{1-iota}eps_nu^{1-12iota}+2N_nu.64r_nu^{-2}eps_nu^{-3iota}eps_nu^{1-iota}eps_nu^{1-12iota} <= eps_nu^{5/4-17iota}.
As eps_{nu+1} = eps_nu^{6/5}, 9/40 > 1/5, 1/4-17iota > 1/5, we get |P^+| <= eps_{nu+1}/4 on D_{nu+1}' for small delta.

Step 6 (new modes). Let Psi_{nu+1} := Psi_nuoPhi_nu on D_{nu+1}, extended by the identity to the modes in A_{nu+1}\A_nu; the restriction of D_{nu+1} to the modes of A_nu is in D_{nu+1}', and Phi_nu(D_{nu+1}') is in D^{(3)}, which is in D_nu. Hence, going down step by step, for x in D_{nu+1} the points x_{nu+1} := x, x_{nu'} := Phi_{nu'}(x_{nu'+1}) (nu' = nu,...,0) satisfy pi_{nu'}x_{nu'} in D_{nu'},
and Psi_{nu+1}(x) = x_0 is in D^{big}_{nu+1} (each coordinate belongs to a mode of some A_{nu'} for the first time and stays within the bounds of D_{nu'}). We have H_{nu+1} = H_nu+sum_{n in A_{nu+1}\A_nu}E_nI_n+D(I)+[R(Pi_{nu+1}v)-R(Pi_nuv)], D(I) := Z(Pi_{nu+1}I)-Z(Pi_nuI), and therefore
   H_{nu+1}oPsi_{nu+1} = N^{nf}_nu+Nh+P^++sum_{n in A_{nu+1}\A_nu}E_nI_n+D(IoPsi_{nu+1})+[R(Pi_{nu+1}v)-R(Pi_nuv)]oPsi_{nu+1}.
 (a) By (2.8) (all modes in A_{nu+1}\A_nu have |x_n| > L_nu) the last term is at most C delta^{2M}e^{-kap L_nu} = C delta^{2M}eps_{nu+1}^2 <= eps_{nu+1}/8.
 (b) Claim: |D(IoPsi_{nu+1})-D(I)| <= eps_{nu+1}/8 on D_{nu+1}. For n in A_nu let nu(n) be the first index with n in A_{nu(n)}. By (4.9) |I_noPsi_{nu+1}-I_n| <= sum_{nu(n) <= nu' <= nu}eps_{nu'}^{1-14iota} <= 2eps_{nu(n)}^{1-14iota}; for the new modes I_n does not change. In all cases |x_n| <= 2L_{nu(n)}, so eps_{nu(n)} = e^{-(5kap/12)L_{nu(n)}} <= e^{-(5kap/24)|x_n|}.
  Moreover d_nD(I) = int_0^1sum_{m in A_{nu+1}\A_nu}(d_md_nZ)(...)I_mdt for n in A_nu. So by (Z1) and the mean value theorem
     |D(IoPsi_{nu+1})-D(I)| <= C sum_{n in A_nu}sum_{m in A_{nu+1}\A_nu}(1+|x_n|)^A eps_{nu(n)}^{1-14iota}e^{-(mu/4)|x_n-x_m|}|I_m|.
  If m is not in S, then |I_m| <= r_{nu+1}^2 = eps_{nu+1}^{3/4}, |x_m| > L_nu, and since mu/4 >= kap, eps_{nu(n)}^{1-14iota}e^{-(mu/4)|x_n-x_m|} <= e^{-(5kap/24)(1-14iota)|x_m|} <= e^{-(5kap/24)(1-14iota)L_nu} = eps_nu^{(1-14iota)/2} = eps_{nu+1}^{(5/12)(1-14iota)}. As 5/12+3/4 > 1, these terms are at most c_nu eps_{nu+1}^{1.1}.
  If m is in S (only in case (I)), then |x_m| > 2L_nu. For n in A'_nu, |x_n| <= L_nu, so |x_n-x_m| > L_nu. For n in S_nu, |x_n| < |x_m|, so |x_n| <= |x_m|/2 and |x_n-x_m| >= |x_m|/2 > L_nu. So e^{-(mu/4)|x_n-x_m|} <= e^{-kap L_nu} = eps_{nu+1}^2, and these terms are at most c_nu eps_{nu+1}^2. This proves the claim.
 (c) D(I) = D(I(y))+sum_{n in A'_{nu+1}}(d_nD)(I(y))z_nzt_n+D^{[>=2]}, and |D^{[>=2]}| <= C sup_n|z_nzt_n|sum_m|z_mzt_m| <= Cr_{nu+1}^4 = C eps_{nu+1}^{3/2} on D_{nu+1}, as in the start.
 The terms sum E_nI_n over the new modes, D(I(y)), sum(d_nD)(I(y))z_nzt_n and Nh together with N^{nf}_nu give exactly N^{nf}_{nu+1}. So P_{nu+1}, the sum of P^+, (a), the difference in (b) and D^{[>=2]}, satisfies |P_{nu+1}| <= eps_{nu+1} on D_{nu+1}. It is real and gauge invariant. This proves Proposition 7. QED

(In case (F), S_nu = S for all nu, and Y_{nu+1} = Y_nu = Y.)

## 5. Most amplitudes survive

Let Prob be the normalized product measure on Y = prod_{s in S}[eta_s,2eta_s] and O := {y in Y : pi_nuy in O_nu for all nu}; O is compact.

LEMMA 8. Prob(Y\O) <= C delta^{2p}.
Proof. Y\O is the union over nu of Zone_nu := {y : pi_nuy in O_nu, and for some k in Kk_nu and i in {0,...,5} an eigenvalue of L_i at pi_nuy has modulus < al_nu}. Fix nu, k, i, and let j in S_nu be an index with |k_j| = max|k_s| >= 1. Let y, y' in O_nu differ only in the coordinate j, t := y'_j-y_j > 0. All L_i are of the form "diagonal part from E and Z" + "part from g_{nu'}, Qh_{nu'}, nu' < nu".
The diagonal part is a diagonal operator in the standard basis (of C, C^{A'_nu}, C^{A'_nu x A'_nu}), whose entries are k.E+sum k_sd_sZ(I(y))+s_1(E_n+d_nZ(I(y)))+s_2(E_m+d_mZ(I(y))) with s_1, s_2 in {-1,0,1}. By (2.9) with S' = S_nu (the segment from y to y' is in Y_nu) sgn(lam k_j) times its increment from y to y' is >= (p|lam|/4)|k_j|eta_j^{p-1}t as a quadratic form.
The other part depends on y_j only through the terms with j in S_{nu'}, that is nu' >= nu(j), nu(j) the first index with j in S_{nu(j)}. By (4.2), with m_{nu'}(y,y') = t/eta_j and |k_s| <= |k_j|, the norm of its increment is at most
   sum_{nu(j) <= nu' < nu}(b_{nu'}|k_j|eps_{nu'}^{1-25iota}+2eps_{nu'}^{1/4-14iota})t/eta_j <= |k_j|eps_{nu(j)}^{1/4-15iota}t/eta_j <= (p|lam|/8)|k_j|eta_j^{p-1}t       for small delta, since eta_j^p >= eps_{nu(j)}^{6iota} by (3.1).
So sgn(lam k_j)(L_i(y')-L_i(y)) >= (p|lam|/8)eta_j^{p-1}t. By Weyl's inequality the l-th eigenvalue of sgn(lam k_j)L_i, in increasing order, increases at least by (p|lam|/8)eta_j^{p-1}t. So for fixed values of the other coordinates the set of the y_j for which y is in O_nu and the l-th eigenvalue is in (-al_nu,al_nu) has diameter at most 16al_nu/(p|lam|eta_j^{p-1}), and its
normalized measure in [eta_j,2eta_j] is at most 16al_nu/(p|lam|eta_j^p) <= C eps_nu^{8iota-6iota}. By Fubini and summation over k, i, l (at most #Kk_nu.(1+2N_nu+3N_nu^2) triples, a slow number) Prob(Zone_nu) <= eps_nu^{iota} for small delta. sum_nu eps_nu^{iota} <= 2eps_0^{iota} = 2delta^{(2M-1)iota} <= 2delta^{2p}. QED
(The sets O_nu need not be connected; no function is extended. (4.2) holds for all pairs of points.)

## 6. The limit; proof of Theorem D

Fix y in O (non-empty for small delta) and write x(th) := (y,th,0,0), th in R^S. All maps Psi_nu, Phi_nu are extended by the identity to the other modes; |.|_* is defined with suprema over all modes. For every nu, pi_nux(th) is in D_nu.
Convergence. By (4.10) and because Phi_{nu'} maps D'_{nu'+1} into D_{nu'}, the map Phi_{nu'}o...oPhi_{nu-1} increases the |.|_*-length of C^1 curves in D_nu at most by the factor prod(1+eps_j^{1/5}) <= 2. The segment from x(th) to Phi_nu(x(th)) lies in D_nu, since |Phi_nu-id|_* <= eps_nu^{3/5} < min(rho_nu,r_nu) and all points are real. So
 (6.1)   |Psi_{nu+1}(x(th))-Psi_nu(x(th))|_* <= 2eps_nu^{3/5}.
Let q(.) denote the map (y,th,z,zt) -> (q_s = y_s^{1/2}e^{-i th_s}, q_n = z_n); on the real points of D^{big} it is Lipschitz continuous from |.|_* to ||.||_a with a constant C, because y_s^{1/2} <= Cdelta w_s. Put Vv_nu(th) := q(Psi_nu(x(th))). By (6.1) Vv_nu converges, uniformly in th, in the norm ||.||_a to a limit Vv(th), ||Vv-Vv_nu||_a <= C eps_nu^{3/5}. In the weaker norm ||.||_{a/2}
each Vv_nu is continuous on T^S with the product topology (it is y_s^{1/2}e^{-i th_s} for s in S\S_{nu-1}, and these terms are <= Cdelta e^{-a|x_s|} in the weaker norm). So Vv : T^S -> X_{a/2} is continuous. We also note |Vv(th)_s-y_s^{1/2}e^{-i th_s}| <= C eps_0^{3/5}y_s^{1/2}, |Vv(th)_n| <= C eps_0^{3/5}w_n for n not in S.
Frequencies. Let s in S_nu. By Step 1 and (Z1), |om_{nu+1,s}(y)-om_{nu,s}(y)| <= 2eps_nu^{1-15iota}+C sum_{m in S_{nu+1}\S_nu}(1+|x_s|)^Ae^{-(mu/4)|x_s-x_m|} <= eps_nu^{1-16iota} (as in Step 6 (b), |x_s-x_m| > L_nu). So om_s := lim om_{nu,s}(y) exists, |om_s-om_{nu,s}(y)| <= 2eps_nu^{1-16iota} for s in S_nu, and |om_s-E_s| <= |d_sZ(I(y))|+... <= C delta^{2p} by (Z3).
If k in Z^S has finite support and k != 0, then for large nu k is in Kk_nu and |k.om| >= al_nu-K_nu 2eps_nu^{1-16iota} > 0. So the om_s are linearly independent over Q.
Dynamics. Put omb_{nu,s} := om_{nu,s}(y) for s in S_nu and omb_{nu,s} := om_s for s in S\S_nu; then sup_s|omb_{nu,s}-om_s| -> 0. Let xi_nu(t) := Psi_nu(x(th+t omb_nu)). On the modes of A_nu, x(th+t omb_nu) solves the Hamiltonian system of N^{nf}_nu (z = zt = 0 is invariant, y' = 0, th' = om_nu(y)). As Psi_nu is canonical and N^{nf}_nu = H_nuoPsi_nu-P_nu,
   d/dt xi_nu = X_{H_nu}(xi_nu)-DPsi_nu X_{P_nu}(x(th+t omb_nu))    on the modes of A_nu.
By Cauchy's estimates at the points x(.) (distances rho_nu eta_s, vs_nu >= 1/2, r_nuw_n) |X_{P_nu}|_* <= max(eps_nu^{1-15iota}, 2eps_nu^{1-6iota}, eps_nu^{5/8-3iota}) <= eps_nu^{3/5}, and |DPsi_nu|_{*->*} <= 2. In the coordinates q: for q^{(nu)}(t) := Vv_nu(th+t omb_nu) and n in A_nu
 (6.2)   q^{(nu)}_n(t) = q^{(nu)}_n(0)-i int_0^t (d(H_0+Z+R)/dqt_n)(Pi_nuq^{(nu)}(t'))dt' + O(|t|eps_nu^{3/5}).
Let nu -> infinity. By the uniform convergence, sup_s|omb_{nu,s}-om_s| -> 0 and the Lipschitz continuity of Vv_nu in th (with respect to sup_s|th_s|, constant C, by (4.10)), q^{(nu)}(t) -> q(t) := Vv(th+t om) in ||.||_a, uniformly for t in bounded intervals, and ||Pi_nuq^{(nu)}-q||_{a/2} -> 0, because ||(1-Pi_nu)v||_{a/2} <= e^{-aL_nu}||v||_a. By Proposition 4 (for a/2), (2.7) and Lemma 5,
X_{H_0+Z+R} is a continuous map from a ball of X_{a/2} to X_{a/2} (for X_R: the components are analytic and bounded by C e^{-kap_{a/2}|x_k|} on a ball; Schwarz's lemma gives a Lipschitz bound with the same weight on a smaller ball). So q_n(t) = q_n(0)-i int_0^t(d(H_0+Z+R)/dqt_n)(q(t'))dt' for every mode n; the integrand is continuous in t with values in X_{a/2}, so q is a C^1 solution of q' = X_{H_0+Z+R}(q) in X_{a/2}. By Proposition 4 (i), Phi(q(t)) solves the Hamiltonian system of H_0+P, that is,
        u(t) = sum_n Phi(q(t))_npsi_n = U_y(th+t om),      U_y(th) := sum_n Phi(Vv(th))_npsi_n,
solves (NLS) (in l^2: X_{a/2} is continuously embedded in l^2 by (P2)). U_y : T^S -> l^2 is continuous.
Estimates. By Proposition 4 (i), |Phi(v)_n-v_n| <= C||v||_a^{2p+1}e^{-4a|x_n|} with ||v||_a <= Cdelta. So <U_y(th),psi_n>-Vv(th)_n is at most C delta^{2p+1}e^{-4a|x_n|}. For s in S, y_s^{1/2} >= delta w_s in case (I) and y_s^{1/2} >= delta in case (F), so this is <= C delta^{2p}y_s^{1/2}. With eps_0^{3/5} <= delta^{2p+1} this gives the bounds in Theorem D for the coefficients.
By (P3), |U_y(th)(x)| <= sum_n Cdelta e^{-2a|x_n|}(1+|x_n|)^{A_0}e^{-(mu/2)|x-x_n|} <= Cdelta e^{-a|x|}.
Injectivity. By (4.10) the maps th -> Psi_nu(x(th))-x(th) are Lipschitz continuous in |.|_* with respect to |th|_infty with a constant <= prod(1+eps_j^{1/5})-1 <= 1/2, and they are 2pi-periodic in every th_s. The same holds for the limit. If q-coordinates of the limits for th and th' agree, then (the y-components are positive) the th-components agree modulo 2pi: th+g(th) = th'+g(th')+2pi m with m in Z^S,
g the th-component of the difference. Put th'' = th'+2pi m. g is a uniform limit of functions that depend on finitely many angles only, so g(th'') = g(th'). Hence th-th'' = g(th'')-g(th) is bounded and |th-th''|_infty <= |th-th''|_infty/2, so th = th''. Phi is injective on a small ball of X_{a/2}, because Phi-id has a Lipschitz constant <= 1/2 there (Proposition 4 (i)). So U_y is injective.
Bohr-Fourier coefficient. As om has linearly independent components, the flow th+t om on T^S is uniquely ergodic, and lim_T T^{-1}int_0^T<u(t),psi_s>e^{i(om_st+th_s)}dt = int_{T^S}<U_y(th'),psi_s>e^{i th'_s}dth' = y_s^{1/2}(1+O(delta^{2p})). A function th -> U_y(th) that is continuous on the compact group T^S gives an almost periodic function t -> U_y(th+t om). Theorem D is proved; the measure
estimate is Lemma 8 (O in the theorem is the set O of Section 5). QED

Remark (regularity). In case (F) all maps Psi_nu(x(th)) are analytic for |Im th_s| < 1/2 and converge uniformly there. So U_y is real-analytic, and the tori are real-analytic embedded tori of dimension |S|.

## 7. Proof of Corollary E

Let eps_0 be so small that (L) holds for |eps| <= eps_0, and C theta_p^{-1/4}|eps|^{1/2} <= 1/2 in Lemma 1. By Lemma 1 the centres of theta_p-good modes have density >= 1/2 almost surely. Hence for almost every V one can choose good modes s_1, s_2,... with |x_{s_1}| >= R_0(V,p) and |x_{s_{i+1}}| >= 2|x_{s_i}|. Apply Theorem D in the cases (I) and (F). QED
