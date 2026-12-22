# P334, addition: model (1.2) of the source (toral automorphisms) is different

Coordinator's note, 22 December 2026, 08:50 UTC. AI-generated, not audited yet. It complements CONSTRUCTOR.md, which treats model (1.1), x -> Kx.

## Statement

Model (1.2) of Bourgain and Bourgain-Chang: V_x(j) = lambda f(A^j x), x in T^2, A in SL_2(Z) hyperbolic.

**Proposition.** Let A in SL_2(Z) be hyperbolic with even trace t (so |t| >= 4). For x in T^2 put p(x) = first coordinate of x, theta_0 = 2 pi p(x),
theta_1 = 2 pi p(Ax), and

    a(x) = 2 U_{t/2-1}(cos theta_0) cos( theta_1 - (t/2) theta_0 ),        U_m(cos s) = sin((m+1)s)/sin s   (U_{-m-2} = -U_m).

Then a is a non-constant real trigonometric polynomial on T^2, and for every x in T^2 the sequence u_n = sin(2 pi p(A^n x)) satisfies

    u_{n+1} + u_{n-1} = a(A^n x) u_n,        n in Z.                                                                 (1)

Hence for the Schroedinger operators H_x = Delta + V_x, V_x(n) = -a(A^n x), and also for V_x(n) = +a(A^n x), the Lyapunov exponent at the
energy E = 0 is L(0) = 0.

**Example.** A = [[2,1],[3,2]], trace 4: a(x) = 4 cos(2 pi x_1) cos(2 pi x_2). So for f(x) = cos(2 pi x_1) cos(2 pi x_2) and lambda = 4 (or -4) the
Lyapunov exponent vanishes at E = 0.

So for model (1.2) positivity at every energy at intermediate coupling is false, already for trigonometric polynomials. (For |lambda| large Herman's
method gives positivity; for model (1.1) positivity holds for every non-constant trigonometric polynomial and every coupling, see CONSTRUCTOR.md.)

## Proof

*Identity (1).* By Cayley-Hamilton A^{n+1} + A^{n-1} = t A^n. So the numbers p_n = p(A^n x) (lift x to R^2) satisfy p_{n+1} + p_{n-1} = t p_n. Put
theta_n = 2 pi p_n. Then (theta_{n+1} + theta_{n-1})/2 = (t/2) theta_n and (theta_{n+1} - theta_{n-1})/2 = theta_{n+1} - (t/2) theta_n, so

    sin theta_{n+1} + sin theta_{n-1} = 2 sin( (t/2) theta_n ) cos( theta_{n+1} - (t/2) theta_n ) = 2 U_{t/2-1}(cos theta_n) sin(theta_n) cos( theta_{n+1} - (t/2) theta_n ),

which is (1). As t/2 is an integer, a is a function on T^2: it is a polynomial in cos(2 pi x_1) times the cosine of 2 pi times an integer linear form
in x. It is not constant: p(Ax) - (t/2) p(x) = (a_11 - t/2) x_1 + a_12 x_2 with a_12 != 0 (A is hyperbolic, so it is not triangular), so the average over
x_2 is 0 and a is not 0.

*L(0) = 0.* Let M_n(x) be the transfer matrices for a: M_n(x) (u_0, u_{-1})^T = (u_n, u_{n-1})^T. The vector w(x) = (u_0, u_{-1}) = (sin 2 pi p(x), sin 2 pi p(A^{-1}x)) is
not 0 for almost every x, and |w(A^n x)| <= sqrt 2 for all n. If L(0) > 0, then by Oseledets' theorem for almost every x a vector whose orbit stays bounded for n -> +infinity
lies in the stable line, so w(A^n x) -> 0. By Poincare's recurrence theorem |w(A^n x)| comes back close to |w(x)| != 0 for infinitely many n, for almost every x. Contradiction.
The sign: if u solves (1), then (-1)^n u_n solves the equation with -a. QED

## Numerical check (no part of the proof)

A = [[2,1],[3,2]], V = lambda cos(2 pi x_1) cos(2 pi x_2), orbits modulo the prime 2^127 - 1, 4*10^5 steps: at lambda = 4 the exponent is 0.00003 at E = 0, 0.065 at E = 0.02,
0.144 at E = 0.1, 0.455 at E = 1; at E = 0 it is 0.059 for lambda = 3, 0.032 for lambda = 3.9, 0.053 for lambda = 4.1, 0.27 for lambda = 5.

## To check

1. The proof (two lines, but every sign counts), also for negative even trace.
2. Whether this example, or another trigonometric polynomial over a hyperbolic toral automorphism with a vanishing exponent, is in the literature
   (Bjerkloev's papers, Avila-Damanik-Zhang, works on the cat map).
3. Whether the statement in the source about small coupling (Chulaevsky-Spencer) leaves out special energies such as E = 0.
