# P291 — uniform resolvent bounds on {|Im zeta| >= delta}: negative answer on T^3 and on T^n for every even n >= 4

Status of this file (AI-generated, not refereed): audited by an AI referee, VALID WITH MINOR FIXES (`AUDIT.md`; text only, no change in the theorems or
in their proofs). There will be no blind reconstruction for this problem (decision of the coordinator, 22 Dec 2026, 10:31 UTC). The fixes are marked
[C1]-[C6] in the text and listed in the last section. (Constructor: scout-analysis, 22 Dec 2026.)

Verdict proposed: PARTIAL-CLAIM. The question is answered (negatively) for the square tori T^n with n = 3 and all even
n >= 4, and for all rational tori of these dimensions; by Baire's theorem also for a dense G_delta set of flat tori of these dimensions [C4].
Odd n >= 5 (all tori) and almost every irrational torus stay open. For n = 3 and n = 4 the result was known in substance [C1].

## 1. The question from the source

Bourgain, Shao, Sogge, Yao, "On L^p-resolvent estimates and the density of eigenvalues for compact Riemannian manifolds",
arXiv:1204.3927 (read: TeX source, Introduction, (1.1)-(1.5) and the text after Theorem 1.2). For a compact manifold (M,g) of
dimension n >= 3 they consider

    (1.1)   ||u||_{L^{2n/(n-2)}(M)} <= C_R ||(Delta_g + zeta) u||_{L^{2n/(n+2)}(M)},   zeta in R_g,

and write: "In addition to proving the aforementioned results Dos Santos Ferreira, Kenig and Salo in [Kenig] also asked whether
(1.1) can hold for larger regions than the one in (1.4), and in particular if R is the region

    (1.5)   R_opt = { zeta in C : |Im zeta| >= delta } ∪ R^-_delta."

(Here R^-_delta = {|zeta| >= delta, Re zeta <= delta}, and delta > 0 is given.) After Theorem 1.2 they say that a positive answer
for a given (M,g) would need N(lambda + 1/lambda) - N(lambda - 1/lambda) = O(lambda^{n-2}), "which appears to be an almost
impossibly strong condition".

The original: Dos Santos Ferreira, Kenig, Salo, arXiv:1112.3216 (read: TeX source, the remark after the main theorem of the
Introduction; they write Delta_g - z, so z = -zeta): "The question of whether the estimates hold for a larger set of values of the
spectral parameter z, for instance \tilde\Xi_delta = {z in C \ R_- : |Im z| >= delta when Re z < 0 and |z| > delta when
Re z >= 0} remains open."

BSSY answer the question negatively for Zoll manifolds (their Theorem 1.1). The flat torus T^n = R^n/Z^n is their second main
example (their Theorem 1.4 gives a positive region that stops far from R_opt) [C5].

*Equivalent form [C5].* For the square torus and for every rational torus, the bound (1.1) on R_opt is equivalent to sup_k ||P_k||_{L^2 -> L^{2n/(n-2)}} < infinity (notation of
Section 2). "Bound implies sup < infinity" is Lemma 1 below. The converse follows from BSSY, Theorem 1.3, with eps(lambda) = c/lambda, because a window of width c/lambda for
sqrt(-Delta) contains a bounded number of the values k (details: `targets/short-deductions/AUDIT.md`, D1.4 (b), (c)). The converse is not used in this file.

## 2. The answer

Notation. e(t) = e^{2 pi i t}; T^n = R^n/Z^n with Lebesgue measure of total mass 1; |m|^2 = m_1^2 + ... + m_n^2; Delta = sum of
the d^2/dx_j^2, so Delta e(m.x) = -4 pi^2 |m|^2 e(m.x). Throughout

    n >= 3,   p = 2n/(n-2),   p' = 2n/(n+2)    (dual exponents, 1 < p' < 2 < p).

For an integer k >= 0 let E_k = span{ e(m.x) : m in Z^n, |m|^2 = k } (the eigenspace of -Delta for 4 pi^2 k, possibly {0}),
r(k) = dim E_k, and let P_k be the orthogonal projection of L^2(T^n) onto E_k. For zeta in C \ R let A(zeta) in (0, infinity] be
the best constant in ||u||_p <= A ||(Delta + zeta)u||_{p'}, u in C^infinity(T^n).

**Theorem 1.** Let n = 3 or let n >= 4 be even. Then

  (i) sup_{k >= 1} ||P_k||_{L^2(T^n) -> L^{2n/(n-2)}(T^n)} = infinity;

  (ii) for every delta > 0, sup_{k >= 1} A(4 pi^2 k + i delta) = infinity.

In particular (1.1) fails on T^n for the region R_opt, for every delta > 0 (it already fails on the half-line
{ s + i delta : s > 0 }).

**Theorem 2.** Let n = 3 or let n >= 4 be even. The same is true for every rational flat torus R^n/Gamma, that is, when in some basis
of the dual lattice Gamma* the quadratic form |xi|^2 is a constant times a form with integer coefficients. For example, it is true for
R^n/(a_1 Z x ... x a_n Z) if all the ratios a_i^2/a_j^2 are rational.

Sections 3-5 prove Theorem 1. Section 6 proves Theorem 2 (same proof, the changes are listed). Section 7 has two remarks that are not
needed.

## 3. Three lemmas

**Lemma 1 (from the resolvent to P_k).** Let k >= 0, delta > 0. Then ||P_k||_{L^2 -> L^p}^2 <= delta * A(4 pi^2 k + i delta).

*Proof.* Let zeta = 4 pi^2 k + i delta and A = A(zeta). We may assume A < infinity. Let f be a trigonometric polynomial with Fourier
coefficients c_m. Then u = sum_m c_m (zeta - 4 pi^2 |m|^2)^{-1} e(m.x) is a trigonometric polynomial with (Delta + zeta)u = f. By Hölder,

    |<u,f>| <= ||u||_p ||f||_{p'} <= A ||f||_{p'}^2 ,     <u,f> = sum_m |c_m|^2 / ( 4 pi^2 (k - |m|^2) + i delta ).

For real a, Im 1/(a + i delta) = -delta/(a^2 + delta^2). So all terms of Im<u,f> have the same sign, and keeping only |m|^2 = k,

    |<u,f>| >= |Im <u,f>| >= sum_{|m|^2 = k} |c_m|^2 / delta = ||P_k f||_2^2 / delta .

Hence ||P_k f||_2 <= (delta A)^{1/2} ||f||_{p'} for all trigonometric polynomials f. If g is in L^2, then
|<P_k g, f>| = |<g, P_k f>| <= (delta A)^{1/2} ||g||_2 ||f||_{p'}, and trigonometric polynomials are dense in L^{p'}, so
||P_k g||_p <= (delta A)^{1/2} ||g||_2. ∎

So (ii) follows from (i). From now on put

    B := sup_{k >= 1} ||P_k||_{L^2 -> L^p}    and assume, for a contradiction, that B < infinity.

**Lemma 2 (averaging).** Let v_1, v_2, ... >= 0 with only finitely many v_k different from 0, and
K(x) = sum_{k >= 1} v_k sum_{|m|^2 = k} e(m.x). Then ||K||_p <= B (sum_k v_k)^{1/2} K(0)^{1/2}.

*Proof.* Let K_k(x) = sum_{|m|^2 = k} e(m.x). Then K_k = P_k K_k, so ||K_k||_p <= B ||K_k||_2 = B r(k)^{1/2}. By the triangle
inequality and Cauchy-Schwarz,

    ||K||_p <= B sum_k v_k r(k)^{1/2} <= B (sum_k v_k)^{1/2} (sum_k v_k r(k))^{1/2},   and   sum_k v_k r(k) = K(0). ∎

For an integer M >= 1 define finite sums (|b|^2 is computed mod M)

    C_M = { b in (Z/M)^n : |b|^2 = 0 in Z/M },   N_M = #C_M,   S_M(l) = sum_{b in C_M} e(l.b/M)   (l in (Z/M)^n),

    Lambda(M) = ( sum_{l in (Z/M)^n} |S_M(l)/N_M|^p )^{2/p} * N_M / M^{n-1} .

Note S_M(0) = N_M >= 1 (b = 0 is in C_M) and |S_M(l)| <= N_M.

**Lemma 3 (the limit X -> infinity).** If B < infinity then there is a finite constant C_n (depending on n only) with
Lambda(M) <= C_n B^2 for every integer M >= 1.

*Proof.* Fix a function phi in C_c^infinity((1,2)), phi >= 0, phi not identically 0, and put

    Phi(eta) = integral_{R^n} phi(|u|^2) e(-u.eta) du .

The function u -> phi(|u|^2) is smooth, compactly supported, real and even. So Phi is a real, even Schwartz function, and
Phi(0) > 0. Fix M. All o(1) and O(.) below are for X -> infinity with M (and n, phi) fixed. Use Lemma 2 with
v_k = phi(k/X) if M | k, and v_k = 0 otherwise:

    K(x) = sum_{m in Z^n, M | |m|^2} phi(|m|^2/X) e(m.x) .

(a) *Sum of the weights.* sum_k v_k = sum_{j in Z} phi(jM/X) = (X/M) (I + o(1)), I = integral phi > 0 (Riemann sums).

(b) *Poisson summation.* Whether M divides |m|^2 depends only on b = m mod M. For fixed b,

    sum_{m = b mod M} phi(|m|^2/X) e(m.x) = sum_{t in Z^n} F(b + Mt),   F(u) = phi(|u|^2/X) e(u.x),

and Poisson summation gives M^{-n} sum_{j in Z^n} F^(j/M) e(j.b/M), where F^(eta) = integral F(u) e(-u.eta) du
= X^{n/2} Phi( X^{1/2}(eta - x) ). Summing over b in C_M,

    (3.1)   K(x) = M^{-n} X^{n/2} sum_{j in Z^n} Phi( X^{1/2}(j/M - x) ) S_M(j) .

(c) *Value at 0.* In (3.1) with x = 0 the terms j != 0 give O(X^{-(n+1)/2}) inside the sum, because Phi is a Schwartz function and
|S_M| <= N_M. So K(0) = M^{-n} X^{n/2} ( Phi(0) N_M + o(1) ).

(d) *Lower bound for ||K||_p.* Let Q_M = [-1/(2M), 1/(2M))^n. The cubes l/M + Q_M, l in {0,...,M-1}^n, tile T^n. Let
x = l/M + y with y in Q_M. In (3.1) the term j = l is Phi(X^{1/2} y) S_M(l) (Phi is even). For j != l we have
|j/M - x|_infinity >= |j - l|_infinity/M - 1/(2M) >= |j - l|_infinity/(2M), so the sum of all the other terms is at most

    N_M sum_{h in Z^n, h != 0} C (X^{1/2} |h|_infinity/(2M))^{-(n+1)} <= C' X^{-(n+1)/2},

with C' independent of X, l, y. By Minkowski's inequality in L^p(T^n),

    ||K||_p >= M^{-n} X^{n/2} [ ( sum_l |S_M(l)|^p * integral_{Q_M} |Phi(X^{1/2}y)|^p dy )^{1/p} - C' X^{-(n+1)/2} ] .

Here integral_{Q_M} |Phi(X^{1/2}y)|^p dy = X^{-n/2} ( ||Phi||_{L^p(R^n)}^p - o(1) ). Since n/(2p) = (n-2)/4 < (n+1)/2,

    ||K||_p >= M^{-n} X^{n/2 - (n-2)/4} [ ||Phi||_p ( sum_l |S_M(l)|^p )^{1/p} - o(1) ] ,    n/2 - (n-2)/4 = (n+2)/4 .

(e) *Conclusion.* Lemma 2 with (a), (c), (d) gives

    M^{-n} X^{(n+2)/4} [ ||Phi||_p ( sum_l |S_M(l)|^p )^{1/p} - o(1) ]
        <= B (X/M)^{1/2} (I + o(1))^{1/2} M^{-n/2} X^{n/4} ( Phi(0) N_M + o(1) )^{1/2} .

Both sides have the same power X^{(n+2)/4}. Divide by it and let X -> infinity:

    ||Phi||_p ( sum_l |S_M(l)|^p )^{1/p} <= B ( I Phi(0) )^{1/2} M^{(n-1)/2} N_M^{1/2} .

Square, and multiply by N_M^{-1} M^{-(n-1)} ||Phi||_p^{-2}. The left side becomes Lambda(M), and the right side is
B^2 I Phi(0)/||Phi||_p^2. ∎

## 4. The local factors

**Lemma 4.** If M_1, M_2 are coprime, then Lambda(M_1 M_2) = Lambda(M_1) Lambda(M_2).

*Proof.* Let M = M_1 M_2, and choose integers u_1, u_2 with u_1 M_2 + u_2 M_1 = 1; then u_1 is a unit mod M_1, u_2 is a unit mod M_2,
and 1/M = u_1/M_1 + u_2/M_2. By the Chinese remainder theorem b -> (b mod M_1, b mod M_2) is a bijection of C_M onto
C_{M_1} x C_{M_2}. So S_M(l) = S_{M_1}(u_1 l) S_{M_2}(u_2 l). The set C_{M_i} is invariant under multiplication by units, so
S_{M_i}(u_i l) = S_{M_i}(l). Hence S_M(l) = S_{M_1}(l) S_{M_2}(l) and N_M = N_{M_1} N_{M_2}. As l runs over (Z/M)^n,
(l mod M_1, l mod M_2) runs over (Z/M_1)^n x (Z/M_2)^n. So sum_l |S_M(l)/N_M|^p, N_M and M^{n-1} are all multiplicative. ∎

**Lemma 5.** Let s be an odd prime.

  (a) If n = 3, then Lambda(s^2) >= 1 + 1/s - 1/s^2.

  (b) If n = 4, then Lambda(s) >= 1 + 1/s - 1/s^2.

  (c) If n >= 6 is even, then Lambda(s) >= (1 + 1/(12 s)) (1 - 1/s^2).

*Proof.* *Gauss sums.* Let (a/s) be the Legendre symbol and g = sum_{x mod s} e(x^2/s). For a not 0 mod s,
sum_x e(a x^2/s) = sum_t (1 + (t/s)) e(at/s) = sum_t (t/s) e(at/s) = (a/s) g. In particular the complex conjugate of g is (-1/s) g. And
|g|^2 = sum_{y,h} e(((y+h)^2 - y^2)/s) = sum_h e(h^2/s) sum_y e(2hy/s) = s. So g^2 = (-1/s) s.

*The sums S_s for general n.* For l in F_s^n, detecting |b|^2 = 0 by additive characters,

    S_s(l) = (1/s) sum_{a mod s} sum_{b in F_s^n} e( (a|b|^2 + l.b)/s ) .

The term a = 0 is s^{n-1} if l = 0, and 0 if l != 0. For a != 0 complete the square,
a b_i^2 + l_i b_i = a (b_i + l_i/(2a))^2 - l_i^2/(4a) in F_s; the sum over b is e( -(4a)^{-1}|l|^2 / s ) ((a/s) g)^n. Therefore

    (4.1)   S_s(l) = s^{n-1} 1_{l = 0} + (1/s) g^n sum_{a != 0} (a/s)^n e( -(4a)^{-1} |l|^2/s ) .

*Even n.* Then (a/s)^n = 1 and g^n = ((-1/s) s)^{n/2} = chi s^{n/2}, where chi = (-1/s)^{n/2} is 1 or -1. As a runs over the
non-zero residues, so does -(4a)^{-1}. So

    (4.2)   S_s(l) = s^{n-1} 1_{l = 0} + chi s^{n/2 - 1} ( s 1_{|l|^2 = 0} - 1 ) ,     N_s = s^{n-1} + chi (s-1) s^{n/2 - 1} .

There are exactly N_s - 1 vectors l != 0 with |l|^2 = 0 in F_s, and for each of them |S_s(l)| = (s-1) s^{n/2 - 1}.

(b) For n = 4, chi = 1 and N_s/s^3 = 1 + (s-1)/s^2. The first factor in Lambda(s) is at least 1 (term l = 0). So
Lambda(s) >= 1 + 1/s - 1/s^2.

(c) Let n >= 6 be even. Then |N_s/s^{n-1} - 1| = (s-1) s^{-n/2} <= s^{1 - n/2} <= s^{-2} <= 1/9. So N_s <= (10/9) s^{n-1}, and
N_s - 1 >= (8/9) s^{n-1} - 1 >= (4/5) s^{n-1} because s^{n-1} >= 3^5. For l != 0 with |l|^2 = 0,

    |S_s(l)|/N_s >= (2/3) s^{n/2} / ( (10/9) s^{n-1} ) = (3/5) s^{-(n-2)/2} ,

and the p-th power of s^{-(n-2)/2} is s^{-n}, because p = 2n/(n-2). Since p <= 3 for n >= 6,

    sum_l |S_s(l)/N_s|^p >= 1 + (4/5) s^{n-1} (3/5)^3 s^{-n} = 1 + (108/625)/s >= 1 + 1/(6s) .

Now 2/p = (n-2)/n >= 2/3, and (1 + x)^{2/3} >= 1 + x/2 for 0 <= x <= 1 (the left side is concave in x, there is equality at x = 0, and
2^{2/3} > 3/2 at x = 1). So the first factor of Lambda(s) is at least 1 + 1/(12s). The second factor is N_s/s^{n-1} >= 1 - s^{-2}.

(a) Let n = 3. In (4.1) with l = 0 the sum over a is sum_{a != 0} (a/s)^3 = 0. So N_s = s^2, and there are s^2 - 1 non-zero vectors
b in F_s^3 with |b|^2 = 0. Now count C_{s^2}.

  - The b = 0 mod s: these are s^3 classes mod s^2, and all of them satisfy |b|^2 = 0 mod s^2.
  - The b != 0 mod s: the reduction of b mod s is one of the s^2 - 1 vectors above. Fix one of them and an integer lift b_0,
    |b_0|^2 = s c. The lifts mod s^2 are b_0 + s t, t in F_s^3, and |b_0 + s t|^2 = s (c + 2 b_0.t) mod s^2. Since 2 b_0 != 0 mod s, the
    condition c + 2 b_0.t = 0 mod s has exactly s^2 solutions t.

So N_{s^2} = s^3 + (s^2 - 1) s^2 = s^4 + s^3 - s^2. The first factor of Lambda(s^2) is at least 1, and
N_{s^2}/(s^2)^{n-1} = N_{s^2}/s^4 = 1 + 1/s - 1/s^2. ∎

## 5. End of the proof of Theorem 1

For y >= 3 let M_y be the product of all odd primes s <= y if n is even, and the product of their squares if n = 3. For s >= 3 we have
1/s - 1/s^2 >= 1/(12 s), so by Lemmas 4 and 5, in all cases

    Lambda(M_y) >= prod_{3 <= s <= y} (1 + 1/(12 s)) * prod_{3 <= s <= y} (1 - 1/s^2)
                >= ( 1 + (1/12) sum_{3 <= s <= y} 1/s ) * 1/2 ,

because prod_{j >= 2} (1 - 1/j^2) = 1/2. The sum of 1/s over the primes diverges (Euler). So Lambda(M_y) -> infinity as y -> infinity.
This contradicts Lemma 3. So B = infinity, which is (i), and (ii) follows from Lemma 1. ∎

(For n = 3 and n = 4 only the second factor N_M/M^{n-1} of Lambda is used: there are too many lattice points on some spheres. For even
n >= 6 that factor stays bounded, and the divergence comes from the first factor: the averaged kernel has too much mass near the
rational points l/M with |l|^2 = 0 mod s for many primes s.)

## 6. Proof of Theorem 2

Let omega_1, ..., omega_n be a basis of Gamma* with |sum m_i omega_i|^2 = c q(m), c > 0, q(m) = sum_{i <= j} q_{ij} m_i m_j,
q_{ij} in Z, q positive definite. The linear map x -> (omega_1.x, ..., omega_n.x) maps R^n/Gamma onto R^n/Z^n, it maps normalized Lebesgue
measure to normalized Lebesgue measure, and it transforms Delta into the operator with Delta e(m.x) = -4 pi^2 c q(m) e(m.x). Normalizing the
measure changes the constants in the estimates only by a fixed factor. So we work on T^n with q(m) in place of |m|^2, and with
zeta = 4 pi^2 c k + i delta in Lemma 1.

*Lemmas 1-4.* Replace |m|^2, |b|^2, |u|^2 by q(m), q(b), q(u) everywhere. The proofs do not change: phi(q(u)) is again smooth, compactly
supported (q is positive definite), real and even; q(m) mod M depends only on m mod M; and {b : q(b) = 0 mod M} is invariant under
multiplication by units.

*Lemma 5.* Let H be the integral symmetric matrix with 2q(x) = x^T H x, D = det H (> 0), and let s be a prime that does not divide 2D. Over
F_s there is an invertible matrix U with q(Ux) = sum a_i x_i^2, and all a_i != 0. Substituting b = Ux gives
S_s(l) = sum_{x : sum a_i x_i^2 = 0} e( (U^T l).x / s ). Since l -> U^T l is a bijection of F_s^n, we may replace q by the diagonal form.
Completing squares as before, the sum over b for a != 0 is

    prod_i (a a_i / s) g e( -(4 a a_i)^{-1} l_i^2/s ) = (a/s)^n (a_1...a_n / s) g^n e( -(4a)^{-1} q*(l)/s ),   q*(l) = sum_i a_i^{-1} l_i^2 .

  - Even n: (4.2) holds with |l|^2 replaced by q*(l) and with chi = ( (-1)^{n/2} a_1...a_n / s ). Since a_1...a_n = 2^{-n} D (det U)^2 in
    F_s and n is even, chi = ( (-1)^{n/2} D / s ). The substitution l_i = a_i x_i gives q*(l) = sum a_i x_i^2, so there are again exactly
    N_s - 1 vectors l != 0 with q*(l) = 0. Hence (c) holds for even n >= 6 and all s not dividing 2D (both signs of chi were
    allowed there), and (b) holds for n = 4 and all s not dividing 2D with (D/s) = 1.
  - n = 3: N_s = s^2 + (1/s) (a_1a_2a_3/s) g^3 sum_{a != 0} (a/s) = s^2. In the lifting step, q(b_0 + s t) = q(b_0) + s (H b_0).t mod s^2 and
    H b_0 != 0 mod s because s does not divide D. So (a) holds for all s not dividing 2D.

*End.* In Section 5 use only the primes for which Lemma 5 was just proved. If n = 3, or n >= 6 is even, or n = 4 and D is a perfect
square, only finitely many primes are removed and the sum of 1/s still diverges. If n = 4 and D is not a perfect square, we need
sum 1/s = infinity over the primes with (D/s) = 1. By quadratic reciprocity these are (up to finitely many) the primes in certain
residue classes mod 4D that are coprime to 4D, and at least one such class exists (the class of 1); by Dirichlet's theorem the sum
of 1/s over the primes in one reduced residue class diverges. ∎

For R^n/(a_1 Z x ... x a_n Z) the dual lattice is spanned by e_i/a_i and |xi|^2 = sum m_i^2/a_i^2. If all a_i^2/a_1^2 are rational this is a
constant times an integral form.

## 7. Remarks (not needed for the theorems)

(R1) *Rate.* The proof gives a slowly growing lower bound. Take X = M^4 in the proof of Lemma 3. All error terms are then uniform in M: the
relative error in (a) is O(M/X); in (c) it is O((M/X^{1/2})^{n+1}) = O(M^{-(n+1)}); in (d) the remainder relative to
N_M X^{-(n-2)/4} is O( (M/X^{1/2})^{n+1} X^{(n-2)/4} ) = O(M^{-3}); and integral_{Q_M} |Phi(X^{1/2}y)|^p dy >= X^{-n/2} * (1/2)||Phi||_p^p for
large M, because X^{1/2}/M = M -> infinity. So Lambda(M) <= C sup_{k <= 2M^4} ||P_k||^2 for large M. With M = M_y we have log M <= C y, and
Lambda(M_y) >= c (log y)^{c_n} by Mertens' theorem, c_n > 0. Hence sup_{k <= X} ||P_k||^2_{2 -> p} >= c (log log X)^{c_n} for large X. By
Lemma 1, (1.1) also fails on { |Im zeta| >= mu(Re zeta) } for every positive [C6] increasing function mu with mu(t) = o( (log log t)^{c_n} ).

(R2) *Relation to discrete restriction (sheets P112, P113).* (i) says that the supremum of ||f||_p/||f||_2 over the eigenfunctions f of -Delta
on T^n is infinite at the critical exponent p = 2n/(n-2), for n = 3 and for even n >= 4.
  - Bourgain, arXiv:1107.1129 (read: (0.7), (0.8), (3.8) and the text around (3.10)), states the loss-free conjecture for q < 2n/(n-2) and for q > 2n/(n-2) only. So
    Theorem 1 does not contradict it; it shows that for these n the loss-free bound cannot be extended to q = 2n/(n-2) [C1].
  - [C1] The same paper asserts (i) in passing. After Corollary 4 it says: "Recall that for n >= 4 and R a large positive integer |R S^{(n-1)} ∩ Z^n| ~ R^{n-2}. (3.10) Thus Corollary 4
    provides for any p = 2n/(n-1) an explicit construction of an 'almost' Lambda_p-set which is not a Lambda_q-set for q >= 2n/(n-2)." This includes the endpoint q = 2n/(n-2), for all n >= 4, also
    odd n. No proof is given there, and the reason given, the number of points, proves the statement only for q > 2n/(n-2). So for even n >= 6 the statement (i) is not new as a
    statement; we found no proof of it in the literature. For odd n >= 5 we know no proof.
  - [C3] Bourgain's own conjecture at the endpoint has the factor N^eps (Bourgain, Demeter, arXiv:1205.2414, Introduction). It is not contradicted.
  - [C3] D. Pezzi, arXiv:2603.10927v2 (2026, unrefereed; read: Conjecture 1.1 in the Introduction), states for the square torus
    ||e_N||_p <~_eps N^eps ( N^{(d-2)/2 - d/p} + 1 ) ||e_N||_2 for all p >= 2 and adds: "The extra C_eps N^eps factor can be omitted if
    d >= 5." Here N^2 can be any positive integer that is a sum of d squares. The displayed bound is not contradicted. The added sentence, as literally written, is contradicted by
    Theorem 1 at the single exponent p = 2d/(d-2) and for even d >= 6. Nothing follows here for other exponents or for odd d.
  - [C3] Loss-free wordings that include the endpoint p = 2d/(d-2) are also in Germain, Rydin Myerson, arXiv:2207.02967v2, (1.4) (arbitrary tori; at delta = C/lambda) and (1.6) (Bourgain's conjecture, quoted there with
    "p >= 2d/(d-2)", which is not Bourgain's own wording); in Germain, Rydin Myerson, arXiv:2104.13274, (1.4); and in Germain's survey arXiv:2306.16981, (3.4). At p = 2d/(d-2) they are
    contradicted for d = 3 and every even d >= 4. On T^3, Germain, Rydin Myerson, Pezzi, arXiv:2508.05573v3, say after Conjecture B: "The subpolynomial loss lambda^eps might be superfluous if
    p < infinity". This fails at p = 6 by Theorem 1, and for all 6 <= p < infinity by the next item.
  - [C2] *Dimensions 3 and 4: the loss-free bound fails for every p >= 2d/(d-2), by an elementary argument.* Let K_k(x) = sum_{|m|^2 = k} e(m.x). For |x| <= k^{-1/2}/6 we have |2 pi m.x| <= pi/3, so
    K_k(x) >= r_d(k)/2. Hence ||K_k||_p/||K_k||_2 >= c ( r_d(k)/k^{(d-2)/2} )^{1/2} k^{(1/2)((d-2)/2 - d/p)}, and r_3(k)/k^{1/2}, r_4(k)/k are unbounded. So (0.8) of arXiv:1107.1129 needs
    a loss (for example E^eps) for n = 3 and n = 4.
  - The theorems of all these papers are not affected, nor is the conjecture with N^eps, nor, for d >= 5, the loss-free conjecture for p != 2d/(d-2) [C2].

## 8. What this does and does not settle

Settled (if the proof is correct):
  - The Dos Santos Ferreira-Kenig-Salo question for the region R_opt has a negative answer on the square torus T^n for n = 3 and for
    every even n >= 4, for every delta > 0, and on all rational flat tori of these dimensions. Before, the negative cases recorded on the sheet were
    the round sphere and Zoll manifolds.
  - For even n >= 6 the necessary condition of BSSY, N(lambda + 1/lambda) - N(lambda - 1/lambda) = O(lambda^{n-2}), is satisfied on
    T^n (the classical bound r_n(k) = O(k^{n/2 - 1}) for n >= 5; quoted for example in Bourgain-Demeter, arXiv:1205.2414, Introduction:
    "if n >= 5 we have a sharp estimate |F_{n,lambda}| ~ N^{n-2}"). So for these n the negative answer does not follow from their
    Theorem 1.2, and that condition is not sufficient for the region R_opt.
  - J. Hickman, arXiv:1907.08131 (read: the Conjecture in the Introduction) conjectures the uniform bound on T^n for |mu| >= lambda^{-1+eps},
    zeta = (lambda + i mu)^2, and remarks that taking eps = 0 gives the region of the original question. By Theorem 1, eps = 0 is not
    possible on T^n for n = 3 and even n >= 4. His conjecture (eps > 0) is not affected.

Not settled:
  - Odd n >= 5, square torus and the other rational tori. The method gives nothing there: for odd n the sum in (4.1) is 0 for l != 0 with |l|^2 = 0, and |S_s(l)| = s^{(n-1)/2} if
    |l|^2 != 0; so Lambda(s) = 1 + O(s^{-1-2/(n-2)}) and the product over primes converges. [C6] Prime powers do not help either. Let M = s^J, s an odd prime. By the same completion of squares, the frequencies a/M with
    a = s^{J-i}a', a' a unit, contribute to S_M(l)/M^{n-1} only if s^{J-i} divides l, and then a term of modulus s^{-in/2}|c_i|, where c_i is a complete sum over the units a' mod s^i:
    a Ramanujan sum in |l'|^2 for even i (|c_i| <= s^i, and c_i = 0 unless s^{i-1} divides |l'|^2), and a Gauss sum for odd i (|c_i| <= s^{i-1/2}, and c_i = 0 unless s^{i-1} is the exact
    power of s in |l'|^2), l' = l/s^{J-i}. Counting the l of exact order s^j one finds that they contribute O(s^{-j}) (j even) or O(s^{-j-2/(n-2)}) (j odd) to sum_l |S_M(l)/N_M|^p; the main term is i = j. Also
    N_M/M^{n-1} = 1 + O(s^{-(n-2)}). So Lambda(s^J) = 1 + O(s^{-1-2/(n-2)}) uniformly in J, for s = 2 it is bounded, and Lambda(M) is bounded over all M (checked in `AUDIT.md`, item 26). So a proof of failure for odd n >= 5 needs another idea. A positive answer
    for these n would be the loss-free critical case of Bourgain's discrete restriction conjecture, which is open even with N^eps.
  - [C4] Irrational tori. Let n = 3 or n >= 4 even. For fixed C and delta the set of positive definite quadratic forms q for which some trigonometric polynomial u and some zeta with Im zeta = delta violate
    ||u||_p <= C ||(Delta_q + zeta)u||_{p'} is open (for fixed u and zeta both sides are continuous in q), and it contains all rational forms, by Theorem 2 (the functions in the proof of Lemma 1 are trigonometric polynomials). Rational
    forms are dense. Taking C and delta in {1, 2, 3, ...} and intersecting, Baire's theorem shows that the bound fails for every delta > 0 on a dense G_delta set of flat tori of dimension n. This says nothing about almost every torus.
    *Almost every irrational torus stays open:* we know of no result in either direction for the region R_opt. The positive results that we read stop at much
    wider windows (for every flat T^3: spectral windows of width lambda^{-1/2+kappa} for sqrt(-Delta), Germain, Rydin Myerson, Pezzi,
    arXiv:2508.05573, Theorem 1.2; for generic tori: Germain, Rydin Myerson, arXiv:2207.02967).
  - Other manifolds; the optimal region on T^n; the true size of sup_{k <= X} ||P_k||.

Relation to known results [C1]. *n = 3 and n = 4: known in substance.* A shorter proof exists: Theorem 1.2 of BSSY (or the kernel K_k near 0) with the classical facts that
r_3(k)/k^{1/2} and r_4(k)/k are unbounded. The literature sweep of this hunt (lit/X2.md, entry P291) found this independently. The statement on eigenfunctions, (i), is in print up to one line in dual form:
Burq, Germain, Sorella, Zhu, Forum Math. Sigma 14 (2026), e47, arXiv:2507.16599, Theorem 3.3 (growth of the number of lattice points for d = 3, 4) and the proof of Proposition 5.3 (the trace inequality fails for measures with mass
>~ lambda^{2-d} in balls of radius 1/lambda; apply it to the densities lambda^2 1_{B(0,1/lambda)}, which are bounded in L^{d/2}). We found no text that states the consequence for the region R_opt.
*Even n >= 6:* we found no proof in the literature that we searched (papers citing arXiv:1204.3927, 1112.3216, 1907.08131; the papers of Germain, Rydin Myerson, Pezzi, Hickman, Bourgain-Demeter listed in LOG.md; the
auditor's search, `AUDIT.md`, Section 5.2). The statement is asserted, without a proof at the endpoint, in Bourgain's arXiv:1107.1129 (see R2). The method, adding the contributions of the neighbourhoods of all rational points, is classical for
critical exponents (it shows that the critical periodic Strichartz estimates fail in dimension 1 and 2; see `AUDIT.md`, Section 5.2). Inside this hunt, Theorem 3(b) of `targets/scout-dispersive/P302/CONSTRUCTOR.md` is statement (i) for the square torus, with a different analytic part.

Computation. Not used in the proof. Sanity checks: check_sums.py (formulas for N_s and S_s(l) by brute force), local_factor.py (values
of Lambda(M)), check_limit.py (the limit in Lemma 3 for n = 3, 4 on a grid); outputs in the .out files.

## Corrections after the audit (22 December 2026, 10:55 UTC)

Source: `AUDIT.md`, Section 6 (VALID WITH MINOR FIXES, text only). Theorems 1 and 2, R1 and their proofs are unchanged. There will be no blind reconstruction for P291.

| Mark | Item | What was changed |
|---|---|---|
| [C1] | fix 1 | Attribution: Bourgain's sentence after (3.10) of arXiv:1107.1129 is quoted (R2); Burq-Germain-Sorella-Zhu is cited for n = 3, 4 (Section 8); "neither the statement nor the mechanism" is replaced by "no proof"; "had to be excluded" is replaced. |
| [C2] | fix 2 | R2: for d = 3, 4 the loss-free bound is false for every p >= 2d/(d-2). The sentence on p != 2d/(d-2) is restricted to d >= 5. |
| [C3] | fix 3 | R2: which printed loss-free conjectures are contradicted, where and for which d; three more places added; the conjectures with N^eps are not contradicted. |
| [C4] | fix 4 | Summary at the top and Section 8: dense G_delta set of flat tori; "almost every irrational torus stays open". |
| [C5] | fix 5 | Section 1: number of the torus theorem of BSSY (1.4, not 1.3); reference for the equivalent form. |
| [C6] | fix 6 | Section 8: prime powers for odd n >= 5. R1: mu positive. |
