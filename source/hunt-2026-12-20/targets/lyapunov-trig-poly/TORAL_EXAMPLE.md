# P334, addition: model (1.2) of the source (toral automorphisms) is different

Coordinator's note, 22 December 2026, second version (08:49 UTC; the first version treated only even trace). AI-generated, not audited yet. It complements CONSTRUCTOR.md, which treats model (1.1), x -> Kx.

## Statement

Model (1.2) of Bourgain and Bourgain-Chang: H_x = Delta + V_x, V_x(j) = lambda f(A^j x), x in T^2 = R^2/Z^2, A in SL_2(Z) hyperbolic. L(E) is the Lyapunov exponent. U_m is the
Chebyshev polynomial, U_m(cos s) = sin((m+1)s)/sin s, for every integer m (so U_{-1} = 0, U_{-m-2} = -U_m).

**Theorem.** Let A in SL_2(Z) be hyperbolic with trace t (so |t| >= 3), let w in Z^2 be nonzero (row vector), and put theta_n = 2 pi w A^n x for n in Z. Let

    a(x) = U_{t-2}( cos((theta_0+theta_1)/2) ) U_t( cos((theta_0-theta_1)/2) ) - 1.

(i) a is a non-constant real trigonometric polynomial on T^2.
(ii) For every x in T^2 the sequence u_n = cos theta_n - cos theta_{n+1} satisfies

    u_{n+1} + u_{n-1} = a(A^n x) u_n,        n in Z.                                                                 (1)

(iii) For the potential V_x(n) = -a(A^n x), and also for V_x(n) = a(A^n x), the Lyapunov exponent at the energy E = 0 is L(0) = 0.

So for EVERY hyperbolic A in SL_2(Z) there is a non-constant real trigonometric polynomial f with L(E) = 0 at some energy: in model (1.2) positivity at every
energy fails at intermediate coupling, already for trigonometric polynomials.

**Example (Arnold's cat map).** A = [[2,1],[1,1]], w = (1,0): a = 2f - 1 with

    f(x) = cos 2 pi x_1 + cos 2 pi x_2 + cos 2 pi (2x_1 + x_2) + cos 2 pi (3x_1 + 2x_2).

So for the potential V_x(n) = 2 f(A^n x) the Lyapunov exponent vanishes at E = 1.

**A simpler example for even trace.** If t is even, u_n = sin theta_n works as well, with
a(x) = 2 U_{t/2-1}(cos theta_0) cos(theta_1 - (t/2) theta_0). For A = [[2,1],[3,2]], w = (1,0): a = 4 cos(2 pi x_1) cos(2 pi x_2), so L(0) = 0 for
V_x(n) = 4 cos(2 pi x_1) cos(2 pi x_2) evaluated at A^n x.

For comparison: for |lambda| large (depending on f) Herman's method gives positivity; for model (1.1) positivity holds for every non-constant trigonometric
polynomial, every coupling and every energy (CONSTRUCTOR.md); Theorem 2 of the source needs A sufficiently expanding depending on f, and here the degree of f grows with A.

## Proof

*Recurrence.* By Cayley-Hamilton A^{n+1} + A^{n-1} = t A^n, so theta_{n+1} + theta_{n-1} = t theta_n (lift x to R^2). It is enough to prove (1) for n = 0, for all x.

*(ii).* theta_2 = t theta_1 - theta_0 and theta_{-1} = t theta_0 - theta_1. Hence

    theta_2 + theta_{-1} = (t-1)(theta_0 + theta_1),      theta_2 - theta_{-1} = (t+1)(theta_1 - theta_0).

Put s = (theta_0+theta_1)/2 and d = (theta_1-theta_0)/2. From cos p - cos q = 2 sin((q+p)/2) sin((q-p)/2):

    cos theta_{-1} - cos theta_2 = 2 sin((t-1)s) sin((t+1)d),        cos theta_0 - cos theta_1 = 2 sin(s) sin(d).

So cos theta_{-1} - cos theta_2 = U_{t-2}(cos s) U_t(cos d) u_0, and

    u_1 + u_{-1} = (cos theta_1 - cos theta_2) + (cos theta_{-1} - cos theta_0) = (cos theta_{-1} - cos theta_2) - (cos theta_0 - cos theta_1) = ( U_{t-2}(cos s) U_t(cos d) - 1 ) u_0.

As cos d is even in d, this is (1). (The identities are identities between polynomials in exponentials, so division by sin s sin d is no problem.)

*(i).* U_{t-2}(cos s) is a combination of the exponentials e^{ijs} with j = t mod 2, and U_t(cos d) of e^{ikd} with k = t mod 2. js + kd = ((j-k)/2) theta_0 + ((j+k)/2) theta_1 has
integer coefficients because j = k mod 2. So a is a trigonometric polynomial in theta_0 = 2 pi w x and theta_1 = 2 pi w A x, hence on T^2; it is real. The integer vectors w and wA are
linearly independent, because the eigenvalues of A are irrational. So s and d are independent real variables. The polynomials U_{t-2} and U_t have degrees |t-1|-1 >= 1 and
|t+1|-1 >= 1, so the product is not constant.

*(iii).* Let M_n(x) be the transfer matrices of (1): M_n(x)(u_0, u_{-1})^T = (u_n, u_{n-1})^T, and let W(x) = (u_0, u_{-1}) = (cos theta_0 - cos theta_1, cos theta_{-1} - cos theta_0). Then
M_n(x) W(x) = W(A^n x). The function cos theta_0 - cos theta_1 is a nonzero trigonometric polynomial, so W(x) is not 0 for almost every x; and |W| <= 2 sqrt 2. Suppose that the Lyapunov exponent L of
this cocycle is positive. By Oseledets' theorem, for almost every x every vector v is either in the stable line, and then |M_n(x)v| -> 0 for n -> +infinity, or |M_n(x)v| -> infinity.
Since W(A^n x) stays bounded, W(A^n x) -> 0 for almost every x. But by Poincare's recurrence theorem, applied to the sets {|W| > 1/k}, for almost every x there are k and infinitely many n
with |W(A^n x)| > 1/k. Contradiction. So L = 0. Finally, if u solves (1), then (-1)^n u_n solves the equation with -a in place of a, and conjugation by diag(1,-1) shows that both cocycles have the same exponent. QED

## Remark (where the solutions come from)

Q(v) = det(v, vA) is the quadratic form that is invariant under A. For two integer vectors mu, nu with mu != +-nu and Q(mu) = Q(nu), the function g(x) = cos(2 pi mu x) - cos(2 pi nu x) divides g(Ax) + g(A^{-1}x)
if (mu+nu)A - t mu is an integer multiple of mu - nu and (mu-nu)A - t mu is an integer multiple of mu + nu (up to integrality this is the condition Q(mu) = Q(nu)). The theorem is the case nu = mu A.

## Checks by computer (no part of the proof)

- scripts/toral_example_all.py: identity (1) in exact arithmetic with Laurent polynomials for 208 hyperbolic matrices with entries up to 6 (traces +-3, ..., +-8) and random w.
- Lyapunov exponent for the cat map and V = lambda f, 4*10^5 steps, orbits modulo the prime 2^127 - 1: lambda = 2: L = 0.00006 at E = 1; 0.097 at E = 0.98; 0.139 at E = 1.02; 0.459 at E = 0; 0.698 at E = 2.
  At E = 1: 0.098 for lambda = 1.9, 0.122 for lambda = 2.1, 0.128 for lambda = 1, 0.530 for lambda = 3.
- scripts/toral_example_identity.py, toral_example_numerics.py: the same for the example with even trace (V = 4 cos cos: L = 0.00003 at E = 0, 0.065 at E = 0.02, 0.455 at E = 1).

## To check

1. The proof, also for negative trace.
2. Literature (checked by worker X2, 22 December 2026): A. Avila, D. Damanik, Z. Zhang, Invent. Math. 231 (2023), Theorem 7.1, prove that for a
   non-constant Hoelder function over such a base the set of energies with zero exponent is discrete. Their example of a non-empty set is the random
   dimer model (last example of their Section 7, after Corollary 7.8). They do not say whether the set can be non-empty for a trigonometric polynomial
   over a toral automorphism. K. Bjerkloev's examples are for x -> Kx with real-analytic functions.
   A second family of examples (odd trace) is in TORAL_REMARK_ODD_TRACE.md; nothing here depends on it.
3. Consistency with Chulaevsky-Spencer (small coupling, which energies are excluded) and with Theorem 2 of the source.
