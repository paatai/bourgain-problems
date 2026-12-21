# CONSTRUCTOR report: P358 (BKK Question 2.1 and the fixed-beta question)

Verdict: **PARTIAL-CLAIM**. An unconditional equivalence (Theorem 1) and conditional consequences (Corollary 2,
Theorems 3 and 3'). No unconditional improvement of either bound in Question 2.1 is claimed.

Written 2026-12-21, 04:04-04:07 UTC; self-audited and extended 04:07-04:25 UTC (see LOG.md). All references below were
fetched into `refs/` and read at the cited place. Nothing here is refereed; this is an AI-generated note. The
brute-force script `check_lemmas.py` (output `check_lemmas_output.txt`) is a sanity check only; no proof uses it.

---------------------------------------------------------------------------------------------------------------------

## 0. The statements

Notation (BKK arXiv:1409.3033v1, eq. (I+), `refs/bkk_arxiv_v1.tex` l. 286-335). For f: {0,1}^n -> {0,1}, mu(f) = E f;
for S in [n], T = [n] \ S,

  J^+_S(f) = Pr_x[ exists y with y_T = x_T and f(y) = 1 ] = 2^{-|T|} |F_{|T}|   (F = f^{-1}(1)),
  I^+_S(f) = J^+_S(f) - E f.

I_j(f) = Pr_x[f(x) != f(x + e_j)], I(f) = sum_j I_j(f). For monotone increasing g and R in [n] let
g_{R->1}(x) := g(x OR 1_R) (a function on {0,1}^n whose coordinates in R are dummies), and for mu(g) in (0,1) write

  L(g) := log2(1/mu(g)),   G_g(R) := log2( mu(g_{R->1}) / mu(g) )  (the gain of R, in bits; >= 0).

**Efficiency.** For nonempty R, eff_g(R) := [G_g(R) / L(g)] / [|R| / n]: the fraction of the missing bits recovered
by R, divided by the fraction of coordinates used. R = [n] has efficiency exactly 1 (g_{[n]->1} = 1 for g != 0).

**NEG_C** (C > 0 fixed). For all a, eps in (0,1) there is n_0 such that for n >= n_0 every f: {0,1}^n -> {0,1} with
E f >= n^{-C} has S with |S| <= a n and J^+_S(f) >= 1 - eps.

**EFF_C.** For every A >= 1 there is n_0 such that for n >= n_0 every monotone g: {0,1}^n -> {0,1} with
n^{-C} <= mu(g) <= 1/4 and I(g) <= 2A mu(g) L(g) has a nonempty R with eff_g(R) >= A.

(Edge-isoperimetry, BKK Theorem 2.1: I(g) >= 2 mu L for mu <= 1/2, equality for subcubes; so "I <= 2A mu L" says g is
within a factor A of isoperimetric.)

**KK_{1/2}** (the Kahn-Kalai isoperimetric stability conjecture at p = 1/2). For every K >= 1 there are K_1(K) and
delta_1(K) > 0 such that for every n, every monotone g: {0,1}^n -> {0,1} with 0 < mu(g) <= 1/2 and
I(g) <= K mu(g) L(g) has R with |R| <= K_1 L(g) and mu(g_{R->1}) >= (1 + delta_1) mu(g).

This is Kahn-Kalai's Conjecture 6(a) (arXiv math/0603218, p. 4 of `refs/kahn_kalai_math0603218.txt`, l. 187-191;
Conjecture 4.1(a) of the CPC version, as cited by KLLM) specialised to p = 1/2: there F is (C log(1/p), p)-optimal if
p m'(p) <= C log(1/p) m(p) log_p m(p), and by the Russo-Margulis formula m'(1/2) = sum_j I_j = I(f), so at p = 1/2
this is I(f) <= 2 C log(2) mu log2(1/mu); C is arbitrary, so K is arbitrary. The same statement (with mu <= 1/2) is
Falik-Samorodnitsky's Conjecture 1.4 (`refs/falik_samorodnitsky_math0512636.txt` l. 133-139); Ellis's Conjecture 3.3
(general sets, any subcube; quoted in `refs/keevash_long_edgeiso_stability.txt` l. 52) implies it, because for
monotone g any subcube {x_R = y} has density at most mu(g_{R->1}). Status: open. KLLM (`refs/kllm_1906.05568.txt`
l. 204-214; JAMS 37 (2024)) write "The corresponding result with a similar conclusion was open even for C-optimal
functions!", and (l. 1485-1487) that the known uniform-measure results [Keller-Lifshitz, Keevash-Long] "are
substantially weaker"; those two papers only treat additive excess I <= 2 mu (L + M) with M = O(1).

**QKK_{1/2}(c0)** (a quantitative form). As KK_{1/2} with K_1(K) = e^{c0 K} and delta_1(K) = e^{-c0 K}.

---------------------------------------------------------------------------------------------------------------------

## 1. Results

**Theorem 1 (unconditional).** For every C > 0 the following are equivalent:
(a) NEG_C;
(b) EFF_C;
(b') EFF_C without the hypothesis I(g) <= 2A mu L (that hypothesis is free: high-influence functions have an
     efficient single coordinate);
(c) FB_C (negative answer to the fixed-beta question at beta = C, for every coalition fraction): for every
     a in (0,1) there is c_a > 0 such that for n large every f with n^{-C} <= E f <= 1/2 has S with |S| <= a n and
     I^+_S(f) >= c_a.

In words: the fixed-beta question of BKK (with 0.1 replaced by an arbitrary fraction a) has a negative answer at
exponent C if and only if every sparse (polynomial-density) monotone function that is within a constant factor of
edge-isoperimetric has boosting sets whose efficiency beats the trivial value 1 by an arbitrary constant factor.
Positive answers to the fixed-beta question (in the normalisation n^{-beta} <= E f <= 1/2) can only come from such
functions. (BKK's literal question fixes the fraction 0.1; (c) for every a is formally stronger than a negative answer
at a = 0.1 alone.)

**Corollary 2 (conditional).** KK_{1/2} implies NEG_C for every C. Consequently, under KK_{1/2}:
(i) the fixed-beta question has a negative answer: for every beta > 0, for n large every f with
n^{-beta} <= E f <= 1/2 has S with |S| <= 0.1 n and I^+_S(f) >= 1/4;
(ii) for all fixed alpha, delta in (0, 1/2): t*(alpha, delta; n) = n^{-omega(1)}, i.e. for every C, for n large no f
with n^{-C} <= E f < 1/2 has I^+_S(f) < alpha for all |S| = (1/2 - delta) n.
In fact the proof only needs KK_{1/2} with |R| <= r_K(n) for some r_K(n) = o(n / log n), restricted to
n^{-C} <= mu <= 1/4 (boosting sets of size up to o(n/log n), instead of O(log(1/mu))).

**Theorem 3 (conditional, quantitative).** Assume QKK_{1/2}(c0). For all a in (0,1), eps in (0,1/2), with
theta := a / (4 + 32 c0), for n >= n_0(a, eps, c0) every f with E f >= 2^{-n^theta} has S with |S| <= a n and
J^+_S(f) >= 1 - eps. Hence t*(alpha, delta; n) <= 2^{-n^{theta}} with theta = (1/2 - delta)/(4 + 32 c0). Together with
BKK's exp(-n^{1-c_delta}) <= t*: under QKK_{1/2}, log log(1/t*) = Theta_delta(log n), i.e. BKK's random-CNF
construction is qualitatively optimal.

**Theorem 3' (general dependence).** Assume KK_{1/2} with delta_1(K) <= 1 (no loss) and K_1(K)/delta_1(K) <= Phi(K)
for a nondecreasing Phi >= 1. Fix a in (0,1], eps in (0,1/2], let eta = eta(a/2) (Lemma C), L_* = eta log2 n. If
L_0 = L_0(n) >= L_* satisfies

  K Phi(K) L_0^2 <= 2n,   where K := (8/a)(ln(L_0/L_*) + 1),

then for n >= n_0(a, eps, Phi) every f with E f >= 2^{-L_0} has S with |S| <= a n and J^+_S(f) >= 1 - eps.
Examples (with a = 1/2 - delta, eps = 1/2 - alpha for Question 2.1):
- Phi(K) finite for each K (plain KK_{1/2}): L_0 = C log2 n for every fixed C, i.e. Corollary 2.
- Phi(K) = e^{2 c0 K} (QKK): L_0 = n^{a/(2a + 16 c0) - o(1)}; this is Theorem 3 with a slightly better exponent.
- Phi(K) = exp(e^{cK}) (doubly exponential): L_0 = Theta((log n)^{1 + a/(8c)}), so t* <= exp(-Omega((log n)^{1 + a/(8c)})):
  still n^{-omega(1)}, but only quasi-polynomial.
So every quantitative form of KK_{1/2} gives t* = n^{-omega(1)}, and the quality of the bound is governed by Phi alone.

**Remark 4 (the exponential dependence in QKK is forced).** For the dual tribes function (2^w disjoint OR-clauses of
width w, n = w 2^w) one has mu in [1/4, 1/e], I <= 3 w mu L, and for 0 < d <= 1 any R with
mu(g_{R->1}) >= (1+d) mu has |R| >= 2^{w-2} d. So in any valid KK_{1/2}, K_1(K)/delta_1(K) >= 2^{K/3 - 3}: polynomial
dependence is impossible, and QKK is the natural quantitative form (it is also the form of KLLM's dense-regime
Theorem 1.4, `refs/kllm_1906.05568.txt` l. 186-197: |J| = O(K), additive boost e^{-O(K)}, improving Bourgain's
e^{-O(K^2)}). The same example shows QKK_{1/2}(c0) can only hold if c0 >= (ln 2)/6.

**Remark 5 (P359 transfer; not an improvement).** J^+_S is monotone in S, so every example for half-size coalitions
is an example for (1/2 - delta)n. The P359 minority products (b blocks of size 2r+1; max_{|S|=n/2} J^+_S =
(1-2^{-(r+1)})^{b/2}, P359 sheet, verified) with b ~ 2^{r+2} ln(1/alpha) give t*(alpha, delta) >=
2^{-(1+o(1)) n/(2 log2 n)} for every delta >= 0, and random-lines products give exp(-O(n (loglog n)^2/(log n)^2)).
For every fixed delta > 0 this is far below BKK's exp(-n^{1-c_delta}); it helps only for delta = delta(n) -> 0.

---------------------------------------------------------------------------------------------------------------------

## 2. Lemmas

**Lemma A (monotonisation; BKK p. 3, `refs/bkk_arxiv_v1.tex` l. 410-416, proof included).** For every f there is a
monotone increasing g with mu(g) = mu(f) and J^+_S(g) <= J^+_S(f) for every S.

Proof. For i in [n] let sigma_i be the up-shift: for every pair {x, x + e_i} with x_i = 0 containing exactly one
element of F, replace x by x + e_i; leave all other pairs alone. Thus z in sigma_i F with z_i = 1 iff z in F or
z + e_i in F, and z in sigma_i F with z_i = 0 iff z in F and z + e_i in F; |sigma_i F| = |F|, and y -> sigma(y) is a
bijection F -> sigma_i F changing at most coordinate i. Fix T = [n] \ S and write pi_T for restriction to T.
If i is not in T, pi_T(sigma_i F) = pi_T(F). If i is in T, let G = pi_T(F) and let sigma_i^T be the up-shift in
{0,1}^T. Take u = z_T with z in sigma_i F. If u_i = 1 then z in F or z + e_i in F, so u in G or u + e_i in G, so
u in sigma_i^T G. If u_i = 0 then z, z + e_i in F, so u, u + e_i in G, so u in sigma_i^T G. Hence
pi_T(sigma_i F) is contained in sigma_i^T(G), which has |G| elements, so J^+_S(sigma_i f) <= J^+_S(f).
Each nontrivial shift strictly increases sum_{y in F} |y|, so iterating reaches F* fixed by all sigma_i; such F* is an
up-set (y in F*, y_i = 0 and y + e_i not in F* would be moved). QED

**Lemma B (monotone calculus).** Let g be monotone increasing.
(a) J^+_S(g) = mu(g_{S->1}) (for monotone g the best completion of x_T is y = x OR 1_S).
(b) g_{R->1} is monotone, (g_{R->1})_{R'->1} = g_{(R cup R')->1}, and coordinates of R are dummies of g_{R->1}.
(c) mu(g_{j->1}) = mu(g) + I_j(g)/2.
Proof of (c): with g_{j->0}(x) = g(x AND NOT e_j), mu(g) = (mu(g_{j->1}) + mu(g_{j->0}))/2 and, since
{x OR e_j, x AND NOT e_j} = {x, x + e_j} and g(x OR e_j) >= g(x AND NOT e_j),
mu(g_{j->1}) - mu(g_{j->0}) = Pr[g(x) != g(x + e_j)] = I_j(g). QED

**Lemma C (KKL finishing; = BKK Theorem 2.4, `refs/bkk_arxiv_v1.tex` l. 521-530, proof included).** Let c > 0 be
the KKL constant: every f on {0,1}^n with E f = t has some l with I_l(f) >= c t(1-t) log2(n)/n (Kahn-Kalai-Linial
1988, as stated in BKK Theorem 2.2, l. 484-495; BKK's I_l = I_{{l}} = I^+_l + I^-_l is Pr[f(x) != f(x + e_l)], as
here, and the base of their "log n" only changes c). For a in (0,1],
eps in (0,1/2] put eta(a) := c a / (16 ln 2). There is n_1(a, eps) such that for n >= n_1 every monotone g on
{0,1}^n with mu(g) >= n^{-eta(a)} has R, |R| <= a n, with mu(g_{R->1}) >= 1 - eps.

Proof. Put g_0 = g; while mu_k := mu(g_k) < 1 - eps, apply KKL to g_k (a function on {0,1}^n; dummy coordinates do
not matter) to get l_k, and set g_{k+1} = (g_k)_{l_k->1}. By Lemma B(c),
mu_{k+1} >= mu_k + (c/2) mu_k (1 - mu_k) log2(n)/n. Let x = c log2(n)/(4n). While mu_k <= 1/2, mu_{k+1} >= mu_k(1+x),
so this phase has at most 1 + ln(n^eta/2)/ln(1+x) <= 1 + (1+o(1)) eta ln(n)/x = (1+o(1)) (4 ln 2 / c) eta n
= (1+o(1)) a n/4 steps. While mu_k > 1/2, 1 - mu_{k+1} <= (1 - mu_k)(1 - x), so this phase has at most
1 + ln(1/(2 eps))/x = o(n) steps. R = {l_0, l_1, ...} has |R| <= a n for n large, and mu(g_{R->1}) >= 1 - eps by
Lemma B(b). QED

**Lemma D (iteration).** Let 0 < L_* < L_0 and A > 0. Suppose every monotone g on {0,1}^n with L_* < L(g) <= L_0
has a nonempty R with eff_g(R) >= A. Then every monotone f on {0,1}^n with L(f) <= L_0 has R* with
|R*| < (n/A)(ln(L_0/L_*) + 1) and L(f_{R*->1}) <= L_*.

Proof. Put f_0 = f. While L_k := L(f_k) > L_* (then L_k <= L_0, because restrictions do not decrease mu), choose
R_k as in the hypothesis and put f_{k+1} = (f_k)_{R_k->1}. Then L_{k+1} = L_k - G_{f_k}(R_k) <= L_k(1 - A|R_k|/n);
as L_{k+1} >= 0, A|R_k| <= n, and L_{k+1} <= L_k e^{-A|R_k|/n}. Each step lowers L by at least A L_*/n > 0, so the
process stops, at some index m with L_m <= L_*. If m >= 1, L_* < L_{m-1} <= L_0 exp(-A sum_{k<m-1} |R_k|/n), so
sum_{k<m-1} |R_k| < (n/A) ln(L_0/L_*), and |R_{m-1}| <= n/A. R* = union of the R_k; f_{R*->1} = f_m by
Lemma B(b). QED

---------------------------------------------------------------------------------------------------------------------

## 3. Proofs of the results

**Proof of Theorem 1.**

(NEG_C => EFF_C, without the influence hypothesis.) Given A >= 1, apply NEG_C with a = 1/(2A), eps = 1/2. For
n >= n_0 and monotone g with n^{-C} <= mu(g) <= 1/4 we get S with |S| <= n/(2A) and, by Lemma B(a),
mu(g_{S->1}) >= 1/2. S is nonempty because mu(g) < 1/2. Since L = L(g) >= 2, G_g(S) >= log2(1/(2 mu)) = L - 1 >= L/2,
while A L |S|/n <= L/2. So eff_g(S) >= A.

(EFF_C => NEG_C.) Fix a, eps in (0,1); we may take eps <= 1/2. Let eta = eta(a/2) (Lemma C) and
A := max(1, (2/a)(ln(C/eta) + 1)). Take n at least n_0(EFF_C, A), n_1(a/2, eps), and so large that n^{-eta} <= 1/4
and 2 A C log2 n <= n.

Claim: every monotone g with n^{-C} <= mu(g) < n^{-eta} has a nonempty R with eff_g(R) >= A. Write L = L(g), so
eta log2 n < L <= C log2 n. If I(g) <= 2 A mu L, use EFF_C (mu < n^{-eta} <= 1/4). Otherwise some j has
I_j(g) >= I(g)/n > 2 A mu L/n, and by Lemma B(c), G_g({j}) = log2(1 + I_j/(2 mu)) >= log2(1 + A L/n) >= A L/n,
using log2(1+x) >= x on [0,1] and A L/n <= A C log2(n)/n <= 1/2. So eff_g({j}) >= A.

Now let E f >= n^{-C}. Lemma A gives monotone g with mu(g) = mu(f) and J^+_S(g) <= J^+_S(f) for all S. If
mu(g) >= n^{-eta}, Lemma C (with a/2) gives S with |S| <= a n/2 and J^+_S(g) = mu(g_{S->1}) >= 1 - eps. Otherwise
Lemma D with L_0 = C log2 n, L_* = eta log2 n and the Claim gives R* with
|R*| < (n/A)(ln(C/eta) + 1) <= a n/2 and mu(g_{R*->1}) >= n^{-eta}; Lemma C applied to g' = g_{R*->1} gives R' with
|R'| <= a n/2 and mu(g'_{R'->1}) >= 1 - eps. With S = R* cup R', Lemma B gives
J^+_S(g) = mu(g_{S->1}) = mu(g'_{R'->1}) >= 1 - eps, and |S| <= a n. Finally J^+_S(f) >= J^+_S(g). QED

This proves (a) => (b') => (b) => (a) ((b') => (b) is trivial).

((a) => (c).) NEG_C with eps = 1/4 gives J^+_S(f) >= 3/4, so I^+_S(f) >= 3/4 - E f >= 1/4 =: c_a.

((c) => (a).) Fix a, eps in (0,1), eps <= 1/2, and f with E f >= n^{-C}; let g be as in Lemma A. If
mu(g) > 1/2 (>= n^{-eta(a)}), Lemma C finishes. Otherwise apply (c) with a/2 to g: some S_1 with |S_1| <= a n/2 has
mu(g_{S_1->1}) = J^+_{S_1}(g) >= c_{a/2} >= n^{-eta(a/2)} for n large. Lemma C (with a/2) applied to
g' = g_{S_1->1} gives S_2 with |S_2| <= a n/2 and mu(g'_{S_2->1}) >= 1 - eps. For S = S_1 cup S_2,
J^+_S(f) >= J^+_S(g) = mu(g_{S->1}) >= 1 - eps and |S| <= a n. QED

**Proof of Corollary 2.** Fix C and A >= 1 and apply KK_{1/2} with K = 2A: a monotone g with n^{-C} <= mu <= 1/4 and
I(g) <= 2A mu L has R with |R| <= K_1 L and mu(g_{R->1}) >= (1 + delta_1) mu; R is nonempty, and
G_g(R) >= log2(1 + delta_1) >= A L |R|/n as soon as A K_1 C^2 (log2 n)^2 / n <= log2(1 + delta_1). So EFF_C holds,
hence NEG_C by Theorem 1. (Only |R| <= r(n) = o(n/log n) was used.)
(i) Apply NEG_beta with a = 0.1, eps = 1/4: J^+_S(f) >= 3/4, so I^+_S(f) = J^+_S(f) - E f >= 3/4 - 1/2 = 1/4.
(ii) Apply NEG_C with a = 1/2 - delta, eps = 1/2 - alpha: if n^{-C} <= t = E f < 1/2, some S with
|S| <= (1/2 - delta) n has J^+_S(f) >= 1/2 + alpha, so I^+_S(f) >= 1/2 + alpha - t > alpha; enlarging S to size
exactly (1/2 - delta) n keeps this (J^+_S is monotone in S). So t*(alpha, delta; n) < n^{-C} for n large. QED

**Proof of Theorem 3.** Let eta = eta(a/2), L_0 = n^theta, L_* = eta log2 n,
K := (8/a)(theta ln n + 1), A := K/2 = (4/a)(theta ln n + 1). For n large:
(1) every monotone g with L_* < L(g) <= L_0 has a nonempty R with eff_g(R) >= A. If I(g) > K mu L, a single
coordinate gives G >= log2(1 + K L/(2n)) >= K L/(2n) (K L_0 <= 2n for n large), i.e. eff >= K/2 = A. Otherwise
QKK_{1/2}(c0) (mu <= n^{-eta} <= 1/2) gives R with |R| <= e^{c0 K} L and G >= log2(1 + e^{-c0 K}) >= e^{-c0 K}, so
eff_g(R) >= n e^{-2 c0 K} / L^2 >= n^{1 - 2 theta - 16 c0 theta/a} e^{-16 c0/a}. With theta = a/(4 + 32 c0),
2 theta + 16 c0 theta / a = (2a + 16 c0)/(4 + 32 c0) <= 1/2, so this is >= n^{1/2} e^{-16 c0/a} >= A for n large.
(2) Lemma D gives, for monotone g with L(g) <= n^theta, a set R* with |R*| < (n/A)(theta ln n + 1) = a n/4 and
mu(g_{R*->1}) >= n^{-eta}; here we used ln(L_0/L_*) <= theta ln n (as L_* >= 1).
(3) Lemma C (a/2) finishes with a further a n/2 coordinates; Lemma A transfers to arbitrary f, exactly as in the
proof of Theorem 1. For Question 2.1 take a = 1/2 - delta, eps = 1/2 - alpha as in Corollary 2(ii). QED

**Proof of Theorem 3'.** As for Theorem 3 with A := K/2. (1) For monotone g with L_* < L(g) <= L_0 (so
mu(g) < n^{-eta} <= 1/2): if I(g) > K mu L, a single coordinate has eff >= K/2, using K L_0 <= 2n (implied by the
hypothesis since Phi >= 1 and L_0 >= 1). Otherwise KK_{1/2} gives R with |R| <= K_1 L and G >= log2(1 + delta_1) >=
delta_1, so eff_g(R) >= delta_1 n/(K_1 L^2) >= n/(Phi(K) L_0^2) >= K/2. (2) Lemma D:
|R*| < (n/A)(ln(L_0/L_*) + 1) = (2n/K)(ln(L_0/L_*) + 1) = a n/4. (3) Lemma C (a/2) and Lemma A as before.
Examples: for Phi(K) = e^{2 c0 K}, Phi(K) = (e L_0/L_*)^{16 c0/a} and K = O(log n), so the hypothesis holds for
L_0 = n^{a/(2a+16c0)} (log n)^{-2}, say, and n large. For Phi(K) = exp(e^{cK}), e^{cK} = (e L_0/L_*)^{8c/a}, and the
hypothesis holds for L_0 = L_* (ln n)^{a/(8c)}/(2e) and n large, because then e^{cK} <= 2^{-8c/a} ln n and
K L_0^2 = n^{o(1)}. QED

**Proof of Remark 4.** Dual tribes: g = AND of s = 2^w disjoint ORs of w variables. mu = (1 - 2^{-w})^{2^w} in
[1/4, 1/e], so L in [log2 e, 2]. I_i = 2^{-(w-1)} (1 - 2^{-w})^{2^w - 1}, so I = 2 w mu/(1 - 2^{-w}) <= 4 w mu
<= 3 w mu L (as L >= 1.44). If R meets h <= |R| clauses, mu(g_{R->1})/mu = (1 - 2^{-w})^{-h} <= e^{2^{1-w} h}, so a
boost 1 + d (d <= 1) needs |R| >= 2^{w-1} ln(1+d) >= 2^{w-2} d. With K = 3w and (without loss of generality, since
a boost 1 + delta_1 contains a boost 1 + min(delta_1, 1)) delta_1 <= 1: K_1(K) * 2 >= K_1 L >= |R| >= 2^{w-2} delta_1,
so K_1/delta_1 >= 2^{w-3} = 2^{K/3 - 3}. For QKK_{1/2}(c0) this reads e^{6 c0 w} >= 2^{w-3} for all w, forcing
c0 >= (ln 2)/6. QED

---------------------------------------------------------------------------------------------------------------------

## 4. What this does and does not settle

Does:
- Reduces BKK's fixed-beta question (negative direction) and the statement t*(alpha, delta) = n^{-omega(1)} for fixed
  delta to a boosting statement about nearly isoperimetric sparse monotone functions (Theorem 1). For the fixed-beta
  question with an arbitrary coalition fraction a in place of 0.1 the reduction is an equivalence (Theorem 1 (c)).
- Shows that the Kahn-Kalai stability conjecture at p = 1/2 (a well-known open conjecture from 2006, in a much weaker
  form: boosting sets of size o(n/log n) instead of O(log(1/mu))) answers the fixed-beta question negatively and gives
  t* = n^{-omega(1)} (Corollary 2). Contrapositive: a positive answer to the fixed-beta question would produce, for some
  A, infinitely many monotone g with n^{-C} <= mu <= 1/4, I(g) <= 2A mu log2(1/mu), and no nonempty R of efficiency
  >= A; in particular no set of size <= c n/log2 n boosts mu by a factor 1 + d (c = log2(1+d)/(A C)). These would be
  counterexamples to the Kahn-Kalai conjecture of a very strong ("spread at scale n/log n") kind.
- Shows that the exponential-dependence form of the same conjecture would make BKK's random-CNF lower bound
  qualitatively sharp: log log(1/t*) = Theta_delta(log n) (Theorem 3).

Does not:
- Prove either bound of Question 2.1 unconditionally. The unconditional state is unchanged:
  exp(-n^{1-c_delta}) <= t* <= n^{-beta(alpha,delta)}.
- Answer the fixed-beta question unconditionally.
- Improve constructions: the P359 constructions transfer but are worse than BKK's for fixed delta (Remark 5).
- The hypotheses KK_{1/2} / QKK_{1/2} are open; I made no progress on them (failed attempts in LOG.md, entry
  "Attempts at an unconditional weak stability statement").

Novelty check: BKK (arXiv v1 and ToC 2024) never mention the stability conjecture (grep for "optimal", "stability",
"isoperimetric" hits only their use of the edge-isoperimetric inequality). Kahn-Kalai, Falik-Samorodnitsky,
Keller-Lifshitz, Keevash-Long and KLLM do not mention coalitions. Kalai's 2014 AMS-IMU talk (slides
`refs/kalai_2014_slides_amsimu21.txt` l. 90-127; blog post `refs/kalai_blog_2014_influence_threshold_noise.html`)
lists "Problem 1: inverse theorem for edge expansion: understand f with I(f) <= K E(f) log(1/E(f))" next to
"Problem 3" (the projection form of Question 2.1), but states no implication between them; the blog connects Problem 1
only to the expectation-threshold conjecture. The same slides (l. 200-205) describe BKK's positive proof as switching
between a large-total-influence phase and a KKL/Sauer-Shelah phase; the present reduction is in that spirit. The
ingredients (shifting, greedy KKL iteration) are standard; the content is the observation that the greedy argument
fails exactly on nearly isoperimetric functions and that efficiency, not boost size, is the right parameter. A referee
may well regard Theorem 1 as folklore-level; the claim is its precise form and Corollary 2 / Theorem 3.

---------------------------------------------------------------------------------------------------------------------

## 5. Delicate steps for the auditor

1. Lemma A: the direction (shifting can only decrease every J^+_S) and the case i in T (trace of the shifted family is
   inside the shift of the trace). BKK assert this without proof (l. 410-416).
2. Lemma B(a): for monotone g, J^+_S(g) = mu(g_{S->1}); the coalition's choice never needs zeros.
3. Lemma C: KKL is applied to functions with dummy coordinates; the bound c t(1-t) log2(n)/n holds for every function
   on {0,1}^n. The chosen coordinate has positive influence, hence is not a dummy (not needed for the count).
4. Lemma D: the last step is bounded separately by n/A (because L >= 0), the others by the exponential decay.
5. Theorem 1, Claim: log2(1+x) >= x needs x = A L/n <= 1; ensured by 2 A C log2 n <= n.
6. The translation of Kahn-Kalai's (C log(1/p), p)-optimality to p = 1/2 uses Russo-Margulis: for monotone F,
   d mu_p(F)/dp at p = 1/2 equals sum_j Pr[j pivotal] = I(f).
7. Question 2.1 asks for t in (0, 1/2); for the fixed-beta question I impose E f <= 1/2 (f = 1 has no influential
   sets, so some upper bound on E f is necessary).
8. Theorem 3: the exponent bookkeeping 2 theta + 16 c0 theta/a <= 1/2 uses a <= 1.
