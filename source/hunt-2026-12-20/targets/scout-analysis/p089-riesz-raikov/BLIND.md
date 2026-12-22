<!-- Blind reconstruction: P089, Theorems 1 and 2 (averages along powers); result: only partly reconstructed.
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-ae707714-3789-5b13-8a1d-016030c23619) that saw only the statement (no hint), not our proof; last part sent 16:54 UTC, 22 December 2026;
1 part(s), joined here without changes by the coordinator. No human has checked this text. -->

PARTLY RECONSTRUCTED

- **Proved in full:** both (1) and (2) when θ is an integer, and (1) when θ = Q^{1/d}, where (2) also holds but with a constant that depends on Q.
- **Proved in weaker form for every θ > 1:**
  - (1) holds with the weight (1 + log log log|k|)² replaced by the larger 1 + log log|k|.
  - The maximal inequality in (2) holds with √(log M) in place of log log M.
- **Reduction:** the first inequality of (2) for rational θ, with one constant, would give everything except the o(log log N) statement.
- **Not proved:** (1) and (2) in full for general non-integer θ. I found no counterexample.

The complete text of `/tmp/blind/BLIND.md` (last saved 16:52:38 UTC) follows.

```text
PARTLY RECONSTRUCTED
(Only special cases and weaker bounds are proved. The core of (1) and (2) for general non-integer theta is NOT proved; see Part B.)
Date (output of `date -u` at the start): Tue Dec 22 11:59:52 AM UTC 2026
Last save: Tue Dec 22 04:52:38 PM UTC 2026

THE STATEMENT (copied word for word).

Let theta > 1 be a real number (any real number, algebraic or transcendental). For a 1-periodic function f that is square integrable on [0,1] put A_N f(x) = (1/N) sum_{n=1}^N f(theta^n x) for real x and N >= 1. Let hat f(k), k in Z, be the Fourier coefficients of f, let w(x) = exp(-pi x^2), and let ||.||_w be the norm of L^2(R, w dx). Let log^+ t = max(log t, 0) for t > 0 and log^+ 0 = 0.

(1) If sum_{k in Z} |hat f(k)|^2 (1 + log^+ log^+ log^+ |k|)^2 < infinity, then A_N f(x) converges to int_0^1 f for almost every real x, and || sup_{N >= 1} |A_N f| ||_w <= C_theta ( sum_k |hat f(k)|^2 (1 + log^+ log^+ log^+ |k|)^2 )^{1/2} with a constant C_theta that depends only on theta.

(2) There is an absolute constant C such that for every real theta > 1, every 1-periodic f in L^2 and every M >= 16: || max_{1 <= N <= M} |A_N f| ||_w <= C (log log M) ( int_0^1 |f|^2 )^{1/2}. Moreover A_N f(x) = o(log log N) for almost every real x.

(Background, which you may use: for general sequences with lambda_{n+1}/lambda_n >= q > 1 in place of theta^n, statements of this strength are believed to be false. So a proof has to use the exact geometric form of the sequence theta^n.)

SUMMARY OF WHAT IS PROVED BELOW (theta > 1 real, ||f|| = L^2[0,1]-norm, a_k = hat f(k))
 A1. Every theta: || max_{N<=M} |A_N f| ||_w <= (8 (log_2 M + 1))^{1/2} ||f|| (weaker than (2): sqrt(log M)
     in place of log log M).
 A2. theta integer: (1) and (2) are true, with ||sup_N |A_N f| ||_w <= 2 sqrt(2) ||f|| and a.e. convergence for
     every f in L^2.
 A3. theta = Q^{1/d} with Q >= 2 and d >= 1 integers: (1) is true, with C_theta depending only on Q, and
     A_N f -> int f a.e. for every f in L^2; so for these theta (2) also holds, with a constant depending on Q
     (not absolute). (Uniformly bounded maximal function e.g. for all theta = 2^{1/d}.)
 A4. Every theta, uniformly: || max_{N<=M} |A_N f| ||_w <= C_0 (1 + M log theta)^{1/2} ||f||, C_0 absolute; bounded for
     M <= 1/log theta.
 A5. Every theta: A_N f -> int f a.e. for trigonometric polynomials f.
 A6. The a.e. part of (1) follows from the maximal inequality of (1); the first part of (2) for all theta follows
     from the case of rational theta.
 A7/A8. Every theta: maximal inequality for f with frequencies in [-K,K] (constant ~ (log K/log theta)^{1/2}), and
     (1) under the much stronger hypothesis sum_k |a_k|^2 log|k| (log log|k|)^2 < infinity. Superseded by A10(a).
 A9. theta = p/q rational: for every window (n, n+L] with q^L <= theta^n, the maximal function of the averages
     (1/N) sum_{l<=N} f(theta^{n+l} x), N <= L, is bounded in L^2(w) by 2 sqrt(2) ||f|| (uniformly in theta, n, L): the
     process X_n = f(theta^n x) is "locally stationary" on time windows of relative length log theta/log q.
 A10(a). Every theta: if sum_k |a_k|^2 (1 + log^+ log^+ |k|) < infinity, then the maximal inequality and the a.e.
     convergence of (1) hold, with constant 32 (1 + log_2(1 + 1/log theta))^{1/2}. This is (1) with the weight
     (1 + log log log|k|)^2 replaced by the larger weight 1 + log log|k|.
 A10(b). For each theta: the first inequality of (2) (even with a theta-dependent constant) implies (1). With A6(b):
     everything except the statement "A_N f = o(log log N) a.e." reduces to the first inequality of (2) for rational
     theta with one constant.
 B0/B1. The first part of (2) needs to be proved only for f >= 0 and dyadic N; a conditional reduction of (2) (both
     parts) to a superadditive bound for ||A_{2^a} f - A_{2^b} f||_w^2, f >= 0 (Rademacher-Menshov).
 B2. For theta = p/q, the Gram matrix of (f(theta^n x)) is Toeplitz for n < m <= n log p / log q, up to an error
     <= 3 exp(-pi (p^n/q^m)^2) ||f||^2.
NOT PROVED: (1) for theta not of the form Q^{1/d}; (2) with an absolute constant (or with any constant for theta
not of the form Q^{1/d}); the o(log log N) statement for theta not of the form Q^{1/d}. No counterexample was found.

================================================================
PART A. RIGOROUS RESULTS (complete proofs)
================================================================

A0. CONVENTIONS. T = R/Z; f in L^2(T) is viewed as a 1-periodic function on R; ||f|| is the
norm of L^2[0,1]; a_k = hat f(k); e(t) = exp(2 pi i t). w(x) = exp(-pi x^2) has int_R w = 1, so
w dx is a probability measure on R (the normal law with variance 1/(2 pi)), and w > 0 everywhere,
so "w-almost everywhere" = "Lebesgue-almost everywhere". X_n(x) := f(theta^n x). Since
x -> theta^n x is a diffeomorphism of R, X_n is well defined up to null sets. All suprema below are
over countable sets, so they are measurable. pi: R -> T is the canonical map.

LEMMA 1 (folding). Let lambda > 0 and let g >= 0 be 1-periodic and measurable. Then
    int_R g(lambda x) w(x) dx <= (1 + 1/lambda) int_0^1 g.
In particular ||X_n||_w^2 <= (1 + theta^{-n}) ||f||^2 <= 2 ||f||^2 for all n >= 0 and all theta > 1.
Proof. Let h(u) = w(u/lambda)/lambda; h is increasing on (-inf,0], decreasing on [0,inf), int h = 1,
max h = h(0) = 1/lambda. By the substitution u = lambda x and periodicity,
int_R g(lambda x) w(x) dx = int_R g(u) h(u) du = int_0^1 g(t) H(t) dt with H(t) = sum_{j in Z} h(t+j).
Claim: H(t) <= int h + max h = 1 + 1/lambda for every t. Let u_0 in [0,1) be the point of t + Z in
[0,1), v_0 = u_0 - 1 in [-1,0). For i >= 1, h(u_0+i) <= int_{u_0+i-1}^{u_0+i} h (h decreasing on
[0,inf)), so sum_{i>=1} h(u_0+i) <= int_{u_0}^inf h. Similarly sum_{i>=1} h(v_0-i) <= int_{-inf}^{v_0} h.
Finally h(u_0) + h(v_0) = max(h(u_0),h(v_0)) + min(h(u_0),h(v_0)) <= max h + int_{v_0}^{u_0} h, because on
the interval [v_0,u_0] (length 1, containing 0) h >= min(h(u_0),h(v_0)) by monotonicity on each side of 0.
Adding up gives the claim. For X_n take g = |f|^2, lambda = theta^n >= 1. QED

THEOREM A1 (all theta > 1, uniform, weaker than (2)). For every theta > 1, f in L^2 and M >= 1:
    || max_{1<=N<=M} |A_N f| ||_w <= ( 8 (log_2 M + 1) )^{1/2} ||f||.
Proof. If 2^a <= N < 2^{a+1} (a >= 0), then |A_N f| <= 2^{-a} sum_{n=1}^{2^{a+1}} |X_n| = 2 S_{a+1},
S_b := 2^{-b} sum_{n=1}^{2^b} |X_n|. By Cauchy-Schwarz S_b^2 <= 2^{-b} sum_{n<=2^b} |X_n|^2, so
||S_b||_w^2 <= 2||f||^2 by Lemma 1. For N <= M we have b = a+1 in {1,...,B}, B = floor(log_2 M)+1.
Hence max_{N<=M}|A_N f|^2 <= 4 sum_{b=1}^B S_b^2, and integrating: <= 4 B * 2||f||^2. QED
(This uses nothing about the geometric structure; it holds for any sequence lambda_n >= 1.)

THEOREM A2 (theta = Q integer, Q >= 2). (1) and (2) hold. More precisely, for every f in L^2:
    || sup_{N>=1} |A_N f| ||_w <= 2 sqrt(2) ||f||,   and A_N f(x) -> int_0^1 f for almost every x.
So (1) holds with C_theta = 2 sqrt(2) (and without the weight), (2) holds with C = 2 sqrt(2)
(as log log M >= log log 16 > 1), and A_N f = O(1) = o(log log N) a.e.
Proof. Let T_Q t = Q t on T. T_Q preserves Lebesgue measure and is ergodic (if h in L^2(T) is invariant
then hat h(Qk) = hat h(k), so hat h(k) = hat h(Q^j k) -> 0 for k != 0 by Riemann-Lebesgue, so h is constant).
We use two textbook theorems for a measure-preserving map S of a probability space (Omega, mu):
 (MET) for g in L^p(mu), 1 < p < infinity, g* := sup_{N>=1} (1/N) | sum_{n=0}^{N-1} g o S^n | satisfies
       ||g*||_p <= (p/(p-1)) ||g||_p  (maximal ergodic theorem, L^p form);
 (BET) (Birkhoff) for g in L^1(mu), (1/N) sum_{n=0}^{N-1} g o S^n converges mu-a.e.; for ergodic S the limit
       is int g dmu.
For real x, Q^n x - Q^n (x mod 1) is an integer, so X_n(x) = f(T_Q^n(pi(x))) for n >= 1, and
sup_N |A_N f(x)| <= F(pi(x)), F := (|f o T_Q|)* on T. By (MET), p = 2, ||F||_{L^2(T)} <= 2 ||f o T_Q|| = 2||f||.
By Lemma 1 with lambda = 1, ||F o pi||_w^2 <= 2 ||F||^2 <= 8 ||f||^2.
Convergence: by (BET) (1/N) sum_{n=1}^N f(T_Q^n t) = (1/N) sum_{n=0}^{N-1} (f o T_Q)(T_Q^n t) -> int f o T_Q = int f
for t outside a null set E of T; for x outside the null set pi^{-1}(E) = union_j (E+j) we get A_N f(x) -> int f. QED

THEOREM A3 (theta^d = Q integer >= 2, d >= 1). For every f in L^2:
    || sup_{N>=d} |A_N f| ||_w <= 4 sqrt(2) ||f||,   A_N f(x) -> int_0^1 f for a.e. x,
    || sup_{N>=1} |A_N f| ||_w <= ( 4 sqrt(2) + C_0 (1 + log Q)^{1/2} ) ||f||   (C_0 from Theorem A4).
Hence (1) holds for theta = Q^{1/d}, with C_theta = 4 sqrt 2 + C_0 (1 + log Q)^{1/2} independent of d (even without
the weight). For example, for theta = 2^{1/d} the maximal function is bounded by an absolute constant times
||f||, for all d >= 1.
Proof. Write n = i + d m, 1 <= i <= d, m >= 0. Then theta^n x = Q^m (theta^i x), so X_n(x) = f(T_Q^m(pi(theta^i x))).
For N >= 1 let L_i(N) = #{m >= 0 : i + dm <= N}. Let F_0 := sup_{L>=1} (1/L) sum_{m=0}^{L-1} |f o T_Q^m|, so
||F_0||_{L^2(T)} <= 2||f|| by (MET). Then |sum_{n<=N} X_n(x)| <= sum_{i=1}^d L_i(N) F_0(pi(theta^i x)).
If N >= d then L_i(N) <= N/d + 1 <= 2N/d, so |A_N f(x)| <= (2/d) sum_{i=1}^d F_0(pi(theta^i x)), and by Lemma 1
(lambda = theta^i >= 1) || sup_{N>=d} |A_N f| ||_w <= (2/d) sum_{i=1}^d sqrt(2) * 2||f|| = 4 sqrt(2) ||f||.
For N <= d-1 use Theorem A4 with M = d-1: M log theta < d log theta = log Q. For convergence: L_i(N)/N -> 1/d, and by (BET) for x outside the null set
union_{i=1}^d theta^{-i} pi^{-1}(E) (E the exceptional null set for f and T_Q) each inner average
(1/L) sum_{m<L} f(T_Q^m(pi(theta^i x))) -> int f; hence A_N f(x) -> sum_{i=1}^d (1/d) int f = int f. QED

THEOREM A4 (uniform bound in terms of M log theta). There is an absolute constant C_0 such that for all theta > 1,
M >= 1 and f in L^2:   || max_{1<=N<=M} |A_N f| ||_w <= C_0 (1 + M log theta)^{1/2} ||f||.
In particular, if M log theta <= 1, the maximal function is bounded with an absolute constant (so in (2), for
theta close to 1, the range N <= 1/log theta is harmless).
Proof. We use the discrete one-sided Hardy-Littlewood maximal theorem: for b in l^2(Z),
sum_{j in Z} ( sup_{N>=1} (1/N) sum_{n=1}^N |b(j+n)| )^2 <= C_1 sum_j |b(j)|^2, C_1 absolute (it follows from the
continuous one-sided Hardy-Littlewood theorem applied to B(t) = |b(ceil t)|: for y in (j-1,j],
(1/N) sum_{n=1}^N |b(j+n)| = (1/N) int_j^{j+N} B <= (1/N) int_y^{y+N+1} B <= 2 sup_{h>0} (1/h) int_y^{y+h} B).
Let s = log theta, L = Ms. For x > 0 put x = e^u; then A_N f(e^u) = (1/N) sum_{n=1}^N g(u+ns), g(v) := f(e^v), and
int_{x>0} max_{N<=M} |A_N f|^2 w dx = int_R max_{N<=M} |A_N f(e^u)|^2 W(u) du, W(u) := e^u exp(-pi e^{2u}).
W(u) <= e^{-|u|}: clear for u <= 0, and for u > 0, pi e^{2u} >= 2u, so W(u) <= e^{u-2u}.
For a in Z let I_a = [a,a+1), g_a = g 1_{(a,a+1+L)}, so sup_{I_a} W <= e^{1-|a|}. If u in I_a and n <= M, then
a < u + ns < a+1+L, so max_{N<=M} |A_N f(e^u)| <= M_s g_a(u), M_s h(u) := sup_{N>=1} (1/N) sum_{n=1}^N |h(u+ns)|.
Writing u = r + js (0 <= r < s, j in Z) and applying the discrete theorem for a.e. r to b(j) = h(r+js) gives
int_R (M_s h)^2 du <= C_1 int_R |h|^2 du. Hence
  int_{x>0} max_{N<=M} |A_N f|^2 w dx <= C_1 sum_a e^{1-|a|} int_a^{a+1+L} |g(v)|^2 dv
     = C_1 int_0^inf |f(y)|^2 K(log y) dy/y,     K(v) := sum_{a in Z, a < v < a+1+L} e^{1-|a|}.
 * y <= 1 (v = log y <= 0): K(v) <= sum_{a<v} e^{1+a} <= e^{1+v}/(1-1/e) = (e^2/(e-1)) y <= 4.4 y; contribution
   <= 4.4 int_0^1 |f|^2 = 4.4 ||f||^2.
 * y >= 1: K(v) <= sum_{a in Z} e^{1-|a|} = e(e+1)/(e-1) < 6. If moreover v >= L+2, then every a in the sum
   satisfies a > v-1-L >= 1, so K(v) <= e^{1-(v-1-L)}/(1-1/e) < 6 e^{L+2-v}. So K(log y) <= 6 min(1, Y/y), Y := e^{L+2}.
   Using int_m^{m+1} |f|^2 = ||f||^2 (m integer): int_1^Y |f|^2 dy/y <= ||f||^2 sum_{m=1}^{floor Y} 1/m <= (L+3)||f||^2, and
   Y int_Y^inf |f|^2 dy/y^2 <= Y ||f||^2 sum_{m>=floor Y} m^{-2} <= 2Y/floor(Y) ||f||^2 <= 3 ||f||^2.
   Contribution <= 6(L+3+3)||f||^2.
Altogether int_{x>0} <= C_1 (6L+41) ||f||^2 <= 41 C_1 (1+L) ||f||^2. For x < 0 apply this to f(-t) (same norm; w is
even). So C_0 = (82 C_1)^{1/2} works. QED

THEOREM A5 (a.e. convergence for trigonometric polynomials, all theta > 1). If f is a trigonometric
polynomial, then A_N f(x) -> int_0^1 f for almost every x.
Proof. By linearity it is enough to treat f(x) = e(kx), k != 0; put S_N = A_N f. By the Gaussian integral
int e(ax) conj(e(bx)) w dx = exp(-pi(a-b)^2),
  ||S_N||_w^2 = N^{-2} sum_{n,m<=N} exp(-pi k^2 (theta^n - theta^m)^2).
For m != n, |theta^n - theta^m| = theta^{min(n,m)}(theta^{|n-m|} - 1) >= |n-m|(theta - 1) (Bernoulli). So for fixed n
the sum over m != n is <= 2 sum_{j>=1} exp(-pi j^2 (theta-1)^2) <= 2 int_0^inf exp(-pi t^2 (theta-1)^2) dt = 1/(theta-1).
Hence ||S_N||_w^2 <= theta/((theta-1) N). So sum_{j>=1} ||S_{j^2}||_w^2 < infinity, hence sum_j |S_{j^2}(x)|^2 < infinity and
S_{j^2}(x) -> 0 for a.e. x. If j^2 <= N < (j+1)^2 then |S_N - S_{j^2}| <= (1 - j^2/N) + (N-j^2)/N <= 2(2j+1)/j^2 -> 0
(all |X_n| = 1). So S_N -> 0 a.e. QED

THEOREM A6 (reductions).
(a) Let theta > 1. If the maximal inequality in (1) holds for theta (for all f with finite weighted sum), then
    the a.e. convergence in (1) holds for theta.
(b) If the first inequality in (2) holds, with one constant C, for all rational theta > 1 (or for a dense set of
    theta in (1,infinity)), then it holds with the same C for all real theta > 1.
Proof. (a) Let ||f||_H^2 := sum_k |a_k|^2 (1 + log^+ log^+ log^+ |k|)^2. Trigonometric polynomials are dense in
H = {f : ||f||_H < infinity} (truncate the Fourier series). Given f in H and eps > 0 take a trigonometric
polynomial P with ||f-P||_H <= eps. Let Omega f(x) = limsup_{N,N'->inf} |A_N f(x) - A_{N'} f(x)|. By Theorem A5
Omega P = 0 a.e., so Omega f <= Omega(f-P) <= 2 sup_N |A_N(f-P)|, ||Omega f||_w <= 2 C_theta eps for every eps, so
Omega f = 0 a.e. and L = lim A_N f exists a.e. Also |L - int f| <= sup_N |A_N(f-P)| + |int(f-P)| a.e. (since
A_N P -> int P), so ||L - int f||_w <= C_theta eps + eps. Hence L = int f a.e.
(b) Fix theta > 1 and M >= 16; let theta_i -> theta, theta_i in the given dense set. For a trigonometric polynomial P,
A_N^{theta_i} P(x) -> A_N^{theta} P(x) for every x and N <= M (continuity). By Fatou
|| max_{N<=M}|A_N^theta P| ||_w <= liminf_i || max_{N<=M}|A_N^{theta_i} P| ||_w <= C log log M ||P||.
For f in L^2 take trigonometric polynomials P_i -> f in L^2. Then
| max_{N<=M}|A_N f| - max_{N<=M}|A_N P_i| | <= sum_{n<=M} |f(theta^n .) - P_i(theta^n .)|, whose L^2(w) norm is
<= M sqrt(2) ||f - P_i|| -> 0 by Lemma 1. Pass to the limit. QED

LEMMA A7.0 (Bessel bound implies a maximal bound). Let (Y_n)_{n>=1} be functions in L^2(mu) such that for some
B >= 0, all finite sets I of positive integers and all complex c_n:  || sum_{n in I} c_n Y_n ||^2 <= B sum_{n in I} |c_n|^2.
Then || sup_{N>=1} |(1/N) sum_{n=1}^N Y_n| ||_{L^2(mu)} <= 4 sqrt(B).
Proof. S_N := sum_{n<=N} Y_n. For 2^a <= N < 2^{a+1}: |S_N|/N <= 2^{-a}(|S_{2^a}| + R_a), R_a := max_{1<=L<2^a} |sum_{n=2^a+1}^{2^a+L} Y_n|
(R_0 := 0). ||S_{2^a}||^2 <= B 2^a. Each segment {2^a+1,...,2^a+L}, L < 2^a, is a disjoint union of at most a blocks
of the form {2^a + i 2^l + 1, ..., 2^a + (i+1) 2^l}, at most one for each l = 0,...,a-1 (binary expansion of L); so by
Cauchy-Schwarz R_a^2 <= a sum_{l<a} sum_{blocks of size 2^l} |sum_{block} Y_n|^2, and ||R_a||^2 <= a * a * B 2^a.
Hence ||sup_N |S_N|/N||^2 <= sum_{a>=0} 2(||2^{-a} S_{2^a}||^2 + ||2^{-a} R_a||^2) <= 2B sum_a (2^{-a} + a^2 2^{-a}) = 2B(2+6) = 16B. QED

THEOREM A7 (band-limited f, every theta, uniform up to log theta). Let theta > 1, K >= 1, and let f in L^2 have
hat f(k) = 0 unless 1 <= |k| <= K. Then
    || sup_{N>=1} |A_N f| ||_w <= 9 ( 1 + (1 + log(2K))/log theta )^{1/2} ||f||.
Proof. By Lemma A7.0 it suffices to show that the Gram matrix G(n,m) = <X_n,X_m>_w (n,m >= 1) has operator norm on
l^2 at most B := 5(1 + (1+log 2K)/log theta)||f||^2; by Schur's test it suffices that sum_m |G(n,m)| <= B for every n.
G(n,m) = sum_{k,l} a_k conj(a_l) exp(-pi(k theta^n - l theta^m)^2). For fixed k, sum_l exp(-pi(k theta^n - l theta^m)^2)
<= 1 + theta^{-m} <= 2 (the argument of Lemma 1: a unimodal function with maximum 1 and integral 1 sampled on a
progression of step theta^m); similarly for fixed l. Schur's test in (k,l) gives |G(n,m)| <= 2||f||^2 for all n,m.
Let D = ceil(log(2K)/log theta), so theta^D >= 2K. If m >= n + D then for 1 <= |k|,|l| <= K:
|l theta^m| >= theta^m >= 2K theta^n >= 2|k| theta^n, so |k theta^n - l theta^m| >= theta^m/2 >= 1/2. Summing a Gaussian over
points at distance >= theta^m/2, spaced by theta^m (fixed k) or by theta^n >= 1 (fixed l), gives row and column sums
<= 3 exp(-pi theta^{2m}/4), so |G(n,m)| <= 3 exp(-pi theta^{2m}/4) ||f||^2; the same for n >= m + D with m replaced by n.
Fix n. The m >= n+D satisfy theta^m >= theta^D >= 2, and at most 1 + log 2/log theta of them have theta^m in
[2^i,2^{i+1}), i >= 1; so sum_{m>=n+D} |G(n,m)| <= 3(1 + log 2/log theta) sum_{i>=1} exp(-pi 4^{i-1}) ||f||^2 <=
0.2 (1 + 1/log theta) ||f||^2. The m <= n-D (at most n of them; then theta^n >= 2) satisfy |G(n,m)| <= 3 exp(-pi theta^{2n}/4)||f||^2,
and n = log(theta^n)/log theta, so their sum is <= (3/log theta) sup_{t>=2} (log t) exp(-pi t^2/4) ||f||^2 <= (0.1/log theta) ||f||^2
(the function is decreasing for t >= 2). So sum_{|m-n|>=D} |G(n,m)| <= (1 + 1/log theta) ||f||^2,
and sum_{|m-n|<D} |G(n,m)| <= (2D-1) 2||f||^2 <= (4 log(2K)/log theta + 2)||f||^2. Together <= B. Lemma A7.0 with
mu = w dx, Y_n = X_n: || sup_N |A_N f| ||_w <= 4 sqrt(5) (...)^{1/2} ||f|| <= 9 (...)^{1/2} ||f||. QED
(Only lacunarity was used: the same argument works, with other absolute constants, for any sequence lambda_n >= 1
with lambda_{n+1} >= theta lambda_n.)

COROLLARY A8 (a weaker form of (1), for EVERY theta > 1). Let omega(k) := (1 + log_2^+ |k|)(1 + log_2^+ log_2^+ |k|)^2.
For every theta > 1 and every f in L^2 with sum_k |a_k|^2 omega(k) < infinity:
    || sup_{N>=1} |A_N f| ||_w <= 25 (1 + 1/log theta)^{1/2} ( sum_k |a_k|^2 omega(k) )^{1/2},
and A_N f(x) -> int_0^1 f for almost every x. [This is (1) with the weight (1 + log log log |k|)^2 replaced by the much
larger weight omega(k) ~ log|k| (log log|k|)^2; the constant even depends on theta only through 1/log theta.]
Proof. Split f = a_0 + sum_{s>=0} F_s, F_s := sum_{k in B_s} a_k e(kx), B_0 := {1 <= |k| < 4}, B_s := {2^{2^s} <= |k| < 2^{2^{s+1}}}
(s >= 1). For F_s use Theorem A7 with K = 2^{2^{s+1}}: 1 + log(2K) <= 1 + (2^{s+1}+1) log 2 <= 2^{s+2}, so
|| sup_N |A_N F_s| ||_w <= 9 (1 + 2^{s+2}/log theta)^{1/2} ||F_s|| <= 18 (1 + 1/log theta)^{1/2} 2^{s/2} ||F_s||.
By the triangle inequality and Cauchy-Schwarz,
sum_s 2^{s/2} ||F_s|| <= (sum_s (s+1)^{-2})^{1/2} (sum_s (s+1)^2 2^s ||F_s||^2)^{1/2} <= 1.3 (sum_{k != 0} |a_k|^2 omega(k))^{1/2},
because for k in B_s, s >= 1: 2^s <= log_2 |k| and s <= log_2 log_2 |k|; for s = 0: (s+1)^2 2^s = 1 <= omega(k).
And sup_N |A_N a_0| = |a_0| <= (|a_0|^2 omega(0))^{1/2}. So the constant is <= 1 + 18 * 1.3 <= 25.
The a.e. convergence follows as in Theorem A6(a), with the norm (sum |a_k|^2 omega(k))^{1/2} in place of ||.||_H. QED

THEOREM A9 (rational theta: maximal inequality on "windows"; local stationarity). Let theta = p/q > 1 with coprime
integers p, q >= 1. For all integers n >= 0, L >= 1 and every f in L^2:
    || max_{1<=N<=L} | (1/N) sum_{l=1}^N f(theta^{n+l} x) | ||_w <= 2 (1 + q^L theta^{-n})^{1/2} ||f||.
So the maximal function of the averages over the window (n, n+L] is bounded by 2 sqrt(2) ||f||, uniformly in
theta, n, L, f, as long as q^L <= theta^n, i.e. L <= n log theta / log q (every L if q = 1).
Proof. Step 1 (a stationary model). For R >= 0 let z be uniform on [0, q^R) and xi_l := theta^l z mod 1, 0 <= l <= R.
Write z = t + j with j = floor(z), t = z - j. Then t is uniform on [0,1), j is uniform on {0,...,q^R - 1}, and
t, j are independent. Modulo 1, theta^l z = theta^l t + p^l j/q^l, and p^l j/q^l mod 1 depends only on j mod q^l. So for
L <= R, (xi_0,...,xi_L) = Psi_L(t, j mod q^L) with a fixed function Psi_L, and (t, j mod q^L) is uniform on
[0,1) x Z/q^L Z because q^L divides q^R. Hence the law of (xi_0,...,xi_L) does not depend on R >= L. By Kolmogorov's
extension theorem there is a probability measure nu on T^{N_0} with these finite-dimensional marginals.
nu is invariant under the shift S(xi)_l = xi_{l+1}: take R = L+1. Then (xi_1,...,xi_{L+1}) = (theta^l (theta z) mod 1)_{0<=l<=L},
and theta z is uniform on [0, p q^L). Since q^L divides p q^L, (theta z - floor(theta z), floor(theta z) mod q^L) is again
uniform on [0,1) x Z/q^L Z, so (xi_1,...,xi_{L+1}) has the same law as (xi_0,...,xi_L). As L is arbitrary, nu is shift
invariant. xi_0 = t is uniform on T, so every xi_l is uniform on T, and f(xi_l) is well defined nu-a.s.
Step 2 (maximal ergodic theorem). Apply (MET) (see the proof of A2) with p = 2 to the measure-preserving map S on
(T^{N_0}, nu) and the function xi -> f(xi_1), whose L^2(nu) norm is ||f||:
    E_nu max_{1<=N<=L} | (1/N) sum_{l=1}^N f(xi_l) |^2 <= 4 ||f||^2.
By Step 1 with R = L, the left side equals q^{-L} int_0^{q^L} H(z) dz, H(z) := max_{1<=N<=L} |(1/N) sum_{l=1}^N f(theta^l z)|^2.
Step 3 (comparison). theta^l q^L = p^l q^{L-l} is an integer for 0 <= l <= L, so H is q^L-periodic on R. The square of the
maximal function in the statement is H(theta^n x), so by Lemma 1 for the 1-periodic function t -> H(q^L t) and
lambda = theta^n q^{-L},
    int_R H(theta^n x) w(x) dx <= (1 + q^L theta^{-n}) q^{-L} int_0^{q^L} H(z) dz <= 4 (1 + q^L theta^{-n}) ||f||^2. QED
(For q = 1, n = 0 this is the maximal inequality of A2 again. The proof shows more: for q^L <= theta^n the law of
the window (theta^{n+l} x mod 1)_{1<=l<=L} under w dx is, as a measure on T^L, at most 2 times the law of
(xi_1,...,xi_L) under the stationary measure nu. So on such a window (X_{n+l}) is, up to a factor 2, a stationary process.)

LEMMA A10.0 (tails for band-limited f). Let theta > 1, K >= 1, f in L^2 with hat f(k) = 0 unless 1 <= |k| <= K, and
B := 5 (1 + (1 + log(2K))/log theta) ||f||^2. Then for every integer M >= 1
    || sup_{N>M} | (1/N) sum_{M<n<=N} f(theta^n x) | ||_w^2 <= 52 B (1 + log_2 M)^2 / M.
Proof. By the proof of Theorem A7, || sum_{n in I} c_n X_n ||_w^2 <= B sum |c_n|^2 for all finite sets I of times and
all c_n. Put Y_n = X_{M+n}. For N = M + N', 2^a <= N' < 2^{a+1}: |sum_{n<=N'} Y_n| <= |S'_{2^a}| + R'_a with
||S'_{2^a}||^2 <= B 2^a and ||R'_a||^2 <= a^2 B 2^a, exactly as in the proof of Lemma A7.0. Since N >= M + 2^a, the left side
is <= sum_{a>=0} (M+2^a)^{-2} 2 (||S'_{2^a}||^2 + ||R'_a||^2) <= 2B sum_{a>=0} (1+a^2) 2^a/(M+2^a)^2. Let a_0 = floor(log_2 M). The
terms with a <= a_0 are <= (1+a_0^2) 2^a/M^2, with sum <= 2(1+a_0^2)/M. For a >= b := a_0+1, 2^a > M and
sum_{a>=b} (1+a^2) 2^{-a} <= 2^{-b} sum_{i>=0} (1+2b^2+2i^2) 2^{-i} = 2^{-b}(14 + 4b^2) <= (14 + 4b^2)/M. In total the sum is
<= (16 + 2a_0^2 + 4(a_0+1)^2)/M <= 26 (1+log_2 M)^2/M. QED

THEOREM A10 (from the maximal function for N <= M to all N). Let theta > 1, and let Psi: [1,inf) -> [1,inf) be
nondecreasing with   || max_{1<=N<=M} |A_N g| ||_w <= Psi(M) ||g||   for all g in L^2 and M >= 1.
Let 1 = K_{-1} < K_0 < K_1 < ... -> infinity, B_j := {k in Z: K_{j-1} <= |k| < K_j} (j >= 0), and
Lambda_j := 260 * 4^j (1 + (1 + log(2K_j))/log theta),  m_j := ceil(3 log_2 Lambda_j),  M_j := 2^{m_j}. Then for f in L^2
    || sup_{N>=1} |A_N f| ||_w <= |a_0| + 2.6 ||f|| + ( sum_{j>=0} W_j sum_{k in B_j} |a_k|^2 )^{1/2},   W_j := sum_{i=0}^j Psi(M_i)^2.
Proof. Lambda_j >= 260, so 1 + m_j <= 2 + 3 log_2 Lambda_j <= Lambda_j, and M_j >= Lambda_j^3; hence
M_j/(1+log_2 M_j)^2 >= Lambda_j. Also Lambda_{j+1} >= 4 Lambda_j, so m_{j+1} >= m_j + 6, M_{j+1} >= 64 M_j. Let F_j := sum_{k in B_j} a_k e(kx),
f_{>=i} := sum_{j>=i} F_j, so f = a_0 + sum_j F_j. By Lemma A10.0 (with K = K_j) the functions
T_j := sup_{N>M_j} |(1/N) sum_{M_j<n<=N} F_j(theta^n x)| satisfy ||T_j||_w^2 <= 260 (1 + (1+log 2K_j)/log theta) ||F_j||^2 / Lambda_j
<= 4^{-j} ||F_j||^2. Put V_j := |A_{M_j} F_j|, U_i := max_{N<=M_i} |A_N f_{>=i}|; by Lemma 1 ||V_j||_w <= sqrt(2) ||F_j||, and by
hypothesis ||U_i||_w <= Psi(M_i) ||f_{>=i}||.
Let N >= 1 and let i >= 0 be such that M_{i-1} < N <= M_i (M_{-1} := 0). For j < i we have N > M_{i-1} >= M_j, so
|A_N F_j| <= (M_j/N) |A_{M_j} F_j| + T_j <= (M_j/M_{i-1}) V_j + T_j, and |A_N f_{>=i}| <= U_i. Hence
    sup_N |A_N f| <= |a_0| + sup_i U_i + sup_{i>=1} sum_{j<i} (M_j/M_{i-1}) V_j + sum_j T_j.
 * ||sup_i U_i||^2 <= sum_i Psi(M_i)^2 ||f_{>=i}||^2 = sum_j W_j ||F_j||^2.
 * By Cauchy-Schwarz (sum_{j<i} (M_j/M_{i-1}) V_j)^2 <= (sum_{j<i} M_j/M_{i-1}) sum_j V_j^2 <= 1.02 sum_j V_j^2, so the norm of the
   third term is <= (1.02 * 2)^{1/2} ||f|| <= 1.43 ||f||.
 * sum_j ||T_j|| <= sum_j 2^{-j} ||F_j|| <= (4/3)^{1/2} ||f|| <= 1.16 ||f||. QED

COROLLARY A10(a) (every theta > 1; improves A8). For every theta > 1 and f with sum_k |a_k|^2 (1 + log^+ log^+ |k|) < infinity:
    || sup_{N>=1} |A_N f| ||_w <= 32 (1 + log_2(1 + 1/log theta))^{1/2} ( sum_k |a_k|^2 (1 + log^+ log^+ |k|) )^{1/2},
and A_N f(x) -> int_0^1 f for almost every x.
Proof. By Theorem A1 we may take Psi(M)^2 = 8(log_2 M + 1). Take K_j = exp(exp(2^j)). Put l := log_2(1 + 1/log theta).
As 1 + (1+y)/x <= (1 + 1/x)(2 + y) for x, y > 0 and log(2K_j) <= 0.7 + e^{2^j}, log_2 Lambda_j <= 8.03 + 2j + l + log_2(3.7 e^{2^j})
<= 9.92 + 2j + 1.443 * 2^j + l. Hence Psi(M_j)^2 = 8(m_j + 1) <= 8(3 log_2 Lambda_j + 2) <= 255 + 48 j + 34.7 * 2^j + 24 l, and, using
j+1 <= 2^j and j(j+1) <= 3 * 2^j, W_j <= 2^j (255 + 24 l + 72 + 69.4) <= 400 * 2^j (1 + l). For k in B_j with j >= 1,
|k| >= exp(exp(2^{j-1})), so 2^j <= 2 log log |k|; for j = 0, 2^j = 1. So W_j <= 800 (1 + l)(1 + log^+ log^+ |k|) for k in B_j, and
Theorem A10 gives, with S := sum_k |a_k|^2 (1 + log^+ log^+ |k|) (so |a_0|, ||f|| <= S^{1/2}), the bound
(1 + 2.6 + (800(1+l))^{1/2}) S^{1/2} <= 32 (1+l)^{1/2} S^{1/2}. The a.e. convergence follows from the maximal
inequality as in Theorem A6(a), with the norm (sum |a_k|^2 (1 + log^+ log^+ |k|))^{1/2} instead of ||.||_H. QED

COROLLARY A10(b) (the first inequality of (2) implies (1)). Let theta > 1, and suppose that for some constant C_*
|| max_{N<=M} |A_N g| ||_w <= C_* (log log M) ||g|| for all g in L^2 and M >= 16, where C_* >= 1 (enlarge C_* if
necessary). Then (1) holds for this theta, with C_theta = 3.6 + 2 C_* (3 + 2 (4 + log(1 + 1/log theta))^2)^{1/2}.
Proof. Psi(M) := C_* log log max(M,16) satisfies the hypothesis of Theorem A10 (for M < 16 use the bound for M = 16;
log log 16 > 1). Take K_j = exp(exp(exp(2^j))).
Let lam := log(1 + 1/log theta). As above log Lambda_j <= log 260 + j log 4 + lam + log(3.7 e^{e^{2^j}}) <= 6.9 + 1.39 j + lam + e^{2^j},
so log M_j <= 3 log Lambda_j + 0.7 <= 3 e^{2^j} (1 + (1.39 j + lam + 7.2) e^{-2^j}), and since log(1+u) <= u and j e^{-2^j} <= 0.14,
log log M_j <= 2^j + 1.1 + 0.2 + (lam + 7.2)/e <= 2^j + 4 + lam. So Psi(M_j)^2 <= C_*^2 (2 * 4^j + 2 (4+lam)^2) and
W_j <= C_*^2 4^j (8/3 + 2 (4+lam)^2). For k in B_j, j >= 1: log log log |k| >= 2^{j-1}, so 4^j <= 4 (1 + log^+ log^+ log^+ |k|)^2 (also for
j = 0). So W_j <= 4 C_*^2 (3 + 2(4+lam)^2) (1 + log^+ log^+ log^+ |k|)^2 on B_j; Theorem A10 gives the maximal inequality of (1),
and Theorem A6(a) gives the a.e. convergence. QED
Consequently: if the first inequality of (2) holds for all rational theta with one constant, then by A6(b) it holds
for all theta > 1, and by A10(b) statement (1) holds for all theta > 1. So the whole statement reduces to the first
inequality of (2) for rational theta (uniformly in theta), plus the o(log log N) statement.

================================================================
PART B. WHAT IS NOT PROVED, AND WHERE THE DIFFICULTY IS
================================================================

NOT PROVED:
 (i)   both parts of (1) (maximal inequality and a.e. convergence) for theta not of the form Q^{1/d}, under the
       weak hypothesis sum |a_k|^2 (1 + log log log |k|)^2 < infinity.
       Proved instead: the same conclusions under sum |a_k|^2 (1 + log log |k|) < infinity, for all theta (A10(a));
       and: (1) follows from the first inequality of (2) (A10(b)).
 (ii)  the first inequality of (2) with an ABSOLUTE constant for all theta. Proved instead: the weaker uniform
       bound (8(log_2 M+1))^{1/2} (A1); the bound C_0 (1 + M log theta)^{1/2} (A4); a bounded maximal function for
       theta integer (A2) and, with constant depending on Q only, for theta = Q^{1/d} (A3); the bound
       9 (1 + (1 + log 2K)/log theta)^{1/2} for f with frequencies in [-K,K] and mean 0 (A7); for rational
       theta = p/q, a bounded maximal function on each window (n, n+L] with q^L <= theta^n (A9);
 (iii) A_N f = o(log log N) a.e. for theta not of the form Q^{1/d} (for theta = Q^{1/d} it holds since A_N f converges).
No counterexample was found; I believe the statement is true, but that is an opinion, not a proof.

REMARK B0 (two elementary reductions for the first part of (2)). (a) |A_N f| <= A_N |f| pointwise and || |f| || = ||f||,
so it is enough to prove the first inequality of (2) for f >= 0. (b) For f >= 0 and 2^{b-1} < N <= 2^b we have
A_N f <= (2^b/N) A_{2^b} f <= 2 A_{2^b} f. Hence for f >= 0, max_{1<=N<=M} A_N f <= 2 max_{0<=b<=B} A_{2^b} f, B = ceil(log_2 M),
and only dyadic N matter. So the first part of (2) is a statement about how often theta^n x can visit a set
(f = indicator) or the level sets of f, along the dyadic times; it needs no cancellation.
(c) For f = 1_E (E subset of T, |E| = mu) one has X_n = 1_{V_n} with V_n = theta^{-n} (E + Z) (dilates of one periodic
set), and the first part of (2) for indicators says: the w-measure of the set of x that lie in at least lambda N of
the sets V_1, ..., V_N for some N <= M is <= C^2 (log log M)^2 mu / lambda^2. A1 and Chebyshev's inequality give this
with (log log M)^2 replaced by 8 (log_2 M + 1); the integer case (V_{n+1} = Q^{-1} V_n with Q-adic structure) is the maximal
ergodic theorem.
(d) Along a very sparse set of N there is no difficulty: for N_i = 2^{2^i}, || max_{i: N_i <= M} |A_{N_i} f| ||_w <=
(sum_{i: N_i <= M} ||A_{N_i} f||_w^2)^{1/2} <= (2 (log_2 log_2 M + 1))^{1/2} ||f|| (Lemma 1), and since
sum_{i>=1} ||A_{N_i} f||_w^2 / i^{1+eps} < infinity, A_{N_i} f = o(i^{(1+eps)/2}) = o(log log N_i) a.e. (0 < eps < 1), for every
theta > 1. The problem is what happens for N between N_i and N_{i+1} = N_i^2.

PROPOSITION B1 (what would suffice for the first part of (2)). Let theta > 1, f >= 0 in L^2, J >= 1. Suppose there
is a function phi >= 0 on intervals [a,b), 0 <= a < b <= J, which is superadditive (phi([a,b)) + phi([b,c)) <= phi([a,c)))
such that
    ||A_{2^a} f - A_{2^b} f||_w^2 <= phi([a,b))   (0 <= a < b <= J),     phi([0,J)) <= B ||f||^2.
Then  || max_{1<=N<=2^J} A_N f ||_w <= 2 ( sqrt(2) + (1 + ceil(log_2 J)) sqrt(B) ) ||f||.
So if, for all theta, all J and all f >= 0, such phi exists with an absolute B, then the first part of (2) holds (by
Remark B0(a), applied to |f|).
Proof (Rademacher-Menshov). Let L = ceil(log_2 J). Every prefix [0,j), 1 <= j <= J, is a disjoint union of
dyadic intervals I = [i 2^l, (i+1) 2^l) contained in [0,j), at most one for each level l = 0,...,L. With
D_I := A_{2^{min I}} f - A_{2^{max I + 1}} f we get A_1 f - A_{2^j} f = sum_I D_I, hence by Cauchy-Schwarz
|A_{2^j} f - A_1 f|^2 <= (L+1) sum_{l=0}^L sum_{I of level l, I subset [0,J)} |D_I|^2. The right side does not depend
on j. Integrating against w and using superadditivity on each level: <= (L+1)^2 phi([0,J)) <= (L+1)^2 B ||f||^2.
So || max_{0<=j<=J} A_{2^j} f ||_w <= ||A_1 f||_w + (L+1) sqrt(B) ||f|| <= (sqrt(2) + (L+1) sqrt(B)) ||f||, and Remark B0(b)
gives the factor 2. QED
This is why log log M (= log J up to constants) is the natural size: J = log_2 M dyadic scales, and the
Rademacher-Menshov theorem loses one factor log J. The missing step is a bound for the "norm 2-variation" of
the dyadic averages in L^2(w), uniform in theta.
Under the same kind of hypothesis the second part of (2) would also follow. Precisely: if phi is superadditive on
intervals of {0,1,2,...} with ||A_{2^a} f - A_{2^b} f||_w^2 <= phi([a,b)) and phi([0,infinity)) < infinity, then |A_{2^j} f| = o(log j)
a.e. (i.e. o(log log N) along N = 2^j). Proof: V_i := A_{2^{2^{i+1}}} f - A_{2^{2^i}} f has sum_i ||V_i||_w^2 <= phi([1,inf)) < inf,
so sum_i |V_i|^2 < inf a.e. and |A_{2^{2^i}} f| <= |A_2 f| + (i sum_i' |V_i'|^2)^{1/2} = O(i^{1/2}) a.e.; and by the
Rademacher-Menshov step above, Z_i := max_{2^i <= j < 2^{i+1}} |A_{2^j} f - A_{2^{2^i}} f| has ||Z_i||_w^2 <= (i+2)^2 phi([2^i,2^{i+1})),
so sum_i ||Z_i/(i+2)||_w^2 < infinity and Z_i/(i+2) -> 0 a.e. Since log j ~ i log 2 for j in [2^i, 2^{i+1}), |A_{2^j} f| = o(log j).
(For f >= 0 the values 2^j < N < 2^{j+1} are handled by Remark B0(b); a general f can be split as f = f^+ - f^- (real and
imaginary parts), and A_N f = o(log log N) for f^+, f^- >= 0 implies it for f.) This is the classical argument behind
"partial sums of an orthogonal series are o(log n) a.e.", and it explains the shape of (2).

LEMMA B2 (rational theta: the Gram matrix is Toeplitz near the diagonal). Let theta = p/q > 1 in lowest terms,
q >= 2. For d in Z let r(d) := sum over (k,l) in Z^2 with k = l theta^d of a_k conj(a_l). Then r is positive definite,
r(0) = ||f||^2, and for 1 <= n < m with q^m <= p^n (that is, m <= n log p / log q):
    | <X_n, X_m>_w - r(m-n) | <= 3 exp( -pi (p^n/q^m)^2 ) ||f||^2.
Proof. By the Gaussian integral <X_n,X_m>_w = sum_{k,l} a_k conj(a_l) exp(-pi (k theta^n - l theta^m)^2) (first for
trigonometric polynomials, then for f in L^2 by Lemma 1 and density; the double sum converges absolutely by
Schur's test, since sum_l exp(-pi (y - l lambda)^2) <= 1 + 1/lambda by the argument in Lemma 1). The pairs with
k theta^n = l theta^m (i.e. k = l theta^{m-n}) give r(m-n) (absolutely convergent by Cauchy-Schwarz, as each k has at
most one partner l and conversely). For all other pairs, q^m (k theta^n - l theta^m) = p^n (k q^{m-n} - l p^{m-n}) is a
nonzero integer multiple of p^n, so |k theta^n - l theta^m| >= delta := p^n/q^m >= 1. For fixed k the points l theta^m are
spaced by theta^m >= 1, so the sum over l of exp(-pi dist^2) over points at distance >= delta is
<= 2 sum_{j>=0} exp(-pi (delta+j)^2) <= 2 exp(-pi delta^2) sum_{j>=0} exp(-2 pi j) < 3 exp(-pi delta^2); the same holds for
fixed l (spacing theta^n >= 1). Schur's test bounds the rest of the double sum by 3 exp(-pi delta^2) ||f||^2.
Positive definiteness: for finitely supported c, sum_{n,m} c_n conj(c_m) r(m-n) = sum_P | sum_{(k,n): k theta^n = P} c_n a_k |^2
>= 0, the sum running over the distinct real numbers P of the form k theta^n. QED
So on a time block [n_0, n_1] with n_1 < n_0 log p/log q the sequence (X_n) has the covariance of a stationary
sequence with spectral mass ||f||^2, up to the errors above (which are tiny unless m is close to n log p/log q).
Theorem A9 gives the corresponding statement for the laws. The open problem is the interaction between blocks.

WHERE THE DIFFICULTY IS. By the Gaussian integral, the Gram matrix of X_n(x) = f(theta^n x) in L^2(w) is
    <X_n, X_m>_w = sum_{k,l} a_k conj(a_l) exp( -pi (k theta^n - l theta^m)^2 ).
 * "Exact" pairs, k theta^n = l theta^m. If theta^d is irrational for every d >= 1 there are none (except
   (k,n) = (l,m) and k = l = 0). If theta^d is rational for some d >= 1, the exact pairs give a Toeplitz part
   r(m-n), r(d) = sum_{k = l theta^d} a_k conj(a_l), which is positive definite with r(0) = ||f||^2. A Toeplitz Gram
   matrix is what a (weakly) stationary sequence has; for those, the Rademacher-Menshov argument over the spectral
   bands |lambda| ~ 2^{-j} gives log log M (classical, not used in the proofs above). For integer theta there is
   even a genuine ergodic theorem (A2).
 * "Transient" pairs, 0 < |k theta^n - l theta^m| <~ 1, i.e. theta^{m-n} close to k/l. They contribute
   E(n,n+d) = sum a_k conj(a_l) exp(-pi theta^{2n}(k - l theta^d)^2), which decays only when theta^n |k - l theta^d|
   becomes large, i.e. after a time that depends on how well theta^d is approximated by rationals with
   denominators up to the frequencies present in f. Controlling E against the exact part, uniformly in theta,
   is the open step. (For general lacunary sequences, statements of the strength of (2) are believed to be false, see
   the Background; so the geometric form must be used here.)
 * Heuristic reason to believe (2): <X_{n+i}, X_{m+i}>_w = E_y <f(theta^n(. + y)), f(theta^m(. + y))>_w with y normal of
   variance (theta^{2i}-1)/(2 pi) (substitute x -> theta^{-i} x and split the wide Gaussian window into w and an
   independent shift). So the correlation at times n+i, m+i is an average over shifts y of the correlations of the
   phase-shifted functions f(theta^n(. + y)), f(theta^m(. + y)): averaging can destroy coherence, but it cannot
   create coherence that no phase-shifted pair had at times n, m. The obvious bad example for sqrt(log M)
   (X_n equal to a new function h_j on each dyadic block [2^j,2^{j+1})) seems to need coherence created at time 2^j.
 * For theta = p/q in lowest terms the time/frequency structure is explicit: a frequency k = q^v m (q prime,
   q not dividing m) at time n sits at the rational position k theta^n = m p^n q^{v-n}. Exact pairs lie on
   chains k_i = w p^{e-i} q^i, 0 <= i <= e, w coprime to pq (k_i theta^{n+i} does not depend on i); a non-exact
   pair within distance 1 forces the two times n < m to satisfy m >= n log p / log q (Lemma B2; a geometric gap,
   1.58 n for theta = 3/2).
   Theorem A9 is the same phenomenon for the process itself: on a window (n, n + n log theta/log q] the process
   (X_n) is, up to a factor 2, stationary, and the maximal ergodic theorem applies. But [1,M] consists of about
   (log M)(log q)/(log theta) such windows, and A9 says nothing about how the windows interact: used on each
   window separately it gives only a bound of the order (number of windows)^{1/2}, no better than A1.
   log log M would follow from a Rademacher-Menshov argument over the windows (as in Proposition B1), if the
   contributions of different windows were almost orthogonal. This is the missing step for rational theta.
 * A stationary model for every theta. The exact part R(n,m) = r(m-n) (pairs k theta^n = l theta^m) is the Gram
   matrix of a genuinely stationary process: let bR be the Bohr compactification of R (the dual of the discrete
   group R_d) with Haar probability measure mu_B, let D_theta be the automorphism of bR dual to t -> theta t on R_d
   (it preserves mu_B), and let pi: bR -> T be dual to the inclusion Z -> R_d. Then X^B_n := f o pi o D_theta^n is
   stationary (X^B_n = X^B_0 o D_theta^n), int X^B_n conj(X^B_m) dmu_B = sum_{k theta^n = l theta^m} a_k conj(a_l), and by
   (MET) its maximal function is bounded by 2||f|| in L^2(mu_B). For a trigonometric polynomial f the real process is
   the restriction of X^B_n to the dense line iota(R) (iota: R -> bR dual to the identity R_d -> R), weighted by w:
   X_n(u) = X^B_n(iota(u)). The line is mu_B-null, so L^2(mu_B)-bounds give nothing for the restriction; the Gram
   matrix of the real process is R + E with E the non-exact pairs. (For transcendental theta the X^B_n are
   independent, since 1, theta, theta^2, ... are linearly independent over Q; for theta = p/q the law of
   (pi D_theta^l omega)_{l>=0} is the measure nu of A9.)
 * For irrational theta the natural stationary model (Haar measure on the closure of {(theta^l z mod 1)_l : z in R})
   has dimension >= 2, while the law of a window of (X_n) is carried by a curve, so it is singular with respect to
   the model; the density argument of A9 breaks down. (By A6(b), however, for the first part of (2) it would be
   enough to treat rational theta, with constants independent of theta.)

NUMERICAL EVIDENCE (not a proof). For x sampled from w dx:
 (a) f = normalized indicator of [0,eta), theta = 1 + 1/q (q = 10, 30, 100, 300), M = q ln q + q, eta = 0.1, 0.01:
     || max_{N<=M} A_N f ||_w / ||f|| was between 1.05 and 1.15, with no growth in q.
 (b) Search for bad f with frequencies |k| <= 50..120 by alternating maximization over f and over the maximizing
     index N(x), theta in {2, 3/2, (1+sqrt 5)/2, 1.1, 5/2, e/2, 1.05, 1.02}, M up to 200: the ratio
     || max_{N<=M} |A_N f| ||_w / ||f|| on fresh samples was between 1.2 and 1.46, with no visible growth for
     M >= 16 (M <= 48 except for theta = 1.05, 1.02 where M = 60, 200, because of double precision).
```
