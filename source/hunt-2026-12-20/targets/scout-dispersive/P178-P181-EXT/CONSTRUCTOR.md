# Open Problems 1 and 4 of Bourgain-Brezis-Mironescu: all dimensions, weights, and the limit eps -> 0

Curated by Paata Ivanisvili

Constructor: worker "fresh eyes scout" (scout-dispersive), 22 December 2026, begun 18:24 UTC. CLAIM until audited.
It continues P181/CONSTRUCTOR.md (state 930e71ab..., with ADDENDA A1, A4) and P178/CONSTRUCTOR.md (state b159913a...). Those texts are for N = 3 and do not depend on this one.

## 0. Statements

N >= 2, G in R^N a bounded domain with smooth boundary, g in H^{1/2}(dG;S^1), w = harmonic extension of g, ||g||^2 := int_G |grad w|^2, d(x) := dist(x,dG), 0 < eps < 1,
    e = e_eps(u) = |grad u|^2/2 + V,   V = V_eps(u) = (1-|u|^2)^2/(4 eps^2),   zeta = 1-|u|^2,   |Ju| = ( sum_{i<j} |u_{x_i} ^ u_{x_j}|^2 )^{1/2},   E_eps(u;A) = int_A e.
u_eps = ANY minimizer of E_eps(.;G) in H^1_g(G;R^2);  e_eps(g) := E_eps(u_eps;G).

**THEOREM 1.** Let N >= 2, al > 0, p > 2. For all g in H^{1/2}(dG;S^1), all eps in (0,1), all minimizers u_eps:
 (1)  int_G V + int_G |grad|u_eps||^2 + int_G |Ju_eps|  <=  C_G (1+||g||^2),
 (2)  int_G zeta^al |grad u_eps|^2  <=  C_{G,al} (1+||g||^2),
 (3)  int_{d > eps} |grad u_eps|^p  <=  C_{G,p} eps^{2-p} (1+||g||^2).
So the analogues of OP 1 and OP 4 (posed in [BBM] for N = 3) hold in every dimension. (For N = 3, (1) is P178 and P181.)

**THEOREM 2 (g fixed, eps -> 0).** Let Lam(g) := limsup_{eps->0} e_eps(g)/log(1/eps)  (finite; for N = 3 and dG simply connected Lam(g) = pi L_G(g), L_G = length of the minimal connection [BBM, Thm 6]).
 (a) The limsup, as eps -> 0, of every integral in (1), (2), and of eps^{p-2} int_{d>eps}|grad u_eps|^p, is <= C Lam(g), where C depends on G, al, p, but NOT on g.
 (b) Let Q_eps, Q'_eps be two of the quantities  int_G V,  int_G |grad|u_eps||^2,  int_G zeta^al|grad u_eps|^2 (al > 0). Then Q_eps <= C Q'_eps + o(1), C depends on N and al, al' only.
 (c) N = 3, dG simply connected:  int_G |Ju_eps| >= pi L_G(g) for every eps, and for Q_eps = int_G |Ju_eps| or one of the quantities in (b):  c L_G(g) <= liminf Q_eps <= limsup Q_eps <= C L_G(g), 0 < c < C independent of g.
 (d) Equivalent:  e_eps(g) = o(log 1/eps);   int_G V -> 0;   |u_eps| -> 1 STRONGLY in H^1(G).   For N = 3, dG simply connected, also equivalent:  L_G(g) = 0 (that is, g = e^{i phi} with phi in H^{1/2}+W^{1,1}, [BBM]);  int_G |Ju_eps| -> 0.

Sources. [BBM] Publ. Math. IHES 99 (2004) 1-115 (refereed). [BOS] Bethuel-Orlandi-Smets, Ann. SNS Pisa (5) 4 (2005) 319-355 (refereed; text in P181/refs). [BOS] is written for R^N, N >= 2 (p. 319), with constants that depend only on N.
Used for a solution u of -Lap u = eps^{-2} u (1-|u|^2) in a domain D of R^N, |u| <= 1; V_0 := {|u| <= 1-s0}; Theta(x,r) := r^{2-N} E_eps(u;B_r(x)); s0, eta_0, a0, beta > 0 depend on N only.
 (Mon) [Prop 2.5]  Theta is nondecreasing in r and Theta'(r) >= 2 r^{1-N} int_{B_r(x)} V.
 (CO)  [Thm 2.7]   B_r(x) in D, r >= eps, V_0 meets B_{r/2}(x)  =>  Theta(x,r) >= eta_0 log(r/eps).
 (Off) [Prop 2.3, Thm A.2, Prop A.4, scaled]  B_r(x) in D minus V_0, r >= eps, dist(x,dD) > sqrt(eps), Theta(x,r) <= (r/eps)^{a0}  =>  V(x) <= C (eps^2/r^4)(1+Theta(x,r))^2,   e(x) <= C r^{-2} Theta(x,r),
       int_{B_{3r/4}(x)} V <= C (eps/r)^beta int_{B_r(x)} e.
 (T11) [Thm 1.1]   int_{B_{1/2}} V <= C (E/k) log(2+E/k), E = E_eps(u;B_1), k = log(1/eps).
 (Gr)  |grad u| <= C/eps at distance >= eps from dD.

---------------------------------------------------------------------------------------------------------------------------
## 1. The boundary layer in R^N, and for fixed g

THEOREM B holds in every dimension N >= 2:  int_G e_eps(u_eps)/log(2+d/eps) dx <= C_G (1+||g||^2).
Proof. Part I of P181 (Steps 1-5) holds word for word. The dimension enters nowhere: T_ij is divergence free in R^N; |grad w| <= C/d; Lemma 2.1, Hardy's inequality and (4b) are one-dimensional in z for fixed y in dG; (2.2), Lemma 3.2 and the bounds of
the competitor in 3.3 are pointwise; the density rho lives in the target disc; the constants in (4e) come from F alone; Step 5 is an ordinary differential inequality. (I reread every line with this question; P181/ADDENDA.md, A4.)

PROPOSITION 1. Fix g. As eps -> 0:
 (1.1) limsup int_G e_eps(u_eps)/log(2+d/eps) dx <= C_G Lam(g),        (1.2) E_eps(u_eps;{d < A eps}) -> 0 for every A >= 1.
Proof. Notation of P181: T = log(1/eps), T' = T/2, s = log(h/eps), X(s) = E_eps(u_eps;{d<h}), Y(s) = E_eps(v_0;{d<h}), Z(s) = int_{s_*}^s X/s' ds', c = 1/q > 1, K = 1+||g||^2. Put
     kap_eps := int_{d<sqrt eps} |grad w|^2 + int_{d<sqrt eps, |w|<1/2} d^{-2} dx  -> 0      (Lemma 2.1 of P181 and dominated convergence).
 Choice of v_0. By (2.2) of P181 the mean over a in D_{1/4} of int_G e(v_a)/log(2+d/eps) is <= CK, and the mean of int_{d<sqrt eps} e(v_a)/log(2+d/eps) is <= C kap_eps. So for some a both integrals are at most 3 times these bounds. v_0 := v_a.
 Then (2.3), (2.4), hence (4.1), (5.1) hold as before, and, since Y(s) for s <= T' only involves {d < sqrt eps},
     int_{s_*}^{T'} Y s^{-2} ds <= C kap_eps,     Y(T') <= C T kap_eps.
 (4.1) at s = T' gives Z(T') <= X(T') + C X(s_*) + C e_eps(g) + C ( Y(T') + T' int_{s_*}^{T'} Y s^{-2} ds ) <= C ( e_eps(g) + T kap_eps ).
 (4.1) holds for every large s_* = log C_*. With s_1 := s_* exp(2C_1), (5.1) at s = s_1 gives, as in Step 5(a),
     2 C_1 X(s_*) <= Z(s_1) <= (s_1/T')^c Z(T') + C_1 X(s_*) + C(s_*) ( e_eps(g) sqrt(eps) + kap_eps ).
 As c > 1 and e_eps(g) <= C K T, the right side is C_1 X(s_*) + o(1). So X(s_*) -> 0 for every large s_*: this is (1.2).
 Step 5(b):  int_{s_*}^{T'} X s^{-2} ds <= C ( Z(T')/T + X(s_*) + e_eps(g) sqrt(eps) + kap_eps ) <= C e_eps(g)/T + o(1), now with s_* fixed. The left side is int_{d<sqrt eps} e [1/max(s_*,log(d/eps)) - 1/T'] dx. So
     int_{d<sqrt eps} e/log(2+d/eps) dx <= C ( int_{s_*}^{T'} X s^{-2} ds + X(T')/T' ) <= C e_eps(g)/T + o(1),    and for d >= sqrt(eps) the weight is <= 2/T.  This is (1.1). QED

---------------------------------------------------------------------------------------------------------------------------
## 2. Minimizers in a ball of R^N

u in H^1(B_1;R^2), |u| <= 1, minimizes E_eps(.;B_1) for its trace; k := log(1/eps), E := E_eps(u;B_1); eps <= eps_0(N), as small as needed. C, c > 0 depend on N only (and on al, p, if these occur). A(x,r) := min{ int_{B_r(x)}|grad W|^2 : W = u on dB_r(x) }.

### 2.1 Upper bounds (Lemmas 6, 7, 8 of P181 in R^N)

LEMMA 6. If the closed ball B_r(x) is in B_1 and r >= 4 eps:  E_eps(u;B_r(x)) <= C (1+log(r/eps)) A(x,r) + C eps int_{dB_r(x)} e.
Proof. x = 0, f := u on dB_r, W_1 := harmonic extension of f, r' := r-eps, W(y) := W_1(ry/r') on B_{r'}, d := r'-|y|. |W| <= 1, |grad W| <= C/d, int|grad W|^2 <= A := A(0,r). For a in D_{1/4}: w_a := min(1,|W-a|/kap) pi_a(W), kap := min(1/8,eps/d).
As in (2.2) of P181 the mean over a of the energy density of w_a is <= C(1+log(r/eps))|grad W|^2 + C 1_{|W|<1/2} min(eps^{-2},d^{-2}).
Claim: int_{|W|<1/2} min(eps^{-2},d^{-2}) <= C A + C eps int_{dB_r} V(f). On rays y = t th:
 - th with |f(r th)| < 3/4 contribute <= (2/eps) r^{N-1} |{th}|, and V(f) >= c eps^{-2} there: total <= C eps int V(f).
 - th with |f(r th)| >= 3/4, part d <= r'/2: with d_0 = first d in (0,r'/2] with |W| < 1/2:  1/4 <= d_0^{1/2} (int_0^{r'/2}|d_r W|^2 dd)^{1/2}; the contribution is <= r^{N-1}/d_0 <= 16 r^{N-1} int_0^{r'/2} |d_rW|^2 dd <= C int |d_rW|^2 t^{N-1} dt. Total <= CA.
 - |y| < r'/2: contribution <= C r^{N-2}, and 0 if |W| >= 1/2 there. If |W(y_0)| < 1/2 for some |y_0| < r'/2 and A <= c_0 r^{N-2}: there is b with int_{dB_r}|f-b|^2 <= C r A and |W-b| <= C (r^{2-N}A)^{1/2} <= 1/8 on B_{r'/2}; so |b| < 5/8, |f-b| >= 1/8 where
   |f| >= 3/4, so |{|f|>=3/4}| <= C c_0 r^{N-1} <= |dB_r|/2 and eps int V(f) >= c r^{N-1}/eps >= c r^{N-2}. If A > c_0 r^{N-2}, then C r^{N-2} <= C A.
Choose a with E(w_a;B_{r'}) <= C(1+log(r/eps))A + C eps int V(f). The trace of w_a on dB_{r'} is P(f(r .)), P := min(1,8|.-a|) pi_a, Lipschitz, identity on S^1, so |P(f)-f| <= C(1-|f|). For r' < |y| < r interpolate linearly in |y| between P(f(r th)) and f(r th);
cost <= C eps int_{dB_r}(|grad_tau f|^2+V(f)). The map is admissible. QED

LEMMA 7. For 1 < q < 2:  A(x,r) <= C_q r^{N-2} ( r^{q-N+1} int_{dB_r(x)} |grad u|^q )^{1/q}.
Proof. r = 1, S := unit sphere, f = u on S. f_s := mean of f with a smooth rotation invariant kernel in the cap of radius s <= 1/2, M := Hardy-Littlewood maximal function of |grad f| on S. |d_s f_s| + |grad f_s| <= C min(1/s,M). W((1-s)th) := f_s(th) for s <= 1/2,
W(t th) := b+2t(f_{1/2}(th)-b) for t < 1/2, b = mean of f_{1/2}. int|grad W|^2 <= C int_S int_0^{1/2} min(1/s,M)^2 ds dth + C min(1,int_S|grad f|)^2 <= C int_S M + C int_S|grad f| <= C_q |grad f|_{L^q(S)}. Scale. QED

(2.1) If B_t(x) in B_1, t >= 8 eps, 1<q<2:   Theta(x,t/2) <= C_q (1+log(t/eps)) ( t^{q-N} int_{B_t(x)} |grad u|^q )^{1/q} + C (eps/t) Theta(x,t).
  Proof. E_eps(u;B_{t/2}(x)) <= E_eps(u;B_s(x)) for s in (t/2,t); Lemmas 6 and 7 for B_s(x); mean over s in (t/2,t); Jensen.

LEMMA 8. E_eps(u;B_{7/8}) <= C k^2.
Proof. F(r) := E_eps(u;B_r), 7/8<r<15/16: F <= C k F'^{1/2} + C eps F' (Lemmas 6, 7, Hoelder). So F' >= cF^2/k^2 or F' >= cF/eps. If the second holds on a set of measure >= 1/32: F(7/8) <= e^{-c/eps} F(15/16) <= e^{-c/eps} C eps^{-2} <= 1. Otherwise 1/F(7/8) >= c/k^2. QED

(2.2) For x in B_{3/4} and C_6 eps <= t <= 1/5:  Theta(x,t) <= C log(t/eps)^2.     Proof. Lemma 8 for y -> u(x+Ry), R = 8t/7, eps/R in place of eps.

### 2.2 The potential

THEOREM C.  int_{B_{1/2}} V <= C E/k.
Proof (P181/ADDENDA.md, A1, in R^N). rho_a := eps^{1/4}, rho_b := eps^{1/8}, S := {x in B_{1/2}: dist(x,V_0) < rho_a/2}, N(x,r) := Theta(x,r)/k. If E < eps^{1/2}k use (T11). Let E >= eps^{1/2}k. On B_{1/2} minus S (Off) with r = rho_a/2 and (2.2) give V <= C eps (1+Ck^2)^2 <= eps^{1/2} <= E/k.
For x in S and r >= rho_a, by (CO) and (Mon), N(x,r) >= eta_1 := 3 eta_0/4.
 Repulsion:  int_{B_{9/16}} N(y,2rho_b) e(y) dy <= C E.   Proof. mu := k^{-1} e 1_{B_{5/8}} dx, t_j := 2^{-j}/32, j = -1,...,J, J := largest j with t_j >= 2 rho_b (J+1 >= k/8), A_j(x) := t_j^{1-N} mu(B_{t_j}(x)), A^* := max_j A_j, q := 3/2.
 (i) A_j(x) = 0 for |x| >= 11/16. For |x| < 11/16, by (2.1) with t = 2t_j and (2.2), (Mon):  A_j(x) <= t_j^{1-N}k^{-1}E_eps(u;B_{t_j}(x)) <= C ( t_j^{-N} int_{B_{2t_j}(x)}|grad u|^q )^{1/q} + C eps k t_j^{-2} <= C (Max(|grad u|^q 1_{B_{7/8}})(x))^{1/q} + C eps^{1/2}.
     Max is bounded on L^{2/q} = L^{4/3}: int A^{*2} <= C int|grad u|^2 + C eps <= CE.
 (ii) q_j := (mu x mu){|y-y'|<t_j}.  int A_j^2 = t_j^{2-2N} int int |B_{t_j}(y) cap B_{t_j}(y')| dmu dmu >= c t_j^{2-N} q_j.  For 0<=i<=j: int A_iA_j <= C t_i^{1-N} t_j^{1-N} t_j^N q_{i-1} = C t_i^{1-N} t_j q_{i-1}; sum over j >= i: <= C t_i^{2-N} q_{i-1} <= C int A_{i-1}^2.
     So Q := sum_{j>=-1} int A_j^2 satisfies int (sum_{j>=0}A_j)^2 <= CQ and Q <= int A^{*2} + (int A^{*2})^{1/2}(CQ)^{1/2}, i.e. Q <= C int A^{*2} <= CE.
 (iii) For y in B_{9/16}, 0<=j<=J: t_j^{2-N} mu(B_{t_j}(y)) = N(y,t_j) >= N(y,2rho_b). So (J+1) k^{-1} int_{B_{9/16}} N(y,2rho_b) e dy <= sum_j t_j^{2-N} q_j <= CQ <= CE. (Repulsion proved.)
 For x in S: int_{rho_a}^{rho_b} (r Theta'/Theta) dr/r = log(N(x,rho_b)/N(x,rho_a)) <= N(x,rho_b)/eta_1, int dr/r = k/8. So for some r(x) in (rho_a,rho_b): r Theta' <= (C/k) N(x,rho_b) Theta, and by (Mon) int_{B_r(x)}V <= (C/k) N(x,rho_b) E_eps(u;B_r(x)) <= (C/k) int_{B_r(x)} N(y,2rho_b) e dy,
 because N(x,rho_b) <= 2^{N-2} N(y,2rho_b) for |y-x| < rho_b. Besicovitch's covering theorem and the repulsion estimate: int_S V <= CE/k. QED

### 2.3 The vorticity set is not thin at any scale (this replaces Lemma 1 of P178, whose proof needs N = 3)

LEMMA 10. There are i_0, C_7 (dep. on N): if x in B_{11/16}, |u(x)| <= 1-s0, i >= i_0, r := 2^i eps <= 1/32, then  int_{B_{2r}(x)} V >= i^{-C_7} r^{N-2}.
Proof. Scale: x = 0, y -> u(ry) is again called u, eps' := eps/r = 2^{-i}, and now V, zeta, Theta refer to eps' and to the new u, which is a minimizer in B_{5/2} (and beyond). m := int_{B_2} V = r^{2-N} int_{B_{2r}(x)} V_eps. Suppose m < i^{-C_7} (<= 1).
 By (2.2) and (Mon): Theta(0,t) <= C i^2 for t <= 5/2; so int_{B_2} |grad u|^2 <= C i^2. By (Gr) |grad u| <= C/eps' on B_2. Fix q := 1 + 1/(2(N-1)), so 1 < q < N/(N-1) and q < 2 (q = 3/2 if N = 2).
 (a) Decomposition of the current. j := (u ^ d_k u)_k, div j = u ^ Lap u = 0. Let tau be smooth and bounded on [0,1], constant near 0, tau(s) = 1/s for s >= 1-s0; u~ := tau(|u|)u, j~ := (u~ ^ d_k u~)_k = tau(|u|)^2 j. As tau(1) = 1: |j~-j| <= C zeta |grad u|, so
     |j~-j|_{L^2(B_2)} <= (C/eps') |zeta|_{L^2(B_2)} = C m^{1/2}.
   om_{kl} := d_k j~_l - d_l j~_k = 2 d_k u~ ^ d_l u~ vanishes where |u| > 1-s0 (there |u~| = 1), and |om| <= C eps'^{-2} <= C V where |u| <= 1-s0. So int_{B_2} |om| <= C m.
   Poincare's formula: for y in B_2, phi_y(x) := int_0^1 j~(y+t(x-y)).(x-y) dt satisfies d_k phi_y(x) = j~_k(x) - (b_y)_k(x), (b_y)_k(x) = - int_0^1 t om_{kl}(y+t(x-y)) (x-y)_l dt. Take the mean over y in B_2: j~ = grad phi + b. With z = (1-t)y+tx, |x-y| = |x-z|/(1-t) <= 4,
     |b(x)| <= C int_{B_2} |om(z)| |x-z| int_{1-t >= |x-z|/4} (1-t)^{-N-1} dt dz <= C int_{B_2} |om(z)| |x-z|^{1-N} dz,     so |b|_{L^q(B_2)} <= C m   (q(N-1) < N).
   F := j~-j-b on B_2, 0 elsewhere. phi_1 := solution of Lap phi_1 = div F in R^N, grad phi_1 = Calderon-Zygmund operator of F: |grad phi_1|_{L^q} <= C|F|_{L^q} <= C m^{1/2}. In B_2: Lap phi = div(j~-b) = div(j~-j-b), so H := phi-phi_1 is harmonic, and
     j = grad H + R in B_2,   |R|_{L^q(B_2)} <= C m^{1/2}     (R = grad phi_1 + b - (j~-j)).
   sup_{B_1}|grad H| <= C int_{B_2}|grad H| <= C ( int_{B_2}|grad u| + 1 ) <= C i.
 (b) The modulus. Testing the equation with zeta eta^2 u, eta a cutoff (1 on B_1, 0 off B_2):  (1/4) int eta^2|grad zeta|^2 <= int eta^2 zeta|grad u|^2 + int zeta^2|grad eta|^2. Here int zeta^2 = 4eps'^2 m and
     int_{B_2} zeta|grad u|^2 <= (int zeta^2)^{1/2} ( (C/eps'^2) int_{B_2}|grad u|^2 )^{1/2} <= C i m^{1/2}.     So |grad zeta|_{L^2(B_1)} <= C i^{1/2} m^{1/4}.
 (c) For 0 < t <= 1:  |grad u|_{L^q(B_t)} <= C i t^{N/q} + C i^{1/2} m^{1/4}.  Indeed where |u| >= 1/2: |grad u|^2 = |grad|u||^2 + |j|^2/|u|^2 <= |grad zeta|^2 + 4|j|^2, use (a), (b). Where |u| < 1/2: |grad u| <= C/eps', and this set has measure <= C eps'^2 m in B_1,
     so its contribution is <= C eps'^{2/q-1} m^{1/q} <= C m^{1/2}.
 (d) (2.1) with t := dl_1/i, dl_1 in (0,1]:  Theta(0,t/2) <= C i t^{1-N/q} |grad u|_{L^q(B_t)} + C (eps'/t) i^2 <= C_8 i^2 t + C i^{3/2} t^{1-N/q} m^{1/4} + C 2^{-i} i^2/t = C_8 dl_1 i + C (i/dl_1)^{N/q-1} i^{3/2} m^{1/4} + C 2^{-i} i^3/dl_1.
     With C_7 := 4(N/q+1/2)+1 the second term is <= C(dl_1) i^{-1/4}. So for i >= i_0(dl_1): Theta(0,t/2) <= C_8 dl_1 i + 2.
     On the other hand 0 in V_0, so (CO) gives Theta(0,t/2) >= eta_0 log(t/(2eps')) = eta_0 ( i log 2 - log(2i/dl_1) ) >= (eta_0 log 2/2) i for i >= i_0(dl_1). With dl_1 := min(1, eta_0 log 2/(8C_8)) this is a contradiction for i >= i_0. QED

LEMMA 11. There are K >= 1, c_8 > 0 (dep. on N): if y in B_{11/16}, |u(y)| <= 1-s0, K eps <= 1/32, then  int_{B_{K eps}(y)} |grad|u||^2 1_{zeta >= s0/2} >= c_8 eps^{N-2}.
Proof. By (Gr) |u| <= 1-(3/4)s0 on B_{c eps}(y). By (2.2) int_{B_{K eps}(y)} V <= C (log K)^2 (K eps)^{N-2}, and V >= c eps^{-2} on {|u| <= 1-s0/2}; so this set fills at most the part C (log K)^2/K^2 <= 1/2 of B_{K eps}(y), if K is a large constant.
f := min(max(|u|,1-(3/4)s0),1-s0/2) has its smallest value on a set of measure >= c eps^N and its largest value on a set of measure >= |B_{K eps}|/2. Poincare: int|grad f| >= c_K eps^{N-1}; Cauchy-Schwarz: int|grad f|^2 >= c_K eps^{N-2}. grad f = 0 a.e. where zeta < s0/2. QED

### 2.4 Weights

THEOREM D. For al > 0, p > 2 and eps <= eps_0:
 (D1) int_{B_{1/2}} zeta^al|grad u|^2 <= C_al ( int_{B_{5/8}} V + (k eps)^{2al} E ),        (D2) int_{B_{1/2}} |grad u|^p <= C_p eps^{2-p} ( int_{B_{5/8}} V + (k eps)^{p-2} E ).
 (D3) For every kap > 0 there are C_kap and eps_kap > 0 (dep. on N, kap): if eps <= eps_kap,  int_{B_{1/2}} V <= C_kap int_{B_{5/8}} |grad|u||^2 1_{zeta>=s0/2} + kap int_{B_{5/8}} V + C eps^beta E.
Proof. D(y) := dist(y,V_0) for y in B_{1/2}. I := largest integer with 2^I eps <= 1/64. If i >= i_1, 2^i eps <= 1/64 and D(y) >= 2^i eps, then (Off) with r = 2^i eps applies (Theta(y,r) <= C i^2 <= 2^{a0 i} by (2.2)) and gives
 (2.3)  zeta(y) <= C i^2 2^{-2i},     |grad u(y)| <= C i/(2^i eps),     V(y) <= C i^4 2^{-4i} eps^{-2}.
i_2 := max(i_0,i_1,6). Y_low := {D < 2^{i_2} eps}, Y_i := {2^i eps <= D < 2^{i+1} eps} (i_2 <= i <= I), Y_far := {D >= 2^{I+1} eps} (subsets of B_{1/2}).
 Covering of Y_i. x_1,...,x_L in V_0 cap B_{9/16} maximal with disjoint balls B(x_l,2^{i+1}eps); these lie in B_{5/8}, and the balls B(x_l,6*2^i eps) cover Y_i. By Lemma 10 L (2^i eps)^{N-2} <= i^{C_7} int_{B_{5/8}} V. By (2.2) E_eps(u;B(x_l,6*2^i eps)) <= C i^2 (2^i eps)^{N-2}. So
 (2.4)  int_{Y_i} |grad u|^2 <= C i^{2+C_7} int_{B_{5/8}} V,        |Y_i| <= C (2^i eps)^2 i^{C_7} int_{B_{5/8}} V.
 (D1): on Y_i use (2.3), (2.4): int_{Y_i} zeta^al|grad u|^2 <= C i^{2al+2+C_7} 2^{-2al i} int_{B_{5/8}}V, summable. On Y_low: |grad u|^2 <= C/eps^2, and |Y_low| <= C eps^2 int_{B_{5/8}}V, because int_{B_eps(x)}V >= c eps^{N-2} for x in V_0 (disjoint balls B_eps(x_l), x_l in V_0 cap B_{9/16}).
   On Y_far: zeta <= C (k eps)^2 by (2.3) with i = I.
 (D2): on Y_i int |grad u|^p <= (C i/(2^i eps))^{p-2} C i^{2+C_7} int V = C eps^{2-p} i^{p+C_7} 2^{-(p-2)i} int_{B_{5/8}}V, summable. On Y_low |grad u|^p <= C eps^{-p}. On Y_far |grad u| <= C k, and k^{p-2} = eps^{2-p}(k eps)^{p-2}.
 (D3): fix j_0 >= i_2, 2^{j_0}eps <= 1/64. {D < 2^{j_0} eps} is covered by balls B(y_l,(2^{j_0}+2K)eps), where y_1,...,y_M in V_0 cap B_{9/16} are maximal with disjoint balls B_{K eps}(y_l); V <= 1/(4eps^2), and M eps^{N-2} <= C int_{B_{5/8}}|grad|u||^2 1_{zeta>=s0/2} by Lemma 11: contribution <= C(j_0) int_{B_{5/8}} |grad|u||^2 1_{zeta >= s0/2}.
   On Y_i, i >= j_0: (2.3), (2.4): int_{Y_i}V <= C i^{4+C_7} 2^{-2i} int_{B_{5/8}}V; the sum over i >= j_0 is <= kap int_{B_{5/8}}V if j_0 = j_0(kap). Y_far: cover by finitely many balls B_{3r/4}(y), y in Y_far, r = 2^I eps >= 1/128, and use (Off). QED

---------------------------------------------------------------------------------------------------------------------------
## 3. Proof of the theorems

For A >= 4 cover {d >= A eps} by balls B(x_i,r_i/2), r_i := d(x_i)/2 >= A eps/2, such that the balls B(x_i,r_i) (contained in G) have overlap <= C(N). There r_i <= d <= 3r_i and log(2+d/eps) <= C k_i, k_i := log(r_i/eps). u_eps is a minimizer in B(x_i,r_i) for its trace, |u_eps| <= 1.
Theorems C and D are used in B(x_i,r_i), with eps_i = eps/r_i in place of eps; all terms of C, (D1), (D3) scale like r_i^{N-2}, and (D2) keeps its form with eps^{2-p}. (For eps_i > eps_0 they are trivial with (Gr), except (D3), which is only used for A >= A(kap).)

(3.1) int_G ( V + zeta^al|grad u_eps|^2 ) + eps^{p-2} int_{d>eps} |grad u_eps|^p <= C int_G e_eps(u_eps)/log(2+d/eps) dx,   C = C(N,al,p).
  Proof. A = 4. Theorem C (also for the balls of radius 5r_i/8, by a finite covering), (D1), (D2), and (k_i eps_i)^{2al} k_i + (k_i eps_i)^{p-2} k_i <= C. Where d < 4eps the weight is >= 1/log 6 and the integrands are <= 3e, or, for d > eps, eps^{p-2}|grad u|^p <= C|grad u|^2 by (Gr).
(3.2) int_G |grad|u_eps||^2 <= (3/2) int_G zeta|grad u_eps|^2,     int_G |Ju_eps| <= int_G zeta^{1/2}|grad u_eps|^2.
  Proof. The second is P178, (6.2) and (6.3), any N. The first: zeta in H^1_0(G) because |g| = 1; test the equation with zeta u: int zeta|grad u|^2 - (1/2) int|grad zeta|^2 = eps^{-2} int|u|^2 zeta^2 >= 0; and |grad|u||^2 = |grad zeta|^2/4 + zeta|grad|u||^2 a.e.

THEOREM 1: (3.1), (3.2) (al = 1, 1/2) and Theorem B, for eps <= eps_G. For eps in [eps_G,1): e_eps(g) <= C_G(1+||g||^2), and the integrands are <= 2e, or <= C eps^{2-p}|grad u|^2. QED     (No H^2 regularity up to the boundary is needed.)

THEOREM 2. (a): (3.1), (3.2), (1.1).
(b) Upper bound of int zeta^al|grad u|^2 by int V: (D1) for the balls with r_i >= A eps/2, and (1.2) for d < A eps:
      int_G zeta^al|grad u_eps|^2 <= C_al int_G V + C_al dl(A) int_G e_eps(u_eps)/log(2+d/eps) + 2 E_eps(u_eps;{d<A eps}),    dl(A) := sup_{s >= A/2} s^{-2al}(log s)^{2al+1} -> 0 (A -> infinity).
    By (1.1), (1.2):  limsup_{eps->0} ( int_G zeta^al|grad u_eps|^2 - C_al int_G V ) <= C dl(A) Lam(g) for every A, hence <= 0. With (3.2), al = 1, the same for |grad|u_eps||^2.
    Upper bound of int V: (D3) with kap so small that kap times the overlap constant is <= 1/2, A >= A(kap):
      (1/2) int_G V <= C int_G |grad|u_eps||^2 1_{zeta >= s0/2} + C dl'(A) int_G e_eps(u_eps)/log(2+d/eps) + E_eps(u_eps;{d<A eps}),   dl'(A) := sup_{s>=A/2} s^{-beta} log s -> 0.
    So limsup ( int_G V - 2C int_G|grad|u_eps||^2 1_{zeta>=s0/2} ) <= 0. The integral on the right is <= int_G|grad|u_eps||^2 and <= (2/s0)^al int_G zeta^al|grad u_eps|^2.
(c) Let phi be a function on dG with |phi(x)-phi(y)| <= d_G(x,y) (geodesic distance in the closure of G). Phi(x) := min_y ( phi(y)+d_G(x,y) ) extends phi, |grad Phi| <= 1 a.e. For every u in H^1_g(G;R^2), by the definition of T(g) in [BBM, (1.3)],
      <T(g),phi> = int_G H.grad Phi,  H = 2(u_y^u_z, u_z^u_x, u_x^u_y), |H| = 2|Ju|. So 2 pi L_G(g) = sup <T(g),phi> <= 2 int_G |Ju|.
    With (3.2) and (b): pi L_G(g) <= int_G zeta^{1/2}|grad u_eps|^2 <= C Q_eps + o(1). The upper bounds are (a) with Lam(g) = pi L_G(g).
(d) If e_eps(g) = o(log 1/eps), then Lam(g) = 0 and (a) gives int V -> 0, int|grad|u_eps||^2 -> 0; also int (1-|u_eps|)^2 <= int zeta^2 = 4eps^2 int V -> 0. If |u_eps| -> 1 in H^1(G), then int V -> 0 by (b).
    If int_G V -> 0: V_eps = 4V_{2eps} gives e_eps(g) <= E_eps(u_{2eps};G) = e_{2eps}(g) + 3 int_G V_{2eps}(u_{2eps}); summing over dyadic values, e_eps(g) = o(log 1/eps). N = 3: [BBM, Thm 6] and (c). QED

---------------------------------------------------------------------------------------------------------------------------
# What was known, what is new, what stays open

Known. N = 3: P181, P178 (this project, in audit). [BBM]: e_eps(g) = pi L_G(g) log(1/eps) + o(log 1/eps); L_G(g) = 0 iff g = e^{i phi}, phi in H^{1/2}+W^{1,1}; for these g, u_eps -> u_* in W^{1,p}(G), p < 3/2, and in C^infinity_loc (Thm 9), nothing on |u_eps| in H^1 up to the boundary.
For every g: |grad|u_eps|| -> 0 in L^p(G) for all p < 2 [BBM, (6.11)]; p = 2 is OP 4. If e_eps(g) = O(1), i.e. g = e^{i phi} with phi in H^{1/2}, then u_eps -> u_* in H^1 (Bourgain-Brezis-Mironescu, C. R. Acad. Sci. Paris 331 (2000), called easy there); so (d) is new
only for the g with L_G(g) = 0 and e_eps(g) unbounded.
Every N >= 3: |grad u_eps|_{L^p(G)} <= C(g) for p < N/(N-1) (Bethuel-Bourgain-Brezis-Orlandi, C. R. Acad. Sci. Paris 333 (2001), for solutions with energy <= M log(1/eps)) and for p = N/(N-1) (Bethuel-Orlandi-Smets 2003; Bourgain-Brezis, J. Eur. Math. Soc. 9 (2007), Thm 21).
There the Jacobian of u_eps is replaced by that of a modified map, since no L^1 bound of Ju_eps was known; Theorem 1 gives this bound for minimizers. [BOS, Cor 1.4]: int_G (V+|grad|u||^2)/|1+log d| for all solutions, N >= 2.
New (as far as I know): Theorem 1 for N >= 4; (2) for al <= 3/8 and (3) also for N = 3; Theorem 2; Lemma 10, which for N = 3 gives a second proof of the main step of P178 (without simply connected spheres).
Literature: three web searches on 22 December 2026, 18:26 UTC (higher dimensions; strong convergence of |u_eps|; L^p bounds with p > 2 and weighted energies), full texts of [BBM], [BOS], Bourgain-Brezis 2007 searched for |u_eps| and Jacobians; nothing found. This is no proof of novelty.
Open. The limits: is lim int_G V_eps(u_eps) = (pi/2) L_G(g), lim int_G|Ju_eps| = pi L_G(g) for every g? (The first is true in the logarithmic mean, because 2 int V is the derivative of e_eps(g) with respect to log(1/eps).) Solutions that are not minimizers.

# Sanity checks

1. One straight vortex line (N = 3), per unit length: int V = pi/2, int|Ju| = pi, int zeta^al|grad u|^2 finite iff al > 0 (integrand about eps^{2al} r^{-2-2al}), int|grad u|^p about eps^{2-p} iff p > 2; for al = 0, p = 2 there is a logarithm. So al > 0, p > 2 are the right ranges.
2. Lemma 10: for a flat (N-2)-dimensional vortex set int_{B_{2r}(x)}V is about r^{N-2}; the lemma loses only a power of i = log_2(r/eps).
3. Lemma 10 and vortex rings: a ring of diameter r_0 = 2^j eps alone, r >> r_0: int_{B_{2r}}V is about r_0^{N-2}, which is < i^{-C_7} r^{N-2} if i-j > C log i. So Lemma 10 says that minimizers have no isolated small rings; right, since they shrink and vanish.
4. Theorem 2 (d) for g = 1: u_eps = 1. For smooth g = e^{i phi}: |u_eps| = 1 - O(eps^2), int V = O(eps^2). For data with a singular point L_G > 0, and |u_eps| = 0 somewhere near every slice of the vortex line, in agreement with (d).
5. Dipoles of length l_j, sum l_j < infinity, sum l_j log(1/l_j) = infinity (then e_eps - pi L log(1/eps) -> -infinity): dipoles with l_j < eps contribute O(l_j) to the energy and to the data, the others pi l_j/2 to int V; so int V -> (pi/2) sum l_j, in agreement with (a), (c).

# Weak points for an auditor

(a) Lemma 10 (d): the powers of i, and that (2.1) and (2.2) hold at the scale of the lemma with eps' = 2^{-i} (no global information enters). (b) Lemma 10 (a): q < N/(N-1) for b and q > 1 for Lemma 7 and for Calderon-Zygmund. (c) Proposition 1: the choice of one a for two mean values, and that (4.1) of P181 holds for every large C_*.
(d) (D3) and the error terms with dl(A), dl'(A): they use (1.1), so the constants in (b) do not depend on g, but the speed of o(1) does. (e) [BOS] for all N: checked in the text (Thm 1.1, 2.1, 2.7, Prop 2.2-2.5, Thm A.2, Prop A.4 are stated with constants that depend on N only).

Confidence of the constructor: about 95 % for the steps from P181 (Part I, Theorem B) and [BOS] to Theorems 1 and 2, after one complete rereading as a referee (finished 18:28 UTC, no error; two misprints corrected). In total not more than the confidence in P181, Part I. Nobody else has checked anything yet.
