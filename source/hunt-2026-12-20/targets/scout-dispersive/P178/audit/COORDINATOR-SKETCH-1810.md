# P178 = Open Problem 1 of Bourgain-Brezis-Mironescu: sketch of a complete positive answer (coordinator, 18:10 UTC, 22 December 2026). UNCHECKED SKETCH

Notation and lemmas of P181/CONSTRUCTOR.md (frozen 930e71ab) and P181/ADDENDA.md A1. k = log(1/eps), R = 1, u minimizer in B_1, |u| <= 1, zeta = 1-|u|^2,
V_0 = {|u| <= 1-s0}, Theta(x,r) = r^{-1}E(u;B_r(x)), Ju = the 2x2 minors of grad u.

THEOREM J (interior, minimizers). int_{B_{1/2}} |Ju| <= C E/k.   (Scaled: int_{B_{R/2}} |Ju| <= C E(u;B_R)/log(R/eps), eps <= R/2.)
COROLLARY (OP 1). int_G |Ju_eps| <= C_G (1+||g||^2) for all g in H^{1/2}(dG;S^1), all eps in (0,1), all minimizers.
  (Theorem B, the covering of Part III; for d < 4 eps use |Ju| <= |grad u|^2/2 <= C e/log(2+d/eps); for R/eps bounded the theorem is trivial.)

## 1. Key fact: at EVERY scale the density is at most log^2
Lemma 8, scaled: if B_{2r}(y) is in B_1 and r >= eps, then Theta(y,r) <= C (1+log(r/eps))^2.   (1)
(Minimality on B_{2r}(y). For r <= eps/eps_0 use |grad u| <= C/eps.) So close to the cores the energy density is only polylogarithmic in K = r/eps, not in 1/eps.

## 2. Shells around the cores
For K = 2^i let R_K = {x in B_{1/2}: K eps <= dist(x,V_0) < 2K eps}, L = 1+log K. For K >= K_1 and x in R_K: |u| > 1-s0 in B_{K eps}(x) and Theta(x,K eps) <= C L^2 <= K^{a0}. So by
[BOS, Thm 2.1] (and the pointwise gradient bound in their Appendix, or elliptic estimates) in B_{K eps/2}(x):
   |grad u|^2 <= S := C (K eps)^{-2} L^2,   zeta <= C eps^2 S = C K^{-2}L^2,   |grad zeta| <= C eps S,   |Ju| <= C |grad|u|| |grad phi| <= C eps S^{3/2} = C eps (K eps)^{-3} L^3.   (2)
(|grad zeta|: equation -eps^2 Lap zeta + 2|u|^2 zeta = 2 eps^2 |grad u|^2 at scale eps. If one wants to avoid it: |Ju| <= |grad zeta||grad u|/2, Cauchy-Schwarz, and Caccioppoli for zeta.)
Let M_K = maximal number of points of V_0 cap B_{9/16} with mutual distances >= 2K eps. Then |R_K| <= C M_K (K eps)^3, so
   int_{R_K} |Ju| <= C eps^{-2} K^{-3} L^3 M_K (K eps)^3 = C M_K eps L^3.   (3)
For K < K_1 (and in {dist(.,V_0) < K_1 eps}): |Ju| <= C eps^{-2} and the volume is <= C M_1 eps^3, so the integral is <= C M_1 eps.
A point y of V_0 has int_{B_eps(y)} V >= c eps; so M_1 eps <= C int_{B_{5/8}} V <= C E/k by Theorem C (covering). With only M_K <= M_1 one gets already int |Ju| <= C (log k)^4 E/k.
Far region dist(x,V_0) >= eps^{1/4}/2: Theta <= C k^2, |Ju| <= C eps (eps^{1/4})^{-3} k^3 <= eps^{1/8} <= E/k if E >= eps^{1/8} k. If E < eps^{1/8}k there is no core in B_{7/8} and |Ju| <= C eps E^{3/2} <= E/k.

## 3. Lemma L: a minimizer has many core points near a core point
LEMMA L. There are absolute K_0, c > 0: if B_{2r}(x_0) is in B_1, r = K eps, K >= K_0, |u(x_0)| <= 1-s0, then V_0 cap B_r(x_0) contains at least K^{1/2} points with mutual distances >= eps; so
   int_{B_{2r}(x_0)} V >= c K^{1/2} eps.
(True order: K eps. Any positive power of K, even a high power of log K, is enough.)
With Lemma L and disjoint balls (radius K eps around a maximal family with distances >= 4K eps, say): M_K K^{1/2} eps <= C int_{B_{5/8}} V <= C E/k. Then (3) gives
   sum_{K=2^i} int_{R_K} |Ju| <= C (E/k) sum_K K^{-1/2}(1+log K)^3 <= C E/k.  QED (Theorem J)

Proof of Lemma L (by contradiction; Lam := log K; all balls inside B_{3r/2}(x_0), so by (1) Theta <= C Lam^2 there). Suppose V_0 cap B_r(x_0) is covered by n <= K^{1/2} balls B(y_l,eps).
 a. Let K' = K^{1/4}. Take the balls B(y_l,K' eps), merge them (sum of radii <= n K' eps) and let them grow by a common factor t in [1,e] with merging (Jerrard, Sandier): the sum of the radii is <= e n K' eps << r,
    and for some t:  sum_l rad_l int_{dB_l(t)} e <= C E(u; union of B_l(e)) <= C n K' eps Lam^2.
    The balls B_l := B_l(t) are disjoint and contain V_0 cap B_r(x_0) with a margin K' eps.
 b. Choose s in (r/2,3r/4) such that dB_s(x_0) meets no ball B_l(e) and int_{dB_s} e <= (C/r) E(u;B_r(x_0)) <= C Lam^2. The set B_s minus the balls B_l is simply connected (a ball in R^3 minus finitely many disjoint
    closed balls), and |u| >= 1-s0 there: u = rho e^{i phi} with a single-valued phi. NO topological obstruction is left: this is the point where dimension 3 and "few cores" enter.
 c. phi^ := phi outside the balls B_l, harmonic extension inside: sum_l int_{B_l} |grad phi^|^2 <= C sum_l rad_l int_{dB_l} |grad_tau phi|^2 <= C n K' eps Lam^2.
 d. phi_1 := harmonic extension of phi|_{dB_s} to B_s. Competitor u_1 = rho_1 e^{i phi_1}, rho_1 = rho on dB_s, = 1 for |y| < s-eps, linear between. Minimality:
       E(u;B_s) <= (1/2) int |grad phi_1|^2 + C eps int_{dB_s} e <= (1/2) int_{B_s} |grad phi_1|^2 + C eps Lam^2.
 e. Lower bound. Outside the balls B_l: dist(.,V_0) >= (K'-1) eps, so zeta <= C K'^{-2} Lam^2 by [BOS, Thm 2.1] and (1). So
       E(u;B_s) >= (1/2) int_{B_s} |grad phi^|^2 - C n K' eps Lam^2 - C K'^{-2} Lam^2 E(u;B_s) + int_{B_s minus balls} (|grad rho|^2/2 + V),
    and int |grad phi^|^2 = int |grad phi_1|^2 + int |grad(phi^ - phi_1)|^2. Together
       int |grad(phi^-phi_1)|^2 + int_{B_s minus balls} (|grad rho|^2 + V) <= ERR := C ( n K' eps Lam^2 + K'^{-2} Lam^4 r + eps Lam^2 ).
 f. Decay: for 0 < th < 1/2:  E(u;B_{th s}) <= C th^3 int_{B_s} |grad phi_1|^2 + C ERR + sum_l E(u;B_l), and int_{B_s} |grad phi_1|^2 <= int |grad phi^|^2 <= C Lam^2 r. So
       Theta(x_0, th s) <= C th^2 Lam^2 + C ERR/(th r) <= C + C Lam^5 ( K^{1/2+1/4-1} + K^{-1/2} )   for th = 1/Lam.   So Theta(x_0,th s) <= 2C for K >= K_0.
 g. Clearing-out [BOS, Thm 2.7] at x_0: Theta(x_0, th s) >= eta_0 log(th s/eps) >= (eta_0/2) log K. Contradiction for K >= K_0. QED

## 4. To check
(i) (2): exact statements in [BOS, Appendix] (Thm A.1-A.2, Prop A.4) under Theta <= (r/eps)^{a0}; the constant K_1. (ii) growth and merging of balls that touch dB_s; B_l inside B_s. (iii) phi^ is in H^1(B_s), traces on dB_l.
(iv) c needs |grad_tau phi| <= C |grad u| on dB_l (|u| >= 1-s0 there: the spheres dB_l(t) have distance >= (K'-1) eps from V_0). (v) M_K, disjoint balls and B_{5/8}. (vi) Is anything wrong for vortex rings of radius
K eps? (A minimizer has no small rings: Lemma L also gives that.) (vii) the corollary near dG and for bounded R/eps.
