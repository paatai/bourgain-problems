# P334: the Lyapunov exponent over x -> Kx is uniformly positive for every non-constant trigonometric polynomial

Own deduction of worker X2, 22 December 2026. AI-produced. NOT AUDITED. No computer is used in the proof; no explicit constant is obtained.

[Added on 22 December 2026, after the audit: AUDIT.md, verdict VALID WITH MINOR FIXES; BLIND.md, blind reconstruction, successful. The text below is the audited one, only the marks [A1] to [A9] were added. They refer to the note at the end of this file, which contains the corrections. The version to be cited is the paper papers/p334-lyapunov-exponent-trigonometric-polynomials.tex.]

## 0. The question

Source: J. Bourgain, E. Bourgain-Chang, "A note on Lyapunov exponents of deterministic strongly mixing potentials", J. Spectral Theory 5 (2015), arXiv:1312.6164, Section 1. Model (1.1):

> H_x = Delta + V_x with V_x(j) = lambda f(K^j x), x in T, K in Z_+, K >= 2.

> "At the other end, if we assume for instance f a non-constant trigonometric polynomial and |lambda| > lambda_f, M. Herman subharmonicity technique applies to prove positivity of the exponents [...] These seemed to be the only available strategies, which do not cover intermediate ranges of lambda (note also that Herman's method is quite restrictive for the function f)."

Their own Theorem 1 needs K large (depending on f). Sheet P334, "What remains": "positivity at every energy (uniform positivity) for specific f, e.g. f = cos 2 pi x over the doubling map, at intermediate lambda", and at the end of "Our progress": "Uniform positivity for 0 < |lambda| < 0.1125, and for other sampling functions, remains open."

## 1. Theorem

Let K >= 2 be an integer and let f be a non-constant real trigonometric polynomial, f(x) = sum_{|k|<=d} c_k e(kx), e(x) = exp(2 pi i x), d >= 1, c_d != 0, c_{-k} = conj(c_k). For E in R put

    A(x) = A_E(x) = [[E - f(x), -1], [1, 0]],   M_n(x) = A(K^{n-1}x) ... A(Kx) A(x),
    L(E) = lim (1/n) int_0^1 log ||M_n(x)|| dx.

**Theorem.** (1) L(E) > 0 for every E in R. (2) inf_{E in R} L(E) > 0. More generally, if F is a compact set of non-constant real trigonometric polynomials of degree <= D, then inf { L_f(E) : f in F, E in R } > 0. [A5]

(The coupling constant is part of f. So for fixed f the exponent of lambda f is uniformly positive for lambda in any compact subset of R \ {0}; for |lambda| large Herman's bound applies, so it is uniformly positive on |lambda| >= lambda_1 for every lambda_1 > 0.)

**What was known.** [additions: A3]
- Avila, Damanik, Zhang, Invent. Math. 231 (2023), 851-927, Theorem 7.1: for non-constant Hoelder f the set {L = 0} is discrete; it is empty for f in a residual set; inf L > 0 for f in an open dense subset of a small ball. Nothing about a given f at every energy.
- Damanik, Killip, Comm. Math. Phys. 257 (2005), 287-290: L > 0 for almost every E.
- Zhang, Comm. Math. Phys. 405 (2024), article 231, Section 1.1: "it's expected that uniform positivity holds for all couplings for general potentials. However, for a very long time the only known examples that uniform positivity holds are potentials given by trigonometric polynomials where Herman's [H] trick applies" (that is, for large lambda).
- This project: cosine, K = 2, |lambda| >= 0.1125, computer-assisted, with explicit constants.
- For general f, even real-analytic f, the statement is false: Bjerkloev, Comm. Math. Phys. 379 (2020), 353-360, Section 1: if phi is bounded and measurable with mean 0, v(x) = exp(phi(Tx)) + exp(-phi(x)) and lambda = 1, "then L(0) = 0". So a restriction on f is necessary, and trigonometric polynomials are the class named in the source.

**Idea.** If L(E) = 0, or if L(E_n) -> 0 as E_n -> E, then the projective cocycle has an invariant section that depends on x only. The expansion of x -> Kx makes this section extend to a meromorphic function Z on the whole plane, 1-periodic (or 2-periodic), with Z(Kx) = E - f(x) - 1/Z(x). By growth, Z is a rational function of e(x). Counting zeros and poles, and a descent, show that there is no such rational function. The first step is the mechanism of Ledrappier, Bonatti-Gomez-Mont-Viana, Avila-Viana, Viana-Yang and Avila-Damanik-Zhang; the last two steps are what is new here.

**Notation.** T x = Kx mod 1; "a.e." refers to Lebesgue measure on [0,1). SL_2(C) acts on P^1(C); for a vector (v_1, v_2) use the coordinate z = v_1/v_2, so A(x).z = a(x) - 1/z with a = E - f. A is an entire function of x with A(x+1) = A(x). Lambda = max_{x real} ||A(x)|| = max ||A(x)^{-1}||. For a line (or a vector) v put sigma(x,v) = log(|A(x)v|/|v|); |sigma| <= log Lambda. theta is the rotation-invariant probability on P^1(R).

Omega = {0,...,K-1}^N with the uniform product measure P. For omega in Omega and x in C let

    k_n = sum_{i=1}^n omega_i K^{i-1},   x_{-n} = (x + k_n)/K^n,   G_n(x) = G_n^omega(x) = A(x_{-1}) A(x_{-2}) ... A(x_{-n}).

So K x_{-n} = x_{-n+1} mod 1, and for x in [0,1): x_{-n} in [0,1) and G_n(x) = M_n(x_{-n}). The map S(x,omega) = (x_{-1}, shift(omega)) is a bijection (mod 0) of Xhat = [0,1) x Omega that preserves Leb x P; its inverse is That(y,eta) = (Ky - [Ky], ([Ky], eta_1, eta_2, ...)), the natural extension of T, a two-sided Bernoulli shift, so S is ergodic. S^n(x,omega) = (x_{-n}, shift^n omega).

## 2. Algebraic lemma

**Lemma 1.** Let a in C[q, 1/q] have lowest exponent -D and highest exponent D, D >= 1. There are no R_1, R_2 in C(q) u {infinity} (constants allowed, R_1 = R_2 allowed) with

    R_2(q^K) = a(q) - 1/R_1(q),   R_1(q^K) = a(q) - 1/R_2(q).      (2.1)

*Proof.* (i) R_1 = 0 identically gives R_2 = infinity and then R_1(q^K) = a, so a = 0: impossible. R_1 = infinity gives R_1(q^K) = infinity = a - 1/R_2, so R_2 = 0, while R_2(q^K) = a - 0 = a: impossible. The same for R_2.

(ii) *Order at q = 0.* Let m_i = ord_0 R_i. By (2.1), K m_2 = ord_0(a - 1/R_1), where ord a = -D, ord(1/R_1) = -m_1.
 - If m_1 < D, then K m_2 = -D; so m_2 < 0 < D and by symmetry K m_1 = -D.
 - If m_1 > D, then K m_2 = -m_1 < 0, so m_2 < D, so K m_1 = -D < 0: contradiction.
 - If m_1 = D, then m_2 = D (m_2 < D would give m_1 = -D/K, and m_2 > D is excluded).

So m_1 = m_2 = m with m = D or m = -D/K. In the same way ord_infinity R_1 = ord_infinity R_2 = m' with m' = D or m' = -D/K.

(iii) *Zeros and poles in C\*.* a is regular on C\*. So for q_0 in C\*: R_1 has a zero of order k at q_0 iff a - 1/R_1 = R_2(q^K) has a pole of order k at q_0 iff R_2 has a pole of order k at q_0^K (q -> q^K is a local isomorphism at q_0). Let N_i, P_i be the numbers of zeros and poles of R_i in C\* with multiplicity. Each point has K roots of order K, so N_1 = K P_2 and N_2 = K P_1. The sum of all orders of R_i on P^1 is zero:

    K P_2 - P_1 + m + m' = 0,   K P_1 - P_2 + m + m' = 0.

Adding, (K-1)(P_1+P_2) = -2(m+m'), so m + m' <= 0, so not both are D, and D - D/K > 0 excludes the mixed case. Hence m = m' = -e with e = D/K, a positive integer. Subtracting, P_1 = P_2 = P, and (K-1)P = 2e, so P >= 1.

(iv) Let V_i be the monic polynomial of degree P whose roots are the poles of R_i in C\*; V_i(0) != 0. By (iii)

    R_1 = c_1 V_2(q^K) / (q^e V_1(q)),   R_2 = c_2 V_1(q^K) / (q^e V_2(q)),   c_1 c_2 != 0,

and (2.1), multiplied by V_2(q^K) and V_1(q^K), becomes

    c_2 q^{-eK} V_1(q^{K^2}) + c_1^{-1} q^e V_1(q) = a(q) V_2(q^K),
    c_1 q^{-eK} V_2(q^{K^2}) + c_2^{-1} q^e V_2(q) = a(q) V_1(q^K).      (2.2)

(v) *Descent.* Consider any solution of (2.2) with a a Laurent polynomial, e >= 1 an integer, V_i monic of the same degree P >= 1, V_i(0) != 0. Split by exponents mod K: V_1 = sum_{s=0}^{K-1} q^s V_{1,s}(q^K). In the first line of (2.2) the term with V_1(q^{K^2}) has only exponents = 0 mod K. So for each s with e + s != 0 mod K the part of exponents = e + s gives

    V_{1,s}(t) = (Laurent polynomial in t) * V_2(t).

As V_2(0) != 0, V_2 divides V_{1,s} in C[t]. But deg V_{1,s} <= P/K < P = deg V_2. So V_{1,s} = 0. Hence V_1(q) = q^{s_0} V_{1,s_0}(q^K) with s_0 = -e mod K; V_1(0) != 0 forces s_0 = 0. So K | e, V_1(q) = V_1'(q^K), and all parts of a V_2(q^K) with exponents != 0 mod K vanish, so a(q) = a'(q^K). By symmetry V_2(q) = V_2'(q^K). Here K | P, V_i' is monic of degree P/K >= 1, V_i'(0) != 0. Insert this in (2.2), put t = q^K, e = K e':

    c_2 t^{-e'K} V_1'(t^{K^2}) + c_1^{-1} t^{e'} V_1'(t) = a'(t) V_2'(t^K),   and symmetrically.

This is (2.2) with e' = e/K, P' = P/K. Repeating, e is divisible by every power of K. Contradiction. QED

*Remark (the symmetry of the exponents is needed).* a = c q^{Km} + c^{-1} q^{-m} has the solution R_1 = R_2 = c q^m. This a is not real on |q| = 1. The lemma uses that f is real only through the equality of the two extreme exponents.

## 3. There is no meromorphic invariant section

**Proposition 2.** There are no meromorphic functions Z_1, Z_2 on C (constants with values in P^1(C) and Z_1 = Z_2 allowed), both with period 2, such that Z_2(Kx) = A(x).Z_1(x) and Z_1(Kx) = A(x).Z_2(x) on C.

*Proof.* Suppose they exist. Let R_i: C\* -> P^1(C) be the holomorphic map with R_i(e(x/2)) = Z_i(x). We show that R_i is rational. Let Z_i be non-constant.

Let g_i: {|x| < 2} -> C^2 \ {0} be holomorphic with Z_i = [g_i] (a meromorphic function on a disc is a quotient of holomorphic functions without common zeros). For |x| < 2K^n put

    W(x) = A(x/K) A(x/K^2) ... A(x/K^n) g_{i+n}(x/K^n)   (index of g mod 2).

Then W is holomorphic, has no zero, and [W(x)] = Z_i(x), because Z_i(y) = A(y/K).Z_{i+1}(y/K). There is C_0 with ||A(y)||, ||A(y)^{-1}|| <= C_0 e^{2 pi d |Im y|} on C. So for |x| <= K^n

    | log|W(x)| | <= n log C_0 + 2 pi d K^n (1/K + 1/K^2 + ...) + C <= C_1 K^n,

C_1 independent of n. Let c = [c_1 : c_2] in P^1(C), |c_1|^2+|c_2|^2 = 1, c != Z_i(0). The solutions of Z_i(x) = c in |x| < 2K^n are the zeros of h = c_2 W_1 - c_1 W_2, h != 0, |h| <= |W|, and |h(0)| = |W(0)| dist(c, Z_i(0)) with the sine distance. By Jensen's formula h has at most (2 C_1 K^n + C(c))/log 2 zeros in |x| <= K^n/2. If Z_i(x) = c has N solutions that are different mod 2, then by periodicity there are at least N(K^n/2 - C(N)) solutions in |x| <= K^n/2. Let n -> infinity: N <= 4C_1/log 2. So R_i takes every value c != Z_i(0) at most N_0 times on C\*. By the great Picard theorem 0 and infinity are not essential singularities of R_i, so R_i is rational.

With p = e(x/2) the equations are R_2(p^K) = a(p^2) - 1/R_1(p), R_1(p^K) = a(p^2) - 1/R_2(p), where a(q) = E - sum c_k q^k; the Laurent polynomial a(p^2) has extreme exponents -2d and 2d. This contradicts Lemma 1 with D = 2d. QED

## 4. L(E) = 0 is impossible

Fix E with L(E) = 0.

**4.1 Holonomies.** *For a.e. omega the limit H(x) = H^omega(x) = lim_n G_n(x) G_n(0)^{-1} exists locally uniformly for x in C.* So H is entire, H(x) in SL_2(C), and H(x) is real for real x.

*Proof.* Choose N with (1/N) int log||M_N|| < (log K)/16 and put phi = (1/N) log||M_N|| >= 0, a Lipschitz function on T. By submultiplicativity (average over the N possible starting points) log||M_n(y)|| <= sum_{l<n} phi(K^l y) + C for all y, n. If y, y' lie in the same interval [k/K^n, (k+1)/K^n], the two sums differ by at most Lip(phi) sum_l K^{l-n} <= C. Apply this to y' = 0_{-n} = k_n/K^n and y = x_{-n}, x in [0,1):

    log||G_n(0)|| = log||M_n(0_{-n})|| <= sum_{l=1}^n phi(x_{-l}) + C.

For a.e. (x,omega) the right side is n(int phi + o(1)) by Birkhoff's theorem for S. So for a.e. omega ||G_n(0)|| <= K^{n/8} for n >= n(omega). Now

    G_n(x)G_n(0)^{-1} = G_{n-1}(x)G_{n-1}(0)^{-1} [ I + G_{n-1}(0) Delta_n(x) G_{n-1}(0)^{-1} ],   Delta_n(x) = A(x_{-n})A(0_{-n})^{-1} - I,

and |x_{-n} - 0_{-n}| = |x|/K^n, so ||Delta_n(x)|| <= C_R K^{-n} for |x| <= R. The second term in the bracket is O_R(K^{-n+n/4}) for n > n(omega), which is summable. QED

**4.2 The measure.** Let Fhat((x,omega),v) = (That(x,omega), A(x)v) on Xhat x P^1(R) and mhat^{(j)} = Fhat^j_*(Leb x P x theta). Its fibre measure over (x,omega) is G_j(x)_* theta. Its image on T x P^1(R) is m^{(j)} = F^j_*(Leb x theta), F(x,v) = (Tx, A(x)v). Along a subsequence n_k the averages (1/n) sum_{j<n} mhat^{(j)} converge to a measure mhat, with fibre measures mhat_{(x,omega)}, against all bounded functions Phi(x,omega,v) that are measurable in (x,omega) and continuous in v. (These averages lie in the unit ball of the dual of the separable space L^1(Xhat; C(P^1(R))).) mhat is Fhat-invariant. Let m be its image on T x P^1(R), with fibre measures m_x = int mhat_{(x,omega)} dP(omega); m is F-invariant.

**4.3 m is an s-state:** A(x)_* m_x = m_{Kx} for a.e. x.

*Proof.* For a probability m on T x P^1(R) over Lebesgue measure let

    J(m) = int D( A(x)_* m_x | (F_*m)_{Kx} ) dx,   D = relative entropy,   (F_*m)_y = (1/K) sum_{Kx=y} A(x)_* m_x.

J(m) = D(m' | m''), where m' = law of (x, A(x)v) under m, and m'' has the fibre measures (F_*m)_{Kx}. Both m' and m'' depend linearly and weak\*-continuously on m: for phi in C(T), psi in C(P^1),

    int phi(x) psi(w) dm'' = int phi(x) ( int psi d(F_*m)_{Kx} ) dx = int (P phi)(y) psi(w) d(F_*m)(y,w),   P phi(y) = (1/K) sum_{Kx=y} phi(x).

So J is convex and weak\*-lower semicontinuous. m^{(j)} has a continuous positive density phi_j(x,v) with respect to Leb x theta. Put I_j = int log phi_j dm^{(j)} >= 0, I_0 = 0. The density of A(x)_* m^{(j)}_x at A(x)v is phi_j(x,v) exp(2 sigma(x,v)), because g in SL_2(R) changes theta by the factor |gv|^{-2} at a unit vector v. Therefore

    J(m^{(j)}) = I_j + 2 int sigma dm^{(j)} - I_{j+1},

    sum_{j<n} J(m^{(j)}) = -I_n + 2 int int log( |M_n(x)v|/|v| ) dtheta(v) dx <= 2 int log||M_n(x)|| dx.

Divide by n and use convexity, lower semicontinuity and L(E) = 0: J(m) = 0. As F_*m = m, this is the claim. QED

**4.4 mhat_{(x,omega)} = m_x for a.e. (x,omega).**

*Proof.* By invariance mhat_{(x,omega)} = G_n(x)_* mhat_{S^n(x,omega)}, and shift^n(omega) is independent of (x,omega_1,...,omega_n). So the conditional expectation of mhat_{(x,omega)} given (x,omega_1,...,omega_n) is G_n(x)_* m_{x_{-n}}, which is m_x by 4.3. Let n -> infinity (martingale convergence). QED

**4.5 mhat is a u-state:** for a.e. omega there is a probability mu_omega on P^1(R) with mhat_{(x,omega)} = H^omega(x)_* mu_omega for a.e. x in [0,1).

*Proof.* Let g be bounded and measurable on Omega, phi bounded and measurable on [0,1) with int phi = 0, psi in C(P^1(R)), and Phi(x,omega,v) = g(omega) phi(x) psi(H^omega(x)^{-1}v). Then

    int Phi dmhat^{(j)} = int int g phi(x) int psi( H(x)^{-1} [G_j(x)G_j(0)^{-1}] G_j(0) v ) dtheta(v) dx dP.

By 4.1, H(x)^{-1}G_j(x)G_j(0)^{-1} -> I uniformly for x in [0,1], for a.e. omega; so the inner integral is int psi(G_j(0)v) dtheta(v) + o(1), uniformly in x. The main term does not depend on x and int phi = 0. So int Phi dmhat^{(j)} -> 0 and int Phi dmhat = 0. As g, phi, psi are arbitrary, (H^omega(x)^{-1})_* mhat_{(x,omega)} does not depend on x. QED [measurability: A6]

**4.6 The section.** By 4.4 and 4.5 there is an omega (fixed from now on) and a probability mu on P^1(R) with

    m_x = H(x)_* mu for a.e. x in [0,1),   H entire, H(x) in SL_2(C), H real on R.

*Case 1: mu does not consist of two atoms of mass 1/2.* If mu has an atom of mass >= 1/2, it has exactly one, and we call it zeta_0. Otherwise let zeta_0 in the upper half-plane be the conformal barycenter of mu (Douady-Earle, Acta Math. 157 (1986), 23-48; as quoted in Avila-Damanik-Zhang: for a probability without atoms of mass >= 1/2 it is a unique point, equivariant under SL_2(R)). In both cases the point b(x) attached to m_x in the same way satisfies b(x) = H(x).zeta_0 for a.e. x in [0,1), and b(Kx) = A(x).b(x) for a.e. x by 4.3. Put Z(x) = H(x).zeta_0, x in C, a meromorphic function. For j = 0,...,K-1 and a.e. x in (j/K,(j+1)/K) we have Kx - j in (0,1), so

    Z(Kx - j) = A(x).Z(x),      (4.1)

and by analyticity (4.1) holds on C for every j = 0,...,K-1. Comparing j = 0 and j = 1: Z has period 1. So Z_1 = Z_2 = Z contradicts Proposition 2.

*Case 2: mu = (delta_{zeta_1} + delta_{zeta_2})/2, zeta_1 != zeta_2.* Put Z_i(x) = H(x).zeta_i. These are meromorphic on C and Z_1(x) != Z_2(x) for every x in C. For a.e. x in (j/K,(j+1)/K) the pair {A(x).Z_1(x), A(x).Z_2(x)} equals {Z_1(Kx-j), Z_2(Kx-j)}. One of the two possible matchings holds on a set of positive measure, hence on C: there are permutations pi_j of {1,2} with

    A(x).Z_i(x) = Z_{pi_j(i)}(Kx - j) on C,   i = 1,2, j = 0,...,K-1.

Comparing j = 0 and j = 1: Z_i(y) = Z_{tau(i)}(y-1) with a permutation tau. As tau^2 = 1, Z_1 and Z_2 have period 2. If pi_0 = id, then Z_1(Kx) = A(x).Z_1(x), and (Z_1, Z_1) contradicts Proposition 2. If pi_0 is the transposition, (Z_1,Z_2) contradicts Proposition 2.

This proves part (1) of the Theorem.

## 5. L(E_n) -> 0 is impossible

**5.1 Reduction.** Suppose (2) fails for the compact set F. If |E - f(x)| >= 3 for all x, then |v_1| >= |v_2| implies that the first coordinate grows by a factor >= 2 in each step, so L >= log 2. So there are f_n in F and bounded E_n with L_{f_n}(E_n) -> 0; pass to a subsequence with f_n -> f_0 in F, E_n -> E_0. [A7] Write A_n, A for the matrices with (f_n,E_n), (f_0,E_0). A_n -> A uniformly on T. By part (1), L_0 := L_{f_0}(E_0) > 0 and L_n := L_{f_n}(E_n) > 0.

**5.2 s-states pass to the limit.** By Oseledets' theorem for the non-invertible system there is for a.e. x a line E^s_n(x) with (1/k) log|A_n(K^{k-1}x)...A_n(x)v| -> -L_n for v in E^s_n(x), and A_n(x)E^s_n(x) = E^s_n(Kx). Let m_n be the measure with fibre measures delta_{E^s_n(x)}. Then A_n(x)_*(m_n)_x = (m_n)_{Kx} and int sigma_n dm_n = -L_n. Let m be a weak\* limit of (m_n). The relation A(x)_* m_x = m_{Kx} a.e. is equivalent to

    int phi(x) psi(A(x)v) dm = int (P phi)(x) psi(v) dm   for all phi in C(T), psi in C(P^1(R)),

so it passes to the limit. Hence, for A = A_{E_0}: A(x)_* m_x = m_{Kx} a.e., and int sigma dm = -lim L_n = 0.

**5.3 The unstable direction depends on x only.** Let mhat_{(x,omega)} = m_x; this is an Fhat-invariant measure over Leb x P. Let E^u(x,omega), E^s(x) be the Oseledets lines for A; E^s depends on x only. For v not in E^s the distance of the images of v to E^u tends to 0, so by invariance mhat is carried by E^u and E^s: m_x = alpha delta_{E^u(x,omega)} + (1-alpha) delta_{E^s(x)}, with alpha constant by ergodicity. 0 = int sigma dm = (2 alpha - 1) L_0, so alpha = 1/2. As m_x and E^s(x) do not depend on omega, E^u(x,omega) = zeta(x) for a.e. (x,omega), with a measurable zeta: [0,1) -> P^1(R),

    zeta(Kx) = A(x)zeta(x),   (1/k) log|M_k(x)v(x)| -> L_0 a.e.,   v(x) a unit vector in zeta(x).      (5.1)

[A8: a shorter proof of the next lemma]

**Lemma 3.** *If zeta is measurable and satisfies (5.1) with L_0 > 0, then there is a meromorphic function Z on C with Z = zeta a.e. on [0,1), Z(x+1) = Z(x) and Z(Kx) = A(x).Z(x).*

By Proposition 2 (Z_1 = Z_2 = Z) this is impossible, which proves part (2) of the Theorem.

*Proof of Lemma 3.* Let 0 < eps <= L_0/2, 4 eps < (log K)/4, kappa = exp(-2(L_0 - eps)) < 1.

*The orbit.* For (x_0,omega) in Xhat let y_j = (x_0)_{-j}, y_0 = x_0, c_j = |A(y_j)v(y_j)| in [1/Lambda, Lambda], S_j = log c_1 + ... + log c_j. As int log|A(y)v(y)| dy = L_0, Birkhoff's theorem for S gives S_j/j -> L_0 for a.e. (x_0,omega). Let

    Q_j = max_{0<=i<=j} exp( -2(S_j - S_i) + 2(L_0 - eps)(j - i) ).

Then Q_j >= 1, Q_{j-1} c_j^{-2} <= kappa Q_j, and Q_j <= C e^{4 eps j} with C = C(x_0,omega) (insert |S_j - L_0 j| <= eps j + C'). Moreover S_j - S_i = log|M_{j-i}(y_j)v(y_j)|, so Q_j <= Q\*(y_j), where Q\*(y) = sup_{k>=0} exp( -2 log|M_k(y)v(y)| + 2(L_0-eps)k ) < infinity for a.e. y.

*The frames.* Let R_j in SO(2) have first column v(y_j). For x in C put B_j(x) = R_{j-1}^{-1} A(x_{-j}) R_j. Then R_0 B_1(x) ... B_n(x) = G_n(x) R_n, B_j(x_0) = [[+-c_j, b_j],[0, +-1/c_j]] with |b_j| <= Lambda, and ||B_j(x) - B_j(x_0)|| <= C_R K^{-j} if |x - x_0| <= R. In the coordinate w = (second)/(first), B_j(x) acts by

    w -> ( e_3 + (+-1/c_j + e_4) w ) / ( +-c_j + e_1 + (b_j + e_2) w ),   |e_i| <= C_R K^{-j}.

*The discs.* Let U_j = {|w| <= eta/Q_j}. If eta = eta(Lambda, kappa) is small [eta <= 1, A7] and j >= J(R), the denominator has modulus >= kappa^{1/4} c_j on U_j, and for w in U_j the image w' satisfies

    Q_{j-1}|w'| <= kappa^{-1/4} [ Q_{j-1} c_j^{-2} |w| + 2 Lambda C_R Q_{j-1} K^{-j} ] <= kappa^{-1/4} [ kappa eta + o(1) ] <= kappa^{1/2} eta,

because Q_{j-1}K^{-j} -> 0. So for |x - x_0| <= R and j >= J(R), B_j(x) maps U_j into kappa^{1/2} U_{j-1}; by the Schwarz-Pick lemma it contracts hyperbolic distances (of U_j and U_{j-1}) by the factor kappa^{1/2}. Hence for j >= J(R) the diameter of B_{j+1}(x)...B_n(x)U_n in U_j tends to 0 as n -> infinity, uniformly for |x - x_0| <= R, and

    w_j(x) = lim_n B_{j+1}(x) ... B_n(x).0

is holomorphic in |x - x_0| < R with values in U_j. Z(x) := R_0 B_1(x)...B_j(x).[1 : w_j(x)] (vector (1,w_j)) does not depend on j >= J(R), so Z is meromorphic on C.

*Z = zeta a.e. on [0,1).* Fix a real s. Let x = x_0 + s and consider those (x_0,omega) with x_0, x in (0,1). Then x_{-n} = y_n + s K^{-n} and y_n is uniformly distributed. So the angle between zeta(x_{-n}) and zeta(y_n) tends to 0 in probability (translations are continuous in measure), and the variables Q_n <= Q\*(y_n) are bounded in probability. So the probability that zeta(x_{-n}), in the frame R_n, has a coordinate w^{(n)} in U_n tends to the probability of {x_0, x in (0,1)}. Hence for a.e. such (x_0,omega) this happens for infinitely many n. By Fubini, for a.e. (x_0,omega) it holds for a.e. x in (0,1); also zeta(x) = G_n(x)zeta(x_{-n}) for all n. For such x and n > j >= J(1), zeta(x) = R_0B_1(x)...B_j(x).[1 : B_{j+1}(x)...B_n(x).w^{(n)}], and n -> infinity along the good n gives zeta(x) = Z(x).

*The equations.* For j = 0,...,K-1 and a.e. x in (j/K,(j+1)/K): Z(Kx-j) = zeta(Kx-j) = A(x).zeta(x) = A(x).Z(x). By analyticity this holds on C; j = 0, 1 give the period 1. QED

## 6. Checks made

1. *Numerics (one thread, no rigour).* K = 2, f = lambda cos 2 pi x, lambda = 0.1: L/lambda^2 = 0.058 (E = 0), 0.081 (E = 1), 0.118 (E = sqrt 2), 0.596 (E = 1.9); L = 0.058 at E = 2. The most dangerous case is f = g + g o T, where the second-order term of L vanishes near E = 0: for f = cos 2 pi x + cos 4 pi x the minimum near E = 0.12 is 0.0241 +- 0.0001; for f = (cos 2 pi x + cos 4 pi x)/2 the minimum near E = -0.23 is 0.00019 +- 0.000002, still positive. Programs: `/home/ubuntu/work/X2/p334/lyap.py`, `crit.c`. [copies: A9]
2. *Where f real is used:* only in the equality of the extreme exponents in Lemma 1, and there it is necessary (remark after Lemma 1). [WRONG as it stands. Replaced by A1.]
3. *Where "trigonometric polynomial" is used:* growth of A in the plane (Proposition 2) and Lemma 1. For a general entire f the proof gives: if inf L = 0 near E, then E - f(x) = Z(Kx) + 1/Z(x) with a meromorphic Z of period 1 (or the version with two functions). This is Bjerkloev's example read backwards.

## 7. Relation to the literature; shorter version

- 4.3-4.5 replace the invariance principle (Ledrappier, Lecture Notes in Math. 1186 (1986), 56-73; Avila-Viana, Invent. Math. 181 (2010); in the form of Avila-Damanik-Zhang, Proposition 4.5: if L = 0, every invariant measure is s- and u-invariant) [the number is 4.8: A4]. A reader who accepts it can skip 4.2-4.5.
- 5.2 is in M. Viana, J. Yang, "Continuity of Lyapunov exponents in the C^0 topology", Israel J. Math. 229 (2019), 461-485, arXiv:1612.09361, Corollary 3.4, Proposition 4.1 and Lemma 4.2 (numbers of arXiv v1). Their Theorem B: a C^{1+eps} cocycle over an expanding map without a continuous invariant section is a continuity point of the exponent. They also have an invariance principle without bunching (Theorem 6.1), which gives a C^1 version of Lemma 3. In their Example 2.3 (A_0 R_x) they exclude sections by a degree argument; for Schroedinger cocycles the degree is 0 and gives nothing. This is the place where Lemma 1 is needed.
- New here, as far as the search shows: the entire extension of the section, its rationality, and Lemma 1, that is, the exclusion of sections for a given trigonometric polynomial at every energy.
- Search (22 Dec 2026): works citing the source and Avila-Damanik-Zhang; arXiv full-text list for "doubling map", "expanding", "uniform positivity"; web searches. Recent papers read for this question: N. Chiem, arXiv:2606.10033 (anti-Hoelder potentials, large coupling); L. Li, W. Wang, S. Zhang, arXiv:2608.22626 (divergence-type operators near E = 0); Y. Peng, C. Wang, D. Piao, arXiv:2604.02839 and Y. Peng, D. Piao, J. Math. Phys. 67 (2026), 103501 (monotone potentials, title and abstract only); F. Metzger, thesis, Paris 6, 2017 (large trigonometric polynomials by Herman's method). All of them treat positivity at every energy for a given f as known only for large or small coupling or for monotone f.

## 8. Not covered

- Model (1.2) of the source (hyperbolic toral automorphisms). The argument gives a rational section in two variables, but the replacement for Lemma 1 is missing. [WITHDRAWN. Replaced by A2.]
- No explicit lower bound. The project's computer-assisted theorem (cosine, |lambda| >= 0.1125) keeps its value because of its constants.
- Anderson localization and Hoelder continuity of the density of states for all couplings. The source says that localization follows from positivity "using the arguments from [B-S]"; this was not checked and is not claimed.

## 9. Points an auditor should attack first

1. Lemma 1 (ii), (iii), (v): the cases of the orders, N_1 = K P_2, the degree inequality, the descent.
2. 4.3: the formula for J(m^{(j)}), its convexity and lower semicontinuity.
3. 4.5: admissibility of the test functions, and 4.1 for a.e. omega (the point 0 is not random).
4. Proposition 2: Jensen's formula with the base point 0, the count by periodicity.
5. Lemma 3: the choice of the discs, and Z = zeta a.e. (infinitely many good n).
6. 5.2-5.3: the limit of s-states and alpha = 1/2.

## 10. Note of 22 December 2026, after the audit and the blind reconstruction

Written by worker X2 (AI-generated). The audit found no error in the proof. SHA-256 of the audited text without this note and without the marks: d37a0d70b97cbf85de2d68d5df63d6838cb7368d3cb2ec4fd07e61b78336083b.

**[A1] Section 6, item 2: replaced.** That f is real is used at three places: (a) in the equality of the two extreme exponents in Lemma 1, where it is necessary (remark after Lemma 1); (b) in all of Section 4, which needs matrices in SL_2(R): the action on P^1(R), the rotation-invariant measure theta, the entropy formula in 4.3, the barycenter in the upper half-plane in 4.6; (c) in 5.2 and 5.3 (measures on P^1(R)).

**[A2] Section 8, first item: replaced.** Model (1.2) of the source (hyperbolic toral automorphisms): the statement of the theorem is false there, already for trigonometric polynomials. TORAL_EXAMPLE.md gives an explicit trigonometric polynomial with a zero of the exponent for every hyperbolic A in SL_2(Z). So Lemma 1 has no analogue in two variables. The remark that the argument "gives a rational section in two variables" was not proved and is withdrawn.

**[A3] Section 1, "What was known": additions.**
- V. Chulaevsky, T. Spencer, Comm. Math. Phys. 168 (1995), 455-466, Theorems 1-3: asymptotic formula for L as lambda -> 0, for |lambda|^{1/2} < |E| < 2 - |lambda|^{1/2}, in both models of the source.
- C. Sadel, H. Schulz-Baldes, Adv. Theor. Math. Phys. 12 (2008), 1377-1399, Theorem 1: formulas also near E = 0 and E = +-2, if the spectral density of the process f(T^j x) is positive at 0 and pi. They say that under adequate hypotheses this gives positivity on the whole spectrum for small lambda; a part of the argument is only indicated.
- For the cosine the spectral density is constant (1/2). So for the cosine and small lambda positivity at every energy was essentially known. Where the spectral density vanishes (for example at E = 0 for cos 2 pi x + cos 4 pi x, K = 2) these results give nothing.

**[A4] Section 7, first item.** The statement "if L = 0, every invariant measure is s- and u-invariant" is Proposition 4.8 of the printed version of Avila-Damanik-Zhang (4.7 in arXiv v1). Proposition 4.5 (4.4 in arXiv v1) is Ledrappier's theorem for sigma-algebras.

**[A5] Theorem, part (2).** The lower bound cannot be uniform in the degree of f. The Fourier partial sums of Bjerkloev's function f = exp(phi(Kx)) + exp(-phi(x)), phi(x) = cos 2 pi x, are bounded in every C^r norm and stay away from the constants, but they converge uniformly to f and L is upper semicontinuous, so their exponents at E = 0 tend to L_f(0) = 0. If "compact" is meant in the maximum norm, the bound on the degree is not needed (AUDIT.md, 9.3; Remark 12 of the paper).

**[A6] Section 4.5.** H^omega(x) is jointly measurable in (x,omega), because it is a limit of functions that are continuous in x and depend on finitely many omega_i. So Phi is an admissible test function.

**[A7] Section 5.** In 5.1 the degree of f_0 may be smaller than the degrees of the f_n. This does no harm: only "f_0 is not constant" is used. In the proof of Lemma 3 take eta <= 1.

**[A8] Lemma 3.** The blind reconstruction (BLIND.md, A4 and A9, Step 3) has a much shorter proof. Let A(x)v(x) = chi(x)v(Kx) and chi_n = chi(y_1)...chi(y_n). Then the entire vector functions chi_n^{-1} G_n(x) v(y_n) converge locally uniformly on C, because ||G_n(x)|| <= C e^{n(L_0+eps)} also for complex x in a bounded set, |chi_n| >= e^{n(L_0-eps)}/C, and A(x_{-n-1}) - A(y_{n+1}) = O(K^{-n}). The limit lies in the unstable line for a.e. real x, by its behaviour under the inverse cocycle. No frames and no contracting discs are needed. The final version of the paper uses this proof (Lemmas 6 and 11 there). The proof above is correct as well (AUDIT.md, steps 23-26).

**[A9] Section 6, item 1.** Copies of the programs are in this folder: scripts/lyap.py and scripts/crit.c.
