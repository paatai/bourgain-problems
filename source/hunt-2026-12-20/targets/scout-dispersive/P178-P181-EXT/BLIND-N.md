<!-- Blind reconstruction: extension of P181 and P178: the interior estimates in every dimension N >= 2, with all weights and for p > 2; result: reconstructed.
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-f57dac88-5bb4-5f43-959b-797dfda84f72) that saw only the statement, the facts (F1)-(F6) of Bethuel, Orlandi and Smets and one sentence of hint (the agent had reconstructed Theorem C for N = 3 before), not our proof; last part sent 19:15 UTC, 22 December 2026;
3 part(s), joined here without changes by the coordinator. No human has checked this text. -->

VERDICT (second blind task, BLIND-N.md): RECONSTRUCTED for (1), (2) (both parts) and (3), for N = 2, N = 3 and N >= 4; all 0 < eps <= R/2, all energies, all traces. No counterexample found, no part missing.
This is part 1 of 3 of the complete text of BLIND-N.md (Sections 0 to 4). The three parts together are the whole file.

----------------------------------------------------------------
# BLIND-N.md -- independent proof, second task (R^N, N >= 2, with weights)

Started: Tue Dec 22 2026, 18:44 UTC (clock of my machine). Plan saved 18:50, Lemma 3 for all scales 18:55, first full version 18:59, corrected version 19:05, last complete reading 19:13.
Rules kept: repository not opened, no web search, no git, no other agents. Used: my BLIND.md, the facts (F1)-(F6), and textbook facts (list in (H10)).

## 0. Statement (word for word)

SETTING. N >= 2. B_R is a ball of radius R in R^N and B_{R/2} the concentric ball. For eps > 0 and u in H^1(B_R;R^2)
   zeta = 1-|u|^2,   V_eps(u) = zeta^2/(4 eps^2),   e_eps(u) = |grad u|^2/2 + V_eps(u),   E_eps(u;A) = int_A e_eps(u) dx,
and |Ju| = ( sum_{i<j} |u_{x_i} ^ u_{x_j}|^2 )^{1/2} (the 2x2 minors of grad u). "u is a minimizer in B_R" means: u in H^1(B_R;R^2), |u| <= 1, and u minimizes E_eps(.;B_R) among all maps in H^1(B_R;R^2) with the same trace on dB_R.

THEOREM. Let N >= 2, al > 0, p > 2. There is a constant C that depends only on N, al, p such that for all 0 < eps <= R/2 and all minimizers u in B_R, with E = E_eps(u;B_R) and L = log(R/eps):
 (1) int_{B_{R/2}} V_eps(u) dx <= C E/L,
 (2) int_{B_{R/2}} zeta^al |grad u|^2 dx <= C E/L,   and   int_{B_{R/2}} |Ju| dx <= C E/L,
 (3) int_{B_{R/2}} |grad u|^p dx <= C eps^{2-p} E/L.
There is no assumption on E or on the trace. ((1) for N = 3 is your Theorem C.)

FACTS that you may use without proof (Bethuel-Orlandi-Smets, Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) 4 (2005) 319-355; they are stated there for R^N, N >= 2, with constants that depend only on N). Let u solve -Delta u = eps^{-2} u(1-|u|^2) in B_1, |u| <= 1 (no minimality), k = log(1/eps), E = E_eps(u;B_1), Theta(x,r) = r^{2-N} E_eps(u;B_r(x)); C_0, s_0, eta_0, a_0, b_0 > 0 depend only on N.
 (F1) int_{B_{1/2}} V_eps(u) <= C_0 (E/k) log(2 + E/k).
 (F2) for 1 < q < 2: |grad u|_{L^q(B_{1/2})} <= C_q ( E/k + int_{B_1} |grad u| ).
 (F3) monotonicity: Theta(x,.) is nondecreasing and d/dr Theta(x,r) >= 2 r^{1-N} int_{B_r(x)} V_eps(u).
 (F4) clearing-out: if B_r(x) is in B_1, r >= eps, and B_{r/2}(x) contains a point with |u| <= 1-s_0, then Theta(x,r) >= eta_0 log(r/eps).
 (F5) if |u| > 1-s_0 in B_r(x), r >= eps, dist(x,dB_1) > sqrt(eps), Theta(x,r) <= (r/eps)^{a_0}, then in B_{r/2}(x):  V_eps(u) <= C_0 (eps^2/r^4)(1+Theta(x,r))^2  and  e_eps(u) <= C_0 r^{-2} Theta(x,r).
 (F6) |grad u| <= C_0/eps in B_{1-eps}.
(For solutions that are not minimizers (1) and (2) are false: u = tanh(x_1/(eps sqrt 2)).)

HINT (one sentence, for (2) and (3)): if |u(x)| <= 1-s_0 and the potential in B_{2r}(x) is smaller than (log(r/eps))^{-C} r^{N-2}, then the current u ^ grad u is there a harmonic gradient up to a small error, so by minimality the energy in a slightly smaller ball is bounded without the logarithm, against clearing-out; so int_{B_{2r}(x)} V >= (log(r/eps))^{-C} r^{N-2} at every scale r around every point of the set {|u| <= 1-s_0}, and one can sum over dyadic shells around this set.

## 1. Verdicts

          N = 2            N = 3            N >= 4
 (1)      RECONSTRUCTED    RECONSTRUCTED    RECONSTRUCTED
 (2)      RECONSTRUCTED    RECONSTRUCTED    RECONSTRUCTED     (both parts, every al > 0)
 (3)      RECONSTRUCTED    RECONSTRUCTED    RECONSTRUCTED     (every p > 2)
All 0 < eps <= R/2, all energies, all traces. One proof for all N >= 2; (F1)-(F6) are used as given.
Dependence on al and p that the proof gives: C(N) max(1, al^{-2N}) in (2), C(N)^p (1 + (p-2)^{-2N}) in (3); the constant for |Ju| depends only on N.

Plan of the proof.
 (a) Competitor: fill a sphere by projecting the harmonic extension from an averaged centre. The cost is <= C log(1/eps) times (L^p norm of the tangential gradient + energy of a boundary layer of thickness eps), p > 1 close to 1, with no additive constant (Lemma 2).
 (b) Minimality turns this into Theta(x,s) <= C log(s/eps) Theta(x,s')^{1/2} for s < s' <= 2s (times a power of s/(s'-s)). Iterated from the trivial bound Theta <= C (r/eps)^2 it gives Theta <= C log^2, whatever E is (Lemma 3).
 (c) For (1): where the density Theta/k is >= M, |grad u| is large on a fixed fraction of most dyadic balls; away from the dense set these fractions have bounded (weighted) overlap, so the dense set carries at most C E/M (Prop. 6). This removes log(2+...) from (F1).
 (d) The hint with constants: around every point of S = {|u| <= 1-s_0} there is potential at every scale (Lemma 7).
 (e) (1) and (d) bound the number of balls of radius r that cover S, (b) bounds the energy in each of them, (F5) and (b) give the pointwise decay away from S. Sum over dyadic shells (Sections 8, 9).

By-products (R = 1, S = { |x| <= 3/4, |u(x)| <= 1-s_0 }, constants depend only on N):
 (B1) Lemma 3: every minimizer satisfies E_eps(u;B_r(x)) <= C r^{N-2} log^2(2r/eps) if r >= 4 eps and B_{2r}(x) is in B_{1-eps}. So the energy in B_{1/2} is at most C k^2, whatever the trace is.
 (B2) Lemma 7: int_{B_{2r}(x)} V_eps(u) >= c log(r/eps)^{-(2N-3)} r^{N-2} for x in S cap B_{5/8}, A eps <= r <= 1/64.
 (B3) (8.4): the energy of u in { x in B_{9/16} : dist(x,S) < r } is at most C log(2r/eps)^{2N-1} E/k (A eps <= r <= 1/64).
 (B4) Section 9: int_{B_{1/2}} |grad |u||^2 <= C E/k.

## 2. Could the statement be false? (tests made before the proof)

(T1) Rapidly turning phase, energy ~ eps^{-2}. u = (1-eps^2 l^2)^{1/2} exp(i l x_1) is an exact solution. For l = 1/(2 eps): zeta = 1/4, V_eps = 1/(64 eps^2), |grad u|^2 = 3/(16 eps^2), so (1), (2) for zeta^al |grad u|^2, and (3) all fail for it. It is not minimizing: (B1) forces the mean gradient l of an interior ball of size ~ 1 to be <= C k. For l ~ k one has zeta ~ (eps k)^2 and zeta^al is much smaller than 1/k, for every fixed al > 0. No counterexample.
(T2) Many sheets at distance K eps (real periodic solutions, tanh profiles): V ~ E, so (1), (2) fail. In a ball of radius r they have Theta ~ (r/eps)^2/K, against (B1) for r = C(K) eps. Not minimizing.
(T3) Small vortex rings (N = 3) or small spheres S^{N-2} (N >= 4) of radius K eps: potential ~ (K eps)^{N-2}, energy ~ (K eps)^{N-2} log K, so many of them would violate (1), (2). They are excluded by (B2): around a point of S there is potential at every scale up to 1/64. This is the point where N >= 4 could have been different; the loss log^{-(2N-3)} is harmless.
(T4) al -> 0 or p -> 2. One straight vortex: int zeta^al |grad u|^2 ~ min(1/al, k), int |grad u|^p ~ eps^{2-p} min(1/(p-2), k), while E/k ~ 1. So C must tend to infinity as al -> 0 or p -> 2, but it is finite for fixed al, p.
(T5) E very small (S empty): zeta <= C eps^2 k^2 in the interior; all left sides are <= C eps^c E in this case (for (3): eps^{2-p} eps^c E).

## 3. Conventions

C, c > 0 denote constants that depend only on N (and on al, p where this is said); they change from line to line. 0 < s_0 < 1. Fix the exponents
   p_1 = 1 + 1/(4(N-1)),   q_1 = 1 + 1/(2(N-1)),   so 1 < p_1 < q_1 <= 3/2 and q_1 < N/(N-1).

Scaling: u(x_0+Ry) is a minimizer in B_1 for eps/R; both sides of (1), (2) scale like R^{N-2}, both sides of (3) like R^{N-p}. So R = 1, 0 < eps <= 1/2, k = L = log(1/eps). If eps_0 <= eps <= 1/2 with eps_0 = eps_0(N), then the theorem is trivial: V_eps <= e_eps, zeta^al |grad u|^2 <= 2 e_eps, |Ju| <= |grad u|^2/2 <= e_eps, |grad u|^p <= (C_0/eps)^{p-2} 2 e_eps in B_{1/2} by (F6), and E <= log(1/eps_0) E/k. So from now on eps <= eps_0(N) ("eps small").

As in BLIND.md, u solves -Delta u = eps^{-2} u(1-|u|^2) and is smooth in the open ball B_1. mu(A) := E_eps(u;A), Theta(x,r) = r^{2-N} mu(B_r(x)). The facts are used for u and for y -> u(x+sy) with parameter eps/s, if B_s(x) is in B_1 and s >= 2 eps:
 (F1') int_{B_{s/2}(x)} V_eps(u) <= C_0 [ mu(B_s(x))/log(s/eps) ] log( 2 + Theta(x,s)/log(s/eps) ),
 (F2') ( s^{q-N} int_{B_{s/2}(x)} |grad u|^q )^{1/q} <= C_q ( Theta(x,s)/log(s/eps) + s^{1-N} int_{B_s(x)} |grad u| ).

Put j(u) = u ^ grad u = u_1 grad u_2 - u_2 grad u_1 (a 1-form). Then div j(u) = 0, |d j(u)| = 2|Ju|, and
 (3.1) -Delta zeta + 2 eps^{-2} |u|^2 zeta = 2 |grad u|^2;
 (3.2) where u is not 0: |grad u|^2 = |grad |u||^2 + |j(u)|^2/|u|^2,  |Ju| <= |grad |u|| |grad u|,  |grad zeta| = 2|u| |grad |u||.
(For (3.2) write u = f e^{i phi} locally: j = f^2 d phi, du_1^du_2 = f df^d phi.)

## 4. The competitor (N-dimensional, without the additive constant of BLIND.md)

In this section S = S^{N-1} is the unit sphere (from Section 7 on S is the set {|u| <= 1-s_0}). Let g in C^infty(S^{N-1};R^2), |g| <= 1, h its harmonic extension to B_1, gm the mean value of g over S, grad_T the tangential gradient. In this section 1 < p <= 2 is any exponent and C may depend on N and p. (It will be used for p = p_1 and p = q_1 only.)

LEMMA 1. |h| <= 1,  int_{B_1} |grad h|^2 <= C ( int_{S^{N-1}} |grad_T g|^p )^{1/p},  int_{B_1} |h-gm| <= C ( int_{S^{N-1}} |grad_T g|^p )^{1/p}.

Proof. |h| <= 1 is the maximum principle. h - gm is the Poisson integral of g - gm, so int_{B_1} |h-gm| <= (1/N) int_S |g-gm| <= C int_S |grad_T g| (Poincare on S^{N-1}); this is the third claim. For the second let h = sum a_{lm} |x|^l Y_{lm}(x/|x|), Y_{lm} real orthonormal spherical harmonics, -Delta_S Y_{lm} = l(l+N-2) Y_{lm} (for N = 2: cos l phi, sin l phi, normalized). Then int_{B_1} |grad h|^2 = int_S h.d_nu h = sum l |a_{lm}|^2 and
   int_0^1 int_S |grad_S h(tw)|^2 dw dt = sum [ l(l+N-2)/(2l+1) ] |a_{lm}|^2 >= (1/3) sum l |a_{lm}|^2,
where grad_S acts on w. So
 (4.1) int_{B_1} |grad h|^2 <= 3 int_S int_0^1 |grad_S h(tw)|^2 dt dw.
(a) |grad_S h(tw)| <= t |grad h(tw)| <= C/(1-t) (interior gradient estimate, |h| <= 1).
(b) |grad_S h(tw)|^2 = sum_{i<j} |O_ij h(tw)|^2 with O_ij = x_i d_j - x_j d_i. O_ij h is harmonic with boundary values O_ij g, |O_ij g| <= |grad_T g|. The Poisson kernel is P(tw,w') = (1-t^2)/(|S^{N-1}| |tw-w'|^N), and |tw-w'| >= max(1-t, |w-w'|/2); so P(tw,w') <= C (1-t) min( (1-t)^{-N}, |w-w'|^{-N} ). A dyadic decomposition in |w-w'| gives |O_ij h(tw)| <= C m(w), m(w) = sup_{a>0} a^{1-N} int_{S cap B_a(w)} |grad_T g|.
By (a), (b) the inner integral in (4.1) is <= C int_0^infty min(1/t, m(w))^2 dt = 2 C m(w), and int_S m <= C |m|_{L^p(S)} <= C |grad_T g|_{L^p(S)} by the maximal theorem (p > 1). QED

LEMMA 2. Let 0 < eps <= 1/4, k = log(1/eps), and put
   K = ( int_{S^{N-1}} |grad_T g|^p )^{1/p},   P = eps int_{S^{N-1}} ( |grad_T g|^2/2 + V_eps(g) ).
There is a Lipschitz map v from the closed ball B_1 to the closed unit disc with v = g on S^{N-1} and E_eps(v;B_1) <= C k (K + P).

Proof. D_s is the disc of radius s about 0 in R^2. Let a be in D_{1/2}. For a unit vector w in R^2 let tau_a(w) = -a.w + ((a.w)^2 + 1 - |a|^2)^{1/2}, i.e. tau_a(w) > 0 and |a + tau_a(w) w| = 1. Then 1/2 <= tau_a <= 3/2 and the derivative of tau_a along the circle is at most 3/4. Define
   Phi_a(z) = a + min(1, |z-a|/eps) tau_a(w) w,  w = (z-a)/|z-a|;   Phi_a(a) = a.
For z in the closed unit disc:
 (i) |Phi_a(z)| <= 1; |Phi_a(z)| = 1 if |z-a| >= eps; Phi_a(z) = z if |z| = 1.
 (ii) the local Lipschitz constant of Phi_a at z is at most 4/max(|z-a|,eps).
 (iii) |Phi_a(z)-z| <= 17(1-|z|). (For |z| <= 3/4 the left side is <= 2 <= 8(1-|z|). For |z| >= 3/4 the segment from z to z/|z| has distance >= 1/4 >= eps from a, so |Phi_a(z)-z/|z|| <= 16(1-|z|) by (ii), as Phi_a(z/|z|) = z/|z|.)
 (iv) averages over a in D_{1/2}: avg max(|z-a|,eps)^{-2} <= 4 + 8 log(3/(2 eps)) <= C k,  avg eps^{-2} 1_{|z-a|<eps} <= 4.
Put
   v_a(x) = Phi_a( h(x/(1-eps)) ) for |x| <= 1-eps,
   v_a(tw) = (1-s) g(w) + s Phi_a(g(w)), s = (1-t)/eps, for 1-eps <= t <= 1, w in S^{N-1}.
v_a is Lipschitz with values in the closed unit disc, v_a = g on S^{N-1}.
Inner ball: |v_a| = 1 where |h-a| >= eps, hence by (ii)
   E_eps(v_a;B_{1-eps}) <= int_{B_1} [ 8 max(|h-a|,eps)^{-2} |grad h|^2 + (1/4) eps^{-2} 1_{|h-a|<eps} ].
Shell: by (ii), (iii) |grad v_a|^2 <= C |grad_T g|^2 (1 + max(|g-a|,eps)^{-2}) + C eps^{-2}(1-|g|)^2 and 1-|v_a| <= (1-|g|)+|v_a-g| <= 18(1-|g|), so V_eps(v_a) <= C V_eps(g). The shell has thickness eps, so its energy is at most C eps int_S [ |grad_T g|^2 (1 + max(|g-a|,eps)^{-2}) + V_eps(g) ].
Take the average over a in D_{1/2}. By (iv) and Lemma 1 the first term of the inner ball gives <= C k K and the shell gives <= C k P. It remains to show that
   Av := avg_a eps^{-2} | { x in B_1 : |h(x)-a| < eps } | <= C (K + P).
Let c_0 > 0 be small (depending on N, p). If K + P >= c_0, then Av <= 4|B_1| <= C (K+P)/c_0 by (iv). If K + P < c_0, then int_S (1-|g|) <= int_S (1-|g|^2) <= C ( eps^2 int_S V_eps(g) )^{1/2} <= C P^{1/2} and int_S |g-gm| <= C K, so |gm| >= 7/8 if c_0 is small. If |a| <= 1/2 and |h(x)-a| < eps <= 1/4, then |h(x)| < 3/4 and |h(x)-gm| > 1/8. By (iv) and Lemma 1, Av <= 4 |{ x in B_1 : |h(x)-gm| > 1/8 }| <= 32 int_{B_1} |h-gm| <= C K.
Now choose an a for which E_eps(v_a;B_1) is at most the average. QED

CONSEQUENCE. Let u be a minimizer in B_1, let the closed ball B_s(x) be contained in the open ball B_1, s >= 4 eps, 1 < p <= 2. Then
 (4.2) Theta(x,s) <= C log(s/eps) { ( s^{p+1-N} int_{dB_s(x)} |grad u|^p )^{1/p} + eps s^{2-N} int_{dB_s(x)} e_eps(u) }.
Proof. Lemma 2 for g(w) = u(x+sw) and eps/s instead of eps gives v. The map v((.-x)/s) in B_s(x), u outside, is in H^1(B_1) and has the trace of u. So E_eps(u;B_s(x)) <= s^{N-2} E_{eps/s}(v;B_1), and K = ( s^{p+1-N} int_{dB_s(x)} |grad_T u|^p )^{1/p}, P = eps s^{2-N} int_{dB_s(x)} ( |grad_T u|^2/2 + V_eps(u) ). QED
----------------------------------------------------------------
(end of part 1 of 3; part 2 has Sections 5, 6, 7)

VERDICT (second blind task): RECONSTRUCTED for (1), (2), (3) and all N >= 2. This is part 2 of 3 of the complete text of BLIND-N.md (Sections 5, 6, 7); it continues part 1.

----------------------------------------------------------------
## 5. An interior bound that does not depend on the trace

LEMMA 3. Let u be a minimizer in B_1, r >= 4 eps, B_{2r}(x) contained in B_{1-eps}. Then Theta(x,r) <= C log^2(2r/eps).

Proof. r_j = (2-2^{-j}) r, T_j = Theta(x,r_j), j = 0,1,2,...; r_0 = r, r_j < 2r. For s in (r_j,r_{j+1}) we have mu(B_{r_j}(x)) <= mu(B_s(x)) and s <= 2r_j, so T_j <= 2^{N-2} Theta(x,s). Use (4.2) with p = p_1 and take the average over s in (r_j,r_{j+1}), an interval of length 2^{-j-1} r. By Jensen's inequality for t^{1/p}, then Hoelder's inequality (p <= 2),
   T_j <= C log(2r/eps) { ( 2^j r^{p-N} int_{B_{r_{j+1}}(x)} |grad u|^p )^{1/p} + 2^j (eps/r) T_{j+1} } <= C log(2r/eps) 2^j { T_{j+1}^{1/2} + (eps/r) T_{j+1} }.
By (F6) e_eps(u) <= C eps^{-2} in B_{1-eps}, so T_{j+1} <= C (r/eps)^2 and (eps/r) T_{j+1} <= C T_{j+1}^{1/2}. Hence T_j <= Y 2^j T_{j+1}^{1/2} with Y = C log(2r/eps) >= 1. By induction
   T_0 <= Y^{1+1/2+...+2^{-(m-1)}} 2^{sum_{j<m} j 2^{-j}} T_m^{2^{-m}} <= 4 Y^2 ( C (r/eps)^2 )^{2^{-m}}   for every m.
Let m -> infinity. QED

## 6. Proof of (1) in R^N

6.1 Notation. D(x,r) = Theta(x,r)/k, L(x,r) = r^{1-N} int_{B_r(x)} |grad u|, Q = max(D,L). These are continuous in x. D(x,.) is nondecreasing by (F3), L(x,r) <= 4^{N-1} L(x,4r), so Q(x,r) <= 4^{N-1} Q(x,4r).

LEMMA 4. For every Lam >= 1 there are c_1 in (0,1), eps_1 > 0, depending only on N and Lam, such that: if eps <= eps_1, x in B_{9/16}, eps^{1/8} <= r <= 1/16, Q := Q(x,r) > 0, Q(x,4r) <= Lam Q, then
   | { y in B_{2r}(x) : |grad u(y)| >= c_1 Q/r } | >= c_1 r^N.
Proof. B_{4r}(x) is in B_{13/16}.
(a) (F2') with s = 4r and the exponent q_1, log(4r/eps) >= k/2:  ( r^{q_1-N} int_{B_{2r}(x)} |grad u|^{q_1} )^{1/q_1} <= C (D(x,4r)+L(x,4r)) <= C Lam Q.
(b) ( r^{p_1-N} int_{B_{2r}(x)} |grad u|^{p_1} )^{1/p_1} >= c Q. If Q = L(x,r) this is Hoelder's inequality. If Q = D(x,r), average (4.2) with p = p_1 over s in [r,2r]; as Theta(x,r) <= Theta(x,s),
   k Q = Theta(x,r) <= C k ( r^{p_1-N} int_{B_{2r}(x)} |grad u|^{p_1} )^{1/p_1} + C k (eps/r) Theta(x,2r),
and Theta(x,2r) = k D(x,2r) <= k D(x,4r) <= k Lam Q; so the last term is <= C Lam k^2 eps^{7/8} Q <= k Q/2 for eps small.
(c) Let f = r |grad u| and nu the normalized Lebesgue measure on B_{2r}(x). By (a), (b) |f|_{L^{p_1}(nu)} >= c_3 Q, |f|_{L^{q_1}(nu)} <= C_3 Lam Q. With t = c_3/2, int_{f<tQ} f^{p_1} dnu <= (1/2)(c_3 Q)^{p_1}, so (1/2)(c_3 Q)^{p_1} <= int_{f>=tQ} f^{p_1} dnu <= (C_3 Lam Q)^{p_1} nu(f>=tQ)^{1-p_1/q_1}. So nu(f >= tQ) >= c(N,Lam). QED

6.2 Scales. r_i = 4^{-i}, I = integer part of k/(4 log 4), J = integer part of I/2, rho = r_I. Then eps^{1/4} <= rho < 4 eps^{1/4}, r_i >= r_J >= rho^{1/2} >= eps^{1/8} for i <= J, and J-1 >= k/(16 log 4) for eps small. An index i in {2,...,J} is good for x if Q(x,r_{i-1}) <= Lam Q(x,r_i). (r_{i-1} = 4 r_i, r_2 = 1/16.)

LEMMA 5. There is Lam = Lam(N) such that for eps small: if x in B_{9/16} and D(x,rho) >= 1, then at least (J-1)/2 of the J-1 indices i in {2,...,J} are good for x.
Proof. Let b be the number of bad indices. Lam^b 4^{-(N-1)(J-1)} <= prod_{i=2}^J Q(x,r_{i-1})/Q(x,r_i) = Q(x,1/4)/Q(x,r_J) <= C eps^{-2}, because Q(x,r_J) >= D(x,r_J) >= D(x,rho) >= 1 and, by (F6) in B_{13/16}, Q(x,1/4) <= C eps^{-2}. So b log Lam <= (N-1)(J-1) log 4 + 2k + C <= C'(J-1). Take log Lam = 2C'. QED
Lam and c_1 = c_1(N,Lam) are now fixed.

PROPOSITION 6. For eps small and M >= 1 the set F = { x in B_{9/16} : D(x,rho) >= M } satisfies mu(F) <= C E/M.
Proof. Step 1. Let F^i = { x in F : i is good for x }. By Lemma 5 (integrate the number of good indices over F)
 (6.1) sum_{i=2}^J mu(F^i) >= ((J-1)/2) mu(F) >= c k mu(F).
Let {x_ij}_j be a maximal subset of F^i with mutual distances >= r_i, Q_ij = Q(x_ij,r_i). The balls B_{r_i}(x_ij) cover F^i, every point is in at most 5^N of the balls B_{2r_i}(x_ij), j = 1,2,.... By monotonicity Q_ij >= D(x_ij,r_i) >= M, and
 (6.2) sum_j k Q_ij r_i^{N-2} >= sum_j k D(x_ij,r_i) r_i^{N-2} = sum_j mu(B_{r_i}(x_ij)) >= mu(F^i).
By Lemma 3, D(x_ij,r_i) <= C k and L(x_ij,r_i) <= C Theta(x_ij,r_i)^{1/2} <= C k, so Q_ij <= C_4 k.
By Lemma 4 the set G_ij = { y in B_{2r_i}(x_ij) : |grad u(y)| >= c_1 Q_ij/r_i } has measure >= c_1 r_i^N.
Step 2. Let delta_ij = theta (M/Q_ij)^{1/2} r_i with a constant theta in (0,1] that depends only on N, U_ij = { y : dist(y,F) < delta_ij }. Claim: |G_ij \ U_ij| >= c_1 r_i^N/2 if theta is small, and then eps is small. Write delta = delta_ij. First, r_i >= delta >= theta (C_4 k)^{-1/2} eps^{1/8} >= 8 eps^{1/4} >= 2 rho for eps small. Let {z_1,...,z_n} be a maximal subset of F cap B_{3r_i}(x_ij) with mutual distances >= delta. Every y in U_ij cap B_{2r_i}(x_ij) has distance < 2 delta from some z_l, so |U_ij cap B_{2r_i}(x_ij)| <= C n delta^N. The balls B_{delta/2}(z_l) are disjoint, lie in B_{4r_i}(x_ij), and by monotonicity (delta/2 >= rho, z_l in F) mu(B_{delta/2}(z_l)) >= k M (delta/2)^{N-2}. Since i is good for x_ij,
   n k M (delta/2)^{N-2} <= mu(B_{4r_i}(x_ij)) = (4r_i)^{N-2} k D(x_ij,4r_i) <= (4r_i)^{N-2} k Lam Q_ij.
So n delta^N <= C Lam (Q_ij/M) r_i^{N-2} delta^2 = C Lam theta^2 r_i^N, and C Lam theta^2 <= c_1/2 for a suitable theta. This proves the claim, and
 (6.3) mu(G_ij \ U_ij) >= (1/2)(c_1 Q_ij/r_i)^2 c_1 r_i^N/2 = c Q_ij^2 r_i^{N-2}.
Step 3. Let w_ij = (1 + log(Q_ij/M))^2 >= 1. Claim: for all y
 (6.4) sig(y) := sum_{i=2}^J sum_j w_ij^{-1} 1_{G_ij \ U_ij}(y) <= C.
Let y be in G_ij \ U_ij and d = dist(y,F). Then 0 < delta_ij <= d <= |y-x_ij| < 2 r_i. Let i_0 be the largest integer with r_{i_0} > d/2. Then i = i_0 - n, n >= 0, and r_i = 4^n r_{i_0} > 4^n d/2 >= 4^n (theta/2)(M/Q_ij)^{1/2} r_i, i.e. Q_ij/M >= (4^n theta/2)^2. So 1 + log(Q_ij/M) >= max(1, 1 + 2n log 4 - 2 log(2/theta)) >= c(1+n). For each n there are at most 5^N indices j. So sig(y) <= C sum_{n>=0} (1+n)^{-2} <= C.
Step 4. By (6.4), (6.3), and t/(1+log t)^2 >= e/4 for t >= 1, then (6.2), (6.1):
   C E >= int sig dmu >= c sum_{i,j} Q_ij^2 r_i^{N-2}/w_ij >= c M sum_{i,j} Q_ij r_i^{N-2} >= c (M/k) sum_i mu(F^i) >= c M mu(F). QED

6.3 End of the proof of (1). Cover B_{1/2} by balls B_{rho/4}(x_l), x_l in B_{1/2}, such that the balls B_{rho/2}(x_l) have overlap at most C; they lie in B_{9/16}. By (F1') with s = rho/2, log(rho/(2 eps)) >= k/2,
   int_{B_{rho/4}(x_l)} V_eps(u) <= (2 C_0/k) mu(B_{rho/2}(x_l)) log( 2 + 2 Theta(x_l,rho/2)/k ).
For y in B_{rho/2}(x_l) we have B_{rho/2}(x_l) in B_rho(y), so Theta(x_l,rho/2) <= 2^{N-2} k D(y,rho). Hence
   int_{B_{1/2}} V_eps(u) <= (C/k) int_{B_{9/16}} log( 2 + 2^{N-1} D(y,rho) ) dmu(y).
Since log(2 + 2^{N-1} D) <= C + sum_{m>=0} 1_{D >= 2^m}, Proposition 6 with M = 2^m gives that the last integral is <= C E + sum_{m>=0} C 2^{-m} E <= C E. This is (1).

6.4 What has changed with respect to BLIND.md (N = 3), line by line.
 - 3.0: the density N(x,r) = Theta(x,r)/k is called D(x,r) here, because N is the dimension. Theta has the factor r^{2-N}, L the factor r^{1-N}; L(x,r) <= 4^{N-1} L(x,4r) (was 16).
 - Lemma 1: eigenvalues l(l+N-2) instead of l(l+1), constant 3 instead of 2 in (4.1); Poisson kernel and maximal function with N, N-1 instead of 3, 2. New: the bound for int |h-gm|.
 - Lemma 2: the same map v_a; new: no additive constant (last paragraph of the proof). (2.2) becomes (4.2).
 - Lemma 3: becomes Lemma 4; r^3 becomes r^N, exponents p_1, q_1 instead of 5/4, 4/3; the hypothesis N(x,r) >= 1 is no longer needed, because (4.2) has no additive constant.
 - Lemma 4: becomes Lemma 5; 16 becomes 4^{N-1}.
 - Proposition 5: becomes Proposition 6; 125 becomes 5^N, r_i becomes r_i^{N-2} in (5.3), (5.4). In Step 2 n <= C Lam (Q/M)(r_i/delta)^{N-2}, and n delta^N = C Lam theta^2 r_i^N with the same delta = theta (M/Q)^{1/2} r_i for every N. The irregular pairs do not occur any more because of Lemma 3.
 - 3.6: the factor 2 in Theta(x_l,rho/2) <= 2 Theta(y,rho) becomes 2^{N-2}.

## 7. Around a point of S there is potential at every scale

S := { x in the closed ball B_{3/4} : |u(x)| <= 1-s_0 }, a compact set.

LEMMA 7. There are A_1 >= 8 and c > 0, depending only on N, such that for eps small, x in S cap B_{5/8} and A_1 eps <= r <= 1/64
   int_{B_{2r}(x)} V_eps(u) >= c ( log(r/eps) )^{-(2N-3)} r^{N-2}.

Proof. 7.0 Rescaling. U(y) = u(x+ry), gam = eps/r <= 1/A_1, l = log(1/gam) = log(r/eps) >= log 8, zeta = 1-|U|^2, W = int_{B_2} V_gam(U) = r^{2-N} int_{B_{2r}(x)} V_eps(u). We may assume W <= 1. U minimizes E_gam in every ball B_s, s <= 2, with respect to its own boundary values, U is smooth in a neighbourhood of the closed ball B_2, and
 (7.1) int_{B_2} e_gam(U) <= C l^2,   |grad U| <= C/gam in B_2,   int_{B_2} zeta <= C ( int_{B_2} zeta^2 )^{1/2} = C (4 gam^2 W)^{1/2} <= C gam,
by Lemma 3 with radius 2r (B_{4r}(x) is in B_{11/16}) and (F6). On Z := { y in B_2 : |U| <= 1-s_0 } we have V_gam(U) >= s_0^2/(4 gam^2), so |Z| <= C gam^2 W.

7.1 The current is almost a harmonic gradient. Let j = j(U), let G be a smooth function on [0,1] with G(t) = 1/t for t >= (1-s_0)^2, and j' = G(|U|^2) j, om = d j'. Outside Z locally U = |U| e^{i phi}, j' = d phi, om = 0. On Z |om| <= C |grad U|^2 <= C gam^{-2} <= C V_gam(U). So
 (7.2) int_{B_2} |om| <= C W.
There is a smooth 1-form b in B_2 with
 (7.3) d b = om,  |b|_{L^{q_1}(B_2)} <= C int_{B_2} |om| <= C W.
[Take eta in C_c^infty(B_1), int eta = 1, and b(y) = int eta(a) int_0^1 t om(a+t(y-a))(y-a, .) dt da, an average of the Poincare primitives with centre a; d b = om because d om = 0. With z = a+t(y-a) we have |y-z| = (1-t)|y-a|, |y-a| < 3, da = (1-t)^{-N} dz, so |b(y)| <= C int |om(z)| |y-z| int_{1-t >= |y-z|/3} (1-t)^{-N-1} dt dz <= C int_{B_2} |om(z)| |y-z|^{1-N} dz. As (N-1) q_1 < N, Minkowski's inequality gives (7.3).]
j' - b is closed, so j' - b = d phi_0 with phi_0 smooth on B_2, and j = grad phi_0 + f with f = b + (1-G(|U|^2)) j, |1-G(|U|^2)| <= C zeta. Let phi_1 solve Delta phi_1 = -div f in B_2, phi_1 = 0 on dB_2, and H = phi_0 - phi_1. Since div j = 0, Delta phi_0 = -div f and H is harmonic. By the L^q theory of the Dirichlet problem |grad phi_1|_{L^{q_1}(B_2)} <= C |f|_{L^{q_1}(B_2)}. By Hoelder (2q_1/(2-q_1) >= 2, zeta <= 1, (2-q_1)/q_1 >= 1/3) |zeta grad U|_{L^{q_1}} <= C ( int zeta^2 )^{(2-q_1)/(2q_1)} ( int |grad U|^2 )^{1/2} <= C gam^{1/3} l. Since j - grad H = grad phi_1 + f,
 (7.4) |j - grad H|_{L^{q_1}(B_2)} <= C ( W + gam^{1/3} l ).
As int_{B_2} |j| <= C l, the mean value property of grad H gives
 (7.5) |grad H| <= C int_{B_2} |grad H| <= C l   in B_{3/2}.

7.2 Removing the phase. Let w = U e^{-iH} in B_{3/2}. Then |w| = |U|, V_gam(w) = V_gam(U), j(w) = j - |U|^2 grad H = (j - grad H) + zeta grad H. Claim:
 (7.6) |grad w|_{L^{q_1}(B_{3/2})} <= C ( W + gam^{1/6} l ).
On Z: |grad w| <= |grad U| + |grad H| <= C/gam, so int_Z |grad w|^{q_1} <= C gam^{2-q_1}, norm <= C gam^{1/3}. Outside Z by (3.2) |grad w| <= |grad |U|| + C |j(w)| <= C ( |grad zeta| + |j - grad H| + l zeta ). The second and third term are estimated by (7.4), (7.1). For the first let t = gam^{1/2} and test (3.1) (for U, gam) with chi^2 min(zeta,t), chi a cut-off function, chi = 1 on B_{3/2}, supp chi in B_2:
   int_{B_{3/2} cap {zeta<t}} |grad zeta|^2 <= 2t int_{B_2} |grad U|^2 + C t int_{B_2} |grad zeta| <= C gam^{1/2} l^2.
And |{zeta >= t}| <= t^{-2} int zeta^2 <= 4 gam W <= 4 gam, so int_{zeta>=t} |grad zeta|^{q_1} <= (4 gam)^{1-q_1/2} (C l^2)^{q_1/2}. So |grad zeta|_{L^{q_1}(B_{3/2})} <= C ( gam^{1/4} l + gam^{1/6} l ). This proves (7.6).

7.3 Comparison. By (7.1), (7.5) int_{B_{3/2}} e_gam(w) <= C l^2. With this and (7.6) choose s in [5/4,3/2] such that ( int_{dB_s} |grad w|^{q_1} )^{1/q_1} <= C (W + gam^{1/6} l) and int_{dB_s} e_gam(w) <= C l^2. Lemma 2 (p = q_1, scaled to B_s) gives w1 : B_s -> closed unit disc with w1 = w on dB_s and
 (7.7) E_gam(w1;B_s) <= C l ( W + gam^{1/6} l + gam l^2 ) <= X := C ( l W + gam^{1/7} ).
For every f in H^1(B_s;R^2) we have |grad(e^{iH} f)|^2 = |grad f|^2 + 2 grad H . j(f) + |f|^2 |grad H|^2. U = e^{iH} w and e^{iH} w1 have the same boundary values on dB_s, so E_gam(e^{iH} w;B_s) <= E_gam(e^{iH} w1;B_s), i.e.
   E_gam(w;B_s) <= E_gam(w1;B_s) + int_{B_s} grad H . ( j(w1) - j(w) ) + (1/2) int_{B_s} ( |w1|^2 - |w|^2 ) |grad H|^2.
Here | int grad H . j(w1) | <= C l int_{B_s} |grad w1| <= C l X^{1/2};  | int grad H . j(w) | <= C l int_{B_s} ( |j - grad H| + l zeta ) <= C l ( W + gam^{1/3} l + gam l );  |w1|^2 - |w|^2 <= zeta, so the last term is <= C l^2 gam. As W <= 1 <= l, all terms with W are at most C l^{3/2} W^{1/2}, and we get
 (7.8) E_gam(w;B_1) <= C ( l^{3/2} W^{1/2} + gam^{1/15} ).

7.4 Clearing-out at the scale 1/l. In B_{1/l}: |grad U|^2 <= 2 |grad w|^2 + 2 |grad H|^2, so by (7.5), (7.8)
   Theta(x,r/l) = l^{N-2} E_gam(U;B_{1/l}) <= 2 l^{N-2} E_gam(w;B_1) + C l^{N-2} l^{-N} l^2 <= C l^{N-1/2} W^{1/2} + C.
On the other hand x is in S and r/l >= eps (gam l <= 1), so by (F4) Theta(x,r/l) >= eta_0 log(r/(l eps)) = eta_0 (l - log l) >= eta_0 l/2. If A_1 is large, then the last constant C is <= eta_0 l/4, so l^{N-1/2} W^{1/2} >= c l, i.e. W >= c l^{-(2N-3)}. QED
----------------------------------------------------------------
(end of part 2 of 3; part 3 has Sections 8, 9, 10)

VERDICT (second blind task), final report:
 (1) RECONSTRUCTED for N = 2, N = 3, N >= 4.
 (2) RECONSTRUCTED for N = 2, N = 3, N >= 4 (both parts, every al > 0).
 (3) RECONSTRUCTED for N = 2, N = 3, N >= 4 (every p > 2).
(F1)-(F6) are used as given. If you check only a few steps, I suggest these, because the rest hangs on them: Lemma 2 (competitor bound without additive constant), Lemma 3 (Theta <= C log^2 for every minimizer, independent of E), Lemma 7 (potential around S at every scale).
This is part 3 of 3 of the complete text of BLIND-N.md (Sections 8, 9, 10); it continues part 2 and ends the file.

----------------------------------------------------------------
## 8. Pointwise bounds and counting

d(x) := dist(x,S) (= infinity if S is empty).

LEMMA 8. There is A_0 = A_0(N) >= 4 such that for eps small: if x in B_{9/16} and del := min(d(x),1/16) >= A_0 eps, then
 (8.1) zeta(x) <= C (eps/del)^2 log^2(2 del/eps),   |grad u(x)| <= C del^{-1} log(2 del/eps).
Proof. |u| > 1-s_0 in B_del(x), because this ball is in B_{5/8} and does not meet S. By Lemma 3 (B_{2del}(x) is in B_{11/16}) Theta(x,del) <= C log^2(2del/eps), and this is <= (del/eps)^{a_0} if A_0 is large. So (F5) can be used in B_del(x), and at the point x it gives zeta^2 = 4 eps^2 V_eps(u) <= 4 C_0 (eps/del)^4 (1+Theta(x,del))^2 and |grad u|^2 <= 2 C_0 del^{-2} Theta(x,del). QED

Let A = max(2A_0,A_1), r_i = 2^i A eps for i = 0,1,...,m, where m is the largest integer with r_m <= 1/64, lam_i = log(2r_i/eps) = log(2A) + i log 2 <= C(1+i).

 (8.2) int_{B_{11/16}} V_eps(u) <= C E/k.
(Apply (1) in the balls B_{1/4}(y), y in B_{11/16}: int_{B_{1/8}(y)} V_eps(u) <= C E/log(1/(4 eps)) <= C E/k; a bounded number of balls B_{1/8}(y) covers B_{11/16}.)

 (8.3) Let {x_ij}_j be a maximal subset of S cap B_{5/8} with mutual distances >= r_i, n_i its number. Then n_i <= C lam_i^{2N-3} r_i^{2-N} E/k.
(The balls B_{2r_i}(x_ij) are in B_{11/16} and have overlap at most 5^N; add up Lemma 7 with r = r_i and use (8.2).)

 (8.4) mu( { x in B_{9/16} : d(x) < 3 r_i } ) <= C lam_i^{2N-1} E/k   for i = 0,...,m.
(If d(x) < 3r_i <= 3/64, there is y in S cap B_{5/8} with |x-y| < 3r_i, hence x is in some ball B_{4r_i}(x_ij). By Lemma 3 mu(B_{4r_i}(x_ij)) <= C r_i^{N-2} log^2(8r_i/eps) <= C r_i^{N-2} lam_i^2, as B_{8r_i}(x_ij) is in B_{3/4}. Multiply by n_i.)

## 9. Proof of (2) and (3)

B_{1/2} is the union of K_0 = { d < A eps }, Sig_i = { r_i <= d < 2r_i } (i = 0,...,m) and Sig_inf = { d >= 2r_m }, all intersected with B_{1/2}; 2r_m > 1/64. As t^{-1} log(2t) decreases for t >= e/2, Lemma 8 gives
 (9.1) zeta <= C (eps/r_i)^2 lam_i^2, |grad u| <= C lam_i/r_i on Sig_i;   zeta <= C eps^2 k^2, |grad u| <= C k on Sig_inf.
By (8.4) mu(K_0) <= C E/k and mu(Sig_i) <= C lam_i^{2N-1} E/k. Recall eps/r_i = 2^{-i}/A.

(2), first part. Since zeta <= 1,
   int_{B_{1/2}} zeta^al |grad u|^2 <= 2 mu(K_0) + 2 sum_i [C (eps/r_i)^2 lam_i^2]^al mu(Sig_i) + 2 [C eps^2 k^2]^al E
      <= C (E/k) { 1 + sum_{i>=0} C^al 4^{-al i} (1+i)^{2N-1+2al} + k [C eps^2 k^2]^al }.
The sum converges, and k (C eps^2 k^2)^al, eps = e^{-k}, is bounded for fixed al > 0. For al <= 1 the bracket is <= C(N) al^{-2N}; for al >= 1 use zeta^al <= zeta.

(3). By (F6) on K_0 and (9.1)
   int_{B_{1/2}} |grad u|^p <= 2 (C_0/eps)^{p-2} mu(K_0) + 2 sum_i (C lam_i/r_i)^{p-2} mu(Sig_i) + 2 (C k)^{p-2} E
      <= C^p eps^{2-p} (E/k) { 1 + sum_{i>=0} 2^{-(p-2)i} (1+i)^{2N-1+(p-2)} + k (eps k)^{p-2} }.
The bracket is finite for p > 2 and <= C(N) (p-2)^{-2N} for 2 < p <= 3; for p > 3 use |grad u|^p <= (C_0/eps)^{p-3} |grad u|^3.

(2), second part. On K_0: |Ju| <= |grad u|^2/2, so int_{K_0} |Ju| <= mu(K_0) <= C E/k.
On Sig_i: let {y_h} be a maximal subset of Sig_i with mutual distances >= r_i/4. The balls B_{r_i/4}(y_h) cover Sig_i, the balls B_{r_i/2}(y_h) have overlap at most C and lie in { x in B_{9/16} : r_i/2 <= d(x) < 3r_i }. There (8.1) holds with del >= r_i/2 >= A_0 eps, so zeta <= C (eps/r_i)^2 lam_i^2. Test (3.1) with chi^2 zeta, chi = 1 on B_{r_i/4}(y_h), supp chi in B_{r_i/2}(y_h), |grad chi| <= 8/r_i:
   int chi^2 |grad zeta|^2 <= 4 int chi^2 zeta |grad u|^2 + 4 int |grad chi|^2 zeta^2 <= C (eps/r_i)^2 lam_i^2 mu(B_{r_i/2}(y_h)),
because zeta^2 = 4 eps^2 V_eps(u). Sum over h; since |u| > 1-s_0 there, |grad |u|| <= C |grad zeta|, and with (8.4)
   int_{Sig_i} |grad |u||^2 <= C (eps/r_i)^2 lam_i^2 mu({ x in B_{9/16} : d(x) < 3r_i }) <= C (eps/r_i)^2 lam_i^{2N+1} E/k.
By (3.2) and Cauchy-Schwarz int_{Sig_i} |Ju| <= ( int_{Sig_i} |grad |u||^2 )^{1/2} ( int_{Sig_i} |grad u|^2 )^{1/2} <= C (eps/r_i) lam_i^{2N} E/k, and the sum over i is <= C E/k.
On Sig_inf the same argument with balls of radius 1/256 and 1/128 (there d >= 1/128, zeta <= C eps^2 k^2) gives int_{Sig_inf} |grad |u||^2 <= C eps^2 k^2 E and int_{Sig_inf} |Ju| <= C eps k E <= C E/k. QED
(Adding up the bounds for |grad |u||^2 one also gets int_{B_{1/2}} |grad |u||^2 <= C E/k, which is (B4).)

## 10. Reading as a hostile referee

(H1) Where is minimality used? (i) In (4.2), i.e. in Lemma 3 and in case Q = D of Lemma 4(b). (ii) In the comparison of 7.3 (competitor e^{iH} w1). (iii) Indirectly through Lemma 3 in: Q_ij <= C_4 k (Prop. 6), (7.1), the hypothesis Theta <= (del/eps)^{a_0} of (F5) in Lemma 8, and (8.4). For u = tanh(x_1/(eps sqrt 2)) already Lemma 3 fails at r = C eps.

(H2) Order of the constants. p_1, q_1 (N only); Lemmas 1-3; Lam (Lemma 5, does not depend on c_1); c_1 (Lemma 4); theta (Prop. 6); this fixes (1). Then A_1 (Lemma 7), A_0 (Lemma 8), A = max(2A_0,A_1); eps_0(N) last. Nothing depends on u, E, x, r, M. al and p enter only in the two sums of Section 9.

(H3) Scales. Lemma 3 holds for all r >= 4 eps. Lemma 7 holds for all A_1 eps <= r <= 1/64: in its proof all error terms are gam^{c} l^{C} with gam = eps/r, l = log(r/eps); k = log(1/eps) does not occur, so scales r = (large constant) eps are allowed. The scales below A eps are covered by (8.4) with i = 0, the scales above 1/64 by Sig_inf, where the gain is a power of eps.

(H4) Does log(2+...) come back? It occurs only in (F1), used once at the scale rho ~ eps^{1/4} in 6.3, and Prop. 6 makes it integrable. In Sections 7-9 only the total potential (8.2) is used. The logarithms there are lam_i = log(2r_i/eps) ~ i, not log(1/eps) and not log(E/k); they are summed against 4^{-al i}, 2^{-(p-2)i}, 2^{-i}.

(H5) N = 2. r^{N-2} = 1, S^{N-1} = S^1 is connected (Poincare), the maximal theorem and the Poisson kernel are the ones of the circle, q_1 = 3/2 < 2 = N/(N-1). In Prop. 6 the count is n <= C Lam Q_ij/M. Lemma 7 reads W >= c/l. In 7.4 l^{N-2} = 1. No step needs N >= 3.
N >= 4: nothing special; the exponents 2N-3, 2N-1, 2N of the logarithms grow with N, which only changes the constants.

(H6) Energy as large as one likes. E enters linearly: in Prop. 6 through mu(B_1) = E, in Section 9 through (8.4) and through Sig_inf. No bound on E is used; Lemma 3 gives an interior bound that does not see E at all. It is based on (F6), which bounds Theta by C (r/eps)^2, and on the exponent 1/2 in T_j <= Y 2^j T_{j+1}^{1/2}; the factors 2^j come from the shrinking distance r_{j+1}-r_j and are summable in the exponent (sum j 2^{-j} = 2).

(H7) Competitors. In (4.2) and 7.3 the boundary values are smooth because u is smooth inside B_1; the competitor is Lipschitz in B_s and equal to u outside, so it is in H^1(B_1) and has the trace of u. The trace on dB_1 is never touched.

(H8) S empty: then K_0 and all Sig_i are empty, d = infinity, and Section 9 is the estimate on Sig_inf. x in S but W large: nothing to prove in Lemma 7.

(H9) Lemma 2 without the additive constant is essential in 7.3 (there the right side must tend to 0 with W and gam). It uses |g| <= 1, that g has mean value of modulus >= 7/8 if K + P is small, and that the centres a are in D_{1/2}.

(H10) Standard facts used: maximal theorem on S^{N-1}, interior estimates for harmonic functions, Poincare primitives averaged over the centre (Iwaniec-Lutoborski), L^q theory (1 < q < infinity) of Delta phi = div f with zero boundary values in a ball. Facts of Bethuel-Orlandi-Smets used: (F1) once (6.3), (F2) for q = q_1 only (Lemma 4), (F3) in Section 6, (F4) in 7.4, (F5) in Lemma 8, (F6). The independent check of (F2) in the appendix of BLIND.md also works in R^N for q < N/(N-1) (there replace q' > 3 by q' > N and g = 1-3/q' by 1-N/q'), and q_1 is in this range.

(H11) Not claimed: optimal powers. The true constant in (2) should be ~ 1/al and in (3) ~ 1/(p-2) (test T4); al^{-2N} and (p-2)^{-2N} come from the logarithms in Lemmas 3 and 7.

(H12) Numerical plausibility test (N = 2, gradient flow on the square [-1,1]^2, best of three starts, local minimizers only; it proves nothing). 13 traces: (z/|z|)^m with m = 1, 2, 4, 8, 16, 32; exp(i l x_1) with l = 2, 5, 10, 20, 0.5/eps; tanh(x_1/(eps sqrt 2)); cos(8 x_1) + i sin(5 x_2), normalized. eps = 0.08 (127^2 points) and eps = 0.04 (255^2 points).
 - E_eps(u;B_{1/2})/k^2 was at most 1.09 (eps = 0.08) and 0.88 (eps = 0.04), both for m = 1. For m = 8, 16, 32 the energy in B_{1/2} was at most 0.009, while the energy in B_1 was 22 to 37. This fits (B1).
 - The largest values of (k/E_eps(u;B_1)) int_{B_{1/2}} f, all taken at m = 1, were for eps = 0.08 / 0.04: f = V_eps: 0.43 / 0.45; zeta |grad u|^2: 1.04 / 1.08; zeta^{1/2} |grad u|^2: 1.58 / 1.77; |Ju|: 0.85 / 0.89; eps |grad u|^3: 1.25 / 1.42. The slow growth is the one of a single vortex, where E_eps(u;B_1) = pi k + O(1) and the integrals of f have finite limits.
 - The run m = 2 stopped at the iteration limit for both eps, so it is not fully converged.
----------------------------------------------------------------
(end of BLIND-N.md)
