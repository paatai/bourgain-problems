# P334, remark: a second family of examples for odd trace

Worker X2, 22 December 2026 (found before the second version of TORAL_EXAMPLE.md). AI-generated, not audited. It is meant as a remark in the paper; the theorem for all hyperbolic matrices is the one in TORAL_EXAMPLE.md, and nothing there depends on this file.

[Added on 22 December 2026, after the audit: AUDIT.md, Section 8, verdict VALID, no correction. See the note at the end of this file. The text below is the audited one.]

## Statement

A in SL_2(Z) is hyperbolic with ODD trace t, so |t| >= 3; D = t^2 - 4 (odd). w in Z^2 is a nonzero row vector. For x in R^2 and n in Z put

    p_n = w A^n x,      q_n = p_{n+1} - p_{n-1} = w (A - A^{-1}) A^n x.

U_m is the Chebyshev polynomial, U_m(cos s) = sin((m+1)s)/sin s, for every integer m (U_{-1} = 0, U_{-m-2} = -U_m).

**Proposition.** Let

    a(x) = U_{(D+t)/2 - 1}(cos pi p_0) U_{(t+1)/2 - 1}(cos pi q_0) - U_{(D-t)/2 - 1}(cos pi p_0) U_{(t-1)/2 - 1}(cos pi q_0).

(i) a is a non-constant real trigonometric polynomial on T^2 = R^2/Z^2.
(ii) u_n = sin(pi p_n) sin(pi q_n) satisfies u_{n+1} + u_{n-1} = a(A^n x) u_n for all x and all n in Z.
(iii) The Schroedinger operators with the potentials V_x(n) = -a(A^n x) and V_x(n) = a(A^n x) have L(0) = 0.

**Example (Arnold's cat map).** A = [[2,1],[1,1]], w = (1,0): t = 3, D = 5, p_0 = x_1, q_0 = x_1 + 2 x_2 and

    a = U_3(cos pi x_1) U_1(cos pi(x_1 + 2x_2)) - 1 = 4 cos(2 pi x_1) [ cos(2 pi x_2) + cos(2 pi (x_1 + x_2)) ] - 1.

So V_x(n) = 4 cos(2 pi x_1)[cos(2 pi x_2) + cos(2 pi (x_1+x_2))], evaluated at A^n x, has L(1) = 0.

## Proof

All divisions below are divisions of trigonometric functions by sin(pi p_0) sin(pi q_0), which is not identically 0; the resulting identities between trigonometric polynomials hold everywhere.

*The recurrences.* By Cayley-Hamilton A + A^{-1} = t, so p_{n+1} + p_{n-1} = t p_n and q_{n+1} + q_{n-1} = t q_n. With p = p_0, q = q_0:

    p_1 = (t p + q)/2,      p_{-1} = (t p - q)/2.

Next q_1 = p_2 - p_0 = t p_1 - 2 p_0 = (t(tp+q))/2 - 2p and q_{-1} = p_0 - p_{-2} = 2 p_0 - t p_{-1} = 2p - (t(tp-q))/2, that is

    q_1 = (D p + t q)/2,      q_{-1} = (-D p + t q)/2.

*(ii).* It is enough to take n = 0 (replace x by A^n x). By 2 sin X sin Y = cos(X-Y) - cos(X+Y),

    2 sin(pi p_1) sin(pi q_1)       = cos( (pi/2)[(D-t) p + (t-1) q] ) - cos( (pi/2)[(D+t) p + (t+1) q] ),
    2 sin(pi p_{-1}) sin(pi q_{-1}) = cos( (pi/2)[(D+t) p - (t+1) q] ) - cos( (pi/2)[(D-t) p - (t-1) q] ).

(First line: q_1 - p_1 = ((D-t)p + (t-1)q)/2 and q_1 + p_1 = ((D+t)p + (t+1)q)/2. Second line: p_{-1} - q_{-1} = ((D+t)p - (t+1)q)/2 and
-(p_{-1} + q_{-1}) = ((D-t)p - (t-1)q)/2.) Add, and use cos(X-Y) - cos(X+Y) = 2 sin X sin Y twice:

    u_1 + u_{-1} = sin( pi (D+t)/2 p ) sin( pi (t+1)/2 q ) - sin( pi (D-t)/2 p ) sin( pi (t-1)/2 q ).

As t and D are odd, (D+t)/2, (D-t)/2, (t+1)/2 and (t-1)/2 are integers. So the right side is a(x) sin(pi p) sin(pi q) = a(x) u_0.

*(i).* A - A^{-1} = 2A - t, so q_0 = w(2A - t)x with w(2A - t) = w modulo 2 (t is odd). So p_0 + q_0 and p_0 - q_0 are of the form mu x with mu in 2Z^2, and
u_0 = (cos pi(p_0-q_0) - cos pi(p_0+q_0))/2 is a trigonometric polynomial on T^2. The function U_{m-1}(cos pi p) U_{k-1}(cos pi q) is a combination of exponentials
exp(pi i (i p + j q)) with i = m-1, j = k-1 modulo 2. For (m,k) = ((D+t)/2, (t+1)/2) we have m + k = (t^2+2t-3)/2 = (t-1)(t+3)/2, and for (m,k) = ((D-t)/2, (t-1)/2) we have
m + k = (t^2-5)/2. Both are even, because (t-1)(t+3) is a product of two even numbers that differ by 4, hence divisible by 4, and t^2 = 1 modulo 8. So i + j is even in all exponentials,
i p + j q = ((i+j)/2)(p+q) + ((i-j)/2)(p-q) is of the form mu x with mu in 2Z^2, and a is a trigonometric polynomial on T^2. It is real.

a is not constant: w and w(2A-t) are linearly independent, because A has no rational eigenvector, so p and q are independent variables. The degrees in cos(pi p) of the two products are
|D+t|/2 - 1 and |D-t|/2 - 1. They are different because D t is not 0, the larger one is (D+|t|)/2 - 1 >= 3, and the corresponding factor in cos(pi q) is U_{(t+1)/2 - 1} for t > 0 and
U_{(t-1)/2 - 1} for t < 0, which is not zero ((t+1)/2 >= 2, respectively (t-1)/2 <= -2).

*(iii).* Word for word as in TORAL_EXAMPLE.md: W(x) = (u_0(x), u_{-1}(x)) is bounded, it is not 0 for almost every x, and M_n(x)W(x) = W(A^n x). If L were positive, Oseledets' theorem would
give |W(A^n x)| -> 0 or -> infinity for almost every x, which contradicts Poincare recurrence for the sets {|W| > 1/k} and boundedness. The sign of the potential is changed by u_n -> (-1)^n u_n. QED

## Relation to TORAL_EXAMPLE.md

There u_0 = cos theta_0 - cos theta_1 = 2 sin(pi w'(A+1)x) sin(pi w'(A-1)x) with theta_n = 2 pi w' A^n x. Since

    (A-1)(2A-t) = (t-2)(A+1),      (A+1)(2A-t) = (t+2)(A-1),

the function u_0 = sin(pi w x) sin(pi w(2A-t)x) is, with w = w'(A-1), equal to sin(pi w'(A-1)x) sin((t-2) pi w'(A+1)x), and with w = w'(A+1) equal to
sin(pi w'(A+1)x) sin((t+2) pi w'(A-1)x).
- For t = 3 (first formula, det(A-1) = 2-t = -1) and for t = -3 (second formula, det(A+1) = 2+t = -1) w' is again an integer vector, so this is the example of TORAL_EXAMPLE.md with another w.
  In particular the two cat map potentials are conjugate by the automorphism A - 1 = [[1,1],[1,0]], which commutes with A.
- For odd |t| >= 5 the examples are different.

## Check by computer (no part of the proof)

toral_remark_odd_trace.py (exact arithmetic with Laurent polynomials): 700 pairs (A,w), entries of A up to 6 in three places, traces +-3, +-5, ..., +-13. In all cases (ii) holds exactly,
a and u_0 have period 1, a is not constant and a(0) = t^2 - 2.

## Note of 22 December 2026, after the audit and the blind reconstruction

Written by worker X2 (AI-generated). SHA-256 of the audited text without this note: 635d6d8f7a88909ee7f034709374698da9635d247ed4c44bd80a832b90b55ada.

- *Audit (AUDIT.md, Section 8): VALID, nothing to correct.* The auditor's own exact check confirms the proposition for 417 pairs (A,w), 25 odd traces from -29 to 39, 202 pairs with negative trace.
- *Blind reconstruction (BLIND.md): this family was not part of it.* The blind worker proved that there is an example for every odd trace, but with the formula of TORAL_EXAMPLE.md. So the family above passed the audit only.
- *Addition from the audit to the last item of "Relation to TORAL_EXAMPLE.md".* For odd |t| >= 5 the examples are different even up to automorphisms and translations of T^2: the number of frequencies of a is t^2 in TORAL_EXAMPLE.md and |t|(t^2-3)/2 here (25 and 55 for |t| = 5).
- In the paper papers/p334-lyapunov-exponent-trigonometric-polynomials.tex this is Remark 15(2).
