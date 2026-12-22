<!-- Blind reconstruction: P128, Theorem G (sparse symmetric Cantor sets with e_i = O(1/i) and divergent sum of the R_i are in the class U) and Theorem H (explicit example with 0 < beta <= 1); result: reconstructed.
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-9b260025-bbf6-55e9-8f9a-a4518b9bd252) that saw only the statement, the facts (F1), (F2), (F3), and one sentence of hint, not our proof; last part sent 19:38 UTC, 22 December 2026;
2 part(s), joined here without changes by the coordinator. No human has checked this text. -->

VERDICTS (blind proof, Cantor sets on the circle): THEOREM 1: RECONSTRUCTED. ITS EXAMPLE WITH beta = 1: RECONSTRUCTED. THEOREM 2: RECONSTRUCTED. All statements are true as stated; complete proof, explicit errors, no compactness argument; explicit choice nu_i = (1/2)exp(-8i/R_i), n_i = least integer >= 2 with 2^{1-n_i} <= nu_i.
Further property of Phi that is needed: int_l Im Phi = 0 on each gap makes Phi almost real above E. Key step: g(Phi/m_i) is subharmonic, g = Green function of C\[-1,1]; this gives m_{i-1} <= m_i cosh(e_i log(1/m_i) + small) instead of exp.
Rules kept: repository not opened, no web search, no git, no other agents. Finished before 20:50, so there is no separate interim report.
Complete text of BLIND.md in 2 messages. PART 1 of 2 = Sections 0-5. Part 2 (Sections 6-11) follows at once.

=====================================================

# BLIND proof: uniqueness for sparse symmetric Cantor sets on the circle (Theorems 1 and 2)

Started: Tue Dec 22 2026, 19:22 UTC. (Log at the end.)

## 0. Statement (word for word)

SETTING. T = R/2piZ is the unit circle; points are given by their angles; |A| is the length of a set A. Let L_0 in (0,2pi) and let eps_j in (0,1) for j >= 1. Let E be the symmetric Cantor set that is obtained from a closed arc E_0 of length L_0 if in step j = 1, 2, ... one removes from each of the 2^{j-1} remaining arcs the open middle arc of relative length eps_j. Let P_k = prod_{j<=k}(1-eps_j). The gaps of E are the components of T \ E (the arc T \ E_0 and the arcs that were removed). Let J_E be the space of all functions Phi, continuous on the closed unit disc and analytic inside, with Phi(0) = 0 and integral_l Im Phi dtheta = 0 for every gap l of E. For |E| = 0 we say that E is in the class U if Phi = 0 is the only function in J_E with Re Phi = 0 on E. (Background: this holds if and only if every real function u that is harmonic in the disc, C^1 up to the circle, and satisfies u = 0 and D_n u = 0 on E vanishes identically; Phi = z(u_x - i u_y).)

THEOREM 1. Let e_1, e_2, ... in (0,1/2] with sup_i i e_i < infinity, let R_i = prod_{m<=i}(1-e_m) -> 0 and sum_i R_i = infinity. Then there are integers n_i >= 2 and numbers nu_i > 0, which depend only on the sequence (e_m), with the following property. Let 0 = j_0 < j_1 < j_2 < ... with j_i - j_{i-1} >= n_i, let eps_{j_i} = e_i, and let 0 < eps_j <= nu_i 2^{j-j_i} for j_{i-1} < j < j_i. Then |E| = 0 and E IS in the class U.
EXAMPLE. e_i = min(1/2, beta/i) with 0 < beta <= 1, in particular the critical case beta = 1.

THEOREM 2 (an explicit set). Let 0 < beta <= 1, let eps_j = beta/i if j = 2^i with an integer i >= 2, and eps_j = 2^{-j} for all other j >= 1. Then |E| = 0 and E is in the class U.

FACTS that you may use without proof. (F1) If |E| = 0 and E is not in U, then there is a function Phi in J_E, Phi not 0, with Phi = 0 on E (real and imaginary part; E is perfect). (F2) For the converse direction it is known that for sum_i R_i < infinity (and j_i that grow fast enough, other eps_j small enough) E is NOT in U; so the condition sum R_i = infinity cannot be dropped, and for beta > 1 the example is false. (F3) sum_k P_k = infinity alone does not imply that E is in U.

HINT (one sentence): let m_i be the maximum of |Phi| a little above those points of the circle that are not close to a gap of the first i large steps, compare m_{i-1} with m_i in the rescaled, almost periodic problem of one cell (period = arc length before step i, one gap of relative length e_i), where harmonic measure gives m_{i-1} <= m_i exp(x_i) with x_i = e_i log(1/m_i), and use that Phi is almost REAL above those points: this gives a real gain exp(-c min(x_i,1)), and for small x_i even m_{i-1} <= m_i exp(4 x_i^2); then study the recursion for log(1/m_i) together with Jensen's inequality.

## 1. Verdicts

Theorem 1: RECONSTRUCTED. Example with beta = 1: RECONSTRUCTED. Theorem 2: RECONSTRUCTED.
Complete proof in Sections 3-7, all errors explicit, no compactness argument. Both theorems follow from one general statement (Theorem A). (F1) is proved in (4.1); (F2), (F3) are not used. The step from level i to level i-1 is m_{i-1} <= m_i cosh(e_i log(1/m_i) + small), which contains both estimates of the hint.

## 2. Could the statement be false?

Let m_i be as in the hint, y_i = log(1/m_i).
(a) Size information alone is not enough. Harmonic measure gives (1-e_i) y_i <= y_{i-1}, i.e. R_i y_i is non-increasing; Jensen gives R_i y_i <= const. Both allow y_i = c/R_i -> infinity. And they must allow it: every closed set with |E| = 0 is the zero set of some Phi != 0 in the disc algebra (Fatou). So the conditions int_l Im Phi = 0 have to be used for each gap, not only through a bound.
(b) What they give: at a point above E whose height is large compared with the gaps nearby, Phi is almost REAL. Model cell: period 1, one gap of relative length e, |F| <= 1 on the gap, F real and |F| <= m on the rest. Then the bound at infinity is not m e^{ey} but essentially m cosh(ey) (Lemma 1), and this is sharp: F = m cosh(y q), q = harmonic measure of the gap + i * conjugate function.
(c) So the true recursion is y_i = y_{i-1} + log cosh(e_i y_i). With e_i = beta/i and y_i = a i it requires a = log cosh(beta a). Since log cosh x < x for x > 0, there is no solution a > 0 for beta <= 1, and there is one for beta > 1. This agrees with (F2) and shows that the critical case beta = 1 belongs to U. No counterexample; the statement is true.

## 3. A general theorem; Theorems 1 and 2 follow from it

THEOREM A. Let 0 = j_0 < j_1 < j_2 < ... be integers, e_i := eps_{j_i} <= 1/2, R_i := prod_{m<=i}(1-e_m), R_0 = 1,
   s_i := 2^{1-(j_i-j_{i-1})} + sum_{j_{i-1}<j<j_i} eps_j.
Assume (A1) C_0 := sup_i i e_i < infinity; (A2) R_i -> 0 and sum_i R_i = infinity; (A3) sum_i s_i^{1/8} exp(A/R_i) < infinity for every A > 0. Then |E| = 0 and E is in the class U.

Theorem 1 from Theorem A. Put nu_i := (1/2) exp(-8i/R_i) and let n_i >= 2 be the smallest integer with 2^{1-n_i} <= nu_i. They depend only on (e_m). For j_i, eps_j as in Theorem 1: sum_{j_{i-1}<j<j_i} eps_j <= nu_i sum_{j<j_i} 2^{j-j_i} <= nu_i, so s_i <= 2 nu_i = exp(-8i/R_i) and s_i^{1/8} exp(A/R_i) <= exp(-(i-A)/R_i) <= exp(-(i-A)) for i >= A. This is (A3). []
Example. e_i = min(1/2,beta/i), 0 < beta <= 1: i e_i <= beta; sum e_i = infinity, so R_i -> 0; for i >= 2 e_i <= 1/i, so R_i >= (1/2) prod_{m=2}^i (1-1/m) = 1/(2i) and sum R_i = infinity. beta = 1 is included.
Theorem 2 from Theorem A. Let j_0 = 0, j_i = 2^{i+1} for i >= 1, so e_i = beta/(i+1) <= 1/2 and the steps 1,2,3 are small steps. i e_i <= 1; R_i -> 0; R_i >= prod_{m=2}^{i+1}(1-1/m) = 1/(i+1), so sum R_i = infinity. For i >= 2: j_i - j_{i-1} = 2^i and sum_{2^i<j<2^{i+1}} 2^{-j} < 2^{-2^i}, so s_i < 3*2^{-2^i} and s_i^{1/8} exp(A/R_i) <= 2 * 2^{-2^{i-3}} e^{A(i+1)}, which is summable. []

## 4. Preliminaries for Theorem A

(4.1) (this is (F1)) |E| = L_0 lim P_k <= L_0 lim R_i = 0. Let Phi in J_E, Re Phi = 0 on E. Then Phi = 0 on E: let a be the left end point of E_0 and v(t) = int_a^t Im Phi. For b in E the set [a,b] \ E is a union of gaps and |E| = 0, so v(b) = 0. As v is C^1, v = 0 on E and E is perfect, v' = Im Phi = 0 on E.
So we must show: Phi in J_E and Phi = 0 on E imply Phi = 0. ASSUME Phi != 0 and normalise |Phi| <= 1 (J_E is a real vector space).

(4.2) Poisson kernel P_r(x) = (1/2pi)(1-r^2)/((1-r)^2 + 4r sin^2(x/2)). For 1/2 <= r < 1, h = 1-r, 0 < D <= pi:
   max P_r <= 1/(pi h),   Var_T(P_r) = 2(max-min) <= 2/(pi h),   int_{D<=|x|<=pi} P_r <= pi h/D.
(The last one: sin^2(x/2) >= x^2/pi^2, 4r >= 2, 1-r^2 <= 2h give P_r(x) <= pi h/(2x^2).)

(4.3) The function g. For zeta in C write zeta = (W+1/W)/2 with |W| >= 1 and put g(zeta) = log|W| = log|zeta + sqrt(zeta^2-1)|. This is the Green function of C\[-1,1] with pole at infinity, extended by 0: g >= 0 is continuous on C, harmonic off [-1,1] and 0 on [-1,1], hence subharmonic in C. So g(F) is subharmonic for analytic F.
 (g1) |zeta| <= cosh g(zeta), because |W+1/W| <= |W|+1/|W|.
 (g2) If |zeta| <= 1/m with 0 < m <= 1, then g(zeta) <= log((1+sqrt2)/m), because |W| <= |zeta| + (|zeta|^2+1)^{1/2}.
 (g3) If |zeta| <= 1, then g(zeta) <= |Im zeta|^{1/2}. Proof: zeta = a+ib, b != 0, S = sinh^2 g(zeta) > 0. zeta lies on the ellipse a^2/(1+S) + b^2/S = 1, i.e. S^2 + (1-a^2-b^2) S = b^2. As a^2+b^2 <= 1, S <= |b|, and g <= sinh g <= |b|^{1/2}. []

LEMMA 1 (one cell). Let F be analytic in |z| < 1, |F| <= 1, 0 < rho < 1, 0 < m <= 1, eta >= 0, B a measurable subset of T, and let |F(rho e^{it})| <= m, |Im F(rho e^{it})| <= eta m for all t not in B. Then for |z| < rho
   |F(z)| <= m cosh( eta^{1/2} + omega log((1+sqrt2)/m) ),   omega = harmonic measure of {rho e^{it}: t in B} in {|z|<rho} at z.
Proof. g(F/m) is continuous and subharmonic; on |z| = rho it is <= eta^{1/2} for t not in B by (g3), and <= log((1+sqrt2)/m) for t in B by (g2). So g(F(z)/m) <= eta^{1/2} + omega log((1+sqrt2)/m). Apply (g1). []

## 5. The levels

Let E_k be the set after step k. K_i := E_{j_i} consists of arcs of equal length l'_i; E_{j_i - 1} consists of arcs J of equal length l_i; l'_i = (1-e_i) l_i/2. Let n = j_i - j_{i-1}, sigma_i = sum_{j_{i-1}<j<j_i} eps_j, so s_i = 2^{1-n} + sigma_i, and q_i := s_i^{1/4}. An arc I of K_{i-1} contains 2^{n-1} arcs J. Hence
 (5.1) l_i <= 2^{1-n} l'_{i-1}; the gaps of the steps j_{i-1} < j < j_i inside I have total length <= sigma_i l'_{i-1}; every gap contained in I has length <= s_i l'_{i-1} (gaps of steps >= j_i lie in arcs J).
Put kappa_i := q_{i+1}, h_i := q_{i+1}^2 l'_i,
   Good_i := { t in K_i : t has distance >= kappa_i l'_i from the end points of its arc of K_i },   z_i(t) := (1-h_i) e^{it},
   m_i := max{ |Phi(z_i(t))| : t in Good_i },  y_i := log(1/m_i),  Y_i := y_i + log(1+sqrt2).
By (A3) q_i -> 0. Fix i_0 >= 1 with q_i <= 1/4 for i >= i_0; from now on i >= i_0. Then h_i < 2pi/16 < 1/2, and 0 < m_i <= 1, because Phi != 0 and Good_i contains arcs.

(5.2) y_i -> infinity. Indeed Phi is uniformly continuous on the closed disc, Phi = 0 on E, and z_i(t) has distance <= h_i + l'_i -> 0 from E (the end points of the arcs of K_i belong to E).

(5.3) Jensen: there is A = A(Phi,E) with y_i <= A/R_i. Indeed Phi = z^k Psi, Psi(0) != 0, and Jensen's inequality for Psi on |z| = 1-h_i >= 1/2 gives
   log|Psi(0)| <= k log 2 + (1/2pi) int log|Phi((1-h_i)e^{it})| dt <= k log 2 - y_i |Good_i|/(2pi),
while |Good_i| = (1-2kappa_i) L_0 P_{j_i} >= (L_0/2) R_i prod'(1-eps_j), the product over all j not in {j_1,j_2,...}; it is positive since sum' eps_j <= sum s_i < infinity.

(5.4) Phi is almost real: |Im Phi(z_i(t_0))| <= 4 q_{i+1} for t_0 in Good_i.
Proof. Let I be the arc of K_i that contains t_0 and P(t) = P_{1-h_i}(t-t_0). As |E| = 0, Im Phi(z_i(t_0)) = sum_l int_l P Im Phi over all gaps l. The gaps not contained in I lie in T\I; they give at most int_{T\I} P <= pi h_i/(kappa_i l'_i) = pi q_{i+1}. For l in I we use int_l Im Phi = 0:
   |int_l P Im Phi| = |int_l (P - min_l P) Im Phi| <= |l| Var_l(P) <= s_{i+1} l'_i Var_l(P)   by (5.1);
the sum over these l is <= s_{i+1} l'_i * 2/(pi h_i) = (2/pi) s_{i+1}/q_{i+1}^2 = (2/pi) q_{i+1}^2. Total <= 4 q_{i+1}. []

(END OF PART 1)

BLIND proof (Cantor sets on the circle), PART 2 of 2 = Sections 6-11 of BLIND.md. VERDICTS: Theorem 1 RECONSTRUCTED; Example with beta = 1 RECONSTRUCTED; Theorem 2 RECONSTRUCTED. Nothing is missing.
Notation from part 1: K_i = set after step j_i (arcs of length l'_i), l_i = arc length before step j_i, n = j_i-j_{i-1}, sigma_i = sum of the small eps_j between j_{i-1} and j_i, s_i = 2^{1-n}+sigma_i, q_i = s_i^{1/4}, kappa_i = q_{i+1}, h_i = q_{i+1}^2 l'_i, z_i(t) = (1-h_i)e^{it}, m_i = max |Phi(z_i)| over Good_i, y_i = log(1/m_i), Y_i = y_i+log(1+sqrt2), A = Jensen constant of Phi (y_i <= A/R_i).

=====================================================

## 6. From level i to level i-1

PROPOSITION 2. Let f(x) = log cosh x. For i > i_0
   (6.1)  Y_i <= Y_{i-1} + f(e_i Y_i) + delta_i,   delta_i := 2 q_{i+1}^{1/2} e^{y_i/2} + (2 q_{i+1} + 5 q_i) Y_i,   and sum_i delta_i < infinity.
Proof. Let t_0 in Good_{i-1}, z_0 = z_{i-1}(t_0), I the arc of K_{i-1} that contains t_0. Apply Lemma 1 to F = Phi, rho = 1-h_i, m = m_i, B = T\Good_i, eta = 4 q_{i+1}/m_i (by (5.4)).
Estimate of omega. omega = int_B P_r(t-t_0) dt with r = (1-h_{i-1})/(1-h_i). By (5.1), h_i <= l'_i/16 <= l_i/32 <= s_i l'_{i-1}/32 = q_i^2 h_{i-1}/32 <= h_{i-1}/2. So h' := 1-r = (h_{i-1}-h_i)/(1-h_i) lies in [h_{i-1}/2, h_{i-1}], and r >= 1/2. B is contained in the union of the following three parts.
 (alpha) T\I: at most pi h'/(kappa_{i-1} l'_{i-1}) <= pi q_i.
 (beta) Gaps of the steps j_{i-1} < j < j_i inside I: at most sigma_i l'_{i-1}/(pi h') <= (2/pi) sigma_i/q_i^2.
 (gamma) J\Good_i for the arcs J of E_{j_i - 1} inside I: |J\Good_i| = l_i - 2(1-2kappa_i) l'_i = l_i (1-(1-2kappa_i)(1-e_i)) <= b l_i with b := e_i + 2q_{i+1} <= 1. So int_{J\Good_i} P_r <= b l_i max_J P_r <= b ( int_J P_r + l_i Var_J(P_r) ). Sum over J: at most b (1 + 2 l_i/(pi h')) <= b + (4/pi) l_i/h_{i-1} <= e_i + 2q_{i+1} + (4/pi) 2^{1-n}/q_i^2.
Since s_i = q_i^4: omega <= e_i + 2q_{i+1} + pi q_i + (4/pi) q_i^2 <= e_i + 2q_{i+1} + 5q_i.
Lemma 1 gives |Phi(z_0)| <= m_i cosh( 2 (q_{i+1}/m_i)^{1/2} + omega Y_i ) <= m_i cosh(e_i Y_i + delta_i). t_0 in Good_{i-1} is arbitrary, so m_{i-1} <= m_i cosh(e_i Y_i + delta_i), i.e. y_i <= y_{i-1} + f(e_i Y_i + delta_i) <= y_{i-1} + f(e_i Y_i) + delta_i, because 0 <= f' = tanh <= 1 on [0,infinity).
Summability. By (5.3), e^{y_i/2} <= e^{A/R_i} and Y_i <= (A+1)/R_i <= (A+1) e^{1/R_i}. As R_{i+1} <= R_i and q_i <= q_i^{1/2} = s_i^{1/8}, we get delta_i <= C s_{i+1}^{1/8} e^{(A+1)/R_{i+1}} + C s_i^{1/8} e^{1/R_i} with C = C(A). Use (A3). []

## 7. The recursion

LEMMA 3. Let e_i in (0,1/2] satisfy (A1), (A2). Let Y_i >= 0, delta_i >= 0, sum delta_i < infinity and Y_i <= Y_{i-1} + f(e_i Y_i) + delta_i for all large i. Then (Y_i) is bounded.
Proof. We use f(x) <= x and f(x) <= x^2/2 for x >= 0. Let a := 1/(8(1+C_0)^2) and let N >= 1 be so large that the recursion holds and delta_i <= a/4 for i > N.
Case A: Y_k <= a k for some k >= N. Claim: for all i > k
   (7.1)  Y_i <= (1+1/(4i)) (Y_{i-1}+delta_i)   and   Y_i <= a i.
Induction: let Y_{i-1} <= a(i-1). From f(x) <= x and e_i <= 1/2: Y_i <= 2(Y_{i-1}+delta_i) <= 2 a i. So x := e_i Y_i <= 2 C_0 a, and f(x) <= x^2/2 <= C_0 a x <= C_0^2 a Y_i/i <= Y_i/(8i). Hence Y_i (1-1/(8i)) <= Y_{i-1}+delta_i, which gives the first part of (7.1) (1/(1-s) <= 1+2s for 0 <= s <= 1/2). Then Y_i <= (1+1/(4i)) a (i-3/4) <= a i. This proves the claim.
Iterating (7.1): Y_i <= prod_{k<m<=i}(1+1/(4m)) (Y_k + sum delta_m) <= C i^{1/4}. So f(e_i Y_i) <= (C_0 C i^{1/4}/i)^2/2 <= C' i^{-3/2}, which is summable, and the recursion shows that Y_i is bounded.
Case B: Y_i > a i for all i >= N. The function x - f(x) is increasing and concave on [0,infinity) and vanishes at 0, so x - f(x) >= c min(x,1), c := 1 - log cosh 1 > 0.56. With x_i := e_i Y_i the recursion becomes (1-e_i) Y_i + c min(x_i,1) <= Y_{i-1} + delta_i. Multiply by R_{i-1} <= 1:
   R_i Y_i + c R_{i-1} min(x_i,1) <= R_{i-1} Y_{i-1} + delta_i.
Summation over i > N gives sum_{i>N} R_{i-1} min(x_i,1) < infinity. Now x_i >= a i e_i and i e_i <= C_0, so min(x_i,1) >= min(a,1/C_0) i e_i. Therefore sum_i i e_i R_{i-1} < infinity. But e_i R_{i-1} = R_{i-1} - R_i and R_i -> 0, so
   sum_{i>=1} i (R_{i-1}-R_i) = sum_{k>=1} sum_{i>=k} (R_{i-1}-R_i) = sum_{k>=1} R_{k-1} = infinity,
a contradiction. So Case B does not occur. []

END OF THE PROOF OF THEOREM A. By Proposition 2 and Lemma 3, Y_i is bounded. By (5.2), Y_i -> infinity. Contradiction; so Phi = 0. []

## 8. Referee pass

1. Order of the choices: (e_m) -> R_i -> nu_i, n_i -> j_i, eps_j -> E, q_i, kappa_i, h_i, i_0 -> Phi -> A, N. The numbers n_i, nu_i do not see Phi. Phi enters only through A in (5.3), and (A3) is required for every A; this only changes from which i on the errors are small.
2. Absolute versus relative errors. (5.4) is an absolute error, but it must be small relative to m_i. This is where Jensen is needed: m_i >= exp(-A/R_i), and q_{i+1} beats every exp(A/R_i).
3. Points near end points of gaps are in B; there only |Phi| <= 1 is used. They cost the relative length 2 kappa_i = 2 q_{i+1}, which is multiplied by Y_i <= (A+1)/R_i and is summable.
4. Small gaps: they need not be short compared with l_i (in Theorem 2 the first ones after step j_{i-1} have length about l_i/4). Only their total length sigma_i l'_{i-1} (in omega) and their maximal length compared with h_{i-1} (in (5.4)) enter.
5. Neighbouring cells are not assumed to be periodic: other arcs of K_{i-1} are part of B, cost pi q_i. The arcs J inside I are compared with their own Poisson mass.
6. Y_i stands on both sides of (6.1). This is used only via f(x) <= x, e_i <= 1/2 (Case A) and after moving e_i Y_i to the left (Case B).
7. If eta > 1 or omega-bound > 1, Lemma 1 and (6.1) are still true (weaker than trivial bounds).
8. sup i e_i < infinity is used in both cases of Lemma 3 (see also 10(d)); sum R_i = infinity only in Case B; R_i -> 0 for |E| = 0 and in Case B; continuity of Phi only in (4.1), (5.2).
9. The gain is real only because log cosh x < x. With exp instead of cosh Case B gives nothing (c = 0).

## 9. Numerical checks (python, not part of the proof)

* (g1)-(g3) on 4*10^5 random points; Lemma 1 on 4000 random polynomials with random m, eta, rho, z: max |F(z)|/bound = 0.90.
* Sharpness of cosh: F = m cosh(y q), 1/m = cosh y: real and |F| <= m off the arc, |F| <= 1 on the arc, F(0) = m cosh(ey) to all digits, for (e,y) = (0.02,40), (0.1,10), (0.3,5).
* omega and (5.4) for five explicit cells (n = 16 to 20; one of them is Theorem 2, i.e. steps 17-32) with Im Phi = +1 and -1 on the two halves of every gap and = 1 outside the arc: omega and |Im Phi| are below the bounds of Section 6 and (5.4), by factors 1.7 to 3.5 and about 12.
* Recursion with equality, start Y = 500 at i = 100, values at i = 10^3, 10^4, 10^5, 10^6: beta = 0.5: 857, 948, 958, 959; beta = 1: 3.4e3, 1.8e4, 5.2e4, 6.75e4 (levels off); beta = 1.2: 5.9e3, 7.3e4, 9.6e5, 1.3e7; beta = 1.5: 1.3e4, 3.8e5, 1.2e7, 3.6e8 (for beta > 1 this start grows faster than i).

## 10. Remarks for the comparison with the hint (not part of the proof)

(a) cosh x <= exp(x^2/2) and cosh x <= exp(x - c min(x,1)), c = 0.566: these are the two estimates of the hint, here with one short proof (Green function of C\[-1,1] instead of log|.|) and without the limit problem for one cell.
(b) Lemma 1 with eta = 0 is optimal up to replacing 1+sqrt2 by 2 (see the function in Section 9; by symmetry it also satisfies int Im F = 0 over the gap). So nothing more can be gained from one cell, and beta = 1 is exactly the threshold of the equation a = log cosh(beta a).
(c) How much sparseness is needed: for 0 < beta <= 1 we have 1/R_i <= C i, so (A3) holds as soon as (j_i-j_{i-1})/i -> infinity and (1/i) log(1/sum_{j_{i-1}<j<j_i} eps_j) -> infinity. Example: eps_{i^3} = beta/i for i >= 2 and eps_j = 2^{-j} for all other j; the lacunary choice 2^i of Theorem 2 has much room.
(d) Consistency with (F2). One can insert into a sequence with sum R_i < infinity many levels with tiny e_i and so force sum R_i = infinity without a real change of E. This would contradict Theorem A, if (A1) did not forbid it. It does: let D be the set of the original levels, let the inserted levels have sum e_i < infinity, let e_i <= C_0/i for all i (new numbering), R_i -> 0 and sum_{i in D} R_i < infinity. Let d_k be the density of D in [2^k,2^{k+1}) and Q_k = 2^k R_{2^k}. Then Q_{k+1} >= 2 exp(-C d_k) Q_k up to factors with convergent product. So Q grows geometrically along each run of blocks with d_k < c, and the sum over such a run is at most const * (Q at the next block with d_k >= c). (There are infinitely many such blocks: otherwise Q_k -> infinity, and sum d_k Q_k < infinity gives sum d_k < infinity, so R_i does not tend to 0.) Hence sum_k Q_k <= const * sum_k d_k Q_k < infinity, i.e. sum_i R_i < infinity over ALL levels. So Theorem A and (F2) do not collide, and (A1) is the hypothesis that guarantees it.

## 11. Verdicts

Theorem 1: RECONSTRUCTED. Example with beta = 1: RECONSTRUCTED. Theorem 2: RECONSTRUCTED. Nothing is missing.

Log: 19:22 start; 19:28 plan with cosh saved; 19:28-19:33 numerical checks; 19:35 full proof written; 19:39 referee pass, final text (UTC, 22 December 2026).

(END OF PART 2, END OF BLIND.md)
