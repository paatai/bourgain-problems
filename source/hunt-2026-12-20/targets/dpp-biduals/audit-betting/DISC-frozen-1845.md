# DISC, target P035: the betting method gives a new proof that H^inf(D) has the Dunford-Pettis property (DPP); what it gives for d >= 2

Written by the constructor (AI), 22 Dec 2026 (time stamp at the end). Not refereed, not covered by the audit. Checked by the author only.
THE RESULT FOR THE DISC IS KNOWN: J. Bourgain, Acta Math. 152 (1984). Only the proof is different. No case d >= 2 of P035 is decided here.
This file uses MODEL-2.md (Sections 2-5) and Step 1 of LOCAL-FORM.md.

## 1. The general statement

SETTING. K_0 is a compact space, m a probability on K_0, X a closed subspace of C(K_0) (complex scalars). (Omega, (F_t)_{t >= 0}, P) is a filtered probability space, tau an almost surely finite stopping time, Z : Omega -> K_0 a random variable with law m.
For every x in X there is a bounded martingale X_x(t), t >= 0, with continuous paths, constant for t >= tau, such that X_x(0) is a constant, X_x(tau) = x(Z), and for each t and almost each point of Omega the map x -> X_x(t) is given by a functional of norm <= 1 on X.
Let Gamma be the set of all g in L^inf(m) such that G(t) = E[g(Z) | F_t] satisfies E G(0) = 0 and X_x(t) G(t) is a martingale for every x in X. Put

    H_Gamma = {u in L^inf(m) : int u g dm = 0 for all g in Gamma}.

THEOREM 1. For all moduli F, G and every delta > 0 there is N, depending on F, G, delta only, such that the following is impossible: x_1,...,x_N in B_X is F-null in X, h_1,...,h_N are in L^1(m), ||h_i||_1 <= 1, |int x_i h_i dm| >= delta for all i, and
{i <= N : |int u h_i dm| > 1/p} is in G_p for all p and all u in the unit ball of H_Gamma.

Example (disc). X = A(D), K_0 = T, m = normalized Lebesgue measure, B = complex Brownian motion with B_0 = 0, tau = exit time from D, Z = B_tau, X_x(t) = x(B_{t ^ tau}).
For k >= 1 and g = xi^k we have G(t) = B_{t ^ tau}^k, G(0) = 0, and X_x G = (x z^k)(B_{t ^ tau}) is a martingale, because x z^k is in A(D). So xi^k is in Gamma for k >= 1, and H_Gamma is contained in {u in L^inf(T) : int u xi^k dm = 0, k >= 1} = H^inf.

COROLLARY 2 (Bourgain 1984). A(D) has the property (L). Hence A(D)^** and H^inf(D) have the DPP.
Proof. Let (x_i), (y_i) be an (F,G,delta)-system of length N in A(D). For r < 1 let y_i^r(f) = y_i(f_r), f_r(z) = f(rz). Since f_r -> f uniformly for f in A(D), we can take r with |y_i^r(x_i)| >= delta/2 for all i <= N; (y_i^r) is G-null, because ||f_r|| <= ||f||.
y_i is given by a measure v_i on T, ||v_i|| <= 1, so y_i^r(f) = int f h_i dm with h_i(xi) = int P_r(xi,zeta) dv_i(zeta) (Poisson kernel), ||h_i||_1 <= 1. For u in the unit ball of H^inf the numbers int u_s h_i dm (s < 1) tend to int u h_i dm as s -> 1, and u_s is in A(D).
So for each p the finite set {i <= N : |int u h_i dm| > 1/p} is contained in {i <= N : |y_i^r(u_s)| > 1/p} for s near 1, and is in G_p. By Theorem 1 with delta/2, N is bounded. This is (L) for A(D). By Step 1 in LOCAL-FORM.md A(D)^** has the DPP. H^inf(D) is complemented in A(D)^** (NOTE.md, 3.1). QED

## 2. Proof of Theorem 1

Let the parameters (T_0, C, epsilon, kappa_j, rho_j, S_j, gamma_j, I_j, pi_j, q, N) be as in MODEL-2.md, Section 3, for F, G, delta and C_0 = 1. Suppose that a system x_1,...,x_N, h_1,...,h_N as in Theorem 1 exists. Write X_i = X_{x_i}. We may change a null set of Omega: all paths t -> X_i(t) are continuous on [0,tau], tau < infinity,
and (3.1) of MODEL-2.md holds at all times:   pi_j{i in I_j : |X_i(t)| > kappa_j/2} <= gamma_j   for all t. (For fixed t almost surely, because x -> X_x(t) has norm <= 1; then for all rational t; then for all t, since {i : |X_i(t)| > kappa_j/2} is contained in {i : |X_i(t')| > kappa_j/2} for t' near t.)

DISCRETIZATION. Let tau_0 = 0 and tau_{n+1} = min(tau, inf{t >= tau_n : max_{i <= N} |X_i(t) - X_i(tau_n)| >= 1/N}). These are stopping times. By uniform continuity on [0,tau], for every path there is n with tau_n = tau.
The "nodes" are the times tau_n; the "leaf" is the first n with tau_n = tau. Put x_i(Q_n) = X_i(tau_n).

THE FUNCTION F_J. Fix J = (i_1,...,i_q), i_j in I_j. Define F(n), O, c, b by the rules of MODEL-2.md, Section 4, along the sequence tau_0, tau_1, ... Since sum_{i in J} |X_i(tau_{n+1}) - X_i(tau_n)| <= 1 <= 3, all "children" are good and w* = w. So no overshoot lemma is needed. The rule for a move is

    F(n+1) = F(n) + b_n (S(tau_{n+1}) - S(tau_n)) + sum_{i in O_n} c_{i,n} (X_i(tau_{n+1}) - X_i(tau_n)),

where b_n, O_n, c_{i,n} are functions of X_i(tau_r), r <= n, i <= N, so F_{tau_n}-measurable. F(0) is a constant, because the X_i(0) are constants. Let F_J be the last value. The bound |F(n)| <= C and Lemma 6 of MODEL-2.md hold for every single path (their proofs concern one path from the root to a leaf). So for every point of Omega, k <= q, l in I_k:

(2.1)   E_{J_0} |F_J - x_l(Z)| <= (2C+6) epsilon <= delta/8      (mean over the i_j, j != k; i_k = l).

F_J IS "ANALYTIC". Claim: E[F_J g(Z)] = 0 for g in Gamma. Let G(t) = E[g(Z)|F_t]. By optional stopping for the bounded martingales X_i G and G we have E[X_i(tau_{n+1}) g(Z) | F_{tau_n}] = E[X_i(tau_{n+1}) G(tau_{n+1}) | F_{tau_n}] = X_i(tau_n) G(tau_n) = E[X_i(tau_n) g(Z) | F_{tau_n}].
The coefficients are bounded and F_{tau_n}-measurable, so E[(F(n+1) - F(n)) g(Z)] = 0. Moreover E[F(0) g(Z)] = F(0) E G(0) = 0. So E[F(n) g(Z)] = 0 for all n, and F(n) -> F_J boundedly. This proves the claim.
Let u_J in L^inf(m) be defined by u_J(Z) = E[F_J | Z]. Then ||u_J|| <= C, and u_J is in H_Gamma by the claim.

(Regularity: if (F_t) is not right-continuous, tau_n is still a stopping time, because the X_i are continuous and the sets are closed. Take right-continuous versions of G; in all examples here G is continuous.)

END. int u_J h_l dm = E[F_J h_l(Z)] and int x_l h_l dm = E[x_l(Z) h_l(Z)], and E |h_l(Z)| <= 1. By (2.1) and Fubini (J runs through a finite set) E_{J_0} |int u_J h_l dm - int x_l h_l dm| <= delta/8 for l in I_k. Taking the mean over l = i_k, we get P(|int u_J h_{i_k} dm| >= delta/2) >= 3/4 for each k <= q.
Put A_q(J) = {k <= q : |int u_J h_{i_k} dm| >= delta/2}. Since u_J/C is in the unit ball of H_Gamma, {i_k : k in A_q(J)} is in G_{m'} (m' > 2C/delta). This contradicts the choice of q (MODEL-2.md, Lemma 5). QED

## 3. What the method gives for d >= 2, and where it stops

3.1. BALL. X = A(B_d), S = boundary of B_d, m = sigma (normalized surface measure), Z_t = Brownian motion in C^d from 0 to the exit time from B_d. If g is in A(B_d) and g(0) = 0, then x g is holomorphic for x in X, so g is in Gamma. Put

    V = {u in L^inf(sigma) : int u g dsigma = 0 for all g in A(B_d) with g(0) = 0},     H^inf(B_d) c V (boundary values).

PROPOSITION 3. If x_i -> 0 weakly in H^inf(B_d) and y_i -> 0 weakly in V^*, then <x_i,y_i> -> 0.
Proof. V is the dual of Y_1 = L^1(sigma)/H^1_0, H^1_0 the closure of {g in A(B_d) : g(0) = 0} in L^1(sigma), and H_Gamma is contained in V. Suppose that the norms are <= 1 and |<x_i,y_i>| >= 4 delta for all i (subsequence). By Lemma 1 of LOCAL-FORM.md (x_i) is F-null in H^inf(B_d) and (y_i) is G-null in V^* = Y_1^{**}. Fix N.
Local reflexivity for Y_1 gives T : span(y_1,...,y_N) -> Y_1, ||T|| < 2, with <x_i,Ty_i> = <x_i,y_i> for i <= N. Let h_i in L^1(sigma) represent Ty_i/2, ||h_i||_1 <= 1. As in Step 1 of LOCAL-FORM.md {i <= N : |int u h_i dsigma| > 1/p} is in G_p for u in B_V. For r near 1 the functions (x_i)_r in A(B_d) satisfy |int (x_i)_r h_i dsigma| >= delta for i <= N,
and they are F-null in A(B_d), because f -> f_r is a contraction from H^inf(B_d) to A(B_d). For large N this contradicts Theorem 1. QED

For d = 1 we have V = H^inf(D), and Proposition 3 is the DPP. For d >= 2 the space V is much larger than H^inf(B_d) (it contains z_1 conj(z_2)). H^inf(B_d)^* is the quotient V^*/(H^inf(B_d))^perp. If every weakly null sequence in this quotient had a subsequence with a weakly null lifting to V^*, the DPP of H^inf(B_d) would follow; quotient maps do not have this property in general, and here we do not know it. So Proposition 3 is NOT the DPP of H^inf(B_d).
The same holds for D^d and for other processes; each process gives a space V between H^inf and L^inf.

3.2. POLYDISC, one time parameter. X = A(D^2); let first B^1 run to the boundary, then B^2 (independent). Then Gamma contains the monomials xi_1^a xi_2^b with b >= 1, a in Z, and with b = 0, a >= 1. So H_Gamma = H^inf for a lexicographic order of Z^2. The same proof as for Corollary 2 gives (L) for the algebra
{f in C(T^2) : the spectrum of f is in the lexicographic half plane}, so its bidual has the DPP. H^inf(D^2) is the intersection of the two spaces for the two orders of the variables, and this is where the method stops.

3.3. POLYDISC, two time parameters: A SUFFICIENT CONDITION. Let Omega be the space of the Brownian paths B stopped at tau, with the Brownian filtration, and let HM be the space of all F in L^inf(Omega) with F = EF + int a dB, a predictable and complex-valued (bounded conformal martingales). Let Y be the space of all F in L^inf(Omega x Omega) such that F(.,w_2) is in HM for almost all w_2 and F(w_1,.) is in HM for almost all w_1.
Then f -> f(B^1_tau,B^2_tau) is an isometric embedding of H^inf(D^2) into Y, and F -> E[F | B^1_tau, B^2_tau] is a projection of norm 1 onto its range: for k >= 1 and bounded phi, E[F (B^1_tau)^k phi(B^2_tau)] = E_{w_2}[phi(B^2_tau) E_{w_1}[F(.,w_2) (B^1_tau)^k]] = 0, because the product of two conformal martingales for the same B is a martingale; the same for the second variable.
So if the space Y has the DPP, then H^inf(D^2) and A(D^2)^** have it. Y is a product of two scalar tree models in continuous time. No cut-off functions occur any more. The difficulty is now combinatorial: "stand still while |S| > 2" has no direct analogue, because a two-parameter martingale that is stopped at a staircase region is a sum of values at many corners.

3.4. LIP(R^d). If the values are vectors, both parts fail: a bet moves the offset only in the direction in which the label moves, and for F = int A dB with symmetric matrices A (this is the form of grad f along Brownian motion) E[F | B_T] is not a gradient field in general.
Time stamp: 22 Dec 2026, 18:23 UTC.
