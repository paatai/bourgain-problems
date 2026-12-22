<!-- Blind reconstruction: P178, Theorem D and the bound of the Jacobian (statements (I), (II), (III)); result: reconstructed.
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-22f8b056-80b6-54de-9fcf-fe2ebec13804) that saw only the statement, the facts (F0), (F0'), (F1)-(F4) and one sentence of hint, not our proof; last part sent 19:20 UTC, 22 December 2026;
5 part(s), joined here without changes by the coordinator. No human has checked this text. -->

BLIND PROOF, FINAL TEXT, PART 1 of 5 (verdicts, Sections 0-4). Parts 2-5 follow at once.
VERDICTS: (I) RECONSTRUCTED. (II) RECONSTRUCTED. (III) RECONSTRUCTED.
(II) and (III) are first proved with (F0), (F0') as facts (Sections 5-7). As a bonus, Section 9 proves (F0) for minimizers and Section 10 proves (F0'), so that everything follows from (F3), (F4) alone. Sections 9 and 10 are new and were checked only by me; the verdicts "given the facts" do not depend on them.

# BLIND.md — independent proof attempt

Started: Tue Dec 22 2026, 18:05 UTC (`date -u`).

## 0. Statements, word for word

SETTING. B_R is a ball of radius R in R^3 and B_{R/2} the concentric ball. For eps > 0 and u in H^1(B_R;R^2)
   zeta = 1-|u|^2,   V_eps(u) = zeta^2/(4 eps^2),   e_eps(u) = |grad u|^2/2 + V_eps(u),   E_eps(u;A) = int_A e_eps(u) dx,
and |Ju| = ( sum_{i<j} |u_{x_i} ^ u_{x_j}|^2 )^{1/2} (the 2x2 minors of grad u). "u is a minimizer in B_R" means: u in H^1(B_R;R^2), |u| <= 1, and u minimizes E_eps(.;B_R) among all maps in H^1(B_R;R^2) with the same trace on dB_R.

STATEMENTS TO PROVE.
(I) There are absolute constants C, eps_0 > 0: if 0 < eps <= eps_0 and u is a minimizer in B_1, then E_eps(u;B_{7/8}) <= C log(1/eps)^2. (No assumption on the trace or on the energy.)
(II) THEOREM D. There is an absolute constant C: if 0 < eps <= R/2 and u is a minimizer in B_R, then
   int_{B_{R/2}} zeta^{1/2} |grad u|^2 dx <= C E_eps(u;B_R)/log(R/eps),   and   int_{B_{R/2}} |Ju| dx <= C E_eps(u;B_R)/log(R/eps).
(III) Let G be a bounded domain in R^3 with smooth boundary, g in H^{1/2}(dG;S^1), ||g||^2 = int_G |grad w|^2 with w the harmonic extension of g, and u_eps any minimizer of E_eps(.;G) in H^1(G;R^2) with trace g, 0 < eps < 1. Then int_G |Ju_eps| <= C_G (1+||g||^2), with C_G depending only on G.

FACTS that may be used without proof.
 (F0) (for (II) and (III)) If 0 < eps <= R/2 and u is a minimizer in B_R, then int_{B_{R/2}} V_eps(u) <= C_0 E_eps(u;B_R)/log(R/eps).
 (F0') (only for (III)) In the setting of (III): int_G e_eps(u_eps)/log(2+dist(x,dG)/eps) dx <= C_G(1+||g||^2).
 For solutions of -Delta u = eps^{-2}u(1-|u|^2) in B_1, |u| <= 1 (Bethuel-Orlandi-Smets, Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) 4 (2005) 319-355), with Theta(x,r) = r^{-1}E_eps(u;B_r(x)) and absolute constants C_0, s_0, eta_0, a_0 > 0:
 (F1) Theta(x,r) is nondecreasing in r.
 (F2) clearing-out: if B_r(x) is in B_1, r >= eps, and B_{r/2}(x) contains a point with |u| <= 1-s_0, then Theta(x,r) >= eta_0 log(r/eps).
 (F3) if |u| > 1-s_0 in B_r(x), r >= eps, dist(x,dB_1) > sqrt(eps), Theta(x,r) <= (r/eps)^{a_0}, then V_eps(u) <= C_0 (eps^2/r^4)(1+Theta(x,r))^2 in B_{r/2}(x).
 (F4) |grad u| <= C_0/eps in B_{1-eps}.
(Remark: (F0) and (F0') are claims that others check at the moment; take them as given. For solutions that are not minimizers (I) and (II) are false: u = tanh(x_1/(eps sqrt 2)).)

HINT (one sentence, for (II)): the set {|u| <= 1-s} is not isolated at any scale, because on a sphere that does not meet it u has a single-valued phase and comparison with its harmonic extension bounds the energy inside the ball without a logarithm, so that too many such spheres would make Theta(x,.) grow like a power of the radius, against (I) at that scale; so int_{B_{2r}(x)} V >= c (r/eps)^delta eps around each of its points x, and one can sum over dyadic shells around the set.

(TASK: as in your message.)

---
## 1. Verdicts (final, 22 Dec 2026, 19:20 UTC)

(I)   RECONSTRUCTED. Section 4. Uses (F4) only.
(II)  RECONSTRUCTED. Sections 5 and 6. With (F0) as a fact it uses (F0), (F1), (F3), (F4). Section 9 proves (F0) for minimizers from (F1), (F3), (F4), so (F0) is in fact not needed. (Section 8: a short proof without (F0) that loses one factor log log(1/eps).)
(III) RECONSTRUCTED. Section 7 derives it from (II) and (F0') as a fact. Section 10 proves (F0') from (F0), (F4) and minimality, so (F0') is in fact not needed either.
So all three statements follow from the facts (F3), (F4) alone ((F1) is proved in Section 3, (F2) is not used).
No counterexample; the checks are in Section 2. The hint is correct and gives more than it says: int_{B_{2r}(x)} V_eps(u) >= c r / log(2+r/eps)^{10/3} for x in {|u| <= 1-s}, |x| < 3/4, K_1 eps <= r <= 1/16.
Independent parts: Sections 3-7 (with (F0), (F0') as facts) do not depend on Sections 8-10. An error in Section 9 or 10 would not touch the verdicts "given the facts".

## 2. Could the statements be false? (checks made before the proof)

L = log(1/eps), R = 1.

(a) Rapidly turning phase. u_k = (1-k^2 eps^2)^{1/2} e^{i k x_1} is an exact solution for every k < 1/eps. E ~ k^2, V ~ eps^2 k^4,
zeta^{1/2}|grad u|^2 ~ eps k^3. For k ~ 1/(2 eps) both (I) and (II) fail for this SOLUTION. It is not a minimizer when k >> L: Lemma 1 below gives
a competitor with the same trace and energy <= C k L (vortices near the sphere absorb the turning), and k L << k^2. For k <= C L one has
eps k^3 << k^2/L. So this family forces that minimality is used, and it does not contradict the statements.

(b) n parallel vortex lines of equal sign at mutual distance K eps, in a bundle of radius r_0 ~ n^{1/2} K eps. Outside the bundle the phase turns
n times, so Theta(x,r) >= c n^2 log(r/r_0) for r > r_0, while (I) at scale r gives Theta(x,r) <= C log(r/eps)^2; with r = 2 r_0 this gives n <= n_0(K).
So a dense bundle of a minimizer has a bounded number of lines and each quantity in (II) is ~ (length), against E >= c (length) L. No contradiction.

(c) Small vortex rings of radius a. A ring that is alone in B_r(x), r >> a, is excluded for minimizers with r/a >= C log(r/eps)^{C}: all spheres of radius
between 2a and r miss {|u|<=1-s} (Lemma 2, Lemma 3). A cloud of rings must be dense at every scale, and then int V is large too, which is what (II) needs.

(d) One straight line: zeta^{1/2} ~ eps/r at distance r, int (eps/r) r^{-2} r dr converges at infinity; |Ju| has integral pi per unit length; E ~ pi L per unit
length. (II) holds and is sharp. The exponent 1/2 of zeta is not critical: any power zeta^p, p > 0, works in the proof below, p = 0 does not.

(e) u = tanh(x_1/(eps sqrt 2)): solution, not a minimizer, (I), (II) false. In the proof below minimality enters in (I), in Lemma 2, in Lemma 6 and in Section 10 only.

## 3. Conventions

C >= 1 and c in (0,1) are absolute constants that may change from line to line; numbered constants are fixed. C_0, s_0, eta_0, a_0 are those of the FACTS
(w.l.o.g. C_0 >= 1, s_0 < 1). L = log(1/eps). mu(A) = int_A V_eps(u) dx.
- A minimizer in B_R satisfies -Delta u = eps^{-2} u(1-|u|^2) weakly, |u| <= 1, hence is C^infinity inside B_R. If B_r(x) c B_R, u is a minimizer in B_r(x)
  (glue a competitor in B_r(x) with u outside). Competitors w in H^1 need not satisfy |w| <= 1.
- Scaling. If u is a minimizer in B_R (centre 0), y -> u(Ry) is a minimizer in B_1 with parameter eps/R. E_eps, int zeta^{1/2}|grad u|^2, int |Ju|, int V all scale with
  the same factor R, and R/eps is invariant. So R = 1 in (II).
- |Ju| = |grad u^1 x grad u^2| <= |grad u|^2/2 <= e_eps(u).
- E(t) = E_eps(u;B_t(x)) is C^1 in t inside the ball where u is smooth, and E'(t) = int_{dB_t(x)} e_eps(u) dsigma.
- Theta(x,r) = r^{-1}E_eps(u;B_r(x)). The tensor T_ij = e_eps(u) delta_ij - d_iu.d_ju is divergence free (by the equation), so for every Lipschitz vector field Y on B_r(x) inside the domain
 (St)  int_{B_r(x)} ( e_eps(u) div Y - sum_{ij} d_iu.d_ju d_iY_j ) dy = int_{dB_r(x)} ( e_eps(u) Y.nu - d_nu u.(Y.grad u) ) dsigma.
  Y(y) = y-x gives E(r) + 2 mu(B_r(x)) = r E'(r) - r int_{dB_r(x)} |d_nu u|^2 dsigma, that is the monotonicity formula ((F1) with its remainder)
 (Mo)  Theta'(x,r) = 2 r^{-2} mu(B_r(x)) + r^{-1} int_{dB_r(x)} |d_nu u|^2 dsigma.      (' = d/dr)

## 4. Proof of (I)

LEMMA 1 (extension). Let 0 < eps <= 1/2, v in C^infinity(S^2;R^2), |v| <= 1, A = int_{S^2} ( |grad_T v|^2/2 + (1-|v|^2)^2/(4 eps^2) ) dsigma. There is w in H^1(B_1;R^2)
with w = v on S^2 and   E_eps(w;B_1) <= C log(1/eps) (A^{1/2} + eps A) + C.

Proof. Step 1. Let h be the harmonic extension of v; |h| <= 1 since |h|^2 is subharmonic. If v = sum_l v_l is the expansion in spherical harmonics of degree l,
int_{B_1}|grad h|^2 = sum l ||v_l||^2 and int_{S^2}|grad_T v|^2 = sum l(l+1)||v_l||^2, so by Cauchy-Schwarz
   int_{B_1}|grad h|^2 <= ||v||_{L^2(S^2)} ||grad_T v||_{L^2(S^2)} <= (4 pi)^{1/2} (2A)^{1/2} <= 6 A^{1/2}.
Step 2. Let D be the closed unit disc. For |a| <= 1/4 and y in D, y != a, let e = (y-a)/|y-a|, t_a(e) = -a.e + ((a.e)^2+1-|a|^2)^{1/2} in [3/4,5/4], Pi_a(y) = a + t_a(e) e. This is the
point where the ray from a through y meets S^1. So |Pi_a| = 1, Pi_a(y) = y for |y| = 1, and the pointwise Lipschitz constant satisfies lip Pi_a(y) <= C/|y-a|. Put
   f_a(y) = min(1, |y-a|/eps) Pi_a(y),  f_a(a) = 0.
f_a : D -> D is Lipschitz, f_a(y) = y for |y| = 1 (there |y-a| >= 3/4 > eps), |f_a(y)| = 1 if |y-a| >= eps, and lip f_a(y) <= C/max(|y-a|,eps). Hence for every y in D
 (4.1)  int_{|a|<=1/4} (lip f_a(y))^2 da <= C log(1/eps),     int_{|a|<=1/4} (1-|f_a(y)|^2)^2 da <= pi eps^2,
 (4.2)  |f_a(y)-y| <= C(1-|y|^2)   for all |a| <= 1/4.
(4.2): if |y| <= 1/2 the left side is <= 2 and 1-|y|^2 >= 3/4. If |y| >= 1/2, the segment from y to y/|y| stays in {|y'|>=1/2}, where |y'-a| >= 1/4 and lip f_a <= C;
so |f_a(y)-y| <= |f_a(y)-f_a(y/|y|)| + |y/|y|-y| <= C(1-|y|).
Let w_a = f_a o h, a Lipschitz map with |grad w_a| <= C lip f_a(h) |grad h| a.e. By (4.1), Fubini and Step 1
   int_{|a|<=1/4} E_eps(w_a;B_1) da <= C log(1/eps) A^{1/2} + C,    int_{|a|<=1/4} int_{S^2} |grad_T(f_a o v)|^2 dsigma da <= C log(1/eps) A.
By Chebyshev there is one a with   E_eps(w_a;B_1) <= C log(1/eps)A^{1/2} + C  and  int_{S^2}|grad_T(f_a o v)|^2 <= C log(1/eps) A.  Fix it.
Step 3 (the trace of w_a is f_a o v, not v). Put w(x) = w_a(x/(1-eps)) for |x| <= 1-eps, and for x = t omega, omega in S^2, 1-eps <= t <= 1,
   w(t omega) = f_a(v(omega)) + ((t-1+eps)/eps) ( v(omega)-f_a(v(omega)) ).
w is Lipschitz, |w| <= 1, w = v on S^2. The energy in B_{1-eps} is <= E_eps(w_a;B_1). In the shell |d_t w| = |v-f_a(v)|/eps, |grad_T w| <= 2(|grad_T v|+|grad_T (f_a o v)|), and
1-|w|^2 <= 2(1-|w|) <= 2(1-|v|+|v-f_a(v)|) <= C(1-|v|^2) by (4.2). So the shell has energy
   <= C eps int_{S^2} ( eps^{-2}(1-|v|^2)^2 + |grad_T v|^2 + |grad_T(f_a o v)|^2 ) dsigma <= C eps log(1/eps) A.   QED

PROOF OF (I), with eps_0 = 1/16. Let u be a minimizer in B_1, 0 < eps <= 1/16, E(r) = E_eps(u;B_r), 7/8 <= r <= 15/16. Since B_{15/16} c B_{1-eps}, (F4) gives e_eps(u) <= C/eps^2 there, so
E'(r) <= C eps^{-2}. Apply Lemma 1 to v(omega) = u(r omega) with parameter eps/r <= 1/14. Both terms of A are scale invariant on spheres, so A <= E'(r) (A contains only the
tangential part of the gradient). The rescaled w is a competitor for u in B_r, so
   E(r) <= r E_{eps/r}(w;B_1) <= C L ( E'(r)^{1/2} + eps E'(r) ) + C <= C_1 ( L E'(r)^{1/2} + 1 ),
because eps E'(r) = (eps E'(r)^{1/2}) E'(r)^{1/2} <= C E'(r)^{1/2}. If E(7/8) <= 2C_1 we are done. If not, then E(r) >= E(7/8) > 2C_1, so E(r)/2 <= E(r)-C_1 <= C_1 L E'(r)^{1/2} and
   (-1/E)'(r) = E'(r)/E(r)^2 >= 1/(4 C_1^2 L^2)    on (7/8,15/16).
Integrating, 1/E(7/8) >= (1/16)/(4C_1^2L^2), that is E_eps(u;B_{7/8}) <= 64 C_1^2 L^2.   QED (I)

COROLLARY (all scales). Let u be a minimizer in B_1, 0 < eps <= 1/16, x in B_{3/4}, eps <= r <= 1/8. Then
 (4.3)   Theta(x,r) <= C_2 ( log(2+r/eps) )^2.
Proof. Let rho = 8r/7 <= 1/7, so B_rho(x) c B_1. If eps/rho <= 1/16, (I) for the minimizer y -> u(x+rho y) with parameter eps/rho gives
rho^{-1}E_eps(u;B_r(x)) <= C log(rho/eps)^2, which is (4.3). If eps/rho > 1/16 then r <= 14 eps, B_r(x) c B_{7/8} c B_{1-eps}, and (F4) gives Theta(x,r) <= C r^2/eps^2 <= C.   QED
(END OF PART 1)

BLIND PROOF, FINAL TEXT, PART 2 of 5 (Sections 5-8: the core of (II), proof of (III) from (II) and (F0')).

## 5. The set S = {|u| <= 1-s} is not isolated at any scale

In this section u is a minimizer in B_1 and 0 < eps <= 1/16. s := min(s_0,1/10), S := { x in B_{7/8} : |u(x)| <= 1-s }, S^eps := {x : dist(x,S) < eps},
mu(A) := int_A V_eps(u) dx,  mu_*(A) := mu(A n S^eps) <= mu(A).

(5.1) If y in S then mu_*(B_eps(y)) >= c_1 eps. Indeed B_eps(y) c B_{15/16} c B_{1-eps}; by (F4) |u| <= 1-s/2 in B_{kappa eps}(y), kappa = s/(2C_0) <= 1, so there
zeta >= s/2 and V_eps(u) >= s^2/(16 eps^2), on a set of volume (4 pi/3) kappa^3 eps^3.

LEMMA 2 (a sphere that misses S). Let x in B_{3/4}, 6 eps <= t < 1/8, and |u| > 1-s on dB_t(x). Then E(t) := E_eps(u;B_t(x)) satisfies
   E(t) <= lambda t E'(t),   lambda := 1/(2(1-s)^2) <= 50/81.
Proof. dB_t(x) is simply connected and u is smooth and nonzero on it, so u = rho e^{i phi} with rho, phi smooth and single-valued on dB_t(x). Take x = 0. Let phi_h be the harmonic extension
of phi to B_t. As in Lemma 1, with l <= l(l+1)/2 for l >= 1, and scaling,  int_{B_t}|grad phi_h|^2 <= (t/2) int_{dB_t}|grad_T phi|^2.
Put rho~(tau omega) = 1 - (1-rho(t omega)) chi(tau), chi(tau) = max(0,1-(t-tau)/eps), so rho <= rho~ <= 1 along rays. w = rho~ e^{i phi_h} is a competitor in B_t (w = u on dB_t).
On the shell t-eps < tau < t (tau/t <= 1, surface element (tau/t)^2 dsigma):
   int (1-rho~^2)^2/(4eps^2) <= eps int_{dB_t} V;   int |d_tau rho~|^2 <= eps int_{dB_t} (1-rho)^2/eps^2 <= 4 eps int_{dB_t} V;   int |grad_T rho~|^2 <= eps int_{dB_t}|grad_T rho|^2,
where (1-rho)^2 <= (1-rho^2)^2 was used. Since rho~ <= 1,
   E(t) <= E_eps(w;B_t) <= (t/4) int_{dB_t}|grad_T phi|^2 + 3 eps int_{dB_t} ( V + |grad_T rho|^2/2 )
        <= (t/2)(1-s)^{-2} int_{dB_t} rho^2|grad_T phi|^2/2 + 3 eps int_{dB_t} ( V + |grad_T rho|^2/2 ) <= max( lambda t, 3 eps ) E'(t),
and 3 eps <= t/2 <= lambda t.   QED

LEMMA 3. There are absolute K_1 >= 12, C_3, c_2, c_3 > 0 such that for x in S n B_{3/4} and K_1 eps <= r <= 1/16
 (5.2)   mu_*(B_{2r}(x)) >= c_2 r ( log(2+r/eps) )^{-C_3},        (5.3)   Theta(x,r) >= c_3 log(r/eps).
Proof. Theta(t) = Theta(x,t) = E(t)/t is C^1 and positive on [6eps,1/16], Theta' >= 0 by (F1). Let G be the (open) set of t in (6 eps,r) for which dB_t(x) misses S, T the complement of G in (6eps,r).
For t in G, Lemma 2 gives (log Theta)' = E'/E - 1/t >= (1/lambda - 1)/t >= (3/5)/t. Hence
   (3/5) int_G dt/t <= log Theta(x,r) - log Theta(x,6eps) <= 2 log log(2+r/eps) + C,
by (4.3) and because Theta(x,6eps) >= c_1/6 by (5.1). So
 (5.4)   int_T dt/t >= log(r/(6eps)) - C_3 log log(2+r/eps) - C =: m.
1/t is decreasing, so among all subsets of (6eps,infinity) of given Lebesgue measure |T| the interval (6eps,6eps+|T|) has the largest int dt/t; so m <= log(1+|T|/(6eps)), i.e.
   |T| >= 6 eps (e^m - 1),    e^m >= c (r/eps) ( log(2+r/eps) )^{-C_3}.
If r >= K_1 eps with K_1 absolute and large then e^m >= 2 and |T| >= 3 eps e^m >= c r ( log(2+r/eps) )^{-C_3}.
Now let 2eps <= t' and let {t_i} be a maximal (finite) subset of T' := T n (6eps,t'/2) with mutual distances >= 2 eps. T' c union_i (t_i-2eps,t_i+2eps), so the number of the t_i is >= |T'|/(4 eps). For each i there is
y_i in S with |y_i-x| = t_i. |y_i-y_j| >= |t_i-t_j| >= 2 eps, so the balls B_eps(y_i) are disjoint; they lie in B_{t'/2+eps}(x) c B_{t'}(x). By (5.1)
 (5.5)   mu_*(B_{t'}(x)) >= (c_1/4) |T n (6eps,t'/2)|     (2 eps <= t' <= 2r).
t' = 2r gives (5.2). For (5.3) use (Mo) in the form Theta(x,r) >= int_0^r 2t^{-2} mu(B_t(x)) dt, (5.5) and Fubini:
   Theta(x,r) >= (c_1/2) int_{T n (6eps,r/2)} ( 1/(2 sigma) - 1/r ) dsigma >= (c_1/8) int_{T n (6eps,r/4)} dsigma/sigma >= (c_1/8) ( m - log 4 ) >= c_3 log(r/eps),
if K_1 is large enough.   QED

(So a point of S sees, at every scale r, potential energy r up to a power of log(r/eps). This is more than the bound c (r/eps)^delta eps of the hint. (5.3) is used in Section 9 only.)

## 6. Proof of (II)

R = 1, E := E_eps(u;B_1). Let K be an absolute constant with K >= 16 K_1 and C_2(log(2+tau))^2 <= tau^{a_0} for all tau >= K. Let eps_1 <= 1/64 be absolute with K eps_1 <= 1/64.
If eps_1 <= eps <= 1/2, both left sides of (II) are <= 2E and log(1/eps) <= log(1/eps_1): nothing to prove. So let 0 < eps <= eps_1. P := mu_*(B_{11/16}).

Step 0. P <= C E/L. With (F0): for y in B_{11/16} apply (F0) in B_{1/4}(y) c B_1 (eps <= 1/8): mu(B_{1/8}(y)) <= C_0 E/log(1/(4eps)) <= 2C_0E/L, as eps <= 1/16. Boundedly many balls B_{1/8}(y) cover B_{11/16}.
(Without (F0): Proposition 7 in Section 9; a weaker but short version is Proposition 4 in Section 8.)

Notation. d(x) = dist(x,S) (= infinity if S is empty), r_j = 2^j K eps for j = 0,...,J, where J >= 1 is the largest integer with r_J <= 1/32; so r_J > 1/64. l_j := log(2+r_j/eps) = log(2+2^jK).
   A_* = {x in B_{1/2}: d(x) <= r_0},   A_j = {x in B_{1/2}: r_j < d(x) <= r_{j+1}} (0 <= j < J),   A_J = {x in B_{1/2}: d(x) > r_J}.   These sets cover B_{1/2}.

Step 1 (pointwise and local bounds at distance r_j). Let x in A_j, 0 <= j <= J, r = r_j. B_r(x) c B_{7/8} contains no point of S, so |u| > 1-s >= 1-s_0 in B_r(x). dist(x,dB_1) >= 1/2 > sqrt(eps).
By (4.3) Theta(x,r) <= C_2 l_j^2 <= (r/eps)^{a_0} by the choice of K. So (F3) applies: zeta^2 = 4eps^2 V <= C (eps/r)^4 (1+Theta(x,r))^2, thus
 (6.1)   zeta <= C (eps/r_j)^2 l_j^2   in B_{r_j/2}(x).
In particular zeta^{1/2}|grad u|^2 <= C (eps/r_j) l_j |grad u|^2 on A_j. For |Ju|: from the equation,
   -Delta zeta + 2 eps^{-2}|u|^2 zeta = 2|grad u|^2.
Test with zeta eta^2, eta = 1 on B_{r/4}(x), supp eta c B_{r/2}(x), |grad eta| <= 8/r:
   int |grad zeta|^2 eta^2 <= 2 int |grad u|^2 zeta eta^2 + 2 int zeta eta |grad zeta||grad eta|  =>  int |grad zeta|^2 eta^2 <= 4 int |grad u|^2 zeta eta^2 + 4 int zeta^2 |grad eta|^2.
With (6.1) and zeta^2 = 4 eps^2 V:  int_{B_{r/4}(x)} |grad zeta|^2 <= C (eps/r)^2 l_j^2 int_{B_{r/2}(x)} e_eps(u).
Where u is not 0, |Ju| = |grad|u| x (|u| grad phi)| <= |grad |u|| |grad u| (phi the local phase), and |grad|u|| = |grad zeta|/(2|u|) <= |grad zeta| as |u| >= 9/10. By Cauchy-Schwarz
 (6.2)   int_{B_{r_j/4}(x)} |Ju| <= C (eps/r_j) l_j int_{B_{r_j/2}(x)} e_eps(u).
Cover A_j by balls B_{r_j/4}(z_k), z_k in A_j, |z_k-z_m| >= r_j/4 for k != m. The balls B_{r_j/2}(z_k) have overlap <= 125. With A_j^* := union_k B_{r_j/2}(z_k),
 (6.3)   int_{A_j} ( zeta^{1/2}|grad u|^2 + |Ju| ) <= C (eps/r_j) l_j int_{A_j^*} e_eps(u),    0 <= j <= J.

Step 2 (energy of the shell A_j^*, j < J). Let {y_i} be a maximal subset of S n B_{5/8} with mutual distances >= r_j/4, N_j its number. If z in A_j^*, there are z_k with |z-z_k| < r_j/2, y in S with |y-z_k| <= 2.1 r_j; |y| < 1/2+2.1/32 < 5/8;
and y_i with |y-y_i| < r_j/4. So A_j^* c union_i B_{3r_j}(y_i). By (4.3) (note 3r_j <= 3/32 < 1/8)
   int_{A_j^*} e_eps(u) <= sum_i 3 r_j Theta(y_i,3r_j) <= C N_j r_j l_j^2.
The balls B_{r_j/8}(y_i) are disjoint and contained in B_{11/16}. (5.2) with r = r_j/16 >= K eps/16 >= K_1 eps gives mu_*(B_{r_j/8}(y_i)) >= c r_j l_j^{-C_3}. Summing over i: N_j r_j <= C l_j^{C_3} P. So
 (6.4)   int_{A_j^*} e_eps(u) <= C l_j^{C_3+2} P,    0 <= j < J.

Step 3 (sum over the scales). By (6.3), (6.4) and eps/r_j = 2^{-j}/K,
   sum_{j<J} int_{A_j} ( zeta^{1/2}|grad u|^2 + |Ju| ) <= C P sum_{j>=0} 2^{-j} ( log(2+2^jK) )^{C_3+3} <= C P.
The series converges and depends on absolute constants only; no factor from the number of scales appears.

Step 4 (far from S). By (6.3) with j = J, r_J > 1/64:  int_{A_J}( zeta^{1/2}|grad u|^2 + |Ju| ) <= C eps L E <= C E/L.

Step 5 (near S). Let {y_i'} be a maximal subset of S n B_{5/8} with mutual distances >= 2eps, N_* its number. The balls B_eps(y_i') are disjoint and lie in B_{11/16}; by (5.1) N_* c_1 eps <= P. A_* is covered by the balls B_{(K+3)eps}(y_i')
(a point of A_* has a point of S n B_{5/8} within (K+1)eps). By (F4), zeta <= 1 and |Ju| <= |grad u|^2/2,
   int_{A_*}( zeta^{1/2}|grad u|^2 + |Ju| ) <= 2 (C_0/eps)^2 N_* C ((K+3)eps)^3 <= C N_* eps <= C P.

Sum of Steps 3-5 with Step 0:   int_{B_{1/2}} ( zeta^{1/2}|grad u|^2 + |Ju| ) <= C P + C E/L <= C E/L.   QED (II)

What was proved before Step 0 is used: for minimizers in B_1, eps <= eps_1,
 (6.5)   int_{B_{1/2}} ( zeta^{1/2}|grad u|^2 + |Ju| ) <= C mu_*(B_{11/16}) + C eps log(1/eps) E_eps(u;B_1).

## 7. Proof of (III)

Let G, g, u = u_eps, 0 < eps < 1 be as in (III), delta(x) := dist(x,dG).
|u| <= 1: put u' = u/max(1,|u|). Since |g| = 1, u' has trace g; |grad u'| <= |grad u| a.e. and V_eps(u') <= V_eps(u), with strict inequality on {|u|>1}. If this set had positive measure u would not be a minimizer.
Hence, for every ball B_R(x) c G, u restricted to B_R(x) is a minimizer in B_R(x) in the sense of SETTING, and (II) applies if eps <= R/2. Write omega(x) = 1/log(2+delta(x)/eps).

Interior part, {x in G: delta(x) > 8 eps}. For such x let R_x = delta(x)/2 > 4 eps. By (II) in B_{R_x}(x) c G,
   int_{B_{R_x/2}(x)} |Ju| <= C E_eps(u;B_{R_x}(x))/log(R_x/eps).
For y in B_{R_x}(x), delta(y) <= 3R_x, and with tau = R_x/eps >= 4: log(2+3 tau) <= log(4 tau) <= 2 log tau. So 1/log(R_x/eps) <= 2 omega(y) on B_{R_x}(x), and
 (7.1)   int_{B_{R_x/2}(x)} |Ju| <= C int_{B_{R_x}(x)} omega e_eps(u) dy.
By Vitali's lemma for the balls B_{R_x/10}(x) (radii bounded) there are countably many x_i with B_{R_i/10}(x_i) disjoint (R_i = R_{x_i}) and {delta > 8 eps} c union_i B_{R_i/2}(x_i).
Overlap of the balls B_{R_i}(x_i): if y is in B_{R_i}(x_i) then R_i < delta(y) < 3R_i. The disjoint balls B_{R_i/10}(x_i) of these i have radius >= delta(y)/30 and lie in B_{2 delta(y)}(y), so there are at most 60^3 of them.
Summing (7.1):   int_{delta > 8 eps} |Ju| <= C int_G omega e_eps(u).

Boundary layer, {delta <= 8 eps}. There omega >= 1/log 10, and |Ju| <= e_eps(u), so   int_{delta <= 8 eps} |Ju| <= log(10) int_G omega e_eps(u).

Together with (F0'):  int_G |Ju_eps| <= C int_G e_eps(u)/log(2+delta/eps) dx <= C_G (1+||g||^2).   QED (III)
(If eps is so large that {delta > 8 eps} is empty, only the second part occurs. The constant C before the integral is absolute; the dependence on G comes only from (F0').) (F0') is proved in Section 10.

## 8. A short argument without (F0): Theorem D with one factor log log(1/eps)

(Section 9 removes this factor. Section 8 is kept because it is short and independent of Section 9.)

PROPOSITION 4 (does not use (F0)). There are absolute C, eps_2 > 0: if 0 < eps <= eps_2 and u is a minimizer in B_1, then with l := log log(1/eps)
   int_{B_{1/2}} ( zeta^{1/2}|grad u|^2 + |Ju| ) dx <= C l E_eps(u;B_1)/log(1/eps).
Proof. Notation of Sections 5, 6. By (Mo), phi(tau) := log Theta(x,e^tau) satisfies
 (8.1)   phi'(tau) >= 2 mu(B_r(x))/E_eps(u;B_r(x)),   r = e^tau.
Fix x in S n B_{5/8}. phi is nondecreasing, phi(log(1/8)) <= 2l + C by (4.3), phi(log eps^{1/2}) >= log(c_1/6) by (5.1) and (F1). So phi grows by at most 3l on [log eps^{1/2}, log(1/8)] if eps_2 is small.
Let I = [log eps^{1/2}, log(1/48)], |I| >= L/4. Then int_I phi'(tau+log 6) dtau <= 3l and int_I (phi(tau+log 6)-phi(tau)) dtau <= 3 l log 6 (Fubini). So there is tau in I with
phi'(tau+log 6) + phi(tau+log 6) - phi(tau) <= 36 l/L <= 1. With r_x := e^tau in [eps^{1/2},1/48] this says
   mu(B_{6r_x}(x)) <= (18 l/L) E_eps(u;B_{6r_x}(x)),   E_eps(u;B_{6r_x}(x)) = 6r_x Theta(x,6r_x) <= 6e r_x Theta(x,r_x) = 6e E_eps(u;B_{r_x}(x)).
Vitali: there are disjoint balls B_{r_i}(x_i), r_i = r_{x_i}, with S n B_{5/8} c union B_{5r_i}(x_i). Then U := union_i B_{6r_i}(x_i) contains the eps^{1/2}-neighbourhood of S n B_{5/8}, and
   mu(U) <= sum_i mu(B_{6r_i}(x_i)) <= C (l/L) sum_i E_eps(u;B_{r_i}(x_i)) <= C (l/L) E.
Now repeat Steps 1-5 of Section 6. In Step 2 for r_j <= 8 eps^{1/2} and in Step 5 the balls B_{r_j/8}(y_i), B_eps(y_i') lie in U, so P can be replaced by mu(U). For r_j > 8 eps^{1/2} use only
int_{A_j^*} e_eps <= E in (6.3): these j (and Step 4) contribute <= C E sum_{r_j > 8 eps^{1/2}} (eps/r_j) l_j <= C eps^{1/2} L E <= C E/L.   QED
(END OF PART 2)

BLIND PROOF, FINAL TEXT, PART 3 of 5 (Section 9: proof of (F0) for minimizers; a bonus, not needed for the verdicts "given the facts").

## 9. (F0) for minimizers follows from (F1), (F3), (F4); so (II) needs no (F0)

E(A) := E_eps(u;A), E := E(B_1), L = log(1/eps), l = log L, mu, mu_*, S, S^eps as in Section 5.

PROPOSITION 7. There are absolute C and eps_3 in (0,1/16): if 0 < eps <= eps_3 and u is a minimizer in B_1, then mu_*(B_{11/16}) <= C E/L.

### 9.1 LEMMA 5 (filling a disc)
Let P c R^2 be a disc of radius alpha <= 1, 0 < eps <= alpha/2, v in C^infinity(dP;R^2), 9/10 <= |v| <= 1, b := alpha int_{dP} ( |v'|^2/2 + V_eps(v) ) ds. There is a Lipschitz v~ : P -> R^2 with v~ = v on dP,
|v~| <= 1 and  int_P e_eps(v~) <= C ( b + b^{1/2} log(1/eps) + 1 ).
Proof. Polar coordinates (beta,theta) in P. v = rho e^{i(d theta + psi)} on dP with an integer d and a smooth 2pi-periodic psi(theta). Since int (d+psi')^2 dtheta = 2 pi d^2 + int psi'^2, we get d^2 + int psi'^2 dtheta <= C b. Let m = |d|.
If m >= 1 let h(beta,theta) = max(0, 1-m(alpha-beta)/alpha) e^{i d theta}. h is Lipschitz, |h| <= 1, h = e^{i d theta} on dP, h lives on {beta >= alpha(1-1/m)}, whose area is <= 2 pi alpha^2/m, and |grad h| <= C m/alpha there
(for m = 1, h = (beta/alpha)e^{i d theta}). So int_P |grad h|^2 <= C m. By (4.1) and Fubini there is a, |a| <= 1/4, with int_P e_eps(f_a o h) <= C(m log(1/eps) + 1). Put F = f_a o h; F = e^{i d theta} on dP. If m = 0 let F = 1. Now
   v~ = rho~ e^{i psi~} F,   psi~ = (beta/alpha)(psi(theta)-psi_m) + psi_m  (psi_m the mean of psi),   rho~ = 1-(1-rho(theta)) max(0,1-(alpha-beta)/eps).
v~ = v on dP. int_P |grad psi~|^2 = (1/2) int ( (psi-psi_m)^2 + psi'^2 ) dtheta <= int psi'^2 dtheta <= C b. As in Lemma 2, int_P ( |grad rho~|^2 + V_eps(rho~) ) <= C eps int_{dP} ( |rho'|^2 + V_eps(v) ) ds <= C b (eps <= alpha/2 is used).
Finally |grad v~|^2 <= 3( |grad rho~|^2+|grad psi~|^2+|grad F|^2 ) and 1-|v~|^2 <= (1-rho~^2)+(1-|F|^2). So int_P e_eps(v~) <= C(b + m log(1/eps) + 1), m <= C b^{1/2}.   QED

### 9.2 LEMMA 6 (two centres)
For a centre y put X_y(r) := int_0^{4r} (t/(4r)) Theta'(y,t) dt  (>= 0). There are absolute eps_5, c_5 in (0,1), C_5 >= 1: if u is a minimizer in B_1, B_{8r}(x) c B_1, eps <= eps_5 r, 0 < |x'-x| <= r and Theta(x,r) >= C_5, then
 (9.1)   X_x(r) + X_{x'}(r) >= c_5 ( |x'-x|/r )^2 ( Theta(x,r)/log(r/eps) )^2.
Proof. By scaling (y -> u(x+ry), parameter eps/r) let x = 0, r = 1, u a minimizer in B_8, eps <= eps_5, x' = z, 0 < |z| <= 1, L_* := log(1/eps), E_1 := E(B_1) = Theta(0,1), X_y := X_y(1) = int_0^4 (t/4)Theta'(y,t)dt.
By (I) (scaled) E_1 <= E(B_7) <= C L_*^2.
Step 1. By (Mo), for y = 0 and y = z,
   int_{B_4(y)} |(x-y).grad u|^2 dx = int_0^4 t^2 int_{dB_t(y)} |d_nu u|^2 dsigma dt <= int_0^4 t^3 Theta'(y,t) dt <= 64 X_y,      mu(B_3(y)) int_3^4 dt/(2t) <= X_y,  so mu(B_3(y)) <= 7 X_y,
   Theta(0,1)-Theta(0,1/2) <= 8 X_0.
Let X := |z|^{-2}(X_0+X_z) >= X_0. If X >= E_1 then X >= E_1 >= c(E_1/L_*)^2 and we are done. So let X < E_1 <= C L_*^2.
Step 2. Coordinates: z = |z| e_3, x' := (x_1,x_2) from now on, r' = |x'|, grad' = (d_1,d_2). |z| d_3u = x.grad u - (x-z).grad u and x'.grad'u = x.grad u - x_3 d_3u. As B_2 c B_3(z),
   int_{B_2} |d_3u|^2 <= 128 X,   int_{B_2} |x'.grad'u|^2 <= C X,   mu(B_2) <= 7 X.
Step 3 (little energy away from the axis). Let 0 < rho <= 1/2, f(r') = 1 for r' <= rho, 2-r'/rho for rho <= r' <= 2rho, 0 beyond; g(x_3) = 1 for |x_3| <= 1, 3-2|x_3| for 1 <= |x_3| <= 3/2, 0 beyond. Y := f(r')g(x_3)(x_1,x_2,0) is supported in
{r' <= 1,|x_3| <= 3/2} c B_2. (St) for Y (no boundary term) reads, with d_{r'}u = x'.grad'u/r' and d_tau u the derivative in the direction (-x_2,x_1,0)/r',
   int g r'|f'| ( |d_tau u|^2-|d_{r'}u|^2 )/2 = int g (2f+r'f') ( |d_3u|^2/2 + V_eps(u) ) - int g' f d_3u.(x'.grad'u).
[div Y = g(2f+r'f');  sum d_iu.d_ju d_iY_j = g f|grad'u|^2 + g f' r'|d_{r'}u|^2 + g' f d_3u.(x'.grad'u);  |grad'u|^2 = |d_{r'}u|^2+|d_tau u|^2.]
By Step 2 the right side is <= C X. On rho < r' < 2rho: 1 <= r'|f'| <= 2 and |d_{r'}u| <= |x'.grad'u|/rho. Hence int_{rho<r'<2rho,|x_3|<1} e_eps(u) <= C rho^{-2} X. Summing over rho = 1/2,1/4,... :
 (9.2)   int_{B_1 n {r'>rho_0}} e_eps(u) <= C rho_0^{-2} X   for 0 < rho_0 <= 1/2.
Step 4 (a good sphere and two good circles). Let rho_1 in (0,1/8] be an absolute constant that is fixed in Step 6, rho_0 := rho_1/4. By Chebyshev there is t in (1/2,1) with
   A_tot := int_{dB_t} e_eps(u) dsigma <= 8 E_1,    A_out := int_{dB_t n {r'>rho_0}} e_eps(u) dsigma <= C(rho_0) X.
For a point of dB_t let beta be its angle to +e_3 or to -e_3. If beta in (rho_1,2rho_1) c (0,1/4), then r' = t sin beta > rho_0. So there are alpha_+, alpha_- in (rho_1,2rho_1) such that the circles Gamma_± c dB_t with angle alpha_± to ±e_3
satisfy int_{Gamma_±} e_eps(u) ds <= 2A_out/rho_1, thus alpha_± int_{Gamma_±} e_eps(u) ds <= 4 A_out.
|u| > 1-s >= 9/10 on Gamma_±: otherwise (F4) gives int_{Gamma_±} V_eps(u) ds >= c/eps, but the integral is <= C(rho_0) X <= C(rho_0) L_*^2; this is impossible if eps_5 is small.
Let P_± be the caps {angle to ±e_3 < alpha_±} of dB_t. In the coordinates (beta,theta) the cap is, up to absolute bi-Lipschitz constants, the flat disc of radius alpha_±. So Lemma 5 gives Lipschitz maps v_± on P_±, v_± = u on Gamma_±, with
   e_± := int_{P_±} ( |grad_T v_±|^2/2 + V_eps(v_±) ) dsigma <= C ( A_out + A_out^{1/2} L_* + 1 ),   C independent of rho_1.
Step 5 (competitor in B_t). Let W(omega) = u(t omega) outside the caps and W(omega) = v_±(t omega) in the caps. Let H_± = { tau omega : t omega in P_±, t(1-(alpha_±-beta)) < tau < t }.
Outside H_+ and H_- put w(tau omega) = W(omega). The energy of the homogeneous extension of W to B_t is <= t int_{dB_t} e(W) <= A_out + e_+ + e_-.
The coordinates (beta,theta,(t-tau)/t) map H_± with absolute bi-Lipschitz constants onto the cone Q = {(y,q) in R^2 x R: 0 < q < alpha-|y|}, alpha = alpha_±. On dH_± prescribe u on the part in dB_t and v_±(t omega) on the part inside B_t; the two
agree on Gamma_±. Q is convex, contains the ball of radius alpha/3 about (0,alpha/3) and has diameter 2 alpha. So the extension of the data that is constant on the segments from (0,alpha/3) to dQ has energy
<= C alpha int_{dH_±}(tangential energy of the data) <= C rho_1 ( A_tot + e_± ). Together w is in H^1(B_t;R^2), w = u on dB_t, and by minimality
   E(B_t) <= E_eps(w;B_t) <= C_20 rho_1 A_tot + C_20 ( A_out + A_out^{1/2} L_* + 1 ),   C_20 absolute, independent of rho_1.
Step 6. By Step 1, E(B_t) >= E(B_{1/2}) = Theta(0,1/2)/2 >= E_1/2 - 4X_0. Now fix rho_1 := min(1/8,1/(64C_20)). Then C_20 rho_1 A_tot <= E_1/8. If C_5 := 8C_20 and E_1 >= C_5, also C_20 <= E_1/8. So
   E_1/4 <= 4X_0 + C ( A_out + A_out^{1/2}L_* ) <= C ( X + X^{1/2} L_* ).
Hence X >= c E_1 >= c' (E_1/L_*)^2 or X >= c (E_1/L_*)^2.   QED
(Minimality is used in Step 5 and in (I); Step 3 is the stationarity. For one straight line Theta ~ 2 pi log(r/eps) and both X's are ~ 2 pi: (9.1) has the right order.)

### 9.3 Proof of Proposition 7
eps_3 is absolute and so small that the finitely many inequalities "if eps is small" below hold. For x in B_{3/4} put n(x,tau) := Theta(x,e^tau)/L; it is nondecreasing in tau.
Density bounds. If x in S^eps n B_{23/32} there is y in S n B_{3/4}, |x-y| < eps, so for r in [eps^{3/4},1/16], by (5.3), Theta(x,r) >= (1-eps/r)Theta(y,r-eps) >= c L. With (4.3)
 (9.3)   c_10 <= n(x,log r) <= C L     for x in S^eps n B_{23/32}, eps^{3/4} <= r <= 1/16.

Step A (a radius). Let h = 1/(100 l). Consider the radii a_i = 11/16+ih, 0 <= i <= I, I the integer part of 1/(32h); a_I <= 23/32. If mu_*(B_{a_{i+1}}) > 2mu_*(B_{a_i}) for all i < I, then mu_*(B_{11/16}) <= 2^{-I}E <= 2 L^{-3.1 log 2}E <= 2E/L^2
and we are done. Otherwise fix rho_* in [11/16,23/32-h] with mu_*(B_{rho_*+h}) <= 2 mu_*(B_{rho_*}).

Step B (good and bad points). Let K_0 >= 12 be absolute, fixed in Step F.
   Good := {x in S^eps n B_{rho_*} : mu_*(B_{6r}(x)) <= (K_0/L) E(B_r(x)) for some r in [eps^{3/4},h/10]},   Bad := (S^eps n B_{rho_*}) \ Good.
(Good is relatively closed because mu_*(B_{6r}(x)) and E(B_r(x)) are continuous in (x,r).) By Vitali's lemma mu_*(Good) <= sum_i mu_*(B_{6r_i}(x_i)) <= (K_0/L) sum_i E(B_{r_i}(x_i)) <= K_0E/L with disjoint balls B_{r_i}(x_i).
Let lambda(A) := mu_*(A n Bad). If lambda(Bad) <= mu_*(B_{rho_*})/2, then mu_*(B_{11/16}) <= mu_*(B_{rho_*}) <= 2K_0E/L and we are done. ASSUME from now on lambda(Bad) > mu_*(B_{rho_*})/2 >= mu_*(B_{rho_*+h})/4. This will be contradictory.

Step C (lambda is not much smaller than mu_* near most bad points). Let N_B be Besicovitch's constant in R^3, c_9 := 1/(16N_B), Bad_1 := {x in Bad : lambda(B_r(x)) >= c_9 mu_*(B_r(x)) for all 0 < r <= h}. For x in Bad\Bad_1 there is a ball B_{r}(x), r <= h, with
lambda < c_9 mu_* . Besicovitch's theorem gives lambda(Bad\Bad_1) <= c_9 N_B mu_*(B_{rho_*+h}) <= lambda(Bad)/4. So lambda(Bad_1) >= (3/4)lambda(Bad).

Step D (lower bound for the excess). J := [log eps^{1/2},log(h/100)], |J| >= L/3. For x in Bad and integers k let T_k(x) := {tau in J : 2^k <= n(x,tau) < 2^{k+1}}. These are disjoint intervals with union J. By (9.3), T_k(x) is empty unless c_10/2 < 2^k <= CL,
so at most C l of them are not empty. Put kappa_k := c_11 2^{-k/3}, c_11 := (c_10/2)^{1/3}/100, s_k := log(1/kappa_k). Then kappa_k <= 1/100 and log 100 <= s_k <= C l for these k. Let
   Exc(x) := union_k {tau in T_k(x) : [tau-s_k-log 6, tau+log 8] is not contained in T_k(x)},   |Exc(x)| <= C l (C l) <= |J|/2.
   W(x,tau) := X_x(e^tau) / ( L n(x,tau+log 4)^{4/3} ) >= 0.
CLAIM. There is an absolute c_21 > 0 (independent of K_0 >= 12) such that for x in Bad_1, tau in T_k(x)\Exc(x), r = e^tau,
 (9.4)   c_21/L <= W(x,tau) + (2/lambda(B_r(x))) int_{B_r(x)} W(x',tau) dlambda(x') + W(x,tau-s_k).
Case 1: lambda(B_{kappa_k r}(x)) <= lambda(B_r(x))/2. Let x' in Bad, kappa_k r <= |x'-x| < r. (9.1) applies (eps/r <= eps^{1/2} <= eps_5, Theta(x,r) >= c_10L >= C_5) and gives X_x(r)+X_{x'}(r) >= c_5 kappa_k^2 n(x,tau)^2 >= c 2^{4k/3}.
(|x'-x|/r >= kappa_k and log(r/eps) <= L.) Moreover n(x,tau+log 4) < 2^{k+1}, and B_{4r}(x') c B_{5r}(x) gives n(x',tau+log 4) <= (5/4) n(x,tau+log 5) <= (5/2)2^k. So W(x,tau)+W(x',tau) >= c/L. These x' form a set of lambda-measure >= lambda(B_r(x))/2; average over it.
Case 2: lambda(B_{kappa_k r}(x)) > lambda(B_r(x))/2. As x in Bad_1, and x is bad at the radius r/6 in [eps^{3/4},h/10],
   lambda(B_{kappa_k r}(x)) > (c_9/2) mu_*(B_r(x)) > (c_9/2)(K_0/L)E(B_{r/6}(x)) = (c_9/2)K_0 (r/6) n(x,tau-log 6) >= c_9 r 2^k.
On the other hand (Mo) gives, as in Step 1 of Lemma 6, mu(B_{3t}(x)) <= 7 t X_x(t); with t = kappa_k r: c_9 r 2^k <= 7 kappa_k r X_x(kappa_k r), i.e. X_x(kappa_k r) >= (c_9/7) 2^k/kappa_k = c 2^{4k/3}. As s_k > log 4, n(x,tau-s_k+log 4) <= n(x,tau) < 2^{k+1}, so
W(x,tau-s_k) >= c/L. The claim is proved. (kappa_k balances kappa^2 4^k and 2^k/kappa.)
Integrate (9.4) over tau in J\Exc(x) and over x in Bad_1 with respect to lambda. The left side is >= (c_21/L)(L/6)(3/4)lambda(Bad). On the right: for each k, tau -> tau-s_k maps T_k(x)\Exc(x) by a translation into T_k(x), so the third term contributes <= int_J W(x,tau)dtau.
In the second term interchange x and x': for fixed tau and x', int_{Bad_1 n B_r(x')} dlambda(x)/lambda(B_r(x)) <= C_13, because B_r(x') is covered by C_13 balls B_{r/2}(z_j), and B_{r/2}(z_j) c B_r(x) for x in B_{r/2}(z_j). Therefore
 (9.5)   int_Bad ( int_J W(x,tau) dtau ) dlambda(x) >= c_14 lambda(Bad),    c_14 := c_21/(8(2+2C_13)).

Step E (upper bound for the excess). Fix x in Bad, N(sigma) := n(x,sigma), tau_0 := log eps^{1/2}. With t = e^sigma, X_x(e^tau) = L int_{-inf}^{tau+log 4} e^{sigma-(tau+log 4)} N'(sigma) dsigma. Put tau' = tau+log 4 >= tau_0 and use Fubini and the monotonicity of N:
   int_J W(x,tau)dtau <= int_{tau_0}^{log h} N(tau')^{-4/3} int_{-inf}^{tau'} e^{sigma-tau'} N'(sigma) dsigma dtau' <= int_{-inf}^{log h} N'(sigma) N(max(sigma,tau_0))^{-4/3} dsigma <= N(tau_0)^{-1/3} + 3N(tau_0)^{-1/3}.
With (9.5):   int_Bad n(x,tau_0)^{-1/3} dlambda(x) >= (c_14/4) lambda(Bad).

Step F (contradiction). lambda(Bad) > 0. So there is x in Bad with n(x,log eps^{1/2}) <= (4/c_14)^3. By (9.3) n(x,log eps^{3/4}) >= c_10. So phi(tau) = log Theta(x,e^tau) grows by at most C_16 := log((4/c_14)^3/c_10) on [log eps^{3/4},log eps^{1/2}].
Exactly as in Section 8 (average phi'(tau+log 6)+phi(tau+log 6)-phi(tau) over [log eps^{3/4},log eps^{1/2}-log 6], length >= L/5) there is r in [eps^{3/4},eps^{1/2}] c [eps^{3/4},h/10] with
mu_*(B_{6r}(x)) <= mu(B_{6r}(x)) <= (C_17/L) E(B_r(x)), where C_17 depends on C_16 only, hence not on K_0. With K_0 := max(12,C_17) this contradicts x in Bad.   QED (Prop. 7)

### 9.4 Consequences
(a) Step 0 of Section 6 holds without (F0) (for eps <= min(eps_1,eps_3); for larger eps (II) is trivial). So (II) is proved from (F1), (F3), (F4) alone.
(b) (F0) itself, for minimizers. Let R = 1, eps <= min(eps_1,eps_3), P = mu_*(B_{11/16}) <= CE/L. With the notation of Section 6: V_eps <= 1/(4eps^2), so int_{A_*}V <= C N_* eps <= C P. On A_j, j < J, V = zeta^2/(4eps^2) <= C eps^2 r_j^{-4} l_j^4 by (6.1), and
|A_j| <= C N_j r_j^3, N_j r_j <= C l_j^{C_3}P; so int_{A_j}V <= C (eps/r_j)^2 l_j^{C_3+4} P, and the sum over j is <= C P. On A_J test the equation for zeta with zeta eta^2 as in Step 1, but keep the term 2eps^{-2}|u|^2zeta^2eta^2 = 8|u|^2 V eta^2:
int_{B_{r_J/4}(x)}V <= C sup_{B_{r_J/2}(x)} zeta int_{B_{r_J/2}(x)}|grad u|^2 + C eps^2 int_{B_{r_J/2}(x)}V <= C eps^2L^2E. Altogether int_{B_{1/2}}V <= C E/L; for larger eps this is trivial. This is (F0).
(c) So (III) is proved from (F0'), (F1), (F3), (F4). Section 10 removes (F0') from this list.
(END OF PART 3)

BLIND PROOF, FINAL TEXT, PART 4 of 5 (Section 10: proof of (F0'); a bonus, not needed for the verdicts "given the facts").

## 10. (F0') follows from (F0), (F4) and minimality; so (III) needs neither (F0) nor (F0')

Notation. G, g, w, u = u_eps as in (III), |u| <= 1 (Section 7), delta(x) = dist(x,dG), omega = 1/log(2+delta/eps), n the inner normal. Constants C may depend on G in this section. Let t_* = t_*(G) in (0,1) be such that (y,s) -> y+s n(y) is a
diffeomorphism of dG x (0,t_*) onto {delta < t_*}. The metric there is ds^2+h_s with |h_s-h_0| <= C s h_0; so on {delta < t} lengths, areas, volumes may be computed in the product metric ds^2+h_0 up to factors 1+Ct. dy is the area on dG, grad_y the gradient on (dG,h_0).
For 0 < t < t_* let k = log(t/eps), A(k) := E_eps(u;{delta<t}), and a := dA/dk = t int_{delta=t} e_eps(u) dsigma = a^T+a^n+a^V (tangential gradient, normal derivative, potential).

### 10.1 LEMMA 8 (a map with small weighted energy)
There is v in H^1(G;R^2), |v| <= 1, v = g on dG, |grad v| <= C/eps where delta >= eps, with  int_G omega e_eps(v) dx <= C (1+||g||^2).
Proof. |w| <= 1. For |a| <= 1/4 let v_a(x) = min(1,|w(x)-a|/kappa_x) Pi_a(w(x)), kappa_x := min(1/2,eps/delta(x)), Pi_a as in Lemma 1. For delta < 2eps this is a fixed Lipschitz function of w that is the identity on S^1; so v_a = g on dG.
|grad v_a| <= C|grad w|/max(|w-a|,kappa_x) + 1_{|w-a|<kappa_x}/delta,  V_eps(v_a) <= 1_{|w-a|<kappa_x}/(4eps^2), and |w-a| < kappa_x only if |w| < 3/4. As kappa_x <= eps/delta,
   int_{|a|<=1/4} e_eps(v_a)(x) da <= C log(2+delta/eps)|grad w|^2 + C 1_{|w|<3/4} delta^{-2}.
If |w(y,s)| < 3/4 then |w(y,s)-g(y)| >= 1/4, so Hardy's inequality in s gives int_G 1_{|w|<3/4} delta^{-2} dx <= C int_G |grad w|^2 + C. Multiply by omega <= C and choose a. Since |grad w| <= C/delta (harmonic, |w| <= 1), |grad v_a| <= C/(delta kappa_x)+1/delta <= C/eps for delta >= eps.   QED
Consequence:  (10.1)   E_eps(u;G) <= E_eps(v;G) <= log(2+diam(G)/eps) int_G omega e_eps(v) <= C log(2+1/eps)(1+||g||^2).
Put B(k) := E_eps(v;{delta<t}), b := dB/dk. As omega >= c/max(1,k) on {delta <= e^k eps}:  B(k')/k' + int_{k'}^{log(t_*/eps)} b(k)k^{-1}dk <= C int_G omega e_eps(v) for every k' >= 1.

### 10.2 LEMMA 9 (a target map with one vortex line, averaged over its position)
Let q_0 := 0.87. There are absolute theta_0, kappa_0 > 0, a Lipschitz probability density m on I := [theta_0,2pi-theta_0] and, for 0 < kappa <= kappa_0 and theta in I, Lipschitz maps N = N_theta : D x [0,1] -> D with N(z,1) = z, N(z,0) = 1,
such that with z = |z|e^{i chi}, r := dist(chi,2 pi Z) and < . > := int_I m(theta) int_0^1 ( . ) dlambda dtheta
 (a) for |z| >= 1/2:   <|d_chi N|^2> <= q_0 log(1/kappa) + C,    <|d_lambda N|^2> <= (q_0/4) r^2 log(1/kappa) + C r^2 + C(1-|z|)^2,    |d_{|z|}N| <= 1,    <(1-|N|^2)^2> <= C(1-|z|)^2 + C kappa^2 r^2;
 (b) for all z:   <|D_zN|^2 + |d_lambda N|^2> <= C log(1/kappa).
Proof. Let |theta|_* = min(theta,2pi-theta), r_0 = 3pi/4, Lambda = 3pi/8, m(theta) = M min( (|theta|_*^2-theta_0^2)/r_0^2, 1 ) with M such that int_I m = 1. As int_0^{2pi} min(|theta|_*^2/r_0^2,1)dtheta = 2(pi-2r_0/3) = pi, M -> 1/pi for theta_0 -> 0. Also
 (10.2)   (pi/Lambda) m(chi) <= (8/3)M,    pi Lambda m(chi) <= pi Lambda M r^2/r_0^2 = (1/4)(8/3)M r^2,    and (8/3)M -> 8/(3pi) = 0.8488...
Let Q_0 = [theta_0/2,2pi-theta_0/2] x [0,1], R_theta(chi,lambda) = ((chi-theta)^2+Lambda^2(lambda-1/2)^2)^{1/2}, and alpha_theta the polar angle of (chi-theta,Lambda(lambda-1/2)). On dQ_0 consider the Lipschitz S^1-valued function
   beta(chi,0) = 1,  beta(chi,1) = e^{i chi},  beta(theta_0/2,lambda) = e^{i lambda theta_0/2},  beta(2pi-theta_0/2,lambda) = e^{-i lambda theta_0/2}.
Counterclockwise its phase changes by 0-theta_0/2-(2pi-theta_0)-theta_0/2 = -2pi: degree -1. e^{i alpha_theta} has degree +1 on dQ_0. So beta e^{i alpha_theta} = e^{i xi_theta} on dQ_0 with a real Lipschitz function xi_theta, constants depending on theta_0 only, continuous in theta. Extend xi_theta to Q_0
with the same Lipschitz constant. Psi_theta := xi_theta-alpha_theta on Q_0, Psi_theta := lambda chi for |chi| <= theta_0/2. Then e^{i Psi_theta} is continuous on (R/2piZ) x [0,1] minus the point (theta,1/2), is 1 for lambda = 0, e^{i chi} for lambda = 1, and on Q_0
   |d_chi Psi_theta| <= Lambda|lambda-1/2|/R_theta^2 + C,    |d_lambda Psi_theta| <= Lambda|chi-theta|/R_theta^2 + C.
Define  N_theta(z,lambda) := (1-lambda+lambda|z|) min(1,R_theta/kappa) e^{i Psi_theta(chi,lambda)} for |z| >= 1/2 (min(1,.) := 1 for |chi| <= theta_0/2; it is 1 near dQ_0 as kappa_0 is small),  N_theta(z,lambda) := 2|z|N_theta(z/(2|z|),lambda)+(1-2|z|)(1-lambda) for |z| < 1/2.
(a) If r <= theta_0/2: |d_chi N| <= 1, |d_lambda N| <= r+(1-|z|), |N| = 1-lambda+lambda|z|. Let r >= theta_0/2; then constants are <= C r^2. The set {R_theta < kappa} has measure <= C kappa^2 in (theta,lambda), the derivatives are <= C/kappa there: contribution <= C.
On {R_theta >= kappa} substitute X = chi-theta, Y = Lambda(lambda-1/2), dtheta dlambda = dXdY/Lambda, and use |m(chi-X)-m(chi)| <= C|X| and int_{kappa<R<1} Y^2R^{-4}dXdY = pi log(1/kappa):
   int int m(theta) Lambda^2(lambda-1/2)^2R_theta^{-4} dlambda dtheta <= (pi/Lambda)m(chi)log(1/kappa)+C,    int int m(theta) Lambda^2(chi-theta)^2R_theta^{-4} dlambda dtheta <= pi Lambda m(chi)log(1/kappa)+C.
With (f+C)^2 <= (1+eta_0)f^2+C(eta_0), (10.2) and theta_0, eta_0 small this gives the first two bounds. 1-|N|^2 <= 2(1-|z|)+2 1_{R_theta<kappa} gives the last one.
(b) follows from (a) for |z| >= 1/2, and |D_zN(z,lambda)| <= C(1+|d_chi N(z/(2|z|),lambda)|), |d_lambda N(z,lambda)| <= 1+|d_lambda N(z/(2|z|),lambda)| for |z| < 1/2.   QED      (What matters is q_0 < 1.)

### 10.3 The main inequality
Parameters: eta, gamma in (0,1/4) absolute, t_0 <= e^{-3}t_* depending on G, then k_0 (large). Let t <= t_0, k = log(t/eps) >= k_0; t_1 = gamma t, k_1 = k-log(1/gamma), T = t-t_1, kappa = eps/t (so log(1/kappa) = k). p(y) := u(y,t), q(y) := v(y,t_1), q^ := q/|q|.
For p,q in D:   M_theta(p,q,lambda) := (lambda+(1-lambda)|q|) q^ N_theta(p conj(q^),lambda) if |q| >= 1/2,    M_theta(p,q,lambda) := 2|q|M_theta(p,q^/2,lambda)+(1-2|q|)lambda p if |q| < 1/2.
Then |M_theta| <= 1, M_theta(p,q,1) = p, M_theta(p,q,0) = q. The map U(y,s) = v(y,s) for s <= t_1, U(y,s) = M_theta(p(y),q(y),(s-t_1)/T) for t_1 <= s <= t is in H^1({delta<t}), U = g on dG, U = u on {delta=t}. By minimality A(k) <= E_eps(U;{delta<t}) for every theta, so
 (10.3)   A(k) <= B(k) + (1+Ct_0) int_{dG} < (T/2)|grad_yM_theta|^2 + (2T)^{-1}|d_lambda M_theta|^2 + T V_eps(M_theta) > dy.
Let Y_2 = {|q| < 1/2 or |p| < 1-eta}, Y_1 = dG\Y_2. On Y_2, V_eps(p)+V_eps(q) >= c/eps^2, and |grad_yp|,|grad_yq| <= C/eps by (F4) and Lemma 8. By Lemma 9(b) the integral over Y_2 is <= CkT eps^{-2}|Y_2| <= CkT int_{dG}(V_eps(p)+V_eps(q))dy <= Ck(a^V(k)+b(k_1)).
On Y_1 let phi_p, phi_q be local phases, chi = phi_p-phi_q, r(y) = dist(chi,2 pi Z). Then |grad_yM_theta| <= |d_chi N||grad phi_p|+|grad|p||+(1+|d_chi N|)|grad phi_q|+|grad|q||, |grad phi_p| <= |grad_yp|/(1-eta), |d_lambda M_theta| <= |d_lambda N|+1-|q|, 1-|M_theta|^2 <= 2(1-|q|)+1-|N|^2.
With Lemma 9(a), (1-|p|)^2 <= 4eps^2V_eps(p), eps <= T:
   <(T/2)|grad_yM_theta|^2> <= (1+C eta)q_0k (T/2)|grad_yp|^2 + C T|grad_yp|^2 + C k T|grad_yq|^2,
   <(2T)^{-1}|d_lambda M_theta|^2 + T V_eps(M_theta)> <= (1+eta)(q_0/4)k r^2/(2T) + C r^2/T + C T(V_eps(p)+V_eps(q)).
With P(k) := (2T)^{-1} int_{Y_1} r(y)^2 dy we get
 (10.4)   A(k) <= (1+C eta+Ct_0) q_0 k ( a^T(k)+P(k)/4 ) + C( a^T(k)+P(k) ) + C k a^V(k) + C( B(k)+k b(k_1) ).
Estimate of P. Let Y_b be the set of y for which |u(y,s)| < 1-eta for some s in (0,t) or |v(y,s)| < 1-eta for some s in (0,t_1). For a.e. y not in Y_b the phases of u(y,.) and v(y,.) are absolutely continuous and start at s = 0 from the same value arg g(y). So
   r(y) <= (1-eta)^{-1}( int_0^t|d_su|ds + int_0^{t_1}|d_sv|ds ),     ( int_0^t|d_su|ds )^2 <= int_0^t(s/t)^{-1/2}ds int_0^t(s/t)^{1/2}|d_su|^2ds = 2t int_0^t(s/t)^{1/2}|d_su|^2ds,   and the same for v on (0,t_1).
|Y_b| <= C eps( A(k+1)+B(k) ): if |u(y,s)| < 1-eta for some s <= 2eps, then int_0^{2eps}|d_su|^2ds >= eta^2/(2eps), and these y have measure <= C eps A(k). If x = (y,s), 2eps < s < t, |u(x)| < 1-eta, then by (F4) int_{B_{c eps}(x)}V_eps(u) >= c' eps; by Vitali these x are covered by
<= C eps^{-1}A(k+1) balls of radius 5c eps, whose projections to dG have area <= C eps^2. The same for v, by Lemma 8. On Y_b use r <= pi. Since t/T = 1/(1-gamma),
   P(k) <= (1+C(eta+gamma+t_0)) 2 int_{-inf}^k e^{-(k-j)/2}a^n(j)dj + C int_{-inf}^{k_1} e^{-(k_1-j)/2}b(j)dj + C e^{-k}( A(k+1)+B(k) ).
Put a~(k) := a^T(k) + (1/2) int_{-inf}^k e^{-(k-j)/2}a^n(j)dj. Fix eta, gamma, t_0 so small that all factors together give q_1 := 0.9 instead of q_0 = 0.87. Then for k_0 <= k <= log(t_0/eps)
 (10.5)   A(k) <= q_1 k a~(k) + C a~(k) + C k a^V(k) + C k e^{-k}A(k+1) + C( B(k) + k b(k_1) + k int_{-inf}^{k_1} e^{-(k_1-j)/2}b(j)dj ).

### 10.4 Summation
Let K := log(t_0/eps). If eps >= eps_G (a constant), (F0') follows from (10.1) and omega <= 1/log 2. For eps < eps_G we may assume K >= 2k_0+2 and K >= c log(2+1/eps). W := int_{k_0}^K A(k)k^{-2}dk is finite. Divide (10.5) by k^2 and integrate over (k_0,K).
(i) (1/2)e^{-x/2} has integral 1 over (0,inf), so int_{-inf}^k a~(j)dj <= A(k), and by partial integration int_{k_0}^K a~(k)k^{-1}dk <= A(K)/K + int_{k_0}^K A(k)k^{-2}dk = A(K)/K + W.
(ii) For j >= 2 cover {e^j eps < delta < e^{j+1}eps} by balls B_{e^j eps/4}(x_i) with centres in this layer such that the balls B_{e^j eps/2}(x_i) c {e^{j-1}eps < delta < e^{j+2}eps} have bounded overlap. (F0) in B_{e^j eps/2}(x_i) gives int_j^{j+1}a^V(k)dk <= (C/j)(A(j+2)-A(j-1)).
So int_{k_0}^K a^V(k)k^{-1}dk <= C sum_{j=[k_0]}^{[K]} j^{-2}(A(j+2)-A(j-1)) <= C A(K+2)/K^2 + C sum_{j=[k_0]+1}^{[K]-2} j^{-3}A(j+1) (partial summation; the last terms are in the first summand) <= C A(K+2)/K^2 + (C/k_0)W, because A(j+1) <= int_{j+1}^{j+2}A(k)dk.
(iii) int_{k_0}^K e^{-k}A(k+1)k^{-1}dk <= C k_0e^{-k_0}( W + A(K+1)/K ).
(iv) The v-terms contribute <= C int_G omega e_eps(v): int_{k_0}^K B k^{-2}dk <= B(k_0)/k_0 + int_{k_0}^K b k^{-1}dk; k_1 >= k/2; and int_{k_0}^K k^{-1} int_{-inf}^{k_1}e^{-(k_1-j)/2}b(j)dj dk <= C int b(j) min(1/k_0,1/|j|)dj.
Together, with C independent of k_0,
   W <= ( 0.9 + C/k_0 + C k_0e^{-k_0} ) W + C( A(K+2)/K + int_G omega e_eps(v) ).
Fix k_0 such that the bracket is <= 0.95. By (10.1) A(K+2)/K <= E_eps(u;G)/K <= C(1+||g||^2), and with Lemma 8:  W <= C(1+||g||^2).
Finally omega <= C/k on {delta >= e^k eps}, k >= 1; A(k_0) <= 2k_0 int_{k_0}^{2k_0}A(k)k^{-2}dk <= 2k_0W; int_{k_0}^K a(k)k^{-1}dk <= A(K)/K + W. Hence
   int_G omega e_eps(u) dx <= C A(k_0) + C int_{k_0}^K a(k)k^{-1}dk + (C/K)E_eps(u;G) <= C_G (1+||g||^2).   QED (F0')

Remark. The point is q_1 < 1 in (10.5). A phase jump of 2pi of p conj(q) across a curve in {delta = t} forces a vortex line in U, which costs about pi k per unit length; but it also costs energy a~(k) in the layers near t, at least pi/q_0 per unit length. If q_1 were >= 1, (10.5) would allow A(k) ~ k and int_G omega e_eps(u) could lose a factor log log(1/eps).
(END OF PART 4)

BLIND PROOF, FINAL TEXT, PART 5 of 5 (verdicts repeated, Section 11). Parts 1-5 together are the complete BLIND.md. This is my final result (sent 19:2x UTC, 22 Dec 2026).

VERDICTS
(I) RECONSTRUCTED (Section 4; uses (F4) only).
(II) RECONSTRUCTED, without any loss of loglog factors (Sections 5, 6; with (F0) as a fact, plus (F1), (F3), (F4)).
(III) RECONSTRUCTED (Section 7; from (II) and (F0') as a fact).
No counterexample was found; the tests are in Section 2.
BONUS, beyond the task: (F0) for minimizers (Section 9) and (F0') (Section 10) are proved too, so (I)-(III) follow from (F3) and (F4) alone.

HOW FAR THIS IS CHECKED. Every section was reread line by line by me after it was written, and again while sending. Nobody else has read it. Numerically I checked only the constants of Lemma 9 (mass of m, the two degrees, the two logarithmic slopes, value 8/(3pi) = 0.8488); no estimate for u was tested numerically.
WHERE A CHECKER SHOULD LOOK FIRST. For (I)-(III) given the facts: Lemma 2, the step from (5.4) to (5.2) in Lemma 3 (logarithmic measure to Lebesgue measure), and Step 2 of Section 6. For the bonus: Lemma 6 Steps 3-6 and claim (9.4) in Section 9; in Section 10 Lemma 9, (10.4), the estimate of P(k), and 10.4(ii).
RULES. No repository, no web search, no git, no other agents. Standard tools used: spherical harmonics, Vitali and Besicovitch coverings, Hardy's and Caccioppoli's inequality, the stress-energy identity (derived in Section 3).
In the sent text, compared with the file of 19:13 UTC, I changed only the time in the verdict heading, the upper limit [K]-2 of the last sum in 10.4(ii) with its short comment, and I replaced the paragraph TASK in Section 0 by a reference to your message.

## 11. Hostile rereading

1. Where is minimality used? (i) (I): E(r) <= energy of the extension of Lemma 1; (ii) Lemma 2: E(t) <= energy of the harmonic-phase extension; (iii) Lemma 6, Step 5: comparison with the competitor that fills the two caps; (iv) (10.1) and (10.3): comparison with v and with U;
   (v) in Section 7, |u_eps| <= 1. All the rest holds for solutions with |u| <= 1. For u = tanh(x_1/(eps sqrt 2)) step (i) fails.
2. Minimizers on smaller sets: a competitor on B_t(x) (or on {delta < t}) with the trace of u, continued by u, is a competitor on the whole domain. u is smooth inside, so traces on spheres and on {delta = t} are smooth and all derivatives in t exist.
3. |u| can vanish on the sphere in Lemma 1: allowed. (4.2) and the layer of width eps take care of |v| < 1. The term eps A log(1/eps) is absorbed by (F4) (A <= C/eps^2). Lemma 1 is used for 7/8 <= r <= 15/16 only, inside B_{1-eps}.
4. Lifting: in Lemma 2 the sphere is simply connected and u is nonzero on all of it, so phi is single-valued; no smallness of the energy on the sphere is needed. lambda <= 50/81 < 1 needs only (1-s)^2 > 1/2.
5. Lemma 3: the information is on the logarithmic measure of T, the conclusion on its Lebesgue measure; the rearrangement goes in the right direction (for given int_T dt/t the smallest |T| is that of an interval at the small end).
   The spheres dB_t(x), |x| < 3/4, t <= 1/16, lie in B_{7/8}, where S is defined and (5.1) holds. The loss is the power C_3 = 10/3 of a logarithm.
6. (F3) needs |u| > 1-s_0 on the ball, r >= eps, distance > sqrt(eps) to the unit sphere, Theta <= (r/eps)^{a_0}: all checked in Step 1 of Section 6; K is fixed before eps_1.
7. Sums over scales in (II): the terms are 2^{-j} times a power of (j+C). There is no factor J ~ L. The decay comes from zeta^{1/2} <= C(eps/r)log(r/eps), against N_j r_j <= C log^C P and energy of a shell <= C log^C P.
8. eps ~ R: eps_1 <= eps/R <= 1/2 is trivial, since log(R/eps) lies between log 2 and log(1/eps_1).
9. (F0), if one prefers to use it in Step 0 of Section 6, is used with R = 1/4 around points of B_{11/16}, and log(1/(4eps)) >= L/2.
10. (III) near dG: Section 7 uses only |Ju| <= e_eps(u) and omega >= 1/log 10 where delta <= 8eps; the estimate there is (F0'). In the interior the balls B_{R_x}(x) stay in G and omega is comparable on them. No regularity of u_eps at dG is used, in Section 10 neither:
    where delta < 2eps only int |d_su|^2 ds and |g| = 1 are used, and the slices t >= e^{k_0}eps are inside the region of (F4).
11. Constants of Sections 4-6, 8, 9 depend only on C_0, s_0, a_0. The constant in (III) and (F0') depends on G through t_*, the metric h_s, diam G, |G|.
12. (F2) is not used at all. (F1) is used as (Mo), which is proved in Section 3. (F3) is used for (6.1) only. (F4) is used in (I), (5.1), Step 5 of Section 6, Lemma 6 and 10.3.
13. Section 9, order of the constants: C_20 comes from Lemma 5 and from the geometry of the cones and does not depend on rho_1; then rho_1; then C_5, c_5, eps_5; then c_10, c_11, c_9, c_21, C_13, c_14, C_16, C_17; then K_0. Before Step F only K_0 >= 12 is used. eps_3 is last.
14. Section 9, (9.4): x is in Bad_1, but the average is over x' in Bad. For x' only the upper bound n(x',tau+log 4) <= (5/2)2^k is needed, which follows from the inclusion of balls. The sets T_k(x) depend on x; this is harmless because (9.4) is integrated in tau
    for fixed x in the third term and for fixed tau in the second term. The shift s_k and the exceptional set are O(log log(1/eps)) and O((log log(1/eps))^2), against |J| >= L/3.
15. Section 9, Lemma 6 needs both centres: only x.grad u and (x-z).grad u small together give d_3u small. If |x'-x| << r the bound degenerates like (|x'-x|/r)^2; Case 2 of the claim replaces it.
16. Section 10, the constant. The proof needs q_0 < 1 in Lemma 9 and the weight (s/t)^{1/2} in the estimate of P: int_0^inf 2e^{-x/2}dx = 4, and Lambda is chosen such that (sup m)/Lambda = 4 Lambda sup(m/r^2). Computed: sup m = 1/pi, sup(m/r^2) = 16/(9 pi^3), Lambda = 3pi/8, constant 8/(3pi) = 0.8488.
    I checked the mass of m, the two degrees and the two logarithmic slopes also numerically. All other terms of the energy of U carry no factor k, or a factor k with a^V or with energies of v, or the factor k e^{-k}.
17. Section 10, a^V: the term k a^V(k) (cores of u on the slice, where |grad u| ~ 1/eps) is not small for a single t. It is small after summation, by (F0) in Whitney balls: (ii) of 10.4. Here (F0) is really used.
18. Section 10, W is finite for each eps, so it may be absorbed; k_0 is fixed after eta, gamma, t_0, and eps_G after k_0.
19. No circularity: Section 9 uses (I), (4.3), Lemmas 1-3, (Mo), (St), (F4), not Section 6; 9.4(b) uses Section 6 with Step 0 from Proposition 7; Section 10 uses (F0) in balls and Lemma 1; Section 7 uses (II) and (F0').
(END OF PART 5, END OF BLIND.md)
