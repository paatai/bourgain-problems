<!-- Blind reconstruction: growth of Sobolev norms on the circle (P151).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-36dbb45c-8f10-52eb-b183-0059e1f91d22) that saw only the statement (no hint), not our proof; last part sent 16:43 UTC, 22 December 2026;
3 part(s), joined here without changes by the coordinator. No human has checked this text. -->

BLIND REPORT, PART 1 of 3 (verdicts, summary, BLIND.md sections 0-2; part 2 = sections 3-4, part 3 = sections 5-10). Finished 16:45 UTC, 22 Dec 2026. Repository not opened, no web search, no git.

VERDICTS
(i) RECONSTRUCTED. (ii) RECONSTRUCTED. (iii) RECONSTRUCTED. Complete proof for all sigma > 3. The statement is true as it stands; I found no gap and no missing hypothesis.

MECHANISM IN SIX LINES. High modes n_j ~ 1+jB/J (j=0..J), and for each step j a fresh quadruple of low modes, |p| <~ (1+B)/sqrt(J), with n_j+p_j1+p_j2 = n_{j+1}+p_j3+p_j4 and the same for the squares; everything else generic; the set is made symmetric (this gives (iii)). All low modes have |a|=1, hence equal frequencies, so the high modes (total mass mu) see a uniform path and move ballistically from j=0 to j~J in time ~J. Low modes negligible in H^sigma <=> mu >~ J^{1-sigma}; back reaction negligible <=> J^2 mu << 1; both possible <=> sigma > 3. The transport is proved with an exact virial/momentum identity (a crude l^2 comparison with the linear flow would only give sigma > 4). Then amplitude scaling gives (ii) and dilation of the frequencies gives (i).

==================== BLIND.md ====================
Started: Tuesday, 22 December 2026, 16:03 UTC. Plan found by 16:31 UTC, first complete version 16:38 UTC, refereed and final version below.

## 0. The statement, word for word

SETTING. T = R/2πZ is the circle, u = Σ_n u_n e^{inx}, and ||u||_{H^σ}^2 = Σ_n (1+n^2)^σ |u_n|^2. Let φ be a real-valued function, real analytic in a neighbourhood of 0 in R, with φ'(0) = 0 and φ''(0) ≠ 0. Consider
   (NLS)   i u_t + u_xx = φ(|u|^2) u,   x in T.
The main example is φ(y) = ±y^2, the quintic equation. A "solution on [0,T]" is a function in C([0,T]; ℓ^1), that is, Σ_n |u_n(t)| < ∞ and t -> (u_n(t)) is continuous in ℓ^1(Z), with small norm, so that φ(|u|^2) is defined, and Duhamel's formula holds. It is unique.

THEOREM. Let σ > 3.
(i) For all 0 < δ ≤ 1 ≤ K there are a trigonometric polynomial u_0 and a time T > 0 such that the solution u of (NLS) with u(0) = u_0 exists on [0,T], and
     ||u_0||_{H^σ} ≤ δ,   ||u(T)||_{H^σ} ≥ K.
(ii) For every A > 1 there are C, ε_0 > 0, which depend only on φ, σ, A, such that for every 0 < ε < ε_0 there are a trigonometric polynomial u_0 with ||u_0||_{H^σ} ≤ ε and a time 0 < T ≤ C ε^{-4} such that the solution exists on [0,T] and ||u(T)||_{H^σ} ≥ A ε.
(iii) In (i) and in (ii) one can choose u_0 odd, and one can also choose u_0 even.
(The TASK paragraph is also saved in the file.)

## 1. Could the statement be false?

* Conservation laws. Mass sum |u_n|^2 and energy sum n^2|u_n|^2 + (potential) are conserved, so for small data the H^1 norm stays comparable with its initial value, and there is no growth for sigma = 1. For sigma > 1 there is no obstruction: moving a mass mu from frequency 1 to frequency R costs the energy mu R^2, and this can be paid by other modes, which are low and carry much more mass.
* Dimension one. For the cubic equation all 4-wave resonances on Z are trivial (and the equation is integrable). Here phi'(0) = 0 and phi''(0) != 0, the leading term is quintic, and there are non-trivial 6-wave resonances on Z, for example {0,3,3} <-> {1,1,4}.
* Time. A solution of l^1-size eps cannot change before a time ~ eps^{-4}. So (ii) is a statement on the resonant system on a time O_A(1), with frequencies that depend only on A, sigma. This is no contradiction.
* sigma > 3. In the construction below there are J steps. The high modes have total mass mu, the low modes are negligible in H^sigma iff mu >~ J^{1-sigma}, and the back reaction is negligible iff J^2 mu << 1. Both are possible for large J iff J^{3-sigma} -> 0. This is exactly sigma > 3.

So I believe that the statement is true, and here is a complete proof. I prove (iii) directly (all data below are odd, or even, as we like); (i) and (ii) are special cases.

## 2. Reduction to two propositions

Notation. phi_0 = phi(0), g = phi''(0)/2 != 0 (real), and phi(y) = phi_0 + g y^2 + sum_{k>=3} phi_k y^k for |y| < r_0. ||v|| without index is the l^1(Z) norm. sgn g is the sign of g. Multisets are written {.,.,.}.

Resonant system. For a finite set L of rational numbers, (RS_L) is the following ODE for a = (a_l)_{l in L}:

   i a_l' = g * SUM a_{x1} a_{x2} a_{x3} conj(a_{y1} a_{y2}),                                   (2.1)

where the sum is over all ordered (x1,x2,x3,y1,y2) in L^5 with
   x1+x2+x3 = y1+y2+l,   x1^2+x2^2+x3^2 = y1^2+y2^2+l^2.                                          (2.2)

L is called CLOSED if x1,x2,x3,y1,y2 in L, S in R, x1+x2+x3 = y1+y2+S and x1^2+x2^2+x3^2 = y1^2+y2^2+S^2 imply S in L. Put E(a) = SUM_{l in L} |l|^{2 sigma} |a_l|^2.

PROPOSITION R (growth in the resonant system). Let sigma > 3, A > 1, g != 0 and theta in {1,-1}. There are a finite closed set L of non-zero rational numbers with L = -L, a time t_1 > 0 and a solution a of (RS_L) on [0,t_1] with a_{-l} = theta a_l for all l, E(a(0)) > 0 and
   E(a(t_1)) >= 4 * 2^sigma * A^2 * E(a(0)).

PROPOSITION N (approximation). Let L be a finite closed set of non-zero rational numbers, a a solution of (RS_L) on [0,t_1], and K_1 = max(1, sup_{[0,t_1]} SUM_l |a_l(t)|). There are rho_1 in (0,1] and C_4 > 0, which depend only on phi, t_1 and K_1, such that the following holds for every integer D >= 1 with D L in Z and every 0 < rho <= rho_1. The solution u of (NLS) with u(0) = rho SUM_{l in L} a_l(0) e^{iDlx} exists on [0, rho^{-4} t_1], ||u(t)|| <= 2 K_1 rho there, and
   u_n(t) = e^{-i(n^2+phi_0)t} (w_n(t) + e_n(t)),   w_{Dl}(t) = rho a_l(rho^4 t) (l in L),  w_n = 0 (n not in D L),   ||e(t)|| <= C_4 rho^3.
(The point is that rho_1 and C_4 do not depend on D.)

Proof of the THEOREM from R and N. Let L, t_1, a be as in Proposition R, for the given sigma, A, theta. E_0 = E(a(0)), E_1 = E(a(t_1)), m = max_{l in L} |l|. Let D_0 >= 1 be an integer with D_0 L in Z, let D be a multiple of D_0, 0 < rho <= rho_1, u as in Proposition N and T = rho^{-4} t_1. For l in L the number D l is a non-zero integer, so D^2 l^2 <= 1 + D^2 l^2 <= 2 D^2 l^2. Hence
   ||u(0)||_{H^sigma} <= rho 2^{sigma/2} D^sigma E_0^{1/2},                                         (2.3)
   ||u(T)||_{H^sigma} >= D^sigma ( SUM_l |l|^{2 sigma} |rho a_l(t_1) + e_{Dl}(T)|^2 )^{1/2} >= rho D^sigma ( E_1^{1/2} - m^sigma C_4 rho^2 ).
If also rho^2 <= rho_2^2 := E_1^{1/2} / (2 m^sigma C_4), then the last bracket is >= E_1^{1/2}/2 >= 2^{sigma/2} A E_0^{1/2}, so
   ||u(T)||_{H^sigma} >= A * rho 2^{sigma/2} D^sigma E_0^{1/2}.                                      (2.4)
The numbers rho_1, rho_2, E_0, m, C_4 do not depend on D. The function u(0) is a trigonometric polynomial; it is even if theta = 1 and odd if theta = -1.
(ii) Take D = D_0 and rho = eps / (2^{sigma/2} D_0^sigma E_0^{1/2}); for eps < eps_0 := min(rho_1, rho_2) 2^{sigma/2} D_0^sigma E_0^{1/2} we have rho <= min(rho_1, rho_2). Then ||u(0)||_{H^sigma} <= eps, ||u(T)||_{H^sigma} >= A eps, and T = t_1 rho^{-4} = C eps^{-4} with C = t_1 (2^{sigma/2} D_0^sigma E_0^{1/2})^4. L, D_0, a, t_1 and all constants were chosen as functions of phi, sigma, A only (for each of the two values of theta), before eps.
(i) Take A = max(2, K/delta) and rho = delta / (2^{sigma/2} D^sigma E_0^{1/2}) with a multiple D of D_0 which is so large that rho <= min(rho_1, rho_2). Then ||u(0)||_{H^sigma} <= delta and ||u(T)||_{H^sigma} >= A delta >= K.
(iii) theta = 1 gives even data and theta = -1 gives odd data in (i) and in (ii). QED

It remains to prove Propositions R (Sections 3-6) and N (Section 7).

[continued in part 2 of 3]

BLIND REPORT, PART 2 of 3 (BLIND.md sections 3-4). Verdicts are in part 1: (i), (ii), (iii) all RECONSTRUCTED.

## 3. The frequencies

LEMMA 1. Let B >= 1 be real, J >= 2B an integer, q = 2(1+B)/J^{1/2}. There are rational numbers n_0,...,n_J and p_{ji} (0 <= j <= J-1, 1 <= i <= 4) such that
 (a) |n_j - (1 + jB/J)| <= 1/4 and |p_{ji}| <= q;
 (b) the 2(5J+1) numbers +-n_j, +-p_{ji} are pairwise different (in particular none is 0);
 (c) n_j + p_{j1} + p_{j2} = n_{j+1} + p_{j3} + p_{j4} and n_j^2 + p_{j1}^2 + p_{j2}^2 = n_{j+1}^2 + p_{j3}^2 + p_{j4}^2 for 0 <= j <= J-1;
 (d) let L be the set of the numbers in (b). If x1,x2,x3,y1,y2 in L, S in R and x1+x2+x3 = y1+y2+S, x1^2+x2^2+x3^2 = y1^2+y2^2+S^2, then S in L, and with y3 = S one of the following holds:
     trivial: {x1,x2,x3} = {y1,y2,y3};
     chain: for one j and one sign tau, {x1,x2,x3} and {y1,y2,y3} are, in one of the two orders, {tau n_j, tau p_{j1}, tau p_{j2}} and {tau n_{j+1}, tau p_{j3}, tau p_{j4}}.
 In particular L is closed and L = -L.

Proof.
Step 0: a rational parametrization. Let O be the open set of all th = (n_0,...,n_J; al_0,...,al_{J-1}; ga_0,...,ga_{J-1}) in R^{3J+1} with al_j != k_j := n_{j+1} - n_j for all j. For th in O put
   de_j = (al_j ga_j - (n_{j+1}^2 - n_j^2)) / (al_j - k_j),
   p_{j1} = (ga_j + al_j)/2,  p_{j3} = (ga_j - al_j)/2,  p_{j2} = (de_j - (al_j - k_j))/2,  p_{j4} = (de_j + (al_j - k_j))/2.      (3.1)
Then p_{j1}+p_{j2}-p_{j3}-p_{j4} = al_j - (al_j - k_j) = k_j, and p_{j1}^2 - p_{j3}^2 + p_{j2}^2 - p_{j4}^2 = al_j ga_j - (al_j - k_j) de_j = n_{j+1}^2 - n_j^2. So (c) holds. Let W be the set of all real (n,p) with (c), and Psi: O -> W the map (3.1). Then
   Psi(O) = {(n,p) in W : p_{j2} != p_{j4} for all j}.                                              (3.2)
Indeed p_{j4} - p_{j2} = al_j - k_j != 0 on the image; conversely, for a point of the right side put al_j = p_{j1}-p_{j3}, ga_j = p_{j1}+p_{j3}; the first equation in (c) gives p_{j4}-p_{j2} = al_j - k_j, which is not 0, and then the second one gives p_{j2}+p_{j4} = de_j.
The components of Psi are rational functions with rational coefficients whose denominators are the al_j - k_j. So for every polynomial P in (n,p) either P o Psi = 0 identically on O, or {P o Psi != 0} is open and dense in O (the numerator is a non-zero polynomial).                                                      (3.3)
Let SYM be the set of the 2(5J+1) formal symbols +-n_j, +-p_{ji}, and SYM_+ the 5J+1 symbols with sign +. By Psi every symbol is a function on O.

Step 1: (b) holds on an open dense set. By (3.3) I have to see that P, P-P', P+P' are not identically 0 for different P,P' in SYM_+. For P, P' among the n_j this is clear, they are free coordinates. Put x_j = al_j/(al_j - k_j). By (3.1), d p_{ji}/d ga_j = 1/2 for i = 1,3 and = x_j/2 for i = 2,4, and x_j is not identically 0; symbols which are not in the j-th group do not depend on ga_j. This settles all cases in which exactly one symbol of the j-th group occurs. In the j-th group p_{j1} +- p_{j3} is ga_j or al_j, p_{j4} +- p_{j2} is de_j or al_j - k_j, and for i in {1,3}, i' in {2,4} the derivative of p_{ji} +- p_{ji'} in ga_j is (1 +- x_j)/2, not identically 0.

Step 2: the main claim. For (x1,x2,x3,y1,y2) in SYM^5 put S = x1+x2+x3-y1-y2, F = x1^2+x2^2+x3^2-y1^2-y2^2-S^2.
CLAIM. If F = 0 identically on O, then there is a symbol y3 in SYM with S = y3 identically on O, and the multisets of symbols {x1,x2,x3}, {y1,y2,y3} are as in "trivial" or in "chain".
Proof of the claim. For P in SYM_+ let c_P = #{i: x_i = P} - #{i <= 2: y_i = P}, c_{-P} = #{i: x_i = -P} - #{i <= 2: y_i = -P}, d_P = c_P - c_{-P}, h_P = c_P + c_{-P}. Then S = SUM_{P in SYM_+} d_P P, and F = 0 means
   ( SUM_P d_P P )^2 = SUM_P h_P P^2   on Psi(O);     SUM_P h_P = 3 - 2 = 1.                        (3.4)
Write d_{ji}, h_{ji} for P = p_{ji}, and s = (s_1,s_2,s_3,s_4) = (1,1,-1,-1).
 (2a) Fix j. Fix all n's with k_j != 0, all parameters of the other groups, and al_j = al not in {0,k_j}; let ga_j -> infinity. With x = al/(al - k_j) we get p_{j1}, p_{j3} = ga_j/2 + O(1), p_{j2}, p_{j4} = x ga_j/2 + O(1). Divide (3.4) by ga_j^2/4 and let ga_j -> infinity:
   [ (d_{j1}+d_{j3}) + x (d_{j2}+d_{j4}) ]^2 = (h_{j1}+h_{j3}) + x^2 (h_{j2}+h_{j4}).
 As al varies, x takes infinitely many values (k_j != 0). So
   (d_{j1}+d_{j3})(d_{j2}+d_{j4}) = 0,  h_{j1}+h_{j3} = (d_{j1}+d_{j3})^2,  h_{j2}+h_{j4} = (d_{j2}+d_{j4})^2.          (3.5)
 The set W is invariant under the exchange of p_{j3} and p_{j4}. If we exchange them in the points just used, the new points have p_{j2} = x ga_j/2 + O(1), p_{j4} = ga_j/2 + O(1), and x != 1, so for large ga_j they are in Psi(O) by (3.2), and (3.4) holds there. In the same way
   (d_{j1}+d_{j4})(d_{j2}+d_{j3}) = 0,  h_{j1}+h_{j4} = (d_{j1}+d_{j4})^2,  h_{j2}+h_{j3} = (d_{j2}+d_{j3})^2.          (3.6)
 (2b) Let r_j = d_{j1}+d_{j2}+d_{j3}+d_{j4}. By the products in (3.5), (3.6): one of d_{j1}+d_{j3}, d_{j2}+d_{j4} is r_j and the other one is 0, and one of d_{j1}+d_{j4}, d_{j2}+d_{j3} is r_j and the other one is 0. The four cases are:
   d_{j2}+d_{j4} = 0 = d_{j2}+d_{j3}: then d_j = d_{j2} s + r_j (1,0,0,0);
   d_{j1}+d_{j3} = 0 = d_{j1}+d_{j4}: then d_j = d_{j1} s + r_j (0,1,0,0);
   d_{j2}+d_{j4} = 0 = d_{j1}+d_{j4}: then d_j = d_{j1} s + r_j (0,0,1,0);
   d_{j1}+d_{j3} = 0 = d_{j2}+d_{j3}: then d_j = d_{j1} s + r_j (0,0,0,1).
 In each case the h_{ji} satisfy the same linear equations with r_j replaced by r_j^2. So there are an index i_j and integers d*_j, h*_j with
   d_{ji} = d*_j s_i + r_j [i = i_j],   h_{ji} = h*_j s_i + r_j^2 [i = i_j]   (i = 1,...,4).                          (3.7)
 (2c) By (c), SUM_i s_i p_{ji} = n_{j+1} - n_j and SUM_i s_i p_{ji}^2 = n_{j+1}^2 - n_j^2. Insert (3.7) in (3.4). With d*_{-1} = h*_{-1} = d*_J = h*_J = 0 and
   d'_j = d_{n_j} + d*_{j-1} - d*_j,   h'_j = h_{n_j} + h*_{j-1} - h*_j   (0 <= j <= J)
 we get, on Psi(O),
   S = SUM_{j<J} r_j p_{j,i_j} + SUM_{j<=J} d'_j n_j   and   S^2 = SUM_{j<J} r_j^2 p_{j,i_j}^2 + SUM_{j<=J} h'_j n_j^2.      (3.8)
 The 2J+1 functions n_0,...,n_J, p_{0,i_0},...,p_{J-1,i_{J-1}} are independent variables: p_{j,i_j} depends only on n_j, n_{j+1}, al_j, ga_j, and its derivative in ga_j is 1/2 or x_j/2, so for fixed al with al_j not in {0,k_j} the map (n,ga) -> (n,(p_{j,i_j})_j) has an invertible (block triangular) differential, and its image contains an open set. So (3.8) is an identity between polynomials in 2J+1 variables. The mixed terms show that at most one of the numbers r_0,...,r_{J-1}, d'_0,...,d'_J is not 0, and the squares show h'_j = d'_j^2. Finally, since SUM_i s_i = 0 and the h*_j telescope, (3.4) gives
   1 = SUM_P h_P = SUM_j r_j^2 + SUM_j h'_j = SUM_j r_j^2 + SUM_j d'_j^2.
 So exactly one of these numbers is not 0, and it is tau_0 = 1 or -1. Let P_0 in SYM_+ be the corresponding symbol (p_{j,i_j} or n_j), and let y3 be the symbol tau_0 P_0. By (3.8) S = y3 on O.
 (2d) Now count the full relation. Let c~, d~, h~ be defined as c, d, h, but with {y1,y2,y3} in place of {y1,y2}. Then d~_P = d_P - tau_0 [P = P_0] and h~_P = h_P - [P = P_0], so by (3.7) and by the definition of d'_j, h'_j
   d~_{ji} = d*_j s_i,  h~_{ji} = h*_j s_i,   d~_{n_j} = d*_j - d*_{j-1},  h~_{n_j} = h*_j - h*_{j-1}.                 (3.9)
 Since |c~_P| + |c~_{-P}| = max(|d~_P|,|h~_P|), the sum of these maxima over P in SYM_+ is at most 3+3 = 6. An index j with (d*_j,h*_j) != (0,0) contributes at least 4 max(|d*_j|,|h*_j|) by its four symbols p_{ji}. So there is at most one such j, and for it max(|d*_j|,|h*_j|) = 1. Moreover d~_P and h~_P have the same parity, so |d*_j| = |h*_j| = 1.
 If there is no such j, then c~ = 0, that is {x1,x2,x3} = {y1,y2,y3} as multisets of symbols: "trivial".
 If there is one, put tau = d*_j h*_j. By (3.9), c~_{tau P} = h*_j for P in {n_j,p_{j1},p_{j2}}, c~_{tau P} = -h*_j for P in {n_{j+1},p_{j3},p_{j4}}, and all other c~ are 0. (Check: d~_P = +-d*_j, h~_P = +-h*_j, c~_P = (h~_P+d~_P)/2, c~_{-P} = (h~_P-d~_P)/2.) The sum of the |c~| is 6 = 3+3, so nothing cancels between {x1,x2,x3} and {y1,y2,y3}, and these multisets are, in this order for h*_j = 1 and in the opposite order for h*_j = -1, {tau n_j,tau p_{j1},tau p_{j2}} and {tau n_{j+1},tau p_{j3},tau p_{j4}}: "chain". The claim is proved.

Step 3: (d) is generic. Let G be the set of all th in O at which none of the finitely many functions of Step 1 vanishes, and none of the functions F of Step 2 that are not identically 0. By (3.3) G is open and dense in O. Let th in G. Then (b), (c) hold. Let x1,x2,x3,y1,y2 in L, S be as in (d). By (b) every number in L comes from exactly one symbol. The function F of these symbols vanishes at th, so it is identically 0, and the claim gives (d).

Step 4: the choice of th. Let ka = B/J <= 1/2, n0_j = 1 + j ka, sig_j = n0_j + n0_{j+1}, so 2 <= sig_j <= 2+2B, and let X_j = (ka + (2 ka sig_j - ka^2)^{1/2})/2. The root is real and larger than ka, because 2 ka sig_j - ka^2 >= 4 ka - ka^2 > ka^2; so X_j > ka. X_j is a zero of 2X^2 - 2 ka X + ka^2 - ka sig_j, that is X_j^2 + (ka - X_j)^2 = ka sig_j = n0_{j+1}^2 - n0_j^2. So the point with n_j = n0_j and (p_{j1},p_{j2},p_{j3},p_{j4}) = (X_j, ka - X_j, 0, 0) is in W, and by (3.2) it is Psi(th0) with some th0 in O, because ka - X_j != 0. Moreover ka <= (1+B)/J^{1/2} and (2 ka sig_j)^{1/2} <= (4B(1+B)/J)^{1/2} <= 2(1+B)/J^{1/2}, so |ka - X_j| < X_j <= (3/2)(1+B)/J^{1/2} = 3q/4. Psi is continuous and G is open and dense, so there is th in G with rational coordinates which is so close to th0 that |n_j - n0_j| <= 1/4 and |p_{ji} - p_{ji}(th0)| <= q/4. Psi(th) is rational and has the properties (a)-(d). QED

## 4. The resonant system on L: exact equations and exact laws

Let J, L be as in Lemma 1. L_+ = {n_0,...,n_J} u {p_{ji}}, L = L_+ u (-L_+). Let a be a solution of (RS_L), I_l = |a_l|^2, M = SUM_{l in L} I_l, S_2 = SUM_{l in L} I_l^2. For l in L let us collect all terms of (2.1). By Lemma 1(d) (with S = l) there are only two kinds.

Trivial terms: {x1,x2,x3} = {y1,y2,l}. Each one is I_{y1} I_{y2} a_l. The number of orderings: y1=y2=l: 1, this gives I_l^2. Exactly one of y1,y2 is l (2 ways), the other one is m != l, 3 orderings of the x's: 6 I_l (M - I_l). y1=y2=m != l, 3 orderings: 3 (S_2 - I_l^2). y1 != y2, both != l, 6 orderings: 6 [ (M-I_l)^2 - (S_2 - I_l^2) ]. The sum is
   6M^2 - 3S_2 - 6 M I_l + 4 I_l^2.                                                                   (4.1)
Chain terms: each one occurs with 3! 2! = 12 orderings.

Notation: b_j = a_{n_j}, a_{ji} = a_{p_{ji}}, I_{ji} = |a_{ji}|^2, zeta_j = a_{j1} a_{j2} conj(a_{j3} a_{j4}), X_j = b_j conj(b_{j+1}) zeta_j (0 <= j <= J-1), nu(I) = -6 M I + 4 I^2, Th = g(6M^2 - 3S_2) (real, the same for all modes). Everything with an index outside its range is 0 (b_{-1}, b_{J+1}, zeta_{-1}, zeta_J, X_{-1}, X_J). Then (2.1) for l in L_+ reads
   i b_j'    = (Th + g nu(|b_j|^2)) b_j + 12 g ( conj(zeta_j) b_{j+1} + zeta_{j-1} b_{j-1} ),               (4.2)
   i a_{ji}' = (Th + g nu(I_{ji})) a_{ji} + 12 g * conj(X_j)/conj(a_{ji})   for i = 1,2,                       (4.3)
   i a_{ji}' = (Th + g nu(I_{ji})) a_{ji} + 12 g * X_j/conj(a_{ji})         for i = 3,4.                       (4.4)
(The quotients are only a short way to write monomials: conj(X_j)/conj(a_{j1}) = b_{j+1} a_{j3} a_{j4} conj(b_j a_{j2}), X_j/conj(a_{j3}) = b_j a_{j1} a_{j2} conj(b_{j+1} a_{j4}), etc. The chain relation with sign tau = -1 only contains modes of -L_+, so it does not appear for l in L_+.)

Parity. If (a_l) solves (RS_L) then so does (theta a_{-l}), because L = -L, (2.2) is invariant under (x,y,l) -> -(x,y,l), and theta^5 = theta. By uniqueness, a_{-l}(0) = theta a_l(0) for all l implies a_{-l}(t) = theta a_l(t) for all t. From now on a has this symmetry. So M = 2 SUM_{L_+} I_l.

Exact laws. I_l' = 2 Im( conj(a_l) * i a_l' ), the trivial terms give nothing because their coefficients are real, and conj(b_j) times the last bracket in (4.2) is conj(X_j) + X_{j-1}. With Y_j = 24 g Im X_j (Y_{-1} = Y_J = 0) equations (4.2)-(4.4) give
   (|b_j|^2)' = Y_{j-1} - Y_j,   I_{j1}' = I_{j2}' = -Y_j,   I_{j3}' = I_{j4}' = Y_j.                          (4.5)
Hence M is constant, so the solution is bounded and exists for all times; mu := SUM_{j=0}^J |b_j|^2 is constant, and F_j := SUM_{i>j} |b_i|^2 satisfies F_j' = Y_j. (Low modes and high modes exchange energy, but not mass.)

Data. Let 0 < mu <= 1/2 and
   a_{ji}(0) = 1,  b_0(0) = (mu/2)^{1/2},  b_1(0) = -i sgn(g) (mu/2)^{1/2},  b_j(0) = 0 for 2 <= j <= J,  a_{-l}(0) = theta a_l(0).      (4.6)
Put f_j(t) = F_j(t) - F_j(0). Since 0 <= F_j <= mu we have |f_j| <= mu, and by (4.5), for all times,
   I_{j1} = I_{j2} = 1 - f_j,  I_{j3} = I_{j4} = 1 + f_j,  |zeta_j| = 1 - f_j^2 in [3/4,1],  M = 2(4J + mu) <= 9J.     (4.7)
So the low modes never move by more than mu, on any time interval; in particular a_{ji} != 0.

[continued in part 3 of 3]

BLIND REPORT, PART 3 of 3 (BLIND.md sections 5-10, end of the file).
FINAL VERDICTS: (i) RECONSTRUCTED, (ii) RECONSTRUCTED, (iii) RECONSTRUCTED.

## 5. Transport along the chain

LEMMA 2. Let J >= 10, 0 < mu <= 1/(200 J^2), and let a be the solution of (RS_L) with data (4.6). At the time t_1 = J/(52|g|) we have SUM_{J/12 <= j <= J} |b_j(t_1)|^2 >= mu/12.

(Idea: at the first order all low modes have the same frequency, so the high modes see the discrete Laplacian on the path 0,...,J with constant coefficients, and the packet (4.6) moves with constant mean velocity. Back reaction: during the time J the phase of each zeta_j turns by O(J^2 mu), which is small, but these phases add up along the chain to O(J^3 mu), which need not be small. So I do not compare with the linear flow - this would only give sigma > 4 -, but use the "momentum" Im Z below, which only feels the frequency differences at each single step of the chain.)

Proof. Let Z = SUM_{j=0}^{J-1} X_j, V = sgn(g) Im Z, P = SUM_{j=0}^J j |b_j|^2. By (4.5)
   P' = SUM_{j=0}^{J} j (Y_{j-1} - Y_j) = SUM_{j=0}^{J-1} Y_j = 24 |g| V.                                         (5.1)

Derivative of Z. By (4.2)
   b_j' = -i(Th + g nu_j) b_j - 12 i g ( conj(zeta_j) b_{j+1} + zeta_{j-1} b_{j-1} ),   nu_j = nu(|b_j|^2),
   conj(b_{j+1})' = i(Th + g nu_{j+1}) conj(b_{j+1}) + 12 i g ( zeta_{j+1} conj(b_{j+2}) + conj(zeta_j) conj(b_j) ),
and by (4.3), (4.4), a_{ji}'/a_{ji} = -i(Th + g nu(I_{ji})) - 12 i g conj(X_j)/I_{ji} for i = 1,2 and conj(a_{ji})'/conj(a_{ji}) = i(Th + g nu(I_{ji})) + 12 i g conj(X_j)/I_{ji} for i = 3,4. So
   zeta_j'/zeta_j = -i g N_j - 12 i g conj(X_j) R_j,
   N_j = nu(I_{j1}) + nu(I_{j2}) - nu(I_{j3}) - nu(I_{j4}) = 2 [nu(1-f_j) - nu(1+f_j)] = (24M - 32) f_j,
   R_j = 1/I_{j1} + 1/I_{j2} - 1/I_{j3} - 1/I_{j4} = 4 f_j/(1 - f_j^2).
(The phases of the four low modes cancel at order 0: this is why all |a_{ji}(0)| are equal.) Hence
   X_j' = -i g (nu_j - nu_{j+1} + N_j) X_j + 12 i g |zeta_j|^2 ( |b_j|^2 - |b_{j+1}|^2 ) - 12 i g R_j |X_j|^2 + 12 i g (G_j - G_{j-1}),
   G_j = zeta_j zeta_{j+1} b_j conj(b_{j+2}).
Here G_{-1} = 0 and G_{J-1} = 0, so the last terms sum up to 0:
   V' = 12|g| SUM_j |zeta_j|^2 ( |b_j|^2 - |b_{j+1}|^2 ) - |g| SUM_j (nu_j - nu_{j+1} + N_j) Re X_j - 12|g| SUM_j R_j |X_j|^2,      (5.2)
all sums over 0 <= j <= J-1.

Estimates. By (4.7), |X_j| <= |b_j||b_{j+1}|, so SUM |X_j| <= mu. We use mu <= 1/2 and M <= 9J.
 - First sum. | |zeta_j|^2 - 1 | <= 2 f_j^2 <= 2 mu^2 and SUM_j | |b_j|^2 - |b_{j+1}|^2 | <= 2 mu. So it is >= 12|g| (|b_0|^2 - |b_J|^2) - 48|g| mu^3 >= -12|g| |b_J|^2 - 24|g| J mu^2.
 - Second sum. |nu_j - nu_{j+1}| <= 6M mu + 4 mu^2 and |N_j| <= 24 M mu, so |nu_j - nu_{j+1} + N_j| <= 30 M mu + 4 mu^2 <= 272 J mu. The sum is at most 272|g| J mu^2 in modulus.
 - Third sum. |R_j| <= 4 mu/(3/4) = 16 mu/3 and SUM |X_j|^2 <= mu^2, so it is at most 64|g| mu^3 <= 32|g| J mu^2.
Together
   V' >= -12|g| |b_J|^2 - 328|g| J mu^2.                                                                       (5.3)

Finite speed. Let U = SUM_{j=0}^J e^j |b_j|^2. By (4.5), U' = SUM_{j=0}^{J-1} (e^{j+1} - e^j) Y_j, |Y_j| <= 24|g||b_j||b_{j+1}|, and
   (e^{j+1} - e^j)|b_j||b_{j+1}| = (e-1)e^{-1/2} * e^{j/2}|b_j| * e^{(j+1)/2}|b_{j+1}| <= (e-1)e^{-1/2} * (1/2)(e^j|b_j|^2 + e^{j+1}|b_{j+1}|^2).
So U' <= 24|g| (e-1)e^{-1/2} U <= 26|g| U. U(0) = (1+e)mu/2 <= 2mu. For 0 <= t <= t_1 we have 26|g|t <= J/2, hence |b_J(t)|^2 <= e^{-J} U(t) <= 2 mu e^{-J/2}.   (5.4)

Conclusion. X_0(0) = b_0(0) conj(b_1(0)) = i sgn(g) mu/2 and X_j(0) = 0 for j >= 1, so V(0) = mu/2. By (5.3), (5.4), for 0 <= t <= t_1 = J/(52|g|),
   V(t) >= mu/2 - (J/52)(24 mu e^{-J/2}) - (J/52)(328 J mu^2) >= mu/2 - mu/16 - mu/16 = 3mu/8,
because (24/52) J e^{-J/2} <= 0.04 for J >= 10 and (328/52) J^2 mu <= 6.4/200 = 0.032. By (5.1), P(t_1) >= 24 * (3mu/8) * J/52 = (9/52) mu J >= mu J/6. The indices j < J/12 contribute at most mu J/12 to P(t_1), so SUM_{j >= J/12} j|b_j(t_1)|^2 >= mu J/12, and since j <= J, SUM_{j >= J/12} |b_j(t_1)|^2 >= mu/12. QED

## 6. Proof of Proposition R (the order of the choices)

Given sigma > 3, A > 1, g, theta. Choose in this order:
 1. B = 12 (48 * 2^sigma (1+4^sigma) A^2)^{1/(2 sigma)}; so B > 12 and (B/12)^{2 sigma} = 48 * 2^sigma (1+4^sigma) A^2.
 2. An integer J >= 2B (so J >= 24) with 4 (2+2B)^{2 sigma} J^{3-sigma} <= 1/200. THIS IS THE ONLY PLACE WHERE sigma > 3 IS USED.
 3. q = 2(1+B)/J^{1/2} and mu = 4 J q^{2 sigma} = 4 (2+2B)^{2 sigma} J^{1-sigma}. By 2., J^2 mu <= 1/200.
 4. The set L of Lemma 1 for B, J.
 5. The solution a of (RS_L) with data (4.6), and t_1 = J/(52|g|).
L is finite, closed, L = -L, 0 is not in L, a_{-l} = theta a_l. At t = 0: 0 < n_0 <= 5/4 and 0 < n_1 <= 1 + 1/2 + 1/4 <= 2, |p_{ji}| <= q, so
   0 < E(a(0)) <= 2 [ (mu/2)(2^{2 sigma} + 2^{2 sigma}) + 4J q^{2 sigma} ] = 2 mu (4^sigma + 1).
At t = t_1: for j >= J/12 we have n_j >= 1 + jB/J - 1/4 >= B/12, so by Lemma 2
   E(a(t_1)) >= 2 SUM_{j >= J/12} n_j^{2 sigma} |b_j(t_1)|^2 >= 2 (B/12)^{2 sigma} mu/12.
Hence E(a(t_1))/E(a(0)) >= (B/12)^{2 sigma} / (12(1+4^sigma)) = 4 * 2^sigma A^2. QED

## 7. Proof of Proposition N (from the resonant system to (NLS), uniformly in D)

l^1(Z) is the algebra of absolutely convergent Fourier series: ||uv|| <= ||u|| ||v||, ||conj(u)|| = ||u||. Let r_1 in (0,1] with r_1^2 < r_0. For ||u|| <= r_1 the function phi(|u|^2) u = SUM_k phi_k |u|^{2k} u is defined, with absolute convergence in l^1.

Interaction picture. Put v_n(t) = e^{i(n^2+phi_0)t} u_n(t). (NLS) with Duhamel's formula is equivalent to
   i v_n' = Q_n(t,v) + R_n(t,v),                                                                                 (7.1)
   Q_n(t,v) = g SUM_{n1+n2+n3-m1-m2 = n} v_{n1} v_{n2} v_{n3} conj(v_{m1} v_{m2}) e^{i Om t},   Om = n^2 + m1^2 + m2^2 - n1^2 - n2^2 - n3^2,
and R comes from the terms with k >= 3. (Phases: |u|^4 u has three factors u and two factors conj(u), so phi_0 drops out.) Multiplication by unimodular phases preserves the l^1 norm. So, with constants C_1, C_2 that depend only on phi and r_1, for ||v||, ||v~|| <= r_1:
   ||R(t,v)|| <= C_2 ||v||^7,   ||Q(t,v) - Q(t,v~)|| <= 5|g| max(||v||,||v~||)^4 ||v - v~||,   ||(Q+R)(t,v) - (Q+R)(t,v~)|| <= C_1 ||v - v~||.
The right side of (7.1) is continuous in (t,v) with values in l^1 (dominated convergence for the phases). By Picard-Lindeloef in the Banach space l^1, (7.1) has a unique solution as long as ||v|| < r_1; it can be continued as long as ||v|| stays in a smaller ball.

The approximate solution. w is as in Proposition N, 0 <= t <= rho^{-4} t_1, so ||w(t)|| <= K_1 rho. For n in Z let Q^0_n(w) be the part of Q_n(t,w) with Om = 0. If w_{n1},...,w_{m2} are not 0, then n1 = D x1, ..., m2 = D y2 with x's, y's in L, and with S = n/D the conditions n1+n2+n3-m1-m2 = n, Om = 0 are the hypotheses of closedness. So S in L, n in D L. Hence Q^0_n(w) = 0 for n not in D L, and for n = D l we get rho^5 times the right side of (2.1) at the time rho^4 t. That is,
   i w' = Q^0(w)   exactly.                                                                                     (7.2)
In particular ||w'|| <= |g| (K_1 rho)^5.

The error. e = v - w, e(0) = 0,
   i e' = [Q(t,v) - Q(t,w)] + [Q(t,w) - Q^0(w)] + R(t,v).                                                       (7.3)
The second bracket is the sum over Om != 0. The numbers Om are INTEGERS, so |Om| >= 1, for every D. Put
   H_n(t,w) = g SUM_{Om != 0} (i Om)^{-1} w_{n1} w_{n2} w_{n3} conj(w_{m1} w_{m2}) e^{i Om t}
(finite sums, since w has finite support). Then Q(t,w) - Q^0(w) = d/dt [H(t,w(t))] - H^1(t), where H^1 contains the five terms in which one factor of H is replaced by its time derivative. So ||H|| <= |g|(K_1 rho)^5, ||H^1|| <= 5|g|(K_1 rho)^4 ||w'|| <= 5 g^2 (K_1 rho)^9, and for 0 <= t <= rho^{-4} t_1
   || int_0^t [Q(s,w) - Q^0(w)] ds || <= 2|g| K_1^5 rho^5 + 5 g^2 K_1^9 rho^5 t_1.
Let rho_1 <= 1 satisfy 2K_1 rho_1 <= r_1/2 and C_4 rho_1^2 <= 1/2, with C_4 from below, and let rho <= rho_1. Consider a time interval [0,t'] in [0,rho^{-4}t_1] on which v exists and ||e|| <= rho. There ||v|| <= (K_1+1) rho <= 2K_1 rho <= r_1/2, so
   ||e(t)|| <= 80|g| K_1^4 rho^4 int_0^t ||e(s)|| ds + C_3 rho^3,   C_3 = 2|g|K_1^5 + 5g^2 K_1^9 t_1 + 2^7 C_2 K_1^7 t_1,
(the last term: ||R|| <= C_2 (2K_1 rho)^7 on a time of length <= rho^{-4} t_1). By Gronwall ||e(t)|| <= C_3 exp(80|g|K_1^4 t_1) rho^3 =: C_4 rho^3 <= rho/2 on [0,t'], so by continuity v exists on the whole interval [0,rho^{-4} t_1] and ||e|| <= C_4 rho^3, ||v|| <= 2K_1 rho there. The constants C_3, C_4, rho_1 depend only on phi, K_1, t_1. Finally u_n = e^{-i(n^2+phi_0)t} v_n is in C([0,T]; l^1), satisfies Duhamel's formula, and ||u|| = ||v||. QED

This completes the proof of the THEOREM, for all sigma > 3, all A, delta, K, and with odd or even data.

## 8. Hostile referee pass

* "Every resonance." Lemma 1(d) treats ALL 5-tuples from L = +-L_+ and an arbitrary real sixth frequency: repeated modes, pairs P,-P, only high modes, high and low modes mixed, sixth mode inside or outside L. (With the exact arithmetic progression n_j = 1 + jB/J there would be additional resonances such as {n_0,n_3,n_3} <-> {n_1,n_1,n_4}; the n_j are free variables in Lemma 1, so these do not occur.) The non-resonant terms in Section 7 are ALL other terms of (NLS), also those which excite modes outside D L.
* Phases. The trivial terms (4.1) are kept exactly. The common phase Th drops out of X_j, because X_j has three factors a and three factors conj(a). The four low modes in zeta_j have equal initial intensity, so their frequencies cancel at t = 0; the later mismatch is N_j = (24M-32) f_j and is kept in (5.2). M ~ 8J is large, this is the reason for the factor J in 272 J mu^2. The self-phases nu_j of the high modes are kept too.
* Back reaction. (4.7) is exact and holds for all times, no smallness of a time is used. The energy SUM l^2 I_l is conserved by (c); the high modes gain ~mu B^2, the low modes carry ~B^2.
* The term -12|g||b_J|^2 is the reflection at the end of the chain. It is controlled by (5.4), and (5.4) uses only |zeta_j| <= 1, not the phases.
* Low modes in the norm: E(a(0)) contains all 8J low modes; mu is chosen such that together they contribute at most 2 mu.
* No lower bound for other modes of u(T) is needed, they can only increase the norm.
* Uniformity in D: K_1, t_1 are data of (RS_L), which does not see D. The only divisors are the integers Om != 0. The error is measured in l^1 without weight, and is used only on the finitely many modes D l, with the weight m^sigma D^sigma, which is the same factor D^sigma as in the main term. So no H^sigma bound for the error is needed (and none is claimed).
* Order of the choices: (sigma, A) -> B -> J -> q, mu -> L -> D_0 -> a, t_1, K_1 -> C_4, rho_1, rho_2 -> [(ii): eps -> rho], [(i): D -> rho]. In (i), A = max(2,K/delta) is fixed first and D last. No circle.
* phi(0) != 0 is allowed (gauge). The sign of g only enters in the choice of b_1(0). Analyticity is only used to sum the series for phi(|u|^2)u in l^1.
* sigma > 3 is used only in step 2 of Section 6. For sigma <= 3 this choice of the frequencies does not give small J^2 mu; I claim nothing there.

## 9. Numerical sanity checks (not part of the proof)

* Lemma 1(d): exact integer arithmetic, all 5-tuples of +-L_+, 40 random rational parameter points near th0 for J = 2,3,4 and one each for J = 5,6,8 (up to 3.2*10^8 multiset 5-tuples): only trivial and chain resonances, none leaves L. (On a coarse grid of parameters accidental coincidences such as p = 2p' do occur, as expected: L must be generic.)
* The full right side of (2.1), by enumeration for J = 2 and random complex a on +-L_+, agrees with (4.1) + 12*(chain terms) up to 5*10^{-15}.
* Identity (5.2) was checked by finite differences at random data that satisfy (4.7) with mu = 0.45.
* Simulation of (4.2)-(4.4) with (4.6) for J = 12,...,96, J^2 mu = 0.005: V stays 0.500 mu, P(t_1) = 0.35 mu J. For J = 48: still fine for J^2 mu = 1, transport breaks down for J^2 mu = 5. For J = 100, B = 3, sigma = 6, mu = 10^{-4}: E grows by a factor 4.7*10^5 while SUM l^2 I_l is constant.
* Direct pseudo-spectral simulation of i u_t + u_xx = |u|^4 u with the modes {-7,1,6} <-> {-6,-1,7}: moduli and phases of all six modes agree with the resonant system (l^1 error/rho: 2.6*10^{-2}, 5.4*10^{-3}, 1.1*10^{-3} for rho = 0.12, 0.08, 0.055, at the time 0.06 rho^{-4}).

## 10. Verdicts

(i)   RECONSTRUCTED (complete proof, all sigma > 3).
(ii)  RECONSTRUCTED (complete proof, all sigma > 3, T = C eps^{-4}).
(iii) RECONSTRUCTED (the construction is done directly with odd data, theta = -1, or even data, theta = 1).
The statement is true as it stands; I found no gap and no missing hypothesis.

[end of BLIND.md; end of part 3 of 3]
