# P178 = Open Problem 1 of Bourgain-Brezis-Mironescu: positive answer for all data g in H^{1/2}

Curated by Paata Ivanisvili

Constructor: worker "fresh eyes scout" (scout-dispersive), 22 December 2026, begun 17:53 UTC. CLAIM until audited. It depends on P181/CONSTRUCTOR.md (state 930e71ab..., also a claim in audit).

## 0. Statement

G in R^3 bounded domain with smooth boundary, g in H^{1/2}(dG;S^1), ||g||^2 := int_G |grad w|^2, w = harmonic extension of g, d(x) = dist(x,dG).
e = e_eps(u) = |grad u|^2/2 + V,  V = V_eps(u) = (1-|u|^2)^2/(4 eps^2),  zeta := 1-|u|^2,  |Ju| := ( sum_{i<j} |u_{x_i} ^ u_{x_j}|^2 )^{1/2}.  u_eps = any minimizer of E_eps(.;G) in H^1_g(G;R^2).

**MAIN THEOREM.** There is C_G, depending only on G, such that for all g in H^{1/2}(dG;S^1), all eps in (0,1), all minimizers u_eps:
      int_G |J u_eps| dx <= int_G zeta^{1/2} |grad u_eps|^2 dx <= C_G (1 + ||g||^2).
In particular int_G |u_{x_i} ^ u_{x_j}| <= C for all i,j as eps -> 0: OP 1 (Publ. Math. IHES 99 (2004), p. 100) has a positive answer.

**THEOREM D (interior, minimizers).** There is an absolute constant C: if 0 < eps <= R/2, u in H^1(B_R;R^2), |u| <= 1, minimizes E_eps(.;B_R) for its trace on dB_R, then
      int_{B_{R/2}} zeta^{1/2} |grad u|^2 dx <= C E_eps(u;B_R) / log(R/eps).

Used from P181/CONSTRUCTOR.md: Theorem B (int_G e/log(2+d/eps) <= C_G(1+||g||^2)); Theorem C (int_{B_{R/2}} V <= C E_eps(u;B_R)/log(R/eps)); Lemma 8 (which rests on Lemmas 6 and 7):
  (L8) if u is as in Theorem D with R = 1 and eps <= eps_0 (absolute), then E_eps(u;B_{7/8}) <= C log(1/eps)^2.      (No assumption on the trace.)
Used from [BOS] = Bethuel-Orlandi-Smets, Ann. SNS Pisa (5) 4 (2005) 319-355 (refereed; text in P181/refs): monotonicity (Prop 2.5): Theta(x,r) := r^{-1} E_eps(u;B_r(x)) is nondecreasing in r;
  Prop 2.3 (with Thm 2.1): if {|u| <= 1-s0} does not meet B_r(y), r >= eps, dist(y,boundary) > sqrt(eps), Theta(y,r) <= (r/eps)^{a0}, then V(y) <= C (eps^2/r^4) (1+Theta(y,r))^2.  s0, a0 > 0 absolute.
Used from the earlier paper of the project (sheet P178, audited; both are reproved in Step 6): the pointwise bound of |Ju| and the identity for zeta^{1/2}.

Idea. Near a point of the vorticity set the integrand zeta^{1/2}|grad u|^2 decays like 2^{-i} |grad u|^2 at distance 2^i eps. The energy in B(x,2^i eps) is at most i^2 2^i eps (this is (L8) at that scale; no logarithm of
1/eps enters). So one needs that the number of balls of radius 2^i eps that cover the vorticity set is smaller than the number of eps-balls by a factor 2^{-c i}. This holds because the vorticity set is not isolated at any scale
(Lemma 1): a sphere that does not meet it bounds the energy inside without logarithm, and too many such spheres would make Theta grow like a power of the radius.

Conventions for Steps 1-5. R = 1 (scaling), k := log(1/eps), E := E_eps(u;B_1), C, c > 0 absolute. For eps in (eps_0,1/2] Theorem D is trivial, since zeta^{1/2}|grad u|^2 <= 2e. So eps <= eps_0, eps_0 as small as needed.
u is smooth in the open ball, |grad u| <= C/eps in B_{1-eps}. s1 := min(s0, 1/10), V_1 := {x in B_1 : |u(x)| <= 1-s1} (relatively closed; it contains {|u| <= 1-s0}).

## Step 1. Two facts at every scale

(1.1) For x in B_{3/4} and C_6 eps <= t <= 1/5:  Theta(x,t) <= C log(t/eps)^2.
  Proof. (L8) for y -> u(x + R y), R := 8t/7, with eps/R in place of eps; B_R(x) in B_1, and eps/R <= eps_0 if C_6 is large.
(1.2) For x in V_1 cap B_{7/8}:  int_{B_eps(x)} V >= c_4 eps.
  Proof. |grad u| <= C/eps, so |u| <= 1-s1/2 in B_{c eps}(x), and there V >= c/eps^2.

## Step 2. The vorticity set is not isolated at any scale

LEMMA 1. There are absolute constants i_0 and c_5 > 0: if x in V_1 cap B_{11/16}, i >= i_0 is an integer and r := 2^i eps <= 1/32, then  int_{B_{2r}(x)} V >= c_5 2^{i/4} eps.
Proof. F(t) := E_eps(u;B_t(x)), Theta(t) := F(t)/t. F is C^1 with F'(t) = int_{dB_t(x)} e, and F(t) > 0 for t >= eps by (1.2). Let
      GOOD := { t in (C_5 eps, r) : dB_t(x) does not meet V_1 }     (open; C_5 absolute, chosen below).
 (a) For t in GOOD:  F(t) <= (2/3) t F'(t).
  On dB_t(x) (take x = 0) |u| > 1-s1 >= 9/10, and the sphere is simply connected: u = rho e^{i phi} with smooth functions rho, phi on dB_t. Let Phi be the harmonic extension of phi to B_t. With t' := t-eps, om := y/|y|, lam := (|y|-t')/eps let
      v(y) := exp(i Phi(t y/t')) for |y| <= t',      v(y) := (1-lam+lam rho(t om)) e^{i phi(t om)} for t' <= |y| <= t.
  v is Lipschitz and v = u on dB_t. So F(t) <= E_eps(v;B_t). In spherical harmonics phi = sum_l phi_l: int_{B_t}|grad Phi|^2 = sum_l (l/t) |phi_l|^2 and int_{dB_t}|grad_tau phi|^2 = sum_l (l(l+1)/t^2)|phi_l|^2, so
      (1/2) int_{B_{t'}} |grad v|^2 <= (1/2) int_{B_t} |grad Phi|^2 <= (t/4) int_{dB_t} |grad_tau phi|^2 <= (t/4)(9/10)^{-2} int_{dB_t} |grad_tau u|^2 <= (t/2)(100/81) F'(t) <= 0.618 t F'(t).
  In t' < |y| < t: |d_r v| <= (1-rho)/eps with (1-rho)^2/eps^2 <= 4V(u), |grad_tau v| <= C|grad_tau u|, V(v) <= V(u), all at the point t om. So the shell costs <= C eps F'(t) <= 0.04 t F'(t) if C_5 is large. QED (a)
 (b) By (a), (log Theta)' = F'/F - 1/t >= 1/(2t) on GOOD, and (log Theta)' >= 0 everywhere (monotonicity). By (1.1) Theta(r) <= C i^2 (i_0 large), and by (1.2) Theta(C_5 eps) >= c_4/C_5. Hence
      (1/2) int_GOOD dt/t <= log( Theta(r)/Theta(C_5 eps) ) <= 2 log i + C.
  Since int_{C_5 eps}^r dt/t = i log 2 - log C_5, the complement BAD := (C_5 eps, r) minus GOOD has int_BAD dt/t >= i log 2 - 4 log i - C >= (i/2) log 2 for i >= i_0. The part of BAD below 2^{i/4} eps contributes at most (i/4) log 2. So
      | BAD cap (2^{i/4} eps, r) | >= 2^{i/4} eps (i/4) log 2 >= 2^{i/4} eps     (i >= 6).
 (c) If t in BAD there is z in V_1 with |z-x| = t. Take a maximal family z_1,...,z_M in V_1 cap B_r(x) with disjoint balls B_eps(z_l). Then BAD is covered by the M intervals of length 4 eps around |z_l-x|, so M >= 2^{i/4}/4.
  By (1.2) int_{B_{2r}(x)} V >= sum_l int_{B_eps(z_l)} V >= (c_4/4) 2^{i/4} eps. QED

## Step 3. Decay of zeta away from the vorticity set

For y in B_{1/2} let D(y) := dist(y,V_1) (infinity if V_1 is empty).
(3.1) If i >= i_1 (absolute), 2^i eps <= 1/64 and D(y) >= 2^i eps, then zeta(y)^{1/2} <= C i 2^{-i}.
  Proof. Prop 2.3 of [BOS] with r = 2^i eps: B_r(y) does not meet V_1, and Theta(y,r) <= C i^2 <= 2^{a0 i} by (1.1). So V(y) <= C eps^2 (2^i eps)^{-4} i^4, i.e. zeta(y) = 2 eps V(y)^{1/2} <= C 2^{-2i} i^2.

## Step 4. Summation

i_2 := max(i_0,i_1,6, log_2 C_6 + 1).  I := largest integer with 2^I eps <= 1/64.  Y_low := {y in B_{1/2}: D(y) < 2^{i_2} eps},  Y_i := {y in B_{1/2}: 2^i eps <= D(y) < 2^{i+1} eps} (i_2 <= i <= I),
Y_far := {y in B_{1/2}: D(y) >= 2^{I+1} eps}.
(4.1) int_{Y_i} zeta^{1/2}|grad u|^2 <= C i^3 2^{-i/4} int_{B_{5/8}} V.
  Proof. Let x_1,...,x_L be a maximal family in V_1 cap B_{9/16} with disjoint balls B(x_l,2^{i+1}eps). For y in Y_i there is z in V_1 with |y-z| < 2^{i+1}eps <= 1/32, so z in B_{9/16}, and |z-x_l| < 2^{i+2} eps for some l.
  So Y_i is covered by the balls B(x_l, 6*2^i eps). By (3.1) and (1.1) (6*2^i eps <= 6/64 < 1/5):
      int_{Y_i} zeta^{1/2}|grad u|^2 <= C i 2^{-i} sum_l 2 E_eps(u;B(x_l,6*2^i eps)) <= C i 2^{-i} L 2^i eps i^2 = C i^3 eps L.
  Lemma 1 with r = 2^i eps: each of the L disjoint balls B(x_l,2^{i+1}eps), contained in B_{5/8}, has int V >= c_5 2^{i/4} eps. So eps L <= C 2^{-i/4} int_{B_{5/8}} V.
(4.2) int_{Y_low} zeta^{1/2}|grad u|^2 <= C int_{B_{5/8}} V.
  Proof. As before with disjoint balls B_eps(x_l), x_l in V_1 cap B_{9/16}: by (1.2) their number is <= C eps^{-1} int_{B_{5/8}}V, and Y_low is covered by the B(x_l,(2^{i_2}+2)eps). So |Y_low| <= C eps^2 int_{B_{5/8}}V; and zeta^{1/2}|grad u|^2 <= C/eps^2.
(4.3) int_{Y_far} zeta^{1/2}|grad u|^2 <= C E/k.   Proof. (3.1) with i = I: zeta^{1/2} <= C I 2^{-I} <= C k eps on Y_far, and k eps <= 1/k.
Sum: sum_i i^3 2^{-i/4} < infinity. So
(4.4) int_{B_{1/2}} zeta^{1/2}|grad u|^2 <= C int_{B_{5/8}} V + C E/k.

## Step 5. Proof of Theorem D

Cover B_{5/8} by finitely many (an absolute number) balls B_{3/16}(x), x in B_{5/8}; B_{3/8}(x) in B_1. Theorem C in B_{3/8}(x): int_{B_{3/16}(x)} V <= C E/log(3/(8 eps)) <= C E/k. With (4.4) this is Theorem D. QED

## Step 6. Proof of the Main Theorem

(6.1) int_G zeta^{1/2}|grad u_eps|^2 <= C_G int_G e_eps(u_eps)/log(2+d/eps) dx <= C_G (1+||g||^2).
  Proof. As in Part III of P181: cover {d >= 4 eps} by balls B(x_i,r_i/2), r_i = d(x_i)/2 >= 2 eps, such that the B(x_i,r_i) have bounded overlap. On B(x_i,r_i): d <= 3 r_i, log(2+d/eps) <= C log(r_i/eps). Theorem D in B(x_i,r_i), sum over i.
  Where d < 4 eps: zeta^{1/2}|grad u|^2 <= 2e <= C e/log(2+d/eps). The last inequality is Theorem B.
(6.2) |Ju| <= (1/2) zeta^{1/2}|grad u|^2 + (1/8) zeta^{-1/2}|grad zeta|^2 a.e. (read 0 for the last term where zeta = 0; |u| <= 1).
  Proof. Where u != 0 write u = rho e^{i phi} locally, a := |grad rho|, b := rho|grad phi|. Then |Ju| <= ab, |grad u|^2 = a^2+b^2, |grad zeta|^2 = 4 rho^2 a^2 = 4(1-zeta)a^2, and the right side is (1/2)zeta^{1/2} b^2 + (1/2) zeta^{-1/2} a^2 >= ab
  for zeta > 0. Almost everywhere on {zeta = 0} grad rho = 0, so Ju = 0; almost everywhere on {u = 0} grad u = 0.
(6.3) int_G zeta^{-1/2}|grad zeta|^2 <= 4 int_G zeta^{1/2}|grad u|^2.
  Proof. zeta in H^1_0(G) cap L^infty, because |g| = 1. For h in H^1_0 cap L^infty test the equation -Lap u = eps^{-2} zeta u with u h in H^1_0: int |grad u|^2 h - (1/2) int grad zeta . grad h = eps^{-2} int |u|^2 zeta h.
  With h := (zeta+tau)^{1/2} - tau^{1/2} in [0,zeta^{1/2}], tau > 0: (1/2) int (zeta+tau)^{-1/2}|grad zeta|^2 = int grad zeta . grad h <= 2 int |grad u|^2 h <= 2 int zeta^{1/2}|grad u|^2. Let tau -> 0.
(6.2), (6.3): int_G |Ju_eps| <= (1/2 + 1/2) int_G zeta^{1/2}|grad u_eps|^2. With (6.1) this proves the Main Theorem. QED

---------------------------------------------------------------------------------------------------------------------------
# What was known, what is new, what stays open

Known (sheet P178): OP 1 for axial data on solids of revolution, for two singular points on strictly convex domains, for these data times e^{i phi}, and (remark on the sheet) for Sandier's data if the minimal connection is unique; (6.2), (6.3); that
eps int_K |grad u_eps|^3 <= C is enough in the interior. Not known there: any bound for general data. The bound C (log 1/eps)^{1/2} for general data is trivial by Cauchy-Schwarz and P181.
New: Theorem D, Lemma 1, the Main Theorem.
Literature (three web searches on 22 December 2026, 18:01-18:03 UTC, and the searches recorded on the sheet, 5 and 22 December): no paper on OP 1 found. The wording of OP 1 was compared with the full text of [BBM, Sec. 10].
Bethuel-Orlandi-Smets, C. R. Acad. Sci. Paris 337 (2003) 381-385, answer OP 3 (a bound of int Ju . phi by the W^{1,3} norm of phi); they recall that for general maps with E_eps <= M log(1/eps) there is NO uniform L^1 bound
of the Jacobian, and they find maps v_eps near u_eps with bounded Jacobians. So some use of minimality (or of the equation) is necessary. Canevari-Fu-Wang arXiv:2606.27691 (2026) do not treat Jacobians of u_eps (full text searched)
and assume that the fundamental group of the vacuum manifold is finite (their (H1)), so S^1 is excluded.
With OP 3 and the first part of OP 2 (Bethuel-Orlandi-Smets), the second part of OP 2 (sheet P179) and OP 4 (P181, in audit), this would be the last of the four problems of [BBM, Sec. 10].
Open: solutions that are not minimizers; dimension N >= 4; the limit of int_G |Ju_eps|.

# Sanity checks

0. code/checks.py, .out: (6.2) on 10^6 random values; the identity behind (6.3) for the radial vortex, (1/2)B + 2D = 2A: 2.13866 = 2.13866; per unit length int zeta^{1/2}|grad u|^2 = 6.72, int |Ju| = 3.1416 (exact: pi), int V = 1.5708 (limit pi/2);
   zeta^{1/2} r/eps -> 1 away from the core, as in (3.1).
1. One straight vortex line, distance r from the core: zeta^{1/2}|grad u|^2 = about eps/r^3; the integral per unit length is O(1), and E/k = pi: Theorem D has the right order. Lemma 1: int_{B_{2r}(x)}V = about r = 2^i eps, more than 2^{i/4} eps.
2. No vortices, |grad phi| = lam: zeta^{1/2}|grad u|^2 = about eps lam^3 against lam^2/k: right as long as lam <= 1/(eps k); (L8) gives lam <= C k for minimizers.
3. Minimality is needed: u = tanh(x_1/(sqrt2 eps)) is a solution with zeta^{1/2}|grad u|^2 of total mass about 1/eps = E. It violates (L8), so it is not a minimizer.
4. An isolated tiny piece of vorticity in B_r(x) (a small ring, a pair of points of dB_r joined by a short line): then most spheres dB_t do not meet V_1, and (a) says that Theta grows at least like t^{1/2}. A small vortex ring in the strong field of other
   lines is excluded only up to size 2^i eps with 2^{i/2} <= C i^2, i.e. up to an absolute multiple of eps; this is what the proof needs.

# Weak points for an auditor

(a) (L8) is used at EVERY scale t >= C_6 eps, not only at scale 1: Lemma 8 of P181 has no hypothesis on the trace or on the energy; check its proof (P181, Lemmas 6, 7, 8) once more with this in mind. (b) Lemma 1 (a): the constant 0.618 + 0.04 < 2/3 < 1
(any constant < 1 is enough); the use of minimality in B_t(x). (c) (3.1): the hypothesis Theta(y,r) <= (r/eps)^{a0} of [BOS, Thm 2.1]. (d) The covering in (4.1): the balls are centered in V_1, not in Y_i.
(e) Everything depends on Theorems B and C of P181; for Theorem C either proof will do (frozen text, or P181/ADDENDA.md, A1).

Confidence of the constructor: about 95 % for the step from P181 to this theorem (one complete rereading as a referee, 18:01-18:02 UTC, no finding); in total not more than the confidence in P181 (about 90 %). Nobody else has checked anything yet.
