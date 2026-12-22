# P284 (Simon's Problem 14, d >= 4): the integrated density of states of the continuum Anderson model and of the Poisson model is continuous in every dimension, for every non-degenerate single-site distribution of bounded support [C2]

Author: scout-schroedinger (Cursor agent; this text is AI-generated). 22 December 2026. Status: complete proof. Audited on 22 December 2026 by a second AI agent (`AUDIT.md`: valid with minor fixes; blind reconstruction in `BLIND.md`); no human expert has checked it.
**The fixes of the audit are collected in Section 10, "Corrections after the audit". The marks [C1] ... [C5] in the text point to them. The proof is unchanged.** One external theorem is used (quantitative unique continuation, Bourgain-Klein 2013, Theorem 3.4 = their version of Bourgain-Kenig 2005).

## 1. Question, what was known, what is proved

P284: is the integrated density of states (IDS) of every ergodic Schroedinger operator -Delta + V_omega on L^2(R^d) continuous? (B. Simon's Problem 14.) Bourgain and Klein (Invent. Math. 194 (2013)) proved this for d = 1,2,3, for all bounded potentials. For d >= 4 the general question is open, and it stays open here.

The best studied ergodic operators are the random ones. There the status was:

* If the single-site distribution has no atoms, the IDS is continuous in every dimension (Combes-Hislop-Klopp, Duke 2007).
* If it has an atom (for example Bernoulli variables), Germinet and Klein (J. Eur. Math. Soc. 15 (2013), arXiv:1105.0213) proved log-Hoelder continuity at the bottom of the spectrum, where multiscale analysis works. They write: "for the continuous Anderson Hamiltonian it is not even known if the integrated density of
  states is always a continuous function if this probability distribution has an atom." For d = 2, 3 this was then settled by Bourgain-Klein. For d >= 4 and general energies I found no later result.

**This file: the answer is yes in every dimension d >= 2, at all energies, for every non-degenerate single-site distribution with bounded support, and also for repulsive Poisson potentials.** The modulus is a power of 1/log(1/eps). The proof is short and uses no multiscale analysis and no localization.

## 2. Statements

d >= 2. V_0 is a real bounded function, |V_0| <= K_0. All constants C, c > 0 below depend only on d, E_0 and the data of the model (K_0, u_-, u_+, R_0, delta_0, and mu or rho).

**Model A (alloy type, arbitrary distribution).** V_omega = V_0 + sum_{j in Z^d} omega_j u_j, where 0 <= u_j <= u_+, u_j = 0 outside the ball B(j,R_0), and u_j >= u_- > 0 on a ball B(y_j,delta_0) with |y_j - j| <= R_0, 0 < delta_0 <= 1/24. The omega_j are independent with the same law mu. mu has bounded support and is not a point mass; nothing else is assumed (Bernoulli is allowed).

**Model B (repulsive Poisson).** V_omega = V_0 + sum_{z in X} u(. - z), X a Poisson process on R^d with intensity rho > 0, 0 <= u <= u_+, u = 0 outside B(0,R_0), u >= u_- > 0 on B(0,delta_0), 0 < delta_0 <= 1/24.

In both models V_omega >= -K for a constant K >= 0, and V_omega is locally bounded. Let Lambda_M = [0,M)^d, M in N, and let H^M_omega = -Delta + V_omega on L^2(Lambda_M) with periodic boundary conditions (V_omega is restricted to Lambda_M and then continued periodically). N_omega(E) = number of eigenvalues <= E, N_omega(E-) = number of eigenvalues < E.

**Theorem 1.** Let E_0 >= 1. There are C and eps_0 > 0 such that for all E <= E_0, 0 < eps <= eps_0 and M >= C log(1/eps)

    E [ number of eigenvalues of H^M_omega in [E-eps, E] ]  <=  C M^d (log 1/eps)^{-d/4} (log log 1/eps)^{b},      b = 1 + 3d/4 (Model A),  b = 1 + 5d/4 (Model B).

V_0 is a fixed function here; no periodicity or ergodicity is needed.

**Corollary 2** [C3]**.** Assume in addition that V_0 is Z^d-periodic, u_j = u(.-j) in Model A (or, more generally, that V_0 is a bounded random field, stationary under Z^d and independent of the omega_j or of X). Then the IDS N(E) = E tr( chi 1_{(-infinity,E]}(H_omega) chi ), chi the indicator of [0,1)^d, satisfies for E <= E_0, eps <= eps_0

    N(E) - N(E-eps)  <=  C (log 1/eps)^{-d/4} (log log 1/eps)^{b}.

In particular **N is continuous on R, in every dimension d >= 2**.

So adding to an arbitrary bounded stationary potential an independent alloy-type or Poisson term of any size (with any non-trivial distribution) makes the IDS continuous.

## 3. Idea

[C4: three steps have published predecessors.]

Change the law of the disorder a little: raise the parameter by s (for Bernoulli variables: p -> p+s). Compare the counting functions of the two laws with two different couplings.

* *Monotone coupling.* A few variables go up, independently, with density s. If s is about log L/L^d, almost every cube of side L contains a raised site. By unique continuation every eigenfunction feels it, so all eigenvalues near E move up by more than exp(-C L^{4/3} log L). Take eps of this size. Then N drops by at least the number of eigenvalues in [E-eps,E].
* *Total variation coupling.* Take blocks of side r = C log(1/eps). In one block the number of raised sites is about s r^d, but the random fluctuation of the configuration is of order r^{d/2}. So the two laws on a block differ in total variation by only s r^{d/2}, and the two configurations can be coupled to be equal outside a fraction s r^{d/2} of the blocks.
  Any change of the potential inside a block of side r moves at most C r^d eigenvalues by more than eps (Lemma 4). So N changes by at most C s r^{d/2} M^d.

Hence the number of eigenvalues in [E-eps,E] is at most C s r^{d/2} M^d, with s = L^{-d} up to logarithms and r = L^{4/3} up to logarithms: this is L^{-d/3} M^d, up to logarithms. In general, a unique continuation estimate with the exponent beta instead of 4/3 gives L^{-d + beta d/2}, so **every beta < 2 is enough, in every dimension**. (In the deterministic argument of
Bourgain-Klein beta < d/(d-1) is needed. That is why it stops at d = 3, and the counterexamples of Frank-Ivanisvili, arXiv:2608.00802, show that beta < 4/3 is impossible for d >= 3.)

## 4. Two lemmas on the counting function

Notation: T_M = R^d/MZ^d, H = -Delta + V on L^2(T_M), V real, bounded on T_M, V >= -K. E_0 >= 1. Functions are real. Fix

    Lam := max(pi^2, E_0 + K + 3),   h := pi/sqrt(Lam) <= 1,   a := (2 + 16 pi^2 d)^{-1/2} <= 1/(4 pi).

Divide T_M (M >= 1) into cubes ("cells") c of side h' = M/ceil(M/h), h/2 <= h' <= h. P_c = orthogonal projection onto the function 1_c. For a cube of side h' the Poincare inequality has the constant h'^2/pi^2, so for g in H^1(c)

    ||grad g||_c^2 + Lam ||P_c g||^2 >= Lam ||g||_c^2.                                                                                                       (4.1)

Let KK be a closed subset of T_M, rho(x) = distance from x to KK in the maximum norm of the torus, m >= 1, and let CC = CC(KK,m) be the set of all cells that meet {rho < m}. Put

    theta := max(0, e^{-a rho} - e^{-a m}),        Ht := H + Lam sum_{c in CC} P_c.

theta vanishes outside the union of CC, 0 <= theta <= 1, and |grad theta| <= a(theta + e^{-am}) almost everywhere (rho is 1-Lipschitz).

**Lemma 1.** For all f in H^2(T_M):   <theta^2 f, Ht f>  >=  (Lam - K - 1) ||theta f||^2 - e^{-2am} ||f||^2  >=  (E_0 + 2) ||theta f||^2 - e^{-2am} ||f||^2.

*Proof.* <theta^2 f, -Delta f> = ||grad(theta f)||^2 - int |grad theta|^2 f^2, and int |grad theta|^2 f^2 <= 2a^2( ||theta f||^2 + e^{-2am}||f||^2 ).
Let c be in CC, t = inf_c theta, o = sup_c theta - t, b = theta - t in [0,o] on c. With <.> = integral over c: <theta^2 f><f> - <theta f>^2 = <b^2 f><f> - <b f>^2 (expand), so | <theta^2 f, P_c f> - ||P_c(theta f)||^2 | <= 2 o^2 ||f||_c^2. As the diameter of c is at most sqrt(d) h, o <= a sqrt(d) h (t + o + e^{-am}),
and a sqrt(d) h <= 1/(4 pi) <= 1/2 (note a <= 1/(4 pi sqrt d)) gives o <= 2 a sqrt(d) h (t + e^{-am}), so 2 o^2 <= 16 a^2 d h^2 (t^2 + e^{-2am}). Since Lam h^2 = pi^2, the sum over c gives

    Lam sum_c <theta^2 f, P_c f>  >=  Lam sum_c ||P_c(theta f)||^2 - 16 pi^2 d a^2 ( ||theta f||^2 + e^{-2am}||f||^2 ).

theta f is supported in the union of CC, so (4.1) for g = theta f gives ||grad(theta f)||^2 + Lam sum_c ||P_c(theta f)||^2 >= Lam ||theta f||^2. Add everything, use V >= -K and (2 + 16 pi^2 d) a^2 = 1. QED

**Lemma 2 (approximate eigenfunctions with zero means).** Let phi in H^2(T_M), E <= E_0, (H - E) phi = zeta, and P_c phi = 0 for all c in CC. Then ||theta phi||^2 <= e^{-2am} ||phi||^2 + ||zeta||^2/4.

*Proof.* Ht phi = H phi. By Lemma 1, <theta^2 phi, (H-E) phi> >= 2||theta phi||^2 - e^{-2am}||phi||^2. The left side is <= ||theta phi|| ||zeta|| <= ||theta phi||^2 + ||zeta||^2/4. QED

**Lemma 3 (spectral subspaces of Ht).** Let psi be in ran 1_{(-infinity,E_0]}(Ht). Then ||theta psi||^2 <= (1/2) e^{-2am} ||psi||^2.

*Proof.* The spectral subspace has finite dimension. For tau >= 0 let phi(tau) = e^{tau(Ht - E_0)} psi, so ||phi(tau)|| <= ||psi||, and y(tau) = ||theta phi(tau)||^2 <= ||psi||^2. By Lemma 1, y' = 2<theta^2 phi, (Ht - E_0) phi> >= 4y - 2e^{-2am}||psi||^2. If y(0) > (1/2)e^{-2am}||psi||^2, then y grows exponentially; but y is bounded. QED

**Lemma 4 (a local change of the potential moves few eigenvalues)** [C4]**.** Let H = -Delta + V, H' = -Delta + V', with V, V' bounded on T_M, V, V' >= -K, and V = V' outside the closed set KK. There are C_1, m_0 (depending on d, K, E_0 only) such that for m >= m_0 and E <= E_0

    N_{H'}(E + C_1 e^{-am})  >=  N_H(E) - #CC(KK,m).

*Proof.* Lam sum_{CC} P_c >= 0 has rank #CC, so S := ran 1_{(-infinity,E]}(Ht) has dimension >= N_H(E) - #CC. Let chi := min(1,rho). chi = 0 on KK and |grad chi| <= 1_{rho < 1}. On {rho <= 1} we have theta >= e^{-a} - e^{-am} >= 1/2 for m >= m_0 (a <= 1/(4 pi)). Let psi in S, ||psi|| = 1. By Lemma 3, ||psi||^2_{{rho<=1}} <= 4||theta psi||^2 <= 2e^{-2am}.
The form of H' at chi psi is, as chi(V'-V) = 0,

    q'(chi psi) = <chi^2 psi, H psi> + int |grad chi|^2 psi^2 = <chi^2 psi, Ht psi> - Lam sum_{CC} <chi^2 psi, P_c psi> + int |grad chi|^2 psi^2.

First term: <psi, Ht psi> - <(1-chi^2)psi, Ht psi> <= E + sqrt2 e^{-am}(E_0 + K), since the spectrum of Ht on S lies in [-K,E_0]. Second term: -<chi^2 psi, P_c psi> = -||P_c psi||^2 + <(1-chi^2)psi, P_c psi>, so the sum over c is at most Lam ||(1-chi^2)psi|| ||psi|| <= Lam sqrt2 e^{-am}. Third term: <= 2e^{-2am}. Also 1 >= ||chi psi||^2 >= 1 - 2e^{-2am} >= 1/2.
So q'(chi psi) <= (E + C_1 e^{-am}) ||chi psi||^2 for a suitable C_1 (if S is not 0, then -K <= E <= E_0, so |E| is bounded). psi -> chi psi is injective on S. By the min-max principle N_{H'}(E + C_1 e^{-am}) >= dim S. QED

(Lemma 4 holds for an arbitrary change of the potential on KK; no bound on V' - V enters.)

## 5. The unique continuation theorem

**Theorem UC** (Bourgain-Klein, Invent. Math. 194 (2013), Theorem 3.4; arXiv:1112.1716v3, label `thmucp`; read in the TeX source). Let Omega in R^d be open, V real measurable, |V| <= K_1 on Omega, psi in H^2(Omega) real, zeta = -Delta psi + V psi. Let Theta in Omega be bounded and measurable, ||psi||_Theta > 0, x_0 in Omega \ closure(Theta), Q := sup_{y in Theta}|y - x_0| >= 1,
B(x_0,6Q+2) in Omega, 0 < delta <= min(dist(x_0,Theta),1/24). Then, with a constant m_d,

    (delta/Q)^{ m_d (1+K_1^{2/3}) ( Q^{4/3} + log( ||psi||_Omega/||psi||_Theta ) ) } ||psi||_Theta^2  <=  ||psi||^2_{B(x_0,delta)} + delta^2 ||zeta||_Omega^2.

## 6. Proof of Theorem 1

### 6.1 The changed law and the two couplings

*Model A.* Choose theta_- < theta_+ with p_- := mu((-infinity,theta_-]) > 0, p_+ := mu([theta_+,infinity)) > 0; put p = min(p_-,p_+), theta_* = theta_+ - theta_-. Let mu_-, mu_+ be mu conditioned to (-infinity,theta_-], [theta_+,infinity). For 0 < s <= p/2 let **mu_s := mu + s(mu_+ - mu_-)**, a probability measure with the same bounds on the support.
* Monotone coupling: if omega_j <= theta_-, replace omega_j with probability s/p_- by an independent variable of law mu_+; otherwise keep it. This gives omega'_j >= omega_j with law mu_s, independent for different j, and P(omega'_j - omega_j >= theta_*) >= s. Call such j *raised*.
* Total variation [C4]: g = d mu_s/d mu satisfies |g - 1| <= s/p, so int g^2 d mu <= 1 + s^2/p^2, and for n variables TV(mu_s^n, mu^n) <= (1/2)( (1+s^2/p^2)^n - 1 )^{1/2} <= s sqrt(n)/p if n s^2 <= p^2.

*Model B.* The changed law is the Poisson process of intensity rho + s, 0 < s <= rho.
* Monotone coupling: X' = X u Y with Y an independent Poisson process of intensity s ("raised" points: the points of Y).
* Total variation on a region of volume v: the density is e^{-sv}(1+s/rho)^{#X}, its second moment is exp(s^2 v/rho), so TV <= (1/2)(exp(s^2 v/rho) - 1)^{1/2} <= s sqrt(v/rho) if s^2 v <= rho.

E denotes expectation for the original law, E_s for the changed law. In both models N_omega(E_0+1) <= C M^d, and V_omega >= -K for both laws. We apply Section 4 with E_0 + 1 instead of E_0.

### 6.2 Upper bound for the changed law (monotone coupling and unique continuation)

**Proposition 5.** There are C, L_0, c_1 > 0 such that for L >= L_0, M >= L, E <= E_0 and 0 < eps <= eps_L

    E_s N(E + eps)  <=  E N(E-eps-) + C M^d ( e^{-s(L/4)^d} + L^{-d} ),        eps_L = exp( -C L^{4/3} log L ) in Model A,  exp( -C L^{4/3} (log L)^{5/3} ) in Model B.

(N(E-eps-) = number of eigenvalues < E-eps.)

*Proof.* We may assume -K-1 <= E (otherwise the left side is 0). Let (omega,omega') be coupled monotonically, H = H^M_omega, H' = H^M_{omega'} = H + U, U >= 0.

*Cubes.* Divide T_M into n^d cubes Q_k of side L' = M/n in [L,2L), k in (Z/nZ)^d. Let e = (1,0,...,0). Call k *bad* if (i) there is no raised site j with B(y_j,delta_0) contained in the concentric cube of half side length of Q_{k+e} (Model B: no point z of Y with B(z,delta_0) contained in it),
or (ii) (Model B only) V_omega > K_L := K + A log L somewhere on T Q_k; here T is the odd integer 2 ceil(12 sqrt d) + 9 and T Q_k is the concentric cube of side T L' in R^d (functions on T_M are continued periodically).
The half-size cube of Q_{k+e} contains the balls of at least (L/4)^d sites (Model B: a region of volume >= (L/4)^d), so (i) has probability <= e^{-s(L/4)^d}. By the tail of the Poisson distribution (ii) has probability <= L^{-d} if A is large. For every k that is not bad choose a raised ball B(x_k,delta_0) as in (i). These balls are disjoint, and with
u_* = theta_* u_- (Model A), u_* = u_- (Model B),

    U >= U_b := u_* sum_{k not bad} 1_{B(x_k,delta_0)},       0 <= U_b <= u_*.

*Conditions.* Apply the notation of Section 4 with KK = union of the closed bad cubes, m = L. #CC <= C L^d #bad. **Claim:** N_{H'}(E+eps) <= N_H(E-eps-) + #CC. This implies the Proposition: take expectations, E #bad <= C (M/L)^d ( e^{-s(L/4)^d} + L^{-d} ).

*Proof of the claim.* Let eta in [4 eps,1] be chosen below, F := 1_{[E-eps, E-eps+eta]}(H). If the claim is false, counting linear conditions gives phi with ||phi|| = 1,

    phi in ran 1_{(-infinity,E+eps]}(H'),    phi orthogonal to ran 1_{(-infinity,E-eps)}(H),    P_c F phi = 0 for all c in CC.

Put phi_1 = F phi, phi_2 = phi - phi_1 in ran 1_{(E-eps+eta,infinity)}(H). Then E + eps >= <phi,H'phi> = <phi,H phi> + <phi,U phi> >= (E-eps) + eta||phi_2||^2 + <phi,U_b phi>, so

    eta ||phi_2||^2 + <phi,U_b phi> <= 2 eps.   Hence ||phi_2||^2 <= 1/2, ||phi_1||^2 >= 1/2, and  <phi_1,U_b phi_1> <= 2<phi,U_b phi> + 2 u_* ||phi_2||^2 <= 4(1+u_*) eps/eta.                (6.1)

phi_1 satisfies (H-E)phi_1 = zeta with ||zeta|| <= eta||phi_1||, and P_c phi_1 = 0 on CC. By Lemma 2 (theta >= 1/2 on KK for L large)

    sum_{k bad} ||phi_1||^2_{Q_k} <= 4( e^{-2aL} + eta^2/4 ) ||phi_1||^2 <= (1/4)||phi_1||^2       for L >= L_0, eta^2 <= 1/8.                                    (6.2)

Call k *dominating* [C4] if ||phi_1||^2_{T Q_k} <= 2T^d ||phi_1||^2_{Q_k}. As sum_k ||phi_1||^2_{T Q_k} = T^d ||phi_1||^2, the cubes that are not dominating carry at most half of ||phi_1||^2. With (6.2): the cubes that are dominating and not bad carry at least (1/4)||phi_1||^2.

Let k be dominating and not bad, ||phi_1||_{Q_k} > 0. Apply Theorem UC to psi = phi_1 with the potential V_omega - E, Omega = interior of T Q_k, Theta = Q_k, x_0 = the lift of x_k to the half-size cube of Q_k + L'e, delta = delta_0. The hypotheses hold: dist(x_0,Q_k) >= L'/4 >= 1/24; L'/4 <= Q <= 2 sqrt(d) L'; and every point of B(x_0,6Q+2) has distance (maximum norm)
at most 3L'/2 + 12 sqrt(d) L' + 2 <= T L'/2 from the centre of Q_k. |V_omega - E| <= K_1 on T Q_k, with K_1 = C in Model A and K_1 = C log L in Model B. The logarithm of the quotient of norms is <= (1/2)log(2T^d). So

    beta_L ||phi_1||^2_{Q_k} <= ||phi_1||^2_{B(x_k,delta_0)} + ||zeta||^2_{T Q_k},      beta_L = exp(-C L^{4/3} log L)  (Model B: exp(-C L^{4/3}(log L)^{5/3})).

Sum over these k: (beta_L/4)||phi_1||^2 <= u_*^{-1}<phi_1,U_b phi_1> + T^d eta^2 ||phi_1||^2. Choose eta := (beta_L/(8T^d))^{1/2}. Then (beta_L/8)||phi_1||^2 <= u_*^{-1}<phi_1,U_b phi_1>, and by (6.1) beta_L/16 <= 4(1+u_*)eps/(u_* eta). This is false if eps <= c beta_L^{3/2} with a small c. (Then also 4 eps <= eta.) So the claim holds for eps <= eps_L := c beta_L^{3/2}. QED

### 6.3 Lower bound for the changed law (total variation coupling)

**Proposition 6.** There are C, c > 0 such that for 0 < eps <= c, r := C log(1/eps), M >= r, E <= E_0 and s r^{d/2} <= c

    E_s N(E + eps)  >=  E N(E) - C s r^{d/2} M^d.

*Proof.* Let m = a^{-1} log(C_1/eps), so C_1 e^{-am} = eps; choose r >= max(m,m_0,1). Divide T_M into cubes ("blocks") B_k of side r' in [r,2r). For a point x in R^d with maximum-norm distance <= R_0 from Lambda_M let pi(x) be its nearest point in the closure of Lambda_M (coordinate-wise truncation); assign x to the block that contains pi(x) (with a fixed rule on the boundaries).
Only sites j (points of X) that are assigned to some block influence V_omega on Lambda_M, and one that is assigned to B_k influences V_omega only on B_k' := {x : dist(x,B_k) <= R_0} (maximum norm on the torus), because pi is 1-Lipschitz. Each block has at most C r^d sites (Model B: a region of volume <= C r^d).

Couple the original law and the changed law block by block, independently, such that in each block the two configurations are equal with probability 1 - TV >= 1 - C s r^{d/2}. (This is possible: the variables in different blocks are independent under both laws.) Let KK be the union of the B_k' over the blocks where the configurations differ. V_omega = V_{omega'} outside KK. By Lemma 4

    N_{omega'}(E+eps) >= N_omega(E) - #CC(KK,m),       #CC(KK,m) <= C (r + 2R_0 + 2m + 2)^d #{changed blocks} <= C r^d #{changed blocks}.

Take expectations: E #{changed blocks} <= C (M/r)^d s r^{d/2}. QED

### 6.4 End of the proof

Propositions 5 and 6 give for eps <= min(eps_L,c), s r^{d/2} <= c, M >= max(L,r)

    E [ N(E) - N(E-eps-) ]  <=  C M^d ( s r^{d/2} + e^{-s(L/4)^d} + L^{-d} ),      r = C log(1/eps).

Given eps, take L = c (log(1/eps)/log log(1/eps))^{3/4} in Model A, L = c (log(1/eps))^{3/4}(log log(1/eps))^{-5/4} in Model B, with c so small that eps <= eps_L, and s = 4^d d log L / L^d. Then e^{-s(L/4)^d} = L^{-d}, and

    s r^{d/2} <= C (log L) L^{-d} (log 1/eps)^{d/2} = C (log 1/eps)^{d/2 - 3d/4} (log log 1/eps)^{b},

which tends to 0, so the condition s r^{d/2} <= c holds for small eps. L^{-d} is smaller. This is Theorem 1. QED

### 6.5 Proof of Corollary 2

Let eta(B) = E tr(chi 1_B(H_omega) chi) be the density of states measure. By stationarity and the Feynman-Kac formula, int e^{-t lambda} d eta(lambda) = M^{-d} E int_{Lambda_M} e^{-tH_omega}(x,x) dx for all t > 0. The kernels e^{-tH_omega}(x,x) and e^{-tH^M_omega}(x,x), x in Lambda_M, differ only through Brownian loops that leave Lambda_M, so by at most C_t e^{-c_t dist(x, boundary)}
(V_omega >= -K). So M^{-d} E tr e^{-tH^M_omega} -> int e^{-t lambda} d eta(lambda) for all t > 0, and the measures M^{-d} E tr 1_B(H^M_omega), which live on [-K,infinity), converge vaguely to eta (continuity theorem for Laplace transforms). For an open interval, eta((E-eps',E')) <= liminf_M M^{-d} E tr 1_{(E-eps',E')}(H^M_omega).
Apply Theorem 1 to intervals slightly larger than [E-eps,E]. If V_0 is random, first condition on V_0 (the constants depend only on K_0). QED

(For ergodic V_omega, N is the usual almost sure limit of the normalized counting functions at its continuity points.)

## 7. Sanity checks

1. *Where independence is used.* In 6.3: the fluctuation r^{d/2} of the configuration in a block hides the shift s r^d. For a deterministic potential there is no such step.
2. *Where unique continuation is used.* In 6.2. For lattice models with eigenfunctions of finite support (some Delone sets, percolation) the IDS of a random operator can jump, and there Theorem UC fails. The proof does not apply to them, as it must be.
3. *Consistency.* A given configuration of Bernoulli variables in a cube of side l has probability at least e^{-C l^d}. If it is periodic with one defect, and the defect creates a bound state with an energy E_* in a gap of the periodic operator, then N(E_* + e^{-cl}) - N(E_* - e^{-cl}) >= e^{-C l^d}. So the modulus of continuity cannot be better than exp(-C (log 1/eps)^d) in such cases.
   The bound of Theorem 1 is far above this. No contradiction, and no claim of sharpness.
4. *The order of the parameters.* 1 << L << r, L^{4/3} log L ~ log(1/eps) ~ r. Number of raised sites per block: s r^d ~ r^d L^{-d} log L -> infinity, but s r^{d/2} -> 0.
5. [C5] `lemma_check.py`, `lemma_check.out`: Lemma 1 (as a matrix inequality) and Lemma 3 tested on a discretized circle with random V. Not part of the proof.

## 8. What this does and does not settle

* **Settled (if the audit confirms the proof):** continuity of the IDS, at all energies and in every dimension, for the continuum Anderson model with an arbitrary non-degenerate single-site distribution of bounded support, and for repulsive Poisson potentials. For d >= 4 this answers the question of Germinet and Klein quoted in Section 1. For Model A in d = 2,3 continuity was known (Bourgain-Klein) [C1].
* **Not settled:** P284 / Simon's Problem 14 for general ergodic potentials in d >= 4 (for example quasi-periodic ones). Nothing is said about a potential without an independent random part.
* The random part must be monotone (u_j >= 0). Sign-changing single-site potentials and random displacements are not covered.
* The estimate is for expectations. It is too weak for multiscale analysis, so nothing about localization follows.
* Attractive Poisson potentials (u <= 0) are not treated; V_omega is then unbounded below and the constants in Section 4 would depend on the place.

## 9. Sources

1. J. Bourgain, A. Klein, *Bounds on the density of states for Schroedinger operators*, Invent. Math. 194 (2013), 41-72, arXiv:1112.1716v3 (TeX read: Introduction, Theorem 3.4 = label `thmucp`). Refereed. **The only external theorem used in the proof of Theorem 1.** Their proof goes back to J. Bourgain, C. Kenig, Invent. Math. 161 (2005), Lemma 3.10.
2. F. Germinet, A. Klein, *A comprehensive proof of localization for continuous Anderson models with singular random potentials*, J. Eur. Math. Soc. 15 (2013), 53-143, arXiv:1105.0213 (TeX read: Introduction, Theorem 1.2, Remark on Poisson Hamiltonians, the Sperner argument in the proof of the Wegner estimate). Refereed. Source of the open question. Their results at the bottom of the spectrum also hold for Poisson Hamiltonians.
3. A. Klein, slides "Local behavior of solutions of Schroedinger equations and bounds on the density of states", Spectral Days Munich, April 2012: "What could we say about the continuity of the density states for multi-dimensional continuous Anderson models with arbitrary single-site probability distribution (e.g., Bernoulli)? ... In general the continuity of the integrated density of states has been an open question."
4. J.-M. Combes, P. Hislop, F. Klopp, Duke Math. J. 140 (2007), 469-498, arXiv:math-ph/0605029 (Theorem 1.1 read). Refereed.
5. R. L. Frank, P. Ivanisvili, arXiv:2608.00802 (2026, unrefereed): quoted from the project's P284 sheet, for the remark on beta only.

**Literature search** (22 December 2026) [C4]: arXiv API (abstract search: integrated density of states with continuity/random/unique continuation/Poisson/generic; Wegner estimate with Bernoulli; Anderson-Bernoulli with density of states), web search (six queries). Newest related items: Klein-Tsang, arXiv:1408.7111 (d <= 3); Hislop-Marx, arXiv:1804.02444, 1904.01118 (continuity of the IDS in the
single-site law, not in the energy); T. Kwan, arXiv:2511.03183 (survey). None proves continuity in the energy for distributions with atoms in d >= 4 at general energies. The method here (comparing a monotone coupling with a total variation coupling of two nearby laws) was not found.

## 10. Corrections after the audit (22 December 2026)

Source of the corrections: `AUDIT.md` in this folder. The proof of Theorem 1 and Corollary 2 was found correct and is not changed. "Read" means: I opened the source at the place quoted; "auditor" means: quoted from `AUDIT.md`, not opened by me.

**[C1] What was known for d = 2, 3.** Old wording in Section 8: "For d = 2,3 continuity was known (Bourgain-Klein)". This is right for Model A only. Bourgain-Klein, Theorem 1.1, is for bounded potentials. A Poisson potential is unbounded: almost surely it exceeds every level on infinitely many disjoint balls of a fixed size. It is also not covered by A. Klein, C. S. S. Tsang, arXiv:1408.7111, Theorem 1.3 (read), who allow
potentials in L^infinity + L^p with p > 2 (d = 2) and p > 6 (d = 3). So for Model B I know of no earlier proof of continuity at all energies for d = 2, 3 either. For Model A with d = 2, 3 only the modulus is new (exponent d/4 up to log log factors, instead of 1/4 and 1/8); at the bottom of the spectrum Germinet-Klein have a better modulus in every dimension.

**[C2] Title.** Old title: "for every single-site distribution". The theorem needs a law of bounded support that is not a point mass.

**[C3] Backgrounds with a larger period.** Germinet and Klein allow a periodic background V_per of period q in N. Corollary 2 covers this through its second case: let tau be uniform on {0,...,q-1}^d, independent of omega, and V_0(x) = V_per(x + tau). This random field is bounded, stationary under Z^d and independent of the rest, and the mean over tau in N(E) = E tr(chi 1_{(-infinity,E]}(H_omega) chi)
gives q^{-d} E tr(chi_q 1_{(-infinity,E]}(H_omega) chi_q) with chi_q the indicator of [0,q)^d, which is the IDS of their Hamiltonian. So Corollary 2 answers their question for all q.

**[C4] Credits that were missing.**
* *One raised ball in every cube of side L, dominating cubes, unique continuation from the neighbouring cube* (Section 6.2): C. Rojas-Molina, I. Veselic, *Scale-free unique continuation estimates and applications to random Schroedinger operators*, Comm. Math. Phys. 320 (2013), 245-274, arXiv:1210.5623 (Corollary 2.2 and the definition of dominating sites in Section 5.2 read). Their Corollary 2.2 has the same dependence on the scale M, exponent C + C M^{4/3} K^{2/3}.
  Extended from eigenfunctions to spectral subspaces by A. Klein, *Unique continuation principle for spectral projections of Schroedinger operators and optimal Wegner estimates for non-ergodic random Schroedinger operators*, Comm. Math. Phys. 323 (2013), 1229-1246, arXiv:1209.4863, Theorem 1.1 (Introduction and Section 2 read). New in Section 6.2 is the removal of the bad cubes with Lemma 2.
* *A local change of the potential moves few eigenvalues* (Lemma 4): D. Hundertmark, R. Killip, S. Nakamura, P. Stollmann, I. Veselic, *Bounds on the spectral shift function and the density of states*, Comm. Math. Phys. 262 (2006), 489-503, arXiv:math-ph/0412078, Theorem 2 and (7) (read): Tr[rho(H_2) - rho(H_1)] <= C_E |log eps|^d for a compactly supported change of the potential and a switch function rho of width eps. The constant depends on the diameter
  of the support, not on the height. Lemma 4 has the same content with an explicit dependence on the size of KK, which is needed here because the blocks grow with log(1/eps).
* *A shift s of the parameter is hidden by the fluctuations of n variables if s sqrt(n) is small* (Section 6.1): J. T. Chayes, L. Chayes, D. S. Fisher, T. Spencer, Phys. Rev. Lett. 57 (1986), 2999-3002 (auditor, from lecture notes).
* *Poisson potentials:* J.-M. Combes, P. D. Hislop, J. Funct. Anal. 124 (1994), 149-180 (random strengths with a bounded density), and A. Tip, J. Phys. A 27 (1994), 1057-1069 (special repulsive profiles, high energies) (both: auditor, abstracts).
* What I still regard as new: the comparison of two nearby laws, from above with a monotone coupling and from below with a total variation coupling, and the theorem itself. Neither the audit nor I found it in the literature; a search cannot exclude it.

**[C5] The numerical test.** In 3 of the 5 runs of `lemma_check.py` the space ran 1_{(-infinity,E_0]}(Ht) is zero, so the test of Lemma 3 is empty there. The audit has a better test of Lemmas 1 to 4 (`audit/lemma14_check.py`, d = 1 and 2, subspaces of dimension 5 to 28); it is consistent with the lemmas. The repository ignores `*.out`; a copy of the output is `lemma_check_out.txt`.

**After these corrections the new part is:** continuity of the IDS at all energies for alloy-type potentials with atoms in the single-site law, d >= 4, and for repulsive Poisson potentials with fixed strength, d >= 2, with the modulus of Theorem 1. The status of P284 is unchanged (open for general ergodic potentials, d >= 4).
