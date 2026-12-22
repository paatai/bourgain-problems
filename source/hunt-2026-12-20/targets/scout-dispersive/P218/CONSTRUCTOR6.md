# P218, sixth note: almost-periodic solutions of the non-linear random Schroedinger equation on Z for EVERY hopping eps != 0 (arbitrary disorder)

scout-dispersive, 22 December 2026. AI-generated. State: audited (AUDIT6.md, final version 15:54 UTC: valid with minor fixes, conditional on (P4)); Theorem F and the existence of dominant modes were also proved by two agents that saw only the statements (BLIND8.md, 15:44 UTC; BLIND8-B.md, 16:01 UTC). The fixes of the audit are entered here at 16:01 UTC; list of all changes: CHANGES6.md; the audited text is
audit6/CONSTRUCTOR6-frozen-1515.md (sha256 b599d03f...). This note extends case (I) of Theorem D of CONSTRUCTOR4.md (audited: AUDIT4.md, AUDIT4-KAM.md; reconstructed: BLIND4.md, BLIND4-B.md). Only two things are new: a weaker condition on the excited modes (Section 0), for which the twist lemma still holds (Section 2),
and the proof that for d = 1 and every eps != 0 there are infinitely many modes with this property (Section 1). The proof uses, as Theorem D does, property (P4), that is Theorem B (iii) of CONSTRUCTOR2.md (audited, not reconstructed).

## 0. Results

Setting, notation and property (L) as in CONSTRUCTOR4.md, Section 0:  H = eps Delta+V on l^2(Z^d), V_x independent with bounded densities supported in [-W,W],
 (NLS)   i u_t = Hu + lam|u|^{2p}u on Z^d,   p >= 1 an integer, lam real, lam != 0;
E_n, psi_n are the eigenvalues and the real normalized eigenfunctions of H. In this note a centre x_n of psi_n is a site at which |psi_n| is maximal (any choice). For these centres (P1)-(P4) of CONSTRUCTOR4.md, Section 1, hold almost surely, with
 (0.0)    |psi_n(x_n)|^2 >= c(1+|x_n|)^{-1},   c = c(V) > 0.
(Proof. Let mu_1 < mu. By (L) almost surely Q(x,y) := sum_n|psi_n(x)||psi_n(y)| <= C(1+|x|)^{d+1}e^{-mu_1|x-y|} for all x, y. As x_n is a maximum, |psi_n(y)|^2 <= |psi_n(x_n)||psi_n(y)| <= Q(x_n,y). So the sum of |psi_n(y)|^2 over |y-x_n| > C'log(2+|x_n|) is <= 1/2, and the other sites give 1/2 <= C(log(2+|x_n|))^d|psi_n(x_n)|^2; this is (0.0). Division of
|psi_n(x_n)||psi_n(y)| <= Q(x_n,y) by |psi_n(x_n)| gives (P3); by (0.0) and sum_n psi_n(y)^2 = 1 at most C(1+|y|) centres are equal to y; this gives (P2). (P4): AUDIT2.md, Remark R2, or: if x'_n is the centre used in CONSTRUCTOR2.md, then |psi_n(x'_n)| >= c(1+|x'_n|)^{-(d+1)/2} and (P3) give |x'_n-x_n| <= C log(2+|x_n|), so 1+|x'_n| <= C(1+|x_n|),
and (P4) for the x'_n implies (P4) for the x_n with other constants.) The proof of Theorem D uses of the centres only (P1)-(P4) (CHANGES4.md; the same choice is made in the paper).

DEFINITION. Let p >= 1. The mode j is called p-DOMINANT if
 (0.1)    4(p+1) sum_x psi_j(x)^{2p}psi_n(x)^2 <= tau_j := sum_x psi_j(x)^{2p+2}      for all modes n != j.
In words: in the leading (degree 2p+2) part of the energy the mode j interacts with itself much more than with any other single mode. For p = 1: 8 sum psi_j^2psi_n^2 <= sum psi_j^4 for all n != j. The condition does not say that psi_j is concentrated near one site.

THEOREM F. Assume (L), d >= 1. In case (I) of Theorem D the words "theta_p-good modes" can be replaced by "p-dominant modes". That is: there are a = a(p,d,mu) > 0 (the same as in Theorem D) and a set of potentials V of probability one such that for each V in this set and all p >= 1, lam != 0 the following holds with some R_0 = R_0(V,p) >= 1.
Let S = {s_1,s_2,...} be an infinite set of p-dominant modes with |x_{s_1}| >= R_0 and |x_{s_{i+1}}| >= 2|x_{s_i}| for all i, and eta_s := delta^2e^{-4a|x_s|}. There are delta_0 > 0 and C (depending on V, p, lam, not on S) such that for 0 < delta <= delta_0 all conclusions of Theorem D hold: there is a compact set O in Y = prod_{s in S}[eta_s,2eta_s], whose
complement in Y has normalized product measure <= C delta^{2p}, and for y in O a continuous injective map U_y : T^S -> l^2(Z^d) and a vector omega(y) in R^S with components that are linearly independent over Q, such that u(t) = U_y(th+t omega(y)) solves (NLS) for all real t and all th in T^S; and
   |<U_y(th),psi_s>-y_s^{1/2}e^{-i th_s}| <= C delta^{2p}y_s^{1/2} (s in S),   |<U_y(th),psi_n>| <= C delta^{2p+1}e^{-2a|x_n|} (n not in S),   |omega_s(y)-E_s| <= C delta^{2p},   |U_y(th)(x)| <= C delta e^{-a|x|}.

Scope of Theorem F. It is a theorem on lacunary sets S. (0.1) bounds T_{sj} := sum_x psi_s(x)^2psi_j(x)^{2p} for single modes s; that the sum over all s in S\{j} is small, too, follows from the distances of the centres ((c) in the proof of Lemma 3). For finite lacunary sets with |x_{s_1}| >= R_0 the same proof works; for dominant modes that are near each other we get nothing, in contrast to case (F) of Theorem D.

COROLLARY G (d = 1, every eps != 0). Let d = 1, let the V_x be independent and identically distributed with a bounded density of compact support, and let eps != 0 be ARBITRARY. For almost every V the following holds for all p >= 1 and all lam != 0. There are infinitely many p-dominant modes; more precisely, the set of their centres has positive lower density in Z. (NLS) has solutions that are almost
periodic in time with infinitely many rationally independent frequencies and satisfy sup_t|u(t,x)| <= C delta e^{-a|x|}, x in Z; they are the solutions of Theorem F, for every sequence S of p-dominant modes as in Theorem F.

Remarks. (1) Every theta_p-good mode is p-dominant, so Theorem F contains case (I) of Theorem D. (If psi_j(x)^2 >= 1-theta, then sum psi_j^{2p}psi_n^2 <= psi_n(x)^2+sum_{x' != x}psi_j(x')^2 <= 2theta, tau_j >= (1-theta)^{p+1}, and 8(p+1)theta_p <= 0.03 <= (1-theta_p)^{p+1}.)
(2) In Theorem D and Corollary E the hopping must be small, eps_0 depends on p, and for d = 1 there are no good modes at all if |eps| is large compared with the disorder. In Corollary G there is no condition on eps and no dependence on p. So for d = 1 there are such solutions for every eps != 0, but only over dominant modes, which are rare for large |eps| (Remark (3)). For finitely many frequencies arbitrary disorder is treated by Liu and Wang (Comm. Math. Phys. 405 (2024), 272, Theorem 1.1); they have no condition on the shape of the eigenfunctions.
(3) The density of p-dominant modes that the proof gives is positive but extremely small if |eps| is large (the proof looks for a rare local configuration of V). For the theorem only infinitely many modes are needed.
Dominant modes are indeed rare for large |eps|: for V uniform on [0,1] the share of 1-dominant modes in samples (boxes of length 1000, modes far from the ends, floating point, illustration only) is 42 %, 16 %, 0.94 %, 0.015 %, 0.018 % for eps = 0.05, 0.1, 0.25, 0.5, 1 (code/check6_rarity.py, .out; AUDIT6.md, Section 4, has 0.9 %, 0.014 %, 0.022 % for the last three). So Corollary G is an existence theorem for special initial data.
(4) As in Theorem D the tori are not of full dimension, and nothing is said about typical initial data.
(5) For |eps| >= W there are indeed no theta_p-good modes: if psi(x)^2 >= 1-theta and y = x+1, then eps psi(x) = (E-V_y)psi(y)-eps psi(y+1), |E| <= 2|eps|+W, so |eps|(1-theta)^{1/2} <= (3|eps|+2W)theta^{1/2} <= 5|eps|theta^{1/2}, which is false for theta < 1/26.

## 1. Dominant modes exist for d = 1 and every eps != 0

LEMMA 1. Let d = 1, eps != 0, p >= 1, and let the V_x be i.i.d. with a bounded density g of compact support, |V_x| <= W. There is c_0 > 0 such that with positive probability H has a p-dominant normalized eigenfunction psi with psi(0)^2 >= c_0.

Proof. The notation of this proof is local. The unitary map u(x) -> (-1)^xu(x) changes eps into -eps and does not change squares of eigenfunctions; so let eps > 0. The law of V_0 is absolutely continuous, so its support contains two points v_0 < v_1. Put h := v_1-v_0 > 0. All eigenvalues are in I_0 := [-2eps-W,2eps+W]. Almost surely H has pure point spectrum with simple eigenvalues,
and (psi_n) is an orthonormal basis; we consider only such V. Let mu_x = sum_n psi_n(x)^2 delta_{E_n} be the spectral measure of H for delta_x.

Step 1 (the limit operator). Let H_* := eps Delta+v_0+h delta_0 (h times the projection onto delta_0). Let chi > 0 be the number with 2eps sinh chi = h, and t := tanh chi in (0,1), phi(x) := t^{1/2}e^{-chi|x|}. Then ||phi|| = 1 and H_*phi = E_*phi with E_* := v_0+2eps cosh chi > v_0+2eps. H_* has no other eigenvalue. Indeed, let H_*u = Eu, u in l^2, u != 0. For x != 0 the recursion
eps(u(x+1)+u(x-1)) = (E-v_0)u(x) has a non-zero solution in l^2 near +infinity or -infinity only if |E-v_0| > 2eps, and then u(x) = u(0)r^{|x|} with |r| < 1, eps(r+1/r) = E-v_0 (u(0) = 0 would give u = 0). At x = 0: 2eps r+h = E-v_0 = eps(r+1/r), so h = eps(1/r-r) > 0, hence r > 0 and r = e^{-chi}.
The spectrum of H_* on the orthogonal complement of phi is [v_0-2eps,v_0+2eps] (rank one perturbation; no other eigenvalue). Let mu*_x be the spectral measure of H_* for delta_x. Its only atom is at E_*, with mass phi(x)^2.
Fix rho with 0 < rho < (E_*-v_0-2eps)/2, and J := [E_*-rho,E_*+rho]. Then J is disjoint from [v_0-2eps,v_0+2eps], and in fact has a distance >= rho from it.

Step 2 (local spectral measures). For N >= 1 and 0 < eta < rho/2 let A_{N,eta} be the event that |V_0-v_1| < eta and |V_x-v_0| < eta for 1 <= |x| <= N. It has positive probability, because v_0, v_1 are in the support.
Claim: for all R >= 1 and vt > 0 there are N_1 and eta_1 such that for N >= N_1, eta <= eta_1 and V in A_{N,eta}
 (1.1)   mu_0(J) >= t-vt;        mu_x(J) <= phi(x)^2+vt for |x| <= R;        mu_x({E}) <= vt for |x| <= R and all E not in J.
Suppose this is false. Then there are vt, R and V^{(i)} in A_{N_i,eta_i} with N_i -> infinity, eta_i -> 0, for which one of the three statements fails; after passing to a subsequence it is always the same one, with the same x. For finitely supported f we have H^{(i)}f -> H_*f. The norms are bounded, so H^{(i)} -> H_* strongly, f(H^{(i)}) -> f(H_*) strongly for continuous f, and mu^{(i)}_x -> mu*_x weakly for every x.
The first statement: liminf mu^{(i)}_0(J) >= mu*_0(interior of J) = phi(0)^2 = t. The second: limsup mu^{(i)}_x(J) <= mu*_x(J) = phi(x)^2, as J is compact. The third: if mu^{(i)}_x({E_i}) > vt with E_i in I_0\J, let E_i -> E' for a subsequence. Then E' != E_*, and mu*_x([E'-r,E'+r]) >= limsup mu^{(i)}_x([E'-r,E'+r]) >= vt for all r > 0, so mu*_x({E'}) >= vt, a contradiction. This proves the claim.

Step 3 (the half-lines). Let E be real. For x >= N+1 consider the recursion
 (1.2)   eps u(x+1)+eps u(x-1)+V_xu(x) = Eu(x),    x >= N+1,      for u on {N,N+1,...}.
By Fuerstenberg's theorem (the Lyapunov exponent is positive for every E, because the support of the law has more than one point) and the theorem of Oseledec and Ruelle, almost surely (E fixed) there is a solution u != 0 that decays exponentially; it is unique up to a factor among all solutions in l^2 (two l^2 solutions have Wronskian 0). Almost surely u(N) != 0 and u(N+1) != 0: the restriction of u to {N+1,N+2,...} is determined, up to
a factor, by V_x, x >= N+2; if u(N+1) = 0 then u(N) = -u(N+2) != 0; if u(N+1) != 0, then u(N) = 0 means V_{N+1} = E-eps u(N+2)/u(N+1), which has probability 0. The same argument one step further gives u(N+1) != 0 almost surely. Put
   m_+ = m_+(E) := u(N+1)/u(N),     M_+ = M_+(E) := sum_{x > N}u(x)^2/u(N)^2 < infinity.
The law of M_+(E) does not depend on N, because the V_x are i.i.d. In the same way we define m_-, M_- on the left half-line {-N,-N-1,...}.
(Measurability. For L > N let q_L(E,V) be the minimum of sum_{x=N}^{L}u(x)^2 over the solutions of (1.2) with u(N)^2+u(N+1)^2 = 1. q_L is continuous in (E,V) and non-decreasing in L, and an l^2 solution exists if and only if sup_L q_L < infinity; then it is the limit of the minimizers, up to signs. So the set of these (E,V) and the functions m_+, M_+ on it are jointly measurable in (E,V).)

Step 4 (inside). Let E in J and V in A_{N,eta}, Lam := {1,...,N}, H_Lam the restriction of H to l^2(Lam). For x in Lam we have E-V_x >= D_0 := E_*-rho-v_0-eta > 2eps. Put r := 2eps/D_0 < 1 (now eta is fixed, and r depends on eta). By the Neumann series K_E := (E-H_Lam)^{-1} = sum_{k >= 0}((E-V)^{-1}eps Delta_Lam)^k(E-V)^{-1} exists, and
   0 < K_E(x,y) <= sum_{k >= |x-y|}r^kD_0^{-1} = r^{|x-y|}/(D_0(1-r)),   so   0 < eps K_E(x,y) <= r^{|x-y|+1}/(2(1-r)).
Let psi be a real solution of Hpsi = Epsi on the whole line that is in l^2 near +infinity, let m_+, M_+ exist for this E, and u(N) != 0. Then psi is a multiple of u on {N,N+1,...}, so psi(N+1) = m_+psi(N). From (E-H_Lam)psi = eps(psi(0)delta_1+psi(N+1)delta_N) on Lam we get psi(N) = a_N psi(0)+c_N psi(N+1), a_N := eps K_E(N,1), c_N := eps K_E(N,N) > 0, that is
 (1.3)   (1-c_Nm_+)psi(N) = a_N psi(0),     sum_{x > N}psi(x)^2 = M_+ psi(N)^2.
Here 0 < a_N <= r^N/(2(1-r)) and 0 < c_N <= r/(2(1-r)); a_N and c_N depend on E and V_1,...,V_N only.

Step 5 (bad energies are rare). Let B_+ be the set of all E in J for which u, m_+, M_+ as in Step 3 do not exist, or u(N) = 0, or |1-c_Nm_+| < r^{N/4}, or M_+ > r^{-N/4}. Let B_- be the analogous set for the left side, and B := B_+ united with B_-. B depends on (V_x)_{x != 0} only. Fix E in J and values of V_1,...,V_N in (v_0-eta,v_0+eta), and hence c_N. The variables V_x, x > N, are independent of them. We have
P(M_+ > r^{-N/4}) -> 0 for N -> infinity, because the law of M_+(E) does not depend on N and M_+ is finite almost surely. Let vz := r^{N/4} <= 1/2. If |1-c_Nm_+| < vz, then 1/m_+ is in an interval of length 2c_Nvz/(1-vz^2) <= 3c_Nvz. By (1.2) with x = N+1, 1/m_+ = (E-V_{N+1})/eps-u(N+2)/u(N+1), and u(N+2)/u(N+1) does not depend on V_{N+1}. So
P(|1-c_Nm_+| < vz | V_1,...,V_N) <= 3eps c_Nvz sup g <= C r^{N/4}. Therefore P(E in B | V_x, 1 <= |x| <= N) <= pi_N(E) with a deterministic sequence pi_N(E) -> 0 for every E in J, and by Fubini and dominated convergence E( |B| | V_x, 1 <= |x| <= N ) <= int_J min(1,pi_N(E))dE -> 0, uniformly for V_x in (v_0-eta,v_0+eta), 1 <= |x| <= N. (|B| is the Lebesgue measure.)

Step 6 (spectral averaging in V_0). If the V_x, x != 0, are fixed and mu_0^{(v)} is the spectral measure of H for delta_0 with V_0 = v, then int_R mu_0^{(v)}(B)dv = |B|. Hence E( mu_0(B); |V_0-v_1| < eta | V_x, x != 0 ) <= sup g |B|, and by Step 5
   E( mu_0(B) | A_{N,eta} ) <= sup g . sup E( |B| | V_x, 1 <= |x| <= N )/P(|V_0-v_1| < eta) -> 0       (N -> infinity, eta fixed).
So for large N the conditional probability of { mu_0(B) < t/4 }, given A_{N,eta}, is at least 1/2.

Step 7 (an eigenfunction close to phi). Let R and vt be given, vt <= t/4, and eta <= eta_1 as in Step 2 and fixed; let N >= N_1 be large. With positive probability V in A_{N,eta} and mu_0(B) < t/4; by (1.1) mu_0(J\B) >= t-vt-t/4 > 0. So there is an eigenvalue E_s in J\B with psi_s(0) != 0. For E = E_s and psi = psi_s, (1.3) and the definition of B give
|psi_s(N)| <= r^{-N/4}a_N <= C r^{3N/4} and sum_{x > N}psi_s(x)^2 <= r^{-N/4}C^2r^{3N/2} = C^2r^{5N/4}, and the same on the left. Let psi^N be the restriction of psi_s to [-N,N], extended by 0. Then ||psi_s-psi^N|| <= C r^{N/2}, and (H_*-E_s)psi^N is the sum of (V*-V)psi^N, V* := v_0+h delta_0, which has norm <= eta,
and of (H-E_s)psi^N, which is supported at the sites +-N, +-(N+1) and has norm <= C r^{N/2}. Decompose psi^N = <psi^N,phi>phi+xi, xi orthogonal to phi. The distance of E_s to the spectrum of H_* on the complement of phi is >= rho. So ||xi|| <= (eta+C r^{N/2})/rho. As ||psi_s|| = 1, with a suitable sign of psi_s
 (1.4)   ||psi_s-phi|| <= 2||xi||+2||psi_s-psi^N|| <= 2eta/rho+C r^{N/2} =: vt'.
(Write psi_s = <psi^N,phi>phi+e with ||e|| <= ||xi||+||psi_s-psi^N||; then | |<psi^N,phi>|-1 | <= ||e||.) vt' is as small as we want, if first eta and then 1/N is small.

Step 8 (dominance). By (1.4) |psi_s(x)^2-phi(x)^2| <= 2vt' for all x. Let n != s and |x| <= R. If E_n is not in J, then psi_n(x)^2 <= mu_x({E_n}) <= vt. If E_n is in J, then psi_n(x)^2 <= mu_x(J)-psi_s(x)^2 <= vt+2vt'. So in both cases psi_n(x)^2 <= vt+2vt' for |x| <= R, and with psi_n(x)^2 <= 1, psi_s^{2p} <= psi_s^2
   sum_x psi_s(x)^{2p}psi_n(x)^2 <= vt+2vt'+sum_{|x| > R}psi_s(x)^2 <= vt+2vt'+2vt'^2+2sum_{|x| > R}phi(x)^2       for all n != s,
   sum_x psi_s(x)^{2p+2} >= psi_s(0)^{2p+2} >= (t-2vt')^{p+1}.
Now choose first R so large, then vt, then eta, and then N such that the right side of the first line is at most (t/2)^{p+1}/(4(p+1)) and 2vt' <= t/2. Then psi_s is p-dominant and psi_s(0)^2 >= t/2 =: c_0. This happens with positive probability. QED

COROLLARY 2. Under the assumptions of Lemma 1, almost surely, for every p >= 1: the set X_p of all sites x for which there is a p-dominant mode n with psi_n(x)^2 >= c_0 has positive lower density in Z. The set of the centres of the p-dominant modes has positive lower density in Z. In particular there are infinitely many p-dominant modes, and |x_n| is unbounded on them.
Proof. Let N, eta, B be as at the end of the proof of Lemma 1, and let G_0 be the event that V in A_{N,eta} and mu_0(B) < t/4. It is measurable, because by Step 3 the condition E in B is jointly measurable in (E,V) and because V -> mu_0 is weakly continuous. P(G_0) > 0 by Step 6, and by Steps 7 and 8 almost surely on G_0 we have 0 in X_p. The V_x are i.i.d.,
so by the ergodic theorem the set of all x for which the translate of G_0 by x occurs has almost surely the density P(G_0) > 0, and almost surely it is contained in X_p. Let x in X_p, |x| <= R, and n a corresponding mode. By (P3) c_0^{1/2} <= |psi_n(x)| <= C(1+|x_n|)^{A_0}e^{-(mu/2)|x-x_n|}, so |x-x_n| <= C log(2+|x_n|), and hence |x-x_n| <= C' log(2+R).
As sum_xpsi_n(x)^2 = 1, a mode belongs to at most 1/c_0 sites x in this way. So at least c_0 #(X_p in [-R,R]) different p-dominant modes n with |psi_n(x_n)|^2 >= c_0 have their centres in [-R-C'log(2+R),R+C'log(2+R)]. As sum_npsi_n(y)^2 = 1, at most 1/c_0 of these modes have the same centre y. So there are at least c_0^2 #(X_p in [-R,R]) different centres in
this interval. QED

## 2. The twist for dominant modes (replaces Lemma 6 of CONSTRUCTOR4.md in case (I))

We use (P1)-(P4), the normal form Z = Z_1+...+Z_J and Lemma 5 of CONSTRUCTOR4.md, and a <= mu/(32 r_+), r_+ = (J+1)^2p+1, J = 999; so 4a(p+1) < mu/32. By (0.0)
 (2.1)   tau_j >= |psi_j(x_j)|^{2p+2} >= c(1+|x_j|)^{-A_1},    A_1 := p+1.

LEMMA 3. There is R_0 = R_0(V,p) >= 1 such that for small delta the following holds. Let S = {s_1,s_2,...} be a set of p-dominant modes with |x_{s_1}| >= R_0, |x_{s_{i+1}}| >= 2|x_{s_i}|, let eta_s = delta^2e^{-4a|x_s|}, y in Y, let S' be a finite subset of S, and let I = I(y) be the sequence with I_s = y_s for s in S' and I_n = 0 for all other modes. Then for every k in Z^{S'}\{0}, j in S' with |k_j| = max|k_s|, all modes n, m
that are not in S', and s_1, s_2 in {-1,0,1}
 (2.2)   sgn(lam k_j) d/dy_j [ sum_{s in S'}k_s(d_sZ)(I(y))+s_1(d_nZ)(I(y))+s_2(d_mZ)(I(y)) ] >= (p|lam|/4) tau_j |k_j| eta_j^{p-1}.
R_0 does not depend on S, S', and "small delta" depends on V, p, lam only.
Proof. Write T_{nj} := sum_xpsi_j(x)^{2p}psi_n(x)^2, X(x) := y_jpsi_j(x)^2, X'(x) := sum_{s in S', s != j}y_spsi_s(x)^2. By (2.6) of CONSTRUCTOR4.md Z_1(I) = (lam/(p+1)) sum_x f((I_npsi_n(x)^2)_n), f(X) = sum_{|al| = p+1}binom(p+1,al)^2X^al.
 (a) All terms of Z_1 have the sign of lam, and the term al = (p+1)e_j gives sgn(lam)d_j^2Z_1(I) >= p|lam|y_j^{p-1}tau_j.
 (b) Let n != j. In d_nd_jZ_1(I) the terms that contain only I_j come from al = pe_j+e_n, with binom(p+1,al)^2 = (p+1)^2; their sum is lam p(p+1)y_j^{p-1}T_{nj}. The other terms contain a factor X'. Since binom(p+1,al)^2 <= (p+1)!binom(p+1,al), they are together at most
   |lam|p(p+1)! sum_xpsi_n(x)^2psi_j(x)^2[(X(x)+X'(x))^{p-1}-X(x)^{p-1}]       (zero if p = 1).
 Call the sum over x here Sig_n, and Sig' := sum_xpsi_j(x)^2[(X+X')^{p-1}-X^{p-1}]; then Sig_n <= Sig' and sum_n Sig_n <= Sig', because sum_npsi_n(x)^2 = 1.
 (c) Claim: with g'(x) := sum_{s in S, s != j}psi_s(x)^2 we have
   Sig' <= C e^{-(mu/32)|x_j|}eta_j^{p-1}      and      Sig'' := sum_xpsi_j(x)^{2p}g'(x) <= C e^{-(mu/32)|x_j|},     C independent of S, S', j, delta.
 By (P3) with mu_1 = mu/2, psi_s(x)^2 <= C(1+|x_s|)^{2A_0}e^{-mu|x-x_s|}. For s != j in S, |x_s-x_j| >= (1/2)max(|x_s|,|x_j|). If |x-x_j| <= |x_j|/4, then |x-x_s| >= (1/4)max(|x_s|,|x_j|); the numbers |x_s| grow at least geometrically, so g'(x) <= C e^{-(mu/8)|x_j|}, and X'(x) <= 2delta^2g'(x) <= C e^{-(mu/8-4a)|x_j|}eta_j <= C e^{-(mu/16)|x_j|}eta_j.
 As X <= 2eta_j, (X+X')^{p-1}-X^{p-1} <= C e^{-(mu/16)|x_j|}eta_j^{p-1} for these x. Since sum_xpsi_j(x)^2 = 1, these x contribute at most C e^{-(mu/16)|x_j|}eta_j^{p-1} to Sig' and C e^{-(mu/8)|x_j|} to Sig''. For the other x we use X+X' <= 2delta^2 sum_s psi_s(x)^2 <= 2delta^2, g'(x) <= 1 and
 sum_{|x-x_j| > |x_j|/4}psi_j(x)^2 <= C(1+|x_j|)^{2A_0}e^{-(mu/4)|x_j|} <= C e^{-(mu/8)|x_j|}: they contribute at most C delta^{2(p-1)}e^{-(mu/8)|x_j|} = C e^{-(mu/8-4a(p-1))|x_j|}eta_j^{p-1} <= C e^{-(mu/16)|x_j|}eta_j^{p-1} to Sig' and C e^{-(mu/8)|x_j|} to Sig''. This proves the claim.
 (d) By (b), (c), y_j <= 2eta_j and sum_{s in S', s != j}T_{sj} <= Sig'', and by (2.1), if |x_j| >= R_0 and R_0 = R_0(V,p) is large,
   sum_{s in S', s != j}|d_sd_jZ_1(I)| <= |lam|C e^{-(mu/32)|x_j|}eta_j^{p-1} <= (p|lam|/32)tau_jeta_j^{p-1},
   |d_nd_jZ_1(I)| <= |lam|p(p+1)y_j^{p-1}T_{nj}+(p|lam|/32)tau_jeta_j^{p-1}          for every n != j.
 (e) For 2 <= i <= J, (Z4) with h = 2delta^2 and ip-1 >= (p-1)+p give sum_n|d_nd_jZ_i(I)| <= C(1+|x_j|)^A(2delta^2e^{-4a|x_j|})^{ip-1} <= C delta^{2p}(1+|x_j|)^Ae^{-4ap|x_j|}eta_j^{p-1} <= C'delta^{2p}tau_jeta_j^{p-1} by (2.1). For small delta all i >= 2 together contribute at most (p|lam|/32)tau_jeta_j^{p-1}.
 (f) By (0.1) 2p(p+1)T_{nj} <= (p/2)tau_j. The derivative in (2.2) is k_jd_j^2Z+sum_{s != j}k_sd_jd_sZ+s_1d_jd_nZ+s_2d_jd_mZ with |k_s| <= |k_j|, |k_j| >= 1, n, m != j. So its product with sgn(lam k_j) is at least
   p|lam|tau_j[ |k_j|y_j^{p-1}-(1/2)y_j^{p-1}-|k_j|eta_j^{p-1}/32-2eta_j^{p-1}/32-3|k_j|eta_j^{p-1}/32 ] >= p|lam|tau_j|k_j|eta_j^{p-1}(1/2-6/32) >= (p|lam|/4)tau_j|k_j|eta_j^{p-1}.
 (The last term in the bracket is (e), used for d_j^2, for the sum over s and for n, m: at most |k_j|+2 <= 3|k_j| times.) QED

## 3. Proof of Theorem F

We repeat the proof of Theorem D in case (I). I went through CONSTRUCTOR4.md and list all places at which the goodness of the modes in S is used:
 - Section 0: definition of the centre and "different good modes have different sites". Here the centres are maxima of |psi_n|, and different elements of S have different centres because |x_{s_{i+1}}| >= 2|x_{s_i}| > 0.
 - Section 1, (P1): the lower bound at the centre; see (0.0), which is used here in (2.1).
 - Lemma 6 and (2.9). Replaced by Lemma 3 and (2.2). The bounds for d_j^2Z and for sum_{n != j}|d_nd_jZ| in Lemma 6 are used only for (2.9).
 - (2.9) is used only once: in Section 5, proof of Lemma 8, for the increment of the diagonal part. See below.
 - Section 7 (Corollary E). Replaced by Section 4 below.
Sections 2 (without Lemma 6), 3, 4 and 6 do not contain the word good; they use of S in case (I) only |x_{s_1}| >= R_0 >= 1, |x_{s_{i+1}}| >= 2|x_{s_i}| (for b_nu <= C(1+log L_nu), and in Step 6 (b)), and eta_s = delta^2e^{-4a|x_s|}. The constants do not depend on S (CHANGES4.md, note 9).

Lemma 8 with (2.2). Notation of CONSTRUCTOR4.md, Section 5; eps_nu, al_nu, L_nu are the scales defined there (eps_nu has nothing to do with the hopping eps). Let j in S_nu, |k_j| = max|k_s| >= 1, y, y' in O_nu different only in the coordinate j, t := y'_j-y_j > 0. The entries of the diagonal part are of the form in (2.2) with S' = S_nu and with modes n, m in A'_nu, which are not in S. By (2.2), sgn(lam k_j) times the increment of the diagonal part is >= (p|lam|/4)tau_j|k_j|eta_j^{p-1}t.
The norm of the increment of the other part is at most |k_j|eps_{nu(j)}^{1/4-15iota}t/eta_j, as before (nu(j) is the first index with j in S_{nu(j)}). By (3.1) and (2.1), and since |x_j| <= 2L_{nu(j)}, eta_j^ptau_j >= c eps_{nu(j)}^{6iota}(1+2L_{nu(j)})^{-A_1}, and (1+2L_nu)^{A_1} is a slow family. So for small delta (uniformly in j and S)
|k_j|eps_{nu(j)}^{1/4-15iota}t/eta_j <= (p|lam|/8)tau_j|k_j|eta_j^{p-1}t. Hence sgn(lam k_j)(L_i(y')-L_i(y)) >= (p|lam|/8)tau_jeta_j^{p-1}t, and by Weyl's inequality the set of the y_j (other coordinates fixed) for which y is in O_nu and the l-th eigenvalue is in (-al_nu,al_nu) has diameter at most 16al_nu/(p|lam|tau_jeta_j^{p-1}). Its normalized
measure in [eta_j,2eta_j] is at most 16al_nu/(p|lam|tau_jeta_j^p) <= C(1+2L_nu)^{A_1}eps_nu^{8iota-6iota}, because j in S_nu. The number of triples (k,i,l) is slow. So Prob(Zone_nu) <= eps_nu^{iota} for small delta, and Prob(Y\O) <= 2delta^{2p} as before.

All other parts of the proof of Theorem D are unchanged. This proves Theorem F. The set of potentials of probability one is the set of all V with (P1)-(P4). QED

## 4. Proof of Corollary G

For d = 1 and i.i.d. V_x with a bounded density of compact support, (L) holds for every eps != 0 (Kunz and Souillard). So almost every V has the properties (P1)-(P4), and by Corollary 2, for all p >= 1 at once, infinitely many p-dominant modes with unbounded centres. Hence for all p one can choose p-dominant modes s_1, s_2,... with |x_{s_1}| >= R_0(V,p) and |x_{s_{i+1}}| >= 2|x_{s_i}|. Apply Theorem F. QED

## 5. What is known, what is new, what stays open

KNOWN. Finitely many frequencies: W. Liu and W.-M. Wang, "Nonlinear Anderson localized states at arbitrary disorder", Comm. Math. Phys. 405 (2024), 272 (refereed; read in the accepted manuscript, https://par.nsf.gov/servlets/purl/10580475; the arXiv version 2201.00173 has only d = 1). Theorem 1.1: d = 1, every eps != 0. Theorem 7.1: every d >= 1, if H is localized (semi-uniform bound) and satisfies
the estimates of Wegner and Minami; by Remark 16 there this is true "in arbitrary dimensions at high disorder". V is fixed outside an event of small probability, the amplitudes are the parameters, and ANY b eigenfunctions with centres near b sites that are far from each other can be excited; there is no condition like (0.1). Numerical evidence and empirical arguments for infinite-dimensional tori
for d = 1, p = 1: Johansson, Kopidakis, Aubry, EPL 91 (2010), 50001, arXiv:1007.1912 (read); they predict that the region of such tori shrinks to zero for weak disorder. Almost-periodic solutions for small |eps|: Theorem D of CONSTRUCTOR4.md and CONSTRUCTOR5-independent.md (both of this project). I searched the web and arXiv on 22 December 2026 (two more searches at 15:00 UTC, for "arbitrary disorder" and "weak disorder") and found no almost-periodic solutions for the
random equation with hopping, for any eps.
NEW, as far as I know: Corollary G for every eps != 0; the condition (0.1), under which the twist argument works; Lemma 1. The reservation about Section 4.2 of Froehlich, Spencer and Wayne (1986) in the paper applies here, too.
The idea of Lemma 1 (a local configuration of the potential with exactly one bound state, spectral averaging against resonances with the outside) is standard in kind; I have not seen this statement.
OPEN. Tori of full dimension; modes that are not dominant (4(p+1) in (0.1) can be replaced by any number larger than 2(p+1), if the constants in (2.2), R_0 and delta_0 are adapted; below 2(p+1) the argument fails: for |k_j| = 1, n = m, s_1 = s_2 = -k_j the leading part of the left side of (2.2) is p|lam|y_j^{p-1}(tau_j-2(p+1)T_{nj}), which is negative if 2(p+1)T_{nj} > tau_j); d >= 2 outside the region of small |eps| (there (L) is not known for all energies). For d >= 2 and small |eps| the condition (0.1) could perhaps make eps_0 independent of p; I have not worked this out.

## 6. Sources

D. Damanik, A short course on one-dimensional random Schroedinger operators, arXiv:1107.1094 (lecture notes; read at the places): Theorem 2.17 (positive Lyapunov exponent for every real E if the support has at least two points), Theorem 2.8 (Oseledec-Ruelle), Theorem 3.2 (spectral averaging: int mu_lam(B)dlam = |B|), Section 3.2, formula (29) (for almost every V and almost every E there are exponentially decaying solutions at both ends), Section 4.1 (method of Kunz and Souillard, bounded densities of compact support: the PROOF of Theorem 4.1 there bounds E sum_k|phi_k(m)phi_k(n)| in finite boxes, uniformly in their size, and Fatou's lemma gives (L); the statement of Theorem 4.1, on sup_t|<delta_m,e^{-itH}delta_n>|, is weaker than (L);
he has eps = 1; the general case follows by division by eps). All other tools: CONSTRUCTOR4.md and the sources named there.

## 7. Checks

1. Finite boxes, floating point, illustration only (code/check6_dominant.py, .out). The configuration of Lemma 1 with v_0 = 0, v_1 = 1, eta = 0 and V uniform on [0,1] outside [-N,N], eps = 0.5, 1, 2: psi_s(0)^2 agrees with t = tanh chi, and the largest ratio T_{ns}/tau_s (p = 1) goes to 0 like 1/N (for eps = 1: 0.18, 0.059, 0.016, 0.008 for N = 10, 40, 160, 320). In boxes of length 1500 with V uniform on [0,1] the fraction of 1-dominant modes is 0.41, 0.16, 0.016 for eps = 0.05, 0.1, 0.25 (small samples, modes near the ends included; the larger samples of check6_rarity.py give 0.42, 0.16, 0.0094),
while there is no theta_1-good mode in the samples. So dominance is much weaker than goodness.
2. Consistency: for p = 1, tau_j = T_{jj} = sum psi_j^4, and the Hessian of Z_1 is lam(2T-diag T). (2.2) says that k_jT_{jj}+2s_1T_{nj}+2s_2T_{mj} has the sign of k_j; with (0.1), 2T_{nj}+2T_{mj} <= T_{jj}/2.
3. Where the argument would fail: without Step 5 the eigenfunction near phi could be split into two eigenfunctions (phi+-phi')/2^{1/2} by a resonance with a state outside [-N,N]; then T_{ns} = T_{ss}, and (0.1) fails. Such V exist in A_{N,eta}, so the lemma cannot be deterministic; Steps 5 and 6 show that they are rare.
