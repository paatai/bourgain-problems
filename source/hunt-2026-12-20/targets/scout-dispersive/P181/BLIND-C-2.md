<!-- Blind reconstruction: P181, Theorem C (potential of a minimizer in a ball).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-f57dac88-5bb4-5f43-959b-797dfda84f72) that saw only the statement and one line of hint, not our proof; last part sent 18:18 UTC, 22 December 2026;
2 part(s), joined here without changes by the coordinator. No human has checked this text. -->

VERDICT: RECONSTRUCTED (full statement, all 0 < eps <= R/2, all energies, absolute constant). This is part 1 of 2 of the complete text of BLIND.md (Sections 0 to 3.3); part 2 has Sections 3.4 to 4 and an appendix. Rules kept: repository not opened, no web search, no git, no other agents. Facts used: (F1), (F2) for the single exponent q = 4/3, (F3), (F6).

=====

# BLIND.md -- independent proof of Theorem C

Started: Tue Dec 22 2026, 17:58 UTC. Plan complete 18:08 UTC, first full version of the proof 18:13 UTC, last referee reading and numerical checks of Lemmas 1, 2 finished 18:16 UTC.

## 0. Statement (word for word)

SETTING. B_R is a ball of radius R in R^3 and B_{R/2} the concentric ball. For 0 < eps and u in H^1(B_R;R^2)
   V_eps(u) = (1-|u|^2)^2/(4 eps^2),   e_eps(u) = |grad u|^2/2 + V_eps(u),   E_eps(u;A) = int_A e_eps(u) dx.

THEOREM C. There is an absolute constant C such that: if 0 < eps <= R/2, u in H^1(B_R;R^2), |u| <= 1, and u minimizes E_eps(.;B_R) among all maps in H^1(B_R;R^2) with the same trace on dB_R, then
   int_{B_{R/2}} V_eps(u) dx <= C E_eps(u;B_R) / log(R/eps).

FACTS that you may use without proof (Bethuel-Orlandi-Smets, Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) 4 (2005) 319-355, in dimension 3). Let u solve -Delta u = eps^{-2} u(1-|u|^2) in B_1, |u| <= 1 (no minimality), k = log(1/eps), E = E_eps(u;B_1), Theta(x,r) = r^{-1} E_eps(u;B_r(x)). There are absolute constants C_0, s_0, eta_0, a_0 > 0 and C_q such that
 (F1) int_{B_{1/2}} V_eps(u) <= C_0 (E/k) log(2 + E/k).
 (F2) for 1 < q < 2: |grad u|_{L^q(B_{1/2})} <= C_q ( E/k + int_{B_1} |grad u| ).
 (F3) monotonicity: d/dr Theta(x,r) >= (2/r^2) int_{B_r(x)} V_eps(u).
 (F4) clearing-out: if B_r(x) is in B_1, r >= eps, and B_{r/2}(x) contains a point with |u| <= 1-s_0, then Theta(x,r) >= eta_0 log(r/eps).
 (F5) if |u| > 1-s_0 in B_r(x), r >= eps, dist(x,dB_1) > sqrt(eps), Theta(x,r) <= (r/eps)^{a_0}, then V_eps(u) <= C_0 (eps^2/r^4)(1+Theta(x,r))^2 in B_{r/2}(x).
 (F6) |grad u| <= C_0/eps in B_{1-eps}.
So Theorem C says that for minimizers the factor log(2+E/k) in (F1) can be removed. (Bethuel, Orlandi and Smets wrote that this is "tempting to believe" for suitable energy ranges.) For solutions that are not minimizers the factor cannot be removed in general.

HINT (one sentence): for a minimizer the density N(x,r) = Theta(x,r)/k is bounded by the scaled L^p norm of grad u near dB_r(x) for every p > 1 (compare with a projection of the harmonic extension), so by (F2) and Hoelder a ball B_r(x) with density N contains energy at least c N^2 r at a distance of order r from the set of all points with density about N at the scale eps^{1/8}; add this up over the order of k dyadic scales r between eps^{1/8} and 1.

## 1. Verdict

RECONSTRUCTED. The full statement is true: all 0 < eps <= R/2, all energies, absolute constant. The proof uses (F1), (F2) for ONE exponent q > 1 (q = 4/3), (F3) and (F6). (F4) and (F5) are not used directly. On the way one gets a stronger statement (Proposition 5): for a minimizer (R = 1) the part of B_{9/16} where the density at scale eps^{1/4} is >= M carries energy at most C E/M.

## 2. Could the statement be false? (heuristic tests made before the proof)

(T1) E/k <= K: then (F1) is already the claim, with constant C_0 log(2+K). Only E/k -> infinity matters.

(T2) Many lines of the same sign. For l parallel lines per unit area at mutual distance d = l^{-1/2}: potential ~ l, energy >= c( l log(d/eps) + l^2 ), because the mean field has |grad u| ~ l. As l^2 >= l k once l >= k, E >= c l k always. No counterexample.

(T3) Cancelling structures. Dipoles of width K eps have potential ~ 1 and energy ~ log K per unit length, so they violate the inequality; but they are not minimizing. A clean example: u = (1 - eps^2 l^2)^{1/2} exp(i l x_1), 0 < l < 1/eps, is an exact solution (-Delta u = l^2 u and eps^{-2}(1-|u|^2) = l^2), V_eps(u) = eps^2 l^4/4, |grad u|^2 = l^2(1 - eps^2 l^2). For l = 1/(2 eps): V_eps = 1/(64 eps^2), e_eps = 7/(64 eps^2), so int_{B_{1/2}} V_eps = E/56. So int V <= C E/k is false for this solution, and (F1) is sharp there. It is not a minimizer: in (2.2) below the left side is ~ l^2 s^2, the right side is <= C(k l s + 1). So every proof must use minimality, and the dangerous situation is "large density without large gradient in L^p, p < 2".

(T4) E/k as large as a power of 1/eps. By (F6) the energy in the interior is at most C eps^{-2}; hence between the scales eps^{1/4} and 1 the density doubles at most O(k) times, i.e. a bounded number of times per scale on average. This is enough for the pigeonhole argument of Lemma 4.

## 3. Proof

Idea. For a minimizer, N(x,r) >= 1 forces |grad u| >= c N(x,r)/r on a fixed fraction of B_{2r}(x), if the scale r is "good". The points with density >= M at the scale rho ~ eps^{1/4} have a neighbourhood of small volume. So every scale r in [eps^{1/8}, 1/16] contributes energy >= c (M/k) mu(F_M), F_M = {N(.,rho) >= M}, and these contributions live in essentially disjoint regions {dist(.,F_M) ~ r}. There are ~ k scales, hence M mu(F_M) <= C E. So log(2 + N(.,rho)) is integrable with respect to the energy measure, and (F1) at the scale rho gives the theorem.

### 3.0 Reductions and notation

C, c > 0 are absolute constants that may change from line to line. Fix p = 5/4, q = 4/3.

Scaling. u(x_0 + R y) minimizes E_{eps/R}(.;B_1) and both sides of the inequality are multiplied by R^{-1}. So let R = 1, 0 < eps <= 1/2, k = log(1/eps) >= log 2. E := E_eps(u;B_1) is finite since u is in H^1 and |u| <= 1. If eps_0 <= eps <= 1/2 with an absolute eps_0, then int V_eps(u) <= E <= log(1/eps_0) E/k. So it suffices to treat eps <= eps_0, where eps_0 is an absolute constant that is fixed at the end ("eps small").

Equation. For phi in C_c^infty(B_1;R^2) the polynomial t -> E_eps(u + t phi;B_1) has a minimum at t = 0, so -Delta u = eps^{-2} u (1-|u|^2) in the sense of distributions; the right-hand side is bounded, hence u is smooth in the open ball B_1. The facts hold for u, and for y -> u(x+sy) with parameter eps/s if B_s(x) is in B_1 and s >= 2 eps. Write mu(A) = E_eps(u;A). In the original variables, for B_s(x) in B_1, s >= 2 eps:

 (F1') int_{B_{s/2}(x)} V_eps(u) <= C_0 [ mu(B_s(x)) / log(s/eps) ] log( 2 + Theta(x,s)/log(s/eps) ),
 (F2') ( s^{q-3} int_{B_{s/2}(x)} |grad u|^q )^{1/q} <= C ( Theta(x,s)/log(s/eps) + s^{-2} int_{B_s(x)} |grad u| ).

Put
   N(x,r) = Theta(x,r)/k = mu(B_r(x))/(k r),   L(x,r) = r^{-2} int_{B_r(x)} |grad u|,   Q(x,r) = max( N(x,r), L(x,r) ).
These are continuous in x; N(x,.) is nondecreasing by (F3); trivially L(x,r) <= 16 L(x,4r); so Q(x,r) <= 16 Q(x,4r).

### 3.1 Harmonic extension

LEMMA 1. Let g in C^infty(S^2;R^2), |g| <= 1, and let h be the harmonic extension of g to B_1. Then |h| <= 1 and
   int_{B_1} |grad h|^2 dx <= C ( int_{S^2} |grad_T g|^p dsigma )^{1/p}.

Proof. |h| <= 1 is the maximum principle for e.h, |e| = 1. Let h = sum a_{lm} |x|^l Y_{lm}(x/|x|) with real orthonormal spherical harmonics. Then int_{B_1} |grad h|^2 = int_{S^2} h.d_nu h = sum l |a_{lm}|^2, and
   int_0^1 int_{S^2} |grad_{S^2} h(tw)|^2 dw dt = sum [ l(l+1)/(2l+1) ] |a_{lm}|^2 >= (1/2) sum l |a_{lm}|^2.
Hence
 (1.1) int_{B_1} |grad h|^2 <= 2 int_{S^2} int_0^1 |grad_{S^2} h(tw)|^2 dt dw    (grad_{S^2} acts on w).
(a) |grad_{S^2} h(tw)| <= t |grad h(tw)| <= C/(1-t), the interior gradient estimate for harmonic functions bounded by 1.
(b) |grad_{S^2} h(tw)|^2 is the sum over i<j of |O_{ij} h(tw)|^2, O_{ij} = x_i d_j - x_j d_i. O_{ij} h is harmonic with boundary values O_{ij} g, and |O_{ij} g| <= |grad_T g|. The Poisson kernel is P(tw,w') = (1-t^2)/(4 pi |tw-w'|^3), and |tw-w'| >= max(1-t, |w-w'|/2), so P(tw,w') <= C (1-t) min( (1-t)^{-3}, |w-w'|^{-3} ). A dyadic decomposition in |w-w'| gives |O_{ij} h(tw)| <= C m(w), where m(w) = sup_{a>0} a^{-2} int_{S^2 cap B_a(w)} |grad_T g| dsigma.
By (a), (b) the inner integral in (1.1) is at most C int_0^infty min(1/t, m(w))^2 dt = 2 C m(w). By Hoelder and the maximal theorem in L^p(S^2), p > 1, int_{S^2} m <= C ||m||_{L^p} <= C ||grad_T g||_{L^p}. QED

### 3.2 The competitor; the only use of minimality

LEMMA 2. Let 0 < eps <= 1/4, k = log(1/eps), g as in Lemma 1. There is a Lipschitz map v from the closed ball B_1 to the closed unit disc with v = g on S^2 and
 (2.1) E_eps(v;B_1) <= C k ( int_{S^2} |grad_T g|^p )^{1/p} + C k eps int_{S^2} ( |grad_T g|^2/2 + V_eps(g) ) dsigma + C.

Proof. Let D_s be the disc of radius s about 0 in R^2, D = D_1, and let a in D_{1/2}. For a unit vector w let tau_a(w) > 0 be the number with |a + tau_a(w) w| = 1, i.e. tau_a(w) = -a.w + ((a.w)^2 + 1 - |a|^2)^{1/2}. It lies in [1/2,3/2], and its derivative along the circle, -(a.w')(1 - a.w/((a.w)^2+1-|a|^2)^{1/2}) with w' orthogonal to w, |w'| = 1, is at most 3/4 in modulus. Define
   Phi_a(z) = a + min(1, |z-a|/eps) tau_a(w) w,  w = (z-a)/|z-a|;   Phi_a(a) = a.
For z in the closed disc D:
 (i) Phi_a(z) is in the closed disc D (it lies on the segment from a to a + tau_a(w)w); |Phi_a(z)| = 1 if |z-a| >= eps; Phi_a(z) = z if |z| = 1.
 (ii) Phi_a is Lipschitz and its local Lipschitz constant at z is at most 4/max(|z-a|,eps).
 (iii) |Phi_a(z)-z| <= 17(1-|z|). Indeed for |z| <= 3/4 the left side is <= 2 <= 8(1-|z|). For |z| >= 3/4 the segment from z to z/|z| has distance >= 1/4 >= eps from a, so by (ii) |Phi_a(z) - z/|z|| = |Phi_a(z) - Phi_a(z/|z|)| <= 16(1-|z|).
 (iv) The averages over a in D_{1/2} satisfy: avg max(|z-a|,eps)^{-2} <= 4 + 8 log(3/(2 eps)) <= C k;  avg eps^{-2} 1_{|z-a|<eps} <= 4.

Let h be the harmonic extension of g and put
   v_a(x) = Phi_a( h(x/(1-eps)) )                               for |x| <= 1-eps,
   v_a(tw) = (1-s) g(w) + s Phi_a(g(w)),  s = (1-t)/eps,        for 1-eps <= t <= 1, w in S^2.
Both definitions agree for |x| = 1-eps, v_a = g on S^2, |v_a| <= 1, v_a is Lipschitz (h is smooth up to S^2).

Inner ball: |v_a| = 1 where |h-a| >= eps, so by (ii) (chain rule a.e. with the local Lipschitz constant)
   E_eps(v_a;B_{1-eps}) <= int_{B_1} [ 8 max(|h-a|,eps)^{-2} |grad h|^2 + (1/4) eps^{-2} 1_{|h-a|<eps} ] dx.
Shell: by (ii), (iii), |grad v_a|^2 <= C |grad_T g(w)|^2 (1 + max(|g(w)-a|,eps)^{-2}) + C eps^{-2} (1-|g(w)|)^2, and 1-|v_a| <= (1-|g|) + |v_a-g| <= 18(1-|g|), so V_eps(v_a) <= C eps^{-2}(1-|g|)^2 <= C V_eps(g). The shell has thickness eps, therefore
   E_eps(v_a;B_1\B_{1-eps}) <= C eps int_{S^2} [ |grad_T g|^2 (1 + max(|g-a|,eps)^{-2}) + V_eps(g) ] dsigma.
Average over a in D_{1/2} with (iv), and use Lemma 1 for int |grad h|^2: the average of E_eps(v_a;B_1) is at most the right side of (2.1). Choose an a for which E_eps(v_a;B_1) is at most the average. QED

CONSEQUENCE. Let u be the minimizer of Theorem C (R = 1), let the closed ball B_s(x) be contained in B_1, s >= 4 eps. Then
 (2.2) Theta(x,s) <= C k ( s^{p-2} int_{dB_s(x)} |grad u|^p dsigma )^{1/p} + C k (eps/s) int_{dB_s(x)} e_eps(u) dsigma + C.
Indeed, apply Lemma 2 to g(w) = u(x+sw) (smooth, |g| <= 1) with eps/s in place of eps (log(s/eps) <= k), and scale back. The map that equals v((.-x)/s) in B_s(x) and u outside is in H^1(B_1) and has the trace of u on dB_1; so E_eps(u;B_s(x)) is not larger than the energy of the inserted map in B_s(x).

### 3.3 The gradient is large on a large set

LEMMA 3. For every Lambda >= 1 there are c_1 = c_1(Lambda) in (0,1) and eps_1 = eps_1(Lambda) > 0 such that: if eps <= eps_1, x in B_{9/16}, eps^{1/8} <= r <= 1/16, N(x,r) >= 1 and Q(x,4r) <= Lambda Q(x,r), then, with Q = Q(x,r),
   | { y in B_{2r}(x) : |grad u(y)| >= c_1 Q/r } | >= c_1 r^3.

Proof. Note that B_{4r}(x) is in B_{13/16}.
(a) Upper bound. (F2') with s = 4r, log(4r/eps) >= k/2, gives
   ( r^{q-3} int_{B_{2r}(x)} |grad u|^q )^{1/q} <= C ( N(x,4r) + L(x,4r) ) <= C Lambda Q.
(b) Lower bound: ( r^{p-3} int_{B_{2r}(x)} |grad u|^p )^{1/p} >= c Q.
If Q = L(x,r) this is Hoelder's inequality on B_r(x). Let Q = N(x,r) >= 1. For r <= s <= 2r we have Theta(x,r) <= Theta(x,s) by (F3). Average (2.2) over s in [r,2r] and use Jensen's inequality for t^{1/p}:
   k Q = Theta(x,r) <= C k ( r^{p-3} int_{B_{2r}(x)} |grad u|^p )^{1/p} + C k (eps/r^2) mu(B_{2r}(x)) + C.
Here mu(B_{2r}(x)) = 2 r k N(x,2r) <= 2 r k N(x,4r) <= 2 r k Lambda Q, so the second term is at most C Lambda k^2 (eps/r) Q <= C Lambda k^2 eps^{7/8} Q <= k Q/4 if eps is small depending on Lambda. The third term is C <= k/4 <= k Q/4 if eps is small. Both are absorbed in the left side, and (b) follows.
(c) Let f = r |grad u| and let nu be the normalized Lebesgue measure on B_{2r}(x). By (a), (b): ||f||_{L^p(nu)} >= c_3 Q, ||f||_{L^q(nu)} <= C_3 Lambda Q. With t = c_3/2 we have int_{f < tQ} f^p dnu <= 2^{-p} c_3^p Q^p <= (1/2) c_3^p Q^p, hence
   (1/2) c_3^p Q^p <= int_{f >= tQ} f^p dnu <= ||f||_{L^q(nu)}^p nu(f >= tQ)^{1-p/q} <= (C_3 Lambda Q)^p nu(f >= tQ)^{1-p/q}.
So nu(f >= tQ) >= c(Lambda) > 0. QED

===== end of part 1 of 2 =====

VERDICT: RECONSTRUCTED (full statement). This is part 2 of 2 of the complete text of BLIND.md (Sections 3.4 to 4 and appendix); it continues part 1. This is my final message.

=====

### 3.4 For every point most scales are good

Let r_i = 4^{-i}, I = the integer part of k/(4 log 4), J = the integer part of I/2, rho = r_I. Then
   eps^{1/4} <= rho < 4 eps^{1/4},   r_i >= r_J >= rho^{1/2} >= eps^{1/8} for i <= J,   J - 1 >= k/(16 log 4) for eps small.
Call i in {2,...,J} good for x if Q(x,4 r_i) <= Lambda Q(x,r_i). (Note 4 r_i = r_{i-1}, r_2 = 1/16.)

LEMMA 4. There are absolute constants Lambda >= 1 and eps_2 > 0 such that: if eps <= eps_2, x in B_{9/16} and N(x,rho) >= 1, then at least (J-1)/2 of the J-1 indices i in {2,...,J} are good for x.

Proof. Let b be the number of bad indices. For a bad i the quotient Q(x,r_{i-1})/Q(x,r_i) is > Lambda, for all other i it is >= 1/16. Hence
   Lambda^b 16^{-(J-1)} <= prod_{i=2}^J Q(x,r_{i-1})/Q(x,r_i) = Q(x,1/4)/Q(x,r_J).
Q(x,r_J) >= N(x,r_J) >= N(x,rho) >= 1 by monotonicity. By (F6), |grad u| <= C_0/eps in B_{13/16}, which contains B_{1/4}(x), so e_eps(u) <= C eps^{-2} there, and Q(x,1/4) <= C eps^{-2}. Therefore b log Lambda <= (J-1) log 16 + 2k + C <= C'(J-1) with an absolute C', since J-1 >= ck. Take log Lambda = 2C'. QED

From now on Lambda is this absolute constant, and c_1 = c_1(Lambda) is the absolute constant of Lemma 3.

### 3.5 Points of high density carry little energy

PROPOSITION 5. There are absolute constants C, eps_0 > 0 such that for eps <= eps_0 and every M >= 1 the set
   F = F_M = { x in B_{9/16} : N(x,rho) >= M }
satisfies mu(F_M) <= C E/M. (F_M is measurable, N(.,rho) is continuous.)

Proof. Step 1 (coverings). For i in {2,...,J} let F^i be the set of x in F for which i is good. By Lemma 4
 (5.1) sum_{i=2}^J mu(F^i) = int_F #{ i : i good for x } dmu(x) >= ((J-1)/2) mu(F) >= c k mu(F).
For each i choose a maximal subset {x_ij}_j of F^i with mutual distances >= r_i (finite; empty if F^i is empty). The balls B_{r_i}(x_ij) cover F^i, and every point y lies in at most 125 of the balls B_{2r_i}(x_ij), j = 1,2,... (the balls B_{r_i/2}(x_ij) are disjoint and those in question lie in B_{5r_i/2}(y)). Put Q_ij = Q(x_ij,r_i). By monotonicity
 (5.2) Q_ij >= N(x_ij,r_i) >= N(x_ij,rho) >= M >= 1,
 (5.3) sum_j k Q_ij r_i >= sum_j k N(x_ij,r_i) r_i = sum_j mu(B_{r_i}(x_ij)) >= mu(F^i).
By Lemma 3 the set G_ij = { y in B_{2r_i}(x_ij) : |grad u(y)| >= c_1 Q_ij/r_i } has measure >= c_1 r_i^3.

Step 2 (remove a neighbourhood of F). Let theta in (0,1] be an absolute constant, fixed below, and
   delta_ij = theta (M/Q_ij)^{1/2} r_i <= r_i.
Call the pair (i,j) regular if delta_ij >= 2 rho, otherwise irregular. For a regular pair let U_ij = { y : dist(y,F) < delta_ij }; for an irregular pair let U_ij be empty.
Claim: |G_ij \ U_ij| >= c_1 r_i^3/2, if theta is small enough.
Only regular pairs have to be considered. Write delta = delta_ij and let {z_1,...,z_n} be a maximal subset of F cap B_{3r_i}(x_ij) with mutual distances >= delta. If y is in U_ij cap B_{2r_i}(x_ij), there is z in F with |y-z| < delta <= r_i, so z is in B_{3r_i}(x_ij) and |y-z_l| < 2 delta for some l. Hence |U_ij cap B_{2r_i}(x_ij)| <= C n delta^3. The balls B_{delta/2}(z_l) are disjoint and lie in B_{4r_i}(x_ij), and since delta/2 >= rho monotonicity gives mu(B_{delta/2}(z_l)) = k N(z_l,delta/2) delta/2 >= k M delta/2. As i is good for x_ij,
   n k M delta/2 <= mu(B_{4r_i}(x_ij)) = 4 r_i k N(x_ij,4r_i) <= 4 r_i k Lambda Q_ij.
So n <= 8 Lambda Q_ij r_i/(M delta) and |U_ij cap B_{2r_i}(x_ij)| <= C Lambda (Q_ij/M) r_i delta^2 = C Lambda theta^2 r_i^3 <= c_1 r_i^3/2 for a suitable absolute theta. This proves the claim. Consequently
 (5.4) mu(G_ij \ U_ij) >= (1/2)(c_1 Q_ij/r_i)^2 (c_1 r_i^3/2) = c Q_ij^2 r_i.

Step 3 (bounded overlap with weights). Let w_ij = (1 + log(Q_ij/M))^2 >= 1. Claim:
 (5.5) S(y) := sum_{i=2}^J sum_j w_ij^{-1} 1_{G_ij \ U_ij}(y) <= C   for all y.
Regular pairs. Let y be in G_ij \ U_ij, (i,j) regular, d = dist(y,F). Then delta_ij <= d <= |y-x_ij| < 2 r_i; in particular d > 0. Let i_0 = i_0(y) be the largest integer i with r_i > d/2. Then i = i_0 - n with an integer n >= 0, and r_i = 4^n r_{i_0} > 4^n d/2 >= 4^n delta_ij/2 = 4^n (theta/2)(M/Q_ij)^{1/2} r_i, that is Q_ij/M >= (theta 4^n/2)^2. So 1 + log(Q_ij/M) >= max(1, 1 + 2n log 4 - 2 log(2/theta)) >= c(1+n), w_ij >= c(1+n)^2. For each n there are at most 125 indices j. So the regular pairs contribute at most C sum_{n>=0} (1+n)^{-2} <= C to S(y).
Irregular pairs. Here theta (M/Q_ij)^{1/2} r_i < 2 rho and r_i >= rho^{1/2}, so Q_ij/M > theta^2/(4 rho) >= c eps^{-1/4}, and w_ij >= (1 + k/4 - C)^2 >= c k^2 for eps small. There are at most 125 J <= C k irregular pairs with y in B_{2r_i}(x_ij). They contribute at most C/k <= C.

Step 4 (sum). All sets G_ij are contained in B_1. By (5.5) and (5.4)
   C E >= int S dmu = sum_{i,j} w_ij^{-1} mu(G_ij \ U_ij) >= c sum_{i,j} Q_ij^2 r_i / w_ij.
Since t/(1+log t)^2 >= e/4 for t >= 1, Q_ij^2/w_ij >= (e/4) M Q_ij. With (5.3) and (5.1)
   C E >= c M sum_{i=2}^J sum_j Q_ij r_i >= c (M/k) sum_{i=2}^J mu(F^i) >= c M mu(F).   QED

### 3.6 End of the proof of Theorem C

Let eps <= eps_0. Cover B_{1/2} by balls B_{rho/4}(x_l), x_l in B_{1/2}, such that no point is in more than C of the balls B_{rho/2}(x_l). These lie in B_{9/16} for eps small. (F1') with s = rho/2, log(rho/(2 eps)) >= k/2, gives
   int_{B_{rho/4}(x_l)} V_eps(u) <= (2 C_0/k) mu(B_{rho/2}(x_l)) log( 2 + 2 Theta(x_l,rho/2)/k ).
For y in B_{rho/2}(x_l) we have B_{rho/2}(x_l) in B_rho(y), so Theta(x_l,rho/2) <= 2 Theta(y,rho) = 2 k N(y,rho). Hence
   int_{B_{1/2}} V_eps(u) <= (C/k) sum_l int_{B_{rho/2}(x_l)} log(2 + 4 N(y,rho)) dmu(y) <= (C/k) int_{B_{9/16}} log(2 + 4 N(y,rho)) dmu(y).
Finally log(2+4N) <= log 6 + sum_{m>=0} 1_{N >= 2^m} for N >= 0 (if 2^n <= N < 2^{n+1} the left side is <= log 6 + (n+1) log 2, the sum is n+1). By Proposition 5 with M = 2^m
   int_{B_{9/16}} log(2 + 4N(y,rho)) dmu(y) <= C E + sum_{m>=0} mu(F_{2^m}) <= C E + sum_{m>=0} C 2^{-m} E <= C E.
Therefore int_{B_{1/2}} V_eps(u) <= C E/k.   QED

## 4. Reading as a hostile referee

(R1) Where is minimality used? Only in (2.2), and (2.2) is used only in Lemma 3(b) in the case Q = N(x,r). The non-minimizing solution in (T3) violates (2.2), as it must.

(R2) Are the constants absolute, is the order of choice correct? p, q are fixed. Lemma 4 fixes Lambda (it depends on C_0 of (F6) only, not on c_1). Then Lemma 3 gives c_1(Lambda), eps_1(Lambda). Then theta is chosen from Lambda and c_1. Then eps_0. Nothing depends on u, E, M.

(R3) Scales between eps and 1. Lemma 3 is used only for eps^{1/8} <= r <= 1/16. The lower bound mu(B_{delta/2}(z)) >= k M delta/2 is used only for delta/2 >= rho; the pairs for which this fails (irregular pairs) have Q_ij/M >= c eps^{-1/4}, and then the gain Q_ij^2/(M Q_ij) beats the number O(k) of all scales. Scales between eps and rho ~ eps^{1/4} enter only through (F1) on balls of radius rho/2; its logarithm is log(2+4N(y,rho)), and this is integrable with respect to mu by Proposition 5.

(R4) Points where the density changes quickly. No bound N(x,r) <= C N(x,rho) is assumed. Two things can happen. Jumps by more than Lambda between neighbouring scales: they occur on at most half of the scales for each x, because the total growth is at most C eps^{-2}. The set of good scales depends on x, therefore the sets F^i and (5.1). Slow growth to values Q_ij much larger than M: then only a neighbourhood of F of relative width theta (M/Q_ij)^{1/2} can be removed; this creates an overlap of about log(Q_ij/M) scales, which is paid by the factor Q_ij/M in the energy.

(R5) The L^1 norm in (F2) can be much larger than N (e.g. a smooth phase with gradient ~ k^{1/2} plus one vortex line). This is why Q = max(N,L) is used. If L dominates, the lower bound (b) needs no minimality, and the energy found is c L^2 r >= c N^2 r. L is not monotone in r, but Q(x,r) <= 16 Q(x,4r) is enough for Lemma 4.

(R6) Boundary data with |g| < 1 or zeros on dB_s(x) (vortices crossing the sphere): treated by the shell of thickness eps; its cost C k (eps/s) int_{dB_s} e_eps is averaged in s and absorbed, using eps/r <= eps^{7/8} and goodness of the scale. The constant term C in (2.2) is absorbed because N >= 1 means Theta >= k.

(R7) All balls are in B_{13/16}, so (F1)-(F3), (F6) are used only in the interior. No regularity of the trace on dB_1 is needed.

(R8) p > 1 is needed in Lemma 1 (maximal theorem), q > p in Lemma 3(c). (F2) is needed only for one q in (1,3/2) and only on balls B_s(x) with Theta(x,s) >= log(s/eps). In this range it can be checked independently, see the appendix.

(R9) What is really used of minimality is (2.2). So Theorem C holds for every solution with |u| <= 1 that satisfies (2.2) on the balls B_s(x), x in B_{9/16}, 4 eps <= s <= 1/8, with C depending on the constant in (2.2). Consistency check of Proposition 5: M lines of equal sign that stay within distance eps^{1/4} of each other on a length ~ 1 would have mu(F_M) ~ k M and a far field of energy ~ k M^2.

## Appendix. Independent check of (F2) in the range that is used

Claim: if u solves the equation in B_1, |u| <= 1, T := E/k >= 1, eps small, 1 <= q < 3/2, then |grad u|_{L^q(B_{1/2})} <= C_q (T + int_{B_1} |grad u|). (In Lemma 3, T = Theta(x,4r)/log(4r/eps) >= N(x,4r) >= N(x,r) >= 1.)
Let j = u x grad u, w = 1-|u|^2; then |u|^2 |grad u|^2 = |j|^2 + |grad w|^2/4, div j = 0, curl j = 2 Ju (Ju = the vector of Jacobians), -Delta w + 2 eps^{-2} |u|^2 w = 2 |grad u|^2.
(A1) Jerrard-Soner (Calc. Var. 14 (2002), Theorem 2.1, applied on two-dimensional slices): |int phi.Ju| <= C T |phi|_infty + C eps^a T |phi|_{C^{0,1}} for phi in C_c^{0,1}(B_1), with an absolute a > 0. For phi in C_c^{0,g}(B_{3/4}), 0 < g < 1, mollify at the scale eps^{a/2} and use int |Ju| <= E = kT for the difference: |int phi.Ju| <= C_g T |phi|_{C^{0,g}}.
(A2) Let psi in C_c^infty(B_{1/2};R^3), |psi|_{L^{q'}} <= 1, q' > 3, Psi = psi * 1/(4 pi |x|), chi a cut-off function, chi = 1 on B_{1/2}, support in B_{3/4}. As psi = curl curl Psi - grad div Psi, int j.psi = int chi curl j . curl Psi + int (grad chi x j).curl Psi + int (grad chi.j) div Psi. Since |grad Psi|_{C^{0,g}(B_1)} <= C with g = 1-3/q', (A1) gives |j|_{L^q(B_{1/2})} <= C (T + int_{B_1} |j|), and |j| <= |grad u|.
(A3) Let t = eps^{1/2}. Test the equation for w with chi^2 min(w,t), chi a cut-off function in B_1, chi = 1 on B_{1/2}: int_{B_{1/2}, w<t} |grad w|^2 <= C t (E + E^{1/2}) <= C eps^{1/2} k T <= C T^2.
(A4) |{w >= t}| <= t^{-2} int w^2 <= 4 eps E, so int_{w>=t} |grad u|^q <= (4 eps E)^{1-q/2} (2E)^{q/2} <= C eps^{1-q/2} k T <= C T^q.
On {w < t} we have |u|^2 >= 1/2 and |grad u| <= 2|j| + |grad w|. (A2)-(A4) give the claim.

===== end of part 2 of 2, end of BLIND.md =====
