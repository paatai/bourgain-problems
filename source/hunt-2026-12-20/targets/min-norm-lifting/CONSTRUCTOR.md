# P026: does the minimum-norm lifting L^1/H^1_0 -> L^1 preserve Rademacher means?

STATUS: **SOLVED CLAIM. Answer: YES** (up to an absolute constant; "exactly" is false for a trivial reason, see 0.4).
Worker-generated (AI), unrefereed, written 22 Dec 2026. The proof below is complete. It has not yet been audited.

What is new and what is not:
- New (not found in the literature I searched, Section 10): Theorem 2 and Corollary 3. Theorem 2 is proved with an
  explicit plurisubharmonic function on C^n whose constants do not depend on n (Proposition 2.1).
- Not new: Theorem 4 (Bourgain 1984). It is quoted from the same page as the question. For completeness a full proof is
  given in Section 5; it follows Pisier's 1992 method.
- Theorem 1 (the answer) is Corollary 3 plus Theorem 4.

Reading order for an auditor: Section 2 (one page, elementary calculus) is the heart. Then Section 3, Section 4,
Section 6. Section 5 can be skipped if Bourgain's own statement on p. 40 of the Acta paper is accepted.

Contents: 0 Question and statement. 1 Minimal lifts. 2 The plurisubharmonic function. 3 The one-sided inequality.
4 Minimal lifts have almost minimal square function. 5 Bourgain's lifting theorem with proof. 6 Proof of Theorem 1.
7 What this settles and what it does not. 8 Where the hypotheses are used; check of the hints. 9 Numerical evidence.
10 Literature. 11 What failed. 12 Weak points to attack. 13 Log.


## 0. The question, and the statement attacked

### 0.1 Notation

T is the unit circle, dt the normalized Lebesgue measure on T (total mass 1); "int f" means the integral of f over T
with respect to dt. L^1 = L^1(T), complex valued. f^(k) = int f(z) z^{-k} dt are the Fourier coefficients.
H^1_0 = {f in L^1 : f^(k) = 0 for all k <= 0}. H^infinity = bounded analytic functions = {u in L^infinity : u^(k) = 0
for k < 0}. q : L^1 -> L^1/H^1_0 is the quotient map. The dual of L^1/H^1_0 is H^infinity with the pairing
<f,u> = int f u. "Exp" is the average over independent uniform signs eps_1, ..., eps_n in {-1,1}.
|.| is the Euclidean (l^2_n) norm on C^n, R_+ = [0,infinity), and dist(z, R_+^n) is the Euclidean distance from z in C^n
to the cone R_+^n.

Minimum-norm lifting (Acta paper, Section 0, verbatim up to OCR): "To each x in L^1/H^1_0 corresponds a unique f in L^1
such that q(f)=x and ||f||_1=||x||. This fact defines the minimum norm lifting sigma : L^1/H^1_0 -> L^1."
(Existence and uniqueness are classical, Doob 1941; see the introduction of W. Hensgen, J. Approx. Theory 1996,
doi 10.1006/jath.1996.0013.) sigma is homogeneous but not additive.

### 0.2 Source of the question

J. Bourgain, New Banach space properties of the disc algebra and H^infinity, Acta Math. 152 (1984), 1-48,
doi 10.1007/BF02392189. Remark (2), p. 40, right after Corollary 4.4 (I checked the page image). The sheet says
"end of Section 3"; the correct place is the end of Section 4. Verbatim:

  "(2) Assume x_1, x_2, ..., x_n a sequence in L^1/H^1_0. It follows from the results of section 2 that there exist
  functions f_m in L^1(Pi) such that
      q(f_m) = x_m   and   int || sum eps_m f_m ||_1 d eps <= C int || sum eps_m x_m || d eps.
  Unfortunately this procedure does not provide a pointwise lifting, which we need to prove certain results. We don't
  know if minimum-norm lifting preserves the Rademacher means."

### 0.3 The statement attacked

(Q) Is there an absolute constant C such that for all n and all x_1, ..., x_n in L^1/H^1_0

        Exp || sum_k eps_k sigma(x_k) ||_{L^1}  <=  C  Exp || sum_k eps_k x_k ||_{L^1/H^1_0} ?

The reverse inequality holds with constant 1, because q(sigma(x_k)) = x_k and ||q|| = 1. So (Q) says exactly that sigma
preserves Rademacher means up to a constant. This is the meaning in the quoted passage: the sentence just before the
question states the same inequality, with a constant C, for lifts f_m that are allowed to depend on the whole sequence;
the question is whether the pointwise choice f_m = sigma(x_m) also works. This matches the question on the sheet
("Does the minimum-norm lifting from L^1/H^1_0 preserve Rademacher means?").

**Theorem 1.** There is an absolute constant C such that for all n and all x_1, ..., x_n in L^1/H^1_0

        Exp || sum_k eps_k sigma(x_k) ||_{L^1}  <=  C  Exp || sum_k eps_k x_k ||_{L^1/H^1_0}.

So the answer to (Q) is yes.

### 0.4 Remark: equality of the two means is false

Take x_1 = q(1), x_2 = q(1/z). Then sigma(x_1) = 1 and sigma(x_2) = 1/z = conj(z) (dual functions u = 1 and u = z), and
Exp||eps_1 + eps_2 conj(z)||_1 = int |1 + conj(z)| = 4/pi = 1.2732... On the other hand f = conj(z)(1 + z/2)^2 =
conj(z) + 1 + z/4 represents x_1 + x_2, and |f| = |1+z/2|^2 has integral 5/4; by the rotation z -> -z the same holds for
x_2 - x_1. So Exp||eps_1 x_1 + eps_2 x_2|| <= 5/4 < 4/pi. Hence C = 1 is impossible in Theorem 1 and a constant is
needed in any correct reading of the question.

### 0.5 The other statements proved here

**Theorem 2 (one-sided inequality).** Let n >= 1 and h = (h_1, ..., h_n) with h_j in H^1_0. Then

        int |h| dt  <=  8000 int dist(h(t), R_+^n) dt.

The point is that the constant does not depend on n. For n = 1 this is an easy consequence of int Re h = 0.

**Corollary 3 (minimal lifts have almost the smallest square function).** Let x_1, ..., x_n in L^1/H^1_0, let
f_k = sigma(x_k), and let g_1, ..., g_n in L^1 be any functions with q(g_k) = x_k. Then

        int (sum_k |f_k|^2)^{1/2} dt  <=  8001 int (sum_k |g_k|^2)^{1/2} dt.

**Theorem 4 (Bourgain).** There is an absolute constant C_B such that all x_1, ..., x_n in L^1/H^1_0 have
representatives g_k in L^1, q(g_k) = x_k, with int (sum_k |g_k|^2)^{1/2} dt <= C_B Exp || sum_k eps_k x_k ||.

Theorem 1 follows at once from Corollary 3 and Theorem 4 (Section 6). No attempt was made to get good constants.


## 1. Minimal lifts

**Lemma 1.1.** Let f in L^1 with ||f||_1 = ||q(f)||. Then there is u in H^infinity, ||u||_infinity <= 1, with
f u = |f| a.e. Consequently, for every k in H^1_0,

        |f + k|  >=  | |f| + u k |   a.e.,     and   u k is in H^1_0.

Proof. By the Hahn-Banach theorem and (L^1/H^1_0)* = H^infinity there is u in H^infinity with ||u||_infinity <= 1 and
int f u = ||q(f)|| = ||f||_1. So int (|f| - Re(f u)) = 0, and the integrand is >= 0; hence Re(f u) = |f| a.e. Since
|f u| <= |f|, this gives f u = |f| a.e. Then |f+k| >= |u| |f+k| = |u f + u k| = | |f| + u k |. Finally u k is in H^1 and
its mean value is u(0)k(0) = 0. QED

Only the existence of a representative with ||f||_1 = ||q(f)|| is used below, never the uniqueness.

**What is needed.** By Lemma 1.1, Corollary 3 follows from the inequality

  (*)   int |w| dt <= 8001 int |w + h| dt     for all w = (w_1,...,w_n), w_j >= 0 in L^1, and h = (h_1,...,h_n), h_j in H^1_0,

and (*) follows from Theorem 2; both deductions are written out in Section 4.


## 2. The plurisubharmonic function

### 2.1 Notation

Let N >= 1. For a real C^2 function f on an open subset of C^N and v in C^N put

        L_f(z; v) = sum_{j,k} (d^2 f / dz_j d conj(z_k))(z) v_j conj(v_k)       (Levi form),
        df(v)     = sum_j (df/dz_j)(z) v_j.

If H is a holomorphic map from an open subset of C to C^N, then Laplacian(f o H) = 4 L_f(H; H'). (chain rule)      (2.1)

Rules used (f, g real, C^2; F a C^2 function of one real variable):

        L_{F(f)} = F'(f) L_f + F''(f) |df(v)|^2,                                                               (2.2)
        L_{fg}   = f L_g + g L_f + 2 Re( df(v) conj(dg(v)) ).                                                  (2.3)

For z in C^N write z_j = r_j e^{i th_j}, r_j >= 0, c_j = cos th_j (for z_j = 0 the angle is irrelevant), and

        phi(zeta) = |zeta|^2 - |zeta| Re(zeta) = r^2 (1 - cos th)            (zeta = r e^{i th} in C),
        m(z) = sum_j |z_j|^2 = sum r_j^2,
        A(z) = sum_j phi(z_j) = sum r_j^2 (1 - c_j)  >= 0,
        R(z) = Re sum_j z_j^2 = sum r_j^2 cos(2 th_j),
        E(z) = R(z) + 8 A(z)^2 / m(z)          (z not 0),
        P_delta(z) = 4000 (A(z) + delta)^{1/2} - E(z)^{1/2}      (delta > 0, z not 0).

A^{1/2} is at most sqrt(2) times the distance to R_+^N (see (3.1)), E^{1/2} is at least |z|/sqrt(2) (see (2.4)), and R is
pluriharmonic, that is L_R = 0.

**Proposition 2.1.** (a) E(z) >= m(z)/2 for all z in C^N, z not 0. In particular P_delta is well defined and continuous
on C^N \ {0}, and it is C^infinity on Omega = {z : z_j is not 0 for every j}.
(b) If z is in Omega and 0 < delta <= m(z), then L_{P_delta}(z; v) >= 0 for all v in C^N.

The constants 4000 and 1/2 do not depend on N.

### 2.2 Proof of (a)

A(z) = sum r_j^2 (1-c_j) and cos(2 th) = 1 - 2(1-cos th)(1+cos th) >= 1 - 4(1 - cos th). So R >= m - 4A and

        E - m/2  >=  m/2 - 4A + 8A^2/m  =  (8/m) (A - m/4)^2  >=  0.                                           (2.4)

phi is continuous on C and C^infinity on C \ {0}, m > 0 off the origin, A + delta > 0 and E > 0. This gives the
smoothness statements. QED (a)

### 2.3 Proof of (b)

Fix z in Omega, v in C^N. Abbreviations:

        V = |v|^2 = L_m(z;v),   alpha = dA(v) = sum_j (d phi/d zeta)(z_j) v_j,   beta = dm(v) = sum_j conj(z_j) v_j,
        D = L_A(z;v).

By Cauchy-Schwarz |beta|^2 <= m V. Also 0 <= 1 - c_j <= 2, so 0 <= A <= 2m.                                      (2.5)

*Step 1 (one variable).* For zeta = r e^{i th} not 0, c = cos th:

        d phi/d zeta = conj(zeta) - conj(zeta) Re(zeta)/(2|zeta|) - |zeta|/2 = r [ e^{-i th} (1 - c/2) - 1/2 ],
        |d phi/d zeta|^2 = r^2 [ (1 - c/2)^2 - c(1 - c/2) + 1/4 ] = (r^2/4)(5 - 8c + 3c^2) = (r^2/4)(1-c)(5-3c),
        d^2 phi / d zeta d conj(zeta) = 1 - (1/4) Laplacian(r^2 cos th) = 1 - (3/4) c = (4 - 3c)/4,

because Laplacian(r^2 cos th) = (2 + 2 - 1) cos th. So, with a_j := (4 - 3c_j)/4,

        D = sum_j a_j |v_j|^2,      1/4 <= a_j <= 7/4,      in particular  V <= 4 D.                            (2.6)

*Step 2 (upper bound for |alpha|^2).* By Cauchy-Schwarz |alpha|^2 <= D * sum_j |d phi/d zeta (z_j)|^2 / a_j. By Step 1

        |d phi/d zeta|^2 / a = r^2 (1-c) (5-3c)/(4-3c) = r^2 (1-c) [ 2 - 3(1-c)/(4-3c) ] <= 2 r^2 (1-c) - (3/7) r^2 (1-c)^2,

because 0 < 4 - 3c <= 7. Again by Cauchy-Schwarz A^2 = (sum r_j * r_j (1-c_j))^2 <= m * sum r_j^2 (1-c_j)^2. Therefore

        |alpha|^2 <= D (2A - (3/7) A^2/m) = 2 A D (1 - 3A/(14 m)).                                              (2.7)

(This is the decisive gain: the trivial bound is |alpha|^2 <= 2AD, which would only give plurisubharmonicity of A^{1/2}.
The extra factor gives strict plurisubharmonicity in every direction v, with constants independent of N.)

*Step 3 (lower bound for the first term).* By (2.2) with F(x) = (x + delta)^{1/2}, and by (2.7), A/(A+delta) <= 1,
3A/(14m) <= 3/7 < 1:

        L_{(A+delta)^{1/2}} = (1/(2(A+delta)^{1/2})) [ D - |alpha|^2/(2(A+delta)) ]
                           >= (D/(2(A+delta)^{1/2})) [ 1 - (1 - 3A/(14m)) ] = (3/28) A D / ( m (A+delta)^{1/2} ).

Since delta <= m and A <= 2m, (A+delta)^{1/2} <= (3m)^{1/2}. So

        L_{(A+delta)^{1/2}}  >=  (sqrt(3)/28) A D m^{-3/2}.                                                      (2.8)

*Step 4 (upper bound for the second term).* By (2.3) and (2.2) (with f = A^2, g = 1/m; dA^2(v) = 2A alpha,
d(1/m)(v) = -beta/m^2, L_{A^2} = 2A D + 2|alpha|^2, L_{1/m} = -V/m^2 + 2|beta|^2/m^3):

        L_{A^2/m} = (2A/m) D + (2/m)|alpha|^2 - (4A/m^2) Re(alpha conj(beta)) + (2A^2/m^3)|beta|^2 - (A^2/m^2) V
                  = (2A/m) D + (2/m) |alpha - (A/m) beta|^2 - (A^2/m^2) V.

Use |alpha - (A/m) beta|^2 <= 2|alpha|^2 + 2(A/m)^2 |beta|^2, |alpha|^2 <= 2AD (from (2.7)), |beta|^2 <= mV, and drop the
last term, which is <= 0:

        L_{A^2/m} <= (2A/m) D + (8A/m) D + 4 (A^2/m^2) V = (A/m) [ 10 D + 4 (A/m) V ] <= (A/m)(10 D + 32 D) = 42 A D/m,

by A/m <= 2 and V <= 4D. As L_R = 0, L_E = 8 L_{A^2/m} <= 336 A D/m. By (2.2) with F(x) = x^{1/2} (F'' < 0) and (2.4),

        L_{E^{1/2}} <= (1/(2E^{1/2})) L_E <= 336 A D / ( 2 (m/2)^{1/2} m ) = 168 sqrt(2) A D m^{-3/2}.             (2.9)

(In the middle step the factor 1/(2E^{1/2}) is positive and L_E <= 336AD/m, where 336AD/m >= 0; so replacing L_E by its
upper bound and then E by its lower bound m/2 is legitimate whatever the sign of L_E is.)

*Step 5.* By (2.8) and (2.9), L_{P_delta} >= (4000 sqrt(3)/28 - 168 sqrt(2)) A D m^{-3/2} >= 0, since
4000 sqrt(3)/28 = 247.4... and 168 sqrt(2) = 237.5.... QED

### 2.4 Comment: why this function

(Not used in the proof.) By the sub-mean value property, Theorem 2 with some constant independent of n follows if there is
a plurisubharmonic P on C^n with P(0) = 0 and P(z) <= C dist(z, R_+^n) - c|z|, with C, c > 0 independent of n.
- The function A^{1/2} replaces the distance; it is smooth off the coordinate hyperplanes and its Levi form is bounded
  below by c A^{1/2} |v|^2/|z|^2 in every direction v.
- The function -|z| itself has a strictly negative Levi form in every direction, also close to the cone, where the Levi
  form of A^{1/2} is almost 0 in the direction v = Im z. So C A^{1/2} - |z| is not plurisubharmonic for any C. On the cone
  one can replace |z| by (Re sum z_j^2)^{1/2}, whose Levi form is <= 0 where Re sum z_j^2 > 0. Off the cone
  Re sum z_j^2 can be negative; the correction 8A^2/m repairs this and costs only a term of size A D/m^{3/2} in the Levi
  form, which is what (2.8) can pay for.
- A convex P cannot work. If P were convex with P(0) = 0, Jensen's inequality would give c Exp|h| <= C Exp dist(h, R_+^n)
  for every mean-zero random vector h in R^n. Take h = w - Exp w with w = e_j with probability 1/n: |h| = (1-1/n)^{1/2} and
  dist(h, R_+^n) < n^{-1/2}. So analyticity is really used; the inequality is false for real martingales.


## 3. Proof of Theorem 2

*Distance.* For zeta = r e^{i th} in C: phi(zeta) <= 2 dist(zeta, R_+)^2. Indeed, if cos th <= 0 then dist(zeta, R_+) =
r and phi(zeta) = r^2(1 - cos th) <= 2 r^2; if cos th > 0 then dist(zeta, R_+)^2 = r^2 sin^2 th = r^2 (1 - cos th)(1 +
cos th) >= phi(zeta). Since dist(z, R_+^n)^2 = sum_j dist(z_j, R_+)^2,

        A(z)^{1/2} <= sqrt(2) dist(z, R_+^n)      for z in C^n.                                                  (3.1)

*Set-up.* Let h_j in H^1_0, and denote by h_j(zeta), |zeta| < 1, also the analytic extension to the disc; h_j(0) = 0.
Components h_j that vanish identically contribute nothing to either side of the inequality; drop them. If nothing is
left, there is nothing to prove. So assume that no h_j vanishes identically. Fix

        0 < r < 1,    s > 0,    0 < delta <= s^2,

and put, for |zeta| < 1/r,

        H(zeta) = (h_1(r zeta), ..., h_n(r zeta), s) in C^{n+1},      u(zeta) = P_delta(H(zeta))   (here N = n+1).

H is holomorphic and m(H(zeta)) >= s^2 > 0. So u is continuous on |zeta| < 1/r by Proposition 2.1(a).

*u is subharmonic near the closed disc.* Fix r_1 with 1 < r_1 < 1/r. The set Z of all zeta, |zeta| <= r_1, with
h_j(r zeta) = 0 for some j is finite. If |zeta| < r_1 and zeta is not in Z, then H(zeta) is in Omega and
delta <= s^2 <= m(H(zeta)); so u is C^infinity near zeta, and Laplacian u >= 0 there by (2.1) and Proposition 2.1(b).
Now let zeta_0 in Z, |zeta_0| < r_1, and let B be a closed disc with centre zeta_0 and radius rho, contained in
{|zeta| < r_1}, containing no other point of Z. Let U be the harmonic function in the interior of B, continuous on B, with
U = u on the boundary of B. For eta > 0 the function u - U + eta log(|zeta - zeta_0|/rho) is subharmonic in
int B \ {zeta_0}, tends to -infinity at zeta_0, and vanishes on the boundary of B. By the maximum principle it is <= 0. Let
eta -> 0: u <= U on int B \ {zeta_0}, and by continuity u(zeta_0) <= U(zeta_0), the average of u over the boundary of B.
This holds for all small rho. So the continuous function u has the local sub-mean value property at every point of
{|zeta| < r_1}, that is, u is subharmonic there. Consequently

        u(0) <= int_T u dt.                                                                                     (3.2)

*The two sides of (3.2).* H(0) = (0, ..., 0, s), and there A = phi(s) = 0, m = R = E = s^2. So u(0) = 4000 delta^{1/2} - s.
On T write h_r(t) = h(r t) in C^n. Since phi(s) = 0, A(H) = A(h_r); by Proposition 2.1(a), E(H) >= m(H)/2 >= |h_r|^2/2. So
u <= 4000 (A(h_r) + delta)^{1/2} - 2^{-1/2} |h_r| on T, and (3.2) gives

        2^{-1/2} int |h_r| dt  <=  4000 int (A(h_r) + delta)^{1/2} dt  +  s  -  4000 delta^{1/2}.

Here h_r is bounded. Let delta -> 0 with s fixed, and then s -> 0. With (3.1):

        int |h_r| dt <= 4000 sqrt(2) int A(h_r)^{1/2} dt <= 8000 int dist(h_r, R_+^n) dt.

*Limit r -> 1.* h_r -> h in L^1(T; C^n), because every h_j is in H^1. Both |.| and dist(., R_+^n) are 1-Lipschitz on
C^n. So the inequality passes to the limit: int |h| dt <= 8000 int dist(h, R_+^n) dt. QED (Theorem 2)


## 4. Proof of (*) and of Corollary 3

*Proof of (*).* Let w_j >= 0 be in L^1 and h_j in H^1_0. Apply Theorem 2 to -h. Since w(t) is in R_+^n,
dist(-h(t), R_+^n) <= |-h(t) - w(t)| = |w(t) + h(t)|. So int |h| <= 8000 int |w+h|, and
int |w| <= int |w+h| + int |h| <= 8001 int |w+h|. QED

*Proof of Corollary 3.* Let f_j = sigma(x_j), so ||f_j||_1 = ||q(f_j)||, and let q(g_j) = x_j. Then k_j := g_j - f_j is
in H^1_0. Let u_j be the function given by Lemma 1.1 for f_j, and put w_j = |f_j| >= 0, h_j = u_j k_j in H^1_0. By Lemma
1.1, |g_j| = |f_j + k_j| >= |w_j + h_j| a.e. for every j. So |g| >= |w + h| a.e. and by (*)

        int |f| = int |w| <= 8001 int |w+h| <= 8001 int |g|.  QED

Note that the multipliers u_j are different for different j. This is allowed because the l^2_n norm depends only on the
moduli of the coordinates. This is the only place where the special form of the lifts is used.


## 5. Theorem 4: Bourgain's lifting of Rademacher means

This theorem is known. 5.1 lists three ways to get it from the literature; 5.2-5.5 is a complete proof.

Notation for this section. Fix n and let Delta = {-1,1}^n with the uniform probability; L^p(Delta) has the norm
||a||_p = (Exp |a|^p)^{1/p}. For F : T -> C^Delta put ||F||_{a,b} = ( int ||F(t)||_{L^b(Delta)}^a dt )^{1/a}. H^p(C^Delta)
and H^1_0(C^Delta) are the spaces of functions T -> C^Delta all of whose 2^n coordinates are in H^p, resp. H^1_0.
For x_1, ..., x_n in L^1/H^1_0 put

        M = Exp || sum_k eps_k x_k ||,      N = inf { int (sum_k |g_k|^2)^{1/2} dt : g_k in L^1, q(g_k) = x_k }.

N is finite. Theorem 4 says N <= C M with C absolute. (If M = 0 then all x_k = 0 and N = 0.)

By Hahn-Banach (the annihilator of H^1_0(T; l^2_n) in L^infinity(T; l^2_n) is H^infinity(T; l^2_n), pairing
int sum f_k u_k):

        N = sup { |sum_k <x_k, u_k>| : u_k in H^infinity, sum_k |u_k|^2 <= 1 a.e. on T }.                         (5.1)

### 5.1 Sources

(i) Bourgain's Remark (2), quoted in 0.2: there are lifts g_k with Exp||sum eps_k g_k||_1 <= C M. By Khinchin's inequality
(sum |a_k|^2)^{1/2} <= K Exp|sum eps_k a_k| for complex a_k, so int (sum|g_k|^2)^{1/2} <= K C M.

(ii) From p. 21-22 of the Acta paper. The proof of Proposition 2.9 there shows: if X has the Grothendieck property and is
isomorphic to its l^1-direct sum, and if x_i* in X* satisfy (sum |<x_i*, x>|^2)^{1/2} <= ||x|| for all x in X, then
sum |<x_i, x_i*>| <= C(X) int ||sum eps_i x_i|| d eps. By Corollary 2.7 and Proposition 2.10(ii) this applies to X = A*,
which contains L^1/H^1_0 as an l^1-direct summand. If u_k in H^infinity and sum |u_k|^2 <= 1 a.e., then
(sum |<x,u_k>|^2)^{1/2} = sup_{|a|<=1} |<x, sum a_k u_k>| <= ||x||. So |sum <x_k,u_k>| <= C M, and (5.1) gives N <= C M.

(iii) From G. Pisier, A simple proof of a theorem of Jean Bourgain (arXiv math/9201228; Michigan Math. J. 39 (1992)).
His Corollary, formula (4) with p = 4/3, theta = 1/2, says ||xi||_{L^1/H^1(l_{4/3})} <= C ||xi||^{1/2}_{L^1/H^1(l_2)}
||xi||^{1/2}_{L^1/H^1(l_1)}. (H^1 and H^1_0 differ by multiplication with z only.) Apply it to the class xi of the function
(t, eps) -> sum eps_k f_k(t), q(f_k) = x_k, and argue as in 5.5 below (with 4/3, 2, 4 in place of 6/5, 3/2, 6).

### 5.2 The Riesz projection

P_+ f = sum_{k >= 0} f^(k) z^k, acting on C^Delta-valued functions coordinate by coordinate.

**Lemma 5.1.** There is an absolute constant R_0 >= 1 with ||P_+ f||_{2,q} <= R_0 ||f||_{2,q} for q = 3/2, 2, 3 (for all n).

Proof. (Well known for L^p(l_q), 1 < p, q < infinity; see the Remark after Proposition 1 in Pisier's note, where it is
attributed to Boas and Bochner. Here is a proof for the exponents needed.) By M. Riesz' theorem P_+ is bounded on L^p(T)
with norm rho_p, 1 < p < infinity. By Fubini P_+ has norm <= rho_6 for || ||_{6,6}. Let gamma_d (d in Delta) be
independent standard complex Gaussian variables; then the p-th moment of |sum_d a_d gamma_d| is a constant kappa_p times
(sum_d |a_d|^2)^{p/2}. Applying the scalar inequality for p = 6/5 to sum_d gamma_d f_d and averaging over the gamma's,
P_+ has norm <= rho_{6/5} for || ||_{6/5,2}. By the Riesz-Thorin theorem for mixed norms, with parameter 1/2 (1/2 =
(1/6 + 5/6)/2, 1/3 = (1/6 + 1/2)/2), P_+ has norm <= (rho_6 rho_{6/5})^{1/2} for || ||_{2,3}. For q = 2 the norm is 1.
P_+ is self-adjoint on L^2(T x Delta), and the dual norm of || ||_{2,3} is || ||_{2,3/2}; this gives q = 3/2. QED

Facts on H^p used below (textbook): every f in H^1, f not 0, is f = I O with I inner and O outer, |O| = |f| a.e.; real
powers O^s of an outer function are outer functions, |O^s| = |O|^s a.e.; if L >= 0 on T, L and log L are in L^1, there
is an outer function with modulus L; products of functions of the Smirnov class N^+ are in N^+, and a function in N^+
with boundary values in L^p is in H^p.

### 5.3 A decomposition lemma

**Lemma 5.2.** Let v in H^1(C^Delta), U = ||v||_{1,6/5}, and tau > 0. Then v = v_0 + v_1 with v_0, v_1 in H^1(C^Delta),
||v_0||_{1,1} <= R_0 tau^{1/2} U and ||v_1||_{1,3/2} <= R_0 tau^{-1/2} U.

Proof. Assume v is not 0. Let L(t) = ||v(t)||_{L^{6/5}(Delta)}. L is in L^1, and log L is in L^1, because L >= c|v_d| for a
coordinate v_d which is not identically 0, and log|v_d| is in L^1. Let Phi be outer with |Phi| = L a.e. For each
coordinate v_d not identically 0 write v_d = I_d O_d (inner, outer), and put

        g_d = I_d O_d^{3/5} Phi^{-1/10},      k_d = O_d^{2/5} Phi^{1/10};       (g_d = k_d = 0 if v_d = 0).

Then g_d k_d = v_d, g_d and k_d are in N^+, and for a.e. t

        ||g(t)||_{L^2(Delta)}^2 = L^{-1/5} Exp|v|^{6/5} = L^{-1/5} L^{6/5} = L,
        ||k(t)||_{L^3(Delta)}^3 = L^{3/10} Exp|v|^{6/5} = L^{3/10} L^{6/5} = L^{3/2}.

So g, k are in H^2(C^Delta) (Delta is finite), and ||g||_{2,2}^2 = ||k||_{2,3}^2 = int L = U.
For fixed t let rho = ||g(t)||_{L^2(Delta)}, lambda = rho tau^{-3/2}, g' = g 1_{|g| > lambda}, g'' = g - g'. Then

        ||g'(t)||_{3/2}^{3/2} <= lambda^{-1/2} rho^2,   so   ||g'(t)||_{3/2} <= lambda^{-1/3} rho^{4/3} = tau^{1/2} rho,
        ||g''(t)||_3^3 <= lambda rho^2,                 so   ||g''(t)||_3 <= lambda^{1/3} rho^{2/3} = tau^{-1/2} rho.

(For rho = 0 both are 0.) So ||g'||_{2,3/2} <= tau^{1/2} U^{1/2}, ||g''||_{2,3} <= tau^{-1/2} U^{1/2}. Put v_0 = (P_+ g') k,
v_1 = (P_+ g'') k (coordinatewise products). Then v_0 + v_1 = (P_+ g) k = g k = v, both are in H^1(C^Delta), and by
Hoelder in Delta (1 = 2/3 + 1/3, 2/3 = 1/3 + 1/3), Cauchy-Schwarz in t, and Lemma 5.1

        ||v_0||_{1,1} <= ||P_+ g'||_{2,3/2} ||k||_{2,3} <= R_0 tau^{1/2} U,
        ||v_1||_{1,3/2} <= ||P_+ g''||_{2,3} ||k||_{2,3} <= R_0 tau^{-1/2} U.  QED

**Lemma 5.3.** Let h in H^1_0(C^Delta), h = a + b with measurable a, b : T -> C^Delta, and tau > 0. Put
K = ||a||_{1,1} + tau ||b||_{1,3/2}. Then h = h_a + h_b with h_a, h_b in H^1_0(C^Delta) and

        ||h_a||_{1,1} <= (1 + 2 R_0^2) K,       tau ||h_b||_{1,3/2} <= 3 R_0^2 K.

Proof. We may assume K finite. For each coordinate h_d not identically 0 write h_d = I_d O_d, I_d inner, O_d outer; since
O_d(0) is not 0 and h_d(0) = 0, I_d(0) = 0. For h_d = 0 put I_d = z, O_d = 0. Then O_d^{1/2} is in H^2 and
|O_d^{1/2}| = |h_d|^{1/2} <= |a_d|^{1/2} + |b_d|^{1/2} a.e. So O^{1/2} = a' + b' with measurable a', b' such that
|a'| <= |a|^{1/2} and |b'| <= |b|^{1/2} (split O_d^{1/2} in the ratio |a_d|^{1/2} : |b_d|^{1/2}). We have

        ||a'||_{2,2}^2 <= ||a||_{1,1} <= K,       ||b'||_{2,3}^2 <= ||b||_{1,3/2} <= K/tau.

Let g_0 = P_+ a', g_1 = P_+ b'. Then g_0 + g_1 = P_+(O^{1/2}) = O^{1/2}, ||g_0||_{2,2} <= K^{1/2} and
||g_1||_{2,3} <= R_0 (K/tau)^{1/2}. So

        h = I O = I (g_0 + g_1)^2 = I g_0^2 + I g_1^2 + 2 I v,      v = g_0 g_1 in H^1(C^Delta),
        ||g_0^2||_{1,1} = ||g_0||_{2,2}^2 <= K,       ||g_1^2||_{1,3/2} = ||g_1||_{2,3}^2 <= R_0^2 K/tau,
        U = ||v||_{1,6/5} <= ||g_0||_{2,2} ||g_1||_{2,3} <= R_0 K tau^{-1/2}      (Hoelder, 5/6 = 1/2 + 1/3).

Apply Lemma 5.2 to v and put h_a = I g_0^2 + 2 I v_0, h_b = I g_1^2 + 2 I v_1. Since |I_d| = 1 a.e. on T and I_d(0) = 0,
both are in H^1_0(C^Delta), and ||h_a||_{1,1} <= K + 2 R_0 tau^{1/2} U <= (1 + 2R_0^2) K, ||h_b||_{1,3/2} <= R_0^2
K/tau + 2 R_0 tau^{-1/2} U <= 3 R_0^2 K/tau. QED

### 5.4 Simultaneous lifting

For xi in L^1(T; C^Delta)/H^1_0(C^Delta) and b in {1, 3/2} let ||xi||_(b) = inf { ||F||_{1,b} : F represents xi }.

**Lemma 5.4.** Every xi has a representative F with ||F||_{1,1} <= C_1 ||xi||_(1) and ||F||_{1,3/2} <= C_1 ||xi||_(3/2),
C_1 = 6 + 12 R_0^2.

Proof. If xi = 0 take F = 0. Otherwise both norms are positive (H^1_0(C^Delta) is closed). Choose representatives F_1,
F_2 with ||F_1||_{1,1} <= 2||xi||_(1), ||F_2||_{1,3/2} <= 2||xi||_(3/2). Apply Lemma 5.3 to h = F_1 - F_2 in
H^1_0(C^Delta), a = F_1, b = -F_2, tau = ||xi||_(1)/||xi||_(3/2). Here K <= 4||xi||_(1). Put F = F_1 - h_a = F_2 + h_b.
This is a representative of xi, and ||F||_{1,1} <= 2||xi||_(1) + (1+2R_0^2) 4 ||xi||_(1), ||F||_{1,3/2} <=
2||xi||_(3/2) + 3R_0^2 * 4||xi||_(1)/tau = (2 + 12 R_0^2) ||xi||_(3/2). QED

### 5.5 Proof of Theorem 4 (extrapolation)

Let f_k be any representatives of x_k and let xi be the class of the function (t, eps) -> sum_k eps_k f_k(t).
- ||xi||_(1) = M: the infimum over H^1_0(C^Delta) can be taken separately for each of the finitely many eps.
- ||xi||_(3/2) <= N: if q(g_k) = x_k, then F = sum eps_k g_k represents xi, and ||F(t)||_{L^{3/2}(Delta)} <=
  ||F(t)||_{L^2(Delta)} = (sum_k |g_k(t)|^2)^{1/2}.

Let F be the representative of xi given by Lemma 5.4. Since 5/6 = (1/2)*1 + (1/2)*(2/3), Hoelder's inequality gives
||F(t)||_{6/5} <= ||F(t)||_1^{1/2} ||F(t)||_{3/2}^{1/2}, so by Cauchy-Schwarz in t

        ||F||_{1,6/5} <= ||F||_{1,1}^{1/2} ||F||_{1,3/2}^{1/2} <= C_1 (M N)^{1/2}.

Put g_k(t) = Exp[ eps_k F(t, eps) ]. As F = sum_j eps_j f_j + h with h in H^1_0(C^Delta), g_k = f_k + Exp[eps_k h(.,
eps)], and the last term is a finite average of functions in H^1_0. So q(g_k) = x_k. For a in C^n, |a| <= 1, Hoelder and
Khinchin's inequality give |sum_k a_k g_k(t)| = |Exp[(sum a_k eps_k) F(t,eps)]| <= ||sum a_k eps_k||_{L^6(Delta)}
||F(t)||_{6/5} <= B_6 ||F(t)||_{6/5}; so (sum_k |g_k(t)|^2)^{1/2} <= B_6 ||F(t)||_{6/5}. Therefore

        N <= int (sum_k |g_k|^2)^{1/2} dt <= B_6 C_1 (M N)^{1/2}.

N is finite, so N <= (B_6 C_1)^2 M. If M > 0, choosing lifts within a factor 2 of the infimum N gives Theorem 4 with
C_B = 2 (B_6 C_1)^2; if M = 0 take g_k = 0. QED (Theorem 4)


## 6. Proof of Theorem 1

Let f_k = sigma(x_k). For fixed t, Exp|sum eps_k f_k(t)| <= (Exp|sum eps_k f_k(t)|^2)^{1/2} = (sum_k |f_k(t)|^2)^{1/2}.
With Fubini, Corollary 3 (applied to all lifts g_k and then taking the infimum) and Theorem 4,

        Exp || sum_k eps_k f_k ||_1  <=  int (sum_k |f_k|^2)^{1/2} dt  <=  8001 N  <=  8001 C_B Exp || sum_k eps_k x_k ||.

The constant C = 8001 C_B is absolute. QED (Theorem 1)

**Corollary 6.1 (series).** For x_1, x_2, ... in L^1/H^1_0 the series sum eps_k x_k converges almost surely in L^1/H^1_0
if and only if sum eps_k sigma(x_k) converges almost surely in L^1.

Proof. "If" is clear since q is continuous and q(sigma(x_k)) = x_k. "Only if": for a Rademacher series in a Banach space
almost sure convergence is equivalent to convergence in L^1(d eps) (Kahane), that is, to
Exp||sum_{k=p}^{p'} eps_k x_k|| -> 0 as p, p' -> infinity. Theorem 1 applied to the blocks x_p, ..., x_{p'} transfers
this to sigma(x_k). QED

**Remark 6.2 (A*).** A* = L^1/H^1_0 + M_s (l^1-direct sum, M_s = singular measures), and the minimum-norm lifting A* ->
M(T) is (x, mu) -> (sigma(x), mu). Theorem 1 holds for it with the same constant (C >= 1): the means split into the two
summands.


## 7. What this settles and what it does not

Settled: Bourgain's question in Remark (2), p. 40, read as (Q) in 0.3: yes, minimum-norm lifting preserves Rademacher
means up to an absolute constant. In his words, sigma is a "pointwise lifting" with the property that before was known
only for lifts chosen depending on the whole sequence. By Kahane's inequality the same holds for the means
(Exp||.||^p)^{1/p}, 0 < p < infinity, with a constant depending on p.

Not settled, and not claimed:
- The analogue with the maximum over signs instead of the average: is max_eps ||sum eps_k sigma(x_k)||_1 <= C max_eps
  ||sum eps_k x_k||? (Theorem 0.2 of the Acta paper gives such lifts, but not sigma.) The proof here uses that
  Rademacher means in L^1 are given by a lattice norm (the square function), which depends only on the moduli |f_k|; the
  maximum over signs is not of this form.
- The best constant (Section 9 suggests that the constant in Theorem 2 is below 2; the proof gives 8000).
- Other quotients (L^1 of other groups, noncommutative L^1). Nothing is claimed about them.


## 8. Where the hypotheses are used, and check of the hints

**8.1 Positivity in (*) is essential, already for n = 1.** For 0 < rho < 1 let P + iQ = (1 + rho z)/(1 - rho z), P the
Poisson kernel, Q real. h := i(P + iQ - 1) = i(P-1) - Q is in H^1_0. For w := Q (real, not positive) |w + h| = |P - 1|
has integral <= 2, but int |Q| = (2/pi) log((1+rho)/(1-rho)) is unbounded. So (*) fails for real w. In Corollary 3
positivity comes from Lemma 1.1: this is where the minimality of the lifts is used.

**8.2 The l^2 norm cannot be replaced by the l^infinity norm.** For every large n there are w_1, ..., w_n >= 0 and h_1,
..., h_n in H^1_0 with int max_j |w_j + h_j| <= C/log n and int max_j w_j >= 1/2. Proof: parametrize T by the angle t in
[-pi, pi] and let W(t) = min(1, log^+(1/|t|)/log n); so W = 1 for |t| <= 1/n. Since log(1/|t|) is in BMO and truncations
are bounded on BMO, the BMO norm of W is O(1/log n), and so is its mean W^(0). By Fefferman's theorem W - W^(0) = a + b~
(b~ = conjugate function of b) with real a, b bounded by C/log n. Put h = i(b + i b~ - b^(0)) = i(b - b^(0)) - b~. It
has only positive frequencies, W + h = W^(0) + a + i(b - b^(0)) is bounded by C'/log n, and so h is bounded, h in
H^infinity, h(0) = 0. Take the translates w_j(t) = W(t - 2 pi j/n), h_j(t) = h(t - 2 pi j/n), j = 1, ..., n. Then max_j
|w_j + h_j| <= C'/log n, and every t is within pi/n of some 2 pi j/n, so max_j w_j >= 1 - log(pi)/log n. QED

So a proof of Theorem 2 must use the l^2 norm. It is used in the two Cauchy-Schwarz inequalities of Step 2 in
Section 2.3.

**8.3 Check of the coordinator's hints of 22 Dec** (none of them is used in the proof).
- Hint (4) is right: Theorem 4.1, p. 36 of the Acta paper, applied with a fixed small delta to f_m >= 0 with disjoint
  supports (then ||q(f_m)|| = ||f_m||_1 and int max_m l_m f_m = sum l_m ||f_m||_1 for l_m >= 0, so its hypotheses hold)
  gives g_m in H^infinity with sum |g_m| <= 1 and int f_m g_m = delta_1 ||f_m||_1. Hence int max_m |f_m + h_m| >= |int
  sum (f_m + h_m) g_m| = delta_1 int max_m f_m for all h_m in H^1_0. So for disjoint supports even the l^infinity
  version of (*) holds. In particular the dyadic tree is not a counterexample.
- Hint (5) is right in its conclusion (the l^infinity analogue of (*) is false by a factor log n) but its example is
  wrong. Indicators of n consecutive arcs of length 1/n are disjointly supported, so by the previous item they satisfy
  the l^infinity inequality. Direct check for n > 10: g_m(z) = ((1-r)/(1 - r z conj(z_m)))^2 with z_m the centre of the
  m-th arc and 1 - r = 10/n satisfies sum_m |g_m| <= C on T and Re g_m >= 0.4 on the m-th arc. (Re g_m is negative elsewhere, and
  that is allowed. The inequality quoted in the hint needs Re h >= 0 everywhere.) A correct example is 8.2: overlapping
  logarithmic bumps.


## 9. Numerical evidence (not part of the proof)

All scripts and outputs are in `scripts/`.

1. `check_levi_v2.py` -> `check_levi_v2_output.txt`. Symbolic check (sympy) of the two one-variable identities in
   Step 1. Numerical check of the closed formulas for the Levi forms of (A+delta)^{1/2} and E^{1/2} against averages
   over small circles (maximal relative deviation 5e-6). Check of (2.4), (2.7), the inequality before (2.8), (2.9) and
   Proposition 2.1(b) on 400000 random and structured pairs (z, v), n up to 100: no violation beyond rounding (1e-15).
   The largest ratio L[E^{1/2}]/L[(A+delta)^{1/2}] seen is 17.5; the proof uses 4000. (`check_levi.py` is the first
   version, for the equivalent function C_0 A^{1/2} - Re(sum z_j^2 + 8A^2/m)^{1/2}.)
   `check_levi_highprec.py` -> `check_levi_highprec_output.txt`: separate code, 1500 cases, n <= 8. The Levi form of
   P_delta computed from the definition of P_delta alone (second differences on complex lines, 100 and 200 digits) agrees
   with the closed formulas to relative error 1e-31; the smallest value of |z| L_{P_delta}(z; v), |v| = 1, is 0.26 > 0. The
   extreme ratios are 0.0758 (proved lower bound in (2.8): 0.0619) and 21.0 (proved upper bound in (2.9): 237.6).
   With only 40 digits the second differences are dominated by rounding errors and give meaningless negative values.
2. `maximize_ratio.py` -> `maximize_ratio_seed0.txt`, `maximize_ratio_seed1.txt`. Gradient ascent on int |h| / int
   dist(h, R_+^n) over trigonometric polynomials h with positive frequencies, seven starting families, two seeds. Best
   ratios for n = 1, 2, 4, 8, 16, 32, 64:
       l^2 :                1.570  1.612  1.642  1.662  1.722  1.713  1.752
       l^infinity control:  1.573  1.748  2.074  2.372  2.754  3.057  3.396
   So no growth is visible for l^2, while the same search finds the logarithmic growth in the case that is false (8.2).
   (Entries 0.00 in the output are starting functions that vanish.)
3. `distance_convex.py` -> `distance_convex_output.txt`. Direct test of Corollary 3: the convex minimum N of int (sum
   |f_k + h_k|^2)^{1/2} over polynomials h_k in H^1_0, by iteratively reweighted least squares, for f_k = w_k conj(B_k),
   w_k >= 0, B_k finite Blaschke products. Ratios int |f| / N (every printed value is a lower bound for the best
   constant in Corollary 3, up to discretisation):
       dyadic tree w_i = 2^i 1[2^-i, 2^(1-i)),  n = 2, 4, 6, 8, 10 :   1.106  1.241  1.293  1.314  1.323
       nested w_i = 2^i 1[0, 2^-i),             n = 2, 4, 6, 8, 10 :   1.039  1.095  1.125  1.146  1.160
       n consecutive arcs,                      n = 4, 16, 64      :   1.298  1.424  1.459
       logarithmic bumps (8.2),                 n = 4, 16, 64      :   1.010  1.042  1.060
       random positive step functions,          n = 4, 8, 16, 32   :   1.038  1.111  1.166  1.217   (worst of 6 trials each)
       random w_k conj(B_k),                    n = 2, 4, 8, 16, 32:   1.015  1.125  1.071  1.145  1.185   (worst of 6 trials each)
   All ratios stay below pi/2. For the dyadic tree the increments decrease geometrically.


## 10. Literature check (22 Dec 2026)

Searched: web search for "minimum norm lifting", "minimal norm lifting", Rademacher, L^1/H^1, Kislyakov, Pisier, Xu,
Havin, Pelczynski, best approximation in L^1 by H^1, plurisubharmonic functions and positive cones; OpenAlex full-text
search for the same phrases; the list of the 135 works that OpenAlex records as citing the Acta paper (titles). I found
no work that answers the question or states Theorem 2 or Corollary 3.

What I read:
- Bourgain, Acta Math. 152 (1984): OCR text of the introduction, of Section 2 around Corollary 2.7 - Corollary 2.13, and
  of Sections 3-4 (statements), page images of pp. 21, 22, 40. Source of the question and of Theorem 4.
- Bourgain, H^infinity is a Grothendieck space, Studia Math. 75 (1983), 193-216 (text search and the places found): uses
  sigma for almost isometric l^1-sequences (Lemma 1 there) and mentions it for Rademacher l^1-sequences in a closing
  remark. No statement on Rademacher means of sigma(x_k) in general.
- Bourgain, Nouvelles proprietes des espaces L^1/H^1_0 et H^infinity, Seminaire d'analyse fonctionnelle 1980-81, expose
  3: announces the local lifting property (Rademacher l^1-sequences); no general statement.
- Bourgain, Bilinear forms on H^infinity and bounded bianalytic functions, Trans. Amer. Math. Soc. 286 (1984), 313-337
  (text search only): lifts, but not sigma.
- Pisier, A simple proof of a theorem of Jean Bourgain, Michigan Math. J. 39 (1992), 475-484, arXiv math/9201228, read
  in full: lifts by interpolation, not sigma.
- Randrianantoanina, Some remarks on the Dunford-Pettis property (arXiv math/9501214) (text search): a "random version"
  of sigma, for weak compactness only.
- Mueller, A decomposition for Hardy martingales II (arXiv 1209.3964), introduction: inequality (1.37) there, from
  Bourgain's embedding of L^1 into L^1/H^1_0, bounds the L^1 norm of a scalar Hardy martingale F by A_0 ||F - E_D F||_1,
  where E_D is the conditional expectation onto dyadic martingales. This is similar in spirit to Theorem 2 but is a
  different statement.
- Osekowski, On the action of the Hilbert transform on l^1_N-valued functions (author's web page), Theorem 3.1, quoted
  there from Hollenbeck, Kalton and Verbitsky: for F upper semicontinuous on C^N, the inequality int F(p) dt >= 0 holds
  for all polynomial maps p : T -> C^N with p(0) in a given set if and only if F has a plurisubharmonic minorant that
  is >= 0 on this set. So the method of Section 2 is the natural one: if Theorem 2 holds with a constant C, then C
  dist(z, R_+^n) - |z| must have a plurisubharmonic minorant with value 0 at 0.
- Gao, Huang, Xu, Zhu, Cotype 2 for Hardy quotients of noncommutative L^1-spaces (arXiv 2612.01294) (text search): no
  mention of minimum-norm liftings.

Not accessible to me in full text: two chapters of the Handbook of the geometry of Banach spaces, vol. 1 (2001):
Kislyakov, "Banach spaces and classical harmonic analysis", and Gamelin-Kislyakov, "Uniform algebras as Banach spaces".
They should be checked before any claim of novelty is made public. The answer may also be known to experts without being
published.


## 11. What failed (before the proof was found)

- Building analytic test functions for overlapping w_i from the disjoint case: write w = sum over levels and combine the
  functions of Theorem 4.1 as sum_k phi_k e^(k). The off-diagonal terms have no sign and could not be controlled.
- Looking for a counterexample with small BMO norm, as in the l^infinity case. In l^2 this is impossible: for a unit
  vector field e(t) in the positive cone the variance over an arc I is 1 - |mean_I e|^2, so small oscillation in l^2
  means that e is almost constant.
- Truncation with weights: with S = |w| and e = w/S take u = psi (e + i e~), psi = 1/(1 + G), G analytic with real part
  |e + i e~|/lambda. This proves (*) (even for real w) if S has a majorant S_1 in the Muckenhoupt class A_2 with int
  S_1 <= C int S. By the reverse Hoelder inequality such majorants do not exist for concentrated S, and 8.1 shows that
  the argument must break down, because it never uses w >= 0.
- Using only the scalar function sum_j h_j^2 (its real part is |w|^2 + ... near the cone). It does not see positivity.
- Harmonic measure of the set where h is close to the cone: loses a factor near the coordinate faces and near the origin.
- Convex P: impossible, see 2.4.
- P = C A^{1/2} - c|z|: not plurisubharmonic, see 2.4. P = C A^{1/2} - (Re sum z_j^2 + 4A)^{1/2}: the term 4A under the
  root has Levi form of size D, not A D/m, which is not dominated near the cone. The quadratic correction 8A^2/m is what
  works.
- Replacing phi by (|zeta| - Re zeta)^2 or similar functions that vanish to order 4 on the positive half axis: there is
  no strict positivity as in (2.8).


## 12. Weak points an auditor should attack

1. Section 2.3, Step 2, the constant 3/14 in (2.7), and that D (not |v|^2) appears there. Everything rests on this gain.
   It is a one-line computation, checked symbolically and numerically.
2. Section 2.3, Step 4: the sign of each dropped term and the use of A/m <= 2, V <= 4D.
3. Section 3: subharmonicity across the zeros of the h_j, where phi is only C^1; the order of the limits delta -> 0,
   s -> 0, r -> 1; that m(H) >= s^2 >= delta.
4. Section 4: Lemma 1.1 is applied with a different multiplier u_j in each coordinate.
5. The reading of "preserves" (0.3). With constant 1 the answer is trivially no (0.4). With a constant the answer is yes.
6. Is it plausible that this was open since 1984? The proof is short. I see two reasons why it may have been missed: the
   goal behind the question was reached by other lifts (Pisier, Kislyakov), and the inequality is false for real
   martingales, for signed w and for l^infinity, so standard weighted or martingale methods do not give it. I could not
   find the inequality in the literature, but experts should be asked.


## 13. Log

- 22 Dec 2026, about 05:00-05:50 UTC: read the rules, the sheet, the Acta paper and Pisier's note; reduction to (*) and
  to Theorem 2.
- 05:55: found the function A^{1/2} - c(Re sum z_j^2 + 8A^2/m)^{1/2}; first numerical check of the Levi form.
- 06:00-06:03: simplified form P_delta, second numerical check, adversarial search for the constant in Theorem 2.
- 06:08-06:30: literature search, full write-up, convex-programming test of Corollary 3.
- 06:25-06:45: second complete reading of all proofs, small corrections in Sections 0.1, 5.5, 8.3, 10; high-precision check
  of the Levi form with separate code. No change in any proof.
