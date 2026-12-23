# ADDENDA to P181/CONSTRUCTOR.md (state 930e71ab..., frozen as audit/CONSTRUCTOR-frozen-1751.md)

The frozen text is not changed. (Between 17:56 and 17:59 UTC the file CONSTRUCTOR.md had a version cc71851f... with addendum A1 inside; it is back at the frozen state.)

## A1 (22 December 2026, 17:56 UTC). SIMPLIFICATION: a short proof of Theorem C. CLAIM, not audited

It replaces Step 7 from "S_m := ..." on, the whole of Step 8, regular scales and Lemma 9. It does not use [BOS, Thm 1.5]. It uses Lemmas 6, 7, 8, (7.1), (7.2) of the frozen text, the maximal theorem in L^{4/3},
and [BOS, Prop 2.3, Prop 2.5, Thm 2.7]; [BOS, Thm 1.1] only for E < eps^{1/2} k, as in (7.1). The result (Proposition 9) is stronger than (7.4): it is the strong type estimate behind it.
Notation of Part II: R = 1, k = log(1/eps), E = E_eps(u;B_1), e = e_eps(u), Theta(x,r) = r^{-1}E_eps(u;B_r(x)), N(x,r) = Theta(x,r)/k, rho_a = eps^{1/4}, rho_b = eps^{1/8}, V_0 = {|u| <= 1-s0},
S = {x in B_{1/2} : dist(x,V_0) < rho_a/2}, eps <= eps_0 (absolute).

### Repulsion in the mean, and the proof of Theorem C

Proposition 9. If E >= eps^{1/2} k, then  int_{B_{9/16}} N(y,2rho_b) e(y) dy <= C E.
(Meaning: the mean number of vortex lines within distance eps^{1/8} of a line is bounded. N lines that stay together would have energy N^2 k per length.)
Proof. p := 3/2.  mu := k^{-1} e 1_{B_{5/8}} dx.  t_j := 2^{-j}/32 for j = -1,0,...,J, J := largest j with t_j >= 2rho_b; J+1 >= k/8 for eps small.
A_j(x) := t_j^{-2} mu(B_{t_j}(x)),  A^* := max_{-1<=j<=J} A_j.
(a) int A^{*2} dx <= C E.  A_j(x) = 0 for |x| >= 11/16 (t_j <= 1/16). Let |x| < 11/16, t = t_j. For a.e. r in (t,2t) Lemmas 6 and 7 give
    E_eps(u;B_t(x)) <= E_eps(u;B_r(x)) <= C k r ( r^{p-2} int_{dB_r(x)} |grad u|^p )^{1/p} + C eps int_{dB_r(x)} e.
  Mean over r in (t,2t), Jensen, B_{2t}(x) in B_{13/16}, Lemma 8:  E_eps(u;B_t(x)) <= C k t ( t^{p-3} int_{B_{2t}(x)} |grad u|^p )^{1/p} + C (eps/t) k^2. Divide by k t^2:
    A_j(x) <= C ( t^{-3} int_{B_{2t}(x)} |grad u|^p )^{1/p} + C eps k t^{-3} <= C ( Max f (x) )^{1/p} + C eps^{1/2},   f := |grad u|^p 1_{B_{7/8}}, Max = Hardy-Littlewood maximal function
  (eps k t^{-3} <= eps^{5/8} k <= eps^{1/2}). Max is bounded on L^{2/p}, 2/p = 4/3 > 1. So int A^{*2} <= C int_{B_{7/8}} |grad u|^2 + C eps <= C E.
(b) Q := sum_{j=-1}^{J} int A_j^2 dx satisfies Q <= C int A^{*2} dx.  (Muckenhoupt-Wheeden / Wolff.)  Let q_j := (mu x mu){(y,y') : |y-y'| < t_j}.
  (b1) int A_j^2 dx = t_j^{-4} int int |B_{t_j}(y) cap B_{t_j}(y')| dmu dmu >= c q_j/t_j, because for |y-y'| < t_j the intersection contains the ball of radius t_j/2 around the midpoint.
  (b2) For 0<=i<=j: int A_i A_j dx = t_i^{-2} t_j^{-2} int int |B_{t_i}(y) cap B_{t_j}(y')| dmu dmu <= C t_i^{-2} t_j q_{i-1}  (t_i+t_j <= t_{i-1}). Sum over j>=i: <= C q_{i-1}/t_i <= C int A_{i-1}^2.
  So int ( sum_{j=0}^{J} A_j )^2 <= 2 sum_{0<=i<=j<=J} int A_i A_j <= C Q, and Q <= int A^{*2} + int A^* sum_{j>=0} A_j <= int A^{*2} + (int A^{*2})^{1/2} (CQ)^{1/2}. Q is finite, so Q <= C int A^{*2}.
(c) For y in B_{9/16} and 0<=j<=J: B_{t_j}(y) in B_{5/8}, so mu(B_{t_j}(y))/t_j = N(y,t_j) >= N(y,2rho_b) (monotonicity). By (b1), sum_{j=0}^J int_{B_{9/16}} N(y,t_j) dmu(y) <= sum_j q_j/t_j <= C Q <= C E.
  The left side is >= (J+1) k^{-1} int_{B_{9/16}} N(y,2rho_b) e dy >= (1/8) int_{B_{9/16}} N(y,2rho_b) e dy. QED

Proof of Theorem C. By (7.1) only int_S V is left, and E >= eps^{1/2} k. Let x in S. By (7.2) int_{rho_a}^{rho_b} (r Theta'/Theta) dr/r = log( N(x,rho_b)/N(x,rho_a) ) <= N(x,rho_b)/eta_1, and int_{rho_a}^{rho_b} dr/r = k/8.
So some r = r(x) in (rho_a,rho_b) has r Theta'(r) <= (8/(k eta_1)) N(x,rho_b) Theta(r). With r Theta' >= (2/r) int_{B_r(x)} V and N(x,rho_b) <= 2 N(y,2rho_b) for |y-x| < rho_b:
    int_{B_r(x)} V <= (C/k) N(x,rho_b) E_eps(u;B_r(x)) <= (C/k) int_{B_r(x)} N(y,2rho_b) e(y) dy.
Besicovitch's covering theorem and Proposition 9: int_S V <= (C/k) int_{B_{9/16}} N(y,2rho_b) e dy <= C E/k. QED

## A2 (17:55 UTC). Corrections of the text outside the proofs (no proof is concerned)

- "Confidence of the constructor ... after one complete rereading as a referee": when that line was written (17:45 UTC) the rereading was complete only up to Step 4b. It was completed at 17:55 UTC, without a finding.
- Sanity check 2: the number 0.67 is the sum of the two main terms of Step 4 divided by the energy, for the far field phi = 2 arccot(x/z) of a line near the wall: (pi/2 + 8 al^2 pi log 2)/(2 pi) = 0.6714
  (code/profile.py, .out; before, it was only computed by hand). For this configuration (4.1) with q = 0.99 fails for s/s_0 > 342, and (3.2) alone for s/s_0 > 1.53 up to lower order terms.
- Weak point (c): with [BOS, (1.6)] instead of Thm 1.5 one also needs rho_J >= C_3 k^2 rho_b, and the overlap is <= C(n + 1 + log log(2+N)); the result nu_m <= C (m+1) 2^{-m} E stays right. With A1 this remark is not needed.
- [BOS, Thm 1.1, 1.5, 2.7, Prop 2.3, 2.5] were compared once more with the text of the paper at 17:49 UTC: they are quoted correctly (in (2.8) the integrand is (1-|u|^2)^2/(2 eps^2) = 2V).

## A3 (17:56 UTC). Corollary

With Claim B of [OP4]: e_eps := min E_eps satisfies 0 <= e_eps - e_{2 eps} <= 3 int_G V_{2eps}(u_{2eps}) <= C_G (1+||g||^2) for ALL eps in (0,1/2). (Known before: only in the mean over log(1/eps).)

## A4 (22 December 2026, 18:07-18:21 UTC). Second hostile rereading of Part I (Theorem B), and a numerical test. NO ERROR FOUND

(i) Rereading. Every line of Steps 1-5 of the frozen text was derived again, without the first notes. No error. Remarks for the paper (no change of the proof):
- (2.5): the implicit constant is 1/max(s_*, log(d/eps)) <= 1.56/log(2+d/eps) for s_* >= 1.
- (3.1): the relative error of 1 - cos is O(th/eta), so th has to be small compared with eta. The order of choice in (4e) (eta, then th and dl, then C_*, then h_2) is the right one; C_* must also give 1/C_* < dist(supp rho, S^1)/2.
- 3.3 (i): |u~| <= 3, not <= 1, in the layer; so V(u~) <= C (1-|u~|)^2/eps^2 uses (1+|u~|)^2 <= 16. The competitor need not have modulus <= 1.
- (4b): F_1(arg .) is a Lipschitz function on the circle |zeta| = 1-4th, because F_1 vanishes near 0 and 2 pi. This is what the estimate of |f(be)-f(al)| uses.
- Step 1 uses only interior regularity; no regularity of u at dG is needed.
- Nothing in Steps 1-5 uses N = 3: all estimates are pointwise in y and one-dimensional in z.

(ii) Test (code/strip_test.py, .out; 1 core). Cross-section (R/2Z) x [0,1], flat walls, data exp(pi i x) on z = 0 and 1 on z = 1; one vortex line is forced and runs at height 0.174 above the wall z = 0. Minimizers of the discrete energy (L-BFGS,
gradient < 1e-7), eps = 0.02 and 0.01, grid eps/4. By slicing they are minimizers in three dimensions, per unit length. v_0(x,z) := g(x), so U has the trace 1 and Y(h) = (pi^2/2) 2h.
- Flux identity of Step 1: T(h) = -0.20 for all h, up to a grid error of 0.2 near the core, where X'(h) reaches 103 (eps = 0.02) and 199 (eps = 0.01).
- (3.2): for 12 pairs (h,eps), h between 0.12 and 0.42, h/eps between 9 and 42, the competitor u~_a of 3.3 was computed for 96 values of a (density rho). X(h) <= min_a E(u~_a;G_h) in every case. The average over a minus the main terms
  k_h {...}, divided by m/h + hD + Y + (layer term), lies between 0.29 and 0.58 for both eps: no growth with k_h. So the main terms of (3.2) are right, including the constants.
- (4.1) with C_* = 5, q = 0.99: Z(h_1) - 0.99 X(h_1) is negative for all h_1; Z/X <= 0.6.
- int V per unit length: 1.0010 (pi/2) and 0.9979 (pi/2).
