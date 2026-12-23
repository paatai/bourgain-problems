<!-- Blind reconstruction: P178, Theorem D and the bound of the Jacobian (statements (I), (II), (III)).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-4eaea8b5-4a51-5933-8e08-30cb31e77f22) that saw only the statement, the facts (F0), (F0'), (F1)-(F4) (no hint), not our proof; last part sent 18:50 UTC, 22 December 2026;
3 part(s), joined here without changes by the coordinator. No human has checked this text. -->

BLIND PROOF, FINAL REPORT, PART 1 of 3 (finished 18:50 UTC; no repository, no web, no git, no other agents used)

VERDICTS
(I)   RECONSTRUCTED. Uses only minimality and (F4).
(II)  RECONSTRUCTED, both inequalities, no log log loss. Uses minimality, (F1), (F3), (F4) and (F0) as given. Extra, not requested: Appendix A proves (F0) itself from minimality and (F1)-(F4), so (II) then rests only on minimality and the four classical facts.
(III) RECONSTRUCTED, given (F0') (taken as given, NOT proved by me; used in 5(b) and at the end of 5(c)).
No counterexample found. Checking so far: my own two readings as referee only; nobody else has read it. If you have others check it, the points that carry the weight are Lemma 2 (4.4, in part 2) and, for the extra, Lemma 3 and Lemma 4 (A.1, A.2, in part 3).

Complete text of BLIND.md follows: part 1 = Sections 0-3, part 2 = Sections 4-7, part 3 = Appendix A.

======================================================================
# BLIND PROOF — independent attempt

Time at start: Tue Dec 22 2026, 18:05 UTC.

## 0. The statements, word for word

SETTING. B_R is a ball of radius R in R^3 and B_{R/2} the concentric ball. For eps > 0 and u in H^1(B_R;R^2)
   zeta = 1-|u|^2,   V_eps(u) = zeta^2/(4 eps^2),   e_eps(u) = |grad u|^2/2 + V_eps(u),   E_eps(u;A) = int_A e_eps(u) dx,
and |Ju| = ( sum_{i<j} |u_{x_i} ^ u_{x_j}|^2 )^{1/2} (the 2x2 minors of grad u). "u is a minimizer in B_R" means: u in H^1(B_R;R^2), |u| <= 1, and u minimizes E_eps(.;B_R) among all maps in H^1(B_R;R^2) with the same trace on dB_R.

STATEMENTS TO PROVE.
(I) There are absolute constants C, eps_0 > 0: if 0 < eps <= eps_0 and u is a minimizer in B_1, then E_eps(u;B_{7/8}) <= C log(1/eps)^2. (No assumption on the trace or on the energy.)
(II) THEOREM D. There is an absolute constant C: if 0 < eps <= R/2 and u is a minimizer in B_R, then
   int_{B_{R/2}} zeta^{1/2} |grad u|^2 dx <= C E_eps(u;B_R)/log(R/eps),   and   int_{B_{R/2}} |Ju| dx <= C E_eps(u;B_R)/log(R/eps).
(III) Let G be a bounded domain in R^3 with smooth boundary, g in H^{1/2}(dG;S^1), ||g||^2 = int_G |grad w|^2 with w the harmonic extension of g, and u_eps any minimizer of E_eps(.;G) in H^1(G;R^2) with trace g, 0 < eps < 1. Then int_G |Ju_eps| <= C_G (1+||g||^2), with C_G depending only on G.

FACTS that you may use without proof.
 (F0) (for (II) and (III)) If 0 < eps <= R/2 and u is a minimizer in B_R, then int_{B_{R/2}} V_eps(u) <= C_0 E_eps(u;B_R)/log(R/eps).
 (F0') (only for (III)) In the setting of (III): int_G e_eps(u_eps)/log(2+dist(x,dG)/eps) dx <= C_G(1+||g||^2).
 For solutions of -Delta u = eps^{-2}u(1-|u|^2) in B_1, |u| <= 1 (Bethuel-Orlandi-Smets, Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) 4 (2005) 319-355), with Theta(x,r) = r^{-1}E_eps(u;B_r(x)) and absolute constants C_0, s_0, eta_0, a_0 > 0:
 (F1) Theta(x,r) is nondecreasing in r.
 (F2) clearing-out: if B_r(x) is in B_1, r >= eps, and B_{r/2}(x) contains a point with |u| <= 1-s_0, then Theta(x,r) >= eta_0 log(r/eps).
 (F3) if |u| > 1-s_0 in B_r(x), r >= eps, dist(x,dB_1) > sqrt(eps), Theta(x,r) <= (r/eps)^{a_0}, then V_eps(u) <= C_0 (eps^2/r^4)(1+Theta(x,r))^2 in B_{r/2}(x).
 (F4) |grad u| <= C_0/eps in B_{1-eps}.
(Remark: (F0) and (F0') are claims that others check at the moment; take them as given. For solutions that are not minimizers (I) and (II) are false: u = tanh(x_1/(eps sqrt 2)).)

TASK. (1) Save the statements word for word with the time at the top of BLIND.md. (2) First check whether they could be false (small vortex rings; many vortex lines at distance K eps; rapidly turning phase). (3) Prove (I), (II), (III) completely, with all details, or refute them. If (II) resists, prove the strongest version you can (for example with a factor (log log(1/eps))^4), and say exactly what is missing. (4) Reread your proof as a hostile referee: where is minimality used; are all constants absolute; scales between eps and 1; sums over scales; behaviour near dG in (III).
Verdict for each of (I), (II), (III): RECONSTRUCTED | PARTLY RECONSTRUCTED (which part) | FAILED (where) | STATEMENT FALSE (with a counterexample).

Rules: no repository, no web search for the statement or a paper containing it, no git, no other agents.

---
## Plan (saved 1st pass)
(I): compare u in B_r with P_a(harmonic extension of u|dB_r), P_a = projection onto S^1 from a random point a, plus a boundary layer of width eps.
     => E(r) <= C( L E'(r)^{1/2} + 1 ), L = log(1/eps). Integrate the ODE from 7/8 to 15/16.
(II): key lemma: if |u(y)| <= 1-s_0 then int_{B_r(y)} V >= c r log(r/eps)^{-8} (no small isolated vortex rings for minimizers).
     Proof: if dB_rho carries no point with |u|<=1-s_0, u has a phase on dB_rho, minimality gives E(rho) <= (2/3) rho E'(rho),
     so Theta grows like rho^{1/2} on "good" radii; Theta is between c and C log(r/eps)^2 (by (I)); so many radii are bad.
     Then cover {dist(x,S) < r} by balls of radius 2r centred on S; number * r <= C log^8 * E/L by (F0); energy in it <= C log^{10}(r/eps) E/L.
     (F3)+(I): zeta^{1/2} <= C (eps/r)(1+log(r/eps)) at distance r from S. Sum over r = 2^k eps converges.
     Jacobian: |Ju| <= |grad zeta||grad u|, weighted Caccioppoli for zeta with weight lambda^{-1}.
(III): Whitney balls + (II) + (F0').

---
## 1. Could the statements be false? (checks before the proof)

(a) Small vortex rings. A ring of radius rho0 in B_{1/2} has V-energy ~ rho0, |Ju|-mass ~ rho0, energy ~ rho0 log(rho0/eps). Many tiny rings (rho0 ~ K eps) would break (II) (mass ~ energy, no factor log(1/eps)). They must be excluded by minimality. For a minimizer an isolated ring cannot exist: Lemma 2 below shows int_{B_r(y)} V >= c r log(r/eps)^{-8} for ALL r between K_2 eps and a fixed fraction of the distance to dB_1, as soon as |u(y)| <= 1-s_0. So a "ring" always belongs to a structure that goes on through all larger scales.
(b) Many vortex lines at distance K eps. In B_{K'eps}(x) there would be ~ (K'/K)^2 lines; (I), rescaled, allows at most C log(K')^2 of energy/(K' eps). Contradiction for K' large. Dense lines exist only near dB_R (forced by the trace), and there (II) says nothing. At unit scale (I) allows ~ L lines per unit area with energy ~ L^2 (L = log(1/eps)): right side of (II) ~ L = number of lines. Consistent.
(c) Rapidly turning phase. u = e^{iNx_1}: energy N^2 in B_{7/8}. For N >> L it is better to put vortex lines in a layer of width ~1/N at the boundary: cost ~ N L << N^2. So N <= C L for minimizers, (I) is consistent (and sharp in the exponent 2). Then zeta ~ eps^2 N^2, int zeta^{1/2}|grad u|^2 ~ eps N^3 <= N^2/L. Consistent with (II).
(d) Tiny energies. E may be arbitrarily small (u nearly constant); both sides of (II) are then compared linearly in E; the proof must not produce terms like E^{3/4}. (It does not; see Section 6, item 8.)
No counterexample found; the proof follows.

## 2. Conventions and preliminaries

C, c > 0 are absolute constants that may change from line to line; C_1, C_4, K_1, ... are fixed absolute constants. "log" is natural. Theta(y,r) = r^{-1}E_eps(u;B_r(y)).

Remark on s_0. If s_0 is made smaller, (F3) becomes weaker (its hypothesis becomes stronger). In Sections 3-5 I use (F1), (F3), (F4) but NOT (F2). Hence there I may and do assume 0 < s_0 <= 1/10.

(P1) Restriction. If u is a minimizer in B_R and B_rho(y) is contained in B_R, then u is a minimizer in B_rho(y): if v in H^1(B_rho(y)) has the same trace as u on dB_rho(y), then v-u, extended by 0, is in H^1_0(B_R); compare u with u+(v-u). (All energies are finite as H^1 is in L^4.)
(P2) Scaling. E_eps(u;B_rho(y)) = rho E_{eps/rho}(u(y+rho .);B_1); minimizers go to minimizers.
(P3) A minimizer in B_1 satisfies -Delta u = eps^{-2}u(1-|u|^2) weakly; since |u| <= 1 the right side is bounded, so u is C^infinity in B_1 by elliptic regularity. (F1), (F3), (F4) apply.
(P4) |Ju| = |grad u^1 x grad u^2| <= |grad u^1||grad u^2| <= |grad u|^2/2.
(P5) Let f be smooth on dB_rho, f(rho w) = sum_k f_k(w) (w in S^2) its expansion in spherical harmonics, F(x) = sum_k (|x|/rho)^k f_k(x/|x|) its harmonic extension. With norms in L^2(S^2):
   int_{B_rho}|grad F|^2 = rho sum k||f_k||^2,  int_{dB_rho}|grad_T f|^2 = sum k(k+1)||f_k||^2,  int_{dB_rho}|f|^2 = rho^2 sum||f_k||^2.
 Hence, since k <= k(k+1)/2 for all integers k >= 0, and by Cauchy-Schwarz,
   (a) int_{B_rho}|grad F|^2 <= (rho/2) int_{dB_rho}|grad_T f|^2,
   (b) int_{B_rho}|grad F|^2 <= ||f||_{L^2(dB_rho)} ||grad_T f||_{L^2(dB_rho)}.

## 3. Proof of (I)

### 3.1 Lemma 1 (competitor for an arbitrary trace)
Let 1/2 <= r <= 1, 0 < eps <= 1/16, g in C^infinity(dB_r;R^2), |g| <= 1, and
   D = int_{dB_r} ( |grad_T g|^2/2 + (1-|g|^2)^2/(4 eps^2) ) dsigma.
Then there is v in H^1(B_r;R^2) with v = g on dB_r and E_eps(v;B_r) <= C [ log(1/eps)(D^{1/2} + eps D) + 1 ].

Proof. *Projections.* For |a| <= 1/2 and |theta| = 1 let t_a(theta) = -a.theta + ((a.theta)^2+1-|a|^2)^{1/2} be the positive root t of |a+t theta| = 1; 1/2 <= t_a <= 3/2, and t_a is smooth in theta with derivative bounded by an absolute constant (the radicand is >= 3/4). For 0 < |z-a|, |z| <= 1, put p_a(z) = a + t_a(theta)theta, theta = (z-a)/|z-a|, so |p_a(z)| = 1, and p_a(z) = z if |z| = 1. Put
   P_a(z) = a + min(1,|z-a|/eps)(p_a(z)-a),   P_a(a) = a     (|z| <= 1).
P_a(z) is continuous in (a,z), and
 (i) |P_a(z)| <= 1 (convexity), and |P_a(z)| = 1 if |z-a| >= eps.
 (ii) The local Lipschitz constant satisfies lip P_a(z) <= C/max(|z-a|,eps). (For |z-a| >= eps: p_a is 0-homogeneous in z-a with bounded angular derivative. For |z-a| <= eps: P_a(z)-a = eps^{-1}|z-a| t_a(theta)theta is 1-homogeneous in z-a, with Lipschitz constant C/eps.)
 (iii) |P_a(z)-z| <= C(1-|z|). (If |z| <= 3/4 the left side is <= 2 <= 8(1-|z|). If |z| > 3/4, let z' = z/|z|; on the segment [z,z'] we have |y-a| >= 1/4 >= eps, so P_a is C-Lipschitz there, and P_a(z') = z'; so |P_a(z)-z| <= |P_a(z)-P_a(z')| + |z'-z| <= C(1-|z|).)
 (iv) int_{|a|<=1/2} max(|z-a|,eps)^{-2} da <= pi + 2 pi log(2/eps) <= C log(1/eps), and |{a : |z-a| < eps}| <= pi eps^2.

*Harmonic extension.* Let w be the harmonic extension of g to B_r. |w| <= 1 (|w|^2 is subharmonic), w is smooth up to dB_r, and by (P5b) int_{B_r}|grad w|^2 <= (4 pi)^{1/2}(2D)^{1/2} <= C D^{1/2}.

*Competitor.* For |omega| = 1 put
   v_a(rho omega) = P_a( w(rho omega/(1-eps)) )                          for 0 <= rho <= (1-eps)r,
   v_a(rho omega) = (1-t)P_a(g(r omega)) + t g(r omega),  t = (rho-(1-eps)r)/(eps r),   for (1-eps)r <= rho <= r.
v_a is Lipschitz and v_a = g on dB_r.
 Inner part. By (ii), at a.e. x, |grad(P_a o w)(x)| <= C|grad w(x)|/max(|w(x)-a|,eps); by (i) the potential vanishes where |w-a| >= eps and is <= 1/(4eps^2) elsewhere. By change of variables, Fubini and (iv),
   int_{|a|<=1/2} E_eps(v_a;B_{(1-eps)r}) da <= C log(1/eps) int_{B_r}|grad w|^2 + (4 eps^2)^{-1} pi eps^2 |B_r| <= C log(1/eps)D^{1/2} + C.
 Layer. Radial derivative: |g-P_a(g)|/(eps r) <= C(1-|g|)/eps by (iii). Tangential derivative: <= 2(|grad_T(P_a o g)|+|grad_T g|)(r omega). Also 1-|v_a| <= C(1-|g|): if |g-a| >= eps then |P_a(g)| = 1 and 1-|v_a| <= |P_a(g)-v_a| <= |P_a(g)-g| <= C(1-|g|); if |g-a| < eps then |g| <= 3/4 and 1-|v_a| <= 1 <= 4(1-|g|). So the potential in the layer is <= (1-|v_a|)^2/eps^2 <= C(1-|g|)^2/eps^2. As int_{dB_r}(1-|g|)^2 <= int_{dB_r}(1-|g|^2)^2 <= 4 eps^2 D, integration over the layer (width eps r) gives
   E_eps(v_a;layer) <= C eps int_{dB_r}|grad_T(P_a o g)|^2 dsigma + C eps D,
 and by (ii), (iv) the integral of this over |a| <= 1/2 is <= C eps log(1/eps) D.
 So the mean over {|a| <= 1/2} of E_eps(v_a;B_r) is <= C[log(1/eps)(D^{1/2}+eps D)+1]; some a does at least as well as the mean. QED

### 3.2 End of the proof of (I)
Let eps_0 = 1/16, 0 < eps <= eps_0, L = log(1/eps) (>= 2), u a minimizer in B_1, E(r) = E_eps(u;B_r). u is smooth in B_1, so E is C^1 on (0,1) and E'(r) = int_{dB_r} e_eps(u) dsigma. Let 7/8 <= r <= 15/16 (<= 1-eps). By (F4), E'(r) <= C eps^{-2}. Apply Lemma 1 to g = u|_{dB_r}: D <= E'(r), hence eps D <= eps E'(r)^{1/2}E'(r)^{1/2} <= C E'(r)^{1/2}. u is a minimizer in B_r (P1), so
   (3.1)   E(r) <= C_1( L E'(r)^{1/2} + 1 ),   7/8 <= r <= 15/16.
If E(7/8) <= 2C_1 we are done. Otherwise E(r) > 2C_1 on [7/8,15/16], so E(r)/2 <= C_1 L E'(r)^{1/2}, i.e. E'/E^2 >= 1/(4C_1^2L^2). Integrating from 7/8 to 15/16: 1/E(7/8) >= 1/(64 C_1^2 L^2). So E(7/8) <= 64 C_1^2 L^2. In both cases E_eps(u;B_{7/8}) <= C L^2.  QED (I)

(end of part 1; part 2 follows)

BLIND PROOF, FINAL REPORT, PART 2 of 3 (BLIND.md, Sections 4-7)

## 4. Proof of (II)

By (P2) we may take R = 1. Write L = log(1/eps), E = E_eps(u;B_1). Let eps_1 <= 1/16 be a small absolute constant (finitely many smallness conditions below). If eps_1 <= eps <= 1/2, both left sides are <= int_{B_1}|grad u|^2 <= 2E <= 2 log(1/eps_1) E/L, and there is nothing to prove. So let 0 < eps <= eps_1; then L >= 2.

### 4.1 Potential energy in B_{3/4}
   (4.1)   int_{B_{3/4}} V_eps(u) <= C E/L.
Cover B_{3/4} by N (absolute number) balls B_{1/8}(y_i), y_i in B_{3/4}. B_{1/4}(y_i) is in B_1, u is a minimizer there (P1), eps <= 1/8. By (F0), int_{B_{1/8}(y_i)}V <= C_0 E/log(1/(4eps)) <= 2C_0 E/L, because eps <= 1/16. Sum over i.

### 4.2 Upper density bound (from (I))
   (4.2)   if B_{2r}(y) is in B_1 and r >= 8 eps, then Theta(y,r) <= C_4 log(r/eps)^2.
u is a minimizer in B_{2r}(y) and eps/(2r) <= 1/16 = eps_0; by (I) and (P2), E_eps(u;B_r(y)) <= E_eps(u;B_{7(2r)/8}(y)) <= C 2r log(2r/eps)^2 <= C r log(r/eps)^2 (r >= 8eps gives log(2r/eps) <= 2 log(r/eps)).

### 4.3 Points with |u| <= 1-s_0 carry potential energy at scale eps
Let kappa = min(1, s_0/(2C_0)) (absolute). If z in B_{7/8}, |u(z)| <= 1-s_0 and |z'-z| <= kappa eps, then by (F4) (the segment lies in B_{1-eps}) |u(z')| <= 1-s_0/2, so zeta(z') >= 1-|u(z')| >= s_0/2 and V_eps(u)(z') >= s_0^2/(16 eps^2). Consequently
   (4.3)   E_eps(u;B_eps(z)) >= c_1 eps, hence by (F1) Theta(z,rho) >= c_1 whenever rho >= eps, B_rho(z) in B_1;
   (4.4)   if z in dB_rho(y), rho >= eps, then int_{dB_rho(y)} V_eps(u) dsigma >= c_2.
((4.4): the part of a sphere of radius rho within distance h <= 2rho of one of its points has area exactly pi h^2; take h = kappa eps.)

### 4.4 Lemma 2 (no isolated small vortex structures; KEY LEMMA)
There are absolute constants K_2 >= 8, c_3 > 0: if u is a minimizer in B_1, eps <= 1/16, |u(y)| <= 1-s_0, r >= K_2 eps and B_{2r}(y) is contained in B_{7/8}, then
   int_{B_r(y)} V_eps(u) dx >= c_3 r (log(r/eps))^{-8}.

Proof. Take y as origin, E(rho) = E_eps(u;B_rho), rho <= r. Call rho in (0,r) *bad* if dB_rho contains a point with |u| <= 1-s_0, *good* otherwise. (rho -> min_{dB_rho}|u| is continuous, so the bad set is relatively closed, measurable.)

Step 1: good radii. Claim: if rho is good and rho >= 162 eps, then
   (4.5)   E(rho) <= (2/3) rho E'(rho).
On dB_rho we have |u| > 1-s_0 >= 9/10. dB_rho is simply connected, so u = |u|e^{i phi} on dB_rho with phi smooth and real valued. Let Phi be the harmonic extension of phi to B_rho and
   v(x) = eta(x)e^{i Phi(x)},  eta(x) = 1 - (1-|u|(rho x/|x|)) (1-(rho-|x|)/eps)_+ .
v is in H^1(B_rho), v = u on dB_rho, eta = 1 for |x| <= rho-eps, 0 < eta <= 1. In the layer rho-eps < |x| < rho (|x| >= rho/2): |grad eta|^2 <= (1-|u|)^2/eps^2 + 4|grad_T|u||^2 and V_eps(v) = (1-eta^2)^2/(4eps^2) <= (1-eta)^2/eps^2 <= (1-|u|)^2/eps^2, everything on the right taken at rho x/|x|. Since (1-|u|)^2 <= zeta^2 = 4eps^2 V_eps(u),
   int (|grad eta|^2/2 + V_eps(v)) <= eps int_{dB_rho}( 2V + 2|grad_T|u||^2 + 4V ) dsigma <= 8 eps E'(rho).
By (P5a), as |u|^2|grad_T phi|^2 <= |grad_T u|^2 and int_{dB_rho}|grad_T u|^2 <= 2E'(rho),
   (1/2)int eta^2|grad Phi|^2 <= (rho/4) int_{dB_rho}|grad_T phi|^2 <= (rho/4)(1-s_0)^{-2} 2E'(rho) <= (50/81) rho E'(rho).
MINIMALITY of u in B_rho gives E(rho) <= E_eps(v;B_rho) <= (50/81 + 8eps/rho) rho E'(rho) <= (2/3) rho E'(rho), because 8/162 = 4/81 = 2/3-50/81. This is (4.5).

Step 2: growth. Let Theta(rho) = E(rho)/rho, C^1 and positive on [eps,r]. By (F1), (log Theta)' >= 0 always. At good rho >= 162eps, (4.5) gives (log Theta)' = E'/E - 1/rho >= 3/(2rho) - 1/rho = 1/(2rho). So for 162 eps <= rho_0 < r, with (4.2) and (4.3), M := log(r/eps),
   (1/2) int_{(rho_0,r), good} drho/rho <= log( Theta(r)/Theta(rho_0) ) <= log( C_4 M^2/c_1 ) <= log(C_6 M^2),   C_6 := max(e, C_4/c_1).

Step 3: choice of rho_0. Put rho_0 = r (C_6M^2)^{-4}. There is an absolute M_0 >= 3 such that e^M >= 162 (C_6 M^2)^4 for M >= M_0; let K_2 = e^{M_0}. For r >= K_2 eps then rho_0 >= 162 eps, and int_{rho_0}^r drho/rho = 4 log(C_6M^2). By Step 2 the good radii contribute at most 2 log(C_6M^2) to this, so the bad radii in (rho_0,r) contribute at least 2 log(C_6M^2) >= 2. Therefore |{bad rho in (rho_0,r)}| >= rho_0 int_{bad} drho/rho >= 2 rho_0.
By (4.4), int_{B_r}V_eps(u) >= int_{bad, (rho_0,r)} ( int_{dB_rho} V dsigma ) drho >= 2 c_2 rho_0 = 2 c_2 C_6^{-4} r M^{-8}.  QED

### 4.5 Energy near the vortex set
Let S = {x in closure(B_{3/4}) : |u(x)| <= 1-s_0} (compact, perhaps empty), A(r) = {x in B_{5/8} : dist(x,S) < r} (dist(x,empty set) = infinity). Claim: with K_3 = 2K_2,
   (4.6)   E_eps(u;A(r)) <= C (log(r/eps))^{10} E/L    for K_3 eps <= r <= 1/16.
Let S_r be a maximal subset of S n closure(B_{11/16}) with mutual distances >= r (finite). If x in A(r), there is z in S, |x-z| < r, so |z| < 11/16; by maximality |z-y| < r for some y in S_r. So A(r) is covered by the balls B_{2r}(y), y in S_r. The balls B_{r/2}(y), y in S_r, are pairwise disjoint and lie in B_{11/16+1/32}, inside B_{3/4}. Lemma 2 with r/2 >= K_2 eps in place of r (B_r(y) is in B_{3/4}) and (4.1) give
   #S_r . c r (log(r/eps))^{-8} <= int_{B_{3/4}}V_eps(u) <= C E/L.
By (4.2) (B_{4r}(y) is in B_{15/16}), E_eps(u;B_{2r}(y)) <= C r (log(2r/eps))^2 <= C r (log(r/eps))^2. Multiply: E_eps(u;A(r)) <= #S_r . C r (log(r/eps))^2 <= C (log(r/eps))^{10}E/L.

### 4.6 The weight lambda, and a pointwise bound for zeta
For t >= 1 let l(t) = (1+log t)/t; l'(t) = -(log t)/t^2 <= 0, l(1) = 1. For x in B_{5/8} put
   d(x) = min(dist(x,S),1/16),   delta(x) = max(1,d(x)/eps),   lambda(x) = l(delta(x)).
lambda is Lipschitz, and
   (4.7)   16 eps <= lambda <= 1,  lambda^{-1} <= delta,  |grad lambda| <= lambda/(eps delta) a.e.
(l(t) >= 1/t and delta <= 1/(16eps); |grad delta| <= 1/eps; (log t)/t^2 <= l(t)/t.)
Claim:
   (4.8)   zeta <= C_5 lambda^2 in B_{5/8}.
Let K_4 >= 8 be absolute with C_4 (log t)^2 <= t^{a_0} for t >= K_4. If d = d(x) >= K_4 eps: B_d(x) lies in B_{11/16}, contains no point of S, so |u| > 1-s_0 in B_d(x); B_{2d}(x) is in B_{3/4}, so Theta(x,d) <= C_4 log(d/eps)^2 <= (d/eps)^{a_0} by (4.2); dist(x,dB_1) >= 3/8 > sqrt(eps). (F3) at x: zeta(x)^2 = 4eps^2V <= 4C_0 (eps/d)^4 (1+C_4 log(d/eps)^2)^2, so zeta(x) <= C (eps/d)^2 (1+log(d/eps))^2 = C lambda(x)^2. If d(x) < K_4 eps: zeta <= 1 <= l(K_4)^{-2} lambda(x)^2.

### 4.7 Main estimate
   (4.9)   int_{B_{5/8}} lambda e_eps(u) dx <= C E/L.
Let r_k = 2^k eps, k_0 the smallest k with 2^k >= K_3, k_1 the largest k with r_k <= 1/16 (so r_{k_1} > 1/32; k_1 > k_0 if eps_1 is small). On A(r_{k_0}): lambda <= 1. On A(r_k)\A(r_{k-1}), k_0 < k <= k_1: d(x) >= r_{k-1}, lambda <= l(2^{k-1}) <= 2(1+k)2^{-k}. On B_{5/8}\A(r_{k_1}): d(x) >= 1/32, lambda <= l(1/(32eps)) <= 32 eps (1+L) (eps_1 <= 1/32). With (4.6), log(r_k/eps) <= k:
   int_{B_{5/8}} lambda e_eps(u) <= C k_0^{10} E/L + sum_{k > k_0} 2(1+k)2^{-k} C k^{10} E/L + 32 eps(1+L)E <= C E/L,
because sum_k (1+k)k^{10}2^{-k} < infinity and eps(1+L)L <= C. This is (4.9).
(Remark: with the trivial lower bound int_{B_r(y)}V >= c eps instead of Lemma 2, k^{10} would be replaced by 2^k k^2 and only scales up to r ~ eps L^C matter; this gives (II) with a loss (log log(1/eps))^4. Lemma 2 removes the loss.)

FIRST INEQUALITY OF (II): by (4.8) and (4.9), int_{B_{1/2}} zeta^{1/2}|grad u|^2 <= C_5^{1/2} int_{B_{5/8}} lambda |grad u|^2 <= 2C_5^{1/2} int_{B_{5/8}} lambda e_eps(u) <= C E/L.

### 4.8 The Jacobian
From the equation, Delta|u|^2 = 2|grad u|^2 + 2u.Delta u, i.e.
   (4.10)   -Delta zeta + 2 eps^{-2}|u|^2 zeta = 2|grad u|^2   in B_1.
Let chi in C_c^infinity(B_{5/8}), 0 <= chi <= 1, chi = 1 on B_{1/2}, |grad chi| <= C. Test (4.10) with zeta lambda^{-1}chi^2 >= 0 (Lipschitz, compact support) and drop the nonnegative zero-order term:
   int |grad zeta|^2 lambda^{-1}chi^2 <= 2 int |grad u|^2 zeta lambda^{-1}chi^2 + int zeta|grad zeta| lambda^{-1}chi ( lambda^{-1}|grad lambda|chi + 2|grad chi| ).
By Young's inequality,
   (1/2)int |grad zeta|^2 lambda^{-1}chi^2 <= 2 int |grad u|^2 zeta lambda^{-1}chi^2 + int zeta^2 lambda^{-1} lambda^{-2}|grad lambda|^2 chi^2 + 4 int zeta^2 lambda^{-1}|grad chi|^2.
 First term: zeta lambda^{-1} <= C_5 lambda by (4.8), so it is <= C int_{B_{5/8}} lambda|grad u|^2 <= C E/L by (4.9).
 Second term: zeta^2 = 4eps^2V, and by (4.7) lambda^{-1}lambda^{-2}|grad lambda|^2 <= delta/(eps^2 delta^2) <= eps^{-2}; so it is <= 4 int_{B_{5/8}}V <= C E/L by (4.1).
 Third term: zeta^2 lambda^{-1} <= 4eps^2 V/(16 eps) <= V, so it is <= C int_{B_{5/8}}V <= C E/L.
So
   (4.11)   int_{B_{1/2}} |grad zeta|^2 lambda^{-1} dx <= C E/L.
Pointwise bound for Ju. With a = grad u^1, b = grad u^2: (u^1 a+u^2 b) x (u^1 b-u^2 a) = |u|^2 a x b, u^1a+u^2b = -grad zeta/2, |u^1b-u^2a| <= |u||grad u|. So |u||Ju| <= |grad zeta||grad u|/2. At points of B_{1/2} with |u| >= 1/2: |Ju| <= |grad zeta||grad u| <= (1/2)lambda^{-1}|grad zeta|^2 + (1/2)lambda|grad u|^2. At points with |u| < 1/2: zeta > 3/4, so lambda >= c by (4.8), and |Ju| <= |grad u|^2/2 <= C lambda|grad u|^2. By (4.11) and (4.9), int_{B_{1/2}}|Ju| dx <= C E/L.   QED (II)

## 5. Proof of (III)

Let u = u_eps, d(x) = dist(x,dG).
(a) |u| <= 1. Let Pi(z) = z/max(1,|z|), a 1-Lipschitz map of R^2. Pi o u is in H^1(G;R^2) with trace Pi o g = g, |grad(Pi o u)| <= |grad u| a.e., and V_eps(Pi o u) = 0 < V_eps(u) where |u| > 1, V_eps(Pi o u) = V_eps(u) elsewhere. So |{|u| > 1}| = 0 by minimality. As in (P1), u is a minimizer (in the sense of the SETTING) in every ball contained in G.
(b) Region d(x) < 4 eps. By (P4), |Ju| <= |grad u|^2/2 <= e_eps(u) <= log(6) e_eps(u)/log(2+d(x)/eps). By (F0') the integral of |Ju| over this region is <= C_G(1+||g||^2).
(c) Region G_eps = {x in G : d(x) >= 4 eps}. By Vitali's covering lemma (radii bounded) there are countably many x_j in G_eps, d_j = d(x_j), with the balls B(x_j,d_j/20) pairwise disjoint and G_eps contained in the union of the balls B(x_j,d_j/4). *Overlap*: if x in B(x_j,d_j/2), then d_j/2 <= d(x) <= 3d_j/2, so 2d(x)/3 <= d_j <= 2d(x), and B(x_j,d_j/20) is contained in B(x,(11/20)d_j), inside B(x,(11/10)d(x)), and has radius >= d(x)/30. These balls are disjoint, so x lies in at most 33^3 of the balls B(x_j,d_j/2).
Apply (II) in B(x_j,R_j), R_j = d_j/2 (contained in G; eps <= d_j/4 = R_j/2):
   int_{B(x_j,d_j/4)}|Ju| dx <= C E_eps(u;B(x_j,d_j/2))/log(d_j/(2eps)).
Put t = d_j/(2eps) >= 2. For x in B(x_j,d_j/2): log(2+d(x)/eps) <= log(2+3t) <= log(4t) <= 3 log t (since log 4 <= 2 log t). So
   int_{B(x_j,d_j/4)}|Ju| dx <= 3C int_{B(x_j,d_j/2)} e_eps(u)/log(2+d(x)/eps) dx.
Sum over j, use the bounded overlap and (F0'):
   int_{G_eps}|Ju| dx <= 3C 33^3 int_G e_eps(u)/log(2+d(x)/eps) dx <= C_G(1+||g||^2).
(b) and (c) give (III).  QED (III)

(The dependence on G enters only through (F0').)

(Sections 6-7 and Appendix A follow in part 3)

BLIND PROOF, FINAL REPORT, PART 3 of 3 (BLIND.md, Sections 6-7 and Appendix A)

## 6. Hostile-referee pass

1. *Where is minimality used?* (i) in (I): comparison in B_r with the competitor of Lemma 1, for every r in [7/8,15/16]; (ii) in Lemma 2, inequality (4.5): comparison in B_rho with eta e^{i Phi}, for good rho; (iii) through (I) in (4.2), hence in (4.5)-(4.9); (iv) in (F0) (given; or Appendix A). For u = tanh(x_1/(eps sqrt2)) (not minimizing) (3.1), (4.2), (F0) all fail, as they must.
2. *Which facts are used?* (I): only (F4). (II): (F0) [only in (4.1)], (F1), (F3), (F4), (I). (F2) is not used in (II) (replaced by the trivial bound (4.3)). (III): (II), (F0').
3. *Constants.* C_0, s_0, a_0 are absolute; kappa, c_1, c_2 depend on C_0, s_0; C_1 is absolute; C_4 depends on C_1; C_6 on C_4, c_1; M_0, K_2 on C_6; c_3 on c_2, C_6; K_4 on C_4, a_0; eps_1 on K_2, K_4. No dependence on the trace, on E, or on eps.
4. *Order of choice, no circularity.* (I) is proved first, independently. Lemma 2 uses (I), (F1), (F4). (4.6) uses Lemma 2, (F0), (I). (4.8) uses (F3), (I).
5. *Scales.* Lemma 2 is applied with r between K_2 eps and 1/32; its lower bound is r (log(r/eps))^{-8} with the log of the RATIO r/eps, not of 1/eps. So the loss in (4.6) is a power of k = log_2(r/eps), and the factor 2^{-k} of lambda beats it. Scales r <= K_3 eps: use (4.6) at the first admissible scale 2^{k_0}eps and lambda <= 1. Scales r >= 1/32: lambda <= C eps L, and the total energy is E.
6. *Balls and domains.* y in S_r has |y| <= 11/16, and r <= 1/16: B_{r/2}(y), B_r(y) are inside B_{3/4}, B_{4r}(y) inside B_{15/16}. In 4.6: B_d(x) in B_{11/16}, B_{2d}(x) in B_{3/4}. (F4) is used in B_{15/16}, inside B_{1-eps}. (F0) is used in balls of radius 1/4 centred in B_{3/4}.
7. *Lifting in Lemma 2.* It exists because S^2 is simply connected and |u| >= 9/10 on dB_rho; no bound on phi is needed (only (P5a), which is scale invariant and does not see the mean of phi).
8. *Linearity in E for tiny E.* Every error term in 4.8 is bounded by int V or by int lambda|grad u|^2, both linear in E.
9. *(III) near dG.* No boundary regularity of u is used. In {d < 4 eps} the trivial bound |Ju| <= e_eps(u) and (F0') suffice, since the weight 1/log(2+d/eps) is bounded below there. For d >= 4 eps only interior balls B(x_j,d_j/2) are used, and log(d_j/(2eps)) >= log 2 is comparable with log(2+d(x)/eps).
10. *Where would a proof with less information lose?* If in 4.5 one only knows int_{B_r(y)}V >= c eps, the result is (II) with the additional factor (log log(1/eps))^4 (remark in 4.7). Lemma 2 is exactly what removes this factor. Lemma 2 is a statement about minimizers: it fails for general solutions with |u| <= 1, e.g. for small isolated vortex rings in a strong background phase gradient (if U is a travelling vortex ring of the Gross-Pitaevskii equation, -ic U_{x_1} + Delta U + U(1-|U|^2) = 0, then U = m e^{icx_1/2} w(m x), m^2 = 1+c^2/4, gives a solution w of -Delta w = w(1-|w|^2)). (This remark is not used.)

Result of two complete readings: no gap found.

## 7. Verdicts

(I)   RECONSTRUCTED. Uses only minimality and (F4).
(II)  RECONSTRUCTED, complete, both inequalities, without any log log loss. Uses minimality, (F1), (F3), (F4) and the given claim (F0). By Appendix A, (F0) itself follows from minimality and (F1)-(F4); so (II) rests only on minimality and the four classical facts.
(III) RECONSTRUCTED, given the claim (F0') (which I did not try to prove completely; it is used exactly twice, in 5(b) and at the end of 5(c)).
No counterexample was found; the statements are consistent with all the tests of Section 1.

## Appendix A (not requested). A proof of (F0) from minimality and (F1)-(F4); so (II) does not depend on the claim (F0)

In this appendix s_0 is the ORIGINAL constant of (F2), (F3) (both are used). (I), (4.2) and (4.10) are used; they were proved without (F0). E = E_eps(u;B_1), L = log(1/eps), R = 1. For eps >= eps_2 (absolute) (F0) is trivial (int V <= E <= log(1/eps_2)E/L), so let eps < eps_2, eps_2 small and absolute.

### A.1 Lemma 3 (competitor controlled by the L^1 norm of the tangential gradient)
Let u be a minimizer in B_1, closure(B_rho(x)) in B_{7/8}, eps <= 1/16, rho >= 4 eps. Then
   (A.1)   E_eps(u;B_rho(x)) <= C log(rho/eps) int_{dB_rho(x)} |grad_T u| dsigma + C eps int_{dB_rho(x)} V_eps(u) dsigma.
(The point: |grad u| ~ 1/dist near a vortex line, so the L^1 norm on a sphere does not see the self-energy of the vortices.)

Proof. By scaling and (P1) it suffices: let 0 < e <= 1/4, g in C^infinity(S^2;R^2), |g| <= 1, |grad_T g| <= C_0/e (by (F4)), N = int_{S^2}|grad_T g|, W = int_{S^2}(1-|g|^2)^2/(4e^2); then some v in H^1(B_1), v = g on S^2, has E_e(v;B_1) <= C( log(1/e)N + e W ). (Here e = eps/rho; scaling back gives (A.1).)
(1) A bounded BV phase. By the coarea formula and Sard there is a regular value t in (1/2,3/4) of |g| with H^1({|g|=t}) <= 4N. Let G_t = {|g|>t} and h = g/|g| on G_t, |grad_T h| <= 2|grad_T g|. Coarea for h : G_t -> S^1 gives int_0^{2pi} H^1({h=e^{i al}}) d al = int_{G_t}|grad_T h| <= 2N; fix al with H^1(Gam) <= N/pi, Gam = {h = e^{i al}}. Let phi : S^2 -> [al,al+2pi] be the argument of h in (al,al+2pi) on G_t\Gam, and phi = al on Gam and on S^2\G_t. phi is bounded and smooth off the closed set Gam u dG_t of finite length, so phi is in SBV(S^2) and |D phi|(S^2) <= int_{G_t}|grad_T h| + 2pi( H^1(Gam)+H^1(dG_t) ) <= C N. Moreover
   (A.2)   |g - e^{i phi}| <= 8(1-|g|)   on S^2
(on G_t the left side is 1-|g|; elsewhere |g| <= 3/4 and it is <= 2).
(2) Smoothing. Phi_s = e^{s^2 Delta}phi, heat semigroup of S^2, 0 < s <= 1. Then al <= Phi_s <= al+2pi and
   (A.3)   |grad Phi_s| + |d_s Phi_s| <= C/s,   int_{S^2}( |grad Phi_s| + |d_s Phi_s| ) <= C N,   int_{S^2}|Phi_s - phi| <= C s N.
(Standard: |grad e^{tau Delta}psi| <= C tau^{-1/2}sup|psi|, |Delta e^{tau Delta}psi| <= C tau^{-1} sup|psi| for tau <= 1; d_s Phi_s = 2s Delta e^{s^2 Delta}phi. L^1 bounds: |grad e^{tau Delta}psi| <= e^{tau Delta}|grad psi| since Ric >= 0; and for |psi| <= 1, |int psi Delta e^{tau Delta}phi| = |int grad(e^{tau Delta}psi).dD phi| <= C tau^{-1/2}|D phi|(S^2). The last bound: integrate d_s Phi_s in s.)
(3) Competitor. For |omega| = 1: v(r omega) = exp(i Phi_{1-r}(omega)) for 1/2 <= r <= 1-e; v = exp(i Psi) in B_{1/2}, Psi the harmonic extension of Phi_{1/2} (put on dB_{1/2}); v(r omega) = (1-theta)exp(i Phi_e(omega)) + theta g(omega), theta = (r-1+e)/e, for 1-e <= r <= 1.
 In B_{1/2}: energy <= C int_{S^2}|grad Phi_{1/2}|^2 <= C N by (P5a), (A.3).
 In 1/2 <= r <= 1-e: energy <= C int_e^{1/2} int_{S^2}( |grad Phi_s|^2 + |d_s Phi_s|^2 ) ds <= C int_e^{1/2} (C/s) N ds <= C log(1/e) N. No potential energy so far.
 In the layer: |v| <= 1 and 1-|v| <= |v - e^{i Phi_e}| <= |g - e^{i Phi_e}|, so the energy is <= C e int_{S^2}( |grad Phi_e|^2 + |grad_T g|^2 ) + C e^{-1} int_{S^2}|g - e^{i Phi_e}|^2. The first integral is <= C e ( (C/e)N + (C_0/e)N ) <= C N. By (A.2) and |Phi_e-phi| <= 2pi, |g-e^{i Phi_e}|^2 <= 128(1-|g|)^2 + 4pi|Phi_e-phi|, so the second is <= C e^{-1}( 4e^2 W + C e N ) <= C(eW+N). QED
(Remark: with Cauchy-Schwarz and (F4), (A.1) gives again E(r) <= C L E'(r)^{1/2}, i.e. (3.1) without the term +1, and so a second proof of (I).)

Averaging (A.1) over radii in (rho,2rho) (Chebyshev: some radius is good for both integrals):
   (A.4)   if B_{2rho}(x) is in B_{7/8}, rho >= 4eps:   E_eps(u;B_rho(x)) <= C log(2rho/eps) rho^{-1} int_{B_{2rho}(x)}|grad u| dy + C (eps/rho) E_eps(u;B_{2rho}(x)).

### A.2 Lemma 4 (places of high vortex density carry an exponentially small part of the energy)
Let rho_1 = eps^{1/2}, S_0 = {x in closure(B_{9/16}) : |u(x)| <= 1-s_0}, and for A >= eta_0
   T_A = {x in S_0 : Theta(x,rho_1) >= A L/2}     (L/2 = log(rho_1/eps)).
T_A is compact, and T_{eta_0} = S_0 by (F2). There are absolute c_6 > 0, C with
   (A.5)   E_eps(u; {y : dist(y,T_A) < rho_1}) <= C 2^{-c_6 A} E     for all A >= eta_0.

Proof. Let first A <= L, T = T_A not empty. Put r_j = 2^j rho_1,
   y_m = E_eps(u;{dist(.,T) < r_m}),  Z_0 = {dist(.,T) < rho_1},  Z_j = {r_{j-1} <= dist(.,T) < r_j} (j >= 1),  e_j = E_eps(u;Z_j);  y_m = e_0+...+e_m.
Let m_* be the largest m with 2^{m+4}rho_1 <= 1/32; m_* >= L/2 if eps_2 is small (1/(2 log 2) > 1/2). All balls below lie in B_{5/8}.
Claim: for 0 <= m <= m_*,
   (A.6)   y_m <= C_7 (L/A)^{1/2} y_{m+4}^{1/2} ( sum_{j<=m+2} 2^{j-m} e_j )^{1/2} + C_7 eps^{1/2} y_{m+4}.
Let rho = r_m and {x_i} a maximal rho-separated subset of T. The balls B_{2rho}(x_i) cover {dist(.,T) < rho}; the balls B_{10rho}(x_i) have bounded overlap and lie in {dist(.,T) < r_{m+4}}. By (A.4) with 2rho,
   E_eps(u;B_{2rho}(x_i)) <= C L rho^{-1} int_{B_{4rho}(x_i)}|grad u| + C eps^{1/2} E_eps(u;B_{4rho}(x_i)).
B_{4rho}(x_i) is covered by Z_0,...,Z_{m+2}. *Volume of Z_j n B_{4rho}(x_i)*: for j >= 1 let {z_l}, l = 1..n, be a maximal r_j-separated subset of T n closure(B_{8rho}(x_i)). If y in Z_j n B_{4rho}(x_i), a nearest point of T to y is in B_{8rho}(x_i), so y is in some B_{2r_j}(z_l); hence the volume is <= C n r_j^3. The balls B_{r_j/2}(z_l) are disjoint, lie in B_{10rho}(x_i), and since r_j/2 >= rho_1, (F1) and the definition of T give E_eps(u;B_{r_j/2}(z_l)) >= (r_j/2)A L/2. So n r_j <= C E_eps(u;B_{10rho}(x_i))/(A L). For j = 0 the same holds (use a 2rho_1-separated set and the balls B_{rho_1}(z_l)). Therefore, by Cauchy-Schwarz,
   int_{Z_j n B_{4rho}(x_i)}|grad u| <= C r_j ( E_eps(u;B_{10rho}(x_i))/(A L) )^{1/2} E_eps(u;Z_j n B_{4rho}(x_i))^{1/2}.
Sum over i (Cauchy-Schwarz, bounded overlap) and over j, use r_j/rho = 2^{j-m} and ( sum_j 2^{j-m}e_j^{1/2} )^2 <= 8 sum_j 2^{j-m}e_j: this is (A.6).
Doubling. Let H be the least integer >= C_8 L/A (C_8 absolute, chosen now). I claim y_{m_1+H+4} >= 2 y_{m_1} whenever m_1 >= 0, m_1+H <= m_*. If not, then for m_1 <= m <= m_1+H: y_{m+4} <= y_{m_1+H+4} < 2y_{m_1} <= 2y_m, and (A.6) gives (2C_7 eps^{1/2} <= 1/2) y_m <= C (L/A) sum_{j<=m+2} 2^{j-m}e_j. Sum over these m; since sum_{m >= j-2} 2^{j-m} = 8,
   (H+1) y_{m_1} <= C (L/A) y_{m_1+H+2} <= 2C (L/A) y_{m_1},
impossible if C_8 = 2C (y_{m_1} > 0 as T is not empty).
Since H+4 <= C L/A (A <= L) and m_* >= L/2, there are at least cA - 1 successive doublings between m = 0 and m_*+4, so y_0 <= 2^{1-cA}E. This is (A.5) for A <= L. By (4.2), Theta(x,rho_1) <= C_4 L^2/4, so T_A is empty for A > C_4 L/2; for L < A <= C_4L/2 use T_A in T_L and decrease c. QED

### A.3 Potential energy near S_0
Monotonicity identity: with T_ij = e_eps(u)delta_ij - u_{x_i}.u_{x_j} one has d_i T_ij = 0; integrating d_i(T_ij x_j) over B_r(x) gives
   (A.7)   (d/dr)Theta(x,r) = r^{-1} int_{dB_r(x)}|d_nu u|^2 + 2 r^{-2} int_{B_r(x)}V_eps(u) >= 2 r^{-2} int_{B_r(x)} V_eps(u).
Let rho_0 = eps^{3/4}, A >= eta_0, x in T_A \ T_{2A}. Then int_{rho_0}^{rho_1} 2r^{-2} (int_{B_r(x)}V) dr <= Theta(x,rho_1) < A L, while int_{rho_0}^{rho_1} dr/r = L/4; so there is r_x in [rho_0,rho_1] with int_{B_{r_x}(x)}V <= 2A r_x. By (F2), E_eps(u;B_{r_x/12}(x)) >= (r_x/12)eta_0 log(r_x/(12 eps)) >= c r_x L. Hence int_{B_{r_x}(x)}V <= C (A/L) E_eps(u;B_{r_x/12}(x)). Vitali: there are x_j in T_A\T_{2A}, with r_j = r_{x_j}, such that the balls B_{r_j/12}(x_j) are disjoint and the balls B_{5r_j/12}(x_j) cover T_A\T_{2A}. As rho_0/2 <= r_j/2, the balls B_{r_j}(x_j) cover {dist(.,T_A\T_{2A}) < rho_0/2}. So, by (A.5),
   int_{dist(.,T_A\T_{2A}) < rho_0/2} V <= C (A/L) sum_j E_eps(u;B_{r_j/12}(x_j)) <= C (A/L) E_eps(u;{dist(.,T_A)<rho_1}) <= C (A/L) 2^{-c_6A} E.
Sum over A = 2^q eta_0, q = 0,1,2,... (these sets cover S_0): int_{dist(.,S_0) < rho_0/2} V_eps(u) <= C E/L.

### A.4 Potential energy far from S_0
Let y in B_{1/2}, dist(y,S_0) >= rho_0/2 =: r. Then |u| > 1-s_0 in B_r(y), Theta(y,r) <= C_4L^2 <= (r/eps)^{a_0} by (4.2) (r/eps = eps^{-1/4}/2, eps_2 small), and (F3) gives zeta <= kap := C (eps/r)^2 L^2 <= C eps^{1/2}L^2 <= 1/2 in B_{r/2}(y). Test (4.10) with zeta chi^2, chi in C_c^infinity(B_{r/2}(y)), chi = 1 on B_{r/4}(y), |grad chi| <= C/r: 2eps^{-2} int |u|^2 zeta^2 chi^2 <= 2 int |grad u|^2 zeta chi^2 + int zeta^2|grad chi|^2. As |u|^2 >= 1/2, int_{B_{r/4}(y)}V <= C( kap + (eps/r)^2 ) E_eps(u;B_{r/2}(y)). Cover with bounded overlap: the potential energy of {y in B_{1/2} : dist(y,S_0) >= rho_0/2} is <= C eps^{1/2}L^2 E <= C E/L.
A.3 and A.4 together: int_{B_{1/2}}V_eps(u) <= C E/L, which is (F0) for R = 1; scaling gives (F0).   QED

### A.5 Referee pass for Appendix A
Minimality is used in (A.1) and through (I) in (4.2). (F0) is not used anywhere in the appendix, nor in the proofs of (I), (4.2), (4.10). The bound (A.5) is a statement about minimizers only: n parallel vortex lines inside a tube of radius eps^{1/2} have E(B_rho) ~ rho(nL+n^2 log(rho/eps^{1/2})), while (A.1) allows only C rho n L; so n >> 1 is impossible in the interior, unless very dense lines near dB_1 pay for it, with exponential decay inwards. The exponents 1/2 and 3/4 in rho_1, rho_0 are not important; one only needs log(rho_1/rho_0), log(rho_0/eps), log(1/rho_1) >= cL.

======================================================================
END OF BLIND.md. The report is complete; nothing is pending on my side. The one input of the chain for (III) that I have not checked is (F0'). I only tested it heuristically (boundary vortex dipoles, rapidly turning boundary phase) and saw no contradiction. If you want a blind attempt at a proof of (F0') as well, send me one line; otherwise I stop here.
