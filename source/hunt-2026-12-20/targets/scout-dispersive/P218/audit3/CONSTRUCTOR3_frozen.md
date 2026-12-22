# P218, third note: long-time localization for the non-linear random Schroedinger equation with fixed hopping, for almost every potential; almost-periodic approximate solutions

scout-dispersive, 22 December 2026. AI-generated, not yet audited. The proof uses Theorem B (iii) of CONSTRUCTOR2.md (same folder, not yet audited) and localization theorems from the literature; everything else is proved here.

## 0. Question and result

Bourgain and Wang (J. Eur. Math. Soc. 10 (2008), arXiv:0805.4632) ask for almost-periodic solutions of i u_t = (eps Delta + V)u + delta|u|^{2p}u on Z^d with random V (problem P218). This is open. A weaker question is whether localized solutions stay localized for long times when the non-linear term is small. All results of this kind that I found for
the Schroedinger equation with times longer than the inverse square of the non-linear coupling treat the hopping eps Delta AND the non-linear term as small perturbations of the diagonal operator V ("atomic limit"): Wang-Zhang 2009, Cong-Shi-Zhang 2021, Cong-Shi-Wu 2024, and L. Mi, Y. Sun, P. Wang, J. Zhao, arXiv:2612.26818 (16 December 2026). The last paper says:
"A more challenging problem is to establish long-time localization beyond the atomic limit, where the hopping coefficient is fixed in a regime in which the underlying linear operator exhibits localization, and only the nonlinear term is treated as a perturbation." They add that the method of De Roeck, Huveneers and Prosniak (Comm. Math. Phys. 406 (2025) 155), who
solved this for the Klein-Gordon chain, "does not directly extend to the nonlinear Schroedinger equation". The missing information is the small denominators E_{n_1}+...+E_{n_r}-E_{m_1}-...-E_{m_r}. Theorem B (iii) of CONSTRUCTOR2.md gives lower bounds for all of them, for almost every V. Here is the consequence.

SETTING. As in CONSTRUCTOR2.md: d >= 1, eps != 0, H = eps Delta + V on l^2(Z^d), V_x independent with densities <= rho and supports in [-W,W], |x| the sup norm. We assume localization in the form
 (L) almost surely H has pure point spectrum with simple eigenvalues E_n and real normalized eigenfunctions psi_n (n in N), and E sum_n|psi_n(x)||psi_n(y)| <= C_L e^{-mu|x-y|} for all x, y, with some mu > 0.
(L) is known for i.i.d. V_x with bounded density of compact support if d = 1 and eps != 0 is arbitrary (Kunz-Souillard), and if d >= 2 and |eps| <= eps_0(d, density) (Aizenman-Molchanov, Aizenman); the places are given in CONSTRUCTOR2.md, Sections 0 and 7. For every n we fix a centre x_n of psi_n:
|psi_n(x_n)|^2 >= c_d(1+|x_n|)^{-d-1}, c_d = 1/sum_x(1+|x|)^{-d-1}. The equation is
 (NLS)   i u_t = Hu + lam |u|^{2p}u     on Z^d,      p >= 1 an integer, lam real.
It is globally well-posed in l^2(Z^d) (H is bounded, the non-linear map is locally Lipschitz, the l^2 norm is conserved). For a weight w : Z^d -> [1,infinity) let |||u|||_w = sum_n w(x_n)|<u,psi_n>|. We use weights with
 (W)     w(x) <= C_0 w(y) e^{a|x-y|} for all x, y,   and   w(x) >= c_0 (1+|x|)^s,
for example w(x) = e^{a|x|} (every s is allowed), and w(x) = (1+|x|)^s (every a > 0 is allowed). C denotes constants that may depend on V, but not on t, delta or the solution.

THEOREM C. Assume (L). There is a set of potentials V of probability one such that for each V in this set and each integer p >= 1 the following holds.
 (i) Let lam be real, M >= 1 and 0 < a < mu. There is s_* = s_*(M,p,d) such that for every weight w with (W), s = s_*, there are delta_0 > 0 and C with the following property. If u solves (NLS) and delta := |||u(0)|||_w <= delta_0, then for all |t| <= delta^{-M}
        |||u(t)|||_w <= 2 delta      and      sum_n w(x_n) | |<u(t),psi_n>| - |<u(0),psi_n>| | <= C delta^{2p+1}.
 (ii) (fixed hopping, small coupling) Let 0 < a < a' < mu. There is C_* = C_*(V,a,a') such that for all M >= 1 and R_0 > 0 there is lam_0 > 0 with: if |lam| <= lam_0 and sum_x e^{a'|x|}|u(0,x)| <= R_0, then
        sum_x e^{a|x|}|u(t,x)| <= C_* sum_x e^{a'|x|}|u(0,x)|      for all |t| <= |lam|^{-M}.
 (iii) (almost-periodic approximate solutions) Let lam be real, M, N >= 1, 0 < a < mu. There is s_* = s_*(M,N,p,d) such that for every weight w with (W), s = s_*, there is delta_0 > 0 with: for every solution u of (NLS) with delta := |||u(0)|||_w <= delta_0 there is an almost-periodic function U : R -> l^2(Z^d) with U(0) = u(0),
        |||i U_t - HU - lam|U|^{2p}U|||_w <= delta^N for ALL real t,      and      |||u(t)-U(t)|||_w <= delta^N for |t| <= delta^{-M}.
In (iii) U(t) = sum_n Phi_n( (v_k e^{-i Om_k t})_k ) psi_n with a smooth map Phi close to the identity, a sequence v with sum_k w(x_k)|v_k| <= 2delta and real frequencies Om_k = E_k + O(delta^{2p}).

In words: at fixed hopping in the localized regime (in d = 1: at every hopping, that is for arbitrarily weak disorder), for almost every potential, exponentially localized data stay exponentially localized for times |lam|^{-M}, for every M. All localized solutions of small size are almost periodic (in general with infinitely many frequencies) up to an error delta^N for times delta^{-M},
and for every small localized initial value there is an almost-periodic function that solves the equation up to delta^N for all times.

Idea. In the basis psi_n the equation is a Hamiltonian system with frequencies E_n and an interaction that decays exponentially in the distances of the centres, with constants that are polynomial in |x_n|. The usual Birkhoff normal form removes all non-resonant terms up to a high order. The divisors are bounded below by a power of the largest |x_n| in the monomial. This loss is harmless in
weighted l^1 spaces, because in the vector field at least three factors are present: one of them carries the weight and another one pays for the loss (Lemma 2).

## 1. Properties of H that are used

Almost surely the following holds.
 (P1) H has pure point spectrum, the eigenvalues E_n are simple, (psi_n) is a real orthonormal basis of l^2(Z^d).
 (P2) #{n : |x_n-x| <= j} <= C(1+|x|)^{2d+1}(1+j)^{2d+1} for all x in Z^d, j >= 0; so for each c > 0: sum_n e^{-c|x_n-x|} <= C(c)(1+|x|)^{2d+1}. (Since sum_n|psi_n(y)|^2 = 1, at most c_d^{-1}(1+|y|)^{d+1} of the x_n are equal to y. Sum over |y-x| <= j. Here C is deterministic.)
 (P3) For every mu_1 < mu there is C with |psi_n(y)| <= C(1+|x_n|)^{A_0}e^{-mu_1|y-x_n|} for all n and y, A_0 = 5(d+1)/2. Proof: let Q(x,y) = sum_n|psi_n(x)||psi_n(y)|. By (L) the expectation of sum_{x,y}(1+|x|)^{-d-1}(1+|y|)^{-d-1}e^{mu|x-y|}Q(x,y) is finite. So almost surely Q(x,y) <= C(1+|x|)^{d+1}(1+|y|)^{d+1}e^{-mu|x-y|}. Since |psi_n(x_n)||psi_n(y)| <= Q(x_n,y),
      |psi_n(x_n)| >= c_d^{1/2}(1+|x_n|)^{-(d+1)/2} and 1+|y| <= (1+|x_n|)(1+|y-x_n|), the claim follows.
 (P4) For every r >= 1 there are gamma_r > 0 (depending on V) and tau_r (depending only on r and d) such that for all n, m in N^r with {n_1,...,n_r} != {m_1,...,m_r} as multisets
        | E_{n_1}+...+E_{n_r} - E_{m_1}-...-E_{m_r} | >= gamma_r <n,m>^{-tau_r},     <n,m> := 1+max(|x_{n_1}|,...,|x_{n_r}|,|x_{m_1}|,...,|x_{m_r}|).
      Proof: after cancellation the left side is |k.E'| with a vector k != 0 of integers, |k| <= 2r, and at most 2r distinct eigenvalues (k != 0 because the multisets are different; distinct indices belong to distinct eigenvalues by (P1)). Use Theorem B (iii) of CONSTRUCTOR2.md for all numbers m' <= 2r of eigenvalues, with exponent tau = m'.
We fix V with (P1)-(P4) for all r (this is an event of probability one that does not depend on p, lam, M, w).

## 2. Polynomials with localized coefficients

Fix a in (0,mu) and a weight w with (W). Let l^1_w be the Banach space of complex sequences q = (q_n) with ||q||_w = sum_n w(x_n)|q_n| < infinity. It is contained in l^1 and in l^2. For n, m in N^r put q_n = q_{n_1}...q_{n_r}, qb_m = conj(q_{m_1})...conj(q_{m_r}), and let diam(n,m) be the diameter of the set of the 2r centres x_{n_i}, x_{m_i}.
For r >= 2, b in (a,mu), A >= 0 let Pol_r(b,A) be the set of all F = (F_{n,m}), n, m in N^r, that are symmetric in n and symmetric in m, real in the sense F_{m,n} = conj(F_{n,m}), and have finite norm
        |F|_{b,A} = sup |F_{n,m}| <n,m>^{-A} e^{b diam(n,m)}.
F(q) = sum F_{n,m}q_nqb_m is a real-valued function (for s >= A the series converges absolutely on l^1_w). Its vector field is X_F(q)_k = -i dF/d(conj q_k) = -i r sum_{n in N^r, m' in N^{r-1}} F_{n,(k,m')} q_n qb_{m'}.

LEMMA 1. In the coordinates q_n = <u,psi_n> the equation (NLS) is q' = Y(q), Y = X_{H_0}+X_P, where H_0 = sum_n E_n|q_n|^2, X_{H_0}(q)_k = -iE_kq_k, and P(q) = (lam/(p+1)) sum_x|u(x)|^{2p+2} is in Pol_{p+1}(b,(2p+2)A_0) for every b < mu.
Proof. dP/d(conj q_k) = lam sum_x |u|^{2p}u psi_k. The coefficients are P_{n,m} = (lam/(p+1)) sum_y prod_i psi_{n_i}(y)psi_{m_i}(y). They are real and symmetric. By (P3) with b < mu_1 < mu, |P_{n,m}| <= C<n,m>^{(2p+2)A_0} sum_y e^{-mu_1S(y)}, S(y) = sum_i(|y-x_{n_i}|+|y-x_{m_i}|). S(y) >= diam(n,m) and S(y) >= |y-x_{n_1}|, so
mu_1S(y) >= b diam(n,m)+(mu_1-b)|y-x_{n_1}|. Sum over y. QED

LEMMA 2. Let r >= 2, F in Pol_r(b,A), b > a, s >= A+2d+1. For all non-negative sequences f_1,...,f_{2r-1}
        sum_k sum_{l in N^{2r-1}} w(x_k) |F_{(k,l)}| f_1(l_1)...f_{2r-1}(l_{2r-1}) <= C |F|_{b,A} ||f_1||_w...||f_{2r-1}||_w,
where F_{(k,l)} means F_{n,m} with k and l distributed over the 2r places in any fixed way. So X_F is a bounded homogeneous (real) polynomial map of degree 2r-1 from l^1_w to itself: ||X_F(q)||_w <= C|F|_{b,A}||q||_w^{2r-1}, ||DX_F(q)v||_w <= C|F|_{b,A}||q||_w^{2r-2}||v||_w.
Proof. Fix l. Let D be the diameter of the set of the centres of k and l. Then w(x_k) <= C_0w(x_{l_1})e^{aD}. As 2r-1 >= 3 there is a second index l_2, and 1+max|x| <= (1+|x_{l_2}|)(1+D). Hence, with D >= |x_k-x_{l_2}| and (P2),
  sum_k w(x_k)|F_{(k,l)}| <= C_0|F|w(x_{l_1})(1+|x_{l_2}|)^A sum_k(1+D)^Ae^{-(b-a)D} <= C|F|w(x_{l_1})(1+|x_{l_2}|)^A sum_k e^{-(b-a)|x_k-x_{l_2}|/2} <= C|F|w(x_{l_1})(1+|x_{l_2}|)^{A+2d+1} <= C|F|w(x_{l_1})w(x_{l_2}).
Multiply by f_1(l_1)...f_{2r-1}(l_{2r-1}), sum over l, and use w >= 1. QED

For polynomials G, F let {G,F} = -i sum_k ( dG/dq_k dF/d(conj q_k) - dG/d(conj q_k) dF/dq_k ).

LEMMA 3. If F in Pol_r(b,A), G in Pol_{r'}(b,A') and a < b' < b, then {G,F} is in Pol_{r+r'-1}(b',A+A'+2d+1).
Proof. {G,F} is real and has r+r'-1 factors of each type. Before symmetrization the coefficients are sums of two terms of the form -+ i r r' sum_k G_{(k,n'),m'}F_{n'',(k,m'')} (n' in N^{r'-1}, m' in N^{r'}, n'' in N^r, m'' in N^{r-1}), and the same with the roles of n and m exchanged. Let D_1, D_2 be the diameters of the sets of centres of (k,n',m') and (k,n'',m''),
and let D and <n,m> belong to n = (n',n''), m = (m',m''). Both sets contain x_k, so D <= D_1+D_2; and <(k,n'),m'> <= <n,m>(1+D_1), <n'',(k,m'')> <= <n,m>(1+D_2), because m' and n'' are not empty. So the sum over k is at most
  C|F||G|<n,m>^{A+A'} sum_k (1+D_1)^{A'}(1+D_2)^Ae^{-b(D_1+D_2)} <= C|F||G|<n,m>^{A+A'}e^{-b'D} sum_k e^{-(b-b')|x_k-x_{m'_1}|/2} <= C|F||G|<n,m>^{A+A'+2d+1}e^{-b'D},   by (P2). QED

LEMMA 4 (homological equation). Let G be in Pol_r(b,A). Let Z_{n,m} = G_{n,m} if {n} = {m} as multisets, Z_{n,m} = 0 otherwise, and F_{n,m} = iG_{n,m}/(E_{n_1}+...+E_{n_r}-E_{m_1}-...-E_{m_r}) if {n} != {m}, F_{n,m} = 0 otherwise. Then F is in Pol_r(b,A+tau_r), Z is in Pol_r(b,A), and {H_0,F}+G = Z. Moreover Z(q) = sum_{n in N^r} zeta_n|q_{n_1}|^2...|q_{n_r}|^2 with real
zeta_n, so X_Z(q)_k = -i(dZ/dI_k)q_k, where I_k = |q_k|^2 and dZ/dI_k is real.
Proof. {H_0,q_nqb_m} = -i(E_{m_1}+...+E_{m_r}-E_{n_1}-...-E_{n_r})q_nqb_m = i Om q_nqb_m, where Om is the denominator, and i Om (iG_{n,m}/Om) = -G_{n,m}. F is real because Om changes its sign if n and m are exchanged. The bound is (P4). If {n} = {m}, then q_nqb_m = prod|q_{n_i}|^2 and G_{n,m} = G_{n,n} is real by the symmetries. QED

Vector fields. For C^1 vector fields X, Y on an open set of the real Banach space l^1_w let [X,Y] = DY.X - DX.Y. For F, G in classes Pol with exponents A <= s-2d-1, b > a, whose bracket {G,F} is also in such a class,
  (2.1)   [X_F,X_G] = X_{{G,F}},      [X_F,X_{H_0}] = X_{{H_0,F}}.
Proof: dK.X_F = {K,F} for every polynomial K, because F is real (the conjugate of X_F(q)_k is i dF/dq_k). So the component k of [X_F,X_G] is -i{dG/d(conj q_k),F}+i{dF/d(conj q_k),G} = -i d/d(conj q_k){G,F}. For finitely many variables this is an algebraic identity. In general restrict all coefficients to indices <= K and let K -> infinity; all sums converge absolutely by Lemmas 2 and 3. QED

Flows. Let F be in Pol_r(b,A), b > a, s >= A+2d+1, r >= 2. By Lemma 2 there is a radius such that for smaller ||v||_w the flow Phi^t(v) of X_F exists for |t| <= 1 in l^1_w, is smooth in v, and
  (2.2)   ||Phi^t(v)||_w <= 2||v||_w,    ||Phi^t(v)-v||_w <= C||v||_w^{2r-1},    ||DPhi^t(v)-1|| <= C||v||_w^{2r-2} <= 1/2.
For a C^1 vector field X let (Phi^{t*}X)(v) = DPhi^t(v)^{-1}X(Phi^t(v)). If X = X_G as in (2.1) (or X = X_{H_0}), then d/dt Phi^{t*}X_G = Phi^{t*}[X_F,X_G] = Phi^{t*}X_{{G,F}}. So by Taylor's formula, with ad G = {G,F} and Phi = Phi^1,
  (2.3)   Phi^*X_G = sum_{i=0}^{J} (1/i!) X_{ad^iG} + int_0^1 ((1-t)^J/J!) Phi^{t*}X_{ad^{J+1}G} dt,      and the same with H_0 in the place of G (ad H_0 = {H_0,F}).
If q = Phi(v), then q' = X(q) is equivalent to v' = (Phi^*X)(v).

## 3. The normal form

PROPOSITION 5. Let J >= 1 and 0 < a < mu. There is s_1 = s_1(J,p,d) such that for every weight w with (W), s = s_1, there are a radius R_1 > 0 and a smooth map Phi from the ball {||v||_w < R_1} of l^1_w onto an open set that contains {||q||_w < R_1/2}, with smooth inverse there, such that q = Phi(v) transforms q' = Y(q) into
  (3.1)   v' = Y_J(v) := X_{H_0}(v) + X_{Z_1}(v)+...+X_{Z_J}(v) + R(v),        ||R(v)||_w <= C||v||_w^{2(J+1)p+1},
where Z_i is in some Pol_{ip+1} and is of the form in Lemma 4 (a real function of the |v_k|^2). Moreover ||Phi(v)-v||_w <= C||v||_w^{2p+1}, the same for the inverse, and ||DPhi(v)|| <= 2.
Proof. All polynomials below are in classes Pol_r(b,A) with b > a; their number and the exponents A are bounded by numbers that depend only on J, p, d: we start with b close to mu and A = (2p+2)A_0, every bracket costs an arbitrarily small part of b and 2d+1 in A, every homological equation costs tau_r in A. So we can choose s_1 larger than all A+2d+1, and Lemma 2 applies to all of them.
We say that a polynomial in Pol_{ip+1} has index i. If G has index i and F has index j, then {G,F} has index i+j. We construct maps Phi_1,...,Phi_J such that after the transformation q = Phi_1 o ... o Phi_j(v) the equation is
  (3.2)   v' = X_{H_0} + X_{Z_1}+...+X_{Z_j} + X_{P_{j,j+1}}+...+X_{P_{j,J}} + R_j,
where P_{j,i} has index i and R_j is smooth near 0 with ||R_j(v)||_w <= C||v||_w^{2(J+1)p+1}. For j = 0 this is Lemma 1: P_{0,1} = P, P_{0,i} = 0 for i > 1, R_0 = 0. Given (3.2) for j-1, let F_j and Z_j be the solution of {H_0,F_j}+P_{j-1,j} = Z_j (Lemma 4), and let Phi_j be the time-one map of X_{F_j}. Apply (2.3) with F = F_j to H_0, Z_1,...,Z_{j-1}, P_{j-1,j},...,P_{j-1,J}.
The terms are: X_{H_0}; X_{ad H_0} = X_{Z_j-P_{j-1,j}}, which together with the term i = 0 of P_{j-1,j} gives X_{Z_j}; X_{Z_1},...,X_{Z_{j-1}}; and terms with a larger index: (1/i!)ad^iH_0 with i >= 2 has index ij >= j+1, (1/i!)ad^iG with i >= 1 and G of index g >= 1 has index g+ij >= j+1, and P_{j-1,i} with i > j. The terms with index j+1,...,J are collected in P_{j,j+1},...,P_{j,J}.
The finitely many terms with index > J, the integrals in (2.3) (index >= J+1) and Phi_j^*R_{j-1} are put into R_j; by Lemma 2 and (2.2) they are bounded by C||v||_w^{2(J+1)p+1} for small ||v||_w. This is (3.2) for j. After J steps we obtain (3.1) with Phi = Phi_1 o ... o Phi_J. The bounds for Phi follow from (2.2) (F_j has index j >= 1, so 2r-1 = 2jp+1 >= 2p+1). QED

## 4. Proof of Theorem C (i)

Let J be the smallest integer with 2Jp >= M, s_* = s_1(J,p,d), and let Phi, Y_J, R be as in Proposition 5. Let q(0) = (<u(0),psi_n>), delta = ||q(0)||_w <= delta_0, v(0) = Phi^{-1}(q(0)), so ||v(0)||_w <= delta+C delta^{2p+1}. Let v(t) be the solution of (3.1) in l^1_w with this initial value, as long as ||v(t)||_w < 3delta/2. By Lemma 4 the equation for the component k is
v_k' = -i Om_k v_k + R(v)_k with real Om_k(t) = E_k + sum_i dZ_i/dI_k (at I = |v(t)|^2). With th_k(t) = int_0^t Om_k we have (e^{i th_k}v_k)' = e^{i th_k}R(v)_k, so | |v_k(t)|-|v_k(0)| | <= |int_0^t |R(v(t'))_k|dt'|. Hence for |t| <= delta^{-M}
  (4.1)   sum_k w(x_k) sup_{t' between 0 and t} | |v_k(t')|-|v_k(0)| | <= |int_0^t ||R(v(t'))||_w dt'| <= C delta^{-M}delta^{2(J+1)p+1} <= C delta^{2p+1}.
So ||v(t)||_w <= delta+C delta^{2p+1} < 3delta/2 if delta_0 is small, and v exists with this bound for all |t| <= delta^{-M}. Then q(t) = Phi(v(t)) solves q' = Y(q) in l^1_w, sum q_n(t)psi_n solves (NLS) in l^2, and by uniqueness it is u(t). Finally ||q(t)||_w <= ||v(t)||_w+C||v(t)||_w^{2p+1} <= 2delta, and
sum_k w(x_k)| |q_k(t)|-|q_k(0)| | <= ||q(t)-v(t)||_w + (4.1) + ||v(0)-q(0)||_w <= C delta^{2p+1}. QED

## 5. Proof of Theorem C (iii)

Choose J = J(M,N,p) with 2(J+1)p+1-2M >= N+1 and 2Jp >= M, put s_* = s_1(J,p,d), and let v(t) be as in Section 4 with this J (Section 4 used only 2Jp >= M). Let Om_k(I) = E_k+sum_i dZ_i/dI_k(I), Om_k = Om_k(|v(0)|^2), V_k(t) = v_k(0)e^{-i Om_k t}, Q(t) = Phi(V(t)), U(t) = sum_n Q_n(t)psi_n. |V_k(t)| = |v_k(0)|, so ||V(t)||_w = ||v(0)||_w <= 3delta/2 for all real t, and V' = Y_J(V)-R(V).
U is almost periodic: V(t) = sum_k v_k(0)e^{-i Om_k t}e_k (e_k the unit sequences) converges in l^1_w uniformly in t, so V is a uniform limit of trigonometric polynomials with values in l^1_w, that is, an almost-periodic function. Phi is Lipschitz continuous on the ball, l^1_w is continuously embedded in l^2, and a uniformly continuous function of an almost-periodic function is almost periodic.
Residual: Q' = DPhi(V)(Y_J(V)-R(V)) = Y(Phi(V))-DPhi(V)R(V), because Y_J = Phi^*Y. So ||Q'-Y(Q)||_w <= 2C(3delta/2)^{2(J+1)p+1} <= delta^N for all real t and small delta. This is the first claim, since iU_t-HU-lam|U|^{2p}U has the coordinates i(Q'-Y(Q)).
Comparison: let |t| <= delta^{-M}, z_k(t) = v_k(t)e^{i Om_k t}. Then z_k' = -i(Om_k(|v(t)|^2)-Om_k(|v(0)|^2))z_k + e^{i Om_k t}R(v)_k. With r = ip+1 we have dZ_i/dI_k(I) = r sum Z_{n,(k,m')}I_{m'_1}...I_{m'_{r-1}}, where Z_{n,m} are the coefficients of Z_i and the sum is over m' in N^{r-1} and all n in N^r with {n} = {(k,m')}, that is, n is one of the at most r! permutations of (k,m'). A difference of two products I_{m'_1}...I_{m'_{r-1}} is a sum of r-1 products with one factor
| |v(t)|-|v(0)| |(m'_j) and 2r-3 factors |v(t)| or |v(0)|. Multiply by |v_k(t)|: this gives finitely many sums as in Lemma 2 (one for each permutation and each j), in which one of the sequences f_i is | |v(t)|-|v(0)| | and the others are |v(t)| or |v(0)|. By Lemma 2 and (4.1)
  sum_k w(x_k)|Om_k(|v(t)|^2)-Om_k(|v(0)|^2)||v_k(t)| <= C delta^{2p} . C delta^{-M}delta^{2(J+1)p+1}.
Integrating, ||v(t)-V(t)||_w = ||z(t)-z(0)||_w <= C delta^{2(J+1)p+1-2M} <= C delta^{N+1}. So |||u(t)-U(t)|||_w = ||Phi(v(t))-Phi(V(t))||_w <= C delta^{N+1} <= delta^N. The estimate Om_k = E_k+O(delta^{2p}), uniformly in k: in the formula for dZ_i/dI_k above m' is not empty, so <n,(k,m')> <= (1+|x_{m'_1}|)(1+diam) and |Z_{n,(k,m')}| <= C(1+|x_{m'_1}|)^A(1+diam)^Ae^{-b diam} <= C w(x_{m'_1}). Hence |dZ_i/dI_k(|v(0)|^2)| <= C||v(0)||_w^{2ip}. QED

## 6. Proof of Theorem C (ii)

Let a_1 = (a+a')/2, w_1(x) = e^{a_1|x|}. We compare the norms. Let mu_1 in (a',mu) and q_n = <u,psi_n>. By (P3)
  sum_x e^{a|x|}|u(x)| <= sum_n|q_n| sum_x e^{a|x|}|psi_n(x)| <= C sum_n|q_n|(1+|x_n|)^{A_0}e^{a|x_n|} sum_x e^{-(mu_1-a)|x-x_n|} <= C_1 |||u|||_{w_1},
  |||u|||_{w_1} <= sum_x|u(x)| sum_n e^{a_1|x_n|}|psi_n(x)| <= C sum_x|u(x)|e^{a_1|x|}(1+|x|)^{A_0} sum_n(1+|x-x_n|)^{A_0}e^{-(mu_1-a_1)|x-x_n|} <= C_1 sum_x e^{a'|x|}|u(x)|,
by (P2) in the last step, with C_1 = C_1(V,a,a'). If lam = 0 then |q_n(t)| is constant and the claim holds with C_* = C_1^2. Let lam != 0 and kap = |lam|^{1/(2p)}. Then ut = kap u solves (NLS) with sign(lam) in the place of lam. Let M_1 = 2p(M+1), and let delta_0 be the constant of (i) for M_1, w_1 and the couplings +1 and -1 (w_1 satisfies (W) with a_1 < mu and every s).
delta := |||ut(0)|||_{w_1} <= kap C_1R_0 <= delta_0 if |lam| <= lam_0. For |t| <= delta^{-M_1} we get |||ut(t)|||_{w_1} <= 2|||ut(0)|||_{w_1}, hence sum_x e^{a|x|}|u(t,x)| <= 2C_1^2 sum_x e^{a'|x|}|u(0,x)|. And delta^{-M_1} >= (kap C_1R_0)^{-M_1} = |lam|^{-M-1}(C_1R_0)^{-M_1} >= |lam|^{-M} if lam_0 is small. QED

Remarks. (1) With w(x) = (1+|x|)^s, s >= s_*(M_1,p,d), the same proof gives: if sum_x(1+|x|)^{s+A_0+2d+1}|u(0,x)| <= R_0, then sum_x(1+|x|)^{s-A_0}|u(t,x)| stays bounded for |t| <= |lam|^{-M}; in particular the second moment sum|x|^2|u(t,x)|^2 stays bounded. The required power decay of the data grows with M.
(2) The non-linear term may be replaced by lam g(x)|u|^{2p}u with a bounded real function g on Z^d; only the constant in Lemma 1 changes.
(3) The good event is the event (P1)-(P4). It does not depend on p, lam, M, a, w or the solution. The constants delta_0, lam_0, C, C_* depend on V only through the constants in (P3) and (P4), which are finite almost surely; so for given eta > 0 they can be fixed on an event of probability >= 1-eta. No explicit dependence on eta is claimed.

## 7. Sources, what is new, what stays open

Read for this note (at the cited places):
- J. Bourgain, W.-M. Wang, JEMS 10 (2008) (REFEREED), arXiv:0805.4632, Section 1.
- W.-M. Wang, Z. Zhang, J. Stat. Phys. 134 (2009) 953-968 (REFEREED), arXiv:0805.3520, Theorem 1.1 and the introduction: d = 1, i.i.d. uniform V, hopping eps_1 and coupling eps_2 both small, l^2 data, times (eps_1+eps_2)^{-A}. On fixed hopping: "had we used the bases provided by the eigenfunctions we would have needed precise information on how the eigenfunctions vary as the potential varies. To our knowledge, this does not seem to be
  available in the existing literature."
- H. Cong, Y. Shi, Z. Zhang, J. Stat. Phys. 182 (2021) 10 (REFEREED), arXiv:2006.04332: the same setting, longer times. H. Cong, Y. Shi, X. Wu, J. Stat. Phys. 191 (2024) 116, doi 10.1007/s10955-024-03333-5 (Z^d; I could not open the text and know it from its description in arXiv:2511.08925 and arXiv:2612.26818: small hopping). H. Cong, Y. Shi, W.-M. Wang, J. Differential Equations 422 (2025), arXiv:2309.15706 (quasi-periodic potentials, small hopping).
- L. Mi, Y. Sun, P. Wang, J. Zhao, arXiv:2612.26818, 16 December 2026 (unrefereed preprint), Section 1.3: the quotations in Section 0. The authors also name the extension to d >= 2 as an open problem and "intend to investigate both the higher-dimensional problem and long-time localization beyond the atomic limit" in future work. Their Theorem 1.1 (d = 1, small hopping) reaches times longer than every power.
- S. Fishman, Y. Krivolapov, A. Soffer, Nonlinearity 22 (2009) (REFEREED), arXiv:0901.4951, Section 1: fixed hopping, d = 1. In their earlier paper (J. Stat. Phys. 131 (2008), not read by me) "we have proved that for times of order O(beta^{-2}) the solution [...] remains exponentially localized"; the paper of 2009 reaches higher orders, but "The work is only partly rigorous. In some parts it relies on Conjectures that we test
  numerically." The conjectures concern exactly the small denominators.
- W. De Roeck, F. Huveneers, O. A. Prosniak, Comm. Math. Phys. 406 (2025) 155 (REFEREED), arXiv:2308.11243: fixed hopping, the Klein-Gordon chain (d = 1) in thermal equilibrium, decorrelation times longer than every power. Their result is stronger than ours in one respect: the data are not localized, the energy density is positive. They write that the approach "would thus not have worked if we had considered the nonlinear
  Schroedinger equation instead of the Klein-Gordon equation" (Section 1.4).
- S. Hu, Y. Sun, arXiv:2603.09243 (unrefereed preprint, 2026), Section 1: quasi-periodic solutions for a Stark model with fixed hopping; they write that most research is confined to the atomic limit "largely due to the difficulty in obtaining detailed information about the eigenvalues of the linear part".
- The normal form scheme is standard (Birkhoff normal form for Hamiltonian PDE); all steps are proved above.
Searches (22 December 2026): long-time localization or Birkhoff normal form for the non-linear Schroedinger equation with random potential at fixed hopping, for almost every potential, "beyond the atomic limit". Nothing that contains Theorem C was found.

New, as far as we know: Theorem C, for d = 1 as well as for d >= 2.

What this settles. For localized data it answers the problem quoted in Section 0 on power-law time scales: long-time localization for the non-linear Schroedinger equation with fixed hopping in the localized regime, for almost every potential. For P218 it gives almost-periodic approximate solutions with infinitely many frequencies, to every order in the size of the solution.
What stays open. (1) P218: exact almost-periodic solutions. (2) Times longer than every power (the constants gamma_r, tau_r of (P4) are not controlled for r -> infinity). (3) General l^2 data and data of positive density, as in the papers on small hopping and in De Roeck et al. (4) The behaviour for all times.

## 8. Checks

- code/check3_algebra.py (sympy, exact; output check3_algebra.out): the sign conventions, dG.X_F = {G,F}, (2.1), the homological equation of Lemma 4 and the form of Z, for two modes, one quartic and one sextic real polynomial with random rational coefficients.
- code/check3_simulation.py (floating point, illustration only; output check3_simulation.out): d = 1, 41 sites, hopping 1, V uniform in [-2.5,2.5], p = 1, u(0) = delta function, weight e^{0.05|x|}, lam from 0.4 to 0.025: the weighted change of the |q_n| divided by lam stays between 1.2 and 10.6 up to the time 10 lam^{-2}, for three potentials. The size of the constant depends on V, as expected from the small divisors.
- p = 1, first step by hand: F_{n,m} = iP_{n,m}/(E_{n_1}+E_{n_2}-E_{m_1}-E_{m_2}); the resonant part is sum_n P_{nn,nn}|q_n|^4 + sum_{n != n'} 2P_{nn',nn'}|q_n|^2|q_{n'}|^2, as it should be.
- The assumption r >= 2 in Lemma 2 is necessary: for r = 1 the loss of (1+|x_k|)^A in the coefficients could not be compensated. No terms with r = 1 occur (the quadratic part H_0 is diagonal, and all brackets have r >= p+1 >= 2).
- lam = 0: all statements are trivial, C = 0.
